#!/usr/bin/env python3
"""ETH Tomorrow forecast: writes one short price call to /output/entry.txt.

Deterministic, stdlib only, no network. The forecast is a single clear view
built from the Dec 5 market facts: the crash from $1,670 to a $1,243 low,
$43B of volume, and leveraged holders underwater.
"""

import os

FORECAST = (
    "ETH tomorrow: lower, toward $1,290. The Dec 5 crash - open $1,427, "
    "low $1,243, $43B of volume - was capitulation, not a bottom: a 25% "
    "two-day drawdown from $1,670 leaves leveraged longs underwater, and "
    "BitMine sitting on ~$12B of unrealized losses means every bounce gets "
    "sold into by holders desperate to de-risk. The $20M '7 Siblings' buy "
    "is noise against $43B of flow. Below $1,420 ETH stays bearish: the "
    "Dec 4 close of $1,414 is now resistance, and sellers defend that "
    "level. Invalidation: a daily close above $1,420."
)


def main() -> None:
    text = FORECAST.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"forecast length {len(text)} outside 1-600 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
