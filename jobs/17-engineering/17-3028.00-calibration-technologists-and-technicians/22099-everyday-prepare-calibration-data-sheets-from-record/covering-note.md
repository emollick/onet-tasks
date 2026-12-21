The calibration data sheets are done: the CF-07X index is the first tab, with the twelve tag sheets behind it. As-found, as-left, standards, remarks and signature blocks are blank. I converted the workbook to PDF, and the index and every sheet each print on one letter page.

**Ranges worked out from the drawing dimensions, for your check**

| Tag | 4 mA | 20 mA | Basis |
|---|---|---|---|
| LT-201 | -23.06 inWC | -5.36 inWC | 26 in wet leg on the low side; the 4'-0" below the lower tap cancels |
| PT-203 | 6.24 psig | 206.24 psig | 14'-6" condensate leg adds 6.24 psi |
| LT-301 | -28.25 inWC | +208.03 inWC | Transmitter is 3'-0" above nozzle N4, so the fill leg subtracts |
| LT-302 | -106.59 inWC | -18.75 inWC | 10 ft of fill between seals; nitrogen cancels |

**Decision needed before Thursday afternoon**
- **Should PT-207 be Class A?** L-207 marks it Class B, so the sheet carries B and ± 0.16 mA. But it trips the burner through CR-207, and CP-07 puts boiler safety transmitters in Class A. As Class B it is not on Tamika's review list, so I suggest she look at it. If it goes to A, the tolerance becomes ± 0.5 % (± 0.08 mA) and the mA limits tighten to match.

**For the outage sign-off**
- **LT-201, PT-207 and PSHH-206** each trip the Boiler 2 burner. There is no bypass. The L-201 notes mention only LIC-201 going to manual; the trip is on E-601.
- **LV-201** goes full open when its loop is opened.
- **P-301 and P-302** still run in HAND with LT-301 or LT-302 out, with no low level protection. TSL-305 stops P-301 in both HAND and AUTO.
- **SV-303** is not interlocked with P-301. It can stay open on a batch call with the pump stopped.

**For the calibration week**
- Every transmitter except TT-303 needs re-ranging from its as-shipped range. TT-204 shipped at 50 to 250 °F; L-204 Rev 2 is 100 to 300 °F. TSL-305 shipped not set.
- FT-205 takes square root in the transmitter. FT-202 stays linear, with the root taken in PLC-2.
- LT-301 and LT-302 inputs are at the transmitter. If you pump at the seals in place, add 33.62 or 112.08 inWC to each input. I put this on both sheets.

**My choices on the forms**
- I entered a revision with each P&ID number, per CP-07 2.2, though PT-103 shows none.
- FT-202, PT-203, TT-204 and FT-205 list E-601 only because it shows horn AH-2. E-601 does not say whether a bad fat-system signal also sounds AH-2, so the fat sheets don't mention it.
- On the index I made the filled rows slightly taller so two-line entries print. The rest of the form layout is unchanged.

The workbook is at `/work/output/26-118_Cal_Data_Sheets.xlsx`.
