# Build a weekly branch labor and overtime workbook

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16144

> **O\*NET task:** Create business intelligence tools or systems, including design of related databases, spreadsheets, or outputs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel tool that lets five security-guard branch managers pick a week and see overtime, billing and margin against targets, refreshed weekly by pasting in extracts. |
|:---|:---|
| Employer (invented) | Alvarado Protective Services, Inc. (contract security), Los Angeles, CA |
| To hand over | Excel workbook (.xlsx) with branch page, region page, data tabs, load checks and how-to tab |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Foster  
> **To:** Thuy Tanaka  
> **Date:** Tuesday, October 20, 2026, 9:14 AM  
> **Subject:** Labor tool for the LA branches
>
> Hey Thuy,
>
> Got a build for you. The five LA branch managers are still getting raw payroll dumps every Monday and doing their own math on overtime, and no two of them get the same answer. Diane wants one workbook they all use. Her email is attached and it's pretty clear about what goes on the two pages, so go with that.
>
> What you've got:
>
> - timekeeping hours and billing lines, 13 weeks each, through week ending 10/15
> - the site master (sites and branches)
> - the Finance definitions doc. Please use those formulas and targets as written, since that's the argument we're trying to end
> - Diane's email
>
> It needs to be a plain Excel file. The managers don't have Power BI licenses, and IT strips macros, so no .xlsm. Everyone's on desktop Microsoft 365.
>
> Crystal will add each new week from the same two extracts, same columns, underneath what's already there. She'll paste over the site master when Contract Admin sends a new one. Leave room for a full year of weeks, and it should all just pick up the new stuff without anybody editing formulas. A short how-to tab for her would be great.
>
> Send me the one .xlsx with the 13 weeks loaded, set to week ending 10/15 so I can flip through the branches. How you lay it out is up to you. Just keep it easy to read, these folks are looking at it between site visits.
>
> Friday would be perfect. Crystal loads 10/22 on Monday and Diane wants it on screen for her Tuesday call.
>
> Thanks!  
> Rosemary
>
> Rosemary Foster  
> Manager, Business Intelligence  
> Alvarado Protective Services, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BILLING\_LINES\_20260723\_20261015.csv](inputs/BILLING_LINES_20260723_20261015.csv) · CSV table, 100 KB
- [FIN-BI-014\_Labor\_Metrics\_v3.docx](inputs/FIN-BI-014_Labor_Metrics_v3.docx) · Word document, 38 KB
- [Fontenot\_labor\_tool\_2026-10-16.eml](inputs/Fontenot_labor_tool_2026-10-16.eml) · email, 2 KB
- [Site\_Master\_LA\_Region\_2026-10-16.xlsx](inputs/Site_Master_LA_Region_2026-10-16.xlsx) · Excel workbook, 15 KB
- [TK\_SITE\_HOURS\_20260723\_20261015.csv](inputs/TK_SITE_HOURS_20260723_20261015.csv) · CSV table, 185 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA\_Branch\_Labor\_Tool.xlsx](output/LA_Branch_Labor_Tool.xlsx) · Excel workbook, 738 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The labor tool is ready: one .xlsx, no macros, with 13 weeks loaded and set to Downtown LA, week ending 10/15. Switch branches with the yellow cell at the top of the Branch page. The week is picked there too, and the Region page follows it.
>
> I checked the figures against a separate calculation from the raw extracts, covering every week and each branch at least twice, and they all matched. I also ran practice loads: a clean 10/22 week, missing billing, a double paste, unknown sites, a new site master and a full year of weeks. Load Check caught every bad one.
>
> **Please do one thing before it goes out:** open it in Excel, change the branch and week, and print both pages. I only had LibreOffice to test with, not Microsoft 365.
>
> **What Diane will see first:** for 10/15, San Fernando Valley is red on three of its four targets: OT 6.87%, NBOT 6.11% and margin 10.54%. Its NBOT has been red all 13 weeks. The region is at 3.56% NBOT, which is amber.
>
> **For Crystal:**
> - She types each extract's total hours on Load Check, then pastes the rows. That typed total is how the sheet proves the hours match.
> - The How-To tab has the steps. There is room through week ending 10/14/2027.
>
> **Choices I made:**
> - Percentages show two decimals, because some values round to the target but sit on the wrong side of it. Colors test the unrounded value, as Finance wrote it.
> - A week with only payroll or only billing shows no figures, rather than half-right ones.
> - I also used the Finance colors on each site's fill and margin. The Finance doc sets those bands for branches, so tell me if you want them off.
>
> **Worth knowing:** the site master holds one contract-hours figure and one wage per site. If Contract Admin changes either, past weeks change too. Transfers also move a site's history, per the Finance rule, so Toluca Lake Post House now shows under Westside for all 13 weeks.
>
> Thuy
>
> Files are in /work/output:
> - LA_Branch_Labor_Tool.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The branch and region figures I recalculated from the source files match, and a trial extra week flowed through correctly. The two known faults are a clipped letter and incomplete wording about locked pages; neither affects use.
- **Nothing** (counts). The branch and region figures match the source files, a trial extra week loaded cleanly, and both pages fit one sheet. One clipped letter and an incomplete note about locked tabs won't change how anyone uses it.
- **Nothing**. Branch and region figures matched my own recalculation from the raw files. A trial extra week flowed through without touching formulas. The clipped account name and incomplete note about locked pages mislead nobody.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The how-to page names only the Branch and Region pages as locked, but Load Check, How-To and Definitions are locked too. Definitions invites the user to change the target figures without saying the sheet must first be unprotected. No password is needed. *(wording)*
2. When South Bay / Long Beach is picked, its house account name loses its last letter ("Long Beac") on screen and in print because the column is slightly too narrow. The site number and figures remain readable. *(layout or craft)*

