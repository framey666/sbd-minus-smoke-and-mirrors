"""Builds the book's hand-laid-out figures.

Writes:
  docs/assets/figures/sbd-ten-principles.svg   (how the principles fit together)
  docs/assets/figures/sbd-seven-steps.svg      (the seven steps as one flow)
  docs/manual/appendix-c-crosswalk.md          (principles against steps)

Edit the drawing scripts beside this file, never the outputs: they are
rewritten each time. Run from the book's folder:

    python tools/figures/build_figures.py

Plain standard-library Python: no network, nothing run, nothing installed.
It writes only the three files above.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import crosswalk  # noqa: E402
import hierarchy  # noqa: E402
import seven_steps  # noqa: E402


def write(relative_path, text):
    path = os.path.join(ROOT, relative_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", relative_path)


def main():
    write("docs/assets/figures/sbd-ten-principles.svg", hierarchy.SVG + "\n")
    write("docs/assets/figures/sbd-seven-steps.svg", seven_steps.SVG + "\n")
    write("docs/manual/appendix-c-crosswalk.md", crosswalk.page())


if __name__ == "__main__":
    main()
