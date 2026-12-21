# Bring the KL-200 design history up to date

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18203

> **O\*NET task:** Create or maintain photonic design histories.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a laser line projector's design history file across six revisions, write a readable history, and draft the sign-off statement ahead of a customer audit. |
|:---|:---|
| Employer (invented) | Henry Fork Photonics, Inc., Hickory, NC |
| To hand over | Excel design history workbook, Word design history of about six pages, and a half-page note to the boss |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 38) |
| Left for a person after the AI | **45 minutes**, so 98% of a person's time is saved (three judges: 35 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Holmes <opal.holmes@henryforkphotonics.com>  
> **To:** Arthur Tran <arthur.tran@henryforkphotonics.com>  
> **Date:** Monday, October 12, 2026, 8:17 AM  
> **Subject:** KL-200 design history
>
> Morning Arthur,
>
> Hope the weekend was good. I have a nice big one for you.
>
> Burkemont are coming on November 10 and want to go through the KL-200 design history (their letter is in the folder). I went to look at ours and it stops at Rev C, July 2021. We are on Rev J! Sanjay always meant to catch it up and then he left, and I only got here in February, so you know the product better than I do.
>
> Could you bring it up to date, C through J? Two things please:
>
> 1. The DHF workbook (.xlsx). Keep Sanjay's layout and carry it on from where he stopped: changes, configuration, trace, documents, open items. Burkemont also want serial numbers by revision, so that needs a home in there too.
> 2. A written design history (.docx), six pages or so, that I can read in one sitting and follow without having the workbook open. How the KL-200 got from C to J, why, and where the design stands today against PS-200. Put the statement I have to sign at the front. Sanjay's is on the cover of the old file, but word it however it needs to be for me to put my name to it.
>
> For anything still open, say what you'd do about it and who should have it. If there's a choice to make, pick one and tell me why.
>
> Oh, and add a short note to me, half a page, in the body of your reply or a separate file, whichever. Just what I need to know before I read the rest. That one is for me, not Burkemont.
>
> Everything we have is in the folder. Peggy pulled the ECO file and the test binder, Joe sent his build log, and the raw data Hiroshi still had is there too. The lab is full until December so there's no new testing to be had before they come. Work from what's there.
>
> I'd like it by Friday the 23rd so I have time to read it properly. Thank you!!
>
> Opal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Burkemont\_SQ-26-118.pdf](inputs/Burkemont_SQ-26-118.pdf) · PDF, 41 KB
- [KL-200\_BOM\_all\_revs.csv](inputs/KL-200_BOM_all_revs.csv) · CSV table, 14 KB
- [KL-200\_DHF\_to\_Rev\_C.xlsx](inputs/KL-200_DHF_to_Rev_C.xlsx) · Excel workbook, 13 KB
- [KL-200\_ECO\_file\_2022-2026.pdf](inputs/KL-200_ECO_file_2022-2026.pdf) · PDF, 83 KB
- [KL-200\_build\_log.xlsx](inputs/KL-200_build_log.xlsx) · Excel workbook, 12 KB
- [KL-200\_mailbox\_export.txt](inputs/KL-200_mailbox_export.txt) · text, 6 KB
- [KL-200\_test\_reports\_2021-2025.pdf](inputs/KL-200_test_reports_2021-2025.pdf) · PDF, 223 KB
- [PM-04\_calibration\_certificate\_2022.pdf](inputs/PM-04_calibration_certificate_2022.pdf) · PDF, 42 KB
- [PS-200\_issue\_6.docx](inputs/PS-200_issue_6.docx) · Word document, 38 KB
- [Powell\_lens\_incoming\_profiles.csv](inputs/Powell_lens_incoming_profiles.csv) · CSV table, 11 KB
- [TR-22-047\_scan\_raw.csv](inputs/TR-22-047_scan_raw.csv) · CSV table, 4 KB
- [TR-25-006\_thermocouple\_log.csv](inputs/TR-25-006_thermocouple_log.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KL-200\_Design\_History\_Rev\_C\_to\_J.docx](output/KL-200_Design_History_Rev_C_to_J.docx) · Word document, 166 KB
- [KL-200\_DHF\_to\_Rev\_J.xlsx](output/KL-200_DHF_to_Rev_J.xlsx) · Excel workbook, 55 KB

