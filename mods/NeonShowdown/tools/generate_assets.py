#!/usr/bin/env python3
"""Generate the original Neon Showdown character atlas, chart, and instrumental."""
from pathlib import Path
import math, random, struct, subprocess, wave
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
CHAR_DIR = ROOT / "images" / "characters"
SONG_DIR = ROOT / "songs" / "neon-battle"
CHART_DIR = ROOT / "data" / "neon-battle"
CHAR_DIR.mkdir(parents=True, exist_ok=True)
SONG_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Five 256x320 frames: idle, left, down, up, right.
W, H = 256, 320
sheet = Image.new("RGBA", (W * 5, H), (0, 0, 0, 0))
poses = ["idle", "singLEFT", "singDOWN", "singUP", "singRIGHT"]

def draw_bot(frame, pose):
    d = ImageDraw.Draw(frame)
    # Pose offsets keep the full silhouette inside every atlas cell.
    lean = {"idle": 0, "singLEFT": -12, "singDOWN": 8, "singUP": -3, "singRIGHT": 12}[pose]
    crouch = 18 if pose == "singDOWN" else 0
    # Back hood / hair spikes.
    d.polygon([(75+lean,65+crouch),(48+lean,38+crouch),(84+lean,43+crouch),
               (94+lean,12+crouch),(119+lean,38+crouch),(148+lean,17+crouch),
               (157+lean,53+crouch),(183+lean,61+crouch),(169+lean,104+crouch),
               (85+lean,111+crouch)], fill="#07152d", outline="#050914", width=8)
    d.polygon([(78+lean,60+crouch),(55+lean,35+crouch),(91+lean,48+crouch),
               (103+lean,20+crouch),(127+lean,48+crouch),(151+lean,27+crouch),
               (161+lean,66+crouch),(137+lean,91+crouch)], fill="#f2f5ff", outline="#050914", width=5)
    # Face and glowing eyes.
    d.ellipse((80+lean,65+crouch,174+lean,158+crouch), fill="#080e20", outline="#030711", width=7)
    d.polygon([(96+lean,106+crouch),(119+lean,96+crouch),(117+lean,118+crouch)], fill="#21edff")
    d.polygon([(137+lean,96+crouch),(160+lean,105+crouch),(139+lean,119+crouch)], fill="#21edff")
    # Torso / cyan-trimmed hoodie.
    d.polygon([(83+lean,151+crouch),(157+lean,151+crouch),(181+lean,235+crouch),
               (64+lean,235+crouch)], fill="#10182f", outline="#030711", width=8)
    d.line([(88+lean,158+crouch),(75+lean,222+crouch),(165+lean,222+crouch),(153+lean,158+crouch)],
           fill="#00dfff", width=7)
    d.ellipse((111+lean,177+crouch,137+lean,203+crouch), outline="#42eaff", width=4)
    # Legs and bright shoes.
    d.polygon([(78+lean,225+crouch),(124+lean,225+crouch),(119+lean,276+crouch),(91+lean,284+crouch)],
              fill="#090f20", outline="#030711", width=7)
    d.polygon([(127+lean,225+crouch),(168+lean,225+crouch),(176+lean,278+crouch),(145+lean,284+crouch)],
              fill="#090f20", outline="#030711", width=7)
    d.rounded_rectangle((69+lean,270+crouch,126+lean,300+crouch), radius=12, fill="#e8f4ff", outline="#030711", width=7)
    d.rounded_rectangle((135+lean,270+crouch,193+lean,300+crouch), radius=12, fill="#e8f4ff", outline="#030711", width=7)
    d.line([(75+lean,293+crouch),(119+lean,293+crouch)], fill="#00dfff", width=6)
    d.line([(141+lean,293+crouch),(186+lean,293+crouch)], fill="#00dfff", width=6)
    # Microphone arm changes direction for each singing animation.
    if pose == "singLEFT":
        d.line([(91+lean,174+crouch),(42+lean,150+crouch)], fill="#10182f", width=22)
        d.ellipse((23+lean,130+crouch,65+lean,172+crouch), fill="#d9e8ff", outline="#030711", width=6)
        d.ellipse((28+lean,125+crouch,59+lean,151+crouch), fill="#171d2b", outline="#030711", width=5)
    elif pose == "singDOWN":
        d.line([(148+lean,174+crouch),(177+lean,231+crouch)], fill="#10182f", width=22)
        d.ellipse((157+lean,220+crouch,198+lean,262+crouch), fill="#d9e8ff", outline="#030711", width=6)
        d.ellipse((163+lean,215+crouch,192+lean,244+crouch), fill="#171d2b", outline="#030711", width=5)
    elif pose == "singUP":
        d.line([(148+lean,174+crouch),(181+lean,104+crouch)], fill="#10182f", width=22)
        d.ellipse((161+lean,82+crouch,203+lean,124+crouch), fill="#d9e8ff", outline="#030711", width=6)
        d.ellipse((168+lean,78+crouch,197+lean,107+crouch), fill="#171d2b", outline="#030711", width=5)
    else:
        d.line([(148+lean,174+crouch),(191+lean,151+crouch)], fill="#10182f", width=22)
        d.ellipse((178+lean,130+crouch,220+lean,172+crouch), fill="#d9e8ff", outline="#030711", width=6)
        d.ellipse((185+lean,125+crouch,214+lean,154+crouch), fill="#171d2b", outline="#030711", width=5)
    # A subtle mouth expression on singing poses.
    if pose != "idle":
        d.arc((112+lean,116+crouch,151+lean,145+crouch), 5, 170, fill="#ffffff", width=4)

