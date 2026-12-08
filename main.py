"""The Office One-Liner Open entry.

The joke is built on a concrete, relatable office ritual (the 15-minute
standup) and lands its twist in the final words: one coworker hears a
routine status question as an invitation to tell his life story. Keeping
the punchline at the very end, naming the coworker, and using exact
numbers (15 vs 55 minutes) makes the escalation specific instead of a
generic complaint about long meetings.
"""

import os

# The single line judged by the competition. Plain ASCII, one line.
ENTRY = "Our 15-minute standup becomes 55 when Dave treats 'any blockers?' as a memoir prompt."


def write_entry(entry: str) -> str:
    """Write the one-liner to entry.txt in the grader output directory."""
    # Guard the format contract before writing: exactly one ASCII line.
    assert entry.isascii(), "entry must be plain ASCII"
    assert "\n" not in entry and entry.strip() == entry, "entry must be one trimmed line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
