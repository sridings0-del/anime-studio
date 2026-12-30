"""Measure selected 3D strike samples against a solo study or a verified fight timeline."""
import argparse
from fractions import Fraction
import json
import math
import sys

import check_adaptation as timing
import check_condition as physical

need, label, fields, rows = timing.need, timing.label, timing.fields, timing.rows
HEADER = physical.HEADER
NOTES = "support drive balance follow_through absorption recovery evidence".split()
PHASES = "load commit encounter follow ready".split()
KEYS = "id actor receiver decision outcome pins samples".split()
SAMPLE = "frame left right hip pelvis_deg chest_deg root joint tip target guard".split()
LIMITS = "links link_error pin_error tip_radius target_radius guard_radius contact_error compression".split()


def number(x, w, positive=False):
    need(type(x) in (int, float) and math.isfinite(x) and (not positive or x > 0),
         w, "expected a finite measurement" + (" above zero" if positive else ""))
    return x


def closest(p, q, site):
    """Exact closest fraction for linearly moving sphere centres in one frame interval."""
    a, b = ([t - s for t, s in zip(r["tip"], r[site])] for r in (p, q))
    v = [y-x for x, y in zip(a, b)]
    norm = sum(j*j for j in v)
    u = min(1., max(0., -sum(i*j for i, j in zip(a, v))/norm)) if norm else 0.
    return u, math.hypot(*(i + u*j for i, j in zip(a, v)))


