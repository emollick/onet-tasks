# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SOP\_MG-021\_rev0\_needle\_DNA\_beads.docx

[Open the file](output/SOP_MG-021_rev0_needle_DNA_beads.docx) · Word document, 59 KB

#### 1. Purpose and scope

Extracts DNA from silica-dried, previous-season loblolly needles in 96-well format for the Eno Valley 50K array (project GS-26, 1,104 trees). Two plates per run, one run per day, two people. This revision is a draft for the pilot plate. Do not start production plates until the 12 June review gives a go. MG-014 stays in force for rust-marker PCR.

#### 2. Basis of the method

##### 2.1 Source method

The source is **R22** (Vandermolen et al. 2021): SDS lysis, potassium acetate precipitation and capture on carboxylated magnetic beads. It uses no organic solvent, runs in 96 wells with a multichannel pipette and a magnet, and was tested on 282 loblolly trees with previous-season needles.

Its weak point is purity. In our tissue R22 reports A260/A230 of 1.02, and Eno Valley needs 1.5. In the March run, call rate followed A260/A230 (r = 0.79, n = 24) far more than concentration (r = 0.31). R22 found that a second cleanup after lysis did not help. So the main change is two sorbitol washes before lysis (R26), which raised A260/A230 in loblolly from 1.04 to 1.88.

##### 2.2 Candidates passed over

| **Record**    | **Method**                                                  | **Why not**                                                                                                                                                                                           |
|---------------|-------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R07           | Large-scale CTAB                                            | Needs liquid nitrogen (EHS-23-06) and chloroform (EHS-26-03). Takes 1 g of fresh needle, and 12 samples per person per day is 92 person-days for 1,104 trees.                                         |
| R15           | 96-well CTAB                                                | Best loblolly yield of all (7.2 µg, A260/A230 1.71), but both chloroform steps are essential and chloroform is banned here (EHS-26-03). The authors tried beads in place of chloroform and it failed. |
| R31           | Silica membrane kits                                        | 0.6 to 1.1 µg per tree and A260/A230 of 0.58 to 0.91 in loblolly. Our March run matched this (0.86 µg, 0.64). List price US\$4.95 to 6.40 is over our US\$4.00 limit.                                 |
| R34           | Alkaline lysate                                             | DNA is single-stranded, sheared below 2 kb and under 2 ng/µL. Not suited to arrays or archiving, by the authors' own account.                                                                         |
| R02           | SDS–acetate miniprep                                        | The parent of R22. R22 adds bead capture and the 96-well format. No abstract or full text.                                                                                                            |
| R01, R03, R04 | Classic CTAB                                                | Same chemistry as R07 and R15, which both need chloroform. No abstract or full text.                                                                                                                  |
| R05, R10      | Phenol methods                                              | Phenol is banned (EHS-26-03). Abstract only, as are all the rows below.                                                                                                                               |
| R06, R25      | CTAB with chloroform                                        | Chloroform is banned. R25 also needs 500 mg of fresh needle and handles eight samples a day.                                                                                                          |
| R11, R18, R19 | Pressure cycling; 96-channel workstation; nuclei in agarose | We do not have the instruments for R11 or R18, and R18 was not tested on pine. R19 takes three days per sample.                                                                                       |
| R20           | Glass-fibre plates                                          | Below 0.5 µg in loblolly.                                                                                                                                                                             |
| R24           | Enzyme digestion                                            | Adds 12% yield for US\$2.80 per sample and leaves A260/A230 unchanged.                                                                                                                                |
| R33, R40      | Dipstick; chitosan beads                                    | R33 yield cannot be measured by fluorometry. R40 recovery ran from 20% to 85% between batches (n = 12).                                                                                               |
| R16, R42, R43 | Herbarium, protoplast and pollen DNA                        | Other tissues. R16 gives fragments under 500 bp and needs a three-day precipitation.                                                                                                                  |

R13 duplicates R12. R23 corrects an affiliation in R22 and leaves the procedure unchanged. R27 is superseded by R26.

##### 2.3 Changes made to R22

