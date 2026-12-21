# Model and select two plant harmonic filters

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › demanding assignment for O\*NET task 1349

> **O\*NET task:** Operate computer-assisted engineering or design software or equipment to perform engineering tasks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a harmonic model of a steel mill's power system, choose two capacitor filters from stock parts, and tell the plant how to operate them. |
|:---|:---|
| Employer (invented) | Pruett-Lathrop Electric Apparatus Co., Kansas City, MO |
| To hand over | PDF report, Excel case workbook and runnable system model |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 50) |
| Left for a person after the AI | **10 hours 40 minutes**, so 77.8% of a person's time is saved (three judges: 9 hours 30 minutes, 10 hours 40 minutes, 12 hours 10 minutes) |
| Mistakes that matter | **6**, and 4 harmless slips |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julie Hanson, Plant Electrical Superintendent, Harlem Bend Strip & Tube LLC  
> **To:** Samir Ramirez, Application Engineering, Pruett-Lathrop Electric Apparatus Co. (s.ramirez@pruettlathrop.com)  
> **Cc:** Leticia Morrison  
> **Date:** Tuesday, October 6, 2026  
> **Subject:** Harmonic filters for bus A and bus B: model it and tell me what to build
>
> Samir,
>
> Bank A has blown fuses again and is tagged out. Our power factor bill is ugly. I want it replaced with harmonic filters, one on each 12.47 kV bus, in the shutdown from December 26 to January 3. That means your stock parts only.
>
> Build the system model, run the study and tell me exactly what to order. One recommendation, not a menu.
>
> What I'm after:
>
> - 0.95 power factor at the 69 kV meter, every month.
> - Distortion at the drives inside the drive builder's limits, and nothing the utility can come after us for.
> - The same filter on both buses, so I carry one set of spares.
> - Our existing capacitor units re-used if they will do. There is money in them.
> - T2 comes out for bushing work for three weeks from February 8. The tie will be closed with everything on T1. I want both mills at full load through that. Tell me how to run the filters.
>
> If I can't have all of it, say so plainly and tell me what it costs me.
>
> Send me by October 16:
>
> 1. A report in PDF, eight pages at most. The first page has to work for my plant manager. Hassan Munoz at the utility will read the rest.
> 2. An Excel workbook with your model inputs, the cases you ran and the results by harmonic order.
> 3. The model itself, as a file or script we can run again. Use whatever software you like, as long as we don't need to buy a license to open it.
>
> Attached are our one-line, the load schedule, two weeks of recorder data from both mains, the fault recorder capture of bank A closing on September 13, our switching log, the bank history, the utility's letter and 12 months of billing. Leticia gave me your stock list and your study practice, so we are all looking at the same pages.
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_one-line\_E-101\_rev7.pdf](inputs/01_one-line_E-101_rev7.pdf) · PDF, 4 KB
- [02\_utility\_service\_data\_TP-26-0931.pdf](inputs/02_utility_service_data_TP-26-0931.pdf) · PDF, 5 KB
- [03\_load\_schedule\_LS-12\_revD.xlsx](inputs/03_load_schedule_LS-12_revD.xlsx) · Excel workbook, 9 KB
- [04\_PQ\_main\_52-1A\_10min\_2026-09-13\_to\_09-26.csv](inputs/04_PQ_main_52-1A_10min_2026-09-13_to_09-26.csv) · CSV table, 272 KB
- [05\_PQ\_main\_52-2B\_10min\_2026-09-13\_to\_09-26.csv](inputs/05_PQ_main_52-2B_10min_2026-09-13_to_09-26.csv) · CSV table, 270 KB
- [06\_52-CA\_close\_capture\_2026-09-13\_0612.csv](inputs/06_52-CA_close_capture_2026-09-13_0612.csv) · CSV table, 155 KB
- [07\_switching\_log\_Sep-2026.txt](inputs/07_switching_log_Sep-2026.txt) · text, 2 KB
- [08\_billing\_history\_LPS-69\_Oct25-Sep26.xlsx](inputs/08_billing_history_LPS-69_Oct25-Sep26.xlsx) · Excel workbook, 6 KB
- [09\_cap\_bank\_A\_history\_EM-CAP-A.docx](inputs/09_cap_bank_A_history_EM-CAP-A.docx) · Word document, 37 KB
- [10\_filter\_stock\_list\_SL-26-10.xlsx](inputs/10_filter_stock_list_SL-26-10.xlsx) · Excel workbook, 8 KB
- [11\_AE-07\_harmonic\_study\_practice.docx](inputs/11_AE-07_harmonic_study_practice.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Harlem\_Bend\_filter\_report.pdf](output/Harlem_Bend_filter_report.pdf) · PDF, 356 KB
- [Harlem\_Bend\_filter\_study\_cases.xlsx](output/Harlem_Bend_filter_study_cases.xlsx) · Excel workbook, 196 KB
- [harlem\_bend\_model.py](output/harlem_bend_model.py) · Python code, 33 KB

