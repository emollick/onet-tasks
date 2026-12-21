# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brushy\_Shoals\_T1\_Calculations.xlsx

[Open the file](output/Brushy_Shoals_T1_Calculations.xlsx) · Excel workbook, 2.3 MB

**Sheet: Summary**

| T1-87 trip review: results and where each one is worked out |   |   |   |
|---|---|---|---|
| The Value column is all live links. Yellow cells with blue text anywhere in the book are inputs copied from the source files or choices you can change. |   |   |   |
| Result | Value | Limit / compare | Where, and what it means |
| A. Wiring |   |   |   |
| Phase B 462 CT, implied ratio x:5 | 499.759 | 300 | CT\_Tap. Should be 300 |
| Turns in phase B circuit from loop resistance | 99.6388 | 60 | CT\_Tap. 100 turns is X2-X5 |
| B. Trip 2, 8/7 |   |   |   |
| Load at trip, MVA | 7.0196 | 7.0099 | Trip\_0807, Margins B11: the load where the wrong tap reaches pickup |
| Element 2 IOP as found | 0.3003 | 0.3 | Trip\_0807. Only Element 2 picks up, as the relay recorded |
| Element 2 IOP, both fixed | 0.0039 | 0.3 | Trip\_0807 |
| C. Trip 1, 6/23 |   |   |   |
| Load before the fault, MVA | 4.2001 | 4.5 | Trip\_0623. One unit: the condition Keith proposes |
| Highest IOP as found | 1.6953 | 0.3 | Trip\_0623. All three elements pick up, as the relay recorded |
| Highest IOP, wiring fixed only | 1.6953 | 0.3 | Still trips |
| Highest IOP, settings fixed only | 0.4487 | 0.3 | Still trips |
| Highest IOP, both fixed | 0.0072 | 0.3 | Holds |
| Current missing inside T1 during the fault, A | 0.9959 | 0 | In equals out, so there was no fault in T1 |
| D. Closing in (worst record, 6/24) |   |   |   |
| As found: lowest 2nd harmonic, % | 16.3609 | 15 | Inrush\_0624. Held, barely |
| New W1CTC with IHBL left at Y: lowest 2nd harmonic, % | 13.795 | 15 | Inrush\_0624. Would trip |
| New W1CTC with IHBL = N: best blocker never below, % | 40.1673 | 15 | Inrush\_0624. Holds |
| E. Running, both fixed |   |   |   |
| IOP at 4.5 MVA | 0.0006 | 0.3 | Load\_Readings |
| IOP at 9.0 MVA | 0.0011 | 0.3 | Load\_Readings |
| As found at 4.5 MVA | 0.1926 | 0.3 | Margins. Steady load alone would hold |
| As found at 9.0 MVA | 0.3852 | 0.3 | Margins. Trips |
| F. T1 condition |   |   |   |
| Turns ratio, worst error 8/10 | 0.0012 | 0.005 | T1\_Tests |
| H1 exciting current against April | 0.417 |   | T1\_Tests. Taken half an hour after the DC test |
| H1 exciting watts against April | 0.0403 |   | T1\_Tests |
| TDCG 8/10, ppm | 97 | 480 | DGA. Compare is April 2025, before the oil was degassed |
| Limits of this work |   |   |   |
| Nobody has opened the 462 cabinet since April. The B tap landing is worked out from currents and resistance and must be seen. |   |   |   |
| Only two energizing records exist. A harder inrush than 6/24 is possible. |   |   |   |
| Relay logic is taken from Calc 26-017. The as-found replay matches every 87R pickup in both trip records. |   |   |   |
| The tap line impedance, generator fault data and line 4617 settings were not in the folder. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Source file given for each value. |   |   |   |
| Item | Value | Unit | Source |
| Relay MVA setting | 10 | MVA | SHO 1, Calc 26-017 sec. 3 |
| VWDG1 as found | 46 | kV | SHO 1 |
| HV nameplate volts, DETC position 1 (in service) | 48.3 | kV | Nameplate; TTR sheet 04/13/2026 "1 as left" and 08/10/2026; TTR 6.70 confirms |
| Low side volts | 4.16 | kV | Nameplate; Keith's instruction |
| 462 CT ratio setting (300:5) | 60 |   | SHO 1 |
| 41 CT ratio setting (2000:5) | 400 |   | SHO 1 |
| H0 CT ratio setting (200:5) | 40 |   | SHO 1 |
| Phase B 462 CT ratio, X2-X5 (500:5) | 100 |   | Finding, see CT\_Tap |
| TAP1 as found | 2.09 | A | SHO 1 |
| TAP2 | 3.47 | A | SHO 1 |
| O87P | 0.3 | pu | SHO 1 |
| SLP1 | 0.25 |   | SHO 1 (25 %) |
| SLP2 | 0.5 |   | SHO 1 (50 %) |
| IRS1 | 3 | pu | SHO 1 |
| U87P | 10 | pu | SHO 1 |
| PCT2 | 15 | % | SHO 1 |
| PCT4 | 15 | % | SHO 1 |
| 50N11P | 0.5 | A | SHO 1 |
| 50P11P as found | 45 | A | SHO 1 |
| 51P1P | 4 | A | SHO 1 |
| 46 kV three-phase fault, Forsyth Jct | 2380 | A | Calc 26-017 sec. 2 (utility source only) |
| 46 kV line-to-ground fault, Forsyth Jct | 1830 | A | Calc 26-017 sec. 2 (utility source only) |
| T1 impedance at 10 MVA | 7.75 | % | Nameplate |
| One unit | 4.5 | MVA | DWG BS-E-201 |
| Both units | 9 | MVA | DWG BS-E-201 |
| TAP1 new = MVA x 1000 / (1.732 x VWDG1 x CTR1) | 1.99 | A | Same formula as Calc 26-017 sec. 3, 48.30 kV in place of 46.00 kV |
| TAP2 check | 3.47 | A | Unchanged |
| Method (from Calc 26-017 sec. 4 to 6) |   |   |   |
| Phasors: full-cycle DFT, 32 samples/cycle, rms, taken straight from the unfiltered event records. Cosine-filter check gives the same conclusions (Inrush sheets, note). |   |   |   |
| Compensation: IWnC = \[CTC matrix\] x IWn / TAPn.   IOP = \|IW1C + IW2C\|.   IRT = (\|IW1C\| + \|IW2C\|) / 2. |   |   |   |
| Trip when IOP &gt; max(O87P, slope line) and the element is not blocked by harmonics. |   |   |   |
| IHBL = Y: each element blocked only by its own 2nd harmonic. IHBL = N: 2nd harmonic at or above PCT2 in any element blocks all three. |   |   |   |
| 5th harmonic is left out of the blocking test. It could only add blocking, so leaving it out is the conservative side for a hold check. |   |   |   |

**Sheet: Tables**

