"""Render two 10s monk-reel samples (720x1280, 24fps):
A: ink-on-cream, voice only. B: same + teal pond colour accent + beat-synced ripples/music.
Poses crossfade (ghost dissolve) at caption boundaries; captions hard-cut, serif, italic keyword."""
import math, os, struct, wave, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE = pathlib.Path(os.environ.get('MONK_REEL_WORK', 'work')).resolve()  # your project/work dir (frames, vo, wavs live here)
W, H, FPS, DUR = 720, 1280, 24, 10.0
N = int(DUR * FPS)
CREAM = (236, 222, 194)
INK = (43, 34, 24)
ROBE = (42, 33, 24)
ROBE2 = (58, 46, 34)
SKIN = (242, 229, 205)
HAT = (205, 185, 145)
ROCK = (150, 132, 105)
TEAL = (0, 150, 165)
TEAL_D = (0, 105, 118)
TEAL_L = (0, 205, 220)

F_REG = ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf', 40)
F_IT = ImageFont.truetype(r'C:\Windows\Fonts\georgiai.ttf', 40)

# voice span: trimmed wav stretched to 8.0s, starts 0.4s; boundaries by word share 14/5/11 of 30
V0, VSPAN = 0.4, 8.0
B1 = V0 + VSPAN * 14 / 30
B2 = V0 + VSPAN * 19 / 30

CAPTIONS = [
    [[("A seeker once asked a teacher", 0)], [("how to ", 0), ("quiet", 1), (" a racing mind at night.", 0)]],
    [[("This was the", 0)], [("surprising", 1), (" response:", 0)]],
    [[("Sit on your mat and ", 0), ("command", 1)], [("your thoughts to be still.", 0)]],
]

def seg_at(t):
    return 0 if t < B1 else (1 if t < B2 else 2)

def draw_water(d, pond=False):
    for yy in (1000, 1038, 1076):
        pts = []
        for x in range(30, 691, 8):
            pts.append((x, yy + 5 * math.sin(x / 45.0 + yy)))
        d.line(pts, fill=(70, 55, 40), width=3)
    for gx in (90, 180, 560, 640):
        for dx in (-10, -4, 2, 8, 14):
            d.line([(gx, 1012), (gx + dx, 1012 - 20 - abs(dx))], fill=INK, width=2)

def spiral(d, cx, cy):
    pts = []
    for i in range(90):
        th = i / 90 * 4 * math.pi
        r = 2 + th * 1.55
        pts.append((cx + r * math.cos(th), cy + r * math.sin(th)))
    d.line(pts, fill=CREAM, width=2)

def crack_line(d, a, b, ink=INK, w=3):
    d.line([a, b], fill=ink, width=w)

def figure(d, cx, base_y, seeker, bow=0, gesture=False):
    face = 1 if seeker else -1  # seeker faces right(+), monk faces left(-)
    sh = base_y - 145
    # rock + lotus base
    d.ellipse([cx - 98, base_y - 8, cx + 98, base_y + 22], fill=ROCK, outline=INK, width=2)
    d.ellipse([cx - 72, base_y - 16, cx + 72, base_y + 14], fill=ROBE2, outline=INK, width=2)
    # robe
    d.polygon([(cx - 34, sh), (cx + 34, sh), (cx + 86, base_y - 4), (cx - 86, base_y - 4)], fill=ROBE, outline=INK)
    d.line([(cx - 34, sh), (cx + 34, sh)], fill=INK, width=3)
    hx = cx + face * 6
    hy = base_y - 188 + bow * 24
    # head (profile circle + nose)
    d.ellipse([hx - 25, hy - 25, hx + 25, hy + 25], fill=SKIN, outline=INK, width=3)
    nr = [(hx + face * 22, hy - 4), (hx + face * 36, hy + 5), (hx + face * 22, hy + 12)]
    d.polygon(nr, fill=SKIN, outline=INK)
    # eye dot
    d.ellipse([hx + face * 10 - 3, hy - 5, hx + face * 10 + 3, hy + 1], fill=INK)
    if seeker:
        # conical hat
        apex_y = hy - 56 - bow * 8
        d.polygon([(hx - 70, hy - 12 + bow * 6), (hx, apex_y), (hx + 70, hy - 12 + bow * 6)], fill=HAT, outline=INK)
        spiral(d, cx - 30, sh + 36)
    else:
        # monk: robe collar line + gesture arm
        d.line([(cx - 20, sh + 14), (cx + 6, sh + 52)], fill=CREAM, width=2)
        if gesture:
            hand = (cx - 82, sh - 22)
            crack_line(d, (cx - 28, sh + 18), hand, ink=ROBE, w=9)
            d.ellipse([hand[0] - 9, hand[1] - 9, hand[0] + 9, hand[1] + 9], fill=SKIN, outline=INK, width=2)

