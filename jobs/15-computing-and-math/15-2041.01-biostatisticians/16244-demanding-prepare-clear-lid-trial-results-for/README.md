# Prepare CLEAR-LID trial results for ClinicalTrials.gov

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16244

> **O\*NET task:** Prepare statistical data for inclusion in reports to data monitoring committees, federal regulatory agencies, managers, or clients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The trial in this assignment, its registration number and its results are invented. They are not medical evidence.

| What was asked | Turn a completed eye-device trial's data, tables and documents into entry-ready results for the federal ClinicalTrials.gov registry, with a short note to regulatory affairs. |
|:---|:---|
| Employer (invented) | Cabrillo Ocular Devices, Inc., San Diego, CA |
| To hand over | Excel workbook with the results data and a Word note of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **13 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 13 minutes, 13 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Dubois <pdubois@cabrilloocular.com>  
> **To:** Shirley Reyes <sreyes@cabrilloocular.com>  
> **Cc:** Jesse Cooper <jcooper@cabrilloocular.com>  
> **Date:** Monday, January 12, 2026, 9:14 AM  
> **Subject:** CLEAR-LID results for ClinicalTrials.gov
>
> Hi Shirley,
>
> Happy Monday. Now that the COD-2203 tables are done, we need to post the CLEAR-LID results on ClinicalTrials.gov. Could you put together the data? Jesse does the typing in PRS, but he isn't a stats person and will key exactly what you give him, so it needs to be complete and final.
>
> Two things please:
>
> 1. **An Excel workbook (.xlsx)** with everything for the results section: participant flow, baseline characteristics, outcome measures (with the statistical analyses we ran) and adverse events. One tab per module, or more if that's easier. Include the wording as well as the numbers: group titles and descriptions, measure titles and descriptions, units, time frames, populations, footnotes.
> 2. **A short Word note to Jesse (.docx)**, two pages at most. Tell him how you got to the numbers, any calls you made along the way, and anything he needs to do on his end.
>
> A few house habits:
>
> - For continuous outcomes we post the arithmetic mean and SD by group. The model results go in the statistical analysis entry. Take those from Kyle's CSR tables as they are, no need to refit anything.
> - We use the 5% cutoff for the "other" adverse events table.
>
> Kyle pulled the Section 14 tables he had handy and a fresh extract from the locked database, with a definitions file. The protocol, SAP, site 07 note and a printout of the current record are in the folder too. If you need something the tables don't have, work it out from the data.
>
> You can skip the contacts, the agreements questions and the document uploads. Jesse has those.
>
> No big rush. The record has us due at the end of February, so if Jesse has it by the end of next week he'll have plenty of time to get it in.
>
> Thanks! Coffee's on me when this one's done.
>
> Patricia
>
> Patricia Dubois, PhD  
> Director, Biostatistics  
> Cabrillo Ocular Devices, Inc., San Diego

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COD-2203\_CSR\_Section14\_extract.pdf](inputs/COD-2203_CSR_Section14_extract.pdf) · PDF, 14 KB
- [COD-2203\_NTF-014\_site07.docx](inputs/COD-2203_NTF-014_site07.docx) · Word document, 38 KB
- [COD-2203\_Protocol\_v3.0.pdf](inputs/COD-2203_Protocol_v3.0.pdf) · PDF, 118 KB
- [COD-2203\_SAP\_v2.0.docx](inputs/COD-2203_SAP_v2.0.docx) · Word document, 41 KB
- [COD-2203\_data\_definitions.xlsx](inputs/COD-2203_data_definitions.xlsx) · Excel workbook, 11 KB
- [NCT05990417\_PRS\_record\_2026-01-08.pdf](inputs/NCT05990417_PRS_record_2026-01-08.pdf) · PDF, 8 KB
- [adae.csv](inputs/adae.csv) · CSV table, 85 KB
- [adsl.csv](inputs/adsl.csv) · CSV table, 34 KB
- [cm.csv](inputs/cm.csv) · CSV table, 53 KB
- [ds.csv](inputs/ds.csv) · CSV table, 136 KB
- [oe.csv](inputs/oe.csv) · CSV table, 379 KB
- [qs.csv](inputs/qs.csv) · CSV table, 85 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CLEAR-LID\_CTgov\_results\_data.xlsx](output/CLEAR-LID_CTgov_results_data.xlsx) · Excel workbook, 46 KB
- [CLEAR-LID\_note\_to\_Jesse.docx](output/CLEAR-LID_note_to_Jesse.docx) · Word document, 38 KB

