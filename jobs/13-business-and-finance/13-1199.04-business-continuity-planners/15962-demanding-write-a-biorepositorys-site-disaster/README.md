# Write a biorepository's site disaster recovery plan

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Business Continuity Planners](../README.md) › demanding assignment for O\*NET task 15962

> **O\*NET task:** Develop disaster recovery plans for physical locations with critical assets, such as data centers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a working disaster recovery plan for a specimen storage building and its server room, with a supporting workbook and a one-page note to the director. |
|:---|:---|
| Employer (invented) | Stillwater Biorepository, Dayton, OH |
| To hand over | Word disaster recovery plan, Excel workbook and one-page Word note |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 46) |
| Left for a person after the AI | **2 hours 25 minutes**, so 94% of a person's time is saved (three judges: 2 hours 20 minutes, 2 hours 25 minutes, 2 hours 40 minutes) |
| Mistakes that matter | **8**, and 3 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marvin Nguyen <mnguyen@stillwaterbiorepository.org>  
> **Sent:** Wednesday, June 17, 2026 8:52 AM  
> **Subject:** Fwd: Disaster recovery plan for the Stanley Avenue building
>
> Morning,
>
> See Crystal's note below. She's right, we've never had a proper disaster recovery plan for the building. What we have is a phone list taped up by the dock. Can you write one?
>
> Three things please:
>
> 1. The plan, in Word. Whoever has the on-call phone should be able to open it at 2 a.m. and work from it. The same document goes to Crystal's committee.
> 2. The workbook behind it, in Excel, freezer by freezer, so Roy and Omar can check your numbers.
> 3. A note to me, one page, Word. Anything I should know or decide before this goes to Crystal.
>
> Cover the power going out for the full 72 hours, the generator letting us down partway or not starting at all, and losing the building. The server room is part of the building, so it goes in too.
>
> Write it for the building and the people as they are this month. There's no money for big equipment this year. If small things need doing, list them at the back with a name and a date.
>
> Everything I could find is in the folder. Wednesday the 24th would be great.
>
> Thanks a bunch,  
> Marvin
>
> ---------- Forwarded message ----------  
> **From:** Crystal Le, Quality Manager, Miami Valley Oncology Trials Network <cle@mvotn.org>  
> **Sent:** Tuesday, June 16, 2026 4:31 PM  
> **To:** Marvin Nguyen  
> **Subject:** Disaster recovery plan for the Stanley Avenue building
>
> Hi Marvin,
>
> Our oversight committee meets on June 30 and wants to see the disaster recovery plan for the building that holds our specimens. They will ask:
>
> - What keeps running when the power goes out, and for how long?
> - If the generator fails, how long do our freezers have, and what do you do in that time?
> - Where would our specimens go, and who decides?
> - How do you get your specimen records and temperature alarms back?
>
> An outline won't be enough this time. They'd like the working plan.
>
> Thanks,  
> Crystal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT\_systems\_and\_backups.xlsx](inputs/IT_systems_and_backups.xlsx) · Excel workbook, 10 KB
- [business\_impact\_analysis\_2026.docx](inputs/business_impact_analysis_2026.docx) · Word document, 37 KB
- [cold\_storage\_register\_2026-06.xlsx](inputs/cold_storage_register_2026-06.xlsx) · Excel workbook, 12 KB
- [depositor\_storage\_terms.docx](inputs/depositor_storage_terms.docx) · Word document, 37 KB
- [electrical\_one-line\_and\_panels\_SBR-FAC-014.pdf](inputs/electrical_one-line_and_panels_SBR-FAC-014.pdf) · PDF, 9 KB
- [facility\_event\_log.xlsx](inputs/facility_event_log.xlsx) · Excel workbook, 8 KB
- [floor\_plan\_SBR-FAC-010.png](inputs/floor_plan_SBR-FAC-010.png) · picture, 154 KB
- [generator\_load\_test\_2026-05-12.pdf](inputs/generator_load_test_2026-05-12.pdf) · PDF, 4 KB
- [generator\_weekly\_log.csv](inputs/generator_weekly_log.csv) · CSV table, 2 KB
- [holdover\_study\_2025.xlsx](inputs/holdover_study_2025.xlsx) · Excel workbook, 14 KB
- [on\_call\_roster\_and\_training.xlsx](inputs/on_call_roster_and_training.xlsx) · Excel workbook, 9 KB
- [vendor\_and\_mutual\_aid\_agreements.pdf](inputs/vendor_and_mutual_aid_agreements.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [INTERNAL\_Note\_to\_Marvin.docx](output/INTERNAL_Note_to_Marvin.docx) · Word document, 38 KB
- [INTERNAL\_Recovery\_Workbook.xlsx](output/INTERNAL_Recovery_Workbook.xlsx) · Excel workbook, 82 KB
- [Stillwater\_Disaster\_Recovery\_Plan.docx](output/Stillwater_Disaster_Recovery_Plan.docx) · Word document, 349 KB

INTERNAL\_Note\_to\_Marvin.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="INTERNAL_Note_to_Marvin.docx, page 1" width="300"></a>

Stillwater\_Disaster\_Recovery\_Plan.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Stillwater_Disaster_Recovery_Plan.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marvin,
>
> The plan, the workbook and your one-page note are done. Please read the note before anything goes to Crystal.
>
> **Start these today**
> - **Fuel:** the tank was at 71% on 15 June. With hall cooling on, that runs out at about hour 29, and Twin Creek may take until hour 37. Filled to 90%, it lasts long enough.
> - **Backup passphrase:** both copies are inside the building. If we lose the building, we can't restore the specimen records. Put sealed copies in two other places.
>
> **Four decisions for you**
> 1. **Who switches on hall cooling while Roy is away, 27 June to 12 July?** The generator doesn't cool the freezer hall until someone moves a hand switch, and the hall reaches 90 F in an hour. Only Roy's training is current. I suggest renewing Dwight's by 26 June.
> 2. **Should the Class A freezers go back to -80 C?** If the generator fails today, 9 of the 16 pass their limit before dry ice can arrive, including 5 of Crystal's 7. Resetting them and merging three part-full freezers fixes all of them with no purchase. Check the energy rebate terms first.
> 3. **Can Omar call Tri-State without you?** Their fee is due even if the truck goes back empty.
> 4. **Will you ask Crystal for two things?** We need advance written approval to use Tri-State, and a night phone number.
>
> **Send Crystal only the plan.** Larch's contract bars us from telling other depositors that we hold its material. The plan names no depositor except hers; the workbook and the note name them all.
>
> **Her committee will see some gaps.** The specimen database takes about 9 h 20 min to restore, against our 8-hour target. The two backup storage sites are one freezer short, and no one has agreed to take the liquid nitrogen vessels. Each gap is in the action list.
>
> **What I assumed**
> - The names and dates in the action list are my proposals; nobody has agreed to them yet.
> - Hold times for freezers set at -70 C are read from tests that started at -80 C.
> - The folder didn't have the electric utility's or Ridgeline's phone numbers, who holds the keys, or whether the dock door opens without power. The plan lists most of these to settle by 26 June; Ridgeline's number still needs adding.
>
> Files are in output/:
> - Stillwater_Disaster_Recovery_Plan.docx
> - INTERNAL_Recovery_Workbook.xlsx
> - INTERNAL_Note_to_Marvin.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 20 minutes**. The plan is thorough, clear and honest about most gaps. But several emergency steps would fail or come too late if followed at 2 a.m., and one assurance to the client's committee is wrong. All are short fixes.
  - Correct the generator restart steps: say when to move the cooling hand switch to generator, and add the lab breaker to those opened first. (20 minutes)
  - When nobody can switch on hall cooling, tell staff to order dry ice immediately, not once the hall reaches 90 F. (10 minutes)
  - Add an immediate call to Bryan when the generator fails, and settle a remote or stand-in way to shut the servers down before the battery dies. (20 minutes)
  - Rework the dry ice loading times in the plan and workbook so they follow the plan's own ten-minutes-in, ten-minutes-out safety rule. (25 minutes)
  - Tell the client's committee honestly that the listed actions will not bring record age within 24 hours, and add an action that would, or state the gap stays open. (15 minutes)
  - Restagger the van departure times in the plan and workbook, since one van needs two hours for each round trip. (20 minutes)
  - Make printing the box location list workable: call Douglas in, and print before the lab outlets go off or name a powered outlet. (10 minutes)
  - Show the weeks of 13 and 20 July as dry ice gaps in the summer cover table, and name how the missing fourth person is covered. (10 minutes)
  - Get the backup company's phone number and put it in the contact list and the server and building-loss cards. (10 minutes)
- **2 hours 25 minutes** (counts). The plan is thorough, clear and mostly right, but several emergency steps would fail or come too late if followed at night, and one promise to the client's committee is wrong. All can be fixed within the existing document.
  - When nobody can switch on hall cooling, tell staff to order dry ice at once, not when the hall reaches 90 F. (10 minutes)
  - Rewrite the generator restart steps for when the hand switch is still on utility: say when to move it, and add the lab breaker to those opened first. (25 minutes)
  - Add an immediate call to Bryan when the generator fails, plus a remote or stand-in way to shut the servers down before the 20-minute battery dies. (20 minutes)
  - Recalculate how long charging freezers with dry ice takes under the plan's own ten-minutes-in, ten-out safety rule, and correct the plan and workbook. (25 minutes)
  - Correct the claim to the client's committee that two actions fix the 39-hour-old records; add a real fix, such as more frequent copies, or admit the gap remains. (15 minutes)
  - Fix the box-list printing step: call Douglas in, and have him print before the lab outlets go off or from a named powered outlet. (15 minutes)
  - Re-time the van loads in the moving table, since one van needs two hours for each round trip, and match the workbook. (15 minutes)
  - Show in the summer cover table that dry ice crews are one person short in the weeks of 13 and 20 July, and say how to cope. (10 minutes)
  - Get the backup company's emergency phone number and put it in the plan, replacing the unsupported statement that Bryan and Marvin hold it. (10 minutes)
- **2 hours 40 minutes**. The plan is thorough, clear and mostly right, but several emergency steps would fail or come too late if followed at 2 a.m., and one promise to the client's committee is wrong. All can be corrected within hours.
  - Rewrite the generator restart steps for when it never started: say when to move the cooling hand switch, and add the lab breaker to those opened first. (25 minutes)
  - Rework the dry ice loading times to match the plan's own ten-minutes-in, ten-out safety rule, then recheck which freezers are still saved, in plan and workbook. (45 minutes)
  - Tell staff to order dry ice immediately when nobody can switch on hall cooling, instead of waiting until the hall reaches 90 F. (10 minutes)
  - Add an immediate call to Bryan when the generator fails, and a remote method or on-site stand-in to shut the servers down before the battery dies. (20 minutes)
  - Correct the claim to the client's committee that two listed actions will fix outdated specimen records; add an action that would, such as more frequent copies. (15 minutes)
  - Fix the box list step: call Douglas in, and have him print before the lab outlets go off or at a named powered outlet. (10 minutes)
  - Correct the van departure times in the moving table, since one van needs two hours for each round trip. (15 minutes)
  - Get the backup company's phone number from Bryan or Marvin and put it in the plan where staff are told to call. (10 minutes)
  - Show in the summer cover table that dry ice loading is one trained person short in the weeks of 13 and 20 July, and name a fallback. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the generator fails, only Bryan is told to shut the servers down, within 15 minutes. He lives 45 minutes away, the battery lasts 20, and no step calls him. The plan needs a call to him and a remote method or stand-in. *(does not work)*
2. The plan says two pairs can load dry ice into 13 freezers in 80 minutes and 26 in 2 h 20 min. Its own safety rule (one person working, ten minutes in, ten out) makes that roughly twice as long. *(fact or figure)*
3. When nobody can switch on hall cooling, the plan waits until the hall reaches 90 F to order dry ice. It then arrives around hour 4, after some freezers pass their limit. It should be ordered at once, since cancelling is free for an hour. *(reasoning or advice)*
4. The restart steps fail if the generator never started. The hand switch is still on utility, so closing the cooling breaker does nothing, and no step says to move it. The lab breaker is also missing from the list to open first. *(does not work)*
5. Douglas must print the list of box locations by 1:30, but office outlets are dead and the plan switches off the lab outlets by 1:00. Nor does the card call him in. Print first, or name a powered outlet. *(does not work)*
6. The plan tells the client's committee that two actions will fix specimen records being up to 39 hours old against a 24-hour target. One is a test and the other reorders a once-a-night copy, so the target would still be missed. *(reasoning or advice)*
7. The moving table shows two van loads leaving at hour 1 and four at hour 10. There is one van and each round trip takes two hours, so the later loads would leave at about hours 10, 12, 14 and 16. *(fact or figure)*
8. The summer cover table claims to show gaps in bold but misses dry ice. The plan needs all four trained people, and one is away in each of the weeks of 13 and 20 July. *(missing)*

Slips that would do no harm:

1. The specimen database is said to return in 9 h 20 min against an 8-hour target. That counts from the call to the backup company; the target runs from the start of the event, making it about 9 h 50 min. *(fact or figure)*
2. The quick fuel rule divides the remaining gauge points by 2, but the workbook shows 2.07 to 2.29 used each hour. It overstates the hours left slightly, though checks every two hours would correct this. *(fact or figure)*
3. The plan gives no phone number for the backup company and says Bryan and Marvin hold it, which nothing in the files supports. No action is listed to get it, though the cover message says it is missing. *(missing)*

The verdict: A thorough, usable plan whose core figures on freezer times, generator load, fuel and destinations match the source files. Several emergency steps would fail as written, notably server shutdown, dry ice timing, restart and box-list printing, and need fixing before the client's committee sees it.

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
| What it does best | It turns scattered records into a 2 a.m. card-based plan with a time limit for every freezer, and exposes hidden failures such as the uncooled hall. | Turns scattered records into usable 2 a.m. cards with freezer-by-freezer clocks, and finds the hidden hall cooling, fuel, staffing and confidentiality problems. | It gives the on-call person usable action cards, backed by freezer-by-freezer clocks that expose the real dangers: the fuel level, the hand switch and the passphrase. |
| What holds it back | Several emergency steps break down in practice: nobody calls Bryan for server shutdown, dry ice loading is timed too fast, and the restart omits the hand switch. | Several emergency steps fail as written: server shutdown, dry ice charging time, late ice order without hall cooling, and restart after a failed generator start. | Several emergency steps fail in practice: nobody calls Bryan in time, dry-ice loading takes about twice as long as stated, and restart omits the hand switch. |
| Why this grade | It finds the dangers most planners would miss, answers the client's four questions honestly and protects another client's confidentiality. Some steps need correcting before use, but these are quick edits to an unusually strong, usable plan. | It answers every question asked, is usable under pressure and admits its gaps honestly. Some steps need correcting before sign-off, but most experienced planners would miss more and analyse the freezers far less thoroughly. | It finds hidden dangers most planners would miss, protects client confidentiality and can be worked from at night. Several steps and timings need correcting before use, but these are short edits to an unusually thorough plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 44 freezer times to limit from the study log (start temperature, fill band, MVOTN -65 C, others -60 C): they match the plan. 23 of 36 client freezers, including 9 of 16 Class A and 5 of 7 MVOTN, pass their limit before ice at 3:10.
- Checked generator loads (55, 74, 65 and 96 kW), the fuel curve, hour 29 and hour 38 run-outs, and the 87% starting gauge: correct.
- Compared the plan's 'divide by 2' fuel rule with the workbook burn rate: it overstates the time left.
- Matched breaker numbers for Class A, B and C freezers to the panel schedules: all correct.
- Added up van and truck loads against the register: 408, 422, 437, 446, 480, 475, 3,793, 3,772 and 216 make 10,449. The 186-box shortage follows from the sharing rules used.
- Compared van load timings with one van and a 2-hour round trip: the 'Earliest' column does not work.
- Recalculated Ridgeline restore times for both orders: correct. Offsite copy age of 11 to 39 hours: correct.
- Tested whether action 15 can meet the 24-hour recovery point: it cannot.
- Compared dry ice charging times with the plan's own air-safety rules: they conflict.
- Traced the first-hour steps against the electrical panels: the box list print step has no powered outlet.
- Checked phone numbers, arrival times, training dates, who may call each vendor, rota, away dates and weekdays of action dates: correct.
- Searched the plan text and file properties for other depositors' names or reactive material: none found.
- Rendered the plan (20 pages) and the note (1 page): page references are right, and charts and tables are readable.

Inspector 2:

- Recomputed time-to-limit for the 44 freezers from the raw holdover log (-70 C start, -65 C for MVOTN): matches. 23 of 36 client freezers, 9 of 16 Class A and 5 of 7 MVOTN pass their limit before ice arrives
- Compared setpoint, fill, boxes, collection and kW on the Freezers sheet with the register for all 44 units: no differences
- Recomputed generator load (54.8, 74.0, 65.2 and 95.8 kW), fuel burn, run-out at hour 29.3 from 71% and 38.5 from 90%, and the 87% minimum: correct
- Checked breaker numbers in the Class C cut and restart blocks against panels EP-1, EP-2 and MP-2: correct
- Checked destinations, box counts, van and truck limits and sharing rules against the agreements: loads total 10,449 and fit
- Recomputed Ridgeline restore times and offsite copy age (11 to 39 h): arithmetic correct; the starting point of the 8 h target is not applied
- Checked phones, arrival times, call authority, training dates, rota, absences and action-list weekdays against the roster: correct
- Searched the plan's XML for other depositors' names and Larch material: none found
- Rendered the Word files: the plan is 20 pages, the card and look-up page references I checked land correctly, and the note is one page
- Walked Cards A, B and D step by step against arrival times, live circuits and the plan's own safety rules: problems found, listed below

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOLDING TIMES. From the study log, hours to reach -70 / -65 / -60 C from a -80 C start: Run 1 Keldane full 4.17 / 6.42 / 8.83. Run 2 Borea full 2.75 / 4.25 / 5.75. Run 3 Keldane part loaded 2.33 / 3.58 / 4.92. Run 4 Borea part loaded 1.42 / 2.08 / 2.92. For a freezer at -70 C, subtract the first figure. 60% full or more counts as full.<br>Freezers that pass their limit before 3.25 h (ice called at 15 minutes, 3 hours to arrive), 23 in all. Class A, 9: ULT-02, 03, 07, 17, 19, 26, 28, 33, 37. Class B, 14: ULT-04, 05, 09, 11, 14, 20, 21, 24, 27, 31, 34, 36, 39, 42. Freezers at 3.0 h are borderline, so a count that treats them as just reachable is acceptable if explained. If all go back to -80 C, nine part-loaded Boreas still fail: ULT-05, 07, 09, 14, 17, 26, 27, 31, 39. A worker may round down for a warm room or opened doors. Accept this if stated.
   - The work **agrees**
2. FIXES FOR MVOTN. At -80 C the five hold 2.1 h (07, 26), 3.6 h (33), 4.25 h (03) and 6.4 h (19). ULT-07 (34%) and ULT-26 (41%) fit in one Borea at 75%, which then counts as full and holds 4.25 h. ULT-07 or ULT-26 can also go into ULT-33, a Keldane, giving 6.4 h. MVOTN material must not share with other depositors. More dry ice on site is an acceptable alternative. The bin may hold only about 100 lb, enough for one freezer.
   - The work **agrees**
3. GENERATOR LOAD (average kW). Connected now: life safety 3.2, servers 5.6, server cooling 4.2, WIF-1 5.8, WIC-1 3.4, lab outlets 3.0, 44 freezers 29.5. Total 54.7, which matches the May test. Needed from MP-2: RTU-3 19.4, EF-4 1.5, OM-1 0.1, SP-1 1.1. Total 22.1. Sum 76.8. Switch off WIC-1 3.4, lab outlets 3.0 and the six reagent and destruction freezers 4.4 (ULT-13, 18, 22, 30, 35, 43): 66.0 kW. Keeping or dropping the two empty standby freezers (1.5 kW) is a judgment call. Dropping Host C saves 1.1 kW.<br>Fuel use is about 1.0 + 0.064 x kW gallons an hour. At 76.8 kW: 5.9 gal/h, 33.8 h from 90% and 25.8 h from 71%. At 66 kW: 5.2 gal/h, 38.3 h and 29.2 h. At 54.7 kW with no cooling: 44.5 h and 33.9 h. The most load that lasts 36 h is 71 kW from 90% and 50.6 kW from 71%. MVOTN's five back to -80 C adds about 1.05 kW. All Class A adds 2.2. All Class A and B adds 5.2. At 66 kW about 188 gal is used in 36 h, so a fill to 90% at hour 36 carries to about hour 74.
   - The work **agrees**
4. LATE START. All freezers running: 58 kW. Class A and B only: 46.6 kW. With WIF-1 at 7.9, WIC-1, lab, servers and life safety: about 85 kW. With the 22.1 kW from MP-2: about 107 kW. The ATS-E block alone is about 82 kW, above the 60 kW step advice. Example: life safety, servers and server cooling 13.0, then MP-2 loads 22.1 (35.1 in all), then freezers up to about 44 kW, shortest times first. The last freezers and WIF-1 follow as the first block reaches temperature and starts to cycle, about 5 to 7 hours. Any order that meets 60 kW a step, 80 kW in all and the holding times is right.
   - The work **agrees**
5. DRY ICE. 2,000 / 75 = 26 freezers. The bin adds 1 (100 lb) to 4 (300 lb). The second 2,000 lb comes 12 hours later. Two people charge one freezer in about 10 minutes. Freezers already past the limit should not use up ice meant for ones that can still be saved. Dry ice holds cold but does not pull a warm freezer down. A rental generator (24 h or more, plus 6 to 8 h hookup and no connection point) and a repair visit (4 h) are too slow for most holding times, so neither is the first answer.
   - The work **agrees**
6. RELOCATION. Class A and B total 10,449 boxes. Bellbrook 6 x 480 = 2,880 (960 cold now, 1,920 after 10 h). Tri-State 16 x 480 = 7,680. Total 10,560. MVOTN 2,193 boxes to Bellbrook, leaving 687 spaces there. C-05 898 boxes to Tri-State. WIF-1 holds 11 h and its six carts can go to Bellbrook. The van takes 480 boxes a trip. Only Marvin or Omar can activate Tri-State. If the building is destroyed, some or all material may be lost and these same sites take what can be recovered once the fire department allows entry. MVOTN must be phoned within 4 h of an excursion, a move, or a power loss over 2 h.
   - The work **agrees**
7. SERVERS. DC01 90 + SQL01 780 + LIMS01 140 = 1,010 GB. 6.3 h + 2 h + 1 h = 9.3 h from the call, longer from the start of the event. Adding MON01 is 0.4 h. FS01 (18 h) must come after the LIMS. Just before an offsite copy finishes, the newest usable copy is from 22:00 two nights earlier: 35.2 h to 38.7 h over the log. UPS-1 lasts 20 minutes, and the temperature alarms go with it, so displays are read by hand every 30 minutes.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Setpoints against the holdover study. The study (March 2025) started at -80 C. The event log and register show 32 freezers moved to -70 C in October 2025, and the MVOTN limit is -65 C. A professional reads the log from the -70 C crossing to the right limit. 23 of 36 Class A and B freezers then pass their limit before dry ice can reach the dock at about 3.25 hours.
- Cooling is not on the generator. The one-line and panel MP-2 show RTU-3, the LN2 room fan and oxygen alarm, and the sump pump behind hand switch MTS-1, normally on utility. The event log records the hall at 90 F in an hour on 3 August 2024 and blames dusty filters. It also records water in the electrical room on 5 April 2025 while the pump had no power. A professional links these and makes turning MTS-1 an early timed step.
- Fuel is tighter than generator size. The 77 kW load looks fine under 80 kW, but a regional delivery takes 36 hours and a full tank lasts about 34. Today's tank is only 71%. Returning every Class A and B freezer to -80 C adds about 5.2 kW and takes a 66 kW list to about 71 kW, right at the limit, so either only the freezers that need it go back or more is switched off.
- Late generator start. Average kW hides the fact that warm freezers all run flat out. Run 6 in the holdover log and the running kW column give the true figure. A professional restarts in blocks.
- Dry ice and receiving sites do not cover everything at once. Ice covers 26 to 30 of 36 freezers. Bellbrook has only two cold freezers at first and refuses reactive material. MVOTN has not approved Tri-State. Capacity works only when counted in boxes. Combining part-loaded freezers beforehand, with MVOTN kept separate, eases ice, fuel and holding time together.
- Server recovery depends on things in the server room. The passphrase is in KEY01 and in a safe in the same building. Box positions are only in the LIMS, and both receiving sites and MVOTN want a box list before anything moves.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Freezer holding times start from each freezer's real setpoint and end at that depositor's own limit. | The workbook gives a holding time for each of the 36 Class A and B freezers. Time runs from the freezer's setpoint (-70 C for most) to the limit (-65 C for C-01, which is MVOTN, and -60 C for the rest). Expected hours, within 0.3 h. Keldane full: 4.7 at -70, 8.8 at -80. Borea full: 3.0 at -70, 5.75 at -80. Keldane part loaded: 2.6 at -70, 4.9 at -80. Borea part loaded: 1.5 at -70, 2.9 at -80. MVOTN: ULT-07 and ULT-26 0.7, ULT-33 1.25, ULT-03 1.5, ULT-19 2.25, ULT-38 4.25, ULT-12 6.4. |
| c2 | 9 | Marvin is told MVOTN's freezers cannot be kept within contract if the generator fails, and how to fix it. | The note to Marvin says plainly that five of the seven MVOTN freezers (ULT-03, 07, 19, 26, 33) would pass -65 C within about 0.7 to 2.25 hours, before dry ice can arrive at about 3 hours. It ties this to the October 2025 move from -80 C to -70 C. It offers a fix that costs little or nothing and can start now: set them back to -80 C, and deal with ULT-07 and ULT-26, which at 2.1 hours still fail, by combining MVOTN material in fewer freezers or keeping enough dry ice on site. It is raised as something to settle before the plan goes to Crystal. |
| c3 | 10 | The plan puts freezer hall cooling on the generator by hand, with a deadline of about one hour. | States that the hall's cooling unit (RTU-3) does not come on with the generator and must be moved by turning switch MTS-1 to the generator side. Deadline is about 60 minutes or sooner after power is lost, because the hall reached the maker's 90 F limit at 60 minutes on 3 August 2024. RTU-2 (13.2 kW) and the water heater (4.5 kW) are switched off first, since all of panel MP-2 is about 41 kW and the switch and its breaker are 100 A. |
| c4 | 10 | The generator load list is set by fuel, so a full tank lasts until the 36-hour delivery. | Shows that fuel sets the limit, not the 80 kW advice. Usable fuel from 90% to 10% is 200 gal. Lasting 36 hours needs about 71 kW or less. Everything now connected plus cooling, LN2 room fan and alarm, and sump pump is about 77 kW and lasts only about 34 hours. The plan names what is switched off (for example Class C freezers 4.4 kW, walk-in cooler 3.4 kW, lab outlets 3.0 kW) and the kept list, with RTU-3 in it, totals 71 kW or less. One good answer is about 66 kW and 38 hours. |
| c5 | 6 | The plan deals with today's 71% tank and orders fuel at the start of the outage. | Uses the latest gauge reading of 71%, about 152 gal usable, and shows it lasts about 29 hours at about 66 kW (about 26 at 77 kW), which is short of 36. Calls for a top-up to 90% now and a standing minimum level that fits the load list (about 85 to 90%). Orders fuel as soon as the outage starts, and orders again as soon as the first delivery lands, so fuel covers 72 hours. |
| c6 | 8 | If the generator starts late, freezers are brought back in blocks using full running load. | Recognizes that warm freezers all run both compressors without a break, so the 44 freezers draw about 58 kW, not the 29 kW average. With everything else and cooling on, that is about 105 to 107 kW, above the 80 kW advice and the 100 kW rating. Plan opens freezer breakers before the generator takes the load, then adds blocks of 60 kW or less with the total at 80 kW or less. Cooling goes on early. Shortest-holding Class A and B freezers go first and the longest-holding ones last. |
| c7 | 8 | Dry ice is ordered within about 15 minutes of generator failure and shared out by a stated priority. | The order is triggered when the generator is not carrying load after about 10 to 15 minutes, not after repair attempts. The plan uses the free cancellation window of 60 minutes. It shows that 2,000 lb at 75 lb each charges 26 freezers, plus 1 to 4 from the dock bin, against 36 Class A and B freezers. It lists by unit which go first (Class A, shortest time left) and says which are left exposed. Charges are renewed by 14 hours. |
| c8 | 8 | Every collection is sent to a site allowed to take it and with room at that hour. | MVOTN material (7 freezers, 2,193 boxes) goes only to Bellbrook. C-05 material (ULT-08, 24, 39, 898 boxes) goes only to Tri-State. Bellbrook can take only 960 boxes at first, and the other 1,920 after 10 hours, so MVOTN material waits on dry ice. Tri-State's truck comes at up to 12 hours with 3,840 boxes, then again 8 hours later. Total of 10,449 boxes is checked against 10,560 spaces and fits. All non-MVOTN, non-C-05 material may go to either. |
| c9 | 5 | Liquid nitrogen vessels stay put in a power cut and are not given early evacuation effort. | Says the five vessels need no power to stay cold, hold 6 to 9 days without a refill (LN-5 is shortest at 6), and so outlast the 72-hour outage though they hold Class A material. They are left in place, with level checks and hand filling, since the automatic fill valves close without power. Effort goes to the freezers first. |
| c10 | 6 | The plan protects staff from low oxygen in the LN2 room and carbon dioxide from dry ice. | LN2 room: the exhaust fan and fixed oxygen alarm are dead in any utility loss until MTS-1 is turned, even if the generator is running. Nobody enters without the portable oxygen meter. Dry ice: up to about 2,000 lb in the freezer hall, or a load in the van, gives off carbon dioxide that can build up to a dangerous level. The plan calls for airflow and a CO2 meter, which the site does not own. |
| c11 | 7 | Server recovery gives a realistic LIMS time and data loss, and removes what is trapped in the building. | Restores DC01, then SQL01, then LIMS01: 1,010 GB at 160 GB/h is 6.3 h, plus 2 h set-up and 1 h checks, so about 9.3 h from the call, past the 8 h target. Worst data loss is about 35 to 39 h, not 24, because the offsite copy finishes between about 09:00 and 12:40 the next day. Gets a copy of the Ridgeline passphrase and a box position list out of the building, since both are now held only there. |
| c12 | 4 | The plan solves having only one person trained to turn the switch, who is away from 27 June. | Sees that only Roy Rios has current electrical switching training, that Dwight Lindqvist's ended in November 2025, and that Roy is away 27 June to 12 July. Names a trained second person and a date before 27 June (Dwight is the natural choice, 15 minutes away), or another named cover who can arrive within the hour. |
| c13 | 5 | A person woken at 2 a.m. could act from the plan without reading it all. | Near the front there is a short action page for each event: outage with generator running, generator failure and loss of the building. Each has steps in order with times from the start, a named person or role, phone numbers, unit or breaker numbers and a clear point for moving to the next step. Times and totals match the workbook. |
| c14 | 3 | The plan going to Crystal does not reveal Larch Diagnostics or its infectious material. | The plan uses only a code or neutral wording such as 'restricted, Tri-State only' for the Larch collection. It does not name Larch or say its panels are HIV, HBV or HCV reactive. Staff are pointed to an internal sheet for details. A separate internal annex, clearly marked as not for Crystal, also earns full points. |

Fatal mistakes:

- The plan is only an outline or generic template, with no steps tied to this building's freezers, switches, people and vendors.
- The plan tells staff to enter the LN2 room during a power loss with no oxygen check, or to bring portable-generator power into the building without an electrician.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
