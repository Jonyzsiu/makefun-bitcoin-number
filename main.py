#!/usr/bin/env python3
"""Call the Bitcoin Number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt. Pure standard library, deterministic output, no
network, no randomness, no time access. The call is a fixed string.
"""

import os

CALL = (
    "Bitcoin: $41,500 at 00:00 UTC on 8 December 2026. "
    "The $59,000-to-$43,000 flush is still unwinding: Friday's "
    "$40,800 low gets retested as leveraged longs keep deleveraging "
    "into the weekend and no dip buyers have stepped in yet."
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
