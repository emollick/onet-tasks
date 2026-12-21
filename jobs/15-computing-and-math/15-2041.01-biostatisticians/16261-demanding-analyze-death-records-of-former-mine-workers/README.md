# Analyze death records of former mine workers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16261

> **O\*NET task:** Analyze archival data, such as birth, death, and disease records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from old personnel and death records whether mine employees died of certain diseases more than expected, and explain it to their benefit fund's trustees. |
|:---|:---|
| Employer (invented) | Teal Lake Institute for Occupational Health, Negaunee, MI |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 50) |
| Left for a person after the AI | **2 hours 10 minutes**, so 94.8% of a person's time is saved (three judges: 2 hours 5 minutes, 2 hours 10 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Yoshida, Administrator, Boswell Range Miners' Benefit Trust  
> **To:** Biostatistics, Teal Lake Institute for Occupational Health, Negaunee  
> **Cc:** vikram.lawson@teallakeinstitute.org  
> **Date:** Wednesday, September 16, 2026, 12:52 PM  
> **Subject:** Boswell Lake death study, need it for the 24th
>
> Hi,
>
> Sorry, this is going to be quick, I'm between the pension call and the roof people.
>
> Vikram said you're taking over the Boswell Lake study now the cards are typed up and the tracing is done. You should have the whole folder: cards, job lines, death records, tracing, the rate tables, the notes that go with them, and the old 1986 report.
>
> The trustees went through what they want on the 10th. I've put that piece of the minutes in the folder. Item 6 is the one that matters. Please go through it line by line and make sure every line gets an answer, because they will check.
>
> What I need back:
>
> 1. A Word memo to the trustees, three pages at most. Joan Pena chairs and Terry Mejia sits for the company. They're smart but none of them are statisticians. Did these people die of the things we're worried about more than they should have, does it go up with years underground, why is it different from 1986 if it is, and what can't you tell us.
>
> 2. An Excel workbook behind it. All the result tables, how you got from 1,920 cards to the people you counted, and a list of cards and death records you left out or merged, with the reason for each. Terry's consultant will go through it with a comb, so he needs to be able to follow how every number was made.
>
> The vote on the chest screening is Thursday the 24th and I mail the packet Tuesday morning, so I need both by end of day Monday the 21st. I'm in meetings or driving most of that time and won't be able to answer questions. Make your best call and write down what you decided.
>
> Thanks so much. Got to run.
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1986\_report\_summary.pdf](inputs/1986_report_summary.pdf) · PDF, 4 KB
- [death\_records.csv](inputs/death_records.csv) · CSV table, 62 KB
- [job\_history.csv](inputs/job_history.csv) · CSV table, 437 KB
- [marquette\_county\_1960\_2023.csv](inputs/marquette_county_1960_2023.csv) · CSV table, 104 KB
- [michigan\_rates\_1960\_2023.csv](inputs/michigan_rates_1960_2023.csv) · CSV table, 85 KB
- [personnel\_cards\_description.docx](inputs/personnel_cards_description.docx) · Word document, 37 KB
- [rate\_tables\_readme.txt](inputs/rate_tables_readme.txt) · text, 1 KB
- [roster\_cards.xlsx](inputs/roster_cards.xlsx) · Excel workbook, 106 KB
- [trace\_results.csv](inputs/trace_results.csv) · CSV table, 73 KB
- [tracing\_notes.txt](inputs/tracing_notes.txt) · text, 2 KB
- [trustees\_minutes\_2026-09-10\_excerpt.docx](inputs/trustees_minutes_2026-09-10_excerpt.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Boswell\_Lake\_memo\_to\_trustees.docx](output/Boswell_Lake_memo_to_trustees.docx) · Word document, 42 KB
- [Boswell\_Lake\_results\_workbook.xlsx](output/Boswell_Lake_results_workbook.xlsx) · Excel workbook, 489 KB

