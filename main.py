"""Submit a one-line excuse for being late to make.fun."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = (
    "Sorry I'm late — my cat is asleep in my left shoe, "
    "my right shoe is his pillow, "
    "and moving either one feels legally like eviction."
)


def format_entry(excuse: str) -> str:
    """Require one nonempty line and append its final newline."""
    if not excuse.strip() or excuse.splitlines() != [excuse]:
        raise ValueError("The excuse must be a single nonempty line")
    return excuse + "\n"


def write_entry(destination: Path, text: str) -> None:
    """Write the contest entry as UTF-8, creating its directory if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))


def main() -> None:
    """Save the entry and echo it to the console."""
    text = format_entry(EXCUSE)
    write_entry(ENTRY_PATH, text)
    print(text, end="")


if __name__ == "__main__":
    main()
