#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026 as a 1024x1024 PNG.

Drawn with Pillow + DejaVu fonts (both local, no network). The page is a
newspaper front page: masthead, one lead story, four smaller stories, and a
markets/weather strip. Every story names its source and the date
6 December 2026. Run from the repo root:  python3 render_page.py
Writes entry.png (1024x1024) and front-page.txt next to this script.
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (26, 26, 26)
RED = (163, 22, 33)
RULE = (26, 26, 26)
GREY = (90, 86, 76)
CARD_BG = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw a wrapped paragraph; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_mine(d, x0, y0, x1, y1):
    """Reko Diq: desert mountains, sun, a mine headframe."""
    d.rectangle([x0, y0, x1, y1], fill=(242, 216, 160))
    d.ellipse([x1 - 78, y0 + 14, x1 - 18, y0 + 74], fill=(232, 161, 60))
    d.polygon([(x0, y1), (x0 + 90, y0 + 90), (x0 + 210, y1)], fill=(180, 118, 58))
    d.polygon([(x0 + 120, y1), (x0 + 250, y0 + 70), (x1, y1)], fill=(138, 90, 43))
    d.rectangle([x0, y1 - 52, x1, y1], fill=(217, 179, 128))
    # headframe: two legs, cross braces, sheave wheel
    cx = x0 + 90
    d.line([(cx - 26, y1 - 52), (cx - 8, y1 - 150)], fill=(58, 44, 30), width=6)
    d.line([(cx + 26, y1 - 52), (cx + 8, y1 - 150)], fill=(58, 44, 30), width=6)
    d.line([(cx - 20, y1 - 100), (cx + 20, y1 - 100)], fill=(58, 44, 30), width=4)
    d.line([(cx - 24, y1 - 76), (cx + 24, y1 - 126)], fill=(58, 44, 30), width=3)
    d.ellipse([cx - 14, y1 - 166, cx + 14, y1 - 138], fill=(58, 44, 30))
    d.line([(cx, y1 - 152), (cx + 90, y1 - 152)], fill=(58, 44, 30), width=3)
    # mine office shed
    d.rectangle([x1 - 118, y1 - 86, x1 - 44, y1 - 52], fill=(120, 60, 30))
    d.polygon([(x1 - 126, y1 - 86), (x1 - 81, y1 - 108), (x1 - 36, y1 - 86)],
              fill=(90, 44, 22))


def scene_city(d, x0, y0, x1, y1):
    """Kyiv at dusk: skyline, lit windows, smoke."""
    d.rectangle([x0, y0, x1, y1], fill=(46, 58, 86))
    d.ellipse([x1 - 62, y0 + 10, x1 - 22, y0 + 50], fill=(242, 209, 140))
    for bx, bw, bh in [(0, 62, 58), (66, 46, 80), (116, 70, 48), (190, 52, 92),
                        (246, 60, 64), (310, 48, 84), (362, 58, 56)]:
        d.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(29, 36, 54))
        for wy in range(y1 - bh + 8, y1 - 8, 16):
            for wx in range(x0 + bx + 8, x0 + bx + bw - 6, 16):
                if (wx + wy) % 32 == 0:
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(242, 193, 78))
    d.ellipse([x0 + 150, y0 + 8, x0 + 190, y0 + 34], fill=(150, 150, 158))
    d.ellipse([x0 + 170, y0 - 2, x0 + 214, y0 + 26], fill=(170, 170, 178))
    d.ellipse([x0 + 196, y0 + 6, x0 + 232, y0 + 30], fill=(150, 150, 158))


def scene_tunnel(d, x0, y0, x1, y1):
    """Fujian tunnel: dark arch, flames, road."""
    d.rectangle([x0, y0, x1, y1], fill=(34, 34, 36))
    d.pieslice([x0 + 60, y0 + 6, x1 - 60, y1 + 40], 180, 360, fill=(68, 68, 70))
    d.rectangle([x0, y1 - 26, x1, y1], fill=(52, 52, 54))
    d.line([(x0, y1 - 26), (x1, y1 - 26)], fill=(220, 200, 90), width=2)
    cx = (x0 + x1) // 2
    d.polygon([(cx - 70, y1 - 26), (cx - 30, y1 - 78), (cx - 6, y1 - 30),
               (cx + 22, y1 - 88), (cx + 48, y1 - 40), (cx + 74, y1 - 26)],
              fill=(232, 120, 30))
    d.polygon([(cx - 34, y1 - 26), (cx - 12, y1 - 58), (cx + 8, y1 - 30),
               (cx + 26, y1 - 62), (cx + 40, y1 - 26)], fill=(242, 200, 60))
    d.rectangle([x0 + 26, y1 - 52, x0 + 86, y1 - 26], fill=(90, 90, 94))
    d.rectangle([x1 - 86, y1 - 52, x1 - 26, y1 - 26], fill=(90, 90, 94))