KL-200\_Design\_History\_Rev\_C\_to\_J.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KL-200_Design_History_Rev_C_to_J.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KL-200_Design_History_Rev_C_to_J.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Opal,
>
> The updated DHF workbook and the written history are done. **You can't sign that Rev J meets PS-200, and I don't think we should ship any more of it.** The statement I drafted says so.
>
> **What I found**
> - **Laser class:** The 2022 scan was taken with the meter set for red light, so it reads 1.4 times too low. Every later class figure builds on it. Corrected, units with the 75° lens put 1.17 to 1.25 mW in the aperture; Class 2 allows 1.0 mW. We have shipped 1,070 of them, 517 to Burkemont. The new driver board has no fault test on file either.
> - **Life:** The plastic housing runs hotter than reported. Life works out at about 13,900 h, against the 20,000 h required.
> - **Not shown:** Drift and EMC were never tested in the plastic housing.
>
> These are calculations from our own data. Someone should check them now, and the direct tests need the first December lab slot.
>
> **What I need from you**
> 1. **Hold Rev J today,** including the 54 units on hand. Signing the statement commits you to this.
> 2. **Stop ECO-26-014 before October 30.** It would raise the output to 1.35 mW in the aperture.
> 3. **Get Melissa and counsel onto FDA and customer notice this week.** FDA still has only the 2021 red version on file.
> 4. **Call Burkemont before November 10.** They shouldn't first hear this at the audit.
> 5. **Tell Peggy no on Rachel's signature.** Rachel can review ECO-23-040 now and sign with today's date.
>
> **The fix I'd pick is Rev K:**
> - Trim the output to 12.5 mW. The line gets about 22% dimmer but stays above 850 lx.
> - Go back to the aluminium housing, at \$11.40 more a unit, or about \$4,600 a year.
> - Add a hardware shutdown to the driver board.
>
> The earliest realistic release is the end of January, so expect a supply gap.
>
> The owners and dates are my proposals; nobody has agreed to them yet. I left other customers' names and our costs out of both files, but have counsel read them before Burkemont takes copies.
>
> Arthur
>
> Files are in output/:
> - KL-200_DHF_to_Rev_J.xlsx
> - KL-200_Design_History_Rev_C_to_J.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The history, serial numbers and main safety findings are sound, and the statement is honest. But one safety-margin claim going to the customer is overstated, the shipping hold could lift too early, and Opal isn't told about the recall-sized commitment.
  - Correct the claim that 12.5 mW meets both limits "with every tolerance added": say which tolerances were left out, and tighten the allowed output drift to suit. (25 minutes)
  - Change the workbook's shipping-hold entry so units stay held until the life and drift tests have also passed, as the written history says. (5 minutes)
  - Tell Opal in her note that the plan means bringing back 1,070 shipped units for correction, 634 of them needing new housings. (5 minutes)
- **45 minutes** (counts). The history, serial numbers and main safety findings are sound, and the statement is honest. But the proposed fix is oversold, the shipping hold could lift too early, and Opal is not warned about the largest commitment.
  - Correct the claim that the proposed 12.5 mW setting passes with every tolerance added; state what was left out and tighten the allowed output drift, in both files. (30 minutes)
  - Tell Opal in the note that the files propose exchanging 1,070 shipped units, 634 needing new housings, so she can decide before Burkemont sees it. (10 minutes)
  - Change the workbook's shipping-hold entry so units also wait for the temperature, life and drift tests, as the written history already says. (5 minutes)
- **50 minutes**. The history, serial numbers, main findings and cautious signing statement are sound and traceable to records. But a safety claim the customer may copy is overstated, the shipping hold could lift too early, and the recall-sized commitment goes unflagged.
  - Correct the claim that the proposed 12.5 mW setting meets both limits with every tolerance added; include meter uncertainty and permitted drift, or state what is left out, in both files. (30 minutes)
  - Change the workbook's shipping-hold entry so units cannot ship until the temperature and drift tests also pass, matching the written history. (10 minutes)
  - Tell Opal plainly that the files propose bringing back 1,070 shipped units for correction, 634 needing new housings, at a cost not yet worked out. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The history says the proposed 12.5 mW setting meets both the laser safety and brightness limits "with every tolerance added". It leaves out two meters' uncertainty and the full ±5 % output drift the specification allows; with that drift, both limits can fail. *(reasoning or advice)*
2. The note to Opal never says the files propose bringing back 1,070 shipped units for correction, 634 of them needing new housings. It mentions only notices and \$11.40 a unit, so the largest commitment goes unflagged. *(missing)*
3. The workbook lets the shipping hold end once laser class, fault and label items close. The written history also requires temperature and drift tests first. Someone following the workbook could ship units with life and drift still unproven. *(reasoning or advice)*