for i, pose in enumerate(poses):
    cell = Image.new("RGBA", (W, H), (0,0,0,0))
    draw_bot(cell, pose)
    sheet.alpha_composite(cell, (i*W, 0))
sheet.save(CHAR_DIR / "chatgpt.png", optimize=True)

# Sparrow XML: one named frame per animation prefix.
xml = ['<?xml version="1.0" encoding="utf-8"?>', '<TextureAtlas imagePath="chatgpt.png">']
for i, pose in enumerate(poses):
    xml.append(f'<SubTexture name="{pose}0000" x="{i*W}" y="0" width="{W}" height="{H}"/>')
xml.append('</TextureAtlas>')
(CHAR_DIR / "chatgpt.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")

# Matching health icon for the opponent HUD.
ICON_DIR = ROOT / "images" / "icons"
ICON_DIR.mkdir(parents=True, exist_ok=True)
icon = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
idraw = ImageDraw.Draw(icon)
idraw.ellipse((7, 7, 143, 143), fill="#07152d", outline="#00dfff", width=8)
idraw.polygon([(34,55),(22,25),(53,39),(66,12),(87,39),(112,20),(120,52),(137,63),(118,105),(49,111)],
              fill="#f2f5ff", outline="#030711", width=5)
idraw.ellipse((35,48,118,119), fill="#080e20", outline="#030711", width=5)
idraw.polygon([(49,82),(72,71),(68,93)], fill="#21edff")
idraw.polygon([(83,71),(106,82),(85,93)], fill="#21edff")
icon.save(ICON_DIR / "icon-chatgpt.png", optimize=True)

# Original 38-second chiptune instrumental, generated deterministically.
sr, bpm, duration = 22050, 150, 38.4
total = int(sr * duration)
random.seed(17)
melody = [0, 3, 7, 10, 7, 5, 3, 2, 0, 3, 8, 12, 10, 8, 5, 3]
bass = [0, 0, -5, -5, -3, -3, -7, -7]
beat_sec = 60 / bpm
samples = bytearray()
for n in range(total):
    t = n / sr
    beat = int(t / (beat_sec / 4))
    step = int(t / (beat_sec / 2))
    note = melody[step % len(melody)]
    freq = 220 * (2 ** (note / 12))
    phase = (t * freq) % 1.0
    lead = (1 if phase < 0.5 else -1) * 0.12
    bass_note = bass[(int(t / beat_sec) // 2) % len(bass)]
    bass_freq = 55 * (2 ** (bass_note / 12))
    bass_phase = (t * bass_freq) % 1.0
    low = math.sin(2 * math.pi * bass_phase) * 0.20
    # Four-on-the-floor kick and bright noise snare.
    within = t % beat_sec
    kick = math.exp(-within * 18) * math.sin(2 * math.pi * (55 + 90 * math.exp(-within*25)) * t) * 0.35
    snare_phase = (t % (2 * beat_sec))
    snare = (random.random()*2-1) * math.exp(-snare_phase*24) * 0.08 if snare_phase > beat_sec*0.48 else 0
    value = max(-0.92, min(0.92, lead + low + kick + snare))
    samples += struct.pack("<h", int(value * 32767))
wav_path = SONG_DIR / "Inst.wav"
with wave.open(str(wav_path), "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(samples)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_path),
                "-c:a", "libvorbis", "-q:a", "4", str(SONG_DIR / "Inst.ogg")], check=True)
wav_path.unlink()

# Psych Engine 0.7.3 (legacy) chart: 16 sections at 150 BPM.
notes = []
for sec in range(24):
    player_section = (sec % 2 == 0)
    section_notes = []
    base = sec * 4 * beat_sec * 1000
    for beat in range(4):
        # Main groove: the active side gets the downbeat; the other side answers on offbeats.
        lane = (beat + (sec % 4)) % 4
        time_ms = base + beat * beat_sec * 1000
        section_notes.append([round(time_ms, 2), lane, 0])
        if beat in (1, 3):
            accent = (lane + 2) % 4
            section_notes.append([round(time_ms + beat_sec*500, 2), accent + 4, 0])
    notes.append({
        "sectionNotes": section_notes,
        "sectionBeats": 4,
        "mustHitSection": player_section,
        "changeBPM": False,
        "bpm": bpm,
        "altAnim": False,
        "gfSection": False
    })
chart = {
  "song": {
    "song": "Neon Battle",
    "notes": notes,
    "events": [],
    "bpm": bpm,
    "needsVoices": False,
    "speed": 1.0,
    "player1": "bf",
    "player2": "chatgpt",
    "gfVersion": "gf",
    "stage": "neon-city",
    "validScore": True
  }
}
import json
(CHART_DIR / "neon-battle.json").write_text(json.dumps(chart, indent=2) + "\n", encoding="utf-8")
print("Generated ChatGPT atlas, Sparrow XML, Neon Battle chart, and Inst.ogg")
