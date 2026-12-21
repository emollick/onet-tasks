# Calculate precast panel weights and lifting points

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architectural and Civil Drafters](../README.md) › everyday assignment for O\*NET task 21938

> **O\*NET task:** Calculate weights, volumes, and stress factors and their implications for technical aspects of designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out weight, center of gravity, stripping stress, lifting anchors and crane bay for ten precast wall panel types, and issue them as a handling schedule. |
|:---|:---|
| Employer (invented) | Snapper Creek Prestress Company, Miami, FL |
| To hand over | Excel workbook: one-page handling schedule with live calculation tabs |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#job-25-118-coral-way**  
> Monday, January 12, 2026
>
> **Linda Moore** (Drafting Supervisor) 8:14 AM  
> Morning. The shape drawings for Coral Way are done and I need the handling calcs on all ten marks, P101 to P110. Please make up the piece weight and handling schedule for the job, per DS-07.
>
> **Linda Moore** 8:16 AM  
> In the folder: shape drawings PS-01 to PS-09 (PDF, and one DXF with the same nine sheets), John's panel list with the mixes and cast-in hardware, DS-07, and the current anchor stock sheet. P103 and P107 were revised last Thursday. What's in the folder is the latest.
>
> **Tuan Petrov** (Production Manager, Medley) 8:31 AM  
> What I need from it: how many picks on each panel, which anchor and where, and which bay. Bay 2 is tight through March, so only send me the marks that really can't go in Bay 1. Also total yards by mix for the batch plant.
>
> **Christina Esposito** (Precast Engineering) 8:40 AM  
> I'm checking this one. Please leave the formulas live so I can follow each mark from the dimensions to the weight, CG, stress and anchor load. If a mark has to go to 8 picks or needs something other than the usual two-anchor erection rig, show me the number that forced it.
>
> **Linda Moore** 8:47 AM  
> So, one Excel workbook:
> - Schedule on the first tab, set up to print on one 11x17 sheet. That page goes to Tuan's floor and to the erector, so keep it readable by itself.
> - Calcs on the tabs behind it.
>
> Name it 25-118_handling_schedule.xlsx. I need it by end of day Wednesday so Christina has Thursday to check. P101 pours February 9 and the anchors go on the piece tickets before that.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [25-118\_panel\_list.xlsx](inputs/25-118_panel_list.xlsx) · Excel workbook, 9 KB
- [25-118\_panel\_shapes.dxf](inputs/25-118_panel_shapes.dxf) · CAD drawing (DXF), 263 KB
- [25-118\_panel\_shapes.pdf](inputs/25-118_panel_shapes.pdf) · PDF, 1.5 MB
- [DS-07\_handling\_calcs\_rev6.pdf](inputs/DS-07_handling_calcs_rev6.pdf) · PDF, 8 KB
- [anchor\_stock\_sheet\_2025-11.pdf](inputs/anchor_stock_sheet_2025-11.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [25-118\_handling\_schedule.xlsx](output/25-118_handling_schedule.xlsx) · Excel workbook, 118 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Linda, the handling schedule is ready for Christina to check. The first tab prints on one 11x17 sheet, with the calcs on the tabs behind it. All formulas are live, and each mark keeps the same column through the weight, stripping and erection tabs. My volumes match the DXF on all ten marks.
>
> **For Tuan**
> - **Bay 2:** only P101 (8 pieces, first pour February 9). Its hook load is 30,497 lb against 30,000.
> - **Bay 1:** everything else. P107 is close at 29,197 lb, so nothing can be added to it.
> - **Concrete:** A-50 is 169.27 cu yd and L-50 is 27.50 cu yd, 196.77 total, with no waste added.
> - **Anchors:** stock covers the job, going by the November 3 counts.
> - **Measuring x:** it runs from the left end seen from the outside face. In the form, with the back face up and the top edge away from you, measure from the right. This matters most on P103, P104, P105 and P109.
>
> **For Christina: what forced the exceptions**
>
> | Mark | Result | Number that forced it |
> |---|---|---|
> | P101 | 8 picks | 4 picks give 412 psi against 274 allowed, and 8,053 lb per pick against 5,800 |
> | P101 | 4 erection anchors on rolling blocks | Two anchors take 14,867 lb each on slings, or 12,875 on a spreader, against 12,000 |
> | P107 | 8 picks | 354 psi against 274, and 7,678 lb per pick against 5,800 |
> | P107 | Spreader beam | 12,285 lb per anchor on slings against 12,000; EA-8 doesn't fit below the cornice |
> | P110 | 8 picks | 306 psi against 274 at standard spacing; moving picks clear of the louver raises it to 519 |
>
> P104 and P105 hang 2.2° out of plumb and need a leveling line.
>
> **Please confirm these calls, Christina. DS-07 doesn't settle them:**
> 1. **P106 erection anchors:** I moved them 18" outboard of the strip picks. At standard spacing the 18" long EA-8 would run into the FA-3. EA-6 is just short, at 10,200 lb capacity with the lightweight factor against a 10,377 lb load.
> 2. **P104/P105 return:** I gave it the same pick clearance as a haunch.
> 3. **P109 picks:** I moved them down, off the reveal and clear of the sloped edge. Section depth is taken at the right-hand picks, which gives 216 psi. Using the 7'-6" end instead gives 233 psi, which still passes.
> 4. **P108 erection anchors:** they sit at both the minimum corner distance and the minimum spacing, so there is no room to shift them.
>
> The other assumptions are at the bottom of the Basis tab. The schedule is marked "For check", and the prepared-by and checked-by lines are blank for you to fill in.
>
> The file is `output/25-118_handling_schedule.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dimensions, weights, lifting points, anchors and crane bays agree with the drawings and company rules, and the formulas are live for the checker. The one wrong background sentence about P109 changes nothing, because the scheduled locations are correct.
- **Nothing** (counts). Dimensions, weights, lifting points, anchors and crane bays agree with the drawings and company rules, and the calculations are live for the engineer's check. One background note misdescribes how a panel's points moved, but the scheduled locations are correct.
- **Nothing**. The weights, lifting points, anchors and crane bays follow the drawings and company rules, and the front sheet prints clearly on one page. The one loosely worded background note changes no location or number anyone will use.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A background note says avoiding the grooves moved panel P109's lifting points down. Only the upper pair moved down, about 7 inches; the lower pair moved up about 7 inches. The locations given on the schedule are correct. *(wording)*

The verdict: The weights, balance points, lifting anchors, crane bays and concrete totals are right for all ten panels, with live formulas and a one-page schedule that stands alone. The only fault is a background note misdescribing how one panel's lifting points were shifted.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The one-page schedule gives correct picks, anchors, bays and forcing numbers for all ten panels, backed by live formulas and pick-by-pick clearance checks. | All ten panels are worked correctly with live formulas, and the one-page schedule prints the number that forced each unusual lift. | Every panel's weight, lifting points, anchors and crane bay are right, and live formulas show the exact number behind each unusual rig. |
| What holds it back | The printed schedule is dense with small remarks text, and one background note misdescribes which way P109's lower picks moved. | The schedule page is dense with small type, and one background note misdescribes which way P109's lower picks moved. | The schedule sheet is dense with small remarks, and one background note misstates which way P109's lower lifting points moved. |
| Why this grade | Weights, lifting points, anchors and crane bays are right for every panel, and only the one panel that must use the busy bay goes there. The checker can trace each number. The only slip is a harmless note. | Weights, lifting points, anchors and crane bays are right, including the tricky panels. The checker can trace every figure, and the floor gets a usable page with sketches, stock counts and warnings. Only a trivial note is wrong. | It gives the plant, the erector and the checking engineer what each asked for, with no mistake that matters. It adds pick sketches, anchor stock counts and a left/right warning that most drafters would leave out. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Dimensions, weights, lifting points, anchors and crane bays agree with the drawings and the company's rules. The only slip is a note describing which way P109's lower lifting points moved; the scheduled positions people will use are right.
- **Nothing** (counts). Dimensions, weights, lifting points, anchors and crane bays agree with the drawings and company standard. The one slip is a loose description of how panel P109's points moved; the scheduled positions are right, so nobody would act differently.
- **Nothing**. Weights, lifting points, anchors and crane bays follow the company standard and drawings where I checked. The one confirmed slip is a note misdescribing how P109's points moved; the scheduled locations are right, so nobody would act differently.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message and the Basis tab say the lifting points on panel P109 were moved down. Only the upper row moved down, about 7 inches; the lower row moved up about 7 inches to clear the sloped edge. The scheduled locations are correct. *(wording)*

The verdict: The schedule is sound: weights, lifting points, anchors, crane bays and concrete totals all match the drawings and the plant's standard, with live formulas and clear reasons for exceptions. The only flaw is a note misdescribing which way one panel's lifting points moved.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | Every panel traces through live formulas from dimensions to weight, stress, anchor and crane bay, with the number that forced each exception shown. | All ten panels are worked correctly with live formulas, and the exact number behind every eight-pick, Bay 2 or special-rigging decision is shown. | All ten panels get correct weights, picks, anchors and bays through live, traceable formulas, with the number that forced each exception shown. |
| What holds it back | The note on P109 says the lifting points moved down when the lower row actually moved up, and the one-page schedule is dense. | The one-page schedule is dense with small print, and the note on how P109's lifting points moved is only half right. | The printed schedule is dense with small remarks, and the note on P109 wrongly says all its lifting points moved down. |
| Why this grade | All ten panels are worked correctly to the company standard, and only one truly needs the busy crane bay. The floor sheet stands alone, and unclear points are flagged for the checker. The only slip is harmless wording. | Weights, lifting points, anchors and crane bays are right for all ten panels. The checker can trace every figure, the floor gets one usable page, and the judgment calls are openly flagged. Only a harmless wording slip was found. | Close testing found no error that matters. It catches the hard cases, such as the one panel needing the tight bay, checks every anchor clearance, and gives floor and checker what each asked for. Most professionals would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Volumes, CG x/y/z, hardware and piece weights reworked for all ten marks from PS-01 to PS-09 (including Rev 1 of P103 and P107) and the panel list: all match.
- DXF outlines read directly and compared with the typed dimensions and volumes: they match, as the message claims.
- Stripping factors, Q, 4-pick and 8-pick moments, section widths, stresses and allowables (including lambda 0.85 on P106) reworked per DS-07 sections 4 to 6: they match.
- Face anchor choice, line loads, hook loads and bays: match. Only P101 goes over 30,000 lb (30,497); P107 is 29,197.
- Erection loads, the order of rigging options, EA size and fit (P107 cornice depth, P106 x 0.85), corner, spacing and opening limits, and lean: match DS-07 section 8 and the anchor sheet.
- Pick clearances to edges, openings, haunches, returns and the P109 sloped edge: all meet the anchor sheet minimums.
- Concrete by mix (169.27 / 27.50 / 196.77 cu yd), total weight and anchor counts against stock: correct.
- Recalculated the workbook: no errors, and results match the saved values. The only differences are blank unused cells saved as 0, which clear when Excel opens the file.
- Schedule tab renders on one 11x17 landscape page. Text is readable and the sketches show the correct hand and pick positions.
- Message figures checked against the workbook: all agree, except the description of how the P109 picks were moved.

Inspector 2:

- Took off volumes, weights and CG for all ten marks from PS-01 to PS-09 and the hardware list: all match. Totals agree at 169.27 cu yd A-50, 27.50 cu yd L-50 and 779,250 lb. The Rev 1 door and cornice dimensions are used.
- Compared the DXF outlines with the dimensions typed on Weight\_CG, including the haunch and cornice sections: they agree.
- Worked out the stripping factor F, Q, line loads and hook loads independently: all match. Only P101 goes over Bay 1 (30,497 lb); P107 is 29,197 lb.
- Checked bending stress by DS-07 section 6 for the 4-pick trials and the 8-pick layouts: 412, 354 and 306 psi on 4 picks force 8 picks on P101, P107 and P110. P110's 519 psi alternative and P109's 233 psi alternative also check.
- Checked every pick against edges, openings, haunches, returns, the sloped edge and the CG: all meet the anchor sheet minimums.
- Checked erection anchors for load, capacity, lightweight factor, thickness over anchor length, corner distance, spacing, rigging order and lean: all match DS-07 section 8 and the stock sheet.
- Checked anchor quantities (FA 56/208/24, EA 56/52/12), stock numbers, on-hand counts, piece counts, mixes and pour dates against inputs: correct.
- Recalculated the workbook and changed some dimensions: formulas are live, carry through to the Schedule, and give no errors.
- Looked at the printed Schedule and calc pages: the Schedule fits one 11x17 sheet and is legible, and the sketches match the tabulated picks.
- Checked the message's figures against the workbook: they agree, except for how the P109 pick move is described.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Weight each (concrete at mix unit weight plus cast-in hardware), lb: P101 21,460; P102 15,840; P103 9,800; P104 and P105 10,040; P106 14,980 (lightweight, 120 pcf, two haunches); P107 17,730 (cornice 3,981); P108 8,830; P109 11,880; P110 12,320. All 52 pieces: about 779,250 lb.
   - The work **agrees**
2. Concrete volume: A-50 169.27 cu yd and L-50 27.50 cu yd. Each, cu yd: P101 5.28, P102 3.89, P103 2.40, P104/P105 2.46, P106 4.58, P107 4.35, P108 2.17, P109 2.92, P110 3.02.
   - The work **agrees**
3. CG in inches (x left, y lowest point, z outside face): P101 180/57/3; P102 144/66.75/3; P103 81.25/70.25/3; P104 81.75/57/5.25 and P105 62.25/57/5.25 (mirrored in x); P106 180/36/4.25; P107 156/50.25/1; P108 27/156/3; P109 102.75/67.25/3; P110 144/60/3. Within 1/4 in of rounding.
   - The work **agrees**
4. P101, P107 and P110 need 8 picks; the other seven work on 4. Four-point stress is about 412, 354 and 306 psi against 274 psi allowable (5 x sqrt 3000); on 8 picks long-way stress falls to about 104, 89 and 77 psi (P110 short way governs at about 184). P101 and P107 also exceed every face anchor that fits 6 in on 4 picks.
   - The work **agrees**
5. Governing 4-point stress, psi, approximate and varying slightly with pick positions: P102 252, P103 240, P104/P105 103, P108 219, P109 232, all under 274; P106 196 under 233 (lambda 0.85).
   - The work **differs, and the work is right**: P109 shows 216 using depth at the outer picks, as DS-07 6.5 allows; 233 is also shown. Others match.
6. Stripping anchors (line load per pick, lb): P101 FA-2 (4,027); P102 FA-2 (5,488); P103 FA-2 (3,677); P104/P105 FA-2 (4,346); P106 FA-3 (5,621 against 6,800 lightweight); P107 FA-2 (3,839); P108 FA-1 (3,058); P109 FA-2 (4,803); P110 FA-1 (2,312). Picks on P102, P103, P106, P107, P108 and P110 shift from standard spacing to keep edge, opening or corner distance.
   - The work **agrees**
7. Only P101 goes to Bay 2: 1.3 x 21,459 + 2,600 = 30,497 lb, over 30,000. P107 stays in Bay 1 at 29,197 lb. All others are at or under about 21,300 lb.
   - The work **agrees**
8. Erection: two anchors at 60 degrees for all but P101 and P107. P101 needs four EA-4 (two at 60 give 14,867 lb, spreader 12,875, both over the 12,000 that fits 6 in; four give 7,434). P107 needs two EA-6 on a spreader beam (12,285 at 60, 10,639 vertical). EA-4: P103, P104, P105, P108. EA-6: P102, P109, P110. EA-8: P106 (10,377 is over the EA-6 lightweight value of 10,200). P104 and P105 lean about 2.15 degrees and need a leveling line; P106 about 0.45; P107 zero with anchors on the CG line.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
