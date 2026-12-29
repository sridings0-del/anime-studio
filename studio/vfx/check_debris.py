"""Check selected fragments against a continuity record and its cue sheet. Read only."""
import argparse
import csv
import json
from pathlib import Path
import sys

if __package__:
    from . import check_continuity as continuity
else:
    import check_continuity as continuity

fields, label, labels = continuity.fields, continuity.label, continuity.labels
require = continuity.require
PIECE = ("piece_id event_id material construction release drive encounters "
         "rest zone excludes next_move returns").split()
CONTACT = "frame kind target outcome evidence".split()
REACTION = "actor read_frame response_frame response".split()
RETURN = "cue_id zone excludes evidence".split()
MATERIALS = {"concrete", "stone", "metal", "glass", "earth", "vegetation", "other"}
OUTCOMES = {
    "guard": {"deflect", "stop", "shatter", "stick", "catch"},
    "body": {"deflect", "stop", "shatter", "stick", "continue"},
    "miss": {"clear"},
    "screen": {"obscure"},
    "ground": {"bounce", "roll", "slide", "stop", "stick", "shatter"},
    "prop": {"deflect", "stop", "shatter", "stick", "continue"},
}
TERMINAL = {"stop", "stick", "catch", "shatter"}


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"),
                      object_pairs_hook=continuity.unique)


def check(debris, record, sheet):
    continuity.check(record, sheet)
    doc, plan = read(debris), read(record)
    fields(doc, continuity.IDENTITY + ["pieces"], "debris")
    for k in continuity.IDENTITY:
        require(doc[k] == plan[k], k, "different identity or timebase")
    cues = {r["cue_id"]: r for r in continuity.check_cues.check(sheet)[0]}
    tracks = {t["event_id"]: t for t in plan["tracks"] if t["kind"] == "damage"}
    pieces = doc["pieces"]
    require(isinstance(pieces, list) and pieces, "debris", "no selected pieces")
    output = {k: doc[k] for k in continuity.IDENTITY}
    output["pieces"] = []
    used = set()
    for p in pieces:
        fields(p, PIECE, "piece")
        key = label(p["piece_id"], "piece")
        require(key not in used, key, "duplicate piece_id")
        used.add(key)
        for k in ("event_id", "material", "construction", "drive", "zone", "next_move"):
            label(p[k], key + "." + k)
        event = p["event_id"]
        require(event in tracks, key, "no matching destruction event")
        require(p["material"] in MATERIALS, key, "unknown material")
        track = tracks[event]
        states = track["states"]
        ranges = {s["cue_id"]: (int(cues[s["cue_id"]]["start"]),
                                int(cues[s["cue_id"]]["end"])) for s in states}

        def time(n):
            require(type(n) is int and any(a <= n <= b for a, b in ranges.values()),
                    key, f"frame {n} outside recorded event views")
            return n

        start, rest = time(p["release"]), time(p["rest"])
        require(start <= rest, key, "rest precedes release")
        blocked = labels(p["excludes"], key)
        steps = p["encounters"]
        require(isinstance(steps, list) and steps, key, "missing interaction or landing")
        prev = start
        ended = False
        for step in steps:
            require(isinstance(step, dict), key, "encounter must be an object")
            kind = label(step.get("kind"), key)
            require(kind in OUTCOMES, key, "unknown encounter")
            performer = kind in {"guard", "body", "miss", "screen"}
            fields(step, CONTACT + (REACTION if performer else []), key)
            for k in ["target", "outcome", "evidence"] + (["actor", "response"] if performer else []):
                label(step[k], key + "." + k)
            t = time(step["frame"])
            require(prev <= t <= rest and not ended, key, "out of order or after terminal event")
            result = step["outcome"]
            require(result in OUTCOMES[kind], key, "outcome contradicts encounter")
            if performer:
                read_at, react = step["read_frame"], step["response_frame"]
                require(type(read_at) is int and type(react) is int and
                        0 <= read_at <= t and read_at <= react < plan["total_frames"],
                        key, "reaction lacks a prior cue or lies outside picture")
                if kind in ("guard", "body"):
                    require(react >= t, key, "mechanical response precedes contact")
            ended = result in TERMINAL
            prev = t
        require(ended or steps[-1]["kind"] == "ground", key, "no landing or terminal contact")
        require(not ended or prev == rest, key, "terminal contact must be the rest frame")
        seen = p["returns"]
        require(isinstance(seen, list), key, "returns must be a list")
        expected = [q for q, (_, b) in ranges.items() if b >= rest]
        require(len(seen) == len(expected), key, "missing or extra view of resting piece")
        for view, cue in zip(seen, expected):
            fields(view, RETURN, key)
            label(view["evidence"], key + ".evidence")
            require(view["cue_id"] == cue, key, "return cue missing or out of order")
            require(view["zone"] == p["zone"] and labels(view["excludes"], key) == blocked,
                    key, f"resting place or excluded route changed at {cue}")
        for state in states:
            cue = state["cue_id"]
            if cue in expected:
                require(not blocked.intersection(state["plants"]),
                        key, f"plant on debris exclusion at {cue}")
        result = {k: p[k] for k in ("piece_id", "event_id", "material", "construction",
                                    "zone", "excludes", "next_move")}
        result.update({k: track[k] for k in ("anchor", "fracture", "attachment", "blocked")})
        result["last_cue"] = expected[-1]
        output["pieces"].append(result)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("debris")
    parser.add_argument("continuity")
    parser.add_argument("cues")
    parser.add_argument("--exit-state", action="store_true",
                        help="print a proposed carryover for the next layout")
    args = parser.parse_args()
    try:
        result = check(args.debris, args.continuity, args.cues)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Debris check failed — {exc}", file=sys.stderr)
        return 1
    if args.exit_state:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Consistent declarations for {len(result['pieces'])} {result['basis']} pieces.")
        print("No picture, physics, contact, completeness or approval was verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
