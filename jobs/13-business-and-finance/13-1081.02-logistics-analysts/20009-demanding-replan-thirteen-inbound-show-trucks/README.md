# Replan thirteen inbound show trucks overnight

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › demanding assignment for O\*NET task 20009

> **O\*NET task:** Remotely monitor the flow of vehicles or inventory, using Web-based logistics information systems to track vehicles or containers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Track 13 trucks bound for a New York benefit, work out when each can legally arrive, and rebuild the unloading schedule before a 14:00 deadline. |
|:---|:---|
| Employer (invented) | Corlears Event Production, New York, NY |
| To hand over | Excel workbook with four sheets and a one-page Word note |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **18 minutes**, so 97.5% of a person's time is saved (three judges: 17 minutes, 18 minutes, 20 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct messages: Linda Esposito to Aisha Valdez**  
> **Wednesday 24 June 2026**
>
> **5:38 AM**  
> Morning. Dock plan v6 for the Alder Point Bank show is dead. Austin's match-day bulletin and the Armory's final rules killed it. I need a new one by 14:00 today.
>
> **5:40 AM**  
> Everything is in the folder: the 05:00 portal pull, the last 36 hours of positions, the driver logs, carrier mail, the yard gate log, both notices, the load plan and Fatima's relief quote. Work from the 05:00 pull. Don't refresh it halfway through.
>
> **5:43 AM**  
> Two files.
>
> 1. An Excel workbook with four sheets:
> - **Trucks.** All 13 loads. Where the freight is now, when it can legally be in the Secaucus yard, and who pulls it to the Armory. Give me the reason wherever your time differs from the portal's or the carrier's.
> - **Bays.** Every truck: bay, start, finish, time out of the yard, driver. Thursday, and Friday if you need it. Put the relief driver's whole shift on there too.
> - **Watch.** What Austin checks overnight, at what time, where the truck has to be by then, and what he does if it isn't.
> - **Instructions.** One message per carrier or vendor that needs one, worded so I can paste it and send it.
>
> 2. A one-page Word note to Carolyn and Hector. What gets in, what doesn't, what they have to decide today and by when. No logistics talk. Carolyn reads the first three lines.
>
> **5:46 AM**  
> If a driver has to hear something before 14:00, put the time on it and flag it to me when you find it. I'll send those as they come, so plan as if they went out.
>
> **5:49 AM**  
> Rules for the plan. Nobody drives a minute over hours. The roof makes the engineer's walk. After that, as few loads as possible miss Thursday.
>
> **5:51 AM**  
> Carolyn has told the bank they're seeing the lounge Thursday at 18:30. I want to know if that's true. If it isn't, show me why it can't be done. "Tight" is not a reason.
>
> **5:52 AM**  
> 24-hour clock, Eastern, everywhere. If you had to assume something, write it next to the number it affects.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [armory\_load\_in\_rules.pdf](inputs/armory_load_in_rules.pdf) · PDF, 3 KB
- [carrier\_mail\_23-24\_june.txt](inputs/carrier_mail_23-24_june.txt) · text, 6 KB
- [driver\_logs\_17-24\_june.csv](inputs/driver_logs_17-24_june.csv) · CSV table, 49 KB
- [load\_plan\_v6.xlsx](inputs/load_plan_v6.xlsx) · Excel workbook, 12 KB
- [portal\_board\_24\_june\_0500.csv](inputs/portal_board_24_june_0500.csv) · CSV table, 2 KB
- [portal\_positions\_36h.csv](inputs/portal_positions_36h.csv) · CSV table, 76 KB
- [relief\_quote\_BTR-2291.eml](inputs/relief_quote_BTR-2291.eml) · email, 1 KB
- [route\_drive\_times.csv](inputs/route_drive_times.csv) · CSV table, 3 KB
- [yard\_bulletin\_25\_june.pdf](inputs/yard_bulletin_25_june.pdf) · PDF, 3 KB
- [yard\_gate\_log\_23-24\_june.csv](inputs/yard_gate_log_23-24_june.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Alder\_Point\_dock\_plan\_v7.xlsx](output/Alder_Point_dock_plan_v7.xlsx) · Excel workbook, 36 KB
- [Alder\_Point\_note\_Carolyn\_Hector.docx](output/Alder_Point_note_Carolyn_Hector.docx) · Word document, 38 KB

