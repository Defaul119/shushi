# QA_NUMBERS: independent check of numbers and factual claims in DESIGN_BOOK.md

Scope: Title page to §3.3, §5, Appendix G/H. Book not edited. Recomputation scripts are in this folder (c1.py to c10.py).
Method: every data number recomputed from `data/processed/*.csv`, the raw BITRE/First Nations/state workbooks in `Datas/`, the KNIME workflow folder (`knime/BeyondTheRoadToll/`), `audit1.json`, and the live site code. Figures 3 to 6 and 7 to 15 opened and compared with captions.

## Summary counts

| Result | Count |
|---|---|
| Items checked | 138 |
| MATCH | 117 |
| MISMATCH / WRONG | 14 |
| UNTRACEABLE (from repo) | 4 |
| Internal-consistency issues (separate list, section C) | 5 |
| Overclaiming sentences (section D) | 9 |

Headline result: every headline data number the brief asked about is correct (34,033 to 39,505, -11.5%, 152.3 to 153.8, 150.4 to 153.8, 93.1%, 74.7%, 22/6/2/61/28, 7.3/26.4/13.1, 2,357 and -32%, all First Nations figures, 117,919 / 86,140, 112 nodes, ethics counts, audit counts). The errors are in site-behaviour claims, one KNIME label, one count unit, line references and a few wording issues.

---

## A. MISMATCH / WRONG / UNTRACEABLE (apply these)

