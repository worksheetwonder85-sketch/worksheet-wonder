# Batch 1 — Trace A–Z — NOTES
Built 2 Dec 2026. Folder delivery: copy this folder's files to the site
on Priya's PC. Nothing was changed on the live site and nothing was
pushed to any repo.

## What is in this folder
- `trace-a.png` … `trace-z.png` — 26 new thumbnails, 400×300 each.
  Same filenames as the site uses (`assets/images/worksheets/trace-*.png`).
- `alphabet-tracing-a.pdf` … `alphabet-tracing-z.pdf` — 26 new printable
  PDFs, 1 page each, A4. Same filenames as the site uses
  (`assets/pdf/alphabet-tracing-*.pdf`).
- `source-pictures/` — the 26 original 3D pictures (1600×1600 PNGs),
  one per letter, for reuse later. Not needed by the site.
- `build_batch.py` — the script that built all 26 PDFs + thumbs, so any
  sheet can be rebuilt or tweaked later.

## How to put it live (Priya's PC)
1. Back up the old files first (copy, don't move):
   `assets/images/worksheets/trace-*.png` and `assets/pdf/alphabet-tracing-*.pdf`.
2. Copy the 26 `trace-*.png` files over `assets/images/worksheets/`
   and the 26 `alphabet-tracing-*.pdf` files over `assets/pdf/`.
3. `git add` those two folders, commit, push. Netlify deploys as usual.
4. Check live: open one trace page (e.g. Trace the Letter A) — the
   thumb must show a white card with a dotted Aa and a red apple, and
   the PDF must be the new sheet, not the old gradient card.

## The standard (same for all 26)
- White background everywhere. No gradient card, no WW logo as a picture.
- Picture: proper 3D photographic-style ORIGINAL image, generated for
  this batch — never copied from K5 or any other site, no stock photo.
- Letters: LARGE dotted-outline letters (stroke-only, round dots), on
  ruled lines (top solid, middle dashed at x-height, baseline solid),
  with a red start dot + arrow on the big model letter and on the
  first letter of each practice row.
- Every sheet: header "Trace the Letter X" + Worksheet Wonder,
  Name/Date lines, big model "Xx" + picture, "X is for <Word>!" with
  the word to trace twice, 3 practice rows (Capital ×6, Small ×6,
  Mixed ×6), "Well done! Say: X is for <Word>."
- Nothing cropped: every page checked as a rendered image.

## Words — site's own words (database.js checked)
The task list said House / Monkey / Rabbit / Tiger / Violin, but the
site's database.js says otherwise, and the site's word was used:
- H is for **Hat** (not House)
- M is for **Moon** (not Monkey)
- R is for **Rainbow** (not Rabbit)
- T is for **Tree** (not Tiger)
- V is for **Van** (not Violin)

## Checklist — all 26 done and visually checked
Checked: picture looks 3D and real, letter is dotted-outline not solid,
nothing cropped or cut off, text readable at thumbnail size, no
gradient background, no geometric diagram, PDF is exactly 1 page.

| # | Letter | Word | Thumb | PDF | Checked |
|---|--------|------|-------|-----|---------|
| 1 | A | Apple | trace-a.png | alphabet-tracing-a.pdf | yes |
| 2 | B | Ball | trace-b.png | alphabet-tracing-b.pdf | yes |
| 3 | C | Cat | trace-c.png | alphabet-tracing-c.pdf | yes |
| 4 | D | Dog | trace-d.png | alphabet-tracing-d.pdf | yes |
| 5 | E | Elephant | trace-e.png | alphabet-tracing-e.pdf | yes |
| 6 | F | Fish | trace-f.png | alphabet-tracing-f.pdf | yes |
| 7 | G | Grapes | trace-g.png | alphabet-tracing-g.pdf | yes |
| 8 | H | Hat | trace-h.png | alphabet-tracing-h.pdf | yes |
| 9 | I | Ice Cream | trace-i.png | alphabet-tracing-i.pdf | yes |
| 10 | J | Juice | trace-j.png | alphabet-tracing-j.pdf | yes |
| 11 | K | Kite | trace-k.png | alphabet-tracing-k.pdf | yes |
| 12 | L | Lion | trace-l.png | alphabet-tracing-l.pdf | yes |
| 13 | M | Moon | trace-m.png | alphabet-tracing-m.pdf | yes |
| 14 | N | Nest | trace-n.png | alphabet-tracing-n.pdf | yes |
| 15 | O | Orange | trace-o.png | alphabet-tracing-o.pdf | yes |
| 16 | P | Penguin | trace-p.png | alphabet-tracing-p.pdf | yes |
| 17 | Q | Queen (golden crown) | trace-q.png | alphabet-tracing-q.pdf | yes |
| 18 | R | Rainbow | trace-r.png | alphabet-tracing-r.pdf | yes |
| 19 | S | Sun | trace-s.png | alphabet-tracing-s.pdf | yes |
| 20 | T | Tree | trace-t.png | alphabet-tracing-t.pdf | yes |
| 21 | U | Umbrella | trace-u.png | alphabet-tracing-u.pdf | yes |
| 22 | V | Van | trace-v.png | alphabet-tracing-v.pdf | yes |
| 23 | W | Whale | trace-w.png | alphabet-tracing-w.pdf | yes |
| 24 | X | Xylophone | trace-x.png | alphabet-tracing-x.pdf | yes |
| 25 | Y | Yo-Yo | trace-y.png | alphabet-tracing-y.pdf | yes |
| 26 | Z | Zebra | trace-z.png | alphabet-tracing-z.pdf | yes |

## Problems found during checking — and fixed
1. First build: the Mixed row had 12 letters (it repeated "A a" six
   times) and ran off the right edge of the page. Fixed: Mixed is now
   6 alternating letters (A a A a A a) and fits.
2. First build: the "X is for Word" trace row sat too close under its
   heading and its dotted letters touched the heading. Fixed: more
   space, and the row's ruled lines resized to the word size.
3. First build: PDFs were 1.2–3.2 MB each (full 1600px pictures
   embedded). Fixed: pictures downscaled to 800px for the PDFs.
   Now 0.35–0.99 MB each, 16 MB total for all 26.

## Small things to know (not problems, just honest notes)
- Whale and Van pictures render smaller than the others because those
  subjects are wide — both are still clearly recognisable.
- Sun and Moon have gentle smiling faces (3D-rendered style, made for
  preschool). If Priya prefers a plain sun/moon with no face, those
  two pictures can be swapped in one rebuild.
- Queen is shown as a golden crown with red jewels (a queen herself
  would need a person in the picture; a crown is clearer for a child).
- Lowercase i and j are narrow, so their dotted outlines look faint
  at thumbnail size — at full print size they are clear.
- Lowercase letters with tails (g, j, p, q, y) correctly drop below
  the baseline, as they should in tracing.

## FIX — word trace row (2 Dec 2026, after parent verification)
Defect found by the parent rendering the PDFs: on every sheet, the word
trace row under "X is for <Word>!" — e.g. "Apple Apple", "Grapes Grapes"
— rendered as overlapping, garbled dotted letters, a smudge that could
not be read. The single-letter rows (Capital, Small, Mixed) were clean;
only the whole-word row was broken.

Cause: the word was drawn as one tight string —
`dotted_text(c, MX+6, wy, f'{word}   {word}', 32)` — at normal
kerning, so adjacent dotted outlines sat only ~0–2pt apart and their
dots merged into one unreadable field. The practice rows stayed clean
because their letters are separated by two spaces. (Font metrics
themselves were correct — no letters actually overlapped in x; the
dotted outlines just had no white channel between them.) A second
contributor: the row was 30pt high for a 32pt word, and its dashed
midline sat at 0.68 of the row height, which is the x-height line for
the 54pt practice rows but too high for a 30pt word.

What changed in `build_batch.py`:
- New `dotted_word()`: draws the word twice, one letter at a time,
  each letter in its own cell with a fixed 6pt gap between letters
  and a 30pt gap between the two copies, restarting the dot dash at
  each letter. A space (Ice Cream) advances without drawing.
- Word row is now a 44pt row (same as the practice rows) with the
  word at 30pt, and `ruled_row()` takes a `mid_frac` parameter — the
  word row uses 0.38 so its dashed line sits at the word's true
  x-height (~16pt), instead of 0.68.
- The row sits 6pt lower (wy = y − 62) so its top rule clears the
  "X is for Word!" heading. Practice rows, model box, picture,
  header, footer and the "Well done" line are unchanged.
- The main loop is now under `if __name__ == '__main__':` with a
  `SKIP_THUMBS=1` option, so the PDFs could be rebuilt without
  touching the 26 thumbs. Thumbs verified byte-identical after the
  rebuild (md5sum check, all 26 OK).
- Fit checked by measurement before rebuilding: the longest double
  word, Xylophone twice, is 489.5pt in the 503.3pt line width
  (7.8pt spare); Ice Cream twice is 468.8pt (28.5pt spare). All
  26 fit.

Verification (all 26, rendered with pdftoppm, looked at):
- Every PDF's word row was viewed as a cropped strip (4 contact
  sheets, A–Z): Apple, Ball, Cat, Dog, Elephant, Fish, Grapes, Hat,
  Ice Cream, Juice, Kite, Lion, Moon, Nest, Orange, Penguin, Queen,
  Rainbow, Sun, Tree, Umbrella, Van, Whale, Xylophone, Yo-Yo, Zebra
  — all 26 read letter by letter, twice each, with clear gaps, no
  overlapping, no smudge, no touching the heading, nothing cropped.
- Full pages re-checked for A, G, X, Q and I (Ice Cream, the long
  two-word case): single-letter rows still clean and fitting, start
  dots in place, tails (p, g, y, q, j) correctly drop below the
  baseline, "Well done" line and footer clear.
- All 26 PDFs are still exactly 1 page, A4, 0.35–0.99 MB each.

Honest note: the word letters (30pt) are smaller than the practice
letters (54pt) — a word written twice has to fit on one line. If
Priya wants the word letters as big as the practice letters, the
alternative is one word per row over two rows; that is a layout
change, not a fix, and was not done here.
