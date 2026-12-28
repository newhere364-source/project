# Neon Showdown — Android test build status

## What this workflow creates

The GitHub Actions workflow named **Package Neon Showdown mod test build** checks the mod's required starter files and creates a downloadable ZIP of the mod folder. This ZIP is a **mod test package**, not an Android APK.

## How to get the test ZIP

1. Open the repository's **Actions** tab.
2. Open the latest successful **Package Neon Showdown mod test build** run.
3. In **Artifacts**, download **NeonShowdown-mod-test**.
4. Extract the ZIP and copy the `NeonShowdown` folder into the `mods` folder of a compatible Psych Engine 0.7.3 Android installation.

## APK status

No APK is included yet. This repository currently contains only the mod scaffold, not a complete Psych Engine 0.7.3 source project. An APK must be compiled from a compatible engine source tree with its Android build dependencies, then the mod assets must be integrated and tested. The starter character JSON files do not make the characters playable until their matching PNG/XML atlases exist, and the song still needs its audio and chart.

The Android build process documented by Android-capable Psych Engine forks uses the engine's own source project and Android toolchain; a mod ZIP cannot be renamed into an APK.

## Current checklist

- [x] Boyfriend player character JSON starter
- [x] ChatGPT opponent JSON starter
- [x] Neon City generated-geometry stage script
- [x] Neon Battle intro script
- [x] GitHub Actions mod ZIP test-package workflow
- [ ] Boyfriend PNG/XML sprite atlas
- [ ] ChatGPT PNG/XML sprite atlas
- [ ] Girlfriend visual asset
- [ ] Neon Battle instrumental/vocals and chart
- [ ] Integrate mod into Psych Engine 0.7.3 source
- [ ] Build and install a real Android APK
