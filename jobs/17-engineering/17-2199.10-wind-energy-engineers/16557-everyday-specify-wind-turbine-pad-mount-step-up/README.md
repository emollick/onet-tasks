# Specify wind turbine pad-mount step-up transformers

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Wind Energy Engineers](../README.md) › everyday assignment for O\*NET task 16557

> **O\*NET task:** Develop specifications for wind technology components, such as gearboxes, blades, generators, frequency converters, or pad transformers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the bid-ready purchase specification for 47 pad-mounted transformers at a Colorado wind farm, with a short calculation backing the rating, impedance and loss factors. |
|:---|:---|
| Employer (invented) | Talbot Hammond Constructors, Inc. (large EPC contractor), Jacksonville, FL |
| To hand over | Purchase specification with data sheet and bid forms (Word) and supporting calculation (Excel) |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **50 minutes**, so 97.5% of a person's time is saved (three judges: 50 minutes, 50 minutes, 55 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Grace Moore  
> **From:** Terrence Martinez  
> **Date:** Friday, December 11, 2026  
> **Re:** 26118 Landsman Flats: GSU transformer spec
>
> Grace,
>
> I'm on the Georgia job from Monday, so the pad-mount GSU spec for Landsman Flats is yours. Nothing is drafted. The inputs are all in and settled.
>
> What I need out of you:
>
> 1. **The purchase specification, 26118-E-SPC-0007 Rev A, in Word.** Complete, with the data sheet, the bidder's data and guarantee form, and the evaluation/exceptions attachment, laid out per ENG-STD-014. It should be something a transformer shop can price and build from without calling us.
> 2. **The backup calc, 26118-E-CAL-0014 Rev A, in Excel.** kVA rating, impedance, and the A and B loss factors. Keep it short, live formulas.
>
> Amber Abebe checks both and wants them by end of day Friday, December 18. Once she signs off, Katherine Griffin in Procurement sends the spec to four manufacturers on January 6. The calc stays in house. Commercial terms are Katherine's, so leave those out.
>
> In the folder:
>
> - ENG-STD-014, our spec standard
> - Design basis memo, Rev 2
> - Norvanta's transformer interface document for the turbine
> - Exhibit B-4 Section 7, the Owner's GSU requirements
> - Caleb Diaz's collector study results, with the turbine schedule
> - The Owner's power duration table, for the loss factors
> - Matt Stephens' email with pad limits, with Otis Harvey's delivery plan below it
>
> Don't go looking for an old spec to mark up. Our last pad-mounts were mineral oil units for a solar job, and you'd spend longer fixing it than writing this one.
>
> Where the inputs leave a design choice open, make the call and write it in. Put your name in the Prepared block and leave Checked and Approved blank.
>
> Terrence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26118-E-CAL-0011\_R1\_Collector\_Study\_Results.xlsx](inputs/26118-E-CAL-0011_R1_Collector_Study_Results.xlsx) · Excel workbook, 17 KB
- [26118-G-DBM-0001\_R2\_Design\_Basis.docx](inputs/26118-G-DBM-0001_R2_Design_Basis.docx) · Word document, 40 KB
- [ENG-STD-014\_R6\_Purchase\_Specifications.docx](inputs/ENG-STD-014_R6_Purchase_Specifications.docx) · Word document, 40 KB
- [LFW\_EPC\_Exhibit\_B-4\_Section\_7\_GSU.pdf](inputs/LFW_EPC_Exhibit_B-4_Section_7_GSU.pdf) · PDF, 49 KB
- [LFW\_WTG\_Power\_Duration\_P50.csv](inputs/LFW_WTG_Power_Duration_P50.csv) · CSV table, 1 KB
- [NWS-0417-US\_R05\_MV\_Transformer\_Interface.pdf](inputs/NWS-0417-US_R05_MV_Transformer_Interface.pdf) · PDF, 67 KB
- [RE\_26118\_GSU\_pad\_limits\_and\_delivery.eml](inputs/RE_26118_GSU_pad_limits_and_delivery.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26118-E-CAL-0014\_RA.xlsx](output/26118-E-CAL-0014_RA.xlsx) · Excel workbook, 24 KB
- [26118-E-SPC-0007\_RA.docx](output/26118-E-SPC-0007_RA.docx) · Word document, 375 KB

