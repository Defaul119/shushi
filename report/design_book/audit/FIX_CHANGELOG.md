# CHANGELOG: T10c fixes applied to fix/DESIGN_BOOK.md

Original kept at fix/tools/DESIGN_BOOK.orig.md. Edit scripts: fix/tools/b1.py to b5.py (each replacement asserted to match exactly once). IDs: QN = QA_NUMBERS (A/B/C/D sections), QS = QA_STRUCTURE.

## Applied (about 110 edits)

### Numbers and claims (QA_NUMBERS)
- A1, A2 (+ line 560 table): every panel breakpoint "1,100px" is now 980px (3.1 Layout, Fig 13 paragraph, 4.1 sketch table). Figure captions left as they are.
- A3: phone controls "about 40px" now "44px tall (the `--tap` token)".
- A4: metanode renamed to "Ch3 Severity profiles" (Fig 2 caption).
- A5: n.p. wording now "265 and 70 suppressed table rows ... so 530 and 140 cells" in 2.1 item 4 and the 2.4.1 table (state/First Nations row).
- A6: 12-CSV note rewritten (7 chapter files + 5 research files; the 302 cells sit in national-derived files) in 2.4.1 table; risk-table row 1 reworded.
- A7, A8, A9: index.html line refs corrected (376, 377, 391; 376 for "raise crash risk" in 2.4.3 and risk row 6; App G row "causal lines" 179, 198, 376, 388); "problem" removed from the site-wording claim.
- A10, A11: data-fill claim narrowed (most topic-sentence and several panel-title numbers; typed numbers listed); "drift detected on load".
- A12: cyclist-growth sentence replaced with the proportional-versus-absolute version.
- A13: "by July" now "by June (3,024 against 2,940 to 3,206)".
- A14: transition timing "350 to 450ms (default 400ms; CSS token 320ms)".
- A15: word count recounted (see below).
- A16: Fig 3 caption: neither y-axis starts at zero.
- A17, C1, C5, N8: windows added to every 7.3% (Q3 row, T5 criterion, Section 5: "both 2011-19"; chart-title example); Fig 4 "What we noticed" now states windows and explains 7.3% (2011-19, cases including deaths) against 6.5% (2016-21 hospitalisations, discharged alive).
- A18: untraceable items left as they are (cannot be fixed by editing).
- C2: "flat at about 152-154" replaced by "152.3 in 2011 and 153.8 in 2021".
- C3: Section 5 finding 5 now says "same level ... on the back-cast population estimates used here".
- D (overclaims) lines 47, 53, 117 (+ BITRE 2023e citation), 198, 253, 788, 790 (+ Q4), 791: neutral rewrites applied.