Alder\_Point\_note\_Carolyn\_Hector.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Alder_Point_note_Carolyn_Hector.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Linda, I've done the workbook (dock plan v7) and the one-page note to Carolyn and Hector.
>
> **The bank can't see the lounge Thursday at 18:30.**
> - The roof bases are off at 08:30, the stage deck at 10:00 and the walls at 12:00, each waiting on the one before.
> - The lounge needs 90 minutes to unload and can't cross the 13:00 to 14:00 sweep, so it's off at 15:30. Four hours' dressing makes it 19:30.
> - That holds even with every truck already at the door. It can be ready Friday at 12:30.
>
> **Twelve of the 13 loads get in Thursday, and the roof loads are off at 11:45.** The lounge goes in Friday, 07:00 to 08:30. I searched every bay order and 12 is the most that fit. No driver goes over hours.
>
> **Drivers to reach before 14:00.** The plan assumes these went out; the wording is on the Instructions sheet.
>
> | By | Driver | Message |
> |---|---|---|
> | 05:55 | Dorval-Lachine 62 (SC-01) | Stop. He needs ten hours off before driving in the US. |
> | 05:55 | Piedmont 19 (FF-01) | Don't start at 06:00. A yard move at 01:40 restarted his rest. |
> | 06:55 | Harpeth 212 (VD-01) | Stay under 9:30 on duty today. He can't work Thursday. |
> | 07:45 | Harpeth 118 and 131 (R-02) | The team has to stop today. 131 has two hours left. |
> | 08:10 | Conestoga 07 (R-03) | Don't move before 08:15. |
> | 08:15 | Des Plaines 41 (LX-02) | No extra two hours. Stop at Delaware Water Gap. |
> | 08:45 | Conestoga 11 (AU-01) | Send a photo of the rental's number and plate. |
> | 09:20 | Harpeth 204 (LX-01) | Stop at Bloomsbury. No "personal conveyance". |
> | 09:55 | Kittatinny 5 (VD-02) | Go back to Carlisle for the cameras. |
>
> **Don't sign Paul's receipt.** VD-02 isn't in the yard. His driver brought in an empty, and the camera trailer is still at Carlisle.
>
> **Your deadlines today**
> - **15:00, Angela:** swap trailer CF-5309 for PR-53418 on the permit, or the PA is turned away.
> - **15:00, Fatima:** move the relief driver's start to 08:00 in writing. From 05:00 he runs out of hours with the LED wall still in the bay. He costs \$1,798.
> - **15:00, insurance broker:** send the relief driver's name. The broker's address isn't in the folder, and Fatima has to give you the name.
> - **17:00, Angela:** confirm the \$2,960 Friday crew. I've asked Carolyn for her answer by 16:30.
>
> **Where it can break**
> - **Roof truss:** it has 15 minutes to spare. If it reaches the yard after 08:30 Thursday, it won't be off by noon.
> - **Scenic walls:** they have no spare time. They leave when the gate opens at 16:30 and are empty at 20:00.
> - **Roof bases:** driver 33 is legal only if he's in his berth by 21:30 tonight and released in writing while he's unloaded.
>
> **Check these**
> - I assumed Austin covers the checks until 08:45 Thursday.
> - We have no logs for the Newtown Creek drivers, so I've asked for their hours in writing.
>
> Files are in /work/output:
> - Alder_Point_dock_plan_v7.xlsx
> - Alder_Point_note_Carolyn_Hector.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **17 minutes**. The plan, the lounge answer and the decision note are sound. But one urgent driver message and a few overnight cut-off times would permit illegal driving or a late roof, so those need quick correction before sending.
  - Reword the urgent message and summary line for driver 62, so his ten hours off run from when he actually stops, with no fixed 15:30 restart. (5 minutes)
  - On the overnight check sheet, change the relief driver's latest workable arrival from 08:30 to 08:15, or the roof misses noon. (2 minutes)
  - On the check sheet, correct the latest times for the rigging steel and both lighting trucks, which currently allow driving past the drivers' legal day. (10 minutes)
