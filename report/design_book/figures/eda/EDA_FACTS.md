# EDA facts for Design Book sections 2.1 to 2.3

Scripts: `facts1.py`, `facts3.py`, `facts3b.py`, `make_eda_figures.py` (all in this folder; repo untouched).

## Part A. Facts

### A1. Row counts (sheet `raw`)
Proof: `facts1.py` (pandas `read_excel(sheet_name="raw")`; XML `<dimension>` read by unzipping the xlsx).
- National file: **117,919 data rows x 13 columns** (header excluded). The sheet's declared range `A1:M118048` is only the formatted extent: it includes 128 trailing empty rows (118,048 - 1 header - 117,919 = 128). No fully blank rows inside the data (`dropna(how="all")` removes 0).
- After the Cause = "Traffic" filter: **86,140 rows** (others: Medical events 8,405; All other trauma 7,617; Non-traffic 6,086; Unknown traffic 5,554; Other transport 4,117).
- Definitive number for the book: **117,919 rows (86,140 after the Traffic filter)**. The draft's "about 118,000" is acceptable only if "A1:M118048" is dropped; recommend "117,919 rows x 13 columns".
- State file: has a `raw` sheet, 1,373 x 38 cells as read with no header (row 1 holds five block titles, then column headings; side-by-side blocks, not a tidy table). Other sheets: Cover, Index, T1-T5.
- First Nations file: `raw` sheet 353 x 39 cells, same side-by-side structure. Other sheets: Cover, Index, T1-T5.
- National file other sheets: Cover, Index, T1, T2, T2.1, T2.2, T3, T3.1, T4, raw.

### A2. KNIME node count
Proof: counted `NativeNode`/`MetaNode` entries in each `workflow.knime` under `knime/BeyondTheRoadToll/`.
- Top level: 5 native (Excel Reader, Row Filter, Missing Value, Column Renamer, Math Formula) + 6 metanodes.
- Metanodes: Population and road deaths 10, Ch1 9, Ch2 14, Ch3 26, Ch4 20, Ch5 28 (no nested metanodes).
- **Total 112 native nodes + 6 metanodes** (5+10+9+14+26+20+28 = 112). The draft is correct.
- Inconsistent mentions (grep over report/, website/, processing/, CLAUDE_CONTEXT/):
  - `report/STORYBOARD.md:260` "102 nodes in 6 sections" (wrong; should be 112 native nodes, 5 + 6 metanodes).
  - `CLAUDE_CONTEXT/HANDOFF.md:175` "102 nodes in 6 metanodes" (dated 2026-11-27 log entry, superseded; Ch5 was 15 then, 28 now).
  - `CLAUDE_CONTEXT/HANDOFF.md:174` "Ch5 15" (historic log; superseded by 28).
  - `report/design_book/GAPS.md:28` mentions the inconsistency (item 13), not an error itself; can be closed once STORYBOARD is fixed.
  - `CLAUDE_CONTEXT/REBUILD_PLAN.md:94-176` use planning estimates ("about 13 / 19 / 16 nodes"); line 197 gives the correct actual 112. Fine, but they are plans, not claims.
  - Consistent (112): `processing/VALIDATION.md:32`, `report/research/REPORT.md:84`, `HANDOFF.md:52`, `DESIGN_BOOK_DRAFT.md:143,208`.
  - `DESIGN_BOOK_DRAFT.md:208` "463 nodes and 16 output files" is the old build (historical claim; not re-verifiable now).

### A3. Section 2.2 / 2.3 recheck
Output-files table (rows x columns, `pd.read_csv().shape`): ch1_trend 11x10 MATCH; ch2_age_roaduser 35x20 MATCH; severity 280x13 MATCH; ch4_monthly 169x19 MATCH; ch4_state_cyclists 16x5 MATCH; ch5_first_nations_trend 22x6 MATCH; ch5_first_nations_profile 22x7 MATCH. (A further file, `abs_first_nations_population.csv`, 3x3, is a supplementary input copy, not a KNIME output.)

Summary statistics (`facts3.py`, `facts3b.py`; DATA_CHECKS.md):
| Row | Result |
|---|---|
| Hosp 34,033 to 39,505, +16%, +5,472 | MATCH (+16.08%) |
| Road deaths -11.5%, 1,130 in 2021 | MATCH (-11.51%; 1,277 to 1,130) |
| Crude rate 152.3 to 153.8 | MATCH |
| Age-standardised 150.4 to 153.8, +2.2% | MATCH (DATA_CHECKS.md:14, 84) |
| 93.1% of rise from population growth | MATCH (5,096.4/5,472 = 93.14%) |
| Change by road user +51.4/+21.7/+17.4/-7.4/-15.3 | MATCH (0.514, 0.217, 0.174, -0.074, -0.153) |
| 74.8% of rise from cyclists + motorcyclists | **MISMATCH (rounding)**: (2,772+1,318)/5,472 = 74.74%, so **74.7%**. DATA_CHECKS.md:15 and :193 print 74.8% (sum of rounded 50.7 and 24.1). Use 74.7% or "about 75%". |
| Deaths per 1,000: ped 22, car driver 6, cyclist 2, ped 75+ 61, all 75+ 28 | MATCH (21.8, 5.8, 1.9, 61.3, 28.1) |
| April 2020: 2,357, -32%, 1,131 fewer, lowest month | MATCH (3,488 to 2,357 = -32.4%; minimum of 132 months) |
| First Nations 1,167 to 2,220 (+90%); non-Indigenous 31,997 to 36,755 (+15%) | MATCH (+90.2%, +14.9%) |
Other 2.3 numbers: "13.1% of bed days" MATCH (13.09%); "26.4% of deaths in hospital" MATCH (26.36%); "outside NSW and Victoria +20.6%" MATCH (DATA_CHECKS.md:236); "396 numbers, 384 matched" and "113, 108 matched" MATCH DATA_CHECKS.md:11 and 1438. Note: DATA_CHECKS says 8 differ by one digit and 4 are wrong, so "384 matched exactly" is right but the book may add that the 12 others were corrected. Section 2.1: Vic -13.2% (9,326 to 8,098), NSW -11.1% (11,016 to 9,794) MATCH (DATA_CHECKS.md:256). 6.5% pedestrian admission share (2016-21) matches KEY_NUMBERS.

