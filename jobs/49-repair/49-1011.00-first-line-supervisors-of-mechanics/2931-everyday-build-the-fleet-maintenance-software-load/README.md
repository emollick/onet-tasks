# Build the fleet maintenance software load file

[All jobs](../../../README.md) › [Repair](../../README.md) › [First-Line Supervisors of Mechanics, Installers, and Repairers](../README.md) › everyday assignment for O\*NET task 2931

> **O\*NET task:** Develop or implement electronic maintenance programs or computer information management systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a coach company's paper service sheets, fleet list and service log into a complete, import-ready maintenance program file for its new fleet software. |
|:---|:---|
| Employer (invented) | Ruby Hill Coach Lines, Denver, CO |
| To hand over | Excel import workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **10 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 2291: WrenchLedger load file**  
> **Opened:** Monday, January 12, 2026, 2:10 PM  
> **From:** Lorraine Crabtree, Director of Operations  
> **Assigned to:** Matthew Papadakis, Maintenance Supervisor  
> **Priority:** High  
> **Due:** Friday, January 16, end of day
>
> Matthew,
>
> We go live on WrenchLedger February 2. Mei Singh at WrenchLedger needs our load file Friday. Please build it.
>
> Use her template and fill in all five tabs:
>
> - Equipment: every unit we still own
> - PM programs: all the sheets we run now, plus the new set for the four Freightliners
> - PM tasks: the full task list for every program, ready for the guys to work from on the tablets
> - PM assignments: every unit on every program it gets, with last done, next due and status as of today
> - Load notes: anything Mei should know
>
> The annual inspection sheet just says "per Appendix A." Write that one out section by section so it works on a tablet. One list for the whole fleet is fine.
>
> What we decided Thursday is in the kickoff notes. Ethan read all the odometers this morning and they're in the fleet list. Leave out parts, labor hours and repair history. That comes later.
>
> Send back one Excel file, named `RubyHill_WL_load_2026-01-12.xlsx`. It goes straight to Mei, so it needs to import clean the first time.
>
> Attached:
>
> - `WL_import_template.xlsx`
> - `WrenchLedger_import_guide.pdf`
> - `kickoff_notes_2026-01-08.docx`
> - `fleet_list_2026-01-12.xlsx`
> - `shop_PM_sheets_rev4.docx`
> - `S2C_severe_duty_chart.pdf`
> - `shop_service_log.xlsx` (second tab is the long services off the office board)
>
> Lorraine  
> lcrabtree@rubyhillcoach.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [S2C\_severe\_duty\_chart.pdf](inputs/S2C_severe_duty_chart.pdf) · PDF, 6 KB
- [WL\_import\_template.xlsx](inputs/WL_import_template.xlsx) · Excel workbook, 10 KB
- [WrenchLedger\_import\_guide.pdf](inputs/WrenchLedger_import_guide.pdf) · PDF, 8 KB
- [fleet\_list\_2026-01-12.xlsx](inputs/fleet_list_2026-01-12.xlsx) · Excel workbook, 9 KB
- [kickoff\_notes\_2026-01-08.docx](inputs/kickoff_notes_2026-01-08.docx) · Word document, 37 KB
- [shop\_PM\_sheets\_rev4.docx](inputs/shop_PM_sheets_rev4.docx) · Word document, 45 KB
- [shop\_service\_log.xlsx](inputs/shop_service_log.xlsx) · Excel workbook, 25 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RubyHill\_WL\_load\_2026-01-12.xlsx](output/RubyHill_WL_load_2026-01-12.xlsx) · Excel workbook, 50 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Lorraine,
>
> The load file is ready: `RubyHill_WL_load_2026-01-12.xlsx`. It has 24 units, 22 programs, 383 task lines and 212 assignments. I checked it against the bounce list in Mei's guide and recalculated every due date and status a second way, with no errors. I couldn't run it through WrenchLedger itself.
>
> **Before it goes to Mei**
> - **Annual inspection:** I wrote out Appendix A section by section, but had no copy of the regulation to check it against. Please have an inspector compare the DOT lines to the red form or the current Appendix A.
> - **Hold on fail:** I made these calls line by line. The close ones are:
>   - Hold: entry doors, exit decals and wheel bearing play.
>   - No hold: governor cut-out and the 6/32 winter tread check.
> - **Question for Mei:** Some shared lines apply only to certain units, such as tag axle tread on coaches. I asked her in Load notes to confirm that techs can mark those N/A.
>
> **Overdue as of today (9)**
>
> | Unit | What | How far over |
> |---|---|---|
> | 211 | Wheelchair lift check | 64 days |
> | 224 | Emergency exit check | 36 days |
> | 103 | A service | 6,415 mi, 24 days |
> | 222 | A service | 6,618 mi, 81 days |
> | 105 | Long service | 6,495 mi |
> | 223 | Long service | 2,635 mi |
> | 107 | B service | 148 mi |
> | 205 (down) | A service | 15 days |
> | 205 (down) | Long service | 7,329 mi |
>
> I'd do the 211 lift and 224 exits first. Annual inspections also come due on 105 (January 21) and 206 (February 7). Emergency exit checks come due January 18–26 on 103, 107, 104, 205 and 202.
>
> **What WrenchLedger won't show you**
> - **109 and 214 have no winter prep logged.** The system will show them as current until September 1. Check both for chains now.
> - **211, 212 and 213 have chart items our Ford sheets never called for.**
>   - The log shows no fuel filter, air dryer cartridge or axle U-bolt retorque on any of them.
>   - 211 and 212 are also past the chart on power steering fluid and the crankcase vent filter.
>   - Their past services count as agreed Thursday, so 213 won't be prompted for the C items until December. I'd do these at each unit's next visit.
> - **Freightliner oil changes move from every A to every B** (15,000 miles or 6 months), per the S2C chart.
>
> Units 102 and 203 are left out. My other assumptions are in Load notes.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every vehicle is listed, all 212 service due dates and statuses match the shop records when recalculated, and the file follows the import rules. The checklists are complete and the oddities are explained for Mei.
- **Nothing** (counts). All 24 vehicles, 22 service programs and 212 due dates match the shop's records when recalculated. The task lists follow the import rules, the annual inspection is fully written out, and the notes flag the oddities.
- **Nothing**. All 24 vehicles and all 212 service dates, mileages and statuses match the shop's records when recalculated. The file follows the importer's rules, the task lists are complete, and the open question is clearly flagged for Mei.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The file is ready to send. Units, programs and all 212 service assignments match the shop's records and the import rules, including the coach with the replaced odometer. The task lists are complete and clearly worded, and no real mistakes were found.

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
| What it does best | All 212 unit-and-program rows carry correct last-done, next-due and status figures, including the replaced-odometer coach and the nested services. | All 212 due-date rows match the service log, including the coach with the replaced odometer, and the file follows every import rule I checked. | All 212 unit-and-program rows carry the right last-done, next-due and status, including the coach whose dash meter was replaced. |
| What holds it back | Shared lists carry measurement lines for only some units, so the file relies on Mei confirming technicians can mark them not applicable. | The single annual inspection list mixes measurements for different vehicle types, so technicians must mark some lines not applicable, which the software may not allow. | The shared annual inspection list is long, and techs must mark many unit-specific lines not applicable, which Mei still has to confirm works. |
| Why this grade | I recalculated every due date and status from the logs and they hold. Tasks are written out plainly, the Freightliner programs follow the chart, and the notes flag the oddities. Most supervisors would slip somewhere in this much detail. | I recalculated every due date and status and found no errors. Tasks are written clearly for tablets, the Freightliner programs fit the maintenance chart, and the notes flag real oddities. Most supervisors would slip somewhere in this much detail. | My recalculation of service dates, mileages and statuses matched the file throughout. It follows the import rules, writes out clear tasks, builds the Freightliner programs correctly, and explains oddities. Most supervisors would slip somewhere in this much detail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The load file follows the import rules, and every date, mileage and status matched the shop log when recalculated. The two faults are in the covering message only and do not stop the file going to Mei.
- **Nothing** (the middle answer). The load file follows the import rules, and every due date and status matched when I recalculated them from the logs. The two confirmed slips are in the covering message's extra advice, not in the file going to Mei.
- **Nothing**. The load file is complete, follows the import rules, and every due date and status matched when recalculated from the shop's records. The two slips are in the covering message's extra advice, not in the file going to Mei.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Confirm in the service log that the steering bolt check was never recorded, then add it to the message as overdue on 211, 212 and 213, to be done promptly.
- **10 minutes** (counts). Add the steering bolt torque check to the message's overdue list for 211, 212 and 213, with miles overdue and a warning that the system shows it current.
- **12 minutes**. Confirm in the service log that no steering bolt check was recorded, then add it to the message as overdue on 211, 212 and 213, to be done now.

