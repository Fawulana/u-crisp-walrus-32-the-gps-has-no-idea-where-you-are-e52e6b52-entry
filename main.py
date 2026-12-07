# SPDX-License-Identifier: MIT
"""GPS joke entry for make.fun: The GPS Has No Idea Where You Are.

Writes exactly one joke line to /output/entry.txt: a single line of
dialogue in the voice of a GPS unit speaking to a driver who is
completely lost. Deterministic, offline, stdlib only.

The joke: the GPS delivers its most confident line ("You have arrived")
and then, in the same calm register, admits it is exactly as lost as
the driver. The single word "either" is the punchline.
"""

import os

LINE = "You have arrived at your destination. I have no idea where that is either."


def main() -> None:
    # The grader runs in a sandbox with /output; fall back to a local
    # ./output directory when /output is not writable (local runs).
    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("no writable output path for entry.txt")


if __name__ == "__main__":
    main()