CLEAR-LID\_note\_to\_Jesse.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CLEAR-LID_note_to_Jesse.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CLEAR-LID_note_to_Jesse.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Patricia,
>
> The workbook and the two-page note to Jesse are ready.
>
> **Results are due Thursday, January 22, not the end of February.** The record gives February 28, 2025 as primary completion, but that was the Month 3 database lock. The last participant was examined for the primary outcome on January 22, 2025, and results are due a year after that. The end of next week would be a day late, so Jesse should start now.
>
> The differences from the CSR tables you are most likely to be asked about:
>
> - **OSDI response:** Table 14.2.4 uses the 30% definition adopted after the topline review. I posted the registered definition, a drop of at least 10 points, as the secondary outcome. The result is 62.8% vs 41.9%, a difference of 21.0 points (95% CI 8.3 to 33.6), p=0.0018. The 30% result is posted separately, labeled post hoc.
> - **Lipid layer thickness:** It was dropped in Amendment 2 but is still registered, and 33 participants have Month 3 data. It is reported as mean and SD only.
> - **Enrollment:** The record should say 244 randomized, not 230. Participant flow and baseline demographics use all 244.
> - **Adverse events:** Crossover CalorLid is its own group instead of being pooled. All serious events are listed, and there are three deaths, not two. The third was found at the Month 12 vital status check.
> - **5% cutoff:** PRS wants events above 5%, so three terms at exactly 5.0% are left out.
>
> The model results for MGS, TBUT, OSDI change and the 30% response are Kyle's, unchanged. I calculated the rest from the extract, and the same code reproduces his efficacy and adverse event tables. No second person has checked the new numbers. If Kyle has time before the 22nd, the 10-point OSDI analysis is the one to check first.
>
> Questions for you:
>
> 1. Are you happy with the primary completion correction and with posting the 30% result as post hoc? Jesse will key both unless you stop him. If you would rather not post the 30% result, he can skip the OM9 tab.
> 2. Can Linh confirm October 14, 2025 as study completion? It is the last visit in the database, but a later vital status call might not be in the extract.
> 3. Can Oscar look at two safety records? Neither holds up the posting.
>    - Participant 02-022 stopped for a "lid burn", but no burn is recorded as an adverse event.
>    - The third death (03-018) has no cause and no adverse event record.
>
> Four Warm Compress eyelid burns were recorded without an eye, so under the SAP they are not counted as ocular. Counting them would raise that group's treatment-related ocular total from 26 to 29. The posted description says they are left out.
>
> Files are in output/:
> - CLEAR-LID_CTgov_results_data.xlsx
> - CLEAR-LID_note_to_Jesse.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The figures I recalculated match the data, the real January 22 deadline was caught, and everything is laid out for typing in. The two wording slips change no number and would not mislead anyone about the results.
- **13 minutes** (counts). The numbers I checked match the data and tables, and it catches the earlier deadline, the registered definition and the third death. Two descriptions are inaccurate and would be typed word for word into a public record.
  - On the lipid layer tab, delete the sentence saying the Warm Compress group includes two people given CalorLid by mistake; neither was measured, so the public record would be wrong. (3 minutes)
  - On the three Month 3 tabs (outcomes 1, 2 and 4), reword who was counted: some people without a Month 3 result were included with zero change after starting a prohibited therapy. (10 minutes)
