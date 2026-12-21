# Find where the cemetery lake's water goes

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › everyday assignment for O\*NET task 9115

> **O\*NET task:** Study and analyze the physical aspects of the earth in terms of hydrological components, including atmosphere, hydrosphere, and interior structure.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a monthly water balance for a leaking cemetery lake from logger, meter, weather and boring records, and write the board a letter on where it leaks. |
|:---|:---|
| Employer (invented) | Blackland Lake & Pond, Dallas, TX |
| To hand over | Excel water balance workbook and a Word letter of up to 3 pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **30 minutes**, so 98.2% of a person's time is saved (three judges: 30 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Mensah, Director of Operations, Cedar Hollow Memorial Park  
> **To:** Alice Fox, Hydrologist, Blackland Lake & Pond (afox@blacklandlakeandpond.com)  
> **Date:** Tuesday, April 7, 2026, 11:52 AM  
> **Subject:** Memorial Lake - where is the water going?
>
> Alice,
>
> Typing this between a service and a budget meeting, so sorry if it's choppy.
>
> Your guys pulled the loggers last Wednesday, so you should have the full Aug 1 to Mar 31 record now. I've put it in a folder with Jamal's lake log (pump meter, city fill meter, gauge, piezometers), our weather station, the survey sheet and the 2021 boring logs.
>
> We shut irrigation off in mid November and I was STILL buying city water in January to keep that lake up. It runs us \$5.42 per 1,000 gallons all in. My board wants to know why.
>
> What I need:
>
> 1. A month by month water balance for the lake, everything in and everything out, so I can see how much is evaporation and how much is going into the ground. Acre-feet is fine but give me gallons on the totals.
> 2. How fast it leaks at different lake levels. Debra Stephens, our treasurer, asked if we could just run the lake lower and save money. Use 509.5 as the example, that's about as low as the families will put up with.
> 3. Where it's getting out. Frank Schultz chairs the grounds committee and he is sure it's the dam. He has a quote to rebuild the clay core and another to line the entire lake. Is he right? If not, where should we be looking?
> 4. What the leak is costing us.
>
> Please send the Excel workbook with the balance and your calculations, plus a letter to the board, Word, 3 pages at the most with a chart or two. They're smart people but not water people. Both by Friday the 17th, board meets the 21st.
>
> Running to the next one. Thank you!!
>
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHMP\_barometric\_logger.csv](inputs/CHMP_barometric_logger.csv) · CSV table, 244 KB
- [CHMP\_lake\_level\_logger.csv](inputs/CHMP_lake_level_logger.csv) · CSV table, 244 KB
- [CHMP\_lake\_log\_Aug25-Apr26.xlsx](inputs/CHMP_lake_log_Aug25-Apr26.xlsx) · Excel workbook, 17 KB
- [CHMP\_weather\_station\_daily.csv](inputs/CHMP_weather_station_daily.csv) · CSV table, 11 KB
- [Ledbetter\_boring\_logs\_PZ-1\_to\_PZ-4.pdf](inputs/Ledbetter_boring_logs_PZ-1_to_PZ-4.pdf) · PDF, 17 KB
- [Memorial\_Lake\_survey\_sheet\_24-0117.pdf](inputs/Memorial_Lake_survey_sheet_24-0117.pdf) · PDF, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memorial\_Lake\_Board\_Letter.docx](output/Memorial_Lake_Board_Letter.docx) · Word document, 178 KB
- [Memorial\_Lake\_Water\_Balance.xlsx](output/Memorial_Lake_Water_Balance.xlsx) · Excel workbook, 727 KB

