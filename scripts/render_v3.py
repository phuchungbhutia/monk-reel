"""V3 sample: inkwash brush style + teal pond accent + teal italic caption words + music/SFX beat sync."""
import math, pathlib, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import render_samples as rs

BASE = pathlib.Path(__file__).parent
W, H, FPS, DUR = 720, 1280, 24, 10.0
N = int(DUR * FPS)
rng = random.Random(11)
CREAM = (238, 224, 196)
INK = (43, 34, 24)
TEAL = (0, 143, 158)
TEAL_D = (0, 105, 118)
TEAL_L = (0, 210, 222)
TEAL_TXT = (0, 118, 130)
F_REG = ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf', 40)
F_IT = ImageFont.truetype(r'C:\Windows\Fonts\georgiai.ttf', 40)
B1, B2 = rs.B1, rs.B2
BEAT = 60.0 / 72.0

def jitter_pts(pts, amp=1.6):
    return [(x + rng.uniform(-amp, amp), y + rng.uniform(-amp, amp)) for x, y in pts]

def brush_line(d, pts, fill, width=3, passes=3, alpha=170):
    for _ in range(passes):
        d.line(jitter_pts(pts, 1.3), fill=fill + (alpha,), width=width, joint='curve')

def wash_poly(layer, pts, fill, alpha=200, passes=4):
    # PIL Draw overwrites alpha, so composite each pass on its own overlay to accumulate ink density
    for _ in range(passes):
        tmp = Image.new('RGBA', layer.size, (0, 0, 0, 0))
        td = ImageDraw.Draw(tmp)
        off = [(x + rng.uniform(-2, 2), y + rng.uniform(-2, 2)) for x, y in pts]
        td.polygon(off, fill=fill + (alpha,))
        layer = Image.alpha_composite(layer, tmp)
    return layer

def paper_bg():
    img = Image.new('RGB', (W, H), CREAM)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for _ in range(240):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        rw, rh = rng.uniform(30, 200), rng.uniform(14, 90)
        c = rng.choice([(202, 186, 150), (216, 202, 170), (192, 176, 142)])
        d.ellipse([x - rw, y - rh, x + rw, y + rh], fill=c + (rng.randint(6, 16),))
    for _ in range(130):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        d.line([(x, y), (x + rng.uniform(-14, 14), y + rng.uniform(-4, 4))], fill=(170, 152, 118, 28), width=1)
    ov = ov.filter(ImageFilter.GaussianBlur(6))
    img = Image.alpha_composite(img.convert('RGBA'), ov)
    # mist bands
    mist = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    for (y0, y1) in [(600, 665), (730, 780), (880, 920)]:
        md.rectangle([0, y0, W, y1], fill=(176, 168, 150, 26))
    mist = mist.filter(ImageFilter.GaussianBlur(16))
    img = Image.alpha_composite(img, mist)
    return img.convert('RGB')

def robe_pts(cx, base_y, bow=0):
    sh = base_y - 148 - bow * 6
    pts = []
    # curved robe sides: shoulder -> waist -> flared base
    for i in range(9):
        u = i / 8
        x = (cx - 34) - u * u * 54
        y = sh + u * (base_y - sh)
        pts.append((x, y))
    for i in range(8, -1, -1):
        u = i / 8
        x = (cx + 34) + u * u * 54
        y = sh + u * (base_y - sh)
        pts.append((x, y))
    return pts, sh

