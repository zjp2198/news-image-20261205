#!/usr/bin/env python3
"""Draw one image summing up the world news of Saturday 5 December 2026.

A newspaper front page, drawn entirely with PIL vector shapes (no photos,
no network, no randomness, no timestamps). Writes entry.png to
$MAKEFUN_OUTPUT_DIR (default /output), falling back to ./entry.png.
Two runs write byte-identical output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 32
CW = W - 2 * MARGIN  # 960 content width

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SERIF_I = os.path.join(FONT_DIR, "DejaVuSerif-Italic.ttf")

INK = (20, 20, 20)
PAPER = (252, 250, 244)
RULE = (20, 20, 20)
MUTED = (90, 90, 90)
RED = (178, 34, 34)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines, each fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill=INK):
    draw.text((W / 2, y), text, font=fnt, fill=fill, anchor="ma")


# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    title = font(SERIF_B, 62)
    draw_centered(draw, 14, "THE WORLD IN ONE PAGE", title)
    date_f = font(SANS_B, 20)
    draw_centered(draw, 86, "SATURDAY, 5 DECEMBER 2026  |  WORLD NEWS, SUMMED UP", date_f)
    num_f = font(SANS, 16)
    draw.text((W - MARGIN, 88), "No. 339", font=num_f, fill=MUTED, anchor="ra")
    draw.line([(MARGIN, 118), (W - MARGIN, 118)], fill=RULE, width=3)
    draw.line([(MARGIN, 124), (W - MARGIN, 124)], fill=RULE, width=1)


# ---------------------------------------------------------------- lead art
def draw_lead_art(draw, box):
    """Dusk at Fort Hood: sky, stars, moon, base buildings, US flag,
    five soldier silhouettes with rifles raised, lone chair."""
    x0, y0, x1, y1 = box
    # dusk sky bands
    bands = [(26, 32, 66), (48, 52, 96), (84, 72, 110), (128, 92, 96)]
    bh = (y1 - y0) // 4
    for i, col in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=col)
    # stars (fixed positions)
    for sx, sy in [(70, 18), (180, 42), (300, 14), (430, 38), (560, 16),
                   (700, 44), (830, 20), (920, 48), (120, 64), (640, 66),
                   (380, 62), (880, 66)]:
        draw.ellipse([x0 + sx - 2, y0 + sy - 2, x0 + sx + 2, y0 + sy + 2],
                     fill=(240, 240, 220))
    # moon (full, pale)
    draw.ellipse([x0 + 830, y0 + 8, x0 + 872, y0 + 50], fill=(238, 232, 200))
    # ground
    gy = y1 - 34
    draw.rectangle([x0, gy, x1, y1], fill=(18, 18, 22))
    # base buildings with lit windows
    for bx, bw, bhgt in [(30, 120, 52), (170, 90, 70), (280, 130, 46)]:
        draw.rectangle([x0 + bx, gy - bhgt, x0 + bx + bw, gy], fill=(38, 38, 48))
        for wx in range(bx + 12, bx + bw - 8, 22):
            for wy in range(gy - bhgt + 10, gy - 8, 20):
                draw.rectangle([x0 + wx, wy, x0 + wx + 8, wy + 10],
                               fill=(255, 214, 110))
    # flag pole + US flag (right of buildings, clear of the chair)
    px = x0 + 470
    draw.line([(px, gy - 96), (px, gy)], fill=(200, 200, 200), width=3)
    fx, fy = px + 3, gy - 96
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (245, 245, 245)
        draw.rectangle([fx, fy + i * 6, fx + 66, fy + (i + 1) * 6], fill=col)
    draw.rectangle([fx, fy, fx + 28, fy + 24], fill=(30, 50, 110))
    for sx in range(fx + 5, fx + 26, 7):
        for sy in range(fy + 4, fy + 22, 7):
            draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(245, 245, 245))
    # five soldier silhouettes, rifles raised
    for i in range(5):
        sx = x0 + 560 + i * 34
        # legs
        draw.line([(sx, gy - 34), (sx - 4, gy)], fill=(8, 8, 10), width=5)
        draw.line([(sx, gy - 34), (sx + 5, gy)], fill=(8, 8, 10), width=5)
        # torso
        draw.line([(sx, gy - 34), (sx, gy - 58)], fill=(8, 8, 10), width=9)
        # head
        draw.ellipse([sx - 6, gy - 70, sx + 6, gy - 58], fill=(8, 8, 10))
        # rifle raised at an angle
        draw.line([(sx + 2, gy - 52), (sx + 22, gy - 84)],
                  fill=(8, 8, 10), width=4)
    # lone chair at the far end (dark silhouette: tall back posts, seat, legs)
    cx = x0 + 800
    ch = (50, 50, 58)
    draw.line([(cx, gy - 56), (cx, gy)], fill=ch, width=4)
    draw.line([(cx + 8, gy - 56), (cx + 8, gy)], fill=ch, width=4)
    draw.line([(cx, gy - 52), (cx + 8, gy - 52)], fill=ch, width=3)
    draw.line([(cx, gy - 26), (cx + 30, gy - 26)], fill=ch, width=4)
    draw.line([(cx + 24, gy - 26), (cx + 24, gy)], fill=ch, width=4)
    draw.line([(cx + 30, gy - 26), (cx + 30, gy)], fill=ch, width=4)


# ---------------------------------------------------------------- panel art
def draw_tunnel_art(draw, box):
    """Night tunnel mouth, orange flames, smoke, truck silhouette."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(24, 22, 26))
    # tunnel arch
    draw.pieslice([x0 + 40, y0 + 6, x1 - 40, y1 + 40], 180, 360, fill=(8, 8, 10))
    draw.rectangle([x0 + 40, y0 + 56, x1 - 40, y1], fill=(8, 8, 10))
    # flames inside the mouth
    flame = [(150, 108), (165, 60), (180, 92), (196, 44), (212, 88),
             (228, 58), (244, 100), (258, 70), (272, 108)]
    draw.polygon([(x0 + px, y0 + py) for px, py in flame], fill=(255, 120, 20))
    flame2 = [(180, 108), (192, 76), (206, 96), (218, 70), (232, 108)]
    draw.polygon([(x0 + px, y0 + py) for px, py in flame2], fill=(255, 200, 60))
    # smoke above the arch
    for cx, cy, r in [(180, 22, 16), (215, 12, 20), (250, 24, 14)]:
        draw.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r],
                     fill=(120, 120, 125))
    # truck silhouette in front
    draw.rectangle([x0 + 300, y0 + 62, x1 - 30, y1 - 18], fill=(40, 40, 46))
    draw.rectangle([x0 + 330, y0 + 72, x1 - 60, y1 - 30], fill=(60, 60, 66))
    draw.ellipse([x0 + 315, y1 - 26, x0 + 335, y1 - 8], fill=(10, 10, 12))
    draw.ellipse([x0 + 385, y1 - 26, x0 + 405, y1 - 8], fill=(10, 10, 12))
    # road line
    draw.line([(x0, y1 - 6), (x1, y1 - 6)], fill=(200, 200, 200), width=2)


