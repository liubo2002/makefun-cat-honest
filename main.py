"""Entry for make.fun: One Line Only: Your Cat's Honest Review of You.

Writes the one-line cat review to /output/entry.txt.
"""

ENTRY = "One star: he hired a crew to deep clean my territory, erasing a full year of scent-mapping in one afternoon."


def main() -> None:
    # Self-check against the competition gate: 1-120 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate allows 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
