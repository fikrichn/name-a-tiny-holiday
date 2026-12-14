#!/usr/bin/env python3
"""Name a Tiny Holiday for Today: print one tiny holiday and its rite."""

LINE = (
    "National Leftovers Day: celebrate by eating yesterday's dinner "
    "standing at the open fridge, honoring the meal that simply refused to die."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # local run without /output; stdout still carries the line
    print(LINE)


if __name__ == "__main__":
    main()
