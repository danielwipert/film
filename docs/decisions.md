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
