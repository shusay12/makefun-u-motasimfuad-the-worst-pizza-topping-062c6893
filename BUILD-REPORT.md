# Build report — The Worst Pizza Topping

Competition: `u-motasimfuad-the-worst-pizza-topping-062c6893`
Entrant: @susay21 (GitHub: shusay12)
Entry deadline: 2026-11-26T20:50:00Z (03:50 WIB Fri 27 Nov)

## Chosen line

> Introducing the laundry-day pizza, topped with one lost sock — we don't know whose it is, and neither do you.

- **Characters:** 109 (gate: 1–200)
- **Lines:** 1, no trailing newline
- **entry.txt sha256:** `2b74cc990203126503511436ac2bf8ec2c5173659881303ee7070063ad1372ca`
- **Determinism:** `main.py` run twice after the final revision; both outputs byte-identical (same sha256).

## Candidate lines drafted (all single line, under 200 chars)

1. (107) "New: pizza topped with soggy cereal — the milk's gone, the crunch is gone, and somehow so is your appetite."
2. (106) "Try our pickle-and-ice-cream pizza: sweet, sour, and cold enough to make your taste buds file for divorce."
3. (109) "Introducing the laundry-day pizza, topped with one lost sock — we don't know whose it is, and neither do you." ← **chosen**
4. (123) "Our new topping is wet dog: it smells like rain, tastes like betrayal, and the pizza is somehow the least of your problems."
5. (124) "Try pizza topped with cold baked beans straight from the tin — the beans are cold, the tin is gone, and so is your appetite."

## Why the chosen line wins per the judge brief

The judge weighs, in order: (1) pitches a terrible pizza topping, (2) a real joke with a surprising turn, (3) a single line that reads as a pitch, (4) vivid and specific, (5) sounds like something a person would actually say, clean wording, no filler.

- **Terrible topping, named:** "laundry-day pizza, topped with one lost sock" names both the pizza and the topping, and a lost sock is unambiguously awful as food.
- **Real joke, punchline last:** the setup sells a normal-sounding special, then the turn lands at the very end — "we don't know whose it is, and neither do you" — which reframes the sock from a quirky topping into a hygiene horror. The surprise is the ownership, not just the gross-out.
- **Single-line pitch:** it opens with "Introducing…", the voice of a menu special, and reads as one burst, not a list or paragraph.
- **Vivid and specific:** a single lost sock, laundry day — a concrete image everyone recognises, more specific than the vague insults in candidates 1 and 5 ("somehow so is your appetite" repeats the same shrug twice).
- **Clean and sayable:** 109 characters, no filler words, no forced pun. Candidate 2 leans on a pun ("file for divorce") that fizzles; candidate 4's "tastes like betrayal" is abstract where the brief wants concrete. Candidate 3's deadpan understatement fits the judge's "deadpan comedy critic" persona best.

## Build notes

- `main.py` written from scratch in this session; no file copied from another entry.
- `main.py` revised once after the first run: added a read-back verification that re-checks the gate against the written file (not just the in-memory string).
- Gate verified on the final `/output/entry.txt` immediately before this report: 109 chars, 1 line, no trailing newline, UTF-8, not whitespace-only — PASS.
- No record/bundle/check/submit run; no GitHub repo created; `~/.makefun/credentials` untouched (parent handles those steps).
