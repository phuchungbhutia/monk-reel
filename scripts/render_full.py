"""Full 60s monk reel — Version B style: inkwash, teal pond accent, beat music+SFX, teal italic words.
7 shots, ghost dissolves, thought bubble, splash on the slap line, punch-in close-up, ghost ending."""
import math, os, pathlib, random, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import render_v3 as v3

BASE = pathlib.Path(__file__).parent
W, H, FPS, DUR = 720, 1280, 24, 60.0
N = int(DUR * FPS)
rng = random.Random(23)
CREAM = v3.CREAM
INK = v3.INK
TEAL_L = v3.TEAL_L
TEAL_TXT = v3.TEAL_TXT
F_REG = ImageFont.truetype(r'C:\Windows\Fonts\georgia.ttf', 38)
F_IT = ImageFont.truetype(r'C:\Windows\Fonts\georgiai.ttf', 38)
BEAT = 60.0 / 72.0

WORDS = [15, 6, 13, 13, 9, 12, 12, 13, 10, 9, 8, 10, 8, 13]  # lines 1..14
TOTAL_W = sum(WORDS)
V0, VSPAN = 0.4, 58.9
B = [0.0]
acc = 0
for wcount in WORDS[:-1]:
    acc += wcount
    B.append(V0 + VSPAN * acc / TOTAL_W)
B.append(DUR)  # B[14] = 60 end sentinel; B[i] = start of line i+1 for i in 1..13, B[14]=60

CAPTIONS = [
    [[("A boy once asked a teacher", 0)], [("how to ", 0), ("quiet", 1), (" a racing mind at night.", 0)]],
    [[("This was the", 0)], [("surprising", 1), (" answer:", 0)]],
    [[("Sit on your mat.", 0)], [("", 0), ("Tell", 1), (" your thoughts to stop,", 0)], [("said the teacher.", 0)]],
    [[("The boy closed his eyes.", 0)], [("He tried to ", 0), ("push", 1), (" every worry away.", 0)]],
    [[("His face was tight.", 0)], [("His chest felt ", 0), ("heavy", 1), (".", 0)]],
    [[("Soon he put his hands up.", 0)], [("He was ", 0), ("tired", 1), (" and gave up.", 0)]],
    [[("I try to stop them,", 0)], [("but they just get ", 0), ("louder", 1), (", he said.", 0)]],
    [[("The teacher smiled.", 0)], [("He pointed to a ", 0), ("dark", 1), (" pond", 0)], [("by the garden.", 0)]],
    [[("If you slap the water,", 0)], [("you make more ", 0), ("ripples", 1), (".", 0)]],
    [[("But leave it alone,", 0)], [("and ", 0), ("calm", 1), (" will follow.", 0)]],
    [[("", 0), ("What", 1), (" do you mean?", 0)], [("the boy asked.", 0)]],
    [[("Try again.", 0)], [("Just follow your ", 0), ("breath", 1), (", in and out.", 0)]],
    [[("Feel it come in.", 0)], [("Feel it go ", 0), ("out", 1), (".", 0)]],
    [[("And when he stopped fighting,", 0)], [("sleep slowly found him in the ", 0), ("quiet", 1), ("...", 0)]],
]

def seg_at(t):
    for i in range(14):
        if B[i] <= t < B[i + 1]:
            return i
    return 13

def robe_pts(cx, base_y, sh):
    pts = []
    for i in range(9):
        u = i / 8
        pts.append(((cx - 34) - u * u * 54, sh + u * (base_y - sh)))
    for i in range(8, -1, -1):
        u = i / 8
        pts.append(((cx + 34) + u * u * 54, sh + u * (base_y - sh)))
    return pts