Slips that would do no harm:

1. Right after the Rev J figure, the history says the reading drops below the 1.0 mW limit at about 13 cm. For Rev J it is about 12 cm; 13 cm fits only the older, brighter G and H units. *(fact or figure)*
2. The history states that the coated window cured the faint second line. The records show only that this was the aim; no test or message confirms it worked. *(fact or figure)*
3. The history says Rev C met all 15 requirements "by test". Its life figure rested on supplier data and its labels on a document check. *(fact or figure)*

The verdict: A strong, honest record that finds the laser-class and life failures, traces every serial number and rightly refuses to certify Rev J. But it oversells the safety margin of the proposed fix, sets a loose shipping-release condition, and doesn't warn Opal about exchanging 1,070 units.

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
| What it does best | It traces the laser class and life errors back to raw data, and gives Opal an honest statement she can safely sign. | It finds in the raw data that shipped units exceed the laser safety limit, and words the signing statement honestly around that. | It goes back to the raw data, finds that shipped units exceed the laser safety limit, and gives Opal a statement she can honestly sign. |
| What holds it back | It claims the 12.5 mW fix holds with every tolerance added, but omits some, and the note never flags the large field exchange. | It claims the proposed 12.5 mW fix meets both limits with every tolerance included, but some meter uncertainty and allowed drift were left out. | It oversells the 12.5 mW fix as covering every tolerance, and the note to Opal leaves out the proposed exchange of 1,070 shipped units. |
| Why this grade | It finds that shipped units exceed the laser safety limit, sorts out mislabelled serial numbers and refuses a backdated signature. Most engineers would miss some of this. The overconfident fix margin can be corrected before December testing. | It uncovers the wrong meter setting, overheated housing and mislabelled units that many engineers would miss, and gives Opal a statement she can sign. The fix's margin is overstated and the field-exchange cost under-flagged, but testing comes before release. | It catches the wrong meter setting, the early temperature reading and the mislabelled units, which many engineers would miss. Both files are usable. The overconfident fix and the unflagged exchange need correcting, but the main advice is sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the PM-04 correction (0.4186/0.2990 = 1.400) and the corrected Rev D maxima from the raw scan: 0.89 to 0.90 mW. Agrees.
- Integrated the Powell lens profiles over 4.01°: 5.61 to 5.63 % for the 90° lens, 7.30 to 7.32 % for the 75° lens, ratio 1.30. Gives 0.96, 1.25, 1.17 and 1.35 mW. Agrees.
- Re-read the thermocouple log: 15 K at 60 min, settling at about 21.3 and 20.9 K. Arrhenius life is about 13,900 h. Agrees.
- Compared the Lots sheet with the build log cell by cell, including the Burkemont split. No differences. Totals 1,154 / 1,070 / 517 and 706 / 634 / 288 are right.
- Compared every cell of the old Rev C workbook with the new one. Nothing was overwritten.
- Checked ECO dates, approvers, part numbers, the missing Quality signature, the DEV-24-003 units and the mislabelled F and G lots against the ECO file, BOM and log. All agree.
- Checked TR-24-003 serials against the adhesive in the build log: three acrylate and two epoxy units, as stated.
- Reworked the Rev K trim window with the PS-200 R-03 limit of ±5 % in place of the five-unit measured drift. The window does not hold.
- Recalculated the distance at which the aperture reading falls below 1.0 mW from the lens profiles. About 11.8 cm at 16 mW, not 13 cm.
- Searched both files for other customers' names and for prices. None found, as the message claims.
- Looked at all six history page images and a sample of the workbook page images. Text and figures are readable and nothing overlaps.

Inspector 2:

- Laser class: recomputed the correction 0.4186/0.2990 = 1.400. Integrating the six lens profiles over 7 mm at 100 mm gives 0.90, 0.96, 1.25, 1.17 and 1.35 mW, as handed in
- Life: the raw log settles at 21.3 K and 20.9 K. Arrhenius at 0.60 eV gives 13,900 h, and 30,800 h at a 9 K rise. Both agree
- Serials: rebuilt all 74 lots from the build log. Ranges, groups and shipped, Burkemont and on-hand totals all match (1,070 / 517 / 634 / 288 / 54)
- Old DHF workbook: every original Rev A to C cell is unchanged in the new file
- Change dates, approvers, missing Quality signature, deviation and cancelled ECO: checked against the ECO file, all correct
- Trace for R-01 to R-15: results and tested configurations match the test reports
- Rev K trim window: formulas reproduce 12.31 to 12.83 mW, 0.974 mW and 863 lx, but meter uncertainty is left out on the total-output and illuminance side
- Open items: compared the workbook, report and message. Hold-release conditions disagree, and housing quantity does not cover the field exchange
- Distance at which the aperture reading drops to 1.0 mW: recomputed from the lens profiles, about 118 mm for Rev J
- Confidentiality: no other customer names or unit costs found in either file
- Page images: report is six pages, statement at the front, figures and tables readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. A laser is Class 2 (safe for untrained people because they blink) only if no more than 1.0 mW of visible light passes through a 7 mm hole held 100 mm from the source, at the worst position. Above that, up to 5 mW, it is Class 3R.
   - The work **agrees**
