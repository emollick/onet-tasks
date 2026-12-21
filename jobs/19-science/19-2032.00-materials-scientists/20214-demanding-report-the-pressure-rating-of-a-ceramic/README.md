# Report the pressure rating of a ceramic liner

[All jobs](../../../README.md) › [Science](../../README.md) › [Materials Scientists](../README.md) › demanding assignment for O\*NET task 20214

> **O\*NET task:** Prepare reports, manuscripts, proposals, and technical manuals for use by other scientists and requestors, such as sponsors and customers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a final customer report saying what pressure a ceramic flow-meter liner can be rated at for 20 years and how to proof test it. |
|:---|:---|
| Employer (invented) | Turkey Creek Technical Ceramics, Kansas City, MO |
| To hand over | Word report with graphs, and an Excel calculation workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 56, 60, 70) |
| Left for a person after the AI | **55 minutes**, so 98.5% of a person's time is saved (three judges: 50 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Floyd Lindqvist, Prairie Fork Instruments  
> **To:** Ngozi Sandoval <ngozi.sandoval@turkeycreekceramics.com>  
> **Date:** Monday, May 11, 2026, 8:47 AM  
> **Subject:** HP-2 liner report
>
> Hi Ngozi,
>
> Hope you got outside this weekend. Thuy tells me the burst tests are finished and Ingrid has her fracture notes in, so I think you have everything. It should all be in the job 4471 folder: your test data, Brian's stress files, our spec and drawing, and the year of header pressures from Lori.
>
> Could you write it up as the final report on the liner? It goes to our design review on Friday, May 22. Edward Burke chairs that and he'll read page one and maybe the pictures, so page one has to work by itself. After that I'd like to hand the same report to Lori's people at Cimarron.
>
> What we need to get out of it:
>
> - Can we put 2,000 psi and 20 years on the nameplate? If not, which one of our nameplates can we use, and what would it take to get higher?
> - What should Bryan proof test each liner at, and how should he run it? We've been penciling in 3,000 psi, since 1.5 times is what we do on the steel bodies.
> - How many will we lose at proof? The first order is 240 meters and I have to tell purchasing how many liners to buy.
>
> I'm hoping this one is easy. Brian gets 88 MPa at the worst spot with everything on it, and your cert says the bars average 374.
>
> Please send the report as a Word file, with whatever graphs you think tell the story. I'd also like the calculations in an Excel workbook with live formulas where you can, because Brian will want to follow the numbers back to the raw data. If you do the heavy lifting in code, that's fine, just put the inputs and results in the workbook so he can check them.
>
> I'm out at a customer site most of this week with lousy signal, so if something isn't nailed down, make a sensible call and say so in the report.
>
> Thanks a bunch,  
> Floyd
>
> Floyd Lindqvist  
> Product Engineering, Prairie Fork Instruments  
> Lenexa, Kansas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FEA\_HP2L\_elements.csv](inputs/FEA_HP2L_elements.csv) · CSV table, 430 KB
- [FEA\_HP2L\_memo.pdf](inputs/FEA_HP2L_memo.pdf) · PDF, 3 KB
- [FEA\_HP2L\_surfaces.csv](inputs/FEA_HP2L_surfaces.csv) · CSV table, 126 KB
- [FX-26-044\_fractography.docx](inputs/FX-26-044_fractography.docx) · Word document, 39 KB
- [HDR-3\_2025\_hourly.csv](inputs/HDR-3_2025_hourly.csv) · CSV table, 281 KB
- [HP2-L-101\_RevB\_liner.pdf](inputs/HP2-L-101_RevB_liner.pdf) · PDF, 6 KB
- [PFI-SPEC-0417\_RevC.docx](inputs/PFI-SPEC-0417_RevC.docx) · Word document, 38 KB
- [QP-12\_customer\_reports.docx](inputs/QP-12_customer_reports.docx) · Word document, 36 KB
- [RE\_HDR-3\_pressure\_history.eml](inputs/RE_HDR-3_pressure_history.eml) · email, 1 KB
- [TC-995\_lot\_2602\_certificate.pdf](inputs/TC-995_lot_2602_certificate.pdf) · PDF, 3 KB
- [TR-26-118\_bar\_tests.xlsx](inputs/TR-26-118_bar_tests.xlsx) · Excel workbook, 12 KB
- [TR-26-131\_liner\_burst.xlsx](inputs/TR-26-131_liner_burst.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TCTC-R-26-031\_calculations.xlsx](output/TCTC-R-26-031_calculations.xlsx) · Excel workbook, 2.0 MB
- [TCTC-R-26-031\_HP-2\_liner\_report.docx](output/TCTC-R-26-031_HP-2_liner_report.docx) · Word document, 733 KB

