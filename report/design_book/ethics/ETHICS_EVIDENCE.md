# Ethics evidence: Beyond the Road Toll

Scope: the published site (`website/`), its CSVs, and the BITRE sources in `Datas/`. All paths are relative to the repo root. Checks 1–3 are reproduced by `ethics_checks.py`; its full output is `ethics_checks_output.txt` (referred to below as "output"). Checks 4–6 are greps and file reads, with file:line given for each quote. Nothing in the repo was modified.

---

## E1. Small cells and re-identification

**Finding.** Our site publishes no cell finer than BITRE's own release. Every site cell is a sum of BITRE raw cells (385 of 385 cells in `ch2_age_roaduser.csv` and 132 of 132 monthly cells in `ch4_monthly.csv` re-derive exactly from the raw sheet). The site does publish some small national counts (302 cells of 1–4 over 12 CSVs, all national, with no age × sex × residence cross), and two CSVs break our own stated publication rules (see Residual risk). No cell combines enough attributes to point at a person.

**Evidence.**

*1a. Site CSVs (output, Check 1A).* 23 CSVs published (7 in `website/data/`, 16 in `website/data/research/`). 12 hold observed counts and were tested; 11 hold only rates, percentages or modelled scenario values.

| CSV | count cells | min | cells 1–4 | cells 5–9 | where |
|---|---|---|---|---|---|
| `ch1_trend.csv` | 44 | 0 | 0 | 0 | |
| `ch2_age_roaduser.csv` | 385 | 0 | 6 | 4 | all in 0–7 × Car driver (values 2,4,3,4,3,3; and 5,5,6,9) |
| `ch4_monthly.csv` | 1,859 | 0 | 167 | 96 | only rows Heavy transport passenger (72 / 57), Heavy transport unknown position (95 / 32), Bus occupant (0 / 7). None of these rows is drawn: `js/charts/ch4.js:19` lists only All + 5 main road users. Smallest displayed cell = 106 (Pedestrian, April 2020) |
| `ch4_state_cyclists.csv` | 32 | 41 | 0 | 0 | |
| `ch5_first_nations_profile.csv` | 44 | 32 | 0 | 0 | smallest: First Nations bus occupant, 2016–21 pooled = 32 |
| `ch5_first_nations_trend.csv` | 44 | 1,167 | 0 | 0 | |
| `severity.csv` | 1,120 | 0 | 121 | 62 | views `age` (32 / 12), `counterparty` (78 / 36), `remoteness` (11 / 14). Cells are 2011–19 national totals by road user × age band; e.g. Bus occupant 17–25: 1 death in hospital in nine years |
| `research/*` (6 with counts) | 247 | 21 | 8 | 0 | the eight "1–4" are year-on-year changes in `c2_shift_road_user.csv` (a difference, not a cell) |

Total tested: 3,754 count cells; 302 are 1–4 and 162 are 5–9. None sits in a table that also carries sex, remoteness or month together with age.

*Derived columns that leak a small count.*
- `ch2_age_roaduser.csv`: the one low-count cell (0–7 Car driver, average 2 → 6.7 a year) carries `pct_change_3yr` = 233.3 and `rate_change_3yr` = 214.8. The chart hatches it (`js/charts/ch2.js:176-178`) and the legend says "hatched grey = under 30 cases a year" (`js/charts/ch2.js:278`).
- `severity.csv`: 178 of 280 rows have `publish_rate` = FALSE. The charts honour the flag (`js/charts/ch3.js:122-123`, `NP` text at line 15 and 353), but 176 of those 178 rows still hold `died_per_1000` and `ci_low/ci_high` in the file anyone can download. 98 rows have 1–9 deaths in hospital. Example: Heavy transport driver 75+: 28 cases, 1 death, 35.7 per 1,000, interval shown in the CSV.

*1b. BITRE national raw sheet (output, Check 1B).* 117,919 rows; 86,140 traffic rows. Zero "n.p." cells: BITRE does not suppress the national file. Of 81,562 non-blank traffic cells: 35,507 equal 1 (43.5%), 24,883 are 2–4, 10,298 are 5–9. That is 60,390 cells of 1–4 in BITRE's own release. Cells where the one case died in hospital: 316. Finest tuple year × month × remoteness × age × sex × road user: 10,069 tuples total exactly 1 and 10,394 total 2–4. Example BITRE rows with count 1 (Remote, 75+, Male, Car driver, April 2011) are in BITRE's release and not on our site.

