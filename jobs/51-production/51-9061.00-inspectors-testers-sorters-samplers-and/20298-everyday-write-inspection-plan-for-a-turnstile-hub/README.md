# Write inspection plan for a turnstile hub

[All jobs](../../../README.md) › [Production](../../README.md) › [Inspectors, Testers, Sorters, Samplers, and Weighers](../README.md) › everyday assignment for O\*NET task 20298

> **O\*NET task:** Read blueprints, data, manuals, or other materials to determine specifications, inspection and testing procedures, adjustment methods, certification processes, formulas, or measuring instruments required.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a part drawing, procedure, routing and gage register, then number every requirement on the drawing and write the plan for inspecting it. |
|:---|:---|
| Employer (invented) | Dyckman Turnstile Company, New York, NY |
| To hand over | Excel inspection plan and ballooned drawing PDF |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Dyckman Turnstile Company: Quality Work Queue**
>
> **Ticket:** QR-2026-0418  
> **Opened:** Tue 06-09-2026, 8:14 AM  
> **Requested by:** Victoria Hughes, Quality Manager (vhughes@dyckmanturnstile.com)  
> **Assigned to:** Henry Li, QC Inspection  
> **Due:** Fri 06-12-2026, end of shift  
> **Subject:** Inspection plan and ballooned drawing, 4410-217 Rev D, WO-26-1183
>
> Henry,
>
> Prepare the inspection plan for 4410-217 Rev D, Hub, Rotor, Tripod Head. We bought this part complete through Rev C, so there is no plan on file. WO-26-1183 is for 120 pieces and is our first lot made in house. Ebony has release planned for Monday 06-15 and the order cannot be released until I approve the plan.
>
> Work to QP-10-02 Rev F throughout. I will check the plan against it line by line.
>
> Hand over two files:
>
> 1. **IP-4410-217-D.xlsx.** The inspection plan on form QF-10-02A, with both sheets complete. Cover all five QC operations on the routing. Enter the actual limits; "per drawing" is not a limit. For threads enter the gage size and class, for certificates the specification. Michael's lathe, broach and mill set-ups will cut to your Op 60 limits, so those must be right.
> 2. **4410-217_RevD_ballooned.pdf.** The released drawing with balloons added. Numbers must match the plan one for one.
>
> Choose gages from Arjun's register exported this morning. Check calibration due dates against the routing dates, not today's date. Nothing is to be bought or borrowed for this lot.
>
> Put your name and the date in Prepared by. Leave Approved by blank for me.
>
> Attached:
> - 4410-217_RevD.pdf
> - QP-10-02_RevF_Inspection_Planning.pdf
> - QF-10-02A_Inspection_Plan_blank.xlsx
> - Gage_Register_2026-06-09.xlsx
> - WO-26-1183_Routing.pdf
>
> V. Hughes

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4410-217\_RevD.pdf](inputs/4410-217_RevD.pdf) · PDF, 50 KB
- [Gage\_Register\_2026-06-09.xlsx](inputs/Gage_Register_2026-06-09.xlsx) · Excel workbook, 11 KB
- [QF-10-02A\_Inspection\_Plan\_blank.xlsx](inputs/QF-10-02A_Inspection_Plan_blank.xlsx) · Excel workbook, 9 KB
- [QP-10-02\_RevF\_Inspection\_Planning.pdf](inputs/QP-10-02_RevF_Inspection_Planning.pdf) · PDF, 69 KB
- [WO-26-1183\_Routing.pdf](inputs/WO-26-1183_Routing.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4410-217\_RevD\_ballooned.pdf](output/4410-217_RevD_ballooned.pdf) · PDF, 66 KB
- [IP-4410-217-D.xlsx](output/IP-4410-217-D.xlsx) · Excel workbook, 15 KB

