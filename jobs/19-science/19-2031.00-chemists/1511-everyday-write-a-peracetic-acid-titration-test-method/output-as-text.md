# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QC-TM-047\_Rev0\_PAA\_Peroxide\_Cerium.docx

[Open the file](output/QC-TM-047_Rev0_PAA_Peroxide_Cerium.docx) · Word document, 53 KB

| **Approval**      | **Name**   | **Signature** | **Date** |
|-------------------|------------|---------------|----------|
| Author            | F. Mensah  |               |          |
| QC Supervisor     | D. Oliver  |               |          |
| Technical Manager | J. Aguilar |               |          |
| Document Control  | D. Foster  |               |          |

#### 1 Scope

This method determines peracetic acid (PAA) and hydrogen peroxide, in % w/w, in two CreekGuard concentrates at release. Both results come from one flask. It is written for one lot in duplicate.

| **Product**      | **Code** | **PAA range, % w/w** | **H₂O₂ range, % w/w** |
|------------------|----------|----------------------|-----------------------|
| CreekGuard 15/10 | CG-1510  | 14.5 to 16.5         | 9.5 to 11.0           |
| CreekGuard 22/5  | CG-2205  | 21.0 to 23.5         | 4.5 to 6.0            |

Do not use it for diluted use solutions, which are tested in the field by QC-TM-022, or for any product not in the table.

#### 2 Referenced documents

| **Document**              | **Title or use**                                                          |
|---------------------------|---------------------------------------------------------------------------|
| QC-TM-018 Rev 3           | PAA and hydrogen peroxide by permanganate. **Superseded by this method.** |
| FPS-1510 Rev 5            | Finished product specification, CreekGuard 15/10                          |
| FPS-2205 Rev 3            | Finished product specification, CreekGuard 22/5                           |
| WI-QC-07                  | Release testing of PAA blends                                             |
| BC-PAA                    | Batch card, PAA blends                                                    |
| QC-TM-022                 | PAA in use solutions by drop test                                         |
| QA-P-004 Rev D            | Preparing and approving laboratory test methods                           |
| QA-P-011                  | Control of nonconforming lots                                             |
| EHS-P-012                 | Laboratory chemical waste                                                 |
| LNB-212, entries 41 to 48 | Development notebook for this method                                      |
| QC-TM-047 study workbook  | Precision and bias calculations, filed with this method                   |

**Documents to change at release**

| **Document**         | **Change**                                                                  |
|----------------------|-----------------------------------------------------------------------------|
| FPS-1510 Rev 5       | Test method for PAA and for hydrogen peroxide: QC-TM-018 becomes QC-TM-047. |
| FPS-2205 Rev 3       | Test method for PAA and for hydrogen peroxide: QC-TM-018 becomes QC-TM-047. |
| WI-QC-07             | Method number, and any step or duplicate limit taken from QC-TM-018.        |
| BC-PAA and QC-TM-022 | Check both for a reference to QC-TM-018; change it if there is one.         |
| QC-TM-018 Rev 3      | Withdraw. Its two products are both covered here.                           |

#### 3 Summary of method

The sample goes into cold dilute sulfuric acid. Hydrogen peroxide is titrated with ceric sulfate to the ferroin endpoint. PAA does not react with cerium(IV) in the cold acid.

> H₂O₂ + 2 Ce⁴⁺ → O₂ + 2 Ce³⁺ + 2 H⁺

Potassium iodide is then added to the same flask. PAA oxidizes it to iodine, and the iodine is titrated with sodium thiosulfate to a starch endpoint.

> CH₃CO₃H + 2 I⁻ + 2 H⁺ → CH₃CO₂H + I₂ + H₂O
>
> I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻

#### 4 Interferences and critical conditions

Sizes are in % w/w absolute, from the notebook entry shown. The flask is cold and the clock is short for one reason: PAA turns into hydrogen peroxide in the flask (CH₃CO₃H + H₂O → CH₃CO₂H + H₂O₂), so PAA reads low and peroxide reads high.

| **Condition**                                    | **Keep to**                                                | **If it is missed**                                                   | **Size of the error**                                                                                     |
|--------------------------------------------------|------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **Flask temperature**                            | 10 °C or below from sample addition to the cerium endpoint | PAA low, H₂O₂ high                                                    | At 15 °C: PAA −0.2, H₂O₂ +0.1. At 24 °C: PAA −0.7, H₂O₂ +0.3 (entry 42)                                   |
| **Time from sample addition to cerium endpoint** | 5 min or less. Weigh one, titrate one.                     | PAA low, H₂O₂ high                                                    | Wait before titrating of 5 min: PAA −0.07, H₂O₂ +0.05. 10 min: −0.2, +0.1. 20 min: −0.5, +0.25 (entry 43) |
| **Cerium overshoot**                             | Not more than one drop                                     | Both high. Leftover cerium also frees iodine, so it is counted twice. | Each 0.05 mL drop: PAA +0.05, H₂O₂ +0.03. 0.20 mL: PAA +0.2, H₂O₂ +0.1 (entry 45)                         |
| **Standing after KI**                            | Titrate at once                                            | PAA high. Air oxidizes the iodide.                                    | 5 min: +0.04. 10 min: +0.12 (entry 45)                                                                    |
| **Last color change**                            | Stop at orange                                             | PAA high if you carry on looking for colorless                        | Not measured                                                                                              |
| **Ice**                                          | DI ice from FZ-1 only                                      | Blank goes up and varies; both results unreliable                     | Break room ice gave blanks of 0.16 mL Ce and 0.14 mL thiosulfate (entry 46)                               |
| **Ferroin**                                      | 3 drops                                                    | 1 drop is hard to see. 6 drops raises the blank.                      | Not measured (entry 45)                                                                                   |
| **KI solution**                                  | Colorless, less than 1 week old                            | PAA and the blank high. Yellow means free iodine.                     | Not measured                                                                                              |
| **Ammonium molybdate**                           | Never add it                                               | PAA high. It makes leftover peroxide react with the iodide.           | Not measured (entry 45)                                                                                   |
| **Metal**                                        | No needle, no stainless probe                              | Both low. Metal decomposes the sample.                                | Not measured                                                                                              |
| **Weighing**                                     | By difference from a closed syringe                        | Weight unreliable. An open beaker loses vapor and the balance drifts. | Not measured (entry 44)                                                                                   |

#### 5 Safety

**The sample.** PAA concentrate is an organic peroxide (type F) and an oxidizing liquid. It causes severe skin burns and eye damage, is harmful if swallowed, inhaled or on the skin, and its vapor irritates the eyes, nose and throat. Keep it away from heat, metals, alkalis, reducing agents and anything that burns. Never put sample back in the tank, the sample bottle or the retain.

**The reagents.** Concentrated and 5% sulfuric acid and the ceric sulfate solution are corrosive. Always add acid to water. Ceric sulfate and potassium iodate are oxidizers. Do not let undiluted sample touch the KI, thiosulfate or ferroin bottles.

**Wear** chemical splash goggles, face shield, butyl or neoprene gloves and a lab apron. Open, draw and titrate samples in hood H-2.

**Splash on skin or in eyes.** Flush with water for 15 minutes and take off wet clothing. Get medical help for any eye splash or burn. Then report it; on third shift call Donald Oliver, 334-555-0142.

**Small spill.** Flood with water. Do not use rags, paper or sawdust; they can catch fire. **If it is more than you can safely flood,** leave the area, keep others out and call.

#### 6 Apparatus

| **Item**                   | **Requirement**                                                                                     | **Lab ID**     |
|----------------------------|-----------------------------------------------------------------------------------------------------|----------------|
| Analytical balance         | 220 g × 0.1 mg; daily check done                                                                    | BAL-03         |
| Top-loading balance        | 2200 g × 0.01 g; for KI and ice                                                                     | BAL-01         |
| Thermometer, for the flask | Digital probe, **PTFE-coated**, 0.1 °C. Do not use TH-07; its stainless probe fizzes in the sample. | TH-11          |
| Fume hood                  | Certified within the year                                                                           | H-2            |
| Magnetic stirrer           | With PTFE-coated stir bars                                                                          | STR-04, STR-05 |
| Buret, two                 | 25 mL × 0.05 mL, class A, PTFE stopcock                                                             | GL-25B         |
| Volumetric pipet           | 20 mL, class A; for standardization                                                                 | GL-20P         |
| Erlenmeyer flask           | 500 mL, wide mouth                                                                                  | GL-500E        |
| Syringe                    | 1 mL, all-plastic, disposable. No needle.                                                           | PL-01S         |
| Graduated cylinders        | 10, 25, 100 and 1000 mL                                                                             | GL-CYL         |
| Refrigerator               | 2 to 8 °C                                                                                           | R-1            |
| Freezer with DI ice trays  | −20 °C                                                                                              | FZ-1           |
| Beaker                     | 2 L, glass; for making up 5% acid                                                                   | none           |
| Timer                      | Reads minutes and seconds                                                                           | none           |
| Bottles                    | Amber glass for KI; 250-mL HDPE with vented cap for samples                                         | none           |

