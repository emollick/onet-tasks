# Report a power plant's quarterly NO2 impact

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20212

> **O\*NET task:** Research the impact of industrial projects or pollution on climate, air quality, or weather phenomena.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Validate a summer of hourly air and wind data, work out how much nitrogen dioxide at a school came from a nearby power plant, and write the quarterly report. |
|:---|:---|
| Employer (invented) | Paint River Power Cooperative, Crystal Falls, MI |
| To hand over | Quarterly air quality report (Word) and supporting Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ES-26-1147**  
> **Queue:** Environmental Services, Air Quality  
> **Opened:** Monday, November 9, 2026  
> **Requested by:** William Riley, Environmental Compliance Manager (wriley@paintriverpower.coop)  
> **Assigned to:** Logan Sorensen, Air Quality Meteorologist  
> **Due:** Friday, November 20, 2026, end of day  
> **Subject:** Q3 2026 ambient NO2 report, Kelso Road Generating Station
>
> Prepare the third quarter 2026 (July 1 to September 30) ambient NO2 report for Kelso Road.
>
> Hand over:
>
> 1. The quarterly report, Word (.docx), ready for my signature and for filing with Lisa Dean at the City by November 30.
> 2. The supporting workbook, Excel (.xlsx).
>
> Requirements:
>
> - Follow Monitoring Plan ES-AQ-014 Rev 2 for validation, statistics, the plant impact calculation and response levels. Section 9 sets the report contents and their order. Include every item.
> - Start from the Level 0 exports. Rebecca Santos has closed out the station log and it is final. Piotr Mejia's dispatch export is final.
> - Report NO2 to 0.1 ppb. Give dates with hours, in LST.
> - If a response level was reached, say so in the summary and say what the review should look at. Do not soften it.
> - Angela Young's committee has asked one question in writing: "The school monitor had its highest reading of the summer on the morning of September 17. Was that the power plant?" Answer it directly in the summary and support the answer in the body.
> - The committee members are not specialists. Explain each technical term once, where it first appears.
>
> Files attached:
>
> - NO2_Monitoring_Plan_ES-AQ-014_Rev2.pdf
> - CF1_School_hourly_2026Q3.csv
> - CF2_Background_hourly_2026Q3.csv
> - MET10_hourly_2026Q3.csv
> - KRGS_Dispatch_2026Q3.xlsx
> - Station_Log_2026Q3.xlsx
> - NO2_Quarterly_History.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CF1\_School\_hourly\_2026Q3.csv](inputs/CF1_School_hourly_2026Q3.csv) · CSV table, 79 KB
- [CF2\_Background\_hourly\_2026Q3.csv](inputs/CF2_Background_hourly_2026Q3.csv) · CSV table, 78 KB
- [KRGS\_Dispatch\_2026Q3.xlsx](inputs/KRGS_Dispatch_2026Q3.xlsx) · Excel workbook, 125 KB
- [MET10\_hourly\_2026Q3.csv](inputs/MET10_hourly_2026Q3.csv) · CSV table, 126 KB
- [NO2\_Monitoring\_Plan\_ES-AQ-014\_Rev2.pdf](inputs/NO2_Monitoring_Plan_ES-AQ-014_Rev2.pdf) · PDF, 128 KB
- [NO2\_Quarterly\_History.xlsx](inputs/NO2_Quarterly_History.xlsx) · Excel workbook, 7 KB
- [Station\_Log\_2026Q3.xlsx](inputs/Station_Log_2026Q3.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KRGS\_NO2\_Report\_2026Q3.docx](output/KRGS_NO2_Report_2026Q3.docx) · Word document, 545 KB
- [KRGS\_NO2\_Workbook\_2026Q3.xlsx](output/KRGS_NO2_Workbook_2026Q3.xlsx) · Excel workbook, 911 KB