4410-217\_RevD\_ballooned.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="4410-217_RevD_ballooned.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Victoria,
>
> The inspection plan and ballooned drawing for 4410-217 Rev D are ready for your review. There are 41 characteristics on 47 lines; six are checked at both Op 60 and Op 110. Balloon and plan numbers match one for one. Approved by and its date are blank.
>
> **Op 60 limits for Michael**
>
> Plating is .0004-.0006 per surface. It counts twice on diameters and widths, and once on the detent radial dimension.
>
> | No. | Feature | Drawing limits | Pre-plate limits |
> |---|---|---|---|
> | 6 | Keyway width | .250 / .252 | .2512 / .2528 |
> | 9 | Detent radial, critical | 1.873 / 1.877 | 1.8726 / 1.8764 |
> | 10 | Dowel holes | .2505 / .2515 | .2517 / .2523 |
> | 19 | Bore, critical | 1.0000 / 1.0008 | 1.0012 / 1.0016 |
> | 24 | Bearing seat, critical | 1.7707 / 1.7717 | 1.7699 / 1.7705 |
> | 30 | Groove width | .068 / .072 | .0692 / .0728 |
>
> **Before release**
>
> 1. **Keep the new 4410-217 gages off Ops 40 to 60.** PG-601, WG-621 and PG-604 are made to the finished limits. PG-601 is already in the lathe cell. Its no-go end would enter a correct pre-plate bore, and a bore that passed it would plate undersize.
> 2. **The pre-plate windows are tight.** The bore has .0004 total and the seat .0006. BG-402 just meets the one-quarter discrimination rule on the bore. Michael and Paul should confirm the lathe can hold these.
> 3. **Other sizes also move with plating, by up to about .0012.** QP-10-02 sets no pre-plate limits for them. I suggest set-ups aim near mid-tolerance.
> 4. **Watch the thread plugs if the schedule slips.** All gages are in calibration on their routing dates. TP-702 and TP-704 are due 08-11-2026, the earliest of the set; Op 110 is 07-17.
>
> **Judgment calls to check**
>
> - **Notes 6 and 8** take two numbers each: burrs and edge break, then marking content and character height.
> - **Ø4.000** uses caliper CA-301, because its limits fall across the ranges of the 3-4 and 4-5 in micrometers.
> - **Detent radial** is measured on bench centers with TI-451 and gage blocks. HG-351 only holds the indicator, as it is too coarse to take the reading.
> - **The CMM** is used only for the three position tolerances and the bore chamfer angle.
> - **Plating thickness** is read at three outside places per piece: flange face, seat and hub OD. I assumed the XRF cannot reach into the bore or keyway, so those get a visual check for bare areas and the finished size check at Op 110.
> - **Places per piece** for note 7 roughness (five surfaces) are also my choice, since the drawing gives none.
>
> I dated Prepared by 06-09-2026, the day the ticket opened and the register was exported.
>
> Henry Li
>
> Files are in output/:
> - IP-4410-217-D.xlsx
> - 4410-217_RevD_ballooned.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pre-plating limits the machinists will cut to are right. Every drawing requirement is numbered and matched in the plan, and the gages are suitable and in calibration on the scheduled dates. It is ready for approval.
- **Nothing** (counts). All 41 balloons match the plan. The limits before plating, which the machinists will cut to, are right. Gages, calibration dates, sample sizes and classes follow the procedure. It is ready for the manager's approval.
- **Nothing**. Every requirement on the drawing is numbered and planned, the limits before plating are worked out correctly, and the chosen gages are suitable and in calibration on the scheduled dates. It is ready for the manager's approval.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The plan and numbered drawing match one for one, the before-plating limits the machinists will cut to are correct, and every gage is suitable and in calibration on its scheduled date. No mistakes were found; it is ready for the manager's approval.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All six sets of pre-plating limits are right, including the detent dimension, where plating builds up on only one surface. | All six pre-plate limits are correct, including the one-sided detent, so the lathe, broach and mill can safely cut to them. | All six pre-plate limits are right, including the one-sided plating allowance on the detent depth that many planners would double by mistake. |
| What holds it back | Some certificate lines put awkward entries in the limit columns, and the printed plan is in small, dense type. | Some method entries are dense, and a few set-ups, such as the detent height check, take careful reading at the bench. | Some method entries are dense, and a few set-ups, such as the detent height and chamfer angle checks, are laborious at the bench. |
| Why this grade | The machining limits are correct, all 41 numbered requirements match the drawing, and the gages are in calibration and fine enough. Most experienced inspectors would slip on at least one of these; the manager could approve this. | The machining limits are right, all 41 requirements match between drawing and plan, and gages suit the tolerances and are in calibration on the scheduled dates. Most professionals would slip somewhere on a job this detailed. | The limits the machines will cut to are correct, all 41 balloons match the plan, and gages, sample sizes and classes follow the procedure. The manager could approve it as is, which is rare for a first submission. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The machining limits before plating are calculated correctly, every drawing requirement is numbered and matches the plan, and the chosen gages are suitable and in calibration. It is ready for the manager's approval.
- **Nothing** (counts). The before-plating limits are right, every drawing requirement is numbered and matches the plan, and the gages, sample sizes and calibration dates follow the procedure. It is ready for the manager's approval.
- **Nothing**. The pre-plating size limits are correct, every drawing requirement is numbered and matched, and the gages suit the sizes and stay in calibration. Sample sizes follow the procedure. It is ready for the manager's approval.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The plan and numbered drawing match one for one. The before-plating limits, sample sizes and gage choices all follow the company procedure, and the calibration dates hold for the schedule. No mistakes were found, and the judgment calls are openly flagged for the manager.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All six pre-plate limits are correct, each matched to a suitable in-calibration gage, with warnings not to use finished-size gages before plating. | All six pre-plate limits are right, including the detent radial, where plating counts only once, so the machine set-ups can safely use them. | All six pre-plate limits are right, including the one-sided detent dimension, and finished-size gages are explicitly kept off the pre-plate check. |
| What holds it back | A few set-ups, such as the detent radial check, are packed into dense method text that a bench inspector must read slowly. | Some method entries are dense, and a few set-ups, such as the detent radial check on centers, are laborious for the bench. | Some method entries are dense, and a few set-ups, such as the detent radial check, are laborious for a bench inspector to follow. |
| Why this grade | The limits machinists will cut to are right, every drawing requirement is numbered and matched, and gages follow the company's rules. The manager could approve it as is, and the cover note flags real shop risks most would miss. | The critical limits, gage choices, calibration dates, sample sizes and numbering all follow the procedure. It also warns that the new finished-size gages would pass wrong parts before plating. Most experienced inspectors would slip somewhere here. | The limits the machinists will cut to are correct, every drawing requirement is numbered and matched, and gages follow the procedure and are in calibration. It also warns of practical traps most inspectors would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all six pre-plate limit pairs from the drawing limits and .0004-.0006 plating (twice on diameters and widths, once on the detent radial). All are correct, and these are the only six sizes with a total tolerance of .005 or less.
- Compared every Op 110 limit with the drawing and block tolerances, including the 1.114/1.124 depth, the 15' angle and the MMC position tolerance (.005 rising to .006). All agree.
- Checked class, sample size (All / 13 / 8) and record code on all 47 lines against QP-10-02 Table 1, Table 2 and 6.3. All agree.
- Compared all 28 gages with the register by code. Description, discrimination, due date and Active status all match, and every due date falls after the routing date of its operation.
- Checked the discrimination rule (one tenth, or one quarter at .0010 or less) on each indicating-gage line, pre-plate lines included. All pass; the calipers are used only at .010 total tolerance or more.
- Cross-checked the Gages sheet operations and characteristic numbers against the Plan sheet by code. They match exactly and no gage is missing.
- Checked the gage block stacks (.2512, .2528), the detent mid-limit settings (1.8745, 1.8750) and the thread plug and radius leaf accept/reject rules. All are correct.
- Overlaid the ballooned PDF on the released drawing. Only the balloons were added and no original linework or text is covered.
- Checked balloons 1 to 41 for gaps, for the right requirement and for the zone entered on the plan. All match, and basic and reference dimensions are left unnumbered.
- Checked the form header, line order, plan number, heat number, PO numbers and lot number against the routing. All are correct, and Approved by is blank.
- Checked the message's counts, limits table, PG-601 warning and calibration dates against the files. All are true.