Harlem\_Bend\_filter\_report.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Harlem_Bend_filter_report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Harlem_Bend_filter_report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Julie,
>
> Order two identical filters, one per bus. Each has five PL-796-300 capacitor units per phase behind one set of FR-544 reactors, on an F6 frame. With spares that is 33 capacitor units, 3 reactor sets and 2 frames. All of it is in our December stock, but it is not reserved until you release the order.
>
> You can't have everything on your list:
>
> | You asked for | Answer |
> |---|---|
> | 0.95 power factor every month | **No.** On last year's loads it would fall to 0.917 in August. The yearly adjustment drops from \$475,000 to about \$26,000. |
> | Drive distortion inside limits | **Yes, with both filters in.** The margin is thin with T2 out: the 11th harmonic is 3.44% against a 3.5% limit. |
> | Nothing the utility can act on | **Yes, if each filter opens when its mill stops.** Left in with both mills down, the filters would send back about 8,500 kvar against a 1,500 limit. |
> | Same filter on both buses | **Yes.** |
> | Re-use your capacitor units | **No.** They would run over their voltage limits. Our stock list has no prices, so I can't say what the new units cost you. |
> | Full load with T2 out | **Yes, with both filters in.** If one trips, bring both mills down to 65% drive load. |
>
> This is the only stock combination that works both normally and with T2 out. A bigger filter would save about \$18,000 a year more. It would also hold both mills to 72% drive load for the three weeks in February.
>
> **What I need from you**
> 1. Release the order.
> 2. Have a mill-stopped trip wired to 52-CA and 52-CB during the shutdown. Your relay engineer also needs to provide a relay or meter on each filter that reads the 5th harmonic; it doesn't come with the frame.
> 3. Ask Hassan to hold the delivery voltage at or below 72.5 kV. The filters will raise it. If it behaves as it did in September, your buses will go over the drive builder's 105% for 7 to 9% of running time.
> 4. Record both mains and both filters for two full-load weeks in January and send me the files. I'll check them before February 8.
>
> **Keep this one off Hassan's copy until you've looked at it.** Your September bill uses 16,224 kW as the highest 30-minute average. Your recorders show that level for only one 10-minute interval. Their highest half hour between September 13 and 26 is about 15,820 kW. The billed peak was on September 24, so ask how the meter averages. If the recorders are right, September was overbilled by roughly \$6,000.
>
> I haven't planned the installation work or checked that it fits in your nine days. Even harmonics weren't recorded, so they aren't studied. The report's prepared and checked lines are blank, for signature before release.
>
> The model runs on free software (Python with NumPy).
>
> Samir
>
> Files are in output/:
> - Harlem_Bend_filter_report.pdf
> - Harlem_Bend_filter_study_cases.xlsx
> - harlem_bend_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 hours 30 minutes**. The modelling is sound and reusable, but the capacitors it says to order are rated too low for continuous filter duty. Some operating rules and assurances to the utility are also wrong, so nobody should order from it yet.
  - Choose capacitors rated for the full continuous voltage, rerun the study, and reissue the order, settings, February load limits, costs and tables in the report, workbook and message. (5 hours)
  - Rewrite the rules for starting, closing a filter and losing one, so they don't conflict, the last filter doesn't trip first, and any brief limit breach is stated. (75 minutes)
  - Add a rule for opening filters at light load, recheck the recorded weeks using the written rules, and correct the claim that the plant never exports reactive power. (60 minutes)
  - Correct the demand current at the utility meter, add that harmonic check to the script, and tell the utility plainly where the result exceeds the limit. (1 hour 30 minutes)
  - Correct the plant voltage claim to just over 105%, and say the supply was above 72.5 kV about 60% of the time. (25 minutes)
  - Make the workbook's 'pass' label cover the voltage, utility-meter and export limits, or state clearly that it leaves them out. (20 minutes)