### Citations, placeholders, consistency (QA_STRUCTURE)
- C1, C5: Swinburne n.d.-a/-b swapped in references and in-text (2.4.6 and 4.2.4); author added to "cannot retrospectively grant"; "[e]thical", "[e]ducational", "[c]onsent" capital fixes at 4.2.4.
- C2: Creative Commons a/b swapped (3.0 AU = a, 4.0 = b) in references and 2.4.7.
- C3, C4: ABS n.d. and Austroads n.d. moved before dated entries.
- C6 (+ ruling): NRSS no longer cited as a source. 3.1 sources paragraph now says the Solutions page also names the Strategy, which we could not open, so only Hussain et al. (2019) is cited for 5/13/29%. NRSS reference entry deleted (now uncited). Verified on website: solutions.html:317 cites "Hussain et al. 2019; NRSS 2021-30".
- C7: National Statement now cited as "as described by Curtin University (n.d.)" in 2.4.6.
- C8: hedged date wording (both pages we opened; one search result differed; nhmrc.gov.au not opened) used in 2.4.6 and 4.2.4.
- C9: Disability Discrimination Act 1992 (Cth) added to References (URL from ETHICS_SOURCES G3).
- C10, C11: "as cited in Schmitt", "as quoted in Dizikes".
- C12: "as cited in CASRAI"; AIATSIS reference entry deleted.
- C13: unit-brief quote now cited (Swinburne University of Technology, 2026); reference entry added (title from requirement.md; author assumed to be Swinburne for the unit).
- C14, C15: "section" for "chapter"; Tufte sentence rewritten.
- C16: Walter (2016) page range pp. 79-98 verified from the ANU Press chapter PDF (chapter 5 starts at page 79, 20 pages).
- C17: Walter (2026): page title checked (the page is "Aboriginal and Torres Strait Islander perspectives on data", the article is Walter's "Indigenous Data Sovereignty in Australia", July 2026); entry now names the container page.
- C19: "Retrieved December 4, 2026, from" added to the ABS web pages, Injury Matters, Curtin, Maiam nayri Wingara, iRAP, CASRAI, Creative Commons x2, Wikimedia x2, Swinburne x2 (ETHICS_SOURCES: access date for every entry 2026-12-04).
- P1: 12 bare tags in the risk table now carry pointers, in the ruling's form: "[[SITE FIX]] (App. G #n)" and "[[TEAM]] (see Section x)" (App. G numbers use the new numbering below). These 14 pointer tags (12 SITE FIX, 2 TEAM) are bare tags with a pointer; they are counted separately below.
- P2, X1 (+ ruling): the consent-script TEAM tag is gone; the book states the facts. "No audio, face or screen recorded; written notes only" is now used in 2.4.6, 4.2.2, Appendix A, Appendix B (optional screen box removed), Appendix C script and Appendix D (screen consent line removed).
- P3: 2.4.5 SITE FIX replaced by "Fixes 1 to 3 in Appendix G address both gaps"; tags kept in 4.1.
- P4 (+ ruling): optional 44px item retagged as a plain "could improve" sentence in 4.1 and moved to Section 5 as item 9; Appendix G row 5 deleted, rows 6-16 renumbered 5-15; risk table, 4.2.5 (X6) and 2.4.5 pointers use the new numbers; Section column of rows 1-3 matched to where the tags actually sit.
- P5 (+ ruling "keep the first"): BITRE-licence TEAM tag kept at 2.1 (first); the 2.4.7 copy is now a cross-reference. The tutor/ethics-review TEAM tag: after L6 the 2.4.6 copy no longer exists, so the single remaining tag is the one in 4.2.4.
- P6: bracketed tag names in backticks removed (2.4 intro, Appendix G intro).
- Duplicate SITE FIX for `.pin-code` (3.2 and 4.1): 4.1 now cross-refers to Section 3.2 / Appendix G #3.
- S1: "2.4.8 Summary of risks". S2: in-text references added for Figures 1-2, 7-10, 11-14 group, 15, 16, 17-21.
- N1 (+ ruling): 4.1 opening defines Iteration 0, Iteration 1 (v1, 27 Nov), Iteration 2 (28 Nov) and v3 (1 Dec); "Iteration 3" replaced by v3; no "v2" anywhere; 3.1 points to the definition at first use of v3.
- N2, N3 (task wording and Appendix C card), N4, N5, N6, N7, N9: applied as written (N9 reworded to "four questions answered by Q1 to Q3, Q5 and Q6; Q4 is one we added").
- X2 and ruling: "five or six (P1-P6)" in 2.4.6, 4.2.2 and 4.2.3 (tables stay "n/6", with a note that counts are read against the number who take part).
- X4, X5, X6: applied. X9: meta-text removed (hanging-indent sentence, "Add rows as needed", print instructions). X10 line 276: "(ethics check E4)".
- L1 + ruling: 330-word sources paragraph split into an intro and four bullets (55 sources, every citation kept; grouping is by topic and stated as ours). L2, L3, L4, L5 (2.4.5 table and paragraph replaced), L6 (2.4.6 shortened, full text kept in 4.2.4), L9 applied. No paragraph over 180 words remains.
- 2.1 table: added "Update frequency" column; record counts added from the workbooks (state `raw`: 3,835 table rows in five blocks of 176, 1,371, 352, 1,232, 704; First Nations `raw`: 1,187 rows in blocks of 264, 351, 264, 132, 176; neither is a tidy table). Prose: "periodic BITRE release; this project uses the September 2023 release".
- 1c line 153: "Normalisation and derived variables" (per-100,000 and index described as normalisation).

## Skipped, with reasons
- QS 1c programming-references sentence and any D3/MDN/ARIA entries: the team's consultation of such pages cannot be verified, and the text does not cite them for a decision; D3 and WCAG 2.2 are already cited. None added.
- QS C16 Correll CHI '19 paper number, C18 AIHW URL, C20 locators: could not be verified (the AIHW www host and the pp mirror were not fetchable; locator headings not confirmable). Left as is.
- QS L8 (shrink the 2.4.4 integrity table): the table carries the file-line evidence and tables are outside the word count. L7: reviewer said no action. L10: replaced by the recount.
- QS P7 (soften Sauro): reviewer said fine with the existing TEAM tag.
- QS N1 "Final sketch (v3, Iteration 3)": dropped because "Iteration 3" is retired by the ruling.
- QN A2/A3 wireframe PNG callouts and the wireframe figures: images corrected separately (per ruling).
- QN data-file side finding (`np_cells`) and the A11Y_AUDIT summary-row bug: source-file issues, not book text.

## Final checks (fix/tools/check.py)
- Word count (Sections 1-5 body; excludes title page, TOC, headings, tables, captions, placeholders, references, appendices): about 11,978; title page now reads "about 11,980 words [[FINAL: recount after placeholders are filled]]".
- Placeholders: USABILITY RESULT 162; SITE FIX 27 (15 with a description, mapping one-to-one to the 15 Appendix G rows, plus 12 pointer tags in the risk table); TEAM 14 (incl. 2 pointer tags); SCREENSHOT 14; URL: Mercury 3; FINAL 2; [[TODO 0.
- "1,100px": 0; "Iteration 3": 0; " v2": 0.
- Figures 1-24: all referenced in body text.
