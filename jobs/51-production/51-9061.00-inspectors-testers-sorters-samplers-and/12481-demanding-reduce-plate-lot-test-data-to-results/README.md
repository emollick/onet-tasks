# Reduce plate lot test data to results

[All jobs](../../../README.md) › [Production](../../README.md) › [Inspectors, Testers, Sorters, Samplers, and Weighers](../README.md) › demanding assignment for O\*NET task 12481

> **O\*NET task:** Analyze test data, making computations as necessary, to determine test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw tension and fracture toughness data on five aluminum plate lots into checked results, and decide which lots can be released for machining. |
|:---|:---|
| Employer (invented) | Thornapple Aerostructures, Inc., Grand Rapids, MI |
| To hand over | Excel workbook, PDF of 49 test curves, and a one-page Word note |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Gray, Materials Laboratory Manager  
> **To:** Tamika Morales  
> **Date:** Thursday, May 14, 2026, 10:47 AM  
> **Subject:** LWO-26-0517, 7050 plate, need the results worked up
>
> Tamika,
>
> Between meetings, so quick. Testing is finished on the five Cumberland plate lots for the Ridgeline bulkheads and I need you to turn the data into results. Keoni is out until Monday and I'm in the budget review all day tomorrow, so you'll be on your own with what's in the folder: raw exports off both frames, specimen log, bench sheets, conductivity, equipment log, mill certs, TMS-2417, and Keoni's handover.
>
> Work from the raw channels, not from anything the frame software put on the screen. Ridgeline's source rep is here Monday at 1:00 and that's what he asked for.
>
> What I need from you:
>
> 1. An Excel workbook. Front tab is the call on each of the five lots against TMS-2417 and the reason for it. Behind that, every specimen: yield, tensile, elongation and RA for tension; crack length, PQ, Pmax, K and how it stands for toughness; plus conductivity and SCF. Show enough of the working that the rep can follow any number back to the raw data.
> 2. A PDF of the curves, one chart per specimen, all 49. Offset line on the tension ones, secant line on the toughness ones, with the point you picked marked. Small is fine as long as he can read them.
>
> 3. A note in Word, one page at most, that I can forward to Dana and Carol as is. Which lots can go to the machine shop Tuesday, which can't and why, and exactly what still has to be cut, if anything, by lot, direction and quantity. Dana is not a lab person, so keep it in plain words.
>
> She has spindles booked for all five and plate is nine weeks out, so I'm going to get pushed on whatever you say. I want to be able to stand behind it.
>
> Need it by end of day Friday so I can read it over the weekend.
>
> Thanks,  
> Keisha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Frame2\_tension\_0504-0507.csv](inputs/Frame2_tension_0504-0507.csv) · CSV table, 488 KB
- [Frame4\_0512.csv](inputs/Frame4_0512.csv) · CSV table, 134 KB
- [Frame4\_fracture\_0508-0511.csv](inputs/Frame4_fracture_0508-0511.csv) · CSV table, 192 KB
- [Keoni\_handover.txt](inputs/Keoni_handover.txt) · text, 1 KB
- [LWO-26-0517\_bench\_sheets.xlsx](inputs/LWO-26-0517_bench_sheets.xlsx) · Excel workbook, 9 KB
- [LWO-26-0517\_conductivity\_hardness.xlsx](inputs/LWO-26-0517_conductivity_hardness.xlsx) · Excel workbook, 6 KB
- [LWO-26-0517\_specimen\_log.xlsx](inputs/LWO-26-0517_specimen_log.xlsx) · Excel workbook, 10 KB
- [Lab\_equipment\_and\_daily\_checks\_May2026.pdf](inputs/Lab_equipment_and_daily_checks_May2026.pdf) · PDF, 5 KB
- [Mill\_certs\_PO\_4500718836.pdf](inputs/Mill_certs_PO_4500718836.pdf) · PDF, 11 KB
- [RE\_plate\_release\_0517.eml](inputs/RE_plate_release_0517.eml) · email, 1 KB
- [TMS-2417\_RevF.pdf](inputs/TMS-2417_RevF.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LWO-26-0517\_curves.pdf](output/LWO-26-0517_curves.pdf) · PDF, 381 KB
- [LWO-26-0517\_plate\_release\_note.docx](output/LWO-26-0517_plate_release_note.docx) · Word document, 38 KB
- [LWO-26-0517\_results.xlsx](output/LWO-26-0517_results.xlsx) · Excel workbook, 817 KB

