# T5 output: ethics section for the Design Book

Three parts follow: SECTION 2.4, REPLACEMENT FOR 2.1 PARAGRAPH, REFERENCES CITED.

---

# SECTION 2.4

### 2.4 Ethical Considerations: Could Publishing This Hurt Anyone?

A story about hospital injuries can harm several groups. People in the records could be identified. Communities named in the story (First Nations people, older people, cyclists, pedestrians) could be blamed by how the numbers are framed. Readers, including bereaved or injured ones, could be tracked, distressed or shut out. Usability participants could be put at risk, and an overstated chart damages trust in data. Visualisations influence decisions, so designers owe more than accuracy (Correll, 2019), and "it is not only numbers but also the feeling of numbers that is important" (Kennedy & Hill, 2018).

We applied one test. A publication is acceptable if (1) no person can be identified from it; (2) no group is blamed or stigmatised by framing the data cannot support; (3) the charts do not mislead; (4) readers are not tracked; and (5) every claim is traceable. The evidence is in `report/design_book/ethics/ETHICS_EVIDENCE.md` (checks E1–E6). The website was not changed for this draft, so each unresolved problem is a residual risk tagged `[[SITE FIX]]`. Guidance we could not open is not relied on.

#### 2.4.1 Privacy of the people in the records

**The unit is a hospitalisation, not a person.** The BITRE data dictionary defines a separation as "an episode of care for an admitted patient" (p. 1) and places remoteness by "the usual residence of the patient" (p. 3). No file we hold or publish contains a name, address, date of birth or hospital.

**We add nothing finer than BITRE's own release.**

| Check | Result |
|---|---|
| `ch2_age_roaduser.csv` cells re-derived from the raw sheet | 385 of 385 exact |
| `ch4_monthly.csv` cells re-derived (all road users, 12 months, 11 years) | 132 of 132 exact |
| BITRE national raw sheet: traffic cells with a count of 1–4 | 60,390 (35,507 are a single case) |
| Cells where the single case died in hospital | 316 |
| Site CSVs: count cells tested, and cells of 1–4 | 3,754 and 302 (12 CSVs, all national) |
| Site cells crossing age with sex, remoteness or month | 0 |
| BITRE state and First Nations files: smallest published cell; "n.p." cells | 5; 265 (state) and 70 (First Nations) |

Every site cell is a sum of BITRE cells. BITRE's national file is far more detailed: it reports counts of 1 by month, remoteness, age, sex and road user (10,069 such combinations) without suppression. The data dictionary describes no suppression rule, so we report only what BITRE does: nothing below 5 in the state and First Nations files.

The source is also constrained in law. The Australian Institute of Health and Welfare (AIHW), which supplies the hospital records, may publish only where "the publication does not identify the information subject" (*Australian Institute of Health and Welfare Act 1987* (Cth) s 29(2)(d)). The Australian Bureau of Statistics (ABS) treats a minimum-contributor threshold as standard control for small cells (ABS, 2021b) and calls the last of its Five Safes the check that results are non-disclosive before release (ABS, 2021a). We could not open the Office of the Australian Information Commissioner's guidance, so we make no Privacy Act claim. Our own rules add a layer: rates only with at least 100 cases and 10 deaths, stays only with at least 100 hospitalisations, and cells under 30 cases a year hatched.

**Verdict and limits.** A person could not be picked out of our files. Two limits remain. First, this shows we add no risk beyond BITRE's release, not that the release is safe against someone with outside knowledge, such as a local news report; we ran no formal re-identification test. Second, our files do not enforce our own rule. In `severity.csv`, 178 of 280 rows have `publish_rate` = FALSE and the charts withhold them, but 176 still hold deaths per 1,000 and interval values in the downloadable file, and 98 rows have 1–9 deaths. `ch4_monthly.csv` holds 263 counts of 1–9 for road users no chart draws. [[SITE FIX: blank `died_per_1000`, `ci_low`, `ci_high` and `avg_stay` in `severity.csv` where the publish flag is FALSE; drop the undrawn road-user rows from `ch4_monthly.csv`]]

#### 2.4.2 First Nations data: sovereignty, framing and caveats

