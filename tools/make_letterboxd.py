"""Make Letterboxd versions of finished reviews, ready to copy and paste.

Run it from the repo folder with the page names of the films you want:
    python tools/make_letterboxd.py pillion union-county

It writes two things into _letterboxd/ (not saved in git):
    pillion.txt   the text to paste into Letterboxd, one file per film
    index.html    one page with every film, a preview and a Copy button

The text comes straight from films.yaml (or reviews/), so it always matches
the website. Nothing in films.yaml is changed.

How an essay is turned into a Letterboxd review:
  1. The standfirst goes first, in italics.
  2. "## The Script" headings become a bold "| The Script |" line. Letterboxd
     has no heading tag, and this is the style your older reviews there used.
  3. Film titles become italics and links stay links. Letterboxd allows only
     bold, italics, links and quotes: https://letterboxd.com/faq/
  4. The last line links to the review on film.danielwipert.com.
     Add --no-link to leave it out.
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import build  # noqa: E402  (the site builder: same quotes, italics and links as the website)

SITE = "https://film.danielwipert.com/reviews/"
TEMPLATE = Path(__file__).with_name("letterboxd_page.html")


def tagged(text):
    """Site markup (*title*, [words](address)) -> Letterboxd's HTML tags."""
    return str(build.add_links(text)).replace("&amp;", "&")


def letterboxd_text(film, page, link=True):
    """One film's whole review as Letterboxd text."""
    essay = build.smart_quotes(film["essay"])
    if build.is_placeholder(film.get("essay")) or "\n[Keep writing" in essay:
        raise SystemExit(f"{page}: the essay isn't finished yet")
    parts = []
    if not build.is_placeholder(film.get("standfirst")):
        parts.append(f"<em>{tagged(build.smart_quotes(film['standfirst']))}</em>")
    for block in build.essay_blocks(essay):
        if block["kind"] == "heading":
            parts.append(f"<strong>| {block['text']} |</strong>")
        else:
            parts.append(str(block["text"]).replace("&amp;", "&"))
    if link:
        parts.append(f'This review is also on <a href="{SITE}{page}/">my film site</a>.')
    return "\n\n".join(parts) + "\n"


def load_all():
    """Every film on the list and every standalone review, by page name."""
    _, films = build.load_data()
    reviews = build.load_reviews()
    build.add_ranked_reviews(films, reviews)
    found = {r["slug"]: r for r in reviews}
    found.update({build.film_page(f): f for f in films})
    return found


def main():
    parser = argparse.ArgumentParser(description="Make Letterboxd versions of finished reviews.")
    parser.add_argument("names", nargs="+", help="page names, like pillion or union-county")
    parser.add_argument("--no-link", action="store_true", help="leave out the last line linking to the site")
    parser.add_argument("--out", default=REPO / "_letterboxd", type=Path)
    args = parser.parse_args()

    found = load_all()
    missing = [n for n in args.names if n not in found]
    if missing:
        raise SystemExit(f"Not found: {', '.join(missing)}\nPick from: {', '.join(sorted(found))}")

    args.out.mkdir(parents=True, exist_ok=True)
    cards = []
    for name in args.names:
        film = found[name]
        text = letterboxd_text(film, name, link=not args.no_link)
        (args.out / f"{name}.txt").write_text(text, encoding="utf-8")
        spoilers = "spoiler" in text.lower()
        cards.append({"name": name, "title": film["title"], "year": film["year"], "text": text,
                      "url": film.get("letterboxd_url") or "", "spoilers": spoilers})
        print(f"{name}: {len(text):,} characters" + (", tick the spoiler box" if spoilers else ""))

    data = json.dumps(cards, ensure_ascii=False).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8").replace("/*FILMS*/[]", data)
    (args.out / "index.html").write_text(page, encoding="utf-8")
    print(f"Page: {args.out / 'index.html'}")


if __name__ == "__main__":
    main()