### Confirmed mistakes

Mistakes that matter:

1. The message's list of overdue work on minibuses 211, 212 and 213 leaves out the torque check on the steering arm, steering box and drag link bolts. All three are past its 20,000-mile or 12-month limit, yet the system shows them current. *(missing)*

Slips that would do no harm:

1. The message says 109 and 214 will show as current on winter prep until September 1. With the 30-day warning in the file, they will change to due soon on August 2. *(fact or figure)*

The verdict: The load file is complete and accurate: every unit, date, mileage and status matches the shop's records and follows the import rules. The cover message, though, omits an overdue steering bolt check on three minibuses from its catch-up list.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every unit, program, last-done date, due date and status is right, including the swapped odometer on 107 and the never-done services. | All five tabs meet the import rules, and the due dates and statuses, including the swapped-odometer coach, follow the service log. | All five tabs are complete and follow the import rules, with due dates, life miles and overdue statuses worked out correctly across 212 assignments. |
| What holds it back | The warning about overdue Freightliner chart items leaves out the steering bolt torque check, which the system will show as current on three buses. | The warning about work never done on minibuses 211, 212 and 213 leaves out the overdue steering bolt torque check. | The message's catch-up list for minibuses 211, 212 and 213 omits the overdue steering bolt torque check, a safety item the system shows as current. |
| Why this grade | The load file follows the vendor's rules, its due dates and statuses recalculate correctly, and the inspection list is fully written out. The message flags real safety work, missing one steering check. Most supervisors would make more data errors. | The file looks ready to import, handles the traps in the records and flags real overdue safety work. It misses one steering check in an extra warning that most supervisors would not have written at all. | The file can go to the software company as it stands, and the message flags real overdue safety work. It misses one steering check in a warning most supervisors would never have written. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 212 PM assignments from the service log, long-service board and fleet list (last done, meter, source, next due, status): no differences, none missing, no duplicates. Result: 9 OVERDUE, 11 DUE\_SOON, 192 CURRENT.
- Compared all 24 Equipment rows with the fleet list: all match. The 107 offset (412,386; life 446,233) is right, 102 and 203 are left out, 205 is DOWN, and every VIN passes its check digit.
- Checked the 22 programs against the kickoff notes and Rev 4 sheets (intervals, includes, fixed dates, warnings, Applies\_To): all correct.
- Ran the guide's bounce list: no formulas, merged cells, blank rows, over-length text, off-list values, broken Seq steps or MEASURE lines without a limit. Tabs and headers match the template.
- Read the 383 task lines against the shop sheets and S2C chart: every item is carried over, limits are right, and each chart item sits in the longest program that stays inside its interval.
- Checked the DOT list against the Appendix A section order and content from trade knowledge: sections 1 to 15 are covered, with the non-applicable items disclosed.
- Recalculated the message's overdue table (days and miles), its upcoming dates and its counts: all correct.
- Checked the message's catch-up list for 211, 212 and 213 against the S2C chart and log: one overdue safety item is missing.