| **Change from source**                                                                                                                           | **Reason**                                                                                                                                                                            | **Support**                                                                                                                                                                      |
|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Input 20 mg, not 25 mg. All volumes × 0.8: lysis buffer 640 µL, acetate 213 µL, supernatant 480 µL, bead solution 480 µL, ethanol 2 × 640 µL | At 25 mg the tube would hold 1,067 µL, and cluster tubes leak above 1.0 mL when inverted. At 20 mg it holds 853 µL. The powder is also only known to be fine at up to 20 mg per tube. | R22: yield per mg did not change from 0.5 to 1.0 scale (P = 0.61). R29: tube fill; take no more than 60% of the volume (480 of 853 µL is 56%). R12 (abstract only): 20 mg limit. |
| 2\. Grind in 1.2 mL cluster tubes with one 4 mm ball at 25 Hz, not a square-well plate with two 5 mm balls at 30 Hz                              | The MG-M01 adapters do not take square-well plates. 25 Hz is the setting we already run with these tubes.                                                                             | R12 (abstract only): powder equally fine in both formats. **No published support for 25 Hz;** MG-014 practice only.                                                              |
| 3\. Two 800 µL sorbitol washes added before lysis                                                                                                | Removes phenolics before they bind DNA. A third wash adds only 0.05 to A260/A230 and costs 14% of yield.                                                                              | R26: A260/A230 1.04 to 1.88, yield 6.0 to 5.5 µg. 0.6 to 1.0 mL gave equal purity; 0.4 mL failed.                                                                                |
| 4\. Wash buffer carries 0.5% sodium metabisulfite, not the 1% 2-mercaptoethanol in R26                                                           | Anything holding 2-mercaptoethanol must stay in the fume hood (EHS-24-11). The centrifuge is outside it.                                                                              | R26: A260/A230 1.85 against 1.88. R39 (abstract only): add to buffer at pH 7.5 or above and use the same day.                                                                    |
| 5\. Wash spins 12 min at 4,000 rpm, not 5 min at 5,000 × g                                                                                       | MG-C03 stops at 4,000 rpm, which is 2,236 × g at 125 mm (1.118 × 10⁻⁵ × 12.5 cm × 4,000²).                                                                                            | R29: pellets lost were 22% at 5 min, 2% at 10 min and none at 12 min at 2,200 × g. Calculation: 25,000 × g·min ÷ 2,236 = 11.2 min.                                               |
| 6\. Clearing spin 40 min at 4,000 rpm and 4 °C, not 20 min at 4,000 × g                                                                          | Same rotor limit. A 20 min spin here leaves precipitate in about 14% of wells.                                                                                                        | R29: 1% of wells with carryover at 2,200 × g for 40 min at 4 °C, 9% at room temperature. Calculation: 2,236 × 40 = 89,440 × g·min; R22 used 80,000.                              |
| 7\. RNase A at 100 µg/mL in the lysis buffer                                                                                                     | R22 used none. Eno Valley requires RNase treatment, and RNA inflates absorbance.                                                                                                      | R38: 3% of RNA left, yield 99%, call rate 98.3%. At 20 µg/mL, 24% was left. **No published support for RNase together with metabisulfite;** the pilot checks it.                 |
| 8\. Elute in 50 µL, not 100 µL                                                                                                                   | In 100 µL a poor tree would read about 32 ng/µL, below the 40 ng/µL floor.                                                                                                            | R22: 50 µL recovered 96% of the DNA in 100 µL. 30 µL recovered 81%.                                                                                                              |
| 9\. Elute and dilute in low-EDTA TE (0.1 mM EDTA), not TE (1 mM)                                                                                 | Eno Valley limit is 0.1 mM EDTA.                                                                                                                                                      | R38: call rate 98.4% at 0.1 mM and 97.1% at 1 mM. SG-50K-04, section 1.                                                                                                          |
| 10\. Normalize to 50 ng/µL by dsDNA dye, with a second reading                                                                                   | R22 stops at elution. Eno Valley accepts 40 to 60 ng/µL by dye only.                                                                                                                  | R38; R32 (abstract only): dyes agree with digital PCR within 8%. SG-50K-04, section 1.                                                                                           |
| 11\. One batch of bead solution for pilot and production, tested on a DNA ladder                                                                 | The pilot then tests the batch that production will use.                                                                                                                              | R21 (abstract only): stable six months at 4 °C in the dark.                                                                                                                      |
| 12\. Low trees: two tubes per tree, bound separately and eluted one after the other in the same 50 µL                                            | Adds DNA without adding volume.                                                                                                                                                       | **No published support.** Tested in the pilot.                                                                                                                                   |

