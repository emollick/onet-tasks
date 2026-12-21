# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NATR2240\_HW4\_handout.docx

[Open the file](output/NATR2240_HW4_handout.docx) · Word document, 288 KB

In March all three sections cruised the Kinnard Bluff Teaching Forest with a 10-factor prism. Here you take one stand from the crews’ tally to a thinning recommendation. Each section has its own stand, and it is one that nobody in your section cruised. The questions are the same for everyone; the numbers are not.

#### At a glance

| **Item**            | **Details**                                                                                                                                                                                                                                                           |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Out**             | Monday, April 27, 2026                                                                                                                                                                                                                                                |
| **Due**             | Friday, May 8, 2026, 11:59 p.m. Late work loses 10 percent a day for up to three days. After that it is not accepted.                                                                                                                                                 |
| **Hand in**         | In D2L, under Homework 4: (1) your Excel workbook with the calculations showing, and (2) one Word or PDF file with the answer sheet, your marked Figure 1, and your written answers. If you work by hand, upload a clear scan of every page in place of the workbook. |
| **Points**          | 100: question 1, 20; question 2, 20; question 3, 20; question 4, 15; question 5, 25                                                                                                                                                                                   |
| **Time**            | About 6 hours: question 1, 1¼; question 2, ¾; question 3, 1¼; question 4, ¾; question 5, 2                                                                                                                                                                            |
| **Course outcomes** | 3 (stand attributes per acre), 4 (reliability and sample size), 5 (site quality), 7 (stand condition and recommendation)                                                                                                                                              |
| **Your own work**   | You may talk over methods with classmates. The numbers, the figure and the writing must be your own.                                                                                                                                                                  |

#### Your stand

| **Section** | **Stand** | **Acres** | **Data file**                | **From the forest manager’s notes**                                                                                                                                                                                                                        |
|-------------|-----------|-----------|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01          | 6         | 18.7      | NATR2240_HW4_Sec01_data.xlsx | White and bur oak with red oak. Seeded in on abandoned field in the mid 1950s. Firm ground, moderate slopes. A cattail draw lies outside the northwest corner. Never thinned. On the gravel part of the forest road.                                       |
| 02          | 9         | 20.8      | NATR2240_HW4_Sec02_data.xlsx | Pin oak and red oak with some white oak. Came in after a fire about 1960. Thick. A rock outcrop of an acre or so is in the stand. Never thinned. On the dirt part of the forest road.                                                                      |
| 03          | 3         | 22.4      | NATR2240_HW4_Sec03_data.xlsx | Northern red oak with white oak, some basswood on the lower slope. Natural origin about 1950. Steep to the east. An old landing in the middle is part of the stand. Never thinned. No road in the stand; wood goes out through Stand 8 to the gravel road. |

What anyone planning a cut at Kinnard Bluff has to work with:

- The forest road is gravel as far as Stand 6 and dirt after that. Trucks need dry or frozen ground on the dirt part.

- The loggers who bid on our small sales are easiest to get from late May through July.

- Winter work means plowing in from the east gate, about \$900 a storm. It has been done.

- Stand 3 only: a snag survey line runs through the stand, so ask the forest manager before marking any tree with a blue tag. Sugarbush lines on the lower third of Stand 8 may not be cut.

#### How the crews took the data

The first sheet of your data file defines every column and code. These points matter most:

- Points are on a grid. The crew tallied trees 5.0 inches DBH and larger, live and dead.

- A few points were near a stand line. There the crew swept only the half circle facing into the stand. Those points have H under Sweep; full sweeps have F.

- A point where the crew swept and nothing came in has a row in Points and no rows in Trees. A point where no sweep was made says “not taken.”

- Trees marked I under Call were in by the prism. Take them as in, with no slope correction.

- Trees marked ? were too close to call. The crew ran a tape from the pin to the **near face** of the stem at breast height, with the tape lying **along the slope**, and read the slope along the tape. Nobody has decided these trees. You will.

#### Formulas and tables

- Basal area of one tree, sq ft = 0.005454 × DBH², with DBH in inches.

- Limiting distance for a 10-factor prism, ft = 2.75 × DBH in inches. It is a horizontal distance from the pin to the **center** of the tree.

- Horizontal distance = slope distance ÷ √(1 + (percent slope ÷ 100)²).

- In a full sweep each tree counted in stands for 10 sq ft of basal area per acre, and for 10 ÷ (its own basal area) trees per acre.

- Average stand diameter is the quadratic mean diameter: the DBH of the tree of average basal area.

- Standard error = SD ÷ √n. Interval = mean ± t × standard error, with n − 1 degrees of freedom. CV = 100 × SD ÷ mean.

- Points needed = (t × CV ÷ E)², where E is the allowable error in percent of the mean.

- Percent stocking = 100 × stand basal area ÷ A-line basal area at the same average diameter.

The stocking, site index and t tables are at the end of this handout, and in full in your data file. Interpolate between rows and columns when your value falls between them.

#### Questions

Use live trees only. Show your work and put units on everything. Carry at least one extra digit as you go, and report to one decimal unless the question says otherwise.

##### 1. Basal area (20 points)

1.  Settle each questionable tree. In a table, show its DBH, horizontal distance to the center, limiting distance, and your call, in or out. (10 points)

2.  Find the basal area per acre at each point, in a table, and the average for the stand. Say how you handled any point that was a half sweep, had no trees, or was not taken. (10 points)

##### 2. How good is the cruise? (20 points)

1.  Find the standard deviation among points and the standard error of the mean basal area. (6 points)

2.  Find the 95 percent confidence interval for basal area per acre. Give the half-width and both ends. (6 points)

3.  How many points in all would you need to be within 15 percent of the mean, at 95 percent confidence? Use the t you used in part b. Give a whole number. (5 points)

4.  In two or three sentences: what does your interval tell a forest manager, and did this cruise come within 15 percent? (3 points)

##### 3. Trees per acre and average diameter (20 points)

1.  Find the trees per acre for the stand. (8 points)

2.  Find the average stand diameter. (6 points)

3.  Give the species make-up as a percent of basal area, in a table. (6 points)

##### 4. Site index (15 points)

1.  Choose the cored trees that can be used to find site index for northern red oak. List every core in your stand, say whether you used it, and give the reason. (6 points)

2.  Find the total age and the site index of each tree you used, and the average site index. (7 points)

3.  Say in one sentence what that site index means. (2 points)

##### 5. Stocking and thinning (25 points)

1.  Mark your stand on Figure 1. Use the stocking table to find the A-line basal area at your average diameter, and give the percent stocking. (6 points)

2.  Find the B-line basal area at your average diameter. How much basal area per acre would have to come out to bring the stand down to the B-line? (4 points)

3.  In a table, give the basal area per acre in each crown class: dominant, codominant, intermediate, suppressed. (3 points)

4.  Write a thinning prescription of about 250 to 400 words, backed by your own numbers. (12 points) Cover **how much**: the basal area to leave, no lower than the B-line, and the basal area to take. Cover **which trees**: crown classes, species and condition, and whether the weaker crown classes alone give you enough. Cover **when**: the season, weighing forest health against access, cost and loggers. Last, say how far your confidence interval lets you trust the numbers.

#### Answer sheet

Copy this table to the first page of the file you hand in and fill it in. Your work must still be shown.

| **Part** | **Quantity**                             | **Your answer** | **Unit**       |
|----------|------------------------------------------|-----------------|----------------|
| All      | Section and stand                        |                 |                |
| 1b       | Live trees counted in                    |                 | trees          |
| 1b       | Average basal area                       |                 | sq ft/ac       |
| 2a       | Standard deviation                       |                 | sq ft/ac       |
| 2a       | Standard error                           |                 | sq ft/ac       |
| 2b       | Half-width of the 95 percent interval    |                 | sq ft/ac       |
| 2b       | Interval, low end to high end            |                 | sq ft/ac       |
| 2c       | Points needed for 15 percent             |                 | points         |
| 3a       | Trees per acre                           |                 | trees/ac       |
| 3b       | Average stand diameter                   |                 | in             |
| 4b       | Site index, northern red oak             |                 | ft at 50 years |
| 5a       | Percent stocking                         |                 | percent        |
| 5b       | B-line basal area                        |                 | sq ft/ac       |
| 5b       | Basal area to remove to reach the B-line |                 | sq ft/ac       |
| 5d       | Basal area you recommend leaving         |                 | sq ft/ac       |

#### Figure and tables

(picture: Line chart. Horizontal axis: trees per acre, 0 to 400. Vertical axis: basal area, 0 to 165 square feet per acre. A solid A-line falls from 136 square feet at 62 trees per acre to 99 square feet at 372 trees per acre. A dashed B-line falls from 77 square feet at 35 trees per acre to 59 square feet at 220 trees per acre. Thin straight lines from the origin mark average stand diameters from 7 to 20 inches. The values are in the stocking table.). The solid line is the A-line, 100 percent stocking. The dashed line is the B-line.")

Figure 1. Stocking chart for upland oak-hickory, after Gingrich (1967). The solid line is the A-line, 100 percent stocking. The dashed line is the B-line.

##### Stocking table, upland oak-hickory, after Gingrich (1967)

| **Average stand diameter, in** | **A-line basal area, sq ft/ac** | **A-line trees per acre** | **B-line basal area, sq ft/ac** | **B-line trees per acre** |
|--------------------------------|---------------------------------|---------------------------|---------------------------------|---------------------------|
| 7                              | 99.3                            | 371.6                     | 58.7                            | 219.8                     |
| 8                              | 104.6                           | 299.7                     | 61.7                            | 176.8                     |
| 9                              | 109.2                           | 247.2                     | 64.2                            | 145.3                     |
| 10                             | 113.2                           | 207.6                     | 66.3                            | 121.6                     |
| 11                             | 116.7                           | 176.9                     | 68.1                            | 103.2                     |
| 12                             | 119.9                           | 152.6                     | 69.7                            | 88.7                      |
| 13                             | 122.7                           | 133.1                     | 71.0                            | 77.0                      |
| 14                             | 125.2                           | 117.1                     | 72.2                            | 67.5                      |
| 15                             | 127.4                           | 103.9                     | 73.3                            | 59.7                      |

##### Northern red oak: total height in feet, by total age and site index (SI)

Lake States, base age 50, after Carmean and others (1989). Total age is the ring count at breast height plus 4 years.

| **Total age, yr** | **SI 45** | **SI 50** | **SI 55** | **SI 60** | **SI 65** | **SI 70** | **SI 75** | **SI 80** |
|-------------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| 50                | 45.1      | 50.3      | 55.4      | 60.4      | 65.2      | 70.0      | 74.7      | 79.3      |
| 55                | 48.4      | 53.7      | 58.9      | 63.9      | 68.9      | 73.7      | 78.4      | 83.1      |
| 60                | 51.4      | 56.8      | 62.0      | 67.1      | 72.1      | 77.0      | 81.7      | 86.4      |
| 65                | 54.1      | 59.5      | 64.8      | 70.0      | 75.0      | 79.9      | 84.7      | 89.4      |
| 70                | 56.5      | 62.0      | 67.3      | 72.5      | 77.5      | 82.5      | 87.3      | 92.0      |
| 75                | 58.7      | 64.2      | 69.6      | 74.8      | 79.8      | 84.8      | 89.6      | 94.3      |
| 80                | 60.7      | 66.2      | 71.6      | 76.8      | 81.9      | 86.8      | 91.6      | 96.3      |
| 85                | 62.4      | 68.0      | 73.4      | 78.6      | 83.7      | 88.6      | 93.4      | 98.2      |

##### Student’s t, two-tailed, 95 percent

| **Degrees of freedom** | **t** |
|------------------------|-------|
| 8                      | 2.306 |
| 9                      | 2.262 |
| 10                     | 2.228 |
| 11                     | 2.201 |
| 12                     | 2.179 |
| 13                     | 2.160 |
| 14                     | 2.145 |

## NATR2240\_HW4\_KEY.docx

[Open the file](output/NATR2240_HW4_KEY.docx) · Word document, 333 KB

This key covers all three sections. Each section has its own part, complete in itself: **section 01, Stand 6; section 02, Stand 9; section 03, Stand 3.** Every figure comes from NATR2240_HW4_workbook_KEY.xlsx, where you can follow the arithmetic.

#### How to mark

- Go to the student’s section. An answer that is right for another section’s stand is wrong here, and worth a word with Andrea Ross.

- **Accept** means give full marks for any answer in that range. The ranges allow for rounding and for reading the nearest inch on the stocking table.

- If the answer is outside the range, look for it under **Wrong answers and the slip**. The number in brackets is what to take off. A part never goes below zero.

- **Charge a slip once.** If question 1 went wrong, find the row in the table “If question 1 went wrong” that matches the student’s average basal area. Later answers that match that row get full marks.

- If a wrong answer is not listed: right method with an arithmetic slip, take off 1. Right method started but not finished, half the marks. No method shown, zero.

- Right number with no work shown: half the marks for that part.

- Missing units: take off 1 point per question, once.

- A wrong answer close to the right one is marked “look at the work.” The number alone will not tell you.

- Do not mark the answer sheet itself. It is there so you can find the numbers fast.

#### The ideas behind the answers

| **Idea**                   | **What to know when you mark**                                                                                                                                                                                                                                                                                                                          |
|----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Questionable trees**     | Each tree in question has a limiting distance, 2.75 ft for every inch of DBH, measured level from the pin to the center of the tree. The crew taped along the slope to the near face. So two corrections are needed: take the slope out, then add half the DBH (DBH ÷ 24, in feet). The tree is in if the result is no more than the limiting distance. |
| **Half sweep (H)**         | The crew looked at half a circle, so each tree counts twice: 20 sq ft/ac, not 10. This applies to basal area, trees per acre, species and crown class.                                                                                                                                                                                                  |
| **Point with no trees**    | It is a real sample of the stand and its basal area is 0. It stays in the average and in n. The 2025 key left one out. That was a mistake; do not follow it.                                                                                                                                                                                            |
| **Point not taken**        | It lies outside the stand. No sweep was made, so it is not a zero. Leave it out of everything. Only Stand 6 has one.                                                                                                                                                                                                                                    |
| **Average stand diameter** | The quadratic mean diameter, or QMD: the DBH of the tree of average basal area. A prism picks up big trees more readily than small ones, so the simple average of the tally runs too high. The 2025 key used the simple average. That was also a mistake.                                                                                               |
| **Site index**             | How tall red oak would be at age 50. It only works on sound red oaks that have always been in the upper canopy (dominant or codominant). Ring counts are at breast height, so add 4 years.                                                                                                                                                              |
| **A-line and B-line**      | A-line: the stand is full, 100 percent stocked. B-line: the fewest trees that can still use the whole site. A usual thinning takes a stand down toward the B-line and not below it.                                                                                                                                                                     |

#### Points by part

| **Part**  | **Points** | **How they are earned**                                                                                                                                                                                 |
|-----------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1a**    | 10         | Slope taken out 3. Half the DBH added 3. Limiting distance 1. Call follows from the student’s own distances 3 (take off 1 for each call that does not).                                                 |
| **1b**    | 10         | Point basal areas 3 (take off 1 for each point that does not follow from the student’s own calls). Half sweeps doubled 2. Empty and not-taken points handled right 2. Dead trees left out 1. Average 2. |
| **2a**    | 6          | Standard deviation 3. Standard error 3.                                                                                                                                                                 |
| **2b**    | 6          | Right t 2. Half-width 2. Both ends 2.                                                                                                                                                                   |
| **2c**    | 5          | Formula 2. CV 1. t 1. Rounded up to a whole number 1.                                                                                                                                                   |
| **2d**    | 3          | Says what the interval means 1. Compares the half-width with 15 percent 1. Says the cruise did not meet it 1.                                                                                           |
| **3a**    | 8          | Tree factor for each tree 4. Half sweeps doubled 2. Divided by all points swept 2.                                                                                                                      |
| **3b**    | 6          | Average tree basal area 3. Turned into a diameter 3.                                                                                                                                                    |
| **3c**    | 6          | Right method, share of basal area, 2. Species figures 4 (take off 1 for each wrong one, up to 4).                                                                                                       |
| **4a**    | 6          | Take off 2 for each core wrongly used or wrongly left out, and 1 for each core left out without a right reason.                                                                                         |
| **4b**    | 7          | Four years added 3. Site index of each tree 3. Average 1.                                                                                                                                               |
| **4c**    | 2          | Dominant and codominant red oaks on this site would be about that many feet tall 1, at 50 years of age 1.                                                                                               |
| **5a**    | 6          | Point marked on Figure 1 2. A-line 1. Percent stocking 3.                                                                                                                                               |
| **5b**    | 4          | B-line 1. Amount to remove 3.                                                                                                                                                                           |
| **5c**    | 3          | Take off 1 for each wrong class, up to 3.                                                                                                                                                               |
| **5d**    | 12         | See “Marking the prescription,” next.                                                                                                                                                                   |
| **Total** | 100        |                                                                                                                                                                                                         |

#### Marking the prescription (5d, 12 points)

Mark against the student’s own numbers from 5a to 5c. Each line below is worth 1 point. A model answer is at the end of each section.

[TABLE]

**Two cuts.** Some students will say it is too much to take at once and split it. Accept that, and give the first point if the first cut leaves no more than 90 sq ft/ac in Stand 9, or no more than the top of the range in Stands 6 and 3, and the student says a second cut goes on toward the B-line.

(picture: Stocking chart with three stands marked. Stand 6, square: 201 trees and 101 square feet per acre, just under the A-line. Stand 9, triangle: 262 trees and 121 square feet, above the A-line. Stand 3, circle: 174 trees and 111 square feet, just under the A-line. Open marks on the B-line at 65, 65 and 68 square feet.)

Figure 1. Where the three stands fall on the stocking chart. Filled marks are the stands now. Open marks of the same shape are the same stands cut to the B-line at the same average diameter.

#### Section 01: Stand 6

Points swept 11. Half sweep at 6-04. No trees at 6-07. Not taken: 6-09.

##### Section 01, question 1: basal area (20 points)

###### 1a. Questionable trees (10 points)

[TABLE]

Accept distances within 0.1 ft. No test shown at all (every questionable tree in, or every one out): 0 for 1a.

###### 1b. Basal area (10 points)

[TABLE]

[TABLE]

##### Section 01, question 2: how good is the cruise? (20 points)

[TABLE]

**2d, what to look for.** “We are 95 percent confident that the stand’s basal area is between 76.1 and 125.8 sq ft/ac. That is ±25 percent, wider than 15 percent, so this cruise did not meet the standard; it needed 30 points and had 11.” Do not give the first point for “95 percent of the points (or trees) fall in this range.”

##### Section 01: if question 1 went wrong

Match the student’s average basal area, then mark later answers against that row. They earn full marks if they match within the same tolerances. If no row matches, rework the later answers from the student’s own average with the formulas in the handout.