TCTC-R-26-031\_HP-2\_liner\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TCTC-R-26-031_HP-2_liner_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TCTC-R-26-031_HP-2_liner_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Floyd,
>
> I've attached the liner report (Word, 10 pages) and the calculation workbook (Excel). It isn't the easy one you hoped for: we can't support 2,000 psi and 20 years.
>
> **Nameplate: 1,500 psi.**
> - **Why not 2,000:** your spec wants a proof test hard enough that any liner that passes will last. For 2,000 psi that takes a 5,836 psi proof, and your stand stops at 4,800. 1,750 doesn't fit either.
> - **Margin at 1,500:** it is thin. On best-fit values, the weakest liner that passes has 29 years of your specified duty in it. The 95% lower bound is only about 3 years.
> - **Going higher:** it takes electrode holes without drill cracks, a stronger stand and new burst tests.
>
> **Why 88 against 374 MPa misleads:** 374 is for smooth bars broken in seconds in air. The liners break from core-drill cracks in the electrode holes, at about 230 MPa. Those cracks also grow slowly in brine.
>
> **Proof test: 4,700 ± 50 psi on the bare liner.** Ramp at 500 psi/s, hold 2 seconds, then dump. A 3,000 psi proof is gentler than your own assembled test at 2,000 psi, so it would prove nothing. Bryan's steel-body recipe would break about 16% of the liners instead of about 4%.
>
> **Losses: about 4 in 100.** Buy 264 for the 240 meters, with an option on 16 more. The estimate rests on 12 liners, so the true rate could be as high as 14%.
>
> **Changes needed on your side**
> 1. Do the electrode fitting and lapping (op 30) before the proof test (op 20). Lapping afterwards can add cracks that no test has seen.
> 2. Put an upper limit of 18.5 kN on the clamp load. The spec gives only a nominal 18.
>
> **Questions for you**
> 1. Is a best-fit rating enough for the review? I followed the spec, which says yes. If you want the lower bound to clear 20 years too, use the 1,250 psi label with the same proof test. On a header run like HDR-3, the 1,500 psi liner clears it as well.
> 2. Can you hold the clamp to 18.5 kN? I assumed exactly 18. If you can't, use 1,250 psi.
>
> **Before it goes to Cimarron**
> - The Reviewed and Approved lines are blank and need signing here.
> - Report number 26-031 was the next free one on May 1 and needs checking against our log.
> - HDR-3 ran slightly above your 65 °C limit for 707 hours last year, so settle that with Lori.
> - Section 7 has your loss rate and buying numbers. Decide whether you want Cimarron to see them.
>
> For Brian: the workbook runs on live formulas from the raw data. The few results that came from code are marked in amber.
>
> Files are in output/:
> - TCTC-R-26-031_HP-2_liner_report.docx
> - TCTC-R-26-031_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The main answers are sound and well explained. But the workbook may break when opened in Excel, page 1 leaves out when the rating must drop, and the advice on going higher could prompt an unnecessary stand purchase.
  - Rename the five workbook labels that Excel mistakes for cell addresses, update the formulas using them, then open it in Excel and confirm the results are unchanged. (15 minutes)
  - State on page 1 that ordinary bolt tightening can miss the 18.5 kN clamp limit, and that the label must then drop to 1,250 psi. (10 minutes)
  - Correct page 1 and section 8: proof testing the liner while clamped could bring 1,750 psi within the present stand, though stronger holes are still needed. (25 minutes)
- **55 minutes** (counts). The main answers are sound and well supported. But the workbook may break when opened in Excel, page 1 hides a condition the rating depends on, and the upgrade advice could prompt an unnecessary stand purchase.
  - Rename the five workbook labels that Excel mistakes for cell addresses, update the formulas using them, then open it in Excel and confirm the results still match the report. (20 minutes)
  - Say on page 1 that ordinary bolt tightening can miss the 18.5 kN clamp limit, and that the label must drop to 1,250 psi if the limit cannot be held. (10 minutes)
  - Correct section 8 and page 1: clamping the liner during proof could bring 1,750 psi within the present stand, so a stronger stand is not the only route. (25 minutes)
