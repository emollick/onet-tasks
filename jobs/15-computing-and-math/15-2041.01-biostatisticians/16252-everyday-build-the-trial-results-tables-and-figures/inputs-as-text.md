# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCM-DFU-204\_TF\_shells\_v1.2.docx

[Open the file](inputs/SCM-DFU-204_TF_shells_v1.2.docx) · Word document, 43 KB

**Study SCM-DFU-204: Corvale collagen matrix plus standard of care versus standard of care alone in diabetic foot ulcers**

| **Version** | **Date**      | **Change**                                                                                                        |
|-------------|---------------|-------------------------------------------------------------------------------------------------------------------|
| 1.0         | 9 March 2026  | First draft                                                                                                       |
| 1.1         | 14 April 2026 | Week 4 response added to Table 3. Subgroup figure dropped                                                         |
| 1.2         | 6 May 2026    | Number at each visit added below Figure 2. Approved for use: T. Moore (Biostatistics), W. Kelly (Medical Affairs) |

#### 1. Conventions for all outputs

- Column order: Corvale + SoC, SoC alone, then Total where the shell has it. Show N in every column header.

- Title carries the output number, the content and the analysis set. Each output has a source line naming the dataset(s) and the database lock date (24 April 2026).

- Counts and percentages: n (x.x). Percentages to one decimal, using the column N unless the shell says otherwise. A zero count is shown as 0 with no percentage.

- Continuous variables: mean and median to one more decimal than collected, SD to one more decimal than the mean, quartiles as the median, minimum and maximum as collected. Ulcer area and ankle-brachial index are the exception: two decimals throughout, SD included. Show the number missing where there are any. Round half up. Quartiles use the SAS default definition (PCTLDEF=5).

- Confidence intervals are 95% and two-sided. p-values to three decimals; below 0.001 as \<0.001.

- Category labels in sentence case, not as coded in the data. List only categories that occur. Spell out every abbreviation in the footnotes of the output that uses it. "SoC" always means standard of care; write "System Organ Class" in full.

- Summary data only. No subject numbers and no results by site.

#### 2. Analysis sets

- Intent-to-treat (ITT): all randomized subjects, by planned treatment (TRT01P).

- Safety: all subjects who received study treatment, by treatment actually received (TRT01A).

#### 3. Statistical methods

- Proportions: Wilson score interval for each arm. Difference between arms (Corvale + SoC minus SoC alone): Newcombe hybrid score interval, no continuity correction, unstratified.

- Comparison of proportions: Cochran-Mantel-Haenszel test stratified by randomization stratum (baseline ulcer area \<=3 cm², \>3 cm²), no continuity correction.

- Time to closure: Kaplan-Meier. Median with 95% interval from the log-log transformation (Brookmeyer-Crowley); NE where not estimable. Unstratified log-rank test.

- Subjects with no ulcer assessment at a visit count as not having met a response endpoint at that visit. By-visit summaries of ulcer area use observed records as flagged (ANL01FL = Y); nothing further is imputed.

##### Table 1. Subject disposition

Analysis set: ITT. Source: ADSL.

[TABLE]

\[a\] Shown here by planned treatment. Tables 4 and 5 use treatment actually received, so their column totals differ. State in this footnote how many subjects were treated differently from plan.

##### Table 2. Demographics and baseline characteristics

Analysis set: ITT. Source: ADSL.

[TABLE]

No p-values for baseline comparisons. Runs to more than one page: repeat the column header and keep each variable together.

##### Table 3. Ulcer healing

Analysis set: ITT. Source: ADSL, ADWA.

[TABLE]

Footnotes: define confirmed closure; name the interval and test methods; say how subjects without an assessment were counted. Stratum results are descriptive, with no p-value.

##### Table 4. Overview of treatment-emergent adverse events

Analysis set: Safety. Source: ADAE, ADSL.

[TABLE]

\[a\] Investigator assessment of possibly related, probably related or related. \[b\] Each subject counted once, at the highest severity reported. Treatment-emergent events only (TRTEMFL = Y); define in a footnote. n = subjects with at least one event.

##### Table 5. Treatment-emergent adverse events by System Organ Class and Preferred Term

Analysis set: Safety. Source: ADAE, ADSL.

[TABLE]

All Preferred Terms are listed. Subjects counted once per System Organ Class and once per Preferred Term. Sort System Organ Classes by descending Total, and Preferred Terms by descending Total within class; ties alphabetical. MedDRA version 27.0. Repeat the column header on each page.

##### Figure 1. Time to confirmed complete closure

Analysis set: ITT. Source: ADTTE.

- Cumulative percentage of subjects with confirmed closure (1 minus Kaplan-Meier), one step curve per arm, rising from 0.

- Horizontal axis: weeks since randomization, 0 to 12, ticks every 2 weeks. Vertical axis: 0 to 100%.

- Mark censored subjects on the curves.

- Number at risk below the plot, aligned with the ticks at Weeks 0, 2, 4, 6, 8, 10 and 12. At risk = time on or after that day.

- On the figure: median time to closure with 95% CI for each arm, in days, and the log-rank p-value.

##### Figure 2. Percent change in ulcer area from baseline by visit

Analysis set: ITT. Source: ADWA.

- Median with bars from Q1 to Q3 for each arm at each visit, Week 1 to Week 12, joined by lines that start from 0 at baseline. Offset the arms so the bars do not overprint.

- Vertical axis: percent change from baseline, so healing runs downward to -100% (closed). Mark 0 and -100 clearly.

- Number of subjects with data in each arm at each visit below the plot.

- Footnote: closed ulcers stay in the summary at -100% for the remaining visits.

Both figures: the two arms must be told apart without color. Use the same color, line style and marker for each arm in both.

## SCM-DFU-204\_protocol\_synopsis.pdf

[Open the file](inputs/SCM-DFU-204_protocol_synopsis.pdf) · PDF, 45 KB