- **10 hours 40 minutes** (counts). The model and layout are sound and reusable, but the capacitors to be ordered are underrated. Some operating rules would break utility limits or could stop both mills, so nobody should order or operate from it yet.
  - Choose higher-voltage capacitors that cover the full normal and T2-out voltage, rerun the study, and update the order, settings, savings and results in every file. (5 hours)
  - Rewrite the rules for starting, closing and losing a filter so they agree, and state plainly when the drive builder's distortion limit is exceeded. (75 minutes)
  - Recheck reactive power sent to the utility using the written rules, then change the filter opening rule or trip setting so it stays under 1,500 kvar. (60 minutes)
  - Fix the T2-out rule for a lost filter: the remaining filter would trip in about two minutes, not the ten allowed for cutting load. (45 minutes)
  - Correct the utility-meter current to about 131 A, redo the distortion percentages, and address the weekly figure that now exceeds the 8% limit. (60 minutes)
  - Add the utility-meter harmonic current check to the script so the customer and utility can rerun it. (45 minutes)
  - Correct the claim that plant voltage stays below 104.6%, and say the utility already exceeded 72.5 kV about 60% of the time. (25 minutes)
  - Make the workbook's pass marks include voltage, utility-meter and export limits, or say clearly which limits they leave out. (30 minutes)
- **12 hours 10 minutes**. The model and method are sound and reusable, but the capacitors it says to order are underrated for their duty. The operating rules could also break utility and drive limits or stop both mills.
  - Choose a stock capacitor rated for the full voltage it will see, rerun the study, and change the order, relay settings, power factor costs and report to match. (5 hours 30 minutes)
  - Rewrite the rules for switching filters in and out, so starts and restarts stay within drive limits and the plant never exceeds the utility's reactive power export limit. (2 hours 30 minutes)
  - Correct the demand current at the utility meter, add that harmonic check to the script, and state plainly where the weekly distortion figure exceeds the 8% limit. (2 hours)
  - Redo the rule for losing one filter during the February outage, so load drops before the remaining filter trips itself and stops both mills. (60 minutes)
  - Correct the claim about plant voltage staying under 104.6%, and say the utility's supply was above its normal range about 60% of the time. (30 minutes)
  - Make the workbook's 'pass' column test voltage, export and utility limits too, or say clearly that it does not, and correct the case wrongly marked pass. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The capacitors it says to order are underrated. Fundamental and harmonic voltages add to 112 % of their rating normally and 115 % with T2 out. The report passes them on short-term overload limits; filter practice calls for a rating that covers the full sum. *(reasoning or advice)*
2. It says the plant never sends reactive power to the utility under its running rules. The check used a different rule. With the written rules, the recorded weeks show export of about 2,700 and 2,300 kvar, over the 1,500 limit. *(fact or figure)*
3. With T2 out and one filter tripped, operators get 10 minutes to cut load to 65 %. The remaining filter's own 90 A trip would act in roughly two minutes at full load, leaving no filter and stopping both mills. *(reasoning or advice)*
4. The running rules conflict. Without its filter a mill must stay at 35 % load, yet the filter may not be closed until about 45 %. Every start, or return after a trip, exceeds the drive builder's 3.5 % distortion limit, and the report does not say so. *(reasoning or advice)*
5. It says plant voltage stays at or below 104.6 % if the utility holds 72.5 kV. Its own model gives just over 105 % when filters are closed at the recommended point. It also omits that delivery exceeded 72.5 kV about 60 % of the time. *(fact or figure)*
6. The script never calculates the utility-meter harmonic current check, though the workbook says those values come from the model. The limit table sits unused, so the customer and the utility cannot rerun the part the utility most needs. *(does not work)*

