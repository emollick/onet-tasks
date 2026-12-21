# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SVTE\_26-014-L1\_Determination\_Letter.docx

[Open the file](output/SVTE_26-014-L1_Determination_Letter.docx) · Word document, 40 KB

**Sauquoit Valley Test Engineering, P.C.**

Independent Test Engineer under Exhibit F \| Utica, New York

27 February 2026 Reference: SVTE 26-014-L1

[TABLE]

**Agreement DHC-2024-11, Exhibit F: determination on the Performance Test of 28 January 2026, plant CSP‑440P, S/N 0117**

Dear Ms. Henry and Mr. Hussain:

The plant met one of its five guarantees and missed three. The fifth, efficiency at 75% load, could not be determined, because some of the fuel gas went round the meter; that Run must be repeated by 14 March 2026. **Corriden now owes the Creamery \$55,527 in liquidated damages, payable by 29 March 2026.** No result so far gives the Creamery a right to reject the plant. We cannot confirm Corriden’s summary of 10 February 2026, which reports all five guarantees as met.

##### 1. Finding on each guarantee

| **Guarantee**                   | **Guaranteed** | **Minimum**  | **Corrected result** | **With uncertainty added** | **Finding** | **Damages**  |
|---------------------------------|----------------|--------------|----------------------|----------------------------|-------------|--------------|
| Net Electrical Output, 100%     | 440.0 kW       | 418.0 kW     | 428.8 ± 1.9 kW       | 430.7 kW                   | Not met     | \$31,898     |
| Net Electrical Efficiency, 100% | 41.00%         | 38.95%       | 40.74 ± 0.48%        | 41.22%                     | Met         | None         |
| Net Electrical Efficiency, 75%  | 41.00%         | 38.95%       | No result            | –                          | Repeat Run  | –            |
| Net Electrical Efficiency, 50%  | 38.00%         | 36.10%       | 37.05 ± 0.46%        | 37.51%                     | Not met     | \$20,792     |
| Recovered Heat, 100%            | 1,580 kBtu/h   | 1,422 kBtu/h | 1,505 ± 33 kBtu/h    | 1,538 kBtu/h               | Not met     | \$2,837      |
| **Payable now**                 |                |              |                      |                            |             | **\$55,527** |

Net Electrical Efficiency is the share of the energy in the gas that reaches the Creamery’s 13.2 kV system as electricity. No measurement is exact, so each result carries an uncertainty, stated at 95% confidence. A guarantee is met if the result plus its uncertainty reaches the guaranteed value (F‑5.2). So efficiency at 100% load is met: 40.74% plus 0.48 is 41.22%, above 41.00%. Where a guarantee is missed, damages run on the whole shortfall, with no credit for uncertainty (F‑6.1): 11.19 kW at \$2,850 per kW, 0.945 percentage point at \$2,200 per 0.1 point, and 74.7 kBtu/h at \$38 per kBtu/h. The amounts are computed from unrounded results.

##### 2. Why the 75% Run gives no result

At 12:36, before this Run, the gas was put through bypass valve V‑7 while Corriden’s technician changed a strainer. V‑7 was not re-seated and sealed until 15:52, after the Run had ended. When it was, the metered gas rate rose from 1,910 to 2,143 cubic feet per hour while power stayed the same. Carbon measured in the exhaust separately shows the same gap: about 11% of the gas was not metered. The fuel reading cannot be relied on, so the Run is not valid and counts neither for nor against either Party (F‑3.3). Corriden’s 46.9% rests on that reading. At 100% and 50% load V‑7 was sealed, and the exhaust supports the meter.

##### 3. Corriden’s 100% load efficiency and ours

Corriden’s arithmetic is correct: we obtain its 41.2% from the same readings by its method. The difference lies in seven choices of method, changed here one at a time in the order shown. Two of them, items 4 and 5, raise Corriden’s figure.

| **Cause**                                                      | **Corriden used**                        | **We used**                                                    | **Effect, points** |
|----------------------------------------------------------------|------------------------------------------|----------------------------------------------------------------|--------------------|
| **Corriden’s result**                                          |                                          |                                                                | **41.21%**         |
| 1\. Power instrument                                           | 450.5 kW, plant controller, uncalibrated | 447.2 kW, calibrated analyzer PQ‑1                             | −0.30              |
| 2\. Point of Delivery (F‑1.2)                                  | Power at 480 V                           | Power at 13.2 kV, after 5.0 kW lost in transformer T‑FC        | −0.46              |
| 3\. Plant equipment supplied from the creamery’s panel (F‑1.3) | Not deducted                             | 12.2 kW deducted: cooling fans, loop pump, water skid, heaters | −1.12              |
| 4\. Gas temperature                                            | Meter reading corrected to 60 °F         | No correction: meter GM‑1 already corrects to 60 °F            | +1.75              |
| 5\. Barometric pressure                                        | 30.29 in. Hg, a sea-level figure         | 29.78 in. Hg at the site, 472 ft                               | +0.52              |
| 6\. Heating value of the gas (F‑1.4)                           | 912.4 Btu/scf, water-saturated           | 928.2 Btu/scf, dry, as tested                                  | −0.71              |
| 7\. Reference Conditions (F‑4.1)                               | Not applied                              | Factor 0.9961 at 17.4 °F air inlet                             | −0.16              |
| **Our result (total change −0.47)**                            |                                          |                                                                | **40.74%**         |

Effects are rounded one by one, so they add to within 0.01 of the total. Items 1, 2, 3 and 7 (output factor 0.9972) also take net output from 450.5 kW to 428.8 kW, and all seven take 50% efficiency from 38.1% to 37.05%. For Recovered Heat, Corriden used the heat meter’s display, 1,607 kBtu/h. The meter was set for water, but the loop holds 40% propylene glycol, which carries less heat. With typical properties for that mixture the result is 1,505 kBtu/h.

##### 4. What happens next

1.  **Payment.** Corriden pays the Creamery \$55,527 by Sunday 29 March 2026 (F‑7.2). The cap of \$236,800 is not reached.

2.  **Repeat Run.** Corriden repeats the 75% Run, of at least 120 minutes, by Saturday 14 March 2026, at its own cost: the failure came from its strainer work and its bypass valve (F‑3.3). Please agree a date with us by 4 March. V‑7 must be sealed in our presence first, and the gas train left alone until the Run ends.

3.  **Stack ageing.** The plant will probably have passed 2,000 load hours by then. We treat the repeat as part of the test of 28 January, held at under 1,500 hours, and will make no ageing adjustment (F‑2.3). A Party that disagrees should write to us before the Run.

4.  **Second determination.** We will then issue our finding at 75%. Any damages for it would be additional, within the cap.

5.  **Retainage.** The Creamery keeps the \$148,000 until the 75% guarantee is determined and all damages are paid. Only then does Performance Acceptance occur (F‑9.1).

The enclosed workbook takes every figure back to the raw readings. We owe the same duty to each of you, and either may send us questions, copied to the other.

Yours sincerely,

**Margaret Martin**

Principal, Sauquoit Valley Test Engineering, P.C.

Enclosure: SVTE_26-014_Performance_Calculation.xlsx

## SVTE\_26-014\_Performance\_Calculation.xlsx

[Open the file](output/SVTE_26-014_Performance_Calculation.xlsx) · Excel workbook, 200 KB

**Sheet: Determination**

