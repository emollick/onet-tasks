# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lab2\_feedback\_sheets.docx

[Open the file](output/Lab2_feedback_sheets.docx) · Word document, 48 KB

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Fields, Lawrence | Lab:              | Lab 2, gamma attenuation in lead |
|----------|------------------|-------------------|----------------------------------|
| Bench:   | 1                | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **5** /10  | **9** /10   | **11** /12    | **4** /8        | **3** /8         | **0** /2             | 0        | **32** /50 |

**What you did well**

Your counts, count times and thicknesses are complete, with units, and match the bench log. You plotted the right quantities, ln(R) against thickness, on well-chosen scales and took the slope from a fitted line. From that slope, your HVL, μ/ρ and percent difference are all calculated correctly.

**Where marks came off**

| **Line**  | **Where in your report**              | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                                                                                                                                                    | **Off** |
|-----------|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1b        | Page 1, data table, R                 | You recorded the background (287 counts in 10 min = 28.7 cpm) but did not subtract it. Wanted: net R = total counts ÷ 6 − 28.7; with no lead, 1516.3 − 28.7 = 1487.6 cpm. Corrected, your slope becomes −1.128 per cm, not −1.059. I marked your later results on your own numbers, so this cost you marks only here.                                                                                                                      | 2       |
| 1c        | Page 1, data table                    | No uncertainties are given. Wanted: a ± value for each net rate, from σ_(R) = √(N/t² + B/t_(B)²). With no lead: √(9098/6² + 287/10²) = 16.0 cpm.                                                                                                                                                                                                                                                                                           | 3       |
| 2b        | Page 1, graph                         | There are no error bars and no mention of them. Wanted: error bars or, since yours would be smaller than the dots, one sentence saying so.                                                                                                                                                                                                                                                                                                 | 1       |
| 3a        | Page 1, Results, μ                    | μ has no uncertainty. Excel’s trendline does not show one, but its LINEST function does. For your points, μ = 1.059 ± 0.018 cm⁻¹.                                                                                                                                                                                                                                                                                                          | 1       |
| 4a        | Page 2, Q1                            | Your thickness is right, but you did not say how many half-value layers it is. Wanted: 2.83 cm ÷ 0.655 cm = 4.3.                                                                                                                                                                                                                                                                                                                           | 1       |
| 4b        | Page 2, Q2(a)                         | Right method, but the apron is 0.50 mm thick, not 0.50 cm. Wanted: 0.50 mm = 0.050 cm, so e^(−1.2485 × 0.050) = 0.94. About 94% passes through, not 54%.                                                                                                                                                                                                                                                                                   | 1       |
| 4b        | Page 2, Q2(b)                         | “Weaker” and “more penetrating” describe the difference but do not explain it. Wanted: (1) at diagnostic energies, lead stops photons mainly by photoelectric absorption; (2) that falls off steeply as energy rises (roughly 1/E³), so at 662 keV Compton scattering takes the larger share and a thin sheet stops little.                                                                                                                | 2       |
| 5a        | Page 2, Discussion, start             | You gave the size and direction of the gap but not whether your uncertainty covers it. Wanted: ±0.018 in μ is ±0.0016 cm²/g in μ/ρ. The gap is 0.0167, about ten times larger, so the results do not agree.                                                                                                                                                                                                                                | 1       |
| 5b        | Page 2, Discussion, “human error”     | “Human error” does not explain why the result is low. The timer ran the counts and your readings match the bench log, so neither of your examples fits. Wanted: our beam was not collimated, so some gamma rays that scattered in the lead still reached the tube. The rate behind the lead is then too high, the line too shallow and μ too low. (The background you left in pushes the same way and makes up about a third of your 15%.) | 3       |
| 5c        | Page 2, Discussion, end               | More trials reduce random variation but cannot remove scatter. Wanted: a collimator, such as a lead block with a small hole, between the source and the plates.                                                                                                                                                                                                                                                                            | 1       |
| 6         | Pages 1–2, HVL, μ/ρ, % difference, Q1 | Four results carry more figures than your readings support. Wanted: HVL 0.655 cm, μ/ρ 0.0933 cm²/g, difference 15%, thickness 2.83 cm.                                                                                                                                                                                                                                                                                                     | 2       |
| **Total** |                                       | **50 − 18 = 32**                                                                                                                                                                                                                                                                                                                                                                                                                           | **18**  |

**Work on this before the next lab**

1\. Subtract background first. In Lab 3 the rate drops as the tube moves away from the source, so background becomes a bigger share of each reading. Use separate columns for gross cpm and net cpm, and take the log of the net column only.

2\. Add a ± column using the formula in row 1c, and use LINEST to get the slope with its uncertainty.

3\. Write every length in one unit before it goes into a formula, and round final results to about three figures.

