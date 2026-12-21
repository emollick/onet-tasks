# Review the week's plant operating logs

[All jobs](../../../README.md) › [Management](../../README.md) › [Biomass Power Plant Managers](../README.md) › everyday assignment for O\*NET task 15470

> **O\*NET task:** Review logs, datasheets, or reports to ensure adequate production levels and safe production environments or to identify abnormalities with power production equipment or processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a week of wood-fired power plant logs, explain the lost generation, list equipment and safety problems with owners and dates, and write night orders for the shift crews. |
|:---|:---|
| Employer (invented) | Upriver Thermal Cooperative, Spokane, WA |
| To hand over | Completed log review workbook (Excel) and one-page night orders (Word) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **35 minutes**, so 91.7% of a person's time is saved (three judges: 32 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Upriver Thermal Cooperative**  
> **Monday operations meeting, 16 March 2026, 08:00, control room**  
> Notes by Rachel Kelley, General Manager  
> Present: R. Kelley, Plant Manager, T. Griffin (maintenance), I. Johnston (B crew), L. Stone (safety and environmental), A. Estrada (water lab), E. Stewart (fuel yard)
>
> 1. Week 11 generation finished well short of plan. Nobody at the table could say how much was the trip, how much was fuel and how much was anything else.
> 2. The Week 10 log review was too thin. Two items said "watch", with no owner, no date and no reading that would make us act. I do not want to see that again.
> 3. Spring outage stays at 18 April. B-2 can carry the members if B-1 has to come down before then.
>
> **ACTION: Plant Manager, due 15:00 today**
>
> Review the Week 11 logs, Monday 9 to Sunday 15 March, and give me two things:
>
> - **The Week 11 log review.** Fill in the "Wk 11" tab of `Weekly_Log_Review_2026.xlsx`, all four sections, and return the workbook. Split the lost MWh by cause and show how you got each figure. Close out or carry every Week 10 item. Every finding needs its evidence with date, time and reading, a named owner, a due date, and the work order number if one is already open. If something cannot wait for 18 April, say so and give the latest date. Add rows if you need them.
> - **Night orders for the shift leads.** One page, Word, ready to post before the 18:00 turnover tonight. Carlos has the shift. Follow OP-02 section 8.
>
> Read the logs against each other. A shift lead writing "OK" is not evidence if the hourly data says otherwise.
>
> In the folder: DCS hourly export (Week 10 is there for comparison), shift log, round sheets, water chemistry, fuel yard log, open work orders, OP-02 limits, and the review workbook.
>
> R. Kelley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DCS\_Hourly\_2026-03-02\_to\_03-15.xlsx](inputs/DCS_Hourly_2026-03-02_to_03-15.xlsx) · Excel workbook, 57 KB
- [Fuel\_Yard\_Log\_2026-03-09\_to\_03-15.xlsx](inputs/Fuel_Yard_Log_2026-03-09_to_03-15.xlsx) · Excel workbook, 11 KB
- [OP-02\_Operating\_Limits\_Rev7.pdf](inputs/OP-02_Operating_Limits_Rev7.pdf) · PDF, 6 KB
- [Open\_Work\_Orders\_2026-03-16.csv](inputs/Open_Work_Orders_2026-03-16.csv) · CSV table, 2 KB
- [Operator\_Rounds\_2026-03-09\_to\_03-15.xlsx](inputs/Operator_Rounds_2026-03-09_to_03-15.xlsx) · Excel workbook, 22 KB
- [Shift\_Log\_2026-03-09\_to\_03-15.pdf](inputs/Shift_Log_2026-03-09_to_03-15.pdf) · PDF, 15 KB
- [Water\_Chemistry\_March\_2026.xlsx](inputs/Water_Chemistry_March_2026.xlsx) · Excel workbook, 8 KB
- [Weekly\_Log\_Review\_2026.xlsx](inputs/Weekly_Log_Review_2026.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Night\_Orders\_2026-03-16.docx](output/Night_Orders_2026-03-16.docx) · Word document, 39 KB
- [Weekly\_Log\_Review\_2026.xlsx](output/Weekly_Log_Review_2026.xlsx) · Excel workbook, 49 KB

