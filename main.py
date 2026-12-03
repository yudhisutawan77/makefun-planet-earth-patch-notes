"""Planet Earth v2.0 Patch Notes — one-line entry.

Writes the patch note to the grader's output location, resolved in
this order: ENTRY_OUT, MAKEFUN_OUTPUT_DIR, /output/entry.txt, then
the current working directory as a last resort.
"""

import os
import sys

ENTRY_TEXT = (
    "Fixed: mosquitoes now require a subscription; "
    "the free tier includes one bite per ankle."
)


def pick_entry_path():
    """Pick where entry.txt goes, following the grader's contract."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def emit_entry(path):
    """Write the patch note to path, creating its folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY_TEXT)


def main():
    try:
        emit_entry(pick_entry_path())
    except OSError:
        emit_entry(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
