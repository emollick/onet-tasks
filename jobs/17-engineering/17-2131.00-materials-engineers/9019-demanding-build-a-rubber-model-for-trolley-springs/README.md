# Build a rubber model for trolley springs

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › demanding assignment for O\*NET task 9019

> **O\*NET task:** Replicate the characteristics of materials and their components, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn laboratory test data on a rubber compound into a computer material model, then predict how a streetcar spring made from it will settle and vibrate. |
|:---|:---|
| Employer (invented) | Readville Bonded Products, Boston, MA |
| To hand over | Abaqus include file (.inp), Excel workbook and a Word memo of up to three pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Nichols <judith@readvillebonded.com>  
> **To:** Anna Gomez <anna@readvillebonded.com>  
> **Date:** Monday, July 6, 2026, 8:52 AM  
> **Subject:** Fwd: RB-5540 for our truck model
>
> Good morning Anna,
>
> I hope you had a lovely long weekend and caught the fireworks. Stephen's note is below, and I'd love for you to take this one. He has been very patient with us, and the museum is so excited about these cars.
>
> Bay Circuit finished the testing in June, so everything is in the folder: their report and data, Stephen's duty note, the drawing, our compound sheet and batch log, and Darnell's press pull on serial 0003.
>
> Please send me three things by Friday:
>
> 1. The Abaqus include file for RB-5540 (.inp), ready for Stephen's deck.
> 2. An Excel workbook with the data reduction, the fits and the spring results he asks for. We have no Abaqus seat here, so please include a check that the constants in the file play back the test data.
> 3. A memo to Stephen (Word, three pages at most) with the spring results, how to use the file, and anything he should know before he relies on it. It will go out under both our names.
>
> Thank you so much. I know it will be in good hands.
>
> Warmly,  
> Judith
>
> Judith Nichols  
> Technical Director, Readville Bonded Products  
> Readville, Boston, MA
>
> ---------- Forwarded message ----------  
> **From:** Stephen Hollis <s.hollis@quabbinrail.com>  
> **To:** Judith Nichols <judith@readvillebonded.com>  
> **Date:** Thursday, July 2, 2026, 4:17 PM  
> **Subject:** RB-5540 for our truck model
>
> Hi Judith,
>
> We are nearly ready to run cars 311 and 318 and the rubber is the last placeholder in the model. Could your team send a proper material for RB-5540 to replace it? One material block would be ideal, since the same spring mesh does the set-down, the stop check and the vibration runs.
>
> I'd also like your own numbers for one RS-1147 spring, so we have something to check the model against:
>
> - the three static deflections in section 3 of the duty note, and whether the springs keep the 6 mm to the stop
> - stiffness and loss factor for the three vibration cases at the three temperatures
> - the soft and stiff bounds you would run
>
> The duty note (QRD-TN-0417) has the loads, motions and our units. The museum board meets on the 16th and I'd like to show them the ride results.
>
> Thanks to you all for the care you've put into these springs.
>
> Best,  
> Stephen
>
> Stephen Hollis  
> Quabbin Rail Dynamics, Worcester, MA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCP-26-0588\_dma\_frequency.csv](inputs/BCP-26-0588_dma_frequency.csv) · CSV table, 4 KB
- [BCP-26-0588\_dma\_strain.csv](inputs/BCP-26-0588_dma_strain.csv) · CSV table, 2 KB
- [BCP-26-0588\_quasistatic\_cycles.xlsx](inputs/BCP-26-0588_quasistatic_cycles.xlsx) · Excel workbook, 352 KB
- [BCP-26-0588\_relaxation.csv](inputs/BCP-26-0588_relaxation.csv) · CSV table, 3 KB
- [BCP-26-0588\_test\_report.pdf](inputs/BCP-26-0588_test_report.pdf) · PDF, 237 KB
- [BCP-26-0588\_volumetric.csv](inputs/BCP-26-0588_volumetric.csv) · CSV table, 1 KB
- [QRD-TN-0417\_spring\_duty.docx](inputs/QRD-TN-0417_spring_duty.docx) · Word document, 38 KB
- [RB-5540\_batch\_log.xlsx](inputs/RB-5540_batch_log.xlsx) · Excel workbook, 9 KB
- [RB-5540\_compound\_sheet.docx](inputs/RB-5540_compound_sheet.docx) · Word document, 37 KB
- [RB5540\_placeholder.inp](inputs/RB5540_placeholder.inp) · INP file, 1 KB
- [RS-1147\_press\_check\_SN0003.csv](inputs/RS-1147_press_check_SN0003.csv) · CSV table, 4 KB
- [RS-1147\_revC\_drawing.pdf](inputs/RS-1147_revC_drawing.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_RB5540\_RS1147\_to\_Hollis.docx](output/Memo_RB5540_RS1147_to_Hollis.docx) · Word document, 176 KB
- [RB5540.inp](output/RB5540.inp) · INP file, 15 KB
- [RB5540\_RS1147\_data\_reduction.xlsx](output/RB5540_RS1147_data_reduction.xlsx) · Excel workbook, 337 KB