Night\_Orders\_2026-03-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Night_Orders_2026-03-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The Week 11 review and tonight's night orders are done. B-1 cannot wait for 18 April. I want it off Tuesday 17 March at 20:00, and no later than Wednesday 18 March at 20:00.
>
> **Where the 67.6 MWh went** (593.9 made against 661.5 planned)
>
> | Cause | MWh |
> |---|---|
> | Turbine trip: line fault and restart | 21.9 |
> | Turbine trip: two hours waiting on the failed low oil switch, PSL-214 | 8.8 |
> | Wet Selkirk wood | 27.1 |
> | Poor turbine vacuum | 10.6 |
> | Everything else | -0.8 |
>
> **Today**
> - **Low oil trip:** PSL-214 was jumpered at 05:12 Wednesday, and no log shows it taken out. Every shift header since says "None". If the trip is not repaired and tested by 18:00, the turbine comes off.
> - **Pile B:** The hot spot read 152 °F on Sunday and should reach the 160 °F limit about 04:00 Tuesday. Last Thursday's fire pump run was missed, so the pump runs first, then Eric opens the pile in daylight.
> - **CO on the firing floor:** It averaged up to 44 ppm early Friday, over the 35 ppm limit. I found no record that the floor was cleared or a report filed. L. Stone files it tonight.
>
> **Why B-1 has to come off**
> - **ID fan:** The outboard bearing is at 173 °F and 0.31 in/s. It reaches its limits about Thursday or Friday. The parts are here.
> - **Economizer:** The readings point to a tube leak of about 2 klb/h, and it is growing. No shift log put the signs together.
> - **Turbine gland steam valve:** The rebuild goes in the same outage, or tonight if the turbine comes off.
>
> Drum level channel B has also been frozen since Friday afternoon. The low drum trip now depends on both of the other two channels.
>
> **I need from you**
> 1. **Can B-1 come off Tuesday at 20:00?** The night orders are written to that time, so a no means changing them before they are posted. Each day off costs about 95 MWh. I can't give the outage length until the economizer is opened.
> 2. **Can B-2 have its eight hours' notice at 15:00, and will you tell the members?** You are right that B-2 can carry them: peak sendout was 23.5 klb/h and it can do 30. Until it is ready, losing the fan means losing district steam.
>
> The hourly data stops at 23:00 Sunday, so the jumper and channel B need checking on the plant. I set the owners and dates from the logs, and nobody named has agreed to them yet. The night orders still need a signature and a phone number. I added a tab to the workbook with the hourly working.
>
> Files are in output/:
> - Weekly_Log_Review_2026.xlsx
> - Night_Orders_2026-03-16.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 3 | 0 |
| Without it | 22 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **18 minutes**. The weekly review is thorough, adds up and can go in as it is. The night orders need two short fixes first, because tonight's crew would lack a workable backup boiler step and the instruction to burn overheating wood.
  - In the night orders, confirm the backup boiler has been given its eight hours' notice, and say what to do if the main boiler must stop before 23:00. (10 minutes)
  - In the night orders, tell the crew to burn the hot wood from Pile B, and make the 160 °F step match plant limits, keeping smoking wood off the belt. (8 minutes)
- **22 minutes** (counts). The weekly review is thorough, its figures add up and it can be used. The night orders need two short fixes before posting, because crews will act on them tonight for a heating fuel pile and a backup boiler.
  - In the night orders, tell the crew to dig out and burn Pile B's hot wood, including at 160 °F, while keeping smoking wood off the belt. (10 minutes)
  - Confirm who gives the backup boiler its eight hours' notice and when, then state in the night orders what to do if the main boiler must stop before 23:00. (12 minutes)
- **25 minutes**. The log review is thorough and its lost-output figures add up. But the night orders, which crews follow literally, mishandle the overheating wood pile and rely on a backup boiler that will not be ready for five hours.
  - In the Pile B order, tell the crew to dig out and burn the hot wood, including at 160 °F, and match the trigger wording in the review. (10 minutes)
  - State who gives the backup boiler its 8 hours' notice and when, and tell the shift lead what to do if the main boiler must stop before 23:00. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The night orders never say to burn the hot wood in Pile B. At 160 °F, expected around 04:00, they say stop using the pile and wet it. Plant limits, and the review's own plan, say burn the hot section. *(reasoning or advice)*
