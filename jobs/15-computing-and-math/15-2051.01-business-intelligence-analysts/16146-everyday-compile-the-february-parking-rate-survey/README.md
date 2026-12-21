# Compile the February parking rate survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16146

> **O\*NET task:** Collect business intelligence data from available industry reports, public information, field reports, or purchased sources.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Collect competitor parking rates from field walks, operator websites, a purchased rate file and city license records into one sourced, tax-inclusive survey workbook. |
|:---|:---|
| Employer (invented) | Harkness Parking Corporation, New York, NY |
| To hand over | Excel workbook (five tabs) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Fowler, Director of Asset Management, Corlears Property Trust  
> **To:** Jesse Wang, Business Intelligence, Harkness Parking Corporation (jesse.wang@harknessparking.com)  
> **Cc:** Daniel Fernandez  
> **Date:** Thursday, February 12, 2026  
> **Subject:** February rate survey, 215 East 31st and 222 West 76th
>
> Jesse,
>
> I need the February 2026 edition of the competitive rate survey for our two garages by end of day Tuesday, February 17. Survey date is today, February 12.
>
> Send one Excel workbook with the same five tabs and the same columns as November's: Notes, East 31st, West 76th, Changes, Sources. The definitions on the November Notes tab stand. Please follow them to the letter.
>
> Daniel tells me you have everything in hand: both field walks, the operator website captures, the ParkLedger extract, the DCWP license list and the January rate cards.
>
> Four points, because I will check them:
>
> 1. Coverage is complete. Every licensed garage and lot inside the quarter mile is on the sheet, whether or not we had it in November. If one has dropped off, Changes says why.
> 2. Every rate carries its source and date in the columns provided. I pick a handful each quarter and trace them back.
> 3. Every rate is on the same footing, tax included. I will not compare a posted rate before tax with one after.
> 4. Where you have no usable source, the cell says so. I would rather see n/a than a guess.
>
> Changes should compare February with November, garage by garage and rate by rate, in the layout Janice used.
>
> Use the Remarks column for anything I need in order to read a row correctly, and keep it short. I do not need commentary or pricing recommendations. Our revenue committee sets rates on February 24 and will work from your numbers directly, so they have to be right.
>
> Cynthia Fowler  
> Corlears Property Trust

Files that came with it ([all of them as text](inputs-as-text.md)):