| Compensation matrices and DFT table |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Used by every calculation sheet. |   |   |   |   |   |   |
| Compensation matrices |   |   |   |   |   |   |
| CTC no. / row | a | b | c |   |   |   |
| 1 | 1 | 0 | 0 |   |   |   |
| 2 | 0 | 1 | 0 |   |   |   |
| 3 | 0 | 0 | 1 |   |   |   |
| 11 | 0.5774 | -0.5774 | 0 |   |   |   |
| 12 | 0 | 0.5774 | -0.5774 |   |   |   |
| 13 | -0.5774 | 0 | 0.5774 |   |   |   |
| 111 | 0.5774 | 0 | -0.5774 |   |   |   |
| 112 | -0.5774 | 0.5774 | 0 |   |   |   |
| 113 | 0 | -0.5774 | 0.5774 |   |   |   |
| 121 | 0.6667 | -0.3333 | -0.3333 |   |   |   |
| 122 | -0.3333 | 0.6667 | -0.3333 |   |   |   |
| 123 | -0.3333 | -0.3333 | 0.6667 |   |   |   |
| a, b, c multiply IA, IB, IC. Key = CTC x 10 + element. CTC 0: as measured. CTC 1: calc sec. 4. CTC 12: zero sequence removed, no angle shift. CTC 11: alternative for winding 1, with W2CTC = 0. |   |   |   |   |   |   |
| DFT table (sample k of 32) |   |   |   |   |   |   |
| k | cos 1 | sin 1 | cos 2 | sin 2 | cos 4 | sin 4 |
| 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 1 | 0.9808 | 0.1951 | 0.9239 | 0.3827 | 0.7071 | 0.7071 |
| 2 | 0.9239 | 0.3827 | 0.7071 | 0.7071 | 0 | 1 |
| 3 | 0.8315 | 0.5556 | 0.3827 | 0.9239 | -0.7071 | 0.7071 |
| 4 | 0.7071 | 0.7071 | 0 | 1 | -1 | 0 |
| 5 | 0.5556 | 0.8315 | -0.3827 | 0.9239 | -0.7071 | -0.7071 |
| 6 | 0.3827 | 0.9239 | -0.7071 | 0.7071 | -0 | -1 |
| 7 | 0.1951 | 0.9808 | -0.9239 | 0.3827 | 0.7071 | -0.7071 |
| 8 | 0 | 1 | -1 | 0 | 1 | -0 |
| 9 | -0.1951 | 0.9808 | -0.9239 | -0.3827 | 0.7071 | 0.7071 |
| 10 | -0.3827 | 0.9239 | -0.7071 | -0.7071 | 0 | 1 |
| 11 | -0.5556 | 0.8315 | -0.3827 | -0.9239 | -0.7071 | 0.7071 |
| 12 | -0.7071 | 0.7071 | -0 | -1 | -1 | 0 |
| 13 | -0.8315 | 0.5556 | 0.3827 | -0.9239 | -0.7071 | -0.7071 |
| 14 | -0.9239 | 0.3827 | 0.7071 | -0.7071 | -0 | -1 |
| 15 | -0.9808 | 0.1951 | 0.9239 | -0.3827 | 0.7071 | -0.7071 |
| 16 | -1 | 0 | 1 | -0 | 1 | -0 |
| 17 | -0.9808 | -0.1951 | 0.9239 | 0.3827 | 0.7071 | 0.7071 |
| 18 | -0.9239 | -0.3827 | 0.7071 | 0.7071 | 0 | 1 |
| 19 | -0.8315 | -0.5556 | 0.3827 | 0.9239 | -0.7071 | 0.7071 |
| 20 | -0.7071 | -0.7071 | 0 | 1 | -1 | 0 |
| 21 | -0.5556 | -0.8315 | -0.3827 | 0.9239 | -0.7071 | -0.7071 |
| 22 | -0.3827 | -0.9239 | -0.7071 | 0.7071 | -0 | -1 |
| 23 | -0.1951 | -0.9808 | -0.9239 | 0.3827 | 0.7071 | -0.7071 |
| 24 | -0 | -1 | -1 | 0 | 1 | -0 |
| 25 | 0.1951 | -0.9808 | -0.9239 | -0.3827 | 0.7071 | 0.7071 |
| 26 | 0.3827 | -0.9239 | -0.7071 | -0.7071 | -0 | 1 |
| 27 | 0.5556 | -0.8315 | -0.3827 | -0.9239 | -0.7071 | 0.7071 |
| 28 | 0.7071 | -0.7071 | -0 | -1 | -1 | 0 |
| 29 | 0.8315 | -0.5556 | 0.3827 | -0.9239 | -0.7071 | -0.7071 |
| 30 | 0.9239 | -0.3827 | 0.7071 | -0.7071 | -0 | -1 |
| 31 | 0.9808 | -0.1951 | 0.9239 | -0.3827 | 0.7071 | -0.7071 |

**Sheet: CT\_Tap**

| Phase B 462 CT is on 500:5 (X2-X5), not 300:5 (X2-X4) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Four independent checks. Each gives the same answer. |   |   |   |   |   |   |
| 1. Balanced load: phase B reads 60 % of phases A and C |   |   |   |   |   |   |
| Record | IAW1 A | IBW1 A | ICW1 A | B / mean(A,C) | Implied B CT ratio x:5 |   |
| Load check 04/16/2026 (METER) | 0.257 | 0.155 | 0.258 | 0.6019 | 498.387 |   |
| Event 10106, 06/23, load before fault | 0.8333 | 0.5012 | 0.8357 | 0.6006 | 499.495 |   |
| Event 10108, 08/07, load at trip | 1.3948 | 0.8385 | 1.3989 | 0.6003 | 499.759 |   |
| 2. Utility measured primary current on line 4617 at the same moment |   |   |   |   |   |   |
| Quantity | Utility, A pri | Relay A sec | At 300:5, A pri | At 500:5, A pri | Matches |   |
| IA 6/23 fault | 306 | 5.0696 | 304.175 | 506.958 | 300:5 |   |
| IB 6/23 fault | 203 | 2.0282 | 121.689 | 202.815 | 500:5 |   |
| IC 6/23 fault | 127 | 2.0822 | 124.929 | 208.215 | 300:5 |   |
| IA 8/7 load, 16:12 | 84 | 1.3948 | 83.6893 | 139.482 | 300:5 |   |
| IB 8/7 load, 16:12 | 84 | 0.8385 | 50.3117 | 83.8529 | 500:5 |   |
| IC 8/7 load, 16:12 | 83 | 1.3989 | 83.9356 | 139.893 | 300:5 |   |
| 3. Residual of the 462 CTs against the T1 neutral CT (they must be equal with no fault inside T1) |   |   |   |   |   |   |
| Record | Sample (end of window) | Neutral CT, A pri | 462 residual, B at 300:5 | 462 residual, B at 500:5 | Error at 300:5 | Error at 500:5 |
| 10105 energize 04/15 | 320 | 29.7048 | 51.3751 | 29.4976 | 0.7295 | -0.007 |
| 10106 ground fault 06/23 | 320 | 623.37 | 545.524 | 624.366 | -0.1249 | 0.0016 |
| 10107 energize 06/24 | 320 | 106.784 | 136.369 | 106.885 | 0.2771 | 0.0009 |
| Same result on 04/15, 06/23 and 06/24: the tap has been wrong since the first energization. |   |   |   |   |   |   |
| 4. DC loop resistance from the panel, 08/10/2026 |   |   |   |   |   |   |
| Item | Value | Unit | Source / note |   |   |   |
| A-N loop | 0.592 | ohm | Panel end 08-10 |   |   |   |
| B-N loop | 0.713 | ohm | Panel end 08-10 |   |   |   |
| C-N loop | 0.595 | ohm | Panel end 08-10 |   |   |   |
| X1-X5 winding, phase B, 25 C | 0.359 | ohm | 462 CT excitation sheet, 120 turns |   |   |   |
| Resistance per turn at 27 C | 0.003 | ohm |   |   |   |   |
| Extra resistance in B | 0.1195 | ohm |   |   |   |   |
| Extra turns in B | 39.6388 | turns |   |   |   |   |
| Turns in circuit = 60 + extra | 99.6388 | turns | X2-X5 is 100 turns (500:5). No other tap pair gives 100. |   |   |   |
| Expected B-N loop once on X2-X4 | 0.5924 | ohm | Keoni: look for this, within 0.02 ohm of A and C |   |   |   |
| Taps (turns): X1-X2 20, X2-X3 10, X3-X4 50, X4-X5 40. X2-X4 = 60 turns, X2-X5 = 100 turns. The 462 cabinet has not been opened since April, so the landing itself is inferred until Keoni sees it. |   |   |   |   |   |   |
| A loose lug would not do this. A CT pushes its current through a small extra resistance; 0.12 ohm cannot lose 40 % of the current, and it would not lose exactly 40 % every time. |   |   |   |   |   |   |

**Sheet: Trip\_0807**

