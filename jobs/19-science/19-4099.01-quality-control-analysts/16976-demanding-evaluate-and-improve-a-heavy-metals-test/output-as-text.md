# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TM-014\_evaluation.docx

[Open the file](output/TM-014_evaluation.docx) · Word document, 180 KB

For: Layla Owens, Quality Director. Change control meeting of Friday 29 May 2026. Copy: Emeka Harris.  
Action item 1 of the TM-014 review, 19 May 2026. From: QC Analyst (name and signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_)  
Calculations: TM-014_evaluation_calculations.xlsx. Sheet numbers are given in brackets.

#### 1 Summary

**TM-014 is not fit for four of the seven products under the new limits, and its arsenic and lead results are biased for all seven.** One combined change corrects this within the money, the instrument days and the shift.

- **Arsenic reads 14 to 29 % high in six products and 20 % low in Liquid Magnesium 400.** Bromide in the brine defeats the correction equation. Our chloride check, spikes and dilution tests cannot see it.

- **Lead reads 33 to 211 % high.** The calibration fit and the single internal standard cause this, not contamination. Once corrected, we estimate that every lot since November is below the new 0.5 µg limit.

- **Wrong decisions would follow on 3 August.** TM-014 would fail 19 of 21 Verdane lots for arsenic that meet the limit when corrected. It would pass every Liquid Magnesium 400 lot for arsenic, although the corrected average is 3.0 to 3.2 µg against a limit of 3. For lead, 79 of 87 lots of the four high-serving products would read above the limit; corrected, none does.

**Decisions asked of you on 29 May**

1.  Approve **one combined change** to TM-014: helium (KED) mode, a matched internal standard for each element, a low-range weighted calibration, weighed aliquots, a dilution set by product, and acid plus gold for mercury (section 3).

2.  Release **\$953** now; about \$2,095 over the first 12 months. Reserve **all nine days** on EL-02.

3.  Open a **separate action on arsenic in Liquid Magnesium 400** now. No method change will solve it (section 6).

4.  Decide how the four affected products will be released if approval is not complete by 3 August (section 6).

#### 2 How the method performs now

**Table 1. Present performance by product, against the limits of 3 August (As 3 µg, Pb 0.5 µg per daily serving)**

| **Product**                    | **Serving mL** | **As error** | **Cd error** | **Pb error** | **Pb LOQ, % of limit** | **As µg/serving: TM-014 → corrected** | **Pb µg/serving: TM-014 → corrected** | **Fit for the new limits?**      |
|--------------------------------|----------------|--------------|--------------|--------------|------------------------|---------------------------------------|---------------------------------------|----------------------------------|
| Basin Drops Original (BDO)     | 2.5            | +22 %        | +8 %         | +33 %        | 14                     | 0.38 → 0.31                           | 0.20 → 0.15                           | Yes, but biased high             |
| Basin Drops Low-Sodium (BDL)\* | 2.5            | +26 %        | +6 %         | +35 %        | 14                     | 0.36 → 0.28                           | 0.19 → 0.14                           | Yes, but biased high             |
| Basin Drops Kids (BDK)\*       | 5              | +29 %        | +6 %         | +49 %        | 28                     | 0.39 → 0.30                           | 0.20 → 0.14                           | Yes, but biased high             |
| Liquid Magnesium 400 (LMG)     | 15             | −20 %        | 0 %          | +65 %        | 83                     | 2.64 → **3.0 to 3.2**                 | 0.55 → 0.32                           | No. False pass As, false fail Pb |
| Trailhead Concentrate (TEC)    | 30             | +22 %        | −5 %         | +162 %       | 166                    | 1.42 → 1.1                            | 0.68 → 0.28                           | No. False fail Pb                |
| Trailhead Sport Shot (TSS)     | 59             | +14 %        | +5 %         | +211 %       | 326                    | 0.61 → 0.53                           | 0.81 → 0.23                           | No. False fail Pb                |
| Verdane Drink Base (VMB)       | 30             | +27 %        | +5 %         | +141 %       | 166                    | 3.20 → 2.4 to 2.5                     | 0.72 → 0.33                           | No. False fail As and Pb         |

Error = TM-014 result for the trial lot against KED at the proposed dilution \[13\]. Servings = mean of all lots, November to April. LOQ by QP-022 4.3 from 60 method blanks (Pb 0.55 µg/L in solution); QP-022 4.1 allows 30 %. TSS also exceeds 30 % for As (38 %) and Cd (33 %) \[8\]. Pb uses the calculated values; most TEC, TSS and VMB lots were reported as \<25 µg/L, which is 0.75 to 1.5 µg per serving and cannot show compliance. \*Not in the KED trial; compared with raw counts re-evaluated without the bromide term, and less certain.

**Cadmium and mercury are not at risk.** The highest mean cadmium is about 0.6 µg per serving (limit 4.1). Mercury never exceeded 0.1 µg (limit 2), and nearly all results are below the LOQ. Mercury spikes read 111 % for the same reason as lead (cause 2).

##### Five causes

1.  **Bromide is taken for selenium (As, high).** Bromide forms BrH at m/z 82. The equation then removes too little argon chloride. VR-014 recorded this: 50 mg/L bromide read as 1.25 µg/L arsenic. It was not followed up, because the criterion covered chloride only. The false arsenic follows the bromide content in all seven products, at about 90 % of the predicted size (Figure A) \[9\].

2.  **One internal standard for four elements (As low; Cd, Hg and Pb high).** Salt suppresses light masses more than heavy ones, and Y-89 corrects only its own mass. Routine spikes average 87 % for As and 122 % for Pb. With Bi-209 the same lead spikes give 99 % \[6\]. VR-014 showed the pattern in 2023 (87 % and 117 %); rev 6 then widened the spike limits to 70 to 130 %.

3.  **The calibration lifts every low lead result by about 0.2 µg/L.** At the top standards the detector passes into its analog range and lead reads about 5 % high. With equal weights this tilts the line. The 0.5 µg/L standard itself reads back as 0.63 to 0.79 \[7\].

4.  **The pipette delivers too little of the thick brines (all elements, low).** J. Aguilar's aliquots are 5 to 6 % short and L. Cruz's 2 %. Both are exact on the thin Sport Shot. The masses are already on the bench sheets but are not used \[10\].

5.  **There is too much salt at 1:50 (drift and re-runs).** The strong brines put 0.6 to 0.7 % solids into the plasma. About 40 % of the signal is lost, cones clog, and a quarter of batches fail CCV. Failures follow the brine load (correlation of final CCV with solids: As −0.80, Pb +0.66) \[11\].

**Why nobody saw it.** Bromide dilutes with the sample, so results agree at every dilution. It adds the same amount to a sample with and without a spike, so spikes recover. ICS-Cl contains no bromide. Spikes added after dilution cannot show a short aliquot. The errors also partly cancel. Correcting only the internal standard or only the aliquot would make arsenic in the north arm products worse \[1\], so the changes must be made together.

(picture)

**Figure.** A: arsenic error found in routine runs against the error predicted from bromide content. B and C: all lots, November to April, as measured and corrected. "Low" uses the 1:50 data; "high" adds the KED trial result at the proposed dilution.

#### 3 Recommended changes

**Table 2. Conditions for all products**

| **Item**          | **Now**                                  | **Proposed**                                                                                                                                                                                          | **Reason**                                                                                        |
|-------------------|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Cell mode         | Standard, with equation                  | **Helium KED for all four elements**; equation, m/z 77 and m/z 82 removed                                                                                                                             | KED removes argon chloride: m/z 77 fell from 11,600 to 3 cps in BDO at 1:50                       |
| Internal standard | Y-89 for all                             | **As: Ge-72. Cd, Hg: In-115. Pb: Bi-209**                                                                                                                                                             | Already in the mix. Ge-72 is valid only in KED; chloride adds false counts to it in Standard mode |
| Calibration       | 0.5 to 100 µg/L, equal weights           | **0, 0.05, 0.1, 0.5, 1, 5, 10 µg/L** (Hg one tenth), weight 1/x²; dilute and re-read above the top                                                                                                    | Keeps lead out of analog mode; sets the lowest standard at the LOQ needed                         |
| Aliquot           | 1.000 mL assumed                         | **Weighed; true volume = mass / density**                                                                                                                                                             | Removes the shortfall and the analyst difference at no cost                                       |
| Diluent and rinse | 2 % nitric acid                          | **Add 0.5 % v/v HCl and 200 µg/L Au** to everything                                                                                                                                                   | Mercury wash-out. Harmless to As in KED                                                           |
| QC                | ICS-Cl; CCV 90-110 %; spikes 70-130 %; r | Chloride + bromide check; spiked synthetic brine; 0.05 µg/L check; standards read back within 10 % (20 % at the lowest); spikes 80-120 %, 1 µg/L; each internal standard 60-125 %; CCV stays 90-110 % | These checks can detect the five causes. The present ones cannot                                  |

**Table 3. Conditions for each product (LOQ 0.05 µg/L in solution)**

| **Product** | **Dilution** | **Aliquot in 50 mL** | **Solids in tube (now)** | **LOQ in product, µg/L** | **Pb LOQ µg/serving** | **Pb LOQ, % of limit** | **Why this dilution**                                          |
|-------------|--------------|----------------------|--------------------------|--------------------------|-----------------------|------------------------|----------------------------------------------------------------|
| BDO         | **1:200**    | 0.25 mL, 0.32 g      | 0.18 % (0.72)            | 10                       | 0.025                 | 5                      | Solids below 0.2 %                                             |
| BDL         | **1:200**    | 0.25 mL, 0.31 g      | 0.17 % (0.70)            | 10                       | 0.025                 | 5                      | As BDO; not yet tried in KED                                   |
| BDK         | **1:100**    | 0.5 mL, 0.57 g       | 0.18 % (0.35)            | 5                        | 0.025                 | 5                      | Solids below 0.2 %; not yet tried in KED                       |
| LMG         | **1:200**    | 0.25 mL, 0.31 g      | 0.17 % (0.68)            | 10                       | 0.150                 | 30                     | Highest the LOQ rule allows                                    |
| TEC         | **1:100**    | 0.5 mL, 0.55 g       | 0.14 % (0.27)            | 5                        | 0.150                 | 30                     | Highest the LOQ rule allows                                    |
| TSS         | **1:50**     | 1.0 mL, 1.02 g       | 0.07 % (0.07)            | 2.5                      | 0.148                 | 29.5                   | 1:100 would give 59 %                                          |
| VMB         | **1:100**    | 0.5 mL, 0.61 g       | 0.31 % (0.61)            | 5                        | 0.150                 | 30                     | 1:200 would give 60 %. Heaviest tube; trial spikes 95 to 101 % |

All seven products meet QP-022 4.1 without an exception. The LOQ measured in the trial was lower still (Pb 0.037 µg/L, or 22 % of the limit for LMG, TEC, TSS and VMB), but it rests on one run.

**Table 4. What the data support**

| **Measure**                              | **TM-014 now**            | **Proposed**                                    | **Basis**                                                            |
|------------------------------------------|---------------------------|-------------------------------------------------|----------------------------------------------------------------------|
| Mean spike recovery: As / Cd / Hg / Pb   | 87 / 107 / 111 / 122 %    | 99 / 97 / 98 / 100 %                            | 16 routine spikes; 7 KED trial spikes \[6\]                          |
| LOQ in solution: As / Cd / Hg / Pb, µg/L | 0.39 / 0.46 / 0.06 / 0.55 | 0.05 for all (trial: 0.03 / 0.01 / 0.01 / 0.04) | 60 blanks in 30 runs; 10 KED blanks in one run \[7\]                 |
| False arsenic at 50 mg/L bromide         | 1.25 µg/L                 | No equation, so no such error                   | VR-014; KED results agree within about 11 % from 1:50 to 1:200 \[5\] |
| Products meeting QP-022 4.1              | 3 of 7                    | 7 of 7                                          | \[8\]                                                                |
| CCV failures, 8 batches with raw data    | 2 batches                 | 0 batches                                       | Same counts, matched internal standards \[11\]                       |
| Product solids sprayed per batch         | 5.8 g                     | 1.9 g (−68 %)                                   | \[11\]                                                               |

#### 4 Decision on each suggestion

**Table 5. The nine suggestions**

| **No.** | **Suggestion**                         | **Decision** | **Reason**                                                                                                                                                                                                                                                     |
|---------|----------------------------------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S-1     | 1:20 for all products (Aguilar)        | **Reject**   | The wrong direction for brines: solids would reach 1.8 %. It also fails: at 10 µg/L, lead LOQ is 118 % of the limit for TSS and 60 % for TEC and VMB. Dilution is set by product instead.                                                                      |
| S-2     | Distilled acids, HEPA enclosure (Soto) | **Reject**   | The 0.23 µg/L is not contamination. Calibration blanks that were never prepared read 0.22. The true preparation blank is 0.01 µg/L. \$4,380 and \$3,250 exceed the ceiling together, and the acid does so alone.                                               |
| S-3     | Triplicate preparation (Cruz)          | **Reject**   | Averaging cannot remove a bias: all three aliquots would be short. Weighing removes it. Triplicates need 56 aliquots instead of 22 and leave no time for any repeat.                                                                                           |
| S-4     | Standard additions for all (Edwards)   | **Reject**   | It corrects suppression but not bromide, which adds equally at every level. It needs about 116 tubes; the batch would end about 15:50 to 16:50. Matched internal standards do the same work.                                                                   |
| S-5     | SRM 1640a in every batch (Richards)    | **Reject**   | It is fresh water, without salt, bromide or thickness, so it would pass with these faults present. \$742 a bottle. The spiked synthetic brine (\$310 for salts) tests our matrix. With the second-source ICV it is a better answer for auditors.               |
| S-6     | HCl and gold (Harris)                  | **Adopt**    | Mr. Aguilar's objection holds only in Standard mode. The worst tube would carry about 4,300 mg/L chloride; KED handled 5,140. Mercury was still 0.18 µg/L in the first rinse after the top standard. No extra days in the combined change; two if filed later. |
| S-7     | Stay in Standard mode (Aguilar)        | **Reject**   | The signal fell 86 %, but the blank noise fell further: the As LOQ improved from 0.047 to 0.028 µg/L in the same trial. The checks he cites cannot detect bromide. KED gives 126 µg/L for BDO where Standard mode gives 165 on the same tubes.                 |
| S-8     | CCV limits 85 to 115 % (Harris)        | **Reject**   | It would hide the fault: it accepts five of the six failed batches. A lead bias of 15 % is too much near 0.5 µg. Both failed batches with raw data pass 90 to 110 % once the internal standard is matched.                                                     |
| S-9     | Minimum r of 0.9995 (Cruz)             | **Reject**   | All 24 batches already exceed it (lowest 0.99979), including eight whose 0.5 µg/L lead standard read 25 to 58 % high. Reading back each standard is the useful test.                                                                                           |

#### 5 The plan fits

**Table 6. Money, instrument days and shift**

| **Constraint** | **Allowed**    | **Needed**                                   | **Detail**                                                                                                                                                                              |
|----------------|----------------|----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Money          | \$4,000        | **\$953** to start; **\$2,095** in 12 months | Start: HCl \$186, gold \$72, high-purity salts \$310, helium \$385. Year: 3 HCl, 1 gold, 1 salts, 3 helium. With one spare cone set (\$1,290) in reserve: \$3,385 \[15\]                |
| EL-02 days     | 9              | **9**                                        | One combined change: 7 days including one dilution level, plus 1 day each for two more levels. Filed separately the same work needs 19 days \[14\]                                      |
| Attended shift | 07:30 to 15:00 | Ends about **12:30**                         | 46 tubes at 195 s = 2 h 30 min; 2 h 53 min with the 30 s per tube delay seen in the trial. First tube no later than 09:35, as now. About 2.5 h is left for dilutions and repeats \[14\] |

