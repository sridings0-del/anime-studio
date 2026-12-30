"""Check fighter-specific movement cards and, optionally, replay selected movement beats."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

import check_adaptation as tactics
import check_condition as physical

need, label, fields, rows = tactics.need, tactics.label, tactics.fields, tactics.rows
TRAITS = "footwork defence rhythm reset tell".split()
REACTIONS = "pressure injury fatigue".split()
POSE = ("lead", "guard", "phase")
BEAT = "option decisions visible_frame evidence interrupted injury fatigue pressure".split()


def check_cards(cards, brief, study):
    """Receive a verified research handoff. Never infer a repertoire from a neighbouring card."""
    fields(cards, (*tactics.IDENTITY, "source_step", "fps", "fighters"), "movement")
    for k in (*tactics.IDENTITY, "source_step"):
        need(label(cards[k], k) == brief[k], k, "cards do not match this research handoff")
    rate = Fraction(label(cards["fps"], "fps"))
    declared = brief["format"]["fps"]
    need(rate > 0 and (declared is None or rate == Fraction(str(declared))), "fps", "check timebase")
    cast = brief["subjects"]
    group = study is None
    need(brief["source_step"] == ("ensemble-research" if group else "character-research"),
         "brief", "wrong research stage")
    out = {}
    for i, c in enumerate(rows(cards["fighters"], "cards")):
        fields(c, ("fighter", "finding", "signature", *TRAITS, *REACTIONS,
                   "fatigue_at", "options"), "card")
        name = label(c["fighter"], "fighter")
        need(i < len(cast) and cast[i] == name and name not in out, name, "cast or order differs")
        for key in ("finding", "signature", *TRAITS, *REACTIONS):
            label(c[key], name + "." + key)
        physical.count(c["fatigue_at"], name)
        if group:
            refs = [r["id"] for r in brief["references"] if r["role"] == "fighter-card"]
            need(c["finding"] == refs[i], name, "use this fighter's card reference")
        else:
            side = ("A", "B")[i]
            need(any(f["id"] == c["finding"] and f["who"] == side and f["topic"] == "movement"
                     for f in study["findings"]), name, "use this fighter's movement finding")
            repertoire = {m["id"] for m in study["abilities"] if m["who"] == side and
                          m["state"] in ("available", "conditional")}
        opts = {}
        for opt in rows(c["options"], name):
            fields(opt, ("id", "moves", "gaps", "retain", "action", "if_denied", "cost"), name)
            oid = label(opt["id"], name)
            need(oid not in opts, name, "duplicate option")
            for key in ("action", "if_denied", "cost"):
                label(opt[key], name + "." + oid)
            need(opt["retain"] in TRAITS, name, "name one surviving trait")
            moves, gaps = opt["moves"], opt["gaps"]
            need(isinstance(moves, list) and moves and isinstance(gaps, list) and
                 len(gaps) == len(moves) - 1, oid, "one gap range between successive moves")
            for move in moves:
                label(move, oid)
                need(group or move in repertoire, name, f"unavailable or borrowed move {move}")
            for pair in gaps:
                need(isinstance(pair, list) and len(pair) == 2 and
                     all(type(x) is int for x in pair) and 0 < pair[0] <= pair[1],
                     oid, "expected positive ordered frame bounds")
            opts[oid] = opt
        need("home" in opts and c["signature"] in opts["home"]["moves"],
             name, "include the signature in the preferred option")
        out[name] = (c, opts)
    need(list(out) == cast, "cards", "cover each fighter")
    return out


def compare(cards):
    """Report text collisions for a human. Similar schooling can be deliberate."""
    seen, warnings = {}, []
    for name, (c, _) in cards.items():
        for key in TRAITS + REACTIONS:
            pair = (key, " ".join(c[key].casefold().split()))
            if pair in seen:
                warnings.append(f"{seen[pair]} / {name} share {key}. Check the visible distinction.")
            seen.setdefault(pair, name)
    return warnings


def replay(cards, beats, history, board, condition, performance=None, previous=None):
    """Use the physical replay for costs, active injuries and tactical ordering."""
    prior = None
    if previous is not None:
        need(isinstance(previous, dict) and previous.get("schema") == "movement-exit/v1"
             and isinstance(previous.get("condition"), dict)
             and isinstance(previous.get("poses"), dict), "join", "use a verified movement exit")
        prior = previous["condition"]
    result = physical.check(condition, history, board, performance, prior)
    fields(beats, (*physical.HEADER, "fighters"), "movement beats")
    for k in physical.HEADER:
        need(type(beats[k]) is type(history[k]) and beats[k] == history[k], k, "different cut or basis")
    moves = {r["decision"]: r for r in result["trace"] if "decision" in r}
    plays = {p["id"]: p for p in history["decisions"]}
    cues = {c["id"]: c for c in history["clues"]}
    order, active = {}, {}
    for fighter in condition["fighters"]:
        who = fighter["fighter"]
        order[who] = []
        limits = set(fighter["entry"]["injuries"])
        for event in fighter["events"]:
            if event["kind"] == "act":
                # An unlabelled additional action also interrupts a preferred combination.
                key = event["decision"]
                order[who].append(key)
                if key:
                    active[key] = limits.copy()
            elif event["kind"] == "injury":
                limits.add(event["id"])
            elif event["kind"] == "relief":
                limits.remove(event["id"])
    seen, poses, trace = set(), {}, []
    for person in rows(beats["fighters"], "movement beats"):
        fields(person, ("fighter", "entry", "beats", "exit"), "performer")
        who = label(person["fighter"], "fighter")
        need(who in cards and who not in poses, who, "wrong or repeated performer")
        c, options = cards[who]
        for state in ("entry", "exit"):
            fields(person[state], POSE, who)
            for v in person[state].values():
                label(v, who + "." + state)
        if prior:
            need(previous["poses"].get(who) == person["entry"], who, "lead, guard or phase reset")
        poses[who] = person["exit"]
        rules = result["exit"][who]["rules"]
        need(c["fatigue_at"] < len(rules["power"]) - 1, who, "fatigue threshold must be below full")
        last = -1
        for beat in rows(person["beats"], who):
            fields(beat, BEAT, who)
            oid = label(beat["option"], who)
            need(oid in options, who, "unknown option")
            opt = options[oid]
            keys = beat["decisions"]
            need(isinstance(keys, list) and keys and all(isinstance(k, str) and k in moves and
                 moves[k]["fighter"] == who for k in keys), oid, "wrong fighter or decision")
            need(not seen.intersection(keys) and len(set(keys)) == len(keys), oid, "reused decision")
            seen.update(keys)
            start = order[who].index(keys[0])
            need(start > last and order[who][start:start+len(keys)] == keys,
                 oid, "out of order or skipped action")
            last = start + len(keys) - 1
            seq = [moves[k] for k in keys]
            frames = [r["frame"] for r in seq]
            need([r["move"] for r in seq] == opt["moves"][:len(seq)], oid, "different move sequence")
            if len(seq) < len(opt["moves"]):
                label(beat["interrupted"], oid + " interruption")
            else:
                need(beat["interrupted"] == "", oid, "complete sequence cannot be interrupted")
            gaps = [b-a for a, b in zip(frames, frames[1:])]
            for gap, (lo, hi) in zip(gaps, opt["gaps"]):
                need(lo <= gap <= hi, oid, f"{gap} frames outside {lo}–{hi}")
            visible = beat["visible_frame"]
            need(type(visible) is int and any(
                cues[plays[k]["trigger"]]["seen_by"][who] <= visible <=
                cues[plays[k]["result"]]["seen_by"][who] for k in keys),
                oid, "trait outside this decision window")
            label(beat["evidence"], oid)
            if beat["injury"] != "":
                need(label(beat["injury"], oid) in active[keys[0]], oid, "injury absent at entry")
            need(type(beat["fatigue"]) is bool and
                 beat["fatigue"] == (seq[0]["available"] <= c["fatigue_at"]),
                 oid, "fatigue differs from entry reserve")
            if beat["pressure"] != "":
                turn = label(beat["pressure"], oid)
                need(turn in keys and "feeling" in moves[turn], oid, "pressure needs a linked acting turn")
            trace.append(dict(fighter=who, option=oid, frames=frames, gaps=gaps,
                              retained=c[opt["retain"]], evidence=beat["evidence"],
                              interrupted=beat["interrupted"], visible_frame=visible,
                              fatigue=beat["fatigue"], injury=beat["injury"], pressure=beat["pressure"]))
    need(list(poses) == list(cards), "beats", "cover the cast in order")
    if previous is not None:
        need(set(previous["poses"]) == set(poses), "join", "different pose cast")
    return dict(schema="movement-exit/v1", poses=poses, condition=result,
                trace=sorted(trace, key=lambda r: r["frames"][0]),
                unscored=sorted(set(moves) - seen), warnings=compare(cards))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cards", type=Path)
    p.add_argument("handoff", type=Path)
    for item in ("selection", "study", "review", "board", "beats", "adaptation",
                 "condition", "performance", "previous"):
        p.add_argument("--" + item, type=Path)
    p.add_argument("--text", type=Path, action="append", default=[])
    p.add_argument("--exit-state", action="store_true")
    a = p.parse_args()
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "studio"))
    import combat
    brief, _, study = combat.research(a.handoff, a.selection, a.study)
    doc = tactics.read(a.cards)
    cards = check_cards(doc, brief, study)
    if a.review or a.board or a.beats:
        need(a.review and a.board, "design", "provide the review and released board")
        files = [a.cards, *a.text]
        need(len({x.name for x in files}) == len(files), "design", "duplicate attachment name")
        review = tactics.read(a.review)
        board = combat.board_input(brief, study, review, a.review.name, files)
        need(combat.canon.dump(board).encode("utf-8") == a.board.read_bytes(),
             "design", "stale board, review or movement file")
        for r in review["fighters"]:
            need(cards[r["subject"]][0]["signature"] == r["signature_id"],
                 r["subject"], "signature differs from review")
    if a.beats:
        need(a.condition and a.adaptation, "replay", "provide the physical and tactical records")
        beats = tactics.read(a.beats)
        need(isinstance(beats, dict) and beats.get("fps") == doc["fps"], "beats", "different frame rate")
        data = replay(cards, beats, tactics.read(a.adaptation), board, tactics.read(a.condition),
                      tactics.read(a.performance) if a.performance else None,
                      tactics.read(a.previous) if a.previous else None)
        if a.exit_state:
            print(json.dumps(data, ensure_ascii=False, indent=2))
            return
        print(f"Replayed {len(data['trace'])} movement beats. Unscored decisions: {data['unscored']}")
    else:
        need(not (a.condition or a.adaptation or a.performance or a.previous or a.exit_state),
             "replay", "provide movement beats")
        print(f"Checked {len(cards)} movement cards.")
    for line in compare(cards):
        print(line)
    print("Check physical execution, conditional abilities and recognition by eye. No approval is implied.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError, ZeroDivisionError, OverflowError) as exc:
        sys.exit(f"Movement check failed — {exc}")