| # | Line | Current text (exact) | Correct text (exact replacement) | Source / evidence |
|---|---|---|---|---|
| A1 | 381 | `Below 1,100px the two panels stack (A above B), so phones and tablets always read the evidence first and the supporting view second. From 1,100px they sit side by side at 7:5 (Chapters 1, 2 and 4) or 6:6 (Chapters 3 and 5).` | `Below 980px the two panels stack (A above B), so phones and tablets always read the evidence first and the supporting view second. From 980px they sit side by side at 7:5 (Chapters 1, 2 and 4) or 6:6 (Chapters 3 and 5).` | WRONG. `website/css/editorial.css:703-708` (`@media (min-width: 980px) { .board-grid { grid-template-columns: ... } }`, loaded after `layout.css:296` which has 1100px, and same specificity, so 980px wins). `index.html` loads editorial.css after layout.css. Ch ratios (7:5, 6:6) are correct (editorial.css:709-713). |
| A2 | 403 | `Below 1,100px the panels stack, with Chart A above Chart B.` | `Below 980px the panels stack, with Chart A above Chart B.` | Same. Also fix line 560 (Section 4.1 table, out of scope but same error): `side by side from 1,100px` to `side by side from 980px`. The two v3 wireframe PNGs repeat the wrong value in their callouts (`v3_page_overview_desktop.png` "Panels side by side from 1,100px / stack below 1,100px"; `v3_page_overview_mobile.png` callout 11 "Panels stack below 1,100px"); regenerate from the SVG sources. |
| A3 | 381 | `on phones they run full width at about 40px tall` | `on phones they run full width at 44px tall (the --tap token)` | WRONG. `css/components.css:30` (`.seg button { min-height: var(--tap) }`), `:54` (`.explore-controls select { min-height: var(--tap) }`); `--tap: 44px` (`editorial.css`). The mobile wireframe callout 10 ("36 to 40px tall") is also wrong. |
| A4 | 170 | `Inside the "Ch3 Not every crash is equal" metanode` | `Inside the "Ch3 Severity profiles" metanode` | WRONG. Metanode name in `knime/BeyondTheRoadToll/Ch3 Severity profiles (#9)/workflow.knime:6` is "Ch3 Severity profiles". (Search of `processing/knime` finds no "Not every crash".) |
| A5 | 120 | `(265 and 70 such cells; the smallest published cell is 5)` | `(265 and 70 suppressed table rows, each with "n.p." in both the count and the bed-days column, so 530 and 140 cells; the smallest published cell is 5)` | MISMATCH of unit. Raw sheets: state `raw` has 530 cells equal to "n.p." in 265 rows (cols 11,12: 185 each; cols 27,28: 80 each); First Nations `raw` has 140 cells in 70 rows. Smallest published count 5 in both: confirmed. The same wording appears in Table row at line 244 ("265; 70") and Summary of risks row 1, so apply the "rows" wording there too. |
| A6 | 245 | `3,754 and 302 (12 CSVs, all national)` | `3,754 and 302 (12 CSVs: the 7 chapter files in website/data and 5 in website/data/research; the 302 cells of 1 to 4 all sit in national-derived files)` | WRONG as worded. `ethics_checks_output.txt` tested 12 CSVs including `ch4_state_cyclists.csv` and `ch5_*` (state and First Nations workbooks) and `research/c3_state_rates.csv`. Totals 3,754 and 302 recompute (6+167+121+8 = 302). |
| A7 | 261 | `attributes cause to structure and place (`index.html:377, 382, 392`)` | `attributes cause to structure and place (`index.html:376, 377, 391`)` | WRONG line refs. `index.html:382` is `</div><!-- /.chapters -->`; "structural barriers" is line 391; "Human geography shapes much of that disparity" is line 376, "structural gaps" line 377. (ETHICS_EVIDENCE.md:131,220 carry the same stale numbers.) |
| A8 | 279 | `Rural "high-speed" roads "raise crash risk" (`index.html:377`)` | `Rural "high-speed" roads "raise crash risk" (`index.html:376`)` | WRONG line. "raise crash risk" is on line 376; line 377 is the "57-76%" paragraph. Also fix the same pair in Appendix G row 9 (line 1282: `index.html` lines 179, 198, 377, 388 becomes 179, 198, 376, 388) and Summary of risks row 6 (`index.html:179,198,377,388` becomes `179,198,376,388`). Lines 179, 198, 388 are correct. |
| A9 | 261 | `has no "behaviour", "problem" or "disadvantaged" (E4)` | `has no "behaviour" or "disadvantaged" in the Chapter 5 text (E4)` | WRONG as worded for "the site". "problem" occurs once, `index.html:390` ("the road toll is no longer one single crash problem", Verdict). "behaviour" 0 and "disadvantaged" 0 confirmed across html and js. |
| A10 | 443 | `Every number in headlines, topic sentences and panel titles is a `data-fill` span that `facts.js` recomputes from the CSVs on load.` | `Most numbers in the topic sentences and several panel titles are `data-fill` spans that `facts.js` recomputes from the CSVs on load; some headline and story-turn numbers are typed text (for example "1 in 14", "1 in 4", "1.5×", "a third", "more than doubled", "+15%", "93%", "57-76%", "41%", "44%", "1,314").` | WRONG (overstated). `index.html`: the five `<h2>` headlines contain no `data-fill` span (e.g. line ~248 "Pedestrians are 1 in 14 ... 1 in 4"); Ch5 panel A title ("1.5 times") and story-turn paragraphs (lines 179, 198ff, 376-377) are literal text. 27 lines carry `data-fill`; the mismatch counter is `main.js:42`. |
| A11 | 443 | `so the prose and the charts cannot drift apart` | `so any drift between the filled prose and the charts is detected on load` | Overclaim (see A10; typed numbers can drift, and `facts.js` only logs mismatches). |
| A12 | 196 | `Cyclists grew fastest, and the growth was concentrated at older ages.` | `Cyclists grew fastest, and the proportional growth was largest at older ages (65 to 74: +138%; 75+: +142%), although ages 40 to 64 supplied the most extra admissions (about 1,009 a year, 46% of the cyclist rise, against about 528 a year, 24%, at 65+).` | MISMATCH in meaning. `ch2_age_roaduser.csv` Pedal cyclist rows: 40-64 avg 2,230.3 to 3,239.7; 65-74 281.0 to 669.0; 75+ 98.7 to 238.7; total rise of the seven age bands 2,174 a year. DATA_CHECKS.md:1141 gives "about 530" for 65+. |
| A13 | 213 | `Admissions returned to the range by July` | `Admissions returned to the range by June (3,024 against 2,940 to 3,206)` | MISMATCH (minor). `ch4_monthly.csv`: June 2020 = 3,024 inside base_min 2,940 / base_max 3,206; May 2020 (2,900) is the last month below. Figure 5 shows this. |
| A14 | 483 | `Transitions last about 320–400ms` | `Transitions last about 350 to 450ms (default 400ms; CSS token 320ms)` | MISMATCH (minor). `Viz.dur()` calls in `js/charts/*.js` use 350, 380, 400 and 450; `common.js:137` default 400; `--dur: 320ms` only for CSS. |
| A15 | 14 | `≈11,950 words (body text only: ...)` | keep, but recount (marked FINAL): my count of lines 43-816 excluding tables, figure captions, blank lines and `---` is 12,206 words (headings and list markers included); excluding Section 4 the in-scope sections count 8,807. | UNTRACEABLE: no recorded word-count script. Difference 2.1%, so "≈" is defensible; confirm after placeholders are filled. |
| A16 | 203 | `The rate panel's y-axis does not start at zero, so that year-to-year movement is visible` | `Neither y-axis starts at zero (counts from 32,000; rate from about 143), so that year-to-year movement is visible` | MISMATCH vs image. `eda_fig3_annual.png`: left panel axis 32,000 to 40,000+; right panel starts near 143. Book mentions only the rate panel, while 2.4.4 claims bar charts only start at zero (fine) but these are line charts. |
| A17 | 73, 789 (and 671) | `pedestrians 7.3% of admissions but 26.4% of deaths in hospital` | `pedestrians 7.3% of admissions but 26.4% of deaths in hospital (both 2011-19)` | Window not stated; see C1. 7.3% is `cases_1119` (including deaths); the 6.5% in Fig 4 and line 195 is `hosp_1621`. |
| A18 | 1288 / 261 | (no text error) | UNTRACEABLE items | `1,314 road deaths in 2025` (line 394 in Sources paragraph, BITRE 2025b, not in repo data; cited externally); `axe-core 4.14.1` (line 306; version not recorded in `audit/` files, but it matches the installed npm package used for the audit); "about nine small pedestrians" in `hero-street.jpg` (only in ETHICS_EVIDENCE E3, not re-counted); the Hussain/Commonwealth 5/13/29% speed figures (verified only through CITATION_CHECK.md). |

