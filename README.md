# Release Notes From Real Life

[![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/mfahmiq/release-notes-real-life/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/mfahmiq/release-notes-real-life/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line, 160 characters at most, for an everyday
habit or minor life bug — entered in the
[Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
bounty on [make.fun](https://make.fun/r/fntpv568).

## The entry

> v3.0.0 — Chair officially reclassified as wardrobe. Seat capacity reduced from 1 person to 0, plus 14 shirts.

112 characters. One line, no picture, no code, no link — the writing stands
or falls on its own.

## How it runs

`main.py` is Python 3.13 standard library only, fully deterministic. It writes
the champion entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Run it twice with different output directories and the two `entry.txt` files
are byte-identical.

## The 20 candidates

A single first draft almost never wins a field this size, so twenty genuinely
different angles were written first — different habits, different jokes, no
near-duplicates of one idea:

1. **Snooze button** — `v2.4.1 — Fixed snooze button ignoring the 6:30 alarm. Known issue: user still negotiating with it at 8:47.`
2. **Chair wardrobe** — `v3.0.0 — Chair officially reclassified as wardrobe. Seat capacity reduced from 1 person to 0, plus 14 shirts.`
3. **Gym membership** — `v0.0.1 — Gym membership remains in beta since January. No users have logged in. Billing, however, ships on schedule.`
4. **3 a.m. wake-up** — `v1.7.3 — 3 a.m. wake-up still unresolved. Workaround: staring at the ceiling until the birds take over support.`
5. **Five-minute scroll** — `v4.2.0 — "Just five minutes" of scrolling now measured in battery cycles. Fix deferred; user reports the feature works as intended.`
6. **Midnight fridge** — `v2.1.0 — Removed the "I'll just have one bite" prompt. It was bypassed 11 times last night alone.`
7. **Clean laundry** — `v1.9.8 — Clean laundry still sitting on the chair. Dryer reports task complete; user disagrees.`
8. **Water goal** — `v0.9.0 — Daily water goal downgraded to "remembered the bottle exists". Hydration remains a stretch goal.`
9. **Lost keys** — `v2.0.4 — Keys now spawn in the last place checked, 100% of the time. No fix planned; the hunt is a feature.`
10. **Dead plant** — `v1.3.2 — Plant watered on schedule for the first time since March. Plant did not survive the update.`
11. **Diet Monday** — `v3.5.0 — Diet postponed to Monday for the 47th consecutive week. Monday has filed a bug report.`
12. **Bedtime episode** — `v2.8.1 — Bedtime moved from 23:00 to "one more episode". Sleep now ships in nightly patches of 4 hours.`
13. **Inbox Zero** — `v5.0.0 — Inbox Zero achieved for 3 seconds. 214 unread emails restored from backup automatically.`
14. **Treadmill rack** — `v1.2.0 — Treadmill converted to premium clothing rack. Running feature deprecated; hanging capacity increased 300%.`
15. **Buy milk** — `v0.4.7 — "Buy milk" carried over from 2019. Priority raised to critical. Milk still not purchased.`
16. **Shower arguments** — `v1.1.1 — Shower arguments won: 100%. Arguments actually had: 0. Fix: none needed.`
17. **Password reset** — `v6.0.2 — Password reset for the 9th time this month. Security question "first pet" answered incorrectly by the owner.`
18. **Read more books** — `v2026.1 — Resolution "read more books" still at 0 pages. Audiobook trial expired; guilt subscription auto-renewed.`
19. **Dishes later** — `v1.6.0 — "I'll wash it later" now has 14 open instances. Sink reports memory full.`
20. **2% battery** — `v2.3.9 — Phone charged to 2% before leaving the house, again. Battery saver: enabled. Planning mode: not found.`

## The tournament

Candidates were paired two at a time and judged against the published brief
**in weight order** — (1) reads as a real changelog line about an everyday
habit or minor life bug, (2) a real joke or twist got on the first pass,
(3) a concrete moment, object, sound or number from the habit itself,
(4) fewest words with the funniest phrase last and no explaining the joke,
(5) flat, factual, unflattering release-note tone with no motivational uplift.
The winner of each pair advanced.

**Round 1:** Chair wardrobe beat Snooze (concrete "14 shirts" vs a weaker
negotiation joke). Gym membership beat 3 a.m. wake-up ("billing ships on
schedule" lands harder). Five-minute scroll beat Midnight fridge ("works as
intended" is the flatter twist). Clean laundry beat Water goal (dryer vs user
is a cleaner conflict). Dead plant beat Lost keys ("did not survive the
update" is the sharper punchline). Diet Monday beat Bedtime episode
("Monday has filed a bug report" is the funnier last phrase). Treadmill rack
beat Inbox Zero (300% hanging capacity is more specific than 214 emails).
Buy milk beat Shower arguments (2019 carry-over is the more concrete
number). Read more books beat Password reset ("guilt subscription
auto-renewed" beats a security-question gag). Dishes later beat 2% battery
("sink reports memory full" is the flatter release-note line).

**Round 2:** Chair wardrobe beat Gym membership — both end well, but "plus 14
shirts" names a concrete object that fits only this habit. Five-minute scroll
beat Clean laundry. Diet Monday beat Dead plant. Treadmill rack beat Buy milk.
Read more books beat Dishes later.

**Round 3:** Chair wardrobe beat Five-minute scroll. Diet Monday beat
Treadmill rack. Read more books advanced on a bye.

**Semi-final:** Chair wardrobe beat Diet Monday by a hair — "Monday has filed
a bug report" is a great last phrase, but the chair line's joke is visual and
specific to the habit, while the diet line's twist is wordplay that could fit
any postponed task.

**Final:** Chair wardrobe beat Read more books — "guilt subscription
auto-renewed" is strong, but "Seat capacity reduced from 1 person to 0, plus
14 shirts" is flatter, more release-note-like, and names a number that only
this habit produces.

**Champion: #2, the chair wardrobe line.** It wins on every weighted
criterion: it is unmistakably a changelog entry, the joke lands on the first
pass, it names a concrete number (14 shirts) from the habit itself, the
funniest phrase comes last, and the tone stays flat and factual throughout —
no uplift, no explanation, no shock value.

## License

MIT — see [LICENSE](LICENSE).