- **60 minutes**. The main answer, 1,500 psi with a 4,700 psi proof test, is sound and well explained. But the workbook may break in Excel, page 1 omits a key condition, and the upgrade advice could prompt needless equipment spending.
  - Rename the five workbook names that clash with Excel cell addresses, update the formulas using them, then open it in Excel and confirm the results still match the report. (20 minutes)
  - Say on page 1 that ordinary bolt tightening can miss the 18.5 kN clamp limit, and that the label must then drop to 1,250 psi. (10 minutes)
  - Correct the claim, on page 1, in section 8 and in the message, that 1,750 psi needs a stronger test stand; clamping the liner during proof testing is an alternative. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Five named cells in the workbook (FMU1, FR2, EQ1, EQ2, EQ3) are also real Excel cell addresses, which Excel does not allow. It is likely to report damage and miscalculate the crack growth constant behind every rating. They need renaming. *(does not work)*
2. Page 1 backs a 1,500 psi label if clamp load stays under 18.5 kN. It omits that ordinary bolt torque often scatters by 25%, and that the label must then drop to 1,250 psi. The review chair reads only page 1. *(missing)*
3. Section 8 says a 1,750 psi label needs a stronger proof stand. Clamping the liner at 18 kN during the proof test cuts the pressure needed to about 4,670 psi, within the present stand. Stronger holes would still be needed to limit losses. *(missing)*

Slips that would do no harm:

1. The report says there is a 45% chance the true loss rate is above 5%. That figure is how often a repeat 12-liner test would estimate above 5%. The chance for the true rate is nearer 30%. *(reasoning or advice)*
2. The report says the 1,250 psi label is covered up to a 28 kN clamp load. The workbook's limit is 27.8 kN, so a safety limit was rounded up slightly past what the proof test covers. *(fact or figure)*

The verdict: The report soundly rejects 2,000 psi and supports 1,500 psi with a 4,700 psi proof test, and its main figures check out. But the workbook will probably break in Excel, and page 1 omits the fallback if clamp load cannot be held.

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
| What it does best | It finds the spot along the electrode hole that truly sets the proof pressure, and turns that into a clear label, recipe and purchase number. | It finds that the clamp load, not the peak stress point, sets the proof pressure, and turns that into a clear 1,500 psi answer. | It finds that the clamped outer hole wall, not the peak-stress spot, sets the proof pressure, and turns that into a clear 1,500 psi answer. |
| What holds it back | Five workbook cell names clash with real Excel addresses, so the customer's engineer may open a damaged file that miscalculates the crack growth constant. | Some workbook cell names clash with Excel addresses, so the live calculations may break when Brian opens or recalculates the file. | Five illegal cell names will probably trigger a repair warning in Excel and break the crack-growth constant that Brian needs to trace. |
| Why this grade | It answers all three questions correctly, with sound reasoning and honest limits. Most professionals would miss some of the traps it catches. The workbook naming fault and the page 1 clamp omission are real but quickly fixed. | It answers all three questions correctly on page one, catches traps most would miss, and is honest about thin margins. The workbook naming fault and understated clamp warning need quick fixes but don't change the advice. | The label, proof recipe and purchase number are sound, well explained and usable at the review. Many specialists would miss the clamp effect. The workbook naming fault and understated bolt scatter need quick fixes but leave the answers standing. |

<details>
<summary>1 report that did not hold when checked</summary>

- The recipe says 'Bare liner, ends free, fluid in the holes' and lists the stand default as 'Same'. It never tells Bryan to blank the electrode holes at the OD. Without that, the two 6 mm through-holes either leak or are sealed some other way, and the hole wall may not see the pressure the calculation assumes. The spec does not say that PS-3 fills the holes, so 'Same' is unsupported.
  - Dropped: Table 5 does specify "fluid in the holes" and says it matches the burst tests. That already requires sealing at the outside; the fitting detail is the stand operator's.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Bar stresses (107 bars), crack-growth fit and B recomputed from raw loads: n = 36.2, B = 4.41, mean strengths 414/374 MPa. All match the report.
