#!/usr/bin/env python3
"""DC Business drift checker.

Fails (exit 1) when:
  1. A skill line states a dollar amount, or a number with a time unit, without a [fact: id] tag.
  2. A tagged line names a fact id that does not exist.
  3. A tagged line's value does not appear in that fact's value.
  4. A fact is missing a required field.
  5. A fact is past its recheck_by date.
  6. With --release: any fact used by a skill is not status "verified".

Usage:
  python3 scripts/check_facts.py            # check
  python3 scripts/check_facts.py --report   # list problems, exit 0
  python3 scripts/check_facts.py --release  # also require every used fact to be verified
"""
import datetime
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
FACTS = ROOT / "data" / "facts.yaml"
SKILLS = ROOT / "plugins" / "dcbusiness" / "skills"

REQUIRED = ["id", "value", "meaning", "applies_to", "source_url", "evidence",
            "verified_on", "verified_by", "status", "recheck_by"]
STATUSES = {"verified", "needs_human_review", "unverified"}

MONEY = re.compile(r"\$\s?\d[\d,]*(?:\.\d{2})?")
DURATION = re.compile(
    r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten)"
    r"(?:\s*(?:to|-)\s*\d+)?\s+(?:business\s+)?(day|days|week|weeks|month|months|year|years)\b",
    re.I)
TAG = re.compile(r"\[fact:\s*([a-z0-9_.]+)\]")


def norm(s):
    return re.sub(r"\s+", " ", str(s)).strip().lower()


def load_facts(problems):
    data = yaml.safe_load(FACTS.read_text()) or {}
    facts = {}
    for f in data.get("facts", []):
        fid = f.get("id", "<no id>")
        for k in REQUIRED:
            if k not in f:
                problems.append(f"facts.yaml: {fid}: missing field '{k}'")
        if f.get("status") not in STATUSES:
            problems.append(f"facts.yaml: {fid}: status must be one of {sorted(STATUSES)}")
        rb = f.get("recheck_by")
        if rb and datetime.date.fromisoformat(str(rb)) < datetime.date.today():
            problems.append(f"facts.yaml: {fid}: past recheck_by {rb}")
        if fid in facts:
            problems.append(f"facts.yaml: duplicate id {fid}")
        facts[fid] = f
    return facts


def values_of(fact):
    v = fact.get("value")
    return [norm(x) for x in (v if isinstance(v, list) else [v])]


def check_skills(facts, problems, used):
    for path in sorted(SKILLS.rglob("*.md")):
        rel = path.relative_to(ROOT)
        for n, line in enumerate(path.read_text().splitlines(), 1):
            tags = TAG.findall(line)
            stated = [m.group(0) for m in MONEY.finditer(line)] + \
                     [m.group(0) for m in DURATION.finditer(line)]
            for t in tags:
                used.add(t)
                if t not in facts:
                    problems.append(f"{rel}:{n}: unknown fact '{t}'")
            if stated and not tags:
                problems.append(f"{rel}:{n}: untagged value(s) {stated}")
                continue
            allowed = [v for t in tags if t in facts for v in values_of(facts[t])]
            for s in stated:
                if not any(norm(s) in a or a in norm(s) for a in allowed):
                    problems.append(f"{rel}:{n}: '{s}' does not match tagged fact(s) {tags}")


def main():
    report = "--report" in sys.argv
    release = "--release" in sys.argv
    problems, used = [], set()
    facts = load_facts(problems)
    check_skills(facts, problems, used)
    if release:
        for t in sorted(used):
            if t in facts and facts[t].get("status") != "verified":
                problems.append(f"release: fact '{t}' is {facts[t].get('status')}, not verified")
    for p in problems:
        print(p)
    print(f"\n{len(facts)} facts, {len(used)} used by skills, {len(problems)} problem(s).")
    sys.exit(0 if report or not problems else 1)


if __name__ == "__main__":
    main()