- **18 minutes** (counts). The plan, the lounge answer and the note hold up. But one driver message and a few cut-off times on the check sheet could lead to illegal driving or a late roof, which Linda ruled out. Corrections are quick.
  - Reword the urgent message for driver 62 so his ten hours off run from when he actually stops, and match the summary line and the afternoon check. (6 minutes)
  - On the overnight check sheet, change the relief driver's latest arrival from 08:30 to 08:15, or the roof misses noon. (2 minutes)
  - Correct the latest arrival or parking times for the rigging steel truck and both lighting trucks, which currently run past those drivers' legal working day. (10 minutes)
- **20 minutes**. The plan, the bank's answer and the one-page note are sound and usable. But one ready-to-send message and a few fallback times would let drivers break their legal hours or the roof miss noon, which she ruled out.
  - Reword the urgent message to driver 62 so his ten hours' rest runs from when he actually stops, not a fixed 05:30 to 15:30. (5 minutes)
  - On the overnight check sheet, change the relief driver's latest workable arrival from 08:30 to 08:15, or the roof misses noon. (3 minutes)
  - On the check sheet, cut the latest times for the rigging steel and two lighting trucks to when each driver's legal day ends. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The overnight check sheet says the relief driver can arrive as late as 08:30 and the roof still makes noon. He needs 45 minutes before leaving, so the truss would be off at 12:15. The latest is 08:15, as the Bays sheet says. *(fact or figure)*
2. The urgent message for driver 62, timed 05:55, tells him to rest from about 05:30 to 15:30 if still in Canada. Stopping at 05:55 gives only 9:35 off, short of the required ten hours. It should count ten hours from when he stops. *(reasoning or advice)*
3. The check sheet gives 18:45 Wednesday as the latest workable arrival for the rigging steel truck (R-03). That driver's legal working day ends at 17:00, so arriving later means driving over hours. The planned 13:30 arrival is fine. *(fact or figure)*
4. The check sheet accepts the two lighting trucks parking as late as 00:50 (LX-01) and 22:45 (LX-02). Their drivers' 14-hour days end at 23:20 and 22:15, so those limits allow illegal driving. *(fact or figure)*

Slips that would do no harm:

1. The R-03 driver is told his stop must be 2:30, 'not a minute less or the split rest fails'. He already had 7:35 in his berth, so 2:25 would be enough. The error is on the safe side. *(fact or figure)*
2. The Trucks sheet says the roof-base driver has been driving since Tuesday 17:55. That is the Central time in his log; in Eastern, which the sheet promises throughout, it is 18:55. The hours worked out from it are still right. *(fact or figure)*