26118-E-SPC-0007\_RA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26118-E-SPC-0007_RA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26118-E-SPC-0007_RA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished both files: the GSU purchase specification in Word (31 pages with the three attachments) and the backup calc in Excel with live formulas. They are ready for Amber Abebe's check. I reviewed the spec as a LibreOffice PDF, not in Word itself. In Word, select all and press F9 once so the contents page and cross-references refresh.
>
> | Value | Result | Basis |
> |---|---|---|
> | Nameplate | 3,300 kVA | 3,111 kVA at the turbine, corrected for 1,482 m and 32 °C average, needs 3,270 kVA |
> | Nominal impedance | 6.25% ±7.5% | The turbine breaker's 50 kA limit needs at least 5.97%; Caleb's study holds up to 6.50% |
> | Factor A / Factor B | \$3,070/kW / \$890/kW | Exact values are 3,066.12 and 886.20 |
> | Quantity | 47 | 45 installed plus 2 spares, in lots of 16, 15 and 16 |
>
> The usual 5.75% impedance would give 51.9 kA and fail. The 6.0% in the study passes with almost no margin.
>
> **For Amber to check: my design choices where the inputs were open**
> - **HV terminals:** these are 600 A deadbreak, because loop current reaches 427 A. The loop bus, bushings and ground path are set at 16 kA for 0.5 s, against a 15.0 kA maximum.
> - **Switch:** it needs a 16 kA fault-closing rating, or fuse let-through data proving a lower rating is safe. I allowed the second route because switches of this type may be rated lower.
> - **Cold start:** natural ester is solid or nearly so at -34 °C. Units must energize at that temperature, and bidders state the lowest temperature for operating the switch and fuses. Operations will have to live with that limit.
> - **Relay curve:** I wrote out the standard U3 formula for bidders. Please confirm it matches Caleb's relay.
> - **My own figures:**
>   - 5-year outdoor storage for the spares
>   - first-unit tests done by December 17, 2027
>   - review and notice periods
>   - some test limits, such as the tank leak test and power factor
>   - minimum base width of 88 in, worked out from Matt's 4 in bearing rule
>
> **Before the January 6 release**
> 1. **Matt Stephens:** the inputs give conduit sizes but not positions, and I assumed the pad opening is centered on the base. I suggest sending drawing 26118-C-DWG-0120 with the bid package.
> 2. **Katherine Griffin:** three items border on commercial terms: the warranty period, DAP delivery, and the use of A and B for losses above guarantee. The purchase order needs matching wording.
>
> The spec does not name the turbine supplier or type, cite the prime contract, or show the Owner's energy value, discount rate or duration table. The calc does contain them, so it must stay in house.
>
> Files are in output/:
> - 26118-E-SPC-0007_RA.docx
> - 26118-E-CAL-0014_RA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 1 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The specification and calculation are complete, agree with the source documents and can be priced from. One table entry skips a drawing review the Owner's contract requires, and it needs correcting before bidders see it.
  - In the table of supplier documents, change the certified outline drawing (S2) from "Record" to "Review", so the Owner sees it before foundation pads are built from it. (5 minutes)
- **5 minutes** (counts). The specification and calculation are complete, agree with each other and match the source documents. One table entry would let a key drawing skip the review the Owner's contract requires; it is a quick correction.
  - In the table of documents the manufacturer must send, change the certified outline drawing from "Record" to "Review", so the Owner sees it before the foundation pads are built. (5 minutes)
