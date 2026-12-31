# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes AndriOS's picture, an "A" of two halves over an arch, as the launcher icon and
for the web. The shapes are those of app/src/dev/vab/andrios/BootAnimation.java, in a
108 x 108 canvas; change them there and here together.

usage: python3 tools/gen_logo.py
"""
import pathlib

LEFT = "M51.5,31L28.5,77L37,77A14.5,14.5 0 0 1 51.5,62.5Z"
RIGHT = "M56.5,31L79.5,77L71,77A14.5,14.5 0 0 0 56.5,62.5Z"
BLUE, CORAL, ROUND = "#2B2BD6", "#FF5A4F", 4


def vector(left, right):
    path = lambda d, c: (f'        <path android:pathData="{d}" android:fillColor="{c}" android:strokeColor="{c}"\n'
                         f'            android:strokeWidth="{ROUND}" android:strokeLineJoin="round" />\n')
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!-- Written by tools/gen_logo.py. -->\n'
            '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
            '    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">\n'
            '    <group android:pivotX="54" android:pivotY="54" android:scaleX="0.92" android:scaleY="0.92">\n'
            + path(LEFT, left) + path(RIGHT, right) + '    </group>\n</vector>\n')


def main():
    root = pathlib.Path(__file__).resolve().parents[1]
    drawable = root / "app/res/drawable"
    (drawable / "ic_launcher_foreground.xml").write_text(vector("@color/logo_left", "@color/logo_right"))
    (drawable / "ic_launcher_monochrome.xml").write_text(vector("#FFFFFF", "#FFFFFF"))
    paths = "".join(f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="{ROUND}" stroke-linejoin="round"/>\n'
                    for d, c in ((LEFT, BLUE), (RIGHT, CORAL)))
    (root / "assets/andrios-logo.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="18 18 72 72">\n{paths}</svg>\n')


if __name__ == "__main__":
    main()
