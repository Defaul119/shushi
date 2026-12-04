# Wireframes v3 (Design Book 3.1, final structure)

Files: `v3_page_overview_desktop`, `v3_board_desktop`, `v3_page_overview_mobile`, `v3_site_map`, `v3_storyboard` (each `.svg` and `.png`). Same visual language as v1: grey = structure, blue = interactive controls, orange = callouts, chart shapes illustrative. Drawn from the live markup of `index.html`, `causes.html`, `solutions.html`, `causes-solutions.html` and the CSS and JS they load.

## Figure A. v3 page overview, desktop 1280px (`v3_page_overview_desktop`)
**Purpose.** Shows the whole Investigation page as built: masthead and reading-progress bar, sticky section tracker, hero, five collapsed boards, verdict, footer.
**Key decisions.** The page is now a sequence of equal-width boards, each with the same parts, instead of one narrow article column. The hero gives the argument in three numbers and a five-step roadmap before any chart. The tracker (01 Paradox to 05 Equity, then Verdict) stays in view so the reader always knows where they are. The theme switch lives in the tracker row. Text sits in a 720px column; boards break out to 1,140px.
**Changed from v1 and why.** v1 had one 680px column with 14 single figures, a "What to know" box and a Methods section. The v3 design pairs a main chart with a supporting chart per chapter, moves the caveats into each board's source line, and moves the statistical checks to a separate page (see Section 4.1 for the recorded reasons).
**Caption.** *Figure 9. Final v3 structure of the Investigation page at 1280px (wireframe): masthead with reading-progress bar, sticky section tracker, hero with stat rail and roadmap, five two-panel boards, verdict and footer.*

## Figure B. One board in detail, desktop (`v3_board_desktop`)
**Purpose.** Shows the repeating unit of the site, using Chapter 3: part label, headline, two topic paragraphs, photograph, Explore bar with controls and "Showing: …" chip, Chart A and Chart B at the real 6:6 split, source line and story turn.
**Key decisions.** Controls sit directly above the charts they change. One control change redraws both panels, flashes them briefly and rewrites the chip, so cause and effect stay in one view. Chart A holds the main evidence; Chart B holds the supporting "why" view. In Chapter 3, hover, tap or focus on a bar opens a tooltip only. Clicking a road-user row in Chart A sets the road user for Chart B, the same as the select.
**Changed from v1.** v1 Chapter 3 had a three-step stepper over three stacked figures. v3 has a two-way switch (Deaths in hospital | Days in hospital) and a road-user select over two side-by-side panels.
**Caption.** *Figure 10. Wireframe of one v3 board (Chapter 3) at 1280px, with the linked interaction: either control redraws Chart A and Chart B; selecting a row in Chart A sets the road user in Chart B.*

## Figure C. v3 page overview, mobile 375px (`v3_page_overview_mobile`)
**Purpose.** Shows the single-column phone layout and how the navigation and tracker behave on a phone.
**Key decisions.** Below 720px the navigation sits behind a Menu button and opens as an inline list. The section tracker is a swipe strip. Below 720px the header is not sticky, so the strip scrolls away with the page (the progress bar stays fixed); readers return to the roadmap or the Menu to jump. Panels stack with Chart A above Chart B below 980px, so phones and portrait tablets always read evidence first, support second. Controls go full width with 44px touch targets.
**Changed from v1.** v1 used a swipeable pill bar that stayed at the top. v3 replaces the stacked figures with stacked panels and adds the menu and its inline flyouts.
**Caption.** *Figure 11. Wireframe of the v3 Investigation page at 375px: Menu button, swipeable tracker, stacked hero, a board with controls above Chart A and Chart B, and the stacked verdict cards.*