| Determination of guarantees, Job 26-014 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sauquoit Valley Test Engineering, P.C.   Performance Test of 28 January 2026, CSP-440P S/N 0117, Deerfield Hills Creamery   Reference SVTE 26-014-L1   Agreement DHC-2024-11 |   |   |   |   |   |   |   |   |   |   |   |
| Guarantee | Load | Guaranteed value | Minimum value | Corrected result | Uncertainty (95%) ± | Result plus uncertainty | Finding | Right to reject (F-5.3)? | Shortfall, guaranteed less result | LD rate per unit, \$ | Liquidated damages, \$ |
| Net Electrical Output, kW | 100% | 440 | 418 | 428.808 | 1.876 | 430.684 | Not met | No | 11.1923 | 2850 | 31898 |
| Net Electrical Efficiency, % | 100% | 41 | 38.95 | 40.7414 | 0.4775 | 41.2189 | Met | No | 0 | 95000 | 0 |
| Net Electrical Efficiency, % | 75% | 41 | 38.95 | No result | - | - | No result, repeat Run | - | - | 40000 | - |
| Net Electrical Efficiency, % | 50% | 38 | 36.1 | 37.0549 | 0.4596 | 37.5145 | Not met | No | 0.9451 | 22000 | 20792 |
| Recovered Heat, kBtu/h | 100% | 1580 | 1422 | 1505.35 | 33.0206 | 1538.37 | Not met | No | 74.6529 | 38 | 2837 |
| Total liquidated damages |   |   |   |   |   |   |   |   |   |   | 55527 |
| Cap (F-6.3) |   |   |   |   |   |   |   |   |   |   | 236800 |
| Payable now by Corriden to the Creamery |   |   |   |   |   |   |   |   |   |   | 55527 |
| Room left under the cap for the 75% guarantee |   |   |   |   |   |   |   |   |   |   | 181273 |
| Result unrounded, amount to the nearest dollar (F-6.1). Efficiency rates are per 0.1 point in Table F-4 and shown here per 1 point. |   |   |   |   |   |   |   |   |   |   |   |
| Dates |   |   |   |   |   |   |   |   |   |   |   |
| Performance Test |   | 2026-01-28 | Field log |   |   |   |   |   |   |   |   |
| Determination due |   | 2026-02-27 | F-7.1, 30 days from the test |   |   |   |   |   |   |   |   |
| Determination issued |   | 2026-02-27 | Letter SVTE 26-014-L1 |   |   |   |   |   |   |   |   |
| Payment due |   | 2026-03-29 | F-7.2, 30 days from the determination. A Sunday |   |   |   |   |   |   |   |   |
| Repeat 75% Run to be held by |   | 2026-03-14 | F-3.3, 45 days from the test. A Saturday. At Corriden's cost |   |   |   |   |   |   |   |   |
| What this means |   |   |   |   |   |   |   |   |   |   |   |
| A guarantee is met when the corrected result plus its uncertainty reaches the guaranteed value (F-5.2). Where it is not met, damages run on the whole difference, without credit for uncertainty (F-6.1). |   |   |   |   |   |   |   |   |   |   |   |
| The 75% Run gives no result for or against either Party (F-3.3): part of the gas went round the meter. See RunB\_Validity. |   |   |   |   |   |   |   |   |   |   |   |
| No result plus uncertainty is below its minimum value, so there is no right to reject on these four guarantees. |   |   |   |   |   |   |   |   |   |   |   |
| Performance Acceptance has not occurred. The \$148,000 retainage stays in place until the 75% guarantee is determined and all damages are paid (F-9.1). |   |   |   |   |   |   |   |   |   |   |   |
| Where to look |   |   |   |   |   |   |   |   |   |   |   |
| Basis: decisions and assumptions.   Inputs: every typed figure with its source.   HeatingValue, Stability, Runs, Uncertainty: the calculation.   RunB\_Validity: the bypass. |   |   |   |   |   |   |   |   |   |   |   |
| Corriden: reproduction of CSP-FP-0117-02 and the step-by-step difference.   Checks: cross-checks.   Raw\_GM1, Raw\_PQ1, Raw\_Plant, Raw\_HM1: the four logger files as downloaded. |   |   |   |   |   |   |   |   |   |   |   |
| Colors: blue = typed input; black = formula; yellow = result carried forward. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Basis**

