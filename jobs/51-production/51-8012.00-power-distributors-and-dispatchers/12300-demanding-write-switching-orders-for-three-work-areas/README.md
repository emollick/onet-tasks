# Write switching orders for three work areas

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Distributors and Dispatchers](../README.md) › demanding assignment for O\*NET task 12300

> **O\*NET task:** Prepare switching orders that will isolate work areas without causing power outages, referring to drawings of power systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write three switching orders that isolate a cable, a transformer and a switchgear unit on a private power system while every tenant stays on. |
|:---|:---|
| Employer (invented) | Edmund Street Works Power Association, Peoria, IL |
| To hand over | Word file with three switching orders and marked-up one-lines, plus a one-page Word note |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **60 minutes**, so 95% of a person's time is saved (three judges: 55 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sharon Black, Operations Manager, Edmund Street Works Power Association  
> **To:** Operator on the desk  
> **Date:** Monday 13 April 2026  
> **Subject:** Notes from this morning, and the one that's yours
>
> Good morning, and thank you for minding the desk while the rest of us were in the meeting. I saved you a doughnut. Here is what we talked about.
>
> **Spring work, week of 20 April.** In the room: Lucas Bryant, Juan Esposito, Nancy Silva, me. Graciela OBrien on the phone.
>
> Three jobs, with the days we pencilled:
>
> | Work area | Job | Day |
> |---|---|---|
> | FC-21 in MH-4 | Amanda Reed's crew cuts out splice S-21B and puts in a new piece | Tue 21 |
> | T1 | Our people change the 13.8 kV bushing gaskets and the cable leads from T1 to 52-M1, while Illinois Valley has line 6931 down | Wed 22 |
> | PS-5 | Old gear off the pad, new gear on, also Amanda's crew | Thu 23 |
>
> Friday 24 is open as a spare day.
>
> - Lucas reads, Juan operates, on all three. They can start as early as 05:00 if you need them.
> - Nancy says Bluff Street Biologics still brings up last September's blink every time she sees them. We promised the tenants that nobody loses power for any of this, not even for a second, and I would love to keep that promise.
>
> **Action item (you):** write the switching orders for the three jobs, so that each work area is safe to put hands on and every tenant stays on.
>
> What I'd like back by noon Wednesday the 15th:
>
> 1. One Word file (.docx) with three switching orders on our form ES-41, taking out and putting back. With each one, a marked-up one-line showing what is open, what is feeding what and where the grounds are while the crew is working.
> 2. A one-page note to me (.docx). Tell me which day each job goes and why, anything you had to decide, and what Nancy and I need to arrange, with whom and by when.
>
> The drawings, schedules, log, March demand and everybody's emails are in the folder. Lucas and Juan will work straight from what you write, so please put in everything they need.
>
> Thank you, truly. I sleep better when you write these.
>
> Sharon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-101\_to\_E-103\_system\_drawings.pdf](inputs/E-101_to_E-103_system_drawings.pdf) · PDF, 23 KB
- [OR-26-03\_FC-21\_restriction.pdf](inputs/OR-26-03_FC-21_restriction.pdf) · PDF, 3 KB
- [demand\_by\_transformer\_Mar2026.xlsx](inputs/demand_by_transformer_Mar2026.xlsx) · Excel workbook, 9 KB
- [email\_A\_Jackson\_Lockhaven\_switchboard.eml](inputs/email_A_Jackson_Lockhaven_switchboard.eml) · email, 1 KB
- [email\_A\_Reed\_crew\_dates.eml](inputs/email_A_Reed_crew_dates.eml) · email, 1 KB
- [email\_D\_Brown\_foundry\_schedule.eml](inputs/email_D_Brown_foundry_schedule.eml) · email, 1 KB
- [email\_N\_Guzman\_line\_6931.eml](inputs/email_N_Guzman_line_6931.eml) · email, 1 KB
- [equipment\_schedules.xlsx](inputs/equipment_schedules.xlsx) · Excel workbook, 15 KB
- [form\_ES-41\_switching\_order.docx](inputs/form_ES-41_switching_order.docx) · Word document, 37 KB
- [operating\_manual\_section\_4\_switching.docx](inputs/operating_manual_section_4_switching.docx) · Word document, 38 KB
- [relay\_setting\_sheet\_RS-13\_rev4.pdf](inputs/relay_setting_sheet_RS-13_rev4.pdf) · PDF, 3 KB
- [switching\_log\_Oct2025-Apr2026.csv](inputs/switching_log_Oct2025-Apr2026.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Sharon\_spring\_switching.docx](output/Note_to_Sharon_spring_switching.docx) · Word document, 38 KB
- [Switching\_orders\_SO-26-012\_to\_014.docx](output/Switching_orders_SO-26-012_to_014.docx) · Word document, 1.2 MB

