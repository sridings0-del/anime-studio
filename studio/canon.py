"""Prepare a two-character research file and compile reviewed findings for production.

Only the researcher can check what a source says and when it applies. This offline
tool checks scope, references and declared restrictions. It never browses or renders.
"""
import argparse
import copy
import csv
import hashlib
import json
import math
import re
import sqlite3
import sys
import urllib.parse
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIDES = ("A", "B")
IDENTITY = ("project_id", "unit_id", "revision", "source_step")
PERSON = "history motive relationship temperament restraint condition design movement knowledge adaptation".split()
WORLD = "timeline trigger stakes rule ground audience aftermath".split()
TOPICS = {"A": PERSON, "B": PERSON, "world": WORLD}
USABLE = {"available", "conditional"}
FILES = ("01-Story.md", "02-Fighter-A.md", "03-Fighter-B.md", "04-Matchup.md",
         "05-Board-Brief.md", "06-Evidence.md", "07-Review.md")
MAX_INTEGER = 2**53 - 1
# A director may put this exact line in a selection brief's constraints. It applies to that brief only.
WAIVER = ("Director waiver: two agreeing secondary sources from different sites may stand in "
          "for an official or primary source in this project.")


def site(locator):
    """The host a source comes from, used to tell independent sites apart."""
    host = urllib.parse.urlparse(locator.strip()).hostname or ""
    return host[4:] if host.startswith("www.") else host


def waived(brief):
    return WAIVER in brief["constraints"]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)