def draw_mine_art(draw, box):
    """Desert mountains, mine camp, helicopter, gold nuggets."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 178, 128))  # desert sky
    # sun
    draw.ellipse([x0 + 380, y0 + 8, x0 + 408, y0 + 36], fill=(255, 214, 110))
    # mountains
    draw.polygon([(x0, y1 - 30), (x0 + 90, y0 + 34), (x0 + 200, y1 - 30)],
                 fill=(150, 100, 60))
    draw.polygon([(x0 + 140, y1 - 30), (x0 + 260, y0 + 48), (x0 + 380, y1 - 30)],
                 fill=(120, 78, 44))
    # ground
    draw.rectangle([x0, y1 - 30, x1, y1], fill=(176, 132, 84))
    # mine headframe
    draw.line([(x0 + 60, y1 - 30), (x0 + 78, y0 + 44)], fill=(60, 40, 20), width=4)
    draw.line([(x0 + 96, y1 - 30), (x0 + 78, y0 + 44)], fill=(60, 40, 20), width=4)
    draw.line([(x0 + 60, y1 - 30), (x0 + 96, y1 - 30)], fill=(60, 40, 20), width=4)
    # camp buildings
    draw.rectangle([x0 + 250, y1 - 58, x0 + 320, y1 - 30], fill=(90, 70, 50))
    draw.rectangle([x0 + 330, y1 - 50, x0 + 380, y1 - 30], fill=(110, 88, 62))
    # helicopter
    hx, hy = x0 + 300, y0 + 22
    draw.ellipse([hx, hy, hx + 34, hy + 16], fill=(40, 40, 44))
    draw.line([(hx + 34, hy + 8), (hx + 62, hy + 6)], fill=(40, 40, 44), width=3)
    draw.line([(hx + 4, hy - 8), (hx + 30, hy - 8)], fill=(40, 40, 44), width=3)
    draw.line([(hx + 12, hy + 16), (hx + 8, hy + 26)], fill=(40, 40, 44), width=3)
    draw.line([(hx + 22, hy + 16), (hx + 26, hy + 26)], fill=(40, 40, 44), width=3)
    # gold nuggets, inside the box at the bottom
    for nx, ny in [(120, 96), (140, 100), (160, 94), (200, 100), (222, 96)]:
        draw.polygon([(x0 + nx, y0 + ny), (x0 + nx + 8, y0 + ny - 6),
                      (x0 + nx + 16, y0 + ny), (x0 + nx + 8, y0 + ny + 4)],
                     fill=(255, 200, 40))


def draw_f16_art(draw, box):
    """Sky, sea, F-16 diving with smoke trail, unmanned rescue boat."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y0 + 66], fill=(135, 178, 214))  # sky
    draw.rectangle([x0, y0 + 66, x1, y1], fill=(28, 78, 120))   # sea
    # sun
    draw.ellipse([x0 + 380, y0 + 8, x0 + 404, y0 + 32], fill=(255, 230, 150))
    # smoke trail
    for cx, cy, r in [(120, 30, 10), (150, 38, 12), (182, 46, 13), (214, 54, 12)]:
        draw.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r],
                     fill=(200, 200, 200))
    # F-16 silhouette, nose down: fuselage, swept wing, tail fin
    draw.polygon([(x0 + 208, y0 + 28), (x0 + 296, y0 + 58),
                  (x0 + 290, y0 + 66), (x0 + 202, y0 + 36)], fill=(30, 30, 36))
    draw.polygon([(x0 + 252, y0 + 44), (x0 + 282, y0 + 78),
                  (x0 + 262, y0 + 74), (x0 + 240, y0 + 50)], fill=(30, 30, 36))
    draw.polygon([(x0 + 208, y0 + 28), (x0 + 196, y0 + 14),
                  (x0 + 214, y0 + 24)], fill=(30, 30, 36))
    # rescue boat (unmanned, low hull)
    bx, by = x0 + 250, y0 + 84
    draw.polygon([(bx, by), (bx + 70, by), (bx + 58, by + 12), (bx + 12, by + 12)],
                 fill=(220, 220, 220))
    draw.line([(bx + 34, by), (bx + 34, by - 14)], fill=(220, 220, 220), width=3)
    draw.ellipse([bx + 30, by - 18, bx + 38, by - 10], fill=(255, 80, 60))
    # wake
    draw.line([(bx - 30, by + 6), (bx + 100, by + 6)], fill=(200, 225, 245), width=2)


