# Check a drill jig tool drawing

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 1483

> **O\*NET task:** Evaluate tool drawing designs by measuring drawing dimensions and comparing with original specifications for form and function using engineering skills.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Measure a contractor's drill jig drawing, compare it with the tool specification and part drawing, and return a completed check record and marked-up print. |
|:---|:---|
| Employer (invented) | Atlantic Intercity Passenger Rail Corporation, Washington, DC |
| To hand over | Excel check record and marked-up PDF check print |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **35 minutes**, so 93.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ME-2026-4417**  
> **Queue:** Tool Engineering, Washington DC  
> **Opened by:** Wanda Meyer, Tool Engineering Supervisor (wmeyer@aiprc-rail.com)  
> **Assigned to:** Marvin Jones  
> **Opened:** Mon 11/09/2026   **Needed:** Thu 11/12/2026, noon  
> **Subject:** Check T-26118 drill jig drawing, Rev A
>
> Hi Marvin,
>
> The Kessler-Boyd drawing for the caliper plate drill jig finally landed (T-26118, two sheets, Rev A). Could you give it the full check before anybody cuts steel? Measure it up from the DXFs, compare it with our TDS and the part drawing, and also look at it as a tool: will it load, locate and drill a good plate. Otis already has the 4140 on the rack and is itching to start, so he has asked me twice. Sorry, I know Wednesday is the holiday.
>
> What I need back:
>
> 1. The TDC-7 check record, filled in all the way through with your disposition (.xlsx, use the blank attached. Add or delete rows as you need).
> 2. The check print, both sheets, marked up in red the usual way (.pdf, one file).
>
> Both go straight to William Davis at Kessler-Boyd, and he'll be working from them without us in the room, so for anything that's wrong tell him what it should be. Please put down the good dimensions too and not only the bad ones. Diane signs behind me and she likes to see that everything got looked at.
>
> Oh, and the part drawing is Rev D, that's current, I checked with Diane this morning. Same for ME-STD-114, Rev F is the live one. The bushing table is on the back page.
>
> No need to redraw anything, the fixes are his to make. Just leave both files on the ticket when you're done.
>
> Thanks so much!  
> Wanda
>
> **Attachments**
> - T-26118_SHT1_REVA.dxf
> - T-26118_SHT2_REVA.dxf
> - T-26118_REVA_PLOT.pdf
> - TDS-26-118_Tool_Design_Spec.docx
> - D-41207_REV_D.pdf
> - ME-STD-114_Tool_Drawing_Check.pdf
> - TDC-7_T-26118_check_record.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D-41207\_REV\_D.pdf](inputs/D-41207_REV_D.pdf) · PDF, 272 KB
- [ME-STD-114\_Tool\_Drawing\_Check.pdf](inputs/ME-STD-114_Tool_Drawing_Check.pdf) · PDF, 59 KB
- [T-26118\_REVA\_PLOT.pdf](inputs/T-26118_REVA_PLOT.pdf) · PDF, 735 KB
- [T-26118\_SHT1\_REVA.dxf](inputs/T-26118_SHT1_REVA.dxf) · CAD drawing (DXF), 87 KB
- [T-26118\_SHT2\_REVA.dxf](inputs/T-26118_SHT2_REVA.dxf) · CAD drawing (DXF), 97 KB
- [TDC-7\_T-26118\_check\_record.xlsx](inputs/TDC-7_T-26118_check_record.xlsx) · Excel workbook, 8 KB
- [TDS-26-118\_Tool\_Design\_Spec.docx](inputs/TDS-26-118_Tool_Design_Spec.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T-26118\_REVA\_CHECK\_PRINT.pdf](output/T-26118_REVA_CHECK_PRINT.pdf) · PDF, 746 KB
- [TDC-7\_T-26118\_check\_record.xlsx](output/TDC-7_T-26118_check_record.xlsx) · Excel workbook, 18 KB