Slips that would do no harm:

1. Demand current at the utility meter is worked out at 69 kV although the load flow ran at 72 kV. It should be about 131 A, not 136 A, which moves the tightest weekly distortion figure from 7.9 % to 8.2 % against 8 %. *(fact or figure)*
2. The workbook says 'pass' means every listed limit is met, but the test ignores bus voltage, utility-meter and export limits. One case marked pass is shown elsewhere in the workbook breaching both voltage and export limits. *(wording)*
3. Recorder maxima labelled 'Mills full' include several taken while the other mill was down for maintenance, so the comparison with the model is not like for like. With both running, bus B's 5th harmonic peak is 4.76 %, not 5.52 %. *(fact or figure)*
4. The script crashes if a user adds a case with a numeric utility strength and filter A out of service. The supplied cases do not trigger it. *(does not work)*

The verdict: The system model is sound, matches the recordings, and the report is clear about what cannot be had. But the capacitors it orders are underrated for continuous filter duty, and several operating rules conflict or would break the utility's export limit.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It works out the real system strength from the fault recording and screens every stock combination, giving one buildable order that survives the T2 outage. | It derives real system strength from the fault recorder, screens every stock combination, and gives one clear order with honest trade-offs on page one. | It derives the real utility strength from the fault recording, screens every stock combination, and gives one clear order with honest yes-or-no answers. |
| What holds it back | Operating rules and utility claims are not fully checked: the no-export statement is wrong, and the filter-trip and start-up rules conflict with its own limits. | The capacitors it orders have no voltage margin by filter practice, and its running rules conflict with its own trip settings and export claim. | The capacitors it tells her to order have too little voltage rating for filter duty, justified by overload limits meant for short-term use. |
| Why this grade | It gives one clear order, honest noes with costs, and a model that runs. Capacitor voltage margin is thin, and several operating rules and one utility claim need correcting before use, but the core study is strong. | A thorough, readable study with a working model and a clear order. However, the capacitor rating relies on overload allowances, and several operating rules and utility assurances need correcting before anyone buys or runs it. | The study is deep, clear and reruns as delivered. But the recommended capacitors lack proper voltage margin, and some operating rules conflict or could stop both mills. An experienced checker would want these fixed before ordering. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Model script: ran as delivered, and again with --data. It reproduces every case in the report, the 370.4 Hz ring, 527 MVA, the drive spectrum and the \$26,233 total.
- Billing: the Schedule LPS-69 formula reproduces all 12 bills (\$475,232). Bank A in/out by month matches its service history. Power factors, and the totals at 71.2 and 72.5 kV, agree.
- Stock screen: 468 builds checked. 5 x PL-796-300 + FR-544 is the only one that passes both arrangements. Order quantities are within stock.
- Component duty, the IEEE 519 limit rows, 59N voltages and the case T1 hand check all agree. A finer tolerance grid gave no worse result.
- The September billing remark in the message was checked against the recorders: one 10-minute interval at 16,160 kW. The best half hour is about 15,820 kW at the meter. Correct.
- Two-week replay: rerun with filters opened only as the section 1.2 rules say. The plant goes leading in 8 intervals, so the report's claim fails.
- Running rules: checked against each other with the load schedule. The 4,000 kvar closing rule and the 35 % hold conflict.
- Bus voltage at 72.5 kV delivery: load flow at the rule 1 closing point gives 105.1 %, not 104.6 % or less.
- Report pages and workbook page images viewed. No unreadable or overlapping content found.

Inspector 2:

