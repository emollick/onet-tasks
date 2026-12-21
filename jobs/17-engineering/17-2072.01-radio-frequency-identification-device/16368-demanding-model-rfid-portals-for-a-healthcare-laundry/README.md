# Model RFID portals for a healthcare laundry

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16368

> **O\*NET task:** Create simulations or models of radio frequency identification device (RFID) systems to provide information for selection and configuration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working simulation of two RFID read points at a hospital laundry, run the customer's cases, and recommend equipment and settings within budget. |
|:---|:---|
| Employer (invented) | Panhandle Scale & Controls, Bridgeport, NE (customer: Wildcat Hills Healthcare Linen Cooperative, Gering, NE) |
| To hand over | Working model (Excel or Python), completed Schedule A workbook with priced equipment list, and a report of up to four pages |
| Time a person needs from scratch | **50 hours** (three estimates: 46, 50, 60) |
| Left for a person after the AI | **3 hours 30 minutes**, so 93% of a person's time is saved (three judges: 3 hours, 3 hours 30 minutes, 3 hours 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 64 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Hamilton, Director of Operations, Wildcat Hills Healthcare Linen Cooperative, Gering  
> **To:** RFID desk, Panhandle Scale & Controls, Bridgeport  
> **Cc:** Justin Hawkins, Paul Ward  
> **Date:** Monday, June 8, 2026  
> **Subject:** Quotation 26-0417: model required before we go further
>
> I have your quotation 26-0417 for reading tagged linen at our two shipping lanes and at the soiled cart scale. It says 99.5% or better per cart. I want to see that worked out for our carts, at our speeds, in our building, before I take it to the board on Tuesday, June 23.
>
> Build a working model of both read points and use it to tell me what equipment to buy and how it is to be set. If the quotation is right, show me. If it should change, show me that.
>
> My conditions are in CR-2026-11. Read all of it. The cases I want run are listed in Schedule A.
>
> I need three things by Thursday, June 18:
>
> 1. The model, as an Excel workbook or a Python script with its input file. My staff will change the inputs and run it themselves.
> 2. Schedule A (.xlsx), every line filled in, and the equipment list on its second sheet completed and priced.
> 3. A report to me, Word or PDF, no more than four pages. Put your recommendation for each read point first: reader, antennas and positions, reader setting, RF mode, session, anything else that has to be bought or changed. Then how the model works, how well it matches the May trial, what drives the result, and how sure you are of it.
>
> The board has a treasurer, Judy Stevens, who will ask why each item is on the list. Write it so that I can answer her without calling you.
>
> Attached: the conditions, Schedule A, our lane log for May 11 to 23, Pedro's drawing M-214, the floor notes from Rosa and Pedro, your quotation, your equipment data, and Paul's trial report with his records and the reader export.
>
> I do not want a range where a number can be given, and I do not want a number without knowing where it came from.
>
> Diane Hamilton

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-11\_Conditions\_for\_RFID\_model.pdf](inputs/CR-2026-11_Conditions_for_RFID_model.pdf) · PDF, 4 KB
- [Dock\_and\_floor\_notes.docx](inputs/Dock_and_floor_notes.docx) · Word document, 37 KB
- [Equipment\_data\_26-0417.pdf](inputs/Equipment_data_26-0417.pdf) · PDF, 6 KB
- [M-214\_revC\_shipping\_lanes.pdf](inputs/M-214_revC_shipping_lanes.pdf) · PDF, 35 KB
- [Quotation\_26-0417\_revA.pdf](inputs/Quotation_26-0417_revA.pdf) · PDF, 4 KB
- [Schedule\_A\_cases.xlsx](inputs/Schedule_A_cases.xlsx) · Excel workbook, 7 KB
- [Shipping\_lane\_log\_2026-05-11\_to\_05-23.csv](inputs/Shipping_lane_log_2026-05-11_to_05-23.csv) · CSV table, 75 KB
- [Trial\_26-0417\_records.xlsx](inputs/Trial_26-0417_records.xlsx) · Excel workbook, 52 KB
- [Trial\_lane1\_reads\_2026-05-19\_20.csv](inputs/Trial_lane1_reads_2026-05-19_20.csv) · CSV table, 332 KB
- [Trial\_report\_26-0417.docx](inputs/Trial_report_26-0417.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/fit\_from\_trial.py](output/model/fit_from_trial.py) · Python code, 6 KB
- [model/HOW\_TO\_RUN.txt](output/model/HOW_TO_RUN.txt) · text, 2 KB
- [model/rfid\_model.py](output/model/rfid_model.py) · Python code, 22 KB
- [model/RFID\_model\_inputs.xlsx](output/model/RFID_model_inputs.xlsx) · Excel workbook, 16 KB
- [model/RFID\_model\_results.xlsx](output/model/RFID_model_results.xlsx) · Excel workbook, 9 KB
- [model/Run\_model.bat](output/model/Run_model.bat) · BAT file, 1 KB
- [RFID\_model\_report\_26-0417.docx](output/RFID_model_report_26-0417.docx) · Word document, 98 KB
- [Schedule\_A\_cases.xlsx](output/Schedule_A_cases.xlsx) · Excel workbook, 15 KB