```
SCM-DFU-204 Protocol v3.0, Synopsis
Confidential. Page 1
Protocol Synopsis
Protocol
SCM-DFU-204, version 3.0 (amendment 2), 18 November 2024
Title
A randomized, open-label, controlled, multicenter study of Corvale collagen matrix plus
standard of care versus standard of care alone in the treatment of diabetic foot ulcers
Sponsor
Swan Creek Medical Products, Toledo, OH
Type of study
Post-market, interventional, two-arm parallel group
Sites
9 outpatient wound and podiatry clinics in Ohio, Michigan and Indiana
Coordinating
investigator
Alejandra Hicks, DPM
Primary objective
To compare the proportion of subjects with confirmed complete closure of the index
ulcer by Week 12.
Secondary objectives
To compare time to confirmed complete closure, the proportion of subjects with ulcer
area reduced by at least 50% at Week 4, and change in ulcer area over 12 weeks. To
describe safety.
Population
Adults with type 1 or type 2 diabetes and one index ulcer of the foot, Wagner grade 1 or
2. Ulcer area 1.0 to 12.0 cm² after debridement. Ulcer present 4 to 52 weeks.
Ankle-brachial index 0.70 or above. HbA1c 12.0% or below. No active infection or
untreated osteomyelitis at screening.
Randomization
1:1, central, permuted blocks, stratified by baseline ulcer area (≤3 cm², >3 cm²). Day 0
is the day of randomization and of first study treatment.
Treatment
Corvale + SoC: Corvale matrix applied weekly to the debrided ulcer until closure or
Week 12, with standard of care.
SoC alone: weekly debridement as needed, moist wound dressing and offloading until
closure or Week 12.
Visits
Weekly, Week 1 to Week 12, within 3 days of the scheduled day. The Week 12 visit may
be up to 3 days early but not late (latest Day 84). Subjects first seen closed at Week 11
or 12 return at Week 14 for confirmation.
Assessment of area
Digital planimetry from standardized photographs, read centrally by a reader unaware of
treatment.
Confirmed complete
closure
100% epithelialization with no drainage and no need for a dressing, seen at a study visit
by Week 12 and still present at a visit about 2 weeks later. The closure date is the first of
the two visits. After confirmation, remaining weekly visits are not held.
Adverse events
Collected from consent to 30 days after last study treatment. Treatment-emergent:
starting on or after first study treatment and up to 30 days after the last. Coded in
MedDRA 27.0. Relationship and severity by the investigator.
Analysis sets
Intent-to-treat: all randomized subjects, by planned treatment. Safety: all subjects who
received study treatment, by treatment received.
Sample size
148 subjects (74 per arm planned) give about 80% power to detect 58% versus 35%
closure at two-sided alpha 0.05, allowing for about 5% loss.
Study dates
First subject randomized March 2024. Last subject expected to be randomized by the
end of 2025.
```

## adae.csv

[Open the file](inputs/adae.csv) · CSV table, 42 KB