- **5 minutes**. The specification and calculation are complete, agree with each other and match the source documents. One table entry skips a drawing review the Owner's contract requires, and foundations depend on that drawing. Correcting it is quick.
  - In the list of supplier documents, change the certified outline drawing (S2) from "Record" to "Review", so the Owner and Buyer check it before foundation pads are built. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The submittal table marks the manufacturer's certified outline drawing "Record", so nobody reviews it before the foundation pads are built from it. The Owner's contract requires that drawing to go to the Owner for review, so it should be marked "Review". *(fact or figure)*

The verdict: The specification and calculation are complete, consistent and correct on rating, impedance, loss factors, quantities and site limits, and keep confidential data out. One fix is needed before issue: the certified outline drawing must be marked for review, not just for record.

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
| What it does best | It turns scattered inputs into a complete, numbered specification with correct rating, impedance and loss factors that a transformer shop can price from. | It turns scattered inputs into a complete, consistent specification, with correct rating, impedance and loss factors backed by a short live calculation. | It turns scattered inputs into a complete, correctly rated specification a transformer shop could price, backed by a short live calculation. |
| What holds it back | The certified outline drawing is marked for record only, so the Owner's contractual review is skipped before foundation pads are built. | The certified outline drawing is marked "Record", so the Owner's required review before pads are built from it is missed. | The certified outline drawing is marked "Record", so the Owner's contractual review is skipped before the pads are built from it. |
| Why this grade | The key numbers are right, confidential data stays out, and all forms are usable. The one real mistake is a single table entry the internal checker can correct before bids go out. | A manufacturer could price and build from this. It avoids the usual traps, including the common impedance that would overload the turbine breaker. The one wrong label matters, but it is a one-word fix at the planned internal check. | The rating, impedance and loss factors are right, confidential data stays out, and almost every input is carried through. The one significant error is a single table entry that the planned internal check can correct before bidding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The rating, impedance, loss factors and almost all requirements are right and complete. Two short fixes remain: makers need confirmed cable positions in the pad, and the Owner must get its review of the final outline drawing.
  - Get the pad drawing from the civil lead, confirm the opening is centered, and put the real conduit positions or the drawing reference into the specification and its figure. (40 minutes)
  - Change the certified outline drawing from "Record" to "Review", so the Owner gets its contractual review before pad work relies on it, and check the dates still fit. (10 minutes)
- **50 minutes** (counts). The ratings, loss factors, limits and forms are sound and agree with the source files. But bidders must fit a pad already molded, and its opening position is assumed and its conduit positions are missing.
  - Get the pad drawing from the civil lead, confirm the opening is centered, and put the real conduit positions and drawing reference into the specification. (40 minutes)
  - Mark the certified outline drawing for review instead of record, so the Owner gets its contractual review before pad work relies on it. (10 minutes)
- **55 minutes**. The rating, impedance, loss factors and nearly all requirements are right and complete. But manufacturers lack real cable positions for a pad already fixed, and one key drawing skips the review the Owner's contract requires.
  - Get the real cable-pipe positions and confirm the pad opening's location from the civil pad drawing, then put them in the specification, its figure and data sheet, citing the drawing. (45 minutes)
  - Mark the final certified outline drawing for review instead of record only, so the Owner gets its contractual 10-business-day review before pad work relies on it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The specification gives conduit counts and sizes but not their positions, promising them only after the order, and never cites the pad drawing. It also states the author's guess that the pad opening is centered as a fixed limit. Bidders need the real positions. *(missing)*
2. The certified outline drawing, with final base size, weight and center of gravity, is listed as "Record" and goes straight to pad work. The Owner's requirements call for a 10-business-day Owner review, so it should be marked for review. *(reasoning or advice)*

Slips that would do no harm:

1. The data sheet should repeat every value the buyer sets, but omits the 60 Hz rated frequency, the turbine's fault contribution and the harmonic currents by order. They do appear in the main clauses, so bidders can still find them. *(missing)*

