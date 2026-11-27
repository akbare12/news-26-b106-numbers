#!/usr/bin/env python3
"""Entry program for news-26-b106-numbers (make.fun news-image-20261126).

The image is rendered at build time by gen.py and committed to this
repository as entry.png next to this file. This program only copies
that committed image into the grader's output directory.

It uses the Python standard library only (os, shutil). No third-party
package is imported, because the grader runs in a stdlib-only
environment: importing PIL or numpy here would fail the run.

Layout V102: masthead, timeline strip, three-column heroes, a 2x5
card grid, ALSO (37 items, two columns) beside a world map, and a
footer with a DATE CHECK. The page sums up Thursday 26 November
2026 in 50 stories across 10 regions.

Heroes: the Macy's 100th Thanksgiving Parade postponed by the storm,
the IRGC claim of two tankers hit by mines in the Strait of Hormuz,
and the global market rebound after the new US tariff salvo.

Output contract: the file written is entry.png inside the directory
named by MAKEFUN_OUTPUT_DIR (default "out"), created if needed.

The copy is byte-for-byte: no re-encoding, no resize, no metadata
change. What the grader sees is exactly the committed image, so the
build-time render and the graded file can never drift apart.

Failure modes handled here:
- committed image missing: exit with a clear message, no empty file;
- output directory missing: created before the copy;
- copied file empty or not a PNG: exit with a clear message.
"""

import os
import shutil


# PNG signature: the first eight bytes of every valid PNG file.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# Hard limit from the bounty rules: at most 1 MiB, at most 1024x1024.
MAX_BYTES = 1048576


def output_dir():
    """Return the grader's output directory, defaulting to "out"."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def source_path():
    """Return the path of the committed image next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def dest_path(out_dir):
    """Return the destination path for the entry image."""
    return os.path.join(out_dir, "entry.png")


def copy_entry():
    """Copy the committed image to the grader's output directory."""
    src = source_path()
    out_dir = output_dir()
    dst = dest_path(out_dir)
    if not os.path.isfile(src):
        raise SystemExit("missing committed image: %s" % src)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    return dst


def check_copied(dst):
    """Verify the copied file exists and is a non-empty PNG."""
    if not os.path.isfile(dst):
        raise SystemExit("output was not written: %s" % dst)
    size = os.path.getsize(dst)
    if size <= 0:
        raise SystemExit("output is empty: %s" % dst)
    with open(dst, "rb") as fh:
        magic = fh.read(8)
    if magic[:8] != PNG_MAGIC:
        raise SystemExit("output is not a PNG file: %s" % dst)
    if size > MAX_BYTES:
        raise SystemExit("output exceeds 1 MiB: %s" % dst)
    return size


def report(dst, size):
    """Print a one-line summary of the copied entry for the logs."""
    print("wrote %s (%d bytes)" % (dst, size))


def main():
    dst = copy_entry()
    size = check_copied(dst)
    report(dst, size)


if __name__ == "__main__":
    main()
