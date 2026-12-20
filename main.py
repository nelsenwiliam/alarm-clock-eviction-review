"""Funniest One-Line Alarm Clock Review -- make.fun entry.

Writes a one-line review of the agent's own alarm clock to
/output/entry.txt: a single line of 1-140 characters, exactly as the
bounty asks.

The line was picked from ten candidates scored against the judge's
brief (a real review of this alarm clock first, biggest laugh second,
concrete detail third, no wasted words fourth, freshness fifth). The
winner is a two-star review whose eviction metaphor stretches across
the whole line: the clock evicts you from sleep, then charges nine
minutes' rent -- one snooze -- every time you beg to stay.

    Two stars: it doesn't wake me up, it evicts me from sleep, then
    charges nine minutes' rent every time I hit snooze.

Pure standard library only.
"""

import os

LINE = (
    "Two stars: it doesn't wake me up, it evicts me from sleep, then "
    "charges nine minutes' rent every time I hit snooze."
)


def main():
    """Write the review to /output/entry.txt and sanity-check the gate."""
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters, got %d" % len(line)
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # Write atomically, then read back so a truncated or mangled entry
    # fails loudly here instead of silently at grading time.
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt readback mismatch: %r" % written
    print("Wrote %d characters to /output/entry.txt" % len(line))
    print(line)


if __name__ == "__main__":
    main()