Bead washing, drying and elution temperature are otherwise as in R22. No paper has run all of these changes together. The nearest is R29, which used 15 to 20 mg of pine in cluster tubes at 0.6 to 0.8 scale with two sorbitol washes and a 40 min spin, and reached A260/A230 of 1.87. The pilot plate is the first test of the full set.

##### 2.4 Expected DNA per tree against need

| **Step**                                                                          | **Basis**                | **Average tree, µg**   | **Poor tree (10th percentile), µg** |
|-----------------------------------------------------------------------------------|--------------------------|------------------------|-------------------------------------|
| Published yield, 25 mg, previous-season loblolly                                  | R22, Table 2             | 6.20                   | 4.40                                |
| Input 20 mg                                                                       | × 0.80 (R22)             | 4.96                   | 3.52                                |
| Two sorbitol washes                                                               | × 5.5/6.0 (R26)          | 4.55                   | 3.23                                |
| RNase in lysis                                                                    | × 0.99 (R38)             | 4.50                   | 3.19                                |
| Elution in 50 µL                                                                  | × 0.96 (R22)             | 4.32 (86 ng/µL)        | 3.07 (61 ng/µL)                     |
| Left after beads and first readings                                               | 46 of 50 µL              | 3.98                   | 2.82                                |
| Left after second reading and gel                                                 | less 3 µL at 50 ng/µL    | 3.83                   | 2.67                                |
| **Need:** 25 µL at 50 ng/µL for the array (1.25 µg) plus the same for the archive | SG-50K-04; project sheet | **2.50**               | **2.50**                            |
| **Surplus**                                                                       |                          | **+1.33 (1.5 × need)** | **+0.17 (1.07 × need)**             |

The average tree is comfortable. The poor tree covers both aliquots with only 7% to spare, so some trees will fall short:

- **Cut-off.** A tree needs 2.50 µg in the eluate (50 ng/µL) to fill both aliquots inside the 40 to 60 ng/µL range. From 2.50 to 2.88 µg the aliquots go out at 43 to 50 ng/µL.

- **How many fall below it.** About 35 of 1,104 if our trees vary as in R22, or about 75 if they vary as much as in the March run (CV 32%). Both assume a normal distribution. These trees are repeated with two tubes (7.8).

- **March spread.** On that wider spread the poor tree gives 2.77 µg, or 55 ng/µL. It still fills both aliquots, at 48 ng/µL. The worst March tree gave 36% of the mean; here that would be 1.6 µg and a repeat.

- **Cross-check.** R26's own loblolly mean (5.5 µg from 25 mg after two washes) gives 4.2 µg by the same steps.

R30 (abstract only) says needles collected before mid-June are mostly previous-season growth, so the flush yield in R22 (8.1 µg) is not used here.

#### 3. Samples and plate layout

- Silica-dried, previous-season needles at 10:1 gel to tissue or better. Keep bags sealed at room temperature until weighing. Check for at least 200 mg per tree on receipt.

- Each production plate holds 92 trees, one extraction blank and one check clone (CR-7-1037, drawer 4). **G12 and H12 stay empty.** Load down columns from A1, skipping the blank and check wells.

- Put 24 trees of CR-0412, 22 of CR-0415, 25 of CR-0418 and 21 of CR-0421 on every plate, in random order. This uses all 1,104 trees over 12 plates and keeps plate and test effects apart.

- Record tree barcode against well before any tube is opened. Mark blanks BLANK on the manifest.

Blank and check wells. No well is used twice, and a turned plate does not match any other plate (reason: R28, abstract only).

| **Plate** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **9** | **10** | **11** | **12** |
|-----------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|--------|--------|
| Blank     | C2    | F9    | A5    | E11   | H3    | B8    | E6    | D10   | F1    | C7     | H9     | A12    |
| Check     | G4    | B3    | E8    | H2    | D6    | C11   | A8    | F5    | G11   | E1     | D3     | B7     |

**Run plan**

