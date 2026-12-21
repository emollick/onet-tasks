# Forecast waste tonnage and fee revenue

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › everyday assignment for O\*NET task 16909

> **O\*NET task:** Develop economic models, forecasts, or scenarios to predict future economic and environmental outcomes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The covering note below is not the whole of it. The AI had sent its note before, and this later message only answers a notice from its own computer.

| What was asked | Build a ten-year forecast of waste tons and disposal fee revenue for a six-county waste district, with base, low and high cases driven by the economy. |
|:---|:---|
| Employer (invented) | Knobs Regional Solid Waste Management District, Louisville, KY |
| To hand over | Excel workbook with forecast model, board tables and chart |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bonnie Simmons <bsimmons@knobsregionalwaste.org>  
> **To:** Svetlana Stevens <sstevens@knobsregionalwaste.org>  
> **Cc:** Keith Watkins; Nicole Flores  
> **Date:** Monday, November 16, 2026, 8:52 AM  
> **Subject:** New ten-year disposal and revenue outlook
>
> Good morning Svetlana,
>
> I hope you got some rest this weekend. It's time to replace our 2021 outlook, and I'm so glad it's you doing it.
>
> I need a new forecast of tons disposed and fee revenue, with a base, a low and a high case. Tons go by calendar year, 2026 (estimated) through 2036, because Nicole needs them for the 2028-2032 area plan. Revenue goes by fiscal year, FY2027 through FY2036, because Keith will build next year's budget on it.
>
> Last time we drew a straight line through the totals, and by 2025 it was about 8 percent too high. The board remembers! This time please build it up from what drives each waste stream, estimated from our own history. The three economic scenarios we bought from Ohio Valley are attached for the cases. Donald Walsh will ask how far to trust it, so please also show how the model would have done on 2023 through 2025 if it had only known our tonnage through 2022, given the economy we actually got.
>
> Please send me one Excel workbook with:
>
> - the two board tables, laid out like the 2021 ones, and a chart of the three cases
> - the model behind them and that 2023-2025 check
> - a short list of your assumptions
>
> Keep the formulas live from the model coefficients through to the tables. Keith will want to change a fee rate or a growth assumption and watch the revenue move.
>
> Attached are the scale data and Jacob's code notes, the Ohio Valley forecast, the new fee resolution, Keith's receipts, Nicole's list of known changes, and the 2021 workbook.
>
> Monday the 23rd would be perfect. That gives us time to go over it together before the December 3 board meeting.
>
> Thank you, as always!
>
> Bonnie
>
> Bonnie Simmons  
> Executive Director  
> Knobs Regional Solid Waste Management District  
> Louisville, Kentucky

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Disposal\_Outlook\_2021.xlsx](inputs/Disposal_Outlook_2021.xlsx) · Excel workbook, 16 KB
- [Known\_changes\_Nov2026.docx](inputs/Known_changes_Nov2026.docx) · Word document, 37 KB
- [OVRE\_six\_county\_forecast\_Oct2026.xlsx](inputs/OVRE_six_county_forecast_Oct2026.xlsx) · Excel workbook, 21 KB
- [Resolution\_2026-09\_Disposal\_Fee.pdf](inputs/Resolution_2026-09_Disposal_Fee.pdf) · PDF, 4 KB
- [fee\_receipts\_FY2013-FY2027ytd.xlsx](inputs/fee_receipts_FY2013-FY2027ytd.xlsx) · Excel workbook, 10 KB
- [tonnage\_codes\_and\_notes.txt](inputs/tonnage_codes_and_notes.txt) · text, 2 KB
- [tonnage\_monthly\_2012-2026.csv](inputs/tonnage_monthly_2012-2026.csv) · CSV table, 58 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Disposal\_Outlook\_2026.xlsx](output/Disposal_Outlook_2026.xlsx) · Excel workbook, 217 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> A leftover background command was stopped when it reached its time limit. It doesn't affect the workbook. It was an early version of my separate cross-check of the forecast, and it hung on a stray command after hitting an error.
>
> I fixed and re-ran that check before finishing. Its tons, fees and revenue match the workbook in all three cases.
>
> Nothing needs to be restarted, and `output/Disposal_Outlook_2026.xlsx` and the covering note above stand as delivered.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the tonnage forecast and the 2023-2025 check from the original data, and they match. Fee rules are followed and formulas are live. The one flaw appears only if a signed recycling start date moves to mid-quarter.
- **Nothing** (counts). I rebuilt the tonnage forecast and it matched. Fees follow the resolution, and changing rates or growth moves revenue correctly. The recycling-date quirk appears only if that date moves mid-quarter, and shifts revenue by under \$2,000 a year.
- **Nothing**. I rebuilt the tonnage forecasts independently and they matched. Changing fees and growth moves revenue correctly, and everything requested is there. The recycling date flaw only appears if a signed start date moves mid-quarter, and its effect is tiny.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone changes the Oldham recycling start to the second or third month of a quarter, the workbook silently treats it as starting the next quarter. It should count the months, as the other dated changes do. The delivered April 2028 start is right. *(does not work)*