def figure(layer, cx, base_y, seeker, bow=0, gesture=False):
    orig = layer
    d = ImageDraw.Draw(layer)
    face = 1 if seeker else -1
    pts, sh = robe_pts(cx, base_y, bow)
    # rock + lotus base washes
    d.ellipse([cx - 100, base_y - 6, cx + 100, base_y + 24], fill=(146, 130, 102, 210))
    layer = wash_poly(layer, [(cx - 72, base_y - 14), (cx + 72, base_y - 14), (cx + 60, base_y + 12), (cx - 60, base_y + 12)], (62, 50, 38), alpha=210, passes=3)
    d = ImageDraw.Draw(layer)
    # robe wash: dark ink with lighter upper wash
    layer = wash_poly(layer, pts, (46, 37, 28), alpha=238, passes=5)
    d = ImageDraw.Draw(layer)
    upper = [(x, y) for (x, y) in pts if y < sh + 74]
    if len(upper) > 2:
        layer = wash_poly(layer, upper, (104, 92, 76), alpha=110, passes=3)
        d = ImageDraw.Draw(layer)
    # collar V (cream lines)
    brush_line(d, [(cx - 16, sh + 4), (cx, sh + 44)], CREAM, width=3, passes=2, alpha=200)
    brush_line(d, [(cx + 16, sh + 4), (cx, sh + 44)], CREAM, width=3, passes=2, alpha=200)
    if gesture and not seeker:
        fx, fy = cx - 86, sh - 26
        arm = [(cx - 26, sh + 20), (cx - 58, sh - 2), (fx, fy)]
        for _ in range(3):
            d.line(jitter_pts(arm, 1.5), fill=(46, 37, 28, 220), width=11, joint='curve')
        d.ellipse([fx - 10, fy - 10, fx + 10, fy + 10], fill=(242, 229, 205, 235), outline=INK + (220,), width=2)
    hx = cx + face * 6
    hy = base_y - 190 + bow * 26
    # head wash
    d.ellipse([hx - 26, hy - 26, hx + 26, hy + 26], fill=(243, 230, 206, 240))
    # nose profile
    brush_line(d, [(hx + face * 22, hy - 6), (hx + face * 34, hy + 4), (hx + face * 22, hy + 12)], INK, width=2, passes=2, alpha=190)
    # closed eye arc (calm)
    ex = hx + face * 11
    d.arc([ex - 7, hy - 7, ex + 7, hy + 5], start=200 if face > 0 else 250, end=330 if face > 0 else 20, fill=INK + (220,), width=2)
    if seeker:
        # conical hat wash + radial strokes
        apex = (hx, hy - 58 - bow * 8)
        hat = [(hx - 72, hy - 12 + bow * 7), apex, (hx + 72, hy - 12 + bow * 7)]
        layer = wash_poly(layer, hat, (206, 186, 146), alpha=235, passes=4)
        d = ImageDraw.Draw(layer)
        for u in (-0.6, -0.3, 0.0, 0.3, 0.6):
            brush_line(d, [apex, (hx + u * 130, hy - 10 + bow * 7)], (120, 100, 70), width=2, passes=1, alpha=150)
        # spiral motif on shoulder
        sx, sy = cx - 30, sh + 38
        spts = []
        for i in range(80):
            th = i / 80 * 4 * math.pi
            r = 2 + th * 1.5
            spts.append((sx + r * math.cos(th), sy + r * math.sin(th)))
        d.line(spts, fill=(238, 224, 196, 210), width=2)
    else:
        # monk ear + robe knot dots
        d.arc([hx - face * 20 - 6, hy - 4, hx - face * 20 + 6, hy + 10], start=90, end=270, fill=INK + (200,), width=2)
        for k in range(3):
            d.ellipse([cx - 3, sh + 52 + k * 26, cx + 3, sh + 58 + k * 26], fill=(238, 224, 196, 200))
    orig.paste(layer, (0, 0), layer)
    return layer

def draw_scene(pose):
    img = paper_bg().convert('RGBA')
    d = ImageDraw.Draw(img)
    # brush water lines (before pond)
    for yy in (1004, 1082):
        pts = [(x, yy + 5 * math.sin(x / 45.0 + yy)) for x in range(28, 694, 7)]
        brush_line(d, pts, (66, 52, 38), width=3, passes=2, alpha=165)
    # pond accent (teal wash ellipse with jittered edge)
    pond = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pond)
    pts = []
    for i in range(44):
        a = i / 44 * 2 * math.pi
        rr = rng.uniform(-4, 4)
        pts.append((360 + (252 + rr) * math.cos(a), 1042 + (64 + rr * 0.4) * math.sin(a)))
    pd.polygon(pts, fill=TEAL + (238,))
    pd.polygon([(x * 0.72 + 100, y * 0.72 + 292) for x, y in pts], fill=(70, 185, 198, 110))
    for yy in (1024, 1058):
        wpts = [(x, yy + 4 * math.sin(x / 38.0 + yy)) for x in range(150, 576, 8)]
        brush_line(pd, wpts, (150, 232, 240), width=3, passes=2, alpha=170)
    pond = pond.filter(ImageFilter.GaussianBlur(1.6))
    img = Image.alpha_composite(img, pond)
    # figures on own layer, blurred slightly for wet ink edge, then crisp strokes
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sy = 1012
    if pose == 0:
        figure(layer, 252, sy, True, bow=0); figure(layer, 468, sy, False)
    elif pose == 1:
        figure(layer, 252, sy, True, bow=1); figure(layer, 468, sy, False)
    else:
        figure(layer, 252, sy, True, bow=0); figure(layer, 468, sy, False, gesture=True)
    layer = layer.filter(ImageFilter.GaussianBlur(1.1))
    img = Image.alpha_composite(img, layer)
    # grass tufts (brush strokes) in front
    d = ImageDraw.Draw(img)
    for gx in (88, 178, 556, 638, 120, 600):
        for dx in (-12, -5, 2, 9, 15):
            brush_line(d, [(gx, 1014), (gx + dx, 1014 - 22 - abs(dx) * 0.7)], INK, width=2, passes=2, alpha=180)
    return img.convert('RGB')