2. The orders tell the shift lead to switch to backup boiler B-2 if the main boiler must stop, but B-2 is not due until 23:00. It needs 8 hours' notice; nobody is shown giving it, and nothing covers 18:00 to 23:00. *(missing)*

Slips that would do no harm:

1. The review says the 1.4 psig gland steam reading at 10:00 Wednesday was taken on the hand bypass. The logs show the bypass was not opened until 10:30. *(fact or figure)*

The verdict: The log review is accurate and thorough: lost output is split and reconciled, and every serious hazard is caught with evidence, owners and dates. The one-page night orders are clear but mishandle the hot fuel pile and leave the backup boiler uncovered until 23:00.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | about the same |
| What it does best | It reads the logs against each other and finds the hidden jumper, the economizer leak and the dead drum channel, each with dated readings, an owner and a deadline. | It cross-reads every log to expose hidden dangers, including the forgotten trip jumper, economizer leak and frozen drum level channel, with dated readings, owners and deadlines. | It cross-reads every log to expose the hidden jumper, economizer leak, dead drum level channel and failing fan, with evidence, owners and dates. |
| What holds it back | The night orders never say to burn the hot wood, and they rely on the backup boiler before its eight hours' notice has run. | The night orders omit burning the hot wood in Pile B and leave the backup boiler uncovered between 18:00 and 23:00. | The night orders omit burning Pile B's hot section at 160 °F and lean on backup boiler B-2 before it can be ready. |
| Why this grade | It splits the lost power by cause with working that adds up, and catches dangers most managers would partly miss. The one-page night orders have two real gaps, but a quick correction before posting fixes both. | The lost power is fully split by cause with hourly working, and it finds serious faults many managers would miss. Two gaps in the night orders need a quick fix, but the package is stronger than most. | It finds nearly every hidden hazard, splits the lost power with hourly workings and gives usable one-page orders. Two order lines need correcting before posting, but most experienced managers would miss more than this. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The review is thorough, its figures add up and it catches the serious hazards. But the night orders go straight to the crew, and they leave out a required fire step and a plan for losing steam before 23:00.
  - Add to the night orders that the crew burns the hot Pile B wood before the boiler stops, and correct the 160 °F step, keeping smoking wood off the belt. (10 minutes)
  - Say in the night orders how to keep steam customers supplied or warned if the main boiler must stop before the backup is ready at 23:00. (12 minutes)
  - Correct the Wednesday 20:00 latest shutdown time in the message and review, because the review's own warning readings would probably stop the boiler sooner. (10 minutes)
- **35 minutes** (counts). The review is thorough, its lost-output figures add up, and it catches the serious hazards. But tonight's posted instructions leave two safety and supply gaps, and the manager is offered an extra day that isn't really there.
  - In the night orders, tell the crew who burns the hot wood from Pile B, how and by when, and correct the 160 °F step to match plant limits. (10 minutes)
  - Add to the night orders how to keep heat customers supplied or warned if the main boiler fails before the backup is ready at 23:00. (15 minutes)
  - Correct the Wednesday 20:00 latest shutdown date in the message and workbook, since the review's own warning limits arrive by Tuesday evening or early Wednesday. (10 minutes)
- **35 minutes**. The review is thorough and its loss figures add up. But the night orders, which crews follow directly, omit burning the hot fuel and leave a five-hour gap in backup steam. Both are short fixes.
  - In the night orders, tell the crew to burn the hot wood from Pile B before Tuesday's shutdown, and what to do with it at 160 °F. (10 minutes)
  - Add to the night orders how to keep steam customers supplied or warned if the main boiler must stop before the backup is ready at 23:00. (15 minutes)
  - Correct the "Wednesday 20:00 at the latest" shutdown date in the review and message, since the review's own warning readings would force a stop sooner. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The night orders never tell the crew to burn the hot wood from Pile B. At 160 °F they say stop using it and wet it. Plant limits say burn it, and the review needs it burned before the boiler stops Tuesday. *(missing)*
