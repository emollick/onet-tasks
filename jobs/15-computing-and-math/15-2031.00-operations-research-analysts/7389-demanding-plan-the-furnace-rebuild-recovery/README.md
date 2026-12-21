# Plan the furnace rebuild recovery

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 7389

> **O\*NET task:** Develop and apply time and cost networks to plan, control, and review large projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a slipped glass furnace rebuild schedule, choose which time-saving offers to buy, and give dependable restart dates, final cost and a site wall plan. |
|:---|:---|
| Employer (invented) | Trinity Forks Glass Container Company, Dallas, TX (Ennis plant) |
| To hand over | Live Excel network and cost workbook, two-page Word memo, and one-page 11x17 PDF wall sheet |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **2 hours 55 minutes**, so 91.9% of a person's time is saved (three judges: 2 hours 35 minutes, 2 hours 55 minutes, 3 hours 45 minutes) |
| Mistakes that matter | **7**, and 4 harmless slips |
| The AI worked for | 3 hours 13 minutes, in 3 goes: the first 2 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#furnace-b-rebuild**
>
> **Tuesday, October 20, 2026**
>
> **Soo-ah Baker** 8:41 AM  
> hey! I'm stealing you for two days, already cleared it with your boss. Furnace B down in Ennis has slipped and Billy's sitting down with Diana about it Thursday at 2. everything I have is in the inputs folder
>
> **Billy Powell** 8:46 AM  
> Morning. The plan said all three lines packing by December 14. Tuan's update says Christmas Day. Meanwhile the contractors have handed us a menu of ways to buy time, and every one of them swears by his own. I want to know which ones we buy, which ones we don't, and what date I can give the customers for each line without eating it later.
>
> **Billy Powell** 8:47 AM  
> If the 14th is gone, say so. I'm not after a trophy for the date. I care what this costs the company, all in.
>
> **Diana Collins** 8:55 AM  
> And where we land against the AFE with your recommendation in it, please. If you need me to sign something, tell me what and for how much.
>
> **Soo-ah Baker** 8:58 AM  
> oh and James needs his yes or no by Friday noon!! some of the others can wait longer, Igor's options doc has the dates
>
> **Igor Jacobs** 9:10 AM  
> Don't forget my wall sheet. One page, 11x17, who does what in what order from now until the last line is packing. Guys are going to read it standing up with gloves on
>
> **Soo-ah Baker** 9:14 AM  
> right, so, three things, by end of day tomorrow:
> 1. the workbook (Excel) with the network and all the numbers behind it. Tuan will be updating it every Monday after this so he has to be able to change a duration or flip an option on and off and watch the dates and the money move
> 2. a memo to Billy and Diana, Word, two pages max
> 3. Igor's wall sheet, PDF
>
> Billy's going to ask "what do we do if it slips again" so have something for that too
>
> **Soo-ah Baker** 9:15 AM  
> you're the best 🙏 coffee's on me

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE\_26-014\_Furnace\_B.pdf](inputs/AFE_26-014_Furnace_B.pdf) · PDF, 3 KB
- [Acceleration\_options\_rev2.docx](inputs/Acceleration_options_rev2.docx) · Word document, 38 KB
- [B\_line\_stock\_and\_releases\_18Oct.xlsx](inputs/B_line_stock_and_releases_18Oct.xlsx) · Excel workbook, 11 KB
- [CRS-TR-0417\_heatup\_curve\_rev3.pdf](inputs/CRS-TR-0417_heatup_curve_rev3.pdf) · PDF, 51 KB
- [Cost\_report\_AFE26-014\_wk42.xlsx](inputs/Cost_report_AFE26-014_wk42.xlsx) · Excel workbook, 13 KB
- [FB26\_P6\_export\_DD18Oct26.xlsx](inputs/FB26_P6_export_DD18Oct26.xlsx) · Excel workbook, 28 KB
- [FB26\_SCHEDLOG.txt](inputs/FB26_SCHEDLOG.txt) · text, 3 KB
- [Igor\_site\_notes\_19Oct.eml](inputs/Igor_site_notes_19Oct.eml) · email, 3 KB
- [Risk\_workshop\_15Oct.xlsx](inputs/Risk_workshop_15Oct.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Furnace\_B\_schedule\_and\_cost\_model.xlsx](output/Furnace_B_schedule_and_cost_model.xlsx) · Excel workbook, 917 KB
- [FurnaceB\_memo.docx](output/FurnaceB_memo.docx) · Word document, 40 KB
- [FurnaceB\_recovery\_workbook.xlsx](output/FurnaceB_recovery_workbook.xlsx) · Excel workbook, 283 KB
- [FurnaceB\_wall\_sheet\_11x17.pdf](output/FurnaceB_wall_sheet_11x17.pdf) · PDF, 33 KB

