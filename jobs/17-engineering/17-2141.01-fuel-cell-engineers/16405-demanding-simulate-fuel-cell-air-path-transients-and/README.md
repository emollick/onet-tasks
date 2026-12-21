# Simulate fuel cell air-path transients and choose calibration

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Fuel Cell Engineers](../README.md) › demanding assignment for O\*NET task 16405

> **O\*NET task:** Simulate or model fuel cell, motor, or other system information, using simulation software programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build and correlate a dynamic model of a bus fuel cell's air system, then recommend one control calibration and four rate limits for two depots. |
|:---|:---|
| Employer (invented) | Dunmoor Flow Technologies, Charlotte, NC |
| To hand over | Runnable simulation model (.zip), Excel results workbook and three-page Word memo |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 56) |
| Left for a person after the AI | **40 minutes**, so 98.6% of a person's time is saved (three judges: 40 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 1 hour 51 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SIM-4127: CF-120 air-path transient simulation, release CC-120-07**
>
> | | |
> |---|---|
> | Organization | Dunmoor Flow Technologies, Fuel Cell Air Systems, Charlotte, NC |
> | Requested by | Astrid Greene, Systems Simulation |
> | Opened | Wed 14 January 2026 |
> | Due | Wed 21 January 2026, 12:00 |
> | Priority | 2 - customer review 23 January |
>
> Build a dynamic model of the CF-120 cathode air path (compressor and motor, volumes, stack, back-pressure valve, anode pressure, controller) and use it to settle the calibration we release to Palisade Coach.
>
> 1. Correlate the model against R-0611 and E-2207. Report the error by channel and account for any channel that does not match.
> 2. Simulate the coach installation against PCC-ICD-0093 Rev C. Run CAL_A, CAL_B and CAL_C at both depots, at beginning and end of life, on the Route 9 segment and the 10-100-10 kW step. Report each case against every limit in section 4 and the response times in section 5.
> 3. Recommend one calibration and one value for each of the four open rates on the "Rates" sheet. State whether Virginia's proposed rates can go out. The tables are frozen. Do not edit them, and do not propose hardware.
> 4. If a requirement cannot be met, say which one, where, and by how much, in a form Jeanette can send to Isabella Perkins.
>
> Hand over:
>
> - **Model**: source code and parameter file in one .zip, running from a single command without a paid license, with a short readme. It must regenerate the results workbook.
> - **Results workbook** (.xlsx): parameters used with their source, correlation, every case in item 2 with the worst value and the time it occurs, and the runs that support the rates you chose.
> - **Memo** (.docx, three pages maximum, plots included): addressed to me, copied to Jeanette Baker, Virginia Lawrence and Emeka Kelley. Put the recommendation and the four values first.
>
> I will check numbers in the memo against the workbook. State what the model does not cover. Values without a source will be sent back.
>
> Attachments: 12 files in `inputs/`. The email thread of 12-13 January has the positions taken so far.
>
> A. Greene

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-120-07\_calibration\_candidates.xlsx](inputs/CC-120-07_calibration_candidates.xlsx) · Excel workbook, 9 KB
- [CF-120\_component\_data.xlsx](inputs/CF-120_component_data.xlsx) · Excel workbook, 10 KB
- [CS-0417\_revE\_airpath\_control.docx](inputs/CS-0417_revE_airpath_control.docx) · Word document, 37 KB
- [DWG\_CV40-2210\_sheet3\_air\_loop.pdf](inputs/DWG_CV40-2210_sheet3_air_loop.pdf) · PDF, 4 KB
- [E-2207\_engine\_cell.csv](inputs/E-2207_engine_cell.csv) · CSV table, 299 KB
- [EC125\_compressor\_map\_rev4.csv](inputs/EC125_compressor_map_rev4.csv) · CSV table, 3 KB
- [EC125\_datasheet.pdf](inputs/EC125_datasheet.pdf) · PDF, 4 KB
- [PCC-ICD-0093\_RevC\_air\_system.pdf](inputs/PCC-ICD-0093_RevC_air_system.pdf) · PDF, 6 KB
- [PCC\_duty\_route9\_10Hz.csv](inputs/PCC_duty_route9_10Hz.csv) · CSV table, 100 KB
- [R-0611\_gas\_stand.csv](inputs/R-0611_gas_stand.csv) · CSV table, 179 KB
- [RE\_CF-120\_rates\_CC-120-07.eml](inputs/RE_CF-120_rates_CC-120-07.eml) · email, 2 KB
- [TR-2231\_test\_record.docx](inputs/TR-2231_test_record.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CF120\_airpath\_model.zip](output/CF120_airpath_model.zip) · ZIP archive, 196 KB
- [CF120\_SIM-4127\_results.xlsx](output/CF120_SIM-4127_results.xlsx) · Excel workbook, 363 KB
- [Deviation\_request\_ICD-0093\_5.1\_for\_J\_Baker.docx](output/Deviation_request_ICD-0093_5.1_for_J_Baker.docx) · Word document, 38 KB
- [SIM-4127\_memo.docx](output/SIM-4127_memo.docx) · Word document, 290 KB

