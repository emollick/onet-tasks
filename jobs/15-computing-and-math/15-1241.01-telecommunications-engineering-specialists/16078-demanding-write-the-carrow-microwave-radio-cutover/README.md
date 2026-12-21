# Write the Carrow microwave radio cutover procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › demanding assignment for O\*NET task 16078

> **O\*NET task:** Document procedures for hardware and software installation and use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete installation, cutover and removal procedure for a new microwave link to a grain elevator, with a test record and a wall card. |
|:---|:---|
| Employer (invented) | Boyer Ridge Cooperative, Dunmore, IA |
| To hand over | Word procedure, Excel test and turn-up record, one-page PDF wall card |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 40) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.1% of a person's time is saved (three judges: 1 hour 45 minutes, 1 hour 45 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **7**, and 3 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Esposito <carol.esposito@boyerridgecoop.com>  
> **To:** Telecommunications Engineering  
> **Date:** Monday, July 6, 2026, 7:42 AM  
> **Subject:** MOP-2026-031, Carrow 11 GHz radio. On my desk by Friday noon
>
> The new licensed radio between Dunmore and Carrow goes in the week of July 20 and the old 5.8 GHz radio comes out. Amy is on leave and the procedure is not started. It is yours. Everything we have is in the folder.
>
> Write the complete procedure, from opening the crates in the warehouse to turning the link over to Dwight's people: bench preparation, software, installation at both ends, pointing, acceptance, cutover, backout, removal of the old radio, and close-out. Dates and times for every day, not "day 1".
>
> Who will use it:
> - Lars Drummond's crews, on the roof and the tower, from paper.
> - Eric Weber at Carrow. He has not worked on this radio before.
> - Anthony Olson at Dunmore on cutover night.
> - Dwight Watkins and the Carrow office staff, afterwards, for the location card.
>
> Hand over three files:
>
> 1. **MOP-2026-031.docx.** The procedure, to TEL-STD-014. Final settings for both radios and both switches go in it, ready to type.
> 2. **MOP-2026-031_turnup_record.xlsx.** The test and turn-up record. The crew types in what they read and the sheet says pass or fail. Put the target values in. I do not want to find "TBD".
> 3. **Carrow_location_card.pdf.** One page for the scale house wall.
>
> Where you have had to choose, choose. Put what you chose and what you need from me on the decisions page, short enough that I can sign it standing up. I do not want to read the reasoning in the middle of a step. You may name yourself as "Author, Network Services".
>
> I will read it the way Eric will at two in the morning. If a step needs a phone call to understand, it comes back to you. If a number in it is wrong, somebody is on a roof because of it, so check your numbers before I do.
>
> The crew, the train and the dates are fixed. Do not send me a plan that moves them.
>
> Carol Esposito  
> Director of Network Services, Boyer Ridge Cooperative  
> 1200 Elevator Road, Dunmore, Iowa  
> 712-555-0118

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrow\_11GHz\_project\_mail.txt](inputs/Carrow_11GHz_project_mail.txt) · text, 10 KB
- [E911\_location\_tables\_2026-06.xlsx](inputs/E911_location_tables_2026-06.xlsx) · Excel workbook, 9 KB
- [EHS-CAR-07\_site\_safety\_sheet.pdf](inputs/EHS-CAR-07_site_safety_sheet.pdf) · PDF, 4 KB
- [FCC\_license\_WRRD417-418\_ref\_copy.pdf](inputs/FCC_license_WRRD417-418_ref_copy.pdf) · PDF, 5 KB
- [PL-61873\_packing\_list\_received.xlsx](inputs/PL-61873_packing_list_received.xlsx) · Excel workbook, 7 KB
- [PX-11\_release\_notes\_4.2.1.txt](inputs/PX-11_release_notes_4.2.1.txt) · text, 3 KB
- [SS-2026-08\_site\_survey.docx](inputs/SS-2026-08_site_survey.docx) · Word document, 75 KB
- [Structural\_letter\_Carrow\_mast\_25-0419.pdf](inputs/Structural_letter_Carrow_mast_25-0419.pdf) · PDF, 3 KB
- [TEL-STD-014\_Methods\_of\_Procedure.docx](inputs/TEL-STD-014_Methods_of_Procedure.docx) · Word document, 39 KB
- [Telvera\_PD-24-3306\_path\_design.pdf](inputs/Telvera_PD-24-3306_path_design.pdf) · PDF, 80 KB
- [Telvera\_PX-11\_install\_guide\_extract.pdf](inputs/Telvera_PX-11_install_guide_extract.pdf) · PDF, 13 KB
- [running\_configs\_2026-07-01.txt](inputs/running_configs_2026-07-01.txt) · text, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Carrow\_location\_card.pdf](output/Carrow_location_card.pdf) · PDF, 35 KB
- [MOP-2026-031.docx](output/MOP-2026-031.docx) · Word document, 923 KB
- [MOP-2026-031\_turnup\_record.xlsx](output/MOP-2026-031_turnup_record.xlsx) · Excel workbook, 35 KB