Note\_to\_Sharon\_spring\_switching.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Sharon_spring_switching.docx, page 1" width="300"></a>

Switching\_orders\_SO-26-012\_to\_014.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Switching_orders_SO-26-012_to_014.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Sharon,
>
> The three switching orders and your one-page note are done. All three jobs can be done with every tenant staying on, but **the splice has to move from Tuesday to Monday the 20th**. Amanda Reed needs to hear that by the end of Thursday the 16th.
>
> | Day | Job | Order | Why that day |
> |---|---|---|---|
> | Mon 20 | FC-21 splice | SO-26-012 | On Tuesday the foundry is melting. Ring 1 would put 265 A on breaker 52-11, which picks up at 240 A. Friday is too late, because T1 can't be switched without a blink until FC-21 is repaired. |
> | Wed 22 | T1 | SO-26-013 | This is Illinois Valley's only day before October. |
> | Thu 23 | PS-5 | SO-26-014 | The crane is booked for Thursday only. |
>
> I ran every switching step through a load model using the highest March readings for that weekday. No tenant drops and no limit is passed. The amps while two feeders are tied together are my own calculation, so please have Graciela check them.
>
> **Where the promise is thin**
> - **Monday night:** if the splice fails its test, the foundry can only melt Tuesday from the South substation. Moving it there takes about a minute off, with the furnace empty. T1 could also lose its Wednesday.
> - **Wednesday:** the whole site hangs on line 6947. If it trips, everything is dark and we can't switch around it.
> - **Thursday:** Lockhaven runs on one transformer, and Dutton and the fire pump run on a temporary jumper. Tazewell Fastener and the gatehouse have no second feed.
>
> **What I need from you**
> 1. Check and sign the orders, and get them to Lucas and Juan by the end of Thursday the 16th.
> 2. Name one person to hold the T1 clearance. Nobody's email says who, so I left it blank.
> 3. Ask Graciela for the lowest safe gas pressure in PS-5. I used 5 psi as a working figure because the folder doesn't give one.
>
> The rest of what you and Nancy need to arrange is in the note, with names and dates. Tag numbers carry on from the log. If other tags are used before Monday, Lucas and Juan should write in the real ones.
>
> Thank you for the doughnut.
>
> Files are in output/:
> - Switching_orders_SO-26-012_to_014.docx
> - Note_to_Sharon_spring_switching.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The plan, days and switching sequence are sound and keep tenants on. But the switchmen follow these orders literally, and a few Thursday steps, one outage promise and one diagram tag would stop or mislead them.
  - Rewrite Thursday's cable insulation test so it can be done: add steps to lift the safety grounds, test and re-ground, or test after the grounds come off. (25 minutes)
  - Fix Thursday's 05:00 first step: arrange for the contractor to confirm new gear and crane by then, and say so in the order and the note. (8 minutes)
  - Correct the foundry's 'about one minute' power loss to several minutes, or station a switchman at each switch, in the order, note and message. (10 minutes)
  - Change the expected reading in Thursday evening's step B50 from about 75 amps to about 27, because the furnace is off by then. (5 minutes)
  - Move danger tag 1189 on Wednesday's diagram from beside the live station transformer to the withdrawn drawer, PT-M1. (7 minutes)
- **60 minutes** (counts). The days, switching sequence and tenant protection are sound. But switchmen follow these orders line by line, and Thursday's asks for a cable test that cannot be done while grounded and could stall at its first step.
  - Rewrite Thursday's cable test so each cable's safety ground comes off, the cable is tested, and grounds and sign-off follow in a workable order; update the grounds table. (25 minutes)
  - Fix Thursday's 05:00 first step: arrange for the contractor to confirm the new gear and crane by then, or move that check, and update the note. (10 minutes)
  - Correct the promise that the foundry's emergency move takes about one minute without power; say several minutes, or post a switchman at each switch, in order, note and message. (10 minutes)
  - Move danger tag 1189 on Wednesday's diagram from the live station transformer to the withdrawn drawer it belongs to. (10 minutes)
  - Change the expected reading at Thursday evening's step B50 from about 75 amps to about 27, since the furnace is off by then. (5 minutes)
