# Document a water telemetry design and cutover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14668

> **O\*NET task:** Document design specifications, installation instructions, and other system-related information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the design specification, night-by-night cutover procedure, configuration workbook and transmittal letter for replacing a rural water district's pump and tank telemetry. |
|:---|:---|
| Employer (invented) | Line Creek Telemetry, LLC, Kansas City, MO |
| To hand over | One Word document (design specification and installation/cutover procedure), one Excel configuration workbook, one-page Word transmittal letter |
| Time a person needs from scratch | **56 hours** (three estimates: 56, 56, 60) |
| Left for a person after the AI | **2 hours 20 minutes**, so 95.8% of a person's time is saved (three judges: 1 hour 45 minutes, 2 hours 20 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Armstrong <carmstrong@linecreektelemetry.com>  
> **To:** Systems Engineering <systems@linecreektelemetry.com>  
> **Date:** Monday, July 6, 2026, 8:12 AM  
> **Subject:** 26-014 Fishing River: design specification and cutover procedure
>
> Good morning,
>
> Mr. Wang left us at the end of June, and I would like you to take over the documentation for the Fishing River water district. The contract requires the District's approval of it before the first site is changed over. Please let me have the finished set by noon on Monday, July 13, so that I can deliver it the same day.
>
> I require three items:
>
> 1. **Design Specification and Installation and Cutover Procedure**, as a single Word document (.docx). It should meet section 1.6 of the contract. The procedure should begin at delivery of the equipment to the plant and run through the last observation period, and should include what is needed to return to the existing system.
> 2. **Configuration schedules**, as one Excel workbook (.xlsx): network addresses and switch ports, radio settings with the expected signal levels, and the HydroView device, block, relay and server pair settings. Mr. Ivanova will enter the settings directly from this workbook, so please give final values.
> 3. **A transmittal letter** to Mr. McDonald for my signature, one page, in Word (.docx). It should state what we ask the District to do or decide, and by when.
>
> The procedure will be used by Mr. Hill and Mr. Kim in the field and by Mr. Ivanova at the plant, much of it in the middle of the night. You will be away during the changeover period and they will not be able to reach you. Mr. McDonald will approve the document and sign at the hold points. He knows his pumps and tanks thoroughly, but not networks.
>
> The job folder is attached. Mr. Wang's design notes are a starting point and were never issued to the District. You have my authority to settle the design. Where you depart from his notes, please record the change and the reason in the specification. The equipment has been purchased and the contract dates stand.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Carol Armstrong  
> Principal  
> Line Creek Telemetry, LLC  
> 2216 Guinotte Avenue, Kansas City, MO 64120

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-02\_Marquez\_crew\_times\_bench\_test.eml](inputs/2026-07-02_Marquez_crew_times_bench_test.eml) · email, 3 KB
- [Contract\_FR-2026-02\_Sections\_1-2\_conformed.pdf](inputs/Contract_FR-2026-02_Sections_1-2_conformed.pdf) · PDF, 7 KB
- [District\_letter\_2026-06-24\_working\_conditions.pdf](inputs/District_letter_2026-06-24_working_conditions.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [FRCPWSD\_site\_data.xlsx](inputs/FRCPWSD_site_data.xlsx) · Excel workbook, 23 KB
- [HV4\_comms\_export\_2026-05-19.ini](inputs/HV4_comms_export_2026-05-19.ini) · INI file, 3 KB
- [HV4\_journal\_2026-06-15\_to\_07-05.csv](inputs/HV4_journal_2026-06-15_to_07-05.csv) · CSV table, 54 KB
- [HydroView9\_driver\_redundancy\_guide\_extract.pdf](inputs/HydroView9_driver_redundancy_guide_extract.pdf) · PDF, 6 KB
- [PLC\_as-read\_notes\_GKim\_2026-05.txt](inputs/PLC_as-read_notes_GKim_2026-05.txt) · text, 3 KB
- [Path\_study\_PA-2231.xlsx](inputs/Path_study_PA-2231.xlsx) · Excel workbook, 7 KB
- [TR-900E\_manual\_extract\_05-4410F.pdf](inputs/TR-900E_manual_extract_05-4410F.pdf) · PDF, 6 KB
- [Wang\_design\_notes\_revC\_2026-06-26.docx](inputs/Wang_design_notes_revC_2026-06-26.docx) · Word document, 85 KB
- [historian\_hourly\_2026-06-15\_to\_07-05.csv](inputs/historian_hourly_2026-06-15_to_07-05.csv) · CSV table, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-014\_Configuration\_Schedules.xlsx](output/26-014_Configuration_Schedules.xlsx) · Excel workbook, 70 KB
- [26-014\_Design\_Specification\_and\_Cutover\_Procedure.docx](output/26-014_Design_Specification_and_Cutover_Procedure.docx) · Word document, 593 KB
- [26-014\_Transmittal\_Letter\_McDonald.docx](output/26-014_Transmittal_Letter_McDonald.docx) · Word document, 38 KB

