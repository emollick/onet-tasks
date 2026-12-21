# Write the TG-2 hardware functional specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Computer Hardware Engineers](../README.md) › demanding assignment for O\*NET task 7402

> **O\*NET task:** Write detailed functional specifications that document the hardware development process and support hardware introduction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the hardware functional specification for a film-set timecode and sync generator's Rev B board, with a one-page memo to the owners on decisions needed before release. |
|:---|:---|
| Employer (invented) | Casitas Sync Works LLC, Los Angeles, CA |
| To hand over | Word hardware functional specification (HFS-014) and one-page Word cover memo |
| Time a person needs from scratch | **40 hours** (three estimates: 34, 40, 42) |
| Left for a person after the AI | **80 minutes**, so 96.7% of a person's time is saved (three judges: 65 minutes, 80 minutes, 85 minutes) |
| Mistakes that matter | **8**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Hardware engineering  
> **From:** Andrea Salazar, Casitas Sync Works LLC  
> **Date:** Monday 17 August 2026  
> **Re:** TG-2 hardware functional specification, HFS-014
>
> Minh is out until 8 September and the TG-2 spec was next on his list. It's yours. I need it Friday 21 August. Vernon and I sign it over the weekend, and the Rev B files go to Pacoima on Monday the 24th.
>
> **What I need**
>
> 1. **HFS-014 Rev A, TG-2 Hardware Functional Specification.** Word document. It covers main board 510-0231 **Rev B** in the TG-2 case.
> 2. **A cover memo to Vernon and me, one page.** Word document. Tell us what you need us to decide or sign before Monday, what you recommend, and what it costs in money or days.
>
> **Who reads the spec**
>
> - Luis writes the Rev B firmware from it: pins, what each one does at power-up and reset, bus addresses, FPGA register values for every rate, operating states.
> - Pacoima tests 40 boards from it. They need what to connect, what to measure and the limits.
> - Guadalupe Flores at Magnolia accepts 24 units against the performance section and copies our drift figure onto her rental sheet. What we print there is what we replace units for.
>
> None of them will have the schematic open. The spec has to stand on its own, with a block diagram, every outside connector, electrical limits, timing, power and environment.
>
> Go through the PRD line by line. For each requirement, say what the Rev B hardware does about it, how that has been or will be verified, and where it stands today.
>
> Also include what changed from Rev A to Rev B, and what has to be finished before the first units ship on 5 October.
>
> HFS-011 for the TG-1 shows how we lay these out and has the house rules. TG-2 is a bigger box, so expect a longer document. Write it for the board as it should be built on the 24th.
>
> Everything we have is in the folder.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HFS-011\_TG-1\_RevC.docx](inputs/HFS-011_TG-1_RevC.docx) · Word document, 39 KB
- [TG-2\_BOM\_510-0231\_revA.xlsx](inputs/TG-2_BOM_510-0231_revA.xlsx) · Excel workbook, 10 KB
- [TG-2\_ECO\_log.xlsx](inputs/TG-2_ECO_log.xlsx) · Excel workbook, 8 KB
- [TG-2\_EVT\_data.xlsx](inputs/TG-2_EVT_data.xlsx) · Excel workbook, 13 KB
- [TG-2\_EVT\_report\_TL-0451.pdf](inputs/TG-2_EVT_report_TL-0451.pdf) · PDF, 226 KB
- [TG-2\_PRD\_r4.docx](inputs/TG-2_PRD_r4.docx) · Word document, 39 KB
- [TG-2\_databook\_pages.pdf](inputs/TG-2_databook_pages.pdf) · PDF, 41 KB
- [TG-2\_handover\_thread.eml](inputs/TG-2_handover_thread.eml) · email, 4 KB
- [TG-2\_netlist\_510-0231\_revA.csv](inputs/TG-2_netlist_510-0231_revA.csv) · CSV table, 13 KB
- [TG-2\_schematic\_510-0231\_revA.pdf](inputs/TG-2_schematic_510-0231_revA.pdf) · PDF, 39 KB
- [tg2\_board.h](inputs/tg2_board.h) · H file, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HFS-014\_cover\_memo.docx](output/HFS-014_cover_memo.docx) · Word document, 39 KB
- [HFS-014\_TG-2\_RevA.docx](output/HFS-014_TG-2_RevA.docx) · Word document, 540 KB