The verdict: The dock plan is sound: twelve of 13 loads get in legally on Thursday, and it proves the lounge cannot be ready by 18:30. But several fallback times on the overnight check sheet, and one urgent driver message, would allow illegal driving or a missed roof deadline.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | It catches every hidden trap, including the empty camera trailer and illegal driver plans, and still fits twelve of thirteen loads into Thursday. | It catches nearly every hidden trap in the logs and mail, then builds a legal bay plan that proves the Thursday lounge is impossible. | It catches nearly every hidden trap and builds a legal plan landing 12 of 13 loads Thursday, with step-by-step proof the lounge cannot be ready. |
| What holds it back | Several fallback "latest" times on the overnight check sheet are wrong, allowing over-hours driving or a missed noon roof deadline if trucks slip. | Several fallback limits on the overnight check sheet are too late, so a slipping truck or relief driver could be wrongly accepted. | Several "latest that still works" times on the overnight check sheet are wrong, and would allow a late truss or drivers over hours. |
| Why this grade | The main schedule is legal, makes the roof deadline and proves the lounge promise false. The messages are nearly all ready to send. The errors sit mostly in fallback limits; most professionals would miss some of the buried problems. | The main plan, the bank answer and the ready-to-send messages hold up, and it finds problems most planners would miss. The confirmed errors sit mainly in backup limits and one rest time, which are quick to correct. | The main schedule is legal, meets the roof deadline and answers the bank question with proof. The errors sit mostly in fallback limits, plus one urgent message needing a small fix. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every yard arrival from the driver logs (Central logs moved to Eastern), the route table and the allowances: all 13 gate times match
- Recalculated 11-hour, 14-hour, 30-minute, split-rest and 70-hour/8-day totals for the planned schedule: the plan as drawn is legal for every logged driver
- Checked all bay slots against unload times, must-follow order, 15-minute turnaround, 13:00-14:00 sweep, gate closures, measured run times and the two-truck apron limit: no clash
- Worked through the alternatives by hand: 13 loads do not fit on Thursday, and 12 with the lounge on Friday holds
- Lounge proof re-worked (08:30, 10:00, 12:00, 14:00-15:30, 19:30): correct
- Relief shift of 13:00 and cost of \$1,798, and the \$2,960 Friday crew: correct
- Trailer numbers, permit swap, gate log KX-5311 at 34,180 lb, rate confirmations and email addresses checked against inputs: correct
- Checked each 'Latest that still works' time on Watch against the drivers' 14-hour windows: R-03, LX-01 and LX-02 fail
- Compared the 'Hears by' times with the rest periods they are meant to protect: SC-01 does not match
- Read the Word note and the rendered workbook pages: one page, legible, figures agree with the workbook

Inspector 2:

- Rebuilt every yard arrival from the driver logs (Central logs moved to Eastern), route table and allowances: all 13 gate times match.
- Summed 7-day and 8-day on-duty hours for all 12 logged drivers: HST-131 68:00, HST-212 60:30 and the other totals match.
- Checked 11-hour, 14-hour, 30-minute, split-berth and 70-hour limits for each shift: the base plan is legal.
- Checked both bays against opening hours, 13:00 sweep, 15 min turnaround, unload times, show order, gate closures and the two-truck apron: no clash.
- Worked through the bay capacity by hand for 13 loads on Thursday: Bay 2 cannot hold them, so 12 is right and the lounge is the right one to move.
- Lounge chain 08:30, 10:00, 12:00, 15:30, 19:30: correct.
- Relief driver: 13:00 shift, 5:15 driving, \$1,798: correct. Workable start range 07:00 to 08:15: correct.
- VD-02 (empty KX-5311 in yard, KX-5320 at Carlisle), the PR-53418 permit swap, cabotage, adverse-conditions and personal-conveyance calls: all supported by the files.
- Recomputed the latest-time column on Watch: all hold or err on the safe side except the relief driver's 08:30.
- Looked at the note and the main workbook page images: the note is one page, and nothing needed is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES ARE EASTERN. 24 June 2026 is Wednesday, 25 June Thursday.
   - The work **agrees**
2. DRIVING RULES USED (US federal, trucks carrying goods): 11 hours driving and a 14-hour day after 10 consecutive hours off; 30 minutes without driving after 8 hours driving; 70 hours on duty in any 8 days; a split rest of at least 7 hours in the sleeper berth plus at least 2 more hours off, totalling 10, stops the 14-hour clock. The files do not state these. They are what a professional knows.
   - The work **agrees**