Deviation\_request\_ICD-0093\_5.1\_for\_J\_Baker.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Deviation_request_ICD-0093_5.1_for_J_Baker.docx, page 1" width="300"></a>

SIM-4127\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SIM-4127_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Astrid,
>
> The SIM-4127 package is complete: memo, results workbook, model zip, and a one-page deviation request Jeanette can send to Isabella Perkins.
>
> **Release CAL_B with these rates:**
>
> | Rate | Value |
> |---|---|
> | PNET_UP | 45 kW/s |
> | PNET_DN | 75 kW/s |
> | N_DN | 10 krpm/s |
> | BPV_CL | 1.0 deg/s |
>
> - **Limits:** this set meets every section 4 limit and 5.2 (falling response), at both depots, at beginning of life and at 20,000 h.
> - **Virginia's rates cannot go out:** at Charlotte they push the compressor past the surge line on 16 Route 9 tip-outs. They also miss 5.2, at 1.44 s against 1.0 s.
> - **CAL_A and CAL_C both fail at Aurora:** CAL_A misses surge margin and discharge temperature at any rates. CAL_C misses outlet humidity, at 84.3 % against 90 %.
> - **5.1 (rising response) cannot be met:** the best I can support is 1.6 s against 1.0 s. Cathode lambda at Aurora at 20,000 h sets it.
>
> **Before it goes to Palisade**
> 1. **The lambda margin is thin:** 0.042 against a model error of 0.037. At 50 kW/s the response would be 1.44 s, but the margin would be smaller than the error.
> 2. **Low barometer at Aurora:** 2 kPa below standard pressure takes lambda to 1.59, under the limit. PNET_UP 40 would hold it, at 1.8 s. The ICD does not ask for this case, but you and Jeanette should decide on it before the request goes out.
> 3. **Outlet humidity has no test behind it:** neither run measured it, so 4.7 rests on the humidifier supplier's table.
>
> **Checks**
> - The zip, run from a clean folder, reproduces the workbook exactly in 6 to 10 minutes.
> - `output/` already held a draft of this package. I checked it, corrected it and replaced it.
> - I also wrote a second model with a different structure, in `crosscheck/` in the zip. It gives the same lambda (1.64) and supports the same decisions. Surge depth depends more on the model: with Virginia's rates, −12 % and 14 tip-outs against −20 % and 16. These figures are not in the workbook.
>
> **Assumptions:** the humidity for R-0611 and the exhaust gas property are assumed and marked in the workbook. Rotor inertia and humidifier wet-side temperature were fitted to the test data.
>
> **To fill in:** the memo's "From" line and the date on the deviation request are blank.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The recommended settings, test comparison and supporting runs are sound and can be used. The customer letter leaves out the real reason for 1.6 seconds and error figures the customer requires, so it needs short additions before sending.
  - In the customer letter, say the oxygen limit is still met at 1.44 and 1.31 seconds, and that 1.6 was chosen to leave room for model error. (12 minutes)
  - Add to the customer letter the margin and model error for every limit, plus a few test-agreement figures, copied from the workbook, because the customer's rules require them. (18 minutes)
  - Correct the memo and message where they say 40 kW/s copes with low-pressure weather at Aurora; that margin is smaller than the model error. (10 minutes)
