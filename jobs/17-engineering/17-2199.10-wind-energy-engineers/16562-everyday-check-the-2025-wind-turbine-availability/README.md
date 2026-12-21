# Check the 2025 wind turbine availability statement

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Wind Energy Engineers](../README.md) › everyday assignment for O\*NET task 16562

> **O\*NET task:** Analyze operation of wind farms or wind farm components to determine reliability, performance, and compliance with specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalculate a wind farm's 2025 contractual availability from SCADA logs, compare it with the service contractor's statement, and draft the contract objection letter. |
|:---|:---|
| Employer (invented) | Sheyenne Prairie Power Cooperative, Fargo, ND |
| To hand over | Excel workbook and a Word objection letter with schedule of disputed events |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kimberly Cole <k.cole@sheyenneprairiepower.coop>  
> **To:** Jin Kealoha <j.kealoha@sheyenneprairiepower.coop>  
> **Date:** Monday, February 9, 2026  
> **Subject:** Maple Coulee 2025 availability: check Northline's statement
>
> Jin,
>
> Northline's 2025 availability statement for Maple Coulee came in on January 28. They report 97.23% against the 97.00% guarantee and say no damages are due. Under Exhibit F we have 30 days from receipt to object in writing, so anything we dispute has to go out by Friday, February 27.
>
> Please work out the 2025 availability yourself from the SCADA event log, following Exhibit F, and compare it with their statement. I need two things:
>
> 1. An Excel workbook with our calculation. It should have:
>    - the treatment and hours for every event in the log
>    - availability for each of the 33 turbines and for the year, next to Northline's figures
>    - liquidated damages, if any
>    - a schedule of every event where we differ from Northline, with event number, their hours, our hours, and the Exhibit F section we rely on. Include any that go in their favor.
>    - Contractor Downtime by turbine system, so I can see what is driving it
>
> 2. A letter to Henry Garcia at Northline for my signature, as a Word file. This is our notice under F.9, with the schedule from the workbook attached to it. If any turbine falls under the individual limit in F.8, include that notice too. Two pages at most, not counting the schedule.
>
> If we come out agreeing with them, tell me and make the letter an acceptance instead.
>
> Attached are Exhibit F, Northline's cover letter and statement, the event log, the alarm code list, hourly met mast data, and Tyrone's operations log, which also has the revenue meter totals.
>
> Please have both to me by Wednesday, February 18. That gives Evelyn time to read the letter before it goes out.
>
> Thanks,  
> Kimberly
>
> Kimberly Cole  
> Generation Engineering Manager  
> Sheyenne Prairie Power Cooperative, Fargo, ND

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MCW\_SCADA\_event\_log\_2025.csv](inputs/MCW_SCADA_event_log_2025.csv) · CSV table, 156 KB
- [MCW\_alarm\_codes.xlsx](inputs/MCW_alarm_codes.xlsx) · Excel workbook, 7 KB
- [MCW\_met\_mast\_M1\_hourly\_2025.csv](inputs/MCW_met_mast_M1_hourly_2025.csv) · CSV table, 350 KB
- [Northline\_2025\_Availability\_Statement.xlsx](inputs/Northline_2025_Availability_Statement.xlsx) · Excel workbook, 96 KB
- [Northline\_cover\_letter\_2026-01-26.pdf](inputs/Northline_cover_letter_2026-01-26.pdf) · PDF, 3 KB
- [SMA\_Exhibit\_F\_Availability\_Guarantee.pdf](inputs/SMA_Exhibit_F_Availability_Guarantee.pdf) · PDF, 11 KB
- [SPPC\_operations\_log\_2025.xlsx](inputs/SPPC_operations_log_2025.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Maple\_Coulee\_2025\_availability\_check.xlsx](output/Maple_Coulee_2025_availability_check.xlsx) · Excel workbook, 713 KB
- [Northline\_F9\_objection\_letter\_2025.docx](output/Northline_F9_objection_letter_2025.docx) · Word document, 55 KB

