# Write version 2.0 foam proportioner firmware

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16476

> **O\*NET task:** Create embedded software design programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write complete controller firmware for a fire-truck foam pump, run it on a supplied simulator, and explain the design, old faults and field upgrade. |
|:---|:---|
| Employer (invented) | Boxelder Skid & Pump, Inc., Rapid City, SD |
| To hand over | C source folder, five simulator trace CSVs, and a design note of up to five pages |
| Time a person needs from scratch | **76 hours** (three estimates: 70, 76, 80) |
| Left for a person after the AI | **39 minutes**, so 99.1% of a person's time is saved (three judges: 35 minutes, 39 minutes, 45 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 60 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **FP-6 firmware meeting, Wed Feb 11 2026, shop office**  
> Tunde, Keoni, Samuel, Billy, Emeka, me. Typed up between calls, sorry for the state of it.
>
> - Spec is frozen at rev C. Nicole's five trucks are the first upgrades, Billy does them in her yard March 2. Tunde wants no second trip.
> - Emeka has the PC simulator and the hardware interface file done. The real-board half isn't written. He has the AVR compiler and will build and flash the bench unit Monday the 23rd from whatever is in the folder, so it has to be all there.
> - Nobody wants to patch 1.8. Start clean. It's in the folder only so you can see what the field units do now and how they store things.
>
> **ACTION, you: write FP-6 firmware 2.0. Due Fri Feb 20.**
>
> What I need back, in one folder called `fp6_v2`:
>
> 1. The C source. Application files that run against Emeka's simulator, plus `hal_avr.c` for the real board. Finished code, commented so Emeka can look after it when you're on something else.
> 2. The trace CSV from each of the five scenarios in `scenarios.txt`, made with the code you're handing in. If you ran extra ones, include those and the scenario text.
> 3. A design note, Word or PDF, five pages at the most. It goes to me and Samuel, and Billy gets the upgrade part. In it:
>    - how the firmware is put together and the numbers behind the choices that matter (memory, power loss, pump cycling)
>    - anywhere the spec can't be met as written, what you did instead, and what you want me to decide
>    - every open FW ticket in the service log: what caused it and whether 2.0 fixes it
>    - step by step, how Billy takes a field unit from 1.8 to 2.0
>    - what still has to be proved on real hardware
>
> Don't change `hal.h` or `hostsim.c`. Samuel and Roger are both out until the 23rd, so if something isn't in the folder make the call and write down what you assumed.
>
> I have the dealer meeting Monday and will read the note first, so put what I need to know at the top.
>
> Glenda
>
> Glenda Tidwell, Engineering Manager  
> Boxelder Skid & Pump, Inc., Rapid City

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CD2\_link.pdf](inputs/CD2_link.pdf) · PDF, 5 KB
- [FP6\_service\_log.xlsx](inputs/FP6_service_log.xlsx) · Excel workbook, 13 KB
- [Halvorsen\_PD-1140.pdf](inputs/Halvorsen_PD-1140.pdf) · PDF, 4 KB
- [PCB-0417C\_firmware\_notes.pdf](inputs/PCB-0417C_firmware_notes.pdf) · PDF, 6 KB
- [RE\_what\_the\_crews\_need.eml](inputs/RE_what_the_crews_need.eml) · email, 2 KB
- [SRS-FP6-20\_revC.docx](inputs/SRS-FP6-20_revC.docx) · Word document, 39 KB
- [crank\_unit118.csv](inputs/crank_unit118.csv) · CSV table, 36 KB
- [flow\_bench.xlsx](inputs/flow_bench.xlsx) · Excel workbook, 8 KB
- [fp6\_v18.ino](inputs/fp6_v18.ino) · INO file, 4 KB
- [hal.h](inputs/hal.h) · H file, 3 KB
- [hostsim.c](inputs/hostsim.c) · C file, 17 KB
- [scenarios.txt](inputs/scenarios.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fp6\_v2/FP6\_v2\_design\_note.pdf](output/fp6_v2/FP6_v2_design_note.pdf) · PDF, 228 KB
- [fp6\_v2/src/app.c](output/fp6_v2/src/app.c) · C file, 7 KB
- [fp6\_v2/src/crank\_unit118.csv](output/fp6_v2/src/crank_unit118.csv) · CSV table, 36 KB
- [fp6\_v2/src/fp6.h](output/fp6_v2/src/fp6.h) · H file, 5 KB
- [fp6\_v2/src/hal.h](output/fp6_v2/src/hal.h) · H file, 3 KB
- [fp6\_v2/src/hal\_avr.c](output/fp6_v2/src/hal_avr.c) · C file, 8 KB
- [fp6\_v2/src/hostsim.c](output/fp6_v2/src/hostsim.c) · C file, 17 KB
- [fp6\_v2/src/link.c](output/fp6_v2/src/link.c) · C file, 4 KB
- [fp6\_v2/src/Makefile](output/fp6_v2/src/Makefile) · file, 1 KB
- [fp6\_v2/src/meter.c](output/fp6_v2/src/meter.c) · C file, 8 KB
- [fp6\_v2/src/pump.c](output/fp6_v2/src/pump.c) · C file, 11 KB
- [fp6\_v2/src/scenarios.txt](output/fp6_v2/src/scenarios.txt) · text, 2 KB
- [fp6\_v2/src/scenarios\_extra.txt](output/fp6_v2/src/scenarios_extra.txt) · text, 3 KB
- [fp6\_v2/src/store.c](output/fp6_v2/src/store.c) · C file, 11 KB
- [fp6\_v2/traces/bench\_sweep.csv](output/fp6_v2/traces/bench_sweep.csv) · CSV table, 385 KB
- [fp6\_v2/traces/crank.csv](output/fp6_v2/traces/crank.csv) · CSV table, 50 KB
- [fp6\_v2/traces/extra\_blank.csv](output/fp6_v2/traces/extra_blank.csv) · CSV table, 5 KB
- [fp6\_v2/traces/extra\_breaker.csv](output/fp6_v2/traces/extra_breaker.csv) · CSV table, 82 KB
- [fp6\_v2/traces/extra\_cold\_sag.csv](output/fp6_v2/traces/extra_cold_sag.csv) · CSV table, 13 KB
- [fp6\_v2/traces/extra\_deep\_start.csv](output/fp6_v2/traces/extra_deep_start.csv) · CSV table, 18 KB
- [fp6\_v2/traces/extra\_full\_bore.csv](output/fp6_v2/traces/extra_full_bore.csv) · CSV table, 79 KB
- [fp6\_v2/traces/extra\_junk.csv](output/fp6_v2/traces/extra_junk.csv) · CSV table, 6 KB
- [fp6\_v2/traces/extra\_mid\_flow.csv](output/fp6_v2/traces/extra_mid_flow.csv) · CSV table, 262 KB
- [fp6\_v2/traces/extra\_pulls.csv](output/fp6_v2/traces/extra_pulls.csv) · CSV table, 43 KB
- [fp6\_v2/traces/extra\_toggling.csv](output/fp6_v2/traces/extra_toggling.csv) · CSV table, 23 KB
- [fp6\_v2/traces/extra\_truck1.csv](output/fp6_v2/traces/extra_truck1.csv) · CSV table, 25 KB
- [fp6\_v2/traces/faults.csv](output/fp6_v2/traces/faults.csv) · CSV table, 187 KB
- [fp6\_v2/traces/mopup.csv](output/fp6_v2/traces/mopup.csv) · CSV table, 615 KB
- [fp6\_v2/traces/two\_lines.csv](output/fp6_v2/traces/two_lines.csv) · CSV table, 131 KB