### A4. "Cyclist" vs "Cyclists" vs "Pedal cyclist"
Data value everywhere (`website/data/ch2_age_roaduser.csv`, `ch4_monthly.csv`, `severity.csv`, `ch5_first_nations_profile.csv`) is `Pedal cyclist`. Display labels are mapped in JS:
- Singular "Cyclist": `website/js/charts/ch2.js:22,91`; `ch3.js:202`; `ch4.js:16`; `ch5.js:26`.
- Plural "Cyclists": `ch2.js:18`; `ch3.js:36`; `ch4.js:137,462` (titles).
- Lowercase "cyclists": `ch2.js:20`; `ch4.js` lowercase map (line 19).
So rule on the site: singular in row/axis labels, plural in titles and prose. The EDA figures use the plural "Cyclists" as category labels.

## Part B. Figures (PNG 3200x2000 = 1600x1000 in at 200 dpi? see note)
Figures are 16 x 10 in at 200 dpi (3200 x 2000 px, which is the 1600x1000 aspect ratio at double resolution). If the book needs exactly 1600x1000 px, change dpi to 100 in `save()`.
Files: `eda_fig3_annual.png`, `eda_fig4_burden_share.png`, `eda_fig5_monthly.png`, `eda_fig6_age_roaduser.png`. All Okabe-Ito colours, source line on each.

### Figure 3 caption
"Figure 3. Annual hospitalised road-crash injuries, Australia, 2011-2021: counts (left) and crude rate per 100,000 (right), with the Victorian (2012) and NSW (2017-18) counting breaks marked."
Noticed: counts rose from 34,033 to a peak of 39,866 in 2019, but the crude rate peaked earlier, at 161.1 in 2016, and by 2021 (153.8) was close to 2011 (152.3), so most of the rise in counts is population growth. Both lines drop in 2020 (37,966; 148.0 per 100,000), and the breaks mean later years are slightly understated.

### Figure 4 caption
"Figure 4. Share of hospitalisations and bed days (2016-21) and of deaths in hospital (2011-19) for the five main road users, as a percentage of all road users."
Noticed: pedestrians are 6.5% of admissions but 13.1% of bed days and 26.4% of deaths in hospital, while cyclists are 19.0% of admissions but only 11.2% of bed days and 5.6% of deaths. Car drivers (33.6%, 30.4%, 31.6%) are the only group where all three shares are similar.

### Figure 5 caption
"Figure 5. Monthly hospitalised road-crash injuries (all road users) in 2019, 2020 and 2021, plotted by calendar month against the 2015-19 minimum-maximum range and mean."
Noticed: April 2020 fell to 2,357, 32% below April 2019 and below the 2015-19 range of 3,166-3,488; admissions returned to the range by July and were above the range in September, November and December 2020. 2021 was above the range in January, March and May and below it in August and October.

### Figure 6 caption
"Figure 6. Change in hospitalisations per 100,000 people between the 2011-13 and 2019-21 averages, by age group and road user; hatched cells average fewer than 30 admissions a year."
Noticed: the rise is concentrated in older cyclists (+78% at 65-74, +92% at 75+) and older motorcyclists (+64%, +62%), while pedestrian and car-passenger rates fell in every age group. The only hatched cell is car drivers aged 0-7 (+215% on a very small base), which should not be read as a trend.

## Proposed replacement for the [[TODO]] at the end of 2.3 figures
"Figures 3 to 6 were regenerated on 4 December 2026 from the final processed files (`data/processed/*.csv`), so their windows match the published site: bed days 2016-21, deaths in hospital 2011-19, and 2011-13 against 2019-21 averages. They replace the exploratory images from the first pass. Script: `report/design_book/eda/make_eda_figures.py` [path to be set when copied into the repo]."

## Suggested edits to the draft
1. 2.1 table: "13 columns; 117,919 rows (86,140 after the Traffic filter)" instead of "A1:M118048 (about 118,000 rows)".
2. 2.3 summary table: "Share of the rise supplied by cyclists and motorcyclists" 74.8% to 74.7%.
3. `report/STORYBOARD.md:260`: 102 to 112 native nodes.
