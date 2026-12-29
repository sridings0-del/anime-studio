"""Replay a cut's authored physical limits against its tactics and optional acting record."""
import argparse
from copy import deepcopy
from fractions import Fraction
import json
import sys

import check_adaptation as tactics
import check_psychology as acting

need, label, fields = tactics.need, tactics.label, tactics.fields
HEADER = acting.HEADER
STATE = "reserve breath support wait injuries".split()
COMMON = "frame kind evidence breath support".split()
EXTRA = {"act": ("decision", "move", "output", "adjustment"),
         "injury": ("clue", "id", "limit"), "rest": ("start", "gain", "price"),
         "relief": ("clue", "id", "rule")}


def count(n, where, low=0):
    need(type(n) is int and n >= low, where, f"expected integer >= {low}")
    return n


def limits(rule, name):
    fields(rule, ("power", "frames_per_point", "moves"), name)
    power = rule["power"]
    need(isinstance(power, list) and len(power) >= 2, name, "power by reserve required")
    for p in power:
        count(p, name)
    need(power == sorted(power), name, "reserve curve runs backwards")
    count(rule["frames_per_point"], name, 1)
    moves = rule["moves"]
    need(isinstance(moves, dict) and moves, name, "missing move list")
    for key, move in moves.items():
        label(key, name)
        fields(move, ("cost", "minimum", "reset"), key)
        for n in move.values():
            count(n, key)
        need(move["cost"] < len(power) and move["minimum"] <= power[-1],
             key, "move exceeds fresh capacity")


def restriction(key, v, rule):
    label(key, "injury")
    fields(v, ("site", "sign", "blocks", "cap", "delay"), key)
    for k in ("site", "sign"):
        label(v[k], key)
    blocks = v["blocks"]
    need(isinstance(blocks, list) and all(isinstance(m, str) and m in rule["moves"] for m in blocks)
         and len(blocks) == len(set(blocks)), key, "invalid blocked move")
    need(count(v["cap"], key) <= rule["power"][-1], key, "invalid injury cap")
    count(v["delay"], key)
    need(blocks or v["delay"] or v["cap"] < rule["power"][-1], key, "no physical consequence")


def state(s, rule, who):
    fields(s, STATE, who)
    for k in ("breath", "support"):
        label(s[k], who)
    count(s["wait"], who)
    need(count(s["reserve"], who) < len(rule["power"]), who, "reserve out of range")
    need(isinstance(s["injuries"], dict), who, "injuries must be an object")
    for k, v in s["injuries"].items():
        restriction(k, v, rule)


def ceiling(s, rule):
    return min([rule["power"][s["reserve"]]] + [v["cap"] for v in s["injuries"].values()])


def carry(previous, board, doc, names):
    continuity = board.get("continuity", {})
    need(isinstance(continuity, dict), "board", "invalid continuity")
    if previous is None:
        need(continuity.get("mode") != "continuation", "endpoint", "supply the previous condition exit")
        return {}
    need(isinstance(previous, dict) and continuity.get("mode") == "continuation",
         "endpoint", "require a declared continuation")
    ref = [r for r in board["references"] if r.get("role") == "endpoint"
           and r.get("id") == continuity.get("source_id")]
    need(len(ref) == 1 and previous.get("schema") == "condition-exit/v1" and
         previous.get("project_id") == ref[0].get("project_id") == doc["project_id"] and
         previous.get("revision") == ref[0].get("revision") and
         previous.get("picture_id") == ref[0].get("id") and
         previous.get("fps") == doc["fps"] and
         (previous.get("basis") == "observed" or previous.get("basis") == doc["basis"]),
         "endpoint", "wrong source, project, revision, timing or basis")
    prior = previous.get("exit")
    need(isinstance(prior, dict) and set(prior) == set(names), "endpoint", "different cast")
    return prior