#### 7 Reagents

| **Reagent**                 | **Grade or concentration**                  | **Item no.** | **Use within**           |
|-----------------------------|---------------------------------------------|--------------|--------------------------|
| Ceric sulfate               | 0.1 N in sulfuric acid, volumetric solution | RG-0146      | 6 months open; keep dark |
| Sodium thiosulfate          | 0.1 N, volumetric solution                  | RG-0286      | 3 months open            |
| Potassium iodate            | 0.1000 N, certified, NIST traceable         | RG-0237      | 6 months open; keep dark |
| Ferroin indicator           | 0.025 M                                     | RG-0167      | 12 months open           |
| Starch indicator            | 1%, stabilized                              | RG-0293      | 6 months open            |
| Potassium iodide, crystal   | ACS, iodate-free                            | RG-0244      | 24 months; keep dark     |
| Sulfuric acid, concentrated | ACS, 95 to 98%                              | RG-0300      | 24 months                |
| Water, deionized            | Type II                                     | DI-1         | checked daily            |

Write the date opened on every bottle. Do not pour anything back into a bottle.

##### 7.1 Sulfuric acid, 5% v/v (1 L)

1.  Put about 800 mL of DI water in a 2-L beaker in hood H-2 and start it stirring.

2.  Pour 50 mL (± 1 mL) of concentrated sulfuric acid slowly **into the water**. It will get hot.

3.  Let it cool to room temperature.

4.  Make up to 1000 mL with DI water and mix.

5.  Label it and keep it in refrigerator R-1. Discard after 3 months.

##### 7.2 Potassium iodide, 10% w/v (500 mL)

1.  Weigh 50 g (± 0.5 g) of potassium iodide on BAL-01.

2.  Dissolve it in about 400 mL of DI water.

3.  Make up to 500 mL with DI water and mix.

4.  Store in an amber bottle and label it. Discard after 1 week, or sooner if it turns yellow.

##### 7.3 DI ice

Fill the trays in FZ-1 with DI-1 water only.

#### 8 Sampling and sample handling

**Sample.** Take 250 mL from the blend tank after the equilibrium hold on the batch card is complete. Use an HDPE bottle with a vented cap and do not fill above the shoulder. Keep it below 25 °C and out of sunlight.

**Holding time.** Test within 2 hours of sampling. If a fresh pair would start later than that, take a new sample.

**Test portion.** 0.35 g, allowed range **0.30 to 0.38 g**, which is about 0.3 mL. Take it in a 1-mL plastic syringe and weigh by difference on BAL-03 to 0.1 mg. The same range suits both products. Within it, a lot at the top of either specification fits in one filling of a 25-mL buret.

#### 9 Standardization and blanks

Do the thiosulfate first; the cerium is standardized against it. Standardize each titrant **every 7 days** and whenever a new bottle is opened. **No ferroin goes in either standardization,** so here the last color change is blue to colorless.

##### 9.1 Thiosulfate, against potassium iodate

1.  Pipet 20.00 mL of 0.1000 N potassium iodate into a 500-mL flask.

2.  Add 80 mL (± 5 mL) of DI water.

3.  Add 10 mL (± 0.5 mL) of 10% KI.

4.  Add 10 mL (± 0.5 mL) of 5% v/v sulfuric acid. The solution turns brown.

5.  Titrate at once with thiosulfate until the brown fades to straw yellow.

6.  Add 2 mL (± 0.5 mL) of starch. The solution turns blue-black.

7.  Titrate dropwise until the color goes from **blue to colorless**.

8.  Record the volume to 0.01 mL.

9.  Repeat steps 1 to 8 twice, for three titrations.

##### 9.2 Ceric sulfate, against the thiosulfate

1.  Pipet 20.00 mL of 0.1 N ceric sulfate into a 500-mL flask.

2.  Add 100 mL (± 5 mL) of 5% v/v sulfuric acid.

3.  Add 10 mL (± 0.5 mL) of 10% KI. The solution turns brown.

4.  Titrate at once with the thiosulfate from 9.1, as in 9.1 steps 5 to 8.

5.  Repeat steps 1 to 4 twice, for three titrations.

##### 9.3 Normality and limits

> N_(Th) = 20.00 × 0.1000 / mL thiosulfate
>
> N_(Ce) = mL thiosulfate × N_(Th) / 20.00

Calculate the normality for each of the three titrations, average them, and round the average to four decimals. Use the rounded N_(Th) to calculate N_(Ce).

| **Check**                 | **Limit**                        | **If it is missed**                                           |
|---------------------------|----------------------------------|---------------------------------------------------------------|
| Three titrations          | All within 0.04 mL of each other | Run a fresh set of three. If that also misses, stop and call. |
| Normality, either titrant | 0.0980 to 0.1020 N               | Discard the bottle, open a new one and standardize it.        |

Record the readings in the laboratory notebook. Write the normality, date and your initials on the bottle.

##### 9.4 Blank

The blank is the whole procedure without sample, both titrations. Run one **per analyst per day**, and another whenever a new batch of acid, KI or ice is opened.

1.  Set up the burets, KI and starch (section 10, steps 4 to 11).

2.  Prepare the cold flask and bring it to 10 °C or below (steps 12 to 16).

3.  Add 3 drops of ferroin. The solution is orange.

4.  Add ceric sulfate a drop at a time until **orange turns to pale blue** and holds 15 s.

5.  Record the volume to 0.01 mL as B_(Ce).

6.  Add the 10 mL of KI.

7.  Add the 2 mL of starch straight away. There is too little iodine to wait for straw yellow. The solution turns blue.

8.  Add thiosulfate a drop at a time until **blue turns to orange** with no blue left.

9.  Record the volume to 0.01 mL as B_(Th).

**Limit: 0.10 mL on either titrant.** The study blanks were 0.03 to 0.05 mL for cerium and 0.04 to 0.06 mL for thiosulfate. Above 0.10 mL, do not run a lot; see 10.6.

#### 10 Procedure

One lot, two portions, one at a time. Record every reading on form QC-TM-047-A1 as you take it. The three endpoints, with the color before and after, are in table 10.5.

##### 10.1 Set up

1.  Copy the lot number, product and sampling time from the bottle to the form.

2.  Copy the bottle lot, standardization date and normality of each titrant to the form. Neither date may be more than 7 days ago.

3.  Enter your blank for today on the form. If you have not run one, do steps 4 to 11, run the blank (9.4), then start again at step 9.

4.  Put on goggles, face shield, gloves and apron.

5.  Rinse one 25-mL buret with 0.1 N ceric sulfate and fill it.

6.  Rinse the second 25-mL buret with 0.1 N thiosulfate and fill it.

7.  Run a little titrant through each tip to clear air bubbles.

8.  Check that neither tip drips with the stopcock closed.

9.  Top up both burets and set them to 0.00 mL.

10. Measure 10 mL (± 0.5 mL) of 10% KI into a graduated cylinder. It must be colorless.

11. Measure 2 mL (± 0.5 mL) of 1% starch into a second cylinder.

##### 10.2 Weigh the sample and titrate the peroxide

12. Put 100 mL (± 5 mL) of 5% v/v sulfuric acid and a stir bar in a 500-mL wide-mouth Erlenmeyer flask.

13. Add about 50 g (± 10 g) of DI ice from FZ-1.

14. Stir the flask on STR-04 or STR-05 in hood H-2.

15. Put thermometer TH-11 in the flask.

16. Wait until TH-11 reads **10 °C or below**.

17. In the hood, draw about 0.3 mL of sample into a new 1-mL plastic syringe. No needle.

18. Wipe the outside of the syringe dry.

19. Weigh the syringe and sample on BAL-03 to 0.1 mg and record it.

20. Deliver the sample below the surface of the cold acid.

21. **Start the timer** as the sample goes in. You have 5 minutes to reach the cerium endpoint.

22. Reweigh the syringe at once and record it. The difference, W, must be 0.30 to 0.38 g. If it is not, discard the flask and go back to step 12.

23. Add 3 drops of ferroin. The solution turns **orange**.

24. Read TH-11. Above 8 °C, add a few pieces of DI ice. Above 10 °C, discard the flask (10.6).

25. Titrate with ceric sulfate. Slow to single drops when the orange starts to flash off.

26. Stop at the first drop that turns the flask from **orange to pale blue and holds 15 seconds**. This is the cerium endpoint.

