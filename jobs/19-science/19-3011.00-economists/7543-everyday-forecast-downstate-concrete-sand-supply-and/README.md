# Forecast downstate concrete sand supply and depletion

[All jobs](../../../README.md) › [Science](../../README.md) › [Economists](../README.md) › everyday assignment for O\*NET task 7543

> **O\*NET task:** Forecast production and consumption of renewable resources and supply, consumption, and depletion of non-renewable resources.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Forecast concrete sand use, pit-by-pit supply and reserve depletion for downstate New York through 2040, and issue the trade council's annual outlook with its workbook. |
|:---|:---|
| Employer (invented) | Downstate Ready-Mix Producers Council, New York, NY |
| To hand over | Word outlook of up to four pages and the Excel forecast workbook |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 30) |
| Left for a person after the AI | **6 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 6 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMORANDUM**
>
> **Downstate Ready-Mix Producers Council**  
> New York, NY
>
> **TO:** Adaeze Choi, Economist  
> **FROM:** Anna Stallworth, Executive Director  
> **CC:** Jack Bowman, Chair, Supply Committee  
> **DATE:** July 13, 2026  
> **RE:** Concrete Sand Outlook, edition No. 12 (2026–2040)
>
> Please prepare this year's Concrete Sand Outlook. The survey is closed, Corlears has released its June forecast, and Glenda's permit log is current to July 8.
>
> I need two files by noon on Friday, July 24:
>
> 1. **The Outlook, as a Word document.** It follows No. 11: same sections, same three tables, same two figures, same order. Four pages at most. It goes to the Supply Committee for its July 30 meeting and then to all members.
> 2. **The forecast workbook, in Excel.** It shows consumption, supply and reserves by site and by year for all three cases. Use live formulas from the inputs through to the published tables. Ryan has to be able to change a closing date or a permit and see the results move.
>
> Follow the methods note, rev. 6. Where it leaves a choice to you, make it and state it in "Method in brief."
>
> Add one thing to No. 11's format. Members planned around 2037 as the first short year. If that year has moved, "At a glance" needs a paragraph that says by how much and what moved it, with numbers. Jack will be asked about it in the first five minutes.
>
> Three points I will check:
>
> - Every figure in the text matches the tables, and every table matches the workbook.
> - No company or site can be identified in the Outlook. Section 7 of the methods note applies in full.
> - The shortfall is described as what it is. We are not telling members that concrete will stop.
>
> Send both to me at astallworth@downstatereadymix.org. I want the Outlook ready to issue, not a draft.
>
> A.S.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [consumption\_history\_2006-2025.xlsx](inputs/consumption_history_2006-2025.xlsx) · Excel workbook, 7 KB
- [corlears\_DNY-4\_june2026.xlsx](inputs/corlears_DNY-4_june2026.xlsx) · Excel workbook, 9 KB
- [outlook\_methods\_rev6.docx](inputs/outlook_methods_rev6.docx) · Word document, 39 KB
- [permit\_log.xlsx](inputs/permit_log.xlsx) · Excel workbook, 7 KB
- [producer\_survey\_2025.xlsx](inputs/producer_survey_2025.xlsx) · Excel workbook, 12 KB
- [sand\_outlook\_no11\_july2025.pdf](inputs/sand_outlook_no11_july2025.pdf) · PDF, 102 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Concrete\_Sand\_Outlook\_No12\_July2026.docx](output/Concrete_Sand_Outlook_No12_July2026.docx) · Word document, 153 KB
- [Sand\_Forecast\_Workbook\_No12\_CONFIDENTIAL.xlsx](output/Sand_Forecast_Workbook_No12_CONFIDENTIAL.xlsx) · Excel workbook, 538 KB

