# Check the lift station electrical drawings

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21981

> **O\*NET task:** Review electrical engineering plans to ensure adherence to design specifications and compliance with applicable electrical codes and standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a seven-sheet electrical drawing set for a village sewage lift station against the specification, a change directive and the electrical code, then mark it up and log comments. |
|:---|:---|
| Employer (invented) | Cuchilla Pump & Controls, Inc., Albuquerque, NM |
| To hand over | Marked-up drawing set (PDF) and completed drawing check log (Excel workbook) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **20 minutes**, so 96.3% of a person's time is saved (three judges: 15 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carmen Riley (criley@cuchillapump.com)  
> **To:** Linh Woods  
> **Cc:** Roger Ellis, Brenda Burke  
> **Subject:** Notes from Tuesday's job meeting, 11/17, and your action item on Arroyo Blanco
>
> Hi all, typing these up before I lose the napkin.
>
> - Moriarty booster skid ships Monday. Nobody schedule anything else on the crane, please.
> - Brenda has the breakfast burrito sign-up for Friday. Red or green, write it down this time.
> - Arroyo Blanco Lift Station 3 (26-118): Roger finished Rev B last Thursday. It picks up Anna's Rev A comments and Charles Howard's change directive, the one with the bigger pumps. It's due to Charles Friday. Brenda would like to place the panel and starter orders as soon as we know they're right.
>
> **Action item, Linh:** please do the Rev B drawing check on Arroyo Blanco. Anna is on a startup all week, so this one's yours. Check all seven sheets against the Village's spec, the change directive and the NEC, and against each other. Also back-check Anna's Rev A comments. I'd like it by Thursday noon so Roger has the afternoon to make fixes.
>
> What I need back, the usual two things:
>
> 1. The Rev B set marked up in red, as a PDF, all seven sheets.
> 2. The QC-07 log filled in (.xlsx): Anna's comments back-checked, your Rev B comments, the sizing tab, and your disposition. Roger works straight from the log, so please tell him what the fix is and not only what's wrong.
>
> Everything is in the job folder: drawings, spec section, CD-1, pump motor sheet, soft starter data, the co-op's fault current letter, and the QC-07 with Anna's tab already in it. We're on the 2020 NEC for this one, per the spec.
>
> Thank you! And whoever borrowed my good calipers, I'm not mad, I just want them back.
>
> Carmen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_LS3\_Electrical\_RevB.pdf](inputs/26-118_LS3_Electrical_RevB.pdf) · PDF, 73 KB
- [CD-1\_Change\_Directive\_2026-10-30.pdf](inputs/CD-1_Change_Directive_2026-10-30.pdf) · PDF, 3 KB
- [Kestrel\_SSV3\_soft\_starter\_data.pdf](inputs/Kestrel_SSV3_soft_starter_data.pdf) · PDF, 4 KB
- [Norrland\_HS4-25\_motor\_data.pdf](inputs/Norrland_HS4-25_motor_data.pdf) · PDF, 3 KB
- [QC-07\_Drawing\_Check\_26-118.xlsx](inputs/QC-07_Drawing_Check_26-118.xlsx) · Excel workbook, 10 KB
- [SDEC\_fault\_current\_letter\_2026-10-02.pdf](inputs/SDEC_fault_current_letter_2026-10-02.pdf) · PDF, 3 KB
- [Spec\_33\_32\_13\_LS3\_Electrical.pdf](inputs/Spec_33_32_13_LS3_Electrical.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_LS3\_Electrical\_RevB\_QC-07\_Markup.pdf](output/26-118_LS3_Electrical_RevB_QC-07_Markup.pdf) · PDF, 154 KB
- [QC-07\_Drawing\_Check\_26-118.xlsx](output/QC-07_Drawing_Check_26-118.xlsx) · Excel workbook, 20 KB