Memorial\_Lake\_Board\_Letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memorial_Lake_Board_Letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memorial_Lake_Board_Letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> I've put together the Excel workbook and a three-page letter to the board with two charts. The letter is dated April 17 and needs a signature.
>
> **1. Where the water is going.** Most of the loss is into the ground. From August through March the lake leaked 34.7 acre-feet (11.3 million gallons) and evaporated 15.2 (5.0 million). In January, rain and runoff more than covered evaporation. You bought 2.0 million gallons that month and the lake leaked 2.1 million.
>
> **2. Running it lower.** Debra is right. Each foot lower saves about \$130 a day.
>
> | Lake level | Leak, gallons a day | Cost a day |
> |---|---|---|
> | 511.5 | 74,400 | \$403 |
> | 511.2 (your December to March average) | 68,200 | \$370 |
> | 509.5 | 26,100 | \$142 |
> | Below 508.5 | about 5,000 | \$28 |
>
> The catch is summer. The fill line can't keep up with August irrigation, so a lake that starts at 509.5 would drop about another 0.8 foot a month. Holding 509.5 would mean cutting irrigation by more than a third in the hottest months.
>
> **3. Where it's getting out.** The evidence says it isn't the dam. It points to the bare rock ledge on the west bank below the columbarium, between 508.5 and 510.5. I'd hold off on both of Frank's quotes and get a price to seal just that strip.
>
> **4. What it costs.** The leak took about \$61,000 of the \$109,000 in city water you bought since August. Held near your winter level all year, it would run about \$135,000 a year.
>
> **Before the meeting:**
> - **Dye test:** Do this before anyone spends money on a repair, and before you lower the lake. Only one test well shows which bank is leaking.
> - **Columbarium:** The water is escaping into the bank below it, so an engineer should take a look. This is in the letter, and you may want to tell the board before they read it.
> - **Missing prices:** Frank's quotes weren't in the folder, and I don't have a price for sealing the ledge.
>
> **What I assumed:**
> - **Evaporation:** It's calculated from your weather station, not measured. That is the main reason the leak total is only good to about 10%.
> - **Storm runoff:** It wasn't measured, so I worked it out from how much the lake rose.
> - **Yearly costs:** They assume one lake level all year. I have no records for April through July.
> - **Record problems:** The lake logger hung at a different depth after December 10, and there were some missed readings. I corrected for both, and the Data notes sheet explains how.
>
> Files are in output/:
> - Memorial_Lake_Water_Balance.xlsx
> - Memorial_Lake_Board_Letter.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 50 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The water balance, leak rates, costs and west bank finding hold up. But the letter clears the dam without mentioning a warning sign there, and its lake-lowering step could breach the families' limit in summer.
  - Tell the board in the letter that water pressure at the dam's foot rose half a foot in February and March, the ground was soft, and an engineer should check it. (20 minutes)
  - Rewrite the advice to lower the lake so it depends on cutting summer irrigation, and say that it uses up the water reserve that cushions the summer. (20 minutes)
  - Correct the workbook note blaming rain for the pressure rise at the dam: most came before the heavy rain, so call it unexplained and needing follow-up. (10 minutes)
- **50 minutes** (counts). The water balance, leak rates, costs and west bank finding hold up. But the letter clears the dam without mentioning a warning sign there, and its lake-lowering step could break the families' limit in summer.
  - Tell the board in the letter that water pressure at the dam's foot rose about half a foot in February and March and the ground was soft, and have the engineer check it. (20 minutes)
  - Rewrite the advice to lower the lake before summer: tie it to cutting irrigation by over a third, or delay it, and say the summer water reserve is lost. (20 minutes)
  - Correct the workbook note blaming rain for the pressure rise at the dam: most came before the heavy rain, so call it unexplained and needing follow-up. (10 minutes)
- **55 minutes**. The water balance, leak rates, costs and west bank finding are sound. But the letter clears the dam without mentioning a warning sign there, and its advice on lowering the lake would break the families' limit by summer.
  - Tell the board that water pressure at the foot of the dam rose about half a foot in February and March and the ground was soft, and have the engineer check it. (25 minutes)
  - Rewrite the advice to lower the lake before summer: tie it to an irrigation cut or later timing, and say the summer reserve is lost and the families' limit would be broken. (20 minutes)
  - Correct the workbook note blaming rain for the pressure rise at the dam, since most of it came before the heavy rain; call it unexplained and needing follow-up. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The letter clears the dam without telling the board that water pressure at the dam's toe rose about half a foot in February and March, or that staff found the toe soft. It should disclose both and ask the engineer to check. *(missing)*
