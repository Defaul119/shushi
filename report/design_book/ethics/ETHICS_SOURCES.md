# ETHICS_SOURCES.md — verified source base for the Design Book ethics section

Project: "Beyond the Road Toll" (COS30045 A3). Access date for every entry: **2026-12-04**.

## How to read this file

- **Method.** Pages were opened with an automated page-fetch tool; web searches only located URLs. The tool returns an extract and clips quotes to about 125 characters, so every quote below is a short verbatim fragment as returned. Spot-check the 2-3 quotes you actually use by opening the page in a browser before they go into the report.
- **Status key.**
  - VERIFIED = page opened, quotes taken from it.
  - VERIFIED-2 = opened, but only a secondary or partial source (primary page blocked, or only part of the page was readable). The caveat is stated in the entry.
  - UNVERIFIED = could not be opened (timeout, HTTP 403/404). Anything we know about it came from a web-search excerpt only. Do not cite those from this file; open them by hand first.
- Network note: bitre.gov.au, infrastructure.gov.au, roadsafety.gov.au, nhmrc.gov.au and stylemanual.gov.au timed out on every attempt (the fetch tool gave "no data for 30s", and plain `curl` could not connect). data.gov.au, researchdata.edu.au, aiatsis.gov.au, oaic.gov.au, humanrights.gov.au, www.aihw.gov.au and dl.acm.org returned HTTP 403. web.archive.org is blocked by the tool. Retried several times, including after a delay.

## Summary table

| id | topic | source | status |
|---|---|---|---|
| A1 | Licences | BITRE hospitalised-injury page | UNVERIFIED |
| A2 | Licences | BITRE copyright / disclaimer page | UNVERIFIED |
| A3 | Licences | ARDD licence (data.gov.au) | UNVERIFIED |
| A4 | Licences | ABS copyright page (CC BY 4.0) | VERIFIED |
| A5 | Licences | Wikimedia Commons reuse + credit-line pages | VERIFIED |
| A6 | Licences | Creative Commons deeds CC BY 4.0, CC BY-SA 4.0 | VERIFIED |
| A7 | Licences | CC legal codes: BY 3.0 AU, BY 2.5, BY-SA 2.0 | VERIFIED |
| B1 | Indigenous data | CARE Principles (Carroll et al. 2020) | VERIFIED |
| B2 | Indigenous data | GIDA website | VERIFIED |
| B3 | Indigenous data | Maiam nayri Wingara (IDSov / IDGov definitions) | VERIFIED (principle list not obtained) |
| B4 | Indigenous data | Walter (2026), Productivity Commission, on MnW principles | VERIFIED |
| B5 | Indigenous data | AIATSIS Code of Ethics 2020 | VERIFIED-2 (CASRAI summary only) |
| B6 | Indigenous data | Walter (2016) "5D data" chapter | VERIFIED |
| B7 | Indigenous data | Fogarty et al. (2018) deficit discourse, Lowitja | VERIFIED |
| B8 | Indigenous data | AIHW (2013) Indigenous identification in hospital separations | VERIFIED |
| B9 | Indigenous data | National Agreement on Closing the Gap, Priority Reform Four | VERIFIED |
| C1 | Privacy | AIHW Act 1987 s29 | VERIFIED |
| C2 | Privacy | OAIC De-identification and the Privacy Act | UNVERIFIED |
| C3 | Privacy | ABS Five Safes framework | VERIFIED |
| C4 | Privacy | ABS "Treating aggregate data" (small-cell suppression) | VERIFIED |
| C5 | Privacy | AIHW suppression technical note | UNVERIFIED |
| D1 | Vis ethics | Tufte, Visual Display of Quantitative Information | VERIFIED-2 |
| D2 | Vis ethics | Cairo, How Charts Lie (2019) | VERIFIED (bibliographic only) |
| D3 | Vis ethics | D'Ignazio & Klein, Data Feminism (2020) | VERIFIED-2 |
| D4 | Vis ethics | Correll (2019) Ethical dimensions of visualization research | VERIFIED (arXiv version) |
| D5 | Vis ethics | Kennedy & Hill (2018) The feeling of numbers | VERIFIED |
| E1 | Road trauma | AP Stylebook "accident" guidance (via Streetsblog) | VERIFIED-2 |
| E2 | Road trauma | Injury Matters WA, media language guide | VERIFIED |
| E3 | Road trauma | Goddard et al. (2019) crash-reporting experiment (press release) | VERIFIED-2 |
| E4 | Road trauma | Ralph et al. (2019) Editorial patterns... (TRR) | UNVERIFIED |
| E5 | Road trauma | ACRS Appropriate language in road safety communication | VERIFIED (intro only) |
| E6 | Road trauma | Victorian Government, Safe System statement | VERIFIED |
| E7 | Road trauma | iRAP Road Safety Toolkit, Safe System | VERIFIED |
| E8 | Road trauma | National Road Safety Strategy 2021-30 | UNVERIFIED |
| F1 | Ageism | WHO/UN news release on ageism, 18 Mar 2021 | VERIFIED |
| F2 | Ageism | WHO Global report on ageism (publication page) | VERIFIED |
| F3 | Ageism | "older people" vs "elderly" language guidance (Style Manual, EveryAGE Counts) | UNVERIFIED |
| G1 | Accessibility | W3C WCAG 2.2 | VERIFIED |
| G2 | Accessibility | AHRC web-accessibility guidelines / advisory notes | UNVERIFIED |
| G3 | Accessibility | Disability Discrimination Act 1992 (Cth) | VERIFIED-2 |
| H1 | Test ethics | NHMRC National Statement (2023 / 2025) | UNVERIFIED (wording); edition status VERIFIED-2 |
| H2 | Test ethics | Swinburne human research ethics pages | VERIFIED |