- Proof pressure needed at all 1,150 surface faces and 3,960 elements: 3,388 / 3,990 / 4,600 / 5,215 / 5,836 psi, governed by the hole wall at r = 21.4 mm. Matches.
- HDR-3 record: 12 drop-outs, 357 h above 1,250 psi, 1,502 psi maximum, 707 h above 65 °C. Matches.
- Assured life: 29 years best fit. My own bootstrap gives 3.4 years as the 95% lower bound and 4,921 psi as the proof upper bound. Matches.
- Weibull fit with T-07 as a survivor: m = 11.7, corrected to 10.2, P0 = 6,467 psi. Losses are 3.7% (recommended recipe), 16.0% (default), 3.9% (200 psi/s) and 5.6% (10 s hold). Matches.
- Sensitivity cases for clamp 19.8 and 22.5 kN, pressure in cracks, 120% hours, bars put back in and +2% dry strength all reproduced. The 28 kN clamp limit for the 1,250 psi label did not hold.
- Appendix A read against the burst sheet and fractography notes, no errors seen. Appendix B compared with the raw data by script: no mismatches.
- All ten report page images viewed: figures are readable and agree with the text.
- Workbook XML and defined names inspected, and the file recalculated in LibreOffice. Values hold there, but five defined names are illegal in Excel. Excel itself was not available to run.

Inspector 2:

- Bar stresses recalculated from the raw loads: S1 414 MPa, S2 374 MPa (SD 26), S3 group means 263 to 337 MPa. All match. All 107 Appendix B rows agree with the raw data.
- Crack growth fit redone in my own code: n = 36.20, B = 4.41 from 60 brine and 15 oil bars. Matches.
- FEA tensors combined from the raw files: 88.0 MPa peak at 2,000 psi with clamp, 69 MPa at 1,500 psi. Matches the memo and the report.
- Proof pressure needed at all 1,150 faces: 3,388 / 3,990 / 4,600 / 5,215 / 5,836 psi, governed at r = 21.4 mm on the hole wall. Matches. Worst interior element is 4,410 psi, also matching.
- Assured life at 4,650 psi: 29 years (1,500 psi label), about 3,800 years (1,250 psi label), about 3,740 years (HDR-3 duty). Matches. My own bootstrap gives lower bounds of 3.6, 279 and 265 years, close to the 3.4, 259 and 245 in the workbook.
- HDR-3 record: 8,760 rows, 12 drop-outs, 357 hours above 1,250 psi, maximum 1,502 psi, 707 hours above 65 °C. All match.
- Weibull fit with T-07 as a survivor: m = 11.71 uncorrected, P0 = 6,467 psi. Losses are 3.7 % with the fast recipe and 16 % with the default. Matches.
- Sensitivity cases rerun: crack pressure, 2 % higher dry strength, 120 % hours, clamp 19.8 and 22.5 kN, no overpressure, S3-08 and S3-19 included. All match.
- Clamp limits checked: the 1,500 psi label is covered to 18.75 kN and the 1,250 psi label to 27.8 kN. The report rounds both up.
- Raw data in the workbook compared with inputs/: no differences in bars, stress file or header record. Full LibreOffice recalculation gave no changed values and no errors.
- All ten report page images viewed: figures are legible and agree with the text and tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Bar stress = 3PL/(4bd²), L = 40 mm. Means: S1 oil 414 MPa (median 415), S2 air 374 MPa. Brine means at five rates from 0.02 to 200 MPa/s: 263, 280, 297, 317, 337 MPa (12 valid bars each).
   - The work **agrees**
2. CRACK GROWTH. Log-log fit of 60 brine bars: n = 36.2, D = 292 (MPa and s), standard error of slope 8.7 %, two-sided 90 % interval on n 31.5 to 42.5, so the one-sided 95 % lower bound is 31.5. B = D^(n+1) / [(n+1) Si^(n-2)] = 3.8 MPa² s with Si = 415 MPa. Fitting to rate medians gives n = 36.7 and 4,560 psi at 1,500 psi nameplate, also acceptable.
   - The work **agrees**
