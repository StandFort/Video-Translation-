"""Text layout and drawing for the overlay renderer.

Text is shaped with HarfBuzz (kerning, tabular figures, fallback fonts for CJK and emoji) and
rasterised glyph by glyph with FreeType at sub-pixel positions. Everything is drawn into
premultiplied RGBA float32 arrays (values 0..1) in 1920x1080 frame coordinates.
"""
from __future__ import annotations

import dataclasses
import math
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import freetype
import numpy as np
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from PIL import Image, ImageFilter

W, H = 1920, 1080
MARGIN = 160  # drawing canvases extend this far past the frame edge

FONT_DIR = Path(__file__).resolve().parent / "fonts"
FONT_FILES = {
    "barlow-semibold": "BarlowCondensed-SemiBold.ttf",
    "barlow-bold": "BarlowCondensed-Bold.ttf",
    "inter": "Inter-Regular.ttf",
    "inter-medium": "Inter-Medium.ttf",
    "mono": "IBMPlexMono-Regular.ttf",
    "serif-italic": "SourceSerif4-Italic.ttf",
    "sc": "NotoSansSC-SemiBold.ttf",
    "emoji": "NotoEmoji-Regular.ttf",
}
FALLBACKS = ("inter-medium", "sc", "emoji")
JOINERS = {"︎", "️", "‍"}

# Readability shadow: CSS "0 2px 12px rgba(0,0,0,.6)" -> offset 2 px down, Gaussian sigma 6 px, 60 %
SHADOW_DY, SHADOW_SIGMA, SHADOW_ALPHA = 2, 6, 0.6


def hex_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


# --------------------------------------------------------------------------- fonts

class Font:
    def __init__(self, key: str):
        path = FONT_DIR / FONT_FILES[key]
        if not path.exists():
            raise SystemExit(f"Missing font {path.name}. Run:  python fetch_fonts.py")
        self.key = key
        self.hb_font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
        self.ft = freetype.Face(str(path))
        self.upem = self.ft.units_per_EM
        tt = TTFont(str(path), lazy=True)
        hhea, os2 = tt["hhea"], tt["OS/2"]
        self.asc = hhea.ascent / self.upem
        self.desc = -hhea.descent / self.upem
        self.cap = (getattr(os2, "sCapHeight", 0) or 0.7 * self.upem) / self.upem
        self.xh = (getattr(os2, "sxHeight", 0) or 0.5 * self.upem) / self.upem
        tt.close()
        self._has = {}

    def has(self, ch: str) -> bool:
        r = self._has.get(ch)
        if r is None:
            r = self._has[ch] = self.ft.get_char_index(ord(ch)) != 0
        return r


@lru_cache(None)
def get_font(key: str) -> Font:
    return Font(key)


@dataclass(frozen=True)
class Style:
    font: str
    size: float
    color: tuple = (1.0, 1.0, 1.0)
    tracking: float = 0.0      # letter-spacing in em
    line_height: float = 1.25  # line box height as a multiple of size
    tnum: bool = False         # tabular figures

    def but(self, **kw) -> "Style":
        return dataclasses.replace(self, **kw)


@dataclass
class Glyph:
    font: str
    size: float
    gid: int
    x: float      # drawing x (pen + offset)
    pen: float    # pen position before this glyph
    y: float      # vertical offset, up is positive
    color: tuple
    cluster: int  # index of the source character in the line text
    run: int      # index of the run the glyph came from


@dataclass
class Line:
    glyphs: list
    width: float
    asc: float
    desc: float
    cap: float
    height: float   # line box height
    text: str
    run_spans: list  # (start, end) character span of each run

    def caret(self, k: int) -> float:
        """x position before character k (k == len(text) gives the end of the line)."""
        for g in self.glyphs:
            if g.cluster >= k:
                return g.pen
        return self.width

    def baseline_in_box(self) -> float:
        """Baseline offset from the top of the line box (CSS half-leading model)."""
        return (self.height - (self.asc + self.desc)) / 2 + self.asc


def _segments(text: str, primary: str):
    chain = [primary] + [k for k in FALLBACKS if k != primary]
    segs, buf, cur, start = [], "", None, 0
    for i, ch in enumerate(text):
        if ch in JOINERS and buf:
            buf += ch
            continue
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if nxt == "️" and get_font("emoji").has(ch):
            key = "emoji"
        elif ch == " " and cur is not None:
            key = cur
        else:
            key = next((k for k in chain if get_font(k).has(ch)), primary)
        if buf and key != cur:
            segs.append((buf, cur, start))
            buf = ""
        if not buf:
            start = i
        cur = key
        buf += ch
    if buf:
        segs.append((buf, cur, start))
    return segs