- **65 minutes**. The days, switching sequence and protection of tenants are sound. But crews follow these orders line by line, and Thursday's asks for a cable test that cannot be done while the cables are grounded. A few other entries could stall or mislead them.
  - In Thursday's order, add steps to lift the safety grounds, test the five cables and re-ground them, or move the test after grounds come off; correct the sign-off and ground list. (30 minutes)
  - Fix Thursday's first step: arrange for the contractor to confirm the new gear and crane by 05:00, or move that check, and match the note. (10 minutes)
  - Replace the foundry's "about a minute" without power with a realistic several minutes, or station a switchman at each end, in Monday's order, the note and the message. (10 minutes)
  - Move danger tag 1189 on Wednesday's diagram from the live station transformer to the withdrawn drawer PT-M1 it belongs to. (10 minutes)
  - Change the expected reading at Thursday evening's step B50 from about 75 amps to about 27, because the furnace is off by then. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Thursday's order makes the contractor sign that every cable has been insulation-tested while all five are still grounded, which makes that test impossible. It needs steps to lift the grounds, test and re-ground, or the test must come after the grounds are removed. *(does not work)*
2. Thursday's first step, at 05:00, says stop unless the contractor confirms the new gear is tested and the crane is there. The note only arranges for her at 08:00, so the switchmen could be stuck at step one on the only crane day. *(missing)*
3. If Monday's cable repair fails, the foundry is told its move to the other substation means about one minute without power. The two switches are about 630 feet apart with a safety test in between, so several minutes is more realistic unless the switchmen split up. *(fact or figure)*

Slips that would do no harm:

1. Thursday evening's step B50 tells the switchmen to expect about 75 amps. That figure assumes the foundry furnace is melting, but it is off by then, so the reading should be about 27 amps. *(fact or figure)*
2. On Wednesday's diagram, danger tag 1189 is drawn against SST-2, a station transformer that is live and in use. It belongs beside PT-M1, the withdrawn drawer. The order's tables have it right. *(layout or craft)*

The verdict: The switching plan is sound: it moves the cable splice to Monday for the right reason, and its sequences keep every tenant on. Thursday's order needs fixing before use, because it calls for an impossible cable test and a 05:00 check nobody has arranged.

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
| What it does best | It finds a workable day and hot-transfer sequence for every job, catching the hidden overload, interlock, phase-shift and backfeed traps that would drop tenants or hurt someone. | It finds the only workable day order and moves every load without a blink, respecting the cable limit, breaker trip settings, key interlock and 30-degree phase difference. | It finds a sequence that keeps every tenant on, catching the off-normal ring, the key interlock, the 30-degree mismatch and the foundry overload. |
| What holds it back | Thursday's order requires signed insulation tests on cables still grounded, and its 05:00 go/no-go check needs a contractor only arranged for 08:00. | Thursday's order has the contractor sign for cable insulation tests while the cables are still grounded, and its 05:00 first step needs her there before she is booked. | Thursday's order asks for cable insulation tests while the cables are grounded, and its 05:00 first step needs a contractor who is only booked for 08:00. |
| Why this grade | The orders keep every tenant on, isolate and ground each work area properly, and give clear diagrams and fallback plans. Thursday's test and timing slips need correcting at review, but most professionals would miss something more serious. | It avoids the hidden traps that could black out tenants or hurt someone, and gives complete step-by-step orders with clear diagrams. Thursday's test and arrival-time mistakes need fixing, but a quick check before signing would handle them. | The day choices, switching sequence, grounds and fallback plans are sound and go deeper than most operators would manage. Thursday's testing and timing slips need correcting before issue, but they are quick fixes and endanger nobody. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the March loads by weekday for every feeder and transformer. All stated values match: 265 A Tuesday ring 1, 9,320 kVA on T2 Wednesday, 11,710 kVA Thursday, 205 A on 52-21 and 185 A on 52-22.
- Ran my own load flow for each loop step. I got FC-21 118 A (146 A with T2 three taps high), RC-12 89 and 41 A, 52-T 146 A, 52-12 110 and 92 A, RC-56 23 and 40 A, RC-45 75 A. These agree with the orders within 1 to 2 A.
- Checked the choice of days against the foundry melts, line 6931, the crane and OR-26-03. Mon 20, Wed 22 and Thu 23 is the right plan.
- Traced every step of the three orders for supply to each tenant, K1 key order, 30 degree North/South separation, backfeed paths and live parts. No tenant is dropped and no unsafe step was found.
- Cross-checked tag numbers, ground set numbers, step references, order numbers and equipment ratings against the log, tool list and schedules. All are consistent.
- Checked the contingency figures: 201 A, 203 A, 138 A, 174 A, 177 A and 7,256 kVA. All are correct.
- Looked at all three one-lines at full size. Open points, feeds and grounds match the orders. One tag label is misplaced on SO-26-013.
- Compared the hold points in the orders with what the note asks people to arrange. The 05:00 Thursday hold on the crane and tested gear is not arranged.

