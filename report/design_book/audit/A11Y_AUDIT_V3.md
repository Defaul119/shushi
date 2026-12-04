# Accessibility re-audit V3: "Beyond the Road Toll" (post 1 Dec "newspaper" redesign)

Audited 4 Dec 2026, read-only. Local server on :8765, Chrome headless (puppeteer-core), axe-core (npm latest). Pages: index.html, causes.html, solutions.html. Widths 375 and 1280, themes light and dark (theme set via localStorage `btrt-theme`; `data-theme` confirmed on each run). No repo files were changed. Raw outputs sit beside this file.

## Summary

| # | Check | Result | Pass/Fail | Evidence |
|---|---|---|---|---|
| 1 | axe WCAG 2.0/2.1/2.2 A+AA, 12 runs | 72 node-hits over 12 runs, 3 distinct rules: label-content-name-mismatch (3 pages), color-contrast (solutions, dark only) | FAIL | axe/*.json, audit1.json |
| 1b | axe best-practice, 12 runs | 0 violations in all 12 runs | PASS | axe/*.json |
| 2 | Console errors / failed requests | 0 errors, 0 warnings, 0 failed or 4xx requests in all 12 loads (Google Fonts loaded) | PASS | audit1.json |
| 3 | Horizontal overflow 375 / 1280 / 640 (=200% zoom) | scrollWidth == viewport on all 9 combos; 0 offending elements | PASS | audit2.json |
| 4 | Keyboard (index @1280) | 62 stops in one cycle, no trap, skip link works, Esc closes tooltip, every control operable; 1 minor gap (see 4) | PASS | audit2.json, audit3.json |
| 5 | Contrast | All text tokens >=4.5 on every surface except `--context` (4.28 on white; but it is never used as text). All chart graphics >=3:1. 1 real fail: white on `--rise` pin badge in dark theme (2.89) | FAIL (1 element) | contrast_cvd.json |
| 6 | Colour-vision | Min pairwise dE2000 = 14.9 (dark, ch1 fall vs context, deutan); all series also differ by dash/direct label/fill style | PASS | contrast_cvd.json |
| 7 | Text alternatives / structure | No data table or text equivalent of chart data in DOM; charts have group + aria-label summaries and keyboard-readable per-mark labels; all 4 `<img>` have alt; lang=en-AU; no heading skips; landmarks OK | PARTIAL | audit2.json, audit5.txt |
| 7b | Target size (2.5.8) | 0 controls <24px except 3 inline text links (exempt); 16/49 (index) controls are <44px | PASS (AA) | audit2.json |
| 8 | prefers-reduced-motion | Respected in CSS (global kill-switch in base.css) and JS (`Viz.reducedMotion()`, `Viz.dur()`=0) | PASS | audit2.json |
| 9 | Screenshots | 4 working reference images | n/a | shots/ |

## 1. axe-core

Tags run separately: `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa` and `best-practice`. Node counts per run:

| Page | 375 light | 375 dark | 1280 light | 1280 dark |
|---|---|---|---|---|
| index | label-content-name-mismatch 11 | same 11 | same 11 | same 11 |
| causes | label-content-name-mismatch 9 | 9 | 9 | 9 |
| solutions | 0 | color-contrast 5 | label-content-name-mismatch 4 | color-contrast 5 + label-content-name-mismatch 4 |
| best-practice (all 12 runs) | 0 | 0 | 0 | 0 |

Total WCAG node-hits: index 44, causes 36, solutions 4 + 5 + 9 = 18; 98 across the 12 runs (index 44 + causes 36 + solutions 18). Distinct rules: 2.

**label-content-name-mismatch** (WCAG 2.5.3 Label in Name, A, impact serious)
- index: `.c3a-row[role="button"]` (ch3 chart A rows, "Pedestrian: 7.3% of admissions..." aria-label does not contain the visible row text) and the other SVG `g[role=button]` rows (11 nodes). Example selector: `.c3a-row[transform="translate(0,0)"][role="button"]`.
- causes: `.p-row[role="button"]` and sibling rows (9 nodes). Example: `.p-row[transform="translate(0,0)"][role="button"]`.
- solutions (1280 only; at 375 the visible text is hidden so no mismatch): `button[data-measure="M6"]`, `M4`, `M7`, ... (4 nodes). Cause: `.street-pin` has `aria-label="Inspect M6: Pedestrian AEB vehicles"` but the visible text is the code plus short label, which the name does not start with / contain verbatim.

**color-contrast** (1.4.3, AA, serious) solutions, dark theme only, 5 nodes: `button[data-measure="M1"] > .pin-code`, `M6`, `M4`, ... White `#fff` text on `--rise` dark `#F07167` = 2.89:1, 11px bold. Source: css/pages.css `.pin-code { color: #FFFFFF }`.

Caveat: axe cannot evaluate SVG chart text against computed token fills; chart text colours were verified by token maths in section 5.

## 2. Console / network
12 loads: 0 console errors, 0 console warnings, 0 pageerrors, 0 failed requests, 0 HTTP >=400. (Note: fonts come from fonts.googleapis.com; offline they fall back to Georgia/system-ui, which is by design.)

## 3. Horizontal overflow
| Page | 375 | 1280 | 640 (1280 at 200%) |
|---|---|---|---|
| index | 375/375 | 1280/1280 | 640/640 |
| causes | 375/375 | 1280/1280 | 640/640 |
| solutions | 375/375 | 1280/1280 | 640/640 |
(documentElement.scrollWidth / clientWidth.) 0 elements extend past the viewport outside a scroll container. WCAG 1.4.10 Reflow: pass for these widths (320 px was not tested).

## 4. Keyboard (index.html, 1280, light)
- Skip link: exists (`a.skip-link href="#main"`, "Skip to the investigation"), is the first tab stop, becomes visible at top:8px on focus (185x44), Enter moves the viewport to `#main` (top=98px under sticky nav) and the next Tab lands on the first focusable inside `<main>` (first chapter card). Minor: `#main` has no `tabindex="-1"`, so `document.activeElement` stays BODY after activation (works in Chrome via sequential-focus start point; some older Safari/Firefox builds may restart from the top).
- Tab order: 62 stops, then focus leaves the page (browser UI) and wraps to the skip link. No trap. Order is logical: skip link, brand, 3 nav links each with a "More in ..." disclosure button, chapter sub-nav (01 to 05 + Verdict), theme switch, chapter cards, then per chapter: unit toggle, chart controls, chart marks; then the footer next-cards and links.
- Sequence (first 62): 1 skip link; 2 brand; 3 Investigation; 4 More in Investigation; 5 Solutions; 6 More in Solutions; 7 Behind the Data; 8 More in Behind the Data; 9-14 chapter sub-nav (01 Paradox, 02 Over-65s, 03 Severity, 04 Lockdown, 05 Equity, Verdict); 15 "Dark theme" switch; 16-20 chapter cards 01-05; 21 Counts/Per-person (ch1); 22 ch1 year selector (group, arrow keys); 23 Previous year; 24-25 road-user and age `<select>`s (ch2); 26 Counts; 27 ch2 heat cell; 28-38 ch2 line hit-rects (11 years); 39 Deaths in hospital; 40 select; 41 ch3a row; 42 ch3b row; 43 All road users; 44 month select; 45 month slider; 46-51 ch4 rows; 52 Per 100,000; 53 By road user; 54 ch5 plot; 55-56 First Nations / Non-Indigenous highlight buttons; 57 ch5 row; 58-59 next-cards; 60-62 footer links. (Full list with sizes in audit2.json `kbd.order`.)
- Focus indicator: 52 stops show a computed `outline: 3px solid` (#0B4F8A light, #7CC0F8 dark; base.css/editorial.css `:focus-visible`). The other 10 are SVG `<g>` groups (`.c2-cell`, `.c3a-row`, `.c3b-row`, `.c4-refg`, `.c4-row` x5, `.ch5-row`) whose own outline is `none` but each draws a 3px `--focus` stroke on a child (`.c3-hit`, `.c4-focus`, `.ch5-rowhit`, JS-drawn dashed `.c2-focus`); verified by computed style on focus. So 62/62 stops have a visible indicator. Focus colour contrast: 8.4:1 on white, dark theme 9+:1 (see 5).
- Operability: all 24 toggle/segment/step/theme controls respond to both Enter and Space (state or DOM changes; the few "no change" results are the already-selected radio-style segments, which are idempotent). Theme switch toggles and persists. Selects use native keyboard. Hit-rect "sliders" (ch1 year, ch4 month, ch5 plot) take arrow/Home/End per their aria-labels.
- Esc: focusing a `.c2-hit` opens the tooltip (`.viz-tooltip.is-open`); Escape sets it to opacity 0 / visibility hidden. Pass (1.4.13 dismissable).
- Not tested: mobile nav menu at 375 by keyboard; nav sub-panels open/close with Esc was not exercised (shell.js has an Escape handler).

## 5. Contrast (tokens from css/editorial.css; css/tokens.css is overridden by it)

Light surfaces: paper #FFFFFF, surface #F4F5F6, tint #F8F9FA, panel #FFFFFF, band #E9ECEF. Dark: paper #111317, surface #1A1D24, tint #15181E, panel #181B21, band #252A34.

Text tokens (need 4.5:1) , every combination against paper/surface/tint/panel/band:
- PASS: ink, ink-soft, muted (light 6.8:1 on white, 5.8+ on band; dark #A3ABB6 passes on all five), rise (#B8291E 6.1 on white), fall (#0B4F8A 8.4), accent2 (#6B3FA0 7.4), tip-ink on tip-bg (both themes).
- FAIL (light): `--context` #737B86 as text: 4.28 on paper/panel, 4.06 on tint, 3.92 on surface, 3.61 on band. Dark `--context` #8E99A8 passes. Practical impact: grep shows `--context` is only used as stroke/fill (lines, dots, `.p-bar` fill, unit squares), never as text colour; labels use `--muted`. So it is a graphics token, not a text failure, but it must never be used for text.
- FAIL (real, dark): `.pin-code` white (#FFF) on `--rise` dark #F07167 = 2.89:1 (11px bold). Light theme white on #B8291E = 6.1 OK.
- cell label text in the ch2 heatmap is chosen in JS (`inkFor`) to be >=4.5:1 by construction.

Graphics (need 3:1) against panel, paper and band, both themes: rise, fall, accent2, context, focus, muted all >=3.0. Lowest: `--context` light on panel 4.28, on band 3.61; dark context on band >=3. No graphic fails.
- Decorative `--rule` (hairline borders) is 1.40:1 light / 1.46:1 dark. It is decoration, not a component boundary; controls rely on text/outline, so no SC fail, but input/select borders should not use `--rule` (they appear to use ink/fall).

Full ratio list: contrast_cvd.json.

## 6. Colour-vision (Machado 2009, severity 1.0, CIEDE2000)

Series pairs that share a chart (colours from the token the CSS uses):
- ch1 line chart: rise (hospitalisations, solid), fall (deaths, dashed 8 5), context (population, dotted 1 5); direct end-labels.
- ch2 heatmap: diverging band to rise (up) / band to fall (down); signed % printed in every cell.
- ch3: rise (pedestrian, filled) vs context (all road users, open dots).
- ch4: rise (up, cyclist) vs fall (down) bars, sign by direction and position; 2019 baseline band + dashed lines.
- ch5: accent2 (First Nations, solid) vs context (non-Indigenous, dashed 8 5).

Minimum dE2000 per chart across normal/protan/deutan/tritan:
| Chart | Light min | Dark min |
|---|---|---|
| ch1 (worst pair fall/context) | 19.1 (tritan) | 14.9 (deutan) |
| ch2 / ch4 (rise/fall) | 41.9 (protan) | 38.5 (protan) |
| ch3 (rise/context) | 30.7 (protan) | 23.1 (protan) |
| ch5 (accent2/context) | 21.1 (normal), 21.5 (deutan) | 17.0 (deutan) |
All are well above the ~10 usually quoted as "easily distinguishable". Every multi-series chart also encodes by non-colour cues (dash pattern, filled vs open marker, direct labels, printed values), so colour is never the only channel. Overall minimum: 14.9. Note the in-between mid-tones of the heatmap gradient are close in lightness to the band, which is why numbers are printed in cells.

## 7. Text alternatives and structure
- Data tables: `<table>`, `[role=table]`, `[role=grid]` count = 0 on all three pages; no `<details>` either. Confirmed the "Show the numbers" tables are gone. There is no table or text equivalent of the data. Equivalents that do exist: (a) each `.panel-chart` host becomes `role="group"` with a long `aria-label` summarising the chart (ch2-b is `role="img"`); (b) every mark is a keyboard-focusable element with its own `aria-label` containing the exact numbers (for example "Cyclists aged 65–74. 2020: 693 admitted"); (c) panel headings (h3) state the headline numbers; (d) tooltips on hover/focus.
- Chart SVGs: 24 SVGs on index, 11 are charts (>=100px wide); none has role/title/desc on the `<svg>` itself (the name is on the parent host, SVG internals mostly `aria-hidden`); 8 decorative or helper SVGs are unnamed (aria-hidden). Index has 10 chart panels, causes 8, solutions 4 chart hosts + 2 HTML panels (s2-a ranked platform, s2-b) and s3-b with no chart host label.
- Images: 4 `<img>` on index/solutions with alt (hero-street, ch1-hospital, ... all descriptive); causes has none. 0 missing alt.
- lang: `en-AU` on all three pages. h1 count 1 per page. Heading order: 0 skips on all three (index: h1, then h2/h3 pairs per chapter).
- Landmarks: header, nav[Main], nav[Chapters in this story], main, section[labelledby], footer, nav "Explore the rest"; solutions adds aside "Common advice with weak injury evidence". All navs are labelled.
- aria-live regions: 7 index, 5 causes, 4 solutions (chart summaries/announcements).
- Target sizes (24x24 min, 2.5.8): all controls >=24px except 3 footer-list text links (`Investigation`, `Solutions`, `Behind the Data`, 15px high, inline in a list/paragraph, allowed under the inline exception). index: 49 controls, 16 below 44px: `.nav-sub-toggle` x3 (34x38), chapter sub-nav links x6 (78-100 x 40), `.theme-switch` (127x32), `.brand` (160x29), `.ch5-hl-btn` x2 (x38). solutions adds `.street-pin` buttons (~38 high). Everything else is >=44 (segmented toggles 44 high, selects 44, step buttons 44x44, chart row targets 46-332 px).

## 8. prefers-reduced-motion
- CSS: base.css global `@media (prefers-reduced-motion: reduce)` sets animation/transition durations to 0.01ms and `scroll-behavior:auto !important`; `scroll-behavior:smooth` only under `no-preference`. Extra guards in components.css, ch1/3/5.css, editorial.css (`.read-progress`), nav.css (`nav-rise` keyframes only under no-preference).
- JS: `Viz.reducedMotion()` / `Viz.dur()` in common.js; used by chart transitions, ch5 line draw, solutions.js `scrollIntoView` behaviour.
- Emulated reduce at 1280: `Viz.reducedMotion()===true`, `Viz.dur()===0`, `scroll-behavior:auto`, 0 running animations (document.getAnimations()). Pass.

## 9. Screenshots (working references)
shots/index_1280_light_full.png; shots/index_375_dark_screen1.png, screen2, screen3.

## Fixes the site needs

1. SC 2.5.3 Label in Name (A): make the accessible name of the `g[role=button]` chart rows start with, or contain, their visible text, in ch3 (`.c3a-row`), the causes page rows (`.p-row`), and the other flagged rows; same for `.street-pin` buttons (aria-label "Inspect M6: ..." vs visible code/title). Files: website/js/charts/ch3.js (rowG aria-label, ~line 446 and its A-panel counterpart), website/js/pages/causes.js (`.p-row`), website/solutions.html (street-pin aria-label) and/or website/js/pages/solutions.js.
2. SC 1.4.3 Contrast (AA): `.pin-code` white on `--rise` in dark theme (2.89:1). Use `color: var(--paper)` or `#111317` for dark (or a darker pin fill). File: website/css/pages.css (`.pin-code`, line ~346) or an editorial.css dark override.
3. SC 1.1.1 / 1.3.1 (A) and Design Book honesty: there is no table or text equivalent of chart data since "Show the numbers" was removed. Per-mark aria-labels cover screen-reader users who tab in, but sighted keyboard-only users, and screen-reader users who browse rather than tab, have no table. Restore a compact table or `<details>` data table per board. Files: website/index.html, causes.html, solutions.html and the chart JS (ch1 to ch5).
4. Best practice for 2.4.1 / 2.4.3: add `tabindex="-1"` to `<main id="main">` so skip-link activation moves focus reliably. File: website/index.html, causes.html, solutions.html.
5. Token hygiene (1.4.3 / 1.4.11): `--context` light #737B86 fails 4.5:1 if ever used as text. Either darken to about #6B7480 (>=4.5 on white) or document it as graphics-only. File: website/css/editorial.css (line 28).
6. SC 2.5.8 / 2.5.5 hygiene (optional, AA already met): raise `.nav-sub-toggle` (34x38), `.theme-switch` (32 high), chapter sub-nav links (40 high), `.ch5-hl-btn` (38 high), `.street-pin` (38 high) to 44px to match the `--tap` token. Files: website/css/nav.css, editorial.css, ch5.css, pages.css.
7. SC 4.1.2 (follow-up): chart SVGs carry no role/title; names live on a parent `role=group`. Acceptable, but test with VoiceOver: group with aria-label wrapping `role=img` marks inside `aria-hidden` siblings.

## What the Design Book can truthfully claim
- axe-core (WCAG 2.2 A/AA + best-practice), 12 page/width/theme runs: 0 best-practice violations; 2 WCAG rule types found (label-content-name-mismatch on all three pages, color-contrast on the solutions page in dark mode only), 98 node-hits in total. Do not claim "0 violations".
- No console errors, no failed requests, no horizontal scroll at 375, 1280 or 200% zoom (640 CSS px) on any page.
- Full keyboard operation of the home page: skip link, 62 logical tab stops, no traps, visible 3px focus ring or stroke on every stop, Enter and Space operate every control, Esc dismisses tooltips.
- Colour tokens: every text colour used for text meets 4.5:1 in both themes (the grey `--context` token is used only for graphics, where it meets 3:1); all chart graphics >=3:1; one known contrast failure (white pin labels on the dark-theme red).
- Colour-blind safe: min dE2000 14.9 across protan/deutan/tritan simulations, and every multi-series chart also uses dash patterns, filled/open markers, direct labels or printed values.
- Each chart has a descriptive summary label, each mark has a numeric aria-label, all images have alt text, lang is en-AU, headings do not skip, landmarks are labelled.
- Targets all >=24px (AA), most controls 44px; reduced-motion is honoured in CSS and JS.
- Do NOT claim: data-table alternatives (none exist), screen-reader testing (not done, only automated and DOM checks), or full WCAG AA conformance (2 open failures above).

## Files
audit/audit1.json, audit2.json, audit3.json, audit4.txt, audit5.txt, contrast_cvd.json, axe/<page>_<width>_<theme>.json (12), scripts audit1-5.js and contrast_cvd.js, tools/ (puppeteer-core, axe-core), shots/.
