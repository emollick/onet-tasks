# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CNC1\_gradebook\_spring26.xlsx

[Open the file](output/CNC1_gradebook_spring26.xlsx) · Excel workbook, 10 KB

**Sheet: Projects**

| CNC Milling I   Spring 2026   Projects out of 100 |   |   |   |   |   |
|---|---|---|---|---|---|
| Student | School | P-1 Square a block | P-2 Bolt pattern | P-3 Slotted plate | P-4 Clamp base |
| Justin Brooks | Archwood HS | 81 | 74 | 66 | INC |
| Elizabeth Cooper | St. Clair Prep | 93 | 90 | 92 | 89 |
| Hannah Crabtree | St. Clair Prep | 98 | 96 | 97 | 73 |
| Madison Ellis | Archwood HS | 90 | 87 | 89 | 92 |
| Austin Hernandez | St. Clair Prep | 84 | 79 | 81 | 88 |
| Bernice Ortiz | Archwood HS | 72 | 70 | 76 | 83 |
| Daniel Warren | Archwood HS | 88 | 94 | 91 | 97 |

**Sheet: P-4**

| P-4 Clamp Base  WR-104 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Student | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | S1 Zero | S2 Work-holding | S3 Tool list | S4 Order and checks | C1 Start, changes, end |
| Points | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 6 | 4 | 4 | 10 |
| Justin Brooks | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 3 | 6 | 4 | 4 | INC |
| Elizabeth Cooper | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 6 | 6 | 4 | 4 | 5 |
| Hannah Crabtree | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 3 | 4 | 4 | 10 |
| Madison Ellis | 2 | 1 | 2 | 2 | 2 | 2 | 0 | 2 | 2 | 2 | 6 | 6 | 4 | 2 | 10 |
| Austin Hernandez | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 6 | 2 | 0 | 10 |
| Bernice Ortiz | 2 | 2 | 2 | 1 | 1 | 2 | 2 | 1 | 0 | 2 | 6 | 6 | 4 | 2 | 10 |
| Daniel Warren | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 6 | 6 | 4 | 2 | 10 |

… (more columns in the original file)

## Homework\_due\_Mar25.docx

[Open the file](output/Homework_due_Mar25.docx) · Word document, 37 KB

**CNC I Homework: What will happen?**

Name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Due Wednesday, March 25

**Fix your mill card now: 1/4-20 tap at 600 RPM is F 30.0, not 20.0.**

[TABLE]

[TABLE]

[TABLE]

[TABLE]

| **5. First part.** Your first WR-104 is still in the vise. Name three things to measure. |              |                         |
|------------------------------------------------------------------------------------------|--------------|-------------------------|
| Feature and size on the print                                                            | Measure with | Smallest and largest OK |
|                                                                                          |              |                         |
|                                                                                          |              |                         |
|                                                                                          |              |                         |

## Homework\_due\_Mar25\_ANSWERS.docx

[Open the file](output/Homework_due_Mar25_ANSWERS.docx) · Word document, 38 KB

**ANSWERS. CNC I Homework: What will happen?**

Instructor copy. Home Friday, March 20. Due Wednesday, March 25. Look for the reason, not only the number.

**1. Vise. Parallels and jaw height have to clear the cut.**

a\) 1.125 + .950 - 1.735 = **.340** above the jaws.

b\) The cut is .400 deep, so the end mill goes **.060 into the vise jaws**.

c\) **1-1/4, 1-3/8 or 1-1/2.** Accept any of them with the arithmetic. 1-3/8 is the best all-around pick.

| **Parallels** | **Top above jaws** | **Clear under the cut** | **Grip (needs .200)** |
|---------------|--------------------|-------------------------|-----------------------|
| 1-1/4         | .465               | .065                    | .485                  |
| 1-3/8         | .590               | .190                    | .360                  |
| 1-1/2         | .715               | .315                    | .235                  |
| 1-5/8         | .840               | .440                    | .110, not enough      |

**2. Code. I is from the tool to the center, and G91 stays on until G90.**

a\) The tool is at X1.3, so I.3 puts the center at **X1.6 Y1.** The pocket is cut .600 too far right. It should say **G03 I-.3**

b\) G91 is still on, and the tool is over X1. Y1., so it goes to **X4. Y2.**, not X3. Y1. The line is missing **G90**.

**3. Offset. The D value is the full cutter diameter on our mills.**

a\) **.375**

b\) With .1875 the mill holds the center only .09375 off the line. The cutter’s real radius is .1875. It cuts .09375 too far in on each side: 2.000 - .1875 = **1.8125** (1.812 or 1.813 is fine). Scrap.

**4. Drill and tap. Go past the bottom by the length of the point, and check the feed against the threads.**

