# Visualisation Design Book

## Title Page

**Beyond the Road Toll: Visualising a Decade of Hospitalised Road-Crash Injuries in Australia, 2011–2021**

- **Team:** Shu
- **Students:** [[TEAM: names and student IDs of both team members]]
- **Unit:** COS30045 Data Visualisation, Swinburne University of Technology
- **Tutorial:** [[TEAM: tutorial day and time]]
- **Year and semester:** 2026, [[TEAM: semester]]
- **Website:** [[URL: Mercury]] · Repository: https://github.com/SWS01964/COS30045A3-Shu-Group
- **KNIME workflow (appended):** `knime/BeyondTheRoadToll.knwf`
- **Word count:** ≈11,980 words (body text only, Sections 1 to 5: excludes this page, the table of contents, headings, tables, figure captions, placeholders, references and appendices) [[FINAL: recount after placeholders are filled]]

---

## Table of Contents

1. Introduction
   - 1.1 Background and Motivation
   - 1.2 Visualisation Purpose
2. Data
   - 2.1 Data Source and Governance
   - 2.2 Data Processing and Analysis
   - 2.3 Data Exploration
   - 2.4 Ethical Considerations: Could Publishing This Hurt Anyone?
3. Visualisation Design
   - 3.1 Website Design
   - 3.2 Visualisation Design
   - 3.3 Interaction Design
4. Iteration and Validation
   - 4.1 Testing and Refinements
   - 4.2 Usability Evaluation
5. Conclusion and Future Improvements
- References
- Appendices A to H


---

## 1 Introduction

### 1.1 Background and Motivation

Australia's road-safety progress is usually reported through one number: the road toll. Between 2011 and 2021 road deaths fell by 11.5%. Over the same period, hospital admissions after road crashes rose by 16%, reaching 39,505 in 2021, which is about 108 admissions a day. In 2021 there were 35 hospital admissions for every road death. Non-fatal injuries are far more numerous than deaths, and each admission averages several days in hospital, yet they receive far less public attention. Our project, *Beyond the Road Toll*, sets out to make that hidden burden visible using the Bureau of Infrastructure and Transport Research Economics (BITRE) hospitalised-injury data for 2011–2021 (BITRE, 2023c). One caution applies throughout: the unit of count is a hospitalisation, not a person, so one person admitted twice is counted twice (Section 2.1).

**Target audience.** We designed for the general public, reading a news story on a phone. Our primary persona is "Sam", a 52-year-old from outer Brisbane who drives to work, started riding on weekends in 2020, and whose parents in their late seventies still walk to the shops. Sam is curious about data but is not an analyst, reads in short sittings, and arrives with four questions (answered by Q1 to Q3, Q5 and Q6 in Section 1.2; Q4, on 2020, is one we added): *Is it getting safer out there? Are people like me, or my parents, more at risk than I think? Are the roads equally safe for everyone? What should I take away?* The dataset's dimensions (road user, age, sex and area of residence) are exactly the ones a reader uses to "find themselves", so this perspective suits the data. Our secondary audience is informed decision-makers who read the same outlet: local councillors, road-safety advocates and health planners. They read the story and then use the "Behind the Data" and "Solutions" pages to check the evidence.

We considered and rejected two other perspectives. Policymakers as the *primary* audience would demand crash location, cause and exposure data, which this dataset does not contain. A cyclist-only story would discard most of the data.

**Why it matters.** Counting only deaths makes the roads look safer than the hospital records suggest. Our analysis shows that, per person, the admission rate barely moved over the decade (152.3 to 153.8 per 100,000 people), and that the mix of road users and ages being admitted changed. Older cyclists and First Nations people account for a growing share of admissions, and older pedestrians for a disproportionate share of deaths in hospital. A visualisation that separates counts from rates, and volume from severity, helps readers see this without having to analyse a spreadsheet.

**Key user tasks.** Readers will:

1. read the headline finding of each chapter without interacting;
2. switch between counts and per-person rates to check whether a change is more than population growth;
3. find their own group (road user and age) and see how its admissions changed;
4. compare how often a group is admitted with how badly it is hurt (bed days and deaths in hospital);
5. compare a month or a year against a baseline (2020 against 2015–19);
6. compare two population groups on the same scale; and
7. read the caveat and source line that qualifies each claim.

### 1.2 Visualisation Purpose

The site is a structured data story, not an open dashboard. The unit brief warns against "an unconstrained exploratory dashboard enabling users to view every possible data combination" (Swinburne University of Technology, 2026). Each chapter therefore answers one question, and its controls are limited to the dimensions that support or test that chapter's headline.

| # | Question the reader should be able to answer | Chapter and evidence |
|---|---|---|
| Q1 | Is it getting safer, once we count the injured and not only the dead? | Ch1: deaths −11.5%, admissions +16%, rate 152.3 in 2011 and 153.8 in 2021 per 100,000 |
| Q2 | Are people like me (by road user and age) more at risk than before? | Ch2: cyclists aged 65–74 +138% and 75+ +142% (3-year averages); per person +78% and +92% |
| Q3 | Which crashes do the most damage, and are my parents more at risk than I think? | Ch3: pedestrians 7.3% of admissions but 26.4% of deaths in hospital (both 2011–19); 61 deaths per 1,000 pedestrians aged 75+ admitted |
| Q4 | What happened to admissions in 2020, during the first COVID-19 restrictions? | Ch4: April 2020 admissions 32% below April 2019; cyclists the only group to rise (+16%) |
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

**Primary data.** All findings come from BITRE's hospitalised-injury publication (September 2023 release; BITRE, 2023b, 2023c, 2023d, 2023e), downloaded from https://www.bitre.gov.au/publications/ongoing/hospitalised-injury.

| Dataset | File | Structure (sheet `raw`) | Granularity | Used for | Update frequency |
|---|---|---|---|---|---|
| National hospitalised injuries 2011–2021 | `hospitalisation_injury_publication_sep2023.xlsx` | Tidy table: 117,919 data rows × 13 columns (86,140 rows after the Traffic filter) | Year × month × remoteness × cause × age group × sex × road user × counterparty | Ch1–Ch4 | Periodic BITRE release; this project uses the September 2023 release |
| State and territory hospitalised injuries | `state-and-territory-hospitalisation-injury-publication-2023.xlsx` | Five side-by-side blocks (state, road user, sex, age, counterparty); 3,835 table rows in total (176, 1,371, 352, 1,232 and 704 per block); 265 rows contain "n.p." | Six-monthly (Jan–Jun, Jul–Dec); excludes deaths within 30 days | Ch4 state check; Behind the Data | Periodic BITRE release; this project uses the September 2023 release |
| First Nations Peoples hospitalised injuries | `First-Nations-hospitalised-injuries-2023.xlsx` | Five side-by-side blocks (age, road user, age, remoteness, counterparty); 1,187 table rows in total (264, 351, 264, 132 and 176 per block); suppressed cells marked "n.p." (70 rows) | Six-monthly by Indigenous status | Ch5 | Periodic BITRE release; this project uses the September 2023 release |
| Data dictionary | `hospitalised-injury-data-dictionary-september-2023.pdf` | Definitions and caveats | — | All | Reissued with each release (September 2023 edition used) |