FurnaceB\_wall\_sheet\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FurnaceB_wall_sheet_11x17.pdf, page 1" width="420"></a>

FurnaceB\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="FurnaceB_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Soo-ah, the workbook, the memo and Igor's wall sheet are done. December 14 is gone for all three lines. P6's Christmas Day is wrong too, because it has the one bay crane making up to five lifts on the same day. With one lift at a time and nothing bought, the last line packs December 31 at the earliest.
>
> | Line | Crews work to | Tell customers (holds 9 times in 10) |
> |---|---|---|
> | B1 | Dec 15 | Dec 30 |
> | B2 | Dec 19 | Jan 1 |
> | B3 | Dec 22 | Jan 3 |
>
> - **Buy:**
>   - night shift on the crown (A)
>   - Lone Oak crane (C)
>   - weekend witnesses (K)
>   - Waco jars
>   - faster heat-up (E), at 11 days only; the 9 days James quoted would void the crown warranty
> - **Hold:** the second start-up crew (I), for \$8,000. Call them for \$170,000 if the burners aren't lit by Thanksgiving night, which is likely. Without that crew, B2 and B3 move to January 4 and 7.
> - **Don't buy:** B, D, F, G or H.
> - **James, by noon Friday:** yes to A, no to B. B is the close call.
> - **All-in cost from October 19:** about \$2.6M on average, against \$3.6M if we buy nothing.
> - **Diana signs before noon Friday:** release of the \$1,905,200 contingency, and a \$1,400,000 supplement, which is within her own limit. The AFE finishes \$266,000 over if everything goes to plan, and about \$844,000 over at even odds.
> - **If it slips again:** the memo has the triggers and what each lost day costs. The workbook has the full list.
>
> **Before Thursday:**
> 1. Ask Igor whether the left-chamber checker pallets really had the bay crane on Monday and Tuesday. I assumed they did. If not, the dates move.
> 2. Ask Igor to check the crew names on the wall sheet. I matched contractors to jobs from Walter's cost accounts.
> 3. Post the wall sheet only once A, C, E and K are approved. It assumes all four.
> 4. Fill in the memo's "From" line, which I left blank.
>
> **Using the workbook:** Tuan can change durations and switch options, and the dates and money follow. With the crane limit off and nothing bought, it matches all 103 remaining P6 finish dates. The odds and the buffers behind the customer dates are fixed as of October 21. I tested it in LibreOffice, not Excel, so open it once in Excel before Thursday.
>
> **Extra file:** `Furnace_B_schedule_and_cost_model.xlsx` was also in the output folder and isn't mine. It appears to be an earlier attempt at the same job, with the same plan but later customer dates. I left it alone; don't send it out with these.
>
> Files are in output/:
> - FurnaceB_recovery_workbook.xlsx
> - FurnaceB_memo.docx
> - FurnaceB_wall_sheet_11x17.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 35 minutes**. The buying advice, customer dates and sums to sign are sound and the memo can go to Thursday's meeting. The wall sheet lacks one crew, and the workbook will mislead during later weekly updates.
  - Add the start-up crew to the wall sheet, with the start and finish of each line's start-up, so the sequence runs through to the last line packing. (30 minutes)
  - Ask the site manager whether the left-side brick pallets really had the crane Monday and Tuesday, and whether the crew names are right, because the dates depend on it. (10 minutes)
  - Make the weekly "Promise safe?" test use the later dates for lines B2 and B3 when the second start-up crew has not been held. (20 minutes)
  - Stop the budget forecast subtracting daily running costs once the ready-to-light or last-packing date has passed, and add a check for it. (10 minutes)
  - Change the weekly stock-count step so shortages already suffered and the money paid to Waco stay in the total cost. (45 minutes)
  - Make the controls team's job order follow the chosen line start-up order, or lock that setting, so changing it cannot give wrong dates and costs. (40 minutes)