| STUDYID | USUBJID | AESEQ | TRT01A | SAFFL | AESOC | AEDECOD | AESTDTC | AEENDTC | ASTDY | AESEV | AESER | AEREL | AEDISFL | AEOUT | TRTEMFL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SCM-DFU-204 | SCM-DFU-204-01-003 | 1 | SoC alone | Y | Skin and subcutaneous tissue disorders | Blister | 2024-05-11 | 2024-06-09 | 65 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | 1 | Corvale + SoC | Y | Infections and infestations | Diabetic foot infection | 2024-08-23 |   | 2 | MILD | N | NOT RELATED | N | NOT RECOVERED/NOT RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | 2 | Corvale + SoC | Y | General disorders and administration site conditions | Application site pain | 2024-10-31 | 2024-11-11 | 71 | MODERATE | N | PROBABLY RELATED | Y | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-007 | 1 | Corvale + SoC | Y | Infections and infestations | Urinary tract infection | 2024-10-08 | 2024-10-21 | 15 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-007 | 2 | Corvale + SoC | Y | Injury, poisoning and procedural complications | Wound complication | 2024-11-11 | 2024-11-29 | 49 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-007 | 3 | Corvale + SoC | Y | Infections and infestations | Diabetic foot infection | 2024-11-14 |   | 52 | MILD | N | NOT RELATED | N | NOT RECOVERED/NOT RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-007 | 4 | Corvale + SoC | Y | Skin and subcutaneous tissue disorders | Skin maceration | 2024-11-20 | 2024-11-27 | 58 | MILD | N | POSSIBLY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-008 | 1 | SoC alone | Y | Vascular disorders | Hypertension | 2024-11-06 | 2024-11-14 | 44 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-008 | 2 | SoC alone | Y | Infections and infestations | COVID-19 | 2024-11-11 | 2024-11-22 | 49 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-008 | 3 | SoC alone | Y | Infections and infestations | Diabetic foot infection | 2024-12-06 | 2024-12-09 | 74 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-009 | 1 | SoC alone | Y | General disorders and administration site conditions | Oedema peripheral | 2024-11-25 | 2024-12-20 | 4 | MILD | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-009 | 2 | SoC alone | Y | Injury, poisoning and procedural complications | Skin laceration | 2025-01-05 | 2025-02-01 | 45 | MILD | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-009 | 3 | SoC alone | Y | Infections and infestations | Diabetic foot infection | 2025-01-19 | 2025-01-25 | 59 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-010 | 1 | SoC alone | Y | Metabolism and nutrition disorders | Hypoglycaemia | 2025-02-14 | 2025-02-23 | 65 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-010 | 2 | SoC alone | Y | Infections and infestations | Upper respiratory tract infection | 2025-02-18 | 2025-03-13 | 69 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 1 | Corvale + SoC | Y | Musculoskeletal and connective tissue disorders | Arthralgia | 2025-03-07 | 2025-03-15 | 24 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 2 | Corvale + SoC | Y | Injury, poisoning and procedural complications | Skin laceration | 2025-03-11 | 2025-04-06 | 28 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 3 | Corvale + SoC | Y | Skin and subcutaneous tissue disorders | Dermatitis contact | 2025-03-16 | 2025-04-11 | 33 | MILD | N | POSSIBLY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 4 | Corvale + SoC | Y | Metabolism and nutrition disorders | Hyperglycaemia | 2025-03-17 | 2025-03-21 | 34 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 5 | Corvale + SoC | Y | Metabolism and nutrition disorders | Hypoglycaemia | 2025-04-07 | 2025-04-16 | 55 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 6 | Corvale + SoC | Y | Infections and infestations | Cellulitis | 2025-04-09 | 2025-04-28 | 57 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 7 | Corvale + SoC | Y | Musculoskeletal and connective tissue disorders | Back pain | 2025-04-10 | 2025-05-06 | 58 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 8 | Corvale + SoC | Y | General disorders and administration site conditions | Application site pain | 2025-04-15 | 2025-05-02 | 63 | MILD | N | RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 9 | Corvale + SoC | Y | General disorders and administration site conditions | Oedema peripheral | 2025-04-24 | 2025-05-21 | 72 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 10 | Corvale + SoC | Y | Musculoskeletal and connective tissue disorders | Back pain | 2025-04-26 | 2025-05-12 | 74 | MODERATE | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-012 | 1 | SoC alone | Y | Infections and infestations | Cellulitis | 2025-03-14 | 2025-03-23 | 15 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-012 | 2 | SoC alone | Y | General disorders and administration site conditions | Fatigue | 2025-04-21 | 2025-05-20 | 53 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-012 | 3 | SoC alone | Y | Musculoskeletal and connective tissue disorders | Pain in extremity | 2025-04-28 | 2025-05-27 | 60 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-013 | 1 | Corvale + SoC | Y | General disorders and administration site conditions | Application site pain | 2025-04-06 | 2025-04-09 | 5 | MODERATE | N | POSSIBLY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-014 | 1 | Corvale + SoC | Y | Injury, poisoning and procedural complications | Fall | 2025-04-06 | 2025-04-25 | -5 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | N |
| SCM-DFU-204 | SCM-DFU-204-01-014 | 2 | Corvale + SoC | Y | Gastrointestinal disorders | Nausea | 2025-06-16 | 2025-06-30 | 66 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-014 | 3 | Corvale + SoC | Y | Infections and infestations | Diabetic foot infection | 2025-06-20 | 2025-06-29 | 70 | MILD | N | POSSIBLY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 1 | Corvale + SoC | Y | Skin and subcutaneous tissue disorders | Blister | 2025-07-10 | 2025-07-24 | 27 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 2 | Corvale + SoC | Y | Skin and subcutaneous tissue disorders | Dermatitis contact | 2025-07-13 |   | 30 | MILD | N | NOT RELATED | N | NOT RECOVERED/NOT RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 3 | Corvale + SoC | Y | Musculoskeletal and connective tissue disorders | Pain in extremity | 2025-07-30 | 2025-08-15 | 47 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 4 | Corvale + SoC | Y | Musculoskeletal and connective tissue disorders | Back pain | 2025-08-04 | 2025-08-18 | 52 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 5 | Corvale + SoC | Y | Infections and infestations | Cellulitis | 2025-08-16 | 2025-09-14 | 64 | SEVERE | Y | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-017 | 1 | Corvale + SoC | Y | General disorders and administration site conditions | Oedema peripheral | 2025-11-23 | 2025-12-16 | 32 | SEVERE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-017 | 2 | Corvale + SoC | Y | General disorders and administration site conditions | Oedema peripheral | 2025-12-04 | 2025-12-30 | 43 | MODERATE | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-018 | 1 | SoC alone | Y | Infections and infestations | Osteomyelitis | 2026-01-10 | 2026-03-04 | 57 | MODERATE | Y | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-019 | 1 | Corvale + SoC | Y | General disorders and administration site conditions | Pyrexia | 2026-01-11 | 2026-02-03 | 54 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-019 | 2 | Corvale + SoC | Y | General disorders and administration site conditions | Fatigue | 2026-01-16 | 2026-02-14 | 59 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-019 | 3 | Corvale + SoC | Y | General disorders and administration site conditions | Pyrexia | 2026-01-30 | 2026-02-04 | 73 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-019 | 4 | Corvale + SoC | Y | General disorders and administration site conditions | Fatigue | 2026-01-30 | 2026-02-25 | 73 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-01-021 | 1 | Corvale + SoC | Y | Skin and subcutaneous tissue disorders | Pruritus | 2025-12-31 | 2026-01-22 | 29 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 1 | SoC alone | Y | Musculoskeletal and connective tissue disorders | Arthralgia | 2024-05-04 | 2024-05-20 | 12 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 2 | SoC alone | Y | General disorders and administration site conditions | Pyrexia | 2024-05-19 | 2024-06-06 | 27 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 3 | SoC alone | Y | Infections and infestations | Diabetic foot infection | 2024-05-20 | 2024-06-09 | 28 | MODERATE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 4 | SoC alone | Y | Respiratory, thoracic and mediastinal disorders | Dyspnoea | 2024-05-30 | 2024-06-14 | 38 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 5 | SoC alone | Y | Metabolism and nutrition disorders | Hypoglycaemia | 2024-06-01 | 2024-06-21 | 40 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 6 | SoC alone | Y | Metabolism and nutrition disorders | Hyperglycaemia | 2024-07-07 | 2024-07-15 | 76 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-003 | 1 | Corvale + SoC | Y | Infections and infestations | Osteomyelitis | 2024-04-23 | 2024-06-06 | 1 | MODERATE | Y | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-003 | 2 | Corvale + SoC | Y | Infections and infestations | Cellulitis | 2024-05-09 | 2024-05-31 | 17 | MILD | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-003 | 3 | Corvale + SoC | Y | General disorders and administration site conditions | Oedema peripheral | 2024-06-13 | 2024-07-10 | 52 | MODERATE | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-003 | 4 | Corvale + SoC | Y | Infections and infestations | Cellulitis | 2024-06-16 | 2024-07-08 | 55 | SEVERE | N | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-005 | 1 | Corvale + SoC | Y | Infections and infestations | Pneumonia | 2024-06-22 | 2024-07-18 | 29 | MODERATE | Y | NOT RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-005 | 2 | Corvale + SoC | Y | Nervous system disorders | Headache | 2024-08-13 |   | 81 | MILD | N | UNLIKELY RELATED | N | NOT RECOVERED/NOT RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-007 | 1 | SoC alone | Y | Infections and infestations | Cellulitis | 2024-08-02 | 2024-08-11 | 10 | MODERATE | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |
| SCM-DFU-204 | SCM-DFU-204-02-007 | 2 | SoC alone | Y | Infections and infestations | Cellulitis | 2024-10 | 2024-10-08 |   | MILD | N | UNLIKELY RELATED | N | RECOVERED/RESOLVED | Y |

… (195 more rows in the original file)

## adsl.csv

[Open the file](inputs/adsl.csv) · CSV table, 36 KB