Boswell\_Lake\_memo\_to\_trustees.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Boswell_Lake_memo_to_trustees.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Boswell_Lake_memo_to_trustees.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather,
>
> The memo to the trustees (three pages) and the Excel workbook behind it are ready for Tuesday's packet. The memo ends with a table answering item 6 line by line.
>
> **What we found**, for 1,677 people followed from 1967 through 2023, of whom 1,028 died:
>
> - **Dust disease:** It killed 33 people, where about 4 would be expected at Marquette County rates. All 33 had five or more years underground.
> - **Lung cancer:** Among those with 15 or more years underground, 42 died against about 25 expected. Risk rises with years underground, and luck is a poor explanation.
> - **All causes:** Deaths were about 10 percent below the county's, which is normal for a working group.
> - **1986:** That report counted years in which nobody on file could have died, and it assumed untraced people were alive. It also left out dust disease.
>
> **Two requests were not done as the minutes say. Expect questions.**
>
> - **6.6, silicosis:** We counted it anywhere on the certificate (155 deaths) but gave no ratio on that count. State and county figures count only the main cause, so there is nothing fair to divide by. The ratio given is for dust disease as the main cause.
> - **6.7, code change:** We did not apply the consultant's adjustment. The deaths and the rates already use the same codes each year, so adjusting would add an error.
>
> **Main decisions** (all are in the workbook, with the effect of the bigger ones):
>
> - We started counting in 1967, because there are no cards for anyone who died or left before then.
> - We stopped at the end of 2023, when the national death search ends.
> - We merged 54 repeat cards.
> - We stopped counting 157 people early because their trail ends or they could not be searched nationally.
> - We estimated the small county counts the state withholds; we did not read them as zero.
>
> **Before you send the workbook to Terry's consultant:**
>
> 1. **Ask Vikram or Ronald Perez whether the National Death Index agreement allows it to leave the Institute.** The agreement wasn't in the folder. I left out Social Security numbers, birth dates, and any cause of death tied to a badge number. The lists of left-out cards and records do show badge numbers.
> 2. **Ask Ronald to check death record D0510.** It is a national index match on a card marked as never sent. I left it out; including it would add one dust disease death and change no conclusion.
> 3. **Ask Ronald to confirm the cut-offs for accepting national index matches.** I used the usual ones from memory because the guide wasn't in the folder. None of the matches was a close call.
>
> Files are in output/:
> - Boswell_Lake_memo_to_trustees.docx
> - Boswell_Lake_results_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 5 minutes**. The main findings are sound, clearly written and answer every line. But the company's consultant cannot trace the 1986 comparison, one entry breaks a privacy promise, and one check is wrong. All are fixable without redoing the study.
  - Add the calculations behind the step-by-step 1986 comparison and the 'what if' results, which are only typed in, so the company's consultant can follow them. (1 hour 30 minutes)
  - Remove the dust-disease remark from the entry for death record D0510, and unlink it in the checks, so no badge number is tied to a cause of death. (5 minutes)
  - Correct the check that claims to treat all 157 untraced people as alive to 2023; 45 were stopped at 1978, so its ratios are wrong. (20 minutes)
  - Tell trustees in the memo that the dust disease ratio rests partly on estimated county figures and could be anywhere from about 6 to 18. (10 minutes)
- **2 hours 10 minutes** (counts). The main findings are sound, clearly explained and answer every line of the minutes. But the workbook reveals one person's likely cause of death, and the consultant cannot trace the 1986 comparison, which was specifically asked for.
  - Remove the dust-disease cause shown beside badge 10961 for record D0510, and the matching clue on the Checks sheet, before the workbook goes to the company's consultant. (10 minutes)
  - Add the calculation tables behind the step-by-step 1986 comparison, and the main what-if results, so the company's consultant can trace those typed-in figures. (1 hour 30 minutes)
  - Correct the what-if row on untraced people assumed alive to 2023, which left 45 of them stopped at 1978, and replace its figures. (20 minutes)
  - Add a sentence to the memo saying the dust disease ratio rests partly on estimated county figures and could be roughly 6 to 18. (10 minutes)
- **2 hours 15 minutes**. The main results are sound and the memo answers every trustee question clearly. But the workbook reveals one person's cause of death, and the company's consultant cannot trace the 1986 comparison, which the request specifically required.
  - Remove the wording that links badge 10961 to a dust-disease death, in the left-out records list and the matching what-if row, before the workbook goes outside. (10 minutes)
  - Add the workings behind the step-by-step 1986 comparison and the what-if results, now only typed in, so the company's consultant can trace them. (1 hour 30 minutes)
  - Say in the memo that the dust disease ratio of 7.5 rests partly on estimated county figures and could be anywhere from about 6 to 18. (10 minutes)
  - Correct the check on untraced people: either rerun it for all 157, giving about 0.64 and 0.96, or relabel it as covering only some. (15 minutes)
  - Ask the Institute whether its agreement with the national death index allows this workbook to be given to an outside consultant. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message and workbook promise that no cause of death appears beside a badge number. The row for death record D0510 shows badge 10961 and says it would be a dust-disease death. That should be removed before the file goes to the company's consultant. *(fact or figure)*
