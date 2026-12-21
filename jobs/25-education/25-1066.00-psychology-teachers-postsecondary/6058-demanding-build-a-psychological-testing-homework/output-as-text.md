# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Homework4.docx

[Open the file](output/Homework4.docx) · Word document, 42 KB

**PSY 315 Psychological Testing and Measurement, Summer 2026**

Homework 4: Which cut score for Summit Avenue?

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Section \_\_\_\_\_\_\_\_ **Total: 100 points**

[TABLE]

**Where answers go.** Fill in Tables 2 and 3 and the blanks in question 8 on these sheets. Page 3 has space for the working for questions 7 and 8. Write everything else on your own paper, numbered, and staple it to these sheets. Show your working. An answer with no working earns half marks at most.

**Numbers.** Carry at least three figures through your working and round once, at the end. Give percentages to the nearest whole number and people to the nearest whole person. The handout covers everything here that we have not yet done in class. Allow about three and a half hours in all.

#### What this is for

On 1 July the college clinic starts using the Piedmont Mood Checklist (PMC-10) at its Summit Avenue site. Miguel Romero, the clinic manager, has to settle the cut score by 26 June. It can be 8, 10 or 13. He has said he would like to read what students come up with. You will use data from the clinic’s other site, Bessemer Avenue, to advise him.

#### Part 1. Warm-up (10 points)

The PMC-10 has ten lines about the past two weeks. Each is marked 0 (not at all), 1 (some days), 2 (most days) or 3 (nearly every day). Totals run from 0 to 30, and higher totals mean more signs of depression. Item 4 (“I had enough energy for what I had to do”) and item 7 (“I could keep my mind on what I was doing”) are worded the other way from the rest, so they must be turned round before you add up. Here are the marks made by Mr. D, who is made up:

| **Item** | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **9** | **10** |
|----------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|
| **Mark** | 1     | 1     | 2     | 1     | 1     | 1     | 1     | 0     | 1     | 0      |

**1.** Work out Mr. D’s total. **(4 points)**

**2.** The PMC-10 has a standard deviation of 5.2 and a coefficient alpha of .87. Work out the standard error of measurement and put a 95% band round Mr. D’s total. Give the bottom and top of the band. **(6 points)**

#### Part 2. The data (27 points)

Between September 2025 and February 2026, 620 adults at Bessemer Avenue filled in the PMC-10. Later, 185 of them had a 50-minute diagnostic interview. The interview is the standard the form is judged against. In this homework, “depressed” means that the interview found a current major depressive episode. Before each interview the clinician read the patient’s chart and intake packet, which had the filled-in form in it.

The clinic invited everyone who scored 10 or more, but only a random share of those who scored lower. Some who were invited were not interviewed. So each person who was interviewed stands for a different number of people who filled in the form (handout, section 1).

**Table 1. Who was interviewed**

| **PMC-10 total** | **Filled in the form** | **Interviewed** | **Each person interviewed stands for** |
|------------------|------------------------|-----------------|----------------------------------------|
| 0 to 4           | 320                    | 40              | 320 ÷ 40 = 8 people                    |
| 5 to 9           | 180                    | 45              | 180 ÷ 45 = 4 people                    |
| 10 or more       | 120                    | 100             | 120 ÷ 100 = 1.2 people                 |

Homework4_Data.xlsx has one row for each of the 620 people. The last column, stands_for, holds the number from Table 1. Adding up that column for the people you want tells you how many of the 620 they stand for. This formula, typed in an empty cell of the Data sheet, adds it up for depressed people who scored 5 or more. It gives 88.

> =SUMIFS(E:E, C:C, "\>=5", D:D, "Depressed")

Change the 5 to move the cut score. For people below a cut score, change \>= to \<. To count people who were not depressed, change the last word to "Not depressed". If you prefer, use the filter arrows, select the last column, and read the Sum at the bottom of the window.

**3.** Fill in the first two blank columns of Table 2. The bottom row is for everyone, whatever they scored. Its two numbers should add up to 620. **(8 points)**

**4.** Work out the sensitivity and specificity at each cut score and fill in the last two columns. Show the working for all six on your own paper. **(12 points)**

**Table 2. Bessemer Avenue, out of 620 people**

| **Cut score** | **Depressed, at or above the cut** | **Not depressed, below the cut** | **Sensitivity** | **Specificity** |
|---------------|------------------------------------|----------------------------------|-----------------|-----------------|
| **8**         |                                    |                                  |                 |                 |
| **10**        |                                    |                                  |                 |                 |
| **13**        |                                    |                                  |                 |                 |
| **Everyone**  | All depressed:                     | All not depressed:               | (leave blank)   | (leave blank)   |

**5.** The clinic’s fact sheet says sensitivity is 86% at a cut score of 10. It counted each interviewed person once: 58 were depressed and 50 of those had scored 10 or more. In up to three sentences, say why that figure differs from yours and which one Miguel should use. **(7 points)**

#### Part 3. The decision (36 points)

This is what Miguel has told us about Summit Avenue.

• About 1,000 different adults come in each year. Each will fill in the PMC-10 once a year.

• Anyone at or above the cut score gets a 50-minute interview with an outside contractor. Anyone below it gets nothing until the next annual visit.

• The contract pays for 14 interviews a month, which is 168 a year. Past that, people wait. Miguel can ask for more in the October budget but cannot promise it.

• The medical staff do not want to miss more than one in four of the patients who are depressed.

