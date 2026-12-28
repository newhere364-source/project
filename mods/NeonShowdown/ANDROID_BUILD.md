# Android APK build roadmap

Target engine: **Psych Engine 0.7.3**.

## Important project status

This repository currently contains the NeonShowdown mod scaffold only. It does **not** contain the Psych Engine source tree, Android toolchain, or a built APK. A mod folder by itself cannot compile into an APK.

## Planned Android build workflow

1. Obtain the exact Psych Engine 0.7.3 source code from its official upstream repository and follow that version's build instructions.
2. Set up the Android build environment required by that source version (supported Haxe, libraries, Android SDK/NDK, Java, and platform tools).
3. Build and run the unmodified engine for Android first.
4. Copy `mods/NeonShowdown` into the engine's `mods` directory and test each asset, script, song, and chart.
5. Build a release APK using the engine version's documented Android target.
6. Test installation and gameplay on a real Android device before sharing the APK.

## Mod asset checklist

- [ ] Original ChatGPT rival sprite atlas and XML animation data
- [ ] Original Neon City background artwork
- [ ] Original song instrumental and vocals
- [ ] Chart for Neon Battle
- [ ] Song metadata and week/menu integration
- [ ] Android runtime testing

## Character policy

Boyfriend and Girlfriend keep their familiar classic FNF appearance for this fan mod. The new rival, stage artwork, music, and other newly created content should be original. Use assets only where you have permission to use them.