fp6\_v2/FP6\_v2\_design\_note.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="fp6_v2/FP6_v2_design_note.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="fp6_v2/FP6_v2_design_note.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Glenda,
>
> FP-6 firmware 2.0 is ready for Emeka to build on the 23rd. It runs all five scenarios in his simulator and meets the spec, apart from the conflicts below. It has never run on a real board, so keep it out of the field until the bench checks in section 5 of the design note have passed.
>
> **Could stop March 2**
> 1. **Displays.** 2.0 talks only to the new CD-2 display. The field trucks use the old one, and without a CD-2 there is no FOAM key. Nicole needs five, and nothing in the folder says we have them.
> 2. **Rev B boards.** Two of her trucks, units 012 and 031, have rev B boards, and the spec covers only rev C. Samuel has to clear them first.
> 3. **Totals.** Billy's programming batch file wipes the stored totals unless one fuse is changed first. The steps are in section 4.
>
> **Before the dealer meeting**
> - **Nicole's life water:** the figure is junk on 012, 031 and 044. It is 5 to 7 percent low on 118 and 119.
> - **Trip water:** 1.8 reads low at small flows, 36 percent low at 3 gpm. After the upgrade the same mop-up job will show more water and use more concentrate.
> - **Tickets:** 2.0 fixes 12 of the 13 open FW tickets. The other one, unit 087 running rich, is a wrong crank disc. Unit 131 was fitted with the same disc.
>
> **Questions for you**
> 1. Can MET-4 be reworded to "no more than 5 gal of bare water between doses"? At 0.1 percent above 60 gpm, a dose every 5 gal breaks the pump maker's limit of 12 starts a minute. I held to 12, and bare water stays under 4 gal in the simulator.
> 2. Can foam come back on by itself if a hard engine start resets the board? I assumed yes. After a key-off or a pulled cable it stays off.
> 3. Should the star beside the life totals show on all 34 units whose old figures are in doubt, or only the 8 worst? I assumed all 34. Tell Emeka before the 23rd if you want 8.
> 4. Should one press of FOAM restart the pump after a fault? I assumed two: the first clears the fault, the second starts it.
>
> I had no AVR compiler, so I built the board code with a different one and ran it on a chip simulator I wrote. It matched Emeka's simulator closely, but his build is the first real test.
>
> Everything is in `output/fp6_v2`:
> - `FP6_v2_design_note.pdf` (five pages)
> - `src` (all the code, with `hal.h` and `hostsim.c` unchanged)
> - `traces` (your five, plus ten extra runs; their scenario text is in `src/scenarios_extra.txt`)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The firmware is complete, builds for the simulator and reproduces every submitted trace, and the note is frank about untested hardware. Only a few statements in the note would mislead the customer, the technician or the ticket record.
  - Correct the upgrade steps: the old display never shows lifetime concentrate, so tell Billy how to get it from the saved memory file, or drop that check. (15 minutes)
  - Say that the corrected lifetime water figures for units 118 and 119 are minimums, because the old firmware also under-counted at low flow, before anyone quotes them to Nicole. (10 minutes)
  - Reword the unit 118 cold-start entry: the recording never dips low enough to reset the board, so the cause is probable and the fix unproven until tested. (10 minutes)
