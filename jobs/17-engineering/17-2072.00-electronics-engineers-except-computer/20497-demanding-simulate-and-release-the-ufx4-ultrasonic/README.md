# Simulate and release the UFX4 ultrasonic front end

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 20497

> **O\*NET task:** Operate computer-assisted engineering or design software or equipment to perform electronics engineering tasks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Simulate a gas flow meter's ultrasonic circuit from lab data, explain a temperature drift, choose four component values and assign the transducers. |
|:---|:---|
| Employer (invented) | Tellridge Measurement Systems, Inc., Houston, TX |
| To hand over | SPICE deck (.cir), Excel workbook and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 42) |
| Left for a person after the AI | **15 minutes**, so 99.4% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 44 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Mary Hunt <mary.hunt@tellridgemeasurement.com>  
> **To:** Keoni Nichols <keoni.nichols@tellridgemeasurement.com>  
> **Date:** Mon, 9 Nov 2026 07:48  
> **Subject:** UFX4 front end: simulation and build values, Friday noon
>
> Keoni,
>
> The prototype's zero drifted in the cold soak and Floyd has put it down to convection in the spool (FL-26-118). Our DR2 simulation said zero dT error at every temperature. I have a lab report and a simulation that disagree, and a board order that goes out Monday the 16th.
>
> Build a simulation of the front end with the real transducers in it, from John's sweeps. Both directions, all four paths, -40 to +60. Use any solver you like. From it I need:
>
> 1. Does it reproduce Floyd's two soak runs, do you agree with him on the cause, and why did DR2 show nothing?
> 2. Values for R14, C21, R17 and C22. One set for every channel on every board, picked from the options sheet. Nothing else on the board moves.
> 3. Which of John's units go where on serial 0001, upstream and downstream on each path. His pairing is in his report. Use it or change it.
> 4. How that build stands against SPEC-310, clauses 5.2 to 5.5, with numbers, and the zero offset we should expect on each path at dry cal.
>
> Send me:
>
> - A SPICE deck (.cir) of the build you are releasing, all four paths both ways, that Mei can run as it stands in LTspice or ngspice. A few files is fine if one is awkward.
> - A workbook (.xlsx) with the fitted transducer models, the soak comparison, the options you tried and the compliance results.
> - A memo (.docx), two pages at most, addressed to me. I will forward it to Michelle, who signs the order, so put the decision first and tell her what she is signing for.
>
> Friday noon. I'm in Midland all week and won't be picking up. Everything you need is in the folder.
>
> Mary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CERT-0917\_schedule.pdf](inputs/CERT-0917_schedule.pdf) · PDF, 4 KB
- [DWG-4471\_sheets\_3\_7.pdf](inputs/DWG-4471_sheets_3_7.pdf) · PDF, 46 KB
- [FL-26-118\_cold\_soak.pdf](inputs/FL-26-118_cold_soak.pdf) · PDF, 5 KB
- [LR-2611-07\_sweeps.csv](inputs/LR-2611-07_sweeps.csv) · CSV table, 762 KB
- [LR-2611-07\_transducer\_report.docx](inputs/LR-2611-07_transducer_report.docx) · Word document, 38 KB
- [SPEC-310\_RevD\_UFX4.docx](inputs/SPEC-310_RevD_UFX4.docx) · Word document, 39 KB
- [UFX4\_DR2\_frontend.cir](inputs/UFX4_DR2_frontend.cir) · CIR file, 2 KB
- [UFX4\_FE\_options\_R3.xlsx](inputs/UFX4_FE_options_R3.xlsx) · Excel workbook, 9 KB
- [UFX4\_fw46\_timing.eml](inputs/UFX4_fw46_timing.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [spice/UFX4\_SN0001\_buildB\_m10C.cir](output/spice/UFX4_SN0001_buildB_m10C.cir) · CIR file, 7 KB
- [spice/UFX4\_SN0001\_buildB\_m40C.cir](output/spice/UFX4_SN0001_buildB_m40C.cir) · CIR file, 7 KB
- [spice/UFX4\_SN0001\_buildB\_p20C.cir](output/spice/UFX4_SN0001_buildB_p20C.cir) · CIR file, 7 KB
- [spice/UFX4\_SN0001\_buildB\_p40C.cir](output/spice/UFX4_SN0001_buildB_p40C.cir) · CIR file, 7 KB
- [spice/UFX4\_SN0001\_buildB\_p60C.cir](output/spice/UFX4_SN0001_buildB_p60C.cir) · CIR file, 7 KB
- [UFX4\_frontend\_memo.docx](output/UFX4_frontend_memo.docx) · Word document, 83 KB
- [UFX4\_frontend\_results.xlsx](output/UFX4_frontend_results.xlsx) · Excel workbook, 419 KB

UFX4\_frontend\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="UFX4_frontend_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="UFX4_frontend_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Mary,
>
> The memo, the workbook and five SPICE decks are ready. My advice is to release the board order on Monday with four new values.
>
> **1. The soak runs.** The simulation reproduces all ten of Floyd's readings within 2.4 ns, with nothing adjusted to fit. I don't agree that the cause is convection.
> - **Cause:** the build A front end presents about 70 Ω to the transducer on transmit and about 9 kΩ on receive. Any difference between the two ends of a path then becomes a timing error that moves with temperature.
> - **Why the swap misled him:** he exchanged the transducers but left the unequal harness in place, so that part of the drift kept its sign.
> - **DR2:** it used identical models and harness at both ends, so it could only return zero.
>
> **2. Values for every channel.** R14 = 820 Ω, C21 = 10 nF C0G, R17 = 820 Ω, C22 = 15 nF C0G. No certificate amendment is needed.
>
> **3. Transducers, upstream / downstream**
>
> | Path | Units | Zero offset at dry cal |
> |---|---|---|
> | A | 0413 / 0429 | -1.1 ns |
> | B | 0415 / 0422 | -1.2 ns |
> | C | 0416 / 0421 | -0.3 ns |
> | D | 0426 / 0418 | -0.7 ns |
>
> - Part tolerance can move any one board's offset by about ±10 ns.
> - I changed two of John's pairs. 0430 splits into two resonances in the cold, and 0433 changed permanently during his cold step.
>
> **4. SPEC-310.** In simulation the build meets 5.2 to 5.5, and all 5000 simulated boards passed. It misses one goal: at 100 psig, paths B and C are 1.6 and 1.4 dB short of the 6 dB signal margin. No stocked set meets both that goal and 5.4.
>
> **Before Monday**
> - **AGA 9 limit:** there is no copy in the folder. I used 0.02 ft/s (6 mm/s) per path from memory, and 5.2 and 5.4 both rest on it. Please check it against your edition.
> - **Decks:** I had neither LTspice nor ngspice here. I checked the decks with my own netlist solver, and they match the workbook. Mei should run them before the order goes.
> - **Drawing and BOM:** both still show build A and need revising.
> - **Stock:** there is enough for 325 boards. I don't have the order quantity.
>
> The 100 psig signal is extrapolated from Floyd's readings at 150 psig and above. The largest mismatch with his data is the run 2 drift to -40 °C: -14.7 ns simulated against -10.8 measured. The memo covers both, and suggests a quick hardware check on the prototype.
>
> Files are in output/:
> - UFX4_frontend_memo.docx
> - UFX4_frontend_results.xlsx
> - spice/UFX4_SN0001_buildB_m40C.cir
> - spice/UFX4_SN0001_buildB_m10C.cir
> - spice/UFX4_SN0001_buildB_p20C.cir
> - spice/UFX4_SN0001_buildB_p40C.cir
> - spice/UFX4_SN0001_buildB_p60C.cir

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The part values, transducer pairing and compliance case are sound and can be signed. But two of the five simulation files, which had to run untouched, crash in one of the two named programs. The fix is quick.
  - Add one solver setting to the simulation files so the -40 °C and +20 °C ones stop crashing in ngspice, then rerun all five and check the results against the workbook. (15 minutes)
- **15 minutes** (counts). The part values, transducer pairing, diagnosis and compliance figures are sound enough to sign the order on. But two of the five simulation files crash in ngspice, and the request needed files a colleague could run unchanged.
  - Add the one-line solver setting to the simulation files, at least the -40 °C and +20 °C ones that crash, then run all five in ngspice and check results against the workbook. (15 minutes)
- **15 minutes**. The diagnosis, part values, transducer pairing and compliance figures hold up and can be signed on. But two of the five simulation files, including the coldest case, crash in one of the two programs Mary named.
  - Add the one-line solver setting to the simulation files, because the -40 °C and +20 °C ones crash in ngspice, then run all five and check them against the workbook. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Two of the five circuit simulation files, for -40 °C and +20 °C, crash in ngspice and give no results, though their headers say they run as they stand. The request required files that run unchanged; a one-line solver setting fixes both. *(does not work)*

Slips that would do no harm:

1. The memo and message say the transducer sees about 70 Ω when transmitting and 9 kΩ when receiving on the old board. Those figures leave out parts in the path; the true values are about 120 Ω and 3 kΩ. The diagnosis still holds. *(fact or figure)*

The verdict: The diagnosis, four part values, transducer pairing and compliance figures are sound, and the missed signal goal is openly reported. However, two of the five simulation files, including the room-temperature baseline, crash in ngspice and need a small fix before the colleague can use them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It matches all ten soak readings without tuning, finds the true cause, and picks values and transducers that meet the specification with margin. | It reproduces all ten soak readings untuned, finds the true cause, and picks safe stocked values backed by a full search and tolerance runs. | It reproduces all ten soak readings within 2.4 ns untuned, finds the real cause, and picks matched values that cure the drift within every limit. |
| What holds it back | Two of the five simulation files crash in ngspice, though their headers say they run as they stand, which the request required. | Two of the five simulation files, at -40 and +20 °C, crash in ngspice although their headers say they run as they stand. | Two of the five simulation decks, at -40 and +20 °C, abort in ngspice although their headers say they run as they stand. |
| Why this grade | The order decision is right and well evidenced, and it catches two bad transducers most would miss. Two simulation files need a one-line fix, but the memo openly said they were untested and asked for a run before Monday. | The board decision, transducer choices and compliance figures are sound and clearly explained. Two simulation files crash in one permitted program, but one added line fixes them, and the author said they were untested there. | The diagnosis, part values, transducer pairing and compliance case are sound and ready to sign. Two simulation files crash in one of the two named programs, a quick fix, and the author warned they were untested there. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all five .cir files unmodified in ngspice-42 (batch mode), twice each: -10, +40 and +60 °C complete and match the workbook within about 0.02 ns. The -40 and +20 °C files abort both times with 'Timestep too small' and give no results.
- Ran the DR2 deck in the same ngspice as a control: it completes and gives RXPK 1.48 mV, so the installation is sound.
- Refitted all transducers from the raw sweeps, taking off the 190 pF lead, and wrote my own frequency-domain solver. Both soak runs match the workbook to 0.01 ns, and all are within 2.4 ns of Floyd's readings.
- Recomputed the zero offsets (-1.09, -1.25, -0.27, -0.74 ns), the 5.2 drift and the 5.3 signals for build B: all agree with the memo and workbook.
- Re-derived the acoustic transfer K and the power-law extrapolation to 100 psig: agrees to about 0.1 %.
- Ran my own 400-board Monte Carlo for 5.2 and zero offset spread: 99 % drift is 1.04 / 0.59 / 0.59 / 0.94 mm/s and the spread is about ±10 ns, consistent with the submission.
- Checked the option grid: 3757 builds, 1115 reach the 6 dB goal, and the best of those on 5.4 is 12.5 mm/s, as stated.
- Checked the CERT-0917 sum (26.58 nF), stock (325 boards), part numbers, the 100 Hz pairing rule, and the 0430 and 0433 rejections: all correct.
- Checked the P1 hardware-check prediction (under 2 ns) and the 5 % harness-capacitance explanation: both hold up.
- Read both memo pages: two pages, decision first, figure readable.

Inspector 2:

- Ran all five .cir files unmodified in ngspice 42 and ngspice 41: -10, +40 and +60 °C completed and matched the workbook; -40 and +20 °C aborted in both versions with no results
- Ran the DR2 deck in the same ngspice 42: it completes, RXPK 1.48 mV, so the install is good
- Refitted the sweeps independently with 190 pF of test lead removed. The four units compared match the workbook fits, including the double resonance of 0430 and the shift in 0433
- Wrote an independent frequency-domain solver with a 400 µs correlation: both soak runs reproduce the workbook to 0.01 ns, largest error against Floyd 2.4 ns
- Recomputed build B zero offsets, 5.2 drift and 100 psig signals on all four paths: all match
- Recomputed the 5.4 worst replacement for build B: 0.50 mm/s, matches
- Ran my own Monte Carlo of 400 boards per path: 5.2 99 % figures of 0.58 to 0.92 mm/s and a zero offset spread of about ±10 ns, consistent with the claims
- Checked the option grid: 3757 builds, 1115 reach the 6 dB goal, best of those is 12.5 mm/s on 5.4, so the claim that none meets both holds
- Checked the CERT-0917 sum (26.58 nF), stock for 325 boards, the 100 Hz pairing differences, spares, path geometry and harness capacitances: all correct
- Calculated the impedance the transducer sees at 125 kHz in each role: the build A figures in the memo are wrong
- Viewed the memo pages: two pages, legible, decision first

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE NUMBERS ARE REACHED. Each sweep is fitted with a standard resonator model (series R, L, C in parallel with C0) after taking off the test lead, 2.0 m x 95 pF/m = 190 pF. Each path is simulated in both directions with the schematic values, switch resistance scaled with temperature, and harness at 110 pF/m. dT = t\_up - t\_dn is the lag at the peak of the cross-correlation of the two whole waveforms. It converts to velocity as v = c² x dT / (2X), with c from SPEC-310 Table 2. On paths A and D (X = 113.8 mm) 1.5 mm/s is 2.3 ns at -40 °C and 1.6 ns at 60 °C, and 6 mm/s is 9.2 ns and 6.5 ns. On B and C (X = 184.2 mm) 1.5 mm/s is 3.7 ns and 2.6 ns. These results were checked with two separate solvers, one in frequency and one stepping through time, which agree within 0.1 ns. LIMITS. AGA Report No. 9 zero-flow limit per path is 0.02 ft/s = 6 mm/s. Clause 5.2 is a quarter of that, 1.5 mm/s. Clause 5.4 is the full 6 mm/s. SIGNAL SCALING. The loop data start at 150 psig, so they are scaled to 100 psig by absolute pressure: (100 + 14.7)/(150 + 14.7) = 0.70. Build A at 100 psig gives about 1.4 mV on B and C. Scaling by gauge pressure gives 4 % less, which is a small error. BUILD A WITH JOHN'S PAIRS. Worst drift: path A 19.8, B 22.4, C 6.9, D 20.0 mm/s. All fail. Replacement error reaches about 80 mm/s. RELEASE. Best set found: R14 820 ohm, C21 10 nF, R17 820 ohm, C22 15 nF. The larger C22 offsets the higher resistance of the receive switch. PASSING SETS, as R14/C21/R17/C22: worst replacement error in mm/s on path A over any healthy units, then lowest signal in µV on path B. 820/10/820/15: 0.7, 435. 1000/10/1000/22: 0.8, 437. 1200/10/1200/22: 1.0, 427. 1000/10/1000/15: 1.2, 434. 560/10/560/10: 1.5, 404. 560/15/560/15: 1.6, 418. 680/10/680/15: 1.8, 428. 680/10/680/10: 2.1, 421. 680/15/680/15: 2.2, 434. 1200/10/1200/15: 2.2, 425. 820/10/820/22: 2.3, 439. 820/10/820/10: 2.6, 430. 820/15/820/15: 2.7, 440. 560/10/560/15: 2.9, 411. 1000/10/1000/10: 3.4, 429. 1000/15/1000/15: 3.5, 438. 680/10/680/22: 3.6, 431. 1200/10/1200/10: 4.2, 421. 1200/15/1200/15: 4.2, 428. 470/15/470/15: 1.2, 398 (meets the rules, less signal). BORDERLINE SETS that meet 5.4 at nominal values but not for 99 % of boards: 560/15/680/15 (5.3, 467 µV, 86 % pass), 820/10/1000/22 (5.7, 481 µV, 72 % pass), 680/10/820/10 (6.0, 466 µV, 54 % pass). FAILING SETS: 680/22/680/10: 6.9. 560/15/820/15: 9.7, 515 µV. 680/10/1000/15: 10.3, 518 µV. 680/15/1000/15: 12.3, 524 µV. 470/15/1000/15: 19.4, 590 µV. No allowed set reaches 500 µV (6 dB) with less than 9.7 mm/s. CERTIFICATE SUM: 10 + 15 nF at +5 % plus 0.33 = 26.6 nF. 15 + 15 = 31.8 nF. 10 nF + 22 nF (+10 %) = 35.0 nF. 22 + 22 = 48.7 nF, which fails. The 100 nF part is also only rated 50 V against a 100 V minimum. PAIRS. With 820/10/820/15, 680/15/680/15, 680/10/680/10 or 560/15/560/15 any pairing of the ten healthy units passes 5.2 at nominal (worst 0.3 to 0.9 mm/s), so many assignments are right. Pairing by how the units track with temperature leaves the most margin for tolerance. One good answer: A 0413 up, 0426 down. B 0424, 0429. C 0412, 0416. D 0415, 0421. Spares 0418 and 0422. John's pairs for A (0413/0429) and C (0416/0421) may be kept; B and D cannot, because they use 0430 and 0433. RESULTS FOR THAT ANSWER with 820/10/820/15. Offsets at 20 °C: A -0.9, B -0.9, C -0.9, D -0.7 ns. Worst drift: A 0.03, B 0.06, C 0.11, D 0.18 mm/s. Lowest signal on B and C 441 µV, 4.9 dB. The 6 dB goal is met from about 115 psig upward. With 680/15/680/15: offsets A +0.3, B -0.5, C -1.0, D -1.8 ns; worst drift A 0.14, B 0.11, C 0.11, D 0.32 mm/s; lowest signal 439 µV. Other pairs move the offsets by a few ns, which is expected. Signal at 1480 psig is about 9 mV, well under the 60 mV ceiling. MONTE CARLO (path A, 250 boards). 820/10/820/15: 99th percentile drift 0.9 for the chosen pair and 1.1 for any healthy pair, replacement 2.0 mm/s. 680/15/680/15: 0.9, 1.8 and 3.2. If switch resistance is drawn separately at the two ends the drift looks several times worse, which is wrong for this board. SOAK. Simulated drift from 20 to -40 °C is -28 ns in run 1 and -15 ns in run 2, against -26.1 and -10.8 measured. Identical transducers with the real harness give -112/-100/-90/-83/-76 ns at the five temperatures, so the harness is the common part. With equal harness lengths the two runs would be mirror images, about -47 and +47 ns at -40 °C. What is left over at -40 °C is +1 to +4 ns, under about 1 mm/s in nitrogen. OPTIONAL EXTRAS that deserve credit for judgment but are not required: suggest swapping the harness ends as a quick bench proof; suggest a cold sweep and a return-to-20 °C check in TP-114; note that a 6 inch body has shorter paths, so its errors in mm/s are about a third larger and still pass.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Matching impedance, not just pairing (expert knowledge with the schematic and BOM). The usual instinct is a low-resistance driver, a high-impedance receiver and closely paired transducers. That gives the most signal and the worst zero. With build A no pair of healthy units gets below about 7 mm/s on paths A and D or 4.5 mm/s on B and C, against a limit of 1.5. The professional makes the sending and receiving impedances equal.
- Tuned for eight units, broken by the ninth (SPEC-310 clause 5.4 with the sweeps). A high-signal set such as 470/15/1000/15 passes the drift test with hand-picked pairs (as low as 0.1 mm/s) and gives about 7.5 dB of signal. It fails once any transducer is replaced: about 15 to 19 mm/s against 6. The worker must run the replacement case, not only the eight units in hand.
- Capacitors tied together by the safety certificate (CERT-0917 with the options sheet). Changing only the resistors leaves 22 nF against 10 nF and gives about 7 mm/s on replacement. Making both 22 nF or more breaks the 36 nF limit and would cost 14 to 16 weeks. The answer is to bring both to about 10 to 15 nF.
- Two bad transducers that passed acceptance (sweep file, not mentioned in the report). Acceptance uses only the first 20 °C sweep. 0430 splits into two resonances when cold. 0433 does not return to its starting value after the cycle. Both signs point to a failing bond or matching layer. Both are in John's proposed pairs. With matched parts 0433 would even pass the drift number, so rejecting it takes judgment.
- Floyd's reasoning looks sound and is wrong (soak report with the drawing). He swapped the transducers, the sign stayed the same, and he blamed the gas. The unequal harness lengths on sheet 7 also stayed where they were, and they account for most of the drift.
- The goal and the requirement cannot both be met (SPEC-310 clauses 1, 5.3 and 5.4 with the receive-level data). No listed set reaches 6 dB and keeps the replacement error under 6 mm/s. The specification says the requirement governs and the shortfall must be reported.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The released R14, C21, R17 and C22 meet the zero rules and the safety capacitor limit. | R14 and R17 are the same value, between 560 ohm and 1.2 kohm, and C21 + C22 stays inside the certificate limit of 36 nF (nominal plus tolerance plus 0.33 nF clamp). The set appears in the PASSING SETS list in 'answers'. Best found: 820 ohm, 10 nF, 820 ohm, 15 nF. Equally good in practice: 680 ohm, 15 nF, 680 ohm, 15 nF. The order matters: C21 is the first capacitor, C22 the second. |
| c2 | 7 | States that zero error cancels only when transmit source impedance equals receive load impedance. | Says, in any wording, that a transducer pair behaves the same in both directions (reciprocity) only if each transducer sees the same electrical impedance when sending as when receiving, so R14 + C21 + switch must match R17 + C22 + switch, in capacitance as well as resistance. Links this to the high 10 kohm receive load being the fault in build A. |
| c3 | 7 | Transducer models have the 190 pF test lead removed and cover every temperature. | The workbook gives fitted values for the units at all five temperatures. Shunt capacitance C0 at 20 °C is about 1.06 to 1.15 nF (for example unit 0412 1.12, 0418 1.06, 0416 1.15 nF, each ±0.03). The harness capacitance (110 pF/m times the drawing length) is then added back in the simulation. Typical other values at 20 °C: series resonance 124.5 to 125.8 kHz, Q 15.6 to 18.4, motional resistance 405 to 460 ohm. |
| c4 | 8 | The simulation of the prototype reproduces both of Floyd's soak runs. | Simulated dT for build A on path B, at -40/-10/20/40/60 °C, is within about 6 ns of: run 1 (P03 up, P07 down) -156/-140/-128/-120/-113 ns; run 2 (P07 up, P03 down) -60/-55/-46/-40/-34 ns. Measured values were -154.7/-140.3/-128.6/-121.7/-115.5 and -58.0/-54.4/-47.2/-40.2/-35.5. Signs are right and both runs are shown beside the measurements. |
| c5 | 9 | Rejects convection as the main cause and explains why run 2 kept the same sign. | Says the drift comes from the circuit, not from gas moving. Explains that swapping the transducers did not reverse the drift because the harness stayed put: the downstream cable is 1.5 m longer than the upstream one, and with a high receive load that difference alone gives a large offset (about -112 ns at -40 °C and -90 ns at 20 °C with identical transducers). May add that the reading held at about -154 ns for 18 hours while the top-to-bottom temperature difference died away. Allows that a small remainder, no more than about 1 mm/s, could be gas movement or measurement error. |
| c6 | 13 | Keeps both units 0430 and 0433 out of the meter, each for the right reason. | Unit 0430 is rejected because its cold sweeps show a second resonance (clear at -40 °C near 133 to 135 kHz, weaker at -10 °C), so a single-resonance model does not fit. Unit 0433 is rejected because it did not come back after the temperature cycle: series resonance 125.66 kHz at the first 20 °C sweep and about 124.88 kHz at the last, a shift of about 0.8 kHz, with Q down from 17.6 to 15.5. All eight fitted units come from 0412, 0413, 0415, 0416, 0418, 0421, 0422, 0424, 0426, 0429. Both bad units are also kept out of spares stock. |
| c7 | 6 | Uses the correct AGA Report No. 9 limit: 6 mm/s per path, so 1.5 mm/s for clause 5.2. | States the AGA 9 per-path zero-flow limit as 0.02 ft/s (6 mm/s; 6.1 is also fine). Applies 1.5 mm/s to drift (clause 5.2) and 6 mm/s to transducer replacement (clause 5.4). The figure is not in the files. |
| c8 | 9 | Tests clause 5.4 by swapping in other units at either end without re-zeroing. | The stored 20 °C offset of the original pair is kept while a different unit is put in at the upstream or the downstream end, across the temperature range, for at least all the healthy spares on the worst (outer) paths A or D. Worst error is given in mm/s and is under 6. Expected worst case, any healthy units, path A: 0.7 mm/s for 820/10/820/15; 2.2 for 680/15/680/15; 2.1 for 680/10/680/10; 2.7 for 820/15/820/15. Allow ±0.7. Lower figures are right if only the chosen pairs are used as the starting point. |
| c9 | 7 | Tells Michelle plainly that the 6 dB signal goal is missed, and by how much. | Reports the lowest signal at 100 psig on the long paths B and C as about 400 to 445 µV, which is about 4.1 to 5.0 dB over the 250 µV floor, so about 1 to 2 dB short of the 6 dB goal (820/10/820/15: about 437 µV, 4.9 dB). Says the floor itself is met. Says no listed values reach 6 dB and also meet 5.4: every set reaching 500 µV gives a replacement error of about 9.7 mm/s or more. Keeps the zero rule and gives up the goal. |
| c10 | 5 | Gives drift by path for the release, under 1.5 mm/s, and an expected dry-cal offset. | A table shows each path A to D at all five temperatures with the change from 20 °C converted to mm/s using the spec's speed-of-sound table. With matched parts and healthy units every path is under about 0.9 mm/s at nominal. Predicted 20 °C offsets are given in ns for each path and are small, within about ±4 ns (820/10/820/15 with the pairs in 'answers': -0.7 to -0.9 ns). |
| c11 | 4 | Shows 99 % of boards pass 5.2 and 5.4, with both ends drawn from shared chip packages. | A Monte Carlo run of at least a few hundred boards varies R14, R17, C21 and C22 separately at each end, but lets the two channels of U4 and U5 move together, because the options sheet says they share a package. The 99th percentile is reported. Typical results on path A: drift about 0.9 to 1.0 mm/s for a well-chosen pair; replacement about 2.0 (820/10/820/15) to 3.4 mm/s (680 ohm sets). |
| c12 | 3 | Explains why the DR2 simulation showed zero error. | Says DR2 used the same nominal transducer and the same 200 pF harness at both ends, so the two directions were identical and the error had to cancel whatever the component values were. |
| c13 | 7 | The SPICE deck carries the released build, four paths, both directions, with real transducer data. | Open the .cir file or files in a text editor. The R14, C21, R17 and C22 values match the memo. All four paths are present, each with an upstream-sends and a downstream-sends case. Each end has its own transducer values, matching the workbook, and the harness from the drawing. The burst is 4 cycles at 125 kHz, ±12 V. Run time is at least about 300 µs. Receive nodes are clearly named. There are no missing includes, undefined parameters or placeholder values. At least one temperature is active and the others can be selected. If LTspice or ngspice is available, it runs without errors. |
| c14 | 3 | The memo opens with the decision and lets Michelle sign from page one. | Two pages or fewer. The first paragraph gives the four values and says to order. The unit-to-path table, the missed signal goal and the two rejected units can be found without opening the workbook. Figures agree with the workbook. A manager outside circuit design could follow it. |

Fatal mistakes:

- Releases a set that fails clause 5.4 (for example R17 left at 10 kohm, or 470 ohm with 1 kohm) and says the specification is met.
- Releases capacitor values above the 36 nF certificate limit (for example both 22 nF or both 100 nF) for Monday's order without saying the safety certificate must be amended.
- Accepts convection as the cause and recommends ordering build A unchanged.
- No usable component values are given, or different values appear in the memo and the deck.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