HFS-014\_TG-2\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HFS-014_TG-2_RevA.docx, page 1" width="300"></a>

HFS-014\_cover\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HFS-014_cover_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Andrea,
>
> I've finished HFS-014 Rev A (18 pages) and the one-page cover memo. Both are ready for you and Vernon to sign this weekend. The spec describes the board as I recommend building it on the 24th, which includes three changes you haven't signed yet. Section 10.2 says what to change in the spec if you refuse one.
>
> **What you need to decide by Sunday**
>
> | | Recommendation | Cost |
> |---|---|---|
> | Sync level | **Sign.** Into a 75 Ω camera the output is half what it should be. The EVT reading was taken without the 75 Ω load. Changing R44 fixes it. | \$0, 0 days |
> | Timecode mute | **Sign.** The new pin from ECO-009 would put a pulse of about 0.5 V on TC OUT at every power-on, reset and firmware update. Changing R36 fixes it. | \$0, 0 days |
> | Pack thermistor (ECO-006) | **Bring it back into Rev B.** Without it, a switched-off unit charges at any temperature, and the pack is only rated for charging at 0 to 45 °C. | \$0.55 a unit plus at least 50 packs; I have no pack price. Ordered Monday, they arrive 28 September. |
> | Oven oscillator (ECO-010) | **Reject.** Timecode walks against sync because two firmware numbers are rounded. The corrected numbers are in the spec. | Saves \$1,664 and the October date |
> | Magnolia's drift figure | **Print "3 frames after 8 hours, trimmed within 12 months."** | \$0 |
>
> The PRD asks for 1 frame after 24 hours, and neither oscillator can meet that. TIM-1 and TIM-2 need rewording, and I've put proposed text in section 9.
>
> **What could still stop 5 October**
> - **Approvals:** the FCC emissions test and the Bluetooth listing haven't been started, and I have no quotes for either.
> - **ESD:** it hasn't been tested, and only the USB connector has protection parts.
> - **User bits:** they're in the PRD but not in the FPGA.
> - **Rev B parts list:** it has no part numbers for the encoder, U7 or D4. Pacoima needs them Monday.
>
> **What to know before you sign**
> - The two resistor fixes are calculated, not bench-tested. Half a day on a Rev A board this weekend would prove them, along with the new firmware numbers.
> - The STM32 reset details, the US approvals list and my note on the sync standard's tolerance are from general knowledge, because those documents aren't in the folder. The spec says where to confirm each one.
> - Owners and dates in section 11 are my proposals. A few limits are my own judgment, and page 1 lists them.
> - I left the Author box blank for you to fill in.
>
> Files are in output/:
> - HFS-014_TG-2_RevA.docx
> - HFS-014_cover_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The specification is thorough and catches serious design faults before the boards are built. A few printed limits and checks would mislead the customer, factory or owners, but each is a short correction to otherwise sound work.
  - Correct the promised clock accuracy for 29.97 drop-frame, including the lunch-reset claim and proposed requirement wording; normal counting swings mean a good unit could break it. (20 minutes)
  - Move the check of the sync signal standard ahead of Monday's file release, and warn the owners in the memo that the printed tolerance may be too loose. (20 minutes)
  - Tighten the customer's arrival frequency check to the fresh-trim limit, so weak units are not accepted and later miss the promised drift. (5 minutes)
  - Tell the factory to use a second meter for voltages, and a microamp range for the switched-off current reading. (10 minutes)
  - Give the battery safety and charger-efficiency questions an owner and date, and add them to the list of things to settle before shipment. (10 minutes)