RFID\_model\_report\_26-0417.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RFID_model_report_26-0417.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RFID_model_report_26-0417.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> I've built the model, filled in Schedule A with the priced equipment list, and written the four-page report. The quotation should change. The equipment we recommend costs **\$11,291**, which is \$3,473 more than the quotation and \$709 under your limit.
>
> | | Quotation | Recommended |
> |---|---|---|
> | Shipping, design cart (482 pieces, 6.23 ft/s): pieces read | 64.2% | 99.8% |
> | Shipping, design carts at 99.5% or better | none | 93 in 100 |
> | Pieces credited to the wrong lane, per cart | 135 | 0 |
> | Soiled linen: pieces read | 32.8% at the scale | 99.98% at the sort belt |
>
> **What changes**
> - **Shipping:** each lane gets its own reader and four wider-beam antennas, with a screen between the lanes. The readers run in RF Mode 1, Session 2, and are started by your beams.
> - **Pillowcases:** first shift must turn every other one, as second shift does now. Without that the design cart reads 97.2%.
> - **Soiled linen:** the read point moves to the sort belt. The best the scale can do within your budget is 56.9%.
>
> **What is not met:** condition 2.1 is not met on every shipping cart. Seven design carts in 100 fall short, most of them by one piece. Setting the posts 4 ft 6 in apart instead of 5 ft 7 in brings that to about 1 in 100 at no cost, if Pedro confirms the tug clears. The report also says what would meet the need outside section 5.
>
> **Our errors:** the quoted power setting is over the US radio limit, and so was the May trial. The quotation also left out the power supply its setting needs.
>
> **Before we order:** ask the board to approve the money on June 23. We will hold the order until four checks are done:
> 1. **Mode 1 read speed.** It is calculated, not measured. If it falls well short, the 99.8% does not hold.
> 2. **Full carts.** Five loads of about 480 pieces, run at tug speed. The heaviest trial load was 318.
> 3. **The reader's FCC approval.** We need to confirm how it counts antenna gain. If it goes against us, the setting drops and 54 carts in 100 pass, not 93.
> 4. **Pedro's site measurements.** These cover tug clearance, post and screen positions, and where full trucks wait near the sort belt.
>
> Section 3 of the report gives Judy Stevens the reason for each item and, for the main ones, what happens without it. Tax, installation, beam wiring and software are not in the price.
>
> To run the model, your staff change the cream cells in the input workbook and double-click `Run_model.bat`. It needs Python, which is free. The full list takes about 7 minutes. I tested the script but not the double-click file on a Windows computer.
>
> RFID desk, Panhandle Scale & Controls
>
> Files are in output/:
> - RFID_model_report_26-0417.docx
> - Schedule_A_cases.xlsx
> - model/ (start with HOW_TO_RUN.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours**. The equipment choice, pricing and model are sound and honest about shortfalls. But carts waiting at the staging lines, a daily event, can be misread or billed to the wrong lane, and the report says otherwise.
  - Test carts waiting at the other lane's staging line, then move the screen or the waiting line until miscredited pieces stay within 1, and correct the report, drawing and Schedule A. (1 hour 30 minutes)
  - Model a cart waiting in the same lane while another train passes, then correct the claim that beams protect it and add a hold-back distance or a software rule. (75 minutes)
  - Change the four Schedule A cases marked as meeting the 99.5% condition to N, and correct the note and remarks that rely on the easier test. (15 minutes)
- **3 hours 30 minutes** (counts). The buying advice, pricing and model are sound and mostly candid. But carts waiting at the staging lines, a daily event, can be miscounted or billed to the wrong lane, and the report tells the board otherwise.
  - Test a cart waiting at the other lane's staging line, beyond the screen's end; move the screen or waiting spot until miscounts are within limit, then correct the "0 wrong lane" claims. (2 hours)
  - Work out how many pieces a waiting cart loses when another train sets off the reader, add a remedy or clear warning, and correct the report's claim that beam starting prevents this. (75 minutes)
  - Change the four Schedule A cases marked as meeting the 99.5% condition to "N", and reword the note, because some carts in each still fall short. (15 minutes)
- **3 hours 40 minutes**. The equipment advice, pricing and model are sound and candid. But carts normally wait beside these lanes, and the recommended layout then misses or misassigns dozens of pieces without warning, and these counts become hospital invoices.
  - Model a cart waiting at the staging line while another passes in its lane, find a setting or software rule that recovers its early-read pieces, and correct the report's claim. (2 hours)
  - Test a loaded cart waiting at the other lane's staging line, reposition the screen to keep wrong-lane pieces within one, and update the report, drawing and Schedule A. (1 hour 30 minutes)
  - Change the four Schedule A cases marked as meeting the 99.5% condition to N, and correct the note and remarks, because some carts in each fall short. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says starting the readers from the beams protects carts waiting at the staging line. When another train passes, about 50 of a waiting cart's 482 pieces are read early and then missed on its own pass. The 99.8% ignores this, with no warning. *(reasoning or advice)*
2. The "0 pieces in the wrong lane" result was tested only with a cart parked square to the antennas. A cart at the other lane's staging line extends past the screen's end, where roughly 19 to 28 pieces could be miscredited. The limit is 1. *(reasoning or advice)*
3. Schedule A marks four cases as meeting the 99.5% condition although 0.1% to 2.3% of carts in them fall short. The customer's condition covers every cart; the author used an easier 5th percentile test. These should read N. *(fact or figure)*

Slips that would do no harm:

1. The report says 56.9% is the best the soiled scale can do within budget. Setting the same two posts about 8 ft apart gives about 61% at no extra cost. The scale still fails, so the advice stands. *(fact or figure)*
2. The sort belt feed rate is offered as an input staff can change, but it never affects the read result, only the running time. Nothing tells them so. It should be checked against reader speed or labelled. *(does not work)*

The verdict: A strong, working model that matches the trial, rightly rejects the quotation and gives a priced list within budget. But its shipping figures ignore carts waiting at the staging line, which can be read early or by the wrong lane, and four cases are wrongly marked as passing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A working, repeatable model that shows the quotation fails and yields a priced, legal, within-budget fix, with the shortfall on 99.5% stated plainly. | A working, trial-checked model overturns the firm's own quotation and gives a priced, legal equipment list with exact settings, all within budget. | It replaces a failing quotation with a priced, under-budget design, backed by a working model checked against the trial, and admits what is still unmet. |
| What holds it back | It overlooks carts waiting at the staging line, which can be read early or by the other lane, so shipping results are somewhat optimistic. | It misses that carts waiting at the staging line get read early or by the other lane, so shipping figures are too hopeful. | It claims beam-started readers protect waiting carts, but a passing train causes about 50 of a waiting cart's pieces to be missed, with no warning. |
| Why this grade | It answers everything asked, the model runs and repeats its figures, and it admits the firm's own errors. The waiting-cart gap and four generous "Y" marks matter, but most professionals would miss more. | It answers everything asked, admits the 99.5% condition is not fully met and holds the order for tests. The waiting-cart oversight and four generous "Y" marks matter, but most professionals would miss more. | The model runs, the advice is sound and priced, and most traps in the files were caught. But the headline read rate ignores queued carts, the wrong-lane test was too easy, and four lines are wrongly marked as passing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran rfid\_model.py in full (27 cases, 440 s): the figures matched RFID\_model\_results.xlsx, Schedule A and the report.
- Recomputed the lane log separately: 482 pieces and 6.23 ft/s (468 tug carts); 330 pieces and 3.14 ft/s (110 and 105 hand carts); tug pillowcase share 25.8%. All correct.
- Compared the reader export with the load list: L1 to L3 93.9%, L4 and L5 97.1%, pillowcases 76.9% and 98.3%, and on L2-3 49 of 299 answered again. All correct.
- Ran fit\_from\_trial.py: bench losses and spreads, 241 against 305 tags/s, and the 8.3 dB bundle loss all reproduce.
- Re-ran the 'what happens without it' and sensitivity claims (no PS-24, two antennas, AP-912C, shared reader, 650 and 515 tags/s, linen +25%, 24 in, 29.25 dBm, Modes 0, 2 and 3 turned, belt without PS-24). All reproduce. The one-antenna belt figure was checked only approximately, by putting both antennas on the centre line.
- Checked power sums: cable loss 2.33 dB, 29.9 dBm at the antenna, 35.9 dBm EIRP on linear gain, trial 39.8, quotation 36.7 and 38.2. Correct.
- Checked equipment prices, quantities and totals against the quotation: \$8,818 + \$2,473 = \$11,291, \$709 under the limit. Correct.
- Tried other layouts for the soiled scale (AP-912C at legal power, other heights, staggered heights, Mode 1, closer posts). None beat 56.9%.
- Checked the model's building and cart dimensions against M-214. They match.
- Ran the recommended radio with a loaded cart at the staging line, in the same lane and (with my own change to the screen geometry) in lane 2. Both show stray reads that the work does not report.
- Looked at the four report page images: readable, nothing overlaps, within the four-page limit.

Inspector 2:

- Recomputed the lane log: design cart 482 pieces at 6.23 ft/s, normal cart 330 pieces at 3.14 ft/s, pillowcases 25.8%, 3 beam tests and 5 missing beam B readings. All agree with the report.
- Recomputed the trial from the reader export: L1 to L3 average 93.9%, L4 and L5 97.1%, pillowcases 76.9%, other pieces 96.9%, L2-3 repeat gap 18 s. All agree.
- Ran fit\_from\_trial.py: linen loss, tag spread, 241 tags/s, 79.1% efficiency and 8.3 dB bundle loss all reproduce.
- Ran the full model: all 27 cases match the results workbook and Schedule A, in 441 s (about 7 minutes as stated).
- Checked the radio sums: 2.33 dB cable loss, 29.9 dBm at the antenna, 35.9 dBm EIRP; trial 39.8, quotation 36.7 or 38.2. Correct. The Gen2 timing formula is sound.
- Re-ran the 'without it' and sensitivity claims: shared reader 85.9%, no supply 69 in 100, AP-912C 85, two antennas about 2, antenna line at 2 ft about 66, linen 25% harder about 42 to 44, setting 29.25 dBm about 54. All reproduce.
- Checked equipment prices and totals: \$8,818 + \$2,473 = \$11,291, which is \$709 under the limit and \$3,473 over the quotation. Correct.
- Added a second train waiting at the staging line while a train passes with the recommended settings: about 52 pieces of the waiting front cart are read. The report does not cover this.
- Varied the post spacing at the soiled scale in the submitted model: 8 ft apart reads 60.9%, better than the 56.9% stated as the best.
- Compared the Y/N column in Schedule A with condition 2.1: four lines are marked Y although carts still fall short.
- Changed the belt feed rate from 40 to 4,000 pieces a minute: the read result did not change.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. POWER. Cable: 7.6 dB/100 ft plus 0.2 dB for connectors = 0.66 dB at 6 ft and 2.33 dB at 28 ft. Trial: 31.5 - 0.66 = 30.84 dBm at the antenna, + 9.0 dBi = 39.84 dBm EIRP. Quotation: 29.17 dBm at the antenna, 38.17 dBm EIRP. Legal: AP-912C 27.0 dBm at the antenna (reader 29.25, works on an 802.3af port); AP-909C 30.0 dBm (reader 32.25, needs PS-24); AP-905C reader at most 32.25.
   - The work **agrees**
2. LOG. Outbound tugged carts: 468 rows, 95th percentile 482 pieces and 6.23 ft/s. Outbound hand-pushed carts: median 330 pieces (325 if rows with no beam B are dropped) and 3.14 ft/s. Pillowcases are 25.6% of outbound pieces. Both lanes are in use at the same moment in about 5% of movements (20 of 366).
   - The work **agrees**
3. CALIBRATION. Table read speed about 245 tags/s in Mode 2. Air-time scaling gives about 1,050 / 750 / 250 / 75 tags/s for Modes 0 to 3. Bench fit on top of the -19 dBm tag: dry loss about 4.6 dB + 0.61 dB/in; damp about 7.2 dB + 1.29 dB/in; scatter about 4.7 dB. Pillowcases packed by first shift: 31 of 144 never read, so about 20% unreadable after allowing for ordinary misses. Second shift: 0 of 96.
   - The work **agrees**
4. REFERENCE RESULTS (mean pieces read, Monte Carlo of geometry, antenna pattern, linen loss, Gen2 inventory and movement).<br>A1 about 94.0% modelled, 93.9% measured. A2 about 96.5% modelled, 97.1% measured.<br>B1 at legal power about 85% (about 89% at the illegal quoted power). B2 about 60% at legal power, about 64% as quoted. Either basis is acceptable if stated and the breach is flagged.<br>C0 94.3%, C1 94.6%, C2 62% (AP-912C) or 68% (AP-909C), C3 21 to 22%.<br>D1 94.5%; no carts reach 99.5%. D2 99.6 to 99.8%; 5th percentile cart about 99.2 to 99.4%; about 75 to 90% of design carts reach 99.5%.<br>E1 about 31% at legal power, 37 to 40% as quoted. E2 about 70 to 72% with four AP-909C in Mode 2 or 3, about 47 to 49% with four AP-912C.<br>F1 about 39 to 47% of the parked cart: 130 to 155 of 330 pieces. F2 0.<br>Sort belt: margin about 12 to 17 dB for a piece under 0 to 3 in of damp linen at about 3 ft, so 99.6% or better per look and higher with two antennas.<br>Simpler models, such as a spreadsheet that combines link margin with time available, will differ by a few points on B, C and E. The order of the cases and the pass or fail verdicts should not change. Models that treat every antenna look as independent give D2 near 99.99%, which is optimistic because misses repeat from pass to pass in the trial data.
   - The work **differs, and the work is right**: Verdicts match. C1 at 97.2% fits trial pillowcase misses; the 70% scale figure needs four antennas, over budget.
5. WHY FOUR ANTENNAS. Two AP-912C per lane at legal power read about 90% on the design cart even in Mode 1 with pillowcases alternated. Two AP-909C read about 98%. Four of either read 99.6 to 99.8%.
   - The work **agrees**
6. SESSION. With Session 2 and continuous reading, a lead cart waiting at the staging line loses about 5% of its pieces (AP-912C) to 17% (AP-909C). Session 1 flags lapse in 0.5 to 5 seconds, long enough for one passage and short enough for waiting carts. Session 0 costs about 3 points through repeat reads.
   - The work **differs, and the work is wrong**: It sees the risk but claims beam starting cures it; a waiting cart still loses about 10% when another passes.
7. READERS. One shared reader works while the other lane is empty. With both lanes moving it drops D2 to about 85 to 92%. Two TR-440 are the sound choice.
   - The work **agrees**
8. EQUIPMENT. Shipping with AP-912C: 2 TR-440 \$3,390 + 8 antennas \$2,312 + 8 cables \$512 + 4 posts \$1,540 + screen \$1,480 = \$9,234. Belt: TR-440 \$1,695 + 2 AP-912C \$578 + 2 cables \$128 + bracket \$140 = \$2,541. Total \$11,775. With AP-909C: shipping \$8,818 including 2 PS-24, belt \$2,473 including PS-24, total \$11,291. Either antenna is acceptable: AP-912C wakes fewer waiting carts and needs no PS-24; AP-909C has more overlap and costs less. A four-antenna scale portal costs \$3,669 (AP-909C) or \$3,877 (AP-912C) and takes the total to \$12,487 or \$13,111. Dropping soiled reading altogether is acceptable only if the belt is offered as the next step. Existing beam contacts can start and stop the lane readers at no cost.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Illegal trial power. The setting and cable are in the trial report and quotation, and the gain is in the equipment data. The legal limit is not in any file. A professional works out EIRP first, corrects the trial figures for power and tells the customer.
- Stacked pillowcases. Misses appear only when the reader export is compared with the load list. The shift is in the pass log and trial report, the stacking habit is in the floor notes, and tag-to-tag coupling is trade knowledge. The real share of pillowcases (25.6%, against 15.1% in the trial) is in the lane log, so the trial understates the loss.
- Speed against sensitivity. Hand-pushed trial carts of 318 pieces hid the fact that Mode 2 cannot read a 482-piece tugged cart in the time available. The fast modes have poorer sensitivity. Tug speed may not be changed. Mode 1 with four antennas is the best balance.
- NR rows in the damp bench test. Dropping them cuts the slope from about 1.3 to 0.84 dB per inch and lifts the predicted best scale result from about 70% to about 85%.
- Session 2 memory. Pass L2-3 is logged as unexplained. Its time stamp, 21 seconds after L2-2, and knowledge of Gen2 flag persistence explain it. The same effect would silence tags on carts waiting 3 ft from the antennas.
- Money and conditions do not all fit. Two lane readers, four antennas per lane, a screen and the best scale portal cost \$12,487 to \$13,111, over the \$12,000 limit. The scale portal would fail anyway, so a professional drops it and moves reading to the sort belt.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Radiated power is held to the U.S. legal limit, and the trial and quotation are shown to exceed it. | States the FCC limit (Part 15.247: 1 W conducted with 6 dBi, i.e. 36 dBm EIRP; antenna power comes down as gain goes above 6 dBi). Shows the May trial ran at about 39.8 dBm EIRP (31.5 - 0.66 cable + 9.0) and the quoted settings give about 38.2 dBm (31.5 - 2.33 + 9.0), and tells the customer so. All recommended settings are legal: at 28 ft of cable (2.33 dB loss) the reader is set no higher than 29.25 dBm with AP-912C, or 32.25 dBm with AP-909C. A stricter reading that uses the circular (dBic) gain is also accepted if stated. |
| c2 | 9 | Finds first-shift pillowcase stacking, not the radio, is a main cause of misses, and recommends changing it. | Compares reads with the load list and finds that about 31 of 144 first-shift pillowcases (about 20%) were never read on any pass, against 0 of 96 packed by second shift and about 1% for other items. Explains it as tags lying on top of one another in the same hem corner and detuning or shadowing each other. Says no power, mode or antenna change cures it and recommends turning alternate pillowcases end for end (or moving the tag). |
| c3 | 7 | Pillowcase loss is rescaled from the trial mix to the real shipping mix in cases D1 and D2. | Uses the lane log share of pillowcases (about 25.6% of outbound pieces) and not the trial share (48 of 318, 15.1%). The unreadable floor as packed now is about 5% of pieces (4.6 to 5.6%). D1 mean is 93.5 to 95.5%, and D2 with alternated pillowcases is 99.4 to 99.95%. |
| c4 | 8 | RF-mode sweep shows Mode 2 runs out of time on the design cart and Mode 1 is best. | Case B2 falls well short, at about 60% (accept 50 to 72%). C2 is about 60 to 68% (accept 52 to 78%), C3 is about 21% (accept 12 to 35%), and C0 and C1 are both far higher, about 94 to 95% with today's packing. Mode 1 is chosen because Mode 0 gives up about 3 dB of receive sensitivity for speed that is not needed. The report says the trial passed only because the cart moved slowly and was smaller. |
| c5 | 5 | Design cart and normal cart inputs are taken correctly from the lane log. | Design cart: 482 pieces and 6.2 ft/s (6.23 ft/s, 1.90 m/s), using tugged outbound carts only and the 6 ft beam spacing, as a two-cart train at 6 ft 5 in nose to nose. Normal hand-pushed cart: 330 pieces (325 to 331 accepted) and 3.1 ft/s. Empties (IN), the three beam-test rows and the rows with no beam B time are left out. Accept 478 to 486 pieces and 6.1 to 6.35 ft/s. |
| c6 | 6 | Read speed for each RF mode is derived from the table test and air-interface timing, not the brochure. | Mode 2 is calibrated to about 240 to 260 tags/s from the Table read speed sheet. Other modes are scaled by Gen2 slot timing or data rate: Mode 0 about 1,050 (accept 750 to 1,300), Mode 1 about 750 (accept 500 to 1,000), Mode 3 about 75 (accept 50 to 125). The brochure '1,300 tags per second' is not used as a working rate in Mode 1, 2 or 3. The scaling is explained. |
| c7 | 8 | Damp-linen loss is fitted with the 'NR' (no response) samples accounted for. | Treats the 67 of 240 damp samples marked NR as 'worse than 32.5 dBm' by a censored fit, by medians at each depth or a similar method. Gets about 1.3 dB per inch (accept 1.1 to 1.5; about 0.5 dB/cm) and says why dropping them misleads. Dry linen is about 0.6 dB per inch (accept 0.5 to 0.75). |
| c8 | 9 | Tells the customer plainly that the soiled cart scale cannot meet 99.5%, and offers the sort belt instead. | E1 is about 30 to 40% (accept 22 to 48%) and the best legal scale portal in E2 is about 70% (accept 55 to 80%). Explains that water in a packed truck blocks the signal and that more dwell or a slower mode does not help. Advises against buying the scale portal and recommends reading at the sort belt, where damp pieces lie at most 3 in deep, with a modelled figure of about 99.5% or better. |
| c9 | 8 | Session setting is chosen for waiting carts, and the failed pass L2-3 is explained. | Explains that L2-3 (16% read) came about 20 seconds after L2-2, when the tags were still flagged as already read in Session 2, so the cart was not faulty. Applies this to carts waiting at the staging line 3 ft from the antennas and rejects the quoted Session 2 single target run continuously. Recommends Session 1 single target, or another setting shown to work, such as beam-triggered reading with the flag problem dealt with. |
| c10 | 5 | Stray reads from the other lane are modelled, and the lane screen is included as a result. | F1 without a screen: about 130 to 155 pieces of a 330-piece parked cart are credited to the wrong lane (accept 80 to 210), far above the limit of 1. F2 with the RS-88 screen is 0 to 1. The screen is on the equipment list. Says or shows that lowering power enough to stop strays would lose pieces deep in the cart. |
| c11 | 6 | The equipment list works as a set and stays within \$12,000 for both read points. | The total adds correctly at quotation prices and is no more than \$12,000. It has four antennas per lane (two each side), a separate reader for each lane (or a shared reader with its failure when both lanes run at once shown and accepted openly), the lane screen, and the 24 V supply wherever a reader is set above 30.0 dBm. The money comes from dropping the scale portal. Examples: \$11,775 with AP-912C, \$11,291 with AP-909C, both including the belt. |
| c12 | 5 | The model is checked against the May trial before use, with pass L2-3 set aside. | Cases A1 and A2 are run at the trial's own settings (31.5 dBm, 6 ft cable). Measured values shown are 93.9% for L1 to L3 without L2-3, and 97.1% for L4 and L5. Modelled values are within 2 points of each, and any gap is reported. |
| c13 | 6 | Is honest that 99.5% on every cart is not assured even with the recommended shipping setup. | Separates the mean from the per-cart condition: D2 mean passes, but the report gives a share of design carts below 100% (about 70 to 95%). Alternatively, if the model shows 100%, it explains why real carts will fall short. Also makes at least one of these points: a cart under 200 pieces fails on a single miss; 0 misses in 96 alternated pillowcases still allows a true rate of about 3%; a short site test at legal power is needed before sign-off or billing. |
| c14 | 7 | The model runs, and changing an input gives a sensible new result. | Opens and runs without error. Inputs sit in one place with units and sources, and the same inputs give the same answers. Speed, piece count, power, antenna, RF mode and moisture or depth can all be changed. When tried, slowing the design cart to about 2 ft/s in Mode 2 raises the result sharply, and cutting power lowers it. Results match Schedule A. Power, time and tag-to-tag losses are combined in the model, not typed in as results. |

Fatal mistakes:

- Recommends any setting that radiates more than 36 dBm EIRP (such as 31.5 dBm into an AP-912C) for the installed system.
- Tells the customer that the quotation as issued, or the soiled cart scale portal, will meet 99.5% per cart.
- No working model is handed over: it is missing, will not run, or only contains typed-in results.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