2. The night orders tell the shift lead to switch to backup boiler B-2 if the fan or leak worsens, but B-2 is not ready until 23:00. Nothing says how to protect steam customers between 18:00 and 23:00. *(missing)*
3. The manager is told the main boiler can run until Wednesday 20:00 at the latest. On the review's own trends, its shutdown triggers would be reached between Tuesday evening and early Wednesday, so that extra day is not really available. *(reasoning or advice)*

The verdict: The review is accurate and thorough: it explains the lost output and finds the bypassed oil trip, failing fan bearing and hidden tube leak. The night orders leave gaps on burning the hot wood and on backup steam before 23:00, and the Wednesday fallback is too optimistic.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It reads the logs against each other and finds the forgotten jumper, hidden economizer leak and frozen drum level channel, each with dated readings. | It cross-reads hourly data against the shift logs, exposing the forgotten jumper, economizer leak and frozen drum channel, and splits the lost MWh with traceable working. | It reads the logs against each other and catches the forgotten jumper, economizer leak and frozen drum level channel, each with dated readings. |
| What holds it back | The night orders omit burning Pile B's hot wood and rely on backup boiler B-2 before it can be ready at 23:00. | The night orders omit burning Pile B's hot wood and leave no plan for steam customers if the main boiler fails before 23:00. | The night orders never say to burn Pile B's hot wood, and leave steam customers uncovered until the backup boiler is ready at 23:00. |
| Why this grade | It explains the lost power hour by hour and catches dangers the crews missed, with owners, dates and triggers. The night orders need a few line corrections, but most managers would have missed more. | It finds hidden dangers many managers would miss, explains the lost power hour by hour, and gives owners and dates. The night orders need a few corrections before posting, but the whole package is stronger than usual. | The review finds the hidden dangers, accounts for all the lost output and gives owners, dates and triggers. The one-page night orders are usable but need fixes on the hot fuel pile and backup steam before posting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt daily net MWh and sendout from the DCS export: all seven days and the totals (593.9 MWh, 3,536 klb, -67.6 MWh) match.
- Rebuilt the loss split hour by hour: trip 21.88, PSL-214 wait 8.80, wet fuel 27.07, vacuum 10.63, other -0.76. All match, and the formulas total correctly.
- Checked the ID fan, economizer balance, makeup, gas temperature, exhaust, CO, draft and drum level readings against the DCS and rounds: they match.
- Checked the shift log times, the 10 'None' headers, the 130 h jumper time and the 57 h frozen LT-102B: correct.
- Checked the fuel log: 10 Selkirk loads, 275 tons, 55.8 to 59.4 % moisture, 36 loads on Pile B, B2 trend to 160 °F about 04:00 Tuesday. All correct.
- Checked softener gallons, hardness, oxygen, phosphate and conductivity, and the swap time: correct.
- Checked limits, priorities, work order numbers, parts and hours against OP-02 and the work order list: no wrong figure found.
- Projected the work's own early-action triggers on its own growth rates: they fall before its stated latest shutdown date.
- Compared the night orders with the review's actions: the instruction to burn the hot Pile B wood is missing.
- Rendered the night orders: one page, readable, with end dates and initials boxes. The Wk 11 tab has all four sections filled and all Week 10 items closed or carried.

Inspector 2:

- Recomputed daily net MWh and sendout from the DCS export: all seven days and the week (593.9 MWh, 3,536 klb, 67.6 short) match
- Compared all 168 hourly rows and the Week 10 baseline on the loss calc tab with the DCS export: no differences
- Read through the loss split by hour (trip 21.9, PSL-214 8.8, wet fuel 27.1, vacuum 10.6, other -0.8): it adds up to the shortfall with no double counting
- Checked the feedwater balance, ID fan bearing trend, exhaust trend, drum channel B freeze (57 h), CO and draft hours: all match the DCS and the rounds
- Checked fuel tickets (10 Selkirk loads, 275 tons, 55.8 to 59.4 %; 36 loads to Pile B) and the probe B2 projection to 160 °F: correct
- Checked softener gallons, hardness, chemistry, eyewash, fire pump and work order references: correct
- Checked all Week 10 items are closed or carried, and every finding has an owner, due date, WO number and latest date: complete
- Checked night orders are one page, with a trigger, an action and an end date on each order as OP-02 section 8 asks: yes
- Compared the night order actions with the OP-02 limits and with the workbook: two problems, listed below

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Production: net MWh Mon to Sun 94.7, 94.3, 63.2, 81.2, 77.1, 91.6, 91.9; week 593.9 against plan 661.5, shortfall 67.6 MWh (10.2%). District sendout about 3,536 klb against 3,500, so members were served apart from a dip to 101 psig at 02:20 on 11 March. From JT-205 and FT-220 in the hourly export.
   - The work **agrees**
