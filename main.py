from pathlib import Path

LINE = "Four billion years pulling your tides, and Earth's thank-you was a flag, two golf balls, and a species that still howls at me."

OUTPUT = Path("/output/entry.txt")

def validate(line: str) -> None:
    """Enforce the bounty contract: exactly one line, 1-140 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if len(line.encode("utf-8")) > 140:
        raise ValueError("entry must be at most 140 UTF-8 bytes")

def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