2. The letter says to shut the fill valve and drop the lake to 509.5 just before summer, without tying that step to an irrigation cut. The lake would then fall below the families' limit, and the lost summer reserve goes unmentioned. *(reasoning or advice)*
3. The workbook blames the pressure rise at the dam's toe on more than 4 inches of rain. Most of the rise came before that rain, when only 0.15 inch had fallen. It should be reported as unexplained and followed up. *(reasoning or advice)*

Slips that would do no harm:

1. The letter lists 3.8 million gallons of storm runoff beside metered amounts and says everything was tracked. Runoff was never measured; it is whatever made storm days balance. The board should be told it is an estimate. *(missing)*
2. The workbook calls its 'Not explained' column a real check on the balance. The leak rate was fitted to the same days and storm days are forced to zero, so the near-zero total proves little. *(reasoning or advice)*
3. The leak chart's axes cut off three measured days, including the two lowest readings, without saying so. The axes should be extended or a note added; the trend line itself does not change. *(layout or craft)*

The verdict: The water balance, leak rates, costs and the case for the west bank ledge are sound and clearly explained. But the letter leaves out a warning sign at the dam's toe and advises lowering the lake before summer without the irrigation cut that requires.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns messy logger and meter records into a sound leak curve, then uses four separate findings to point to the west bank ledge. | It turns messy logger, meter and well records into a sound leak-versus-level curve, and gives the board plain answers with costs. | It turns messy logger and meter records into a sound, traceable balance, and shows with four lines of evidence that the leak is the west ledge. |
| What holds it back | The letter tells the board the dam is not the leak without mentioning the rising water pressure and soft ground at its toe. | The letter clears the dam without telling the board about rising water pressure and soft ground at its toe. | The letter clears the dam without telling the board that the toe was soft and water pressure there rose half a foot. |
| Why this grade | All four questions get clear, well-supported answers, and the board is steered away from two costly wrong repairs. The unmentioned dam-toe warning and loosely timed drawdown advice are real gaps, but most professionals would deliver less. | All four questions are answered correctly, with careful calculations and a readable letter. It stops short of top marks because the board isn't told of a dam warning sign, and the lake-lowering step ignores its own summer caution. | All four questions get clear, well-supported answers, and the board is steered away from two wrong repairs. Leaving out the warning sign at the dam and glossing over the summer drawdown keep it from the top grade. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The water balance, leak rates and west bank finding are sound and clearly explained. But the letter clears the dam while leaving out a warning sign at its foot, which the board must know before deciding.
  - Tell the board that the test well at the dam's foot rose half a foot, unexplained, with soft ground there; recommend checking it, and correct the workbook note blaming rain. (30 minutes)
- **30 minutes** (counts). The water balance, leak rates, location and advice are sound, and the small cost and summer-drop errors change no decision. But the letter clears the dam while leaving out a warning sign there, which a board must know.
  - Tell the board about the unexplained water rise and soft ground at the dam's foot, recommend an engineer check it, and correct the workbook note blaming rain. (30 minutes)
- **30 minutes**. The water balance, leak rates and west bank finding are sound, and the small cost and summer-drop errors change no decision. But a letter clearing the dam cannot stay silent about an unexplained water rise at its foot.
  - Tell the board that water in the test well at the dam's foot rose half a foot, unexplained, and should be checked; correct the workbook note blaming rain. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook blames rain for a half-foot rise in the test well at the foot of the dam, but most of the rise came before the heavy rain. The letter never mentions the rise or the soft ground there; the board should be told it is unexplained. *(reasoning or advice)*
2. The message and workbook summary say the leak took \$61,000 of the \$109,000 in city water bought. That prices all leaked water, including rain and runoff. The workbook's own no-leak calculation gives about \$56,000, which the letter and message never mention. *(fact or figure)*

Slips that would do no harm:

