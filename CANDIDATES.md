# Candidates — It Works on My Machine: One Line Excuse

Competition: `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016` ($2, 3 paid, closes 13 Dec 2026 05:45 WIB). Gate: one line, 1–200 characters. Field already 2,781 entries; top 500 on the dev board go to the final heat.

Judge brief (lexicographic, in order — NO additive style bonuses, per autopsi 10 Des §7):
1. Is a one-line excuse after "it works on my machine" when it fails everywhere else.
2. Humour lands in ONE read, no second pass needed.
3. Names the exact thing that differed (cache / timezone / env var / double click).
4. Names the exact hour it broke OR the exact person watching.
5. Sounds like the sentence every reader has said after a green local test.

Autopsy rules applied (R1–R5): stack 3+ exact details; number as punchline, not background; every clause a new detail; deadpan/physical register over cute; field cliché may be setup, never punch.

## Candidate A — CHOSEN (122 chars)

> It works on my machine — the cache serves Tuesday's build, and the CEO double-clicked it at 9:03 in front of 40 investors.

Details stacked (5): cache serving Tuesday's build + CEO + double-click + 9:03 + 40 investors. Number as punchline: **40 investors** is the stake that makes the double-click fatal — the audience size IS the joke's payoff, and 9:03 pins the exact hour (K4). Cache is the field cliché used only as setup (R5); the punch is the CEO's double-click in front of a room (K2: slapstick, lands in one read). K3: cache named exactly. K5: every dev has watched a boss double-click.

## Candidate B (127 chars)

> It works on my machine — my laptop is 11 minutes slow, so the 9:00 demo expired at 8:49 while the client counted down from ten.

Details stacked (4): clock 11 minutes slow + 9:00 demo + expired 8:49 + client counting down. Number as punchline: **8:49** — the demo expired before it started (R2 at its purest, same mechanism as lufiaq's "60th has two pinholes, 70th just one"). K3: clock/timezone. K4: 9:00 + the client watching.

## Candidate C (89 chars)

> It works on my machine — prod reads the env var Gary set in 2021, and Gary left in March.

Details stacked (4): env var + Gary + 2021 + left in March. Deadpan register (R4): the punch is a person who no longer exists at the company. K3: env var. K4: Gary (exact person) — but he is not *watching*, only absent.

## Lexicographic scoring (brief order, first difference decides)

| Criterion | A | B | C |
|---|---|---|---|
| K1 excuse after "it works on my machine" | ✓ | ✓ | ✓ |
| K2 humour in one read | **strongest** — CEO double-click before 40 investors is visual slapstick, instant | clever but needs a beat to compute 8:49 < 9:00 | deadpan smile, weakest laugh |
| K3 exact thing that differed | cache (Tuesday's build) | clock 11 min slow | env var |
| K4 exact hour / person watching | 9:03 + CEO + 40 investors | 9:00 + client | Gary, not watching |
| K5 relatable | ✓ | ✓ | ✓ |

**Decision: A wins at K2** — the first criterion where the candidates differ. B's 8:49 is the sharper number-punchline, but it costs a beat of arithmetic, and K2 is judged before K3/K4. C's deadpan is fresh but the laugh is thinner. A also happens to satisfy K3 and K4 more completely than either rival (cache + hour + person watching all in one line), so it does not depend on the K2 call alone.