The verdict: A sound, complete forecast: the tables, fees, receipts and 2023-2025 check all hold up, and changing fees or growth moves revenue correctly. The one flaw is small: a changed recycling start date that falls mid-quarter is pushed to the next quarter.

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
| What it does best | Formulas run live from the fitted coefficients to the board tables, and the 2023-2025 check is honest about how far to trust the forecast. | Every number runs live from fitted equations to the board tables, with an honest 2023-2025 check that missed total tons by 0.6% or less. | Live formulas run from stream-by-stream estimates through fee rules to the board tables, with an honest 2023-2025 check against the old outlook. |
| What holds it back | The Model sheet is dense for board readers, and an Oldham start date typed mid-quarter is silently pushed to the next quarter. | Some supporting tests are pasted in as fixed results, and moving the recycling start to mid-quarter is silently treated as the next quarter. | Some supporting tests were run outside the workbook, and a mid-quarter change to the Oldham start date is silently pushed to the next quarter. |
| Why this grade | Everything asked for is there and correct: tables matching the 2021 layout, drivers for each waste stream, correct fee rules, signed changes and a fair back-test. Keith can change inputs and see revenue move. Few professionals would deliver this much. | It delivers everything asked, applies the fee rules and known changes correctly, and lets Keith change rates or growth and see revenue move. It tells the board plainly how far to trust it. The only confirmed slip is harmless. | Everything requested is there and correct: three cases, fee rules, known changes, live inputs and a candid track-record test. It reconciles to receipts. The one known slip doesn't affect any delivered number. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The workbook has both board tables, charts, the model, the 2023-2025 check and the assumptions. Changing a fee or growth rate moves revenue correctly. The odd message and the quarter-only recycling date change none of the delivered figures.
- **Nothing** (the middle answer). The workbook has both board tables, the charts, a live model, the 2023-2025 check and the assumptions, and it matches the source records. The odd message and the quarter-only recycling date change no delivered figure.
- **Nothing**. I rebuilt the tonnage forecast and fee rates from the source files and they matched. Changing fees and growth moves revenue properly. The odd cover message and the quarter-only recycling date don't affect the delivered figures.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Replace the message with a short cover note to Bonnie introducing the workbook, giving the main tonnage and revenue results for the three cases, the 2023-2025 check result and the key cautions.
- **20 minutes** (counts). Replace the message with a short cover note to Bonnie that introduces the workbook, gives the main tonnage and revenue results for the three cases, and states the key cautions.
- **20 minutes**. Replace the message with a short cover note to Bonnie introducing the workbook, giving the main tonnage and revenue results, how the 2023-2025 check came out, and the key cautions.

### Confirmed mistakes

Mistakes that matter:

1. The message to Bonnie is a technical note about a stopped background command. It points her to a "covering note above" that was never supplied, and gives no forecast results or cautions. It should have briefly introduced the workbook and its main findings. *(missing)*

Slips that would do no harm:

1. The Oldham recycling start date can be edited but only works in whole quarters. Entering May 1 or June 1, 2028 gives the same result as July 1, with no warning, while the other two dates adjust by month. The delivered April 1 date is correct. *(does not work)*

The verdict: The workbook is sound: its forecasts, fees, revenue and 2023-2025 check hold up, and changing a fee or growth rate moves the tables correctly. The message sent with it is the weak point, offering no findings and citing a covering note that is missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | A fully live, driver-based forecast that matches past receipts, handles every known change and fee rule correctly, and tests itself honestly on 2023-2025. | A live, driver-based workbook that applies the fee resolution and known changes correctly and tests itself honestly against 2023-2025. | A live, stream-by-stream model that applies the fee resolution and known changes correctly, with an honest 2023-2025 check against the old outlook. |
| What holds it back | The message is a stray technical note citing a covering note that never arrived, so Bonnie gets no summary of findings or cautions. | The message is a stray technical note citing a covering note that never arrived, so Bonnie gets no summary of findings or cautions. | The message to Bonnie is a stray technical note about a background command, citing a missing covering note and giving no findings. |
| Why this grade | The one workbook requested is complete, correct, easy to adjust and frank about its limits, beyond what most professionals would deliver. The confusing message is a real lapse, but the workbook explains itself. | The workbook delivers everything asked, with correct fee rules, working inputs and a candid accuracy check, beyond what most would manage. The confusing message is a real lapse, but the workbook explains itself and is usable. | The workbook delivers everything requested, with sound estimates, easy-to-change inputs and a frank account of how far to trust it. The useless message is embarrassing, but the workbook explains itself and is ready to use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-estimated all three stream equations from the raw CSV and the Ohio Valley file: coefficients, standard errors and R-squared match the Model sheet
- Rebuilt tons for 2026-2036 and net revenue for FY2027-FY2036 in all three cases independently: tons match within about 5 a year and revenue within about \$10
- Checked the fee path against Resolution 2026-09 (annual-average CPI, 0-3% limits, rounding to the cent, half-cent up on the special fee, 2% allowance): correct in all three cases
- Checked Oldham recycling phase-in, Hollis Creek start, sludge contract end and the Pay-as-you-throw exclusion against Nicole's memo: correct in timing and tons
- Redid the 2023-2025 check using tonnage through 2022 and the actual economy: total misses of +0.6%, -0.1% and +0.1% confirmed, as are the 2021 outlook misses of 6.5% to 8.3%
- Re-ran the fixed-text side tests (pandemic quarters, time trend, permit lags, Crestwood step, fee response, other starting years): the stated results hold, reading the other-start tests as three-year checks
- Changed fee rates, growth rates, start dates and the sludge date in Inputs and recalculated: tables and revenue move correctly and the tie-outs still agree
- Compared the embedded scale data row by row with the CSV (1,984 rows, no differences) and looked at all 14 page images: tables and charts are readable and match the numbers
- Read message.md against the files handed over: it refers to a covering note that is not there