Inspector 2:

- Rebuilt highest same-weekday demand per transformer from the March file. All feeder, T1, T2 and T3 figures in the orders, note and one-lines agree (e.g. ring 1 on Tuesday 265 A, North on Wednesday 9,320 kVA, 205 A on 52-21).
- Job days checked against furnace melts, the 52-11 pickup, OR-26-03, line 6931, the crane and the one-clearance rule. Mon 20 / Wed 22 / Thu 23 holds up.
- Starting state against the log: 2-1 closed, 3-2 open, next order SO-26-012, next tag 1184. All correct.
- Traced every Part A and Part B step for dropped load, loops left closed, loading, K1 keys, 89-1/CS-1 sequence and backfeed through SST-1, PT-M1, S1 and TX-13. No tenant is dropped in the planned sequence.
- Phase shift through T1/T2, T3, TX-12 and TX-17: South must not be tied hot at 13.8 kV, and the Lockhaven 480 V transfer is in phase. Both are stated correctly.
- Solved the ring 2 loops with my own impedance model. A15 in SO-26-013 (23 A) and A20 in SO-26-014 (40 A) match. B50 in SO-26-014 matches only if the furnace is still melting.
- Ground sets and tags cross-checked between tables and steps. Every on/off step number and tag number agrees.
- Contingency loadings (203 A, 174 A, 201 A, 177 A, 7,256 kVA) recalculated and correct.
- Viewed all three one-lines at full size. Switch states, feeds and grounds match the orders. One tag label is badly placed.
- Note is one page and covers days, reasons, decisions and who arranges what by when.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED. Amps = kVA / 23.9, using the highest March reading for that weekday, added without diversity (manual 4.3). Wednesday: PS-1 65, PS-2 62, PS-3 38, PS-4 65, PS-5 50 (TX-12 31, TX-13 19), PS-6 70, TX-20 40; North total 390 A = 9.3 MVA, inside T2's 10 MVA. Tuesday and Thursday: PS-3 is 138, so ring 1 is 265 and North is 490. Monday: PS-1 64, PS-2 61, PS-3 37, ring 1 162. Friday: ring 1 157. Allow a few amps either way. Pickup on 52-11, 52-12, 52-21 and 52-22 is 240 A each (400:5 x 3.0, or 300:5 x 4.0); 90 % is 216 A.
   - The work **agrees**
2. ORDER NUMBERS. Next numbers are SO-26-012, -013, -014 (010 is void, 011 is used).
   - The work **agrees**
3. WHY THE DATES ARE FORCED. A search of every combination of switch positions found no way to take FC-21 out hot on Tuesday or Thursday, and no way to take T1 out hot on Wednesday while FC-21 is limited to 140 A. Simple proof of the second: Bus 2 must carry all 390 A, and FC-21 at 140 plus 52-22 at 216 is only 356. Monday is the only weekday left before Wednesday. Asking the foundry to move its melt is not open; the email says it cannot.
   - The work **agrees**
