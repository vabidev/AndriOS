<p align="center"><img src="assets/andrios-logo.svg" alt="" width="112" height="112"></p>
<h1 align="center">AndriOS</h1>
<p align="center">iOS on Android, inside an ordinary app. <b>A fork of <a href="https://github.com/tiann/iDroid">iDroid</a>.</b></p>
<p align="center"><a href="README.pt-BR.md">Português</a></p>

> **AndriOS is a modified version of [iDroid](https://github.com/tiann/iDroid), by
> [tiann](https://github.com/tiann) and its contributors.** What makes iOS run on Android is their
> work. AndriOS is not the official project and is not endorsed by it. Report AndriOS's problems
> here, not there.

An independent fork that aims at better performance and at fixing what its users report. It is
experimental: expect bugs, and keep nothing in it that you cannot lose.

## Changes from iDroid

Forked from [iDroid 0.15.1](https://github.com/tiann/iDroid/tree/v0.15.1) in December 2026.

- When the GPU host refuses up to three frames in a row, the last picture stays, where the screen
  went black for an instant. It hides those lost frames; their cause is still being looked for.
- A name, package (`dev.vab.andrios`), icon, boot animation and sound of its own. It installs
  beside iDroid and keeps its own iOS.
- iDroid Assistant (installing an IPA by sharing it) is left out for now.

The git history holds every change, on top of iDroid's own.

## What it needs

About 11 GB to download and 50 GB free, for iOS. AndriOS holds no Apple software: the app downloads
the firmware from Apple's servers. So far it has only been tried on a Poco F7 (Snapdragon 8s Gen 4,
Android 16). For the rest, see iDroid's [README](https://github.com/tiann/iDroid/blob/v0.15.1/README.md)
and the [known issues](KNOWN-ISSUES.md).

## Privacy and safety

- The app's permissions are iDroid's, no more. They let iOS use the camera, microphone, location,
  Bluetooth and Wi-Fi of the phone; Android asks before the sensitive ones.
- No ads, analytics or trackers were found in the app's code. The app itself contacts Apple (firmware)
  and GitHub (updates of this repository). What runs inside iOS has its own connections.
- Root and Shizuku are optional. So is the jailbreak bootstrap, which installs third-party software
  (Procursus, Irisin, OwnGoal): leave it alone if you do not know what it is.
- The APK is built debuggable, as iDroid's: anyone with ADB access to your unlocked phone can read
  the app's data.
- Logs you share hold details of your device and apps. Look through them before posting.

## Building

On Linux with the Android SDK, NDK 30.0.16248370, Go and Java 21:

```sh
ANDROID_HOME=... ANDROID_NDK=... scripts/repack-apk.sh iDroid-v0.15.1.apk
```

This compiles the app and `ikernel` from this tree and takes the iOS-side parts and GPU libraries,
unchanged, from iDroid's official APK. Their source is
[iDroid v0.15.1](https://github.com/tiann/iDroid/tree/v0.15.1). [docs/building.md](docs/building.md)
builds everything, for which a Mac is needed.

## License and credits

[GPL-3.0-or-later](LICENSE), as iDroid. The copyright of the original code stays with its authors.
The name "iDroid" and its picture belong to that project ([TRADEMARKS.md](TRADEMARKS.md)) and are
used here only to say where this work comes from.

GPU rendering uses [reims-vgpu](https://github.com/steelbrain/reims-vgpu),
[metal2vulkan](https://github.com/steelbrain/metal2vulkan) and [Mesa](https://www.mesa3d.org/). The
app lists every component's license in Settings → About.

iOS and iPhone are trademarks of Apple Inc.; Android is a trademark of Google LLC. AndriOS is not
affiliated with or endorsed by either.