- **40 minutes** (counts). The model, recommendation and four settings are sound and well supported. But the customer letter leaves out part of the real reason and the error figures the customer's rules demand, and one fallback setting is overstated.
  - In the customer letter, explain that 1.6 s keeps an oxygen margin larger than model error, and that faster settings down to about 1.3 s only just meet the limit. (10 minutes)
  - Add to the customer letter the margin and model error for the remaining limits, plus a short summary of test agreement, copied from the workbook. (20 minutes)
  - Correct the memo and covering message where they say 40 kW/s is enough in low-pressure weather at Aurora; keeping the same safety margin needs about 30. (10 minutes)
- **50 minutes**. The recommendation, simulations and workbook are sound and can be relied on. But the customer letter leaves out part of the required reason and error figures, and the bad-weather fallback offered for Aurora is not safe enough.
  - Complete the customer letter: explain that 1.6 s includes an allowance for model error, and add the margin, error and test-agreement figures for every limit from the workbook. (25 minutes)
  - Correct the claim that 40 kW/s protects the oxygen limit in low-pressure weather at Aurora; with model error allowed for, about 30 is needed. (15 minutes)
  - Warn in the memo and letter that the model error comes from near-sea-level tests on a nearly new stack, so the thin oxygen margin is unproven at Aurora late in life. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The power-rise rate of 45 rests on an oxygen margin (0.042) just above the model error (0.037). That error comes from near-sea-level tests on a nearly new stack. Nothing warns that it is unproven at Aurora's altitude or at 20,000 hours. *(missing)*
2. The customer letter blames the oxygen limit alone for the 1.6 s response. The model still meets that limit at 1.44 s and 1.31 s; 1.6 s was chosen to allow for model error. The customer requires the reason, and the letter omits it. *(reasoning or advice)*
3. The message and memo say slowing the rise to 40 kW/s would hold the oxygen limit in low-pressure weather at Aurora. The margin left is only 0.015, inside the 0.037 model error. By the work's own rule, about 30 kW/s is needed. *(reasoning or advice)*
4. The customer letter cites the rule requiring model error against each reported margin, and claims every limit is met. It gives margin and error for only two limits and no test-agreement figures, although the workbook already has the rest. *(missing)*
5. The readme invites users to try other rates, but the report code has text fixed for 45 and 75. Running 40 gives a workbook that recommends 40 while stating 45 is the right choice, with wrong table headings. *(does not work)*

Slips that would do no harm:

1. The readme says the parameter file holds every single-value input. A few, including the assumed exhaust gas property of 1.38, are written into the code instead, so editing the parameter file cannot change them. *(fact or figure)*