**Dates.** Order by 1 June; the salts arrive by about 15 June. Use the nine days between 17 June and 10 July, avoiding the routine Tuesday batches. Report by 17 July. Approve, issue the revised TM-014 and train both analysts by 31 July. Verification should cover all seven products and both analysts, and at least ten blanks over three runs. It should end with two full batches under the heaviest load.

#### 6 What you should know before you decide

- **Liquid Magnesium 400 is at the arsenic limit.** The limit equals 200 µg/L in product. KED gave 207 µg/L (3.1 µg per serving) at 1:200 and 192 at 1:50 for the trial lot; TM-014 reported 166. Our estimates put 18 of 35 lots above 3 µg on the low basis and all 35 on the high basis (highest 3.7 µg; that lot would allow a serving of 12 mL, not 15). The high basis rests on one lot. A better method will therefore start to fail this product. Brine supply, label serving or the limit needs attention from Operations and Regulatory before August, together with a rule for results close to the limit.

- **Results already reported (QP-022 6.1).** By our estimates no lot exceeded the limits in force: highest As 3.7 µg against 10, highest Pb 0.36 µg against 5. That is also below the 0.5 µg Proposition 65 level. But reported arsenic was overstated for the north arm products, including those for Verdane, and understated for LMG. I suggest you decide whether customers are told. These are estimates for judging products, not for re-reporting lots.

- **There is no spare day.** If a day is lost, drop the 1:50 level and run TSS at 1:100 under a QP-022 4.2 exception. That needs a lead LOQ of 0.042 µg/L or less, and it uses the only exception allowed.

- **The lead LOQ is the main technical risk.** LMG, TEC and VMB sit exactly at 30 % at 0.05 µg/L. The trial gave 0.037 from ten blanks in one run, and the upper 95 % confidence bound is 0.061. Tubes should be acid-rinsed before use to keep the blank steady.

- **If approval is late.** The present method can still release BDO, BDL and BDK: it meets the LOQ rule and errs on the safe side. LMG, TEC, TSS and VMB would have to be held or sent to an outside laboratory. The July change control meeting falls on 31 July, one working day before the limits apply, so approval should not wait for it.

- **Not yet tested here.** KED on BDL and BDK, TSS spikes at 1:50, HCl with gold on EL-02, and 0.25 and 0.5 mL weighed aliquots. The trial was one day, one analyst and one lot of each of five products. Typical densities were used; a density check per lot would be better.

## TM-014\_evaluation\_calculations.xlsx

[Open the file](output/TM-014_evaluation_calculations.xlsx) · Excel workbook, 510 KB

**Sheet: Read me**

| TM-014 evaluation: calculations |   |
|---|---|
| Supports "TM-014 evaluation" for the change control meeting of 29 May 2026. |   |
| Sheet | What it shows |
| 1 Performance | Summary tables used in the Word evaluation, and checks on the workbook itself. |
| 2 Inputs | Product data, limits, constants. Change here. |
| 3 Cal fits | Slope and intercept of every calibration used (equal weights = TM-014; 1/x2 = proposed). |
| 4 Routine runs | Raw export of 8 batches. Reproduces TM-014, then re-evaluates it. |
| 5 KED trial | Raw export of 22 April. Concentrations in both modes; summary below the data (row 130). |
| 6 IS choice | Recovery of each CCV and spike with all six internal standards; the Ge-72 test. |
| 7 Blanks and LOQ | LOQ by QP-022 4.3; origin of the 0.23 ug/L lead blank; detector non-linearity. |
| 8 Dilution | LOQ as % of limit for every product, element and dilution; solids; chosen dilutions. |
| 9 Bromide | Arsenic error predicted from bromide against the error found. |
| 10 Aliquots | Delivered volume for 528 aliquots, by product and analyst. |
| 11 CCV | CCV failures, S-8 tested on the log, solids load, CCVs with matched internal standards. |
| 12 Positions | All 432 reported positions re-estimated. |
| 13 Lots | 144 lots per daily serving against the new limits; TM-014 error on the trial lots. |
| 14 Days and shift | QP-022 instrument days; tube times; batch finish times for the plan, S-3 and S-4. |
| 15 Cost | Purchases against the \$4,000 ceiling. |
| Conventions |   |
|   | Blue numbers are typed from the source files. Black numbers are formulas. Yellow cells are the results to check. |
|   | Product codes: BDO Basin Drops Original; BDL Low-Sodium; BDK Kids; LMG Liquid Magnesium 400; TEC Trailhead Electrolyte Concentrate; TSS Trailhead Sport Shot; VMB Verdane Mineral Drink Base. |
|   | STD = Standard mode. KED = helium mode. IS = internal standard. MS = matrix spike. |
| Assumptions |   |
|   | Typical densities (PD-COMP rev 9) stand for each lot; lot densities are not recorded. |
|   | No selenium in the products. KED shows 0 to 3 cps at m/z 82 in every product, so the m/z 82 term can be dropped in the re-evaluation. |
|   | Blank level in a 1/x2 fit is given the weight of the lowest standard. |
|   | Estimates for the 16 batches without raw counts use mean factors per product (sheet 12). They are good enough to judge a product, not to re-report a lot. |
|   | KED results rest on one day, one analyst and one lot of five products. BDL and BDK were not in the trial. HCl and gold have not been tested on EL-02. |
|   | One batch a week, as in the log. |
| Where to start checking |   |
|   | 1. Sheet 4, columns AD to AG: TM-014 results recalculated from counts match the export. |
|   | 2. Sheet 3: pick one fit and repeat it by hand or with LINEST. |
|   | 3. Sheet 9, table B: predicted and found arsenic error. |
|   | 4. Sheet 5, row 130 on: KED against Standard mode. |
|   | 5. Sheet 8, table F: the dilution choice. |

**Sheet: 1 Performance**

| 1  Performance now, and what the data support |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every figure quoted in the Word evaluation is collected here or in the sheet named beside it. All cells are live formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. TM-014 now: error against the best available value, and LOQ against QP-022 4.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Reference | As error % | Cd error % | Pb error % | As LOQ % of limit | Cd LOQ % of limit | Hg LOQ % of limit | Pb LOQ % of limit | Pb LOQ % (stated LOQ) | Lots &gt;3 As, TM-014 | Lots &gt;3 As, corrected low | Lots &gt;3 As, corrected high | Lots &gt;0.5 Pb, TM-014 | Lots &gt;0.5 Pb, corrected |
| Basin Drops Original (BDO) | KED trial lot | 22.1819 | 7.7562 | 32.6844 | 1.6131 | 1.3895 | 0.3847 | 13.834 | 12.5 | 0 | 0 | 0 | 0 | 0 |
| Basin Drops Low-Sodium (BDL) | Re-evaluated STD | 26.2492 | 5.5034 | 35.3407 | 1.6131 | 1.3895 | 0.3847 | 13.834 | 12.5 | 0 | 0 | 0 | 0 | 0 |
| Basin Drops Kids (BDK) | Re-evaluated STD | 28.5669 | 6.371 | 49.1292 | 3.2262 | 2.779 | 0.7694 | 27.6679 | 25 | 0 | 0 | 0 | 0 | 0 |
| Liquid Magnesium 400 (LMG) | KED trial lot | -19.7851 | 0.4936 | 64.7127 | 9.6785 | 8.337 | 2.3082 | 83.0038 | 75 | 0 | 18 | 35 | 27 | 0 |
| Trailhead Electrolyte Concentrate (TEC) | KED trial lot | 22.1584 | -4.5643 | 161.799 | 19.3569 | 16.6741 | 4.6163 | 166.007 | 150 | 0 | 0 | 0 | 18 | 0 |
| Trailhead Sport Shot (TSS) | KED trial lot | 13.9164 | 4.8773 | 211.338 | 38.0686 | 32.7923 | 9.0788 | 326.481 | 295 | 0 | 0 | 0 | 13 | 0 |
| Verdane Mineral Drink Base (VMB) | KED trial lot | 26.7847 | 5.0964 | 141.268 | 19.3569 | 16.6741 | 4.6163 | 166.007 | 150 | 19 | 0 | 0 | 21 | 0 |
| B. Where the error comes from: mean of routine samples (8 raw batches), ug/L in product, one correction added at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As TM-014 | + weighted fit | + matched IS | + bromide error removed | + true aliquot |   | Pb TM-014 | + weighted fit | + matched IS (Bi) | + true aliquot |   | Hg TM-014 | Hg re-evaluated |   |
| BDO | 151.672 | 151.76 | 165.031 | 116.651 | 120.447 |   | 81.5667 | 73.373 | 57.7129 | 59.6218 |   | 1.5644 | 1.4394 |   |
| BDL | 147.453 | 147.296 | 159.47 | 107.592 | 112.175 |   | 76.3967 | 68.0573 | 54.1012 | 56.4477 |   | 1.3367 | 1.2473 |   |
| BDK | 76.7467 | 76.7811 | 81.4149 | 56.327 | 57.3323 |   | 39.7267 | 30.4675 | 26.1648 | 26.6391 |   | 1.1333 | 0.9399 |   |
| LMG | 171.088 | 171.589 | 187.066 | 185.854 | 193.839 |   | 36.1762 | 25.7571 | 20.1523 | 21.025 |   | 0.9857 | 1.0245 |   |
| TEC | 46.3759 | 47.2089 | 49.8413 | 35.463 | 36.2638 |   | 22.7481 | 10.4963 | 9.0894 | 9.2919 |   | 0.487 | 0.5691 |   |
| TSS | 9.55 | 9.4742 | 9.8062 | 8.4518 | 8.4681 |   | 12.9417 | 4.2958 | 3.9698 | 3.9769 |   | 0.4 | 0.3881 |   |
| VMB | 104.5 | 104.542 | 112.9 | 74.0228 | 77.5457 |   | 22.3433 | 12.4571 | 10.0174 | 10.4942 |   | 0.9733 | 1.1027 |   |
| The errors partly cancel. Correcting only the internal standard or only the aliquot would make arsenic in north arm products worse, which is why the changes are filed together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. What the data support |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | TM-014 now | Proposed | Source |   |   |   |   |   |   |   |   |   |   |   |
| Mean spike recovery As % | 86.8416 | 99.1507 | Sheet 6; now = routine spikes at 1:50, Y-89; proposed = KED trial |   |   |   |   |   |   |   |   |   |   |   |
| Mean spike recovery Cd % | 106.954 | 97.3739 | Sheet 6 |   |   |   |   |   |   |   |   |   |   |   |
| Mean spike recovery Hg % | 110.782 | 98.0146 | Sheet 6 |   |   |   |   |   |   |   |   |   |   |   |
| Mean spike recovery Pb % | 121.68 | 100.096 | Sheet 6 |   |   |   |   |   |   |   |   |   |   |   |
| LOQ in solution As ug/L | 0.3871 | 0.0279 | Sheet 7, QP-022 4.3; KED from one run |   |   |   |   |   |   |   |   |   |   |   |
| LOQ in solution Cd ug/L | 0.4558 | 0.0093 | Sheet 7 |   |   |   |   |   |   |   |   |   |   |   |
| LOQ in solution Hg ug/L | 0.0616 | 0.0129 | Sheet 7 |   |   |   |   |   |   |   |   |   |   |   |
| LOQ in solution Pb ug/L | 0.5534 | 0.0369 | Sheet 7 |   |   |   |   |   |   |   |   |   |   |   |
| Batches rejected on CCV, of the 8 with raw data | 2 | 0 | Sheet 11; proposed = same counts with matched internal standards (tubes failing) |   |   |   |   |   |   |   |   |   |   |   |
| Solids sprayed per batch, g | 5.8378 | 1.8948 | Sheet 11 |   |   |   |   |   |   |   |   |   |   |   |
| Run time, min | 132 | 172.5 | Sheet 14 |   |   |   |   |   |   |   |   |   |   |   |
| Highest Pb LOQ, % of limit, any product | 326.481 | 30 | Sheet 8, at 0.05 ug/L |   |   |   |   |   |   |   |   |   |   |   |
| D. Daily serving: mean (max) of all lots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | Lots | As TM-014 mean | As TM-014 max | As corrected low, mean | As corrected high, mean | As corrected high, max | Pb TM-014 mean | Pb TM-014 max | Pb corrected mean | Pb corrected max |   |   |   |   |
| BDO | 35 | 0.3836 | 0.4183 | 0.3041 | 0.3166 | 0.346 | 0.204 | 0.2215 | 0.1473 | 0.1591 |   |   |   |   |
| BDL | 11 | 0.3631 | 0.3797 | 0.2751 | 0.2865 | 0.3043 | 0.1902 | 0.2093 | 0.1383 | 0.1524 |   |   |   |   |
| BDK | 11 | 0.3892 | 0.4052 | 0.2924 | 0.3045 | 0.3207 | 0.2005 | 0.2238 | 0.135 | 0.1512 |   |   |   |   |
| LMG | 35 | 2.6435 | 2.9775 | 2.9975 | 3.2347 | 3.7266 | 0.5534 | 0.669 | 0.3186 | 0.3622 |   |   |   |   |
| TEC | 18 | 1.4148 | 1.537 | 1.1055 | 1.1531 | 1.237 | 0.6846 | 0.79 | 0.2804 | 0.3025 |   |   |   |   |
| TSS | 13 | 0.6083 | 0.8496 | 0.5391 | 0.5304 | 0.7402 | 0.8066 | 1.1544 | 0.2326 | 0.2497 |   |   |   |   |
| VMB | 21 | 3.2042 | 3.505 | 2.3508 | 2.5078 | 2.7477 | 0.719 | 0.85 | 0.3265 | 0.3529 |   |   |   |   |
| Limits: As 3 ug, Pb 0.5 ug from 3 August 2026 (10 and 5 now). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Checks on this workbook |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest difference, As recalculated vs export | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest difference, Pb recalculated vs export | 0.0005 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimate / direct re-evaluation, As (should be 1) | 1.0105 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Estimate / direct re-evaluation, Pb (should be 1) | 0.9905 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Inputs**

| 2  Inputs copied from the folder |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed from a source file. Change a value here and the workbook follows. |   |   |   |   |   |   |   |   |   |   |
| Product | Name | TDS g/100 mL | Density g/mL | Viscosity mPa.s | Cl mg/L | Br mg/L | SO4 mg/L | Na mg/L | Max daily serving mL | Proposed dilution 1: |
| BDO | Basin Drops Original | 36.2 | 1.262 | 9.8 | 257000 | 2150 | 19400 | 5200 | 2.5 | 200 |
| BDL | Basin Drops Low-Sodium | 34.9 | 1.254 | 9.1 | 254000 | 2310 | 12100 | 1900 | 2.5 | 200 |
| BDK | Basin Drops Kids | 17.6 | 1.131 | 2.9 | 126000 | 1060 | 9100 | 2400 | 5 | 100 |
| LMG | Liquid Magnesium 400 | 33.8 | 1.247 | 12.6 | 251000 | 45 | 420 | 900 | 15 | 200 |
| TEC | Trailhead Electrolyte Concentrate | 13.6 | 1.096 | 2.3 | 81500 | 610 | 5200 | 24100 | 30 | 100 |
| TSS | Trailhead Sport Shot | 3.4 | 1.022 | 1.1 | 19300 | 60 | 1900 | 8600 | 59 | 50 |
| VMB | Verdane Mineral Drink Base | 30.5 | 1.218 | 6.7 | 213000 | 1750 | 15800 | 8800 | 30 | 100 |
| Sources: Product\_composition\_and\_limits.xlsx (PD-COMP rev 9; label servings). Proposed dilution is this evaluation's recommendation. |   |   |   |   |   |   |   |   |   |   |
| Limit, ug per daily serving | In force now | From 3 Aug 2026 |   |   |   |   |   |   |   |   |
| As | 10 | 3 |   |   |   |   |   |   |   |   |
| Cd | 4.1 | 4.1 |   |   |   |   |   |   |   |   |
| Hg | 2 | 2 |   |   |   |   |   |   |   |   |
| Pb | 5 | 0.5 |   |   |   |   |   |   |   |   |
| Constant | Value | Source |   |   |   |   |   |   |   |   |
| ArCl 75/77 factor | 3.127 | TM-014 9.1 |   |   |   |   |   |   |   |   |
| Se factor on m/z 82 | 0.815 | TM-014 9.1 |   |   |   |   |   |   |   |   |
| LOQ rule: share of limit | 0.3 | QP-022 4.1 |   |   |   |   |   |   |   |   |
| LOQ exception ceiling (one product) | 0.5 | QP-022 4.2 |   |   |   |   |   |   |   |   |
| LOQ multiplier on blank SD | 10 | QP-022 4.3 |   |   |   |   |   |   |   |   |
| Proposed LOQ in solution, ug/L | 0.05 | Lowest trial standard; all four elements |   |   |   |   |   |   |   |   |
| Stated LOQ now, As Cd Pb, ug/L | 0.5 | TM-014 10.1 |   |   |   |   |   |   |   |   |
| Stated LOQ now, Hg, ug/L | 0.05 | TM-014 10.1 |   |   |   |   |   |   |   |   |
| Top standard used in re-evaluation, ug/L | 10 | Proposed range |   |   |   |   |   |   |   |   |
| Hg level / nominal | 0.1 | Export header |   |   |   |   |   |   |   |   |