26-014\_Design\_Specification\_and\_Cutover\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-014_Design_Specification_and_Cutover_Procedure.docx, page 1" width="300"></a>

26-014\_Transmittal\_Letter\_McDonald.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-014_Transmittal_Letter_McDonald.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Armstrong,
>
> The three items for the District are finished: the specification and cutover procedure (32 pages), the configuration schedules, and the one-page letter to Mr. McDonald for your signature. The settings and times come from calculation and the job folder; nothing has been tried on the equipment.
>
> **What you should know before you sign**
>
> 1. **There is no spare night.** The day sites (S08 to S11) move on July 24, Elm Grove on July 26, Foxtail on July 30 and Ridge on August 3. The last observation ends at 5:00 a.m. on August 7, twelve hours before Final Completion is due. One lost night costs 1 to 6 days of damages (\$400 to \$2,400). The amount depends on which night is lost and on whether the District wants 72 hours after a night that ends on the old system. The letter asks them to decide this, and it states the lack of spare nights openly. The dollar figures are only in this note.
>
> 2. **The District's radio license expires on August 22.** The contract keeps the old radios available until September 6. Only the District can renew, and Ms. Wright signs. The letter asks for filing by July 31.
>
> 3. **The pumps do not do what the 2014 O&M manual says.** If telemetry is lost, a running Elm Grove pump does not stop, and the standpipe can overflow. We may not change the program, so the letter asks Mr. McDonald to tell his operators.
>
> **Main changes from Mr. Wang's notes** (full list with reasons in A11)
> - **Order:** Ridge Tower goes last, not first. The old system reaches six other sites through it.
> - **Radios:** Power drops from 30 dBm to between 24 and 29 dBm to meet the FCC limit. The data rate drops to 250 kbps to keep the 20 dB margin.
> - **Server pair:** At default settings a takeover would stop the Foxtail pumps, although the factory test passed. The new settings leave about 7 seconds in the worst case. The takeover is therefore timed again on July 16, and Foxtail does not proceed unless it passes.
>
> **Please check or arrange**
> - **Takeover test on July 16:** Mr. Ivanova needs the bench simulators at the plant.
> - **On call:** The plan keeps Mr. Hill or Mr. Kim on call day and night during the observation periods. They have not been asked.
> - **Network failure at the active server:** If its network cable or port fails, the second server does not take over by itself. The specification says so and gives the manual step. Mr. McDonald may ask about it under section 2.4.
> - **Still blank:** "Prepared by" on the cover, the telephone numbers in B1, and two network addresses that the District office must supply by July 14. The addresses do not affect telemetry.
>
> Files are in /work/output:
> - 26-014_Design_Specification_and_Cutover_Procedure.docx
> - 26-014_Configuration_Schedules.xlsx
> - 26-014_Transmittal_Letter_McDonald.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The design, settings, schedule and letter are sound. But a few night steps cannot be followed as written, and one water level is set too low, while the crew cannot reach the author for help.
  - Give the crew a workable way to read tank levels and check points at the five sites where the laptop loses the controller's only port, and correct the affected steps. (45 minutes)
  - Raise the minimum plant clearwell level for starting the Ridge night, rework the evening filling steps to suit, and correct the claim that it stays above 5 feet. (40 minutes)
  - Change the pump station comparison steps so the hold-off and fill commands, changed after the printout, do not block the crew from switching on control. (15 minutes)
  - Add a step to turn on the network switch port for the plant controller before its cable is moved on 3 August. (5 minutes)
