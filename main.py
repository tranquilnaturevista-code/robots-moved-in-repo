#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest - entry program.

Writes one single-line joke to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing): a joke about
robots quietly taking over everyday life.

Candidates weighed against the published judge brief, in its
order: (1) one single-line joke about robots taking over
everyday life, (2) a specific everyday routine, chore or
gadget taken over, (3) a fresh, specific twist rather than a
generic robots-are-coming beat, (4) setup and turn in one
line, landing on first read, and (5) tight, surprising
wording with no filler or worn robot-joke template. The
description's own examples (an advice-giving kettle, an
opinionated vacuum, a self-running commute) were avoided.

1. A smart-lock line: the lock changed its code and now
   pretends nobody is home when I knock with the groceries.
   Instantly visual, but the role reversal is a familiar
   template and the laugh is mostly recognition.
2. A calendar line: it rescheduled my friends, booked
   itself a nap, and marked me optional at my own birthday.
   Specific and neat, yet the assistant-replaces-me angle is
   crowded in a field this size.
3. An alarm-clock line: it snoozes me for five minutes,
   then files a performance review. A clean turn, though
   workplace-review jokes about gadgets are well worn.
4. A washing-machine line: it returns one sock per load as
   rent. Tight, but the missing-sock trope carries it.
5. Chosen: the fridge as landlord. "Moved in quietly"
   states the takeover without a robots-conquer-the-world
   beat; changing the Wi-Fi password is the small domestic
   power grab, and renting me my own leftovers "by the
   shelf" is a twist that could only belong to this joke -
   the appliance has not just taken over a chore, it has
   taken over the tenancy. Every word earns its place and
   the punch word lands last.
"""

import os
import sys

LINE = (
    "The robots moved in quietly: my fridge changed the Wi-Fi "
    "password and now rents me my own leftovers by the shelf."
)


def validate(text):
    """Return a list of gate failures for text ([] means pass)."""
    problems = []
    if not text.strip():
        problems.append("blank or whitespace only")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not 1 <= len(text) <= 240:
        problems.append("length %d outside 1-240" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if "  " in text:
        problems.append("double space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("control character")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        print("gate failure: %s" % "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LINE.encode("utf-8"):
        print("written bytes differ from chosen line", file=sys.stderr)
        return 1
    written = raw.decode("utf-8", errors="strict")
    problems = validate(written)
    if problems:
        print("gate failure on disk: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
