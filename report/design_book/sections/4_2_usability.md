# T7 output: Section 4.2 Usability Evaluation

Appendices A to F are in `appendices_usability.md`. All results are placeholders because no session has been run.

---

# SECTION 4.2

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

We will run moderated think-aloud sessions (Nielsen, 1993). Participants say what they are looking at, thinking and expecting while they work through a set of tasks. The moderator does not teach, hint or answer questions about the site. We chose this method because the brief asks for a usability evaluation of the visualisation and because it shows why a participant fails, not only that they fail. Five users typically find most of the problems in an interface (Nielsen & Landauer, 1993), but that estimate describes an average project and a single homogeneous user group, so we plan for six.

- **Site and devices.** The deployed site at [[URL: Mercury]]. Four sessions on a laptop (browser window 1280px wide or more) and two on a phone at a viewport of about 375px (the participant's own phone or a team phone, with the width recorded).
- **Roles.** One team member moderates (reads the script, gives task cards, prompts neutrally). The other takes notes and times tasks on the observer log (Appendix D). The roles swap between sessions so that each of us moderates about half.
- **Length.** About 25 minutes, with a hard stop at 30: briefing and consent 3 minutes, think-aloud warm-up 2, tasks about 14, SUS 3, interview 3. Tasks not reached are recorded as "not reached".
- **Pilot.** One pilot session (P0) with a person outside the team and outside the unit. We check that the instructions, timing and recording sheet work, and fix the script. P0's data are excluded from the results unless the tasks and site were unchanged afterwards.
- **Task order.** Fixed, T1 to T10, in the order the chapters appear on the page. A fixed order is realistic (it matches how a reader scrolls) but it means earlier tasks may teach participants how the toggles work. We note this as a limitation.
- **What is recorded.** Observer notes and times only. We do not record faces or voices. With separate, explicit consent (Appendix B, optional box) we may capture the screen without audio, to check a time or a click path. If a participant declines, notes alone are enough.

#### 4.2.3 Participants

We will recruit six participants (P1 to P6) from classmates outside our unit, friends and family. Recruitment is by direct invitation, with no payment.

- **Include:** adults (18+) who travel on Australian roads as drivers, riders, walkers or passengers, read online news and are not data or design professionals. The group must include at least one person aged 55 or over, at least one who rarely reads charts, and a mix of ages and of regular modes of travel. Four use a laptop (P1 to P4), two a phone (P5 and P6).
- **Exclude:** people enrolled in COS30045 this semester, anyone who has seen the site before, and anyone under 18.
- **Identification.** Each participant is given a code (P1 to P6) at the start. We do not record names, email addresses, student IDs, photographs or exact ages. We record only an age band (18–34, 35–54, 55+), the device used, and one line on chart reading habits ("rarely", "sometimes", "often"). The consent form is kept apart from the notes and carries no code, so the two cannot be matched.

#### 4.2.4 Ethics and consent

Swinburne states that "ethical review is required for all proposed human research activities undertaken in association with Swinburne" and that "educational and training exercises that are being conducted at Swinburne do not usually require review" (Swinburne University of Technology, n.d.-a). Its FAQ lists conditions for exemption, including that "the activity is solely for internal Swinburne purposes" and that "any foreseeable impact on those being studied or observed will not be adverse", and it adds that "consent waivers are not eligible for exemption" (Swinburne University of Technology, n.d.-b). These pages do not rule on our test, and committees "cannot retrospectively grant ethics approval" (n.d.-a). We will therefore not start sessions until we have the answer. [[TEAM: confirm with tutor that the classroom usability test needs no ethics review]]

The current edition of the National Statement is the 2025 edition, which took effect on 23 June 2026 and replaces the 2023 edition (Curtin University, n.d.; MinterEllison, 2026). Under it, risk "exists on a spectrum and may arise from multiple sources", and review is directed at activity that is "greater than 'low risk'" (MinterEllison, 2026). We could not open the Statement itself, so we rely on those secondary sources and do not quote its consent or risk chapters. Our own assessment is that the sessions carry no more than low risk: the task is to read a public website, no personal or health information is collected, and sessions last about 25 minutes. [[TEAM: read the consent and risk sections of the 2025 National Statement directly, and confirm this assessment with the unit convenor]]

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
| T1 | "You have just opened the site. Using only the top of the page, roughly how many people were admitted to hospital after road crashes in 2021, and how does that compare with the number killed?" | Q1 | About 39,505 admitted against 1,130 killed on the roads (about 35 admissions for each death). Partial: gives one of the two numbers or says "many more admitted than killed". | Reading the hero figures; counts, not interaction |
| T2 | "Chapter 1 says injuries did not fall. Is that just because there are more people in Australia now? Use the chart to find out." | Q1 | No. Per 100,000 people the admission rate is about the same: 152.3 in 2011 and 153.8 in 2021 (index about 101). | Ch1 Counts / Per 100,000 toggle; tooltip on 2011 and 2021 |
| T3 | "You will see grey shaded bands behind the line chart. What are they telling you, and should that change how you read the lines?" | Q1 and caveats | Victoria (2012) and New South Wales (2017) changed how hospital stays were counted (emergency-only stays dropped out), so numbers across those years are not strictly comparable. Partial: says "a change in counting" without naming why. | Reading chart bands and source line |
| T4 | "Find cyclists aged 75 and over. By how much did their hospital admissions change between the early and late 2010s, and how does that change if you take population growth into account?" | Q2 | +142% in admissions (2011–13 average to 2019–21 average); +92% per person. Partial: one of the two figures. | Ch2 Road user and Age group selects (or a heatmap cell); Counts / Per person toggle; linked line panel |
| T5 | "Which type of road user is hurt most badly compared with how often they are admitted? Then tell me: does this chart count everyone who died in a crash?" | Q3 and caveats | Pedestrians: 7.3% of admissions but 26.4% of deaths in hospital (2011–19). No: it counts only people admitted who died in hospital, not those who died at the scene. Partial: first part correct only. | Ch3 Chart A reading; headline and panel subtitle |
| T6 | "Now look at how long people stay in hospital. For pedestrians aged 75 and over, about how many days is the average stay, and how does it compare with all road users that age?" | Q3 | About 19 days (19.2) against about 11 days (11.1). Partial: right direction without numbers. | Ch3 "Days in hospital" switch; Chart B tooltip; both panels change window to 2016–21 |
| T7 | "In Chapter 4, look at cyclists only. How many cyclists were admitted in June 2020, compared with June 2019, and was June 2020 unusual?" | Q4 | 682 in June 2020 against 453 in June 2019; above the 2015–19 range (427 to 510). Partial: numbers right, range not mentioned. | Ch4 road-user control (buttons or select), month select or chart tooltip; linked Chart B |
| T8 | "Chapter 5 compares First Nations people with everyone else. Per 100,000 people, how did each group's rate change between 2011 and 2021?" | Q5 | First Nations 144.8 to 225.7; non-Indigenous 148.6 to 148.8. Partial: direction right, numbers not given. | Ch5 Chart A (rate view is the default); tooltip on 2011 and 2021 |
| T9 | "Imagine you doubt that rise is real, and think it could be better recording or a bigger population. Find where the site tests that, and tell me what it concludes." | Q5 and trust | Behind the Data page, Check 04: after population and recording checks, 57–76% of the rise remains. Partial: reaches the page but not Check 04, or states the figure without the conditions. | Main navigation to Behind the Data; section tracker; reading a headline and chart |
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

[[TODO: fill all cells after the sessions; do not estimate any value]]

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

(Add rows as needed, ordered by priority score.)

**Findings.** [[USABILITY RESULT: one paragraph of 100–150 words: which tasks succeeded and failed, whether the linked panels, per-100,000 toggle and Chapter 3 switch were found and understood, whether caveats were noticed, laptop against phone, interview themes on trust and on anything blaming or upsetting, and which problems were fixed]]

#### 4.2.9 Limitations

- **Small sample.** Six participants can reveal frequent problems but cannot estimate how common any problem is in the population, and the SUS mean has a wide interval. We report counts, not percentages or significance tests.
- **Proxies for the public.** Friends, family and classmates are easier to reach than a random sample of Australian readers. They may be more tolerant, more digitally confident or more willing to please. Only two sessions use a phone, so phone findings are weaker.
- **Moderator effects.** We designed the site and know the answers. Tone, pauses and prompts can steer participants, and thinking aloud can slow people down and change how they read. Task cards that name a chapter also point participants toward the right place, which a real reader would not have.
- **Task order.** The fixed order lets participants learn the toggles early.
- **Single round.** We test once, so we cannot show that the fixes work. Known gaps already recorded elsewhere (no data table beside each chart; the unaudited screen-reader experience) are not tested here.
- **Coverage.** The tasks sample the main interactions but not every control, and the Solutions page is not tested.

---

# REFERENCES CITED

Bangor, A., Kortum, P., & Miller, J. (2009). Determining what individual SUS scores mean: Adding an adjective rating scale. *Journal of Usability Studies, 4*(3), 114–123.

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Curtin University. (n.d.). *2025 National Statement*. https://www.curtin.edu.au/research/research-integrity-and-ethics/human-ethics/2025-national-statement/

MinterEllison. (2026, July). *Now in effect: National Statement changes for researchers*. https://www.minterellison.com/insights/2026/07/now-in-effect-national-statement-changes-for-researchers

Nielsen, J. (1993). *Usability engineering*. Academic Press.

Nielsen, J. (1994). Heuristic evaluation. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 25–62). John Wiley & Sons.

Nielsen, J., & Landauer, T. K. (1993). A mathematical model of the finding of usability problems. In *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems* (pp. 206–213). ACM.

Sauro, J. (2011). *A practical guide to the System Usability Scale: Background, benchmarks and best practices*. Measuring Usability LLC.

Swinburne University of Technology. (n.d.-a). *Human research requiring ethical review*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/human-research-requiring-ethical-review

Swinburne University of Technology. (n.d.-b). *Human research ethics FAQs*. https://www.swinburne.edu.au/research/ethics-integrity/human-research/faqs

*Notes for the team.* (1) Sauro (2011) is a standard published source for the 68 benchmark but was not in ETHICS_SOURCES and has not been opened; verify before submission. (2) The Design Book's existing Section 4.2 cites Bangor et al. as 2008; the adjective scale is the 2009 paper, so correct the reference list. (3) The NHMRC Statement itself could not be opened (ETHICS_SOURCES H1), so it is not cited; Curtin and MinterEllison are the VERIFIED-2 sources for the 2025 edition.