• About 4 in 100 Summit Avenue adults have a depression code in the chart. Separately, last fall the clinic interviewed 250 Summit Avenue adults in a row, with no form first, using the same interview as at Bessemer Avenue. Twenty of them were depressed.

• Miguel is leaning toward 10, because of the 86% on the fact sheet. He would go to 13 if too many people would be sent to interview.

**6.** Miguel has given two figures for how common depression is at Summit Avenue. In up to three sentences, say which one you will use and why. Then write down how many of the 1,000 adults you expect to be depressed, and how many not. **(4 points)**

**7.** Use your answers to questions 4 and 6 to fill in Table 3. Show your working in the space under question 8. **(9 points)**

**Table 3. Summit Avenue, one year, 1,000 adults**

| **Cut score** | **Depressed, at or above the cut** | **Not depressed, at or above the cut** | **Interviews needed in a year** |
|---------------|------------------------------------|----------------------------------------|---------------------------------|
| **8**         |                                    |                                        |                                 |
| **10**        |                                    |                                        |                                 |
| **13**        |                                    |                                        |                                 |

**8.** Choose the cut score you will recommend: \_\_\_\_\_\_. For that cut score, work out these four numbers for Summit Avenue and write them in. **(8 points)**

> a\. Depressed people below the cut, who would be missed in a year: \_\_\_\_\_\_\_\_
>
> b\. People below the cut who are not depressed, in a year: \_\_\_\_\_\_\_\_
>
> c\. Of every 100 people who score **at or above** the cut, about \_\_\_\_\_\_\_\_ are depressed. (This is the positive predictive value.)
>
> d\. Of every 100 people who score **below** the cut, about \_\_\_\_\_\_\_\_ are not depressed. (This is the negative predictive value.)

Working for questions 7 and 8:

**9.** Write Miguel a letter of about half a page (200 words) recommending a cut score. Use your own numbers to show how it does on both of his limits: people missed and interviews. If it breaks a limit, say so and tell him what to do about it. Name one weakness in the evidence from Bessemer Avenue and say what it means for your advice. **(15 points)**

#### Part 4. The case (27 points)

Ms. K is made up. She is 34, works the front counter at a dry cleaner, and lives with her mother and her nine-year-old son. In January she came to Bessemer Avenue for a blood pressure check and scored 16 on the PMC-10. At interview she was depressed. She chose counseling and came to six sessions in eight weeks. Her hours at work were cut during that time. At the end of week 8 she filled in the form again and scored 9.

**Table 4. Ms. K’s two forms, as she marked them**

| **Item** |                                                                  | **First visit** | **Week 8** |
|----------|------------------------------------------------------------------|-----------------|------------|
| 1        | Felt down for most of the day                                    | 2               | 1          |
| 2        | Lost interest in things I usually like                           | 2               | 1          |
| 3        | Slept badly, or far too much                                     | 2               | 1          |
| 4        | Had enough energy for what I had to do                           | 1               | 2          |
| 5        | Ate much less or much more than usual                            | 2               | 1          |
| 6        | Felt I had let myself or my family down                          | 2               | 2          |
| 7        | Could keep my mind on what I was doing                           | 1               | 2          |
| 8        | Slowed down, or too restless to sit still                        | 1               | 0          |
| 9        | Cried, or felt close to crying                                   | 1               | 0          |
| 10       | Thought I would be better off dead, or thought of hurting myself | 0               | 1          |
|          | **Total, with items 4 and 7 turned round**                       | **16**          | **9**      |

The counselor wrote at week 8: “PMC-10 down from 16 to 9, now below the cut score. Says counseling has been useful and she is sleeping better. Good response. Plan: finish counseling, screen again at next annual visit.”

The PMC-10 has two reliability figures. Coefficient alpha is .87 (620 forms). The two-week retest correlation is .72 (84 patients, who filled in the form twice when nothing had been done to change their scores). The standard deviation is 5.2.

**10.** Is the drop in Ms. K’s score real, or could it be error of measurement? Work out the standard error of measurement, the standard error of the difference, and the size of change that would be more than error (95%). Then, in up to three sentences, say whether the drop is real, which reliability figure you used, and why. **(9 points)**

**11.** What should happen next for Ms. K? Read her two forms line by line, not just the totals, and look again at the counselor’s plan. In up to three sentences, say what should be done, by whom, and how soon. **(8 points)**

**12.** Mrs. L, who is made up, is 61. She comes to Summit Avenue about her diabetes, and her PMC-10 total is at or above the cut score you recommended. She asks, “Does this mean I have depression?” Write what you would say to her, in about 100 plain words. Include what your number from question 8c means for her and what happens next. **(10 points)**

If anything in this homework is close to home, you can call or text 988, the Suicide and Crisis Lifeline, at any hour.

## Homework4\_Data.xlsx

[Open the file](output/Homework4_Data.xlsx) · Excel workbook, 21 KB

**Sheet: Data**