Chapter 5 uses data about Indigenous people that others collected and govern. The CARE Principles name an ethics principle "to minimize harm, maximize benefits, promote justice, and allow for future use" (Carroll et al., 2020). Maiam nayri Wingara defines Indigenous Data Sovereignty as "The right of Indigenous Peoples to exercise ownership over Indigenous Data" (Maiam nayri Wingara, n.d.), and Walter (2026) confirms these principles still guide national policy. The Code of Ethics of the Australian Institute of Aboriginal and Torres Strait Islander Studies (AIATSIS) rests on four principles, including Indigenous self-determination and leadership (AIATSIS, 2020, as summarised by CASRAI, n.d.; we could not open the Code). We use public aggregates held by BITRE and AIHW, and First Nations people took no part in our design or publication decisions.

The main framing risk is deficit discourse. Walter (2016) names the "five Ds" of data on Indigenous people: "disparity, deprivation, disadvantage, dysfunction and difference". Deficit discourse "is a barrier to improving health outcomes" (Fogarty et al., 2018). A chart that only shows one group's rate above another's risks this pattern.

**What the site does.** It uses BITRE's terms, has no "behaviour", "problem" or "disadvantaged" (E4), attributes cause to structure and place (`index.html:377, 382, 392`), and shows per-100,000 rates by default. It prints the limit beside the claim (`index.html:342`): "Recorded rates vary with Census population denominators and how completely hospitals record Indigenous status … These hospital records describe outcomes, not blame."

The caveat is warranted. Nationally, "An estimated 88% of Indigenous patients were correctly identified in Australian public hospital admission records in 2011-12", but 58% (46–69%) in the Australian Capital Territory, and from "77% (72-81%) in major cities to 99% (96-100%) in very remote areas" (AIHW, 2013). We found no newer study, so any correction for later years is a hypothesis (`report/research/DATA_CHECKS.md`). Our checks bound the rise without explaining it away. Between 25% (every correction at its extreme) and 76% (population growth only) of the rise in counts remains, and 57% after two corrections. The per-person rise is +55.9% as shown, +37.2% after the identification correction, and +14% with a Census-based 2011 denominator as well.

**What is not yet safe.**
- Chapter 5 says "57–76% of the decade's count rise remains real", omitting the 25% floor, and gives the headline +56% ("1.5×") without the +37% and +14% alternatives. One stark number about a named community can be read as a verdict on it. [[SITE FIX: show the 25% floor and the +14% to +56% range in Chapter 5, or link `causes.html#c4` from its caveat; change "remains real" to "remains after these corrections"]]
- The kicker "Who Is Left Behind", the nav label "Left Behind" and "the widest gap" lean towards deficit framing. [[SITE FIX: use a neutral label such as "Who carries the burden", and "difference" for "gap"]]
- No Aboriginal or Torres Strait Islander person reviewed Chapter 5. We recommend that review as future work, before any release beyond the unit. [[TEAM: add this to Future Improvements in Section 5]]

#### 2.4.3 Blame, stigma and respectful language

We audited all page text and chart strings (E4). "Accident" appears 0 times and "crash" 48. There are 0 blame words (careless, reckless, fault, negligent, speeding, drink, distracted), 0 uses of "behaviour", and 0 of "elderly", "frail", "senior" or "victim". The one "blame" is the Chapter 5 disclaimer. BITRE's category names contain "accident"; we say "crash" except when quoting one.

The guidance is uneven. Injury Matters (n.d.) lists "accident" as incorrect because it "Implies the incident happened spontaneously, without reason or human intervention", and warns against language that "negatively generalises the persons' behaviour to a whole subgroup of people". The Associated Press rule is narrower, applying when negligence is claimed or proven (AP Stylebook, as reported by Schmitt, 2016), so we do not say the word is banned. An experiment found that shifting from pedestrian- to driver-focused language reduced victim-blaming (Goddard et al., 2019; read through a press release). The Safe System places responsibility on design: "The Safe System recognises that people will make mistakes and may have road crashes" (Department of Transport and Planning, 2025; see also International Road Assessment Programme, n.d.). We could not open the National Road Safety Strategy 2021–30. For older people, the Solutions page rebuts "Older people should stay off the road" as "Not supported and not fair" (`solutions.html:382`). Ageism is "when age is used to categorize and divide people in ways that lead to harm, disadvantage, and injustice" (World Health Organization [WHO], 2021). We found no verified Australian guidance on "older people" against "elderly", so that choice is our judgement.