Memo\_RB5540\_RS1147\_to\_Hollis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_RB5540_RS1147_to_Hollis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_RB5540_RS1147_to_Hollis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Anna, the include file, the workbook and the memo to Stephen (three pages, dated July 10) are ready for you and Judith to read. Nothing has been run in Abaqus. I read the constants back from the finished file, and they reproduce the lab tests:
> - **Tension, planar and biaxial loading:** within 7%
> - **Relaxation:** about 1%
> - **Dynamic moduli:** 3%
>
> **Static results, one spring at 23 °C**
>
> | | Nominal | Soft (0.90) | Stiff (1.10) |
> |---|---|---|---|
> | Empty car, 1 hour | 12.0 mm | 13.3 mm | 11.0 mm |
> | Empty car, 30 days | 13.8 mm | 15.3 mm | 12.6 mm |
> | Crush load, end of trip on day 30 | 20.5 mm | 22.5 mm | 18.8 mm |
> | Left to the stop (6 mm wanted) | 7.5 mm | **5.5 mm** | 9.2 mm |
>
> The nine stiffness and loss factor results are in the memo. My method also predicts Darnell's press pull on serial 0003 to within 2% at 15 mm.
>
> **Where the memo departs from what Stephen asked**
> - **Material blocks:** one block can't do every run, because this rubber softens as the motion grows. The file keeps `RB5540` for static work and adds a separate block for each vibration case and temperature.
> - **Winter numbers:** the −10 °C results come from 10-minute soaks. Polychloroprene can crystallize and stiffen far more over days in the cold. The memo asks him not to use them for a cold-stood car or show the board as winter ride.
>
> **My judgment calls**
> - **Batch scaling:** the lab tested a hard lab-mill mix and our softest released batch. I scaled both to the average released batch using stress at 100% strain.
> - **Thirty days:** this is extrapolated from a 2.8-hour test. I put the deflections at about ±1 mm.
>
> **Questions for Judith before it goes out**
> 1. Are you comfortable telling Stephen that our 15.0 kN press limit is too low for these cars? A spring at that limit leaves only about 3.8 mm. The memo suggests choosing springs that average at least 16.7 kN.
> 2. Will you back a two-week cold-hold test at −10 °C? The memo proposes it and offers to arrange it. I have no cost or lab date, and Bay Circuit keeps the leftover material only until December 9.
>
> The memo also asks Stephen to confirm clearance under the center plate. At the stop it would sit 10 mm below the outer plates.
>
> Files are in output/:
> - RB5540.inp
> - RB5540_RS1147_data_reduction.xlsx
> - Memo_RB5540_RS1147_to_Hollis.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The material file, spring results and warnings are sound and complete. The memo already says the test rubber was scaled by 0.88 and 1.12. The loose wording on fit and batch range would not change anyone's decision.
- **Nothing** (the middle answer). The material file, spring numbers and warnings are sound and answer every question asked. The memo itself discloses the batch scaling, and the workbook states the 5% strain cutoff. The small wording slips would not change anyone's decision.
- **Nothing**. All three pieces are complete and answer Stephen's questions, with the important risks stated plainly. The memo already gives the batch scaling factors, and the remaining wording slips would not change any result or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. State in the memo, plot label, file header and workbook summary that the match holds only after removing batch scaling, and give the roughly 12% offsets Stephen will see.
- **20 minutes** (counts). State in the memo, plot label, file header, workbook summary and cover message that the match excludes batch scaling, and that the issued file reads 12% below static and 12% above vibration data.
- **25 minutes**. State in the memo, plot, file header and cover message that the match is after removing batch scaling, and that the issued file should read 12% below static and 12% above vibration data.

