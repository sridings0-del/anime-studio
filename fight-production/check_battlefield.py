"""Compare a tactical timeline with its cues and optional fragment records. Read only."""
import argparse
import csv
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio.vfx import check_debris as debris

continuity = debris.continuity
require, fields, label = continuity.require, continuity.fields, continuity.label
HEADER = continuity.IDENTITY + "total_frames cuts fighters initial beats moves expected_exit".split()
BEAT = "id actor goal after seen tell commit requires result cue_id changes cost reply".split()
MOVE = "piece_id event_id launch land".split()


def facts(data, where):
    require(isinstance(data, dict) and data, where, "supply a nonempty state map")
    for key, state in data.items():
        label(key, where)
        label(state, where)
    return data


def replay(doc, cues):
    state = facts(doc["initial"], "initial").copy()
    fields(doc["expected_exit"], state, "expected_exit")
    facts(doc["expected_exit"], "expected_exit")
    cast = continuity.labels(doc["fighters"], "fighters")
    require(len(cast) >= 2, "fighters", "supply distinct fighter IDs")
    beats = doc["beats"]
    require(isinstance(beats, list) and beats, "beats", "no beats")
    events, by_id, timeline = set(), {}, []
    for index, b in enumerate(beats):
        fields(b, BEAT, f"beat {index + 1}")
        key = label(b["id"], "id")
        require(key not in by_id, key, "duplicate beat")
        for k in ("actor", "goal", "tell", "cue_id", "cost", "reply"):
            label(b[k], key + "." + k)
        require(b["actor"] in cast, key, "unknown fighter")
        seen, start, end = (b[k] for k in ("seen", "commit", "result"))
        require(all(type(i) is int for i in (seen, start, end)) and
                0 <= seen <= start <= end < doc["total_frames"], key, "invalid read or timing")
        if b["after"] != "":
            parent = label(b["after"], key)
            require(parent in by_id and by_id[parent]["result"] <= seen
                    and by_id[parent]["result"] < start, key, "response precedes its evidence")
        q = cues.get(b["cue_id"])
        require(q and int(q["start"]) <= end <= int(q["end"]), key, "result outside cue")
        need = facts(b["requires"], key)
        change = facts(b["changes"], key)
        require(need.keys() <= state.keys() and change.keys() <= need.keys(),
                key, "declare every changed fact and its starting value")
        for k, v in change.items():
            require(need[k] != v, key, f"no change to {k}")
            require((end, k) not in events, key, f"two results for {k} on one frame")
            events.add((end, k))
        by_id[key] = b
        # Every commitment reads the opening of its frame. Apply results afterwards.
        timeline.extend([(start, 0, key), (end, 1, key)])
    last = {}
    for frame, apply, key in sorted(timeline):
        beat = by_id[key]
        if not apply:
            for k, v in beat["requires"].items():
                require(state[k] == v, key, f"f{frame} needs {k}={v}, found {state[k]}")
        else:
            for k, v in beat["changes"].items():
                require(last.get(k, -1) < beat["commit"], key, f"{k} changed during action")
                state[k], last[k] = v, frame
    for k in state:
        require(state[k] == doc["expected_exit"][k], k, "exit differs from the declared handoff")
    return by_id, state


def fragments(doc, cues, beats, sheet, record, files):
    moves = doc["moves"]
    require(isinstance(moves, list), "moves", "expected a list")
    if not moves:
        require(not files and not record, "moves", "supplied physical records need move links")
        return
    require(record and files, "moves", "supply continuity and each debris record")
    plan = debris.read(record)
    for k in continuity.IDENTITY + ["total_frames", "cuts"]:
        require(isinstance(plan, dict) and doc[k] == plan.get(k), k, "different continuity header")
    pieces = {}
    for path in files:
        debris.check(path, record, sheet)
        for p in debris.read(path)["pieces"]:
            pair = (p["piece_id"], p["event_id"])
            require(pair not in pieces, pair, "duplicate fragment interval")
            pieces[pair] = p
    prior, linked = {}, set()
    for row in moves:
        fields(row, MOVE, "move")
        name, event, launch, land = (label(row[k], k) for k in MOVE)
        p = pieces.pop((name, event), None)
        require(p and launch in beats and land in beats, name, "missing piece, event or beat")
        a, b = beats[launch], beats[land]
        for beat, when in [(a, "release"), (b, "rest")]:
            cue = cues[beat["cue_id"]]
            require(cue["event_id"] == event and cue["role"] == "destruction"
                    and beat["result"] == p[when], name, f"mismatched {when} or event")
        source = a["requires"].get(name)
        require(a["changes"].get(name) == "moving" and b["requires"].get(name) == "moving"
                and b["changes"].get(name) == p["zone"] and a["result"] < b["commit"],
                name, "trace release through rest at the declared zone")
        if name in prior:
            old = prior[name]
            require(old["zone"] == source and old["rest"] < a["commit"]
                    and old["encounters"][-1]["outcome"] != "shatter",
                    name, "reuse needs an intact piece at its last endpoint")
            require(all(old[k] == p[k] for k in ("material", "construction")),
                    name, "material or construction changed")
        prior[name] = p
        linked.update([(name, launch), (name, land)])
    require(not pieces, "moves", "unlinked debris interval")
    for name in prior:
        for key, beat in beats.items():
            require(name not in beat["changes"] or (name, key) in linked,
                    name, "untracked fragment change")


def check(path, sheet, record=None, files=()):
    doc = debris.read(path)
    fields(doc, HEADER, "battlefield")
    identity = [label(doc[k], k) for k in continuity.IDENTITY]
    n, cuts = doc["total_frames"], doc["cuts"]
    require(type(n) is int and n > 0, "total_frames", "positive integer required")
    require(isinstance(cuts, list) and cuts and all(isinstance(c, str) for c in cuts),
            "cuts", "list every cut in order")
    rows, _ = continuity.check_cues.check(sheet, n, identity, cuts)
    cues = {r["cue_id"]: r for r in rows}
    beats, state = replay(doc, cues)
    fragments(doc, cues, beats, sheet, record, files)
    return {k: doc[k] for k in continuity.IDENTITY} | {
        "last_frame": n - 1, "beats": len(beats), "moves": len(doc["moves"]), "exit": state}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("battlefield")
    parser.add_argument("cues")
    parser.add_argument("--continuity")
    parser.add_argument("--debris", action="append", default=[])
    parser.add_argument("--exit-state", action="store_true")
    args = parser.parse_args()
    try:
        out = check(args.battlefield, args.cues, args.continuity, args.debris)
    except (ValueError, OSError, csv.Error) as exc:
        print(f"Battlefield check failed — {exc}", file=sys.stderr)
        return 1
    if args.exit_state:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(f"Consistent declarations for {out['beats']} {out['basis']} beats and {out['moves']} fragment intervals.")
        print("No picture, perception, physics, creative decision or approval was verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
