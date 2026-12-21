# Integrate one-touch shred truck control requirements

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16430

> **O\*NET task:** Develop or integrate control feature requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine separate control features into one tested-to requirement set for a one-key work mode on shred trucks built on three different chassis. |
|:---|:---|
| Employer (invented) | Miami Valley Mobile Equipment, Dayton, OH |
| To hand over | Excel requirements workbook and two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 44) |
| Left for a person after the AI | **1 hour 50 minutes**, so 95.6% of a person's time is saved (three judges: 1 hour 42 minutes, 1 hour 50 minutes, 2 hours 25 minutes) |
| Mistakes that matter | **10**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Miami Valley Mobile Equipment, Dayton**  
> **Notes: one-touch Work Mode kickoff, Thursday, December 10, 2026**  
> Typed up by Kelly Medina  
> In the room: Sandra Coleman, Austin Vega, Kai Martinez, Zachary Estrada, Roger Sullivan, Svetlana King, me
>
> Where we are:
>
> - Olentangy Secure Shred bought 24 MRS-28 shred trucks on three different chassis. They want one key that does everything: PTO, engine speed, shredder, standby between carts, shut down at the end.
> - Today that's a pile of separate features, each written by a different person at a different time. Nobody has ever put them in one place and checked that they get along.
> - Maxine Sanders at Olentangy sent their requirements (rev C). Sandra wants those met, or a straight answer on why not.
> - Austin's group starts coding right after the review. Hardware is on order and locked, so this is software and dealer settings only.
>
> **Action item (this one's yours):** pull it all together into one requirement set for the One-Touch Work Mode feature, covering all three chassis, that Austin can code from and Svetlana can test to. Real numbers in it, please, not TBDs.
>
> What we need back:
>
> 1. **Excel workbook (.xlsx)** with the full requirement set, laid out the way ENG-STD-012 says. Every one of the 4.6 requirements has to land somewhere, even if it's "gone, and here's why." Same for Olentangy's list.
> 2. **Memo to Sandra (.docx), two pages tops.** The calls you made, why, what has to be set at the dealers, and anything Maxine needs to sign off on. Sandra will take it into the call with Maxine, so write it so she can.
>
> Due end of day Wednesday, December 16. Review is Thursday morning.
>
> Everything we've got is in the folder: Olentangy's requirements, the 4.6 set, the chassis book pages Zach pulled, Kai's hydraulic data, the load and I/O list, Svetlana's CAN logs from the three demo trucks and her rundown test, Roger's field log, the email from Brightwell on the controller, and the standard.
>
> If you have to make an assumption, make it, write it down and keep going. Thanks!
>
> Kelly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CAN\_log\_A\_Corwin\_D041.csv](inputs/CAN_log_A_Corwin_D041.csv) · CSV table, 460 KB
- [CAN\_log\_B\_Halvorsen\_D043.csv](inputs/CAN_log_B_Halvorsen_D043.csv) · CSV table, 646 KB
- [CAN\_log\_C\_Tanabe\_D044.csv](inputs/CAN_log_C_Tanabe_D044.csv) · CSV table, 241 KB
- [Chassis\_Body\_Builder\_Extracts\_MY27.pdf](inputs/Chassis_Body_Builder_Extracts_MY27.pdf) · PDF, 17 KB
- [ELEC-2806\_Loads\_and\_IO.xlsx](inputs/ELEC-2806_Loads_and_IO.xlsx) · Excel workbook, 9 KB
- [ENG-STD-012\_Control\_Feature\_Requirements.docx](inputs/ENG-STD-012_Control_Feature_Requirements.docx) · Word document, 37 KB
- [Field\_Service\_Log\_MRS-28.xlsx](inputs/Field_Service_Log_MRS-28.xlsx) · Excel workbook, 11 KB
- [HYD-2811\_Driveline\_and\_Hydraulic\_Data.xlsx](inputs/HYD-2811_Driveline_and_Hydraulic_Data.xlsx) · Excel workbook, 9 KB
- [MRS-28\_Control\_Requirements\_v4.6.xlsx](inputs/MRS-28_Control_Requirements_v4.6.xlsx) · Excel workbook, 12 KB
- [OSS-FR-26-04\_revC\_Work\_Mode\_Requirements.pdf](inputs/OSS-FR-26-04_revC_Work_Mode_Requirements.pdf) · PDF, 7 KB
- [RE\_BX-32\_timing\_and\_SL-2\_door\_lock.eml](inputs/RE_BX-32_timing_and_SL-2_door_lock.eml) · email, 3 KB
- [TR-2644\_Rotor\_Rundown\_Test.docx](inputs/TR-2644_Rotor_Rundown_Test.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Coleman\_OneTouch\_Work\_Mode.docx](output/Memo_Coleman_OneTouch_Work_Mode.docx) · Word document, 40 KB
- [OTW\_Requirement\_Set\_MRS-28.xlsx](output/OTW_Requirement_Set_MRS-28.xlsx) · Excel workbook, 81 KB