| STUDYID | USUBJID | SUBJID | SITEID | TRT01P | TRT01PN | TRT01A | TRT01AN | RANDDT | TRTSDT | TRTEDT | ITTFL | SAFFL | STRAT1 | AGE | SEX |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SCM-DFU-204 | SCM-DFU-204-01-001 | 01-001 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-03-06 | 2024-03-06 | 2024-05-29 | Y | Y | &gt;3 cm2 | 62 | F |
| SCM-DFU-204 | SCM-DFU-204-01-002 | 01-002 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-03-06 | 2024-03-06 | 2024-05-28 | Y | Y | &gt;3 cm2 | 61 | M |
| SCM-DFU-204 | SCM-DFU-204-01-003 | 01-003 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-03-07 | 2024-03-07 | 2024-05-30 | Y | Y | &lt;=3 cm2 | 80 | M |
| SCM-DFU-204 | SCM-DFU-204-01-004 | 01-004 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-04-18 | 2024-04-18 | 2024-07-03 | Y | Y | &gt;3 cm2 | 56 | M |
| SCM-DFU-204 | SCM-DFU-204-01-005 | 01-005 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-08-21 | 2024-08-21 | 2024-10-31 | Y | Y | &gt;3 cm2 | 74 | M |
| SCM-DFU-204 | SCM-DFU-204-01-006 | 01-006 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-09-04 | 2024-09-04 | 2024-09-18 | Y | Y | &lt;=3 cm2 | 58 | M |
| SCM-DFU-204 | SCM-DFU-204-01-007 | 01-007 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-09-23 | 2024-09-23 | 2024-12-03 | Y | Y | &lt;=3 cm2 | 65 | M |
| SCM-DFU-204 | SCM-DFU-204-01-008 | 01-008 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-09-23 | 2024-09-23 | 2024-12-16 | Y | Y | &gt;3 cm2 | 52 | F |
| SCM-DFU-204 | SCM-DFU-204-01-009 | 01-009 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-11-21 | 2024-11-21 | 2025-02-12 | Y | Y | &gt;3 cm2 | 64 | F |
| SCM-DFU-204 | SCM-DFU-204-01-010 | 01-010 | 01 | SoC alone | 2 | SoC alone | 2 | 2024-12-11 | 2024-12-11 | 2025-03-04 | Y | Y | &gt;3 cm2 | 52 | M |
| SCM-DFU-204 | SCM-DFU-204-01-011 | 01-011 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-02-11 | 2025-02-11 | 2025-03-31 | Y | Y | &gt;3 cm2 | 49 | M |
| SCM-DFU-204 | SCM-DFU-204-01-012 | 01-012 | 01 | SoC alone | 2 | SoC alone | 2 | 2025-02-27 | 2025-02-27 | 2025-05-16 | Y | Y | &gt;3 cm2 | 61 | M |
| SCM-DFU-204 | SCM-DFU-204-01-013 | 01-013 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-04-01 | 2025-04-01 | 2025-05-27 | Y | Y | &gt;3 cm2 | 73 | M |
| SCM-DFU-204 | SCM-DFU-204-01-014 | 01-014 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-04-11 | 2025-04-11 | 2025-06-13 | Y | Y | &lt;=3 cm2 | 46 | M |
| SCM-DFU-204 | SCM-DFU-204-01-015 | 01-015 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-06-13 | 2025-06-13 | 2025-07-18 | Y | Y | &lt;=3 cm2 | 38 | M |
| SCM-DFU-204 | SCM-DFU-204-01-016 | 01-016 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-07-30 | 2025-07-30 | 2025-10-08 | Y | Y | &lt;=3 cm2 | 58 | M |
| SCM-DFU-204 | SCM-DFU-204-01-017 | 01-017 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-10-22 | 2025-10-22 | 2025-12-31 | Y | Y | &gt;3 cm2 | 64 | M |
| SCM-DFU-204 | SCM-DFU-204-01-018 | 01-018 | 01 | SoC alone | 2 | SoC alone | 2 | 2025-11-14 | 2025-11-14 | 2025-12-26 | Y | Y | &lt;=3 cm2 | 55 | F |
| SCM-DFU-204 | SCM-DFU-204-01-019 | 01-019 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-11-18 | 2025-11-18 | 2026-01-05 | Y | Y | &lt;=3 cm2 | 63 | M |
| SCM-DFU-204 | SCM-DFU-204-01-020 | 01-020 | 01 | SoC alone | 2 | SoC alone | 2 | 2025-11-26 | 2025-11-26 | 2025-12-31 | Y | Y | &gt;3 cm2 | 66 | M |
| SCM-DFU-204 | SCM-DFU-204-01-021 | 01-021 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-12-02 | 2025-12-02 | 2026-02-16 | Y | Y | &gt;3 cm2 | 78 | M |
| SCM-DFU-204 | SCM-DFU-204-01-022 | 01-022 | 01 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-12-04 | 2025-12-04 | 2026-02-25 | Y | Y | &gt;3 cm2 | 44 | M |
| SCM-DFU-204 | SCM-DFU-204-02-001 | 02-001 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-03-12 | 2024-03-12 | 2024-04-30 | Y | Y | &gt;3 cm2 | 61 | M |
| SCM-DFU-204 | SCM-DFU-204-02-002 | 02-002 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-04-22 | 2024-04-22 | 2024-07-15 | Y | Y | &gt;3 cm2 | 51 | M |
| SCM-DFU-204 | SCM-DFU-204-02-003 | 02-003 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-04-22 | 2024-04-22 | 2024-07-15 | Y | Y | &lt;=3 cm2 | 55 | M |
| SCM-DFU-204 | SCM-DFU-204-02-004 | 02-004 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-05-21 | 2024-05-21 | 2024-08-12 | Y | Y | &gt;3 cm2 | 61 | M |
| SCM-DFU-204 | SCM-DFU-204-02-005 | 02-005 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-05-24 | 2024-05-24 | 2024-08-16 | Y | Y | &gt;3 cm2 | 54 | M |
| SCM-DFU-204 | SCM-DFU-204-02-006 | 02-006 | 02 | SoC alone | 2 | Corvale + SoC | 1 | 2024-06-03 | 2024-06-03 | 2024-08-13 | Y | Y | &gt;3 cm2 | 63 | M |
| SCM-DFU-204 | SCM-DFU-204-02-007 | 02-007 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-07-23 | 2024-07-23 | 2024-10-14 | Y | Y | &gt;3 cm2 | 67 | M |
| SCM-DFU-204 | SCM-DFU-204-02-008 | 02-008 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-07-25 | 2024-07-25 | 2024-10-17 | Y | Y | &gt;3 cm2 | 51 | F |
| SCM-DFU-204 | SCM-DFU-204-02-009 | 02-009 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-07-30 | 2024-07-30 | 2024-10-22 | Y | Y | &lt;=3 cm2 | 49 | M |
| SCM-DFU-204 | SCM-DFU-204-02-010 | 02-010 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-08-19 | 2024-08-19 | 2024-11-11 | Y | Y | &gt;3 cm2 | 82 | F |
| SCM-DFU-204 | SCM-DFU-204-02-011 | 02-011 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-08-20 | 2024-08-20 | 2024-10-07 | Y | Y | &lt;=3 cm2 | 63 | M |
| SCM-DFU-204 | SCM-DFU-204-02-012 | 02-012 | 02 | Corvale + SoC | 1 |   |   | 2024-08-29 |   |   | Y | N | &gt;3 cm2 | 68 | M |
| SCM-DFU-204 | SCM-DFU-204-02-013 | 02-013 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-09-03 | 2024-09-03 | 2024-10-29 | Y | Y | &gt;3 cm2 | 48 | M |
| SCM-DFU-204 | SCM-DFU-204-02-014 | 02-014 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-09-11 | 2024-09-11 | 2024-12-04 | Y | Y | &lt;=3 cm2 | 52 | F |
| SCM-DFU-204 | SCM-DFU-204-02-015 | 02-015 | 02 | SoC alone | 2 | SoC alone | 2 | 2024-10-02 | 2024-10-02 | 2024-12-04 | Y | Y | &gt;3 cm2 | 55 | M |
| SCM-DFU-204 | SCM-DFU-204-02-016 | 02-016 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-03-13 | 2025-03-13 | 2025-05-14 | Y | Y | &gt;3 cm2 | 56 | M |
| SCM-DFU-204 | SCM-DFU-204-02-017 | 02-017 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-03-28 | 2025-03-28 | 2025-06-20 | Y | Y | &gt;3 cm2 | 51 | F |
| SCM-DFU-204 | SCM-DFU-204-02-018 | 02-018 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-04-08 | 2025-04-08 | 2025-07-01 | Y | Y | &gt;3 cm2 | 57 | M |
| SCM-DFU-204 | SCM-DFU-204-02-019 | 02-019 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-04-18 | 2025-04-18 | 2025-05-29 | Y | Y | &lt;=3 cm2 | 74 | F |
| SCM-DFU-204 | SCM-DFU-204-02-020 | 02-020 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-06-10 | 2025-06-10 | 2025-06-23 | Y | Y | &lt;=3 cm2 | 38 | M |
| SCM-DFU-204 | SCM-DFU-204-02-021 | 02-021 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-07-01 | 2025-07-01 | 2025-09-23 | Y | Y | &lt;=3 cm2 | 65 | M |
| SCM-DFU-204 | SCM-DFU-204-02-022 | 02-022 | 02 | SoC alone | 2 |   |   | 2025-07-24 |   |   | Y | N | &lt;=3 cm2 | 77 | M |
| SCM-DFU-204 | SCM-DFU-204-02-023 | 02-023 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-09-12 | 2025-09-12 | 2025-11-26 | Y | Y | &gt;3 cm2 | 66 | M |
| SCM-DFU-204 | SCM-DFU-204-02-024 | 02-024 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-10-08 | 2025-10-08 | 2025-12-23 | Y | Y | &lt;=3 cm2 | 45 | M |
| SCM-DFU-204 | SCM-DFU-204-02-025 | 02-025 | 02 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-10-20 | 2025-10-20 | 2025-12-22 | Y | Y | &lt;=3 cm2 | 64 | M |
| SCM-DFU-204 | SCM-DFU-204-02-026 | 02-026 | 02 | SoC alone | 2 | SoC alone | 2 | 2025-11-14 | 2025-11-14 | 2025-12-04 | Y | Y | &gt;3 cm2 | 65 | M |
| SCM-DFU-204 | SCM-DFU-204-03-001 | 03-001 | 03 | SoC alone | 2 | SoC alone | 2 | 2024-03-04 | 2024-03-04 | 2024-04-16 | Y | Y | &lt;=3 cm2 | 59 | F |
| SCM-DFU-204 | SCM-DFU-204-03-002 | 03-002 | 03 | SoC alone | 2 | SoC alone | 2 | 2024-05-14 | 2024-05-14 | 2024-07-31 | Y | Y | &gt;3 cm2 | 65 | F |
| SCM-DFU-204 | SCM-DFU-204-03-003 | 03-003 | 03 | SoC alone | 2 | SoC alone | 2 | 2024-05-14 | 2024-05-14 | 2024-08-06 | Y | Y | &lt;=3 cm2 | 64 | F |
| SCM-DFU-204 | SCM-DFU-204-03-004 | 03-004 | 03 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2024-06-24 | 2024-06-24 | 2024-09-16 | Y | Y | &lt;=3 cm2 | 50 | M |
| SCM-DFU-204 | SCM-DFU-204-03-005 | 03-005 | 03 | SoC alone | 2 | SoC alone | 2 | 2024-09-26 | 2024-09-26 | 2024-12-19 | Y | Y | &gt;3 cm2 | 57 | F |
| SCM-DFU-204 | SCM-DFU-204-03-006 | 03-006 | 03 | SoC alone | 2 | SoC alone | 2 | 2025-01-02 | 2025-01-02 | 2025-02-20 | Y | Y | &lt;=3 cm2 | 53 | M |
| SCM-DFU-204 | SCM-DFU-204-03-007 | 03-007 | 03 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-01-10 | 2025-01-10 | 2025-02-21 | Y | Y | &lt;=3 cm2 | 57 | F |
| SCM-DFU-204 | SCM-DFU-204-03-008 | 03-008 | 03 | Corvale + SoC | 1 | Corvale + SoC | 1 | 2025-03-14 | 2025-03-14 | 2025-05-15 | Y | Y | &gt;3 cm2 | 59 | M |
| SCM-DFU-204 | SCM-DFU-204-03-009 | 03-009 | 03 | SoC alone | 2 | SoC alone | 2 | 2025-03-24 | 2025-03-24 | 2025-05-19 | Y | Y | &gt;3 cm2 | 74 | M |
| SCM-DFU-204 | SCM-DFU-204-03-010 | 03-010 | 03 | SoC alone | 2 | SoC alone | 2 | 2025-03-25 | 2025-03-25 | 2025-06-16 | Y | Y | &gt;3 cm2 | 55 | M |
| SCM-DFU-204 | SCM-DFU-204-03-011 | 03-011 | 03 | SoC alone | 2 | SoC alone | 2 | 2025-03-31 | 2025-03-31 | 2025-06-23 | Y | Y | &gt;3 cm2 | 63 | M |

