# QA_STRUCTURE.md: independent QA of DESIGN_BOOK.md (citations, template coverage, placeholders, consistency, length)

Book checked: `report/design_book/DESIGN_BOOK.md` (1,320 lines). Read-only; nothing in the repo was edited. Line numbers are lines of that file. Numbers were not re-verified (another agent does that), except where two sections disagree with each other.

Helper scripts used (scratchpad only): `/private/tmp/claude-501/s/175472180493/scratchpad/qa/tools/` (`ph.py` placeholders, `refs.py`/`cit.py` citations, `misc.py` figures and cross-references, `wc.py` word counts).

## Summary

| Area | Verdict |
|---|---|
| Template coverage | Every template heading and bullet has a home. Two bullets are weak (data summary table lacks record counts and update frequency for two of the three workbooks; programming references are almost absent). The usability evaluation is a full protocol with no results yet (allowed: `[[USABILITY RESULT]]`). The brief's "must be clear in the narrative that counts cannot be compared across groups" is met in the book but NOT on the site until Appendix G fix 13 (the book says so itself). |
| Citations | 0 missing reference entries, 0 uncited entries (all 109 entries are cited at least once; the 56 "website" entries are all cited, but inside one 330-word paragraph). 20 citation problems (C1 to C20), of which 6 matter: the NRSS (Commonwealth of Australia, 2021) is cited as a source while §2.4.3 says it could not be opened (C6); two `-a/-b` pairs are in the wrong order, Swinburne and Creative Commons (C1, C2); two `n.d.` entries sort after dated ones (C3, C4); a named framework (National Statement) has no citation (C7); the National Statement start date is stated flatly in §4.2.4 but hedged in §2.4.6 (C8). Direct quotes: every one of the 14 quote groups checked in §2.4 and §4.2.4 matches ETHICS_SOURCES.md wording (two capitalisation slips at line 647). No citation relies on an ETHICS_SOURCES item marked UNVERIFIED except the NRSS. |
| Placeholders | All tags are in the allowed six. 0 stray forms (no TODO). Problems: 12 bare `[[SITE FIX]]` / `[[TEAM]]` tags in the §2.4 risk table (no description, duplicates); one `[[TEAM]]` (line 321) can be completed from the book itself and contradicts §4.2.2; duplicate TEAM checks (lines 124/331, 325/647); one optional item (line 581) is tagged SITE FIX. Appendix G covers all 17 body SITE FIX tags (de-duplicated to 16 rows) and has no extra row except #5, which is optional. |
| Consistency | 8 issues. Top: "Iteration 3" and "v3" and the never-defined "v2" are mixed; §2.4.6 says "5-6" participants, §4.2 says six; §2.4.6 says "no audio or screen is recorded", §4.2.2 and Appendix B allow optional screen capture; §4.2.4 states the National Statement date flatly, §2.4.6 hedges it; pedestrian share 7.3% vs 6.5% is given without its window in Q3 and §5; figures 1, 2, 7-10, 15-21 are never referred to in the text. Hospitalisations are called "people" in the book itself at lines 53, 667, 671, 788 (and in site strings quoted at 429 and 499). |
| Length | Body (sections 1-5, excluding tables, captions, headings, placeholders) is about 11,590 words by my count (title page says 11,950). 3 paragraphs exceed 180 words (lines 274, 417, 419). §3.1 is 1,673 words and the heaviest section; §2.4.5 duplicates §4.1; §2.4.6 duplicates §4.2.4. |

---

## Check 1. Template coverage

### 1a. Template headings and bullets

| Template item | Where met | Verdict |
|---|---|---|
| Title: descriptive title | Line 5 | Met |
| Title: team name, student names and IDs | Line 6 (team "Shu"), line 8 `[[TEAM]]` | Met (names pending, allowed) |
| Title: tutorial day and time | Line 10 `[[TEAM]]` | Met (pending) |
| Title: year and semester | Line 11 ("2026, `[[TEAM: semester]]`") | Met (semester pending) |
| Title: word count | Line 14 ("about 11,950 words" plus `[[FINAL]]`) | Weak: my count is about 11,590 (see Check 5). Counting rule is stated, which is good. |
| Table of Contents | Lines 18-41 manual list, `[[FINAL]]` at 39 | Met (page numbers at export). TOC omits the Title Page and the 2.4.x / 4.2.x levels; acceptable. |
| 1.1 Define target audience | Lines 49-51 (Sam persona, secondary audience, two rejected perspectives) | Met |
| 1.1 Importance; problem addressed | Lines 47, 53 ("Why it matters") | Met |
| 1.1 Key tasks users perform | Lines 55-63 (seven tasks) | Met |
| 1.2 Specific questions users should answer | Lines 69-77 (Q1-Q6 table) | Met. Note Sam's "four questions" (line 49) are a different set from Q1-Q6; Q4 (2020) is not among Sam's four. |
| 1.2 Benefits and impact on decision-making | Lines 79-85 | Met |
| 2.1 Original sources with links | Line 91 (BITRE URL); ABS and ARDD URLs only in References | Met (add ARDD and ABS URLs in the supplementary table if wanted) |
| 2.1 Brief data summary table (records, attributes, update frequency) | Lines 93-98 (national: 117,919 rows x 13 columns); update frequency in prose line 111 | Weak: the state and First Nations rows give structure but no record or cell count; update frequency is not in the table; key attributes (line 111) are national-file only. See fix below. |
| 2.1 Governance: collection process | Line 113 | Met |
| 2.1 Governance: data quality assessment | Lines 115-122 (six issues) | Met |
| 2.1 Governance: security, privacy, ethics | Line 124 and all of §2.4 | Met |
| 2.1 Show data support Q's in §1.2 | Line 126 | Met (Q6 not mentioned; fine, it is the synthesis) |
| 2.2 Key attributes and data types | Lines 130-141 (nominal, ordinal, interval, ratio) | Met |
| 2.2 Missing values | Line 151 | Met |
| 2.2 Duplicates | Line 152 | Met |
| 2.2 Normalisation, transformation, derived variables | Line 153 (per 100,000, per road death, index) | Met. The word "normalisation" is never used for per-100,000 rates; add it. |
| 2.2 Filtering and joining | Lines 150, 154 | Met |
| 2.2 KNIME screenshot | Figures 1 and 2 (lines 168, 170), `[[SCREENSHOT]]` | Pending (allowed). No KNIME screenshot exists anywhere in the repo, so it cannot be completed from repo files. |
| 2.2 Append the .knwf | Line 14, line 172, Appendix H (line ~1296) | Met. `knime/BeyondTheRoadToll.knwf` exists in the repo root. |
| 2.3 EDA with KNIME or other tools | Lines 176-178 (Python checks) | Met ("or other tools") |
| 2.3 Summary statistics | Lines 180-193 | Met |
| 2.3 Screenshots of exploratory visualisations | Figures 3-6 (lines 203-217), all four PNGs exist | Met |
| 2.3 Patterns and outliers | Lines 195-199 and Figure 5 text (April 2020) | Met. The word "outlier" is never used; the April 2020 low point is the outlier. |
| 2.3 Initial observations and challenges | Lines 195-199, 219-225 | Met |
| 3.1 Wireframe: navigation structure; placement of headings, text, charts | Figures 7-9 (v1), 11-14 (v3, incl. site map) | Met |
| 3.1 Wireframe tool named | Line 383 ("low-fidelity SVGs") | Met (drawn SVG to PNG; the template allows any tool) |
| 3.1 Storyboard | Figures 10 and 15 | Met |
| 3.2 Chart types and why | Lines 425-433 table | Met |
| 3.2 Graphical integrity | Lines 435-443 | Met |
| 3.2 Accessibility: colourblind palettes, font size | Lines 445-453 (CVD DeltaE 14.9, 18px body, 13-14px labels) | Met. Weak point: the 13px chart labels are reported but not justified. |
| 3.2 Scalability | Line 455 | Met |
| 3.2 Colour, shape, size, annotations; colour, labelling, layout justified | Lines 457-465 | Met |
| 3.2 Annotations and tooltips | Line 467 | Met |
| 3.2 Sketches/screenshots to demonstrate design decisions | Figures 17-21 `[[SCREENSHOT]]` | Pending (allowed) |
| 3.3 Interactive features and role | Lines 477-489 | Met |
| 3.3 Table of interactions (method, behaviour, response) | Lines 491-525 (same three column headings as the template) | Met |
| 4.1 Iterative process | Lines 530-552 | Met |
| 4.1 Feedback (peers, users, instructors) and changes | Lines 539-544; tutor/peer feedback `[[TEAM]]` at 544 | Partly pending. Only internal feedback is recorded. `CLAUDE_CONTEXT/LATER_PHASES_PLAN.md:82` says the user remembers Stand Up/tutor comments, so this cannot be filled from the repo. |
| 4.1 Before-and-after comparisons | Figures 22-24 and sketch table (lines 546-566) | Met; Figure 24 pending. Figure 22 shows the bed-days step but Figure 23 shows the deaths-in-hospital step, so the "before" and "after" are not in the same state (see Check 4). |
| 4.1 Adjustments due to programming issues | Lines 568-575 | Met |
| 4.1 Accessibility features | Lines 577-606 (as built plus two audits) | Met |
| 4.2 Usability evaluation | Lines 607-782 | Protocol complete; all results pending (allowed). No sessions run. |
| 5 Key findings and lessons | Lines 785-803 | Met |
| 5 Future improvements | Lines 805-815 | Met |
| References: design and programming (blogs, books, papers, forums) | Lines 817-1051 | Weak: programming references are limited to software versions (D3, KNIME, axe, Puppeteer, pandas). No MDN, WAI-ARIA or forum source is cited although §4.1 describes solving ARIA live-region, tooltip-blur and redraw-loop problems. Either cite what was consulted or add a one-line statement "no forum or blog material was relied on". |