| Engineering decisions and their basis |   |   |   |   |
|---|---|---|---|---|
| Every point where Exhibit F or the records left a choice, what was decided, and what it is worth. Live figures come from the calculation sheets. |   |   |   |   |
| No. | Subject | Decision | Basis | Worth |
| 1 | Clocks | All readings put on EST. PQ-1 less 5 h, HM-1 less 4 min, GM-1 logger and controller as stamped. Stamps mark the start of the minute. | File headers; log 08:40. The 10:05 voltage dip falls on the same minute in PQ-1, HM-1 and the controller after the shift. | Unshifted, PQ-1 would be read five hours out |
| 2 | Run A test period | 10:20 to 12:30, 130 minutes. 09:30 to 10:20 is left out. | F-3.2. Power fell to about 390 kW from 10:05 to 10:19 after a utility voltage dip. Corriden uses the same period. | Largest power departure: 12.2% for the full Run, 0.4% for the period used |
| 3 | Power instrument | PQ-1 with calibrated CTs. The controller value KW\_NET is not used. | E-101 marks KW\_NET as uncalibrated, ±1.5%. PQ-1 and CTs combine to ±0.36%. | -0.30 point, -3.3 kW at 100% |
| 4 | Point of Delivery | T-FC losses are deducted, calculated from the factory test report at the measured kVA. Cable loss is not corrected. | F-1.2 and E-101. PQ-1 is on the 480 V side. The load loss is quoted at 75 °C; ±10% is carried. E-101 note 3 puts cable loss under 0.1%; carried as uncertainty. | -0.46 point, -5.0 kW at 100% |
| 5 | Equipment on FCP-2 | Circuits 1 to 21 deducted. Our trailer, the yard lights and the CIP pump are not. | F-1.1 names CM-1, P-301, WT-1, enclosure heaters and heat tracing. F-1.3 covers power "from whatever source". Heaters stay in: F-4.1 says the factors already allow for freeze protection. | -1.12 point, -12.2 kW at 100% |
| 6 | GM-1 temperature | No temperature correction. Pressure correction only. | Badge photo and M-201: 5M175 TC, base temp 60 °F. The logger index was set to the same dial. TE-1 is used only to reproduce Corriden's figure. | +1.75 point at 100% |
| 7 | Barometer | KRME altimeter settings reduced to station pressure at 472 ft, averaged over the observations inside each Run. | An altimeter setting is a sea-level value. The reduced value agrees with the stack absolute pressure measured by our emissions group within 0.02 in. Hg. Meter taken at grade. | +0.52 point at 100% |
| 8 | Heating value | LHV calculated by D3588 from each cylinder, dry, at 14.73 psia and 60 °F. | F-1.4: gas "as delivered". The laboratory found about 3 lb water per MMscf, under 1% of saturation. Our gross value matches the laboratory within 0.1 Btu/scf. | -0.71 point at 100% |
| 9 | Compressibility at the meter | Not corrected; ±0.1% carried as uncertainty. | At 5 psig and 38 °F the gas is about 0.09% denser than a perfect-gas pressure correction shows. It is commonly left out at this pressure, and neither Exhibit F nor Corriden calls for it. Applying it would lower efficiency. | 100%: -0.04 point, still met. 50%: about \$750 more damages |
| 10 | Reference Conditions | Table F-3 applied to output and efficiency at the average AMB-1 reading. | F-4.1 is mandatory whatever its size. AMB-1 agreed with a Pt100 within 0.4 °F at 08:20. | -0.16 point, -1.2 kW at 100% |
| 11 | Recovered Heat | Recalculated from HM-1 flow and temperatures with 40% propylene glycol. HM-1 displayed power not used. | File 06 header: Medium WATER. M-201 and the 09:05 refractometer reading: 40% glycol. The implied fluid in the HM-1 display is water (Checks). | -101 kBtu/h |
| 12 | Glycol properties | Density 63.8 lb/ft3 and specific heat 0.905 Btu/lb-°F at Run A temperatures, with ±2.0% on the product. | Rounded typical values for inhibited propylene glycol. The job file holds no property table, so these must be confirmed against the fluid maker's data sheet. The finding does not depend on it: see Checks. | Each 1% moves damages by about \$572 |
| 13 | 75% Run | Not valid. No result, met or not met, and no estimate. | F-3.3. Bypass V-7 was left unsealed from 12:36 to 15:52. Three measurements agree that gas went round GM-1. Run A and Run C had V-7 sealed and pass the carbon balance. | Gas not metered: 11% by meter step, 11% by carbon, 14% by stack current |
| 14 | Cost of the repeat | Corriden. | F-3.3: the Party whose act or equipment caused the failure. The bypass was used for Corriden's own strainer change and V-7 was re-seated by its technician. V-7 is also Seller's Equipment. | Not costed here |
| 15 | Uncertainty | PTC 19.1, systematic and random parts, Student t from the effective degrees of freedom. | F-5.1. GM-1 is taken at its certificate value, ±1.0%, including its temperature compensation. It governs the efficiency results. | Output ±1.9 kW; efficiency ±0.48 and ±0.46 point |
| 16 | Stack ageing, this test | No adjustment. | F-2.3. Controller shows 1,462 to 1,472 load hours on the day. | None |
| 17 | Stack ageing, repeat Run | We read the repeat as part of the Performance Test of 28 January, so no adjustment will be made. Parties are asked to object before the Run, not after. | At continuous running the plant passes 2,000 load hours about 19 February, before any repeat. F-2.3 does not say what then follows, and Exhibit F has no ageing factor. | Open to the Parties |
| 18 | Liquidated damages | On the whole difference, guaranteed less corrected, from unrounded results. Each amount to the nearest dollar. | F-6.1, F-6.2. No offset between guarantees. Cap not reached. | Total \$55,527 |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue = typed from a source document. Black = formula. Every source is named on its row. |   |   |   |   |   |   |   |   |
| 1  Run periods (EST) |   |   |   |   |   |   |   |   |
|   | Start | End | Start, min | End, min | Minutes | Setpoint, kW |   | Source |
| Run A as run, 100% | 09:30 | 12:30 | 570 | 750 | 180 | 450 |   | Log 09:30, 12:30. Fails Table F-2 because of the 10:05 voltage dip; see Stability. |
| Run A test period, 100% | 10:20 | 12:30 | 620 | 750 | 130 | 450 |   | Log: back to setpoint 10:19. Longest stable period; same period as Corriden. |
| Run B, 75% | 13:45 | 15:45 | 825 | 945 | 120 | 338 |   | Log 13:45, 15:45 |
| Run C, 50% | 16:45 | 18:45 | 1005 | 1125 | 120 | 225 |   | Log 16:45, 18:45 |
| 2  Constants and clock shifts |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   | Source |
| Base pressure | 14.73 | psia |   |   |   |   |   | Exhibit F-1.4 |
| psi per in. Hg | 0.4912 | psi/in. Hg |   |   |   |   |   | Mercury at 32 °F |
| Btu per kWh | 3412.14 | Btu/kWh |   |   |   |   |   | Conversion |
| PQ-1 clock shift to EST | -300 | min |   |   |   |   |   | File 04 header: timebase UTC (GPS). EST = UTC - 5 h |
| HM-1 clock shift to EST | -4 | min |   |   |   |   |   | Log 08:40: HM-1 clock 4 min ahead |
| Grade elevation at plant pad | 472 | ft |   |   |   |   |   | E-101 note 4; log header |
| Gallons per cubic foot | 7.4805 | gal/ft3 |   |   |   |   |   | Conversion |
| 3  Guarantees, Table F-1, and liquidated damages rates, Table F-4 |   |   |   |   |   |   |   |   |
| Guarantee | Load | Guaranteed | Minimum | Unit | LD rate, \$ | LD rate per |   | Source |
| Net Electrical Output | 100% | 440 | 418 | kW | 2850 | 1 |   | Exhibit F, Tables F-1 and F-4 (rate per 1 kW, per 0.1 percentage point, per 1 kBtu/h) |
| Net Electrical Efficiency | 100% | 41 | 38.95 | % | 9500 | 0.1 |   | Exhibit F, Tables F-1 and F-4 (rate per 1 kW, per 0.1 percentage point, per 1 kBtu/h) |
| Net Electrical Efficiency | 75% | 41 | 38.95 | % | 4000 | 0.1 |   | Exhibit F, Tables F-1 and F-4 (rate per 1 kW, per 0.1 percentage point, per 1 kBtu/h) |
| Net Electrical Efficiency | 50% | 38 | 36.1 | % | 2200 | 0.1 |   | Exhibit F, Tables F-1 and F-4 (rate per 1 kW, per 0.1 percentage point, per 1 kBtu/h) |
| Recovered Heat | 100% | 1580 | 1422 | kBtu/h | 38 | 1 |   | Exhibit F, Tables F-1 and F-4 (rate per 1 kW, per 0.1 percentage point, per 1 kBtu/h) |
| Cap on total liquidated damages |   | 236800 |   | \$ |   |   |   | Exhibit F-6.3 |
| Retainage |   | 148000 |   | \$ |   |   |   | Exhibit F-9.1 |
| 4  Correction to Reference Conditions, Table F-3 |   |   |   |   |   |   |   |   |
| Cathode air inlet, °F | -20 | 0 | 20 | 40 | 59 | 80 | 100 | Exhibit F-4.1, linear interpolation |
| Output factor | 0.9945 | 0.9958 | 0.9974 | 0.9988 | 1 | 1.0026 | 1.012 | Table F-3 |
| Efficiency factor | 0.9928 | 0.9944 | 0.9963 | 0.9982 | 1 | 1.0031 | 1.0135 | Table F-3 |
| 5  Barometer: KRME hourly altimeter settings, reduced to the plant pad |   |   |   |   |   |   |   |   |
| Observation (EST) | Time | Altimeter, in. Hg | EST min | Station press., in. Hg |   |   |   | Source |
| KRME 1353Z  A3032 | 08:53 | 30.32 | 533 | 29.8104 |   |   |   | Field log. An altimeter setting is a sea-level value; station pressure = (A^0.1903 - 1.313E-5 x elev. ft)^5.255 |
| KRME 1453Z  A3031 | 09:53 | 30.31 | 593 | 29.8005 |   |   |   |   |
| KRME 1553Z  A3029 | 10:53 | 30.29 | 653 | 29.7808 |   |   |   |   |
| KRME 1653Z  A3029 | 11:53 | 30.29 | 713 | 29.7808 |   |   |   |   |
| KRME 1753Z  A3028 | 12:53 | 30.28 | 773 | 29.7709 |   |   |   |   |
| KRME 1853Z  A3026 | 13:53 | 30.26 | 833 | 29.7512 |   |   |   |   |
| KRME 1953Z  A3025 | 14:53 | 30.25 | 893 | 29.7413 |   |   |   |   |
| KRME 2053Z  A3024 | 15:53 | 30.24 | 953 | 29.7315 |   |   |   |   |
| KRME 2153Z  A3022 | 16:53 | 30.22 | 1013 | 29.7117 |   |   |   |   |
| KRME 2253Z  A3021 | 17:53 | 30.21 | 1073 | 29.7019 |   |   |   |   |
| KRME 2353Z  A3020 | 18:53 | 30.2 | 1133 | 29.692 |   |   |   |   |
| 5a  Facts read from nameplates, file headers and drawings |   |   |   |   |   |   |   |   |
| Item | Reading |   |   |   |   |   |   | Source |
| GM-1 model | 5M175 TC |   |   |   |   |   |   | Badge photo, file 12; M-201. TC = temperature compensated |
| GM-1 base temperature | 60 °F |   |   |   |   |   |   | Badge photo |
| GM-1 serial | C0883146 |   |   |   |   |   |   | Badge photo; instrument list |
| GM-1 dial at 07:58 | 418263 |   |   |   |   |   |   | Badge photo and log, x10 cf |
| HM-1 medium setting | WATER |   |   |   |   |   |   | File 06 header |
| HM-1 flow sensor position | RETURN |   |   |   |   |   |   | File 06 header; M-201 |
| Loop fluid found | Glycol 40% |   |   |   |   |   |   | Log 09:05, refractometer; M-201 |
| Seals on V-7 | 0411, 0417 |   |   |   |   |   |   | Log 08:05 and 15:52 |
| 6  Transformer T-FC |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |   | Source |
| No-load loss | 1.05 | kW |   |   |   |   |   | E-101, factory test report FT-22871 |
| Load loss at rated kVA, 75 °C | 4.9 | kW |   |   |   |   |   | E-101, FT-22871 |
| Rated kVA | 500 | kVA |   |   |   |   |   | E-101 |
| 7  Heat recovery loop fluid: inhibited propylene glycol, 40% by volume |   |   |   |   |   |   |   |   |
| Temperature, °F | Density, lb/ft3 | Specific heat, Btu/lb-°F | Water density, lb/ft3 | Water specific heat |   |   |   | Source |

… (27 more rows in the original file)

**Sheet: PanelFCP2**

| Panel FCP-2 branch circuits, kW |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Clamp meter PX-C, three readings per Run. Source: file 07, sheet FCP-2 readings; panel schedule on E-101. |   |   |   |   |   |   |   |   |   |   |   |
| Circuit and load | Run A 10:30 | Run A 11:25 | Run A 12:20 | Run B 13:55 | Run B 14:45 | Run B 15:35 | Run C 16:55 | Run C 17:45 | Run C 18:35 | Equipment? (1/0) | Basis |
| 1-3-5  CM-1 cooling module fans (VFD) | 5 | 4.8 | 4.9 | 3.3 | 3.4 | 3.5 | 2.3 | 2.1 | 2.2 | 1 | Equipment: CM-1 named in F-1.1 |
| 7-9-11  P-301 heat recovery loop pump | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 | 1 | Equipment: P-301 named in F-1.1 |
| 13-15  WT-1 water treatment skid | 0.9 | 0.7 | 0.8 | 0.6 | 0.7 | 0.8 | 0.7 | 0.5 | 0.6 | 1 | Equipment: WT-1 named in F-1.1 |
| 17-19-21  Encl. heaters / heat trace, CSP-440P | 3.3 | 2.5 | 2.9 | 2.3 | 2.7 | 3.1 | 3.7 | 2.9 | 3.3 | 1 | Equipment: enclosure heaters and heat tracing named in F-1.1. Table F-3 already allows for freeze protection, so no further allowance. |
| 23-25-27  Temp. receptacle: SVTE emissions trailer | 6.5 | 5.9 | 6.2 | 6 | 6.3 | 6.6 | 6.5 | 5.9 | 6.2 | 0 | Not Equipment: our own emissions trailer |
| 29  Yard lights, south lot | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 1.4 | 1.4 | 1.4 | 0 | Not Equipment: creamery yard lights |
| 31-33-35  P-310 creamery CIP return pump | 5.6 | 5.4 | 5.5 | 5.3 | 5.4 | 5.5 | 5.6 | 5.4 | 5.5 | 0 | Not Equipment: creamery CIP return pump |
| Equipment total | 12.8 | 11.6 | 12.2 | 9.8 | 10.4 | 11 | 10.3 | 9.1 | 9.7 |   | Circuits 1 to 21 |
| Panel main meter | 25.3 | 23.1 | 24.2 | 21.5 | 22.4 | 23.3 | 23.8 | 21.9 | 22.8 |   | Check only; see Checks |
| The panel is fed from creamery MCC-4, not from the plant (E-101, field sheets), so this power is not already in the PQ-1 reading. CIP pump on all day; yard lights on a photocell. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: HeatingValue**

