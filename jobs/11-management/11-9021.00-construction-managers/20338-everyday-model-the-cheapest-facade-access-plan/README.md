# Model the cheapest facade access plan

[All jobs](../../../README.md) › [Management](../../README.md) › [Construction Managers](../README.md) › everyday assignment for O\*NET task 20338

> **O\*NET task:** Evaluate construction methods and determine cost-effectiveness of plans, using computer models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel model comparing frame scaffold, mast climbers and swing stages on each side of a mill building, then recommend the cheapest mix and its finish date. |
|:---|:---|
| Employer (invented) | Buffalo Creek Masonry Restoration, Inc., Greensboro, NC |
| To hand over | Excel workbook with live formulas and a one-page answer tab |
| Time a person needs from scratch | **13 hours** (three estimates: 10, 13, 14) |
| Left for a person after the AI | **20 minutes**, so 97.4% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ops meeting, Tue 1/13/26, 7:00 am, shop**  
> Typed by Jeffrey Reid between this and the bank, so it's rough  
> There: me, Timothy, Mei, Hassan, you
>
> 1. Thornhill punch list: Timothy closes it this week.
> 2. Silica fit tests: Hassan, 1/22, everybody goes.
> 3. **Job 2603, Pomeroy Mill Bldg 2. ACTION: you, as PM. Need it Friday 1/16.**
>
> We bid frame scaffold on all four sides. Mei now has mast climber and swing stage quotes too. Joyce at Reedy Fork needs a yes or no from us by 1/23, and I want to know what's really cheapest before I call her.
>
> Build me an Excel model:
>
> - Price every access method on every side where it can work: crew labor, access, GCs, days.
> - Then run every mix across the four sides. It doesn't have to be one method for the whole building.
> - Cheapest plan, its finish date, and how it compares with frames all round like we bid. Include LDs if a plan runs late.
> - Timothy doesn't trust the mast climber hours, we've only done two jobs with them. Run it all again with those hours 15% worse. If the pick changes, show me what it changes to and what our first pick would cost us in that case.
> - Live formulas, inputs in one place. I'm going to play with crew sizes, rental rates and production, and the answer should move when I do.
> - First tab is the answer on one printed page, with what you'd do and why. That's what I'll have in front of me when I call Joyce.
>
> Materials are the same whichever way we go, leave them out. Our cost only, no markup.
>
> Send me the one .xlsx. Mei put everything in the job folder: takeoff, sketches, the three quotes, Pamela's production history and 2026 rates, Timothy's site walk, and Exhibit C from the contract. Crew sizes and how to count weather days are in Timothy's write-up.
>
> 4. Truck 7 inspection is overdue. Pamela to book.
>
> JR

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2603\_Contract\_Exhibit\_C.pdf](inputs/2603_Contract_Exhibit_C.pdf) · PDF, 3 KB
- [2603\_SK-1\_SK-2\_Plan\_and\_Elevations.pdf](inputs/2603_SK-1_SK-2_Plan_and_Elevations.pdf) · PDF, 7 KB
- [2603\_Site\_Walk\_and\_Crew\_Plan.docx](inputs/2603_Site_Walk_and_Crew_Plan.docx) · Word document, 37 KB
- [2603\_Takeoff\_Rev1.xlsx](inputs/2603_Takeoff_Rev1.xlsx) · Excel workbook, 12 KB
- [Production\_History\_and\_Rates\_2026.xlsx](inputs/Production_History_and_Rates_2026.xlsx) · Excel workbook, 11 KB
- [Quote\_Catawba\_MastClimbers\_4471-B.pdf](inputs/Quote_Catawba_MastClimbers_4471-B.pdf) · PDF, 4 KB
- [Quote\_ReedyFork\_FrameScaffold\_RF-26-0117.pdf](inputs/Quote_ReedyFork_FrameScaffold_RF-26-0117.pdf) · PDF, 4 KB
- [RE\_Pomeroy\_Mill\_swing\_stage\_pricing.eml](inputs/RE_Pomeroy_Mill_swing_stage_pricing.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Job\_2603\_Access\_Plan.xlsx](output/Job_2603_Access_Plan.xlsx) · Excel workbook, 101 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jeffrey,
>
> The Excel model is done, and the first tab prints on one page for your call to Joyce. The cheapest plan is mast climbers on the North and South, swing stages on the East, and frames on the West.
>
> | Plan | Cost, our history hours | Finish | Cost, mast hours 15% worse | Finish |
> |---|---|---|---|---|
> | Cheapest plan | **\$511,603** | 8/25/26 | \$553,696 | 9/4/26 |
> | Frames, with swing stages on the East | \$531,066 | 9/11/26 | **\$531,066** | 9/11/26 |
> | Frames all round, as bid | \$534,012 | 9/11/26 | \$534,012 | 9/11/26 |
>
> None of these runs past 9/18, so there are no LDs.
>
> **What to tell Joyce:** yes to the West frames (\$14,700) and her stand-alone North canopy (\$9,600). Say no to the North and East frames. Ask her to hold her South frame price of \$32,600 to about 5/1. We need her canopy on 3/2, so her 1/23 date still matters.
>
> **Timothy's doubt:** it does change the pick. Once mast hours run about 7% worse, frames with swing stages on the East is cheaper. At 15% worse, our first pick costs \$22,630 more than that plan.
>
> I'd still go with the first pick. Our two mast jobs came in 3% over and 4% under their average, though both were at Millrace. Track the North hours, and if they're heading 8% over, put the South in frames. The North is down 4/16 and the South doesn't start until 5/26.
>
> **Before you commit:**
> - **North sidewalk:** mast climbers stick out 7 ft-6 in on a 10 ft public walk. Joyce and Catawba need to show how the canopy, the bases and the walkway fit together. If they can't, put the North in frames and keep the rest, for \$523,214.
> - **West side:** it's a coin toss, with only \$184 between frames and a mast climber. I chose frames because they leave more alley and don't depend on mast hours.
> - **Frame crew size:** the pick depends on Timothy's 10-man frame crew on the North and South. With 8 masons and 4 tenders there, frames with swing stages on the East comes to \$510,009 and wins. Ask him whether that many would fit.
>
> Change anything yellow on the Inputs tab and the answer moves. The first tab shows a red bar once the numbers differ from today's. I charged labor in whole crew days; the other counting rules and open items are on the last tab.
>
> The file is `output/Job_2603_Access_Plan.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 10 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The costs, dates and cheapest plan check out against the quotes and records, and the model recalculates. But the page has Jeffrey refuse the North scaffold that is its own backup if the platforms don't fit the sidewalk.
  - Change the first page so Jeffrey asks Joyce to hold the North scaffold price and March 2 crew, not refuse them, until the sidewalk fit is settled. (10 minutes)
- **10 minutes** (counts). I recalculated the costs, dates and winning plans from the source files and they match. But the call advice refuses the North scaffold while naming it as the backup, which could lose the March start.
  - On the first page, change the North scaffold answer from a flat no to asking Joyce to hold its price and crew slot until the sidewalk fit is settled. (10 minutes)
- **55 minutes**. The costs, dates and comparisons are right and recalculate properly. But the page has Jeffrey refuse scaffolding he may need as his fallback, and its advice disappears once his changes alter the cheapest plan.
  - Change the first page so Jeffrey asks Joyce to hold the North frame price and March 2 crew slot, not refuse them, until the sidewalk question is settled. (10 minutes)
  - Make the first page still say what to do and why when changed inputs alter the cheapest plan, and stop fixed reasons appearing when they are no longer true. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The page tells Jeffrey to refuse the North scaffold frames, yet its own fallback, if mast climbers don't fit the 10 ft sidewalk, is North frames. Refusing could lose the crew slot for March 2. He should ask Joyce to hold the North too. *(reasoning or advice)*
2. The written advice vanishes when either pick changes, leaving only "go by the tables above". Cutting mast climber rent 10% is enough to do it. Jeffrey said he would change inputs and wanted what to do and why on that page. *(does not work)*
3. When inputs change but the picks don't, the fixed wording can be false. With a third mast climber tender it still claims "one less tender" and advises switching the South to frames, which costs \$3,343 more. It should test the saving first. *(does not work)*
4. The status line can say inputs are "as issued 1/16/26" after they have been changed. Raising the East frame price to \$30,000 moves the stated saving from \$22,409 to \$30,559 with no warning. *(does not work)*

Slips that would do no harm:

1. If frames are switched off on one side, the first page's all-frames total adds up only the other sides and shows, for example, \$364,892. It should show a dash, as the comparison table below it does. *(does not work)*

The verdict: The costs, dates and 15%-worse test are sound, and the cheapest plan is clearly shown on one page. But it tells Jeffrey to refuse North frames he may still need, and its written advice disappears or turns wrong when he changes inputs.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | Every mix is priced correctly from live inputs, and the first page gives the cheapest plan, finish date, worse-case switch and what to tell Joyce. | The costs, dates and 15% worse case are right, and a clear trigger on the North wall tells them when to switch the South to frames. | Prices all 36 mixes correctly with live formulas, and shows exactly when slower mast climber hours would change the cheapest plan. |
| What holds it back | It tells Jeffrey to refuse the North frames that are its own fallback, and the written advice disappears once an input change moves a pick. | It says refuse the North frames while relying on them as the fallback, and the written advice disappears once a pick changes. | It tells Jeffrey to refuse the North frames while relying on them as the fallback, and the written advice disappears when a pick changes. |
| Why this grade | My own recalculation matched its costs, days and picks in both runs. It also flags the tight sidewalk and sets a switch point for the South wall. The North frames advice and vanishing text are real but fixable faults. | The cheapest plan, finish date and stress test are correct and live, with practical advice for the call. Most professionals would offer less. The North frames advice and the disappearing reasons need fixing but don't spoil the answer. | My own recalculation matched its costs, dates and 15% test. It adds a useful checkpoint before the South wall. The North frames advice and vanishing text are real flaws, but most professionals' models would have bigger ones. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The costs, dates and cheapest plan are right; I recomputed them from the source files. But the call script turns down the North scaffold, which is the fallback if the lifts don't fit the public sidewalk.
  - Rewrite the first-page advice and message so Joyce is asked to hold the North scaffold price and crew until the sidewalk fit is settled, instead of a flat no. (20 minutes)
- **20 minutes** (counts). The costs, dates and comparisons match the quotes and records, and the model answers everything asked. But the call script turns down North scaffold that the plan may still need on March 2, so that advice must change first.
  - Rewrite the Joyce advice, on the first page and in the message, so North scaffold frames and crew stay held until the sidewalk fit is settled, before January 23. (20 minutes)
- **25 minutes**. The costs, dates and cheapest plan are sound and follow the quotes. But the call script turns down the North scaffold that is also the backup if the lifts don't fit the sidewalk, risking the March 2 start.
  - Change the call advice so Joyce holds the North frames and crew until the sidewalk fit is settled, instead of a flat no, on the first page and in the message. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The call advice says a flat no to scaffold frames on the North, yet frames there are the fallback if mast climbers don't fit the sidewalk. It should settle that, or have Joyce hold the North frames and crew, by her January 23 deadline. *(reasoning or advice)*
2. The first page can still say "Inputs are as issued" after inputs change. Raising the East frame price to \$30,000 moved the headline saving from \$22,409 to \$30,559 with no warning, though the message promises a red bar. It should check every figure shown. *(does not work)*

Slips that would do no harm:

1. If frames are switched off on one side, the first page still totals the remaining sides as the all-frames cost: \$446,330 instead of \$534,012 with the East off. It should show a dash, as the comparison table below does. *(does not work)*

The verdict: The costs, dates and cheapest plan are sound, and the model recalculates when inputs change. But the advice for the call turns down the North frames that are its own fallback, and the first page can claim nothing has changed when its figures have.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It prices all 36 workable mixes correctly with live formulas and puts a clear pick, dates and reasons on one printed page. | Prices all 36 workable mixes correctly with live formulas, and shows exactly when slower mast climber hours would change the cheapest plan. | It correctly prices all 36 workable mixes with live formulas and puts the pick, the 15% test and the reasons on one page. |
| What holds it back | It tells Joyce no on North frames while relying on them as the fallback if mast climbers don't fit the sidewalk. | It tells Jeffrey to refuse North frames outright, though they are his fallback if mast climbers don't fit the public sidewalk. | It tells Jeffrey to refuse North frames outright while relying on them as the fallback if mast climbers don't fit the sidewalk. |
| Why this grade | The costs, dates and 15%-worse test follow the quotes and counting rules, and the owner can act on page one. The North fallback advice and an incomplete change warning need fixing, but most professionals would deliver less. | The costs and dates I rechecked hold, the model recalculates, and the one-page answer covers everything asked. The firm no on North frames and an unreliable "inputs changed" notice are real flaws, but easily fixed. | The costs, dates and weather counting hold up, and the worse-hours test is answered fully. The North frame advice and an unreliable change warning need fixing, but most professionals would deliver a rougher, less complete model. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole estimate in Python from inputs/: takeoff by side, history rates without 2231, crew days, weather, rent weeks, GCs and one-time charges. All 10 workable side/method totals match to the dollar.
- Ran all 36 mixes with finish dates and LDs. First pick \$511,603 done 8/25/26, worse-hours pick \$531,066 done 9/11/26, frames all round \$534,012, first pick at 15% worse \$553,696 done 9/4/26. All match.
- Swept mast hours in small steps. The pick flips at about 6.7% worse, so the stated 7% is right. The 8% trigger for putting the South in frames is right.
- Checked the side claims: 8 masons and 4 tenders gives \$510,009, North in frames gives \$523,214, West gap is \$184, the two mast jobs ran +3% and -4%, and hourly labor tips West by about \$1,500. All hold.
- Checked vendor prices, setup days, rent terms, price-hold dates, crews, labor rates, GCs, holidays and contract dates against the source files. No errors found.
- Changed inputs and recalculated in LibreOffice (crews, rents, production, options off, deadline). Costs, picks and dates moved correctly, but the 'inputs as issued' flag failed on some changes.
- Looked at the printed first tab. It fits one page and is readable.

Inspector 2:

- Rebuilt the whole model separately in Python from the takeoff, production history (2231 left out), rates, three quotes, Timothy's crews and weather, and Exhibit C: all 10 workable side/method prices match to the dollar
- Ran all 36 mixes in both cases: first pick \$511,603, finish 8/25/26; mast hours +15% pick \$531,066, finish 9/11/26; first pick in that case \$553,696; frames all round \$534,012. All match apart from \$1 rounding
- Checked holidays, finish dates and LDs: correct, and the only mixes that run late (9/21 and 9/24) carry the right LDs
- Checked break-evens: the pick changes at 7% and South is better in frames at 8%. Both confirmed
- Checked the 8 mason / 4 tender case (\$510,009), North-in-frames fallback (\$523,214), the \$184 West gap and the labor-by-the-hour note (about \$1,500): all confirmed
- Checked the two Millrace jobs at 3% over and 4% under the average: confirmed
- Changed 16 inputs one at a time (crews, rents, production, weather, GCs, deadline, options off) and recalculated in LibreOffice: answers move, no formula errors
- Tested the 'inputs changed' banner: it fails when only East frame inputs change
- Looked at rendered pages for Answer, Inputs, Mixes and Checks: Answer prints on one page, nothing cut off
- Checked advice against vendor deadlines: the North frame fallback is not protected past 1/23

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Production rates are total hours / total quantity by access type with job 2231 left out. Field MH per unit, frame / mast climber / swing stage: repoint 0.1881 / 0.1619 / 0.2124 per SF; brick 0.5284 / 0.4462 / 0.5802 each; lintel 15.28 / 14.88 / 20.08 each; sealant 0.0703 / 0.0589 / 0.0593 per LF; sill 3.42 / 2.98 / 3.50 each; cleaning 0.0232 / 0.0186 / 0.0167 per SF.
   - The work **agrees**
2. Ten side-and-method pairs work: no mast climber on East (annex roof, no quote) and no swing stage on North (solar array). That gives 2 x 2 x 3 x 3 = 36 mixes.
   - The work **agrees**
3. Cost by side before one-time charges (crew labor + access + GCs at \$1,140 per working day), with working days including setup and takedown: North frame \$167,258, 39 days; North mast \$155,774, 33 days; East frame \$87,193, 26 days; East swing \$82,099, 26 days; South frame \$188,805, 45 days; South mast \$173,497, 39 days; South swing \$199,043, 49 days; West frame \$87,606, 26 days; West mast \$86,057, 25 days; West swing \$98,154, 31 days. North includes the sidewalk canopy (\$3,900 with frames, \$9,600 stand-alone). Mast climber costs include the generator and two laborers on install and dismantle days.
   - The work **differs, and the work is right**: Days match. Labor is charged in whole crew days, following Timothy's whole-day rule, adding roughly \$250 to \$2,200 a side.
4. Cheapest plan: mast climbers on North, South and West, swing stages on East. Total about \$506,876, which includes one-time charges of \$7,200 (Catawba) and \$2,250 (Old North). 123 working days from March 2, 2026, finishing Monday, August 24, 2026. No LDs. The runner-up puts frames on West instead, at \$508,425, only about \$1,550 more.
   - The work **differs, and the work is right**: Whole-day labor puts West in frames by \$184. The work discloses that hourly charging would flip West.
5. Frames on all four sides, as bid: about \$530,862, 136 working days, finishing Friday, September 11, 2026, one week ahead of the September 18 contract date, no LDs. The cheapest plan saves about \$23,986 and 13 working days.
   - The work **differs, and the work is right**: Same days and finish. \$534,012 reflects whole paid crew days; saving is \$22,409 and 12 days.
6. With mast climber hours 15% worse the pick changes to frames on North, South and West with swing stages on East: about \$528,017, 136 working days, finishing September 11, 2026. That is about \$2,845 under frames all round.
   - The work **differs, and the work is right**: Same pick and finish. \$531,066 differs only through whole-day labor; margin under frames is \$2,946.
7. In that 15% worse case the first pick (mast climbers on three sides, swing stages on East) costs about \$556,584 and finishes September 8, 2026. That is about \$28,567 more than the new best plan and about \$25,722 more than frames all round.
   - The work **differs, and the work is right**: Its first pick has West in frames, so \$553,696 and 9/4/26 follow correctly from whole-day labor.
8. Optional extra: the pick is sensitive. Stepping the mast climber hours in half-percent steps, West goes to frames at about 4% worse and the mast climbers drop out altogether at about 7% worse. Swing stages on East are in the best plan throughout. Tolerance: small differences in day rounding can move a side by a day and the totals by one to three thousand dollars.
   - The work **differs, and the work is right**: Same 7% drop-out point and East swing stages throughout. West is already in frames at zero slip.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