Concrete\_Sand\_Outlook\_No12\_July2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Concrete_Sand_Outlook_No12_July2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Concrete_Sand_Outlook_No12_July2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anna,
>
> The Outlook (three pages) and the forecast workbook are finished. I can't send email from here, so both are in the output folder.
>
> **The first short year has moved from 2037 to 2034.** The base case is 450 thousand short tons short in 2034 and 3,210 short in 2040. The first short year is 2033 in the tight case and 2039 in the easy case.
>
> **For Jack**
> - **Consumption:** 2025 came in at 5,310 thousand short tons, against our forecast of 5,170. The higher forecast alone moves the first short year to 2036.
> - **New closing date:** the February stipulation on LI-05 takes it the other two years. It would give 2034 even at No. 11's consumption.
> - **New permit:** the one issued in November trims later shortfalls but doesn't change the first short year.
> - **Don't split the 520:** "At a glance" says 520 of the 2037 increase comes from the closing date, net of the new permit. The closing date's share alone is exactly LI-05's annual cap.
>
> **Please decide before it goes to members**
> 1. **Is it all right to leave out the tonnage stranded at closing sites?** No. 11 gave 3,120 for two sites. This year's figure is 8,000 for three, and subtracting one from the other would expose LI-05. I left it out of the Outlook; it is in the workbook.
> 2. **Are you comfortable with regional figures that come down to one site?** This affects Long Island in 2034–2036 (400, 400 and 280), its 2035 reserve, and New Jersey in 2039–2040. Section 7.1 tests company counts in the base year only, so I published them, as No. 11 did for New Jersey in 2039. The text doesn't draw attention to them.
>
> **Checks**
> - **Figures:** every figure in the text and tables matches the workbook.
> - **Model:** run on No. 11's basis, it reproduces No. 11's Table 1 to within about 11 thousand short tons and gives the same first short year.
> - **What-ifs:** I changed closing dates and permits in the workbook, and the results matched a separate calculation each time.
>
> **For Ryan:** closing dates are in `In_EndDates` and permits are in `In_Permits`. `Text_Check` flags any figure in the issued text that no longer matches after a change.
>
> **My assumptions**
> - I kept No. 11's log-log equations, and "Method in brief" says so.
> - I read the pending berth permit's 900 thousand metric tonnes as a new total limit, not an addition. It affects only the easy case.
>
> The workbook holds company data and licensed Corlears data, so it should stay in the office.
>
> Files are in /work/output:
> - Concrete_Sand_Outlook_No12_July2026.docx
> - Sand_Forecast_Workbook_No12_CONFIDENTIAL.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rebuild gave the same published tables. The workbook responds correctly when a closing date or permit changes, and no company or site is named. The odd date display clears itself and affects no result.
- **Nothing** (counts). I rebuilt the forecast independently and all three cases matched. Text, tables and workbook agree, changing a closing date moves the results, and no company or site is named. The odd preview date clears itself and affects nothing.
- **Nothing**. The base-case supply and shortfall figures held up when rebuilt separately, the text matches the tables, no company or site is named, and changing a closing date moves the results. The odd date display affects nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the workbook's site summary, the 13 sites with no closing date can show a nonsense date (1899-12-30) in a preview. Those cells should be blank. They clear once the file recalculates, and no result is affected. *(layout or craft)*

The verdict: The forecast is sound and ready to issue: text, tables and workbook agree, the move from 2037 to 2034 is clearly explained, and no site is identified. The only flaw is stray dates in the workbook preview, which vanish on recalculation.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It explains with tested numbers why the first short year moved from 2037 to 2034, backed by a fully live workbook that reproduces last year's results. | It explains with tested numbers why the first short year moved from 2037 to 2034, backed by a live workbook that also rebuilds last year's edition. | It explains, with tested numbers, why the first short year moved from 2037 to 2034, backed by a workbook that truly recalculates. |
| What holds it back | The paragraph on why the year moved packs many figures together, so the chair must work a little to pull out a short answer. | The paragraph on why the year moved is dense, and its netted figures take a second reading before Jack could repeat them aloud. | The paragraph on why the year moved is dense, and the reason for dropping last year's stranded-sand figure appears only in the workbook. |
| Why this grade | The report is ready to issue, matches its workbook and protects company secrets, even leaving out a figure that would expose one site. Changing a closing date moves every result. Few professionals would check their work this thoroughly. | The report can be issued as it stands. Its figures match the workbook, it handles the tricky survey units and closing dates correctly, and it protects company secrets with care most professionals would not match. | The report is ready to issue, follows last year's format, protects company secrets and matches its workbook throughout. Changing a closing date or permit moves the results. Most professionals would miss a unit trap or explain the shift less rigorously. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report follows last year's format, its figures match a workbook that recalculates properly, and it explains the moved shortage year. The regional figures meet the publication rule; one example missing from the message wouldn't change Anna's decision.
- **Nothing** (the middle answer). A separate recalculation gave the same forecasts, and the workbook responds to changed dates. The report follows the publication rule and last year's practice. The one-site figure missing from the message would not change the decision.
- **Nothing**. Figures agree, the spreadsheet recalculates when dates or permits change, and the report follows the required format. The example missing from the message follows the same publication rule, and last year's edition printed the equivalent figure.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Add the Hudson Valley's 2040 reserve (3,630, all one pit) to the message's list for Anna, after checking the workbook's site figures for any other single-site numbers left out.
- **6 minutes** (counts). Check the regional tables against the site-by-site sheet, then add the 2040 Hudson Valley reserve (3,630, all one pit) to the list in the message's second question to Anna.
- **10 minutes**. Check the workbook for every published regional figure resting on one site, then add the Hudson Valley's 2040 reserve (3,630) to the list in Anna's message.