def draw_troops_art(draw, box):
    """Helmet on a rifle, poppies, crosses — the cost of the war."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(58, 66, 58))  # dusk field
    # distant crosses
    for cx in [70, 120, 380, 420]:
        draw.line([(x0 + cx, y0 + 52), (x0 + cx, y0 + 78)],
                  fill=(30, 34, 30), width=3)
        draw.line([(x0 + cx - 7, y0 + 60), (x0 + cx + 7, y0 + 60)],
                  fill=(30, 34, 30), width=3)
    # rifle, butt down
    rx = x0 + 232
    draw.line([(rx, y0 + 30), (rx, y1 - 8)], fill=(24, 24, 26), width=7)
    draw.line([(rx, y0 + 30), (rx + 14, y0 + 22)], fill=(24, 24, 26), width=4)
    # helmet on top
    draw.pieslice([rx - 26, y0 + 2, rx + 26, y0 + 40], 180, 360, fill=(44, 52, 40))
    draw.rectangle([rx - 30, y0 + 20, rx + 30, y0 + 28], fill=(44, 52, 40))
    # poppies at the base
    for px, py in [(120, 92), (150, 98), (330, 94), (360, 100), (180, 100)]:
        draw.ellipse([x0 + px - 7, y0 + py - 7, x0 + px + 7, y0 + py + 7],
                     fill=(200, 30, 30))
        draw.ellipse([x0 + px - 2, y0 + py - 2, x0 + px + 2, y0 + py + 2],
                     fill=(20, 20, 20))


# ---------------------------------------------------------------- panels
PANELS = [
    {
        "kicker": "ASIA",
        "headline": "TUNNEL FIRE KILLS 26",
        "caption": ("A truck catches fire in the Jikeng tunnel, Fujian; "
                    "flames trap a bus and cars inside."),
        "art": draw_tunnel_art,
    },
    {
        "kicker": "SOUTH ASIA",
        "headline": "8 HOSTAGES KILLED AT MINE",
        "caption": ("Gunmen storm Barrick's Reko Diq mine, seize 30 workers; "
                    "8 hostages are executed."),
        "art": draw_mine_art,
    },
    {
        "kicker": "MIDDLE EAST",
        "headline": "F-16 DOWN OVER HORMUZ",
        "caption": ("A U.S. F-16 goes down near the Strait of Hormuz; "
                    "an unmanned boat rescues the pilot."),
        "art": draw_f16_art,
    },
    {
        "kicker": "EUROPE",
        "headline": "600,000 RUSSIAN TROOPS DEAD",
        "caption": ("MI6 chief: over 600,000 Russian troops killed in Ukraine; "
                    "1.6 million casualties in all."),
        "art": draw_troops_art,
    },
]


def draw_panel(draw, x, y, panel):
    pw, ph = 464, 216
    kicker_f = font(SANS_B, 16)
    head_f = font(SERIF_B, 24)
    cap_f = font(SANS, 17)
    draw.text((x, y), panel["kicker"], font=kicker_f, fill=RED)
    hw = text_w(draw, panel["headline"], head_f)
    assert hw <= pw, f"headline too wide: {panel['headline']} {hw}px"
    draw.text((x, y + 24), panel["headline"], font=head_f, fill=INK)
    art_box = (x, y + 60, x + pw, y + 170)
    panel["art"](draw, art_box)
    lines = wrap(draw, panel["caption"], cap_f, pw)
    assert len(lines) <= 2, f"caption too long: {panel['caption']}"
    for i, line in enumerate(lines):
        draw.text((x, y + 176 + i * 20), line, font=cap_f, fill=INK)


# ---------------------------------------------------------------- main
def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    draw_masthead(draw)

    # ---- lead story
    y = 138
    kicker_f = font(SANS_B, 18)
    draw.text((MARGIN, y), "UNITED STATES  —  LEAD STORY", font=kicker_f, fill=RED)
    head_f = font(SERIF_B, 32)
    headline = "FIRING SQUAD EXECUTES FORT HOOD GUNMAN"
    hw = text_w(draw, headline, head_f)
    assert hw <= CW, f"lead headline too wide: {hw}px"
    draw.text((MARGIN, y + 26), headline, font=head_f, fill=INK)
    sub_f = font(SANS, 20)
    sub = ("Nidal Hasan, 56, is shot by a 14-soldier firing squad at the Texas "
           "base where he killed 13 people in 2009 — the first U.S. military "
           "execution since 1961.")
    sub_lines = wrap(draw, sub, sub_f, CW)
    assert len(sub_lines) <= 2, f"subhead too long: {sub_lines}"
    for i, line in enumerate(sub_lines):
        draw.text((MARGIN, y + 78 + i * 26), line, font=sub_f, fill=INK)
    art_y0 = y + 138
    draw_lead_art(draw, (MARGIN, art_y0, W - MARGIN, art_y0 + 152))
    cap_f = font(SERIF, 17)
    draw.text((MARGIN, art_y0 + 158),
              "FORT HOOD, TEXAS — PRONOUNCED DEAD 1:17 P.M. CST",
              font=cap_f, fill=MUTED)

    # ---- rule + 2x2 panels
    py = art_y0 + 190
    draw.line([(MARGIN, py), (W - MARGIN, py)], fill=RULE, width=2)
    py += 14
    positions = [(MARGIN, py), (MARGIN + 464 + 32, py),
                 (MARGIN, py + 216 + 12), (MARGIN + 464 + 32, py + 216 + 12)]
    for panel, (px, pyy) in zip(PANELS, positions):
        draw_panel(draw, px, pyy, panel)

    # ---- briefs strip
    by = py + 2 * 216 + 12 + 12
    draw.line([(MARGIN, by), (W - MARGIN, by)], fill=RULE, width=2)
    brief_f = font(SANS, 18)
    briefs = ("IN BRIEF:  Sarov blast kills 5.  •  Bolton jailed.  •  "
              "Waltz named press secretary.  •  Lagarde to chair WEF.")
    bw = text_w(draw, briefs, brief_f)
    assert bw <= CW, f"briefs too wide: {bw}px"
    draw.text((MARGIN, by + 12), briefs, font=brief_f, fill=INK)
    draw.line([(MARGIN, by + 44), (W - MARGIN, by + 44)], fill=RULE, width=1)

    # ---- footer
    foot_f = font(SANS, 15)
    draw.text((MARGIN, by + 54),
              "Sources: U.S. Army, AP, Reuters, CNN, Al Jazeera, AFP, Xinhua  |  "
              "Drawn with PIL, no photos.",
              font=foot_f, fill=MUTED)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
        outpath = os.path.join(outdir, "entry.png")
        img.save(outpath, "PNG")
    except OSError:
        outpath = os.path.join(".", "entry.png")
        img.save(outpath, "PNG")
    print(f"wrote {outpath} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