| Lower Heating Value from analyzed composition (ASTM D3588) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exhibit F-1.4: real gas, 14.73 psia and 60 °F, gas as delivered. Composition: UGA-26-0388 to -0390. |   |   |   |   |   |   |   |   |   |
| Component | Run A, mol % | Run B, mol % | Run C, mol % | Ideal gross, Btu/scf at 14.696 | Ideal net, Btu/scf at 14.696 | Summation factor b | Source | Carbon atoms | H2 per mole, reformed |
| Methane | 96.214 | 96.187 | 96.232 | 1010 | 909.4 | 0.0116 | Composition: UGA report. Pure-component values: D3588 tables, n-hexane for C6+. | 1 | 4 |
| Ethane | 2.611 | 2.633 | 2.598 | 1769.7 | 1618.7 | 0.0239 |   | 2 | 7 |
| Propane | 0.187 | 0.19 | 0.184 | 2516.1 | 2314.9 | 0.0344 |   | 3 | 10 |
| iso-Butane | 0.021 | 0.022 | 0.021 | 3251.9 | 3000.4 | 0.0458 |   | 4 | 13 |
| n-Butane | 0.029 | 0.028 | 0.027 | 3262.3 | 3010.8 | 0.0478 |   | 4 | 13 |
| iso-Pentane | 0.008 | 0.009 | 0.008 | 4000.9 | 3699 | 0.0581 |   | 5 | 16 |
| n-Pentane | 0.006 | 0.006 | 0.006 | 4008.7 | 3706.9 | 0.0631 |   | 5 | 16 |
| Hexanes plus | 0.012 | 0.011 | 0.012 | 4755.9 | 4403.8 | 0.0802 |   | 6 | 19 |
| Nitrogen | 0.602 | 0.607 | 0.603 | 0 | 0 | 0.0044 |   | 0 | 0 |
| Carbon dioxide | 0.31 | 0.307 | 0.309 | 0 | 0 | 0.0197 |   | 1 | 0 |
| Total | 100 | 100 | 100 |   |   |   | Oxygen below 0.010% taken as zero |   |   |
| Properties at 14.73 psia and 60 °F |   |   |   |   |   |   |   |   |   |
| Property | Run A | Run B | Run C |   |   | Unit | How |   |   |
| Ideal gross value | 1027.81 | 1027.99 | 1027.62 |   |   | Btu/scf | Sum of x · H, scaled from 14.696 to 14.73 psia |   |   |
| Ideal net value | 926.251 | 926.424 | 926.074 |   |   | Btu/scf | As above with net values |   |   |
| Compressibility Z | 0.9979 | 0.9979 | 0.9979 |   |   | - | 1 - P·(sum of x·b)²; laboratory reports 0.9979 |   |   |
| Gross value, dry, real gas | 1029.98 | 1030.17 | 1029.79 |   |   | Btu/scf | Compare laboratory line below |   |   |
| Laboratory gross value, dry | 1030 | 1030.2 | 1029.8 |   |   | Btu/scf | UGA report |   |   |
| Lower Heating Value, dry, real gas (used) | 928.213 | 928.387 | 928.035 |   |   | Btu/scf | Exhibit F-1.4 |   |   |
| LHV / HHV | 0.9012 | 0.9012 | 0.9012 |   |   | - | Corriden used 0.9015 |   |   |
| Laboratory gross value, water-saturated | 1012.1 | 1012.3 | 1011.9 |   |   | Btu/scf | UGA report; not used. Equals dry value x 0.9826 |   |   |
| Water vapor found, lb/MMscf | 3.1 | 3 | 3.2 |   |   | lb/MMscf | UGA report, detector tube |   |   |
| Water vapor as share of saturation | 0.0038 | 0.0036 | 0.0039 |   |   | - | Gas as delivered is dry: under 1% of saturation at 60 °F |   |   |
| Saturated water mole fraction at 60 °F | 0.0174 |   |   |   |   | - | 0.2563 psia / 14.73 psia |   |   |
| Carbon atoms per mole of fuel | 1.0265 | 1.0267 | 1.0262 |   |   | - | Used in RunB\_Validity |   |   |
| Hydrogen obtainable, mol H2 per mole of fuel | 4.061 | 4.0618 | 4.0603 |   |   | - | Full reforming and shift: CnHm gives 2n + m/2 |   |   |

**Sheet: Stability**

| Table F-2 stability check |   |   |   |   |   |
|---|---|---|---|---|---|
| Exhibit F-3.2: at least 120 consecutive minutes with every 1-minute reading inside its limit of the average |   |   |   |   |   |
|   | Run A as run<br>09:30-12:30 | Run A test period<br>10:20-12:30 | Run B | Run C | Note |
| First raw-data row | 98 | 148 | 353 | 533 | All four raw sheets hold the same EST minute on the same row; see Checks |
| Last raw-data row | 277 | 277 | 472 | 652 | Stamps mark the start of each minute, so the end minute itself is not included |
| Consecutive minutes | 180 | 130 | 120 | 120 | 120 needed |
| AC power at PQ-1, kW |   |   |   |   |   |
| Average | 444.291 | 447.2 | 335.4 | 223.5 |   |
| Highest 1-minute reading | 449.09 | 449.09 | 336.57 | 224.53 |   |
| Lowest 1-minute reading | 390.01 | 445.68 | 333.66 | 222.62 |   |
| Largest departure from average, % | 0.1222 | 0.0042 | 0.0052 | 0.0046 | Limit ±2% |
| Inside limit? | NO | Yes | Yes | Yes |   |
| Gas pressure at GM-1, absolute, psia |   |   |   |   |   |
| Average | 19.6389 | 19.6402 | 19.673 | 19.7025 | Gauge reading plus station pressure |
| Highest 1-minute reading | 19.6789 | 19.6789 | 19.717 | 19.7326 |   |
| Lowest 1-minute reading | 19.5809 | 19.5809 | 19.635 | 19.6676 |   |
| Largest departure from average, % | 0.003 | 0.003 | 0.0022 | 0.0018 | Limit ±1% |
| Inside limit? | Yes | Yes | Yes | Yes |   |
| Cathode air inlet temperature (AMB-1), °F |   |   |   |   |   |
| Average | 17.1056 | 17.4277 | 21.0317 | 19.2233 |   |
| Highest 1-minute reading | 19 | 19 | 21.7 | 20.4 |   |
| Lowest 1-minute reading | 15.5 | 16.4 | 19.9 | 17.8 |   |
| Largest departure from average, °F | 1.8944 | 1.5723 | 1.1317 | 1.4233 | Limit ±5 °F |
| Inside limit? | Yes | Yes | Yes | Yes |   |
| Heat loop return temperature, °F |   |   |   |   |   |
| Average | 116.507 | 116.416 | 114.975 | 112.987 |   |
| Highest 1-minute reading | 117.4 | 117.3 | 115.6 | 114.1 |   |
| Lowest 1-minute reading | 115.7 | 115.7 | 114.4 | 111.9 |   |
| Largest departure from average, °F | 0.8928 | 0.8838 | 0.625 | 1.1133 | Limit ±5 °F |
| Inside limit? | Yes | Yes | Yes | Yes |   |
| Heat loop flow, gpm |   |   |   |   |   |
| Average | 132.143 | 132.092 | 131.547 | 130.996 |   |
| Highest 1-minute reading | 132.9 | 132.7 | 132.1 | 131.5 |   |
| Lowest 1-minute reading | 131.6 | 131.7 | 130.9 | 130.3 |   |
| Largest departure from average, % | 0.0057 | 0.0046 | 0.0049 | 0.0053 | Limit ±5% |
| Inside limit? | Yes | Yes | Yes | Yes |   |
| Table F-2 met for 120 minutes or more? | NO | Yes | Yes | Yes | Run A is valid on the 10:20-12:30 period; results come from that period only (F-3.2) |
| Run A: the utility voltage dip at 10:05 held the plant to about 390 kW until 10:19. The first 50 minutes are therefore left out. Run B meets Table F-2, but the fuel measurement failed for a different reason; see RunB\_Validity. |   |   |   |   |   |

