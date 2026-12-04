# Visualisation Design Book

## Title Page

**Beyond the Road Toll: Visualising a Decade of Hospitalised Road-Crash Injuries in Australia, 2011–2021**

- **Team:** Shu
- **Students:** [[TODO: Student 1 full name, student ID]] · [[TODO: Student 2 full name, student ID]]
- **Unit:** COS30045 Data Visualisation, Swinburne University of Technology
- **Tutorial:** [[TODO: tutorial day and time]]
- **Year and semester:** 2026, [[TODO: semester]]
- **Website:** [[TODO: Mercury URL once deployed]] · Repository: https://github.com/SWS01964/COS30045A3-Shu-Group
- **KNIME workflow (appended):** `knime/BeyondTheRoadToll.knwf`
- **Word count:** [[TODO: final count, excluding title page, tables, captions and references]]

---

## Table of Contents

1. Introduction
   - 1.1 Background and Motivation
   - 1.2 Visualisation Purpose
2. Data
   - 2.1 Data Source and Governance
   - 2.2 Data Processing and Analysis
   - 2.3 Data Exploration
3. Visualisation Design
   - 3.1 Website Design
   - 3.2 Visualisation Design
   - 3.3 Interaction Design
4. Iteration and Validation
   - 4.1 Testing and Refinements
   - 4.2 Usability Evaluation
5. Conclusion and Future Improvements
- References

[[TODO: replace with an automatic table of contents with page numbers in the final Word/PDF version]]

---

## 1 Introduction

### 1.1 Background and Motivation

Australia's road-safety progress is usually reported through one number: the road toll. Between 2011 and 2021 road deaths fell by 11.5%. Over the same period, hospital admissions after road crashes rose by 16%, reaching 39,505 in 2021, which is about 108 admissions a day. In 2021, 35 people were admitted to hospital for every person killed on the roads. Non-fatal injuries are a much larger and longer-lasting burden than deaths, yet they receive far less public attention. Our project, *Beyond the Road Toll*, sets out to make that hidden burden visible using the Bureau of Infrastructure and Transport Research Economics (BITRE) hospitalised-injury data for 2011–2021.

**Target audience.** We designed for the general public, reading a news story on a phone. Our primary persona is "Sam", a 52-year-old from outer Brisbane who drives to work, started riding on weekends in 2020, and whose parents in their late seventies still walk to the shops. Sam is curious about data but is not an analyst, reads in short sittings, and arrives with four questions: *Is it getting safer out there? Are people like me, or my parents, more at risk than I think? Are the roads equally safe for everyone? What should I take away?* The dataset's dimensions (road user, age, sex and area of residence) are exactly the ones a reader uses to "find themselves", so this perspective suits the data. Our secondary audience is informed decision-makers who read the same outlet: local councillors, road-safety advocates and health planners. They read the story and then use the "Behind the Data" and "Solutions" pages to check the evidence.

We considered and rejected two other perspectives. Policymakers as the *primary* audience would demand crash location, cause and exposure data, which this dataset does not contain. A cyclist-only story would discard most of the data.

**Why it matters.** Counting only deaths makes the roads look safer than the hospital records suggest. Our analysis shows that, per person, the admission rate barely moved over the decade (152.3 to 153.8 per 100,000 people), and that the people being hurt changed. Older cyclists, older pedestrians and First Nations people carry a growing or disproportionate share of the burden. A visualisation that separates counts from rates, and volume from severity, helps readers see this without having to analyse a spreadsheet.

**Key user tasks.** Readers will:

1. read the headline finding of each chapter without interacting;
2. switch between counts and per-person rates to check whether a change is more than population growth;
3. find their own group (road user and age) and see how its admissions changed;
4. compare how often a group is admitted with how badly it is hurt (bed days and deaths in hospital);
5. compare a month or a year against a baseline (2020 against 2015–19);
6. compare two population groups on the same scale; and
7. read the caveat and source line that qualifies each claim.

### 1.2 Visualisation Purpose

The site is a structured data story, not an open dashboard. The brief warns against "an unconstrained exploratory dashboard enabling users to view every possible data combination". Each chapter therefore answers one question, and its controls are limited to the dimensions that support or test that chapter's headline.

| # | Question the reader should be able to answer | Chapter and evidence |
|---|---|---|
| Q1 | Is it getting safer, once we count the injured and not only the dead? | Ch1: deaths −11.5%, admissions +16%, rate flat at about 152–154 per 100,000 |
| Q2 | Are people like me (by road user and age) more at risk than before? | Ch2: cyclists aged 65–74 +138% and 75+ +142% (3-year averages); per person +78% and +92% |
| Q3 | Which crashes do the most damage, and are my parents more at risk than I think? | Ch3: pedestrians 7.3% of admissions but 26.4% of deaths in hospital; 61 deaths per 1,000 pedestrians aged 75+ admitted |
| Q4 | What happened when travel changed suddenly in 2020? | Ch4: April 2020 admissions 32% below April 2019; cyclists the only group to rise (+16%) |
| Q5 | Are the roads equally safe for everyone? | Ch5: First Nations rate 144.8 → 225.7 per 100,000 against 148.6 → 148.8 for non-Indigenous people |
| Q6 | What should I take away, and what might reduce the toll? | Closing "Verdict" and the Solutions page |

**Benefits and impact on decision-making.**

- **It corrects a misleading indicator.** Placing admissions next to deaths, on a common index, shows that falling deaths have not meant falling injuries. A reader or councillor who sees only the road toll would draw the wrong conclusion.
- **It ranks harm, not just volume.** By adding bed days and deaths in hospital, we show that pedestrians, who are few among admissions, are the most severely hurt. Resources directed by admission counts alone would miss them.
- **It locates growing groups.** Older riders and First Nations people are where the burden is growing, and these are groups that targeted measures can reach.
- **It shows its own limits.** Every chart separates counts from rates where population data allow, marks measurement breaks and states what the data cannot show (no exposure data, residence not crash location). Decision-makers can see how much weight each finding will bear.

---

## 2 Data

### 2.1 Data Source and Governance

**Primary data.** All findings come from BITRE's hospitalised-injury publication (September 2023 release), downloaded from https://www.bitre.gov.au/publications/ongoing/hospitalised-injury.

| Dataset | File | Structure (sheet `raw`) | Granularity | Used for |
|---|---|---|---|---|
| National hospitalised injuries 2011–2021 | `hospitalisation_injury_publication_sep2023.xlsx` | Tidy table, 13 columns; sheet range A1:M118048 (about 118,000 rows) | Year × month × remoteness × cause × age group × sex × road user × counterparty | Ch1–Ch4 |
| State and territory hospitalised injuries | `state-and-territory-hospitalisation-injury-publication-2023.xlsx` | Five side-by-side blocks (state, road user, sex, age, counterparty) | Six-monthly (Jan–Jun, Jul–Dec); excludes deaths within 30 days | Ch4 state check; Behind the Data |
| First Nations Peoples hospitalised injuries | `First-Nations-hospitalised-injuries-2023.xlsx` | Five side-by-side blocks (age, road user, age, remoteness, counterparty); suppressed cells marked "n.p." | Six-monthly by Indigenous status | Ch5 |
| Data dictionary | `hospitalised-injury-data-dictionary-september-2023.pdf` | Definitions and caveats | — | All |

