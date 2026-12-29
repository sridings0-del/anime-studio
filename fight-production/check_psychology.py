"""Check performance turns against the same cut's adaptation record. No writes or network."""
import argparse
import json
import sys

import check_adaptation as tactics

need, label, fields = tactics.need, tactics.label, tactics.fields
HEADER = (*tactics.IDENTITY, "source_step", "picture_id", "basis", "fps", "total_frames", "design_ref")
TURN = ("decision before after pressure impulse display face face_frame body body_frame "
        "tell response alternative").split()


def state(value, key):
    fields(value, ("feeling", "carry"), key)
    for part in value.values():
        label(part, key)
    return value


def check(record, history, board):
    summary = tactics.check(history, board)
    fields(record, (*HEADER, "performances"), "psychology")
    for key in HEADER:
        need(type(record[key]) is type(history[key]) and record[key] == history[key],
             key, "different cut, basis or design")
    clues = {c["id"]: c for c in history["clues"]}
    choices = {d["id"]: d for d in history["decisions"]}
    exits, used, claims = {}, set(), set()
    for role in tactics.rows(record["performances"], "performances"):
        fields(role, ("fighter", "stakes", "baseline", "entry", "turns", "exit"), "performer")
        name = label(role["fighter"], "fighter")
        need(name in summary["exit"] and name not in exits, name, "unknown or repeated performer")
        label(role["stakes"], name)
        label(role["baseline"], name)
        current = state(role["entry"], name)
        previous = -1
        for turn in tactics.rows(role["turns"], name):
            fields(turn, TURN, name)
            key = label(turn["decision"], name)
            need(key in choices and key not in used and choices[key]["fighter"] == name,
                 key, "wrong, duplicate or missing decision")
            d = choices[key]
            start = clues[d["trigger"]]["seen_by"][name]
            end = clues[d["result"]]["seen_by"][name]
            need(previous < d["commit"], key, "turns out of order")
            need(state(turn["before"], key) == current, key, "lost emotional continuity")
            current = state(turn["after"], key)
            need(current != turn["before"], key, "no change of feeling or residue")
            for field in ("pressure", "impulse", "display", "face", "body", "alternative"):
                label(turn[field], key + "." + field)
            # One actor can hide a reaction. A visible performance still needs evidence.
            a, b = turn["face_frame"], turn["body_frame"]
            frames = [t for t in (a, b) if t is not None]
            need(frames and all(type(t) is int and max(start, previous + 1) <= t <= end for t in frames),
                 key, "performance outside the supported window")
            need(min(frames) <= d["commit"], key, "both signs arrive after the choice")
            if turn["tell"] != "":
                cue = clues.get(label(turn["tell"], key))
                need(cue and cue["source"] == name and cue["frame"] in frames,
                     key, "tell must match this fighter and a performance frame")
                if turn["response"] != "":
                    response = label(turn["response"], key)
                    other = choices.get(response)
                    need(other and response not in claims and other["fighter"] != name
                         and other["trigger"] == cue["id"], key, "unsupported rival read")
                    claims.add(response)
            else:
                need(turn["response"] == "", key, "private feeling cannot trigger a response")
            used.add(key)
            previous = end
        need(state(role["exit"], name) == current, name, "exit drops a consequence")
        exits[name] = {"performance": current, **summary["exit"][name]}
    return {k: record[k] for k in HEADER} | {
        "turns": len(used), "linked_responses": len(claims), "exit": exits}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("performance")
    parser.add_argument("adaptation")
    parser.add_argument("board")
    parser.add_argument("--exit-state", action="store_true")
    args = parser.parse_args()
    try:
        result = check(*(tactics.read(p) for p in (args.performance, args.adaptation, args.board)))
    except (OSError, ValueError) as exc:
        print(f"Performance check failed — {exc}", file=sys.stderr)
        return 1
    if args.exit_state:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Consistent records for {result['turns']} {result['basis']} turns "
              f"and {result['linked_responses']} linked responses.")
        print("Review the actual performance and opponent sightlines. No emotional reading is certified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
