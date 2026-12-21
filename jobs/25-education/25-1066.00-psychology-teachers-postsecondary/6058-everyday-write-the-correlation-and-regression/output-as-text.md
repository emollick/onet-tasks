# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PSY215\_HW3\_data.csv

[Open the file](output/PSY215_HW3_data.csv) · CSV table, 1 KB

| Sleep | Stress | Commute |
|---|---|---|
| 6 | 22 | 45 |
| 6 | 31 | 60 |
| 6 | 26 | 65 |
| 6 | 23 | 40 |
| 5 | 18 | 20 |
| 7 | 18 | 40 |
| 7 | 12 | 30 |
| 6 | 17 | 70 |
| 7.5 | 19 | 50 |
| 6 | 21 | 35 |
| 9 | 8 | 10 |
| 6 | 29 | 25 |
| 7 | 19 | 50 |
| 6 | 26 | 35 |
| 5.5 | 26 | 85 |
| 6 | 25 | 65 |
| 7 | 11 | 45 |
| 6.5 | 18 | 50 |
| 7.5 | 13 | 30 |
| 6 | 19 | 65 |
| 6 | 21 | 50 |
| 7 | 21 | 35 |
| 6 | 19 | 70 |
| 6.5 | 15 | 45 |
| 7 | 30 | 40 |
| 6 | 17 | 10 |
| 6 | 17 | 25 |
| 8 | 30 | 30 |
| 6 | 27 | 40 |
| 7 | 19 | 10 |
| 8 | 16 | 100 |
| 6.5 | 15 | 55 |
| 7.5 | 18 | 70 |
| 8 | 12 | 70 |
| 6 | 19 | 45 |
| 6 | 26 | 100 |
| 7 | 19 | 50 |
| 6 | 13 | 20 |
| 7 | 14 | 45 |
| 6 | 22 | 110 |
| 8 | 10 | 85 |
| 6 | 23 | 70 |
| 5 | 22 | 15 |
| 5 | 19 | 20 |
| 8 | 15 | 50 |
| 9 | 13 | 50 |
| 4 | 30 | 30 |
| 8 | 20 | 30 |
| 6.5 | 20 | 55 |
| 6.5 | 16 | 60 |
| 5.5 | 26 | 45 |
| 7.5 | 10 | 50 |
| 4 | 28 | 70 |
| 6 | 30 | 35 |
| 7 | 15 | 65 |
| 6.5 | 23 | 25 |
| 8 | 17 | 20 |
| 6 | 16 | 45 |
| 8 | 8 | 55 |

… (25 more rows in the original file)

## PSY215\_HW3\_Fall2026.docx

[Open the file](output/PSY215_HW3_Fall2026.docx) · Word document, 39 KB

Kessling College of Nursing and Health Sciences  
PSY 215: Statistics for the Behavioral and Health Sciences

Homework 3: Correlation and Regression

**Due** Wednesday, October 14, 2026, 11:59 p.m., on the course site \| **50 points** \| Course Notes Ch. 7 and 8

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Section: \_\_\_\_\_\_\_\_

Show your work for every by-hand question. Carry at least three decimals through the steps and round final answers to two. Write r and r² without a leading zero, as we do in class (r = −.94). Hand in one PDF or Word file. Plan on about two hours.

At the first class meeting we said this homework would answer a question with our own class survey: **Do students who sleep less feel more stressed?** You will work it out by hand for a few students, then with jamovi for the whole class, and then explain the answer in words.

#### Part A. By hand (20 points)

Here are eight students from the class survey, chosen to keep the arithmetic short. Sleep (X) is hours of sleep on a typical weeknight. Stress (Y) is the total score on the Perceived Stress Scale. Scores can run from 0 to 40, and a higher score means more stress.

| **Student** | **Sleep (X)** | **Stress (Y)** | **X − Mx** | **Y − My** | **(X − Mx)(Y − My)** | **(X − Mx)²** | **(Y − My)²** |
|-------------|---------------|----------------|------------|------------|----------------------|---------------|---------------|
| 1           | 7             | 14             |            |            |                      |               |               |
| 2           | 6             | 25             |            |            |                      |               |               |
| 3           | 9             | 13             |            |            |                      |               |               |
| 4           | 5             | 22             |            |            |                      |               |               |
| 5           | 8             | 20             |            |            |                      |               |               |
| 6           | 6             | 26             |            |            |                      |               |               |
| 7           | 7             | 21             |            |            |                      |               |               |
| 8           | 8             | 19             |            |            |                      |               |               |
| Sum         |               |                |            |            |                      |               |               |