def geometry(strike, fps):
    name, pts, lim = strike["id"], strike["samples"], strike["measurements"]
    fields(lim, LIMITS, name)
    links = lim["links"]
    need(isinstance(links, list) and len(links) == 2, name, "two rigid link lengths required")
    for n in links:
        number(n, name, True)
    sites = ["target"]
    if lim["guard_radius"] is not None:
        sites.append("guard")
    for k in ("tip_radius", *(s+"_radius" for s in sites)):
        number(lim[k], k, True)
    for k in ("pin_error", "link_error", "contact_error", "compression"):
        need(number(lim[k], k) >= 0, name, "negative tolerance")
    need(lim["link_error"] < min(links) and
         max(lim["compression"], lim["contact_error"]) < lim["tip_radius"],
         name, "tolerance obscures geometry")
    start, event = strike["load"], strike["encounter"]
    for j, p in enumerate(rows(pts, name)):
        fields(p, SAMPLE, name)
        need(type(p["frame"]) is int and p["frame"] == start+j, name, "missing or repeated frame")
        w = f"{name} frame {start+j}"
        for k in SAMPLE[1:]:
            v = p[k]
            if k.endswith("_deg"):
                number(v, w)
            elif k == "guard" and k not in sites:
                need(v is None, w, "undeclared guard")
            else:
                need(isinstance(v, list) and len(v) == 3, w, "supply world XYZ for " + k)
                for x in v:
                    number(x, w)
        for a, b, length in zip(("root", "joint"), ("joint", "tip"), links):
            need(abs(math.dist(p[a], p[b])-length) <= lim["link_error"] + 1e-9,
                 w, f"length drift on {a} to {b}")
    end = pts[-1]["frame"]
    need(end >= strike["follow"], name, "missing follow-through samples")
    for pin in rows(strike["pins"], name, optional=True):
        fields(pin, ("point", "first", "last"), name)
        k, a, b = pin["point"], pin["first"], pin["last"]
        need(k in ("left", "right") and type(a) is int and type(b) is int and start <= a < b <= end,
             name, "invalid support interval")
        for i in range(a+1, b+1):
            need(math.dist(pts[a-start][k], pts[i-start][k]) <= lim["pin_error"] + 1e-9,
                 f"{name} frame {i}", f"{k} support slides")

    touches, minima = {}, {}
    for site in sites:
        radius = lim["tip_radius"] + lim[site + "_radius"]
        minimum, last_touch = math.inf, None
        for a, b in zip(pts, pts[1:]):
            u, dist = closest(a, b, site)
            gap = dist - radius
            when = a["frame"] + u
            if gap < minimum:
                minimum, at = gap, when
            if gap <= lim["contact_error"] + 1e-9:
                if last_touch is not None:
                    need(last_touch == a["frame"] and
                         math.dist(a["tip"], a[site]) <= radius + lim["contact_error"] + 1e-9,
                         name, "separate contacts need separate events")
                touches.setdefault(site, math.ceil(when-1e-9))
                last_touch = b["frame"]
        need(minimum >= -lim["compression"] - 1e-9, name, f"excess penetration at {site}")
        minima[site] = (minimum, at)
    outcome = strike["outcome"]
    if outcome == "miss":
        need(not touches, name, "declared miss intersects a surface")
        nearest = min(g for g, _ in minima.values())
        at_event = min(math.dist(pts[event-start]["tip"], pts[event-start][s])
                       - lim["tip_radius"] - lim[s+"_radius"] for s in sites)
        need(at_event <= nearest + lim["contact_error"] + 1e-9 or
             any(abs(at-event) <= .5+1e-9 and gap <= nearest+1e-9 for gap, at in minima.values()),
             name, "wrong nearest miss frame")
    else:
        expected = "target" if outcome == "hit" else "guard"
        need(touches == {expected: event}, name, "wrong surface, first contact or multiple contacts")

    def turn(delta):
        return (delta+180) % 360-180

    data = []
    for a, b in zip(pts, pts[1:]):
        rates = {k: math.dist(a[k], b[k])*fps for k in ("hip", "tip")}
        for key in ("pelvis", "chest"):
            angle = turn(b[key+"_deg"]-a[key+"_deg"])
            need(abs(angle) < 180, name, "ambiguous half turn, increase sampling")
            rates[key] = angle*fps
        data.append(dict(frame=b["frame"], **rates))
    before = [d for d in data if strike["commit"] < d["frame"] <= event]
    speeds = [d["tip"] for d in before]
    peaks = {k: max(before, key=lambda d: abs(d[k]))["frame"] for k in ("hip", "pelvis", "chest", "tip")}
    return dict(id=name, outcome=outcome, encounter=event, first_contact=touches,
                minimum_gap_m={k: round(v[0], 6) for k, v in minima.items()},
                peak_intervals_ending=peaks, tip_speed_m_s=[round(v, 4) for v in speeds],
                tip_speed_change_m_s2=[round((y-x)*fps, 3) for x, y in zip(speeds, speeds[1:])],
                tip_speed_after_m_s=round(data[event-start]["tip"], 4),
                hip_travel_m=round(sum(d["hip"] for d in before)/fps, 4),
                inspected_through=end, ready=strike["ready"])