| Trip 2, 08/07/2026 16:12:43 EDT: 7.0 MVA through load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phasors by DFT from the raw record. Change the sample number to look at another point in the record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At trip |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window ends at sample | 259 | 2.083 | ms from trigger |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | CT ratio | Re | Im | A sec | Angle, IAW1 ref | A primary |   |   |   |   |   |   |   |   |   |
| IAW1 | 60 | 0.1464 | -1.3871 | 1.3948 | 0 | 83.6893 |   |   |   |   |   |   |   |   |   |
| IBW1 | 100 | -0.7663 | 0.3404 | 0.8385 | -119.979 | 83.8529 |   |   |   |   |   |   |   |   |   |
| ICW1 | 60 | 1.1316 | 0.8224 | 1.3989 | 119.983 | 83.9356 |   |   |   |   |   |   |   |   |   |
| IAW2 | 400 | 1.0008 | 2.2233 | 2.4381 | 149.74 | 975.246 |   |   |   |   |   |   |   |   |   |
| IBW2 | 400 | 1.4214 | -1.9744 | 2.4328 | 29.7242 | 973.11 |   |   |   |   |   |   |   |   |   |
| ICW2 | 400 | -2.4235 | -0.2446 | 2.4358 | -90.263 | 974.316 |   |   |   |   |   |   |   |   |   |
| IAW3 | 40 | 0.0001 | -0.0005 | 0.0005 | - | 0.0208 |   |   |   |   |   |   |   |   |   |
| Through load, MVA (from 41 CTs at 4.16 kV) | 7.0196 |   | At sample 259 the as-found Element 2 is at the 0.30 pickup. It is a threshold trip, not a fault. |   |   |   |   |   |   |   |   |   |   |   |   |
| Relay element calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As found | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 0 | 1 | 2.09 | 3.47 | 1 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 1 | 0 | 0 | 0.0701 | -0.6637 | 0.5774 | -0.5774 | 0 | -0.07 | 0.6984 | 0.0347 | 0.6846 | 0.3 | 0.1157 | holds |
| 2 | 0 | 1 | 0 | -0.3667 | 0.1629 | 0 | 0.5774 | -0.5774 | 0.6397 | -0.2878 | 0.3003 | 0.5513 | 0.3 | 1.0009 | PICKS UP |
| 3 | 0 | 0 | 1 | 0.5414 | 0.3935 | -0.5774 | 0 | 0.5774 | -0.5697 | -0.4106 | 0.0331 | 0.6858 | 0.3 | 0.1102 | holds |
| Wiring fixed only | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 0 | 1 | 2.09 | 3.47 | 1.6667 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 1 | 0 | 0 | 0.0701 | -0.6637 | 0.5774 | -0.5774 | 0 | -0.07 | 0.6984 | 0.0347 | 0.6846 | 0.3 | 0.1157 | holds |
| 2 | 0 | 1 | 0 | -0.6111 | 0.2715 | 0 | 0.5774 | -0.5774 | 0.6397 | -0.2878 | 0.033 | 0.6851 | 0.3 | 0.1098 | holds |
| 3 | 0 | 0 | 1 | 0.5414 | 0.3935 | -0.5774 | 0 | 0.5774 | -0.5697 | -0.4106 | 0.0331 | 0.6858 | 0.3 | 0.1102 | holds |
| Settings fixed only | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 12 | 1 | 1.99 | 3.47 | 1 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 0.6667 | -0.3333 | -0.3333 | -0.0121 | -0.6595 | 0.5774 | -0.5774 | 0 | -0.07 | 0.6984 | 0.0909 | 0.6808 | 0.3 | 0.3029 | holds |
| 2 | -0.3333 | 0.6667 | -0.3333 | -0.4708 | 0.2086 | 0 | 0.5774 | -0.5774 | 0.6397 | -0.2878 | 0.1866 | 0.6082 | 0.3 | 0.6218 | holds |
| 3 | -0.3333 | -0.3333 | 0.6667 | 0.4829 | 0.4509 | -0.5774 | 0 | 0.5774 | -0.5697 | -0.4106 | 0.0957 | 0.6815 | 0.3 | 0.3189 | holds |
| Both fixed (proposed) | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 12 | 1 | 1.99 | 3.47 | 1.6667 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 0.6667 | -0.3333 | -0.3333 | 0.0734 | -0.6975 | 0.5774 | -0.5774 | 0 | -0.07 | 0.6984 | 0.0036 | 0.7016 | 0.3 | 0.0119 | holds |
| 2 | -0.3333 | 0.6667 | -0.3333 | -0.6419 | 0.2847 | 0 | 0.5774 | -0.5774 | 0.6397 | -0.2878 | 0.0039 | 0.7019 | 0.3 | 0.0129 | holds |
| 3 | -0.3333 | -0.3333 | 0.6667 | 0.5685 | 0.4128 | -0.5774 | 0 | 0.5774 | -0.5697 | -0.4106 | 0.0025 | 0.7024 | 0.3 | 0.0085 | holds |

**Sheet: Trip\_0623**

| Trip 1, 06/23/2026 17:52:31 EDT: ground fault on line 4623 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phasors by DFT from the raw record. Change the sample number to look at another point in the record. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Load before the fault |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window ends at sample | 100 | -84.896 | ms from trigger |   |   |   |   | Load before fault, MVA |   |   | 4.2001 |   |   |   |   |
| Channel | CT ratio | Re | Im | A sec | Angle, IAW1 ref | A primary |   |   |   |   |   |   |   |   |   |
| IAW1 | 60 | 0.7172 | -0.4244 | 0.8333 | 0 | 49.9995 |   |   |   |   |   |   |   |   |   |
| IBW1 | 100 | -0.4367 | -0.2461 | 0.5012 | -119.983 | 50.1217 |   |   |   |   |   |   |   |   |   |
| ICW1 | 60 | 0.0089 | 0.8357 | 0.8357 | 120.005 | 50.1427 |   |   |   |   |   |   |   |   |   |
| IAW2 | 400 | -0.7057 | 1.277 | 1.459 | 149.541 | 583.592 |   |   |   |   |   |   |   |   |   |
| IBW2 | 400 | 1.4551 | -0.027 | 1.4553 | 29.5519 | 582.124 |   |   |   |   |   |   |   |   |   |
| ICW2 | 400 | -0.7526 | -1.2482 | 1.4575 | -90.4717 | 583.019 |   |   |   |   |   |   |   |   |   |
| IAW3 | 40 | 0.0004 | 0 | 0.0004 | - | 0.0158 |   |   |   |   |   |   |   |   |   |
| B. During the fault (tripped) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window ends at sample | 320 | 29.688 | ms from trigger |   |   |   |   | 462 residual, A pri (B at 500:5) |   |   | 624.366 |   |   |   |   |
|   |   |   |   |   |   |   |   | T1 neutral, A pri |   |   | 623.37 |   |   |   |   |
| Channel | CT ratio | Re | Im | A sec | Angle, IAW1 ref | A primary |   | Utility 3I0 on line 4617, A |   |   | 626 |   |   |   |   |
| IAW1 | 60 | -2.9567 | -4.118 | 5.0696 | 0 | 304.175 |   | Current missing inside T1 |   |   | 0.9959 |   |   |   |   |
| IBW1 | 100 | -1.6737 | -1.1455 | 2.0282 | -19.9328 | 202.815 |   |   |   |   |   |   |   |   |   |
| ICW1 | 60 | -1.336 | -1.597 | 2.0822 | -4.2369 | 124.929 |   |   |   |   |   |   |   |   |   |
| IAW2 | 400 | 1.6517 | 2.5464 | 3.0352 | -177.291 | 1214.07 |   |   |   |   |   |   |   |   |   |
| IBW2 | 400 | -0.1839 | -2.2395 | 2.247 | 30.9829 | 898.815 |   |   |   |   |   |   |   |   |   |
| ICW2 | 400 | -1.4666 | -0.3022 | 1.4974 | -42.6776 | 598.955 |   |   |   |   |   |   |   |   |   |
| IAW3 | 40 | -10.604 | -11.4204 | 15.5843 | -7.199 | 623.37 |   |   |   |   |   |   |   |   |   |
| Relay element calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before fault, as found | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 0 | 1 | 2.09 | 3.47 | 1 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 1 | 0 | 0 | 0.3431 | -0.2031 | 0.5774 | -0.5774 | 0 | -0.3595 | 0.217 | 0.0215 | 0.4093 | 0.3 | 0.0716 | holds |
| 2 | 0 | 1 | 0 | -0.2089 | -0.1177 | 0 | 0.5774 | -0.5774 | 0.3673 | 0.2032 | 0.18 | 0.3298 | 0.3 | 0.5999 | holds |
| 3 | 0 | 0 | 1 | 0.0043 | 0.3998 | -0.5774 | 0 | 0.5774 | -0.0078 | -0.4201 | 0.0206 | 0.41 | 0.3 | 0.0687 | holds |
| Fault, as found | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 0 | 1 | 2.09 | 3.47 | 1 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 1 | 0 | 0 | -1.4147 | -1.9704 | 0.5774 | -0.5774 | 0 | 0.3054 | 0.7963 | 1.6152 | 1.6392 | 0.4098 | 3.9414 | PICKS UP |
| 2 | 0 | 1 | 0 | -0.8008 | -0.5481 | 0 | 0.5774 | -0.5774 | 0.2134 | -0.3223 | 1.0501 | 0.6785 | 0.3 | 3.5003 | PICKS UP |
| 3 | 0 | 0 | 1 | -0.6392 | -0.7641 | -0.5774 | 0 | 0.5774 | -0.5188 | -0.474 | 1.6953 | 0.8495 | 0.3 | 5.6509 | PICKS UP |
| Fault, wiring fixed only | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 0 | 1 | 2.09 | 3.47 | 1.6667 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 1 | 0 | 0 | -1.4147 | -1.9704 | 0.5774 | -0.5774 | 0 | 0.3054 | 0.7963 | 1.6152 | 1.6392 | 0.4098 | 3.9414 | PICKS UP |
| 2 | 0 | 1 | 0 | -1.3347 | -0.9135 | 0 | 0.5774 | -0.5774 | 0.2134 | -0.3223 | 1.6687 | 1.002 | 0.3 | 5.5623 | PICKS UP |
| 3 | 0 | 0 | 1 | -0.6392 | -0.7641 | -0.5774 | 0 | 0.5774 | -0.5188 | -0.474 | 1.6953 | 0.8495 | 0.3 | 5.6509 | PICKS UP |
| Fault, settings fixed only | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 12 | 1 | 1.99 | 3.47 | 1 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 0.6667 | -0.3333 | -0.3333 | -0.4864 | -0.9202 | 0.5774 | -0.5774 | 0 | 0.3054 | 0.7963 | 0.2193 | 0.9468 | 0.3 | 0.7311 | holds |
| 2 | -0.3333 | 0.6667 | -0.3333 | 0.1584 | 0.5735 | 0 | 0.5774 | -0.5774 | 0.2134 | -0.3223 | 0.4487 | 0.4908 | 0.3 | 1.4956 | PICKS UP |
| 3 | -0.3333 | -0.3333 | 0.6667 | 0.328 | 0.3467 | -0.5774 | 0 | 0.5774 | -0.5188 | -0.474 | 0.2294 | 0.59 | 0.3 | 0.7645 | holds |
| Fault, both fixed (proposed) | W1CTC | W2CTC | TAP1 | TAP2 | IBW1 x |   |   |   |   |   |   |   |   |   |   |
| Settings / B multiplier | 12 | 1 | 1.99 | 3.47 | 1.6667 |   |   |   |   |   |   |   |   |   |   |
| Element | W1 a | W1 b | W1 c | W1C Re | W1C Im | W2 a | W2 b | W2 c | W2C Re | W2C Im | IOP pu | IRT pu | Pickup pu | IOP / pickup | Result |
| 1 | 0.6667 | -0.3333 | -0.3333 | -0.2995 | -0.7923 | 0.5774 | -0.5774 | 0 | 0.3054 | 0.7963 | 0.0072 | 0.8499 | 0.3 | 0.0238 | holds |
| 2 | -0.3333 | 0.6667 | -0.3333 | -0.2154 | 0.3177 | 0 | 0.5774 | -0.5774 | 0.2134 | -0.3223 | 0.0051 | 0.3852 | 0.3 | 0.0169 | holds |
| 3 | -0.3333 | -0.3333 | 0.6667 | 0.5149 | 0.4746 | -0.5774 | 0 | 0.5774 | -0.5188 | -0.474 | 0.0039 | 0.7015 | 0.3 | 0.0131 | holds |

