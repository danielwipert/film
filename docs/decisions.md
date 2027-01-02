# Decision log

| Date | Decision | Why | Where it lives |
| --- | --- | --- | --- |
| 2026-12-05 | New Bev calendar outside, Sight & Sound inside, Cinematheque fact line | Uses all three references, each where it works best | templates |
| 2026-12-05 | One ink per film, 10 muted print inks repeating | Color with restraint; same trick as the songs site | build.py `INKS` |
| 2026-12-05 | Home: double features for No. 20–11 with a PLUS badge, solo banners for No. 10–2, No. 1 as the feature presentation | Same rhythm as the songs wall; clean on a phone | home.html |
| 2026-12-05 | Film page: full-screen inked still with huge title, then essay, ticket, credits | Cover-first like the songs pages | film.html |
| 2026-12-05 | Headlines Anton; paragraphs IBM Plex Serif; facts IBM Plex Mono | Strong contrast; titles match across pages | site.css |
| 2026-12-05 | Stills become halftones in the film's ink, baked by Python | Most New Bev; hides source quality differences | halftone.py |
| 2026-12-05 | Info: essentials + credits + trailer + Letterboxd link; essay = Letterboxd review where one exists | Fills the credits block; Dan only writes | films.yaml |
| 2026-12-05 | Python + Jinja2, one YAML file, GitHub Actions → GitHub Pages | Same toolchain as Uncharted Tracks | this repo |
| 2026-12-05 | Countdown with `countdown_at`; hidden preview until launch | Release one film at a time; nothing leaks early | films.yaml |
| 2026-12-05 | Logo: white stripes over a five-ink misprint cascade, Sunset scheme (Mustard, Tomato, Rose, Plum, Cobalt), Mustard glowing through the gaps | Picked after three mockup rounds | home.html, site.css |
| 2026-12-05 | Phones: logo on two lines and first in the header; stripes scale with the logo | One-line logo was too small on phones | site.css |
| 2026-12-05 | Header is logo only (logo, OF 2026, web address, swatches) | Too much small text | home.html |
| 2026-12-06 | Favicon: mini logo (striped "20" over the Sunset cascade, on black); thicker stripes on the tab-size versions | Matches the header; black stands out in light and dark tabs | static/img/icons/, base.html |
| 2026-12-06 | 404 page: "Please stand by" with color bars in the ten inks | Uses every film ink; "stand by" fits a countdown | templates/404.html, site.css |
| 2026-12-06 | Share images: one home card (the masthead) plus one card per film ("No. 20 / TITLE" in its ink, over its halftone still when there is one), drawn by Python at build time | Each film's release post gets its own picture | sharecard.py, fonts/ |
| 2026-12-06 | Reviews come from Dan's Letterboxd data export via tools/pull_letterboxd.py (Letterboxd blocks automated access) | Every review word for word, in one go; re-runnable | tools/pull_letterboxd.py |
| 2026-12-06 | Two reviews: the full first review, then the rewatch note under "Second viewing" | Keeps both; explains why a film ranks higher than its first review | tools/pull_letterboxd.py |
| 2026-12-06 | Review section headings ("| The Script |") become big Anton subheads in the film's ink | Dan's pick after mockups | build.py, film.html, site.css |
| 2026-12-06 | "Headline --" line becomes the standfirst; rating lines stay at the bottom of the essay as written | Dan liked the headline up top and the score at the end | tools/pull_letterboxd.py |
| 2026-12-06 | Short or missing reviews: use what's there (one-liners become the standfirst) and mark the rest [placeholder]; the build blocks release while an essay has a placeholder line | Nothing written is lost; nothing half-done goes live | tools/pull_letterboxd.py, build.py |
| 2026-12-06 | Film facts and stills from TMDB via a "Fill film facts from TMDB" button in GitHub Actions (key in repo secret TMDB_API_KEY) | Nothing to install; key stays in GitHub; same pattern as the songs site | tools/fill_tmdb.py, .github/workflows/tmdb.yml |
| 2026-12-06 | Credits add "Production" (TMDB has no US distributor data); TMDB and JustWatch credit lines added | Required by TMDB's terms; distributor stays optional | film.html, home.html |
| 2026-12-06 | Stills: the script picks the clearest of each film's top 8 TMDB stills (contrast, not too dark), recorded as backdrop: N | Dark stills printed as solid ink | tools/fill_tmdb.py |
| 2026-12-06 | No countdown this year: all 20 films live at once (countdown_at: 1); Dan finishes the site in place, then shares it | Rankings may still shift; simpler to build out on the live site | films.yaml |
| 2026-12-06 | Unfinished essays show "Program note coming soon"; [placeholder] lines never appear on the page; the editor's note box hides until written; countdown wording removed | Site can be live while writing continues | build.py, templates, sharecard.py |
| 2026-12-06 | Search engines still kept away (hidden_preview: true) until Dan is ready to share | One-line switch at launch | films.yaml |
| 2026-12-16 | Site opened to search engines and social sites (hidden_preview: false) | Share cards need to load when Dan posts finished reviews | films.yaml |
| 2026-12-16 | Film titles in italics everywhere; year in parentheses at first mention only, using the premiere year | Dan's house style for all reviews | STYLE_GUIDE.md, build.py `add_italics` |
| 2026-12-06 | Softer halftone: finer dots (cell 7 → 4) and gentler contrast (1.25 → 1.1), same print look | The original felt too intense; faces and details now read | halftone.py `RECIPE` |
| 2026-12-06 | Link back to danielwipert.com from every film page, the home footer and the 404; Mother Mary still → 16 | Two-way links with the homepage; old still was unreadable | templates, films.yaml |
| 2026-12-06 | Dot size set per use (covers 5, tiles 6, share cards 6) instead of 4 everywhere | At cell 4 the browser's shrinking made blotchy moire on normal desktop screens; dots must stay about 3+ screen pixels | halftone.py `CELLS` |
| 2026-12-07 | Stills "pop": local contrast (clarity 0.012), brighter midtones (gamma 0.85) and light sharpening before the dots | Stills were still hard to see; Dan picked the middle of three levels | halftone.py `RECIPE` |
| 2026-12-07 | Sharpening turned off (90 → 0); clarity and midtone lift kept | Stills felt too intense; sharpening caused the crunchy edges | halftone.py `RECIPE` |
| 2026-12-16 | Review style guide added; main rule is no run-on sentences | Dan noticed a lot of run-ons while copy editing | STYLE_GUIDE.md, CLAUDE.md |
| 2026-12-16 | Reviews can include links, written as [words](https://address); underlined in the film's ink | Dan wants quoted critics named and linked | build.py `add_links`, site.css |
| 2026-12-16 | `still_top: true` per film: the cover starts below the black bar and both crops keep the top edge; used for Idiots | The bar and the crop were hiding the faces | films.yaml, film.html, home.html, site.css |
| 2026-12-28 | This repo holds every review: the Top 20 stays the home page, standalone reviews live in `reviews/` and show at /reviews/ | One home for all reviews; no second site to look after | reviews/, build.py, reviews.html |
| 2026-12-28 | Notes, drafts and the status list live in this public repo | Dan is fine with them being readable on GitHub; one repo is simpler | notes/ |
| 2026-12-28 | Every film has one permanent page at /reviews/<name>/, named by title and not by rank; the Top 20 lives at /top-20/2026/ and links to those pages | Ranks change and every year has a No. 12; a film keeps one page however many lists it's on | build.py, films.yaml |
| 2026-12-28 | Old /film/12/ style addresses are dropped, with no forwarding | Dan wants a clean slate; the pages were only weeks old | build.py |
| 2026-12-28 | The Top 20 stays the home page until No. 1 is out | The countdown is still running | build.py |
| 2027-01-02 | Repetition rule added: plain terms can repeat; descriptive words, phrases and points get one use; check for repeats before Dan sees a draft | Dan kept finding repeated words and phrases while line editing | STYLE_GUIDE.md |
| 2027-01-02 | New review process: Dan picks an outline, then draft, Edit Pass 1, Dan's line edit, Edit Pass 2, Dan's OK. The Edit Pass is four editors: Flow, New Yorker Copy, Voice, Fact Checker. The repeat check moves from the draft to the Copy Editor | The draft is only for Dan's voice and ideas; each editor has one job | STYLE_GUIDE.md, Film_Review_Spec.md (project files) |
| 2027-01-02 | Every final review gets a Letterboxd version: same text, standfirst on top, bold headings, and a last line linking to the site | Dan wants to post there easily | tools/make_letterboxd.py |
