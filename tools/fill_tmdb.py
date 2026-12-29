"""Fill each film's facts and still from TMDB (The Movie Database).

Usually GitHub runs this for you: repo → Actions → "Fill film facts from TMDB"
→ Run workflow. It needs a TMDB key saved as the repo secret TMDB_API_KEY
(either the long "API Read Access Token" or the shorter "API Key" works).

To run it on your own computer instead:
    $env:TMDB_API_KEY = "your token"        (PowerShell)
    python tools/fill_tmdb.py

What it fills for every film in films.yaml and every review in reviews/:
    tmdb_id          which TMDB film it matched (change this to fix a wrong match)
    director, writers, stars, cinematographer, production, country, runtime,
    language, trailer_url, where_to_watch (US streaming, from JustWatch via TMDB)
    still            a wide still, saved to static/img/stills/<slug>.jpg

It never overwrites something you've filled in by hand. Only [placeholders],
empty values and runtime 0 get filled. Add --force to refresh everything it
fills (your essays and standfirsts are never touched).

Stills: it compares each film's top 8 TMDB stills and picks the one that will
print best as a halftone (most contrast, not too dark), then writes its number
as "backdrop: N". To choose a different one, change N and run with --stills
(the "stills only" box on the button). 1 = TMDB's most popular still.
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import io

import numpy as np
import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from halftone import crop_to   # noqa: E402  (same crop the site uses)

REPO = Path(__file__).resolve().parent.parent
FILMS_FILE = REPO / "films.yaml"
REVIEWS_DIR = REPO / "reviews"      # standalone reviews: one film per file
STILLS = REPO / "static" / "img" / "stills"
API = "https://api.themoviedb.org/3"
IMAGES = "https://image.tmdb.org/t/p/w1280"
PREVIEW = "https://image.tmdb.org/t/p/w300"
CANDIDATES = 8      # how many of TMDB's top stills to compare when picking automatically

# Short country names for the Cinematheque-style fact line.
COUNTRY_NAMES = {"US": "USA", "GB": "UK", "KR": "South Korea", "AE": "UAE"}

# The order fields appear in films.yaml (new fields are added after letterboxd_url).
FILLED = ["tmdb_id", "director", "country", "runtime", "language", "writers", "stars",
          "cinematographer", "production", "trailer_url", "where_to_watch"]


# ---------- Talking to TMDB ----------

class TMDB:
    def __init__(self, key):
        self.session = requests.Session()
        if key.startswith("eyJ"):           # API Read Access Token
            self.session.headers["Authorization"] = f"Bearer {key}"
            self.params = {}
        else:                               # short API Key
            self.params = {"api_key": key}

    def get(self, path, **params):
        for attempt in range(4):
            r = self.session.get(API + path, params={**self.params, **params}, timeout=30)
            if r.status_code == 429:        # too many requests: wait and try again
                time.sleep(2 + attempt * 2)
                continue
            r.raise_for_status()
            return r.json()
        r.raise_for_status()

    def find(self, title, year):
        """Search by title. Among films with the same title released within a year
        of ours, pick the most popular (so a festival short with the same name
        doesn't beat the real thing). Returns a TMDB id or None."""
        pool = {}
        for params in ({"primary_release_year": year}, {"year": year}, {}):
            for m in self.get("/search/movie", query=title, include_adult="false", **params)["results"]:
                pool[m["id"]] = m
        if not pool:
            return None

        def score(m):
            y = int((m.get("release_date") or "0")[:4] or 0)
            same_title = m.get("title", "").lower() == title.lower()
            return (same_title, abs(y - int(year)) <= 1, m.get("popularity", 0))
        return max(pool.values(), key=score)["id"]

    def details(self, tmdb_id):
        return self.get(f"/movie/{tmdb_id}", append_to_response="credits,videos,images,watch/providers",
                        include_image_language="en,null")


# ---------- Turning TMDB's answer into our fields ----------

def names(people, limit):
    seen = []
    for p in people:
        if p["name"] not in seen:
            seen.append(p["name"])
    return ", ".join(seen[:limit])


def facts_from(d):
    crew = d.get("credits", {}).get("crew", [])
    cast = d.get("credits", {}).get("cast", [])
    lang = d.get("original_language")
    language = next((l["english_name"] for l in d.get("spoken_languages", []) if l["iso_639_1"] == lang), "")
    countries = [COUNTRY_NAMES.get(c["iso_3166_1"], c["name"]) for c in d.get("production_countries", [])]

    videos = [v for v in d.get("videos", {}).get("results", []) if v["site"] == "YouTube"]
    videos.sort(key=lambda v: (v["type"] == "Trailer", v.get("official", False), v.get("published_at", "")), reverse=True)
    trailer = f"https://www.youtube.com/watch?v={videos[0]['key']}" if videos else ""

    us = d.get("watch/providers", {}).get("results", {}).get("US", {})
    watch, seen = [], set()
    for p in us.get("flatrate", []):
        name = p["provider_name"]
        # Skip add-on versions of the same service ("HBO Max Amazon Channel", "Netflix Standard with Ads").
        if re.search(r"channel|with ads", name, re.IGNORECASE):
            continue
        if name not in seen:
            seen.add(name)
            watch.append({"label": name, "url": us.get("link", "")})
    watch = watch[:3]

    return {
        "tmdb_id": d["id"],
        "director": names([c for c in crew if c["job"] == "Director"], 2),
        "country": " / ".join(countries[:2]),
        "runtime": d.get("runtime") or 0,
        "language": language,
        "writers": names([c for c in crew if c["job"] in ("Screenplay", "Writer")], 3)
                   or names([c for c in crew if c["department"] == "Writing"], 3),
        "stars": names(sorted(cast, key=lambda c: c.get("order", 99)), 4),
        "cinematographer": names([c for c in crew if c["job"] == "Director of Photography"], 2),
        "production": names(d.get("production_companies", []), 2),
        "trailer_url": trailer,
        "where_to_watch": watch,
    }


def backdrops(d):
    """Wide stills, best first: TMDB's most-voted, and ones with no text on them."""
    shots = d.get("images", {}).get("backdrops", [])
    shots.sort(key=lambda b: (b.get("iso_639_1") is None, b.get("vote_count", 0), b.get("vote_average", 0)), reverse=True)
    return [b["file_path"] for b in shots]


def halftone_score(img):
    """How good a still will look as a halftone: higher = better.
    Rewards contrast (a spread of lights and darks) and penalises frames that
    are mostly very dark (they print as solid ink) or washed out."""
    gray = np.asarray(crop_to(img.convert("L"), (300, 200), 0.4), dtype=np.float32) / 255
    mean, spread = gray.mean(), gray.std()
    return spread - 0.8 * max(0.0, 0.32 - mean) - 0.4 * max(0.0, mean - 0.75)


def auto_pick(tmdb, shots):
    """Look at the top few stills and return the number (1 = first) of the clearest."""
    best_n, best_score = 1, -1.0
    for n, path in enumerate(shots[:CANDIDATES], start=1):
        try:
            r = tmdb.session.get(PREVIEW + path, timeout=30)
            r.raise_for_status()
            score = halftone_score(Image.open(io.BytesIO(r.content)))
        except Exception:
            continue
        if score > best_score:
            best_n, best_score = n, score
    return best_n


# ---------- Editing films.yaml without disturbing anything else ----------

def film_blocks(lines):
    starts = [i for i, l in enumerate(lines) if l.strip().startswith("- rank:")]
    if not starts:                          # a file in reviews/: the whole file is one film
        return [(0, len(lines))]
    return [(s, starts[n + 1] if n + 1 < len(starts) else len(lines)) for n, s in enumerate(starts)]


def find_rank(lines, start):
    """The film's rank, or 0 for a standalone review (which has none)."""
    m = re.match(r"^\s*- rank:\s*(\d+)", lines[start])
    return int(m.group(1)) if m else 0


def find_field(lines, start, end, name):
    for i in range(start, end):
        m = re.match(rf"^(\s*){re.escape(name)}:\s?(.*)$", lines[i])
        if m:
            return i, m.group(2).strip()
    return None, None


def is_empty(value):
    v = (value or "").strip()
    return v in ("", '""', "''", "0", "[]") or v.strip('"').startswith("[")


def as_yaml(value):
    if isinstance(value, int):
        return str(value)
    return json.dumps(value, ensure_ascii=False)     # JSON is valid YAML for strings and lists


def set_field(lines, start, end, name, value, force):
    """Set one field in a film's block. Returns 1 if the block grew by a line."""
    i, current = find_field(lines, start, end, name)
    if i is None:
        anchor, _ = find_field(lines, start, end, "letterboxd_url")
        anchor = anchor if anchor is not None else start
        # Keep the new fields in a tidy order after letterboxd_url.
        insert_at = anchor + 1
        for other in FILLED[:FILLED.index(name)] if name in FILLED else []:
            j, _ = find_field(lines, start, end, other)
            if j is not None and j >= insert_at:
                insert_at = j + 1
        indent = re.match(r"^(\s*)", lines[anchor]).group(1) if anchor != start else "    "
        lines.insert(insert_at, f"{indent}{name}: {as_yaml(value)}")
        return 1
    if force or is_empty(current):
        indent = re.match(r"^(\s*)", lines[i]).group(1)
        lines[i] = f"{indent}{name}: {as_yaml(value)}"
    return 0


# ---------- Main ----------

def run(tmdb, films_path, force, download=True, stills_only=False):
    lines = films_path.read_text(encoding="utf-8").split("\n")
    report = []
    # Bottom-up, so inserting lines doesn't shift blocks still to do.
    for start, end in reversed(film_blocks(lines)):
        rank = find_rank(lines, start)
        _, title = find_field(lines, start, end, "title")
        if title is None:
            continue                          # "review: cliff-booth": filled in that review's own file
        _, year = find_field(lines, start, end, "year")
        _, slug = find_field(lines, start, end, "slug")
        _, tmdb_id = find_field(lines, start, end, "tmdb_id")
        _, still = find_field(lines, start, end, "still")
        _, pick = find_field(lines, start, end, "backdrop")
        title = json.loads(title) if title.startswith('"') else title
        slug = slug.strip('"') if slug else films_path.stem      # a review's file name is its slug

        tmdb_id = int(tmdb_id) if tmdb_id and tmdb_id.isdigit() else tmdb.find(title, year)
        if not tmdb_id:
            report.append((rank, title, "NOT FOUND on TMDB: add its tmdb_id by hand"))
            continue
        d = tmdb.details(tmdb_id)
        facts = facts_from(d)
        found_year = (d.get("release_date") or "????")[:4]

        for name in ([] if stills_only else FILLED):
            if facts.get(name) in ("", 0, []) and name != "tmdb_id":
                continue                      # TMDB doesn't know it yet: leave the placeholder
            end += set_field(lines, start, end, name, facts[name], force)

        note = f"matched TMDB {tmdb_id} ({d.get('title')}, {found_year})"
        if found_year != str(year):
            note += f"  ← CHECK: year in {films_path.name} is {year}"

        shots = backdrops(d)
        own_still = still and f"img/stills/{slug}.jpg" not in still   # a still you made yourself: never replace it
        if own_still:
            note += ", keeping your own still"
        elif (not still or force or stills_only) and shots:
            if pick and pick.isdigit():
                n = int(pick)                 # you chose this one: keep it
            else:
                n = auto_pick(tmdb, shots) if download else 1
                end += set_field(lines, start, end, "backdrop", n, True)
            path = shots[min(n, len(shots)) - 1]
            rel = f"img/stills/{slug}.jpg"
            if download:
                STILLS.mkdir(parents=True, exist_ok=True)
                img = tmdb.session.get(IMAGES + path, timeout=60)
                img.raise_for_status()
                (REPO / "static" / rel).write_bytes(img.content)
            end += set_field(lines, start, end, "still", rel, True)
            note += f", still {min(n, len(shots))} of {len(shots)}"
        elif not shots:
            note += ", no stills on TMDB yet"
        report.append((rank, title, note))

    films_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Filled {films_path.name} from TMDB. Check any line marked CHECK or NOT FOUND:\n")
    for rank, title, note in sorted(report, reverse=True):
        print(f"  {f'No. {rank:>2}' if rank else 'Review'}  {title}: {note}")
    print()


def candidates(tmdb, films_path, slugs, out_dir, count=16):
    """Download the top few stills for some films, to choose from by eye.
    Saves out_dir/<slug>/<n>.jpg, where n is the number to use as "backdrop: n".
    Doesn't change films.yaml."""
    lines = films_path.read_text(encoding="utf-8").split("\n")
    wanted = {s.strip() for s in slugs.split(",") if s.strip()}
    for start, end in film_blocks(lines):
        _, slug = find_field(lines, start, end, "slug")
        _, tmdb_id = find_field(lines, start, end, "tmdb_id")
        slug = slug.strip('"') if slug else films_path.stem
        if slug not in wanted or not tmdb_id:
            continue
        shots = backdrops(tmdb.details(int(tmdb_id)))
        folder = out_dir / slug
        folder.mkdir(parents=True, exist_ok=True)
        for n, path in enumerate(shots[:count], start=1):
            r = tmdb.session.get("https://image.tmdb.org/t/p/w780" + path, timeout=60)
            if r.ok:
                (folder / f"{n}.jpg").write_bytes(r.content)
        print(f"  {slug}: saved {min(count, len(shots))} of {len(shots)} stills")


def main():
    parser = argparse.ArgumentParser(description="Fill film facts and stills from TMDB.")
    parser.add_argument("--force", action="store_true", help="refresh facts and stills that are already filled in")
    parser.add_argument("--stills", action="store_true",
                        help="only re-pick and re-download stills (films with a backdrop number keep theirs)")
    parser.add_argument("--candidates", default="",
                        help="comma-separated slugs: download their top 16 stills into candidates/ to choose from")
    parser.add_argument("--films", help="one file to update (default: films.yaml and everything in reviews/)")
    args = parser.parse_args()
    key = os.environ.get("TMDB_API_KEY", "").strip()
    if not key:
        sys.exit("No TMDB key found. Set TMDB_API_KEY (see the top of this file).")
    if args.films:
        files = [Path(args.films)]
    else:
        files = [FILMS_FILE] + [p for p in sorted(REVIEWS_DIR.glob("*.yaml")) if not p.name.startswith("_")]
    for path in files:
        if args.candidates:
            candidates(TMDB(key), path, args.candidates, REPO / "candidates")
        else:
            run(TMDB(key), path, args.force, stills_only=args.stills)


if __name__ == "__main__":
    main()
