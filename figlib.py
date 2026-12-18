# -*- coding: utf-8 -*-
"""Figure builder for the 대치명인 네이버 SEO·AEO·GEO 지침서.
Real captures get numbered hotspot boxes; logged-in admin screens get clean wireframe schematics.
Every figure = header band + image area + legend band, so the image explains itself.
"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_R = "/workspace/.local/share/fonts/Pretendard-Medium.otf"
FONT_SB = "/workspace/.local/share/fonts/Pretendard-SemiBold.otf"
FONT_B = "/workspace/.local/share/fonts/Pretendard-Bold.otf"
FONT_XB = "/workspace/.local/share/fonts/Pretendard-ExtraBold.otf"

INK = (28, 30, 38)
INK2 = (78, 84, 96)
MUTED = (128, 136, 150)
LINE = (222, 226, 232)
PAPER = (255, 255, 255)
CREAM = (252, 250, 246)
RED = (219, 68, 55)
BLUE = (32, 104, 196)
GREEN = (3, 178, 108)
TEAL = (0, 122, 112)


def F(size, weight="r"):
    path = {"r": FONT_R, "sb": FONT_SB, "b": FONT_B, "xb": FONT_XB}[weight]
    return ImageFont.truetype(path, size)


def text(d, xy, s, size=20, weight="r", fill=INK, anchor="la", spacing=6):
    f = F(size, weight)
    d.multiline_text(xy, s, font=f, fill=fill, anchor=anchor, spacing=spacing)


def tw(d, s, size=20, weight="r"):
    return d.textlength(s, font=F(size, weight))


def rr(d, box, r=10, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


CUR = None


def set_img(im):
    global CUR
    CUR = im
    return im


def load(path, crop=None, width=1500):
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(crop)
    w, h = im.size
    if width and w != width:
        im = im.resize((width, round(h * width / w)), Image.LANCZOS)
    return set_img(im)


def mock_canvas(w, h, bg=(243, 244, 246)):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)


def chrome(d, w, title="", url="", h=44, active=True):
    """browser-ish top bar"""
    d.rectangle([0, 0, w, h], fill=(232, 234, 238))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14 + i * 20, h // 2 - 6, 26 + i * 20, h // 2 + 6], fill=c)
    rr(d, (86, 8, w - 120, h - 8), r=8, fill=(255, 255, 255), outline=(216, 220, 226), width=1)
    if url:
        text(d, (100, h // 2), url, 15, "r", (110, 116, 128), anchor="lm")


def panel(d, box, fill=PAPER, outline=LINE, r=12):
    rr(d, box, r=r, fill=fill, outline=outline, width=2)


def label_pill(d, xy, s, size=15, fg=(255, 255, 255), bg=(90, 98, 112), padx=10, pady=5):
    f = F(size, "sb")
    wtxt = d.textlength(s, font=f)
    x, y = xy
    rr(d, (x, y, x + wtxt + padx * 2, y + size + pady * 2), r=6, fill=bg)
    d.text((x + padx, y + pady - 1), s, font=f, fill=fg)
    return x + wtxt + padx * 2


def badge(d, xy, n, color=RED, r=16, size=19):
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=3)
    d.text((x, y - 1), str(n), font=F(size, "xb"), fill=(255, 255, 255), anchor="mm")


def mark(d, box, n=None, color=RED, label=None, label_side="right", r=15, badge_xy=None):
    """highlight box + numbered badge (default: centred on the box's top-left corner)."""
    x0, y0, x1, y1 = box
    base = CUR if CUR is not None else d.im
    ov = Image.new("RGBA", base.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rounded_rectangle(box, radius=8, fill=color + (18,), outline=color + (255,), width=3)
    base.paste(Image.alpha_composite(base.convert("RGBA"), ov).convert("RGB"), (0, 0))
    if n is not None:
        if badge_xy:
            bx, by = badge_xy
        elif label_side == "right":
            bx, by = x0 - 2, y0 - 2
        else:
            bx, by = x1 + 2, y0 - 2
        badge(d, (bx, by), n, color, r=r, size=18 if r >= 15 else 16)
    if label:
        f = F(16, "sb")
        wl = d.textlength(label, font=f)
        if label_side == "right":
            lx, ly = x1 + 10, y0
        else:
            lx, ly = x0 - wl - 22, y0
        ly = max(6, ly)
        rr(d, (lx - 8, ly - 4, lx + wl + 8, ly + 26), r=6, fill=(255, 255, 255), outline=color, width=2)
        d.text((lx, ly + 1), label, font=f, fill=color)


def arrow(d, p1, p2, color=RED, w=3, head=10):
    d.line([p1, p2], fill=color, width=w)
    import math
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    for s in (-0.5, 0.5):
        d.line([p2, (p2[0] - head * math.cos(ang + s), p2[1] - head * math.sin(ang + s))], fill=color, width=w)


HEAD_H = 108
LEG_TOP = 26
LEG_LINE = 34


def _wrap(d, t, avail, f):
    words = t.split(" ")
    line, lines = "", []
    for wd in words:
        trial = (line + " " + wd).strip()
        if d.textlength(trial, font=f) > avail and line:
            lines.append(line)
            line = wd
        else:
            line = trial
    lines.append(line)
    return lines


def build(out, title, kicker, body, legend, footer, source=None, width=1500, legend_cols=1):
    """body: PIL image (already width=width). legend: [(n, color, text)] ; n may be None."""
    bh = body.size[1]
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f_leg = F(18, "r")
    f_src = F(15, "r")
    items = []
    leg_total = 0
    for n, color, t in legend:
        tx = 48 + (36 if n is not None else 0)
        lines = _wrap(tmp, t, width - tx - 48, f_leg)
        items.append((n, color, lines))
        leg_total += LEG_LINE + (len(lines) - 1) * 24
    src_lines = _wrap(tmp, source, width - 96, f_src) if source else []
    leg_h = LEG_TOP + leg_total + 22
    if source:
        leg_h += 24 * len(src_lines) + 6
    H = HEAD_H + bh + leg_h + 34
    im = Image.new("RGB", (width, H), PAPER)
    d = ImageDraw.Draw(im)
    # header
    d.rectangle([0, 0, width, 6], fill=TEAL)
    text(d, (48, 30), kicker, 17, "sb", TEAL)
    text(d, (48, 56), title, 30, "xb", INK)
    im.paste(body, (0, HEAD_H))
    # separator
    d.rectangle([0, HEAD_H + bh, width, HEAD_H + bh + 1], fill=LINE)
    # legend
    y = HEAD_H + bh + LEG_TOP
    x = 48
    for n, color, lines in items:
        if n is not None:
            badge(d, (x + 14, y + 11), n, color, r=13, size=16)
        tx = x + 36 if n is not None else x
        for i, ln in enumerate(lines):
            d.text((tx, y + i * 24), ln, font=f_leg, fill=INK2)
        y += LEG_LINE + (len(lines) - 1) * 24
    if source:
        for i, ln in enumerate(src_lines):
            d.text((48, y + 2 + i * 24), ln, font=f_src, fill=MUTED)
    # footer
    d.line([(48, H - 30), (width - 48, H - 30)], fill=LINE, width=1)
    d.text((48, H - 22), footer, font=F(14, "r"), fill=MUTED)
    im.save(out, optimize=True)
    return out
