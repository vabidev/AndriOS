# SPDX-License-Identifier: GPL-3.0-or-later
"""Gives a tree of iDroid's this fork's identity: AndriOS, dev.vab.andrios.

iDroid's TRADEMARKS.md asks a changed version for a name, a package name and a picture of its
own. This does the mechanical part, and doing it twice changes nothing. To take a newer iDroid:
run it on a branch of that version, commit, and merge that branch, so names never conflict.
References to iDroid's own issues, its authors and its license stay as they are.

usage: python3 tools/rebrand.py      (from the repository; the picture is tools/gen_logo.py's)
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME, REPO = "AndriOS", "vabidev/AndriOS"
# What says where the work comes from, or is about the original.
KEEP = {"tools/rebrand.py", "LICENSE", "TRADEMARKS.md", "README.md", "README.pt-BR.md"}
PACKAGE = [
    ("dev.idroid.panel", "dev.vab.andrios"),
    (r"dev\.idroid\.panel", r"dev\.vab\.andrios"),
    ("dev/idroid/panel", "dev/vab/andrios"),
    ("dev_idroid_panel", "dev_vab_andrios"),
]
# Texts outside the resources that name the app to its user, or where its releases are.
TEXTS = {
    "app/AndroidManifest.xml": [('android:label="iDroid"', f'android:label="{NAME}"')],
    "app/src/dev/vab/andrios/UpdateSite.java": [('REPO = "tiann/iDroid"', f'REPO = "{REPO}"'),
                                                 ('/iDroid-', f'/{NAME}-'), ('"iDroid-', f'"{NAME}-')],
    "app/src/dev/vab/andrios/UpdateCheck.java": [('SITE = "https://idroid.run"', f'SITE = "https://github.com/{REPO}"'),
                                                  ('"iDroid/"', f'"{NAME}/"'), ('"iDroid " + version', f'"{NAME} " + version')],
    "app/src/dev/vab/andrios/AboutPage.kt": [('Text("iDroid"', f'Text("{NAME}"')],
    "app/src/dev/vab/andrios/BackgroundService.java": [('MediaSession(this, "iDroid")', f'MediaSession(this, "{NAME}")')],
    "app/src/dev/vab/andrios/ExitReport.java": [('"iDroid "', f'"{NAME} "')],
    "app/src/dev/vab/andrios/FirmwareDownload.java": [("members iDroid needs", f"members {NAME} needs")],
    "app/src/dev/vab/andrios/LogShare.java": [('"- iDroid: "', f'"- {NAME}: "'), ("omitted by iDroid", f"omitted by {NAME}")],
    "tests/android/LogcatCoverageTest.java": [("omitted by iDroid", f"omitted by {NAME}")],
    "scripts/build-apk.sh": [("CN=iDroid debug", f"CN={NAME} debug")],
}


def files():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True).stdout
    return [f for f in out.decode().split("\0") if f]


def edit(name, change):
    path = ROOT / name
    if name in KEEP or path.is_symlink() or not path.is_file():
        return
    try:
        old = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return
    new = change(old)
    if new != old:
        path.write_bytes(new.encode("utf-8"))


def package(text):
    for a, b in PACKAGE:
        text = text.replace(a, b)
    return text


def main():
    for name in files():
        if "dev/idroid/panel/" in name:
            to = ROOT / name.replace("dev/idroid/panel/", "dev/vab/andrios/")
            to.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["git", "mv", name, str(to)], cwd=ROOT, check=True)
    for name in files():
        edit(name, package)
        if name.startswith("app/res/"):
            # all but the line that credits iDroid
            edit(name, lambda s: "".join(l if "about_fork" in l else l.replace("iDroid", NAME)
                                         for l in s.splitlines(True)))
        if name.startswith(("app/", "guest/", "tests/")):
            edit(name, lambda s: re.sub(r"iDroid (Assistant|Clip)\b", NAME + r" \1", s))
    for name, pairs in TEXTS.items():
        def change(s, pairs=pairs):
            for a, b in pairs:
                s = s.replace(a, b)
            return s
        edit(name, change)


if __name__ == "__main__":
    main()
