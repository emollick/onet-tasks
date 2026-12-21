# Motorize six hand-cranked drainage gates

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16479

> **O\*NET task:** Upgrade the design of existing devices by adding mechatronic elements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a solar-powered motor retrofit for six existing hand-cranked drainage gates, with calculations, wiring and mounting drawings, and a memo to the customer's engineer. |
|:---|:---|
| Employer (invented) | Comite Gate & Flume Works, Baton Rouge, LA |
| To hand over | PDF memo (6 pages max), Excel calculation workbook, 11x17 PDF drawing set with parts list |
| Time a person needs from scratch | **76 hours** (three estimates: 76, 76, 80) |
| Left for a person after the AI | **70 minutes**, so 98.5% of a person's time is saved (three judges: 60 minutes, 70 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ff4-motorize** · Thursday, December 10, 2026
>
> **Karen Little** 8:14 AM  
> morning! ok so the Fountain Fork job is yours. six of our old 540 hand-crank gates, the District wants to run them from the office. Guadalupe's letter is in the folder and her numbered list is what we get held to
>
> **Karen Little** 8:15 AM  
> need the upgrade design: which actuator on which gate, how it mounts, what happens to the existing operators, stems etc, what gets set to what, and the solar/battery/wiring at each site
>
> **Mason Banks** 8:21 AM  
> Guadalupe is great, just be straight with her. She reads everything 🙂 and Svetlana REALLY wants one spare on the shelf
>
> **Tammy Day** 8:26 AM  
> torque csv + my notes are in there. sorry about the wasp nest
>
> **Minh Reed** 8:33 AM  
> my parts list is in there too, use what's on it if you can. Panel shop has a hole in January so I'd like to build off your sheets. If you draw one site fully make it Main Outfall, the others are the same thing or less
>
> **Karen Little** 8:40 AM  
> yes good. so three things please:
> 1. memo, PDF, 6 pages max. addressed to me but I'm going to forward it to Guadalupe so write it so she can act on it. what we're doing at each gate, why, anything she's not getting exactly as asked
> 2. the calcs, Excel, live formulas so Hassan can check them. include one settings table per gate that Tammy can take to the field
> 3. drawing set, PDF, 11x17. power one-line, panel + actuator wiring for Main Outfall with terminal numbers, how the thing is supposed to behave (commands, interlocks, alarms), and the mounting arrangement for each kind of gate with whatever mods you're calling for. plus a parts list, all sites
>
> **Karen Little** 8:41 AM  
> no pricing, Mason's doing that after. and no RTU code, just say what it has to do
>
> **Minh Reed** 8:44 AM  
> oh and actuators are 7-9 weeks so Mason orders off the parts list basically the day you're done. option codes pls
>
> **Karen Little** 8:52 AM  
> Friday the 18th ok? I'm out Monday and Tuesday so if something's unclear pick something sensible and write it down. also there's a stage log from the 2024 storm at Main Outfall that Svetlana sent, no idea if you need it
>
> **Mason Banks** 8:55 AM  
> thank you thank you 🙏

Files that came with it ([all of them as text](inputs-as-text.md)):

- [540\_gate\_schedule\_job\_11-0238.xlsx](inputs/540_gate_schedule_job_11-0238.xlsx) · Excel workbook, 9 KB
- [ES-114\_Rev3\_stem\_sizing.docx](inputs/ES-114_Rev3_stem_sizing.docx) · Word document, 37 KB
- [FF4-26-07\_District\_scope\_letter.pdf](inputs/FF4-26-07_District_scope_letter.pdf) · PDF, 4 KB
- [Halvorsen\_DQ-24\_catalog\_RevF.pdf](inputs/Halvorsen_DQ-24_catalog_RevF.pdf) · PDF, 8 KB
- [MO\_stage\_Sept2024\_storm.csv](inputs/MO_stage_Sept2024_storm.csv) · CSV table, 18 KB
- [OM-540\_RevC\_extract.pdf](inputs/OM-540_RevC_extract.pdf) · PDF, 5 KB
- [Yazzie\_survey\_26-118.pdf](inputs/Yazzie_survey_26-118.pdf) · PDF, 5 KB
- [field\_notes\_TDay\_Oct2026.docx](inputs/field_notes_TDay_Oct2026.docx) · Word document, 37 KB
- [field\_torque\_log\_Oct2026.csv](inputs/field_torque_log_Oct2026.csv) · CSV table, 35 KB
- [remote\_power\_parts\_MR.xlsx](inputs/remote_power_parts_MR.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FF4-26-07\_calcs.xlsx](output/FF4-26-07_calcs.xlsx) · Excel workbook, 177 KB
- [FF4-26-07\_drawing\_set\_RevA.pdf](output/FF4-26-07_drawing_set_RevA.pdf) · PDF, 147 KB
- [FF4-26-07\_memo.pdf](output/FF4-26-07_memo.pdf) · PDF, 156 KB