def figure2(layer, cx, base_y, seeker, bow=0, strain=0, hands_up=0, eyes_closed=0, arm='none', standing=0, kneel=0):
    orig = layer
    face = 1 if seeker else -1
    if standing:
        sh = base_y - 258
    elif kneel:
        sh = base_y - 106
    else:
        sh = base_y - 148 - bow * 6
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - 100, base_y - 6, cx + 100, base_y + 24], fill=(146, 130, 102, 215))
    layer = v3.wash_poly(layer, [(cx - 72, base_y - 14), (cx + 72, base_y - 14), (cx + 60, base_y + 12), (cx - 60, base_y + 12)], (62, 50, 38), alpha=210, passes=3)
    d = ImageDraw.Draw(layer)
    pts = robe_pts(cx, base_y, sh)
    layer = v3.wash_poly(layer, pts, (46, 37, 28), alpha=238, passes=5)
    d = ImageDraw.Draw(layer)
    upper = [(x, y) for (x, y) in pts if y < sh + 74]
    if len(upper) > 2:
        layer = v3.wash_poly(layer, upper, (104, 92, 76), alpha=110, passes=3)
        d = ImageDraw.Draw(layer)
    v3.brush_line(d, [(cx - 16, sh + 4), (cx, sh + 44)], CREAM, width=3, passes=2, alpha=200)
    v3.brush_line(d, [(cx + 16, sh + 4), (cx, sh + 44)], CREAM, width=3, passes=2, alpha=200)
    hx = cx + face * (6 + strain * 18)
    hy = sh - 30 + bow * 24 + strain * 12
    # arms
    if strain and seeker:
        for sgn in (-1, 1):
            hand = (cx + face * 58 + sgn * 22, base_y - 10)
            d.line([(cx + sgn * 26, sh + 26), hand], fill=(46, 37, 28, 230), width=9)
            d.ellipse([hand[0] - 9, hand[1] - 9, hand[0] + 9, hand[1] + 9], fill=(243, 230, 206, 240), outline=INK + (220,), width=2)
    if hands_up and seeker:
        for sgn in (-1, 1):
            hand = (cx + sgn * 62, sh - 36)
            d.line([(cx + sgn * 24, sh + 18), hand], fill=(46, 37, 28, 230), width=9)
            d.ellipse([hand[0] - 10, hand[1] - 10, hand[0] + 10, hand[1] + 10], fill=(243, 230, 206, 240), outline=INK + (220,), width=2)
    if arm == 'gesture' and not seeker:
        hand = (cx - 82, sh - 22)
        d.line(jitter := [(cx - 28, sh + 18), (cx - 56, sh - 2), hand], fill=(46, 37, 28, 230), width=10, joint='curve')
        d.ellipse([hand[0] - 10, hand[1] - 10, hand[0] + 10, hand[1] + 10], fill=(243, 230, 206, 240), outline=INK + (220,), width=2)
    if arm == 'point' and not seeker:
        hand = (cx - 112, sh + 56)
        d.line([(cx - 26, sh + 22), hand], fill=(46, 37, 28, 230), width=10)
        d.ellipse([hand[0] - 10, hand[1] - 10, hand[0] + 10, hand[1] + 10], fill=(243, 230, 206, 240), outline=INK + (220,), width=2)
    if standing and not seeker:
        cane_x = cx - 56
        v3.brush_line(d, [(cane_x, sh + 26), (cane_x, base_y + 6)], INK, width=5, passes=2, alpha=220)
        d.arc([cane_x - 4, sh + 8, cane_x + 30, sh + 42], start=270, end=90, fill=INK + (220,), width=4)
        d.ellipse([cane_x - 9, sh + 30, cane_x + 9, sh + 48], fill=(243, 230, 206, 240), outline=INK + (220,), width=2)
    # head
    d.ellipse([hx - 25, hy - 25, hx + 25, hy + 25], fill=(243, 230, 206, 245))
    v3.brush_line(d, [(hx + face * 22, hy - 6), (hx + face * 34, hy + 4), (hx + face * 22, hy + 12)], INK, width=2, passes=2, alpha=190)
    ex = hx + face * 11
    if eyes_closed:
        d.arc([ex - 7, hy - 6, ex + 7, hy + 6], start=20, end=160, fill=INK + (230,), width=3)
    else:
        d.ellipse([ex - 3, hy - 5, ex + 3, hy + 1], fill=INK + (230,))
    if seeker:
        apex = (hx, hy - 56 - bow * 8)
        hat = [(hx - 70, hy - 12 + bow * 7), apex, (hx + 70, hy - 12 + bow * 7)]
        layer = v3.wash_poly(layer, hat, (206, 186, 146), alpha=235, passes=4)
        d = ImageDraw.Draw(layer)
        for u in (-0.6, -0.3, 0.0, 0.3, 0.6):
            v3.brush_line(d, [apex, (hx + u * 130, hy - 10 + bow * 7)], (120, 100, 70), width=2, passes=1, alpha=150)
        sx, sy = cx - 30, sh + 38
        spts = []
        for i in range(80):
            th = i / 80 * 4 * math.pi
            r = 2 + th * 1.5
            spts.append((sx + r * math.cos(th), sy + r * math.sin(th)))
        d.line(spts, fill=(238, 224, 196, 215), width=2)
    else:
        d.arc([hx - face * 20 - 6, hy - 4, hx - face * 20 + 6, hy + 10], start=90, end=270, fill=INK + (210,), width=2)
        for k in range(3):
            d.ellipse([cx - 3, sh + 52 + k * 26, cx + 3, sh + 58 + k * 26], fill=(238, 224, 196, 205))
    orig.paste(layer, (0, 0), layer)
    return layer