… (89 more rows and more columns in the original file)

## adtte.csv

[Open the file](inputs/adtte.csv) · CSV table, 21 KB

| STUDYID | USUBJID | TRT01P | PARAMCD | PARAM | STARTDT | ADT | AVAL | CNSR | EVNTDESC |
|---|---|---|---|---|---|---|---|---|---|
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-03-06 | 2024-05-29 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-03-06 | 2024-05-29 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-03-07 | 2024-05-30 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-04-18 | 2024-07-03 | 76 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-08-21 | 2024-10-31 | 71 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-01-006 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-09-04 | 2024-09-18 | 14 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-01-007 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-09-23 | 2024-12-03 | 71 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-008 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-09-23 | 2024-12-16 | 84 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-009 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-11-21 | 2025-02-13 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-010 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-12-11 | 2025-03-05 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-011 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-02-11 | 2025-03-31 | 48 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-012 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-02-27 | 2025-05-16 | 78 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-013 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-04-01 | 2025-05-27 | 56 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-01-014 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-04-11 | 2025-06-13 | 63 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-015 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-06-13 | 2025-07-18 | 35 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-016 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-07-30 | 2025-10-08 | 70 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-017 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-10-22 | 2025-12-31 | 70 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-018 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-11-14 | 2025-12-26 | 42 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-019 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-11-18 | 2026-01-05 | 48 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-020 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-11-26 | 2025-12-31 | 35 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-01-021 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-12-02 | 2026-02-16 | 76 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-01-022 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-12-04 | 2026-02-26 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-001 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-03-12 | 2024-04-30 | 49 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-002 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-04-22 | 2024-07-15 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-003 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-04-22 | 2024-07-15 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-004 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-05-21 | 2024-08-13 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-005 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-05-24 | 2024-08-16 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-006 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-06-03 | 2024-08-13 | 71 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-007 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-07-23 | 2024-10-14 | 83 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-008 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-07-25 | 2024-10-17 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-009 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-07-30 | 2024-10-22 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-010 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-08-19 | 2024-11-11 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-011 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-08-20 | 2024-10-07 | 48 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-012 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-08-29 | 2024-08-29 | 0 | 1 | No post-baseline assessment |
| SCM-DFU-204 | SCM-DFU-204-02-013 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-09-03 | 2024-10-29 | 56 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-014 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-09-11 | 2024-12-04 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-015 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-10-02 | 2024-12-04 | 63 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-02-016 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-03-13 | 2025-05-14 | 62 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-017 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-03-28 | 2025-06-20 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-018 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-04-08 | 2025-07-01 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-019 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-04-18 | 2025-05-29 | 41 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-020 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-06-10 | 2025-06-23 | 13 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-02-021 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-07-01 | 2025-09-23 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-022 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-07-24 | 2025-07-24 | 0 | 1 | No post-baseline assessment |
| SCM-DFU-204 | SCM-DFU-204-02-023 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-09-12 | 2025-11-26 | 75 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-024 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-10-08 | 2025-12-23 | 76 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-025 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-10-20 | 2025-12-22 | 63 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-02-026 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-11-14 | 2025-12-04 | 20 | 1 | Discontinued before closure |
| SCM-DFU-204 | SCM-DFU-204-03-001 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-03-04 | 2024-04-16 | 43 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-002 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-05-14 | 2024-07-31 | 78 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-003 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-05-14 | 2024-08-06 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-004 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2024-06-24 | 2024-09-16 | 84 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-005 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2024-09-26 | 2024-12-19 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-006 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-01-02 | 2025-02-20 | 49 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-007 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-01-10 | 2025-02-21 | 42 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-008 | Corvale + SoC | TTCLOS | Time to confirmed complete closure (days) | 2025-03-14 | 2025-05-15 | 62 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-009 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-03-24 | 2025-05-19 | 56 | 0 | Confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-010 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-03-25 | 2025-06-17 | 84 | 1 | Week 12 reached without confirmed closure |
| SCM-DFU-204 | SCM-DFU-204-03-011 | SoC alone | TTCLOS | Time to confirmed complete closure (days) | 2025-03-31 | 2025-06-23 | 84 | 1 | Week 12 reached without confirmed closure |

