"""Write one funny, realistic prediction about 2030 to /output/entry.txt.

The joke updates a classic school excuse for the drone-delivery era:
the excuse gets more modern, but so does the teacher's fact-check.
"""

import os

LINE = (
    "In 2030, 'the dog ate my homework' retires: kids will blame the "
    "delivery drone, and teachers will check the tracking number."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged if it fits the one-line, 160-char gate."""
    if not line.strip():
        raise ValueError("prediction must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"prediction is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    print(f"{len(line)} characters, written to {path}")


if __name__ == "__main__":
    main()