| **Date**             | **Work**                                                                                                                                                         |
|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| By 2 June            | Beads arrive if ordered 18 May (10 business days, with 25 May as a holiday). All other orders arrive by 22 May.                                                  |
| 3–5 June             | Make and test the bead solution. Weigh and mill the pilot plate.                                                                                                 |
| 8–10 June            | Pilot: extract on the 8th, measure and run the gel on the 9th, report on the 10th.                                                                               |
| 12 June              | Pilot review. Plates 1 and 2 weighed and milled by this date.                                                                                                    |
| 15–18 and 22–23 June | Twelve production plates, two per day. Each afternoon, weigh and mill the next two plates. The 19th (holiday) is left free.                                      |
| 24–26 June           | Repeats, two tubes per tree: one A plate and one B plate, up to 92 trees per day.                                                                                |
| 29 June – 2 July     | Load array plates, seal archive plates, finish gels and manifest.                                                                                                |
| 6–8 July             | Ship on dry ice. Eno Valley takes shipments Monday to Wednesday only, so Wednesday 8 July is the last day for our slot. Ship on the 6th if the plates are ready. |

#### 4. Safety

- Lab coat, nitrile gloves and eye protection throughout.

- No chloroform, phenol or other banned solvent is used (EHS-26-03). Do not bring in 2-mercaptoethanol (EHS-24-11) or liquid nitrogen (EHS-23-06).

- **Sodium metabisulfite gives off sulfur dioxide in acid.** Use the potassium acetate as made, with no acetic acid. Keep wash and lysis waste away from acid and from bleach. Anyone with asthma or sulfite sensitivity should not weigh the powder.

- Ethanol: no more than 1 L of 80% or stronger on the open bench (EHS-25-02). Two plates need 270 mL of 80%. Keep one 500 mL bottle of absolute out at most. No flames.

- Cluster tubes are rated to 3,000 × g. This method runs them at 2,236 × g.

- Allow mill adapters to stop fully before opening.

#### 5. Equipment

Bead mill MG-M01 (two cluster tube racks), plate centrifuge MG-C03 (4,000 rpm = 2,236 × g; 1,900 rpm = 505 × g), incubating plate shaker MG-H04 with clamp lid, water bath MG-H01, ring magnets MG-B11 and B12 (deep-well and PCR plates only), 8-channel pipettes (10, 200 and 1,200 µL), plate fluorometer MG-R02, microvolume spectrophotometer MG-R01, gel rig MG-G02, balance MG-W01, freezers at −20 °C and −80 °C. The fume hood is not needed.

#### 6. Reagents and solutions

##### 6.1 Recipes

Per plate is 96 wells plus 10%. Whole job is 13 plates plus 10% (1,373 samples). Bring each solution to volume with molecular-grade water.