### 1b. Brief requirements

| Brief requirement | Where | Verdict |
|---|---|---|
| Narrative supported by evidence | §1.2 Q table, §3.1 storyboards, §5 | Met |
| Structured exploration, not an open dashboard | Line 61; §3.3 lines 477-489 (martini glass, Segel & Heer 2010) | Met |
| Design decisions on layout, interaction, encoding | §3.1-3.3, §4.1 | Met |
| Both exploratory and explanatory | Line 477 ("explanatory layer ... exploratory layer") | Met |
| Data processing documented | §2.2 | Met |
| Usability evaluation documented | §4.2 | Protocol only; no results |
| Awareness that raw counts do not compare across populations | Lines 47, 113, 437 ("Counts are not rates"), 298 | Met in the book. The brief says it must be clear in the data story narrative. Line 298 admits the site never says it in one sentence (SITE FIX 13). Until that fix is made the requirement is met only by the book. Treat Appendix G fix 13 as a priority. |
| D3 | Line 423 | Met |

### 1c. Fixes for weak items

| Line | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|
| 94-98 | State and First Nations rows have no record or cell count | `| State and territory hospitalised injuries | ... | Five side-by-side blocks (state, road user, sex, age, counterparty) |` | Add a count of data cells per workbook from `report/research/DATA_CHECKS.md` (or the T4 EDA_FACTS.md), for example `Five side-by-side blocks (state, road user, sex, age, counterparty); N data cells`, and the same for the First Nations row. Add `Update frequency` to the table header or one column cell ("ongoing series; September 2023 release used"). |
| 153 | "Normalisation" not named | `**Derived variables.** Survivor bed days` | `**Normalisation and derived variables.** Population-normalised rates (hospitalisations per 100,000 people) and an index (2011 = 100) put groups of different size on one scale. Other derived variables: survivor bed days` (keep the rest of the sentence) |
| 817-819 | No design/programming references beyond software | `APA 7th edition; alphabetical within each group.` | Add a sentence at the end of §4.1 "Adjustments caused by programming issues": `We relied on the D3 and WAI-ARIA documentation and on the W3C WCAG 2.2 text (Campbell et al., 2024); no forum or blog post is cited because none was relied on.` Only add it if true; if MDN or WAI-ARIA pages were used, add them to References. |

---

## Check 2. Citations

### 2a. In-text citations found, with reference match

All in-text author-date citations in the body (lines 43-815). "OK" means exactly one reference entry with the same surname, year and suffix.