| **Slip**                                         | **Basal area** | **SE** | **Half-width** | **Points needed** | **Trees per acre** | **QMD** | **Percent stocked** | **Remove to B-line** |
|--------------------------------------------------|----------------|--------|----------------|-------------------|--------------------|---------|---------------------|----------------------|
| **Right answers**                                | 100.9          | 11.2   | 24.9           | 30                | 201                | 9.6     | 90.4                | 35.4                 |
| Tape not corrected                               | 102.7          | 11.0   | 24.4           | 28                | 202                | 9.7     | 91.8                | 37.1                 |
| Half DBH not added                               | 103.6          | 11.2   | 25.0           | 29                | 203                | 9.7     | 92.6                | 38.0                 |
| Slope left in                                    | 100.0          | 10.9   | 24.2           | 29                | 200                | 9.6     | 89.7                | 34.6                 |
| Empty point left out                             | 111.0          | 5.3    | 11.9           | 6                 | 221                | 9.6     | 99.5                | 45.5                 |
| Half sweeps not doubled                          | 96.4           | 12.1   | 26.9           | 39                | 190                | 9.6     | 86.2                | 30.8                 |
| Dead trees counted                               | 102.7          | 11.4   | 25.5           | 31                | 203                | 9.6     | 92.0                | 37.2                 |
| All questionable in                              | 104.5          | 11.5   | 25.6           | 30                | 204                | 9.7     | 93.4                | 38.9                 |
| All questionable out                             | 99.1           | 10.8   | 24.1           | 29                | 199                | 9.6     | 88.9                | 33.7                 |
| Empty point left out and half sweeps not doubled | 106.0          | 8.1    | 18.2           | 14                | 209                | 9.6     | 94.8                | 40.5                 |
| Empty point left out and tape not corrected      | 113.0          | 4.2    | 9.6            | 4                 | 222                | 9.7     | 101.0               | 47.4                 |
| Not-taken point as zero                          | 92.5           | 13.2   | 29.1           | 53                | 184                | 9.6     | 82.9                | 27.0                 |

Slips on questionable or dead trees move a species share in 3c by less than 2 percentage points and a crown class in 5c by less than 3 sq ft/ac. Accept those differences if the calls in 1a were wrong.

##### Section 01, question 3: trees per acre and average diameter (20 points)

[TABLE]

**3c. Species, percent of basal area.** Two methods go wrong. Counting tally trees without doubling the half sweeps costs 2 in all (nothing if charged in question 1). Giving the share of trees per acre costs 4 in all.

| **Species**      | **Right** | **Accept**   | **Wrong: half sweeps not doubled** | **Wrong: share of trees per acre** |
|------------------|-----------|--------------|------------------------------------|------------------------------------|
| White oak        | 40.5      | 39.9 to 41.1 | 40.6, look at the work             | 38.5                               |
| Bur oak          | 28.8      | 28.2 to 29.4 | 28.3, look at the work             | 27.6                               |
| Northern red oak | 19.8      | 19.2 to 20.4 | 19.8, look at the work             | 15.9                               |
| Black cherry     | 5.4       | 4.8 to 6.0   | 5.7, look at the work              | 9.5                                |
| Green ash        | 4.5       | 3.9 to 5.1   | 4.7, look at the work              | 8.2                                |
| Bigtooth aspen   | 0.9       | 0.3 to 1.5   | 0.9, look at the work              | 0.3, look at the work              |

##### Section 01, question 4: site index (15 points)

**4a. Which cores.** The last column is the wrong site index you will see if the student used a bad core, or used a good one without adding 4 years.

| **Core** | **Use?**  | **Reason**                                              | **Height, total age** | **Site index** | **Wrong answer and the slip**                                                 |
|----------|-----------|---------------------------------------------------------|-----------------------|----------------|-------------------------------------------------------------------------------|
| 6-C1     | Leave out | White oak, not red oak                                  | 61 ft, 70 yr          | none           | **49.1**: used it. The average becomes **57.0**                               |
| 6-C2     | Use       | Sound dominant or codominant red oak                    | 72 ft, 69 yr          | 60.0           | **62.0**: 4 years not added                                                   |
| 6-C3     | Use       | Sound dominant or codominant red oak                    | 69 ft, 68 yr          | 57.6           | **59.6**: 4 years not added                                                   |
| 6-C4     | Leave out | Bur oak, not red oak                                    | 57 ft, 71 yr          | none           | **45.1**: used it. The average becomes **56.0**                               |
| 6-C5     | Leave out | Hit rot, no pith: the count is short                    | 71 ft, 55 yr          | none           | **67.2**: used it. The average becomes **61.6**                               |
| 6-C6     | Use       | Sound dominant or codominant red oak                    | 74 ft, 70 yr          | 61.5           | **63.5**: 4 years not added                                                   |
| 6-C7     | Leave out | Intermediate crown: has been held back by its neighbors | 47 ft, 67 yr          | none           | **37.6** (off the bottom of the table): used it. The average becomes **54.2** |

[TABLE]

Accept each tree within 1. Accept averaging the heights and ages of the three trees first and reading the table once. Accept a site index rounded to a whole number. Take off 1 for giving only the nearest column of the table if it falls outside the range. **4c:** “Dominant and codominant red oaks here would be about 60 feet tall at 50 years of age.” Do not accept “the trees are 60 years old” or “the trees are 60 feet tall now.”

##### Section 01, question 5: stocking and thinning (25 points)

[TABLE]

**5c. Basal area by crown class, sq ft/ac.** A wrong column costs 1 in all, or nothing if the slip was charged in question 1. A student who gives percents and not sq ft/ac loses 1.

| **Crown class** | **Right** | **Accept**   | **Percent of stand** | **Wrong: half sweeps not doubled** | **Wrong: empty point left out** |
|-----------------|-----------|--------------|----------------------|------------------------------------|---------------------------------|
| Dominant        | 38.2      | 38.0 to 38.4 | 37.8                 | 37.3                               | 42.0                            |
| Codominant      | 42.7      | 42.5 to 42.9 | 42.3                 | 40.9                               | 47.0                            |
| Intermediate    | 16.4      | 16.2 to 16.6 | 16.2                 | 14.5                               | 18.0                            |
| Suppressed      | 3.6       | 3.4 to 3.8   | 3.6                  | 3.6, same as right                 | 4.0                             |

###### 5d. Model prescription (12 points)

Figures to mark against: leave 65 to 80 sq ft/ac; intermediate and suppressed trees together hold 20.0, so 15.4 more must come from codominants to reach the B-line. Trees a student might name from the remarks: 6-06 no. 11, bur oak, hollow at base; 6-12 no. 7, red oak, hollow at base; 6-08 no. 6, white oak, epicormics (sprouts on the trunk).

Stand 6 has 100.9 sq ft/ac and 201 trees per acre, averaging 9.6 inches. It is 90 percent stocked and has never been thinned. Site index for red oak is about 60, a middling site. I recommend thinning from below to about 66 sq ft/ac, just at the B-line. That takes about 35 sq ft/ac, or 35 percent of the stand.

Take the suppressed and intermediate trees first. They hold 20.0 sq ft/ac, so about 15 more has to come from the codominants. Take cherry, ash and aspen first, then oaks with hollow bases or epicormic sprouts and those crowding a better tree. Leave the straight white, bur and red oaks with full crowns, spaced as evenly as they allow.

Cut between November and March on frozen ground. Fresh stumps and wounds from April through July would invite oak wilt into a stand that is nearly 90 percent oak. Loggers are easier to get from late May through July, but that is the worst time for these trees. The gravel road reaches the stand, so the added cost is plowing, about \$900 a storm.

The interval runs from 76.1 to 125.8 sq ft/ac. Even the low end is above the B-line, so there is room to thin. But 11 points give only 25 percent precision, and 15 percent would need 30. Check basal area with a prism while marking, and leave no less than 66.

#### Section 02: Stand 9

Points swept 13. Half sweep at 9-04 and 9-11. No trees at 9-08.

##### Section 02, question 1: basal area (20 points)

###### 1a. Questionable trees (10 points)

[TABLE]

Accept distances within 0.1 ft. No test shown at all (every questionable tree in, or every one out): 0 for 1a.

###### 1b. Basal area (10 points)

[TABLE]

[TABLE]

##### Section 02, question 2: how good is the cruise? (20 points)

[TABLE]

**2d, what to look for.** “We are 95 percent confident that the stand’s basal area is between 97.3 and 144.2 sq ft/ac. That is ±19 percent, wider than 15 percent, so this cruise did not meet the standard; it needed 22 points and had 13.” Do not give the first point for “95 percent of the points (or trees) fall in this range.”

##### Section 02: if question 1 went wrong

Match the student’s average basal area, then mark later answers against that row. They earn full marks if they match within the same tolerances. If no row matches, rework the later answers from the student’s own average with the formulas in the handout.

| **Slip**                                         | **Basal area** | **SE** | **Half-width** | **Points needed** | **Trees per acre** | **QMD** | **Percent stocked** | **Remove to B-line** |
|--------------------------------------------------|----------------|--------|----------------|-------------------|--------------------|---------|---------------------|----------------------|
| **Right answers**                                | 120.8          | 10.8   | 23.5           | 22                | 262                | 9.2     | 109.8               | 56.1                 |
| Tape not corrected                               | 120.0          | 10.9   | 23.8           | 23                | 260                | 9.2     | 109.1               | 55.4                 |
| Half DBH not added                               | 122.3          | 11.0   | 23.9           | 23                | 263                | 9.2     | 111.0               | 57.6                 |
| Slope left in                                    | 118.5          | 10.7   | 23.3           | 23                | 259                | 9.2     | 107.9               | 53.9                 |
| Empty point left out                             | 130.8          | 4.2    | 9.2            | 3                 | 283                | 9.2     | 118.9               | 66.2                 |
| Half sweeps not doubled                          | 110.8          | 12.1   | 26.3           | 33                | 235                | 9.3     | 100.4               | 46.0                 |
| Dead trees counted                               | 123.1          | 10.9   | 23.8           | 22                | 266                | 9.2     | 111.9               | 58.4                 |
| All questionable in                              | 123.1          | 11.1   | 24.1           | 23                | 264                | 9.2     | 111.7               | 58.4                 |
| All questionable out                             | 117.7          | 10.5   | 22.9           | 22                | 258                | 9.1     | 107.2               | 53.2                 |
| Empty point left out and half sweeps not doubled | 120.0          | 8.4    | 18.6           | 13                | 255                | 9.3     | 108.7               | 55.2                 |
| Empty point left out and tape not corrected      | 130.0          | 4.8    | 10.5           | 4                 | 282                | 9.2     | 118.2               | 65.4                 |

Slips on questionable or dead trees move a species share in 3c by less than 1 percentage point and a crown class in 5c by less than 4 sq ft/ac. Accept those differences if the calls in 1a were wrong.

##### Section 02, question 3: trees per acre and average diameter (20 points)

[TABLE]

**3c. Species, percent of basal area.** Two methods go wrong. Counting tally trees without doubling the half sweeps costs 2 in all (nothing if charged in question 1). Giving the share of trees per acre costs 4 in all.

| **Species**      | **Right** | **Accept**   | **Wrong: half sweeps not doubled** | **Wrong: share of trees per acre** |
|------------------|-----------|--------------|------------------------------------|------------------------------------|
| Northern pin oak | 50.3      | 49.7 to 50.9 | 50.0, look at the work             | 49.3                               |
| Northern red oak | 31.8      | 31.2 to 32.4 | 31.3, look at the work             | 30.1                               |
| White oak        | 8.9       | 8.3 to 9.5   | 9.7                                | 7.7                                |
| Black cherry     | 5.7       | 5.1 to 6.3   | 5.6, look at the work              | 8.7                                |
| Red maple        | 3.2       | 2.6 to 3.8   | 3.5, look at the work              | 4.2                                |

##### Section 02, question 4: site index (15 points)

**4a. Which cores.** The last column is the wrong site index you will see if the student used a bad core, or used a good one without adding 4 years.

| **Core** | **Use?**  | **Reason**                                              | **Height, total age** | **Site index** | **Wrong answer and the slip**                                                 |
|----------|-----------|---------------------------------------------------------|-----------------------|----------------|-------------------------------------------------------------------------------|
| 9-C1     | Leave out | Northern pin oak, not red oak                           | 60 ft, 66 yr          | none           | **50.0**: used it. The average becomes **58.0**                               |
| 9-C2     | Use       | Sound dominant or codominant red oak                    | 73 ft, 66 yr          | 62.5           | **64.7**: 4 years not added                                                   |
| 9-C3     | Use       | Sound dominant or codominant red oak                    | 69 ft, 65 yr          | 59.0           | **61.3**: 4 years not added                                                   |
| 9-C4     | Leave out | Intermediate crown: has been held back by its neighbors | 46 ft, 64 yr          | none           | **38.0** (off the bottom of the table): used it. The average becomes **55.0** |
| 9-C5     | Use       | Sound dominant or codominant red oak                    | 70 ft, 64 yr          | 60.6           | **62.9**: 4 years not added                                                   |
| 9-C6     | Leave out | Top broken out: the height is short                     | 52 ft, 67 yr          | none           | **42.2** (off the bottom of the table): used it. The average becomes **56.1** |

[TABLE]

Accept each tree within 1. Accept averaging the heights and ages of the three trees first and reading the table once. Accept a site index rounded to a whole number. Take off 1 for giving only the nearest column of the table if it falls outside the range. **4c:** “Dominant and codominant red oaks here would be about 61 feet tall at 50 years of age.” Do not accept “the trees are 61 years old” or “the trees are 61 feet tall now.”

##### Section 02, question 5: stocking and thinning (25 points)

[TABLE]

**5c. Basal area by crown class, sq ft/ac.** A wrong column costs 1 in all, or nothing if the slip was charged in question 1. A student who gives percents and not sq ft/ac loses 1.

| **Crown class** | **Right** | **Accept**   | **Percent of stand** | **Wrong: half sweeps not doubled** | **Wrong: empty point left out** |
|-----------------|-----------|--------------|----------------------|------------------------------------|---------------------------------|
| Dominant        | 33.8      | 33.6 to 34.0 | 28.0                 | 31.5                               | 36.7                            |
| Codominant      | 68.5      | 68.3 to 68.7 | 56.7                 | 63.8                               | 74.2                            |
| Intermediate    | 11.5      | 11.3 to 11.7 | 9.6                  | 10.0                               | 12.5                            |
| Suppressed      | 6.9       | 6.7 to 7.1   | 5.7                  | 5.4                                | 7.5                             |

###### 5d. Model prescription (12 points)

Figures to mark against: leave 65 to 80 sq ft/ac; intermediate and suppressed trees together hold 18.5, so 37.7 more must come from codominants to reach the B-line. Trees a student might name from the remarks: 9-05 no. 4, red oak, hollow at base; 9-10 no. 9, pin oak, fork at 12 ft; 9-13 no. 6, white oak, sweep (a curved trunk); 9-13 no. 5, pin oak, wolf tree (a wide, limby tree).

Stand 9 has 120.8 sq ft/ac and 262 trees per acre, averaging 9.2 inches. At 110 percent it is above the A-line: crowded. Site index for red oak is about 61. The B-line is 65 sq ft/ac. Going straight there would take 56 sq ft/ac, or 46 percent of the stand, and would open up tall, thin trees all at once. I recommend a first cut to about 80 sq ft/ac, taking about 41, a third of the stand, and a second cut toward 65 once the crowns have closed.

Take the suppressed and intermediate trees first. They hold 18.5 sq ft/ac. The other 22 or so has to come from codominants. Take cherry and red maple, then pin oaks that are hollow, forked, crooked or crowding a red or white oak. Pin oak is half the basal area, so most of the cut will be pin oak. Keep the best red and white oaks.

Cut between November and March. Pin oak and red oak die fast from oak wilt, and cuts made from April through July invite it. Frozen ground also solves the second problem: this stand is on the dirt part of the road, where trucks need dry or frozen ground. Plowing from the east gate costs about \$900 a storm.

The interval runs from 97.3 to 144.2 sq ft/ac. Even the low end is well above the B-line, so the stand needs thinning either way. The half-width is 19 percent of the mean, so check basal area with a prism while marking.

#### Section 03: Stand 3

Points swept 12. Half sweep at 3-04 and 3-09. No trees at 3-06.

##### Section 03, question 1: basal area (20 points)

###### 1a. Questionable trees (10 points)

[TABLE]

Accept distances within 0.1 ft. No test shown at all (every questionable tree in, or every one out): 0 for 1a.

###### 1b. Basal area (10 points)

[TABLE]

[TABLE]

##### Section 03, question 2: how good is the cruise? (20 points)

[TABLE]

**2d, what to look for.** “We are 95 percent confident that the stand’s basal area is between 86.7 and 135.0 sq ft/ac. That is ±22 percent, wider than 15 percent, so this cruise did not meet the standard; it needed 26 points and had 12.” Do not give the first point for “95 percent of the points (or trees) fall in this range.”

##### Section 03: if question 1 went wrong

Match the student’s average basal area, then mark later answers against that row. They earn full marks if they match within the same tolerances. If no row matches, rework the later answers from the student’s own average with the formulas in the handout.

| **Slip**                                         | **Basal area** | **SE** | **Half-width** | **Points needed** | **Trees per acre** | **QMD** | **Percent stocked** | **Remove to B-line** |
|--------------------------------------------------|----------------|--------|----------------|-------------------|--------------------|---------|---------------------|----------------------|
| **Right answers**                                | 110.8          | 11.0   | 24.2           | 26                | 174                | 10.8    | 95.5                | 43.1                 |
| Tape not corrected                               | 112.5          | 11.1   | 24.4           | 26                | 175                | 10.9    | 96.8                | 44.7                 |
| Half DBH not added                               | 113.3          | 11.3   | 24.9           | 26                | 176                | 10.9    | 97.5                | 45.5                 |
| Slope left in                                    | 110.0          | 10.7   | 23.6           | 25                | 173                | 10.8    | 94.9                | 42.3                 |
| Empty point left out                             | 120.9          | 4.8    | 10.6           | 4                 | 190                | 10.8    | 104.2               | 53.2                 |
| Half sweeps not doubled                          | 101.7          | 12.6   | 27.7           | 40                | 160                | 10.8    | 87.7                | 34.0                 |
| Dead trees counted                               | 113.3          | 11.4   | 25.0           | 27                | 179                | 10.8    | 97.8                | 45.6                 |
| All questionable in                              | 114.2          | 11.4   | 25.0           | 26                | 177                | 10.9    | 98.2                | 46.3                 |
| All questionable out                             | 109.2          | 10.8   | 23.7           | 26                | 172                | 10.8    | 94.2                | 41.5                 |
| Empty point left out and half sweeps not doubled | 110.9          | 9.4    | 20.9           | 18                | 175                | 10.8    | 95.7                | 43.2                 |
| Empty point left out and tape not corrected      | 122.7          | 4.7    | 10.4           | 4                 | 191                | 10.9    | 105.6               | 54.9                 |