… (89 more rows in the original file)

## adwa.csv

[Open the file](inputs/adwa.csv) · CSV table, 186 KB

| STUDYID | USUBJID | TRT01P | AVISIT | AVISITN | ADT | ADY | PARAMCD | PARAM | AVAL | BASE | PCHG | DTYPE | ANL01FL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Baseline | 0 | 2024-03-06 | 0 | UAREA | Ulcer area (cm2) | 3.39 | 3.39 |   |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 1 | 1 | 2024-03-14 | 8 | UAREA | Ulcer area (cm2) | 2.76 | 3.39 | -18.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 2 | 2 | 2024-03-20 | 14 | UAREA | Ulcer area (cm2) | 2.32 | 3.39 | -31.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 3 | 3 | 2024-03-27 | 21 | UAREA | Ulcer area (cm2) | 2.41 | 3.39 | -28.9 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 4 | 4 | 2024-04-03 | 28 | UAREA | Ulcer area (cm2) | 2.02 | 3.39 | -40.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 5 | 5 | 2024-04-10 | 35 | UAREA | Ulcer area (cm2) | 1.61 | 3.39 | -52.5 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 6 | 6 | 2024-04-17 | 42 | UAREA | Ulcer area (cm2) | 1.49 | 3.39 | -56.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 7 | 7 | 2024-04-25 | 50 | UAREA | Ulcer area (cm2) | 1.07 | 3.39 | -68.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 8 | 8 | 2024-05-01 | 56 | UAREA | Ulcer area (cm2) | 0.89 | 3.39 | -73.7 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 9 | 9 | 2024-05-08 | 63 | UAREA | Ulcer area (cm2) | 0.74 | 3.39 | -78.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 10 | 10 | 2024-05-14 | 69 | UAREA | Ulcer area (cm2) | 0.50 | 3.39 | -85.3 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 11 | 11 | 2024-05-22 | 77 | UAREA | Ulcer area (cm2) | 0.32 | 3.39 | -90.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-001 | SoC alone | Week 12 | 12 | 2024-05-29 | 84 | UAREA | Ulcer area (cm2) | 0.35 | 3.39 | -89.7 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Baseline | 0 | 2024-03-06 | 0 | UAREA | Ulcer area (cm2) | 4.07 | 4.07 |   |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 1 | 1 | 2024-03-12 | 6 | UAREA | Ulcer area (cm2) | 4.13 | 4.07 | 1.5 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 2 | 2 | 2024-03-20 | 14 | UAREA | Ulcer area (cm2) | 5.15 | 4.07 | 26.5 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 3 | 3 | 2024-03-28 | 22 | UAREA | Ulcer area (cm2) | 3.68 | 4.07 | -9.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 4 | 4 | 2024-04-04 | 29 | UAREA | Ulcer area (cm2) | 4.29 | 4.07 | 5.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 5 | 5 | 2024-04-10 | 35 | UAREA | Ulcer area (cm2) | 3.16 | 4.07 | -22.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 6 | 6 | 2024-04-17 | 42 | UAREA | Ulcer area (cm2) | 4.37 | 4.07 | 7.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 7 | 7 | 2024-04-24 | 49 | UAREA | Ulcer area (cm2) | 3.23 | 4.07 | -20.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 8 | 8 | 2024-05-01 | 56 | UAREA | Ulcer area (cm2) | 3.66 | 4.07 | -10.1 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 9 | 9 | 2024-05-07 | 62 | UAREA | Ulcer area (cm2) | 3.72 | 4.07 | -8.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 10 | 10 | 2024-05-14 | 69 | UAREA | Ulcer area (cm2) | 3.08 | 4.07 | -24.3 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 11 | 11 | 2024-05-22 | 77 | UAREA | Ulcer area (cm2) | 3.32 | 4.07 | -18.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-002 | Corvale + SoC | Week 12 | 12 | 2024-05-28 | 83 | UAREA | Ulcer area (cm2) | 3.49 | 4.07 | -14.3 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Baseline | 0 | 2024-03-07 | 0 | UAREA | Ulcer area (cm2) | 1.23 | 1.23 |   |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 1 | 1 | 2024-03-15 | 8 | UAREA | Ulcer area (cm2) | 1.10 | 1.23 | -10.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 2 | 2 | 2024-03-22 | 15 | UAREA | Ulcer area (cm2) | 0.78 | 1.23 | -36.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 3 | 3 | 2024-03-27 | 20 | UAREA | Ulcer area (cm2) | 0.79 | 1.23 | -35.8 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 4 | 4 | 2024-04-04 | 28 | UAREA | Ulcer area (cm2) | 0.68 | 1.23 | -44.7 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 5 | 5 | 2024-04-11 | 35 | UAREA | Ulcer area (cm2) | 0.57 | 1.23 | -53.7 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 6 | 6 | 2024-04-18 | 42 | UAREA | Ulcer area (cm2) | 0.50 | 1.23 | -59.3 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 7 | 7 | 2024-04-25 | 49 | UAREA | Ulcer area (cm2) | 0.42 | 1.23 | -65.9 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 8 | 8 | 2024-05-02 | 56 | UAREA | Ulcer area (cm2) | 0.32 | 1.23 | -74.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 9 | 9 | 2024-05-09 | 63 | UAREA | Ulcer area (cm2) | 0.24 | 1.23 | -80.5 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 10 | 10 | 2024-05-17 | 71 | UAREA | Ulcer area (cm2) | 0.24 | 1.23 | -80.5 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 11 | 11 | 2024-05-23 | 77 | UAREA | Ulcer area (cm2) | 0.16 | 1.23 | -87.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-003 | SoC alone | Week 12 | 12 | 2024-05-30 | 84 | UAREA | Ulcer area (cm2) | 0.13 | 1.23 | -89.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Baseline | 0 | 2024-04-18 | 0 | UAREA | Ulcer area (cm2) | 4.06 | 4.06 |   |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 1 | 1 | 2024-04-25 | 7 | UAREA | Ulcer area (cm2) | 2.63 | 4.06 | -35.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 2 | 2 | 2024-05-02 | 14 | UAREA | Ulcer area (cm2) | 1.56 | 4.06 | -61.6 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 3 | 3 | 2024-05-09 | 21 | UAREA | Ulcer area (cm2) | 1.33 | 4.06 | -67.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 4 | 4 | 2024-05-15 | 27 | UAREA | Ulcer area (cm2) | 0.64 | 4.06 | -84.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 5 | 5 | 2024-05-23 | 35 | UAREA | Ulcer area (cm2) | 0.39 | 4.06 | -90.4 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 6 | 6 | 2024-05-30 | 42 | UAREA | Ulcer area (cm2) | 0.21 | 4.06 | -94.8 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 7 | 7 | 2024-06-06 | 49 | UAREA | Ulcer area (cm2) | 0.00 | 4.06 | -100.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 8 | 8 | 2024-06-13 | 56 | UAREA | Ulcer area (cm2) | 0.37 | 4.06 | -90.9 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 9 | 9 | 2024-06-20 | 63 | UAREA | Ulcer area (cm2) | 0.21 | 4.06 | -94.8 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 10 | 10 | 2024-06-27 | 70 | UAREA | Ulcer area (cm2) | 0.17 | 4.06 | -95.8 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 11 | 11 | 2024-07-03 | 76 | UAREA | Ulcer area (cm2) | 0.00 | 4.06 | -100.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 12 | 12 | 2024-07-11 | 84 | UAREA | Ulcer area (cm2) | 0.00 | 4.06 | -100.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-004 | Corvale + SoC | Week 14 (confirmation) | 14 | 2024-07-25 | 98 | UAREA | Ulcer area (cm2) | 0.00 | 4.06 | -100.0 |   |   |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Baseline | 0 | 2024-08-21 | 0 | UAREA | Ulcer area (cm2) | 3.07 | 3.07 |   |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Week 1 | 1 | 2024-08-28 | 7 | UAREA | Ulcer area (cm2) | 2.85 | 3.07 | -7.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Week 2 | 2 | 2024-09-04 | 14 | UAREA | Ulcer area (cm2) | 2.28 | 3.07 | -25.7 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Week 3 | 3 | 2024-09-11 | 21 | UAREA | Ulcer area (cm2) | 2.51 | 3.07 | -18.2 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Week 4 | 4 | 2024-09-18 | 28 | UAREA | Ulcer area (cm2) | 2.24 | 3.07 | -27.0 |   | Y |
| SCM-DFU-204 | SCM-DFU-204-01-005 | Corvale + SoC | Week 5 | 5 | 2024-09-26 | 36 | UAREA | Ulcer area (cm2) | 1.73 | 3.07 | -43.6 |   | Y |