**Key attributes (national file):** calendar year, month, ABS remoteness area of residence, cause of injury, age group, sex, road user, counterparty, count of cases, bed days, deaths in hospital (`Died_cases`), bed days of those who died, and Hospitalisations (cases minus deaths in hospital, the measure used in BITRE's Table 1). **Update frequency:** BITRE publishes the series as an ongoing collection; we used the September 2023 release, which covers calendar years 2011–2021.

**Supplementary data (context and denominators only).**

| Dataset | Publisher | Use | Licence |
|---|---|---|---|
| Estimated resident population (ERP) by single year of age, 30 June 2011–2021 (ABS Data API, `ERP_Q`) | ABS | Per-100,000 rates; age-band populations | CC BY 4.0 |
| ERP by state, 30 June 2011–2021 | ABS | State per-person rates (Behind the Data) | CC BY 4.0 |
| Aboriginal and Torres Strait Islander population, back-cast after the 2021 Census (806,090 in 2011; 898,515 in 2016; 983,709 in 2021) | ABS | Ch5 per-100,000 rates | CC BY 4.0 |
| Australian Road Deaths Database (ARDD), fatalities, October 2023 release | BITRE via data.gov.au | Annual road deaths, 2011–2021 | Recorded as CC BY 3.0 AU [[TODO: verify]] |

Full source records, access dates and caveats are kept in `data/supplementary/SOURCES.md`.

**Data collection process.** BITRE compiles the tables from hospital admitted-patient records held by the Australian Institute of Health and Welfare (AIHW). The unit of count is a hospitalisation, not a person, so one person admitted twice is counted twice. Each record is classified by the patient's usual residence (state and remoteness), not by where the crash happened. We kept only records whose cause of injury is "Traffic" (road vehicle traffic crashes).

**Data quality assessment.** We found and documented six issues, and each one shapes a design decision (Section 3.2):

1. **Counting breaks.** Victoria (from 2012) and New South Wales (from mid-2017) stopped counting emergency-department-only cases as admissions. Victorian admissions fell 13.2% from 2011 to 2012 and NSW admissions 11.1% from 2017 to 2018 (`report/research/DATA_CHECKS.md`, Check 3). National counts after those years are therefore understated. We mark both breaks on the Chapter 1 chart.
2. **Bed-day counting changed on 1 July 2015**, so stays and bed-day shares are compared only within 2016–2021.
3. **Deaths in hospital are incomplete for 2020–2021**, so death rates use 2011–2019 only.
4. **Suppression.** BITRE replaces small cells with "n.p." in the state and First Nations files. We treat these as missing, never as zero. In the pooled 2016–21 First Nations road-user table there are 14 suppressed half-year cells for each group, all in small categories (bus, heavy vehicle, pick-up or van, other).
5. **Indigenous status.** Records with status not stated are excluded from both groups. Together, First Nations and non-Indigenous hospitalisations fall short of the national total by 869 in 2011 and 530 in 2021. Recording of Indigenous status may also have improved over the decade.
6. **No exposure data.** There is no national count of trips or kilometres by walking, cycling or driving, so no finding can be read as risk per trip.

**Security, privacy and ethics.** The data are aggregated counts with no individual records, and BITRE's suppression protects small groups. We add our own publication rules on top: rates are drawn only where there are at least 100 cases and 10 deaths, stays only where there are at least 100 hospitalisations, and heatmap cells averaging under 30 admissions a year are hatched as low counts. The website is static. It collects no personal data and sets no cookies; the only stored value is the reader's light/dark theme choice in the browser's local storage. Fonts are loaded from Google Fonts, with system-font fallbacks. For Chapter 5 we use BITRE's terms ("First Nations people", "non-Indigenous"), describe differences as differences in recorded admissions and in structural conditions rather than in behaviour, and print a caveat that the records cannot say why rates differ. The BITRE workbooks' licence could not be confirmed online, so we cite BITRE and do not redistribute the raw workbooks [[TODO: confirm BITRE and ARDD licences]]. Photographs on the site are from Wikimedia Commons under CC BY, CC BY-SA or public-domain terms, listed in `website/img/photos/CREDITS.md`.

**How the data support the questions in Section 1.2.** Year and month support Q1 and Q4. Road user × age group supports Q2. Bed days and deaths in hospital, by road user, age and counterparty, support Q3. The First Nations file, with ABS denominators, supports Q5. ABS population turns counts into rates wherever a denominator exists, and the ARDD supplies the deaths that the hospital data cannot (most road deaths happen at the scene and never reach hospital).

### 2.2 Data Processing and Analysis

**Attributes and data types.**

| Attribute | Type | Notes |
|---|---|---|
| `year` | Ordinal / interval (temporal) | 2011–2021 |
| `month`, `half` (Jan–Jun, Jul–Dec) | Ordinal (cyclic) | Monthly in the national file; six-monthly in the state and First Nations files |
| `age_group` | Ordinal | 0–7, 8–16, 17–25, 26–39, 40–64, 65–74, 75+ |
| `remoteness` | Ordinal | Major Cities → Regional → Remote (patient's residence) |
| `sex`, `road_user`, `counterparty`, `state`, `status` (Indigenous status) | Nominal | Five main road users used in most charts |
| `cases`, `hosp`, `bed_days`, `died`, `population`, `road_deaths` | Ratio (quantitative counts) | n.p. → missing |
| `hosp_per_100k`, `deaths_per_100k`, `hosp_per_death`, `died_per_1000`, `avg_stay` | Ratio (derived) | Rates and averages |
| `pct_change_3yr`, `rate_change_3yr`, `pct_2020_vs_2019`, index (2011 = 100) | Ratio-derived (relative change) | Index computed in the browser for display only |
| `ci_low`, `ci_high` | Ratio (derived) | 95% Wilson interval for deaths per 1,000 |
| `low_count`, `publish_rate`, `publish_stay`, `series_note` | Nominal flags | Drive hatching, withholding and break bands |

**Cleaning and transformation.** The workflow, `knime/BeyondTheRoadToll`, is generated from small Python files (`processing/knime/build_workflow.py` and `sections/ch1.py`–`ch5.py`) so that it can be rebuilt exactly, but it contains only standard KNIME nodes. It has 112 native nodes: a five-node top-level clean-up chain and six labelled metanodes (Population and road deaths 10; Ch1 9; Ch2 14; Ch3 26; Ch4 20; Ch5 28). It writes seven CSV files.

- **Filtering.** Row Filter "Traffic only" keeps road-vehicle traffic crashes. Chapter sections then filter to the five main road users, to known ages, or to analysis windows (deaths 2011–19; bed days 2016–21; First Nations profile 2016–21).
- **Missing values.** In the national file, blank count cells mean no cases and are set to 0 ("Blank counts → 0"). In the state and First Nations files, "n.p." is converted to a *missing* value ("n.p. → missing") and excluded from sums, so shares are of published cells only.
- **Duplicates and double counting.** The national sheet is tidy, with one row per cell combination, so there are no duplicate records to remove. The main risk was double counting from aggregate codes in the ABS population file: code 8599 ("85 and over") would be counted twice if summed with single years. Only single years 0–100 are banded.
- **Derived variables.** Survivor bed days (bed days − died bed days); age bands for ABS population (Rule Engine); hospitalisations per 100,000 and per road death; three-year averages (2011–13 and 2019–21) and their percentage change, in counts and per person; deaths per 1,000 admitted with a 95% Wilson interval; average stay (survivors' bed days ÷ survivors); the 2015–19 monthly minimum, mean and maximum; percentage change 2020 against 2019; a compound-growth 2020 trend for cyclists (2019 × (2019 ÷ 2011)^(1/8)); non-Indigenous population (total ERP − First Nations ERP); and publication flags.
- **Joining.** Joiners on `year` (and `age_group`) add ABS population and ARDD road deaths to the national series, and First Nations population to the Chapter 5 trend.
- **Reshaping.** Pivots put years across columns for the heatmap and the monthly baseline; Concatenate nodes stack "All road users" and "All ages" copies so that every share has a matching total row.

**Output files.**

| File | Rows × columns | Feeds |
|---|---|---|
| `ch1_trend.csv` | 11 × 10 | Ch1 lines and unit chart |
| `ch2_age_roaduser.csv` | 35 × 20 | Ch2 heatmap and yearly line |
| `severity.csv` | 280 × 13 | Ch3 paired bars and dot plot |
| `ch4_monthly.csv` | 169 × 19 | Ch4 monthly line and diverging bars |
| `ch4_state_cyclists.csv` | 16 × 5 | Ch4 state caveat |
| `ch5_first_nations_trend.csv` | 22 × 6 | Ch5 lines |
| `ch5_first_nations_profile.csv` | 22 × 7 | Ch5 paired bars |

**Validation.** We built a second, independent implementation in Python with pandas (`processing/reference/`) and compared all seven outputs cell by cell. All seven files match, with a maximum absolute difference of 0 (`processing/VALIDATION.md`). Two anchors are independent of both implementations: national annual hospitalisations equal BITRE Table 1 in all 11 years (34,033 in 2011 to 39,505 in 2021), and the First Nations and non-Indigenous totals equal the First Nations file's Table 1. Cross-checking found three bugs. The KNIME age rule `(8|1[0-6])` missed age 9; the reference double counted ABS code 8599; and KNIME's `round()` rounds halves to even, so Chapter 3 uses `floor(x + 0.5)`. Every number in the story is then traced to a file, filter and column in `data/processed/KEY_NUMBERS.md` (90 rows). That audit changed 11 numbers in the draft storyboard before any chart was built.

**Figure 1.** KNIME workflow, top-level canvas: clean-up chain (blue note), "Population and road deaths" metanode (yellow) and five chapter metanodes (green). [[SCREENSHOT NEEDED: KNIME 5.5 GUI, knime/BeyondTheRoadToll opened, top-level canvas, all nodes executed (green)]]

**Figure 2.** Inside the "Ch3 Not every crash is equal" metanode, showing the analysis-window notes and the Wilson-interval and publication-flag nodes. [[SCREENSHOT NEEDED: KNIME, Ch3 metanode opened]]

### 2.3 Data Exploration

We explored the data in two passes. The first pass, before the 27 November rebuild, was exploratory plotting in Python. The second was a set of targeted checks run on 2 December 2026 (`processing/research_checks/data_checks.py` and `data_checks_ch5.py`). The second pass re-derived 396 numbers from the national and state workbooks (384 matched exactly) and 113 from the First Nations workbook (108 matched) (`report/research/DATA_CHECKS.md`). The KNIME workflow produces the published numbers; the Python checks test whether the explanations we considered hold up.

**Summary statistics.**

| Measure | Value |
|---|---|
| Hospitalisations, 2011 → 2021 | 34,033 → 39,505 (+16%; +5,472) |
| Road deaths, 2011 → 2021 | −11.5% (1,130 deaths in 2021) |
| Admissions per 100,000, 2011 → 2021 (crude) | 152.3 → 153.8 |
| Age-standardised admissions per 100,000, 2011 → 2021 | 150.4 → 153.8 (+2.2%) |
| Share of the +5,472 rise explained by population growth | 93.1% |
| Change by road user, 2011 → 2021 | Cyclists +51.4%, car drivers +21.7%, motorcyclists +17.4%, car passengers −7.4%, pedestrians −15.3% |
| Share of the rise supplied by cyclists and motorcyclists | 74.8% |
| Deaths in hospital per 1,000 admitted, 2011–19 | Pedestrians 22, car drivers 6, cyclists 2; pedestrians aged 75+ 61; all road users aged 75+ 28 |
| April 2020 against April 2019 | 2,357 admissions, 32% fewer (1,131 fewer); the lowest month of 2011–2021 |
| First Nations hospitalisations, 2011 → 2021 | 1,167 → 2,220 (+90%); non-Indigenous 31,997 → 36,755 (+15%) |

**Initial observations.**

- The national count rose, but almost all of the rise is population growth. Ageing did not add to it: within-age rates rose slightly (+2.2% age-standardised). The flat national rate hides very different state paths: outside NSW and Victoria, the per-person rate rose 20.6%.
- The mix of road users changed. Cyclists grew fastest, and the growth was concentrated at older ages.
- Volume and severity rank road users differently. Pedestrians are a small share of admissions but take 13.1% of bed days (2016–21) and account for 26.4% of deaths in hospital (2011–19).
- 2020 behaved like a natural experiment. Admissions collapsed in April for every main road user except cyclists, whose admissions rose and stayed above the 2015–19 range from April to December. Most of the April fall was shared with other hospital activity: 70–92% of the fall also appears in non-crash admissions.
- First Nations hospitalisations rose far faster than everyone else's, even per person.

**Figure 3.** Exploratory plot: annual national hospitalisations, 2011–2021 — file: `report/figures/screenshots/eda/fig1_annual_total.png` (on `origin/main`; to be restored to the working tree).
**Figure 4.** Exploratory plot: share of cases and bed days by road user — file: `report/figures/screenshots/eda/idea3_burden_share.png` (on `origin/main`).
**Figure 5.** Exploratory plot: monthly admissions, 2019–2021 — file: `report/figures/screenshots/eda/idea4_monthly_2019_2021.png` (on `origin/main`).

[[TODO: these EDA images come from the first exploration pass, before the 27 November rebuild. Check that their labels match the final windows (for example deaths 2011–19, not pooled 2011–21), or replace them with KNIME exploratory views.]]

**Challenges encountered.**

1. **Choosing endpoints.** Comparing single years (2011 against 2021) produced much larger rises for small groups than comparing three-year averages, and a single noisy year could drive a headline. We adopted 2011–13 against 2019–21 averages as the primary encoding and changed the Chapter 2 headline from "tripled" to "more than doubled", which holds under both methods.
2. **Reconciling the First Nations file.** Early reconciliation against national totals failed by hundreds of records a year. The gap is explained by records with Indigenous status not stated and by whole cells suppressed as n.p. Once that was documented, Chapter 5 came back into scope.
3. **Method changes to story numbers.** The KEY_NUMBERS audit caught a linear trend (7,670) quoted where the processed file uses compound growth (7,584, so 2020 is 748 rather than 662 above trend). It also caught a share computed on the wrong window (6.6% → 6.5%), and a "largest state rise" that was in fact Tasmania on a tiny base (54 → 76, +40.7%) rather than Victoria (+40.5%, but the largest absolute rise, +409).
4. **Scale of the workflow.** Our first KNIME build grew to 463 nodes and 16 output files and became impossible to read. We rebuilt it on 27 November 2026 as the small, labelled 112-node workflow described in Section 2.2.

---

## 3 Visualisation Design

### 3.1 Website Design

**Information architecture.** The final site (v3) has three pages, linked from a masthead navigation:

1. **Investigation** (`index.html`): the five-chapter data story and the closing verdict. This page carries the assessment's narrative.
2. **Behind the Data** (`causes.html`): four statistical checks that test the main story's claims (population growth, state counting rules, hospital-wide effects in April 2020, and First Nations recording). These serve the secondary audience.
3. **Solutions** (`solutions.html`): evidence-graded measures and personal actions, framed as context drawn from the literature.

**Page structure (Investigation).**

- **Masthead.** Site name, three-item navigation with disclosure flyouts (a menu button on mobile), and a light/dark theme switch. A thin reading-progress bar runs along the top edge.
- **Section tracker.** A sticky strip of chapter links (01 Paradox, 02 Over-65s, 03 Severity, 04 Lockdown, 05 Equity, → Verdict) that highlights the current chapter while the reader scrolls.
- **Hero.** Kicker, headline, standfirst, byline, a documentary photograph, a three-figure stat rail (1,130 road deaths in 2021; 39,505 admissions; 35 admissions per death) and a five-step roadmap linking to each chapter.
- **Five chapter boards.** Each board has the same order: part label, headline stating the finding, two short topic paragraphs that carry the key numbers, a captioned photograph, an "Explore" bar with the board's controls and a live "Showing: …" chip, then two linked panels. Chart A is the main evidence; Chart B is the supporting or "why" view. A source line follows, then a "story turn" (what may explain the pattern, and a bridge to the next chapter).
- **Verdict.** A closing section that pulls the five findings together, followed by links to the other two pages and a footer.

**Layout.** The text column is 720px wide; boards break out to 1,140px. Below 980px the two panels stack (A above B). At 980px and wider they sit side by side at 7:5 (Chapters 1, 2 and 4) or 6:6 (Chapters 3 and 5). Controls sit directly above the charts they change, so cause and effect stay in one view.

**Wireframes.** The wireframes were drawn on 27 November for the first article version of the site (v1), as low-fidelity SVGs. Grey shows structure, blue shows interactive controls, and chart shapes are illustrative. They fixed the decisions that carried through to v3: one narrative column, headlines that state findings, controls directly above their chart, caveats beside the claim they qualify, and a mobile-first layout at 375px. Section 4.1 records how the layout then moved from 14 single figures to five two-panel boards.

**Figure 6.** Wireframe, whole page, desktop 1280px — file: `report/figures/wireframes/00_page_overview_desktop.png`
**Figure 7.** Wireframe, whole page, mobile 375px — file: `report/figures/wireframes/00_page_overview_mobile.png`
**Figure 8.** Wireframe, Chapter 3, desktop — file: `report/figures/wireframes/ch3_desktop.png`
**Figure 9.** Final layout of one chapter board (v3) at 1280px: Explore bar, Chart A and Chart B, source line. [[SCREENSHOT NEEDED: v3 index at 1280px, Ch3 board, light theme]]

[[TODO: draw a v3 wireframe (masthead + section tracker + one board with the A/B panels) so that the wireframe matches the final structure, or caption Figures 6–8 explicitly as v1.]]

**Storyboard.** The interaction storyboard follows Sam through eight steps on a phone. Sam reads the lede and its unit chart; switches Chapter 1 to per 100,000; finds their own group in the Chapter 2 heatmap and opens its yearly line; steps Chapter 3 from admissions to harm; switches Chapter 4 from all road users to cyclists; switches Chapter 5 from index to per 100,000; and finally opens the sources. Each frame records the user action, the system response and what Sam learns. The v3 site keeps this sequence. Two details changed: the Chapter 3 three-step stepper became a two-way switch (Deaths in hospital | Days in hospital), and the "Show the numbers" tables of frame 8 are not in the current build (see Section 4.1).

**Figure 10.** Interaction storyboard, eight frames — file: `report/figures/storyboard/storyboard_overview.png` (individual frames `frame_01.png` to `frame_08.png`)

### 3.2 Visualisation Design

Every chart has one job: it supports the claim in its title. Titles state findings ("Pedestrians: 7% of admissions, 26% of deaths in hospital") rather than describe axes.

**Chart types and why they fit.**

| Board | Chart A (main) | Chart B (supporting) | Why these forms |
|---|---|---|---|
| Ch1 The paradox | Indexed line chart (2011 = 100): hospitalisations, road deaths, population; toggle to per 100,000 | Unit chart: one filled square for a road death and one outlined square per person admitted, for the selected year | Indexing compares series that differ by orders of magnitude without a dual axis. The unit chart turns the ratio of 35 into people. |
| Ch2 Over-65s | Heatmap: road user × age band, % change on 3-year averages (counts or per person) | Line chart: yearly admissions 2011–2021 for the selected cell, with both 3-year windows shaded | A heatmap shows change across two categorical dimensions at once and lets readers find their own cell. The line shows that the change is a trend, not one odd year. |
| Ch3 Severity | Paired horizontal bars: share of admissions against share of deaths in hospital (or of bed days), five road users | Dot plot by age band with 95% interval whiskers: deaths per 1,000 admitted (or average stay), chosen road user against all road users | Paired bars on a common baseline make the "two rankings" contrast a length comparison. Dots with whiskers show rates honestly, with their uncertainty. |
| Ch4 Lockdown | Monthly line: 2020 against 2019, over a grey 2015–19 range band with a dotted 2015–19 mean | Diverging bars: % change 2020 against 2019 for the selected month, by road user, with an "All road users" reference line | The band defines "normal" for each month, so 2020 can be seen leaving it. Diverging bars separate falls from the single rise. |
| Ch5 Equity | Two lines: First Nations and non-Indigenous, per 100,000 (2011, 2016, 2021) or indexed counts (2011 = 100) | Paired bars: each group's road-user mix, or its area of residence (shares within the group, pooled 2016–21) | Rates on one shared scale show the gap opening. Within-group shares compare composition without implying risk per trip. |

**Graphical integrity.**

- **Counts are not rates.** Chapters 1, 2 and 5 have a counts/per-person toggle. The Chapter 2 per-person change is computed from unrounded averages and population (cyclists 65–74 +78%), not by re-rounding the stored 78.5. Where no denominator exists (remoteness, state in Chapter 4, road-user mix), we show shares *within* a group and say so in the subtitle.
- **No dual axes.** Different magnitudes are handled by indexing (Ch1, Ch5), by per-person rates, or by separate panels.
- **Zero baselines and shared scales.** Bars start at zero. The Ch5 groups share one y-scale. The diverging bars are centred on a labelled zero, with "← fewer admissions" and "more →" hints.
- **Measurement breaks are drawn.** Grey bands mark the Victorian (2012) and NSW (2017) counting changes on the Ch1 lines. Ch3 subtitles state the windows (deaths 2011–19; bed days and stays 2016–21).
- **Uncertainty and small numbers.** Ch3 rates show 95% Wilson intervals and are drawn only where there are at least 100 cases and 10 deaths. Heatmap cells averaging under 30 admissions a year are hatched, and their value text is greyed so that a noisy cell cannot read as the headline. Suppressed (n.p.) cells are excluded, never drawn as zero.
- **Caveats next to claims.** Each board has a source line under it, and Chapter 5 has a printed caveat about recording and denominators.
- **One source of truth for numbers.** Every number in headlines, topic sentences and panel titles is a `data-fill` span that `facts.js` recomputes from the CSVs on load. A mismatch with the written fallback is logged and counted on the page (`data-fill-mismatches`), so the prose and the charts cannot drift apart.

**Accessibility (colour, type, contrast).** The palette is a small semantic set defined as CSS tokens in `css/tokens.css` and overridden by the v3 editorial system in `css/editorial.css`. Crimson `--rise` (#B8291E) marks rises and harm; navy `--fall` (#0B4F8A) marks falls; grey `--context` (#737B86) marks comparison series; purple `--accent2` (#6B3FA0) is reserved for the First Nations series. The token comments record contrast against white: 6.1:1 for crimson, 8.4:1 for navy and 7.4:1 for purple, all above the WCAG 2.2 AA minimum of 4.5:1 for text. Grey, at 4.3:1, is used only for marks, where the minimum is 3:1. A dark theme redefines every token. Colour is never the only cue: Ch1 uses solid, dashed and dotted lines; Ch3 uses filled and open dots; Ch5 uses solid against dashed lines, named Highlight buttons and the First Nations bar placed on top; Ch2 uses hatching; and Ch4 bars carry signed value labels. Body text is Newsreader at 18px with a line height of 1.64; interface and chart labels are Public Sans at 13–14px. [[TODO: re-run the contrast and colour-vision checks on the v3 palette, light and dark (see Section 4.1)]]

**Scalability (responsiveness).** Charts are sized from their container width (`Viz.responsive`). They redraw only when the width changes, which avoids redraw loops when a mobile address bar changes the viewport height. Layouts adapt at fixed points: label positions and column counts change on narrow panels, the Ch1 unit grid uses 8 or 9 columns, and the Ch4 road-user control is a six-button segmented group at 1,000px and wider but a select below that.

**Colour, shape, size and annotation.**

- Ch1: three line styles and direct end labels instead of a legend. The selected year shows as a vertical rule with dots.
- Ch2: a diverging ramp from a neutral band colour to crimson (rises) or navy (falls). It is capped at −50% and +100% so that extreme cells do not wash out the rest; their values are printed in the cell. The selected cell gets an outline.
- Ch3: grey bars for share of admissions and crimson bars for share of harm, with labels written on the bars.
- Ch4: a heavy 2020 line, a dashed muted 2019 line, a grey band with a dotted mean, and a ring with the label "2,357: lowest month" at April 2020.
- Ch5: dotted joins between the three per-person years, so readers do not assume yearly data exist between them.

**Annotations and tooltips.** Annotations carry the finding, not the mechanics (for example, the April 2020 low point). One shared tooltip serves every chart. It opens on hover, tap or keyboard focus and gives the exact values behind a mark, such as the 2015–19 range for a month or the 95% interval and counts for a rate. It closes on Esc, on blur or on a tap elsewhere.

**Figure 11.** Ch1 board, counts view (indexed lines and unit chart). [[SCREENSHOT NEEDED: v3 index at 1280px, Ch1 board, Counts, year 2021]]
**Figure 12.** Ch2 heatmap with the selected cell and its yearly line. [[SCREENSHOT NEEDED: v3 index at 1280px, Ch2 board, Cyclist 65–74, Per person]]
**Figure 13.** Ch4 board in the cyclist view. [[SCREENSHOT NEEDED: v3 index at 1280px, Ch4 board, road user = Cyclist, month = June]]
**Figure 14.** Ch5 board, per 100,000 with First Nations highlighted. [[SCREENSHOT NEEDED: v3 index at 1280px, Ch5 board, Highlight First Nations]]
**Figure 15.** Mobile layout, stacked panels. [[SCREENSHOT NEEDED: v3 index at 375px, Ch3 board, dark theme]]

### 3.3 Interaction Design

Interaction serves the brief's twin aims. The default view of every board shows the headline's evidence, which is the explanatory layer. Controls let readers test the claim on the selected dimensions, which is the structured exploratory layer. Three principles run through all boards:

1. **Coordinated views.** The two panels of a board share one state object (`Viz.bus`). Selecting a year, cell, road user, month or group in one panel updates the other, briefly highlights the changed panel (`Viz.flash`) and updates the "Showing: …" chip.
2. **Every pointer action has a keyboard equivalent.** Each chart is one tab stop. Arrow keys, Home and End move between marks; Enter or Space selects; Esc closes the tooltip.
3. **Changes are announced, not just drawn.** Each view change rewrites the chart's `aria-label` and writes one message to a polite live region (`#viz-live`). Plain hover never triggers an announcement.

Transitions last about 320–400ms and drop to zero under `prefers-reduced-motion` (`Viz.dur()`).

**Interaction table: Investigation page (`index.html`).** Built from the event handlers in `js/shell.js`, `js/common.js` and `js/charts/ch1.js`–`ch5.js`.

| Interaction method | Expected user behaviour | System response |
| --- | --- | --- |
| Scroll | Reader moves through the story | Reading-progress bar fills; section tracker marks the current chapter (`aria-current`) |
| Click a tracker or roadmap link; open a deep link (e.g. `#ch3`) | Jump to a chapter | Page scrolls to the chapter; after charts load, the page re-aligns so the heading is not displaced |
| Hover a navigation item (mouse) / click its chevron / ArrowDown on the chevron | Look for other pages or chapters | Flyout opens (hover, or pinned on click); ArrowDown moves focus into it; Esc, a click outside or focus outside closes it |
| Click "Menu" (narrow screens) | Open the navigation on a phone | Mobile menu opens or closes |
| Click the theme switch | Read in dark or light mode | Theme flips; choice stored in local storage; all chart colours follow the tokens |
| Hover a mark (mouse) | Read an exact value | Tooltip follows the pointer; hides on leave |
| Tap a mark (touch) | Read an exact value on a phone | First tap opens the tooltip, second tap closes it; tapping elsewhere or scrolling also closes it |
| Tab into a chart, then arrow keys / Home / End | Read values without a mouse | One tab stop per chart; focus moves between marks and shows each mark's tooltip; Esc hides it |
| Ch1: click "Counts" or "Per 100,000" (or use arrow keys) | Check whether the rise is more than population growth | Lines re-draw as indexed counts or as rates; titles, aria-label and chip update; announcement |
| Ch1: hover / click / ←→ on Chart A | Pick a year | Hover rule and year tooltip; a click or key sets the year, the unit chart in B redraws for that year and flashes; announcement "2016: … people admitted for every road death" |
| Ch1: click ‹ or › in Chart B | Step through years | Unit chart, caption and title change; Chart A's year rule moves and A flashes |
| Ch2: choose "Road user" and "Age group" in the selects | Find my own group | Cell outlined in the heatmap; Chart B shows that group's 2011–2021 line; chip and announcement update |
| Ch2: click a heatmap cell, or arrow keys then Enter / Space | Explore other groups from the overview | Selection moves to that cell; the selects, Chart B and chip update |
| Ch2: "Counts" or "Per person" | Remove the effect of population growth | Heatmap recolours to per-person change; Chart B switches to per 100,000; both panels flash |
| Ch3: "Deaths in hospital" or "Days in hospital" | Change how harm is measured | Chart A compares admissions with deaths (2011–19) or bed days (2016–21); Chart B switches to deaths per 1,000 with 95% intervals, or to average stay |
| Ch3: "Compare by age" select, or click / Enter on a road-user row in Chart A | See how age changes the outcome for one road user | Chart B redraws that road user against all road users; both panels flash; announcement |
| Ch4: road-user buttons (wide) or select (narrow); "Month" select | Compare a group or month with the 2015–19 range | Chart A redraws the monthly line for that road user; Chart B shows % change for that month |
| Ch4: hover Chart A; click / tap or ←→ / Home / End on it | Pick a month | Tooltip with 2020, 2019, the 2015–19 range and % change; the month is set and Chart B redraws |
| Ch4: click / Enter on a bar in Chart B, or on the dashed "All road users" line | Drill from a road user's change to its monthly pattern | Road user is set; Chart A redraws for it, or for all road users |
| Ch5: "Per 100,000" or "Index (2011 = 100)" (Chart A); "By road user" or "By where they live" (Chart B) | Compare rates with counts; compare road-user mix with residence | Panel redraws; title, aria-label and chip update; announcement |
| Ch5: click a Highlight button; hover a line, label or bar | Follow one group across both charts | Click pins the group and dims the other to 35% opacity in both charts (announced); hover gives a temporary highlight that is cleared on leave |
| Ch5: ←→ / Home / End on Chart A | Step through 2011, 2016 and 2021 (or every year in the index view) | Year read-out and tooltip; announcement of the values |
| Resize or rotate the device | Read on any screen | Charts redraw to the new container width (debounced) |

**Interaction table: supporting pages (summary).**

| Page | Interaction method | System response |
| --- | --- | --- |
| Behind the Data | Segmented toggles (Check 1: share of net rise / admissions change; Check 3: April / Mar–Jun window, 2020 rise / 2021 vs 2019; Check 4: count / per-person bounds, age-standardised ratio / rise by area) | The linked panel redraws and the change is announced |
| Behind the Data | "Highlight state" select, or click / Enter on a state bar (Check 2) | The state's per-person line is highlighted in Chart A, with an announcement of its 2011 and 2021 rates |
| Solutions | Click a numbered pin on the street illustration, or a top-priority card | The measure is selected and the page scrolls to its details panel; focus moves to the panel title |
| Solutions | Reach (25% / 50%) and metric (admissions / bed days / social cost) toggles; "Who acts" and "Chapter" selects; click a ranked row | Scenario bars, the filtered ranking and the details panel update |
| Solutions | Role filter buttons (Drivers, Older riders and walkers, Cyclists, Parents, …) | Action cards outside the role are hidden; the number shown is announced |

---

## 4 Iteration and Validation

### 4.1 Testing and Refinements

We worked in short build–check–revise cycles. Each round ended with an automated check of the live site in headless Chrome at 375, 768 and 1280px in light and dark themes, covering JavaScript errors, missing files, `data-fill` mismatches, axe-core violations and horizontal overflow. We also tracked work as GitHub issues and pull requests (#24–#38 on `origin/main`).

**Iteration 0: Stand Up prototype (to 23 November 2026).** The first site had two chapters (a unit chart and indexed lines; a heatmap and aligned severity panels). Chapters 3 (severity) and 4 (lockdown) followed. Chapter 5 was deferred because the First Nations totals did not reconcile, and the KNIME workflow had grown to 463 nodes. *Refinements:* three-year averages replaced single-year endpoints; "tripled" became "more than doubled"; the Chapter 3 bar chart title began to change with each step.
**Figure 16 (before).** Iteration 0, Chapter 3 "burden" chart, bed-days step, 1280px — file: `report/figures/screenshots/web/1280_05_burden.png` (on `origin/main`).

**Rebuild (27 November 2026).** We rebuilt the data pipeline as the small validated workflow in Section 2.2, resolved the First Nations reconciliation, traced every number (KEY_NUMBERS, 11 corrections) and had the six chapter headlines approved within the team.

**Iteration 1: article site (27–28 November).** A long-form article with 14 D3 figures across five chapters, built to the wireframes and storyboard in Section 3.1. An accessibility pass reduced six failing axe-core rules to zero. It added landmarks, one tab stop per chart, a live region, table captions, and darker `--muted` and `--context` greys for contrast. A code review led to three integrity fixes: the counterparty chart moved to a shared scale, the bar chart's window label was corrected, and the Chapter 3 "1 in 14" and "1 in 15" figures were tied to their own windows. Final QA found 0 JavaScript errors, 0 missing files, 187 checked numbers with 0 mismatches and 0 axe violations.

**Iteration 2: linked boards (28 November, PRs #32–#38).** *Feedback (internal team review, recorded in `CLAUDE_CONTEXT/DASHBOARD_PLAN.md`):* "everything seem generic, I'd like 2 dashboards charts for each chapter, each chapter must have 1-2 topic sentence, headlines that your visualization/dash board is supporting". *Response:* each chapter became a board with a headline, one or two topic sentences, an Explore bar and two coordinated panels: 10 panels instead of 14 figures. We dropped five secondary figures (age panels, counterparty list, trend inset, state table and the remoteness dumbbells), whose findings moved into notes or into another panel's second view. To stay within the brief, each board's controls were limited to the dimensions behind its headline. QA found 0 errors and 0 axe violations at all widths and in both themes. It also found one bug: opening the data tables caused page-wide horizontal overflow, fixed with `min-width: 0` on grid children.
**Figure 17 (after Iteration 1 / before v3).** Iteration 2 Chapter 3 board, dark theme — file: `presentation/week12_standup2/img/site_ch3.png`

**Interim refinements (30 November).** *Feedback (internal):* "some charts feel a bit too much". *Response:* we removed repeated explanations, not data. Duplicate callouts in Chapters 2, 3 and 5 went; the Chapter 1 year strip was removed (it was also mouse-only, and the ‹ › stepper covers keyboard users); and a hatched low-count heatmap cell, which had printed the largest percentage on the grid, was greyed so that it could not compete with the headline cells. An illustration-led restyle was tried at the same time (`preview.html`) and set aside.

**Iteration 3: newspaper redesign (1–2 December, current).** The site was restyled as an Australian broadsheet: Newsreader and Public Sans, a white ground with hairline rules, a masthead, a stat rail and documentary photographs. Each board gained a "story turn" paragraph that draws on our supplementary checks, and two pages were added (Behind the Data and Solutions) from the research phase. The D3 modules and data layer were not changed.
**Figure 18 (after).** v3 Chapter 3 board. [[SCREENSHOT NEEDED: v3 index at 1280px, Ch3 board, dark theme, same state as Figure 17 for a direct before/after]]

**Adjustments caused by programming issues.**

- KNIME's Math Formula node has no `min()` or `max()`, so nested `if()` was used. Its `round()` rounds halves to even, so `floor(x + 0.5)` was used.
- Charts redraw on width changes only, to stop redraw loops when mobile address bars change the viewport height.
- The tooltip closes itself when a redraw removes the mark it belongs to (no blur event fires on removal).
- Deep links re-align after the charts have loaded and changed the page height.
- The six-button road-user control in Chapter 4 does not fit narrow screens, so it becomes a select below 1,000px.
- Headless Chrome will not render narrower than about 500px, so 375px checks used an iframe wrapper.

**Accessibility features (as built).**

- A skip link and landmarks.
- Each chart is `role="img"` with a numeric `aria-label`, switching to `role="group"` when it contains focusable marks.
- Keyboard operation of every control and chart (roving tab stops, segmented controls with arrow keys).
- A visible 3px `:focus-visible` ring.
- One polite live region for announcements.
- Touch targets of at least 44px (`--tap`).
- Reduced-motion support, light and dark themes, colour never the only cue, and alt text on every photograph.

The last full audit (28 November, on Iteration 2) found 0 axe-core violations across WCAG 2.0, 2.1 and 2.2 A/AA and best-practice rules, no overflow at 200% zoom, and touch targets of 44px or more. Three issues are open:

- [[TODO: re-run the axe, keyboard, contrast and 375px checks on v3; the newspaper redesign has not been audited]]
- [[TODO: the "Show the numbers" data tables — the text alternative for every chart in Iterations 1 and 2 — are not in the v3 markup or chart modules; restore them before submission]]
- [[TODO: tutor and peer feedback from Stand Up 1 and Stand Up 2, if any was given; none is recorded in the repository]]

### 4.2 Usability Evaluation

[[TODO: results after sessions — this section currently contains the protocol only. No sessions have been run.]]

**Aim.** To test whether readers like Sam can answer the questions in Section 1.2 using the site, whether they understand the main caveats, and where the interface gets in their way.

**Method.** We will run moderated think-aloud sessions with 5–6 participants. Five participants typically reveal most of the usability problems in an interface (Nielsen and Landauer 1993). Participants will be adults who drive, walk or ride, read news online and are not data specialists. Half will use a phone (about 375–430px wide) and half a laptop (1280px or wider). Each session takes about 25 minutes: a short briefing and consent, the tasks with thinking aloud, the SUS questionnaire, and a short debrief. Sessions run on the deployed site [[TODO: Mercury URL]]. One team member moderates and the other takes notes and times tasks. No names or other identifying information are recorded; participants are labelled P1–P6. [[TODO: confirm the unit's consent and ethics requirements for classroom usability testing]]

**Tasks (derived from Section 1.2).** We will start participants at the top of the page and not show them where to click. The answer key comes from `data/processed/KEY_NUMBERS.md`.

| Task | Question (Q) | Prompt | Correct answer | Requires |
|---|---|---|---|---|
| T1 | Q1 | "Did road deaths and hospital admissions move the same way between 2011 and 2021?" | Deaths −11.5%, admissions +16% | Reading Ch1 Chart A |
| T2 | Q1 | "Per person, did the admission rate rise, fall or stay about the same?" | About the same (152.3 → 153.8 per 100,000) | Ch1 Per 100,000 toggle |
| T3 | Q2 | "Find cyclists aged 75 and over. How much did their admissions change, and how much per person?" | +142%; +92% per person | Ch2 selects or heatmap cell; Per person toggle |
| T4 | Q3 | "Which road user's share of deaths in hospital is most out of line with its share of admissions?" | Pedestrians (7.3% vs 26.4%) | Ch3 Chart A |
| T5 | Q3 | "For pedestrians aged 75+, how many of every 1,000 admitted die in hospital, compared with all road users that age?" | 61 vs 28 | Ch3 Chart B tooltip |
| T6 | Q4 | "Which month of 2020 had the fewest admissions, and which road user went up that month?" | April (2,357); cyclists (+16%) | Ch4 Chart A and B |
| T7 | Q4 | "How many cyclists were admitted in June 2020, compared with June 2019?" | 682 vs 453 | Ch4 road user = Cyclist; month tooltip or select |
| T8 | Q5 | "Per 100,000 people, how did the First Nations rate change from 2011 to 2021, compared with everyone else?" | About 145 → 226 vs about 149 → 149 | Ch5 Chart A |
| T9 | Q5 | "Which road user is a bigger share of First Nations hospitalisations than of non-Indigenous ones?" | Pedestrians (11.0% vs 6.3%) | Ch5 Chart B |
| T10 | Caveats | "Can this site tell you whether cycling became more dangerous per trip? Why?" | No: there is no data on trips or distance | Reading notes and story text |

**Measures.**

- *Effectiveness:* task success, scored as success, partial (correct with a hint or an imprecise value) or fail.
- *Efficiency:* time on task, and the number of wrong paths or unnecessary clicks.
- *Satisfaction:* the System Usability Scale (SUS), ten items on a five-point scale, scored 0–100 (Brooke 1996). We will interpret scores against published benchmarks (Bangor, Kortum and Miller 2008).
- *Qualitative:* think-aloud comments, coded as navigation, control, encoding, wording or trust problems. Each problem will be rated for severity (cosmetic, minor, major or critical) by how many participants hit it and whether it blocked the task.
- *Comprehension of caveats:* T10, plus whether participants mention counts against rates unprompted.
- *Optional accessibility check:* one participant, or a team member, completes T3 and T7 using the keyboard only.

**Results.** [[TODO: results after sessions]]

| Task | Success (n/N) | Partial | Fail | Median time (s) | Main problems observed |
|---|---|---|---|---|---|
| T1–T10 | [[TODO]] | [[TODO]] | [[TODO]] | [[TODO]] | [[TODO]] |

| Participant | Device | SUS score |
|---|---|---|
| P1–P6 | [[TODO]] | [[TODO]] |

**Mean SUS:** [[TODO]]

**Changes made in response.** [[TODO: list each problem, its severity and the change made, with before/after screenshots]]

---

## 5 Conclusion and Future Improvements

**Key findings.** The hospital records tell a different story from the road toll.

1. Road deaths fell 11.5% between 2011 and 2021 while admissions rose 16%. Per person the admission rate stayed flat (152.3 → 153.8 per 100,000), so the injury toll has not improved.
2. Beneath the flat average, injury shifted towards riders: cycling admissions among people aged 65–74 rose 138%, and 78% per person.
3. Volume understates harm. Pedestrians are 7.3% of admissions but 26.4% of deaths in hospital, and 61 in every 1,000 pedestrians aged 75 and over who are admitted die there.
4. When travel collapsed in April 2020, admissions fell by a third, but cyclist admissions rose and stayed above the 2015–19 range for the rest of the year.
5. First Nations hospitalisation rates moved from level with everyone else's in 2011 to about one and a half times as high in 2021. Part of the rise may be better recording, but the checks bound it rather than explain it away: after population growth, about three-quarters of the count rise remains, and per person the rise in remote areas, where recording was already nearly complete, was 41%.

**Lessons learnt.**

- **Separate counts from rates early.** Several of our first observations, such as the Chapter 2 rises, became smaller but more defensible once we used averages and per-person rates.
- **Trace every number.** The data-fill check and the KEY_NUMBERS audit caught method slips that a visual review would not have caught.
- **Keep the pipeline small enough to read.** A 112-node workflow validated against an independent implementation was more trustworthy than a 463-node one.
- **Re-audit after every redesign.** Our v3 restyle improved the look but dropped the data tables and has not yet been re-audited for accessibility. Each visual iteration needs the same checks as the first.
- **Scope discipline matters.** Each move towards "more dashboard" needed a check against the brief's warning about unconstrained exploration.

**Future improvements.**

1. Run the usability evaluation in Section 4.2 and act on the findings.
2. Restore the data tables, re-audit v3, and deploy to Mercury.
3. Add exposure data (trips or distance by mode) if a national source becomes available, so that the story can talk about risk per trip.
4. Link police crash records with hospital records to bring in crash location, speed and vehicle type, which BITRE's tables do not contain.
5. Add state per-person views to the main story, with the counting breaks drawn.
6. Update the site when BITRE releases data beyond 2021, including any coding that separates e-bikes from bicycles.
7. Review the "story turn" and Verdict copy so that every causal statement is clearly marked as context from the literature or our supplementary checks, not as a finding of the hospital data.

---

## References

*Data sources*

Australian Bureau of Statistics (ABS) 2023, *Estimates of Aboriginal and Torres Strait Islander Australians, June 2021*, ABS, Canberra, viewed 27 November 2026, <https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-aboriginal-and-torres-strait-islander-australians/30-june-2021>.

Australian Bureau of Statistics (ABS) 2024, *Estimates and projections, Aboriginal and Torres Strait Islander Australians, 2011 to 2031*, ABS, Canberra, viewed 27 November 2026, <https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-and-projections-aboriginal-and-torres-strait-islander-australians/latest-release>.

Australian Bureau of Statistics (ABS) 2026, *National, state and territory population: estimated resident population (dataflow ERP_Q)*, ABS Data API, viewed 17 November 2026, <https://data.api.abs.gov.au/rest/data/ABS,ERP_Q/1.3..AUS.Q?startPeriod=2011-Q2&endPeriod=2021-Q2>.

Australian Institute of Health and Welfare (AIHW) 2013, *Indigenous identification in hospital separations data: quality report*, AIHW, Canberra, viewed 2 December 2026, <https://www.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations/summary>.

Bureau of Infrastructure and Transport Research Economics (BITRE) 2023a, *Hospitalised injuries from road crashes: national data, 2011–2021* [Excel workbook, September 2023], BITRE, Canberra, viewed 17 November 2026, <https://www.bitre.gov.au/publications/ongoing/hospitalised-injury>.

Bureau of Infrastructure and Transport Research Economics (BITRE) 2023b, *Hospitalised injuries from road crashes: state and territory data, 2011–2021* [Excel workbook], BITRE, Canberra, viewed 17 November 2026, <https://www.bitre.gov.au/publications/ongoing/hospitalised-injury>.

Bureau of Infrastructure and Transport Research Economics (BITRE) 2023c, *First Nations Peoples hospitalised injuries from road crashes, 2011–2021* [Excel workbook], BITRE, Canberra, viewed 17 November 2026, <https://www.bitre.gov.au/publications/ongoing/hospitalised-injury>.

Bureau of Infrastructure and Transport Research Economics (BITRE) 2023d, *Hospitalised injury data dictionary, September 2023*, BITRE, Canberra, viewed 17 November 2026, <https://bitre.gov.au/sites/default/files/documents/hospitalised-injury-data-dictionary-september-2023.pdf>.

Bureau of Infrastructure and Transport Research Economics (BITRE) 2023e, *Australian Road Deaths Database: fatalities, October 2023*, data.gov.au, viewed 17 November 2026, <https://data.gov.au/data/dataset/australian-road-deaths-database>.

*Design, programming and evaluation* [[TODO: keep only the works the team actually consulted; remove any that were not]]

Bangor, A, Kortum, PT & Miller, JT 2008, 'An empirical evaluation of the System Usability Scale', *International Journal of Human–Computer Interaction*, vol. 24, no. 6, pp. 574–594.

Bostock, M, Ogievetsky, V & Heer, J 2011, 'D³: data-driven documents', *IEEE Transactions on Visualization and Computer Graphics*, vol. 17, no. 12, pp. 2301–2309.

Brooke, J 1996, 'SUS: a "quick and dirty" usability scale', in PW Jordan, B Thomas, BA Weerdmeester & IL McClelland (eds), *Usability evaluation in industry*, Taylor & Francis, London, pp. 189–194.

Deque Systems n.d., *axe-core: accessibility engine for automated web UI testing*, GitHub, viewed [[TODO: date]], <https://github.com/dequelabs/axe-core>.

KNIME AG n.d., *KNIME Analytics Platform* (version 5.5.1), viewed [[TODO: date]], <https://www.knime.com/knime-analytics-platform>.

Munzner, T 2014, *Visualization analysis and design*, CRC Press, Boca Raton, FL.

Nielsen, J & Landauer, TK 1993, 'A mathematical model of the finding of usability problems', in *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems*, ACM, New York, pp. 206–213.

Observable n.d., *D3 by Observable: the JavaScript library for bespoke data visualization* (version 7), viewed [[TODO: date]], <https://d3js.org/>.

Segel, E & Heer, J 2010, 'Narrative visualization: telling stories with data', *IEEE Transactions on Visualization and Computer Graphics*, vol. 16, no. 6, pp. 1139–1148.

Tufte, ER 2001, *The visual display of quantitative information*, 2nd edn, Graphics Press, Cheshire, CT.

Wilson, EB 1927, 'Probable inference, the law of succession, and statistical inference', *Journal of the American Statistical Association*, vol. 22, no. 158, pp. 209–212.

World Wide Web Consortium (W3C) 2023, *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 5 October, viewed [[TODO: date]], <https://www.w3.org/TR/WCAG22/>.

*Context sources cited on the website* [[TODO: the full list of literature behind the "story turn" paragraphs and the Solutions page is in `report/research/SYNTHESIS.md` §7 and `report/research/SOLUTIONS.md`; copy in the items the site actually quotes, for example the impact-speed figures]]

Hussain, Q et al. 2019, 'The relationship between impact speed and the probability of pedestrian fatality during a vehicle–pedestrian crash: a systematic review and meta-analysis', *Accident Analysis & Prevention*, doi:10.1016/j.aap.2019.05.033.

*Image credits:* photographs from Wikimedia Commons (CC BY 2.0, CC BY 2.5, CC BY-SA 2.0, CC BY-SA 4.0, CC BY 4.0 and public domain), listed with links in `website/img/photos/CREDITS.md`.