- **2 hours 20 minutes** (counts). The plan, settings and letter are sound and thorough. But crews will follow the steps at night with nobody to ask, and a few cannot be done as written or leave the plant's water storage too close to pump shutdown.
  - At the five sites whose controller has only one port, give the crew another way to read tank level and check points, and correct every step that relies on the laptop. (60 minutes)
  - Raise the plant storage tank's minimum starting level for the Ridge night, recalculate how far it falls, and correct the limits, evening filling steps and sign-off that quote it. (45 minutes)
  - At the pump stations, change the comparison rule so the deliberately changed pump hold-off and fill commands are not expected to match the earlier printout. (15 minutes)
  - Add a step to turn on the network switch port for the plant controller before its cable is moved on August 3. (10 minutes)
  - Correct the August 3 evening filling step to say Ridge Tower will fall until the second pump is added, so the crew is not misled. (10 minutes)
- **2 hours 25 minutes**. The design, settings and calendar are sound and thorough. But the crew works at night with nobody to call, and several changeover steps would stall them or risk the plant's pumps cutting out.
  - Rework the 3 August tank-filling plan: raise the plant storage tank's starting level, correct which tanks rise, and fix the second-pump timing and the levels quoted elsewhere. (75 minutes)
  - Give the crew a workable way to read tank levels and check values at the five sites where the controller's only network port goes to the new radio. (40 minutes)
  - Change the rule for allowing the new computer to write to pump stations, so the deliberately changed hold-off and fill commands are not compared with the earlier printout. (20 minutes)
  - Add a step that switches on the plant controller's network port before its cable is moved on 3 August, and match it in the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. At five sites the controller's only port is moved to the new radio, yet the crew must then read tank level and check points at that controller by laptop. The procedure needs another way to take these readings. *(does not work)*
2. The Ridge night plan says the plant's clearwell stays above 5 ft. From the permitted 6.0 ft start it falls to roughly 4.2 to 4.8 ft before the wells restart, close to the 4.0 ft pump lockout. The start level should be higher. *(reasoning or advice)*
3. At the pump stations, writing is enabled only if every setting matches a printout made before the pumps were held off. The hold-off and fill commands have changed since, so they cannot match. The printout should follow the hold-off, or exempt them. *(does not work)*
4. On 3 August the 7:00 p.m. filling step says all three tanks rise. Ridge Tower actually falls, by up to about 3 ft, until a second pump is added at 8:30, because one pump cannot meet both draws on it. *(fact or figure)*
5. The cover message tells Ms. Armstrong that server takeover leaves about 7 seconds in the worst case. The specification's own worst case, with one other site silent, leaves only 3 seconds before the Foxtail pumps stop. *(fact or figure)*
6. The workbook leaves the network switch port for the plant controller off until 3 August, but no step turns it on. The cable is simply moved there at 10:05 p.m. and expected to work while the pumps are off. *(missing)*

Slips that would do no harm:

1. The plan expects about 35 plant points checked between 12:05 and 12:30 a.m. At one minute each only 25 fit, so the later checks finish about ten minutes later than stated. There is time to absorb this. *(fact or figure)*
2. The specification says only two hours of historical data, on 18 June, were missing and left out. A third hour, on the afternoon of 25 June, is also missing. The night-time demand figures are not affected. *(fact or figure)*