T-26118\_REVA\_CHECK\_PRINT.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-26118_REVA_CHECK_PRINT.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="T-26118_REVA_CHECK_PRINT.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Wanda, T-26118 Rev A comes back **RETURN FOR REVISION**. Please ask Otis to hold off, because a tool built from this drawing would scrap plates. The check record and the marked check print are ready for William Davis.
>
> The record has 60 lines: 46 good, 4 comments and 10 to correct. Those 10 lines cover nine problems:
>
> | Item | What's wrong | What it should be |
> |---|---|---|
> | 3 | A3 is .0625 off in the DXF; the hole table is right | Move the geometry to Y -2.7500 |
> | 6 | B2 is at X 2.7350 in both the table and the DXF | X 2.3750 per D-41207 Rev D |
> | 7, 8 | C1 and C2 are called out to three places, which allows ±.005 | Four places, to hold our .001 |
> | 24 | A1-A4 bushing holes are .0010 small, so the press is too tight | 1.3765/1.3760 |
> | 28 | The plug reaches only .375 into the bore; the TDS wants .50 min | Plug 1.125 long below the shoulder, not .875 |
> | 31 | The diamond pin is turned 90° the wrong way | Lands square to the line from D1 to E1 |
> | 39 | B bushings are ordered with a .5156 bore; a 17/32 drill won't go in | P-56-16-.5312 |
> | 43 | Plug hardness is 48-52 HRC | 58-62 HRC |
> | 56 | The stamping note leaves out the drill sizes | 25/32, 17/32 and 5/16 beside the bushings |
>
> The diamond pin is the easiest to miss. As drawn, some good plates won't load, and the A holes could land about .016 out against ±.010. Turned the right way, the worst case is about .008, not counting drill runout.
>
> **Otis's stock:** the 4140 grade, 1.00 thickness and 14.50 x 9.00 outline all checked good, so his material is right. Nothing should be bored or ordered until Rev B has been rechecked; the record lists what to look at again.
>
> **Before you send it:**
> - **Date:** I dated both files 11/12/2026, the day they're due. Change it if they're signed another day.
> - **Plug length:** 1.125 is my pick. Anything from 1.01 to 1.37 meets the TDS.
> - **Comments:** I marked the incomplete buying details for the rest buttons, handles and screws as comments, not rejections. If you or Diane read TDS 6.2 more strictly, change items 45 and 46 to R. The disposition stays the same.
> - **Supervisor review:** I left this blank for you.
>
> The record is set to print on 11x17.
>
> Files are in /work/output:
> - TDC-7_T-26118_check_record.xlsx
> - T-26118_REVA_CHECK_PRINT.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It catches the serious drawing errors, gives the designer the right value for each, and correctly sends the drawing back. The two known faults would not change what he does, since he is told to fix the comments too.
- **Nothing** (the middle answer). Every serious drawing error is caught, with the right value given on both the form and the marked print. The two known faults change neither the fixes requested nor the decision to return the drawing.
- **Nothing**. It catches the faults that would scrap the jig, gives the right correction for each, and returns the drawing. The miscoded parts-list lines and optimistic accuracy figure change nothing the designer must do.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. In item 31's calculation and remarks, add the part's dowel hole tolerance, restate the turned-pin worst case as about .0127, and say it exceeds the .010 allowed.
- **20 minutes** (counts). In item 31 of the record, rework both hole-error sums with the dowel hole's ±.003 tolerance, giving about .0127 once turned, and state that this exceeds the .010 allowed.
- **20 minutes**. In line 31, rework both worst-case figures with the part's ±.003 dowel hole tolerance (turned pin .0127, as drawn about .021) and state plainly that .010 can be exceeded.

**Confirmed mistakes**

Mistakes that matter:

1. The record says that once the diamond pin is turned, the worst A hole is .008 inch out, inside the .010 allowed. It leaves out the part's own dowel hole tolerance without saying so; with it, the worst case is about .0127. *(reasoning or advice)*

Slips that would do no harm:

1. Incomplete parts-list entries for the rest buttons, handles and screws are coded as optional comments. The specification requires entries complete enough to buy from, so both lines should be coded must-fix, making 12 must-fix items and 2 comments. *(reasoning or advice)*