Source-document bug (not a book error, but the fixer should know): `report/design_book/audit/A11Y_AUDIT_V3.md` summary row 1 says "72 node-hits, 3 distinct rules"; the body and `audit1.json` give 98 node-hits and 2 rules (88 label-content-name-mismatch + 10 color-contrast). The book's 98/2 is correct.

Data-file side finding: `data/processed/ch5_first_nations_profile.csv` has `np_cells = 0` for "First Nations people / Heavy transport driver, passenger or unknown position", but the raw First Nations sheet has 2 suppressed half-years there (so 14 per group, as the book says at line 120, matches raw; the CSV sums to 12 for First Nations). Fix in KNIME/reference or the tooltip will under-report.

---

## B. Site-behaviour claims (section 2 of task)

| Claim (line) | Verdict | Evidence |
|---|---|---|
| Nav order Investigation, Solutions, Behind the Data (373-378, 375) | MATCH | `index.html:36-62` |
| Menu button below 720px (375, 403, 493) | MATCH | `css/nav.css:279` (max-width 719px), `shell.js:231` |
| Theme switch in the tracker row (376) | MATCH | `index.html:79-86` (`.header-bar-inner`) |
| Tracker items 01 Paradox, 02 Over-65s, 03 Severity, 04 Lockdown, 05 Equity, Verdict (376) | MATCH | `index.html:70-77` |
| Header with tracker sticky from 720px; phones only progress bar fixed (376) | MATCH | `css/nav.css:65-67` |
| Text column 720px; boards 1,140px (381) | MATCH | `editorial.css` tokens `--col: 720px`, `--board-w: 1140px` |
| Panels stack below 1,100px / side by side from 1,100px (381, 403, 560) | WRONG, see A1/A2 | 980px |
| Panel ratios 7:5 Ch1,2,4; 6:6 Ch3,5 (381) | MATCH | `editorial.css:709-713` |
| Controls about 40px tall on phones (381) | WRONG, see A3 | 44px |
| Ch4 road-user control: six-button group at 1,000px and wider, select below (453, 572) | MATCH | `css/ch4.css:8-11` |
| Ch1 unit grid 8 or 9 columns (453) | MATCH | `ch1.js:349` |
| Hero: stat rail 1,130 / 39,505 / 35, five-step roadmap (377) | MATCH | `index.html:108-130` |
| Five boards, same order (part label, headline, two topic paragraphs, captioned photo, Explore bar with chip, two panels, source line, story turn) (378) | MATCH | `index.html` ch1 to ch5 sections |
| Verdict, cards to other two pages, footer (379) | MATCH | `index.html:386-426` |
| `causes-solutions.html` redirect, hashes #causes-section, #c1 to #c4 go to causes.html, others to solutions.html keeping hash (383) | MATCH | `causes-solutions.html:8-14` |
| localStorage key `btrt-theme`, `js/shell.js:54` (311) | MATCH | `shell.js:54` |
| Only third-party request is Google Fonts on three live pages (`index.html:9-11`) (311) | MATCH | all three pages have 2 `fonts.googleapis` refs; 30 html/css/js files counted (30) |
| Fonts: Newsreader body 18px, line-height 1.64; Public Sans 13-14px (446) | MATCH | `editorial.css` `--fs-body: 18px`, `--lh-body: 1.64`, `--fs-ui: 14px`, `--fs-note: 13px` |
| Tokens: `--rise` #B8291E, `--fall` #0B4F8A, `--context` #737B86, `--accent2` #6B3FA0 (446) | MATCH | `editorial.css` |
| Tooltip on hover/tap/focus; closes on Esc, blur, tap elsewhere (449, 506) | MATCH | `common.js:239-262` |
| Tap: first opens, second closes; scrolling closes (500) | MATCH | `common.js:363-365`, `:260` |
| Ch1 hover affects only Chart A; click sets year; B has ‹ › buttons (505, 507) | MATCH | `ch1.js:286-340` |
| Ch3: two-way switch "Deaths in hospital / Days in hospital"; "Compare by age" select; row click sets road user; hover only tooltip (421, 502) | MATCH | `ch3.js:198-214`, `:297-300` |
| Ch3 windows: deaths 2011-19, bed days/stays 2016-21; rates drawn only with at least 100 cases and 10 deaths; stays at least 100 | MATCH | `ch3.js:8,122-123`; `processing/knime/sections/ch3.py:55-58` |
| Ch5 controls "Per 100,000" / "Index (2011 = 100)"; "By road user" / "By where they live"; Highlight buttons; other group dimmed to 35% in both charts; hover temporary highlight; arrow keys on Chart A | MATCH | `ch5.js:218-262`, `css/ch5.css:19`, `ch5.js:460` |
| Ch5 only: hover highlights in both panels; elsewhere hover never changes the other panel | MATCH | `ch5.js:255-260` vs other charts |
| Ch1 A y-axis 70-120; Ch5 A index view 80-220; 100 baseline | MATCH | `ch1.js:157,180`, `ch5.js:313` |
| Ch2 colour ramp capped at -50% and +100%; hatching under 30 a year | MATCH | `ch2.js:25,155-178` |
| Ch4 ring label "2,357: lowest month" | MATCH | `ch4.js:323` |
| `Viz.bus`, `Viz.flash` (600ms), `Viz.dur()` zero under reduced motion, `#viz-live` | MATCH | `common.js:137,162-169,565-612` |
| Charts redraw only on width change | MATCH | `common.js:383-388` (docs "ignores height-only changes") |
| Flyouts: hover or pin on click; ArrowDown; Esc, click outside or focus outside close (490) | MATCH | `shell.js:358-440` |
| No "Show the numbers" tables in current build | MATCH | no `<details>`/tables in html; `Viz.fillTable` is dead code in `common.js:508` |
| Seven photographs; CREDITS.md linked from no page; 6 of 7 licences need credit; hero is CC BY-SA 2.0 | MATCH | `img/photos/CREDITS.md`; no html references |
| "crash" 48, "accident" 0 | MATCH | per-file counts 22+4+3+2+7+10 = 48; 0 accident |

