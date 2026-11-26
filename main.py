"""One Line to Your Younger Self — make.fun entry.

Writes a single original line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure Python stdlib (os only). Deterministic:
the same bytes on every run. No trailing newline — the gate
counts 1-200 characters and the entry is one line.
"""

import os

def build_line():
    """Assemble the entry line from its three beats.

    Beat 1 — the concrete memory (object + exact age).
    Beat 2 — the older self's voice, present tense.
    Beat 3 — the turn: everything came true except the fear.
    """
    parts = [
        "At nine you buried a time capsule behind the swings with a ",
        "letter to your future self \u2014 I'm reading it now, kid, and ",
        "every word you wrote came true except the fear.",
    ]
    line = "".join(parts)
    assert 1 <= len(line) <= 200, "entry line must be 1-200 characters"
    return line


LINE = build_line()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