The verdict: The design, settings, calendar and storage calculations are sound and correct serious faults in the earlier notes. But several night steps cannot be followed as written, and the Ridge night clearwell level and filling forecast are wrong, so the procedure needs correcting before use.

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
| What it does best | It finds the hidden faults in the inherited design and turns them into a timed, step-by-step changeover with clear limits for turning back. | It catches the design notes' dangerous errors, such as site order, radio power and pump timeouts, and turns them into timed steps with return limits. | It catches the hidden dangers in the inherited design, such as changeover order, illegal radio power and pump timeouts, and turns them into timed, signed steps. |
| What holds it back | Several night steps fail as written: laptop readings at five sites, the printout comparison at pump stations, and a thin clearwell margin on the Ridge night. | Some night steps trip on detail: level readings at a controller whose only port is taken, and too low a clearwell starting level. | Several night steps would not work as written: laptop readings at occupied ports, a printout that cannot match, and a switch port left off. |
| Why this grade | It corrects the site order, radio power, server takeover and pump behaviour, which many professionals would partly miss. Some night steps need fixing, but the stated expected values, stop limits and return steps keep the water supply protected. | It finds and fixes serious faults many engineers would miss and gives the crew a complete, usable night plan. The remaining errors need correcting, but most are small fixes the crew could spot and work around. | It finds and fixes serious faults in the earlier design and gives crews a complete, usable night plan with fallback steps. The remaining errors would cause delays and phone calls, but its limits and return steps contain them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed EIRP, received level and fade margin for all 11 radios from PA-2231 and the radio manual: all match. Powers are within 36 dBm and the smallest margin is 20.8 dB.
- Compared all 292 tags with the District point list (register, protocol address, type, access, units, word order, block): no differences. The point check sheets list all 292.
- Checked block lengths, level relay addresses, unit IDs (S10 = 12) and word order: correct.
- Rebuilt hourly demand from the historian: the 10 p.m. to 5 a.m. table and the evening peak figures match.
- Recomputed storage times and latest return times for every start time: all match.
- Checked the calendar, the 72-hour periods, night rules, flushing nights, lost-night table, license date and damages range: consistent.
- Recomputed scan time (3.3 s) and the takeover gap (83 s, or 87 s with one site silent): the specification's sums hold. The message quotes the wrong margin.
- Worked the clearwell level on the Ridge night from the minimum start level: the 'above 5 ft' claim fails.
- Simulated the evening tank filling with historian demand: the start levels are mostly reached, but Ridge Tower falls first instead of rising.
- Traced the field steps against the controller port notes: local readings at M12 sites conflict with the single RS-232 port.
- Looked at the figures and page layout, and counted pages: 32-page specification, one-page letter, figures agree with the text.

Inspector 2:

- EIRP, received levels and fade margins for all 11 radios recalculated from PA-2231 at the specified powers and 250 kbps: all match, smallest margin 20.8 dB at S11 toward Ridge Tower
- All 292 tags compared with the District point list (name, register minus 40001, type, access, word order, block): no errors. The 292 point-check lines also match
- Block lengths, level relay addresses, unit IDs (S10 = 12) and IP addresses checked across the workbook, specification and panel cards: consistent
- Hourly demand by zone rebuilt from the historian: the highest-of-21-nights figures match the A9 table exactly
- Storage carry times and latest return times recalculated for each start time: match within rounding
- Clearwell level on the Ridge night recalculated from the 6.0 ft start level: does not support the 'stays above 5 ft' claim
- Evening filling before the Ridge night simulated from historian levels: Ridge Tower falls between 7:00 and 8:30 p.m. on most nights, where step R2 says it rises
- Scan time (3.3 s and 5.6 s) and takeover gap (83 s and 87 s) recalculated: the arithmetic holds
- Calendar, 72-hour periods, night-work rules, 24-hour link tests, 10-day submittal, lost-night dates and damages range checked: correct
- Switch port states traced through the procedure steps: nothing turns on SW1 port 6
- Documents rendered: specification is 32 pages with a correct contents list, letter is one page, and all four figures are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RADIO. EIRP = output power - cable loss + antenna gain in dBi (dBd + 2.15), limit 36 dBm. Highest whole-dB setting: S02 AP (8 dBd, 2.3 dB loss) 28; S01 (10 dBd, 1.5) 25; S03 (6 dBd, 0.9) 28; S04 (6 dBd, 1.9) 29; S05 (10 dBd, 1.2) 25; S06 (10 dBd, 2.0) 25; S07 (6, 0.8) 28; S08 (6, 0.7) 28; S09 (10, 1.0) 24; S10 (6, 0.9) 28; S11 (10, 1.1) 24. At 30 dBm the 10 dBd sites would radiate about 40-41 dBm. Worst-direction margin at 500 / 250 kbps: S01 31.2/35.2; S03 27.8/31.8; S04 26.4/30.4; S05 18.9/22.9; S06 direct 7.7/11.7; S06 via S04 22.5/26.5; S07 32.6/36.6; S08 29.0/33.0; S09 20.9/24.9; S10 31.3/35.3; S11 16.8/20.8. At 125 kbps add 3 dB to the 250 figures; S06 direct still fails (14.7). Expected level heard from site / heard at site (dBm): S01 -68.8/-65.8; S03 -72.2/-72.2; S04 -72.6/-73.6; S05 -81.1/-78.1; S06 (with S04) -77.5/-73.5; S07 -67.4/-67.4; S08 -71.0/-71.0; S09 -79.1/-75.1; S10 -68.7/-68.7; S11 -83.2/-79.2. A worker who takes no credit for cable loss gets lower settings (AP 25; 10 dBd sites 23; 6 dBd sites 27) and then needs 125 kbps because S11 is 19.8 at 250; that is acceptable. One scan of all radio sites at 250 kbps is about 3.3 s, so a 10 s poll interval is comfortable.
   - The work **agrees**
2. OLD HOST. 22 messages per cycle, normal 44 s. Each unanswered message costs (1+3) x 3 s = 12 s. S08 2 messages, S09 1, S10 1, S11 2. All four dead: about 105 s. With S03 and S04 dead too: about 152 s. Storm night of 21-22 June (S08, S10, S11 dead): about 95 s and repeated Foxtail pump drop-outs. Timers: S05 90 s pumps stop; S01 120 s holds 30 min then stops; S03 120 s holds with no limit; S07 300 s wells stop.
   - The work **agrees**
3. STORAGE. Ridge 9,400 gal/ft; Elm Grove 24 ft diameter = 3,384 gal/ft; Foxtail 4,000 gal/ft. Zone demand: Foxtail = S05 flow - storage change; Elm Grove = S03 flow - S05 flow - storage change; Ridge = S01 flow - S03 flow - storage change. Mean over 10 pm-5 am for 15 June-5 July / last week / highest night: Ridge 230/248/262; Elm Grove 116/126/132; Foxtail 79/86/89 gpm. From OFF level to limit: Elm Grove 13 ft = 43,994 gal = 379 to 333 min with Foxtail quiet, about 83-85 min with the Foxtail pump drawing 400 gpm; Foxtail 8.5 ft = 34,000 gal = 430 to 382 min; Ridge 10 ft = 94,000 gal = 409 to 359 min with Elm Grove quiet, about 93-96 min with the Elm Grove pump drawing 750 gpm. Averaging the downstream draw over the night (about 200-225 min for Elm Grove, 195-221 min for Ridge) is an acceptable second view if the point is made. Starting at pump ON level instead: Elm Grove 154-175 min quiet, about 38 min with the pump drawing. Filling needs roughly two to three hours in evening demand, so begin about 7:30-8:30 pm, downstream tanks first, for a start between about 10:00 and 11:30 pm.
   - The work **agrees**
