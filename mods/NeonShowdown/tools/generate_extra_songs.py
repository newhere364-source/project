#!/usr/bin/env python3
"""Generate two additional original Neon Showdown songs, charts, and synthetic vocals."""
from pathlib import Path
import json, math, random, struct, subprocess, wave

ROOT = Path(__file__).resolve().parents[1]
SR = 22050
SONGS = [
    ("digital-rush", "Digital Rush", 165, [0, 7, 10, 12, 10, 7, 5, 3], [-12, -5, -8, -3], "bright"),
    ("final-response", "Final Response", 175, [0, 2, 7, 9, 12, 9, 7, 2], [-12, -10, -5, -7], "heavy"),
    ("overclocked", "OVERCLOCKED", 190, [0, 12, 7, 19, 15, 7, 22, 12], [-12, -5, -10, -3, -8, -1], "hardcore"),
    ("static-riot", "STATIC RIOT", 175, [0, 3, 7, 10, 7, 5, 2, 5], [-12, -5, -8, -3, -10, -1], "punk-funk"),
]

def write_ogg(path, data):
    wav_path = path.with_suffix(".wav")
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        frames = bytearray()
        for value in data:
            value = max(-0.9, min(0.9, value))
            frames += struct.pack("<h", int(value * 32767))
        wf.writeframes(frames)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_path),
                    "-c:a", "libvorbis", "-q:a", "4", str(path)], check=True)
    wav_path.unlink()

for slug, title, bpm, melody, bass_pattern, mood in SONGS:
    beat_sec = 60.0 / bpm
    beats_total = 128 if slug == "overclocked" else 96
    duration = beats_total * beat_sec
    total = int(SR * duration)
    random.seed(bpm)
    inst = [0.0] * total
    voices = [0.0] * total

    def add_voice(start, freq, length, style, amp):
        a = max(0, int(start * SR)); b = min(total, int((start + length) * SR))
        for idx in range(a, b):
            local = idx / SR - start
            env = min(1.0, local / 0.012) * min(1.0, max(0.0, (length-local)/0.04))
            phase = (local * freq) % 1.0
            if style == "bf":
                tone = (1 if phase < 0.5 else -1) * 0.6 + math.sin(2*math.pi*freq*2*local)*0.4
            else:
                tone = (math.sin(2*math.pi*freq*local) + .45*math.sin(2*math.pi*freq*2.02*local) + .2*math.sin(2*math.pi*freq*3.1*local))/1.65
            voices[idx] += tone * env * amp

    for n in range(total):
        t = n / SR
        eighth = int(t / (beat_sec / 2))
        beat = int(t / beat_sec)
        note = melody[eighth % len(melody)]
        f = 220.0 * (2.0 ** (note / 12.0))
        phase = (t * f) % 1.0
        if mood == "punk-funk":
            saw = 2.0 * phase - 1.0
            lead = 0.075 * saw + 0.065 * (1 if phase < .5 else -1) + 0.025 * math.sin(2*math.pi*f*2*t)
        else:
            lead = (1 if phase < .5 else -1) * (0.11 if mood == "bright" else 0.13)
        bass_step = (beat + (1 if mood == "punk-funk" and eighth % 2 else 0)) if mood == "punk-funk" else beat // 2
        bass_note = bass_pattern[bass_step % len(bass_pattern)]
        bf = 55 * (2.0 ** (bass_note / 12.0))
        low = (math.sin(2*math.pi*bf*t) + (0.28*math.sin(2*math.pi*bf*2*t) if mood == "punk-funk" else 0)) * (.25 if mood == "punk-funk" else (.22 if mood == "bright" else .26))
        within = t % beat_sec
        kick = math.exp(-within*19) * math.sin(2*math.pi*(48 + 105*math.exp(-within*23))*t) * (.34 if mood == "bright" else .4)
        snare_offset = t % (2*beat_sec)
        snare = (random.random()*2-1) * math.exp(-snare_offset*23) * .085 if snare_offset > beat_sec*.48 else 0
        hat = (random.random()*2-1) * .025 if (t % (beat_sec/2)) < .012 else 0
        inst[n] = lead + low + kick + snare + hat

    for beat_index in range(beats_total):
        is_bf = ((beat_index // 4) % 2 == 0)
        note = melody[beat_index % len(melody)] + (0 if is_bf else 5)
        start = beat_index * beat_sec + .03
        add_voice(start, 220 * (2 ** (note/12)), .18, "bf" if is_bf else "ai", .18)
        if beat_index % 4 in (1, 3):
            add_voice(start + beat_sec*.48, 220 * (2 ** (melody[(beat_index+3)%8]/12)), .12,
                      "ai" if is_bf else "bf", .12)

    song_dir = ROOT / "songs" / slug
    song_dir.mkdir(parents=True, exist_ok=True)
    write_ogg(song_dir / "Inst.ogg", inst)
    write_ogg(song_dir / "Voices.ogg", voices)

    sections = []
    for sec in range(beats_total // 4):
        section_notes = []
        for beat in range(4):
            lane = (beat + sec) % 4
            time_ms = (sec*4 + beat) * beat_sec * 1000
            section_notes.append([round(time_ms, 2), lane, 0])
            if beat in (1, 3):
                section_notes.append([round(time_ms + beat_sec*500, 2), (lane+2)%4 + 4, 0])
            if slug == "overclocked":
                section_notes.append([round(time_ms + beat_sec*250, 2), (lane+1)%4, 0])
                section_notes.append([round(time_ms + beat_sec*750, 2), (lane+3)%4 + 4, 0])
            if slug == "static-riot":
                section_notes.append([round(time_ms + beat_sec*250, 2), (lane+1)%4 + (4 if sec % 2 else 0), 0])
                section_notes.append([round(time_ms + beat_sec*750, 2), (lane+3)%4 + (0 if sec % 2 else 4), 0])
                if beat in (0, 2):
                    section_notes.append([round(time_ms + beat_sec*500, 2), (lane+2)%4, 0])
        sections.append({
            "sectionNotes": section_notes, "sectionBeats": 4,
            "mustHitSection": sec % 2 == 0, "changeBPM": False,
            "bpm": bpm, "altAnim": False, "gfSection": False
        })
    data_dir = ROOT / "data" / slug
    data_dir.mkdir(parents=True, exist_ok=True)
    chart = {"song": {
        "song": title, "notes": sections, "events": [], "bpm": bpm,
        "needsVoices": True, "speed": 1.35 if slug == "overclocked" else 1.0, "player1": "bf",
        "player2": "chatgpt", "gfVersion": "gf", "stage": "neon-city",
        "validScore": True
    }}
    (data_dir / f"{slug}.json").write_text(json.dumps(chart, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {title}: {bpm} BPM, {duration:.2f}s, instrumental, vocals, and chart")
