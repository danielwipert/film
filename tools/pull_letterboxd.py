"""Copy your Letterboxd reviews into films.yaml as essays.

What you need: your Letterboxd data export.
    letterboxd.com → your name → Settings → Import & Export → Export your data
That downloads a zip. You don't need to unzip it.

Run it from the repo folder:
    python tools/pull_letterboxd.py path/to/letterboxd-export.zip

By default it only fills films whose essay is still a [placeholder], so it
never overwrites writing you've done in films.yaml. If you've changed a review
on Letterboxd and want the new version, add --force (this replaces the essays
and headline-standfirsts of every film it finds a review for):
    python tools/pull_letterboxd.py path/to/export.zip --force

How a review is turned into an essay:
  1. Films are matched by title and year.
  2. Your first review is the essay. Any rewatch reviews are added at the end
     under a "Second viewing" heading (then "Another viewing" for more).
  3. "| The Script |" style lines become section headings ("## The Script"
     in films.yaml; the site shows them as big subheads in the film's ink).
  4. A "Headline -- ..." line becomes the film's standfirst (the italic line
     under the title) and is taken out of the essay.
  5. Rating lines ("Current Rating: 85/100" or just "85/100") stay where they are.
  6. A review of one short sentence becomes the standfirst instead.
  7. A review under SHORT_REVIEW words gets a [Keep writing] placeholder added,
     and a film with no review keeps its [placeholder]. The build won't let a
     film go live while its essay has a placeholder.

At the end it prints which films still need writing.
"""

import argparse
import csv
import io
import json
import re
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FILMS_FILE = REPO / "films.yaml"

SHORT_REVIEW = 60          # words (not counting ratings); fewer than this = keep writing
ONE_LINER = 12             # words; a single sentence this short becomes the standfirst
PLACEHOLDER_ESSAY = "[Your essay or Letterboxd review goes here.]"
KEEP_WRITING = "[Keep writing: this review is short. Add more here, or delete this line.]"

HEADING = re.compile(r"^\|\s*(.+?)\s*\|$")
HEADLINE = re.compile(r"^-*\s*Headline\s*-+\s*(.+?)\s*$", re.IGNORECASE)
RATING = re.compile(r"^(Current Rating:\s*)?\d{1,3}\s*/\s*100\.?$", re.IGNORECASE)


# ---------- Step 1: read the export ----------

def read_reviews(export_path):
    """Return every review in the export as a list of dicts (from reviews.csv)."""
    export_path = Path(export_path)
    if export_path.is_dir():
        text = (export_path / "reviews.csv").read_text(encoding="utf-8")
    else:
        with zipfile.ZipFile(export_path) as z:
            name = next(n for n in z.namelist() if n.endswith("reviews.csv") and "deleted/" not in n and "likes/" not in n)
            text = z.read(name).decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


# ---------- Step 2: turn one film's reviews into an essay ----------

def clean_lines(text):
    """Split a review into paragraphs (lists of lines), tidying spacing and stray HTML."""
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"</?(i|em|b|strong|a)[^>]*>", "", text)
    paragraphs = []
    for block in re.split(r"\n\s*\n", text.replace("\r", "")):
        lines = [l.strip() for l in block.split("\n") if l.strip()]
        if lines:
            paragraphs.append(lines)
    return paragraphs


def convert(review_text):
    """Turn one review into (headline, list of essay paragraphs)."""
    headline = None
    out = []
    for lines in clean_lines(review_text):
        para = []
        for line in lines:
            if HEADING.match(line):
                if para:
                    out.append(" ".join(para))
                    para = []
                out.append("## " + HEADING.match(line).group(1))
            elif HEADLINE.match(line) and headline is None:
                headline = HEADLINE.match(line).group(1).strip()
            else:
                para.append(line)
        if para:
            out.append(" ".join(para))
    return headline, out


def words(paragraphs):
    return sum(len(p.split()) for p in paragraphs if not p.startswith("## ") and not RATING.match(p))


