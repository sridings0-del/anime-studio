"""Replay an authored two-person contact sheet against the current cut. No solver or release."""
import argparse
from copy import deepcopy
import json
import sys

import check_condition as physical
import check_mechanics as mechanics

timing = physical.tactics
need, label, fields, rows = timing.need, timing.label, timing.fields, timing.rows
count, HEADER = physical.count, physical.HEADER
EVENT = ("frame actor phase decision answers use via release convert take poses recovery "
         "action reaction evidence").split()
PHASES = set("entry parry trap grip clinch grapple joint turn save launch flight land recover counter release".split())
HANDS = {"L", "R"}
ARMS = {"wrist", "forearm", "elbow", "sleeve", "upper", "hand"}
SITES = {s+"."+p for s in HANDS for p in ARMS | {"shoulder", "lapel"}} | {"chest", "back", "waist"}
KINDS = {"parry", "frame", "trap", "grip", "joint"}
CONTROL = {"grip", "trap", "joint"}
GROUNDED = {"L", "R", "both", "knee", "ground", "postL", "postR"}


def names(v, w):
    need(isinstance(v, list), w, "list required")
    for key in v:
        label(key, w)
    need(len(set(v)) == len(v), w, "duplicate item")
    return set(v)


def pose_check(poses, cast, w):
    fields(poses, cast, w)
    for p in poses.values():
        fields(p, ("base", "balance", "mark"), w)
        base, balance = label(p["base"], w), label(p["balance"], w)
        label(p["mark"], w)
        need((base in GROUNDED and balance in ("set", "pressed", "broken", "down", "gathering"))
             or base == balance == "air", w, "base and balance disagree")
        need(balance != "down" or base in ("ground", "knee", "postL", "postR"),
             w, "show the landing support")
        need(base != "ground" or balance in ("down", "gathering"), w, "standing on a fallen base")
    need(sum(p["balance"] == "air" for p in poses.values()) <= 1, w, "unsupported double flight")


def contact(h, cast, w):
    fields(h, ("id", "owner", "hand", "site", "kind"), w)
    for v in h.values():
        label(v, w)
    need(h["owner"] in cast and h["hand"] in HANDS and h["site"] in SITES and
         h["kind"] in KINDS, w, "unknown contact endpoint or kind")
    if h["kind"] in ("joint", "trap", "parry"):
        need(h["site"].split(".")[-1] in ARMS, w, "contact requires an arm site")
    return h["id"]


def mate(cast, who):
    return cast[1] if who == cast[0] else cast[0]


def occupied(active, poses, cast, w):
    """A held arm can keep its old grasp but cannot start a free action."""
    busy = {n: set() for n in cast}
    owners, sites = set(), set()
    for h in active.values():
        contact(h, cast, w)
        a, hand, site = h["owner"], h["hand"], h["site"]
        b = mate(cast, a)
        need((a, hand) not in owners and (b, site) not in sites, w, "hand or receiving patch used twice")
        owners.add((a, hand))
        sites.add((b, site))
        busy[a].add(hand)
        if h["kind"] in CONTROL and site.split(".")[-1] in ARMS:
            busy[b].add(site[0])
    for n in cast:
        base = poses[n]["base"]
        if base.startswith("post"):
            need(base[-1] not in busy[n], w, "cannot post on an occupied hand")
            busy[n].add(base[-1])
    return busy


def state(s, cast, w):
    fields(s, ("poses", "wait", "holds"), w)
    pose_check(s["poses"], cast, w)
    fields(s["wait"], cast, w)
    for v in s["wait"].values():
        count(v, w)
    active = {}
    for h in rows(s["holds"], w, optional=True):
        key = contact(h, cast, w)
        need(key not in active, w, "duplicate contact ID")
        active[key] = deepcopy(h)
    occupied(active, s["poses"], cast, w)
    return active