KRGS\_NO2\_Report\_2026Q3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KRGS_NO2_Report_2026Q3.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KRGS_NO2_Report_2026Q3.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The Q3 2026 NO2 report (10 pages) is ready for your signature, with its supporting workbook. Every item in Section 9 is included, in order. The reconciliation checks in the workbook all pass.
>
> **Main findings**
> - **September 17: not the power plant.** The school read 41.7 ppb at 06:00 LST, the highest hour of the quarter. The plant had been off since 17:00 the day before and restarted in the 09:00 hour. The wind was nearly calm and from the sawmill side, under the strongest inversion of the quarter.
> - **Level 2 was reached in July, for the first time.** July had six Level 1 hours and the limit is four. September had three and August none. Six of the nine came in the hour of an engine start or the hour after, all in the 05:00 to 07:00 hours.
> - **The plant contribution at the school was 3.4 ppb,** up from 2.5 to 2.8 ppb in the three earlier quarters. The highest gross increment was 27.3 ppb, on September 14.
> - **The school averaged 5.0 ppb** and its 98th percentile was 29.9 ppb. Completeness was 97 percent at both stations.
>
> **Before you sign**
> 1. **The written review is due to the City within 30 days of the report.** I left the signature and date blank.
> 2. **The report names the sawmill and the school buses as likely sources for September 17.** That is a judgment from timing, wind and the NO to NO2 ratio. We have no activity records from either for that morning, and the report says so. You may want to tell both before filing.
> 3. **September's count of three is a minimum.** The analyzer failure of September 9 to 11 hid 19 hours with the plant running and the wind toward the school.
> 4. **Three more hours were 15 ppb or more above background, but the wind was below the plan's 1.0 m/s limit.** They are not counted. The report lists them for the review.
> 5. **I added two figures the plan does not ask for, both labeled.** One is the plant's share of the school's quarterly average, about 0.4 ppb. The other repeats the plant contribution using the 2024 baseline, which gives 3.2 ppb.
>
> My computer's clock reads December 11, 2026. If that is right, the November 30 filing date has passed.
>
> Files are in output/:
> - KRGS_NO2_Report_2026Q3.docx
> - KRGS_NO2_Workbook_2026Q3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 30 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The figures, the September 17 answer and the Level 2 finding hold up. But the first recommendation would miss two of July's six high hours, and one explanation given to the City contradicts the data. Both are quick text fixes.
  - Widen the first recommendation to all southwest-wind mornings, and correct the cause given for the July 23 and 24 high hours in the report and workbook. (15 minutes)
  - Replace the sentence blaming daytime traffic for higher school readings in east to southeast wind; the gap is larger at night, so call it unexplained. (5 minutes)
- **30 minutes** (counts). The September 17 answer, the calculations and the response-level finding are sound. But one recommendation would miss two of the problem mornings, one explanation contradicts the data, and some terms are unexplained in a public filing.
  - Widen the first recommendation to all southwest-wind mornings, and correct the stated cause of the July 23 and 24 high hours in the report and workbook. (15 minutes)
  - Replace the claim that daytime traffic probably explains higher school readings in east to southeast wind; the gap is larger at night, so call it unexplained. (5 minutes)
  - Add short plain explanations of ozonator, multipoint calibration, zero air and zero reading where each first appears, as the request required for the committee. (10 minutes)
- **30 minutes**. The numbers, the September 17 answer and the Level 2 finding are sound. But the lead recommendation would miss two of the six start-up hours, and one explanation going to the City contradicts the data.
  - Widen the first recommendation to all southwest-wind mornings, and correct the stated cause of the July 23 and 24 high hours in the report and workbook. (20 minutes)
  - Replace the claim that daytime traffic probably explains higher school readings in east to southeast wind; the gap is bigger at night, so call it unexplained. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report blames a just-broken inversion (a warm-air lid) for the July 23 and 24 high hours, but those nights were breezy with almost no lid. Its first recommendation covers only mornings after clear, calm nights, so it would miss both; it should cover all southwest-wind mornings. *(reasoning or advice)*

Slips that would do no harm:

1. The report says higher school readings in east to southeast wind while the plant runs probably reflect daytime traffic. The data show the gap is larger at night (2.8 ppb) than by day (0.7 ppb), so it should be called unexplained. *(reasoning or advice)*
2. Terms such as ozonator, multipoint calibration, zero air and zero reading are never explained, although the request said the committee are not specialists and every technical term must be explained at first use. *(missing)*
3. The September 17 chart says school buses 'usually' idle 06:40 to 07:10, and the workbook states it as fact for that day. The log records those times only on September 8; the report itself admits it has no bus record for September 17. *(fact or figure)*
4. The note under the quarterly comparison table says the baseline year, ending June 2025, was before construction. Site construction began in June 2025, so the last month overlaps it. 'Before the plant operated' would be right. *(fact or figure)*

