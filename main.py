#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one status line (<=140 chars) to /output/entry.txt.
Pure Python stdlib only.
"""
import os

LINE = (
    "Production picked 3 a.m. to faint; we're here, your data is safe, "
    "and we're reviving it — next update in 15 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify exactly what the judge will see.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE
    assert 1 <= len(written) <= 140
    assert "\n" not in written.strip()
    print(f"{len(written)} chars: {written}")


if __name__ == "__main__":
    main()