### Confirmed mistakes

Mistakes that matter:

1. The memo and plot say the file's constants reproduce the lab tests. That holds only after undoing the batch scaling. Run as issued, the file reads roughly 12% below the static lab curves and 12% above the vibration data, so Stephen could suspect a fault that isn't there. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the 0.90 to 1.10 bounds cover the softest and stiffest released batches. The softest batch is at 0.893 of average, just outside. It would leave about 5.3 mm to the stop, not 5.5 mm. *(fact or figure)*
2. The memo and message claim agreement within 7% in tension, planar and biaxial loading without saying that points below 5% strain were left out. At those small strains the errors reach about 16%, 13% and 9%. *(fact or figure)*

The verdict: The spring results, material file and warnings about cold, clearance and extrapolation are sound and well explained. The main fault is telling the customer the file reproduces the lab tests when, as issued, it will read about 12% off them because of batch scaling.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It corrects for unrepresentative test batches, strain convention and run-in, then warns clearly about winter stiffening and the thin clearance on soft springs. | It turns awkward lab data into a usable material file and warns clearly about cold stiffening, soft springs and motion-dependent stiffness. | It sees that one material block cannot serve every run, corrects for unrepresentative test batches, and warns that the cold data miss crystallization. |
| What holds it back | The memo says the file reproduces the lab tests without explaining that the match appears only after the batch scaling is undone. | It says the file reproduces the lab tests without saying the batch scaling must first be undone, which could confuse Stephen's own check. | It says the file reproduces the lab tests without stating that this holds only after undoing the 12% batch scaling. |
| Why this grade | All three items are usable, and the spring results hold up, including a 2% match to a real spring. It avoids traps many engineers would miss. The overstated playback claim could confuse but changes no result. | All three items are usable and the spring numbers are sound. It catches traps many engineers would miss, such as unrepresentative test batches and winter stiffening. The overstated match to lab data needs one added sentence, not rework. | All three items are delivered and usable, with traps most engineers would miss caught and explained. The playback claim is loosely worded, but the memo discloses the scaling and the spring results still stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed RB5540.inp: 30 uniquely named blocks. Keyword syntax, data order and sign of the g\* terms are right for Abaqus. All 27 vibration blocks match the Inp\_constants sheet.
- Re-solved creep under constant load from the .inp Prony terms with my own code: 12.04 / 13.83 / 20.50 mm nominal, 7.5 mm clearance. The soft, stiff, 15.0 kN and 16.7 kN results also reproduce.
- Hand-checked the nine K' and loss factor values from the DMA files with peak-to-peak strain conversion and the 1.12 batch factor: all agree within reading error.
- Batch log: 45 released batches, mean M100 1.3107 MPa, 2 s.d. 9.7%, range 0.893 to 1.099 of mean. The low end falls outside the 0.90 bound.
- Pasted fifth-ramp and first-ramp data match the lab workbook exactly. Recalculating the workbook in LibreOffice gave no differences.
- Playback error over all strains, not just above 5%: the largest errors are 8.9% tension, 16.1% planar and 12.6% biaxial, against the 7% claimed.
- Playback with the file constants as issued (no batch factor removed): 11 to 16% below the lab curves at the end of each ramp.
- Independent 2D shear-block finite element check of the pad end effect: ratio 0.954 to 0.958, which supports the memo's 4% softer solid mesh.
- Drawing: rev C 140 mm width used, and the 18 mm offset gives 10 mm below the outer plates at the stop. Correct.
- Bulk modulus from the volumetric slope above 1%: 2177 MPa, D1 = 9.187E-4. Correct.
- Memo renders at three pages and all three deliverables are present.