Causal overreach is a quieter form of blame, or of false comfort. Four lines go beyond what hospital counts can show (E4; `GAPS.md` item 8):
- "Safer cars solved half the road toll" (`index.html:388`): no figure gives "half", and the data hold no cause.
- Policies "left the vast non-fatal bulk untouched" (`index.html:179`): the data have no policy variable.
- Rural "high-speed" roads "raise crash risk" (`index.html:377`): records hold residence, not crash site or speed.
- Gravel and bollards "trigger nearly half of older-rider hospitalisations" (`index.html:198`): the 44% is the share with counterparty "non-collision".

[[SITE FIX: reword as description, for example "Deaths fell; injuries did not"; mark mechanisms as context from the literature]]

#### 2.4.4 Graphical integrity

Tufte (2001) includes a chapter on detecting graphical deception, and "The data never speak for themselves" (D'Ignazio, in Dizikes, 2020), so each chart carries its context. Our checks (E5):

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

**Access as fairness.** Following WCAG 2.2 "will make content more accessible to a wider range of people with disabilities" (Campbell et al., 2024). Our audit of 4 December 2026 (`report/design_book/audit/A11Y_AUDIT_V3.md`; axe-core, 12 runs) found:

| Result | Detail |
|---|---|
| axe WCAG A/AA | Not zero: 98 node-hits over 2 rules. `label-content-name-mismatch`: 88 hits on all three pages (index 44, causes 36, solutions 8). `color-contrast`: 10 hits, Solutions in dark theme only (white on #F07167, 2.89:1) |
| axe best-practice | 0 violations in all 12 runs |
| Keyboard | 62 tab stops on the home page, no trap, visible focus on every stop |
| Overflow | None at 375 px, 1280 px or 200% zoom |
| Data-table alternative | None; the "Show the numbers" tables were removed in v3 |
| Screen-reader testing | Not done |

Section 4.1's "0 axe-core violations" describes Iteration 2, not v3. [[TEAM: update Section 4.1 to the V3 audit numbers]] Without data tables, readers who browse by screen reader or use only the keyboard cannot read the numbers as a table. [[SITE FIX: restore a compact data table per board; fix the 98 label-in-name and contrast hits]] We make no legal claim under the *Disability Discrimination Act 1992* (Cth): we could read only its table of contents.

#### 2.4.6 Usability participants

Section 4.2 plans 5–6 adult volunteers in 25-minute think-aloud sessions; none has been run. Participation will be voluntary and start with consent. Only task outcomes, times, SUS scores and notes are recorded, under labels P1–P6 with no names. The tasks ask for no personal information, though some participants may have lived experience of road injury. [[TEAM: confirm the consent script says participants may stop at any time, that no audio or screen is recorded, and that raw notes are destroyed after marking]]

The framework is the *National Statement on Ethical Conduct in Human Research*. The 2023 edition has been superseded: both pages we opened say the 2025 edition took effect from 23 June 2026 (Curtin University, n.d.; MinterEllison, 2026), though one search result gave another date and nhmrc.gov.au did not respond. Risk "exists on a spectrum and may arise from multiple sources" (MinterEllison, 2026). We could not read the Statement, so we rely on none of its tiers. We judge the sessions low risk; that judgement is ours.

Swinburne says "Educational and training exercises that are being conducted at Swinburne do not usually require review" (Swinburne University of Technology, n.d.-a). Its FAQ sets exemption conditions, including no "research outcomes (such as dissertations/theses or mini theses, journal/conference papers)" and that "Consent waivers are not eligible for exemption" (Swinburne University of Technology, n.d.-b). These pages do not rule on our test, and committees "cannot retrospectively grant ethics approval" (n.d.-a), so the answer is needed before sessions begin. [[TEAM: confirm with tutor that the classroom usability test needs no ethics review]]

#### 2.4.7 Licences and attribution

| Source | Licence | What we can say |
|---|---|---|
| BITRE hospitalised-injury workbooks | Not confirmed | The three workbooks contain no licence statement (the Cover sheet is an image; the Index sheet has none) and bitre.gov.au could not be reached. We therefore cite BITRE and AIHW, publish only derived aggregates and do not redistribute the workbooks. [[TEAM: confirm BITRE licence on bitre.gov.au/about/copyright in a browser]] |
| ABS population and First Nations estimates | CC BY 4.0 (verified) | Material "is to be attributed to this department" (ABS, n.d.). CC BY also requires a licence link and a note that changes were made (Creative Commons, n.d.-a); our rates are derived. We did not check whether the licence covers the ABS Data API host. |
| Australian Road Deaths Database | CC BY 3.0 AU, as recorded in our source log | Unverified: data.gov.au returned HTTP 403. If correct, we must credit author and title, keep copyright notices and say we changed the data (Creative Commons, n.d.-b). |
| Seven Wikimedia Commons photographs | CC BY (2.0, 2.5, 4.0), CC BY-SA (2.0 twice, 4.0), public domain, per `CREDITS.md` | We did not open the Commons file pages. "reusers must attribute the work by providing a credit line" with "the name of the Original Author (or pseudonym, if applicable) if supplied" (Wikimedia Commons, n.d.-a). |

The photo gap is a compliance failure, not a harm to people pictured. Six of the seven licences need attribution and no credit appears on the site. `CREDITS.md` is linked from no page and lists no authors. The hero photo's EXIF reads "All rights reserved", which conflicts with its stated CC BY-SA 2.0 licence. CC BY-SA adaptations must stay under the same licence (Wikimedia Commons, n.d.-b). [[SITE FIX: add a photo-credits block (author, title, licence, link, "cropped" where changed) to `index.html` and `solutions.html`; add author names to `CREDITS.md`; recheck the hero photo's licence on its Commons page]]