4\. In the discussion, name a physical cause and say which way it pushes your result.

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Howard, Amber | Lab:              | Lab 2, gamma attenuation in lead |
|----------|---------------|-------------------|----------------------------------|
| Bench:   | 1             | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **9** /10  | **10** /10  | **11** /12    | **7** /8        | **8** /8         | **2** /2             | 0        | **47** /50 |

**What you did well**

Your net rates are correct at every stack, and your graph, fitted line and μ = 1.128 ± 0.010 cm⁻¹ are all sound. Your discussion is excellent: you compared the gap with your uncertainty, showed that counting error cannot explain it, traced the low μ to scattered gamma rays reaching the tube, and proposed collimation, which is the right fix. Checking Q1 against 4 and 5 half-value layers is a habit worth keeping.

**Where marks came off**

| **Line**  | **Where in your report**                             | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                                                                                                                                           | **Off** |
|-----------|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1c        | Page 1, data table (σ_(R) column) and worked example | You used √N/t, which leaves out the uncertainty in the background you subtracted. Wanted: σ_(R) = √(N/t² + B/t_(B)²). For your 6.40 mm example: √(4339/6² + 287/10²) = √(120.5 + 2.9) = 11.1 cpm, not 11.0. The effect grows as the rate falls: at 19.11 mm it is 6.0 cpm, not 5.8.                                                                                                                                               | 1       |
| 3d        | Page 2, results table, last row                      | You divided by your own value, 0.0994. A percent difference from an accepted value is divided by the accepted value. Wanted: (0.110 − 0.0994) ÷ 0.110 × 100% = 9.6%, not 10.7%.                                                                                                                                                                                                                                                   | 1       |
| 4b        | Page 2, Q2(b)                                        | You explained well why the apron works on low-energy x-rays: photoelectric absorption and lead’s high Z. The question also asked why the same apron fails for Cs-137, and you did not get to that. Wanted: photoelectric absorption falls off steeply as energy rises (roughly 1/E³), so at 662 keV it can no longer do the job. Compton scattering takes the larger share, and half a millimeter of lead lets about 94% through. | 1       |
| **Total** |                                                      | **50 − 3 = 47**                                                                                                                                                                                                                                                                                                                                                                                                                   | **3**   |

**Work on this before the next lab**

1\. Include the background term in every uncertainty. In Lab 3 your net rates will fall as the distance grows, so this term will matter more at your farthest points than it did here.

2\. When you compare with an accepted or expected value, put that value on the bottom of the fraction.

3\. When a question asks you to explain a difference between two cases, write at least one sentence about each case before you move on.

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Nichols, Tyrone | Lab:              | Lab 2, gamma attenuation in lead |
|----------|-----------------|-------------------|----------------------------------|
| Bench:   | 2               | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **7** /10  | **9** /10   | **11** /12    | **7** /8        | **5** /8         | **2** /2             | 0        | **41** /50 |

**What you did well**

Your net rates are right at all seven stacks, with the background properly subtracted. Your graph is the right kind, every point is in the right place, and your slope comes from a regression with its standard error. Your Q1 and Q2(a) are worked clearly, and in Q2(a) you converted 0.50 mm to 0.050 cm correctly. You also said plainly that your uncertainty does not cover the gap.

**Where marks came off**

| **Line**  | **Where in your report**                           | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                                                                               | **Off** |
|-----------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1a        | Page 1, background line and data table             | The count times are missing. You divided by 6 in your example, but nowhere do you say that each trial ran 3 min or that the background ran 10 min. Wanted: “Background: 261 counts in 10 min” and “3 min per trial” in the column headings.                                                                                                                           | 1       |
| 1c        | Page 1, data table (Uncertainty column) and sample | You took the square root of the net rate (√993.4 = 31.5). The square-root rule works only on a number of counts, not on a rate. Wanted: σ_(R) = √(N/t² + B/t_(B)²). For 1 plate: √(6117/6² + 261/10²) = 13.1 cpm. Your error bars are more than twice as long as they should be.                                                                                      | 2       |
| 2b        | Page 1, graph, horizontal axis                     | The axis says only “Thickness”. Wanted: “Thickness of lead (mm)”. Writing the unit here would have helped you avoid the next mistake.                                                                                                                                                                                                                                 | 1       |
| 3a        | Page 1, Results, μ                                 | The digits are right but the unit is wrong. You plotted thickness in mm, so your slope is −0.1114 per mm. There are 10 mm in 1 cm, so μ = 0.1114 mm⁻¹ = 1.114 cm⁻¹, with uncertainty ±0.007 cm⁻¹. I marked everything after this on your own number, so it cost you one mark only. Corrected, HVL = 0.622 cm, μ/ρ = 0.0982 cm²/g, and you are about 11% low, not 91%. | 1       |
| 4b        | Page 2, Q2(b)                                      | You were right that Compton scattering is the main interaction at 662 keV. For the x-rays, “much lower energy, so easily stopped” does not say how. Wanted: at diagnostic energies, lead stops photons mainly by photoelectric absorption, which removes the photon completely and falls off steeply as energy rises (roughly 1/E³).                                  | 1       |
| 5b        | Page 2, Discussion, second paragraph               | Impure plates could lower μ, so this earned one mark, but it is a minor cause. Wanted the main one: our beam was not collimated, so some gamma rays that scattered in the lead still reached the tube. The rate behind the lead is then too high, the line is too shallow and μ comes out low.                                                                        | 2       |
| 5c        | Page 2, Discussion, last sentence                  | Longer counts shrink the random uncertainty, but yours was already under 1%, so they cannot close the gap. Wanted: a change that keeps scattered gamma rays out of the tube, such as a lead block with a small hole between the source and the plates.                                                                                                                | 1       |
| **Total** |                                                    | **50 − 9 = 41**                                                                                                                                                                                                                                                                                                                                                       | **9**   |

