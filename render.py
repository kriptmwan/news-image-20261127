#!/usr/bin/env python3
"""Render THE WORLD — Friday, 27 November 2026 (1024x1024 newspaper front page).

Draws the front page from scratch with PIL primitives and DejaVu fonts.
No network, no external images. Deterministic: same bytes every run.
Every story was verified by live web search on 27 Nov 2026; see build log.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (163, 22, 33)
GRAY = (85, 85, 85)
LIGHT = (214, 206, 190)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, fill, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(draw, x, y, text, fnt=SANS_B(14)):
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + 20


def scales_of_justice(draw, cx, top, h, ink=INK):
    """Draw a balanced scales-of-justice figure centred at cx, from top, height h."""
    base_y = top + h
    post_top = top + 18
    # finial
    draw.ellipse([cx - 7, top, cx + 7, top + 14], outline=ink, width=3)
    # post
    draw.line([(cx, post_top), (cx, base_y - 14)], fill=ink, width=5)
    # beam
    beam_y = post_top + 12
    draw.line([(cx - 118, beam_y), (cx + 118, beam_y)], fill=ink, width=5)
    draw.ellipse([cx - 5, beam_y - 5, cx + 5, beam_y + 5], fill=ink)
    for side in (-1, 1):
        px = cx + side * 118
        # chains
        draw.line([(px, beam_y), (px - 34, beam_y + 78)], fill=ink, width=2)
        draw.line([(px, beam_y), (px + 34, beam_y + 78)], fill=ink, width=2)
        draw.line([(px, beam_y), (px, beam_y + 78)], fill=ink, width=2)
        # pan: half-ellipse bowl
        draw.arc([px - 38, beam_y + 62, px + 38, beam_y + 104],
                 start=0, end=180, fill=ink, width=4)
        draw.line([(px - 38, beam_y + 82), (px + 38, beam_y + 82)], fill=ink, width=3)
    # base
    draw.line([(cx - 52, base_y - 14), (cx + 52, base_y - 14)], fill=ink, width=5)
    draw.line([(cx - 70, base_y), (cx + 70, base_y)], fill=ink, width=5)


def tower_icon(draw, x, y, s=64, ink=INK):
    """Small broadcast tower with signal arcs."""
    cx = x + s // 2
    draw.line([(cx, y + 6), (x + 8, y + s - 4)], fill=ink, width=3)
    draw.line([(cx, y + 6), (x + s - 8, y + s - 4)], fill=ink, width=3)
    draw.line([(x + 16, y + s - 20), (x + s - 16, y + s - 20)], fill=ink, width=3)
    draw.line([(x + 12, y + s - 6), (x + s - 12, y + s - 6)], fill=ink, width=3)
    draw.ellipse([cx - 4, y, cx + 4, y + 8], fill=ink)
    for r in (14, 24):
        draw.arc([cx - r, y - r + 4, cx + r, y + r + 4],
                 start=300, end=60, fill=ink, width=2)


def globe_icon(draw, x, y, s=56, ink=INK):
    """Small globe with meridians."""
    cx, cy = x + s // 2, y + s // 2
    r = s // 2 - 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ink, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=ink, width=2)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=ink, width=2)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2],
             start=180, end=360, fill=ink, width=2)


def cross_icon(draw, x, y, s=56, ink=RED):
    """Medical cross in a circle."""
    cx, cy = x + s // 2, y + s // 2
    r = s // 2 - 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ink, width=3)
    w = 9
    draw.rectangle([cx - w // 2, cy - 16, cx + w // 2, cy + 16], fill=ink)
    draw.rectangle([cx - 16, cy - w // 2, cx + 16, cy + w // 2], fill=ink)


def courthouse_icon(draw, x, y, s=56, ink=INK):
    """Mini courthouse: pediment triangle + three columns + base."""
    # pediment
    draw.polygon([(x + 4, y + 16), (x + s // 2, y + 2), (x + s - 4, y + 16)],
                 outline=ink, width=3)
    # columns
    for cx in (x + 12, x + s // 2, x + s - 12):
        draw.line([(cx, y + 20), (cx, y + s - 12)], fill=ink, width=4)
    # base
    draw.line([(x + 4, y + s - 8), (x + s - 4, y + s - 8)], fill=ink, width=3)
    draw.line([(x + 2, y + s - 3), (x + s - 2, y + s - 3)], fill=ink, width=3)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer double border
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=1)

    # ---- masthead ----
    d.text((W // 2, 30), "THE WORLD", font=SERIF_B(74), fill=INK, anchor="ma")
    rule(d, 36, 118, W - 36, 2)
    d.text((W // 2, 126), "FRIDAY, 27 NOVEMBER 2026", font=SANS_B(19), fill=INK, anchor="ma")
    d.text((W // 2, 152), "THE DAY IN ONE PAGE  •  No. 331", font=SANS(13), fill=GRAY, anchor="ma")
    rule(d, 36, 178, W - 36, 3)

    # ---- lead: Myanmar / ICJ ----
    y = 192
    kicker(d, 36, y, "THE HAGUE  —  THE WORLD COURT")
    head = SERIF_B(45)
    d.text((36, 218), "MYANMAR DISMISSES", font=head, fill=INK)
    d.text((36, 266), "GENOCIDE RULING", font=head, fill=INK)
    deck = ("Naypyidaw rejects parts of the world court's 9–6 verdict that its "
            "army committed genocide against the Rohingya in 2017 — and the "
            "order to pay compensation and let refugees go home.")
    para(d, 36, 322, deck, SERIF(17), INK, 560, 24)
    d.text((36, 420), "The court ruled on 19 November. Myanmar answered on Friday.",
           font=SANS(14), fill=GRAY)
    d.text((36, 442), "The verdict was the first time a state has ever been found",
           font=SANS(14), fill=GRAY)
    d.text((36, 464), "guilty of genocide by an international court.",
           font=SANS(14), fill=GRAY)
    # lead visual panel: scales of justice
    d.rectangle([620, 192, 988, 486], outline=INK, width=2)
    d.text((804, 202), "THE HAGUE", font=SANS_B(13), fill=RED, anchor="ma")
    scales_of_justice(d, 804, 232, 190)
    d.text((804, 436), "THE COURT RULED 9–6", font=SANS_B(16), fill=INK, anchor="ma")
    d.text((804, 460), "Myanmar must report within two years.",
           font=SANS(12), fill=GRAY, anchor="ma")
    rule(d, 36, 500, W - 36, 2)

    # ---- secondary row: FCC / Ebola ----
    y = 516
    # left: FCC / ABC
    kicker(d, 36, y, "WASHINGTON  —  MEDIA")
    tower_icon(d, 420, 516, 56)
    d.text((36, 542), "JUDGE HALTS FCC", font=SERIF_B(27), fill=INK)
    d.text((36, 574), "REVIEW OF ABC", font=SERIF_B(27), fill=INK)
    body1 = ("A federal judge stopped the regulator's review of ABC stations, "
             "citing possible retaliation over coverage of President Trump.")
    para(d, 36, 612, body1, SANS(15), INK, 452, 21)
    # right: Ebola
    kicker(d, 528, y, "KINSHASA  —  HEALTH")
    cross_icon(d, 920, 516, 56)
    d.text((528, 542), "EBOLA PASSES 12,000", font=SERIF_B(27), fill=INK)
    d.text((528, 574), "IN CONGO", font=SERIF_B(27), fill=INK)
    body2 = ("Cases topped 12,000 as unrest forced aid teams to pull back "
             "from the outbreak's heartland.")
    para(d, 528, 612, body2, SANS(15), INK, 452, 21)
    d.rectangle([528, 692, 760, 748], outline=RED, width=2)
    d.text((644, 706), "12,000+ CASES", font=SANS_B(22), fill=RED, anchor="ma")
    d.line([(512, 516), (512, 748)], fill=LIGHT, width=2)
    rule(d, 36, 766, W - 36, 2)

    # ---- third row: Depardieu / G20 ----
    y = 782
    kicker(d, 36, y, "PARIS  —  COURTS")
    courthouse_icon(d, 420, 782, 52)
    d.text((36, 808), "DEPARDIEU TO FACE TRIAL", font=SERIF_B(23), fill=INK)
    para(d, 36, 842, "The French actor was ordered to stand trial on sexual "
                      "assault charges.", SANS(14), INK, 452, 20)
    kicker(d, 528, y, "FLORIDA  —  DIPLOMACY")
    globe_icon(d, 920, 782, 52)
    d.text((528, 808), "PUTIN 'CAN COME' TO G20", font=SERIF_B(23), fill=INK)
    para(d, 528, 842, "Trump said the Russian leader may attend the December "
                       "summit in Florida if he wants; the Kremlin has not decided.",
         SANS(14), INK, 452, 20)
    d.line([(512, 782), (512, 902)], fill=LIGHT, width=2)
    rule(d, 36, 918, W - 36, 2)

    # ---- bottom rail: ALSO TODAY ----
    y = 932
    d.text((36, y), "ALSO TODAY", font=SANS_B(13), fill=RED)
    rail = ("Sweden summons Russia's envoy over an airspace violation  •  "
            "Drone briefly enters Latvian airspace  •  Knesset advances Oct. 7 "
            "inquiry bill  •  New Zealand coalition one seat short of a majority  •  "
            "Bogor: all 13 dead miners identified  •  Georgia warns of "
            "annexation by Russia")
    para(d, 36, 954, rail, SANS(13), INK, W - 72, 18)

    return img


def main():
    img = render()
    assert img.size == (1024, 1024), img.size
    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
