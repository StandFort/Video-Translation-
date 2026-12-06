"""Sound effects for the overlays, synthesised from scratch (no samples, nothing to license).

Each overlay gets a soundtrack built from the moments its elements appear:
  tick      soft UI tick: captions, name tags, labels, list items, panel lines, plain text
  key/space keyboard clicks for every typed character (quotes, `typewriter: true` captions)
  count     fast ticks while a number counts up, slowing with it, then `lock` when it lands
  stamp     low thud with a paper slap: FATTEN. / SLAUGHTER. style stamps
  hit       low cinematic boom: title card and chapter titles
  swipe     quiet filtered whoosh: red rules drawing, cross-fades
  pop_in / pop_out   soft bubble pops for chat messages (generic, not any real app's sound)
  notify    two soft tones for notification panels (generic)

Settings in overlays.yaml (defaults block or any entry):
  sfx: false            no sound for this overlay
  sfx_volume_db: -3     louder/quieter overall, in dB
  sfx_<kind>_db: -6     louder/quieter for one kind, e.g. sfx_key_db: -4
"""
from __future__ import annotations

import math
import wave
from functools import lru_cache

import numpy as np

SR = 48000

# Overall level of each kind (linear peak, before the volume settings).
LEVEL = {"tick": 0.22, "key": 0.30, "space": 0.30, "count": 0.13, "lock": 0.26, "stamp": 0.70,
         "hit": 0.60, "swipe": 0.12, "pop_in": 0.30, "pop_out": 0.28, "notify": 0.22}
# When two one-off sounds land within DEDUPE frames of each other, only the higher priority one plays.
PRIORITY = {"hit": 6, "stamp": 5, "notify": 4, "pop_in": 3, "pop_out": 3, "lock": 2, "tick": 1, "swipe": 0}
DEDUPE = 3
# Element label -> sound when it appears (elements can also carry their own events).
BY_LABEL = {"caption": "tick", "name": "tick", "title": "hit", "kicker": "tick", "number": "tick",
            "label": "tick", "source": "tick", "attribution": "tick", "stamp": "stamp", "item": "tick",
            "part1": "tick", "rule": "swipe", "panel": "tick", "line": "tick", "count": "tick", "text": "tick"}


# --------------------------------------------------------------------------- building blocks

def _t(dur):
    return np.arange(int(dur * SR)) / SR


def _filter(x, lo=None, hi=None, order=2):
    """Smooth band-pass in the frequency domain (lo/hi in Hz, either may be None)."""
    n = len(x)
    size = 1 << (n - 1).bit_length()
    X = np.fft.rfft(x, size)
    f = np.fft.rfftfreq(size, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, size)[:n]


def _env(t, attack, decay):
    a = np.clip(t / max(attack, 1e-6), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay)


def _room(x, length=0.35, mix=0.12, seed=7, damp=6000):
    """Small dark room: convolve with decaying filtered noise."""
    rng = np.random.default_rng(seed)
    t = _t(length)
    ir = _filter(rng.standard_normal(len(t)), hi=damp) * np.exp(-t / (length / 5))
    ir /= np.sqrt(np.sum(ir ** 2))
    n = len(x) + len(ir) - 1
    size = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(ir, size), size)[:n]
    out = np.zeros(n)
    out[:len(x)] = x
    return out + mix * wet


def _norm(x, peak=1.0):
    m = np.max(np.abs(x))
    x = x * (peak / m) if m > 0 else x
    fade = min(len(x), int(0.004 * SR))
    x[-fade:] *= np.linspace(1, 0, fade)
    return x


# --------------------------------------------------------------------------- the sounds (peak 1.0)

def tick(seed=0):
    rng = np.random.default_rng(100 + seed)
    t = _t(0.09)
    body = np.sin(2 * np.pi * 1850 * t) * _env(t, 0.0004, 0.010)
    low = np.sin(2 * np.pi * 620 * t) * _env(t, 0.0006, 0.018) * 0.55
    click = _filter(rng.standard_normal(len(t)), lo=2500, hi=9000) * _env(t, 0.0002, 0.0018) * 0.6
    return _norm(_room(body + low + click, 0.25, 0.10))


