"""Build the film site: the Top 20 list, plus standalone reviews.

What this script does, step by step:
  1. Reads every film from films.yaml.
  2. Keeps only the films that are live in the countdown.
  3. Checks each live film has the fields its page needs.
  4. Turns each film's still into a halftone print in its ink (see halftone.py).
  5. Fills in the HTML templates (in the templates/ folder) with that data.
  6. Does the same for each standalone review in the reviews/ folder.
  7. Writes the finished website into the _site/ folder.

Run it from this folder with:
    python build.py
"""

import hashlib
import re
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape

from halftone import make_halftones
from sharecard import make_film_card, make_home_card

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "films.yaml"
REVIEWS_DIR = ROOT / "reviews"      # one file per standalone review
REDIRECTS_FILE = ROOT / "redirects.yaml"   # old addresses and where they lead now
TEMPLATES = ROOT / "templates"
STATIC = ROOT / "static"
OUTPUT = ROOT / "_site"
STILL_CACHE = ROOT / ".cache" / "stills"
SHARE_CACHE = ROOT / ".cache" / "share"

# Every live film must have these filled in (not left as a [placeholder]).
REQUIRED_FIELDS = ["rank", "slug", "title", "year"]

# The ten print inks. Films take them in turn: No. 20 = Tomato, 19 = Mustard, ...
# ink = the main color, tint = pale paper, deep = dark dots on the cover.
INKS = [
    {"name": "Tomato",  "ink": "#C8452F", "tint": "#F2C9BE", "deep": "#4A1810"},
    {"name": "Mustard", "ink": "#B8861F", "tint": "#F1DFAE", "deep": "#4A3508"},
    {"name": "Teal",    "ink": "#2F7F7A", "tint": "#BFDCD8", "deep": "#0F3532"},
    {"name": "Cobalt",  "ink": "#2F4E9C", "tint": "#C3CDE8", "deep": "#101F44"},
    {"name": "Plum",    "ink": "#7A3B6B", "tint": "#DEC3D6", "deep": "#321628"},
    {"name": "Olive",   "ink": "#6F7A2F", "tint": "#DCDFB8", "deep": "#2C3110"},
    {"name": "Rust",    "ink": "#A8572B", "tint": "#EBCBB4", "deep": "#3A1A0A"},
    {"name": "Harbor",  "ink": "#1F5F8B", "tint": "#BBD3E4", "deep": "#0E2E44"},
    {"name": "Rose",    "ink": "#B84A62", "tint": "#EFC6CF", "deep": "#461821"},
    {"name": "Forest",  "ink": "#3E6B48", "tint": "#C5D9C9", "deep": "#16291A"},
]


def ink_for(rank, list_size=20):
    return INKS[(list_size - rank) % len(INKS)]


BUBBLE_LABEL = "On the Bubble"   # films ranked past the list size: just outside the top 20


def is_bubble(film, list_size):
    """True for a film ranked past the list (No. 21 and up). It stays on the
    site with an "On the Bubble" badge instead of a number."""
    return film["rank"] > list_size


def is_placeholder(value):
    """True if a field is empty or still a [placeholder]."""
    return not value or (isinstance(value, str) and value.strip().startswith("["))


