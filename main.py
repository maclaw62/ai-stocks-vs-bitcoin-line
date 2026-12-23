"""AI stocks or Bitcoin, one year out: a committed call."""

import os

LINE = (
    "AI stocks win the year: earnings compound every quarter, "
    "while Bitcoin still needs a new buyer to believe harder."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # no hedging


if __name__ == "__main__":
    main()
