"""One line: the Wi-Fi router finally confesses why it dies every night."""

import os

OPENING = "Confession: I don't crash at the climax by accident"
REASON = "that's my only break from streaming your 'one last episode'"
AUDIENCE = "to six devices and a fridge that judges us both."

LINE = f"{OPENING} — {REASON} {AUDIENCE}"

assert 1 <= len(LINE) <= 280, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