**Sheet: 3 Cal fits**

| 3  Calibration fits |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Weighted least squares of (signal / internal standard) on nominal ug/L. Slope = (Sw.Swxy - Swx.Swy)/(Sw.Swxx - Swx^2); intercept = (Swy - slope.Swx)/Sw. |   |   |   |   |   |   |   |   |   |   |
| "equal" = TM-014 as written (7 levels, equal weight). "1/x2" = proposed: levels to 10 ug/L, weight 1/x^2, blank weighted as the lowest standard. Hg nominal is ten times true; results are multiplied by 0.1. |   |   |   |   |   |   |   |   |   |   |
| Run | Signal | Internal std | Weights | Sw | Swx | Swxx | Swy | Swxy | Slope | Intercept |
| EL-26-010 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0923 | 82.8033 | 0.0066 | 0.0001 |
| EL-26-010 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.7293 | 436.812 | 0.0347 | -0.0064 |
| EL-26-010 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.0226 | 0.0266 | 0.0066 | 0.0001 |
| EL-26-010 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.025 | 0.0295 | 0.0073 | 0.0001 |
| EL-26-010 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0247 | 0.0295 | 0.0073 | 0.0001 |
| EL-26-010 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.1116 | 0.1346 | 0.0336 | 0.0001 |
| EL-26-010 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0174 | 0.0209 | 0.0052 | 0 |
| EL-26-010 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0036 | 0.004 | 0.001 | 0 |
| EL-26-010 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1213 | 0.1462 | 0.0365 | 0.0001 |
| EL-26-011 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0888 | 82.573 | 0.0065 | -0 |
| EL-26-011 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.7706 | 440.293 | 0.035 | -0.0074 |
| EL-26-011 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.0217 | 0.0262 | 0.0066 | 0 |
| EL-26-011 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0241 | 0.0291 | 0.0073 | 0 |
| EL-26-011 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.024 | 0.0291 | 0.0073 | -0 |
| EL-26-011 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.1126 | 0.1356 | 0.0338 | 0.0001 |
| EL-26-011 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0168 | 0.0206 | 0.0052 | -0 |
| EL-26-011 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0036 | 0.004 | 0.001 | 0 |
| EL-26-011 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1222 | 0.1473 | 0.0367 | 0.0001 |
| EL-26-012 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0879 | 82.3948 | 0.0065 | 0.0003 |
| EL-26-012 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.8112 | 444.425 | 0.0353 | -0.0103 |
| EL-26-012 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.0218 | 0.0263 | 0.0066 | 0 |
| EL-26-012 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0241 | 0.0292 | 0.0073 | 0 |
| EL-26-012 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0238 | 0.029 | 0.0073 | -0 |
| EL-26-012 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.112 | 0.1351 | 0.0337 | 0.0001 |
| EL-26-012 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0174 | 0.021 | 0.0052 | 0 |
| EL-26-012 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0035 | 0.004 | 0.001 | 0 |
| EL-26-012 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1217 | 0.1463 | 0.0364 | 0.0002 |
| EL-26-013 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0966 | 83.1198 | 0.0066 | 0.0001 |
| EL-26-013 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.7341 | 436.859 | 0.0347 | -0.0056 |
| EL-26-013 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.0226 | 0.0268 | 0.0066 | 0.0001 |
| EL-26-013 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0251 | 0.0297 | 0.0073 | 0.0001 |
| EL-26-013 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0247 | 0.0295 | 0.0073 | 0.0001 |
| EL-26-013 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.1122 | 0.1355 | 0.0338 | 0.0001 |
| EL-26-013 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0172 | 0.0208 | 0.0052 | 0 |
| EL-26-013 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0036 | 0.004 | 0.001 | 0 |
| EL-26-013 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1213 | 0.1469 | 0.0367 | 0 |
| EL-26-014 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0876 | 82.402 | 0.0065 | 0.0002 |
| EL-26-014 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.754 | 438.772 | 0.0348 | -0.0067 |
| EL-26-014 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.022 | 0.0264 | 0.0066 | 0 |
| EL-26-014 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0243 | 0.0293 | 0.0073 | 0 |
| EL-26-014 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0241 | 0.0292 | 0.0073 | 0 |
| EL-26-014 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.1119 | 0.135 | 0.0337 | 0.0001 |
| EL-26-014 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0171 | 0.0208 | 0.0052 | -0 |
| EL-26-014 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0036 | 0.004 | 0.001 | 0 |
| EL-26-014 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1219 | 0.1472 | 0.0367 | 0.0001 |
| EL-26-015 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.094 | 82.8276 | 0.0066 | 0.0004 |
| EL-26-015 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.8241 | 444.974 | 0.0354 | -0.0091 |
| EL-26-015 | As (TM-014 eq.) | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.0221 | 0.0264 | 0.0066 | 0 |
| EL-26-015 | As (TM-014 eq.) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0245 | 0.0293 | 0.0073 | 0 |
| EL-26-015 | As (Cl only) | Sc/Y at 75 | 1/x2 | 9.05 | 3.3 | 4 | 0.0244 | 0.0293 | 0.0073 | 0 |
| EL-26-015 | Pb | Y-89 | 1/x2 | 9.05 | 3.3 | 4 | 0.1114 | 0.1347 | 0.0336 | 0.0001 |
| EL-26-015 | Cd | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0173 | 0.0208 | 0.0052 | 0 |
| EL-26-015 | Hg | In-115 | 1/x2 | 9.05 | 3.3 | 4 | 0.0036 | 0.004 | 0.001 | 0 |
| EL-26-015 | Pb | Bi-209 | 1/x2 | 9.05 | 3.3 | 4 | 0.1214 | 0.1467 | 0.0366 | 0.0001 |
| EL-26-016 | As (TM-014 eq.) | Y-89 | equal | 7 | 166.5 | 12626.2 | 1.0923 | 82.8218 | 0.0066 | 0 |
| EL-26-016 | Pb | Y-89 | equal | 7 | 166.5 | 12626.2 | 5.8119 | 444.838 | 0.0354 | -0.0113 |

… (216 more rows in the original file)

**Sheet: 4 Routine runs**