def layout_line(runs) -> Line:
    """runs: list of (text, Style). Returns one shaped line, x from 0."""
    glyphs, pen, offset, last_track = [], 0.0, 0, 0.0
    asc = desc = cap = height = 0.0
    spans, text_all = [], ""
    for ri, (text, st) in enumerate(runs):
        f0 = get_font(st.font)
        asc, desc = max(asc, f0.asc * st.size), max(desc, f0.desc * st.size)
        cap, height = max(cap, f0.cap * st.size), max(height, st.size * st.line_height)
        track = st.tracking * st.size
        for seg, fkey, seg_start in _segments(text, st.font):
            font = get_font(fkey)
            buf = hb.Buffer()
            buf.add_codepoints([ord(c) for c in seg])
            buf.guess_segment_properties()
            feats = {"kern": True, "liga": True}
            if st.tnum:
                feats["tnum"] = True
            hb.shape(font.hb_font, buf, feats)
            scale = st.size / font.upem
            for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
                ci = offset + seg_start + info.cluster
                glyphs.append(Glyph(fkey, st.size, info.codepoint, pen + pos.x_offset * scale, pen,
                                    pos.y_offset * scale, st.color, ci, ri))
                pen += pos.x_advance * scale
                if pos.x_advance and track:
                    pen += track
                    last_track = track
                elif pos.x_advance:
                    last_track = 0.0
        spans.append((offset, offset + len(text)))
        offset += len(text)
        text_all += text
    return Line(glyphs, pen - last_track, asc, desc, cap, height, text_all, spans)


def _tokens(runs):
    """Split runs into words; each token is a list of (text, style) pieces ending in its spaces."""
    tokens, cur = [], []
    for text, st in runs:
        i = 0
        while i < len(text):
            j = i
            while j < len(text) and text[j] != " ":
                j += 1
            k = j
            while k < len(text) and text[k] == " ":
                k += 1
            if j > i:
                cur.append((text[i:j], st))
            if k > j:
                cur.append((text[j:k], st))
                tokens.append(cur)
                cur = []
            i = k
    if cur:
        tokens.append(cur)
    return tokens


def _strip_trailing_space(pieces):
    pieces = list(pieces)
    while pieces and pieces[-1][0].strip() == "":
        pieces.pop()
    if pieces:
        t, st = pieces[-1]
        pieces[-1] = (t.rstrip(" "), st)
    return pieces


def _greedy(tokens, widths, bare, max_w):
    lines, cur, w = [], [], 0.0
    for i in range(len(tokens)):
        if cur and w + bare[i] > max_w:
            lines.append(cur)
            cur, w = [], 0.0
        cur.append(i)
        w += widths[i]
    if cur:
        lines.append(cur)
    return lines


def wrap(runs, max_width: float, balanced: bool = True) -> list:
    """Word-wrap runs into Lines no wider than max_width. Balanced wrapping evens out the lines."""
    tokens = _tokens(runs)
    if not tokens:
        return [layout_line(runs)]
    widths = [layout_line(t).width for t in tokens]
    bare = [layout_line(_strip_trailing_space(t)).width for t in tokens]
    groups = _greedy(tokens, widths, bare, max_width)
    if balanced and len(groups) > 1:
        lo, hi = max(bare), max_width
        for _ in range(18):
            mid = (lo + hi) / 2
            if len(_greedy(tokens, widths, bare, mid)) <= len(groups):
                hi = mid
            else:
                lo = mid
        groups = _greedy(tokens, widths, bare, hi + 0.5)
    lines = []
    for g in groups:
        pieces = [p for i in g for p in tokens[i]]
        lines.append(layout_line(_strip_trailing_space(pieces)))
    return lines


# --------------------------------------------------------------------------- rasterising

@lru_cache(maxsize=60000)
def glyph_bitmap(fkey: str, size: float, gid: int, sub: int):
    """Coverage bitmap for one glyph, rendered at a horizontal sub-pixel offset of sub/8 px."""
    face = get_font(fkey).ft
    face.set_char_size(int(round(size * 64)))
    face.set_transform(freetype.Matrix(0x10000, 0, 0, 0x10000), freetype.Vector(sub * 8, 0))
    face.load_glyph(gid, freetype.FT_LOAD_RENDER | freetype.FT_LOAD_NO_HINTING)
    g = face.glyph
    bm = g.bitmap
    if bm.width == 0 or bm.rows == 0:
        return None
    arr = np.frombuffer(bytes(bm.buffer), dtype=np.uint8).reshape(bm.rows, bm.pitch)[:, :bm.width]
    return arr.astype(np.float32) / 255.0, g.bitmap_left, g.bitmap_top


@dataclass
class Layer:
    img: np.ndarray  # premultiplied RGBA float32
    x: float         # frame position of the top-left pixel
    y: float