1. The letter says a lake starting summer at 509.5 feet would drop another 0.8 foot a month. That ignores the leak slowing as the lake falls. The workbook's own figures give about 0.65 foot the first month and 0.4 after. *(reasoning or advice)*

The verdict: The water balance, leak rates and case for the west bank ledge are sound and clearly explained. But the board is not told about an unexplained water rise at the foot of the dam, and the message overstates how much purchased water the leak took.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns messy logger and meter records into a closed monthly balance and a clear leak-by-level curve that points convincingly to the west bank ledge. | It turns messy logger and meter records into a closed monthly balance and a clear leak-versus-level curve that pins the leak on the west bank ledge. | It fits leak rate to lake level from 205 rain-free days, and ties the shut-off level to the exposed west bank ledge. |
| What holds it back | The board letter leaves out the unexplained water rise and soft ground at the foot of the dam, which the workbook puts down to rain. | The letter clears the dam without telling the board that the test well at its foot rose half a foot and the ground there was soft. | The letter tells the board staff saw no flow at the dam but omits the soft toe and the unexplained rise in the well there. |
| Why this grade | All four questions get sound, usable answers, hidden data problems were caught, and the board is steered from two wrong repairs. The unreported dam-toe rise and slightly high cost figure matter, but don't change the decision. | All four questions get clear, well-supported answers a lay board can act on, with careful handling of data faults. The unmentioned rise at the dam's foot and a slightly overstated cost do not change the advice. | All four questions get clear, well-supported answers and sound advice against two costly repairs. The leak cost is somewhat overstated, and a warning sign at the foot of the dam should have reached the board. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says PZ-2 in the dam 'is 501.6 to 501.8 now'. The readings run from about 501.5 to 501.8.
  - Dropped: The note says 'now'. Readings from Dec 29 to Mar 30 are 501.60 to 501.76, which fits; the 501.48 to 501.54 readings are from fall.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Transcription: all 5,839 hourly lake and barometer readings, the raw pump, city and gauge readings, daily rain and ETo, and the stage-area-storage table match inputs/. No differences.
- Balance totals (leak 34.7 ac-ft, evaporation 15.2, city 61.8, irrigation 33.2, spill 1.6) reproduce on a LibreOffice recalculation, and no formula errors were found.
- Leak curve refitted from the workbook's daily rain-free values: slope 0.0741 ac-ft/day per ft, base 0.0161, start at 508.64 ft. Matches. The letter's leak and cost table is right.
- Sensitivity sheet: re-ran the base case and all 9 changes. Every saved value reproduces.
- Logger re-hang on Dec 10, daylight-saving offset, missed readings and the unlogged Feb 22 valve opening: all handled correctly.
- Penman open-water evaporation run on the station data gave about 29% more than ETo x 1.05. The workbook says about 26%, which is close enough.
- Survey drawing: contour spacing at the ledge scales to about 11 ft per ft of drop, so the 17 ft exposure and 10,000 sq ft seal area are reasonable.
- Piezometer elevations and the 2021 boring log comparisons are correct. The explanation given for the rise in the dam-toe well fails against the rain record.
- Summer drawdown from 509.5: ran the workbook's own August 2025 daily terms forward with the leak changing with level. Got a 0.65 ft drop in the first month, not 0.8.
- No-leak check sheet compared with the headline cost: \$56,129 avoided, against \$61,000 quoted.
- Letter is 3 pages with 2 charts. Page images show nothing overlapping or unreadable. All four of Carol's questions are addressed.

Inspector 2:

