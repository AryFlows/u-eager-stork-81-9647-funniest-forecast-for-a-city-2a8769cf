"""Frost Forecast: writes one funny forecast line for the invented city
of Frostfall to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)."""

import os

LINE = "Frostfall: high of minus 9, light snow, and a 90% chance your snowman files for divorce before lunch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