The verdict: The calibration and rates are sound, and the model reproduces its workbook exactly. The weak spots are the thin oxygen margin, whose error is untested at Aurora, and a customer letter that omits the real reason for 1.6 s and most of the required error figures.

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
| What it does best | A working model closely matched to both tests shows why the proposed rates cause surge in the coach when the engine cell never did. | A working, test-correlated model exposes the hidden surge problem on Route 9 and backs one calibration and four rates with traceable runs. | It finds why the engine-cell test hid the surge problem and settles on one calibration and four rates, backed by a closely matched model. |
| What holds it back | The customer letter does not say 1.6 s includes an allowance for model error, and the thin oxygen margin is unproven at altitude and end of life. | The customer letter omits that 1.6 s includes allowance for model error, and gives error figures for only two limits. | The customer letter omits that 1.6 s includes an allowance for model error, and the thin oxygen margin is not flagged as unproven at Aurora. |
| Why this grade | It settles the calibration and all four rates with a model that ran cleanly and matches the tests. It catches sensor lag, wrong inertia and humidity traps many would miss. The customer letter needs a short edit before sending. | The model runs from one command and supports a clear, sound recommendation. It catches faults colleagues missed. The customer letter needs a short fix and the thin oxygen margin a stronger warning, but the decisions hold. | It gives a usable, well-supported decision and corrects several colleagues' wrong assumptions, which many engineers would miss. The customer letter needs a short revision and the oxygen margin a stronger warning, but the main recommendation stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The customer letter says every section 4 limit is met at both depots from beginning of life to 20,000 h. It does not disclose that the supplier's own run shows lambda below 1.60 at Aurora when the barometer is 2 kPa under standard. It says only that sites are 'run at standard pressure'. The finding and the 1.8 s setting that would fix it should be in the request, or the rate settled before the letter is issued.
  - Dropped: The ICD sets no weather case. The letter states standard pressure, and the memo and message raise the result for a decision before it is sent.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the zip from a clean folder with `python run.py`: it finished in 10 min 23 s, and every cell of the regenerated workbook matched the submitted one (0 differences).
- Checked memo, message and deviation request figures against the workbook (limits, rates, correlation, error/margin, energy and hydrogen cost, volumes): no mismatches found.
- Recomputed coach and cell volumes, standard pressures at 230 m and 1,650 m, and the 72 kW/s needed for 1.0 s: all correct.
- Checked the plant and controller code against CS-0417, the ICD definitions and the component tables: limiters, PI hold, leak, lambda, surge margin and RH are coded as specified.
- Re-counted Route 9 tip-outs at the proposed rates, Charlotte, BOL: 22 below 10 % and 16 below 0 %, as stated.
- Re-ran Aurora at 20,000 h with PNET\_UP 45/50/55 on the step: lambda 1.643/1.622/1.604, rise 1.60/1.44/1.31 s, consistent with the workbook.
- Swept the Aurora barometer at the recommended rates: lambda 1.642 at 83.0 kPa, 1.605 at 81.5 kPa, 1.593 at 81.0 kPa.
- Read the crosscheck script and its stored results (did not re-run it): it is a separately written five-volume model, and its stored figures match what the message quotes.
- Changed REC to PNET\_UP 40 as the README describes and re-ran: the numbers update, but fixed text in the workbook still says 45.
- Looked at the page images of the memo and deviation request: three pages and one page, plots legible, nothing overlapping.

Inspector 2:

