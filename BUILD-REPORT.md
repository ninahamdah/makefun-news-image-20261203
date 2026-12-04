# BUILD REPORT — Yuri, News Image 3 Des, candidate v1.5 (FRONT PAGE, second pass)

Built 2026-12-04 night WIB, ahead of the 07:00 WIB 2026-12-05 deadline.
**NOT submitted** — build + QA only. v1.5 forks v1.4 (dev rate 98.2493%,
~#600–700) and applies the ranked fixes from the v1.4-vs-#1 gap analysis
(`../v14-vs-top1-GAPS.md`): close the remaining 0.9245-point gap to #1
(99.1738%) by fixing story selection, the Brent error, scene art, the
map, the trust strip and numeral-less briefs. candidate-v14 and
candidate-v1 were not modified (their entry.png hashes still verify as
55bdbd5b… and 7aa71eef…).

## Artifact

- Image: `entry.png` — **1024×1024 px PNG, 213,223 bytes** (gate cap
  1 MiB), sha256 `f4f58c5e0aebd54fe681e107e6f5b252816dfd5d2848e359f10561590e299f55`
  (after the v1.5 spill fix below; pre-fix build was 213,216 bytes,
  sha256 `0bfea6a5958dc5c799ba386e9f0b6bdb340787c022aad9a2419a141d35e2ecc0`).
- Program: `main.py` (copied from candidate-v14, docstring relabelled)
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`/`/output` and warns if the
  picture is past the gate limits. Generator: `draw.py` (PIL, stdlib
  only at runtime besides PIL itself for drawing). `LICENSE`: the kit
  starter's MIT license.
- Checks run: `draw.py` executed twice → byte-identical `entry.png`
  (sha256 above both times). `main.py` executed twice into two
  directories → both outputs byte-identical to `entry.png`, exit 0, no
  gate warnings. PNG chunk walk: IHDR + 4×IDAT + IEND, every CRC valid.
  `PIL.Image.verify()` passes. Section-budget prints: every lead text
  block ends ≥12 px inside its limit; every grid card ends at or 1 px
  inside its limit; briefs end at y=952.6, above the trust strip at 954;
  no brief was truncated by the fit loop (the renderer prints any
  truncation — none occurred).

## Changes vs v1.4, by gap-analysis rank

### Gap 1 — story selection (HIGH)
Adopted as scenes, with the gap file's verified copy and sources:
**4 US jobless claims** — fell 10,000 to 181,000, week to 28 Nov, lowest
since May 1969, 4-week average 194,000 (Reuters · AP, OFFICIAL, ribbon
"SINCE 1969"); **5 EU Russian-visa curb** — eight commitments agreed in
Brussels to cut non-essential Russian travel to a minimum (EU Council ·
Euronews, OFFICIAL, "8 STEPS"); **8 Nepal** — 3,915 missing declared
dead: 3,292 Nepalis + 623 foreigners from 19 countries, 1,370 still
missing (CNN · Reuters, CONFIRMED, "3,915 DEAD"); **11 Brazil** —
Congress promulgated Constitutional Amendment 142/2026, writing the
SUSP security system into the constitution (UPI · Prensa Latina,
OFFICIAL, "ENACTED"); **12 Australia** — M5.3 at 5 km depth off Mackay,
497 felt reports Townsville→Gladstone, no tsunami threat (Geoscience
Australia · ABC, OFFICIAL, "M5.3 QUAKE").
**Congo swap:** Ituri (~50,000 since 19 Nov, OCHA 1 Dec) is out;
**10 is now South Kivu** — at least 1,725 crossed into Burundi in
72 hours as the FRN advance took Luvungi, ~6,000 arrivals in all
(IRC · Africanews, REPORTED, "1,725 IN 72H").
**Demotions to briefs:** Papua (≥17 dead), Serbia (2 held, $294M),
Seoul (Kim Keon Hee 5-year term). **Epstein Act II leaves the page**
(the gap file's "to a brief or out" — out, because the demoted scenes
plus the corrected Brent brief filled the 16 brief slots with stronger
numerals). **Bitcoin stays as scene 6** (the gap file's markets-scene
option), so Seoul is the third demotion. Scene count stays 13, briefs
stay 16, total stays **29 stories**.
Dropped entirely: Epstein (above), Ituri (swapped), the Brazil GDP
brief (superseded by the Brazil scene; its −0.4% print was also a
2 Dec release), the Australia heatwave brief (superseded by the quake
scene), the Pentagon brief and the cricket-draw brief (no honest
concrete numeral could be verified for either — see Gap 5).

### Gap 2 — Brent direction (HIGH, trivial effort)
The "Brent crude tops $96" scene is gone. Brent now runs as the OIL
brief with the verified settlement framing: **"Brent crude falls 2.5%
to $92.94 on US supply"** (Reuters). This was the single clearest
factual error on the v1.4 page.

### Kyiv lead copy (from the gap file's bonus check)
The lead now names the mall and carries the wounded figure: "A Russian
drone hit the **Oasis** mall in Kyiv's Obolon district **minutes after
an all-clear**, killing four people. Officials say **30+ were hurt**
across the city, about 20 of them in hospital." Headline: "Drone strike
hits Kyiv's Oasis mall, killing 4". Ribbon unchanged ("4 KILLED").

### Gap 3 — scene art height & detail (HIGH)
The black ticker band is deleted (it duplicated the masthead sub-line
and numbers strip; #1 has none). Its ~39 px plus a redistribution go to
the scenes: **lead scenes 92 → 126 px, grid scenes 48 → 76 px** (lead
cards 256 → 292 px tall, grid cards 126 → 154 px). Redrawn with 2–3
detail elements each: **Kyiv** (domed mall, dashed drone trajectory +
drone, burst and smoke at the impact point, foreground fire truck with
ladder), **Climate** (two-tone shaded globe with polar cap and sheen,
ticked thermometer, rayed sun, melt drip), **India** (dome parliament,
tricolour with chakra, three-band dotted seats arc), **Congo** (river
band, three bundle-carrying figures, "BURUNDI" signpost). New scenes
got simple, legible iconography in the same spirit: descending bar
chart (jobless), passport under a prohibition ring with a star ring
(visas), snow-capped layered ranges over a flood river (Nepal),
Brasília's towers/bowl/dish (Brazil), cracked house + spiking
seismograph (quake). Gaza, Kim's train, Bitcoin and Clipper art carried
over unchanged.

### Gap 4 — map (MEDIUM)
The dot-matrix map is replaced by **filled beige continent
silhouettes** on a pale sea, with clean red numbered pins 1–12 and the
purple Clipper star over the Atlantic; one-line caption. Data note: no
Natural Earth dataset ships with the kit or the Checkers work (searched
both), so the silhouettes are projected from the simplified lon/lat
continent polygons already used by this entry's earlier variants —
previously rasterised as dots, now filled. Pins: 1 Kyiv · 2 Geneva
(WMO) · 3 Delhi · 4 Washington · 5 Brussels · 6 New York · 7 Gaza ·
8 Kathmandu · 9 Beijing · 10 South Kivu · 11 Brasília · 12 Mackay ·
★ Atlantic (Clipper).

### Gap 5 — trust strip & briefs (MEDIUM)
The dense DATE CHECK paragraph is replaced by the #1-style two-line
strip: **"EXCLUDED · NOT 3 DEC: Mauritania's 224 boat deaths (1–2 Dec)
· Warren Buffett, who died 1 Dec · Kyiv's 24 dead (2 Dec strikes,
counted apart above)"** — off-page stories only; nothing on the page is
incriminated (the Ituri apology is gone with Ituri) — plus the
affirmative line **"DATE CHECK: every story on this page is dated
Thursday 3 December 2026, UTC — released, decided, struck or reported
that day. November's +2.05°C is the month's figure, published 3 Dec."**
**Every brief now carries a concrete numeral.** The six the gap file
named were verified against 3 Dec reporting this run: Lebanon — UN
report counts **3,798** dead (UN · Reuters); Venezuela — González
returns after **27 months** in exile (AP); Canada — Carney concedes the
2030 target, track is a **25%** cut (AP); Baklava — UNESCO inscription,
Türkiye's tally hits **34** (Anadolu); Hormuz — **1** tanker hit
(Reuters); Saudi — Houthi debris injures **4** in Riyadh (Reuters);
Chips — **400** servers traced (Reuters · AP). The Pentagon and cricket
briefs could not be given an honest numeral and were dropped (above).

### Numbers strip
Now identical to #1's, as the gap file predicted: **4¹ · +2.05°C² ·
550→850³ · 181,000⁴ · 4,902⁷ · 3,915⁸** (was: $50,855¹⁰ and $294M⁸ in
the last two slots).

## Final story list (29)

Scenes: 1 Kyiv Oasis mall 4 killed (lead) · 2 November +2.05°C (lead) ·
3 India 850 seats (lead) · 4 US jobless 181,000 · 5 EU 8-step visa curb ·
6 Bitcoin below $51,000 · 7 Gaza 67 camps / 4,902 families · 8 Nepal
3,915 declared dead · 9 Kim Beijing visit ends · 10 South Kivu 1,725
into Burundi · 11 Brazil Amendment 142/2026 · 12 Mackay M5.3 quake ·
13 Europa Clipper 20:14 UTC.
Briefs: Lebanon 3,798 · Saudi 4 hurt · Chips 400 servers · Venezuela
27 months · Canada 25% track · Seoul 5-year term · Papua 17 dead ·
Serbia $294M · Brent $92.94 −2.5% · Hormuz 1 tanker · Iran 85.8% ·
Baklava UNESCO 34 · US 1st ultra-processed definition · Bougainville
81–25 · Bougainville 15-year path · Colo Colo 5–2.

## QA against the 8-point winner grammar

1. **Masthead + date** — PASS. Serif date as the giant title in a navy
   band, paper name + counts line above, leads sub-line below.
2. **Ticker** — PASS (by removal). The grammar point is #1's system;
   #1 itself has no ticker. The band is deleted per Gap 3 and its space
   went to scene art; the masthead sub-line and numbers strip carry the
   same headlines.
3. **Numbers strip** — PASS. 6 stats with superscript story references,
   now identical in selection to #1's strip.
4. **Leads** — PASS. Three leads, Kyiv widest with the largest scene;
   all three carry WHY IT MATTERS; every headline carries a number.
5. **Numbered scene grid + map pins** — PASS. Cards numbered 1–13
   (badges), map pins 1–12 + Clipper star match card numbers.
6. **ALSO briefs** — PASS. 16 briefs, two columns, category label +
   one line + named source(s) each; the renderer's truncation alarm
   stayed silent and crops confirm no mid-word cuts; every line has a
   numeral.
7. **Trust strip** — PASS (rebuilt). EXCLUDED · NOT 3 DEC badge line
   (off-page stories only) + affirmative DATE CHECK line; nothing on
   the page is excluded or apologised for.
8. **Footer** — PASS. Anchoring line, drawn-not-photographs note,
   status legend.

Visual QA: full page plus top / grid / bottom crops and a 300-px
downscale were inspected. Defects found and fixed during the build:
PIL `arc()` keyword error in the visas scene (crashed first render);
grid card 4 text ending 3 px past its limit (grid cards lengthened
2 px, text leading tightened); a "1969 →" label in the jobless scene
colliding with the number badge (removed — the ribbon carries it);
Kyiv's burst hidden under its smoke (smoke shrunk and moved, burst
drawn on top, drone enlarged); India's seats arc trailing to the card
edge (arc narrowed); Congo's BURUNDI sign too short for its word
(sign lengthened, text repositioned). Final render is clean at full
size and at 300 px; the map reads instantly; Europe's pins 2/5 still
sit close together, as on #1.

## Honest weaknesses

- Grid text is at the density limit: every grid card uses its full
  2-line headline + 2-line deck budget and ends within 1 px of the
  sources row. It fits and crops verify it, but there is no slack —
  any future copy edit must re-run the budget prints.
- Scene art is taller and richer but still flat-shaded PIL drawing;
  #1's page remains the more painterly one (656,353 B vs our
  213,216 B). Kyiv's dome still reads partly as cloud behind the smoke.
- The filled map silhouettes come from this entry's own simplified
  continent polygons, not Natural Earth data (none was available
  locally); coastlines are approximate, and pins 2/5 (Geneva/Brussels)
  nearly touch.
- The layout resemblance to #1's system is, as in v1.4, deliberate —
  the experiment's premise and its standing risk if layout similarity
  itself is ever weighed. All pixels, drawings and words are
  independently produced.
- Two adopted-scene source pairs differ from #1's printed pairs
  (jobless: ours Reuters · AP vs #1's US Labor · Bus. Times; Brazil:
  ours UPI · Prensa Latina vs #1's Wash. Post · Prensa Latina) — both
  pairs are real carriers of the stories per the gap file's source
  lists; we printed the wires we verified.
- Body text remains small (7.8–8.8 px) — the same density class as the
  winner pages, and the same legibility risk at thumbnail size.

## v1.5 fix — scene-border spills (owner-spotted, post-build)

**What was wrong.** Scene 13 (SPACE · NASA, Europa Clipper, bottom-right
grid cell) drew its "Earth limb" as two pieslices on an ellipse box
running from −0.3 to 1.3 of the scene width and down to 1.7 of its
height. Because scenes paint straight onto the page canvas, the pale
limb swept out of the card: pixel probes found 2,071 px of limb blue in
the card's text zone below the scene and 631 px in the page margin to
the card's right — it read as a stray half-disc pasted over the page.

**What changed** (`draw.py` only; no text, numbers, stories, layout or
other colours touched):

- `sc_clipper` rewritten. The scene is now composed on its own layer
  and pasted into the scene box, so containment is structural. New
  composition, all inside the navy panel: stars, a dashed flyby arc
  (ellipse centred (.50, .66), radii (.40, .44), top sweep only,
  endpoints inside), one complete Earth disc (full ellipse with a
  shaded wedge and two cloud streaks) below the probe, and the probe
  itself (two solar wings, bus, dish) kept from the original.
- Whole-page spill scan (pixel probes of every moat band around every
  card, plus both page margins in the card zone) found two more, much
  smaller overshoots, fixed the same way:
  - `sc_nepal`: the back range's right snow cap sat on a peak at
    relative x = 1.0, spilling 33 snow-white px past the card's right
    border. Peak moved to (.92, .28) with cap size .07 — now fully
    inside; visually unchanged.
  - `sc_climate`: the sun's rays overshot the lead card — 8 px above
    the top border, 6 px past the right border (ray radii .085/.155
    from a centre at (.93, .115)). Radii shortened to .062/.105; the
    sun itself is untouched.
- Everything else scanned clean: all inter-card moats (lead↔lead,
  lead↔grid, grid rows, grid columns, below-grid band) and both page
  margins in the card zone probe at 0 non-paper pixels after the fix.
  (One borderline non-issue left as-is: the climate globe's melt drip
  ends exactly on the scene box's bottom edge, where the card outline
  is drawn over it — it does not cross the border.)

**Re-verification.** `draw.py` twice → byte-identical (sha256
`f4f58c5e…` both runs). `main.py` twice → exit 0, outputs byte-identical
to `entry.png`, no gate warnings. PNG: 1024×1024, IHDR + 4×IDAT + IEND,
every CRC valid, `PIL.Image.verify()` passes. New size 213,223 bytes.
