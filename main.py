# SPDX-License-Identifier: MIT
"""Entry for The One-Sentence Office Joke-Off on make.fun.

Writes one original one-sentence office joke to /output/entry.txt.
"""

from pathlib import Path

JOKE = "HR installed a suggestion box and emptied it straight into the shredder, which is the most efficient thing this company has ever done."


def main() -> None:
    assert 1 <= len(JOKE) <= 199
    assert JOKE.count(".") == 1
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE, encoding="utf-8")
    print(f"Wrote {len(JOKE)} characters to {output_path}")


if __name__ == "__main__":
    main()