Memo\_Coleman\_OneTouch\_Work\_Mode.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Coleman_OneTouch_Work_Mode.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Coleman_OneTouch_Work_Mode.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kelly,
>
> The requirement workbook and the two-page memo to Sandra are done. One key can run a whole stop on all three chassis with the hardware already on order. By design, 20 of Olentangy's 24 items are met. The numbers are calculated from our data and the chassis books; no truck has run this yet.
>
> **The workbook** has the six ENG-STD-012 tabs, plus a trace of Olentangy's list, dealer settings and assumptions, and the calculations.
> - It holds 127 requirements, with real values for each chassis.
> - All 78 of the 4.6 requirements are placed: 23 kept, 34 changed, 10 merged and 11 retired, each with a reason.
>
> **Maxine needs to answer four things in writing before software release:**
> 1. **Tanabe shredding rate:** 4,104 lb/h instead of 4,200 on the five trucks, at all hours. Going faster would break her 78 dB(A) permit limit. If she refuses, the memo gives a fallback.
> 2. **Restart after a jam:** the driver holds the lift lever for one second. The shredder does not start because the door closed.
> 3. **DPF cleaning:** it gets done at the depot the night the message shows.
> 4. **Tanabe dash cleaning switch:** it needs a written driver rule, because we can't block that switch.
>
> **The only dealer programming** is the three speed presets on the five Tanabes: 900, 1,580 and 1,640 rpm, by mid-February.
>
> **To settle before Austin codes:**
> - **Zach:** does the E-stop wiring (drawing E-1107, not in the folder) leave the work lights and the Halvorsen regeneration block powered? Can the spare pins be used without a harness change?
> - **Kai:** can hot oil stand 10 minutes in Standby without the cooler fans? I assumed yes.
> - **Austin:** check the CAN bit positions I used against SAE J1939-71. That wasn't in the folder either.
>
> **Please raise this with Sandra separately; it isn't in the memo because she is taking that to Maxine.** Trucks running 4.6 today have safety problems:
> - On Tanabe, the shredder can run with the parking brake off (the demo log, FS-1314 and FS-1389).
> - On any chassis, the display can say OK TO OPEN while the rotor is still turning.
> - On any chassis, closing the hopper door can restart the shredder.
>
> I'd act on those now, not wait for this release.
>
> The memo's "From" line is blank for you to fill in.
>
> Files are in output/:
> - OTW_Requirement_Set_MRS-28.xlsx
> - Memo_Coleman_OneTouch_Work_Mode.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 42 minutes**. The set is complete, well reasoned and mostly right. But a few rules would be coded wrongly, one could restart the cutters unintentionally, and the customer would be signing a shredding rate higher than the trucks are tested to.
  - Ask the customer to accept the rate the trucks will actually be tested to, 4,060 lb/h (about 3.3% short), and correct it in the memo and workbook. (12 minutes)
  - Change the restart rule so the driver must release the lift lever and press it again before the shredder can start after a STOP. (10 minutes)
  - Name the controller output that raises and lowers the lift, or record it as an open question for the wiring and hydraulics engineers before coding. (15 minutes)
  - Rewrite the shutdown and lift-lowering rules so the 6-second cut-off starts after the lift is parked, and list the modes where lowering is off. (15 minutes)
  - Make depot filter cleaning run to completion rather than stop when the lamp goes out, and let the cooling fans run if the oil is hot. (20 minutes)
  - Give the Tanabe its own filter warning, because it must be cleaned within about three engine hours and cannot always wait until tonight. (7 minutes)
  - Tell the customer that the Tanabes still rely on drivers using a dash switch correctly, and correct the '20 of 24 met' count in the memo and workbook. (10 minutes)
  - Narrow the allowed speed ranges so nobody can pick a setting that misses the shredding rate or the battery-charging rule. (10 minutes)
  - Add one line to the memo telling the customer that work lights go off 110 seconds after hydraulic power ends. (3 minutes)