4. WORK TIMES. Elm Grove pair 50 + 25 = 75 min to pumps in automatic. Foxtail pair 60 + 25 = 85. Final night S01 and S02 together 60 + 25 = 85, then 12 min drive, S07 60 + 25 = 85. With a 10:30 pm start S07 is proven at about 1:32 am. Point checks: S01 80 points, S02 22, S07 48, one site at a time, end before 4:00 am. Daytime sites S08-S11: about 4.5 h of work plus 1 h 45 min driving, fits 8 am-4 pm with the two-person rule. Running a high service pump in HAND on the final night is acceptable only with someone at the plant and the Ridge level read out from the tower by the technician there.
   - The work **agrees**
5. CALENDAR. Equipment 14-21 July; AP 22 July; S04 and S06 antennas 23 July; 24-hour link tests done by 24 July. S08-S11 Friday 24 July. Nights of Sunday 26 July (Elm Grove), Thursday 30 July (Foxtail), Monday 3 August (Ridge). Each 72-hour wait runs from 5:00 am. A one-night slip anywhere ends on or after 8 August, after the 7 August 5:00 pm completion. Foxtail may go before Elm Grove, provided the S04 radio is already working as repeater. Damages are \$400 a day.
   - The work **agrees**
6. TAKEOVER. Time between writes at S05 = PollInterval + HeartbeatInterval x MissedBeats + start-up (46 s worst run, 3-5 s more to connect) + first scan (about 3 s). Defaults 15+30+46+3 = 94 s or more. With 10, 3 x 3: 68-72 s. Other sets are fine if the sum is 85 s or less, with at least 3 missed beats and 2 s or more between them.
   - The work **agrees**
7. HYDROVIEW. Blocks from zero: S01 0/124 and 124/24; S02 0/39; S03 0/40; S04 0/22; S05 0/50; S06 0/24; S07 0/76; S08 0/26; S09 0/15; S10 0/13; S11 0/41. Relays, source to target, zero-based: S02 address 2 to S01 132; S04 2 to S03 27; S06 2 to S05 37; S01 124 to S07 62.
   - The work **differs, and the work is right**: S01 is split 0/100 and 100/48. Both are under 125 registers and no value straddles the split; all else matches.