def key(seed=0, space=False):
    rng = np.random.default_rng(200 + seed)
    t = _t(0.16)
    f0 = (118 if space else rng.uniform(175, 235))
    press = _filter(rng.standard_normal(len(t)), lo=1800, hi=7000) * _env(t, 0.0002, 0.0016)
    thock = np.sin(2 * np.pi * f0 * t) * _env(t, 0.0008, 0.030 if space else 0.018) * 0.9
    knock = _filter(rng.standard_normal(len(t)), lo=300, hi=1800) * _env(t, 0.0005, 0.006) * 0.5
    rel_at = rng.uniform(0.050, 0.075)
    tr = np.clip(t - rel_at, 0, None)
    release = (_filter(rng.standard_normal(len(t)), lo=2500, hi=8000) * _env(tr, 0.0002, 0.0012)
               * (t >= rel_at) * 0.35)
    x = press + thock + knock + release
    return _norm(_room(x, 0.2, 0.08, seed=11)) * rng.uniform(0.8, 1.0)


def count(seed=0):
    rng = np.random.default_rng(300 + seed)
    t = _t(0.03)
    x = np.sin(2 * np.pi * rng.uniform(3000, 3400) * t) * _env(t, 0.0002, 0.0025)
    x += _filter(rng.standard_normal(len(t)), lo=4000, hi=10000) * _env(t, 0.0001, 0.0008) * 0.4
    return _norm(x)


def lock():
    t = _t(0.2)
    rng = np.random.default_rng(401)
    x = np.sin(2 * np.pi * 1500 * t) * _env(t, 0.0003, 0.012)
    x += np.sin(2 * np.pi * 310 * t) * _env(t, 0.0008, 0.045) * 0.8
    x += _filter(rng.standard_normal(len(t)), lo=2000, hi=8000) * _env(t, 0.0002, 0.002) * 0.4
    return _norm(_room(x, 0.3, 0.14))


def stamp():
    rng = np.random.default_rng(501)
    t = _t(0.7)
    f = 42 + 70 * np.exp(-t / 0.045)
    thud = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(t, 0.001, 0.16)
    body = _filter(rng.standard_normal(len(t)), lo=60, hi=420) * _env(t, 0.0008, 0.05) * 1.2
    slap = _filter(rng.standard_normal(len(t)), lo=1200, hi=4500) * _env(t, 0.0003, 0.010) * 0.45
    return _norm(_room(thud + body + slap, 0.6, 0.18, seed=13))


def hit():
    rng = np.random.default_rng(601)
    t = _t(2.2)
    f = 46 + 18 * np.exp(-t / 0.12)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(t, 0.004, 0.55)
    sub += 0.3 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR) * _env(t, 0.004, 0.25)
    thump = _filter(rng.standard_normal(len(t)), lo=40, hi=300) * _env(t, 0.002, 0.08) * 0.9
    air = _filter(rng.standard_normal(len(t)), lo=500, hi=2500) * _env(t, 0.002, 0.18) * 0.12
    return _norm(_room(sub + thump + air, 1.2, 0.22, seed=17, damp=2500))


def swipe(dur=0.45):
    rng = np.random.default_rng(701)
    t = _t(dur)
    noise = rng.standard_normal(len(t))
    # sweep the band upwards by mixing a low and a high band with a moving crossfade
    lo_b = _filter(noise, lo=500, hi=1500)
    hi_b = _filter(noise, lo=1800, hi=5000)
    m = t / dur
    x = (lo_b * (1 - m) + hi_b * m) * np.sin(np.pi * np.clip(m, 0, 1)) ** 2
    return _norm(x)


def pop(out=False):
    t = _t(0.12)
    f0, f1 = (520, 1040) if out else (380, 760)
    f = f0 + (f1 - f0) * (1 - np.exp(-t / 0.012))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(t, 0.002, 0.030)
    return _norm(_room(x, 0.2, 0.08))