*1c. BITRE state and First Nations files (output, Check 1C).* BITRE does suppress here: smallest published cell is 5 in both files and no published cell is 1–4. "n.p." counts: state `raw` 265 (road-user block 185, age block 80); First Nations `raw` 70 (road-user block 62, age blocks 4 + 4). Summary tables: state T2 98, T4 58; First Nations T2 46, T3 4. The apparent rule is "suppress counts below 5"; BITRE does not state it. Our pooled 2016–21 First Nations table is coarser than BITRE's half-year cells; its smallest cell is 32 (output). 8 rows carry `np_cells` > 0 (e.g. First Nations bus occupant: 7 half-years suppressed, 32 pooled).

*1d. Data dictionary (`Datas/hospitalised-injury-data-dictionary-september-2023.pdf`, 6 pages).* A line-by-line search for confidentiality, suppression, n.p., de-identification, rounding, privacy and release rules finds nothing. The only related lines are: p.1 "National hospital separations data were sourced from the Australian Institute of Health and Welfare (AIHW) National Hospital Morbidity Database"; p.4 "Data is subject to revision. Refer also www.infrastructure.gov.au/disclaimers". "n.p." is not defined in the dictionary. Unit and geography statements useful for the ethics argument: p.1 a "separation" is "an episode of care for an admitted patient"; p.1 criteria exist "to minimise the impact of double counting where a person experienced multiple episodes of care"; p.3 "remoteness area refers to the location of the usual residence of the patient". So the unit is a hospitalisation, not a person, and geography is residence, not crash site.

**Verdict.** No harm from the data. Nothing we publish is finer than, or absent from, BITRE's public release, and BITRE's own national file (counts of 1 with month, remoteness, age, sex and road user) is far more granular than anything on the site. A person could not be singled out from our files: the finest cross on the site is national × year × road user × age band, and the smallest displayed value is 106 outside the hatched cell. Residual risk is low and is about consistency, not exposure:
1. `severity.csv` carries rates for rows our own rule withholds from the charts (rule stated in the Design Book: rates only with at least 100 cases and 10 deaths).
2. `ch4_monthly.csv` carries 13 unused road-user rows with 263 counts of 1–9.
3. The dictionary gives no suppression rule, so we cannot cite BITRE for one. We can cite only the observed behaviour (nothing below 5 in the state and First Nations files).

**Recommended mitigation.**
- Site fix (optional, small): blank `died_per_1000`, `ci_low`, `ci_high`, `avg_stay` in `severity.csv` where `publish_rate`/`publish_stay` is FALSE; drop the 7 unused road-user rows (all but All + 5 main) and the unused `counterparty`/`remoteness` view rows if no chart reads them (`js/charts/ch3.js` header: "view = age only").
- Design Book: state the three-part argument (public source finer than ours; our cells are sums; no person-level cross). State the unit and residence caveats. Quote dictionary p.1 and p.3. Say that the dictionary does not describe suppression, so we report BITRE's observed behaviour (state and First Nations minimum published cell 5; 265 + 70 n.p. cells in the raw sheets). Report our own rules (rates at ≥100 cases and ≥10 deaths; hatching below 30 a year) and that the CSV currently does not enforce the first one.

---

## E2. Reader privacy

**Finding.** The site sets no cookies, loads no analytics or tracking, has no form that sends data, no iframe or embed, and makes no cross-origin `fetch`. One third-party request exists: Google Fonts on `index.html`, `causes.html` and `solutions.html`. The only stored value is the theme choice in `localStorage`.

**Evidence (output, Check 2; 30 website files scanned plus the D3 vendor file).**

| Item | Result | file:line |
|---|---|---|
| External URL in HTML/CSS/JS | only Google Fonts links plus SVG namespace strings and `data:` icons | `index.html:9-11`, `causes.html:9-11`, `solutions.html:9-11`, `preview.html:9-11` (fonts); `js/charts/ch1.js:10`, `js/shell.js:172` (`http://www.w3.org/2000/svg`, a string, not a request) |
| Analytics, tags, pixels, beacons | 0 hits | none |
| `document.cookie` | 0 hits | none |
| `localStorage` / `sessionStorage` | `localStorage` key `btrt-theme`, values `light` or `dark` only | `js/shell.js:54` (key), `:62` read, `:82` write; `preview.html:124,132,151` |
| Form, input, textarea | 0. Four `<select>` elements for chart filters, no `<form>`, no submit, no network call | `js/charts/ch3.js:205`, `js/pages/causes.js:288`, `js/pages/solutions.js:478,483` |
| fetch / XHR / WebSocket | 3 `fetch()` calls, all relative same-origin CSV paths | `js/common.js:71`, `js/pages/causes.js:22`, `js/pages/solutions.js:23` |
| iframe, embed, object, mailto | 0 | none |
| Outbound `<a href>` to other sites | 0 | none |
| Remote `@import` or `url(http…)` in CSS | 0 | none |
| `vendor/d3.min.js` | 6 URLs in source, all namespace strings or the licence comment (`https://d3js.org`); no network call | `js/vendor/d3.min.js` |