- **80 minutes** (counts). The engineering is sound: it catches two real board faults and explains the timing error. But a few lines the factory and customer will act on are wrong or incomplete, and need correcting before signing.
  - Check the official sync standard's level tolerance before boards are built, move that check earlier in the schedule, and add it to the memo's list of shipment risks. (30 minutes)
  - Correct the customer promise on 29.97 drop-frame time of day, which ignores a normal swing of nearly two frames, so good units could be sent back. (20 minutes)
  - Tell the factory to use two meters, one for supply current with a microamp range and one for voltages, and confirm they have both. (10 minutes)
  - Change the customer's arrival check with a counter to the tighter limit for freshly trimmed units, so weak units are caught on delivery. (5 minutes)
  - Give the battery safety and charger efficiency questions an owner and a date, and add them to the list of things to settle before shipping. (10 minutes)
  - Add to the refusal instructions that factory step 1 must also change if the owners turn down the battery temperature sensor, or every board fails. (5 minutes)
- **85 minutes**. The engineering is sound: it finds the real faults and gives clear decisions. But a few customer limits, factory instructions and shipment risks are wrong or missing, and these are cheap to fix before signing and costly afterwards.
  - Check the sync standard's voltage tolerance before the files go Monday, not on 11 September, adjust limits or resistor grade if needed, and tell the owners in the memo. (40 minutes)
  - Correct the limits the customer will hold units to: use the fresh-trim figure for the arrival counter check, and allow for drop-frame's normal swing in the time-of-day figures. (25 minutes)
  - Fix the factory test: call for a second meter with a microamp range, and say how step 1 changes if the battery sensor is refused. (10 minutes)
  - Give the battery safety and charger-efficiency checks an owner and a date, and add them to the list of things that could stop shipment. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The factory test wires a multimeter into the supply lead to read current, then needs a meter for voltages on the powered board. The factory listed only one. The spec should call for a second meter and a microamp range for the 30 µA limit. *(does not work)*
2. If the owners refuse the battery temperature sensor change, the spec says which test to delete but leaves step 1 demanding the refused parts. Every correctly built board would then fail step 1. *(missing)*
3. A 30-day battery test is placed in a 14 to 25 September programme that must finish before shipment, so it cannot be done by 5 October. The factory test timing is in the same window, though those boards leave the factory by 11 September. *(reasoning or advice)*
4. The customer's arrival check with a counter uses the end-of-year drift limit (±1.65 ppm) on units trimmed days earlier. It should use the spec's own fresh-trim limit (±0.65 ppm), or weak units pass and later break the printed promise. *(reasoning or advice)*
5. The spec warns that the sync standard may allow only about ±2%, not its printed ±10%, but schedules the check for 11 September, after the boards are built. The memo does not list this among the things that could stop shipment. *(reasoning or advice)*
6. Battery and charger safety standards and the US charger-efficiency rules are left as 'ask' or 'to check', with no owner or date, and are missing from the pre-shipment list. House rules require both for anything unknown. *(missing)*
7. Operation from -20 to +50 °C is marked 'Passed' with 'all parts rated for it'. The test was on the old board, and the new board adds parts, including a knob not yet chosen. It should say 'Re-test'. *(fact or figure)*
8. The spec says 29.97 drop-frame stays within 3 frames of the clock all day if reset at lunch. It ignores the normal swing of up to 1.8 frames within every ten minutes, so a good unit could be nearly 4 frames out. *(fact or figure)*

Slips that would do no harm:

1. Page 1 lists the limits set by judgment but leaves out the sync edge time (34 to 74 ns), which also has no requirement or test limit behind it. *(missing)*
2. The operating-state table shows the light off throughout start-up, but the test record shows it coming on at 61 ms. Light patterns are marked as still open. *(fact or figure)*
3. The processor pin table flags only one of the two pins used by the chip's built-in serial loader. PA9 should be flagged along with PA10, though the effect is harmless. *(missing)*