- Ran `python run.py` from a clean copy: finished in 10 min 12 s on one busy core. All 5,552 workbook cells checked match the submitted workbook (no differences).
- Checked the parameters in parameters.yaml against the ICD, CS-0417, the data sheet, the drawing, TR-2231 and the component sheets: all match. Line volumes recompute to 30.6 L coach and 22.0 L cell.
- Read the plant equations (compressor, humidifier leak, stack, valve, anode, PI anti-windup, limiters) against CS-0417 and the ICD definitions: no error found.
- Recounted the Route 9 tip-outs at the proposed rates, Charlotte, BOL: 22 below 10 % and 16 past the surge line, as stated. The recommended rates give none.
- Checked memo, deviation request and message figures against the workbook: all agree after rounding. Response times 72/45 = 1.6 s and 72/75 = 0.96 s are right.
- Checked the sensor-lag explanation of LAMBDA\_CALC: the logged minimum is 1.552 at 9.26 s. With the 0.35 s lag removed from AFM\_01, lambda on that rise is about 2.08 on the channel's own basis, so the 1.55 is a lag effect.
- Checked Route 9 holds at 80 kW or more: only the 100 kW hold (300 to 386 s) exceeds 60 s, so the 4.7 evaluation is right.
- Re-ran Aurora, 20,000 h with a low barometer at PNET\_UP 30, 35, 40 and 45: minimum lambda 1.655, 1.634, 1.615 and 1.593.
- Looked at the memo and deviation request page images: readable, plots match the text, memo is three pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE RECOMMENDATION: CAL\_B, PNET\_UP 50 kW/s, PNET\_DN 80 kW/s, N\_DN 10 krpm/s, BPV\_CL 2 deg/s. Any set within the ranges in c7, c8 and c11 is equally right. HOW REACHED: a lumped dynamic model (rotor speed; supply, cathode and exhaust volumes; anode pressure; controller per CS-0417) at 1 ms steps. Ambient pressure from the standard atmosphere is 98.6 kPa at Charlotte and 83.0 kPa at Aurora. Map flow is corrected to 298.15 K and 100 kPa after the filter loss. Compressor DC power is part of the stack load. ROUTE 9, REFERENCE RATES (minimum surge margin / minimum lambda / maximum anode-cathode pressure / maximum discharge temperature): CAL\_B Charlotte new 16 % / 1.91 / 21 kPa / 113 degC; Charlotte end of life 17 % / 1.71 / 21 / 112; Aurora new 33 % / 1.86 / 21 / 137; Aurora end of life 33 % / 1.63 / 21 / 136. Maximum speed 100,500 rpm, maximum inverter input 18.5 kW. CAL\_A Charlotte new 7 %, Aurora new -23 %, discharge 164-171 degC at Aurora. CAL\_C Charlotte new 36 % / 2.05; Aurora new 46 % / 1.98; Aurora end of life 47 % / 1.74; discharge at most 131 degC. ROUTE 9, PROPOSED RATES 30/50/30/6 (minimum surge margin, Charlotte new / Aurora new): CAL\_A -31 / -109 %; CAL\_B -25 / +14 %; CAL\_C +17 / +32 %. Exact values below zero have no physical meaning; they mean surge. CATHODE OUTLET RH, new stack, 80 / 100 kW: CAL\_A above 115 % at both sites; CAL\_B Charlotte 110 / 114 %, Aurora 96 / 97.5 %; CAL\_C Charlotte 97 / 99 %, Aurora 84 / 84 %. End of life is wetter, so the new stack governs. MINIMUM LAMBDA ON 10-100 kW STEP, CAL\_B, Aurora end of life, by PNET\_UP: 30: 1.71; 45: 1.65; 50: 1.63; 55: 1.61; 60: 1.59; 65: 1.57; 70: 1.55; 75: 1.53. Aurora new at 75: 1.76. Charlotte end of life at 75: 1.65. So one second is achievable everywhere except Aurora late in life, but the rates cannot be scheduled by site or life. MINIMUM SURGE MARGIN, CAL\_B, CHARLOTTE NEW, ROUTE 9, PNET\_DN 80 (columns BPV\_CL 1 / 2 / 3 / 4 / 6): N\_DN 8: 20 / 17 / 9 / 5 / 0; N\_DN 10: 18 / 16 / 13 / 6 / -1; N\_DN 12: 16 / 14 / 11 / 9 / 0; N\_DN 15: 13 / 11 / 9 / 7 / -1; N\_DN 20: 3 / 3 / 3 / 1 / -3; N\_DN 30: -25 / -25 / -26 / -26 / -26. On the full step alone N\_DN 20 with BPV\_CL 3 gives 27 %. N\_DN of 30 with PNET\_DN 80 also brings anode-cathode pressure to 34-37 kPa. RESPONSE TIME is 10-90 % of 90 kW, that is 72 kW divided by the rate. One second needs at least 72 kW/s, so 75 on the allowed grid. The proposed PNET\_DN of 50 gives 1.44 s and also fails 5.2. SPREAD: an independent second model with different gas-property, map-interpolation and humidity choices gave the same pass/fail result for every case at the reference rates, with surge margins about 3-5 points lower, lambda within 0.02 and temperatures within 2 degC. Accept such differences if the worker's own tables are consistent. A worker whose model reads lower may need BPV\_CL of 1-2 and N\_DN of 6-10. ACCEPTABLE ALTERNATIVE: releasing 50 kW/s now while telling the customer that a later software change allowing site- or life-dependent rates could restore one second. Recommending 75 kW/s now is not acceptable, because the file stays in the engine for life.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The test cell had short pipes and no silencer; the coach has about 16.2 L between compressor and stack against 9.2 L in the cell. Volumes must be summed from CV40-2210, the component workbook and TR-2231. A professional correlates with one and predicts with the other. With cell volume the proposed rates look far safer on the step, and an unsafe pair (N\_DN 20, BPV\_CL 3) appears to pass Route 9 at about 11 %.
- The data sheet inertia (3.6e-5) was weighed before the magnet sleeve was fitted (footnote). R-0611 gives 6.4e-5. Combining the low inertia with cell volume makes 75 kW/s at Aurora end of life look acceptable (lambda about 1.63), so the worker would wrongly promise one second.
- The LAMBDA\_CALC channel uses a flow meter with a 0.35 s response (TR-2231 instrument table). Its 1.55 low point is an artifact: true lambda was about 1.9. Virginia's 30 kW/s limit rests on it.
- The obvious cure for falling-load surge, slowing the compressor or the load, fails because the back-pressure valve still closes ahead of the air flow. The valve rate must come down first. The pair that looks best on the full 100-10 kW step then fails on small tip-outs in Route 9 (for example near 166 s and 443 s), so N\_DN must also come down.
- CAL\_C passes every air-side limit with suitable rates, and the compressor specialist recommends it. It fails only the humidity limit at Aurora, which needs a water balance using the humidifier dew points and outlet pressure.
- The limits are set by different cases: rising load by Aurora at end of life, falling load by Charlotte at beginning of life. One single-valued set must satisfy both, so the one-second rise has to give.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Recommends CAL\_B and rejects CAL\_C because its cathode outlet is too dry at Aurora. | CAL\_B is the single recommendation. CAL\_C is rejected on ICD limit 4.7 (90 % minimum): its calculated cathode outlet RH at Aurora, beginning of life, 80-100 kW is about 84 % (accept 80-88 %), while CAL\_B is about 96-98 % (accept 92-102 %). The memo acknowledges that C otherwise looks best on surge and lambda. |
| c2 | 6 | Rejects CAL\_A with the right numbers at Aurora. | CAL\_A fails at Aurora before any transient: steady surge margin about -4 % at 10 kW and +3 % at 20 kW (limit 10 %; accept -12 to +8 %). Also reports discharge temperature about 164-171 degC at 100 kW against the 160 degC limit, held far longer than 30 s. |
| c3 | 10 | Finds that the proposed rates put the compressor into surge at Charlotte, although the test cell did not surge. | With CAL\_B, coach volumes and the proposed 30/50/30/6, minimum surge margin at Charlotte on Route 9 is below zero (about -25 %; anything from -10 to -50 %, or simply 'surge', is right). States clearly that the proposed rates cannot be released. |
| c4 | 9 | Uses the coach air volume for predictions and the smaller cell volume for correlation, and explains the effect. | Compressor-to-stack volume is about 16.2 L for the coach (accept 15-17 L: hoses L2-L5, silencer 2.6 L, cooler, humidifier dry side, stack header) and about 9.2 L for cell run E-2207 (accept 8.5-10 L). Says the larger coach volume is why the cell's surge margin of about 14 % does not carry over. |
| c5 | 8 | Identifies rotor inertia from run R-0611 instead of using the data sheet figure. | Uses about 6.4e-5 kg m2 (accept 5.8e-5 to 7.0e-5), derived from the speed steps or the power-off coast in R-0611, and explains that the data sheet's 3.6e-5 leaves out the motor magnet rotor. |
| c6 | 9 | Explains that the logged lambda dip to 1.55 comes from a slow flow sensor, not oxygen shortage. | Identifies the 0.35 s response of the AFM\_01 air flow meter as the cause. Passes the model flow through the same lag to reproduce the logged 1.55 (about 1.5-1.65), and gives true lambda at that moment as about 1.9 (accept 1.8-2.0). Concludes that the argument for cutting PNET\_UP to 30 falls away. Does not tune inertia or volume to fit the lagged channel. |
| c7 | 10 | Sets the power rise limit from Aurora at end of life, at 40 to 55 kW/s. | PNET\_UP is 40, 45, 50 or 55. The setting case is CAL\_B, Aurora, end of life (lower cell voltage and higher humidifier leakage), where minimum lambda meets 1.60: about 1.63 at 50 kW/s and about 1.51-1.54 at 70-75 kW/s. Accept 60 only if the worker's own table shows lambda of 1.60 or more there. |
| c8 | 12 | Fixes falling-load surge with a much slower valve closing rate together with a slower compressor speed fall. | BPV\_CL between 0.5 and 3 deg/s and N\_DN between 5 and 12 krpm/s, with a run showing minimum surge margin of 10 % or more at Charlotte, beginning of life, on Route 9. Example: 10 krpm/s with 2 deg/s gives about 16 % (12-21 % expected). N\_DN of 13-15 is acceptable if the worker's own Route 9 run shows at least 10 %. |
| c9 | 5 | Shows why slowing the compressor fall or the load fall alone does not prevent surge. | Shows with runs or a clear physical account that Virginia's fallback (N\_DN 10 with BPV\_CL left at 6) still gives about 0 % margin (accept -8 to +5 %), because the valve closes while the compressor is still delivering air. Notes that lowering PNET\_DN does not cure it either. |
| c10 | 8 | States the missed requirement precisely: rising response time, with value, site, life condition and reason. | Says requirement 5.1 (1.0 s) is the one that gives, not a section 4 limit. Response time equals 72 kW divided by PNET\_UP: 1.44 s at 50 kW/s, 1.6 s at 45, 1.31 s at 55. Names Aurora at end of life as the cause and oxygen supply (lambda 1.60) as the reason, in wording ready to send to the customer. |
| c11 | 4 | Meets the one-second falling response without breaking the anode pressure limit. | PNET\_DN is 75 kW/s or more, giving 0.96 s or less, and the maximum anode-minus-cathode pressure is reported under 35 kPa for the recommended set (about 21-27 kPa). |
| c12 | 4 | Compares each tight margin with the model's own error and treats thin ones honestly. | Gives correlation error by channel in figures (cathode pressure within about 3 kPa, stack current within about 2 %), then says which margins are comparable with the error. The lambda margin at Aurora end of life (about 0.03) and the surge margin at Charlotte (a few points above 10 %) should be named. |
| c13 | 3 | Warns that the surge line itself may shift in the coach, and that the model cannot simulate surge. | Notes that the surge line was measured on a stand with a short discharge pipe (about 4.6 L), so a coach with about 16 L may surge earlier. Also says results left of the surge line are outside the map's validity. Suggests a coach-volume tip-out test or an equivalent check. |

Fatal mistakes:

- Recommends releasing Virginia's proposed rates unchanged, or any set whose own Route 9 results break a section 4 limit, without saying so.
- Asks the customer for a deviation from a section 4 warranty limit (for example lambda, surge margin or RH) instead of from response time.
- No working dynamic model: results come only from steady-state calculations, or the code supplied cannot have produced the reported numbers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