Inspector 2:

- Recomputed all six pre-plate limit pairs from the drawing limits and .0004-.0006 plating (two surfaces on diameters and widths, one on the detent radial). All match the plan and the message table.
- Applied QP 4.2 to every characteristic. Only nos. 6, 9, 10, 19, 24 and 30 need the pre-plate hold, and all six are there.
- Walked the drawing and notes for characteristics. 41 found, each ballooned once, with basic and reference dimensions and datums left unnumbered. Plan has 47 lines and numbers match one for one.
- Compared the ballooned PDF pixel by pixel with the released drawing. Only red balloons were added and no drawing text or lines were covered.
- Checked every zone against the sheet borders. All agree.
- Worked out block tolerances and limits for all Op 110 lines, including the MMC tolerance at both hole limits. All correct.
- Checked class, sample size (13 for M, 8 for N, All for C, 1 per lot for certificates) and record code on all 47 lines against Tables 1 and 2 and 6.3. All correct.
- Checked gage discrimination, range, caliper rule, indicating gages for class C, and fixed-gage sizes for each line. All comply.
- Matched the 28 gages to the register for description, discrimination, due date and status. All are Active and due after the routing dates of use.
- Cross-checked the Gages sheet's operations and characteristic numbers against the Plan sheet by script. No differences.
- Checked gage block stacks (.2512, .2528, 1.770, 1.771) and the mid-limit zero settings (1.8745, 1.8750). Arithmetic is right.
- Checked header fields, date, blank approval, operation order, form wording and page images. All in order and readable.
- Checked the message's counts, dates, gage warnings and judgment calls against the files. All hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The plan and ballooned drawing cover every drawing requirement, with correct limits, pre-plate values, operations, gages, sample sizes and records; the 41 balloon numbers match the plan one for one. It is ready for approval.
- **GPT-6.1 Terra (OpenAI): nothing**. The plan and ballooned drawing are ready for the requested review and approval.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The drawing carries 39 numbered characteristics under QP-10-02 section 2: 31 in the views (20 in Section A-A and Detail B, 11 in the end view) and 8 in the notes (mill cert, heat treat cert, hardness, plating cert, plating thickness, burrs/edge break, 125 Ra general roughness, marking). Not numbered: basic 3.250, 3X 120 deg and 2X 90 deg, reference (1.075), datum letters, notes 1, 5 and 9.
   - The work **differs, and the work is right**: 41 numbers: notes 6 and 8 are each split in two, which section 2.4 supports and the message discloses.
