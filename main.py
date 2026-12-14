"""Write the one-line entry for the make.fun bounty."""

import os

ENTRY = (
    "My AI assistant apologizes so politely for being wrong that "
    "I've started saying 'no, my bad' to a chatbot."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    # Keep the judged text clean: no padding, no doubled spaces.
    assert ENTRY == ENTRY.strip() and "  " not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
