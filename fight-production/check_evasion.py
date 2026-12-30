"""Check declared evasion against the same threat, without the move and a drawing later."""
import argparse
import json
import math
import sys

import check_contact as contact
import check_mechanics as mechanics

physics, timing = mechanics.physical, mechanics.timing
need, fields, label, rows = timing.need, timing.fields, timing.label, timing.rows
HEADER, count, number = physics.HEADER, physics.count, mechanics.number
PASS = ("strike defence move read outcome near_m graze_m ready brush counter "
        "route cost next_threat evidence nearby pins samples").split()
FEET = ("left", "right")


def delta(x, y):
    return [a-b for a, b in zip(x, y)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def sweep(track, radius):
    """Closest gap and first zero crossing for linear relative motion, in local frames."""
    best, at, entry, segment = math.inf, None, None, None
    for i, (a, b) in enumerate(zip(track, track[1:])):
        d = delta(b, a)
        n = dot(d, d)
        u = max(0., min(1., -dot(a, d)/n)) if n else 0.
        dist = math.hypot(*(v+u*w for v, w in zip(a, d)))
        if dist < best:
            best, at, segment = dist, i+u, i
        if entry is None and dist <= radius:
            if math.hypot(*a) <= radius:
                entry = float(i)
            else:
                # Solve on the entire line, then clamp to this sample interval.
                mid = -dot(a, d)/n
                disc = mid*mid - (dot(a, a)-radius*radius)/n
                entry = i+max(0., min(1., mid-math.sqrt(max(0., disc))))
    return best-radius, at, entry, segment


def passage(pts, refs, radius, error):
    """Three trials on the marked patch. Shift only the evasive displacement."""
    need(len(pts) == len(refs) >= 3, "path", "matched tracks required")
    relative = [delta(p["tip"], p["target"]) for p in pts]
    baseline = [delta(p["tip"], r) for p, r in zip(pts, refs)]
    offset = [delta(p["target"], r) for p, r in zip(pts, refs)]
    delayed = [delta(v, prev) for v, prev in zip(baseline, [[0., 0., 0.]] + offset[:-1])]
    gap, at, entry, seg = sweep(relative, radius)
    plain, _, deadline, _ = sweep(baseline, radius)
    later = sweep(delayed, radius)[0]
    start = pts[0]["frame"]
    need(plain < -error and deadline is not None, "path", "original route was never convincingly threatened")
    need(math.hypot(*relative[0]) > radius+error and math.hypot(*relative[-1]) > radius+error
         and 0 < at < len(pts)-1, "path", "include approach and separation")
    need(abs(gap) > error, "path", "uncertain contact inside measurement error")
    # A glancing pass continues across the surface. A shallow stop and reversal is not enough.
    lo, hi = math.ceil(at)-1, math.floor(at)+1
    # Require motion on both sides of the entire contact, even at a fractional minimum.
    while lo > 0 and math.hypot(*relative[lo]) <= radius+error:
        lo -= 1
    while hi < len(relative)-1 and math.hypot(*relative[hi]) <= radius+error:
        hi += 1
    tangent = delta(relative[hi], relative[lo])
    normal = [a+(at-seg)*(b-a) for a,b in zip(relative[seg], relative[seg+1])]
    before, after = delta(normal, relative[lo]), delta(relative[hi], normal)
    through = (dot(before, after) > 0 and math.hypot(*tangent) > error
               and abs(dot(tangent, normal)) < math.hypot(*tangent)*math.hypot(*normal)*.5)
    return dict(gap_m=gap, closest=start+at, contact=None if entry is None else start+entry,
                reference_gap_m=plain, reference_contact=start+deadline, delayed_gap_m=later,
                one_frame_late=None if gap < 0 or abs(later) <= error else later < 0,
                glancing_path=through)


def support(item, strike, key):
    pts = strike["samples"]
    data = list(rows(item["samples"], key))
    need(len(data) == len(pts), key, "missing defence samples")
    refs = []
    for p, q in zip(pts, data):
        fields(q, ("frame", "reference", *FEET), key)
        need(count(q["frame"], key) == p["frame"], key, "different sample frame")
        for k in ("reference", *FEET):
            v = q[k]
            need(isinstance(v, list) and len(v) == 3, key, "world XYZ required")
            for x in v:
                number(x, key)
        refs.append(q["reference"])
    start, end = pts[0]["frame"], pts[-1]["frame"]
    tol = strike["measurements"]["pin_error"]
    pins = {k: set() for k in FEET}
    for p in rows(item["pins"], key):
        fields(p, ("point", "first", "last"), key)
        foot, first, last = p["point"], count(p["first"], key), count(p["last"], key)
        need(foot in FEET and start <= first < last <= end, key, "invalid defensive pin")
        for i in range(first, last+1):
            need(math.dist(data[first-start][foot], data[i-start][foot]) <= tol+1e-9,
                 f"{key} frame {i}", "support slides")
            pins[foot].add(i)
    return refs, pins


def path_check(item, s, start):
    key, pts, lim = s["id"], s["samples"], s["measurements"]
    refs, pins = support(item, s, key)
    err = lim["contact_error"]
    near = number(item["near_m"], "near_m", True)
    shallow = item["graze_m"]
    if shallow is not None:
        number(shallow, "graze_m", True)
    need(near > err and (shallow is None or
         err < shallow <= lim["compression"] and shallow < lim["target_radius"]),
         key, "bad clearance or graze tolerance")
    origin, encounter = s["load"], s["encounter"]
    off = [delta(p["target"], r) for p,r in zip(pts, refs)]
    first = next((origin+i for i, v in enumerate(off) if math.hypot(*v) > err), None)
    need(origin < start <= encounter and first == start, key, "first departure must match defence commitment")
    result = passage(pts, refs, lim["tip_radius"] + lim["target_radius"], err)
    need(start-1 < result["reference_contact"], key, "departure after reference contact")
    gap = result["gap_m"]
    if lim["guard_radius"] is not None:
        guard = [delta(p["tip"], p["guard"]) for p in pts]
        guard_gap = sweep(guard, lim["tip_radius"] + lim["guard_radius"])[0]
        need(guard_gap > gap+err, key, "guard is as close or closer than marked target")
    nearby = {}
    for patch in rows(item["nearby"], key, optional=True):
        fields(patch, ("patch", "radius_m", "centres"), key)
        site = label(patch["patch"], key)
        radius = number(patch["radius_m"], site, True)
        centres = patch["centres"]
        need(site not in nearby and isinstance(centres, list) and len(centres) == len(pts),
             key, "duplicate or incomplete nearby track")
        for point in centres:
            need(isinstance(point, list) and len(point) == 3, site, "world XYZ required")
            for x in point:
                number(x, site)
        track = [delta(p["tip"], q) for p, q in zip(pts, centres)]
        distance = sweep(track, lim["tip_radius"] + radius)[0]
        need(distance > max(err, gap + err), site, "nearby surface touches or competes for closest approach")
        nearby[site] = round(distance, 6)
    result["nearby_gaps_m"] = nearby
    if gap < 0:
        need(result["contact"] is not None and math.ceil(result["contact"]-1e-9) == encounter,
             key, "wrong first brush frame")
        need(s["outcome"] == "hit" and shallow is not None and -gap+err <= shallow and result["glancing_path"],
             key, "requires a shallow travelling contact")
        need(count(item["brush"], key) == encounter and s["impact"] is None,
             key, "graze needs a brush at touch and no full impact")
        expected = "graze"
    else:
        need(s["outcome"] == "miss" and item["brush"] is None, key, "clearance cannot carry contact")
        need(abs(gap-near) > err, key, "uncertain near band edge")
        expected = "near" if gap <= near else "clear"
    need(item["outcome"] == expected, key, "wrong clearance class")
    move = item["move"]
    need(move in ("slip", "duck", "weave", "step", "pivot"), key, "unknown movement")
    event = encounter-origin
    # Axes for this check are fixed at entry, with Y up and Z lateral.
    if move == "slip":
        need(abs(off[event][2]) > err, key, "missing lateral slip")
    if move in ("duck", "weave"):
        need(off[event][1] < -err, key, "missing level change")
    if move == "weave":
        # The crossing should take place below the original level and lead to a rise.
        def crossing():
            for i in range(start-origin, len(off)-1):
                u, v = off[i], off[i+1]
                if u[2]*v[2] > 0 or u[2] == v[2] or max(u[1],v[1]) >= -err:
                    continue
                sign = 1 if v[2] > u[2] else -1
                if (any(q[2]*sign < -err for q in off[start-origin:min(i,event)+1]) and
                    any(q[2]*sign > err and q[1] > off[event][1]+err for q in off[max(i,event)+1:])):
                    return True
            return False
        need(crossing(), key, "weave needs a low crossing and opposite rise")
    if move in ("step", "pivot"):
        feet, tol = item["samples"], lim["pin_error"]
        def travels(k):
            return any(math.dist(feet[start-origin-1][k], feet[f-origin][k]) > tol
                       for f in range(start, min(item["ready"], pts[-1]["frame"])+1))
        need(any(travels(k) for k in FEET), key, "no travelling foot")
        if move == "pivot":
            need(any(set(range(start-1, encounter+1)) <= pins[k] and not travels(k) for k in FEET),
                 key, "pivot lacks a fixed point")
    need(any(encounter in p for p in pins.values()), key, "no marked support at encounter")
    return result, pins


def check(doc, strikes, board, condition, adaptation, performance=None, contacts=None, previous=None):
    """Replay the existing tactical, physical and optional sustained-contact records first."""
    contact_report = None
    if contacts is not None:
        contact_report = contact.check(contacts, board, condition, adaptation, performance, previous, strikes)
        prior = previous["condition"] if previous else None
        physical = contact_report["condition"]
    else:
        prior = previous
        if isinstance(prior, dict) and prior.get("schema") == "contact-exit/v1":
            need(isinstance(prior.get("exit"), dict) and prior["exit"].get("holds")==[]
                 and not any(prior["exit"].get("wait", {}).values())
                 and all(p.get("balance") == "set" for p in prior["exit"].get("poses", {}).values()),
                 "join", "continue unresolved contact on the contact sheet")
        if isinstance(prior, dict) and prior.get("schema") in ("movement-exit/v1", "contact-exit/v1"):
            prior = prior.get("condition")
        physical = physics.check(condition, adaptation, board, performance, prior)
    measured = mechanics.check(strikes, board, condition, adaptation, performance, prior)
    fields(doc, (*HEADER, "passes"), "evasion")
    for k in HEADER:
        need(type(doc[k]) is type(measured[k]) and doc[k] == measured[k], k, "different cut or basis")
    total = doc["total_frames"]
    incoming = {s["id"]:s for s in strikes["strikes"]}
    plays = {d["id"]:d for d in adaptation["decisions"]}
    clues = {e["id"]:e for e in adaptation["clues"]}
    acts = [v for v in physical["trace"] if v["kind"] == "act"]
    effort = {v["decision"]:v for v in acts if "decision" in v}
    seen, defences, replies, report = set(), set(), set(), []
    for e in rows(doc["passes"], "passes"):
        fields(e, PASS, "pass")
        key, move = label(e["strike"], "strike"), label(e["defence"], "defence")
        need(key in incoming and key not in seen and move in plays and move not in defences,
             key, "unknown or repeated pairing")
        seen.add(key)
        defences.add(move)
        for k in ("route", "cost", "next_threat", "evidence"):
            label(e[k], key+"."+k)
        s, d = incoming[key], plays[move]
        who, attacker = s["receiver"], s["actor"]
        need(d["fighter"] == who and who != "@prop" and s["outcome"] != "block",
             key, "wrong defender or an interception")
        start, event = d["commit"], s["encounter"]
        cue = clues[d["trigger"]]
        need(cue["source"] == attacker and clues[d["result"]]["frame"] >= event,
             key, "check attacking cue and outcome time")
        if e["read"] == "prediction":
            need(start < s["commit"] and d["prior"] and
                 any(clues[k]["source"] == attacker and clues[k]["seen_by"][who] < cue["frame"] for k in d["prior"]),
                 key, "prediction needs earlier rival evidence before launch")
        else:
            need(e["read"] == "reaction" and cue["frame"] >= s["commit"] and start > s["commit"],
                 key, "reaction needs a post-launch cue")
        ready = count(e["ready"], key)
        need(ready >= event, key, "ready before encounter")
        path, pins = path_check(e, s, start)
        limit = max(ready, effort[move]["ready"], s["receiver_ready"] or 0)
        need(not any(v["fighter"] == who and start < v["frame"] < limit for v in acts),
             key, "effort before defensive recovery")
        need(physical["exit"][who]["condition"]["wait"] >= limit-total, key, "recovery lost over cut")
        side = next(f for f in condition["fighters"] if f["fighter"] == who)
        need(not any(v["kind"] == "rest" and v["start"] < limit and v["frame"] >= start
                     for v in side["events"]), key, "rest during evasion")
        counter, reply_at = e["counter"], None
        if counter is not None:
            fields(counter, ("decision", "hand", "support"), key)
            name, foot, hand = [label(counter[k], key) for k in ("decision", "support", "hand")]
            need(name in plays and name not in replies and plays[name]["kind"] == "counter"
                 and plays[name]["fighter"] == who, key, "unknown, repeated or wrong counter")
            next_cue = clues[plays[name]["trigger"]]
            reply_at = plays[name]["commit"]
            need(next_cue["source"] == attacker and event <= next_cue["frame"] < reply_at
                 and reply_at >= limit, key, "counter not earned by this pass")
            need(foot in FEET and reply_at in pins[foot] and hand in ("L", "R"), key, "check counter support and hand")
            need(not any(v["fighter"] == who and start < v["frame"] < reply_at for v in acts),
                 key, "intervening action breaks immediate counter")
            if contact_report:
                row = next((v for v in contact_report["trace"] if v["decision"] == name), None)
                need(row and hand in row["use"], key, "counter hand not cleared by contact sheet")
            replies.add(name)
        info = {k:round(v,6) if isinstance(v,float) else v for k,v in path.items()}
        info.update(strike=key, defence=move, fighter=who, move=e["move"], read=e["read"],
                    cue_seen=cue["seen_by"][who], departure=start, encounter=event, outcome=e["outcome"],
                    earliest_physical_return=limit, counter=reply_at,
                    reply_before_attacker_ready=None if reply_at is None else
                    reply_at < max(s["ready"], effort[s["decision"]]["ready"]))
        report.append(info)
    return {k:doc[k] for k in HEADER} | dict(passes=report, unmeasured=sorted(set(incoming)-seen))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for k in ("record", "mechanics", "board", "condition", "adaptation"):
        cli.add_argument(k)
    for k in ("performance", "contacts", "previous"):
        cli.add_argument("--"+k)
    a = cli.parse_args()
    data = check(*(timing.read(p) if p else None for p in
                 (a.record, a.mechanics, a.board, a.condition, a.adaptation, a.performance, a.contacts, a.previous)))
    print(json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, ZeroDivisionError, OverflowError) as exc:
        sys.exit(f"Evasion check failed — {exc}")