| Line(s) | Citation as written | Reference match |
|---|---|---|
| 47 | (BITRE, 2023c) | OK (national workbook) |
| 91 | BITRE, 2023b, 2023c, 2023d, 2023e | OK |
| 106, 107 | (Australian Bureau of Statistics [ABS], 2026; ...), (ABS, 2026) | OK (one 2026 entry covers both retrievals) |
| 108 | (... ABS, 2024) | OK |
| 109 | (BITRE, 2023a) | OK (ARDD) |
| 121, 263 | AIHW, 2013 | OK |
| 145 | KNIME AG, 2025 | OK |
| 150 | Wilson, 1927 | OK |
| 166 | McKinney, 2010 | OK |
| 229 | Correll, 2019; Kennedy & Hill, 2018 | OK |
| 235 | BITRE, 2023e, p. 1; p. 3 | OK (quotes verified against the dictionary PDF; "p. 1" is stream 2 of the PDF, page not checked) |
| 251 | ABS, 2021b; ABS, 2021a | OK |
| 251 | *Australian Institute of Health and Welfare Act 1987* (Cth) s 29(2)(d) | OK (legislation entry) |
| 257 | Carroll et al., 2020; Maiam nayri Wingara, n.d.; Walter (2026); AIATSIS, 2020, as summarised by CASRAI, n.d. | OK (see 2d for the secondary-source form) |
| 259 | Walter (2016); Fogarty et al., 2018 | OK |
| 274 | Injury Matters (n.d.); AP Stylebook, as reported by Schmitt, 2016; Goddard et al., 2019; Department of Transport and Planning, 2025; International Road Assessment Programme, n.d.; WHO, 2021 | OK (AP Stylebook correctly has no entry of its own; see 2d) |
| 286 | Tufte (2001); D'Ignazio, in Dizikes, 2020 | OK (see 2d) |
| 306, 447 | Campbell et al., 2024 | OK |
| 306, 530, 586 | Deque Systems, 2026 | OK |
| 323, 649 | Curtin University, n.d.; MinterEllison, 2026 | OK |
| 325, 647 | Swinburne University of Technology, n.d.-a / n.d.-b / (n.d.-a) | Entries exist but the a/b assignment is wrong (see 2c) |
| 332 | ABS, n.d.; Creative Commons, n.d.-a | Entries exist; CC a/b wrong (2c) |
| 333 | Creative Commons, n.d.-b | as above |
| 334, 336 | Wikimedia Commons, n.d.-a / n.d.-b | OK (C < R, correct order) |
| 419 | Hussain et al., 2019; Commonwealth of Australia, 2021; BITRE, 2025b; Cicchino (2022); Keay et al. (2012); Kwan and Mapstone (2006); Richmond et al. (2014); Sherrington et al. (2019); Teschke et al. (2012); ALRC 2017; Austroads n.d., 2023, 2026; Brameld & Meuleners 2018; BITRE 2022, 2025a; Cameron et al. 2008; Cullen et al. 2016, 2017, 2018; Curtin-Monash 2016; D'Elia et al. 2023; De Rome et al. 2014; DITRDC 2021; Elvik 2017; Hunter et al. 2014; IHACPA 2026; Infrastructure Victoria 2025; Keay et al. 2018; Klauzner 2021; Lawrence et al. 2020; Main Roads WA 2021, 2026; Meuleners et al. 2011; MUARC 2026; Mulvaney et al. 2015; MAV 2023; National Road Safety Data Hub n.d.; NZTA n.d.; Qld TMR 2016a, 2016b, 2018; SA DIT 2023; Stephan et al. 2019; three ADR instruments; Wilson et al. 2010; ABS (2023); ACCC (2026); FCAI (2026); Monash Lens (2025); St Vincent's (2026); UNSW Newsroom (2026); ABS (2018); AIHW (2013); Robinson et al. (2026) | All 56 match one entry each (checked one by one). |
| 423 | Bostock et al., 2011; Bostock, 2024 | OK |
| 435 | Tufte's (2001) | OK (claim too strong; see 2e) |
| 455 | Munzner's (2014) | OK |
| 477 | Segel and Heer (2010) | OK |
| 628 | Nielsen, 1993; Nielsen & Landauer, 1993 | OK |
| 686, 692 | Brooke, 1996 | OK |
| 692 | Sauro, 2011 (twice); Bangor, Kortum and Miller (2009) | OK (Sauro unverified, tagged) |
| 694 | Nielsen, 1994 | OK |
| 755 | Bangor et al., 2009 | OK |

Reverse check: every one of the 109 reference entries is cited in section text (lines 43-815). The 56 "website" entries are cited only in line 419 (one paragraph; see Check 5).

### 2b. Entries with no matching citation, or citations with no entry

| Item | Result |
|---|---|
| Reference entries never cited | None |
| Citations with no reference entry | None |
| Named sources with no citation or entry | (1) National Statement on Ethical Conduct in Human Research, line 323. (2) *Disability Discrimination Act 1992* (Cth), line 317 (mentioned, no entry). See fixes below. |

### 2c. Issues table