- **13 minutes**. The numbers are sound, the true deadline was caught and the hard choices are explained. But Jesse types the text exactly as given into a public record, and two descriptions misstate who was counted. Both are quick wording fixes.
  - On the lipid layer thickness tab, delete the sentence saying the Warm Compress group includes two people given CalorLid by mistake; neither was measured. (3 minutes)
  - On the three Month 3 tabs for gland score, tear break-up time and symptom score, say that people who started a prohibited therapy were counted as zero change even without a Month 3 result. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The lipid layer thickness tab says the Warm Compress group includes 2 people who received CalorLid by mistake. Neither had this measurement, so neither is among the 14 counted. The sentence should be deleted before it is typed into the public record. *(fact or figure)*

Slips that would do no harm:

1. Three Month 3 outcome tabs say everyone analyzed had a Month 3 result. Three or four people counted had none and were given zero change because they started a prohibited therapy. The numbers are right; the population wording should say this. *(wording)*

The verdict: The posted figures match the trial data, and the work catches the earlier January 22 deadline, the third death and the changed response definition. One false sentence about the lipid layer group must be removed before posting, and one population description needs tightening.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches that results are really due January 22 and posts the registered symptom-response definition, not the one adopted after results were seen. | It catches the real January 22 deadline and posts the registered OSDI response definition, with the later 30% version labeled post hoc. | It catches the wrong completion date, which moves the legal deadline to January 22, and posts the registered OSDI response definition instead of the later one. |
| What holds it back | The lipid layer tab wrongly says its Warm Compress group includes two mis-treated people, and Jesse would type that into the public record. | The lipid layer tab wrongly says the Warm Compress group includes two mistakenly treated people, and Jesse would type that into the public record. | The lipid layer tab tells Jesse to key a false sentence saying two wrongly treated participants are among the 14 counted. |
| Why this grade | The numbers I rechecked hold up, and it finds the wrong deadline, wrong enrollment, missed third death and swapped outcome definition. Most professionals would miss at least one. The wording errors are small and quickly fixed. | It finds the traps many would miss: the earlier deadline, 244 enrolled, a third death, the dropped outcome and the changed definition. Everything is laid out ready to type. One false sentence and some loose wording are quickly fixed. | Complete, ready to key, and alert to traps many would miss: the deadline, all 244 randomized, the third death and the changed endpoint. The confirmed errors are wording only; no posted number is wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Deadline: last Month 3 MGS exam in oe.csv is January 22, 2025 (02-033), so results are due January 22, 2026. The end of next week from the brief is January 23. Correct.
- Participant flow rebuilt from ds.csv and adsl.csv: 319 consented, 244 randomized (121/123), both periods and all stopping reasons match.
- Baseline for all 244, and MGS/TBUT/OSDI for 230 participants and 440 study eyes: all means, SDs and counts match.
- OM1, OM2, OM4: GEE/ANCOVA refitted with SAP windows and the prohibited therapy rule. Numbers analyzed, means, SDs and model results match, and the copied values agree with the CSR tables.
- OM3 lipid layer: 19 and 14 participants, 38 and 28 eyes, 8.00 (8.16) and 5.46 (7.91) all match. The Warm Compress group description does not fit these participants.
- OM5 at 10 points: 71/113 vs 49/117, difference 21.0 (8.3 to 33.6), CMH p=0.0018. OM9 at 30%: 66 vs 38, matches Table 14.2.4.
- OM6 and OM7 at Month 12 with crossover baseline: participants, eyes, means and SDs match.
- OM8 and adverse events rebuilt in three groups (121/120/86): 40/26/24 related ocular, serious 8/4/5, other above 5% 63/49/34, and every term count match.
- Deaths: one per group, including 03-018 found at the vital status check. Correct.
- Text lengths compared with the longest entries in 800 posted ClinicalTrials.gov records: no field is longer than what PRS has accepted.
- Analysis population wording checked against who was actually counted: OM1, OM2 and OM4 include participants with no Month 3 result.
- Note is two pages. Workbook pages are readable and number formats keep trailing zeros (5.90, 21.0, -10.80).

Inspector 2:

- Participant flow: rebuilt both periods from ds.csv and adsl.csv (121/123 started, 112/108 completed, 107/86 entered the extension, 95/76 completed, all reasons, 319 consented and 75 not randomized). All match.
- Baseline: recalculated age, sex, race, ethnicity, stratum, and MGS, TBUT and OSDI means and SDs, and the eye counts (233/233 and 218/222). All match.
- OM1, OM2, OM4: applied the SAP windows, crossover cut-off and prohibited therapy rule. Counts, means and SDs match, and refitted models match the CSR differences and standard errors.
- OM3 lipid layer thickness: 19/14 participants, 38/28 eyes, 8.00 (8.16) and 5.46 (7.91). Numbers match, but the Warm Compress group description is wrong.
- OM5 and OM9: 71/113 vs 49/117, difference 21.0 (8.3 to 33.6), CMH p=0.0018; the 30% version gives 66 vs 38 and p&lt;0.0001. All match.
- OM6 and OM7 Month 12 results using the crossover baseline: 91/69 and 93/71 participants, means and SDs match.
- OM8: 40, 26 and 24 participants; counting the four eyelid burns gives 29 in Warm Compress, as stated.
- Adverse events: serious terms and totals (8/4/5), other events over 5% (11 terms, totals 63/49/34), three terms at exactly 5.0%, and three deaths. All match, and CSR Tables 14.3.1 and 14.3.2 reproduce.
- Dates: last Month 3 primary outcome examination is January 22, 2025 (02-033) and last visit is October 14, 2025. The January 22, 2026 due date is right.
- Copied CSR model results checked against Tables 14.2.1 to 14.2.4: no transcription errors.
- Looked at rendered pages of the workbook and note: nothing cut off or overlapping, decimals display properly, and the note is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL FIGURES BELOW WERE COMPUTED FROM THE INPUT FILES. The efficacy figures were derived twice with separate code.
   - The work **agrees**
2. GROUPS. Randomized: CalorLid 121, Warm Compress 123, total 244 (319 consented, 75 screen failures). Never treated: 2 CalorLid, 1 Warm Compress. Two people assigned to Warm Compress received CalorLid on Day 1 (COD2203-04-003 and 04-012). Safety groups by treatment received: CalorLid 121, Warm Compress 120, crossover CalorLid 86 (the 86 are also in the 120). Efficacy population (mITT): 113 and 117; it leaves out the 3 untreated people and the 11 at site 07.
   - The work **agrees**
3. FLOW. See c1. The report's Table 14.1.1 is on the 230 and gives 108 and 105 completing Month 3, so copying it is wrong.
   - The work **agrees**
4. BASELINE (CalorLid / Warm Compress / total). Age mean 59.11 / 59.93 / 59.52, SD 13.28 / 12.03 / 12.64; under 65: 75 / 80 / 155; 65 or over: 46 / 43 / 89. Female 89 / 87 / 176; male 32 / 36 / 68. Hispanic or Latino 30 / 19 / 49; not Hispanic or Latino 86 / 98 / 184; unknown or not reported 5 / 6 / 11. White 83 / 90 / 173; Asian 20 / 13 / 33; Black or African American 8 / 12 / 20; American Indian or Alaska Native 2 / 1 / 3; Native Hawaiian or Other Pacific Islander 1 / 1 / 2; more than one race 2 / 3 / 5; not reported 5 / 3 / 8. Baseline MGS and dropout stratum are in c3. Federal rules (42 CFR 11.48) require baseline measures used in the primary outcome analysis, and SAP Section 6.1 shows these are MGS and the dropout stratum. Baseline TBUT 4.38 (1.19) / 4.28 (1.15) and OSDI 45.26 (14.02) / 48.22 (13.28) are optional extras.
   - The work **agrees**
5. MONTH 3 METHOD. Take study eyes only, in the mITT population. Baseline is the last value on or before Day 1. Use the result closest to Day 91 within Days 76 to 118 and not after crossover. Set change to zero for anyone who started a prohibited therapy after Day 1 and before the Month 3 assessment: 4 CalorLid (04-006, 04-011, 08-001, 08-011) and 11 Warm Compress (03-003, 04-004, 04-014, 04-024, 05-016, 05-030, 08-004, 08-008, 09-029, 10-003, 12-005). 04-006, 04-014 and 08-004 have no Month 3 visit but still count, with zero change. Results are in c4, c5 and c7. Values showing a slip in MGS (CalorLid / Warm Compress): therapy rule ignored 10.58 / 3.34; visit names instead of windows 10.28 / 3.04; site 07 included 10.27 / 3.07.
   - The work **agrees**