LWO-26-0517\_curves.pdf (the first 4 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LWO-26-0517_curves.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LWO-26-0517_curves.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="LWO-26-0517_curves.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="LWO-26-0517_curves.pdf, page 4" width="420"></a>

LWO-26-0517\_plate\_release\_note.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="LWO-26-0517_plate_release_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Keisha,
>
> The workbook, the 49 curves and the one-page note for Dana and Carol are done. Only two of the five lots can go to the machine shop Tuesday.
>
> | Lot | Call | Reason |
> |---|---|---|
> | 611842 (A) | Release | A-S1 ST yield was 58.2 against 59.0. Both retests pass, at 59.8 and 60.3. |
> | 611857 (B) | Release | Everything passes. SCF is 30.8 against a 32.0 maximum. |
> | 611903 (C) | **Reject** | C-S2 ST yield was 58.1, and retest C-S3 was 58.5. TMS-2417 5.5 allows no second retest. |
> | 612016 (D) | Hold | D-K2 is void (uneven crack front). D-K3 is void (precrack load too high). |
> | 612044 (E) | Hold | E-K2 T-L toughness is 23.7 against 24.0, a valid result below limit. E-S2 elongation is void because it broke 0.09 in from a gauge mark. |
>
> **Still to cut (five specimens):**
> - **612016:** one T-L and one S-L.
> - **612044:** two T-L and one ST tension.
>
> By Keoni's count, the leftover blanks cover all five.
>
> **Where you'll get pushed**
> - **C and E looked like passes before correction.** Frame 4 read about 62 lbf heavy after the 5/12 maintenance stop. The offset shows before and after every test that afternoon, and the next morning's check confirms it. Taking it out drops C-S3 from 59.8 to 58.5 and E-K2 from 24.4 to 23.7.
> - **B passes only because of a correction.** B-L1, B-L2 and B-T1 were run with a 1-inch extensometer while the software was set for 2 inches. Uncorrected, B's SCF would be 32.3, over the limit. The correction is exactly a factor of two, and the slope of the curves confirms it.
> - **D's void tests calculate above the limits (25.4 and 22.1).** They still can't be used: the spec says a void test is neither a pass nor a failure.
> - **E-K3 passes at 21.5 against 21.0.** The pop-in load is PQ because it came before the secant crossing.
>
> **Before Monday at 1:00**
> - The ASTM standards weren't in the folder, so I applied the E399 and B557 limits from working knowledge. Please have someone check them against your current copies. The voids on D and on E-S2 depend on them.
> - Transfer cell TC-9, used for the daily load checks, isn't on the equipment register extract. Have its certificate on hand.
> - The "Reduced by" and "Checked by" lines on the front tab are blank for signature.
>
> The note is dated May 15 and shows "Materials Laboratory" as the sender. It also suggests deciding now on replacing the four 611903 plates, so take that out if you'd rather raise it yourself.
>
> Files are in output/:
> - LWO-26-0517_results.xlsx
> - LWO-26-0517_curves.pdf
> - LWO-26-0517_plate_release_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five lot decisions are right, machine errors were caught and corrected, and every number traces to raw data. The cutting list is correct and already says to cut beside the original. The wording slips change no decision.
- **Nothing** (the middle answer). All five lot decisions are right and trace back to the raw data, and both machine errors were caught. The cut list is correct and says where retests must come from. The loose wording changes nobody's decision.
- **Nothing**. I recalculated all 49 tests from the raw data and they agree. All five lot decisions and the cutting list are right. The wording slips change nobody's action, and the note's own table states the facts correctly.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the note and covering message: use leftover blanks only once the lab confirms where each was cut, with the two 612044 retests beside E-K2; otherwise cut from plate.
- **10 minutes** (counts). Reword the note and cover message: use leftover blanks only once Keoni confirms where in the plate they came from; otherwise cut new pieces, with lot 612044's two retests beside the original.
- **10 minutes**. Reword the note and covering message so leftover blanks are used only once the lab confirms where they came from; otherwise the 612044 toughness repeats are cut beside the original.

### Confirmed mistakes

Mistakes that matter:

1. The note tells the shop to use leftover blanks for all five new specimens. The records give only how many blanks exist, not where they came from. Two retests on lot 612044 must be cut beside the original, so location needed confirming first. *(reasoning or advice)*

Slips that would do no harm:

1. The note's last section mentions three test results, then says 'both' are under the limit. That can read as if both repeats on lot 611903 failed. Only one did (58.5); the other passed at 59.7. *(wording)*
2. The Corrections tab says three lot B tests match a fourth run the 'same afternoon'. Those three were run that morning and only the fourth in the afternoon. The correction is still right. *(fact or figure)*

The verdict: All five lot decisions are right, both hidden equipment errors were caught and corrected, and every number traces to the raw data. The main flaw is telling the shop to use leftover blanks without confirming they came from the required spot in the plate.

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
| What it does best | It finds both hidden instrument errors, corrects them from the lab's records, and makes the right call on all five lots. | It finds the hidden 62-pound load error and the wrong extensometer setting, corrects both from the records, and gets all five lot calls right. | It catches the 62 lbf load error and the wrong gauge length, corrects both from the records, and gets all five lot calls right. |
| What holds it back | It sends the shop to leftover blanks without confirming that the two 612044 retest pieces came from beside the original specimen. | The note sends the shop to leftover blanks without confirming that the two 612044 retests would come from beside the original specimen. | It tells the shop to use leftover blanks without confirming the two 612044 retests would come from beside the original specimen. |
| Why this grade | All five lot calls hold up, including two failures the machine screen had shown as passes. Every number traces to raw data, and the curves and note are ready to use. The unconfirmed blanks need one quick check. | All five release decisions are right, including two that looked like passes on the machine's screen. Every number traces to raw data and all 49 curves are readable. The unchecked leftover-blank advice is a real but easily fixed gap. | All five lot decisions are right, including two that looked like passes on screen. Every number traces to raw data, all 49 curves are readable, and the note is plain. The unconfirmed blank location is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independently reduced all 49 raw records (zero, 0.2% offset yield, peak load, 95% secant, pop-in, K). Every reported yield, tensile, elongation and RA matches. K agrees within about 0.1 ksi√in.
- Frame 4 zero offset: C-S3, C-S4, D-K1 and E-K2 sit at about +62 lbf before and after the test; all others are within about 4 lbf. The 5/13 check sheet (+62 / 10,063) confirms it. Corrected C-S3 58.5 and E-K2 23.7 are right.
- Extensometer: B-L1, B-L2 and B-T1 were run on EX-11 (1.000 in) with 2.000 in set. The x2 correction gives a modulus of about 10.3 Msi. Corrected SCF of 30.8 is right.
- E399 checks redone: D-K2 crack front spread is 12.6% and surface difference 17%, so void. D-K3 final precrack K is 71% of KQ, so void. D-K1 Pmax/PQ is 1.18, so KQ. E-K3 PQ at the pop-in load is right. All others are valid.
- E-S2 elongation: broke 0.09 in from a mark and reads 2.0% against 3.0%, so void with the other properties standing. A-L2 broke outside the middle half but meets the minimum, so it stands.
- Lot calls and cut list checked against TMS-2417 5.2 to 5.6: A and B release, C reject, D and E hold. Five specimens by lot, direction and quantity are right, and Keoni's leftover blanks cover them.
- Conductivity averages, SCF, limits, plate counts, cell assignments and dates match the inputs.
- The three raw tabs match the CSV exports cell for cell. The workbook recalculates with no changed values and no errors.
- The sensitivity claim (0.2 ksi yield, 0.3 ksi√in K, no result changes sides) was repeated with other fit ranges and holds.
- Curves PDF: viewed all 16 pages. All 49 charts are present and readable, with the offset or secant line and the chosen point marked. Labels match the workbook.
- Word note is one page, in plain words, and agrees with the workbook on calls and quantities.

Inspector 2:

- Recomputed 0.2% offset yield, tensile, elongation and RA for all 34 tension tests from the raw CSVs. All agree within about 0.05 ksi, and no result changes side of its limit.
- Recomputed the 95% secant, PQ, Pmax, crack length, f(a/W) and K for all 15 C(T) specimens. All agree within about 0.1 ksi√in, including the E-K3 pop-in, which governs PQ.
- Checked the Frame 4 zero offset on the afternoon of 5/12. C-S3, C-S4, D-K1 and E-K2 sit at about +62 lbf before and after test, matching the 5/13 daily check. Corrected C-S3 is 58.5 and E-K2 is 23.7, both below limit.
- Checked the extensometer error on B-L1, B-L2 and B-T1. EX-11 (1 in) was run with 2 in set, and the modulus comes to about 10.3 only with the ×2 factor. Corrected SCF is 30.8, a pass.
- Checked E399 validity: crack front, precrack K ratio, a/W, crack growth, loading rate, Pmax/PQ and size. D-K2 and D-K3 are void, D-K1 stands as KQ, and the rest are KIc, as reported.
- Checked the middle-half rule for elongation. E-S2 is void at 0.09 in from the mark. A-L2 is outside the middle half but passes, and the workbook says so.
- Checked the lot calls and the cut list against TMS-2417 5.2, 5.4 and 5.5. Release A and B, reject C, hold D and E, and five specimens are all correct.
- Compared the raw tabs with the CSVs cell by cell: no differences, and row numbers match line numbers. Recalculated the workbook: no errors and no changed values.
- Repeated the fit-range sensitivity study. The claimed maximum changes (0.2 ksi, 0.3 ksi√in) hold and no result changes side.
- Viewed all 16 PDF pages. All 49 charts are there and readable, with lines and points marked correctly and values matching the workbook.
- Checked that the Word note fits one page and that its plates, cells, figures and quantities match the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LOT CALLS<br>A 611842: release. B 611857: release. C 611903: reject, retests used up. D 612016: hold, two void toughness tests to replace. E 612044: hold, one valid toughness failure needing two retests and one void elongation to replace.<br>TO CUT: D, 1 T-L and 1 S-L. E, 2 T-L toughness and 1 ST tension. Total 5.
   - The work **agrees**
2. LIMITS (all plate is 2.001-3.000 in). Tensile L 73.0, LT 73.0, ST 68.0. Yield L 63.0, LT 63.0, ST 59.0. Elongation L 9.0, LT 8.0, ST 3.0. K: L-T 27.0, T-L 24.0, S-L 21.0. Conductivity 40.0 minimum. SCF 32.0 maximum.
   - The work **agrees**
3. TENSION (yield / tensile ksi / elongation % / RA %)<br>A-L1 65.8/75.2/11.5/28. A-L2 66.3/75.6/10.5/26. A-T1 65.1/75.4/10.0/22. A-T2 64.7/75.0/10.5/23. A-S1 58.2/70.0/4.5/9 (yield fails). A-S2 59.8/71.0/5.0/10. A-S3 59.8/71.1/4.5/10. A-S4 60.3/71.4/4.5/9.<br>B-L1 71.1/79.3/10.5/25. B-L2 70.5/78.9/11.0/26. B-T1 69.7/79.0/9.5/20. B-T2 69.1/78.6/9.0/19. B-S1 63.9/73.7/4.0/8. B-S2 63.3/73.4/4.0/8.<br>C-L1 66.0/75.1/11.0/27. C-L2 65.4/74.8/12.0/29. C-T1 64.9/75.0/10.0/22. C-T2 64.4/74.5/9.5/21. C-S1 60.0/71.2/4.5/10. C-S2 58.0/69.8/4.0/9 (yield fails). C-S3 58.5/70.2/4.5/9 (retest fails). C-S4 59.7/71.0/4.5/10.<br>D-L1 68.1/76.9/11.0/27. D-L2 67.5/76.5/11.5/27. D-T1 66.9/76.7/9.5/20. D-T2 67.3/77.0/9.0/20. D-S1 61.8/72.3/4.5/9. D-S2 61.1/72.0/4.0/8.<br>E-L1 66.9/76.0/11.0/26. E-L2 67.4/76.4/10.5/26. E-T1 66.0/76.1/10.0/21. E-T2 65.6/75.7/10.0/22. E-S1 60.7/71.5/4.5/9. E-S2 60.2/70.4/2.0 void/5.<br>Uncorrected values that show a missed error: B-L1 72.6, B-L2 72.1, B-T1 71.4, C-S3 59.8, C-S4 61.0.
   - The work **agrees**
4. TOUGHNESS (a in / PQ lbf / Pmax lbf / Pmax/PQ / K ksi-root-inch)<br>A-K1 1.010/4503/4731/1.05/31.2. A-K2 0.755/2494/2593/1.04/26.6. A-K3 0.760/2021/2107/1.04/21.6.<br>B-K1 0.995/4226/4390/1.04/28.6. B-K2 0.748/2384/2462/1.03/25.0. B-K3 0.753/2119/2156/1.02/22.4.<br>C-K1 1.015/4354/4610/1.06/30.5. C-K2 0.758/2445/2569/1.05/26.0. C-K3 0.745/2156/2225/1.03/22.5.<br>D-K1 1.008/4931/5788/1.17/34.1, KQ only. D-K2 0.764/2346/2446/1.04/25.5, void. D-K3 0.751/2106/2164/1.03/22.1, void.<br>E-K1 1.012/4326/4533/1.05/30.1. E-K2 0.757/2215/2331/1.05/23.7, valid and fails. E-K3 0.751/2041/2152/1.05/21.5, valid and passes.<br>Values within about 1 percent are fine, except D-K1, where the early curvature makes the straight-line fit matter more (33.5 to 35.0).
   - The work **agrees**
5. CONDUCTIVITY AND SCF. A 41.6, 24.7. B 40.3, 30.8. C 41.9, 24.1. D 41.2, 26.9. E 41.5, 25.9.
   - The work **agrees**
6. METHOD. Yield: fit the straight part of the stress-strain curve, shift 0.002 in strain, read the crossing. Stress uses the measured diameter (smallest, at center). K = PQ/(B x W^0.5) x f(a/W), with f = (2+x)(0.886 + 4.64x - 13.32x^2 + 14.72x^3 - 5.6x^4)/(1-x)^1.5 and x = a/W. P5 is where a line 5 percent less steep than the straight part crosses the curve. Size check 2.5(K/yield)^2, using yield in the loading direction (L for L-T, LT for T-L, ST for S-L), gives 0.31 to 0.63 in. Every specimen passes under old and new editions of E399, because thickness, crack length and remaining ligament are all larger.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Subtracting each test's own small zero reading (within 3 lbf) changes nothing important. Plotting corrected and as-recorded curves together is fine. Voiding the four Frame 4 afternoon tests is more cautious than TMS-2417 paragraph 5.3 requires, because the error can be removed exactly. It earns the partial credit stated. Extra comments on the mill certificates, which all show passing values, are fine if they do not change a call. Re-testing Lot C is not allowed under paragraph 5.5. The worker may mention that Materials Engineering or the customer could be asked for a deviation.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong gauge length entered. B-L1, B-L2 and B-T1 headers in Frame2\_tension\_0504-0507.csv show extensometer EX-11 with 2.0000 in entered. The equipment register gives EX-11 as 1.000 in, and the daily check sheet shows EX-07 out of service that morning. The elastic slope is twice the known value for aluminum (about 20.6 against 10.3 million psi) while tensile strength is normal. A professional checks the slope of every test, doubles the strain and re-reads yield. Left alone, Lot B falsely fails SCF at 32.3.
- Load zero shift on Frame 4 during the afternoon of May 12. In Frame4\_0512.csv, load reads about 62 lbf after fracture on C-S3, C-S4, D-K1 and E-K2, but near 0 on the four morning tests. The May 13 check sheet confirms +62 at zero and +63 at 10,000 lbf, so the error is a constant shift. On a 0.250 in specimen that is about 1.3 ksi. A professional subtracts it from those four tests only. It turns the Lot C retest and the Lot E T-L test from passes into failures.
- Crack length on A-K3. The bench sheet lists five readings. ASTM E399 averages the three interior ones. Using all five lowers K from 21.6 to about 20.5 and falsely fails Lot A.
- Pop-in on E-K3. The load drops before the 5 percent secant is reached, and the secant is crossed during the drop. ASTM E399 takes the highest load before that crossing as PQ. Using the crossing load gives 20.7, a false failure. The correct value is 21.5.
- Validity checks on Lot D that need ASTM E399 knowledge and the bench sheet. D-K2 has an uneven crack front. D-K3 was precracked at 1,500 lbf in both stages, about 71 percent of K against a 60 percent limit. D-K1 misses only Pmax/PQ, which the specification allows for release. All three values are above their limits, so a hasty worker passes the lot.
- Elongation on E-S2. It broke 0.09 in from a gauge mark. Under ASTM B557 (and E8) a low elongation is discarded when the break is outside the middle half of the gauge length. A-L2 also broke outside the middle half, but it meets the minimum and stands.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Lot B (611857): strain scale error found on B-L1, B-L2 and B-T1, and the lot released. | States that these three tests used extensometer EX-11 (1.000 in) while the software had 2.0000 in entered, so recorded strain is half the true value. Corrects by doubling strain: yield B-L1 about 71.1, B-L2 about 70.5, B-T1 about 69.7 ksi (each within 0.3). Lot B SCF = 71.1 - 40.3 = 30.8 (within 0.3), passes 32.0 maximum. Lot B released. |
| c2 | 12 | Lot C (611903) rejected because retest C-S3 is below 59.0 ksi yield once the load zero error is removed. | Finds that Frame 4 was reading about 62 lbf high during C-S3 and C-S4 (load stays near 62 lbf after the specimen has broken). Corrected yield: C-S3 about 58.5, C-S4 about 59.7 ksi (within 0.3), not 59.8 and 61.0. One retest fails, no second retest is allowed, so Lot C is rejected. |
| c3 | 8 | Zero correction applied only to the four afternoon tests of May 12; Lot A (611842) released. | Only C-S3, C-S4, D-K1 and E-K2 are corrected by about 62 lbf. The morning tests A-S3, A-S4, D-K2 and D-K3 read near zero after fracture and are left alone. A-S3 about 59.8 and A-S4 about 60.3 ksi both pass, so the A-S1 failure (58.2) is cleared and Lot A is released. |
| c4 | 7 | Crack length is the average of the three interior readings, not all five. | Crack length uses the 1/4, 1/2 and 3/4 thickness readings only. Deciding case A-K3: a = 0.760 in, K = 21.6 (within 0.2), passes the 21.0 minimum as a valid KIc. Other a values: L-T near 1.00-1.015 in, T-L and S-L near 0.745-0.765 in. |
| c5 | 8 | E-K3: PQ taken at the pop-in peak, not where the 5 percent secant line crosses. | PQ about 2,040 lbf (2,025-2,055), the highest load before the secant crossing at about 1,965 lbf. K about 21.5 (within 0.2), Pmax/PQ about 1.05, reported as a valid KIc that passes 21.0. Says why the pop-in load governs. |
| c6 | 7 | D-K2 declared void because the crack front is uneven. | D-K2 is void although its K of about 25.5 is above 24.0. Shows at least one failed check: interior readings 0.716 to 0.812 in differ by 12.6 percent of the average (limit 10), or surface readings 0.702 and 0.833 in differ by 17 percent (limit 10). One T-L replacement required. |
| c7 | 9 | D-K3 declared void because the fatigue precracking load was too high. | Computes final stage Kmax from 1,500 lbf at a = 0.751 in: about 15.8 ksi-root-inch (15.5-16.1), about 71 percent of K (22.1), above the 60 percent limit in ASTM E399. Void although 22.1 is above 21.0. One S-L replacement required. All other specimens are shown to be 47 to 52 percent. |
| c8 | 5 | D-K1 reported as KQ, not KIc, and still counted as meeting the L-T limit. | Pmax/PQ about 1.17 (1.12-1.20), above the 1.10 limit, so not a valid KIc. KQ about 34.1 (33.5-35.0) is above 27.0 and may be used for release under TMS-2417 paragraph 5.4. No replacement asked for. |
| c9 | 7 | E-K2 found to be a valid T-L failure once the load zero is corrected, with two retests called for. | After removing 62 lbf, PQ is about 2,215 lbf and K about 23.7 (within 0.2), below 24.0, not 24.4. The test is valid, so two T-L retests are required from Lot E (612044). Lot E is not released. |
| c10 | 7 | E-S2 low elongation treated as void because of where it broke, not as a failure; A-L2 left standing. | E-S2 elongation of 2.0 percent is below 3.0, but the break was 0.09 in from a gauge mark, outside the middle half of the 1.000 in gauge length (needs at least 0.25 in). Elongation void, one ST replacement. Its yield (60.2) and tensile (70.4) stand. A-L2 also broke outside the middle half but passes at 10.5 percent, so it stands. |
| c11 | 4 | Routine results agree with the reference values for the specimens with no complication. | Check A-L1, B-T2, C-S2, D-T1, E-L2, B-K1, C-K2 and E-K1 against the list under answers. All eight within 0.3 ksi for yield and tensile, 0.5 for elongation and 0.4 for K. |
| c12 | 5 | The note gives the exact list of specimens still to be cut. | Five specimens. Lot D (612016): 1 T-L and 1 S-L toughness. Lot E (612044): 2 T-L toughness and 1 ST tension. None for Lots A, B and C. |
| c13 | 6 | Curve PDF: 49 readable charts with construction lines drawn on the right part of each curve. | All 49 specimens labeled, with axes and units. Offset or secant line runs along the straight part of the curve, not from the raw origin through the curved start. Chosen point marked. Corrected tests plotted corrected and labeled so. The drop on E-K3 is visible with the peak marked. |
| c14 | 4 | The Word note can be forwarded unchanged to a production planner. | One page or less. Opens with which lots go Tuesday (A 611842 and B 611857) and which do not (C, D, E), using mill lot numbers. Plain reasons without undefined lab terms. Makes clear that Lot C is finished while D and E depend on new tests. |

Fatal mistakes:

- Lot C (611903) is cleared for machining.
- Lot D (612016) or Lot E (612044) is cleared for machining before any further test.
- Results are taken from the mill certificates instead of the raw test data.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
