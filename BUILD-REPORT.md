# Build report — placard from 3026

Bounty: `u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae`
("Placard from 3026: Explain a 2026 Household Object to Future Archaeologists", $2 winner-take-all, blind 3 rounds)

## Entry

`main.py` (Python, entrypoint at entry root, run as plain `python3 main.py`) writes one
deadpan museum wall-card sentence to `/output/entry.txt` and creates `/output` if missing.

**Final line (207 chars):**

> Junk drawer, household, early 21st century: dead batteries, a key to no known lock, a charger for a phone no one owned, and a single chopstick, presumed by later scholars to have been of ritual significance.

## Concept

THE JUNK DRAWER AS ACCESSION LIST (Engine 15): the drawer is inventoried flatly
as a museum accession list — the inventory form *is* museum voice. Concrete
particulars only; the joke stays inside the museum frame (future scholars
mistaking junk for ritual), deadpan throughout.

## Verification (builder + revision agent + parent, run locally)

- Two runs byte-identical: sha256 `74b5dd0a5c4d5ca12284e596e2fd4991b92a67726d55a9e665f5012d6d68000a`
  (revised line), output `/output/entry.txt` 207 bytes, one sentence, no trailing
  newline, ASCII, UTF-8.
- Gate checks (RULES.txt / competition.yaml): 207 chars within 1–280, non-whitespace,
  one sentence, deterministic (fixed literal). No network, no file reads, no secrets,
  no external code.
- Original line v1 (203 chars) was revised once under Engine 18 per the independent
  critic's precisely specified revision (ENGINE16-CRITIC.md §7): filler "rubber bands"
  replaced by "a charger for a phone no one owned", and the trope closing clause
  replaced by the flat curatorial verdict "presumed by later scholars to have been
  of ritual significance". No other revision under the one-revision cap.

## Pipeline

- Engine 14: GO (lottery ticket, not a Top-10 campaign) — ENGINE14-RESEARCH.md
- Engine 15: creative brief — ENGINE15-BRIEF.md
- Engine 16: independent critic, Creative Gate FAIL as built / PASS as revised — ENGINE16-CRITIC.md
- Engine 18: one revision applied + re-verified (this file, parent-verified sha256 above)