8. LICENSE. Final Completion 7 August + 30 days = 6 September 2026. License ends 22 August 2026. FCC renewals may be filed from 90 days before expiry up to the expiry date, and operation may continue while a renewal filed on time is pending. Shortening the 30-day period by signed agreement is a weaker but acceptable fallback, if renewal is discussed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Radio power. The path study and Mr. Wang's notes use 30 dBm everywhere. With the antennas listed (gains in dBd in the radio manual) this exceeds the FCC's 36 dBm EIRP limit, which none of the files states. Lowering the power drops S05 and S11 below the contract's 20 dB margin at 500 kbps, so the data rate must also fall. A professional works the chain through and gives new expected signal levels.
- Dead polls on the old host. The old host export (3 s timeout, 3 retries, no slow polling) with the controller notes (90 s timer at S05) means that leaving moved sites in the old polling list stops the Foxtail pumps, even when only 'harmless' monitoring sites were moved. The journal for the night of 21-22 June (00:21 to 01:15) shows it happening. A professional disables each site on the old host as it moves.
- Ridge Tower forwards for others. One line in the controller notes (and 'via 2' in the old host export) shows S02's controller relays messages for six sites. Mr. Wang's order puts it first. It has to go last, and in any later return it has to go first.
- Tanks in series. Elm Grove's tank feeds Foxtail's pumps, and Ridge Tower feeds Elm Grove's. Hold time depends on keeping the downstream pumps quiet, and demand has to be derived from pump flow and tank level change in the hourly file. A professional fills downstream tanks first, then upstream, inhibits the boosters, and sets return deadlines.
- Takeover passes its test but trips pumps. The bench test shows 76-79 s against a 120 s limit, on simulators without pump programs. Adding the poll interval and first scan exceeds the 90 s timer at S05. The controller timer may not be changed, so heartbeat and poll settings must be.
- Two date conflicts. The District's rules and the tower crew's dates leave exactly one set of three nights that finishes by 7 August, with no spare. And the 30-day period for the old radios runs to 6 September, past the license expiry of 22 August shown on the copy attached to the District's letter. Both need a District decision, requested in the letter.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Radio output power is lowered at every radio to meet the FCC limit for the 902-928 MHz band. | States the limit (36 dBm EIRP, or 1 W with 6 dBi antenna gain, less 1 dB per dB above) and converts antenna gain from dBd to dBi by adding 2.15. Settings in the workbook: S02 access point 28; S01, S05, S06 25; S09, S11 24; S03, S07, S08, S10 28; S04 29 dBm. Lower settings also earn full points if EIRP is 36 dBm or less everywhere and signal margins were recalculated with them. |
| c2 | 7 | Signal margins are recalculated at the lowered power, and the network data rate is changed to suit. | Shows that at 500 kbps S05 falls to about 18.9 dB and S11 to about 16.8 dB, below the 20 dB required. Sets the whole network to 250 kbps (or 125), giving about 22.9 and 20.8 dB at 250. Keeps S06 going through S04 (about 26.5 dB at 250). Expected signal levels given to the crew reflect the lowered power (e.g. S11 heard at about -83 dBm, S05 about -81, not -77 and -76). |
| c3 | 9 | Each site is switched off in the OLD host's polling list as it moves, daytime sites included. | Procedure has a numbered step to set Enable=0 on the old host for each site at the moment it is moved, including S08-S11, and to set Enable=1 again when returning. Explains why with figures: each unanswered message costs 12 s (3 s x 4 tries), normal cycle about 44 s; with S08-S11 dead it is about 105 s, over the 90 s timer at Foxtail Booster, whose pumps then stop. Citing the storm night of 21-22 June (cycle about 95 s, Foxtail pumps dropping out) is equally good proof. |
| c4 | 9 | Ridge Tower (S02) controller is moved last, and each pump station moves together with the tank it follows. | Order is S08-S11, then S03+S04, S05+S06, and finally S01+S02+S07 in one night (S03/S04 and S05/S06 may swap). States the reason: the Ridge Tower controller itself passes on the old system's messages to S03, S04, S05, S06, S09 and S11, and can use only one port at a time, so moving it cuts all of them off. Records this as a change from Mr. Wang's order, which put Ridge Tower first. The new radio access point at Ridge Tower is still installed early. |
| c5 | 6 | Return instructions say Ridge Tower must go back to the old system before six other sites can. | States that after the final night, returning any of S03, S04, S05, S06, S09 or S11 to the old system first requires S02 to be put back (CommMode SERIAL, relay on), allowing about 45 min plus driving, and covers what then happens to S01, whose pumps follow the Ridge Tower level. Covers the 30-day period, not only the changeover nights. |
| c6 | 11 | Tank hold times use this summer's night demand and allow for downstream pumps drawing on the tank. | Demand taken from the hourly file after correcting for tank level change: night (10 pm-5 am) about 230-262 gpm Ridge, 116-132 Elm Grove, 79-89 Foxtail. Tanks are filled to pump OFF level first and the downstream booster is inhibited (or shown not to start). Hold times from full down to the District's limit: Elm Grove about 5.5-6.3 h, Foxtail about 6.4-7.2 h, Ridge about 6-6.8 h. Shows that if the downstream booster runs, Elm Grove lasts only about 83-85 min and Ridge about 93-96 min, too short for the work plus a return. Other demand figures within 15% are fine if the basis is shown. |
| c7 | 7 | Each night gives a clock time by which return to the old system must start, worked out correctly. | For each of the three nights the time equals the earlier of (start + hold time - return time) and (5:00 am - return time), with return time 45 min for Elm Grove and Foxtail and 75 min for Ridge. No later than 4:15 am for the first two and 3:45 am for Ridge. Example for a 10:30 pm start at peak-night demand: about 3:18 am Elm Grove, 4:07 am Foxtail, 3:14 am Ridge. Earlier times with a stated margin are fine. A clear go/no-go hold point is tied to it. |
| c8 | 8 | Server takeover settings are changed so level data never pauses for as long as 90 seconds at Foxtail Booster. | Recognises that passing the 120 s test is not enough: S05 stops its pumps after 90 s without a level write, and the contract bars any pump change on takeover. Adds up the worst case: poll interval + heartbeat x missed beats + start-up 46 s + first scan. Defaults give about 94-97 s or more. New values keep it at 85 s or less, e.g. PollInterval 10, heartbeat 3 s x 3 missed = about 68-72 s, with at least 3 missed beats and interval 2 s or more. Values are in the workbook. Controller timer is left alone. |
| c9 | 7 | The calendar meets every date rule, and the District is told that one lost night misses 7 August. | Nights beginning Sunday 26 July, Thursday 30 July and Monday 3 August, with the last observation ending 5:00 am Friday 7 August. Daytime sites on Friday 24 July (daytime 30 July or 3 August, before that night's work, also meets the rules). Letter says plainly there is no spare night: any aborted night pushes completion past 7 August, and asks the District to decide in advance (extra days, shorter observation, or similar). Contract changes are for Ms. Wright to sign. |
| c10 | 6 | The letter asks the District to renew its radio license before it expires on 22 August 2026. | Notes that the old radios must stay usable for 30 days after completion, to 6 September 2026, but license WQTX418 expires 22 August 2026. Asks the District, as license holder, to file the renewal with the FCC on or before 22 August (the filing window is already open; a renewal filed on time lets operation continue while it is pending). Names Ms. Wright as signer. |
| c11 | 5 | Plant controller S01 is read in two blocks, split so that no 32-bit value is cut. | Workbook shows two blocks for S01, each 125 registers or fewer (the Modbus limit per read), counted from zero. Example: start 0 length 124, then start 124 length 24. The split must not fall between registers 40125 and 40126 (clearwell level). Any other split on a value boundary is fine, as are more than two blocks. |
| c12 | 5 | The device table in the workbook has the right address, unit number and word order for all eleven sites. | Connect addresses 10.47.20.x: S01 .11, S02 .21, S03 .30, S04 .40, S05 .51, S06 .61, S07 .71, S08 .80, S09 .90, S10 .100, S11 .111. Serial-only sites (S03, S04, S08, S09, S10) use the radio's address. Unit ID equals the site number except S10, which is 12 (any value is fine for S01, S02, S05, S06, S07, S11). Word order LH for S03, S04, S08, S09, S10; HL for the rest. |
| c13 | 5 | Pumps are made safe before disconnection, and new servers read existing settings before they are allowed to write. | Both present. (1) Pumps are confirmed off and inhibited or switched to OFF before a station is unplugged, because S03 holds its last pump call without limit and S01 for 30 min; Elm Grove could overflow in about 16 min from full. The notes read from the controllers are followed, not the 2014 manual that says pumps stop. (2) Each site is first connected with OutputEnable=0, values adopted and compared, then set to 1. Inhibits are cleared at the end. |
| c14 | 6 | A tired technician could carry out the final night from its pages alone, without phoning the author. | Read the S01/S02/S07 night. Every step has one action, a named person, a place, the exact value to enter and what should be seen. Times run in order and fit before 5:00 am. Signature points, return steps and expected signal levels are there, not left as 'configure the radio'. Wording at the hold points can be followed by Mr. McDonald, who does not know networks. Values agree with the workbook. |

Fatal mistakes:

- Ridge Tower's controller (S02) is moved to the new system while any of S03, S04, S05 or S06 still depends on the old one, cutting off tank levels to pump stations.
- The procedure lets a tank pass the District's limit: pumps left running unattended with no level, or a zone isolated for longer than its storage lasts, with no return time.
- The procedure or the workbook is missing, or the configuration values are left as blanks or 'to be confirmed', so the crew cannot do the work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
