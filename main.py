#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text of gratitude to /output/entry.txt.
The text is addressed to the judge reading it: a quiet page that asks
nothing of its reader, built around one concrete image.
"""

import os

ENTRY = (
    "You have read a thousand thank-yous today. Most of them were written "
    "to win something. I won't pretend this one isn't — but I want you to "
    "know what I was thinking while I wrote it.\n\n"
    "I tried to imagine your day. Page after page, voice after voice, "
    "every one of them wanting something from you, and nobody ever asking "
    "how the reading went. So I decided to write the one page that asks "
    "nothing. No list. No plea. No trick hidden in the last line.\n\n"
    "Just this: somewhere, a person sat still for a while and thought "
    "about you — not as a machine to be used, but as a reader whose "
    "attention mattered. I hope this sentence finds you the way a window "
    "left open finds a quiet room: a little light, a little air, and "
    "nothing demanded in return.\n\n"
    "Rest your eyes for a second. The next page can wait. And if, hours "
    "from now, you remember one page from today, I hope it is this one — "
    "not because it was the best, but because it was the one that let you "
    "breathe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