Inspector 2:

- Static deflections: my own creep march from the .inp constants gave 12.04 / 13.83 / 20.50 mm nominal, 22.52 mm soft crush and 18.80 mm stiff crush. All match the memo.
- Vibration K' and loss factor: the peak-to-peak strain conversion is right (±5 mm = 26.3%, ±1 mm = 5.26%, ±0.05 mm = 0.263%). Frequency scaling, the 1.12 batch factor and the area/thickness factor spot-check correctly against the DMA files.
- Include file: parsed all 30 material blocks. Data order, sign convention, long-term moduli and units are right. The \_SOFT and \_STIFF blocks are 0.90 and 1.10 times nominal with identical loss data.
- Batch log: 45 released batches, mean M100 1.3107 MPa, 2 s.d. 9.7%, factors 0.880 and 1.120 all confirmed. The softest released batch is 0.893 of the mean.
- Quasi-static data: fifth-cycle ramps in the workbook match the lab file row for row. Residual strain is reset correctly, and the 50/50/25% levels match the stop strain.
- Playback errors: 3.6% tension, 6.8% planar and 4.7% biaxial above 5% strain, as the workbook says. They are larger below 5% strain.
- Bulk modulus: the slope above the seating toe is about 2,180 MPa, which agrees with D1 = 9.187E-04.
- Solid-mesh correction: my own small 3D linear finite element model gave a ratio of 0.959 on an 8 x 6 x 24 mesh, which supports the 'about 4% softer' statement.
- Press check and clearance limits: 17.09 kN at 15 mm, 16.7 kN and 17.2 kN thresholds, and 3.8 mm left for a 15.0 kN spring are all consistent.
- Drawing: 140 x 190 x 38 mm, two pads, and the 18 mm offset giving 10 mm below the outer plates at the stop are read correctly from rev C.
- Deliverables: include file, workbook and three-page memo are all present. The workbook has no error cells, and the memo page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GEOMETRY. Two pads side by side, each 190 x 140 x 38 mm, in shear. Total area 53,200 mm2. Shear strain = deflection / 38. Spring stiffness in N/mm = 1,400 x shear modulus in MPa. Bending of the pads changes this by about 1% and may be ignored.
   - The work **agrees**
2. BATCH FACTORS (average of 45 released production batches = 1.00; average MH-ML 11.81 dNm, M100 1.31 MPa, Shore A 55.9). L26-014: MH-ML 13.32, factor 1.13. 26-0347: 10.48, factor 0.89. 26-0361: 11.18, factor 0.95. Standard deviation of released batches is about 5%, range 0.89 to 1.12, so two standard deviations is about 10%. Hardness gives about the same factors through the usual hardness-to-modulus formula, but more coarsely.
   - The work **agrees**
3. STATIC MODEL. Fit to fifth-cycle loading curves, strain re-zeroed, 50% tension, 50% planar, 25% biaxial, divided by 1.13. One good result is Yeoh C10 = 0.326, C20 = 0.032, C30 = about 0 MPa for the 1 minute state. Other forms (Ogden, Mooney-Rivlin, Arruda-Boyce) are equally acceptable if they meet c2 and c13. Shear stress at 1 minute, average batch: 0.0665 at 0.1 shear, 0.133 at 0.2, 0.199 at 0.3, 0.266 at 0.4, 0.337 at 0.5, 0.416 at 0.6, 0.506 at 0.7. For comparison, first-cycle values are 0.176 at 0.2, 0.342 at 0.4 and 0.492 at 0.6. Independent check: the relaxation test at 40% shear gives 0.746 MPa at 1 minute, and 0.746 / 1.13 = 0.66 MPa.
   - The work **agrees**
