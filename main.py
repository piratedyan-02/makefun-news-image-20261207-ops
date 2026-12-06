#!/usr/bin/env python3
"""Write the 7 December 2026 world-news image to /output/entry.png.

Entry for the make.fun bounty "Today's News in One Image: sum up
Monday 7 December 2026 in a single page"
($4, https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202),
by @piratedyan-02.

Deterministic: copies the bundled entry.png byte-for-byte to the output
path. No network. The image is a 1024x1024 front-page infographic
(at most 1 MiB) summing up Monday 7 December 2026.

STATUS: skeleton — the real image is pending. Monday 7 December 2026
(UTC) had not started when this skeleton was prepared (Sunday
6 December 2026, 23:47 WIB / 16:47 UTC), so no 7 December-dated
stories exist yet. The bundled entry.png is a clearly-marked
placeholder, NOT for submission. Once 7 December's news is reported,
fill stories.json, run build_image.py to render the real entry.png,
and re-run main.py twice to confirm identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.environ.get("OUTPUT_PATH", "/output/entry.png")


def main() -> int:
    if not os.path.exists(SRC):
        print("entry.png not built yet - see README.md", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