What leaves the reader's browser: on `index.html`, `causes.html` and `solutions.html`, the browser requests the stylesheet from `fonts.googleapis.com` and the font files from `fonts.gstatic.com` (`index.html:9-11`). That request discloses the reader's IP address, user-agent string, language and the referring page to Google. Nothing else is sent anywhere; the CSVs, D3, images and scripts come from the site's own server. `preview.html` (a design prototype that loads a different font pair and is not linked from any live page) makes the same request. The website README states "no CDN at runtime" (`website/README.md:3`), which the font links contradict. The Design Book already says that fonts load from Google Fonts with system-font fallbacks (`report/design_book/DESIGN_BOOK_DRAFT.md`, "Security, privacy and ethics" paragraph in 2.1).

**Verdict.** Residual risk, low. No identifier is created or stored by us. Google receives a routine font request (IP and user agent). Mitigation exists in the form of a system-font fallback but not a removal of the call.

**Recommended mitigation.**
- Site fix: self-host the two font families (`Newsreader`, `Public Sans`) in `website/fonts/` and delete the `preconnect` and `<link>` lines in the three live pages; update the README claim. This removes the only third-party request.
- Design Book: say exactly what Google receives (IP, user agent, referrer) and that it is the one third-party request; say the theme preference is stored locally, is never transmitted, and holds one of two values; say there is no consent banner because no cookies or tracking are used. If the fonts stay, describe it as a known trade-off.

---

## E3. Photos and illustrations

**Finding.** Seven photographs are used (six in `index.html`, one in `solutions.html`). None is a close-up of an identifiable person or of a crash or injury. Attribution is required for six of seven licences and is shown nowhere on the site; the credits live only in `website/img/photos/CREDITS.md`, which no HTML page links.

**Evidence.** Licence and source from `website/img/photos/CREDITS.md:5-11`; use from `website/*.html`; faces from viewing each file; EXIF from the script (output, Check 3).

| Photo | Used at | Source / licence (CREDITS.md) | Credit on site | People visible |
|---|---|---|---|---|
| `hero-street.jpg` | `index.html:100` | Wikimedia Commons, Swanston Street Melbourne; CC BY-SA 2.0 | none | About 9 pedestrians, a cyclist in a helmet and a tram driver, seen at street distance in a public place. Faces of a group at right (about 25–30 px) are visible but small. Tram route and number legible. Not close-up. EXIF Artist "Philip Mallis", Copyright "All rights reserved" (embedded by the original uploader; licence on Commons says CC BY-SA 2.0) |
| `ch1-hospital.jpg` | `index.html:148` | Commons, physiotherapy leg exercise; CC BY 2.0 | none | Therapist's face cropped out; patient's face not in frame; one woman blurred far background. Shorts show "70". Not identifiable. Not a crash patient: stock physiotherapy, captioned as "non-fatal trauma" (`index.html:149`) |
| `ch2-cyclist.jpg` | `index.html:197` | Commons, Capital City Trail, Melbourne; CC BY 2.5 | none | Three riders from behind or in helmets, faces not readable. Small riders far back |
| `ch3-pedestrian.jpg` | `index.html:246` | Commons, Brisbane Airport crossing; CC BY-SA 4.0 | none | White car; driver is a blurred silhouette behind glass; one tiny walker far back. No legible plate |
| `ch4-lockdown.jpg` | `index.html:295` | Commons, Thornbury; CC BY-SA 2.0 | none | None. Shopfront sign "The Sovereign", parked car |
| `ch5-outback.jpg` | `index.html:345` | Commons, Great Central Road, WA; public domain | not required | None. One distant 4WD |
| `solutions-street.jpg` | `solutions.html:124` | Commons, Campbell Road shared path; CC BY 4.0 | none | None. A truck far back. EXIF Artist "Luke Stewart" |