Part A work tableSleep and stress scores for eight students. The first three columns are filled in. The last five columns and the Sum row are blank for the student to complete.

A1. Find the two means, Mx and My. **(2)**

A2. Complete the table, here or on your own paper. Then write down SP, SSx and SSy. **(6)**

A3. Find r and r². In one sentence, say what r tells you about the direction and strength of the relationship for these eight students. **(4)**

A4. Find b and a, and write the regression equation for predicting stress from sleep. **(4)**

A5. Use your equation to predict the stress score of a student who sleeps 6 hours. Then find the residual for Student 6 and say in one sentence what it means. **(4)**

#### Part B. With jamovi (18 points)

Open **PSY215_HW3_data.csv**. It has one row for each of 84 students, from all four sections, who agreed to share their answers and answered every question used here. The file has no names or sections and the rows are in random order. Please do not try to work out whose row is whose.

| **Variable** | **What it holds**                                               |
|--------------|-----------------------------------------------------------------|
| Sleep        | Hours of sleep on a typical weeknight                           |
| Stress       | Perceived Stress Scale total, 0 to 40, already added up for you |
| Commute      | Minutes from door to door to get to campus, one way             |

Variables in the data fileThe three variables in the data file and what each one holds.

jamovi prints more than we have covered. Leave the p values, and anything else we have not used in class, alone for now. Testing starts in Week 10. If Scatterplot is missing from the menu on your own computer, add the free scatr module from the jamovi library (Modules, top right), or use a machine in Lab 4A or 4B.

B1. Use Analyses \> Exploration \> Scatterplot to make two scatterplots, each with Regression line set to Linear: (a) Sleep on the X-Axis and Stress on the Y-Axis, and (b) Commute on the X-Axis and Stress on the Y-Axis. Paste both. Describe the direction, form and strength of each in one or two sentences, and say where you see a point that stands apart in plot (a). **(6)**

B2. Use Analyses \> Regression \> Correlation Matrix, with N ticked, to find r for Sleep and Stress. Run it again for Commute and Stress. Paste both tables. Report each r. Which relationship is stronger, and how do the two values of r tell you? **(4)**

B3. Use Analyses \> Regression \> Linear Regression to predict Stress from Sleep. Paste the Model Coefficients table and write the regression equation. Say in words, with units, what b means. Then explain why a should not be read as the stress score of a real student. **(4)**

B4. One student reported 10 hours of sleep and very high stress. The answer is real, so it stays in the file. To see what one point can do, go to Data \> Filters, type **Sleep \< 10**, and find r for Sleep and Stress again. Report the new r. In two or three sentences, say what this one student does to r and why, and which r you would report for the whole class. Switch the filter off when you finish. **(4)**

#### Part C. Interpretation (12 points)

C1. A classmate writes, “Our survey shows that lack of sleep causes stress.” In four or five sentences, explain what is wrong with this claim. Describe one way stress could come first and one third variable that could be behind both. Finish with what the survey does show about sleep and stress. **(5)**

C2. Write one paragraph of five to seven sentences for a student newsletter whose readers have never taken statistics. Answer the question “Do students who sleep less feel more stressed?” using your results for the whole class. Say how strong the pattern is and how big the difference in stress is, who answered the survey, and what the survey cannot tell us. Use everyday words, with no symbols, and do not describe any one student. **(7)**

## PSY215\_HW3\_Key\_Fall2026.docx

[Open the file](output/PSY215_HW3_Key_Fall2026.docx) · Word document, 139 KB

Kessling College of Nursing and Health Sciences  
PSY 215: Statistics for the Behavioral and Health Sciences

Homework 3: Answer Key

50 points. Release to students Sunday, October 18.

#### How the points work

- **Whole points only.** Each row in a scoring table is earned or not. There are no half points.

- **Charge a slip once.** Take the point where the slip happens. After that, grade each step on the numbers the student brought into it, and give full points if the step is done correctly with those numbers. The example after A5 shows how.

- **Answers with no work (Part A).** Add up the points as usual, then give no more than half the question: A1 1, A2 3, A3 2, A4 2, A5 2. A completed table counts as work for A1 and A2.