The verdict: A thorough, accurate check that finds every serious fault in the jig drawing, gives the designer the right value for each, and correctly returns it. Its worst-case hole error after the pin fix is understated, and two parts-list faults are graded too leniently.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the hidden faults, such as the misplaced A3 geometry and the wrongly turned diamond pin, and gives the designer exact corrected values. | It catches the hidden faults, including the shifted hole, transposed dimension, short plug and wrongly turned pin, and gives the exact correction for each. | It catches the faults that would scrap the jig, including the wrongly turned diamond pin and misdrawn A3 hole, and gives exact corrected values. |
| What holds it back | It claims the worst A hole is .008 out after the pin fix, without saying the part's own dowel hole tolerance is left out. | It says the worst hole error after the pin fix is .008 inch, without disclosing that the part's dowel hole tolerance was left out. | It says the worst A hole will be .008 out after the fix, without saying the part's dowel hole tolerance was left out. |
| Why this grade | Every serious drawing fault is found, with a usable fix on both the form and the marked print, and good dimensions are recorded too. One overstated accuracy figure and two soft codings do not change the corrections or the disposition. | All the serious drawing faults are found, with clear fixes on a matching record and marked print. The optimistic error figure and two lenient codes do not change the corrections or the decision to return the drawing. | All the serious drawing faults are found, with a clear fix for each, and the good dimensions are recorded too. The overstated accuracy figure and two items coded too leniently do not change what the designer must do. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It catches the drawing's serious errors, gives the designer the right value for each, and correctly sends it back. The optimistic accuracy figure for the corrected pin is a side remark; the pin correction and decision stay the same.
- **Nothing** (the middle answer). The drawing's real errors are caught, with correct fixes given and good dimensions recorded. One supporting error estimate is too optimistic, but the pin correction, the other fixes and the decision to return the drawing stay the same.
- **Nothing**. Every real drawing error is caught, with the right value given on both the record and the marked print. The understated worst-case hole error is a side remark; it changes neither the pin correction nor the decision to return the drawing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Recalculate item 31's hole errors including the dowel hole's ±.003, correct the record and message, and tell Wanda the corrected jig can still exceed ±.010, for engineering to resolve.
- **35 minutes** (counts). Recalculate the worst hole error including the dowel hole tolerance, correct check line 31 and the message, and warn Wanda that even the corrected pin can exceed ±.010.
- **35 minutes**. Recalculate the hole error including the dowel hole's ±.003, correct both figures in record item 31 and the message, and tell Wanda the corrected jig can still exceed ±.010.

### Confirmed mistakes

Mistakes that matter:

1. The record and message say that with the diamond pin corrected, the worst A hole is about .008 inch out. That ignores the ±.003 allowed on the plate's dowel hole, which turns the jig. The true worst case is about .013, beyond the ±.010 limit. *(reasoning or advice)*

The verdict: A thorough, dependable check: it finds every serious fault in the jig drawing, gives the right correction for each, and rightly returns it for revision. Its one real error is understating how far holes could drift once the locating pin is corrected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the hidden faults, including the wrongly turned diamond pin, and gives the designer an exact corrected value for each one. | Catches the wrong geometry, fits, part number and reversed diamond pin, and gives the designer an exact corrected value for each. | It finds the faults that would scrap plates, including the wrongly turned diamond pin, and gives the designer an exact corrected value for each. |
| What holds it back | It says the corrected jig's worst A hole is .008 inch out, leaving out dowel hole tolerance that pushes it past the limit. | It says the corrected jig holds A holes within about .008 inch, leaving out dowel-hole tolerance that pushes the true worst case past the limit. | It says the corrected jig holds the A holes within about .008 inch, ignoring the dowel hole tolerance that pushes the worst case past the limit. |
| Why this grade | Every serious drawing fault is caught, with the right fix stated on both the form and the marked print. One supporting accuracy estimate is too optimistic, but no correction or the decision to return the drawing changes. | It finds the serious faults, including subtle ones many checkers would miss, and records the good dimensions too. The designer can work from it alone. One accuracy estimate is too optimistic, but every correction still stands. | Every correction the designer needs is right, with good dimensions recorded and both sheets clearly marked. One supporting accuracy estimate is too optimistic, but it changes no correction, and most checkers would not have calculated it. |

<details>
<summary>1 report that did not hold when checked</summary>

- The incomplete B/M entries for the rest button, handle and screw are coded C (comment). Under ME-STD-114 section 4 a line that does not meet the TDS is R, so these should be R. The message does disclose the choice, and the disposition does not change.
  - Dropped: Judgement call: quantity, main sizes and hardness are given. The missing values are supplied, and the message openly offers R as the stricter reading.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Measured every hole center and diameter on both DXFs from D1: the record's values match, including A3 at Y -2.6875 and B2 at X 2.7350. Only those two are off.