3. STRESS. Peak face: hole wall at radius 12.8 mm. 5.49 MPa per MPa of pressure, clamp 12.3 MPa. Service stress at 1,250 / 1,500 / 1,750 / 2,000 psi: 59.6 / 69.1 / 78.5 / 88.0 MPa. Controlling face: hole wall at radius 21.4 mm. 3.67 MPa per MPa, clamp 13.7 MPa, 51.6 MPa at 1,500 psi.
   - The work **agrees**
4. DUTY. 357 hours above 1,250 psig, maximum 1,502 psig. The -999 readings (12) and shutdown hours are not excursions. Life used = 20 years at nameplate x (1 + excursions + hydrostatic test). At 1,500 psi: peak face 1 + 3.0 + 0.25 = 4.3; controlling face 1 + 1.8 + 0.08 = 2.9.
   - The work **agrees**
5. PROOF. Assured life t = B Sp^(n-2) / Sa^n, where Sp is proof stress (pressure only) and Sa is service stress (pressure plus clamp). Required proof pressure over all surface points, for 1,000 / 1,250 / 1,500 / 1,750 / 2,000 psi: 3,400 / 4,010 / 4,620 / 5,240 / 5,860 psi. Peak face only: 3,000 / 3,620 / 4,240 / 4,880 / 5,510 psi. Stand limit is 4,800 psi, so 1,500 psi is the highest nameplate that works. A specified proof pressure of 4,650 to 4,800 psi is right; 4,700 or 4,750 psi is typical. At 4,700 psi the calculated life under the full duty is about 35 years at the worst point; at 4,250 psi it is only about 1 year.
   - The work **agrees**
6. COMMON WRONG ANSWERS. No clamp and no excursions: 2,000 psi appears to need about 4,480 psi and seems to pass. No clamp but excursions counted: 1,750 psi appears to pass at about 4,180 psi. Clamp but no excursions, peak only: 1,750 psi appears to pass at about 4,660 psi. Air strength as inert: 1,750 psi appears to pass at about 4,440 psi at the peak.
   - The work **does not give this**: Lists wrong routes; the work includes clamp, excursions and oil strength, so it avoids them all.
7. 95 % BOUND (n = 31.5, B = 21). Worst point: 4,260 psi for 1,250; 4,910 psi for 1,500; 5,570 psi for 1,750. Peak only for 1,500: 4,510 psi. At 1,500 psi nameplate and 4,750 psi proof the life at the bound is about 8 years. The spec (5.1) sets the rating on best-fit values and asks for the bound to be reported, so 1,500 psi stands but this must be disclosed.
   - The work **agrees**
8. BURST. Corrected to 50 psi/s, with T-07 suspended: characteristic 6,470 psi, modulus 11.7 (90 % interval about 7.6 to 16.8). If T-10 (pressing pore at the hole wall) is also suspended: 6,510 psi and 10.9. Both are fine. All 12 counted as failures: 6,320 psi, modulus 8.9, loss 7 % at 4,700 psi. Expected loss: 4,650 psi 2.1 %, 4,700 psi 2.4 %, 4,750 psi 2.7 %, 4,800 psi 3.0 %. With the small-sample correction to the modulus, about 3.3 to 4.5 %. 90 % interval at 4,700 psi: 0.4 to 10 %. Liners to start for 240 good: 246 expected, about 267 at the upper end. A 10-minute hold in brine is equal to about 5,450 psi in a ramp test, a loss of about 12 %.
   - The work **agrees**
9. BARS AGAINST LINERS. Bars at the liner stress rate (1.9 MPa/s) have characteristic strength about 305 MPa, modulus about 20. Effective area (model areas times 8): liner about 5 mm², bar about 43 mm². Predicted burst about 8,900 psi (volume scaling 9,300). Measured is about 72 % of that. Exact areas vary with the modulus and stress rule used.
   - The work **agrees**
10. WITHOUT PROOF. 20-year failure probability from the burst tests is about 3 in 10,000 at 1,500 psi and 6 in 1,000 at 2,000 psi. It may be reported, but spec 5.2 does not accept it as the life basis.
   - The work **differs, and the work is right**: About 1 in 1,000 and 1 in 100, because it uses the small-sample-corrected modulus; labelled information only.