Slips on questionable or dead trees move a species share in 3c by less than 2 percentage points and a crown class in 5c by less than 3 sq ft/ac. Accept those differences if the calls in 1a were wrong.

##### Section 03, question 3: trees per acre and average diameter (20 points)

[TABLE]

**3c. Species, percent of basal area.** Two methods go wrong. Counting tally trees without doubling the half sweeps costs 2 in all (nothing if charged in question 1). Giving the share of trees per acre costs 4 in all.

| **Species**      | **Right** | **Accept**   | **Wrong: half sweeps not doubled** | **Wrong: share of trees per acre** |
|------------------|-----------|--------------|------------------------------------|------------------------------------|
| Northern red oak | 57.1      | 56.5 to 57.7 | 58.2                               | 55.4                               |
| White oak        | 24.1      | 23.5 to 24.7 | 22.1                               | 19.9                               |
| Red maple        | 6.8       | 6.2 to 7.4   | 7.4                                | 11.1                               |
| Green ash        | 5.3       | 4.7 to 5.9   | 4.9, look at the work              | 5.3, look at the work              |
| Basswood         | 3.8       | 3.2 to 4.4   | 4.1, look at the work              | 3.0                                |
| Black cherry     | 3.0       | 2.4 to 3.6   | 3.3, look at the work              | 5.4                                |

##### Section 03, question 4: site index (15 points)

**4a. Which cores.** The last column is the wrong site index you will see if the student used a bad core, or used a good one without adding 4 years.

| **Core** | **Use?**  | **Reason**                                                                      | **Height, total age** | **Site index** | **Wrong answer and the slip**                                                 |
|----------|-----------|---------------------------------------------------------------------------------|-----------------------|----------------|-------------------------------------------------------------------------------|
| 3-C1     | Use       | Sound dominant or codominant red oak                                            | 81 ft, 76 yr          | 65.8           | **67.6**: 4 years not added                                                   |
| 3-C2     | Use       | Sound dominant or codominant red oak                                            | 77 ft, 74 yr          | 62.7           | **64.5**: 4 years not added                                                   |
| 3-C3     | Leave out | Intermediate crown: has been held back by its neighbors                         | 56 ft, 72 yr          | none           | **43.7** (off the bottom of the table): used it. The average becomes **59.3** |
| 3-C4     | Leave out | White oak, not red oak                                                          | 67 ft, 77 yr          | none           | **51.9**: used it. The average becomes **61.4**                               |
| 3-C5     | Use       | Sound dominant or codominant red oak                                            | 80 ft, 75 yr          | 65.2           | **67.0**: 4 years not added                                                   |
| 3-C6     | Leave out | First 25 rings tight: suppressed when young, so the height is short for its age | 66 ft, 78 yr          | none           | **50.6**: used it. The average becomes **61.0**                               |

[TABLE]

Accept each tree within 1. Accept averaging the heights and ages of the three trees first and reading the table once. Accept a site index rounded to a whole number. Take off 1 for giving only the nearest column of the table if it falls outside the range. **4c:** “Dominant and codominant red oaks here would be about 65 feet tall at 50 years of age.” Do not accept “the trees are 65 years old” or “the trees are 65 feet tall now.”

##### Section 03, question 5: stocking and thinning (25 points)

[TABLE]

**5c. Basal area by crown class, sq ft/ac.** A wrong column costs 1 in all, or nothing if the slip was charged in question 1. A student who gives percents and not sq ft/ac loses 1.

| **Crown class** | **Right** | **Accept**   | **Percent of stand** | **Wrong: half sweeps not doubled** | **Wrong: empty point left out** |
|-----------------|-----------|--------------|----------------------|------------------------------------|---------------------------------|
| Dominant        | 33.3      | 33.1 to 33.5 | 30.1                 | 30.0                               | 36.4                            |
| Codominant      | 56.7      | 56.5 to 56.9 | 51.1                 | 53.3                               | 61.8                            |
| Intermediate    | 15.0      | 14.8 to 15.2 | 13.5                 | 12.5                               | 16.4                            |
| Suppressed      | 5.8       | 5.6 to 6.0   | 5.3                  | 5.8, same as right                 | 6.4                             |

###### 5d. Model prescription (12 points)

Figures to mark against: leave 68 to 83 sq ft/ac; intermediate and suppressed trees together hold 20.8, so 22.3 more must come from codominants to reach the B-line. Trees a student might name from the remarks: 3-07 no. 12 and 3-12 no. 10, white oaks, hollow at base; 3-08 no. 6, white oak, fork at 12 ft; 3-02 no. 1, white oak, wolf tree (a wide, limby tree).


… (the rest is in the original file)

## NATR2240\_HW4\_note\_to\_director.docx

[Open the file](output/NATR2240_HW4_note_to_director.docx) · Word document, 39 KB

To: Andrea Ross. Date: April 17, 2026.

#### Which stands

| **Section** | **Stand** | **Crews that worked it** | **Percent stocked** | **Sq ft/ac above the B-line** |
|-------------|-----------|--------------------------|---------------------|-------------------------------|
| 01          | 6         | 02, 03                   | 90                  | 35                            |
| 02          | 9         | 01, 03                   | 110                 | 56                            |
| 03          | 3         | 01, 02                   | 96                  | 43                            |

Your crew rule, plus the need to end in a thinning, leaves each section one workable stand. The others:

- **1, 4, 8:** red pine, black ash and northern hardwoods. The oak stocking chart does not apply.

- **2:** worked by 01 and 02, and the 2025 key is in circulation.

- **5:** typed even-aged, but it is two-aged. Cores run about 37 and 108 years, so one average diameter and one chart reading mean little.

- **7:** five of twelve points, and one red oak core.

- **10:** open to 03, but the 2023 blowdown left it at 61 sq ft/ac, below the B-line. There is nothing to thin.

#### What you should know

- **The board-foot question is out.** Your April 9 schedule moved log rules and volume tables to April 28 and 30, after this goes out. I spread its 20 points over the other five questions. Outcome 6 is not covered by this homework.

- **Question 5 depends on Mary’s lectures on April 21 and 23.** If either slips, hold the homework. Please ask her to confirm she will cover A- and B-lines, percent stocking and thinning from below, and check that the April 16 lecture gave April through July as the oak wilt risk season. The key marks on that.

- **Do not post or forward the cruise workbook.** Three point remarks in it are private: a student’s medical event, a student dropping the class, and the location of a listed plant that Carol keeps confidential. I left them out of every file here, along with recorder initials.

- **The 2025 key has two errors.** It dropped the empty point (average should be 96.0, not 106.7) and used the simple average DBH. Thuy’s students who have it may copy both methods. The new key lists both as slips.

- **Section 03, one trap for graders.** Dropping the empty point and not doubling the half sweeps gives 110.9; the right average is 110.8. The key says how to tell them apart.

- **Other sections did cruise each stand.** That could not be avoided. Those crews hold raw tallies, not worked answers. I also left the log heights out of the student files, since no question uses them.

- **My judgments, yours to change:** points by part and deductions; full marks for leaving B-line to B-line plus 15 sq ft/ac; November through March as the season; the six-hour estimate, which no student has tested.

- **For Carol:** Stand 5’s type and Stand 10’s 2019 figures need updating.

## NATR2240\_HW4\_Sec01\_data.xlsx

[Open the file](output/NATR2240_HW4_Sec01_data.xlsx) · Excel workbook, 20 KB

**Sheet: Read\_me**

| Sheet | Field | Code | Meaning | Unit |
|---|---|---|---|---|
| (this file) |   |   | NATR 2240 Forest Measurements, Homework 4, Spring 2026, section 01. Point sample of Stand 6, Kinnard Bluff Teaching Forest, March 2026, as the crews recorded it. Use it with the Homework 4 handout. |   |
| (this file) |   |   | The questionable trees have not been decided. Crew names, a few remarks and the log heights have been left out. |   |
| Points |   |   | One row for each grid point laid out in Stand 6. |   |
| Points | Stand |   | Stand number | number |
| Points | Point |   | Point number, stand then point; links to Trees |   |
| Points | Date |   | Date of the sweep | date |
| Points | Sweep | F | Full sweep, the whole circle |   |
| Points | Sweep | H | Half sweep, only the half circle facing into the stand, because the point is near a stand line |   |
| Points | Status | taken | Point was visited and a sweep was made. A taken point with no rows in Trees had no tree in. |   |
| Points | Sweep | (blank) | No sweep made |   |
| Points | Status | not taken | The grid put the pin outside the stand. No sweep was made. |   |
| Points | Slope\_pct |   | Ground slope at the point (not the slope along a tape) | percent |
| Points | Aspect |   | Direction the slope faces | compass point |
| Points | Remarks |   | What the crew wrote |   |
| Trees |   |   | One row for each tree tallied with a 10-factor prism, or taped as questionable. Trees 5.0 inches DBH and larger. |   |
| Trees | Stand |   | Stand number | number |
| Trees | Point |   | Point the tree was tallied from |   |
| Trees | Tree |   | Tree number at that point, clockwise from north | number |
| Trees and Cores | Spp | NRO | northern red oak |   |
| Trees and Cores | Spp | WHO | white oak |   |
| Trees and Cores | Spp | BUO | bur oak |   |
| Trees and Cores | Spp | BLC | black cherry |   |
| Trees and Cores | Spp | GRA | green ash |   |
| Trees and Cores | Spp | BTA | bigtooth aspen |   |
| Trees | DBH\_in |   | Diameter at breast height (4.5 ft), diameter tape | inches |
| Trees | Status | L | Live |   |
| Trees | Status | D | Standing dead |   |
| Trees and Cores | Crown | D | Dominant |   |
| Trees and Cores | Crown | C | Codominant |   |
| Trees and Cores | Crown | I | Intermediate |   |
| Trees and Cores | Crown | S | Suppressed |   |
| Trees | Crown | (blank) | Dead tree, no crown class |   |
| Trees | Call | I | In by the prism. No further check needed. |   |
| Trees | Call | ? | Questionable. Taped, not decided. |   |
| Trees | Tape\_ft |   | Questionable trees only. Tape from the pin to the near face of the stem at breast height, lying along the slope | feet |
| Trees | Tape\_slope\_pct |   | Questionable trees only. Slope along the tape | percent |
| Trees | Remarks |   | What the crew wrote |   |
| Cores |   |   | One row for each tree cored in the stand. |   |
| Cores | Stand |   | Stand number | number |
| Cores | Core |   | Core number |   |
| Cores | DBH\_in |   | Diameter at breast height | inches |
| Cores | Total\_ht\_ft |   | Total tree height | feet |
| Cores | Rings\_at\_BH |   | Rings counted on the core, taken at breast height | rings |
| Cores | Core\_note |   | What the crew wrote about the core or the tree |   |
| Stocking |   |   | Upland oak-hickory stocking, after Gingrich (1967). One row for each average stand diameter. |   |
| Stocking | Avg\_diam\_in |   | Average stand diameter (quadratic mean diameter) | inches |
| Stocking | A\_line\_BA |   | Basal area on the A-line (100 percent stocking) | sq ft per acre |
| Stocking | A\_line\_TPA |   | Trees on the A-line | trees per acre |
| Stocking | B\_line\_BA |   | Basal area on the B-line | sq ft per acre |
| Stocking | B\_line\_TPA |   | Trees on the B-line | trees per acre |
| Site\_index\_NRO |   |   | Northern red oak, Lake States, base age 50, after Carmean and others (1989). One row for each total age. |   |
| Site\_index\_NRO | Total\_age\_yr |   | Total age: ring count at breast height plus 4 years | years |
| Site\_index\_NRO | SI\_45 to SI\_80 |   | Total height at that age on a site of index 45, 50, and so on to 80 | feet |
| t\_95 |   |   | Student's t, two-tailed, 95 percent. One row for each number of degrees of freedom. |   |
| t\_95 | df |   | Degrees of freedom | number |
| t\_95 | t |   | t value |   |

**Sheet: Points**

| Stand | Point | Date | Sweep | Status | Slope\_pct | Aspect | Remarks |
|---|---|---|---|---|---|---|---|
| 6 | 6-01 | 2026-03-20 | F | taken | 5 | SW |   |
| 6 | 6-02 | 2026-03-20 | F | taken | 8 | SE |   |
| 6 | 6-03 | 2026-03-20 | F | taken | 15 | W |   |
| 6 | 6-04 | 2026-03-20 | H | taken | 3 | N | E line, neighbor field |
| 6 | 6-05 | 2026-03-20 | F | taken | 12 | SE |   |
| 6 | 6-06 | 2026-03-20 | F | taken | 7 | SE |   |
| 6 | 6-07 | 2026-03-20 | F | taken | 4 | SE | nothing in, blowdown gap |
| 6 | 6-08 | 2026-03-20 | F | taken | 8 | W |   |
| 6 | 6-09 | 2026-03-20 |   | not taken |   |   | in the cattails, outside stand line. no sweep made |
| 6 | 6-10 | 2026-03-20 | F | taken | 4 | SE |   |
| 6 | 6-11 | 2026-03-20 | F | taken | 33 | N |   |
| 6 | 6-12 | 2026-03-20 | F | taken | 22 | NW |   |

**Sheet: Trees**

| Stand | Point | Tree | Spp | DBH\_in | Status | Crown | Call | Tape\_ft | Tape\_slope\_pct | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 6-01 | 1 | GRA | 6.7 | L | I | I |   |   |   |
| 6 | 6-01 | 2 | WHO | 11.9 | L | C | I |   |   |   |
| 6 | 6-01 | 3 | WHO | 12.4 | L | D | ? | 32.6 | 5 |   |
| 6 | 6-01 | 4 | WHO | 16.3 | L | D | I |   |   | old fire scar |
| 6 | 6-01 | 5 | BUO | 8.9 | L | C | I |   |   |   |
| 6 | 6-01 | 6 | NRO | 9.5 | L | C | I |   |   |   |
| 6 | 6-01 | 7 | WHO | 12.8 | L | D | I |   |   |   |
| 6 | 6-01 | 8 | BUO | 10.3 | L | C | I |   |   |   |
| 6 | 6-01 | 9 | NRO | 10.7 | L | C | I |   |   |   |
| 6 | 6-01 | 10 | BLC | 6.4 | L | I | I |   |   |   |
| 6 | 6-01 | 11 | WHO | 13.3 | L | D | I |   |   |   |
| 6 | 6-02 | 1 | WHO | 13 | L | D | I |   |   |   |
| 6 | 6-02 | 2 | BUO | 19.7 | L | D | I |   |   |   |
| 6 | 6-02 | 3 | BUO | 6.7 | L | I | I |   |   |   |
| 6 | 6-02 | 4 | WHO | 17.8 | L | D | I |   |   |   |
| 6 | 6-02 | 5 | BUO | 7.2 | L | I | I |   |   |   |
| 6 | 6-02 | 6 | NRO | 10.8 | L | C | I |   |   |   |
| 6 | 6-02 | 7 | WHO | 10.7 | L | C | I |   |   |   |
| 6 | 6-02 | 8 | BUO | 14.3 | L | D | I |   |   |   |
| 6 | 6-02 | 9 | WHO | 7.9 | L | C | I |   |   |   |
| 6 | 6-03 | 1 | WHO | 13.2 | L | D | I |   |   |   |
| 6 | 6-03 | 2 | BUO | 15.8 | L | D | I |   |   |   |
| 6 | 6-03 | 3 | WHO | 15.3 | L | D | I |   |   |   |
| 6 | 6-03 | 4 | WHO | 7.5 | L | I | I |   |   |   |
| 6 | 6-03 | 5 | NRO | 15.4 | L | D | I |   |   |   |
| 6 | 6-03 | 6 | NRO | 13.1 | L | D | I |   |   |   |
| 6 | 6-03 | 7 | BUO | 17.3 | L | D | I |   |   |   |
| 6 | 6-03 | 8 | NRO | 10.7 | L | C | I |   |   |   |
| 6 | 6-03 | 9 | NRO | 9.9 | L | C | I |   |   |   |
| 6 | 6-03 | 10 | BUO | 8.5 | L | C | I |   |   |   |
| 6 | 6-03 | 11 | WHO | 9.4 | L | C | I |   |   |   |
| 6 | 6-03 | 12 | WHO | 14.3 | L | D | I |   |   |   |
| 6 | 6-04 | 1 | WHO | 7.7 | L | I | I |   |   |   |
| 6 | 6-04 | 2 | NRO | 11.1 | L | C | I |   |   |   |
| 6 | 6-04 | 3 | BUO | 12.9 | L | D | I |   |   |   |
| 6 | 6-04 | 4 | WHO | 10.7 | L | C | I |   |   |   |
| 6 | 6-04 | 5 | BUO | 15.2 | L | D | ? | 41.5 | 3 |   |
| 6 | 6-04 | 6 | BUO | 6.4 | L | I | I |   |   |   |
| 6 | 6-05 | 1 | WHO | 15.2 | L | D | I |   |   |   |
| 6 | 6-05 | 2 | WHO | 14.1 | L | D | I |   |   |   |
| 6 | 6-05 | 3 | BUO | 11.5 | L | C | I |   |   | seam S side |
| 6 | 6-05 | 4 | BUO | 12.5 | L | D | I |   |   |   |
| 6 | 6-05 | 5 | NRO | 9.8 | L | C | I |   |   |   |
| 6 | 6-05 | 6 | BTA | 16.1 | L | D | I |   |   |   |
| 6 | 6-05 | 7 | BUO | 12.3 | L | C | I |   |   |   |
| 6 | 6-05 | 8 | WHO | 7.8 | L | C | I |   |   |   |
| 6 | 6-05 | 9 | WHO | 10.1 | L | C | I |   |   |   |
| 6 | 6-05 | 10 | NRO | 15 | L | D | I |   |   |   |
| 6 | 6-06 | 1 | WHO | 10.4 | L | C | I |   |   |   |
| 6 | 6-06 | 2 | BLC | 9.5 | L | C | I |   |   |   |
| 6 | 6-06 | 3 | WHO | 7.6 | L | C | I |   |   |   |
| 6 | 6-06 | 4 | NRO | 8.6 | L | C | I |   |   |   |
| 6 | 6-06 | 5 | BLC | 5 | L | S | I |   |   |   |
| 6 | 6-06 | 6 | WHO | 11.5 | L | D | I |   |   |   |
| 6 | 6-06 | 7 | WHO | 5.5 | L | S | I |   |   |   |
| 6 | 6-06 | 8 | BUO | 15.4 | L | D | I |   |   |   |
| 6 | 6-06 | 9 | NRO | 12.1 | L | C | I |   |   |   |
| 6 | 6-06 | 10 | BUO | 12.5 | L | D | I |   |   |   |
| 6 | 6-06 | 11 | BUO | 12.6 | L | D | I |   |   | hollow at base |