**Work on this before the next lab**

1\. Put a unit on both axes, then write the slope’s unit beside it straight away. Convert to the unit you need before you use the slope.

2\. Stop and check any surprising result. Needing 26.9 cm of lead, or being 91% off, is a sign to go back and look for a factor of 10. A half-value layer of 6.22 cm cannot be right when your own table shows the rate halving in about 6 mm.

3\. Take the square root of counts, never of cpm. Set up a spreadsheet column for √(N/t² + B/t_(B)²) before Lab 3.

4\. Write down the count time beside every count as you take it.

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Romero, Raymond | Lab:              | Lab 2, gamma attenuation in lead |
|----------|-----------------|-------------------|----------------------------------|
| Bench:   | 2               | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **9** /10  | **8** /10   | **12** /12    | **7** /8        | **7** /8         | **2** /2             | **−5**   | **40** /50 |

**What you did well**

Your uncertainties are correct at every stack, with the background term included. You found the uncertainty in μ properly, from the steepest and shallowest lines. Q2 is a complete answer: you named both interactions and explained why the balance shifts with energy. Your discussion ties scatter to a low μ in clear steps, and both of your changes to the setup would help.

**Where marks came off**

| **Line**  | **Where in your report**                            | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                             | **Off** |
|-----------|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1a        | Page 1, data table, 6.36 mm, T2                     | You wrote 2012 counts; the bench log says 2102. Two digits were swapped in copying. Wanted: 2102, which gives a sum of 4250 and a net rate of 682.2 cpm, not 667.2. Your arithmetic on the number you wrote was right, so this cost one mark only.                                                                  | 1       |
| 2b        | Page 1, graph, vertical axis                        | Your scale runs from 1 to 10,000 cpm, but your rates only run from 165 to 1410, so the points fill about a quarter of the height. That makes the slope hard to read accurately. Wanted: data filling more than half the graph in each direction. Plotting ln R on ordinary graph paper from 5.0 to 7.5 would do it. | 1       |
| 2c        | Page 2, “Slope: I used the first and last readings” | You drew a good straight line, then did not use it. A slope from two readings depends entirely on those two and ignores the other five. Wanted: read R off your drawn line at two places far apart, such as 0 and 19 mm, and use those values.                                                                      | 1       |
| 4a        | Page 2, Q1, number of half-value layers             | Your thickness is right. The number of layers is not 20 ÷ 2, because each layer halves what is left: after 2 layers you have 1/4, after 3 you have 1/8. Wanted: 2^(n) = 20, so n = ln 20 ÷ ln 2 = 4.3. You can check it from your own results: 2.68 cm ÷ 0.62 cm = 4.3. Ten layers would leave only about 0.1%.     | 1       |
| 5a        | Page 3, Discussion, first paragraph                 | You said how far off you were and that you were low, but not whether your uncertainty covers the gap. Wanted: ±0.02 in μ is ±0.0018 cm²/g in μ/ρ. The gap is 0.0113 cm²/g, about six times larger, so the results do not agree.                                                                                     | 1       |
| Late      | Upload record                                       | Due Thursday, January 22, 5:00 p.m.; received Friday, January 23, 11:38 a.m. The deduction is 5 points for each day or part of a day. Your report earned 45 before this.                                                                                                                                            | 5       |
| **Total** |                                                     | **Line scores 45; late −5; 50 − 10 = 40**                                                                                                                                                                                                                                                                           | **10**  |

**Work on this before the next lab**

1\. Upload on time. This cost you as much as all the other marks off put together.

2\. After copying your readings from the bench log, read each number back against it. Also look at your graph: your 6.36 mm point sits slightly below the line, and a point off the line is a reason to recheck the count.

3\. Before you draw the Lab 3 graph, find your largest and smallest values and choose scales so the points fill most of the page.

