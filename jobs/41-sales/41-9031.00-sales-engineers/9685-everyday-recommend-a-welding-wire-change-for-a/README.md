# Recommend a welding wire change for a trailer line

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Engineers](../README.md) › everyday assignment for O\*NET task 9685

> **O\*NET task:** Recommend improved materials or machinery to customers, documenting how such changes will lower costs or increase production.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recommend which trialed wire and gas set-up a trailer manufacturer should adopt, documenting the cost savings, payback and weekly output in a written proposal and workbook. |
|:---|:---|
| Employer (invented) | Dunmore Welding & Gas, Austin, TX |
| To hand over | Word recommendation and Excel savings workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 15) |
| Left for a person after the AI | **15 minutes**, so 98.2% of a person's time is saved (three judges: nothing, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Billy Fuller <bfuller@coltontrailer.com>  
> **To:** Monique Moreno <mmoreno@dunmoreweld.com>  
> **Cc:** Tariq Campbell <tcampbell@dunmoreweld.com>; Carmen Lane <clane@coltontrailer.com>  
> **Date:** Tuesday, March 10, 2026, 7:12 AM  
> **Subject:** GN-25 frame line wire change: need your recommendation by Friday
>
> Monique,
>
> I have 20 minutes on Monday with Amy Coleman (VP operations) and Douglas George (controller) to decide the wire change on the GN-25 frame line. I need your recommendation by end of day Friday. Two files:
>
> 1. A written recommendation in Word, three or four pages, that I can hand to Amy and Douglas. Pick one of the two set-ups Tariq ran in February, or tell us to stay put. Cover what changes at which stations and what doesn't, savings per frame and per year, what we pay up front, and payback. Show both set-ups against today. Amy will ask why not the cheaper wire.
>
> 2. The Excel workbook behind it, with live formulas. Douglas will change the labor rate, frame count and wire price and expects everything to follow.
>
> Also tell us how many frames a week the line will hold after the change, same crew, same shifts. We're flat out at 22 and Sales wants 27. If this doesn't get us to 27, say what's in the way.
>
> The last outfit that pitched us held operating factor constant, and Douglas took it apart in a minute. Fit-up and handling per frame don't shrink because the wire runs faster. Count arc time, cleanup, wire and gas. Nothing softer.
>
> Attached so we're all on the same paper:
>
> - Colton_GN25_frame_line_data.xlsx (Carmen's weld schedule, time study, station equipment, rates)
> - Trial_report_TR-26-0217.pdf
> - Quote_Q-260304-118.pdf
> - MC-70_Ultra_data_sheet.pdf
> - Colton_2025_purchases.csv (from your branch, good for checking the wire and gas numbers)
>
> Use the rates on Carmen's sheet. Douglas has signed off on them.
>
> Billy Fuller  
> Manufacturing Engineering Manager  
> Colton Trailer Manufacturing

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Colton\_2025\_purchases.csv](inputs/Colton_2025_purchases.csv) · CSV table, 8 KB
- [Colton\_GN25\_frame\_line\_data.xlsx](inputs/Colton_GN25_frame_line_data.xlsx) · Excel workbook, 18 KB
- [MC-70\_Ultra\_data\_sheet.pdf](inputs/MC-70_Ultra_data_sheet.pdf) · PDF, 4 KB
- [Quote\_Q-260304-118.pdf](inputs/Quote_Q-260304-118.pdf) · PDF, 4 KB
- [Trial\_report\_TR-26-0217.pdf](inputs/Trial_report_TR-26-0217.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Colton\_GN25\_wire\_change\_recommendation.docx](output/Colton_GN25_wire_change_recommendation.docx) · Word document, 110 KB
- [Colton\_GN25\_wire\_change\_workbook.xlsx](output/Colton_GN25_wire_change_workbook.xlsx) · Excel workbook, 52 KB