- **Rounding.** Accept r and r² within .01 of the key (or of what the student’s own numbers give), and b, a, predictions and residuals within 0.05. If final answers in Part A are not rounded to two decimals, or early rounding puts an answer out of range, take 1 point once for the whole paper.

- **No points off for** a leading zero (−0.70), three decimals copied from jamovi, or a p value that was copied or mentioned. Write a comment instead. “Significant” earns nothing and costs nothing.

- **Late work.** Total the paper first, then take off 5 points per day, up to three days.

#### Part A (20 points)

##### A1 (2)

Mx = 56/8 = 7.00. My = 160/8 = 20.00.

| **Points** | **Give the points for** |
|------------|-------------------------|
| 1          | Mx = 7                  |
| 1          | My = 20                 |

A1 scoringPoints for question A1. Each row is one scoring step; the steps add to 2.

##### A2 (6)

| **Student** | **Sleep (X)** | **Stress (Y)** | **X − Mx** | **Y − My** | **(X − Mx)(Y − My)** | **(X − Mx)²** | **(Y − My)²** |
|-------------|---------------|----------------|------------|------------|----------------------|---------------|---------------|
| 1           | 7             | 14             | 0          | −6         | 0                    | 0             | 36            |
| 2           | 6             | 25             | −1         | 5          | −5                   | 1             | 25            |
| 3           | 9             | 13             | 2          | −7         | −14                  | 4             | 49            |
| 4           | 5             | 22             | −2         | 2          | −4                   | 4             | 4             |
| 5           | 8             | 20             | 1          | 0          | 0                    | 1             | 0             |
| 6           | 6             | 26             | −1         | 6          | −6                   | 1             | 36            |
| 7           | 7             | 21             | 0          | 1          | 0                    | 0             | 1             |
| 8           | 8             | 19             | 1          | −1         | −1                   | 1             | 1             |
| **Sum**     | **56**        | **160**        | **0**      | **0**      | **−30**              | **12**        | **152**       |

A2 completed tableCompleted work table for Part A: deviations, products and squares for eight students, with sums.

SP = −30. SSx = 12. SSy = 152.

| **Points** | **Give the points for**                                               |
|------------|-----------------------------------------------------------------------|
| 1          | X − Mx column                                                         |
| 1          | Y − My column                                                         |
| 1          | Products column, signs included                                       |
| 1          | SP: the student’s own products added correctly (−30)                  |
| 1          | SSx: the student’s own X deviations squared and added correctly (12)  |
| 1          | SSy: the student’s own Y deviations squared and added correctly (152) |

A2 scoringPoints for question A2. Each row is one scoring step; the steps add to 6.

One or more wrong cells in a column lose that column’s point only. A wrong mean from A1 is not charged again here.

##### A3 (4)

r = −30 / √(12 · 152) = −30 / √1824 = −30 / 42.708 = −.70. r² = .49.

For these eight students, sleep and stress were strongly and negatively related: those who slept less tended to report more stress.

| **Points** | **Give the points for**                                                                               |
|------------|-------------------------------------------------------------------------------------------------------|
| 1          | Setup: SP over the square root of SSx times SSy, with the student’s numbers                           |
| 1          | r = −.70, with the minus sign                                                                         |
| 1          | r² = .49, or the square of the student’s own r                                                        |
| 1          | Sentence gives both direction and strength and fits the student’s own r. “Large” is fine for “strong” |

A3 scoringPoints for question A3. Each row is one scoring step; the steps add to 4.

##### A4 (4)

b = SP / SSx = −30/12 = −2.50. a = My − b·Mx = 20 − (−2.50)(7) = 37.50.

Ŷ = −2.50X + 37.50. Check: at X = 7, Ŷ = 20.00, so the line goes through (Mx, My).

| **Points** | **Give the points for**                                                                                 |
|------------|---------------------------------------------------------------------------------------------------------|
| 1          | Setup for b: SP over SSx                                                                                |
| 1          | b = −2.50                                                                                               |
| 1          | a = 37.50                                                                                               |
| 1          | Equation written with Ŷ and X, using the student’s own b and a. Either order is fine: Ŷ = 37.50 − 2.50X |

A4 scoringPoints for question A4. Each row is one scoring step; the steps add to 4.

##### A5 (4)