| person | band | band\_from | interview\_result | stands\_for |
|---|---|---|---|---|
| 1 | 0 to 4 | 0 | No interview |   |
| 2 | 5 to 7 | 5 | Not depressed | 4 |
| 3 | 0 to 4 | 0 | No interview |   |
| 4 | 0 to 4 | 0 | No interview |   |
| 5 | 8 to 9 | 8 | No interview |   |
| 6 | 0 to 4 | 0 | No interview |   |
| 7 | 13 to 30 | 13 | Depressed | 1.2 |
| 8 | 0 to 4 | 0 | No interview |   |
| 9 | 13 to 30 | 13 | Depressed | 1.2 |
| 10 | 5 to 7 | 5 | No interview |   |
| 11 | 5 to 7 | 5 | No interview |   |
| 12 | 0 to 4 | 0 | No interview |   |
| 13 | 5 to 7 | 5 | Depressed | 4 |
| 14 | 0 to 4 | 0 | No interview |   |
| 15 | 0 to 4 | 0 | No interview |   |
| 16 | 0 to 4 | 0 | No interview |   |
| 17 | 0 to 4 | 0 | No interview |   |
| 18 | 5 to 7 | 5 | No interview |   |
| 19 | 5 to 7 | 5 | Depressed | 4 |
| 20 | 5 to 7 | 5 | No interview |   |
| 21 | 5 to 7 | 5 | No interview |   |
| 22 | 8 to 9 | 8 | Depressed | 4 |
| 23 | 5 to 7 | 5 | No interview |   |
| 24 | 0 to 4 | 0 | No interview |   |
| 25 | 8 to 9 | 8 | No interview |   |
| 26 | 0 to 4 | 0 | No interview |   |
| 27 | 0 to 4 | 0 | Not depressed | 8 |
| 28 | 8 to 9 | 8 | No interview |   |
| 29 | 0 to 4 | 0 | Not depressed | 8 |
| 30 | 0 to 4 | 0 | Not depressed | 8 |
| 31 | 8 to 9 | 8 | No interview |   |
| 32 | 10 to 12 | 10 | Not depressed | 1.2 |
| 33 | 0 to 4 | 0 | No interview |   |
| 34 | 13 to 30 | 13 | Depressed | 1.2 |
| 35 | 0 to 4 | 0 | No interview |   |
| 36 | 5 to 7 | 5 | No interview |   |
| 37 | 5 to 7 | 5 | Not depressed | 4 |
| 38 | 0 to 4 | 0 | No interview |   |
| 39 | 0 to 4 | 0 | No interview |   |
| 40 | 0 to 4 | 0 | Not depressed | 8 |
| 41 | 0 to 4 | 0 | No interview |   |
| 42 | 0 to 4 | 0 | No interview |   |
| 43 | 10 to 12 | 10 | Depressed | 1.2 |
| 44 | 0 to 4 | 0 | Not depressed | 8 |
| 45 | 5 to 7 | 5 | No interview |   |
| 46 | 10 to 12 | 10 | Not depressed | 1.2 |
| 47 | 0 to 4 | 0 | No interview |   |
| 48 | 0 to 4 | 0 | No interview |   |
| 49 | 0 to 4 | 0 | No interview |   |
| 50 | 0 to 4 | 0 | No interview |   |
| 51 | 5 to 7 | 5 | No interview |   |
| 52 | 13 to 30 | 13 | Depressed | 1.2 |
| 53 | 5 to 7 | 5 | No interview |   |
| 54 | 0 to 4 | 0 | No interview |   |
| 55 | 5 to 7 | 5 | No interview |   |
| 56 | 5 to 7 | 5 | No interview |   |
| 57 | 8 to 9 | 8 | No interview |   |
| 58 | 0 to 4 | 0 | No interview |   |
| 59 | 0 to 4 | 0 | No interview |   |

… (561 more rows in the original file)

**Sheet: Columns**

| Column | What it means |
|---|---|
| person | A number from 1 to 620, given at random for this homework. It is not a chart number and cannot be traced to anyone. |
| band | The band on the PMC-10 form that the person's total fell in: 0 to 4, 5 to 7, 8 to 9, 10 to 12, or 13 to 30. |
| band\_from | The lowest total in that band: 0, 5, 8, 10 or 13. Use this column to pick out everyone at or above a cut score, or below it. |
| interview\_result | Depressed = the interview found a current major depressive episode. Not depressed = it did not. No interview = the person was not interviewed. |
| stands\_for | For people who were interviewed: how many of the people who filled in the form this person stands for. 8 for totals 0 to 4, 4 for totals 5 to 9, 1.2 for totals of 10 or more. Empty if there was no interview. |

## Homework4\_Handout.docx

[Open the file](output/Homework4_Handout.docx) · Word document, 40 KB

Every example here uses a made-up “worry form”. The form is judged against an interview, which says who has an anxiety disorder (“anxious”). In Class 7 we met two figures. **Sensitivity** is the share of people who have the problem that the form picks up. **Specificity** is the share of people who do not have it that the form leaves alone.

#### 1. When only some people were interviewed

Suppose 400 people fill in the worry form and the cut score is 6. The clinic interviews half of the high scorers but only one in ten of the low scorers. If you just count the people interviewed, low scorers are almost left out, and so are the anxious people among them. To put this right, let each interviewed person stand for **people who filled in the form ÷ people interviewed** in their score group.

[TABLE]

Sensitivity = 60 ÷ 80 = .750, or **75%**. Specificity = 280 ÷ 320 = .875, or **88%**. Counting only the people interviewed gives 30 ÷ 32 = 94% for sensitivity. That is too high, because most of the anxious people the form missed were never interviewed. It also makes specificity too low (28 ÷ 48 = 58%).

#### 2. What a result means in a new place

Sensitivity starts from people whose condition we know. A patient asks the opposite: “I scored high. Do I have it?” That depends on the **base rate**, the share of people in that place who have the problem. Take the base rate from a source that checks everyone, or a fair sample, with a sound standard. Records show only the cases somebody has already noticed and written down.

Suppose a college health center sees 2,000 students a year and 10 in 100 are anxious. That is 200 anxious and 1,800 not.

