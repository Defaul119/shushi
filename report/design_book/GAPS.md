> **Status 2026-12-04:** superseded by `DESIGN_BOOK.md` (final draft; plan + log in `FINISH_PLAN.md`). Book-side items DONE: 3 (v3 a11y audit, `audit/A11Y_AUDIT_V3.md`), 6 (new EDA figures from final data), 7 (v3 wireframes + storyboard), 9 (licences researched; BITRE still unconfirmed → TEAM tag), 12 (references), 13–14 (112 nodes; 117,919 rows), 17, 18 (noted). Ethics section 2.4 added. Still open, as placeholders: 1 usability sessions, 4 title-page details, 5 screenshots, 10 Mercury URL, 11 tutor feedback. Website-side items (2 tables, 8 copy, photo credits, fonts…) are listed in the book's **Appendix G** and were not changed (user decision).

# Design Book: gaps the team must close

Ordered by priority. Placeholders in `DESIGN_BOOK_DRAFT.md` are marked `[[TODO: …]]` or `[[SCREENSHOT NEEDED: …]]`.

## Must do before submission

1. **Run the usability evaluation (Section 4.2).** The protocol is written (5–6 think-aloud participants, tasks T1–T10, SUS), but no sessions have been run. Fill in the results tables, mean SUS, the problems with severity ratings, and the changes made, with before/after screenshots. Confirm the unit's consent and ethics requirements first.
2. **Restore the "Show the numbers" data tables.** They were each chart's text alternative in Iterations 1 and 2 (`Viz.fillTable`), but the v3 newspaper redesign removed them. No `board-tables` markup is in `index.html`, and no `fillTable` call is in `js/charts/ch1–ch5.js`. The book currently reports this as an open issue.
3. **Re-audit v3 for accessibility.** The last full audit (0 axe violations, keyboard, 200% zoom, 44px targets) was on Iteration 2 (28 Nov). Since then, the 1 Dec editorial redesign changed the palette, fonts, navigation and photos. Re-run axe at 375 and 1280 in light and dark, the keyboard walkthrough, contrast (including `--context` #737B86 at 4.3:1 and dark tokens) and the overflow checks.
4. **Title page details.** Student names and IDs, tutorial day and time, semester, and the final word count.
5. **Screenshots.** Take them of the v3 site (Figures 9, 11–15 and 18; Figure 18 should match the state of Figure 17 for a before/after pair) and of the KNIME GUI (Figure 1, the top-level canvas, executed; Figure 2, the Ch3 metanode). The brief requires a KNIME workflow screenshot.
6. **Restore the EDA and before images.** These are only on `origin/main` and are deleted in the working tree: `report/figures/screenshots/eda/*.png` (Figures 3–5) and `report/figures/screenshots/web/1280_05_burden.png` (Figure 16). Check that the EDA images' labels match the final windows. They pre-date the 27 Nov rebuild; for example, early EDA pooled deaths over 2011–21, while the final windows are 2011–19.
7. **Update or re-caption the wireframes.** `report/figures/wireframes/*` and `report/figures/storyboard/*` show the v1 article layout (14 figures, "What to know" boxes, a three-step Ch3 stepper, data tables). Either draw a v3 wireframe (masthead, section tracker, one board with A/B panels) or caption the existing ones clearly as v1.
8. **Website copy integrity (v3).** Several "story turn" and Verdict statements are causal or come from outside the data, and the brief puts the emphasis on insights from the hospitalisation data itself. Mark these as context, or soften them:
   - Verdict headline: "Safer cars solved half the road toll".
   - Ch1: "policies that cut deaths … left the vast non-fatal bulk untouched".
   - Ch5 "57–76% of the decade's count rise remains real". `DATA_CHECKS.md` gives 76% after population growth only, 57% after the identification correction, and 25% under the most generous stacking. The site omits the 25% floor.
   - Ch3 impact-speed figures (Hussain et al. 2019) are literature and need a visible citation.

   HANDOFF.md also lists the Ch5 headline as differing from the approved one.
9. **Licences.** The BITRE hospitalised-injury licence and the ARDD licence (recorded as CC BY 3.0 AU) are unverified (`data/supplementary/SOURCES.md`). The photos are CC BY / CC BY-SA, so check that attribution is visible on the site, not only in `img/photos/CREDITS.md`.
10. **Deploy to Mercury and commit.** Usability sessions should run on the deployed URL (add it to the title page). The v3 site, `knime/` (including `BeyondTheRoadToll.knwf`), `processing/knime/` and `report/LAYOUT_SPEC.md` are untracked or uncommitted on branch `3-clean-validate-data`.

## Should do

11. **Tutor and peer feedback.** None is recorded in the repository. If feedback was given at Stand Up 1 or 2 (or in tutorials), add it to Section 4.1 with what changed. Section 4.1 currently uses only internal team feedback quoted from `CLAUDE_CONTEXT/DASHBOARD_PLAN.md` and HANDOFF.md (30 Nov).
12. **References.** The design and evaluation works listed (Munzner, Tufte, Segel & Heer, Bostock et al., Brooke, Bangor et al., Nielsen & Landauer, Wilson, WCAG 2.2) are real, but none is cited anywhere in the repository. Keep only those the team actually consulted, and add access dates. Copy into the References the outside sources the website quotes; the full lists are in `report/research/SYNTHESIS.md` §7 and `SOLUTIONS.md`.
13. **Node-count inconsistency.** `report/STORYBOARD.md` (Methods box) says "102 nodes in 6 sections", but `processing/VALIDATION.md` and HANDOFF say 112 native nodes plus 6 metanodes. The book uses 112. Fix STORYBOARD and any on-site methods text.
14. **Raw row count.** The book gives the national `raw` sheet as range A1:M118048 (about 118,000 rows, 13 columns), read from the xlsx dimension tag. HANDOFF §4 says 117,919 rows. Confirm the exact count in KNIME (Excel Reader output) and use one number.
15. **Decide the role of the Solutions and Behind the Data pages.** The brief says supplementary literature and data are only for context. Consider stating this on those pages, and keep them out of the main assessment narrative unless they are needed.
16. **External font request.** `index.html` loads Newsreader and Public Sans from Google Fonts, which contradicts the earlier "no CDN at runtime" rule in `website/README.md`. Self-host the fonts, or accept the request and update the README.
17. **Smaller differences between sources, all resolved in favour of `DATA_CHECKS.md` / `KEY_NUMBERS.md`:**
    - Remote First Nations per-person rise: 41% (DATA_CHECKS summary) against 40.9% (causes.html; DATA_CHECKS table 5.4).
    - Early pre-design numbers (6.6% pedestrian share; April 2020 = 2,369) were superseded by 6.5% and 2,357.
    - "1 in 4" is a round-up of 26.4% (1 in 3.8).
18. **Known polish items still open (QA_TODO.md).** Use the singular "Cyclist" label everywhere; fix Ch3 panel-B value labels touching the zero line near 0.
