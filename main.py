"""Write the entry line for make.fun's "Your Cat's Name and Why It's Called That: One Line" bounty.

The entry names a cat Chairman Meow and gives one honest, concrete reason:
he seized the warm laptop at 2:14 a.m., planted himself on the only report
due at 9, and now runs every meeting from the keyboard. Short and specific
beats long and invented — the name is the joke, the timestamp and the report
are the proof, and "chairs every meeting" is the title paying off literally.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Chairman Meow — because he claimed the warm laptop at 2:14 a.m., sat on the only report due at 9, and now chairs every meeting from my keyboard."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if not 1 <= len(LINE) <= 280:
        sys.exit("line must be 1 to 280 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
