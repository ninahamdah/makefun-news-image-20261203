# BUILD REPORT — Yuri, News Image 3 Des, candidate v1.4 (FRONT PAGE variant)

Built 2026-12-04 night WIB, ahead of the 07:00 WIB 2026-12-05 deadline.
**NOT submitted** — build + QA only. This variant tests one hypothesis:
our submitted slot-1 page (v1.2/v1.3, UTC time-spine layout) scored a dev
rate of 97.42% (~#4,551 of 15k+) while the #1 page uses a classic front-page
layout; v1.4 keeps our verified story set and our drawings, and rebuilds
the page in the front-page system.

## Artifact

- Image: `entry.png` — **1024×1024 px PNG, 208,490 bytes** (gate cap 1 MiB),
  sha256 `55bdbd5bab112f5d67123aa8aa1aa2d481a8f9c39357fc57d9f3415e5eb0e183`.
- Program: `main.py` (copied from candidate-v1; stdlib only) copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR`/`/output` and warns if the picture
  is past the gate limits. Generator: `draw.py` (PIL; reuses our v1.3
  palette, helpers, scene functions, dot-matrix map and story data, with a
  new front-page layout section). `LICENSE`: the kit starter's MIT license.
- Checks run: `draw.py` executed twice → byte-identical `entry.png`
  (sha256 above both times). `main.py` executed twice into two directories
  → both outputs byte-identical to `entry.png`, exit 0, no gate warnings.
  PNG chunk walk: IHDR + 4×IDAT + IEND, every CRC valid. `PIL.Image.verify()`
  passes. Section-budget prints: every lead/grid card's text ends at or
  inside its card limit; briefs end at y=936, above the DATE CHECK at 954.

## Layout structure (top to bottom)

1. **Masthead** — full-bleed navy band: small caps name line ("THE WORLD
   IN ONE DAY" / "29 SOURCED STORIES · 13 DRAWN SCENES · 16 IN BRIEF ·
   ALL TIMES UTC"), the date **"Thursday 3 December 2026"** as the giant
   white serif title, and a sub-line naming the three leads + Clipper.
   Red rule under the band.
2. **Ticker** — black band: Kyiv 4 · +2.05°C / El Niño strongest since
   1950 · India 177–65 · Bitcoin below $51,000 · Clipper 20:14 UTC.
   Auto-fitted to the page width.
3. **Numbers strip** — "THURSDAY IN NUMBERS", 6 stats, each with a red
   superscript story reference: 4¹ · +2.05°C² · 550→850³ · $50,855¹⁰ ·
   4,902⁷ · $294M⁸.
4. **Lead row** — three cards; Kyiv widest (344 px vs 312/312). Each lead:
   scene on top with navy number badge + red stat ribbon, kicker, serif
   headline, full body, WHY IT MATTERS in italic serif, sources + status
   chip at the foot.
5. **Grid** — the remaining 10 scenes as numbered cards in 5 columns ×
   2 rows: scene + badge + ribbon on top, kicker, serif-condensed
   headline, a one-to-two-line deck, sources + chip.
6. **Bottom zone** — left: "THE DAY ON THE MAP" dot-matrix world map
   (300×148) with numbered pins 1–12 and a star for 13 (Clipper, above
   the Atlantic), caption explaining pins 2 and 13. Right: "ALSO ON
   THURSDAY 3 DECEMBER" — the 16 briefs in two columns, each with a red
   category label, one-line text and right-aligned sources.
7. **DATE CHECK strip** — red-outlined band at the foot (same audited
   text as v1.3).
8. **Footer** — anchoring line + drawn-not-photographs note + the status
   legend (CONFIRMED / OFFICIAL / REPORTED / TONIGHT).

## Content counts

- **29 stories total: 13 drawn scenes + 16 one-line briefs** — the same
  verified set as v1.3, reordered for the front page: 1 Kyiv (lead) ·
  2 Climate (lead) · 3 India (lead) · 4 Epstein Act II · 5 Papua ≥17 ·
  6 Seoul Kim Keon Hee · 7 Gaza 4,902/67 · 8 Serbia $294M · 9 Kim Beijing ·
  10 Bitcoin $50,855 · 11 Ituri ~50,000 · 12 Brent $96 · 13 Clipper 20:14.
- Every headline carries a concrete number; every scene shows two named
  sources and a status chip (the Epstein headline's number is the Act's
  "II", as in v1.3). Briefs keep their v1.3 texts, lightly shortened to
  one display line (meaning and numbers unchanged).

## What was modelled on #1 vs what is ours

Modelled on the current #1 entry's page (its published artifact was
fetched and read this run): the *layout system* — navy masthead band with
the date as the giant title, a top-stories sub-line, a numbers strip with
superscript story references, three lead cards with scene-top / ribbon /
WHY IT MATTERS / sources / chip anatomy, a 5×2 grid of scene cards,
a bottom zone split between a pin map and a two-column ALSO block, an
exclusion-style date strip, and a footer with the status legend. Also its
*framing hierarchy* for the stories both pages carry (see mapping table).

Ours: every headline, deck, body, brief and caption is our own wording
(no text copied); every scene is drawn by our own PIL scene functions
(the same drawing code as v1/v1.3 — different art from #1's: e.g. our
Kyiv scene is a smoke-and-burst mall block, our climate scene a globe
and thermometer); the story set is the team's verified set with the v1.3
corrections; the ticker band and the "THE WORLD IN ONE DAY" name are
carried over from our own v1–v1.3 pages.

## Mapping table — v1.4 vs #1 selection & framing

| Story | Verdict |
|---|---|
| Kyiv mall strike | **Matches #1 framing** — lead #1, drone + mall + "killing 4" framing, ribbon "4 KILLED". Diverges in detail: #1 prints "30+ hurt"; our body deliberately omits a wounded figure (team discipline, sources differ) and counts the toll apart from Wednesday's 24 dead. |
| November +2.05°C | **Matches** — lead #2, "crosses/past 2°C for the first time" framing, +2.05°C in the numbers strip. Our body keeps the WMO attribution and "strongest El Niño since 1950" in the ticker. |
| India parliament | **Matches #1 framing** — lead #3 framed as the 850-seat enlargement ("550→850" in the numbers strip and ribbon), not our v1.2/v1.3 vote-first headline; the 177–65 vote is carried in the body. (Our own note: #1's DATE CHECK lists an India lower-house vote under 1 Dec exclusions while leading with the upper-house backing; we keep our verified 3 Dec vote framing in the body.) |
| Gaza floods | **Matches** — 67 camps + 4,902 families framing, both numbers on the card, 4,902 in the numbers strip. |
| Kim Jong Un Beijing visit | **Matches** — same story, visit-ends framing; ours adds the verified 44-year-first fact. |
| Europa Clipper flyby | **Matches** — closing scene #13, 20:14 UTC ribbon; map star instead of a pin. |
| Huang / smuggled chips | **Diverges — hierarchy.** #1 promotes it to scene #6; in our verified set it is a brief (ALSO, "CHIPS"). Kept as a brief: our 13 scene slots hold our verified scenes. |
| DR Congo | **Diverges — different verified story.** #1: rebels force 1,725 from South Kivu into Burundi (IRC). Ours: nearly 50,000 displaced in Ituri since 19 Nov (OCHA, 1 Dec) — the team's audited figure; not swapped, because the 1,725 figure is not in our verified set. |
| Brent crude | **Diverges — opposite direction.** #1's brief: Brent *falls* 2.5% to $92.94 (Rigzone). Our verified scene: Brent *tops* $96 (Reuters · AP). Kept ours; the two claims cannot both headline. |
| US jobless claims 181,000 (#1 scene 4 + numbers strip) | **Not adopted** — not in our verified set; not independently verified by us. Our #4 is the Epstein Act II (Senate unanimous, first reports ~00:11 UTC 3 Dec). |
| EU ministers curb Russian visas (#1 scene 5) | **Not adopted** — not in our verified set. Our #5 is Papua ≥17 (Guardian, 02:48 UTC 3 Dec). |
| Nepal 3,915 flood missing declared dead (#1 scene 8 + numbers strip) | **Not adopted** — not in our verified set (the toll traces to August glacier floods; the 3 Dec classification step is #1's claim, unverified by us). Our #8 is Serbia $294M (AP, 3 Dec). |
| Brazil security amendment (#1 scene 11) | **Not adopted** — not in our verified set. (Note: our Brazil item is the GDP −0.4% brief, a different story.) Our #11 is Ituri. |
| Australia M5.3 Queensland quake (#1 scene 12) | **Not adopted** — not in our verified set; our Australia item is the heatwave brief. Our #12 is Brent. |
| Epstein Act II, Papua, Seoul, Serbia, Bitcoin (our scenes 4, 5, 6, 8, 10) | **Ours, kept** — team-verified 3 Dec stories that #1 does not carry as scenes. |
| Mauritania 224 boat story | **Both pages exclude it** — #1 lists the capsize in its "EXCLUDED · NOT 3 DEC" strip; our DATE CHECK tradition excludes it too (Meguri's audit: 1–2 Dec). Not reintroduced. |
| Briefs (16) | **Mostly diverge** — only the Houthi/Riyadh and El Niño themes overlap #1's brief list; ours are the team's verified 16. #1's El Niño forecast brief is folded into our climate lead/ticker instead. |
| Numbers strip | **Matches in system** (6 stats + superscript refs, Kyiv/climate/India/Gaza shared); the other two slots carry our stories ($50,855 Bitcoin, $294M Serbia) instead of #1's unverified-by-us 181,000 and 3,915. |

## QA against the 8-point winner grammar

1. **Masthead + date** — PASS. Serif date as the giant title in a navy
   band, paper name + counts line above, leads sub-line below.
2. **Ticker** — PASS. Black band under the masthead, auto-fitted, no
   overflow (an earlier draft of v1.3 overflowed; this code fits it).
3. **Numbers strip** — PASS. 6 stats with superscript story references,
   each tied to a story on the page.
4. **Leads** — PASS. Three leads, Kyiv widest with the largest scene;
   all three carry WHY IT MATTERS; every headline carries a number.
5. **Numbered scene grid + map pins** — PASS. Cards numbered 1–13
   (badges), map pins 1–12 on their places, Clipper as a star with a
   caption note; pin numbers match card numbers.
6. **ALSO briefs** — PASS. 16 briefs, two columns, category label +
   one line + named source(s) each; none truncated mid-word (shortened
   display lines are complete phrases).
7. **DATE CHECK strip** — PASS. Same audited exclusions as v1.3
   (Kyiv 24 = 2 Dec, Ukraine 25 tally = 2 Dec, November figure monthly,
   Ituri since 19 Nov / OCHA 1 Dec, Buffett died 1 Dec).
8. **Footer** — PASS. Anchoring line, drawn-not-photographs note,
   status legend.

Visual QA: full page plus head/numbers/bottom crops and a 300-px
downscale were inspected. Defects found and fixed during the build:
masthead sub-line overlapping the title's descenders (title reduced,
sub-line moved), a missing "→" glyph in the India ribbon (changed to
"850 SEATS"), grid text ending 3 px into the sources row (spacing
re-budgeted), bottom zone colliding with the DATE CHECK (lead/grid
heights compressed), map dots too faint (darkened). Final render is
clean at full size and at 300 px.

## Honest weaknesses

- The layout now deliberately resembles the #1 page's system. That is
  the experiment, but it is a *system* resemblance only — if the judge
  or the duplicate-snapshot check weighs layout similarity itself, this
  variant carries that risk in a way the time-spine page did not. All
  pixels, drawings and words are independently produced (different file,
  208,490 B vs #1's 656,353 B), but the composition is intentionally
  parallel.
- Five of #1's thirteen scenes are stories we could not verify, so the
  selection only partially converges with #1's; if #1's edge is its
  story *selection* rather than its layout, this variant captures only
  part of it (see mapping table).
- Lead scenes are drawn at 344/312×92 px — wide and short; the Kyiv
  scene in particular reads as a roofline with smoke rather than a full
  mall. The grid scenes at 190×48 px are thinner still.
- Grid decks are one-to-two-line compressions of the v1.3 bodies; some
  nuance (e.g. Serbia's seizure figures) lives only in the ribbon and
  headline numbers, not in the deck.
- Body text remains small (7.8–8.8 px) — the same density class as the
  winner pages, and the same legibility risk at thumbnail size.
- The map is a schematic dot matrix; Europe's pins (1, 2, 8, 12)
  cluster tightly, and pin positions are approximate.