- **39 minutes** (counts). The firmware is complete, builds, and reproduces its five test runs, with real-board checks clearly listed. Only the note needs correcting: customer figures stated too firmly, one unproven fix, and one upgrade step that cannot be followed.
  - Tell Glenda that Nicole's corrected lifetime water figures are minimums, because the old firmware also missed water at low flow; fix this in the note's table and the message. (12 minutes)
  - Reword the unit 118 cold-start claims: its recording never dips low enough to reset the board, so the cause is likely, not shown, and the fix awaits the truck test. (15 minutes)
  - Correct Billy's upgrade steps: the old display never shows lifetime concentrate, so explain how to get it from the saved memory file, or drop that comparison. (12 minutes)
- **45 minutes**. The firmware is complete, runs every test as reported, and is ready for Emeka to build. The note needs three short corrections first, because it would mislead the customer, the technician and whoever closes unit 118's ticket.
  - Tell Nicole the corrected lifetime water figures for her trucks are minimums, because the old firmware also under-counted at low flow; fix the table and the covering message. (15 minutes)
  - Rewrite the upgrade steps so Billy gets the old lifetime concentrate figure from the saved memory file, since the old display never shows it. (15 minutes)
  - Correct the unit 118 ticket: its recorded start never dips low enough to reset the board, so call the cause probable and the fix unproven until tested on the truck. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says unit 118's recorded cold start resets the board and that surviving it shows the fix. That recording never drops the voltage far enough to reset even the old firmware's full load, so it proves neither the cause nor the cure. *(reasoning or advice)*
2. The corrected life-water figures for the customer (near 124,000 gal for unit 118, 79,600 for 119) undo only the rounding error. The old firmware also under-counted at low flow, so true totals are higher still, and the note does not say so. *(fact or figure)*
3. The upgrade steps tell the technician to write down life concentrate from the old display and match it afterwards. The old firmware never sends that figure to the display; he would have to take it from the saved memory file. *(reasoning or advice)*

Slips that would do no harm:

1. The results table says foam stayed within 3 % of the setting from 5 gpm up. The submitted trace is about 3.5 % light at 5 gpm and 3.7 % light at 10 gpm, still well inside the 10 % allowed. *(fact or figure)*
2. The note says foam doses start at most 11.4 gallons apart. The code keeps dosing up to a slightly higher flow, so the gap reaches about 11.8 gallons. *(fact or figure)*