4\. Draw the line first, then take the slope from two well-separated places on the line, not from readings in your table.

5\. Finish your comparison by setting the gap beside your uncertainty.

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Valdez, Matthew | Lab:              | Lab 2, gamma attenuation in lead |
|----------|-----------------|-------------------|----------------------------------|
| Bench:   | 3               | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **8** /10  | **4** /10   | **11** /12    | **7** /8        | **6** /8         | **1** /2             | 0        | **37** /50 |

**What you did well**

Your raw data are complete, with units, and match the bench log. Reading the half-value layer off your curve at both one half and one quarter was a good check, and it gave you a sound HVL and μ. Your Q1 is well reasoned, and Q2(a) is correct with the units converted properly. A collimator is the right change to make.

**Where marks came off**

| **Line**  | **Where in your report**                                   | **What was wrong, and what was wanted**                                                                                                                                                                                                                                        | **Off** |
|-----------|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 1b        | Page 1, data table, 9.57 mm row                            | You wrote an average rate of 546.7 cpm. (1664 + 1724) ÷ 6 = 564.7, so two digits were swapped. Wanted: 564.7 − 26.5 = 538.2 cpm net, not 520.2. The other six rates are right.                                                                                                 | 1       |
| 1c        | Page 1, data table (Uncertainty column) and worked example | You used √N ÷ 6, which leaves out the uncertainty in the background you subtracted. Wanted: σ_(R) = √(N/t² + B/t_(B)²). At 19.12 mm: √(1290/6² + 265/10²) = 6.2 cpm, not 6.0.                                                                                                  | 1       |
| 2a        | Page 1, graph                                              | You plotted the rate itself on ordinary axes, which gives a curve. Wanted: ln(net rate) against thickness, or the rate on semi-log paper. The rate falls by the same fraction in every millimeter, so a log graph turns the curve into a straight line.                        | 2       |
| 2b        | Page 1, graph                                              | There are no error bars and no mention of them. Wanted: error bars or, since yours would be smaller than the dots, one sentence saying so.                                                                                                                                     | 1       |
| 2c        | Page 1, graph and the paragraph below it                   | You drew a smooth curve, so there is no straight line and no slope. Wanted: one best-fit straight line through the ln(net rate) points, with its slope, which is −μ.                                                                                                           | 3       |
| 3a        | Page 1, Results, μ                                         | Your value is right, but it has no uncertainty. Wanted: a ± value. Excel’s LINEST function gives one from the straight-line graph: about ±0.015 cm⁻¹ for your table.                                                                                                           | 1       |
| 4b        | Page 2, Q2(b)                                              | You explained the x-ray side well. “Too strong for the apron” does not explain the gamma-ray side. Wanted: photoelectric absorption falls off steeply as energy rises (roughly 1/E³), so at 662 keV it can no longer do the job and Compton scattering takes the larger share. | 1       |
| 5a        | Page 2, Discussion, first paragraph                        | You said how far off you were and that you were low, but not whether your uncertainty covers the gap. Wanted: ±0.015 in μ is ±0.0013 cm²/g in μ/ρ. The gap is 0.0113 cm²/g, more than eight times larger, so the results do not agree.                                         | 1       |
| 5b        | Page 2, Discussion, second paragraph                       | Scattering is the right cause, but “would affect the count rate” does not say which way. Wanted: scattered gamma rays still reach the tube, so the rate behind the lead is too high, the line is too shallow and μ comes out low.                                              | 1       |
| 6         | Page 1, μ/ρ, and page 2, percent difference                | 0.0986784 cm²/g and 10.2924% carry far more figures than your readings support. Wanted: 0.0987 cm²/g and 10%. You did round them sensibly in your discussion.                                                                                                                  | 1       |
| **Total** |                                                            | **50 − 13 = 37**                                                                                                                                                                                                                                                               | **13**  |

**Work on this before the next lab**

1\. Practice the log graph now; Lab 3 needs one. With this lab’s data, correct the 9.57 mm row, add a column for ln(net rate), plot it against thickness and fit a straight line. The slope should be about −1.09 per cm. Bring it to me if you get stuck.

2\. Use LINEST for the slope. It gives you the uncertainty as well.

3\. Add the background term to every uncertainty. It matters more when the rate is low, as it will be at the larger distances in Lab 3.

4\. When you name a cause, finish the sentence: does it make the result too high or too low, and why?

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Wells, Ama | Lab:              | Lab 2, gamma attenuation in lead |
|----------|------------|-------------------|----------------------------------|
| Bench:   | 3          | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **10** /10 | **10** /10  | **12** /12    | **8** /8        | **7** /8         | **2** /2             | 0        | **49** /50 |

**What you did well**