27. Record the cerium buret reading to 0.01 mL, the timer and TH-11. Go straight on.

##### 10.3 Titrate the PAA

28. Add the 10 mL of KI at once. The flask goes from pale blue to **brown**.

29. Titrate straight away with thiosulfate until the **brown fades to straw yellow**.

30. Add the 2 mL of starch. The flask turns **blue-black**.

31. Titrate dropwise. Stop at the first drop that turns the flask from **blue-black to orange**, with no blue left in it, and the orange stays. **It does not go colorless.** This is the thiosulfate endpoint.

32. Record the thiosulfate buret reading to 0.01 mL.

##### 10.4 Second portion and result

33. Run the second portion through steps 9 to 32. Do not weigh it until the first is finished.

34. Calculate both results (section 11).

35. Compare the difference between portions with the duplicate limit (section 13).

36. Compare the mean with the specification. If it is outside, put the lot on hold under QA-P-011 and call.

37. Empty the flasks and burets to waste (section 15).

38. Sign the form and pass it for review.

##### 10.5 The color changes, in order

The shading is only a guide. Go by the words.

|       | **What you do**                           | **Before**   | **After**                | **Watch for**                                                                                              |
|-------|-------------------------------------------|--------------|--------------------------|------------------------------------------------------------------------------------------------------------|
| **1** | Ceric sulfate, to the **cerium endpoint** | Orange       | Pale blue, holds 15 s    | Orange that comes back inside 15 s means you are not there yet.                                            |
|       | Add KI                                    | Pale blue    | Brown                    | Go straight on.                                                                                            |
| **2** | Thiosulfate, to the **starch point**      | Brown        | Straw yellow             | Add starch here, not sooner.                                                                               |
|       | Add starch                                | Straw yellow | Blue-black               |                                                                                                            |
| **3** | Thiosulfate, to the **final endpoint**    | Blue-black   | **Orange,** no blue left | Not colorless. QC-TM-018 ended colorless; here the ferroin is still in the flask and turns back to orange. |

##### 10.6 If you see this, do this

When you discard a portion, write the reason on the form at the time, then start a new portion at step 9.

| **If you see this**                                                             | **Do this**                                                                                                                                                                                               |
|---------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Overshot the cerium.** More than one drop past the first pale blue that held. | Discard. Do not add more sample and do not correct the number. Start a new portion. One drop or less: carry on.                                                                                           |
| **Blue appears, then goes back to orange inside 15 s.**                         | You are not at the endpoint. Add the next drop.                                                                                                                                                           |
| **Never got a clean blue.** Muddy, very faint or no change.                     | Discard. Check that 3 drops of ferroin went in, that the ferroin is in date, and that the ceric sulfate is in the buret you used. Start a new portion. If it happens twice, stop and call.                |
| **Flask warmed up.** Above 10 °C before the cerium endpoint.                    | Discard, even if it cools again; PAA has already turned to peroxide. Start a new portion with more DI ice. Between 8 and 10 °C: add DI ice and carry on.                                                  |
| **More than 5 minutes** from sample to cerium endpoint.                         | Discard. Start a new portion.                                                                                                                                                                             |
| **Blank too high.** Above 0.10 mL on either titrant.                            | Do not run a lot. Check that the ice is DI ice from FZ-1, the KI is colorless and only 3 drops of ferroin went in. Replace the KI, acid and ice, and run a new blank. If it is high again, stop and call. |
| **KI already yellow.**                                                          | Throw it out. Make fresh KI (7.2) and run a new blank before any lot.                                                                                                                                     |
| **Went past orange** on the last titration, looking for colorless.              | Discard. Start a new portion. Stop at orange.                                                                                                                                                             |
| **Flask stood 5 minutes or more after the KI.**                                 | Discard. Start a new portion and titrate at once.                                                                                                                                                         |
| **Buret tip drips.**                                                            | Discard; the reading is wrong. Change the buret and start a new portion.                                                                                                                                  |
| **Buret is about to pass 25 mL.**                                               | Do not refill. Discard and start a new portion of 0.30 to 0.33 g.                                                                                                                                         |

##### 10.7 Stop and call

**Call Donald Oliver, 334-555-0142,** any shift, and leave the lot on hold, if:

- the second pair also misses a duplicate limit (section 13);

- a reported result is outside the specification;

- the blank is above 0.10 mL a second time;

- a second set of standardizations is not within 0.04 mL, or you have no titrant between 0.0980 and 0.1020 N;

- you fail to get a clean blue twice, or cannot hold the flask at 10 °C or below;

- anyone is splashed, or there is a spill you cannot safely flood. Flush or get clear first, then call.

#### 11 Calculation

Calculate each portion on its own, then average. Carry single results to at least three decimals.

> **H₂O₂, % w/w = (V_(Ce) − B_(Ce)) × N_(Ce) × 1.701 / W**
>
> **PAA, % w/w = (V_(Th) − B_(Th)) × N_(Th) × 3.803 / W**

| **Symbol**     | **Meaning**                                                         | **Unit**    |
|----------------|---------------------------------------------------------------------|-------------|
| V_(Ce), V_(Th) | Buret reading for the sample: ceric sulfate, thiosulfate            | mL          |
| B_(Ce), B_(Th) | Buret reading for your blank that day: ceric sulfate, thiosulfate   | mL          |
| N_(Ce), N_(Th) | Normality from section 9, four decimals: ceric sulfate, thiosulfate | N (eq/L)    |
| W              | Sample weight: syringe before less syringe after                    | g           |
| 1.701          | H₂O₂: 34.015 g/mol ÷ 2 eq/mol ÷ 1000 mL/L × 100%                    | g·% per meq |
| 3.803          | PAA: 76.051 g/mol ÷ 2 eq/mol ÷ 1000 mL/L × 100%                     | g·% per meq |

**Worked example.** Study determinations 1 and 2, CG-1510 lot CG1510-6098. N_(Ce) = 0.1004, N_(Th) = 0.0998, B_(Ce) = 0.05 mL, B_(Th) = 0.06 mL.

|                            | **Portion A**                                          | **Portion B**                                          |
|----------------------------|--------------------------------------------------------|--------------------------------------------------------|
| Syringe before − after = W | 2.3156 − 1.9563 = 0.3593 g                             | 2.1972 − 1.8283 = 0.3689 g                             |
| V_(Ce)                     | 21.60 mL                                               | 22.23 mL                                               |
| V_(Th)                     | 14.61 mL                                               | 15.07 mL                                               |
| H₂O₂                       | (21.60 − 0.05) × 0.1004 × 1.701 / 0.3593 = **10.243%** | (22.23 − 0.05) × 0.1004 × 1.701 / 0.3689 = **10.268%** |
| PAA                        | (14.61 − 0.06) × 0.0998 × 3.803 / 0.3593 = **15.370%** | (15.07 − 0.06) × 0.0998 × 3.803 / 0.3689 = **15.443%** |

|      | **Difference** | **Duplicate limit** | **Mean** | **Report**    |
|------|----------------|---------------------|----------|---------------|
| H₂O₂ | 0.025          | 0.11, met           | 10.256   | **10.3% w/w** |
| PAA  | 0.073          | 0.15, met           | 15.406   | **15.4% w/w** |

#### 12 Reporting

Report PAA and hydrogen peroxide as % w/w, as the mean of the duplicate pair, to **one decimal**, the same as the product specifications. Work from single results carried to three decimals or more and round once, at the end. Compare the rounded mean with the specification.

#### 13 Quality control

**Duplicate limits.** The difference between portions A and B, at three decimals, must not be more than:

| **Product** | **PAA, % w/w** | **H₂O₂, % w/w** |
|-------------|----------------|-----------------|
| CG-1510     | **0.15**       | **0.11**        |
| CG-2205     | **0.19**       | **0.08**        |

**If either analyte misses its limit:**

1.  Run a fresh pair on a new form, for both analytes.

2.  If the fresh pair agrees, report its mean. Keep both forms with the lot record. Do not average the two pairs.

3.  If it does not agree, stop. Keep the lot on hold and call Donald Oliver, 334-555-0142.

**Control checks**

| **Check**                              | **How often**                            | **Limit**                                | **If missed**             |
|----------------------------------------|------------------------------------------|------------------------------------------|---------------------------|
| Balance BAL-03                         | Daily, before use                        | Daily check passed                       | Do not weigh on it; call. |
| Thiosulfate and cerium standardization | Every 7 days and each new bottle         | Three within 0.04 mL; 0.0980 to 0.1020 N | Section 9.3               |
| Blank                                  | Per analyst per day; new acid, KI or ice | 0.10 mL on either titrant                | Section 10.6              |
| Sample weight                          | Every portion                            | 0.30 to 0.38 g                           | Discard the portion       |
| Flask temperature at cerium endpoint   | Every portion                            | 10 °C or below                           | Discard the portion       |
| Time to cerium endpoint                | Every portion                            | 5 min or less                            | Discard the portion       |

