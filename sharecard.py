"""Share images: the picture that shows up when someone posts a link.

build.py calls these during the build:
    make_home_card(...)  -> one card for the home page (the masthead)
    make_film_card(...)  -> one card per live film: "No. 20 / CLAYFACE" on the
                            film's ink, over its halftone still if it has one

Every card is 1200 x 630 pixels, the size LinkedIn, iMessage, Slack, X and
Facebook all expect.

The fonts live in the fonts/ folder (free fonts under the SIL Open Font License).
They're only used here, to draw the cards. The website itself loads its fonts
from Google Fonts.

Finished cards are cached in .cache/share, so unchanged cards aren't redrawn.
"""

import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from halftone import CELLS, RECIPE_VERSION, crop_to, halftone

FONTS = Path(__file__).parent / "fonts"
W, H = 1200, 630
CARD_VERSION = "4"   # bump this when you change the drawing code, so old cards get redrawn

# The Sunset cascade behind the logo, back to front: Cobalt, Plum, Rose, Tomato, Mustard.
CASCADE = ["#2F4E9C", "#7A3B6B", "#B84A62", "#C8452F", "#B8861F"]


def font(name, size):
    files = {
        "anton": "Anton-Regular.ttf",
        "bowlby": "BowlbyOne-Regular.ttf",
        "sans": "IBMPlexSans-Medium.ttf",
        "cond": "IBMPlexSansCondensed-Bold.ttf",
    }
    return ImageFont.truetype(str(FONTS / files[name]), size)


def text_width(draw, text, fnt, spacing=0):
    return draw.textlength(text, font=fnt) + spacing * max(len(text) - 1, 0)


def draw_spaced(draw, xy, text, fnt, fill, spacing):
    """Draw text with extra letter spacing (like the site's small caps labels)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing


def striped_text(card, xy, text, fnt, stripe, gap):
    """The New Bev logo look: white text cut into horizontal stripes."""
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).text(xy, text, font=fnt, fill=255)
    rows = (np.arange(card.size[1]) % (stripe + gap)) < stripe
    stripes = np.repeat(rows[:, None], card.size[0], axis=1)
    mask = Image.fromarray((np.asarray(mask) * stripes).astype("uint8"))
    card.paste((255, 255, 255), (0, 0), mask)


def cascade_logo(card, xy, text, size):
    """The full logo: five ink copies stepping down-right, striped white on top."""
    fnt = font("bowlby", size)
    draw = ImageDraw.Draw(card)
    step = size * 0.034
    x, y = xy
    for i, color in enumerate(CASCADE):
        k = len(CASCADE) - i
        draw.text((x + k * step, y + k * step), text, font=fnt, fill=color)
    striped_text(card, xy, text, fnt, stripe=max(2, round(size * 0.05)), gap=max(1, round(size * 0.021)))


def dot_paper(ink, deep, cell=9, radius=2.9):
    """A plain halftone background in the film's ink (used when there's no still)."""
    ss = 3
    tile = Image.new("RGB", (cell * ss, cell * ss), ink)
    c, r = cell * ss / 2, radius * ss
    ImageDraw.Draw(tile).ellipse((c - r, c - r, c + r, c + r), fill=deep)
    tile = tile.resize((cell, cell), Image.LANCZOS)
    paper = Image.new("RGB", (W, H))
    for y in range(0, H, cell):
        for x in range(0, W, cell):
            paper.paste(tile, (x, y))
    return paper


def fit_title(draw, title, max_w, max_h, max_lines=2, start=190, smallest=70):
    """Find the biggest Anton size where the title fits in max_lines lines,
    and the rank plus title fit in max_h pixels of height. Returns (font, lines)."""
    words = title.upper().split()
    for size in range(start, smallest - 1, -4):
        fnt = font("anton", size)
        lines, line = [], ""
        for word in words:
            trial = f"{line} {word}".strip()
            if text_width(draw, trial, fnt) <= max_w:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        lines.append(line)
        height = len(lines) * size * 0.92 + size * 0.63 * 0.95   # title lines + "NO. 20" above them
        if (len(lines) <= max_lines and height <= max_h
                and all(text_width(draw, l, fnt) <= max_w for l in lines)):
            return fnt, lines
    return font("anton", smallest), lines


def cached(cache_dir, key, out_path, draw_fn):
    """Draw a card only if its inputs changed since last time."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    name = hashlib.md5(json.dumps(key, sort_keys=True).encode()).hexdigest()[:12] + ".png"
    hit = cache_dir / name
    if not hit.exists():
        draw_fn().save(hit, optimize=True)
    out_path.write_bytes(hit.read_bytes())