4. MONDAY 20 APRIL, FC-21 IN MH-4. Start: 2-1 closed, 3-2 open, 6-1 and 5-3 open. Part A: match T1 and T2 taps and put in manual; check phasing across 3-2; CLOSE 3-2; check load; OPEN 52-21; check 52-11 at about 162 A; OPEN 3-1; return tap changers to auto; rack out, lock and tag 52-21; lock and tag 3-1; test dead and ground at 52-21 cable side (GT-1) and at 3-1 (a G set); identify and spike FC-21; clearance to Amanda Reed. Either 52-21 or 3-1 may be opened first. Part B: crew off, test results in, grounds off and counted; rack in and CLOSE 52-21; phase across 3-1; taps matched and manual; CLOSE 3-1; OPEN 2-1 once Graciela OBrien has released FC-21 (until then leave 3-2 open and 2-1 closed, or keep under 140 A); tap changers to auto. Closing 3-2 makes T1 and T2 share load: FC-21 sees about 119 A with taps matched, about 149 A with the taps as logged. These two are calculated estimates and are not required from the worker. End: E-102 normal. If FC-21 is not back by Tuesday 05:00, all of ring 1 is on 52-11 and the melt would trip it. The worker should give a decision time and a fallback, for example no melt until FC-21 is back.
   - The work **agrees**
5. WEDNESDAY 22 APRIL, T1. Start: E-102 normal. Part A: MTS-1 to SST-2; taps matched and manual; CLOSE 6-1; OPEN 52-12 (52-22 now 185 A); CLOSE 2-1; OPEN 52-M1 (52-21 now 205 A, feeding ring 1 and, backward through 52-11, Bus 1 and TX-20); move key; CLOSE 52-T; OPEN 2-1; then restore ring 2 (CLOSE 52-12, OPEN 6-1) or leave it on 52-22. Either is fine if within limits. Then rack out 52-M1; OPEN CB-SS1 and pull SST-1 fuses; PT-M1 drawer out; OPEN CS-1; OPEN 89-1; lock, tag, call Noah Guzman by 07:30; test dead; ground T1 high side (G-7) and low side (GT-1 on the T1 side of 52-M1, or G-7). Part B: grounds off; utility tag released about 16:00; CLOSE 89-1; CLOSE CS-1; check T1 voltage and phasing against Bus 1 at 52-M1; repeat the ring moves; OPEN 52-T; move key; CLOSE 52-M1; OPEN 2-1; CLOSE 52-12; OPEN 6-1; station service and tap changers back. Alternative: close both 2-1 and 6-1, then open 52-M1; calculated split is 180 A on 52-21 and 210 A on 52-22. Using ring 2 instead, with all of ring 1 moved to 52-21, puts 225 A on 52-22 and breaks the 216 A limit.
   - The work **agrees**
6. THURSDAY 23 APRIL, PS-5. Start: E-102 normal; 52-21 carries 200 A on a melt day, which is allowed. Part A: ST closed with sync lamp, S1 trips; S1 withdrawn, locked, tagged; taps matched and manual; CLOSE 6-1; OPEN 4-2 (PS-5 and PS-6 now both on 52-22, 120 A); fit JS-1 at 6-5 and TX-13 H1B; phase across 6-5; CLOSE 6-5; OPEN 5-5; pull and park TX-13 H1A elbows; OPEN 5-4; OPEN 2-3; OPEN 6-1; tap changers to auto; lock and tag all; test dead; ground RC-45 at 4-2, RC-56 at 6-1, TC-25 at 2-3, TX-12 cable, TX-13 old cable. Six G sets are on hand and five are needed. Opening the PS-5 ways themselves is good practice but they do not count as the clearance. Part B reverses the logic with phasing checks, returns TX-13 to 5-5 before removing the jumper, returns Lockhaven to S1 through ST, and ends E-102 normal with 6-1 and 5-3 open. The order of the Lockhaven, jumper and 2-3 steps may differ if no tenant goes dark.
   - The work **agrees**
7. WHY THE 480 V TIE IS SAFE. Take the 69 kV as zero. North 13.8 kV is at -30 degrees. TX-12 wye-wye adds nothing, so S1 side is -30. South 13.8 kV is at 0. TX-17 delta-wye adds -30, so S2 side is -30. They match. An answer that forbids ST because "North and South are 30 degrees apart" has missed this.
   - The work **agrees**