**Sheet: Inrush\_0624**

| Energizing 06/24/2026: 2nd harmonic with old and proposed settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit breaker 41 open, so winding 2 is zero. One row per sample. Block C is yours: type any winding 1 compensation, TAP1 or limit and read the result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | A. As found |   |   |   |   |   |   |   |   |   |   |   |   |   |
| W1CTC |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TAP1, A |   | 2.09 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IBW1 multiplier |   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PCT2, % |   | 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E1 |   | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E2 |   | 0 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E3 |   | 0 | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Highest fundamental IOP, pu (E1 E2 E3) |   | 2.8249 | 1.7486 | 0.8568 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest 2nd harmonic % while picked up (E1 E2 E3) |   | 16.5516 | 16.3609 | 39.5864 |   |   |   |   |   |   |   |   |   |   |   |
| Time below PCT2 while picked up, ms (E1 E2 E3) |   | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest value of best blocking element, % |   | 39.5864 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with IHBL = Y (each element on its own)? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with IHBL = N (any element blocks all)? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with HRSTR = Y? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest HRSTR restraint / operate |   | 1.3116 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Windows start at the sample where 462 closed. Inrush records run 360 ms after closing. Blocking then held until the current had died away (SER 04/15 and 06/24). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HRSTR restraint = slope line + (2nd + 4th)/0.15, per Calc 26-017 sec. 6. A value of 1.00 is a trip. Cosine-filter check on 06/24, proposed settings: lowest 2nd harmonic 13.9 % (E1), 13.9 % (E2), 34.9 % (E3), best blocker never under 26.9 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | A. As found |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | ms | pu E1 | pu E2 | pu E3 | IOP E1 | IOP E2 | IOP E3 | I2 E1 | I2 E2 | I2 E3 | I4 E1 | I4 E2 | I4 E3 | 2nd % E1 | 2nd % E2 |
| 232 | -16.146 | -0.001 | -0.0014 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 233 | -15.625 | 0.0005 | 0.0005 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 234 | -15.104 | 0 | 0 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 235 | -14.583 | -0.0014 | -0.0005 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 236 | -14.062 | 0.0005 | -0.0019 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 237 | -13.542 | 0.0014 | 0.001 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 238 | -13.021 | 0.0005 | 0.0005 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 239 | -12.5 | -0.001 | -0.0005 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 240 | -11.979 | 0.001 | -0.0019 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 241 | -11.458 | -0.001 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 242 | -10.938 | -0.0005 | 0.0019 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 243 | -10.417 | 0 | 0.0019 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 244 | -9.896 | 0 | 0 | 0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 245 | -9.375 | -0.0014 | -0.0019 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 246 | -8.854 | -0.0005 | 0.0005 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 247 | -8.333 | 0 | 0.0005 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 248 | -7.812 | 0 | 0.001 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 249 | -7.292 | 0.001 | 0 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 250 | -6.771 | -0.0014 | 0 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 251 | -6.25 | -0.0005 | 0 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 252 | -5.729 | -0.001 | 0 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 253 | -5.208 | 0.0014 | 0.0005 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 254 | -4.688 | 0 | 0.0024 | -0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 255 | -4.167 | 0.001 | 0.001 | 0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 256 | -3.646 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 257 | -3.125 | 0.0033 | 0.0005 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 258 | -2.604 | 0.0043 | -0.0005 | 0.0024 |   |   |   |   |   |   |   |   |   |   |   |
| 259 | -2.083 | 0.001 | -0.0033 | 0.0024 |   |   |   |   |   |   |   |   |   |   |   |
| 260 | -1.562 | 0.0072 | -0.0139 | 0.0077 |   |   |   |   |   |   |   |   |   |   |   |
| 261 | -1.042 | 0.0751 | -0.1421 | 0.0775 |   |   |   |   |   |   |   |   |   |   |   |
| 262 | -0.521 | 0.299 | -0.5603 | 0.3033 |   |   |   |   |   |   |   |   |   |   |   |
| 263 | 0 | 0.5813 | -1.1062 | 0.6057 | 0.0425 | 0.0802 | 0.0437 | 0.0408 | 0.0779 | 0.0424 | 0.037 | 0.0701 | 0.038 |   |   |
| 264 | 0.521 | 0.866 | -1.6703 | 0.9349 | 0.0799 | 0.1523 | 0.0841 | 0.0757 | 0.1454 | 0.0803 | 0.0635 | 0.1212 | 0.0668 |   |   |
| 265 | 1.042 | 1.1392 | -2.2139 | 1.2498 | 0.1283 | 0.2466 | 0.1374 | 0.1188 | 0.2294 | 0.1279 | 0.0896 | 0.1724 | 0.0964 |   |   |
| 266 | 1.562 | 1.445 | -2.7182 | 1.4895 | 0.1885 | 0.36 | 0.1995 | 0.1691 | 0.3242 | 0.18 | 0.1111 | 0.2133 | 0.1193 |   | 90.0586 |
| 267 | 2.083 | 2.0522 | -3.2048 | 1.5526 | 0.2725 | 0.4904 | 0.2625 | 0.235 | 0.4244 | 0.2278 | 0.1325 | 0.2371 | 0.1282 |   | 86.532 |
| 268 | 2.604 | 3.0144 | -3.6785 | 1.4311 | 0.3938 | 0.6355 | 0.3181 | 0.3262 | 0.5243 | 0.2637 | 0.1689 | 0.2432 | 0.1199 | 82.8467 | 82.4979 |
| 269 | 3.125 | 4.0258 | -4.0775 | 1.2431 | 0.5535 | 0.7907 | 0.3636 | 0.4428 | 0.617 | 0.2854 | 0.2336 | 0.2389 | 0.0967 | 79.9931 | 78.0366 |