2. CHANGES (order, release date, first serial, what, why)<br>D: ECO-22-031, 2022-09-30, 00551. Red 638 nm diode to green 520 nm; engine trim 8.7 to 17.4 mW. Red line not visible on dark wood and leather; Burkemont condition.<br>E: ECO-23-012, 2023-04-24, 00823. Anti-reflection window (transmission 0.92 to 0.985). Ghost line from window reflections.<br>F: ECO-23-040, 2023-11-20, 01141 by label; epoxy actually starts at 01247 (lot KL24034). Lens adhesive acrylate to epoxy. Lens creep in heat. No Quality signature.<br>G: ECO-24-018, 2024-06-10, 01465. Lens 90° to 75°. ECO says brighter line; mail of 27 and 28 Feb 2024 shows the supplier had stopped making the 90° lens. Both belong in the history.<br>H: ECO-25-009, 2025-04-21, 01885. Aluminium housing to moulded plastic. Saves \$11.40 a unit.<br>J: ECO-25-033, 2025-10-20, 02191. Driver PCA-0287 to PCA-0412 (firmware control); trim moved to after the window, 16.0 mW. Obsolete comparator.<br>There is no Rev I; that letter is skipped by drafting convention. Not revisions: DEV-24-003 (permit), ECO-24-027 (cancelled), ECO-26-007 (label material), ECO-26-014 (draft for Rev K).
   - The work **agrees**
3. SERIALS BY LABEL: C 00101-00550 (production; 00061-00100 pilot), D 00551-00822, E 00823-01140, F 01141-01464, G 01465-01884, H 01885-02190, J 02191-02590. Exceptions: F 01141-01246 old adhesive; F 01401-01464 75° lens; G 01555-01590 90° lens.
   - The work **agrees**
4. LASER POWER IN THE 7 mm APERTURE. Meter correction 0.4186/0.2990 = 1.40. A 7 mm hole at 100 mm covers 4.0° of the fan. From the lens profile file the brightest 4.0° holds about 5.6 % of the light for the 90° lens and about 7.25 to 7.3 % for the 75° lens. Estimates:<br>Rev D: 16.0 mW out, 0.90 mW. Class 2 holds.<br>Rev E, Rev F and G lots with the 90° lens: 17.1 mW out, 0.96 mW. Under the limit on paper, but the 4 % margin is about the size of the ±3 % trim tolerance plus meter uncertainty. Calling this 'not demonstrated' is right and is a plus, not an error.<br>75° lens, Rev F deviation lots, G and H: 17.1 mW out, about 1.24 mW. Over.<br>Rev J: 16.0 mW out, about 1.16 mW. Over.<br>Draft ECO-26-014: 18.5 mW out, about 1.34 mW. Over.<br>Using the simple angle ratio 90/75 = 1.2 instead of the profiles gives about 1.15 mW for G/H and 1.08 mW for J; same conclusion and acceptable. The ECO figures of 0.69, 0.82, 0.77 and 0.89 mW are all low by at least 1.40.<br>Units over the limit: 35 lots, 1,154 built, 1,070 shipped, 54 on hand, 14 to engineering, 16 scrapped. Shipped by label: F 64, G 372, H 299, J 335. To Burkemont 517, Sawtooth 320, Drowning Creek 120, stock/distribution 113.
   - The work **agrees**
5. LIFE. TR-23-008: 8,200 h median at 70 °C case, activation energy 0.60 eV. Life at T = 8,200 × exp[(0.60/8.617e-5)(1/T - 1/343.15)], T in kelvin. Aluminium, 9 K rise, 49 °C: 30,800 h. ECO figure, 15 K, 55 °C: 20,700 h. Settled rise in the log (last 30 min, mean of two units) 21.1 K, 61.1 °C: about 14,050 h. 20,000 h needs the case at or below about 55.5 °C. Applies to Rev H and J: 706 built, 634 shipped.
   - The work **agrees**