Inspector 2:

- Refitted all three regressions and the special-waste averages from the raw CSV and the Ohio Valley file: coefficients, standard errors and fit match the Model sheet
- Rebuilt base, low and high tons for 2026-2036 independently: every stream and total matches Board Table 1
- Rebuilt fees from Resolution 2026-09 (CPI lag, 0-3% limits, cent rounding, half-cent up, 2% allowance) and FY2027-FY2036 revenue: all three cases match Table 2
- Known changes (Oldham 50/80/100% phase-in, Hollis Creek 540 tons a month, sludge ending December 31, 2028): timing and tons are right in all three cases
- 2023-2025 check refitted on data through 2022 with the actual economy: misses of +0.6%, -0.1% and +0.1% on the total confirmed; 2021 outlook misses of 6.5% to 8.3% confirmed
- Re-ran the 'run outside this workbook' claims (pandemic quarters, time trend, permit timing, Crestwood step, real fee, autocorrelation, five other start years): all reproduce
- Recalculated the workbook in LibreOffice: no change in the board tables, no error cells, all 28 tie-outs agree
- Changed 18 inputs one at a time (fees, cap, growth rates, coefficients, start and end dates): revenue and tons moved correctly except for a mid-quarter Oldham start date
- Looked at the page images and chart ranges: tables and three-case charts are readable and point to the right data
- Read message.md against the folder: it refers to a covering note that is not there

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Driver relationships estimated from quarterly history (2012Q1-2026Q3, log-log with seasonal terms): residential tons per resident to real income per person about 0.36 (0.35-0.45 depending on how the 2020-21 pandemic year and any trend are handled); commercial tons to jobs about 0.80; C&D tons to housing permits about 0.60. Special waste has no economic driver: sludge about 13,200 tons a year, other special about 6,100.
   - The work **agrees**
2. Base tons disposed, excluding disaster debris: about 322,300 in 2026, 328,200 in 2027, 334,700 in 2028, 323,800 in 2029, 332,200 in 2032 and 342,500 in 2036. Reasonable model choices move these by about 1-2 percent. The drop in 2029 comes from the sludge contract ending.
   - The work **agrees**
3. Low and high totals using the Downside and Upside scenarios: about 318,300 and 341,100 tons in 2028; 318,500 and 345,600 in 2032; 326,100 and 361,100 in 2036.
   - The work **agrees**
4. Known changes are carried in all three cases: Oldham recycling takes out 3,108 tons a year at full effect (14,800 x 0.21), 50% for 2028Q2-2029Q1, 80% for 2029Q2-2030Q1, 100% after; the foods plant adds 6,480 tons a year from October 2027 (1,620 in 2027); sludge is zero from January 2029. Bullitt pay-as-you-throw is left out.
   - The work **agrees**
5. Base standard fee: \$4.10 in FY2027, \$4.60 FY2028, then CPI-adjusted to \$4.72 FY2029, \$4.84 FY2030, \$4.95 FY2031, \$5.06 FY2032, \$5.17 FY2033, \$5.28 FY2034, \$5.40 FY2035, \$5.52 FY2036. High case hits the 3.0% cap for FY2029 (\$4.74) and FY2030 (\$4.88) and reaches \$5.67 in FY2036; low case is \$4.70, \$4.77 and \$5.34 for the same years. Special rate is half, half-cents rounded up.
   - The work **agrees**
6. Net fee revenue after the 2% operator allowance, base: about \$1.27 million FY2027, \$1.45 million FY2028, \$1.49 million FY2029, \$1.63 million FY2032 and \$1.83 million FY2036. Low and high: about \$1.40 and \$1.48 million in FY2028, \$1.69 and \$1.98 million in FY2036.
   - The work **agrees**
7. Check using data through 2022 and actual drivers: total tons for 2023, 2024 and 2025 come out within about 1 percent of actual (+0.6%, -0.1%, +0.1% in the reference model), against +6.5%, +7.0% and +8.3% for the 2021 straight line.
   - The work **agrees**
8. Tons times rates less 2% reproduces Keith's receipts exactly, for example FY2026 net of \$1,258,352, when disaster debris is left out and special waste is charged at half rate.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