Northline\_F9\_objection\_letter\_2025.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Northline_F9_objection_letter_2025.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Northline_F9_objection_letter_2025.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kimberly,
>
> We don't agree with Northline, so the letter is an objection, not an acceptance. The workbook and the letter are ready for you and Evelyn.
>
> | 2025 | Ours | Northline |
> |---|---|---|
> | Annual Availability (guarantee 97.00%) | **96.51%** | 97.23% |
> | Contractor Downtime, 33 turbines | 9,765.80 h | 7,714.23 h |
> | Liquidated damages | **\$46,729.74** | \$0 |
> | Turbines below 92.0% | T-09 (91.54%), T-22 (89.02%) | T-22 (89.32%) |
>
> **The dispute:** We differ on 107 events. The largest groups, in added Contractor Downtime, are:
> - **Power limits from turbine faults:** 536 h that Northline did not count.
> - **Northline's own manual stops:** 362 h that it logged as Owner stops.
> - **T-27 lightning damage:** 345 h. The strike was 87 kA, and Force Majeure needs more than 200 kA.
>
> No single group decides the result. If Northline won any one of them, availability would still be below 97.00%.
>
> **In Northline's favor:** 18 events, which take 145 h off its downtime. They include our own inspection stop at T-05 and our transformer outage at T-31.
>
> **What is driving downtime:** Pitch is the largest system at 20%, followed by converter (15%), gearbox (12%) and generator (12%). The T-22 main bearing, T-09 gearbox and T-27 blade events together make up 16%.
>
> **F.8 notice:** The letter covers both T-09 and T-22. Northline had T-09 at 92.87%, so this one will be new to them.
>
> **For you and Evelyn to check:**
> 1. **Open reading of F.4(a):** At T-14 and T-29, a separate fault began during the June 20–21 grid outage. I counted the fault hours once the log closed the grid stop. If the grid exclusion ran to its four-hour limit instead, the result would be 96.52% and \$45,771.33.
> 2. **Delivery:** Exhibit F only says "written notice." Please check the notice clause in the main agreement for how it must be sent.
> 3. **Date:** I left the day blank. The letter must go out by Friday, February 27.
>
> The letter runs two pages. Besides the event schedule, I attached availability by turbine and the weather stand-down hours, because they support the notice.
>
> Files are in output/:
> - Maple_Coulee_2025_availability_check.xlsx
> - Northline_F9_objection_letter_2025.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The total hours match the raw turbine log, the damages follow the contract formula, and the letter gives every notice required within two pages. One overstated workbook note about automatic updating changes no result at the actual contract values.
- **Nothing** (counts). An independent recalculation from the raw logs gave the same hours, 96.51% availability and \$46,729.74 damages. The letter meets the contract's notice rules. The overstated note about changing inputs does not affect this year's claim.
- **Nothing**. I recalculated the year from the raw log and got the same availability and downtime. The letter gives everything the contract requires, within two pages. The workbook's overstated auto-update note changes no result at the contract's fixed values.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Inputs sheet says changing a value updates everything. It does not: event treatments, the list of disputed events, the names of turbines below the limit and the explanations are typed in. Results at the actual contract values are correct. *(wording)*