- Compared the hole table with D-41207 Rev D: B2 should be 2.375, and all the other basics agree.
- Recalculated all press and slip fits at limits against the TDS and ME-STD-114 Table 1: the record is right, including the A1-A4 holes .0010 small.
- Reworked plug and pin engagement, lead, chip clearance, rest button bearing and handle and bushing clearances: all figures agree.
- Checked the diamond pin geometry: lands are drawn at 16.39/196.39 deg, on the D1-E1 line, so the 90 deg correction and the .0048 float are right.
- Reworked the A-hole position stack in item 31: .008 reproduces only if the E1 location tolerance is left out. With it, the result is about .0127.
- Checked the B/M, bushing part numbers, hardness and marking note against the TDS: the wrong B bushing bore, the plug hardness and the missing drill sizes are all caught correctly.
- Calculated the weight: 39.3 lb as drawn, about 39.8 lb with the longer plug, which agrees.
- Counted the result codes: 46 A, 4 C, 10 R, 60 lines. The formula and the disposition are consistent.
- Looked at both check print sheets: balloons, red corrections and ticks sit at the right features, match the record and are legible.

Inspector 2:

- Pulled every circle center and diameter from both DXFs, taken from D1. A3 is at Y -2.6875 and B2 at X 2.7350; all others match the record.
- Compared the tool hole table with D-41207 Rev D and the title block tolerances. B2 is wrong, and C1 and C2 are only three-place; items 6, 7 and 8 are right.
- Recalculated all press fits and locating clearances at both limits against Table 1 and the TDS. All agree; the A1-A4 holes are .0010 small, as item 24 says.
- Recalculated engagement, pin lead, chip clearance, rest button clearances and handle clearances. All agree: plug .375, pin .250, C1 to handle 1.031, F2 to chamfer .155.
- Worked out the diamond pin from the DXF. The lands are centered on the 16.39° D1-E1 line, so 90° out is right. Float is .0048 when turned, and the red sketch is correct.
- Reworked the A-hole error stack. The record's .016 and .008 reproduce only if the part's E1 location tolerance is left out.
- Recalculated the weight at .284 lb per cubic inch: about 39.3 lb, and about 39.8 lb with the longer plug. Agrees.
- Checked B/M part numbers, hardness, quantities and notes against the TDS. The errors at items 39, 43 and 56 are correctly caught.
- Counted the results: 46 A, 4 C, 10 R, 60 lines. Every R and C item has a balloon on the check print.
- Looked at both check print sheets and all four record pages. Marks are legible and sit at the right features.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Disposition is RETURN FOR REVISION, because there are several R items (ME-STD-114 section 5).
   - The work **agrees**
2. Hole locations: A3 callout (5.5000, -2.7500) matches the part, but DXF geometry on both sheets is at Y -2.6875, off .0625. B2 is called out and drawn at X 2.7350; the part drawing needs 2.3750 (transposed digits), off .3600. All other bushing and locator centers measure correct.
   - The work **agrees**
3. C1 and C2 are dimensioned to three places, so the title block gives them +/-.005; TDS 3.4 requires +/-.001. Call out -3.2500 / 3.2500 and -1.2500 / 3.2500.
   - The work **agrees**
4. A1-A4 bushing holes are 1.3755/1.3750. With a 1.3772/1.3768 body, interference is .0013 to .0022 against .0003 to .0012 allowed. Hole should be 1.3765/1.3760 per Table 1. The B and C bushing holes are correct.
   - The work **agrees**
5. Plug engagement: .875 protrusion less .500 rest height gives .375 in bore D1, against .50 min, .88 max. Protrusion must be 1.00 to 1.38 nominal, less tolerance (about 1.125 is suitable). Pin engagement is .250 and plug lead is .125, both acceptable; a longer plug increases the lead.
   - The work **agrees**
6. Diamond pin is turned 90 degrees wrong on both sheets: its lands lie on the line of centers (16.4 degrees from X) so it fixes center distance and not rotation. The lands must be perpendicular to the line from D1 to E1. As drawn the free play along the line is about .001, against E1 location tolerance of +/-.003 in X and Y.
   - The work **agrees**
7. Bill of material: item 5 is P-56-16-.5156 (33/64) and should be P-56-16-.5312 for the 17/32 tap drill. Item 2 plug is 48-52 HRC and should be 58-62 HRC. Stamping note 8 leaves out the drill size at each bushing (TDS 5.1).
   - The work **agrees**
8. Acceptable checks: plug to bore .0005-.0030, pin to hole .0020-.0035, plug shank interference .0005-.0015, pin shank .0005-.0013, rest shank .0005-.0013, chip clearance .500, calculated weight about 39 lb against 39 lb stated and 45 lb max.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