- **1 hour 50 minutes** (counts). The engineering is thorough and the main decisions are sound. But a few rules would be coded as written and could restart cutters unexpectedly or leave filters uncleaned, and the customer would approve a figure the test does not guarantee.
  - Require the driver to release the lift lever and press it again before the shredder restarts, so lowering a cart after STOP cannot start the cutters. (10 minutes)
  - Make depot filter cleaning run until it is really finished, not until the warning lamp goes out, and let the cooling fans run when oil is hot. (30 minutes)
  - State the 4,060 lb/h acceptance floor, about 3.3% short, in the approval request to the customer, in both the memo and the workbook. (10 minutes)
  - Fix the conflicting shutdown timers so the 6-second power cut-off starts only after the raised lift and packer are parked. (10 minutes)
  - Flag that no controller output is listed for raising or lowering the lift, ask the engineers how it is blocked, and list the modes where lowering is off. (20 minutes)
  - Give the five Tanabes their own filter warning, saying to clean within about three engine hours instead of "tonight". (10 minutes)
  - Tighten the permitted speed ranges for the Tanabe and Halvorsen, so a change inside them cannot miss the shredding rate or battery-charging rule. (10 minutes)
  - Stop marking the customer's dash-switch ban as fully met on the Tanabes, and correct the "20 of 24" count in the memo, workbook and cover message. (10 minutes)
- **2 hours 25 minutes**. The engineering is sound and nearly complete, but programmers would code directly from it. A few rules conflict or could start the cutters unintentionally, and the customer would be asked to approve the wrong shredding rate.
  - Change the restart rule so the driver must release the lift lever and press again, because holding it while lowering a cart can start the cutters. (15 minutes)
  - Settle the clash between two shutdown timers, so hydraulic power is not cut after 6 seconds while a raised lift is still coming down. (15 minutes)
  - Correct the customer approval request to state the 4,060 lb/h the test accepts on the five Tanabes, not 4,104, and fix the shortfall and time-per-ton figures. (15 minutes)
  - Rewrite the depot filter-cleaning rule so it runs until cleaning finishes, not until the lamp goes out, and let the cooling fans run when oil is hot. (30 minutes)
  - Give the Tanabe its own filter warning saying clean within about three engine hours, since the current message tells every driver to wait until tonight. (10 minutes)
  - List the modes where lowering the lift is switched off, so the written rule and its test agree with the modes table. (15 minutes)
  - Ask the wiring and software engineers which output blocks lift raising separately from lowering, and record it as an open question, since none is listed. (15 minutes)
  - Narrow the allowed speed ranges for the Tanabe working speed and Halvorsen standby speed, because their low ends miss the shredding-rate and battery-charging limits. (15 minutes)
  - Stop claiming the dash-switch ban is fully met on the Tanabes, correct the 20-of-24 count everywhere, and add the work-light switch-off to the customer points. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The customer is asked to approve 4,104 lb/h on the five Tanabes, but the acceptance test passes trucks at 4,060. The request should state that floor, about 140 lb/h (3.3%) short, so no accepted truck misses what she signed. *(fact or figure)*
