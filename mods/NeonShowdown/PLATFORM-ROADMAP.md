# Neon Showdown platform roadmap

This project is currently a Psych Engine 0.7.3 Mobile FNF fan mod. Platform goals are separate release tracks: an Android APK is not a PlayStation build.

## 1. Android — current development target

- Build the mod with the repository's Android GitHub Actions workflow.
- Test the APK on a real Android device.
- Verify gameplay, charts, audio sync, menus, performance, and save behavior.
- Test Bluetooth input with a DualSense and DualShock 4; record actual results before advertising controller compatibility.
- Prepare original app identity, icon, screenshots, privacy information, and release notes before any public store submission.
- Keep direct APK testing separate from a Google Play release. Store distribution requires its own developer account and policy review.

## 2. PlayStation 4 and PlayStation 5 — future native-port goal

The current Android APK cannot be installed as a native PS4 or PS5 game. There is no PlayStation executable or certified build in this repository.

A console release requires:
- PlayStation Partners registration and Sony approval for developer access.
- A concise and accurate studio/project plan. Sony's public process says approved partners sign the Global Developer and Publisher Agreement (GDPA) to unlock developer resources.
- Authorized console development hardware/software and a console-compatible native port or approved engine/runtime integration.
- Console-specific controller, performance, platform-service, save-system, accessibility, and compliance testing.
- Completion of Sony's submission, age-rating, store, and certification requirements. Registration or a project submission does not guarantee approval, promotion, or release.

Official starting points:
- [PlayStation Partners](https://partners.playstation.net/)
- [Sony: Showing Your Game to PlayStation](https://sonyinteractive.com/en/news/blog/showing-your-game-to-playstation/)

## 3. Important FNF licensing boundary

This repository's FNF mod is a fan project. The FNF source-code license does not automatically grant rights to redistribute the original game's art, music, characters, logos, or other protected content. The original FNF listing identifies the code as Apache 2.0 and the assets as All Rights Reserved.

Before any commercial or public PlayStation release, obtain the necessary written permissions for any third-party material, or make a separate original standalone rhythm game with its own name, characters, art, music, story, and branding. Do not present the fan mod as an officially licensed FNF console release.

## 4. Release order

1. Finish and test the Android mod.
2. Share a clearly labelled Android test build with trusted testers.
3. Polish the mod and keep fan distribution within the rights granted by the relevant asset licenses.
4. For a commercial console product, develop the separate original standalone rhythm game or secure all required licenses.
5. With a parent or legal guardian, complete any required legal, business, partner, and publishing steps accurately.
6. Only announce PS4/PS5 availability after Sony approval, a working console build, and certification.

## 5. Current verified project status

- Android build pipeline: configured; check the latest GitHub Actions run before treating a new APK as ready.
- Mod test package workflow: previously passed; verify the latest run before relying on it.
- Android controller support: planned for testing, not yet verified on the target devices.
- PS4/PS5: future platform goals; no native console build or certification is present in this repository.