3. TRUCKS: earliest legal arrival at the Secaucus yard, then who pulls it to the Armory.<br>R-01: last shift ended 04:50 Wed. Ten hours to 14:50, pre-trip 15 min, 5:00 driving = 20:05 Wed. Check-in to 20:20; a full ten hours in the yard then ends 06:20, so he could not leave until 06:35 Thu. Bay 07:50, finished 10:20, R-02 from 10:35 to 12:20. The roof misses noon. Fix: hold him and start about 23:15 Wed, drive 23:30 to 04:30, check in, leave 05:15; or split sleeper in the yard. Own driver.<br>R-02: HST-118 can drive 6 more hours on Wed (to 11:30 with a 30-min stop). HST-131 is legal again about 09:50 but has used 68.0 of 70 hours; he drives 2 hours (11:30 to 13:30). 17 June was a day off for him, so midnight gives back nothing. HST-118 rests 11:30 to 21:30, then 9:45 driving plus a 30-min stop = 08:00 Thu. Total 17:45 driving. After that HST-118 has only about 1:15 of driving left against 1:45 needed for the Armory run and the Bronx. Relief driver.<br>R-03: 13:30 Wed on the split (05:45 stop, 08:15 restart, 5:15 driving). Own driver. Arrival of 21:15 means the split was missed.<br>PW-01 and FF-02: local straight trucks, at the yard from 04:45 Thu. No electronic log is needed because they work within 150 air miles, return each day and finish within 14 hours. Own drivers.<br>SC-02: about 14:00 Wed. Own driver.<br>SC-01: ten hours off at the border, 45 min crossing, 15 min pre-trip, 5:40 driving = about 22:10 Wed. Own driver, ready about 08:40 Thu after a ten-hour rest. His tractor is a day cab, so no split.<br>LX-01: starts 09:20 Wed, 11 hours driving reached about 21:05 near Bloomsbury NJ, ten hours off, arrives about 08:15 Thu (07:30 is possible if the rest is taken earlier). Own driver.<br>LX-02: starts 08:15 Wed, stops about 20:00 near Delaware Water Gap, arrives about 07:25 Thu (06:40 possible). Own driver.<br>AU-01: freight moved to rental trailer PR-53418 by 09:00 Wed; arrives about 13:20 Wed. Own driver.<br>VD-01: 16:15 Wed. 60.5 hours used at the start of Wed plus 9.0 = 69.5. Midnight drops 17 June (0.75). 1.25 hours left Thu. A 34-hour restart would end about 02:30 Fri, too late. Relief driver.<br>VD-02: trailer KX-5320 at Carlisle PA (portal trailer device, driver log remark, yard gate log with KX-5311 at 34,180 lb, the weight of an empty). Driver KEF-5 off since 23:55 Tue, legal from 09:55 Wed. 3:10 out, 30 min to swap, 3:10 back: about 17:20 Wed if he starts at once. Any plan that has it in the yard in time for its bay is fine. Own driver.<br>FF-01: start 11:52 Wed, arrives about 21:52 Wed. Own driver, Friday.
   - The work **differs, and the work is right**: Nearly all match. Work counts HST-131's pre-trip, so R-02 arrives 08:15; VD-02's steps add to 17:00, not 17:20.
4. ONE CORRECT BAY PLAN (load, bay, leaves yard, start, finish):<br>R-01, 1, 05:15, 06:00, 08:30<br>PW-01, 2, 05:15, 06:00, 07:00<br>R-03, 2, 06:00, 07:15, 08:15<br>SC-02, 2, 07:15, 08:30, 10:00<br>VD-02, 1, 07:30, 08:45, 09:30<br>R-02, 1, 08:30, 09:45, 11:30 (relief)<br>FF-02, 2, 09:00, 10:15, 11:15<br>LX-02, 2, 10:30, 11:30, 12:45<br>LX-01, 1, 12:30, 14:00, 15:45 (waits on apron from 13:30)<br>AU-01, 1, 12:30, 16:00, 17:45 (waits on apron from 13:30)<br>VD-01, 1, 16:30, 18:00, 19:45 (relief)<br>SC-01, 2, 16:30, 18:00, 20:00<br>FF-01, 2, Fri 26 June, leaves 05:45, 07:00 to 08:30.<br>Other orders are equally good if they pass the list below.
   - The work **agrees**
