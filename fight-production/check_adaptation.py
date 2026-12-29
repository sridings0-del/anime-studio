"""Replay declared fighter knowledge and decisions against one verified board handoff."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

IDENTITY = ("project_id", "unit_id", "revision")
HEADER = (*IDENTITY, "source_step", "picture_id", "basis", "fps", "total_frames",
          "design_ref", "fighters", "clues", "decisions", "traps")
KINDS = {"probe", "pattern", "bait", "exploit", "counter", "revision"}
AXES = {"timing", "range", "target", "rhythm", "route", "guard", "resource", "commitment"}
CHOICE = ("id fighter kind prior trigger prediction commit axis before action "
          "result cost alternative after").split()
EMPTY = {"unknown", "pending", "tbd", "untested", "?", "-", "n/a"}


def need(ok, where, why):
    if not ok:
        raise ValueError(f"{where} — {why}")


def label(s, where):
    need(isinstance(s, str) and s and s == s.strip() and s.casefold() not in EMPTY,
         where, "missing or placeholder text")
    return s


def unique(pairs):
    obj = {}
    for key, v in pairs:
        need(key not in obj, key, "duplicate JSON key")
        obj[key] = v
    return obj


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def fields(obj, keys, where):
    need(isinstance(obj, dict) and set(obj) == set(keys), where, "check missing or extra fields")


def rows(items, name, optional=False):
    need(isinstance(items, list) and (optional or items), name, "check list")
    for i, r in enumerate(items, 1):
        need(isinstance(r, dict), f"{name} {i}", "expected an object")
        yield r


def state(v, key):
    fields(v, ("belief", "tactic"), key)
    for x in v.values():
        label(x, key)
    return v


def check(data, board):
    fields(data, HEADER, "record")
    for k in (*IDENTITY, "source_step", "picture_id", "basis", "fps", "design_ref"):
        label(data[k], k)
    need(isinstance(board, dict) and board.get("schema") == "studio-input/v1" and
         board.get("source_step") == "combat-design-review" and
         all(board.get(k) == data[k] for k in IDENTITY), "board", "wrong identity or stage")
    refs = [x for x in rows(board.get("references"), "references")
            if x.get("role") == "combat-design-pass"]
    need(len(refs) == 1 and refs[0].get("id") == data["design_ref"] and
         all(refs[0].get(k) == data[k] for k in ("project_id", "revision")),
         "board", "stale or missing design reference")
    need(data["basis"] in ("planned", "observed"), "basis", "choose planned or observed")
    try:
        rate = Fraction(data["fps"])
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid fps") from exc
    total = data["total_frames"]
    need(rate > 0 and type(total) is int and total > 0, "record", "invalid timebase")

    def frame(x, key):
        need(type(x) is int and 0 <= x < total, key, "frame outside picture")
        return x

    cast, expected = {}, {}
    for person in rows(data["fighters"], "fighters"):
        fields(person, ("name", "signature", "limit", "entry", "exit"), "fighter")
        name = label(person["name"], "name")
        need(name not in cast and name != "@world", name, "duplicate or reserved fighter")
        for k in ("signature", "limit"):
            label(person[k], name)
        cast[name] = state(person["entry"], name)
        expected[name] = state(person["exit"], name)
    need(len(cast) >= 2 and list(cast) == board.get("subjects"), "board", "fighter order or cast differs")

    clues = {}
    for c in rows(data["clues"], "clues"):
        fields(c, "id exchange source signal frame seen_by viewer_frame evidence".split(), "clue")
        key = label(c["id"], "clue id")
        need(key not in clues, key, "duplicate clue")
        for k in ("source", "exchange", "signal", "evidence"):
            label(c[k], key)
        need(c["source"] in cast or c["source"] == "@world", key, "invalid source")
        when = frame(c["frame"], key)
        seen = c["seen_by"]
        need(isinstance(seen, dict) and seen.keys() <= cast.keys(), key, "invalid observer")
        for t in seen.values():
            need(frame(t, key) >= when, key, "seen before it happens")
        if c["viewer_frame"] is not None:
            need(frame(c["viewer_frame"], key) >= when, key, "viewer sees future event")
        clues[key] = c

    def clue(key, where):
        need(label(key, where) in clues, where, "missing clue")
        return clues[key]

    plays, ready = {}, {}
    for d in rows(data["decisions"], "decisions"):
        fields(d, CHOICE, "decision")
        key = label(d["id"], "decision id")
        need(key not in plays, key, "duplicate decision")
        for k in ("fighter", "kind", "prediction", "axis", "action", "cost", "alternative"):
            label(d[k], key + "." + k)
        who, kind = d["fighter"], d["kind"]
        need(who in cast and kind in KINDS and d["axis"] in AXES, key, "unknown actor, kind or axis")
        at = frame(d["commit"], key)
        need(ready.get(who, -1) < at, key, "earlier result unavailable at commitment")
        need(state(d["before"], key) == cast[who], key, "stale belief or tactic")
        new = state(d["after"], key)
        need(new != cast[who], key, "nothing learned or changed")
        event = clue(d["trigger"], key)
        result = clue(d["result"], key)
        history = d["prior"]
        need(isinstance(history, list) and all(isinstance(x, str) for x in history)
             and len(history) == len(set(history)) and d["trigger"] not in history,
             key, "prior evidence must be distinct")
        past = [clue(x, key) for x in history]
        for proof in past + [event]:
            need(who in proof["seen_by"] and proof["seen_by"][who] < at, key,
                 f"{who} lacks {proof['id']} before committing")
        if kind == "pattern":
            need(len(past) >= 2 and len({p["exchange"] for p in past}) == len(past)
                 and len({(p["source"], p["signal"]) for p in past}) == 1
                 and past[0]["source"] in cast and past[0]["source"] != who
                 and len({p["frame"] for p in past}) == len(past)
                 and all(p["seen_by"][who] < event["frame"] and p["exchange"] != event["exchange"]
                         for p in past),
                 key, "pattern needs distinct earlier occurrences of one rival signal")
        if kind in ("revision", "exploit", "bait"):
            need(past, key, "supply the earlier evidence")
        need(result["frame"] >= at and who in result["seen_by"], key, "unearned outcome")
        ready[who] = result["seen_by"][who]
        cast[who] = new
        plays[key] = d
    need(ready.keys() == cast.keys(), "decisions", "cover each fighter")
    for name in cast:
        need(cast[name] == expected[name], name, "exit belief or tactic differs")

    paired = set()
    for link in rows(data["traps"], "traps", optional=True):
        fields(link, ("bait", "offer", "response", "branch", "follow"), "trap")
        key = label(link["bait"], "bait")
        need(key in plays and plays[key]["kind"] == "bait" and key not in paired,
             key, "invalid or repeated bait link")
        bait = plays[key]
        owner = bait["fighter"]
        offer, reply = (clue(link[k], key) for k in ("offer", "response"))
        need(offer["source"] == owner and offer["frame"] >= bait["commit"]
             and offer["frame"] < reply["frame"] and reply["id"] == bait["result"],
             key, "offer must lead to the recorded response")
        rival = reply["source"]
        need(rival in cast and rival != owner and rival in offer["seen_by"]
             and offer["seen_by"][rival] < reply["frame"], key, "rival missed the offer")
        need(link["branch"] in ("taken", "declined"), key, "select the observed branch")
        follow = label(link["follow"], key)
        need(follow in plays and plays[follow]["fighter"] == owner
             and plays[follow]["trigger"] == reply["id"]
             and plays[follow]["before"] == bait["after"]
             and plays[follow]["commit"] > reply["seen_by"][owner],
             key, "follow-up must use the rival response")
        if link["branch"] == "declined":
            need(plays[follow]["kind"] in ("probe", "revision"), key, "show the fallback after refusal")
        paired.add(key)
    need(paired == {k for k, d in plays.items() if d["kind"] == "bait"},
         "traps", "every bait needs an offer, response and follow-up")
    return {k: data[k] for k in (*IDENTITY, "source_step", "picture_id", "basis", "fps", "design_ref")} | {
        "last_frame": total - 1, "decisions": len(plays), "traps": len(paired), "exit": cast}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record")
    parser.add_argument("board")
    parser.add_argument("--exit-state", action="store_true")
    args = parser.parse_args()
    try:
        out = check(read(args.record), read(args.board))
    except (OSError, ValueError) as exc:
        print(f"Adaptation check failed — {exc}", file=sys.stderr)
        return 1
    if args.exit_state:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"Consistent declarations for {out['decisions']} {out['basis']} decisions and {out['traps']} traps.")
        print("Check the actual performance, visibility, timing and story separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