def check(doc, board, condition=None, adaptation=None, performance=None, previous=None):
    fields(doc, (*HEADER, "strikes"), "mechanics")
    for k in (*timing.IDENTITY, "picture_id", "source_step", "basis", "fps"):
        label(doc[k], k)
    need(isinstance(board, dict) and board.get("schema") == "studio-input/v1" and
         all(doc[k] == board.get(k) for k in timing.IDENTITY), "handoff", "wrong identity")
    fps = Fraction(doc["fps"])
    total = physical.count(doc["total_frames"], "duration", 1)
    need(fps > 0 and doc["basis"] in ("planned", "observed"), "picture", "wrong rate or basis")
    cast = board.get("subjects")
    need(isinstance(cast, list) and cast, "cast", "no performer")
    solo = len(cast) == 1
    if solo:
        fmt = board.get("format", {})
        need(board.get("scope") == ["motion-study"] and board.get("source_step") == doc["source_step"]
             and doc["design_ref"] == "" and all(x is None for x in
             (adaptation, condition, performance, previous)), "study", "single performer study only")
        need(isinstance(fmt, dict) and fmt.get("target_frames") == total and
             Fraction(str(fmt.get("fps"))) == fps, "study", "mismatched clock")
    else:
        need(condition is not None and adaptation is not None, "fight", "supply condition and tactics")
        if isinstance(previous, dict) and previous.get("schema") == "movement-exit/v1":
            previous = previous.get("condition")
        replay = physical.check(condition, adaptation, board, performance, previous)
        for k in HEADER:
            need(type(doc[k]) is type(replay[k]) and doc[k] == replay[k], k, "different cut or basis")
        acts = [x for x in replay["trace"] if x["kind"] == "act"]
        by_id = {x["decision"]: x for x in acts if "decision" in x}
        results = {e["id"]: e["frame"] for e in adaptation["clues"]}
        resolved = {p["id"]: results[p["result"]] for p in adaptation["decisions"]}
    ids, used, seen, reports = set(), set(), {}, []
    for s in rows(doc["strikes"], "strikes"):
        fields(s, (*KEYS, *PHASES, *NOTES, "measurements", "response", "receiver_ready", "impact"), "strike")
        name = label(s["id"], "strike id")
        need(name not in ids, name, "duplicate strike")
        ids.add(name)
        actor, other = s["actor"], s["receiver"]
        need(actor in cast and other != actor and (other in cast or other == "@prop"),
             name, "check performer and receiver")
        for k in NOTES:
            label(s[k], name+"."+k)
        load, commit, event, follow, ready = (physical.count(s[k], k) for k in PHASES)
        need(load <= commit < event < follow <= ready and follow < total, name, "check phase order")
        need(seen.get(actor, -1) <= commit, name, "new effort before recovery")
        seen[actor] = ready
        outcome = s["outcome"]
        need(outcome in ("hit", "block", "miss"), name, "unknown outcome")
        delay = [(actor, commit, ready)]
        if outcome == "miss":
            need(all(s[k] is None for k in ("response", "receiver_ready", "impact")),
                 name, "miss cannot transfer an impulse")
        else:
            response = physical.count(s["response"], name)
            need(event <= response < total, name, "response before contact or outside cut")
            need(s["impact"] is None or type(s["impact"]) is int and s["impact"] == event,
                 name, "impact accent detached from contact")
            if other == "@prop":
                need(s["receiver_ready"] is None, name, "prop has no next action")
            else:
                limit = physical.count(s["receiver_ready"], name)
                need(response <= limit, name, "receiver ready before absorption")
                delay.append((other, event, limit))
        key = s["decision"]
        if solo:
            need(key == "" and ready < total, name, "solo test needs a complete recovery and no fight ID")
        else:
            act = by_id.get(label(key, name))
            need(act and key not in used and act["fighter"] == actor and act["frame"] == commit,
                 name, "wrong actor, decision or commitment")
            need(resolved[key] >= event, name, "result precedes encounter")
            used.add(key)
            for who, at, until in delay:
                need(not any(a["fighter"] == who and at < a["frame"] < until for a in acts),
                     name, f"{who} commits during recovery")
                need(replay["exit"][who]["condition"]["wait"] >= until-total,
                     name, f"{who} loses recovery across cut")
                for f in condition["fighters"]:
                    if f["fighter"] == who:
                        need(not any(e["kind"] == "rest" and e["start"] < until and e["frame"] >= at
                                     for e in f["events"]), name, "rest overlaps mechanical recovery")
        report = geometry(s, float(fps))
        need(report["inspected_through"] == min(ready, total-1), name, "sample to readiness or cut")
        if not solo:
            report["condition_ready"] = act["ready"]
            report["earliest_next_effort"] = max(ready, act["ready"])
        reports.append(report)
    return {k: doc[k] for k in HEADER} | dict(strikes=reports, unmeasured=[] if solo else sorted(set(by_id)-used))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("record")
    cli.add_argument("handoff")
    for k in ("condition", "adaptation", "performance", "previous"):
        cli.add_argument("--"+k)
    a = cli.parse_args()
    report = check(*(timing.read(p) if p else None for p in
                     (a.record, a.handoff, a.condition, a.adaptation, a.performance, a.previous)))
    print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, ZeroDivisionError, OSError, OverflowError, TypeError, KeyError) as exc:
        sys.exit(f"Mechanics check failed — {exc}")
