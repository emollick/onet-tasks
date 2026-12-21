Dakota, the model, results and report are done, and this isn't paperwork: cal D fails. On the model it presses on a rod with well over 100 N at room temperature and 13.5 V. I recommend Walter doesn't release cal D with express-up or fob closing active. Please read the report before it goes to Julie.

| Requirement | Verdict on cal D |
|---|---|
| AP-01 pinch force | **Not met.** At 23 °C and 13.5 V: 153 N on a 25 mm rod met at speed, 162 to 282 N if the rod touches the glass at the start |
| AP-02 reversal | **Not met.** Small rods near the header stall the motor. The software logs "closed" and leaves the rod squeezed |
| AP-03 no false reversal | **Not met at −30 °C**, 10.0 to 10.5 V. This rests on seal drag I had to extrapolate |
| AP-04 supply dip | **Not met at −20 °C and below**, if the dip comes just before or in the header seal |
| AP-05 travel time | Met. Cold margin is thin: 7.9 s against 8.0 s |
| AP-06 motor off | Met at steady supply: 0.53 s against 0.6 s |
| AP-07 door slam | Open. Sandhills still owes the door trace |

**Jin's question: no, moving the two thresholds does not fix it.**
- **THR_RUN** must be at least 280 rpm to survive the supply dip, but at most 140 rpm to stay under 100 N at 80 °C and 16 V.
- **THR_SEAL** must be at least 940 rpm, but a stiff rod is over 100 N even at 20 rpm.
- **No threshold is active** at the start of travel or in the last few millimeters.
- **The three-week change may not be enough on its own.** The relay has to be told to open about one hall edge after contact with a stiff rod, and today's logic needs at least three. Check that in the model before committing.

**Why the bench looked fine:** the load cell's 3 Hz filter hid about a fifth of the peak. The gauge was 10 N/mm, against 20 and 65 N/mm for the standard's rods. Every pinch run used cal C, and cal D raised the force by about 30 N at 30 mm.

**How far to trust it:** the model matches the six bench pinch peaks within 0.4 N, and none of them were used to set it up. It has not been checked against stiff rods, or below −20 °C or above 70 °C.

Before you send it:
1. **Rod sizes, stiffness and accepted reopening positions** are from my knowledge of FMVSS 118, because the standard wasn't in the folder. The report asks Julie to confirm them.
2. **Jin:** what keeps the position count when the window is lowered normally? It isn't in `apinch.c`, so I assumed the count is right when closing starts.
3. **"Prepared by"** is blank for you, and the report is dated October 15.

The model reruns with `python3 run_all.py`, in about 6 minutes on one core.

Files are in /work/output:
- report.docx
- results.xlsx
- model.zip