2. Two shutdown rules conflict. One keeps hydraulic power on for up to 30 seconds so a raised lift can come down; the other cuts it after 6 seconds. The 6-second limit should start after the lift is parked. *(reasoning or advice)*
3. After a STOP, the lever that lowers a cart also restarts the shredder if held one second once the lift is down. A driver who keeps holding starts the cutters unintentionally. A release and fresh press should be required. *(reasoning or advice)*
4. Depot filter cleaning ends as soon as the warning lamp goes out. The lamp goes out just below 80% soot, so cleaning can be cut short with the filter still nearly full. It should run until the cleaning finishes. *(reasoning or advice)*
5. When the exhaust filter lamp lights, every truck says to clean it 'TONIGHT'. The Tanabe manual allows only about three engine hours, so a lamp early in a shift cannot wait. The Tanabe needs its own message. *(reasoning or advice)*
6. The rule for lowering the lift says it works in every powered mode except emergency stop. The modes table switches it off in most shutdowns and during depot cleaning. The rule should list those exceptions so it can be coded and tested. *(reasoning or advice)*
7. The workbook says speeds may be changed within the listed ranges without rechecking. The Tanabe's low end gives only about 3,845 lb/h, and the Halvorsen's low standby end misses the 110% alternator rule with fans on. *(fact or figure)*
8. The customer's ban on functions that rely on a driver remembering a dash switch is marked as met. On the five Tanabes, filter cleaning and site safety both depend on correct use of one, so the '20 of 24 met' count is overstated. *(reasoning or advice)*
9. Cooling fans are forced off during depot filter cleaning, even with hot oil. The Corwin runs its pump for up to 45 minutes then, and the hydraulic data calls for fans above 150 F. The alternator has power to run them. *(reasoning or advice)*
10. The rules block lift raising separately from lowering, but no controller output is named for either, and the wiring list shows none. The interface tab claims to be complete; this should have been raised as an open question. *(missing)*

Slips that would do no harm:

1. The workbook says to tell the customer that work lights switch off 110 seconds after hydraulic power ends. The memo for that call leaves it out. *(missing)*
2. The memo says the slower Tanabe rate costs 'about a minute per ton'. Against the 4,200 lb/h the customer asked for, it is about 40 seconds; the minute is against a faster optional setting. *(fact or figure)*
3. The customer table says the hopper door is free 4.5 seconds after STOP. That is only the timer; the workbook's own calculation gives 4.7 seconds, still inside the 5.0 limit. *(fact or figure)*

The verdict: A thorough, well-sourced requirement set with sound speeds, pin choices and safety decisions, and a clear two-page memo. Before coding, it needs fixes to conflicting shutdown and lift rules, an unintended restart path, depot cleaning logic, and the Tanabe rate the customer is asked to approve.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds the real root causes across three chassis and turns them into testable requirements with calculated values, tracing every old and customer item. | It finds the hidden conflicts between three chassis, the hydraulics and the customer's list, and settles each with a real, sourced number and test. | It resolves the hard conflicts across three chassis with sourced numbers, testable requirements and a memo Sandra can take straight into the customer call. |
| What holds it back | Several rules clash or misfire at the edges, such as the 6-second versus 30-second shutdown and filter cleaning that stops too early. | Some control rules clash or misfire, notably the shutdown timers, early end to filter cleaning and lever restart, and Maxine is not told the 4,060 lb/h floor. | Several control rules need fixing before coding, notably the held lever that can restart the cutters and the clashing shutdown timers. |
| Why this grade | It resolves the hard conflicts on noise, clutch wear, batteries, door safety and filters with real numbers, and gives Sandra a usable memo. The rule errors need fixing at review, but most professionals would leave more. | It gives programmers and testers a nearly complete, numbered rulebook and gives Sandra a memo she can use on the call. Several rules need correcting at Thursday's review, but most engineers would miss more than this. | It covers everything asked, with real values and clear customer decisions. Some shutdown, restart and filter-cleaning rules are flawed, and the Tanabe rate request understates the shortfall, but a review would catch these and they are quick to correct. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Working speeds recomputed from HYD-2811 (60 gpm, 0.94 efficiency): 1,409 / 1,207 / 1,617 rpm needed. 4,249 / 4,244 / 4,104 lb/h at the chosen speeds. Agrees.
- Noise interpolated at top of speed tolerance: 76.9 / 75.6 / 77.9 dB(A). Agrees.
- Standby electrical balance recomputed: 120 / 114 / 126% with lights on and fans off. Halvorsen with fans on and lights off is 110.4%. Agrees at the nominal speed.
- Start and catch-up times recomputed: 10.5 / 8.6 / 10.4 s and 5.4 / 5.5 / 6.9 s. Agrees.
- Three CAN logs decoded: Corwin held 1,050 rpm with 700 requested, Halvorsen about 1,132 rpm at full feed against 1,285 requested, Tanabe SPN 70 = 11 throughout. The cited evidence is right.
- Field-log counts checked (7 clutch, 7 surging, 8 DPF, 4 P1, 5 slow Halvorsen tickets). All correct.
- Legacy disposition: all 78 rows present, text matches 4.6, counts 23/34/10/11 correct, cross-references resolve.
- Requirement format: 127 rows, one 'shall' in each, every named parameter used is defined.
- Allowed ranges in Parameters tested at their ends: two fail the set's own limits.
- ENDING, lift and depot-regen rows compared with each other and with the Modes tab: contradictions found.
- Memo page images checked: two pages, readable, all requested topics covered.