There is no control sample. The concentrates lose strength in storage and no certified PAA material is sold. The certified potassium iodate is the traceable link, through the thiosulfate to the cerium.

#### 14 Precision and bias

**Precision design.** Three analysts (C. Carlson, G. Rogers, E. Singh) on two days (04/21 and 04/23/2026), in duplicate, on one lot of each product: CG1510-6098 and CG2205-6103. That is six cells and 12 determinations per product. One determination was voided at the bench for a cerium overshoot and repeated. Flask temperature at the cerium endpoint was 8.6 °C or lower in every run.

| **% w/w**                                        | **CG-1510 PAA** | **CG-1510 H₂O₂** | **CG-2205 PAA** | **CG-2205 H₂O₂** |
|--------------------------------------------------|-----------------|------------------|-----------------|------------------|
| Mean                                             | 15.44           | 10.33            | 22.26           | 5.20             |
| Repeatability standard deviation, s_(r)          | 0.055           | 0.040            | 0.069           | 0.029            |
| Repeatability limit, r = 2.8 s_(r)               | **0.15**        | **0.11**         | **0.19**        | **0.08**         |
| Intermediate precision standard deviation, s_(I) | 0.064           | 0.065            | 0.105           | 0.032            |
| Intermediate precision limit, 2.8 s_(I)          | 0.18            | 0.18             | 0.29            | 0.09             |
| Specification width                              | 2.0             | 1.5              | 2.5             | 1.5              |
| 6 s_(I) / width (0.30 or less)                   | 0.19            | 0.26             | 0.25            | 0.13             |
| Fit for the specification                        | Yes             | Yes              | Yes             | Yes              |

r is the most that two portions run together by one analyst should differ, 95 times in 100. The intermediate limit is the same for two single results from different analysts or days.

**Bias design.** No certified reference material exists for PAA, so six lots of each product were run by both methods on the same day (CG-1510 on 04/28, CG-2205 on 04/29/2026), in duplicate. C. Carlson ran this method and G. Rogers ran QC-TM-018, so any difference between the two analysts is included.

| **New less QC-TM-018, % w/w** | **CG-1510 PAA**  | **CG-1510 H₂O₂** | **CG-2205 PAA**  | **CG-2205 H₂O₂** |
|-------------------------------|------------------|------------------|------------------|------------------|
| Mean difference               | 0.000            | +0.001           | −0.047           | +0.008           |
| 95% confidence interval       | −0.077 to +0.077 | −0.071 to +0.072 | −0.133 to +0.039 | −0.072 to +0.088 |
| Interval includes zero        | Yes              | Yes              | Yes              | Yes              |

No bias was detected relative to QC-TM-018 for either product or analyte.

Lot means in the study ran from 15.2 to 15.9% PAA and 10.0 to 10.4% H₂O₂ for CG-1510, and from 22.2 to 22.7% PAA and 4.9 to 5.6% H₂O₂ for CG-2205. No lot sat at a specification limit. Results did not change with test portions from 0.20 to 0.50 g (entry 44), which spans the titrant volumes expected across both specifications.

#### 15 Waste

**Titrated flasks, blanks, standardization flasks and buret leftovers** go to drum **OX-2** (aqueous oxidizer, acidic, vented cap) under EHS-P-012. Take the stir bar out first.

**Leftover undiluted sample:** dilute at least 20 to 1 with cold water in hood H-2, then pour it into OX-2.

**Used syringes:** rinse three times with cold water into the dilution water above, then discard under EHS-P-012. Rinse wipes with water before they go in the trash.

No organic solvent goes in OX-2.

#### 16 Revision history

| **Rev** | **Date** | **Reason**                                                                                                                                                                |
|---------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0       |          | First issue. Replaces QC-TM-018 Rev 3. Peroxide is titrated with cerium(IV) to ferroin in place of permanganate; PAA follows in the same flask by iodide and thiosulfate. |

#### Attachment 1 Bench record (form QC-TM-047-A1)

| **Lot no.**              |     | **Product** ☐ CG-1510 (15/10) ☐ CG-2205 (22/5)    |
|--------------------------|-----|---------------------------------------------------|
| **Sampled** (date, time) |     | **Test started** (within 2 h of sampling)         |
| **Analyst**              |     | **Pair** ☐ First ☐ Fresh pair (attach first form) |

**Titrants and blank**

| **Titrant, 0.1 N** | **Bottle lot** | **Standardized on (last 7 days)** | **Normality (0.0980 to 0.1020)** | **Blank today, mL (0.10 max)** |
|--------------------|----------------|-----------------------------------|----------------------------------|--------------------------------|
| Ceric sulfate      |                |                                   | N_(Ce) =                         | B_(Ce) =                       |
| Thiosulfate        |                |                                   | N_(Th) =                         | B_(Th) =                       |

☐ BAL-03 daily check OK ☐ KI colorless, under 1 week old ☐ 5% acid in date ☐ DI ice from FZ-1 ☐ TH-11 in flask

**Readings. Set burets to 0.00 mL for each portion.**

|     |                                                                   | **Portion A** | **Portion B** |
|-----|-------------------------------------------------------------------|---------------|---------------|
| 1   | Syringe + sample before, g (0.1 mg)                               |               |               |
| 2   | Syringe after, g                                                  |               |               |
| 3   | **W** = 1 − 2, g (0.30 to 0.38)                                   |               |               |
| 4   | Sample to cerium endpoint, min (5 max)                            |               |               |
| 5   | Flask at cerium endpoint, °C (10 max)                             |               |               |
| 6   | **V_(Ce)**, mL orange → pale blue, holds 15 s                     |               |               |
| 7   | **V_(Th)**, mL blue-black → ORANGE, not colorless                 |               |               |
| 8   | **H₂O₂, %** = (V_(Ce) − B_(Ce)) × N_(Ce) × 1.701 / W (3 decimals) |               |               |
| 9   | **PAA, %** = (V_(Th) − B_(Th)) × N_(Th) × 3.803 / W (3 decimals)  |               |               |

**Results and limits, % w/w**

[TABLE]

**Duplicate limit missed:** run a fresh pair on a new form. **Missed again, or outside specification:** hold the lot and call Donald Oliver, **334-555-0142**.

| **Called** (time) |     | **By** |     |
|-------------------|-----|--------|-----|

**Discarded portions (write the reason at the time) and comments**

|     |
|-----|

| **Analyst signature**  |     | **Date, time** |     |
|------------------------|-----|----------------|-----|
| **Reviewer signature** |     | **Date, time** |     |

## QC-TM-047\_Study\_Workbook.xlsx

[Open the file](output/QC-TM-047_Study_Workbook.xlsx) · Excel workbook, 51 KB

**Sheet: Summary**

| QC-TM-047 precision and bias study: results |   |   |   |   |
|---|---|---|---|---|
| Cerium(IV) and iodometric titration of PAA and H2O2. Bench work by C. Carlson, G. Rogers and E. Singh, 04/20 to 04/29/2026. Notebook LNB-212, entries 41 to 48. |   |   |   |   |
| Precision (six cells per product) | CG-1510 PAA | CG-1510 H2O2 | CG-2205 PAA | CG-2205 H2O2 |
| Mean, % w/w | 15.4394 | 10.329 | 22.2612 | 5.1972 |
| Repeatability sr | 0.0546 | 0.0397 | 0.0691 | 0.0291 |
| Duplicate limit r = 2.8 sr | 0.1528 | 0.1111 | 0.1935 | 0.0815 |
| Intermediate precision sI | 0.0636 | 0.0645 | 0.1051 | 0.0325 |
| Intermediate precision limit 2.8 sI | 0.1781 | 0.1807 | 0.2942 | 0.0909 |
| Specification width | 2 | 1.5 | 2.5 | 1.5 |
| Fitness ratio 6 sI / width (limit 0.30) | 0.1908 | 0.2581 | 0.2522 | 0.1298 |
| Fit for the specification? | Pass | Pass | Pass | Pass |
| Bias (six lots per product, new less QC-TM-018) | CG-1510 PAA | CG-1510 H2O2 | CG-2205 PAA | CG-2205 H2O2 |
| Mean difference, % w/w | 0.0001 | 0.0006 | -0.0468 | 0.0081 |
| 95% CI, lower | -0.0768 | -0.071 | -0.1329 | -0.0719 |
| 95% CI, upper | 0.0771 | 0.0722 | 0.0394 | 0.088 |
| Conclusion | No bias detected | No bias detected | No bias detected | No bias detected |
| Data and condition checks met | 12 of 12 |   |   |   |
| Sheet | What is in it |   |   |   |
| Inputs | Factors, specification limits and the rules from QA-P-004, each with its source |   |   |   |
| Normality | Titrant normalities from the standardization readings |   |   |   |
| Calc precision | Single results, precision runs |   |   |   |
| Stats precision | sr, r, sm, sI and the fitness check |   |   |   |
| Calc comparison | Single results, comparison runs |   |   |   |
| Stats bias | Lot differences, mean and 95% confidence interval |   |   |   |
| Worked example | Section 11 example, determinations 1 and 2 |   |   |   |
| Checks | Weights, temperatures, blanks, voids, duplicate agreement |   |   |   |
| Titrants, Blanks, Precision, Comparison | Raw readings as recorded by Y. Moretti, not changed |   |   |   |