Inspector 2:

- Equipment: all 24 rows compared with the fleet list by script (VIN, plate, odometer, dates, seats, GVWR, lift). No differences, and the 107 offset is right. I read brake type and site against the list and they match.
- PM\_Assignments: all 212 rows rebuilt from the service log, long-service board, in-service data and guide rules. Every date, meter, source and status matches.
- PM\_Programs: intervals, warnings, includes and class codes checked against Rev 4 and the kickoff notes. All correct.
- Freightliner programs: each S2C chart item checked for placement. Each is in the longest program that stays inside its chart interval, and the limits match.
- PM\_Tasks: each Rev 4 sheet line traced to a task line. None missing, and the limits match the shop limits.
- Annual inspection: compared with Appendix A to Part 396, sections 1 to 15, from trade knowledge. Coverage and section order hold up.
- Bounce list: no formulas, merged cells, duplicate assignments, over-length task text or MEASURE lines without limits. Column order matches the template.
- Message: counts, the nine overdue rows and their overages, and the upcoming inspection and exit dates all recalculated. All correct.
- Message: the 'What WrenchLedger won't show you' section checked against the chart, log and program warnings. Two points found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Equipment tab has 24 units: 8 MC, 5 MG, 4 MD, 6 VN, 1 SV. Sold 102 and totaled 203 are left out; 205 loads as DOWN, all others ACTIVE.
   - The work **agrees**
