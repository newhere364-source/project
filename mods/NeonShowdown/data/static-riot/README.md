# STATIC RIOT

Original punk-funk boss battle song for FNF: Neon Showdown.

- Tempo: 175 BPM
- Style: crunchy guitar-like synth riffs, syncopated funky bass, punchy drums
- Vocals: original synthesized Boyfriend/ChatGPT-style FNF beep call-and-response
- Player: Boyfriend (`bf`)
- Opponent: ChatGPT (`chatgpt`)
- Stage: Neon City (`neon-city`)

## Generated files

Run from the repository root:

```bash
python3 mods/NeonShowdown/tools/generate_extra_songs.py
```

This creates `songs/static-riot/Inst.ogg`, `songs/static-riot/Voices.ogg`, and `data/static-riot/static-riot.json` under `mods/NeonShowdown/`.

The chart uses alternating player/opponent call-and-response sections and extra syncopated notes for the punk-funk groove. All audio is synthesized originally for this mod; no existing recordings are sampled.

## Playtest checklist

- [ ] Check chart timing and note ownership in Psych Engine 0.7.3.
- [ ] Check the instrumental/vocal mix and character animations in-game.
- [ ] Adjust difficulty after a real playthrough on desktop and Android.
