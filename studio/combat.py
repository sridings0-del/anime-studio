"""Check a fight design against current research before releasing storyboard inputs."""
import argparse
import copy
import csv
import hashlib
import sqlite3
import sys
from pathlib import Path

if __name__ == "__main__":
    # Isolated Python (-I) omits the script directory.
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import canon
import carryover
import flow

CRITERIA = ("action_density", "signature_techniques", "combat_intelligence",
            "power_escalation", "environmental_consequences", "character_potential")
STAGE = "combat-design-review"
ROLE = "combat-design-pass"
SCHEMA = "combat-design/v2"  # v2 releases need a passing fight-flow record (README decision 24)
LEGACY = "combat-design/v1"  # older reviews can still be verified, but not released again


def research(path, selection, study_path):
    """Duel packs are reproducible. Group cards are explicitly mapped and read by the reviewer."""
    handoff = canon.read(path)
    if isinstance(handoff, dict) and handoff.get("source_step") == "ensemble-research":
        canon.require(not selection and not study_path, "Do not mix group and duel inputs")
        brief = canon.intake(handoff, ensemble=True)
        cards = [r for r in brief["references"] if r["role"] == "fighter-card"]
        canon.require(len(cards) == len(brief["subjects"]) and
                      all(r["revision"] == brief["revision"] for r in cards),
                      "Link one current fighter-card per subject in order")
        return brief, brief, None
    canon.require(selection and study_path and path.name == "Handoff.json",
                  "Use the current pack/Handoff.json with --selection and --study")
    raw, study = canon.read(selection), canon.read(study_path)
    pages = canon.compile_pack(raw, study)
    canon.check_pack(path.parent, pages)
    return handoff, raw, study


def blank(brief, study):
    return dict(schema=SCHEMA, **{k: brief[k] for k in canon.IDENTITY},
                input_sha256=canon.fingerprint([brief, study]), design_version="", reviewer="",
                scope_and_intent="", research_check="HOLD",
                pace=dict(seconds=None, first_threat_s=None, attacks=None, strikes=None,
                          landed=None, guarded=None, offensive_specials=None, comparison=""),
                fighters=[dict(subject=s, signature_id="", use_and_response="",
                               adjustment="", limit_and_cost="") for s in brief["subjects"]],
                criteria={k: dict(decision="HOLD", evidence="", next_test="") for k in CRITERIA})


def complete(value, label):
    canon.require(canon.filled(value) and value.strip().casefold() not in
                  {"-", "?", "unknown", "todo", "tbd", "pending", "n/a", "none"},
                  f"Complete {label}")


def assess(brief, study, review):
    """Return blocking findings. Editorial judgement belongs to the named reviewer."""
    expected = blank(brief, study)
    canon.keys(review, expected, "combat review")
    canon.require(review["schema"] in (SCHEMA, LEGACY), "Wrong or stale combat review at schema")
    for key in (*canon.IDENTITY, "input_sha256"):
        canon.require(review[key] == expected[key], f"Wrong or stale combat review at {key}")
    for key in ("design_version", "reviewer", "scope_and_intent"):
        complete(review[key], key)
    pace = review["pace"]
    canon.keys(pace, expected["pace"], "pace")
    seconds, first = pace["seconds"], pace["first_threat_s"]
    canon.require(type(seconds) in (int, float) and 0 < seconds <= canon.MAX_INTEGER, "Check duration")
    for key in ("attacks", "strikes", "landed", "guarded", "offensive_specials"):
        canon.require(canon.positive(pace[key], 0), f"Check pace.{key}")
    canon.require(pace["landed"] + pace["guarded"] <= pace["strikes"] <= pace["attacks"]
                  and pace["offensive_specials"] <= pace["attacks"], "Inconsistent attack counts")
    if pace["attacks"]:
        canon.require(type(first) in (int, float) and 0 <= first < seconds, "Check first threat time")
    else:
        canon.require(first is None, "Remove the first threat time for a zero-attack window")
    complete(pace["comparison"], "pace.comparison")

    fighters = review["fighters"]
    canon.require(isinstance(fighters, list) and len(fighters) == len(brief["subjects"]),
                  "Assess every fighter")
    for i, row in enumerate(fighters):
        template = expected["fighters"][i]
        canon.keys(row, template, "fighter")
        canon.require(row["subject"] == template["subject"], "Wrong fighter or order")
        for key in template.keys() - {"subject"}:
            complete(row[key], f"fighter {i+1}.{key}")
        if study is not None:
            canon.require(any(m["id"] == row["signature_id"] and m["who"] == canon.SIDES[i]
                              and m["state"] in canon.USABLE for m in study["abilities"]),
                          f"Check fighter {i+1} signature against the current repertoire")
    findings = review["criteria"]
    canon.keys(findings, CRITERIA, "six criteria")
    decisions = {"research": review["research_check"]}
    for name in CRITERIA:
        row = findings[name]
        canon.keys(row, expected["criteria"][name], name)
        decisions[name] = row["decision"]
        for key in ("evidence", "next_test"):
            complete(row[key], name + "." + key)
    for key, value in decisions.items():
        canon.require(value in ("PASS", "HOLD", "REWORK"), f"Check {key} decision")
    return {k: v for k, v in decisions.items() if v != "PASS"}