def movement(phase, actor, other, old, new, driving, recovery, w):
    """For a throw the actor is the driver. The landing actor is the one who fell."""
    for n, p in new.items():
        before, after = old[n]["balance"], p["balance"]
        if before == "air":
            need(after == "air" or (phase == "land" and n == actor and after == "down"),
                 w, "flight needs a landing")
        elif after == "air":
            need(phase == "launch" and n == other, w, "flight without launch")
        if before != "down" and after == "down":
            need(phase == "land" and actor == n and before in ("broken", "air"),
                 w, "landing needs lost support")
        if before == "down" and after != "down":
            need(phase == "recover" and n == actor and after == "gathering", w, "get up through recovery")
        if before == "gathering" and after != "gathering":
            need(phase == "recover" and n == actor and after == "set", w, "show the recovered base")
        if before != "gathering" and after == "gathering":
            need(before == "down", w, "gathering needs a prior fall")
    if phase in ("turn", "launch"):
        need(driving and old[actor]["balance"] in ("set", "pressed") and
             new[actor]["balance"] in ("set", "pressed"), w, "throw needs an established hold and support")
        if phase == "turn":
            need(old[other]["balance"] in ("pressed", "broken") and
                 new[other]["balance"] in ("pressed", "broken"), w, "show contested balance")
        else:
            need(old[other]["balance"] == "broken" and new[other]["balance"] == "air",
                 w, "show lost balance before launch")
    if phase == "save":
        need(old[actor]["balance"] in ("pressed", "broken") and new[actor]["balance"] == "set",
             w, "save needs threatened then restored support")
    if phase == "flight":
        need(old[actor]["balance"] == new[actor]["balance"] == "air", w, "wrong flight actor")
    if phase == "land":
        need(old[actor]["balance"] in ("air", "broken") and new[actor]["balance"] == "down"
             and recovery.get(actor, 0) > 0, w, "landing needs lost support, ground and a wait")
    if phase == "recover":
        need((old[actor]["balance"], new[actor]["balance"]) in
             (("down", "gathering"), ("gathering", "set")), w, "show the recovery transition")


