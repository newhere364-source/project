# Boyfriend sprite source

The user-provided source image is an 8192 x 4096 RGBA PNG. It contains multiple character poses, including classic Boyfriend (blue hair, red cap, microphone) as well as a skeleton character.

## Integration status

- The Psych Engine 0.7.3 character definition is in `characters/boyfriend.json`.
- The original PNG is not yet committed here: the connected GitHub file-writing action available in this session accepts text blobs, not local binary files.
- The source sheet is a mixed character sheet, not a ready-to-use Psych Engine Sparrow atlas. Before using it as a custom character, Boyfriend's frames must be extracted into a dedicated transparent PNG atlas and paired with a matching XML (or another supported atlas format), then the animation names/indices and offsets must be checked in-game.

For now, use Psych Engine's built-in Boyfriend character (`bf`) for the playable player slot. Do not point the character JSON at the mixed source sheet until the dedicated atlas and XML exist.