- **2 hours 55 minutes** (counts). The buying advice, customer dates and signature amounts hold up for Thursday. But the wall sheet leaves out the crew that starts the lines, and the workbook would mislead Tuan in later weekly updates without warning.
  - Add the hot-end start-up crew to the wall sheet, with start and finish dates for each line's start-up in order, and refit the page. (40 minutes)
  - Stop the workbook's budget forecast subtracting daily running costs once the ready-to-light or last-packing date has passed, then test it with a late-November update. (15 minutes)
  - Make the weekly "Promise safe?" test use longer safety margins for lines B2 and B3 when the second start-up crew is not held. (20 minutes)
  - Change the stock-count step so shortages already suffered and the \$62,000 paid to Waco stay in the all-in cost after a new count. (45 minutes)
  - Make the controls team's job order follow the chosen line start-up order, so changing which line starts first gives correct dates and costs. (40 minutes)
  - Relabel the "Auto" crane order as best for October durations only, and add a warning to recheck it when job lengths change. (15 minutes)
- **3 hours 45 minutes**. The buying advice, customer dates and signature amounts hold up for Thursday. But the wall sheet omits the start-up crew, and the workbook Tuan updates weekly will give wrong costs and false reassurance.
  - Add the hot-end start-up crew to the wall sheet, with the start and finish dates for each line's start-up, and fit it on the page. (30 minutes)
  - Ask the site manager whether the left-chamber brick pallets had the crane Monday and Tuesday, and whether crew names are right; then finalize dates and sheet. (15 minutes)
  - Correct the workbook's budget forecast so daily running costs stop at zero days remaining, instead of being subtracted after the furnace is ready to light. (20 minutes)
  - Change the weekly stock-count step so shortages already suffered and the money paid to Waco stay in the total cost. (60 minutes)
  - Make the "Promise safe?" test use the later customer dates when the second start-up crew is not on hold. (25 minutes)
  - Make the controls team's job order follow the chosen line start-up order, correct the air-freight case, and retest dates and costs. (60 minutes)
  - Relabel the "Auto" crane order as best for October's durations only, and tell Tuan when to try other orders. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Changing the line start-up order in the workbook gives wrong dates and costs, because the controls team's job order stays fixed for B1 first. B3 first shows \$2.15 million; the true best is \$1.91 million. Air freight alone is also mispriced. *(does not work)*
2. The weekly "Promise safe?" test ignores whether the second start-up crew is on hold. With the hold switched off, B2 and B3 still show January 1 and 3 as safe, though the memo says they become January 4 and 7. *(does not work)*
3. The budget forecast keeps subtracting \$18,600 a day once costs are booked past the ready-to-light date. By November 29 it reads about \$149,000 too low, and the checks still say OK. It should stop at zero days remaining. *(does not work)*
4. Following the Monday stock-count step wipes out shortages already suffered and the \$62,000 already paid to Waco. An on-plan December 13 update drops the all-in cost by about \$162,000 with nothing saved. *(does not work)*
5. The wall sheet never names the hot-end start-up crew or shows when each line's start-up begins; only packing dates appear. The site manager asked for who does what, in order, until the last line is packing. *(missing)*
6. "Auto" is called the best crane order, but it is frozen for the October 18 durations. If left checker packing grows to 14 days, the workbook shows a plan one day later and about \$100,000 dearer than the best available, without warning. *(does not work)*
7. The risk sheet says the last line averages 9 to 10 days late, or 15%, in line with past rebuilds. Its own table gives about 6 days, or 9%, so the forecast is more hopeful than history. *(fact or figure)*

