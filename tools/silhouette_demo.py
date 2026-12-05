"""Silhouette true-crime scene demo: layered parallax, camera push-in, walking
figure, flickering window, fog, rain, lightning, grain, letterbox, caption.
Usage: python3 silhouette_demo.py out.mp4 [preview_dir]
"""
import math, random, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720          # output
LW, LH = 1600, 900        # layer canvas (bigger than frame for camera moves)
FPS, T = 24, 10.0
N = int(FPS * T)
SS = 2                    # supersampling for clean edges
rng = random.Random(7)
np_rng = np.random.default_rng(7)
OUT = sys.argv[1]
PREVIEW = sys.argv[2] if len(sys.argv) > 2 else None

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def big():
    return Image.new("RGBA", (LW * SS, LH * SS), (0, 0, 0, 0))

def shrink(im):
    return im.resize((LW, LH), Image.LANCZOS)

# ---------------------------------------------------------------- layers
def make_sky():
    y = np.linspace(0, 1, LH)[:, None]
    top, mid, hor = np.array([16, 22, 46]), np.array([46, 58, 92]), np.array([128, 132, 152])
    c = np.where(y < 0.62, top + (mid - top) * (y / 0.62), mid + (hor - mid) * ((y - 0.62) / 0.38))
    arr = np.repeat(c[:, None, :], LW, axis=1)
    for _ in range(260):  # faint stars
        sx, sy = rng.randrange(LW), rng.randrange(int(LH * 0.55))
        arr[sy, sx] = np.minimum(arr[sy, sx] + rng.randint(40, 120), 255)
    sky = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    mx, my = 1180, 330
    glow = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((mx - 170, my - 170, mx + 170, my + 170), fill=(200, 205, 225, 70))
    sky.alpha_composite(glow.filter(ImageFilter.GaussianBlur(70)))
    moon = big()
    d = ImageDraw.Draw(moon)
    r = 58 * SS
    d.ellipse((mx * SS - r, my * SS - r, mx * SS + r, my * SS + r), fill=(232, 229, 214, 255))
    # thin cloud strands across the moon
    sky.alpha_composite(shrink(moon))
    cl = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); cd = ImageDraw.Draw(cl)
    for ox_, oy_, ln in [(-60, -14, 300), (50, 20, 220), (-200, 60, 260)]:
        cd.ellipse((mx + ox_ - ln // 2, my + oy_ - 9, mx + ox_ + ln // 2, my + oy_ + 9), fill=(30, 38, 62, 190))
    sky.alpha_composite(cl.filter(ImageFilter.GaussianBlur(6)))
    return sky

def make_far_hills():
    im = big(); d = ImageDraw.Draw(im)
    ridge = lambda x: 600 + 22 * math.sin(x / 230) + 12 * math.sin(x / 71 + 1.3)
    pts = [(x * SS, ridge(x) * SS) for x in range(0, LW + 10, 10)]
    d.polygon(pts + [(LW * SS, LH * SS), (0, LH * SS)], fill=(44, 54, 78, 255))
    x = 0
    while x < LW:
        h = rng.randint(28, 75); w = h * 0.32; base = ridge(x) + 6
        d.polygon([((x - w) * SS, base * SS), ((x + w) * SS, base * SS), (x * SS, (base - h) * SS)], fill=(44, 54, 78, 255))
        x += rng.randint(9, 26)
    return shrink(im)

def make_fog():
    small = np_rng.random((LH // 10, (2 * LW) // 10))
    noise = np.array(Image.fromarray((small * 255).astype(np.uint8)).resize((2 * LW, LH), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(25))) / 255.0
    y = np.arange(LH)[:, None]
    band = np.exp(-((y - 655) / 70.0) ** 2)
    alpha = np.clip(noise * 1.6 - 0.35, 0, 1) * band * 95
    rgba = np.zeros((LH, 2 * LW, 4), np.uint8)
    rgba[..., :3] = (150, 162, 186); rgba[..., 3] = alpha.astype(np.uint8)
    return Image.fromarray(rgba)

def branch(d, x, y, ang, ln, wd, depth):
    if depth == 0 or ln < 6: return
    x2, y2 = x + math.cos(ang) * ln, y - math.sin(ang) * ln
    d.line((x * SS, y * SS, x2 * SS, y2 * SS), fill=(0, 0, 0, 255), width=max(1, int(wd * SS)))
    for _ in range(2 if depth > 2 else rng.choice([1, 2, 3])):
        branch(d, x2, y2, ang + rng.uniform(-0.75, 0.75), ln * rng.uniform(0.62, 0.8), wd * 0.66, depth - 1)

MID = (7, 9, 13, 255)
def make_mid():
    im = big(); d = ImageDraw.Draw(im)
    g = lambda x: 702 + 10 * math.sin(x / 300)
    d.polygon([(x * SS, g(x) * SS) for x in range(0, LW + 10, 10)] + [(LW * SS, LH * SS), (0, LH * SS)], fill=MID)
    s = lambda pts: [(px * SS, py * SS) for px, py in pts]
    d.polygon(s([(985, 705), (985, 545), (1300, 545), (1300, 705)]), fill=MID)          # walls
    d.polygon(s([(960, 550), (1142, 405), (1325, 550)]), fill=MID)                      # roof
    d.rectangle(s([(1235, 420), (1265, 500)]), fill=MID)                                # chimney
    d.polygon(s([(1095, 600), (1110, 585), (1205, 585), (1220, 600)]), fill=MID)        # porch roof
    for px in range(860, 1380, 22):                                                    # picket fence
        if 1105 < px < 1180: continue                                                   # open gate gap
        d.polygon(s([(px, 712), (px, 676), (px + 4, 668), (px + 8, 676), (px + 8, 712)]), fill=MID)
    d.rectangle(s([(860, 684), (1105, 689)]), fill=MID); d.rectangle(s([(1180, 684), (1385, 689)]), fill=MID)
    branch(d, 800, 706, math.pi / 2 + 0.05, 120, 16, 7)                                 # dead tree
    return shrink(im)

def make_windows():
    im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wins = [(1122, 455, 1162, 505), (1025, 600, 1070, 655), (1230, 600, 1275, 655)]
    lit = (255, 186, 105, 255)
    glow = Image.new("RGBA", (LW, LH), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for w in wins[:2]:
        gd.rectangle((w[0] - 18, w[1] - 18, w[2] + 18, w[3] + 18), fill=(255, 160, 80, 110))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(22)))
    for i, w in enumerate(wins):
        d.rectangle(w, fill=lit if i < 2 else (40, 30, 25, 255))
        cx, cy = (w[0] + w[2]) // 2, (w[1] + w[3]) // 2
        d.rectangle((cx - 2, w[1], cx + 2, w[3]), fill=MID); d.rectangle((w[0], cy - 2, w[2], cy + 2), fill=MID)
    return im

def make_fg():
    im = big(); d = ImageDraw.Draw(im); K = (0, 0, 0, 255)
    g = lambda x: 800 + 14 * math.sin(x / 140) + 6 * math.sin(x / 37)
    d.polygon([(x * SS, g(x) * SS) for x in range(0, LW + 10, 8)] + [(LW * SS, LH * SS), (0, LH * SS)], fill=K)
    for x in range(0, LW, 3):  # grass blades
        h = rng.uniform(10, 46) * (1.6 if rng.random() < 0.08 else 1)
        lean = rng.uniform(-9, 9); b = g(x) + 4
        d.polygon([(x * SS, b * SS), ((x + 3) * SS, b * SS), ((x + 1.5 + lean) * SS, (b - h) * SS)], fill=K)
    posts = [(70, 0.04), (250, -0.07), (430, 0.03)]
    tops = []
    for px, tilt in posts:  # leaning fence posts with sagging wire
        b = g(px) + 10; t = (px + tilt * 160, b - 160)
        d.polygon([((px - 7) * SS, b * SS), ((px + 7) * SS, b * SS), ((t[0] + 6) * SS, t[1] * SS), ((t[0] - 6) * SS, t[1] * SS)], fill=K)
        tops.append(t)
    for wire in (20, 70):
        for (x1, y1), (x2, y2) in zip(tops, tops[1:]):
            pts = [(((x1 + (x2 - x1) * u)) * SS, (y1 + wire + (y2 - y1) * u + 14 * math.sin(math.pi * u)) * SS) for u in np.linspace(0, 1, 20)]
            d.line(pts, fill=K, width=2 * SS)
    return shrink(im)

def draw_figure(phase, amp):
    """Figure in coat + hat, walking right. Returns RGBA, feet at bottom-center."""
    S = 4; w, h = 120, 230
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); K = (0, 0, 0, 255)
    bob = abs(math.sin(phase)) * 3 * amp
    p = lambda x, y: (x * S, (y - bob) * S)
    hip = (60, 140)
    for sgn in (1, -1):  # legs
        a = sgn * math.sin(phase) * 0.42 * amp
        fx, fy = hip[0] + math.sin(a) * 86, hip[1] + math.cos(a) * 86
        nx, ny = -math.cos(a) * 7, math.sin(a) * 7
        d.polygon([p(hip[0] + nx, hip[1] + ny), p(hip[0] - nx, hip[1] - ny), p(fx - nx * 0.7, fy - ny * 0.7), p(fx + nx * 0.7, fy + ny * 0.7)], fill=K)
        d.ellipse((*p(fx - 6, fy - 6), *p(fx + 13, fy + 3)), fill=K)
    lean = 4
    d.polygon([p(41 + lean, 58), p(79 + lean, 58), p(88, 168), p(33, 168)], fill=K)       # coat
    for sgn in (1, -1):  # arms swing opposite to legs
        a = -sgn * math.sin(phase) * 0.28 * amp
        sx = 60 + lean + sgn * 17
        d.line((*p(sx, 64), *p(sx + math.sin(a) * 62, 64 + math.cos(a) * 62)), fill=K, width=11 * S)
    d.rectangle((*p(56 + lean, 40), *p(66 + lean, 60)), fill=K)                          # neck/collar
    d.ellipse((*p(49 + lean, 18), *p(73 + lean, 44)), fill=K)                            # head
    d.ellipse((*p(36 + lean, 20), *p(88 + lean, 28)), fill=K)                            # hat brim
    d.rounded_rectangle((*p(48 + lean, 2), *p(75 + lean, 24)), radius=4 * S, fill=K)     # hat crown
    return im.resize((w, h), Image.LANCZOS)

# ---------------------------------------------------------------- render
print("building layers...", flush=True)
SKY, FAR, FOG, MIDL, WIN, FG = make_sky(), make_far_hills(), make_fog(), make_mid(), make_windows(), make_fg()
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 22)
CAPTION = "OCTOBER 14, 1987  -  11:42 PM"
BAR = 88
yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.4).clip(0.25, 1)[..., None]
DROPS = [(rng.uniform(0, W + 200), rng.uniform(0, H), rng.uniform(1000, 1500), rng.uniform(14, 30)) for _ in range(320)]