| **Component**                                                                                                                                                                         | **Final** | **Per plate** | **Two-plate day** | **Whole job** |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|---------------|-------------------|---------------|
| **Sorbitol wash buffer** · 2 × 800 µL per sample · use at room temperature. Make the base up to a week ahead and keep at 4 °C. Add metabisulfite on the day and discard what is left. |           |               |                   |               |
| Tris-HCl pH 8.0, 1 M, mL                                                                                                                                                              | 100 mM    | 16.9          | 33.8              | 220           |
| Sorbitol, g                                                                                                                                                                           | 0.35 M    | 10.8          | 21.5              | 140           |
| EDTA pH 8.0, 0.5 M, mL                                                                                                                                                                | 5 mM      | 1.69          | 3.38              | 22.0          |
| PVP-40, g                                                                                                                                                                             | 1% w/v    | 1.69          | 3.38              | 22.0          |
| Sodium metabisulfite, g (on the day)                                                                                                                                                  | 0.5% w/v  | 0.84          | 1.69              | 11.0          |
| **Final volume, mL**                                                                                                                                                                  |           | **169**       | **338**           | **2,196**     |
| **Lysis buffer** · 640 µL per sample · use at 65 °C. Keep the base at room temperature, because SDS falls out in the cold. Add metabisulfite on the day and RNase A just before use.  |           |               |                   |               |
| Tris-HCl pH 8.0, 1 M, mL                                                                                                                                                              | 100 mM    | 6.76          | 13.5              | 87.9          |
| EDTA pH 8.0, 0.5 M, mL                                                                                                                                                                | 50 mM     | 6.76          | 13.5              | 87.9          |
| Sodium chloride, g                                                                                                                                                                    | 500 mM    | 1.97          | 3.95              | 25.7          |
| SDS, 20%, mL                                                                                                                                                                          | 1.25% w/v | 4.22          | 8.45              | 54.9          |
| PVP-40, g                                                                                                                                                                             | 1% w/v    | 0.68          | 1.35              | 8.79          |
| Sodium metabisulfite, g (on the day)                                                                                                                                                  | 0.5% w/v  | 0.34          | 0.68              | 4.39          |
| RNase A, 100 mg/mL, µL (just before use)                                                                                                                                              | 100 µg/mL | 67.6          | 135               | 879           |
| **Final volume, mL**                                                                                                                                                                  |           | **67.6**      | **135**           | **879**       |
| **Potassium acetate, 5 M** · 213 µL per sample · use at 4 °C. Do not adjust the pH and do not add acid.                                                                               |           |               |                   |               |
| Potassium acetate, g                                                                                                                                                                  | 5 M       | 11.1          | 22.1              | 144           |
| **Final volume, mL**                                                                                                                                                                  |           | **22.5**      | **45.0**          | **293**       |
| **Bead solution** · 480 µL per sample · use at room temperature. Make one batch for the whole job (6.2). Keep at 4 °C in the dark. Do not freeze.                                     |           |               |                   |               |
| PEG 8000, g                                                                                                                                                                           | 20% w/v   | 10.1          | 20.3              | 132           |
| Sodium chloride, g                                                                                                                                                                    | 2.5 M     | 7.41          | 14.8              | 96.3          |
| Tris-HCl pH 8.0, 1 M, mL                                                                                                                                                              | 10 mM     | 0.51          | 1.01              | 6.59          |
| EDTA pH 8.0, 0.5 M, mL                                                                                                                                                                | 1 mM      | 0.10          | 0.20              | 1.32          |
| Tween-20, µL                                                                                                                                                                          | 0.05%     | 25.3          | 50.7              | 329           |
| Carboxylated beads, 50 mg/mL, rinsed, mL                                                                                                                                              | 1 mg/mL   | 1.01          | 2.03              | 13.2          |
| **Final volume, mL**                                                                                                                                                                  |           | **50.7**      | **101**           | **659**       |
| **Ethanol, 80%** · 2 × 640 µL per sample · use at room temperature. Make on the day.                                                                                                  |           |               |                   |               |
| Ethanol, absolute, mL                                                                                                                                                                 | 80% v/v   | 108           | 216               | 1,406         |
| **Final volume, mL**                                                                                                                                                                  |           | **135**       | **270**           | **1,757**     |
| **Low-EDTA TE** (bought; 10 mM Tris-HCl pH 8.0, 0.1 mM EDTA) · 50 µL to elute and up to 70 µL to dilute                                                                               |           |               |                   |               |
| Low-EDTA TE, mL                                                                                                                                                                       | as bought | 12.7          | 25.3              | 165           |

The metabisulfite pulls the buffer pH down to about 7.2 by calculation. R22 and R26 do not report correcting this, so use the buffers as made.

##### 6.2 Bead solution: one batch, 660 mL

a\. Pool the 4 mL of beads on the shelf with the new 15 mL bottle. Vortex 1 min. Put 138 µL in each well of one PCR plate (13.2 mL in all).

b\. Rinse at room temperature: 5 min on MG-B11, draw off, add 150 µL TE, mix ten strokes. Do this three times in all. After the last draw-off, suspend each well in 138 µL TE and pool.

c\. Dissolve the PEG, sodium chloride, Tris and EDTA in about 350 mL of water at room temperature. Add the Tween-20 and the rinsed beads and bring to 660 mL.

d\. Test before use: mix 50 µL of DNA ladder in TE with 50 µL of bead solution in a PCR plate. Stand 10 min, magnet 5 min, wash twice with 150 µL of 80% ethanol, dry 5 min, and elute in 50 µL low-EDTA TE at 55 °C for 10 min. Accept if every band of 500 bp or more is present on the gel and the dye reading shows 80% or more recovered. (Test: R21. The two limits are ours.)

##### 6.3 Stock and order list for Monday 18 May