def build_essay(reviews):
    """reviews = this film's reviews, oldest first. Returns (essay, standfirst, note)."""
    first = [r for r in reviews if r["Rewatch"] != "Yes"] or reviews[:1]
    main = first[0]
    rewatches = [r for r in reviews if r is not main]

    headline, paras = convert(main["Review"])
    standfirst = headline
    text_paras = [p for p in paras if not p.startswith("## ") and not RATING.match(p)]

    # A single short sentence and nothing else: that's a standfirst, not an essay.
    if len(text_paras) == 1 and len(text_paras[0].split()) <= ONE_LINER and not standfirst:
        standfirst = text_paras[0]
        paras = [p for p in paras if p != text_paras[0]]

    note = "review"
    if words(paras) == 0:
        paras = [PLACEHOLDER_ESSAY] + paras          # keep any rating line under the placeholder
        note = "needs an essay (rating or one-liner only)"
    elif words(paras) < SHORT_REVIEW:
        # Put the keep-writing line just above the rating, so the rating stays last.
        count = words(paras)
        if RATING.match(paras[-1]):
            paras = paras[:-1] + [KEEP_WRITING, paras[-1]]
        else:
            paras = paras + [KEEP_WRITING]
        note = f"short review ({count} words): keep writing"

    for i, r in enumerate(rewatches):
        _, extra = convert(r["Review"])
        if words(extra):
            paras.append("## " + ("Second viewing" if i == 0 else "Another viewing"))
            paras.extend(p for p in extra if not p.startswith("## "))

    return "\n\n".join(paras), standfirst, note


# ---------- Step 3: write into films.yaml without touching anything else ----------

def film_blocks(lines):
    """Yield (start, end) line numbers for each '- rank:' block in films.yaml."""
    starts = [i for i, l in enumerate(lines) if l.strip().startswith("- rank:")]
    for n, s in enumerate(starts):
        yield s, (starts[n + 1] if n + 1 < len(starts) else len(lines))


def field(lines, start, end, name):
    for i in range(start, end):
        m = re.match(rf"^\s+{name}:\s*(.*)$", lines[i])
        if m:
            return i, m.group(1).strip()
    return None, None


def yaml_string(s):
    return json.dumps(s, ensure_ascii=False)     # a JSON string is a valid YAML double-quoted string


def is_placeholder_text(value):
    v = value.strip().strip('"').strip()
    return not v or v.startswith("[")


def main():
    parser = argparse.ArgumentParser(description="Copy Letterboxd reviews into films.yaml.")
    parser.add_argument("export", help="your Letterboxd export (.zip or unzipped folder)")
    parser.add_argument("--force", action="store_true", help="replace essays that are already filled in")
    parser.add_argument("--films", default=str(FILMS_FILE), help="films file to update (default: films.yaml)")
    args = parser.parse_args()

    reviews = read_reviews(args.export)
    films_path = Path(args.films)
    lines = films_path.read_text(encoding="utf-8").split("\n")

    report = []
    # Work from the bottom up, so replacing a block doesn't shift the ones still to do.
    for start, end in reversed(list(film_blocks(lines))):
        rank = lines[start].split(":", 1)[1].strip()
        _, title = field(lines, start, end, "title")
        if title is None:
            continue                          # "review: cliff-booth": the review has its own file
        _, year = field(lines, start, end, "year")
        title = json.loads(title) if title.startswith('"') else title
        mine = sorted((r for r in reviews if r["Name"] == title and r["Year"] == str(year)),
                      key=lambda r: (r["Watched Date"] or r["Date"], r["Date"]))

        essay_i, essay_val = field(lines, start, end, "essay")
        essay_end = essay_i + 1
        while essay_end < end and (lines[essay_end].startswith("      ") or not lines[essay_end].strip()):
            essay_end += 1
        # Keep the blank line between films.
        while essay_end > essay_i + 1 and not lines[essay_end - 1].strip():
            essay_end -= 1
        current_essay = "\n".join(l.strip() for l in lines[essay_i + 1:essay_end])

        if not mine:
            report.append((int(rank), title, "no review: needs an essay"))
            continue
        if not args.force and not is_placeholder_text(current_essay):
            report.append((int(rank), title, "already filled in (skipped; use --force to replace)"))
            continue

        essay, standfirst, note = build_essay(mine)
        new_essay = [lines[essay_i].split("essay:")[0] + "essay: |"]
        for para_i, para in enumerate(essay.split("\n\n")):
            if para_i:
                new_essay.append("")
            new_essay.append("      " + para)
        lines[essay_i:essay_end] = new_essay

        sf_i, sf_val = field(lines, start, end, "standfirst")
        if standfirst and sf_i is not None and (args.force or is_placeholder_text(sf_val)):
            lines[sf_i] = lines[sf_i].split("standfirst:")[0] + "standfirst: " + yaml_string(standfirst)
        report.append((int(rank), title, note))

    films_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"Updated {films_path.name}. Here's where each film stands:\n")
    for rank, title, note in sorted(report, reverse=True):
        print(f"  No. {rank:>2}  {title}: {note}")
    todo = [t for _, t, n in report if "need" in n or "keep writing" in n]
    print(f"\n{len(todo)} film(s) still need writing.")


if __name__ == "__main__":
    sys.exit(main())