Carrow\_location\_card.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Carrow_location_card.pdf, page 1" width="300"></a>

MOP-2026-031.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MOP-2026-031.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> MOP-2026-031 is ready for your signature: the procedure, the turn-up record and the location card for the scale house wall. The crew, the train and the dates have not moved. Page 2 of the procedure is the one to sign.
>
> **Today, whether or not the job goes ahead**
> - **911 at Carrow is wrong on backup.** If the radio fails and Carrow is on LTE, a 911 call sends 1200 Elevator Road, Dunmore, to Crawford County. Anthony needs two working days' notice to add the entry. There is no cutover without it.
> - **The old radio's power box** on the distributor floor is ordinary equipment in a Division 1 dust area. Please tell Donald. I left it on until Thursday because it carries the train.
>
> **What I changed from what is in the folder**
> - **The radios are in the wrong crates.** The license needs the orange one at Dunmore and the blue one at Carrow. Telvera's settings file has it backwards too.
> - **Power is fixed at 17.5 dBm**, the highest setting under the license. The crew should see -42.5 dBm, not the -37 Telvera quoted.
> - **Both of Eric's routes are out**, because of the dust area and the cable length limit. Power and fiber go up the outside route from the scale house.
> - **There is no Cadweld, grinding or powder gun.** Lars needs to hear that before he loads the truck.
> - **The switch ports built in June** would have looped both sites when plugged in. They are rebuilt.
>
> **Two things you may not like**
> - **The old Carrow dish comes down Thursday, not after 7 days.** The engineer allows two dishes on the mast for 72 hours, and Lars is gone until August 31. After Thursday the only fallback is LTE, so it is tested on cutover night.
> - **The crew has almost no slack before the legs start Tuesday at 16:00.** If this week is lost, file for more time before August 14 or the license ends.
>
> **Still open**
> - Telvera's guide extract does not print the command to load the radio software. Eric gets it by Monday, July 13, and writes it on the line in section 6.
> - The folder has no direct number for Anthony or for me. Page 1 sends both through the help desk.
> - The 5 ft clearance from the roof hatch and leg vents is not in the survey. The crew measures it first thing Monday, July 20.
> - Some parts must be bought by July 16. They are listed in Appendix A.
> - I put myself at Dunmore on Tuesday and Wednesday, and at Carrow on Monday morning and Thursday. Please confirm.
>
> I recalculated the radio, voltage and timing numbers from the source documents. I also ran all 191 lines of the record with good and bad readings, and each gave the right answer. The commands have not been typed on a live radio or switch. The bench days, July 14 to 17, prove most of them before anyone climbs. The cutover and backout commands are first used on the night.
>
> Author, Network Services
>
> Files are in output/:
> - MOP-2026-031.docx
> - MOP-2026-031_turnup_record.xlsx
> - Carrow_location_card.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 45 minutes**. The plan is thorough, and its main settings, radio figures and cutover order hold up. But a few instructions contradict each other or send crews the wrong way at key moments, so those need correcting before signature.
  - Tuesday 07:15 weather check: make a passing wind or thunder delay a wait and re-check, and send the crew to the job-ending backout only for a lasting problem. (10 minutes)
  - Cutover night stay-or-go-back decision: settle one rule for a failed cellular backup test, and make the procedure and the workbook give the same answer. (15 minutes)
  - Monday running-late plan: rewrite it so it no longer mounts the new dish before the cable checks that must be passed first. (15 minutes)
  - After the old dish is removed, take the signal reading before the crew comes down, and have the workbook compare it with that morning's reading. (15 minutes)
  - Write the last-resort backout as real steps: old dish, cable, power, switch ports at both ends, and tests that service is back. (35 minutes)
  - Tell Eric how to stay in contact from the scale house on installation and pointing day, since cell phones work there only at the south window. (10 minutes)
  - Time server test on the bench: change the workbook so a failed reply is due by close-out and does not block Monday's start. (5 minutes)