**Sheet: Inputs**

| Inputs: factors, limits and rules |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = typed value with its source. Everything else in the calculation sheets is a formula. |   |   |   |   |
| Factors and statistical rules |   |   |   |   |
| Item | Value | Source |   |   |
| H2O2 factor, g per 100 mL of 1 N (34.015 / 20) | 1.701 | Molar mass 34.015, two electrons. Same factor as QC-TM-018. |   |   |
| PAA factor, g per 100 mL of 1 N (76.051 / 20) | 3.803 | Molar mass 76.051, two electrons. Same factor as QC-TM-018. |   |   |
| Limit multiplier | 2.8 | QA-P-004, 4.2 and 4.3 |   |   |
| Fitness limit, 6 sI / specification width | 0.3 | QA-P-004, 4.4 |   |   |
| Confidence level for bias | 0.95 | QA-P-004, 4.5 |   |   |
| KIO3 normality | 0.1 | RG-0237, certified; lot KI-25-118 |   |   |
| Test portion, minimum, g | 0.3 | LNB-212 entry 47 |   |   |
| Test portion, maximum, g | 0.38 | LNB-212 entry 47 |   |   |
| Flask temperature at cerium endpoint, maximum, °C | 10 | LNB-212 entry 47 |   |   |
| Blank, maximum, mL | 0.1 | LNB-212 entry 47 |   |   |
| Spread of three standardizations, maximum, mL | 0.04 | LNB-212 entry 46 |   |   |
| Titrant normality, minimum | 0.098 | LNB-212 entry 46 |   |   |
| Titrant normality, maximum | 0.102 | LNB-212 entry 46 |   |   |
| Specification limits, % w/w |   |   |   |   |
| Product and analyte | Lower | Upper | Width | Source |
| CG-1510 PAA | 14.5 | 16.5 | 2 | FPS-1510 Rev 5 |
| CG-1510 H2O2 | 9.5 | 11 | 1.5 | FPS-1510 Rev 5 |
| CG-2205 PAA | 21 | 23.5 | 2.5 | FPS-2205 Rev 3 |
| CG-2205 H2O2 | 4.5 | 6 | 1.5 | FPS-2205 Rev 3 |

**Sheet: Normality**

| Titrant normality from the standardization readings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Thiosulfate N = 20.00 x 0.1000 / mL.  Ce(IV) N = mL thiosulfate x N thiosulfate / 20.00.  Average of three, rounded to four decimals before use (QA-P-004, 4.6). |   |   |   |   |   |   |   |   |   |   |
| Date | Titrant | Bottle lot | Rep | Thiosulfate delivered, mL | N, single | Average N | N used (4 decimals) | Spread, mL | Within limits? | Used for |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | 1 | 20.05 | 0.0998 | 0.0998 | 0.0998 | 0.03 | Yes | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | 2 | 20.02 | 0.0999 |   |   |   |   |   |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | 3 | 20.04 | 0.0998 |   |   |   |   |   |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | 1 | 20.1 | 0.1003 | 0.1004 | 0.1004 | 0.03 | Yes | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | 2 | 20.11 | 0.1003 |   |   |   |   |   |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | 3 | 20.13 | 0.1004 |   |   |   |   |   |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | 1 | 20.08 | 0.0996 | 0.0996 | 0.0996 | 0.01 | Yes | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | 2 | 20.07 | 0.0997 |   |   |   |   |   |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | 3 | 20.07 | 0.0997 |   |   |   |   |   |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | 1 | 20.15 | 0.1003 | 0.1003 | 0.1003 | 0.01 | Yes | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | 2 | 20.14 | 0.1003 |   |   |   |   |   |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | 3 | 20.15 | 0.1003 |   |   |   |   |   |
| The rounded thiosulfate normality is the one used to calculate the Ce(IV) normality from the same day. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc precision**

| Precision study: single results from the raw readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2O2 % = (Ce - blank) x N x 1.701 / W.  PAA % = (thiosulfate - blank) x N x 3.803 / W.  Blank is the analyst's own for that day. Voided determination shown but not used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Det. | Date | Analyst | Product | Lot | Dup | Used? | Sample W, g | Ce(IV), mL | Thiosulfate, mL | Ce blank, mL | Thio blank, mL | N Ce(IV) | N thio | H2O2, % w/w | PAA, % w/w |
| 1 | 2026-04-21 | C. Carlson | CG-1510 | CG1510-6098 | A | Yes | 0.3593 | 21.6 | 14.61 | 0.05 | 0.06 | 0.1004 | 0.0998 | 10.243 | 15.3696 |
| 2 | 2026-04-21 | C. Carlson | CG-1510 | CG1510-6098 | B | Yes | 0.3689 | 22.23 | 15.07 | 0.05 | 0.06 | 0.1004 | 0.0998 | 10.2681 | 15.4429 |
| 3 | 2026-04-21 | C. Carlson | CG-2205 | CG2205-6103 | A | Yes | 0.3566 | 10.97 | 20.97 | 0.05 | 0.06 | 0.1004 | 0.0998 | 5.2297 | 22.2551 |
| 4 | 2026-04-21 | C. Carlson | CG-2205 | CG2205-6103 | B | Yes | 0.3583 | 10.93 | 20.99 | 0.05 | 0.06 | 0.1004 | 0.0998 | 5.1859 | 22.1707 |
| 5 | 2026-04-21 | G. Rogers | CG-1510 | CG1510-6098 | A | Yes | 0.3585 | 21.77 | 14.57 | 0.03 | 0.05 | 0.1004 | 0.0998 | 10.3564 | 15.3721 |
| 6 | 2026-04-21 | G. Rogers | CG-1510 | CG1510-6098 | B | Yes | 0.3498 | 21.28 | 14.31 | 0.03 | 0.05 | 0.1004 | 0.0998 | 10.3747 | 15.4724 |
| 7 | 2026-04-21 | G. Rogers | CG-2205 | CG2205-6103 | A | Yes | 0.3346 | 10.19 | 19.65 | 0.03 | 0.05 | 0.1004 | 0.0998 | 5.1857 | 22.2324 |
| 8 | 2026-04-21 | G. Rogers | CG-2205 | CG2205-6103 | B | Yes | 0.3192 | 9.73 | 18.88 | 0.03 | 0.05 | 0.1004 | 0.0998 | 5.1898 | 22.3895 |
| 9 | 2026-04-21 | E. Singh | CG-1510 | CG1510-6098 | A | Yes | 0.3448 | 20.99 | 14.14 | 0.03 | 0.05 | 0.1004 | 0.0998 | 10.3815 | 15.5096 |
| 10 | 2026-04-21 | E. Singh | CG-1510 | CG1510-6098 | B | Yes | 0.3488 | 21.04 | 14.27 | 0.03 | 0.05 | 0.1004 | 0.0998 | 10.287 | 15.4732 |
| 11 | 2026-04-21 | E. Singh | CG-2205 | CG2205-6103 | A | Yes | 0.3639 | 11.17 | 21.52 | 0.03 | 0.05 | 0.1004 | 0.0998 | 5.2281 | 22.3927 |
| 12 | 2026-04-21 | E. Singh | CG-2205 | CG2205-6103 | B | Yes | 0.361 | 10.97 | 21.33 | 0.03 | 0.05 | 0.1004 | 0.0998 | 5.1755 | 22.3728 |
| 13 | 2026-04-23 | C. Carlson | CG-1510 | CG1510-6098 | A | Yes | 0.3577 | 21.57 | 14.59 | 0.05 | 0.04 | 0.1004 | 0.0998 | 10.2745 | 15.4384 |
| 14 | 2026-04-23 | C. Carlson | CG-1510 | CG1510-6098 | B | Yes | 0.3664 | 22.25 | 14.88 | 0.05 | 0.04 | 0.1004 | 0.0998 | 10.3475 | 15.3722 |
| 15 | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | A | No | 0.3386 | 10.58 | 20.16 | 0.05 | 0.04 | 0.1004 | 0.0998 | 5.311 | 22.5527 |
| 15R | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | A | Yes | 0.3259 | 9.95 | 19.17 | 0.05 | 0.04 | 0.1004 | 0.0998 | 5.1879 | 22.2786 |
| 16 | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | B | Yes | 0.3676 | 11.26 | 21.71 | 0.05 | 0.04 | 0.1004 | 0.0998 | 5.208 | 22.3738 |
| 17 | 2026-04-23 | G. Rogers | CG-1510 | CG1510-6098 | A | Yes | 0.3747 | 22.56 | 15.31 | 0.04 | 0.05 | 0.1004 | 0.0998 | 10.2641 | 15.4571 |
| 18 | 2026-04-23 | G. Rogers | CG-1510 | CG1510-6098 | B | Yes | 0.3534 | 21.38 | 14.33 | 0.04 | 0.05 | 0.1004 | 0.0998 | 10.3125 | 15.3362 |
| 19 | 2026-04-23 | G. Rogers | CG-2205 | CG2205-6103 | A | Yes | 0.3263 | 10.1 | 19.03 | 0.04 | 0.05 | 0.1004 | 0.0998 | 5.2652 | 22.0768 |
| 20 | 2026-04-23 | G. Rogers | CG-2205 | CG2205-6103 | B | Yes | 0.317 | 9.69 | 18.59 | 0.04 | 0.05 | 0.1004 | 0.0998 | 5.1988 | 22.1977 |
| 21 | 2026-04-23 | E. Singh | CG-1510 | CG1510-6098 | A | Yes | 0.3719 | 22.7 | 15.25 | 0.05 | 0.05 | 0.1004 | 0.0998 | 10.4011 | 15.5122 |
| 22 | 2026-04-23 | E. Singh | CG-1510 | CG1510-6098 | B | Yes | 0.3549 | 21.74 | 14.56 | 0.05 | 0.05 | 0.1004 | 0.0998 | 10.4374 | 15.5174 |
| 23 | 2026-04-23 | E. Singh | CG-2205 | CG2205-6103 | A | Yes | 0.3284 | 9.94 | 19.24 | 0.05 | 0.05 | 0.1004 | 0.0998 | 5.1432 | 22.1783 |
| 24 | 2026-04-23 | E. Singh | CG-2205 | CG2205-6103 | B | Yes | 0.3562 | 10.83 | 20.9 | 0.05 | 0.05 | 0.1004 | 0.0998 | 5.1685 | 22.2162 |