**Sheet: Runs**

| Run calculation: raw readings to corrected results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One column per Run. Read down; the last column says where each line comes from. |   |   |   |   |   |   |
| Line | Quantity | Unit | Run A, 100% | Run B, 75% | Run C, 50% | Source and formula |
| A  Net Electrical Output |   |   |   |   |   |   |
| 6 | Power at PQ-1, breaker 52-FC | kW | 447.2 | 335.4 | 223.5 | Average of Raw\_PQ1 kW\_total over the Run period |
| 7 | Apparent power at PQ-1 | kVA | 448.13 | 336.066 | 223.948 | Average of Raw\_PQ1 kVA\_total |
| 8 | T-FC loss to the 13.2 kV terminals | kW | 4.9861 | 3.2636 | 2.033 | No-load loss + load loss x (kVA / 500)² |
| 9 | Equipment fed from creamery panel FCP-2 | kW | 12.2 | 10.4 | 9.7 | Average of three readings, circuits 1 to 21: CM-1, P-301, WT-1, enclosure heaters and heat tracing |
| 10 | Net Electrical Output, as measured | kW | 430.014 | 321.736 | 211.767 | F-1.3: delivered at 13.2 kV, less all power drawn by the Equipment from any source |
| 11 | Power factor at PQ-1 | - | 0.9979 | 0.998 | 0.998 | Above 0.98, so no correction (F-4.2) |
| B  Fuel Input |   |   |   |   |   |   |
| 13 | GM-1 index at start | cf | 4189460 | 4198130 | 4203780 | Raw\_GM1, index at the start minute |
| 14 | GM-1 index at end | cf | 4195740 | 4201950 | 4206910 | Raw\_GM1, index at the end minute |
| 15 | Index rate, already at 60 °F | cfh | 2898.46 | 1910 | 1565 | GM-1 is model 5M175 TC, base temp 60 °F (badge photo, M-201): the index is temperature compensated. No temperature correction is applied. |
| 16 | Gas pressure, PT-1 | psig | 5.0132 | 5.063 | 5.1119 | Average of Raw\_GM1 PT1\_psig |
| 17 | Altimeter setting in the Run period | in. Hg | 30.29 | 30.255 | 30.215 | Sea-level value. Shown for comparison with Corriden only |
| 18 | Station pressure at plant pad | in. Hg | 29.7808 | 29.7463 | 29.7068 | Inputs section 5, reduced to 472 ft. Agrees with absolute stack pressure in the exhaust summary; see Checks |
| 19 | Atmospheric pressure | psia | 14.6269 | 14.61 | 14.5906 | Line 18 x 0.491154 |
| 20 | Gas pressure at GM-1, absolute | psia | 19.6402 | 19.673 | 19.7025 | Line 16 + line 19 |
| 21 | Gas flow at 14.73 psia and 60 °F | scfh | 3864.65 | 2550.95 | 2093.31 | Line 15 x line 20 / 14.73 |
| 22 | Lower Heating Value, dry | Btu/scf | 928.213 | 928.387 | 928.035 | HeatingValue line 24 |
| 23 | Fuel Input | kBtu/h | 3587.22 | 2368.27 | 1942.67 | Line 21 x line 22 / 1,000. Run B is understated: part of the gas bypassed GM-1 |
| 24 | Fuel Input | kW | 1051.31 | 694.071 | 569.339 | Line 23 / 3.412142 |
| C  Correction to Reference Conditions and corrected results |   |   |   |   |   |   |
| 26 | Cathode air inlet temperature | °F | 17.4277 | 21.0317 | 19.2233 | Average of Raw\_Plant AMB\_T\_F (AMB-1) |
| 27 | Output factor | - | 0.9972 | 0.9975 | 0.9973 | Table F-3, straight line between the two nearest points |
| 28 | Efficiency factor | - | 0.9961 | 0.9964 | 0.9962 | Table F-3, straight line between the two nearest points |
| 29 | Run valid? | - | Yes | No | Yes | F-3.3: Table F-2 met (Stability) and fuel measurement reliable (RunB\_Validity) |
| 30 | Net Electrical Output, corrected | kW | 428.808 | 320.923 | 211.203 | Line 10 x line 27. Guaranteed at 100% only |
| 31 | Net Electrical Efficiency, as measured | % | 40.9027 | No result | 37.1953 | Line 10 / line 24 |
| 32 | Net Electrical Efficiency, corrected | % | 40.7414 | No result | 37.0549 | Line 31 x line 28 |
| D  Recovered Heat (guaranteed at 100% only; other Runs for information) |   |   |   |   |   |   |
| 34 | Loop flow, HM-1 | gpm | 132.092 | 131.547 | 130.996 | Average of Raw\_HM1 Flow. A magnetic sensor reads volume, whatever the fluid |
| 35 | Supply temperature | °F | 141.015 | 133.022 | 125.044 | Average of Raw\_HM1 T\_sup |
| 36 | Return temperature | °F | 116.416 | 114.975 | 112.987 | Average of Raw\_HM1 T\_ret. Within 5 °F of 115 °F, so Run A needs no correction (F-4.2) |
| 37 | Glycol density at return temperature | lb/ft3 | 63.7896 | 63.8256 | 63.8753 | Inputs section 7. The flow sensor is in the return line |
| 38 | Glycol specific heat at mean temperature | Btu/lb-°F | 0.9055 | 0.9036 | 0.9016 | Inputs section 7 |
| 39 | Recovered Heat | kBtu/h | 1505.35 | 1098.16 | 729.599 | Flow x density x specific heat x temperature difference |
| 40 | HM-1 displayed power | kBtu/h | 1606.52 | 1174.32 | 781.4 | Average of Raw\_HM1 Power. HM-1 is set for WATER (file 06 header); not used |
| 41 | Glycol result / HM-1 display | - | 0.937 | 0.9352 | 0.9337 | The effect of the wrong fluid setting |

**Sheet: Uncertainty**

| Uncertainty of each corrected result, 95% confidence (ASME PTC 19.1) |   |   |   |   |
|---|---|---|---|---|
| Systematic parts are the 95% values on the instrument list. Random parts are standard errors of the averages. |   |   |   |   |
| Component | Instrument value (95%) | Run A, 100% | Run C, 50% | How |
| A  Net Electrical Output, kW |   |   |   |   |
| PQ-1 analyzer, % | 0.2 | 0.8944 | 0.447 | % x PQ-1 power |
| CTs, % | 0.3 | 1.3416 | 0.6705 | % x PQ-1 power |
| T-FC losses, % | 10 | 0.4986 | 0.2033 | % x loss |
| Cable loss, % | 0.1 | 0.4472 | 0.2235 | Not corrected; carried in full |
| PX-C clamp, % | 2 | 0.244 | 0.194 | % x Equipment load on FCP-2 |
| Cathode air temperature, °F | 1 | 0.0344 | 0.0169 | Slope of Table F-3, 0 to 20 °F |
| Systematic, combined (B) |   | 1.7633 | 0.8824 | Root sum of squares |
| Random: PQ-1 average |   | 0.0653 | 0.0366 | Standard deviation of 1-minute readings / √n |
| Random: Equipment load, three readings |   | 0.3464 | 0.3464 | Standard deviation of three totals / √3; 2 degrees of freedom |
| Random, combined (S) |   | 0.3525 | 0.3483 | Root sum of squares |
| Degrees of freedom |   | 112.886 | 13.8677 | Welch-Satterthwaite; systematic parts taken as well established |
| Coverage factor t |   | 1.9814 | 2.1604 | Student t, 95% |
| Uncertainty of net output as measured, kW |   | 1.8813 | 1.2144 | PTC 19.1: t x √\[(B/2)² + S²\] |
| Uncertainty of corrected Net Electrical Output, kW |   | 1.876 |   | Run A x output factor. No output guarantee at 50% |
| B  Net Electrical Efficiency, % of value |   |   |   |   |
| Net output, systematic |   | 0.4101 | 0.4167 | From A |
| GM-1 volume, % | 1 | 1 | 1 | Direct. The largest single part |
| PT-1, % of span | 0.25 | 0.1909 | 0.1903 | 0.0375 psi / absolute pressure |
| Barometer, in. Hg | 0.02 | 0.05 | 0.0499 | 0.02 in. Hg / absolute pressure |
| Heating value, % | 0.4 | 0.4 | 0.4 | Laboratory statement |
| Compressibility, % | 0.1 | 0.1 | 0.1 | Not corrected; carried in full |
| GM-1 index resolution, cf | 10 | 0.1592 | 0.3195 | One pulse / index change |
| Efficiency factor, via air temperature | 1 | 0.0095 | 0.0095 | Slope of Table F-3 |
| Systematic, combined (B) |   | 1.1843 | 1.2184 | Root sum of squares |
| Random: net output |   | 0.082 | 0.1645 | From A |
| Random: gas pressure average |   | 0.0097 | 0.007 | Standard deviation / √n |
| Random, combined (S) |   | 0.0825 | 0.1646 | Root sum of squares |
| Degrees of freedom |   | 6067.77 | 442.963 | Welch-Satterthwaite, governed by the three clamp readings |
| Coverage factor t |   | 1.9604 | 1.9653 | Student t, 95% |
| Uncertainty, % of value |   | 1.172 | 1.2402 | PTC 19.1 |
| Uncertainty of corrected efficiency, percentage points |   | 0.4775 | 0.4596 | x corrected efficiency |
| C  Recovered Heat, % of value (Run A) |   |   |   |   |
| HM-1 flow, % | 0.5 | 0.5 |   | Direct |
| HM-1 temperature difference, °F | 0.2 | 0.8131 |   | 0.2 °F / temperature difference |
| Glycol density x specific heat, % | 2 | 2 |   | Engineering judgment; the largest part |
| Systematic, combined (B) |   | 2.2161 |   | Root sum of squares |
| Random: average of HM-1 power |   | 0.0375 |   | Standard deviation / √n |
| Uncertainty, % of value |   | 2.1936 |   | PTC 19.1 |
| Uncertainty of Recovered Heat, kBtu/h |   | 33.0206 |   | x Recovered Heat |
| Run B is left out because it gives no Test Result. One-minute readings are not fully independent of each other, so s/√n is slightly low; tripling the PQ-1, PT-1 and HM-1 random parts changes no uncertainty by more than about 2% of itself and no finding. |   |   |   |   |