a\) Point = .3 x .3125 = .094. Full diameter gets to .550 - .094 = **.456**, not through. Z should be at least **-.594**. Anything from about Z-.60 to Z-.69 is fine.

b\) 400 / 16 = **F25.** At F20 the feed and the threads do not match, and the tap also runs into the cone left at the bottom of the hole. **Torn threads or a broken tap.** Full credit for F25 and either result.

**5. First part. Any three, with a tool that can really measure it. Limits are from the print.**

| **Feature**           | **Measure with**        | **Smallest and largest OK** |
|-----------------------|-------------------------|-----------------------------|
| Boss length 3.500     | Micrometer              | 3.495 to 3.505              |
| Boss width 2.500      | Micrometer              | 2.495 to 2.505              |
| Boss height .250      | Depth mic               | .245 to .255                |
| Pocket diameter 1.500 | Inside mic or bore gage | 1.495 to 1.505              |
| Pocket depth .375     | Depth mic               | .370 to .380                |
| Four 1/4-20 threads   | Go / no-go gage         | Go goes in, no-go does not  |

**Why these five.** Most of the plain speeds and feeds were right. What stopped programs was pieces that did not agree: parallels and cut depth, D and the control, drill depth and plate, mill card and threads. Four of seven left the first-part checks blank, and three put the card’s wrong tap feed in their programs.

## P4\_feedback\_sheets.docx

[Open the file](output/P4_feedback_sheets.docx) · Word document, 40 KB

**Justin Brooks** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late  | Total /100 |
|---------------|-----------|-------------|-------|------------|
| **19**        | **17**    | **INC**     | **0** | **INC**    |

**What you got right.** Your worksheet is strong. Using 4 in place of 3.82 is a fair shortcut and stays inside 5 percent. The 1-3/8 parallels and .440 are right, the tool list is complete, and you wrote down first-part checks, which most of the class skipped.

**What to fix**

| **Two different zeros. Setup sheet, work zero (-3).** Your sheet says front left corner and finished top. The program runs from the center of the blank and the bottom of the part. Look at **N15**, **N30** and **N900** to **N915**. With your setup, where would those holes land?         |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Program: INC.** That is not a zero. It means the grade waits until we sit down and you walk me through the program. Start with the zero, **N95** to **N130**, and what **M97 P900** does. Also, S1528 and S4584 are not the speeds on your worksheet. Be ready to show me how you got them. |
| **Worksheet Q9 (-1).** G41 is right. Going clockwise, are the corners G02 or G03?                                                                                                                                                                                                             |

**Do next.** See me in class Friday so we can set a time. Bring your setup sheet and scratch work. You do not run Monday until this is done. It has to be settled by Friday, April 10. Before March 27 is better, because progress grades go out that day. A corrected setup sheet by March 27 earns back 1.5.

**Elizabeth Cooper** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late  | Total /100 |
|---------------|-----------|-------------|-------|------------|
| **19**        | **20**    | **50**      | **0** | **89**     |

**What you got right.** Full marks on the setup sheet. The 1-1/2 parallels still leave .235 of grip, and your first-part checks are real ones. The face, the two-pass outside shape, the drill depth and all four hole positions are right.

**What to fix**

| **Pocket (-5).** Look at **N250 G03 I.5**. I is measured from where the tool is to the center of the circle. The tool is at X2.5, so I.5 puts the center at X3. The pocket would break out the right side of the boss. Which way is X2. from X2.5? |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Worksheet Q10 (-1).** Same slip. Your points are right, I is not. Start at X3.75. Which way is the center, X3.5?                                                                                                                                 |
| **Spot drill start (-5).** There is no G90 after **N265 G91 G28 Z0.** The mill is still in G91, so **N275 X.75 Y.75** means “move over that much from here.” The holes never get spotted. Compare **N65** and **N70**. What goes after **N265**?   |
| **Tap feed, no points off.** The mill card is wrong. 1/4-20 at 600 RPM is 600 / 20 = F30., not F20. You used the card like you were told. Change **N395** before you run.                                                                          |

**Do next.** Fix **N250**, the missing G90 and **N395**, then bring me the program to sign. You can run Monday once I have signed it. Corrected program by Friday, March 27 earns back 5, for a 94.

**Hannah Crabtree** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late  | Total /100 |
|---------------|-----------|-------------|-------|------------|
| **20**        | **17**    | **36**      | **0** | **73**     |

**What you got right.** Worksheet is 20 out of 20. Your program is clean. Every line makes the print, and by itself it adds up to the full 60. You have F30. on the tap, which is right even though the mill card says 20.

**What to fix**