Slips that would do no harm:

1. The memo says starting B3 first would cost about \$250,000 more. That gap belongs to the buy-nothing case; on the recommended plan it is about \$171,000 if all goes to plan. Starting B1 first is still right. *(fact or figure)*
2. The memo says the crown, not the checkers, sets the ready-to-light date. Both do: the left-chamber checkers have no days to spare, and one extra day there moves the date by two. Rejecting option B still holds. *(reasoning or advice)*
3. The memo puts the chance of hitting all the crews' dates at 1 in 50 at best. The workbook gives line B1 alone only 0.9%, so it is under 1 in 100. *(fact or figure)*
4. The Checks sheet says no other mix of options costs less on plan. The workbook's own ranking shows the same set without the \$8,000 crew hold is \$8,000 cheaper; the hold pays only on average. *(fact or figure)*

The verdict: The buying advice, customer dates and approval request are sound, and the recommended plan is the cheapest workable one. The weekly workbook is less reliable: several routine updates give wrong dates, costs or safety signals without warning, and the wall sheet omits the start-up crew.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It spots that the schedule double-books the single crane, then turns that into clear buy, don't-buy, customer-date and signature decisions. | It spots that the schedule double-books the only crane, and turns that into clear buy, promise and sign decisions with deadlines. | It finds the double-booked crane, catches the warranty problem, and gives clear buy, date and signature decisions in two pages. |
| What holds it back | The weekly workbook gives wrong dates or costs in some later updates without warning, and the wall sheet omits the start-up crew. | The weekly workbook misleads in later use: safe-date flags, budget forecast and stock updates go wrong, and the wall sheet omits the start-up crew. | The workbook misstates costs and promise safety when Tuan updates it weekly or changes the start order, and its checks give no warning. |
| Why this grade | Thursday's decisions are sound, priced and clearly explained, including the crane clash and warranty trap many would miss. The workbook needs fixes before later Monday updates, but most professionals' two-day models would have comparable or worse faults. | Thursday's decisions are right, clearly argued and catch traps most would miss, such as the crane clash and warranty breach. The weekly tracking tool needs repairs, but those faults bite later and can be fixed. | Thursday's decisions are sound, clearly argued and ready to sign. The weekly workbook has real faults that need fixing before long use, and the wall sheet leaves out the start-up crew. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the P6 network in code. With no crane limits and no options, all 103 remaining activities match the P6 finish dates.
- Solved the one-crane, one-crew schedule with an independent optimiser. Nothing bought gives ready to light Nov 25 and last line Dec 31. The recommended set gives Nov 21, then Dec 15, 19 and 22, at \$1,739,346. All match.
- Re-solved all 32 A/B/C/D/K mixes and each single option added or removed. All frozen on-plan costs on the Options sheet are right.
- Ran an independent 4,000-run simulation from the workshop ranges and events. The 90% dates came within a day, the all-in average was \$2.57M, the second crew was called in 74% of runs, and B came out at -\$76k. All consistent with the memo.
- Heat-up limits: Ruth's rules give 263 hours, 11 days. The memo is right to reject 9 days.
- AFE: rebuilt the forecast at completion (\$46,066k), the do-nothing overrun (\$128k), the \$2,290k CFO limit and Walter's \$1.0M under. All correct.
- Stock: run-out dates and shortage costs re-derived from Anita's file. They match.
- Recalculated the workbook in LibreOffice with each option, event and start-up order switched. The option switches gave the solver's answers except D alone. The start-up order switch did not.
- Simulated Tuan's Monday updates from Oct 25 to Dec 13. Dates hold, but the AFE forecast and the all-in cost go wrong late in the job.
- Wall sheet checked line by line against the Network sheet. Dates and red flags match, and it is one 11x17 page.

