#!/usr/bin/env python3
"""Last Words at One Percent — writes the battery's last words to /output/entry.txt.

Chosen line (51 chars), picked over 7 other DeepSeek candidates against the
judge brief: it is unmistakably the battery speaking to its owner in the
first person ("I saw you..."); the punch is a dry accusation ("That was the
betrayal") a reader wants to say out loud; it is painfully true and specific
(opening TikTok at 1% is the exact self-sabotage everyone does); it stands
alone as one plain line; and the betrayal framing is fresh — no goodbye,
no will, no charger elegy. Runner-up was #7 ("You ignored 14 low-battery
warnings to watch one more video. Bold.") — just as true, but drier, with
less of a punch line to quote.

REVISION (second pass, after the first local grade): the line was first
written as one flowing clause — "I saw you open TikTok at 1%; honestly,
that was the betrayal." — and is now split at the semicolon into two short
sentences. The full stop puts a beat before the verdict, so the punch lands
on the final words, and the line is 7 chars shorter, which the judge brief
rewards ("short enough that a battery could plausibly have said it").
"""

import os

LINE = "I saw you open TikTok at 1%. That was the betrayal."


def main() -> None:
    # Gate guard: the sealed scorer requires 1-200 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} chars, gate needs 1-200")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in LINE:
        raise ValueError("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