… (52 more rows in the original file)

**Sheet: Cores**

| Stand | Core | Spp | DBH\_in | Crown | Total\_ht\_ft | Rings\_at\_BH | Core\_note |
|---|---|---|---|---|---|---|---|
| 6 | 6-C1 | WHO | 12.6 | C | 61 | 66 |   |
| 6 | 6-C2 | NRO | 13.5 | D | 72 | 65 |   |
| 6 | 6-C3 | NRO | 12.1 | C | 69 | 64 |   |
| 6 | 6-C4 | BUO | 12.9 | C | 57 | 67 |   |
| 6 | 6-C5 | NRO | 12.8 | C | 71 | 51 | hit rot, no pith |
| 6 | 6-C6 | NRO | 12.6 | C | 74 | 66 |   |
| 6 | 6-C7 | NRO | 7.4 | I | 47 | 63 |   |

**Sheet: Stocking**

| Avg\_diam\_in | A\_line\_BA | A\_line\_TPA | B\_line\_BA | B\_line\_TPA |
|---|---|---|---|---|
| 4 | 76.8 | 880.5 | 44.6 | 511.5 |
| 5 | 85.7 | 628.6 | 50.5 | 370.4 |
| 6 | 93.1 | 474.1 | 55.1 | 280.5 |
| 7 | 99.3 | 371.6 | 58.7 | 219.8 |
| 8 | 104.6 | 299.7 | 61.7 | 176.8 |
| 9 | 109.2 | 247.2 | 64.2 | 145.3 |
| 10 | 113.2 | 207.6 | 66.3 | 121.6 |
| 11 | 116.7 | 176.9 | 68.1 | 103.2 |
| 12 | 119.9 | 152.6 | 69.7 | 88.7 |
| 13 | 122.7 | 133.1 | 71 | 77 |
| 14 | 125.2 | 117.1 | 72.2 | 67.5 |
| 15 | 127.4 | 103.9 | 73.3 | 59.7 |
| 16 | 129.5 | 92.8 | 74.2 | 53.1 |
| 17 | 131.4 | 83.4 | 75.1 | 47.6 |
| 18 | 133.1 | 75.3 | 75.8 | 42.9 |
| 19 | 134.7 | 68.4 | 76.5 | 38.9 |
| 20 | 136.1 | 62.4 | 77.2 | 35.4 |

**Sheet: Site\_index\_NRO**

| Total\_age\_yr | SI\_45 | SI\_50 | SI\_55 | SI\_60 | SI\_65 | SI\_70 | SI\_75 | SI\_80 |
|---|---|---|---|---|---|---|---|---|
| 40 | 37.4 | 42.3 | 47.2 | 52 | 56.6 | 61.3 | 65.8 | 70.3 |
| 45 | 41.4 | 46.5 | 51.5 | 56.4 | 61.2 | 65.9 | 70.5 | 75.1 |
| 50 | 45.1 | 50.3 | 55.4 | 60.4 | 65.2 | 70 | 74.7 | 79.3 |
| 55 | 48.4 | 53.7 | 58.9 | 63.9 | 68.9 | 73.7 | 78.4 | 83.1 |
| 60 | 51.4 | 56.8 | 62 | 67.1 | 72.1 | 77 | 81.7 | 86.4 |
| 65 | 54.1 | 59.5 | 64.8 | 70 | 75 | 79.9 | 84.7 | 89.4 |
| 70 | 56.5 | 62 | 67.3 | 72.5 | 77.5 | 82.5 | 87.3 | 92 |
| 75 | 58.7 | 64.2 | 69.6 | 74.8 | 79.8 | 84.8 | 89.6 | 94.3 |
| 80 | 60.7 | 66.2 | 71.6 | 76.8 | 81.9 | 86.8 | 91.6 | 96.3 |
| 85 | 62.4 | 68 | 73.4 | 78.6 | 83.7 | 88.6 | 93.4 | 98.2 |
| 90 | 64 | 69.6 | 75 | 80.2 | 85.3 | 90.2 | 95.1 | 99.8 |
| 95 | 65.4 | 71 | 76.4 | 81.6 | 86.7 | 91.6 | 96.5 | 101.2 |
| 100 | 66.7 | 72.3 | 77.6 | 82.9 | 88 | 92.9 | 97.7 | 102.5 |
| 105 | 67.8 | 73.4 | 78.8 | 84 | 89.1 | 94 | 98.9 | 103.6 |
| 110 | 68.8 | 74.4 | 79.8 | 85 | 90.1 | 95 | 99.9 | 104.6 |
| 115 | 69.7 | 75.3 | 80.7 | 85.9 | 91 | 95.9 | 100.7 | 105.5 |
| 120 | 70.5 | 76.1 | 81.4 | 86.7 | 91.8 | 96.7 | 101.5 | 106.2 |

**Sheet: t\_95**

| df | t |
|---|---|
| 1 | 12.706 |
| 2 | 4.303 |
| 3 | 3.182 |
| 4 | 2.776 |
| 5 | 2.571 |
| 6 | 2.447 |
| 7 | 2.365 |
| 8 | 2.306 |
| 9 | 2.262 |
| 10 | 2.228 |
| 11 | 2.201 |
| 12 | 2.179 |
| 13 | 2.16 |
| 14 | 2.145 |
| 15 | 2.131 |
| 16 | 2.12 |
| 17 | 2.11 |
| 18 | 2.101 |
| 19 | 2.093 |
| 20 | 2.086 |
| 21 | 2.08 |
| 22 | 2.074 |
| 23 | 2.069 |
| 24 | 2.064 |
| 25 | 2.06 |
| 26 | 2.056 |
| 27 | 2.052 |
| 28 | 2.048 |
| 29 | 2.045 |
| 30 | 2.042 |
| 40 | 2.021 |
| 60 | 2 |
| 120 | 1.98 |

## NATR2240\_HW4\_Sec02\_data.xlsx

[Open the file](output/NATR2240_HW4_Sec02_data.xlsx) · Excel workbook, 22 KB

**Sheet: Read\_me**

| Sheet | Field | Code | Meaning | Unit |
|---|---|---|---|---|
| (this file) |   |   | NATR 2240 Forest Measurements, Homework 4, Spring 2026, section 02. Point sample of Stand 9, Kinnard Bluff Teaching Forest, March 2026, as the crews recorded it. Use it with the Homework 4 handout. |   |
| (this file) |   |   | The questionable trees have not been decided. Crew names, a few remarks and the log heights have been left out. |   |
| Points |   |   | One row for each grid point laid out in Stand 9. |   |
| Points | Stand |   | Stand number | number |
| Points | Point |   | Point number, stand then point; links to Trees |   |
| Points | Date |   | Date of the sweep | date |
| Points | Sweep | F | Full sweep, the whole circle |   |
| Points | Sweep | H | Half sweep, only the half circle facing into the stand, because the point is near a stand line |   |
| Points | Status | taken | Point was visited and a sweep was made. A taken point with no rows in Trees had no tree in. |   |
| Points | Slope\_pct |   | Ground slope at the point (not the slope along a tape) | percent |
| Points | Aspect |   | Direction the slope faces | compass point |
| Points | Remarks |   | What the crew wrote |   |
| Trees |   |   | One row for each tree tallied with a 10-factor prism, or taped as questionable. Trees 5.0 inches DBH and larger. |   |
| Trees | Stand |   | Stand number | number |
| Trees | Point |   | Point the tree was tallied from |   |
| Trees | Tree |   | Tree number at that point, clockwise from north | number |
| Trees and Cores | Spp | NRO | northern red oak |   |
| Trees and Cores | Spp | NPO | northern pin oak |   |
| Trees and Cores | Spp | WHO | white oak |   |
| Trees and Cores | Spp | BLC | black cherry |   |
| Trees and Cores | Spp | RDM | red maple |   |
| Trees | DBH\_in |   | Diameter at breast height (4.5 ft), diameter tape | inches |
| Trees | Status | L | Live |   |
| Trees | Status | D | Standing dead |   |
| Trees and Cores | Crown | D | Dominant |   |
| Trees and Cores | Crown | C | Codominant |   |
| Trees and Cores | Crown | I | Intermediate |   |
| Trees and Cores | Crown | S | Suppressed |   |
| Trees | Crown | (blank) | Dead tree, no crown class |   |
| Trees | Call | I | In by the prism. No further check needed. |   |
| Trees | Call | ? | Questionable. Taped, not decided. |   |
| Trees | Tape\_ft |   | Questionable trees only. Tape from the pin to the near face of the stem at breast height, lying along the slope | feet |
| Trees | Tape\_slope\_pct |   | Questionable trees only. Slope along the tape | percent |
| Trees | Remarks |   | What the crew wrote |   |
| Cores |   |   | One row for each tree cored in the stand. |   |
| Cores | Stand |   | Stand number | number |
| Cores | Core |   | Core number |   |
| Cores | DBH\_in |   | Diameter at breast height | inches |
| Cores | Total\_ht\_ft |   | Total tree height | feet |
| Cores | Rings\_at\_BH |   | Rings counted on the core, taken at breast height | rings |
| Cores | Core\_note |   | What the crew wrote about the core or the tree |   |
| Stocking |   |   | Upland oak-hickory stocking, after Gingrich (1967). One row for each average stand diameter. |   |
| Stocking | Avg\_diam\_in |   | Average stand diameter (quadratic mean diameter) | inches |
| Stocking | A\_line\_BA |   | Basal area on the A-line (100 percent stocking) | sq ft per acre |
| Stocking | A\_line\_TPA |   | Trees on the A-line | trees per acre |
| Stocking | B\_line\_BA |   | Basal area on the B-line | sq ft per acre |
| Stocking | B\_line\_TPA |   | Trees on the B-line | trees per acre |
| Site\_index\_NRO |   |   | Northern red oak, Lake States, base age 50, after Carmean and others (1989). One row for each total age. |   |
| Site\_index\_NRO | Total\_age\_yr |   | Total age: ring count at breast height plus 4 years | years |
| Site\_index\_NRO | SI\_45 to SI\_80 |   | Total height at that age on a site of index 45, 50, and so on to 80 | feet |
| t\_95 |   |   | Student's t, two-tailed, 95 percent. One row for each number of degrees of freedom. |   |
| t\_95 | df |   | Degrees of freedom | number |
| t\_95 | t |   | t value |   |

**Sheet: Points**

| Stand | Point | Date | Sweep | Status | Slope\_pct | Aspect | Remarks |
|---|---|---|---|---|---|---|---|
| 9 | 9-01 | 2026-03-23 | F | taken | 6 | W |   |
| 9 | 9-02 | 2026-03-23 | F | taken | 5 | NE |   |
| 9 | 9-03 | 2026-03-23 | F | taken | 7 | SE |   |
| 9 | 9-04 | 2026-03-23 | H | taken | 15 | S | S tract line |
| 9 | 9-05 | 2026-03-23 | F | taken | 6 | NE |   |
| 9 | 9-06 | 2026-03-23 | F | taken | 2 | E |   |
| 9 | 9-07 | 2026-03-23 | F | taken | 12 | N |   |
| 9 | 9-08 | 2026-03-23 | F | taken | 5 | E | nothing in, rock outcrop |
| 9 | 9-09 | 2026-03-23 | F | taken | 36 | NW | thick |
| 9 | 9-10 | 2026-03-23 | F | taken | 6 | NW |   |
| 9 | 9-11 | 2026-03-23 | H | taken | 32 | W | road edge |
| 9 | 9-12 | 2026-03-23 | F | taken | 22 | NE |   |
| 9 | 9-13 | 2026-03-23 | F | taken | 4 | SE | hawk yelling at us |

**Sheet: Trees**

| Stand | Point | Tree | Spp | DBH\_in | Status | Crown | Call | Tape\_ft | Tape\_slope\_pct | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 9-01 | 1 | NRO | 15.9 | L | D | I |   |   |   |
| 9 | 9-01 | 2 | NRO | 10.6 | L | C | I |   |   |   |
| 9 | 9-01 | 3 | NPO | 8.4 | L | C | I |   |   |   |
| 9 | 9-01 | 4 | NRO | 7.4 | L | I | I |   |   |   |
| 9 | 9-01 | 5 | NPO | 6.5 | L | I | I |   |   |   |
| 9 | 9-01 | 6 | NRO | 12.2 | L | D | I |   |   |   |
| 9 | 9-01 | 7 | NPO | 9 | L | C | I |   |   |   |
| 9 | 9-01 | 8 | NPO | 8.8 | L | C | I |   |   |   |
| 9 | 9-01 | 9 | WHO | 12.9 | L | D | I |   |   |   |
| 9 | 9-01 | 10 | NRO | 5.8 | L | S | I |   |   |   |
| 9 | 9-01 | 11 | BLC | 9.8 | L | C | ? | 28.2 | 6 |   |
| 9 | 9-01 | 12 | NPO | 8.1 | L | C | I |   |   |   |
| 9 | 9-01 | 13 | NRO | 14.6 | L | D | I |   |   |   |
| 9 | 9-01 | 14 | NPO | 10.2 | L | C | I |   |   |   |
| 9 | 9-02 | 1 | NPO | 10.6 | L | C | I |   |   |   |
| 9 | 9-02 | 2 | NPO | 8.6 | L | C | I |   |   |   |
| 9 | 9-02 | 3 | WHO | 10.6 | L | C | I |   |   |   |
| 9 | 9-02 | 4 | WHO | 8.3 | L | C | I |   |   |   |
| 9 | 9-02 | 5 | NPO | 10.5 | L | C | I |   |   |   |
| 9 | 9-02 | 6 | NPO | 11.3 | L | C | I |   |   |   |
| 9 | 9-02 | 7 | NRO | 10.4 | L | C | I |   |   |   |
| 9 | 9-02 | 8 | NPO | 12.9 | L | D | I |   |   |   |
| 9 | 9-02 | 9 | NPO | 10.2 | L | C | I |   |   |   |
| 9 | 9-02 | 10 | BLC | 5.3 | L | S | I |   |   |   |
| 9 | 9-02 | 11 | WHO | 7.6 | L | I | I |   |   |   |
| 9 | 9-03 | 1 | NPO | 11.8 | L | D | ? | 30.9 | 7 |   |
| 9 | 9-03 | 2 | NRO | 13.6 | L | D | I |   |   |   |
| 9 | 9-03 | 3 | NPO | 9.6 | L | C | I |   |   |   |
| 9 | 9-03 | 4 | NPO | 13 | L | D | I |   |   |   |
| 9 | 9-03 | 5 | NPO | 11.3 | L | D | I |   |   |   |
| 9 | 9-03 | 6 | NRO | 11.3 | L | C | I |   |   |   |
| 9 | 9-03 | 7 | NPO | 8.2 | L | C | I |   |   |   |
| 9 | 9-03 | 8 | NPO | 12.5 | L | D | I |   |   |   |
| 9 | 9-03 | 9 | NPO | 9.8 | L | C | I |   |   |   |
| 9 | 9-03 | 10 | WHO | 12.9 | L | D | I |   |   |   |
| 9 | 9-03 | 11 | NPO | 15.5 | L | D | I |   |   |   |
| 9 | 9-03 | 12 | NPO | 14.8 | L | D | I |   |   |   |
| 9 | 9-03 | 13 | NRO | 12.1 | L | C | I |   |   |   |
| 9 | 9-03 | 14 | NRO | 10.7 | L | C | I |   |   |   |
| 9 | 9-03 | 15 | NPO | 16.9 | L | D | I |   |   |   |
| 9 | 9-04 | 1 | NPO | 5.5 | L | S | I |   |   |   |
| 9 | 9-04 | 2 | NPO | 10.6 | L | C | I |   |   |   |
| 9 | 9-04 | 3 | NRO | 5.6 | L | S | I |   |   |   |
| 9 | 9-04 | 4 | NPO | 7 | L | I | I |   |   |   |
| 9 | 9-04 | 5 | NRO | 11.4 | L | C | I |   |   |   |
| 9 | 9-04 | 6 | BLC | 6.8 | L | I | I |   |   |   |
| 9 | 9-04 | 7 | NPO | 8.8 | L | C | I |   |   |   |
| 9 | 9-05 | 1 | NRO | 17.6 | L | D | I |   |   |   |
| 9 | 9-05 | 2 | NPO | 12.2 | L | D | I |   |   |   |
| 9 | 9-05 | 3 | WHO | 11 | L | C | I |   |   |   |
| 9 | 9-05 | 4 | NRO | 7.8 | L | I | I |   |   | hollow at base |
| 9 | 9-05 | 5 | NRO | 9.7 | L | C | I |   |   |   |
| 9 | 9-05 | 6 | BLC | 7.4 | L | I | I |   |   |   |
| 9 | 9-05 | 7 | NPO | 8.5 | L | C | I |   |   | sweep |
| 9 | 9-05 | 8 | RDM | 8 | L | C | I |   |   |   |
| 9 | 9-05 | 9 | NPO | 12.5 | L | D | I |   |   |   |
| 9 | 9-05 | 10 | NRO | 11.8 | L | D | I |   |   |   |
| 9 | 9-05 | 11 | NRO | 9.3 | L | C | I |   |   |   |
| 9 | 9-05 | 12 | NPO | 9 | L | C | I |   |   |   |

… (91 more rows in the original file)

**Sheet: Cores**

| Stand | Core | Spp | DBH\_in | Crown | Total\_ht\_ft | Rings\_at\_BH | Core\_note |
|---|---|---|---|---|---|---|---|
| 9 | 9-C1 | NPO | 11.4 | C | 60 | 62 |   |
| 9 | 9-C2 | NRO | 12.7 | D | 73 | 62 |   |
| 9 | 9-C3 | NRO | 11.8 | C | 69 | 61 |   |
| 9 | 9-C4 | NRO | 7.2 | I | 46 | 60 |   |
| 9 | 9-C5 | NRO | 12.2 | C | 70 | 60 |   |
| 9 | 9-C6 | NRO | 11.5 | C | 52 | 63 | top broken out, old break |

**Sheet: Stocking**