At X = 6, Ŷ = −2.50(6) + 37.50 = 22.50. Student 6 (X = 6, Y = 26): residual = 26 − 22.50 = 3.50.

Student 6 reported 3.5 points more stress than the line predicts for someone who sleeps 6 hours.

| **Points** | **Give the points for**                                                                                            |
|------------|--------------------------------------------------------------------------------------------------------------------|
| 1          | 6 put into the student’s own equation                                                                              |
| 1          | Ŷ = 22.50                                                                                                          |
| 1          | Residual = Y − Ŷ = 3.50, with the correct sign                                                                     |
| 1          | Sentence says actual stress was higher than predicted (or lower, if that is what the student’s own residual shows) |

A5 scoringPoints for question A5. Each row is one scoring step; the steps add to 4.

##### Example: one slip, charged once

A student writes Student 6’s product as 6 instead of −6 and does everything else correctly.

| **Question** | **What the student gets**                                                                                       | **Score**    |
|--------------|-----------------------------------------------------------------------------------------------------------------|--------------|
| A1           | Both means correct                                                                                              | 2 of 2       |
| A2           | SP = −18. SSx and SSy correct. The products column loses its point. SP is added correctly, so that point stands | 5 of 6       |
| A3           | r = −18/42.708 = −.42, r² = .18, “a medium, negative relationship”                                              | 4 of 4       |
| A4           | b = −1.50, a = 30.50, Ŷ = −1.50X + 30.50                                                                        | 4 of 4       |
| A5           | Ŷ = 21.50, residual = 4.50, “more stress than predicted”                                                        | 4 of 4       |
| **Part A**   | **One slip costs one point**                                                                                    | **19 of 20** |

One-slip scoring exampleWorked scoring example for a single sign slip in question A2. The student earns 19 of 20.

##### Other mistakes you may see in Part A

| **Mistake**                           | **What you will see**                                 | **Score**                                                                                                   |
|---------------------------------------|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| A3: minus sign dropped                | r = .70, r² = .49, “strong, positive”                 | 3 of 4. Loses the r point. The sentence fits the student’s own r                                            |
| A3: square root forgotten             | r = −30/1824 = −.02, r² = .00, “very weak”            | 3 of 4. Loses the setup point                                                                               |
| A3: SSx and SSy added, not multiplied | r = −30/√164 = −2.34                                  | At most 1 of 4, for the sentence. An r beyond ±1.00 earns no setup, r or r² point                           |
| A4: divided by SSy instead of SSx     | b = −30/152 = −0.20, a = 21.38 (21.40 from rounded b) | 3 of 4. Loses the setup point                                                                               |
| A4: b·Mx added to My                  | a = 20 + (−17.50) = 2.50                              | 3 of 4. Loses the a point. A5 then gives Ŷ = −12.50 and residual 38.50, full points                         |
| A5: residual taken as Ŷ − Y           | −3.50                                                 | 3 of 4. The sentence earns its point if it says higher than predicted, or if it fits the student’s own sign |

Part A common mistakesCommon mistakes in Part A, the numbers they produce, and the score to give.

#### Part B (18 points)

Everyone uses the same file, so the numbers should match these.

##### B1 (6)

**Plot (a)**

(picture: Plot (a), Sleep on the X-Axis and Stress on the Y-Axis, 84 students. The points slope down from upper left to lower right around a straight line that falls from about 26 at 4 hours to about 11 at 10 hours. One point stands apart at the upper right: 10 hours of sleep and a stress score of 35.)

**Plot (b)**

(picture: Plot (b), Commute on the X-Axis and Stress on the Y-Axis, 84 students. The points form a shapeless cloud from 10 to 120 minutes. The line is almost flat, rising from about 19 to about 21.)

\(a\) Negative: students who sleep less tend to report more stress. The points follow a roughly straight line, with a moderate amount of scatter around it. One point stands apart at the upper right, at 10 hours of sleep and a stress score of 35.

\(b\) Almost no relationship. The points form a shapeless cloud and the line is nearly flat.