**Key attributes (national file):** calendar year, month, remoteness area of residence, cause of injury, age group, sex, road user, counterparty, count of cases, bed days, deaths in hospital (`Died_cases`), bed days of those who died, and Hospitalisations (cases minus deaths in hospital, the measure used in BITRE's Table 1). **Update frequency:** BITRE publishes the series in periodic releases; this project uses the September 2023 release, which covers calendar years 2011–2021. The state and First Nations workbooks are not tidy tables: each `raw` sheet holds five side-by-side blocks, so the table above counts rows per block.

**Supplementary data (context and denominators only).**

| Dataset | Publisher | Use | Licence |
|---|---|---|---|
| Estimated resident population (ERP) by single year of age, 30 June 2011–2021 (Australian Bureau of Statistics [ABS], 2026; ABS Data API, `ERP_Q`) | ABS | Per-100,000 rates; age-band populations | CC BY 4.0 |
| ERP by state, 30 June 2011–2021 (ABS, 2026) | ABS | State per-person rates (Behind the Data) | CC BY 4.0 |
| Aboriginal and Torres Strait Islander population, back-cast after the 2021 Census (806,090 in 2011; 898,515 in 2016; 983,709 in 2021; ABS, 2024) | ABS | Ch5 per-100,000 rates | CC BY 4.0 |
| Australian Road Deaths Database (ARDD), fatalities, October 2023 release (BITRE, 2023a) | BITRE via data.gov.au | Annual road deaths, 2011–2021 | CC BY 3.0 AU as recorded on data.gov.au (listing seen in search results; the page itself returned HTTP 403) |

Full source records, access dates and caveats are kept in `data/supplementary/SOURCES.md`.

**Data collection process.** BITRE compiles the tables from hospital admitted-patient records held by the Australian Institute of Health and Welfare (AIHW). The unit of count is a hospitalisation, not a person, so one person admitted twice is counted twice. Each record is classified by the patient's usual residence (state and remoteness), not by where the crash happened. We kept only records whose cause of injury is "Traffic" (road vehicle traffic crashes).

**Data quality assessment.** We found and documented six issues, and each one shapes a design decision (Section 3.2):

1. **Counting breaks.** Victoria (from 2012) and New South Wales (from mid-2017) stopped counting emergency-department-only cases as admissions. Victorian admissions fell 13.2% from 2011 to 2012 and NSW admissions 11.1% from 2017 to 2018 (`report/research/DATA_CHECKS.md`, Check 3). BITRE notes that the series is not directly comparable across these years (BITRE, 2023e), and national counts after them are probably lower than they would otherwise be. We mark both breaks on the Chapter 1 chart.
2. **Bed-day counting changed on 1 July 2015**, so stays and bed-day shares are compared only within 2016–2021.
3. **Deaths in hospital are incomplete for 2020–2021**, so death rates use 2011–2019 only.
4. **Suppression.** BITRE replaces small cells with "n.p." in the state and First Nations files (265 and 70 suppressed table rows, each with "n.p." in both the count and the bed-days column, so 530 and 140 cells; the smallest published cell is 5). We treat these as missing, never as zero. In the pooled 2016–21 First Nations road-user table there are 14 suppressed half-year cells for each group, all in small categories (bus, heavy vehicle, pick-up or van, other). BITRE's national raw file is not suppressed: it reports counts of 1 to 4 in its most detailed cells, and we publish only sums of those cells (Section 2.4.1).
5. **Indigenous status.** Records with status not stated are excluded from both groups. Together, First Nations and non-Indigenous hospitalisations fall short of the national total by 869 in 2011 and 530 in 2021. Recording of Indigenous status was incomplete at the start of the decade (88% of Indigenous patients were correctly identified in public hospital records in 2011–12; AIHW, 2013) and may have improved since.
6. **No exposure data.** There is no national count of trips or kilometres by walking, cycling or driving, so no finding can be read as risk per trip.

**Security, privacy and ethics.** The data are aggregated counts with no individual records, and every published figure is a sum of cells in BITRE's own release. The website is static, collects no personal data and sets no cookies; the only stored value is the reader's theme choice, and the one third-party request is for Google Fonts. Section 2.4 sets out the privacy, First Nations, language, graphical-integrity, accessibility, participant and licence checks, and lists the risks that remain. The BITRE workbooks' licence could not be confirmed, so we cite BITRE and do not redistribute the workbooks [[TEAM: confirm BITRE licence on bitre.gov.au/about/copyright in a browser]].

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

**Cleaning and transformation.** The workflow, `knime/BeyondTheRoadToll` (built and run in KNIME Analytics Platform 5.5.1; KNIME AG, 2025), is generated from small Python files (`processing/knime/build_workflow.py` and `sections/ch1.py`–`ch5.py`) so that it can be rebuilt exactly, but it contains only standard KNIME nodes. It has 112 native nodes: a five-node top-level clean-up chain and six labelled metanodes (Population and road deaths 10; Ch1 9; Ch2 14; Ch3 26; Ch4 20; Ch5 28). It writes seven CSV files. Figure 1 shows the top-level canvas and Figure 2 the Chapter 3 metanode.

- **Filtering.** Row Filter "Traffic only" keeps road-vehicle traffic crashes (86,140 of the 117,919 rows). Chapter sections then filter to the five main road users, to known ages, or to analysis windows (deaths 2011–19; bed days 2016–21; First Nations profile 2016–21).
- **Missing values.** In the national file, blank count cells mean no cases and are set to 0 ("Blank counts → 0"). In the state and First Nations files, "n.p." is converted to a *missing* value ("n.p. → missing") and excluded from sums, so shares are of published cells only.
- **Duplicates and double counting.** The national sheet is tidy, with one row per cell combination, so there are no duplicate records to remove. The main risk was double counting from aggregate codes in the ABS population file: code 8599 ("85 and over") would be counted twice if summed with single years. Only single years 0–100 are banded.
- **Normalisation and derived variables.** Population-normalised rates (hospitalisations per 100,000 people) and an index (2011 = 100) put groups of different size on one scale. Other derived variables are survivor bed days (bed days − died bed days); age bands for ABS population (Rule Engine); hospitalisations per 100,000 and per road death; three-year averages (2011–13 and 2019–21) and their percentage change, in counts and per person; deaths per 1,000 admitted with a 95% Wilson score interval (Wilson, 1927); average stay (survivors' bed days ÷ survivors); the 2015–19 monthly minimum, mean and maximum; percentage change 2020 against 2019; a compound-growth 2020 trend for cyclists (2019 × (2019 ÷ 2011)^(1/8)); non-Indigenous population (total ERP − First Nations ERP); and publication flags.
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

**Validation.** We built a second, independent implementation in Python with pandas (McKinney, 2010; `processing/reference/`) and compared all seven outputs cell by cell. All seven files match, with a maximum absolute difference of 0 (`processing/VALIDATION.md`). Two anchors are independent of both implementations: national annual hospitalisations equal BITRE Table 1 in all 11 years (34,033 in 2011 to 39,505 in 2021), and the First Nations and non-Indigenous totals equal the First Nations file's Table 1. Cross-checking found three bugs. The KNIME age rule `(8|1[0-6])` missed age 9; the reference double counted ABS code 8599; and KNIME's `round()` rounds halves to even, so Chapter 3 uses `floor(x + 0.5)`. Every number in the story is then traced to a file, filter and column in `data/processed/KEY_NUMBERS.md` (90 rows). That audit changed 11 numbers in the draft storyboard before any chart was built.

**Figure 1.** KNIME workflow, top-level canvas: clean-up chain (blue note), "Population and road deaths" metanode (yellow) and five chapter metanodes (green). [[SCREENSHOT: KNIME 5.5 GUI, knime/BeyondTheRoadToll opened, top-level canvas, all nodes executed (green)]]

**Figure 2.** Inside the "Ch3 Severity profiles" metanode, showing the analysis-window notes and the Wilson-interval and publication-flag nodes. [[SCREENSHOT: KNIME, Ch3 metanode opened]]

The workflow file `knime/BeyondTheRoadToll.knwf` is attached to the submission (Appendix H).

### 2.3 Data Exploration

We explored the data in two passes. The first pass, before the 27 November rebuild, was exploratory plotting in Python. The second was a set of targeted checks run on 2 December 2026 (`processing/research_checks/data_checks.py` and `data_checks_ch5.py`). The second pass re-derived 396 numbers from the national and state workbooks (384 matched exactly) and 113 from the First Nations workbook (108 matched) (`report/research/DATA_CHECKS.md`); the differences were corrected. The KNIME workflow produces the published numbers; the Python checks test whether the explanations we considered hold up.

**Summary statistics.**

| Measure | Value |
|---|---|
| Hospitalisations, 2011 → 2021 | 34,033 → 39,505 (+16%; +5,472) |
| Road deaths, 2011 → 2021 | −11.5% (1,130 deaths in 2021) |
| Admissions per 100,000, 2011 → 2021 (crude) | 152.3 → 153.8 |
| Age-standardised admissions per 100,000, 2011 → 2021 | 150.4 → 153.8 (+2.2%) |
| Share of the +5,472 rise explained by population growth | 93.1% |
| Change by road user, 2011 → 2021 | Cyclists +51.4%, car drivers +21.7%, motorcyclists +17.4%, car passengers −7.4%, pedestrians −15.3% |
| Share of the rise supplied by cyclists and motorcyclists | 74.7% |
| Deaths in hospital per 1,000 admitted, 2011–19 | Pedestrians 22, car drivers 6, cyclists 2; pedestrians aged 75+ 61; all road users aged 75+ 28 |
| April 2020 against April 2019 | 2,357 admissions, 32% fewer (1,131 fewer); the lowest month of 2011–2021 |
| First Nations hospitalisations, 2011 → 2021 | 1,167 → 2,220 (+90%); non-Indigenous 31,997 → 36,755 (+15%) |

**Initial observations.**

- The national count rose, but almost all of the rise is population growth. Ageing did not add to it: within-age rates rose slightly (+2.2% age-standardised). The flat national rate hides very different state paths: outside NSW and Victoria, the per-person rate rose 20.6%.
- The mix of road users changed. Cyclists grew fastest, and the proportional growth was largest at older ages (65 to 74: +138%; 75+: +142%), although ages 40 to 64 supplied the most extra admissions (about 1,009 a year, 46% of the cyclist rise, against about 528 a year, 24%, at 65+).
- Volume and severity rank road users differently. Pedestrians are a small share of admissions but take 13.1% of bed days (2016–21) and account for 26.4% of deaths in hospital (2011–19).
- 2020 offers a before-and-after comparison, though not a clean one. Admissions collapsed in April for every main road user except cyclists, whose admissions rose and stayed above the 2015–19 range from April to December. Most of the April fall was shared with other hospital activity: 70–92% of the fall also appears in non-crash admissions.
- First Nations hospitalisations rose far faster than everyone else's, even per person.

Figures 3 to 6 were regenerated on 4 December 2026 from the final processed files (`data/processed/*.csv`), so their windows match the published site: bed days 2016–21, deaths in hospital 2011–19, and 2011–13 against 2019–21 averages. They replace the exploratory images from the first pass. The script is `processing/research_checks/make_eda_figures.py` (Appendix H).

**Figure 3.** Annual hospitalised road-crash injuries, Australia, 2011–2021: counts (left) and crude rate per 100,000 (right), with the Victorian (2012) and NSW (2017–18) counting breaks marked. Neither y-axis starts at zero (counts from 32,000; rate from about 143), so that year-to-year movement is visible; over the whole period the rate changed only from 152.3 to 153.8. ![Annual hospitalisations and crude rate, 2011–2021](figures/eda/eda_fig3_annual.png)

*What we noticed.* Counts rose from 34,033 to a peak of 39,866 in 2019, but the crude rate peaked earlier, at 161.1 in 2016, and by 2021 (153.8) was close to its 2011 level (152.3), so most of the rise in counts is population growth. Both lines drop in 2020 (37,966 admissions; 148.0 per 100,000). Because of the counting breaks, later years are slightly understated.

**Figure 4.** Share of hospitalisations and bed days (2016–21) and of deaths in hospital (2011–19) for the five main road users, as a percentage of all road users. ![Share of hospitalisations, bed days and deaths in hospital by road user](figures/eda/eda_fig4_burden_share.png)

*What we noticed.* Pedestrians are 6.5% of hospitalisations (patients discharged alive, 2016–21) but 13.1% of bed days (2016–21) and 26.4% of deaths in hospital (2011–19), while cyclists are 19.0% of hospitalisations but only 11.2% of bed days and 5.6% of deaths (same windows). Car drivers (33.6%, 30.4% and 31.6%) are the only group whose three shares are similar. The 7.3% of admissions quoted in Sections 1.2 and 5 is a different window: it is the 2011–19 share of cases including patients who died, whereas Figure 4 uses 2016–21 hospitalisations.

**Figure 5.** Monthly hospitalised road-crash injuries (all road users) in 2019, 2020 and 2021, plotted by calendar month against the 2015–19 minimum–maximum range and mean. ![Monthly admissions 2019 to 2021 against the 2015 to 2019 range](figures/eda/eda_fig5_monthly.png)

*What we noticed.* April 2020 fell to 2,357, 32% below April 2019 and below the 2015–19 range of 3,166–3,488. Admissions returned to the 2015–19 range by June (3,024 against 2,940 to 3,206) and were above it in September, November and December 2020. In 2021 they were above the range in January, March and May and below it in August and October.

**Figure 6.** Change in hospitalisations per 100,000 people between the 2011–13 and 2019–21 averages, by age group and road user; hatched cells average fewer than 30 admissions a year. ![Change in hospitalisation rate by age group and road user](figures/eda/eda_fig6_age_roaduser.png)

*What we noticed.* The rise is concentrated in older cyclists (+78% at 65–74 and +92% at 75+) and older motorcyclists (+64% and +62%), while pedestrian and car-passenger rates fell in every age group. The only hatched cell is car drivers aged 0–7 (+215% on a very small base), which should not be read as a trend.

**Challenges encountered.**

1. **Choosing endpoints.** Comparing single years (2011 against 2021) produced much larger rises for small groups than comparing three-year averages, and a single noisy year could drive a headline. We adopted 2011–13 against 2019–21 averages as the primary encoding and changed the Chapter 2 headline from "tripled" to "more than doubled", which holds under both methods.
2. **Reconciling the First Nations file.** Early reconciliation against national totals failed by hundreds of records a year. The gap is explained by records with Indigenous status not stated and by whole cells suppressed as n.p. Once that was documented, Chapter 5 came back into scope.
3. **Method changes to story numbers.** The KEY_NUMBERS audit caught a linear trend (7,670) quoted where the processed file uses compound growth (7,584, so 2020 is 748 rather than 662 above trend). It also caught a share computed on the wrong window (6.6% → 6.5%), and a "largest state rise" that was in fact Tasmania on a tiny base (54 → 76, +40.7%) rather than Victoria (+40.5%, but the largest absolute rise, +409).
4. **Scale of the workflow.** Our first KNIME build grew to 463 nodes and 16 output files and became impossible to read. We rebuilt it on 27 November 2026 as the small, labelled 112-node workflow described in Section 2.2.
5. **Reconciling row counts and labels.** The national sheet's declared extent (rows 1 to 118,048) is larger than its data: it holds 117,919 data rows, and the rest are empty rows. We use the data-row count throughout. Chart labels use "Cyclist" (singular, in row and axis labels) and "Cyclists" (in titles and prose) for the data value "Pedal cyclist".

### 2.4 Ethical Considerations: Could Publishing This Hurt Anyone?

A story about hospital injuries can harm several groups. People in the records could be identified. Communities named in the story (First Nations people, older people, cyclists, pedestrians) could be blamed by how the numbers are framed. Readers, including bereaved or injured ones, could be tracked, distressed or shut out. Usability participants could be put at risk, and an overstated chart damages trust in data. Visualisations influence decisions, so designers owe more than accuracy (Correll, 2019), and "it is not only numbers but also the feeling of numbers that is important" (Kennedy & Hill, 2018).

We applied one test. A publication is acceptable if (1) no person can be identified from it; (2) no group is blamed or stigmatised by framing the data cannot support; (3) the charts do not mislead; (4) readers are not tracked; and (5) every claim is traceable. The evidence is in `report/design_book/ethics/ETHICS_EVIDENCE.md` (checks E1–E6). The website was not changed for this draft, so each unresolved problem is a residual risk tagged SITE FIX. Guidance we could not open is not relied on.

#### 2.4.1 Privacy of the people in the records

**The unit is a hospitalisation, not a person.** The BITRE data dictionary defines a separation as "an episode of care for an admitted patient" (BITRE, 2023e, p. 1) and places remoteness by "the usual residence of the patient" (BITRE, 2023e, p. 3). No file we hold or publish contains a name, address, date of birth or hospital.

**We add nothing finer than BITRE's own release.**

| Check | Result |
|---|---|
| `ch2_age_roaduser.csv` cells re-derived from the raw sheet | 385 of 385 exact |
| `ch4_monthly.csv` cells re-derived (all road users, 12 months, 11 years) | 132 of 132 exact |
| BITRE national raw sheet: traffic cells with a count of 1–4 | 60,390 (35,507 are a single case) |
| Cells where the single case died in hospital | 316 |
| Site CSVs: count cells tested, and cells of 1–4 | 3,754 and 302 (12 CSVs: the 7 chapter files in `website/data` and 5 in `website/data/research`; the 302 cells of 1–4 all sit in national-derived files) |
| Site cells crossing age with sex, remoteness or month | 0 |
| BITRE state and First Nations files: smallest published cell; "n.p." cells | 5; 265 (state) and 70 (First Nations) suppressed table rows, so 530 and 140 cells |

Every site cell is a sum of BITRE cells. BITRE's national file is far more detailed: it reports counts of 1 by month, remoteness, age, sex and road user (10,069 such combinations) without suppression. The data dictionary describes no suppression rule, so we report only what BITRE does: nothing below 5 in the state and First Nations files.

The source is also constrained in law. The AIHW, which supplies the hospital records, may publish only where "the publication does not identify the information subject" (*Australian Institute of Health and Welfare Act 1987* (Cth) s 29(2)(d)). The ABS treats a minimum-contributor threshold as standard control for small cells (ABS, 2021b) and calls the last of its Five Safes the check that results are non-disclosive before release (ABS, 2021a). We could not open the Office of the Australian Information Commissioner's guidance, so we make no Privacy Act claim. Our own rules add a layer: rates only with at least 100 cases and 10 deaths, stays only with at least 100 hospitalisations, and cells under 30 cases a year hatched.

**Verdict and limits.** We found no cell in our files that is finer than BITRE's own release. Two limits remain. First, this shows we add no risk beyond BITRE's release, not that the release is safe against someone with outside knowledge, such as a local news report; we ran no formal re-identification test. Second, our files do not enforce our own rule. In `severity.csv`, 178 of 280 rows have `publish_rate` = FALSE and the charts withhold them, but 176 still hold deaths per 1,000 and interval values in the downloadable file, and 98 rows have 1–9 deaths. `ch4_monthly.csv` holds 263 counts of 1–9 for road users no chart draws. [[SITE FIX: blank `died_per_1000`, `ci_low`, `ci_high` and `avg_stay` in `severity.csv` where the publish flag is FALSE; drop the undrawn road-user rows from `ch4_monthly.csv`]]

#### 2.4.2 First Nations data: sovereignty, framing and caveats

Chapter 5 uses data about Indigenous people that others collected and govern. The CARE Principles name an ethics principle "to minimize harm, maximize benefits, promote justice, and allow for future use" (Carroll et al., 2020). Maiam nayri Wingara defines Indigenous Data Sovereignty as "The right of Indigenous Peoples to exercise ownership over Indigenous Data" (Maiam nayri Wingara, n.d.), and Walter (2026) confirms these principles still guide national policy. The Code of Ethics of the Australian Institute of Aboriginal and Torres Strait Islander Studies (AIATSIS) rests on four principles, including Indigenous self-determination and leadership (AIATSIS, 2020, as cited in CASRAI, n.d.; we could not open the Code). We use public aggregates held by BITRE and AIHW, and First Nations people took no part in our design or publication decisions.

The main framing risk is deficit discourse. Walter (2016) names the "five Ds" of data on Indigenous people: "disparity, deprivation, disadvantage, dysfunction and difference". Deficit discourse "is a barrier to improving health outcomes" (Fogarty et al., 2018). A chart that only shows one group's rate above another's risks this pattern.

**What the site does.** It uses BITRE's terms, has no "behaviour" or "disadvantaged" in the Chapter 5 text (E4), attributes cause to structure and place (`index.html:376, 377, 391`), and shows per-100,000 rates by default. It prints the limit beside the claim (`index.html:342`): "Recorded rates vary with Census population denominators and how completely hospitals record Indigenous status … These hospital records describe outcomes, not blame."

The caveat is warranted. Nationally, "An estimated 88% of Indigenous patients were correctly identified in Australian public hospital admission records in 2011-12", but 58% (46–69%) in the Australian Capital Territory, and from "77% (72-81%) in major cities to 99% (96-100%) in very remote areas" (AIHW, 2013). We found no newer study, so any correction for later years is a hypothesis (`report/research/DATA_CHECKS.md`). Our checks bound the rise without explaining it away. Between 25% (every correction at its extreme) and 76% (population growth only) of the rise in counts remains, and 57% after two corrections. The per-person rise is +55.9% as shown, +37.2% after the identification correction, and +14% with a Census-based 2011 denominator as well.

**What is not yet safe.**
- Chapter 5 says "57–76% of the decade's count rise remains real", omitting the 25% floor, and gives the headline +56% ("1.5×") without the +37% and +14% alternatives. One stark number about a named community can be read as a verdict on it. [[SITE FIX: show the 25% floor and the +14% to +56% range in Chapter 5, or link `causes.html#c4` from its caveat; change "remains real" to "remains after these corrections"]]
- The kicker "Who Is Left Behind", the nav label "Left Behind" and "the widest gap" lean towards deficit framing. [[SITE FIX: use a neutral label such as "Who carries the burden", and "difference" for "gap"]]
- No Aboriginal or Torres Strait Islander person reviewed Chapter 5. We recommend that review as future work (Section 5), before any release beyond the unit.

#### 2.4.3 Blame, stigma and respectful language

We audited all page text and chart strings (E4). "Accident" appears 0 times and "crash" 48. There are 0 blame words (careless, reckless, fault, negligent, speeding, drink, distracted), 0 uses of "behaviour", and 0 of "elderly", "frail", "senior" or "victim". The one "blame" is the Chapter 5 disclaimer. BITRE's category names contain "accident"; we say "crash" except when quoting one.

The guidance is uneven. Injury Matters (n.d.) lists "accident" as incorrect because it "Implies the incident happened spontaneously, without reason or human intervention", and warns against language that "negatively generalises the persons' behaviour to a whole subgroup of people". The Associated Press rule is narrower, applying when negligence is claimed or proven (AP Stylebook, as cited in Schmitt, 2016), so we do not say the word is banned.

An experiment found that shifting from pedestrian- to driver-focused language reduced victim-blaming (Goddard et al., 2019; read through a press release). The Safe System places responsibility on design: "The Safe System recognises that people will make mistakes and may have road crashes" (Department of Transport and Planning, 2025; see also International Road Assessment Programme, n.d.). We could not open the National Road Safety Strategy 2021–30. For older people, the Solutions page rebuts "Older people should stay off the road" as "Not supported and not fair" (`solutions.html:382`). Ageism is "when age is used to categorize and divide people in ways that lead to harm, disadvantage, and injustice" (World Health Organization [WHO], 2021). We found no verified Australian guidance on "older people" against "elderly", so that choice is our judgement.

Causal overreach is a quieter form of blame, or of false comfort. Four lines go beyond what hospital counts can show (ethics check E4):
- "Safer cars solved half the road toll" (`index.html:388`): no figure gives "half", and the data hold no cause.
- Policies "left the vast non-fatal bulk untouched" (`index.html:179`): the data have no policy variable.
- Rural "high-speed" roads "raise crash risk" (`index.html:376`): records hold residence, not crash site or speed.
- Gravel and bollards "trigger nearly half of older-rider hospitalisations" (`index.html:198`): the 44% is the share with counterparty "non-collision".

[[SITE FIX: reword as description, for example "Deaths fell; injuries did not"; mark mechanisms as context from the literature]]

#### 2.4.4 Graphical integrity

Tufte (2001) includes a section on detecting graphical deception, and "The data never speak for themselves" (D'Ignazio, as quoted in Dizikes, 2020), so each chart carries its context. Our checks (E5):

| Check | Result |
|---|---|
| Baselines | Bar charts, Ch2 B and Ch4 A start at zero (`ch2.js:353`, `ch3.js:244`, `ch4.js:276`, `ch5.js:499`) |
| Non-zero axes | Ch1 A (70–120) and Ch5 A index view (80–220) are line charts with the 100 baseline drawn and the axis titled "Index, 2011 = 100" (`ch1.js:157,180,187`) |
| Dual axes, 3-D, area distortion | None |
| Counts against rates | Toggles on Ch1, Ch2 and Ch5; rates are the Ch5 default |
| Counting breaks marked | Ch1 (Vic 2012, NSW 2017, `ch1.js:169-170`); Ch5 index subtitle (`ch5.js:169`) |
| Low or suppressed cells | Hatched under 30 a year (`ch2.js:155-178`); rates withheld (`ch3.js:122-123`); n.p. excluded and disclosed |
| Uncertainty | 95% Wilson intervals on Ch3 rates |

Residuals. Ch2 and Ch4 compare periods spanning both counting breaks without marking them, and the Ch5 headline rate has no interval where it first appears. [[SITE FIX: add the "Vic 2012 / NSW 2017 counting changes lower later counts" note to Ch2 and Ch4; show the Ch5 interval or link to the check]] The unit is misdescribed: the site says "108 Australians a day" and "One square is one person" (`index.html:113,144,169`), but one person admitted twice counts twice (the dictionary's criteria "minimise" double counting, not remove it). [[SITE FIX: say "admissions" for "people"; add "These are hospital admissions, not people; records are by home address, not crash location"]] Two outside facts lack a visible citation: the pedestrian speed-fatality figures (`index.html:247,277`) and "1,314 in 2025" (`index.html:144`). [[SITE FIX: cite them]] The site never says in one sentence that raw counts cannot be compared across groups of different size (E6). [[SITE FIX: add that sentence near the top]]

#### 2.4.5 Readers: privacy, distress and access

**Tracking.** A scan of 30 website files found no cookies, analytics, forms, iframes, outbound links or cross-origin `fetch` calls. One value is stored, the theme choice (`localStorage` key `btrt-theme`, `js/shell.js:54`), and it is never sent anywhere. The single third-party request is Google Fonts on the three live pages (`index.html:9-11`), which discloses the reader's IP address, user agent, language and referring page to Google. The README's "no CDN at runtime" (`website/README.md:3`) is therefore wrong. [[SITE FIX: self-host Newsreader and Public Sans, delete the font links, correct the README]]

**Imagery and tone.** Seven photographs show streets and places. None shows a crash, an injury or a close-up of an identifiable person, and none carries GPS data (E3). Two cautions: `hero-street.jpg` shows about nine small pedestrians with faces visible, and `ch1-hospital.jpg`, a stock physiotherapy photo under "non-fatal trauma", could be read as a crash patient. There is no content note. [[SITE FIX: caption stock photos "Illustrative photograph"; crop or replace the hero image; add a one-line content note]]

**Access as fairness.** Following WCAG 2.2 "will make content more accessible to a wider range of people with disabilities" (Campbell et al., 2024). Our audit of 4 December 2026 (`report/design_book/audit/A11Y_AUDIT_V3.md`; axe-core 4.14.1, 12 runs; Deque Systems, 2026) found 98 axe node-hits over two rules, no data-table alternative to the charts (the "Show the numbers" tables were removed in v3) and no screen-reader testing. Section 4.1 gives the full results and keeps them apart from the earlier Iteration 2 audit ("0 axe-core violations", 28 November). Readers who browse by screen reader or use only the keyboard cannot read the numbers as a table. Fixes 1 to 3 in Appendix G address both gaps. We make no legal claim under the *Disability Discrimination Act 1992* (Cth): we could read only its table of contents.

#### 2.4.6 Usability participants

Section 4.2 plans five or six (P1–P6) adult volunteers in 25-minute think-aloud sessions; none has been run. Participation will be voluntary and start with consent. Only task outcomes, times, SUS scores and notes are recorded, under labels P1–P6 with no names. The tasks ask for no personal information, though some participants may have lived experience of road injury. The information sheet and consent form (Appendices A and B) say that participants may stop at any time, that no audio, face or screen is recorded (written notes only), and that notes are destroyed after marks are released.

The framework is the *National Statement on Ethical Conduct in Human Research*, as described by Curtin University (n.d.). The 2023 edition has been superseded: both pages we opened say the 2025 edition took effect from 23 June 2026 (Curtin University, n.d.; MinterEllison, 2026), though one search result gave another date and nhmrc.gov.au did not respond. We could not read the Statement, so we rely on none of its tiers. Section 4.2.4 sets out the safeguards and the open question of ethics review: Swinburne's pages say educational exercises "do not usually require review" (Swinburne University of Technology, n.d.-b) but do not rule on our test. The sessions are our judgement of low risk, nothing more.

#### 2.4.7 Licences and attribution

| Source | Licence | What we can say |
|---|---|---|
| BITRE hospitalised-injury workbooks | Not confirmed | The three workbooks contain no licence statement (the Cover sheet is an image; the Index sheet has none) and bitre.gov.au could not be reached. We therefore cite BITRE and AIHW, publish only derived aggregates and do not redistribute the workbooks (see Section 2.1 for the open check on the licence). |
| ABS population and First Nations estimates | CC BY 4.0 (verified) | Material "is to be attributed to this department" (ABS, n.d.). CC BY also requires a licence link and a note that changes were made (Creative Commons, n.d.-b); our rates are derived. We did not check whether the licence covers the ABS Data API host. |
| Australian Road Deaths Database | CC BY 3.0 AU, as recorded in our source log | Unverified: data.gov.au returned HTTP 403. If correct, we must credit author and title, keep copyright notices and say we changed the data (Creative Commons, n.d.-a). |
| Seven Wikimedia Commons photographs | CC BY (2.0, 2.5, 4.0), CC BY-SA (2.0 twice, 4.0), public domain, per `CREDITS.md` | We did not open the Commons file pages. "reusers must attribute the work by providing a credit line" with "the name of the Original Author (or pseudonym, if applicable) if supplied" (Wikimedia Commons, n.d.-a). |

The photo gap is a compliance failure, not a harm to people pictured. Six of the seven licences need attribution and no credit appears on the site. `CREDITS.md` is linked from no page and lists no authors. The hero photo's EXIF reads "All rights reserved", which conflicts with its stated CC BY-SA 2.0 licence. CC BY-SA adaptations must stay under the same licence (Wikimedia Commons, n.d.-b). [[SITE FIX: add a photo-credits block (author, title, licence, link, "cropped" where changed) to `index.html` and `solutions.html`; add author names to `CREDITS.md`; recheck the hero photo's licence on its Commons page]]

#### 2.4.8 Summary of risks

| # | Risk | Who could be harmed | Evidence | Mitigation in place | Residual risk and action |
|---|---|---|---|---|---|
| 1 | Re-identification from small cells | People hospitalised | 302 cells of 1–4 (all in national-derived files) in 12 CSVs, none crossed with sex, residence or month; 385/385 and 132/132 cells re-derive; BITRE raw has 60,390 cells of 1–4 | Aggregates only; own thresholds; nothing finer than BITRE | Low. Not tested against outside knowledge |
| 2 | Withheld rates still in `severity.csv` | None directly; trust | 176 of 178 withheld rows carry rates | Charts withhold them | Low. [[SITE FIX]] (App. G #5) blank them |
| 3 | Admissions presented as people | Readers; people admitted twice | `index.html:113,144,169`; dictionary p. 1 | Unit stated in Design Book | Medium. [[SITE FIX]] (App. G #10) say "admissions" |
| 4 | One stark First Nations figure | First Nations people | "57–76%" omits the 25% floor; +56% against +37% and +14% | Caveat "outcomes, not blame"; rates by default | Medium. [[SITE FIX]] (App. G #6) show range and floor |
| 5 | Deficit labels; no First Nations review | First Nations people | "Left Behind", "widest gap"; no reviewer | Structural framing; BITRE terms | Medium. [[SITE FIX]] (App. G #7) relabel; review as future work (Section 5) |
| 6 | Causal claims the data cannot support | All readers; groups blamed | `index.html:179,198,376,388` | None | Medium. [[SITE FIX]] (App. G #8) reword |
| 7 | Uncited outside facts | Readers | `index.html:144,247,277` | Sources kept in repository | Low. [[SITE FIX]] (App. G #11) cite |
| 8 | Breaks unmarked in Ch2 and Ch4; no Ch5 interval | Readers | E5 | Zero baselines, labelled index, hatching | Low. [[SITE FIX]] (App. G #9) add notes |
| 9 | Google Fonts request | Readers | `index.html:9-11`; IP and user agent sent | No cookies, analytics or forms; one local key | Low. [[SITE FIX]] (App. G #13) self-host |
| 10 | Distress; no content note | Bereaved or injured readers | No note; "do not make it home" | No injury images; neutral terms | Low. [[SITE FIX]] (App. G #14) one-line note |
| 11 | Exclusion by inaccessible charts | Readers with disability | 98 node-hits, 2 rules; no data tables; no screen-reader test | Keyboard, contrast, reduced motion; 0 best-practice hits | Medium. [[SITE FIX]] (App. G #1 to #4) tables and fixes |
| 12 | Usability test without confirmed review | Participants | Swinburne pages give conditions, not a ruling | Voluntary, consent, P1–P6 | Low. [[TEAM]] (see Section 4.2.4) confirm with tutor |
| 13 | Licence and attribution gaps | Data providers; photographers | BITRE unconfirmed; 0 of 6 required credits shown | Derived aggregates only; no raw workbooks | Medium. [[TEAM]] (see Section 2.1) confirm the BITRE licence; [[SITE FIX]] (App. G #15) add credits |
| 14 | People visible in hero photo | Pedestrians pictured | About 9 small figures; EXIF "All rights reserved" | Public place; no close-ups | Low. [[SITE FIX]] (App. G #14) crop or replace |

**Conclusion.** We found no way the published data could single out a person, no blame language and no misleading axis, but not every risk is controlled. Six are medium: the "people" wording, the First Nations headline, the deficit labels and missing review, the four causal lines, accessibility, and attribution. All can be fixed on the site. Until they are, we judge the site acceptable for a classroom assessment and not yet ready for wider public release. Two judgements rest on the team alone: that the usability test needs no ethics review, and that the BITRE licence permits our use.

---

## 3 Visualisation Design

### 3.1 Website Design

**Information architecture.** The final site (v3; the version names are defined in Section 4.1) has three pages, linked from a masthead navigation in this order:

1. **Investigation** (`index.html`): the five-chapter data story and the closing verdict. This page carries the assessment's narrative.
2. **Solutions** (`solutions.html`): evidence-graded measures and personal actions, framed as context drawn from the literature.
3. **Behind the Data** (`causes.html`): four statistical checks that test the main story's claims (population growth, state counting rules, hospital-wide effects in April 2020, and First Nations recording). These serve the secondary audience.

An older combined page, `causes-solutions.html`, is now an empty redirect: its Behind the Data hashes (`#causes-section`, `#c1` to `#c4`) go to `causes.html`, and every other address goes to `solutions.html`, keeping its hash.

**Page structure (Investigation).**

- **Masthead.** Site name, a three-item navigation (Investigation, Solutions, Behind the Data) with disclosure flyouts (a Menu button below 720px), and a thin reading-progress bar along the top edge.
- **Section tracker.** A strip of chapter links (01 Paradox, 02 Over-65s, 03 Severity, 04 Lockdown, 05 Equity, then Verdict) that highlights the current chapter while the reader scrolls. The light/dark theme switch sits in the tracker row. From 720px the header, with its tracker, is sticky. On phones only the progress bar stays fixed: the tracker becomes a swipe strip that scrolls away with the page, and readers return to the roadmap or the Menu to jump between chapters.
- **Hero.** Kicker, headline, standfirst, byline, a documentary photograph, a three-figure stat rail (1,130 road deaths in 2021; 39,505 admissions; 35 admissions per death) and a five-step roadmap linking to each chapter.
- **Five chapter boards.** Each board has the same order: part label, headline stating the finding, two short topic paragraphs that carry the key numbers, a captioned photograph, an "Explore" bar with the board's controls and a live "Showing: …" chip, then two linked panels. Chart A is the main evidence; Chart B is the supporting or "why" view. A source line follows, then a "story turn" (what may explain the pattern, and a bridge to the next chapter).
- **Verdict.** A closing section that pulls the five findings together, followed by cards linking to the other two pages and a footer.

**Layout.** The text column is 720px wide; boards break out to 1,140px. Below 980px the two panels stack (A above B), so phones and tablets always read the evidence first and the supporting view second. From 980px they sit side by side at 7:5 (Chapters 1, 2 and 4) or 6:6 (Chapters 3 and 5). Controls sit directly above the charts they change, so cause and effect stay in one view; on phones they run full width at 44px tall (the `--tap` token).

**Wireframes.** We drew wireframes twice. The first set, **Iteration 1 (v1, 27 November)**, was drawn for the first article version of the site as low-fidelity SVGs. Grey shows structure, blue shows interactive controls, and chart shapes are illustrative. It fixed the decisions that carried through to v3: headlines that state findings, controls directly above their chart, caveats beside the claim they qualify, and a mobile-first layout at 375px. Section 4.1 records how the layout then moved from 14 single figures to five two-panel boards. The second set shows the **final v3 structure** and was drawn from the finished markup and styles: the masthead and sticky section tracker, the hero, the repeating board with its Explore bar and linked Chart A and Chart B, the mobile layout and the three-page site map. All values and chart shapes in the wireframes are illustrative; the live numbers come from the data files. Figures 7 to 9 show the Iteration 1 wireframes and Figure 10 its storyboard; Figures 11 to 14 show the v3 structure.

**Figure 7.** Iteration 1 (v1, 27 November): wireframe, whole page, desktop 1280px. ![Iteration 1 wireframe, whole page, desktop](../figures/wireframes/00_page_overview_desktop.png)

**Figure 8.** Iteration 1 (v1, 27 November): wireframe, whole page, mobile 375px. ![Iteration 1 wireframe, whole page, mobile](../figures/wireframes/00_page_overview_mobile.png)

**Figure 9.** Iteration 1 (v1, 27 November): wireframe, Chapter 3, desktop. ![Iteration 1 wireframe, Chapter 3, desktop](../figures/wireframes/ch3_desktop.png)

**Storyboard, Iteration 1.** The first interaction storyboard follows Sam through eight steps on a phone (Figure 10). Sam reads the lede and its unit chart; switches Chapter 1 to per 100,000; finds their own group in the Chapter 2 heatmap and opens its yearly line; steps Chapter 3 from admissions to harm; switches Chapter 4 from all road users to cyclists; switches Chapter 5 from index to per 100,000; and finally opens the sources. Each frame records the user action, the system response and what Sam learns. Two parts of it did not survive into v3: the Chapter 3 three-step stepper became a two-way switch, and the "Show the numbers" tables of frame 8 are not in the current build (Section 4.1).

**Figure 10.** Iteration 1 (v1, 27 November): interaction storyboard, eight frames. ![Iteration 1 storyboard, eight frames](../figures/storyboard/storyboard_overview.png)

**Final structure (v3).** The v3 wireframes answer the same questions as v1 for the finished site. At desktop width (Figure 11) the page is a sequence of equal-width boards, each with the same parts, instead of one narrow article column. The hero gives the argument in three numbers and a five-step roadmap before any chart, and the tracker keeps the reader oriented.

**Figure 11.** Final v3 structure of the Investigation page at 1280px (wireframe): masthead with reading-progress bar, sticky section tracker, hero with stat rail and roadmap, five two-panel boards, verdict and footer. ![v3 wireframe, Investigation page, desktop](figures/wireframes_v3/v3_page_overview_desktop.png)

Figure 12 shows the repeating unit, using Chapter 3 (Figure 16 shows the built board for comparison). One control change redraws both panels, flashes them briefly and rewrites the "Showing: …" chip. In Chapter 3, hovering, tapping or focusing a bar opens a tooltip only; clicking a road-user row in Chart A sets the road user for Chart B, the same as the select.

**Figure 12.** Wireframe of one v3 board (Chapter 3) at 1280px, with the linked interaction: either control redraws Chart A and Chart B; selecting a row in Chart A sets the road user in Chart B. ![v3 wireframe, one board, desktop](figures/wireframes_v3/v3_board_desktop.png)

Figure 13 shows the phone layout. Below 720px the navigation sits behind a Menu button and opens as an inline list, and the tracker is a swipe strip that is not sticky. Below 980px the panels stack, with Chart A above Chart B.

**Figure 13.** Wireframe of the v3 Investigation page at 375px: Menu button, swipeable tracker, stacked hero, a board with controls above Chart A and Chart B, and the stacked verdict cards. ![v3 wireframe, Investigation page, mobile](figures/wireframes_v3/v3_page_overview_mobile.png)

The site map (Figure 14) shows how readers move between the three pages. The masthead and footer link all three, so any page is one click from any other, and the Investigation page ends with cards to Solutions and Behind the Data.

**Figure 14.** Site map of the final site: Investigation, Solutions and Behind the Data, with their section anchors, shared navigation, and the redirect from the former combined page. ![v3 site map](figures/wireframes_v3/v3_site_map.png)

**Storyboard, final (v3).** The final storyboard (Figure 15) has six frames and uses only interactions that exist in the code (`shell.js`, `common.js`, `ch3.js`, `ch5.js`). Sam lands on the hero and scrolls past it to the three-figure rail (1,130 road deaths, 39,505 admissions, 35 admissions per death); taps "03 Severity" in the tracker; taps "Days in hospital" in the Chapter 3 Explore bar and sees both panels respond (pedestrians are 6.5% of admissions but 13.1% of bed days, 2016–21); taps the Pedestrian bar to open a tooltip; scrolls to Chapter 5, tries the index view and then taps "Per 100,000" (First Nations about 145 to 226 per 100,000 against about 149 in both years for non-Indigenous people); and finally taps the "Behind the Data" card at the verdict. Each frame records the user action, the system response and what Sam learns. In frame 4 the tooltip text indicates the kind of content rather than its exact wording.

**Figure 15.** Final interaction storyboard (v3): six frames showing Sam's user action, the system's response and what Sam learns. ![v3 storyboard, six frames](figures/wireframes_v3/v3_storyboard.png)

**Figure 16.** The built Chapter 3 board at 1280px (light theme): Explore bar, Chart A and Chart B, source line. Compare with Figure 12. [[SCREENSHOT: v3 index at 1280px, Ch3 board, light theme]]

**Supporting pages: Behind the Data and Solutions (context, not core findings).** The two other pages give context for the investigation. *Behind the Data* (four statistical checks, listed above) has its own linked chart panels (Section 3.3). *Solutions* is different in kind. It grades road-safety measures and personal actions using published evaluations and guidance from outside this project, and presents them through a street illustration, a ranked list and scenario bars. The effect sizes and costs on that page belong to the cited studies. Our hospital data cannot show whether any measure works, and the page says so. We therefore treat it as supporting reading for the secondary audience, not as a finding, and we assess neither page as a visualisation beyond the interaction summary in Section 3.3. The same caution applies to causal sentences in the "story turn" paragraphs: Section 2.4.3 lists four that go further than the data allow, and Section 5 proposes rewording them.

*Sources quoted on these pages.* The pages quote or draw on 55 outside sources, all listed under "Sources quoted on the website" in the References. They fall into five groups.

- **Speed and fatality risk.** The Chapter 3 caption and the Solutions page quote pedestrian fatality risk of about 5% at 30 km/h, 13% at 40 km/h and 29% at 50 km/h (Hussain et al., 2019). The Solutions page also names the National Road Safety Strategy 2021–30 as a source for these figures, but we could not open it, so we cite only the meta-analysis. The Chapter 1 text quotes 1,314 road deaths in 2025 (preliminary; BITRE, 2025b).
- **Personal Risk Guide cards.** Cicchino (2022), Keay et al. (2012), Kwan and Mapstone (2006), Richmond et al. (2014), Sherrington et al. (2019) and Teschke et al. (2012).
- **Measure dossiers and cost figures (roads, speed and vehicles).** Austroads (n.d., 2023, 2026); BITRE (2022, 2025a); Cameron et al. (2008); Curtin-Monash Accident Research Centre (2016); Department of Infrastructure, Transport, Regional Development and Communications (2021); Elvik (2017); Independent Health and Aged Care Pricing Authority (2026); Lawrence et al. (2020); Main Roads Western Australia (2021, 2026); Meuleners et al. (2011); Monash University Accident Research Centre (2026); National Road Safety Data Hub (n.d.); NZ Transport Agency Waka Kotahi (n.d.); SA Department for Infrastructure and Transport (2023); Stephan et al. (2019); Wilson et al. (2010); and the instruments *Vehicle Standard (Australian Design Rule 98/01) 2021* (Cth), *Vehicle Standard (Australian Design Rule 98/02) 2026* (Cth) and *Vehicle Standard (Australian Design Rule 107/00) 2026* (Cth).
- **Measure dossiers (cycling, Aboriginal road safety, child restraints and licensing).** Australian Law Reform Commission (2017); Brameld and Meuleners (2018); Cullen et al. (2016, 2017, 2018); De Rome et al. (2014); Hunter et al. (2014); Infrastructure Victoria (2025); Keay et al. (2018); Klauzner (2021); Mulvaney et al. (2015); Municipal Association of Victoria (2023); Queensland Department of Transport and Main Roads (2016a, 2016b, 2018).
- **COVID-19, the 2031 outlook and emerging risks.** D'Elia et al. (2023); ABS (2023); the Australian Competition and Consumer Commission (2026); the Federal Chamber of Automotive Industries (2026); Monash Lens (2025); St Vincent's Hospital Sydney (2026); and UNSW Newsroom (2026). The Behind the Data page uses ABS (2018) and AIHW (2013), and the Chapter 3 note on taller vehicle fronts rests on Robinson et al. (2026).

The grouping is ours, by topic; we did not check which page cites which source beyond the Chapter 3, Chapter 1 and Behind the Data uses stated above.

### 3.2 Visualisation Design

Every chart has one job: it supports the claim in its title. Titles state findings ("Pedestrians: 7% of admissions, 26% of deaths in hospital", both 2011–19) rather than describe axes. All charts are drawn with D3 (Bostock et al., 2011; Bostock, 2024), which binds data rows to marks, so one shared tooltip and one keyboard routine can serve every chart.

**Chart types and why they fit.**

| Board | Chart A (main) | Chart B (supporting) | Why these forms |
|---|---|---|---|
| Ch1 The paradox | Indexed line chart (2011 = 100): hospitalisations, road deaths, population; toggle to per 100,000 | Unit chart: one filled square for a road death and one outlined square for each admission (the site's caption says "person"; see Section 2.4.4), for the selected year | Indexing compares series that differ by orders of magnitude without a dual axis. The unit chart turns the ratio of 35 into countable squares. |
| Ch2 Over-65s | Heatmap: road user × age band, % change on 3-year averages (counts or per person) | Line chart: yearly admissions 2011–2021 for the selected cell, with both 3-year windows shaded | A heatmap shows change across two categorical dimensions at once and lets readers find their own cell. The line shows that the change is a trend, not one odd year. |
| Ch3 Severity | Paired horizontal bars: share of admissions against share of deaths in hospital (or of bed days), five road users | Dot plot by age band with 95% interval whiskers: deaths per 1,000 admitted (or average stay), chosen road user against all road users | Paired bars on a common baseline make the "two rankings" contrast a length comparison. Dots with whiskers show rates honestly, with their uncertainty. |
| Ch4 Lockdown | Monthly line: 2020 against 2019, over a grey 2015–19 range band with a dotted 2015–19 mean | Diverging bars: % change 2020 against 2019 for the selected month, by road user, with an "All road users" reference line | The band defines "normal" for each month, so 2020 can be seen leaving it. Diverging bars separate falls from the single rise. |
| Ch5 Equity | Two lines: First Nations and non-Indigenous, per 100,000 (2011, 2016, 2021) or indexed counts (2011 = 100) | Paired bars: each group's road-user mix, or its area of residence (shares within the group, pooled 2016–21) | Rates on one shared scale show the gap opening. Within-group shares compare composition without implying risk per trip. |

**Graphical integrity.** Our checks draw on Tufte's (2001) graphical-integrity tests (proportional marks, clear baselines, data shown in context), plus our own rule of no dual axes.

- **Counts are not rates.** Chapters 1, 2 and 5 have a counts/per-person toggle. The Chapter 2 per-person change is computed from unrounded averages and population (cyclists 65–74 +78%), not by re-rounding the stored 78.5. Where no denominator exists (remoteness, state in Chapter 4, road-user mix), we show shares *within* a group and say so in the subtitle.
- **No dual axes.** Different magnitudes are handled by indexing (Ch1, Ch5), by per-person rates, or by separate panels.
- **Zero baselines and shared scales.** Bars start at zero. The Ch5 groups share one y-scale. The diverging bars are centred on a labelled zero, with "← fewer admissions" and "more →" hints. The two line charts that do not start at zero (Ch1 A, 70–120, and the Ch5 A index view, 80–220) draw the 100 baseline and title the axis "Index, 2011 = 100".
- **Measurement breaks are drawn.** Grey bands mark the Victorian (2012) and NSW (2017) counting changes on the Ch1 lines. Ch3 subtitles state the windows (deaths 2011–19; bed days and stays 2016–21). Ch2 and Ch4 compare periods that span both breaks without marking them (Section 2.4.4).
- **Uncertainty and small numbers.** Ch3 rates show 95% Wilson intervals and are drawn only where there are at least 100 cases and 10 deaths. Heatmap cells averaging under 30 admissions a year are hatched, and their value text is greyed so that a noisy cell cannot read as the headline. Suppressed (n.p.) cells are excluded, never drawn as zero.
- **Caveats next to claims.** Each board has a source line under it, and Chapter 5 has a printed caveat about recording and denominators.
- **One source of truth for numbers.** Most numbers in the topic sentences and several panel titles are `data-fill` spans that `facts.js` recomputes from the CSVs on load; some headline and story-turn numbers are typed text (for example "1 in 14", "1 in 4", "1.5×", "a third", "more than doubled", "+15%", "93%", "57-76%", "41%", "44%", "1,314"). A mismatch with the written fallback is logged and counted on the page (`data-fill-mismatches`), so any drift between the filled prose and the charts is detected on load.

**Accessibility (colour, type, contrast).** The palette is a small semantic set defined as CSS tokens in `css/tokens.css` and overridden by the v3 editorial system in `css/editorial.css`. Crimson `--rise` (#B8291E) marks rises and harm; navy `--fall` (#0B4F8A) marks falls; grey `--context` (#737B86) marks comparison series; purple `--accent2` (#6B3FA0) is reserved for the First Nations series. A dark theme redefines every token. Body text is Newsreader at 18px with a line height of 1.64; interface and chart labels are Public Sans at 13–14px. We re-checked the v3 palette on 4 December 2026 in both themes (`report/design_book/audit/A11Y_AUDIT_V3.md`; WCAG 2.2 thresholds from Campbell et al., 2024).

- **Contrast of text.** Against white, crimson is 6.1:1, navy 8.4:1 and purple 7.4:1, all above the WCAG 2.2 AA minimum of 4.5:1 for text (Campbell et al., 2024). Every other text token (ink, soft ink, muted, tooltip) passes 4.5:1 on all five surfaces in both themes. The exception is `--context`: 4.28:1 on white (3.92:1 on the surface tone and 3.61:1 on the band tone), so it must never be used for text. The code uses it only for lines, dots, bar fills and unit squares, never for text, where the minimum is 3:1.
- **Contrast of graphics.** Every chart colour (rise, fall, accent, context, focus and muted) meets 3:1 against the panel, paper and band surfaces in both themes. Decorative hairline rules are lower (1.40:1 light, 1.46:1 dark); they are not component boundaries.
- **One text failure.** The white 11px bold `.pin-code` label on the dark-theme `--rise` fill (#F07167) on the Solutions page is 2.89:1, below 4.5:1. [[SITE FIX: change the dark-theme `.pin-code` colour (css/pages.css) to the dark paper colour, or darken the pin fill]]
- **Colour-vision simulation.** We simulated protan, deutan and tritan vision and measured the smallest CIEDE2000 difference between series that share a chart. The minimum is 14.9 (dark theme, Ch1 deaths against population, deutan); the light-theme minimum is 19.1 (tritan). The Ch2 and Ch4 rise/fall pair stays above 38 in both themes.
- **Redundant encodings.** Colour is never the only cue: Ch1 uses solid, dashed and dotted lines and direct end labels; Ch3 uses filled and open dots; Ch5 uses solid against dashed lines, named Highlight buttons and the First Nations bar placed on top; Ch2 prints the signed percentage in every cell and uses hatching; and Ch4 bars carry signed value labels.

**Scalability (responsiveness).** Charts are sized from their container width (`Viz.responsive`). They redraw only when the width changes, which avoids redraw loops when a mobile address bar changes the viewport height. Layouts adapt at fixed points: label positions and column counts change on narrow panels, the Ch1 unit grid uses 8 or 9 columns, and the Ch4 road-user control is a six-button segmented group at 1,000px and wider but a select below that. The audit found no horizontal overflow at 375px, 1280px or at 200% zoom (640 CSS px) on any of the three pages; reflow at 320px was not tested.

**Colour, shape, size and annotation.** Position and length on a common baseline carry the comparisons readers must judge most accurately, and colour is reserved for meaning (crimson for rises and harm, navy for falls, purple for First Nations). This follows Munzner's (2014) ranking of visual channels by effectiveness.

- Ch1: three line styles and direct end labels instead of a legend. The selected year shows as a vertical rule with dots.
- Ch2: a diverging ramp from a neutral band colour to crimson (rises) or navy (falls). It is capped at −50% and +100% so that extreme cells do not wash out the rest; their values are printed in the cell. The selected cell gets an outline.
- Ch3: grey bars for share of admissions and crimson bars for share of harm, with labels written on the bars.
- Ch4: a heavy 2020 line, a dashed muted 2019 line, a grey band with a dotted mean, and a ring with the label "2,357: lowest month" at April 2020.
- Ch5: dotted joins between the three per-person years, so readers do not assume yearly data exist between them.

**Annotations and tooltips.** Annotations carry the finding, not the mechanics (for example, the April 2020 low point). One shared tooltip serves every chart. It opens on hover, tap or keyboard focus and gives the exact values behind a mark, such as the 2015–19 range for a month or the 95% interval and counts for a rate. It closes on Esc, on blur or on a tap elsewhere. Figures 17 to 20 show the built Chapter 1, 2, 4 and 5 boards and Figure 21 the phone layout.

**Figure 17.** Ch1 board, counts view (indexed lines and unit chart). [[SCREENSHOT: v3 index at 1280px, Ch1 board, Counts, year 2021]]

**Figure 18.** Ch2 heatmap with the selected cell and its yearly line. [[SCREENSHOT: v3 index at 1280px, Ch2 board, Cyclist 65–74, Per person]]

**Figure 19.** Ch4 board in the cyclist view. [[SCREENSHOT: v3 index at 1280px, Ch4 board, road user = Cyclist, month = June]]

**Figure 20.** Ch5 board, per 100,000 with First Nations highlighted. [[SCREENSHOT: v3 index at 1280px, Ch5 board, Highlight First Nations]]

**Figure 21.** Mobile layout, stacked panels. [[SCREENSHOT: v3 index at 375px, Ch3 board, dark theme]]

### 3.3 Interaction Design

Interaction serves the brief's twin aims. The default view of every board shows the headline's evidence, which is the explanatory layer. Controls let readers test the claim on the selected dimensions, which is the structured exploratory layer. This follows the martini-glass structure of Segel and Heer (2010): an author-driven opening that states the message, then a reader-driven stage in which the reader explores within limits. Three principles run through all boards:

1. **Coordinated views.** The two panels of a board share one state object (`Viz.bus`). Selecting a year, cell, road user, month or group in one panel updates the other, briefly highlights the changed panel (`Viz.flash`) and updates the "Showing: …" chip. Plain hover never changes the other panel, with one exception: in Chapter 5, hovering or pinning a group highlights it in both charts.
2. **Every pointer action is designed to have a keyboard equivalent.** Each plot is reached with Tab. Arrow keys, Home and End move between marks; Enter or Space selects; Esc closes the tooltip. The 4 December audit counted 62 tab stops on the Investigation page (the mobile menu was not tested by keyboard; Section 4.1), with no keyboard trap and a visible focus indicator on every stop.
3. **Changes are announced, not just drawn.** Each view change rewrites the chart's `aria-label` and writes one message to a polite live region (`#viz-live`). Plain hover never triggers an announcement.

Transitions last about 350 to 450ms (default 400ms; CSS token 320ms) and drop to zero under `prefers-reduced-motion` (`Viz.dur()`).

**Interaction table: Investigation page (`index.html`).** Built from the event handlers in `js/shell.js`, `js/common.js` and `js/charts/ch1.js`–`ch5.js`.

| Interaction method | Expected user behaviour | System response |
| --- | --- | --- |
| Scroll | Reader moves through the story | Reading-progress bar fills; section tracker marks the current chapter (`aria-current`) |
| Click a tracker or roadmap link; open a deep link (e.g. `#ch3`) | Jump to a chapter | Page scrolls to the chapter; after charts load, the page re-aligns so the heading is not displaced |
| Swipe the section tracker (phones) | Reach chapter links that do not fit the screen | The strip scrolls sideways; the strip is not sticky below 720px |
| Hover a navigation item (mouse) / click its chevron / ArrowDown on the chevron | Look for other pages or chapters | Flyout opens (hover, or pinned on click); ArrowDown moves focus into it; Esc, a click outside or focus outside closes it |
| Click "Menu" (below 720px) | Open the navigation on a phone | Mobile menu opens or closes |
| Click the theme switch | Read in dark or light mode | Theme flips; choice stored in local storage; all chart colours follow the tokens |
| Hover a mark (mouse) | Read an exact value | Tooltip follows the pointer; hides on leave. Hover changes only that panel's tooltip and rule, never the other panel (Chapter 5 excepted, below) |
| Tap a mark (touch) | Read an exact value on a phone | First tap opens the tooltip, second tap closes it; tapping elsewhere or scrolling also closes it |
| Tab into a chart, then arrow keys / Home / End | Read values without a mouse | Focus moves between marks and shows each mark's tooltip; Esc hides it |
| Ch1: click "Counts" or "Per 100,000" (or use arrow keys) | Check whether the rise is more than population growth | Lines re-draw as indexed counts or as rates; titles, aria-label and chip update; announcement |
| Ch1: hover / click / ←→ on Chart A | Pick a year | Hover shows a rule and year tooltip in Chart A only; a click or key sets the year, the unit chart in B redraws for that year and flashes; announcement "2016: … people admitted for every road death" (site wording; see Section 2.4.4) |
| Ch1: click ‹ or › in Chart B | Step through years | Unit chart, caption and title change; Chart A's year rule moves and A flashes |
| Ch2: choose "Road user" and "Age group" in the selects | Find my own group | Cell outlined in the heatmap; Chart B shows that group's 2011–2021 line; chip and announcement update |
| Ch2: click a heatmap cell, or arrow keys then Enter / Space | Explore other groups from the overview | Selection moves to that cell; the selects, Chart B and chip update |
| Ch2: "Counts" or "Per person" | Remove the effect of population growth | Heatmap recolours to per-person change; Chart B switches to per 100,000; both panels flash |
| Ch3: "Deaths in hospital" or "Days in hospital" | Change how harm is measured | Chart A compares admissions with deaths (2011–19) or bed days (2016–21); Chart B switches to deaths per 1,000 with 95% intervals, or to average stay |
| Ch3: "Compare by age" select; or click / Enter on a road-user row in Chart A | See how age changes the outcome for one road user | Chart B redraws that road user against all road users (the click sets the road user, the same as the select); both panels flash; announcement. Hover on a row only opens a tooltip |
| Ch4: road-user buttons (wide) or select (narrow); "Month" select | Compare a group or month with the 2015–19 range | Chart A redraws the monthly line for that road user; Chart B shows % change for that month |
| Ch4: hover Chart A; click / tap or ←→ / Home / End on it | Pick a month | Hover shows a tooltip with 2020, 2019, the 2015–19 range and % change; a click, tap or key sets the month and Chart B redraws |
| Ch4: click / Enter on a bar in Chart B, or on the dashed "All road users" line | Drill from a road user's change to its monthly pattern | Road user is set; Chart A redraws for it, or for all road users |
| Ch5: "Per 100,000" or "Index (2011 = 100)" (Chart A); "By road user" or "By where they live" (Chart B) | Compare rates with counts; compare road-user mix with residence | Panel redraws; title, aria-label and chip update; announcement |
| Ch5: click a Highlight button; hover a line, label or bar | Follow one group across both charts | Chapter 5 only: click pins the group and dims the other to 35% opacity in both charts (announced); hover gives a temporary highlight in both charts that is cleared on leave |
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

We worked in short build–check–revise cycles. We name the stages as follows: Iteration 0 (the Stand Up prototype), Iteration 1 (v1, the article site, 27 November), Iteration 2 (the linked-board site, 28 November) and v3 (the newspaper redesign of 1 December, which is the final site shown in this book). "Iteration" names a stage of the process; "v1" and "v3" name the site versions drawn in Section 3.1. Each round of Iterations 0 to 2 ended with an automated check of the live site in headless Chrome (driven with Puppeteer Core; Puppeteer, 2026) at 375, 768 and 1280px in light and dark themes, covering JavaScript errors, missing files, `data-fill` mismatches, axe-core violations (Deque Systems, 2026) and horizontal overflow. We also tracked work as GitHub issues and pull requests (#24–#38 on `origin/main`). The newspaper redesign (v3) was not audited when it was made; we audited it separately on 4 December 2026. This section keeps the two audits apart, because their results differ.

**Iteration 0: Stand Up prototype (to 23 November 2026).** The first site had two chapters (a unit chart and indexed lines; a heatmap and aligned severity panels). Chapters 3 (severity) and 4 (lockdown) followed. Chapter 5 was deferred because the First Nations totals did not reconcile, and the KNIME workflow had grown too large to read (Section 2.3). *Refinements:* three-year averages replaced single-year endpoints; "tripled" became "more than doubled"; the Chapter 3 bar chart title began to change with each step.

**Rebuild (27 November 2026).** We rebuilt the data pipeline as the small validated workflow in Section 2.2, resolved the First Nations reconciliation, traced every number (KEY_NUMBERS, 11 corrections) and had the six chapter headlines approved within the team.

**Iteration 1 (v1): article site (27 November).** A long-form article with 14 D3 figures across five chapters, built to the Iteration 1 wireframes and storyboard in Section 3.1. An accessibility pass reduced six failing axe-core rules to zero. It added landmarks, one tab stop per chart, a live region, table captions, and darker `--muted` and `--context` greys for contrast. A code review led to three integrity fixes: the counterparty chart moved to a shared scale, the bar chart's window label was corrected, and the Chapter 3 "1 in 14" and "1 in 15" figures were tied to their own windows. Final QA of Iteration 1 found 0 JavaScript errors, 0 missing files, 187 checked numbers with 0 mismatches and 0 axe violations.

**Iteration 2: linked boards (28 November, PRs #32–#38).** *Feedback (internal team review, recorded in `CLAUDE_CONTEXT/DASHBOARD_PLAN.md`):* "everything seem generic, I'd like 2 dashboards charts for each chapter, each chapter must have 1-2 topic sentence, headlines that your visualization/dash board is supporting". *Response:* each chapter became a board with a headline, one or two topic sentences, an Explore bar and two coordinated panels: 10 panels instead of 14 figures. We dropped five secondary figures (age panels, counterparty list, trend inset, state table and the remoteness dumbbells), whose findings moved into notes or into another panel's second view. To stay within the brief, each board's controls were limited to the dimensions behind its headline. QA found 0 errors and 0 axe violations at all widths and in both themes. It also found one bug: opening the data tables caused page-wide horizontal overflow, fixed with `min-width: 0` on grid children.

**Interim refinements (30 November).** *Feedback (internal):* "some charts feel a bit too much". *Response:* we removed repeated explanations, not data. Duplicate callouts in Chapters 2, 3 and 5 went; the Chapter 1 year strip was removed (it was also mouse-only, and the ‹ › stepper covers keyboard users); and a hatched low-count heatmap cell, which had printed the largest percentage on the grid, was greyed so that it could not compete with the headline cells. An illustration-led restyle was tried at the same time (`preview.html`) and set aside.

**v3: newspaper redesign (from 1 December; current).** The site was restyled as an Australian broadsheet: Newsreader and Public Sans, a white ground with hairline rules, a masthead, a stat rail and documentary photographs. Each board gained a "story turn" paragraph that draws on our supplementary checks, and two pages were added (Behind the Data and Solutions) from the research phase. The D3 modules and data layer were not changed. The restyle also dropped the "Show the numbers" data tables.

**Tutor and peer feedback.** [[TEAM: add tutor and peer feedback from Stand Up 1 and 2, with what changed]] The only feedback recorded in the repository is the internal team feedback quoted above.

**Before and after.** Two comparisons show what changed.

*Screenshots.* Figure 22 shows the Iteration 0 prototype (bed-days step), Figure 23 the Iteration 2 board (deaths-in-hospital step) and Figure 24 the v3 board in the same state as Figure 23. The Iteration 0 and Iteration 2 images therefore show different measures, so they are compared on layout, not on values.

**Figure 22 (before).** Iteration 0, Chapter 3 "burden" chart, bed-days step, 1280px. ![Iteration 0 Chapter 3 burden chart, bed-days step](figures/before/iter0_ch3_burden_1280.png)

**Figure 23 (after Iteration 2, before v3).** Iteration 2 Chapter 3 board, dark theme. ![Iteration 2 Chapter 3 board, dark theme](../../presentation/week12_standup2/img/site_ch3.png)

**Figure 24 (after).** v3 Chapter 3 board. [[SCREENSHOT: v3 index at 1280px, Ch3 board, dark theme, same state as Figure 23 for a direct before/after]]

*Sketches.* The v1 wireframes (Figures 7 to 9) and the v3 wireframes (Figures 11 to 13) show the same change at sketch level.

| Aspect | Iteration 1 sketch (v1, 27 November) | Final sketch (v3) |
| --- | --- | --- |
| Page | One 680px column of 14 single figures, a "What to know" box and a Methods section | A sequence of five boards up to 1,140px wide, each with two linked panels, side by side from 980px |
| Chapter 3 control | A three-step stepper over three stacked figures | A two-way switch (Deaths in hospital or Days in hospital) and a road-user select over two panels |
| Navigation | A swipeable pill bar kept at the top | Three-page masthead; Menu below 720px; tracker sticky from 720px |
| Caveats and checks | Methods section at the end | A source line under each board; statistical checks on the Behind the Data page |
| Text alternative | "Show the numbers" tables | None in v3 (see below) |

**Adjustments caused by programming issues.**

- KNIME's Math Formula node has no `min()` or `max()`, so nested `if()` was used. Its `round()` rounds halves to even, so `floor(x + 0.5)` was used.
- Charts redraw on width changes only, to stop redraw loops when mobile address bars change the viewport height.
- The tooltip closes itself when a redraw removes the mark it belongs to (no blur event fires on removal).
- Deep links re-align after the charts have loaded and changed the page height.
- The six-button road-user control in Chapter 4 does not fit narrow screens, so it becomes a select below 1,000px.
- Headless Chrome will not render narrower than about 500px, so 375px checks in Iterations 0 to 2 used an iframe wrapper.

**Accessibility features (as built).**

- A skip link and landmarks (labelled `nav`, `main`, `footer`), `lang="en-AU"`, and no skipped heading levels.
- Each chart host is a `role="group"` with a summary `aria-label` (Chapter 2 Chart B is a `role="img"`), and every mark is a keyboard-focusable element with its own numeric `aria-label`, for example "Cyclists aged 65–74. 2020: 693 admitted".
- Keyboard operation of every control and chart (roving tab stops, segmented controls with arrow keys), and a visible 3px `:focus-visible` ring or stroke on every stop.
- One polite live region for announcements.
- Controls sized for touch: segmented toggles, selects and step buttons are 44px high. Sixteen of 49 controls on the Investigation page are smaller (the tracker links at 40px, the theme switch at 32px, the Highlight buttons at 38px), though all meet the 24px minimum of WCAG 2.2 AA. Raising them to the 44px `--tap` size could improve consistency; it is listed under future improvements (Section 5), not as a required fix.
- Reduced-motion support in CSS and JavaScript, light and dark themes, colour never the only cue, and alt text on every image.

**Accessibility audits.** *Iteration 2 audit (28 November).* The last full audit of the linked-board site found 0 axe-core violations across WCAG 2.0, 2.1 and 2.2 A/AA and best-practice rules, no overflow at 200% zoom, and touch targets of 44px or more. It does not describe the current site.

*v3 audit (4 December).* We re-audited the three v3 pages, read-only, with axe-core 4.14.1 (Deque Systems, 2026) in headless Chrome at 375 and 1280px in both themes, plus a keyboard walkthrough, token-level contrast and colour-vision calculations (`report/design_book/audit/A11Y_AUDIT_V3.md`; scripts and raw output in `report/design_book/audit/raw/`). The v3 site does not match the Iteration 2 result.

| Check | v3 result (4 December) |
| --- | --- |
| axe WCAG 2.0/2.1/2.2 A and AA, 12 runs (3 pages × 2 widths × 2 themes) | Not zero: 98 node-hits over 2 rules. `label-content-name-mismatch` (WCAG 2.5.3): 88 hits, on all three pages (Investigation 44, Behind the Data 36, Solutions 8). `color-contrast` (1.4.3): 10 hits, Solutions page in the dark theme only (white on #F07167, 2.89:1) |
| axe best-practice rules | 0 violations in all 12 runs |
| Console and network | 0 errors, 0 warnings, 0 failed requests in all 12 loads |
| Horizontal overflow | None at 375px, 1280px or 640px (1280px at 200% zoom). 320px not tested |
| Keyboard (Investigation page) | 62 tab stops, no trap, skip link works, Esc closes tooltips, a visible focus indicator on every stop, Enter and Space operate every control. The mobile menu was not tested by keyboard |
| Reduced motion | Respected in CSS and JavaScript (`Viz.dur()` is 0; no running animations) |
| Colour contrast and colour vision | See Section 3.2: all chart graphics at least 3:1; one text failure; minimum ΔE2000 14.9 |
| Text alternative to the chart data | **None.** No table, grid or `<details>` exists on any page; the "Show the numbers" tables are gone. Per-mark `aria-label`s and panel headings carry the numbers for readers who tab in |
| Screen-reader testing | **Not done.** Only automated and DOM checks |

We therefore cannot claim WCAG 2.2 AA conformance, and we do not claim "0 violations" for v3. Four fixes are open:

- The data tables are not in the v3 markup or chart modules. Sighted keyboard-only readers, and screen-reader users who browse rather than tab, have no table. [[SITE FIX: restore a compact data table per board]]
- Chart rows (Chapter 3 Chart A, the Behind the Data rows) and the Solutions pins have accessible names that do not contain their visible text (WCAG 2.5.3). [[SITE FIX: make each accessible name start with, or contain, the visible label]] The dark-theme `.pin-code` contrast fix is tagged in Section 3.2 (Appendix G #3).
- `<main id="main">` has no `tabindex="-1"`, so skip-link activation may not move focus in some older browsers. [[SITE FIX: add tabindex="-1" to `<main id="main">` on all three pages]]
- We have not tested the site with a screen reader. [[TEAM: test Chapter 3 with VoiceOver or NVDA and record the result]]

### 4.2 Usability Evaluation

#### 4.2.1 Goals and questions

We want to know whether an everyday reader ("Sam", an adult who drives, walks or rides and reads news online but is not a data specialist) can use the site to answer the questions in Section 1.2, and where the interface gets in the way. The evaluation is formative: it finds problems we can still fix, and it does not try to prove that the site is "usable" in general.

Each question in Section 1.2 maps to at least one task (Section 4.2.5), and each task exercises one of the design risks we identified while building the site:

| Design risk | Why we think it may fail | Tasks |
| --- | --- | --- |
| Linked panels (one control redraws Chart A and Chart B) | The reader may not notice that the second panel changed, or may not link the "Showing: …" chip to the charts | T4, T5, T7 |
| The Counts / Per 100,000 (Per person) toggle | Readers may not know why the toggle matters, or may read an indexed line as a count | T2, T4, T8 |
| The Chapter 3 "Deaths in hospital / Days in hospital" switch and road-user select | The switch changes both the measure and the time window (2011–19 against 2016–21) | T5, T6 |
| Reading caveats (grey counting-break bands, source lines, "deaths in hospital") | Caveats sit in small type and may be skipped | T3, T5, T9 |
| Counts against rates against shares | Readers may quote a count when the question is about risk | T1, T2, T4, T8 |
| Navigation, tooltips (hover on a laptop, tap on a phone) and the narrow-screen layout | The section tracker is not sticky below 720px, and a first tap opens a tooltip while a second tap closes it | all tasks; phone sessions |

Questions we want answered: Q-U1, can readers find the right control without being told where it is; Q-U2, do they get the right number or conclusion; Q-U3, do they notice and understand the main caveats; Q-U4, do they trust the site and feel it treats the subject respectfully; Q-U5, how does the experience differ between laptop and phone.

#### 4.2.2 Method

We will run moderated think-aloud sessions (Nielsen, 1993). Participants say what they are looking at, thinking and expecting while they work through a set of tasks. The moderator does not teach, hint or answer questions about the site. We chose this method because the brief asks for a usability evaluation of the visualisation and because it shows why a participant fails, not only that they fail. Five users typically find most of the problems in an interface (Nielsen & Landauer, 1993), but that estimate describes an average project and a single homogeneous user group, so we plan for six (P1–P6) and will analyse five or six, depending on how many sessions can be run.

- **Site and devices.** The deployed site at [[URL: Mercury]]. Four sessions on a laptop (browser window 1280px wide or more) and two on a phone at a viewport of about 375px (the participant's own phone or a team phone, with the width recorded).
- **Roles.** One team member moderates (reads the script, gives task cards, prompts neutrally). The other takes notes and times tasks on the observer log (Appendix D). The roles swap between sessions so that each of us moderates about half.
- **Length.** About 25 minutes, with a hard stop at 30: briefing and consent 3 minutes, think-aloud warm-up 2, tasks about 14, SUS 3, interview 3. Tasks not reached are recorded as "not reached".
- **Pilot.** One pilot session (P0) with a person outside the team and outside the unit. We check that the instructions, timing and recording sheet work, and fix the script. P0's data are excluded from the results unless the tasks and site were unchanged afterwards.
- **Task order.** Fixed, T1 to T10, in the order the chapters appear on the page. A fixed order is realistic (it matches how a reader scrolls) but it means earlier tasks may teach participants how the toggles work. We note this as a limitation.
- **What is recorded.** Observer notes and times only (written notes; no audio, face or screen recording).

#### 4.2.3 Participants

We will recruit six participants (P1 to P6) from classmates outside our unit, friends and family; five or six is enough for the analysis, and the "n/6" counts in Section 4.2.8 are read against the number who take part. Recruitment is by direct invitation, with no payment.

- **Include:** adults (18+) who travel on Australian roads as drivers, riders, walkers or passengers, read online news and are not data or design professionals. The group must include at least one person aged 55 or over, at least one who rarely reads charts, and a mix of ages and of regular modes of travel. Four use a laptop (P1 to P4), two a phone (P5 and P6).
- **Exclude:** people enrolled in COS30045 this semester, anyone who has seen the site before, and anyone under 18.
- **Identification.** Each participant is given a code (P1 to P6) at the start. We do not record names, email addresses, student IDs, photographs or exact ages. We record only an age band (18–34, 35–54, 55+), the device used, and one line on chart reading habits ("rarely", "sometimes", "often"). The consent form is kept apart from the notes and carries no code, so the two cannot be matched.

#### 4.2.4 Ethics and consent

Swinburne states that "[e]thical review is required for all proposed human research activities undertaken in association with Swinburne" and that "[e]ducational and training exercises that are being conducted at Swinburne do not usually require review" (Swinburne University of Technology, n.d.-b). Its FAQ lists conditions for exemption, including that "the activity is solely for internal Swinburne purposes" and that "any foreseeable impact on those being studied or observed will not be adverse", and it adds that "[c]onsent waivers are not eligible for exemption" (Swinburne University of Technology, n.d.-a). These pages do not rule on our test, and committees "cannot retrospectively grant ethics approval" (Swinburne University of Technology, n.d.-b). We will therefore not start sessions until we have the answer. [[TEAM: confirm with tutor that the classroom usability test needs no ethics review]]

The 2023 edition of the National Statement has been superseded: the two secondary sources we could open say the 2025 edition took effect from 23 June 2026 (Curtin University, n.d.; MinterEllison, 2026), though one search result gave a different date and we could not open nhmrc.gov.au. Under the 2025 edition, risk "exists on a spectrum and may arise from multiple sources", and review is directed at activity that is "greater than 'low risk'" (MinterEllison, 2026). We could not open the Statement itself, so we rely on those secondary sources and do not quote its consent or risk chapters. Our own assessment is that the sessions carry no more than low risk: the task is to read a public website, no personal or health information is collected, and sessions last about 25 minutes. [[TEAM: read the consent and risk sections of the 2025 National Statement directly, and confirm this assessment with the unit convenor]]

Safeguards:

1. **Information sheet and consent.** Every participant receives a plain-language information sheet (Appendix A) and gives verbal consent at the start and written consent on the form (Appendix B). Participation is voluntary.
2. **Right to withdraw.** A participant may stop, skip any task or withdraw at any time, without giving a reason. On withdrawal their notes are destroyed at once.
3. **No personal data.** Codes only (Section 4.2.3). Notes are kept on one team laptop and in one folder, and are not shared outside the team and markers.
4. **Destruction.** Paper notes and consent forms are shredded, and files deleted, after the marks for this assessment are released. [[TEAM: confirm retention period with tutor]]
5. **Content note.** The site is about road injury and death. The information sheet and the script say so before consent. Anyone who has been affected by a road crash may skip any task or any chapter, and nothing is asked about personal experience.
6. **Emotional-safety check.** At the end the moderator asks how the participant is feeling and gives the number of Lifeline (13 11 14) on the information sheet. If a participant shows distress, the moderator stops the session.
7. **Not blaming users.** The moderator says clearly that we are testing the website, not the participant, and that there are no wrong answers.

#### 4.2.5 Tasks

Task cards are read aloud exactly as written and handed over on paper. Tasks do not name the control to use. Answers were checked against `website/data/*.csv` and the page text. A task is allowed three minutes before the moderator moves on.

| ID | Task wording (read to participant) | Q | Success criterion (correct answer) | Interaction exercised |
| --- | --- | --- | --- | --- |
| T1 | "You have just opened the site. Using only the top of the page, roughly how many hospital admissions followed road crashes in 2021, and how does that compare with the number killed?" | Q1 | About 39,505 admitted against 1,130 killed on the roads (about 35 admissions for each death). Partial: gives one of the two numbers or says "many more admitted than killed". | Reading the hero figures; counts, not interaction |
| T2 | "Chapter 1 says injuries did not fall. Is that just because there are more people in Australia now? Use the chart to find out." | Q1 | No. Per 100,000 people the admission rate is about the same: 152.3 in 2011 and 153.8 in 2021 (index about 101). | Ch1 Counts / Per 100,000 toggle; tooltip on 2011 and 2021 |
| T3 | "You will see grey shaded bands behind the line chart. What are they telling you, and should that change how you read the lines?" | Q1 and caveats | Victoria (2012) and New South Wales (2017) changed how hospital stays were counted (emergency-only stays dropped out), so numbers across those years are not strictly comparable. Partial: says "a change in counting" without naming why. | Reading chart bands and source line |
| T4 | "Find cyclists aged 75 and over. By how much did their hospital admissions change between the early and late 2010s, and how does that change if you take population growth into account?" | Q2 | +142% in admissions (2011–13 average to 2019–21 average); +92% per person. Partial: one of the two figures. | Ch2 Road user and Age group selects (or a heatmap cell); Counts / Per person toggle; linked line panel |
| T5 | "Which type of road user is hurt most badly compared with how often they are admitted? Then tell me: does this chart count everyone who died in a crash?" | Q3 and caveats | Pedestrians: 7.3% of admissions but 26.4% of deaths in hospital (both 2011–19). No: it counts only hospital admissions that ended in a death in hospital, not deaths at the scene. Partial: first part correct only. | Ch3 Chart A reading; headline and panel subtitle |
| T6 | "Now look at how long people stay in hospital. For pedestrians aged 75 and over, about how many days is the average stay, and how does it compare with all road users that age?" | Q3 | About 19 days (19.2) against about 11 days (11.1). Partial: right direction without numbers. | Ch3 "Days in hospital" switch; Chart B tooltip; both panels change window to 2016–21 |
| T7 | "In Chapter 4, look at cyclists only. How many cyclists were admitted in June 2020, compared with June 2019, and was June 2020 unusual?" | Q4 | 682 in June 2020 against 453 in June 2019; above the 2015–19 range (427 to 510). Partial: numbers right, range not mentioned. | Ch4 road-user control (buttons or select), month select or chart tooltip; linked Chart B |
| T8 | "Chapter 5 compares First Nations people with everyone else. Per 100,000 people, how did each group's rate change between 2011 and 2021?" | Q5 | First Nations 144.8 to 225.7; non-Indigenous 148.6 to 148.8. Partial: direction right, numbers not given. | Ch5 Chart A (rate view is the default); tooltip on 2011 and 2021 |
| T9 | "Imagine you doubt that rise is real, and think it could be better recording or a bigger population. Find where the site tests that, and tell me what it concludes." | Q5 and trust | Behind the Data page, Check 04: after population and recording checks, the site headline says 57–76% of the rise remains (Check 04 headline as built; Section 2.4.2 gives 25% to 76% across all corrections). If Appendix G fix 6 is made before the sessions, accept the revised wording. Partial: reaches the page but not Check 04, or states the figure without the conditions. | Main navigation to Behind the Data; section tracker; reading a headline and chart |
| T10 | "Scroll to the end. In your own words, what is the main message of this site, and what would you tell a friend?" | Q6 | Open task, scored against four ideas: (a) road deaths fell but injuries did not; (b) groups outside a car (older cyclists, pedestrians) carry more of the harm; (c) 2020 changed travel and cyclists behaved differently; (d) First Nations people's rate is rising. Success: two or more ideas; partial: one; fail: none or a wrong claim. | Verdict section; reading and recall |

T1 also serves as a warm-up and its time is reported separately. For the optional accessibility check, a team member (not a participant) repeats T4 and T8 with the keyboard only; the 4 December audit found 62 logical tab stops and no trap, but no screen-reader testing (A11Y_AUDIT_V3).

#### 4.2.6 Measures

- **Completion.** Each task is scored success, partial or fail using the criterion above. A task completed only after a hint is partial. Two team members score independently from the notes and settle differences by discussion.
- **Time on task.** From the moment the participant finishes reading the card to the moment they state an answer. Capped at 3 minutes.
- **Errors.** A wrong path (for example, using a control that does not answer the question), a wrong answer given with confidence, or a misread value. Counted per task.
- **Assists.** Each time the moderator must give a hint or the participant asks for help. A neutral prompt ("what are you thinking?") is not an assist.
- **SUS.** The 10-item System Usability Scale (Brooke, 1996), completed on paper after the tasks (Appendix E).
- **Interview.** Four questions after the SUS (Appendix F): what was easiest and hardest; whether they trust the numbers and why; whether anything felt blaming, unfair or upsetting; and what they would change. This ties to the ethics concerns in Section 2.4.
- **Emotional-safety check.** A closing question on how the participant feels, recorded as "fine" or "raised concern" without detail.

#### 4.2.7 Analysis plan

**SUS scoring** (Brooke, 1996). For each odd-numbered item, contribution = response − 1. For each even-numbered item, contribution = 5 − response. Sum the ten contributions and multiply by 2.5, giving 0 to 100. The study mean is the mean of participants' scores. We compare it with 68, the commonly quoted average SUS score (Sauro, 2011), and describe it with the adjective that Bangor, Kortum and Miller (2009) matched to mean scores: Poor (about 36), OK (about 51), Good (about 71) and Excellent (about 86). With six participants this is indicative only, and we report the range as well as the mean. [[TEAM: check the benchmark figure against Sauro (2011) before submission]]

**Severity ratings** (Nielsen, 1994). The two of us rate each problem separately, then agree a single rating:

| Rating | Meaning |
| --- | --- |
| 0 | Not a usability problem |
| 1 | Cosmetic: fix only if time allows |
| 2 | Minor: low priority |
| 3 | Major: important to fix, high priority |
| 4 | Catastrophe: must fix before release |

We also apply the rule that any task failed by a participant because of the problem raises its rating by one step if the problem was rated 1 or 2.

**Aggregation.** Problems from the logs are merged when they have the same cause. For each we record the tasks, the participants who met it and its severity. Priority = number of participants affected (of 6) × severity (0 to 4), so the maximum is 24.

**Decision rule for changes before submission.** We fix (1) every problem rated 3 or 4; (2) every problem rated 2 that two or more participants met; and (3) any wording that a participant found blaming or upsetting, whatever its rating. Problems that do not meet the rule are listed under "Future improvements" in Section 5. We cannot retest all fixes in the time available, so we check each fix ourselves against the failing task and record whether it was verified.

#### 4.2.8 Results

No session has been run yet, so every result cell below is empty and we have not estimated any value. [[USABILITY RESULT: fill Tables 1 to 4 and the findings paragraph after the sessions]]

**Table 1. Task completion (S = success, P = partial, F = fail, N = not reached).**

| Task | P1 (laptop) | P2 (laptop) | P3 (laptop) | P4 (laptop) | P5 (phone) | P6 (phone) | Success n/6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T2 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T3 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T4 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T5 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T6 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T7 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T8 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T9 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |
| T10 | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: S/P/F/N]] | [[USABILITY RESULT: n]] |

**Table 2. Time on task, errors and assists.**

| Task | Mean time, laptop (s) | Mean time, phone (s) | Range, all (s) | Total errors | Total assists |
| --- | --- | --- | --- | --- | --- |
| T1 (warm-up) | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T2 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T3 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T4 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T5 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T6 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T7 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T8 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T9 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |
| T10 | [[USABILITY RESULT: s]] | [[USABILITY RESULT: s]] | [[USABILITY RESULT: min–max]] | [[USABILITY RESULT: n]] | [[USABILITY RESULT: n]] |

**Table 3. SUS scores.**

| Participant | Device | Age band | SUS (0–100) |
| --- | --- | --- | --- |
| P1 | Laptop | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| P2 | Laptop | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| P3 | Laptop | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| P4 | Laptop | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| P5 | Phone | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| P6 | Phone | [[USABILITY RESULT: band]] | [[USABILITY RESULT: score]] |
| **Mean (range)** | | | [[USABILITY RESULT: mean, min–max]] |
| **Adjective (Bangor et al., 2009)** | | | [[USABILITY RESULT: adjective]] |
| **Against benchmark 68** | | | [[USABILITY RESULT: above / below, by how much]] |

**Table 4. Problem list.**

| ID | Description | Tasks | Participants | Severity (0–4) | Change made | Before / after |
| --- | --- | --- | --- | --- | --- | --- |
| U1 | [[USABILITY RESULT: problem]] | [[USABILITY RESULT: T#]] | [[USABILITY RESULT: P#, n/6]] | [[USABILITY RESULT: 0–4]] | [[USABILITY RESULT: change or "not fixed: reason"]] | [[SCREENSHOT: before and after of U1]] |
| U2 | [[USABILITY RESULT: problem]] | [[USABILITY RESULT: T#]] | [[USABILITY RESULT: P#, n/6]] | [[USABILITY RESULT: 0–4]] | [[USABILITY RESULT: change or "not fixed: reason"]] | [[SCREENSHOT: before and after of U2]] |
| U3 | [[USABILITY RESULT: problem]] | [[USABILITY RESULT: T#]] | [[USABILITY RESULT: P#, n/6]] | [[USABILITY RESULT: 0–4]] | [[USABILITY RESULT: change or "not fixed: reason"]] | [[SCREENSHOT: before and after of U3]] |
| U4 | [[USABILITY RESULT: problem]] | [[USABILITY RESULT: T#]] | [[USABILITY RESULT: P#, n/6]] | [[USABILITY RESULT: 0–4]] | [[USABILITY RESULT: change or "not fixed: reason"]] | [[SCREENSHOT: before and after of U4]] |
| U5 | [[USABILITY RESULT: problem]] | [[USABILITY RESULT: T#]] | [[USABILITY RESULT: P#, n/6]] | [[USABILITY RESULT: 0–4]] | [[USABILITY RESULT: change or "not fixed: reason"]] | [[SCREENSHOT: before and after of U5]] |

**Findings.** [[USABILITY RESULT: one paragraph of 100–150 words: which tasks succeeded and failed, whether the linked panels, per-100,000 toggle and Chapter 3 switch were found and understood, whether caveats were noticed, laptop against phone, interview themes on trust and on anything blaming or upsetting, and which problems were fixed]]

#### 4.2.9 Limitations

- **Small sample.** Six participants can reveal frequent problems but cannot estimate how common any problem is in the population, and the SUS mean has a wide interval. We report counts, not percentages or significance tests.
- **Proxies for the public.** Friends, family and classmates are easier to reach than a random sample of Australian readers. They may be more tolerant, more digitally confident or more willing to please. Only two sessions use a phone, so phone findings are weaker.
- **Moderator effects.** We designed the site and know the answers. Tone, pauses and prompts can steer participants, and thinking aloud can slow people down and change how they read. Task cards that name a chapter also point participants toward the right place, which a real reader would not have.
- **Task order.** The fixed order lets participants learn the toggles early.
- **Single round.** We test once, so we cannot show that the fixes work. Known gaps already recorded elsewhere (no data table beside each chart; the unaudited screen-reader experience) are not tested here.
- **Coverage.** The tasks sample the main interactions but not every control, and the Solutions page is not tested.

---

## 5 Conclusion and Future Improvements

**Key findings.** The hospital records tell a different story from the road toll.

1. Road deaths fell 11.5% between 2011 and 2021 while admissions rose 16%. Per person the admission rate stayed flat (152.3 → 153.8 per 100,000), so the rate of admissions per person did not fall.
2. Beneath the flat average, injury shifted towards riders: admissions of cyclists aged 65–74 rose 138%, and 78% per person.
3. Volume understates harm. Pedestrians are 7.3% of admissions but 26.4% of deaths in hospital (both 2011–19), and 61 in every 1,000 pedestrians aged 75 and over who are admitted die there.
4. In April 2020, during the first COVID-19 restrictions, admissions fell by a third, but cyclist admissions rose and stayed above the 2015–19 range for the rest of the year.
5. First Nations hospitalisation rates moved from the same level as everyone else's in 2011 (on the back-cast population estimates used here; a Census-based 2011 denominator gives a higher starting rate, Section 2.4.2) to about one and a half times as high in 2021. Part of the rise may be better recording, but the checks bound it rather than explain it away: after population growth, about three-quarters of the count rise remains (between 25% and 76% remains across the corrections we tried), and per person the rise in remote areas, where the 2011–12 identification study found the highest completeness (99% in very remote areas), was 41%.

**Ethics verdict.** We found no way the published data could single out a person, no blame language and no misleading axis, but not every risk is controlled (Section 2.4). We judge the site acceptable for classroom assessment. It is not yet ready for wider public release until the website fixes listed in Appendix G are done, in particular the "people" wording, the Chapter 5 headline and labels, the four causal lines, the accessibility failures and the photo attributions.

**Lessons learnt.**

- **Separate counts from rates early.** Several of our first observations, such as the Chapter 2 rises, became smaller but more defensible once we used averages and per-person rates.
- **Trace every number.** The data-fill check and the KEY_NUMBERS audit caught method slips that a visual review would not have caught.
- **Keep the pipeline small enough to read.** A 112-node workflow validated against an independent implementation was more trustworthy than a 463-node one.
- **Re-audit after every redesign.** Our v3 restyle improved the look but dropped the data tables. The audit we ran afterwards found two open WCAG rule failures (98 node-hits), where the Iteration 2 audit had found none. Each visual iteration needs the same checks as the first.
- **Scope discipline matters.** Each move towards "more dashboard" needed a check against the brief's warning about unconstrained exploration.
- **Check the wording as well as the numbers.** Our ethics review found overreach in the copy (for example, "people" for admissions and causal sentences) that no number check would catch.

**Future improvements.**

1. Run the usability evaluation in Section 4.2 and act on the findings.
2. Make the website fixes in Appendix G (restore the data tables, fix the accessibility failures, reword the copy, add photo credits and self-host the fonts), re-run the audit, and deploy to Mercury.
3. Add exposure data (trips or distance by mode) if a national source becomes available, so that the story can talk about risk per trip.
4. Link police crash records with hospital records to bring in crash location, speed and vehicle type, which BITRE's tables do not contain.
5. Add state per-person views to the main story, with the counting breaks drawn.
6. Update the site when BITRE releases data beyond 2021, including any coding that separates e-bikes from bicycles.
7. Review the "story turn" and Verdict copy so that every causal statement is clearly marked as context from the literature or our supplementary checks, not as a finding of the hospital data. Section 2.4.3 lists the four lines that need rewording first.
8. Seek an Aboriginal and Torres Strait Islander review of Chapter 5 before any wider release.
9. Raise the tracker links, theme switch, nav disclosure buttons, Highlight buttons and Solutions pins to the 44px `--tap` size; WCAG 2.2 AA is already met, so this is an improvement, not a fix.

---

## References

APA 7th edition; alphabetical within each group.

### Data sources

Australian Bureau of Statistics. (2024, July 24). *Estimates and projections, Aboriginal and Torres Strait Islander Australians, 2011 to 2031* [Data set]. Retrieved November 27, 2026, from https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-and-projections-aboriginal-and-torres-strait-islander-australians/latest-release

Australian Bureau of Statistics. (2026). *National, state and territory population: Estimated resident population* (Dataflow ERP_Q) [Data set]. ABS Data API. Retrieved November 17, 2026 (single year of age) and December 2, 2026 (by state), from https://data.api.abs.gov.au/rest/data/ABS,ERP_Q/1.3..AUS.Q?startPeriod=2011-Q2&endPeriod=2021-Q2

Bureau of Infrastructure and Transport Research Economics. (2023a). *Australian Road Deaths Database: Fatalities, October 2023* [Data set]. data.gov.au. Retrieved November 17, 2026, from https://data.gov.au/data/dataset/australian-road-deaths-database

Bureau of Infrastructure and Transport Research Economics. (2023b). *First Nations Peoples hospitalised injuries from road crashes, 2011–2021* [Data set, Excel workbook]. Retrieved November 17, 2026, from https://www.bitre.gov.au/publications/ongoing/hospitalised-injury

Bureau of Infrastructure and Transport Research Economics. (2023c). *Hospitalised injuries from road crashes: National data, 2011–2021* [Data set, Excel workbook, September 2023 release]. Retrieved November 17, 2026, from https://www.bitre.gov.au/publications/ongoing/hospitalised-injury

Bureau of Infrastructure and Transport Research Economics. (2023d). *Hospitalised injuries from road crashes: State and territory data, 2011–2021* [Data set, Excel workbook]. Retrieved November 17, 2026, from https://www.bitre.gov.au/publications/ongoing/hospitalised-injury

Bureau of Infrastructure and Transport Research Economics. (2023e). *Hospitalised injury data dictionary, September 2023* [Data dictionary]. Retrieved November 17, 2026, from https://bitre.gov.au/sites/default/files/documents/hospitalised-injury-data-dictionary-september-2023.pdf

### Literature and guidance

Australian Bureau of Statistics. (n.d.). *Website, privacy, copyright and disclaimer*. Retrieved December 4, 2026, from https://www.abs.gov.au/website-privacy-copyright-and-disclaimer

Australian Bureau of Statistics. (2021a, November 8). *Five Safes framework*. Retrieved December 4, 2026, from https://abs.gov.au/about/data-services/data-confidentiality-guide/five-safes-framework

Australian Bureau of Statistics. (2021b, November 8). *Treating aggregate data*. Retrieved December 4, 2026, from https://www.abs.gov.au/about/data-services/data-confidentiality-guide/treating-aggregate-data

Australian Institute of Health and Welfare. (2013). *Indigenous identification in hospital separations data: Quality report* (Cat. no. IHW 90). AIHW. https://www.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations/summary

*Australian Institute of Health and Welfare Act 1987* (Cth) s 29. https://www.legislation.gov.au/C2004A03450/2018-11-27/2018-11-27/text/original/epub/OEBPS/document_1/document_1.html

Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovell, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. *Data Science Journal, 19*, Article 43. https://doi.org/10.5334/dsj-2020-043

CASRAI. (n.d.). *AIATSIS code of ethics*. Retrieved December 4, 2026, from https://www.casrai.org/guides/aiatsis-code-of-ethics

Correll, M. (2019). Ethical dimensions of visualization research. In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*. ACM. https://doi.org/10.1145/3290605.3300418

Creative Commons. (n.d.-a). *Attribution 3.0 Australia legal code*. Retrieved December 4, 2026, from https://creativecommons.org/licenses/by/3.0/au/legalcode

Creative Commons. (n.d.-b). *Attribution 4.0 International (CC BY 4.0)*. Retrieved December 4, 2026, from https://creativecommons.org/licenses/by/4.0/

Curtin University. (n.d.). *2025 National Statement*. Retrieved December 4, 2026, from https://www.curtin.edu.au/research/research-integrity-and-ethics/human-ethics/2025-national-statement/

Department of Transport and Planning. (2025, January 8). *Our road safety goals*. State Government of Victoria. https://www.vic.gov.au/road-safety-action-plan-2/our-road-safety-goals

*Disability Discrimination Act 1992* (Cth). https://www.legislation.gov.au/C2004A04426/latest/text

Dizikes, P. (2020, March 9). The elephant in the server room. *MIT News*. https://news.mit.edu/2020/data-feminism-catherine-dignazio-0309

Fogarty, W., Lovell, M., Langenberg, J., & Heron, M.-J. (2018). *Deficit discourse and strengths-based approaches: Changing the narrative of Aboriginal and Torres Strait Islander health and wellbeing*. Lowitja Institute. https://lowitja.org.au/resource/deficit-discourse-strengths-based/

Goddard, T., Ralph, K. M., Thigpen, C. G., & Iacobucci, E. (2019). Does news coverage of traffic crashes affect perceived blame and preferred solutions? Evidence from an experiment. *Transportation Research Interdisciplinary Perspectives, 3*, Article 100073. https://doi.org/10.1016/j.trip.2019.100073

Injury Matters. (n.d.). *Language* [Reporting road traffic incidents media resource]. Retrieved December 4, 2026, from https://www.injurymatters.org.au/news/media/reporting-road-traffic-incidents/language/

International Road Assessment Programme. (n.d.). *Road safety toolkit: Safe System*. Retrieved December 4, 2026, from https://toolkit.irap.org/?p=255

Kennedy, H., & Hill, R. L. (2018). The feeling of numbers: Emotions in everyday engagements with data and their visualisation. *Sociology, 52*(4), 830–848. https://doi.org/10.1177/0038038516674675

Maiam nayri Wingara. (n.d.). *Indigenous data sovereignty*. Retrieved December 4, 2026, from https://www.maiamnayriwingara.org/

MinterEllison. (2026, July). *Now in effect: National Statement changes for researchers*. https://www.minterellison.com/insights/2026/07/now-in-effect-national-statement-changes-for-researchers

Schmitt, A. (2016, April 4). Associated Press cautions journalists that crashes aren't always accidents. *Streetsblog NYC*. https://nyc.streetsblog.org/2016/04/04/associated-press-cautions-journalists-that-crashes-arent-always-accidents

Swinburne University of Technology. (n.d.-a). *Human research ethics FAQs*. Retrieved December 4, 2026, from https://www.swinburne.edu.au/research/ethics-integrity/human-research/faqs

Swinburne University of Technology. (n.d.-b). *Human research requiring ethical review*. Retrieved December 4, 2026, from https://www.swinburne.edu.au/research/ethics-integrity/human-research/human-research-requiring-ethical-review

Swinburne University of Technology. (2026). *2026 data visualisation project brief: Hospitalised injuries from road crashes in Australia* [Unit assessment brief, COS30045 Data Visualisation].

Walter, M. (2016). Data politics and Indigenous representation in Australian statistics. In T. Kukutai & J. Taylor (Eds.), *Indigenous data sovereignty: Toward an agenda* (CAEPR Research Monograph No. 38, pp. 79–98). ANU Press. https://doi.org/10.22459/CAEPR38.11.2016.05

Walter, M. (2026, July). Indigenous data sovereignty in Australia [Web article]. In *Aboriginal and Torres Strait Islander perspectives on data*. Productivity Commission, Closing the Gap Information Repository. https://www.pc.gov.au/closing-the-gap-data/explain/perspectives

Wikimedia Commons. (n.d.-a). *Commons:Credit line*. Retrieved December 4, 2026, from https://commons.wikimedia.org/wiki/Commons:Credit_line/en

Wikimedia Commons. (n.d.-b). *Commons:Reusing content outside Wikimedia/licenses*. Retrieved December 4, 2026, from https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/licenses

World Health Organization. (2021, March 18). *Ageism is a global challenge: UN* [News release]. https://www.who.int/news/item/18-03-2021-ageism-is-a-global-challenge-un

### Design, visualisation and evaluation methods

Bangor, A., Kortum, P., & Miller, J. (2009). Determining what individual SUS scores mean: Adding an adjective rating scale. *Journal of Usability Studies, 4*(3), 114–123.

Bostock, M., Ogievetsky, V., & Heer, J. (2011). D³: Data-driven documents. *IEEE Transactions on Visualization and Computer Graphics, 17*(12), 2301–2309. https://doi.org/10.1109/TVCG.2011.185

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Campbell, A., Adams, C., Bradley Montgomery, R., Cooper, M., & Kirkpatrick, A. (Eds.). (2024). *Web content accessibility guidelines (WCAG) 2.2* (W3C Recommendation 12 December 2024). World Wide Web Consortium. https://www.w3.org/TR/WCAG22/

McKinney, W. (2010). Data structures for statistical computing in Python. In S. van der Walt & J. Millman (Eds.), *Proceedings of the 9th Python in Science Conference* (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a

Munzner, T. (2014). *Visualization analysis and design*. CRC Press.

Nielsen, J. (1993). *Usability engineering*. Academic Press.

Nielsen, J. (1994). Heuristic evaluation. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 25–62). John Wiley & Sons.

Nielsen, J., & Landauer, T. K. (1993). A mathematical model of the finding of usability problems. In *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems* (pp. 206–213). ACM. https://doi.org/10.1145/169059.169166

Sauro, J. (2011). *A practical guide to the System Usability Scale: Background, benchmarks and best practices*. Measuring Usability LLC.

Segel, E., & Heer, J. (2010). Narrative visualization: Telling stories with data. *IEEE Transactions on Visualization and Computer Graphics, 16*(6), 1139–1148. https://doi.org/10.1109/TVCG.2010.179

Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press.

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953

### Software and tools

Bostock, M. (2024). *D3: Data-driven documents* (Version 7.9.0) [Computer software]. Observable. https://d3js.org/

Deque Systems. (2026). *axe-core* (Version 4.14.1) [Computer software]. GitHub. https://github.com/dequelabs/axe-core

KNIME AG. (2025). *KNIME Analytics Platform* (Version 5.5.1) [Computer software]. https://www.knime.com/knime-analytics-platform

Puppeteer. (2026). *Puppeteer Core* (Version 26.0.0) [Computer software]. https://pptr.dev/

### Sources quoted on the website (context)

Australian Bureau of Statistics. (2018, August 31). *Estimates of Aboriginal and Torres Strait Islander Australians, June 2016*. https://www.abs.gov.au/statistics/people/aboriginal-and-torres-strait-islander-peoples/estimates-aboriginal-and-torres-strait-islander-australians/jun-2016

Australian Bureau of Statistics. (2023). *Population projections, Australia (2022 base to 2071)* (Dataflow POP_PROJ) [Data set]. ABS Data API. Retrieved December 2, 2026, from https://data.api.abs.gov.au/rest/data/ABS,POP_PROJ,1.0.0/0.3..2.2.2.A

Australian Competition and Consumer Commission. (2026, October). *E-bike safety consultation paper*. https://consultation.accc.gov.au/accc/policy-options-for-ebike-safety/supporting_documents/accc-e-bike-safety-consultation-paper-october-2026pdf

Australian Law Reform Commission. (2017). *Pathways to justice: Inquiry into the incarceration rate of Aboriginal and Torres Strait Islander peoples* (Report 133). https://www.alrc.gov.au/publication/pathways-to-justice-inquiry-into-the-incarceration-rate-of-aboriginal-and-torres-strait-islander-peoples-alrc-report-133/

Austroads. (n.d.). *AusRAP FAQs*. https://austroads.gov.au/safety-and-design/road-safety/ausrap/ausrap-faqs

Austroads. (2023). *National approach to measuring non-fatal crash outcomes: Stage 2* (AP-R694-23). https://austroads.gov.au/publications/road-safety/ap-r694-23

Austroads. (2026). *Keeping people safe when walking: Stream 2* (AP-R754-26). https://austroads.gov.au/publications/road-safety/ap-r754-26

Brameld, K., & Meuleners, L. (2018). *Aboriginal road safety review: Issues, initiatives and needs, Western Australia* (Phase 1). Government of Western Australia. https://wa.gov.au/system/files/2021-08/AboriginalRoadSafetyReviewIssuesInitiativeNeedsWPhase1_1.PDF

Bureau of Infrastructure and Transport Research Economics. (2022). *Social cost of road crashes* [Report prepared by the Australian National University]. https://www.bitre.gov.au/sites/default/files/documents/social-cost-of-road-crashes.pdf

Bureau of Infrastructure and Transport Research Economics. (2025a). *Assessment of road improvements in remote and regional areas* (Research Report 158). https://www.bitre.gov.au/publications/2025/assessment-road-improvements-remote-and-regional-areas

Bureau of Infrastructure and Transport Research Economics. (2025b). *Road deaths Australia: Monthly bulletin, December 2025*. https://datahub.roadsafety.gov.au/sites/default/files/documents/Road_deaths_Australia_Monthly_Bulletin_Dec2025.pdf

Cameron, P. A., Gabbe, B. J., Cooper, D. J., Walker, T., Judson, R., & McNeil, J. (2008). A statewide system of trauma care in Victoria: Effect on patient survival. *Medical Journal of Australia, 189*(10), 546–550. https://doi.org/10.5694/j.1326-5377.2008.tb02176.x

Cicchino, J. B. (2022). Effects of automatic emergency braking systems on pedestrian crash risk. *Accident Analysis & Prevention, 172*, Article 106686. https://doi.org/10.1016/j.aap.2022.106686

Cullen, P., Chevalier, A., Hunter, K., Gadsden, T., & Ivers, R. (2017). 'The program was the solution to the problem': Process evaluation of a multi-site driver licensing program in remote communities. *Journal of Transport & Health, 4*, 81–89. https://doi.org/10.1016/j.jth.2016.07.004

Cullen, P., Clapham, K., Hunter, K., Treacy, R., & Ivers, R. (2016). Challenges to driver licensing participation for Aboriginal people in Australia: A systematic review of the literature. *International Journal for Equity in Health, 15*, Article 134. https://doi.org/10.1186/s12939-016-0422-9

Cullen, P., Clapham, K., Lo, S., Rogers, K., Hunter, K., Treacy, R., Porykali, B., Keay, L., Senserrick, T., & Ivers, R. (2018). Communities driving change: Evaluation of an Aboriginal driver licensing programme in Australia. *Health Promotion International, 33*(6), 925–937. https://doi.org/10.1093/heapro/dax036

Curtin-Monash Accident Research Centre. (2016). *Evaluation of the effectiveness and cost-effectiveness of the rural run-off-road crash program, Western Australia* [Preliminary report]. Government of Western Australia. https://wa.gov.au/government/publications/evaluation-of-the-effectiveness-and-cost-effectiveness-of-rural-run-road-crash-program-western-australia

D'Elia, A., Newstead, S., & Petering, S. (2023). *Impact of COVID-19 on Victorian road safety* (Report No. 366). Monash University Accident Research Centre. https://doi.org/10.26180/23552010.v1

Department of Infrastructure, Transport, Regional Development and Communications. (2021, July). *Reducing trauma from light vehicles: Autonomous emergency braking* [Final regulation impact statement]. https://legislation.gov.au/F2021L01518/asmade/2021-11-05/supportingmaterial1/original/pdf

De Rome, L., Boufous, S., Georgeson, T., Senserrick, T., Richardson, D., & Ivers, R. (2014). Bicycle crashes in different riding environments in the Australian Capital Territory. *Traffic Injury Prevention, 15*(1), 81–88. https://doi.org/10.1080/15389588.2013.781591

Elvik, R. (2017). Road safety effects of roundabouts: A meta-analysis. *Accident Analysis & Prevention, 99*, 364–371. https://doi.org/10.1016/j.aap.2016.12.018

Federal Chamber of Automotive Industries. (2026, January 6). *2025 full-year new vehicle sales*. https://www.fcai.com.au/?p=5091

Hunter, K., Keay, L., Clapham, K., Lyford, M., Brown, J., Bilston, L., Simpson, J. M., Stevenson, M., & Ivers, R. Q. (2014). Buckle Up Safely (Shoalhaven): A process and impact evaluation of a pragmatic, multifaceted preschool-based pilot program to increase correct use of age-appropriate child restraints. *Traffic Injury Prevention, 15*(5), 483–490. https://doi.org/10.1080/15389588.2013.833328

Hussain, Q., Feng, H., Grzebieta, R., Brijs, T., & Olivier, J. (2019). The relationship between impact speed and the probability of pedestrian fatality during a vehicle–pedestrian crash: A systematic review and meta-analysis. *Accident Analysis & Prevention, 129*, 241–249. https://doi.org/10.1016/j.aap.2019.05.033

Independent Health and Aged Care Pricing Authority. (2026, June). *National hospital cost data collection public sector report 2023–24*. https://www.ihacpa.gov.au/sites/default/files/2026-05/nhcdc_public_sector_report_2023-24.pdf

Infrastructure Victoria. (2025, July 18). *Priority cycling corridor investment analysis*. https://assets.infrastructurevictoria.com.au/assets/Resources/Priority-Cycling-Corridor-Investment-Analysis.pdf

Keay, L., Clapham, K., Hunter, K., Ralph, M., Porykali, B., Lyford, M., Lo, W., & Ivers, R. (2018). Overcoming barriers to use of child car seats in an urban Aboriginal community: Formative evaluation of a program for Aboriginal Community Controlled Health Services. *Pilot and Feasibility Studies, 4*, Article 161. https://doi.org/10.1186/s40814-018-0351-z

Keay, L., Hunter, K., Brown, J., Simpson, J. M., Bilston, L. E., Elliott, M., Stevenson, M., & Ivers, R. Q. (2012). Evaluation of an education, restraint distribution, and fitting program to promote correct use of age-appropriate child restraints for children aged 3 to 5 years: A cluster randomized trial. *American Journal of Public Health, 102*(12), e96–e102. https://doi.org/10.2105/AJPH.2012.301030

Klauzner, I. (2021). *The impact of driver licence disqualification reforms* (Crime and Justice Bulletin No. 243). NSW Bureau of Crime Statistics and Research. https://bocsar.nsw.gov.au/content/dam/dcj/bocsar/documents/publications/cjb/cjb201-250/cjb243-report-impact-of-driver-licence-disqualification-reforms-2021.pdf

Kwan, I., & Mapstone, J. (2006). Interventions for increasing pedestrian and cyclist visibility for the prevention of death and injuries. *Cochrane Database of Systematic Reviews*, Article CD003438. https://doi.org/10.1002/14651858.CD003438.pub2

Lawrence, B., Fildes, B., Thompson, L., Cook, J., & Newstead, S. (2020). Evaluation of the 30km/h speed limit trial in the City of Yarra, Melbourne, Australia. *Traffic Injury Prevention, 21*(Suppl. 1), S96–S101. https://doi.org/10.1080/15389588.2021.1895990

Main Roads Western Australia. (2021, December). *Treatment resource guide*. https://www.mainroads.wa.gov.au/globalassets/technical-commercial/road-safety/treatment-resource-guide.pdf

Main Roads Western Australia. (2026, January). *Guidelines for pedestrian crossing facilities at traffic signals* (Version 2). https://www.mainroads.wa.gov.au/globalassets/technical-commercial/technical-library/road-and-traffic-engineering/traffic-management/traffic-signals/guidelines-for-pedestrian-crossing-facilities-at-traffic-signals-v2.pdf

Meuleners, L. B., Hendrie, D., & Lee, A. H. (2011). Effectiveness of sealed shoulders and audible edge lines in Western Australia. *Traffic Injury Prevention, 12*(2), 201–205. https://doi.org/10.1080/15389588.2010.537001

Monash Lens. (2025, February 19). *E-micromobility is booming, but so are injuries*. Monash University. https://lens.monash.edu/2025/02/19/1387291/e-micromobility-is-booming-but-so-are-injuries

Monash University Accident Research Centre. (2026, April 2). *Pedestrian safety gets a boost from 40km/h speed limits*. Monash University. https://www.monash.edu/muarc/news-and-events/articles/pedestrian-safety-gets-a-boost-from-40kmh-speed-limits

Mulvaney, C. A., Smith, S., Watson, M. C., Parkin, J., Coupland, C., Miller, P., Kendrick, D., & McClintock, H. (2015). Cycling infrastructure for reducing cycling injuries in cyclists. *Cochrane Database of Systematic Reviews, 2015*(12), Article CD010415. https://doi.org/10.1002/14651858.CD010415.pub2

Municipal Association of Victoria. (2023, July). *Pop-up bike lanes program: Reflections and lessons learned*. https://www.mav.asn.au/__data/assets/pdf_file/0006/32829/PUBL-DTP-MAV-Pop-up-Bike-Lanes-Program-reflections-and-Lessons-Learned-Jul-2023.pdf

National Road Safety Data Hub. (n.d.). *Hospitalised injuries*. https://datahub.roadsafety.gov.au/progress-reporting/hospitalised-injuries

NZ Transport Agency Waka Kotahi. (n.d.). *Safe system and safety benefits* [Pedestrian network guidance]. https://nzta.govt.nz/walking-cycling-and-public-transport/walking/walking-standards-and-guidelines/pedestrian-network-guidance/design/crossings/introduction/safe-system-and-safety-benefits/

Queensland Department of Transport and Main Roads. (2016a). *Evaluation of the Cairns Northern Cycleway*. https://www.tmr.qld.gov.au/-/media/Travelandtransport/Cycling/Research/Infrastructure-benefit-evaluations/EvaluationCairnsNorthernCycleway5December2016.pdf

Queensland Department of Transport and Main Roads. (2016b). *Evaluation of the David Low Way bicycle lanes*. https://www.tmr.qld.gov.au/-/media/Travelandtransport/Cycling/Research/Infrastructure-benefit-evaluations/EvaluationDavidLowWayBicycleLanes14December2016.pdf

Queensland Department of Transport and Main Roads. (2018). *Evaluation of Veloway 1 Stage D*. https://www.tmr.qld.gov.au/-/media/Travelandtransport/Cycling/Research/Infrastructure-benefit-evaluations/EvaluationVeloway1StageD14May2018.pdf

Richmond, S. A., Zhang, Y. J., Stover, A., Howard, A., & Macarthur, C. (2014). Prevention of bicycle-related injuries in children and youth: A systematic review of bicycle skills training interventions. *Injury Prevention, 20*(3), 191–195. https://doi.org/10.1136/injuryprev-2013-040933

Robinson, E., Edwards, P., Laverty, A., & Goodman, A. (2026). Do sports utility vehicles (SUVs) and light truck vehicles (LTVs) cause more severe injuries to pedestrians and cyclists than passenger cars in the case of a crash? A systematic review and meta-analysis. *Injury Prevention, 32*(1), 16–24. https://doi.org/10.1136/ip-2024-045613

SA Department for Infrastructure and Transport. (2023). *On the Right Track evaluation 2022/23*. Government of South Australia. https://dit.sa.gov.au/ontherighttrack/remote/evaluation_report_and_video

Sherrington, C., Fairhall, N. J., Wallbank, G. K., Tiedemann, A., Michaleff, Z. A., Howard, K., Clemson, L., Hopewell, S., & Lamb, S. E. (2019). Exercise for preventing falls in older people living in the community. *Cochrane Database of Systematic Reviews, 2019*(1), Article CD012424. https://doi.org/10.1002/14651858.CD012424.pub2

Stephan, K., Lawrence, B., & Newstead, S. (2019). Effectiveness of 40 km/h speed limits in reducing crashes on Melbourne roads with strip shopping and factors influencing effectiveness. *Proceedings of the Australasian Road Safety Conference 2019*. Australasian College of Road Safety. https://archive.acrs.org.au/article/effectiveness-of-40-km-h-speed-limits-in-reducing-crashes-on-melbourne-roads-with-strip-shopping-and-factors-influencing-effectiveness

St Vincent's Hospital Sydney. (2026, February 11). *E-bike emergency department presentations double in 12 months* [Media release]. https://www.svhs.org.au/newsroom/news/e-bike-emergency-department-presentations-double-in-12-months

Teschke, K., Harris, M. A., Reynolds, C. C. O., Winters, M., Babul, S., Chipman, M., Cusimano, M. D., Brubacher, J. R., Hunte, G., Friedman, S. M., Monro, M., Shen, H., Vernich, L., & Cripton, P. A. (2012). Route infrastructure and the risk of injuries to bicyclists: A case-crossover study. *American Journal of Public Health, 102*(12), 2336–2343. https://doi.org/10.2105/AJPH.2012.300762

UNSW Newsroom. (2026, June). *E-scooter injuries a growing toll on hospitals: New study*. UNSW Sydney. https://www.unsw.edu.au/newsroom/news/2026/06/e-scooter-injuries-a-growing-toll-on-hospitals-new-study

*Vehicle Standard (Australian Design Rule 107/00 – Emergency Lane Keeping Systems for Passenger Vehicles and Light Goods Vehicles) 2026* (Cth). https://www.legislation.gov.au/F2026L00278

*Vehicle Standard (Australian Design Rule 98/01 – Advanced Emergency Braking for Passenger Vehicles and Light Goods Vehicles) 2021* (Cth). https://www.legislation.gov.au/F2021L01519

*Vehicle Standard (Australian Design Rule 98/02 – Advanced Emergency Braking for Passenger Vehicles and Light Goods Vehicles) 2026* (Cth). https://www.legislation.gov.au/F2026L00284

Wilson, C., Willis, C., Hendrikz, J. K., Le Brocque, R., & Bellamy, N. (2010). Speed cameras for the prevention of road traffic injuries and deaths. *Cochrane Database of Systematic Reviews*, Article CD004607. https://doi.org/10.1002/14651858.CD004607.pub4

*Image credits:* photographs from Wikimedia Commons are credited in `website/img/photos/CREDITS.md`; Section 2.4.7 records that the credits are not yet shown on the site.

---

# Appendices

Appendices A to F support Section 4.2. Appendix G lists the website changes that the book depends on, and Appendix H lists the scripts and outputs.

## Appendix A. Participant information sheet

**Testing a website about road injuries**

**Who we are.** We are two students in COS30045 Data Visualisation at Swinburne University of Technology. We built a website called "Beyond the Road Toll". It uses charts to show what hospital records say about road-crash injuries in Australia from 2011 to 2021.

**What we are asking you to do.** Use the website on a laptop or phone while we watch. We will give you ten short tasks, such as finding a number or explaining what a chart shows. While you do them, please say out loud what you are looking at and thinking. At the end you will fill in a ten-question form and answer a few questions. The session takes about 25 minutes.

**We are testing the website, not you.** You cannot get anything wrong. If something is hard to find or understand, that tells us the website needs fixing.

**Content note.** The website is about people injured and killed in road crashes. If you or someone close to you has been affected, you can skip any task or any part of the website, or stop at any time. We will not ask you about personal experiences.

**Your choices.**
- Taking part is voluntary. You can say no, skip a task or stop at any time, without giving a reason and without any effect on you.
- If you stop, we will destroy any notes from your session.

**What we record.** We take written notes and note the time for each task. We do not record your voice, face or screen. We do not write down your name, email address or student ID. You will be called a code such as "P3", and we note only your age band (18–34, 35–54, 55 or over), the device you used and whether you often read charts. We do not record your screen either.

**What happens to the notes.** Only our team and our markers will see them. We will use them to improve the website and to report the results in our assignment without naming anyone. After our marks are released, we will shred paper notes and consent forms and delete all files. The consent form is stored separately from the notes and does not carry your code, so the two cannot be matched.

**Questions or concerns.** Ask us now or later at [[TEAM: team contact email and phone]]. If you have a concern about how the session was run, you can contact our tutor [[TEAM: tutor name and email]].

**If the session leaves you feeling upset.** Tell us and we will stop. Lifeline is available any time on 13 11 14.

*Keep this page for yourself.*

---

## Appendix B. Consent form

**Testing a website about road injuries (COS30045 student project)**

Please tick each box that you agree with.

- [ ] I have read the information sheet (or had it read to me), and I could ask questions.
- [ ] I understand that I am testing the website, not myself.
- [ ] I understand that the website is about road injury and death, and that I can skip any task or stop at any time.
- [ ] I agree to take part in a session of about 25 minutes.
- [ ] I understand that I can stop or withdraw at any time, without giving a reason, and that my notes will then be destroyed.
- [ ] I agree that the team may take written notes and times, which will be coded (P1, P2 and so on) and will not include my name. I understand that nothing is audio-, video- or screen-recorded.
- [ ] I understand that notes and this form will be destroyed after the marks for this assignment are released.

Signature: ______________________________   Date: ____ / ____ / ________

(Printed name is optional: ____________________________)

Moderator: I confirm that I explained the study and the participant agreed verbally before this form was signed.

Moderator initials: ________

*This form is stored apart from the session notes. Do not write the participant code, student ID or contact details on it.*

---

## Appendix C. Moderator script

Materials: laptop or phone with the site open at [[URL: Mercury]] on a fresh tab (reload between sessions, light theme, top of page); information sheet; consent form; task cards T1–T10 (one per card); SUS form; observer log; pen; stopwatch.

**1. Welcome and consent (3 minutes)**

"Thanks for helping. We are testing a website we built. We are testing the website, not you. If something is confusing, that is useful for us, so please say so.

The website is about people injured and killed in road crashes. If anything is upsetting, you can skip it or stop at any time. Have you read the information sheet? Do you have any questions?

Are you happy to take part? [Wait for yes.] Please tick the boxes and sign here. [Hand over consent form.] I will take notes and time you. I am not recording your voice, your face or your screen."

**2. Think-aloud warm-up (2 minutes)**

"While you work, please say out loud what you are looking at, what you are thinking and what you expect to happen, even if it seems obvious. I will not be able to help you with the website, because I want to see what happens when you use it alone. If you go quiet I may ask 'what are you thinking?'

Let us practise. Think about your home. Tell me how many windows it has, and say out loud how you work it out."

[Let them finish. If they stay silent, prompt once: "Keep telling me what you are thinking."]

**3. Tasks (about 14 minutes)**

"I will give you a card for each task and read it aloud. When you have an answer, say it and say 'done'. If you get stuck for a long time I may ask you to move on. That is not a failure on your part."

Hand over the card, read it aloud, start the stopwatch when the participant has finished reading the card. Stop it when the participant states an answer. At 3 minutes, say: "Thank you, let us move to the next one." Record the answer in the log.

Task cards (read verbatim):

- **T1.** "Using only the top of the page, roughly how many hospital admissions followed road crashes in 2021, and how does that compare with the number killed?"
- **T2.** "Chapter 1 says injuries did not fall. Is that just because there are more people in Australia now? Use the chart to find out."
- **T3.** "You will see grey shaded bands behind the line chart. What are they telling you, and should that change how you read the lines?"
- **T4.** "Find cyclists aged 75 and over. By how much did their hospital admissions change between the early and late 2010s, and how does that change if you take population growth into account?"
- **T5.** "Which type of road user is hurt most badly compared with how often they are admitted? Then tell me: does this chart count everyone who died in a crash?"
- **T6.** "Now look at how long people stay in hospital. For pedestrians aged 75 and over, about how many days is the average stay, and how does it compare with all road users that age?"
- **T7.** "In Chapter 4, look at cyclists only. How many cyclists were admitted in June 2020, compared with June 2019, and was June 2020 unusual?"
- **T8.** "Chapter 5 compares First Nations people with everyone else. Per 100,000 people, how did each group's rate change between 2011 and 2021?"
- **T9.** "Imagine you doubt that rise is real, and think it could be better recording or a bigger population. Find where the site tests that, and tell me what it concludes."
- **T10.** "Scroll to the end. In your own words, what is the main message of this site, and what would you tell a friend?"

Before T4, T5 and T7 the participant starts at the top of the chapter named; for the others they start where the last task ended. (Say "Start wherever you like on the page" for T9.)

**Neutral prompts (use only these)**

- "What are you thinking?"
- "What are you looking at now?"
- "What did you expect to happen?"
- "Is that what you expected?"
- "Can you tell me more about that?"
- If asked for help: "What would you do if I were not here?" or "I can't help with that, but it's fine to say you're not sure."
- If they ask whether an answer is right: "Thank you, let us go on."

Do not point, name a control, read a label or confirm an answer. Hints are given only to unblock a participant who has been stuck for 3 minutes, and each is logged as an assist (the task is scored partial).

**4. SUS questionnaire (3 minutes)**

"Please fill in this short form about the website as a whole. Give your first reaction and do not think too long. [Hand over Appendix E.]"

**5. Interview (3 minutes)**

Ask the questions in Appendix F in order, and note the answers.

**6. Wrap-up and safety check**

"How are you feeling after that? Was any of it upsetting?" [Record "fine" or "raised concern".] "If anything comes up later, Lifeline is on 13 11 14, and you can contact us on the sheet. Thank you. Your notes are labelled with a code only, and you can still ask us to destroy them: you can tell us your code only if you remember it, otherwise let us know your session time."

**After the session:** reload the site, note any technical fault on the log, and file the consent form separately from the notes.

---

## Appendix D. Observer log template

One copy per participant. Participant code: ______   Date: __________   Moderator: ______   Note-taker: ______

Device: [ ] Laptop   [ ] Phone   Viewport width (px): ______   Browser: ____________   Theme: [ ] Light  [ ] Dark

Age band: [ ] 18–34  [ ] 35–54  [ ] 55+     Reads charts: [ ] rarely  [ ] sometimes  [ ] often

Outcome: S = success, P = partial (with hint or imprecise), F = fail, N = not reached. Severity 0–4 (0 not a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe). Errors are wrong paths, wrong answers or misread values. Assists are hints.

| Task | Start (mm:ss) | End (mm:ss) | Time (s) | Answer given (words) | Outcome S/P/F/N | Errors (n, describe) | Assists (n, what) | Notable quote | Problem seen (short) | Severity 0–4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | | | | | | | | | | |
| T2 | | | | | | | | | | |
| T3 | | | | | | | | | | |
| T4 | | | | | | | | | | |
| T5 | | | | | | | | | | |
| T6 | | | | | | | | | | |
| T7 | | | | | | | | | | |
| T8 | | | | | | | | | | |
| T9 | | | | | | | | | | |
| T10 | | | | | | | | | | |

**Things to watch for (tick and add detail in the notes).**

- [ ] Did the participant notice that changing a control also changed the second chart (T4, T5, T6, T7)?
- [ ] Did they find the Counts / Per 100,000 or Per person toggle without help (T2, T4)?
- [ ] Did they read a count when asked about risk, or an index line as a count (T2, T4, T8)?
- [ ] Did they find the caveats (grey bands, source line, "deaths in hospital") unprompted (T3, T5)?
- [ ] On phone: did a tap open a tooltip, and did they know how to close it? Did they lose the chapter links when scrolling?
- [ ] Hover or tap targets that were missed or mis-hit (Chapter 5 Highlight buttons, navigation).
- [ ] Spontaneous comments about trust, tone or feeling blamed.

**Notes.** Technical faults: ______________________   Distress or concern: [ ] none  [ ] some (stop session)

**T10 ideas mentioned** (tick): [ ] (a) deaths fell, injuries did not  [ ] (b) people outside cars carry more harm  [ ] (c) 2020 and cyclists  [ ] (d) First Nations rate rising

**SUS score (calculated later):** ______      **Interview notes:** see Appendix F sheet

**Emotional-safety check:** [ ] fine  [ ] raised concern

---

## Appendix E. System Usability Scale

Participant code: ______   Date: ________

For each statement, circle the number that best shows how you feel after using the website. 1 means "Strongly disagree" and 5 means "Strongly agree". Please answer every statement.

| # | Statement | Strongly disagree 1 | 2 | 3 | 4 | Strongly agree 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | I think that I would like to use this website frequently. | 1 | 2 | 3 | 4 | 5 |
| 2 | I found the website unnecessarily complex. | 1 | 2 | 3 | 4 | 5 |
| 3 | I thought the website was easy to use. | 1 | 2 | 3 | 4 | 5 |
| 4 | I think that I would need the support of a technical person to be able to use this website. | 1 | 2 | 3 | 4 | 5 |
| 5 | I found the various functions in this website were well integrated. | 1 | 2 | 3 | 4 | 5 |
| 6 | I thought there was too much inconsistency in this website. | 1 | 2 | 3 | 4 | 5 |
| 7 | I would imagine that most people would learn to use this website very quickly. | 1 | 2 | 3 | 4 | 5 |
| 8 | I found the website very cumbersome to use. | 1 | 2 | 3 | 4 | 5 |
| 9 | I felt very confident using the website. | 1 | 2 | 3 | 4 | 5 |
| 10 | I needed to learn a lot of things before I could get going with this website. | 1 | 2 | 3 | 4 | 5 |

**Scoring (for the team, not shown to participants).** Odd items: score − 1. Even items: 5 − score. Add the ten results and multiply by 2.5 (range 0 to 100).

Source: Brooke (1996), with "website" in place of "system".

---

## Appendix F. Post-session interview

Ask in order. Record short answers and exact words where possible, with no names.

1. **Ease.** "What was the easiest thing to do on the website, and what was the hardest or most confusing?" (Prompt: "Was there a moment you did not know what to do next?")
2. **Trust.** "How much do you trust the numbers on the website? What made you feel that way?" (Prompt: "Did you notice where the numbers came from?" Note whether the source line or Behind the Data page was mentioned.)
3. **Tone.** "Did anything on the website feel blaming, unfair to any group of people or upsetting? Tell me what, and what you would change." (Note any mention of cyclists, older people, pedestrians or First Nations people.)
4. **Changes.** "If you could change one thing about the website, what would it be?"
5. **Optional, if time allows.** "Who do you think this site is for?"

**Close.** "How are you feeling after the session? Is there anything you would like to say or ask us?" Record: [ ] fine  [ ] raised concern. Mention Lifeline (13 11 14) as on the information sheet.

Thank the participant. Remind them that notes are coded and will be destroyed after marks are released, and that they can still withdraw.

## Appendix G. Pre-submission website fixes

This is the consolidated, de-duplicated list of every website change tagged SITE FIX in this book. The website was not changed for this draft, so none of these is done. File references are to the `website/` folder; line numbers come from the ethics and accessibility audits of 4 December 2026.

| # | Fix | Section | File(s) | WCAG or ethics reason |
| --- | --- | --- | --- | --- |
| 1 | Restore a compact data table (or `<details>` table) per board | 4.1 (referred to in 2.4.5) | `index.html`, `causes.html`, `solutions.html`; `js/charts/ch1.js` to `ch5.js` | WCAG 1.1.1 and 1.3.1: no text equivalent of the chart data; access as fairness |
| 2 | Make the accessible names of chart rows and Solutions pins start with or contain their visible text (88 axe hits) | 4.1 (referred to in 2.4.5) | `js/charts/ch3.js` (row `aria-label`); `js/pages/causes.js` (`.p-row`); `solutions.html` or `js/pages/solutions.js` (`.street-pin`) | WCAG 2.5.3 Label in Name (A) |
| 3 | Fix the dark-theme contrast of `.pin-code` (white on #F07167, 2.89:1) | 3.2 (cross-referenced in 4.1) | `css/pages.css` (`.pin-code`) or an `editorial.css` dark override | WCAG 1.4.3 Contrast (AA) |
| 4 | Add `tabindex="-1"` to `<main id="main">` | 4.1 | `index.html`, `causes.html`, `solutions.html` | WCAG 2.4.1 and 2.4.3 (best practice) |
| 5 | Blank `died_per_1000`, `ci_low`, `ci_high` and `avg_stay` where the publish flag is FALSE; drop undrawn road-user rows from `ch4_monthly.csv` | 2.4.1 | `data/severity.csv`, `data/ch4_monthly.csv` (and the KNIME outputs they are copied from) | Privacy: files must enforce our own publication rule |
| 6 | Chapter 5: show the 25% floor and the +14% to +56% range, or link to `causes.html#c4`; change "remains real" to "remains after these corrections" | 2.4.2 | `index.html` (Chapter 5 text and caveat) | Ethics: one stark figure about a named community; graphical integrity |
| 7 | Replace "Who Is Left Behind", the nav label "Left Behind" and "the widest gap" with neutral wording (for example "Who carries the burden", "difference") | 2.4.2 | `index.html` (kicker, nav label, Chapter 5 text) | Ethics: deficit discourse |
| 8 | Reword the four causal lines as description and mark mechanisms as context from the literature | 2.4.3 | `index.html` lines 179, 198, 376, 388 | Ethics and integrity: claims the data cannot support |
| 9 | Add the "Vic 2012 / NSW 2017 counting changes lower later counts" note to Chapters 2 and 4; show the Chapter 5 interval or link to the check | 2.4.4 | `index.html`; `js/charts/ch2.js`, `ch4.js`, `ch5.js` | Graphical integrity: breaks and uncertainty |
| 10 | Say "admissions" for "people"; add "These are hospital admissions, not people; records are by home address, not crash location" | 2.4.4 | `index.html` lines 113, 144, 169 | Accuracy of the unit of count |
| 11 | Cite the pedestrian speed-fatality figures and "1,314 in 2025" | 2.4.4 | `index.html` lines 144, 247, 277 | Traceability of outside facts |
| 12 | Add one sentence that raw counts cannot be compared across groups of different size | 2.4.4 | `index.html` (near the top) | Graphical integrity |
| 13 | Self-host Newsreader and Public Sans, delete the Google Fonts links, correct the README ("no CDN at runtime") | 2.4.5 | `index.html`, `causes.html`, `solutions.html` (lines 9 to 11 on the first); `css/`; `README.md` line 3 | Reader privacy: IP address and user agent sent to Google |
| 14 | Caption stock photos "Illustrative photograph"; crop or replace the hero image; add a one-line content note | 2.4.5 | `index.html`; `img/photos/hero-street.jpg`, `img/photos/ch1-hospital.jpg` | Ethics: identifiable pedestrians; distress |
| 15 | Add a photo-credits block (author, title, licence, link, "cropped" where changed) to `index.html` and `solutions.html`; add author names to `CREDITS.md`; recheck the hero photo's licence | 2.4.7 | `index.html`, `solutions.html`, `img/photos/CREDITS.md` | Licence compliance: six of seven licences require attribution |

## Appendix H. Reproducibility

All paths are relative to the repository root. Every number in the book can be traced to one of the following, and none of the website files was changed to produce them.

**KNIME workflow and pipeline** (`processing/knime/`)

- `knime/BeyondTheRoadToll.knwf`: the workflow file, **attached to the submission**; `knime/BeyondTheRoadToll/` holds the unpacked workflow.
- `processing/knime/build_workflow.py`, `sections/ch1.py` to `ch5.py`, `knimelib.py`: generate the workflow. `run_headless.py` runs it; `compare.py` compares outputs; `README_SECTIONS.md` describes the sections.
- Outputs: the seven CSV files in Section 2.2, copied to `website/data/`.

**Independent reference implementation** (`processing/reference/`)

- `reference_outputs.py` recomputes all seven outputs in pandas. `processing/VALIDATION.md` records the cell-by-cell comparison (maximum difference 0).
- `data/processed/KEY_NUMBERS.md` traces each number in the story to a file, filter and column.

**Research checks** (`processing/research_checks/`)

- `data_checks.py` and `data_checks_ch5.py`: the 2 December checks reported in `report/research/DATA_CHECKS.md`.
- `ethics_checks.py`: small cells, reader privacy and photo credits; output in `report/design_book/ethics/ethics_checks_output.txt` and `ETHICS_EVIDENCE.md`.
- `make_eda_figures.py`: regenerates Figures 3 to 6 (`report/design_book/figures/eda/`); facts and captions in `EDA_FACTS.md`.
- `build_state_rates.py`, `solutions_ageing_projection.py`, `solutions_costs.py`, `solutions_sizing.py`: supplementary calculations for Behind the Data and Solutions; outputs in `out/`.

**Accessibility audit** (`report/design_book/audit/`)

- `A11Y_AUDIT_V3.md`: the 4 December audit. `raw/` holds the scripts (`audit1.js` to `audit5.js`, `contrast_cvd.js`) and their output (`audit1.json` to `audit3.json`, `audit4.txt`, `audit5.txt`, `contrast_cvd.json`).

**Figures** (`report/design_book/figures/`, `report/figures/`)

- `report/design_book/figures/eda/` (Figures 3 to 6), `report/design_book/figures/wireframes_v3/` (Figures 11 to 15), `report/figures/wireframes/` and `report/figures/storyboard/` (Figures 7 to 10), each as PNG with an SVG source where one exists.