| **Parallels. Setup sheet (-3).** 1-1/8 is too short for this part. Finished top above the jaws is 1.125 + .750 - 1.735 = .140. Your outside cut at **N190** goes to **Z-.25**. That is .110 into the vise jaws, on both sides.       |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Crash cap (-24).** A program that would hit the vise with the setup sheet that came with it stops at 36 out of 60. That is the rule in the packet, and it is the whole reason for this score. The program itself needs no changes. |

**Do next.** Pick parallels from the mill card that put the finished top more than .250 above the jaws and still leave .200 of grip. 1-3/8 does it. Change the parallels and the stock above the jaws on your setup sheet, show me the arithmetic, and I can sign it for Monday. Corrected sheet by Friday, March 27 earns back 13.5, for an 86.5.

**Madison Ellis** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late  | Total /100 |
|---------------|-----------|-------------|-------|------------|
| **17**        | **18**    | **57**      | **0** | **92**     |

**What you got right.** Your face, outside shape, pocket and spot drill all make the print. Every tool starts and leaves safely. Zero and parallels are right, and your arc on Q10 is right. You caught the 6000 RPM limit on Q8.

**What to fix**

| **Drill depth, worksheet Q7 (-2).** In your T4 line, **Z-.75** gets only the tip of the drill to the bottom. The point is .3 x diameter long. How deep for a full-size hole? (Not charged again in the program.) |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Tap depth, program (-3).** In your T5 line, **Z-.75** stops at the bottom face, and the end of a tap is tapered. Go past the bottom. How far?                                                                  |
| **First-part checks, setup sheet (-2).** Blank. What will you measure before you unclamp, and with what?                                                                                                         |
| **Worksheet Q2 (-1).** You used 4 teeth. Check the Teeth column on the mill card.                                                                                                                                |
| **Look again, no points off.** In T4, **X3.52**. Compare it with the hole positions at the top of your setup sheet.                                                                                              |
| **Look again, no points off.** Worksheet Q3. Compare your answer with the work you wrote beside it.                                                                                                              |
| **Tap feed, no points off.** The mill card is wrong. 600 / 20 = F30., not F20. Change your T5 line.                                                                                                              |

**Do next.** Fix T4, T5 and the checks, and get my signature. Then you can run Monday. Fixes turned in by Tuesday, April 7 earn back 2.5, for a 94.5. Your homework is due Friday, March 27.

**Austin Hernandez** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late   | Total /100 |
|---------------|-----------|-------------|--------|------------|
| **19**        | **14**    | **60**      | **-5** | **88**     |

**What you got right.** Every line of your program is right. The drill at Z-.85 clears the point, and all four holes are in the right place for all three tools. Zero and parallels are right too. (Late -5: your last piece came in March 16, one class day after the due date.)

**What to fix**

| **Setup sheet, D02 .2500 (-2).** Setting 40 on our mills is DIAMETER. With .2500 the mill thinks T2 is a 1/4 inch cutter and cuts .125 too far in on every side. The boss comes out 3.250 x 2.250. What should D02 be? |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Setup sheet, order and checks (-4).** Both columns are blank. List your six operations, then what you will measure on the first part and with what.                                                                  |
| **Worksheet Q3 (-1).** You used 300 SFM. That is the HSS row. T2 is carbide. Your program is slow but safe, so it was not charged again.                                                                               |
| **Tap feed, no points off.** The mill card is wrong. 1/4-20 at 600 RPM is 600 / 20 = F30., not F20. You used the card like you were told. Change your T5 line before you run.                                          |

**Do next.** Fix D02, the two blank columns and the tap feed, and get my signature. Then you can run Monday. Corrected setup sheet by Friday, March 27 earns back 3, for a 91.

**Bernice Ortiz** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late    | Total /100 |
|---------------|-----------|-------------|---------|------------|
| **15**        | **18**    | **60**      | **-10** | **83**     |

**What you got right.** Your program makes the part just as you wrote it. You went counterclockwise with G42 and G03, and those go together. You worked out your own tap feed, S500 F25., and it is right. The mill card’s 1/4-20 feed is not. (Late -10: your last piece came in March 17, two class days after the due date.)

**What to fix**

| **First-part checks. Setup sheet (-2).** Blank. What will you measure before you unclamp, and with what?                                                                           |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Worksheet Q4 and Q5 (-2).** Wrong numbers off the card. How many teeth on T2? What is the diameter of a No. 7 drill? Your program is slow but safe, so it was not charged again. |
| **Worksheet Q8 (-1).** You put 12224 RPM. What is the fastest our mills turn?                                                                                                      |
| **Worksheet Q9 (-2).** The question says clockwise. Your answers are for the other way around. Going clockwise, which side is the cutter on?                                       |

**Do next.** Fill in the checks before Monday. You are first up on Mill 2. Corrected setup sheet by Friday, March 27 earns back 1, for an 84.

**Daniel Warren** P-4 Clamp Base