def notify():
    t = _t(0.9)
    x = np.zeros(len(t))
    for start, f in ((0.0, 1318.5), (0.085, 1975.5)):
        tt = np.clip(t - start, 0, None)
        g = _env(tt, 0.002, 0.16) * (t >= start)
        x += (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(2 * np.pi * 2 * f * tt)) * g
    return _norm(_room(x, 0.5, 0.15))


@lru_cache(maxsize=None)
def sound(kind, var=0):
    if kind == "tick":
        return tick(var % 4)
    if kind == "key":
        return key(var % 12)
    if kind == "space":
        return key(var % 3, space=True)
    if kind == "count":
        return count(var % 6)
    return {"lock": lock, "stamp": stamp, "hit": hit, "swipe": swipe,
            "pop_in": lambda: pop(False), "pop_out": lambda: pop(True), "notify": notify}[kind]()


# --------------------------------------------------------------------------- events -> soundtrack

def typing_events(placed_texts, start, cps, fps):
    """Key clicks for typed text: char i appears at frame ceil(i * fps / cps) (see the typewriters)."""
    ev, i = [], 0
    for text in placed_texts:
        for ch in text:
            ev.append((start + math.ceil(i * fps / cps - 1e-9), "space" if ch.isspace() else "key", i))
            i += 1
    return ev


def count_events(start, frames, ticks=16):
    """Ticks spaced like an ease-out cubic count (dense first, slowing down), then a lock."""
    ev = [(start + frames * (1 - (1 - k / ticks) ** (1 / 3)), "count", k) for k in range(1, ticks)]
    ev.append((start + frames, "lock", 0))
    return ev


def events(ov):
    """All (frame, kind, variation) sound events of an overlay, after de-duplication."""
    singles, multi = [], []
    for el in ov.elements:
        if el.sfx is not None:
            multi += [e for e in el.sfx if e[1] not in PRIORITY or e[1] == "lock"]
            singles += [e for e in el.sfx if e[1] in PRIORITY and e[1] != "lock"]
        elif BY_LABEL.get(el.label):
            singles.append((el.start, BY_LABEL[el.label], len(singles)))
    singles.sort(key=lambda e: (e[0], -PRIORITY[e[1]]))
    kept = []
    for e in singles:
        clash = [k for k in kept if abs(k[0] - e[0]) <= DEDUPE]
        if any(PRIORITY[k[1]] >= PRIORITY[e[1]] for k in clash):
            continue
        if e[1] == "swipe" and any(k[1] == "hit" and 0 <= e[0] - k[0] <= 12 for k in kept):
            continue
        kept = [k for k in kept if k not in clash]
        kept.append(e)
    return sorted(kept + multi, key=lambda e: e[0])


def soundtrack(ov, entry):
    """Stereo float32 (n, 2) at SR, exactly as long as the clip."""
    n = ov.duration * SR // ov.fps
    out = np.zeros(n, np.float64)
    if entry.get("sfx", True) is False:
        return np.zeros((n, 2), np.float32)
    vol = 10 ** (float(entry.get("sfx_volume_db", 0)) / 20)
    for frame, kind, var in events(ov):
        s = sound(kind, int(var)) * LEVEL[kind] * vol * 10 ** (float(entry.get(f"sfx_{kind}_db", 0)) / 20)
        at = int(round(frame / ov.fps * SR))
        if at >= n:
            continue
        seg = s[: n - at]
        out[at:at + len(seg)] += seg
    peak = np.max(np.abs(out))
    if peak > 0.95:                      # gentle safety limiter
        out = np.tanh(out / 0.95 * 1.2) * 0.95 / math.tanh(1.2)
    tail = min(n, int(0.006 * SR))       # no click if a sound is cut by the clip end
    out[-tail:] *= np.linspace(1, 0, tail)
    return np.repeat(out[:, None], 2, axis=1).astype(np.float32)


def write_wav(path, audio):
    pcm = (np.clip(audio, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