Colton\_GN25\_wire\_change\_recommendation.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Colton_GN25_wire_change_recommendation.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Colton_GN25_wire_change_recommendation.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Billy,
>
> The Word recommendation and the Excel workbook are ready for Monday.
>
> **Recommendation:** change stations 1–9 to set-up B (MC-70 Ultra .052 on 90/10 gas). Leave stations 10–12 as they are.
>
> | Against today | Set-up A | Set-up B |
> |---|---|---|
> | Saving per frame | \$150 | \$188 |
> | Saving per year, 1,100 frames | \$165,357 | \$207,300 |
> | Up front, including training time | \$36,157 | \$38,633 |
> | Payback | 2.6 months | 2.2 months |
> | Frames a week | 25 | 25 |
>
> **27 a week:** neither set-up gets you there. Station 11 takes 168 minutes a frame, and 27 a week needs 158 or less. If its 12 minutes of cleanup can move to station 12, B holds 27.3 a week and A stops at 26. Nobody has tried that move, so please check with Carmen that those welds can still be reached at station 12.
>
> **What Douglas may go after:**
> - **The saving is all labor.** On B, your wire and gas bill goes up \$26,770 a year. The saving depends on using the freed hours, as Carmen's rate sheet says you will.
> - **There is a fair case for A.** Until station 11 is relieved, both set-ups stop at 25 a week. If he only counts hours that go into extra frames, A beats B, \$150,300 to \$103,900 a year. I put this in the recommendation so he hears it from us first.
> - **The trial was only three frames per set-up.** B still pays back inside 12 months if just 28% of the time saving shows up.
>
> Fit-up and handling stay at 1,019 minutes a frame throughout. Calculated arc time is 536 minutes against Carmen's logged 537. Wire and gas come within 3% and 6% of your 2025 invoices.
>
> **For Douglas:** labor rate, frame count and both wire prices are the darker yellow cells at the top of the Inputs sheet, with results beside them. I changed all four as a test and everything followed.
>
> **Assumptions and open items:**
> - Steel density is a handbook figure I added; it wasn't in your files.
> - The quote gives no lead time for the weld procedure qualification. Confirm that before anyone sets a changeover date.
> - Quoted prices hold through April 30.
>
> Monique
>
> Files are in output/:
> - Colton_GN25_wire_change_recommendation.docx
> - Colton_GN25_wire_change_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The recommendation and main figures hold up and answer every question asked. But the controller will change the yearly frame count, and one supporting test then wrongly shows the recommended option losing money.
  - Fix the workbook's stricter savings test so extra frames count from today's output of about 1,100, then relabel it and check it at several yearly frame counts. (20 minutes)
- **20 minutes** (counts). The recommendation, costs and payback are sound and answer every question asked. But the controller will change the frame count, and one savings test then wrongly shows the recommended option losing money.
  - Fix the workbook's stricter savings test so extra frames are counted from today's output of about 1,100 a year, then try several frame counts to confirm it behaves. (20 minutes)
- **20 minutes**. The recommendation, costs, payback and weekly output hold up. But the controller will change the yearly frame count, and one savings test then wrongly shows the recommended wire losing money, which would undermine the case on Monday.
  - Correct the workbook's stricter savings test so extra frames are counted from today's output of about 1,100, then check it at several yearly frame counts. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's stricter savings test breaks when the yearly frame count changes. At 1,250 frames it shows set-up B losing \$30,421 with no payback, while the Summary shows \$235,568 saved. Extra frames should be counted from today's output of about 1,100. *(does not work)*

