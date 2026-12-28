# BOOM — Boyfriend

BOOM is the mod's version of Boyfriend. BOOM is not a separate character: he is the playable BF identity for **FNF: NEON SHOWDOWN**.

## Character role
- Player-side character: `boyfriend`
- Character identity/name in the mod: BOOM
- Health icon: `bf`
- Core animations planned: idle dance, sing LEFT/DOWN/UP/RIGHT, miss LEFT/DOWN/UP/RIGHT, hey, and scared.

## Psych Engine asset requirements

The player character configuration is `boyfriend.json`. It points to the atlas:

`mods/NeonShowdown/images/characters/BOYFRIEND.png`
`mods/NeonShowdown/images/characters/BOYFRIEND.xml`

Those two atlas files must contain correctly named animation frames matching the entries in `boyfriend.json`. A pose sheet or reference image alone is not a Psych Engine atlas, so the character is not considered playable until the atlas is prepared and tested in Psych Engine 0.7.3.

## Next implementation steps
1. Prepare a clean BOOM/Boyfriend sprite atlas with the required animation names.
2. Add the atlas PNG and XML to the paths above.
3. Tune animation offsets and camera position in `boyfriend.json`.
4. Test BOOM as the player in a chart, including misses and idle transitions.
5. Build and test the Android APK from the complete Psych Engine project.