#### Summary of risks

| # | Risk | Who could be harmed | Evidence | Mitigation in place | Residual risk and action |
|---|---|---|---|---|---|
| 1 | Re-identification from small cells | People hospitalised | 302 national cells of 1–4 in 12 CSVs, none crossed with sex, residence or month; 385/385 and 132/132 cells re-derive; BITRE raw has 60,390 cells of 1–4 | Aggregates only; own thresholds; nothing finer than BITRE | Low. Not tested against outside knowledge |
| 2 | Withheld rates still in `severity.csv` | None directly; trust | 176 of 178 withheld rows carry rates | Charts withhold them | Low. [[SITE FIX]] blank them |
| 3 | Admissions presented as people | Readers; people admitted twice | `index.html:113,144,169`; dictionary p. 1 | Unit stated in Design Book | Medium. [[SITE FIX]] say "admissions" |
| 4 | One stark First Nations figure | First Nations people | "57–76%" omits the 25% floor; +56% against +37% and +14% | Caveat "outcomes, not blame"; rates by default | Medium. [[SITE FIX]] show range and floor |
| 5 | Deficit labels; no First Nations review | First Nations people | "Left Behind", "widest gap"; no reviewer | Structural framing; BITRE terms | Medium. [[SITE FIX]] relabel; review as future work |
| 6 | Causal claims the data cannot support | All readers; groups blamed | `index.html:179,198,377,388` | None | Medium. [[SITE FIX]] reword |
| 7 | Uncited outside facts | Readers | `index.html:144,247,277` | Sources kept in repository | Low. [[SITE FIX]] cite |
| 8 | Breaks unmarked in Ch2 and Ch4; no Ch5 interval | Readers | E5 | Zero baselines, labelled index, hatching | Low. [[SITE FIX]] add notes |
| 9 | Google Fonts request | Readers | `index.html:9-11`; IP and user agent sent | No cookies, analytics or forms; one local key | Low. [[SITE FIX]] self-host |
| 10 | Distress; no content note | Bereaved or injured readers | No note; "do not make it home" | No injury images; neutral terms | Low. [[SITE FIX]] one-line note |
| 11 | Exclusion by inaccessible charts | Readers with disability | 98 node-hits, 2 rules; no data tables; no screen-reader test | Keyboard, contrast, reduced motion; 0 best-practice hits | Medium. [[SITE FIX]] tables and fixes |
| 12 | Usability test without confirmed review | Participants | Swinburne pages give conditions, not a ruling | Voluntary, consent, P1–P6 | Low. [[TEAM]] confirm with tutor |
| 13 | Licence and attribution gaps | Data providers; photographers | BITRE unconfirmed; 0 of 6 required credits shown | Derived aggregates only; no raw workbooks | Medium. [[TEAM]] and [[SITE FIX]] |
| 14 | People visible in hero photo | Pedestrians pictured | About 9 small figures; EXIF "All rights reserved" | Public place; no close-ups | Low. [[SITE FIX]] crop or replace |