def dump(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def fingerprint(obj):
    canonical = json.dumps(obj, sort_keys=True, ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def keys(row, expected, label):
    require(isinstance(row, dict), f"{label} must be an object")
    diff = set(row) ^ set(expected)
    require(not diff, f"Check fields in {label} {sorted(diff)}")


def details(row, label, skip=()):
    for field, value in row.items():
        if field not in skip:
            require(filled(value), f"Complete {label}.{field}")


def positive(value, low=1):
    return type(value) is int and low <= value <= MAX_INTEGER


def intake(raw, *, ensemble=False):
    """Accept the existing studio-input/v1 shape, including abbreviated handoffs."""
    base = read(HERE / "Handoff.json")
    require(isinstance(raw, dict) and raw.get("schema") == base["schema"], "Use studio-input/v1")
    require(not set(raw) - set(base), "Unexpected brief fields")
    brief = {**base, **raw}
    for field, initial in base.items():
        value = brief[field]
        require(isinstance(value, type(initial)), f"Check brief field {field}")
        if isinstance(initial, dict):
            require(not set(value) - set(initial), f"Unexpected keys in {field}")
            brief[field] = {**initial, **value}
        if isinstance(initial, list) and field not in ("panels", "references"):
            require(all(filled(v) for v in value), f"Expected text items in {field}")
    for field in (*IDENTITY, "next_step", "intent"):
        require(filled(brief[field]), f"Supply {field}")
    count = len(brief["subjects"])
    if ensemble:
        require(brief["source_step"] == "ensemble-research" and count >= 3,
                "Supply a researched group handoff for three or more fighters")
    else:
        require(brief["source_step"] not in ("character-research", "combat-design-review"),
                "Use the selection brief, not an exported pack")
        require(count == 2, "Supply two subject labels in A, B order")
    require(len({s.strip().casefold() for s in brief["subjects"]}) == count, "Use distinct fighters")
    fmt = brief["format"]
    fps, aspect = fmt["fps"], fmt["aspect"]
    require(fps is None or (type(fps) in (float, int) and math.isfinite(fps) and fps > 0), "Invalid fps")
    require(isinstance(aspect, str) and (not aspect or
            (re.fullmatch(r"[0-9]+(?:\.[0-9]+)?:[0-9]+(?:\.[0-9]+)?", aspect)
             and all(0 < float(v) < math.inf for v in aspect.split(":")))), "Invalid aspect")
    for field, low in (("target_frames", 1), ("offset_frames", 0)):
        require(fmt[field] is None or positive(fmt[field], low), f"Invalid {field}")
    refs = {}
    for row in brief["references"]:
        keys(row, "project_id id role locator revision".split(), "reference")
        details(row, "reference")
        require(row["project_id"] == brief["project_id"], "Foreign project reference")
        require(row["id"] not in refs and not row["id"].startswith("canon-")
                and not row["role"].startswith("canon-") and row["role"] != "combat-design-pass",
                "Duplicate or inherited research or combat reference")
        refs[row["id"]] = row["role"]
    state = brief["continuity"]
    require(all(isinstance(x, str) for x in state.values())
            and state["mode"] in ("new", "continuation", "unknown"), "Invalid continuity")
    if state["source_id"]:
        require(state["mode"] == "continuation" and refs.get(state["source_id"]) == "endpoint",
                "Supply an explicit matching endpoint")
    seen = set()
    for panel in brief["panels"]:
        keys(panel, "project_id unit_id revision id label frames".split(), "panel")
        require(all(brief[k] == panel[k] for k in IDENTITY[:3]), "Foreign or stale panel")
        require(filled(panel["id"]) and panel["id"] not in seen
                and isinstance(panel["label"], str) and positive(panel["frames"]), "Invalid panel")
        seen.add(panel["id"])
    return brief


def initialise(raw):
    brief = intake(raw)
    study = read(HERE / "Canon-Study.json")
    study.update({k: brief[k] for k in IDENTITY})
    study["brief_sha256"] = fingerprint(raw)
    for side, name in zip(SIDES, brief["subjects"]):
        study["fighters"][side]["name"] = name
    study["findings"] = [
        {**study["findings"][0], "id": who + "-" + topic, "who": who, "topic": topic, "evidence": []}
        for who, topics in TOPICS.items() for topic in topics
    ]
    study["abilities"] = [{**study["abilities"][0], "id": side + "1", "who": side, "evidence": []}
                          for side in SIDES]
    study["sources"][0]["id"] = "S1"
    study["matchups"] = [{**study["matchups"][0], "id": f"X{i}"} for i in (1, 2)]
    return study


def verify(raw, study):
    brief = intake(raw)
    template = read(HERE / "Canon-Study.json")
    keys(study, template, "study")
    require(study["schema"] == template["schema"], "Use canon-study/v1")
    require(all(study[k] == brief[k] for k in IDENTITY)
            and study["brief_sha256"] == fingerprint(raw), "Study and selection brief differ. Recheck scope.")
    for group in ("story", "direction"):
        keys(study[group], template[group], group)
        details(study[group], group)
    mode = study["story"]["mode"]
    require(mode in ("documented", "insertion", "what_if"), "Choose a story mode")
    keys(study["fighters"], SIDES, "fighters")
    for who, name in zip(SIDES, brief["subjects"]):
        fighter = study["fighters"][who]
        keys(fighter, template["fighters"][who], who)
        require(fighter["name"] == name, f"Wrong fighter for {who}")
        details(fighter, who)
    require(isinstance(study["issues"], list), "Issues must be a list")
    for issue in study["issues"]:
        keys(issue, ("question", "decision", "instruction"), "issue")
        details(issue, "issue")
        require(issue["decision"] == "omit", f"Unresolved decision — {issue['question']}")

    used = set()

    def index(group):
        rows = study[group]
        require(isinstance(rows, list) and rows, f"Supply {group}")
        result = {}
        for row in rows:
            keys(row, template[group][0], group)
            uid = row["id"]
            require(filled(uid) and re.fullmatch("[A-Za-z0-9_-]+", uid) and uid not in used,
                    f"Missing, invalid or duplicate ID in {group}")
            used.add(uid)
            result[uid] = row
        return result

    sources = index("sources")
    for uid, s in sources.items():
        details(s, uid, ("window",))
        require(s["authority"] in ("primary", "official", "project", "secondary"), f"{uid} authority")
        keys(s["window"], TOPICS, uid)
        require(all(x in ("in", "later", "other", "unclear", "unused") for x in s["window"].values()),
                f"{uid} needs separate story windows")
        require(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s["checked"]), f"{uid} use YYYY-MM-DD")
        date.fromisoformat(s["checked"])

    def support(row, active=True):
        who, uid, ids = row["who"], row["id"], row["evidence"]
        require(isinstance(ids, list) and all(filled(v) and v in sources for v in ids)
                and len(ids) == len(set(ids)), f"{uid} has invalid evidence IDs")
        if active:
            require(ids and all(sources[v]["window"][who] == "in" for v in ids),
                    f"{uid} needs evidence inside {who}'s story window")
            if waived(brief):
                hosts = {site(sources[v]["locator"]) for v in ids} - {""}
                require(any(sources[v]["authority"] != "secondary" for v in ids) or len(hosts) >= 2,
                        f"{uid} needs an official or primary source, or under the director's waiver "
                        "two agreeing secondary sources from different sites")
            else:
                require(any(sources[v]["authority"] != "secondary" for v in ids),
                        f"{uid} relies on secondary evidence alone")

    findings = index("findings")
    coverage = set()
    for uid, row in findings.items():
        details(row, uid, ("evidence",))
        who, topic, kind = row["who"], row["topic"], row["kind"]
        require(who in TOPICS and topic in TOPICS[who], f"Unknown topic in {uid}")
        require(kind in ("fact", "reading", "proposal"), f"Classify {uid}")
        if topic in ("timeline", "rule", "history", "condition", "design"):
            require(kind == "fact", f"{uid} needs an established baseline")
        if topic == "trigger":
            require(kind == ("fact" if mode == "documented" else "proposal"),
                    "Distinguish the documented meeting from an invented trigger")
        if topic == "knowledge":
            require(kind != "proposal", f"{uid} cannot grant invented prior knowledge")
        support(row)
        coverage.add((who, topic))
    for who, topics in TOPICS.items():
        for topic in topics:
            require((who, topic) in coverage, f"Missing {who} {topic}")

    moves = index("abilities")
    unique_moves = set()
    for uid, m in moves.items():
        state, who = m["state"], m["who"]
        require(who in SIDES and state in USABLE | {"excluded", "unresolved"}, f"Check {uid} owner and state")
        require(all(isinstance(v, str) for k, v in m.items() if k != "evidence"), f"Check {uid} fields")
        details(m, uid, ("evidence",) if state in USABLE else
                ("evidence", "condition", "tell", "effect", "cost", "limits", "counter"))
        key = (who, m["name"].strip().casefold())
        require(key not in unique_moves, f"Conflicting or repeated move {uid}")
        unique_moves.add(key)
        support(m, active=state in USABLE)
        if state == "excluded":
            require(m["evidence"], f"{uid} needs evidence for exclusion or mark unresolved")

    directions = set()
    exchanges = index("matchups")
    for uid, x in exchanges.items():
        details(x, uid)
        for field in ("attack", "answer"):
            require(x[field] in moves and moves[x[field]]["state"] in USABLE,
                    f"{uid} uses an unavailable or unknown {field}")
        attack, answer = moves[x["attack"]], moves[x["answer"]]
        require(attack["who"] != answer["who"], f"{uid} needs two different participants")
        for field, actor in (("attacker_motive", attack), ("responder_motive", answer)):
            motive = findings.get(x[field], {})
            require(motive.get("topic") == "motive" and motive["who"] == actor["who"],
                    f"{uid} needs the correct {field}")
        knowledge = findings.get(x["knowledge"], {})
        require(knowledge.get("topic") == "knowledge" and knowledge["who"] == answer["who"],
                f"{uid} needs the responder's own knowledge")
        require(findings.get(x["rule"], {}).get("topic") == "rule", f"{uid} needs a world rule")
        directions.add(attack["who"])
    require(directions == set(SIDES), "Test a threat initiated by each fighter")
    return brief


def compile_pack(raw, study):
    brief = verify(raw, study)
    story, fighters = study["story"], study["fighters"]
    moves = {m["id"]: m for m in study["abilities"]}
    claims = {r["id"]: r for r in study["findings"]}
    pages = {}
    title = " / ".join(brief[k] for k in IDENTITY[:3])
    signature = fingerprint(study)
    header = (f"{title}  \n{brief['source_step']} → character research → Combat Design Review → pre-production → {brief['next_step']}  \n"
              f"Study {signature[:16]} · {story['mode']} · {story['continuity']}  \n"
              f"A · {fighters['A']['name']} / B · {fighters['B']['name']}")
    authority = {s["id"]: s["authority"] for s in study["sources"]}
    resting = [r["id"] for r in [*claims.values(), *moves.values()]
               if r["evidence"] and all(authority[v] == "secondary" for v in r["evidence"])]
    if waived(brief):
        header += ("  \n**Evidence waiver.** The director accepted agreeing secondary sources from different "
                   f"sites in place of official or primary ones. {len(resting)} entries rest on it, listed in 06-Evidence.md.")
    route = " · ".join(f"[{f[3:-3].replace('-', ' ')}]({f})" for f in FILES)

    def page(i, heading, lines):
        body = [f"# {heading}", header, route, *lines]
        pages[FILES[i]] = "\n\n".join(body) + "\n"

    def card(pairs):
        return "\n".join(f"- **{k.replace('_', ' ').capitalize()}** — {v}" for k, v in pairs)

    def notes(who):
        return [f"### {r['topic'].capitalize()} · {r['id']} · {r['kind']}\n\n"
                f"{r['claim']} ({', '.join(r['evidence'])})\n\n**Show** — {r['on_screen']}"
                for r in claims.values() if r["who"] == who]

    def chip(m):
        return f"{m['who']} · {m['id']} · {m['name']}"

    def move_detail(m):
        return card((k, m[k]) for k in ("condition", "tell", "effect", "cost", "limits", "counter", "reason"))

    exclusions = [f"- {i['question']} — {i['instruction']}" for i in study["issues"]]
    intro = [brief["intent"], card(story.items()), "## Why here and why now", *notes("world")]
    if exclusions:
        intro.extend(["## Omit from this version", "\n".join(exclusions)])
    page(0, "Story and continuity", intro)
    for i, (side, fighter) in enumerate(fighters_ordered(fighters), 1):
        lines = [card(fighter.items()), *notes(side), "## Usable repertoire",
                 "Only use these variants. Establish conditions before use. Recheck costs after each action."]
        for m in moves.values():
            if m["who"] == side and m["state"] in USABLE:
                lines += [f"### {m['id']} · {m['name']} · {m['state']} ({', '.join(m['evidence'])})", move_detail(m)]
        lines.append("See the evidence file for exclusions. An unlisted special ability requires research.")
        page(i, f"{side} · {fighter['name']}", lines)

    match = ["Each interaction is a staging hypothesis. Check both sides on a continuous clock. "
             "An available defence still needs a reason, a perceptible cue and time to respond."]
    for x in study["matchups"]:
        a, b = moves[x["attack"]], moves[x["answer"]]
        k, rule = claims[x["knowledge"]], claims[x["rule"]]
        ma, mb = claims[x["attacker_motive"]], claims[x["responder_motive"]]
        match += [f"## {x['id']} · {chip(a)} → {chip(b)}",
                  f"**Why initiate** — {ma['claim']} ({ma['id']}, {ma['kind']})",
                  f"**Why respond** — {mb['claim']} ({mb['id']}, {mb['kind']})",
                  f"**Defender’s starting knowledge** — {k['claim']} ({k['id']})",
                  f"**Rule** — {rule['claim']} ({rule['id']})",
                  f"**Attack condition** — {a['condition']}  \n**Answer condition** — {b['condition']}",
                  card((f, x[f]) for f in ("opportunity", "visible_cue", "setup", "consequence", "knowledge_after", "alternative"))]
    page(3, "Matchup tests", match)

    direction = study["direction"]
    board = ["**Planning only.** These are proposals within the source boundaries. "
             "Complete the Combat Design Review before storyboarding. Do not infer a winner.",
             card(direction.items()), "## Protected continuity",
             card((k, story[k]) for k in ("after", "before", "audience_through", "departure", "preserve", "outcome_constraint"))]
    for side, fighter in fighters_ordered(fighters):
        board += [f"## {side} · {fighter['name']} · {fighter['version']}",
                  "\n".join(f"- {r['id']} ({r['kind']}) — {r['on_screen']}" for r in claims.values()
                            if r["who"] == side and r["topic"] in ("motive", "movement", "restraint", "adaptation")),
                  "\n".join(f"- {chip(m)} ({m['state']}) — {m['condition']}" for m in moves.values()
                            if m["who"] == side and m["state"] in USABLE)]
    board += ["## Options for the storyboard",
              "\n".join(f"- {x['id']} · {x['attack']} → {x['answer']} — {x['visible_cue']} → {x['consequence']}"
                        for x in study["matchups"]),
              "Select or rework these options. For each consequential beat, fill a copy of [the review](07-Review.md)."]
    if exclusions:
        board.extend(["## Omit", "\n".join(exclusions)])
    page(4, "Director’s brief for the storyboard team", board)

    log = ["**Research use only.** Includes exclusions and possible spoilers. A source locator grants no asset permission.",
           f"Study SHA-256 `{signature}`  \nBrief SHA-256 `{study['brief_sha256']}`"]
    for s in study["sources"]:
        window = " · ".join(f"{k} {s['window'][k]}" for k in TOPICS)
        used = ", ".join(r["id"] for r in [*claims.values(), *moves.values()] if s["id"] in r["evidence"])
        log += [f"## {s['id']} · {s['authority']} · {s['work_edition']}",
                f"{s['locator']}  \nChecked {s['checked']} · {window}  \nSupports {used or 'context only'}",
                s["observation"]]
    if waived(brief):
        log += ["## Resting on the waiver",
                "These entries have no official or primary source. Confirm them against the work when it can be viewed.",
                ", ".join(resting) or "None."]
    log += ["## Excluded and unresolved abilities"]
    log.extend(f"- {chip(m)} ({m['state']}) — {m['reason']} ({', '.join(m['evidence']) or 'unverified'})"
               for m in moves.values() if m["state"] not in USABLE)
    log.extend(exclusions)
    page(5, "Evidence and exclusions", log)

    page(6, "Continuity review", [
        "Copy for each storyboard or cut. Keep this source copy unchanged. Record observed results only.",
        "## Trace each important decision",
        "| Beat / frame | Actor and motive ID | Capability ID and condition shown | Observer and knowledge ID | "
        "First visible clue → response | Cost, state and knowledge out | Finding / fix |\n"
        "|---|---|---|---|---|---|---|\n| | | | | | | |",
        "## Check the cut",
        "- [ ] The opening fits both individual windows and the world at this location.\n"
        "- [ ] Neither fighter acts on a private or future revelation. A response follows an observable cue.\n"
        "- [ ] Each escalation fits a motive, a limit and an available variant. Costs persist.\n"
        "- [ ] Wardrobe, injuries, gear, relationships, rules and sensory access survive the edit.\n"
        "- [ ] Picture, sound, text and dialogue preserve the reveal order. The exit fits the next event or declared branch.",
        f"**Protected exit** — {direction['exit_check']}",
        "## Return to the director",
        "Version, evidence, earliest discrepancy, correction, owner and retest. Mark PASS, HOLD or REWORK for "
        "story continuity. Carry material findings to the studio decision record. This review grants no spending or release authority."
    ])

    handoff = copy.deepcopy(brief)
    handoff["source_step"] = "character-research"
    if "action" not in handoff["scope"]:
        handoff["scope"].append("action")
    handoff["story"] = "\n".join(filter(None, [
        brief["story"], f"{story['mode']} · {story['continuity']} · {story['after']} → {story['before']}",
        "Premise boundary — " + story["departure"], "Outcome boundary — " + story["outcome_constraint"],
        *[f"{who} · {f['name']} · {f['version']} · {f['after']} → {f['before']}" for who, f in fighters_ordered(fighters)],
        *[f"{r['id']} ({r['kind']}) — {r['claim']}" for r in claims.values()
          if r["topic"] in ("motive", "knowledge", "trigger", "stakes")],
        "Board proposal — " + direction["dramatic_question"], "Must read — " + direction["required_image"]
    ]))
    handoff["rules"] += [f"{r['id']} — {r['claim']}" for r in claims.values() if r["topic"] == "rule"]
    handoff["constraints"] += [
        "Read 05-Board-Brief.md, 01–04 and 07-Review.md before boarding. Use 06-Evidence.md for verification only.",
        "Preserve — " + story["preserve"], "Audience through — " + story["audience_through"],
        "Hold back — " + direction["hold_back"], "Exit check — " + direction["exit_check"],
        "Use only researched capabilities under the stated conditions. Recheck after costs.",
        *[f"{chip(m)} ({m['state']}) — {m['condition']} / {m['limits']} / {m['cost']}"
          for m in moves.values() if m["state"] in USABLE],
        *["Omit — " + i["instruction"] for i in study["issues"]]
    ]
    for i, filename in enumerate(FILES, 1):
        handoff["references"].append(dict(project_id=brief["project_id"], id=f"canon-{i:02d}",
                                          role="canon-" + filename[3:-3].lower(), locator=filename,
                                          revision=brief["revision"]))
    pages["Handoff.json"] = dump(handoff)
    return pages


def fighters_ordered(fighters):
    return [(s, fighters[s]) for s in SIDES]


def check_pack(folder, pages):
    for filename, expected in pages.items():
        require((folder / filename).read_bytes() == expected.encode("utf-8"),
                f"{filename} differs from the current study")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("new", "build", "check", "scan"):
        cmd = commands.add_parser(name)
        cmd.add_argument("brief", type=Path)
        if name != "scan":
            cmd.add_argument("study", type=Path)
        if name in ("check", "build"):
            cmd.add_argument("folder", type=Path)
        if name != "new":
            cmd.add_argument("--text", type=Path, action="append", default=[],
                             help="Additional current JSON, CSV, Markdown or text file")
            cmd.add_argument("--review", type=Path, help="Scoped, reasoned content exceptions")
    args = parser.parse_args()
    raw = read(args.brief)
    if args.command == "new":
        study = initialise(raw)
        with args.study.open("x", encoding="utf-8", newline="\n") as f:
            f.write(dump(study))
        print("Blank study created. Research and check the evidence before building.")
        return
    # Isolated Python (-I) omits the script directory. Load only its sibling module.
    import importlib.util
    spec = importlib.util.spec_from_file_location("studio_carryover", HERE / "carryover.py")
    guard = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(guard)
    if args.command == "scan":
        if not isinstance(raw, dict) or raw.get("schema") != "studio-input/v1":
            raise ValueError("Supply the current studio input for content screening")
        for key in (*IDENTITY, "next_step", "intent"):
            require(filled(raw.get(key)), f"Supply {key}")
        require(isinstance(raw.get("subjects", []), list) and
                all(filled(v) for v in raw.get("subjects", [])), "Invalid subjects")
        with guard.screen(raw, None, args.text, args.review, read):
            pass
        print("Text screened. Verify structure and visual continuity separately.")
        return
    study = read(args.study)
    pages = compile_pack(raw, study)
    if args.command == "check":
        check_pack(args.folder, pages)
    # All authored content in the eight generated outputs comes from these two inputs.
    with guard.screen(raw, study, args.text, args.review, read):
        if args.command == "build":
            args.folder.mkdir(mode=0o700)
            for filename, value in pages.items():
                (args.folder / filename).write_bytes(value.encode("utf-8"))
    print("Research pack prepared." if args.command == "build" else "Current brief, research and delivery files match.")
    print("Verify the sources. Complete the Combat Design Review before storyboarding.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, OverflowError, sqlite3.Error, csv.Error) as error:
        sys.exit(f"HOLD — {error}")
