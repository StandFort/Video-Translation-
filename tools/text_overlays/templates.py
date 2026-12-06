"""Overlay templates: the house text style, the motion rules and one builder per template.

Each builder takes one entry from overlays.yaml (already merged with the `defaults` block) and
returns an Overlay: a list of animated elements plus the clip timing.
"""
from __future__ import annotations

import math
import re

import numpy as np

import sfx

from textengine import (H, W, Canvas, Layer, Style, composite, get_font, hex_rgb, layout_line,
                        wrap)

# --------------------------------------------------------------------------- style

WHITE = hex_rgb("#ECEBE6")
GREY = hex_rgb("#A4A39E")
RED = hex_rgb("#E0303A")
BLACK = (0.0, 0.0, 0.0)
BUBBLE_IN = hex_rgb("#2A2C30")
BUBBLE_OUT = hex_rgb("#3A3D42")
PANEL_ALPHA = 0.60
RADIUS = 10

SAFE_L, SAFE_R, SAFE_T, SAFE_B = 96, W - 96, 72, H - 80
CX, CY = W / 2, H / 2

STYLES = {
    # display (Barlow Condensed)
    "title":          Style("barlow-semibold", 150, WHITE, line_height=1.05),
    "chapter_kicker": Style("barlow-semibold", 34, GREY, tracking=0.2, line_height=1.2),
    "chapter_title":  Style("barlow-semibold", 120, WHITE, line_height=1.05),
    "number":         Style("barlow-bold", 180, WHITE, line_height=1.0, tnum=True),
    "number_unit":    Style("barlow-semibold", 90, WHITE, line_height=1.0),
    "stamp":          Style("barlow-bold", 200, WHITE, line_height=0.95),
    "display":        Style("barlow-semibold", 110, WHITE, line_height=1.1),
    "display_120":    Style("barlow-semibold", 120, WHITE, line_height=1.1),
    "hook":           Style("barlow-semibold", 44, WHITE, tracking=0.2, line_height=1.2),
    # body (Inter)
    "caption_text":   Style("inter-medium", 40, WHITE, line_height=1.3),
    "caption_source": Style("inter", 24, GREY, line_height=1.45),
    "name":           Style("inter-medium", 42, WHITE, line_height=1.25),
    "role":           Style("inter", 28, GREY, line_height=1.4),
    "number_label":   Style("inter", 32, GREY, line_height=1.35),
    "source":         Style("inter", 24, GREY, line_height=1.4),
    "attribution":    Style("inter", 28, GREY, line_height=1.4),
    "tag":            Style("inter-medium", 24, GREY, line_height=1.3),
    "chat":           Style("inter", 30, WHITE, line_height=1.35),
    "warning":        Style("inter", 34, WHITE, line_height=1.5),
    "panel_heading":  Style("inter-medium", 40, WHITE, line_height=1.35),
    "panel_body":     Style("inter", 32, WHITE, line_height=1.45),
    "panel_small":    Style("inter", 28, GREY, line_height=1.45),
    "notification":   Style("inter-medium", 32, WHITE, line_height=1.3),
    "explainer":      Style("inter-medium", 56, WHITE, line_height=1.3),
    "text":           Style("inter-medium", 40, WHITE, line_height=1.3),
    "pinyin":         Style("inter", 40, GREY, line_height=1.3),
    # data (IBM Plex Mono)
    "caption_kicker": Style("mono", 30, GREY, line_height=1.35),
    "mono_list":      Style("mono", 64, WHITE, line_height=1.2),
    # quotes (Source Serif 4 Italic)
    "quote":          Style("serif-italic", 60, WHITE, line_height=1.3),
    # Chinese (Noto Sans SC)
    "chinese":        Style("sc", 120, WHITE, line_height=1.2),
}

MODIFIERS = {
    "grey": lambda s: s.but(color=GREY),
    "white": lambda s: s.but(color=WHITE),
    "red": lambda s: s.but(color=RED),
    "mono": lambda s: s.but(font="mono"),
    "medium": lambda s: s.but(font="inter-medium"),
    "regular": lambda s: s.but(font="inter"),
    "count": lambda s: s,
}
MARKUP = re.compile(r"\{([a-z+]+):([^{}]*)\}")


def smarten(text: str) -> str:
    """Typographic quotes and apostrophes."""
    out = []
    for i, ch in enumerate(text):
        prev = text[i - 1] if i else " "
        opening = prev in " \t\n([{—–/" or prev in "“‘"
        if ch == '"':
            out.append("“" if opening else "”")
        elif ch == "'":
            out.append("‘" if opening else "’")
        else:
            out.append(ch)
    return "".join(out)


def markup(text, base: Style):
    """'Debt: {mono:$3,000}' -> runs. Modifiers: grey white red mono medium regular count (join with +).
    Returns list of (text, style) and the set of run indices marked {count:...}."""
    text = smarten(str(text))
    runs, counts, pos = [], set(), 0
    for m in MARKUP.finditer(text):
        if m.start() > pos:
            runs.append((text[pos:m.start()], base))
        st = base
        mods = m.group(1).split("+")
        for mod in mods:
            if mod not in MODIFIERS:
                raise ValueError(f"unknown text style '{mod}' in: {text}")
            st = MODIFIERS[mod](st)
        if "count" in mods:
            counts.add(len(runs))
        runs.append((m.group(2), st))
        pos = m.end()
    if pos < len(text):
        runs.append((text[pos:], base))
    return runs, counts