The verdict: The availability (96.51%), damages (\$46,729.74) and event hours are correct, and the two-page letter gives proper notice with every disputed event listed. The only fault is a workbook note overstating how much updates when a contract value is changed.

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
| What it does best | It applies every contract rule to all 1,545 events, reconciles fully to Northline's figures, and concedes the items that go Northline's way. | It recalculates all 1,545 events correctly under the contract and ties every disputed hour to an event number, section and reason. | It applies every contract counting rule to all 1,545 events, concedes points in Northline's favor, and reconciles the full difference to 107 numbered events. |
| What holds it back | The workbook says changing an input updates everything, but event treatments, the dispute list and the explanations are typed in. | The workbook says changing an input updates everything, but event treatments, the dispute list and the explanations are typed in. | The workbook says changing an input updates everything, but event treatments, the disputed list and explanations are typed in. |
| Why this grade | The availability, damages and second under-limit turbine are right and traceable event by event. The letter fits two pages, meets the contract's notice rules and is ready to sign. Most professionals would miss some of the traps. | The availability, damages and two low-turbine notices are right, corrections favoring the contractor are included, and the letter fits two pages and meets the contract's notice rules. Most professionals would miss some of these traps. | The availability, damages and low-turbine findings are right, and the letter is ready to sign within two pages. Most professionals would miss some overlaps, late restarts or partial exclusions. The only slip is a harmless note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw event log gives the same downtime and 96.51% availability. The letter meets the contract's notice rules and fits two pages. The known slips change no total, claim or decision.
- **Nothing** (counts). The availability, damages and disputed events follow the contract and agree between workbook and letter. The two known faults, an overstated note about updating and a hundredth-of-an-hour rounding mismatch, change no result or decision.
- **Nothing**. I recalculated the year independently from the event log and contract. Every event, the 96.51% result and the \$46,729.74 damages matched. The letter meets the contract's notice requirements; the known slips change nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Inputs sheet says changing a value updates everything. It does not: event treatments and the list of 107 disputed events are typed in, so some changes give incomplete results. Figures at the actual contract values are correct. *(does not work)*
2. In the letter's Schedule 1, item 63 (turbine T-28) shows 46.10 hours in the columns but 46.09 in the explanation beside it. The exact figure is 46.095, so both should be rounded the same way. No total changes. *(fact or figure)*

The verdict: The availability, damages and disputed-event figures all match a fresh calculation from the source records, and the two-page letter gives the notices the contract requires. The only faults are an overstated note about automatic updating and a 0.01-hour rounding mismatch.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every contract rule is applied correctly across 1,545 events, and all 107 disputes carry hours, clause and evidence in a letter ready to sign. | It applies every contract counting rule correctly to 1,545 events and turns the result into a complete, signable two-page objection notice. | It applies every contract rule to all 1,545 events correctly, catches 107 disputed ones including those favoring Northline, and ties them to the damages. |
| What holds it back | The workbook claims changing an input updates everything, but event treatments and the disputed list are typed in, so some changes would not carry through. | Event treatments and the disputed list are typed in, so changing an input does not update the workbook fully as it claims. | The workbook claims changing an input updates everything, but event treatments and the disputed list are typed in, so some changes give incomplete results. |
| Why this grade | The availability, damages and second under-performing turbine are right, the two-page notice meets the contract's requirements, and points favoring the contractor are included. Most professionals would miss some of these traps; the remaining slips are harmless. | The availability and damages figures are right, all 107 disputed events are listed with hours and contract clause, and corrections favoring the contractor are included. Most professionals would miss some counting rules; the slips here are trivial. | The availability, damages and event list hold up, the two-page letter meets every notice requirement, and open judgment calls are flagged. Most professionals would miss some traps in this log; the remaining slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 1,545 events minute by minute from the SCADA log, Operations Log, met data and Exhibit F before comparing. Every event's Contractor Downtime and Excluded Hours match the workbook to 0.001 h.
- Annual Availability: I get 96.514%, which rounds to 96.51%. Contractor Downtime is 9,765.80 h and Excluded Hours are 8,653.28 h. All match.
- Liquidated damages: 353,994.3 MWh, \$26.00 per MWh and 96.51% give \$46,729.74, below the \$385,440 cap. Matches.
- Turbines below 92.0%: T-09 at 91.54% and T-22 at 89.02%, no others. Matches.
- Northline's own figures (97.23%, 7,714.23 h, 10,243.98 h) reproduce from its statement. Matches.
- Independent list of events where CD or EH differs from Northline: 107 events, the same set as the Schedule, with the same hours on both sides.
- Letter Schedule 1 compared row by row with the workbook schedule: event numbers, turbines, hours and Exhibit F sections agree.
- Letter Schedule 2 figures agree with the workbook's Turbines sheet. Schedule 3 stand-down totals (238 logged, 135 excluded, 103 not excluded) agree with the met data.
- Weather holds: 87 of the 214 deducted hours were below 12.0 m/s, and T-27 earns 8 excluded hours. Confirmed against met mast means.
- Scheduled Maintenance: seven turbines go over 60 h, 109.35 h in excess. Confirmed.
- Message claims checked: the 16% share for three events, 18 events and 145 h in Northline's favor, and the T-14/T-29 alternative of 96.52% and \$45,771.33. All correct.
- Systems sheet: totals tie to 9,765.80 h. The remark-based regrouping in Table 2 adds up.
- Letter layout: body is two pages, the F.8 and F.9 notices are both included, and the schedules are attached and readable.
- Recalculated the workbook with changed Inputs values. The base case reproduces, but some Inputs changes do not carry through fully (see the mistake listed).