**Conclusion.** We found no way the published data could single out a person, no blame language and no misleading axis, but not every risk is controlled. Six are medium: the "people" wording, the First Nations headline, the deficit labels and missing review, the four causal lines, accessibility, and attribution. All can be fixed on the site. Until they are, we judge the site acceptable for a classroom assessment and not yet ready for wider public release. Two judgements rest on the team alone: that the usability test needs no ethics review, and that the BITRE licence permits our use.

---

# REPLACEMENT FOR 2.1 PARAGRAPH

**Security, privacy and ethics.** The data are aggregated counts with no individual records, and every published figure is a sum of cells in BITRE's own release. The website is static, collects no personal data and sets no cookies; the only stored value is the reader's theme choice, and the one third-party request is for Google Fonts. Section 2.4 sets out the privacy, First Nations, language, graphical-integrity, accessibility, participant and licence checks, and lists the risks that remain. The BITRE workbooks' licence could not be confirmed, so we cite BITRE and do not redistribute the workbooks [[TEAM: confirm BITRE licence on bitre.gov.au/about/copyright in a browser]].

Note for the orchestrator: the old paragraph said "BITRE's suppression protects small groups". The audit found the national file has no suppression (60,390 cells of 1–4); only the state and First Nations files suppress below 5. The replacement drops that claim. The old paragraph's "Photographs ... listed in CREDITS.md" is also left out, because the credits are not on the site.

---

# REFERENCES CITED

Copied from `ETHICS_SOURCES.md`, APA 7. All were accessed 4 December 2026. Entries marked (V2) are VERIFIED-2.

Australian Bureau of Statistics. (n.d.). *Website, privacy, copyright and disclaimer*. https://www.abs.gov.au/website-privacy-copyright-and-disclaimer

Australian Bureau of Statistics. (2021a, November 8). *Five Safes framework*. https://abs.gov.au/about/data-services/data-confidentiality-guide/five-safes-framework

Australian Bureau of Statistics. (2021b, November 8). *Treating aggregate data*. https://www.abs.gov.au/about/data-services/data-confidentiality-guide/treating-aggregate-data

Australian Institute of Aboriginal and Torres Strait Islander Studies. (2020). *AIATSIS code of ethics for Aboriginal and Torres Strait Islander research*. AIATSIS. https://aiatsis.gov.au/research/ethical-research/code-ethics (V2: primary page returned HTTP 403; principles read in the CASRAI summary below)

Australian Institute of Health and Welfare. (2013). *Indigenous identification in hospital separations data: Quality report* (Cat. no. IHW 90). AIHW. https://pp.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations (opened on an AIHW mirror host; confirm on the live site)

*Australian Institute of Health and Welfare Act 1987* (Cth) s 29. https://www.legislation.gov.au/C2004A03450/2018-11-27/2018-11-27/text/original/epub/OEBPS/document_1/document_1.html

Campbell, A., Adams, C., Bradley Montgomery, R., Cooper, M., & Kirkpatrick, A. (Eds.). (2024). *Web content accessibility guidelines (WCAG) 2.2* (W3C Recommendation 12 December 2024). World Wide Web Consortium. https://www.w3.org/TR/WCAG22/

CASRAI. (n.d.). *AIATSIS code of ethics*. https://www.casrai.org/guides/aiatsis-code-of-ethics

Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovell, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. *Data Science Journal, 19*, Article 43. https://doi.org/10.5334/dsj-2020-043

Correll, M. (2019). Ethical dimensions of visualization research. In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*. ACM. https://doi.org/10.1145/3290605.3300418

Creative Commons. (n.d.-a). *Attribution 4.0 International (CC BY 4.0)*. https://creativecommons.org/licenses/by/4.0/

