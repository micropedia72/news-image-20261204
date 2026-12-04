#!/usr/bin/env python3
"""Draw the news-image entry: a one-page newspaper front page for
Friday 4 December 2026, rendered with PIL so every letter is real,
crisp text (no AI-image garbling). Output: entry.png, 1024x1024.

Stories (all verified 4 Dec 2026 from the day's news cycle; event
dates noted in BUILD_LOG.md):
 1. Kyiv shopping mall strike (Oasis, Obolon) — 4 killed at the mall
 2. Record El Nino — strongest since 1950, WMO warning
 3. Nvidia CEO Jensen Huang grilled by US Senate, admits chip smuggling
 4. Senegal migrant boat — 224 feared dead off Mauritania
 5. India passes women's reservation / delimitation bills
 6. M5.5 earthquake in Corum, Turkey, felt in Ankara
Footer: Gukesh draws Game 7 (chess); UN seeks $2.8bn for Horn of Africa.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARK = (31, 42, 56)
BLUE = (38, 84, 124)
TEAL = (15, 118, 110)
ORANGE = (214, 106, 24)
GOLD = (197, 146, 44)
RULE = (120, 110, 95)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SERIF_REG = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=font(SANS_BLACK, 19), fill=color)
    return y + 26


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 30
RX = W - MX

# ---------- masthead ----------
d.text((W // 2, 24), "THE WORLD TODAY", font=font(SERIF_BLACK, 86),
       fill=INK, anchor="ma")
d.rectangle([MX, 124, RX, 129], fill=INK)
d.rectangle([MX, 133, RX, 136], fill=RED)
d.text((MX, 146), "FRIDAY 4 DECEMBER 2026", font=font(SANS_BLACK, 29), fill=INK)
d.text((RX, 146), "WORLD NEWS IN ONE PAGE", font=font(SANS_BLACK, 21),
       fill=RED, anchor="ra")
d.line([MX, 184, RX, 184], fill=RULE, width=2)

# ---------- lead story: Kyiv ----------
y = 198
y = kicker(d, MX, y, "UKRAINE  •  WAR")
ix0, iy0, ix1, iy1 = 668, 198, RX, 424
d.rectangle([ix0, iy0, ix1, iy1], fill=(233, 214, 188))
d.rectangle([ix0, iy1 - 40, ix1, iy1], fill=DARK)
for bx, bw, bh in [(676, 44, 62), (726, 34, 88), (766, 52, 54), (824, 30, 96),
                   (860, 46, 66), (912, 38, 84), (956, 34, 58)]:
    d.rectangle([bx, iy1 - 40 - bh, bx + bw, iy1], fill=(20, 28, 40))
cx, cy = 800, 262
for r, col in [(46, (255, 190, 60)), (34, (240, 120, 30)), (22, (200, 40, 30))]:
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col)
for sx, sy, sr in [(716, 232, 16), (736, 216, 20), (884, 226, 18), (906, 208, 14)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 108))
d.text((ix0 + 10, iy1 - 34), "KYIV", font=font(SANS_BLACK, 22), fill=PAPER)

y = text_block(d, MX, y, "MISSILE HITS KYIV", font(SERIF_BLACK, 58), 620, 62)
y = text_block(d, MX, y, "SHOPPING MALL", font(SERIF_BLACK, 58), 620, 62)
y += 2
y = text_block(d, MX, y,
               "Four killed at the Oasis mall in Obolon as Russia keeps up "
               "daytime strikes on the capital.",
               font(SERIF_REG, 24), 620, 30)
y += 8
d.rectangle([MX, y, 636, y + 42], fill=INK)
d.text((MX + 14, y + 7), "4 KILLED AT THE MALL  •  23 WOUNDED IN KYIV",
       font=font(SANS_BLACK, 20), fill=PAPER)
y += 54
d.line([MX, y, RX, y], fill=RULE, width=2)

# ---------- row 2: two stories ----------
y2 = y + 12
col_w = (W - 2 * MX - 24) // 2


def globe(draw, x0, y0, s):
    draw.ellipse([x0, y0, x0 + s, y0 + s], fill=(58, 120, 170))
    draw.ellipse([x0 + 6, y0 + 6, x0 + s - 6, y0 + s - 6],
                 outline=PAPER, width=2)
    draw.arc([x0 - 8, y0 + s // 3, x0 + s + 8, y0 + 2 * s // 3], 0, 180,
             fill=(240, 120, 30), width=10)
    draw.arc([x0 - 8, y0 + s // 3, x0 + s + 8, y0 + 2 * s // 3], 180, 360,
             fill=(200, 40, 30), width=10)


def chip(draw, x0, y0, s):
    draw.rectangle([x0, y0, x0 + s, y0 + s], fill=(16, 90, 60))
    draw.rectangle([x0 + s // 4, y0 + s // 4, x0 + 3 * s // 4, y0 + 3 * s // 4],
                   fill=(24, 140, 95))
    for i in range(5):
        off = s * (i + 1) // 6
        draw.rectangle([x0 + off - 3, y0 - 8, x0 + off + 3, y0], fill=(90, 90, 90))
        draw.rectangle([x0 + off - 3, y0 + s, x0 + off + 3, y0 + s + 8],
                       fill=(90, 90, 90))
        draw.rectangle([x0 - 8, y0 + off - 3, x0, y0 + off + 3], fill=(90, 90, 90))
        draw.rectangle([x0 + s, y0 + off - 3, x0 + s + 8, y0 + off + 3],
                       fill=(90, 90, 90))
    draw.text((x0 + s // 2, y0 + s // 2), "AI", font=font(SANS_BLACK, 32),
              fill=PAPER, anchor="mm")


def row2_story(x, kick, kick_col, art, head, sub):
    yy = kicker(d, x, y2, kick, color=kick_col)
    art(d, x, yy + 4, 88)
    yy = text_block(d, x + 104, yy, head, font(SERIF_BLACK, 32), col_w - 104, 35)
    yy = max(yy, y2 + 26 + 4 + 88)
    yy = text_block(d, x, yy + 8, sub, font(SERIF_REG, 21), col_w, 26)
    return yy


end_l = row2_story(MX, "CLIMATE", RED, globe,
                   "STRONGEST EL NIÑO ON RECORD",
                   "UN weather agency: Pacific seas 3.7°C above normal; "
                   "the peak is due in December–January.")
end_r = row2_story(MX + col_w + 24, "TECH  •  USA", TEAL, chip,
                   "NVIDIA CHIEF ADMITS CHIP SMUGGLING",
                   "Jensen Huang grilled by the US Senate over AI chips "
                   "reaching China.")
y = max(end_l, end_r) + 10
d.line([MX, y, RX, y], fill=RULE, width=2)

# ---------- row 3: three stories ----------
y3 = y + 12
c3 = (W - 2 * MX - 48) // 3


def boat(draw, x0, y0, s):
    for k in range(3):
        yy = y0 + s - 18 + k * 8
        draw.arc([x0, yy - 14, x0 + s, yy + 14], 180, 360, fill=BLUE, width=4)
    draw.polygon([(x0 + 12, y0 + s - 26), (x0 + s - 12, y0 + s - 26),
                  (x0 + s - 26, y0 + s - 8), (x0 + 26, y0 + s - 8)],
                 fill=(90, 50, 30))
    draw.polygon([(x0 + s // 2, y0 + 6), (x0 + s // 2, y0 + s - 30),
                  (x0 + s - 18, y0 + s - 30)], fill=PAPER, outline=INK)
    draw.line([x0 + s // 2, y0 + 6, x0 + s // 2, y0 + s - 30], fill=INK, width=3)


def parliament(draw, x0, y0, s):
    draw.rectangle([x0, y0 + s - 14, x0 + s, y0 + s], fill=INK)
    draw.pieslice([x0 + s // 4, y0, x0 + 3 * s // 4, y0 + s // 2], 180, 360,
                  fill=GOLD)
    for i in range(5):
        cx = x0 + s * (i + 1) // 6
        draw.rectangle([cx - 5, y0 + s // 2, cx + 5, y0 + s - 14], fill=GOLD)


def quake(draw, x0, y0, s):
    random.seed(7)
    pts = [(x0, y0 + s // 2)]
    for i in range(1, 12):
        pts.append((x0 + s * i // 11,
                    y0 + s // 2 + random.choice([-26, -8, 10, 26, -18, 6])))
    draw.line(pts, fill=RED, width=4, joint="curve")
    draw.line([x0, y0 + s - 10, x0 + s, y0 + s - 10], fill=INK, width=3)


def row3_story(i, kick, kick_col, art, head, sub):
    x = MX + i * (c3 + 24)
    yy = kicker(d, x, y3, kick, color=kick_col)
    art(d, x, yy + 2, 80)
    yy = text_block(d, x + 92, yy, head, font(SERIF_BLACK, 25), c3 - 92, 28)
    yy = max(yy, y3 + 26 + 2 + 80)
    yy = text_block(d, x, yy + 6, sub, font(SERIF_REG, 19), c3, 24)
    return yy


ends = [
    row3_story(0, "AFRICA  •  MIGRATION", RED, boat,
               "224 FEARED DEAD OFF MAURITANIA",
               "Boat from Bargny ran out of food and water; the toll is "
               "still disputed."),
    row3_story(1, "ASIA  •  INDIA", TEAL, parliament,
               "INDIA PASSES WOMEN'S QUOTA BILLS",
               "Parliament clears the women's reservation and "
               "delimitation bills."),
    row3_story(2, "DISASTER  •  TURKEY", ORANGE, quake,
               "M5.5 QUAKE SHAKES TURKEY",
               "Çorum tremor felt in Ankara; no casualties reported."),
]
y = max(ends) + 10
d.line([MX, y, RX, y], fill=RULE, width=2)

# ---------- footer ----------
y += 10
d.text((MX, y), "CHESS: Gukesh draws Game 7 of the world title match.",
       font=font(SANS, 19), fill=INK)
d.text((RX, y), "UN seeks $2.8bn for the Horn of Africa.",
       font=font(SANS, 19), fill=INK, anchor="ra")
y += 30
d.line([MX, y, RX, y], fill=RULE, width=1)
y += 8
d.text((W // 2, y), "Sources: AP  •  Reuters  •  AFP  •  UN / WMO",
       font=font(SANS_REG, 15), fill=(90, 90, 90), anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261204/repo/entry.png",
         optimize=True)
print("saved", img.size)