| Avg\_diam\_in | A\_line\_BA | A\_line\_TPA | B\_line\_BA | B\_line\_TPA |
|---|---|---|---|---|
| 4 | 76.8 | 880.5 | 44.6 | 511.5 |
| 5 | 85.7 | 628.6 | 50.5 | 370.4 |
| 6 | 93.1 | 474.1 | 55.1 | 280.5 |
| 7 | 99.3 | 371.6 | 58.7 | 219.8 |
| 8 | 104.6 | 299.7 | 61.7 | 176.8 |
| 9 | 109.2 | 247.2 | 64.2 | 145.3 |
| 10 | 113.2 | 207.6 | 66.3 | 121.6 |
| 11 | 116.7 | 176.9 | 68.1 | 103.2 |
| 12 | 119.9 | 152.6 | 69.7 | 88.7 |
| 13 | 122.7 | 133.1 | 71 | 77 |
| 14 | 125.2 | 117.1 | 72.2 | 67.5 |
| 15 | 127.4 | 103.9 | 73.3 | 59.7 |
| 16 | 129.5 | 92.8 | 74.2 | 53.1 |
| 17 | 131.4 | 83.4 | 75.1 | 47.6 |
| 18 | 133.1 | 75.3 | 75.8 | 42.9 |
| 19 | 134.7 | 68.4 | 76.5 | 38.9 |
| 20 | 136.1 | 62.4 | 77.2 | 35.4 |

**Sheet: Site\_index\_NRO**

| Total\_age\_yr | SI\_45 | SI\_50 | SI\_55 | SI\_60 | SI\_65 | SI\_70 | SI\_75 | SI\_80 |
|---|---|---|---|---|---|---|---|---|
| 40 | 37.4 | 42.3 | 47.2 | 52 | 56.6 | 61.3 | 65.8 | 70.3 |
| 45 | 41.4 | 46.5 | 51.5 | 56.4 | 61.2 | 65.9 | 70.5 | 75.1 |
| 50 | 45.1 | 50.3 | 55.4 | 60.4 | 65.2 | 70 | 74.7 | 79.3 |
| 55 | 48.4 | 53.7 | 58.9 | 63.9 | 68.9 | 73.7 | 78.4 | 83.1 |
| 60 | 51.4 | 56.8 | 62 | 67.1 | 72.1 | 77 | 81.7 | 86.4 |
| 65 | 54.1 | 59.5 | 64.8 | 70 | 75 | 79.9 | 84.7 | 89.4 |
| 70 | 56.5 | 62 | 67.3 | 72.5 | 77.5 | 82.5 | 87.3 | 92 |
| 75 | 58.7 | 64.2 | 69.6 | 74.8 | 79.8 | 84.8 | 89.6 | 94.3 |
| 80 | 60.7 | 66.2 | 71.6 | 76.8 | 81.9 | 86.8 | 91.6 | 96.3 |
| 85 | 62.4 | 68 | 73.4 | 78.6 | 83.7 | 88.6 | 93.4 | 98.2 |
| 90 | 64 | 69.6 | 75 | 80.2 | 85.3 | 90.2 | 95.1 | 99.8 |
| 95 | 65.4 | 71 | 76.4 | 81.6 | 86.7 | 91.6 | 96.5 | 101.2 |
| 100 | 66.7 | 72.3 | 77.6 | 82.9 | 88 | 92.9 | 97.7 | 102.5 |
| 105 | 67.8 | 73.4 | 78.8 | 84 | 89.1 | 94 | 98.9 | 103.6 |
| 110 | 68.8 | 74.4 | 79.8 | 85 | 90.1 | 95 | 99.9 | 104.6 |
| 115 | 69.7 | 75.3 | 80.7 | 85.9 | 91 | 95.9 | 100.7 | 105.5 |
| 120 | 70.5 | 76.1 | 81.4 | 86.7 | 91.8 | 96.7 | 101.5 | 106.2 |

**Sheet: t\_95**

| df | t |
|---|---|
| 1 | 12.706 |
| 2 | 4.303 |
| 3 | 3.182 |
| 4 | 2.776 |
| 5 | 2.571 |
| 6 | 2.447 |
| 7 | 2.365 |
| 8 | 2.306 |
| 9 | 2.262 |
| 10 | 2.228 |
| 11 | 2.201 |
| 12 | 2.179 |
| 13 | 2.16 |
| 14 | 2.145 |
| 15 | 2.131 |
| 16 | 2.12 |
| 17 | 2.11 |
| 18 | 2.101 |
| 19 | 2.093 |
| 20 | 2.086 |
| 21 | 2.08 |
| 22 | 2.074 |
| 23 | 2.069 |
| 24 | 2.064 |
| 25 | 2.06 |
| 26 | 2.056 |
| 27 | 2.052 |
| 28 | 2.048 |
| 29 | 2.045 |
| 30 | 2.042 |
| 40 | 2.021 |
| 60 | 2 |
| 120 | 1.98 |

## NATR2240\_HW4\_Sec03\_data.xlsx

[Open the file](output/NATR2240_HW4_Sec03_data.xlsx) · Excel workbook, 21 KB

**Sheet: Read\_me**

| Sheet | Field | Code | Meaning | Unit |
|---|---|---|---|---|
| (this file) |   |   | NATR 2240 Forest Measurements, Homework 4, Spring 2026, section 03. Point sample of Stand 3, Kinnard Bluff Teaching Forest, March 2026, as the crews recorded it. Use it with the Homework 4 handout. |   |
| (this file) |   |   | The questionable trees have not been decided. Crew names, a few remarks and the log heights have been left out. |   |
| Points |   |   | One row for each grid point laid out in Stand 3. |   |
| Points | Stand |   | Stand number | number |
| Points | Point |   | Point number, stand then point; links to Trees |   |
| Points | Date |   | Date of the sweep | date |
| Points | Sweep | F | Full sweep, the whole circle |   |
| Points | Sweep | H | Half sweep, only the half circle facing into the stand, because the point is near a stand line |   |
| Points | Status | taken | Point was visited and a sweep was made. A taken point with no rows in Trees had no tree in. |   |
| Points | Slope\_pct |   | Ground slope at the point (not the slope along a tape) | percent |
| Points | Aspect |   | Direction the slope faces | compass point |
| Points | Remarks |   | What the crew wrote |   |
| Trees |   |   | One row for each tree tallied with a 10-factor prism, or taped as questionable. Trees 5.0 inches DBH and larger. |   |
| Trees | Stand |   | Stand number | number |
| Trees | Point |   | Point the tree was tallied from |   |
| Trees | Tree |   | Tree number at that point, clockwise from north | number |
| Trees and Cores | Spp | NRO | northern red oak |   |
| Trees and Cores | Spp | WHO | white oak |   |
| Trees and Cores | Spp | BLC | black cherry |   |
| Trees and Cores | Spp | RDM | red maple |   |
| Trees and Cores | Spp | BAS | basswood |   |
| Trees and Cores | Spp | GRA | green ash |   |
| Trees | DBH\_in |   | Diameter at breast height (4.5 ft), diameter tape | inches |
| Trees | Status | L | Live |   |
| Trees | Status | D | Standing dead |   |
| Trees and Cores | Crown | D | Dominant |   |
| Trees and Cores | Crown | C | Codominant |   |
| Trees and Cores | Crown | I | Intermediate |   |
| Trees and Cores | Crown | S | Suppressed |   |
| Trees | Crown | (blank) | Dead tree, no crown class |   |
| Trees | Call | I | In by the prism. No further check needed. |   |
| Trees | Call | ? | Questionable. Taped, not decided. |   |
| Trees | Tape\_ft |   | Questionable trees only. Tape from the pin to the near face of the stem at breast height, lying along the slope | feet |
| Trees | Tape\_slope\_pct |   | Questionable trees only. Slope along the tape | percent |
| Trees | Remarks |   | What the crew wrote |   |
| Cores |   |   | One row for each tree cored in the stand. |   |
| Cores | Stand |   | Stand number | number |
| Cores | Core |   | Core number |   |
| Cores | DBH\_in |   | Diameter at breast height | inches |
| Cores | Total\_ht\_ft |   | Total tree height | feet |
| Cores | Rings\_at\_BH |   | Rings counted on the core, taken at breast height | rings |
| Cores | Core\_note |   | What the crew wrote about the core or the tree |   |
| Stocking |   |   | Upland oak-hickory stocking, after Gingrich (1967). One row for each average stand diameter. |   |
| Stocking | Avg\_diam\_in |   | Average stand diameter (quadratic mean diameter) | inches |
| Stocking | A\_line\_BA |   | Basal area on the A-line (100 percent stocking) | sq ft per acre |
| Stocking | A\_line\_TPA |   | Trees on the A-line | trees per acre |
| Stocking | B\_line\_BA |   | Basal area on the B-line | sq ft per acre |
| Stocking | B\_line\_TPA |   | Trees on the B-line | trees per acre |
| Site\_index\_NRO |   |   | Northern red oak, Lake States, base age 50, after Carmean and others (1989). One row for each total age. |   |
| Site\_index\_NRO | Total\_age\_yr |   | Total age: ring count at breast height plus 4 years | years |
| Site\_index\_NRO | SI\_45 to SI\_80 |   | Total height at that age on a site of index 45, 50, and so on to 80 | feet |
| t\_95 |   |   | Student's t, two-tailed, 95 percent. One row for each number of degrees of freedom. |   |
| t\_95 | df |   | Degrees of freedom | number |
| t\_95 | t |   | t value |   |

**Sheet: Points**

| Stand | Point | Date | Sweep | Status | Slope\_pct | Aspect | Remarks |
|---|---|---|---|---|---|---|---|
| 3 | 3-01 | 2026-03-18 | F | taken | 22 | NW | moved nothing, pin flagged blue |
| 3 | 3-02 | 2026-03-18 | F | taken | 6 | SE |   |
| 3 | 3-03 | 2026-03-18 | F | taken | 8 | SE |   |
| 3 | 3-04 | 2026-03-18 | H | taken | 18 | E | N line |
| 3 | 3-05 | 2026-03-18 | F | taken | 4 | SE |   |
| 3 | 3-06 | 2026-03-18 | F | taken | 18 | SE | nothing in. old landing, brushy |
| 3 | 3-07 | 2026-03-18 | F | taken | 34 | NE |   |
| 3 | 3-08 | 2026-03-18 | F | taken | 18 | NE |   |
| 3 | 3-09 | 2026-03-18 | H | taken | 5 | SW | on the edge of Stand 4 |
| 3 | 3-10 | 2026-03-18 | F | taken | 8 | SW |   |
| 3 | 3-11 | 2026-03-18 | F | taken | 6 | NE | deer stand in the big white oak |
| 3 | 3-12 | 2026-03-18 | F | taken | 8 | NW |   |

**Sheet: Trees**

| Stand | Point | Tree | Spp | DBH\_in | Status | Crown | Call | Tape\_ft | Tape\_slope\_pct | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 3-01 | 1 | RDM | 8 | L | I | I |   |   |   |
| 3 | 3-01 | 2 | BLC | 19.2 | L | D | I |   |   |   |
| 3 | 3-01 | 3 | NRO | 12.1 | L | C | I |   |   |   |
| 3 | 3-01 | 4 | NRO | 12.1 | L | C | I |   |   |   |
| 3 | 3-01 | 5 | WHO | 13.7 | L | D | I |   |   |   |
| 3 | 3-01 | 6 | BLC | 8.4 | L | I | I |   |   |   |
| 3 | 3-01 | 7 | BLC | 6.5 | L | S | I |   |   |   |
| 3 | 3-01 | 8 | NRO | 9.9 | L | C | I |   |   |   |
| 3 | 3-01 | 9 | BAS | 16.5 | L | D | I |   |   |   |
| 3 | 3-01 | 10 | NRO | 12.8 | L | C | I |   |   |   |
| 3 | 3-01 | 11 | RDM | 8.5 | L | C | I |   |   |   |
| 3 | 3-01 | 12 | NRO | 9.3 | L | C | I |   |   |   |
| 3 | 3-01 | 13 | GRA | 10.7 | L | C | I |   |   |   |
| 3 | 3-02 | 1 | WHO | 13 | L | D | I |   |   | wolf tree |
| 3 | 3-02 | 2 | NRO | 10.9 | L | C | I |   |   |   |
| 3 | 3-02 | 3 | WHO | 12 | L | C | I |   |   |   |
| 3 | 3-02 | 4 | NRO | 7.3 | L | I | I |   |   |   |
| 3 | 3-02 | 5 | GRA | 16.5 | L | D | I |   |   |   |
| 3 | 3-02 | 6 | NRO | 9.6 | L | C | I |   |   |   |
| 3 | 3-02 | 7 | NRO | 10.1 | L | C | I |   |   |   |
| 3 | 3-02 | 8 | NRO | 12.3 | L | C | I |   |   |   |
| 3 | 3-02 | 9 | NRO | 14.2 | L | D | ? | 37.3 | 6 |   |
| 3 | 3-02 | 10 | GRA | 8.2 | L | I | I |   |   |   |
| 3 | 3-02 | 11 | NRO | 15.2 | L | D | I |   |   |   |
| 3 | 3-03 | 1 | RDM | 11.2 | L | C | I |   |   |   |
| 3 | 3-03 | 2 | NRO | 9.2 | L | C | I |   |   |   |
| 3 | 3-03 | 3 | NRO | 18.2 | L | D | I |   |   |   |
| 3 | 3-03 | 4 | NRO | 8.3 | L | I | I |   |   |   |
| 3 | 3-03 | 5 | NRO | 10.2 | L | C | I |   |   |   |
| 3 | 3-03 | 6 | NRO | 11.5 | L | C | I |   |   |   |
| 3 | 3-03 | 7 | NRO | 22.1 | L | D | I |   |   |   |
| 3 | 3-03 | 8 | RDM | 10 | L | C | I |   |   |   |
| 3 | 3-03 | 9 | WHO | 19.6 | L | D | I |   |   |   |
| 3 | 3-03 | 10 | NRO | 12.5 | L | C | I |   |   |   |
| 3 | 3-03 | 11 | NRO | 15.6 | L | D | I |   |   |   |
| 3 | 3-03 | 12 | WHO | 18.6 | L | D | I |   |   |   |
| 3 | 3-03 | 13 | BAS | 8.8 | L | C | I |   |   |   |
| 3 | 3-03 | 14 | NRO | 14.5 | L | D | I |   |   | old fire scar |
| 3 | 3-04 | 1 | NRO | 11.5 | L | C | I |   |   |   |
| 3 | 3-04 | 2 | NRO | 8 | L | I | I |   |   |   |
| 3 | 3-04 | 3 | GRA | 12.6 | L | C | I |   |   |   |
| 3 | 3-04 | 4 | NRO | 8.7 | L | I | I |   |   |   |
| 3 | 3-04 | 5 | NRO | 8.1 | L | I | I |   |   |   |
| 3 | 3-05 | 1 | NRO | 10.2 | L | C | I |   |   |   |
| 3 | 3-05 | 2 | WHO | 16.1 | L | D | I |   |   |   |
| 3 | 3-05 | 3 | RDM | 8.3 | L | I | I |   |   |   |
| 3 | 3-05 | 4 | WHO | 14.9 | L | D | I |   |   |   |
| 3 | 3-05 | 5 | RDM | 7.7 | L | I | I |   |   |   |
| 3 | 3-05 | 6 | NRO | 12.1 | L | C | I |   |   |   |
| 3 | 3-05 | 7 | WHO | 15.8 | L | D | ? | 43.1 | 4 |   |
| 3 | 3-05 | 8 | NRO | 9.1 | L | C | I |   |   |   |
| 3 | 3-05 | 9 | NRO | 13.8 | L | D | I |   |   |   |
| 3 | 3-05 | 10 | NRO | 15.2 | L | D | I |   |   |   |
| 3 | 3-05 | 11 | NRO | 6.9 | L | S | I |   |   |   |
| 3 | 3-05 | 12 | RDM | 9.5 | D |   | I |   |   |   |
| 3 | 3-05 | 13 | NRO | 17 | L | D | I |   |   |   |
| 3 | 3-05 | 14 | NRO | 6.8 | L | S | I |   |   |   |
| 3 | 3-07 | 1 | NRO | 10.7 | L | C | I |   |   |   |
| 3 | 3-07 | 2 | NRO | 12.3 | L | C | I |   |   |   |

… (69 more rows in the original file)

**Sheet: Cores**

| Stand | Core | Spp | DBH\_in | Crown | Total\_ht\_ft | Rings\_at\_BH | Core\_note |
|---|---|---|---|---|---|---|---|
| 3 | 3-C1 | NRO | 14.6 | D | 81 | 72 |   |
| 3 | 3-C2 | NRO | 12.9 | C | 77 | 70 |   |
| 3 | 3-C3 | NRO | 8.1 | I | 56 | 68 |   |
| 3 | 3-C4 | WHO | 12.4 | C | 67 | 73 |   |
| 3 | 3-C5 | NRO | 13.8 | C | 80 | 71 |   |
| 3 | 3-C6 | NRO | 13.2 | C | 66 | 74 | first 25 rings very tight, then opens up |

**Sheet: Stocking**

| Avg\_diam\_in | A\_line\_BA | A\_line\_TPA | B\_line\_BA | B\_line\_TPA |
|---|---|---|---|---|
| 4 | 76.8 | 880.5 | 44.6 | 511.5 |
| 5 | 85.7 | 628.6 | 50.5 | 370.4 |
| 6 | 93.1 | 474.1 | 55.1 | 280.5 |
| 7 | 99.3 | 371.6 | 58.7 | 219.8 |
| 8 | 104.6 | 299.7 | 61.7 | 176.8 |
| 9 | 109.2 | 247.2 | 64.2 | 145.3 |
| 10 | 113.2 | 207.6 | 66.3 | 121.6 |
| 11 | 116.7 | 176.9 | 68.1 | 103.2 |
| 12 | 119.9 | 152.6 | 69.7 | 88.7 |
| 13 | 122.7 | 133.1 | 71 | 77 |
| 14 | 125.2 | 117.1 | 72.2 | 67.5 |
| 15 | 127.4 | 103.9 | 73.3 | 59.7 |
| 16 | 129.5 | 92.8 | 74.2 | 53.1 |
| 17 | 131.4 | 83.4 | 75.1 | 47.6 |
| 18 | 133.1 | 75.3 | 75.8 | 42.9 |
| 19 | 134.7 | 68.4 | 76.5 | 38.9 |
| 20 | 136.1 | 62.4 | 77.2 | 35.4 |

**Sheet: Site\_index\_NRO**