| # | Line | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|---|
| C1 | 883, 885, 325, 647 | `n.d.-a/-b` must follow title order for same author and year. "Human research ethics FAQs" sorts before "Human research requiring ethical review". Currently reversed. | Ref 883: `Swinburne University of Technology. (n.d.-a). *Human research requiring ethical review*.` Ref 885: `... (n.d.-b). *Human research ethics FAQs*.` | Swap: FAQs entry becomes `(n.d.-a)`, "requiring ethical review" becomes `(n.d.-b)`. In-text, lines 325 and 647: the quote "Educational and training exercises..." (line 325) and "ethical review is required..." (line 647) change from `n.d.-a` to `n.d.-b`; the exemption-conditions and "consent waivers" quotes change from `n.d.-b` to `n.d.-a`; the "cannot retrospectively grant ethics approval" citation changes from `(n.d.-a)` to `(Swinburne University of Technology, n.d.-b)`. |
| C2 | 857, 859, 332, 333 | Same rule: "Attribution 3.0 Australia legal code" sorts before "Attribution 4.0 International (CC BY 4.0)". | Ref 857: `Creative Commons. (n.d.-a). *Attribution 4.0 International (CC BY 4.0)*.` Ref 859: `(n.d.-b). *Attribution 3.0 Australia legal code*.` | Swap letters: 3.0 AU legal code = `n.d.-a`, 4.0 = `n.d.-b`. Line 332 `(Creative Commons, n.d.-a)` becomes `(Creative Commons, n.d.-b)`; line 333 `(Creative Commons, n.d.-b)` becomes `(Creative Commons, n.d.-a)`. |
| C3 | 839-843 | APA 7 puts `n.d.` entries before dated entries by the same author. | Order: `ABS (2021a)`, `(2021b)`, `(n.d.)` | Move `Australian Bureau of Statistics. (n.d.). *Website, privacy, copyright and disclaimer*.` above the 2021a entry. |
| C4 | 945, 947, 949 | Same rule for Austroads. | Order: `Austroads. (2023)`, `(2026)`, `(n.d.)` | Move `Austroads. (n.d.). *AusRAP FAQs*.` above the 2023 entry. |
| C5 | 325, 647 | Parenthetical citation without an author. | `committees "cannot retrospectively grant ethics approval" (n.d.-a)` | `committees "cannot retrospectively grant ethics approval" (Swinburne University of Technology, n.d.-b)` (letter per C1). Same fix at line 647. |
| C6 | 419 vs 274 | CONTRADICTION: the NRSS is cited as the source of the 13% (40 km/h) and 29% (50 km/h) fatality figures, but ETHICS_SOURCES E8 marks it UNVERIFIED (timeouts) and §2.4.3 says it could not be opened. | Line 419: `13% at 40 km/h and 29% at 50 km/h (Commonwealth of Australia, 2021)`. Line 274: `We could not open the National Road Safety Strategy 2021–30.` | Either open the PDF and confirm the two figures, or change line 419 to `13% at 40 km/h and 29% at 50 km/h (as quoted on the site, attributed there to Commonwealth of Australia, 2021; not independently opened for this book)`. Also: ETHICS_SOURCES E8 gives the author as "Infrastructure and Transport Ministers"; the reference entry (line 963) uses "Commonwealth of Australia". Confirm the author form on the PDF. |
| C7 | 323 | A named framework with no citation. NHMRC is UNVERIFIED in ETHICS_SOURCES (H1), so do not cite it directly. | `The framework is the *National Statement on Ethical Conduct in Human Research*.` | `The framework is the *National Statement on Ethical Conduct in Human Research*, as described by Curtin University (n.d.).` |
| C8 | 649 vs 323 | The 2025 edition start date is stated flatly at 649 but hedged at 323 (one search result gave another date; NHMRC page unreachable). | Line 649: `The current edition of the National Statement is the 2025 edition, which took effect on 23 June 2026 and replaces the 2023 edition (Curtin University, n.d.; MinterEllison, 2026).` | `The two secondary sources we could open say the 2025 edition of the National Statement took effect on 23 June 2026 and replaces the 2023 edition (Curtin University, n.d.; MinterEllison, 2026); one search result gave a different date, and we could not open nhmrc.gov.au.` |
| C9 | 317 | The Act is named in italics with no reference entry. | `We make no legal claim under the *Disability Discrimination Act 1992* (Cth): we could read only its table of contents.` | Add to References (Literature and guidance): `*Disability Discrimination Act 1992* (Cth). https://www.legislation.gov.au/C2004A04426/latest/text` (from ETHICS_SOURCES G3), or drop the italics and the Act name: `We make no legal claim about disability discrimination law, because we could read only the Act's table of contents.` |
| C10 | 274 | Secondary source form is not APA ("as reported by"). | `(AP Stylebook, as reported by Schmitt, 2016)` | `(AP Stylebook, as cited in Schmitt, 2016)` |
| C11 | 286 | Secondary source form; quote from an interview inside a news article. | `(D'Ignazio, in Dizikes, 2020)` | `(D'Ignazio, as quoted in Dizikes, 2020)` |
| C12 | 257, 845 | AIATSIS (2020) is cited and listed but the Code was never opened (403); only CASRAI was read. APA lists the source you read. | `(AIATSIS, 2020, as summarised by CASRAI, n.d.; we could not open the Code)` | `(AIATSIS, 2020, as cited in CASRAI, n.d.; we could not open the Code)` and delete reference line 845 (AIATSIS entry), or keep it and add "[secondary source: CASRAI]" nowhere. Preferred: delete the AIATSIS entry. |
| C13 | 61 | A direct quote from the unit brief with no citation or reference. | `The brief warns against "an unconstrained exploratory dashboard enabling users to view every possible data combination".` | `The unit brief warns against "an unconstrained exploratory dashboard enabling users to view every possible data combination" (COS30045 Project Brief, 2026).` and add a reference entry for the brief (author: Swinburne University of Technology; title: *2026 data visualisation project brief: Hospitalised injuries from road crashes in Australia* [Unit assessment brief]). The quote itself matches `requirement.md` exactly. |
| C14 | 286 | "includes a chapter" overstates what was verified (ETHICS_SOURCES D1: only a contents heading was seen). | `Tufte (2001) includes a chapter on detecting graphical deception` | `Tufte (2001) includes a section on detecting graphical deception` |
| C15 | 435 | "Tufte's tests ... no dual axes" is not supported by the verified material (lie factor, zero baselines, context). Dual axes are not one of Tufte's tests. | `Our checks follow Tufte's (2001) tests of graphical integrity: baselines, no dual axes, and the data shown with their context.` | `Our checks draw on Tufte's (2001) graphical-integrity tests (proportional marks, clear baselines, data shown in context), plus our own rule of no dual axes.` Also verify a page number in the book before quoting anything further. |
| C16 | 887 | Chapter in an edited book without page range (APA 7). ETHICS_SOURCES B6 says the range was not shown. | `... (CAEPR Research Monograph No. 38, ch. 5). ANU Press.` | Add the page range after checking the ANU Press page (the chapter is believed to be pp. 79-98; verify): `(CAEPR Research Monograph No. 38, pp. 79-98)`. Same for Correll (line 855): add the CHI '19 paper number once confirmed. |
| C17 | 889 | Title may not match the page. ETHICS_SOURCES B4 notes the search title is "Aboriginal and Torres Strait Islander perspectives on data". | `Walter, M. (2026, July). *Indigenous data sovereignty in Australia* [Web article].` | Open the page and use its exact title; keep `[Web article]`. |
| C18 | 847 | The reference URL is not the page that was opened. ETHICS_SOURCES B8: verified on the `pp.aihw.gov.au` mirror; www.aihw.gov.au returned 403. | `https://www.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations/summary` | Confirm that this URL resolves and carries the same text; if not, use `https://pp.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations`. |
| C19 | many | Retrieval dates: ABS's own citation guidance (ETHICS_SOURCES A4) says the access date must be included; APA 7 requires retrieval dates for pages designed to change. Only the seven data-set entries carry one. | `Australian Bureau of Statistics. (2021a, November 8). *Five Safes framework*. https://abs.gov.au/...` | Add `Retrieved December 4, 2026, from` before the URL on the ABS web pages (lines 839, 841, 843) and on the `n.d.` web pages (Injury Matters, Curtin, Maiam nayri Wingara, iRAP, CASRAI, Creative Commons x2, Wikimedia x2, Swinburne x2). Date 4 December 2026 is the access date in ETHICS_SOURCES. |
| C20 | 235, 257-263 | Direct quotes from web pages and a journal article have no locator (paragraph or heading) except the BITRE dictionary. APA 7 asks for one. | e.g. `(Carroll et al., 2020)`, `(Fogarty et al., 2018)`, `(AIHW, 2013)` | Add a section or paragraph locator where the source has one, for example `(AIHW, 2013, "Key findings")`. Low priority. |

### 2d. Items ETHICS_SOURCES or references.md part D mark UNVERIFIED, and where the book uses them