… (691 more rows and more columns in the original file)

**Sheet: Chart**

- Second harmonic at close-in, 06/24 record, proposed compensation
- Elements 1 and 2 dip under the 15 % limit. Element 3 does not. That is why IHBL has to be N.

(1 chart on this sheet)

**Sheet: Inrush\_0415**

| Energizing 04/15/2026: 2nd harmonic with old and proposed settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit breaker 41 open, so winding 2 is zero. One row per sample. Block C is yours: type any winding 1 compensation, TAP1 or limit and read the result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | A. As found |   |   |   |   |   |   |   |   |   |   |   |   |   |
| W1CTC |   | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TAP1, A |   | 2.09 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IBW1 multiplier |   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PCT2, % |   | 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E1 |   | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E2 |   | 0 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Coefficients E3 |   | 0 | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Highest fundamental IOP, pu (E1 E2 E3) |   | 1.1064 | 0.2833 | 0.7884 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest 2nd harmonic % while picked up (E1 E2 E3) |   | 44.6599 | no pickup | 48.0981 |   |   |   |   |   |   |   |   |   |   |   |
| Time below PCT2 while picked up, ms (E1 E2 E3) |   | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest value of best blocking element, % |   | 48.0981 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with IHBL = Y (each element on its own)? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with IHBL = N (any element blocks all)? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trips with HRSTR = Y? |   | holds |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest HRSTR restraint / operate |   | 3.4676 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Windows start at the sample where 462 closed. Inrush records run 360 ms after closing. Blocking then held until the current had died away (SER 04/15 and 06/24). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HRSTR restraint = slope line + (2nd + 4th)/0.15, per Calc 26-017 sec. 6. A value of 1.00 is a trip. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | A. As found |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | ms | pu E1 | pu E2 | pu E3 | IOP E1 | IOP E2 | IOP E3 | I2 E1 | I2 E2 | I2 E3 | I4 E1 | I4 E2 | I4 E3 | 2nd % E1 | 2nd % E2 |
| 232 | -16.146 | 0.001 | -0.0005 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 233 | -15.625 | 0.0005 | -0.0005 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 234 | -15.104 | 0.001 | 0.001 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 235 | -14.583 | 0.001 | 0.0019 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 236 | -14.062 | 0 | -0.0005 | 0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 237 | -13.542 | -0.0005 | -0.001 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 238 | -13.021 | 0.0019 | 0 | 0.0024 |   |   |   |   |   |   |   |   |   |   |   |
| 239 | -12.5 | -0.0014 | 0.0005 | 0.0019 |   |   |   |   |   |   |   |   |   |   |   |
| 240 | -11.979 | -0.0005 | 0.0014 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 241 | -11.458 | 0.0014 | 0.0019 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 242 | -10.938 | 0.0014 | 0 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 243 | -10.417 | 0.0005 | 0.0005 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 244 | -9.896 | 0.0024 | 0 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 245 | -9.375 | 0.0005 | 0.001 | -0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 246 | -8.854 | 0 | 0 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 247 | -8.333 | 0.001 | -0.001 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 248 | -7.812 | 0.0005 | -0.001 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 249 | -7.292 | -0.0005 | -0.001 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 250 | -6.771 | -0.001 | 0.0014 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 251 | -6.25 | -0.0005 | -0.001 | 0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 252 | -5.729 | 0.0005 | 0.0014 | 0.0029 |   |   |   |   |   |   |   |   |   |   |   |
| 253 | -5.208 | 0.0014 | -0.0005 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 254 | -4.688 | -0.0014 | 0 | -0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 255 | -4.167 | 0.0014 | 0 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 256 | -3.646 | -0.0019 | -0.001 | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |
| 257 | -3.125 | 0 | 0.0005 | 0.0019 |   |   |   |   |   |   |   |   |   |   |   |
| 258 | -2.604 | -0.0019 | -0.001 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 259 | -2.083 | -0.001 | -0.001 | 0.0033 |   |   |   |   |   |   |   |   |   |   |   |
| 260 | -1.562 | 0 | -0.001 | 0.0014 |   |   |   |   |   |   |   |   |   |   |   |
| 261 | -1.042 | 0.0005 | -0.0033 | 0.001 |   |   |   |   |   |   |   |   |   |   |   |
| 262 | -0.521 | 0.0124 | -0.0249 | 0.0144 |   |   |   |   |   |   |   |   |   |   |   |
| 263 | 0 | 0.0775 | -0.1421 | 0.077 | 0.0038 | 0.0076 | 0.0043 | 0.0041 | 0.0076 | 0.0039 | 0.0038 | 0.0072 | 0.0037 |   |   |
| 264 | 0.521 | 0.1919 | -0.3541 | 0.1866 | 0.0123 | 0.023 | 0.0124 | 0.0123 | 0.0227 | 0.0119 | 0.0111 | 0.0208 | 0.0109 |   |   |
| 265 | 1.042 | 0.3665 | -0.5397 | 0.2507 | 0.0282 | 0.0464 | 0.0232 | 0.0275 | 0.0448 | 0.0221 | 0.0237 | 0.0385 | 0.0189 |   |   |
| 266 | 1.562 | 0.9 | -0.7024 | 0.1225 | 0.0672 | 0.0764 | 0.0283 | 0.0641 | 0.0719 | 0.0266 | 0.053 | 0.056 | 0.0209 |   |   |
| 267 | 2.083 | 1.6144 | -0.8 | -0.1411 | 0.1368 | 0.11 | 0.023 | 0.1284 | 0.1002 | 0.0234 | 0.1025 | 0.0682 | 0.0234 |   |   |
| 268 | 2.604 | 2.2244 | -0.7895 | -0.4368 | 0.2316 | 0.1419 | 0.017 | 0.2133 | 0.1244 | 0.03 | 0.1604 | 0.0711 | 0.0424 |   |   |
| 269 | 3.125 | 2.6751 | -0.6981 | -0.7206 | 0.3435 | 0.1689 | 0.0416 | 0.3082 | 0.1413 | 0.0599 | 0.2107 | 0.0639 | 0.0705 | 89.7181 |   |

… (691 more rows and more columns in the original file)

**Sheet: Load\_Readings**