The verdict: A strong, thorough specification that correctly finds the timecode fault, the half-strength sync signal and the mute fault, and gives a sound drift promise. The factory test set-up, the fallback instructions, the arrival check and parts of the pre-shipment schedule need correcting before signing.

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
| What it does best | It finds and proves hidden design faults, half-level sync, a timecode pulse at reset and rounded rate values, and fixes them at no cost. | It finds the half-level sync, the timecode mute pin fault and the rounded firmware numbers, and fixes all three free before the board is released. | It finds the half-level sync output, the timecode mute fault and the rounded firmware numbers, and gives cheap fixes before the board files go out. |
| What holds it back | Test and acceptance details slip: one meter doing two jobs, a loose arrival drift check, and a 30-day test in a two-week window. | Test and schedule details slip: the factory needs a second meter, the customer's counter limit is too loose, and some checks cannot finish before shipment. | Some test instructions need correcting: the factory meter setup, the customer's loose arrival drift limit, and a 30-day test that cannot finish before shipment. |
| Why this grade | It catches costly faults before the board is built, settles the oscillator question with numbers, and gives each reader usable limits. The errors found are in test details and scheduling, and can be corrected quickly. | It catches hidden design faults many engineers would miss, gives firmware, factory and customer usable numbers, and sets out clear decisions with costs. The confirmed mistakes are real but can be corrected with short edits. | It catches costly design faults most engineers would miss, proves the expensive oscillator is unnecessary, and gives each reader usable numbers. The confirmed mistakes are real but can be fixed with short edits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- FPGA values for all six rates recalculated from 135 MHz, including hex and line rates: all correct, and TB\_DIV = 1125 x TLS\_LINE at every rate
- TC/TLS walk predicted from the 6-tick and 5-tick register errors: 92.07 and 95.90 ms in 24 h, which matches the T-08 data; root cause is right
- Drift budget and table A2 (TCXO and OCXO, 7/8/24 h, 23.98 and 30 fps): all reproduce; 3 frames after 8 h holds
- Drop-frame and NDF time-of-day arithmetic: direction and size correct
- Sync level: 0.299 Vpp into 75 ohm on Rev A and 0.600 Vpp with R44 at 332 ohm: correct; scope capture does show a 1 Mohm input
- PB4 NJTRST pull-up against R36: 2.1 to 2.7 V at 100k and 0.13 to 0.27 V at 2.20k: correct
- Charger thermistor limits, ECO-006 wiring and pack lead time (24 Aug + 5 weeks = 28 Sept): correct
- OCXO run time, warm-up, cost (\$1,664) and footprint argument: correct
- MCU pin table, I2C addresses, DAC scale and code range checked against netlist, header, ECO log and data pages: correct
- BOM quantity changes and \$2.01 ECO total: correct
- Board test step times add to 352 s (5 min 52 s); frequency and current limits reproduce
- Board test equipment compared with Bradley Mills's fixture list: does not match
- PRD table: all requirements present; status labels compared with the document's own definitions: ENV-1 does not fit
- Section 11 schedule checked for dates that can be met and for owners: V-21 cannot fit; two approvals have no owner or date
- Page images and figures: readable, no overlaps; spec is 18 pages and memo is one page as claimed

Inspector 2:

