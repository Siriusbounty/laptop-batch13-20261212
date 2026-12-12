"""Last words of a laptop dying at 1%: a charger farewell plus 47 open tabs."""

import os

LINE = (
    "Tell my charger I loved her, and delete the 47 tabs "
    "— I died as I lived: overheating for your research."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