This is a thorough, accurate report. I reworked your table, fit and results and they all check, including the background term in every uncertainty and the ± carried through to μ, HVL and μ/ρ. Your graph is clear and fully labeled. Q2(b) gives both halves of the explanation. Your discussion shows that the gap is about ten times your uncertainty and explains exactly how scattered photons lower μ.

**Where marks came off**

| **Line**  | **Where in your report**           | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                                                                                                                                                                           | **Off** |
|-----------|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 5c        | Page 2, Discussion, last paragraph | Counting for 10 min instead of 6 is sensible practice, but it would not fix the problem you had just identified. Longer counts shrink the random uncertainty. Your gap is already ten times that uncertainty and comes from scatter, so you would get the same low μ with a smaller ±. Wanted: a change that keeps scattered photons out of the tube, such as a lead block with a small hole between the source and the plates, and another in front of the tube. | 1       |
| **Total** |                                    | **50 − 1 = 49**                                                                                                                                                                                                                                                                                                                                                                                                                                                   | **1**   |

**Work on this before the next lab**

1\. Match the fix to the cause. Ask first whether the problem is random (points jump about the line) or systematic (the whole result is pushed one way). Longer counts help only the first; the second needs a change to the setup.

2\. Lab 3 may show you both kinds. Your farthest points will have low rates, and there longer counts really do help. Scatter from the bench, or an error in where the distance is measured from, would push the result one way however long you count. Decide which you are dealing with before you propose a change.

3\. Keep your table layout and worked examples as they are. They will serve you just as well in Lab 3.

**Bienville School of Medical Imaging**

**RPH 121 laboratory report feedback**

| Student: | Yang, Arjun | Lab:              | Lab 2, gamma attenuation in lead |
|----------|-------------|-------------------|----------------------------------|
| Bench:   | 3           | Graded by / date: | E. Ellis / January 28, 2026      |

| **1 Data** | **2 Graph** | **3 Results** | **4 Questions** | **5 Discussion** | **6 Numbers, units** | **Late** | **Total**  |
|------------|-------------|---------------|-----------------|------------------|----------------------|----------|------------|
| **10** /10 | **10** /10  | **10** /12    | **7** /8        | **3** /8         | **2** /2             | 0        | **42** /50 |

**What you did well**

Your data table is complete and correct, including the background term in every uncertainty. Plotting log₁₀ of the rate is a perfectly good choice, and your graph, error bars, fitted line and slope are all right. Your arithmetic from μ onward is correct, Q2(b) is one of the clearest parts of your report, and you compared the gap with your uncertainty as asked.

**Where marks came off**

| **Line**  | **Where in your report**             | **What was wrong, and what was wanted**                                                                                                                                                                                                                                                                                                                                                    | **Off** |
|-----------|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 3a        | Page 1, Results, μ                   | You set μ equal to the slope of a log₁₀ graph. That is true only for natural logs. Since ln R = 2.303 × log₁₀ R, the slope on your graph is −μ/2.303. Wanted: μ = 2.303 × 0.474 = 1.09 ± 0.02 cm⁻¹. I marked everything after this on your own number, so it cost you marks only here. Corrected, HVL = 0.635 cm, μ/ρ = 0.0962 cm²/g, and you are about 13% low, not 62%.                  | 2       |
| 4b        | Page 1, Q2(a)                        | The question said to use the accepted μ/ρ, but you used your own μ of 0.474. Wanted: μ = 0.110 × 11.35 = 1.25 cm⁻¹, then e^(−1.25 × 0.050) = 0.94, so about 94% passes through, not 98%.                                                                                                                                                                                                   | 1       |
| 5b        | Page 2, Discussion, second paragraph | Beta particles cannot be the cause. The aluminum plate over the source was there to stop them before they reached the lead, and it stayed in place for every reading (handout, step 2). Wanted: our beam was not collimated, so some gamma rays that scattered in the lead still reached the tube. The rate behind the lead is then too high, the line is too shallow and μ comes out low. | 3       |
| 5c        | Page 2, Discussion, last sentence    | A second aluminum plate would change nothing, because the first already stops the betas. Wanted: a change that keeps scattered gamma rays out of the tube, such as a lead block with a small hole between the source and the plates.                                                                                                                                                       | 2       |
| **Total** |                                      | **50 − 8 = 42**                                                                                                                                                                                                                                                                                                                                                                            | **8**   |

**Work on this before the next lab**

1\. Before you use a slope, write out the equation of the line you plotted. Here: log₁₀ R = log₁₀ R₀ − (μ/2.303)x. Writing that line shows you the 2.303. The simplest fix is to use natural logs.

2\. If the Lab 3 graph has a log on both axes, use the same kind of log on each. The slope then comes out the same in either base and no 2.303 is needed.

3\. Treat a 62% gap as a warning. Check the result against your table: your rate fell by half in about 0.6 cm, so a half-value layer of 1.46 cm could not be right.