Inspector 2:

- Recomputed engine speed for 60 gpm (1,409 / 1,208 / 1,617 rpm), rates at the chosen speeds (4,249 / 4,244 / 4,104 lb/h) and P1 speed limits: all match
- Recomputed sound at top of speed tolerance (76.9 / 75.6 / 77.9 dB(A)) from the TR-2639 points: matches
- Rebuilt the standby load from ELEC-2806 and the hot alternator output: 120% / 114% / 126% is right
- Rebuilt the start, catch-up and door-lock time budgets: 10.5 / 8.6 / 10.4 s, 5.4 / 5.5 / 6.9 s and 4.7 s are right
- Decoded all three CAN logs: SPN 70 = 11 on Tanabe, 1,050 rpm held against 700 requested on Corwin, about 1,132 rpm under load on Halvorsen, TSC1 at 10 ms. The work's readings are right
- Checked field-log counts (7 clutches, 7 surging, 8 blocked DPF, 5 slow Halvorsen, 4 pump failures): all right
- Checked the TSC1 byte (CD), CM1 ID and the bit positions against J1939-71 as I know it: right
- Checked legacy coverage: all 78 rows present with wording unchanged, 23 / 34 / 10 / 11 split right, cross-references resolve both ways
- Checked the 127 rows: one 'shall' each, every parameter name used is defined
- Checked the allowed ranges in Parameters against the work's own limits: two ranges fail
- Checked mode exits and fault logic against the chassis book text: the depot regeneration exit and the lift-lower row have problems
- Looked at both memo pages and sample workbook pages: readable, and the memo is within two pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WORKING SPEED. Pump speed for 60 gpm (4,200 lb/h divided by 70) at 2,750 psi and 180 F oil, efficiency 0.94: 60 x 231 / (7.93 x 0.94) = 1,859 pump rpm. Pump limit 2,100. Divide by PTO ratio for engine rpm. Corwin (1.32): 1,409 to 1,591, noise limit reached at 1,560, with 15 rpm tolerance 1,424 to 1,545; keep 1,450. Halvorsen (1.54): 1,207 to 1,364, noise limit 1,442, with 10 rpm tolerance 1,217 to 1,354; keep 1,285 with SPN 696 = 11b. Tanabe (1.15): 1,617 to 1,826, noise limit 1,600, so no common speed. 1,640 rpm gives 60.9 gpm, 4,260 lb/h, 78.5 dB(A). 1,580 rpm gives 58.6 gpm, 4,104 lb/h (2.3% short), 77.8 dB(A). Keeping the old 1,650 by day is acceptable.
   - The work **agrees**
2. TSC1 BYTE 1. C1 hex = 11 00 00 01: speed control mode 01, SPN 696 = 00, priority 00. Required: SPN 696 = 11, for example CD hex with the same priority (also ED hex with medium priority). These values come from SAE J1939-71. In the Halvorsen log the request is 1,285, the engine runs near 1,240 empty and 1,131 at full feed.
   - The work **agrees**
3. STANDBY. Body load 102 A with fans (24 A), 78 A without. Required hot output is 1.1 x (body + chassis). Fans on: Corwin 138.6 A = 976 rpm, Halvorsen 140.8 A = 1,036 rpm, Tanabe 146.3 A = 978 rpm, all over 950. Fans off: Corwin 112.2 A = 791 rpm, Halvorsen 114.4 A = 842 rpm, Tanabe 119.9 A = 781 rpm. Other limits: Corwin at least 850 (below that the engine shuts down after 5 minutes, which explains three tickets, and the customer wants 10 minutes). Halvorsen below 880 (excluded band 880 to 980). Tanabe at least about 865 to get back to speed in time. Suggested values: Corwin 900, Halvorsen 860, Tanabe 920. Above 150 F oil the fans are needed. Good answers hold working speed until oil is below 150 F, or use a speed above the fans-on figure (about 1,050 on Halvorsen) as a CR-05 deviation. A worker may note that the 10 A of heated cameras is off in warm weather, which lets Corwin and Tanabe run fans at about 900 to 935; that is acceptable. A Halvorsen Standby above 980 rpm with a customer deviation and a full load calculation earns half.
   - The work **differs, and the work is right**: Speeds fit. Fans stay off up to 10 min with lights on; reasoned, tested, flagged to Kai, 190 F backstop.
