from pathlib import Path

OPENING = "You look great."
PUNCHLINE = "The toothpaste on your shirt is just an accessory now. Own it."
ENTRY_TEXT = " ".join((OPENING, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