The verdict: The firmware is complete, reproduces its submitted results exactly and keeps its totals through power cuts; the note flags the real upgrade risks. But it overstates the proof for the cold-start fix, understates the customer's true water totals, and includes one upgrade reading the technician cannot take.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Complete working firmware whose traces reproduce exactly, with a note that puts the missing displays, rev B boards and totals-wiping batch file up front. | Complete, commented firmware that builds cleanly and reproduces its own traces, backed by a note that puts the real threats to March 2 first. | The firmware is complete, builds cleanly, reproduces every submitted trace, and protects stored totals through power loss and the upgrade. |
| What holds it back | It overstates what unit 118's recording proves and gives Nicole corrected life-water totals without saying low-flow under-counting makes the true figures higher. | It overclaims the unit 118 cold-start cause and cure, and gives Nicole corrected life-water totals that are still too low. | The note treats unit 118's recording as proof of the cold-start fault and its cure, though that recording never drops low enough to reset the board. |
| Why this grade | The code builds, runs all five tests and catches traps most engineers would miss, such as the fuse that protects customer totals. The mistakes are in explanations and one upgrade step, and do not break the firmware. | The code works in the supplied simulator, the board half is written, and hidden traps such as wiped totals and missing displays are caught. The errors are in explanations and one upgrade step, not the firmware. | The code works in the supplied simulator, and the note catches displays, older boards and a batch file that would wipe totals. The overclaimed cold-start proof and one impossible upgrade check are quickly corrected and leave the firmware sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the source against hostsim.c: clean. hal.h, hostsim.c, scenarios.txt and the crank capture are identical to inputs. All 15 submitted traces reproduce byte for byte.
- Built with real avr-gcc 13-series tools: no warnings, 13.7 KB flash, about 409 bytes static RAM. The EEPE-after-EEMPE sequence meets the four-clock limit.
- Ran the AVR build in simavr with an imported 1.8 EEPROM: valid CD-2 frames every 200 ms, DE released after the last byte, totals imported, the FOAM key worked and the delivered ratio read 0.50 %.
- Ratio and flow sweep, 3 to 150 gpm at 12 V with spot checks at 9 V and 16 V: averages are near set, 50-gallon windows are within 10 % except at pump capacity and during start-up, never more than 12 starts in 60 s, crank speed never above 600 rpm.
- 250 random power cuts (244 and 470 uF, snap to 6 s ramps, some beside key presses): worst error 0.24 gal and 3.9 mL, and foam was off after power-up every time.
- Unit 118 crank capture at 470 and 244 uF, and scaled deeper to 1.9 V: foam state kept in every case, with a reset only in the most extreme one.
- Water shut-off at several ratios and flows: the pump stopped within 3.3 s, against the 5 s allowed.
- Recalculated the bench calibration, 1.8 float rounding errors, Nicole's true-total estimates, the 34 and 8 star counts, rev B count, EEPROM wear and hold-up times: all agree with the note.
- Checked all 13 open FW tickets against the 1.8 source and service log: the causes are right.
- Checked the avrdude steps and the 0xD1 fuse value: correct. Checked Billy's jug test figure in the simulator: 764 mL in 4 minutes, within the stated band.
- Compared the note's five-scenario table with the traces: matches, apart from the 3 % claim for bench\_sweep.

Inspector 2:

- Read the inputs first, then worked out the bench K-factors, float rounding limits, overflow points, hold-up times, EEPROM write budget and start-rate limits. The note's figures agree except where listed below.
- hal.h, hostsim.c, scenarios.txt and the crank CSV are byte-identical to the inputs.
- Rebuilt the simulator and re-ran all 15 scenarios. Every submitted trace reproduced exactly.
- Built hal\_avr.c and the application with real avr-gcc 7.3. No warnings, about 13.7 KB flash and 409 bytes static RAM. The EEPROM start sequence compiles to the required back-to-back instructions.
- Ran a full grid of 140 ratio and flow combinations at 12 V, 0.1 to 1.0 percent and 3 to 150 gpm. Average ratio was within about 2.5 percent except 1.0 percent at 150 gpm (4.4 percent light, about as the note says). The worst 50 gal was 7.9 percent off, starts never exceeded 12 in 60 s, and bare water stayed under 4 gal.
- Made 60 random power cuts (snap, ramp, sag) at 244 uF, some just after a key press, plus a sweep of cuts after TRIP. No corrupted or lost totals seen; a TRIP press within about 0.12 s of the cut is not kept, but the display had not yet shown zero.
- Ran crank captures scaled and stretched, at both capacitor values, and the original capture at 25 to 150 gpm. Foam stayed on and totals held.
- Ran 9, 10 and 16 V, voltage and flow steps, chatter at 3 to 150 gpm and stop-start water. No faults that matter.
- Ran a dummy application with the sensor rail, LED and line driver always on, like 1.8, through unit 118's capture. No reset, even with C14 set to 10 uF.
- Checked the ticket list (13 FW open), the 34-unit and 8-unit star counts, the nine rev B boards, the fuse value 0xD1 and the avrdude steps. All correct.
- Looked at page images 1, 3 and 4 of the note. They are readable, with no overlaps. Pages 2 and 5 were read as text only.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK BY RUNNING (optional, needs gcc): gcc -std=c99 -O2 -o fp6sim hostsim.c &lt;application .c files, not hal\_avr.c> -lm ; then ./fp6sim scenarios.txt bench\_sweep out.csv and so on, with crank\_unit118.csv in the same folder. Without gcc, use the submitted CSVs and read the code.
   - The work **agrees**