| What the relay should read once wiring and settings are right |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Calculated for 4.16 kV on the low side and DETC position 1 (48.30 kV). Change the MVA cells to get readings for any load. |   |   |   |   |   |   |   |
| One unit |   |   |   |   |   |   |   |
| Through MVA at T1 | 4.5 |   |   |   |   |   |   |
| Quantity | A | B | C | A angle | B angle | C angle | A primary |
| Winding 1 (46 kV), A secondary | 0.8965 | 0.8965 | 0.8965 | 0 | -120 | 120 | 53.7904 |
| Winding 2 (4.16 kV), A secondary | 1.5613 | 1.5613 | 1.5613 | 150 | 30 | -90 | 624.538 |
| Winding 3 (H0 neutral), A secondary | 0 | - | - | - | - | - | 0 |
|   | Element 1 | Element 2 | Element 3 | Pickup | Share of pickup |   |   |
| Right, IOP pu | 0.0006 | 0.0006 | 0.0006 | 0.3 | 0.0018 |   |   |
| Right, IRT pu | 0.4502 | 0.4502 | 0.4502 |   |   |   |   |
| New settings but B still on 500:5, IOP pu | 0.0598 | 0.1196 | 0.0598 | 0.3 | 0.3986 |   |   |
| New settings but B still on 500:5, IRT pu | 0.4368 | 0.3902 | 0.4368 |   |   |   |   |
| IBW1 if B is still on 500:5, A sec |   | 0.5379 |   |   |   |   |   |
| Both units |   |   |   |   |   |   |   |
| Through MVA at T1 | 9 |   |   |   |   |   |   |
| Quantity | A | B | C | A angle | B angle | C angle | A primary |
| Winding 1 (46 kV), A secondary | 1.793 | 1.793 | 1.793 | 0 | -120 | 120 | 107.581 |
| Winding 2 (4.16 kV), A secondary | 3.1227 | 3.1227 | 3.1227 | 150 | 30 | -90 | 1249.08 |
| Winding 3 (H0 neutral), A secondary | 0 | - | - | - | - | - | 0 |
|   | Element 1 | Element 2 | Element 3 | Pickup | Share of pickup |   |   |
| Right, IOP pu | 0.0011 | 0.0011 | 0.0011 | 0.3 | 0.0037 |   |   |
| Right, IRT pu | 0.9005 | 0.9005 | 0.9005 |   |   |   |   |
| New settings but B still on 500:5, IOP pu | 0.1196 | 0.2392 | 0.1196 | 0.3 | 0.7972 |   |   |
| New settings but B still on 500:5, IRT pu | 0.8736 | 0.7803 | 0.8736 |   |   |   |   |
| IBW1 if B is still on 500:5, A sec |   | 1.0758 |   |   |   |   |   |
| First check point (or any load you choose) |   |   |   |   |   |   |   |
| Through MVA at T1 | 1.3 |   |   |   |   |   |   |
| Quantity | A | B | C | A angle | B angle | C angle | A primary |
| Winding 1 (46 kV), A secondary | 0.259 | 0.259 | 0.259 | 0 | -120 | 120 | 15.5394 |
| Winding 2 (4.16 kV), A secondary | 0.4511 | 0.4511 | 0.4511 | 150 | 30 | -90 | 180.422 |
| Winding 3 (H0 neutral), A secondary | 0 | - | - | - | - | - | 0 |
|   | Element 1 | Element 2 | Element 3 | Pickup | Share of pickup |   |   |
| Right, IOP pu | 0.0002 | 0.0002 | 0.0002 | 0.3 | 0.0005 |   |   |
| Right, IRT pu | 0.1301 | 0.1301 | 0.1301 |   |   |   |   |
| New settings but B still on 500:5, IOP pu | 0.0173 | 0.0345 | 0.0173 | 0.3 | 0.1152 |   |   |
| New settings but B still on 500:5, IRT pu | 0.1262 | 0.1127 | 0.1262 |   |   |   |   |
| IBW1 if B is still on 500:5, A sec |   | 0.1554 |   |   |   |   |   |
| How to read it |   |   |   |   |   |   |   |
| Angles are referred to IAW1 = 0. Winding 2 is 180 degrees opposite, less the 30 degree lag of T1: A 150, B 30, C -90. Event 10108 measured 149.7, 29.7, -90.3. |   |   |   |   |   |   |   |
| Accept: magnitudes within 3 % of the table after scaling to actual load, angles within 2 degrees, IOP 0.05 or less in every element, W3 and winding 1 residual 0.05 A or less. |   |   |   |   |   |   |   |
| Checks that do not depend on load: IAW1 = IBW1 = ICW1. Winding 2 current / winding 1 current = 1.742. |   |   |   |   |   |   |   |
| Take load from the relay, not the unit meters: MVA = IAW2 secondary x 2.88. Station service (150 kVA) comes off the bus before T1. |   |   |   |   |   |   |   |
| IOP of exactly zero will not show. Event 10108 corrected gives 0.004 at 7.0 MVA. |   |   |   |   |   |   |   |

**Sheet: Margins**

| Will it hold? Margins for closing in and running |   |   |   |   |
|---|---|---|---|---|
| 1. Running load: Element 2 operate current against load |   |   |   |   |
| Load, MVA | As found IOP2 | Proposed IOP2 | Pickup | Note |
| 1.3 | 0.0556 | 0.0002 | 0.3 | Load check 04/16. Looked fine because the load was small. |
| 4.5 | 0.1926 | 0.0006 | 0.3 | One unit, full output |
| 7.0099 | 0.3 | 0.0009 | 0.3 | IOP2 reaches 0.30 as found |
| 9 | 0.3852 | 0.0011 | 0.3 | Both units, full output |
| Load at which the as-found relay trips, MVA | 7.0099 |   |   | Event 10108 tripped at the load on Trip\_0807!B16 |
| Load at which 50N11 alarm picks up as found, MVA | 6.2744 |   |   | False residual from phase B. Explains the alarms of 4/27, 4/28, 5/19, 5/20 and 8/7. |
| Allowance for CT and relay error at 9.0 MVA: (2 x 1 % + 5 %) x IRT | 0.063 |   |   | Calc 26-017 error budget. Added to the proposed IOP this is still about a fifth of pickup. |
| 2. Outside ground fault (repeat of 06/23) |   |   |   |   |
| Case | Element 1 IOP | Element 2 IOP | Element 3 IOP | Result |
| As found | 1.6152 | 1.0501 | 1.6953 | TRIPS |
| Wiring fixed only | 1.6152 | 1.6687 | 1.6953 | TRIPS |
| Settings fixed only | 0.2193 | 0.4487 | 0.2294 | TRIPS |
| Both fixed (proposed) | 0.0072 | 0.0051 | 0.0039 | holds |
| 3I0 through T1 that trips the relay as found, A primary (no-load approximation) | 112.86 |   |   | 06/23 gave 626 A. A fault one fifth as strong is enough, at any load. |
| 3. Outside three-phase fault on the 4.16 kV bus, proposed settings |   |   |   |   |
| Source ohms at 46 kV | 11.1589 |   |   |   |
| T1 ohms, 46 kV base (7.75 %; position 1 is slightly higher) | 16.399 |   |   |   |
| Through current, A at 46 kV | 963.721 |   |   | Utility side only |
| IRT, pu of TAP1 | 8.0714 |   |   |   |
| Pickup on the slope line, pu | 3.2857 |   |   |   |
| False IOP at 10 % CT error, pu | 0.8071 |   |   | holds, margin 4.1 to 1 |
| 462 CT secondary volts at that current on X2-X4 (0.60 ohm loop) | 9.6372 |   |   | Symmetrical. Knee on X1-X5 is about 170 V, so about 85 V on 60 of 120 turns. |
| 4. Closing in: choice of harmonic setting with W1CTC = 12 |   |   |   |   |
| Option | 06/24 result | 04/15 result | Lowest margin | Comment |
| Leave IHBL = Y, PCT2 = 15 | TRIPS | holds | 0.9197 | Would trip on the 06/24 closing. Do not use. |
| IHBL = N, PCT2 = 15  (proposed) | holds | holds | 2.6778 | Best margin (1.8 by the cosine-filter check). Cost: a light internal fault at close-in waits for 51P1 or for the inrush to fade. |
| HRSTR = Y, PCT2 = PCT4 = 15 | holds | holds | 1.1349 | Holds, with little to spare. |
| IHBL = Y, PCT2 lowered to 10 | holds | holds | 1.3795 | Holds on these two records. A harder closing could go lower. |
| As found (IHBL = Y, W1CTC = 0), lowest 2nd harmonic on 06/24, % | 16.3609 |   |   | Limit is 15 %. It held on 06/24 by about one and a half points. |
| W1CTC = 11 with W2CTC = 0, lowest 2nd harmonic on 06/24, % | 11.1225 |   |   | Also removes zero sequence, but worse at close-in. Not chosen. |
| 5. High-set elements, with the new TAP1 |   |   |   |   |
| U87P, pu | 10 |   |   |   |
| Highest inrush IOP seen (proposed settings), pu | 2.968 |   |   | 87U will not trip on inrush like these two |
| Three-phase fault at T1 46 kV terminals, pu | 19.933 |   |   | Forsyth Jct fault level. Tap line impedance not given, so the true value is lower. |
| Source zero-sequence ohms, from the 1,830 A figure | 21.2201 |   |   | Assumes Z2 = Z1 |
| Ground fault at T1 46 kV terminals, I1 = I2 = I0, A | 841.297 |   |   | T1 grounded wye in parallel, taking its Z0 = 7.75 %. Utility source only. |
| IOP with W1CTC = 12, pu | 14.0921 |   |   | Above U87P, so 87U still trips at once with harmonic blocking on |
| 50P11 as found, A primary | 2700 |   |   | Higher than the 2,380 A maximum at Forsyth Jct. It can never operate on utility current. |
| 50P11 suggested, A secondary | 24 |   |   | For Amber to confirm against generator contribution |
| in primary A | 1440 |   |   |   |
| margin over 4.16 kV fault current | 1.4942 |   |   | Must not see through T1 |
| margin under the 1,830 A ground fault | 1.2708 |   |   |   |