… (more columns in the original file)

**Sheet: Stats precision**

| Precision statistics, QA-P-004 sections 4.2 to 4.4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One cell = one analyst on one day. d = difference within the pair. Voided determinations are left out by the "Used?" flag. |   |   |   |   |   |   |   |   |   |   |
| Product | Date | Analyst | PAA A, % | PAA B, % | PAA d | PAA cell mean | H2O2 A, % | H2O2 B, % | H2O2 d | H2O2 cell mean |
| CG-1510 | 2026-04-21 | C. Carlson | 15.3696 | 15.4429 | 0.0733 | 15.4063 | 10.243 | 10.2681 | 0.0251 | 10.2556 |
| CG-1510 | 2026-04-21 | G. Rogers | 15.3721 | 15.4724 | 0.1002 | 15.4223 | 10.3564 | 10.3747 | 0.0183 | 10.3656 |
| CG-1510 | 2026-04-21 | E. Singh | 15.5096 | 15.4732 | 0.0364 | 15.4914 | 10.3815 | 10.287 | 0.0946 | 10.3343 |
| CG-1510 | 2026-04-23 | C. Carlson | 15.4384 | 15.3722 | 0.0662 | 15.4053 | 10.2745 | 10.3475 | 0.073 | 10.311 |
| CG-1510 | 2026-04-23 | G. Rogers | 15.4571 | 15.3362 | 0.1209 | 15.3967 | 10.2641 | 10.3125 | 0.0484 | 10.2883 |
| CG-1510 | 2026-04-23 | E. Singh | 15.5122 | 15.5174 | 0.0051 | 15.5148 | 10.4011 | 10.4374 | 0.0363 | 10.4193 |
| CG-2205 | 2026-04-21 | C. Carlson | 22.2551 | 22.1707 | 0.0844 | 22.2129 | 5.2297 | 5.1859 | 0.0439 | 5.2078 |
| CG-2205 | 2026-04-21 | G. Rogers | 22.2324 | 22.3895 | 0.1571 | 22.311 | 5.1857 | 5.1898 | 0.0041 | 5.1877 |
| CG-2205 | 2026-04-21 | E. Singh | 22.3927 | 22.3728 | 0.0199 | 22.3828 | 5.2281 | 5.1755 | 0.0526 | 5.2018 |
| CG-2205 | 2026-04-23 | C. Carlson | 22.2786 | 22.3738 | 0.0952 | 22.3262 | 5.1879 | 5.208 | 0.0201 | 5.1979 |
| CG-2205 | 2026-04-23 | G. Rogers | 22.0768 | 22.1977 | 0.1209 | 22.1372 | 5.2652 | 5.1988 | 0.0664 | 5.232 |
| CG-2205 | 2026-04-23 | E. Singh | 22.1783 | 22.2162 | 0.0378 | 22.1972 | 5.1432 | 5.1685 | 0.0253 | 5.1558 |
| Statistic | CG-1510 PAA | CG-1510 H2O2 | CG-2205 PAA | CG-2205 H2O2 |   |   |   |   |   |   |
| Cells, p | 6 | 6 | 6 | 6 |   |   |   |   |   |   |
| Mean, % w/w | 15.4394 | 10.329 | 22.2612 | 5.1972 |   |   |   |   |   |   |
| Sum of d² | 0.0358 | 0.0189 | 0.0573 | 0.0102 |   |   |   |   |   |   |
| sr = √(Σd² / 2p) | 0.0546 | 0.0397 | 0.0691 | 0.0291 |   |   |   |   |   |   |
| r = 2.8 sr  (duplicate limit, section 13) | 0.1528 | 0.1111 | 0.1935 | 0.0815 |   |   |   |   |   |   |
| sm, SD of the cell means | 0.0505 | 0.0581 | 0.093 | 0.0251 |   |   |   |   |   |   |
| √(sm² + sr²/2) | 0.0636 | 0.0645 | 0.1051 | 0.0325 |   |   |   |   |   |   |
| sI (not less than sr) | 0.0636 | 0.0645 | 0.1051 | 0.0325 |   |   |   |   |   |   |
| Intermediate precision limit = 2.8 sI | 0.1781 | 0.1807 | 0.2942 | 0.0909 |   |   |   |   |   |   |
| Specification width, % w/w | 2 | 1.5 | 2.5 | 1.5 |   |   |   |   |   |   |
| Fitness ratio, 6 sI / width | 0.1908 | 0.2581 | 0.2522 | 0.1298 |   |   |   |   |   |   |
| Limit for the ratio | 0.3 | 0.3 | 0.3 | 0.3 |   |   |   |   |   |   |
| Fit for the specification? | Pass | Pass | Pass | Pass |   |   |   |   |   |   |
| Limits are calculated from unrounded standard deviations and shown to two decimals; standard deviations are shown to three (QA-P-004, 4.6). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calc comparison**