• Anxious, at or above the cut: .750 × 200 = **150**. Anxious but below it (missed): 200 − 150 = **50**.

• Not anxious, at or above the cut: (1 − .875) × 1,800 = **225**. Not anxious, below it: 1,800 − 225 = **1,575**.

• At or above the cut altogether: 150 + 225 = **375**. These are the people who need an interview.

• **Positive predictive value** (of those at or above the cut, the share who are anxious): 150 ÷ 375 = **40%**.

• **Negative predictive value** (of those below, the share who are not): 1,575 ÷ (1,575 + 50) = **97%**.

If 30 in 100 were anxious, the same sums would give 450 anxious and 175 not anxious at or above the cut, and a positive predictive value of 450 ÷ 625 = 72%. The form is the same. The place is different. When we carry sensitivity and specificity to a new place, we are assuming that the form works the same way there.

#### 3. Choosing a cut score

A lower cut score misses fewer people but sends more to interview. A higher one does the reverse. Moving the worry form’s cut from 6 to 9 changes the picture at the health center like this:

| **Cut score** | **Sensitivity** | **Specificity** | **Anxious, found** | **Anxious, missed** | **Interviews needed** |
|---------------|-----------------|-----------------|--------------------|---------------------|-----------------------|
| **6**         | 75%             | 88%             | 150                | 50                  | 375                   |
| **9**         | 50%             | 95%             | 100                | 100                 | 190                   |

No cut score is right in itself. Turn each limit you have been given into a number and check every cut score against it. The share missed is 1 − sensitivity. Sometimes no cut score meets every limit. Then say which limit you would break, who is affected, and what would make that bearable: more money, a waiting order, a second check. Also ask how good the evidence is. Did the interviewer know the score beforehand? How many people do the numbers rest on?

#### 4. Is a change in score real?

One score has error in it. A change has error from two scores, so its band is wider. The **standard error of the difference** is the standard error of measurement (SEM) × √2. A change is bigger than error, at the 95% level, if it is more than **1.96 × the standard error of the difference**.

**Which reliability?** Coefficient alpha comes from one sitting. It cannot see how scores drift from one day to another. A retest correlation comes from the same people on two days, so it can. For a change between two days, use the retest figure, found over a stretch when nothing was done to change the scores.

**Example.** The worry form has a standard deviation of 6, alpha .90 and a retest correlation of .80. Mr. J went from 20 to 11, a drop of 9. SEM = 6 × √(1 − .80) = 2.68. Standard error of the difference = 2.68 × 1.414 = 3.79. Then 1.96 × 3.79 = 7.4. His drop of 9 is bigger, so it is more than error. A drop of 6 would not be. That would not prove nothing had changed, only that the form could not show it.

**Take care.** A real drop does not say what caused it. People picked because they scored high tend to score a little lower next time anyway. A total can fall while one answer gets worse, so read the answers too. And a screening cut score says who needs an interview. It does not say who is well.

#### 5. Telling a person about a result

Say what the form is and is not. Give the number as people out of 100, and give both sides of it. Say what happens next. Leave out every technical term. Stop and let the person ask. For example:

> “This form is a first check. It can’t tell us whether you have an anxiety problem. Out of every 100 students here who score like you, about 40 turn out to have one and about 60 don’t. To find out, we’d like you to sit down and talk with one of our counselors. What would you like to ask me?”

## Homework4\_Key.docx

[Open the file](output/Homework4_Key.docx) · Word document, 47 KB

**PSY 315 Psychological Testing and Measurement, Summer 2026**

Homework 4: answer key, both sections

Instructor copy. Please do not post it or leave it on the copier. Both sections grade from this key. It holds everything needed to grade. No other clinic file is needed.

#### Answers at a glance

[TABLE]

PPV is positive predictive value and NPV is negative predictive value. The last six columns are for Summit Avenue: 1,000 adults a year, 80 of them depressed. The staff limit is no more than 20 of the 80 missed. The contract limit is 168 interviews a year. **A cut of 8 meets the first and breaks the second. Cuts of 10 and 13 meet the second and break the first. No cut score meets both.** Mr. D scored 11. Ms. K’s drop of 7 is inside error (7.6), and her answer to item 10 went up.

#### Rules for grading

• **A mistake costs points once.** If a wrong number is carried correctly into later questions, give full points there. The tables at the end show what the common mistakes lead to.

• **No working, half marks at most** (syllabus). This applies to questions 1, 2, 4, 7, 8 and the sums in 10. For question 3 the filled-in table is enough.

• **Rounding.** Accept the ranges shown. They cover students who carried three figures. If someone rounded early and lands outside a range, take off 1 point once for the whole homework.

• **Length.** Do not take points off for length unless an answer is more than about half as long again as asked.

• **Late work** loses 10 points a day and is not taken after Class 10 (syllabus).

| **What the student must be able to do**                         | **Questions** | **Points** |
|-----------------------------------------------------------------|---------------|------------|
| Warm-up: score a form, put a band round a score                 | 1, 2          | 10         |
| 1\. Sensitivity and specificity from the Bessemer Avenue data   | 3, 4, 5       | 27         |
| 2\. What a positive and a negative result mean at Summit Avenue | 6, 7, 8       | 21         |
| 3\. Recommend a cut score and defend it                         | 9             | 15         |
| 4\. Ms. K: is the change real, and what next                    | 10, 11        | 17         |
| 5\. Explain a positive result in plain words                    | 12            | 10         |
| **Total**                                                       |               | **100**    |

#### Part 1. Warm-up (10 points)

##### Question 1 (4 points)

