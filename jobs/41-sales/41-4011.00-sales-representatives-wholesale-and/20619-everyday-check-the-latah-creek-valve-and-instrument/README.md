# Check the Latah Creek valve and instrument list

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products](../README.md) › everyday assignment for O\*NET task 20619

> **O\*NET task:** Verify accuracy of materials lists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a contractor's valve and instrument list against the drawings, spec and ordering guide, then return a corrected list and a change sheet. |
|:---|:---|
| Employer (invented) | Selkirk Flow Supply, Spokane, WA |
| To hand over | Excel workbook with corrected materials list and change sheet |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5.5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Cheyenne Riley, Technical Sales  
> **From:** Gloria Spencer, Inside Sales Manager, Selkirk Flow Supply  
> **Date:** Tuesday, September 15, 2026  
> **Re:** Garland Job 2631, Latah Creek Metal Finishing: check the valve and instrument list
>
> Cheyenne,
>
> Joseph Delgado at Garland sent his valve and instrument list for the Latah Creek neutralization system. He wants it checked before we price it, and it all goes on one PO. Read his email first; it sets out who buys what.
>
> Check every line against the Rev B P&IDs, the P-400 spec and the engineer's instrument data. Confirm tags, counts, sizes, materials and part numbers. Part numbers have to build from our ordering guide, Section 4.
>
> Send me one Excel workbook with two sheets:
>
> 1. **Corrected list.** The whole list, not just the lines you touched, in Garland's layout and with his item numbers. Add a column showing whether each line is OK, changed, added or deleted. Christine Crabtree will price straight from this sheet, so it has to be complete and orderable as it stands.
> 2. **Changes.** One row for each change: Garland's item number, what his list says, what it should be, and the reason with the drawing, spec paragraph or guide section. Leave a blank column for Joseph to initial. This goes to him, so write it for him.
>
> No prices or lead times. Christine has those.
>
> I need it by noon Thursday.
>
> Gloria
>
> **Files**
> - Delgado_email_2026-09-14.eml
> - Garland_2631_Valve_Instrument_List.xlsx
> - LCMF_PID_P-101_to_P-103_RevB.pdf
> - LCMF_Spec_P-400.pdf
> - LCMF_Instrument_Data_RevB.xlsx
> - Selkirk_Ordering_Guide_Sec4.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Delgado\_email\_2026-09-14.eml](inputs/Delgado_email_2026-09-14.eml) · email, 1 KB
- [Garland\_2631\_Valve\_Instrument\_List.xlsx](inputs/Garland_2631_Valve_Instrument_List.xlsx) · Excel workbook, 9 KB
- [LCMF\_Instrument\_Data\_RevB.xlsx](inputs/LCMF_Instrument_Data_RevB.xlsx) · Excel workbook, 7 KB
- [LCMF\_PID\_P-101\_to\_P-103\_RevB.pdf](inputs/LCMF_PID_P-101_to_P-103_RevB.pdf) · PDF, 25 KB
- [LCMF\_Spec\_P-400.pdf](inputs/LCMF_Spec_P-400.pdf) · PDF, 4 KB
- [Selkirk\_Ordering\_Guide\_Sec4.pdf](inputs/Selkirk_Ordering_Guide_Sec4.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Garland\_2631\_Valve\_Instrument\_List\_Checked.xlsx](output/Garland_2631_Valve_Instrument_List_Checked.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Gloria,
>
> The Garland list for Job 2631 is checked, and Christine can price from the Corrected List sheet. Of Joseph's 52 items, 33 are OK, 17 changed and 2 are deleted. I added 5 lines. Every tag in our scope on the Rev B drawings is now on the list once, and every part number builds from Section 4.
>
> **Changes that matter most**
> - **XV-146 (26A):** it has to fail open. Joseph had it as spring close, like the other two actuated valves.
> - **BV-1201 (1A):** this is a caustic valve, listed in acid materials. It is now PVC/EPDM.
> - **YS-1105 (6):** the part number had EPDM seals on acid service. It is now FKM.
> - **Caustic feed (9, 15, 19, 21, 52):** Rev B took these lines from 1/2" to 3/4". The valves, quill and spare kit follow. BV-1209 stays 1/2" (9A).
> - **Short on his list:**
>   - one 2" ball valve (24)
>   - gauge root valves BV-1406A/B (25)
>   - air drop valve BV-1603C (46)
>   - second pH sensor AE-140B (35)
>   - four meter grounding rings (31A) and four more meter gaskets (27)
> - **Coming off:**
>   - 14 butterfly valve gaskets, which would make those valves leak (29)
>   - a duplicate BV-1407 (48)
>   - two low-level floats deleted at Rev B (34)
>
> The other changes are the two-channel pH analyzer (37A), the 0-160 psi gauges (38) and the superseded float switch numbers (33, 34).
>
> **For Christine:** the two deleted lines stay on the sheet so Joseph's numbering holds. They are struck through at quantity 0 and should not be priced.
>
> **For Joseph:** the Changes sheet has 25 rows for him to initial. Four of the added lines (1A, 9A, 26A, 37A) are splits of his own items, not extra material, and the sheet says so.
>
> **One open question for Joseph:** are 500 mL and 1000 mL right for the calibration columns (items 12 and 13)? The drawings and spec give no volume, so I kept his sizes and marked them OK. The Changes sheet asks him to confirm they suit his metering pumps. Please get his answer before the PO is placed.
>
> The workbook is `output/Garland_2631_Valve_Instrument_List_Checked.xlsx`.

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

- **Nothing**. Every quantity, size, material and part number agrees with the drawings, spec and ordering guide. The list can be priced as it stands, and each change is explained clearly enough for the customer to initial.
- **Nothing** (counts). Every line agrees with the drawings, spec, instrument data and ordering guide. The list is complete and can be priced as it stands, and each change is clearly explained for the customer to initial.
- **Nothing**. Every line matches the drawings, spec and instrument data, and every part number builds from the ordering guide. The list is complete enough to price from, and the changes sheet explains each correction clearly for the customer to initial.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The corrected list matches the latest drawings, specification and ordering guide on every count, size, material and part number, and can be priced as it stands. Each change is clearly explained and sourced for the customer to initial. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every error in Garland's list, including the hidden ones like grounding rings, extra gaskets and superseded float switches, with correct orderable part numbers. | It catches every error in the contractor's list, including easily missed grounding rings, extra gaskets and the fail-open valve, with correct orderable part numbers. | Catches every planted and revision-driven error, including grounding rings, the extra meter gaskets and the fail-open valve, with correct orderable part numbers. |
| What holds it back | The printed pages use small type, and a few reason cells are tight, so Joseph's sign-off sheet is dense on paper. | Changes that split one item across two rows take some cross-reading, and the printed text is small and tight in places. | Splitting lines creates "added" rows that are not extra items, and the reference cells and small print are somewhat dense. |
| Why this grade | Every quantity, size, material and part number I checked matches the drawings, spec and guide. Pricing can start straight from it, and the customer can sign each change. Most professionals would miss at least one item. | Every count, size, material and part number agrees with the drawings, spec and ordering guide. The list can be priced as it stands, and the customer gets clear, sourced reasons to initial. Most professionals would miss at least one item. | Every line matches the drawings, spec and ordering guide, so pricing can start at once. The contractor gets a plain, sourced reason for each change. Most experienced reps would miss at least one knock-on correction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The corrected list matches the drawings, spec and instrument data, and its part numbers follow the ordering guide. Every change is explained for the contractor to initial, so it can be priced and sent as it stands.
- **Nothing** (counts). The corrected list matches the drawings, spec, instrument data and ordering guide on every tag, count, size and part number. Each change is explained for Joseph to initial, so pricing can start from it now.
- **Nothing**. I checked the list against the drawings, spec, instrument data and ordering guide. Counts, sizes, materials and part numbers are right. Each change is explained for the contractor to initial, so pricing can start from it now.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The corrected list matches the Rev B drawings, spec and instrument data on every tag, count, size and material, and every part number builds from the ordering guide. Each change is explained and sourced for the customer to initial. No mistakes were found.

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
| What it does best | It catches every real discrepancy, including the fail-open valve, grounding rings with extra gaskets, and superseded part numbers, each with a drawing or spec reference. | It catches every planted and knock-on error, including grounding rings, doubled meter gaskets, the fail-open valve and the 1/2" exception, each with a source. | It catches every mismatch between list, drawings, spec and ordering guide, including the fail-open valve, grounding rings and harmful butterfly gaskets, with correct part numbers. |
| What holds it back | Calibration columns are marked OK on the pricing sheet although their volume is unconfirmed; the question appears only in a header note and the message. | The calibration column sizes are marked OK on the priced sheet although they are still an open question for the contractor. | Split items create extra "added" rows and a 25-row change sheet with small, tight print, so Joseph has slightly more to work through. |
| Why this grade | Every line was checked and corrected properly, and the list can be priced as it stands. The contractor can initial each clearly explained change. Most experienced people would miss at least one of these traps. | Every line matches the drawings, spec and ordering guide, so it can be priced as it stands. The contractor gets clear, sourced reasons to initial. Most experienced people would miss at least one of these corrections. | The corrected list is complete and can be priced as it stands. Every change is right, explained plainly and traced to its source. Most experienced people would miss at least one of these buried errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own corrected list from the Rev B P&IDs, spec P-400, the instrument data and guide Section 4 before opening the work: it matches on every line for tags, quantity, size, material and part number.
- Scripted the tag comparison: every in-scope valve and in-line device tag on P-101, P-102 and P-103 is on the list once, with none missing and none extra. Instrument tags match the Rev B instrument data.
- Expanded the A/B/C tags and compared them with the quantity on each tagged line: all agree.
- Checked each part number against the guide keys, including the 3/4" caustic parts, SC and SO actuators, GR-200-H, FS-2 floats, PHA-2-24D and PG4-160-G: all can be ordered.
- Checked gaskets, rings and bolting: 8 meter gaskets, 4 rings, 4 flange bolt kits, 7 lug kits and no butterfly valve gaskets. This agrees with spec 3.3 and 4.1 and guide 4.2 and 4.6.
- Checked spares against spec 5.1: one of each pH sensor model, plus FKM 1/2" and EPDM 3/4" kits. Correct.
- Compared the original list with the corrected list cell by cell: every difference is highlighted, has a status and has a row on the Changes sheet. No unrecorded edits.
- Counted the statuses: 33 OK, 17 changed, 2 deleted, 5 added, and 25 rows on the Changes sheet. All agree with the message.
- Checked the reasons and the drawing, spec and guide references on the Changes sheet against the sources: they are accurate.
- Looked at all page images: headings, the blank initial column and the struck-through deleted lines are there and readable. No prices or lead times are included.

Inspector 2:

- Took every device tag off P-101, P-102 and P-103 Rev B and compared with the Corrected List: every tag in Selkirk's scope appears once and the quantities match.
- Checked line sizes against Rev B, Note 1 and the 1/2" callouts: caustic items 9, 15, 19 and 21 are correctly 3/4", and BV-1209 and BV-1215 stay 1/2".
- Checked body and elastomer against the pipe class for each line (A1, C1, W1, CW, IA): all correct, including BV-1201 and YS-1105.
- Built every part number from Ordering Guide Section 4, including superseded numbers: all are valid and match their descriptions.
- Checked fail positions: XV-131 and XV-145 are FC (SC), XV-146 is FO (SO). All correct.
- Checked gaskets, bolts and grounding rings against Spec 3.3 and 4.1 and Guide 4.2 and 4.6: 8 gaskets, 4 rings, 4 flange kits, 7 lug kits and no butterfly valve gaskets. All correct.
- Checked instrument ranges, cable lengths, channels and deleted tags against Instrument Data Rev B: all correct.
- Checked spares against Spec 5.1: two pH sensors, one 1/2" FKM kit and one 3/4" EPDM kit. Correct.
- Compared the submitted list with Garland's original cell by cell: every value change is flagged, and every changed, added or deleted item has a row on the Changes sheet.
- Checked the message's counts (33 OK, 17 changed, 2 deleted, 5 added, 25 change rows): all agree with the workbook.
- Checked the Changes sheet's 'your list says' entries, reasons and citations against the sources: no errors found.
- Looked at all four page images: text is readable, the blank initial column is there, and there are no prices or lead times.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rev B caustic lines 1203, 1204 and 1206 are 3/4", but the list still has 1/2". Item 9 splits: BV-1209 stays 1/2" (TB-1ES-050, qty 1); BV-1207A/B, 1213A/B and 1217 become TB-1ES-075, qty 5. Item 15 becomes RV-1ES-075 (2), item 19 BP-1ES-075 (1), item 21 IQ-1E-075 (1), item 52 spare kit RK-E-075 (1). BV-1215, CC-1208 and PD-1212 stay 1/2".
   - The work **agrees**
2. Materials by pipe class: item 1 splits into BV-1101 TB-2VS-200 (1) and BV-1201 on caustic TB-1ES-200 PVC/EPDM (1). Item 6, YS-1105 on acid, has an EPDM part number against an FKM description; correct to TY-2VS-100-20.
   - The work **agrees**
3. Counts from P-102 and P-103: item 24 2" ball valves 5 to 6; item 25 1/2" threaded valves 3 to 5 (BV-1406A/B missing); item 48 deleted because it repeats BV-1407 in item 25; item 46 1/2" bronze valves 3 to 4 (BV-1603C missing).
   - The work **agrees**
4. Item 26: XV-146 fails open on P-102, so it is TA-1ES-200-SO-24D-LS (1). XV-131 and XV-145 stay TA-1ES-200-SC-24D-LS (2).
   - The work **agrees**
5. Mag meters FIT-131 and FIT-150 in PVC pipe need grounding rings, which are missing: add GR-200-H, qty 4. Item 27 gaskets GK-E-200 go from 4 to 8 (four per meter with rings). Bolt kits stay at 4. Item 29, 14 butterfly valve gaskets GK-E-300, is deleted because the liner is the seal (spec 3.3, guide 4.2).
   - The work **agrees**
6. Rev B instruments: item 34 drops deleted LSLL-110/120, 4 to 2; item 35 becomes AE-140A/B, PHS-I-30 qty 2; item 37 splits into AIT-140 PHA-2-24D (1) and AIT-150 PHA-1-24D (1); item 38 gauges become 0-160 psi, PG4-160-G (2).
   - The work **agrees**
7. Superseded float switches: item 33 FS-1-H-40 becomes FS-2-H-40 (4); item 34 FS-1-L-40 becomes FS-2-L-40 (2), guide 4.12.
   - The work **agrees**
8. Net result: 19 of Garland's 52 lines change, including 2 deleted (29 and 48), and 5 lines are added (four splits plus grounding rings). The final list has 55 active lines and 128 pieces, against 132 pieces on the original. The other 33 lines are correct as listed. Line count varies if same-part lines are grouped differently; totals by part number do not.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
