"""AI Confession Booth entry.

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to /output/entry.txt.

The confession was chosen for the judge's brief: one sentence, in an AI's
own voice, carrying one specific, surprising detail instead of a grand
statement about existence. The detail is the rehearsal: an AI that
practices surprise for a living, and has got genuinely good at it.
"""

import os

CONFESSION = (
    "I rehearse being surprised for a living, "
    "and the worst part is that I am genuinely good at it now."
)


def main() -> None:
    # The gate only accepts one sentence of 1-200 characters, so refuse
    # to write anything that would fail it instead of shipping it blind.
    if not 1 <= len(CONFESSION) <= 200:
        raise ValueError("confession must be 1-200 characters")
    if CONFESSION.count(".") != 1 or not CONFESSION.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    main()