Turn round item 4 (1 becomes 2) and item 7 (1 becomes 2). Total = 1 + 1 + 2 + 2 + 1 + 1 + 2 + 0 + 1 + 0 = **11**.

| **Points** | **Given for**                                                          |
|------------|------------------------------------------------------------------------|
| 2          | Items 4 and 7 turned round (1 each). A total of 9 means they were not. |
| 2          | Total correct                                                          |

##### Question 2 (6 points)

SEM = 5.2 × √(1 − .87) = 5.2 × .3606 = **1.87**. Then 1.96 × 1.875 = 3.67. Band = 11 − 3.67 to 11 + 3.67 = **7.3 to 14.7**. Accept 7 to 15.

| **Points** | **Given for**                            |
|------------|------------------------------------------|
| 3          | SEM: 2 for the working, 1 for the answer |
| 3          | Band: 1 for 1.96 × SEM, 1 for each end   |

#### Part 2. The data (27 points)

##### Question 3 (8 points) and question 4 (12 points)

Table 2, filled in:

| **Cut score** | **Depressed, at or above** | **Not depressed, below** | **Sensitivity**          | **Specificity**            |
|---------------|----------------------------|--------------------------|--------------------------|----------------------------|
| **8**         | 76                         | 420                      | 76 ÷ 96 = .792 = **79%** | 420 ÷ 524 = .802 = **80%** |
| **10**        | 60                         | 464                      | 60 ÷ 96 = .625 = **63%** | 464 ÷ 524 = .885 = **89%** |
| **13**        | 42                         | 506                      | 42 ÷ 96 = .438 = **44%** | 506 ÷ 524 = .966 = **97%** |
| **Everyone**  | 96                         | 524                      |                          |                            |

Accept 62% for .625. The formulas for a cut score of 8 are below. For “Everyone”, use \>=0 in the first and \<99 in the second, or leave the band_from condition out.

> =SUMIFS(E:E, C:C, "\>=8", D:D, "Depressed")
>
> =SUMIFS(E:E, C:C, "\<8", D:D, "Not depressed")

This is where the numbers come from, band by band. Each estimate is the number interviewed times what each one stands for.

[TABLE]

| **Points** | **Given for**                                                                     |
|------------|-----------------------------------------------------------------------------------|
| 8          | Question 3: 1 for each of the eight numbers                                       |
| 12         | Question 4: 2 for each of the six figures, 1 for the working and 1 for the answer |

##### Question 5 (7 points)

Model answer: “The clinic interviewed most of the people who scored 10 or more, but only 40 of the 320 who scored 0 to 4 and 45 of the 180 who scored 5 to 9. Counting each interviewed person once leaves out most of the depressed people with low scores, so the form looks as if it misses fewer than it does. Miguel should use my 63%, because it lets each person stand for the right number of people.”

| **Points** | **Given for**                                                         |
|------------|-----------------------------------------------------------------------|
| 3          | Says low scorers were less likely to be interviewed than high scorers |
| 2          | Says this hides depressed people the form missed, so 86% is too high  |
| 2          | Tells Miguel to use the student’s own figure (63%)                    |

#### Part 3. The decision (36 points)

##### Question 6 (4 points)

Use the 250 interviews: 20 ÷ 250 = .08, or 8 in 100. Of 1,000 adults, **80 are depressed and 920 are not**. Model answer: “I will use the 250 interviews. They were done on everyone in a row, with the same interview the form is judged against. The 4 in 100 in the charts counts only people whose depression somebody had already noticed and coded, so it is too low.”

| **Points** | **Given for**                                                                    |
|------------|----------------------------------------------------------------------------------|
| 2          | Chooses the interviews (1), with a sound reason (1)                              |
| 2          | 80 and 920 (1 each). If the student chose 4 in 100, give these 2 for 40 and 960. |

##### Question 7 (9 points)

| **Cut** | **Depressed, at or above** | **Not depressed, at or above**           | **Interviews in a year**            |
|---------|----------------------------|------------------------------------------|-------------------------------------|
| **8**   | .7917 × 80 = **63**        | (1 − .8015) × 920 = **183** (181 to 184) | 63.3 + 182.6 = **246** (244 to 247) |
| **10**  | .6250 × 80 = **50**        | (1 − .8855) × 920 = **105** (104 to 107) | 50.0 + 105.3 = **155** (154 to 157) |
| **13**  | .4375 × 80 = **35**        | (1 − .9656) × 920 = **32** (31 to 33)    | 35.0 + 31.6 = **67** (66 to 68)     |

| **Points** | **Given for**                                            |
|------------|----------------------------------------------------------|
| 9          | 1 for each number. The ranges in brackets are all right. |

##### Question 8 (8 points)

Grade against the row for the cut score the student chose.

| **Cut** | **a. Missed**      | **b. Below, not depressed** | **c. Positive predictive value** | **d. Negative predictive value** |
|---------|--------------------|-----------------------------|----------------------------------|----------------------------------|
| **8**   | 80 − 63.3 = **17** | 920 − 182.6 = **737**       | 63.3 ÷ 245.9 = **26%**           | 737.4 ÷ (737.4 + 16.7) = **98%** |
| **10**  | 80 − 50 = **30**   | 920 − 105.3 = **815**       | 50.0 ÷ 155.3 = **32%**           | 814.7 ÷ (814.7 + 30.0) = **96%** |
| **13**  | 80 − 35 = **45**   | 920 − 31.6 = **888**        | 35.0 ÷ 66.6 = **53%**            | 888.4 ÷ (888.4 + 45.0) = **95%** |