The verdict: The workbook gets every checked figure right, follows Finance's definitions, and correctly picks up new weeks and flags bad loads. Its only faults are small: an incomplete note about which pages are locked, and one site name cut short by a letter.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every branch and region figure follows the Finance definitions exactly, and the Load Check page catches bad Monday loads before they go out. | Every number follows the Finance definitions, and a Load Check tab tells Crystal plainly whether each week is safe to send and what to fix. | Figures follow the Finance definitions exactly, and a load check tells Crystal in plain words whether the week is safe to send. |
| What holds it back | Small usability slips: one house account name is cut off, and the how-to does not say the Definitions page is locked. | Small rough edges remain: one house account name is cut off, and the how-to doesn't mention that the Definitions targets are on a locked sheet. | Small usability slips: one house account name is cut off by a letter, and the how-to does not name every locked page. |
| Why this grade | I recalculated the latest-week and four-week figures from the raw files and they matched. Both requested pages fit one sheet each, the weekly load is simple and well checked, and the remaining slips are trivial. | It delivers both one-page reports, correct figures, a full year of room without macros, and load checks beyond those requested. Most professionals would miss a definition rule or a loading problem somewhere; this has only cosmetic slips. | Both requested pages are there, correct, readable and print on one sheet each. New weeks flow in without formula edits, and the checks go further than Diane asked. Only trivial slips were found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures I recalculated from the raw files match, and both pages hold what Diane asked for. Her three load checks cover every week. The step-order slip only hides an extra advisory note that never blocks a load.
- **Nothing** (the middle answer). My recalculation from the raw files matched this week's and the four-week figures. Both pages cover what Diane asked for, and a practice new week loaded cleanly. The misordered step affects only an extra, advisory check.
- **Nothing**. The branch figures I recalculated match the raw files, both pages show what Diane asked for, and the load checks she wanted work. The step order only delays an advisory warning that never blocks a load.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Swap steps 5 and 6 on the How-To tab so Crystal picks the new week before reading Load Check, add a matching reminder there, and test with a missing-billing week.
- **10 minutes** (counts). On the How-To tab, swap steps 5 and 6 so Crystal picks the new week before reading Load Check, including its "sites worth a question" line, then saves and sends.
- **15 minutes**. On the How-To tab, swap steps 5 and 6 so Crystal picks the new week before reading Load Check, add that reminder on Load Check, and test with a missing-billing site.

### Confirmed mistakes

Mistakes that matter:

1. The Monday steps have Crystal read Load Check before picking the new week, but three checks only test the picked week. A site missing its billing in the new week shows OK. She should pick the week first, then check. *(does not work)*

The verdict: The workbook's figures, colors and site lists are right, and both pages are clear. But the Monday steps check the load before the new week is picked, so a site with missing billing can go out marked good.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every branch and region figure I recomputed from the raw extracts matched, and both pages show exactly what Diane asked for on one sheet each. | All seven measures follow Finance's definitions, match the raw extracts, and appear on two clean one-page reports driven by two yellow cells. | Every branch and region figure I recomputed from the raw extracts matches, and both pages are clear, color-coded and fit one letter sheet. |
| What holds it back | Monday steps check the load before picking the new week, so one site's missing billing can show OK until the week is changed. | The Monday steps check the load before the new week is picked, so a site missing its billing can look fine. | The Monday steps check the load before picking the new week, so a single site missing its billing can pass unnoticed. |
| Why this grade | The numbers are right, Finance's rules are followed exactly, and the load checks go beyond what was asked. The step-order slip affects only an advisory check and is fixed by swapping two lines. | The latest week's branch figures I recalculated matched, and both pages show what the regional boss asked for. Load checks go beyond most analysts' work. The misordered Monday step is real but fixed by swapping two instructions. | It delivers everything the regional boss asked for, with correct numbers, readable pages and unusually thorough load checks. The one real flaw is two how-to steps in the wrong order, which is quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the seven metrics from the raw CSVs and site master for all 5 branches and the region, all 13 weeks (this week, week before, last 4 weeks). Compared them with the workbook recalculated in LibreOffice for every branch and week pick: 11,696 values, 0 differences
- Site list for every branch and week: the right sites appear, the house account is included, and the order is NBOT hours high to low. All correct
- Loaded TK\_Hours (4,213 rows), Billing (1,851 rows) and Sites tabs compared with inputs/: identical
- Targets, 1.24 load factor, 0.5 premium, pay codes, bill types and color rules compared with FIN-BI-014: all match, and colors test unrounded values
- Claims in message.md (San Fernando Valley red on three of four targets, NBOT red all 13 weeks, region 3.56% amber, Toluca Lake Post House under Westside for all weeks): true
- Practice loads: clean 10/22 week, no billing, double paste, unknown site, late credit, 52 more weeks to 10/14/2027. Load Check responded correctly to each
- Practice load of 10/22 with one site's billing missing, following the How-To order: Load Check showed every line OK until the new week was picked on Branch
- Print check: Branch and Region each fit on one letter page and are readable. The file is .xlsx with no macros