Creative Commons. (n.d.-b). *Attribution 3.0 Australia legal code*. https://creativecommons.org/licenses/by/3.0/au/legalcode

Curtin University. (n.d.). *2025 National Statement*. https://www.curtin.edu.au/research/research-integrity-and-ethics/human-ethics/2025-national-statement/ (V2)

Department of Transport and Planning. (2025, January 8). *Our road safety goals*. Road Safety Action Plan 2, State Government of Victoria. https://www.vic.gov.au/road-safety-action-plan-2/our-road-safety-goals

Dizikes, P. (2020, March 9). The elephant in the server room. *MIT News*. https://news.mit.edu/2020/data-feminism-catherine-dignazio-0309 (V2: source of the D'Ignazio quotation)

Fogarty, W., Lovell, M., Langenberg, J., & Heron, M.-J. (2018). *Deficit discourse and strengths-based approaches: Changing the narrative of Aboriginal and Torres Strait Islander health and wellbeing*. Lowitja Institute. https://lowitja.org.au/resource/deficit-discourse-strengths-based/ (confirm the third author's spelling on the PDF)

Goddard, T., Ralph, K. M., Thigpen, C. G., & Iacobucci, E. (2019). Does news coverage of traffic crashes affect perceived blame and preferred solutions? Evidence from an experiment. *Transportation Research Interdisciplinary Perspectives, 3*, Article 100073. https://doi.org/10.1016/j.trip.2019.100073 (V2: read through a press release; volume and article number to be checked)

International Road Assessment Programme. (n.d.). *Road safety toolkit: Safe System*. https://toolkit.irap.org/?p=255

Injury Matters. (n.d.). *Language* [Reporting road traffic incidents media resource]. https://www.injurymatters.org.au/news/media/reporting-road-traffic-incidents/language/

Kennedy, H., & Hill, R. L. (2018). The feeling of numbers: Emotions in everyday engagements with data and their visualisation. *Sociology, 52*(4), 830–848. https://doi.org/10.1177/0038038516674675

Maiam nayri Wingara. (n.d.). *Indigenous data sovereignty*. https://www.maiamnayriwingara.org/

MinterEllison. (2026, July). *Now in effect: National Statement changes for researchers*. https://www.minterellison.com/insights/2026/07/now-in-effect-national-statement-changes-for-researchers (V2)

Schmitt, A. (2016, April 4). Associated Press cautions journalists that crashes aren't always accidents. *Streetsblog NYC*. https://nyc.streetsblog.org/2016/04/04/associated-press-cautions-journalists-that-crashes-arent-always-accidents (V2: reports the AP Stylebook post of 2 April 2016)

Swinburne University of Technology. (n.d.-a). *Human research requiring ethical review*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/human-research-requiring-ethical-review

Swinburne University of Technology. (n.d.-b). *Human research ethics FAQs*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/faqs

Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press. (V2: publisher page and contents only.)

Walter, M. (2016). Data politics and Indigenous representation in Australian statistics. In T. Kukutai & J. Taylor (Eds.), *Indigenous data sovereignty: Toward an agenda* (CAEPR Research Monograph No. 38, ch. 5). ANU Press. https://doi.org/10.22459/CAEPR38.11.2016.05

Walter, M. (2026, July). *Indigenous data sovereignty in Australia* [Web article]. Productivity Commission, Closing the Gap Information Repository. https://www.pc.gov.au/closing-the-gap-data/explain/perspectives

Wikimedia Commons. (n.d.-a). *Commons:Credit line*. https://commons.wikimedia.org/wiki/Commons:Credit_line/en

Wikimedia Commons. (n.d.-b). *Commons:Reusing content outside Wikimedia/licenses*. https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/licenses

World Health Organization. (2021, March 18). *Ageism is a global challenge: UN* [News release]. https://www.who.int/news/item/18-03-2021-ageism-is-a-global-challenge-un

Not cited because UNVERIFIED in `ETHICS_SOURCES.md`: BITRE pages (A1, A2), ARDD licence page (A3), OAIC guidance (C2), AIHW suppression note (C5), Ralph et al. (E4), National Road Safety Strategy 2021–30 (E8), "older people" style guidance (F3), AHRC guidance (G2), NHMRC National Statement wording (H1).