The verdict: A thorough, well-organized specification whose rating, impedance, loss factors, quantities and delivery dates all check out against a live calculation. Before release it needs the real cable conduit positions and an Owner review of the certified outline drawing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It gets the rating, impedance and loss factors right with live formulas, and turns scattered inputs into clear, numbered requirements a manufacturer can price. | It gets the rating, impedance and loss factors right with live formulas, and turns every input into clear, numbered, checkable requirements. | It gets the rating, impedance and loss factors right with live formulas, and turns scattered inputs into numbered, buildable requirements with complete bid forms. |
| What holds it back | Conduit positions are missing, a guessed centered pad opening is written as a fixed limit, and the certified outline skips the Owner's review. | Conduit positions are left until after order, a centered pad opening is stated as fixed, and the certified outline skips Owner review. | Conduit positions are missing and the pad opening is assumed centered, while the certified outline drawing skips the Owner's required review. |
| Why this grade | The key numbers are right, the usual impedance trap is caught, and confidential data stays out. The pad-position gap is flagged in the message, and both main faults are quick fixes at the planned check. | The key numbers are right, the specification is complete and confidential data stays out. The conduit gap is flagged in the message with a fix, and the review slip is one table entry the checker can correct. | The key numbers are right, confidential data stays out of the specification, and a factory could price from it. The conduit gap is flagged in the message; the drawing-review slip is not, but a checker can fix both quickly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- kVA rating reworked: 3,111.1 kVA / (0.98072 x 0.97) = 3,270 kVA, rounded up to 3,300 kVA; matches spec and calc, and adding the corrections gives the same rating
- Impedance reworked: 50 kA limit with -7.5% tolerance needs at least 5.97% nominal; 6.25% gives 47.8 kA and sits inside the 5.75-6.50% study range; correct
- Factors A and B recomputed from the CSV: 3,066.12 and 886.20, rounding to 3,070 and 890; table hours sum to 8,760; correct
- Workbook formulas and named ranges traced and converted in LibreOffice: no errors, all checks read OK
- Quantity and lots checked against the BUILD rows: 45 + 2 spares = 47, in lots of 16/15/16; dates, weekdays and 3-week windows correct
- Submittal dates counted from March 15, 2027 and April 17, 2028: all bracketed dates correct
- Section 3 values and harmonic table compared with the design basis, turbine interface document and collector study: all match
- Exhibit B-4 Section 7 requirements (taps, sound, liquid, switch, fuses, gauges, tests, spares, warranty) traced into the spec: all present
- U3 relay formula, tap voltages, inrush currents, 40 kA peak and harmonic loss factor checked: correct
- Confidentiality search of the docx: no turbine supplier or type, prime contract, energy value or discount rate found
- All 31 rendered pages viewed as thumbnails and both figures at full size: nothing overlapping; figure dimensions match 5.5.1
- Attachment A compared with sections 3 to 6: listed values agree, but some Buyer-specified values are missing

Inspector 2:

- Rating recomputed: 3,111.1 kVA at the turbine, 1,482 m and 32 °C average, gives 3,264 to 3,270 kVA depending on how the corrections combine. 3,300 kVA is correct either way.
- Impedance recomputed: 5.52% actual minimum, 5.97% nominal minimum. 6.25% ±7.5% gives 47.8 kA at worst, within the 50 kA limit. Correct.
- Factors A and B recomputed from the CSV: 3,066.12 and 886.20, rounded to 3,070 and 890. Table hours total 8,760. Correct.
- Calc workbook: formulas, named ranges and cached values traced. No errors found; formulas are live.
- Quantities, lots and spares checked against the turbine schedule and Exhibit B-4: 45 + 2, lots of 16/15/16, 5 fuse sets. Correct.
- Delivery dates and submittal due dates recalculated from March 15, 2027 and April 17, 2028. Correct.
- Pad, conduit, weight and envelope limits, and Figure A-2, checked against Matt Stephens' email. They agree.
- Turbine interface values (harmonics, contacts, LV lugs, shield, 1.10 pu duty) checked against NWS-0417-US. They agree.
- U3 relay formula, inrush currents, HV peak current and harmonic loss factor recomputed. Correct.
- Section order, cover, header, attachments, banned wording and confidentiality checked against ENG-STD-014. No supplier or turbine type name, energy value or prime contract citation found in the spec.
- Exhibit B-4 Section 7 checked clause by clause against the spec. One gap found, in the drawing review (7.8.3).
- All 31 rendered pages and both figures viewed. No overlaps or unreadable parts seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nameplate rating 3,300 kVA, KNAN, 65 C average winding rise. 2,800 kW / 0.90 = 3,111 kVA; highest built pad 4,862 ft = 1,482 m gives 1.93% altitude correction; 32 C maximum 24-h average gives 3.0%; 3,111/(0.9807 x 0.97) = 3,270 kVA (3,272 if the percentages are added), rounded up to the next 50 = 3,300. Rated current about 2,761 A at 690 V and 55.2 A at 34.5 kV.
   - The work **agrees**