The verdict: The figures are right, and the report answers the September 17 question clearly and states plainly that Level 2 was reached. Its main fault is a first recommendation limited to mornings after calm nights, which would miss two of July's six high hours.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It answers the September 17 question with a plain "No" and proves it from plant shutdown records, wind direction and exhaust chemistry. | Every key figure I recomputed from the raw data matches, and it answers the committee's September 17 question plainly and proves it. | It answers the September 17 question directly with plant shutdown, wind and inversion evidence, and states plainly that Response Level 2 was reached. |
| What holds it back | It blames a just-broken inversion for two breezy July hours, so its first recommendation is limited to mornings after calm nights and misses them. | It blames a just-broken inversion for two breezy July mornings, so its first recommendation is too narrow and would miss both. | It blames a broken inversion for two breezy July mornings, so its first recommendation is limited to mornings after calm nights and would miss both. |
| Why this grade | The numbers, data exclusions and clock conversions hold up, every required section is there, and the response level is stated bluntly. One weather explanation is wrong and narrows a recommendation, but the summary still points the review correctly. | The data traps were handled correctly, the numbers hold, and the Level 2 finding is stated without softening. One weather explanation is wrong for two hours and narrows one recommendation, but the findings stand after a small edit. | The sampled figures agree with the records, every required section is there, and the hard findings are stated plainly. One recommendation is drawn too narrowly, but the summary gives the right priority and the fix is one sentence. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main results from the raw files and they match. The report answers the September 17 question directly and states the July Level 2 finding plainly. The two wording gaps change no result, response level or action.
- **Nothing** (counts). It follows the plan, answers the September 17 question plainly and states the July breach openly. The key counts I rechecked matched the data. The two wording gaps change no result, response level or action, so it can be signed and filed.
- **Nothing**. The report follows the monitoring plan, answers the school question directly, and states plainly that Level 2 was reached. The two wording gaps about lost hours and construction change no result, response level or action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report says only September's count of high plant hours is a minimum. Lost data also hid three qualifying hours in July and four in August, so those counts are minimums too. The workbook shows this; no response level would change. *(missing)*
2. The report says the baseline year came before construction, but construction began in June 2025, its last month. It also cites summer 2025 as proof the rise is "not all the plant" without saying in the text that the plant was then being built. *(fact or figure)*

The verdict: The report is accurate and clear: it shows the September 17 peak was not the plant and states plainly that July reached Level 2. Its only faults are two small misstatements, about which monthly counts are minimums and when construction began.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It rules out the plant for September 17 using shutdown records, wind, inversion and gas ratios, and separates that certainty from its judgment about the sawmill. | It answers the September 17 question with a plain, well-proven no, and states the July Level 2 finding without softening it. | It answers the school question with a firm "No", proves it from plant shutdown records, and separates that fact from its judgment about the sawmill and buses. |
| What holds it back | It says only September's count of high plant hours is a minimum, though lost data also hid a few qualifying hours in July and August. | It calls only September's count of high plant hours a minimum, though lost data also hid qualifying hours in July and August. | It calls only September's high-hour count a minimum, though lost data also affected July and August, and it blurs when construction began. |
| Why this grade | It answers the committee's question plainly, states the July breach without softening, follows every required section, and gets the clock conversion and bad-data removal right. The remaining slips change no conclusion, so it could be signed and filed. | Time zones, bad data and the plant calculation are handled correctly, every required section is there in order, and the advice on engine starts is specific. The slips are small and change no result. It can be signed. | Every required section is there, the numbers hold up, the time conversion and bad data are handled correctly, and the July trigger is stated plainly with useful review advice. The remaining slips change no conclusion. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the validated hourly dataset from the Level 0 CSVs, logger flags, field-log voids and dispatch (HE CPT minus 2 h = LST). All 2,208 hours in the Hourly sheet matched for every NO2, wind, plant and flag column compared.
- Completeness and voids: 2,136 / 2,140 / 2,204 valid hours, 89 valid days at each station, and void codes and hours all match.
- NO2 statistics: monthly and quarterly means, maxima with hours, 98th percentiles (2nd highest of 89 days = 29.9 and 6.9) and weighted four-quarter means (5.7 and 2.7) all match.
- Plant impact: hour counts, block table, 3.37 ppb contribution, CF2 results, 3.2 ppb on the 2024 baseline and the 0.4 ppb share all match.
- Response levels: the nine Level 1 hours (July 6, August 0, September 3), Level 2 in July, the three low-wind near misses and the Table 11 start-up split all reproduce.
- September 17: plant offline from 17:00 on Sep 16 to the 09:00 hour on Sep 17. Wind, inversion, NO/NO2 ratios, technician visit and QC figures match the inputs.
- Top ten hours, weather table, NOx per MWh (2.8 against 1.5), history table, Level 1 rates and permit-modeling comparison all match.
- Daily sheet, cached formula values and the Checks sheet were reviewed. No errors found.
- Viewed report pages 1 and 3 to 10. Figures are legible and agree with the data, the summary is under half a page, and Section 9 items (a) to (h) are present in order.
- Compared statements about voids and the baseline year with the workbook, station log and history file. Two small misstatements found.

Inspector 2:

- Rebuilt the validated dataset from the Level 0 files, station log and dispatch export (HE CPT minus 2 h = LST). All 2,208 hours of NO, NO2, wind, temperature, MW, NOx, starts and flags match the workbook with no mismatches.
- Completeness recomputed: CF1 2,136 h, CF2 2,140 h, wind 2,204 h, 89 valid days at each station. Void table and codes match the log and logger flags.
- Section 6 statistics recomputed: means 5.0 and 2.3, maxima 41.7 (Sep 17 06:00) and 9.0 (Sep 29 16:00), 98th percentiles 29.9 and 6.9 (2nd highest of 89), four-quarter means 5.7 and 2.7. All match.
- Section 7 recomputed: block counts 26/89/107/27 operating and 97/62/62/105 offline, block differences 2.8/4.0/3.5/1.2, plant contribution 3.37 ppb, CF2 37 h and 63 h. All match, and so does the 3.2 ppb cross-check.
- Level 1 hours recomputed: the same nine hours (July 6, August 0, September 3), so Level 2 was reached in July. The three low-wind near misses and the 19 lost September hours are confirmed.
- September 17 checked: plant at 0 MW from 17:00 on Sep 16 until the 09:00 hour, winds 0.4 to 0.6 m/s from 296 to 322 degrees, inversion 2.5 C at 05:00. The direct answer 'not the plant' is right.
- Ten highest hours, weather table, start-up analysis, NOx per MWh and Figure 3 bin means recomputed. All match.
- Workbook recalculated in LibreOffice: no changed values, no error cells, formulas consistent down the Hourly columns, all Checks rows OK.
- All 10 report pages viewed: Section 9 items (a) to (h) are present and in order, the summary is under half a page, figures are legible and match the data, signature block is left blank.
- Table 12 checked against the history file: the figures match. The note under the table on the baseline year does not match the stated construction dates.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Completeness after logger flags and field log voids: CF1 2,136 of 2,208 valid NO2 hours (96.7%), 89 of 92 valid days (Sept 9, 10, 11 invalid). CF2 2,140 hours (96.9%), 89 valid days (Aug 22, 23, 24 invalid). Wind 2,204 hours (99.8%). Both stations complete.
   - The work **agrees**
2. CF1 NO2: quarterly mean 5.0 ppb (Jul 5.2, Aug 4.5, Sep 5.4, from 5.35); highest hour 41.7 ppb at 06:00 LST Sept 17; 98th percentile daily maximum is the 2nd highest of 89 days, 29.9 ppb (Sept 14). CF2: mean 2.3, highest 9.0 (16:00 Sept 29), 98th percentile 6.9. All far below 100 ppb; trailing four-quarter means weighted by valid hours are 5.7 (CF1) and 2.7 ppb (CF2), against 53.
   - The work **agrees**
3. Dispatch conversion: hour ending CDT minus 2 gives hour beginning CST (HE 11 = 09:00 LST). KRGS operated 907 hours in the quarter (Jul 398, Aug 199, Sep 310); offline Aug 10 to 21 for the planned outage.
   - The work **agrees**
4. CF1 downwind hours (192 to 252 deg, 1.0 m/s or more): 249 operating with mean gross increment 5.3 ppb, highest 27.3; 326 offline with mean 1.7 ppb. Block differences 2.77, 4.03, 3.52, 1.20 ppb weighted by 26, 89, 107, 27 operating hours give a plant contribution of 3.4 ppb, up from 2.5 to 2.8 in earlier operating quarters. CF2 downwind: 37 operating hours, mean +0.6, highest 6.1; 63 offline hours, mean -0.8.
   - The work **agrees**
5. Level 1 hours (gross increment 15 ppb or more): 9 in the quarter. July 6: 14th 16:00 (18.3), 15th 12:00 (15.8), 23rd 05:00 (16.6), 24th 06:00 (22.6), 27th 07:00 (15.4), 28th 06:00 (15.9). August 0. September 3: 2nd 06:00 (22.4), 11th 17:00 (18.7), 14th 06:00 (27.3).
   - The work **agrees**
6. Level 2 was reached in July, 6 hours against a limit of more than 4. No daily maximum reached 75 ppb. Six of the nine Level 1 hours fall at 05:00 to 07:00 LST and five of those six include unit starts, so the review should look at morning start timing and stacking of starts with light southwest wind and break-up of the night inversion.
   - The work **agrees**
7. The Sept 17 peak was not the plant. KRGS was offline from 17:00 Sept 16 until 09:00 Sept 17, wind was 0.4 m/s from 317 deg (sawmill side, not the plant side), temperature rose 2.2 deg C from 2 m to 10 m, and NO was 79.4 ppb, nearly twice NO2, which points to fresh local exhaust (buses, road traffic, sawmill) trapped under an inversion.
   - The work **agrees**
8. Ten highest CF1 hours: five occurred with KRGS operating and CF1 downwind (Sept 14 06:00, Jul 24 06:00, Sept 2 06:00, Jul 14 16:00, Sept 11 17:00). Five occurred with KRGS offline in near-calm inversions (Sept 17 04:00 to 07:00, Jul 10 19:00). Highest increment, 27.3 ppb, is below the modeled 38.6 ppb.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