Inspector 2:

- Rebuilt the network (calendars, ties, one crane, one crew) and solved it with a constraint solver. The recommended plan came out the same: ready to light Nov 21, packing Dec 15 / 19 / 22, all-in \$1,739,346.
- Solved nothing bought. 2011 order gives B1 Dec 31 and \$2,650,760; B1 first gives \$2,440,305. Both match the memo and Options sheet.
- Removed A, C, K and E one at a time, and added B, D and F/G/H. Days and on-plan net values match the Options sheet.
- Recalculated the workbook in LibreOffice under about 35 switch and duration cases. The P6 view matches all 103 finish dates.
- Ran the workbook with the start-up order changed. Results are wrong for the 2011 order (B3, B2, B1).
- Ran the workbook with the Sable hold switched off. The 90% dates for B2 and B3 do not move.
- Ran a full Monday update to Oct 25 with everything on plan. Dates and money hold.
- Wrote my own Monte Carlo from the workshop ranges. P90 dates land within about a day of the memo, and option values have the same signs and similar sizes (B -\$73k, I +\$38k, 2011 order about +\$276k).
- Recomputed stock run-outs, shortage costs, Waco cover, AFE forecast, CPI, the 5% limit and the 263-hour heat-up. All correct.
- Checked wall sheet dates and red marks against the Network sheet. The dates I compared agree.
- Looked at the memo pages and the wall sheet image. The memo is two pages and the wall sheet is one 11x17 page; nothing overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. The 103 remaining activities were rebuilt from the P6 export (the rebuild matches every P6 finish date), one-at-a-time limits were added for the bridge crane, fused-cast crew (FCS), controls team (ICT) and hot-end crew (HSC), and total cost was minimized over the sequence and all 2,048 option combinations, first with fixed durations and then with simulation (6,000 trials). Total cost = options bought + \$18,600/day from 19 Oct to ready-to-light + \$7,400/day from 19 Oct to last line packing + lost contribution and shortfall charges by product. Ware on quality hold is excluded from stock. A worker who uses a different starting point for running costs will have different totals but the same differences. P6 AS ISSUED: ready to light 23 Nov; B3 17 Dec, B2 21 Dec, B1 25 Dec; project complete 5 Feb 2027. FIXED DURATIONS, CRANE AND CREWS RESPECTED: no spend, P6 line order: ready to light 25 Nov, B3 23 Dec, B2 27 Dec, B1 31 Dec, total \$2.65M. No spend, best order: B1 24 Dec, B2 28 Dec, B3 31 Dec, \$2.44M (saves \$0.21M for free). C alone: \$1.90M (net gain \$0.54M). C+E+J: ready to light 23 Nov, B1 17 Dec, B2 21 Dec, B3 24 Dec, \$1.78M. Adding A alone: no date change, \$1.88M. Adding K alone: no date change, \$1.81M. Adding A and K: ready to light 21 Nov, review Sun 22 Nov, B1 15 Dec, B2 19 Dec, B3 22 Dec, \$1.73M, the fixed-duration optimum. Adding the second start-up crew: B1 and B2 15 Dec, B3 18 Dec, \$1.78M, so on fixed durations it does not pay. Everything bought: last line 18 Dec, about \$2.09M. WITH UNCERTAINTY (P10/P90 triangular ranges, 0.5 correlation within a trade, four risk events), expected totals: no spend in P6 order \$4.1M; no spend in best order \$3.4M; A+C+E+J+K with I always called \$2.70M; with I never called \$2.74M to \$2.75M; with I held and called only on the trigger \$2.68M, the best plan. Buying everything is about \$2.9M. EFFECT OF REMOVING ONE OPTION FROM THE RECOMMENDED SET (increase in expected cost): C \$0.77M, K \$0.32M, J \$0.12M, I \$0.05M, E \$0.03M, A \$0.02M to \$0.03M. Effect of adding one (increase): B \$0.08M, D \$0.04M, F \$0.04M, G \$0.05M, H \$0.03M. The same set was best with correlation 0, 0.5 and 0.8 and with the ranges read as minimum and maximum, except that A and I come close to break-even under the narrower distributions. DATES WITH THE RECOMMENDED SET, 50 / 80 / 90 percent: ready to light 28 Nov / 3 Dec / 4 Dec; B1 24 Dec / 28 Dec / 30 Dec; B2 24-25 Dec / 28 Dec / 30 Dec; B3 28-29 Dec / 2 Jan / 3-4 Jan. If the ranges are narrower (PERT shape, or low and high read as limits) dates come out three to five days earlier: B1 and B2 80 percent 24-25 Dec, B3 27-28 Dec. Both are accepted. Without any spending and in P6 order the 50 percent date for B1 is about 11 Jan. So the money does not beat P6's 25 Dec; it makes that date roughly achievable. The chance of all lines by 14 Dec is effectively zero. Past rebuilds ran 7 to 21 percent over plan; 28 Dec is about 14 percent over, which supports the result. HEAT-UP: segments 8 and 10 are 400 C and 280 C; at 17 C/h they take 23.5 and 16.5 hours = 40.0 against 65. 288 - 25 = 263 hours = 10.96 days, so 11. SECOND START-UP CREW TRIGGER: the crew saves four days on B2 and three to four on B3 plus running costs. On average that is worth less than \$170,000 if light-off happens by about 26 Nov and more from about 27 to 29 Nov (by 2 Dec the gain is about \$100,000). First start-up is 19 days after light-off with the 11-day heat-up, so with 14 days' notice the decision can wait until about five days after light-off. In most runs the crew ends up being called in about half to two-thirds of cases. COST AT COMPLETION (\$ thousands): fixed price, purchase orders and fixed budget 34,350.0. Hourly accounts at budget divided by CPI: steel 905.0 (finished), refractory 4,227.8, mechanical 1,277.3, electrical 1,617.2, millwrights 1,048.0 = 9,075.2. Running costs at the 50 percent dates: 89 days x 18.6 = 1,655.4 and 119 to 120 days x 7.4 = about 884. Subtotal about 45,965. Capital options A 98 + C 94 + E 45 + K 34 + I hold 8 = 279, plus 170 if the crew is called. Forecast about 46,240 without the call and 46,410 with it, so 440 to 610 over the 45,800 AFE, and about 130 more at the 80 percent dates. A supplement request of about \$0.45M to \$0.8M is right. The contingency of 1,905.2 is already inside the 45,800 and also has to be released. The 5 percent limit is 2,290, so Diana can sign alone. J (\$62,000) and lost sales are operating expense. The week 42 report's 44,777 is the wrong figure. The project is over the AFE even with no acceleration, so the signature is needed before any Friday commitment. ONE GOOD CRANE ORDER (others are acceptable if nothing overlaps and the dates match the workbook). Bay crane: left pallets 19-20 Oct, right pallets 21-22 Oct, throat and sill blocks 23-24 Oct, sidewall blocks 26-31 Oct, regenerator crown formers 3-4 Nov, crown centring up 6-7 Nov, distributor channel 9-12 Nov, B3 and B2 forehearth steel 13-14 Nov, B3 IS machine 16 Nov, strike centring 17 Nov, B1 forehearth steel 18 Nov. Mobile crane from 2 Nov: gas skid 2 Nov, combustion fan 3-4 Nov, reversal valve 5-6 Nov, B1 IS machine 7-9 Nov, boost transformer 10 Nov, B2 IS machine 12-13 Nov, batch charger 18 Nov. ACCEPTABLE ALTERNATIVES: leaving out A with evidence that the margin is thin; B1 and B2 in either order when the second crew is present; B3 before B2 when it is not; another confidence level between 75 and 90 percent if stated; another simulation method or distribution; a date range instead of one date if the customer commitment is clear.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unleveled schedule. FB26\_SCHEDLOG.txt says 'Leveling: No'; Igor's note says one crane and one crew each for fused-cast, controls and start-up; the P6 export shows overlapping bookings. A professional sequences the lifts as extra links, giving priority to regenerator and melter lifts, and reports later dates. For the same reason the mobile crane looks worthless: the options document says the vendor claims no days and P6 did not move. That is only because P6 ignores the crane limit. Combining the resource note, the lift list and a leveled network shows it is the most valuable purchase.
- Options interact. A and K each save nothing alone once C, E and J are in, because other paths and the Monday-to-Friday witnesses hold the date. Together they gain two days. Ranking options one at a time by cost per day rejects both.
- The value of a day is not constant. It comes from Anita's stock file (each product runs out on its own date), the \$18,600 and \$7,400 daily running costs, and the line each option helps. It rises as more products run out, so B1 should start first and spending on the IS machines (F, G, H), which have slack, buys nothing.
- Merging paths and the Thanksgiving gap. Regenerators, crown, distributor, trip test and thermocouples all finish within about three days of each other, then a one-day review has to fall on a weekday. Single-value dates are about nine days better than the 50 percent dates. The workshop ranges are 1-in-10 and 9-in-10 values, not minimum and maximum, and masonry overruns move together.
- Heat-up offer. The contractor claims three days; the supplier's letter allows faster ramps only above 800 C, at no more than 17 C per hour. The arithmetic gives 25 hours, one whole day, still worth buying.
- Cost report hides the labor overrun. Overall CPI is 0.97 because most spending is equipment earned at its purchase price. Hourly labor CPI is 0.75. The report's forecast assumes the remaining labor runs at budget and that dates hold, so it shows \$1.0M under when the true position is over.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Shows the P6 dates cannot be built because crane and single crews are double-booked, and gives corrected dates | States that P6 was run without leveling, so the one bridge crane (and the fused-cast, controls and start-up crews) is booked on overlapping jobs. Gives a leveled, no-spend forecast later than P6: ready to light about Wed 25 Nov (P6: 23 Nov) and, in P6 line order, last line (B1) about Thu 31 Dec (P6: 25 Dec). Accept 25 to 30 Nov and 28 Dec to 5 Jan. |
| c2 | 9 | Buys the right set of options and declines the right ones | Buys C (mobile crane), E (heat-up), J (Waco ware) and K (witness cover); holds I (second start-up crew) for \$8,000; buys A (second shift). Declines B, D, F, G, H. A is the closest call: declining A also earns full if a joint A+K test or a simulation is shown and the margin is called thin. |
| c3 | 7 | Recommends the mobile crane (C) despite P6 showing zero days, and says why | Explains that P6 shows zero only because it ignores the crane limit. Once lifts are sequenced, C is worth far more than its \$94,000: net gain about \$0.5M or more (about \$540,000 with fixed durations, about \$770,000 under uncertainty). Accept any net gain above \$300,000 from a leveled network. |
| c4 | 7 | Changes the B3-B2-B1 start-up order and shows the free saving | Puts B1 first, since its customers run short first and at the highest daily cost, and B3 last or with the second crew. Says it costs nothing and quantifies it: about \$210,000 with fixed durations, up to about \$750,000 in expected cost with no options bought. Accept \$150,000 to \$900,000 if the basis is stated. |
| c5 | 6 | Credits faster heat-up (E) with one day, not three | Uses 11 days for HU7020. Applies the 17 C per hour limit to segments 8 and 10 only: 65 hours becomes 40, curve becomes 263 hours, rounded up to 11 days. Still buys E at \$45,000 and says the 9-day version breaks the limits and the crown warranty. |
| c6 | 7 | Evaluates options together, not one at a time, especially A with K | Shows or states that with C, E and J in place and fixed durations, A alone saves nothing and K alone saves nothing, but together they gain two days (about \$47,000 net). Also recognizes K as protection: missing Wed 25 Nov pushes the safety review to Mon 30 Nov. Under uncertainty K is worth about \$300,000 (accept \$150,000 to \$450,000). |
| c7 | 10 | Gives customer dates per line at a stated high confidence, not the calculated best-case dates | One date per line with a stated confidence of about 75 to 90 percent from a simulation or equivalent. At 80 percent: B1 and B2 about 28 Dec (accept 23 Dec to 1 Jan), B3 about 2 Jan (accept 26 Dec to 5 Jan). Explains that the single-value dates (B1 15 Dec, last line 18 to 22 Dec) are optimistic because many paths meet at ready-to-light. |
| c8 | 5 | Says plainly that 14 December is gone and that buying everything is not worth it | States 14 Dec cannot be met even if every option is bought and nothing goes wrong: best possible for all three lines is about Fri 18 Dec (accept 16 to 19 Dec). Says buying everything costs more in total than the recommended set (about \$0.2M to \$0.35M more). |
| c9 | 8 | Treats the second start-up crew as a hold with a dated trigger, answering 'what if it slips again' | Pays \$8,000 by 30 Oct, then sets a trigger: call the crew (\$170,000) if light-off slips to about 27 Nov or later (accept 24 Nov to 1 Dec), at least 14 days before needed, so decided by about five days after light-off. Trigger comes from comparing \$170,000 with three or four days of B2 and B3 shortage cost. |
| c10 | 8 | Forecasts final cost correctly, says it exceeds the AFE, and asks for the right signature | Forecast about \$46.2M to \$46.6M against \$45.8M, so about \$0.3M to \$0.8M over. Remaining hourly labor is forecast at its actual efficiency (hourly accounts finish near \$9.08M, not \$7.41M), running costs extend with the dates, and Waco and lost sales are excluded. Asks Diana to release the \$1,905,200 contingency and sign a supplement of that size before Friday noon; under 5 percent, so no committee. |
| c11 | 8 | Workbook recalculates: changing a duration or option switch moves dates and dollars | Open it and test. Raising ME1100 by 5 days, and switching option C or K, changes ready-to-light or line dates and total cost through live formulas. Calendars, holidays, overlap (SS/FF) links and crane order are in the logic. With options off and no crane order, B1 gives 25 Dec. Simulation results may be pasted if labeled as such. |
| c12 | 9 | Wall sheet is one 11x17 page, readable standing up, correct, and shows crane order | One 11x17 page with a date scale from 19 Oct to last line packing. Shows both cranes' lifts in order with no overlaps, main work fronts, ready-to-light, light-off, three line starts, holidays, and who does each job. Uses the recommended schedule. Smallest working text about 10 pt or more, names in plain words, critical work stands out, nothing collides. |
| c13 | 5 | Memo gives decisions first, with deadlines and dollars, in two pages or less | Within two pages. The first third states what to buy and decline, customer dates, total cost effect and what Diana signs. Separates what must be decided by Friday noon (A yes, B and D no) from later deadlines (C Mon 26 Oct; I and J 30 Oct; K 6 Nov; E 13 Nov). Readable without knowing scheduling terms. |
| c14 | 4 | Manages to ready-to-light and the lines, not to P6's project-complete critical path | Points out that P6 marks only the cullet-return chain critical (PR1120, CR8910, CR8920, CR8930, finish 5 Feb 2027), which has no bearing on glass, and that work driving the lines shows about 16 to 20 days of float. Names the real drivers: regenerators, melter crown, distributor and burner trip test, all within about three days at ready-to-light. |

Fatal mistakes:

- Recommends running the heat-up in 9 days (216 hours), which breaks the refractory supplier's limits, risks cracking the silica crown and voids the warranty.
- Promises customers all three lines by 14 December, or any line before 15 December, as a commitment.
- The recommended schedule has the bridge crane or the single fused-cast crew on two jobs at once, so the site cannot follow it.
- Any of the three deliverables is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