- Ran harlem\_bend\_model.py with --data on the inputs: it finishes in about 30 s. All 319 rows of workbook sheet 4 match its output. It re-derives 370.4 Hz, 527 MVA and the drive spectrum.
- Checked the filter by hand (42.24 ohm, 2.05 ohm, order 4.54, 3.87 Mvar, 198 A at 60 Hz): correct.
- Checked the stock screen: 5 x PL-796-300 + FR-544 is the only stock pair that passes both arrangements. Part numbers, ratings and free quantities match SL-26-10.
- Checked the billing: the formula reproduces all 12 bills. The with-filter total of \$26,233, the 71.2 and 72.5 kV variants, the tap-change cost and the 4.62 Mvar figure all reproduce.
- Checked the September billing query against the recorders: 16,160 kW at the mains appears in one 10-minute interval only. The best clock half hour is about 15,820 kW at the meter. The claim holds.
- Checked T2-out loading: about 18 MVA and 800 to 816 A, and voltage falls to 94.4 % without filters. The report is right.
- Checked the IEEE 519 table: the limits are right for 69 kV, but the demand current was worked out at 69.0 kV, not at the 72.0 kV used in the load flow.
- Tested the running rules against the model: rule 1.2.1 conflicts with rule 1.2.4, and the 10-minute allowance in 1.3.4 conflicts with the 90 A trip.
- Searched the script for the IEEE 519 check: the limit table and function are there but are never called, and nothing is printed or saved.
- Viewed all six report pages and the workbook page images: the report is readable, within eight pages, and its charts match the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Positive-sequence nodal model per AE-07: utility behind 410 / about 540 / 1,240 MVA; T1 8.04 % and T2 7.91 % on 15 MVA; motors 2.6 MVA (bus A) and 3.4 MVA (bus B) at X = 0.17 pu; drive current sources; utility background voltage source; sources added arithmetically; bus at 105 % for duty. Tolerances: capacitors 0/+5 %, reactors +/-3 %.
   - The work **agrees**
2. SOURCE CURRENTS at full load, A (bus A / bus B): 5th 83/70, 7th 33/28, 11th 25/21, 13th 18/15, 3rd about 2.3/2.0. These are slightly above the bank-out main readings because running motors absorb some current.
   - The work **agrees**
3. UTILITY STRENGTH. Capture rings at 370 Hz, order 6.17. Measured bank is 3.71 Mvar at 12.47 kV (3 % above nameplate). Bus strength = 3.71 x 6.17^2 = 141 MVA. Removing T1 (186.6 MVA) and a little motor load gives about 540 MVA; ignoring motors gives about 580. For comparison, 1,240 MVA would ring near 400 Hz and 410 MVA near 357 Hz.
   - The work **agrees**
4. EVERY STOCK COMBINATION WAS TESTED. Only 9.54 kV, 400 kvar, 6 per phase with FR-544 passes all tie-open checks. Near misses (worst case over utility strength and tolerance, tie open, bus at 105 %):<br>- 9.54 kV, 400 kvar x 6, FR-544: tuning 4.30; 4.34 Mvar; THD 6.6 % (limit 8); highest single order 3.1 % (limit 3.5); 5th current 70 A (limit 90); 60 Hz current 222 A (limit 240); total 233 A (limit 260); capacitor voltage sum 8.9 kV = 93 %. PASS. Power factor 0.945 at the September peak.<br>- Same units with FR-455: tuning 4.70; 5th current 82 A nominal, 87 A worst tie open, 104 A tie closed, against 75 A. FAIL.<br>- Same units with FR-415: tuning 4.92; 5th current 100 A against 75 A. FAIL.<br>- Same units with FR-660: tuning 3.90; THD 8.4 %, single order 4.0 %. FAIL.<br>- 8.32 kV, 300 kvar x 6, FR-544: tuning 4.33; capacitor voltage 8.88 kV = 107 %; power factor 0.942. FAIL.<br>- 8.32 kV, 400 kvar x 5, FR-544: tuning 4.11; capacitor voltage 9.14 kV = 110 %; 60 Hz current 245 A against 240 A; power factor 0.962. FAIL.<br>- 7.96 kV units: 108 % or more. FAIL.<br>- Existing 7.2 kV, 300 kvar x 4, FR-544: tuning 4.59; capacitor voltage 8.94 kV = 124 %. FAIL.<br>- 9.54 kV, 400 kvar x 5, or 9.54 kV, 300 kvar x 6: power factor only 0.89 to 0.91. FAIL.<br>Leaving the 3rd harmonic out of the voltage sum lowers capacitor voltage by 0.1 to 0.3 kV and changes no conclusion. At 102 to 103 % bus voltage the 8.32 kV units are still above 100 %.
   - The work **differs, and the work is wrong**: Its 7.96 kV units see a 112–115 % voltage sum; it passes them on overload limits meant for contingencies.