Totals: 42 entries. 26 VERIFIED, 6 VERIFIED-2, 10 UNVERIFIED.

---

## A. Licences

### A1 BITRE hospitalised-injury publication page — UNVERIFIED
- Reference (intended): Bureau of Infrastructure and Transport Research Economics. (n.d.). *Hospitalised injury*. Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts. https://www.bitre.gov.au/publications/ongoing/hospitalised-injury
- Also tried: https://www.bitre.gov.au/node/973, https://catalogue.data.infrastructure.gov.au/dataset/hospitalised-injuries-from-road-crashes (HTTP 403), the data dictionary PDF (timeout).
- Result: timed out on 6+ attempts; `curl` could not connect. No quotes.
- Search-excerpt only (not opened, do not cite): a web search lists the page and three spreadsheets (national, state and territory, First Nations Peoples), the national one labelled "September 2023 [XLSX: 5.5 MB]". This agrees with SOURCES.md.
- supports: would document the licence of the data we publish; currently unsupported.

### A2 BITRE copyright / disclaimer — UNVERIFIED
- Reference (intended): BITRE. (n.d.). *Copyright and disclaimer*. https://www.bitre.gov.au/copyright (also tried bitre.gov.au/copyright, /about/copyright-disclaimer, infrastructure.gov.au/copyright; all timed out).
- No page opened. Search-excerpt only, not opened: front matter of BITRE's *Road Trauma Australia 2024* report (Sept 2025) reportedly says copyright is licensed under "Creative Commons BY Attribution 4.0 International Licence", while BITRE reports from about 2014-2021 reportedly use CC BY 3.0 Australia. Treat as a lead, not a source.
- supports: n/a until opened.

### A3 Australian Road Deaths Database licence — UNVERIFIED
- Reference (intended): Bureau of Infrastructure and Transport Research Economics. (n.d.). *Australian Road Deaths Database* [Data set]. data.gov.au. https://data.gov.au/data/dataset/australian-road-deaths-database
- Tried: data.gov.au dataset page, data.gov.au CKAN API, catalogue.data.infrastructure.gov.au, researchdata.edu.au (two records): all HTTP 403. BITRE ARDD page timed out.
- Search-excerpt only, not opened: the data.gov.au listing gives "Creative Commons Attribution 3.0 Australia", publisher BITRE, updated monthly. This matches the 2026-11-17 record in SOURCES.md, so it is consistent but still not verified by us.
- supports: n/a until opened.

### A4 ABS copyright statement — VERIFIED
- Reference: Australian Bureau of Statistics. (n.d.). *Website, privacy, copyright and disclaimer*. https://www.abs.gov.au/website-privacy-copyright-and-disclaimer (page shows no date)
- Quotes:
  - "All material presented on this website is provided under a Creative Commons Attribution 4.0 International licence."
  - "Material obtained from this website is to be attributed to this department."