def make_home_card(site, inks, out_path, cache_dir):
    key = ["home", CARD_VERSION, site["year"], site["list_size"], site["url"], [k["ink"] for k in inks]]

    def draw_it():
        card = Image.new("RGB", (W, H), "#000")
        draw = ImageDraw.Draw(card)
        cascade_logo(card, (64, 118), f"TOP {site['list_size']} FILMS", 128)
        big = font("bowlby", 46)
        draw.text((66, 330), f"OF {site['year']}", font=big, fill="#fff")
        web = font("bowlby", 32)
        address = site["url"].replace("https://", "").upper()
        draw.text((W - 64 - text_width(draw, address, web), 342), address, font=web, fill="#fff")
        for i, k in enumerate(inks):
            x = 66 + i * 52
            draw.rectangle((x, 440, x + 43, 456), fill=k["ink"])
        draw_spaced(draw, (66, 500), f"MY {site['list_size']} FAVORITE FILMS OF THE YEAR", font("cond", 22), "#FF8A7F", 3)
        return card

    cached(cache_dir, key, out_path, draw_it)


def make_film_card(film, site, still_path, out_path, cache_dir):
    ink = film["ink"]
    still_bytes = hashlib.md5(still_path.read_bytes()).hexdigest() if still_path else None
    key = ["film", CARD_VERSION, RECIPE_VERSION, film.get("rank"), film.get("label"), film["title"], film["fact_line"],
           ink, still_bytes, film.get("still_focus_y", 0.4), site["year"], site["list_size"]]
    if film.get("still_top"):
        key.append("still_top")
    if film.get("standalone"):
        key.append("standalone")

    def draw_it():
        if still_path and film.get("still_top"):
            # still_top: start the picture below the black bar and keep its top edge, so faces show.
            original = Image.open(still_path).convert("RGB")
            card = Image.new("RGB", (W, H), "#000")
            card.paste(halftone(crop_to(original, (W, H - 96), 0), ink["ink"], ink["deep"], CELLS["share"]), (0, 96))
        elif still_path:
            original = Image.open(still_path).convert("RGB")
            card = halftone(crop_to(original, (W, H), film.get("still_focus_y", 0.4)), ink["ink"], ink["deep"], CELLS["share"])
        else:
            card = dot_paper(ink["ink"], ink["deep"])
        draw = ImageDraw.Draw(card)

        # Black bar across the top: small striped logo + label in the film's pale tint.
        draw.rectangle((0, 0, W, 96), fill="#000")
        logo = "FILM REVIEWS" if film.get("standalone") else f"TOP {site['list_size']} FILMS"
        striped_text(card, (34, 20), logo, font("bowlby", 40), stripe=3, gap=2)
        label = "NOW SHOWING" if film.get("standalone") else f"OF {site['year']} · NOW SHOWING"
        lab = font("cond", 22)
        draw_spaced(draw, (W - 34 - text_width(draw, label, lab, 3), 35), label, lab, ink["tint"], 3)

        # Rank, title and fact line, stacked up from the bottom-left corner.
        left, bottom = 56, H - 52
        fact_font = font("sans", 30)
        # Room for the rank and title: from just under the top bar to just above the fact line.
        room = (bottom - 36 - 14) - (96 + 34)
        title_font, lines = fit_title(draw, film["title"], W - left * 2, room)
        rank_font = font("anton", round(title_font.size * 0.63))
        line_h = round(title_font.size * 0.92)

        y = bottom - 36
        draw.text((left, y), film["fact_line"], font=fact_font, fill="#fff")
        y -= 14
        for line in reversed(lines):
            top_gap = title_font.getbbox(line)[1]
            y -= line_h
            draw.text((left, y - top_gap), line, font=title_font, fill="#fff")
        rank = (film.get("label") or f"No. {film['rank']}").upper()
        y -= round(rank_font.size * 0.95)
        draw.text((left, y - rank_font.getbbox(rank)[1]), rank, font=rank_font, fill="#fff")
        return card

    cached(cache_dir, key, out_path, draw_it)