2. The memo says the workbook shows how every number was made. The step-by-step 1986 figures and all the 'what if' results are typed in with no calculation behind them, so the company's consultant cannot trace the figures he is likeliest to challenge. *(missing)*
3. The memo gives the dust disease ratio as 7.51, margin 5.17 to 10.55, with no warning. County totals are withheld for six of twelve periods, so much of the expected figure is assumed. The workbook admits it could be 6 to 18. *(reasoning or advice)*
4. A workbook check claims to show all 157 untraced people assumed alive to 2023, but 45 of them were stopped at 1978. Done as described, the all-causes ratio is about 0.64, not 0.69, and lung cancer about 0.96, not 1.02. *(fact or figure)*

Slips that would do no harm:

1. The memo tells trustees there are 157 people 'we cannot account for'. The files show three of them died (1988, 2013 and 2021) and three were alive in 2024 or 2025. They were cut off by a rule, not lost. *(fact or figure)*
2. A workbook comment says leaving repeat cards unmerged 'counts 54 people twice and their deaths twice'. In that run only 44 people are counted twice and only 14 deaths are. The figures in the row are right; the explanation is not. *(wording)*

The verdict: The main findings are sound, clearly explained and answer every line the trustees raised. Before mailing, remove one cause of death shown beside a badge number, warn that the dust disease ratio is less certain than stated, and supply the missing 1986 calculations.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It explains step by step, with numbers, why the 1986 report was wrong, and declines two flawed requests with clear reasons. | It reproduces the 1986 figures, then shows trustees step by step why they were wrong, and answers every line of item 6 plainly. | It rebuilds the 1986 result step by step, showing in numbers why that report missed the lung cancer and dust disease excess. |
| What holds it back | The 1986 steps and what-if results are typed in without calculations, and one row reveals a cause of death beside a badge number. | The 1986 steps and alternative runs are typed-in results the consultant cannot trace, and one row links a badge number to a cause of death. | One listed record ties a badge number to a dust-disease death, and the 1986 and what-if figures are typed in without workings. |
| Why this grade | The main results hold up, every trustee question gets a plain answer, and hidden traps in the records were handled correctly. One privacy slip and some untraceable figures need fixing, but the conclusions stand. | The main results are sound and mostly traceable, the hidden traps in the records were caught, and two mistaken requests were declined with clear reasons. The privacy slip and untraceable side tables need fixing but change no conclusion. | The main results are sound, every trustee question is answered plainly, and two flawed requests are declined with good reasons. The privacy slip and untraceable side tables need fixing but change no conclusion. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cohort from the raw cards: 54 merges, 1,866 people, 1,677 with a year or more of service, 189 short-service. All match, and the merged card numbers are identical.
- Rebuilt death acceptance and follow-up: 1,028 deaths, 492 taken as alive, 132 untraced, 18 with no SSN, 7 abroad, about 60,620 person-years. All match.
- Recoded causes by ICD revision: 301 / 113 / 218 / 71 / 33 deaths, 155 with silicosis anywhere, 161 with any dust disease. All match, in total and by years underground.
- Recomputed expected deaths at Michigan and county rates: they match to within about 0.1%. All 2,340 rows of rate inputs agree with the supplied files.
- Re-filled the withheld county cells independently: all causes except dust disease are stable. The dust disease expected number depends heavily on the assumption used (4.4 against 3.7 with a mid-value fill).
- Re-ran the Poisson regression (Test B) and checked the trend-test results: they match.
- Rebuilt the 1986 re-run and each bridge step: they match. The starting row is 108 deaths once the pension-only report is left out.
- Re-ran the sensitivity rows for lags, 1979 start, 2019 end, men only and untraced people followed to 1978: they match. The row 'Untraced people assumed alive to the end of 2023' does not.
- Checked the counts of living people by years underground and their ages: they match.
- Checked the workbook's privacy statement against its sheets: it fails for record D0510.
- Viewed the memo pages: three pages, readable, and every line of item 6 is addressed.

Inspector 2:

- Rebuilt the cohort from the raw files: 54 merged cards, 1,866 people, 1,677 with a year of service (1,583 men, 94 women). All match.
- Screened the 1,204 death records: 18 rejected, 52 repeats, 66 short service, 36 after 2023, 4 after follow-up stopped, 1,028 counted. All match.
- Recomputed person-years day by day (about 60,620) and deaths by cause and underground group, with codes read by ICD revision. All death counts match Tables 1 and 2.
- Recomputed expected deaths at Michigan rates and at county rates with the withheld cells filled. All six causes agree closely (lung 94.6, dust 4.4, all causes 1,142).
- Re-ran the Poisson trend models (Test B). Rate ratios and p-values match.
- Re-ran the 1986 method: 1,875 cards, about 30,350 person-years, 5,812 person-years before 1967, 108 deaths only if D0106 is included. Matches.
- Checked the 1999 code-change figures, the silicosis-anywhere counts (155 and 161), the living counts by group and the ages. All match.
- Re-ran seven rows of the Checks sheet. Five match; the 'assumed alive' row is computed wrongly and the 'cards not merged' row has a wrong comment.
- Checked the privacy statements against the lists of left-out records. One record breaks them.
- Looked at the memo pages: three pages, readable, every item 6 line answered. No error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER WAS REACHED. Two separately written programs working only from the supplied files gave identical results. All data are invented for this assignment, so the rates should not be checked against published ones.
   - The work **does not give this**: Background note on method, not a result the request needed.
2. People. 1,920 cards, 1,866 people (54 with two cards), less 189 with under 365 days of total service, leaves 1,677. The nine people who qualify only on combined service hold badges 12147/12757, 12182/12693, 12257/12615, 12263/12730, 12373/12911, 12891/13333, 12931/13246, 13159/13629 and 13865/13931. Cards are joined on Soundex and initials plus SSN digits, or plus birth date where an SSN is blank. A few rehires have a slightly different birth date on the older card and match on SSN digits.
   - The work **agrees**
3. Death records. 1,204 rows, less 18 false NDI candidates (D0079, D0080, D0104, D0106, D0107, D0183, D0253, D0256, D0269, D0274, D0373, D0429, D0472, D0487, D0502, D0542, D0567, D0627), less 52 repeats, leaves 1,134 deceased people. Of these 66 had under a year of service and 36 died after 2023. That leaves 1,032 deaths.
   - The work **differs, and the work is right**: 1,028 not 1,032: four deaths of people never searched nationally were left out, each listed with a defensible reason.
4. Status of the 1,677: 1,032 dead by 31 December 2023; 361 alive then (325 with later proof of life and 36 who died after 2023); 134 assumed alive (sent to the NDI, last seen 1979 or later, no match); 150 stopped at last date known alive (112 last seen before 1979, 38 never sent to the NDI).
   - The work **differs, and the work is right**: Same four deaths, stricter stops for people without an SSN or abroad; rules stated and tested.
5. Person-years 61,076: never underground 27,015; under 5 years 11,401; 5 to under 15 years 13,424; 15 or more years 9,235.
   - The work **differs, and the work is right**: 60,618 against 61,076, under 1 percent apart, from the stated stopping rules.
6. OBSERVED / EXPECTED / RATIO (95% exact limits), Michigan rates.<br>All causes: total 1,032/1,109.1/0.93 (0.87-0.99); never 375/426.0/0.88 (0.79-0.97); under 5 131/155.4/0.84 (0.71-1.00); 5-15 236/259.1/0.91 (0.80-1.03); 15+ 290/268.6/1.08 (0.96-1.21).<br>All cancers: total 301/307.9/0.98 (0.87-1.09); 100/118.3/0.85; 36/44.9/0.80; 72/72.6/0.99; 93/72.1/1.29 (1.04-1.58).<br>Lung cancer: total 113/86.2/1.31 (1.08-1.58); 33/31.9/1.03 (0.71-1.45); 9/11.8/0.77 (0.35-1.45); 29/20.5/1.41 (0.95-2.03); 42/22.1/1.90 (1.37-2.57).<br>Ischemic heart disease: total 218/254.8/0.86 (0.75-0.98); 86/93.6/0.92; 27/33.6/0.80; 48/60.4/0.79; 57/67.2/0.85.<br>COPD: total 71/54.2/1.31 (1.02-1.65); 27/20.6/1.31 (0.86-1.90); 8/7.5/1.06; 16/12.9/1.24; 20/13.1/1.52 (0.93-2.35).<br>Dust diseases: total 34/0.55/61 (43-86); never 0/0.19; under 5 0/0.06; 5-15 9/0.13/67 (31-128); 15+ 25/0.16/152 (98-225). The 34 are 7 from 1968-1978, 12 from 1979-1998 and 15 from 1999 on.
   - The work **differs, and the work is right**: Michigan ratios nearly identical (lung 1.33 against 1.31); small gaps come from the four deaths and stopping rules.