**Sheet: RunB\_Validity**

| Was all the gas measured? GM-1 bypass V-7 and the 75% Run |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Checks on the fuel measurement: meter steps, exhaust carbon and stack current. They decide validity only; no 75% efficiency result is derived from them (F-3.3). |   |   |   |   |   |   |   |
| 1  What the field log records |   |   |   |   |   |   |   |
| 08:05 | V-7 closed, seal 0411 applied. Seal intact through Run A. |   |   |   |   |   |   |
| 12:36 | Corriden changes strainer S-1. Seal 0411 cut, gas on V-7. |   |   |   |   |   |   |
| 12:47 | "Back on GM-1. BC closing up." No seal is recorded. |   |   |   |   |   |   |
| 13:45-15:45 | Run B held with V-7 unsealed. |   |   |   |   |   |   |
| 15:52 | V-7 re-seated by Corriden, seal 0417 applied. Run C follows with the seal on. |   |   |   |   |   |   |
| 2  GM-1 index rate at steady power, before and after each V-7 operation |   |   |   |   |   |   |   |
| Period | Start | End | Index change, cf | Index rate, cfh | PQ-1, kW | cfh per kW | Reading |
| 100%, V-7 sealed (Run A test period) | 10:20 | 12:30 | 6280 | 2898.46 | 447.2 | 6.4813 | Reference at 100% |
| 100%, after strainer change, V-7 unsealed | 12:48 | 13:05 | 730 | 2576.47 | 447.349 | 5.7594 | Same power, less gas through the meter |
| 75%, V-7 unsealed (Run B) | 13:45 | 15:45 | 3820 | 1910 | 335.4 | 5.6947 | Low rate throughout |
| 75%, V-7 re-seated and sealed | 15:54 | 16:08 | 500 | 2142.86 | 335.507 | 6.3869 | Rate steps up at once; power unchanged |
| 50%, V-7 sealed (Run C) | 16:45 | 18:45 | 3130 | 1565 | 223.5 | 7.0022 | Normal |
| Share of gas not metered at 100%, from the drop |   |   |   | 0.1114 |   |   |   |
| Share of gas not metered in Run B, from the step |   |   |   | 0.1084 |   |   |   |
| 3  Carbon balance on the exhaust (file 08) against GM-1 |   |   |   |   |   |   |   |
| Line | Run A | Run B | Run C |   |   | Unit | How |
| Carbon in exhaust as CO2, CO and VOC | 4152.97 | 3079.32 | 2260.84 |   |   | dscfh at 68 °F | Flow x (CO2 + CO + 3 x VOC) |
| Less CO2 brought in with combustion air | 27.1656 | 21.2688 | 17.388 |   |   | dscfh at 68 °F | Exhaust flow used for air flow; effect of the difference is under 0.1% |
| Carbon from fuel at 14.73 psia and 60 °F | 4053.69 | 3004.6 | 2204.24 |   |   | scfh | Changed from 68 °F and 29.92 in. Hg |
| Fuel gas needed to supply that carbon | 3949.08 | 2926.43 | 2147.9 |   |   | scfh | Carbon atoms per mole of fuel |
| Fuel gas through GM-1 | 3864.65 | 2550.95 | 2093.31 |   |   | scfh | Runs line 21 |
| Carbon balance / GM-1 | 1.0218 | 1.1472 | 1.0261 |   |   | - | Runs A and C agree to about 3%, usual for a pitot traverse. Run B does not |
| Share of gas not metered in Run B |   | 0.1074 |   |   |   | - | Run B ratio against the average of Runs A and C |
| 4  Stack current against GM-1 (controller readings, indicative) |   |   |   |   |   |   |   |
| Line | Run A | Run B | Run C |   |   | Unit | How |
| Sum of stack currents | 2486.25 | 1836.07 | 1231.38 |   |   | A | Raw\_Plant STK1\_ADC + STK2\_ADC |
| Hydrogen consumed in the cells | 12417.7 | 9170.32 | 6150.16 |   |   | scfh | Faraday: 320 cells per stack (E-101), 379.49 scf per lb-mol |
| Hydrogen obtainable from gas through GM-1 | 15694.5 | 10361.4 | 8499.47 |   |   | scfh | HeatingValue line 31 |
| Share of metered hydrogen used in the cells | 0.7912 | 0.885 | 0.7236 |   |   | - | Run B stands well above both the higher and the lower load, which a smooth plant curve cannot do |
| Share of gas not metered in Run B |   | 0.1442 |   |   |   | - | Against the average of Runs A and C |
| 5  Arithmetic efficiency if Run B were taken at face value |   |   |   |   |   |   |   |
| Net output / metered fuel, 75% |   | 46.355 |   |   |   | % | Not a Test Result. It exceeds the 100% and 50% results by five to nine points, with no physical cause |
| 6  Finding for each Run |   |   |   |   |   |   |   |
|   | Run A | Run B | Run C |   |   |   |   |
| V-7 closed and sealed throughout? | Yes | No | Yes |   |   |   | Log entries in section 1 |
| Carbon balance within 5% of GM-1? | Yes | No | Yes |   |   |   | 5% is our allowance for EPA Methods 2 and 3A combined |
| Fuel measurement reliable? | Yes | No | Yes |   |   |   | Feeds the validity line on Runs |
| Cause (F-3.3): gas was put on the bypass for Corriden's strainer change, its technician later re-seated V-7, and V-7, S-1 and GM-1 are Equipment furnished by Seller. The repeat Run is at Corriden's cost. |   |   |   |   |   |   |   |
| 7  Ten-minute GM-1 rate and PQ-1 power (chart data) |   |   |   |   |   |   |   |
| Start of 10 minutes | EST minute | GM-1 index rate, cfh | PQ-1, kW | Time, h | GM-1 rate steps up at 15:52 when V-7 is re-seated; power does not change (hour of day, EST) |   |   |
| 09:30 | 570 | 2940 | 446.308 | 9.5 |   |   |   |
| 09:40 | 580 | 2880 | 447.323 | 9.6667 |   |   |   |
| 09:50 | 590 | 2880 | 448.223 | 9.8333 |   |   |   |
| 10:00 | 600 | 2820 | 422.679 | 10 |   |   |   |
| 10:10 | 610 | 2820 | 419.101 | 10.1667 |   |   |   |
| 10:20 | 620 | 2880 | 446.714 | 10.3333 |   |   |   |
| 10:30 | 630 | 2880 | 446.978 | 10.5 |   |   |   |
| 10:40 | 640 | 2880 | 446.939 | 10.6667 |   |   |   |
| 10:50 | 650 | 2880 | 446.297 | 10.8333 |   |   |   |
| 11:00 | 660 | 2940 | 447.791 | 11 |   |   |   |
| 11:10 | 670 | 2880 | 447.729 | 11.1667 |   |   |   |
| 11:20 | 680 | 2880 | 447.195 | 11.3333 |   |   |   |
| 11:30 | 690 | 2940 | 446.89 | 11.5 |   |   |   |
| 11:40 | 700 | 2880 | 447.503 | 11.6667 |   |   |   |
| 11:50 | 710 | 2940 | 447.608 | 11.8333 |   |   |   |
| 12:00 | 720 | 2880 | 446.779 | 12 |   |   |   |
| 12:10 | 730 | 2940 | 447.049 | 12.1667 |   |   |   |