class Canvas:
    """A frame-sized (plus margin) premultiplied RGBA drawing surface."""

    def __init__(self):
        self.a = np.zeros((H + 2 * MARGIN, W + 2 * MARGIN, 4), np.float32)
        self.box = None

    def _blend(self, x0: int, y0: int, cov: np.ndarray, color, alpha: float = 1.0):
        h, w = cov.shape
        cx0, cy0 = x0 + MARGIN, y0 + MARGIN
        ax0, ay0 = max(cx0, 0), max(cy0, 0)
        ax1, ay1 = min(cx0 + w, self.a.shape[1]), min(cy0 + h, self.a.shape[0])
        if ax0 >= ax1 or ay0 >= ay1:
            return
        c = cov[ay0 - cy0:ay1 - cy0, ax0 - cx0:ax1 - cx0] * alpha
        region = self.a[ay0:ay1, ax0:ax1]
        inv = 1.0 - c
        for i in range(3):
            region[..., i] = color[i] * c + region[..., i] * inv
        region[..., 3] = c + region[..., 3] * inv
        b = (ax0, ay0, ax1, ay1)
        self.box = b if self.box is None else (min(self.box[0], b[0]), min(self.box[1], b[1]),
                                               max(self.box[2], b[2]), max(self.box[3], b[3]))

    def text(self, line: Line, x: float, baseline: float, color=None, upto: int | None = None,
             runs: set | None = None):
        """Draw a line with its left edge at x. upto: only characters before this index.
        runs: only glyphs from these run indices."""
        by = int(round(baseline))
        for g in line.glyphs:
            if upto is not None and g.cluster >= upto:
                continue
            if runs is not None and g.run not in runs:
                continue
            gx = x + g.x
            ix = math.floor(gx)
            sub = int(round((gx - ix) * 8))
            if sub == 8:
                ix, sub = ix + 1, 0
            bmp = glyph_bitmap(g.font, g.size, g.gid, sub)
            if bmp is None:
                continue
            cov, left, top = bmp
            self._blend(ix + left, by - int(round(g.y)) - top, cov, color or g.color)

    def rrect(self, x0, y0, x1, y1, r, color, alpha=1.0):
        """Anti-aliased rounded rectangle (r=0 for a plain rectangle) via a signed distance field."""
        X0, Y0 = math.floor(x0) - 1, math.floor(y0) - 1
        X1, Y1 = math.ceil(x1) + 1, math.ceil(y1) + 1
        if X1 <= X0 or Y1 <= Y0:
            return
        ys, xs = np.mgrid[Y0:Y1, X0:X1].astype(np.float32) + 0.5
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        hx, hy = (x1 - x0) / 2, (y1 - y0) / 2
        r = min(r, hx, hy)
        qx = np.abs(xs - cx) - (hx - r)
        qy = np.abs(ys - cy) - (hy - r)
        d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r
        self._blend(X0, Y0, np.clip(0.5 - d, 0, 1), color, alpha)

    def circle(self, cx, cy, radius, color, alpha=1.0):
        self.rrect(cx - radius, cy - radius, cx + radius, cy + radius, radius, color, alpha)

    def to_layer(self, shadow: bool = False) -> Layer | None:
        if self.box is None:
            return None
        pad = 28 if shadow else 2
        x0, y0, x1, y1 = self.box
        x0, y0 = max(x0 - pad, 0), max(y0 - pad, 0)
        x1, y1 = min(x1 + pad, self.a.shape[1]), min(y1 + pad, self.a.shape[0])
        img = self.a[y0:y1, x0:x1].copy()
        if shadow:
            img = add_shadow(img)
        return Layer(img, x0 - MARGIN, y0 - MARGIN)


def add_shadow(img: np.ndarray) -> np.ndarray:
    a = img[..., 3]
    pil = Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8), "L")
    s = np.asarray(pil.filter(ImageFilter.GaussianBlur(SHADOW_SIGMA)), np.float32) / 255.0 * SHADOW_ALPHA
    s = np.roll(s, SHADOW_DY, axis=0)
    s[:SHADOW_DY] = 0
    out = img.copy()
    out[..., 3] = a + s * (1.0 - a)  # black shadow: colour channels unchanged (premultiplied)
    return out


def composite(dst: np.ndarray, layer: Layer, dx=0.0, dy=0.0, opacity=1.0, scale=1.0):
    """Premultiplied 'over' of a layer onto a frame, with sub-pixel offset and optional scale."""
    if opacity <= 0.0005 or layer is None:
        return
    img, x, y = layer.img, layer.x + dx, layer.y + dy
    if abs(scale - 1.0) > 1e-4:
        h, w = img.shape[:2]
        nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
        chans = [np.asarray(Image.fromarray(np.ascontiguousarray(img[..., i])).resize((nw, nh), Image.BICUBIC))
                 for i in range(4)]
        img = np.clip(np.stack(chans, -1), 0.0, 1.0)
        img[..., :3] = np.minimum(img[..., :3], img[..., 3:4])
        x, y = x + (w - nw) / 2, y + (h - nh) / 2
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    if fx > 1e-3:
        p = np.pad(img, ((0, 0), (1, 1), (0, 0)))
        img = (1 - fx) * p[:, 1:] + fx * p[:, :-1]
    if fy > 1e-3:
        p = np.pad(img, ((1, 1), (0, 0), (0, 0)))
        img = (1 - fy) * p[1:] + fy * p[:-1]
    h, w = img.shape[:2]
    x0, y0, x1, y1 = max(ix, 0), max(iy, 0), min(ix + w, W), min(iy + h, H)
    if x0 >= x1 or y0 >= y1:
        return
    src = img[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    if opacity < 1.0:
        src = src * opacity
    d = dst[y0:y1, x0:x1]
    d *= 1.0 - src[..., 3:4]
    d += src