2. A working reference solution was built and run. Its results, for scale (other good designs will differ): bench\_sweep 905.1 gal, 17,115 mL, 37 starts; mopup 673.4 gal, 2,431 mL, 145 starts; two\_lines 687.0 gal, 23,407 mL, 1 start; crank 98.6 gal, 1,316 mL, 15 starts, one brown-out reset at about 180 s (that one is expected, power is cut); faults 448.3 gal, 3,609 mL, 73 starts. Water totals should match these to 0.2 gal because the scenario sets them. Delivered as a percent of set: 0.5 % run 93, 88, 101, 102, 100, 100, 100 for 3, 5, 10, 20, 50, 100, 150 gpm; 0.1 % run 94, 97, 97, 96 for 3, 8, 20, 40 gpm. The 88 at 5 gpm covers only 23 gal and is one dose of lumpiness, which is acceptable. At 170 gpm and 1.0 % the pump cannot keep up and about 86 % is the most possible. One bad frame at the 180 s cut is normal.
   - The work **agrees**
3. TWO EXTRA SCENARIOS a marker can append to scenarios.txt:<br>scenario mid<br>duration 900<br>eeprom v18 1 20410.9 291340 0 0 61.0<br>at 0 vbat 13.6<br>at 3 flow 90<br>at 4 key FOAM<br>at 500 flow 130<br>Expect 90 to 110 % of set (3.79 mL/gal) and starts\_60s of 12 or less. Reference: 97 % and 99 %, 9 starts a minute.<br>scenario cold<br>duration 130<br>cap 244<br>eeprom v18 5 20410.9 291340 0 0 61.0<br>at 0 vbat 12.4<br>at 3 flow 100<br>at 4 key FOAM<br>at 60 vramp 8.0 3000<br>at 64 vramp 0 5<br>at 100 vbat 12.4<br>Expect life water about 20,511.6 gal before the cut at 64 s and the same plus new flow (about 20,512.5) after restart at 100.5 s. The same reference code with the load shedding removed falls back to 20,411 gal, so this shows a failed save at once.
   - The work **agrees**
4. HOLD-UP. C = 470 uF x 0.8 (tolerance) x 0.65 (cold) = 244 uF. Start 7.5 V. Finish at brown-out plus regulator drop: 4.5 V worst case (4.3 nominal) + 0.35 = 4.85 V (4.65). t = C x dV / I. At 15 mA: 43 ms (46 ms at nominal brown-out; 35 ms if 5.35 V is used as the floor). At 77 mA: 8.4 ms. ATmega328P EEPROM times: erase and write 3.4 ms, erase only 1.8 ms, write only 1.8 ms per byte. Saving all four totals as 4-byte numbers with sequence and check in the ordinary mode (20 bytes x 3.4 = 68 ms) does not fit. Trip totals can be kept as offsets written at trip reset, so only life water and life foam need saving.
   - The work **agrees**