def plain(text) -> str:
    return MARKUP.sub(lambda m: m.group(2), str(text))


def count_words(*texts) -> int:
    n = 0
    for t in texts:
        if t:
            n += sum(1 for w in plain(t).split() if re.search(r"[0-9A-Za-zÀ-ɏ一-鿿]", w))
    return n


def style_of(name):
    if isinstance(name, Style):
        return name
    if name not in STYLES:
        raise ValueError(f"unknown style '{name}'. Known: {', '.join(sorted(STYLES))}")
    return STYLES[name]


# --------------------------------------------------------------------------- easing

def ease_out(p):
    p = min(max(p, 0.0), 1.0)
    return 1 - (1 - p) ** 3


def ease_in_out(p):
    p = min(max(p, 0.0), 1.0)
    return 0.5 - 0.5 * math.cos(math.pi * p)


# --------------------------------------------------------------------------- elements

class Element:
    """One animated piece of an overlay.

    motion: 'fade' (opacity only), 'fade_up' (opacity + drift up), 'stamp', 'none' (on at start).
    content: a fixed Layer, or a function frame -> (key, Layer) for animated content.
    end: frame where the element fades out early (crossfades, typing indicator).
    sfx: its own sound events [(frame, kind, variation)]; None = the sound for its label (sfx.py)."""

    def __init__(self, content, start=0, motion="fade_up", fade_in=12, drift=12, end=None,
                 end_fade=10, label="", sfx=None):
        self.content, self.sfx = content, sfx
        self.start, self.motion, self.fade_in, self.drift = int(start), motion, max(1, int(fade_in)), drift
        self.end, self.end_fade, self.label = (None if end is None else int(end)), max(1, int(end_fade)), label

    def state(self, f):
        if f < self.start:
            return None
        t = f - self.start
        op, dx, dy, sc = 1.0, 0.0, 0.0, 1.0
        if self.motion in ("fade", "fade_up"):
            e = ease_out(t / self.fade_in)
            op = e
            if self.motion == "fade_up":
                dy = self.drift * (1 - e)
        elif self.motion == "stamp":
            sc = 1.06 - 0.06 * ease_out(t / 5)
            dx = {5: 3.0, 6: -3.0}.get(t, 0.0)
        if self.end is not None and f >= self.end:
            q = (f - self.end + 1) / self.end_fade
            if q >= 1:
                return None
            op *= 1 - ease_in_out(q)
        return op, dx, dy, sc

    def layer(self, f):
        if callable(self.content):
            return self.content(f)
        return None, self.content


class Overlay:
    def __init__(self, entry, elements, in_frames, hold_frames, fade_out, fps):
        self.id = entry["id"]
        self.entry = entry
        self.elements = elements
        self.fps = fps
        self.in_frames, self.hold_frames, self.fade_out = int(in_frames), int(hold_frames), int(fade_out)
        self.out_start = self.in_frames + self.hold_frames
        self.duration = self.out_start + self.fade_out
        self.full_on = max(0, self.out_start - 1)

    def frame(self, f):
        """Returns (signature, premultiplied RGBA float32 frame). Equal signatures = identical frames."""
        g = 1.0
        if f >= self.out_start:
            g = 1 - ease_in_out((f - self.out_start + 1) / self.fade_out)
        states = []
        for el in self.elements:
            st = el.state(f)
            if st is None:
                continue
            op, dx, dy, sc = st
            op *= g
            if op <= 0.0005:
                continue
            key, layer = el.layer(f)
            states.append((el, op, dx, dy, sc, key, layer))
        sig = tuple((id(el), round(op, 4), round(dx, 3), round(dy, 3), round(sc, 4), key)
                    for el, op, dx, dy, sc, key, _ in states)
        return sig, states

    def compose(self, states):
        dst = np.zeros((H, W, 4), np.float32)
        for el, op, dx, dy, sc, key, layer in states:
            composite(dst, layer, dx, dy, op, sc)
        return dst

    def render(self, f):
        return self.compose(self.frame(f)[1])


# --------------------------------------------------------------------------- helpers

class Ctx:
    """Timing settings for one entry (entry values override the defaults block)."""

    def __init__(self, entry):
        self.e = entry
        self.fps = int(entry.get("fps", 24))

    def __getitem__(self, k):
        return self.e[k]

    def get(self, k, d=None):
        return self.e.get(k, d)

    def fr(self, seconds) -> int:
        return int(round(float(seconds) * self.fps))

    def reading(self, *texts) -> float:
        """Reading time in seconds: max(min_hold, words / words_per_second)."""
        return max(float(self.e["min_hold"]), count_words(*texts) / float(self.e["words_per_second"]))

    def hold_frames(self, in_frames, *texts):
        if "duration" in self.e:
            return max(1, self.fr(self.e["duration"]) - in_frames - int(self.e["fade_out"]))
        if "hold" in self.e:
            return self.fr(self.e["hold"])
        return self.fr(self.reading(*texts))


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def layer_of(draw, shadow=True):
    c = Canvas()
    draw(c)
    return c.to_layer(shadow)


def lines_layer(placed, shadow=True):
    """placed: list of (Line, x, baseline)."""
    def draw(c):
        for line, x, base in placed:
            c.text(line, x, base)
    return layer_of(draw, shadow)


def stack_boxes(lines, top, gaps=None):
    """Line boxes stacked from `top`. Returns baselines and total height."""
    gaps = gaps or [0] * len(lines)
    y, bases = top, []
    for line, gap in zip(lines, gaps):
        y += gap
        bases.append(y + line.baseline_in_box())
        y += line.height
    return bases, y - top


