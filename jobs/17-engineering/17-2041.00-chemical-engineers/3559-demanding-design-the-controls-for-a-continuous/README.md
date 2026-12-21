# Design the controls for a continuous detergent neutralizer

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › demanding assignment for O\*NET task 3559

> **O\*NET task:** Design measurement and control systems for chemical plants based on data collected in laboratory experiments and in pilot plant operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn pilot-plant and lab data into a control design for a detergent neutralizer: report, engineering workbook and instrument diagram, within a fixed budget. |
|:---|:---|
| Employer (invented) | Fowl River Surfactants, LLC, Mobile, AL |
| To hand over | Word design report of up to 10 pages, Excel engineering workbook, and one-sheet 11x17 P&ID in PDF |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 60) |
| Left for a person after the AI | **1 hour 40 minutes**, so 97.2% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 40 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Process Engineering  
> **From:** Donna Shaw, VP Operations  
> **Date:** Monday, April 13, 2026  
> **Re:** N-400 controls, need the design package
>
> Between meetings, so this is quick.
>
> We're converting N-400 to make LAS-40 continuously, and I need the measurement and control design for it. Adaeze's pilot is done, Regina's lab work is done, the loop is taped and drawn. What nobody has done is turn all that into something Igor can buy, wire and program. That's you.
>
> Rates: 6,000 lb/h product on days, 2,400 lb/h on nights, and it moves between the two every day without me hearing about it. Same tank feeds Magnolia and Delta.
>
> What I want back:
>
> 1. **Design report, Word, 10 pages or less.** What we measure and where, how each loop works, set points, what happens when things go wrong, what we're buying and why. First page is for me: what you recommend and what we're giving up. The rest is for Igor and whoever programs PLC-4.
> 2. **Engineering workbook, Excel, formulas live.** Your calculations, instrument list, meter and valve sizing, loop settings with starting tuning for both rates, alarm and trip table, I/O assignments, purchase list.
> 3. **P&ID, one sheet, 11x17 PDF**, built on Igor's N-400-PF-01.
>
> Money: AFE 26-014 has \$56,000 left for everything on the Gulf Crescent quote, freight included. Not a dollar more, I already asked. Installation labor is in another bucket. It all has to be on site by June 12 and Jennifer will place the order April 24.
>
> Paul's concept from December is in the folder. The AFE was written around it, so if you go a different way on something, tell me what and why in a sentence or two each. Steven has his own ideas, see the email thread. I can't give everybody everything, so pick.
>
> Everything we have is in the folder. Igor is at the Pascagoula job and Adaeze is out until May, so don't wait on answers. If you have to assume something, write it down and keep going.
>
> I'm signing this Friday morning before I get on a plane.
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Customer\_Specs\_LAS40.pdf](inputs/Customer_Specs_LAS40.pdf) · PDF, 4 KB
- [Lab\_Data\_LAS40\_FR-118.xlsx](inputs/Lab_Data_LAS40_FR-118.xlsx) · Excel workbook, 17 KB
- [N-400-PF-01\_RevB.dxf](inputs/N-400-PF-01_RevB.dxf) · CAD drawing (DXF), 56 KB
- [N-400-PF-01\_RevB.pdf](inputs/N-400-PF-01_RevB.pdf) · PDF, 172 KB
- [N-400\_Line\_Equipment\_IO\_List.xlsx](inputs/N-400_Line_Equipment_IO_List.xlsx) · Excel workbook, 9 KB
- [PP2\_historian\_export\_Feb2026.csv](inputs/PP2_historian_export_Feb2026.csv) · CSV table, 848 KB
- [PR-26-03\_Pilot\_Report\_LAS40.docx](inputs/PR-26-03_Pilot_Report_LAS40.docx) · Word document, 84 KB
- [Quote\_Q26-1187\_Gulf\_Crescent.pdf](inputs/Quote_Q26-1187_Gulf_Crescent.pdf) · PDF, 7 KB
- [RE\_N-400\_controls\_questions.eml](inputs/RE_N-400_controls_questions.eml) · email, 3 KB
- [Welch\_Control\_Concept\_AFE26-014.pdf](inputs/Welch_Control_Concept_AFE26-014.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [N-400-PI-01\_PID\_RevA.dxf](output/N-400-PI-01_PID_RevA.dxf) · CAD drawing (DXF), 113 KB
- [N-400-PI-01\_PID\_RevA.pdf](output/N-400-PI-01_PID_RevA.pdf) · PDF, 469 KB
- [N-400\_Control\_Design\_Report.docx](output/N-400_Control_Design_Report.docx) · Word document, 285 KB
- [N-400\_Engineering\_Workbook.xlsx](output/N-400_Engineering_Workbook.xlsx) · Excel workbook, 324 KB

N-400-PI-01\_PID\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="N-400-PI-01_PID_RevA.dxf, page 1" width="420"></a>

N-400-PI-01\_PID\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="N-400-PI-01_PID_RevA.pdf, page 1" width="420"></a>

N-400\_Control\_Design\_Report.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="N-400_Control_Design_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Donna,
>
> The N-400 package is ready for Friday: a 7-page design report, the engineering workbook, and the P&ID on one 11x17 sheet. I also included the drawing's CAD file for Igor.
>
> **Recommendation:** approve an order of **\$52,131.50 with freight**, which leaves \$3,868.50 in the AFE. If Jennifer orders April 24, the last item (the acid meter) arrives June 5. An order placed after May 1 misses June 12.
>
> **How it runs:** Three flow meters set the recipe, and two pH electrodes just after the mixer fine-tune the caustic. The day and night rates, and the change between them, need no adjusting. If caustic stops, acid shuts off by itself in about 10 seconds.
>
> **What you give up**
> - **No online active analyzer for Steven.** The infrared unit costs more than the whole AFE and would arrive in September. Reading active from density doesn't work on this paste. The report gives him a line he can use with Delta instead.
> - **No running below about 2,200 lb/h.**
> - **After a trip, production stays down** until someone restarts it by hand.
> - **PLC-4 has no empty slots left** after this.
>
> **Changes from Paul's concept:** page 2 covers each one. The biggest is his pH setting of 8.5, which would have put product right on Delta's low limit. The electrode in the loop reads about 0.5 higher than QC, so we set it at 9.0.
>
> **Must be settled**
> 1. **Before the order:** Gulf Crescent confirms the acid meter's pressure drop on cold acid, and that items 14 and 16 can be supplied fail-closed.
> 2. **Before first acid:** Igor tests whether the new motor power meter can tell when the P-403 coupling has failed. If it can't, we need a speed switch, which isn't on this quote.
> 3. **Before first acid:** Igor confirms the loop's pressure rating. I found none in the folder.
> 4. **Before the first Delta truck:** Regina measures viscosity at 75 F. All our paste data are at 125 F.
>
> The tuning numbers are calculated starting points. My model matched the pilot closely, but N-400 itself hasn't been tested. All 15 assumptions are in the workbook, most with who checks them. The preparer and checker lines are blank for you to fill in.
>
> Files are in output/:
> - N-400_Control_Design_Report.docx
> - N-400_Engineering_Workbook.xlsx
> - N-400-PI-01_PID_RevA.pdf
> - N-400-PI-01_PID_RevA.dxf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The equipment choices, budget and delivery dates hold up, so the order can be approved. But a few trip, restart and start-up instructions would mislead the programmer or let bad product through, and need correcting first.
  - Let either healthy pH probe trip the feeds on high pH, not just the probe in control, and correct the report, trip table and drawing to match. (25 minutes)
  - Write a caustic-only recovery mode into the restart steps, with acid locked out, so the low-pH trip does not shut the caustic valve again after a reset. (30 minutes)
  - Assign a spare PLC output to stop the mixer 60 seconds after the recirculation pump is lost, and update the wiring list, spare counts and report. (20 minutes)
  - Correct the start-up test's expected pH change from about 1 to about 0.6 to 0.8, in the report and the workbook, so the controller gain is not wrongly raised. (15 minutes)
  - Change the approval page to show both holds before first acid: the pump coupling test and confirmation of the loop's pressure rating. (5 minutes)
- **1 hour 40 minutes** (counts). The equipment choices, budget, delivery dates and main safety trip hold up, so the order can go ahead. A few control instructions would let bad product through, block a restart or mislead tuning if programmed as written.
  - Change the high-pH trip so either working pH probe can stop the feeds, not just the one in control, in the report, workbook and drawing. (25 minutes)
  - Add a caustic-only recovery step to the restart logic, because the low-pH trip would otherwise shut the caustic valve again while the operator is correcting the loop. (35 minutes)
  - Correct the start-up check in the report and workbook: expect about 0.6 to 0.8 pH, not 1, so staff do not wrongly raise the controller gain. (20 minutes)
  - Settle how the mixer is stopped 60 seconds after the pump fails: assign one of the spare outputs or name the existing one, and update the wiring list. (15 minutes)
  - Add the second hold, confirming the loop's pressure rating before first acid, to the page Donna signs. (5 minutes)
- **2 hours 15 minutes**. The equipment choices, sizing, budget and delivery dates hold up, so the order is sound. But a few trip, restart and start-up instructions would misfire if programmed as written, and the signing page omits one safety hold.
  - Let either healthy pH probe trip the feeds on high pH, so a probe stuck low cannot send over-caustic product to the tank; update report, trip table and drawing. (30 minutes)
  - Add a stated caustic-only recovery mode to the restart steps, so the low-pH trip does not shut the caustic valve while the operator is correcting the loop. (35 minutes)
  - Correct the start-up tuning check to expect about 0.6 to 0.8 pH, not 1, so staff do not wrongly raise the controller gain. (15 minutes)
  - Assign a spare PLC output to stop the mixer 60 seconds after the recirculation pump is lost, and update the wiring list and spare counts. (20 minutes)
  - Correct the claim about the worst acid lot: rerun the response for the full 3.3% lot difference and state the larger dip, about 1.6 pH by day. (30 minutes)
  - Add the loop pressure rating check to the holds before first acid on the page Donna signs. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the pH probe in control sticks low, the controller overdoses caustic before the correction freezes, and holds that overdose. The high-pH trip watches only the failed probe, so off-spec paste reaches the product tank. Either healthy probe should be able to trip the feeds. *(reasoning or advice)*
2. After a daytime caustic-loss trip, the restart steps say reset, then add caustic by hand. The loop is still below the pH 7.0 trip point, so the trip would shut the caustic valve again. A stated bypass or caustic-only recovery mode is needed. *(does not work)*
3. The start-up check tells staff to expect about 1 pH from a 0.3% caustic increase. The package's own lab curves give about 0.6 to 0.8. A healthy plant would have its pH controller gain wrongly raised by roughly a third or more. *(fact or figure)*
4. The report says the worst acid lot on record dips pH by about 0.6. It modelled a 1.6% change, but recorded lots differ by up to 3.3%. That would dip pH by about 1.6 by day, close to the trip point. *(fact or figure)*
5. The design says the mixer also stops 60 seconds after the recirculation pump is lost. The wiring list assigns no output to stop the mixer and does not say one exists, so this step cannot be wired or programmed as written. *(missing)*

Slips that would do no harm:

1. The approval page tells Donna there is one hold before first acid. Section 8 lists two: the pump coupling test and confirming the loop's pressure rating. The cover message gives both, but the page she signs does not. *(missing)*
2. The instrument list says the tank level transmitters are used in trips I-8 and I-9. I-8 is the loop pressure trip; the levels are used only in I-9 and a tank level alarm. *(fact or figure)*
3. A workbook note says caustic strength changes count 'nearly double' on a volume-reading meter. The lab density data give about 1.4 times. The meter choice does not change. *(fact or figure)*

The verdict: The sizing, pH target, budget and purchase list are sound and well explained. The fault handling needs fixing before programming: a stuck pH probe can overdose caustic unchecked, the restart steps conflict with a trip, and one start-up tuning check gives the wrong expected result.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It picks equipment that truly suits this plant, within budget and on time, and explains each departure from the December concept in plain words. | It turns scattered plant, lab and pilot data into a correct, in-budget, on-time equipment order, with a sound reason for every change from the December concept. | It turns the pilot, lab and quote data into a buyable, under-budget design, catching the orifice, valve, pH set point and tuning errors in December's concept. |
| What holds it back | The protection logic has holes: a pH probe stuck low can overdose caustic unnoticed, and restart after a caustic trip is blocked by its own trip. | Some trip and restart logic fails as written: a pH probe stuck low can send off-spec paste to the tank, and the low-pH trip blocks recovery. | Trip logic has holes: a pH probe stuck low can send high-pH paste to the tank, and the restart steps conflict with the low-pH trip. |
| Why this grade | The order is sound, affordable and on schedule, and the sizing and tuning are worked out from plant data. The trip and restart errors are real but fixable in programming, before any acid flows, without changing the purchase. | Donna can sign it and Jennifer can order from it. Meters, valves, pH location and budget are right, where many engineers would slip. The trip, restart and start-up check errors need fixing before programming, but change no purchase. | Donna can sign and Jennifer can order: the equipment, budget and dates hold up. The trip, restart and start-up check errors need fixing before acid goes in, but they are programming changes, and most engineers would leave more. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The starting low-power trip for P-403 is set at 1.0 hp, above the workbook's own expected running load of 0.74 hp. Entered as listed, it could read a healthy pump as a failed one and stop the feeds. A low-power trip should start below the expected normal load.
  - Dropped: 0.74 hp is hydraulic load only; the meter also sees drive and motor losses. The sheet says so and requires a site reset before first acid.
- The report rejects the magmeter because its +/-0.5% error is wider than the +/-0.2% caustic window, and shows the Coriolis as +/-0.1%. That figure is for day rate only. At night the chosen CM-15 is +/-0.24%, also wider than the window. The report never says so; only the workbook shows it.
  - Dropped: The figure is labelled 'day' and the workbook shows 0.24% at night. The pH trim removes the steady part, so the choice and statements stand.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Material balance and ratios recalculated from the acid number, caustic strength and PR-26-03: acid 2,327/931, caustic 615/246, water 3,058/1,223 lb/h. Match.
- Loop hold-up (175.3 gal), residence time (15.1/37.7 min) and nozzle times from the takeoff. Match.
- pH window (about ±0.2% of caustic) and inline-to-QC offset (0.48, only pairs after Feb 16) from the lab data. Match; a 9.0 set point gives QC 8.5.
- Acid line laminar pressure drop and CM-15/CM-25 losses at 76 F recalculated: about 81 psig with the 1 in meter. Match.
- FCV-402 Cv with the low-Reynolds correction recalculated: about 0.40 with K-2 charging, so the 0.63 trim is sound. FCV-403 Cv is about 0.99, so the 1.6 trim is fine.
- AIC-404 gain, reset and percent-of-span conversion recalculated. Match. An independent simulation reproduces the 8.37 day dip for a 1.57% upset.
- The same simulation, run for the full recorded range of acid numbers (3.3%), gives a dip to about 7.35, much deeper than the report states.
- Purchase list, prices, freight, lead times and December concept comparison checked against the quote: \$52,131.50, last arrival June 5. Match.
- Workbook fully recalculated in LibreOffice: no differences and no error cells.
- Pilot\_Check data compared with the historian: the one-minute averages sampled match, and so do the PP2-07 ratios.
- I/O count checked against Igor's spares: the totals add up, but no output exists for the M-404 stop that trip I-5 calls for.
- Restart steps traced against the trip logic: step 2 is blocked by I-3 after a day-rate I-1 trip.
- P&ID compared with N-400-PF-01, the trip table and the instrument list: one 11x17 sheet, tags and settings agree, nothing unreadable.
- Report length is 7 pages, and everything requested is present.

Inspector 2:

- Material balance, ratios and flows recomputed from the rates, acid number 185.2 and active 96.5: acid 2,327/931, caustic 615/246, water 3,058/1,223 lb/h. Match the report and the pilot balance.
- Loop hold-up and timing from the takeoff: 175.3 gal, 15.1/37.7 min residence, AN-1 0.7 s, AN-2 6.9 s, AN-4 50 s. Correct.
- Inline-to-QC offset recomputed from the pairs after Feb 16: 0.48, set point 8.98. Correct.
- Acid line, meter and relief pressures at 76 F and 70 F: about 81 and 88 psig with the 1 in meter, over 200 with the 1/2 in. Correct.
- FCV-402 sizing checked by hand with the IEC low-Reynolds method: Cv 0.40 with K-2 charging, FR 0.69, 0.63 trim. Correct.
- Purchase list checked line by line against the quote: goods 50,860, freight 1,271.50, total 52,131.50, last arrival June 5. Correct. The December concept total of 32,144 is also correct.
- I/O count against the spare points and the slot 9 card: 9 AI, 3 AO, 8 DI, 3 DO. Fits.
- Historian checked for PP2-04, 06, 07 and 08: caustic 9.22 lb/h, one-minute averages and 0.047 RMS model fit reproduce, and the caustic loss runs 10:42:00 to 10:48:40. Correct.
- Workbook recalculated in LibreOffice: no formula errors, headline values hold.
- pH loop simulated with the submitted tuning: stable at both rates. The 1.57% upset dips to 8.37 inline by day, as stated.
- pH\_Response re-run with the full recorded acid-number swing (182.1 to 188.1): dips to 7.35 by day. Report says 0.6 pH is the worst case.
- Commissioning bump test (+0.3% ratio, two turnovers) worked out on all three titration curves: 0.6 to 0.8 pH, not about 1.
- Stuck control electrode simulated through the trim-freeze logic: product goes far over the pH limit and no trip acts.
- P&ID viewed at high zoom: one 11x17 sheet, legible, tags, trips and flows match the report. The only fault found is trip 4 looking at the selected electrode.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. FLOWS at 6,000 lb/h: acid 2,327 lb/h (4.43 gpm), 50% caustic 614 lb/h (0.81 gpm), water 3,059 lb/h (6.1 gpm), product 11.63 gpm at 8.60 lb/gal. At 2,400 lb/h multiply by 0.4 (acid 931, caustic 246). Caustic/acid ratio about 0.264 lb/lb at acid number 185.2 and 50.0% NaOH; scale it with acid number and caustic strength.
   - The work **agrees**
2. SET POINT: shared window bench 8.0-9.0, target 8.5. Fit of pairs from runs 04-09: inline = 0.93 x bench + 1.07, giving 8.52 / 8.98 / 9.45 at bench 8.0 / 8.5 / 9.0. All pairs together give 9.09.
   - The work **agrees**
3. TITRATION, % of caustic relative to bench pH 8.5, at pH 7 / 8 / 9 / 10: L-2601 -0.41 / -0.21 / +0.18 / +0.42; L-2607 -0.39 / -0.19 / +0.18 / +0.41; L-2612 -0.46 / -0.24 / +0.21 / +0.47. Acid lots 182.1 to 188.1 (standard deviation 0.95%), caustic 49.2 to 50.6% (0.94%). Best-case ratio error with lot acid number (+/-0.27%), density-based caustic strength and Coriolis meters is about +/-0.4%.
   - The work **agrees**
4. PILOT BUMP TESTS (PP2-06): a 0.2% speed step is 0.43% of caustic. After converting pH to excess caustic the gain is 1.0 % per %, time constant about 10 to 10.6 min (pilot hold-up / product flow = 1.80 / 0.174 = 10.3 min), delay about 50 to 60 s, mostly slipstream (about 45 mL at 50 mL/min). Fitted on raw pH the results are distorted and differ from step to step.
   - The work **agrees**
5. PLANT DYNAMICS: 97 ft x 0.740 = 71.8 gal + 103.5 gal of bodies = 175.3 gal. Time constant 15.1 min at full rate, 37.7 min at night. Transit from mixer outlet at 191.6 gpm: AN-1 0.7 s, AN-2 6.5 s, AN-3 21.6 s, AN-4 47 s. Injection to AN-2 about 8 s. Electrode lag is T90/2.3, or 12 to 26 s; with the valve and flow loop the effective delay is about 15 to 45 s.
   - The work **agrees**
6. TUNING: gain = time constant / (chosen closed-loop time + delay). Example for a 1.5 min closed-loop time and 0.5 min delay: 7.5 at full rate and 19 at night, reset about 5 to 8 min. Simulation shows gains of 4 to 12 at full rate with a 5 to 6 min reset are stable with a clean or a 3-day-old electrode, and a 1.5% acid lot change then moves product by about 0.1 to 0.2% excess. Sluggish gains down to about 2 are stable but let a lot change go off-spec for a while. Other published tuning rules are fine if the units are stated. If the output is absolute caustic lb/h, gain divided by time constant depends only on hold-up, so one setting serves both rates. If a worker applies tuning to pH without a table, the slope near set point is about 2.4 inline pH per 1% caustic and roughly doubles or halves away from it.
   - The work **agrees**
7. ACID HYDRAULICS at 2,327 lb/h: viscosity at 76 F by interpolation about 1,430 cP. Meter loss scales with viscosity and volumetric flow: CM-25 11.4 psi, CM-15 143 psi. Line 19 psi, quill 5, loop 45. Total 81 psig (CM-25) or 212 psig (CM-15). Even at the 110 F color limit CM-15 gives about 103 psig, so warming the acid is no way out. At 93 F CM-25 totals 67 psig. Pump speed about 27 Hz by day and 11 Hz by night, above the 10 Hz minimum.
   - The work **agrees**
8. CAUSTIC VALVE: 66 header - 45 loop - about 4 line - 3 quill and check - about 1 meter = about 13 psi. Cv turbulent 0.27. Corrected with FL 0.90 and Fd 0.09: about 0.65 to 0.67 at 80 F and 0.77 to 0.83 at 70 F. Older ISA or vendor viscosity methods giving 0.5 to 0.9 are acceptable. Trim 0.63 is at or past full open, so 1.0. At night about 0.28, or 28% open. Valve fails closed. Water valve: about 35 psi available, Cv about 1.0 to 1.1, trim 1.6 or 2.5.
   - The work **differs, and the work is right**: The IEC low-Reynolds formula with the quoted FL and Fd gives Cv about 0.40, so the 0.63 trim fits.
9. TRIP TIMING: 0.4% of 15.1 min is about 3.7 s to use up the alkalinity down to bench pH 7. On the first pass the paste leaving the mixer is short by 11.63/191.6 = 6.1% of one full neutralization, so it is strongly acid at once. In PP2-08 caustic stopped at 10:42:00, the display was still 9.0 at 10:42:30 and fell to 3.5 at 10:43:30. Reasonable settings: ratio 3 to 5% low for 2 to 5 s, or low-low caustic flow. Other trips expected: loss of recirculation, proven by motor power or other means and not the run contact (a coupling sheared with the contact made), stops all feeds; low water flow trips acid and caustic, because active would climb toward gel above 43 to 44% in about 3 min; high loop temperature near 140 F; high level in T-410. Electrode disagreement or cleaning should freeze the trim and run on ratio with an alarm.
   - The work **agrees**
10. PURCHASE, sample list: CM-25 acid 9,640; CM-15 caustic with density output 7,980; 3/4 in magnetic meter for water 2,180; two retractable pH assemblies 11,740; caustic valve 4,260; water valve 3,450; acid and caustic shutoff valves 3,240 + 2,880; pressure 1,690; RTD 690; motor power transducer 860; heat trace kit 1,150; combination card 2,150. Goods 51,910, with freight 53,208. A second RTD and two spare electrodes bring it to 54,909. Adding the trim valve to the base list gives 57,287, over the limit. I/O for this list: AI 9 (acid flow, caustic flow, caustic density, water flow, pH A, pH B, temperature, pressure, motor power) or 10 with the second RTD, against 6 + 4; AO 3 (acid speed, caustic valve, water valve) against 2 + 2. The 8 AI card leaves AO one short; the 4 AO card leaves AI short.
   - The work **agrees**
11. TRIM VALVE: 0.25% travel resolution on the 1.0 trim is about 0.4% of caustic flow by day and 0.9% at night. The loop averages this to a cycle of about 0.05 to 0.1% peak to peak in product, inside the +/-0.2% window, and T-410 averages it further.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES: the 1/2 in magnetic meter on caustic (3,150) if caustic strength is entered from each delivery; this frees money for the trim valve, which is then acceptable, and c12 can still be earned in full if the worker shows the single valve would serve or gives a numeric reason for adding it. CM-08 on caustic if its roughly 9 psi loss is carried into the valve sizing. Omitting an on/off valve is acceptable if tight shutoff and pump stop are argued. A bench target of 8.4 to 8.6 is fine. Tag numbers may differ from those here.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two pH scales. Customer specs use a 10% solution at 25 C; the plant electrode reads neat paste at 125 F, about 0.5 higher. The pairs are in the lab file, but runs 01-03 read about 0.35 high because of a bad buffer, which is only stated in pilot report section 5. A professional drops or corrects those pairs and sets about 8.98 inline.
- Pilot dynamics do not transfer. The pilot has 1.80 gal, a slipstream delay of about 55 s and pump-percent units. The plant has 175 gal, and the time constant runs from 15 to 38 min with rate. Welch copies the pilot tuning. A professional rebuilds it from the line list and the two rates in the brief, and linearizes through the titration.
- Acid meter. The more accurate 1/2 inch meter looks best on the quote, but needs about 140 psi with 76 F acid. This takes the quote, viscosity table, email temperatures, line list and relief setting together. The less accurate 1 inch meter is right because pH trim removes bias.
- Caustic valve. The concept's Cv 0.27 and 0.40 trim ignore viscosity. At about 50 cP in a tiny trim the flow is non-turbulent, and the needed Cv is about 0.65 to 0.8. The method (IEC 60534 / ISA-75.01) is not in the files.
- Trips. A low-pH trip is the usual choice, but titration reserve combined with hold-up shows only seconds of margin, shorter than the electrode response. Protection has to come from flow or ratio, with acid stopping first and caustic last, and cross-limits during daily rate changes.
- Money and I/O do not cover everything asked for. Welch's trim valve, Steven's NIR and a second retractable electrode cannot all be bought, there is one PLC slot, and both AI and AO are short. A professional spends on pH reliability and defends what is left out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Inline pH set point is converted from the customers' bench pH, not copied from it. | Finds the shared customer window, bench pH 8.0 to 9.0 (Magnolia 7.5-9.0, Delta 8.0-10.0), aims near 8.5, and converts to neat-paste inline pH using the pilot pairs taken after the Feb 16 re-standardization. Inline set point 8.9 to 9.05 (about 8.98); inline limits about 8.5 to 9.45. |
| c2 | 7 | Titration is turned into a caustic tolerance and compared with ratio-control error. | States that bench pH 8.0 to 9.0 is only about 0.37 to 0.45% of the caustic in total, about +/-0.2% around 8.5 (narrowest lot L-2607, -0.19/+0.18%). Shows that flow ratio alone cannot hold it: acid lots vary about +/-1.6% and caustic +/-1.4%, and even with lot correction the combined error is about 0.4%. Concludes pH feedback is essential. |
| c3 | 8 | Plant loop time constant is calculated from plant hold-up and product flow at both rates. | Loop hold-up about 175 gal (97 ft at 0.74 gal/ft, about 72 gal, plus 2.5 + 38 + 60 + 3), leaving out the product line and CIP bypass. Product flow 11.6 gpm. Time constant about 15 min at 6,000 lb/h and about 38 min at 2,400 lb/h (accept +/-10%). Says the pilot value (about 10 min) does not transfer. |
| c4 | 7 | pH electrodes are placed at AN-2, for stated reasons that use transit time. | Both electrodes at AN-2, about 6.5 s after the mixer outlet. Rejects AN-1 (about 0.7 s, paste still streaked; pilot needed about 4 s), AN-3 (after the cooler, about 22 s, cold wall coats the electrode) and AN-4 (about 47 s, far too late), and departs openly from Welch's AN-4. |
| c5 | 9 | pH loop is linearized through the titration curve and its gain changes with production rate. | Controller acts on excess caustic (or pH passed through a breakpoint table from the titration), not raw pH. Output trims the caustic ratio. Numeric gain and reset for both rates, derived from plant time constant and delay (about 15 to 45 s). Gain in % caustic per % excess is roughly 4 to 20 at full rate, reset about 4 to 15 min. Gain at 2,400 lb/h is about 2.5 times the full-rate value if the output is a ratio trim, or unchanged if the output is lb/h of caustic, with the reason given. |
| c6 | 8 | Acid meter is the 1 inch CM-25, justified by pressure drop with cold viscous acid. | Works out meter loss at 2,327 lb/h with 76 F acid (about 1,430 cP): CM-25 about 11 psi, CM-15 about 140 psi. Adds loop 45, quill 5 and line about 19 psi: total about 81 psig with CM-25, below the 92 psig weep point; over 200 with CM-15. Accepts the CM-25's poorer turndown accuracy (about 0.26% at 932 lb/h) because pH trim removes a steady bias. Rejects the orifice: pipe Reynolds number about 10. |
| c7 | 5 | Acid rate is set by pump speed, not by a throttling valve. | P-401 is a positive displacement gear pump, so acid flow is controlled by the stores VFD from FT-401. No control valve on its discharge; says a throttling valve would only raise pressure and lift the relief. Any acid shutoff valve is interlocked so the pump stops as it closes. |
| c8 | 8 | Caustic control valve is sized with a viscosity correction and the Cv 1.0 trim is chosen. | Flow about 0.81 gpm, pressure available about 12 to 15 psi at the 66 psig header low. Water-like Cv about 0.27 is corrected for viscosity (52 cP at 80 F, 74 at 70 F; valve Reynolds number about 30 to 75) to about 0.6 to 0.85. Picks trim 1.0 and checks opening at the night rate (about 20 to 35%). |
| c9 | 9 | Loss of caustic trips acid on caustic flow or ratio, with low pH only as backup. | Primary trip is low caustic flow or low caustic-to-acid ratio, acting within a few seconds and stopping P-401 and closing the acid valve. Gives numbers: spare alkalinity is only about 0.4% of demand, so it lasts about 3 to 4 s of feed averaged over the loop, and the first pass is already about 6% short. Electrode response is 28 to 61 s. Uses the PP2-08 event. Caustic shuts last, after acid is proven stopped. |
| c10 | 7 | Rate changes are cross-limited so caustic leads acid up and lags it down. | Acid set point is limited by measured caustic flow, and caustic set point by the higher of demand and measured acid. Caustic leads on increase, acid leads on decrease. Explained or drawn clearly enough to program. Does not leave acid as the wild flow with caustic simply following. |
| c11 | 7 | Purchase list fits \$56,000 with freight and the I/O assignments fit the rack. | Total with 2.5% freight is correct and at or below \$56,000 (a sound list is about \$53,000 to \$55,000). Includes two retractable pH assemblies and heat tracing for the caustic drop. Every point is assigned: AO needs 3 against 2 spare and AI about 9 or 10 against 6, so the one empty slot takes the combination 4 AI / 2 AO card. All lead times make June 12. |
| c12 | 5 | NIR, density-for-active and the trim valve are each declined for technical reasons. | NIR: \$58,500 alone exceeds the fund and takes 22 weeks; active follows from metered flows (pilot agreed within 0.3%). Density: changes only about 0.0005 g/mL per 1% active, swamped by air and repeatability. Trim valve: valve resolution of about 0.4 to 0.9% of caustic flow is smoothed by the loop hold-up to well under +/-0.2%, so it is not needed. |
| c13 | 8 | P&ID is a complete, readable, standard-looking sheet that matches the design. | One 11x17 sheet based on N-400-PF-01, with ISA-style bubbles and tags, signal lines, the acid speed loop, caustic and water flow loops, pH trim into the ratio, two electrodes at AN-2, shutoff valves with fail positions, interlock symbols, heat tracing, loop temperature, pressure and recirculation proof, and an updated title block and revision. No overlapping or cut-off text; a programmer could follow each loop. |
| c14 | 4 | First page lets Donna decide, and tags and numbers agree across all three files. | Page one states the recommendation, total cost, and what is given up, and departures from Welch's concept are explained briefly. Tags, set points, Cv, trip settings and cost match in report, workbook and P&ID. Workbook calculations are live formulas. |

Fatal mistakes:

- Low pH, read by the electrode, is the only automatic protection against loss of caustic, so the loop fills with acid gel before anything trips.
- The inline controller is set at or near 8.5 with no conversion, so product sits at about bench pH 8.0 and roughly half of it fails Delta's lower limit.
- The purchase list exceeds \$56,000 with no compliant version offered.
- One of the three requested files is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