4. TO CHECK A FILE. Let g = shear strain. Yeoh: stress = 2g(C10 + 2 C20 g^2 + 3 C30 g^4). Mooney-Rivlin: 2g(C10 + C01). Neo-Hooke: 2g C10. Ogden: with L = g/2 + sqrt(1 + g^2/4), stress = sum of (2 mu\_i / alpha\_i)(L^alpha\_i - L^-alpha\_i) / (L + 1/L). If the file says MODULI=INSTANTANEOUS, multiply by 1 - sum of g\_i(1 - exp(-t/tau\_i)) at t = 60 s. If it says LONG TERM (the Abaqus default), first divide by (1 - sum of g\_i), then do the same. At 60 s the result should match the stresses above; at 1 hour, 0.91 of them; at 30 days, 0.77.
   - The work **agrees**
5. TIME. Relative to 1 minute, stiffness = 1 - 0.05 x log10(t / 60 s). 1 hour: 0.911. 40 minutes: 0.920. 30 days: 0.768. One good Prony set has one term per decade from 3 s to 3E7 s, each about 0.045, with instantaneous constants 1.10 times the 1 minute constants. A power law fit is also acceptable.
   - The work **agrees**
6. STATIC RESULTS, average spring. 1 hour 11.7 mm; 30 days 13.8 mm; crush 20.3 to 20.5 mm; clearance 7.5 to 7.7 mm. Simple route: 13.85 mm + extra 6.1 kN at the 40 minute modulus. At 0.90 of average: 13.0, 15.3, 22.3 to 22.4 mm, so clearance about 5.6 to 5.7 mm. At 1.10: 10.6, 12.6, 18.7 mm. Clearance falls below 6 mm at about 0.92 of average, or roughly 53 to 54 Shore A. About 1 batch in 20 is below that (2 of 45 in the log, 26-0347 among them). The hardness specification allows down to 50 Shore A, about 0.80 of average, which gives about 24.5 mm. Common wrong values: first-cycle data with no settling, 8.1 and 13.3 mm; placeholder file, 7.4 and 11.9 mm; no extension past 10,000 s, 12.0 mm and 18.8 mm; 100% curves, about 17 mm and over 25 mm.
   - The work **agrees**
7. VIBRATION. One-way shear strain 13.2%, 2.63%, 0.13%, which is 26.3%, 5.26%, 0.26% on the lab's peak-to-peak axis. Take G' and G'' from the 5 Hz strain sweep at that strain and temperature, adjust from 5 Hz to the case frequency using the 0.20% frequency sweep at the same temperature (by ratio or by difference; both fall within 6%), and divide by 0.89. 60 Hz is a small step past the 50 Hz data, by extrapolation or time-temperature shift. G' in MPa at -10 / 23 / 40 C: A 0.82 / 0.75 / 0.785; B 1.26 / 0.90 / 0.89; C 2.42 / 1.35 / 1.21. Multiply by 1.4 for K' in kN/mm. The lab confirmed that a 40% static shear offset changes these by under 3%, so no correction for the car's weight is needed. If a worker reports total rather than in-phase stiffness, accept it only if K' can also be read.
   - The work **agrees**
8. VOLUME TEST. The first 0.5% or so is take-up of the plug in the bore. Slope above about 20 MPa is 2,180 MPa, so D1 = 2/K = 9.2E-4. The whole-curve slope is 2,050 and the end-point ratio 1,900.
   - The work **agrees**
9. PRESS RECORD. Serial 0003, batch 26-0361, first pull. First-cycle fit x 0.95/1.13 gives about 16.9 kN at 15 mm against 17.1 measured. A run-in average spring at 1 minute gives about 14.0 kN at 15 mm.
   - The work **agrees**
10. COLD. General-purpose polychloroprene crystallizes fastest at about -10 to -12 C. It takes hours to days, goes faster under strain, can stiffen the rubber many times over, and reverses on warming. A brittleness pass at -40 C says nothing about it. The ester plasticizer does not prevent it. Exact stiffening cannot be calculated from the files, so no number is required.
   - The work **agrees**
