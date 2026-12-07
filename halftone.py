"""The halftone print look, baked into the image files.

build.py calls make_halftones() for every film that has a still.
Each still becomes a dot pattern printed in that film's one ink,
like a cinema calendar printed on a cheap press.

Two kinds of copy are saved into the built site:
    <slug>-cover-<hash>.png   wide, DEEP version (ink paper, dark dots)
                              for the film page cover, so white text reads on it
    <slug>-tile-<hash>.png    LIGHT version (pale tint paper, ink dots)
                              for the tiles and banners on the home page

How it works, step by step:
    1. Crop the still to the right shape.
    2. Turn it gray and boost the contrast a little.
    3. Split it into a grid of small squares.
    4. In each square, draw one round dot: darker square = bigger dot.
    5. Draw everything 3x bigger, then shrink it, so the dots have smooth edges.

To change the look, edit the numbers in RECIPE below and rebuild.
"""

import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from skimage import exposure

RECIPE = {
    "cell": 6,            # default grid square, in final pixels (bigger = chunkier dots). See CELLS below.
    "contrast": 1.1,      # above 1 = punchier dots (was 1.25 until Dec 6)
    "max_dot": 0.62,      # biggest dot radius, as a share of the cell (0.71 = dots touch)
    # "Pop" (added Dec 7): local contrast pulls faces out of dark stills,
    # like a photo editor's clarity slider. Set clarity to 0 to turn it off.
    "clarity": 0.012,     # local contrast strength (0.03 = strong and gritty)
    "gamma": 0.85,        # below 1 = brighter midtones
    "sharpen": 0,         # edge sharpening, in percent (0 = off; was 90 for a day, felt too intense)
    "supersample": 3,     # draw this many times bigger, then shrink (smoother dots)
}

SIZES = {
    "cover": (1600, 1000),   # film page cover
    "tile": (900, 600),      # home page tiles and banners
}

# Dot size per use. Browsers shrink images to fit the page; if the dots end up
# smaller than about 3 screen pixels they clash with the screen's pixel grid and
# show blotchy "moire" patterns. Covers are shown big, so they can have finer dots.
CELLS = {"cover": 5, "tile": 6, "share": 6}

RECIPE_VERSION = hashlib.md5(json.dumps([RECIPE, SIZES, CELLS], sort_keys=True).encode()).hexdigest()[:8]


def crop_to(img, size, focus_y):
    """Crop to the target shape (like object-fit: cover), then resize.
    focus_y: 0 = keep the top, 0.5 = middle, 1 = bottom."""
    target_w, target_h = size
    src_w, src_h = img.size
    scale = max(target_w / src_w, target_h / src_h)
    new_w, new_h = round(src_w * scale), round(src_h * scale)
    img = img.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - target_w) // 2
    top = round((new_h - target_h) * focus_y)
    return img.crop((left, top, left + target_w, top + target_h))


def halftone(img, paper, dot, cell=None):
    """Turn a cropped PIL image into dots of color 'dot' on 'paper' (both hex strings)."""
    R = RECIPE
    w, h = img.size
    ss = R["supersample"]
    cell = cell or R["cell"]

    # Gray, with the "pop" steps, then a little more contrast. 0 = black, 1 = white.
    gray = ImageOps.autocontrast(img.convert("L"), cutoff=1)
    g = np.asarray(gray, dtype=np.float32) / 255
    if R["clarity"]:
        g = exposure.equalize_adapthist(g, clip_limit=R["clarity"], kernel_size=max(g.shape) // 8)
    g = g ** R["gamma"]
    if R["sharpen"]:
        sharp = Image.fromarray((g * 255).clip(0, 255).astype("uint8"))
        sharp = sharp.filter(ImageFilter.UnsharpMask(radius=3, percent=R["sharpen"], threshold=2))
        g = np.asarray(sharp, dtype=np.float32) / 255
    g = np.clip((g - 0.5) * R["contrast"] + 0.5, 0, 1)

    big = Image.new("RGB", (w * ss, h * ss), paper)
    draw = ImageDraw.Draw(big)
    max_r = cell * R["max_dot"] * ss
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            darkness = 1 - g[y:y + cell, x:x + cell].mean()
            # Dot area follows darkness, so the radius follows its square root.
            r = max_r * (darkness ** 0.5)
            if r < 0.6 * ss:
                continue
            cx, cy = (x + cell / 2) * ss, (y + cell / 2) * ss
            draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=dot)
    return big.resize((w, h), Image.LANCZOS)


def make_halftones(src, out_dir, slug, ink, cache_dir, focus_y=0.4):
    """Make the cover and tile copies of one still. Returns their file names.
    ink = {"ink": "#hex", "tint": "#hex", "deep": "#hex"}.
    Finished images are cached, so unchanged stills aren't redone on every build."""
    src, out_dir, cache_dir = Path(src), Path(out_dir), Path(cache_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)

    # The fingerprint changes when the still, the ink or the recipe changes,
    # so browsers never show an old copy.
    key = f"{RECIPE_VERSION}-{focus_y}-{json.dumps(ink, sort_keys=True)}".encode()
    source_hash = hashlib.md5(src.read_bytes() + key).hexdigest()[:10]

    looks = {
        "cover": (ink["ink"], ink["deep"]),   # ink paper, dark dots
        "tile": (ink["tint"], ink["ink"]),    # pale paper, ink dots
    }
    names = {}
    original = None
    for kind, size in SIZES.items():
        name = f"{slug}-{kind}-{source_hash}.png"
        cached = cache_dir / name
        if not cached.exists():
            if original is None:
                original = Image.open(src).convert("RGB")
            paper, dot = looks[kind]
            halftone(crop_to(original, size, focus_y), paper, dot, CELLS[kind]).save(cached, optimize=True)
        (out_dir / name).write_bytes(cached.read_bytes())
        names[kind] = name
    return names