11. GETTING HIGHER. For 1,750 psi: half clamp load 4,650 psi; liner clamped at 18 kN in the proof fixture 4,700 psi; relief valve at 110 % alone 5,130 psi, not enough. For 2,000 psi: half clamp 5,270 psi; half clamp plus 110 % relief 5,120 psi, still over the stand limit.
   - The work **differs, and the work is wrong**: Half-clamp figure agrees, but it omits clamping the liner during proof, which brings 1,750 psi within the stand.
12. ACCEPTABLE ALTERNATIVES. Other forms of the same theory (D and burst data, crack velocity constants, stress in psi) are fine if results fall in the ranges. An argument that a wet proof test screens better than the formula may appear as extra support, but it does not replace the minimum-life calculation required by spec 5.1.
   - The work **does not give this**: Lists acceptable alternative methods; the work uses the standard minimum-life calculation.

</details>

<details>
<summary>Complications built into the files</summary>

- Hole wall, not peak stress, controls the proof pressure (stress files with spec 4.1 and 6.1). Clamp stress stays about 12 to 14 MPa along the hole wall while pressure stress falls from 5.5 to 3.4 MPa per MPa going outward. The bare proof test therefore covers the outer wall least. A professional checks every point, not only the maximum.
- Pressure excursions (HDR-3 log with spec 3.3 and knowledge of the power law). Only 4 % of the hours are above nameplate, but with n near 36 they use more life than all the rest. A professional weights the hours by stress to the power n.
- Inert strength (bar test file with expert knowledge). The certificate figure is an air test that already includes crack growth. The dry silicone oil set S1 is the inert strength, although the file does not say so. Using air values gives a proof pressure about 9 % too low.
- Bars do not represent the part (bar tests, fracture notes and burst log together). Size scaling predicts that liners burst near 8,900 psi. They burst near 6,450 psi because of core-drill cracks. A professional uses bars only for crack growth constants and liners for strength and loss.
- T-07 and the slow ramps (burst log with fracture notes). T-07 is a rig failure. Counting it as a real failure pushes the predicted loss to about 7 %, over the 5 % limit, and would wrongly rule out 1,500 psi.
- Proof recipe and build order (spec sections 6.3 and 7 with expert knowledge). The default 10-minute hold and slow bleed suit steel but harm alumina in water. Hole dressing after proof can add cracks that were never proofed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is the nameplate recommendation 1,500 psi, with 2,000 and 1,750 psi both clearly refused? | Page one and the body both recommend 1,500 psi for 20 years with every liner proof tested. The reason given is that 1,750 and 2,000 psi need a proof pressure above the 4,800 psi stand limit (about 5,240 and 5,860 psi; values from the peak-stress point only, about 4,880 and 5,510 psi, also support the refusal). |
| c2 | 12 | Is proof pressure set by the worst point along the electrode hole wall, not just the peak-stress point? | The report checks life or required proof pressure point by point over the stress files. It finds that the outer part of the hole wall (radius about 21 mm) controls, because clamp stress is a larger share there. Required proof pressure is about 4,620 psi (accept 4,500 to 4,750) and the specified proof pressure lies at or above it and no higher than 4,800 psi. |
| c3 | 5 | Does the report show with a calculated life that a 3,000 psi proof test does not assure 20 years? | States that 3,000 psi is far too low and gives a figure. At a 2,000 psi nameplate it assures only seconds (about 3 s at the peak-stress point, under 1 s at the worst point). At a 1,500 psi nameplate it assures only minutes to hours (about 12 minutes at the worst point, 5 hours at the peak). Accept results within a factor of 10. |
| c4 | 9 | Are the slow crack growth constants right, using the dry oil bars (S1) as the inert strength? | Fit uses 60 of the 62 brine bars, with S3-08 (interrupted test) and S3-19 (handling chip, broke outside the inner pins) left out and named. Growth exponent n is about 36 (accept 34 to 38). Inert strength is about 415 MPa from set S1, not the 374 MPa air average. B is about 4 MPa² s (accept 2 to 8), or an equivalent form of the same relation is used. |
| c5 | 7 | Is the constant clamp stress kept separate from the pressure stress when service and proof are compared? | Service stress is clamp plus pressure; proof stress is pressure only, since the liner is proofed bare. At the peak point: about 5.5 MPa per MPa of pressure plus about 12 MPa from the clamp, giving about 69 MPa at 1,500 psi and 88 MPa at 2,000 psi. Says that a pressure ratio is therefore not the stress ratio. |
| c6 | 7 | Is time above nameplate turned into extra life used, by raising stress to the power n? | Counts about 357 hours a year above nameplate in the HDR-3 log (accept 340 to 375) and weights each by stress ratio to the power n. This adds about 3 times the normal yearly damage at the peak point, or about 1.8 times at the outer hole wall (about 8 times if clamp is ignored). Also includes the 10-minute hydrostatic test (a small addition). |
| c7 | 8 | Does the report show that the bar strengths overstate the liner, and explain why? | Scales bar strength to the liner by stressed area or volume and compares it with the burst tests. Bars predict roughly 8,000 to 9,500 psi against about 6,450 psi measured, so the liner is about 25 to 30 % weaker. Ties this to core-drill cracks at the electrode hole (70 to 160 µm deep) that the lengthwise-ground bars do not have. Tells Floyd that 374 against 88 MPa is not a safety factor. |
| c8 | 7 | Is the burst data analysed correctly, with T-07 treated as a rig failure and slow ramps allowed for? | T-07 (4,180 psi, cocked backing ring, broke at the end face) is left out or treated as a suspended test, with the reason. T-03 and T-04, ramped at 5 instead of 50 psi/s, are corrected upward by about 6 % or the effect is shown to be small. Characteristic burst is about 6,470 psi (accept 6,350 to 6,600) and Weibull modulus about 11 to 12 (accept 9 to 13). |
| c9 | 6 | Are the expected proof loss and liner order quantity given with a sensible range? | Best-estimate loss at the specified proof pressure is about 2 to 4 % (2.4 % at 4,700 psi), within the 5 % limit. A range is given that shows how little 12 burst tests can pin down, with an upper end near 8 to 13 %. Purchase quantity for 240 good liners is at least 246, with an allowance stated (about 250 to 275 in all). |
| c10 | 6 | Does the report replace the steel-body proof recipe with a fast ramp, short hold and fast dump? | Specifies a fast ramp (about 200 to 500 psi/s), a hold of a few seconds (no more than about 10 s) and release through the dump valve. Explains that cracks grow in water during a long hold and slow release, so the 10-minute hold breaks good liners (losses rise to roughly 12 %) and the slow release can leave survivors weaker than the proof level. |
| c11 | 5 | Does the report move the proof test to after the electrode holes are dressed with diamond paste? | Points out that router step 30 can add new cracks after the step 20 proof test, so the proof no longer covers the finished hole. Calls for the proof test after electrode fitting and before clamping in the body, or forbids any work on the hole after proof. |
| c12 | 6 | Does the report state what the 95 % bound on n does to the 1,500 psi rating? | Gives the one-sided 95 % lower bound on n, about 31 to 32. Says plainly that at this bound the required proof pressure rises above the stand limit (about 4,900 psi) or the assured life drops below 20 years (about 8 years at 4,750 psi). Says what could be done, such as more slow-rate tests or using 1,250 psi, which passes at the bound (about 4,260 psi). Figures from the peak point only (about 4,510 psi) are accepted if c2 was marked on that basis. |
| c13 | 4 | Does the report give calculated ways to reach a nameplate above 1,500 psi? | At least one change is worked out with numbers. Examples: halving the clamp load brings 1,750 psi down to about 4,650 psi proof; clamping the liner at 18 kN during proof brings it to about 4,700 psi. Makes clear that 2,000 psi needs more, such as a higher-pressure stand plus a stress reduction. Better hole finishing is described as cutting losses, not the required proof pressure. |
| c14 | 7 | Do page one, the graphs and the workbook let readers act on the results and trace them? | Page one gives the rating, proof pressure, recipe, loss and main conditions in plain words, with no warranty wording. Graphs include strength against loading rate, a burst Weibull plot, and a chart of required proof pressure against nameplate showing the 4,800 psi limit; all have labelled axes and units and are readable. The workbook goes from raw loads to the final figures, and its numbers match the report. |

Fatal mistakes:

- Approves a 2,000 psi nameplate for 20 years, or says a 3,000 psi proof test is enough.
- Uses the 374 MPa bar average against the 88 MPa service stress as proof that the liner is safe, ignoring crack growth over time.
- Invents test results or presents assumed values as measured data.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