| Comparison study: single results by the new method |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same equations as the precision sheet, titrants standardized 04/27. C. Carlson ran every lot. The raw sheet has no flask temperature or note column for these runs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Det. | Date | Analyst | Product | Lot | Dup | Used? | Sample W, g | Ce(IV), mL | Thiosulfate, mL | Ce blank, mL | Thio blank, mL | N Ce(IV) | N thio | H2O2, % w/w | PAA, % w/w |
| 1 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6061 | A | Yes | 0.3161 | 19.28 | 13.01 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.3845 | 15.5178 |
| 2 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6061 | B | Yes | 0.3166 | 19.24 | 13.02 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.3466 | 15.5053 |
| 3 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6068 | A | Yes | 0.3214 | 19.32 | 13.5 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.2345 | 15.8394 |
| 4 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6068 | B | Yes | 0.369 | 22.15 | 15.59 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.2227 | 15.9416 |
| 5 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6079 | A | Yes | 0.3766 | 22.74 | 15.73 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.2837 | 15.7607 |
| 6 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6079 | B | Yes | 0.3703 | 22.31 | 15.34 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.2606 | 15.6299 |
| 7 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6085 | A | Yes | 0.3145 | 19.15 | 12.72 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.3668 | 15.2475 |
| 8 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6085 | B | Yes | 0.3348 | 20.24 | 13.52 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.2937 | 15.2281 |
| 9 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6092 | A | Yes | 0.3743 | 22.94 | 15.26 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.4381 | 15.3819 |
| 10 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6092 | B | Yes | 0.3715 | 22.8 | 15.22 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.4525 | 15.457 |
| 11 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6110 | A | Yes | 0.3537 | 20.8 | 14.39 | 0.04 | 0.06 | 0.1003 | 0.0996 | 10.0138 | 15.3461 |
| 12 | 2026-04-28 | C. Carlson | CG-1510 | CG1510-6110 | B | Yes | 0.3508 | 20.58 | 14.31 | 0.04 | 0.06 | 0.1003 | 0.0996 | 9.9896 | 15.3865 |
| 13 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6064 | A | Yes | 0.3601 | 10.89 | 21.36 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.1406 | 22.4259 |
| 14 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6064 | B | Yes | 0.3258 | 9.76 | 19.36 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.09 | 22.4617 |
| 15 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6072 | A | Yes | 0.3457 | 11.27 | 20.35 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.5422 | 22.2534 |
| 16 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6072 | B | Yes | 0.3617 | 11.84 | 21.29 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.5659 | 22.2534 |
| 17 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6081 | A | Yes | 0.3287 | 9.78 | 19.7 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.0555 | 22.6553 |
| 18 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6081 | B | Yes | 0.3709 | 11.04 | 22.26 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.0599 | 22.692 |
| 19 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6090 | A | Yes | 0.365 | 10.75 | 21.86 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.0061 | 22.6437 |
| 20 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6090 | B | Yes | 0.3265 | 9.7 | 19.64 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.0478 | 22.7383 |
| 21 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6103 | A | Yes | 0.3242 | 9.93 | 18.99 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.2046 | 22.1402 |
| 22 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6103 | B | Yes | 0.3545 | 10.87 | 20.85 | 0.04 | 0.04 | 0.1003 | 0.0996 | 5.2122 | 22.2352 |
| 23 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6114 | A | Yes | 0.3585 | 10.4 | 21.47 | 0.04 | 0.04 | 0.1003 | 0.0996 | 4.9303 | 22.6422 |
| 24 | 2026-04-29 | C. Carlson | CG-2205 | CG2205-6114 | B | Yes | 0.3338 | 9.63 | 20.06 | 0.04 | 0.04 | 0.1003 | 0.0996 | 4.9016 | 22.7177 |

… (more columns in the original file)

**Sheet: Stats bias**

| Bias against QC-TM-018, QA-P-004 section 4.5 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Difference = mean of the new-method duplicates less the QC-TM-018 mean for the same lot, same day. New method by C. Carlson, QC-TM-018 by G. Rogers. |   |   |   |   |   |   |   |   |   |   |   |
| Product | Lot | PAA A, % | PAA B, % | PAA mean, new | PAA, QC-TM-018 | PAA new less old | H2O2 A, % | H2O2 B, % | H2O2 mean, new | H2O2, QC-TM-018 | H2O2 new less old |
| CG-1510 | CG1510-6061 | 15.5178 | 15.5053 | 15.5116 | 15.49 | 0.0216 | 10.3845 | 10.3466 | 10.3655 | 10.44 | -0.0745 |
| CG-1510 | CG1510-6068 | 15.8394 | 15.9416 | 15.8905 | 15.78 | 0.1105 | 10.2345 | 10.2227 | 10.2286 | 10.2 | 0.0286 |
| CG-1510 | CG1510-6079 | 15.7607 | 15.6299 | 15.6953 | 15.74 | -0.0447 | 10.2837 | 10.2606 | 10.2722 | 10.37 | -0.0978 |
| CG-1510 | CG1510-6085 | 15.2475 | 15.2281 | 15.2378 | 15.34 | -0.1022 | 10.3668 | 10.2937 | 10.3303 | 10.29 | 0.0403 |
| CG-1510 | CG1510-6092 | 15.3819 | 15.457 | 15.4195 | 15.44 | -0.0205 | 10.4381 | 10.4525 | 10.4453 | 10.39 | 0.0553 |
| CG-1510 | CG1510-6110 | 15.3461 | 15.3865 | 15.3663 | 15.33 | 0.0363 | 10.0138 | 9.9896 | 10.0017 | 9.95 | 0.0517 |
| CG-2205 | CG2205-6064 | 22.4259 | 22.4617 | 22.4438 | 22.47 | -0.0262 | 5.1406 | 5.09 | 5.1153 | 5.05 | 0.0653 |
| CG-2205 | CG2205-6072 | 22.2534 | 22.2534 | 22.2534 | 22.38 | -0.1266 | 5.5422 | 5.5659 | 5.5541 | 5.51 | 0.0441 |
| CG-2205 | CG2205-6081 | 22.6553 | 22.692 | 22.6736 | 22.79 | -0.1164 | 5.0555 | 5.0599 | 5.0577 | 5.08 | -0.0223 |
| CG-2205 | CG2205-6090 | 22.6437 | 22.7383 | 22.691 | 22.76 | -0.069 | 5.0061 | 5.0478 | 5.0269 | 4.97 | 0.0569 |
| CG-2205 | CG2205-6103 | 22.1402 | 22.2352 | 22.1877 | 22.23 | -0.0423 | 5.2046 | 5.2122 | 5.2084 | 5.17 | 0.0384 |
| CG-2205 | CG2205-6114 | 22.6422 | 22.7177 | 22.6799 | 22.58 | 0.0999 | 4.9303 | 4.9016 | 4.916 | 5.05 | -0.134 |
| Statistic | CG-1510 PAA | CG-1510 H2O2 | CG-2205 PAA | CG-2205 H2O2 |   |   |   |   |   |   |   |
| Lots, n | 6 | 6 | 6 | 6 |   |   |   |   |   |   |   |
| Mean difference, % w/w | 0.0001 | 0.0006 | -0.0468 | 0.0081 |   |   |   |   |   |   |   |
| SD of the lot differences | 0.0733 | 0.0682 | 0.0821 | 0.0762 |   |   |   |   |   |   |   |
| Student t, two-sided, n - 1 | 2.5706 | 2.5706 | 2.5706 | 2.5706 |   |   |   |   |   |   |   |
| 95% CI half width | 0.0769 | 0.0716 | 0.0861 | 0.0799 |   |   |   |   |   |   |   |
| 95% CI, lower | -0.0768 | -0.071 | -0.1329 | -0.0719 |   |   |   |   |   |   |   |
| 95% CI, upper | 0.0771 | 0.0722 | 0.0394 | 0.088 |   |   |   |   |   |   |   |
| Interval includes zero? | Yes | Yes | Yes | Yes |   |   |   |   |   |   |   |
| Conclusion | No bias detected | No bias detected | No bias detected | No bias detected |   |   |   |   |   |   |   |

**Sheet: Worked example**

| Worked example for section 11: determinations 1 and 2 |   |   |   |
|---|---|---|---|
| First pair of determinations in the study (QA-P-004, 4.6). Singles are carried unrounded; rounding is done once, on the mean. |   |   |   |
| Item | Portion A | Portion B | Where from |
| Determination | 1 | 2 | Calc precision |
| Lot | CG1510-6098 | CG1510-6098 | Calc precision |
| Syringe and sample before, g | 2.3156 | 2.1972 | Precision sheet, as read |
| Syringe after, g | 1.9563 | 1.8283 | Precision sheet, as read |
| Sample weight W, g | 0.3593 | 0.3689 | Calc precision |
| Ce(IV) reading, mL | 21.6 | 22.23 | Calc precision |
| Ce(IV) blank, mL | 0.05 | 0.05 | Calc precision |
| Ce(IV) normality | 0.1004 | 0.1004 | Calc precision |
| Thiosulfate reading, mL | 14.61 | 15.07 | Calc precision |
| Thiosulfate blank, mL | 0.06 | 0.06 | Calc precision |
| Thiosulfate normality | 0.0998 | 0.0998 | Calc precision |
| H2O2, % w/w | 10.243 | 10.2681 | Calc precision |
| PAA, % w/w | 15.3696 | 15.4429 | Calc precision |
| Pair | PAA | H2O2 | Rule |
| Difference between A and B, % w/w | 0.0733 | 0.0251 |   |
| Duplicate limit r, CG-1510 | 0.15 | 0.11 | Stats precision |
| Within the limit? | Yes | Yes | QA-P-004, section 5 |
| Mean, unrounded | 15.4063 | 10.2556 |   |
| Reported, % w/w | 15.4 | 10.3 | Decimals of FPS-1510 |

**Sheet: Checks**

