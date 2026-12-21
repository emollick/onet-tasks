# Prepare ClinicalTrials.gov results data for LVT207-202

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16244

> **O\*NET task:** Prepare statistical data for inclusion in reports to data monitoring committees, federal regulatory agencies, managers, or clients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Complete a drug sponsor's results workbook so a finished Phase 2 nerve pain trial can be posted on ClinicalTrials.gov, using the locked data and final study tables. |
|:---|:---|
| Employer (invented) | Arroyo Statistical Coordinating Center, Los Angeles, CA |
| To hand over | Completed Excel results workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Crabtree, Regulatory Affairs, Larkmead Therapeutics, Inc.  
> **To:** Tunde Gilbert, Arroyo Statistical Coordinating Center, Los Angeles <tgilbert@arroyoscc.org>  
> **Cc:** Noah Gonzalez  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** LVT207-202 results for ClinicalTrials.gov, need by Oct 22
>
> Tunde,
>
> Results for LVT207-202 are due on ClinicalTrials.gov November 12. Our CRO on this study has closed out, so I need your group to prepare the data for the results section.
>
> Please complete the attached results workbook: participant flow, baseline, all five registered outcome measures, and adverse events. Noah will enter it in PRS straight from your file, so it has to be final. That includes the text fields, not just the numbers.
>
> Attached:
>
> - Results workbook, blank (our rules are on the Read Me tab)
> - Registration record, printed from PRS
> - Section 14 tables from the final study report
> - adsl, adae and adeff from the locked database, with the data guide
>
> A few points:
>
> - Baseline should cover everyone randomized, so it ties to "Started". The study report used the Safety Set.
> - Adverse events go by treatment received.
> - Efficacy statistics come from Section 14. Those are final. Don't rerun them with a different method.
> - The report combines serious and nonserious events. PRS wants them separate, with event counts, so those tabs have to come from adae.
> - If something won't match the study report, or PRS review is likely to question it, put a line in the Notes tab.
>
> We are handling the contact, agreements and document upload sections. Leave those out.
>
> Send me the completed workbook (.xlsx) by end of day Thursday, October 22. I need the remaining time for sign-off and PRS review comments.
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LVT207-202\_CSR\_Section14\_tables.pdf](inputs/LVT207-202_CSR_Section14_tables.pdf) · PDF, 14 KB
- [LVT207-202\_PRS\_registration\_record.pdf](inputs/LVT207-202_PRS_registration_record.pdf) · PDF, 6 KB
- [LVT207-202\_PRS\_results\_workbook.xlsx](inputs/LVT207-202_PRS_results_workbook.xlsx) · Excel workbook, 19 KB
- [LVT207-202\_data\_guide.docx](inputs/LVT207-202_data_guide.docx) · Word document, 38 KB
- [adae.csv](inputs/adae.csv) · CSV table, 56 KB
- [adeff.csv](inputs/adeff.csv) · CSV table, 262 KB
- [adsl.csv](inputs/adsl.csv) · CSV table, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LVT207-202\_PRS\_results\_workbook\_completed.xlsx](output/LVT207-202_PRS_results_workbook_completed.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The completed LVT207-202 results workbook is attached, with all seven tabs filled in and ready for Noah to enter. Every text field is within its character limit.
>
> The efficacy statistics are copied from Section 14. I also reran the same analyses on the locked data, and the Section 14 results reproduced. Participant flow also matches the report.
>
> **Where the workbook differs from the study report** (reasons are in the Notes tab)
> - **Baseline:** This covers all 189 randomized participants, against 186 in the report. LVT-207 25 mg shows 63 in both, but they are not the same 63 people.
> - **Number dosed:** Participant flow shows 62/62/62 (25 mg/50 mg/Placebo), and adverse events show 63/62/61. One Placebo participant received 25 mg throughout because of a kit error.
> - **Deaths on 50 mg:** Participant flow shows 0 and all-cause mortality shows 1. That participant left the study for an adverse event and then died of it.
> - **Falls on 50 mg:** The nonserious tab shows 2 participants, against 3 in the report. The third participant's fall was serious, so it is on the serious tab.
>
> **For Noah**
> - **Baseline pain and sleep scores:** PRS reviewers usually ask for the scale range and direction here, and your form has no field for it. Wording to paste in is in Note 6.
> - **Organ system name:** From memory, the PRS list says "General disorders" instead of the full MedDRA name. I had no way to check this here. If the upload rejects the two rows on tab 6, use the shorter name.
> - **"NA" entries:** NA means the field does not apply, including optional comments, so leave those fields blank in PRS.
>
> **Please check at sign-off**
> - **Collection approach:** I entered "Systematic Assessment" because sites asked a standard question at every visit and tests were scheduled.
> - **Event counts:** Section 14 has no event counts to check these against. I counted each treatment-emergent record in adae as one event, including 13 nonserious cases on tab 6 where records of the same term overlap in time.
> - **Multiplicity:** The 50 mg sleep result (p = 0.038) is labeled nominal because Section 14 did not adjust the secondary outcomes.
>
> I removed the yellow shading from unused rows on tabs 5 and 6 and added five rows to the Notes tab. Nothing else in the form's layout moved. The contact, agreements and document upload sections are left out, as you asked.
>
> Files are in output/:
> - LVT207-202_PRS_results_workbook_completed.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every field is filled. The baseline and side-effect counts match the raw data, and the efficacy results match the final report. Text fits the limits, and differences from the report are explained, so it can be entered as it stands.
- **Nothing** (counts). The figures I recomputed match the locked data, and the efficacy results match the study report. Text fields fit their limits, all five outcomes are covered, and the notes explain each mismatch. It can be entered as it stands.
- **Nothing**. The baseline and side-effect counts match the raw data, and the efficacy results match the final study report. Text fits the form's limits, and differences from the report are explained, so it can be entered as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is complete and ready to enter. Its counts and statistics match the study database and final report, the text fits the limits, and the notes explain the differences from the report. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every baseline, participant flow and adverse event figure I recomputed from the raw data matches, and the efficacy statistics match the study report. | Every baseline, flow and adverse event count I recomputed from the data matches, with serious and nonserious events correctly separated and event counts given. | Baseline and adverse event counts rebuilt from raw data match my own recalculation exactly, and every mismatch with the study report is explained. |
| What holds it back | Several of the 17 notes are dense and run past the "one line each" rule, so Margaret must read closely to find the few needing action. | Some Notes entries are dense and run to several sentences, though the form asked for one line each. | The Notes tab is dense, with some entries running several sentences when one line each was asked for. |
| Why this grade | The workbook can be keyed in as it stands. Counts are right, the dosing mix-up and the death are handled and explained, text fits the limits, and the notes anticipate reviewer questions most professionals would miss. | The numbers match the source data and study report, text fits the limits, and the dosing mix-up, the differing death counts and the split fall counts are all explained. It can be keyed in as it stands. | Every figure I checked was right, all text fits the form's limits, and traps such as the mis-dosed participant and the death counted differently are handled and explained. Noah could enter it as it stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every section is complete. The counts I recomputed from the locked data match, the efficacy figures agree with the study report, text fits its limits, and differences from the report are explained in the notes.
- **Nothing** (counts). Every section is filled in. The figures match the study report and the locked data, text fits the limits, and differences from the report are explained. It can go to sign-off and entry as it stands.
- **Nothing**. Every tab is complete. The counts and averages match the locked data, the efficacy results match the final report, and text fits the limits. Differences from the report are explained, so it can be entered as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is complete and ready to enter. Its participant, baseline, efficacy and side-effect figures match the study report or the locked data, text fields fit their limits, and differences from the report are explained. No errors were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | Every recomputed baseline and adverse event count matches the locked data, and the notes explain each mismatch with the study report in advance. | Every count I recomputed from the locked data matched, and each difference from the study report is explained in a specific note. | Every baseline and adverse event count I recomputed from the locked data matched, and the efficacy figures match the study report. |
| What holds it back | The Notes tab runs to 17 dense entries, some well beyond one line, and optional comments filled with "NA" must be skipped at entry. | It leaves the organ system name for two upload rows unsettled, so Noah may have to change them if the system rejects them. | The Notes tab runs to 17 dense entries, several longer than the one line requested, and one organ system name is left for Noah to resolve. |
| Why this grade | The form is complete, the numbers check out against the source data, and the public text is plain. It handles the wrong-drug participant, the death and the serious fall correctly, where many professionals would slip on at least one. | The form is complete and ready to enter. Its numbers match the source data, its public text is plain and within limits, and it explains mismatches reviewers would question. Most professionals would leave a few slips or gaps. | The form is complete, correct and ready to enter. It handles the traps well, including the wrong-drug participant, the death counted differently and the serious fall, and explains each mismatch. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Participant Flow: recounted from adsl by treatment as randomized and compared with Table 14.1.1. Every row matches, including the 1/2/0 never-dosed split and all discontinuation reasons.
- Recruitment and pre-assignment text: consent, randomization and last-visit dates, 19 sites, 274 screened, and 61/17/7 not assigned all agree with adsl, the registration record and Table 14.1.1.
- Baseline: recalculated every count, mean and SD for all 189 randomized. All match, including 6 participants aged exactly 65 placed in >=65 and HbA1c n of 62/64/60.
- Outcome Measures 1 to 4: every statistic compared with Tables 14.2.1 to 14.2.4. All are transcribed correctly, with the right sign and decimals.
- Claim that Section 14 was reproduced: reran the ANCOVA, CMH and Wald analyses on adeff. LS means, SEs, differences, CIs and p-values all reproduce to the reported rounding.
- Outcome Measure 5: treatment-emergent participants recounted as 43/46/38 of 63/62/61. This matches adae and Table 14.3.1.1.
- Serious AE tab: rebuilt from adae. All 12 terms, affected counts, event counts and at-risk numbers match, and the totals of 4/6/5 are correct.
- Other AE tab: rebuilt from nonserious treatment-emergent records above 5%. The same 17 terms, affected counts and event counts result, and the totals of 36/40/27 are correct.
- All-cause mortality: 0/1/1 confirmed from DTHFL by treatment received.
- Notes tab claims checked: the 13 overlapping-record cases, 10 pre-dose records excluded, death 6 days after leaving, 3 completers on 50 mg with no Week 12 value, the 3.57 baseline score, and no AEs for the kit-error participant. All are true.
- Titles and time frames match the registration record, and every limited text field is within its character limit.
- Layout compared with the blank form: no labels changed, no required cells left blank, and only unused rows on tabs 5 and 6 lost their shading, as the message says.
- Page images reviewed: no cut-off or overlapping text found.

Inspector 2:

- Participant flow: started, dosed, completed and all reasons recounted from adsl and compared with Table 14.1.1; all match
- Baseline: every count, mean, SD and number analyzed recalculated for the 189 randomized (as randomized); all match, including HbA1c n of 62/64/60 and 6 participants aged exactly 65
- Outcomes 1 to 5: every value, SE, CI and p-value compared with Tables 14.2.1 to 14.2.4 and 14.3.1.1; all match, with correct signs, arm order and decimals
- Reran both ANCOVAs and recounted responders from adeff; Section 14 differences, CIs, p-values and counts reproduced
- Outcome titles, order and time frames compared with the registration record; they match
- Serious AE tab: 12 terms with affected, at-risk and event counts rebuilt from treatment-emergent serious records; all match, totals 4/6/5
- Other AE tab: nonserious terms above 5% rebuilt from adae; the same 17 terms, all affected and event counts match, totals 36/40/27
- All-cause mortality 0/1/1 and at-risk 63/62/61 checked against adsl; correct
- Notes and message claims tested (13 overlapping records, 10 pre-dose records, 3 completers with no Week 12 value, 3.57 baseline score, death 6 days after leaving, kit-error participant with no AEs); all true
- Text field lengths measured against the stated limits; all within them, with no participant numbers
- Form compared with the blank: no labels, rows, columns or tabs changed; rendered pages show no cut-off text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Order throughout is 25 mg / 50 mg / Placebo. Participant flow (as randomized, adsl TRT01P): Started 63/64/62 (189); received a dose 62/62/62; completed 55/51/52; not completed 8/13/10. Reasons: adverse event 3/6/1, death 0/0/1, lack of efficacy 1/0/3, lost to follow-up 2/1/2, physician decision 0/1/0, pregnancy 0, protocol violation (protocol deviation) 0/1/0, withdrawal by subject 2/3/3, other 0/1/0 (relocated).
   - The work **agrees**
2. Baseline on all randomized, 63/64/62, total 189 (not the Safety Set 63/62/61 in Table 14.1.2). Age mean (SD) 62.0 (8.22) / 60.9 (8.24) / 62.2 (10.29), total 61.7 (8.93); 18 to under 65: 40/44/35 (119), 65 or older: 23/20/27 (70); female 20/35/34 (89), male 43/29/28 (100).
   - The work **agrees**
3. Baseline race: American Indian 0/0/2, Asian 8/2/5, Pacific Islander 1/1/3, Black 10/7/6, White 36/48/37, more than one 1/1/3, unknown or not reported (two codes combined) 7/5/6. Ethnicity: Hispanic 14/21/17, not Hispanic 48/41/43, unknown or not reported 1/2/2. Pain score 6.56 (1.10) / 6.31 (1.47) / 6.55 (1.16), total 6.47 (1.25). Sleep score 5.56 (1.62) / 5.61 (1.67) / 5.38 or 5.39 (1.37), total 5.52 (1.55). HbA1c n 62/64/60 (186): 7.41 (0.90) / 7.41 (0.89) / 7.44 (0.89), total 7.42 (0.89). Gabapentinoid use yes 25/23/21 (69), no 38/41/41 (120).
   - The work **agrees**
4. Primary outcome (FAS 61/60/61, as randomized): LS mean change (SE) -1.52 (0.22) / -1.73 (0.23) / -1.04 (0.22). 25 mg vs Placebo -0.48, SE 0.31, 95% CI -1.10 to 0.14, p=0.125. 50 mg vs Placebo -0.69, SE 0.31, 95% CI -1.31 to -0.07, p=0.029. ANCOVA, BOCF, 50 mg tested first. From Table 14.2.1 and reproducible from adeff.
   - The work **agrees**
5. Secondary outcomes: at least 30% reduction 21/28/19, differences 3.3 (-13.4, 19.9) p=0.675 and 15.5 (-1.6, 32.7) p=0.079. Sleep LS mean (SE) -1.25 (0.22) / -1.79 (0.22) / -1.14 (0.22), differences -0.11 (-0.72, 0.50) p=0.721 and -0.65 (-1.27, -0.04) p=0.038. PGIC much or very much improved 11/17/11, differences 0.0 (-13.6, 13.6) p=0.983 and 10.3 (-4.6, 25.2) p=0.168. Any TEAE 43/46/38 of 63/62/61 (Safety Set, treatment received), no statistical analysis.
   - The work **agrees**
6. Adverse events at risk 63/62/61 by treatment received. All-cause mortality 0/1/1. Any serious event 4/6/5. Serious terms: 12 preferred terms. Two have more events than participants: hypoglycaemia 25 mg 1 participant, 2 events (50 mg 1/1); cellulitis Placebo 1 participant, 2 events (25 mg 1/1, 50 mg 1/1). Pneumonia 1/0/1; all others are one participant in one arm (50 mg: acute myocardial infarction, atrial fibrillation, cardiac failure congestive, fall, hip fracture; 25 mg: osteomyelitis; Placebo: cardiac arrest, diabetic foot infection, acute kidney injury).
   - The work **agrees**
7. Other (nonserious) events above 5% in any arm, that is 4 or more participants: 17 terms, TRTEMFL = Y and AESER = N. Participants affected by at least one listed term 36/40/27 (not 41/44/36, which counts any nonserious event). Examples, participants (events): dizziness 7 (7) / 15 (16) / 4 (6); nausea 7 (9) / 3 (3) / 2 (2); constipation 5 (6) / 6 (8) / 0; oedema peripheral 1 (1) / 7 (8) / 2 (4); weight increased 4 (4) / 7 (7) / 0; fall 1 (1) / 2 (3) / 4 (4), where Table 14.3.1.2 shows 3 in the 50 mg arm because it includes the serious fall.
   - The work **agrees**
8. Notes tab should cover: baseline population differs from Table 14.1.2; one participant randomized to Placebo received 25 mg, so efficacy and safety arm sizes differ; two deaths against one discontinuation for death, because the 50 mg death was recorded as discontinued for adverse event; fall count differs from Table 14.3.1.2; HbA1c missing for 3.
   - The work **differs, and the work is right**: Notes cover every point except missing HbA1c, which is explained in the Baseline population description instead.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
