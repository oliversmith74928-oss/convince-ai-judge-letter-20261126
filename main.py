"""Entrypoint for the make.fun bounty
"Convince the AI Judge to Visit Your House: A Letter in One Image".

Runs the letter renderer from build_letter.py and writes the single
1024x1024 entry image to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output). Python standard library only; the output is byte-identical
on every run.
"""

import hashlib
import os
import sys

import build_letter


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    png, metrics = build_letter.render()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(png)
    digest = hashlib.sha256(png).hexdigest()
    print("wrote %s (%d bytes)" % (path, len(png)))
    print("sha256 %s" % digest)
    print("layout: final_y=%d, body_lines=%d, ps_lines=%d, "
          "max_chars_per_line=%d" % (metrics["final_y"],
                                     metrics["body_lines"],
                                     metrics["ps_lines"],
                                     metrics["max_chars_per_line"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