def draw_scene(pose, pond=False):
    img = Image.new('RGB', (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_water(d)
    if pond:
        d.ellipse([110, 978, 610, 1106], fill=TEAL, outline=TEAL_D, width=3)
        for (x1, y1, x2, y2) in [(200, 1020, 300, 1020), (420, 1062, 530, 1062), (260, 1080, 340, 1080)]:
            d.line([(x1, y1), (x2, y2)], fill=(120, 225, 235), width=3)
    sy = 1015
    if pose == 0:
        figure(d, 252, sy, True, bow=0)
        figure(d, 468, sy, False, gesture=False)
    elif pose == 1:
        figure(d, 252, sy, True, bow=1)
        figure(d, 468, sy, False, gesture=False)
    else:
        figure(d, 252, sy, True, bow=0)
        figure(d, 468, sy, False, gesture=True)
    return img

def caption_width(draw, line):
    return sum(draw.textlength(tx, font=(F_IT if it else F_REG)) for tx, it in line)

def draw_caption(img, seg):
    d = ImageDraw.Draw(img)
    lines = CAPTIONS[seg]
    y = 118
    for line in lines:
        total = caption_width(d, line)
        x = (W - total) / 2
        for tx, it in line:
            f = F_IT if it else F_REG
            d.text((x, y), tx, font=f, fill=(25, 20, 15))
            x += d.textlength(tx, font=f)
        y += 56
    return img

def crossfade(a, b, alpha):
    return Image.blend(a, b, max(0.0, min(1.0, alpha)))

def pose_at(t, poses):
    bounds = [B1, B2]
    for i, b in enumerate(bounds):
        lo, hi = b - 0.21, b + 0.21
        if lo <= t <= hi:
            return poses[i], poses[i + 1], (t - lo) / 0.42
    return (poses[seg_at(t)], None, 0.0)

def render_version(tag, pond):
    poses = [draw_scene(p, pond=pond) for p in range(3)]
    outdir = BASE / ('framesB' if pond else 'framesA')
    beat = 60.0 / 72.0
    for fi in range(N):
        t = fi / FPS
        p0, p1, al = pose_at(t, [0, 1, 2])
        img = poses[p0] if p1 is None else crossfade(poses[p0], poses[p1], al)
        img = img.copy()
        if pond:
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            s = 0.45
            while s <= t:
                age = t - s
                if age < 2.3:
                    rx = 12 + age * 150
                    alpha = int(max(0, 200 * (1 - age / 2.3)))
                    od.ellipse([360 - rx, 1042 - rx * 0.26, 360 + rx, 1042 + rx * 0.26], outline=TEAL_L + (alpha,), width=4)
                s += beat
            img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
        img = draw_caption(img, seg_at(t))
        img.save(outdir / f'{fi:04d}.png')
    print(tag, 'done')

def stretch_voice():
    w = wave.open(str(BASE / 'vo' / 'voiceover-trimmed.wav'))
    sr = w.getframerate(); ch = w.getnchannels(); raw = w.readframes(w.getnframes()); w.close()
    v = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1:
        v = v.reshape(-1, ch).mean(axis=1)
    target = int(VSPAN * sr)
    idx = np.linspace(0, len(v) - 1, target)
    vs = np.interp(idx, np.arange(len(v)), v)
    out = np.zeros(int(DUR * sr))
    start = int(V0 * sr)
    out[start:start + len(vs)] = vs[:max(0, len(out) - start)]
    return out, sr

def make_music(sr):
    n = int(DUR * sr)
    t = np.arange(n) / sr
    beat = 60.0 / 72.0
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 261.63, 329.63], [196.0, 246.94, 293.66]]
    music = np.zeros(n)
    seg = beat * 2
    for i in range(int(DUR / seg) + 1):
        f = chords[i % 4]
        s0, s1 = int(i * seg * sr), min(n, int((i + 1) * seg * sr))
        if s0 >= n: break
        tt = t[s0:s1]
        env = np.sin(np.pi * np.clip((tt - tt[0]) / max(1e-6, (tt[-1] - tt[0])), 0, 1)) ** 1.5
        tone = sum(np.sin(2 * np.pi * x * tt) + 0.35 * np.sin(4 * np.pi * x * tt) for x in f) / len(f)
        music[s0:s1] += tone * env * 0.16
    notes = [440.0, 523.25, 659.25, 783.99, 659.25, 523.25]
    b = 0
    s = 0.45
    while s < DUR - 0.4:
        f = notes[b % len(notes)] if b % 2 == 0 else notes[(b + 2) % len(notes)]
        s0 = int(s * sr); L = int(0.5 * sr); s1 = min(n, s0 + L)
        tt = np.arange(s1 - s0) / sr
        env = np.exp(-tt / 0.16)
        music[s0:s1] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * env * 0.20
        s += beat; b += 1
    fade_in = int(0.4 * sr); fade_out = int(1.2 * sr)
    music[:fade_in] *= np.linspace(0, 1, fade_in)
    music[-fade_out:] *= np.linspace(1, 0, fade_out)
    peak = np.max(np.abs(music)) or 1.0
    return music / peak * 0.5

def write_wav(path, arr, sr):
    w = wave.open(str(path), 'wb')
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(arr, -1, 1) * 32767).astype(np.int16).tobytes())
    w.close()

if __name__ == '__main__':
    render_version('A', pond=False)
    render_version('B', pond=True)
    voice, sr = stretch_voice()
    write_wav(BASE / 'vo' / 'voice-stretched.wav', voice, sr)
    music = make_music(sr)
    write_wav(BASE / 'music.wav', music, sr)
    mix = voice * 0.95 + music * 0.85
    peak = np.max(np.abs(mix)) or 1.0
    if peak > 0.95:
        mix = mix / peak * 0.95
    write_wav(BASE / 'mixB.wav', mix, sr)
    print('audio done. boundaries', round(B1, 2), round(B2, 2))