| Worksheet /20 | Setup /20 | Program /60 | Late  | Total /100 |
|---------------|-----------|-------------|-------|------------|
| **19**        | **18**    | **60**      | **0** | **97**     |

**What you got right.** Your program makes the part just as you wrote it. You worked out the tool-center path with no comp, and X-1.6661 Y1.1661 at the chamfers is right on. Zero at the center and the bottom is stated on the sheet and used all the way through. F30. on the tap is right. The mill card says 20, and the card is wrong.

**What to fix**

| **First-part checks. Setup sheet (-2).** Blank. What will you measure before you unclamp, with what, and what numbers are OK on the print?                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Worksheet Q8 (-1).** You dropped to 6000 RPM, which is right. Then you figured the feed with 12224. How fast is the spindle really turning? What feed goes with that? |

**Do next.** Fill in the checks before Monday. You are first up on Mill 1. Your zero is different from everybody else’s, so set G54 and check it yourself before you start. Corrected setup sheet by Friday, March 27 earns back 1, for a 98.

## Reply\_to\_Rosemary.docx

[Open the file](output/Reply_to_Rosemary.docx) · Word document, 37 KB

Rosemary,

**We have two ready, not seven.** Daniel and Bernice can run Monday as turned in. Their setup sheets still need the instructor’s signature on paper first. Hannah, Austin, Elizabeth and Madison can run once their fixes are in and signed. Justin doesn’t run yet. With two mills and one operator each, the Fund will see two students cutting at 10, at most. The rest will be proving programs and measuring. I would not promise all six parts by 11:45.

**Before Monday, please:**

1\. **Have the mill cards corrected.** The card says F20 for the 1/4-20 tap at 600 RPM. It should be F30. F20 can break taps. Larry’s key has the same error. Three students copied it, and I took no points off.

2\. **Give them the lab PCs Friday morning** for fixes. Most have no computer at home.

3\. **Help me get Justin 20 minutes Friday.** The program matches Daniel’s line for line, came in the night after Daniel’s, and doesn’t fit Justin’s own setup sheet. There may be an explanation. I entered it INC, not a zero, and neither student’s sheet mentions the match. It must be settled by April 10, before Larry is back. Archwood gets progress grades March 27.

**Good to know:**

Hannah’s 73 will surprise people. The program is right, but the setup puts the cutter into the vise, and the packet caps that. A corrected sheet by March 27 makes it 86.5.

Madison has no late points, per her plan. Her homework is due Friday the 27th and her fixes April 7. Her feedback sheet says so; please don’t announce it. Every student’s sheet is in the same large print, so hers doesn’t stand out.

Print the feedback one-sided. The homework answers are a separate file so they don’t go home. Visitors need safety glasses past the yellow line.

## Run\_list\_Mon\_Mar23.pdf

[Open the file](output/Run_list_Mon_Mar23.pdf) · PDF, 35 KB

```
P-4 CLAMP BASE RUN LIST    Monday, March 23
Last column is your zero (X Y, then Z) and your parallels. They are not all the same. Set G54 fresh for every part.
RUNS AS WRITTEN
1st, Mill 1
Daniel W.
Good as turned in. Write in your first-part checks.
Center of blank, top of
parallels. 1-3/8 parallels.
1st, Mill 2
Bernice O.
Good as turned in. Write in your first-part checks.
Front left, finished top.
1-3/8 parallels.
RUNS ONCE IT IS FIXED AND SIGNED AGAIN
2nd, Mill 2
Hannah C.
Setup sheet: 1-3/8 parallels, not 1-1/8. Stock above
jaws .440.
Front left, finished top.
1-3/8 parallels.
2nd, Mill 1
Austin H.
D02, sheet and control: .5000, not .2500. Tap line: F30.
Setup sheet: fill in order and checks.
Front left, finished top.
1-3/8 parallels.
3rd, Mill 1
Elizabeth C.
N250: change the sign of I so the pocket centers on X2.
Y1.5. After N265: add G90. N395: F30.
Front left, finished top.
1-1/2 parallels.
3rd, Mill 2
Madison E.
T4: drill deeper so the full diameter comes through
(Z-.81 to Z-.90), and check the second hole’s X against
the setup sheet. T5: tap past the bottom (about Z-.95),
F30. Setup sheet: fill in checks.
Front left, finished top.
1-3/8 parallels.
NOT YET
Bench
Justin B.
The setup sheet and the program use different zeros.
Sit down with the instructor first.
MILL CARD IS WRONG: 1/4-20 tap at 600 RPM is F30., not F20.
Nobody presses start without a signed setup sheet at the mill. Graphics first. Then one inch above the part. Then
single block at 25 percent rapid for the first pass of each tool. One operator at the control. Safety glasses past the
yellow line, visitors too.
```