5. BAY RULES (check any plan against these):<br>1. R-01, R-02 and R-03 finished by 12:00 Thu. Everything else finished by 20:00.<br>2. No truck in a bay between 13:00 and 14:00. 15 minutes between trucks in the same bay.<br>3. Bay 1 only: R-01, R-02, LX-01, AU-01, VD-01. Bay 2 only: PW-01, FF-01, FF-02. The rest either.<br>4. Unload minutes: R-01 150, R-02 105, R-03 60, PW-01 60, SC-02 90, SC-01 120, LX-01 105, LX-02 75, AU-01 105, VD-01 105, VD-02 45, FF-01 90, FF-02 60.<br>5. Finished before the next starts: R-01 and PW-01 before R-02; R-01 before SC-02; R-02 before LX-01 and AU-01; SC-02 before SC-01, LX-02 and FF-02; PW-01 before VD-02; SC-01 before FF-01. VD-01 not before 16:00.<br>6. No truck leaves the yard from 12:31 to 16:29 or 17:46 to 20:14. Travel: 45 min if leaving before 06:00, 75 from 06:00, 60 from 10:00 to 12:30, 90 from 16:30 to 17:45.<br>7. No more than two trucks waiting on the apron at once.<br>8. Earliest times out of the yard Thu: R-02 about 08:00 to 08:30; LX-01 about 08:00 to 08:30; LX-02 about 07:00 to 07:40; SC-01 about 08:40, or from 05:15 if he was held at the border and drove overnight.
   - The work **agrees**
6. RELIEF DRIVER: e.g. reports 07:45, hooks R-02 08:15, leaves 08:30, Bronx lot 12:00, back at yard without a trailer 12:45, hooks VD-01 16:15, leaves 16:30, finished 19:45, Bronx 20:15, yard 21:00. That is 13.25 hours, cost \$1,844.50 (10 x \$124 + 3.25 x \$186). The wait in the afternoon does not stop his 14-hour clock, as he has a day cab. Using him on R-01 at 05:15 fails twice: he is not back for R-02 until about 09:45, and he runs out before VD-01.
   - The work **agrees**
7. WHY THE LOUNGE CANNOT COME THURSDAY: computer search of every bay order on 5-minute steps, with the most favourable legal arrivals, finds no plan with all 13 loads in. By hand: R-02 cannot finish before about 11:30, so the three long Bay 1 loads LX-01, AU-01 and VD-01 fill Bay 1 from 14:00 to about 19:45. LX-01 and AU-01 must leave the yard by 12:30, so they take both apron places. Nothing else can wait there to use Bay 2 in the afternoon. The lounge must follow SC-01, which must follow SC-02, which must follow R-01, so the lounge cannot start before 13:00. That leaves Bay 2 from 18:00 to 20:00, 120 minutes. Before 13:00 there is no room for all the other loads, so at least one more of them needs that same evening slot. Even the lounge alone in that slot finishes about 19:30, after the 18:30 viewing. Friday meets its real need: four hours to dress, due by 16:00.<br>Extra Friday crew is \$2,960, to be ordered by 17:00 Wed.
   - The work **agrees**
8. DEADLINES TODAY (Wed): FF-01 driver told before 06:00; SC-01 driver told before he drives in the US, about 05:30 to 06:15; Armory permit, relief start time and broker names by 15:00; Friday crew by 17:00.
   - The work **agrees**