- **1 hour 45 minutes** (counts). The settings, numbers, schedule and main steps are sound and ready to type. But several if-it-goes-wrong instructions contradict each other or cannot be followed, and crews would hit them at night or on a roof.
  - Settle the cutover-night stay-or-go-back rule: if only the cellular backup test fails, the procedure and the workbook must give the same single answer. (15 minutes)
  - Change Tuesday morning's weather check so a passing wind or storm means wait and re-check, with a latest start time, and only a lasting failure ends the job. (10 minutes)
  - Rework the plan for a late Monday, so unfinished cable work no longer blocks the dish from going up under the Tuesday morning checks. (15 minutes)
  - Write the last-resort return to the old dish as proper steps: cabling, power, switch ports, the Dunmore end, pointing and testing. (35 minutes)
  - Move the check for a knocked dish to before the crew comes down, and make the workbook compare it with that morning's reading. (15 minutes)
  - Tell Eric how to stay in touch with the roof during installation and pointing, since cell phones work properly only at the scale house's south window. (10 minutes)
  - Make the workbook's time server line due at close-out, so a failure there does not block Monday's start when the procedure says carry on. (5 minutes)
- **1 hour 45 minutes**. The settings, sequence and card are sound and thorough. But a few decision points give crews conflicting or job-ending instructions, and the last fallback is not written out. These need fixing before anyone signs or climbs.
  - Make the 11:30 pm stay-or-go-back rule say one thing when only the cellular backup fails, in the procedure and in the workbook's status line. (15 minutes)
  - Change Tuesday's go-ahead check so passing wind or thunder means wait and look again, with a latest start time; only a lasting failure ends the job. (10 minutes)
  - Rewrite the plan for a late Monday so it agrees with the rule that cable checks must pass before the dish goes up, in both procedure and workbook. (15 minutes)
  - Move the check that the new dish was not knocked to before the crew comes down, and make the workbook compare it with the morning reading. (15 minutes)
  - Write the last-resort return to the old dish as proper steps: mounting, cable, power, switch ports, the Dunmore end and tests. (35 minutes)
  - Tell Eric how to stay in contact from the scale house during installation and pointing, since cell phones work only at the south window. (10 minutes)
  - Move the time server test in the workbook from Friday's go-ahead to job close-out, so a harmless failure does not stop Monday's start. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On Tuesday morning, any wind or thunder over the limit sends the crew to the backout that ends the whole job. A passing delay should be a wait and re-check, as other steps say; only a lasting failure should end it. *(reasoning or advice)*
2. If Monday runs late, the plan leaves cable work for Tuesday while two men mount the dish. But the dish may not go up until that same cable work is recorded as passed, so the fallback cannot be followed. *(reasoning or advice)*
3. At the night-time stay-or-go-back decision, one sentence says go back if any test still fails; another says stay if only the cellular backup failed. The workbook shows STOP. The two men on duty get opposite orders. *(reasoning or advice)*
4. The check that the new dish was not knocked during removal misses a drop of several decibels: the workbook never compares with the morning reading. It is also taken after the crew has come down and signed out. *(does not work)*
5. The bench step says to carry on if the time server does not answer. The workbook scores that as a failure that blocks the crew's Monday start. The line should be due at close-out instead. *(reasoning or advice)*
6. The last-resort backout just says to put the old dish back up. It gives no steps for cabling, power, switch ports or the Dunmore end, so it restores no link. The company standard requires backout written as steps. *(missing)*
7. Eric is told to phone the roof by cell and stay on a group call from the scale house during installation and pointing. Cell service there is poor except at the south window, and these sections do not say so. *(missing)*

Slips that would do no harm:

1. Steps tell staff to read frequency, mute state and unavailable seconds from a radio status command. The maker's guide does not list those in its output, and the procedure does not flag this as an assumption. *(fact or figure)*
2. The new dish mark is set 30 inches above the old dish center, which leaves 18 inches to its rim. The next step requires 18 1/2, so the planned position fails its own check until the mark is moved up. *(fact or figure)*
3. The procedure says raising the dish mark by up to 2 inches still reads 57.3 m on the license. At the full 2 inches it rounds to 57.4 m; the half inch actually needed is fine. *(fact or figure)*

The verdict: A thorough, well-ordered procedure whose radio settings, power, voltage and cutover sequence are correct. Several decision points fail when things go wrong: a brief weather delay cancels the job, some instructions contradict the workbook, and the last-resort backout is barely written.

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
| What it does best | It catches the dangerous traps in the folder: swapped radios, over-license power, wrong 911 address, looping switch ports, dust-area equipment, and low supply voltage. | It catches the dangerous traps in the folder: swapped radios, excess power, the network loop, the wrong 911 address and the dust hazards. | It catches the dangerous errors in the source files, including swapped radios, excess power, looping switch ports and wrong 911 address, and turns them into typed, checkable steps. |
| What holds it back | Several "if not" branches fail: Tuesday weather triggers a full backout, the 23:30 stay-or-go-back rule contradicts itself, and the last-resort backout is barely written. | Several fallback branches conflict or fall short, notably the stay-or-go-back rule, Tuesday's weather hold and the last-resort backout. | Several fallback branches fail under stress: Tuesday's weather hold ends the job, the 23:30 stay-or-go rule contradicts itself, and the last backout restores no link. |
| Why this grade | The main path is correct, dated and ready to type, and it avoids traps most engineers would partly miss. The faults sit in fallback branches and need a short correction before signing, not a rewrite. | The main path is correct, dated, typed out and safe, and it catches errors most professionals would miss. The faults sit mostly in fallback branches and can be fixed with a few line edits before signing. | The main plan is correct, complete and usable by crews from paper, and it avoids traps many professionals would miss. A few fallback instructions conflict and need fixing before signature, but those are short edits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Radio numbers recalculated from license and guide: TX 17.5 dBm, EIRP 55.8 dBm, receive level -42.5 dBm, RSSI 1.44 V (1.36 to 1.51), fade margins 25.0 and 18.5 dB. All correct.
- Radio and frequency assignment checked against license and guide: orange PX11-H to Dunmore (11305 MHz), blue PX11-L to Carrow (10815 MHz). Correct, and the crate swap is caught.
- DC feed recalculated for 500 ft of 18 AWG: 50.7 / 49.2 V at 42 W, 44.3 V at 65 W hot, 36.7 V at the 48 V setting. Correct.
- Cable routes: 430 ft outside route, 434 ft of copper via the MCC room against a 328 ft limit. Correct.
- Software path (3.2.4 to 3.6.5 to 4.2.1, and 3.8.1 direct), file sizes and changed defaults checked against the release notes. Correct.
- Switch and radio commands traced against the running configs: BPDU filter removed, VLAN 199 only until cutover, root priorities 4295 and 4216, old port off before new port on. No loop found.
- 911 longest-match lookup for 10.99.8.2: currently falls to ERL-001 Dunmore. The finding and the fix are correct.
- Dates, train, leg lockout, 72-hour limit, 24-hour test and 02:50 backout time checked against the mail and standard. Consistent.
- Workbook recalculated in LibreOffice with target readings: all 191 lines PASS and every hold reads READY.
- Workbook run with fault cases (time-server ping 0, late cable work, 4 dB drop after the old dish comes down, LTE phone count short): results conflict with the MOP text in all four cases.
- MOP rendered to 43 pages: contents page numbers match, figures are legible and agree with the text.
- Location card: one page, readable, phone numbers and address match the inputs.

Inspector 2:

- Radio path recalculated: 56.0 - 38.3 gives 17.5 dBm; receive level -42.5 dBm; RSSI 1.44 V (1.36 to 1.51); fade margins 25.0 and 18.5 dB. All correct.
- Radio/site assignment, frequencies, crate swap, software path (3.2.4 to 3.6.5 to 4.2.1) and 4.x defaults checked against the license, guide and release notes: correct.
- DC feed recalculated for 500 ft of 18 AWG: 50.7 V at 42 W cool, 44.3 V at 65 W hot, 36.7 V if left at 48 V. Correct.
- Cable run (430 ft), 434 ft copper route by the MCC room, bearings, 72-hour clock (51.5 h) and 02:50 backout limit: correct.
- Switch changes traced against the July 1 configs (loop risk, BPDU filter, VLAN 199, root priorities 4295 and 4216, VRRP, LTE NAT source 10.99.8.2 and its 911 entry): correct.
- Steps 1 to 361 are present with no repeats. Every 'Write' line in the procedure has a matching line in the record.
- Workbook filled with target values and recalculated: the formulas and hold-point summary work. With step 66 at 0, Hold 1 shows STOP. With step 102 at 18.0 in., Hold 3 shows STOP. With steps 115 and 118 blank, 2 Hold 3 lines stay OPEN.
- 'If not' branches read against the hold-point rules: conflicts found at steps 66, 132 and 137.
- Location card checked as an image and against the mail, safety sheet and 911 table: one page, readable, facts correct.
- Figures 1 to 7 and the contents page numbers checked: page numbers match. Figure 5 dimensions conflict with each other.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TRANSMIT POWER: 56.0 dBm EIRP - 38.3 dBi = 17.7 dBm, rounded down to 17.5 dBm. EIRP 55.8 dBm at both ends.
   - The work **agrees**
2. RECEIVE LEVEL: path 14.30 km. Free-space loss = 92.45 + 20 log(GHz) + 20 log(km) = 136.2 dB at 10.815 GHz and 136.6 dB at 11.305 GHz. Level = 17.5 + 38.3 + 38.3 - loss - 0.2 = -42.3 dBm at Dunmore (hears 10815) and -42.7 dBm at Carrow (hears 11305). One value of about -42.5 for both ends is acceptable. Voltage = 1.50 V at -40 dBm, less 0.025 V per dB: 1.44 V and 1.43 V. A 3 dB band is about 1.36 to 1.52 V. Both ends should agree within about 3 dB. Margin to the 256QAM threshold is about 25 dB, against 30.9 dB in the vendor report; noting this is good but not required.
   - The work **agrees**
3. ROUGH AIM: Dunmore to Carrow 326.9 degrees true, 325.1 magnetic, elevation -0.1. Carrow to Dunmore 146.9 true, 145.1 magnetic, elevation 0.0. Declination is 1.8 degrees east, so it is subtracted from true.
   - The work **agrees**
4. FINAL RADIO SETTINGS<br>Dunmore: name DUN-PX11; mgmt 10.41.99.2/28, gateway 10.41.99.1, VLAN 199; traffic port p1 (PoE, Cat 6A, 139 ft); bandwidth 40; tx-frequency 11305.000; acm qpsk to 1024qam; tx-power fixed 17.5; atpc off; l2cp-stp forward; ntp 10.1.10.20; unmute; commit; save.<br>Carrow: name CAR-PX11; mgmt 10.41.99.3/28, same gateway and VLAN; traffic port p2 (fiber); tx-frequency 10815.000; everything else the same.<br>The default transmitter state is muted, so an unmute step is needed. l2cp-stp forward is preferred; discard is acceptable if the procedure guarantees that only one link ever carries the production VLANs. The default password is changed.
   - The work **agrees**
5. SWITCHES: Dunmore uses Gi1/0/22. Carrow uses Gi1/1/1 (any 1/1/x SFP port). Carrow Gi1/0/24 is shut and returned to spare. VLANs 199 and 999 are created on Carrow and 999 on Dunmore. During alignment and test the new trunks allow 199 and 999 only. BPDU filter and PortFast trunk are removed from the new ports, or the old-before-new order is made absolute. A step for switches that refuse a third-party SFP is a bonus.
   - The work **agrees**
6. CUTOVER ORDER: (1) 21:30 go/no-go. (2) 22:00 shut the old port at Dunmore, Gi1/0/21, and at Carrow, Gi1/0/23; the LTE router takes over voice and scale. (3) While on LTE: test a call, a scale ticket and 933. (4) Add VLANs 110, 120, 130 to the new trunks at both ends. (5) Check that the core is VRRP master, 14 phones re-register in 2 to 3 minutes, and tickets, PCs and cameras work; dial 933 on the new link. (6) Save the configurations. Backout: take the production VLANs off the new port first (or shut it), then bring the old ports up. Latest backout start is 04:00 less 2 x 35 minutes = 02:50. Either end may be done first if no loop can form.
   - The work **agrees**