def cam(t):
    k = ease(t / T)
    return 1.0 + 0.11 * k, -55 + 110 * k, -10 * k   # zoom, pan x, pan y

def place(layer, depth, t, extra_x=0.0):
    z, cx, cy = cam(t)
    s = 1 + (z - 1) * depth
    ox, oy = cx * depth + extra_x, cy * depth + 105
    data = (1 / s, 0, -W / 2 / s + LW / 2 + ox, 0, 1 / s, -H / 2 / s + LH / 2 + oy)
    return layer.transform((W, H), Image.AFFINE, data, resample=Image.BILINEAR), s, ox, oy

def to_screen(lx, ly, s, ox, oy):
    return (lx - LW / 2 - ox) * s + W / 2, (ly - LH / 2 - oy) * s + H / 2

def lightning(t):
    v = 0.0
    for t0, a, k in ((5.2, 1.0, 9), (5.42, 0.7, 11), (5.6, 0.35, 6)):
        if t >= t0: v += a * math.exp(-(t - t0) * k)
    return v

def window_level(t):
    if t > 8.45: return 0.0
    if t > 8.1: return 0.15 + 0.85 * (int(t * 40) % 3 != 0)          # dying flicker
    return 0.88 + 0.12 * math.sin(t * 23) * math.sin(t * 7.3)

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-f", "lavfi", "-i", f"anoisesrc=d={T}:c=pink:a=0.35",
    "-f", "lavfi", "-i", f"anoisesrc=d={T}:c=brown:a=1.0",
    "-filter_complex",
    "[1]highpass=f=400,lowpass=f=7000,volume=0.35[rain];"
    "[2]lowpass=f=120,volume='if(gt(t,5.7),4*exp(-(t-5.7)*1.1),0)':eval=frame[thunder];"
    f"[rain][thunder]amix=inputs=2:normalize=0,afade=t=in:d=0.8,afade=t=out:st={T-0.7}:d=0.7[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT,
], stdin=subprocess.PIPE)