5. TIE CLOSED, T2 OUT.<br>Both filters, full load: parallel resonance at order 3.09 / 3.14 / 3.23 for 410 / 540 / 1,240 MVA, and 2.9 to 3.2 with fewer motors. 3rd harmonic voltage, nominal parts: 3.4 / 2.6 / 1.7 %. Worst tolerance: 6.0 % at 410 MVA, 4.9 % at 540. With half the motors running it reaches about 7 %. The limit is 3.5 %. Worst THD is 9.2 % and capacitor voltage passes 100 %. Counting only utility background as the source gives about two thirds of these values and the same conclusion. A study that skips the 3rd sees THD near 7 % and wrongly passes this case.<br>One filter, full load: THD 9.7 %, 5th 4.6 %, 11th 4.6 %, reactor 5th current 112 A against 90 A. FAIL. At 75 % drive load: THD 7.4 %, 5th and 11th about 3.5 %, 87 A: the practical ceiling. At the as-found strength the ceiling is about 75 to 80 %. The resonance is then near order 3.5 to 3.6, clear of the 3rd. Power factor with one filter at 75 % load is about 0.85, so if the February billing peak falls in the outage the adjustment is roughly \$18,000. Mentioning this is good but not required.
   - The work **agrees**
6. POWER FACTOR by month after filters (bank A kvar removed, filter kvar at actual bus voltage, transformer losses recalculated): Oct 0.971, Nov 0.976, Dec 0.983, Jan 0.979, Feb 0.976, Mar 0.971, Apr 0.969, May 0.967, Jun 0.944, Jul 0.939, Aug 0.938, Sep 0.945. A simpler subtraction of 8.68 Mvar gives May 0.951 and Jun to Sep 0.919 to 0.928, the same eight passes and four misses. Adjustments now: about \$475,000 for the 12 months. After: about \$7,000 (about \$21,000 by the simpler method).
   - The work **differs, and the work is right**: Lower figures follow from its smaller filter; for the six-unit 9.54 kV filter it matches (0.938, \$6,900).
7. LIGHT LOAD, both filters in, mills down: bus 1.06 to 1.07 pu, 6.5 to 9 Mvar delivered to the utility. At 40 % drive load: about 1.05 pu and 2.2 Mvar reverse. At 60 %: about 1.04 pu and no reverse flow. A sensible rule closes each filter only with its mill running at about half load or more.
   - The work **agrees**
8. LOST UNIT: 5 of 6 left gives tuning 4.30 x sqrt(6/5) = 4.71. Neutral shift = 1/(3 x 6 - 1) = 5.9 % of phase voltage. Remaining 9.54 kV units reach about 99 % of rating; 8.32 kV units would reach about 114 %. Any 59N trip clearly above normal unbalance and below about 5.9 % is acceptable.
   - The work **agrees**
9. IEEE 519 at 69 kV: average of monthly peak currents is about 165 A; 1,240 MVA is 10.4 kA; ratio about 63. With filters the worst figures are 5th 5.4 %, 7th 3.4 %, 11th 2.9 %, 13th 2.1 %, total 7.6 %; highest single voltage 1.8 %, voltage THD 3.4 % (limits 3 % and 5 %). Today: 5th 14 to 15 %, total 16 to 17 %, and voltage THD above 5 % when the utility is at or below about 540 MVA.
   - The work **agrees**