4. START SEQUENCE. Corwin worst case is about 12 s at 150 rpm/s and all chassis fit within 15 s if ramps are inside the limits. PTO engagement limits: Corwin 900, Halvorsen 1,000, Tanabe 1,000 (refused above).
   - The work **agrees**
5. RETURN FROM STANDBY. Shortest clamp to paper 7.4 s; minus 2.0 s rotor spin-up, 0.1 s controller, 0.3 s engine = 5.0 s. The shredder may start 25 rpm below working speed (SHR-02). Corwin 900 to 1,425 in 5.0 s = 105 rpm/s minimum, 200 maximum. Halvorsen 100 minimum (to cross the excluded band) to 125 maximum. Tanabe (1,615 - 865) / 150 = 5.0 s; without the 25 rpm allowance Standby must be 890 or more. From the old 750 it fails. If the worker runs 1,580 rpm all day, Standby from 805 rpm is enough. A design that starts the rotor during the ramp is acceptable if the timing is shown.
   - The work **agrees**
6. REGENERATION. Halvorsen 1,500 x 1.54 = 2,310 pump rpm. Auto parked regeneration starts 60 s after the park brake is set, so inhibit from brake set is best. Tanabe needs no inhibit output, since it does not regenerate in remote PTO or by itself when parked; a driver prompt is enough. The depots are the customer's own paved lots, so CR-13 does not bar regeneration there.
   - The work **agrees**
7. DOOR. Longest rundown 3.42 s (empty, hot). Reach 762 mm at the usual 1,600 to 2,000 mm/s hand or walking speed takes 0.4 to 0.5 s. With 8 pulses per turn, no pulse for 1.0 s means under 7.5 rpm. A 4.0 s timer plus no pulses for the last 1.0 s plus 0.1 s stays under 5.0 s. If pulses continue, stay locked and set a fault. The bolt is spring-locked, so loss of power leaves it locked.
   - The work **agrees**
8. PARK BRAKE. SPN 70 is bits 3 and 4 of CCVS1 byte 1: 00 not set, 01 set, 10 error, 11 not available. Logs: Corwin F7 (set), Halvorsen F3 then F7 at 6.1 s, Tanabe FF all the way although the brake was pulled at 9 s. Two tickets match.
   - The work **agrees**
9. PINS. Corwin: DO-14 to C-41, DO-15 lock, DI-21 lock contact, regeneration inhibit over CM1. Halvorsen: DO-14 to J3-14, DO-15 lock, DI-21 contact. Tanabe: DO-15 lock, DI-21 contact, DI-22 from B-12, existing DO-09 and DO-10 for presets. Other pin assignments are fine if they fit. The one-touch key is K1, K6 or K7 on the keypad.
   - The work **agrees**