def flow_gate(brief, texts):
    """A v2 action-density pass needs exactly one attached fight-flow record within the house limits."""
    records = []
    for path in texts:
        if Path(path).suffix.lower() == ".json":
            doc = flow.read(path)
            if isinstance(doc, dict) and doc.get("schema") == flow.SCHEMA:
                records.append(doc)
    canon.require(len(records) == 1, f"Attach exactly one {flow.SCHEMA} record with --text for a {SCHEMA} review")
    return flow.verify(records[0], brief)


def board_input(brief, study, review, filename, texts=()):
    blocked = assess(brief, study, review)
    if blocked:
        raise ValueError("No storyboard release. " + ", ".join(f"{k} {v}" for k, v in blocked.items()))
    if review["schema"] == SCHEMA:
        flow_gate(brief, texts)
    doc = copy.deepcopy(brief)
    doc["source_step"] = STAGE
    if "fight" not in doc["scope"]:
        doc["scope"].append("fight")
    # Bind the plan and any extra card files as well as the editorial decision.
    attachments = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in texts}
    ref_id = "combat-pass-" + canon.fingerprint([review, attachments])
    canon.require(all(r["id"] != ref_id and r["role"] != ROLE for r in doc["references"]),
                  "Remove inherited combat references")
    doc["references"].append(dict(project_id=brief["project_id"], id=ref_id,
                                  revision=brief["revision"], role=ROLE, locator=filename))
    return doc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("new", "check"))
    parser.add_argument("input", type=Path, help="Current research handoff")
    parser.add_argument("record", type=Path, help="Project-local combat review JSON")
    parser.add_argument("--selection", type=Path)
    parser.add_argument("--study", type=Path)
    parser.add_argument("--review", type=Path, help="Scoped carryover exceptions only")
    parser.add_argument("--text", type=Path, action="append", default=[])
    dest = parser.add_mutually_exclusive_group()
    dest.add_argument("--out", type=Path, help="Create a board handoff on PASS")
    dest.add_argument("--verify", type=Path, help="Recheck an existing board handoff")
    args = parser.parse_args()
    brief, raw, study = research(args.input, args.selection, args.study)
    canon.require(args.record.suffix.lower() == ".json", "Use a JSON combat record")
    if args.command == "new":
        canon.require(not args.out and not args.verify, "Use check to release or verify")
        with carryover.screen(raw, study, args.text, args.review, canon.read):
            with args.record.open("x", encoding="utf-8", newline="\n") as f:
                f.write(canon.dump(blank(brief, study)))
        print("Blank review created. HOLD until research and all six findings pass.")
        return
    record = canon.read(args.record)
    blocked = assess(brief, study, record)
    target = args.out or args.verify
    if target:
        canon.require(args.input.resolve().parent == args.record.resolve().parent == target.resolve().parent,
                      "Keep the input, review and board handoff together")
    # Screen authored text on both failed creative reviews and releases.
    with carryover.screen(raw, study, [args.record, *args.text], args.review, canon.read):
        if blocked:
            for key, decision in blocked.items():
                print(f"{key} — {decision}")
            raise ValueError("No storyboard release. Resolve the findings and recheck.")
        if record["schema"] == SCHEMA:
            pace = flow_gate(brief, args.text)
            print(f"Flow PASS: {pace['attacks']} attacks, {pace['attack_rate']} a second, "
                  f"dead time {pace['dead_s']} s, longest gap {pace['longest_gap']['seconds']} s.")
        elif args.out:
            raise ValueError(f"A {LEGACY} review can be verified but not released. Start a fresh review.")
        if target:
            data = canon.dump(board_input(brief, study, record, args.record.name, args.text)).encode("utf-8")
            if args.verify:
                canon.require(target.read_bytes() == data, "Board handoff is stale or changed")
            else:
                with target.open("xb") as f:
                    f.write(data)
    print("PASS for storyboards only. Recheck timing and actual action before quoting. No spend authorised.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OverflowError, OSError, sqlite3.Error, csv.Error) as exc:
        sys.exit(f"HOLD — {exc}")