def base_scene():
    img = v3.paper_bg().convert('RGBA')
    d = ImageDraw.Draw(img)
    for yy in (1004, 1082):
        pts = [(x, yy + 5 * math.sin(x / 45.0 + yy)) for x in range(28, 694, 7)]
        v3.brush_line(d, pts, (66, 52, 38), width=3, passes=2, alpha=165)
    pond = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pond)
    pts = []
    for i in range(44):
        a = i / 44 * 2 * math.pi
        rr = rng.uniform(-4, 4)
        pts.append((360 + (252 + rr) * math.cos(a), 1042 + (64 + rr * 0.4) * math.sin(a)))
    pd.polygon(pts, fill=v3.TEAL + (238,))
    pd.polygon([(x * 0.72 + 100, y * 0.72 + 292) for x, y in pts], fill=(70, 185, 198, 110))
    for yy in (1024, 1058):
        wpts = [(x, yy + 4 * math.sin(x / 38.0 + yy)) for x in range(150, 576, 8)]
        v3.brush_line(pd, wpts, (150, 232, 240), width=3, passes=2, alpha=170)
    pond = pond.filter(ImageFilter.GaussianBlur(1.6))
    img = Image.alpha_composite(img, pond)
    return img

def finish(img):
    d = ImageDraw.Draw(img)
    for gx in (88, 178, 556, 638, 120, 600):
        for dx in (-12, -5, 2, 9, 15):
            v3.brush_line(d, [(gx, 1014), (gx + dx, 1014 - 22 - abs(dx) * 0.7)], INK, width=2, passes=2, alpha=180)
    return img.convert('RGB')

def scene(figs):
    img = base_scene()
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for (cx, seeker, kw) in figs:
        figure2(layer, cx, 1012, seeker, **kw)
    layer = layer.filter(ImageFilter.GaussianBlur(1.1))
    img = Image.alpha_composite(img, layer)
    return finish(img)

def mini_fig(d, cx, base_y, hat):
    d.polygon([(cx - 17, base_y - 52), (cx + 17, base_y - 52), (cx + 34, base_y), (cx - 34, base_y)], fill=(46, 37, 28, 240), outline=INK + (220,))
    d.ellipse([cx - 11, base_y - 74, cx + 11, base_y - 52], fill=(243, 230, 206, 245), outline=INK + (220,), width=2)
    if hat:
        d.polygon([(cx - 26, base_y - 68), (cx, base_y - 88), (cx + 26, base_y - 68)], fill=(206, 186, 146, 240), outline=INK + (220,))

def bubble_scene():
    img = base_scene()
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    figure2(layer, 252, 1012, True, hands_up=1)
    figure2(layer, 468, 1012, False)
    # ghost the real pair
    r, g, b, a = layer.split()
    a = a.point(lambda v: int(v * 0.55))
    layer = Image.merge('RGBA', (r, g, b, a)).filter(ImageFilter.GaussianBlur(1.1))
    img = Image.alpha_composite(img, layer)
    # thought bubble with mini pair
    bub = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bub)
    pts = []
    for i in range(72):
        ang = i / 72 * 2 * math.pi
        rr = 1 + 0.07 * math.sin(6 * ang) + 0.04 * math.sin(11 * ang)
        pts.append((360 + 282 * rr * math.cos(ang), 408 + 152 * rr * math.sin(ang)))
    bd.polygon(pts, fill=(238, 224, 196, 242))
    for k in range(3):
        off = [(x + rng.uniform(-2, 2), y + rng.uniform(-2, 2)) for x, y in pts]
        bd.line(off + [off[0]], fill=INK + (200,), width=3, joint='curve')
    mini_fig(bd, 285, 505, True)
    mini_fig(bd, 435, 505, False)
    for (cx, cy, rr) in [(268, 640, 24), (282, 705, 15), (292, 758, 9)]:
        bd.ellipse([cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8], outline=INK + (200,), width=3)
    bub = bub.filter(ImageFilter.GaussianBlur(0.8))
    img = Image.alpha_composite(img, bub)
    return finish(img)