… (39 more rows in the original file)

(1 chart on this sheet)

**Sheet: Corriden**

| Corriden summary CSP-FP-0117-02 Rev 0: reproduction and reconciliation |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exhibit F-8.1. Each cause is changed one at a time, in the order shown, until the two calculations meet. |   |   |   |   |   |   |   |
| 1  Corriden's method repeated on the raw files |   |   |   |   |   |   |   |
| Line | Run A, ours | Run A, published | Run B, ours | Run B, published | Run C, ours | Run C, published | Corriden basis |
| Net electrical output, kW | 450.498 | 450.5 | 337.9 | 337.9 | 225.605 | 225.6 | Item 3.1: KW\_NET from the controller |
| GM-1 index rate, cfh | 2898.46 | 2898 | 1910 | 1910 | 1565 | 1565 |   |
| Line pressure, psig | 5.0132 | 5.01 | 5.063 | 5.06 | 5.1119 | 5.11 |   |
| Line temperature, °F | 37.8823 | 37.9 | 38.8442 | 38.8 | 38.1267 | 38.1 |   |
| Barometer, in. Hg | 30.29 | 30.29 | 30.255 | 30.25 | 30.215 | 30.21 | Altimeter settings from the log |
| Gas flow, scfh | 4087.84 | 4088 | 2692.98 | 2693 | 2212.98 | 2213 | Item 3.2: pressure and temperature correction |
| Lower heating value, Btu/scf | 912.408 | 912.4 | 912.588 | 912.6 | 912.228 | 912.2 | Item 3.3: saturated gross value x 0.9015 |
| Fuel input, kBtu/h | 3729.78 | 3730 | 2457.58 | 2457 | 2018.74 | 2018 |   |
| Net electrical efficiency, % | 41.2133 | 41.2 | 46.9145 | 46.9 | 38.1325 | 38.1 | Item 3.5: Table F-3 not applied |
| Every published figure is reproduced to within its rounding. The differences below are therefore differences of method, not of arithmetic or data. |   |   |   |   |   |   |   |
| 2  Net Electrical Efficiency and Output at 100% |   |   |   |   |   |   |   |
| State of the calculation after each change | Net output, kW | Gas flow, scfh | LHV, Btu/scf | Efficiency, % | Change, points | Change, kW | What was changed |
| Corriden, as submitted | 450.498 | 4087.84 | 912.408 | 41.2133 |   |   | Starting point |
| 1  Calibrated analyzer in place of controller | 447.2 | 4087.84 | 912.408 | 40.9115 | -0.3017 | -3.2982 | KW\_NET (uncalibrated, ±1.5%) replaced by PQ-1 (±0.36%) |
| 2  Transformer loss to the 13.2 kV terminals | 442.214 | 4087.84 | 912.408 | 40.4554 | -0.4561 | -4.9861 | F-1.2: Point of Delivery is the 13.2 kV side of T-FC |
| 3  Equipment fed from the creamery panel | 430.014 | 4087.84 | 912.408 | 39.3393 | -1.1161 | -12.2 | F-1.3: power drawn from whatever source |
| 4  Second temperature correction removed | 430.014 | 3913.86 | 912.408 | 41.088 | 1.7487 | 0 | GM-1 index is already at 60 °F |
| 5  Station pressure in place of altimeter setting | 430.014 | 3864.65 | 912.408 | 41.6113 | 0.5232 | 0 | Altimeter setting is a sea-level figure; the pad is at 472 ft |
| 6  Dry heating value in place of saturated | 430.014 | 3864.65 | 928.213 | 40.9027 | -0.7085 | 0 | Gas holds about 3 lb water per MMscf: dry. Includes +0.01 point for LHV/HHV of 0.9012 against 0.9015 |
| 7  Correction to Reference Conditions | 428.808 | 3864.65 | 928.213 | 40.7414 | -0.1613 | -1.2065 | F-4.1 is not optional. Table F-3 at the average air temperature. Output and efficiency have separate factors |
| Our corrected result | 428.808 |   |   | 40.7414 | -0.4718 | -21.6908 | Total change |
| 3  Net Electrical Efficiency at 50% (and net output, not guaranteed) |   |   |   |   |   |   |   |
| State of the calculation after each change | Net output, kW | Gas flow, scfh | LHV, Btu/scf | Efficiency, % | Change, points | Change, kW | What was changed |
| Corriden, as submitted | 225.605 | 2212.98 | 912.228 | 38.1325 |   |   | Starting point |
| 1  Calibrated analyzer in place of controller | 223.5 | 2212.98 | 912.228 | 37.7768 | -0.3558 | -2.1049 | KW\_NET (uncalibrated, ±1.5%) replaced by PQ-1 (±0.36%) |
| 2  Transformer loss to the 13.2 kV terminals | 221.467 | 2212.98 | 912.228 | 37.4331 | -0.3436 | -2.033 | F-1.2: Point of Delivery is the 13.2 kV side of T-FC |
| 3  Equipment fed from the creamery panel | 211.767 | 2212.98 | 912.228 | 35.7936 | -1.6395 | -9.7 | F-1.3: power drawn from whatever source |
| 4  Second temperature correction removed | 211.767 | 2119.83 | 912.228 | 37.3664 | 1.5728 | 0 | GM-1 index is already at 60 °F |
| 5  Station pressure in place of altimeter setting | 211.767 | 2093.31 | 912.228 | 37.8398 | 0.4734 | 0 | Altimeter setting is a sea-level figure; the pad is at 472 ft |
| 6  Dry heating value in place of saturated | 211.767 | 2093.31 | 928.035 | 37.1953 | -0.6445 | 0 | Gas holds about 3 lb water per MMscf: dry. Includes +0.01 point for LHV/HHV of 0.9012 against 0.9015 |
| 7  Correction to Reference Conditions | 211.203 | 2093.31 | 928.035 | 37.0549 | -0.1404 | -0.5638 | F-4.1 is not optional. Table F-3 at the average air temperature. Output and efficiency have separate factors |
| Our corrected result | 211.203 |   |   | 37.0549 | -1.0776 | -14.4017 | Total change |
| 4  Recovered Heat at 100% |   |   |   |   |   |   |   |
| State | kBtu/h |   |   |   |   |   | What was changed |
| Corriden, as submitted: HM-1 displayed power | 1606.52 |   |   |   |   |   | Item 3.4. HM-1 was set for water |
| Fluid set to 40% propylene glycol | -101.168 |   |   |   |   |   | M-201; refractometer reading in log, 09:05 |
| Our result | 1505.35 |   |   |   |   |   | Same flow, same temperatures |
| 5  Net Electrical Efficiency at 75% |   |   |   |   |   |   |   |
| Not reconciled. Corriden's 46.9% rests on a fuel reading that missed part of the gas; the Run gives no Test Result. The gain of "nearly six points" is the bypass, not the shape of the fuel cell curve: see RunB\_Validity. |   |   |   |   |   |   |   |
| 6  Corriden's request for acceptance and release of retainage |   |   |   |   |   |   |   |
| Not supported. F-9.1 needs every guarantee determined and all damages paid. One guarantee is open and three carry damages. |   |   |   |   |   |   |   |

**Sheet: Checks**

