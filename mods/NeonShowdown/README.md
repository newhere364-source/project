# FNF: Neon Showdown — Psych Engine 0.7.3 mod

This is the first original mod project for FNF: Neon Showdown, targeting the Psych Engine 0.7.3 mobile fork.

## Week 1: Neon Showdown
- Player: Boyfriend (bf)
- Opponent: ChatGPT (chatgpt)
- Companion: Girlfriend (gf)
- Song: Neon Battle
- Stage: Neon City
- Tempo: 150 BPM

## Generated assets

Run python3 mods/NeonShowdown/tools/generate_assets.py to generate:
- images/characters/chatgpt.png and chatgpt.xml — five-pose original ChatGPT atlas.
- images/icons/icon-chatgpt.png — opponent health icon.
- songs/neon-battle/Inst.ogg — original generated chiptune instrumental.
- data/neon-battle/neon-battle.json — 150 BPM chart.

Both GitHub Actions workflows run this generator before packaging/building, so these generated files are included in their artifacts.

## Music discovery

MusicAtlas playlist inspiration for the sound direction:
- [Music for Gaming](https://musicatlas.ai/playlists/for-gaming) — glitchy bass, cinematic synths, and futuristic textures.

MusicAtlas is used for discovery and inspiration. The mod's instrumental is generated as an original track; playlist recordings are not bundled.

## Current limitations

- ChatGPT's generated atlas is a simple original placeholder design and still needs in-game animation/offset validation.
- Boyfriend and Girlfriend still rely on the compatible engine's original character assets.
- The generated chart needs in-game playtesting and balancing.
- Neon City needs final art and visual polish.

## Build and test

- [Android APK workflow](https://github.com/newhere364-source/project/actions/workflows/android-apk.yml)
- [Mod package workflow](https://github.com/newhere364-source/project/actions/workflows/mod-test-package.yml)

Do not treat a successful CI build as proof that every character animation, chart note, or stage detail has been fully playtested.