def closeup_scene():
    img = v3.paper_bg().convert('RGBA')
    d = ImageDraw.Draw(img)
    for yy in (1120, 1160):
        pts = [(x, yy + 5 * math.sin(x / 50.0 + yy)) for x in range(28, 694, 7)]
        v3.brush_line(d, pts, (66, 52, 38), width=3, passes=2, alpha=150)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    layer = v3.wash_poly(layer, [(90, 1280), (630, 1280), (548, 905), (175, 905)], (46, 37, 28), alpha=240, passes=5)
    # big head
    circ = [(320 + 128 * math.cos(i / 28 * 2 * math.pi), 630 + 128 * math.sin(i / 28 * 2 * math.pi)) for i in range(29)]
    layer = v3.wash_poly(layer, circ, (243, 230, 206), alpha=245, passes=4)
    # hat
    hat = [(105, 545), (320, 312), (535, 545)]
    layer = v3.wash_poly(layer, hat, (206, 186, 146), alpha=238, passes=4)
    layer = layer.filter(ImageFilter.GaussianBlur(1.0))
    img = Image.alpha_composite(img, layer)
    d = ImageDraw.Draw(img)
    # hat radial strokes + brim
    for u in (-0.7, -0.45, -0.2, 0.05, 0.3, 0.55, 0.8):
        v3.brush_line(d, [(320, 322), (320 + u * 300, 538)], (120, 100, 70), width=3, passes=1, alpha=150)
    v3.brush_line(d, [(105, 545), (535, 545)], INK, width=4, passes=2, alpha=210)
    # nose + closed eye (profile facing right)
    v3.brush_line(d, [(438, 612), (482, 650), (438, 672)], INK, width=4, passes=2, alpha=220)
    d.arc([372, 592, 426, 638], start=15, end=165, fill=INK + (235,), width=5)
    # big spiral on shoulder
    spts = []
    for i in range(120):
        th = i / 120 * 5 * math.pi
        r = 3 + th * 4.4
        spts.append((205 + r * math.cos(th), 965 + r * math.sin(th)))
    d.line(spts, fill=(238, 224, 196, 230), width=4)
    # breath puffs
    for (cx, cy, rr) in [(505, 668, 15), (552, 656, 11), (592, 648, 8)]:
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], start=300, end=80, fill=(90, 80, 64, 170), width=3)
    # small teacher background right (clear of the big robe)
    d.ellipse([572, 1004, 680, 1044], fill=(146, 130, 102, 220), outline=INK + (200,), width=2)
    d.polygon([(600, 952), (638, 952), (662, 1014), (576, 1014)], fill=(46, 37, 28, 240), outline=INK + (220,))
    d.ellipse([597, 916, 641, 960], fill=(243, 230, 206, 245), outline=INK + (220,), width=2)
    return img.convert('RGB')

def build_scenes():
    S = {}
    S['upright'] = scene([(252, True, {}), (468, False, {})])
    S['bow'] = scene([(252, True, {'bow': 1}), (468, False, {})])
    S['strain'] = scene([(252, True, {'strain': 1}), (468, False, {})])
    S['point'] = scene([(252, True, {}), (468, False, {'arm': 'point'})])
    S['stand_kneel'] = scene([(252, True, {'kneel': 1}), (468, False, {'standing': 1})])
    S['gesture'] = scene([(252, True, {}), (468, False, {'arm': 'gesture'})])
    S['calm'] = scene([(252, True, {'eyes_closed': 1}), (468, False, {})])
    S['bubble'] = bubble_scene()
    S['closeup'] = closeup_scene()
    return S