def check(doc, history, board, performance=None, previous=None):
    summary = tactics.check(history, board)
    if performance is not None:
        # Acting may follow one featured performer. Preserve everyone else's tactics.
        summary["exit"].update(acting.check(performance, history, board)["exit"])
    fields(doc, (*HEADER, "fighters"), "condition")
    for k in HEADER:
        need(type(doc[k]) is type(history[k]) and doc[k] == history[k], k, "different cut or basis")
    total = doc["total_frames"]
    fmt = board.get("format", {})
    need(isinstance(fmt, dict), "board", "invalid format")
    if doc["basis"] == "planned" and fmt.get("target_frames") is not None:
        need(total == fmt["target_frames"], "board", "planned duration differs")
    if fmt.get("fps") is not None:
        need(Fraction(str(fmt["fps"])) == Fraction(doc["fps"]), "board", "different frame rate")
    names = board["subjects"]
    prior = carry(previous, board, doc, names)
    choices = {x["id"]: x for x in history["decisions"]}
    clues = {x["id"]: x for x in history["clues"]}
    turns = {u["decision"]: u for p in (performance or {}).get("performances", [])
             for u in p["turns"]}
    claimed, exits, trace = set(), {}, []
    for row in tactics.rows(doc["fighters"], "fighters"):
        fields(row, ("fighter", "rules", "entry", "events", "exit"), "fighter")
        who, rule = label(row["fighter"], "fighter"), row["rules"]
        need(who in names and who not in exits, who, "wrong or repeated fighter")
        limits(rule, who)
        for k in ("entry", "exit"):
            state(row[k], rule, who + "." + k)
        if prior:
            old = prior[who]
            need(isinstance(old, dict) and old.get("condition") == row["entry"] and old.get("rules") == rule,
                 who, "physical reset or changed rules at join")
        s = deepcopy(row["entry"])
        injuries = s["injuries"]
        used_ids = set(injuries)
        last, ready, through = -1, s["wait"], -1
        for ev in tactics.rows(row["events"], who):
            kind = label(ev.get("kind"), who)
            need(kind in EXTRA, who, "unknown event")
            fields(ev, (*COMMON, *EXTRA[kind]), kind)
            f = count(ev["frame"], who)
            w = f"{who} frame {f}"
            # A contact can impose more than one limit on the commitment frame.
            need(f < total and (last < f or (last == f and kind == "injury")),
                 w, "out of order or outside picture")
            for k in ("evidence", "breath", "support"):
                label(ev[k], w)
            info = dict(fighter=who, frame=f, kind=kind, available=s["reserve"], ceiling=ceiling(s, rule))
            if kind == "act":
                move = label(ev["move"], w)
                need(move in rule["moves"], w, "move absent from current list")
                m = rule["moves"][move]
                label(ev["adjustment"], w)
                need(f >= ready, w, "still recovering")
                need(all(move not in v["blocks"] for v in injuries.values()), w, "move lost to injury")
                need(m["cost"] <= s["reserve"], w, "insufficient reserve")
                need(m["minimum"] <= count(ev["output"], w) <= info["ceiling"],
                     w, "output outside available range")
                key = ev["decision"]
                if key != "":
                    d = choices.get(label(key, w))
                    need(d and key not in claimed and d["fighter"] == who and d["commit"] == f,
                         w, "wrong decision, fighter or commit")
                    claimed.add(key)
                    through = max(through, clues[d["result"]]["seen_by"][who])
                    info.update(decision=key, tactic=d["action"])
                    if key in turns:
                        info["feeling"] = turns[key]["after"]["feeling"]
                s["reserve"] -= m["cost"]
                ready = f + m["reset"] + max((v["delay"] for v in injuries.values()), default=0)
                info.update(move=move, output=ev["output"], adjustment=ev["adjustment"])
            elif kind == "rest":
                start, gain = count(ev["start"], w), count(ev["gain"], w, 1)
                label(ev["price"], w)
                need(start > max(last, through) and start >= ready, w, "rest overlaps action or recovery")
                need(f - start + 1 >= gain * rule["frames_per_point"], w, "unearned recovery")
                s["reserve"] += gain
                need(s["reserve"] < len(rule["power"]), w, "recovery beyond capacity")
            else:
                cue = clues.get(label(ev["clue"], w))
                need(cue and cue["frame"] == f and who in cue["seen_by"], w, "missing physical cause")
                key = label(ev["id"], w)
                if kind == "injury":
                    need(key not in used_ids, w, "injury ID already used")
                    restriction(key, ev["limit"], rule)
                    injuries[key] = ev["limit"]
                    used_ids.add(key)
                    ready = max(ready, f + injuries[key]["delay"])
                else:
                    permission = f"relief/{who}/{key}"
                    refs = [r for r in board["references"] if r.get("role") == "condition-relief"
                            and r.get("id") == permission and r.get("project_id") == doc["project_id"]
                            and r.get("revision") == doc["revision"]]
                    need(key in injuries and len(refs) == 1 and
                         label(ev["rule"], w) in board.get("rules", []),
                         w, "no active injury or matching restoration rule")
                    del injuries[key]
            s.update(breath=ev["breath"], support=ev["support"])
            last = f
            trace.append(info | dict(remaining=s["reserve"], next_ceiling=ceiling(s, rule),
                                     injuries=sorted(injuries), ready=max(f, ready), breath=s["breath"],
                                     support=s["support"]))
        s["wait"] = max(0, ready - total)
        need(s == row["exit"], who, "exit loses or changes a consequence")
        exits[who] = dict(condition=s, rules=rule, ceiling=ceiling(s, rule), **summary["exit"][who])
    need(set(names) == set(exits) and claimed == set(choices), "cut", "cover every fighter and decision")
    return {k: doc[k] for k in HEADER} | dict(schema="condition-exit/v1", exit=exits,
                                             trace=sorted(trace, key=lambda x: x["frame"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("condition", "adaptation", "board"):
        parser.add_argument(name)
    parser.add_argument("--performance")
    parser.add_argument("--previous")
    parser.add_argument("--exit-state", action="store_true")
    args = parser.parse_args()
    try:
        result = check(*(tactics.read(p) if p else None for p in
                         (args.condition, args.adaptation, args.board, args.performance, args.previous)))
    except (OSError, ValueError, ZeroDivisionError) as exc:
        print(f"Condition check failed — {exc}", file=sys.stderr)
        return 1
    if args.exit_state:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Replayed {len(result['trace'])} {result['basis']} events for {len(result['exit'])} fighters.")
        print("Inspect the cut, world rules and acting separately. No approval is implied.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