… (1,699 more rows in the original file)

## data\_definitions.xlsx

[Open the file](inputs/data_definitions.xlsx) · Excel workbook, 12 KB

**Sheet: Datasets**

| SCM-DFU-204 analysis data definitions |   |   |   |
|---|---|---|---|
| Database lock 24 April 2026. Extract dated 5 May 2026. Data management: Sean Foster |   |   |   |
| Dataset | File | Description | Records |
| ADSL | adsl.csv | Subject-level analysis dataset, one record per randomized subject | 148 |
| ADWA | adwa.csv | Ulcer area by visit, one record per subject per visit | 1758 |
| ADTTE | adtte.csv | Time to confirmed complete closure, one record per randomized subject | 148 |
| ADAE | adae.csv | Adverse events, one record per reported event (MedDRA 27.0) | 254 |

**Sheet: ADSL**

| ADSL: Subject-level analysis dataset, one record per randomized subject |   |   |   |
|---|---|---|---|
| Variable | Label | Type | Codes and notes |
| STUDYID | Study identifier | Char |   |
| USUBJID | Unique subject identifier | Char | Study-site-subject. Merge key for all datasets |
| SUBJID | Subject number | Char |   |
| SITEID | Study site | Char | 01 to 09 |
| TRT01P | Planned treatment | Char | Corvale + SoC; SoC alone. As randomized |
| TRT01PN | Planned treatment (N) | Num | 1 = Corvale + SoC; 2 = SoC alone |
| TRT01A | Actual treatment | Char | As received at Day 0. Blank if never treated. Subject 02-006 was randomized to SoC alone and received Corvale throughout (protocol deviation log PD-011) |
| TRT01AN | Actual treatment (N) | Num | As TRT01PN |
| RANDDT | Date of randomization | Date | This is Day 0 |
| TRTSDT | Date of first study treatment | Date | Blank if never treated |
| TRTEDT | Date of last study treatment | Date | Date of first observed closure for closed ulcers |
| ITTFL | Intent-to-treat set flag | Char | Y/N |
| SAFFL | Safety set flag | Char | Y/N |
| STRAT1 | Randomization stratum: baseline ulcer area | Char | &lt;=3 cm2; &gt;3 cm2 |
| AGE | Age at consent (years) | Num |   |
| SEX | Sex | Char | M; F |
| RACE | Race | Char | CRF list: WHITE; BLACK OR AFRICAN AMERICAN; ASIAN; AMERICAN INDIAN OR ALASKA NATIVE; MULTIPLE |
| ETHNIC | Ethnicity | Char |   |
| BMIBL | Baseline body mass index (kg/m2) | Num |   |
| DIABTYPE | Diabetes type | Char |   |
| DIABDUR | Duration of diabetes (years) | Num | Whole years |
| HBA1CBL | Baseline HbA1c (%) | Num | Blank = sample not available |
| ABIBL | Baseline ankle-brachial index, study limb | Num | Blank = not recorded |
| SMOKSTAT | Smoking status | Char | NEVER; FORMER; CURRENT |
| ULCLOC | Location of index ulcer | Char |   |
| ULCAREA | Baseline ulcer area (cm2) | Num | Digital planimetry, central reader |
| ULCDURWK | Duration of index ulcer at screening (weeks) | Num |   |
| OFFLOAD | Offloading device at Day 0 | Char |   |
| EOSSTT | End of study status | Char | COMPLETED = closed and confirmed, or Week 12 visit attended; DISCONTINUED |
| EOSDT | End of study date | Date |   |
| DCSREAS | Primary reason for discontinuation | Char | Blank if completed |
| CLOS12FL | Confirmed complete closure by Week 12 | Char | Primary endpoint. Y/N. N includes subjects who discontinued before closure |