---

## C. Internal consistency

C1. **Pedestrian share of admissions, three values, two windows.** 7.3% = 2011-19 `cases_1119` (admissions including those who died); 6.5% = 2016-21 `hosp_1621` (discharged alive); 6.6% was the old wrong-window figure (line 215 explains 6.6 to 6.5). The book gives 7.3% at lines 73 and 789 with no window, then 6.5% at lines 195, 209 and 391 (storyboard). The site's Ch3 text does state both windows (`index.html` "Between 2011 and 2019 ... 7.3%", "2016-21 ... 6.5%"). Fix: add "(2011-19)" at lines 73 and 789 and add one sentence under Fig 4: "The 7.3% quoted in Section 1.2 and 5 is the 2011-19 share including patients who died; Figure 4 uses 2016-21 hospitalisations, 6.5%." Also line 195 pairs 6.5% (2016-21) with 26.4% (2011-19) and 13.1% (2016-21) without windows for each (the Figure 4 caption has them).
C2. **"rate flat at about 152-154" (line 71)** is an endpoint statement (2011 152.3, 2021 153.8). The same series peaked at 161.1 in 2016 and fell to 148.0 in 2020 (line 205, correctly). Suggest "152.3 in 2011 and 153.8 in 2021".
C3. **"level" in 2011 for First Nations (line 791 and 63/73)** holds only with the back-cast denominator (144.8 vs 148.6, ratio 0.97); with the Census-based 669,900 denominator the 2011 First Nations rate is 174.2 (ratio 1.18, `DATA_CHECKS.md:1466,1932`). Line 258 states the +14% alternative but §5 states "level" flat.
C4. **"3-year averages" vs single years.** Q2 (line 74) correctly says 3-year averages. Line 145 (2.2 derived variables) fine. No mislabelled window found elsewhere: deaths 2011-19, bed days 2016-21, First Nations profile 2016-21 pooled are consistent across lines 118, 149, 190, 437.
C5. **"Hospitalisations" vs "cases".** The 2011-19 pedestrian shares use `cases` (include deaths) whereas the headline 34,033/39,505 uses `hosp` (cases minus deaths). Line 122 defines both, but the "admissions" label is applied to both. Add "(cases, 2011-19)" where 7.3% is used.