2. MC-107: Meter\_Display 33,847, Meter\_Offset 412,386, Meter\_Life 446,233. Log readings after 6/17/25 also need the offset, so its last B (9/22/25, dash 15,699) is 428,085 life miles, next due 446,085, OVERDUE by 148 miles.
   - The work **agrees**
3. PM\_Programs tab has 22 programs: MC-A/B/C/L, MG-A/B/C/L, MD-A/B/C/L/V, VN-A/B/L, EMX, DOT, LFT, EXT, WIN (FIXED 09-01), ACS (FIXED 05-01). B includes A and C includes B. VN programs apply to VN and SV.
   - The work **agrees**
4. PM\_Assignments tab has 212 rows: DOT 24, EXT 24, EMX 23, ACS 23, WIN 17, LFT 8, MC-A/B/C/L 8 each, MG-A/B/C/L 5 each, MD-A/B/C/L/V 4 each, VN-A/B/L 7 each.
   - The work **agrees**
5. Nine rows are OVERDUE on 1/12/26: MC-103 MC-A, MC-105 MC-L, MC-107 MC-B, MG-205 MG-A, MG-205 MG-L, MD-211 LFT, VN-222 VN-A, VN-223 VN-L, VN-224 EMX.
   - The work **agrees**
6. Eleven rows are DUE\_SOON: EMX on MC-103, MC-104, MC-107, MG-202 and MG-205; MC-105 MC-A and DOT; MG-206 MG-L and DOT; MD-212 MD-C; VN-224 VN-L. The other 192 are CURRENT.
   - The work **agrees**
7. Freightliner chart placement: steering bolt torque check (20,000/12) goes in MD-B; P/S fluid (50,000/24) and crankcase filter (60,000/24) in MD-C; trans fluid and rear axle lube in MD-L; valve lash, coolant, DEF pump filter and DPF cleaning in MD-V. MD-A, B and C also carry driver area, body and passenger items from the Ford sheets.
   - The work **agrees**
8. Baseline sources: 169 LOG, 13 LONG, 30 INSVC. INSVC covers MC-109 on every program, MD-214 on everything except MD-A and EMX, MD-L and MD-V on all four Freightliners, and the L service on 205, 206, 223, 224, 225 and 226.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