- Exclusions listed (verbatim items): "the Commonwealth Coat of Arms", "the ABS logo", "unit record data (microdata)", "content supplied by third parties".
- The page points to separate "Attributing ABS material" and "How to cite ABS sources" pages. The latter (https://abs.gov.au/how-cite-abs-sources) says "The access date must be included, as ABS content is designed to change over time and is continuously updated." The attribution page itself gave no wording (fetch returned citation formatting only).
- Gap: the statement covers "this website". The ABS Data API host (data.api.abs.gov.au) that we pull ERP from is not named. Licence for the API was not checked.
- supports: our use of ABS population denominators is permitted with attribution; shows the project respects source licences (fairness to data providers).

### A5 Wikimedia Commons reuse requirements — VERIFIED
- References:
  - Wikimedia Commons. (n.d.). *Commons:Reusing content outside Wikimedia*. https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
  - Wikimedia Commons. (n.d.). *Commons:Credit line*. https://commons.wikimedia.org/wiki/Commons:Credit_line/en
  - Wikimedia Commons. (n.d.). *Commons:Reusing content outside Wikimedia/licenses*. https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/licenses
- Quotes:
  - Credit line page: "reusers must attribute the work by providing a credit line."
  - Credit must include "the name of the Original Author (or pseudonym, if applicable) if supplied" and "the title of the Work if supplied" (page cites CC BY 3.0 section 4(b)).
  - Licences page: "you must attribute the work to the author(s)"; "you must mention the license terms or a link to them"; "indicate if changes were made".
  - Licences page, CC BY-SA: "If you alter, transform, or build upon the work, you must make your version available under CC-BY-SA."
  - Reuse page (as extracted): derivative works "carry the same license" (ShareAlike).
- supports: each photo needs a credit line with author, title, licence and link; adaptations of BY-SA photos must stay BY-SA.

### A6 Creative Commons deeds (4.0) — VERIFIED
- References: Creative Commons. (n.d.). *Attribution 4.0 International (CC BY 4.0)*. https://creativecommons.org/licenses/by/4.0/ ; Creative Commons. (n.d.). *Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)*. https://creativecommons.org/licenses/by-sa/4.0/
- Quotes:
  - "You must give appropriate credit, provide a link to the license, and indicate if changes were made."
  - "You may do so in any reasonable manner, but not in any way that suggests the licensor endorses you or your use."
  - BY-SA: "you must distribute your contributions under the same license as the original."
- supports: attribution wording for ABS (CC BY 4.0), any CC BY 4.0 BITRE material, and the 4.0 photos (ch3 BY-SA 4.0; solutions-street BY 4.0).

### A7 Creative Commons legal codes for older versions — VERIFIED
- References: Creative Commons. (n.d.). *Attribution 3.0 Australia legal code*. https://creativecommons.org/licenses/by/3.0/au/legalcode ; *Attribution 2.5 Generic legal code*. https://creativecommons.org/licenses/by/2.5/legalcode ; *Attribution-ShareAlike 2.0 Generic legal code*. https://creativecommons.org/licenses/by-sa/2.0/legalcode
- Quotes:
  - BY 3.0 AU s4(b): "You must keep intact all copyright notices for the Work"; credit "the name or pseudonym (if provided) of the Original Author"; "the title of the Work (if provided)"; "You must take reasonable steps to clearly identify that changes were made to the Work."
  - BY 2.5 s4(b): "You must keep intact all copyright notices for the Work and provide, reasonable to the medium or means You are utilizing" (author name, title, URI where practical).
  - BY-SA 2.0 s4(c): "give the Original Author credit reasonable to the medium or means You are utilizing"; s4(b): "You may not offer or impose any terms on the Derivative Works that alter or restrict the terms of this License".
- Caution: the plain deed pages for BY 3.0 AU and BY 2.5 returned wording identical to the 4.0 deed, which is not credible for those versions. We rely on the legal-code pages only.
- supports: attribution for ARDD (3.0 AU) and for the 2.0/2.5 photos.

---

## B. Indigenous data ethics

### B1 CARE Principles — VERIFIED
- Reference: Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovell, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE Principles for Indigenous Data Governance. *Data Science Journal, 19*, Article 43. https://doi.org/10.5334/dsj-2020-043 (published 4 November 2020)
- URL opened: https://datascience.codata.org/articles/10.5334/dsj-2020-043
- Quotes:
  - "The CARE Principles are a guide for data producers, stewards, and publishers to affirm Indigenous rights…"
  - Ethics principle: "to minimize harm, maximize benefits, promote justice, and allow for future use"
- Not verified: the four CARE headings (Collective Benefit, Authority to Control, Responsibility, Ethics) as printed in the paper. The GIDA PDF one-pager was unreadable and gida-global.org/care returned 404. Names come from search excerpts only.
- supports: publishing First Nations rates should aim to minimise harm and maximise benefit to the communities described, not just to us.

### B2 Global Indigenous Data Alliance — VERIFIED (thin)
- Reference: Global Indigenous Data Alliance. (n.d.). *Home*. https://www.gida-global.org/
- Quotes: tagline "Promoting Indigenous Control of Indigenous Data"; aim "Advancing Indigenous Data Sovereignty and Governance". The page only links to the CARE Principles; it does not describe them.
- supports: shows who stewards CARE.

### B3 Maiam nayri Wingara definitions — VERIFIED (definitions only)
- Reference: Maiam nayri Wingara. (n.d.). *Indigenous Data Sovereignty*. https://www.maiamnayriwingara.org/ (page undated; cites Maiam nayri Wingara, 2018)
- Quotes:
  - IDSov: "The right of Indigenous Peoples to exercise ownership over Indigenous Data."
  - IDGov: "The right of Indigenous Peoples to autonomously decide what, how, and why Indigenous Data are collected, accessed, and used."
  - "It ensures that data on or about Indigenous Peoples reflects our priorities, values, cultures, worldviews, and diversity"
- Not obtained: the actual list of five MnW principles (the fetched page links to "MnW Principles" but does not list them; /key-principles returned 404). Do not list the five principles from this file.
- supports: our First Nations chapter uses data collected by others about Indigenous people; we should state that we do not hold governance of it and who does.

### B4 Walter (2026), Productivity Commission — VERIFIED
- Reference: Walter, M. (2026, July). *Indigenous data sovereignty in Australia* [Web article]. Productivity Commission, Closing the Gap Information Repository. https://www.pc.gov.au/closing-the-gap-data/explain/perspectives (search title: "Aboriginal and Torres Strait Islander perspectives on data")
- Quotes:
  - "These principles and definitions continue to guide Indigenous Data Sovereignty policy and processes, nationally."
  - IDSov: "the right of Indigenous people to exercise ownership over Indigenous data".
  - States five MnW Principles were endorsed at the 2018 summit.
- supports: confirms MnW is the national reference point (second source for B3).

### B5 AIATSIS Code of Ethics — VERIFIED-2
- Reference: Australian Institute of Aboriginal and Torres Strait Islander Studies. (2020). *AIATSIS Code of Ethics for Aboriginal and Torres Strait Islander Research*. AIATSIS. https://aiatsis.gov.au/research/ethical-research/code-ethics
- Primary pages (aiatsis.gov.au code-ethics, aiatsis-code-ethics, the Jan 2022 PDF, the guide PDF; humanrights.gov.au and apo.org.au copies): all HTTP 403.
- Opened instead: CASRAI, *AIATSIS Code of Ethics* guide (https://www.casrai.org/guides/aiatsis-code-of-ethics). It lists the four principles: "Indigenous self-determination", "Indigenous leadership", "Impact and value", "Sustainability and accountability", and says the Code was published by AIATSIS in October 2020.
- No direct quote from the Code itself. Re-check against the AIATSIS page in a browser before citing text from it.
- supports: research about First Nations peoples should be led by and benefit them; frames our limited, non-participatory use of public aggregate data.

### B6 Walter (2016) 5D data — VERIFIED
- Reference: Walter, M. (2016). Data politics and Indigenous representation in Australian statistics. In T. Kukutai & J. Taylor (Eds.), *Indigenous data sovereignty: Toward an agenda* (CAEPR Research Monograph No. 38, ch. 5). ANU Press. https://doi.org/10.22459/CAEPR38.11.2016.05 (page range not shown on the page fetched)
- URLs opened: https://press-files.anu.edu.au/downloads/press/n2140/html/ch05.xhtml ; https://press.anu.edu.au/publications/series/caepr/indigenous-data-sovereignty
- Quotes:
  - "I summarise these as the five 'Ds' of data on Indigenous people (5D data)" / "disparity, deprivation, disadvantage, dysfunction and difference"
  - "Attempting to move outside this trope of the statistical Indigene is to find yourself in a data desert."
- supports: a chart that only shows First Nations rates above non-Indigenous rates risks being 5D data; we must show context (rates, age, remoteness, identification limits) and avoid implying cause.

### B7 Fogarty et al. (2018) deficit discourse — VERIFIED
- Reference: Fogarty, W., Lovell, M., Langenberg, J., & Heron, M.-J. (2018). *Deficit discourse and strengths-based approaches: Changing the narrative of Aboriginal and Torres Strait Islander health and wellbeing*. Lowitja Institute. https://lowitja.org.au/resource/deficit-discourse-strengths-based/ (the Lowitja page spells the third author "Lagenberg"; "Langenberg" is the spelling in other search results, including ANU/AHRC listings; confirm on the PDF.)
- Quotes:
  - "There is evidence that deficit discourse has an impact on health itself — that it is a barrier to improving health outcomes."
  - "The most widely accepted approaches to achieving this come under the umbrella term 'strengths-based'"
- supports: framing of the First Nations chapter (headlines, titles, colours) can itself cause harm; use neutral titles and report causes and context.

### B8 AIHW (2013) Indigenous identification — VERIFIED (mirror host)
- Reference: Australian Institute of Health and Welfare. (2013). *Indigenous identification in hospital separations data: quality report* (Cat. no. IHW 90). AIHW. https://pp.aihw.gov.au/reports/indigenous-australians/indigenous-identification-in-hospital-separations (released 1 May 2013; ISBN 978-1-74249-420-3; 32 pp.)
- Opened on `pp.aihw.gov.au`, which appears to be an AIHW pre-production mirror; www.aihw.gov.au returned 403. Confirm the same text on the live site.
- Quotes:
  - "An estimated 88% of Indigenous patients were correctly identified in Australian public hospital admission records in 2011-12."
  - "64% (53-74%) in Tasmania, 58% (46-69%) in the Australian Capital Territory," (lowest jurisdictions); "77% (72-81%) in major cities to 99% (96-100%) in very remote areas."
  - "Correction factors are to be utilised to adjust total hospital separations data"
- Earlier report (bibliographic only, no quotes): AIHW. (2010). *Indigenous identification in hospital separations data: quality report* (Cat. no. HSE 85), released 19 February 2010. https://pp.aihw.gov.au/reports/hospitals/indigenous-identification-hospital-separations/formats
- Not verified: any newer AIHW identification-quality study (a search found none; AIHW pages cited the 2013 figure).
- supports: First Nations hospitalisation counts are under-counted, unevenly by state and remoteness, so differences between states and the gap must be presented with this caveat.

### B9 Closing the Gap, Priority Reform Four — VERIFIED
- Reference: Joint Council on Closing the Gap. (2020). *National Agreement on Closing the Gap*, Priority Reform Four: Shared access to data and information at a regional level (clauses 69-77). Closing the Gap. https://www.closingthegap.gov.au/national-agreement/national-agreement-closing-the-gap/6-priority-reform-areas/four (page shows no author or date; "Joint Council ... 2020" is from the Agreement's known publication and is UNVERIFIED on this page, so confirm before citing.)
- Quotes: clause 74 "By 2023, the Parties will establish data projects in up to six locations across Australia."; clause 77 "In 2025, the Parties to the Agreement will meet and consider progress on Priority Reform Four."
- The page does not state an outcome sentence or target separately.
- supports: public data on First Nations outcomes sits inside a national commitment to share data with communities; our site only uses already-public aggregates.

---

## C. Privacy and confidentiality

### C1 AIHW Act 1987 s29 — VERIFIED
- Reference: *Australian Institute of Health and Welfare Act 1987* (Cth) s 29. Compilation 27 November 2018 (the page stated this is the latest). https://www.legislation.gov.au/C2004A03450/2018-11-27/2018-11-27/text/original/epub/OEBPS/document_1/document_1.html
- Quotes: s29(1): "make a record of any of that information or divulge or communicate any of that information to any person" (prohibited except for the Act's purposes). s29(2)(d): "the publication does not identify the information subject."
- supports: the source publisher (AIHW) is legally barred from releasing information that identifies a person, so BITRE's hospitalised-injury aggregates published from AIHW data are not identifying.

### C2 OAIC de-identification guidance — UNVERIFIED
- Reference (intended): Office of the Australian Information Commissioner. (n.d.). *De-identification and the Privacy Act*. https://www.oaic.gov.au/agencies-and-organisations/guides/de-identification-and-the-privacy-act
- Tried three OAIC URLs and the De-identification Decision-Making Framework page: all HTTP 403.
- Search-excerpt only (not opened): the guide says appropriately de-identified information is not personal information and the re-identification risk must be "very low". Do not cite until opened.

### C3 ABS Five Safes — VERIFIED
- Reference: Australian Bureau of Statistics. (2021, November 8). *Five Safes framework*. https://abs.gov.au/about/data-services/data-confidentiality-guide/five-safes-framework (release date shown: 08/11/2021)
- Quotes: "The Five Safes framework takes a multi-dimensional approach to managing disclosure risk." Safe outputs: "Are the statistical results non-disclosive?" / "This is the final check on the information before it is made public"
- supports: the standard national framing: published aggregate outputs are the last check on disclosure.

### C4 ABS aggregate-data confidentiality (small cells) — VERIFIED
- Reference: Australian Bureau of Statistics. (2021, November 8). *Treating aggregate data*. https://www.abs.gov.au/about/data-services/data-confidentiality-guide/treating-aggregate-data
- Quotes: "Also called the threshold rule, this sets a particular value for the minimum number of unweighted contributors to a cell." and "suppresses counts with a small number of contributors (as per the frequency rule)"
- supports: suppressing small cells is standard disclosure control. We should say whether any suppressed or small cells exist in the BITRE files and not try to reconstruct them.

### C5 AIHW suppression note — UNVERIFIED
- Reference (intended): AIHW. (n.d.). *Suppression and non-published results* (ED care technical notes). https://www.aihw.gov.au/reports/primary-health-care/eds-lower-urgency-care-2017-18-to-2024-25/contents/technical-notes/suppression-and-non-published-results
- HTTP 403. Search excerpt only: numerators 1-4 suppressed in that report. That is a different report's rule; not evidence for the BITRE files.

---

## D. Visualisation ethics and graphical integrity

### D1 Tufte — VERIFIED-2
- Reference: Tufte, E. R. (2001). *The visual display of quantitative information* (2nd ed.). Graphics Press. (First published 1983.)
- Opened: https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/ (confirms 2nd ed. 2001, first published 1983, 197 pp.). Quote from that page's contents: "Detection of graphical deception: design variation vs. data variation. Sources of deception."
- Lie factor wording comes from a secondary course page, not the book: Anderson, C. (2017, April 22). *Edward Tufte's principles of graphical integrity* [Course blog post]. Temple University MIS5208. https://community.mis.temple.edu/mis5208sec001fall2019/2017/04/22/edward-tufte-s-principles-of-graphical-integrity/ : "The lie factor is calculated by dividing the size of the effect shown in the graphic by the size of the effect in the data." and "Graphics must not quote data out of context". Two other course PDFs were unreadable. Verify page numbers in the book before quoting.
- supports: bars start at zero, area/length proportional to value, labelled axes and annotations.

### D2 Cairo — VERIFIED (bibliographic only)
- Reference: Cairo, A. (2019). *How charts lie: Getting smarter about visual information*. W. W. Norton & Company.
- Opened: https://wwnorton.co.uk/books/9781324001560-how-charts-lie (UK listing shows 12 November 2019, ISBN 9781324001560; US hardcover is dated October 2019 in search results, not opened). Quote from the listing as returned: "Social media has made charts, infographics and diagrams ubiquitous—and easier to share than ever."
- The free introduction PDF (knightcenter.utexas.edu) returned 404, so no quote about misleading charts was obtained.
- supports: charts persuade; designers share responsibility for how they are read.

### D3 D'Ignazio & Klein — VERIFIED-2
- Reference: D'Ignazio, C., & Klein, L. F. (2020). *Data feminism*. MIT Press. (Open access.)
- Opened: MIT News, Dizikes, P. (2020, March 9). The elephant in the server room. https://news.mit.edu/2020/data-feminism-catherine-dignazio-0309 . Quote (D'Ignazio): "The data never speak for themselves."
- Not opened (HTTP 403): the book site and chapter pages. From search results only: chapter 6 is titled "The Numbers Don't Speak for Themselves" under the principle "Consider Context". DOI 10.7551/mitpress/11805.001.0001 appears in a DOAB search record; unverified.
- supports: every chart needs context (who counted, what is missing, who is excluded).

### D4 Correll — VERIFIED (arXiv)
- Reference: Correll, M. (2019). Ethical dimensions of visualization research. In *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*. ACM. https://doi.org/10.1145/3290605.3300418 (arXiv:1811.07271, submitted 18 Nov 2018, v2 19 Dec 2018)
- Opened: https://arxiv.org/abs/1811.07271 . The ACM page returned 403. Semantic Scholar's record (also opened) lists the same DOI but gives 2018, which is the arXiv date; CHI 2019 is the proceedings year. The CHI paper number was not verified, so it is omitted.
- Quotes: "Visualizations have a potentially enormous influence on how data are used to make decisions." and "a set of additional moral obligations that we have as designers, builders, and researchers of visualizations."
- supports: designers of visualisations carry moral obligations beyond being accurate.

### D5 Kennedy & Hill — VERIFIED (note: about emotion, not trust)
- Reference: Kennedy, H., & Hill, R. L. (2018). The feeling of numbers: Emotions in everyday engagements with data and their visualisation. *Sociology, 52*(4), 830-848. https://doi.org/10.1177/0038038516674675
- Opened: https://eprints.whiterose.ac.uk/id/eprint/106567/
- Quotes: "This paper highlights the role that emotions play in engagements with data and their visualisation." and "it is not only numbers but also the feeling of numbers that is important."
- The trust paper (Kennedy et al., 2016, First Monday) was not opened.
- supports: viewers react emotionally to numbers about injury and death; design and language should anticipate that.

---

## E. Road-trauma reporting

### E1 AP Stylebook "accident" guidance — VERIFIED-2
- Reference: Schmitt, A. (2016, April 4). Associated Press cautions journalists that crashes aren't always accidents. *Streetsblog NYC*. https://nyc.streetsblog.org/2016/04/04/associated-press-cautions-journalists-that-crashes-arent-always-accidents (reports the AP Stylebook post of 2 April 2016; the AP Stylebook itself was not opened)
- Quotes: "When negligence is claimed or proven, avoid accident, which can be read as exonerating the person responsible." and "crash, collision or other terms"
- Narrow rule: it is conditional on negligence. A search summary says the current AP entry treats "accident" and "crash" as both acceptable (NPR public editor, 2023); that was not opened.
- supports: we use "crash"; do not overclaim that "accident" is banned.

### E2 Injury Matters WA media language guide — VERIFIED
- Reference: Injury Matters. (n.d.). *Language* [Reporting road traffic incidents media resource]. https://www.injurymatters.org.au/news/media/reporting-road-traffic-incidents/language/ (undated; footer 2026)
- Quotes: lists "Accident" as incorrect, with the reason "Implies the incident happened spontaneously, without reason or human intervention." Also "Avoid sensationalising the crash event by using language which glamorises any behaviours" and "Avoid using language that negatively generalises the persons' behaviour to a whole subgroup of people."
- supports: say "crash"; no glamorising; do not generalise to whole groups (older pedestrians, cyclists, First Nations people).

### E3 Goddard et al. (2019) experiment — VERIFIED-2 (press release)
- Reference: Goddard, T., Ralph, K. M., Thigpen, C. G., & Iacobucci, E. (2019). Does news coverage of traffic crashes affect perceived blame and preferred solutions? Evidence from an experiment. *Transportation Research Interdisciplinary Perspectives, 3*, Article 100073. https://doi.org/10.1016/j.trip.2019.100073 (DOI confirmed on the press release; volume and article number are from my own recall and the DOI string, so check).
- Opened: Texas A&M University press release via EurekAlert, 28 Jan 2020, https://www.eurekalert.org/news-releases/718364 ; also ScienceDaily, 31 Jan 2020.
- Quotes: "shifting from pedestrian- to driver-focused language reduced victim-blaming" and "patterns in crash reporting influence readers' interpretation of what happened and who bears responsibility." Example rewording: "A car jumped the curb" became "A driver drove over the curb."
- supports: sentence framing changes who readers blame; our captions should not put the pedestrian or cyclist as grammatical subject of blame.

### E4 Ralph et al. (2019) Editorial patterns — UNVERIFIED
- Reference (from search result and PDF metadata only): Ralph, K., Iacobucci, E., Thigpen, C. G., & Goddard, T. (2019). Editorial patterns in bicyclist and pedestrian crash reporting. *Transportation Research Record, 2673*(2), 663-671. https://doi.org/10.1177/0361198119825637
- The PDF downloaded but its text was not extractable; SAGE returned 403. Only the DOI and publisher (SAGE) were confirmed from the file metadata. No quotes. Use E3 for the framing evidence unless this is opened by hand.

### E5 ACRS language guide — VERIFIED (intro only)
- Reference: Australasian College of Road Safety. (n.d.). *Appropriate language in road safety communication*. https://acrs.org.au/using-appropriate-language-in-road-safety-communication/ (undated; footer 2026; full guide is a PDF that was unreadable)
- Quote (page intro): "to highlight the preventable nature of crashes and the seriousness of road trauma."
- supports: Australian road-safety body endorses language that treats crashes as preventable.

### E6 Victorian Government Safe System — VERIFIED
- Reference: Department of Transport and Planning. (2025, January 8). *Our road safety goals*. Road Safety Action Plan 2, State Government of Victoria. https://www.vic.gov.au/road-safety-action-plan-2/our-road-safety-goals
- Quotes: "The Safe System recognises that people will make mistakes and may have road crashes" and "crashes should not result in death or serious injury."
- supports: blame sits with system design, not individual road users.

### E7 iRAP Road Safety Toolkit — VERIFIED
- Reference: International Road Assessment Programme. (n.d.). *Road safety toolkit: Safe System*. https://toolkit.irap.org/?p=255
- Quote: "Mistakes, errors of judgment and poor decisions are intrinsic to humans." The page adds that the road system should be designed and run to accommodate this (paraphrase).
- supports: same as E6; non-Australian-government corroboration.

### E8 National Road Safety Strategy 2021-30 — UNVERIFIED
- Reference (intended): Infrastructure and Transport Ministers. (2021). *National Road Safety Strategy 2021-30*. https://www.roadsafety.gov.au/sites/default/files/documents/National-Road-Safety-Strategy-2021-30.pdf (also https://roadsafety.gov.au/nrss and the infrastructure.gov.au launch release)
- Timed out on 6 attempts. Search-excerpt only: targets of at least 50% fewer deaths and 30% fewer serious injuries by 2030; Safe System kept as the approach. The exact wording on human error was not seen. Use E6 for the Safe System point.

---

## F. Ageism and respectful language

### F1 WHO/UN news release — VERIFIED
- Reference: World Health Organization. (2021, March 18). *Ageism is a global challenge: UN* [News release]. https://www.who.int/news/item/18-03-2021-ageism-is-a-global-challenge-un
- Quotes: "Ageism arises when age is used to categorize and divide people in ways that lead to harm, disadvantage, and injustice." and "Among older people, ageism is associated with poorer physical and mental health"
- supports: do not describe older pedestrians as a "problem group"; show older people as people exposed to unsafe roads.

### F2 WHO Global report on ageism — VERIFIED
- Reference: World Health Organization. (2021). *Global report on ageism*. WHO. https://www.who.int/publications/i/item/9789240016866 (18 March 2021; with UN DESA, UNFPA, OHCHR)
- Quote: the report "brings together the best available evidence on the nature and magnitude of ageism, its determinants and its impact." The page gives no wording rules.

### F3 "older people" vs "elderly" guidance — UNVERIFIED
- Intended sources: Australian Government Style Manual, Age diversity (https://www.stylemanual.gov.au/node/54; timed out three times); EveryAGE Counts language guide (not located on its own site); WA Department of Communities, *Embracing age diversity* (page opened but its PDF was unreadable; page only says it shows how "words, phrases, and images can better portray older people and combat ageism").
- Search-excerpt only: Style Manual says "The term 'older people' is acceptable. Don't use the term 'old people'. It is disrespectful." EveryAGE Counts recommends "older person", "older adult" or "older Australian" over "the elderly". None of these were opened by us, so we have no verified source that says "avoid elderly". The WA guide is verified to exist (Department of Communities, published 3 Oct 2024, updated 8 Oct 2024).

---

## G. Accessibility as fairness

### G1 WCAG 2.2 — VERIFIED
- Reference: Campbell, A., Adams, C., Bradley Montgomery, R., Cooper, M., & Kirkpatrick, A. (Eds.). (2024). *Web Content Accessibility Guidelines (WCAG) 2.2* (W3C Recommendation 12 December 2024). World Wide Web Consortium. https://www.w3.org/TR/WCAG22/
- Quotes: WCAG 2.2 "covers a wide range of recommendations for making web content more accessible." Following the guidelines "will make content more accessible to a wider range of people with disabilities." Four principles named: perceivable, operable, understandable, robust.
- Date note: the live page shows "W3C Recommendation 12 December 2024". Your brief says 2023 (the 2.2 first-issue year); cite what the page shows or check the "Previous version" link. UNVERIFIED which date is the first publication.
- supports: contrast, keyboard use, alt text, text alternatives for charts are fairness requirements, not extras.

### G2 AHRC web-accessibility guidance — UNVERIFIED
- Intended: Australian Human Rights Commission. (2025). *Guidelines on equal access to digital goods and services*; and AHRC. (2014). *World Wide Web access: Disability Discrimination Act advisory notes* (ver. 4.1). Four AHRC URLs: HTTP 403.
- Search-excerpt only: the 2025 Guidelines (issued under DDA s67(1)(k), not legally binding) replace the 2014 advisory notes. Do not cite until opened.

### G3 Disability Discrimination Act 1992 (Cth) — VERIFIED-2
- Reference: *Disability Discrimination Act 1992* (Cth). Federal Register of Legislation, compilation October 2026 (link shows 2026-10-08). https://www.legislation.gov.au/C2004A04426/latest/text
- Only the table of contents was readable: "24 Goods, services and facilities". The text of s24 was not seen, so no quote about web services. Do not claim the Act expressly covers websites without opening s24 (or the AHRC guideline in G2).

---

## H. Usability-test ethics

### H1 NHMRC National Statement — UNVERIFIED (wording)
- Intended: National Health and Medical Research Council. (2025). *National Statement on Ethical Conduct in Human Research 2025*. https://nhmrc.gov.au/sites/default/files/documents/attachments/publications/National-Statement-on-Ethical-Conduct-Human-Research-2025.pdf ; NHMRC FAQ pages. nhmrc.gov.au timed out on every attempt (about 8). No definition of risk levels, consent or voluntariness could be quoted from the Statement.
- What we could confirm from other pages (VERIFIED-2):
  - Curtin University, *2025 National Statement* (https://www.curtin.edu.au/research/research-integrity-and-ethics/human-ethics/2025-national-statement/): the statement "took effect from 23 June 2026."
  - MinterEllison (2026, July), *Now in effect: National Statement changes for researchers* (https://www.minterellison.com/insights/2026/07/now-in-effect-national-statement-changes-for-researchers): "is in effect from 23 June 2026"; risk "exists on a spectrum and may arise from multiple sources"; review for anything "greater than 'low risk'".
- Important: the 2023 edition is no longer current. A search result shows the 2023 PDF labelled RESCINDED (historical use only). Another search excerpt says one NHMRC page gives 1 October 2025 as the start date; the pages we opened say 23 June 2026. Date conflict unresolved.
- Do not use the old "low risk / negligible risk" tiers as current. A search excerpt says the 2023 update moved toward a continuum ending at "minimal"; not verified from NHMRC.

### H2 Swinburne human research ethics — VERIFIED
- References:
  - Swinburne University of Technology. (n.d.). *Human research requiring ethical review*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/human-research-requiring-ethical-review (footer "© Swinburne 2026"; no page date)
  - Swinburne University of Technology. (n.d.). *Human research ethics FAQs*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/faqs
- Quotes (review page):
  - "Ethical review is required for all proposed human research activities undertaken in association with Swinburne."
  - "Swinburne's human research ethics committees cannot retrospectively grant ethics approval."
  - "Educational and training exercises that are being conducted at Swinburne do not usually require review."
  - Reason given: "taught units are not undertaking research activity." If the activity "does not involve vulnerable groups or controversial topics," then "you most likely won't require an ethics review."
  - QA/evaluation projects without private, sensitive or health data "may not require review."
- Quotes (FAQ, exemption conditions): "there are no research outcomes (such as dissertations/theses or mini theses, journal/conference papers) anticipated"; "the activity is solely for internal Swinburne purposes"; "any foreseeable impact on those being studied or observed will not be adverse"; "NS 5.1.17(d) does NOT include other publicly available information (e.g. on the internet)."; "Consent waivers are not eligible for exemption."
- Contact for advice: Research Ethics Co-ordinator (the page lists both resethics@swin.edu.au and resethics@swinburne.edu.au, so confirm which).
- Reading: the pages say classroom/training exercises "do not usually require review" and set conditions. They do not say a unit's usability test is exempt. Get written confirmation from the unit convenor or the Research Ethics office rather than asserting an exemption in the Design Book.

---

## Licence verdicts

These are our plain-language conclusions. Wording in "use" lines is our suggested text, not a quotation.

**ABS (population, ERP, First Nations estimates): CC BY 4.0 International. VERIFIED (A4).** The ABS says all material on its website is under CC BY 4.0 and "is to be attributed to this department". Exclusions: Coat of Arms, ABS logo, microdata, third-party content. Use: "Source: Australian Bureau of Statistics, [table title], [reference period], CC BY 4.0, accessed 4 December 2026. Rates calculated by the project team." Say we changed the data (we derive rates), as CC BY requires. Not checked: whether the licence also covers the data.api.abs.gov.au host.

**BITRE hospitalised-injury data: UNVERIFIED (A1, A2).** We could not open any BITRE page. SOURCES.md says a catalogue shows "No Licence Provided". A search excerpt suggests BITRE's 2024 publication is CC BY 4.0 and older ones CC BY 3.0 AU, but publications are not the same as spreadsheets. Until someone opens BITRE's copyright page in a browser: cite and attribute BITRE and AIHW (National Hospital Morbidity Database), publish only our derived aggregates, and do not offer the raw XLSX files for download from the site. Suggested credit: "Source: BITRE, Hospitalised injury (September 2023), from AIHW National Hospital Morbidity Database. Analysis by the project team."

**ARDD: CC BY 3.0 Australia per search listing and SOURCES.md; UNVERIFIED by us (A3).** If correct, attribution means: name the author (BITRE), the title, a link where practicable, keep copyright notices, and clearly say if we changed the data (A7, CC BY 3.0 AU s4(b)). Suggested credit: "Source: BITRE, Australian Road Deaths Database (ARDD), CC BY 3.0 AU, https://data.gov.au/data/dataset/australian-road-deaths-database, accessed [date]. Counts summarised by the project team."

**Wikimedia Commons photos: licence is per file. VERIFIED rules (A5-A7).** Each credit line needs author, title, licence name with link, and a link to the file page; indicate changes (e.g. "cropped"). CC BY-SA files (hero-street 2.0, ch3-pedestrian 4.0, ch4-lockdown 2.0): if we modify the image, the modified image must be offered under the same BY-SA licence. Whether the website as a whole counts as an adaptation was not verified; do not apply colour overlays or heavy edits to BY-SA photos without checking. CC BY files (ch1 2.0, ch2 2.5, solutions-street 4.0): attribution only. ch5-outback: "Public domain" per CREDITS.md; we did not open the file page, so confirm. We did not open any of the seven Commons file pages, so each photo's licence and author is unverified here.

**Gap in current CREDITS.md.** `website/img/photos/CREDITS.md` lists file title, link and licence, but no author names. The Commons credit-line page requires "the name of the Original Author (or pseudonym, if applicable) if supplied". Add author names from each file page, and a link to each licence, before submission.

## Things we could NOT verify

1. Any BITRE page (hospitalised-injury page, copyright and disclaimer, data dictionary, ARDD page, First Nations road deaths page). The site timed out on every try. This is the highest-priority gap: the licence for the main dataset is still unknown.
2. ARDD licence on data.gov.au and the catalogue mirror (HTTP 403).
3. OAIC de-identification guidance (HTTP 403, three URLs plus the framework).
4. AIHW small-cell suppression rule (HTTP 403); the AIHW 2017 secondary-use guidelines were not opened.
5. AIATSIS Code of Ethics primary text (HTTP 403); only a CASRAI summary was read.
6. The five Maiam nayri Wingara principles (list not on the pages we could open).
7. The four CARE headings as printed in the paper and the GIDA CARE page (404).
8. Ralph et al. (2019) TRR text, and the full AP Stylebook entry.
9. National Road Safety Strategy 2021-30 text (timeouts).
10. NHMRC National Statement wording on risk, consent and voluntariness; the effective-date conflict (23 June 2026 vs 1 October 2025 in one search excerpt).
11. Style Manual and EveryAGE Counts wording on "older people" vs "elderly".
12. AHRC web-accessibility guidelines and DDA s24 text.
13. Data Feminism chapter text (403); Tufte lie-factor wording is from a secondary page, not the book.
14. The Commons file pages for the seven photos (authors and licences), and ABS API licensing.
15. Whether a published website with a student usability test needs Swinburne ethics review. The pages give conditions, not a ruling on this case.