---

## D. Overclaiming sentences in the book's own prose

| Line | Sentence (excerpt) | Problem | Neutral rewrite |
|---|---|---|---|
| 47 | `Non-fatal injuries are a much larger and longer-lasting burden than deaths` | Data show counts and bed days only, no duration of disability | `Non-fatal injuries are far more numerous than deaths (35 admissions per road death in 2021), and each admission averages several days in hospital` |
| 53 | `Older cyclists, older pedestrians and First Nations people carry a growing or disproportionate share of the burden` | Older pedestrian admissions fell (75+: -18.4% counts, -35.3% per person; 65-74: +11.1% counts, -16.7% per person); only their severity is high | `Older cyclists and First Nations people account for a growing share of admissions, and older pedestrians for a disproportionate share of deaths in hospital` |
| 117 | `National counts after those years are therefore understated` | Inference; BITRE says only "not directly comparable" | `BITRE notes the series is not directly comparable across these years, and national counts after them are probably lower than they would otherwise be` |
| 198 | `2020 behaved like a natural experiment` | Causal label; the book's own check says 70-92% of the April fall was hospital-wide | `2020 offers a before-and-after comparison, though not a clean one` |
| 790 | `When travel collapsed in April 2020, admissions fell by a third` (also Q4 line 72: "when travel changed suddenly") | The dataset has no exposure/travel data (book says so at line 124 item 6) | `In April 2020, during the first COVID-19 restrictions, admissions fell by a third` |
| 788 | `so the injury toll has not improved` | Counts rose 16%; rate roughly flat; breaks understate; "toll" undefined | `so the rate of admissions per person did not fall` |
| 791 | `recording was already nearly complete` (remote areas) | The 99% figure is for Very Remote in 2011-12 only; Remote band mixes Remote and Very Remote; Regional completeness (88%) is an assumption | `where the 2011-12 identification study found the highest completeness (99% in very remote areas)` |
| 443 | `so the prose and the charts cannot drift apart` | see A11 | see A11 |
| 253 | `A person could not be picked out of our files.` | Followed by limits, but stated flatly; no re-identification test | `We found no cell in our files that is finer than BITRE's own release; we ran no formal re-identification test` |

