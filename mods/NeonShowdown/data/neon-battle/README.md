# Neon Battle

Week 1's original song for FNF: Neon Showdown.

- Engine target: Psych Engine 0.7.3 Mobile
- Tempo: 150 BPM
- Length: 38.4 seconds
- Player: Boyfriend
- Opponent: ChatGPT
- Stage: Neon City

## Generated song assets

Run both scripts from the repository root:

```bash
python3 mods/NeonShowdown/tools/generate_assets.py
python3 mods/NeonShowdown/tools/generate_vocals.py
```

They generate:

- `songs/neon-battle/Inst.ogg` — original chiptune/EDM instrumental.
- `songs/neon-battle/Voices.ogg` — original synthesized call-and-response vocal beeps.
- `data/neon-battle/neon-battle.json` — 150 BPM Psych Engine chart, marked as requiring voices.
- ChatGPT's five-pose sprite atlas and HUD icon.

Both GitHub Actions workflows run these generators before packaging or building the Android APK. The vocal sounds are synthesized for this mod and do not use recordings from existing songs.

## Playtesting still needed

The generated chart and character poses must be tested in Psych Engine on-device. Note timing, animation offsets, and difficulty may need adjustment after a real playthrough.