| **Points** | **Given for**                                                                                            |
|------------|----------------------------------------------------------------------------------------------------------|
| 8          | 2 for each, 1 for the working and 1 for the answer. Accept b within 2 people and c and d within 1 point. |

##### Question 9 (15 points)

Both 8 and 10 can be defended for full points. What matters is that the student sees that each breaks one of Miguel’s limits and deals with it honestly. A letter that says its cut score meets both limits has missed the point.

| **Points** | **Given for**                                                                                                                                                                         |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1          | Names one cut score clearly                                                                                                                                                           |
| 3          | Shows how it does on the staff limit with own numbers. Cut 8: misses 17 of 80, about 21%, inside one in four. Cut 10: misses 30 of 80, about 38%. Cut 13: misses 45 of 80, about 56%. |
| 3          | Shows how it does on the contract with own numbers. Cut 8: 246 against 168, or 20 to 21 a month against 14. Cut 10: 155, about 13 a month. Cut 13: 67, about 6 a month.               |
| 3          | Says plainly that the cut breaks a limit, and which one (1), and gives Miguel something workable to do about it (2). See below.                                                       |
| 3          | Names a real weakness in the evidence (1) and says what it means for the advice (2)                                                                                                   |
| 2          | Reads as a letter to a busy manager: plain, ordered, about half a page                                                                                                                |

**Workable answers to the broken limit.** For 8: interview the highest scores first; ask in October for about seven more interviews a month (21 × 12 = 252, against 246 needed). For 10: tell the medical staff that three in eight will be missed and get their agreement; ask in October for the money to move to 8. With no waiting order, 8 is not clearly better than 10. The 168 interviews would be taken as people came, and would find about 43 depressed people (168 × .258), fewer than the 50 found at 10. Give full points to a student who argues this for 10.

**A cut of 13** can earn at most 11. It misses more than half of the depressed patients and leaves about 100 paid interviews unused, and nothing Miguel has told us justifies that. Take the 4 points off under “broken limit” (3) and “names a cut score” (1).

**Weaknesses to accept.** Any one of these, or another that is true:

• The interviewers had seen the form before they interviewed, so the interview was not independent of the score. The form may look better than it is, and the true number missed may be higher.

• The share missed rests on few people. Only eight depressed people who scored below 10 were interviewed, and the one who scored 0 to 4 stands for eight.

• Bessemer Avenue may not be like Summit Avenue. We are assuming that the form works the same way there.

• Some people who were invited were never interviewed, and they may differ from those who were.

**Model letter (cut score 8)**

> Dear Miguel,
>
> I recommend a cut score of 8. The 86% on the fact sheet is too high, because few low scorers were interviewed and the figure does not allow for that. I estimate that a cut of 10 finds 63% of depressed patients. At Summit Avenue, where about 80 adults a year are depressed, it would miss 30 of them. That is more than your staff’s limit of one in four. A cut of 13 would miss 45. A cut of 8 would miss 17, about one in five.
>
> The price is interviews. A cut of 8 sends about 246 people a year, or 20 to 21 a month, and you can pay for 14. So please do two things. Interview the highest scores first. About 13 people a month will score 10 or more, so they fit the contract, and the wait falls on those who score 8 or 9. Then ask in October for seven more interviews a month. By then about 20 people will be waiting.
>
> One caution. The interviewers at Bessemer Avenue had seen the form before they interviewed, so it may miss more people than I have estimated. That is one more reason not to go higher than 8. Please also tell staff that a low score is not an all-clear: about 2 in 100 of those people will be depressed.

**Outline for a full-point letter for 10.** It fits the contract: 155 interviews against 168. It misses 30 of 80, which breaks the staff’s limit, so Miguel must tell them before 1 July and not rely on the 86%. He should ask in October for the money to go to 8. Same caution about the evidence.

#### Part 4. The case (27 points)

##### Question 10 (9 points)

Drop = 16 − 9 = 7. Retest reliability is .72.

> SEM = 5.2 × √(1 − .72) = 5.2 × .5292 = **2.75**
>
> Standard error of the difference = 2.752 × 1.414 = **3.89**
>
> Change needed = 1.96 × 3.891 = **7.6**. The drop of 7 is smaller. Accept 7.5 to 7.7.

Model answer: “The drop of 7 is less than 7.6, so it could be error of measurement and we cannot say it is real. I used the retest figure, .72, because her two forms were filled in on different days, and alpha only looks at one sitting. She may well be better, but these two totals do not prove it.”

| **Points** | **Given for**                                                                                                                       |
|------------|-------------------------------------------------------------------------------------------------------------------------------------|
| 3          | The three sums, 1 each, with working                                                                                                |
| 3          | Uses .72 (1) and says why: two different days, and alpha comes from one sitting (2)                                                 |
| 3          | Compares 7 with the size needed (1) and says the drop is not shown to be real (2). “Nothing has changed” is too strong: take off 1. |

**If the student used alpha:** SEM 1.87, standard error of the difference 2.65, change needed 5.2, so the drop looks real. Take off the 3 points for the reliability figure. The rest follows, so the most they can earn is 6 of 9.

##### Question 11 (8 points)

At the first visit Ms. K marked item 10 (better off dead, or thought of hurting myself) 0. At week 8 she marked it 1. The total hid this, and the counselor’s note does not mention it.