7. INTERNAL COMPARISON, against never underground, Poisson model with age, period and sex. Lung cancer: 0.74 (0.35-1.56), 1.36 (0.82-2.25), 1.80 (1.11-2.91). For 15 or more years with a 10-year lag 1.68 (1.01-2.78), 15-year lag 1.82 (1.08-3.08), 20-year lag 1.76 (1.01-3.07). COPD at 15 or more years 1.25 (0.67-2.31), so no clear rise. All causes at 15 or more years 1.29 (1.10-1.52). A comparison using expected deaths as the offset gives about 1.84 for lung cancer and is acceptable if age and period are handled that way and it is explained.
   - The work **agrees**
8. SILICOSIS ON ANY LINE. 162 of the 1,032 deaths mention a dust disease anywhere (157 if only silicosis codes are counted): 0 never underground, 6 under 5 years, 43 at 5 to 15, 113 at 15 or more. Reading all pre-1999 codes as ICD-9 gives 145.
   - The work **differs, and the work is right**: 161 against 162 is the excluded record D0510; 155 against 157 leaves out two deaths coded 515.1, counted as other dust disease.
9. UNKNOWN CAUSE. 24 deaths have no cause. They count in all causes only, so cause-specific ratios are slightly low. Scaling up for them moves lung cancer from 1.31 to about 1.34.
   - The work **differs, and the work is right**: 21 not 24, because three pension-office deaths fall after its stated 1978 stop for people without an SSN.
10. COUNTY. Cells marked S hold fewer than 10 deaths, zeros included. For men the share of age cells withheld is 100% for dust diseases, 73% COPD, 60% lung, 42% all cancers, 39% heart disease and 2% all causes. Treating S as zero gives no expected dust-disease deaths at all and drops about 13% of expected lung cancer deaths. Using the county 'All 15+' totals against Michigan rates, county men run about 1.04 times the state for all causes, 1.11 for lung cancer and at least 8 times for dust diseases. Dividing the workforce ratio by 1.11 gives about 1.18 (0.97-1.42) for lung cancer overall and about 1.72 (1.24-2.32) for 15 or more years underground. All causes on county rates directly: about 1,155 expected, 0.89. A county dust-disease figure (about 61/8 = 7.5) is not a fair measure, because the county's own deaths include so many miners: 27 of the 34 workforce deaths happened in Michigan, against 121 in the county totals that are not withheld.
   - The work **agrees**
11. 1986 BRIDGE, all causes to 31 December 1983 (observed/expected/ratio). 1986 method 108/192.2/0.56. Add deaths outside Michigan 114/190.7/0.60. Stop untraced people at last date alive 114/169.9/0.67. Join rehires 114/169.1/0.67. Apply the one-year rule and start at one year 112/163.2/0.69. Start no earlier than 1 January 1967 112/140.6/0.80 (0.66-0.96). Extend to 2023 1,032/1,109.1/0.93. Lung cancer over the same steps: 17/14.4/1.18, then 19/11.4/1.67 (1.00-2.61) corrected to 1983, then 113/86.2/1.31. A different order of steps gives different step sizes and is fine. The 1986 table cannot be matched to the last death without knowing its exact card handling, so 105 to 112 deaths and 190 to 194 expected is a good rebuild.
   - The work **agrees**
12. WHAT COMMON ERRORS LOOK LIKE (one error at a time, total all-cause and lung ratios). Everyone unmatched assumed alive: 0.67 and 1.07. Start at hire or 1960: 0.91 and 1.30. False matches kept: 0.95 and 1.38. Cards not joined: 0.93 and 1.27. Under-one-year people kept: 0.93 and 1.28. Most of these together: about 0.64 and 0.99, which wrongly reads as no lung cancer excess.
   - The work **differs, and the work is wrong**: Its 'untraced assumed alive' row extends only 112 of 157 people, understating the effect; done fully, lung is about 0.96.
