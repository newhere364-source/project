# Android APK build

The Android APK is built in GitHub Actions with a mobile-capable Psych Engine 0.7.3 source tree.

## Start a build

1. Open the repository's **Actions** tab.
2. Select **Build Neon Showdown Android APK**.
3. Tap **Run workflow**, choose the `main` branch, then tap **Run workflow** again.
4. Open the run after it finishes. A successful run has an artifact named **NeonShowdown-Android-APK**.
5. Download that artifact ZIP and extract `NeonShowdown.apk` on your Android phone.

A push changing `mods/**` also starts this workflow automatically.

## Important current limitations

This workflow is an experimental source-build pipeline, not a prebuilt APK. GitHub must finish the build successfully before an APK artifact exists. The mod is copied into the engine's bundled example-mods folder, but the mod is not yet complete: its Boyfriend and ChatGPT sprite atlases, Girlfriend assets, song audio, and chart still need to be added. The current APK, if the engine build succeeds, is therefore a test engine package and may not yet contain playable Neon Showdown content.

The workflow downloads the mobile Psych Engine 0.7.3 source from FunkinPortingMobile at build time. It does not copy that engine's source into this repository.