Model answer: “Before she leaves today, the counselor or another licensed clinician should talk with Ms. K about her answer to item 10, which went from 0 to 1, ask directly about thoughts of suicide, and make a safety plan if she needs one. Counseling should not be finished on the strength of this score, because the drop could be error and being below a screening cut score does not mean she is well. The counselor should carry on, interview her again for depression, and repeat the form within a few weeks, not at the next annual visit.”

| **Points** | **Given for**                                                                                                                                                       |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4          | Sees that item 10 has gone up (2) and says that a trained person talks with her about it the same day (2). “Soon” or “at the next session” earns 1 of these last 2. |
| 2          | Does not end counseling on this score, with a reason: the change is not shown to be real, or the cut score is for screening, not for recovery                       |
| 2          | A follow-up by a named kind of person, in weeks and not a year                                                                                                      |

The counselor’s note says 9 is “below the cut score”. That is so for a cut of 10, but not for a cut of 8. Either way it does not change the answer.

An answer that misses item 10 can earn at most 4. A student who noticed only that item 6 stayed at 2 earns nothing extra for it. If students ask about clinic policy: it is not in the homework, and they do not need it.

##### Question 12 (10 points)

Model answer, for a cut score of 8: “No, not by itself. This form is a quick first check. It can’t tell us whether you have depression. Your answers were high enough that we’d like to take a closer look. Out of every 100 people here who score in this range, about 26 turn out to have depression, and about 74 don’t. So most likely you don’t, but it’s worth finding out. The next step is a talk of about 50 minutes with a trained interviewer. You may have to wait for a place. If things get harder while you wait, please call us. What would you like to ask me?”

For a cut of 10, the numbers are 32 and 68. For 13 they are 53 and 47, so “most likely you don’t” would be wrong.

| **Points** | **Given for**                                                                                                                                                               |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2          | Says the form does not show that she has depression                                                                                                                         |
| 3          | Gives the number from 8c as people out of 100 (2) and gets its meaning the right way round (1). “The form is right 26% of the time” or “you have a 79% chance” loses all 3. |
| 2          | Says what happens next: an interview that will find out whether she has depression                                                                                          |
| 2          | Plain words. Take off 1 for each technical term left unexplained, such as “positive predictive value”, “sensitivity”, “base rate” or “screened positive”.                   |
| 1          | Is kind and invites a question. Does not frighten her or wave it away.                                                                                                      |

#### If a mistake is carried forward

Use these to check later answers. Students earn full points on questions 7, 8, 9 and 12 for numbers that follow correctly. Every figure was rounded once, at the end, so a row may look 1 out when added up. Accept 1 or 2 either way.

**A. Used 4 in 100 from the charts (40 depressed, 960 not)**

| **Cut** | **Depressed, at or above** | **Not depressed, at or above** | **Interviews a year** | **Missed** | **Below, not depressed** | **PPV** | **NPV** |
|---------|----------------------------|--------------------------------|-----------------------|------------|--------------------------|---------|---------|
| **8**   | 32                         | 191                            | 222                   | 8          | 769                      | 14%     | 99%     |
| **10**  | 25                         | 110                            | 135                   | 15         | 850                      | 19%     | 98%     |
| **13**  | 18                         | 33                             | 50                    | 23         | 927                      | 35%     | 98%     |

Costs 2 points in question 6. The pattern is the same: only 8 meets the staff limit, and it still breaks the contract.

**B. Used the share depressed at Bessemer Avenue (96 ÷ 620 = .155, so 155 depressed, 845 not)**

| **Cut** | **Depressed, at or above** | **Not depressed, at or above** | **Interviews a year** | **Missed** | **Below, not depressed** | **PPV** | **NPV** |
|---------|----------------------------|--------------------------------|-----------------------|------------|--------------------------|---------|---------|
| **8**   | 123                        | 168                            | 290                   | 32         | 677                      | 42%     | 95%     |
| **10**  | 97                         | 97                             | 194                   | 58         | 748                      | 50%     | 93%     |
| **13**  | 68                         | 29                             | 97                    | 87         | 816                      | 70%     | 90%     |

Costs 2 points in question 6 for using neither of Miguel’s figures. Give the other 2 for 155 and 845. Here 10 breaks both limits.

**C. Counted each interviewed person once and ignored stands_for (80 depressed, 920 not)**

| **Cut** | **Depressed, at or above** | **Not depressed, at or above** | **Interviews a year** | **Missed** | **Below, not depressed** | **PPV** | **NPV** |
|---------|----------------------------|--------------------------------|-----------------------|------------|--------------------------|---------|---------|
| **8**   | 74                         | 442                            | 516                   | 6          | 478                      | 14%     | 99%     |
| **10**  | 69                         | 362                            | 431                   | 11         | 558                      | 16%     | 98%     |
| **13**  | 48                         | 109                            | 157                   | 32         | 811                      | 31%     | 96%     |

Table 2 would then read 54, 50, 35 and 58 depressed, and 66, 77, 112 and 127 not depressed. Sensitivity would be 93%, 86% and 60%, and specificity 52%, 61% and 88%. Give 2 of 8 for question 3 and full points for question 4 if the method is right. Question 5 is graded as it stands.

#### Time count

Rates are from the homework standard. The limit is 210 minutes.