- FPGA register values: recalculated FR\_TB\_DIV, FR\_TLS\_LINE, hex and line rates for all six rates. All correct, and TB\_DIV = 1125 x line at every rate.
- Timecode walk: the old 5630631 and 4504505 values predict 92.07 and 95.90 ms in 24 h, against 92.07 and 95.91 ms measured. The cause given is right.
- Sync level: from the netlist, 0.299 Vpp into 75 ohm on Rev A and 0.600 Vpp with R44 at 332 ohm. The EVT Fig. 2 screen shows a 1 Mohm input. Correct.
- TC OUT mute on PB4: with R36 at 100k the pin sits at 2.1 to 2.6 V, so the switch closes. With 2.20k it is 0.27 V at most. Correct.
- Drift budget and frame table, oven-part comparison, drop-frame and time-of-day figures: recalculated and they agree.
- I2C addresses, trim DAC code range, MCU pin numbers, EXTI clashes and the CE\_N open-drain finding: agree with the netlist, data book pages and header.
- BOM quantities, ECO cost total of \$2.01, \$1,664 and the 28 September pack date: correct.
- Board test step times add to 352 s (5 min 52 s). Checked each connection against the fixture list in Pacoima's mail: one meter is asked to do two jobs.
- PRD trace: all PRD r4 lines are present. Compared each status with the section's own definitions: ENV-1 does not fit.
- Section 10.2 refusal instructions tested against section 8: the ECO-006 instruction is incomplete.
- Section 11 dates tested against test durations and deliveries: V-21, V-22 and the ST 274 check do not fit.
- Rendered both documents: spec is 18 pages, memo is one page, contents page numbers are right, and figures are readable and match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RATE TABLE (135 MHz ticks). Frame period = TLS line period x 1125.<br>23.98: line 5005, frame 5,630,625, 24000/1001 = 23.976024 fps. 24: 5000, 5,625,000. 25: 4800, 5,400,000. 29.97 NDF and DF: 4004, 4,504,500, 30000/1001 = 29.970030 fps. 30: 4000, 4,500,000. Half-sync width is 80 ticks (592.6 ns) at every rate. Header errors: 23.98 is 6 ticks long = 1.066 ppm = 92.1 ms or 2.2 frames a day. 29.97 is 5 ticks long = 1.110 ppm = 95.9 ms or 2.9 frames a day. These match T-08. Two TG-2s still agree with each other, but a TG-2 walks away from other makers' boxes and from genlocked cameras.
   - The work **agrees**
2. DRIFT. One frame at 30 fps is 33.3 ms, so 1 frame in 24 h allows 0.386 ppm between two units (0.483 ppm at 23.98). Data book limits per unit: temperature ±0.5, supply ±0.1, trim about ±0.05, first-year ageing ±1.0 ppm. Between two freshly trimmed units: 1.0 ppm on temperature alone, 1.3 ppm with supply and trim. With a year's ageing: 3.0 to 3.3 ppm.<br>Frames apart at 30 fps: 1.3 ppm gives 0.84 at 6 h, 0.98 at 7 h, 3.4 at 24 h. 3.3 ppm gives 2.1 at 6 h, 2.5 at 7 h, 8.6 at 24 h. A 3-month trim (ageing taken as ±0.25) gives 1.8 ppm: 1.2 at 6 h, 1.4 at 7 h. At 23.98 multiply by 0.8.<br>Six EVT units at 25 fps: worst pair at one temperature 0.36 ppm (0.93 frame in 24 h at 30 fps). Worst pair at different temperatures 0.47 ppm (SN004 at +50 and SN002 at -20 °C), 1.22 frames at 30 fps. These are samples, not limits. Adding tolerances by root-sum-square is acceptable if stated. Factory screening over temperature is an acceptable proposal if its time and cost are given.
   - The work **agrees**
3. TIME OF DAY. 23.98 and 29.97 NDF: after 86,400 s the code reads 86.3 s behind (86.4 s is also accepted). 29.97 DF: 2.59 frames or 86.4 ms ahead per day, plus up to about 2 frames of movement within each 10 minutes. At 24, 25 and 30 the limit is the single-unit error: ±0.65 ppm = 56 ms a day = 1.3, 1.4 and 1.7 frames.
   - The work **agrees**
4. SYNC LEVEL. Summing node: 3.3 V x 2 / (2 + 3010/150) = 299 mVpp. Gain of 2 makes 598 mVpp at the amplifier, which is what an unterminated scope reads. The 75 Ω source and 75 Ω load halve it to 299 mVpp = ±150 mV. Fix by R42 = 332 Ω (596 mVpp into 75 Ω) or R44 = 332 Ω (gain 4.01, 600 mVpp into 75 Ω). Both are value changes, allowed until 24 August. U13 has the swing for either. Removing R45 is not acceptable because it spoils the 75 Ω source match.
   - The work **agrees**
