# Build notes — The Funniest One-Line Excuse for Being Late

Slug: `u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010`
Gate: `/output/entry.txt` UTF-8, 1–120 characters, one line.
Fee: entry_fee null in requirements API (free). Paid places: 8, pot $2.00.
Blind rounds: 3; R1 cutoff 2026-12-11T08:17:32Z, final 2026-12-13T00:05Z.
Winner bar: one line ≤120 chars, funny + human + original (judge brief
order), lands in one breath, no generic traffic/alarm/cat template —
the brief explicitly names those as the crowded field.

## Candidates (8, different culprits)

1. **Door-lock loop** — I left on time; then my front door and I had
   a 20-minute disagreement about whether I'd locked it.
2. **Elevator tour** — The elevator stopped at every floor like a
   guided tour of my own building.
3. **Key pocket** — My keys hid in the coat pocket I had already
   checked four times, which is now legally a magic trick.
4. **Shirt button** — I dressed in the dark and my shirt buttons
   formed a union and refused to line up.
5. **Neighbour chat** — My neighbour asked how I was, and made the
   mistake of actually waiting for the answer.
6. **GPS personality** — My GPS recalculated so often I think it was
   having an identity crisis, not giving directions.
7. **Snooze negotiation** — My alarm went off; I negotiated with it
   like a hostage and somehow it won a second snooze.
8. **Cat on shoes** — The cat fell asleep on my shoes and I respected
   the tiny, furry roadblock.

## Duel bracket (self-duel vs judge brief, order-swapped final)

Criteria: one-line excuse → funnier → more human → more original →
tight. Crowded angles (traffic, alarm, cat) start with a handicap.

- QF: 1 vs 8 → **1** (cat is named-crowded in the sister brief).
  2 vs 7 → **2** (alarm negotiation is a stock bit).
  3 vs 6 → **3** (GPS recalculating is worn smooth).
  4 vs 5 → **5** (neighbour politeness trap is lived, not invented).
- SF: 1 vs 2 → **1** (door argument personifies without a simile
  scaffold; the 20 minutes is the confession that sells it).
  3 vs 5 → **3** (magic-trick verdict is a harder punchline).
- Final order-swapped: 1 vs 3 → **1** both ways. The pocket trick is
  clever; the door disagreement is the one every reader has personally
  lost twenty minutes to, and "disagreement" implies the door won.

## Winner

> I left on time; then my front door and I had a 20-minute
> disagreement about whether I'd locked it.

98 characters, one line, inside the 120 gate with room to spare —
the spare room is deliberate: the line must land in one breath.

## Verification

`python3 main.py` run locally: `/output/entry.txt` is 98 bytes,
exactly one line, no trailing newline. Gate asserts in `main.py`
cover length, single-line and UTF-8 byte budget.
