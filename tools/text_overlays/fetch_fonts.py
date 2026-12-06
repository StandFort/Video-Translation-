"""Download the overlay fonts from the Google Fonts repository into ./fonts.

All fonts are under the SIL Open Font License (free for commercial use); each family's OFL text is
saved next to its files. Variable fonts are cut into the static weights the renderer uses, so the
renderer only ever loads plain .ttf files.

    python fetch_fonts.py          # skip files that already exist
    python fetch_fonts.py --force  # download and rebuild everything
"""
import argparse
import io
import sys
import urllib.request
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"
BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl"

# family dir on google/fonts -> list of (source file, output file, axis values or None for static)
FAMILIES = {
    "barlowcondensed": [
        ("BarlowCondensed-SemiBold.ttf", "BarlowCondensed-SemiBold.ttf", None),
        ("BarlowCondensed-Bold.ttf", "BarlowCondensed-Bold.ttf", None),
    ],
    "inter": [
        ("Inter[opsz,wght].ttf", "Inter-Regular.ttf", {"wght": 400, "opsz": 28}),
        ("Inter[opsz,wght].ttf", "Inter-Medium.ttf", {"wght": 500, "opsz": 28}),
    ],
    "ibmplexmono": [
        ("IBMPlexMono-Regular.ttf", "IBMPlexMono-Regular.ttf", None),
    ],
    "sourceserif4": [
        ("SourceSerif4-Italic[opsz,wght].ttf", "SourceSerif4-Italic.ttf", {"wght": 400, "opsz": 60}),
    ],
    "notosanssc": [
        ("NotoSansSC[wght].ttf", "NotoSansSC-SemiBold.ttf", {"wght": 600}),
    ],
    "notoemoji": [
        ("NotoEmoji[wght].ttf", "NotoEmoji-Regular.ttf", {"wght": 400}),
    ],
}


def fetch(url):
    url = url.replace("[", "%5B").replace("]", "%5D")
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    FONTS.mkdir(exist_ok=True)
    for family, items in FAMILIES.items():
        lic = FONTS / f"OFL-{family}.txt"
        if args.force or not lic.exists():
            lic.write_bytes(fetch(f"{BASE}/{family}/OFL.txt"))
        cache = {}
        for src, out, axes in items:
            dst = FONTS / out
            if dst.exists() and not args.force:
                print(f"ok      {out}")
                continue
            if src not in cache:
                print(f"get     {family}/{src}")
                cache[src] = fetch(f"{BASE}/{family}/{src}")
            data = cache[src]
            if axes is None:
                dst.write_bytes(data)
            else:
                font = TTFont(io.BytesIO(data))
                static = instancer.instantiateVariableFont(font, axes, updateFontNames=True)
                static.save(dst)
            print(f"wrote   {out}")
    print("fonts ready in", FONTS)


if __name__ == "__main__":
    sys.exit(main())
