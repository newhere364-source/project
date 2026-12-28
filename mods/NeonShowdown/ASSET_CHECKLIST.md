# Neon Showdown — character and asset checklist

Target: Psych Engine 0.7.3

## Character roles

| Character | Engine role | Status |
|---|---|---|
| Boyfriend | Player (`boyfriend`) | JSON starter exists; sprite atlas still required |
| Girlfriend | Background support character | Original/classic-style asset integration still required |
| ChatGPT | Opponent (`dad` slot via song character selection) | JSON starter exists; sprite atlas still required |

## Boyfriend (player)

Configuration: `characters/boyfriend.json`

Expected atlas base name: `images/characters/BOYFRIEND`

Required animation prefixes: `BF idle dance`, `BF NOTE LEFT`, `BF NOTE DOWN`, `BF NOTE UP`, `BF NOTE RIGHT`, the four matching `MISS` prefixes, `BF HEY`, and `BF idle shaking`.

The atlas must be supplied as both a PNG sprite sheet and a matching XML Sparrow atlas. Frame names must match the JSON entries exactly. A reference/pose sheet is not itself a finished atlas.

## ChatGPT (opponent)

Configuration: `characters/chatgpt.json`

Expected atlas base name: `images/characters/chatgpt`

Required animation prefixes: `idle`, `singLEFT`, `singDOWN`, `singUP`, and `singRIGHT`. Add miss animations only if required. Supply a matching PNG and XML atlas.

## Stage

The Neon City stage scripts are present as starter code. Final background art, foreground details, lighting, and camera tuning still need to be added and tested in Psych Engine.

## Gameplay completion checklist

- [ ] Add and validate Boyfriend PNG/XML atlas.
- [ ] Add and validate ChatGPT PNG/XML atlas.
- [ ] Add Girlfriend visual asset and confirm stage placement.
- [ ] Create original instrumental and vocal tracks.
- [ ] Create and validate the Neon Battle chart in the Psych Engine chart editor.
- [ ] Add song/week menu integration.
- [ ] Test gameplay on desktop.
- [ ] Build and test Android APK using the exact Psych Engine 0.7.3 source/toolchain.

Do not describe the mod as playable or the APK as built until those tests succeed.