- No photo contains a GPS block (script output); 5 of 7 have no EXIF at all.
- Photographs of crashes, injuries, vehicles with damage, or hospital patients with visible injury: none.
- Illustrations: `website/img/illustrations/*.svg` are unDraw (licence "free, no attribution", `website/img/illustrations/CREDITS.md:11-12`). 0 occurrences in `index.html`, `causes.html` and `solutions.html`; only the unlinked `preview.html` uses them. Not part of the published site.
- Two caption claims go beyond the photo: `index.html:198` ("Uneven edges, gravel and bollards trigger nearly half of older-rider hospitalisations") sits under a photograph of a clear path, and states a mechanism the data cannot show (see E4). `index.html:149` puts a physiotherapy photo under "non-fatal trauma".

**Verdict.** No harm to people depicted (small, public-place, no close-ups of identifiable faces; `hero-street.jpg` is the only one with recognisable faces, at street distance). Residual risk is licence compliance, not harm: CC BY and CC BY-SA require a visible credit, which is missing for six photographs. The hero's embedded "All rights reserved" EXIF is inconsistent with the stated Commons licence and should be confirmed on the Commons page.

**Recommended mitigation.**
- Site fix: add a "Photo credits" line or section in the footer of `index.html` and `solutions.html` (author, title, licence with link) for the six photos; link `CREDITS.md` or its content. Consider swapping `hero-street.jpg` for an image with no recognisable faces, or crop. Put "Illustrative photograph" in the captions of `ch1-hospital.jpg` and `ch2-cyclist.jpg`. Re-check the licence of `hero-street.jpg` on its Commons page.
- Design Book: list each photo, source, licence and finding (no close-up faces, no crash imagery, no GPS metadata); say the credit gap exists today if it is not fixed before submission; say photos are illustrative and not of crash victims.

---

## E4. Language and framing audit

**Finding.** The published copy avoids "accident" (0 occurrences in HTML and JS strings; "crash" appears 48 times), avoids blame words and ageist terms, and says in Ch5 that "These hospital records describe outcomes, not blame" (`index.html:342`). Residual risks are overclaiming sentences that the data cannot support, and a few framing choices in Ch5.

**Evidence** (grep over `index.html`, `causes.html`, `solutions.html`, `js/**/*.js`).

*Terms.*
| Term | Count | Notes |
|---|---|---|
| accident / accidents | 0 | BITRE's own files and the brief use "accident" (e.g. "Non-collision transport accident"); the dictionary does too (p.2, p.5: "Road vehicle traffic accidents"). We say "crash" |
| careless, reckless, fault, irresponsible, blame (as accusation), negligent, speeding, drink, distracted | 0 | only "blame" is in the disclaimer `index.html:342` |
| "risky behaviour" / "behaviour" | 0 | no behavioural explanation offered for any group |
| elderly, the aged, frail, senior | 0 | "older" used (`index.html:179,193,194,228`, `solutions.html:262,306,324`); one use of "aged care" as a place (`js/pages/solutions.js:56`) |
| victim | 0 | people described as "riders", "walkers", "patients", "Australians" |
| "older bones fracture far more easily" | 1 | `index.html:228` physiological claim without source |
| ageism rebuttal | 1 | `solutions.html:382`: "Older people should stay off the road: Not supported and not fair." |
| graphic or distressing content | none | no injury images; no gore; one euphemism: pedestrians aged 75+ "do not make it home" (`index.html:277`) |
| content note | none | no note about deaths and injury |