def seg_at(t):
    return 0 if t < B1 else (1 if t < B2 else 2)

def draw_caption(img, seg):
    d = ImageDraw.Draw(img)
    y = 116
    for line in rs.CAPTIONS[seg]:
        total = sum(d.textlength(tx, font=(F_IT if it else F_REG)) for tx, it in line)
        x = (W - total) / 2
        for tx, it in line:
            f = F_IT if it else F_REG
            col = TEAL_TXT if it else (25, 20, 15)
            d.text((x, y), tx, font=f, fill=col)
            x += d.textlength(tx, font=f)
        y += 57
    return img

def render():
    poses = [draw_scene(p) for p in range(3)]
    outdir = BASE / 'framesC'
    outdir.mkdir(exist_ok=True)
    for fi in range(N):
        t = fi / FPS
        img = None
        for i, b in enumerate([B1, B2]):
            lo, hi = b - 0.21, b + 0.21
            if lo <= t <= hi:
                img = Image.blend(poses[i], poses[i + 1], (t - lo) / 0.42)
                break
        if img is None:
            img = poses[seg_at(t)]
        img = img.copy()
        # beat ripples on pond (brighter, thicker)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        s = 0.45
        while s <= t:
            age = t - s
            if age < 2.3:
                rx = 14 + age * 155
                alpha = int(max(0, 235 * (1 - age / 2.3)))
                od.ellipse([360 - rx, 1042 - rx * 0.26, 360 + rx, 1042 + rx * 0.26], outline=TEAL_L + (alpha,), width=5)
                od.ellipse([360 - rx * 0.8, 1042 - rx * 0.21, 360 + rx * 0.8, 1042 + rx * 0.21], outline=(255, 255, 255, int(alpha * 0.5)), width=2)
            s += BEAT
        img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
        img = draw_caption(img, seg_at(t))
        img.save(outdir / f'{fi:04d}.png')
    print('framesC done')

def make_sfx(sr):
    n = int(DUR * sr)
    t = np.arange(n) / sr
    out = np.zeros(n)
    # water plips on beats
    s = 0.45
    while s < DUR - 0.3:
        s0 = int(s * sr); L = int(0.16 * sr); s1 = min(n, s0 + L)
        tt = np.arange(s1 - s0) / sr
        f = 850 * np.exp(-tt / 0.05) + 380
        ph = 2 * np.pi * np.cumsum(f) / sr
        out[s0:s1] += np.sin(ph) * np.exp(-tt / 0.05) * 0.30
        s += BEAT
    # brush swishes at caption cuts
    rngn = np.random.default_rng(7)
    for bt in (B1 - 0.06, B2 - 0.06):
        s0 = int(max(0, bt) * sr); L = int(0.22 * sr); s1 = min(n, s0 + L)
        noise = rngn.standard_normal(s1 - s0)
        # crude lowpass
        noise = np.convolve(noise, np.ones(24) / 24, mode='same') * 6
        env = np.sin(np.pi * np.arange(s1 - s0) / (s1 - s0)) ** 2
        out[s0:s1] += noise * env * 0.22
    # soft chime on the instruction line
    s0 = int((B2 + 0.05) * sr); L = int(1.1 * sr); s1 = min(n, s0 + L)
    tt = np.arange(s1 - s0) / sr
    out[s0:s1] += (np.sin(2 * np.pi * 1318.5 * tt) + 0.4 * np.sin(2 * np.pi * 1975.5 * tt)) * np.exp(-tt / 0.45) * 0.12
    # gentle fade at very end
    fl = int(0.6 * sr)
    out[-fl:] *= np.linspace(1, 0.25, fl)
    return out

if __name__ == '__main__':
    render()
    voice, sr = rs.stretch_voice()
    music = rs.make_music(sr)
    sfx = make_sfx(sr)
    mix = voice * 0.95 + music * 0.85 + sfx * 0.9
    peak = np.max(np.abs(mix)) or 1.0
    if peak > 0.95:
        mix = mix / peak * 0.95
    rs.write_wav(BASE / 'mixC.wav', mix, sr)
    rs.write_wav(BASE / 'sfxC.wav', sfx, sr)
    print('audio C done', round(B1, 2), round(B2, 2))