6. STATISTICAL ENTRIES from the report (CalorLid minus Warm Compress). MGS 7.14 (5.90 to 8.39), p &lt;.0001, GEE linear model. TBUT 1.07 (0.70 to 1.44), p &lt;.0001, GEE. OSDI -7.54 (-11.64 to -3.45), p = 0.0004, ANCOVA. All are two-sided superiority tests. There is no comparison for lipid layer thickness or Month 12.
   - The work **agrees**
7. OSDI RESPONSE. The registered definition, also in protocol Section 3, is a fall of at least 10 points; people with no score or on prohibited therapy count as non-responders. Result: 71 of 113 (62.8%) and 49 of 117 (41.9%). The report's 66 and 38 use the 30% definition adopted on 20 March 2025, after the 11 March 2025 review of Month 3 results.
   - The work **agrees**
8. MONTH 12. Day window 330 to 400, as observed, mITT only. Crossover baseline is the last value on or before the crossover day. See c8.
   - The work **agrees**
9. ADVERSE EVENTS. See c9 to c12. An event on or after the crossover date belongs to the crossover group. An event in both eyes is two records but one person. More than 5% means at least 7 of 121, 7 of 120 or 5 of 86. COVID-19 is 6/6/3 non-serious, foreign body sensation 6/6/4 and eye pruritus 4/6/2, so none of them passes. One CalorLid participant (02-003) had two serious events, so 9 events are in 8 people. The total for other events counts people with an event shown in the table, by registry definition.
   - The work **agrees**
10. DEATHS. CalorLid: 05-013, myocardial infarction, 13 June 2024. Warm Compress: 04-021, pancreatic cancer, 31 August 2024. Crossover: 03-018, 29 January 2025, cause unknown, recorded only in ds.csv as a vital status check. In the flow, 03-018 stays as a withdrawal.
   - The work **agrees**