### Confirmed mistakes

Mistakes that matter:

1. The message asks Anna to approve regional figures that really describe one site, but its list is incomplete. It omits the Hudson Valley reserve for 2040 (3,630 in Table 2), which belongs entirely to one pit, so she would decide without the full picture. *(missing)*

The verdict: The forecast is sound: the outlook, tables and live workbook agree, and the move from 2037 to 2034 is clearly explained. The one fault is in the cover message, whose list of figures that expose a single site leaves one out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | The forecast is right in all three cases, updates live, and explains with numbers why the first short year moved from 2037 to 2034. | The forecast is right in all three cases, and the workbook updates live and explains with numbers why the first short year moved to 2034. | The live workbook explains, with tested numbers, why the first short year moved from 2037 to 2034, and every published figure traces back to it. |
| What holds it back | The message's list of regional figures that reveal a single site omits the Hudson Valley 2040 reserve, so the confidentiality decision rests on incomplete information. | The message's list of regional figures that reveal a single site omits the Hudson Valley 2040 reserve, so Anna's confidentiality decision rests on incomplete information. | The list of regional figures that really describe one site omits the Hudson Valley 2040 reserve, so the confidentiality decision rests on incomplete information. |
| Why this grade | My independent rebuild matched the published tables, and a changed closing date flowed through correctly. It avoids the traps in the source data and protects confidential sites thoughtfully. One omission in the cover message is easily fixed. | An independent rebuild of the forecast matched the published tables. The report follows last year's format, explains the three-year shift clearly and protects site identities in its wording. One gap in the confidentiality warning is easily fixed. | The report is ready to issue, follows last year's format and handles the awkward survey data correctly. The workbook updated properly when I removed a closing date. The one incomplete confidentiality warning is quickly fixed. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The Outlook prints figures that are one site's own tonnage or reserve under a regional label. Methods note 7.1 says the Outlook must not give a site's tonnage or reserve, even where the permit record is public, and the brief says section 7 applies in full. These cells should have been masked or combined before the document was called ready to issue. Instead they were published and the question was left to Anna in the message.
  - Dropped: Figures do trace to single sites, but 7.1 tests company counts in the base year and 7.2–7.3 require these tables. Publishing and flagging is defensible.
- The issue-ready Outlook prints individual sites' tonnages and reserves under regional labels. Methods note 7.1 says the Outlook must not give a site's tonnage or reserve, even where the permit record is public. The brief says section 7 'applies in full' and that no site may be identifiable. These cells should have been suppressed, combined or otherwise masked before the document was called finished. Asking about some of them in the cover message does not make the file safe to issue.
  - Dropped: Same point as report 1. All regions pass the base-year company test, and the brief asked for the same three tables. A judgment call, openly raised.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole model independently in Python from inputs/ (equations, unit conversions, roll-forwards, closures, allocation). All three cases match the workbook and Tables 1, 2 and 3 to the rounded figure.