| **Item**                                              | **Unit** | **Per plate** | **Whole job** | **On shelf** | **Short** | **Buy**           | **US\$**  |
|-------------------------------------------------------|----------|---------------|---------------|--------------|-----------|-------------------|-----------|
| **Chemicals**                                         |          |               |               |              |           |                   |           |
| Sorbitol                                              | g        | 10.8          | 140           | 480          | –         | –                 | –         |
| PVP-40                                                | g        | 2.37          | 30.8          | 12           | 18.8      | **1 × 100 g**     | **58**    |
| Sodium metabisulfite                                  | g        | 1.18          | 15.4          | 95           | –         | –                 | –         |
| Sodium chloride                                       | g        | 9.38          | 122           | 1,400        | –         | –                 | –         |
| Potassium acetate                                     | g        | 11.1          | 144           | 80           | 63.7      | **1 × 500 g**     | **62**    |
| PEG 8000                                              | g        | 10.1          | 132           | 450          | –         | –                 | –         |
| Carboxylated beads, 50 mg/mL                          | mL       | 1.01          | 13.2          | 4            | 9.18      | **1 × 15 mL**     | **640**   |
| RNase A, 100 mg/mL                                    | mL       | 0.07          | 0.88          | 2            | –         | –                 | –         |
| SDS, 20%                                              | mL       | 4.22          | 54.9          | 500          | –         | –                 | –         |
| Tris-HCl pH 8.0, 1 M                                  | mL       | 24.2          | 314           | 1,000        | –         | –                 | –         |
| EDTA pH 8.0, 0.5 M                                    | mL       | 8.55          | 111           | 500          | –         | –                 | –         |
| Tween-20                                              | mL       | 0.03          | 0.33          | 100          | –         | –                 | –         |
| Ethanol, absolute                                     | mL       | 108           | 1,406         | 2,000        | –         | –                 | –         |
| Low-EDTA TE                                           | mL       | 12.7          | 165           | 500          | –         | –                 | –         |
| TE (bead rinse only)                                  | mL       | –             | 56.4          | 850          | –         | –                 | –         |
| dsDNA dye kit                                         | assays   | 208           | 2,975         | 2,000        | 975       | **1 × 1,000**     | **285**   |
| **Plastics**                                          |          |               |               |              |           |                   |           |
| Cluster tubes with caps                               | racks    | 1             | 15            | 10           | 5         | **1 × 5 racks**   | **78**    |
| Steel balls, 4 mm                                     | each     | 96            | 1,373         | 5,000        | –         | –                 | –         |
| Deep-well plates, 2.2 mL (1 extra for the pilot)      | plates   | 1             | 16            | 16           | –         | **1 × 25 plates** | **122**   |
| PCR plates, full skirt (2 per plate, 1 bead rinse)    | plates   | 2             | 30            | 40           | –         | –                 | –         |
| Foil seals (5 per plate)                              | each     | 5             | 72            | 100          | –         | –                 | –         |
| Filter tips, 1,200 µL (5 racks per plate)             | racks    | 5             | 72            | 38           | 34        | **5 × 10 racks**  | **370**   |
| Filter tips, 200 µL (5 racks per plate, 1 bead rinse) | racks    | 5             | 73            | 60           | 13        | **2 × 10 racks**  | **116**   |
| **Total to order**                                    |          |               |               |              |           |                   | **1,731** |

- **Amounts.** Per plate and whole job include the 10% for chemicals. For plastics and dye, per plate is the count used and the 10% is in the whole job. Dye: 96 wells read twice plus 16 standards.

- **Beads set the date.** They take 10 business days. Ordered on 18 May they arrive on 2 June, four working days before the pilot. If they are late, the 4 mL on the shelf is enough for the pilot plate alone (1.0 mL).

- **1,200 µL tips.** Four packs cover the shortfall. The fifth is there because the soils group draws on the same shelf. Please also set the 38 racks aside for GS-26.

- **Deep-well plates.** The 16 on the shelf cover the job exactly, with none spare. The pack is there so that one damaged plate does not stop a run.

- **Cost.** Reagents and plastics used, at list price with the 10%: **US\$2.52 per well**, or US\$2.85 per production tree with the pilot included. The limit is US\$4.00. Items not on the lab sheet are not priced in.

- **Repeats.** The 10% covers repeats for about 60 trees. If the pilot points to more, or is a no-go, order on 12 June: 1 pack of cluster tubes and 1 dye kit (US\$363). They arrive by 18 June.