| Cross-checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Each check is live. A failed check shows FAIL. |   |   |   |   |   |
| Check | Value | Compare | Limit | Result | Comment |
| PQ-1 and GM-1 rows hold the same EST minute | 0 | 0 | 0 | OK | Sum of differences, 660 rows |
| Controller and GM-1 rows hold the same EST minute | 0 | 0 | 0 | OK |   |
| HM-1 and GM-1 rows hold the same EST minute | 0 | 0 | 0 | OK |   |
| GM-1 logger index at 08:00 less dial at 07:58, cf | 90 | 97 | 20 | OK | 2 minutes at Run A rate is 97 cf. Confirms the x10 multiplier |
| Gross heating value, Run A, ours against laboratory, Btu/scf | 1029.98 | 1030 | 0.1 | OK | Confirms component data |
| Gross heating value, Run B | 1030.17 | 1030.2 | 0.1 | OK |   |
| Gross heating value, Run C | 1029.79 | 1029.8 | 0.1 | OK |   |
| Station pressure, Run A, against stack absolute pressure, in. Hg | 29.7808 | 29.78 | 0.05 | OK | Independent measurement by the emissions group. The altimeter setting, 30.29, does not agree |
| Station pressure, Run B | 29.7463 | 29.74 | 0.05 | OK |   |
| Station pressure, Run C | 29.7068 | 29.7 | 0.05 | OK |   |
| FCP-2: largest gap, sum of circuits against panel main, kW | 0.1 | 0 | 0.2 | OK | All nine readings |
| HM-1 computes with water: implied density x specific heat, Btu/ft3-°F | 61.6425 | 61.6585 | 0.3 | OK | Matches water, not glycol (about 57.8) |
| Controller net power against PQ-1, Run A, % | 0.7375 | 0 | 1.5 | OK | Inside the controller's stated ±1.5% |
| Carbon balance against GM-1, Run A | 1.0218 | 1 | 0.05 | OK | Supports the Run A fuel reading |
| Carbon balance against GM-1, Run C | 1.0261 | 1 | 0.05 | OK | Supports the Run C fuel reading |
| Run A return temperature against 115 °F | 116.416 | 115 | 5 | OK | F-4.2: no correction |
| Lowest Run power factor against 1.00 | 0.9979 | 1 | 0.02 | OK | F-4.2: no correction above 0.98 |
| Load hours at end of test against 2,000 | 1472 | 1000 | 1000 | OK | F-2.3: under 2,000, so no ageing adjustment |
| Efficiency bridge at 100% closes on our result, points | 40.7414 | 40.7414 | 0 | OK |   |
| Efficiency bridge at 50% closes on our result, points | 37.0549 | 37.0549 | 0 | OK |   |
| Corriden efficiency, Run A, reproduced | 41.2133 | 41.2 | 0.05 | OK |   |
| Corriden efficiency, Run C, reproduced | 38.1325 | 38.1 | 0.05 | OK |   |
| All checks |   |   |   | OK |   |
| How firm are the findings? (one change at a time) |   |   |   |   |   |
| Question | Figure | Compare | Unit |   | Reading |
| 100% efficiency: margin of result plus uncertainty over 41.0% | 0.2189 |   | points |   | Met. The margin is about half the size of the uncertainty itself |
| 100% efficiency if compressibility were corrected (gas volume +0.09%) | 41.1814 | 41 | % |   | Still met |
| 50% efficiency: damages if compressibility were corrected | 21541.7 | 20792 | \$ |   | About \$750 more; not applied, see Basis item 9 |
| Recovered Heat: glycol factor at which the finding turns to Met | 0.9624 | 0.937 | - |   | Finding holds for any factor below the first figure. Water would be 1.00 |
| Recovered Heat: glycol factor at which rejection would open | 0.8661 | 0.937 | - |   | Well below any 40% glycol value |
| Recovered Heat: damages per 1% change in glycol density x specific heat | 572.032 |   | \$ |   | Finding not sensitive, amount slightly so |
| Output: instrument error that would be needed to meet 440 kW | 2.6101 | 0.4375 | % |   | Needed against stated uncertainty |

**Sheet: Raw\_GM1**

| # Logger SVT-07   Job 26-014   Deerfield Hills Creamery / CSP-440P |   |   |   |   |
|---|---|---|---|---|
| # Ch1 GM-1 index pulse, 10 cf/pulse (index set to match dial 07:58)   Ch2 PT-1   Ch3 TE-1 |   |   |   |   |
| # Clock EST. Values at start of minute. |   |   |   |   |
| File 03 as downloaded. Grey column added: logger clock is EST, no shift. |   |   |   |   |
| time\_EST | GM1\_index\_cf | PT1\_psig | TE1\_degF | EST minute of day |
| 2026-01-28 08:00 | 4182720 | 5.02 | 36.6 | 480 |
| 2026-01-28 08:01 | 4182770 | 4.993 | 36.6 | 481 |
| 2026-01-28 08:02 | 4182820 | 4.989 | 36.5 | 482 |
| 2026-01-28 08:03 | 4182870 | 4.996 | 36.5 | 483 |
| 2026-01-28 08:04 | 4182920 | 5.013 | 36.6 | 484 |
| 2026-01-28 08:05 | 4182960 | 5.011 | 36.4 | 485 |
| 2026-01-28 08:06 | 4183010 | 5.011 | 36.5 | 486 |
| 2026-01-28 08:07 | 4183060 | 5.014 | 36.5 | 487 |
| 2026-01-28 08:08 | 4183110 | 5.023 | 36.6 | 488 |
| 2026-01-28 08:09 | 4183160 | 5.016 | 36.7 | 489 |
| 2026-01-28 08:10 | 4183210 | 4.998 | 36.7 | 490 |
| 2026-01-28 08:11 | 4183260 | 4.996 | 36.4 | 491 |
| 2026-01-28 08:12 | 4183300 | 5.011 | 36.3 | 492 |
| 2026-01-28 08:13 | 4183350 | 5.04 | 36.3 | 493 |
| 2026-01-28 08:14 | 4183400 | 5.035 | 36.4 | 494 |
| 2026-01-28 08:15 | 4183450 | 5.039 | 36.6 | 495 |
| 2026-01-28 08:16 | 4183500 | 5.028 | 36.7 | 496 |
| 2026-01-28 08:17 | 4183540 | 5.022 | 36.8 | 497 |
| 2026-01-28 08:18 | 4183590 | 5.013 | 37.2 | 498 |
| 2026-01-28 08:19 | 4183640 | 5.009 | 37.3 | 499 |
| 2026-01-28 08:20 | 4183690 | 5.022 | 37 | 500 |
| 2026-01-28 08:21 | 4183740 | 5.015 | 36.9 | 501 |
| 2026-01-28 08:22 | 4183790 | 5.023 | 37.2 | 502 |
| 2026-01-28 08:23 | 4183830 | 5.031 | 37.1 | 503 |
| 2026-01-28 08:24 | 4183880 | 5.047 | 37.2 | 504 |
| 2026-01-28 08:25 | 4183930 | 5.04 | 37 | 505 |
| 2026-01-28 08:26 | 4183980 | 5.037 | 36.9 | 506 |
| 2026-01-28 08:27 | 4184030 | 5.047 | 36.8 | 507 |
| 2026-01-28 08:28 | 4184070 | 5.056 | 36.9 | 508 |
| 2026-01-28 08:29 | 4184120 | 5.058 | 36.7 | 509 |
| 2026-01-28 08:30 | 4184170 | 5.045 | 36.9 | 510 |
| 2026-01-28 08:31 | 4184220 | 5.015 | 36.5 | 511 |
| 2026-01-28 08:32 | 4184270 | 5.022 | 36.5 | 512 |
| 2026-01-28 08:33 | 4184310 | 5.02 | 36.4 | 513 |
| 2026-01-28 08:34 | 4184360 | 5.023 | 36.4 | 514 |
| 2026-01-28 08:35 | 4184410 | 5.02 | 36.5 | 515 |
| 2026-01-28 08:36 | 4184460 | 5.034 | 36.7 | 516 |
| 2026-01-28 08:37 | 4184510 | 5.046 | 36.9 | 517 |
| 2026-01-28 08:38 | 4184560 | 5.048 | 36.6 | 518 |
| 2026-01-28 08:39 | 4184600 | 5.054 | 36.6 | 519 |
| 2026-01-28 08:40 | 4184650 | 5.049 | 36.8 | 520 |
| 2026-01-28 08:41 | 4184700 | 5.038 | 36.9 | 521 |
| 2026-01-28 08:42 | 4184750 | 5.043 | 37 | 522 |
| 2026-01-28 08:43 | 4184800 | 5.07 | 37 | 523 |
| 2026-01-28 08:44 | 4184850 | 5.053 | 36.9 | 524 |
| 2026-01-28 08:45 | 4184890 | 5.03 | 36.7 | 525 |
| 2026-01-28 08:46 | 4184940 | 5.024 | 37 | 526 |
| 2026-01-28 08:47 | 4184990 | 5.031 | 36.9 | 527 |
| 2026-01-28 08:48 | 4185040 | 5.018 | 37.1 | 528 |
| 2026-01-28 08:49 | 4185090 | 5.022 | 37.1 | 529 |
| 2026-01-28 08:50 | 4185140 | 5.02 | 37 | 530 |
| 2026-01-28 08:51 | 4185180 | 5.019 | 37.2 | 531 |
| 2026-01-28 08:52 | 4185230 | 5.014 | 36.9 | 532 |
| 2026-01-28 08:53 | 4185280 | 5.015 | 37 | 533 |
| 2026-01-28 08:54 | 4185330 | 5.008 | 36.9 | 534 |

… (605 more rows in the original file)

… (3 more sheets in the original file: Raw\_PQ1, Raw\_Plant, Raw\_HM1)