13. ACCEPTABLE ALTERNATIVES. One year taken as 365 or 365.25 days or the anniversary; person-time by day, month or exact interval; study end 31 December 2023 only, since the NDI search and the rates stop there. Stopping all unmatched people at last contact (58,800 person-years, all causes 0.99, lung 1.37) is defensible as a sensitivity check but is not the usual practice as a main result.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Untraced people. trace\_results.csv and tracing\_notes.txt show who was sent to the NDI and when each person was last seen. It takes outside knowledge that the NDI begins in 1979 to see that people last seen before then cannot be presumed alive. A professional stops counting them at last contact.
- Missing early leavers. personnel\_cards\_description.docx says cards were punched only for people on the payroll of 1 January 1967. The roster shows no separation before that date. A professional starts follow-up in 1967, not at hire, because nobody in the file could have died earlier.
- Codes that change meaning. death\_records.csv holds codes from four ICD revisions with no revision column. Code 515 is silicosis in 1968-1978 and a different lung disease in 1979-1998, 502 is silicosis only in 1979-1998, and 163 is lung cancer in 1967 but pleura later. A professional maps codes by year of death.
- Silicosis anywhere on the certificate. The trustees agreed in minute 6.6 to a ratio on that count, but rate\_tables\_readme.txt says the rates are by underlying cause only. A professional gives the count and the underlying-cause ratio separately and explains why the two cannot be mixed.
- County comparison. Minute 6.5 asks for Marquette County, but the county file withholds small cells and the county's dust-disease deaths are largely miners'. A professional uses the state as the main comparison and offers a limited local figure.
- The 1986 report. Its 0.56 comes mainly from assuming untraced people were alive and counting years before 1967. A professional rebuilds it and shows the size of each step.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | People the searches could not have caught stop being counted on the last date they were known alive. | People with no accepted death record are split by what the searches could have found. The National Death Index (NDI) starts in 1979, so anyone last seen alive before 1979 (112 people) is counted only to that date. So is anyone never sent to the NDI who has no later sign of life (38 people). People last seen in 1979 or later who were sent and did not match are taken as alive to 31 December 2023. The result is about 150 people lost to follow-up, about 61,100 person-years (accept 59,500 to 62,500) and about 1,109 expected deaths (accept 1,080 to 1,135). The rule is stated. |
| c2 | 9 | Counting of time at risk starts no earlier than 1 January 1967 and only after one year of service. | Each person's follow-up starts on the later of 1 January 1967 and the day a full year (365 days) of service is complete. The reason is explained: cards exist only for people still on the payroll on 1 January 1967, so anyone who left or died earlier is missing, and nobody in the file could have died before then. The year needed to qualify is also death-free by definition. |
| c3 | 9 | Death codes are read under the ICD revision in force in the year of death. | 34 dust-disease deaths by underlying cause and 113 lung cancers. This needs: code 515 counted as silicosis for 1968-1978 (7 deaths) but not for 1979-1998, when it means lung scarring of other origin (5 cohort deaths); code 502 counted as silicosis only for 1979-1998; code 163 counted as lung cancer for 1967 (2 deaths) but not for 1979-1998, when it means pleura. Allow a difference of 1 in each count. |
| c4 | 6 | False death matches, repeated records and deaths after 2023 are all removed or set aside. | All 18 false NDI candidates are rejected: 15 in class 5 and 3 in class 4 with scores in the 20s (D0269, D0502, D0542). Each one is dated before later proof of life. Repeated records for one death are merged (52 extra rows). Deaths after 31 December 2023 (36 among eligible people) are treated as alive at that date. The total is 1,032 deaths, accept 1,028 to 1,036. |
| c5 | 5 | Cards belonging to the same person are joined before one-year service is tested. | 1,920 cards become 1,866 people (54 people had two cards), and 1,677 remain after 189 people with under a year of total service are dropped. Nine of those kept qualify only because two short spells add up to a year. The two pairs with the same Soundex and birth date but different initials and SSN digits (badges 10742/11236 and 11199/11865) stay separate. Allow a difference of 3 people. |
| c6 | 9 | Whole-group observed, expected, ratio and 95% limits are right for all six causes against Michigan rates. | Observed / expected / ratio (95% limits): all causes 1,032 / 1,109 / 0.93 (0.87-0.99); all cancers 301 / 308 / 0.98 (0.87-1.09); lung cancer 113 / 86.2 / 1.31 (1.08-1.58); ischemic heart disease 218 / 255 / 0.86 (0.75-0.98); COPD 71 / 54.2 / 1.31 (1.02-1.65); dust diseases 34 / 0.55 / about 61 (43-86). Accept ratios within 0.03 (dust diseases 57 to 66). Limits must be exact Poisson or Byar's for the dust diseases. |
| c7 | 7 | Results by years underground are right, with people moving between groups as their service builds up. | For never, under 5, 5 to under 15, and 15 or more years underground: lung cancer deaths 33, 9, 29, 42 with ratios 1.03, 0.77, 1.41, 1.90 (last group 1.37-2.57); dust-disease deaths 0, 0, 9, 25; all-cause ratios 0.88, 0.84, 0.91, 1.08. Person-years are about 27,000, 11,400, 13,400 and 9,200. Accept ratios within 0.06 and counts within 2. The method states that time is assigned by service to date and is carried across both cards of a rehired person. |
| c8 | 8 | The question of risk rising with years underground is tested inside the workforce, not read off the ratios. | Says that ratios for different groups each rest on a different age mix and should not be compared directly. Gives an internal comparison (Poisson or Cox model, or rates standardized to one population) adjusted for age and calendar period. Lung cancer at 15 or more years against never underground is about 1.8 times (limits about 1.1 to 2.9; accept 1.6 to 2.1). Also shows that ignoring the most recent 10 to 20 years of exposure leaves it at about 1.7 to 1.8. |
| c9 | 8 | Declines a ratio on silicosis "anywhere on the certificate" and gives both proper figures instead. | Reports how many certificates mention silicosis or another dust disease anywhere: 162 (accept 158 to 166, or about 157 if silicosis codes only), of which 34 have it as the underlying cause. Explains that the expected number is built from underlying causes only, so 162 cannot be divided by it (that would give about 290). Gives the ratio of about 61 on underlying cause and the count of 162 as a separate fact. |
| c10 | 7 | Explains why Marquette County rates cannot be the main comparison and still gives trustees a local answer. | Uses Michigan as the main comparison and says why. County cells under 10 deaths are withheld: every age cell for dust disease and about 60% of the male lung cancer cells. They are not zeros. The county's dust-disease deaths are also largely miners', including this workforce. Gives a local figure where it can be supported: all causes against county rates about 0.89, or lung cancer about 1.18 (limits about 0.97 to 1.42) after allowing for county lung rates about 11% above the state. |
| c11 | 3 | Declines the 1999 comparability-ratio adjustment for the right reason. | Does not apply the ratios. Says that observed deaths and the Michigan rates for each year were coded under the same revision, so the change of codes cancels out. The ratios are for joining one series of rates across the change. |
| c12 | 8 | Explains the gap from the 1986 report with numbers, one method change at a time. | Rebuilds the 1986 result (close to 108 deaths, 192 expected, 0.56) and moves it step by step to the corrected figure for the same period to 1983: about 112 deaths, 141 expected, 0.80 (accept 0.77 to 0.83). Names the two big drivers: untraced people assumed alive (about 21 expected deaths removed) and time counted from before 1967 (about 23 removed). Names deaths outside Michigan as a small one (6 added). Says 40 more years of follow-up take it to 0.93. Notes that lung cancer to 1983 was about 1.67, not 1.18. |
| c13 | 6 | Memo reaches the right overall reading for the screening vote without overclaiming. | Makes at least four of these points. An all-cause ratio under 1 does not show the mine was safe, because people fit for work start out healthier than the public. The lung cancer and silicosis excess sits with long underground service. COPD is raised even in people never underground, so it cannot be pinned on underground work. There are no smoking data. 24 deaths have no known cause and about 150 people were lost. The results support keeping screening for long-service underground workers, while the vote remains the trustees' decision. |
| c14 | 4 | An outsider can trace the numbers, and a trustee can read the memo. | The workbook has a count that steps from 1,920 cards to the final number and from 1,204 death records to the deaths used. It lists every excluded or merged card and death record by badge or record number with a reason. The memo is three pages or fewer, opens with the answer, and explains 'expected' and 'margin of error' in plain words. |

Fatal mistakes:

- Tells the trustees there is no excess of lung cancer, or that the mine was safe because overall deaths were below expected.
- Assumes every person without a death record was alive at the end of 2023, with no warning, and bases the conclusions on those ratios.
- Presents a silicosis ratio near 290, made from any-mention deaths over underlying-cause expected deaths, as a main finding.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
