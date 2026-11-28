#!/usr/bin/env python3
"""word_position.py — where each answer first appears in a text, and how long it takes to read to it.

Time to Clarity counts the words a reader gets through before each answer is stated
and converts them to reading time: words / 238 words per minute * 60, plus 8 seconds
for each click (an accordion, tab or link the reader has to open).

Usage:
    python3 word_position.py page.txt "secures AI coding agents" "Built for Security"
    python3 word_position.py page.txt --window "how work actually gets done" "zero-integration capture"

Phrases are matched case-insensitively, word by word. The reported position is the
last word of the phrase, which is the point at which the answer has been read.

--window FROM TO reports an inference window: the time from the word where readers
first have to guess an answer (FROM) to the word where the page states it (TO).
Add --clicks N if the stated answer sits behind N clicks.
"""
import argparse
import re
import sys

WPM = 238
CLICK_SECONDS = 8


def words_of(text):
    # Drop logo-strip placeholders such as "[logos: A, B, C]" that a reader never reads as words.
    text = re.sub(r"\[logos:[^\]]*\]", "", text)
    return text.split()


def norm(w):
    return re.sub(r"[^\w%$'-]", "", w.lower())


def find(words, phrase):
    """Return the 1-based position of the last word of the first match, or None."""
    target = [norm(w) for w in phrase.split()]
    low = [norm(w) for w in words]
    n = len(target)
    for i in range(len(low) - n + 1):
        if low[i:i + n] == target:
            return i + n
    return None


def seconds(position, clicks=0):
    return position / WPM * 60 + clicks * CLICK_SECONDS


def fmt(sec):
    sec = round(sec)
    return f"{sec} s" if sec < 60 else f"{sec // 60}:{sec % 60:02d}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", help="plain-text copy of the page or AI answer, in reading order")
    ap.add_argument("phrases", nargs="*", help="phrases to locate")
    ap.add_argument("--window", nargs=2, metavar=("FROM", "TO"),
                    help="report the inference window between two phrases")
    ap.add_argument("--clicks", type=int, default=0,
                    help="clicks needed to reach the TO phrase of --window (default 0)")
    a = ap.parse_args(argv)

    words = words_of(open(a.file, encoding="utf-8").read())
    print(f"total words: {len(words)}")
    for ph in a.phrases:
        pos = find(words, ph)
        if pos is None:
            print(f"{ph!r}: not found")
        else:
            print(f"{ph!r}: word {pos}, {fmt(seconds(pos))}")

    if a.window:
        start, end = (find(words, p) for p in a.window)
        if start is None or end is None:
            print("inference window: a phrase was not found")
            return 1
        gap = seconds(end, a.clicks) - seconds(start)
        print(f"inference window: word {start} to word {end}"
              f"{f' plus {a.clicks} click(s)' if a.clicks else ''}: {fmt(gap)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