| 4  Routine runs EL-26-010 to -017: raw export re-evaluated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to Y are the instrument export, unchanged. Columns Z onward are formulas. AE and AG prove that the method file was reproduced (largest difference 0.0005 ug/L). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Re-evaluation: weighted fit to 10 ug/L; Cd and Hg on In-115, Pb on Bi-209. As: m/z 82 term dropped, m/z 77 background taken from CAL0, internal standard interpolated between Sc-45 and Y-89 to m/z 75 (Ge-72 is not usable here, see sheet 6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Seq | AcqTime | SampleID | Type | Product | Lot | Dilution | Nominal\_ugL | m75\_As | m77 | m82 | m111\_Cd | m202\_Hg | m206-208\_Pb | IS\_Sc45 |
| EL-26-010 | 1 | 2026-03-10 09:23 | Rinse | RB |   |   | 1 |   | 45 | 156 | 211 | 7 | 51 | 99 | 904728 |
| EL-26-010 | 2 | 2026-03-10 09:26 | CAL0 | CAL |   |   | 1 | 0 | 37 | 164 | 227 | 10 | 45 | 133 | 933600 |
| EL-26-010 | 3 | 2026-03-10 09:29 | CAL1 | CAL |   |   | 1 | 0.5 | 4239 | 144 | 211 | 2597 | 517 | 21281 | 917622 |
| EL-26-010 | 4 | 2026-03-10 09:32 | CAL2 | CAL |   |   | 1 | 1 | 8421 | 172 | 217 | 5311 | 998 | 43195 | 921772 |
| EL-26-010 | 5 | 2026-03-10 09:35 | CAL3 | CAL |   |   | 1 | 5 | 40779 | 127 | 207 | 25353 | 4937 | 209929 | 898647 |
| EL-26-010 | 6 | 2026-03-10 09:38 | CAL4 | CAL |   |   | 1 | 10 | 83172 | 149 | 202 | 51623 | 9743 | 419505 | 904864 |
| EL-26-010 | 7 | 2026-03-10 09:41 | CAL5 | CAL |   |   | 1 | 50 | 414861 | 178 | 203 | 259563 | 48650 | 2158331 | 915678 |
| EL-26-010 | 8 | 2026-03-10 09:44 | CAL6 | CAL |   |   | 1 | 100 | 831307 | 167 | 215 | 515618 | 96312 | 4402768 | 902979 |
| EL-26-010 | 9 | 2026-03-10 09:47 | Rinse | RB |   |   | 1 |   | 35 | 148 | 201 | 5 | 1776 | 89 | 903919 |
| EL-26-010 | 10 | 2026-03-10 09:50 | Rinse | RB |   |   | 1 |   | 46 | 166 | 217 | 9 | 640 | 123 | 915083 |
| EL-26-010 | 11 | 2026-03-10 09:53 | ICV | ICV |   |   | 1 | 10 | 81642 | 177 | 197 | 51739 | 9854 | 422844 | 905037 |
| EL-26-010 | 12 | 2026-03-10 09:56 | ICB | ICB |   |   | 1 |   | 36 | 157 | 217 | 9 | 255 | 137 | 897333 |
| EL-26-010 | 13 | 2026-03-10 09:59 | ICS-Cl | ICS |   |   | 1 |   | 34167 | 10928 | 213 | 11 | 112 | 193 | 433593 |
| EL-26-010 | 14 | 2026-03-10 10:02 | MB-1 | MB |   |   | 1 |   | 77 | 156 | 201 | 10 | 93 | 923 | 899740 |
| EL-26-010 | 15 | 2026-03-10 10:05 | LCS | LCS |   |   | 1 | 5 | 40624 | 157 | 209 | 25779 | 4773 | 214229 | 889512 |
| EL-26-010 | 16 | 2026-03-10 10:08 | BDO-2603-21-B | SMP | BDO | BDO-2603-21 | 50 |   | 46266 | 11361 | 2046 | 5942 | 183 | 36167 | 470746 |
| EL-26-010 | 17 | 2026-03-10 10:11 | BDO-2603-21-M | SMP | BDO | BDO-2603-21 | 50 |   | 46779 | 11343 | 2085 | 6087 | 199 | 36417 | 465801 |
| EL-26-010 | 18 | 2026-03-10 10:14 | BDO-2603-21-E | SMP | BDO | BDO-2603-21 | 50 |   | 44614 | 11045 | 1977 | 5897 | 185 | 35645 | 459888 |
| EL-26-010 | 19 | 2026-03-10 10:17 | BDO-2603-22-B | SMP | BDO | BDO-2603-22 | 50 |   | 44823 | 11092 | 2036 | 6326 | 174 | 37645 | 445630 |
| EL-26-010 | 20 | 2026-03-10 10:20 | BDO-2603-22-M | SMP | BDO | BDO-2603-22 | 50 |   | 45412 | 11015 | 1964 | 6204 | 173 | 38011 | 452339 |
| EL-26-010 | 21 | 2026-03-10 10:23 | BDO-2603-22-E | SMP | BDO | BDO-2603-22 | 50 |   | 42291 | 10343 | 1947 | 6259 | 171 | 36387 | 448177 |
| EL-26-010 | 22 | 2026-03-10 10:26 | BDO-2603-22-E MS | MS | BDO | BDO-2603-22 | 50 | 5 | 63566 | 10360 | 1826 | 22185 | 3383 | 191728 | 419335 |
| EL-26-010 | 23 | 2026-03-10 10:29 | BDL-2603-07-B | SMP | BDL | BDL-2603-07 | 50 |   | 42599 | 10566 | 2085 | 5345 | 215 | 36885 | 429087 |
| EL-26-010 | 24 | 2026-03-10 10:32 | CCV | CCV |   |   | 1 | 10 | 75263 | 161 | 216 | 49491 | 9359 | 417353 | 804045 |
| EL-26-010 | 25 | 2026-03-10 10:35 | CCB | CCB |   |   | 1 |   | 41 | 175 | 214 | 9 | 184 | 149 | 766665 |
| EL-26-010 | 26 | 2026-03-10 10:38 | BDL-2603-07-B MS | MS | BDL | BDL-2603-07 | 50 | 5 | 62753 | 10325 | 1983 | 21859 | 3357 | 193065 | 409543 |
| EL-26-010 | 27 | 2026-03-10 10:41 | BDL-2603-07-M | SMP | BDL | BDL-2603-07 | 50 |   | 40762 | 10132 | 1993 | 5142 | 225 | 35565 | 412357 |
| EL-26-010 | 28 | 2026-03-10 10:44 | BDL-2603-07-E | SMP | BDL | BDL-2603-07 | 50 |   | 40141 | 10029 | 1904 | 5073 | 179 | 36074 | 402264 |
| EL-26-010 | 29 | 2026-03-10 10:47 | TSS-2603-12-B | SMP | TSS | TSS-2603-12 | 50 |   | 5051 | 1455 | 282 | 142 | 87 | 3009 | 678400 |
| EL-26-010 | 30 | 2026-03-10 10:50 | TSS-2603-12-B DUP | DUP | TSS | TSS-2603-12 | 50 |   | 5209 | 1453 | 287 | 168 | 77 | 3295 | 677907 |
| EL-26-010 | 31 | 2026-03-10 10:53 | TSS-2603-12-M | SMP | TSS | TSS-2603-12 | 50 |   | 5155 | 1409 | 289 | 159 | 77 | 3175 | 681625 |
| EL-26-010 | 32 | 2026-03-10 10:56 | TSS-2603-12-E | SMP | TSS | TSS-2603-12 | 50 |   | 5123 | 1451 | 286 | 154 | 104 | 2933 | 679650 |
| EL-26-010 | 33 | 2026-03-10 10:59 | TEC-2603-10-B | SMP | TEC | TEC-2603-10 | 50 |   | 17145 | 4281 | 836 | 479 | 87 | 6169 | 540015 |
| EL-26-010 | 34 | 2026-03-10 11:02 | TEC-2603-10-M | SMP | TEC | TEC-2603-10 | 50 |   | 17216 | 4461 | 807 | 470 | 82 | 6678 | 543387 |
| EL-26-010 | 35 | 2026-03-10 11:05 | TEC-2603-10-M DUP | DUP | TEC | TEC-2603-10 | 50 |   | 16811 | 4387 | 826 | 455 | 111 | 6089 | 535809 |
| EL-26-010 | 36 | 2026-03-10 11:08 | CCV | CCV |   |   | 1 | 10 | 68547 | 155 | 214 | 46125 | 8734 | 391801 | 727112 |
| EL-26-010 | 37 | 2026-03-10 11:11 | CCB | CCB |   |   | 1 |   | 35 | 161 | 234 | 5 | 173 | 153 | 718489 |
| EL-26-010 | 38 | 2026-03-10 11:14 | TEC-2603-10-E | SMP | TEC | TEC-2603-10 | 50 |   | 16907 | 4396 | 823 | 435 | 159 | 6400 | 536713 |
| EL-26-010 | 39 | 2026-03-10 11:17 | VMB-2603-17-B | SMP | VMB | VMB-2603-17 | 50 |   | 32045 | 8461 | 1551 | 1213 | 173 | 6195 | 408258 |
| EL-26-010 | 40 | 2026-03-10 11:20 | VMB-2603-17-M | SMP | VMB | VMB-2603-17 | 50 |   | 32207 | 8564 | 1476 | 1224 | 167 | 6496 | 401461 |
| EL-26-010 | 41 | 2026-03-10 11:23 | VMB-2603-17-E | SMP | VMB | VMB-2603-17 | 50 |   | 32607 | 8693 | 1582 | 1247 | 159 | 6525 | 392833 |
| EL-26-010 | 42 | 2026-03-10 11:26 | MB-2 | MB |   |   | 1 |   | 71 | 170 | 216 | 17 | 61 | 489 | 685470 |
| EL-26-010 | 43 | 2026-03-10 11:29 | CCV | CCV |   |   | 1 | 10 | 64757 | 164 | 195 | 44606 | 8509 | 388869 | 681803 |
| EL-26-010 | 44 | 2026-03-10 11:32 | CCB | CCB |   |   | 1 |   | 48 | 162 | 222 | 10 | 172 | 159 | 684367 |
| EL-26-011 | 1 | 2026-03-17 09:26 | Rinse | RB |   |   | 1 |   | 43 | 163 | 221 | 7 | 46 | 107 | 933891 |
| EL-26-011 | 2 | 2026-03-17 09:29 | CAL0 | CAL |   |   | 1 | 0 | 39 | 165 | 210 | 7 | 40 | 157 | 915633 |
| EL-26-011 | 3 | 2026-03-17 09:32 | CAL1 | CAL |   |   | 1 | 0.5 | 4167 | 164 | 210 | 2571 | 540 | 21996 | 924135 |
| EL-26-011 | 4 | 2026-03-17 09:35 | CAL2 | CAL |   |   | 1 | 1 | 8563 | 177 | 198 | 5257 | 1052 | 44128 | 941787 |
| EL-26-011 | 5 | 2026-03-17 09:38 | CAL3 | CAL |   |   | 1 | 5 | 43281 | 155 | 211 | 26431 | 4961 | 220507 | 940117 |
| EL-26-011 | 6 | 2026-03-17 09:41 | CAL4 | CAL |   |   | 1 | 10 | 83901 | 151 | 200 | 52359 | 9823 | 433476 | 925641 |
| EL-26-011 | 7 | 2026-03-17 09:44 | CAL5 | CAL |   |   | 1 | 50 | 426379 | 146 | 223 | 264318 | 49269 | 2231694 | 935871 |
| EL-26-011 | 8 | 2026-03-17 09:47 | CAL6 | CAL |   |   | 1 | 100 | 856193 | 173 | 211 | 531833 | 99750 | 4588535 | 933755 |
| EL-26-011 | 9 | 2026-03-17 09:50 | Rinse | RB |   |   | 1 |   | 31 | 169 | 201 | 7 | 1801 | 108 | 919689 |
| EL-26-011 | 10 | 2026-03-17 09:53 | Rinse | RB |   |   | 1 |   | 38 | 163 | 207 | 7 | 681 | 105 | 929842 |
| EL-26-011 | 11 | 2026-03-17 09:56 | ICV | ICV |   |   | 1 | 10 | 84944 | 163 | 197 | 53655 | 9886 | 433369 | 928822 |
| EL-26-011 | 12 | 2026-03-17 09:59 | ICB | ICB |   |   | 1 |   | 40 | 151 | 223 | 5 | 265 | 157 | 924011 |

… (296 more rows and more columns in the original file)

**Sheet: 5 KED trial**

| 5  KED trial of 22 April 2026: concentrations calculated from the raw counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to V are the trial export, unchanged. Concentrations had not been calculated for the KED readings before. Standard mode uses the TM-014 equation and Y-89 for As; KED uses m/z 75 directly. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product results are corrected for the recorded aliquot mass. The spiked tubes (type MS) are shown in solution only; recoveries are in sheet 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tube | AcqTime | Mode | SampleID | Type | Product | Lot | Dilution | Nominal\_ugL | Aliquot\_g\_(1.000 mL) | m75\_As | m77 | m82 | m111\_Cd | m202\_Hg | m206-208\_Pb |
| 1 | 2026-04-22 09:42 | STD | Rinse | RB |   |   | 1 |   |   | 31 | 141 | 218 | 9 | 52 | 110 |
| 2 | 2026-04-22 09:47 | STD | L0 | CAL |   |   | 1 | 0 |   | 41 | 165 | 211 | 10 | 48 | 113 |
| 3 | 2026-04-22 09:53 | STD | L1 | CAL |   |   | 1 | 0.05 |   | 463 | 157 | 198 | 259 | 95 | 2221 |
| 4 | 2026-04-22 09:58 | STD | L2 | CAL |   |   | 1 | 0.1 |   | 853 | 141 | 216 | 524 | 145 | 4297 |
| 5 | 2026-04-22 10:04 | STD | L3 | CAL |   |   | 1 | 0.5 |   | 4037 | 147 | 229 | 2498 | 519 | 21266 |
| 6 | 2026-04-22 10:09 | STD | L4 | CAL |   |   | 1 | 1 |   | 8130 | 165 | 209 | 5073 | 1025 | 41647 |
| 7 | 2026-04-22 10:15 | STD | L5 | CAL |   |   | 1 | 5 |   | 40725 | 157 | 223 | 25356 | 4816 | 208775 |
| 8 | 2026-04-22 10:20 | STD | L6 | CAL |   |   | 1 | 10 |   | 82385 | 177 | 193 | 51058 | 9574 | 424105 |
| 9 | 2026-04-22 10:26 | STD | Rinse | RB |   |   | 1 |   |   | 43 | 151 | 205 | 7 | 211 | 105 |
| 10 | 2026-04-22 10:31 | STD | Rinse | RB |   |   | 1 |   |   | 38 | 143 | 209 | 8 | 95 | 101 |
| 11 | 2026-04-22 10:37 | STD | MB-01 | MB |   |   | 1 |   |   | 75 | 159 | 201 | 21 | 100 | 311 |
| 12 | 2026-04-22 10:42 | STD | MB-02 | MB |   |   | 1 |   |   | 60 | 143 | 212 | 13 | 59 | 708 |
| 13 | 2026-04-22 10:48 | STD | MB-03 | MB |   |   | 1 |   |   | 55 | 173 | 222 | 9 | 75 | 632 |
| 14 | 2026-04-22 10:53 | STD | MB-04 | MB |   |   | 1 |   |   | 75 | 169 | 212 | 15 | 54 | 708 |
| 15 | 2026-04-22 10:59 | STD | MB-05 | MB |   |   | 1 |   |   | 102 | 159 | 211 | 9 | 63 | 517 |
| 16 | 2026-04-22 11:04 | STD | MB-06 | MB |   |   | 1 |   |   | 85 | 165 | 219 | 11 | 65 | 415 |
| 17 | 2026-04-22 11:10 | STD | MB-07 | MB |   |   | 1 |   |   | 74 | 153 | 227 | 13 | 57 | 491 |
| 18 | 2026-04-22 11:15 | STD | MB-08 | MB |   |   | 1 |   |   | 59 | 169 | 207 | 15 | 49 | 691 |
| 19 | 2026-04-22 11:21 | STD | MB-09 | MB |   |   | 1 |   |   | 71 | 156 | 219 | 19 | 83 | 675 |
| 20 | 2026-04-22 11:26 | STD | MB-10 | MB |   |   | 1 |   |   | 87 | 136 | 195 | 13 | 44 | 770 |
| 21 | 2026-04-22 11:32 | STD | BDO-2604-34 1:50 rep1 | SMP | BDO | BDO-2604-34 | 50 |   | 1.195 | 47441 | 11630 | 2090 | 6090 | 187 | 35202 |
| 22 | 2026-04-22 11:37 | STD | BDO-2604-34 1:50 rep2 | SMP | BDO | BDO-2604-34 | 50 |   | 1.173 | 46403 | 11429 | 2081 | 6014 | 196 | 33932 |
| 23 | 2026-04-22 11:43 | STD | BDO-2604-34 1:200 rep1 | SMP | BDO | BDO-2604-34 | 200 |   | 1.154 | 16912 | 4257 | 819 | 1915 | 100 | 10535 |
| 24 | 2026-04-22 11:48 | STD | BDO-2604-34 1:200 rep2 | SMP | BDO | BDO-2604-34 | 200 |   | 1.191 | 17163 | 4441 | 883 | 1917 | 95 | 10590 |
| 25 | 2026-04-22 11:54 | STD | BDO-2604-34 1:200 +1 ppb | MS | BDO | BDO-2604-34 | 200 | 1 | 1.193 | 23713 | 4175 | 889 | 6324 | 956 | 48425 |
| 26 | 2026-04-22 11:59 | STD | CCV | CCV |   |   | 1 | 5 |   | 40151 | 181 | 203 | 25376 | 4805 | 207383 |
| 27 | 2026-04-22 12:05 | STD | CCB | CCB |   |   | 1 |   |   | 43 | 171 | 223 | 10 | 129 | 101 |
| 28 | 2026-04-22 12:10 | STD | LMG-2604-33 1:50 rep1 | SMP | LMG | LMG-2604-33 | 50 |   | 1.187 | 52395 | 11287 | 216 | 794 | 152 | 13623 |
| 29 | 2026-04-22 12:16 | STD | LMG-2604-33 1:50 rep2 | SMP | LMG | LMG-2604-33 | 50 |   | 1.125 | 53055 | 11169 | 247 | 791 | 137 | 13247 |
| 30 | 2026-04-22 12:21 | STD | LMG-2604-33 1:200 rep1 | SMP | LMG | LMG-2604-33 | 200 |   | 1.189 | 19693 | 4310 | 221 | 267 | 94 | 4468 |
| 31 | 2026-04-22 12:27 | STD | LMG-2604-33 1:200 rep2 | SMP | LMG | LMG-2604-33 | 200 |   | 1.172 | 19161 | 4171 | 245 | 263 | 80 | 4353 |
| 32 | 2026-04-22 12:32 | STD | LMG-2604-33 1:200 +1 ppb | MS | LMG | LMG-2604-33 | 200 | 1 | 1.195 | 26448 | 4251 | 233 | 4853 | 889 | 43481 |
| 33 | 2026-04-22 12:38 | STD | CCV | CCV |   |   | 1 | 5 |   | 39374 | 157 | 180 | 24799 | 4684 | 205569 |
| 34 | 2026-04-22 12:43 | STD | CCB | CCB |   |   | 1 |   |   | 46 | 179 | 191 | 9 | 114 | 99 |
| 35 | 2026-04-22 12:49 | STD | TEC-2604-17 1:50 rep1 | SMP | TEC | TEC-2604-17 | 50 |   | 1.071 | 20482 | 5067 | 935 | 500 | 122 | 7251 |
| 36 | 2026-04-22 12:54 | STD | TEC-2604-17 1:50 rep2 | SMP | TEC | TEC-2604-17 | 50 |   | 1.06 | 20028 | 5057 | 935 | 520 | 118 | 6894 |
| 37 | 2026-04-22 13:00 | STD | TEC-2604-17 1:100 rep1 | SMP | TEC | TEC-2604-17 | 100 |   | 1.069 | 11423 | 2940 | 597 | 287 | 105 | 3913 |
| 38 | 2026-04-22 13:05 | STD | TEC-2604-17 1:100 rep2 | SMP | TEC | TEC-2604-17 | 100 |   | 1.079 | 11387 | 2959 | 593 | 295 | 68 | 4055 |
| 39 | 2026-04-22 13:11 | STD | TEC-2604-17 1:100 +1 ppb | MS | TEC | TEC-2604-17 | 100 | 1 | 1.077 | 18350 | 3077 | 587 | 4846 | 931 | 42615 |
| 40 | 2026-04-22 13:16 | STD | TEC-2604-17 1:200 rep1 | SMP | TEC | TEC-2604-17 | 200 |   | 1.072 | 5976 | 1654 | 427 | 159 | 99 | 2450 |
| 41 | 2026-04-22 13:22 | STD | TEC-2604-17 1:200 rep2 | SMP | TEC | TEC-2604-17 | 200 |   | 1.082 | 6299 | 1653 | 413 | 141 | 93 | 2212 |
| 42 | 2026-04-22 13:27 | STD | TEC-2604-17 1:200 +1 ppb | MS | TEC | TEC-2604-17 | 200 | 1 | 1.067 | 13402 | 1643 | 407 | 4843 | 961 | 42579 |
| 43 | 2026-04-22 13:33 | STD | CCV | CCV |   |   | 1 | 5 |   | 39405 | 161 | 213 | 25003 | 4589 | 205837 |
| 44 | 2026-04-22 13:38 | STD | CCB | CCB |   |   | 1 |   |   | 43 | 165 | 197 | 7 | 114 | 99 |
| 45 | 2026-04-22 13:44 | STD | TSS-2603-13 1:50 rep1 | SMP | TSS | TSS-2603-13 | 50 |   | 1.022 | 5766 | 1621 | 305 | 153 | 99 | 3152 |
| 46 | 2026-04-22 13:49 | STD | TSS-2603-13 1:50 rep2 | SMP | TSS | TSS-2603-13 | 50 |   | 1.022 | 5947 | 1623 | 280 | 159 | 97 | 3345 |
| 47 | 2026-04-22 13:55 | STD | TSS-2603-13 1:200 rep1 | SMP | TSS | TSS-2603-13 | 200 |   | 1.019 | 1618 | 541 | 238 | 45 | 67 | 1297 |
| 48 | 2026-04-22 14:00 | STD | TSS-2603-13 1:200 rep2 | SMP | TSS | TSS-2603-13 | 200 |   | 1.025 | 1565 | 539 | 242 | 61 | 74 | 924 |
| 49 | 2026-04-22 14:06 | STD | TSS-2603-13 1:200 +1 ppb | MS | TSS | TSS-2603-13 | 200 | 1 | 1.018 | 9297 | 559 | 223 | 5128 | 997 | 42495 |
| 50 | 2026-04-22 14:11 | STD | CCV | CCV |   |   | 1 | 5 |   | 39421 | 151 | 205 | 24859 | 4693 | 207102 |
| 51 | 2026-04-22 14:17 | STD | CCB | CCB |   |   | 1 |   |   | 37 | 159 | 208 | 7 | 117 | 105 |
| 52 | 2026-04-22 14:22 | STD | VMB-2604-20 1:50 rep1 | SMP | VMB | VMB-2604-20 | 50 |   | 1.168 | 39289 | 10242 | 1827 | 1241 | 144 | 6708 |
| 53 | 2026-04-22 14:28 | STD | VMB-2604-20 1:50 rep2 | SMP | VMB | VMB-2604-20 | 50 |   | 1.166 | 38749 | 10168 | 1817 | 1197 | 157 | 7145 |
| 54 | 2026-04-22 14:33 | STD | VMB-2604-20 1:100 rep1 | SMP | VMB | VMB-2604-20 | 100 |   | 1.143 | 23299 | 6200 | 1143 | 697 | 101 | 4030 |
| 55 | 2026-04-22 14:39 | STD | VMB-2604-20 1:100 rep2 | SMP | VMB | VMB-2604-20 | 100 |   | 1.134 | 23553 | 6175 | 1215 | 725 | 122 | 3989 |
| 56 | 2026-04-22 14:44 | STD | VMB-2604-20 1:100 +1 ppb | MS | VMB | VMB-2604-20 | 100 | 1 | 1.16 | 29372 | 6051 | 1153 | 4768 | 871 | 39655 |

… (83 more rows and more columns in the original file)

**Sheet: 6 IS choice**

| 6  Which internal standard? Recovery (%) of every CCV and matrix spike with each candidate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All six internal standards are already acquired in every tube. Weighted fit to 10 ug/L. Spike recovery corrects the unspiked sample for the difference in aliquot mass. Routine spikes 5 ug/L (Hg 0.5); trial spikes 1 ug/L (Hg 0.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean and largest error from 100 % are summarised on the right; yellow = chosen. As in Standard mode uses the TM-014 equation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data set | Check | Tube | Dilution | Element | Sc-45 | Ge-72 | Y-89 | In-115 | Tb-159 | Bi-209 | Data set | Check | Element | Mean Sc-45 | Mean Ge-72 |
| Routine STD | MS | EL-26-010 BDO-2603-22-E MS | 50 | As | 111.83 | 78.7127 | 85.1422 | 78.9025 | 71.7743 | 68.2716 | Routine STD | CCV | As | 103.692 | 97.0318 |
| Routine STD | CCV | EL-26-010 CCV (24) | 1 | As | 102.554 | 98.4092 | 96.142 | 95.193 | 92.8213 | 91.9259 | Routine STD | CCV | Cd | 112.711 | 105.414 |
| Routine STD | MS | EL-26-010 BDL-2603-07-B MS | 50 | As | 112.327 | 77.4377 | 84.91 | 76.8083 | 69.2524 | 67.4874 | Routine STD | CCV | Hg | 113.959 | 106.542 |
| Routine STD | CCV | EL-26-010 CCV (36) | 1 | As | 103.313 | 97.4529 | 94.4518 | 91.6523 | 89.6503 | 89.082 | Routine STD | CCV | Pb | 117.3 | 109.67 |
| Routine STD | CCV | EL-26-010 CCV (43) | 1 | As | 103.97 | 96.264 | 92.9172 | 90.2287 | 86.7579 | 85.4205 | Routine STD | MS | As | 110.089 | 81.3953 |
| Routine STD | CCV | EL-26-011 CCV (24) | 1 | As | 102.482 | 97.6706 | 96.2458 | 94.8441 | 93.193 | 92.3604 | Routine STD | MS | Cd | 135.271 | 100.037 |
| Routine STD | MS | EL-26-011 BDO-2603-23-B MS | 50 | As | 112.57 | 78.4051 | 85.622 | 76.1888 | 70.0879 | 67.0752 | Routine STD | MS | Hg | 139.879 | 103.522 |
| Routine STD | CCV | EL-26-011 CCV (36) | 1 | As | 107.192 | 97.1051 | 92.0569 | 87.6792 | 85.2261 | 83.3487 | Routine STD | MS | Pb | 154.048 | 113.643 |
| Routine STD | MS | EL-26-011 BDK-2603-08-E MS | 50 | As | 111.466 | 83.973 | 84.2386 | 76.2515 | 69.6808 | 66.8472 | Trial STD | CCV | As | 99.5379 | 98.2273 |
| Routine STD | CCV | EL-26-011 CCV (43) | 1 | As | 106.248 | 96.1868 | 91.6924 | 86.0801 | 83.085 | 81.1577 | Trial STD | CCV | Cd | 103.484 | 102.129 |
| Routine STD | MS | EL-26-012 BDK-2603-09-M MS | 50 | As | 104.573 | 86.4609 | 89.0288 | 83.6328 | 79.9943 | 78.6292 | Trial STD | CCV | Hg | 101.525 | 100.263 |
| Routine STD | CCV | EL-26-012 CCV (24) | 1 | As | 103.142 | 99.1218 | 98.0665 | 96.9335 | 95.9948 | 95.0172 | Trial STD | CCV | Pb | 103.069 | 101.721 |
| Routine STD | MS | EL-26-012 BDO-2603-27-E MS | 50 | As | 116.552 | 79.4061 | 85.4179 | 76.4287 | 69.8749 | 66.8429 | Trial STD | MS | As | 104.881 | 95.3093 |
| Routine STD | CCV | EL-26-012 CCV (36) | 1 | As | 105.738 | 97.3529 | 94.3764 | 90.4667 | 87.9867 | 87.1509 | Trial STD | MS | Cd | 111.688 | 101.741 |
| Routine STD | CCV | EL-26-012 CCV (43) | 1 | As | 106.088 | 95.8926 | 92.3281 | 88.1467 | 84.8714 | 83.9855 | Trial STD | MS | Hg | 109.794 | 100.111 |
| Routine STD | CCV | EL-26-013 CCV (24) | 1 | As | 100.701 | 97.2038 | 95.7033 | 94.2559 | 93.0975 | 91.4351 | Trial STD | MS | Pb | 115.527 | 105.167 |
| Routine STD | MS | EL-26-013 TSS-2603-13-B MS | 50 | As | 102.39 | 95.1167 | 93.8542 | 89.9045 | 87.7519 | 86.5033 | Trial KED | CCV | As | 102.139 | 100.687 |
| Routine STD | CCV | EL-26-013 CCV (36) | 1 | As | 103.664 | 97.434 | 94.2224 | 91.5732 | 88.6855 | 88.1728 | Trial KED | CCV | Cd | 99.588 | 98.1786 |
| Routine STD | MS | EL-26-013 BDO-2603-31-B MS | 50 | As | 118.2 | 79.5598 | 87.597 | 77.2563 | 69.4215 | 66.722 | Trial KED | CCV | Hg | 100.445 | 98.8974 |
| Routine STD | CCV | EL-26-013 CCV (43) | 1 | As | 104.823 | 96.4227 | 93.5026 | 89.8696 | 87.0009 | 85.6137 | Trial KED | CCV | Pb | 103.938 | 102.464 |
| Routine STD | MS | EL-26-014 BDL-2604-10-B MS | 50 | As | 115.12 | 80.1605 | 88.4633 | 80.6726 | 74.6708 | 72.3382 | Trial KED | MS | As | 104.55 | 99.1507 |
| Routine STD | CCV | EL-26-014 CCV (24) | 1 | As | 100.429 | 97.3109 | 96.646 | 94.8576 | 94.8362 | 93.2438 | Trial KED | MS | Cd | 108.179 | 102.548 |
| Routine STD | MS | EL-26-014 VMB-2604-19-B MS | 50 | As | 107.814 | 77.1978 | 83.7721 | 75.9816 | 69.6757 | 66.0311 | Trial KED | MS | Hg | 108.913 | 103.182 |
| Routine STD | CCV | EL-26-014 CCV (36) | 1 | As | 102.668 | 96.3765 | 94.6888 | 90.976 | 89.6357 | 87.6369 | Trial KED | MS | Pb | 116.065 | 110.04 |
| Routine STD | CCV | EL-26-014 CCV (43) | 1 | As | 103.291 | 94.521 | 91.8037 | 88.8694 | 85.8141 | 83.8117 |   |   |   |   |   |
| Routine STD | MS | EL-26-015 BDO-2604-34-M MS | 50 | As | 106.86 | 76.8714 | 84.8228 | 75.6236 | 69.6603 | 67.1304 | Reading |   |   |   |   |
| Routine STD | CCV | EL-26-015 CCV (24) | 1 | As | 102.451 | 98.2781 | 97.0247 | 95.0608 | 94.2596 | 93.1175 | Pb: Bi-209 (mean spike 99.3 % routine, 100.1 % KED). Cd: In-115. |   |   |   |   |
| Routine STD | MS | EL-26-015 TEC-2604-13-E MS | 50 | As | 106.904 | 88.913 | 88.7927 | 83.5242 | 78.4016 | 76.3521 | Hg: In-115 has the best mean and the smallest maximum error on routine spikes, and the smallest maximum error on KED spikes. Tb-159 and Bi-209 are nearer in mass but under-recover by 4 to 10 %, probably because Hg ionizes poorly and is suppressed more than its mass suggests. Compare again in … |   |   |   |   |
| Routine STD | CCV | EL-26-015 CCV (36) | 1 | As | 102.877 | 96.4215 | 94.3274 | 91.0468 | 89.6781 | 88.4423 | As: Ge-72 works only in KED. In Standard mode with chloride present it falls to about 81 % because a chlorine dimer (35Cl37Cl) adds counts at m/z 72. See the test below. |   |   |   |   |
| Routine STD | CCV | EL-26-015 CCV (43) | 1 | As | 104.369 | 96.6781 | 93.6707 | 90.8341 | 88.0532 | 86.1378 | So the change of As internal standard and the change to KED have to be made together. |   |   |   |   |
| Routine STD | MS | EL-26-016 LMG-2604-33-B MS | 50 | As | 114.001 | 82.3736 | 90.1997 | 82.6096 | 76.8509 | 74.0666 |   |   |   |   |   |
| Routine STD | CCV | EL-26-016 CCV (24) | 1 | As | 103.034 | 99.2997 | 97.3945 | 95.4549 | 95.025 | 93.8388 |   |   |   |   |   |
| Routine STD | CCV | EL-26-016 CCV (36) | 1 | As | 104.628 | 97.8379 | 96.3352 | 93.2272 | 91.3715 | 90.0822 | Tube | Mode | Dilution | % of blank: Sc-45 | % of blank: Ge-72 |
| Routine STD | MS | EL-26-016 TEC-2604-17-E MS | 50 | As | 104.757 | 86.7813 | 87.8093 | 82.3075 | 76.5197 | 75.3065 | ICS-Cl (NaCl only) | STD | 1 | 46.4431 | 63.5578 |
| Routine STD | CCV | EL-26-016 CCV (43) | 1 | As | 104.964 | 97.2531 | 94.6233 | 90.9861 | 88.1456 | 87.1 | BDO 1:50 rep1 | STD | 50 | 52.328 | 72.6571 |
| Routine STD | MS | EL-26-017 BDO-2604-35-M MS | 50 | As | 106.341 | 74.2858 | 85.0644 | 75.787 | 70.6738 | 67.1853 | BDO 1:50 rep1 | KED | 50 | 52.2287 | 59.6388 |
| Routine STD | MS | EL-26-017 BDO-2604-35-E MS | 50 | As | 109.715 | 76.6692 | 84.7305 | 76.6114 | 71.8366 | 68.2317 | VMB 1:100 rep1 | STD | 100 | 66.3003 | 78.815 |
| Routine STD | CCV | EL-26-017 CCV (24) | 1 | As | 102.071 | 97.2763 | 96.4865 | 94.3048 | 93.0073 | 91.9504 | VMB 1:100 rep1 | KED | 100 | 68.5646 | 73.351 |
| Routine STD | CCV | EL-26-017 CCV (36) | 1 | As | 102.377 | 95.2381 | 93.0883 | 89.2219 | 86.0568 | 84.7566 |   |   |   |   |   |
| Routine STD | CCV | EL-26-017 CCV (43) | 1 | As | 105.533 | 95.7553 | 92.327 | 87.55 | 84.3138 | 82.7659 |   |   |   |   |   |
| Trial STD | MS | BDO-2604-34 1:200 +1 ppb | 200 | As | 114.298 | 101.931 | 103.88 | 100.749 | 98.5868 | 97.2518 |   |   |   |   |   |
| Trial STD | CCV | CCV | 1 | As | 98.9229 | 98.6817 | 98.8807 | 98.7694 | 98.0755 | 98.3767 |   |   |   |   |   |
| Trial STD | MS | LMG-2604-33 1:200 +1 ppb | 200 | As | 105.175 | 93.3115 | 95.7576 | 92.1239 | 90.6773 | 91.3875 |   |   |   |   |   |
| Trial STD | CCV | CCV | 1 | As | 99.2385 | 98.1087 | 97.3489 | 95.7171 | 96.739 | 95.5949 |   |   |   |   |   |
| Trial STD | MS | TEC-2604-17 1:100 +1 ppb | 100 | As | 98.2629 | 89.5326 | 91.4939 | 87.1623 | 86.8403 | 86.0716 |   |   |   |   |   |
| Trial STD | MS | TEC-2604-17 1:200 +1 ppb | 200 | As | 100.751 | 96.7415 | 95.1025 | 95.0199 | 92.2819 | 91.912 |   |   |   |   |   |
| Trial STD | CCV | CCV | 1 | As | 99.8911 | 98.1734 | 98.2934 | 98.1986 | 96.7714 | 95.9492 |   |   |   |   |   |
| Trial STD | MS | TSS-2603-13 1:200 +1 ppb | 200 | As | 98.5342 | 95.8046 | 95.8767 | 94.7707 | 93.4989 | 93.0349 |   |   |   |   |   |
| Trial STD | CCV | CCV | 1 | As | 100.583 | 98.7328 | 97.1182 | 96.6523 | 96.2036 | 96.1677 |   |   |   |   |   |
| Trial STD | MS | VMB-2604-20 1:100 +1 ppb | 100 | As | 114.233 | 95.917 | 99.5681 | 93.8491 | 91.3125 | 88.5664 |   |   |   |   |   |
| Trial STD | MS | VMB-2604-20 1:200 +1 ppb | 200 | As | 102.909 | 93.9273 | 93.3667 | 90.3445 | 87.4903 | 86.3896 |   |   |   |   |   |
| Trial STD | CCV | CCV | 1 | As | 99.0545 | 97.4398 | 95.9221 | 95.5081 | 94.1485 | 94.7976 |   |   |   |   |   |
| Trial KED | MS | BDO-2604-34 1:200 +1 ppb | 200 | As | 104.319 | 98.1872 | 95.7609 | 93.9075 | 91.6385 | 88.8808 |   |   |   |   |   |
| Trial KED | CCV | CCV | 1 | As | 101.953 | 101.166 | 101.004 | 102.428 | 101.263 | 101.004 |   |   |   |   |   |
| Trial KED | MS | LMG-2604-33 1:200 +1 ppb | 200 | As | 100.368 | 93.6119 | 91.648 | 88.4395 | 86.7267 | 85.2847 |   |   |   |   |   |
| Trial KED | CCV | CCV | 1 | As | 103.136 | 101.391 | 100.805 | 101.203 | 100.05 | 99.2752 |   |   |   |   |   |

… (200 more rows and more columns in the original file)

**Sheet: 7 Blanks and LOQ**

| 7  Blanks, and the LOQ by QP-022 section 4.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOQ in solution = 10 x SD of at least 10 separately prepared method blanks from at least 3 runs. TM-014 and VR-014 used the lowest standard instead. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Method blanks, QC log (TM-014) |   |   |   |   |   | B. ICB and CCB, QC log (never prepared) |   |   |   |   |   | C. Method blanks re-evaluated |   |   |   |
| Batch | Blank | As | Cd | Hg | Pb | Batch | Blank | As | Cd | Hg | Pb | Set | Run | Tube | As |
| EL-25-101 | MB-1 | 0 | 0.018 | 0 | 0.201 | EL-25-101 | ICB | 0.005 | 0.017 | 0.02 | 0.188 | Routine STD | EL-26-010 | MB-1 | -0.0023 |
| EL-25-101 | MB-2 | -0.003 | 0.019 | 0.001 | 0.195 | EL-25-101 | CCB1 | -0.008 | 0.018 | 0.011 | 0.188 | Routine STD | EL-26-010 | MB-2 | -0.0016 |
| EL-25-102 | MB-1 | 0.02 | -0.011 | -0.001 | 0.316 | EL-25-101 | CCB2 | -0.009 | 0.017 | 0.012 | 0.188 | Routine STD | EL-26-011 | MB-1 | 0.0148 |
| EL-25-102 | MB-2 | 0.017 | -0.011 | 0.008 | 0.318 | EL-25-101 | CCB3 | -0.007 | 0.017 | 0.014 | 0.188 | Routine STD | EL-26-011 | MB-2 | 0.0015 |
| EL-25-103 | MB-1 | -0.082 | -0.104 | 0.007 | 0.164 | EL-25-102 | ICB | 0.012 | -0.013 | 0.015 | 0.309 | Routine STD | EL-26-012 | MB-1 | 0.0052 |
| EL-25-103 | MB-2 | -0.081 | -0.103 | 0.004 | 0.158 | EL-25-102 | CCB1 | 0.01 | -0.012 | 0.013 | 0.309 | Routine STD | EL-26-012 | MB-2 | 0.0135 |
| EL-25-103R | MB-1 | 0.045 | 0.01 | 0.008 | 0.309 | EL-25-102 | CCB2 | 0.008 | -0.013 | 0.013 | 0.31 | Routine STD | EL-26-013 | MB-1 | -0.0025 |
| EL-25-103R | MB-2 | 0.057 | 0.01 | 0.007 | 0.304 | EL-25-102 | CCB3 | 0.023 | -0.013 | 0.013 | 0.309 | Routine STD | EL-26-013 | MB-2 | -0.0086 |
| EL-25-104 | MB-1 | -0.002 | 0.056 | 0.007 | 0.196 | EL-25-103 | ICB | -0.071 | -0.106 | 0.024 | 0.153 | Routine STD | EL-26-014 | MB-1 | 0.0161 |
| EL-25-104 | MB-2 | -0.009 | 0.058 | 0.007 | 0.203 | EL-25-103 | CCB1 | -0.076 | -0.106 | 0.019 | 0.153 | Routine STD | EL-26-014 | MB-2 | 0.0165 |
| EL-25-104R | MB-1 | 0.006 | -0.077 | -0.002 | 0.168 | EL-25-103 | CCB2 | -0.074 | -0.107 | 0.018 | 0.153 | Routine STD | EL-26-015 | MB-1 | 0.0096 |
| EL-25-104R | MB-2 | 0.007 | -0.077 | -0.001 | 0.173 | EL-25-103 | CCB3 | -0.079 | -0.106 | 0.018 | 0.154 | Routine STD | EL-26-015 | MB-2 | 0.0101 |
| EL-25-105 | MB-1 | -0.026 | -0.036 | 0.014 | 0.21 | EL-25-103R | ICB | 0.047 | 0.009 | 0.026 | 0.299 | Routine STD | EL-26-016 | MB-1 | 0.0182 |
| EL-25-105 | MB-2 | -0.019 | -0.034 | 0.015 | 0.215 | EL-25-103R | CCB1 | 0.043 | 0.009 | 0.019 | 0.299 | Routine STD | EL-26-016 | MB-2 | 0.0171 |
| EL-25-106 | MB-1 | -0.002 | 0.036 | 0.007 | 0.183 | EL-25-103R | CCB2 | 0.05 | 0.01 | 0.023 | 0.3 | Routine STD | EL-26-017 | MB-1 | 0.0077 |
| EL-25-106 | MB-2 | 0.001 | 0.035 | 0.01 | 0.177 | EL-25-103R | CCB3 | 0.038 | 0.01 | 0.02 | 0.299 | Routine STD | EL-26-017 | MB-2 | 0.0158 |
| EL-25-107 | MB-1 | -0.033 | 0.015 | 0.002 | 0.291 | EL-25-104 | ICB | -0.012 | 0.055 | 0.024 | 0.189 | Trial STD | 22 Apr | MB-01 | 0.0032 |
| EL-25-107 | MB-2 | -0.045 | 0.017 | 0.001 | 0.291 | EL-25-104 | CCB1 | -0.016 | 0.056 | 0.017 | 0.189 | Trial STD | 22 Apr | MB-02 | 0.0108 |
| EL-26-001 | MB-1 | 0.014 | -0.038 | 0.012 | 0.191 | EL-25-104 | CCB2 | -0.017 | 0.055 | 0.018 | 0.189 | Trial STD | 22 Apr | MB-03 | 0.0015 |
| EL-26-001 | MB-2 | 0.016 | -0.039 | 0.014 | 0.19 | EL-25-104 | CCB3 | -0.02 | 0.057 | 0.019 | 0.189 | Trial STD | 22 Apr | MB-04 | 0.0024 |
| EL-26-002 | MB-1 | -0.009 | -0.035 | 0.009 | 0.293 | EL-25-104R | ICB | -0.011 | -0.078 | 0.016 | 0.16 | Trial STD | 22 Apr | MB-05 | 0.0093 |
| EL-26-002 | MB-2 | 0 | -0.034 | 0.007 | 0.295 | EL-25-104R | CCB1 | -0.005 | -0.079 | 0.011 | 0.161 | Trial STD | 22 Apr | MB-06 | 0.0073 |
| EL-26-003 | MB-1 | 0.03 | 0.072 | 0.013 | 0.327 | EL-25-104R | CCB2 | 0.004 | -0.078 | 0.01 | 0.161 | Trial STD | 22 Apr | MB-07 | 0.0127 |
| EL-26-003 | MB-2 | 0.024 | 0.073 | 0.018 | 0.326 | EL-25-104R | CCB3 | -0.001 | -0.079 | 0.009 | 0.161 | Trial STD | 22 Apr | MB-08 | -0.0009 |
| EL-26-004 | MB-1 | 0.097 | 0.021 | 0.008 | 0.137 | EL-25-105 | ICB | -0.023 | -0.038 | 0.03 | 0.202 | Trial STD | 22 Apr | MB-09 | 0.0092 |
| EL-26-004 | MB-2 | 0.093 | 0.02 | 0.007 | 0.142 | EL-25-105 | CCB1 | -0.022 | -0.037 | 0.022 | 0.202 | Trial STD | 22 Apr | MB-10 | 0.0112 |
| EL-26-005 | MB-1 | 0.001 | 0.067 | 0.011 | 0.213 | EL-25-105 | CCB2 | -0.026 | -0.038 | 0.024 | 0.202 | Trial KED | 22 Apr | MB-01 | 0.0022 |
| EL-26-005 | MB-2 | 0.012 | 0.067 | 0.011 | 0.218 | EL-25-105 | CCB3 | -0.018 | -0.036 | 0.022 | 0.202 | Trial KED | 22 Apr | MB-02 | 0.0031 |
| EL-26-005R | MB-1 | 0.109 | -0.018 | 0.008 | 0.238 | EL-25-106 | ICB | -0.002 | 0.034 | 0.025 | 0.169 | Trial KED | 22 Apr | MB-03 | 0.0022 |
| EL-26-005R | MB-2 | 0.114 | -0.016 | 0.006 | 0.241 | EL-25-106 | CCB1 | -0.008 | 0.034 | 0.018 | 0.17 | Trial KED | 22 Apr | MB-04 | 0.004 |
| EL-26-006 | MB-1 | -0.042 | -0.069 | 0.006 | 0.173 | EL-25-106 | CCB2 | -0.006 | 0.035 | 0.018 | 0.17 | Trial KED | 22 Apr | MB-05 | 0.0068 |
| EL-26-006 | MB-2 | -0.036 | -0.07 | 0.003 | 0.174 | EL-25-106 | CCB3 | -0.009 | 0.034 | 0.018 | 0.17 | Trial KED | 22 Apr | MB-06 | 0.0111 |
| EL-26-007 | MB-1 | -0.033 | -0.074 | 0.007 | 0.247 | EL-25-107 | ICB | -0.049 | 0.015 | 0.022 | 0.284 | Trial KED | 22 Apr | MB-07 | 0.0031 |
| EL-26-007 | MB-2 | -0.035 | -0.075 | 0.004 | 0.24 | EL-25-107 | CCB1 | -0.033 | 0.014 | 0.013 | 0.284 | Trial KED | 22 Apr | MB-08 | 0.0023 |
| EL-26-008 | MB-1 | -0.006 | 0.078 | 0.015 | 0.299 | EL-25-107 | CCB2 | -0.043 | 0.014 | 0.016 | 0.284 | Trial KED | 22 Apr | MB-09 | 0.0049 |
| EL-26-008 | MB-2 | 0.005 | 0.082 | 0.021 | 0.302 | EL-25-107 | CCB3 | -0.037 | 0.015 | 0.013 | 0.285 | Trial KED | 22 Apr | MB-10 | 0.003 |
| EL-26-009 | MB-1 | 0.019 | -0.009 | -0.002 | 0.219 | EL-26-001 | ICB | 0.005 | -0.041 | 0.028 | 0.182 |   |   |   |   |
| EL-26-009 | MB-2 | 0.031 | -0.01 | -0.003 | 0.216 | EL-26-001 | CCB1 | 0.009 | -0.041 | 0.019 | 0.182 |   |   |   |   |
| EL-26-009R | MB-1 | -0.002 | 0.04 | 0.011 | 0.239 | EL-26-001 | CCB2 | 0.009 | -0.041 | 0.023 | 0.182 |   |   |   |   |
| EL-26-009R | MB-2 | 0.005 | 0.04 | 0.007 | 0.235 | EL-26-001 | CCB3 | 0.005 | -0.04 | 0.027 | 0.182 |   |   |   |   |
| EL-26-010 | MB-1 | 0.001 | -0.038 | -0.003 | 0.206 | EL-26-002 | ICB | -0.014 | -0.037 | 0.022 | 0.275 |   |   |   |   |
| EL-26-010 | MB-2 | 0.001 | -0.036 | -0.005 | 0.199 | EL-26-002 | CCB1 | -0.015 | -0.037 | 0.017 | 0.276 |   |   |   |   |
| EL-26-011 | MB-1 | 0.018 | 0.027 | 0.01 | 0.224 | EL-26-002 | CCB2 | -0.018 | -0.036 | 0.021 | 0.276 |   |   |   |   |
| EL-26-011 | MB-2 | 0.004 | 0.027 | 0.02 | 0.228 | EL-26-002 | CCB3 | -0.003 | -0.036 | 0.021 | 0.276 |   |   |   |   |
| EL-26-011R | MB-1 | -0.008 | 0.039 | 0.003 | 0.234 | EL-26-003 | ICB | 0.016 | 0.072 | 0.029 | 0.315 |   |   |   |   |
| EL-26-011R | MB-2 | -0.02 | 0.037 | 0.012 | 0.235 | EL-26-003 | CCB1 | 0.013 | 0.072 | 0.024 | 0.314 |   |   |   |   |
| EL-26-012 | MB-1 | -0.038 | 0.005 | 0.003 | 0.302 | EL-26-003 | CCB2 | 0.026 | 0.072 | 0.027 | 0.315 |   |   |   |   |
| EL-26-012 | MB-2 | -0.03 | 0.002 | 0.003 | 0.299 | EL-26-003 | CCB3 | 0.024 | 0.072 | 0.026 | 0.314 |   |   |   |   |
| EL-26-013 | MB-1 | -0.004 | 0 | 0.012 | 0.171 | EL-26-004 | ICB | 0.082 | 0.019 | 0.025 | 0.129 |   |   |   |   |
| EL-26-013 | MB-2 | -0.011 | 0.001 | 0.011 | 0.175 | EL-26-004 | CCB1 | 0.08 | 0.019 | 0.018 | 0.13 |   |   |   |   |
| EL-26-014 | MB-1 | -0.009 | -0.03 | -0.001 | 0.205 | EL-26-004 | CCB2 | 0.087 | 0.019 | 0.019 | 0.13 |   |   |   |   |
| EL-26-014 | MB-2 | -0.009 | -0.028 | -0.002 | 0.198 | EL-26-004 | CCB3 | 0.104 | 0.02 | 0.019 | 0.13 |   |   |   |   |
| EL-26-015 | MB-1 | -0.04 | -0.02 | 0.003 | 0.268 | EL-26-005 | ICB | 0.006 | 0.066 | 0.028 | 0.204 |   |   |   |   |
| EL-26-015 | MB-2 | -0.04 | -0.019 | 0 | 0.27 | EL-26-005 | CCB1 | 0.016 | 0.068 | 0.024 | 0.205 |   |   |   |   |
| EL-26-016 | MB-1 | 0.02 | -0.004 | 0.006 | 0.33 | EL-26-005 | CCB2 | 0.011 | 0.068 | 0.027 | 0.205 |   |   |   |   |
| EL-26-016 | MB-2 | 0.019 | -0.004 | 0.008 | 0.335 | EL-26-005 | CCB3 | 0.013 | 0.068 | 0.024 | 0.206 |   |   |   |   |

… (64 more rows and more columns in the original file)

**Sheet: 8 Dilution**

| 8  Choosing the dilution: QP-022 4.1 against dissolved solids |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOQ per serving as % of the new limit = LOQ in solution x dilution x serving / 1000 / limit. QP-022 4.1 allows 30 %; 4.2 allows 50 % for one product only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. TM-014 now, LOQ by QP-022 4.3, 1:50 (% of new limit) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As 1:50 | Cd 1:50 | Hg 1:50 | Pb 1:50 |   |   |   |   |   |   |   |   |   |   |   |
| BDO | 1.6131 | 1.3895 | 0.3847 | 13.834 |   |   |   |   |   |   |   |   |   |   |   |
| BDL | 1.6131 | 1.3895 | 0.3847 | 13.834 |   |   |   |   |   |   |   |   |   |   |   |
| BDK | 3.2262 | 2.779 | 0.7694 | 27.6679 |   |   |   |   |   |   |   |   |   |   |   |
| LMG | 9.6785 | 8.337 | 2.3082 | 83.0038 |   |   |   |   |   |   |   |   |   |   |   |
| TEC | 19.3569 | 16.6741 | 4.6163 | 166.007 |   |   |   |   |   |   |   |   |   |   |   |
| TSS | 38.0686 | 32.7923 | 9.0788 | 326.481 |   |   |   |   |   |   |   |   |   |   |   |
| VMB | 19.3569 | 16.6741 | 4.6163 | 166.007 |   |   |   |   |   |   |   |   |   |   |   |
| B. TM-014 now, LOQ as stated in section 10, 1:50 (% of new limit) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As 1:50 | Cd 1:50 | Hg 1:50 | Pb 1:50 |   |   |   |   |   |   |   |   |   |   |   |
| BDO | 2.0833 | 1.5244 | 0.3125 | 12.5 |   |   |   |   |   |   |   |   |   |   |   |
| BDL | 2.0833 | 1.5244 | 0.3125 | 12.5 |   |   |   |   |   |   |   |   |   |   |   |
| BDK | 4.1667 | 3.0488 | 0.625 | 25 |   |   |   |   |   |   |   |   |   |   |   |
| LMG | 12.5 | 9.1463 | 1.875 | 75 |   |   |   |   |   |   |   |   |   |   |   |
| TEC | 25 | 18.2927 | 3.75 | 150 |   |   |   |   |   |   |   |   |   |   |   |
| TSS | 49.1667 | 35.9756 | 7.375 | 295 |   |   |   |   |   |   |   |   |   |   |   |
| VMB | 25 | 18.2927 | 3.75 | 150 |   |   |   |   |   |   |   |   |   |   |   |
| C. Proposed LOQ 0.05 ug/L (lowest standard), % of new limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As 1:50 | As 1:100 | As 1:200 | Cd 1:50 | Cd 1:100 | Cd 1:200 | Hg 1:50 | Hg 1:100 | Hg 1:200 | Pb 1:50 | Pb 1:100 | Pb 1:200 |   |   |   |
| BDO | 0.2083 | 0.4167 | 0.8333 | 0.1524 | 0.3049 | 0.6098 | 0.3125 | 0.625 | 1.25 | 1.25 | 2.5 | 5 |   |   |   |
| BDL | 0.2083 | 0.4167 | 0.8333 | 0.1524 | 0.3049 | 0.6098 | 0.3125 | 0.625 | 1.25 | 1.25 | 2.5 | 5 |   |   |   |
| BDK | 0.4167 | 0.8333 | 1.6667 | 0.3049 | 0.6098 | 1.2195 | 0.625 | 1.25 | 2.5 | 2.5 | 5 | 10 |   |   |   |
| LMG | 1.25 | 2.5 | 5 | 0.9146 | 1.8293 | 3.6585 | 1.875 | 3.75 | 7.5 | 7.5 | 15 | 30 |   |   |   |
| TEC | 2.5 | 5 | 10 | 1.8293 | 3.6585 | 7.3171 | 3.75 | 7.5 | 15 | 15 | 30 | 60 |   |   |   |
| TSS | 4.9167 | 9.8333 | 19.6667 | 3.5976 | 7.1951 | 14.3902 | 7.375 | 14.75 | 29.5 | 29.5 | 59 | 118 |   |   |   |
| VMB | 2.5 | 5 | 10 | 1.8293 | 3.6585 | 7.3171 | 3.75 | 7.5 | 15 | 15 | 30 | 60 |   |   |   |
| D. Proposed, LOQ measured from the 10 KED blanks (provisional), % of new limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As 1:50 | As 1:100 | As 1:200 | Cd 1:50 | Cd 1:100 | Cd 1:200 | Hg 1:50 | Hg 1:100 | Hg 1:200 | Pb 1:50 | Pb 1:100 | Pb 1:200 |   |   |   |
| BDO | 0.1162 | 0.2324 | 0.4648 | 0.0283 | 0.0566 | 0.1131 | 0.0807 | 0.1613 | 0.3227 | 0.9219 | 1.8438 | 3.6876 |   |   |   |
| BDL | 0.1162 | 0.2324 | 0.4648 | 0.0283 | 0.0566 | 0.1131 | 0.0807 | 0.1613 | 0.3227 | 0.9219 | 1.8438 | 3.6876 |   |   |   |
| BDK | 0.2324 | 0.4648 | 0.9297 | 0.0566 | 0.1131 | 0.2263 | 0.1613 | 0.3227 | 0.6453 | 1.8438 | 3.6876 | 7.3752 |   |   |   |
| LMG | 0.6973 | 1.3945 | 2.7891 | 0.1697 | 0.3394 | 0.6788 | 0.484 | 0.968 | 1.9359 | 5.5314 | 11.0629 | 22.1257 |   |   |   |
| TEC | 1.3945 | 2.7891 | 5.5781 | 0.3394 | 0.6788 | 1.3576 | 0.968 | 1.9359 | 3.8718 | 11.0629 | 22.1257 | 44.2514 |   |   |   |
| TSS | 2.7426 | 5.4852 | 10.9704 | 0.6675 | 1.335 | 2.67 | 1.9037 | 3.8073 | 7.6146 | 21.757 | 43.5139 | 87.0278 |   |   |   |
| VMB | 1.3945 | 2.7891 | 5.5781 | 0.3394 | 0.6788 | 1.3576 | 0.968 | 1.9359 | 3.8718 | 11.0629 | 22.1257 | 44.2514 |   |   |   |
| E. Suggestion S-1: 1:20 for all, with TM-014 LOQ as stated |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | As 1:20 | Cd 1:20 | Hg 1:20 | Pb 1:20 |   |   |   |   |   |   |   |   |   |   |   |
| BDO | 0.8333 | 0.6098 | 0.125 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| BDL | 0.8333 | 0.6098 | 0.125 | 5 |   |   |   |   |   |   |   |   |   |   |   |
| BDK | 1.6667 | 1.2195 | 0.25 | 10 |   |   |   |   |   |   |   |   |   |   |   |
| LMG | 5 | 3.6585 | 0.75 | 30 |   |   |   |   |   |   |   |   |   |   |   |
| TEC | 10 | 7.3171 | 1.5 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| TSS | 19.6667 | 14.3902 | 2.95 | 118 |   |   |   |   |   |   |   |   |   |   |   |
| VMB | 10 | 7.3171 | 1.5 | 60 |   |   |   |   |   |   |   |   |   |   |   |
| Amber = above 30 %; red = above 50 %. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F. What is in the tube, and the dilution chosen |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product | TDS % at 1:20 | TDS % at 1:50 (now) | TDS % at 1:100 | TDS % at 1:200 | Highest dilution allowed for Pb | Chosen dilution | TDS % at chosen | Cl mg/L at chosen | Br mg/L at chosen | LOQ in product ug/L | Pb LOQ ug/serving | Pb LOQ % of limit (0.05) | Pb LOQ % of limit (KED blanks) | As LOQ % of limit (0.05) | Cd at its limit, ug/L in tube |
| BDO | 1.81 | 0.724 | 0.362 | 0.181 | 1200 | 200 | 0.181 | 1285 | 10.75 | 10 | 0.025 | 5 | 3.6876 | 0.8333 | 8.2 |
| BDL | 1.745 | 0.698 | 0.349 | 0.1745 | 1200 | 200 | 0.1745 | 1270 | 11.55 | 10 | 0.025 | 5 | 3.6876 | 0.8333 | 8.2 |
| BDK | 0.88 | 0.352 | 0.176 | 0.088 | 600 | 100 | 0.176 | 1260 | 10.6 | 5 | 0.025 | 5 | 3.6876 | 0.8333 | 8.2 |
| LMG | 1.69 | 0.676 | 0.338 | 0.169 | 200 | 200 | 0.169 | 1255 | 0.225 | 10 | 0.15 | 30 | 22.1257 | 5 | 1.3667 |
| TEC | 0.68 | 0.272 | 0.136 | 0.068 | 100 | 100 | 0.136 | 815 | 6.1 | 5 | 0.15 | 30 | 22.1257 | 5 | 1.3667 |
| TSS | 0.17 | 0.068 | 0.034 | 0.017 | 50.8475 | 50 | 0.068 | 386 | 1.2 | 2.5 | 0.1475 | 29.5 | 21.757 | 4.9167 | 1.3898 |
| VMB | 1.525 | 0.61 | 0.305 | 0.1525 | 100 | 100 | 0.305 | 2130 | 17.5 | 5 | 0.15 | 30 | 22.1257 | 5 | 1.3667 |
| 1:200 brings the strong brines to 0.17-0.18 % solids. TEC and VMB cannot go to 1:200: lead would be at 44-60 % of the limit. At 1:100 VMB still carries 0.31 %, so it is the hardest matrix in the plan; |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| in the trial at 1:100 VMB spikes were recovered well in KED with the matched internal standards (As 101 %, Cd 100 %, Pb 100 %; sheet 6). TSS has to stay at 1:50; 1:100 would need an exception under 4.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cd at its limit stays below the top standard (10 ug/L) for every product. Hg at its limit in BDO, BDL, BDK would be above its top standard (1 ug/L): dilute and re-read. No lot has come near it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 9 Bromide**

| 9  Why arsenic reads high: bromide at m/z 82 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 81Br1H+ appears at m/z 82. The equation takes it for selenium, removes too much from m/z 77 and so corrects too little chloride at m/z 75. |   |   |   |   |   |   |
| A. VR-014 section 4, single solutions (2023) |   |   |   |   |   |   |
| Solution | mg/L | m/z 75 | m/z 77 | m/z 82 | Apparent As ug/L (VR-014) |   |
| Blank | 0 | 40 | 160 | 210 |   |   |
| Chloride | 5000 | 64350 | 20727 | 208 | 0 |   |
| Bromide (KBr) | 50 | 47 | 163 | 4228 | 1.25 |   |
| Selenium | 0.005 | 42 | 3014 | 3655 | -0.02 |   |
| As per mg/L Br, ug/L |   |   |   |   | 0.025 |   |
| The criterion in VR-014 and the daily ICS-Cl use NaCl only. The bromide result was recorded and not followed up. |   |   |   |   |   |   |
| B. Predicted from bromide content against the effect found in routine runs, ug/L As in product |   |   |   |   |   |   |
| Product | Br mg/L | Predicted = Br x F10 | Found: with TM-014 eq. minus Cl-only (routine, same internal standard) | Found, trial: STD minus KED, proposed dilution | As reported by TM-014, mean | Found as % of reported |
| BDO | 2150 | 53.75 | 48.3805 | 39.2582 | 151.672 | 31.8981 |
| BDL | 2310 | 57.75 | 51.8781 | not in trial | 147.453 | 35.1827 |
| BDK | 1060 | 26.5 | 25.0879 | not in trial | 76.7467 | 32.6892 |
| LMG | 45 | 1.125 | 1.2114 | -10.9228 | 171.088 | 0.7081 |
| TEC | 610 | 15.25 | 14.3783 | 10.795 | 46.3759 | 31.0038 |
| TSS | 60 | 1.5 | 1.3545 | 0.7443 | 9.55 | 14.1829 |
| VMB | 1750 | 43.75 | 38.877 | 32.8254 | 104.5 | 37.2029 |
| Correlation B with D |   |   | 0.9997 |   |   |   |
| Slope D on B (x 1000) |   |   | 22.3004 |   |   |   |
| VR-014 slope (x 1000) |   |   | 25 |   |   |   |
| Trial column also contains small differences in internal standard (Y-89 in Standard mode, Ge-72 in KED) and preparation scatter. |   |   |   |   |   |   |
| LMG and TSS are made with well brine (Br 45 and 60 mg/L) and show no effect; all north arm products do. |   |   |   |   |   |   |
| In KED m/z 77 fell from about 11,600 to 3 cps in BDO 1:50 (5,140 mg/L Cl): argon chloride is gone and no equation is needed. |   |   |   |   |   |   |
| C. Chloride load in the trial against the proposed tubes with 0.5 % v/v HCl (S-6) |   |   |   |   |   |   |
| Item | Cl mg/L |   |   |   |   |   |
| HCl, mol/L in bottle (assumed 37 %) | 12 |   |   |   |   |   |
| Cl from 0.5 % v/v HCl | 2127 |   |   |   |   |   |
| Largest Cl from product | 2130 |   |   |   |   |   |
| Worst proposed tube | 4257 |   |   |   |   |   |
| Trial tube BDO 1:50 in KED | 5140 |   |   |   |   |   |

**Sheet: 10 Aliquots**

| 10  Aliquot masses: volume actually delivered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: QC log, "Aliquot log" (bench sheets F-014-2). Delivered volume = mass / density. The set volume is 1.000 mL in every case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Key (batch\|tube) | Batch | Analyst | Tube | Product | Set mL | Mass g | Delivered mL | Product | Viscosity mPa.s | JA n | JA mean mL | JA shortfall % | LC n | LC mean mL | LC shortfall % |
| EL-25-101\|VMB-2511-01-B | EL-25-101 | JA | VMB-2511-01-B | VMB | 1 | 1.186 | 0.9737 | BDO | 9.8 | 39 | 0.9439 | 5.6097 | 92 | 0.9816 | 1.8397 |
| EL-25-101\|VMB-2511-01-M | EL-25-101 | JA | VMB-2511-01-M | VMB | 1 | 1.167 | 0.9581 | BDL | 9.1 | 17 | 0.9459 | 5.4133 | 22 | 0.9806 | 1.9392 |
| EL-25-101\|VMB-2511-01-E | EL-25-101 | JA | VMB-2511-01-E | VMB | 1 | 1.17 | 0.9606 | BDK | 2.9 | 21 | 0.9645 | 3.5451 | 21 | 0.9878 | 1.2168 |
| EL-25-101\|BDK-2511-01-B | EL-25-101 | JA | BDK-2511-01-B | BDK | 1 | 1.109 | 0.9805 | LMG | 12.6 | 83 | 0.9443 | 5.5671 | 48 | 0.9814 | 1.8611 |
| EL-25-101\|BDK-2511-01-B DUP | EL-25-101 | JA | BDK-2511-01-B DUP | BDK | 1 | 1.083 | 0.9576 | TEC | 2.3 | 42 | 0.9725 | 2.7524 | 24 | 0.9917 | 0.8326 |
| EL-25-101\|BDK-2511-01-M | EL-25-101 | JA | BDK-2511-01-M | BDK | 1 | 1.095 | 0.9682 | TSS | 1.1 | 24 | 0.9981 | 0.1916 | 24 | 0.9984 | 0.1631 |
| EL-25-101\|BDK-2511-01-E | EL-25-101 | JA | BDK-2511-01-E | BDK | 1 | 1.093 | 0.9664 | VMB | 6.7 | 38 | 0.9499 | 5.0104 | 33 | 0.9826 | 1.7416 |
| EL-25-101\|LMG-2511-01-B | EL-25-101 | JA | LMG-2511-01-B | LMG | 1 | 1.203 | 0.9647 |   |   |   |   |   |   |   |   |
| EL-25-101\|LMG-2511-01-M | EL-25-101 | JA | LMG-2511-01-M | LMG | 1 | 1.186 | 0.9511 |   |   |   |   |   |   |   |   |
| EL-25-101\|LMG-2511-01-E | EL-25-101 | JA | LMG-2511-01-E | LMG | 1 | 1.153 | 0.9246 | Reading: water passes the pipette check (0.998 and 0.999 mL) but thick brine is held back in the tip. |   |   |   |   |   |   |   |
| EL-25-101\|BDO-2511-01-B | EL-25-101 | JA | BDO-2511-01-B | BDO | 1 | 1.195 | 0.9469 | The thin product (TSS) is delivered in full by both analysts. The shortfall follows viscosity and analyst. |   |   |   |   |   |   |   |
| EL-25-101\|BDO-2511-01-M | EL-25-101 | JA | BDO-2511-01-M | BDO | 1 | 1.162 | 0.9208 | It is removed by calculating with the recorded mass: no purchase and no replicate preparation needed. |   |   |   |   |   |   |   |
| EL-25-101\|BDO-2511-01-E | EL-25-101 | JA | BDO-2511-01-E | BDO | 1 | 1.22 | 0.9667 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-B | EL-25-101 | JA | TSS-2511-01-B | TSS | 1 | 1.017 | 0.9951 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-B DUP | EL-25-101 | JA | TSS-2511-01-B DUP | TSS | 1 | 1.022 | 1 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-B MS | EL-25-101 | JA | TSS-2511-01-B MS | TSS | 1 | 1.019 | 0.9971 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-M | EL-25-101 | JA | TSS-2511-01-M | TSS | 1 | 1.019 | 0.9971 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-E | EL-25-101 | JA | TSS-2511-01-E | TSS | 1 | 1.021 | 0.999 |   |   |   |   |   |   |   |   |
| EL-25-101\|TSS-2511-01-E MS | EL-25-101 | JA | TSS-2511-01-E MS | TSS | 1 | 1.023 | 1.001 |   |   |   |   |   |   |   |   |
| EL-25-101\|TEC-2511-01-B | EL-25-101 | JA | TEC-2511-01-B | TEC | 1 | 1.089 | 0.9936 |   |   |   |   |   |   |   |   |
| EL-25-101\|TEC-2511-01-M | EL-25-101 | JA | TEC-2511-01-M | TEC | 1 | 1.057 | 0.9644 |   |   |   |   |   |   |   |   |
| EL-25-101\|TEC-2511-01-E | EL-25-101 | JA | TEC-2511-01-E | TEC | 1 | 1.06 | 0.9672 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-02-B | EL-25-102 | LC | TEC-2511-02-B | TEC | 1 | 1.081 | 0.9863 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-02-M | EL-25-102 | LC | TEC-2511-02-M | TEC | 1 | 1.083 | 0.9881 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-02-E | EL-25-102 | LC | TEC-2511-02-E | TEC | 1 | 1.087 | 0.9918 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-03-B | EL-25-102 | LC | TEC-2511-03-B | TEC | 1 | 1.079 | 0.9845 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-03-B DUP | EL-25-102 | LC | TEC-2511-03-B DUP | TEC | 1 | 1.089 | 0.9936 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-03-M | EL-25-102 | LC | TEC-2511-03-M | TEC | 1 | 1.09 | 0.9945 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-03-E | EL-25-102 | LC | TEC-2511-03-E | TEC | 1 | 1.089 | 0.9936 |   |   |   |   |   |   |   |   |
| EL-25-102\|TEC-2511-03-E MS | EL-25-102 | LC | TEC-2511-03-E MS | TEC | 1 | 1.088 | 0.9927 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-02-B | EL-25-102 | LC | BDO-2511-02-B | BDO | 1 | 1.219 | 0.9659 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-02-M | EL-25-102 | LC | BDO-2511-02-M | BDO | 1 | 1.23 | 0.9746 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-02-E | EL-25-102 | LC | BDO-2511-02-E | BDO | 1 | 1.229 | 0.9739 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-03-B | EL-25-102 | LC | BDO-2511-03-B | BDO | 1 | 1.235 | 0.9786 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-03-M | EL-25-102 | LC | BDO-2511-03-M | BDO | 1 | 1.241 | 0.9834 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDO-2511-03-E | EL-25-102 | LC | BDO-2511-03-E | BDO | 1 | 1.228 | 0.9731 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDL-2511-01-B | EL-25-102 | LC | BDL-2511-01-B | BDL | 1 | 1.246 | 0.9936 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDL-2511-01-B DUP | EL-25-102 | LC | BDL-2511-01-B DUP | BDL | 1 | 1.224 | 0.9761 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDL-2511-01-M | EL-25-102 | LC | BDL-2511-01-M | BDL | 1 | 1.21 | 0.9649 |   |   |   |   |   |   |   |   |
| EL-25-102\|BDL-2511-01-E | EL-25-102 | LC | BDL-2511-01-E | BDL | 1 | 1.229 | 0.9801 |   |   |   |   |   |   |   |   |
| EL-25-102\|VMB-2511-02-B | EL-25-102 | LC | VMB-2511-02-B | VMB | 1 | 1.204 | 0.9885 |   |   |   |   |   |   |   |   |
| EL-25-102\|VMB-2511-02-M | EL-25-102 | LC | VMB-2511-02-M | VMB | 1 | 1.197 | 0.9828 |   |   |   |   |   |   |   |   |
| EL-25-102\|VMB-2511-02-E | EL-25-102 | LC | VMB-2511-02-E | VMB | 1 | 1.183 | 0.9713 |   |   |   |   |   |   |   |   |
| EL-25-102\|VMB-2511-02-E MS | EL-25-102 | LC | VMB-2511-02-E MS | VMB | 1 | 1.205 | 0.9893 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-02-B | EL-25-103 | JA | LMG-2511-02-B | LMG | 1 | 1.227 | 0.984 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-02-B MS | EL-25-103 | JA | LMG-2511-02-B MS | LMG | 1 | 1.125 | 0.9022 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-02-M | EL-25-103 | JA | LMG-2511-02-M | LMG | 1 | 1.145 | 0.9182 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-02-E | EL-25-103 | JA | LMG-2511-02-E | LMG | 1 | 1.204 | 0.9655 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-02-E DUP | EL-25-103 | JA | LMG-2511-02-E DUP | LMG | 1 | 1.193 | 0.9567 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-03-B | EL-25-103 | JA | LMG-2511-03-B | LMG | 1 | 1.185 | 0.9503 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-03-M | EL-25-103 | JA | LMG-2511-03-M | LMG | 1 | 1.174 | 0.9415 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-03-E | EL-25-103 | JA | LMG-2511-03-E | LMG | 1 | 1.144 | 0.9174 |   |   |   |   |   |   |   |   |
| EL-25-103\|BDO-2511-04-B | EL-25-103 | JA | BDO-2511-04-B | BDO | 1 | 1.228 | 0.9731 |   |   |   |   |   |   |   |   |
| EL-25-103\|BDO-2511-04-M | EL-25-103 | JA | BDO-2511-04-M | BDO | 1 | 1.16 | 0.9192 |   |   |   |   |   |   |   |   |
| EL-25-103\|BDO-2511-04-E | EL-25-103 | JA | BDO-2511-04-E | BDO | 1 | 1.172 | 0.9287 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-04-B | EL-25-103 | JA | LMG-2511-04-B | LMG | 1 | 1.23 | 0.9864 |   |   |   |   |   |   |   |   |
| EL-25-103\|LMG-2511-04-B MS | EL-25-103 | JA | LMG-2511-04-B MS | LMG | 1 | 1.201 | 0.9631 |   |   |   |   |   |   |   |   |

… (471 more rows and more columns in the original file)

**Sheet: 11 CCV**

| 11  CCV failures: cause and effect of S-8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limits 90-110 % now. S-8 proposes 85-115 %. "Solids" = dissolved product solids sprayed per batch (g in the 22 product tubes), from aliquot mass and TDS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Batch | Seq | CCV | As % | Cd % | Hg % | Pb % | Fails 90-110 | Fails 85-115 | First-pass batch | By | Disposition | Solids g | CCV3 As % | CCV3 Pb % | Fails 90-110 |
| EL-25-101 | 24 | CCV1 | 97.67 | 102.11 | 100.9 | 101.85 | 0 | 0 | EL-25-101 | J. Aguilar | Accepted | 4.1514 | 94.45 | 105.12 | 0 |
| EL-25-101 | 36 | CCV2 | 95.49 | 102.81 | 102.4 | 105.11 | 0 | 0 | EL-25-102 | L. Cruz | Accepted | 5.7608 | 91.75 | 108.41 | 0 |
| EL-25-101 | 43 | CCV3 | 94.45 | 102.45 | 103 | 105.12 | 0 | 0 | EL-25-103 | J. Aguilar | Rejected | 7.1891 | 89.87 | 110.38 | 1 |
| EL-25-102 | 24 | CCV1 | 98.17 | 101.15 | 101.7 | 100.97 | 0 | 0 | EL-25-104 | L. Cruz | Rejected | 5.1088 | 91.22 | 110.02 | 1 |
| EL-25-102 | 36 | CCV2 | 93.38 | 103.71 | 106.7 | 107.16 | 0 | 0 | EL-25-105 | J. Aguilar | Accepted | 4.4864 | 94.89 | 106.33 | 0 |
| EL-25-102 | 43 | CCV3 | 91.75 | 104.37 | 106.6 | 108.41 | 0 | 0 | EL-25-106 | L. Cruz | Accepted | 5.3084 | 93.44 | 105.62 | 0 |
| EL-25-103 | 24 | CCV1 | 96.5 | 102.03 | 101.3 | 103.76 | 0 | 0 | EL-25-107 | J. Aguilar | Accepted | 4.693 | 93.53 | 104.31 | 0 |
| EL-25-103 | 36 | CCV2 | 92.9 | 103.44 | 104.9 | 108.55 | 0 | 0 | EL-26-001 | L. Cruz | Accepted | 5.1937 | 93.88 | 106.98 | 0 |
| EL-25-103 | 43 | CCV3 | 89.87 | 104.08 | 105.7 | 110.38 | 1 | 0 | EL-26-002 | J. Aguilar | Accepted | 6.0369 | 91.39 | 109.57 | 0 |
| EL-25-103R | 24 | CCV1 | 99.7 | 101.08 | 100.4 | 99.94 | 0 | 0 | EL-26-003 | L. Cruz | Accepted | 6.4048 | 91.35 | 109.8 | 0 |
| EL-25-103R | 36 | CCV2 | 96.69 | 100.59 | 102 | 100.5 | 0 | 0 | EL-26-004 | J. Aguilar | Accepted | 5.1812 | 92.17 | 109.19 | 0 |
| EL-25-103R | 43 | CCV3 | 97.31 | 100.98 | 103 | 102.38 | 0 | 0 | EL-26-005 | L. Cruz | Rejected | 7.6373 | 88.47 | 115.71 | 1 |
| EL-25-104 | 24 | CCV1 | 97.13 | 102.18 | 102.7 | 104.53 | 0 | 0 | EL-26-006 | J. Aguilar | Accepted | 5.1771 | 93.37 | 108.45 | 0 |
| EL-25-104 | 36 | CCV2 | 92.6 | 104.16 | 104.3 | 108.49 | 0 | 0 | EL-26-007 | L. Cruz | Accepted | 7.2865 | 91.24 | 108.88 | 0 |
| EL-25-104 | 43 | CCV3 | 91.22 | 104.99 | 107.4 | 110.02 | 1 | 0 | EL-26-008 | J. Aguilar | Accepted | 7.0823 | 91.03 | 109.64 | 0 |
| EL-25-104R | 24 | CCV1 | 99.38 | 100.46 | 100 | 99.71 | 0 | 0 | EL-26-009 | L. Cruz | Rejected | 6.5854 | 89.32 | 113.29 | 1 |
| EL-25-104R | 36 | CCV2 | 98.58 | 101.52 | 99.7 | 101.06 | 0 | 0 | EL-26-010 | J. Aguilar | Accepted | 5.2134 | 93.31 | 107.95 | 0 |
| EL-25-104R | 43 | CCV3 | 98.38 | 101.57 | 100.4 | 101.53 | 0 | 0 | EL-26-011 | L. Cruz | Rejected | 6.3363 | 91.88 | 110.46 | 1 |
| EL-25-105 | 24 | CCV1 | 98.44 | 101.19 | 102.4 | 100.79 | 0 | 0 | EL-26-012 | J. Aguilar | Accepted | 6.1163 | 92.64 | 107.58 | 0 |
| EL-25-105 | 36 | CCV2 | 95.07 | 102.7 | 104.1 | 106.21 | 0 | 0 | EL-26-013 | L. Cruz | Accepted | 5.9493 | 93.94 | 107.23 | 0 |
| EL-25-105 | 43 | CCV3 | 94.89 | 102.81 | 106.1 | 106.33 | 0 | 0 | EL-26-014 | J. Aguilar | Accepted | 6.3439 | 92.32 | 106.01 | 0 |
| EL-25-106 | 24 | CCV1 | 98.14 | 101.99 | 99.7 | 101.73 | 0 | 0 | EL-26-015 | L. Cruz | Accepted | 6.1169 | 93.44 | 104.61 | 0 |
| EL-25-106 | 36 | CCV2 | 93.33 | 102.76 | 102.6 | 106.15 | 0 | 0 | EL-26-016 | J. Aguilar | Accepted | 4.7026 | 93.9 | 105.94 | 0 |
| EL-25-106 | 43 | CCV3 | 93.44 | 102.83 | 105.5 | 105.62 | 0 | 0 | EL-26-017 | L. Cruz | Rejected | 6.0466 | 92.93 | 110.03 | 1 |
| EL-25-107 | 24 | CCV1 | 96.29 | 101.25 | 99.1 | 100.84 | 0 | 0 |   |   |   |   |   |   |   |
| EL-25-107 | 36 | CCV2 | 94.88 | 103.31 | 104.3 | 104.87 | 0 | 0 | Batches |   |   | 24 |   |   |   |
| EL-25-107 | 43 | CCV3 | 93.53 | 103.15 | 102.1 | 104.31 | 0 | 0 | Rejected at 90-110 |   |   | 6 |   |   |   |
| EL-26-001 | 24 | CCV1 | 97.22 | 101.6 | 99.4 | 101.8 | 0 | 0 | Rejected at 85-115 (S-8) |   |   | 1 |   |   |   |
| EL-26-001 | 36 | CCV2 | 93.97 | 102.16 | 102.7 | 104.82 | 0 | 0 | Correlation solids with CCV3 As |   |   | -0.7996 |   |   |   |
| EL-26-001 | 43 | CCV3 | 93.88 | 105.28 | 104.7 | 106.98 | 0 | 0 | Correlation solids with CCV3 Pb |   |   | 0.6609 |   |   |   |
| EL-26-002 | 24 | CCV1 | 96.82 | 101.14 | 102.8 | 102.91 | 0 | 0 | Mean CCV1 / CCV2 / CCV3 As |   |   | 97.4953 | 94.55 | 93.3103 |   |
| EL-26-002 | 36 | CCV2 | 93 | 101.91 | 104.9 | 106.28 | 0 | 0 | Mean CCV1 / CCV2 / CCV3 Pb |   |   | 102.032 | 105.878 | 107.197 |   |
| EL-26-002 | 43 | CCV3 | 91.39 | 103.23 | 105.4 | 109.57 | 0 | 0 | Mean solids per batch now, g |   |   | 5.8378 |   |   |   |
| EL-26-003 | 24 | CCV1 | 96.87 | 99.82 | 102.4 | 101.83 | 0 | 0 | Same samples at proposed dilutions, g |   |   | 1.8948 |   |   |   |
| EL-26-003 | 36 | CCV2 | 93.27 | 103.32 | 105 | 107.58 | 0 | 0 | Reduction % |   |   | 67.5426 |   |   |   |
| EL-26-003 | 43 | CCV3 | 91.35 | 103.57 | 107.5 | 109.8 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-004 | 24 | CCV1 | 96.95 | 101.9 | 101.2 | 102.95 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-004 | 36 | CCV2 | 94.91 | 102.92 | 102.3 | 107.07 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-004 | 43 | CCV3 | 92.17 | 103.9 | 104.3 | 109.19 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-005 | 24 | CCV1 | 94.49 | 102.07 | 105 | 105.12 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-005 | 36 | CCV2 | 90.24 | 107.01 | 108.2 | 114.15 | 1 | 0 |   |   |   |   |   |   |   |
| EL-26-005 | 43 | CCV3 | 88.47 | 105.78 | 110.1 | 115.71 | 1 | 1 |   |   |   |   |   |   |   |
| EL-26-005R | 24 | CCV1 | 98.31 | 101.32 | 100.3 | 100.46 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-005R | 36 | CCV2 | 96.77 | 101.77 | 102.9 | 102.55 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-005R | 43 | CCV3 | 97.63 | 101.67 | 101.4 | 103.44 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-006 | 24 | CCV1 | 97.92 | 100.75 | 101.6 | 101.21 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-006 | 36 | CCV2 | 94.8 | 102.1 | 102.9 | 104.82 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-006 | 43 | CCV3 | 93.37 | 104.45 | 105.3 | 108.45 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-007 | 24 | CCV1 | 97.11 | 102.48 | 102.3 | 102.61 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-007 | 36 | CCV2 | 92.86 | 103.22 | 105.4 | 108.48 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-007 | 43 | CCV3 | 91.24 | 104.02 | 107.1 | 108.88 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-008 | 24 | CCV1 | 97.72 | 102.25 | 103.4 | 103.26 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-008 | 36 | CCV2 | 93.08 | 103.97 | 107.3 | 108.44 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-008 | 43 | CCV3 | 91.03 | 103.48 | 105.8 | 109.64 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-009 | 24 | CCV1 | 96.23 | 102.07 | 103.7 | 105.09 | 0 | 0 |   |   |   |   |   |   |   |
| EL-26-009 | 36 | CCV2 | 91.11 | 104.84 | 107.2 | 110.11 | 1 | 0 |   |   |   |   |   |   |   |
| EL-26-009 | 43 | CCV3 | 89.32 | 104.53 | 106.6 | 113.29 | 1 | 0 |   |   |   |   |   |   |   |

… (33 more rows and more columns in the original file)

… (4 more sheets in the original file: 12 Positions, 13 Lots, 14 Days and shift, 15 Cost)