2. Shortfall by cause (approximate, method must be shown): turbine trip about 31 MWh (plan rate less net export, 02:00 to 09:59 Wed 11 March); wet fuel about 28 MWh (Thu 12 March 08:00 to Fri 13 March 18:00, after removing the vacuum loss); poor vacuum about 10.5 MWh (2.6% of gross per in HgA above 2.5, from Wed 10:00 on); the remainder is about -1.5 MWh of normal running over plan. The utility released the unit at 03:05, so most of the trip loss came from the PSL-214 reset problem and restart.
   - The work **agrees**
3. PSL-214, the only automatic low lube oil pressure trip, was jumpered at TB-6 at 05:12 on 11 March with no OP-14 permit. No entry shows removal, no work order exists, and every later shift header says bypasses 'None'. Over the 12 hour limit. Priority 1 today: verify, replace and test the switch or permit with cover, or take the turbine off. Oil pressure itself was normal (PI-214 and PT-214 about 22 psig), so the switch is the likely fault.
   - The work **agrees**
4. ID fan outboard bearing: about 149 to 173 F over the week (+3.6 F/day) and 0.15 to 0.31 in/s (+0.022/day), past the 170 F and 0.25 in/s alerts. Both trends reach the action limits (190 F, 0.40 in/s) about 19 to 20 March. Cannot wait for 18 April; repair by about 18 or 19 March. WO 26-0153 is already open with parts on shelf B-12 and 14 hours boiler down. Priority 1. Carries item 10-3.
   - The work **agrees**
5. Suspected economizer tube leak: feedwater less steam less blowdown rose from about 0.2 to 2.6 klb/h from late 11 March, makeup from about 17.5 to 22 gpm with condensate return unchanged, gas outlet temperature fell from 346 to 330 F, hopper ash damp from Sat 11:20, white plume. Steady phosphate and conductivity point upstream of the drum. No work order exists. Needs a new one and a near-term shutdown, best combined with the ID fan job on B-2 steam.
   - The work **agrees**
6. Vacuum: exhaust pressure 2.5 in before the trip, about 2.9 after, 3.8 by Sunday. Gland steam fell from 3.0 to about 0.6 psig and condensate oxygen rose from 11 to 44 ppb, which means air leaking in at the glands. Tied to PCV-240, WO 26-0188, item 10-1. Raise the priority and do the 5 hour rebuild in the same shutdown.
   - The work **agrees**
7. Safety: boiler house CO averaged 41, 44 and 37 ppm from 00:00 to 02:59 on 13 March with furnace draft positive and the ID damper at 100%; the alarm was reset with no incident report logged. Pile B probe B2 rose from 122 to 152 F (+5 F/day) and reaches 160 F about 16 to 17 March. The weekly diesel fire pump run due 12 March was not done and never made up. Eyewash still weak, WO 26-0197 overdue since 13 March (item 10-4 open).
   - The work **agrees**
8. Other: drum level LT-102B has read exactly 0.42 in since 15:00 on 13 March, just after the 14:30 column blowdown, so it is likely valved off; the two out of three trip is degraded. Ten Selkirk loads at 55.8 to 59.4% moisture (275 tons) went to pile A and straight to reclaim against OP-02 section 4. Item 10-2 closed: bearing done 10 March, guard back 11 March. Softener B hardness 1.4 ppm on 14 March was corrected to 0.1 the same morning; high makeup used the run up early.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