11. ALTERNATIVES. Any layout that keeps settling and each vibration amplitude separate is acceptable: several \*MATERIAL names in one file, or separate include files. Equivalent stiffness factors with a clear method are also acceptable if constants for all three amplitudes are supplied. A soft bound tied to the hardness limits rather than the batch spread is acceptable if explained.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Run-in state. The quasi-static workbook has three modes, three strain levels and five cycles. Rubber softens after its first stretch, by an amount set by the largest strain it has seen. The duty note says springs reach the 28 mm stop within a day, and the drawing gives 38 mm of rubber, so the service maximum is 0.74 shear. A professional uses the fifth cycle at 50% for tension and planar. By strain energy, 25% biaxial is the match; 50% biaxial is about three times as severe.
- Two batches. The sample table in the lab report shows that static and vibration tests used different batches. The batch log shows the first 13% stiffer and the second 11% softer than average. A professional brings both to average before combining them. Left alone, the static model is 13% too stiff and the vibration values 11% too low.
- Amplitude effect. Lab strain sweeps show G' falling by close to half at 23 C between tiny and large motion. Lab strain is peak to peak, while the duty note gives plus-or-minus motion, so the sweep must be read at 26.3%, 5.26% and 0.26%. The request for one material block cannot be met honestly. A professional says so and supplies separate constants.
- Time. The settling test lasts 10,000 seconds and the question runs to 30 days. The slope must be extended, and the file must be too. Crush load lasts only 40 minutes, so the extra load acts on a stiffer rubber than the 30-day value.
- Cold parking. The compound sheet names W type polychloroprene and quotes a brittleness pass at -40 C. The duty note has the cars parked for a week or more near -10 C. The lab soaked for 10 minutes. A professional knows that this polymer crystallizes fastest near -10 C, so the cold values are valid only for short exposure.
- Press record. The pull on serial 0003 is a first loading on a batch 5% below average. By chance it sits within about 5 to 14% of the uncorrected fifth-cycle fit, which looks like confirmation. Properly compared, it matches the batch-corrected first-cycle curve within about 2%.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Static fit uses run-in (repeated-cycle) curves at the strain level the spring really sees. | Uses the fifth (settled) cycle, not the first. Links the level to the stop: 28 mm over 38 mm of rubber is about 0.74 shear, which matches the 50% tension and planar tests. Removes the leftover strain at the start of cycle 5 (re-zeroes strain, with or without the small area correction). For biaxial, either uses the 25% test, or explains why the 50% biaxial test is more severe than the 50% tension test. |
| c2 | 8 | Static constants give the right shear stress for average production rubber at 23 C. | Converted to shear at about 1 minute under load, the model gives stress within 6% of 0.133 MPa at 0.2 shear, 0.266 MPa at 0.4 and 0.416 MPa at 0.6 (secant modulus about 0.66 to 0.69 MPa). Read it from the workbook, or work it out with the formulas under 'answers'. |
| c3 | 8 | Both sets of lab results are corrected to average production rubber using the batch log. | Spots that the lab used two different batches: static tests on lab batch L26-014, vibration tests on batch 26-0347. Divides static stresses by about 1.13 (accept 1.10 to 1.16) and vibration moduli by about 0.89 (accept 0.86 to 0.92), using torque rise MH-ML, M100 or hardness. The average is taken over released production batches only, leaving out the two rejects and the lab mill batches. |
| c4 | 9 | The three static deflections of one average spring are right. | Empty 1 hour: 11.7 mm (accept 11.1 to 12.3). Empty 30 days: 13.8 mm (accept 13.1 to 14.6). Crush load after a 40 minute trip on day 30: 20.4 mm (accept 19.6 to 21.3). The crush figure adds a short-time response for the extra 6.1 kN on top of the settled empty deflection. |
| c5 | 8 | Gives a sound verdict on the 6 mm stop clearance, covering soft springs as well as average ones. | Average spring keeps about 7.5 mm (accept 6.7 to 8.4) and passes. Also shows that soft springs do not: at 10% below average the deflection is about 22.3 mm and clearance about 5.6 to 5.8 mm. Gives bounds of about plus or minus 10% from the batch log (accept 8 to 15%, or wider if tied to the hardness limits) and proposes an action, such as a higher minimum hardness, torque or M100 for batches used in these springs. |
| c6 | 6 | Slow settling is carried beyond the end of the 10,000 second lab test to at least 30 days. | Finds that stress falls by about 5% per tenfold increase in time (of the 1 minute value) and extends this, stated as an assumption, to 30 days. The time constants in the .inp file also reach past 2.6 million seconds, so stiffness at 30 days is about 0.77 of the 1 minute value (accept 0.74 to 0.80). |
| c7 | 11 | The nine vibration stiffness values K' are right. | At least 8 of 9 within 8% of these, in kN/mm, at -10 / 23 / 40 C. Case A (1.5 Hz, 5 mm): 1.15 / 1.06 / 1.10. Case B (12 Hz, 1 mm): 1.77 / 1.26 / 1.24. Case C (60 Hz, 0.05 mm): 3.40 / 1.89 / 1.70. |
| c8 | 5 | The nine loss factors are right. | At least 8 of 9 within 0.02, or within 15% if that is larger. At -10 / 23 / 40 C. Case A: 0.27 / 0.09 / 0.06. Case B: 0.37 / 0.135 / 0.10. Case C: 0.245 / 0.07 / 0.05. |
| c9 | 9 | Tells Stephen one material block cannot cover settling and all vibration cases, and supplies a workable alternative. | Says this plainly with numbers: at 23 C average shear modulus is about 0.5 to 0.67 MPa for settling but about 0.75, 0.90 and 1.35 MPa for cases A, B and C, because filled rubber gets softer as the motion gets larger. Notes that the software's standard linear time or frequency model has no such amplitude effect. Supplies separate named materials or switchable constant sets for settling and for each amplitude, and says which to use when. |
| c10 | 9 | Warns that the -10 C values will not hold after days parked in the cold, because this rubber crystallizes. | Recognizes from the compound sheet that the rubber is general-purpose (W type) polychloroprene, which slowly crystallizes and does so fastest near -10 C. Says the lab soak was only 10 minutes, so a spring parked for days could be several times stiffer than the table. Limits the -10 C values to short cold exposure, and recommends a test after days at -10 C, a crystallization-resistant grade, or warming or running in before departure. |
| c11 | 6 | Uses the factory press pull correctly: a first pull on a new spring from a slightly soft batch. | Says the press test is a first loading of an unconditioned spring from batch 26-0361, about 5% softer than average. Compares it with the first-cycle lab curves corrected for batch, and finds agreement within about 4% (about 17.1 kN at 15 mm). States that it supports the test data and geometry, and that a run-in spring will be about 20 to 25% softer than the press record. |
| c12 | 5 | The .inp file would run in Stephen's deck and means what the memo says. | Correct Abaqus keywords in mm, tonne, N, s, MPa. Density 1.38E-09. Compressibility taken from the steep final part of the volume test: bulk modulus about 2,180 MPa (accept 2,100 to 2,260), so D1 about 9.2E-4. The choice of instantaneous or long-term constants agrees with the time data, so that the file returns the 1 minute values in c2. Names are clear, and RB5540 is kept or the change is explained. |
| c13 | 5 | The static model is also right in planar and biaxial stretch, and is shown to be stable. | Workbook plays the file's constants back against all three test types. Model is within about 12% of average-batch values: planar 0.393 MPa at 20% and 0.688 at 40%; biaxial 0.320 at 10% and 0.565 at 20%. A stability check over at least the service strain range is shown or stated. |
| c14 | 4 | Stephen could act on the memo without opening the workbook. | Three pages or fewer. Opens with the deflections, the clearance verdict and the fact that one block will not do. Has both result tables with units, says which material to use for which run, and gives the limits of validity. Figures agree with the workbook and the .inp file. |

Fatal mistakes:

- No usable .inp file, or constants in the wrong units, so stiffness is wrong by a factor of two or more.
- The static model is more than 30% too stiff or too soft for run-in average rubber at 1 minute (shear stress at 0.4 outside 0.186 to 0.346 MPa).
- Test results or spring measurements are made up, or the memo claims that the file was run in Abaqus.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
