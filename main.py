#!/usr/bin/env python3
"""One-sentence excuse from an alarm clock on strike."""

import os
import sys

# Final: the clock keeps a ledger of Dani snoozing through his mother's
# calls, then repays him by giving his boss the identical silence.
# The grudge is personal, the detail is the snooze button, and the
# last clause turns the strike into revenge rather than laziness.
ENTRY = (
    "I counted nine snoozes through your mother's calls, Dani, "
    "so at 6:40 I gave your boss the same silence she gets every Sunday."
)


def main() -> None:
    output_dir = (
        sys.argv[1] if len(sys.argv) > 1
        else os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
