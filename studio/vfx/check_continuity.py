"""Check one declared continuity record against its VFX cue sheet. Read-only."""
import argparse
import csv
import json
from pathlib import Path
import sys

if __package__:
    from . import check_cues
else:
    import check_cues

PHASES = {
    "damage": ("yielding", "failed", "settling", "settled"),
    "impulse": ("rising", "crest", "falling", "settled"),
    "flow": ("starting", "flowing", "ebbing", "stopped"),
}
IDENTITY = check_cues.FIELDS[:7]
HEADER = IDENTITY + ["total_frames", "cuts", "tracks"]
TRACK = "kind event_id anchor cause cause_frame after states".split()
STATE = "cue_id anchor entry peak exit".split()
DAMAGE = ["fracture", "attachment", "blocked"]
PLACEHOLDERS = {"unknown", "pending", "unseen", "untested", "?", "-", "tbd", "n/a"}


def require(ok, where, message):
    if not ok:
        raise ValueError(f"{where} — {message}")


def unique(pairs):
    obj = {}
    for key, val in pairs:
        require(key not in obj, key, "duplicate JSON key")
        obj[key] = val
    return obj


def fields(obj, names, where):
    require(isinstance(obj, dict), where, "expected an object")
    expected = set(names)
    diff = sorted(expected.symmetric_difference(obj))
    require(not diff, where, "missing or unexpected fields " + ", ".join(diff))


def label(value, where):
    require(isinstance(value, str) and value.strip() and value == value.strip()
            and value.casefold() not in PLACEHOLDERS, where, "missing or unverified value")
    return value


def labels(values, where):
    require(isinstance(values, list), where, "expected a list of zone IDs")
    for value in values:
        label(value, where)
    require(len(values) == len(set(values)), where, "duplicate zone")
    return set(values)


def check(record, sheet):
    doc = json.loads(Path(record).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    fields(doc, HEADER, "record")
    identity = [label(doc[k], k) for k in IDENTITY]
    total, cuts, tracks = (doc[k] for k in ("total_frames", "cuts", "tracks"))
    require(type(total) is int and total > 0, "total_frames", "positive integer required")
    require(isinstance(cuts, list) and cuts and all(isinstance(c, str) for c in cuts),
            "cuts", "list every shot as SHOT=FIRST_FRAME")
    require(isinstance(tracks, list) and tracks, "tracks", "no tracks to check")
    rows, _ = check_cues.check(sheet, total, identity, cuts)
    relevant = {r["cue_id"]: r for r in rows if r["role"] in ("destruction", "environment")}
    seen, first_proof, problems = set(), {}, []
    for index, tr in enumerate(tracks, 1):
        where = f"track {index}"
        require(isinstance(tr, dict), where, "expected an object")
        kind = label(tr.get("kind"), where)
        require(kind in PHASES, where, "unknown track kind")
        damage = kind == "damage"
        fields(tr, TRACK + (DAMAGE if damage else []), where)
        event = label(tr["event_id"], where)
        require(event not in first_proof, event, "use a unique event per track")
        for key in ["anchor", "cause"] + (["fracture", "attachment"] if damage else []):
            label(tr[key], f"{event}.{key}")
        blocked = labels(tr["blocked"], event) if damage else set()
        start, after = tr["cause_frame"], tr["after"]
        require(type(start) is int and 0 <= start < total, event, "invalid cause_frame")
        if after != "":
            label(after, event)
            require(after in first_proof, event, "after must name a preceding track")
            require(start >= first_proof[after], event, "cause precedes proof of parent change")
        states = tr["states"]
        require(isinstance(states, list) and states, event, "no cue states")
        prev, last_phase, last_frame = None, -1, -1
        for st in states:
            fields(st, STATE + (DAMAGE + ["plants"] if damage else []), event)
            cue = label(st["cue_id"], event)
            require(cue in relevant and cue not in seen, cue, "missing or repeated physical cue")
            row = relevant[cue]
            require(row["event_id"] == event and row["role"] == (
                "destruction" if damage else "environment"), cue, "wrong event or role")
            seen.add(cue)
            a = int(row["start"])
            require(start <= a, cue, "visible response precedes its cause")
            if prev is not None:
                require(a > int(prev["end"]), cue, "overlap or reversed state order")
                joined = a == int(prev["end"]) + 1 and prev["shot_id"] != row["shot_id"]
                require(prev["carry_to"] == (cue if joined else ""),
                        cue, "missing or incorrect carry_to at join")
            else:
                first_proof[event] = a
            for key in ["anchor"] + (["fracture", "attachment"] if damage else []):
                value = st[key]
                if isinstance(value, str) and value.casefold() in PLACEHOLDERS:
                    problems.append(f"{cue} HOLD — {key} unverified")
                elif label(value, cue) != tr[key]:
                    problems.append(f"{cue} — {key} {value} differs from required {tr[key]}")
            if damage:
                observed = labels(st["blocked"], cue)
                if observed != blocked:
                    problems.append(f"{cue} — blocked zones changed")
                if (blocked | observed) & labels(st["plants"], cue):
                    problems.append(f"{cue} — plant on excluded support")
            for key, frame_key in (("entry", "start"), ("peak", "peak"), ("exit", "end")):
                phase = label(st[key], cue)
                require(phase in PHASES[kind], cue, f"invalid {kind} phase {phase}")
                number, frame = PHASES[kind].index(phase), int(row[frame_key])
                if number < last_phase:
                    problems.append(f"{cue} f{frame} — {kind} reverses from "
                                    f"{PHASES[kind][last_phase]} to {phase}")
                elif frame == last_frame and number != last_phase:
                    problems.append(f"{cue} f{frame} — two phases on one frame")
                last_phase, last_frame = number, frame
            prev = row
        require(not prev["carry_to"], event, "unrecorded continuation")
    missing = sorted(set(relevant) - seen)
    require(not missing, "sheet", "untracked physical cues " + ", ".join(missing))
    if problems:
        raise ValueError("\n".join(problems))
    return len(tracks), len(seen), doc["basis"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record")
    parser.add_argument("cues")
    args = parser.parse_args()
    try:
        count, cues, basis = check(args.record, args.cues)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Continuity check failed — {exc}", file=sys.stderr)
        return 1
    print(f"Declarations consistent. {count} {basis} tracks, {cues} physical cues.")
    print("No media, cause, physical accuracy, evidence or approval was verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