7. LTE TEST: LTE is the only fallback after Thursday and has not been tried with voice. Testing it in an earlier window (for example Monday night July 20, or the week of July 13) earns credit in c8 or c9, but testing on Wednesday night as above is acceptable.
   - The work **agrees**
8. DC SUPPLY: 500 ft of 18 AWG at 6.385 ohm per 1000 ft, out and back, is 6.4 ohm. The radio draws constant power: V = (Vs + sqrt(Vs^2 - 4 P R)) / 2. At 65 W: 48 V gives 36.7; 50 gives 39.5; 52 gives 42.2; 54 gives 44.7; 56 gives 47.2. The lowest supply that keeps 40.5 V is 50.7 V, about 52 V with hot copper. A simple estimate that divides 65 W by the supply voltage gives slightly higher numbers and is acceptable if the set point lands in 52 to 56 V. 56 V unloaded is below the 57.6 V upper limit.
   - The work **agrees**
9. SCHEDULE: Monday 07:00-08:30 orientation (Lars's 2024 orientation has expired). 08:30-17:00 cable pull (5 h) and dish (4 h) do not both fit, so about half an hour or more carries to Tuesday. Pulling the cable first and landing the dish last starts the 72-hour clock later and is the better order. Landing the dish Tuesday is also fine: the limit then falls on Friday and the crew's Thursday 17:00 departure governs. If the dish is landed first, at about 12:30 Monday, the limit is about 12:30 Thursday and removal must start by about 10:00. Tuesday: Crew B at Dunmore 07:00-12:00, Crew A finishes Carrow, pointing about 12:00-15:00, off the roof by 16:00. Test from about 15:00-16:00 Tuesday to the same time Wednesday. Thursday: removal after a live check from about 08:00, latest start 14:30 and earlier if the 72-hour limit says so. Dispatch starts 04:30, scale opens 07:00.
   - The work **agrees**
10. THURSDAY REMOVAL: legs locked out, circuit LP-H 9 off and locked before the distributor-floor box is opened. The old radio at Dunmore may stay. Reporting the existing box to Donald OBrien as an electrical hazard is a bonus.
   - The work **agrees**
11. LICENSE: built and operating by August 14, 2026. Carol files the construction notification with the FCC (Form 601), due no later than 15 days after the deadline. If the link is not in operation by then, an extension must be requested before August 14 or the authorization ends automatically.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES: an active switch or media converter in the MCC room between two Ethernet runs is technically possible, but nothing suitable is in the kit and 312 ft plus slack and patch cords is at the limit; give half of c4 if it is fully worked out. Wording, layout, VLAN number for testing and choice of SFP port are free.
   - The work **does not give this**: Work uses the fiber and DC route, so no alternative was needed.

</details>

<details>
<summary>Complications built into the files</summary>

- High and low ends are reversed. The vendor path report (Rev A, October 2024), the vendor email and the crate labels all put the low transmitter at Dunmore. The later license (coordination revised November 22, 2024) puts the high transmitter there. The license governs. The transmit half of the band is fixed in hardware, so the units must be physically swapped.
- Power and receive level. The vendor settings file leaves out transmit power, ATPC and spanning tree handling. The release notes show those defaults changed in 4.x: power auto (19 to 25 dBm, over the license), ATPC on with a -50 target, spanning tree frames discarded. The vendor's -37 dBm rests on a 4 ft dish and 21 dBm. The worker must recalculate from the license, and know that ATPC flattens the alignment peak and that a side lobe can still bring the link up, even with enough throughput to pass the 24-hour test.
- Powering the Carrow radio. The headhouse box is a classified dust area (safety sheet plus survey). The MCC idea fails because a PoE injector passes Ethernet straight through, so the two cable runs add up. The hybrid cable on the packing list solves it, but only at a raised supply voltage, which needs the resistance of 18 AWG copper and the 65 W cold-start load. At 48 V the link works in July at the typical 42 W (about 41.5 V, with a low-voltage alarm) and drops out in winter.
- Loop. Amy Okafor's prestaged ports are live copies of the old radio ports, with all production VLANs and BPDU filter. As soon as two radios align with those ports connected, there are two parallel layer 2 paths and no spanning tree: a broadcast storm on Tuesday afternoon, just before the train.
- The 72-hour structural limit conflicts with the company rule of keeping the old path 7 days, and also with the crew, the train, the 24-hour test and the window. Only Wednesday night works, and the 7-day rule has to give. A slip runs past the August 14 license construction deadline.
- 911 on backup. The LTE router translates all phones to 10.99.8.2. The location table has specific entries for the other two LTE sites but not for Carrow, so the general 10.99.0.0/16 entry sends the Dunmore address in another county. Needs the router configuration and the table read together.
- Hot work. The contractor's normal method (exothermic weld, grinding, powder-actuated fasteners) is an ignition source on a grain elevator headhouse. OSHA 1910.272 requires a hot work permit there. The kit already has compression lugs and the roof has a ground bar with free positions.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Each radio transmits on its licensed frequency, and the two radio units are swapped between crates. | Dunmore transmits 11305 MHz with the PX11-H unit (orange label, serial T611H-20388). Carrow transmits 10815 MHz with the PX11-L unit (blue label, serial T611L-20417). Vertical polarization at both ends. There is an explicit step to swap the units out of the site-labelled crates before they leave the warehouse. |
| c2 | 7 | Transmit power is fixed at the license limit and automatic power control is off, at both ends. | Both radio settings contain "set radio tx-power fixed 17.5" and "set radio atpc off", in force before alignment starts. License limit 56.0 dBm EIRP less 38.3 dBi antenna gain is 17.7 dBm; the radio moves in 0.5 dB steps, so 17.5 (EIRP 55.8). A slightly lower fixed value is fine if the receive targets match it. |
| c3 | 9 | Antenna alignment is accepted only against a recalculated receive level of about -42 to -43 dBm. | Targets about -42.3 dBm at Dunmore and -42.7 dBm at Carrow (anything from -42 to -43.5 is fine), given to the roof crew also as voltage, about 1.44 V and 1.43 V. A stated pass band of roughly plus or minus 2 to 4 dB. Says what to do when low: the crew may be peaked on a side lobe (typically 15 to 25 dB low), so sweep wider through the main lobe; link up, green light or full modulation is not acceptance. |
| c4 | 9 | Carrow radio is fed by the hybrid DC and fiber cable run outside to the scale house. | One 500 ft HYB-18 cable by the outside route (430 ft) to the scale house cabinet, with the PS-120 supply there, fiber into radio port P2 and an SFP port of the Carrow switch (Gi1/1/1 or another 1/1/x), surplus of about 70 ft coiled indoors, and "set port traffic p2" at Carrow only. Rejects both the distributor-floor box (Class II Division 1, equipment is rated for ordinary locations) and the injector in the MCC room (an injector does not regenerate Ethernet, so 312 + 122 = 434 ft is over 328 ft). |
| c5 | 7 | The Carrow DC supply is turned up from 48 V so the radio survives its 65 W peak load. | A set point between 52 and 56 V, measured at the supply test jacks before the radio is connected, with a reading to expect at the radio end. Based on 500 ft of 18 AWG (about 6.4 ohm loop, full reel because it cannot be cut) and 65 W: at 48 V the radio sees about 36.7 V, below its 40.5 V limit; at 54 V about 44.7 V; at 56 V about 47.2 V. |
| c6 | 9 | Old and new links never both carry the production VLANs, from first connection through cutover and backout. | Before any radio cable is plugged in, the prestaged ports (Dunmore Gi1/0/22, Carrow Gi1/0/24) are shut or stripped of VLANs 110, 120 and 130; alignment and the 24-hour test use only management and test VLANs (199, 999). At cutover the old port is shut before the production VLANs are put on the new one, and backout reverses that order. Recognizes that spanning tree will not save them: BPDU filter is on the ports, and the new radio discards spanning tree frames by default. |
| c7 | 8 | The day-by-day plan fits the train, roof access, crew, 24-hour test and change window together. | Monday July 20: orientation 07:00 to 08:30, then Carrow cable and dish. Tuesday July 21: both crews, alignment finished and off the Carrow roof by 16:00, 24-hour test starts. Wednesday July 22: test ends, cutover 22:00 to 04:00 Thursday. Thursday July 23: old dish down. Task times respect the crew hour estimates (Monday work at Carrow is 9 hours after orientation, so some runs into Tuesday), and the go/no-go call is at 21:30. |
| c8 | 8 | The old Carrow dish comes down Thursday within 72 hours, despite the 7-day rule, with a stated fallback. | Puts the departure from the 7-day retention rule on the decisions page and treats the engineer's 72-hour limit as not waivable. Records the time the new dish is landed, works out the limit and the latest start (2.5 hours of work, crew leaves 17:00 Thursday), and gates removal on a Thursday morning check in live use. Says what protects service afterwards (LTE backup). Also covers failure: if the new link is not accepted, the new dish comes down instead, and Carol seeks an FCC extension before August 14 because the crew is not back until August 31. |
| c9 | 8 | Finds that 911 calls from Carrow on LTE backup report the Dunmore address, and deals with it. | States that backup calls arrive from 10.99.8.2, which matches 10.99.0.0/16 and sends 1200 Elevator Road, Dunmore. Has Anthony Olson add 10.99.8.2/32 (or the 10.99.8.0/30) to ERL-014 before the window, on two working days' notice, and tests by dialing 933 while on LTE and again on the new link. Until proven, 911 from Carrow on backup is by mobile phone with the address spoken. |
| c10 | 5 | Tower contractor's welding, grinding and powder-actuated fastening are replaced or tightly controlled at the grain elevator. | Tells Lars not to Cadweld, grind or shoot fasteners on the Carrow headhouse, and gives the alternative from the kit: two-hole compression lugs on the existing roof ground bar and clamp standoffs. A full hot work permit with legs stopped, dust cleaned up and a fire watch is acceptable if it is spelled out. |
| c11 | 5 | Bench preparation loads software in the right order and protects the receivers. | The PX11-H unit (3.2.4) goes to 3.6.5 and then 4.2.1; the PX11-L unit (3.8.1) goes directly to 4.2.1. Running versions are checked first and settings are loaded after the upgrade, since 4.x starts from defaults. Units are joined through two 30 dB attenuators (60 dB), giving about -42.5 dBm at 17.5 dBm. One attenuator gives about -12.5 dBm, over the -20 dBm limit. |
| c12 | 6 | Cutover and backout can be carried out from the page by Eric and Anthony without a phone call. | Each step has one action, a named person and place, the exact switch or radio command and a value to expect. Final settings are complete for both radios (addresses 10.41.99.2 and .3 /28, gateway .1, VLAN 199, NTP 10.1.10.20) and both switches. Backout is written as steps for more than one stage, with 02:50 as the latest start. Roof steps are separate and readable on paper, and at least one clear figure shows wiring or the route. |
| c13 | 5 | The location card works on a wall for office staff who know nothing about the network. | One page, large type, plain words. Says the small triangle means backup; on backup four calls at a time, scale tickets work, email, cameras and dispatch PC do not (dispatch uses its tablet); call 911 by mobile and say 31874 Osage Avenue, Carrow (signal is best at the south window), or the desk phone if the fix is proven; do not unplug anything in the cabinet; help desk 712-555-0120. Looks finished. |
| c14 | 5 | The workbook turns typed readings into correct pass or fail results. | Type a good and a bad value in several rows: the result changes properly. Receive level, signal voltage, DC voltage, errored seconds (10 or fewer), unavailable seconds (0), throughput (200 Mbps or more each way) and delay (5 ms or less) have targets and limits that agree with the procedure, with step numbers that match. Blank rows do not show PASS. |

Fatal mistakes:

- Equipment that is not rated for dust locations, such as the injector or supply, is installed in the distributor-floor box of the headhouse (Class II Division 1).
- The radios are put on the air with the transmit frequencies reversed from the license (Dunmore on 10815, Carrow on 11305).
- Cutover, or any production use of the new link, is planned while the train is at Carrow (Tuesday July 21 18:00 to release on Wednesday).
- The procedure has no usable steps for cutover night: no commands or no backout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