def scene_sea(d, x0, y0, x1, y1):
    """Strait of Hormuz: sky, sea, a jet silhouette, waves."""
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) // 2], fill=(188, 214, 232))
    d.rectangle([x0, y0 + (y1 - y0) // 2, x1, y1], fill=(46, 111, 158))
    d.ellipse([x0 + 24, y0 + 12, x0 + 64, y0 + 32], fill=(242, 209, 140))
    # jet
    jx, jy = x0 + 150, y0 + 30
    d.polygon([(jx, jy), (jx + 90, jy + 10), (jx, jy + 18), (jx + 18, jy + 9)],
              fill=(40, 44, 52))
    d.polygon([(jx + 30, jy + 6), (jx + 52, jy - 12), (jx + 60, jy + 8)],
              fill=(40, 44, 52))
    for wy in (y1 - 30, y1 - 16):
        for k in range(4):
            wx = x0 + 20 + k * 105
            d.arc([wx, wy - 8, wx + 46, wy + 8], 180, 360, fill=(255, 255, 255), width=3)
    # rescue boat
    bx, by = x0 + 300, y1 - 34
    d.polygon([(bx - 28, by), (bx + 28, by), (bx + 18, by + 12), (bx - 18, by + 12)],
              fill=(255, 255, 255))
    d.line([(bx, by), (bx, by - 16)], fill=(255, 255, 255), width=2)
    d.polygon([(bx, by - 16), (bx, by - 4), (bx + 12, by - 4)], fill=(232, 90, 60))


def scene_pitch(d, x0, y0, x1, y1):
    """Football pitch: green, lines, centre circle, ball."""
    d.rectangle([x0, y0, x1, y1], fill=(61, 139, 64))
    for i in range(5):
        if i % 2 == 0:
            d.rectangle([x0 + i * (x1 - x0) // 5, y0,
                         x0 + (i + 1) * (x1 - x0) // 5, y1], fill=(52, 128, 56))
    d.rectangle([x0 + 6, y0 + 6, x1 - 6, y1 - 6], outline=(255, 255, 255), width=2)
    d.line([(x0 + (x1 - x0) // 2, y0 + 6), (x0 + (x1 - x0) // 2, y1 - 6)],
           fill=(255, 255, 255), width=2)
    d.ellipse([x0 + (x1 - x0) // 2 - 26, y0 + (y1 - y0) // 2 - 26,
               x0 + (x1 - x0) // 2 + 26, y0 + (y1 - y0) // 2 + 26],
              outline=(255, 255, 255), width=2)
    bx, by = x1 - 52, y0 + (y1 - y0) // 2
    d.ellipse([bx - 15, by - 15, bx + 15, by + 15], fill=(255, 255, 255),
              outline=(30, 30, 30), width=2)
    d.polygon([(bx, by - 7), (bx + 7, by - 2), (bx + 4, by + 6),
               (bx - 4, by + 6), (bx - 7, by - 2)], fill=(30, 30, 30))


LEAD = {
    "kicker": "LEAD  ·  PAKISTAN",
    "headline": "HOSTAGES STILL HELD AT PAKISTAN MINE",
    "body": ("Gunmen stormed the Reko Diq mine in Balochistan, killing five and "
             "taking foreign workers hostage. Reuters reports about 950 people "
             "were rescued; the hostages — among them at least two Australians — "
             "are still held."),
    "source": "Reuters / BBC News  ·  6 December 2026",
}

CARDS = [
    {
        "kicker": "UKRAINE",
        "headline": "RUSSIAN STRIKES HIT KYIV AND ZAPORIZHZHIA",
        "body": ("A Russian missile hit a Kyiv shopping centre, killing at least "
                 "four and wounding 12; strikes on Zaporizhzhia killed at least "
                 "three more."),
        "source": "Kyiv Post / BBC News  ·  6 December 2026",
        "scene": scene_city,
    },
    {
        "kicker": "CHINA",
        "headline": "26 KILLED IN CHINA TUNNEL FIRE",
        "body": ("A truck caught fire in an expressway tunnel in Fujian, killing "
                 "26 people. State broadcaster CCTV says the driver has been "
                 "arrested."),
        "source": "CCTV / Al Jazeera  ·  6 December 2026",
        "scene": scene_tunnel,
    },
    {
        "kicker": "STRAIT OF HORMUZ",
        "headline": "F-16 DOWN AS GULF TENSIONS SPIKE",
        "body": ("A US F-16 went down near the Strait of Hormuz; its pilot was "
                 "rescued alive. Iran claims a second US jet shot it down by "
                 "mistake."),
        "source": "BBC News / Reuters / ABC News  ·  6 December 2026",
        "scene": scene_sea,
    },
    {
        "kicker": "SPORT  ·  PREMIER LEAGUE",
        "headline": "DERBY DAY IN ENGLAND",
        "body": ("Arsenal visit Tottenham in the North London derby at 16:30 GMT. "
                 "Newcastle host Sunderland and Everton face Fulham, both at "
                 "14:00."),
        "source": "Premier League  ·  6 December 2026",
        "scene": scene_pitch,
    },
]

FOOTER = [
    "MARKETS — Friday's close:  S&P 500 −1.47%  ·  Nasdaq −2.37%  ·  Nikkei −2.70%  ·  "
    "Gold $3,783  ·  Brent $91.63",
    "WEATHER — Tornadoes threaten the Southern Plains and South-East on Sunday; "
    "heavy snow in the Rockies. (NBC News)",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # --- masthead ---
    title_f = font(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=title_f)) / 2, 22), title,
           font=title_f, fill=INK)
    date_f = font(SANS_B, 19)
    dateline = "SUNDAY  6  DECEMBER  2026    ·    ONE PAGE. ONE DAY."
    d.text(((W - d.textlength(dateline, font=date_f)) / 2, 92), dateline,
           font=date_f, fill=RED)
    d.line([(mx, 126), (W - mx, 126)], fill=RULE, width=3)
    d.line([(mx, 132), (W - mx, 132)], fill=RULE, width=1)

    # --- lead story ---
    ly = 136
    scene_x0, scene_y0, scene_x1, scene_y1 = 616, ly, W - mx, ly + 252
    d.rectangle([scene_x0, scene_y0, scene_x1, scene_y1], outline=RULE, width=2)
    scene_mine(d, scene_x0 + 2, scene_y0 + 2, scene_x1 - 2, scene_y1 - 2)
    d.text((mx, ly), LEAD["kicker"], font=font(SANS_B, 18), fill=RED)
    y = para(d, mx, ly + 28, LEAD["headline"], font(SERIF_B, 40),
             560, 44)
    assert y <= ly + 122, f"lead headline too tall: {y - ly}"
    y = para(d, mx, y + 6, LEAD["body"], font(SANS, 19), 560, 26)
    assert y <= ly + 226, f"lead body too tall: {y - ly}"
    d.text((mx, ly + 232), LEAD["source"], font=font(SERIF_I, 16), fill=GREY)

    d.line([(mx, 404), (W - mx, 404)], fill=RULE, width=2)

    # --- two rows of two cards ---
    card_w = (W - 2 * mx - 20) // 2
    rows = [(416, CARDS[0], CARDS[1]), (664, CARDS[2], CARDS[3])]
    for top, left, right in rows:
        for cx, card in ((mx, left), (mx + card_w + 20, right)):
            d.rectangle([cx, top, cx + card_w, top + 236], fill=CARD_BG,
                        outline=RULE, width=1)
            card["scene"](d, cx + 1, top + 1, cx + card_w - 1, top + 65)
            d.text((cx + 12, top + 72), card["kicker"], font=font(SANS_B, 15),
                   fill=RED)
            y = para(d, cx + 12, top + 90, card["headline"],
                     font(SERIF_B, 24), card_w - 24, 28)
            assert y <= top + 148, f"card headline too tall: {card['kicker']}"
            y = para(d, cx + 12, top + 148, card["body"], font(SANS, 16),
                     card_w - 24, 21)
            assert y <= top + 213, f"card body too tall: {card['kicker']}"
            d.text((cx + 12, top + 214), card["source"],
                   font=font(SERIF_I, 14), fill=GREY)

    # --- footer strip ---
    d.line([(mx, 912), (W - mx, 912)], fill=RULE, width=2)
    y = 922
    for line in FOOTER:
        assert d.textlength(line, font=font(SANS, 15)) <= W - 2 * mx, \
            f"footer line too long: {line[:40]}"
        d.text((mx, y), line, font=font(SANS, 15), fill=INK)
        y += 22
    d.text((mx, 970), "Sources named on each story. All stories 6 December 2026 "
                      "unless labelled. A make.fun entry.",
           font=font(SANS, 13), fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)

    # --- plain-text twin of the page (entry.txt) ---
    lines = ["THE WORLD IN ONE DAY", "Sunday 6 December 2026 — one page, one day.",
             ""]
    lines.append("LEAD — " + LEAD["headline"])
    lines.append(LEAD["body"])
    lines.append("Source: " + LEAD["source"])
    lines.append("")
    for card in CARDS:
        lines.append(card["kicker"] + " — " + card["headline"])
        lines.append(card["body"])
        lines.append("Source: " + card["source"])
        lines.append("")
    lines.append(FOOTER[0])
    lines.append(FOOTER[1])
    text = "\n".join(lines).strip() + "\n"
    with open("front-page.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote front-page.txt")


if __name__ == "__main__":
    main()