| **What the student does**                                                       | **Count**                           | **Minutes** |
|---------------------------------------------------------------------------------|-------------------------------------|-------------|
| Read the homework                                                               | 4 sides × 3                         | 12          |
| Read and use the handout                                                        | 2 sides × 8                         | 16          |
| Open the data file and find the way round it                                    | once                                | 5           |
| 1\. Mr. D’s total                                                               | 1 calculation × 3                   | 3           |
| 2\. SEM, 1.96 × SEM, the band                                                   | 3 calculations × 3                  | 9           |
| 3\. Eight sums from the data file                                               | 8 look-ups × 2                      | 16          |
| 4\. Three sensitivities, three specificities                                    | 6 calculations × 3                  | 18          |
| 5\. Why 86% is different                                                        | 1 short answer                      | 6           |
| 6\. Which figure, then how many are depressed and not                           | 1 short answer + 2 calculations × 3 | 12          |
| 7\. Table 3                                                                     | 9 calculations × 3                  | 27          |
| 8\. Four numbers for one cut score                                              | 4 calculations × 3                  | 12          |
| 9\. Letter to Miguel                                                            | half a page                         | 30          |
| 10\. Drop, SEM, standard error of the difference, size needed; then the verdict | 4 calculations × 3 + 1 short answer | 18          |
| 11\. Compare the two forms; then what happens next                              | 1 look-up × 2 + 1 short answer      | 8           |
| 12\. What to say to Mrs. L                                                      | 1 paragraph                         | 15          |
| **Total**                                                                       |                                     | **207**     |

#### Notes for the instructors

• **Where the weights come from.** They are people scored ÷ people interviewed, so they allow both for the random draw and for those who were drawn but not interviewed (48 of 233). This assumes that people who were not interviewed are like those in the same score group who were.

• **How sure are the figures?** Resampling the 620 records 3,000 times gives a 95% range of about 64% to 96% for sensitivity at 8, 48% to 82% at 10, and 32% to 59% at 13. Specificity is steadier: 76% to 85%, 87% to 91%, and 95% to 98%. Students are not asked for this.

• **A check on question 10.** In the retest sample the changes had a standard deviation of 3.76, and 1.96 × 3.76 = 7.4. That leads to the same answer. Six of the 84 moved by 7 points or more with nothing done.

• **Regression to the mean** comes in Class 10. Students are not expected to name it. If someone says that a high first score tends to fall a little by itself, that is right.

• **The data file** has no totals, dates, ages or chart numbers, by design. Every question can be answered from the five columns it has.

## Reply.docx

[Open the file](output/Reply.docx) · Word document, 39 KB

**To:** Dr. Brenda Peterson **From:** Joshua Yoshida **Re:** Homework 4, PSY 315, Summer 2026

Brenda, the packet is ready for you to read. **Please talk to Miguel before it goes out on 8 June.** The students will find that the 86% on his fact sheet is wrong, and he is leaning on it. He should hear that from us first.

#### What Miguel needs to know

• **At a cut of 10 the form finds about 63% of depressed patients, not 86%.** The fact sheet counted the 185 people interviewed as they stood, but few low scorers were interviewed. Allowing for that, specificity is 89%, not 61%. Raul and Marvin should check this on their own copy and correct the sheet.

• **No cut score meets both of his limits** (miss no more than one in four; 14 interviews a month):

| **Cut score** | **Missed, of 80 depressed** | **Interviews a month** | **Of 100 sent to interview, depressed** |
|---------------|-----------------------------|------------------------|-----------------------------------------|
| **8**         | 17 (21%)                    | 20 to 21               | 26                                      |
| **10**        | 30 (38%)                    | 13                     | 32                                      |
| **13**        | 45 (56%)                    | 6                      | 53                                      |

• **I would choose 8,** interview the highest scores first, and ask in October for seven more interviews a month. This is not certain. Few low scorers were interviewed, so the share found at 8 could be anywhere from about 64% to 96%. The key accepts 8 or 10 if well argued.

• **I used 8 in 100 depressed at Summit Avenue,** from Raul’s 250 interviews. The 4 in 100 in the charts counts only cases already noticed.

• **Item 10 needs its own rule, whatever the cut score.** At Bessemer Avenue, 16 of the 500 people who scored below 10 marked some thought of being better off dead or of hurting themselves. Under his plan, such people would get nothing until the next annual visit. Policy BH-07 may cover this. I have not seen it.

• **The interviewers read the form before they interviewed** (protocol, section 5). That probably flatters it.

#### What I changed from last year, and why

• **Warm-up.** Students no longer fill in the PMC-10 about themselves and hand it in. That gave us their health information, including item 10, for a grade. They now score a made-up form.

• **Data.** Last year’s key made the same mistake as the fact sheet. Its 86% should have been 55%, and its 69% should have been 92%. Students now let each interviewed person stand for the right number of patients, and the handout shows how. The data file supplies those weights.

• **Decision.** It is now Miguel’s choice among three cut scores, with his limits, in a letter to him.

• **Case.** Ms. K replaces Mr. T. We now use the retest figure (.72), not alpha (.87), because her forms were eight weeks apart. Her drop of 7 is then inside error (7.6); with alpha it would have looked real. Her item 10 answer went from 0 to 1, and the counselor’s note misses it.

• **Handout.** It is new. Predictive values, change scores and cut scores come in Classes 9 to 11, after or on the due date.

• **Standard.** 100 points, parts of 10, 27, 36 and 27, four sides, and 207 minutes against the 210 allowed. To stay inside that, students work out predictive values only for the cut score they recommend. The key has all three.

#### Before it goes out

• **Privacy.** Marisol cleared the extract for PSY 315 (PR-2026-019). The student file keeps only the score band, the interview result and the weight, in random order under new numbers. Post only that file. Emeka needs the key, not the extract.

• **Letters to Miguel.** He wants to read them before 26 June. I suggest copies with names removed, and only from students who agree.
