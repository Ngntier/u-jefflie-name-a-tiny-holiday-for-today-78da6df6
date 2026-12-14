"""A pocket-sized celebration, delivered as one line."""

import os
from pathlib import Path

HOLIDAY = (
    "Festival of the Half-Risen Sock: pull one sock to your knee, "
    "leave its twin slouching, and toast the laundry basket with cocoa."
)


def main() -> None:
    assert "\n" not in HOLIDAY and len(HOLIDAY) <= 140
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(HOLIDAY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