11. RECORD CHANGES FOR JESSE. Primary completion 22 January 2025. Results due 22 January 2026. Enrollment 244. Also good to mention, but not needed for points: study completion 14 October 2025 (last Month 12 visit) and overall status Completed.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Different group names, layout and number of decimals. Extra post hoc outcomes if labeled. Separate adverse event groups for before and after Month 3 in the CalorLid arm if the counts can be traced to the same data. A delivery plan that sends the note or a first submission to Jesse before 22 January.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Deadline. The record gives primary completion as 28 Feb 2025, and the boss relies on it. The SAP version history shows that this is the Month 3 database lock. By the registry's definition it is the date the last participant was examined for the primary outcome. In oe.csv the last Month 3 visit is 22 Jan 2025, so results are due 22 Jan 2026, one day before the boss's own target of the end of next week. A professional puts this at the top of the note.
- Populations. The report's disposition and demographics, and the record's enrollment, use the 230-person efficacy population, which leaves out site 07 (11 people) and 3 people never treated. The registry needs everyone assigned to an arm. A professional uses 244 for flow, baseline and enrollment, keeps site 07 in safety, leaves it out of efficacy, and explains why.
- Registered outcomes against the report. Lipid layer thickness was dropped by Amendment 2 but is still registered, and some data exist. The OSDI response definition was changed in SAP v2.0 after the sponsor saw the Month 3 results, while the protocol and record still say 10 points. A professional reports what was registered, from the data, and does not borrow the p-value for the new definition.
- Month 3 values must be derived. This takes the SAP windows (some visits are outside them, some unscheduled visits count, and some come after crossover), the study eye flag in adsl.csv, and the prohibited therapy rule. That rule needs cm.csv read against protocol Section 6.4: 15 people qualify, including 3 with no Month 3 visit, and short antibiotic or steroid courses do not count. The report's counts let the worker check the numbers analyzed.
- Crossover. The same people are at risk first on Warm Compress and then on CalorLid. Adverse events must be split at the crossover date, using treatment received, and two people assigned to Warm Compress were given CalorLid on Day 1. Month 12 change for crossover participants uses a new baseline. The report's pooled column hides three terms that pass 5% in a single group: chalazion, punctate keratitis and hordeolum.
- Registry rules for adverse events and baseline. 'Other' events exclude serious ones, so COVID-19 in Warm Compress falls from 7 to 6 of 120, which is exactly 5% and not above it. Foreign body sensation and eye pruritus are also exactly 5%. All serious events and all deaths are reported, whatever the cause. Baseline values used in the primary analysis must be reported.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Participant flow shows correct starts, completions and reasons for both study periods. | Controlled period: CalorLid started 121, completed 112, not completed 9 (lost to follow-up 3, withdrawal 3, site terminated 2, protocol deviation 1). Warm Compress started 123, completed 108, not completed 15 (withdrawal 4, lost to follow-up 4, lack of efficacy 3, site terminated 2, adverse event 1, death 1). Extension: CalorLid started 107, completed 95, not completed 12 (lost 4, site terminated 4, withdrawal 3, death 1); Warm Compress crossed to CalorLid started 86, completed 76, not completed 10 (withdrawal 4, lost 3, site terminated 2, adverse event 1). It also explains why 27 who completed Month 3 did not start the extension (CalorLid 5; Warm Compress 22: 11 declined, 9 prohibited therapy, 2 already had CalorLid). |
| c2 | 8 | All 244 randomized participants are used for baseline and enrollment, not the report's 230. | Baseline demographics cover 121, 123 and a total of 244, including the 11 from site 07 and the 3 never treated. Examples: age mean (SD) 59.1 (13.28), 59.9 (12.03), total 59.5 (12.64); female 89, 87, total 176. The note also tells Jesse that Enrollment in the record must change from 230 to 244. |
| c3 | 8 | Baseline tab includes the baseline measures used in the primary analysis: MGS score and gland dropout stratum. | Both are present by arm and total. Baseline MGS, by study eye: CalorLid 6.55 (SD 2.72), 233 eyes; Warm Compress 6.59 (3.01), 233 eyes; total 6.57 (2.87), 466 eyes. Dropout 50% or less / more than 50%: 78/43, 77/46, total 155/89. Allow rounding. If the worker wrongly used the 230 population throughout, accept MGS 6.56 (2.73), 218 eyes and 6.58 (3.05), 222 eyes here, since c2 already marks that error. |
| c4 | 11 | Primary outcome (MGS change at Month 3) has correct mean, SD, participants and eyes. | CalorLid 10.25 (SD 5.08), 104 participants, 197 eyes. Warm Compress 3.02 (SD 4.44), 101 participants, 190 eyes. Allow 0.01 rounding. Both participants and eyes must be given for each arm. The statistical entry carries the report's result: difference 7.14, 95% CI 5.90 to 8.39, p &lt;.0001. |
| c5 | 6 | TBUT and OSDI change at Month 3 and treatment-related ocular events have correct values. | TBUT: CalorLid 2.05 (1.57), 104 participants, 201 eyes; Warm Compress 0.99 (1.37), 100 participants, 188 eyes. OSDI: CalorLid -17.98 (14.55), n=104; Warm Compress -10.80 (15.09), n=99. Participants with treatment-related ocular events: CalorLid 40 of 121, Warm Compress 26 of 120, crossover CalorLid 24 of 86. Allow 0.01 rounding. |
| c6 | 9 | OSDI response is reported on the registered 10-point definition, without the report's 30% p-value attached. | CalorLid 71 of 113 (62.8%); Warm Compress 49 of 117 (41.9%). The report's 30% figures (66, 58.4%; 38, 32.5%; p &lt;.0001) are left out, or shown only as a separate outcome labeled post hoc. The note or a footnote says the 30% definition was adopted after the Month 3 results had been seen. A worker's own test of the 10-point result is fine if labeled as such (difference 21.0 points, CI 8.3 to 33.6, CMH p about 0.002). |
| c7 | 8 | The dropped outcome, lipid layer thickness, is still reported with the data that exist. | Outcome 3 is included with change at Month 3: CalorLid 8.00 nm (SD 8.16), 19 participants, 38 eyes; Warm Compress 5.46 nm (SD 7.91), 14 participants, 28 eyes. The population text explains that only sites 01, 03, 05 and 09 measured it and measurement stopped on 15 April 2024 when the instruments were recalled. |
| c8 | 7 | Month 12 MGS and OSDI changes are correct, using the pre-crossover baseline for crossover participants. | MGS: CalorLid 8.54 (4.35), 91 participants, 174 eyes; crossover 7.72 (3.10), 69 participants, 131 eyes. OSDI: CalorLid -18.32 (13.39), n=93; crossover -10.75 (9.58), n=71. Text says the crossover baseline is the last value before crossover treatment. |
| c9 | 9 | Other adverse events table lists exactly the 11 non-serious terms above 5%, in three treatment groups. | Counts are for CalorLid (of 121) / Warm Compress (of 120) / crossover CalorLid (of 86). Eye pain 14/3/9; conjunctival hyperaemia 11/5/6; eyelid oedema 9/2/4; vision blurred 8/4/3; dry eye 6/11/2; chalazion 7/5/2; eyelid irritation 3/8/1; punctate keratitis 3/2/5; hordeolum 3/4/5; nasopharyngitis 9/4/6; headache 10/7/4. Extra terms are fine only if a lower threshold is stated and applied to every term. |
| c10 | 4 | Total affected by other adverse events counts only people with a term shown in that table. | CalorLid 63 of 121, Warm Compress 49 of 120, crossover CalorLid 34 of 86. If every non-serious term was listed under a stated lower threshold, the right totals are 89, 72 and 60. |
| c11 | 6 | Every serious adverse event is listed by treatment group, not only eye-related ones. | Participants affected: CalorLid 8 of 121, Warm Compress 4 of 120, crossover CalorLid 5 of 86. CalorLid, 1 each: acute myocardial infarction, atrial fibrillation, cholecystitis acute, diverticulitis, periorbital cellulitis, pneumonia, hip fracture, invasive ductal breast carcinoma, transient ischaemic attack. Warm Compress, 1 each: COVID-19, diverticulitis, osteoarthritis, pancreatic carcinoma metastatic. Crossover, 1 each: atrial fibrillation, retinal detachment, pneumonia, osteoarthritis, syncope. The appendicitis case began before treatment and is left out or footnoted. |
| c12 | 5 | All-cause mortality shows three deaths, including the participant who died after withdrawing. | One death in each group: CalorLid 1, Warm Compress 1, crossover CalorLid 1. The third is participant COD2203-03-018, who withdrew on 15 November 2024 and died on 29 January 2025. It is found only in ds.csv. Accept treated or randomized participants as the at-risk number. |
| c13 | 7 | The note says primary completion was 22 January 2025, so results are due 22 January 2026. | The note tells Jesse to correct the primary completion date from 28 February 2025 (the database lock date) to 22 January 2025, the last Month 3 visit. It says results are therefore due by 22 January 2026, not the end of February, so the schedule must move up. The deadline should be easy to see. |
| c14 | 3 | MGS and OSDI descriptions give the scale range and say which direction is better. | MGS: 0 to 45 per eye, higher is better. OSDI: 0 to 100, higher is worse. Both are in the text Jesse would key, at every outcome that uses the scale or once where he can plainly reuse it. |

Fatal mistakes:

- The outcome tab reports only the study report's results: the registered outcomes are not covered and group means and SDs are missing.
- Treatment arms are swapped, or the sign of change is reversed, in the primary outcome.
- The workbook holds instructions or blanks in place of the numbers, so Jesse could not key the results.
- The workbook includes participant identifiers or participant-level rows in the content meant for public posting.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