def load_data():
    """Read films.yaml and return the site settings and the films (sorted 20 -> 1)."""
    with open(DATA_FILE, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    films = sorted(data.get("films") or [], key=lambda f: f["rank"], reverse=True)
    return data["site"], films


def load_reviews():
    """Read the standalone reviews: one .yaml file each in reviews/.
    The file name is the web address: cliff-booth.yaml -> /reviews/cliff-booth/.
    Files starting with "_" (like _template.yaml) are skipped.
    Returns them newest first, by their "reviewed" date."""
    reviews = []
    for path in sorted(REVIEWS_DIR.glob("*.yaml")):
        if path.name.startswith("_"):
            continue
        with open(path, encoding="utf-8") as f:
            review = yaml.safe_load(f) or {}
        review["slug"] = path.stem
        review["standalone"] = True
        reviews.append(review)
    return sorted(reviews, key=lambda r: str(r.get("reviewed") or ""), reverse=True)


def page_name(slug):
    """The film's permanent address under /reviews/: its slug without the year
    on the end. "mother-mary-2026" -> /reviews/mother-mary/"""
    return re.sub(r"-(19|20)\d\d$", "", slug)


def film_page(film):
    """page_name for a film on the list. A review file's name is used as it is."""
    return film["slug"] if film.get("review") else page_name(film.get("slug") or "")


def add_ranked_reviews(films, reviews):
    """A film in films.yaml can point to a review you already wrote:
          - rank: 9
            review: cliff-booth
    Its facts and essay then come from reviews/cliff-booth.yaml, so the film
    keeps its one page and the list only adds the rank."""
    by_slug = {r["slug"]: r for r in reviews}
    for i, film in enumerate(films):
        name = film.get("review")
        if not name:
            continue
        if name not in by_slug:
            raise SystemExit(f"films.yaml: No. {film['rank']} points to reviews/{name}.yaml, which doesn't exist")
        films[i] = {**by_slug[name], **film, "standalone": False}


def live_reviews(reviews):
    """Only reviews that say "live: true". The rest are left out completely."""
    return [r for r in reviews if r.get("live") is True]


def check_reviews(reviews, films):
    """Stop with a clear message if a live review isn't ready to publish."""
    problems = []
    list_pages = {page_name(f["slug"]) for f in films if not f.get("review")}
    ink_names = [k["name"] for k in INKS]
    for review in reviews:
        name = f"reviews/{review['slug']}.yaml"
        for field in ["title", "year", "reviewed", "standfirst", "essay"]:
            if is_placeholder(review.get(field)):
                problems.append(f"{name} is missing '{field}'")
        if review.get("ink") and review["ink"] not in ink_names:
            problems.append(f"{name} has an unknown ink. Pick one of: {', '.join(ink_names)}")
        if review["slug"] in list_pages:
            problems.append(f"{name} has the same address as a film in films.yaml. Rename the file")
        if review.get("still") and not (STATIC / review["still"]).exists():
            problems.append(f"{name} still not found: static/{review['still']}")
    if problems:
        raise SystemExit("Some reviews need fixing:\n  - " + "\n  - ".join(problems))


def ink_for_review(review):
    """The ink named in the review's file, or one picked from its file name
    (so it stays the same however many reviews you add)."""
    for ink in INKS:
        if ink["name"] == review.get("ink"):
            return ink
    return INKS[int(hashlib.md5(review["slug"].encode()).hexdigest(), 16) % len(INKS)]


def live_films(site, films):
    """Only films ranked at or above countdown_at are live. The rest are left
    out of the build completely, so nothing leaks."""
    live_from = site.get("countdown_at", 1)
    return [f for f in films if f["rank"] >= live_from]


def check_films(films):
    """Stop with a clear message if a live film is missing something."""
    problems = []
    seen, pages = set(), set()
    for film in films:
        name = film.get("title", "(untitled film)")
        for field in REQUIRED_FIELDS:
            if field != "rank" and is_placeholder(film.get(field)):
                problems.append(f"'{name}' is missing '{field}'")
        if film.get("rank") in seen:
            problems.append(f"Rank {film.get('rank')} is used more than once")
        seen.add(film.get("rank"))
        page = film_page(film)
        if page in pages:
            problems.append(f"'{name}' has the same address as another film: /reviews/{page}/")
        pages.add(page)
        if film.get("review") and film.get("live") is not True:
            problems.append(f"'{name}' is on the list, but reviews/{film['review']}.yaml doesn't say live: true")
        if film.get("still") and not (STATIC / film["still"]).exists():
            problems.append(f"'{name}' still not found: static/{film['still']}")
    if problems:
        raise SystemExit("films.yaml needs fixing:\n  - " + "\n  - ".join(problems))


def smart_quotes(text):
    """Turn typewriter quotes into curly ones: "x" -> “x”, it's -> it’s."""
    if not isinstance(text, str):
        return text
    text = re.sub(r'(^|[\s(\[{—–-])"', r'\1“', text)
    text = text.replace('"', '”')
    text = re.sub(r"(^|[\s(\[{—–-])'(?=\d0s\b)", r"\1’", text)   # '80s, '90s: an apostrophe, not a quote
    text = re.sub(r"(^|[\s(\[{—–-])'", r"\1‘", text)
    return text.replace("'", "’")


def add_italics(text):
    """Escape the text, then turn *words* into italics (used for film titles)."""
    return Markup(re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", str(escape(text))))


def add_links(text):
    """Turn [words](https://address) into a link and *words* into italics.
    Everything else is escaped, so nothing typed in a review can break the page."""
    out, last = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", text):
        out.append(add_italics(text[last:m.start()]))
        out.append(Markup('<a href="{}">{}</a>').format(m.group(2), add_italics(m.group(1))))
        last = m.end()
    out.append(add_italics(text[last:]))
    return Markup("").join(out)


TEXT_FIELDS = ["title", "essay", "standfirst", "pull_quote"]


def essay_blocks(essay):
    """Split an essay into blocks for the template. A paragraph starting with
    '## ' is a section heading; everything else is a normal paragraph.
    The first paragraph gets the drop cap; the pull quote goes after the second."""
    blocks, text_count = [], 0
    for para in (essay or "").split("\n\n"):
        para = " ".join(para.split())
        if not para:
            continue
        if para.startswith("["):
            continue          # an unfinished [placeholder] line: kept in films.yaml, never shown on the page
        if para.startswith("## "):
            blocks.append({"kind": "heading", "text": para[3:]})
        else:
            text_count += 1
            blocks.append({"kind": "text", "text": add_links(para), "n": text_count})
    return blocks


def add_text(film):
    """Curly quotes, essay blocks, fact line and credits: the same for every film page."""
    for field in TEXT_FIELDS:
        film[field] = smart_quotes(film.get(field))
    film["blocks"] = essay_blocks(film["essay"])
    # The Cinematheque-style fact line: "USA 2026 · Dir. Name · 112 min. · English"
    parts = []
    if not is_placeholder(film.get("country")):
        parts.append(f"{film['country']} {film['year']}")
    else:
        parts.append(str(film["year"]))
    if not is_placeholder(film.get("director")):
        parts.append(f"Dir. {film['director']}")
    if film.get("runtime"):
        parts.append(f"{film['runtime']} min.")
    if not is_placeholder(film.get("language")):
        parts.append(film["language"])
    film["fact_line"] = " · ".join(parts)
    film["credits"] = [
        (label, film.get(key)) for label, key in [
            ("Director", "director"), ("Writer", "writers"), ("Starring", "stars"),
            ("Cinematography", "cinematographer"), ("Production", "production"),
            ("Distributor", "distributor"),
        ] if not is_placeholder(film.get(key))
    ]


def add_review_extras(reviews):
    """The same as add_extras, for standalone reviews: no rank, no next film."""
    for review in reviews:
        review["ink"] = ink_for_review(review)
        review["bubble"] = False
        review["url"] = f"reviews/{review['slug']}/"
        review["label"] = "Review"
        add_text(review)


def add_extras(site, films):
    """Add the things templates need that aren't typed in by hand."""
    size = site["list_size"]
    for film in films:
        film["ink"] = ink_for(film["rank"], size)
        film["bubble"] = is_bubble(film, size)
        film["url"] = f"reviews/{film_page(film)}/"      # by name, so a new rank never changes it
        film["label"] = BUBBLE_LABEL if film["bubble"] else f"No. {film['rank']}"
        add_text(film)
    for i, film in enumerate(films):
        film["prev"] = films[i - 1] if i > 0 else None          # higher rank number
        film["next"] = films[i + 1] if i < len(films) - 1 else None  # closer to No. 1
        film["coming_next"] = film["rank"] - 1 if film["next"] is None and film["rank"] > 1 else None


def make_slots(site, live):
    """One slot per rank, No. 20 down to No. 1: the live film, or a sealed
    'coming soon' placeholder that carries only its number and ink."""
    by_rank = {f["rank"]: f for f in live}
    size = site["list_size"]
    return [by_rank.get(r) or {"rank": r, "sealed": True, "ink": ink_for(r, size)}
            for r in range(size, 0, -1)]


def layout_home(slots):
    """Double features for No. 20-11 (in pairs), solo features for No. 10-2,
    and No. 1 on its own as the feature presentation."""
    by_rank = {s["rank"]: s for s in slots}
    pairs = [(by_rank[r], by_rank[r - 1]) for r in range(20, 10, -2)]
    solos = [by_rank[r] for r in range(10, 1, -1)]
    for i, s in enumerate(solos):
        s["grow"] = i          # 0 for No. 10 ... 8 for No. 2: banners grow toward No. 1
    return pairs, solos, by_rank[1]


def list_address(site):
    """Where this year's list lives: top-20/2026/"""
    return f"top-20/{site['year']}/"


def write_redirects(env, site, pages):
    """Old addresses (in redirects.yaml) forward to the film's page today."""
    with open(REDIRECTS_FILE, encoding="utf-8") as f:
        redirects = yaml.safe_load(f) or {}
    by_url = {p["url"]: p for p in pages}
    for old, new in redirects.items():
        film = by_url.get(new)
        if not film:
            continue          # that film isn't live in this build, so don't name it
        page_dir = OUTPUT / old
        page_dir.mkdir(parents=True)
        html = env.get_template("redirect.html").render(
            site=site, url=new, name=film["title"], heading=f"{film['label']}: {film['title']}",
            image=film["share_img"])
        (page_dir / "index.html").write_text(html, encoding="utf-8")


def write_list_shortcut(env, site):
    """/top-20/ on its own leads to this year's list."""
    html = env.get_template("redirect.html").render(
        site=site, url=list_address(site), name=site["title"], heading=site["title"],
        image="static/img/share/home.png")
    (OUTPUT / "top-20" / "index.html").write_text(html, encoding="utf-8")


def make_stills(films):
    """Bake the halftone copies of every film still."""
    out_dir = OUTPUT / "static" / "img" / "halftone"
    for film in films:
        film["cover_img"] = film["tile_img"] = None
        if not film.get("still"):
            continue
        names = make_halftones(STATIC / film["still"], out_dir, film["slug"], film["ink"],
                               STILL_CACHE, focus_y=film.get("still_focus_y", 0.4))
        film["cover_img"] = f"static/img/halftone/{names['cover']}"
        film["tile_img"] = f"static/img/halftone/{names['tile']}"


def remove_hidden_stills(films):
    """Publish only the live films' stills: the file names alone would give
    away the films that haven't been revealed yet."""
    live = {(OUTPUT / "static" / f["still"]) for f in films if f.get("still")}
    for path in (OUTPUT / "static" / "img" / "stills").glob("*"):
        if path.is_file() and path not in live:
            path.unlink()


def make_share_cards(site, films):
    """Draw the link-preview pictures: one for the home page, one per live film or review."""
    out_dir = OUTPUT / "static" / "img" / "share"
    make_home_card(site, INKS, out_dir / "home.png", SHARE_CACHE)
    for film in films:
        still = STATIC / film["still"] if film.get("still") else None
        if film.get("standalone"):
            name = f"review-{film['slug']}.png"
        elif film["bubble"]:
            name = f"film-bubble-{film['slug']}.png"
        else:
            name = f"film-{film['rank']}-{film['slug']}.png"
        make_film_card(film, site, still, out_dir / name, SHARE_CACHE)
        film["share_img"] = f"static/img/share/{name}"


def report_missing(films):
    """Print (but don't stop for) things still to fill in on live films."""
    for film in films:
        todo = [k for k in ["standfirst", "country", "writers", "stars", "cinematographer"]
                if is_placeholder(film.get(k))]
        if not film.get("still"):
            todo.append("still")
        if not film.get("runtime"):
            todo.append("runtime")
        if is_placeholder(film.get("director")):
            todo.append("director")
        essay_paras = [p.strip() for p in (film.get("essay") or "").split("\n\n") if p.strip()]
        if not essay_paras or any(p.startswith("[") for p in essay_paras):
            todo.append("essay")
        if todo:
            print(f"  {'On the Bubble' if film['rank'] > 20 else 'No. ' + str(film['rank'])} {film['title']}: still needs {', '.join(todo)}")


def build():
    site, all_films = load_data()
    all_reviews = load_reviews()
    add_ranked_reviews(all_films, all_reviews)
    films = live_films(site, all_films)
    check_films(films)
    add_extras(site, films)
    on_list = {f["review"] for f in films if f.get("review")}      # these pages are built as list films
    reviews = [r for r in live_reviews(all_reviews) if r["slug"] not in on_list]
    check_reviews(reviews, all_films)
    add_review_extras(reviews)
    pages = films + reviews          # everything that gets its own page

    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=select_autoescape(["html"]))
    env.globals["css_version"] = hashlib.md5((STATIC / "css" / "site.css").read_bytes()).hexdigest()[:8]
    env.globals["inks"] = INKS
    env.globals["is_placeholder"] = is_placeholder

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    shutil.copytree(STATIC, OUTPUT / "static")
    remove_hidden_stills(pages)
    make_stills(pages)
    make_share_cards(site, pages)

    # This year's list. It has its own address, and it's also the home page.
    list_url = env.globals["list_url"] = list_address(site)
    slots = make_slots(site, films)
    pairs, solos, feature = layout_home(slots)
    listings = [slots[:10], slots[10:]]
    (OUTPUT / list_url).mkdir(parents=True)
    for folder, root in [("", ""), (list_url, "../../")]:
        html = env.get_template("home.html").render(
            site=site, films=films, pairs=pairs, solos=solos, feature=feature,
            listings=listings, bubble=[f for f in films if f["bubble"]],
            total=site["list_size"], root=root)
        (OUTPUT / folder / "index.html").write_text(html, encoding="utf-8")

    # One permanent page per film, at _site/reviews/<name>/index.html,
    # whether it's on a list or not.
    template = env.get_template("film.html")
    for film in pages:
        page_dir = OUTPUT / film["url"]
        page_dir.mkdir(parents=True)
        root = "../" * film["url"].strip("/").count("/") + "../"
        html = template.render(site=site, film=film, total=site["list_size"], root=root)
        (page_dir / "index.html").write_text(html, encoding="utf-8")

    # The page that lists every review: standalone ones first, then the Top 20.
    tiles = sorted(reviews + [f for f in films if f.get("review")],
                   key=lambda r: str(r["reviewed"]), reverse=True)
    html = env.get_template("reviews.html").render(
        site=site, reviews=tiles, films=films, total=site["list_size"], root="../")
    (OUTPUT / "reviews").mkdir(exist_ok=True)
    (OUTPUT / "reviews" / "index.html").write_text(html, encoding="utf-8")

    write_redirects(env, site, pages)
    write_list_shortcut(env, site)

    # "Page not found" page. GitHub Pages shows it for any missing address,
    # so its links start from the top of the site.
    html = env.get_template("404.html").render(site=site, root="/")
    (OUTPUT / "404.html").write_text(html, encoding="utf-8")

    # Browsers ask for /favicon.ico at the top of the site, so put a copy there too.
    shutil.copy(STATIC / "img" / "icons" / "favicon.ico", OUTPUT / "favicon.ico")
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    robots = "User-agent: *\nDisallow: /\n" if site.get("hidden_preview") else "User-agent: *\nAllow: /\n"
    (OUTPUT / "robots.txt").write_text(robots, encoding="utf-8")

    print(f"Built {len(films)} film pages + home page into {OUTPUT.name}/")
    if films:
        if len(films) == site["list_size"]:
            print("  All films are live.")
        else:
            ranked = [f for f in films if not f["bubble"]]
            bubble = [f["title"] for f in films if f["bubble"]]
            if bubble:
                print(f"  On the Bubble: {', '.join(bubble)}")
            if ranked:
                print(f"  Live: No. {ranked[0]['rank']} down to No. {ranked[-1]['rank']}. The rest show as Coming soon.")
    else:
        print("  Nothing live yet: every film shows as Coming soon.")
    print(f"  Standalone reviews: {len(reviews)} live, {len(all_reviews) - len(reviews)} not live yet")
    print("  Still to write:")
    report_missing(all_films)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Build the Top 20 Films site.")
    parser.add_argument("--data", help="use a different films file (for testing)")
    parser.add_argument("--reviews", help="use a different reviews folder (for testing)")
    parser.add_argument("--out", help="write the site to a different folder (for testing)")
    args = parser.parse_args()
    if args.data:
        DATA_FILE = Path(args.data)
    if args.reviews:
        REVIEWS_DIR = Path(args.reviews)
    if args.out:
        OUTPUT = Path(args.out)
    build()