2. Nominal impedance 6.0% on 3,300 kVA, tolerance +/-7.5% (a stated nominal from 6.0% to 6.5% is acceptable). 50 kA limit at the LV terminals with infinite bus and minimum tolerance needs at least 2,761/50,000/0.925 = 5.97%; 6.0% gives 49.8 kA, the customary 5.75% gives 51.9 kA and fails. The collector study is valid for 5.75% to 6.50%.
   - The work **agrees**
3. Loss factors A = \$3,070/kW and B = \$890/kW. Present worth factor for 25 years at 7.5% = 11.147; A = 8.76 MWh x \$31.40 x 11.147 = \$3,066; equivalent load-loss hours on 3,300 kVA at 0.98 pf from the power duration table = 2,532 h/yr, so B = 2.532 x 31.40 x 11.147 = \$886. Only A and B appear in the specification; energy value, discount rate and duration table stay out of it.
   - The work **agrees**
4. Quantity 47: 45 turbines with status BUILD (deleted T-12 and T-31 and alternates T-48 to T-51 excluded) plus 2 spares (one per 25 or fraction). Lots: Lot 1 circuits A+B = 16 from April 17, 2028; Lot 2 C+D = 15 from May 15, 2028; Lot 3 E+F = 14 plus 2 spares = 16 from June 12, 2028. Fuse spares: 5 three-phase sets of each type.
   - The work **agrees**
5. HV side: 34.5 kV delta, 150 kV BIL, dead-front loop feed (six bushings) on every unit, 600 A class IEEE 386 interfaces because the loop bus carries up to 427 A (200 A class is not enough); short-time rating above the 14.7 kA three-phase / 15.0 kA line-to-ground duty; taps +/-2 x 2.5% (36,225 / 35,363 / 34,500 / 33,638 / 32,775 V). Elbows and arresters are supplied by the Contractor, not the Seller.
   - The work **agrees**
6. LV side: 690Y/398 V solidly grounded wye, Dyn1, 30 kV BIL at minimum, fully rated X0, grounded electrostatic shield, terminals for 8 x 750 kcmil per phase, step-up duty with continuous operation at 1.10 pu LV voltage and full load, harmonic spectrum about 3.3% THD.
   - The work **agrees**
7. Unusual service conditions stated for design: altitude to 1,482 m (4,862 ft), 43 C maximum and 32 C 24-h average ambient, and -34 C minimum, which calls for a stated cold-start or cold-storage requirement with natural ester liquid; frequent load cycling.
   - The work **agrees**
8. Interface limits carried over: envelope 104 x 108 x 92 in, base 92 x 60 in, opening 80 x 22 in, 27,000 lb filled, HV left / LV right, four fail-safe contacts (temperature high, temperature high-high, level low, pressure high) and one Pt100 to the turbine controller; certified outline within 8 weeks after purchase order. Turbine type name and manufacturer's document are not disclosed to bidders.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