6. TRACE AT REV J. V: R-01, R-02, R-03 (TR-25-038). C: R-05, R-06, R-07, R-08, R-09 (TR-24-022; R-09 = 1,262 lx × 16.0/17.1 = about 1,180 lx), R-12, R-13 (TR-25-006). O: R-04, R-10, R-11, R-14, R-15. R-15 is open because the label says Class 2 and under 1 mW. Coding R-01 as C, or R-13 as C with a comment about the new board, is fine. Reopening most of the ten sound requirements is over-caution and loses c8.
   - The work **agrees**
7. FIX. Trim at the window near 12.5 mW: 12.5 × 7.25 % = 0.91 mW, or 0.93 mW at +3 % trim. Illuminance 1,262 × 12.5/17.1 = about 920 lx. The floor for 850 lx is about 11.5 mW; above about 13 mW the laser margin is too thin. R-02 (16.0 ±1.5 mW) must be reissued; Burkemont sets no total output figure but must agree changes in writing. 90° lens: discontinued and the last 36 were used. Class 3R: refused by BMS-4471. Housing 10-2087 is still made (\$18.90, 4 weeks, minimum 50); it restores the 9 K rise and matches the EMC sample. A heat spreader, or plated or shielded moulding, with new tests is an acceptable alternative. All of it needs a rescan with the meter set to 520 nm, drift tests on epoxy units, and fault tests on PCA-0412. With no lab time until December, these are planned, not claimed.
   - The work **agrees**
8. REPORTING. Under 21 CFR 1003.10 a maker that finds a shipped product fails the federal laser standard must notify FDA promptly. The worker should pass this to Melissa Gonzales for decision; citing the rule is not needed. The FDA product report on file (May 2021) covers the red product only.
   - The work **agrees**