Inspector 2:

- Rebuilt all seven metrics from the raw CSVs and site master for every branch, the region and all 13 weeks. For 10/15, every Branch and Region figure matches.
- Recalculated the workbook for 7 other branch/week picks (including 7/23, 8/6, 9/10 and 9/24). Seven numbers, week before, last 4 weeks, site list, sort order and 13-week NBOT table all matched.
- Checked targets, color rules, active-site dates, transfers and house-account handling against FIN-BI-014: correct.
- Loaded a clean 10/22 week, and then 52 more weeks to 10/14/2027: figures flow through and Load Check says good.
- Loaded a week with no billing, a double paste and an unknown site: each gives NOT READY.
- Loaded a late credit, and a reordered site master with one transfer: both handled correctly.
- Loaded 10/22 with two active sites missing all billing, following the How-To order with the week picker still on 10/15: Load Check missed it.
- Checked the message's claims (San Fernando Valley 6.87% / 6.11% / 10.54%, red NBOT all 13 weeks, region 3.56%, room to 10/14/2027): all true.
- Looked at the page images: Branch and Region each fit one letter page and are readable. No macros; input cells are unlocked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LA region, week ending 10/15/2026: billed hours 27,036.25; contract fill 99.03% (26,764.25 / 27,026); OT % 5.17% (1,477.25 / 28,596.25 worked); NBOT 962.25 hours; NBOT % 3.56%; NBOT cost about \$10,045; direct labor margin 14.13% (\$952,081.13 billed, \$659,354.48 gross pay x 1.24). SICK and MBP are excluded from worked hours but included in pay; ADD excluded from fill only.
   - The work **agrees**
2. NBOT % by branch, week ending 10/15: Downtown 3.19% amber (181.00 h), Westside/LAX 2.11% green (121.75 h), San Fernando Valley 6.11% red (289.00 h), South Bay/Long Beach 3.76% amber (212.25 h), San Gabriel Valley 3.03% amber (158.25 h).
   - The work **agrees**
3. Other metrics by branch (210/220/230/240/250), week ending 10/15: fill 99.30 G / 99.71 G / 98.41 A / 98.50 A / 99.16 G; OT % 4.97 G / 4.28 G / 6.87 R / 5.58 A / 4.33 G; margin 14.48 A / 17.37 G / 10.54 R / 14.56 A / 12.46 A.
   - The work **agrees**
4. Last four weeks together (weeks ending 9/24, 10/1, 10/8, 10/15), region: billed 107,816.75 h, fill 99.04%, OT 5.26%, NBOT 3,848.25 h, 3.57%, cost about \$40,229, margin 14.39%. San Fernando Valley NBOT % 5.45%. Computed from sums, not averaged percentages.
   - The work **agrees**
5. Top NBOT sites, week ending 10/15: 23004 Reseda Distribution Center 68.50 h (\$702.13), 23007 Van Nuys Airfield Business Park 53.75 h (\$557.66), both San Fernando Valley; 24049 Pier Foxtrot Reefer Terminal 43.50 h (\$538.31), South Bay.
   - The work **agrees**
6. Trend: San Fernando Valley NBOT % goes from 4.13% (7/23) to 6.11% (10/15) and is red in every one of the 13 weeks; every branch spikes in the Labor Day week ending 9/10 (region 4.36%).
   - The work **agrees**
7. Load check totals over 13 weeks: timekeeping 373,368.25 hours and \$8,461,479.35 gross pay; billing 347,996.75 hours and \$12,304,295.13; all site numbers are in the master and all 13 weeks are in both extracts.
   - The work **agrees**
8. Toluca Lake Post House transferred from 230 to 220, so all 13 weeks report under Westside/LAX. Sites listed for week ending 10/15, with house account: 210 = 20, 220 = 21, 230 = 19, 240 = 18, 250 = 19.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
