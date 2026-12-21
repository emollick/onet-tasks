# Lay out power for a laundromat refit

[All jobs](../../../README.md) › [Construction](../../README.md) › [Electricians](../README.md) › everyday assignment for O\*NET task 2880

> **O\*NET task:** Plan layout and installation of electrical wiring, equipment, or fixtures, based on job specifications and local codes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the circuits, conduit routes, new panel and feeder for 25 washers and dryers in a Columbus laundromat, as a scaled drawing and a circuit workbook. |
|:---|:---|
| Employer (invented) | Olentangy Laundry Equipment Co., Columbus, OH |
| To hand over | Electrical plan sheet E-1 (PDF) and circuit workbook with panel schedules (Excel) |
| Time a person needs from scratch | **18 hours** (three estimates: 17, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Mason <rmason@olentangylaundry.com>  
> **To:** Lucas Abernathy <labernathy@olentangylaundry.com>  
> **Cc:** Anthony Moreno; Malia Tesfaye  
> **Date:** Monday, June 15, 2026, 7:52 a.m.  
> **Subject:** Job 26-041, Hudson Street Laundry: electrical layout, sheet E-1
>
> Mr. Abernathy,
>
> Please prepare the electrical layout for the Hudson Street Laundry refit. Mr. Shaw has approved the equipment positions, and Mr. Moreno's crew begins rough-in on Monday, June 22.
>
> The work covers power to all of the new washers and dryers, the bill changer, the soap vendor, the card kiosk and the folding counter receptacles. It also covers the new panel LP-2 with its feeder from the MDP, and the changes to the existing panel LP-1. Washers are to be fed from LP-2 and everything else from LP-1. Please choose the position for LP-2 in the utility room. Lighting, the rooftop unit and the water heater remain as they are.
>
> I require two items:
>
> 1. Sheet E-1, 24 x 36, to scale, as a PDF. The crew will build from it.
> 2. The circuit workbook, as an Excel file, with the panel schedules for LP-1 and LP-2, the circuit and conduit schedule, and the load calculations.
>
> Section 9 of our installation standards lists what each should contain. Ms. Gomez at Linworth Property Management will review both before work starts, so her conditions should appear on the sheet.
>
> Attached are:
>
> - Ms. Tesfaye's equipment layout, L-1 Rev C (DXF and PDF)
> - Equipment schedule, Rev C
> - Marlow electrical data, ED-114
> - Mr. Moreno's field survey of June 2
> - Our electrical installation standards
> - Ms. Gomez's email of June 9
>
> Please do not include a material list or pricing. Ms. Austin is handling both separately.
>
> I would be grateful to have both files by the end of the day on Wednesday, June 17, so that I can send them to Ms. Gomez on Thursday morning.
>
> Thank you,
>
> Rachel Mason  
> Owner, Olentangy Laundry Equipment Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Electrical\_Installation\_Standards\_2026.docx](inputs/Electrical_Installation_Standards_2026.docx) · Word document, 38 KB
- [Equipment\_Schedule\_RevC.xlsx](inputs/Equipment_Schedule_RevC.xlsx) · Excel workbook, 8 KB
- [Field\_Survey\_2026-06-02.docx](inputs/Field_Survey_2026-06-02.docx) · Word document, 93 KB
- [L-1\_Equipment\_Layout\_RevC.dxf](inputs/L-1_Equipment_Layout_RevC.dxf) · CAD drawing (DXF), 144 KB
- [L-1\_Equipment\_Layout\_RevC.pdf](inputs/L-1_Equipment_Layout_RevC.pdf) · PDF, 506 KB
- [Landlord\_Conditions\_2026-06-09.eml](inputs/Landlord_Conditions_2026-06-09.eml) · email, 1 KB
- [Marlow\_Electrical\_Data\_ED-114.pdf](inputs/Marlow_Electrical_Data_ED-114.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [E-1\_Circuit\_Workbook\_Job\_26-041.xlsx](output/E-1_Circuit_Workbook_Job_26-041.xlsx) · Excel workbook, 40 KB
- [E-1\_Electrical\_Layout\_Job\_26-041.pdf](output/E-1_Electrical_Layout_Job_26-041.pdf) · PDF, 55 KB

E-1\_Electrical\_Layout\_Job\_26-041.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="E-1_Electrical_Layout_Job_26-041.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ms. Mason,
>
> Sheet E-1 (24 x 36, plan at 3/8" = 1'-0") and the circuit workbook are ready. Four items below need action. The first two should be settled before the files go to Ms. Gomez on Thursday.
>
> **How it is laid out**
> - **LP-2 position:** It goes on the south wall of the utility room, 3'-4" from the partition. It has full working space there and is clear to the deck.
> - **Feeder:** Four #1 copper conductors with a #6 ground in 1-1/2" EMT, from the spare 125 A breaker in the MDP. #2 copper would fall short of our rule against rounding up.
> - **Homeruns:** There are nine. Three serve bulkhead B-1, two go down post "E" to B-2, three go to the dryer chase and one goes to the front wall.
>
> | Calculated load | Highest phase | Main | Open spaces |
> |---|---|---|---|
> | LP-1 | 87 A | 200 A | 14 of 42 |
> | LP-2 | 108 A | 125 A | 11 of 54 |
> | MDP | 190 A | 400 A | 2 of 4 |
>
> The highest voltage drop is 2.4%, at dryer D-01. Phase balance is within 3% in both panels and the MDP.
>
> **Please act on these**
> 1. **Bulkhead B-1 needs a 2'-0" extension.** It stops 2'-0" short of the utility room partition, so the washer conduits would show in the customer area, which Ms. Gomez does not allow. I drew a matching closure section there. No machine moves, but please confirm you agree and let Ms. Tesfaye know.
> 2. **The June 22 start is tight.** Ms. Gomez takes two business days to comment. If you send the files on Thursday, June 18, that is Monday the 22nd at best, or Tuesday if her office closes for Juneteenth. I marked the sheet "do not start until comments are cleared".
> 3. **The LP-2 feeder connection needs a main shutdown.** The first practical window is Sunday, June 28, 10:00 p.m. to 5:00 a.m. Her written notice is due by 10:00 p.m. on Thursday, June 25. Rough-in can go ahead without the shutdown.
> 4. **Dryers D-07 and D-08 need three-pole 15 A GFCI breakers.** Please ask Ms. Austin to confirm availability now, because I could not.
>
> **For Mr. Moreno to check on site**
> - The MDP spare breaker must be rated for at least 8,900 A fault current. The survey does not give its rating.
> - The LP-2 main lugs must accept #1 copper.
> - Conduit lengths are scaled from the drawing, so he should measure before cutting.
>
> **Other points**
> - Shutting off LP-1 also drops the cameras and alarm panel, so Mr. Shaw and the alarm contractor need warning first.
> - None of the papers mention an electrical permit. Please confirm it is in hand.
> - The "drawn by" and "checked by" lines are blank for signature.
> - I added an MDP schedule to the workbook, because Section 9 asks for one for every panel we touch.
>
> Files are in output/:
> - E-1_Electrical_Layout_Job_26-041.pdf
> - E-1_Circuit_Workbook_Job_26-041.xlsx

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

- **Nothing**. The drawing and workbook agree with each other, the equipment data, the survey and the landlord's conditions. The one wrong distance is approximate, changes no wire, breaker or result, and the crew is told to measure before cutting.
- **Nothing** (counts). The drawing and workbook agree with each other, the survey, the maker's data and the landlord's conditions. The one wrong length is about 6 ft, changes no wire or breaker, and crews are told to measure before cutting.
- **Nothing**. The drawing and workbook cover everything requested, agree with each other and follow the maker's data and company rules. The one wrong length is a rough intermediate figure; crews are told to measure before cutting.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The conduit schedule gives 78 ft to the first box on run HR-9, the front-wall receptacles. That is the distance to the second box; the first is about 72 ft from the panel. The total length and voltage drop are unaffected. *(fact or figure)*

The verdict: The drawing and workbook are sound and ready for landlord review: circuits, breakers, wire sizes, loads, panel position and landlord conditions all check out against the source files. The only error found is one conduit length overstated by about 6 ft, which does no harm.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every machine's circuit, breaker, wire, box position and conduit route is correct and matches across the drawing and the workbook, so the crew can build from it. | Every machine's circuit, breaker, wire, box position and conduit route is worked out correctly and agrees between the drawing and the workbook. | Every machine's circuit, breaker, wire, box and conduit route follows the maker's data, company standards and landlord conditions, and agrees between sheet and workbook. |
| What holds it back | The conduit schedule lists the wrong first-box distance on run HR-9, and a few items still need checking on site, such as one breaker's fault rating. | One conduit length to the first front-wall box is about 6 ft too long, and some plan text is small. | One conduit run's distance to its first box is wrong, and the sheet is dense with small text. |
| Why this grade | It delivers both items in full, follows the company standards and landlord conditions, and catches easily missed problems such as the bulkhead gap that would expose conduit. The only confirmed error is one harmless length figure. | The crew could build from it and the landlord could review it as it stands. It catches traps many would miss, such as feeder wire size, hidden conduit at the bulkhead gap and panel position. Its only error is harmless. | The crew could build from it and the landlord could review it as it stands. It catches traps such as feeder wire size, dryer shock protection and the visible bulkhead gap. The only confirmed slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing and workbook cover everything asked, match the supplied data and standards, and agree with each other. The one wrong length is marked approximate, affects nothing else, and crews measure before cutting.
- **Nothing** (counts). The drawing and workbook agree with each other, the machine data, the survey and the landlord's conditions. The one wrong length is marked approximate, nothing depends on it, and the crew measures before cutting.
- **Nothing**. The drawing and workbook are complete, agree with each other, and follow the machine data, company standards and landlord's conditions. The one wrong conduit length is marked approximate, affects nothing else, and crews measure before cutting.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The conduit schedule gives 78 ft to the first box on the front-wall run (HR-9). That is the distance to the second counter receptacle; the first is about 72 ft. No other figure depends on it, and lengths are marked approximate. *(fact or figure)*

The verdict: The drawing and workbook are sound and ready to use: circuits, breakers, wire sizes, loads and the new panel's position all follow the supplied documents and the landlord's conditions. The only error is one approximate conduit length, about 6 ft too long, which affects nothing else.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Every machine gets a correct circuit, breaker, box position and conduit run, all consistent between a buildable scaled sheet and a live-formula workbook. | It catches the traps in the papers: #1 feeder, two-conduit post, dryer GFCI, panel position, and the bulkhead gap that would expose conduit. | It gives the crew a scaled, dimensioned sheet with every circuit, box and conduit, and catches the bulkhead gap that would break a landlord condition. |
| What holds it back | One conduit length to the first counter receptacle is about six feet too long, and the sheet is dense with small text. | The sheet is dense with small text, and one approximate conduit length to the first front-wall box is about six feet long. | The sheet is dense with small text, and one approximate conduit length to a first box is about six feet too long. |
| Why this grade | The crew could build from it and the landlord could review it as it stands. It sizes the feeder correctly, catches the bulkhead gap and shutdown timing, and has only one harmless length slip. | The crew could build from this drawing and the landlord could review it. Circuits, wire sizes and loads follow the standards and agree across both files, and the message flags real schedule and site problems early. | The drawing and workbook agree, follow the company rules and landlord conditions, and can be built from. It also warns of schedule, shutdown and breaker problems most electricians would miss. The only confirmed slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Breaker, poles, wire and full load amps for all 25 machines checked against ED-114 Tables 1 and 2 and Equipment Schedule Rev C: all match, including W-09 (MX-80-3, 30 A, #10) and D-07/D-08 (DG-50S-3, 15 A 3P).
- Loads recalculated independently under Standard 8: LP-1 86.7 A, LP-2 107.6 A, MDP 190.3 A on the highest phase. All match the workbook, sheet and message.
- Phase assignment by circuit number, balance and open spaces: balance 101.4% / 103.0% / 101.3%, open spaces 14 of 42 and 11 of 54. All correct.
- Feeder F-1: #1 Cu is 130 A at 75 C, above 125 A. #2 at 115 A would need rounding up. #6 ground, 1-1/2 in EMT fill 0.676 of 0.814 sq in. Correct.
- Homerun fill, conductor count, derating and ground sizes: no run has more than 9 current-carrying conductors, no panels are mixed, and 120 V circuits have separate neutrals. Correct.
- Voltage drop formulas recalculated: worst is D-01 at 2.40% over 70 ft. Correct.
- Box positions worked out from DXF coordinates plus ED-114 Table 3 offsets (left edge seen from the rear, mirrored for the south-side island washers and the dryers): all 25 match.
- Homerun and feeder lengths re-scaled from the DXF with rises and drops: agree within about 1 ft, except the HR-9 first-box figure.
- LP-2 position: 30 x 36 in working space is clear of the softener and the MDP working space, the wall is clear to the deck, and the panel top is at 6'-6". Acceptable.
- Plan scale measured in the PDF: the 60'-0" dimension is 1,620 pt, which is exactly 3/8 in = 1 ft on a 36 x 24 in page.
- Sheet contents checked against Standard 9.1 and landlord conditions 1 to 5: all present and correctly stated.
- GFCI checked against Standard 5: dryers, CM-1, SV-1 and PK-1 on GFCI breakers, FC-1 on GFCI receptacles, none on washers. Correct.
- Dates in the message: June 19 is a Friday, two business days from June 18 is June 22, and 72 hours before Sunday June 28 10 p.m. is Thursday June 25 10 p.m. Correct.
- Page images of the sheet and workbook viewed: text is readable and routes, tags and circuit labels agree with the schedules.

Inspector 2:

- Rebuilt the LP-1, LP-2 and MDP loads from the survey, ED-114 and Standard 8: 86.7 A, 107.6 A and 190.3 A on the highest phase. All match.
- Checked every circuit's phase and pole positions, breaker size, volts and model against ED-114 and Schedule Rev C. All match. Open spaces are 14, 11 and 2, as stated.
- Calculated all box positions from the DXF cabinet edges and ED-114 Table 3, allowing for which way each rear faces. Every machine box dimension on E-1 matches.
- Checked receptacle positions and heights, circuits and GFCI method against Schedule Rev C and Standard 5. All correct.
- Checked conduit fill, derating, ground sizes and the F-1 size (#1 at 130 A, #2 at 115 A) against NEC tables and Standards 3 and 7. All correct.
- Recalculated voltage drop. The highest is 2.40% at D-01, as stated.
- Scaled conduit routes from the sheet, including rises. Lengths to the last box agree within about 1 to 2 ft. The HR-9 length to the first box does not agree.
- Checked sheet size (24 x 36), the graphic scale and the plan dimensions. The plan is at true 3/8 in scale.
- Checked the LP-2 position, working space, clear space to the deck, the bulkhead gap, post E and the water mains against L-1 and the survey. All sound.
- Compared landlord conditions 1 to 5, the demolition notes and the dates in the message (June 22, 25 and 28, 72 hours' notice) with the sources. All correct.
- Looked at enlarged views of the whole sheet and at all the workbook pages. Everything is readable and nothing in the content clashes.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The package is usable for landlord review and subsequent rough-in, subject to the clearly identified approvals and field checks. The approximate HR-9 length discrepancy does not change the design.
- **Muse Ember (Meta): nothing**. The 78 ft versus about 72 ft HR-9 first-box length is an approximate scaled length, marked measure before cutting, with no dependent figure; it would not change purchasing, installation, or review decisions.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LP-2 branch circuits, one per washer (Marlow Table 1, standards 2.1 and 2.2): W-01 to W-05 MX-40-3, 15 A 3P, #12; W-06 to W-08 MX-60-3, 20 A 3P, #12; W-09 MX-80-3, 30 A 3P, #10; W-10 to W-17 MX-20-1, 15 A 2P, #12. That is 17 circuits and 43 poles (9 x 3 + 8 x 2), leaving 11 of 54 spaces open (20%). No GFCI breakers on washers.
   - The work **agrees**
2. LP-1 new circuits, in spaces 13 to 42 after demolition: D-01 to D-06 DG-30S-0, 20 A 1P GFCI each; D-07 and D-08 DG-50S-3, 15 A 3P GFCI each; CM-1, SV-1 and PK-1 each on its own 120 V circuit with GFCI breaker; FC-1 two duplexes on one GFCI-protected circuit. All #12 with a separate neutral for each 120 V circuit. The four receptacle circuits may be 15 A or 20 A (20 A expected). 16 new poles plus 12 retained leave 14 of 42 open (33%). Old breakers 13 to 42 are removed and the old changer tap comes off circuit 12.
   - The work **agrees**
3. LP-2 load: connected 36,393 VA (5 x 6.8 A, 3 x 9.6 A and 14.2 A at 208 V 3 ph, plus 8 x 5.2 A at 208 V 1 ph) = 101.0 A average. Adding 25% of 14.2 A gives about 104.6 A, within the 125 A main. The eight 2-pole washers spread 3/3/2 over the phase pairs give about 104.1 A on the highest phase and 99.6 A on the other two, 3% above average (108 A with the 25% on the high phase).
   - The work **agrees**
4. LP-1 load: existing retained 16,274 VA plus new 12,591 VA (6 x 1,248, 2 x 1,801, 420, 480, 240, 360) = 28,864 VA connected, 80.1 A. With lighting and sign at 125% (3,370 VA x 0.25) and 25% of the 15.2 A RTU motor the calculated load is about 86.3 A on a 200 A main. Phase balance must be within 10% of the average.
   - The work **agrees**
5. MDP load: both panels plus lighting at 125% and 25% of the largest motor once (15.2 A) is about 187 A on the 400 A service, so no service change is needed.
   - The work **agrees**
6. LP-2 feeder: MDP position 2, existing 125 A 3P breaker, 4 #1 Cu THHN/THWN-2 (130 A at 75 C; #2 at 115 A is ruled out by standard 7.1) plus #6 Cu ground (NEC 250.122 for 125 A, 200 A row). Fill is 0.676 sq in, so 1-1/2 in EMT (0.814 allowed at 40%); 1-1/4 in (0.598) is too small.
   - The work **agrees**
7. Homeruns at nine current-carrying conductors or fewer: LP-2 has 43, so at least 5 raceways (for example 9 + 9 + 9 to B-1 and 8 + 8 to B-2). LP-1 dryers have 18 counting neutrals, so at least 2; front receptacles have 8, so 1. 3/4 in EMT is enough for each. At 7 to 9 conductors the factor is 70%: #12 = 21 A, #10 = 28 A, which protects at 30 A under 240.4(B) and exceeds the 17.5 A MCA. Ground is #12, or #10 in the raceway with W-09. All branch runs meet 3% voltage drop; the dryers at the west end are the closest, about 2.4% at 70 ft on #12.
   - The work **agrees**
8. Layout: LP-2 is surface mounted on the utility room south wall (8 ft 3 in clear), with 30 in wide x 36 in deep working space and clear dedicated space above; the east wall beside LP-1 has water mains over it at 8 ft 6 in. Conduit runs above the ceiling and down into B-1, down post E only to B-2, and into the dryer chase. Nothing in the slab, through the roof, through the Unit B wall or visible in the customer area. A box and a disconnect with a pole per ungrounded conductor at every hard-wired machine (25). Landlord conditions 1 to 5 are on the sheet.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