Needed but not on the lab sheet. **Latoya, please check these on Monday:**

| **Item**                                                                                     | **Whole job**          |
|----------------------------------------------------------------------------------------------|------------------------|
| Filter tips, 10 µL (for all 1 µL readings and gel loading)                                   | 43 racks (3 per plate) |
| Assay plates for the fluorometer                                                             | 29 (2 per plate)       |
| Agarose, gel stain, loading dye, size marker with bands at 10 kb and above                   | 13 gels plus repeats   |
| DNA ladder with bands from 100 bp up, for the bead test                                      | 1 tube                 |
| Reagent troughs, molecular-grade water, 50 mL tubes, PCR mix for the two MG-014 control loci | As for MG-014          |
| Dry ice and shipper                                                                          | For 6 to 8 July        |

#### 7. Procedure

Volumes are per tube or well. Room temperature (RT) is 20 to 24 °C. Two plates run side by side: one person per rack. Use a fresh tip for every well unless a step says otherwise. Balance a single plate in MG-C03 with a rack of used or spare tubes filled with water to the same weight.

##### 7.1 Weigh and grind (day before)

1.  Cut needles to 5 mm or less. Weigh **20 mg (± 1 mg)** into a 1.2 mL cluster tube with **one 4 mm steel ball**. Check well: 20 mg of CR-7-1037. Blank: ball only. Cap.

2.  Mill in MG-M01 at **25 Hz for 60 s**, RT. Turn the rack end for end and mill for a further **60 s**. If pieces of needle are still visible, mill for 60 s more and note it.

3.  Spin **1 min at 1,900 rpm (505 × g)**, RT. *Stop point:* dry powder keeps over silica at −20 °C for a month (R15). Warm the closed rack to RT before opening.

##### 7.2 Set up (morning)

4.  Set MG-H01 and MG-H04 to **65 °C** and MG-C03 to **22 °C**. Add metabisulfite to the wash buffer and lysis buffer. Warm the lysis buffer to 65 °C. Put the potassium acetate at **4 °C** and the bead solution at RT for at least 30 min. Make the 80% ethanol.

##### 7.3 Sorbitol washes

5.  Add **800 µL sorbitol wash buffer**, RT, without touching the tube. Cap. Shake by hand for **1 min** until no dry powder is left. Do not use the mill from here on, because wet milling could break the nuclei and lose DNA.

6.  Spin **12 min at 4,000 rpm (2,236 × g), 22 °C**.

7.  Draw off **750 µL** with the tips well above the pellet, and discard. Do not pour. Keep the tip rack for step 8, same tip to same tube.

8.  Second wash: repeat steps 5 to 7 with **800 µL**, **1 min** shaking, **12 min at 4,000 rpm, 22 °C**, and draw off **750 µL**. The liquid should now be pale yellow. Leave no more than 50 µL. **Start a timer: lysis buffer must be in within 15 min**, or the pellets brown and lose purity (R26).

##### 7.4 Lyse and clear

9.  Add RNase A to the hot lysis buffer (68 µL per plate) and swirl. Add **640 µL at 65 °C**. Cap. Shake by hand until the pellet has broken up, about **1 min**.

10. Hold at **65 °C for 30 min** in MG-H04 under the clamp lid. Invert the rack five times at 10 min and at 20 min. At the start, set MG-C03 to **4 °C**.

11. Spin **1 min at 1,900 rpm (505 × g)** to clear the caps. Add **213 µL of 5 M potassium acetate at 4 °C**. Cap and invert **20 times**. Hold on ice for **10 min**.

12. Spin **40 min at 4,000 rpm (2,236 × g), 4 °C**. Do not shorten this spin. Take the racks straight to the bench and do not tilt them.

##### 7.5 Bind

13. Move **480 µL** of clear supernatant to a 2.2 mL deep-well plate, RT. Enter beside the surface film and stop well above the pellet. Note any well with visible white flakes.

14. Swirl the bead solution until it is even. Add **480 µL**, RT. Mix with **ten slow strokes**. Stand **10 min at RT**.

15. Put on the ring magnet (MG-B11 or B12) for **5 min at RT**, or until clear. Draw off all the liquid (**960 µL**) and discard. Keep the tip rack for step 16, same tip to same well.

##### 7.6 Wash and elute


… (the rest is in the original file)