# shot timeline: (scene, start_line_idx) — scene changes at line boundaries (dissolve)
SHOT_AT = {0: 'upright', 1: 'bow', 3: 'strain', 5: 'bubble', 7: 'point', 10: 'stand_kneel', 11: 'gesture', 12: 'closeup', 13: 'calm'}
DISSOLVE_LINES = {1, 3, 5, 7, 10, 11, 12, 13}

def draw_caption(img, seg):
    d = ImageDraw.Draw(img)
    y = 112
    for line in CAPTIONS[seg]:
        total = sum(d.textlength(tx, font=(F_IT if it else F_REG)) for tx, it in line)
        x = (W - total) / 2
        for tx, it in line:
            f = F_IT if it else F_REG
            d.text((x, y), tx, font=f, fill=(TEAL_TXT if it else (25, 20, 15)))
            x += d.textlength(tx, font=f)
        y += 54
    return img

def render_frames(S):
    outdir = BASE / os.environ.get('FRAMESDIR', 'frames')
    outdir.mkdir(exist_ok=True)
    splash_t = B[8]  # line 9 start ("If you slap the water")
    for fi in range(N):
        t = fi / FPS
        seg = seg_at(t)
        cur = SHOT_AT.get(seg)
        # current scene = last SHOT_AT at or before seg
        for k in range(seg, -1, -1):
            if k in SHOT_AT:
                cur = SHOT_AT[k]
                break
        img = S[cur]
        # dissolve near shot boundaries
        for li in DISSOLVE_LINES:
            bt = B[li]
            if bt - 0.25 <= t <= bt + 0.25 and li > 0:
                prev = None
                for k in range(li - 1, -1, -1):
                    if k in SHOT_AT:
                        prev = SHOT_AT[k]
                        break
                if prev and prev != cur:
                    img = Image.blend(S[prev], S[cur], (t - (bt - 0.25)) / 0.5)
                break
        img = img.copy()
        # ghost close-up fade-out during first 2.5s of calm shot
        if seg == 13 and t < B[13] + 2.5:
            a = 0.5 * max(0.0, 1 - (t - B[13]) / 2.5)
            if a > 0.01:
                img = Image.blend(img, S['closeup'], a)
        # ripples: beats + splash bursts on slap line
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        s = 0.45
        while s <= t:
            age = t - s
            if age < 2.3 and seg != 12:
                rx = 14 + age * 155
                alpha = int(max(0, 235 * (1 - age / 2.3)))
                od.ellipse([360 - rx, 1042 - rx * 0.26, 360 + rx, 1042 + rx * 0.26], outline=TEAL_L + (alpha,), width=5)
                od.ellipse([360 - rx * 0.8, 1042 - rx * 0.21, 360 + rx * 0.8, 1042 + rx * 0.21], outline=(255, 255, 255, int(alpha * 0.5)), width=2)
            s += BEAT
        for off, spd, wd in [(0.0, 230, 7), (0.18, 205, 6), (0.36, 180, 5)]:
            age = t - (splash_t + off)
            if 0 <= age < 1.6 and seg != 12:
                rx = 18 + age * spd
                alpha = int(max(0, 250 * (1 - age / 1.6)))
                od.ellipse([360 - rx, 1042 - rx * 0.26, 360 + rx, 1042 + rx * 0.26], outline=(140, 240, 250, alpha), width=wd)
        img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
        if os.environ.get('NOCAP') != '1':
            img = draw_caption(img, seg)
        img.save(outdir / f'{fi:04d}.png')
        if fi % 240 == 0:
            print('frame', fi)