def corner_tags(ctx, elements):
    """Top-left meta tags ('Illustration', '(alleged)' ...): Inter Medium 24 grey with a red dot."""
    y = SAFE_T
    for text in as_list(ctx.get("tag")):
        runs, _ = markup(text, STYLES["tag"])
        line = layout_line(runs)
        base = y + line.baseline_in_box()
        dot_r = 4.0
        cap = get_font("inter-medium").cap * STYLES["tag"].size

        def draw(c, line=line, base=base, cap=cap):
            c.circle(SAFE_L + dot_r, base - cap / 2, dot_r, RED)
            c.text(line, SAFE_L + 2 * dot_r + 10, base)
        elements.append(Element(layer_of(draw), 0, "fade", ctx["fade_in"], label="tag"))
        y += line.height + 4


def rule_element(x, y, width, start, frames, height=2.0, color=RED, align="left"):
    """A red rule that draws left to right over `frames` frames."""
    cache = {}

    def content(f):
        p = ease_out((f - start) / max(1, frames))
        key = round(p, 4)
        if key not in cache:
            w = width * p
            x0 = x if align == "left" else x + (width - w) / 2
            cache[key] = layer_of(lambda c: c.rrect(x0, y, x0 + w, y + height, 0, color), shadow=False)
        return key, cache[key]
    return Element(content, start, "none", label="rule")


def finish(ctx, elements, in_frames, *texts):
    hold = ctx.hold_frames(in_frames, *texts)
    return Overlay(ctx.e, elements, in_frames, hold, ctx["fade_out"], ctx.fps)


# --------------------------------------------------------------------------- numbers

NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")


def parse_number(text):
    m = NUM_RE.search(text)
    if not m:
        return None
    core = m.group(0)
    decimals = len(core.split(".")[1]) if "." in core else 0
    return {
        "prefix": text[:m.start()], "suffix": text[m.end():], "value": float(core.replace(",", "")),
        "decimals": decimals, "commas": "," in core,
    }


def format_number(v, decimals, commas):
    s = f"{v:,.{decimals}f}" if commas else f"{v:.{decimals}f}"
    return s


def number_runs(prefix, core, suffix, color):
    """Symbols stay at full size; chunks with words (BTC, billion, months, / day, at least) are units."""
    main, unit = STYLES["number"].but(color=color), STYLES["number_unit"].but(color=color)
    runs = []
    if prefix:
        runs.append((prefix, unit if re.search(r"[A-Za-z]", prefix) else main))
    runs.append((core, main))
    if suffix:
        runs.append((suffix, unit if re.search(r"[A-Za-z]", suffix) else main))
    return runs


# --------------------------------------------------------------------------- templates