## Figure D. Site map (`v3_site_map`)
**Purpose.** Shows the three pages, their sections, and how readers move between them.
**Key decisions.** The masthead and footer link all three pages, so any page is one click from any other. The Investigation page is the main path and ends with cards to Solutions and Behind the Data. `causes-solutions.html` is a legacy redirect with no content: any of the hashes `#causes-section`, `#c1`, `#c2`, `#c3`, `#c4` go to `causes.html` with that hash; every other address goes to `solutions.html` (the default), keeping its hash.
**Changed from v1.** v1 was one page with a Methods section. v3 has three pages; the old combined page was split and now redirects.
**Caption.** *Figure 12. Site map of the final site: Investigation, Solutions and Behind the Data, with their section anchors, shared navigation, and the redirect from the former combined page.*

## Figure E. Storyboard, six frames (`v3_storyboard`)
**Purpose.** Follows Sam, an everyday Australian reader, through the interactions that exist in v3: land on the hero, jump with the tracker, change a board control, tap a mark for a tooltip, switch to per 100,000, open Behind the Data. Each frame gives user action, system response and what Sam learns.
**Key decisions.** Every frame uses an interaction confirmed in the code (`shell.js`, `common.js`, `ch3.js`, `ch5.js`). The per-100,000 frame uses Chapter 5, where per 100,000 is the default and Index is the alternative, so Sam tries Index and then returns to rates. Numbers (35 per death; 6.5% and 13.1%; 145 to 226 and 149) come from the page's own data fills. In frame 4 the tooltip text is indicative of the content, not the exact wording.
**Changed from v1.** v1 had eight frames, including "Show the numbers" tables that are not in the build. v3 has six frames and adds the tracker and the Behind the Data hand-off.
**Caption.** *Figure 13. Interaction storyboard for v3: six frames showing Sam's user action, the system's response and what Sam learns.*

(Figure numbers here are proposals; renumber to fit the Design Book. The existing Figure 9 placeholder for a Ch3 screenshot and the Figure 10 storyboard slot can take these, with v1 figures kept as 6 to 8 and the old storyboard as an iteration-1 figure.)

## Replacement text for Section 3.1 "Wireframes" (replaces the paragraph, Figures 6 to 10 block and the [[TODO]])

**Wireframes.** We drew wireframes twice. The first set, **Iteration 1 (v1, 27 Nov)**, was drawn for the first article version of the site as low-fidelity SVGs. Grey shows structure, blue shows interactive controls, and chart shapes are illustrative. It fixed the decisions that carried through to v3: headlines that state findings, controls directly above their chart, caveats beside the claim they qualify, and a mobile-first layout at 375px. Section 4.1 records how the layout then moved from 14 single figures to five two-panel boards. The second set shows the **final v3 structure** and was drawn from the finished markup: the masthead and sticky section tracker, the hero, the repeating board with its Explore bar and linked Chart A and Chart B, the mobile layout, and the three-page site map.

**Figure 6.** Iteration 1 (v1, 27 Nov): wireframe, whole page, desktop 1280px — `report/figures/wireframes/00_page_overview_desktop.png`
**Figure 7.** Iteration 1 (v1, 27 Nov): wireframe, whole page, mobile 375px — `report/figures/wireframes/00_page_overview_mobile.png`
**Figure 8.** Iteration 1 (v1, 27 Nov): wireframe, Chapter 3, desktop — `report/figures/wireframes/ch3_desktop.png`
**Figure 9.** Final v3 structure: wireframe, whole Investigation page, desktop 1280px — `report/figures/wireframes/v3_page_overview_desktop.png`
**Figure 10.** Final v3 structure: wireframe of one board (Chapter 3), with the linked interaction — `v3_board_desktop.png`
**Figure 11.** Final v3 structure: wireframe, whole page, mobile 375px — `v3_page_overview_mobile.png`
**Figure 12.** Final v3 structure: site map and redirect — `v3_site_map.png`

(The screenshot of the built Chapter 3 board stays as its own figure in 3.2; renumber later figures to suit. The storyboard paragraph that follows should use `v3_storyboard.png` as the final storyboard and describe six frames, not eight.)