**Sheet: Settings**

| Changes: old value, new value, reason |   |   |   |   |
|---|---|---|---|---|
| Item | Old | New | Reason | Needed before energizing? |
| 462 CT, phase B (wiring) | X2-X5, 500:5 (inferred) | X2-X4, 300:5 | Match A, C, the drawing and CTR1 = 60. Cause of the 8/7 trip. | Yes |
| W1CTC | 0 | 12 | Remove zero sequence from the grounded-wye winding. Cause of the 6/23 trip. | Yes |
| IHBL | Y | N | With W1CTC = 12 the 2nd harmonic in Elements 1 and 2 falls under 15 % at close-in. Element 3 stays high and must be allowed to block all three. | Yes |
| VWDG1 | 46.00 | 48.30 | DETC was moved to position 1 in April. Calc used position 3. | Yes |
| TAP1 (relay computes it) | 2.09 | 1.99 | Follows VWDG1. Read it back. | Yes |
| Relay clock | EST, about 2 s fast | EDT, set to GPS time | Records must line up with the utility. | Yes |
| 50P11P | 45.00 | 24.00 | Set above any available fault current, so it cannot operate. Amber to confirm the value. | No, Amber to decide |
| Unchanged |   |   | W2CTC 1, TAP2 3.47, O87P 0.30, SLP1 25, SLP2 50, IRS1 3.0, U87P 10.0, PCT2 15, PCT4 15, PCT5 35, HRSTR N, DCRB N, CTR1/2/3, 51P1, 51P2, 50N11, TR1 |   |

… (7 more sheets in the original file: T1\_Tests, DGA, Timeline, EVT10105\_0415, EVT10106\_0623, EVT10107\_0624, EVT10108\_0807)

## Brushy\_Shoals\_T1\_Trip\_Report.docx

[Open the file](output/Brushy_Shoals_T1_Trip_Report.docx) · Word document, 160 KB

**Brushy Shoals T1: why it tripped and how to put it back**

To: Rebecca Dean. For action: Keoni Novak, Amber Crabtree. Copy: Keith Lynch, Reggie Rogers. August 13, 2026

#### 1. Answers

- **Both trips were false.** T1 did not have a fault either time. Two mistakes made in the April outage caused them: one current transformer (CT) on new breaker 462 is wired to the wrong tap, and one relay setting is wrong for this transformer.

- **8/7 was the wiring.** The phase B CT sends the relay only 60 % of the true current. The error grows with load and reached the trip level at 7.0 MVA, as Unit 2 was being loaded.

- **6/23 was the setting.** A ground fault on another utility line drew current through T1. The relay should ignore that current and was not set to.

- **T1 is fit to energize, with one test first.** Nothing in the data shows damage. The high exciting current comes from the order the tests were done in. Demagnetize the core and repeat that test before closing.

- **Keith’s plan to close in as is and run one unit: no.** On 6/23 only one unit was on, at 4.2 MVA, and it tripped. The next ground fault nearby would do it again.

- **The relay is not junk.** It did exactly what its wiring and settings told it to do.

- **The fix is small.** Move one wire, change three settings, repeat one test. I estimate about one working day at the plant. Both units can then run. There is no need to wait for October.

**Decision needed from Rebecca:** release the work in section 6, with both units to return once each hold point passes. Amber needs to approve the settings in section 5 first, because they revise her calculation.

#### 2. What caused each trip, and how we know

The relay compares current going into T1 with current coming out. The difference is “operate” (IOP), in per unit. It trips above 0.30, or above the slope line when current is high. It has three elements, 1 to 3. I re-ran both trip records through the settings. The as-found run picks up the same elements the relay did, at the same moment.

##### Trip 2, Friday 8/7, 4:12 pm: phase B CT on the 500:5 tap (X2-X5), not 300:5 (X2-X4)

- **Ratio.** Phase B read 0.60 of A and C in the 4/16 load check, before the 6/23 fault and at the 8/7 trip. 300/500 is 0.60.

- **Utility.** At 16:12 Kyle’s SCADA had 84, 84 and 83 A. The relay’s phase B gives 50 A at 300:5 and 84 A at 500:5. His phase B for 6/23 (203 A) also fits only 500:5.

- **Resistance.** Keoni’s B loop is 0.12 ohm high (0.713 against 0.592 and 0.595). That is 40 extra turns of CT winding, which is exactly X4 to X5. It is not a loose lug. A bad joint that small cannot take 40 % of a CT’s current.

- **When.** The CTs passed their ratio test on 4/9. The leads were re-landed on 4/13 and not tested again. The error is in all four records.

Nobody has opened the 462 cabinet since, so Keoni must see the landing before he moves it. The 4/16 check passed because load was only 1.3 MVA. The residual alarm (50N11, SCADA point 31) came on for hours on 4/27, 4/28, 5/19 and 5/20, and nine minutes before the 8/7 trip. It was showing this error.

##### Trip 1, Tuesday 6/23, 5:52 pm: ground-fault current not filtered out (W1CTC = 0)

- Kyle’s line 4623 had a phase A ground fault at 17:52:31. The relay clock is on standard time and slightly fast. Corrected, it picked up at the same moment.

- T1’s grounded 46 kV winding feeds any nearby ground fault. That current (zero sequence) flows on the 46 kV side only. With W1CTC = 0 the relay counts it as a fault inside T1. The old relays had delta-connected CTs, which blocked it. That is why this never happened in 20 years.

- What went in came out. The 462 CTs, with B at 500:5, gave 624 A, the T1 neutral CT 623 A, and the utility 626 A. No current was lost inside T1.

The wrong tap would also have tripped T1 that day. **Both fixes are needed:**

| **Highest IOP (trip level 0.30)**      | **As found**  | **Wiring fixed only** | **Settings fixed only** | **Both fixed** |
|----------------------------------------|---------------|-----------------------|-------------------------|----------------|
| 6/23 ground fault, one unit at 4.2 MVA | 1.70 **TRIP** | 1.70 **TRIP**         | 0.45 **TRIP**           | 0.01 holds     |
| 8/7 load, 7.0 MVA                      | 0.30 **TRIP** | 0.03 holds            | 0.19 holds              | 0.004 holds    |

#### 3. Is T1 fit to energize?

Yes, once the exciting-current test is repeated and passes, and the fixes in section 5 are in. Each worrying result has an ordinary cause:

| **Test**                            | **Result**                                             | **What it means**                                                                                                                                                                                                                         |
|-------------------------------------|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Exciting current, 8/10              | H1 up 42 %, H2 and H3 up 14 %. Watts up only 3 to 4 %. | Magnetized core. The DC resistance test finished at 12:45 and this test ran at 13:15. In 2019 and April it ran before the DC test. Shorted turns would drive the watts up too.                                                            |
| Turns ratio                         | Worst error 0.12 % (limit 0.5 %)                       | No shorted turns.                                                                                                                                                                                                                         |
| Winding resistance, at 20 °C        | Within 0.4 % of April, all six                         | No bad joints or open strands.                                                                                                                                                                                                            |
| Power factor, bushings, core ground | Same as April. Core 1.4 G ohm.                         | Insulation sound.                                                                                                                                                                                                                         |
| Oil gases, 8/10                     | Combustibles 97 ppm. They were 480 ppm in April 2025.  | The oil was degassed in April. Gas left in the paper is coming back, each one now at 18 to 29 % of its old level. No acetylene after either trip. The lab’s alert is a percentage on a near-zero start. Follow-up samples are in step 12. |

#### 4. Keith’s one-unit plan