def make_music60(sr):
    n = int(DUR * sr)
    t = np.arange(n) / sr
    beat = BEAT
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 261.63, 329.63], [196.0, 246.94, 293.66]]
    music = np.zeros(n)
    seg = beat * 2
    i = 0
    while int(i * seg * sr) < n:
        f = chords[i % 4]
        s0, s1 = int(i * seg * sr), min(n, int((i + 1) * seg * sr))
        tt = t[s0:s1]
        env = np.sin(np.pi * np.clip((tt - tt[0]) / max(1e-6, (tt[-1] - tt[0])), 0, 1)) ** 1.5
        tone = sum(np.sin(2 * np.pi * x * tt) + 0.35 * np.sin(4 * np.pi * x * tt) for x in f) / len(f)
        music[s0:s1] += tone * env * 0.16
        i += 1
    notes = [440.0, 523.25, 659.25, 783.99, 659.25, 523.25]
    b = 0
    s = 0.45
    while s < DUR - 0.5:
        f = notes[b % len(notes)] if b % 2 == 0 else notes[(b + 2) % len(notes)]
        s0 = int(s * sr); L = int(0.5 * sr); s1 = min(n, s0 + L)
        tt = np.arange(s1 - s0) / sr
        music[s0:s1] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt / 0.16) * 0.20
        s += beat; b += 1
    fi = int(0.4 * sr); fo = int(2.0 * sr)
    music[:fi] *= np.linspace(0, 1, fi)
    music[-fo:] *= np.linspace(1, 0, fo)
    peak = np.max(np.abs(music)) or 1.0
    return music / peak * 0.5

def make_sfx60(sr):
    n = int(DUR * sr)
    out = np.zeros(n)
    s = 0.45
    while s < DUR - 0.3:
        s0 = int(s * sr); L = int(0.16 * sr); s1 = min(n, s0 + L)
        tt = np.arange(s1 - s0) / sr
        f = 850 * np.exp(-tt / 0.05) + 380
        ph = 2 * np.pi * np.cumsum(f) / sr
        out[s0:s1] += np.sin(ph) * np.exp(-tt / 0.05) * 0.22
        s += BEAT
    rngn = np.random.default_rng(7)
    splash_t = B[8]
    for bt, gain, durS in [(bb, 0.20, 0.22) for bb in [B[5], B[7], B[9], B[10], B[11], B[12]]] + [(splash_t, 0.34, 0.38)]:
        s0 = int(max(0, bt - 0.05) * sr); L = int(durS * sr); s1 = min(n, s0 + L)
        noise = rngn.standard_normal(s1 - s0)
        noise = np.convolve(noise, np.ones(24) / 24, mode='same') * 6
        env = np.sin(np.pi * np.arange(s1 - s0) / (s1 - s0)) ** 2
        out[s0:s1] += noise * env * gain
    # extra plips with splash
    for off in (0.0, 0.18, 0.36):
        s0 = int((splash_t + off) * sr); L = int(0.18 * sr); s1 = min(n, s0 + L)
        tt = np.arange(s1 - s0) / sr
        f = 980 * np.exp(-tt / 0.05) + 420
        ph = 2 * np.pi * np.cumsum(f) / sr
        out[s0:s1] += np.sin(ph) * np.exp(-tt / 0.05) * 0.34
    # chime on instruction line (line 12)
    s0 = int((B[11] + 0.05) * sr); L = int(1.1 * sr); s1 = min(n, s0 + L)
    tt = np.arange(s1 - s0) / sr
    out[s0:s1] += (np.sin(2 * np.pi * 1318.5 * tt) + 0.4 * np.sin(2 * np.pi * 1975.5 * tt)) * np.exp(-tt / 0.45) * 0.12
    fl = int(0.8 * sr)
    out[-fl:] *= np.linspace(1, 0.3, fl)
    return out

def load_voice60(sr):
    w = wave.open(str(BASE / 'vo' / 'voice60_raw.wav'))
    ch = w.getnchannels(); raw = w.readframes(w.getnframes()); w.close()
    v = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1:
        v = v.reshape(-1, ch).mean(axis=1)
    out = np.zeros(int(DUR * sr))
    m = min(len(out), len(v))
    out[:m] = v[:m]
    return out

if __name__ == '__main__':
    S = build_scenes()
    render_frames(S)
    sr = 48000
    voice = load_voice60(sr)
    music = make_music60(sr)
    sfx = make_sfx60(sr)
    mix = voice * 0.95 + music * 0.8 + sfx * 0.9
    peak = np.max(np.abs(mix)) or 1.0
    if peak > 0.95:
        mix = mix / peak * 0.95
    w = wave.open(str(BASE / 'mix60.wav'), 'wb')
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    print('done. boundaries:', [round(x, 1) for x in B])