**Sheet: ADWA**

| ADWA: Ulcer area by visit, one record per subject per visit |   |   |   |
|---|---|---|---|
| Variable | Label | Type | Codes and notes |
| STUDYID | Study identifier | Char |   |
| USUBJID | Unique subject identifier | Char |   |
| TRT01P | Planned treatment | Char |   |
| AVISIT | Analysis visit | Char | Baseline; Week 1 to Week 12; Unscheduled; Week 14 (confirmation) |
| AVISITN | Analysis visit (N) | Num | 0 to 12 and 14. Unscheduled visits = preceding visit + 0.1 |
| ADT | Assessment date | Date | Blank on derived records |
| ADY | Days from randomization | Num | ADT - RANDDT (baseline = Day 0) |
| PARAMCD | Parameter code | Char | UAREA |
| PARAM | Parameter | Char |   |
| AVAL | Ulcer area (cm2) | Num | 0 = fully epithelialized at that visit. Two subjects re-opened after a single zero; their later closures were confirmed |
| BASE | Baseline ulcer area (cm2) | Num |   |
| PCHG | Percent change from baseline | Num | 100 x (AVAL - BASE) / BASE. Negative = smaller ulcer |
| DTYPE | Derivation type | Char | CLOSED = visit not held because closure had already been confirmed; area set to 0 |
| ANL01FL | By-visit analysis record flag | Char | Y = use in by-visit summaries. Blank for unscheduled and Week 14 records |

**Sheet: ADTTE**

| ADTTE: Time to confirmed complete closure, one record per randomized subject |   |   |   |
|---|---|---|---|
| Variable | Label | Type | Codes and notes |
| STUDYID | Study identifier | Char |   |
| USUBJID | Unique subject identifier | Char |   |
| TRT01P | Planned treatment | Char |   |
| PARAMCD | Parameter code | Char | TTCLOS |
| PARAM | Parameter | Char |   |
| STARTDT | Time origin | Date | Same as RANDDT |
| ADT | Event or censoring date | Date | Event: first visit at which the later-confirmed closure was seen |
| AVAL | Time to event or censoring (days) | Num | ADT - STARTDT. Week 12 = Day 84 |
| CNSR | Censoring flag | Num | 0 = confirmed closure; 1 = censored |
| EVNTDESC | Event or censoring description | Char | Week 12 reached without closure: censored at Day 84. Discontinued: censored at last ulcer assessment. No post-baseline assessment: censored at Day 0 |

**Sheet: ADAE**

| ADAE: Adverse events, one record per reported event (MedDRA 27.0) |   |   |   |
|---|---|---|---|
| Variable | Label | Type | Codes and notes |
| STUDYID | Study identifier | Char |   |
| USUBJID | Unique subject identifier | Char |   |
| AESEQ | Event sequence within subject | Num |   |
| TRT01A | Actual treatment | Char |   |
| SAFFL | Safety set flag | Char |   |
| AESOC | MedDRA System Organ Class | Char |   |
| AEDECOD | MedDRA Preferred Term | Char |   |
| AESTDTC | Start date | Char | ISO 8601; partial dates kept as reported |
| AEENDTC | End date | Char | Blank if ongoing |
| ASTDY | Start day | Num | Days from randomization; blank for partial dates |
| AESEV | Severity | Char | MILD; MODERATE; SEVERE |
| AESER | Serious | Char | Y/N |
| AEREL | Relationship to study treatment | Char | NOT RELATED; UNLIKELY RELATED; POSSIBLY RELATED; PROBABLY RELATED; RELATED |
| AEDISFL | Led to study discontinuation | Char | Y/N. Deaths are not flagged here |
| AEOUT | Outcome | Char |   |
| TRTEMFL | Treatment-emergent flag | Char | Y = started on or after first study treatment and up to 30 days after the last. Partial dates were resolved by data management before flagging |