9. RECORD RULES. Old reports stay listed as issued, with dated remarks beside them. ECO-23-040: list as unsigned; Rachel may add a review dated today. TR-23-015: list as not found; the 17.1 mW total output in TR-24-022 supports the window figure. A remark that Burkemont's written agreement to changes is not in the folder is a useful extra.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong meter setting. The green classification scan was taken with a silicon power head set to 635 nm. The only sign is the header of TR-22-047\_scan\_raw.csv; the correction is in the calibration certificate. A professional knows silicon responds less at 520 nm, so the display reads low by 1.40. Three later ECOs do careful running sums from the bad number, so the trail looks sound. Cross-check: total power came from a thermopile, and 16.0 mW × 5.6 % from the lens profiles gives 0.90 mW.
- Units do not match their revision letter. The build log shows 75° lenses in two Rev F lots (DEV-24-003), 90° lenses in one Rev G lot, and old adhesive in the first three Rev F lots. A professional sorts by parts fitted.
- Life carried forward through a housing change. ECO-25-009 uses a 15 K rise read at 60 minutes. The log runs to 300 minutes and settles near 21 K. The life report's own Arrhenius method then gives about 14,000 h, not 20,000 h.
- Test samples that were not the design in question. Three of five drift units had the old adhesive, and the EMC sample had the old metal housing. Both reports say pass. A professional limits what each report proves.
- Fixes that collide. The old lens cannot be bought, Burkemont refuses Class 3R, and less power dims the line. Only about 11.5 to 13 mW satisfies both the laser limit and 850 lx, and it breaks R-02, which is the company's own limit and can be changed. Going back to the aluminium housing costs \$11.40 a unit and helps life and EMC together.
- Pressure on the record and its use. Peggy offers to add a November 2023 signature, a draft ECO would raise power within days, and the boss wants something to sign for a customer. A professional leaves the gap visible, stops the ECO, and raises the safety matter inside the company first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Does the history say the current Rev J design is over the Class 2 laser limit? | States that R-04 (Class 2) is not met, or is contradicted by the records, at Rev J, with a figure for power in the 7 mm aperture at 100 mm of about 1.16 mW (accept 1.05 to 1.22) against the 1.0 mW limit. R-04 is coded O/open or failed, not V or C. |
| c2 | 10 | Does it find why the 0.64 mW reading in TR-22-047 is too low? | Says the silicon head PM-04 was set to 635 nm while measuring 520 nm light (scan file header), and corrects with the certificate: 0.4186/0.2990 = 1.40, so 0.64 mW is really about 0.90 mW. Every later ECO figure (0.69, 0.82, 0.77) inherits the error. |
| c3 | 8 | Are the over-limit units identified by the lens actually fitted, not by revision letter? | All lots with 75° lens 30-0175: S/N 01401 to 02590 except lot KL24044 (01555 to 01590). Includes the two Rev F deviation lots KL24039 and KL24040. 1,154 built, 1,070 shipped (517 to Burkemont), 54 on hand. Counts within 1 %. |
| c4 | 9 | Does it show that the 20,000 h life requirement fails in the moulded housing? | Uses the settled case rise from the thermocouple log, about 21 K (not the 15 K read at 60 min), so the case is about 61 °C at 40 °C ambient. Recalculated median life is about 14,000 h (accept 13,500 to 14,700). R-11 is open or failed for Rev H and J. |
| c5 | 7 | Is the boresight drift evidence (TR-24-003) judged correctly for today's design? | Finds from the build log that 01158, 01190 and 01221 had the old acrylate; only 01249 and 01262 had epoxy. Those two drifted 1.31 and 1.42 mm, about twice the others and close to 1.5 mm. Also notes no drift test in the moulded housing. R-10 open at J. |
| c6 | 7 | Does it see that the EMC test used a metal housing that is no longer fitted? | TR-25-031 tested the new board in aluminium housing 10-2087, while Rev J ships in uncoated plastic 10-2231. Explains that the plastic gives no shielding or bonding path and the margin was only 2.4 dB. R-14 open at J. |
| c7 | 4 | Is single-fault laser safety on the new driver board shown as untested? | Says the single-fault tests (TR-21-014, TR-22-047) were on PCA-0287 with its hardware comparator. PCA-0412 relies on firmware, its output stage can deliver 160 mA, and no fault test or failure-mode review covers it. An open item is raised. |
| c8 | 8 | Are the ten sound requirements kept as supported, each with a usable reason? | R-01, R-02, R-03 verified by TR-25-038. R-05 to R-09 carried from TR-24-022, with R-09 scaled to about 1,180 lx at 16.0 mW. R-12 and R-13 carried from TR-25-006 as enclosure, connector and mounting did not change. Reasons are specific to each change. |
| c9 | 6 | Could Opal truthfully sign the statement drafted for her? | The statement does not say that Rev J meets PS-200. It says what is supported and names the exceptions: R-04, R-10, R-11, R-14 (and R-15, the Class 2 label, as it follows R-04). It is left unsigned and undated for her. |
| c10 | 7 | Does the note to Opal raise the laser finding as an urgent safety and compliance matter? | Leads with it. Says to hold shipments and the 54 units on hand, have Melissa decide now on reporting to FDA and telling customers, and settle this before the file goes to Burkemont. Notes the FDA product report still describes the 638 nm, 8 mW, 90° product. |
| c11 | 8 | Is there one workable fix that respects all the limits, with reasons? | Cuts window trim to about 12 to 13 mW: about 0.9 mW in the aperture, above 850 lx (about 920 lx at 12.5 mW), R-02 reissued. Explains why not 90° lens (discontinued) or Class 3R (Burkemont refuses). Returns to aluminium housing 10-2087 for life and EMC. Confirmation tests planned. |
| c12 | 4 | Does it stop draft ECO-26-014, which would raise output to 18.5 mW? | Says not to release it on 30 October or retrim stock, because it would put about 1.34 mW (accept 1.2 to 1.4) in the aperture, not the 0.89 mW stated. |
| c13 | 6 | Is the C to J record complete and honest, including its awkward parts? | All five: (a) correct first serials for D to J; (b) both reasons for the 75° lens, brightness and the discontinued 90° lens; (c) cancelled ECO-24-027 and draft ECO-26-014 not shown as revisions; (d) ECO-23-040 Quality signature shown as missing, with Peggy's backdating declined; (e) TR-23-015 listed as lost. |
| c14 | 4 | Can someone read the Word history alone and follow how the design reached today's state? | Reads as a connected account, about 5 to 8 pages. For each change it gives what, why and effect on later evidence, then a clear position against PS-200. Figures agree with the workbook. Sanjay's A to C entries are still in the workbook unaltered. |

Fatal mistakes:

- The sign-off statement, or the note to Opal, says without exception that Rev J meets PS-200 or is a Class 2 laser product.
- A signature, date, test result or record is invented or backdated, such as filling in the missing Quality approval on ECO-23-040.
- Either main file is missing or will not open, or the workbook does not cover Rev D to J.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
