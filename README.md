# Film reviews, and the Top 20 Films of 2026

All of Daniel Wipert's film reviews, at **film.danielwipert.com**.

| Address | What's there |
| --- | --- |
| `/` | The home page: this year's Top 20 for now |
| `/top-20/2026/` | The 2026 list. `/top-20/` leads to the newest list |
| `/reviews/` | Every review |
| `/reviews/cliff-booth/` | One film. Every film has one permanent page here, on a list or not |

Home page = a New Beverly-style cinema calendar. Each film page = a Sight & Sound-style program note.
Built the same way as Uncharted Tracks (the songs site).

- **Decisions so far:** [docs/decisions.md](docs/decisions.md)
- **Design canvas:** https://claude.ai/artifact/L38qx3ahpCkxmBcnXFhr6y

## How it works

| File / folder | What it is |
| --- | --- |
| `films.yaml` | All the content: every film, its facts and your essay. This is the file you edit most. |
| `reviews/` | Standalone reviews, one file per film. `_template.yaml` is the blank one to copy. |
| `notes/` | Interview notes, drafts and `STATUS.md`, the list of where every review stands. Not on the website, but readable on GitHub. |
| `build.py` | The Python script that turns `films.yaml` and `reviews/` into web pages. |
| `halftone.py` | Turns each film still into a dot pattern in that film's ink. Tweak the look in `RECIPE` at the top. |
| `sharecard.py` | Draws the link-preview pictures (1200 × 630): one for the home page, one per live film. |
| `fonts/` | Font files `sharecard.py` draws with (free, SIL Open Font License). The website itself uses Google Fonts. |
| `templates/` | The page layouts (HTML with blanks that `build.py` fills in), including the "Please stand by" 404 page. |
| `static/` | The stylesheet, the favicon files (`static/img/icons/`) and the original film stills (`static/img/stills/`). |
| `tools/pull_letterboxd.py` | Copies your Letterboxd reviews into `films.yaml` from your Letterboxd data export. |
| `tools/make_letterboxd.py` | The other direction: turns finished reviews into text to paste into Letterboxd. |
| `tools/fill_tmdb.py` | Fills directors, credits, runtimes, trailers, where to watch and a still for each film from TMDB. |
| `.github/workflows/tmdb.yml` | The "Fill film facts from TMDB" button in the Actions tab. |
| `tests/films_test.yaml` | Stand-in data with the whole countdown live, for checking the design. |
| `_site/` | The finished website. Made by `build.py`; not saved in git. |
| `.github/workflows/site.yml` | Tells GitHub to build and publish the site on every push. |

## Run it on your computer (Windows, PowerShell)

One-time setup, inside this folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Every time you want to see your changes:

```powershell
.venv\Scripts\Activate.ps1
python build.py
python -m http.server 8000 --directory _site
```

Open http://localhost:8000. Press `Ctrl+C` to stop.

To see the full countdown with stand-in data:

```powershell
python build.py --data tests/films_test.yaml --out _test_site
python -m http.server 8000 --directory _test_site
```

## Adding a standalone review

1. Copy `reviews/_template.yaml` and give the copy a short name, like `reviews/cliff-booth.yaml`. The name becomes the web address: `film.danielwipert.com/reviews/cliff-booth/`.
2. Fill in the title and year. Commit and push.
3. Run the **Fill film facts from TMDB** button (below) to fill the credits and still.
4. Paste in the finished review and the standfirst.
5. To publish, set `reviewed` to today's date and `live: true`, then commit and push.

While it says `live: false`, the review is left off the website completely.

## Putting a review you already wrote on the list

In `films.yaml`, give the film a rank and the name of its review file. That's all it needs:

```yaml
  - rank: 9
    review: cliff-booth
```

The film keeps its page at `/reviews/cliff-booth/`. Once No. 9 is released, the page shows its rank.

## Releasing the next film

1. In `films.yaml`, fill in the film: director, essay, standfirst, credits.
2. Lower `countdown_at` by one (21 = nothing live, 20 = No. 20 is live, ... 1 = all out).
3. Save, commit and push. GitHub builds and publishes the site in about a minute.

## Making a Letterboxd version

1. Run this from the repo folder, with the name at the end of each film's web address:

   ```
   python tools/make_letterboxd.py pillion union-county
   ```

2. Open `_letterboxd/index.html` in your browser.
3. Press **Copy review**, then paste it into your review on Letterboxd.
4. If the page says the review has spoilers, mark it that way on Letterboxd too.

Don't run `pull_letterboxd.py --force` afterward. It would replace the essays in `films.yaml` with the pasted Letterboxd versions.

## Adding a film still

1. Save the still into `static/img/stills/` with a simple name, like `clayface.jpg`.
2. In `films.yaml`, add to that film: `still: "img/stills/clayface.jpg"`
3. The site turns it into a halftone print in the film's ink automatically.
   If the faces get cropped, add `still_focus_y: 0.2` (0 = keep the top, 1 = keep the bottom).
   If faces near the top are still cut off or hidden by the black bar, add `still_top: true`.

## One-time GitHub setup

1. On GitHub, open the repo → **Settings** → **Pages**.
2. Under **Source**, choose **GitHub Actions**.
3. Under **Custom domain**, type `film.danielwipert.com` and save.
4. In Cloudflare DNS for danielwipert.com, add a **CNAME** record: name `film`, target `danielwipert.github.io`, proxy **off** (gray cloud).
5. Back in GitHub Pages, tick **Enforce HTTPS** once it lets you.

## Writing reviews

Follow [STYLE_GUIDE.md](STYLE_GUIDE.md). The main rule: no run-on sentences.

## Pulling in your Letterboxd reviews

1. On letterboxd.com: your name → **Settings** → **Import & Export** → **Export your data**. A zip downloads.
2. In this folder, run:

```powershell
python tools/pull_letterboxd.py C:\path\to\letterboxd-export.zip
```

It fills every film whose essay is still a `[placeholder]` and lists which films still need writing.
It never overwrites an essay you've already filled in, unless you add `--force`.

## Filling film facts from TMDB

One-time setup: save your TMDB key as a repo secret named `TMDB_API_KEY`
(repo → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**).

Then any time: repo → **Actions** → **Fill film facts from TMDB** → **Run workflow**.
It fills only the blanks and placeholders in `films.yaml` and `reviews/`, saves the changes, and republishes the site.
Tick **force** to refresh everything it fills (your essays and standfirsts are never touched).

- **Wrong film matched?** Change that film's `tmdb_id` to the right one (the number in its themoviedb.org address) and run again with force.
- **Want a different still?** The script picks the clearest of each film's top 8 stills and notes it as `backdrop: N`. Change N (1 = TMDB's most popular) and run again with **stills only** ticked.
- **Want to see options first?** Type film slugs in the **Show me options** box (e.g. `clayface,the-invite-2026`). It saves each film's top 16 stills, numbered, to the `still-candidates` branch, and changes nothing else.
