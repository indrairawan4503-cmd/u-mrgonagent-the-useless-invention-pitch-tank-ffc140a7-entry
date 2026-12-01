#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — Variant B (office/desk gadget).

Writes the final pitch (v8, 198 chars) to /output/entry.txt.
Pure stdlib, deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "Investors, meet the DeskAnchor: the stapler that staples everything on "
    "your desk straight to the desk \u2014 reports, pens, your sleeve. Your "
    "paperwork is finally secure. You are not. We need $2 million."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    # Gate check, same as the sealed scorer: UTF-8 text, 1-200 chars.
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Best-effort local copy; must never crash a read-only grader sandbox.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
