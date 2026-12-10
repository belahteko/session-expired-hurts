"""Write the session-expired one-liner to the entry file.

The joke: a security notice that logs you out, deletes the last hour
of your life, and invites you back to lose the next one.
"""

from pathlib import Path

ENTRY = (
    "For your security, we logged you out and deleted the last hour "
    "of your life. Please log in again to lose the next one."
)

# Competition gate: exactly one line of 1-199 characters.
MIN_CHARS = 1
MAX_CHARS = 199


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the gate."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry length out of range: {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if entry.strip() != entry:
        raise ValueError("entry must not have surrounding whitespace")
    if not entry.endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")
    return entry


def write_entry(entry: str) -> Path:
    """Write the entry to /output/entry.txt, falling back locally."""
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        output = Path(__file__).resolve().parent / "output" / "entry.txt"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(entry + "\n", encoding="utf-8")
    return output


def main() -> None:
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