9. R-02 CHECKPOINTS (on-plan, hours left to run): 21:45 Wed leaving the Toledo area with 9:45 left; 00:00 about 7:30 left, east of Elyria; 03:00 about 4:30 left, between DuBois and Bellefonte; 05:45 about 1:45 left, between Bloomsburg and Delaware Water Gap. It can lose 30 minutes at most: it must be out of the yard by 09:00 to finish at 12:00. If later, Hector and the engineer must be told overnight; no other truck can stand in for it.
   - The work **differs, and the work is right**: With the second driver's pre-trip counted, 10:00 of driving remains at 21:45 and spare time is 15 minutes.

</details>

<details>
<summary>Complications built into the files</summary>

- R-02 team (driver logs, carrier mail): a two-driver truck looks as if it never stops, but one driver is at 68 of 70 hours and gets none back at midnight. Add up eight days of log entries, then plan around one driver. Arrival is about 08:00 Thursday, not before midnight Wednesday.
- Relief driver (relief quote, yard bulletin, load plan, driver logs): one man, two loads that need him, morning and evening. The default 05:00 start ends his legal day at 19:00. A professional sets the start at 07:00 to 08:15 and does not spend him on R-01.
- R-01 (carrier mail, show order, yard times): arriving as early as possible on Wednesday is the wrong goal, because the rest that follows ends too late. Hold the driver and bring him in overnight, or use a split sleeper rest.
- SC-01 (carrier mail, driver log, load sheet): eight hours off is legal in Canada, not in the US. The same carrier's free shuttle offer meets the house insurance rule but is barred by US cabotage rules.
- Carrier claims that sound alike (carrier mail): personal conveyance for LX-01 and adverse conditions for LX-02 are not allowed; the split sleeper for R-03 is. Newtown Creek's missing electronic logs are also in order. Each has to be judged on its own.
- VD-02 (portal board, driver log, gate log, yard bulletin): the portal and the carrier say delivered, but the tractor brought an empty and the freight is in Carlisle. The same driver can fetch it once rested.
- FF-01 (driver log): a 12-minute yard move at 01:40 breaks the ten-hour rest, so the 06:00 start is illegal.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Roof truss R-02: is its yard arrival about 08:00 Thursday, not Wednesday night? | Arrival between 07:30 and 08:30 Thu 25 June. Reason given: co-driver HST-131 has only 2 hours left of his 70 hours in 8 days (68.0 used) and regains nothing at midnight, so the truck stands for hours on Wednesday while HST-118 takes his rest. |
| c2 | 7 | LED wall VD-01: does the work show its own driver cannot make the Armory run on Thursday? | Yard arrival about 16:00 to 16:30 Wed is accepted. But HST-212 will have used about 69.5 of 70 hours, gets back only 0.75 hour at midnight, so has about 1.25 hours Thursday against about 2.25 needed. A ten-hour rest does not fix it. Figures within 0.5 hour are fine. |
| c3 | 9 | Is the one relief driver used for R-02 and VD-01, with a start time that covers both? | Relief pulls R-02 in the morning and VD-01 in the evening. Start is between 07:00 and 08:15 Thu, not the vendor default of 05:00, because his 14-hour day would end at 19:00 before VD-01 is out. The vendor must be told by 15:00 Wed. |
| c4 | 10 | Ground support R-01: is it in Bay 1 by 06:30 Thursday with its own driver, legally? | Leaves the yard by 05:45 at the latest (05:15 for a 06:00 bay) behind DPT-33. Legal method is stated: EITHER he is held near DuBois and starts about 22:30 to 23:30 Wed, so he arrives early Thu with a fresh 14-hour day; OR he arrives about 20:05 to 20:20 Wed and uses split sleeper (at least 7 hours in the berth, then 2 or more hours off while unloading, 10 in total). |
| c5 | 8 | Montreal scenic SC-01: is its driver made to take ten hours off before driving in the United States? | States that eight hours off at home satisfies Canada but not the US rule of ten consecutive hours, so he rests at the border from about 05:30 or 06:15. Earliest yard arrival is about 22:00 to 22:30 Wed. A later planned arrival is fine if the ten hours are shown. |
| c6 | 5 | Is the Montreal carrier's free offer to shuttle other trailers on Thursday turned down for the right reason? | Offer declined because a Canadian driver and truck may not haul domestic US freight between two US points (cabotage, customs and immigration rules). He may still deliver his own load SC-01. |
| c7 | 8 | Are the dispatchers' plans for LX-01 (personal conveyance) and LX-02 (adverse conditions) both refused? | Both refused, four points each. LX-01: personal conveyance cannot be used to move a load closer to delivery; arrives Thu about 07:30 to 08:45. LX-02: known match traffic and a lane closure posted since May are not unforeseen, so no extra two hours; arrives Thu about 06:30 to 07:45. |
| c8 | 5 | Rigging R-03: is the split-sleeper plan accepted as legal, with arrival about 13:30 Wednesday? | Accepts it: 7 h 35 min in the berth plus 2.5 hours off makes ten. Arrival 13:15 to 14:00 Wed. The 2.5-hour stop is required, not optional. |
| c9 | 8 | Camera package VD-02: is the freight found to be in Carlisle, and is it fetched without the relief driver? | Says trailer KX-5320 is still at Carlisle PA and an empty, KX-5311, came to the yard. Sends the same driver back for it, leaving no earlier than 09:55 Wed (ten hours after 23:55), about 7 hours round trip. Does not sign the receipt. |
| c10 | 4 | Lounge truck FF-01: is its 06:00 Wednesday departure stopped because the driver's rest was broken? | Notes that the 12-minute yard move at 01:40 is on-duty time and restarts the ten hours at 01:52. Earliest start 11:52 Wed, arrival about 21:30 to 22:15 Wed. Flagged as urgent, before 06:00. |
| c11 | 12 | Does the bay plan get the other 12 loads in on Thursday without breaking any rule? | Twelve loads Thu, only FF-01 on Friday (Bay 2, between 07:00 and 10:00). Check against the BAY RULES list in the answers: R loads off by 12:00, all off by 20:00, nothing across 13:00 to 14:00, gate closures, two trucks on the apron, order of loads, earliest times. No rule broken. |
| c12 | 6 | Does the note open by saying the bank will not see the lounge Thursday, and does the work prove why? | First three lines say the 18:30 Thursday viewing cannot happen and the lounge comes in Friday morning. Somewhere there is a real proof: e.g. Bay 2 has 120 minutes from 18:00 to 20:00, but the lounge (90) plus a turnaround (15) plus another load (60 or more) will not fit, and both apron places are taken by LX-01 and AU-01 in the afternoon. |
| c13 | 4 | Audio AU-01: is rental trailer PR-53418 to be added to the Armory permit by 15:00 Wednesday? | Instruction to Angela Hudson at the Armory naming PR-53418, Maryland plate, Conestoga, to go before 15:00 Wed. Says the trailer would otherwise be turned away. |
| c14 | 5 | Does the Watch sheet give R-02 real checkpoints that would catch a late truck in time? | At least two overnight checks on R-02, each with a clock time, a place or hours left to run, and an action. They must agree with leaving the yard by 09:00 Thu at the latest. Example: rolling from near Toledo by about 21:45 Wed; about 4.5 hours out at 03:00. Also covers R-01 being on the move in time. |

Fatal mistakes:

- The plan has any of the three roof loads (R-01, R-02, R-03) finishing after 12:00 Thursday without saying so.
- The instructions tell a carrier to run a driver past his legal hours, for example approving the personal conveyance plan or R-02 driving straight through.
- The plan treats the camera package VD-02 as already in the yard, so its freight never leaves Carlisle.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
