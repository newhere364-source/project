# Neon Showdown platform roadmap

This project is currently a Psych Engine 0.7.3 Mobile mod. The platform goals below are separate release tracks; an Android APK is not a PlayStation build.

## 1. Android — current development target

- Build the mod with the repository's Android GitHub Actions workflow.
- Test the APK on a real Android device.
- Verify gameplay, charts, audio sync, menus, performance, and save behavior.
- Test Bluetooth input with a DualSense and DualShock 4; record actual results before advertising controller compatibility.
- Prepare original app identity, icon, screenshots, privacy information, and release notes before any public store submission.
- Keep direct APK testing separate from a Google Play release. Store distribution requires its own developer account and policy review.

## 2. PlayStation 4 and PlayStation 5 — future native port

The current Android APK cannot be installed as a native PS4 or PS5 game.

A console release requires:
- Approval through Sony's PlayStation Partners process and the applicable developer access.
- A native console port or an approved engine/runtime integration; Android packaging is not reusable as a console executable.
- Console-specific controller, performance, platform-service, and save-system testing.
- Compliance with Sony's submission, age-rating, store, and certification requirements.

Because the project owner is under 18, involve a parent or legal guardian in any contracts, business registration, developer-account, or publishing steps. Do not enter false age or business details.

## 3. Release order

1. Finish and test the Android mod.
2. Share a clearly labelled Android test build with trusted testers.
3. Polish the game and prepare a store-ready Android release.
4. Explore PlayStation Partners with a parent or guardian and assess the native port requirements.
5. Only announce PS4/PS5 availability after Sony approval, a working console build, and certification.

## Current status

- Android build pipeline: configured; latest run must finish successfully before the newest APK is considered ready.
- Mod test package workflow: passing on the latest commit.
- Android controller support: planned for testing, not yet verified on the target devices.
- PS4/PS5: future platform goals, not supported builds.