- Compared all raw logger, barometer, weather, meter and gauge values in the workbook with inputs/: they match. Missed readings and the Dec 10 re-hang are handled correctly.
- Recalculated the workbook in LibreOffice: no errors, and the base case reproduces (leak 34.66 ac-ft, evaporation 15.23, city water 61.79).
- Re-ran the Sensitivity cases by changing Inputs: every row reproduces, apart from trivial rounding on the city-meter-high row.
- Refit leak against level with a straight line, a curve and split ranges: about 74,000 gal/day at 511.5 and 26,000 at 509.5 hold up.
- Checked spillway hours and flow, storage interpolation, unit conversions, daylight-saving shift and monthly sums: all correct.
- Scaled the west bank slope from the survey contours: about 9.7 ft per ft, so the 10:1 slope and 17 ft of exposed bank are fair.
- Checked boring log, survey and piezometer figures quoted in the letter: correct.
- Checked the toe piezometer rise against daily rain: the rain explanation does not fit the dates.
- Compared the leak cost in the letter and message with the workbook's own No-leak check: they differ.
- Looked at the letter pages and charts: 3 pages, two readable charts, and tables that agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lake level record: lake minus barometric pressure x about 2.31 ft/psi, tied to the Monday staff gauge (zero = 500.00). Sensor sits near el. 503.08 before the Dec 10 download and about 502.95 after, a shift of roughly 0.13 ft. Level starts Aug 1 near 511.4, bottoms near 506.9 on Oct 1, peaks near 512.2 on Mar 7 and ends Mar 31 near 511.05.
   - The work **agrees**
2. Eight-month balance, ac-ft (Aug 1-Mar 31): in = rain on lake about 9.1, runoff about 12-13 (closing term), city fill 61.8 (20.1 million gal); out = irrigation 33.2 (10.8 million gal), evaporation about 15-16 (ETo x about 1.05; 14.5-18 for other accepted methods), seepage about 35 (32-36; about 11.3 million gal), spillway about 1.9 on Mar 7-8; storage change about -1.9. Seepage is roughly twice evaporation.
   - The work **agrees**
3. Monthly seepage, ac-ft (about): Aug 5.2, Sep 1.2, Oct 0.4, Nov 2.4, Dec 6.4, Jan 6.5, Feb 5.9, Mar 6.9. Monthly evaporation: Aug 3.7, Sep 2.4, Oct 1.5, Nov 1.3, Dec 1.1, Jan 1.4, Feb 1.6, Mar 2.3. In Dec-Feb, with irrigation off, about 18.8 ac-ft seeped, about 4 evaporated and 20.6 of city water was bought.
   - The work **agrees**
4. Leak rate against level, from days without rain or runoff: only about 3 gpm (within error of zero to 5) below about el. 508.6, then rising about 17-18 gpm per foot. Roughly 8-10 gpm at 509, 17-18 at 509.5, 26-27 at 510, 44 at 511, 52 at 511.5.
   - The work **agrees**
5. Running the lake at 509.5 instead of about 511.3 cuts the leak from about 48 to about 17 gpm, saving about 30 gpm, or about \$240-250 a day and \$7,000-7,500 a month when the lake is being topped up. It does not stop the leak, and it gives up about 9 ac-ft of irrigation storage (30.7 down to 21.4), though it leaves more room to catch runoff.
   - The work **agrees**
6. It is not the dam, on this evidence. PZ-2 (about 501.5-501.8) and PZ-3 (about 497.5-498.6) barely move while the lake swings 5 ft; PZ-2 boring shows uniform clay fill keyed into fresh chalk; no toe flow was seen. PZ-1 stays about 506.0-507.3, with clay over tight, clay-filled chalk.
   - The work **agrees**
7. The leak is most likely the exposed weathered chalk ledge on the west bank. PZ-4 tracks the lake about a foot lower when it is above 508.6 (about 510.1-510.4 at high pool) and drops to about 506.8 when it is not. Boring PZ-4 has open-jointed chalk at el. 510.6-508.5 with total loss of drilling water; the survey and log note a bare ledge about 210 ft long at 508.5-510.5. So investigate (dye test, inspection at low pool) and seal that strip before paying for a dam core or full liner.
   - The work **agrees**
8. Cost at \$5.42 per 1,000 gal: the leaked water is worth about \$61,000 over eight months (range about \$56,000-63,000), about \$33,000 of it in Dec-Feb, against about \$109,000 of city water bought. Not all leaked water was bought water, so the \$61,000 is replacement value, an upper figure for savings.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
