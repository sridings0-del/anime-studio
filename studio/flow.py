"""Measure dead time and turn-taking in one fight's timed action list, and fail it over the house limits.

Usage: python -B flow.py FLOW.json [--json] [--clip SECONDS]. Reads one record. No writes or network.
Fight-Flow.md describes the record, the limits and where each limit comes from.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

SCHEMA = "fight-flow/v2"    # carries the clip plan, so the per-clip house rule can be checked
LEGACY = "fight-flow/v1"    # no clip plan: measured, but it can't pass a combat review
IDENTITY = ("project_id", "unit_id", "revision")
HEADER_V1 = ("schema", *IDENTITY, "picture_id", "basis", "fps", "total_frames", "fighters",
             "window", "actions", "breathers")
HEADER = (*HEADER_V1, "clips")
ACTION = ("id", "fighter", "kind", "start", "end", "beat", "what")
BREATHER = ("id", "start", "end", "beat", "purpose", "tension")
OFFENCE = {"attack", "counter", "clash", "feint", "grapple"}
DEFENCE = {"block", "parry", "evade"}
KINDS = OFFENCE | DEFENCE | {"pursue"}
EMPTY = {"unknown", "pending", "tbd", "todo", "untested", "?", "-", "n/a", "none"}

# Provisional house limits (README decision 24, explained in Fight-Flow.md). Change them only
# with a recorded director decision, then rerun every open fight.
LIMITS = dict(opening_s=4.0, aftermath_s=8.0, gap_s=2.0, dead_share=0.05, held_s=4.0,
              breather_share=0.15, attack_rate=0.4, one_sided_share=0.4, contested_share=0.4,
              handovers=2, wait_s=10.0, action_s=4.0, pursue_s=3.0,
              # Per clip (README decision 27 in charizard-vs-dragonite): strings of 3+ ending in a cut-in,
              # and the longest run of attacks that wait their turn.
              cut_strings=2, waiting_run=6)
QUIET_S = Fraction(1)       # a stretch with no action longer than this is quiet (or dead) time
JOIN_S = Fraction(1, 4)     # actions this close together belong to one exchange
REPLY_S = Fraction(1, 2)    # a counter starts within this time of the action it answers ending
FOLLOW_S = Fraction(1)      # a pursuit leads to the pursuer's own attack within this time


def need(ok, where, why):
    if not ok:
        raise ValueError(f"{where} — {why}")


def label(s, where):
    need(isinstance(s, str) and s and s == s.strip() and s.casefold() not in EMPTY,
         where, "missing or placeholder text")
    return s


def fields(obj, keys, where):
    need(isinstance(obj, dict) and set(obj) == set(keys), where, "check missing or extra fields")


def rows(items, name, optional=False):
    need(isinstance(items, list) and (optional or items), name, "check list")
    for i, r in enumerate(items, 1):
        need(isinstance(r, dict), f"{name} {i}", "expected an object")
        yield r


def unique(pairs):
    obj = {}
    for key, value in pairs:
        need(key not in obj, key, "duplicate JSON key")
        obj[key] = value
    return obj


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def union(spans):
    """Merge [start, end) frame spans that overlap or touch."""
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(s) for s in out]


def holes(lo, hi, merged):
    """The parts of [lo, hi) that no merged span covers."""
    out, at = [], lo
    for a, b in merged:
        if a > at:
            out.append((at, min(a, hi)))
        at = max(at, b)
    if at < hi:
        out.append((at, hi))
    return [(a, b) for a, b in out if b > a]


def parse(record):
    need(isinstance(record, dict) and record.get("schema") in (SCHEMA, LEGACY), "schema",
         f"expected {SCHEMA} (or {LEGACY})")
    fields(record, HEADER if record["schema"] == SCHEMA else HEADER_V1, "flow")
    for key in (*IDENTITY, "picture_id"):
        label(record[key], key)
    need(record["basis"] in ("planned", "observed"), "basis", "choose planned or observed")
    try:
        need(isinstance(record["fps"], str), "fps", "write the rate as text, such as \"24\"")
        fps = Fraction(record["fps"])
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("fps — invalid frame rate") from exc
    total = record["total_frames"]
    need(fps > 0 and type(total) is int and total > 0, "flow", "invalid timebase")
    if record["schema"] == SCHEMA:
        clips = record["clips"]
        need(isinstance(clips, list) and clips and all(type(c) is int for c in clips) and clips[0] == 0
             and all(a < b for a, b in zip(clips, clips[1:])) and clips[-1] < total, "clips",
             "list each clip's first frame, starting at 0, in order, inside the picture")
    cast = record["fighters"]
    need(isinstance(cast, list) and len(cast) >= 2 and len(set(map(str, cast))) == len(cast),
         "fighters", "list two or more different fighters")
    for name in cast:
        label(name, "fighter")
    fields(record["window"], ("start", "end"), "window")
    w0, w1 = record["window"]["start"], record["window"]["end"]
    need(type(w0) is int and type(w1) is int and 0 <= w0 < w1 <= total, "window", "frames outside picture")
    seen = set()

    def named(row, i, kind, keys):
        fields(row, keys, f"{kind} {i}")
        key = label(row["id"], f"{kind} {i}")
        need(key not in seen, key, "duplicate id")
        seen.add(key)
        a, b = row["start"], row["end"]
        need(type(a) is int and type(b) is int and w0 <= a < b <= w1, key, "frames outside the fight window")
        return key, a, b

    acts = []
    for i, row in enumerate(rows(record["actions"], "actions"), 1):
        key, a, b = named(row, i, "action", ACTION)
        need(row["fighter"] in cast, key, "unknown fighter")
        need(row["kind"] in KINDS, key, "unknown kind; use one of " + ", ".join(sorted(KINDS)))
        label(row["beat"], key)
        label(row["what"], key)
        acts.append(dict(id=key, fighter=row["fighter"], kind=row["kind"], start=a, end=b))
    pauses = []
    for i, row in enumerate(rows(record["breathers"], "breathers", optional=True), 1):
        key, a, b = named(row, i, "breather", BREATHER)
        for field in ("beat", "purpose", "tension"):
            label(row[field], key)
        pauses.append((a, b, key))
    return fps, total, (w0, w1), cast, acts, sorted(pauses)


def claims(acts, pauses, fps):
    """Each label must describe a real exchange, so a fight cannot pass on names alone."""
    reply, follow = REPLY_S * fps, FOLLOW_S * fps
    for x in acts:
        rivals = [o for o in acts if o["fighter"] != x["fighter"]]

        def meets(o):
            return o["start"] < x["end"] and x["start"] < o["end"]

        kind = x["kind"]
        if kind in DEFENCE:
            need(any(meets(o) and o["kind"] in OFFENCE | {"pursue"} for o in rivals),
                 x["id"], f"{kind} answers no attack or pursuit")
        elif kind == "counter":
            need(any(o["kind"] in OFFENCE and o["start"] < x["start"] <= o["end"] + reply for o in rivals),
                 x["id"], "counter answers no attack in time")
        elif kind == "clash":
            need(any(meets(o) and o["kind"] in {"clash", "attack", "counter"} for o in rivals),
                 x["id"], "clash meets no attack")
        elif kind == "feint":
            need(any(x["start"] <= o["start"] <= x["end"] + reply for o in rivals),
                 x["id"], "feint draws no reaction")
        elif kind == "pursue":
            need(any(o["fighter"] == x["fighter"] and o["kind"] in OFFENCE
                     and x["start"] <= o["start"] <= x["end"] + follow for o in acts),
                 x["id"], "pursuit leads to no attack")
        for a, b, key in pauses:
            need(not (a < x["end"] and x["start"] < b), key, "a breather cannot overlap action " + x["id"])
    for (_, b1, _), (a2, _, k2) in zip(pauses, pauses[1:]):
        need(a2 >= b1, k2, "breathers overlap")


def turn_taking(strikes, member, paused, sec):
    """Turn-taking among time-ordered attacks. `member` maps an action id to its exchange."""
    pairs = list(zip(strikes, strikes[1:]))
    inside = [(a, b) for a, b in pairs if member[a["id"]] == member[b["id"]]]
    replies = [(a, b) for a, b in pairs if a["fighter"] != b["fighter"]]
    runs = []  # strings: attacks by one fighter in a row inside one exchange
    for x in strikes:
        if runs and x["fighter"] == runs[-1][-1]["fighter"] and member[x["id"]] == member[runs[-1][-1]["id"]]:
            runs[-1].append(x)
        else:
            runs.append([x])
    # A string ends in a cut-in when the other fighter's next attack, in the same exchange, starts before
    # the string's last attack ends.
    cut_strings = sum(1 for r, n in zip(runs, runs[1:]) if len(r) >= 3 and member[n[0]["id"]] == member[r[-1]["id"]]
                      and n[0]["start"] < r[-1]["end"])
    # A waiting run alternates fighters, each attack starting after the one it answers has ended.
    # Only a declared pause breaks it; resets between exchanges don't.
    best, first = (min(1, len(strikes)), 0, 0), 0
    for i, (a, b) in enumerate(pairs, 1):
        waiting = (a["fighter"] != b["fighter"] and b["start"] >= a["end"]
                   and not any(p0 < b["start"] and a["end"] < p1 for p0, p1 in paused))
        if not waiting:
            first = i
        elif i - first + 1 > best[0]:
            best = (i - first + 1, first, i)
    n, lo, hi = best
    wait = dict(strikes=n, first=strikes[lo]["id"] if n else None, last=strikes[hi]["id"] if n else None,
                start_s=sec(strikes[lo]["start"]) if n else None, end_s=sec(strikes[hi]["end"]) if n else None)
    return dict(attacks=len(strikes), changes_inside=len(inside),
                switch_share=round(sum(a["fighter"] != b["fighter"] for a, b in inside) / len(inside), 3)
                if inside else 0.0,
                replies=len(replies), cut_in=sum(b["start"] < a["end"] for a, b in replies),
                longest_string=max((len(r) for r in runs), default=0), cut_strings=cut_strings,
                waiting_run=wait)


def measure(record, clip_s=None):
    """Return (metrics, failures). Malformed or unsupported records raise ValueError.

    A fight-flow/v2 record's own clip plan sets the clips, and each clip that overlaps the fight window
    must pass the per-clip limits. For a fight-flow/v1 record, clip_s reports clips of that many seconds,
    by attack start, without limits.
    """
    fps, total, (w0, w1), cast, acts, pauses = parse(record)
    claims(acts, pauses, fps)
    planned = record["schema"] == SCHEMA
    need(not (planned and clip_s is not None), "clip", "this record has its own clip plan")

    def sec(n):
        return round(float(Fraction(n) / fps), 3)

    def size(spans):
        return sum(b - a for a, b in spans)

    def worst(spans):
        a, b = max(spans, key=lambda s: (s[1] - s[0], -s[0]), default=(0, 0))
        return dict(seconds=sec(b - a), start_s=sec(a), end_s=sec(b))

    moving = union((x["start"], x["end"]) for x in acts)
    quiet = [s for s in holes(0, total, moving) if s[1] - s[0] > QUIET_S * fps]
    paused = union((a, b) for a, b, _ in pauses)
    gaps = holes(w0, w1, union([*moving, *paused]))
    dead = [s for s in gaps if s[1] - s[0] > QUIET_S * fps]
    held = [s for s in holes(w0, w1, moving) if any(a < s[1] and s[0] < b for a, b in paused)]
    window = w1 - w0
    offence = sorted((x for x in acts if x["kind"] in OFFENCE), key=lambda x: x["start"])

    groups, member = [], {}
    for x in sorted(acts, key=lambda x: (x["start"], x["end"])):
        if groups and x["start"] - groups[-1]["end"] <= JOIN_S * fps:
            g = groups[-1]
            g["end"] = max(g["end"], x["end"])
        else:
            g = dict(start=x["start"], end=x["end"], who=set(), attackers=set())
            groups.append(g)
        member[x["id"]] = len(groups) - 1
        g["who"].add(x["fighter"])
        if x["kind"] in OFFENCE:
            g["attackers"].add(x["fighter"])
    one_sided = [g for g in groups if len(g["who"]) == 1]
    contested = [g for g in groups if len(g["attackers"]) >= 2]
    handovers = sum(1 for g, h in zip(groups, groups[1:])
                    if len(g["who"]) == len(h["who"]) == 1 and g["who"] != h["who"])

    def squeeze(f):  # picture position with the declared pauses taken out
        return f - sum(min(b, f) - a for a, b in paused if a < f)

    waits = {}
    for name in cast:
        since, best = w0, (0, w0, w0)
        for x in [x for x in offence if x["fighter"] == name] + [dict(start=w1, end=w1)]:
            length = squeeze(x["start"]) - squeeze(since)
            if length > best[0]:
                best = (length, since, x["start"])
            since = max(since, x["end"])
        waits[name] = dict(seconds=sec(best[0]), start_s=sec(best[1]), end_s=sec(best[2]))

    # Turn-taking inside exchanges (reported only; Fight-Flow.md). A defender acting in every exchange
    # keeps the one-sided and handover counts at zero, so strike-for-strike rhythm needs its own measures.
    strikes = sorted(offence, key=lambda x: (x["start"], x["end"]))
    resets = sorted(h["start"] - g["end"] for g, h in zip(groups, groups[1:])
                    if not any(a < h["start"] and g["end"] < b for a, b in paused))
    openers = []
    for i in range(len(groups)):
        first = next((x for x in strikes if member[x["id"]] == i), None)
        if first is not None:
            openers.append(first["fighter"])
    turns = dict(turn_taking(strikes, member, paused, sec),
                 resets=dict(count=len(resets), min_s=sec(resets[0]) if resets else None,
                             median_s=sec(resets[len(resets) // 2]) if resets else None,
                             max_s=sec(resets[-1]) if resets else None),
                 openers=len(openers), opener_changes=sum(p != q for p, q in zip(openers, openers[1:])))
    bounds = []
    if planned:
        bounds = list(zip(record["clips"], [*record["clips"][1:], total]))
    elif clip_s is not None:
        step = Fraction(str(clip_s)) * fps
        need(step > 0, "clip", "give a positive clip length in seconds")
        k = 0
        while k * step < total:
            bounds.append((k * step, min((k + 1) * step, total)))
            k += 1
    by_clip = []
    for k, (lo, hi) in enumerate(bounds, 1):
        part = [x for x in strikes if lo <= x["start"] < hi]
        by_clip.append(dict(clip=k, start_s=sec(lo), end_s=sec(hi), in_fight=lo < w1 and w0 < hi,
                            **turn_taking(part, member, paused, sec)))

    longest = {k: max((x["end"] - x["start"] for x in acts if (x["kind"] == "pursue") == k), default=0)
               for k in (False, True)}
    m = dict(picture_id=record["picture_id"], basis=record["basis"], seconds=sec(total),
             window=dict(start_s=sec(w0), end_s=sec(w1)), opening_s=sec(w0), aftermath_s=sec(total - w1),
             actions=len(acts), attacks=len(offence),
             attack_rate=round(len(offence) / float(Fraction(window) / fps), 3),
             first_attack_s=sec(offence[0]["start"]) if offence else None,
             action_s=sec(size(moving)), quiet_s=sec(size(quiet)), longest_quiet=worst(quiet),
             breather_s=sec(size(paused)), breather_share=round(size(paused) / window, 3),
             longest_held=worst(held), dead_s=sec(size(dead)), dead_share=round(size(dead) / window, 3),
             longest_gap=worst(gaps), exchanges=len(groups), one_sided=len(one_sided),
             contested=len(contested), one_sided_share=round(len(one_sided) / len(groups), 3),
             contested_share=round(len(contested) / len(groups), 3), handovers=handovers, waits=waits,
             longest_action_s=sec(longest[False]), longest_pursuit_s=sec(longest[True]), turns=turns)
    if bounds:
        m["turns_by_clip"] = by_clip
    m["clip_rule"] = "checked" if planned else "not checked: no clip plan"

    lim, bad = LIMITS, []

    def check(ok, text):
        if not ok:
            bad.append(text)

    def at(s):
        return f"{s['seconds']:.2f} s ({s['start_s']:.2f}–{s['end_s']:.2f} s)"

    check(m["opening_s"] <= lim["opening_s"], f"opening {m['opening_s']:.2f} s (limit {lim['opening_s']} s)")
    check(m["aftermath_s"] <= lim["aftermath_s"],
          f"aftermath {m['aftermath_s']:.2f} s (limit {lim['aftermath_s']} s)")
    check(m["longest_gap"]["seconds"] <= lim["gap_s"],
          f"undeclared gap {at(m['longest_gap'])} (limit {lim['gap_s']} s)")
    check(m["dead_share"] <= lim["dead_share"],
          f"dead time {m['dead_s']:.2f} s, {m['dead_share']:.1%} of the fight (limit {lim['dead_share']:.0%})")
    check(m["longest_held"]["seconds"] <= lim["held_s"],
          f"held pause {at(m['longest_held'])} (limit {lim['held_s']} s)")
    check(m["breather_share"] <= lim["breather_share"],
          f"declared pauses {m['breather_share']:.1%} of the fight (limit {lim['breather_share']:.0%})")
    check(m["attack_rate"] >= lim["attack_rate"],
          f"{m['attack_rate']:.3f} attacks a second (at least {lim['attack_rate']})")
    check(m["one_sided_share"] <= lim["one_sided_share"],
          f"{m['one_sided']} of {m['exchanges']} exchanges one-sided (limit {lim['one_sided_share']:.0%})")
    check(m["contested_share"] >= lim["contested_share"],
          f"{m['contested']} of {m['exchanges']} exchanges contested (at least {lim['contested_share']:.0%})")
    check(handovers <= lim["handovers"], f"{handovers} your-turn-my-turn handovers (limit {lim['handovers']})")
    for name, w in waits.items():
        check(w["seconds"] <= lim["wait_s"], f"{name} waits {at(w)} without attacking (limit {lim['wait_s']} s)")
    check(m["longest_action_s"] <= lim["action_s"],
          f"one action lasts {m['longest_action_s']:.2f} s (limit {lim['action_s']} s)")
    check(m["longest_pursuit_s"] <= lim["pursue_s"],
          f"one pursuit lasts {m['longest_pursuit_s']:.2f} s (limit {lim['pursue_s']} s)")
    if planned:
        for c in by_clip:
            if not c["in_fight"]:
                continue
            where = f"clip {c['clip']} ({c['start_s']:.2f}–{c['end_s']:.2f} s)"
            check(c["cut_strings"] >= lim["cut_strings"],
                  f"{where}: {c['cut_strings']} strings of 3 or more ending in a cut-in "
                  f"(at least {lim['cut_strings']})")
            w = c["waiting_run"]
            check(w["strikes"] <= lim["waiting_run"],
                  f"{where}: {w['strikes']} attacks wait their turn in a row, {w['first']}–{w['last']} "
                  f"(limit {lim['waiting_run']})")
    return m, bad


def verify(record, brief=None):
    """Raise ValueError unless the record has a clip plan, matches the brief and passes every limit."""
    need(isinstance(record, dict) and record.get("schema") == SCHEMA, "flow",
         f"use a {SCHEMA} record with the clip plan, so the per-clip rule is checked")
    m, bad = measure(record)
    if brief is not None:
        for key in IDENTITY:
            need(record[key] == brief.get(key), "flow", "different project, unit or revision")
        need(record["fighters"] == brief.get("subjects"), "flow", "fighters differ from the brief's subjects")
    need(not bad, "Flow check failed", "; ".join(bad))
    return m


def report(m):
    w = m["window"]
    lines = [f"Flow {m['picture_id']} ({m['basis']}), {m['seconds']:.2f} s; "
             f"fight window {w['start_s']:.2f}–{w['end_s']:.2f} s",
             f"  attacks {m['attacks']} of {m['actions']} actions, {m['attack_rate']:.3f} a second; "
             f"first at {m['first_attack_s']} s",
             f"  no action for over 1 s: {m['quiet_s']:.2f} s in all; longest {m['longest_quiet']['seconds']:.2f} s "
             f"({m['longest_quiet']['start_s']:.2f}–{m['longest_quiet']['end_s']:.2f} s)",
             f"  declared pauses {m['breather_s']:.2f} s ({m['breather_share']:.1%}); "
             f"longest held moment {m['longest_held']['seconds']:.2f} s",
             f"  undeclared dead time {m['dead_s']:.2f} s ({m['dead_share']:.1%}); "
             f"longest undeclared gap {m['longest_gap']['seconds']:.2f} s",
             f"  exchanges {m['exchanges']}: one-sided {m['one_sided']} ({m['one_sided_share']:.0%}), "
             f"contested {m['contested']} ({m['contested_share']:.0%}), handovers {m['handovers']}",
             "  longest wait without an own attack: " + "; ".join(
                 f"{k} {v['seconds']:.2f} s ({v['start_s']:.2f}–{v['end_s']:.2f} s)" for k, v in m["waits"].items()),
             f"  longest action {m['longest_action_s']:.2f} s; longest pursuit {m['longest_pursuit_s']:.2f} s"]
    t, r = m["turns"], m["turns"]["resets"]
    lines.append(f"  turn-taking (reported, no limit): {turn_line(t)}; "
                 f"the opening attacker changes {t['opener_changes']} times in {max(t['openers'] - 1, 0)}")
    if r["count"]:
        lines.append(f"  resets between exchanges (pauses left out): {r['count']}, "
                     f"{r['min_s']:.2f}–{r['max_s']:.2f} s, median {r['median_s']:.2f} s")
    for c in m.get("turns_by_clip", []):
        lines.append(f"  clip {c['clip']} ({c['start_s']:.2f}–{c['end_s']:.2f} s): {turn_line(c)}")
    return "\n".join(lines)


def turn_line(t):
    w = t["waiting_run"]
    run = f"{w['strikes']} ({w['first']}–{w['last']}, {w['start_s']:.2f}–{w['end_s']:.2f} s)" if w["strikes"] else "0"
    return (f"{t['switch_share']:.0%} of {t['changes_inside']} strike-to-strike changes inside exchanges switch "
            f"fighter; {t['cut_in']} of {t['replies']} replies cut in; longest string {t['longest_string']}, "
            f"{t['cut_strings']} strings of 3 or more end in a cut-in; longest waiting run {run}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("flow", type=Path)
    parser.add_argument("--json", action="store_true", help="Print the measurements as JSON")
    parser.add_argument("--clip", type=float, metavar="SECONDS",
                        help="Also report turn-taking for each clip of this length")
    args = parser.parse_args()
    try:
        m, bad = measure(read(args.flow), clip_s=args.clip)
    except (OSError, ValueError) as exc:
        print(f"Flow check failed — {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(dict(m, failures=bad), indent=2, ensure_ascii=False))
        return 1 if bad else 0
    print(report(m))
    if bad:
        print("Flow check failed — " + "; ".join(bad), file=sys.stderr)
        return 1
    if m["clip_rule"] != "checked":
        print(f"PASS on the whole-fight limits only. A {LEGACY} record has no clip plan, so the per-clip rule "
              f"wasn't checked, and a combat review needs {SCHEMA}.")
        return 0
    print("PASS within the provisional house limits. This measures the timed plan, not the picture.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
