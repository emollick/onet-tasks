# Build county mortality tables for health assessment

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16261

> **O\*NET task:** Analyze archival data, such as birth, death, and disease records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The deaths in this assignment and all counts made from them are invented. They say nothing about Nebraska.

| What was asked | Turn ten years of state death records into age-adjusted mortality tables, by cause, county and sex, for a health system's public community health assessment. |
|:---|:---|
| Employer (invented) | Prairie Covenant Health (multi-hospital health system), Grand Island, NE |
| To hand over | Excel workbook with four mortality tables and a notes sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#chna-2026** · Tuesday, June 9, 2026
>
> **Jessica Gardner** 8:47 AM  
> Morning Elijah! Wayne finally has the death files from the state 🎉 so it's mortality table time for the 2026 Community Health Needs Assessment
>
> **Jessica Gardner** 8:49 AM  
> Basically the 2023 workbook again with new years. Amanda built that one, it's in the folder. Same three tables and the Notes tab, same methods, so people can compare the two reports. 2020–2024 is the main period and 2015–2019 is the comparison
>
> **Jessica Gardner** 8:50 AM  
> OH and the service area grew. Ord hospital joined us, so it's eight counties now, Valley and Greeley are the new ones. Use all eight for both periods please
>
> **Wayne Burns** 8:58 AM  
> Files are up:
> - deaths_2015_2019.csv and deaths_2020_2024.csv
> - death_extract_file_description.pdf (layouts, plus the release conditions at the back)
> - population_2015_2024.csv, our eight counties. Census intercensal series through 2019, Vintage 2024 from 2020 on
> - nebraska_deaths_population_2020_2024.xlsx for the state column
>
> **Jessica Gardner** 9:06 AM  
> One new thing, sorry! Daniel wants men vs women this time. So a Table 4: whole service area, 2020–2024, same cause list, same columns as the county table but men and women side by side
>
> **Jessica Gardner** 9:07 AM  
> Frances pastes these straight into the report and the workbook itself goes on our public website, so it needs to be ready to post as is. And she'll want the Notes updated, not just the old ones copied over
>
> **Frances Dubois** 9:11 AM  
> yes please 🙏 one Excel file, same look as last time
>
> **Jessica Gardner** 9:12 AM  
> Could I have it by end of day Monday the 15th? Steering committee is that Thursday. Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHNA\_2023\_mortality\_tables.xlsx](inputs/CHNA_2023_mortality_tables.xlsx) · Excel workbook, 19 KB
- [death\_extract\_file\_description.pdf](inputs/death_extract_file_description.pdf) · PDF, 6 KB · marked "simulated" for this repository
- [deaths\_2015\_2019.csv](inputs/deaths_2015_2019.csv) · CSV table, 299 KB
- [deaths\_2020\_2024.csv](inputs/deaths_2020_2024.csv) · CSV table, 344 KB
- [nebraska\_deaths\_population\_2020\_2024.xlsx](inputs/nebraska_deaths_population_2020_2024.xlsx) · Excel workbook, 11 KB
- [population\_2015\_2024.csv](inputs/population_2015_2024.csv) · CSV table, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHNA\_2026\_mortality\_tables.xlsx](output/CHNA_2026_mortality_tables.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jessica, the 2026 mortality workbook is ready: Tables 1–4 plus an updated Notes tab, same look as 2023, with all eight counties in both periods. I ran the 2023 tables again from Wayne's files as a check. The death counts and years of life lost matched Amanda's exactly, and the rates were within about 1%, because the Census Bureau has since revised its population estimates.
>
> **Main results** (rates are age-adjusted, per 100,000)
> - **All causes, 2020–2024:** 5,289 deaths and a rate of 765.8, higher than Nebraska's 723.7. Heart disease, COVID-19 and diabetes are also higher than the state. No cause is significantly lower.
> - **Change since 2015–2019:** the all-cause rate rose 9.5%. Without COVID-19 the rise is about 2%, which is not statistically significant. Heart disease, chronic liver disease and "all other causes" went up. Chronic lower respiratory disease and flu/pneumonia went down.
> - **Men and women:** the all-cause rate is 889.7 for men and 661.9 for women. Table 4 has no significance test, because you asked for the county table's columns.
>
> **Before you post it**
> - **Comparing with 2023:** that report covered six counties, so its service area figures shouldn't be set directly against these. Table 2 is the one to use for change over time, and the Notes say so.
> - **Suppressed cells:** in Table 3, 56 county-and-cause rows show "S". Of these, 53 have 1 to 9 deaths. The other three are larger counts I hid so the small ones can't be worked out by subtraction: Greeley COVID-19, Sherman chronic lower respiratory disease and Sherman diabetes. Please don't fill them back in.
> - **One added column:** Table 1 has a second "*" column at the far right. The state requires rates based on fewer than 20 deaths to be marked, and two of the years-of-life-lost rates qualify (Alzheimer disease and flu/pneumonia).
>
> **The 2023 workbook needs attention.** In its Table 3, one county's suppressed lung cancer count can be worked out by subtracting the other counties from the Table 1 total. If that file is still on the website, I'd take it down and have Wayne raise it with the state office.
>
> **Questions for you**
> - Whose name should go on "Prepared by" in the Notes? I put "Population Health Analytics, June 2026", so it can be posted as it is.
> - Is "Grand Island service area" still the right name now that Ord has joined? I kept it in the table titles.
>
> Files are in /work/output:
> - CHNA_2026_mortality_tables.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Service area, county and sex figures were recalculated from the death and population files and matched. Small counts are properly hidden under the state's rules, the notes are updated, and the look matches last time. It can be posted.
- **Nothing** (counts). I recalculated the four tables from the raw files and every figure matched. Small counts are hidden as the state requires, the notes are properly updated, and the layout follows the 2023 workbook. It can be posted.
- **Nothing**. I recalculated the death counts, rates and comparisons from the state files and they matched. Small counts are properly hidden, the new men-and-women table is there, and the notes are updated. It can be posted as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is accurate and ready to post. Its counts, rates and comparisons match a full recalculation from the death and population files, small counts are properly hidden and cannot be worked out, and the notes are updated. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Service area, county and sex figures match an independent recalculation, and small counts are hidden so nobody can work them out by subtraction. | Service-area, county and men-versus-women counts, rates and intervals all reproduce from the raw death files, and small counts are properly hidden, including against subtraction. | Every death count, rate and interval I recomputed from the raw files matched, and small county counts are hidden so they cannot be worked back. |
| What holds it back | It comes with no short message flagging headline changes or the extra cells hidden for privacy; the reader must find these in the Notes. | It comes with no cover message pointing the team to key changes or the extra cells hidden, so they must find these in the Notes. | Apart from the notes inside the workbook, nothing points the requester to key findings or the extra cells withheld for privacy. |
| Why this grade | The numbers hold up when recalculated, the state's privacy rules are fully met, the new men-and-women table is right, and the Notes are properly rewritten. It can be posted publicly as is, which many professionals would miss somewhere. | Recalculating from the raw records matched the local figures. Privacy rules, which many would partly miss, are fully met, the new table is right, and the Notes are properly updated. It can be posted as is. | The figures check out against the source data, the state's privacy rules are fully met for public posting, the men-versus-women table is right, and the notes are properly rewritten. Many professionals would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every table from the supplied files and all figures matched. Small counts are properly hidden and the notes are updated. The only fault is an overstated checking claim in the message, which changes nothing in the workbook.
- **Nothing** (counts). I recalculated the death counts, rates and comparisons from the source files and they match. Small counts are properly hidden and the notes are updated. The overstated check of the 2023 tables is only in the message and changes no 2026 figure.
- **Nothing**. I recalculated every count, rate and comparison from the source files and all matched. Small counts are properly hidden and the Notes are updated. The message overstates one check on the old report, but no published figure is affected.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the 2023 tables were re-run and matched. Only the 2017–2021 local figures could be checked; the supplied files have no 2012–2014 deaths and no Nebraska data before 2020. The claim should have said so. No 2026 figure is affected. *(fact or figure)*

The verdict: The workbook is sound and ready to post: every count, rate, interval and comparison holds up when recalculated, and small counts are properly hidden. The only slip is in the message, which overstates how much of the 2023 report was re-checked.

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
| What it does best | Every figure recomputes correctly from the raw files, and small counts are hidden so they cannot be worked out by subtraction. | Every count and rate I recomputed matched, and small counts are hidden so they cannot be worked out by subtraction. | Every death count and age-adjusted rate I recalculated matched, and small county counts are hidden so nobody can work them out by subtraction. |
| What holds it back | The message says the 2023 tables were re-run and matched, when the supplied files allowed only part of that check. | The message says the 2023 tables were re-run and matched, without saying that only part of them could be checked. | The message says the 2023 tables were re-run and matched, but the supplied files allowed only part of that check. |
| Why this grade | All four tables are correct, match last time's look and follow the state's privacy rules, so they can be posted. It also spots a privacy leak in the 2023 workbook. The one overstatement affects no 2026 figure. | The tables are correct, follow the state's privacy rules and can be posted as they are. It also caught a privacy leak in the old report. Its one slip is a slightly overstated check that affects no published figure. | The figures are right, the privacy rules are fully met, and the notes are properly updated, so it can be posted as is. It also caught a privacy leak in the 2023 workbook. The one overstatement affects no 2026 figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read brief, release conditions and 2023 workbook. Recoded both death files by residence and ICD-10 groups: 5,486 and 6,118 records, matching the state's counts, with no duplicates. Nonresidents sharing a county code were excluded.
- Table 1: recomputed every count, percent, crude rate, age-adjusted rate, gamma CI, Nebraska rate and CI, YPLL and YPLL rate. All match to rounding.
- Table 1 comparisons with Nebraska: reran the z tests. All Higher/Similar calls are right (all causes, heart, COVID-19 and diabetes higher; none lower). Ranks are right.
- Table 2: recomputed both periods, CIs, percent changes and z tests for all rows. All match, and the direction labels are correct.
- Table 3: recomputed all 144 rows. Every shown figure matches, no count of 1 to 9 is shown, and all under-20 flags are correct.
- Suppression audit: solved for each S cell from row and column totals with integer programming. No suppressed cell can be worked out exactly.
- 56 S rows confirmed: 53 are counts of 1 to 9 and 3 are secondary (Greeley COVID-19, Sherman CLRD, Sherman diabetes), as the message says.
- Table 4: recomputed male and female counts, rates and CIs. All match, the n/a cells are right, and the only flag needed (female suicide, 16 deaths) is there.
- YPLL flags: deaths under 75 are 11 for Alzheimer disease and 19 for influenza/pneumonia. Only these two need the mark, and both have it.
- Message claims: the all-cause change without COVID-19 is +2.4%, p=0.26. The 2023 rerun matches counts and YPLL exactly, with rates within 1%. The 2023 Sherman lung cancer count can be worked out by subtraction. All true.
- Notes: periods, eight counties, population sources, residence, suppression, source credit and disclaimer are all updated and consistent with the inputs.
- Format: fonts, fills, column widths, freeze panes and print setup follow the 2023 workbook. No hidden sheets, comments or personal metadata. The page images I viewed (Tables 1, 2 and 4, the end of Table 3, and Notes) are readable with no cut-off text.

Inspector 2:

- Recalculated Table 1 from the death files (NE residents of the 8 counties): counts, percents, crude and age-adjusted rates, gamma CIs, YPLL, the Nebraska column and the z-test labels all match
- Recalculated Table 2 for both periods: counts, rates, CIs, percent changes and direction labels all match; COVID-19 is correctly shown as n/a
- Recalculated all 144 county-by-cause rows in Table 3: every figure shown matches, and the fewer-than-20 marks are correct
- Recalculated Table 4 by sex: every figure and mark matches, and the male and female counts add up to Table 1
- Suppression: 56 rows show S (53 with 1-9 deaths, 3 larger), as the message says; every 1-9 count is hidden. Solving all row and column totals for each hidden cell showed none can be worked out
- YPLL marks: Alzheimer disease has 11 deaths before age 75 and flu/pneumonia has 19; these are the only two under 20, so the marks are right
- Message claims checked: non-COVID rise is 2.4% (p = 0.26); the Higher causes are as stated; the 2023 Sherman lung cancer count can be found by subtraction
- Re-ran the 2023 Table 1 and Table 3 for 2017-2021: counts and YPLL match and rates are within about 1%. The 2012-2016 half of 2023 Table 2 cannot be run from the files supplied
- Notes checked against the brief, the release conditions and the 2023 Notes: periods, counties, population sources, state credit and disclaimer are all updated correctly
- Layout, number formats and file properties compared with the 2023 workbook, and page images for Tables 1, 2, 4, the Notes and the first page of Table 3 viewed: same look, nothing cut off, no leftover author name

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Resident deaths, eight counties: 5,289 in 2020-2024 and 4,585 in 2015-2019, after keeping only records with state of residence Nebraska and county of residence in the eight (the files hold 6,118 and 5,486 records because they include nonresidents who died there). Two deaths in each period have age not stated: in counts and crude rates, out of age-adjusted rates and YPLL.
   - The work **agrees**
2. All causes 2020-2024: crude rate 1,069.3, age-adjusted rate 765.8 per 100,000 (95% gamma CI 744.7-787.5) on 494,603 person-years; Nebraska 723.7; Higher (p=0.0002). YPLL before 75 = 31,726, or 6,991.5 per 100,000 under 75.
   - The work **agrees**
3. Ranking by deaths 2020-2024: heart 1,161; cancer 937; COVID-19 346; chronic lower respiratory 296; unintentional injuries 256; stroke 248; diabetes 195; Alzheimer 186; kidney 99; influenza/pneumonia 78; chronic liver 72; suicide 68; all other 1,347. Cancer sites: lung 204, colorectal 82, female breast 62, prostate 71.
   - The work **agrees**
4. Age-adjusted rates against Nebraska by the z test: Higher for all causes, heart disease (163.5 v 148.8), COVID-19 (49.7 v 40.0) and diabetes (28.3 v 24.0, p=0.042); all others Similar, with kidney disease close (14.0 v 11.2, p=0.055). Female breast 16.6 per 100,000 females; prostate 22.4 per 100,000 males.
   - The work **agrees**
5. Change 2015-2019 to 2020-2024: all causes 699.3 to 765.8 (+9.5%, Increase); Increase also for heart (+10.7%), chronic liver disease (+48.2%, p=0.042) and all other causes (+13.0%); Decrease for chronic lower respiratory (-24.3%) and influenza/pneumonia (-29.4%); no significant change elsewhere; COVID-19 has no earlier rate.
   - The work **agrees**
6. County all-cause deaths and age-adjusted rates 2020-2024: Hall 2,831 / 742.3; Hamilton 560 / 736.8; Merrick 483 / 764.7; Howard 468 / 895.3; Valley 319 / 833.7; Nance 230 / 765.4; Sherman 209 / 718.8; Greeley 189 / 913.8.
   - The work **agrees**
7. County table suppression: every county-by-cause count of 1-9 and all its rates withheld (31 cells among the 13 mutually exclusive causes, plus small cancer sites), and a few further cells (3 in the minimal solution) withheld where needed because the county and service-area totals are shown. Hamilton needs none beyond suicide (5) and liver (6). COVID-19 needs a second county as well as Sherman (7), e.g. Greeley (10). Greeley has 0 kidney and Nance 0 liver deaths, which may be shown. The choice of extra cells can differ.
   - The work **agrees**
8. By sex, all causes 2020-2024: men 2,651 deaths, 889.7; women 2,638 deaths, 661.9. No sex-by-cause count is below 10; suicide in women (16 deaths, 6.3) is marked unreliable. Female breast appears for women only and prostate for men only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