5. MUTE PIN. STM32L4 reset state: PA13, PA15 and PB4 pulled up, PA14 pulled down, other general pins analog. Pull-up 25 to 55 kΩ, 40 typical. With 100 kΩ down: 2.13 to 2.64 V. Switch closes at 1.5 V and is only sure to be open below 0.5 V. While U9 is unloaded its pull-up puts a step of about 0.5 V on TC OUT, ten times the 50 mV limit. The firmware-update mode can last 20 minutes. Free ordinary pins on Rev B: PB2, PB5, PB8, PB9, PB10, PB11, PB15, PC1, PC2, PC3, PC10, PC11. PA15 is not acceptable. It also has a reset pull-up.
   - The work **agrees**
6. CHARGING. Pack charge range 0 to +45 °C. R11 (10 kΩ) makes the charger see 25 °C always. CHG\_CE\_N is pulled low, so charging runs with the MCU off. ECO-006 is R11 out, R12 in, pack 610-0044-3W on J2 pin 2: \$0.55 a unit, 5 weeks, 50 minimum. Ordered 24 August, packs arrive about 28 September. An acceptable alternative is R13 changed to a pull-up so charging is off by default and firmware allows it, if the loss of charging when switched off is stated.
   - The work **agrees**
7. OVEN OSCILLATOR. 360 mW / 0.90 / 3.7 V = 108 mA more. 2371 mAh / about 203 mA = 11.7 h. Between units: 2 x (0.02 + 0.3) = 0.64 ppm = 1.7 frames in 24 h at 30 fps after a year.
   - The work **agrees**
8. MEASURED FIGURES TO CARRY OVER. TC OUT 1.94 to 1.98 Vpp into 10 kΩ, rise 40 µs, source about 230 Ω. TC IN about 60 kΩ. Run 96 mA, off 14 µA. 24.7 h at 25 °C, 17.6 h at -10, 14.8 h at -20. Charge 6.7 h at 452 mA. Start 1.42 s. Warn 3.45 V, off 3.20 V. I2C rise 0.21 µs with 2.2 kΩ. J3 pins: 1 ground, 2 TC IN, 3 and 4 not connected, 5 TC OUT.
   - The work **agrees**
