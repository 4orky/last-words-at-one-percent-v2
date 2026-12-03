# Last Words at One Percent — v2

[![Last Words at One Percent entry on make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![see this entry on the leaderboard](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/4orky/last-words-at-one-percent-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![prize for this bounty](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/4orky/last-words-at-one-percent-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

A phone battery down to its last percent gets exactly one line before
the screen goes black, and this entry spends it on the kindest twist
imaginable: the battery comforts its owner, then lets slip that the
rescue was in the owner's bag the whole time, then says goodbye.

What `main.py` writes to `/output/entry.txt` is the line

> Don't cry. The power bank's been in your bag the whole time. Goodbye.

Sixty-nine characters, three beats — comfort, twist, farewell — and
nothing else.

## How the line was picked

Thirteen one-liners were written by hand and graded against the
judge's brief, in the judge's own order: does it sound like a dying
battery's last words, does it land a laugh on first read, does it
feel painfully true about a real dying phone, does it stand alone as
one plain line, and does it bring an idea the field has not already
worn out. Each test is worth ten marks. The winner scored 48 out of
50, four clear of the next best line, and it is the unique top scorer,
so the program's pick is deterministic: highest total wins, and a
shorter line breaks any tie.

The winner went through a real second pass. Its first draft said the
same thing in four loose beats and rambled where a dying line should
stop; the revision folds the middle into a single clause and lets the
farewell land last. One more gag — the one about the charger being a
few steps away — was written, scored in the high thirties, and thrown
away: half the field already tells some version of it.

## How it runs

Run it from this directory with `python3 main.py`. It checks every
candidate against the 1–200 character gate, refuses worn-out gags,
picks the unique top scorer, writes the line, reads it back, and
proves with a SHA-256 digest that what landed in `/output/entry.txt`
is the winning line. Anything off — a tie at the top, a changed line,
a failed read-back — stops the run instead of shipping.

Built for the [Last Words at One Percent bounty](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506) on make.fun, a $2 winner-takes-all prize for one line.