The verdict: The recommendation is clear and well supported: its savings, up-front cost, payback and weekly output all check out against the customer's data. One secondary savings test in the workbook gives false losses when the controller raises the frame count, as he plans to.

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
| What it does best | It holds fit-up time fixed, matches the customer's own records, and names station 11 as what blocks 27 frames a week. | It holds fit-up time constant, matches today's figures to logged times and invoices, and names station 11 as what blocks 27 frames a week. | It gives a firm, checked recommendation with honest savings and names station 11 as the reason the line stops at 25 frames, not 27. |
| What holds it back | A secondary strict savings test in the workbook gives a false loss when the controller raises the yearly frame count. | The workbook's stricter savings test gives a false loss for set-up B when the controller raises the frame count, which he said he would do. | A secondary savings test in the workbook gives a false loss when the controller raises the yearly frame count, which he said he would do. |
| Why this grade | Savings, up-front cost, payback and weekly output are right and traceable, and it argues the cheaper wire's case honestly. The one broken test sits in a side block; the main results still follow the inputs. | The recommendation, costs, payback and weekly output are right, and the main workbook results follow every input. It answers the hard questions candidly. One secondary test breaks at higher frame counts, but the decision still stands. | The main savings, upfront cost, payback and weekly output are right, tie to the customer's own records and update live. It answers every question asked. The one broken test sits on a side sheet and leaves the decision unchanged. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The savings, costs, payback and weekly output are right and follow when inputs change. The faults are a side test that misleads at higher frame counts and a ten-minute figure rounded from 10.2. Neither changes Monday's decision.
- **15 minutes** (counts). The recommendation, costs, payback and weekly output are sound and answer the request. But the controller will change the frame count, and one savings test he is pointed to then wrongly shows the recommended option losing money.
  - On the workbook's Line rate sheet, make the stricter savings test count extra frames from today's output, so raising the frame count no longer shows a false loss. (15 minutes)
- **20 minutes**. The recommendation, costs and main savings are sound. But the controller will change the frame count, and raising it makes a back-up test wrongly show the recommended wire losing money, which could derail Monday's decision.
  - Correct the workbook's stricter savings test so extra frames are counted from today's output of about 1,100, then retest it with higher frame counts. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook's stricter savings test measures extra frames against the editable frame count, not today's output. Enter 1,250 frames and set-up B flips to a \$30,421 yearly loss, while the summary shows a \$235,568 saving. The baseline should stay at about 1,100. *(does not work)*

Slips that would do no harm:

1. The recommendation says cutting ten minutes a frame at station 11 lets the line hold 27 a week. Ten minutes gives 26.96, and the workbook's own check says no. The cut needed is about 10.2 minutes; the 12-minute move it suggests does work. *(fact or figure)*

The verdict: A sound, well-supported recommendation: the savings, up-front cost, payback and weekly output all check out, and it is candid about what blocks 27 frames. One secondary workbook test gives misleading losses when the frame count is raised, which the controller plans to do.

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
| What it does best | It holds fit-up time fixed, finds station 11 as the real limit on output, and openly gives the best case for the cheaper wire. | It holds fit-up time fixed, prices only what was allowed, and shows plainly that station 11 stops the line at 25 frames a week. | It holds fit-up time fixed, finds station 11 as the real limit, and openly gives the controller the best case for the cheaper wire. |
| What holds it back | The workbook's stricter savings test gives misleading results when the controller changes the frame count, which he said he would do. | The workbook's stricter savings test goes wrong when the frame count is changed, which is one of the inputs Douglas said he would change. | The workbook's stricter savings test goes badly wrong when the controller raises the frame count, showing a loss on the recommended set-up. |
| Why this grade | The main savings, cost, payback and weekly output figures follow from the customer's own data, and every question is answered candidly. One secondary test in the workbook breaks when frame count changes, but the decision still stands. | The main savings, cost, payback and output figures are right and follow the inputs. It answers every question and admits the case against itself. The one real fault sits in an extra test most people would not have included. | The main savings, costs, payback and weekly output are right, checked against the customer's own records, and follow the controller's changes. One side test breaks when frame count changes, but the recommendation stands and is unusually candid. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt weld metal, arc minutes, cleanup, wire, gas and labor from inputs/ in my own code: \$517.70 today, \$367.37 on A, \$329.24 on B; savings \$165,357 and \$207,300 a year. All match.
- Up-front quantities checked against the station equipment list, trial amps and gun ratings, and the quote: \$36,157 and \$38,633, payback 2.6 and 2.2 months. Correct.
- Line rate by station: 192 min at station 4 today gives 22.2 a week; 168 min at station 11 after the change gives 25.4; moving 12 min to station 12 gives 27.3 on B and 26.0 on A. Correct.
- Break-evens (\$2.58/lb wire, \$18.15/h labor, 28% of the time saving) and drum life of 31 to 37 days at stations 6 to 9: correct.
- Cross-check to 2025 invoices: 69.1 lb of wire and 385 cf of gas a frame against 66.9 and 364 calculated. Correct.
- Recalculated the workbook in LibreOffice with changed labor rate, frame count and both wire prices: main results follow with no formula errors. The strict-test block on Line rate gives misleading results when the frame count is raised.
- Looked at the page images of the Word document and the workbook: readable, figure matches the numbers, document is four pages.

