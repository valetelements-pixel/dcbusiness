# How DC Business stays accurate

This file explains how every statement in the plugin is tied to proof. It is written for
reviewers at Anthropic and OpenAI, and for anyone who maintains the plugin.

## Two layers

1. **Private evidence (not in this repository).** Screenshots of the live DC portals,
   official PDFs, screen recordings with timestamps, and extracted text. Kept privately by
   Valet Elements LLC. Recordings are edited for privacy before any public use.
2. **Public plugin (this repository).** Plain-language guidance and official links. BOSS,
   MyTax and DES screen labels are quoted exactly so owners can match them on screen.
   Longer official instructions are summarized in plain words and linked, not copied.

## The facts file

`data/facts.yaml` holds every fee, deadline, time limit and rule the plugin states. Each fact
records its official source link, the private evidence file, the date it was verified, who
verified it, its status, and the date it must be rechecked.

Skills do not state values on their own. A skill line that states a value carries a tag such
as `[fact: dlcp.llc_filing_fee]`.

## The checker

`scripts/check_facts.py` runs before every change. It fails if:

- a skill states a dollar amount or a time limit without a fact tag
- a tagged value does not match the facts file
- a fact is missing its source, evidence, verified date or status
- a fact is past its recheck date
- (release mode) any fact a skill uses is not marked verified by a person

## Golden tests

`tests/golden-questions.yaml` holds real questions and the answers a correct response must
contain. A person writes them from the evidence. The plugin must pass all of them before a
release, graded by a reviewer who did not build the skills.

## Release checklist

1. `python3 scripts/check_facts.py --release` passes.
2. Every golden question passes.
3. A person walks the live DC sites against the plugin and records the date.
4. Legal wording reviewed by a professional.
5. CHANGELOG.md updated with what changed, why, and the source.
6. "Last verified" dates shown to users.

## Boundaries the plugin never crosses

- It never asks for or stores passwords, SSNs, EINs, ITINs, or bank details.
- It never submits, signs or pays anything. The owner files on the official site.
- It is not legal or tax advice, and it never chooses an owner's business structure or tax elections.
