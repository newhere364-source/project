#!/usr/bin/env python3
"""Create original, beat-synchronised synthetic vocal beeps for Neon Battle."""
from pathlib import Path
import math, random, struct, subprocess, wave, json

ROOT = Path(__file__).resolve().parents[1]
SONG = ROOT / "songs" / "neon-battle"
CHART = ROOT / "data" / "neon-battle" / "neon-battle.json"
SONG.mkdir(parents=True, exist_ok=True)

SR = 22050
BPM = 150
BEAT = 60.0 / BPM
DURATION = 38.4
TOTAL = int(SR * DURATION)
# A short, original two-character call/response motif. No sampled or copyrighted audio.
bf_notes = [0, 3, 7, 10, 7, 5, 3, 2]
ai_notes = [12, 10, 8, 7, 8, 10, 5, 3]
audio = [0.0] * TOTAL
random.seed(27)

def add_voice(start, freq, length, kind, amp=0.19):
    first = max(0, int(start * SR))
    last = min(TOTAL, int((start + length) * SR))
    for i in range(first, last):
        local = (i / SR) - start
        attack = min(1.0, local / 0.012)
        release = min(1.0, max(0.0, (length - local) / 0.045))
        env = attack * release
        phase = (local * freq) % 1.0
        if kind == "bf":
            # Bright, compact 8-bit syllable.
            tone = (1.0 if phase < 0.5 else -1.0) * 0.65 + math.sin(2*math.pi*freq*2*local)*0.35
        else:
            # Slightly metallic AI vowel, built from harmonics.
            tone = (math.sin(2*math.pi*freq*local)
                    + 0.42*math.sin(2*math.pi*freq*2.03*local)
                    + 0.18*math.sin(2*math.pi*freq*3.1*local)) / 1.6
        audio[i] += tone * env * amp

for beat_index in range(int(DURATION / BEAT)):
    bar = beat_index // 4
    beat_in_bar = beat_index % 4
    # Each bar alternates the lead voice; short offbeat replies add FNF-style chatter.
    is_bf = (bar % 2 == 0)
    note = (bf_notes if is_bf else ai_notes)[beat_index % 8]
    freq = 220.0 * (2.0 ** (note / 12.0))
    start = beat_index * BEAT + 0.035
    add_voice(start, freq, 0.19, "bf" if is_bf else "ai")
    if beat_in_bar in (1, 3):
        reply_note = ai_notes[(beat_index + 3) % 8] if is_bf else bf_notes[(beat_index + 5) % 8]
        reply_freq = 220.0 * (2.0 ** (reply_note / 12.0))
        add_voice(start + BEAT * 0.48, reply_freq, 0.13, "ai" if is_bf else "bf", 0.13)

wav_path = SONG / "Voices.wav"
with wave.open(str(wav_path), "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for value in audio:
        value = max(-0.88, min(0.88, value))
        frames += struct.pack("<h", int(value * 32767))
    wf.writeframes(frames)

subprocess.run([
    "ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_path),
    "-c:a", "libvorbis", "-q:a", "4", str(SONG / "Voices.ogg")
], check=True)
wav_path.unlink()

if CHART.exists():
    data = json.loads(CHART.read_text(encoding="utf-8"))
    data["song"]["needsVoices"] = True
    CHART.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

print("Generated original Boyfriend/ChatGPT-style synthetic Voices.ogg")