- [dcwp\_garage\_lot\_licenses\_2026-02-03.csv](inputs/dcwp_garage_lot_licenses_2026-02-03.csv) · CSV table, 15 KB
- [field\_walk\_east\_31st\_2026-02-10.docx](inputs/field_walk_east_31st_2026-02-10.docx) · Word document, 38 KB
- [field\_walk\_west\_76th\_2026-02-11.pdf](inputs/field_walk_west_76th_2026-02-11.pdf) · PDF, 63 KB
- [harkness\_rate\_cards\_2026-01-05.pdf](inputs/harkness_rate_cards_2026-01-05.pdf) · PDF, 41 KB
- [operator\_web\_tariffs\_2026-02-09.pdf](inputs/operator_web_tariffs_2026-02-09.pdf) · PDF, 62 KB
- [parkledger\_extract\_2026-02.csv](inputs/parkledger_extract_2026-02.csv) · CSV table, 48 KB
- [parkledger\_field\_guide.txt](inputs/parkledger_field_guide.txt) · text, 2 KB
- [rate\_survey\_2025-11.xlsx](inputs/rate_survey_2025-11.xlsx) · Excel workbook, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rate\_survey\_2026-02.xlsx](output/rate_survey_2026-02.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Cynthia,
>
> The February 2026 rate survey is ready, with the same five tabs, columns and definitions as November. It covers 14 competitors around East 31st and 11 around West 76th. That is every garage and lot with an Active license inside the quarter mile on the February 3 license list.
>
> **Coverage changes, all on the East side**
> - **E-15, The Larkin Garage, 245 East 35th:** added. It opened in December.
> - **E-14, Bellmore, 311 East 32nd:** removed. Its license was surrendered and the site is fenced for demolition.
> - **E-06, 245 East 29th:** now run by Crosley instead of Belden. It keeps its reference.
> - **E-10, Lex 28, 137 East 28th:** closed for slab repairs since January 12. It is still licensed, so it stays in the table marked Closed.
>
> **Two cells read n/a, both monthly rates**
> - **E-15, Larkin:** the attendant had no monthly price, and no other source lists one.
> - **W-07, Riverview, 305 West 75th:** we did not reach it on the walk. ParkLedger last verified its monthly price on August 19, which is past the 90-day limit.
>
> **Before your committee meets on February 24**
> - **E-05 (141 East 33rd) and W-06 (2140 Broadway):** all rates come from the operators' websites. A sidewalk shed hides the board at E-05, and we did not reach W-06.
> - **Crosley's website may lag its boards.** At W-01 (201 West 75th) the site showed \$30 and \$45 for 1 and 2 hours on February 9. The board read \$32 and \$47 on February 11. I used the board, as the definitions require. E-05 is also a Crosley garage, so its hourly rates are the ones I would confirm first.
>
> **When you trace rates back**
> - Where a source quotes before tax, I added 18.375% and rounded to the cent, so the sheet will not match those boards digit for digit.
> - W-04 (110 West 76th) changed its prices on February 12. The sheet uses that day's board, not the February 11 reading.
>
> Changes lists 52 rate differences. Eight of them are moves to Closed or n/a, so they show no dollar or percent change. I widened a few columns so the longer remarks and details can be read.
>
> The file is `output/rate_survey_2026-02.xlsx`.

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

- **Nothing**. Garages, prices, tax, sources and dates match the files supplied, and every price change since November is listed. Missing prices are marked as missing, not guessed. The committee can work from it directly.
- **Nothing** (counts). Coverage matches the license list, the rates trace back to the field walks, websites and other sources with tax handled consistently, gaps are marked, and the list of changes since November is complete. It can go out as is.
- **Nothing**. Every licensed garage in range is listed. The prices match the walk sheets, websites and other sources, with tax handled consistently. Missing prices are marked as such, and the list of changes since November is complete.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook covers every licensed garage within the quarter mile, puts all rates on a tax-included footing, and traces each to its source and date. Rates, medians and all 52 listed changes match the source files; no mistakes were found.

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
| What it does best | Every licensed garage is covered, and the rates checked trace to the correct source, date and tax basis under the November definitions. | Every rate I traced matches the highest-ranking permitted source, with tax added correctly and the right date beside it. | Every garage and rate I traced matched the correct source, with tax, stay-length and 90-day rules applied exactly as the Notes require. |
| What holds it back | A few remarks are thinner than they could be, such as not flagging that E-06's early bird window changed on its own row. | The wide survey tabs print too small to read on one page, and a few remarks could explain source choices more fully. | The wide garage tables print very small, and a few rows relying on website or ParkLedger prices carry no explanatory remark. |
| Why this grade | The client said she would check coverage, sources, tax and gaps. All four hold up, including the repainted board, stale monthly price, closed garage and half-hour pricing. Most professionals would slip on at least one. | The client said the numbers must be right and traceable, and they are. It handles the closed, new, demolished and taken-over garages, outdated prices and before-tax rates correctly, where most analysts would slip at least once. | The client said the numbers must be right and traceable. They are, including the awkward cases: a repriced board, a closed garage, an operator change and a stale price. Most professionals would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every licensed garage in range is listed. The rates match the field walks, websites, database and rate cards, with tax handled consistently. All 52 changes since November are correct, and missing prices are marked rather than guessed.
- **Nothing** (counts). The garages, prices, tax treatment, sources and dates I traced match the original records. All 52 price changes agree with November's survey. Gaps are marked n/a as asked, and the message flags the few rates worth confirming.
- **Nothing**. Every licensed garage in range is covered. The rates match the field notes, websites and data files, with tax handled consistently. The list of changes is complete, and missing prices are clearly marked rather than guessed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The survey is complete and can be relied on: every licensed garage within the quarter mile is covered, and the rates, tax, sources and dates trace back to the files. All 52 rate changes since November check out. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The rates and garages I traced go back to the correct source, date and tax treatment, following the November definitions exactly. | Every garage and rate checked traces to the correct source under the client's rules, with tax, stale prices and changed boards handled correctly. | Every rate I traced matches the right source, date and tax basis, and the garage list matches the active licenses inside the quarter mile. |
| What holds it back | The survey tabs are very wide and print tiny on one page, and the cover message runs somewhat long. | The wide survey tabs print very small, and the message runs a little long for a client who wanted brevity. | The cover message is fairly long for a client who wanted no commentary, and the wide survey tabs print very small. |
| Why this grade | The client said she would trace the numbers. They hold up: tax is consistent, coverage is complete, stale prices are refused and the repainted board is caught. Most professionals would slip on at least one of these. | The source files held many easy traps, such as pre-tax prices, an outdated listing, a repainted board and a closed garage. This work avoided them all, listed every change and flagged the rates worth confirming. | The client said the numbers must be right and traceable, and they are. It handles the new, closed, demolished and re-branded garages, stale prices and untaxed rates correctly, where most professionals would slip at least once. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coverage: recomputed straight-line distances from the license coordinates. There are 14 Active competitors within 0.25 mile on the East side and 11 on the West, and all are on the sheets with the right license numbers, spaces and distances.
- Rates: rebuilt every competitor rate from the walks, website captures and ParkLedger, using the F, W, P order, the 90-day limit, the duration bands and 18.375% tax rounded to the cent. All 25 rows match, including the Closed row for E-10 and the None entries for E-13.
- Subject rows: both match the January 5, 2026 rate cards.
- Harder cases all handled correctly: W-04 uses the February 12 reading, E-07 and W-10 use increments and maximums, W-07 monthly is n/a because the price is stale, E-11 early bird comes from ParkLedger, W-01 uses the board over the website, and E-05 uses the website over ParkLedger.
- Source codes and dates: checked row by row against the inputs, and they agree.
- Changes: compared the November and February sheets by code. There are 52 differences, exactly the 52 listed, with correct old and new values and formulas. Eight are text moves with no dollar or percent change, as the message says.
- Coverage changes: E-06, E-10, E-14 and E-15 details match the license list and the field walk.
- Summary rows: count, low, median and high formulas cover the full range, leave out the subject, and return correct values with no errors.
- Structure: same five tabs and columns as November, and the Notes definitions are unchanged.
- Page images: nothing cut off or overlapping on any tab. The two survey tabs print small because they fit one page wide, the same setup as November.
- Message: its claims on coverage, the two n/a cells, the website lag, the tax treatment and the 52 and 8 counts are all supported by the files.

Inspector 2:

- Coverage: worked out distances from the DCWP coordinates. 14 Active competitors East and 11 West fall within 0.25 mile. They match the sheets, including E-15 added, E-14 removed, E-06 on its new license and E-10 Closed.
- License numbers, spaces and distances: all match the DCWP extract.
- Rates: re-derived hourly, early bird and monthly rates for every garage from the field walks, website captures, ParkLedger and rate cards, adding 18.375% tax where needed. All match to the cent.
- Duration bands: checked the cases that need care (E-04 4 hr, E-07 increments, W-10 half-hours with maximum, W-05 and E-08 5-hour bands, W-08 6-hour band). All correct.
- Source order F, W, P and dates: correct. W-01 uses the board over the website, W-04 uses the February 12 board, and E-05 and W-06 use the website over ParkLedger.
- 90-day rule: W-07 hourly and early bird (December 9) are usable. Its monthly (August 19) is stale and correctly shown as n/a.
- Traps avoided: no prepaid, Manhattan-resident, weekend, evening or oversize rates were used.
- Changes tab: a cell-by-cell comparison of November and February gives 52 differences, identical to the 52 listed. The eight Closed or n/a moves are correctly left without a change figure.
- Formulas: count, low, median and high ranges cover all competitors and leave out the subject. Cached values are correct.
- Notes definitions are unchanged from November, and the tabs and columns are the same. The Sources tab matches the inputs.
- Message claims (counts, coverage changes, n/a cells, W-01 website and board figures, 52 and 8) all agree with the files.
- Page images: no cut-off or overlapping content that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: 14 competitors around 215 East 31st (E-01 to E-13 plus new 245 East 35th, The Larkin Garage, 84 spaces, as E-15) and 11 around 222 West 76th (W-01 to W-11). Follows from Active DCWP licenses within 0.25 mile by coordinates; expired and surrendered licenses are left out. The nearest competitor not covered is beyond 0.26 mile.
   - The work **agrees**
2. Garage changes: E-14 Bellmore, 311 East 32nd, removed (license Surrendered, being demolished); E-15 added (licensed 12/11/2025, monthly n/a); E-10 Lex 28, 137 East 28th, stays as Closed in every rate column (license Active, slab repairs from January 12); E-06, 245 East 29th, moved from Belden to Crosley with new license 2121473-DCWP. No such changes on the west side.
   - The work **agrees**
3. East competitors, count / low / median / high, tax included: 1 hr 12 / 26.00 / 29.80 (29.795) / 36.00; 2 hr 12 / 38.00 / 43.40 / 50.00; 4 hr 12 / 49.00 / 55.82 / 64.00; 10 hr 12 / 50.00 / 58.00 / 64.00; 24 hr 12 / 63.92 / 69.50 / 80.00; early bird 11 / 29.59 / 34.00 / 42.00; monthly 11 / 562.28 / 633.31 / 725.00. Cent differences from rounding are fine.
   - The work **agrees**
4. West competitors, count / low / median / high, tax included: 1 hr 11 / 26.04 / 30.78 / 35.00; 2 hr 11 / 39.06 / 46.17 / 56.82; 4 hr 11 / 52.09 / 59.19 / 65.11; 10 hr 11 / 52.09 / 60.37 / 65.11; 24 hr 11 / 62.74 / 75.00 / 79.00; early bird 9 / 30.78 / 35.51 / 39.00; monthly 10 / 704.33 / 781.10 (781.095) / 850.00.
   - The work **agrees**
5. Increment boards: E-07 (320 East 30th) is 28.41 / 39.06 / 60.37 / 63.92 / 73.39 from \$24 first hour, \$9 each added, \$54 maximum to 12 hours, \$62 to 24, plus tax. W-10 (170 West 78th) is 28.41 / 56.82 / 59.19 / 59.19 / 75.76 from \$12 per half hour, \$50 maximum to 10 hours, \$64 to 24, plus tax. Neither has an early bird (None).
   - The work **agrees**
6. Source order: W-01 uses the board read 2/11 (\$32 and \$47), not the Crosley website (\$30 and \$45). W-04 uses the 2/12 re-read (30.78 / 44.98 / 59.19 / 59.19 / 71.03, early bird 33.15, monthly 704.33). E-05 and W-06 are W in all groups; E-09 is P in all groups; W-07 is P for hourly and early bird. E-11 is F for hourly and P for early bird (29.59) and monthly (585.96).
   - The work **agrees**
7. Text entries: W-07 monthly is n/a because ParkLedger last verified it 8/19/2025, more than 90 days before February 12, 2026 (it was 662.90 in November); E-15 monthly is n/a; E-12 monthly is None; E-13 hourly and early bird are None and monthly is 600.00.
   - The work **agrees**
8. Rate changes since November: 52 lines, made up of 3 for the subjects (East 1 hr 29.59 to 30.78 and 2 hr 43.80 to 44.98; West monthly 787.19 to 804.95), 7 for E-10 moving to Closed, 1 for W-07 monthly moving to n/a, and 41 dollar changes at competitors. E-08, E-13 and W-11 have no changes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