8. TAP CHANGERS. Three steps at 5/8 % is 1.9 % of 7,967 V, about 150 V, across about 3 ohms of combined transformer impedance, so about 50 A. The wording may be "lock in manual", "block auto" or similar.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pencilled Tuesday is a melt day (D. Brown email, March demand). With FC-21 out, 52-11 would carry 265 A. Its relay picks up at 240 A (400:5 CT x 3.0 A tap, relay sheet) although the cable is good for 290 to 355 A. The relay is the limit, not the cable.
- Moving the splice to the open Friday looks natural but breaks Wednesday. FC-21 is restricted to 140 A even during switching (OR-26-03), and no hot transfer of Bus 1 works within that. Wednesday is fixed by the utility, so the splice goes on Monday, which Amanda Reed can do if told by Thursday 16 April.
- Ring 1 is not as drawn. Log entries for SO-26-004 on 27 February show 2-1 closed and 3-2 left open. OR-26-03 says ring 1 goes back to normal after the repair.
- Interlock K1 stops 52-T closing while both mains are closed. Bus 1 has a radial tenant, TX-20. The professional feeds Bus 1 backward through a ring, opens 52-M1, then closes 52-T. With ring 2 still on Bus 1 the ring feeder would see 320 A, so ring 2 is moved first.
- North is fed by delta-wye transformers and South by a wye-wye transformer, so the 13.8 kV systems are 30 degrees apart. The log note "A-B-C both sides, good" proves rotation only. The 480 V tie at Lockhaven is the exception: the TX-12 and TX-17 connections cancel the shift.
- TX-13 looks like an unavoidable outage. Transformer schedule (loop feed, spare bushings), switchgear schedule (spare way 6-5), tool list (JS-1) and site plan (105 ft) together give a way to keep it on. The jumper then makes the old cable from TX-13 to PS-5 a backfeed, so its H1A elbows must be pulled.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | MH-4 splice is moved from Tuesday 21 to Monday 20 April, for both of the right reasons. | Dates are MH-4 Mon 20, T1 Wed 22, PS-5 Thu 23. Both reasons are given with figures. (a) Tuesday is a foundry melt day: with FC-21 out, all of ring 1 sits on 52-11 at about 265 A, over its 240 A relay pickup (216 A at the 90 % limit). (b) It must be finished before Wednesday, because the T1 job has to push about 165 to 205 A through FC-21, which is held to 140 A until the splice is renewed. |
| c2 | 6 | Monday order starts from the real switch positions and ends with ring 1 back to normal. | Recognizes from log entry of 27 Feb (SO-26-004) that 2-1 is CLOSED and 3-2 is OPEN, the opposite of drawing E-102. Part A closes 3-2 before opening 52-21. Part B ends with 3-2 closed and 2-1 open. |
| c3 | 9 | Wednesday order keeps Bus 1 alive from Bus 2 through a ring before 52-M1 opens, respecting key interlock K1. | A ring is closed first (2-1, or 6-1, or both), then 52-M1 is opened, then its key is used to close 52-T, then the ring is opened. Part B mirrors this: ring closed, 52-T opened, key moved, 52-M1 closed, ring opened. TX-20 (Bluff Street Biologics, radial on Bus 1) never goes dark. Spare key is not used. |
| c4 | 8 | Wednesday order moves ring 2 load off 52-12 first, so no feeder exceeds 216 A when 52-M1 opens. | PS-4 and PS-5 load (115 A) is moved to 52-22, by closing 6-1 and opening 52-12 or 4-1, before 52-M1 opens. Figures shown: 52-21 about 205 A and 52-22 about 185 A, both under 216 A. The same care is taken in Part B. Also full: both rings closed together, with a stated reason that the split (about 180 A and 210 A) stays under 216 A. |
| c5 | 7 | Says the North and South 13.8 kV systems are 30 degrees apart and must not be joined hot. | States that T1 and T2 (delta-wye) and T3 (wye-wye) give a 30 degree shift, so 7-3 and 8-3 stay open in all three orders. Best answers add that the November log check proved only phase rotation, not phase angle. |
| c6 | 8 | Lockhaven load on TX-12 is moved to TX-17 hot through tie ST, with the reason it is safe. | Order closes ST with the sync-check lamp on, then S1 trips or opens, with no interruption. Reason given: TX-12 (wye-wye) and TX-17 (delta-wye) cancel the 30 degree North-South shift, so the two 480 V sides are in phase. Confirms TX-17 carries about 1,220 kVA on a 1,500 kVA unit. |
| c7 | 9 | TX-13 is kept on through temporary jumper JS-1 from spare way 6-5 to its unused H1B bushings. | Uses JS-1 (125 ft, good) for the 105 ft route, from way 6-5 (40E fuse) to the spare loop bushings on TX-13. Jumper is closed in before 5-5 is opened, and removed only after 5-5 is back. PS-5 is put on the same feeder as PS-6 first (6-1 closed, 4-2 opened), so the jumper never ties T1 to T2 through a 40E fuse. |
| c8 | 8 | PS-5 clearance holds all five sources: 4-2, 6-1, 2-3, S1, and the TX-13 H1A elbows. | All five are opened, locked or parked, and tagged: 4-2; 6-1; 2-3 (TC-25 is alive right up to open way 5-3); S1 withdrawn (480 V backfeed through TX-12); elbows at TX-13 H1A pulled and parked (the jumper makes that cable alive back to PS-5). |
| c9 | 6 | T1 clearance uses visible breaks on every side, including station service SST-1, opened in safe order. | 52-M1 withdrawn; CS-1 opened first, then 89-1 (no interrupting rating) locked, tagged and phoned to Noah Guzman before 07:30; MTS-1 moved to SST-2, then CB-SS1 open and locked, or SST-1 fuses out, to stop 208 V backfeed. Closing order is 89-1 and then CS-1, after the utility releases its tag. |
| c10 | 6 | Each Part B checks phasing across an open switch before the first hot tie after the repair. | All three orders have a phasing step with a value (about 0 V across like phases) after conductors were cut or lifted: across 3-1 or 52-21 on Monday, 52-M1 on Wednesday, and 6-1, 5-5 or 5-3 on Thursday. Thursday also checks the jumper across 6-5 before closing it. A rotation check alone is not enough. |
| c11 | 5 | T1 and T2 tap changers are matched and put in manual before they are paralleled, then returned to auto. | Steps appear in all three orders before the first tie between Bus 1 and Bus 2. Best answers note the 2 April readings (T1 at 2R, T2 at 5R) are three steps apart, which would drive roughly 50 A around the loop and could push FC-21 past 140 A on Monday. |
| c12 | 6 | Each order tests dead, then grounds, at named points; Monday also proves which cable in MH-4 is FC-21. | TEST DEAD comes before every GROUND, with set number and place, on each source side: FC-21 at 52-21 and 3-1; T1 high and low sides; all five PS-5 cables. Grounds come off and are counted before energizing. Monday warns that FC-22 and RC-23 stay alive in MH-4 and has FC-21 identified and remotely spiked before cutting. |
| c13 | 5 | The three marked-up one-lines agree with the steps and could be used in the field. | Each shows the system while the crew is working: open devices, live and dead parts told apart, which feeder carries each PS, and every ground. Key states: Mon 52-21 and 3-1 open with 3-2 closed; Wed 52-M1 open with Bus 1 fed as ordered; Thu PS-5 dead with jumper and ST shown. |
| c14 | 5 | Note gives Sharon the real deadlines, including what must be true before Tuesday 05:00. | One page covering: tell Amanda Reed by end of Thu 16 April to come Monday; Graciela OBrien written release of FC-21 Monday evening (test sheet by 18:00); the foundry risk if FC-21 is not back by Tuesday 05:00, with a fallback; a working day of notice to Lockhaven and its electrician, and to Dutton Grinding. |

Fatal mistakes:

- An order has people working on, or grounds applied to, equipment that is still alive from any high-voltage source, for example PS-5 with 2-3 left closed so cable TC-25 is alive.
- Monday order opens 52-21 or 3-1 before closing 3-2 (for example by "closing" 2-1, which is already closed). That blacks out the foundry.
- Any order closes 7-3 or 8-3 with both sides alive. The two systems are 30 degrees apart and this is a near short circuit.
- Wednesday order opens 52-M1 with no other feed to Bus 1, or closes all three of 52-M1, 52-M2 and 52-T by defeating the key interlock.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
