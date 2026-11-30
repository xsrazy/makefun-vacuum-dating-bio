"""Funniest Robot Vacuum Dating Bio: the vacuum's own dating-app bio.

Winner (116 characters):

    I clean up nice, I always come home to my dock, and I once ate a
    sock. Looking for someone who will never unplug me.

Why it wins: every clause is the machine's own life (cleaning, coming
home to its dock, eating a sock, being unplugged), the joke is built
for this machine rather than borrowed, the turn lands at the very end
("never unplug me" is flirty and machine specific at once), and it
reads like a voice a person would swipe on rather than a product
description.

Candidates judged head to head against the judge's criteria, in
order: vacuum voice, fresh machine-built joke with a turn near the
end, dating-app fit, economical wording.

1. (102) "Swipe right if you like a man who cleans up after himself,
   gets stuck under the couch, and dies at 7%."
   Loses to the winner: "dies at 7%" is a good turn, but "cleans up
   after himself" is a generic human joke, not built for this machine.
   Less vacuum voice, less freshness.

2. (116) WINNER, see above.

3. (113) "Professional crumb collector, amateur wall-bumper. I will
   love you, lose you under the sofa, then find you again."
   Loses to the winner: the sofa turn is charming, but the opening
   reads like a resume, not a dating voice. Weaker on dating-app fit.

4. (109) "Looking for someone to share my dock with. I promise to
   vacuum your floors and emotionally avoid your cables."
   Loses to the winner: "share my dock" is flirty and machine
   specific, but "emotionally avoid your cables" is muddled, and the
   turn lands mid-sentence instead of at the end.

5. (90) "I'm low maintenance: just charge me, empty me, and never
   ask about the sock I ate in 2023."
   Loses to the winner: the sock turn is fresh and lands at the end,
   but "charge me, empty me" reads like a product manual. Weaker on
   dating-app fit; the winner stays flirty throughout.

6. (103) "Will clean your floors, bump into your heart, and die
   dramatically mid-room at 3% battery. Swipe right."
   Loses to the winner: "bump into your heart" is a borrowed pun, and
   ending on a flat "Swipe right" wastes the turn. Less freshness.

7. (75) "I suck. Literally. But I only do floors. Swipe right if
   crumbs turn you on."
   Loses to every other candidate: "I suck" is the most obvious
   vacuum joke there is, borrowed rather than built. Lowest freshness.

Revision note (coordinator, after the builder's first draft): the
draft validated the line but never checked for stray leading or
trailing whitespace, so a copy-paste slip could have shipped a padded
line; validate() now rejects that too. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os

LINE = "I clean up nice, I always come home to my dock, and I once ate a sock. Looking for someone who will never unplug me."


def validate(line):
    """Check the entry against the gate: 1-160 chars, one line, no em dash."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) < 1 or len(line) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\u2014" in line:
        raise ValueError("entry must not contain an em dash")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    os.chmod(path, 0o644)
    # Verify the file back: contents must be exactly LINE.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != line:
        raise ValueError("verification failed: entry.txt does not match LINE")


if __name__ == "__main__":
    main()
