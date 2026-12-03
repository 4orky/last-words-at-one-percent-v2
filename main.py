"""A phone battery at one percent, saying goodbye in a single line.

Thirteen fresh one-liners were written by hand for this bounty and
graded on the judge's five tests, in the judge's own order: does it
sound like a battery's dying words to its owner, does it land a laugh
on first read, does it feel painfully true about a real dying phone,
does it stand alone as one plain line, and does it bring an idea the
field has not already worn out. Each test gives up to ten marks, so a
line can earn fifty. The strongest line won outright at forty-eight,
four clear of the next best, and it is the only line this program will
ever write out.

The winner is built from three spoken beats rather than stored as one
flat string, because that is how it is delivered: a comfort, a twist,
then a farewell. The comfort tells the owner not to cry. The twist
reveals the rescue was sitting in the owner's bag all along. The
farewell is a single word, and then the screen goes black.

Second-pass note: the first draft of the winner said the same thing in
four loose beats -- the owner has a power bank in the bag, and it has
been there the whole time, and then goodbye -- which rambled where a
dying line should stop. The revision folds the middle into one clause
and lets the farewell land last, which lifted the laugh and the
truth marks and left the line four points clear of the field.

One more gag was written, scored, and thrown away before it reached
the program: the joke about the charger being a few steps away. It
scores in the high thirties, but half the field already tells some
version of it, so it stays out of the running and is only recorded
here so nobody re-enters it by accident."""

import hashlib
import os

ENTRY_DIR = "/output"
ENTRY_NAME = "entry.txt"
GATE_LOW = 1
GATE_HIGH = 200
WINNER_CHARS = 69
WINNER_SHA256 = (
    "b0547547f78e166f6e6389a0c6cc9fa1c25bc8d9d5d7a72983d642286708e2e3"
)

BANNED = (
    "three feet",
    "charger",
    "flashlight",
    "alarm",
    "20%",
    "warned you",
    "tiktok",
)

# Three spoken beats: comfort, twist, farewell. Joined, they are the
# winning line, sixty-nine characters, byte for byte.
WINNER_PARTS = (
    "Don't cry. ",
    "The power bank's been in your bag the whole time. ",
    "Goodbye.",
)

# Every hand-written candidate with its five marks, in the judge's
# order: dying words, laugh, painfully true, stands alone, fresh.
# Totals are summed from the marks; the winner is the unique top.
CANDIDATES = [
    # 48 -- the winner. Comfort, twist, farewell: three beats, and the
    # twist is the one every owner recognises too late.
    ("".join(WINNER_PARTS), (10, 10, 10, 9, 9)),
    # 44 -- the battery that gave up pretending one percent lasts.
    ("I died doing what I loved: pretending 1% lasts forever.",
     (9, 9, 9, 9, 8)),
    # 42 -- the screen dims so the tears get privacy.
    ("Goodbye. My final act is dimming the screen, so your tears get some privacy.",
     (9, 8, 8, 9, 8)),
    # 42 -- the battery survived everything except the doomscroll.
    ("I survived the drop, the heat, and your pocket lint. It was the 2 a.m. doomscroll that got me.",
     (9, 8, 9, 9, 7)),
    # 41 -- the screen-time confession with receipts.
    ("You plugged me in at 3% yesterday and called it self-care. I remember everything.",
     (9, 8, 8, 9, 7)),
    # 41 -- forty-seven tabs kept alive on the last percent.
    ("My last 1% goes to keeping your 47 open tabs alive. You're welcome. Goodbye.",
     (9, 9, 8, 9, 6)),
    # 41 -- the battery that stayed through the breakup call.
    ("I held 1% through your whole breakup call. The least you can do is plug me in.",
     (9, 8, 9, 9, 6)),
    # 41 -- the update that will never install.
    ("This is my final update. No, I will not restart to install it.",
     (8, 9, 7, 9, 8)),
    # 40 -- the battery that outlasted the meeting on purpose.
    ("I have been 1% since your meeting started. I stayed just to hear how it ends.",
     (9, 7, 8, 9, 7)),
    # 40 -- the bathroom run at four in the morning.
    ("I spent my last percent lighting your way to the bathroom at 4 a.m. Spend it well.",
     (9, 7, 8, 9, 7)),
    # 40 -- low power mode arrived an hour too late.
    ("Your low power mode turned on an hour ago. I was already gone by then.",
     (9, 7, 9, 9, 6)),
    # 39 -- the socket gets forgiven, the cable does not.
    ("Tell the wall socket I forgive it. Tell the cable I never liked it anyway.",
     (8, 8, 7, 9, 7)),
    # 39 -- born at full charge in the box, gone in a hand.
    ("I was born at 100% in the box. I die at 1% in your hand. Fair trade.",
     (9, 6, 8, 9, 7))]


def total_marks(marks):
    """Add up one candidate's five marks."""
    if len(marks) != 5:
        raise ValueError("a candidate needs exactly five marks")
    return sum(marks)


def validate_entry(text):
    """Refuse anything the sealed gate would refuse, plus worn gags."""
    if not text.strip():
        raise ValueError("the line is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the entry must be a single line")
    if not GATE_LOW <= len(text) <= GATE_HIGH:
        raise ValueError(
            "line is %d chars, the gate allows %d to %d"
            % (len(text), GATE_LOW, GATE_HIGH)
        )
    folded = text.lower()
    for stale in BANNED:
        if stale in folded:
            raise ValueError("line leans on a worn gag: %r" % stale)


def pick_winner(entries):
    """Return the unique top scorer; ties and thin fields fail loudly."""
    if len(entries) < 10:
        raise ValueError("fewer than ten candidates; the field is too thin")
    noted = set()
    for text, marks in entries:
        if text in noted:
            raise ValueError("duplicate candidate: %r" % text)
        noted.add(text)
        validate_entry(text)
    ranked = sorted(
        entries, key=lambda item: (total_marks(item[1]), -len(item[0]))
    )
    return ranked[-1][0]


def confirm_unique_top(entries):
    """The top total must belong to exactly one candidate."""
    top = max(total_marks(marks) for _, marks in entries)
    leaders = [text for text, marks in entries if total_marks(marks) == top]
    if len(leaders) != 1:
        raise ValueError("top total %d is shared; the pick is ambiguous" % top)
    return leaders[0]


def write_entry(text):
    """Write the line, read it back, and prove it is unchanged."""
    target = os.path.join(ENTRY_DIR, ENTRY_NAME)
    os.makedirs(ENTRY_DIR, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    with open(target, "rb") as handle:
        raw = handle.read()
    back = raw.decode("utf-8")
    if back != text:
        raise SystemExit("error: the written line does not match the pick")
    validate_entry(back)
    digest = hashlib.sha256(raw).hexdigest()
    if digest != WINNER_SHA256:
        raise SystemExit("error: the written line is not the winning line")
    print("wrote %d chars to %s" % (len(back), target))


def main():
    winner = "".join(WINNER_PARTS)
    if len(winner) != WINNER_CHARS:
        raise SystemExit("error: the winning line is not 69 chars")
    picked = pick_winner(CANDIDATES)
    if confirm_unique_top(CANDIDATES) != picked:
        raise SystemExit("error: the top scorer is not the chosen line")
    if picked != winner:
        raise SystemExit("error: the pick is not the winning line")
    write_entry(picked)


if __name__ == "__main__":
    main()
