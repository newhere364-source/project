# FNF: Neon Showdown — Psych Engine 0.7.3 Mobile

An original single-player FNF mod project for Android, featuring Boyfriend, Girlfriend, and a custom ChatGPT rival.

![Neon Showdown cover art](images/neon-showdown-cover.svg)

## Week 1: Neon Showdown

| Song | BPM | Sound |
|---|---:|---|
| Neon Battle | 150 | Chiptune / EDM boss intro |
| Digital Rush | 165 | Bright arcade synth rush |
| Final Response | 175 | Heavier, dramatic final battle |
| OVERCLOCKED | 190 | High-speed hardcore/glitch boss battle |
| STATIC RIOT | 175 | Original punk-funk boss battle with guitar-like synth, funky bass, and FNF beeps |

- Player: Boyfriend (`bf`)
- Opponent: ChatGPT (`chatgpt`)
- Companion: Girlfriend (`gf`)
- Stage: Neon City
- Mode: single-player rhythm battles

## Controller testing

The first controller target is Android Bluetooth gamepads, using the input support provided by the Psych Engine build. Planned test controllers are the PS5 DualSense and PS4 DualShock 4. Check [the controller test plan](CONTROLLER-TESTING.md) for pairing, suggested bindings, and test steps.

Controller compatibility has not yet been verified on the user's devices. PlayStation 4 and PlayStation 5 are future port targets, not current supported platforms.

## Generated assets

Run from the repository root:

```bash
python3 mods/NeonShowdown/tools/generate_assets.py
python3 mods/NeonShowdown/tools/generate_vocals.py
python3 mods/NeonShowdown/tools/generate_extra_songs.py  # includes STATIC RIOT
```

The scripts create ChatGPT's five-pose sprite atlas and HUD icon, original instrumentals, synthetic vocal tracks, and charts. Both GitHub Actions workflows run the generators before packaging/building.

## MusicAtlas inspiration

MusicAtlas discovery helped guide the sound toward glitchy bass, cinematic synths, and futuristic gaming textures:
- [Music for Gaming](https://musicatlas.ai/playlists/for-gaming)
- [This Is EDM](https://musicatlas.ai/playlists/this-is-edm)

The mod audio is generated originally for this project; no playlist recordings or existing song audio are bundled.

## Playtesting notes

The generated charts and character poses still need in-game playtesting and balancing. Boyfriend and Girlfriend use the compatible engine's existing assets. A successful CI build confirms packaging/build steps, not that every animation, chart, or controller has been playtested on-device.

## Build workflows

- [Android APK](https://github.com/newhere364-source/project/actions/workflows/android-apk.yml)
- [Mod test package](https://github.com/newhere364-source/project/actions/workflows/mod-test-package.yml)

## Platform release roadmap

See [PLATFORM-ROADMAP.md](PLATFORM-ROADMAP.md) for the Android release steps and the separate future PS4/PS5 native-port requirements.