Inspector 2:

- Rebuilt weld metal, arc time, labor, wire and gas from the weld schedule and trial report: 536 / 370 / 287 arc min, \$150.32 and \$188.45 a frame, \$165,357 and \$207,300 a year. All match.
- Rebuilt up-front cost from the quote and station list: A \$36,157, B \$38,633; payback 2.6 and 2.2 months. Match, and the gun, kit and power source quantities are right.
- Rebuilt station times and line rate: today 22.2 (station 4), A and B 25.4 (station 11). Match.
- Checked 2025 invoices: 75,600 lb and 421,100 cf over 1,094 frames give 69.1 lb and 385 cf a frame. Match.
- Checked break-evens (\$2.58/lb, \$18.15/h), the 28% share, operating factor, drum life, spare minutes and training loss. All hold.
- Recalculated the workbook with changed labor rate, frame count, both wire prices and net hours: the Summary, Inputs result panel and paybacks follow, with no error values.
- Set frame count to 1,250, 1,300 and 1,350: the 'Strict test' block on Line rate gives perverse results.
- Set minutes moved from station 11 to 10: the workbook says 27 a week is not held.
- Looked at all four Word pages and the main workbook pages: readable, and the chart matches the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: set-up B (MC-70 Ultra metal-cored .052 with 90/10 gas) at stations 1-9 only. Stations 10-12 stay on ER70S-6 .045 and 75/25 because the work is vertical, overhead or 10/11 ga, outside the wire's range and not trialed.
   - The work **agrees**
2. Weld metal at stations 1-9 is about 54.7 lb per frame (0.5 x leg^2 x length x 0.2836 lb/in3 x 1.15 over 6,378 in of fillet). Arc time per frame: today 8.94 h (logged 537 min, 8.95 h), A 6.17 h, B 4.79 h, with 3/8 in fillets at the 5/16 in rate. Cleanup: 95, 45 and 20 min.
   - The work **agrees**
3. Cost per frame for arc labor, cleanup, wire and gas, stations 1-9: today about \$517.70, A \$367.37, B \$329.24. Savings per frame: A about \$150, B about \$188. Handling time is held constant.
   - The work **agrees**
4. Annual savings at 1,100 frames: A about \$165,400, B about \$207,300 (within about \$500 if logged arc time is the base). B beats A by about \$42,000 a year. Nearly all of it is labor: with B, wire rises about \$29 per frame and gas falls about \$5, so consumables spending goes up about \$27,000 a year.
   - The work **agrees**
5. One-time cost, B: 3 power packages (stations 7-9) \$21,720, 4 guns (stations 3-6) \$1,648, 6 conversion kits (stations 1-6) \$828, mixer and header \$8,750, procedure qualification \$2,850, training 72 h x \$39.40 = \$2,836.80, total \$38,632.80. A: no guns or kits, total \$36,156.80.
   - The work **agrees**
6. Simple payback: B about 2.2 months, A about 2.6 months, both inside Colton's 12-month limit and under \$50,000.
   - The work **agrees**
7. Weekly rate at 71 net h per station: today about 22.1 (station 4, 192 min). After B, stations 1-9 can hold about 27.7 (slowest is station 7, about 153.5 min), but unchanged station 11 at 168 min holds the line to about 25.4, so 25 frames a week. After A the line is also limited to 25 by station 11, and stations 1-9 top out at about 26.0.
   - The work **agrees**
8. Reaching 27 a week needs every station at or under 157.8 min, so about 10 min per frame must come out of station 11, for example by moving work to another station. With A, stations 1-3 (slightly) and 4, 5, 6 and 7 would also be over that limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
