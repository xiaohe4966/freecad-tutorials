#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Embed screenshots into a FreeCAD tutorial HTML as base64 data URIs.

Usage:
  python3 embed_images.py <tutorial.html> <shots_dir> [--width 1600] [--quality 87]

Replaces src="../shots_dir/NAME.png" (or src="shots_dir/NAME.png") with
data:image/jpeg;base64 URIs. Also prints total size.
"""
import base64
import io
import os
import re
import sys

from PIL import Image


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    html_path = sys.argv[1]
    shots_dir = sys.argv[2]
    width = 1600
    quality = 87
    if "--width" in sys.argv:
        width = int(sys.argv[sys.argv.index("--width") + 1])
    if "--quality" in sys.argv:
        quality = int(sys.argv[sys.argv.index("--quality") + 1])

    html = open(html_path, encoding="utf-8").read()
    dirname = os.path.basename(os.path.normpath(shots_dir))
    total = 0

    def to_uri(fname):
        im = Image.open(os.path.join(shots_dir, fname)).convert("RGB")
        if im.width > width:
            im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=quality, optimize=True)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), len(buf.getvalue())

    pat = re.compile(r'src="(?:\.\./)?%s/([^"]+?\.(?:png|jpg|jpeg))"' % re.escape(dirname))

    def repl(m):
        global total
        uri, size = to_uri(m.group(1))
        total += size
        print("embedded %s: %d KB" % (m.group(1), size // 1024))
        return 'src="' + uri + '"'

    html, n = pat.subn(repl, html)
    open(html_path, "w", encoding="utf-8").write(html)
    print("done: %d images, %d KB embedded, html %d KB" % (
        n, total // 1024, os.path.getsize(html_path) // 1024))


if __name__ == "__main__":
    main()