4\. Before you blame a cause, reread the procedure to see whether the setup already deals with it.

## Lab2\_score\_sheet.xlsx

[Open the file](output/Lab2_score_sheet.xlsx) · Excel workbook, 18 KB

**Sheet: Scores**

| RPH 121 Lab 2 score sheet, Spring 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Graded by: | E. Ellis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date: | January 28, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Student | Bench | 1a<br>Raw data | 1b<br>Net rates | 1c<br>Uncert. | 2a<br>Plot | 2b<br>Axes | 2c<br>Line, slope | 3a<br>μ | 3b<br>HVL | 3c<br>μ/ρ | 3d<br>% diff. | 4a<br>Q1 | 4b<br>Q2 | 5a<br>Compar. | 5b<br>Cause |
| Maximum |   | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 3 | 3 | 2 | 4 | 4 | 3 | 3 |
| Fields, Lawrence | 1 | 3 | 2 | 0 | 4 | 2 | 3 | 3 | 3 | 3 | 2 | 3 | 1 | 2 | 0 |
| Howard, Amber | 1 | 3 | 4 | 2 | 4 | 3 | 3 | 4 | 3 | 3 | 1 | 4 | 3 | 3 | 3 |
| Nichols, Tyrone | 2 | 2 | 4 | 1 | 4 | 2 | 3 | 3 | 3 | 3 | 2 | 4 | 3 | 3 | 1 |
| Romero, Raymond | 2 | 2 | 4 | 3 | 4 | 2 | 2 | 4 | 3 | 3 | 2 | 3 | 4 | 2 | 3 |
| Valdez, Matthew | 3 | 3 | 3 | 2 | 2 | 2 | 0 | 3 | 3 | 3 | 2 | 4 | 3 | 2 | 2 |
| Wells, Ama | 3 | 3 | 4 | 3 | 4 | 3 | 3 | 4 | 3 | 3 | 2 | 4 | 4 | 3 | 3 |
| Yang, Arjun | 3 | 3 | 4 | 3 | 4 | 3 | 3 | 2 | 3 | 3 | 2 | 4 | 3 | 3 | 0 |

… (more columns in the original file)

**Sheet: Check values**

| Check values used in marking |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A. From the bench log (instructor’s own fit) |   |   |   |   |   |   |   |
| Bench | Background (cpm) | Slope of ln R vs x (per cm) | Standard error (per cm) | μ (per cm) | HVL (cm) | μ/ρ (cm²/g) | % difference from 0.110 |
| Bench 1 | 28.7 | -1.1277 | 0.0104 | 1.1277 | 0.6147 | 0.0994 | 0.0968 |
| Bench 2 | 26.1 | -1.1146 | 0.0072 | 1.1146 | 0.6219 | 0.0982 | 0.1073 |
| Bench 3 | 26.5 | -1.0916 | 0.0153 | 1.0916 | 0.635 | 0.0962 | 0.1257 |
| Unweighted fits to all seven points, net rates. All three benches come out low, as expected with an uncollimated beam. Full working: Fit working tab. |   |   |   |   |   |   |   |
| B. Each report (line 3a test) |   |   |   |   |   |   |   |
| Student | μ from fit to student’s own table (per cm) | μ as reported, with unit | Reported μ in per cm | % apart | Within 5%? (Y/N) | Note |   |
| Fields, Lawrence | 1.059 | 1.0590 cm⁻¹ (no ±) | 1.059 | 0 | Y | Background not subtracted (charged on 1b). Right for the rates in the report. |   |
| Howard, Amber | 1.1277 | 1.128 ± 0.010 cm⁻¹ | 1.128 | 0.0003 | Y | Agrees. |   |
| Nichols, Tyrone | 1.1146 | 0.1114 ± 0.0007 cm⁻¹ | 0.1114 | 0.9001 | N | Digits are the slope per mm; true unit mm⁻¹, i.e. 1.114 per cm. Right digits, wrong unit: 2 of 3 for value. |   |
| Romero, Raymond | 1.1121 | 1.12 ± 0.02 cm⁻¹ | 1.12 | 0.0071 | Y | Slope taken from first and last readings (charged on 2c). Own table includes the 2012 miscopy. |   |
| Valdez, Matthew | 1.0916 | 1.12 cm⁻¹ (no ±) | 1.12 | 0.026 | Y | From HVL read off a curve, 0.693/0.62. Own table includes the swapped digits at 9.57 mm. |   |
| Wells, Ama | 1.0916 | 1.092 ± 0.015 cm⁻¹ | 1.092 | 0.0004 | Y | Agrees. |   |
| Yang, Arjun | 1.0916 | 0.474 ± 0.007 cm⁻¹ | 0.474 | 0.5658 | N | Slope of log₁₀ R used as μ; × 2.303 gives 1.092 per cm. Slope and μ wrongly related: 1 of 3 for value. |   |

