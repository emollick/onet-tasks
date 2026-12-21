Stephanie,

The Rev C request form is ready for you to release, and the design workbook is done. I left 7c blank for your signature. The core is **Δn 0.0111 ± 0.0005, diameter 6.25 ± 0.12 µm**.

| | Nominal lot | Worst lot they may ship | Limit |
|---|---|---|---|
| Coil loss, lead to lead | 0.268 dB | **0.293 dB** | 0.35 dB |
| 2 m cutoff | 1414 nm | **1473 nm** | 1480 nm |

In that worst lot, the two splices take 0.266 dB, the fiber 0.027 dB, and the bends almost nothing. The worst lot for bends totals 0.288 dB.

**Model against our data:** It matches all 13 readable bend tests within about 6%. The pilot coils were not used to fit it:

| Pilot coils | Model | Measured |
|---|---|---|
| Rev B | 3.37 dB | 3.20 to 3.43 dB |
| HN-80-13 | 0.38 dB | 0.38 and 0.39 dB |

**The choice to check:** A core of 0.0110 / 6.30 µm would be 0.006 dB lower. Its highest-cutoff lot is predicted at 1478 nm, or 1482 nm using the highest cutoff ratio in our five lots. Farmington Valley could ship a lot that fails the drawing, so I gave up the 0.006 dB for margin.

**Before you release**
- **Bend acceptance test:** I changed it to a 10 mm mandrel, 100 turns, 0.20 dB max. On a 12 mm mandrel, even the worst lot would read below their measurement floor.
- **Schedule:** Monday's slot plus six weeks is October 5, four days before your date. The next slot, two weeks later, would miss it.
- **Rev B:** Line 1d says Rev C replaces Rev B, as the form asks. Keep Rev B for the 20 mm standard sonde, where its coils read about 0.15 dB; Rev C would lose more at the splices.

**Remaining risks**
- **Splice scatter:** The loss figures are lot averages. If both splices run high (two standard deviations), a coil from the worst lot reads about 0.34 dB.
- **Lead fiber:** I used the 9.8 µm reel average. A 10.0 µm reel would put the worst lot at about 0.32 dB.
- **Temperature:** All our bend and splice data are at room temperature, but service goes to 125 °C. I'd run a hot test on the first Rev C coil.

Brian can type a counter-offer into the yellow cells on the Calculator sheet. It shows coil loss, cutoff and pass/fail. The "Form entries" sheet gives the matching form lines.

Files are in output/:
- FVF-F-014_CC-80_RevC_fiber_request.docx
- CC-80_RevC_design_workbook.xlsx

Jin
