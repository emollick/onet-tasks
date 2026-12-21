# Write operation sheets for a drive shaft

[All jobs](../../../README.md) › [Production](../../README.md) › [Multiple Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 10208

> **O\*NET task:** Read blueprints or job orders to determine product specifications and tooling instructions and to plan operational sequences.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a shaft drawing and job order, then plan the full machining sequence, with sketched operation sheets and a tool pull list for the shop floor. |
|:---|:---|
| Employer (invented) | Centropolis Packaging Machinery, Inc., Kansas City, MO |
| To hand over | Excel workbook of route sheet, operation sheets with sketches, and tool and gage pull list |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **27 minutes**, so 97.2% of a person's time is saved (three judges: 25 minutes, 27 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEETING NOTES: CELL 4 PRODUCTION PLANNING**  
> Centropolis Packaging Machinery, Inc., Plant 1, Kansas City, MO  
> Tuesday, March 10, 2026, 1:00 p.m.
>
> **Present:** D. Bishop, R. Contreras, G. Begay, J. Fowler, L. Garcia, O. Rogers, J. Bowman
>
> **Item 3. Job 26-0318, head drive shaft 41-20867 Rev C, 24 pieces**
>
> The shaft was purchased until the end of last year and is now to be made in Cell 4. There is no routing on file. The job is released Monday, March 16.
>
> **Action: G. Begay**
>
> Please prepare the complete operation sheets for this shaft on form MF-207, from bar stock through final inspection and delivery to the stockroom. The set is to include:
>
> 1. The route sheet, with material and start quantity filled in.
> 2. An operation sheet for each operation, with a sketch for every lathe, mill and grinder setup.
> 3. The tool and gage pull list.
>
> Points agreed in the meeting:
>
> - The cell will run from these sheets, so each one is to carry the sizes to be held at that operation.
> - J. Bowman will write the hardening purchase order directly from your outside-processing sheet. It must state everything the supplier needs.
> - O. Rogers will pull tools from your list on Friday afternoon.
> - Programs, speeds and feeds are being handled separately on the setup cards. Please leave them off.
> - Scheduling will add hours later.
>
> Please return one Excel workbook, named `MF-207_41-20867_RevC.xlsx`, with each sheet set to print on letter paper for the job folder. It is due to R. Contreras, with a copy to me, by noon on Friday, March 13. He will check and sign it before release.
>
> **Attached:** job order 26-0318, drawing 41-20867 Rev C, Cell 4 machine list, Crib 4 stock list, bar rack list, shop practice SP-112 Rev D, blank form MF-207.
>
> Diane Bishop  
> Manufacturing Engineering Manager  
> dbishop@centropolispkg.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [41-20867\_RevC\_drawing.pdf](inputs/41-20867_RevC_drawing.pdf) · PDF, 14 KB
- [Cell4\_machine\_list\_2026-03-02.xlsx](inputs/Cell4_machine_list_2026-03-02.xlsx) · Excel workbook, 7 KB
- [Crib4\_stock\_list\_2026-03-09.xlsx](inputs/Crib4_stock_list_2026-03-09.xlsx) · Excel workbook, 10 KB
- [Job\_Order\_26-0318.pdf](inputs/Job_Order_26-0318.pdf) · PDF, 4 KB
- [MF-207\_Operation\_Sheet\_blank.xlsx](inputs/MF-207_Operation_Sheet_blank.xlsx) · Excel workbook, 10 KB
- [SP-112\_RevD\_Planning\_Practice.docx](inputs/SP-112_RevD_Planning_Practice.docx) · Word document, 39 KB
- [bar\_stock\_rack\_2026-03-09.csv](inputs/bar_stock_rack_2026-03-09.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MF-207\_41-20867\_RevC.xlsx](output/MF-207_41-20867_RevC.xlsx) · Excel workbook, 1.3 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** R. Contreras  **Copy:** D. Bishop  
> **Job 26-0318, shaft 41-20867 Rev C: operation sheets for check and signature**
>
> The MF-207 workbook is ready: route sheet, 14 operation sheets (Op 010 to 140), and the tool and gage pull list. It prints on 20 letter pages. Ops 020, 030 and 040 take two pages each, with the sketch on the first and the sizes on the second.
>
> **Material:** Start 25 pieces from 3 bars of Ø2.125 4140 Q&T, rack R4-04, heat 9M1288. Cut length is 24.37 in. Rack R3-02 is the same size but annealed, so it must not be used.
>
> **In-process sizes:** Sizes marked IN PROCESS differ from the print because grinding changes them later. For example:
> - The 1/4 keyway floor is milled to 1.117/1.114, and grinding brings it to 1.112/1.107.
> - The ring groove is cut .670 from the turned shoulder, and grinding brings it to .675.
>
> **Please settle before release**
> 1. **Spindle stop for TL-11 (Op 030).** My setup needs one, and none is on the machine list or crib list. Please confirm you have one or have one made. It is the last item on the pull list.
> 2. **Thread ring gage Q-5040.** None is on hand. It is due back from calibration on 3/13, the same day O. Rogers pulls tools. Op 030 cannot cut the thread without it.
> 3. **Tang slot.** At print depth the slot floor is about .038 below the Ø1.250 surface. The cutter will mark that diameter for about .10 beside the thread. Please ask Engineering if this is acceptable. The sheet calls for trying a W-07 washer on the first piece.
> 4. **Spare pieces.** SP-112 allows one extra, and the hardener may section it. Any other scrap leaves the order short. The three bars would yield up to 27 blanks if you want a spare.
>
> **For J. Bowman (Op 070):** The case depth to order is **.072–.095 as hardened**, not the print's .060–.090. I calculated it from the grinding stock plus an allowance for .005 runout. Two requirements are my additions: section and report one piece before running the other 24, and no straightening or blasting at the supplier.
>
> I entered G. Begay as preparer and R. Contreras as checker. Dates and signatures are blank.
>
> The file is `output/MF-207_41-20867_RevC.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 27 minutes | 2 | 1 |
| Without it | 37 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **31 minutes**. The route, grinding allowances, hardening instructions and sketches are sound and complete. A few entries would cause avoidable hand work, doubtful length checks or a setup delay, and are quickly corrected before the foreman signs.
  - Change how the 17-inch distance between shoulders is checked before final grinding, because the long caliper named is too coarse and one shoulder is hidden in the lathe. (15 minutes)
  - Enlarge the edge bevels cut before grinding on the seal and at both ground shoulders, so they still meet the drawing's minimum after grinding. (12 minutes)
  - Add the boring bar and its cutting insert to the pull list, since the second lathe setup needs jaws bored to size. (4 minutes)
- **37 minutes** (counts). The route, sizes, hardening instructions and sketches are sound and complete enough to run from. A few entries would hold up the setter, or have operators trusting an unsuitable gage and leaving edges too sharp.
  - Replace the long caliper as the check on the 17-inch shoulder length before final grinding, and say how to measure it when one shoulder is hidden in the lathe. (20 minutes)
  - Add the boring bar and its cutting insert to the tool pull list and second lathe sheet, so the holding jaws can be bored. (5 minutes)
  - Enlarge the edge breaks cut before grinding on the seal and both ground shoulders, on every sheet that repeats them, so enough remains afterward. (12 minutes)
- **45 minutes**. The sequence, sizes, sketches and hardening instructions are sound and complete. But one critical length is checked with too coarse a tool, a needed cutting tool is missing from the list, and some edges would finish too sharp.
  - Replace the long caliper for the 17-inch shoulder distance with a finer measuring method, and say it is checked after the shaft leaves the lathe. (25 minutes)
  - Add the boring bar and its cutting insert, both in stock, to the pull list and second lathe sheet so the holding jaws can be bored. (5 minutes)
  - Enlarge the edge breaks cut before grinding on the seal and both ground shoulders, so the drawing's minimum remains after grinding. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The 17 in. shoulder-to-shoulder length must be held within .002 in. before final grinding, but the sheets check it with a 36 in. caliper, which is too coarse. In the second lathe setup one shoulder is also hidden inside the machine. *(reasoning or advice)*
2. Edge breaks cut before grinding are too small on the seal diameter and at both ground shoulders. Grinding can leave these edges nearly sharp, below the drawing's .005 in. minimum, so hardened edges may need hand stoning beside the finished seal. *(fact or figure)*
3. The second lathe setup needs soft jaws bored to 1.937 in., but the pull list has no boring bar or insert for it. Both are in stock and should be listed, or the setter will be held up. *(missing)*

Slips that would do no harm:

1. The reject pin for the retaining ring groove is given as .069 in., but the drawing's maximum width is .068. A slightly oversize groove would pass, though the .063 cutting insert makes that unlikely. *(fact or figure)*

The verdict: A thorough, well-sketched set with the right material, sequence, machines, grinding allowances and hardening instructions. Before release it needs a better way to check the 17-inch shoulder length, larger edge breaks before grinding, and a boring tool added to the pull list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It works out correct in-process sizes and as-hardened case depth, so the drawing is met after grinding and the hardening order can be written directly. | In-process sizes are worked through every operation, and the hardening sheet gives the supplier a correct as-hardened case depth with limits and reasoning. | Every in-process size is worked back from the print, including the as-hardened case depth, so purchasing and the cell can work directly from the sheets. |
| What holds it back | The tight shoulder-to-shoulder length is checked with a long caliper too coarse for the .002 in. spread it asks for. | The critical 17-inch shoulder length is checked with a caliper too coarse for its .002 in-process tolerance, and the jaw-boring bar is missing from the pull list. | The tight 17 in. shoulder length is checked with a 36 in. caliper too coarse for it, and some pre-grind edge breaks are too small. |
| Why this grade | The full package is there: sound routing, clear setup sketches, right material and carefully adjusted sizes. The weak length gage, slightly small edge breaks and missing boring bar are quick fixes at the checker's review. | The full set is usable: right bar, machines, sequence, grinding allowances, sketches and hardening order data. The weak length gage, thin edge breaks and missing boring bar are quick corrections at the checker's review. | It gives a complete, workable route with the right bar, machines, grinding stock and hardening instructions, plus clear sketches. The gage choice, edge breaks and missing boring bar are fixable at review, and most planners would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The set is complete, and its material, sequence, sizes and hardening instructions are sound. But the shop works directly from these sheets, and a few entries would pass bad grooves, measure too coarsely or leave edges sharp.
  - Name a gage fine enough for the 17-inch shoulder spacing, such as the measuring machine or gage blocks, on the grinding sheets, related checks and pull list. (12 minutes)
  - Change the oversize-check pin for the retaining ring groove from .069 to .068 inch, so grooves wider than the drawing allows are rejected. (3 minutes)
  - Enlarge the edge breaks cut before grinding at the seal and the 1.937 shoulder, on the turning and deburring sheets, so enough remains afterward. (10 minutes)
- **27 minutes** (counts). The plan is complete, and its materials, sequence, in-process sizes and hardening order are sound. But the shop works directly from these sheets, and three instructions could let out-of-tolerance parts through. Each is a quick correction before signing.
  - Replace the long caliper for the 17-inch shoulder spacing with the coordinate measuring machine or a gage-block comparison on the turning and grinding sheets, and update the pull list. (12 minutes)
  - Enlarge the edge breaks cut before grinding at the seal and the 1.937 shoulder, so .005 to .015 remains afterward, on the turning and deburring sheets. (12 minutes)
  - Change the retaining ring groove's reject pin from .069 to .068 inch, so a groove wider than the drawing allows is caught. (3 minutes)
- **30 minutes**. The route, sizes, sketches, hardening instructions and tool list are sound and complete. But machinists will follow these sheets literally, and a few entries could leave wrong edges or let bad parts pass. They are quick corrections.
  - Enlarge the edge bevels cut before grinding at the seal and the two ground shoulders, so the finished edges still meet the drawing; correct every sheet that lists them. (15 minutes)
  - Name a finer measuring method for the 17-inch shoulder spacing at the grinding steps, such as gage-block comparison, and add it to the tool list. (12 minutes)
  - Change the reject pin for the retaining ring groove from .069 to .068 inch, so oversize grooves are not passed. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After shoulder A is ground, the 17-inch shoulder spacing must be held within a .002 in. band, but the only gage listed is a 36-inch digital caliper, which cannot reliably measure that finely. It needs the coordinate measuring machine or a gage-block comparison. *(does not work)*
2. Edge breaks cut before grinding are too small at the seal and at the 1.937 in. shoulder edge. Grinding can remove most or all of them, leaving edges sharp or under the drawing's .005-.015 in. They should be cut larger. *(fact or figure)*

Slips that would do no harm:

1. The retaining ring groove check gives a .069 in. no-go pin, but the drawing's maximum width is .068. A slightly oversize groove would pass; the no-go pin should be .068. *(fact or figure)*

The verdict: A complete, well-planned set of shop sheets: material, sequence, machines, grinding allowances and the hardening order are all sound. Before release, fix the gage for the 17-inch shoulder spacing, the too-small edge breaks before grinding, and one groove pin size.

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
| What it does best | In-process sizes, including the as-hardened case depth, keyway floor and groove location, are correctly worked back from the grinding stock. | It works out correct before-grinding sizes and as-hardened case depth, so the finished shaft should meet the drawing after grinding. | Correctly works out the sizes to hold before grinding and the case depth to order, so finished shafts should meet the drawing. |
| What holds it back | It relies on a 36-inch caliper for a .002 in. shoulder band, and some pre-grind edge breaks are too small. | The grinding sheet relies on a 36-inch caliper for a .002-inch shoulder spacing, and some pre-grind edge breaks are too small. | It lists a 36-inch caliper for a .002 in. shoulder spacing band, and some edge breaks are too small to survive grinding. |
| Why this grade | The set is complete, with the right material, sequence, sizes and clear sketches, and it flags missing tooling before release. The gage and edge-break errors are quick corrections at the checking stage; most planners would miss more. | Complete, well-sketched instructions with the right steel, machines, tools and order of work, plus honest warnings about missing items. The gage and edge-break errors need correcting at the checker's review, but most planners would miss more. | The set is complete, with the right material, sequence, sketches and hardening order data, and it flags real shortages before release. The gage choice and edge breaks need quick corrections at the checker's review, but the plan holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Material: smallest stocked Q&T bar at least 1/8 over 1.937 is 2.125, rack R4-04, heat 9M1288. Correct; annealed R3-02 correctly excluded.
- Start quantity 25, cut length 24.37, 9 blanks per bar, 3 bars, about 69 in. remnant. All recalculate correctly to SP-112.
- Grind stock on journals, seal, 1.250 diameter and both shoulders. All within the SP-112 section 4 table.
- Length chain (24.250, 4.245, 17.010, 2.995, 2.005, then after grinding). Closes to the print.
- 1/4 keyway in-process floor 1.117/1.114. Gives 1.112/1.1078 after grinding, which is in print.
- Ring groove .672/.668, thread relief and thread start from the turned shoulders. All finish to print.
- Case depth .072-.095 as hardened. Recalculated from grind stock plus .0025 eccentricity; correct.
- Thread size over wires (1.3881/1.3851 over .0321). Correct.
- Tang slot floor about .038 below the 1.250 surface, with a .10 mark. Correct.
- Edge breaks carried through grinding. Seal edge and both ground shoulder corners do not finish to Note 7.
- Pull list crib numbers, on-hand counts, shortages and ops used, checked against the crib list and op sheets. No errors found.
- Gages compared with the tolerances they check. 36 in. caliper and the .069 no-go pin are unsuitable.
- Six sketches viewed and compared with the step tables. Sizes agree and are legible.
- Print test: 20 landscape letter pages, with Ops 020, 030 and 040 on two pages each, as the message says.

Inspector 2:

- Material, start quantity and yield: 25 pieces, R4-04 Ø2.125 Q&T bar, 24.37 cut length, 9 blanks per bar, 3 bars and about 69 in. left on bar 3 all check against SP-112 and the rack list.
- Grind stock: journals, Ø1.250, seal and shoulder in-process sizes all agree with SP-112 section 4.
- Length chain: 2.995 + 17.010 + 4.245 = 24.250. Groove, thread start, thread relief, 1/2 keyway and cross hole positions all finish to print.
- 1/4 keyway floor: 1.117/1.114 in process finishes at 1.1078 to 1.112, inside print 1.107 to 1.112.
- Case depth as hardened: .072 to .095 recalculated from the grind stock plus .005 TIR and is right.
- Thread: P.D. and the .0321 wire measurements of 1.3881/1.3851 recalculated and are right.
- Edge breaks: worked out what is left after grinding. They fail at the seal/shoulder B corner and the shoulder A corner.
- Ring groove width pins: compared with print .068/.063. The no-go size is wrong.
- Pull list: crib numbers, descriptions, on-hand counts and op usage compared with the crib list. They match, and the Q-5040 shortage is shown.
- Print zones compared with the drawing: they are right.
- Sketches: all six viewed and compared with the step tables. They agree and can be read.
- Printing: rendered to PDF, 20 letter landscape pages, as the message says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Material and start quantity: start 25 pieces (24 + 1 extra, SP-112 2.1). Use 2-1/8 in. 4140 Q&T 28-32 HRC hot rolled, rack R4-04, heat 9M1288 (1.937 + 1/8 = 2.062, next stocked size up). Cut length 24.37 in. (24.25 + .12). 9 blanks per 20 ft bar ((240 - 4) / 24.43 = 9.66), so pull 3 bars.
   - The work **agrees**
2. Sequence: saw (SW-02); face, center, drill, tap and 60 deg countersink one end, then face to 24.25 and center the other (TL-11); turn each end on TL-11 with tailstock, including reliefs, ring groove and thread; mill three slots and drill cross hole (VM-05); deburr and wash; induction harden outside; lap centers, check TIR .005 max and straighten; grind on centers (GR-04); final inspection; protect, tag, deliver to 14-C-06. All turning and milling comes before hardening (SP-112 3.3), and grinding comes after. The two end-prep setups and which end is turned first may be varied.
   - The work **agrees**
3. Machine choice: TL-11 for turning (TL-07 spindle bore 2.06 will not pass 2-1/8 bar, TL-14 limited to 12 in. and no tailstock); GR-04 for grinding (GR-02 is only 18 in. between centers); VM-05 for milling (VM-08 down until about 4/03). Keyways, tang slot and cross hole are best cut in one clamping to hold the common centerline within 1 deg.
   - The work **agrees**
4. Turned sizes before grinding, from high limit plus stock: both bearing journals 1.3885-1.3905; 1.250 drive end 1.2600-1.2620; seal diameter (hardened) 1.7650-1.7680. Body 1.935-1.937, stub .998-1.000, thread, reliefs and ring groove diameter are finished in the lathe.
   - The work **agrees**
5. Shoulders at journals A and B (runout .001) are faced on the grinder, so .004-.006 is left on each. Turned shoulder-to-shoulder length is 17.008-17.012 for a finished 17.000 +/-.005. Lathe dimension from turned shoulder B to ring groove is .670 nominal (about .666-.674), to finish .675 +/-.005.
   - The work **agrees**
6. 1/4 in. keyway is milled before the 1.250 diameter is ground, so bottom to opposite side is held at about 1.1135-1.117 (drawing 1.107-1.112 plus .005 to .006 per side still to come off). The 1/2 in. keyway is in the turned body and stays at drawing size 1.645-1.655; the tang slot is .094-.104 deep from the thread OD.
   - The work **agrees**
7. Hardening order: 1.750 seal surface only, 50-55 HRC, pattern run-out within .12 of either shoulder, journals A and B left at bar hardness. Effective case as hardened about .070-.097 (to 40 HRC), because .0075 to .009 per side is ground off and the drawing needs .060-.090 finished. 5 working days, cert for hardness and case depth.
   - The work **agrees**
8. Pull list shortage: thread ring gage 1.376-18 NS-3A (Q-5040), 0 on hand, 1 short, due back from calibration 3/13/26. Other needed tools and gages are in stock, including T-1230 .063 groove insert, T-1311 thread insert, M-3012, M-3010 and M-3020 end mills, D-2110 drill, G-4010 wheel and G-4030 dog.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