| Total\_age\_yr | SI\_45 | SI\_50 | SI\_55 | SI\_60 | SI\_65 | SI\_70 | SI\_75 | SI\_80 |
|---|---|---|---|---|---|---|---|---|
| 40 | 37.4 | 42.3 | 47.2 | 52 | 56.6 | 61.3 | 65.8 | 70.3 |
| 45 | 41.4 | 46.5 | 51.5 | 56.4 | 61.2 | 65.9 | 70.5 | 75.1 |
| 50 | 45.1 | 50.3 | 55.4 | 60.4 | 65.2 | 70 | 74.7 | 79.3 |
| 55 | 48.4 | 53.7 | 58.9 | 63.9 | 68.9 | 73.7 | 78.4 | 83.1 |
| 60 | 51.4 | 56.8 | 62 | 67.1 | 72.1 | 77 | 81.7 | 86.4 |
| 65 | 54.1 | 59.5 | 64.8 | 70 | 75 | 79.9 | 84.7 | 89.4 |
| 70 | 56.5 | 62 | 67.3 | 72.5 | 77.5 | 82.5 | 87.3 | 92 |
| 75 | 58.7 | 64.2 | 69.6 | 74.8 | 79.8 | 84.8 | 89.6 | 94.3 |
| 80 | 60.7 | 66.2 | 71.6 | 76.8 | 81.9 | 86.8 | 91.6 | 96.3 |
| 85 | 62.4 | 68 | 73.4 | 78.6 | 83.7 | 88.6 | 93.4 | 98.2 |
| 90 | 64 | 69.6 | 75 | 80.2 | 85.3 | 90.2 | 95.1 | 99.8 |
| 95 | 65.4 | 71 | 76.4 | 81.6 | 86.7 | 91.6 | 96.5 | 101.2 |
| 100 | 66.7 | 72.3 | 77.6 | 82.9 | 88 | 92.9 | 97.7 | 102.5 |
| 105 | 67.8 | 73.4 | 78.8 | 84 | 89.1 | 94 | 98.9 | 103.6 |
| 110 | 68.8 | 74.4 | 79.8 | 85 | 90.1 | 95 | 99.9 | 104.6 |
| 115 | 69.7 | 75.3 | 80.7 | 85.9 | 91 | 95.9 | 100.7 | 105.5 |
| 120 | 70.5 | 76.1 | 81.4 | 86.7 | 91.8 | 96.7 | 101.5 | 106.2 |

**Sheet: t\_95**

| df | t |
|---|---|
| 1 | 12.706 |
| 2 | 4.303 |
| 3 | 3.182 |
| 4 | 2.776 |
| 5 | 2.571 |
| 6 | 2.447 |
| 7 | 2.365 |
| 8 | 2.306 |
| 9 | 2.262 |
| 10 | 2.228 |
| 11 | 2.201 |
| 12 | 2.179 |
| 13 | 2.16 |
| 14 | 2.145 |
| 15 | 2.131 |
| 16 | 2.12 |
| 17 | 2.11 |
| 18 | 2.101 |
| 19 | 2.093 |
| 20 | 2.086 |
| 21 | 2.08 |
| 22 | 2.074 |
| 23 | 2.069 |
| 24 | 2.064 |
| 25 | 2.06 |
| 26 | 2.056 |
| 27 | 2.052 |
| 28 | 2.048 |
| 29 | 2.045 |
| 30 | 2.042 |
| 40 | 2.021 |
| 60 | 2 |
| 120 | 1.98 |

## NATR2240\_HW4\_workbook\_KEY.xlsx

[Open the file](output/NATR2240_HW4_workbook_KEY.xlsx) · Excel workbook, 289 KB

**Sheet: Read\_me**

| Sheet | What it holds |
|---|---|
| (this file) | NATR 2240, Homework 4, Spring 2026. The arithmetic behind the instructor key. Instructor copy, do not distribute. |
| (this file) | Green cells are formulas. Yellow cells are the inputs you can change: the constants, and which cores are used. Everything else is crew data. Change any of it and the whole file follows. |
| Summary | The right answers, three sections side by side. |
| Constants | Prism factor, limiting distance factor, and the rest. Change them only here. |
| Stand\_screen | All ten stands worked up the same way, which sections cruised each, and why each was used or not. A crew-section count of 0 means the stand is open to that section. |
| Stocking, Site\_index\_NRO, t\_95 | The department reference tables, with one header row. |
| SecXX\_Answers | Every right answer with the range to accept and how it is found. The last row checks one calculation against another and should read 0. |
| SecXX\_Slips | Wrong answers that come from one slip in questions 2 to 5 when everything before it is right. "yes" in the range column means the wrong number falls inside the accepted range and only the student's working shows the slip. |
| SecXX\_Carried | Each slip a student can make in question 1, carried through to question 5. Use it to mark a paper that went wrong early. |
| SecXX\_Points | Basal area at each point: right (BA\_right), and under each question 1 slip. |
| SecXX\_Trees | One row a tree: tree basal area, the distance test for the questionable trees, and what the tree adds to its point (BAF\_right and the wrong versions). |
| SecXX\_Cores | Cores: which are used and why, total age, site index by interpolation. The H\_ columns are the table heights at that tree's total age; the N\_ columns are the same without the 4 years. A site index below 45 is off the bottom of the table and is run on from the 45 and 50 columns. |
| All\_points, All\_trees | The whole cruise, used only by Stand\_screen. |
| Left out | Recorder initials, the log heights (no volume question this term), and three point remarks that should not be passed around. |

**Sheet: Summary**

| ID | Quantity | Unit | Sec 01, Stand 6 | Sec 02, Stand 9 | Sec 03, Stand 3 |
|---|---|---|---|---|---|
| n | Points swept, with the empty point in | points | 11 | 13 | 12 |
| trees | Live trees counted in | trees | 106 | 144 | 122 |
| BA | Average basal area | sq ft/ac | 100.909 | 120.769 | 110.833 |
| SD | Standard deviation among points | sq ft/ac | 37.0012 | 38.829 | 38.0092 |
| SE | Standard error of the mean | sq ft/ac | 11.1563 | 10.7692 | 10.9723 |
| t | t for n - 1 degrees of freedom |   | 2.228 | 2.179 | 2.201 |
| HW | Half-width of the 95 percent interval | sq ft/ac | 24.8562 | 23.4662 | 24.15 |
| CIlo | Interval, low end | sq ft/ac | 76.0529 | 97.3031 | 86.6833 |
| CIhi | Interval, high end | sq ft/ac | 125.765 | 144.235 | 134.983 |
| HWpct | Half-width as a percent of the mean | percent | 24.6323 | 19.4306 | 21.7895 |
| CV | Coefficient of variation | percent | 36.6679 | 32.1514 | 34.294 |
| n15raw | Points needed, before rounding up | points | 29.6633 | 21.8138 | 25.3217 |
| n15 | Points needed for 15 percent, in all | points | 30 | 22 | 26 |
| n\_it1 | Second pass, if the student looks t up again | points | 25 | 20 | 23 |
| n\_it2 | Third pass | points | 26 | 21 | 23 |
| TPA | Trees per acre | trees/ac | 200.764 | 261.518 | 174.046 |
| meanTreeBA | Basal area of the average tree | sq ft | 0.5026 | 0.4618 | 0.6368 |
| QMD | Average stand diameter (QMD) | in | 9.5999 | 9.2017 | 10.8055 |
| sp\_WHO | white oak, share of basal area | percent | 40.5405 | 8.9172 | 24.0602 |
| sp\_NRO | northern red oak, share of basal area | percent | 19.8198 | 31.8471 | 57.1429 |
| sp\_BLC | black cherry, share of basal area | percent | 5.4054 | 5.7325 | 3.0075 |
| SI | Site index, average of the trees used | ft at 50 yr | 59.6987 | 60.7062 | 64.5477 |
| A | A-line basal area at the average diameter | sq ft/ac | 111.6 | 110.007 | 116.019 |
| pct | Percent stocking | percent | 90.4208 | 109.783 | 95.5301 |
| B | B-line basal area at the average diameter | sq ft/ac | 65.4597 | 64.6236 | 67.7499 |
| rem | Basal area to remove to reach the B-line | sq ft/ac | 35.4494 | 56.1456 | 43.0834 |
| rempct | That removal as a percent of the stand | percent | 35.13 | 46.49 | 38.8723 |
| cr\_D | Dominant, basal area | sq ft/ac | 38.1818 | 33.8462 | 33.3333 |
| cr\_C | Codominant, basal area | sq ft/ac | 42.7273 | 68.4615 | 56.6667 |
| cr\_I | Intermediate, basal area | sq ft/ac | 16.3636 | 11.5385 | 15 |
| cr\_S | Suppressed, basal area | sq ft/ac | 3.6364 | 6.9231 | 5.8333 |
| crp\_D | Dominant, share of basal area | percent | 37.8378 | 28.0255 | 30.0752 |
| crp\_C | Codominant, share of basal area | percent | 42.3423 | 56.6879 | 51.1278 |
| crp\_I | Intermediate, share of basal area | percent | 16.2162 | 9.5541 | 13.5338 |
| crp\_S | Suppressed, share of basal area | percent | 3.6036 | 5.7325 | 5.2632 |
| IS | Intermediate plus suppressed | sq ft/ac | 20 | 18.4615 | 20.8333 |
| short | Still to come from codominants to reach the B-line | sq ft/ac | 15.4494 | 37.6841 | 22.2501 |
| resHi | Highest target residual for full marks | sq ft/ac | 80 | 80 | 83 |

**Sheet: Constants**

| Name | Value | Unit | Note |
|---|---|---|---|
| BAF | 10 | sq ft/ac per tree | Prism factor, crew tally instructions |
| Half\_sweep\_multiplier | 2 | times | A half circle samples half the area, so each tree counts twice |
| Limiting\_distance\_factor | 2.75 | ft per inch DBH | 10-factor prism; horizontal distance to the CENTER of the tree |
| BA\_constant | 0.0055 | sq ft per sq inch | Tree basal area = 0.005454 x DBH squared |
| Years\_to\_breast\_height | 4 | years | From the site index table heading: add 4 to a ring count at breast height |
| Allowable\_error | 15 | percent of mean | As in the 2025 homework |

**Sheet: Stand\_screen**

| Stand | Type (2026 notes) | Points swept | Basal area, sq ft/ac | Trees per acre | Average (quadratic mean) diameter, in | Oak A-line BA at that diameter | Oak B-line BA at that diameter | Percent stocked | BA above B-line, sq ft/ac | Sec 01 points worked | Sec 02 points worked | Sec 03 points worked | Open to section | Why used or not |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Red pine plantation | 10 | 180 | 189.415 | 13.1999 | not an oak stand | not an oak stand | not an oak stand | not an oak stand | 0 | 0 | 10 | 01 02 | Not used. The oak stocking chart and the red oak site index table do not fit it. |
| 2 | Oak, class stand | 10 | 102 | 138.977 | 11.6003 | 118.621 | 69.0605 | 85.9881 | 32.9395 | 5 | 5 | 0 | 03 | Not used. Crews from 01 and 02 worked it, and the 2025 key to it is in circulation. |
| 3 | Oak | 12 | 110.833 | 174.046 | 10.8055 | 116.019 | 67.7499 | 95.5301 | 43.0834 | 2 | 10 | 0 | 03 | SECTION 03. The only stand open to 03 that has something to thin. |
| 4 | Black ash on muck | 7 | 122.857 | 318.8 | 8.4059 | not an oak stand | not an oak stand | not an oak stand | not an oak stand | 0 | 0 | 7 | 01 02 | Not used. No red oak, and not an upland oak stand. |
| 5 | Oak, carried as even-aged | 11 | 93.6364 | 152.811 | 10.5995 | 115.298 | 67.3792 | 81.2122 | 26.2572 | 0 | 6 | 5 | 01 | Not used. Cores show two ages (about 37 and about 108 years in total) and every live tree is under 10 inches or over 13. An average diameter describes neither, so the chart and one thinning answer would mislead. |
| 6 | White, bur and red oak | 11 | 100.909 | 200.764 | 9.5999 | 111.6 | 65.4597 | 90.4208 | 35.4494 | 0 | 10 | 2 | 01 | SECTION 01. The only stand open to 01 that the oak tools fit. |
| 7 | Pin oak and red oak | 5 | 110 | 205.914 | 9.8968 | 112.787 | 66.0833 | 97.5287 | 43.9167 | 5 | 0 | 0 | 02 03 | Not used. Five of twelve points were swept, and there is one red oak core. |
| 8 | Sugar maple and basswood | 12 | 126.667 | 280.31 | 9.1024 | not an oak stand | not an oak stand | not an oak stand | not an oak stand | 0 | 0 | 12 | 01 02 | Not used. All-sized northern hardwoods; the oak chart does not apply. |
| 9 | Pin, red and white oak | 13 | 120.769 | 261.518 | 9.2017 | 110.007 | 64.6236 | 109.783 | 56.1456 | 11 | 0 | 2 | 02 | SECTION 02. The only stand open to 02 that the oak tools fit and that was cruised in full. |
| 10 | Red and white oak | 13 | 60.7692 | 82.8419 | 11.5974 | 118.612 | 69.0558 | 51.2338 | -8.2865 | 7 | 6 | 0 | 03 | Not used. The 2023 blowdown left it below the B-line. There is nothing to thin. |

**Sheet: Sec01\_Answers**

| ID | Part | Quantity | Value | Unit | Accept from | Accept to | How it is found |
|---|---|---|---|---|---|---|---|
| n | 1b | Points swept, with the empty point in | 11 | points | 11 | 11 | Count of points taken |
| trees | 1b | Live trees counted in | 106 | trees | 106 | 106 | Prism trees plus questionable trees that tape in |
| BA | 1b | Average basal area | 100.909 | sq ft/ac | 100.759 | 101.059 | Sum of point basal areas / points swept |
| SD | 2a | Standard deviation among points | 37.0012 | sq ft/ac | 36.7012 | 37.3012 | Sample standard deviation, n - 1 |
| SE | 2a | Standard error of the mean | 11.1563 | sq ft/ac | 11.0063 | 11.3063 | SD / square root of n |
| t | 2b | t for n - 1 degrees of freedom | 2.228 |   | 2.227 | 2.229 | From t\_95 |
| HW | 2b | Half-width of the 95 percent interval | 24.8562 | sq ft/ac | 24.4562 | 25.2562 | t x SE |
| CIlo | 2b | Interval, low end | 76.0529 | sq ft/ac | 75.5529 | 76.5529 | Mean - half-width |
| CIhi | 2b | Interval, high end | 125.765 | sq ft/ac | 125.265 | 126.265 | Mean + half-width |
| HWpct | 2b | Half-width as a percent of the mean | 24.6323 | percent | 24.1323 | 25.1323 | 100 x half-width / mean |
| CV | 2c | Coefficient of variation | 36.6679 | percent | 36.2679 | 37.0679 | 100 x SD / mean |
| n15raw | 2c | Points needed, before rounding up | 29.6633 | points | 29.0633 | 30.2633 | (t x CV / 15) squared |
| n15 | 2c | Points needed for 15 percent, in all | 30 | points | 30 | 30 | Round up |
| n\_it1 | 2c | Second pass, if the student looks t up again | 25 | points |   |   | Same formula with t for the first answer. Not asked for; accept |
| n\_it2 | 2c | Third pass | 26 | points |   |   | Not asked for; accept |
| TPA | 3a | Trees per acre | 200.764 | trees/ac | 198.764 | 202.764 | Sum of (BAF x sweep factor / tree BA) over trees in, / points swept |
| meanTreeBA | 3b | Basal area of the average tree | 0.5026 | sq ft | 0.4926 | 0.5126 | BA per acre / trees per acre |
| QMD | 3b | Average stand diameter (QMD) | 9.5999 | in | 9.4999 | 9.6999 | Square root of (average tree BA / 0.005454) |
| sp\_WHO | 3c | white oak, share of basal area | 40.5405 | percent | 39.9405 | 41.1405 | BA of the species / BA of all live trees in |
| sp\_BUO | 3c | bur oak, share of basal area | 28.8288 | percent | 28.2288 | 29.4288 | BA of the species / BA of all live trees in |
| sp\_NRO | 3c | northern red oak, share of basal area | 19.8198 | percent | 19.2198 | 20.4198 | BA of the species / BA of all live trees in |
| sp\_BLC | 3c | black cherry, share of basal area | 5.4054 | percent | 4.8054 | 6.0054 | BA of the species / BA of all live trees in |
| sp\_GRA | 3c | green ash, share of basal area | 4.5045 | percent | 3.9045 | 5.1045 | BA of the species / BA of all live trees in |
| sp\_BTA | 3c | bigtooth aspen, share of basal area | 0.9009 | percent | 0.3009 | 1.5009 | BA of the species / BA of all live trees in |
| age\_6-C2 | 4b | Core 6-C2, total age | 69 | years | 69 | 69 | Rings + 4 |
| SI\_6-C2 | 4b | Core 6-C2, site index | 60 | ft at 50 yr | 59 | 61 | Interpolated in the table for age, then height |
| age\_6-C3 | 4b | Core 6-C3, total age | 68 | years | 68 | 68 | Rings + 4 |
| SI\_6-C3 | 4b | Core 6-C3, site index | 57.5962 | ft at 50 yr | 56.5962 | 58.5962 | Interpolated in the table for age, then height |
| age\_6-C6 | 4b | Core 6-C6, total age | 70 | years | 70 | 70 | Rings + 4 |
| SI\_6-C6 | 4b | Core 6-C6, site index | 61.5 | ft at 50 yr | 60.5 | 62.5 | Interpolated in the table for age, then height |
| SI | 4b | Site index, average of the trees used | 59.6987 | ft at 50 yr | 58.6987 | 60.6987 | Mean of the three |
| A | 5a | A-line basal area at the average diameter | 111.6 | sq ft/ac | 110.6 | 112.6 | Interpolated in the stocking table |
| pct | 5a | Percent stocking | 90.4208 | percent | 88.4208 | 92.4208 | 100 x BA / A-line BA |
| B | 5b | B-line basal area at the average diameter | 65.4597 | sq ft/ac | 64.4597 | 66.4597 | Interpolated in the stocking table |
| rem | 5b | Basal area to remove to reach the B-line | 35.4494 | sq ft/ac | 33.9494 | 36.9494 | BA - B-line BA |
| rempct | 5b | That removal as a percent of the stand | 35.13 | percent | 33.63 | 36.63 | 100 x removal / BA |
| cr\_D | 5c | Dominant, basal area | 38.1818 | sq ft/ac | 37.9818 | 38.3818 | Sum for the crown class / points swept |
| cr\_C | 5c | Codominant, basal area | 42.7273 | sq ft/ac | 42.5273 | 42.9273 | Sum for the crown class / points swept |
| cr\_I | 5c | Intermediate, basal area | 16.3636 | sq ft/ac | 16.1636 | 16.5636 | Sum for the crown class / points swept |
| cr\_S | 5c | Suppressed, basal area | 3.6364 | sq ft/ac | 3.4364 | 3.8364 | Sum for the crown class / points swept |
| crp\_D | 5c | Dominant, share of basal area | 37.8378 | percent | 37.2378 | 38.4378 | 100 x class BA / BA |
| crp\_C | 5c | Codominant, share of basal area | 42.3423 | percent | 41.7423 | 42.9423 | 100 x class BA / BA |
| crp\_I | 5c | Intermediate, share of basal area | 16.2162 | percent | 15.6162 | 16.8162 | 100 x class BA / BA |
| crp\_S | 5c | Suppressed, share of basal area | 3.6036 | percent | 3.0036 | 4.2036 | 100 x class BA / BA |
| IS | 5d | Intermediate plus suppressed | 20 | sq ft/ac |   |   | For marking the prescription |
| short | 5d | Still to come from codominants to reach the B-line | 15.4494 | sq ft/ac |   |   | Removal - (intermediate + suppressed) |
| resHi | 5d | Highest target residual for full marks | 80 | sq ft/ac |   |   | B-line + 15, a marking judgment |
| chk | check | Right row of the Carried sheet agrees (should be 0) | 0 |   |   |   | Two separate calculations |

