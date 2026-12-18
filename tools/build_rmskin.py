"""Build the StarlinkStats .rmskin package for a release.

Usage (from the repository root):
    python tools/build_rmskin.py 1.0

Creates dist/StarlinkStats_<version>.rmskin. An .rmskin is a zip archive with
RMSKIN.ini (and an optional RMSKIN.bmp header) at its root and the skin under
Skins/, followed by a 16-byte footer: the zip size (int64, little endian),
a flags byte and the key "RMSKIN\\0".
"""

import io
import os
import struct
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = "StarlinkStats"
AUTHOR = "Sustuso76"
HEADER_BMP = os.path.join(ROOT, "docs", "rmskin_header.bmp")

# Runtime files that must not be shipped
EXCLUDE_FILES = {"data.txt", "data.txt.tmp", "heartbeat.ini"}
EXCLUDE_DIRS = {"__pycache__"}

RMSKIN_INI = """[rmskin]
Name={name}
Author={author}
Version={version}
MinimumRainmeter=4.5.0
MinimumWindows=10.0
LoadType=Skin
Load={name}\\Download\\Download.ini
"""


def skin_files():
    base = os.path.join(ROOT, SKIN)
    for folder, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS)
        for name in sorted(files):
            if name in EXCLUDE_FILES or name.endswith(".pyc"):
                continue
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, base).replace(os.sep, "/")
            yield path, "Skins/%s/%s" % (SKIN, rel)


def build(version):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        ini = RMSKIN_INI.format(name=SKIN, author=AUTHOR, version=version)
        z.writestr("RMSKIN.ini", ini.replace("\n", "\r\n"))
        if os.path.exists(HEADER_BMP):
            z.write(HEADER_BMP, "RMSKIN.bmp")
        for path, arc in skin_files():
            z.write(path, arc)
    data = buf.getvalue()
    footer = struct.pack("<q", len(data)) + b"\x00" + b"RMSKIN\x00"

    out_dir = os.path.join(ROOT, "dist")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "%s_%s.rmskin" % (SKIN, version))
    with open(out, "wb") as f:
        f.write(data + footer)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/build_rmskin.py <version>")
    print(build(sys.argv[1]))
