"""Write the one-line session-expired entry to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "Session expired, please log in again — the page forgot you, "
    "your work, and every reason you ever trusted that little autosave icon."
)


def write_entry_line(path: Path = OUTPUT_PATH) -> None:
    """Create the output directory if needed, then write the line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    path.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry_line()


if __name__ == "__main__":
    main()