**Sheet: Sec01\_Slips**

| ID | Part | Slip | Wrong value | Right value | Inside accepted range? | Unit |
|---|---|---|---|---|---|---|
| SDp | 2a | Used the population formula (divided by n, not n - 1) | 35.2793 | 37.0012 |   | sq ft/ac |
| SEn | 2a | Divided SD by n, not by its square root | 3.3637 | 11.1563 |   | sq ft/ac |
| SEt | 2a | Divided SD by the square root of the tree count, not the point count | 3.5939 | 11.1563 |   | sq ft/ac |
| HWsd | 2b | Multiplied t by SD, not by SE | 82.4387 | 24.8562 |   | sq ft/ac |
| HWz | 2b | Used 1.96, not t | 21.8663 | 24.8562 |   | sq ft/ac |
| HWdf | 2b | Looked t up at n, not n - 1 | 24.555 | 24.8562 | yes | sq ft/ac |
| HW1 | 2b | Gave one standard error, no t | 11.1563 | 24.8562 |   | sq ft/ac |
| nsq | 2c | Did not square | 5.4464 | 30 |   | points |
| nnot | 2c | Left t out | 5.9757 | 30 |   | points |
| nz | 2c | Used 1.96, not t | 22.9563 | 30 |   | points |
| nsd | 2c | Used SD, not CV | 30.2051 | 30 |   | points |
| nse | 2c | Used SE as a percent of the mean, not CV | 2.6967 | 30 |   | points |
| nadd | 2c | Gave the extra points, not points in all | 19 | 30 |   | points |
| ndown | 2c | Rounded down | 29 | 30 |   | points |
| TPAar | 3a | Divided BA per acre by the basal area of a tree of simple-average DBH | 151.037 | 200.764 |   | trees/ac |
| TPAsum | 3a | Added the tree factors but did not divide by the number of points | 2208.4 | 200.764 |   | trees/ac |
| TPAh | 3a | Did not double the half-sweep trees here (though doubled in question 1) | 190.072 | 200.764 |   | trees/ac |
| TPAz | 3a | Divided by the points that had trees | 220.84 | 200.764 |   | trees/ac |
| TPAct | 3a | Gave the average number of trees tallied at a point | 9.6364 | 200.764 |   | trees/ac |
| Dar | 3b | Took the simple average of the DBHs on the tally | 11.0679 | 9.5999 |   | in |
| Dtq | 3b | Averaged the squared DBHs of the tally without weighting by tree factor | 11.515 | 9.5999 |   | in |
| Dwt | 3b | Weighted DBH by tree factor but did not square it | 9.1529 | 9.5999 |   | in |
| ct\_WHO | 3c | white oak: counted tally trees without doubling the half sweeps | 40.566 | 40.5405 | yes | percent |
| tp\_WHO | 3c | white oak: gave the share of trees per acre, not of basal area | 38.4976 | 40.5405 |   | percent |
| ct\_BUO | 3c | bur oak: counted tally trees without doubling the half sweeps | 28.3019 | 28.8288 | yes | percent |
| tp\_BUO | 3c | bur oak: gave the share of trees per acre, not of basal area | 27.5649 | 28.8288 |   | percent |
| ct\_NRO | 3c | northern red oak: counted tally trees without doubling the half sweeps | 19.8113 | 19.8198 | yes | percent |
| tp\_NRO | 3c | northern red oak: gave the share of trees per acre, not of basal area | 15.9292 | 19.8198 |   | percent |
| ct\_BLC | 3c | black cherry: counted tally trees without doubling the half sweeps | 5.6604 | 5.4054 | yes | percent |
| tp\_BLC | 3c | black cherry: gave the share of trees per acre, not of basal area | 9.5283 | 5.4054 |   | percent |
| ct\_GRA | 3c | green ash: counted tally trees without doubling the half sweeps | 4.717 | 4.5045 | yes | percent |
| tp\_GRA | 3c | green ash: gave the share of trees per acre, not of basal area | 8.1597 | 4.5045 |   | percent |
| ct\_BTA | 3c | bigtooth aspen: counted tally trees without doubling the half sweeps | 0.9434 | 0.9009 | yes | percent |
| tp\_BTA | 3c | bigtooth aspen: gave the share of trees per acre, not of basal area | 0.3203 | 0.9009 | yes | percent |
| no4\_6-C2 | 4b | Core 6-C2: did not add 4 years | 62 | 60 |   | ft at 50 yr |
| no4\_6-C3 | 4b | Core 6-C3: did not add 4 years | 59.5946 | 57.5962 |   | ft at 50 yr |
| no4\_6-C6 | 4b | Core 6-C6: did not add 4 years | 63.5 | 61.5 |   | ft at 50 yr |
| SIno4 | 4b | Did not add 4 years to the ring counts | 61.6982 | 59.6987 |   | ft at 50 yr |
| SIro | 4b | Averaged every red oak core, good or bad | 56.7751 | 59.6987 |   | ft at 50 yr |
| SIall | 4b | Averaged every core, all species | 54.003 | 59.6987 |   | ft at 50 yr |
| SI+6-C1 | 4b | Used core 6-C1 as well as the right three | 57.0468 | 59.6987 |   | ft at 50 yr |
| SI=6-C1 | 4b | Site index core 6-C1 gives by itself | 49.0909 | 59.6987 |   | ft at 50 yr |
| SI+6-C4 | 4b | Used core 6-C4 as well as the right three | 56.0377 | 59.6987 |   | ft at 50 yr |
| SI=6-C4 | 4b | Site index core 6-C4 gives by itself | 45.0545 | 59.6987 |   | ft at 50 yr |
| SI+6-C5 | 4b | Used core 6-C5 as well as the right three | 61.5709 | 59.6987 |   | ft at 50 yr |
| SI=6-C5 | 4b | Site index core 6-C5 gives by itself | 67.1875 | 59.6987 |   | ft at 50 yr |
| SI+6-C7 | 4b | Used core 6-C7 as well as the right three | 54.172 | 59.6987 |   | ft at 50 yr |
| SI=6-C7 | 4b | Site index core 6-C7 gives by itself | 37.5919 | 59.6987 |   | ft at 50 yr |
| Aar | 5a | Entered with the simple-average DBH | 116.917 | 111.6 |   | sq ft/ac |
| Par | 5a | Entered with the simple-average DBH | 86.308 | 90.4208 |   | percent |
| PB | 5a | Divided by the B-line, not the A-line | 154.155 | 90.4208 |   | percent |
| Bar | 5b | Entered with the simple-average DBH | 68.2087 | 65.4597 |   | sq ft/ac |
| Rar | 5b | Entered with the simple-average DBH | 32.7004 | 35.4494 |   | sq ft/ac |
| RAB | 5b | Took the B-line from the A-line, not from the stand | 46.1397 | 35.4494 |   | sq ft/ac |
| RA | 5b | Measured to the A-line, not the B-line (minus means below it) | -10.6904 | 35.4494 |   | sq ft/ac |
| RT | 5b | Read the trees-per-acre columns: trees to remove, not basal area | 69.6804 | 35.4494 |   | sq ft/ac |
| crh\_D | 5c | Dominant: did not double the half-sweep trees | 37.2727 | 38.1818 |   | sq ft/ac |
| crn\_D | 5c | Dominant: divided by the points that had trees | 42 | 38.1818 |   | sq ft/ac |
| crh\_C | 5c | Codominant: did not double the half-sweep trees | 40.9091 | 42.7273 |   | sq ft/ac |

… (5 more rows in the original file)

**Sheet: Sec01\_Carried**

| ID | Slip in question 1 | Points used | BA | SD | SE | t | 95% half-width | CI low | CI high | CV, % | Points needed, unrounded | Points needed | Trees per acre | Avg diameter (QMD), in | A-line BA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| right | Right answer | 11 | 100.909 | 37.0012 | 11.1563 | 2.228 | 24.8562 | 76.0529 | 125.765 | 36.6679 | 29.6633 | 30 | 200.764 | 9.5999 | 111.6 |
| tape | Compared the tape reading itself with the limiting distance (no slope correction, no half DBH) | 11 | 102.727 | 36.3568 | 10.962 | 2.228 | 24.4233 | 78.304 | 127.151 | 35.3916 | 27.6343 | 28 | 201.74 | 9.6625 | 111.85 |
| slope | Corrected the tape for slope but did not add half the DBH | 11 | 103.636 | 37.2217 | 11.2228 | 2.228 | 25.0043 | 78.632 | 128.641 | 35.9157 | 28.4587 | 29 | 202.757 | 9.6808 | 111.923 |
| half | Added half the DBH but did not correct for slope | 11 | 100 | 36.0555 | 10.8711 | 2.228 | 24.2209 | 75.7791 | 124.221 | 36.0555 | 28.6808 | 29 | 199.746 | 9.5808 | 111.523 |
| zero | Left the point with no trees out of the average | 10 | 111 | 16.6333 | 5.2599 | 2.262 | 11.8979 | 99.1021 | 122.898 | 14.985 | 5.1064 | 6 | 220.84 | 9.5999 | 111.6 |
| nodbl | Did not double the half-sweep points | 11 | 96.3636 | 40.0681 | 12.081 | 2.228 | 26.9165 | 69.4472 | 123.28 | 41.5801 | 38.1434 | 39 | 190.072 | 9.6414 | 111.766 |
| dead | Counted the standing dead trees | 11 | 102.727 | 37.9713 | 11.4488 | 2.228 | 25.5079 | 77.2194 | 128.235 | 36.9632 | 30.143 | 31 | 203.201 | 9.6277 | 111.711 |
| allin | Counted every questionable tree in | 11 | 104.546 | 38.043 | 11.4704 | 2.228 | 25.5561 | 78.9894 | 130.101 | 36.389 | 29.2138 | 30 | 204.298 | 9.6864 | 111.946 |
| allout | Left every questionable tree out | 11 | 99.0909 | 35.9039 | 10.8254 | 2.228 | 24.1191 | 74.9718 | 123.21 | 36.2333 | 28.9643 | 29 | 198.662 | 9.5632 | 111.453 |
| znd | Left out the point with no trees and did not double the half sweeps | 10 | 106 | 25.4733 | 8.0554 | 2.262 | 18.2212 | 87.7788 | 124.221 | 24.0314 | 13.1329 | 14 | 209.08 | 9.6414 | 111.766 |
| ztape | Left out the point with no trees and did not correct the tape | 10 | 113 | 13.3749 | 4.2295 | 2.262 | 9.5672 | 103.433 | 122.567 | 11.8362 | 3.1859 | 4 | 221.914 | 9.6625 | 111.85 |
| nt0 | Counted the point that was not taken as a zero | 12 | 92.5 | 45.7513 | 13.2073 | 2.201 | 29.0692 | 63.4308 | 121.569 | 49.4609 | 52.6722 | 53 | 184.033 | 9.5999 | 111.6 |

… (more columns in the original file)

**Sheet: Sec01\_Points**

| Point | Date | Sweep | Status | Slope\_pct | Aspect | Remarks | Trees\_in | BA\_right | BA\_tape | BA\_slope | BA\_half | BA\_zero | BA\_nodbl | BA\_dead | BA\_allin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6-01 | 2026-03-20 | F | taken | 5 | SW |   | 11 | 110 | 110 | 110 | 110 | 110 | 110 | 110 | 110 |
| 6-02 | 2026-03-20 | F | taken | 8 | SE |   | 9 | 90 | 90 | 90 | 90 | 90 | 90 | 90 | 90 |
| 6-03 | 2026-03-20 | F | taken | 15 | W |   | 12 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 |
| 6-04 | 2026-03-20 | H | taken | 3 | N | E line, neighbor field | 5 | 100 | 120 | 120 | 100 | 100 | 50 | 100 | 120 |
| 6-05 | 2026-03-20 | F | taken | 12 | SE |   | 10 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 6-06 | 2026-03-20 | F | taken | 7 | SE |   | 13 | 130 | 130 | 130 | 130 | 130 | 130 | 130 | 140 |
| 6-07 | 2026-03-20 | F | taken | 4 | SE | nothing in, blowdown gap | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 |
| 6-08 | 2026-03-20 | F | taken | 8 | W |   | 12 | 120 | 120 | 120 | 120 | 120 | 120 | 120 | 120 |
| 6-09 | 2026-03-20 |   | not taken |   |   | in the cattails, outside stand line. no sweep made |   |   |   |   |   |   |   |   |   |
| 6-10 | 2026-03-20 | F | taken | 4 | SE |   | 9 | 90 | 100 | 100 | 90 | 90 | 90 | 100 | 100 |
| 6-11 | 2026-03-20 | F | taken | 33 | N |   | 14 | 140 | 130 | 140 | 130 | 140 | 140 | 150 | 140 |
| 6-12 | 2026-03-20 | F | taken | 22 | NW |   | 11 | 110 | 110 | 110 | 110 | 110 | 110 | 110 | 110 |

… (more columns in the original file)

**Sheet: Sec01\_Trees**

| Point | Tree | Spp | DBH\_in | Status | Crown | Call | Tape\_ft | Tape\_slope\_pct | Remarks | Sweep | Tree\_BA\_sqft | Horizontal\_ft | To\_center\_ft | Limiting\_ft | Counts\_in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6-01 | 1 | GRA | 6.7 | L | I | I |   |   |   | F | 0.2448 |   |   |   | 1 |
| 6-01 | 2 | WHO | 11.9 | L | C | I |   |   |   | F | 0.7723 |   |   |   | 1 |
| 6-01 | 3 | WHO | 12.4 | L | D | ? | 32.6 | 5 |   | F | 0.8386 | 32.5593 | 33.076 | 34.1 | 1 |
| 6-01 | 4 | WHO | 16.3 | L | D | I |   |   | old fire scar | F | 1.4491 |   |   |   | 1 |
| 6-01 | 5 | BUO | 8.9 | L | C | I |   |   |   | F | 0.432 |   |   |   | 1 |
| 6-01 | 6 | NRO | 9.5 | L | C | I |   |   |   | F | 0.4922 |   |   |   | 1 |
| 6-01 | 7 | WHO | 12.8 | L | D | I |   |   |   | F | 0.8936 |   |   |   | 1 |
| 6-01 | 8 | BUO | 10.3 | L | C | I |   |   |   | F | 0.5786 |   |   |   | 1 |
| 6-01 | 9 | NRO | 10.7 | L | C | I |   |   |   | F | 0.6244 |   |   |   | 1 |
| 6-01 | 10 | BLC | 6.4 | L | I | I |   |   |   | F | 0.2234 |   |   |   | 1 |
| 6-01 | 11 | WHO | 13.3 | L | D | I |   |   |   | F | 0.9648 |   |   |   | 1 |
| 6-02 | 1 | WHO | 13 | L | D | I |   |   |   | F | 0.9217 |   |   |   | 1 |
| 6-02 | 2 | BUO | 19.7 | L | D | I |   |   |   | F | 2.1166 |   |   |   | 1 |
| 6-02 | 3 | BUO | 6.7 | L | I | I |   |   |   | F | 0.2448 |   |   |   | 1 |
| 6-02 | 4 | WHO | 17.8 | L | D | I |   |   |   | F | 1.728 |   |   |   | 1 |
| 6-02 | 5 | BUO | 7.2 | L | I | I |   |   |   | F | 0.2827 |   |   |   | 1 |
| 6-02 | 6 | NRO | 10.8 | L | C | I |   |   |   | F | 0.6362 |   |   |   | 1 |
| 6-02 | 7 | WHO | 10.7 | L | C | I |   |   |   | F | 0.6244 |   |   |   | 1 |
| 6-02 | 8 | BUO | 14.3 | L | D | I |   |   |   | F | 1.1153 |   |   |   | 1 |
| 6-02 | 9 | WHO | 7.9 | L | C | I |   |   |   | F | 0.3404 |   |   |   | 1 |
| 6-03 | 1 | WHO | 13.2 | L | D | I |   |   |   | F | 0.9503 |   |   |   | 1 |
| 6-03 | 2 | BUO | 15.8 | L | D | I |   |   |   | F | 1.3615 |   |   |   | 1 |
| 6-03 | 3 | WHO | 15.3 | L | D | I |   |   |   | F | 1.2767 |   |   |   | 1 |
| 6-03 | 4 | WHO | 7.5 | L | I | I |   |   |   | F | 0.3068 |   |   |   | 1 |
| 6-03 | 5 | NRO | 15.4 | L | D | I |   |   |   | F | 1.2935 |   |   |   | 1 |
| 6-03 | 6 | NRO | 13.1 | L | D | I |   |   |   | F | 0.936 |   |   |   | 1 |
| 6-03 | 7 | BUO | 17.3 | L | D | I |   |   |   | F | 1.6323 |   |   |   | 1 |
| 6-03 | 8 | NRO | 10.7 | L | C | I |   |   |   | F | 0.6244 |   |   |   | 1 |
| 6-03 | 9 | NRO | 9.9 | L | C | I |   |   |   | F | 0.5345 |   |   |   | 1 |
| 6-03 | 10 | BUO | 8.5 | L | C | I |   |   |   | F | 0.3941 |   |   |   | 1 |
| 6-03 | 11 | WHO | 9.4 | L | C | I |   |   |   | F | 0.4819 |   |   |   | 1 |
| 6-03 | 12 | WHO | 14.3 | L | D | I |   |   |   | F | 1.1153 |   |   |   | 1 |
| 6-04 | 1 | WHO | 7.7 | L | I | I |   |   |   | H | 0.3234 |   |   |   | 1 |
| 6-04 | 2 | NRO | 11.1 | L | C | I |   |   |   | H | 0.672 |   |   |   | 1 |
| 6-04 | 3 | BUO | 12.9 | L | D | I |   |   |   | H | 0.9076 |   |   |   | 1 |
| 6-04 | 4 | WHO | 10.7 | L | C | I |   |   |   | H | 0.6244 |   |   |   | 1 |
| 6-04 | 5 | BUO | 15.2 | L | D | ? | 41.5 | 3 |   | H | 1.2601 | 41.4813 | 42.1147 | 41.8 | 0 |
| 6-04 | 6 | BUO | 6.4 | L | I | I |   |   |   | H | 0.2234 |   |   |   | 1 |
| 6-05 | 1 | WHO | 15.2 | L | D | I |   |   |   | F | 1.2601 |   |   |   | 1 |
| 6-05 | 2 | WHO | 14.1 | L | D | I |   |   |   | F | 1.0843 |   |   |   | 1 |
| 6-05 | 3 | BUO | 11.5 | L | C | I |   |   | seam S side | F | 0.7213 |   |   |   | 1 |
| 6-05 | 4 | BUO | 12.5 | L | D | I |   |   |   | F | 0.8522 |   |   |   | 1 |
| 6-05 | 5 | NRO | 9.8 | L | C | I |   |   |   | F | 0.5238 |   |   |   | 1 |
| 6-05 | 6 | BTA | 16.1 | L | D | I |   |   |   | F | 1.4137 |   |   |   | 1 |
| 6-05 | 7 | BUO | 12.3 | L | C | I |   |   |   | F | 0.8251 |   |   |   | 1 |
| 6-05 | 8 | WHO | 7.8 | L | C | I |   |   |   | F | 0.3318 |   |   |   | 1 |
| 6-05 | 9 | WHO | 10.1 | L | C | I |   |   |   | F | 0.5564 |   |   |   | 1 |
| 6-05 | 10 | NRO | 15 | L | D | I |   |   |   | F | 1.2271 |   |   |   | 1 |
| 6-06 | 1 | WHO | 10.4 | L | C | I |   |   |   | F | 0.5899 |   |   |   | 1 |
| 6-06 | 2 | BLC | 9.5 | L | C | I |   |   |   | F | 0.4922 |   |   |   | 1 |
| 6-06 | 3 | WHO | 7.6 | L | C | I |   |   |   | F | 0.315 |   |   |   | 1 |
| 6-06 | 4 | NRO | 8.6 | L | C | I |   |   |   | F | 0.4034 |   |   |   | 1 |
| 6-06 | 5 | BLC | 5 | L | S | I |   |   |   | F | 0.1363 |   |   |   | 1 |
| 6-06 | 6 | WHO | 11.5 | L | D | I |   |   |   | F | 0.7213 |   |   |   | 1 |
| 6-06 | 7 | WHO | 5.5 | L | S | I |   |   |   | F | 0.165 |   |   |   | 1 |
| 6-06 | 8 | BUO | 15.4 | L | D | I |   |   |   | F | 1.2935 |   |   |   | 1 |
| 6-06 | 9 | NRO | 12.1 | L | C | I |   |   |   | F | 0.7985 |   |   |   | 1 |
| 6-06 | 10 | BUO | 12.5 | L | D | I |   |   |   | F | 0.8522 |   |   |   | 1 |
| 6-06 | 11 | BUO | 12.6 | L | D | I |   |   | hollow at base | F | 0.8659 |   |   |   | 1 |

