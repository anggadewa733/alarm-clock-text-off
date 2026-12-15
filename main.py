"""Entry for make.fun bounty u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.

Writes the alarm-clock entry text to entry.txt in the output directory.
"""
import os
from pathlib import Path

ENTRY = "Morning. I told the snooze button you two were 'on a break,' so it won't be taking your calls today."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