*Chapter 5 terms and framing.*
| Item | Evidence |
|---|---|
| Terms used | "First Nations" 60 times, "Indigenous" 32 (almost all in "non-Indigenous", BITRE's comparator term), "Aboriginal" 7 (in organisation names and programme titles on the Solutions page, e.g. `js/pages/solutions.js:128,164`), "ATSI" 0. "First Nations people" is BITRE's label |
| Deficit terms | kicker "Who Is Left Behind" (`index.html:338`) and nav label "Left Behind" (`index.html:129`); "the widest gap in the eleven-year record opens up" (`index.html:340`); closing "Unprotected Australians carry the rest" (`index.html:388`); "problem" 0, "disadvantaged" 0, "gap" in the sense of difference 2 (`index.html:268,340`) |
| Cause attributed to | structure and geography, not behaviour: "Human geography shapes much of that disparity" (`index.html:377`), "Documented barriers to obtaining a driver licence … point to structural gaps hospital records alone cannot solve" (`index.html:382`), "structural barriers" (`index.html:392`); Solutions page proposes community-controlled delivery (`js/pages/solutions.js:128,164`) |
| Identification caveat shown | yes, on the chapter: "Recorded rates vary with Census population denominators and how completely hospitals record Indigenous status; records with status not stated are excluded. These hospital records describe outcomes, not blame." (`index.html:342`). Chart subtitle says "recorded". Sensitivity of the 2011 ratio to the denominator (0.97 vs 1.18) is on `causes.html:265`, not on the index page |
| Suppression note | "Suppressed (n.p.) cells excluded" (`index.html:372`, tooltip `js/charts/ch5.js:481`) |

*Claims the data cannot support (the data are counts of hospitalisations by residence; they carry no cause, speed, policy or exposure field).*
| # | Claim | file:line | Problem | What the repo says |
|---|---|---|---|---|
| 1 | "Safer cars solved half the road toll. Unprotected Australians carry the rest." | `index.html:388` | No figure on the page gives "half" (the page reports deaths −11.5%, `index.html:144`); causal attribution to cars; the body lists seatbelts, cabins, enforcement and trauma care | `report/design_book/GAPS.md` item 8 |
| 2 | "policies that cut deaths — seatbelts, stronger cabins and trauma care — left the vast non-fatal bulk untouched" | `index.html:179` | Untested causal claim about policies; the data have no policy variable | `GAPS.md` item 8 |
| 3 | "57–76% of the decade's count rise remains real" | `index.html:377` | `report/research/DATA_CHECKS.md:1934` gives a floor: "Stacking the extreme cases … still leaves 263 admissions (25%) unexplained … a floor, not an estimate", and `DATA_CHECKS.md:1936` puts the likely per-person rise at +30% to +40%. The site omits 25%. `REPORT.md:307` says "real in direction and overstated in size" | `GAPS.md` item 8 |
| 4 | Headline "rose from level in 2011 to 1.5× the rate by 2021" and "climbed 56%" | `index.html:336-341`, panel `index.html:358-360` | 56% is the back-cast-denominator figure; `website/data/research/c5x_bound_perperson.csv` gives 55.9% headline and 37.2% after the identification correction; the 2011 "level" ratio is 0.97 with the back-cast denominator and 1.18 with the Census-based one (`causes.html:265`). A single headline number for one community, with the range only on another page | The team notes (per `GAPS.md`) note the headline differs from the approved one |
| 5 | "long trips on high-speed rural roads raise crash risk" and caption "Long distances, unsealed shoulders and high-speed rural roads drive remote trauma risk" | `index.html:377`, `index.html:346` | Records carry residence, not crash site, road type or speed. No citation on the page | none |
| 6 | Caption "Uneven edges, gravel and bollards trigger nearly half of older-rider hospitalisations" | `index.html:198` | The 44% is the share of older-cyclist admissions with counterparty "non-collision" (`index.html:229`); the data do not identify gravel or bollards as the cause | none |
| 7 | "fatality risk climbs from roughly 5% at 30 km/h to 13% at 40 km/h and 29% at 50 km/h", and caption `index.html:247` | `index.html:277,247` | Outside literature, no visible citation on the page (the chapter footer cites only BITRE, `index.html:273`). The source is recorded in `report/research/ch3_pedestrian_severity.md:38` | `GAPS.md` item 8 |
| 8 | "(before rising again to 1,314 in 2025)" | `index.html:144` | Outside the 2011–21 data, no citation on the page. It appears in `report/research/SOLUTIONS.md:26` | none |
| 9 | "108 Australians a day … admitted" (`index.html:113,144`); Ch1 chart "One square is one person" and "1 person admitted" (`index.html:169`, `js/charts/ch1.js:319,329`) | | The unit is a hospitalisation. One person admitted twice counts twice (dictionary p.1: criteria "to minimise" double counting, not remove it). The site never states this | `DESIGN_BOOK_DRAFT.md` 2.1 does |
| 10 | Pedestrians "1 in 4 of those who die in hospital" | `index.html:241` heading | Correct as stated ("in hospital"); `index.html:278` adds the scene-of-crash caveat. No issue | |

**Verdict.** No accident or blame language, no ageist or deficit-labelling terms beyond "Left Behind" and "gap", and a visible no-blame statement in Ch5. Residual risks: (a) items 1–4 are overclaims; the Ch5 items matter most because a single stark number about a named community can be read as a verdict on that community; (b) the unit (hospitalisation, not person) and residence-based geography are not stated on the site; (c) no content note, though the content is mild and non-graphic.

**Recommended mitigation.**
- Site fix: reword items 1–2 as description ("Deaths fell; injuries did not"); add "the 25% floor" and the +30–56% range to Ch5 (or link `causes.html#c4` from the Ch5 caveat); change "remains real" to "remains after these corrections"; replace the kicker "Who Is Left Behind" and nav "Left Behind" with a neutral label (for example "Who carries the burden") and say "difference" where "gap" is used; add visible citations or "(literature)" to items 7–8; change "people" to "admissions" in `index.html:113,144,169`; add one line, "These are hospital admissions, not people; records are by home address, not crash location"; add a one-line content note.
- Design Book: report the terms audit (0 "accident", 0 blame words, 0 ageist terms), quote `index.html:342` and `solutions.html:382`, and list items 1–9 as known limitations tagged `[[SITE FIX]]` if the site is not changed. State that BITRE's own category names contain "accident", and that we use "crash" except when quoting a category.

---

## E5. Graphical integrity

**Finding.** Bar-type axes start at zero, indexed lines are labelled, counts and rates are switchable where population differs, the Ch1 counting breaks are marked, low counts are hatched or withheld, and Ch3 shows 95% intervals. Gaps: counting breaks are marked only on Ch1 (and noted in the Ch5 index subtitle); Ch5 rates show no uncertainty; Ch2's 3-year comparison spans both breaks without a note.

**Evidence** (chart code in `website/js/charts/`).

| Chart | Type | Axis start | Index / rate / count labelling | Breaks | Low or suppressed cells | Per-person view | Uncertainty |
|---|---|---|---|---|---|---|---|
| Ch1 A | indexed lines | y 70–120 (`ch1.js:157`), a line chart with the 100 baseline drawn (`ch1.js:180`); axis title "Index, 2011 = 100" (`ch1.js:187`) | subtitle "Indexed lines, 2011 = 100 · … rates per 100,000 people (population is 100 by definition)" (`ch1.js:55-57`); toggle "Counts" / "Per 100,000" (`ch1.js:42,98`) | Vic 2012 and NSW 2017 bands (`ch1.js:169-170`); `index.html:175` explains | none needed (national totals) | yes | none |
| Ch1 B | unit chart (squares) | n/a | "One square is one person" (`ch1.js:319`); this is one hospitalisation (E4 item 9) | n/a | n/a | n/a | n/a |
| Ch2 A | heatmap, road user × age | colour scale capped at −50% / +100% and the cap is stated: "Colour stops at −50% / +100%" (`ch2.js:25`, legend `ch2.js:277`); no bars | toggle "Counts" / "Per person" (`ch2.js:97`); text "per person" vs "in admissions" (`ch2.js:113,143`) | none marked, though 2011–13 vs 2019–21 spans both breaks; the effect is a bias towards smaller changes (DATA_CHECKS: "+2.2% is probably a floor", line 116) | 1 low-count cell hatched, legend "under 30 cases a year" (`ch2.js:155-178,278`), tooltip "few cases" (`ch2.js:143`) | yes | none |
| Ch2 B | yearly line | y from 0: `y.domain([0, …])` (`ch2.js:353`), zero line (`ch2.js:361`) | "per 100,000" in per-person mode (`ch2.js:367`) | none | | yes | none |
| Ch3 A | paired bars (share of admissions vs deaths) | x from 0 (`ch3.js:244`), zero baseline (`ch3.js:261`) | shares, labelled "Share of admissions, 2011–19" (`ch3.js:20`) | n/a (uses 2011–19 only; the page says 2020–21 deaths are incomplete, `index.html:273`) | rows without enough cases are not drawn: "not published (too few cases)" (`ch3.js:15,353`; `ch3.js:122-123`) | shares (not population-based; population differences do not apply) | 95% Wilson interval on rates (`index.html:273`) |
| Ch3 B | dot plot, deaths in hospital per 1,000 admitted, by age | x from 0 (`ch3.js:375`) | "per 1,000 (95% interval …)" (`ch3.js:355`) | | withheld below threshold (`ch3.js:122-123`); 8 of the 49 age-view rows for All + 5 main users are withheld | per-admission, not per-person | whiskers (`ch3.js:420,432`) |
| Ch4 A | monthly lines | y from 0: `y.domain([0, maxv])` (`ch4.js:276`), zero line (`ch4.js:286`) | "Monthly admissions … 2015–19 range" (`ch4.js:140`) | NSW 2017 break falls inside the 2015–19 comparison band and is not marked | smallest displayed cell 106 (script): no hatching needed | national single population: counts are appropriate | min–max band shown (`index.html:322`) |
| Ch4 B | diverging bars, % change | zero line at 0% (`ch4.js:387`); bars from zero | "Change in admissions … 2020 vs 2019" (`ch4.js:466`) | | | n/a | none (ranges of 2015–19 shown in A); small-n for rare road users not shown |
| Ch5 A | two lines | rate view y 0–250 (`ch5.js:313`); index view y 80–220 (`ch5.js:313`), baseline at 100 (`ch5.js:322`) | "Hospitalisations per 100,000 people" (`ch5.js:331`); "index (2011 = 100)" (`ch5.js:207,331`); subtitle says estimates "exist for 2011, 2016 and 2021 only" (`ch5.js:165-166`) | index subtitle: "Vic (2012) and NSW (2017) counting changes lower later counts" (`ch5.js:169`) | | yes (rate is the default; index is counts) | no interval on the main page; 95% intervals and 0.97 vs 1.18 are on `causes.html:265` |
| Ch5 B | paired horizontal bars, within-group shares | x from 0 (`ch5.js:499`), zero line (`ch5.js:502`) | "Share of each group's hospitalisations … published cells only (n.p. suppressed cells excluded)" (`ch5.js:178`); tooltip lists the suppressed counts (`ch5.js:481`) | | n.p. excluded and disclosed (8 table rows with suppressed half-years) | shares within group | none |

Other checks. Dual axes: none. Truncated bar axis: none. 3-D or area-size distortion: none (squares of equal size in Ch1 B). Text alternatives: each chart has `role="img"` and an `aria-label`; the "Show the numbers" tables were removed in v3 (`report/design_book/GAPS.md` item 2), which is an accessibility gap, not an integrity one.

**Verdict.** No misleading axis found; the encodings are labelled and the main caveats are in view. Residual risks: (1) counting breaks are not marked in Ch2 and Ch4 although both compare periods that straddle them; (2) the Ch5 headline rate shows no uncertainty on the page where it first appears.

**Recommended mitigation.**
- Site fix: add the same "Vic 2012 / NSW 2017 counting changes lower later counts" note to the Ch2 and Ch4 subtitles or footers (Ch5 already has it in index view); show the 95% interval or the denominator range on Ch5 A or link to the check.
- Design Book: tabulate the axis, labelling and caveat checks above, state which charts mark counting breaks, and cite `ch2.js:155-178` and `ch3.js:122-123` as the low-count rules.

---

## E6. Population-size awareness (brief requirement)

**Finding.** The site tells the reader, in the Ch1 text and through toggles on Ch1, Ch2 and Ch5, that raw counts differ from per-person rates. It does not say in one plain sentence that raw counts across places or groups of different size cannot be compared. The brief asks that the narrative show awareness of this limit.

**Evidence.**
- `index.html:145`: "Switch Chart A to *Per 100,000* to see what sits behind the raw climb: adjusted for population, the national injury rate sat stubbornly flat, edging from 152.3 to 153.8 per 100,000 residents."
- `index.html:179`: "population growth (+15%) accounts for 93% of the raw count increase".
- `index.html:194`: "An ageing population explains only part of that jump. Switch Chart A to *Per person* and cycling admission rates still climbed 78% at ages 65–74 and 92% at 75+".
- `js/charts/ch2.js:259`, `:285`: "% change in admissions per 100,000 people of that age" in per-person mode.
- `index.html:340-341`, `:360`: Ch5 presents per-100,000 rates by default, "recorded per-person rate", and the panel title "1.5 times the rate for everyone else".
- `index.html:228`: "no national survey tracks kilometres ridden … the records cannot say whether individual trips grew riskier or simply more common" (exposure limit).
- `causes.html:178-179`: state admissions per 100,000 residents by state of residence, not raw counts.
- Not found anywhere on the site: a sentence of the form "raw counts cannot be compared between the Northern Territory and Victoria". The state chart (`causes.html:178`) is per-person, so no raw cross-state comparison is made.

**Verdict.** Awareness is shown by practice (rates by default in Ch2, Ch5, state comparisons; population as a line in Ch1). The explicit sentence is missing from the index page.

**Recommended mitigation.**
- Site fix: add one sentence to the Ch1 note or a short "How to read the numbers" line near the top: "Counts depend on population size, so we compare rates per 100,000 wherever a population figure exists." Add "Counts are hospitalisations, by home address."
- Design Book: quote the six lines above and show the rule used: every cross-group comparison on the index page is per 100,000 except Ch3 (shares of admissions and deaths) and Ch4 (one national population, month against month).

---

## Summary table

| Risk | Who could be harmed | Evidence | Verdict | Mitigation |
|---|---|---|---|---|
| Re-identification from small cells | people hospitalised, especially in small groups (remote, young, old) | 302 national cells of 1–4 across 12 CSVs, none crossed with sex, residence or month and age; every cell is a sum of BITRE raw cells (385 + 132 verified); BITRE's own national file has 60,390 cells of 1–4 with month × remoteness × age × sex; state and First Nations files suppress below 5 (265 + 70 n.p.) | No harm; low residual | Site: blank withheld rates in `severity.csv`, drop unused rows. Book: public-source argument, unit and residence caveat, dictionary p.1, p.3 quotes |
| Our CSV breaks our own publication rule | none directly; credibility | `severity.csv`: 176 of 178 withheld rows still carry rates and intervals | Low residual | Site: blank them. Book: say the chart rule is enforced in code, not in the file |
| Third-party request (Google Fonts) | readers (IP, user agent to Google) | `index.html:9-11`, `causes.html:9-11`, `solutions.html:9-11` | Low residual | Site: self-host fonts. Book: state what Google receives |
| Cookies, tracking, forms | readers | 0 hits for analytics, cookies, forms, iframes, remote fetch; one local `btrt-theme` key (`js/shell.js:54`) | No harm | Book: state it |
| Missing photo credits | photographers (licence breach) | 6 of 7 photos need attribution; 0 credits on site; `CREDITS.md` unlinked | Compliance risk | Site: add credits. Book: list sources and licences |
| Identifiable people in photos | pedestrians in `hero-street.jpg` | about 9 small figures in a public street; no close-ups; EXIF "All rights reserved" | Low residual | Site: crop or replace; verify the Commons licence |
| Stock photos read as crash victims | injured people | `ch1-hospital.jpg` (physiotherapy) under "non-fatal trauma" (`index.html:149`) | Low residual | Site: caption "illustrative" |
| Overclaim about First Nations rise | First Nations people (stigma from one stark number) | `index.html:377` "57–76% … real" omits 25% floor (`DATA_CHECKS.md:1934`); headline 1.5× / 56% vs 37% after identification correction (`c5x_bound_perperson.csv`); 2011 ratio 0.97 vs 1.18 (`causes.html:265`) | Residual risk | Site: show the range and the floor on the Ch5 page; neutral kicker. Book: report the bounds |
| Deficit framing in Ch5 | First Nations people | "Who Is Left Behind" (`index.html:338`), "widest gap" (`index.html:340`); counter: structural framing and "outcomes, not blame" (`index.html:342`, `:377`, `:382`) | Low residual | Site: neutral kicker and "difference". Book: quote the counter-evidence |
| Causal claims data cannot support | all readers; policy debate | `index.html:179,388,346,198`; cars/policy claims tagged in `GAPS.md` item 8 | Residual | Site: reword as description. Book: tag `[[SITE FIX]]` |
| Uncited outside facts | readers | speed-risk figures `index.html:247,277`; "1,314 in 2025" `index.html:144` | Residual | Site: add citations. Book: cite sources from `ch3_pedestrian_severity.md`, `SOLUTIONS.md` |
| Unit misread (admissions as people) | readers; people admitted more than once | "108 Australians a day", "one square is one person" (`index.html:113,144,169`) | Residual | Site: say "admissions". Book: state unit (dictionary p.1) |
| Accident or blame language | people injured; victims blamed | 0 "accident", 0 blame terms, 0 ageist terms; 48 "crash" | No harm | Book: report the audit |
| Distressing content | readers with lived experience | no injury or crash imagery; euphemism "do not make it home" (`index.html:277`); no content note | Low residual | Site: one-line content note |
| Counts read as risk or as rates | readers | toggles on Ch1, Ch2, Ch5 and rates by default; no single sentence | Low residual | Site: add the sentence. Book: quote lines in E6 |
| Counting breaks not marked in Ch2/Ch4 | readers (trend misread) | marked Ch1 only (`ch1.js:169-170`) and in the Ch5 index subtitle (`ch5.js:169`) | Low residual | Site: add the note |