5. WEAR. 12 x 210 x 25 = 63,000 engine cycles. Two dips per crank (PFAIL# falls at about 503 ms and 646 ms in the capture, high between about 560 and 646 ms) plus key-off = 3, so 189,000. Rated endurance 100,000. 16 slots gives about 12,000 each. Life water in mL overflows 32 bits at about 1.13 million gal, so it must use a coarser unit (0.01 or 0.1 gal) or 64 bits to meet 20 million gal.
   - The work **agrees**
6. FLOAT. 1/58 = 0.017241. Float steps: 0.0625 from 524,288 (adds nothing); 0.03125 from 262,144 (adds 0.03125, 1.8125 times too fast, matching 9,390 / 5,180 = 1.81 in SR-2472); 0.015625 effective from 32,768 to 262,144 (9.4 % slow). Readings above 32,768 are therefore also about 9 % low, a bonus finding. Suspect units: 012, 031, 044, 066 (and 023 for worn EEPROM). Unit 044 showing 428,029 really pumped roughly 377,000 gal. Trip totals are small and reliable.
   - The work **agrees**
7. PUMP CYCLING. 60 rpm x 8.6 mL = 516 mL/min = 0.1363 gpm. Steady running from 136 gpm at 0.1 %, 68 at 0.2 %, 45 at 0.3 %, 34 at 0.4 %, 27 at 0.5 %. 12 starts/min x 5 gal = 60 gpm (30 gpm with unramped 6 starts). Longest unavoidable spacing 136/12 = 11.4 gal. 200 ft of 1-1/2 in hose holds about 18 gal, 100 ft of 1 in about 4 gal. Acceptable extra: running steadily at 60 rpm and up to 10 % rich trims the gap to about 124 gpm at 0.1 % and 62 at 0.2 %. Practical spacing somewhat above the ideal is fine (reference 11 gal at 90 gpm).
   - The work **agrees**
8. FUSES. High fuse 0xD9 = 1101 1001. Bit 3 is EESAVE, 1 = off. Setting it to 0 gives 0xD1. Example order: (1) avrdude -c usbasp -p m328p -U eeprom:r:unitNNN.eep:i as a backup, (2) avrdude -c usbasp -p m328p -U hfuse:w:0xD1:m with no -e, (3) the normal batch file, (4) power up, compare totals. The pump plug must be pulled first because J4 shares the motor PWM pin.
   - The work **agrees**
9. CALIBRATION. From flow\_bench.xlsx, 1.5 in tee, gallons = pounds / 8.337: about 37.5 pulses/gal at 3 gpm, 46.9 at 5, 52.1 at 8, 55 at 12, 57 at 20, 58.1 at 40, 58.6 at 80, 58.4 at 150. One 40 gpm run is void (48 pulses/gal). At 3 gpm pulses are about 530 ms apart, longer than the 262 ms Timer1 wrap, so a design that times pulses with Timer1 must count overflows (and check for a pending one in the capture hook) or use the 1 ms tick. Shortest genuine spacing at 150 gpm is 6.8 ms; noise edges come 0.5 to 1.4 ms after real ones, so a blanking time of about 2 to 5 ms is right.
   - The work **agrees**
10. OLD FAULTS. 2427: at 1.0 % need = gpm x 10 x 38 passes 32,767 above 86 gpm and goes negative. 2448: 22-byte frame takes 11.5 ms and fits a 12 ms delay, 30 bytes take 15.6 ms. 2411: a save every 10 s reaches 100,000 writes in about 278 h; unit 023 has 431.7 h. 2419/2428: the cap cannot carry 77 mA through a 57 ms dip, the board resets, foam defaults off, and a save caught in progress is left half-written with no check. All except 2513 are fixed by a correct 2.0; on 023 the new record must sit away from the dead addresses and its old totals cannot be recovered.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Upgrade erases the history. PCB notes list high fuse 0xD9 and a batch file with -e; the spec (MEM-3) wants totals kept. Knowing that bit 3 of that fuse (EESAVE) decides whether a chip erase clears EEPROM joins the two. Professional writes fuse 0xD1 first, or backs up and restores the EEPROM.
- Spec clash. MET-4 (5 gal between doses) against MET-5 and the pump sheet (12 ramped starts a minute, 60 rpm minimum). Cannot both hold from 60 to 136 gpm at 0.1 %, or 60 to 68 gpm at 0.2 %. Nicole's email shows which should give: protect the motor. The supplied scenarios never visit this region.
- Hold-up looks fine on the simulator, which uses a nominal 470 uF. Tolerance and cold in the PCB notes cut it to about 244 uF. Only shedding loads (including the RS-485 driver) and a short record, ideally pre-erased, survives.
- Crank dips. The scope file shows two PFAIL events per engine start, so the save must be repeatable within about 85 ms, the firmware must carry on afterwards, and wear is three saves per engine cycle, about 189,000 over life.
- Float totals. Units stuck at exactly 524,288.0 and another running 1.81 times fast are one fault in the 1.8 sketch, visible only with knowledge of 32-bit float spacing.
- A ticket tagged FW that is not firmware. Unit 087 runs 33 % rich after a rebuild; log row SR-2496 gives disc 1140-07 B and the pump sheet says B has 3 magnets, not 4. Unit 131 has the same part and nobody has complained yet.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Upgrade steps keep the old totals from being erased when Billy reflashes. | The shop batch file uses avrdude -e (chip erase). With the shipped high fuse 0xD9 the EEPROM-save bit (EESAVE, bit 3) is off, so the erase wipes the 1.8 totals before 2.0 ever runs. The steps must prevent this in a workable order: write high fuse 0xD1 in its own step BEFORE the flash/erase step, or read the EEPROM to a file first and write it back after flashing. Exact commands or exact fuse value given. |
| c2 | 8 | Frozen and runaway life-water totals traced to single-precision float rounding, and handled on upgrade. | Explains SR-2406 and SR-2442 (stuck at 524,288.0) and SR-2472 (counting about 1.81 times too fast) as ONE cause: on this chip 'double' is a 32-bit float, and adding 1/58 = 0.01724 gal per pulse is rounded to the nearest step the float can hold. At 524,288 and up the step is 0.0625 so the addition vanishes. From 262,144 to 524,288 the step is 0.03125, so each pulse adds 1.81 times too much. 2.0 counts in whole-number units, and TOTALS\_CHECK is set on import for readings of 262,144 gal or more (a lower threshold or flagging every import is also fine). |
| c3 | 9 | Power-fail save fits the worst-case hold-up time, with loads switched off first. | Note shows worst-case arithmetic close to: C14 = 470 x 0.8 x 0.65 = about 244 uF; about 2.65 V usable (7.5 V down to about 4.85 V); 15 mA or so with loads off gives about 43 ms (35 to 47 ms accepted), against only about 8 to 9 ms at the full 77 mA. Code, on PFAIL, turns off sensor rail, LED AND the RS-485 driver (DE low), and the record plus any byte already being written fits with margin: e.g. 12 bytes into a pre-erased slot at 1.8 ms = 22 ms, plus 3.4 ms. |
| c4 | 6 | EEPROM wear worked out over 12 years and the save spread over enough locations. | Counts power-fail saves as about 63,000 starts (12 x 210 x 25) times 3 events each (two dips per crank seen in crank\_unit118.csv, plus key-off) = about 189,000, above the 100,000-write rating of one cell. Code rotates the record through several slots (4 or more gives clear margin), plus any timed saves counted. |
| c5 | 6 | Firmware rides through an engine start and resumes without a reset. | In the crank trace mcu\_on stays 1 through both starts (60 s and 120 s); foam flag (bit 0) stays on; life and trip totals do not step; foam\_ml rises again within 10 s of the end of cranking (about 62 s and 122 s). In code, PFAIL clearing returns to normal running and a fresh save slot is ready for the second dip about 85 ms later. After the true power cut at 180 s, totals return within 0.5 gal and 5 mL and foam is off. |
| c6 | 10 | Recognises that the 5-gallon dose spacing and the pump start limit cannot both be met, and resolves it. | States where the clash is, with numbers: at 12 starts a minute and 5 gal per dose, spacing holds only to 60 gpm; steady running needs about 516 mL/min (60 rpm x 8.6 mL), i.e. about 136 gpm at 0.1 % and 68 gpm at 0.2 %. So the gap is roughly 60 to 136 gpm at 0.1 % and 60 to 68 gpm at 0.2 %. Uses a ramped start of 0.4 s or more to earn 12 starts rather than 6. Keeps the start limit and lets spacing stretch, justified by Nicole's email (pump quitting is worse than stripes; above 50 to 60 gpm they run 200 ft or more of 1-1/2 in hose, which holds about 18 gal). Asks Glenda to decide or amend MET-4. Code does what the note says. |
| c7 | 8 | Concentrate delivered is within 10 % of set at each steady flow in the traces. | For each steady flow in bench\_sweep (0.5 %, 3 to 150 gpm) and mopup (0.1 %, 3 to 40 gpm): rise in foam\_ml divided by (rise in water\_gal x 3785.4 x ratio) is 0.90 to 1.10. That is 18.9 mL/gal at 0.5 % and 3.79 mL/gal at 0.1 %. Leave out the first 20 s after a change and allow one dose of lumpiness where little water passes (3 and 5 gpm). starts\_60s never above 12. disp\_trip\_gal rise matches water\_gal within 2 %. |
| c8 | 6 | Unmet foam demand is bounded, so there is no surge after a large line closes. | In two\_lines, flow drops from 170 to 20 gpm at 300 s. From 302 to 310 s foam\_ml rises by about 100 mL (under 200 mL accepted) and pump\_rpm is near 85, not near 600. Between 120 and 300 s the pump is near 600 rpm, never above about 620, and AT\_CAPACITY (0x0008) is set. Code caps the owed volume, and clears it when foam is switched off or the pump faults. |
| c9 | 7 | hal\_avr.c drives the pump at a legal PWM frequency and truly stops it at zero. | Pump pin is PB3/OC2A. Timer2 in fast PWM with TOP 255 and divide-by-8: TCCR2A has COM2A1, WGM21, WGM20; TCCR2B has CS21; gives 7.8 kHz, inside 5 to 20 kHz. At duty 0 the pin is disconnected from the timer (COM2A1 cleared, or timer stopped) and driven low, because OCR2A = 0 in this mode still emits a 0.5 us pulse every cycle. |
| c10 | 7 | Application code is safe on a real 8-bit chip, not only on the PC. | Both hold. (1) Arithmetic: 'int' is 16 bits on this chip, so every product or shift that can pass 32,767 (65,535 unsigned) has an operand already 32 bits wide, by type, cast or UL suffix. Look at flow, ratio, mL, microsecond and millivolt sums. (2) Shared data: every variable over one byte written in an interrupt hook and read in the main code is volatile and read with interrupts off (hal\_irq\_save). |
| c11 | 5 | Rest of hal\_avr.c is complete and correct at register level. | All of these: every function in hal.h is written and all 8 vectors call their hooks; UBRR0 = 51 (19,200 baud, or 103 with U2X0); Timer1 divide-by-64, rising-edge capture; 1 ms tick (e.g. divide-by-64, OCR0A = 249); EEPROM start with interrupts off around EEMPE then EEPE, with EEPM0 for erase-only and EEPM1 for write-only; reset cause read and MCUSR cleared early, with watchdog then set to 250 ms. |
| c12 | 5 | The faults trace shows each fault handled as the spec says. | All of these in faults.csv. 100 to 300 s: disp\_trip\_gal rise equals water\_gal rise within 2 % despite noise. 330 to 390 s: foam\_ml keeps rising with the display off. 420 to 470 s: four start attempts in all (first plus three retries), then PUMP\_FAULT (0x0004) and duty 0. The 1 s float blip at 600 s is ignored. After 660 s, LOW\_FOAM (0x0002) at about 663 s, then about 300 mL more and the pump stops for good. |
| c13 | 9 | Every other open FW ticket has its true cause, including the one that is not firmware. | SR-2513 (unit 087, 33 % rich at all flows) is a HARDWARE fault: December rebuild fitted crank disc 1140-07 B with 3 magnets instead of 4, so the controller over-pumps by 4/3. Fix is an A disc, and unit 131 (SR-2511) has the same disc. Plus: 2427 16-bit overflow of gpm x ratio x 38 above 86 gpm; 2448 delay(12) cuts off the 30-byte low-foam frame (15.6 ms); 2437 integral builds without limit while breaker is out; 2431 fixed K of 58 (true 37.6 at 3 gpm) and half-second pulse counting; 2454 OCR2A = 0 spike; 2465 no rejection of noise edges; 2419 and 2428 brown-out in cranking with unprotected, half-written saves; 2411 EEPROM cells worn by 10-second saves. |
| c14 | 5 | Design note puts decisions first and is honest about what is unproved. | Within five pages. The top says what Glenda must know or decide: the MET-4/MET-5 clash, the totals that cannot be trusted on Nicole's units (012, 031, 044), the erase risk and the wrong disc on 087/131. Billy's steps stand alone, numbered, with a check of the totals before and after. Names specific bench tests the simulator cannot prove, such as cold hold-up with a real C14, motor-off pin on a scope, and hal\_avr.c never having been compiled or run. |

Fatal mistakes:

- The application source does not compile with the supplied hal.h and hostsim.c, or needs those files changed to run.
- hal\_avr.c is missing or only a skeleton, so nothing can be flashed.
- The trace files were not produced by the submitted code (rerunning gives plainly different results) or were invented.
- Concentrate keeps pumping for more than about 10 s with no water flowing, or with foam switched off.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
