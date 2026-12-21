# Set up a rental-page title test

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 20327

> **O\*NET task:** Improve search-related activities through ongoing analysis, experimentation, or optimization tests, using A/B or multivariate methods.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a split test of new search titles on an equipment rental company's category and city pages, and prepare the plan, workbook and load file. |
|:---|:---|
| Employer (invented) | Calder Mesa Equipment Rentals, San Diego, CA |
| To hand over | Word test plan, Excel workbook and CSV load file |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WEB-4827: Set up SEO-043, title test on the category + city pages**  
> Opened by: Dana Soto (dana.soto@caldermesarentals.com)  
> Queue: Search & Web / SEO testing  
> Opened: Thu, Sep 17, 2026  
> Due: Thu, Sep 24, 2026  
> Watching: Ann Pena, Caleb Hernandez
>
> Hey! Next test is yours. I want to see if better titles get us more organic clicks on the category + city rental pages. Two ideas:
>
> - **Rate:** Scissor Lift Rental in Phoenix, AZ | From \$X/Day
> - **Delivery:** Scissor Lift Rental in Phoenix, AZ | Same-Day Delivery
>
> I'd love to run both at once against the current titles. If we don't have the traffic to do that and stay inside the test standards, run the rate one on its own and delivery can wait for the next slot.
>
> X is the lowest day rate we show on the web for that category in the lead branch's rate zone. If a title runs long, trim it however reads best. Just keep the category, city, state and rate in there. There are short names for the wordy categories in the rate workbook.
>
> We're aiming for the Monday, Sep 28 push. Can you send back:
>
> 1. The test plan, on our template (Word). Ann signs off from this one.
> 2. A workbook (.xlsx) behind it: every page with its arm or the reason it's out, plus the sizing, the balance check and the new titles.
> 3. The load file for Caleb (.csv), ready to go into the CMS.
>
> Everything's attached. Jin pulled the Search Console and GA4 numbers yesterday, so they're good through Sunday the 13th. The CMS export is from yesterday too, and Emma says the rates hold through the end of the year.
>
> Thanks!  
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cms\_category\_city\_pages\_2026-09-16.csv](inputs/cms_category_city_pages_2026-09-16.csv) · CSV table, 180 KB
- [cms\_load\_example\_SEO-036.csv](inputs/cms_load_example_SEO-036.csv) · CSV table, 1 KB
- [ga4\_organic\_reservation\_starts\_2026-08-03\_to\_09-13.csv](inputs/ga4_organic_reservation_starts_2026-08-03_to_09-13.csv) · CSV table, 33 KB
- [gsc\_weekly\_by\_page\_2026-05-25\_to\_09-13.csv](inputs/gsc_weekly_by_page_2026-05-25_to_09-13.csv) · CSV table, 1.2 MB
- [seo\_test\_log.xlsx](inputs/seo_test_log.xlsx) · Excel workbook, 7 KB
- [seo\_test\_plan\_template.docx](inputs/seo_test_plan_template.docx) · Word document, 38 KB
- [seo\_test\_standards\_v2.1.docx](inputs/seo_test_standards_v2.1.docx) · Word document, 39 KB
- [web\_rates\_rev26-09.xlsx](inputs/web_rates_rev26-09.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cms\_load\_SEO-043.csv](output/cms_load_SEO-043.csv) · CSV table, 41 KB
- [SEO-043\_test\_plan.docx](output/SEO-043_test_plan.docx) · Word document, 41 KB
- [SEO-043\_test\_workbook.xlsx](output/SEO-043_test_workbook.xlsx) · Excel workbook, 378 KB