| Checks on the data and the conditions |   |   |   |
|---|---|---|---|
| Each line reads the raw data or the calculation sheets. |   |   |   |
| Check | Found | Limit | OK? |
| Lightest test portion used in either study, g | 0.3145 | 0.3 | Yes |
| Heaviest test portion used in either study, g | 0.3766 | 0.38 | Yes |
| Highest flask temperature in the precision runs, °C | 8.6 | 10 | Yes |
| Highest Ce(IV) blank, mL | 0.05 | 0.1 | Yes |
| Highest thiosulfate blank, mL | 0.06 | 0.1 | Yes |
| Widest spread in a set of three standardizations, mL | 0.03 | 0.04 | Yes |
| Determinations used in the precision statistics | 24 | 24 | Yes |
| Voided determinations, each with a written cause | 1 | 1 | Yes |
| Widest duplicate difference in the comparison lots, CG-1510 PAA, against r | 0.1308 | 0.15 | Yes |
| Widest duplicate difference in the comparison lots, CG-1510 H2O2, against r | 0.0731 | 0.11 | Yes |
| Widest duplicate difference in the comparison lots, CG-2205 PAA, against r | 0.095 | 0.19 | Yes |
| Widest duplicate difference in the comparison lots, CG-2205 H2O2, against r | 0.0505 | 0.08 | Yes |
| Voided determination 15 (C. Carlson, 04/23, CG-2205, portion A) |   |   |   |
| Result | PAA, % w/w | H2O2, % w/w |   |
| 15, overshot cerium endpoint, not used | 22.5527 | 5.311 |   |
| 15R, repeat, used | 22.2786 | 5.1879 |   |
| Difference | 0.2741 | 0.1232 |   |
| Both results are high, which is what an overshoot does (LNB-212 entry 45). The void is on the written cause, not on the number. |   |   |   |

**Sheet: Titrants**

| Titrant standardization (Y. Moretti) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Thiosulfate: 20.00 mL KIO3 taken, thiosulfate delivered. Ceric: 20.00 mL ceric sulfate taken, thiosulfate delivered. Procedure in LNB-212 entry 46. |   |   |   |   |   |   |   |
| Date | Titrant | Bottle lot | Against | Volume taken, mL | Rep | Thiosulfate delivered, mL | Used for |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 1 | 20.05 | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 2 | 20.02 | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 3 | 20.04 | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 1 | 20.1 | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 2 | 20.11 | Precision runs 04/21 and 04/23 |
| 2026-04-20 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 3 | 20.13 | Precision runs 04/21 and 04/23 |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 1 | 20.08 | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 2 | 20.07 | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Thiosulfate 0.1 N | TS-26-0311 | KIO3 0.1000 N, lot KI-25-118 | 20 | 3 | 20.07 | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 1 | 20.15 | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 2 | 20.14 | Comparison runs 04/28 and 04/29 |
| 2026-04-27 | Ceric sulfate 0.1 N | CE-26-0207 | Thiosulfate TS-26-0311, as standardized same day | 20 | 3 | 20.15 | Comparison runs 04/28 and 04/29 |

**Sheet: Blanks**

| Blanks, full procedure without sample |   |   |   |
|---|---|---|---|
| DI ice throughout. |   |   |   |
| Date | Analyst | Ce(IV), mL | Thiosulfate, mL |
| 2026-04-21 | C. Carlson | 0.05 | 0.06 |
| 2026-04-21 | G. Rogers | 0.03 | 0.05 |
| 2026-04-21 | E. Singh | 0.03 | 0.05 |
| 2026-04-23 | C. Carlson | 0.05 | 0.04 |
| 2026-04-23 | G. Rogers | 0.04 | 0.05 |
| 2026-04-23 | E. Singh | 0.05 | 0.05 |
| 2026-04-28 | C. Carlson | 0.04 | 0.06 |
| 2026-04-29 | C. Carlson | 0.04 | 0.04 |

**Sheet: Precision**

| Precision study, QA-P-004 section 4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings as taken. Blanks not subtracted. Balance BAL-03. Titrants standardized 04/20. |   |   |   |   |   |   |   |   |   |   |   |
| Det. | Date | Analyst | Product | Lot | Dup | Syringe + sample before, g | Syringe after, g | Ce(IV), mL | Thiosulfate, mL | Flask temp at Ce endpoint, °C | Note |
| 1 | 2026-04-21 | C. Carlson | CG-1510 | CG1510-6098 | A | 2.3156 | 1.9563 | 21.6 | 14.61 | 5.1 |   |
| 2 | 2026-04-21 | C. Carlson | CG-1510 | CG1510-6098 | B | 2.1972 | 1.8283 | 22.23 | 15.07 | 4.8 |   |
| 3 | 2026-04-21 | C. Carlson | CG-2205 | CG2205-6103 | A | 2.7605 | 2.4039 | 10.97 | 20.97 | 7 |   |
| 4 | 2026-04-21 | C. Carlson | CG-2205 | CG2205-6103 | B | 2.2343 | 1.876 | 10.93 | 20.99 | 7.7 |   |
| 5 | 2026-04-21 | G. Rogers | CG-1510 | CG1510-6098 | A | 2.1303 | 1.7718 | 21.77 | 14.57 | 7.5 |   |
| 6 | 2026-04-21 | G. Rogers | CG-1510 | CG1510-6098 | B | 2.1988 | 1.849 | 21.28 | 14.31 | 8.5 |   |
| 7 | 2026-04-21 | G. Rogers | CG-2205 | CG2205-6103 | A | 2.7445 | 2.4099 | 10.19 | 19.65 | 5.7 |   |
| 8 | 2026-04-21 | G. Rogers | CG-2205 | CG2205-6103 | B | 3.2969 | 2.9777 | 9.73 | 18.88 | 5.4 |   |
| 9 | 2026-04-21 | E. Singh | CG-1510 | CG1510-6098 | A | 2.6079 | 2.2631 | 20.99 | 14.14 | 8.1 |   |
| 10 | 2026-04-21 | E. Singh | CG-1510 | CG1510-6098 | B | 2.163 | 1.8142 | 21.04 | 14.27 | 4.2 |   |
| 11 | 2026-04-21 | E. Singh | CG-2205 | CG2205-6103 | A | 2.1072 | 1.7433 | 11.17 | 21.52 | 7.3 |   |
| 12 | 2026-04-21 | E. Singh | CG-2205 | CG2205-6103 | B | 3.084 | 2.723 | 10.97 | 21.33 | 6.7 |   |
| 13 | 2026-04-23 | C. Carlson | CG-1510 | CG1510-6098 | A | 3.3444 | 2.9867 | 21.57 | 14.59 | 7.7 |   |
| 14 | 2026-04-23 | C. Carlson | CG-1510 | CG1510-6098 | B | 2.9674 | 2.601 | 22.25 | 14.88 | 7.5 |   |
| 15 | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | A | 3.1127 | 2.7741 | 10.58 | 20.16 | 7.2 | VOID. Overshot Ce endpoint, buret tip dripped, several drops past blue. New portion taken, see 15R. |
| 15R | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | A | 2.828 | 2.5021 | 9.95 | 19.17 | 7.7 | Repeat of 15 |
| 16 | 2026-04-23 | C. Carlson | CG-2205 | CG2205-6103 | B | 2.3552 | 1.9876 | 11.26 | 21.71 | 7.1 |   |
| 17 | 2026-04-23 | G. Rogers | CG-1510 | CG1510-6098 | A | 3.3227 | 2.948 | 22.56 | 15.31 | 8 |   |
| 18 | 2026-04-23 | G. Rogers | CG-1510 | CG1510-6098 | B | 2.116 | 1.7626 | 21.38 | 14.33 | 3.8 |   |
| 19 | 2026-04-23 | G. Rogers | CG-2205 | CG2205-6103 | A | 2.7236 | 2.3973 | 10.1 | 19.03 | 6.7 |   |
| 20 | 2026-04-23 | G. Rogers | CG-2205 | CG2205-6103 | B | 2.6461 | 2.3291 | 9.69 | 18.59 | 6.8 |   |
| 21 | 2026-04-23 | E. Singh | CG-1510 | CG1510-6098 | A | 2.669 | 2.2971 | 22.7 | 15.25 | 8.2 |   |
| 22 | 2026-04-23 | E. Singh | CG-1510 | CG1510-6098 | B | 2.1191 | 1.7642 | 21.74 | 14.56 | 8.6 |   |
| 23 | 2026-04-23 | E. Singh | CG-2205 | CG2205-6103 | A | 2.267 | 1.9386 | 9.94 | 19.24 | 4.6 |   |
| 24 | 2026-04-23 | E. Singh | CG-2205 | CG2205-6103 | B | 2.8925 | 2.5363 | 10.83 | 20.9 | 4.7 |   |

… (1 more sheets in the original file: Comparison)