FF4-26-07\_drawing\_set\_RevA.pdf (the first 1 of 13 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="FF4-26-07_drawing_set_RevA.pdf, page 1" width="420"></a>

FF4-26-07\_memo.pdf (the first 1 of 4 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="FF4-26-07_memo.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Karen, the memo (4 pages), the calcs workbook and the drawing set (13 sheets, 11x17, parts list on B-1 and B-2) are ready. Nobody has checked them yet. Hassan should go through the calcs before you forward the memo to Guadalupe.
>
> **The design**
> - **Actuator:** one model fits all six gates, the Halvorsen DQ60-60 with low-power, submersible and geared-handwheel options. Svetlana gets her one spare. It fits any gate, with a four-screw base swap for Fork Lateral.
> - **Power:** every site gets the same kit, two 200 W panels and four batteries.
> - **MO-1 takes 12 minutes, not 10.** This is the one item in Guadalupe's letter we miss. Nothing in the catalog does it in 10 with the gearboxes and stems we have. The memo has deviation wording she can use.
> - **CR-1 and BC-1 need new, larger stems.** BC-1's stem is also bent.
> - **MO-2 has no stem guide today.** It shouldn't be forced closed by hand, and it can't run on a motor until the new guide is in.
>
> **Before the memo goes out**
> 1. **AWWA C561:** I used its motor-stall rule for stems from memory, because there was no copy in the folder. It is why CR-1 needs a new stem, so Hassan should read it against our copy. Section 7 of the memo says the calcs are unchecked and the rule is from memory. Update that once he's done.
> 2. **Memo "From" line and drawing title blocks:** I left the names blank.
>
> **For the others**
> - **Mason:** order the actuators now: two DQ60-60/A/LSG, five DQ60-60/B/LSG and one loose base A. Hold only the Fork Lateral drive-nut thread, including the one in the loose base.
> - **Tammy:** that hold needs a photo of a Fork Lateral stem to confirm a left-hand thread. It also needs a tape measure of how far the stem stands above the yoke with the gate closed. Her settings sheets are the "Set" tabs in the workbook.
> - **Minh:** a few parts aren't on your list and are marked on B-2. The RTU terminal numbers weren't in the folder, so its points are shown by function. Confirm actuator terminals 14 and 15 with Halvorsen before wiring.
>
> **What I assumed**
> - If the radio link drops during a move, the gate stops after 30 seconds, which is how I read her item 1.2. The memo asks whether she would rather a close already under way finishes.
> - The 2011 elevations are on an older datum, so I shifted them using the November survey. After the shift, four of the six operators sit below her flood line, which is why every actuator is submersible.
> - The storm log didn't change any sizes. I used it to show what MO-1's extra two minutes cost: under a quarter inch of water.
>
> Files are in output/:
> - FF4-26-07_memo.pdf
> - FF4-26-07_calcs.xlsx
> - FF4-26-07_drawing_set_RevA.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The design, parts list and wiring are sound and orders can go out. But one gate's retry can overrun its motor, its flood warning comes too late, and the client isn't told plainly about limits on hand operation.
  - Stop gate MO-1's automatic retry from running the motor past its 15-minute limit, on the behaviour drawing and wherever the memo and settings mention it. (20 minutes)
  - Tell the District in the memo that MO-1 cannot be hand-operated once its platform floods, and that two padlocked handwheels need a key, and ask it to accept both. (20 minutes)
  - Change the MO-1 drawing's "close before" water level from elevation 13 to the platform level, about 11.3, and use the same figure in the memo. (10 minutes)
  - Turn round the four battery symbols on the power drawing and mark plus and minus, so the panel shop is not given conflicting polarity. (10 minutes)
- **70 minutes** (counts). The design is sound, complete and open about MO-1 being slow. But one automatic sequence can overrun a motor, a flood instruction comes too late, and the client memo claims hand operation is fully met when it is not.
  - Stop gate MO-1's automatic reopen-and-retry from running the motor past the maker's 15-minute limit, and correct the control sheets and memo to match. (20 minutes)
  - Tell the District in the memo that MO-1 cannot be cranked by hand once its platform floods, and that two sites need a padlock key, as exceptions to accept. (15 minutes)
  - Change the MO-1 drawing note so the gate is closed before water reaches its platform, near elevation 11.3, not elevation 13. (10 minutes)
  - Turn round the four battery symbols on the power drawing and mark plus and minus, since the panel shop builds from these sheets. (10 minutes)
  - Check the stem-strength rule quoted from memory against the company's copy of the standard, then update the memo's caveat before it goes to the District. (15 minutes)
- **85 minutes**. The design, equipment choices and parts list are sound and complete. But the client memo hides one flood-time exception she asked to hear about, one motor sequence breaks the maker's limit, and a key rule is unverified.
  - Tell the District in the memo that MO-1 cannot be hand-cranked once its platform floods, and correct the drawing's close-before water level from 13 to platform level. (30 minutes)
  - Change MO-1's automatic reopen-and-retry so the motor cannot run past the maker's 15-minute limit, on the behaviour drawing and in the memo. (20 minutes)
  - Check the stem-strength rule, which was used from memory, against the actual C561 standard, then update the memo's note saying it is unverified. (25 minutes)
  - Turn round the four battery symbols on the power drawing and mark plus and minus, so the panel shop is not given conflicting sheets. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If gate MO-1 hits debris while closing, it automatically reopens a foot and closes again. That can run the motor 16.8 minutes, past the maker's 15-minute limit. It needs a cooling wait, a run-time cut-off or no automatic retry. *(reasoning or advice)*
2. The memo tells the District that hand operation is met at every gate. A drawing note admits nobody can reach MO-1's handwheel once its platform floods. The District asked to be told of such exceptions, so the memo should say so. *(missing)*
3. The drawing says to close MO-1 before the water reaches elevation 13 so the handwheel can be reached. Survey silt marks put the platform near 11.3, so it would already be under well over a foot of water. The trigger should be platform level. *(reasoning or advice)*
4. On the power drawing the four battery symbols are drawn backwards, with the positive side facing the negative bus. This contradicts the wire list on a sheet the panel shop will build from. The symbols should be turned round and marked + and -. *(fact or figure)*

Slips that would do no harm:

1. The MO-2 drawing says the new stem guide may sit up to 86 inches above the pin and still pass. The workbook's limit is 85.74 inches, and 86 just fails. It should say 85; the recommended 67 to 70 inches is fine. *(fact or figure)*
2. The memo marks hand operation 'Met' at Cane Row Road and Burden Cut, yet padlocks those handwheels so crews must bring a key. The District asked for nothing beyond what is at the gate. It should be offered as an exception to accept. *(reasoning or advice)*

The verdict: The actuator, stem, battery and cable choices are sound, well supported and ready to check. Before release, fix MO-1's retry, which overruns its motor limit, tell the District that MO-1's handwheel is lost in a flood, and correct the reversed battery symbols.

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
| What it does best | It sizes every gate from the October field tests, catching the bent stem, missing guide, weak stems and outdated elevations that others would miss. | It sizes one actuator for all six gates from field torque data, catching the bent stem, missing guide, old elevation datum and motor-stall load. | Sizes one actuator for all six gates from the field-test friction, catching the bent stem, the missing guide, the old elevation datum and stall loads. |
| What holds it back | The memo says hand operation is met everywhere, though MO-1's handwheel is unreachable in a flood and the closing trigger given is too late. | At MO-1 the automatic retry can overrun the motor's 15-minute limit, and the memo hides that its handwheel is unreachable in a flood. | The memo calls hand operation met everywhere, though MO-1's handwheel is unreachable in a flood, and the drawing's close-by water level is too high. |
| Why this grade | The main choices are right, well explained and ready to order from. The faults, including reversed battery symbols and a retry that can overrun the motor, are quick corrections in a set marked for checking. | The main choices are sound, orderable and honestly explained, and it catches hidden problems many engineers would miss. The retry logic, battery symbols and flood-access wording need correcting, but these are quick fixes at the checking stage. | The main design choices hold up, the parts can be ordered, and the one missed requirement is stated openly. The retry logic, flood access note and battery symbols need correcting, but these are quick fixes at the planned check. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted thread and disc friction from all 10 October torque runs. Matches the Friction tab: dry thread 0.19-0.20, greased 0.12, running 0.32-0.36, first pull 0.58-0.62.
- Recalculated thrust, torque, 80% rule, stroke time, hand pull, stall thrust and buckling for all six gates. All match GateCalc.
- Tested whether any catalog model, gearbox and stem moves MO-1 in 10 min. None passes, so the 12 min deviation is right.
- Checked the datum shifts, flange and sill elevations and flood margins against the survey. Correct.
- Recalculated battery use, December refill and starting volts for each site. Correct (worst margin 0.28 V at MO-2).
- Compared the workbook torque log with the csv: no mismatches. No error cells in the workbook.
- Recalculated the 2024 storm figures: crest 13.29, 0.54 ft/h, about 42 h over the MO-1 flange, 6.8 ft head. All match.
- Checked parts list quantities and cable lengths against the drawings and survey routes. They agree.
- Traced the E-2 ladder to the E-3 field wiring and the catalog terminals. Consistent.
- Looked at all 13 drawing sheets at full size. The battery symbols on E-1 are reversed.
- Added up motor run time for the closing retry sequence on C-1. MO-1 goes over the 15 min duty.
- Checked the MO-2 guide height range on M-4. The 67 in position passes, the stated 86 in upper limit just fails.

Inspector 2:

- Refitted disc and thread friction from the October torque CSV: 0.32 to 0.36 running, about 0.60 first pull, 0.20 dry thread, 0.12 greased. Matches the Friction tab; the TorqueLog copy matches the CSV on all 500 rows.
- Recomputed torque, stroke time, stall thrust, buckling and KL/r for all six gates. Matches GateCalc, and the new stems at CR-1 and BC-1 hold up.
- Checked the Selection grid for MO-1 with every stem, gearbox and actuator. No combination gives 10 minutes, so the 12 minute deviation is sound.
- Checked the NGVD29 to NAVD88 shift and flange heights against the survey. Correct: four operators are below the 100-year stage plus 1 ft.
- Rechecked battery use, December recovery and starting voltage drop. 50 to 70 Ah used of 136 usable, 2.4 to 6.6 days to refill, 0.28 V least margin. All agree.
- Rechecked the 2024 storm figures: crest 13.29 ft, 0.54 ft/h fastest rise, 42 h submergence, 6.8 ft head. All agree with the log.
- Traced terminals between E-2, E-3 and the Halvorsen terminal list. Consistent, with the 14/15 assumption flagged.
- Checked parts list quantities and cable lengths against the sheets and survey routes. Consistent.
- Added up motor run time for the automatic close-retry at each gate against the 15 minute duty. MO-1 fails at 16.8 min; the others pass.
- Compared each 'Met' in the memo with the District letter and the drawings. Item 1.2 is overstated.
- Looked at 12 of the 13 drawing sheets as images and read the text of all 13. No unreadable or clashing content found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Torque T = F x K / (12 x gear ratio x 0.90); no gearing or 0.90 at FL. K is the ES-114 thread formula. Just off the seat, opening load = friction + weight and closing load = friction - weight, with the same K. So friction F = W(To+Tc)/(To-Tc) and K = To/(F+W). Results from the CSV: as-found stem friction about 0.20 (K = 0.184 in for 1-1/2, 0.210 for 1-3/4, 0.235 for 2, 0.261 for 2-1/4); after grease about 0.12 (K = 0.126, 0.141, 0.157, 0.172). Gate friction: FL-1 .35, FL-2 .36, CR-1 .335, BC-1 .33, MO-1 .325, MO-2 .335. Breakaway is 1.70 to 1.77 times running friction on long-closed gates and only 1.1 on those moved the day before.
   - The work **agrees**
2. DESIGN-HEAD RESULTS (friction lb / weight lb / opening torque with 1.75 breakaway / same divided by 0.8 as the catalog requires, lb-ft): FL-1 1,261/500/41/52; FL-2 1,297/500/43/54; CR-1 with 1-3/4 stem 2,257/725/45/57; BC-1 with 1-3/4 stem 2,224/725/45/56; MO-1 2,535/1,180/46/57; MO-2 1,881/955/46/57. All are within the DQ60's 60. Closing torque required is only about 10 to 15 lb-ft. Using ES-114 book values gives about 17 to 20 lb-ft at opening, which wrongly points to DQ30.
   - The work **agrees**
3. STALL CHECK, DQ60, 96 lb-ft, greased (thrust / x1.25 / stem capacity / yoke, lb): FL 9,150/11,440/16,800/15,000 OK. CR-1 and BC-1 existing 1-1/2 stem 16,470/20,590/10,260/19,000 FAIL; 1-3/4 stem 14,670/18,340/21,500/19,000 OK; 2 in stem passes strength but needs 63 to 64 lb-ft against 60, FAIL. MO-1 18,050/22,570/46,400/24,000 OK. MO-2 13,220/16,530/10,420 unguided FAIL; 27,900 with a guide at 66 in OK; yoke 21,000 OK. Conclusions are the same at x1.0 and x1.25. A worker who insists on a safety factor of 2 at stall will find no listed combination passes and should say so; credit that if 1-3/4 is still chosen. A torque-limit-only check passes the CR-1 stem (trip thrust about 4,100 to 5,100 lb): that is the common incomplete answer and earns partial credit on c2 and none on c3 for CR-1.
   - The work **agrees**
4. DQ120: at FL direct, stall thrust is about 21,700 lb, above stem and yoke. Its 228 lb-ft stall also exceeds the gearboxes' 110 lb-ft input rating. At MO-1 with a 2:1 box it would take 8 minutes but stall at 28,600 lb on a 24,000 lb yoke. DQ60 with 2:1 at MO-1 needs 69 lb-ft before margin, so it cannot do it. Adding a 2:1 box at FL with DQ60 also fails (16,470 lb, or 20,590 with x1.25, against a 15,000 lb yoke).
   - The work **agrees**
5. STROKE TIMES at 60 rpm: FL 2.4 min, CR-1 and BC-1 6.4, MO-1 12.0, MO-2 8.0. At 36 rpm CR-1 is 10.7 and MO-2 13.3, so 60 rpm is needed. DQ60-36 at Fork Lateral would work but breaks the single-spare preference.
   - The work **agrees**
6. GUIDE AT MO-2: the stem block top reaches 60 + 4 = 64 in above the closed pin position; the guide is 3 in thick, so its center is at 66 in or more. Upper bound about 85 in (x1.25 stall; slenderness 200 is 86.5 in). At 66 in it is about elevation 12.7 ft NAVD88, above winter water, so no underwater work. The stem swaps at CR-1 and BC-1 follow OM-540 section 7.2 and are also above water.
   - The work **agrees**
7. POWER, Main Outfall: idle = 0.28 + 0.02 + 2 x 0.03 = 0.36 A, 43 Ah in 120 h. Motors: 61 Ah if 46 A is assumed throughout, about 21 Ah using the part-load table. Total 64 to 105 Ah; divided by 0.80 and 0.85 = 94 to 154 Ah. One 100 Ah string is too small and sags to 21.8 V, so two strings. PV for 10-day recharge in December: 3.6 h x 71% = 2.56 h gives about 236 to 300 W, so 2 x 200 W. Burden Cut: 1.98 h gives about 254 to 281 W, again 2 x 200 W. Fork Lateral and Cane Row need about 160 to 175 W; one module would do, but the common kit is preferred. Standard electronics with heaters: 2.26 A idle, 430 to 490 Ah and 1,300 W or more. Standard electronics without heaters: 207 to 267 Ah and about 600 W or more, also too big.
   - The work **agrees**
8. CABLE: voltage drop = 78 A x 2 x length x resistance. With ordinary 75 C table values, MO-2 (112 ft) is 2.69 V on 1 AWG, which fails, and 2.13 V on 1/0. MO-1 (95 ft) is 2.28 V on 1 AWG and passes; 2 AWG fails at 2.88 V. Cane Row 6 AWG or larger, FL-1 4 (6 is marginal), FL-2 4, Burden Cut 2 AWG (4 is marginal). Larger is fine.
   - The work **agrees**
9. FLOOD DATUM: add -1.14 (FL), -1.02 (CR), -1.09 (BC), -1.31 (MO) to the 2011 elevations. Unconverted, FL (19.30 against 19.1) and MO-2 (17.50 against 17.0) wrongly appear to pass. CR-1 and BC-1 pass narrowly; option S there is still sensible for one common spare. Panel bottoms must be at or above FL 19.1, CR 21.3, BC 20.4, MO 17.0 ft NAVD88.
   - The work **agrees**
10. STORM LOG: largest rise about 0.54 ft in an hour; largest difference across the gate about 4.2 ft, under the 5 ft design figure.
   - The work **agrees**
11. HANDWHEEL: option G brings breakaway pull to about 20 to 23 lb but triples the turns (MO-1 about 2,160, roughly an hour). A good memo mentions this.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES: a properly rated mechanical torque limiter or shear device protecting the existing CR-1 stem, if its setting is worked out (it must still pass about 50 lb-ft at the actuator for opening, so it must act lower in closing) and it is flagged as not a listed part; full c3 credit only if that conflict is solved. One module at the sunny sites. DQ60-36 at Fork Lateral with the spare issue stated. Hard-wired rather than Modbus commands, if the RTU's 4 relay outputs are not exceeded or an expansion is listed.
   - The work **does not give this**: Lists optional alternatives; the work chose new stems and one common kit, so none was needed.

</details>

<details>
<summary>Complications built into the files</summary>

- Field torque was measured at less than design head, on dry stems, and only FL-2, CR-1 and MO-1 show long-closed breakaway (dates are in the field notes, torque in the CSV, weights in the schedule). ES-114's 0.25 and 0.15 are for new gates and give under half the true torque. A professional separates gate friction from weight by comparing opening and closing torque, scales friction with head, and applies breakaway to all gates.
- ES-114 covers hand gates only, and its stem check passes all but MO-2. The letter requires AWWA C561, and good practice checks motorized stems for stalled-motor thrust (normally x1.25). Thrust is greatest with a freshly greased stem; torque demand is greatest with a dry one. This fails the stems at CR-1 and BC-1.
- The usual cure, a stem guide, cannot be used on self-contained gates because the disc travels through that space, and on MO-2 it cannot go at mid-length. At CR-1 and BC-1 a bigger stem raises torque, so only 1-3/4 in works.
- The 10-minute stroke, the MO-1 yoke rating and the one-model preference cannot all be met. The right choice is to give up 2 minutes at MO-1, tell the customer and show it does no harm.
- BC-1's torque spike comes from a bent stem (CSV shape plus field note). It should be repaired, not covered with a larger actuator.
- The actuator's idle electronics and the heater recommended for humid climates use far more energy than moving the gates. They do not fit the pole and cabinet limits, so low-power units and another moisture measure are needed. Main Outfall's long cable run also governs on starting current.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Opening torque per gate comes from the field data, raised to design head and including first-pull breakaway. | Required torque at the actuator, before margin, within about 10% of: FL-1 41, FL-2 43, CR-1 45, BC-1 45 (both with a 1-3/4 stem; 40 and 39 with the existing stem), MO-1 46, MO-2 46 lb-ft. A breakaway factor of about 1.7 to 1.8 on gate friction, read from FL-2, CR-1 and MO-1, is also applied to FL-1, BC-1 and MO-2, which had been moved the day before the test. |
| c2 | 10 | Stem and yoke are checked against the thrust of a stalled motor, with a greased stem. | Uses the catalog locked-rotor torque (96 lb-ft for DQ60), not just running torque or the torque limit, and the low 'after grease' friction (about 0.12), because less friction means more thrust. Thrusts near: FL 9,150 lb; CR-1/BC-1 16,500 with the existing stem; MO-1 18,050; MO-2 13,200. Compares these, normally times 1.25, with buckling capacity and yoke rating. |
| c3 | 11 | CR-1 and BC-1 both get a 1-3/4 in stem, with reasons larger and smaller sizes fail. | Calls for RS-175-540 (1-3/4-4) at both gates. Shows the existing 1-1/2 stem buckles at about 10,300 lb, below the 16,500 lb stall thrust; a guide cannot be fitted because the disc rises through that space; and a 2 in stem needs about 63 lb-ft with margin, over the DQ60's 60. New capacity is about 21,500 lb. |
| c4 | 9 | MO-2 gets a stem guide, placed where the rising gate cannot hit it. | One SG-2 guide centered roughly 66 to 85 in above the stem pin's closed position (equal to 23 to 42 in below the lift nut). Reason: the stem block top rises to 64 in. Unguided, the 108 in stem has slenderness about 250 (limit 200) and capacity about 10,400 lb against 13,200 stall. |
| c5 | 7 | One actuator model is selected for all six gates, with correct gearing, base and option codes. | DQ60-60 at all six. Existing 2:1 and 3:1 gearboxes kept at CR-1, BC-1, MO-1 and MO-2; direct mount, base A, at FL-1 and FL-2; base B elsewhere. Options L, S and G (geared handwheel, since 1:1 needs about 55 to 61 lb pull). Explains why DQ30 is too small and DQ120 overloads stems, yokes or gearbox input. |
| c6 | 8 | The memo tells the customer MO-1 takes 12 minutes, not 10, and recommends accepting it. | States 720 turns at 60 rpm = 12.0 minutes, 2 minutes over item 1.1, and asks for a written deviation. Explains that the faster route (DQ120 with a 2:1 box) puts about 28,600 lb stall thrust on a 24,000 lb yoke. Supports it with the storm log: the water rose at most about 0.5 ft per hour, so 2 minutes is about 0.2 in. |
| c7 | 5 | BC-1's mid-travel torque spike is diagnosed as a bent stem and repaired, not sized for. | Links the peak (about 34 lb-ft at 28 to 36 in, both directions, not cured by grease) with the stem cover moving in a circle, and concludes the stem is bent. Replaces it, re-tests after, and leaves the spike out of the sizing torque. |
| c8 | 8 | Power design sees that idle draw, not motor running, decides it, and fits the standard pole and cabinet. | Low-power option L, heaters not run continuously (off, or fed only from surplus charge), with moisture handled another way such as sealed option S. Main Outfall use over 120 hours is 64 to 105 Ah, giving two strings of B-100 (200 Ah) and two 200 W modules. Shows standard electronics with heaters would need over 400 Ah and 1,300 W there, beyond the limits. |
| c9 | 6 | Main Outfall power cable is sized for starting current over the full out-and-back length. | Uses 78 A and 190 ft / 224 ft of conductor, with about 2.6 V allowed (23.0 V weak battery less 20.4 V minimum). Gets 1/0 AWG for MO-2 and 1 AWG or 1/0 for MO-1 (1 AWG for MO-2 is acceptable only if cold-copper resistance is stated). Shows a junction box stepping down to 6 AWG at the actuator. |
| c10 | 6 | Settings table gives each gate separate open and close torque limits, and stops closing on position. | All gates: opening limit about 50 to 60 lb-ft, closing limit clearly lower, about 24 to 40. Closing stops on POSITION, changed from the factory TORQUE setting, with the seal pressed only 1/8 to 1/4 in. Full-travel actuator turns: FL 144, CR-1 and BC-1 384, MO-1 720, MO-2 480. |
| c11 | 4 | Operator elevations are converted to the survey's datum before the flood check. | Operator flanges in NAVD88: FL 18.16, CR-1 21.38, BC-1 20.51, MO-1 13.59, MO-2 16.19 ft. Finds that Fork Lateral (needs 19.1) and Main Outfall (needs 17.0) fail the one-foot rule, so submersible option S is required there. |
| c12 | 5 | A panel shop could build the Main Outfall panel from the wiring sheet without asking questions. | Shows both actuators by catalog terminal number: power 1/2, RS-485 41/42/43, wake 31/32 from RTU relays, and ESD and INTERLOCK inputs wired so an open circuit stops movement. Shows a fuse at the battery, a breaker per actuator, surge protection on power and data, and grounding. RTU points fit the 4 relay outputs. |
| c13 | 5 | Described behavior covers the real hazards of unattended, remotely started gates. | Includes at least four of: the two gates at a site never start together; horn or beacon before remote movement; padlockable local/off/remote; gate stays put on lost communication; torque trip stops the gate and alarms with no endless automatic retries; MO-1 rests about 60 minutes between full strokes (15-minute motor rating); low-battery alarm or lockout. |
| c14 | 5 | Mounting drawings show a fabricator what changes on each kind of gate. | Clear, scaled or dimensioned sheets for the direct-mount, geared and deep-set gates, showing actuator, adapter part number, new or existing stem, stem cover, and the MO-2 guide with its dimension. Text is legible at 11x17, nothing overlaps, and parts and tags match the memo, workbook and parts list. |

Fatal mistakes:

- Selects an actuator that cannot open the gates after a long closure (for example DQ30 on the existing arrangement), from new-gate book friction.
- Specifies DQ120 actuators on the existing stems and yokes, so that a jammed gate would buckle the stem or overload the yoke.
- Parts list, workbook and drawings call for different actuators or stems, so the order could not safely be placed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