… (52 more rows and more columns in the original file)

**Sheet: Sec01\_Cores**

| Core | Spp | DBH\_in | Crown | Total\_ht\_ft | Rings\_at\_BH | Core\_note | Use (1/0) | Reason | Total\_age | SI | SI\_without\_4yr | H\_SI45 | H\_SI50 | H\_SI55 | H\_SI60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6-C1 | WHO | 12.6 | C | 61 | 66 |   | 0 | White oak, not red oak | 70 | 49.0909 | 50.9434 | 56.5 | 62 | 67.3 | 72.5 |
| 6-C2 | NRO | 13.5 | D | 72 | 65 |   | 1 | Sound dominant or codominant red oak | 69 | 60 | 62 | 56.02 | 61.5 | 66.8 | 72 |
| 6-C3 | NRO | 12.1 | C | 69 | 64 |   | 1 | Sound dominant or codominant red oak | 68 | 57.5962 | 59.5946 | 55.54 | 61 | 66.3 | 71.5 |
| 6-C4 | BUO | 12.9 | C | 57 | 67 |   | 0 | Bur oak, not red oak | 71 | 45.0545 | 46.7831 | 56.94 | 62.44 | 67.76 | 72.96 |
| 6-C5 | NRO | 12.8 | C | 71 | 51 | hit rot, no pith | 0 | Hit rot, no pith: the count is short | 55 | 67.1875 | 70.2766 | 48.4 | 53.7 | 58.9 | 63.9 |
| 6-C6 | NRO | 12.6 | C | 74 | 66 |   | 1 | Sound dominant or codominant red oak | 70 | 61.5 | 63.5 | 56.5 | 62 | 67.3 | 72.5 |
| 6-C7 | NRO | 7.4 | I | 47 | 63 |   | 0 | Intermediate crown: has been held back by its neighbors | 67 | 37.5919 | 39.4259 | 55.06 | 60.5 | 65.8 | 71 |

… (more columns in the original file)

**Sheet: Sec02\_Answers**

| ID | Part | Quantity | Value | Unit | Accept from | Accept to | How it is found |
|---|---|---|---|---|---|---|---|
| n | 1b | Points swept, with the empty point in | 13 | points | 13 | 13 | Count of points taken |
| trees | 1b | Live trees counted in | 144 | trees | 144 | 144 | Prism trees plus questionable trees that tape in |
| BA | 1b | Average basal area | 120.769 | sq ft/ac | 120.619 | 120.919 | Sum of point basal areas / points swept |
| SD | 2a | Standard deviation among points | 38.829 | sq ft/ac | 38.529 | 39.129 | Sample standard deviation, n - 1 |
| SE | 2a | Standard error of the mean | 10.7692 | sq ft/ac | 10.6192 | 10.9192 | SD / square root of n |
| t | 2b | t for n - 1 degrees of freedom | 2.179 |   | 2.178 | 2.18 | From t\_95 |
| HW | 2b | Half-width of the 95 percent interval | 23.4662 | sq ft/ac | 23.0662 | 23.8662 | t x SE |
| CIlo | 2b | Interval, low end | 97.3031 | sq ft/ac | 96.8031 | 97.8031 | Mean - half-width |
| CIhi | 2b | Interval, high end | 144.235 | sq ft/ac | 143.735 | 144.735 | Mean + half-width |
| HWpct | 2b | Half-width as a percent of the mean | 19.4306 | percent | 18.9306 | 19.9306 | 100 x half-width / mean |
| CV | 2c | Coefficient of variation | 32.1514 | percent | 31.7514 | 32.5514 | 100 x SD / mean |
| n15raw | 2c | Points needed, before rounding up | 21.8138 | points | 21.2138 | 22.4138 | (t x CV / 15) squared |
| n15 | 2c | Points needed for 15 percent, in all | 22 | points | 22 | 22 | Round up |
| n\_it1 | 2c | Second pass, if the student looks t up again | 20 | points |   |   | Same formula with t for the first answer. Not asked for; accept |
| n\_it2 | 2c | Third pass | 21 | points |   |   | Not asked for; accept |
| TPA | 3a | Trees per acre | 261.518 | trees/ac | 259.518 | 263.518 | Sum of (BAF x sweep factor / tree BA) over trees in, / points swept |
| meanTreeBA | 3b | Basal area of the average tree | 0.4618 | sq ft | 0.4518 | 0.4718 | BA per acre / trees per acre |
| QMD | 3b | Average stand diameter (QMD) | 9.2017 | in | 9.1017 | 9.3017 | Square root of (average tree BA / 0.005454) |
| sp\_NPO | 3c | northern pin oak, share of basal area | 50.3185 | percent | 49.7185 | 50.9185 | BA of the species / BA of all live trees in |
| sp\_NRO | 3c | northern red oak, share of basal area | 31.8471 | percent | 31.2471 | 32.4471 | BA of the species / BA of all live trees in |
| sp\_WHO | 3c | white oak, share of basal area | 8.9172 | percent | 8.3172 | 9.5172 | BA of the species / BA of all live trees in |
| sp\_BLC | 3c | black cherry, share of basal area | 5.7325 | percent | 5.1325 | 6.3325 | BA of the species / BA of all live trees in |
| sp\_RDM | 3c | red maple, share of basal area | 3.1847 | percent | 2.5847 | 3.7847 | BA of the species / BA of all live trees in |
| age\_9-C2 | 4b | Core 9-C2, total age | 66 | years | 66 | 66 | Rings + 4 |
| SI\_9-C2 | 4b | Core 9-C2, site index | 62.5 | ft at 50 yr | 61.5 | 63.5 | Interpolated in the table for age, then height |
| age\_9-C3 | 4b | Core 9-C3, total age | 65 | years | 65 | 65 | Rings + 4 |
| SI\_9-C3 | 4b | Core 9-C3, site index | 59.0385 | ft at 50 yr | 58.0385 | 60.0385 | Interpolated in the table for age, then height |
| age\_9-C5 | 4b | Core 9-C5, total age | 64 | years | 64 | 64 | Rings + 4 |
| SI\_9-C5 | 4b | Core 9-C5, site index | 60.58 | ft at 50 yr | 59.58 | 61.58 | Interpolated in the table for age, then height |
| SI | 4b | Site index, average of the trees used | 60.7062 | ft at 50 yr | 59.7062 | 61.7062 | Mean of the three |
| A | 5a | A-line basal area at the average diameter | 110.007 | sq ft/ac | 109.007 | 111.007 | Interpolated in the stocking table |
| pct | 5a | Percent stocking | 109.783 | percent | 107.783 | 111.783 | 100 x BA / A-line BA |
| B | 5b | B-line basal area at the average diameter | 64.6236 | sq ft/ac | 63.6236 | 65.6236 | Interpolated in the stocking table |
| rem | 5b | Basal area to remove to reach the B-line | 56.1456 | sq ft/ac | 54.6456 | 57.6456 | BA - B-line BA |
| rempct | 5b | That removal as a percent of the stand | 46.49 | percent | 44.99 | 47.99 | 100 x removal / BA |
| cr\_D | 5c | Dominant, basal area | 33.8462 | sq ft/ac | 33.6462 | 34.0462 | Sum for the crown class / points swept |
| cr\_C | 5c | Codominant, basal area | 68.4615 | sq ft/ac | 68.2615 | 68.6615 | Sum for the crown class / points swept |
| cr\_I | 5c | Intermediate, basal area | 11.5385 | sq ft/ac | 11.3385 | 11.7385 | Sum for the crown class / points swept |
| cr\_S | 5c | Suppressed, basal area | 6.9231 | sq ft/ac | 6.7231 | 7.1231 | Sum for the crown class / points swept |
| crp\_D | 5c | Dominant, share of basal area | 28.0255 | percent | 27.4255 | 28.6255 | 100 x class BA / BA |
| crp\_C | 5c | Codominant, share of basal area | 56.6879 | percent | 56.0879 | 57.2879 | 100 x class BA / BA |
| crp\_I | 5c | Intermediate, share of basal area | 9.5541 | percent | 8.9541 | 10.1541 | 100 x class BA / BA |
| crp\_S | 5c | Suppressed, share of basal area | 5.7325 | percent | 5.1325 | 6.3325 | 100 x class BA / BA |
| IS | 5d | Intermediate plus suppressed | 18.4615 | sq ft/ac |   |   | For marking the prescription |
| short | 5d | Still to come from codominants to reach the B-line | 37.6841 | sq ft/ac |   |   | Removal - (intermediate + suppressed) |
| resHi | 5d | Highest target residual for full marks | 80 | sq ft/ac |   |   | B-line + 15, a marking judgment |
| chk | check | Right row of the Carried sheet agrees (should be 0) | 0 |   |   |   | Two separate calculations |

**Sheet: Sec02\_Slips**

| ID | Part | Slip | Wrong value | Right value | Inside accepted range? | Unit |
|---|---|---|---|---|---|---|
| SDp | 2a | Used the population formula (divided by n, not n - 1) | 37.3057 | 38.829 |   | sq ft/ac |
| SEn | 2a | Divided SD by n, not by its square root | 2.9868 | 10.7692 |   | sq ft/ac |
| SEt | 2a | Divided SD by the square root of the tree count, not the point count | 3.2358 | 10.7692 |   | sq ft/ac |
| HWsd | 2b | Multiplied t by SD, not by SE | 84.6084 | 23.4662 |   | sq ft/ac |
| HWz | 2b | Used 1.96, not t | 21.1077 | 23.4662 |   | sq ft/ac |
| HWdf | 2b | Looked t up at n, not n - 1 | 23.2615 | 23.4662 | yes | sq ft/ac |
| HW1 | 2b | Gave one standard error, no t | 10.7692 | 23.4662 |   | sq ft/ac |
| nsq | 2c | Did not square | 4.6705 | 22 |   | points |
| nnot | 2c | Left t out | 4.5943 | 22 |   | points |
| nz | 2c | Used 1.96, not t | 17.6494 | 22 |   | points |
| nsd | 2c | Used SD, not CV | 31.8159 | 22 |   | points |
| nse | 2c | Used SE as a percent of the mean, not CV | 1.678 | 22 |   | points |
| nadd | 2c | Gave the extra points, not points in all | 9 | 22 |   | points |
| ndown | 2c | Rounded down | 21 | 22 |   | points |
| TPAar | 3a | Divided BA per acre by the basal area of a tree of simple-average DBH | 204.59 | 261.518 |   | trees/ac |
| TPAsum | 3a | Added the tree factors but did not divide by the number of points | 3399.74 | 261.518 |   | trees/ac |
| TPAh | 3a | Did not double the half-sweep trees here (though doubled in question 1) | 235.372 | 261.518 |   | trees/ac |
| TPAz | 3a | Divided by the points that had trees | 283.312 | 261.518 |   | trees/ac |
| TPAct | 3a | Gave the average number of trees tallied at a point | 11.0769 | 261.518 |   | trees/ac |
| Dar | 3b | Took the simple average of the DBHs on the tally | 10.4035 | 9.2017 |   | in |
| Dtq | 3b | Averaged the squared DBHs of the tally without weighting by tree factor | 10.7862 | 9.2017 |   | in |
| Dwt | 3b | Weighted DBH by tree factor but did not square it | 8.8403 | 9.2017 |   | in |
| ct\_NPO | 3c | northern pin oak: counted tally trees without doubling the half sweeps | 50 | 50.3185 | yes | percent |
| tp\_NPO | 3c | northern pin oak: gave the share of trees per acre, not of basal area | 49.3203 | 50.3185 |   | percent |
| ct\_NRO | 3c | northern red oak: counted tally trees without doubling the half sweeps | 31.25 | 31.8471 | yes | percent |
| tp\_NRO | 3c | northern red oak: gave the share of trees per acre, not of basal area | 30.0979 | 31.8471 |   | percent |
| ct\_WHO | 3c | white oak: counted tally trees without doubling the half sweeps | 9.7222 | 8.9172 |   | percent |
| tp\_WHO | 3c | white oak: gave the share of trees per acre, not of basal area | 7.6944 | 8.9172 |   | percent |
| ct\_BLC | 3c | black cherry: counted tally trees without doubling the half sweeps | 5.5556 | 5.7325 | yes | percent |
| tp\_BLC | 3c | black cherry: gave the share of trees per acre, not of basal area | 8.7131 | 5.7325 |   | percent |
| ct\_RDM | 3c | red maple: counted tally trees without doubling the half sweeps | 3.4722 | 3.1847 | yes | percent |
| tp\_RDM | 3c | red maple: gave the share of trees per acre, not of basal area | 4.1742 | 3.1847 |   | percent |
| no4\_9-C2 | 4b | Core 9-C2: did not add 4 years | 64.74 | 62.5 |   | ft at 50 yr |
| no4\_9-C3 | 4b | Core 9-C3: did not add 4 years | 61.32 | 59.0385 |   | ft at 50 yr |
| no4\_9-C5 | 4b | Core 9-C5: did not add 4 years | 62.9 | 60.58 |   | ft at 50 yr |
| SIno4 | 4b | Did not add 4 years to the ring counts | 62.9867 | 60.7062 |   | ft at 50 yr |
| SIro | 4b | Averaged every red oak core, good or bad | 52.4612 | 60.7062 |   | ft at 50 yr |
| SIall | 4b | Averaged every core, all species | 52.051 | 60.7062 |   | ft at 50 yr |
| SI+9-C1 | 4b | Used core 9-C1 as well as the right three | 58.0296 | 60.7062 |   | ft at 50 yr |
| SI=9-C1 | 4b | Site index core 9-C1 gives by itself | 50 | 60.7062 |   | ft at 50 yr |
| SI+9-C4 | 4b | Used core 9-C4 as well as the right three | 55.0296 | 60.7062 |   | ft at 50 yr |
| SI=9-C4 | 4b | Site index core 9-C4 gives by itself | 38 | 60.7062 |   | ft at 50 yr |
| SI+9-C6 | 4b | Used core 9-C6 as well as the right three | 56.0765 | 60.7062 |   | ft at 50 yr |
| SI=9-C6 | 4b | Site index core 9-C6 gives by itself | 42.1875 | 60.7062 |   | ft at 50 yr |
| Aar | 5a | Entered with the simple-average DBH | 114.612 | 110.007 |   | sq ft/ac |
| Par | 5a | Entered with the simple-average DBH | 105.372 | 109.783 |   | percent |
| PB | 5a | Divided by the B-line, not the A-line | 186.881 | 109.783 |   | percent |
| Bar | 5b | Entered with the simple-average DBH | 67.0263 | 64.6236 |   | sq ft/ac |
| Rar | 5b | Entered with the simple-average DBH | 53.743 | 56.1456 |   | sq ft/ac |
| RAB | 5b | Took the B-line from the A-line, not from the stand | 45.3833 | 56.1456 |   | sq ft/ac |
| RA | 5b | Measured to the A-line, not the B-line (minus means below it) | 10.7623 | 56.1456 |   | sq ft/ac |
| RT | 5b | Read the trees-per-acre columns: trees to remove, not basal area | 120.999 | 56.1456 |   | sq ft/ac |
| crh\_D | 5c | Dominant: did not double the half-sweep trees | 31.5385 | 33.8462 |   | sq ft/ac |
| crn\_D | 5c | Dominant: divided by the points that had trees | 36.6667 | 33.8462 |   | sq ft/ac |
| crh\_C | 5c | Codominant: did not double the half-sweep trees | 63.8462 | 68.4615 |   | sq ft/ac |
| crn\_C | 5c | Codominant: divided by the points that had trees | 74.1667 | 68.4615 |   | sq ft/ac |
| crh\_I | 5c | Intermediate: did not double the half-sweep trees | 10 | 11.5385 |   | sq ft/ac |
| crn\_I | 5c | Intermediate: divided by the points that had trees | 12.5 | 11.5385 |   | sq ft/ac |
| crh\_S | 5c | Suppressed: did not double the half-sweep trees | 5.3846 | 6.9231 |   | sq ft/ac |

… (1 more rows in the original file)

… (15 more sheets in the original file: Sec02\_Carried, Sec02\_Points, Sec02\_Trees, Sec02\_Cores, Sec03\_Answers, Sec03\_Slips, Sec03\_Carried, Sec03\_Points, Sec03\_Trees, Sec03\_Cores, Stocking, Site\_index\_NRO, t\_95, All\_points, All\_trees)