SEO-043\_test\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SEO-043_test_plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SEO-043_test_plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Dana,
>
> SEO-043 is ready: the test plan for Ann, the workbook and Caleb's load file. We don't have the traffic to run both titles at once, so this is the rate title on its own, and delivery waits for the next slot.
>
> | Option | Pages | Smallest lift we can detect (bar is 5%) |
> |---|---|---|
> | Rate + delivery | 418 | 6.1% at best, even at 8 weeks |
> | **Rate only, 6 weeks** | **457** | **4.55%** |
> | Rate only, 4 weeks | 457 | 5.62% |
>
> Rate only at 8 weeks also clears the bar, but it would still be running when the freeze starts.
>
> - **Split:** There are 227 control pages and 230 with the rate title. Clicks are within 0.3% on the first draw.
> - **Dates:** It pushes Sep 28, is measured Oct 5 to Nov 15, and reads out Nov 19. The roll-out or revert goes in the Nov 23 push, the last one before the freeze.
> - **No slack:** If the Sep 28 push slips even a week, the test can't finish before the freeze. Ann needs to sign by end of day Thursday, Sep 24.
> - **Long titles:** 17 of the 230 ran past 60 characters. I dropped "in" on 12 and used the short category name on the 5 that were still too long. That keeps the category wording the same as the current title wherever it fits.
>
> **Things to watch**
> - **SEO-041:** If it wins, it could roll out Oct 26, in the middle of our test. 46 of our pages are Generator or Light Tower. Can you ask Svetlana to hold any roll-out beyond her 15 pages until Nov 23?
> - **Arizona:** The rate pages have about twice the Arizona clicks the control pages do. The draw passes your standards, so I kept it. The plan asks for a second read without Arizona.
> - **January rates:** The pages pick up new rates on Jan 1, but titles don't, and the first push after the freeze is Jan 4. If the rate title wins, settle with Emma before Nov 23 how we'll keep titles current.
> - **Small lifts:** Your last two title tests on these pages landed within 1% of zero. A real but small lift would probably read as "keep control."
>
> I left "Prepared by" blank on the plan, and it lists "Test owner" where a name is needed. The plan runs a bit over two pages.
>
> Files are in /work/output:
> - SEO-043_test_plan.docx
> - SEO-043_test_workbook.xlsx
> - cms_load_SEO-043.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 3 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The load file changes the right 230 pages, and the sizing, dates and rates follow the standards. The opening loosely says 457 pages, the whole test, but the same page twice gives the correct split, so no decision changes.
- **Nothing** (the middle answer). The page choices, sizing, rates, dates and load file all check out. The opening line's 457 is the whole test; the tables on the same page give 230 changed and 227 untouched, so nobody would act differently.
- **Nothing**. The page choices, rates, titles and load file hold up against the source files and house rules. The opening line overstates the pages changed, but the same page gives 230 and 227 correctly, so the approval and launch stay the same.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Reword the plan's opening paragraph to say the test covers 457 pages: 230 get the new rate title and 227 keep their current title for comparison.
- **3 minutes** (counts). Reword the plan's opening paragraph to say the test covers 457 pages: 230 get the new rate title and 227 keep their current title for comparison.
- **3 minutes**. Reword the plan's opening paragraph to say the test covers 457 pages: 230 get the new rate title and 227 keep their current title for comparison.

**Confirmed mistakes**

Mistakes that matter:

1. The plan's opening paragraph, which the director signs off from, says the new rate title goes on 457 pages. Only 230 pages get it; the other 227 keep their current title as the comparison group. *(fact or figure)*

The verdict: The test design, page selection, sizing, dates, rates and load file all check out against the source data and are ready to use. The one error is in the opening summary, which says 457 pages get the new title when only 230 do.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The page filter, sizing, rates and load file all check out against the source data, so Caleb can load the 230 titles as delivered. | Page filter, sizing, rates and all 230 load-file titles match the source files when recalculated, so Caleb can load the file as it is. | Page selection, sizing, rates and all 230 load-file titles check out against the source files, so Caleb can load it as it stands. |
| What holds it back | The opening paragraph the director signs from says the rate title goes on 457 pages, when only 230 get it. | The opening paragraph Ann signs off from says the new title goes on 457 pages, when only 230 get it. | The opening paragraph Ann signs from says the rate title goes on 457 pages, when only 230 pages change. |
| Why this grade | It makes the right call, the numbers recompute exactly, the load file is ready, and it flags real risks. The wrong page count up top needs a one-line fix; the tables below it are correct. | It makes the right call, the numbers check out, the load file is clean, and it flags risks many would miss. The wrong page count up top is a one-line fix, corrected by the tables just below it. | The right test was chosen, the numbers hold up when recalculated, and the load file is clean. It also flags useful risks. The wrong page count up top needs a one-line fix and is corrected further down the page. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the page list, test sizing, split, rates and load file from the source data, and all matched. The opening line's 457 counts all test pages, not just changed ones; the correct 230 follows, so no decision changes.
- **Nothing** (counts). Page choices, rates, titles, test-size figures and the load file all matched the source data when rechecked. The opening line's loose page count is corrected on the same page and changes neither the approval nor what gets loaded.
- **Nothing**. Page selection, split, main sizing figure, rates and all 230 load-file titles matched when recalculated from the source files. The opening's "457 pages" is a slip; the same page correctly says 230, and no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The plan's opening paragraph says the new rate title goes on 457 pages. It goes on only 230; the other 227 are comparison pages that keep their current title. The same page gives the right numbers further down. *(fact or figure)*

