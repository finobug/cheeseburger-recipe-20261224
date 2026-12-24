#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe: one line, stdlib only; writes entry.txt."""
import os

TEXT = 'Toast the bun; swirl mustard-ketchup, scatter diced onion, lay two pickles, top with a griddle-seared salted patty under molten American cheese, wrap to steam.'


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
