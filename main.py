"""One-Star Earth: An Alien's Verdict.

Writes a single one-star review of Earth, filed by a disappointed alien
tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13 standard library only.
"""

import os

ENTRY = (
    "The brochure promised seven natural wonders; I saw one, a queue of "
    "3,000 humans, and a gift shop selling the mountain in miniature. "
    "One star, no refund offered."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 250 characters.
    if not 1 <= len(ENTRY) <= 250:
        raise SystemExit(
            f"entry length {len(ENTRY)} outside the 1-250 character gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