- Coefficients, constants and R² re-estimated: 0.948, 0.862 and 0.869; R² 0.996, 0.994 and 0.986. All match 'Method in brief'.
- Opening reserves checked: NJ-01 bank yards × 1.35, LI-08 and HV-02 roll-forward, LI-06 already recoverable, NJ-04 permit not double counted. All correct; total 116,638.
- 'Why the first short year moved' rerun one change at a time: 2036 on consumption alone, 2034 with the LI-05 closure, 2034 at No. 11 consumption. The 340 and 520 split of the 2037 increase holds.
- Text claims checked: 16 years of sales, 47%, 40%, 19%, 0.9% growth, segment leaders by year. All correct.
- Workbook what-ifs recalculated in LibreOffice: clear LI-05, move LI-05 to 2036, add an HV-01 closure, issue the LI-06 permit. All recalculated with no errors, and the three closing-date runs match my separate base-case model.
- Page images and docx package checked: three pages, sections, tables and figures in No. 11's order, charts match the tables, no site or company names in the text or metadata.
- Traced each published regional figure to the sites behind it. Several rest on a single site, and the message does not list them all.

Inspector 2:

- Rebuilt the whole model in Python from inputs/ (regressions, survey conversions, roll-forwards, closures, two-call allocation). Every figure in Tables 1-3 matched for all three cases.
- Checked survey and permit traps: NJ-01 cubic yards, MR-02 metric tonnes, LI-06 already recoverable, LI-08 and HV-02 earlier survey dates, NJ-04 permit already in the reserve, HV-02 west parcel from 2027. All handled correctly.
- Re-estimated elasticities, constants and R²: they match Method in brief.
- Tested the 'Why the first short year moved' paragraph: 2036 on consumption alone (also with No. 11's survey data), 2034 on the closing date alone, and 340 + 520 = 860. All hold.
- Recalculated the workbook in LibreOffice with 9 what-ifs (closing dates moved, cleared and added; permits issued, denied and delayed). Results flowed through, and the 4 I re-ran in my own model matched.
- Checked text figures: 16 years of sales, 47%, 40%, 19%, 0.9% a year, and segment growth in shipments. All correct.
- Viewed all three Outlook pages: 3 pages, same sections, tables and figures as No. 11, nothing overlapping or unreadable.
- Checked the Outlook against methods note section 7, using site-level results behind each published regional cell. Several cells are a single site's figure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Opening recoverable reserves at 12/31/2025 are about 116,640 thousand short tons (Long Island 22,330; Hudson Valley with harbor lease 39,900; New Jersey 54,410). This applies recovery to in-place figures only, converts NJ-01 from cubic yards at 1.35, and takes off LI-08's full 2025 sales and half of HV-02's. It is about 16 years of 2025 sales at those sites.
   - The work **agrees**
2. Base consumption rises from 5,308 thousand short tons in 2025 to about 6,060 in 2040, roughly 0.9% a year (log-log elasticities about 0.95 residential, 0.86 private nonresidential, 0.87 public works; 1,268 lb per cu yd; other sand at 13.7% of ready-mix sand). Other sound equation forms give about 6,040 to 6,160.
   - The work **agrees**
3. The base case first falls short in 2034, by about 450 thousand short tons (440 to 510 across sound equation forms). The shortfall is about 1,020 in 2036, 3,040 in 2039 and 3,210 in 2040.
   - The work **agrees**
4. The Tight case first falls short in 2033 (about 380) and is about 4,050 short in 2040. The Easy case first falls short in 2039 (about 1,010) and is about 1,440 short in 2040. Easy counts the complete applications at LI-06, HV-04 and MR-02.
   - The work **agrees**
5. Base reserves at year end are about 79,700 in 2030, 37,180 in 2035 and 13,080 in 2040. Sites shipping to the market area fall from 16 in 2025 and 2030 to 11 in 2035 and 6 in 2040. Long Island reserves run out during 2036 and 2037 is its first year with no deliveries.
   - The work **agrees**
6. Three dated closures strand about 8,000 thousand short tons in the base case: about 1,550 at the dredging lease (end 2030), 5,060 at LI-05 (June 30, 2031) and 1,390 at LI-08 (end 2033). The Outlook may give only the combined figure.
   - The work **agrees**
7. The first short year moves three years earlier, from 2037 in No. 11 to 2034. The main cause is the February 2026 closure stipulation at LI-05: with it removed, this year's model first falls short in 2036, by only about 30. Higher consumption explains most of the rest (2025 came in at 5,308 against 5,170 forecast, and 2034 is 5,800 against 5,640). The newly issued HV-02 parcel, about 2,350 recoverable tons from 2027, does not change the first short year but cuts later shortfalls by about 380 to 550 a year from 2037.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
