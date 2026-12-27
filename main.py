"""Write the single-line contest entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "The vet typed, stopped, and I apologized to the scale for the cat's midnight snacks."


def main() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_bytes(data)


if __name__ == "__main__":
    main()
