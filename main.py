"""One Line Only: Your Cat's Honest Review of You.

Writes a single line (at most 120 characters) to /output/entry.txt,
falling back to ./entry.txt when /output is unavailable.
"""

from pathlib import Path

ENTRY = (
    "2 stars: my human dangles a bare ankle under the duvet like an "
    "invitation, then screams at 3am when I RSVP with teeth."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY, encoding="utf-8")
        written = primary
    except OSError:
        written = Path("./entry.txt")
        written.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"length: {len(ENTRY)} characters -> {written}")


if __name__ == "__main__":
    main()