for i in range(N):
    t = i / FPS
    L = lightning(t)
    sky, *_ = place(SKY, 0.1, t)
    if L > 0.01:
        a = np.asarray(sky).astype(np.float32); a[..., :3] = a[..., :3] * (1 + 1.6 * L) + 40 * L
        sky = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    frame = sky
    frame.alpha_composite(place(FAR, 0.3, t)[0])
    frame.alpha_composite(place(FOG, 0.45, t, extra_x=t * 18 - LW / 2 + 300)[0])
    frame.alpha_composite(place(MIDL, 0.6, t)[0])
    wl = window_level(t)
    if wl > 0:
        win = place(WIN, 0.6, t)[0]
        if wl < 1:
            r, g, b, al = win.split(); win = Image.merge("RGBA", (r, g, b, al.point(lambda v: int(v * wl))))
        frame.alpha_composite(win)
    # walking figure (depth 0.75): walks toward the gate, then stops
    walk = ease(t / 7.6) if t < 7.6 else 1.0
    speed = 1.0 if t < 6.2 else max(0.0, 1 - (t - 6.2) / 1.4)
    fx = 300 + (900 - 300) * (t / 7.6 * 0.55 + walk * 0.45 if t < 7.6 else 1.0)
    fig = draw_figure(t * 2 * math.pi / 1.15, speed)
    z, cx, cy = cam(t); s, ox, oy = 1 + (z - 1) * 0.75, cx * 0.75, cy * 0.75 + 105
    sx, sy = to_screen(fx, 745, s, ox, oy)
    fig = fig.resize((max(1, int(fig.width * s)), max(1, int(fig.height * s))), Image.LANCZOS)
    frame.alpha_composite(fig, (int(sx - fig.width / 2), int(sy - fig.height)))
    frame.alpha_composite(place(FG, 1.0, t)[0])
    # rain
    rain = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rain)
    for x0, y0, sp, ln in DROPS:
        y = (y0 + sp * t) % (H + 60) - 30; x = (x0 - 0.18 * (y0 + sp * t)) % (W + 200) - 100
        rd.line((x, y, x - 0.18 * ln, y + ln), fill=(185, 195, 215, 55 + int(120 * L)), width=1)
    frame.alpha_composite(rain)
    # grade: vignette, grain, lightning lift, fade, letterbox
    a = np.asarray(frame.convert("RGB")).astype(np.float32)
    a = a * VIG + 25 * L + np_rng.normal(0, 7, (H, W, 1))
    fade = min(1.0, t / 0.8, (T - t) / 0.6)
    a = (a * max(fade, 0)).clip(0, 255).astype(np.uint8)
    a[:BAR] = 0; a[H - BAR:] = 0
    img = Image.fromarray(a)
    n = int(max(0, t - 1.0) * 16)
    if n > 0:
        cap_alpha = 1.0 if t < 9.0 else max(0, 1 - (t - 9.0) / 0.6)
        txt = CAPTION[:n] + ("_" if n < len(CAPTION) and int(t * 4) % 2 else "")
        ImageDraw.Draw(img).text((70, H - BAR + 32), txt, font=font, fill=tuple(int(c * cap_alpha) for c in (210, 205, 195)))
    ff.stdin.write(img.tobytes())
    if PREVIEW and i in (30, 125, 150, 215):
        img.save(os.path.join(PREVIEW, f"frame_{i:03d}.png"))
    if i % 48 == 0: print(f"frame {i}/{N}", flush=True)

ff.stdin.close(); ff.wait()
print("done", OUT, "exit", ff.returncode)