Not overclaims (checked): "Pedestrians ... account for 26.4% of deaths in hospital", "about three-quarters of the count rise remains" (75.6% after population growth), and "the checks bound it rather than explain it away" are supported by DATA_CHECKS.md:1931-1936.

---

## E. Figures (task part 4)

| Figure | Image checked | Result |
|---|---|---|
| 3 `eda_fig3_annual.png` | Title "Annual hospitalised road-crash injuries, Australia, 2011-2021"; counts and crude-rate panels; Vic 2012 line, NSW 2017-18 band; peak 39,866 (2019), rate peak 161.1 (2016), 2020 dip, 2021 153.8 | MATCH caption and text; see A16 (counts axis also non-zero) |
| 4 `eda_fig4_burden_share.png` | Pedestrians 6.5 / 13.1 / 26.4; cyclists 19.0 / 11.2 / 5.6; motorcyclists 22.3 / 25.1 / 15.0; car drivers 33.6 / 30.4 / 31.6; car passengers 12.4 / 12.0 / 15.9. Legend windows 2016-21, 2016-21, 2011-19 | MATCH caption and text |
| 5 `eda_fig5_monthly.png` | 2019, 2020, 2021 lines vs 2015-19 min-max range and mean; annotation "April 2020: 2,357 (32% below April 2019)"; above range Sep, Nov, Dec 2020; 2021 above Jan, Mar, May and below Aug, Oct | MATCH, except A13 (back in range in June, not July) |
| 6 `eda_fig6_age_roaduser.png` | Heatmap -100 to +100; cyclists +78 / +92 at 65-74 / 75+; motorcyclists +64 / +62; car drivers 0-7 +215%* hatched; pedestrians and car passengers negative in every band | MATCH caption and text |
| 7 to 10 (v1 wireframes and storyboard) | Storyboard has eight frames, numbers 152.3 to 153.8, 142%, 7.3%/6.5%/13.1%/26.4%, 145 to 226 vs 149, "Show the numbers" in frames 1-8 | MATCH. Frame 5 shows the three-step stepper (Admissions, Bed days, Deaths), as the book says. Frame 5 pairs "Admissions 6.5%" with "Deaths 26.4%" (windows differ; see C1) |
| 11 `v3_page_overview_desktop.png` | Masthead nav, tracker with theme switch, hero, stat rail 1,130 / 39,505 / 35x, five boards, verdict, footer | MATCH structure; callout "Panels side by side from 1,100px" WRONG (A2) |
| 12 `v3_board_desktop.png` | Ch3 board; explicit "illustrative" values (car driver 52%, etc.) differ from data (32.8%); callout 12 click/Enter sets road user | MATCH the book's "values illustrative" statement |
| 13 `v3_page_overview_mobile.png` | Menu button, swipe tracker, stacked panels, menu open inset | MATCH structure; callouts "1,100px" (A2) and "36 to 40px" (A3) WRONG |
| 14 `v3_site_map.png` | Three pages, masthead links, orange next-cards from verdict, legacy redirect | MATCH |
| 15 `v3_storyboard.png` | Six frames; 1,130 / 39,505 / 35x; 6.5% and 13.1% (2016-21); 145 to 226, 149; Behind the Data card | MATCH text of line 408 |
| Figures 1, 2, 16 to 21 | `[[SCREENSHOT]]` placeholders, no image | not checkable |
| `figures/before/iter0_ch3_burden_1280.png`, `presentation/.../site_ch3.png` | Referenced only in out-of-scope Section 4 | not checked |

---

## F. MATCH appendix (compact)

Note: line numbers in this appendix (and in A18) are approximate (about plus or minus 10 lines); search for the quoted numbers. Line numbers in sections A to E were taken from `grep -n` and are exact for the first-listed line.

