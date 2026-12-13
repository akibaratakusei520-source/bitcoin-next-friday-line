"""Bitcoin next Friday: one number, one reason."""

import os

LINE = (
    "$97,420 next Friday: ETF inflows are absorbing miner selling "
    "while funding stays flat, so spot bids, not leveraged longs, set "
    "the marginal price."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
