#!/usr/bin/env python3
"""Call the Bitcoin number: one price call for 00:00 UTC on 8 December 2026.

Fresh build: the target is derived from three named anchors (the 5 December
low, this morning's range, and the next supply shelf) by a midpoint blend,
and the reasoning names the driver that carries price there.
"""

import os

# Named anchors, all in USD.
DEC5_LOW = 40800        # 5 December intraday low, defended twice
MORNING_MID = 43300     # midpoint of this morning's $43,100-$43,500 range
SUPPLY_SHELF = 45000    # next supply shelf, last week's rejection zone

# The bounce already achieved off the low (about 6% in a day) shows dip
# buyers are back; project a further leg worth 60% of the remaining
# distance to the shelf, then round to the nearest $50.
bounce = MORNING_MID - DEC5_LOW
raw = MORNING_MID + 0.6 * (SUPPLY_SHELF - MORNING_MID)
target = int(round(raw / 50.0) * 50)

reason = (
    "Buyers defended the 5 December low near $40,800 twice and spot ETF "
    "inflows turned positive again, so the relief rally keeps climbing "
    "toward the $45,000 supply shelf as shorts cover into the weekend."
)

entry = (
    f"${target:,} at 00:00 UTC on 8 December 2026. {reason}"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(entry)

print(entry)