**Sheet: Fit working**

| Working behind the Check values tab |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Unweighted least-squares fits of ln R against x, seven points each. Counts and plate thicknesses are from the bench log; student rates are copied from each report’s own table. |   |   |   |   |   |   |   |   |   |   |   |
| A. Bench log |   |   |   |   |   |   |   |   |   |   |   |
| Bench 1 | Background counts | 287 | Time (min) | 10 | Rate (cpm) | 28.7 |   |   |   |   |   |
| Bench | Stack | Plate added (mm) | x (cm) | Trial 1 (counts) | Trial 2 (counts) | N in 6 min | Gross (cpm) | Net R (cpm) | σR (cpm) | ln R | σR/R |
| 1 | 0 | 0 | 0 | 4603 | 4495 | 9098 | 1516.33 | 1487.63 | 15.9873 | 7.3049 | 0.0107 |
| 1 | 1 | 3.18 | 0.318 | 3218 | 3171 | 6389 | 1064.83 | 1036.13 | 13.4292 | 6.9433 | 0.013 |
| 1 | 2 | 3.22 | 0.64 | 2190 | 2149 | 4339 | 723.167 | 694.467 | 11.1085 | 6.5431 | 0.016 |
| 1 | 3 | 3.15 | 0.955 | 1571 | 1559 | 3130 | 521.667 | 492.967 | 9.477 | 6.2004 | 0.0192 |
| 1 | 4 | 3.2 | 1.275 | 1146 | 1089 | 2235 | 372.5 | 343.8 | 8.0594 | 5.8401 | 0.0234 |
| 1 | 5 | 3.19 | 1.594 | 801 | 842 | 1643 | 273.833 | 245.133 | 6.9648 | 5.5018 | 0.0284 |
| 1 | 6 | 3.17 | 1.911 | 582 | 622 | 1204 | 200.667 | 171.967 | 6.0261 | 5.1473 | 0.035 |
| Fit | Slope (per cm) | -1.1277 | Std. error | 0.0104 | Intercept | 7.2898 |   |   |   |   |   |
| Bench 2 | Background counts | 261 | Time (min) | 10 | Rate (cpm) | 26.1 |   |   |   |   |   |
| Bench | Stack | Plate added (mm) | x (cm) | Trial 1 (counts) | Trial 2 (counts) | N in 6 min | Gross (cpm) | Net R (cpm) | σR (cpm) | ln R | σR/R |
| 2 | 0 | 0 | 0 | 4352 | 4266 | 8618 | 1436.33 | 1410.23 | 15.5563 | 7.2515 | 0.011 |
| 2 | 1 | 3.16 | 0.316 | 3081 | 3036 | 6117 | 1019.5 | 993.4 | 13.1349 | 6.9011 | 0.0132 |
| 2 | 2 | 3.2 | 0.636 | 2148 | 2102 | 4250 | 708.333 | 682.233 | 10.9848 | 6.5254 | 0.0161 |
| 2 | 3 | 3.24 | 0.96 | 1497 | 1542 | 3039 | 506.5 | 480.4 | 9.3288 | 6.1746 | 0.0194 |
| 2 | 4 | 3.17 | 1.277 | 1152 | 1081 | 2233 | 372.167 | 346.067 | 8.0398 | 5.8466 | 0.0232 |
| 2 | 5 | 3.18 | 1.595 | 781 | 799 | 1580 | 263.333 | 237.233 | 6.819 | 5.469 | 0.0287 |
| 2 | 6 | 3.21 | 1.916 | 544 | 605 | 1149 | 191.5 | 165.4 | 5.8759 | 5.1084 | 0.0355 |
| Fit | Slope (per cm) | -1.1146 | Std. error | 0.0072 | Intercept | 7.2492 |   |   |   |   |   |
| Bench 3 | Background counts | 265 | Time (min) | 10 | Rate (cpm) | 26.5 |   |   |   |   |   |
| Bench | Stack | Plate added (mm) | x (cm) | Trial 1 (counts) | Trial 2 (counts) | N in 6 min | Gross (cpm) | Net R (cpm) | σR (cpm) | ln R | σR/R |
| 3 | 0 | 0 | 0 | 4630 | 4627 | 9257 | 1542.83 | 1516.33 | 16.118 | 7.3241 | 0.0106 |
| 3 | 1 | 3.21 | 0.321 | 3337 | 3293 | 6630 | 1105 | 1078.5 | 13.6681 | 6.9833 | 0.0127 |
| 3 | 2 | 3.17 | 0.638 | 2327 | 2263 | 4590 | 765 | 738.5 | 11.4083 | 6.6046 | 0.0154 |
| 3 | 3 | 3.19 | 0.957 | 1664 | 1724 | 3388 | 564.667 | 538.167 | 9.8367 | 6.2882 | 0.0183 |
| 3 | 4 | 3.15 | 1.272 | 1163 | 1157 | 2320 | 386.667 | 360.167 | 8.1911 | 5.8866 | 0.0227 |
| 3 | 5 | 3.22 | 1.594 | 910 | 877 | 1787 | 297.833 | 271.333 | 7.2311 | 5.6033 | 0.0267 |
| 3 | 6 | 3.18 | 1.912 | 647 | 643 | 1290 | 215 | 188.5 | 6.2035 | 5.2391 | 0.0329 |
| Fit | Slope (per cm) | -1.0916 | Std. error | 0.0153 | Intercept | 7.3194 |   |   |   |   |   |
| B. Each student’s own table of rates (x from part A; R as printed in the report; ln R calculated here) |   |   |   |   |   |   |   |   |   |   |   |
| Student | Bench |   | Stack 0 | Stack 1 | Stack 2 | Stack 3 | Stack 4 | Stack 5 | Stack 6 | Slope (per cm) | Std. error |
| Fields, Lawrence | 1 | x (cm) | 0 | 0.318 | 0.64 | 0.955 | 1.275 | 1.594 | 1.911 |   |   |
|   |   | R (cpm) | 1516.3 | 1064.8 | 723.2 | 521.7 | 372.5 | 273.8 | 200.7 |   |   |
|   |   | ln R | 7.324 | 6.9705 | 6.5837 | 6.2571 | 5.9202 | 5.6124 | 5.3018 | -1.059 | 0.0176 |
| Howard, Amber | 1 | x (cm) | 0 | 0.318 | 0.64 | 0.955 | 1.275 | 1.594 | 1.911 |   |   |
|   |   | R (cpm) | 1487.6 | 1036.1 | 694.5 | 493 | 343.8 | 245.1 | 172 |   |   |
|   |   | ln R | 7.3049 | 6.9432 | 6.5432 | 6.2005 | 5.8401 | 5.5017 | 5.1475 | -1.1277 | 0.0104 |
| Nichols, Tyrone | 2 | x (cm) | 0 | 0.316 | 0.636 | 0.96 | 1.277 | 1.595 | 1.916 |   |   |
|   |   | R (cpm) | 1410.2 | 993.4 | 682.2 | 480.4 | 346.1 | 237.2 | 165.4 |   |   |
|   |   | ln R | 7.2515 | 6.9011 | 6.5253 | 6.1746 | 5.8467 | 5.4689 | 5.1084 | -1.1146 | 0.0072 |
| Romero, Raymond | 2 | x (cm) | 0 | 0.316 | 0.636 | 0.96 | 1.277 | 1.595 | 1.916 |   |   |
|   |   | R (cpm) | 1410.2 | 993.4 | 667.2 | 480.4 | 346.1 | 237.2 | 165.4 |   |   |
|   |   | ln R | 7.2515 | 6.9011 | 6.5031 | 6.1746 | 5.8467 | 5.4689 | 5.1084 | -1.1121 | 0.0113 |
| Valdez, Matthew | 3 | x (cm) | 0 | 0.321 | 0.638 | 0.957 | 1.272 | 1.594 | 1.912 |   |   |
|   |   | R (cpm) | 1516.3 | 1078.5 | 738.5 | 520.2 | 360.2 | 271.3 | 188.5 |   |   |
|   |   | ln R | 7.324 | 6.9833 | 6.6046 | 6.2542 | 5.8867 | 5.6032 | 5.2391 | -1.0916 | 0.0155 |
| Wells, Ama | 3 | x (cm) | 0 | 0.321 | 0.638 | 0.957 | 1.272 | 1.594 | 1.912 |   |   |
|   |   | R (cpm) | 1516.3 | 1078.5 | 738.5 | 538.2 | 360.2 | 271.3 | 188.5 |   |   |
|   |   | ln R | 7.324 | 6.9833 | 6.6046 | 6.2882 | 5.8867 | 5.6032 | 5.2391 | -1.0916 | 0.0153 |
| Yang, Arjun | 3 | x (cm) | 0 | 0.321 | 0.638 | 0.957 | 1.272 | 1.594 | 1.912 |   |   |
|   |   | R (cpm) | 1516.3 | 1078.5 | 738.5 | 538.2 | 360.2 | 271.3 | 188.5 |   |   |
|   |   | ln R | 7.324 | 6.9833 | 6.6046 | 6.2882 | 5.8867 | 5.6032 | 5.2391 | -1.0916 | 0.0153 |
| Shaded rates differ from the bench-log value: background not subtracted (Fields, all seven), miscopied count (Romero, stack 2), digits swapped (Valdez, stack 3). |   |   |   |   |   |   |   |   |   |   |   |