| **Points** | **Give the points for**                                                                                                   |
|------------|---------------------------------------------------------------------------------------------------------------------------|
| 1          | Plot (a) pasted, Sleep on the X-Axis, line showing                                                                        |
| 1          | Plot (b) pasted, Commute on the X-Axis, line showing                                                                      |
| 1          | \(a\) Direction: negative, or the same thing in words                                                                     |
| 1          | \(a\) Form and strength: roughly straight, and moderate (“medium” or “fairly strong” is fine; “weak” or “perfect” is not) |
| 1          | \(a\) Places the point that stands apart: far right and high, or 10 hours with high stress                                |
| 1          | \(b\) Very weak or no relationship. “Slightly positive” is fine if the student also says very weak                        |

B1 scoringPoints for question B1. Each row is one scoring step; the steps add to 6.

Axes swapped in both plots: take 1 point, not 2.

##### B2 (4)

| **Pair**           | **Pearson’s r in jamovi** | **Report as** | **N** |
|--------------------|---------------------------|---------------|-------|
| Sleep and Stress   | −0.437                    | r = −.44      | 84    |
| Commute and Stress | 0.061                     | r = .06       | 84    |

B2 resultsCorrelations for the two pairs of variables.

Sleep and Stress is the stronger relationship, because −.44 is farther from zero than .06. The sign gives direction, not strength.

| **Points** | **Give the points for**                                                                                                                            |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | Both tables pasted, with N showing. One table that holds all three variables is fine                                                               |
| 1          | Sleep and Stress: r = −.44, with the minus sign                                                                                                    |
| 1          | Commute and Stress: r = .06                                                                                                                        |
| 1          | Sleep and Stress is stronger because its r is farther from zero (or larger once the sign is ignored). Naming the pair with no reason earns nothing |

B2 scoringPoints for question B2. Each row is one scoring step; the steps add to 4.

##### B3 (4)

| **Predictor** | **Estimate in jamovi** |
|---------------|------------------------|
| Intercept (a) | 36.62                  |
| Sleep (b)     | −2.57                  |

B3 resultsModel coefficients for predicting Stress from Sleep.

Ŷ = −2.57X + 36.62. For each additional hour of sleep, the line predicts 2.57 fewer points of stress.

a is the prediction for a student who sleeps 0 hours. No one in the file sleeps less than 4 hours, so 0 is outside the data, and no one sleeps 0 hours on a typical night.

| **Points** | **Give the points for**                                                                                           |
|------------|-------------------------------------------------------------------------------------------------------------------|
| 1          | b = −2.57, as the number that multiplies X                                                                        |
| 1          | a = 36.62, as the number added. If the table is not pasted, this point is lost                                    |
| 1          | b in words with both units: per hour of sleep, about 2.57 (or 2.6) points of stress lower                         |
| 1          | a is the prediction at 0 hours, and 0 is outside the range of the data or makes no sense. Either reason is enough |

B3 scoringPoints for question B3. Each row is one scoring step; the steps add to 4.

##### B4 (4)

With the filter on, N = 83 and r = −.58 (jamovi shows −0.582).

This one student makes r weaker, moving it from −.58 to −.44. Most students who sleep more report less stress, but this student has the most sleep in the class and a very high stress score, so the point sits far from the others and against the pattern. The answer is real, so the r to report for the whole class is −.44, with all 84 students.

| **Points** | **Give the points for**                                                                                                                                                             |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | New r = −.58                                                                                                                                                                        |
| 1          | Says the student makes r weaker (closer to zero), or that r is stronger without the student                                                                                         |
| 1          | Why: the point goes against the pattern of the rest, with long sleep and high stress. “It is an outlier” with no more than that earns nothing                                       |
| 1          | Reports r = −.44 for the whole class, because the answer is real or the student is part of the class. Reporting both values is fine if −.44 is named as the one for the whole class |

B4 scoringPoints for question B4. Each row is one scoring step; the steps add to 4.

“r went up” and “r went down” are unclear for a negative number. Give the second point only if the rest of the answer shows the student means stronger or weaker.

##### Other mistakes you may see in Part B

| **Mistake**                                | **What you will see**        | **Score**                                                                              |
|--------------------------------------------|------------------------------|----------------------------------------------------------------------------------------|
| B2: r read from the regression output      | r = .44, with no minus sign  | Loses the Sleep and Stress point. jamovi’s R in the Model Fit table never shows a sign |
| B3: Sleep and Stress in each other’s boxes | Ŷ = −0.07X + 8.12            | Loses both equation points. The last two rows can still be earned                      |
| B3: filter from B4 still on                | Ŷ = −3.51X + 42.53           | Take 1 point, for the equation. Accept 3.51 in the sentence                            |
| B2: filter from B4 still on                | r = −.58 and r = .07, N = 83 | Take 1 point                                                                           |
| B4: filter typed but not working           | r = −.44, N = 84 again       | Loses the first point. The rest can still be earned                                    |