The verdict: The plan, workbook and load file are sound and ready to use: page selection, sizing, random split, dates, rates and titles all match the source files. The one slip is an opening line saying 457 pages get the new title, when 230 do.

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
| What it does best | It makes the right call, rate title only for six weeks, with page filtering, sizing and all 230 load-file titles matching the source data. | It sizes every option correctly, picks the only run that fits before the freeze, and supplies a load file that is ready to use. | It makes the right call, rate title only for six weeks, and backs it with correct page filtering, sizing and a load-ready file. |
| What holds it back | The plan's opening line says the rate title goes on 457 pages, when only 230 pages actually change. | The plan's opening line says the rate title goes on 457 pages, when only 230 get it. | The plan's opening says the new title goes on 457 pages, when only 230 get it, in the paragraph the approver reads first. |
| Why this grade | My recalculation matched its page counts, sizing, rates and load file. It also warns about a clashing test, uneven Arizona traffic and January rate changes, which many professionals would miss. The one wording slip is harmless. | All three files can be used as sent. The test choice, page filtering, rates and titles hold up, and it warns of clashes with another test and January rate changes. The one slip is corrected on the same page. | The page count, sizing and load file all checked out against the source data. It also flags a clashing test, an Arizona imbalance and January price changes that many professionals would miss. The one wording slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Page filter rebuilt from the CMS and Search Console exports: 802 pages, then 9/62/15/24/207/28 out, 457 left. Every page's reason matches.
- Sizing recomputed for rate + delivery, rate only and delivery only at 4, 6 and 8 weeks: s, pages per arm and detectable lift all match (rate only at 6 weeks = 4.55%).
- Split re-run with seed 43 using the method in the workbook: all 457 arms reproduce, 227 A and 230 B, clicks 73,425 vs 73,216 (-0.28%).
- Rates checked for every page against the lowest On web = Y day rate in the lead branch's zone: no mismatches, including unstocked and branch-only classes.
- All 457 new titles rebuilt: all match, longest is 60 characters, and in arm B 12 drop 'in' and 5 use the short name.
- Load file: 230 rows, all arm B, no duplicates. Paths and old titles match the export exactly, and the date, test ID, columns and encoding follow the standards and the example file.
- Dates checked against the standards and the freeze: Oct 5 to Nov 15 measured, Nov 19 readout, Nov 23 push, and the SEO-041 overlap on Oct 26 are all right.
- GA4 guardrail baseline recomputed: A 3.58%, B 3.48%, gap -2.7%, threshold 87.5% of A. All match.
- Past-test figures checked against the test log (SEO-033, SEO-034, SEO-036, SEO-041): they match.
- Plan page images viewed: nothing cut off or overlapping, and every template section is present and filled in, apart from 'Prepared by', which the message says was left blank.

Inspector 2:

- Rebuilt the page filter from the CMS, Search Console and rate files: 802 pages, with 9, 62, 15, 24, 207 and 28 out, leaves 457. It matches the plan and workbook page by page.
- Recalculated sizing for every option at 4, 6 and 8 weeks: rate + delivery 7.96/6.27/6.09%, rate only 5.62/4.55/4.35%, delivery only 5.75/4.48/4.45%. All match, and rate only at 6 weeks is the right choice.
- Re-ran the split with seed 43 and the method written on the Balance sheet: all 457 arm assignments came out the same.
- Recalculated the balance check: A has 227 pages and 73,425 clicks, B has 230 pages and 73,216 clicks, a gap of -0.28%. The category and state page counts, state clicks and Arizona gap match.
- Recalculated the GA4 guardrail baseline: A 3.58%, B 3.48%, B 2.7% lower, and the 87.5% threshold is right.
- Derived the lowest On web = Y day rate for each category and zone, including classes not stocked in a zone: every rate in the titles and the load file is correct.
- Checked the load file: 230 B pages only, paths and old titles match the export exactly, the longest new title is 60 characters, and the columns, date, test ID and arm are right.
- Checked title trimming: 17 B titles ran over 60 characters, 12 drop "in" and 5 use the approved short name. Category, city, state and rate are kept in all of them.
- Checked dates against the standards: launch Sep 28, measured Oct 5 to Nov 15, readout Nov 19, push Nov 23. A one-week slip would miss the freeze, as the plan says.
- Checked the past-test figures and the SEO-041 timing (readout Oct 22, push Oct 26, fourth measured week, 46 Generator or Light Tower pages) against the test log: correct.
- Compared the Weekly clicks sheet with Search Console cell by cell: no differences. Traced the Sizing, Balance and Summary formulas: sound.
- Looked at the plan pages and the workbook page images: the template sections are all filled in, with nothing cut off or overlapping in the plan. Prepared by is blank, and the message says so.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Eligible pages for the rate-only test: 457 of 802. Applying the standards in order removes 9 not live, 62 first published after Mar 28, 2026, 15 in SEO-041, 24 hand-written titles, 207 under 20 clicks a week (under 320 clicks over 16 weeks), and 28 quote-only pages (Trench Shoring, Carry Deck Crane).
   - The work **agrees**
2. Running both ideas at once fails the 5% bar at every run length. The pool drops to 418 pages because 39 more sit at branches without same-day delivery, about 139 per arm. Smallest detectable lift is about 8.0% at 4 weeks, 6.3% at 6 weeks and 6.1% at 8 weeks, with 2.5% error per comparison.
   - The work **agrees**
3. Rate-only (two arms, about 228 or 229 pages each): s = 0.214, 0.174 and 0.166 for 4, 6 and 8 weeks, giving smallest detectable lifts of about 5.6%, 4.5% and 4.3%. Six weeks is the shortest run that clears 5%, so run the rate title alone for 6 measured weeks and queue delivery.
   - The work **agrees**
4. Dates: load file Thu Sep 24; push Mon Sep 28; settling week Sep 28 to Oct 4; measured Mon Oct 5 to Sun Nov 15; readout and roll-out or revert file Thu Nov 19; final push Mon Nov 23, the last before the freeze. Eight weeks would end Nov 29, inside the freeze. Pre-launch comparison window is Aug 17 to Sep 27.
   - The work **agrees**
5. Rates in titles are the lowest web-published (On web = Y) day rate in the lead branch's zone, e.g. Scissor Lift Z1 \$159, Z2 \$139, Z3 \$145, Z4 \$129; Boom Lift Z4 \$305; Forklift Z3 \$149; Backhoe Z1 \$385; Skid Steer Z2 \$239; Air Compressor Z2 \$129; Light Tower Z1 \$115, Z2 \$95. Branch-only classes are not used.
   - The work **agrees**
6. Every new title is 60 characters or fewer. With the full pattern, 27 of the 457 eligible pages run over (mostly Rough Terrain Forklift, Compact Track Loader and Mini Excavator with long city names) and, where they land in arm B, need 'in' dropped or the approved short name, keeping category, city, state, 'From' and '/Day'.
   - The work **agrees**
7. The split is randomized in pairs within category by traffic with a recorded seed, and arms are within 3% on clicks for Aug 3 to Sep 13 (146,641 clicks across the 457 pages). Exact assignment varies by seed.
   - The work **agrees**
8. The load file holds arm B pages only (about 228), columns page\_id, path, field, old\_value, new\_value, push\_date, test\_id, arm, with old titles matching the export, push\_date 2026-09-28 and test\_id SEO-043. Guardrail baseline is about 3.5% reservation starts per organic session (5,552 of 157,412 on eligible pages).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
