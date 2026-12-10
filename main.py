"""Write a one-line BTC closing-price call to /output/entry.txt."""

import os

LINE = (
    "BTC closes Friday at $50,917 as $50,000 call gamma forces dealer "
    "buying, spot ETFs take in $380M, and trapped shorts cover into expiry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