2. The plan has 45 lines: Op 5 has 1, Op 35 has 2, Op 60 has 6, Op 90 has 2, Op 110 has 34. Six characteristics appear twice, at Op 60 and Op 110.
   - The work **differs, and the work is right**: 47 lines; the two extra come only from splitting notes 6 and 8. Six characteristics still repeat.
3. Op 60 pre-plate limits with .0004-.0006 per surface: bearing seat dia 1.7699-1.7705; bore dia 1.0012-1.0016; ring groove width 0.0692-0.0728; keyway width 0.2512-0.2528; dowel holes 0.2517-0.2523 (two surfaces each); detent radial distance 1.8726-1.8764 (one surface only). Outside sizes: lower minus least plating, upper minus most. Inside sizes: lower plus most, upper plus least.
   - The work **agrees**
4. Classes: 4 critical (bearing seat dia, bearing seat runout, bore dia, detent radial distance 1.873-1.877), 18 major, 17 minor. R.188 +/-.003 (total .006) and shoulder-to-groove .694-.702 (total .008) are minor and have no pre-plate line.
   - The work **differs, and the work is right**: 4 critical and 18 major match; 19 minor instead of 17 comes only from the two split notes.
5. Samples for 120 pieces (row 91 to 150): class C all 120, class M 13, class N 8, certificates 1 per lot, acceptance number zero.
   - The work **agrees**
6. Block tolerance limits: .500 is .495-.505; 1.300 is 1.295-1.305; 1.625 is 1.620-1.630; 1.670 is 1.665-1.675; 4.000 is 3.995-4.005; set screw location .50 is .49-.51; chamfers .030 and .040 are +/-.005 at 45 +/-1 deg; character height .12 is .11-.13. Explicit: 2.375 is 2.365-2.385.
   - The work **agrees**
7. Gages that follow from section 5: seat dia on OM-104 (OM-105 is due 07-08-2026, before Op 110 on 07-17); bore on BG-402 set with RG-411, not plug PG-601, because it is critical; runouts with TI-451, FX-501 and FX-502 (TI-453 is due 06-16); threads on TP-702 and TP-704 (TP-703 is due 07-07); plating on CT-932 with CS-933, not magnetic gage CT-931; pre-plate dowel holes on pins PN-613 at .2517 go and .2523 no-go, not PG-604; pre-plate keyway on GB-802 blocks .2512/.2528 or comparator OC-901, not WG-621. No calipers on .694-.702. Flange OD 3.995-4.005 crosses the 3-4 and 4-5 in micrometer ranges, so CA-301 or CA-302 suits. Equivalent choices that meet the rules are acceptable.
   - The work **agrees**
8. Dowel hole position is dia .005 at MMC (hole .2505), growing to dia .006 at hole .2515. Tapped hole position dia .014 has no MMC modifier and gets no bonus.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