| Line | Claim | Source recomputed |
|---|---|---|
| 47, 71, 189 | road deaths -11.5% (1,277 to 1,130) | `ch1_trend.csv`: -11.51% |
| 47, 190 | admissions +16%, 34,033 to 39,505, +5,472, 108 a day, 35 per death | -> +16.08%; 108.2; 34.96 |
| 53, 71, 191, 786 | crude 152.3 to 153.8 | 152.34, 153.80 |
| 192 | age-standardised 150.4 to 153.8, +2.2% | DATA_CHECKS.md:61-71 (standard = 2021 ERP structure, so 2021 equals crude by construction; not stated in book) |
| 193 | 93.1% of rise from population growth | (34,033 x 1.14975 - 34,033) / 5,472 = 93.14% |
| 194 | cyclists +51.4, car drivers +21.7, motorcyclists +17.4, car passengers -7.4, pedestrians -15.3 | `ch2` sums 2011 to 2021: +51.42, +21.73, +17.42, -7.38, -15.25 |
| 195 | 74.7% cyclists + motorcyclists | (2,772 + 1,318) / 5,472 = 74.74% (denominator = all road users' rise, including other users; DATA_CHECKS.md prints 74.8%) |
| 196 | deaths per 1,000: ped 22, car driver 6, cyclist 2, ped 75+ 61, all 75+ 28 | `severity.csv`: 21.8, 5.8, 1.9, 61.3, 28.1 |
| 197 | April 2020 2,357, -32%, 1,131 fewer, lowest of 132 months | `ch4_monthly.csv`: 2,357; -32.4%; 3,488-2,357 = 1,131; minimum |
| 198 | First Nations 1,167 to 2,220 (+90%); non-Indigenous 31,997 to 36,755 (+15%) | `ch5_first_nations_trend.csv`: +90.2%, +14.9% |
| 73, 195, 789 | 26.4% of deaths in hospital (pedestrians), 7.3% of admissions | 538 / 2,041 = 26.36%; 24,633 / 335,454 = 7.34% (2011-19) |
| 195, 209 | 13.1% of bed days, 6.5% of admissions (2016-21) | 13.09%; 6.49% |
| 209 | cyclists 19.0 / 11.2 / 5.6; car drivers 33.6 / 30.4 / 31.6 | 19.02 / 11.16 / 5.59; 33.62 / 30.43 / 31.55 |
| 74, 215, 786 | cyclists 65-74 +138%, 75+ +142%; per person +78%, +92% (3-year averages) | 138.1, 141.9; unrounded 78.48, 91.74 |
| 213 | motorcyclists +64% and +62%; car drivers 0-7 +215% hatched | 63.9, 62.1; 214.8, low_count TRUE |
| 72, 197, 788 | April 2020 -32%; cyclists +16% (only main road user to rise) | 15.9%; car driver -42.9, passenger -52.7, motorcyclist -37.5, pedestrian -59.8 |
| 198, 205 | cyclists above 2015-19 range April to December 2020 | 9 of 9 months |
| 205 | 2019 peak 39,866; rate peak 161.1 in 2016; 2020 37,966 and 148.0 | `ch1_trend.csv` |
| 213 | 2015-19 range April 3,166 to 3,488; above range Sep, Nov, Dec 2020; 2021 above Jan, Mar, May and below Aug, Oct | `ch4_monthly.csv` |
| 75 | First Nations rate 144.8 to 225.7; non-Indigenous 148.6 to 148.8; "about 145 to 226 vs 149 to 149"; +56%; 1.5x | `ch5_first_nations_trend.csv`: 55.9%; 225.7/148.8 = 1.52 |
| 103, 120 | Aboriginal and Torres Strait Islander population 806,090 / 898,515 / 983,709 | `abs_first_nations_population.csv`, trend csv |
| 120 item 5 | First Nations + non-Indigenous short of national by 869 (2011) and 530 (2021) | 34,033-33,164; 39,505-38,975 |
| 117 | Vic -13.2% (9,326 to 8,098), NSW -11.1% (11,016 to 9,794) | state workbook recomputed |
| 118, 119 | bed-day change 1 July 2015; Vic from 2012, NSW from June 2017 | data dictionary p.3-4 |
| 119 | deaths in hospital incomplete 2020-21 | `ch1_trend.csv` died: 88 (2020), 0 (2021) |
| 120 | smallest published state and First Nations cell = 5; 14 suppressed half-year cells per group (2016-21) | raw sheets |
| 95 | state file five blocks (state, road user, sex, age, counterparty); First Nations (age, road user, age, remoteness, counterparty) | raw row-1 titles |
| 94 | 117,919 rows x 13 columns; 86,140 Traffic rows | `read_excel(sheet_name="raw")`: 117,919; 86,140 |
| 150 | 112 native nodes: 5 + 10 + 9 + 14 + 26 + 20 + 28; six metanodes; seven CSVs | settings.xml count per metanode folder; `VALIDATION.md` |
| 155 | outputs rows x columns: 11x10, 35x20, 280x13, 169x19, 16x5, 22x6, 22x7 | `pd.read_csv().shape` |
| 166 | seven outputs match, max abs diff 0; 34,033 to 39,505 equals BITRE Table 1 all 11 years; three bugs | `VALIDATION.md`; raw sum by year matches `ch1_trend.csv` |
| 166 | KEY_NUMBERS 90 rows, 11 changed | `KEY_NUMBERS.md` summary |
| 172 | 396 numbers (384 match), 113 numbers (108 match); run 2 December 2026 | `DATA_CHECKS.md:3,11,1438` |
| 198 | outside NSW and Victoria per-person rate +20.6% | `DATA_CHECKS.md:236,1412` |
| 198 | 70-92% of the April fall also in other hospital activity | `DATA_CHECKS.md:11,980` |
| 217 (2.3 challenges 3) | linear trend 7,670 to compound 7,584; 2020 = 748 above trend; Tasmania 54 to 76, +40.7%; Vic +40.5%, +409 | `ch4_monthly.csv` trend_2020 3,560 all road users; cyclist 8,332-7,584 = 748; `ch4_state_cyclists.csv` |
| 250 | 385/385 and 132/132 cells re-derived | `ethics_checks_output.txt`; raw sums reproduced |
| 244 | 60,390 cells of 1-4 (35,507 of 1); 316 single-case deaths; 10,069 tuples of 1 | raw national sheet recomputed |
| 245 | 302 cells of 1-4; 3,754 cells | `ethics_checks_output.txt` totals (6+167+121+8) |
| 253 | `severity.csv` 178 of 280 rows `publish_rate` FALSE; 176 still carry rates; 98 rows with 1-9 deaths | recomputed (178, 176, 98) |
| 253 | `ch4_monthly.csv` 263 counts of 1-9 | 167 + 96 |
| 258 | 25% / 57% / 76%; +55.9%, +37.2%, +14% | `DATA_CHECKS.md:1930-1936` (76% = 75.6%) |
| 786 / 5.5 | remote per-person rise 41% | `DATA_CHECKS.md:1441,1580` |
| 262-265 | AIHW 88% (2011-12), 58% (46-69) ACT, 77% (72-81) major cities | `CITATION_CHECK_CH5.md:34` |
| 267 | accident 0, crash 48 | counted |
| 311 | 30 website files scanned | 30 html/css/js files |
| 302 | 98 node-hits over 2 rules; 88 (index 44, causes 36, solutions 8); color-contrast 10; 0 best-practice in 12 runs; 62 tab stops; no overflow at 375/1280/640 | `audit1.json` per-run sums; A11Y_AUDIT_V3.md §1, §3, §4 |
| 319-320 | 2.89:1 white on #F07167; `--context` 4.28:1 white, 3.92:1 surface, 3.61:1 band | A11Y_AUDIT_V3.md:69-70 |
| 446 | crimson 6.1:1, navy 8.4:1, purple 7.4:1; hairline 1.40/1.46; CIEDE2000 min 14.9 (dark, deutan), light min 19.1 (tritan), Ch2/Ch4 rise-fall above 38 (41.9 / 38.5) | A11Y_AUDIT_V3.md:68-90 |
| 319 | Section 4.1 keeps Iteration-2 audit apart | consistent with A11Y audit |
| 340 (licences) | CC BY (2.0, 2.5, 4.0), CC BY-SA (2.0 twice, 4.0), public domain; six of seven need credit | `img/photos/CREDITS.md` |
| 790 | 61 per 1,000 pedestrians 75+ | 61.3 |
| 1287 (App H) | file paths `processing/knime/*`, `processing/reference`, `processing/research_checks/*.py`, `knime/BeyondTheRoadToll.knwf` and folder, `report/figures/wireframes`, `storyboard` | all exist |
