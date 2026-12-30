# Neon Showdown controller test plan

This is a single-player rhythm game. A controller is used instead of the keyboard; it does not add a second player.

## Current target

- Android: test Bluetooth gamepads with the existing Psych Engine 0.7.3 Mobile input layer.
- PlayStation 4 / PlayStation 5: future port targets only. This repository does not contain a PlayStation build, and a retail console cannot install the Android APK.

## Controllers to test

- DualSense (PS5)
- DualShock 4 (PS4)

## Android test procedure

1. Pair one controller in Android Settings → Bluetooth.
2. Launch Neon Showdown.
3. Check that the game recognizes the controller in the engine's control settings.
4. Bind four note directions to the D-pad or preferred face buttons.
5. Check confirm, back, pause, and menu navigation.
6. Play each Week 1 song and check for missed, repeated, or stuck inputs.
7. Repeat with the other controller.

Button labels and Bluetooth mappings can vary by Android device and engine build. Confirm the actual detected inputs in-game instead of assuming a fixed mapping.

## Proposed gameplay layout

| Action | Suggested binding |
|---|---|
| Notes | D-pad or face buttons |
| Confirm / accept | Cross (✕) |
| Back | Circle (○) |
| Pause | Options |
| Menu movement | D-pad |

These are proposed bindings for testing, not a claim that a PlayStation-native build is available.

## PlayStation port requirements

A future PS4/PS5 release requires Sony developer approval, authorized console development access, a console-compatible port, and platform certification. The Android APK cannot be installed directly on PS4 or PS5.