**No, not as is.** In fairness to Keith, steady load on one unit would hold: 0.19 at 4.5 MVA against 0.30. The plan fails for other reasons:

- **Any nearby ground fault trips it again,** at any load. About 113 A through the T1 neutral circuit is enough. 6/23 gave 626 A.

- **Closing in is a gamble.** Magnetizing inrush must show at least 15 % second harmonic or the relay trips. On 6/24 the lowest reading was 16.4 %.

- **It saves nothing.** The repair needs the bank dead, and it is dead now. Waiting leaves one unit idle until October while water spills.

One unit first is the right way to come back after the repair. It is steps 9 and 10 in section 6.

#### 5. What to change

| **Item**                                         | **Old**                               | **New**           | **Reason**                                                                                                                                                                |
|--------------------------------------------------|---------------------------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 462 CT, phase B tap                              | X2-X5, 500:5 (to be confirmed by eye) | X2-X4, 300:5      | Matches A, C, the drawing and CTR1 = 60.                                                                                                                                  |
| W1CTC                                            | 0                                     | 12                | Removes zero sequence from the grounded 46 kV winding with no angle shift. W2CTC stays 1.                                                                                 |
| IHBL                                             | Y                                     | N                 | **Must go with W1CTC.** See below.                                                                                                                                        |
| VWDG1                                            | 46.00                                 | 48.30             | The T1 tap was moved to position 1 in April. The calc used position 3. Small effect: 0.03 at 7 MVA.                                                                       |
| TAP1 (relay works it out)                        | 2.09                                  | 1.99              | Follows VWDG1. Read it back.                                                                                                                                              |
| Relay clock                                      | Standard, 2 s fast                    | EDT, GPS time     | So records line up with the utility.                                                                                                                                      |
| 50P11P (Amber to decide; not needed to close in) | 45.00 A                               | 24.00 A suggested | 45 A is 2,700 A primary. The most the utility has at Forsyth Jct is 2,380 A, so it can never operate. 24 A is 1.5 times a 4.16 kV fault and 0.79 of a 46 kV ground fault. |

All other settings stay, including O87P 0.30, SLP1 25, SLP2 50, IRS1 3.0, U87P 10.0, PCT2 15, HRSTR N and TAP2 3.47.

**Why IHBL has to change.** The new W1CTC mixes the three phases, and that dilutes the second harmonic. Replayed on the 6/24 closing, Elements 1 and 2 drop to 13.8 % and 13.9 %. With IHBL = Y the relay would have tripped. Element 3 never falls below 40 %, and IHBL = N lets it hold back all three (right-hand chart).

(picture)

##### Will it hold?

| **Condition, all changes made**          | **Result**                                    | **Limit**            | **Margin**   |
|------------------------------------------|-----------------------------------------------|----------------------|--------------|
| Closing in, 6/24 record (the harder one) | Best blocking element never under 40 %        | Must stay above 15 % | 2.7 to 1     |
| Closing in, 4/15 record                  | Best blocking element never under 55 %        | Must stay above 15 % | 3.7 to 1     |
| Unblocked high-set (87U) at close-in     | 2.97 pu highest                               | Trips at 10          | 3.4 to 1     |
| Running, 4.5 and 9.0 MVA                 | IOP 0.001. Allow 0.06 for CT and relay error. | Trips at 0.30        | About 5 to 1 |
| Ground fault like 6/23                   | IOP 0.007                                     | Trips at 0.30        | Over 40 to 1 |
| Fault on the 4.16 kV bus, 10 % CT error  | IOP 0.8                                       | Trips at 3.3         | 4 to 1       |

**For Amber.** The relay’s own filter is not in the file. With a cosine filter the 6/24 figure is 27 %, not 40 %, and it still holds (1.8 to 1). HRSTR = Y also holds, by only 1.13 to 1. W1CTC 11 with W2CTC 0 is worse at close-in (11.1 %). The cost of IHBL = N is that a light internal fault at close-in waits for 51P1 or for the inrush to fade. 87U still trips at once for a solid fault at the 46 kV terminals, about 14 pu for a ground fault before tap-line impedance. Also, 51P1 on phase B has been sitting at 400 A primary, not 240 A. The tap fix puts it back.

#### 6. Order of work for Keoni

Start point: 462 and 41 open and tagged, bank dead. Amber’s approved settings in hand. **Do not pass a hold point that fails.** Stop and call.

| **Step** | **Work**                                                                                                                                                                       | **Hold point: go on only if**                                                                                                                                 |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | Confirm 461, 462 and 41 open and T1 grounded for work. Open the 462 cabinet. Photograph the CT block and write down the taps on all three poles.                               | B is on X2-X5, A and C on X2-X4. **If B is already on X2-X4, stop.**                                                                                          |
| 2        | On phase B, move the lead on X5 to X4. Leave X2 alone. X1, X3 and X5 stay open, shorting screws out. Check lug torque and polarity.                                            | All three poles X2-X4, same polarity. Photo taken.                                                                                                            |
| 3        | Repeat the loop resistance from the panel. Then, with B open at the test switch, put up to 100 V ac on B X1-X5 and read X2-X4.                                                 | B-N is about 0.59 ohm, within 0.02 of A and C. X2-X4 reads half the applied volts.                                                                            |
| 4        | **Put back what 8/10 left open:** the W1 and W2 grounds at the panel (one each) and the relay side of the test switches.                                                       | One ground per circuit. No CT circuit open.                                                                                                                   |
| 5        | Open the trip output. Save the old settings, enter the new ones, set the clock. If a test set is on hand, inject.                                                              | Readback matches section 5, TAP1 = 1.99. 2 A in phase in all three W1 inputs: IOP about 0. IAW1 alone: Element 1 picks up near 0.90 A.                        |
| 6        | Restore the trip output. With 461 open and units off, prove it: relay to 86T to 462, 41, 41G1 and 41G2. Reset 86T.                                                             | All four trip.                                                                                                                                                |
| 7        | Demagnetize T1 (the resistance set’s demag cycle, or reversing DC stepped down to zero). Repeat exciting current at 10 kV, tap position 1, same hookup. No DC test after this. | H1 and H3 within 10 % of 22.3 and 22.0 mA. H2 lowest, near 15.2 mA. Watts within 5 % of April. If not, demagnetize once more. **Still off: do not energize.** |
| 8        | Clear grounds and tags. Get a switching slot from the Ocmulgee desk. Close 461, then 462, with 41 open. Pull the event. Soak one hour.                                         | No trip. 50N11 drops out in seconds (3 to 5 s before). Normal sound. **If it trips, do not reclose.** Pull the event and call.                                |
| 9        | Close 41. Bring Unit 1 to about 1.3 MVA (IAW2 = 0.45 A).                                                                                                                       | IBW1 equals IAW1 and ICW1, about 0.26 A. (0.16 A means B is still wrong.)                                                                                     |
| 10       | Unit 1 to 4.5 MVA. Read everything.                                                                                                                                            | Matches section 7.                                                                                                                                            |
| 11       | Add Unit 2 in steps: 6, 7, 8, then 9.0 MVA. Read at each. 7.0 is where it tripped on 8/7.                                                                                      | IOP 0.05 or less in all elements. 50N11 stays off. Matches section 7 at 9.0.                                                                                  |
| 12       | Oil sample one to three days after both units are on, and again at 30 days.                                                                                                    | Call if acetylene shows at 1 ppm or more, or hydrogen climbs faster than the other gases.                                                                     |

From now on a standing 50N11 alarm under load means stop loading and call. **For October:** time sync (IRIG) for the relay, ground-fault protection using the H0 CT (E32I is off), and Amber’s calc and DWG BS-E-201 brought up to date.

#### 7. What Keoni should read when it is right

4.16 kV on the low side, T1 tap position 1. Secondary amperes, angles from IAW1 = 0°. Primary amperes in brackets.

[TABLE]

Accept currents within 3 % and angles within 2°. At another load, scale by MVA. Whatever the load, the three winding 1 currents must match, and winding 2 divided by winding 1 must be 1.74. Take load from the relay, not the unit meters, because station service comes off ahead of T1: MVA = IAW2 × 2.88.

**What is not certain.** The B landing is worked out from measurements, not seen. Only two closings are on record, and a harder one is possible. The relay logic comes from Amber’s calc. The workbook has every number above, with live formulas and the raw records.
