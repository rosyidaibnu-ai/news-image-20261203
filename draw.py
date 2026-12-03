#!/usr/bin/env python3
"""Draw the front page for news-image-20261203: the world on Thursday 3 December 2026.

Written fresh in the build session for this bounty. All shapes are drawn with
Pillow primitives; all text is set with DejaVu fonts. Output is deterministic:
same input, same bytes.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
BLUE = (31, 95, 168)
GREY = (110, 108, 100)
LIGHT = (233, 227, 210)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36          # margin
R = W - M       # right edge

# ---------- masthead ----------
d.rectangle([M, 26, R, 138], fill=NAVY)
d.text((W // 2, 52), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
       fill=(250, 248, 240), anchor="ma")
d.text((W // 2, 112), "A FRONT PAGE OF THE DAY'S NEWS  ·  DRAWN FOR MAKE.FUN",
       font=font(SANS, 17), fill=(214, 200, 150), anchor="ma")

# ---------- date strip ----------
d.text((W // 2, 152), "THURSDAY, 3 DECEMBER 2026", font=font(SERIF_B, 44),
       fill=RED, anchor="ma")
rule(d, M, 206, R, 3)
rule(d, M, 212, R, 1)

# ---------- lead story: Kim in Beijing ----------
LY = 228
d.text((M, LY), "CHINA  ·  NORTH KOREA", font=font(SANS_B, 21), fill=RED)
d.text((M, LY + 30), "KIM ARRIVES", font=font(SERIF_B, 62), fill=INK)
d.text((M, LY + 96), "IN BEIJING", font=font(SERIF_B, 62), fill=INK)
para(d, M, LY + 172,
     "North Korea's leader begins his first state visit to China in fifteen "
     "years, arriving by armoured train for talks with President Xi.",
     font(SANS, 24), 545, leading=31)

# lead illustration: train + skyline panel
px0, py0, px1, py1 = 622, LY + 6, R, 500
d.rectangle([px0, py0, px1, py1], fill=(214, 228, 240), outline=NAVY, width=3)
d.ellipse([px1 - 78, py0 + 18, px1 - 18, py0 + 78], fill=(240, 196, 90))
# skyline
for bx, bw, bh in [(640, 34, 96), (680, 26, 130), (712, 40, 84), (758, 30, 150),
                   (794, 36, 100), (836, 28, 128), (870, 44, 90), (920, 30, 118)]:
    d.rectangle([bx, py1 - 118 - bh + 60, bx + bw, py1 - 58], fill=(120, 138, 160))
# red flag on a pole
d.line([(700, py0 + 30), (700, py0 + 108)], fill=INK, width=4)
d.polygon([(700, py0 + 30), (760, py0 + 44), (700, py0 + 58)], fill=RED)
d.regular_polygon((724, py0 + 44, 7), 5, fill=GOLD)
# train
ty = py1 - 58
d.rectangle([px0 + 16, ty - 62, px1 - 16, ty], fill=(178, 34, 34))
d.rectangle([px0 + 16, ty - 62, px1 - 16, ty - 44], fill=(122, 20, 20))
for wx in range(px0 + 34, px1 - 30, 46):
    d.rectangle([wx, ty - 38, wx + 30, ty - 12], fill=(240, 244, 248))
for cx in (px0 + 60, (px0 + px1) // 2, px1 - 60):
    d.ellipse([cx - 12, ty - 2, cx + 12, ty + 22], fill=INK)
d.line([(px0, ty + 24), (px1, ty + 24)], fill=INK, width=4)
d.rectangle([px0, py1 - 28, px1, py1], fill=NAVY)
d.text(((px0 + px1) // 2, py1 - 14), "ARMOURED TRAIN  ·  BEIJING",
       font=font(SANS_B, 15), fill=(250, 248, 240), anchor="mm")
rule(d, M, 514, R, 3)

# ---------- middle row: three stories ----------
MY = 540
COLW = 300
GAP = 22
cols = [M, M + COLW + GAP, M + 2 * (COLW + GAP)]

def story(x, kicker, headline, body, icon):
    icon(x, MY + 6)
    d.text((x, MY + 92), kicker, font=font(SANS_B, 18), fill=RED)
    y = MY + 118
    for ln in wrap(d, headline, font(SERIF_B, 30), COLW):
        d.text((x, y), ln, font=font(SERIF_B, 30), fill=INK)
        y += 36
    para(d, x, y + 4, body, font(SANS, 19), COLW, leading=24)


def icon_quake(x, y):
    d.ellipse([x + 8, y, x + 88, y + 80], fill=(31, 95, 168))
    for k, yy in enumerate((y + 22, y + 40, y + 58)):
        pts = []
        for t in range(0, 81, 4):
            pts.append((x + 8 + t, yy + 7 * math.sin(t / 12.0 + k)))
        d.line(pts, fill=(255, 255, 255), width=4)


def icon_buffett(x, y):
    d.ellipse([x + 8, y, x + 88, y + 80], fill=(201, 162, 39))
    d.text((x + 48, y + 38), "$", font=font(SANS_B, 52), fill=(255, 255, 255), anchor="mm")


def icon_india(x, y):
    d.ellipse([x + 8, y, x + 88, y + 80], fill=(22, 35, 63))
    # parliament dome + columns, white on navy
    d.pieslice([x + 28, y + 16, x + 68, y + 52], 180, 360, fill=(255, 255, 255))
    d.rectangle([x + 46, y + 12, x + 50, y + 18], fill=(255, 255, 255))
    for cx in (x + 30, x + 40, x + 50, x + 60):
        d.rectangle([cx, y + 52, cx + 4, y + 70], fill=(255, 255, 255))
    d.rectangle([x + 24, y + 70, x + 72, y + 74], fill=(255, 255, 255))


story(cols[0], "ALASKA  ·  DISASTER",
      "M7.5 QUAKE OFF ALASKA",
      "Tremor near the Aleutians triggers a tsunami warning.", icon_quake)
story(cols[1], "BUSINESS  ·  OBITUARY",
      "BUFFETT DIES AT 96",
      "Berkshire Hathaway chief dies; tributes pour in worldwide.", icon_buffett)
story(cols[2], "INDIA  ·  POLITICS",
      "INDIA VOTES A BIGGER HOUSE",
      "Parliament passes bill: 850 seats, a third for women.", icon_india)
rule(d, M, 778, R, 3)

# ---------- bottom row: markets + sport ----------
BY = 796


def icon_chart(x, y):
    d.ellipse([x + 8, y, x + 88, y + 80], fill=(31, 95, 168))
    d.line([(x + 20, y + 62), (x + 38, y + 46), (x + 54, y + 52), (x + 76, y + 24)],
           fill=(255, 255, 255), width=5)
    d.polygon([(x + 76, y + 24), (x + 64, y + 26), (x + 74, y + 38)], fill=(255, 255, 255))


def icon_cricket(x, y):
    d.ellipse([x + 8, y, x + 88, y + 80], fill=(176, 42, 42))
    d.ellipse([x + 26, y + 26, x + 58, y + 58], fill=(255, 255, 255))
    d.arc([x + 26, y + 26, x + 58, y + 58], 200, 340, fill=(176, 42, 42), width=3)


def bottom_story(x, w, kicker, headline, body, icon):
    icon(x, BY + 4)
    d.text((x + 104, BY + 8), kicker, font=font(SANS_B, 18), fill=RED)
    y = BY + 34
    for ln in wrap(d, headline, font(SERIF_B, 30), w - 104):
        d.text((x + 104, y), ln, font=font(SERIF_B, 30), fill=INK)
        y += 36
    para(d, x + 104, y + 2, body, font(SANS, 19), w - 104, leading=24)


bottom_story(M, 468, "MARKETS  ·  ENERGY",
             "ASIAN STOCKS REBOUND",
             "Kospi, Nikkei jump on AI rally; Brent tops $94 on Hormuz attacks.",
             icon_chart)
bottom_story(M + 490, 458, "SPORT  ·  CRICKET",
             "INDIA v NZ TEST DRAWN",
             "Rain draws the second Test; series 0\u20130, Rahul player of the series.",
             icon_cricket)

# ---------- footer ----------
rule(d, M, 968, R, 2)
d.text((W // 2, 978), "THE WORLD IN ONE DAY  ·  3 DECEMBER 2026  ·  SIX STORIES, ONE DAY",
       font=font(SANS_B, 17), fill=GREY, anchor="ma")

img.save("/tmp/news-image-20261203-entry.png")
print("saved", img.size, "bytes:", len(open("/tmp/news-image-20261203-entry.png", "rb").read()))