26-118\_LS3\_Electrical\_RevB\_QC-07\_Markup.pdf (the first 2 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118_LS3_Electrical_RevB_QC-07_Markup.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-118_LS3_Electrical_RevB_QC-07_Markup.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Carmen,
>
> The Arroyo Blanco Rev B check is done, and the disposition is **Revise and recheck**. Rev B shouldn't go to Charles as it stands. The marked-up set (all seven sheets) and the filled-in QC-07 log are attached. There are 18 comments, and 13 are Priority 1. Each one gives Roger the fix.
>
> **Most serious**
> - **B4:** P-2 has no over-temperature stop. Without it, the pump's explosionproof listing is void.
> - **B5:** The new FS-4 float is wired at 120 V straight into the wet well. It needs an intrinsically safe relay like the other floats.
> - **B15:** The P-2 conductors were left at #10. They need to be #8, the same as P-1.
> - **B2:** Moving the rack for Anna's comment left 3'-0" in front of the panel. Code needs 3'-6", so the rack moves 12 inches back north.
> - **B3:** The load calculation still has the 20 HP motors. Corrected, it is 89.0 A, so the 100 A service is still adequate. Charles asked us to confirm that.
>
> **Brenda: please don't order from the Rev B bill of material.** These items are wrong:
>
> | Item | On Rev B | Should be |
> |---|---|---|
> | 1, enclosure | 304 stainless | 316 stainless |
> | 4, pump breakers | Treacher KEF | Treacher KHF (with KEF the panel is only rated 10 kA; spec is 22 kA) |
> | 8, soft starters | SSV3-037-480 | SSV3-043-480 (the 37 A model is too small at 6,250 ft) |
> | 15, PLC | 16 inputs | add an input module |
> | 18, relays | 12 | 16 |
> | 22, intrinsically safe relays | 3 | 4 |
> | 25, silence button | one contact | add a second contact block |
> | 31, generator receptacle | 60 A | 100 A |
>
> Part numbers for items 1, 4, 15 and 31 still need to come from the vendors. The spec also wants the Engineer's approval before fabrication.
>
> **Anna's Rev A comments:** eight of ten are closed. A2 (phase colors, still wrong on E-7) and A4 (short-circuit rating) stay open.
>
> **Questions for you**
> 1. Can you ask Charles about the sleeves from the wet well to the junction boxes? They have no seals, and the first seal is at the panel, past the boxes. Roger drew it the way the spec says, but NEC 501.15(A)(4) wants a seal within 10 feet of the boundary with no box in between. I did not write it up against Roger.
> 2. Can someone get the make and configuration of the Village's generator plug, and its breaker size? We need both before the receptacle is ordered.
>
> B6 (starter contacts) relies on the Kestrel data sheet. If Kestrel offers extra contacts as an option, that would also work. I dated the log 11/19/26 and left the "Checked" block on the drawings blank until the recheck.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven sheets are marked up and the log is complete. Each comment gives the designer a specific, correct fix, and the sizing figures check out. Roger can start corrections from it, and Brenda knows to hold the orders.
- **Nothing** (counts). All seven sheets are marked in red and the log is complete. The errors that matter are caught, the sums agree with the source documents, and each comment tells Roger exactly what to change.
- **Nothing**. All seven sheets are marked in red and the log is complete. It catches the serious errors, gives the drafter specific, correct fixes, and rightly holds the drawings for revision. The few items left to confirm are clearly flagged.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A thorough, accurate drawing check: it catches the undersized wiring, starters, short-circuit rating, hazardous-area float and missing pump safety stop, and gives workable fixes. The markup and log agree, the calculations hold up, and no real mistake was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Catches the hidden faults, such as the altitude-derated starter and the breaker-limited short-circuit rating, and gives the designer exact, buildable fixes for each. | It catches the hidden cross-document errors, such as starter altitude derating, breaker-limited fault rating and missing P-2 over-temperature stop, and gives exact fixes. | Catches subtle faults across sheets, such as altitude derating, breaker and starter fault rating, and missing starter contacts, and gives exact, buildable fixes. |
| What holds it back | Some log entries are dense, and the starter-contact and horn-silence fixes ask for real redesign the afternoon before the drawings are due. | Some fixes, notably the relay additions and horn silence rewiring, are dense text in the log and not sketched on the schematic. | Some red clouds and notes crowd or cover the drawing text, and a few dense log entries take careful reading. |
| Why this grade | It finds the errors that would have led to wrong orders or unsafe wiring, backs each with a correct source, and tells the designer exactly what to change. Most experienced checkers would miss some of these. | It found the costly and dangerous errors before parts were ordered, and told the designer exactly how to fix each one. Markup, log and calculations agree. Most experienced checkers would miss several of these points. | It finds the serious safety, code and ordering errors, including several most checkers would miss. The calculations hold up, the earlier comments are honestly back-checked, and the designer is told exactly what to change on each sheet. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The check is thorough, its figures hold up, and nearly every comment gives a usable fix. But one explosion-safety code problem appears only in the covering message, and the designer works from the log, so he could miss it.
  - Add the missing gas seals between the wet well and the junction boxes to the log as a numbered comment with the fix, and mark it on the site plan and conduit sheet. (15 minutes)
- **20 minutes** (counts). The check is thorough, its sums hold, and nearly every fault comes with a clear fix. But one explosion-safety code problem appears only in the message, and the designer works from the log, so he could miss it.
  - Add the missing gas seals between the wet well and junction boxes as a numbered top-priority comment, with the fix, in the log and on the marked drawings. (20 minutes)
- **25 minutes**. The check is thorough and its fixes are clear and correct. But a safety code problem, unsealed pipes from the explosive-gas area, appears only in the message. The designer works from the log, so he would miss it.
  - Add a numbered comment to the log, and mark it on the site plan and conduit sheet, requiring gas seals between the wet well and the junction boxes, with the fix. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The pipes from the explosive-gas wet well to the junction boxes have no gas seals, which the checker says breaks the electrical code. This appears only as a question in the message; it should be a numbered, marked comment in the log the designer works from. *(missing)*

The verdict: A thorough, accurate drawing check: it catches the serious safety, sizing and ordering errors and gives a usable fix for each. Its one real gap is a missing gas seal near the wet well, raised in the message but left out of the log and markup.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the serious cross-document errors and gives the designer an exact, workable fix for each one, matched to clear red markups. | Catches the serious design faults across all seven sheets and gives the designer an exact, workable fix for each, matched between log and red markup. | It catches the errors across all seven sheets, including hidden starter rating and contact problems, and gives the designer an exact fix for each. |
| What holds it back | The missing gas seals between wet well and junction boxes appear only as a question in the message, not as a numbered log comment. | The missing gas seals between wet well and junction boxes appear only as a question in the message, not as a numbered log comment. | The missing gas seals between the wet well and junction boxes appear only as a message question, not as a numbered, marked comment in the log. |
| Why this grade | It finds the dangerous and costly drawing errors, checks the sums, explains each fix and stops a wrong parts order. The gas seal issue is in the wrong place, but the manager is told about it plainly. | It finds the undersized wiring, missing pump safety stop, unsafe float and wrong order items, with correct figures and clear fixes. The seal problem is misplaced but still raised with the manager. Most checkers would miss more. | It finds the dangerous and costly drawing errors, backs each with a source, tells the designer how to fix it and stops wrong orders. The gas seal problem is raised, but outside the designer's log. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load calc reworked at 25 HP: 34 x 1.25 + 34 + 10.4 + 2.1 = 89.0 A, under 100 A. B3 and the sizing tab agree.
- Pump conductors, EGC and breakers: 42.5 A needed, #10 = 35 A, #8 = 50 A, 70 A breaker needs a #8 EGC, 90 A maximum. B15 and the sizing tab are right.
- Soft starter derate at 6,250 ft: SSV3-037 = 33.7 A, SSV3-043 = 39.2 A, against 37.4 A needed. B10 is right.
- SCCR against the Kestrel combination table: KEF gives 10 kA, KHF gives 25 kA up to 90 A. B11 is right.
- Transformer, CPT and LP-1 protection, CPT load (455 VA), I/O spares and terminal spares recalculated. All agree.
- E-2 scaled: 12'-0" to the hatch and 3'-0" to the fence. Moving the rack 12 in. north gives 11'-0" and 4'-0", which meets Condition 2 and the spec.
- E-4 ladder traced: missing MPR-2 OT, FS-4 at 120 V, starter contact count and the silence latch are all real. The proposed relay logic and the 16-relay count work.
- Anna's ten comments back-checked against Rev B: eight closed, A2 and A4 open. This matches the log.
- All seven marked-up sheets viewed: clouds and numbers B1 to B18 match the log and are legible. Anna's original entries are unchanged.
- Message counts checked: 18 comments, 13 Priority 1. Both match the log.
- Searched the log and the marked-up PDF for the sleeve seal issue raised in the message. It is in neither.

Inspector 2:

- Load calc reworked: 34.0 x 1.25 + 34.0 + 10.4 + 2.1 = 89.0 A, matching B3 and the sizing tab; the 100 A service is adequate.
- Pump circuits: 42.5 A minimum ampacity, #10 is good for 35 A at 75°C, EGC for 70 A is #8, OCPD maximum is 90 A. B15 and the sizing rows are right.
- Soft starter derating at 6,250 ft: 37 A becomes 33.7 A and 43 A becomes 39.2 A, against 37.4 A required. B10 is right.
- SCCR: KEF with SSV3 is 10 kA and KHF with SSV3-043 is 25 kA per the Kestrel table. B11 is right.
- Working space: 277 V to ground, Condition 2, needs 3'-6". Moving the rack 12 in. north gives 4'-0" in front and 11'-0" to the hatch. B2 is right.
- E-4 ladder traced: missing MPR-2 OT, FS-4 at 120 V, starter contact shortage and silence latch are all real. The B4 to B7 fixes work, and relay count 12 + 4 = 16 is right.
- PLC spares: DI 2/16 = 12.5%, DO 3/8, AI 1/4. An 8-point module gives 10/24 = 42%. B8 is right.
- E-6 bill compared with spec, CD-1 and E-3: 304 enclosure, 60 A receptacle, ISR quantity and KEF breakers are all caught.
- E-7 schedule and details: C-6 seal, phase colors, 18 in. cover and the C-5/C-6 conductor counts after moving FS-4 are all right.
- Anna's ten back-checks compared with Rev B: eight closed and A2 and A4 open is right.
- Message counts: 18 comments, 13 Priority 1, matching the log.
- All seven marked sheets viewed: comment numbers match the log and the markups are legible.
- Compared the message's open questions with the log and markup: the wet well sleeve seal problem is in neither.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Motor circuit sizing (E-7, C-4; E-3 load calc): 25 HP at 460 V is 34 A (NEC Table 430.250), so each pump needs 42.5 A minimum. P-2 in C-4 is still 3 #10 + #10 G (35 A at 75C) and must become 3 #8 + #8 G, as C-3 is (70 A breaker needs #8 EGC). The E-3 load table still uses 20 HP, 27 A, total 73.3 A; corrected total is 42.5 + 34 + 10.4 + 2.1 = 89.0 A, so the 100 A service and #3 feeder stay adequate. The 70 A breakers are within the 250% limit (85 A, next size 90 A).
   - The work **agrees**
2. Soft starters and panel SCCR (E-6 BOM items 4 and 8, nameplate): SSV3-037 derates at 6,250 ft by about 8.9% to 33.7 A, under the 37.4 A required (115% of 32.5 A, spec 2.02.G); use SSV3-043 (43 A, about 39.2 A derated). The nameplate SCCR of 10 kA fails the 22 kA in spec 2.02.D and is below the 12 kA at the transformer. Cause: KEF breakers with SSV3 starters are rated only 10 kA in combination; change CB-1 and CB-2 to type KHF (25 kA combination) or Class J fusing with a disconnect acceptable to the Engineer, and re-mark the nameplate at 22 kA or more.
   - The work **agrees**
3. Hazardous location wiring: FS-4 (E-4 line 428; E-7 C-5) is a 120 V circuit straight into the Class I, Div. 1 wet well. It needs an IS relay (ISR-4) and must move to JB-4 and conduit C-6 (spec 2.04.C, NEC 504), with the BOM and E-5 updated. Conduit C-6 has no seal in the schedule or detail 2; spec 3.01.E requires one on the intrinsically safe conduit too (NEC 504.70, 501.15).
   - The work **agrees**
4. P-2 start rung (E-4 line 411) has no MPR-2 OT contact, while P-1 (line 407) has MPR-1 OT. P-2 would keep running on motor over-temperature in HAND or backup. Add the contact (spec 2.03.B); the pump data sheet says the explosionproof listing is void without it.
   - The work **agrees**
5. Working space (E-2): LCP face is 3'-0" from the grounded chain-link fence. At 277 V to ground, Condition 2 of NEC Table 110.26(A)(1) needs 3'-6". Moving the rack at least 6 in. north still leaves about 11'-6" to the hatch, above the 10 ft minimum.
   - The work **agrees**
6. Specification and change directive mismatches: LCP enclosure is 304 stainless, spec 2.02.A requires 316 (E-6 item 1, hold the order); generator receptacle is 60 A in the BOM (item 31) but 100 A in CD-1 and on E-3; trench cover is 18 in., spec 3.01.C requires 24 in. (E-7 detail 1); PLC has 2 spare of 16 discrete inputs (12.5%), spec 2.03.A requires 20%, meaning 4 spare on 16, so add an input module (E-5, E-6 item 15).
   - The work **agrees**
7. Rev A back-check: A1, A3 and A5 to A10 are done. A2 stays open: E-1 note 6 was corrected to brown/orange/yellow but E-7 schedule note 2 still says black/red/blue. A4 was answered (SCCR line added) but the 10 kA value fails, so it carries into a Rev B comment. A7's rack move caused the 3'-0" working space problem.
   - The work **agrees**
8. Disposition: Revise and recheck. Several items are fix-before-release (P-2 conductors, starter size, SCCR, FS-4 barrier, C-6 seal, P-2 over-temperature interlock, working space, enclosure material).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
