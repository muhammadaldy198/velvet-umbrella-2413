"""Emit the umbrella cat picture for the grader.

entry.jpg next to this program is the reviewed square frame. The gate
reads a whole JPEG from /output/entry.png, so copy bytes exactly and
let the judged picture match the thumbnail that was approved locally.
"""

import os
import shutil
import sys

CEILING = 1048576  # the one-mebibyte picture ceiling


def reviewed():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def markers_ok(path):
    """Start and end JPEG markers both present means not truncated."""
    with open(path, "rb") as handle:
        first = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        last = handle.read(2)
    return first == b"\xff\xd8" and last == b"\xff\xd9"


def main():
    source = reviewed()
    destination = os.path.join(os.sep + "output", "entry.png")
    if not os.path.isfile(source) or not markers_ok(source):
        print("reviewed frame missing or cut: " + source, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    if size == 0 or size > CEILING or not markers_ok(destination):
        print("local gate refused output: " + str(size), file=sys.stderr)
        return 1
    print("cat stayed dry: entry.png, " + str(size) + " bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