Part B common mistakesCommon mistakes in Part B, the numbers they produce, and the score to give.

#### Part C (12 points)

Answers will vary. Look for the ideas in each row, in any order and any wording. Do not take points off for spelling or grammar unless you cannot tell what is meant. C1 has no point for length. If a paragraph in C2 describes one student, write a comment but take nothing off.

##### C1 (5)

| **Points** | **Give the points for**                                                                                                                                                                                                                   |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | Says that a correlation, or a survey like this one, does not show cause                                                                                                                                                                   |
| 1          | Stress first, with a reason: for example, worry keeps people awake. “It could be the other way around” with no more than that earns nothing                                                                                               |
| 1          | Names a specific third variable: long hours of paid work, a heavy course load, a health problem, and so on. “Other factors” earns nothing. Commute does not earn the point, because it is related to neither sleep nor stress in our data |
| 1          | Says how that variable could affect both sleep and stress                                                                                                                                                                                 |
| 1          | Says what the survey does show: students who sleep less tend to report more stress. “They are related” with no direction earns nothing                                                                                                    |

C1 scoringPoints for question C1. Each row is one scoring step; the steps add to 5.

**Earns 5 of 5.** “The survey found that sleep and stress go together, but that does not show that one causes the other. It could work the other way: students who are stressed may lie awake worrying and so sleep less. A third variable could also be behind both. A student who works long hours at a job has less time to sleep and also has more to feel stressed about. What the survey does show is that students in our class who sleep less tend to report more stress.”

**Earns 3 of 5.** “Correlation is not causation, so the classmate cannot say that. Maybe stress comes first, because stressed people have trouble falling asleep. There could also be other factors that we did not measure. The survey does show that students who sleep less usually have more stress.” This answer does not name a third variable, so it loses that point and the point for linking it to both.

##### C2 (7)

| **Points** | **Give the points for**                                                                                                                               |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | Answers the question: yes, students who sleep less tend to report more stress. Wording such as “leads to” does not lose this point; see the fifth row |
| 1          | Says how strong the pattern is: moderate, or a clear pattern with many exceptions                                                                     |
| 1          | Gives the size in stress points: about 2.6 points per hour of sleep, or predicted scores for two amounts of sleep between 4 and 10 hours              |
| 1          | Says who answered: students in this statistics course, or 84 students at the college                                                                  |
| 1          | Says the survey cannot show that too little sleep causes stress, and makes no causal claim elsewhere in the paragraph                                 |
| 1          | Everyday words: no symbols (r, b, Ŷ, N), and no “correlation”, “regression” or “slope” unless explained                                               |
| 1          | One paragraph of five to seven sentences                                                                                                              |

C2 scoringPoints for question C2. Each row is one scoring step; the steps add to 7.

For the third row, the line predicts 23.76 at 5 hours, 21.19 at 6, 18.61 at 7 and 16.04 at 8. Accept anything within 0.1 of these, or rounded to whole numbers.

**Earns 7 of 7.** “Yes, on the whole, students who sleep less do report more stress. We asked students in our statistics course how long they sleep on a typical weeknight and had them fill out a stress questionnaire scored from 0 to 40, and 84 of them gave complete answers. Based on the overall pattern, we would expect a student who sleeps 5 hours to score about 24 and a student who sleeps 8 hours to score about 16. The pattern is moderate, so there are many exceptions: some short sleepers feel fairly calm, and some long sleepers feel quite stressed. The survey cannot tell us that losing sleep causes stress. Stress may be what keeps people awake, or something else, such as long hours at work, may be behind both.”

**Earns 4 of 7.** “There was a moderate negative correlation between sleep and stress, r = −.44. This means that sleeping less leads to more stress. For every extra hour of sleep, stress goes down by 2.57 points on a scale from 0 to 40. I found this by analyzing the data in jamovi. Students should try to get more sleep, especially before exams.” It earns the first, second, third and seventh rows. It does not say who answered, it treats the result as cause, and it uses a symbol and an unexplained term.