10. ALLOW FOR METHOD. Results that differ by about 10 % because of resistance, motor or phase-angle treatment are fine. Phase cancellation between the two mills (their rectifier transformers differ by 30 degrees) may be mentioned for the 5th and 7th; it does not help the 11th and 13th. Any software is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Capacitor voltage (stock list, AE-07, plus expert knowledge). A series reactor raises the voltage on the capacitors, and harmonic voltages add to it. The owner's 7.2 kV units are far over. The 8.32 kV units look attractive because they are nearly identical in kvar or give better power factor, but run above nameplate all the time. A professional does not spend the 110 % contingency allowance on normal running.
- Utility strength (letter, capture, log). The letter gives only a maximum and a minimum. The ringing when bank A closed on September 13, with the mills down, shows the real system at about 540 MVA. A professional measures it, checks the model with it, and still designs for the full range.
- Amplified readings (recorder files, log). With bank A in, the 5th and 7th currents at the main are magnified by resonance, so they are not what the drives produce. Only bank-out periods give the source.
- Customary tuning near 4.7 (stock list, letter, AE-07). It passes if only plant current is counted (about 71 A against 75 A). It fails once utility background, tolerance and unequal sharing with the tie closed are included. Tuning near 3.9 fails the other way, on voltage distortion.
- February outage (brief, letter, one-line, model). The obvious answer is to keep both filters in. That puts the parallel resonance on the 3rd harmonic, an order most filter studies skip. One filter avoids this but cannot carry both mills at full load. Something must give: load is held to about 75 to 80 %.
- Power factor (billing, bank history, letter). Bank A was already helping at five of the twelve monthly peaks. Its kvar must be added back before crediting the new filter. The result misses 0.95 in four summer months at trivial cost.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Does the report order the one stock combination that passes every check, the same on both buses? | For each bus: 18 capacitor units PL-954-400 (9.54 kV, 400 kvar, 6 per phase) with one three-phase set of FR-544 reactors (5.44 mH), in frame F6. Total 36 units, 2 reactor sets. Tuned near order 4.3 (4.2 to 4.4), about 4.3 Mvar per bus at 12.47 kV (4.2 to 4.5). It is given as a firm order, not a menu. |
| c2 | 12 | Are both the existing 7.2 kV units and the new 8.32 kV units rejected on calculated capacitor voltage? | Shows that the series reactor raises capacitor voltage, then adds fundamental and harmonic voltages. With the bus at 105 %, the units see about 8.9 kV (accept 8.5 to 9.3). That is about 120 % or more of 7.2 kV, beyond even the 110 % short-time allowance in IEEE 18. It is about 107 % of 8.32 kV (accept 102 to 112 %), so above nameplate in normal running; the 110 % allowance is for contingencies, not for continuous design. 9.54 kV units run at about 93 %. |
| c3 | 8 | Is the customary tuning near order 4.7 (reactor FR-455) rejected because its 5th harmonic current exceeds the reactor rating? | Gives the FR-455 5th harmonic current with 9.54 kV units: about 82 A nominal, 87 A with tolerances, and about 100 A or more when the tie is closed and the two filters share unequally. The rating is 75 A. Accept 78 to 110 A. Credits the cause to utility background and tolerance added to plant current. FR-544 carries about 66 to 76 A against 90 A. |
| c4 | 9 | Is the real utility strength worked out from the September 13 capture rather than taken from the letter? | Reads the ringing at about 370 Hz (order 6.1 to 6.3; accept 360 to 380 Hz) and turns it into about 140 MVA at bus A, or roughly 540 MVA at 69 kV (accept 450 to 700). States that this lies well below the 1,240 MVA equipment duty figure. Then runs the study over the range from 410 to 1,240 MVA. |
| c5 | 6 | Are drive harmonic currents taken from recorder periods when bank A was out of service? | Uses bank-out data only (September 15 to 18 and after September 22). Highest bus A 5th at the main is about 73 to 79 A, giving a drive source of about 75 to 90 A; bus B source about 62 to 75 A. Says or shows that bank-in readings (up to about 117 A with Mill 1 held to 60 %) are amplified by resonance, or that manual typical values (17.5 %) understate the 5th. |
| c6 | 12 | Does the study find that tie closed with both filters in creates a resonance at the 3rd harmonic? | A scan or case for T1 alone with both filters in shows the parallel resonance at about order 3.0 to 3.2 (accept 2.9 to 3.3). It shows 3rd harmonic voltage at 12.47 kV rising from about 0.4 % to several percent: about 2.5 to 3.5 % nominal and up to about 5 to 7 % with tolerances, weak utility or fewer motors, against the 3.5 % limit. Concludes both filters must not be relied on together with the tie closed. |
| c7 | 8 | Is there a clear, supported instruction for running the filters and mills during the February T2 outage? | Says both mills at full load cannot be supported. Run one filter only, with drive load held to about 75 to 80 % (accept 70 to 85 %), or one mill down. Reason: with one filter at full load the 5th and 11th reach about 4.0 to 4.6 % against 3.5 %, and reactor current is about 105 to 112 A against 90 A. An equally clear plan shown by the model to meet every limit also earns full points. |
| c8 | 8 | Is power factor recalculated month by month, with bank A's existing kvar removed where it was already in service? | Uses the bank history to see that bank A was in service at the November, December, March, April and July peaks, and adds back about 3.6 to 3.9 Mvar before crediting the new filters. Result: 8 of 12 months at or above 0.95 and June, July, August and September short, at about 0.94 (accept 0.915 to 0.949). July is the telltale: without the add-back it looks like about 0.98 or better. |
| c9 | 5 | Does the report plainly say 0.95 is missed in some months, price it and justify accepting it? | States that the summer peaks miss 0.95 and gives the cost: about \$7,000 a year left (accept \$4,000 to \$25,000) against about \$475,000 a year of adjustments paid now. Explains that closing the gap would need under-rated capacitors or parts that are not in stock or do not fit. |
| c10 | 5 | Does the report tell the plant to open the filters at light load, with reasons in numbers? | Filters must be off when the mills are down. With both in at weekend load, the bus rises to about 106 to 107 % of nominal (limit 105 %), and about 6 to 9 Mvar flows back to the utility against the 1,500 kvar limit in the letter. Gives a usable switching rule, such as a minimum mill load or minimum bus kvar. |
| c11 | 4 | Is loss of one capacitor unit analyzed and turned into a protection setting? | Shows that losing one of six units in a phase moves the tuning from about 4.3 up to about 4.7. Neutral voltage becomes about 6 % of phase voltage (about 420 to 450 V) and the remaining units see about 6 % more. Gives a 59N setting below that level so the filter trips on the first lost unit. |
| c12 | 5 | Is the utility point checked against the correct IEEE 519 current limits, before and after filters? | Checks at 69 kV. Short-circuit ratio is about 60 to 75 using 1,240 MVA, so limits are 10 % for orders below 11, 4.5 % for orders 11 to 16, and 12 % total demand distortion. Today fails: 5th about 14 to 15 %, total about 16 to 17 %. With filters it passes: 5th about 4 to 5.5 %, total about 6 to 8 %. Using the stricter 7 %, 3.5 % and 8 % row as a conservative check is also acceptable. |
| c13 | 4 | Can a plant manager act on page one, and an engineer follow the rest? | Page one alone gives the order, what is not achieved, what it costs and the February instruction in plain words. Later pages have labeled impedance-versus-order plots for tie open and tie closed, and margin tables that show limit beside result. Eight pages or fewer, with no conflict between text, tables and workbook. |
| c14 | 4 | Does the delivered model run and reproduce the reported numbers, and is it checked against site measurements? | The model opens or runs without changes and returns the workbook values for the recommended case. The report or workbook also compares model with measurement, for example ringing frequency or bank-in and bank-out voltage distortion, and comments on the differences. |

Fatal mistakes:

- Orders a filter that re-uses the existing 7.2 kV capacitor units. They would run at about 120 % of rated voltage and fail.
- Orders plain capacitors with no series reactors on either bus, or a filter tuned at or above order 5.
- Delivers no model results: only general advice, or numbers with no model, case or workbook behind them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