def typewriter_element(ctx, placed, label):
    """Types the placed (Line, x, baseline) lines out in order at type_cps with a red cursor that
    blinks and disappears cursor_linger seconds after the last character. Returns (element, frames)."""
    counts = [len(ln.text) for ln, _, _ in placed]
    total = sum(counts)
    cps = float(ctx["type_cps"])
    type_frames = int(math.ceil(total / cps * ctx.fps))
    linger = ctx.fr(ctx["cursor_linger"])
    blink = max(1, ctx.fr(1 / 3))
    cache = {}

    def content(f):
        n = min(total, int(f * cps / ctx.fps) + 1)
        e = f - type_frames
        cursor = e < 0 or (e < linger and (e // blink) % 2 == 0)
        key = (n, cursor)
        if key not in cache:
            def draw(c):
                left, end = n, None
                for (ln, x, b), cnt in zip(placed, counts):
                    if left <= 0:
                        break
                    k = min(left, cnt)
                    c.text(ln, x, b, upto=k)
                    end = (x + ln.caret(k), b, ln.cap)
                    left -= cnt
                if cursor and end:
                    cx, cy, cap = end
                    c.rrect(cx + 4, cy - cap * 1.15, cx + 7, cy + cap * 0.2, 0, RED)
            cache[key] = layer_of(draw)
        return key, cache[key]
    keys = sfx.typing_events([ln.text for ln, _, _ in placed], 0, cps, ctx.fps)
    return Element(content, 0, "none", label=label, sfx=keys), type_frames


def t_caption(ctx):
    """Caption: optional mono kicker (date) / Inter Medium line(s) / small source.
    `position: lower-left` (default) or `top-right` (right-aligned, for dates and places).
    `typewriter: true` types it in (type_cps, red cursor) instead of fading in."""
    els = []
    corner_tags(ctx, els)
    lines, gaps = [], []
    if ctx.get("kicker"):
        lines.append(layout_line(markup(ctx["kicker"], STYLES["caption_kicker"])[0]))
        gaps.append(0)
    for i, t in enumerate(as_list(ctx.get("text"))):
        for j, ln in enumerate(wrap(markup(t, STYLES["caption_text"])[0], ctx.get("max_width", 1200))):
            lines.append(ln)
            gaps.append(4 if lines and j == 0 and len(lines) > 1 else 0)
    if ctx.get("source"):
        lines.append(layout_line(markup(ctx["source"], STYLES["caption_source"])[0]))
        gaps.append(6)
    total = stack_boxes(lines, 0, gaps)[1]
    position = ctx.get("position", "lower-left")
    if position == "top-right":
        bases, _ = stack_boxes(lines, SAFE_T, gaps)
        placed = [(ln, SAFE_R - ln.width, b) for ln, b in zip(lines, bases)]
    elif position == "lower-left":
        bases, _ = stack_boxes(lines, SAFE_B - total, gaps)
        placed = [(ln, SAFE_L, b) for ln, b in zip(lines, bases)]
    else:
        raise ValueError(f"{ctx.e['id']}: caption position must be lower-left or top-right, not {position!r}")
    if ctx.get("typewriter"):
        el, in_frames = typewriter_element(ctx, placed, "caption")
    else:
        el, in_frames = Element(lines_layer(placed), 0, "fade", ctx["fade_in"], label="caption"), ctx["fade_in"]
    els.append(el)
    return finish(ctx, els, in_frames, ctx.get("kicker"), *as_list(ctx.get("text")), ctx.get("source"))


def t_tag(ctx):
    """Only the top-left tag(s). `text` is used as the tag."""
    ctx.e.setdefault("tag", ctx.get("text"))
    els = []
    corner_tags(ctx, els)
    return finish(ctx, els, ctx["fade_in"], *as_list(ctx.get("tag")))


def t_name_tag(ctx):
    els = []
    corner_tags(ctx, els)
    name = layout_line(markup(ctx["name"], STYLES["name"])[0])
    lines, gaps = [name], [0]
    if ctx.get("role"):
        lines.append(layout_line(markup(ctx["role"], STYLES["role"])[0]))
        gaps.append(2)
    total = stack_boxes(lines, 0, gaps)[1]
    bases, _ = stack_boxes(lines, SAFE_B - total, gaps)
    els.append(Element(lines_layer([(ln, SAFE_L, b) for ln, b in zip(lines, bases)]), 0, "fade_up",
                       ctx["fade_in"], ctx["drift"], label="name"))
    return finish(ctx, els, ctx["fade_in"], ctx["name"], ctx.get("role"))


def t_title(ctx):
    """Title card: Barlow Condensed 150, centred, one red rule under it."""
    els = []
    corner_tags(ctx, els)
    st = STYLES["title"]
    lines = wrap(markup(ctx["text"], st)[0], SAFE_R - SAFE_L)
    cap = lines[0].cap
    step = st.size * st.line_height
    gap_rule = 46
    block = cap + step * (len(lines) - 1) + gap_rule + 2
    top = CY - block / 2
    bases = [top + cap + i * step for i in range(len(lines))]
    els.append(Element(lines_layer([(ln, CX - ln.width / 2, b) for ln, b in zip(lines, bases)]), 0,
                       "fade_up", ctx["fade_in"], ctx["drift"], label="title"))
    rf = int(ctx["rule_frames"])
    els.append(rule_element(CX - 60, bases[-1] + gap_rule, 120, 6, rf))
    return finish(ctx, els, max(ctx["fade_in"], 6 + rf), ctx["text"])


def t_chapter(ctx):
    """Chapter card: rule draws, then the title fades up, then the small CHAPTER n line."""
    els = []
    corner_tags(ctx, els)
    kick = layout_line(markup(ctx["kicker"], STYLES["chapter_kicker"])[0])
    title = layout_line(markup(ctx["title"], STYLES["chapter_title"])[0])
    gap1, gap2 = 26, 40
    block = kick.cap + gap1 + 2 + gap2 + title.cap
    top = CY - block / 2
    kb = top + kick.cap
    ry = kb + gap1
    tb = ry + 2 + gap2 + title.cap
    rf, fi = int(ctx["rule_frames"]), int(ctx["fade_in"])
    els.append(rule_element(CX - 60, ry, 120, 0, rf))
    els.append(Element(lines_layer([(title, CX - title.width / 2, tb)]), rf, "fade_up", fi, ctx["drift"],
                       label="title"))
    els.append(Element(lines_layer([(kick, CX - kick.width / 2, kb)]), rf + fi, "fade_up", fi, ctx["drift"],
                       label="kicker"))
    return finish(ctx, els, rf + 2 * fi, ctx["kicker"], ctx["title"])


def t_big_number(ctx):
    """One or more big numbers that count up, each with a grey label underneath."""
    els = []
    corner_tags(ctx, els)
    items = ctx.get("numbers") or [{"value": ctx["value"], "label": ctx.get("label"), "color": ctx.get("color")}]
    n = len(items)
    col_w = {1: 1300, 2: 760, 3: 470}.get(n, (SAFE_R - SAFE_L) / n)
    gap_cols = 40
    centers = [CX + (i - (n - 1) / 2) * (col_w + gap_cols) for i in range(n)]
    lab_st = STYLES["number_label"]
    labels = [wrap(markup(it["label"], lab_st)[0], col_w - 40) if it.get("label") else [] for it in items]
    num_cap = get_font("barlow-bold").cap * STYLES["number"].size
    gap_label = 48
    lab_h = max((sum(ln.height for ln in ls) for ls in labels), default=0)
    src = layout_line(markup(ctx["source"], STYLES["source"])[0]) if ctx.get("source") else None
    block = num_cap + (gap_label + lab_h if lab_h else 0) + (44 + src.height if src else 0)
    top = CY - block / 2
    base = top + num_cap
    stagger = ctx.fr(ctx.get("stagger", ctx["list_stagger"]))
    count_f = max(1, ctx.fr(ctx["count_duration"]))
    fi = int(ctx["fade_in"])
    for i, it in enumerate(items):
        color = RED if str(it.get("color", "")).lower() == "red" else WHITE
        p = parse_number(smarten(str(it["value"])))
        start = i * stagger
        if p is None:
            line = layout_line(number_runs("", smarten(str(it["value"])), "", color))
            els.append(Element(lines_layer([(line, centers[i] - line.width / 2, base)]), start, "fade_up", fi,
                               ctx["drift"], label="number"))
        else:
            final = layout_line(number_runs(p["prefix"], format_number(p["value"], p["decimals"], p["commas"]),
                                            p["suffix"], color))
            right = centers[i] + final.width / 2
            cache = {}

            def content(f, p=p, start=start, right=right, color=color, cache=cache):
                q = ease_out((f - start) / count_f)
                s = format_number(p["value"] * q, p["decimals"], p["commas"])
                if s not in cache:
                    line = layout_line(number_runs(p["prefix"], s, p["suffix"], color))
                    cache[s] = lines_layer([(line, right - line.width, base)])
                return s, cache[s]
            els.append(Element(content, start, "fade_up", fi, ctx["drift"], label="number",
                               sfx=[(start, "tick", i)] + sfx.count_events(start, count_f)))
        if labels[i]:
            bases, _ = stack_boxes(labels[i], base + gap_label)
            els.append(Element(lines_layer([(ln, centers[i] - ln.width / 2, b) for ln, b in zip(labels[i], bases)]),
                               start, "fade_up", fi, ctx["drift"], label="label"))
    last = (n - 1) * stagger
    if src:
        sb = top + block - src.height + src.baseline_in_box()
        els.append(Element(lines_layer([(src, CX - src.width / 2, sb)]), last, "fade", fi, label="source"))
    in_frames = last + max(count_f, fi)
    texts = [str(it["value"]) for it in items] + [it.get("label") for it in items] + [ctx.get("source")]
    return finish(ctx, els, in_frames, *texts)


def t_quote(ctx):
    """Typewriter quote (~22 chars/s) with a red cursor, then the attribution."""
    els = []
    corner_tags(ctx, els)
    st = STYLES["quote"]
    text = smarten(str(ctx["text"]).strip().strip('"“”'))
    text = "“" + text + "”"
    lines = wrap([(text, st)], ctx.get("max_width", 1300))
    att = None
    if ctx.get("attribution"):
        a = smarten(str(ctx["attribution"]))
        if not a.startswith("—"):
            a = "— " + a
        att = wrap([(a, STYLES["attribution"])], 1300)
    gap_att = 34
    qh = sum(ln.height for ln in lines)
    ah = sum(ln.height for ln in att) if att else 0
    block = qh + (gap_att + ah if att else 0)
    top = CY - block / 2
    bases, _ = stack_boxes(lines, top)
    xs = [CX - ln.width / 2 for ln in lines]
    counts = [len(ln.text) for ln in lines]
    total = sum(counts)
    cps = float(ctx["type_cps"])
    type_frames = int(math.ceil(total / cps * ctx.fps))
    linger = ctx.fr(ctx["cursor_linger"])
    blink = max(1, ctx.fr(1 / 3))
    cap = get_font("serif-italic").cap * st.size
    cache = {}

    def content(f):
        t = f
        n = min(total, int(t * cps / ctx.fps) + 1)
        if t >= type_frames:
            e = t - type_frames
            cursor = e < linger and (e // blink) % 2 == 0
        else:
            cursor = True
        key = (n, cursor)
        if key not in cache:
            def draw(c):
                left = n
                cx = cy = None
                for ln, x, b, cnt in zip(lines, xs, bases, counts):
                    if left <= 0:
                        break
                    k = min(left, cnt)
                    c.text(ln, x, b, upto=k)
                    cx, cy = x + ln.caret(k), b
                    left -= cnt
                if cursor and cx is not None:
                    c.rrect(cx + 4, cy - cap - 6, cx + 7, cy + 8, 0, RED)
            cache[key] = layer_of(draw)
        return key, cache[key]
    els.append(Element(content, 0, "none", label="quote",
                       sfx=sfx.typing_events([ln.text for ln in lines], 0, cps, ctx.fps)))
    in_frames = type_frames
    if att:
        abases, _ = stack_boxes(att, top + qh + gap_att)
        els.append(Element(lines_layer([(ln, CX - ln.width / 2, b) for ln, b in zip(att, abases)]), type_frames,
                           "fade_up", ctx["fade_in"], ctx["drift"], label="attribution"))
        in_frames = type_frames + int(ctx["fade_in"])
    hold = ctx.hold_frames(in_frames, ctx["text"], ctx.get("attribution"))
    hold = max(hold, linger - (in_frames - type_frames))
    return Overlay(ctx.e, els, in_frames, hold, ctx["fade_out"], ctx.fps)


def t_stamp(ctx):
    """Stamp words stacked in the centre; each lands with scale 1.06 -> 1.00 and a 2-frame shake."""
    els = []
    corner_tags(ctx, els)
    words = ctx.get("words") or [{"text": ctx["text"], "color": ctx.get("color")}]
    st = STYLES["stamp"]
    lines = [layout_line([(smarten(str(w["text"])), st.but(color=RED if str(w.get("color", "")).lower() == "red"
                                                          else WHITE))]) for w in words]
    cap = lines[0].cap
    step = st.size * st.line_height
    block = cap + step * (len(lines) - 1)
    top = CY - block / 2
    stagger = ctx.fr(ctx.get("stagger", ctx["stamp_stagger"]))
    for i, ln in enumerate(lines):
        b = top + cap + i * step
        els.append(Element(lines_layer([(ln, CX - ln.width / 2, b)]), i * stagger, "stamp", label="stamp"))
    return finish(ctx, els, (len(lines) - 1) * stagger + 7, *[w["text"] for w in words])


def t_list(ctx):
    """Items that appear one after another. layout: row (centred, with · separators) or column (lower-left)."""
    els = []
    corner_tags(ctx, els)
    items = [str(i) for i in ctx["items"]]
    stagger = ctx.fr(ctx.get("stagger", ctx["list_stagger"]))
    fi = int(ctx["fade_in"])
    if ctx.get("layout", "row") == "row":
        st = style_of(ctx.get("style", "display"))
        runs = []
        for i, it in enumerate(items):
            if i:
                runs.append(("  ·  ", st.but(color=GREY)))
            r, _ = markup(it, st)
            runs.extend(r)
        line = layout_line(runs)
        # map each item to its runs (separator joins the item after it)
        groups, ri = [], 0
        for i, it in enumerate(items):
            g = set()
            if i:
                g.add(ri)
                ri += 1
            n = len(markup(it, st)[0])
            g.update(range(ri, ri + n))
            ri += n
            groups.append(g)
        x = CX - line.width / 2
        base = CY + line.cap / 2
        for i, g in enumerate(groups):
            lay = layer_of(lambda c, g=g: c.text(line, x, base, runs=g))
            els.append(Element(lay, i * stagger, "fade_up", fi, ctx["drift"], label="item"))
    else:
        st = style_of(ctx.get("style", "caption_text"))
        lines = [layout_line(markup(it, st)[0]) for it in items]
        gaps = [0] + [8] * (len(lines) - 1)
        total = stack_boxes(lines, 0, gaps)[1]
        bases, _ = stack_boxes(lines, SAFE_B - total, gaps)
        for i, (ln, b) in enumerate(zip(lines, bases)):
            els.append(Element(lines_layer([(ln, SAFE_L, b)]), i * stagger, ctx.get("motion", "fade"), fi,
                               ctx["drift"], label="item"))
    return finish(ctx, els, (len(items) - 1) * stagger + fi, *items)


def _centered_block(parts_lines, center_y):
    lines = [ln for ln, _ in parts_lines]
    gaps = [g for _, g in parts_lines]
    total = stack_boxes(lines, 0, gaps)[1]
    bases, _ = stack_boxes(lines, center_y - total / 2, gaps)
    return [(ln, CX - ln.width / 2, b) for ln, b in zip(lines, bases)]


def _style_lines(spec_lines, default_style, max_width=1500):
    out = []
    for i, item in enumerate(as_list(spec_lines)):
        if isinstance(item, dict):
            st, text, gap = style_of(item.get("style", default_style)), item["text"], item.get("gap", 0)
        else:
            st, text, gap = style_of(default_style), item, 0
        for j, ln in enumerate(wrap(markup(text, st)[0], max_width)):
            out.append((ln, gap if j == 0 else 0))
    return out


def t_crossfade(ctx):
    """First part appears, holds (crossfade_hold), then cross-fades to the next part."""
    els = []
    corner_tags(ctx, els)
    parts = ctx["parts"]
    fi = int(ctx["fade_in"])
    xf = int(ctx["crossfade_frames"])
    hold_first = ctx.fr(ctx["crossfade_hold"])
    t = 0
    for i, part in enumerate(parts):
        placed = _centered_block(_style_lines(part, "display_120"), CY)
        last = i == len(parts) - 1
        motion = "fade_up" if i == 0 else "fade"
        start = t
        end = None if last else start + (fi if i == 0 else xf) + hold_first
        els.append(Element(lines_layer(placed), start, motion, fi if i == 0 else xf, ctx["drift"], end=end,
                           end_fade=xf, label=f"part{i + 1}", sfx=None if i == 0 else [(start, "swipe", i)]))
        if not last:
            t = end
    in_frames = t + xf
    last_texts = [l["text"] if isinstance(l, dict) else l for l in as_list(parts[-1])]
    return finish(ctx, els, in_frames, *last_texts)


def _bubble_layer(lines, x0, y0, w, h, color, pad_x, pad_y):
    def draw(c):
        c.rrect(x0, y0, x0 + w, y0 + h, RADIUS, color)
        y = y0 + pad_y
        for ln in lines:
            c.text(ln, x0 + pad_x, y + ln.baseline_in_box())
            y += ln.height
    return layer_of(draw)


def t_chat(ctx):
    """Generic phone-chat bubbles with a three-dot typing indicator before incoming messages."""
    els = []
    corner_tags(ctx, els)
    st = STYLES["chat"]
    pad_x, pad_y, max_text = 24, 14, 520
    col_w = 700
    pos = ctx.get("position", "right")
    col_l = {"right": SAFE_R - col_w, "center": CX - col_w / 2, "left": SAFE_L}[pos]
    col_r = col_l + col_w
    msgs = []
    for m in ctx["messages"]:
        incoming = str(m.get("from", "in")).lower().startswith("in")
        lines = wrap(markup(m["text"], st)[0], max_text, balanced=False)
        w = max(ln.width for ln in lines) + 2 * pad_x
        h = sum(ln.height for ln in lines) + 2 * pad_y
        msgs.append(dict(m=m, incoming=incoming, lines=lines, w=w, h=h))
    # vertical layout (final state), centred in frame
    gaps, prev = [], None
    for mm in msgs:
        gaps.append(0 if prev is None else (10 if prev == mm["incoming"] else 20))
        prev = mm["incoming"]
    total = sum(mm["h"] for mm in msgs) + sum(gaps)
    y = max(SAFE_T + 40, CY - total / 2)
    for mm, g in zip(msgs, gaps):
        y += g
        mm["y"] = y
        mm["x"] = col_l if mm["incoming"] else col_r - mm["w"]
        y += mm["h"]
    # timing
    fi = int(ctx["fade_in"])
    t = 0
    for i, mm in enumerate(msgs):
        m = mm["m"]
        if i:
            delay = m.get("delay")
            t += ctx.fr(delay) if delay is not None else ctx.fr(max(1.0, count_words(msgs[i - 1]["m"]["text"])
                                                                     / float(ctx["words_per_second"])))
        typing = m.get("typing", ctx["typing"] if mm["incoming"] else 0)
        typing_f = ctx.fr(typing or 0)
        if typing_f:
            els.append(_typing_element(mm["x"], mm["y"], t, typing_f, ctx.fps))
        t += typing_f
        lay = _bubble_layer(mm["lines"], mm["x"], mm["y"], mm["w"], mm["h"],
                            BUBBLE_IN if mm["incoming"] else BUBBLE_OUT, pad_x, pad_y)
        els.append(Element(lay, t, "fade_up", fi, ctx["drift"], label="bubble",
                           sfx=[(t, "pop_in" if mm["incoming"] else "pop_out", i)]))
    in_frames = t + fi
    return finish(ctx, els, in_frames, msgs[-1]["m"]["text"])


def _typing_element(x, y, start, frames, fps):
    w, h = 96, 68
    period = int(round(0.9 * fps))
    cache = {}

    def content(f):
        ph = (f - start) % period
        if ph not in cache:
            def draw(c):
                c.rrect(x, y, x + w, y + h, RADIUS, BUBBLE_IN)
                for i in range(3):
                    a = 0.35 + 0.65 * (0.5 + 0.5 * math.cos(2 * math.pi * (ph / period - i * 0.18)))
                    c.circle(x + 30 + i * 18, y + h / 2, 5, GREY, a)
            cache[ph] = layer_of(draw)
        return ph, cache[ph]
    return Element(content, start, "fade", 6, end=start + frames, end_fade=3, label="typing")


def _panel_dims(lines, pad_x, pad_y, width=None):
    cw = max(ln.width for ln, _ in lines)
    w = width or cw + 2 * pad_x
    h = sum(ln.height + g for ln, g in lines) + 2 * pad_y
    return w, h


def t_notification(ctx):
    """Stacked app-notification panels, one after another; optional red underline + label."""
    els = []
    corner_tags(ctx, els)
    st = STYLES["notification"]
    pad_x, pad_y, gap = 30, 22, 14
    items = [layout_line(markup(t, st)[0]) for t in ctx["items"]]
    w = max(max(ln.width for ln in items) + 2 * pad_x, ctx.get("width", 640))
    h = items[0].height + 2 * pad_y
    under = bool(ctx.get("underline"))
    label = layout_line(markup(ctx["label"], STYLES["hook"])[0]) if ctx.get("label") else None
    block = len(items) * h + (len(items) - 1) * gap + ((20 + 2) if under else 0) + ((34 + label.cap) if label else 0)
    top = CY - block / 2
    x0 = CX - w / 2
    fi = int(ctx["fade_in"])
    t = 0
    for i, ln in enumerate(items):
        if i:
            d = ctx.get("stagger")
            t += ctx.fr(d) if d is not None else ctx.fr(max(1.0, count_words(ctx["items"][i - 1])
                                                            / float(ctx["words_per_second"])))
        y0 = top + i * (h + gap)

        def draw(c, ln=ln, y0=y0):
            c.rrect(x0, y0, x0 + w, y0 + h, RADIUS, BLACK, PANEL_ALPHA)
            c.text(ln, x0 + pad_x, y0 + pad_y + ln.baseline_in_box())
        els.append(Element(layer_of(draw, shadow=False), t, "fade_up", fi, ctx["drift"], label="panel",
                           sfx=[(t, "notify", i)]))
    in_frames = t + fi
    y = top + len(items) * h + (len(items) - 1) * gap
    if under:
        ua = ctx.get("underline_at")
        us = ctx.fr(ua) if ua is not None else t + ctx.fr(ctx.reading(ctx["items"][-1]) * 0.5)
        rf = int(ctx["rule_frames"])
        els.append(rule_element(x0, y + 20, w, us, rf))
        in_frames = us + rf
        y += 22
        if label:
            lb = y + 34 + label.cap
            els.append(Element(lines_layer([(label, CX - label.width / 2, lb)]), us + rf, "fade_up", fi,
                               ctx["drift"], label="label"))
            in_frames = us + rf + fi
    return finish(ctx, els, in_frames, ctx["items"][-1], ctx.get("label"))


def t_panel(ctx):
    """A 60 % black panel with lines of text. Lines may appear one by one (stagger) and one run
    may count up: mark it {count:...} (combine e.g. {mono+count:$4,500}) and set count_from."""
    els = []
    corner_tags(ctx, els)
    align = ctx.get("align", "left")
    pad_x, pad_y = ctx.get("pad_x", 40), ctx.get("pad_y", 32)
    max_text = ctx.get("max_width", 1200) - 2 * pad_x
    rows = []  # (Line, gap, spec)
    for item in as_list(ctx["lines"]):
        spec = item if isinstance(item, dict) else {"text": item}
        st = style_of(spec.get("style", ctx.get("style", "panel_body")))
        runs, counts = markup(spec["text"], st)
        wrapped = wrap(runs, max_text) if not counts else [layout_line(runs)]
        for j, ln in enumerate(wrapped):
            rows.append((ln, spec.get("gap", 0) if j == 0 else 0, spec if j == 0 else {}, runs, counts))
    w, h = _panel_dims([(r[0], r[1]) for r in rows], pad_x, pad_y, ctx.get("width"))
    pos = ctx.get("position", "center")
    top = {"center": CY - h / 2, "lower": SAFE_B - h, "upper": SAFE_T + 60}[pos]
    x0 = CX - w / 2
    lines = [r[0] for r in rows]
    bases, _ = stack_boxes(lines, top + pad_y, [r[1] for r in rows])
    xs = [(x0 + pad_x) if align == "left" else CX - ln.width / 2 for ln in lines]
    fi = int(ctx["fade_in"])
    st_raw = ctx.get("stagger")
    stagger = ctx.fr(st_raw) if st_raw else 0
    count_f = max(1, ctx.fr(ctx["count_duration"]))
    in_frames = fi
    if not stagger:
        bg = layer_of(lambda c: c.rrect(x0, top, x0 + w, top + h, RADIUS, BLACK, PANEL_ALPHA), shadow=False)
        els.append(Element(bg, 0, "fade_up", fi, ctx["drift"], label="panel"))
    else:
        bg = layer_of(lambda c: c.rrect(x0, top, x0 + w, top + h, RADIUS, BLACK, PANEL_ALPHA), shadow=False)
        els.append(Element(bg, 0, "fade", fi, label="panel"))
    for i, (row, x, b) in enumerate(zip(rows, xs, bases)):
        ln, _, spec, runs, counts = row
        start = i * stagger
        motion = "fade_up" if stagger else "fade_up"
        if counts:
            ci = next(iter(counts))
            p = parse_number(runs[ci][0])
            frm = float(str(spec.get("count_from", ctx.get("count_from", 0))).replace(",", ""))
            cs = start + ctx.fr(spec.get("count_at", ctx.get("count_at", 0.6)))
            cache = {}

            def content(f, ln=ln, x=x, b=b, runs=runs, ci=ci, p=p, frm=frm, cs=cs, cache=cache):
                q = ease_out((f - cs) / count_f)
                s = p["prefix"] + format_number(frm + (p["value"] - frm) * q, p["decimals"], p["commas"]) + p["suffix"]
                if s not in cache:
                    rr = list(runs)
                    rr[ci] = (s, runs[ci][1])
                    line = layout_line(rr)
                    cache[s] = lines_layer([(line, x, b)], shadow=False)
                return s, cache[s]
            els.append(Element(content, start, motion, fi, ctx["drift"], label="count",
                               sfx=[(start, "tick", i)] + sfx.count_events(cs, count_f)))
            in_frames = max(in_frames, cs + count_f)
        else:
            els.append(Element(lines_layer([(ln, x, b)], shadow=False), start, motion, fi, ctx["drift"],
                               label="line"))
        in_frames = max(in_frames, start + fi)
    texts = [(i["text"] if isinstance(i, dict) else i) for i in as_list(ctx["lines"])]
    return finish(ctx, els, in_frames, *texts)


def t_text(ctx):
    """Centred line(s) of text, e.g. an end card or an explainer. Optional red rule under it."""
    els = []
    corner_tags(ctx, els)
    rows = _style_lines(ctx.get("lines") or ctx["text"], ctx.get("style", "text"), ctx.get("max_width", 1500))
    lines = [ln for ln, _ in rows]
    gaps = [g for _, g in rows]
    rule = bool(ctx.get("rule"))
    th = stack_boxes(lines, 0, gaps)[1]
    block = th + (26 + 2 if rule else 0)
    pos = ctx.get("position", "center")
    top = {"center": CY - block / 2, "lower": 940 - block, "upper": SAFE_T + 60}[pos]
    bases, _ = stack_boxes(lines, top, gaps)
    fi = int(ctx["fade_in"])
    els.append(Element(lines_layer([(ln, CX - ln.width / 2, b) for ln, b in zip(lines, bases)]), 0, "fade_up", fi,
                       ctx["drift"], label="text"))
    in_frames = fi
    if rule:
        rf = int(ctx["rule_frames"])
        els.append(rule_element(CX - 60, top + th + 26, 120, fi, rf))
        in_frames = fi + rf
    texts = [(i["text"] if isinstance(i, dict) else i) for i in as_list(ctx.get("lines") or ctx["text"])]
    return finish(ctx, els, in_frames, *texts)


def t_explainer(ctx):
    ctx.e.setdefault("style", "explainer")
    ctx.e.setdefault("position", "lower")
    ctx.e.setdefault("rule", True)
    return t_text(ctx)


TEMPLATES = {
    "caption": t_caption,
    "tag": t_tag,
    "name_tag": t_name_tag,
    "title": t_title,
    "chapter": t_chapter,
    "big_number": t_big_number,
    "quote": t_quote,
    "stamp": t_stamp,
    "list": t_list,
    "crossfade": t_crossfade,
    "chat": t_chat,
    "notification": t_notification,
    "panel": t_panel,
    "text": t_text,
    "explainer": t_explainer,
}


def build(entry) -> Overlay:
    tpl = entry.get("template")
    if tpl not in TEMPLATES:
        raise ValueError(f"{entry.get('id')}: unknown template '{tpl}'. Known: {', '.join(TEMPLATES)}")
    return TEMPLATES[tpl](Ctx(entry))