| Item | Status | Used at | Verdict |
|---|---|---|---|
| NRSS 2021-30 (E8) | UNVERIFIED | 419 as source of 13% and 29% | Problem: C6 |
| BITRE pages (A1, A2) | UNVERIFIED | 91, 124, 331 | Handled: licence stated as unconfirmed, with a TEAM tag |
| ARDD licence (A3) | UNVERIFIED | 109, 333 | Handled: "as recorded on data.gov.au ... returned HTTP 403" |
| NHMRC wording (H1) | UNVERIFIED | 323, 649 | Handled except C7 and C8 |
| OAIC (C2), AIHW suppression (C5), AHRC (G2), Style Manual / EveryAGE (F3), Ralph et al. (E4) | UNVERIFIED | Not cited | Good. Line 274 correctly says "We found no verified Australian guidance on 'older people' against 'elderly'". |
| Sauro (2011); Brooke (1996); Munzner (2014); Tufte (2001) details; McKinney DOI; Bostock year; Puppeteer author; KNIME year (references.md part D items 1-5, 13) | Entered from memory or inferred | 692, 686-692, 455, 286, 435, 166, 423, 530, 145 | Sauro is tagged (line 692). The rest are unflagged in the book; confirm before submission: Brooke (pp. 189-194), Munzner (CRC Press), McKinney (DOI and pp. 56-61), Bostock (2024 vs the file header's 2023), Puppeteer (author name), KNIME (2025). |
| Website-sublist details (references.md part D item 10) | Details unconfirmed | 419 | Not re-checked here. Highest risk entries: Commonwealth of Australia (2021), Stephan et al. (2019), D'Elia et al. (2023, DOI did not resolve), Brameld & Meuleners (2018), Austroads (2023, 2026) titles, Queensland TMR titles, UNSW and FCAI pages. |
| Four site claims with no traceable source (part D item 11) | No source | not cited | Should appear in Appendix G fix 12 (cite them); it covers the speed-fatality figures and "1,314 in 2025", but not the e-bike rule or the "$7,600 per life year" figure. Confirm those two are not on the live pages. |

### 2e. Spot-check of direct quotes (14 groups checked, more than the 8 requested) in §2.4 against ETHICS_SOURCES.md

| Line | Quote in book | ETHICS_SOURCES entry | Result |
|---|---|---|---|
| 229 | "it is not only numbers but also the feeling of numbers that is important" | D5 | Exact |
| 257 | "to minimize harm, maximize benefits, promote justice, and allow for future use" | B1 | Exact |
| 257 | "The right of Indigenous Peoples to exercise ownership over Indigenous Data" | B3 | Exact |
| 259 | "disparity, deprivation, disadvantage, dysfunction and difference" | B6 | Exact |
| 259 | "is a barrier to improving health outcomes" | B7 | Exact (fragment) |
| 263 | "An estimated 88% of Indigenous patients were correctly identified in Australian public hospital admission records in 2011-12"; "77% (72-81%) in major cities to 99% (96-100%) in very remote areas" | B8 | Exact |
| 274 | "Implies the incident happened spontaneously, without reason or human intervention"; "negatively generalises the persons' behaviour to a whole subgroup of people" | E2 | Exact |
| 274 | "The Safe System recognises that people will make mistakes and may have road crashes" | E6 | Exact |
| 274 | "when age is used to categorize and divide people in ways that lead to harm, disadvantage, and injustice" | F1 | Exact fragment (book writes "Ageism is 'when ...'", source "arises when"; fragment itself is verbatim) |
| 286 | "The data never speak for themselves" | D3 | Exact |
| 306 | "will make content more accessible to a wider range of people with disabilities" | G1 | Exact |
| 325 | "research outcomes (such as dissertations/theses or mini theses, journal/conference papers)"; "Consent waivers are not eligible for exemption"; "cannot retrospectively grant ethics approval"; "Educational and training exercises ... do not usually require review" | H2 | Exact. One capitalisation slip at 647: the same quote is written `"consent waivers are not eligible for exemption"` and `"ethical review is required ..."` with lower-case first letters; APA wants `"[c]onsent waivers ..."` and `"[e]thical review ..."` or the capital. |
| 332, 334 | "is to be attributed to this department"; "reusers must attribute the work by providing a credit line"; "the name of the Original Author (or pseudonym, if applicable) if supplied" | A4, A5 | Exact |
| 323, 649 | risk "exists on a spectrum and may arise from multiple sources"; "greater than 'low risk'" | H1 (V2) | Exact |
| 235 | "an episode of care for an admitted patient"; "the usual residence of the patient" | not in ETHICS_SOURCES; checked in the PDF in `Datas/` | First quote exact. Second: PDF reads "the location of the usual residence of the patient"; fragment is verbatim. |

---

## Check 3. Placeholders

### 3a. Full list

Counts: 162 `USABILITY RESULT` (all in §4.2.8 tables and findings), 31 `SITE FIX` (17 with a description, 12 bare, 2 in backticks as mentions), 17 `TEAM` (15 with a description, 2 bare), 14 `SCREENSHOT`, 4 `URL: Mercury`, 2 `FINAL`. All are among the allowed six. No `[[TODO]]`, no other tags.

| Line | Tag | Content (shortened) | Note |
|---|---|---|---|
| 8, 10, 11 | TEAM | names and IDs; tutorial day and time; semester | Correct use |
| 12, 630, 1055, 1117 | URL: Mercury | | Correct |
| 14 | FINAL | recount | Correct |
| 39 | FINAL | automatic TOC | Correct |
| 124, 331 | TEAM | confirm BITRE licence in a browser | DUPLICATE. Keep one (line 331, in the licence table). |
| 168, 170 | SCREENSHOT | KNIME GUI, top level; Ch3 metanode | Correct; not completable from the repo (no KNIME screenshot exists) |
| 231 | `` `[[SITE FIX]]` `` in backticks | explanation of the tag | The Word exporter may highlight it as an open placeholder. Reword to "tagged SITE FIX" without brackets. |
| 253, 266, 267, 282 | SITE FIX | CSV blanking; Ch5 floor and range; neutral label; causal wording | Correct; Appendix G 6, 7, 8, 9 |
| 298 (x4) | SITE FIX | counting-break note and Ch5 interval; "admissions" for "people"; cite two outside facts; raw-counts sentence | Correct; Appendix G 10, 11, 12, 13. Four tags on one line: acceptable. |
| 302, 304 | SITE FIX | self-host fonts; photo captions and content note | Correct; G 14, 15 |
| 317 | SITE FIX | data tables; "98 label-in-name and contrast hits" | DUPLICATE of 602 and 603. Keep the tag in §4.1 only; see P3. |
| 321 | TEAM | confirm the consent script says ... "no audio or screen is recorded" ... | Completable from the book and WRONG: see P2 |
| 325, 647 | TEAM | confirm with tutor that the usability test needs no ethics review | DUPLICATE. Keep one (§4.2.4, line 647). |
| 336 | SITE FIX | photo credits block | Correct; G 16 |
| 342-355 | SITE FIX x12, TEAM x2, bare | in the "Summary of risks" table | Not in the required form; see P1 |
| 415, 465-473, 554 | SCREENSHOT | Figures 16-21, 24 | Correct. Figures 16-21 and 24 need v3 screenshots; the repo only has Iteration 2 screenshots (`presentation/week12_standup2/img/`). The audit folder already contains a Puppeteer set-up that could capture them. |
| 449 | SITE FIX | `.pin-code` contrast | Correct; G 3 (also in 603: duplicate) |
| 544 | TEAM | tutor and peer feedback | Correct use. Not completable from the repo. |
| 581 | SITE FIX | raise targets to 44px ("optional, AA already met") | Not required by WCAG; see P4 |
| 602, 603, 604 | SITE FIX | data table; accessible names and contrast; `tabindex="-1"` | Correct; G 1, 2 and 3, 4 |
| 605 | TEAM | test Chapter 3 with VoiceOver or NVDA | Needs the team; correct. Not one of the plan's TEAM categories, but the closest tag. |
| 649, 656 | TEAM | read the National Statement; retention period | Needs the team; correct |
| 692 | TEAM | check Sauro (2011) benchmark | Needs the team; correct |
| 718-766 | USABILITY RESULT (+5 SCREENSHOT at 762-766) | tables 1-4 and findings | Correct |
| 1077 | TEAM x2 | team contact; tutor name and email | Correct |
| 1270 | `` `[[SITE FIX]]` `` in backticks | Appendix G introduction | Reword without brackets (same reason as line 231). |

### 3b. Issues table

| # | Line | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|---|
| P1 | 343-355 | Twelve bare tags (no colon, no description) in the risk table. They duplicate the tags in the body and inflate the placeholder count. | Row 2: `Low. [[SITE FIX]] blank them` | Replace each with plain text pointing to Appendix G (no brackets). Row 2: `Low. Blank them (Appendix G, fix 6)`. Row 3: `Medium. Say "admissions" (fix 11)`. Row 4: `Medium. Show range and floor (fix 7)`. Row 5: `Medium. Relabel (fix 8); review as future work`. Row 6: `Medium. Reword (fix 9)`. Row 7: `Low. Cite (fix 12)`. Row 8: `Low. Add notes (fix 10)`. Row 9: `Low. Self-host (fix 14)`. Row 10: `Low. One-line note (fix 15)`. Row 11: `Medium. Tables and fixes (fixes 1-4)`. Row 12: `Low. Confirm with tutor (Section 4.2.4)`. Row 13: `Medium. Confirm licence (Section 2.4.7); add credits (fix 16)`. Row 14: `Low. Crop or replace (fix 15)`. |
| P2 | 321 | A TEAM check that the book can answer itself, and its premise contradicts §4.2.2 and Appendix B (optional screen capture, no audio). | `[[TEAM: confirm the consent script says participants may stop at any time, that no audio or screen is recorded, and that raw notes are destroyed after marking]]` | Delete the tag and state the facts: `The information sheet and consent form (Appendices A and B) say that participants may stop at any time, that no audio or face is recorded (screen capture without sound only with separate consent), and that notes are destroyed after marks are released.` |
| P3 | 317 | Duplicated SITE FIX (data tables, accessible names, contrast) in §2.4.5 and §4.1. | `[[SITE FIX: restore a compact data table per board; fix the 98 label-in-name and contrast hits]]` | Replace with plain text `Fixes 1 to 3 in Appendix G address both gaps.` and keep the tags in §4.1 (lines 602-603). |
| P4 | 581 | A SITE FIX for something the book itself says already meets WCAG AA. The plan defines SITE FIX as a change the team still has to make. | `[[SITE FIX: raise the tracker links, theme switch, nav disclosure buttons, Highlight buttons and Solutions pins to 44px (the `--tap` token); optional, AA already met]]` | Move the sentence to §5 "Future improvements" as item 9 (`Raise the tracker links, theme switch, nav disclosure buttons, Highlight buttons and Solutions pins to the 44px --tap size; WCAG 2.2 AA is already met.`) and delete Appendix G row 5. This also satisfies "nothing extra" in Appendix G. |
| P5 | 124, 331; 325, 647 | Duplicate TEAM checks (BITRE licence; tutor confirmation on ethics review). | see 3a | Keep line 331 and line 647. At line 124 delete the tag and keep the sentence `The BITRE workbooks' licence could not be confirmed, so we cite BITRE and do not redistribute the workbooks (Section 2.4.7).` At line 325 delete the tag and end with `... so the answer is needed before sessions begin (Section 4.2.4).` |
| P6 | 231, 1270 | Bracketed tag names inside backticks may be picked up by the exporter. | `tagged `[[SITE FIX]]`` / `tagged `[[SITE FIX]]` in this book` | `tagged SITE FIX` / `tagged SITE FIX in this book`. |
| P7 | 692 | The text states a figure that rests on an unopened book. | `We compare it with 68, the commonly quoted average SUS score (Sauro, 2011)` | Fine with the tag. If the check cannot be done, soften to `We compare it with 68, a commonly quoted average SUS score (Sauro, 2011; not independently checked)`. |

### 3c. Appendix G against the body

Body SITE FIX tags mapped to Appendix G rows (after de-duplication): 253 to 6; 266 to 7; 267 to 8; 282 to 9; 298 to 10, 11, 12, 13; 302 to 14; 304 to 15; 317 and 602 to 1; 317 and 603 to 2 and 3; 336 to 16; 449 to 3; 581 to 5; 604 to 4. All 16 Appendix G rows have at least one body tag and every body tag is covered. Findings:

| Line | Issue | Exact current text | Action |
|---|---|---|---|
| 1268-1286 | Row 5 is an optional item, not a required fix | `| 5 | Raise tracker links ... (optional) |` | Delete if P4 is applied; then renumber 6-16 to 5-15 and update the "fix" numbers used in P1. |
| 1268 | Row 13 says "(near the top)" and row 7 lists line numbers; both agree with `website/index.html` (lines 113, 144, 169, 342, 377, 388, 179, 198 checked) | n/a | No action. |
| 1270 | Introduction says "every website change tagged" | `This is the consolidated, de-duplicated list of every website change tagged `[[SITE FIX]]` in this book.` | Add: `Ten of the 16 are ethics or privacy fixes; six are accessibility fixes.` only if wanted; otherwise no change. |

No SITE FIX tag in the body is really a book-text fix. P2 (line 321) is the one TEAM tag that is.

---

## Check 4. Consistency and style

### 4a. Numbering, cross-references, figures

| Check | Result |
|---|---|
| Section numbering | Sequential: 1.1-1.2, 2.1-2.4 (2.4.1-2.4.7), 3.1-3.3, 4.1, 4.2 (4.2.1-4.2.9), 5. The heading `#### Summary of risks` (line 338) is unnumbered inside §2.4 |
| Cross-references | All 41 "Section x.y" references point to the right place (checked line by line). Appendix references A-H all resolve. |
| Figures | 1-24 are sequential and in order of appearance. Figures 1, 2, 7, 8, 9, 10, 15, 16, 17, 18, 19, 20, 21 are never mentioned in running text (only 3-6, 11-14, 22-24, and "7 to 9" inside §4.1 are). |
| Image files | All 15 image paths in the book exist. |

| # | Line | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|---|
| S1 | 338 | Unnumbered sub-heading in a numbered section | `#### Summary of risks` | `#### 2.4.8 Summary of risks` and add `2.4.8` nowhere else. |
| S2 | 166-170, 385-415, 463-473 | Figures not referred to in text | e.g. line 166 ends `...(`processing/VALIDATION.md`).` with Figure 1 caption at 168 | Add one sentence per group: after line 166 `Figure 1 shows the top-level canvas and Figure 2 the Chapter 3 metanode.`; after line 383 `Figures 7 to 9 show the Iteration 1 wireframes and Figure 10 its storyboard.`; after line 411 `Figure 15 shows the six frames and Figure 16 the built Chapter 3 board.`; after line 467 `Figures 17 to 20 show the Chapter 1, 2, 4 and 5 boards and Figure 21 the phone layout.` |

### 4b. Naming and terminology

| # | Line | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|---|
| N1 | 383, 530-552, 556-566 | Iteration/version naming: v1 = Iteration 1 and v3 = Iteration 3 are used interchangeably, "Iteration 2" has no "v2", the final site is called "v3" in §3 and "Iteration 3" in §4.1, and the sketch table calls them "Iteration 1 sketch (v1...)" and "Final sketch (v3)". | `The newspaper redesign (Iteration 3) was not audited when it was made` | Add as the second sentence of the §4.1 opening paragraph: `Iteration n produced site version vn (v1 = article site, v2 = linked boards, v3 = newspaper redesign, the final site); Iteration 0 was the Stand Up prototype. We use "Iteration" for the process and "v" for the site we show.` Then change `Final sketch (v3)` to `Final sketch (v3, Iteration 3)` and `Iteration 2 audit` stays. |
| N2 | 53 | Hospitalisations called people | `and that the people being hurt changed` | `and that the mix of road users and ages being admitted changed` |
| N3 | 667 | Task wording calls admissions people (the task text is read to participants; the site string is a SITE FIX) | `roughly how many people were admitted to hospital after road crashes in 2021` | `roughly how many hospital admissions followed road crashes in 2021` (T1 success criterion unchanged). |
| N4 | 671 | Deaths in hospital counted as people | `it counts only people admitted who died in hospital, not those who died at the scene` | `it counts only hospital admissions that ended in a death in hospital, not deaths at the scene` |
| N5 | 788 | Admissions attached to "people aged" | `cycling admissions among people aged 65–74 rose 138%` | `admissions of cyclists aged 65–74 rose 138%` |
| N6 | 429, 499 | Site strings that call admissions "person" or "people" are described without flagging | Line 499: `announcement "2016: … people admitted for every road death"` | Add `(site wording; see Section 2.4.4)` after the quoted announcement (line 429 already does this). |
| N7 | 411 | Awkward phrase | `against about 149 to 149 for non-Indigenous people` | `against about 149 in both years for non-Indigenous people` |
| N8 | 73, 789 | The pedestrian share 7.3% appears with no window while §3.1 (line 411) and §2.3 give 6.5% for 2016-21. T5 (line 671) gives the window. | Line 73: `pedestrians 7.3% of admissions but 26.4% of deaths in hospital`; line 789: `Pedestrians are 7.3% of admissions but 26.4% of deaths in hospital` | Line 73: `pedestrians 7.3% of admissions but 26.4% of deaths in hospital (2011–19)`; line 789: `Pedestrians are 7.3% of admissions but 26.4% of deaths in hospital (2011–19)`. |
| N9 | 49 vs 69-77 | Sam arrives with four questions; §1.2 lists six (Q1-Q6), including Q4 (2020), which Sam never asks | `arrives with four questions` | `arrives with the questions that Q1, Q2, Q3, Q5 and Q6 below turn into (Q4, the 2020 shock, is the one we added)` or simply `arrives with a few questions`. |

Terminology checks that passed: "Cyclist" (labels) against "cyclists" (prose) is explained at line 225; "First Nations" and "non-Indigenous" are used consistently (Indigenous only for the status field and the quoted sources); "admissions" and "hospitalisations" are used interchangeably but defined at line 47 and line 113; no "elderly", "victim" or "accident" outside quotes; first-person plural throughout (no "I"); Australian spelling throughout (the only -ize/-or forms are inside direct quotes, the `color-contrast` rule name, and "judgement", which is accepted in Australia); no marketing tone found.

### 4c. Contradictions between sections

| # | Line(s) | Issue | Exact current text | Exact suggested replacement or action |
|---|---|---|---|---|
| X1 | 321 vs 626-636 and Appendix B | §2.4.6 says no screen is recorded; §4.2.2 and Appendix B allow optional screen capture without audio | `no audio or screen is recorded` | Resolved by P2. |
| X2 | 321 vs 626-644 | Participant numbers | `Section 4.2 plans 5–6 adult volunteers` | `Section 4.2 plans six adult volunteers` |
| X3 | 323 vs 649 | Date certainty | see C8 | C8 |
| X4 | 477-489 vs 604-606 | §3.3 says all pointer actions have keyboard equivalents; §4.1 says the mobile menu was not tested by keyboard and 88 accessible-name mismatches exist | `2. **Every pointer action has a keyboard equivalent.** Each plot is reached with Tab.` | `2. **Every pointer action is designed to have a keyboard equivalent.** Each plot is reached with Tab.` and keep the audit sentence that follows (62 tab stops). Also add after "62 tab stops" `(the mobile menu was not tested by keyboard; Section 4.1)`. |
| X5 | 546-554 | The "before and after" for Chapter 3 compares different states: Figure 22 is the bed-days step, Figure 23 is the deaths-in-hospital step (confirmed by viewing the PNG: headline "Pedestrians are 1 in 14 of the injured..."), and Figure 24 is "same state as Figure 23" | `*Screenshots.* Figure 22 shows the Iteration 0 prototype, Figure 23 the Iteration 2 board, and Figure 24 the v3 board in the same state as Figure 23.` | `*Screenshots.* Figure 22 shows the Iteration 0 prototype (bed-days step), Figure 23 the Iteration 2 board (deaths-in-hospital step) and Figure 24 the v3 board in the same state as Figure 23; the Iteration 0 and 2 images therefore show different measures and are compared on layout, not on values.` |
| X6 | 671-676 vs 266 | T9's success criterion repeats the site's "57–76%" headline that §2.4.2 calls an overclaim (25% floor omitted); §5 finding 5 gives 25-76% | `after population and recording checks, 57–76% of the rise remains.` | `after population and recording checks, the site headline says 57–76% of the rise remains (Check 04 headline as built; Section 2.4.2 gives 25% to 76% across all corrections). If fix 7 is made before the sessions, accept the revised wording.` |
| X7 | 275-282 vs 417 vs 609 | None found: §3.1 and §5 consistently say the causal lines are listed in §2.4.3, which agrees with it. §5 verdict agrees with §2.4 conclusion ("acceptable for classroom assessment ... not yet ready for wider public release"). | n/a | No action. |
| X8 | claims of "fixed" for SITE FIX items | None found. Every statement about the site (lines 429, 440, 499, 604-606) describes the current state and the book says at lines 231 and 1270 that nothing was changed. | n/a | No action. |
| X9 | 1263 vs 819 etc. | Meta-text addressed to the assembler or team remains | `APA 7th edition; alphabetical within each group. In the Word version, apply a 1.27 cm hanging indent to every entry.` (line 819); `(Add rows as needed, ordered by priority score.)` (line 768); `print Appendices A, B, C (task cards), E and F for each session; Appendix D is filled in by the note-taker. Fill the bracketed fields before printing (...)` (line 1055) | Line 819: `APA 7th edition.` (hanging indent belongs in the exporter). Line 768: delete the line. Line 1055: keep the first sentence (it describes the appendices) and delete `print Appendices A, B, C (task cards), E and F for each session; Appendix D is filled in by the note-taker. Fill the bracketed fields before printing (` ... `).` or move it to Appendix C's materials line. |
| X10 | 231, 262-304 | References to internal planning files in a university document | `(E4; `GAPS.md` item 8)` (line 276); `(E4)`, `(E5)`, `(E3)`, `(E6)` | Line 276: `(ethics check E4)`. The codes E1-E6 are defined at line 231; add `, listed in `report/design_book/ethics/ETHICS_EVIDENCE.md` and Appendix H` there. Also line 538 `recorded in `CLAUDE_CONTEXT/DASHBOARD_PLAN.md`` is acceptable as an evidence pointer; consider `recorded in the project log (`CLAUDE_CONTEXT/DASHBOARD_PLAN.md`)`. |

---

## Check 5. Length and readability

### 5a. Words per section (body text only, tables and captions excluded; second figure = table words)

| Section | Words | Table words | Comment |
|---|---|---|---|
| 1.1 | 504 | 0 | |
| 1.2 | 200 | 200 | |
| 2.1 | 640 | 281 | |
| 2.2 | 531 | 267 | |
| 2.3 | 795 | 170 | |
| 2.4 (intro) | 176 | 0 | |
| 2.4.1 | 347 | 122 | |
| 2.4.2 | 446 | 0 | |
| 2.4.3 | 350 | 0 | paragraph at line 274 is 196 words |
| 2.4.4 | 124 | 127 | |
| 2.4.5 | 230 | 108 | duplicates §4.1 |
| 2.4.6 | 218 | 0 | duplicates §4.2.4 |
| 2.4.7 | 66 | 226 | |
| Summary of risks | 100 | 484 | |
| 3.1 | 1,673 | 0 | heaviest; paragraphs at lines 417 (201 words) and 419 (330 words) |
| 3.2 | 1,135 | 353 | |
| 3.3 | 251 | 1,102 | |
| 4.1 | 1,221 | 401 | |
| 4.2.1-4.2.9 | 156 + 353 + 179 + 440 + 89 + 194 + 274 + 62 + 195 | 216 + 775 + 54 + 965 | |
| 5 | 641 | 0 | |
| Total body | about 11,590 | about 5,750 | Title page says about 11,950; the difference is the counting rule (I excluded bullet-less tables, captions and placeholders but included bullets). |

Paragraphs over 180 words: line 274 (196), line 417 (201), line 419 (330).

### 5b. Issues and cut suggestions

| # | Line | Issue | Exact current text (start) | Exact suggested action |
|---|---|---|---|---|
| L1 | 419 | A 330-word paragraph that is a list of about 60 citations. Unreadable; it exists only so that the 56 website references are cited. | `*Sources quoted on these pages.* The Chapter 3 caption and the Solutions page quote pedestrian fatality risk of about 5% at 30 km/h (Hussain et al., 2019), ...` | Replace the paragraph with one sentence and a compact three-row table (keeps every citation, easier to read): `*Sources quoted on these pages.* The pages quote or draw on 56 outside sources, all listed under "Sources quoted on the website" in the References and grouped below.` Table columns `Page or claim | Sources`. Rows: `Pedestrian fatality risk and 2025 road deaths | Hussain et al., 2019; Commonwealth of Australia, 2021 (see C6); BITRE, 2025b`; `Personal Risk Guide cards | Cicchino (2022); Keay et al. (2012); Kwan and Mapstone (2006); Richmond et al. (2014); Sherrington et al. (2019); Teschke et al. (2012)`; `Measure dossiers and cost figures | [the remaining measure sources, as in the current paragraph]`; `2031 outlook and emerging risks | ABS (2023); ACCC (2026); FCAI (2026); Monash Lens (2025); St Vincent's Hospital Sydney (2026); UNSW Newsroom (2026)`; `Behind the Data and Chapter 3 vehicle fronts | ABS (2018); AIHW (2013); Robinson et al. (2026)`. Moving the list into a table also keeps it out of the narrative flow. |
| L2 | 417 | The "Supporting pages" paragraph (201 words) repeats the four checks already listed at lines 369-373. | `**Supporting pages: Behind the Data and Solutions (context, not core findings).** The two other pages give context for the investigation. *Behind the Data* holds four checks that we ran ...` | Cut the sentence `*Behind the Data* holds four checks ... affects Chapter 5.` (the four checks are listed in the Information architecture list at line 371) and write `*Behind the Data* (four statistical checks, Section 3.1 above) has its own linked chart panels (Section 3.3).` Saves about 55 words and meets the "one brief subsection" instruction. |
| L3 | 274 | 196-word paragraph mixes six sources. | `The guidance is uneven. Injury Matters (n.d.) lists "accident" as incorrect ...` | Split after `(AP Stylebook, as cited in Schmitt, 2016), so we do not say the word is banned.` into a second paragraph starting `An experiment found that ...`. |
| L4 | 395 and 401 | The v1 to v3 contrast is written three times in §3.1 (lines 391, 395, 401) and again in the §4.1 table (lines 558-566). | Line 395: `v1 had one 680px column with 14 single figures, a "What to know" box and a Methods section; v3 pairs a main chart with a supporting chart per chapter, moves caveats into each board's source line and moves the statistical checks to a separate page.` Line 401: `v1 Chapter 3 had a three-step stepper over three stacked figures; v3 has a two-way switch (Deaths in hospital | Days in hospital) and a road-user select over two side-by-side panels.` | Delete both sentences; the §4.1 table already carries them. Saves about 85 words. |
| L5 | 300-318 vs 577-606 | §2.4.5 "Access as fairness" table repeats the §4.1 v3 audit table row for row (98 node-hits, 88 and 10 split, 62 tab stops, no overflow, no data table, no screen-reader testing). | `| axe WCAG A/AA | Not zero: 98 node-hits over 2 rules. ...` (lines 308-315) | Delete the table and the paragraph after it, and write: `Our audit of 4 December 2026 (`report/design_book/audit/A11Y_AUDIT_V3.md`; axe-core 4.14.1, 12 runs; Deque Systems, 2026) found 98 axe node-hits over two rules, no data-table alternative and no screen-reader testing (Section 4.1). Readers who browse by screen reader or use only the keyboard cannot read the numbers as a table. We make no legal claim under ...` (keep the last sentence, with C9). Saves about 170 words. |
| L6 | 319-326 vs 645-660 | §2.4.6 and §4.2.4 quote the same Swinburne and National Statement material, with the same TEAM tag, in near-identical wording. | Lines 323-325 and 647-649 | Keep the full text in §4.2.4. Replace lines 323-325 with: `Section 4.2.4 sets out the safeguards and the open question of ethics review: Swinburne's pages say educational exercises "do not usually require review" but do not rule on our test, and the National Statement edition needs confirming. The sessions are our judgement of low risk, nothing more.` Keep the citation `(Swinburne University of Technology, n.d.-b)` for the quote. Saves about 150 words. |
| L7 | 115-122 vs 247-253 | §2.1 item 4 and §2.4.1 both give the n.p. counts and the unsuppressed national cells. | §2.1: `BITRE's national raw file is not suppressed: it reports counts of 1 to 4 in its most detailed cells, and we publish only sums of those cells (Section 2.4.1).` | Keep (it is a pointer). No cut needed. |
| L8 | 433-443 vs 296-298 | §3.2 "Graphical integrity" (counts not rates, zero baselines, breaks, uncertainty) overlaps the §2.4.4 table. | Both | Keep §3.2 as the design statement. Shorten §2.4.4 to the two paragraphs that are about harm (the "Residuals" paragraph) and drop the table or reduce it to the four rows `Baselines`, `Non-zero axes`, `Counting breaks marked`, `Uncertainty`. Saves about 60 words. |
| L9 | 217-225 vs 530-536 vs 799 | The 463-node KNIME rebuild is told in §2.3 (challenge 4), §4.1 (Iteration 0) and §5 (lessons). | `**Scale of the workflow.** Our first KNIME build grew to 463 nodes and 16 output files and became impossible to read.` | Keep in §2.3; in §4.1 shorten to `and the KNIME workflow had grown too large to read (Section 2.3)`; keep §5. Saves about 20 words. |
| L10 | 14 | Word count claims about 11,950; my count is about 11,590. | `**Word count:** ≈11,950 words` | After the cuts in L1-L6 (about 600 words) the count falls to about 11,000. Recount at export (the `[[FINAL]]` tag already covers it); until then write `≈11,600`. |

---

## Priority list for the fixer

1. C6 (NRSS contradiction), C1 and C2 (a/b swaps), C3 and C4 (n.d. order), C7, C8, C13.
2. P1, P2, P3, P4, P5 (placeholder clean-up) and N1 (iteration naming sentence).
3. X2, X4, X5, X6, N2 to N8 (wording and consistency).
4. L1 to L6 (length).
5. S1, S2, C9 to C12, C14 to C20 (polish).