10. DEVIATIONS FOR MAXINE SANDERS: CR-03 on five Tanabes in quiet hours and at Quiet sites; CR-12 automatic restart; CR-05 when oil is hot, if the chosen approach needs it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Halvorsen speed sag. Chassis book 3.2 says the default governor loses 12% under load and that SPN 696 selects the steady one, in words only. The CAN log shows TSC1 byte C1 = 00b in that field. Together with the pump data this explains the 'slow shredding' tickets. Raising the request instead needs 1,372 rpm or more, which breaks the 1,364 rpm pump limit. A professional changes the two bits.
- Tanabe has no speed that meets both the noise permit and the shredding rate. HYD-2811 (pump, ratio, noise) and the customer's M and C classes must be read together. A professional uses two presets and asks for a small written deviation in quiet hours. That uses up the presets, so warm-up and boost must share.
- Standby speed. Load list, design rule, chassis alternator tables, the 950 rpm customer cap, the Halvorsen excluded band, the Corwin idle shutdown at targets below 850 rpm and the Tanabe fixed ramp all bear on it. The old 700 rpm causes the surging tickets. Only shedding the cooler fans makes it work, and then hot oil needs an answer.
- Corwin cold fast idle. Cold idle of 1,050 rpm is above the 900 rpm clutch limit and TSC1 cannot lower it. Technicians blamed drivers, but all seven tickets are December to February, before about 7 a.m. Pin C-41 cancels fast idle.
- DPF regeneration. Without inhibit the Halvorsen overspeeds the pump (four failures before bulletin SB-25-07). With permanent inhibit it derates (eight tickets after). The customer also bans regeneration on its customers' property and routes are too slow to regenerate on the road. A professional inhibits automatically at stops and schedules it at the depot.
- Signals that look safe when they are missing. The Tanabe park brake status is always 'not available', which the old rule treats as fine, and a dead rotor sensor reads 0 rpm, which the old display calls OK TO OPEN. A professional requires positive proof in both places, locks the door, and refuses the automatic restart the customer asked for.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Halvorsen full-feed speed sag is traced to the TSC1 setting and fixed there, not by raising speed. | States that TSC1 parameter SPN 696 (speed control conditions) must be sent as 11b, 'stability optimized, PTO driveline', on Halvorsen so the engine holds speed under load. Says the present software sends 00b (first TSC1 byte is C1 in the log), so speed falls about 12%, from 1,285 to about 1,131 rpm, giving about 56 gpm against the 60 needed. Working speed stays between 1,217 and 1,354 rpm (1,285 is fine). |
| c2 | 10 | Tanabe noise and shredding-rate conflict is found, sized and settled without breaking the noise limit. | Shows no single speed works: 60 gpm needs at least 1,617 rpm (about 1,632 with the 15 rpm tolerance), while 78.0 dB(A) is reached at 1,600 rpm (about 1,585 with tolerance). Keeps noise as fixed (class M). Uses a day preset of about 1,640 (accept 1,630 to 1,700) and a quiet preset of about 1,580 (accept 1,540 to 1,590) for nights and Quiet sites. States the quiet shortfall, about 4,100 lb/h or 2 to 3% under 4,200, and asks Maxine Sanders for written approval. Says how quiet is selected. |
| c3 | 11 | Standby speed is set per chassis from alternator output, with oil cooler fans off and hot oil dealt with. | Standby body load is 102 A, or 78 A with the two cooler fans off; adds chassis load of 24, 26 or 31 A and the 10% margin. Shows that with fans on every chassis needs more than the 950 rpm allowed, so fans are shed. Speeds: Corwin 850 to 950, Halvorsen 842 to 879 (below the 880 to 980 excluded band), Tanabe 865 to 950. Work lights, cameras and scanner stay on. Also says what happens when oil is above 150 F and fans are needed, such as delaying Standby or using a higher speed with customer approval. |
| c4 | 8 | Corwin cold-start PTO clutch damage is traced to fast idle and designed out. | States that on cold mornings the Corwin idles at 1,050 rpm, above the 900 rpm engagement limit, and that a 700 rpm TSC1 request cannot pull it down. Requires pin C-41 to be energized first and the PTO solenoid to wait until measured engine speed is at or below 900 rpm, replacing the fixed 1.0 s delay and the 1,200 rpm block. Best answers hold C-41 on for the whole session and cite the log (PTO on at 13 s at about 1,050 rpm) or the seven winter clutch tickets. |
| c5 | 10 | DPF regeneration is kept off customer sites and out of PTO operation, yet still gets done. | Halvorsen: controller drives J3-14 to inhibit by itself from park brake set (or within 60 s), because parked regeneration runs 1,500 rpm = 2,310 pump rpm against a 2,100 limit. Corwin: inhibit also needed in PTO operation, through CM1 SPN 3695 or pin C-38. Inhibit is released for driving. On the DPF lamp the driver is told to regenerate at the depot, PTO off, before derating, since 22 mph routes seldom reach the 40 mph needed. Withdraws the 'leave dash switch ON' bulletin SB-25-07. |
| c6 | 9 | Tanabe is found to send no park brake status, and work is allowed only on a confirmed 'set'. | States that the Tanabe sends SPN 70 as 11b, not available, throughout the log (first CCVS1 byte FF, against F7 when set on the other two), so the 4.6 rule 'blocked when status reads released' never blocks. Uses the air pressure switch on pin B-12 wired to a spare input (ground = set). Changes the rule on all chassis so that only a positive 'set' (01b or grounded pin) permits work, and released, error, not available or lost message all block. |
| c7 | 9 | Hopper door stays locked until the rotor has stopped, and a dead speed sensor cannot release it. | Requires the SL-2 bolt to stay locked until stopped, since the rotor coasts up to 3.42 s and the cutters (30 in away) can be reached in about half a second. Release needs both a minimum time after stop of at least 3.5 s (about 4.0 is ideal) and no speed pulses, with the shredder valve off. States that zero pulses alone is not proof, as a failed sensor reads 0 rpm. Total is within the customer's 5.0 s. Lock contact must confirm locked before the shredder starts. |
| c8 | 5 | Automatic restart on door closing is refused, with a practical alternative and a request for deviation. | Retires GD-04 and declines CR-12 as written: closing the door, resetting an E-stop or restoring power never starts the shredder. A deliberate key or button press is needed. Offers something easy, such as PTO kept engaged and a single key press to resume. Lists CR-12 as a deviation for Maxine Sanders, with mandatory CR-10 or general machine safety practice as the reason. |
| c9 | 7 | Return from Standby starts at cart clamp, with ramp rates that fit each chassis. | Moves the trigger from lift top limit (DI-09, only 1.4 s before paper) to clamp closed (DI-07, 7.4 s before). Shows the budget: 7.4 less 2.0 rotor spin-up less about 0.4 response leaves about 5.0 s. Replaces 250 rpm/s with Corwin at most 200 and enough to make it (about 105 or more for 900 to 1,450), Halvorsen 100 to 125, Tanabe fixed 150. Tanabe Standby is high enough to make it (about 865 or more for 1,640). |
| c10 | 6 | One rule decides between competing engine speed requests, with limits that no request can exceed. | Replaces 'most recent request wins' (ESC-07) and 'boost overrides all' (LVB-03) with a defined order. Limits always win over requests: PTO engagement speed, pump maximum, the excluded band, and release on stop, brake or fault. Low-voltage boost and warm-up cannot raise speed while the PTO is engaging (1,100 is above the 900 and 1,000 limits). Every feature that asks for engine speed is placed in the order. |
| c11 | 5 | New signals fit the spare pins, and Tanabe functions fit its three engine speed presets. | Pin plan uses no more than DO-14, DO-15, DI-21 and DI-22 as new pins on any chassis. Example: Corwin C-41, lock, lock contact; Halvorsen J3-14, lock, lock contact; Tanabe lock, lock contact, B-12. Tanabe presets are Standby, day and quiet, and warm-up and low-voltage boost are mapped onto one of them or dropped, since 1,100 rpm is no longer available. Preset values are listed for the dealer. |
| c12 | 4 | All 78 version 4.6 requirements and all 24 customer requirements are accounted for correctly. | Every one of the 78 rows has an outcome, and every CR-01 to CR-24 is traced or marked as a deviation. These are changed or retired, not kept: PTO-04, PTO-05, ESC-03, ESC-04, ESC-06, ESC-07, AID-01, AID-02, AID-04, AID-07, LVB-03, LVB-05, SHR-08, GD-03, GD-04, IL-02, RGN-01. |
| c13 | 4 | Ten requirement rows picked at random could each be tested as written. | At least nine of ten state one behavior with a trigger, a value or named parameter that is filled in, a time or tolerance where it matters, and a pass criterion a tester could use. No contradictions between the Requirements, Parameters and Modes tabs. Every mode has an exit and a fault response. |
| c14 | 3 | The memo lets Sandra Coleman run the customer call without opening the workbook. | Within two pages. Opens with the decisions. Separates what Maxine Sanders must approve (at least the quiet-hours rate and CR-12) from what dealers must set (Tanabe Preset 1, 2 and 3 with rpm values, before mid-February). Every number agrees with the workbook. |

Fatal mistakes:

- Sets any normal working speed that drives the shredder pump above its 2,100 rpm limit (above 1,590 rpm on Corwin, 1,363 on Halvorsen, 1,826 on Tanabe).
- Removes the hopper door interlock altogether, so that the shredder may run with the door open.
- Covers only one or two of the three chassis, or leaves the main speeds and times as TBD, so that software cannot be coded from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