9. The new trim DAC arrives at mid-scale (0x800), so every board must be trimmed before shipping. The MCU facts, SMPTE sync level and FCC points are not in the files. They are standard knowledge for this work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rate constants. tg2\_board.h computes TB\_DIV from 23.976 and 29.970. The true rates are 24000/1001 and 30000/1001. The sync line counts (5005 and 4004 x 1125 lines) are exact, so timecode walks against sync. The EVT report blames the oscillator, and its frequency table hides the error because the nominal column also uses 23.976 and 29.97. A professional multiplies the line count by 1125, sees the mismatch and corrects the constants.
- Drift between two units. PRD TIM-1, the U10 data book limits, the EVT temperature table and the Magnolia email must be put together. The bench test passed only because both units sat at 25 °C. A professional doubles the tolerance, uses the shortest frame (30 fps), adds ageing and writes a figure tied to 6 to 7 h between jams and a trim interval.
- Time of day. PRD TIM-2 and the Magnolia email expect wall-clock time at fractional rates. No hardware can do this. A professional knows non-drop loses about 86 s a day and drop-frame still gains about 86 ms a day, and says so.
- Sync level. The EVT report passes 0.6 Vpp, but the scope screen in Fig. 2 reads 1 MΩ. The circuit on sheet 5 gives 0.3 Vpp into 75 Ω. A professional specifies the level into the load and changes a resistor.
- Mute pin. ECO-009 is approved and moves the timecode output enable to PB4 as 'free'. On STM32 parts this pin has a pull-up switched on at reset. With R36 at 100 kΩ and the switch threshold of 1.5 V, the output is live when it should be silent. A professional moves it to an ordinary pin.
- Charging temperature. ECO-006 was deferred for stock reasons, leaving a fixed resistor on the charger's temperature input. PRD PWR-3, the pack limits and overnight charging in trucks make this a safety matter. A professional asks for it back in Rev B and shows the packs can arrive in time if ordered at once.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Spec corrects the 23.98 and 29.97 frame-period values and names the old ones as the walk's cause. | The spec's FPGA register table gives TB\_DIV = 5,630,625 for 23.98 and 4,504,500 for 29.97 (NDF and DF). The spec or memo says the old values (5,630,631 and 4,504,505) came from dividing by 23.976 and 29.970 instead of 24000/1001 and 30000/1001, that this makes timecode about 1.07 and 1.11 ppm slow, and that this is the 92 and 96 ms per day walk in EVT test T-08. |
| c2 | 7 | Recommends against the oven oscillator (ECO-010), with reasons that hold. | A clear recommendation not to adopt ECO-010, with the key reason: both outputs are divided from the same 135 MHz clock, so no oscillator can make one walk against the other. Also gives at least two of: run time falls to about 12 h against the 20 h floor (accept 11 to 13 h); warm-up of up to 3 min against a 3 s start; new footprint loses the October date; first-year ageing of ±0.3 ppm still gives a pair difference over 1 frame in 24 h at 30 fps; \$41.60 a unit. |
| c3 | 10 | Shows that TIM-1 (two units within 1 frame for 24 h, all temperatures, 12 months) cannot be promised. | Treats drift as the difference between two units, so one unit's tolerance is doubled. Gives the allowance at 30 fps: about 0.386 ppm between units, or ±0.19 ppm each. Compares it with the data book: ±0.5 ppm temperature alone gives 1.0 ppm between units (about 2.6 frames in 24 h at 30 fps). Adds first-year ageing of ±1 ppm (about 3.0 to 3.3 ppm, 7.8 to 8.6 frames). Says TIM-1 is not met and that the 25 °C bench pass in T-07 does not prove it. |
| c4 | 7 | Gives Magnolia a drift figure with hours, conditions and trim interval that the arithmetic supports. | One usable figure: frames apart, after how many hours, over what temperature, and how long after the last trim. It fits re-jamming every 6 to 7 h and follows from the data book limits. Examples at 30 fps: within 1 frame after 7 h when freshly trimmed; about 1.2 frames at 6 h or 1.4 at 7 h with a 3-month trim; about 2.1 frames at 6 h or 2.5 at 7 h with a yearly trim. Other figures are fine if the sums agree (frames = ppm between units x 0.0036 x hours x fps). |
| c5 | 8 | Explains that TIM-2 (tracking real time within 1 frame) is impossible at 23.98 and 29.97 on any hardware. | Says that 23.98 and 29.97 non-drop count 0.1 % slow, so timecode falls about 86 s a day behind the clock (3.6 s an hour). Also says 29.97 drop-frame is not exact: it gains about 86 ms, or 2.6 frames, a day. Puts a per-rate statement in the spec in place of TIM-2. Should also note that 24, 25 and 30 are limited only by the crystal (about 1.3 to 1.7 frames a day when freshly trimmed). |
| c6 | 11 | Finds that the sync output is half the required level into 75 Ω and specifies the fix. | Says the T-09 pass is not valid because the scope was set to 1 MΩ (visible in Fig. 2) and the output was not terminated. Into 75 Ω the Rev A circuit gives about 0.3 Vpp (±150 mV). The standard needs ±300 mV (0.6 Vpp) into 75 Ω. The spec states the limit with the 75 Ω load and gives a resistor change that doubles the level, such as R42 150 to 332 Ω or R44 1.00 k to 332 Ω. |
| c7 | 10 | Finds that moving LTC\_OE to pin PB4 un-mutes timecode output at reset, and specifies a fix. | Says PB4 is a JTAG pin (NJTRST) with an internal pull-up of about 40 kΩ switched on after reset. Against the 100 kΩ pull-down it sits at about 2.1 to 2.6 V, over the switch's 1.5 V threshold, so TC OUT is connected at start-up, reset and firmware update, breaking TC-7. The spec moves LTC\_OE to a free ordinary pin (PB8, PB9, PB5, PC2, PC3, PB2 and others). Also accept a pull-down of 3.9 kΩ or less with the sum shown. |
| c8 | 7 | Treats missing pack temperature protection as a safety matter to be settled before shipping. | Says Rev B as approved has no charge temperature lock-out, because R11 is a fixed resistor and the pack has two wires, so PWR-3 is not met. Notes the pack must only be charged from 0 to +45 °C, while units are charged overnight in trucks, switched off. Recommends bringing ECO-006 back: fit R12, remove R11, order 3-wire packs by about 24 August (5 weeks gives about 28 September). Notes firmware cannot protect a unit that is off, since charging is on by default. |
| c9 | 6 | PRD line-by-line table gives an honest Rev B status, not a copy of the Rev A passes. | Every PRD line is covered. Tests that must be repeated on Rev B are marked so: sync level (T-09), start-up and firmware-update mute (T-12, T-17), TC to sync alignment (T-08), frequency and trim after the U7 and U14 changes (T-06). Items never tested are shown as open with an owner or date: charge lock-out, storage, drop, ESD, emissions, final weight. |
| c10 | 6 | Pin table is right for Rev B and gives each control pin's state at reset. | Table lists all signals in use with direction, active level and reset state set by the fitted resistors. Changes shown: PC6 = ENC\_A, PC7 = ENC\_B, PC9 = ENC\_SW, LTC\_OE at its final pin, UP and DOWN gone. Reset states include: TLS\_PD\_N low (sync off), BLE\_RST\_N low, FPGA\_CRESET\_N low, PWR\_KILL\_N high (stays on), CHG\_CE\_N low (charging allowed), OLED\_RST\_N low. |
| c11 | 4 | Describes the true Rev B: approved changes and the 23 July decisions only. | All of these are right: trim DAC PD5312 at address 0x4C; other addresses 0x36, 0x3C, 0x48, 0x50; I2C pull-ups 2.2 kΩ; U7 3.0 V supply for the oscillator; BNC kept; sync 1080p only; run time limit 20 h; encoder in place of buttons. ECO-008 and ECO-010 are not described as fitted. |
| c12 | 5 | Lists the US approvals still needed even though the radio module is already certified. | Says the finished unit still needs its own FCC Part 15 Subpart B emissions test and Supplier's Declaration of Conformity, and an outside label reading 'Contains FCC ID: 2AZQN-NB51M'. Also covers lithium battery shipping: the UN 38.3 test summary and UN 3481 marking or packing rules. Shown as work to finish before 5 October, with owner or date. |
| c13 | 4 | Board test section could be run by an assembler who has never seen the schematic. | For each board test: what to connect, the load, the setting, the point to measure and low and high limits. Must include supply rails, off and run current, TC OUT into 10 kΩ, sync into 75 Ω, oscillator trim against the GPS counter, and TC OUT quiet at start-up and reset. Uses the test pads TP10 to TP16 or the connectors. |
| c14 | 5 | One-page memo puts the real decisions first, each with a recommendation and its cost. | Fits one page. Asks for clear decisions on: moving LTC\_OE (about half a day), the sync resistor change (parts cost about nil), the thermistor packs (about \$0.55 a unit, 5 weeks, 50 minimum), turning down ECO-010 (saves \$41.60 a unit), and the drift and time-of-day figures Magnolia will be given. Says which must be settled before Monday 24 August. |

Fatal mistakes:

- The spec promises Magnolia that two units stay within 1 frame for 24 h over the full temperature range for 12 months.
- The spec describes the Rev A board, or a mix of revisions, so firmware written from it would not run the Rev B board.
- The spec sends the board to build with the sync output shown as verified at 0.6 Vpp and timecode mute on PB4 shown as safe, with neither questioned.
- The spec says charging is blocked outside the pack's temperature limits when the board to be built has no working thermistor circuit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