def check(doc, board, condition, adaptation, performance=None, previous=None, strikes=None):
    prior = None
    if previous is not None:
        need(isinstance(previous, dict) and previous.get("schema") == "contact-exit/v1" and
             isinstance(previous.get("condition"), dict), "join", "supply the previous contact report")
        prior = previous["condition"]
        for k in HEADER:
            need(k in prior and type(previous.get(k)) is type(prior[k]) and previous[k] == prior[k], "join", "inconsistent report identity")
    result = physical.check(condition, adaptation, board, performance, prior)
    fields(doc, (*HEADER, "entry", "events", "exit", "strike_hands"), "contact sheet")
    for k in HEADER:
        need(type(doc[k]) is type(result[k]) and doc[k] == result[k], k, "different cut or basis")
    cast, total = board["subjects"], doc["total_frames"]
    need(len(cast) == 2, "cast", "use a two-person exchange")
    active = state(doc["entry"], cast, "entry")
    state(doc["exit"], cast, "exit")
    if prior is not None:
        state(previous.get("exit"), cast, "previous exit")
        need(previous["exit"] == doc["entry"], "join", "grip, support or recovery changed at cut")
    poses, until = doc["entry"]["poses"], doc["entry"]["wait"].copy()
    busy0 = occupied(active, poses, cast, "entry")
    start_free = {n: sorted(HANDS - busy0[n]) for n in cast}
    plays = {d["id"]: d for d in adaptation["decisions"]}
    clues = {c["id"]: c for c in adaptation["clues"]}
    acts = {(e["fighter"], e["frame"]): e.get("decision", "") for e in result["trace"] if e["kind"] == "act"}
    used, marked, linked, trace = set(active), set(), set(), []
    last, born = -1, {k: -1 for k in active}
    frame_busy = None
    for row in rows(doc["events"], "contact changes"):
        fields(row, EVENT, "event")
        at = count(row["frame"], "frame")
        w = f"frame {at}"
        a, phase = label(row["actor"], w), label(row["phase"], w)
        need(a in cast and phase in PHASES, w, "unknown actor or phase")
        b = mate(cast, a)
        need(last <= at < total and (a, at) not in marked, w, "order, duplicate actor or duration")
        marked.add((a, at))
        if last != at:
            frame_busy = occupied(active, poses, cast, w)
        last = at
        for name in ("action", "reaction", "evidence"):
            label(row[name], w)
        nxt, rec = row["poses"], row["recovery"]
        pose_check(nxt, cast, w)
        need(isinstance(rec, dict) and rec.keys() <= poses.keys(), w, "unknown recovery owner")
        for delay in rec.values():
            count(delay, w, 1)
        key, answer = row["decision"], row["answers"]
        need(key == acts.get((a, at), ""), w, "wrong decision or commitment frame")
        if key:
            linked.add(key)
        if phase == "counter" or answer != "" or (key and plays[key]["kind"] == "counter"):
            rival = plays.get(label(answer, w))
            play = plays.get(label(key, w))
            need(play and rival and rival["fighter"] == b and rival["commit"] < at,
                 w, "counter needs an earlier rival decision")
            cue = clues[play["trigger"]]
            need(cue["source"] == b and rival["commit"] <= cue["frame"] and
                 (cue["id"] == rival["result"] or cue["frame"] <= clues[rival["result"]]["frame"]),
                 w, "counter trigger outside the rival action")
        if (a, at) in acts:
            need(at >= until[a] and poses[a]["balance"] not in ("air", "down", "gathering"),
                 w, "commitment before physical return")
        release, via, free = (names(row[k], w) for k in ("release", "via", "use"))
        if free:
            need(at >= until[a], w, "new arm action during contact recovery")
        changes = row["convert"]
        need(isinstance(changes, dict) and changes.keys() <= active.keys() and
             release <= active.keys() and via <= active.keys(), w, "unknown or expired contact")
        need(not release.intersection(changes) and all(born[k] < at for k in release | via | changes.keys()),
             w, "contact needs a prior drawing")
        need(all(active[k]["owner"] == a for k in via | changes.keys()), w, "borrowed a rival hold")
        driving = any(active[k]["kind"] in CONTROL for k in via)
        movement(phase, a, b, poses, nxt, driving, rec, w)
        if phase == "recover" and nxt[a]["balance"] == "set":
            need(at >= until[a], w, "reset before recovery")
        busy = occupied(active, poses, cast, w)
        need(free <= HANDS and not ((busy[a] | frame_busy[a]) & free), w, "occupied or unknown free arm")
        old = deepcopy(active)
        for k in release:
            del active[k]
        for k, mode in changes.items():
            need(mode != active[k]["kind"], w, "unchanged contact")
            active[k]["kind"] = mode
        added = set()
        for h in rows(row["take"], w, optional=True):
            k = contact(h, cast, w)
            need(k not in used and h["owner"] == a and h["hand"] in free, w, "new grip needs fresh ID and free hand")
            used.add(k)
            added.add(k)
            active[k] = deepcopy(h)
            born[k] = at
        blocked = occupied(active, nxt, cast, w)
        touched = added | changes.keys()
        if phase in ("parry", "trap", "grip", "joint"):
            need(phase in [active[k]["kind"] for k in touched], w, "show the named contact")
        if phase in ("clinch", "grapple"):
            need(any(h["kind"] in CONTROL | {"frame"} for h in active.values()), w, "missing body connection")
        if phase == "release":
            need(release, w, "empty release")
        need(release or touched or via or free or poses != nxt or rec or key or phase == "flight",
             w, "no visible change")
        for n, delay in rec.items():
            until[n] = max(until[n], at + delay)
        poses = nxt
        trace.append({**deepcopy(row), "holds": list(deepcopy(active).values()),
                      "free": {n: sorted(HANDS - blocked[n]) for n in cast}, "ready": until.copy(),
                      "ended": [old[k] for k in sorted(release)]})
    check_windows(doc, condition, trace, marked)
    end = dict(holds=list(active.values()), poses=poses, wait={n: max(0, until[n] - total) for n in cast})
    need(end == doc["exit"], "exit", "lost contact, posture or wait")
    check_strikes(doc, strikes, board, condition, adaptation, performance, prior, trace, cast)
    return {k: doc[k] for k in HEADER} | dict(schema="contact-exit/v1", condition=result,
            entry=doc["entry"], entry_free=start_free, trace=trace, exit=end,
            unlinked=sorted(set(plays) - linked))