Inspector 2:

- Rebuilt all 1,545 events independently under F.4 to F.6 (overlaps, year boundary, 4 h and 6 h limits, 60 h allowance, met-mast tests): every event's downtime and excluded hours match the workbook
- Annual Availability 96.51% (96.514% before rounding) against Northline 97.23%: both reproduced
- All 33 turbine availabilities match; only T-09 (91.54%) and T-22 (89.02%) are below 92.0%, and both are in the F.8 notice
- Liquidated damages: 353,994.3 MWh x \$26 x 0.49/96.51 = \$46,729.74, below the \$385,440 cap: correct
- Schedule of 107 disputed events: same set as mine, none missing or extra; turbine, code, start time and hours in the letter all match the log and my calculation
- Northline-favor items (T-05 owner stop, T-31 transformer, 16 overlaps) are present and correct
- Weather stand-down hours tested hour by hour against the 12.0 m/s mean: 135 of 238 excluded, 127 of Northline's 214: correct
- Alternative F.4(a) reading gives 96.52% and \$45,771.33: confirmed
- Downtime by system and the fifteen largest events: totals, shares and ranking correct
- Letter: addressee, dates, agreement number, section references and quoted figures match the inputs; body is two pages; page images are legible
- Changed values on the Inputs sheet and recalculated in LibreOffice: headline results follow, but the Schedule does not pick up newly disputed events

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Annual Availability is 96.51% (unrounded 96.5141%), the mean of 33 turbine values under F.3, against Northline's 97.23% and the 97.00% guarantee. The guarantee is not met.
   - The work **agrees**
2. Liquidated damages are \$46,729.74: (97.00 - 96.51) / 96.51 x 353,994.3 MWh x \$26.00. Energy is the sum of 12 months on the Revenue meter sheet. The cap is 20% of \$1,927,200 = \$385,440 and does not bind.
   - The work **agrees**
3. Total Contractor Downtime is 9,765.8 h against Northline's 7,714.2 h, a net increase of 2,051.6 h. Excluded Hours are 8,653.3 h against 10,244.0 h.
   - The work **agrees**
4. Two turbines are below the 92.0% limit in F.8: T-22 at 89.02% and T-09 at 91.54%. Northline reports only T-22 (89.32%).
   - The work **agrees**
5. Largest reclassifications to Contractor Downtime: power limits 535.9 equivalent h (13 events, F.5(b)); 16 technician manual stops with no Operations Log entry 361.6 h; T-27 lightning at 87 kA, below 200 kA, 344.65 h net of 8 supported weather hold hours; 9 single-turbine grid alarms with no Operations Log entry 217.5 h.
   - The work **agrees**
6. Other increases: grid and BOP restarts beyond four hours 195.3 h (11 events); low temperature restarts beyond six hours 183.0 h (11 events); Scheduled Maintenance above 60 h 109.4 h (T-04, T-11, T-15, T-21, T-26, T-29, T-32); weather holds with mean wind under 12 m/s 87.0 h; three communication gaps with no energy advance 81.5 h; five T-06 low temperature stops with no hour below -30 C 80.8 h.
   - The work **agrees**
7. Corrections in Northline's favor: T-31 grid loss stop on 4-5 November (pad-mount transformer, 15.6 h), T-05 on 6 August (Owner's blade inspection, 11.5 h), and overlapping stops counted twice, net 118.0 h.
   - The work **agrees**
8. Contractor Downtime by system, highest first: Pitch 1,944.4 h, Converter 1,424.4 h, Gearbox 1,157.8 h, Generator 1,147.9 h, Control and sensors 727.3 h, Yaw 710.2 h, Main shaft 689.3 h, plus 109.4 h of Scheduled Maintenance above allowance.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