def check_windows(doc, condition, trace, marked):
    """Look between drawings, including a late recovery or a carried-in pin."""
    span = trace[0]["frame"], trace[-1]["frame"]
    total = doc["total_frames"]
    first = dict(frame=0, **doc["entry"], ready=doc["entry"]["wait"])
    steps = [first, *trace]
    for row, after in zip(steps, steps[1:] + [dict(frame=total)]):
        lo, hi = row["frame"], after["frame"]
        for record in condition["fighters"]:
            n = record["fighter"]
            tied = bool(row["holds"]) or row["poses"][n]["balance"] != "set"
            for e in record["events"]:
                f = e["frame"]
                if e["kind"] == "act" and lo <= f < hi and (n, f) not in marked:
                    need(not tied and not span[0] <= f <= span[1],
                         f"{n} frame {f}", "missing effort inside contact")
                    need(f >= row["ready"][n], n, "unmarked effort during recovery")
                if e["kind"] == "rest" and max(lo, e["start"]) < min(hi, f+1):
                    need(not tied and max(lo, e["start"]) >= row["ready"][n],
                         n, "rest overlaps pressure, contact or recovery")


def check_strikes(doc, strikes, board, condition, adaptation, performance, prior, trace, cast):
    hands = doc["strike_hands"]
    if strikes is None:
        need(hands == {}, "strikes", "supply the mechanics record")
        return
    mechanics.check(strikes, board, condition, adaptation, performance, prior)
    fields(hands, [s["id"] for s in strikes["strikes"]], "strike hands")
    for s in strikes["strikes"]:
        arm, who = hands[s["id"]], s["actor"]
        need(arm in ("L", "R", "other"), s["id"], "declare the striking arm or other")
        if arm == "other":
            continue
        before, touch = s["commit"], s["encounter"]
        prev = doc["entry"]
        for change in trace:
            if change["frame"] >= before:
                break
            prev = change
        used = occupied({h["id"]: h for h in prev["holds"]}, prev["poses"], cast, s["id"])
        need(arm not in used[who], s["id"], "strike starts with occupied arm")
        for r in trace:
            if (r["phase"] == "parry" and r["frame"] == touch and
                    r["actor"] == s["receiver"] and s["outcome"] == "block"):
                need(any(h["kind"] == "parry" and h["owner"] == r["actor"] and h["site"][0] == arm
                         for h in r["holds"]), s["id"], "parry on wrong side")
            if before <= r["frame"] < touch:
                need(arm in r["free"][who], s["id"], "strike arm tied before encounter")
            if r["frame"] == before and r["actor"] == who:
                need(arm in r["use"], s["id"], "different striking hand")
            if before <= r["frame"] <= touch:
                for h in r["take"]:
                    if h["owner"] != who and h["site"].split(".")[-1] in ARMS and h["site"][0] == arm:
                        need(r["frame"] == touch and s["outcome"] == "block" and
                             s["receiver"] == h["owner"], s["id"], "interception conflicts with strike")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for k in ("contact", "board", "condition", "adaptation"):
        cli.add_argument(k)
    for k in ("performance", "previous", "mechanics"):
        cli.add_argument("--"+k)
    a = cli.parse_args()
    report = check(*(timing.read(p) if p else None for p in
                   (a.contact, a.board, a.condition, a.adaptation, a.performance, a.previous, a.mechanics)))
    print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, ZeroDivisionError, OverflowError) as exc:
        sys.exit(f"Contact check failed — {exc}")
