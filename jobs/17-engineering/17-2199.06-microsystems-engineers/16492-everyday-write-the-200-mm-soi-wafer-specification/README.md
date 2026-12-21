# Write the 200 mm SOI wafer specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16492

> **O\*NET task:** Create or maintain formal engineering documents, such as schematics, bills of materials, components or materials specifications, or packaging requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a controlled purchase specification for a new 200 mm silicon-on-insulator wafer, with an internal sheet showing where each limit comes from and which supplier options it needs. |
|:---|:---|
| Employer (invented) | Precita Instruments, Inc. (seismic accelerometer maker), San Francisco, CA |
| To hand over | Word material specification with figure, and Excel basis sheet |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **30 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Rahman  
> **To:** Benjamin Johnson  
> **Cc:** Peggy George  
> **Date:** Tuesday, February 10, 2026, 11:52 AM  
> **Subject:** FW: 200 mm SOI, need a spec I can send out
>
> Ben, between reviews so this is quick. Can you take it?
>
> I need the purchase spec for the 200 mm SOI wafer, complete, Rev A, in the current DOC-003 format. Word file. Also the basis sheet on form F1, filled in, Excel.
>
> It's a new part. Peggy reserved MS-0147, P/N 610-0147-01, ECO-2026-014. Start from MS-0112 Rev C but leave that one alone, it stays live for the last Arroyo Seco builds. Tuan's memo has what the die needs and Cedar Mill's document has what their line will take. Victoria wants the open spec actions from her NCR log picked up, plus her notes on the second tab.
>
> The spec goes out to both wafer houses. The basis sheet stays in the building.
>
> To me by noon Thursday so it makes Friday's change board. Signatures and effective date blank please.
>
> Thx  
> R
>
> ---------- Forwarded message ----------  
> **From:** Marisol Gray  
> **To:** Rebecca Rahman  
> **Date:** Tuesday, February 10, 2026, 9:17 AM  
> **Subject:** 200 mm SOI, need a spec I can send out
>
> Rebecca,
>
> Laurentide and Hokuei both want the SM4 wafer business, but neither will quote firm without a controlled spec. Lead times are 14 and 16 weeks, so the RFQ has to leave here Tuesday the 17th if we want the first 75 wafers at Cedar Mill before July.
>
> Their capability answers are in the attached sheet. If one of our limits pushes either of them off their standard product, I need to know which limit and which option, because it goes on the RFQ as its own line.
>
> Marisol
>
> Marisol Gray, Supply Chain  
> Precita Instruments, Inc., San Francisco  
> marisol.gray@precitainstruments.com
>
> **Attachments:** MS-0112_RevC.docx, DOC-003_RevF_Material_Specifications.pdf, DOC-003-F1_Basis_sheet_blank.xlsx, EM-0461_SM4_wafer_needs.pdf, CMF-SM-200_Rev7_Starting_Material.pdf, RFI-2026-003_supplier_capability.xlsx, NCR_log_MS-0112.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CMF-SM-200\_Rev7\_Starting\_Material.pdf](inputs/CMF-SM-200_Rev7_Starting_Material.pdf) · PDF, 39 KB
- [DOC-003-F1\_Basis\_sheet\_blank.xlsx](inputs/DOC-003-F1_Basis_sheet_blank.xlsx) · Excel workbook, 7 KB
- [DOC-003\_RevF\_Material\_Specifications.pdf](inputs/DOC-003_RevF_Material_Specifications.pdf) · PDF, 44 KB
- [EM-0461\_SM4\_wafer\_needs.pdf](inputs/EM-0461_SM4_wafer_needs.pdf) · PDF, 47 KB
- [MS-0112\_RevC.docx](inputs/MS-0112_RevC.docx) · Word document, 137 KB
- [NCR\_log\_MS-0112.xlsx](inputs/NCR_log_MS-0112.xlsx) · Excel workbook, 8 KB
- [RFI-2026-003\_supplier\_capability.xlsx](inputs/RFI-2026-003_supplier_capability.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-0147\_RevA.docx](output/MS-0147_RevA.docx) · Word document, 297 KB
- [MS-0147\_RevA\_Basis.xlsx](output/MS-0147_RevA_Basis.xlsx) · Excel workbook, 16 KB

MS-0147\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MS-0147_RevA.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MS-0147_RevA.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> MS-0147 Rev A and its basis sheet are ready for Friday's change board. Signatures, effective date and the Rev A history date are blank. MS-0112 Rev C is unchanged. The spec can go to both wafer houses once it is released. The basis sheet has prices and design numbers, so keep it in the building.
>
> **For Marisol: neither house meets the spec with its standard product**
>
> | Source | Limit | Option for the RFQ | Charge |
> |---|---|---|---|
> | Laurentide | Back surface data matrix ID (R30) | -DM | US\$650 setup |
> | Laurentide | Nine thickness sites per wafer (R15, R16) | -9S | None, must be on the order |
> | Hokuei | Handle 725 ±10 µm (R8), which also keeps total thickness within 800 µm (R18) | -T10 | +4 % |
> | Hokuei | Handle resistivity 1 to 20 Ω·cm (R6) | -R20 | None, must be on the order |
> | Both | Back surface oxide kept, not stripped (R23) | State it on the order | None |
>
> The RFI did not ask about some items, mainly wafer-by-wafer buried oxide and resistivity data. The "RFQ options" tab lists what each house should confirm in its quote.
>
> **Limits that changed most from Rev C**
> - **Device layer:** 60.0 ±0.6 µm at every site, with a range of 1.0 µm maximum within a wafer.
> - **Buried oxide:** 2.00 ±0.10 µm. Tuan's capacitance budget sets the bottom and Cedar Mill's release process sets the top. Laurentide's standard tolerance just fits.
> - **Back oxide:** now kept, where Rev C had it stripped. Stripped wafers would fail Cedar Mill's 60 µm bow limit.
> - **No margin on spring alignment:** notch error plus bond rotation uses all of Tuan's 2.0°.
>
> All of Victoria's open NCR actions and her five notes are in. The "Trace" tab shows where each one went.
>
> **Please have these confirmed before release**
> 1. **Victoria:** Are "LS" and "HW" acceptable as supplier codes at the start of wafer IDs? LS follows Rev C; I made up HW for Hokuei.
> 2. **Victoria:** Can the certificate go to Cedar Mill as well as to us? I assumed yes, because it carries the surface metals results they need for each lot.
> 3. **Victoria:** Are the inspection frequencies for edge profile, chips, cracks and surface condition right? Rev C gave none, so I set them.
> 4. **Tuan:** Do the site angles run counterclockwise from the notch, viewed from the device side? His memo doesn't say.
> 5. **Henry, with Cedar Mill:** Are thickness variation, bow and warp read inside the 95 mm radius? I assumed so.
> 6. **Peggy:** Are the titles of SEMI T7 and MF1152 correct? They are new to this spec and I had no catalog to check against.
>
> I dated the basis sheet 12 Feb; change it if you file on another day.
>
> Ben
>
> Files are in /work/output:
> - MS-0147_RevA.docx
> - MS-0147_RevA_Basis.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The limits, calculations, supplier options and open quality actions agree with the source documents. The one confirmed slip is a wrong source reference in an internal note; it changes no limit, code or supplier instruction.
- **Nothing** (counts). The limits match what the chip and the production line need, and the supplier options are listed for the quote request. The one wrong source note sits in an internal sheet and changes nothing anyone does.
- **Nothing**. The limits trace correctly to the source documents, the calculations hold, and the supplier options are listed. The one wrong citation sits in an internal note already flagged for confirmation, and changes nothing anyone orders or approves.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The basis workbook's Trace tab says the supplier code LS is used in the old specification, MS-0112. That document contains no supplier codes; LS for Laurentide comes from the supplier quality nonconformance log, which should be cited instead. *(fact or figure)*

The verdict: The specification is complete and ready for review: its limits trace correctly to the die and production-line needs, and the supplier options are identified and kept off the outgoing document. The only fault found is a harmless wrong source citation in the internal workbook.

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
| What it does best | Every limit is worked from the real need with worst-case arithmetic, and supplier options are pulled out ready for the quote request. | Every limit is correctly worked out from the die and factory needs at worst case, and checked against both suppliers' standard products. | Every limit is worked from the die and factory needs at worst case, including the handle tolerance that keeps total thickness under 800 µm. |
| What holds it back | The basis sheet is dense and prints very small, and one supplier code is credited to the wrong source document. | Several assumptions, such as supplier codes in wafer IDs and unverified standard titles, sit on the workbook's last tab and still need confirming. | The basis workbook is dense and small in print, and it cites the wrong source for one supplier code. |
| Why this grade | The specification can go to both suppliers as it stands. Limits are correct, confidential reasoning stays out, all quality actions are closed, and the internal sheet shows which supplier needs which option. The only confirmed slip is harmless. | The specification can go to both suppliers as written. Its limits are right, internal information stays out, and past quality problems are addressed. The workbook lists exactly which options to order. The only confirmed slip is a harmless citation. | The specification can go to both suppliers as it stands, with correct limits and nothing confidential in it. The internal sheet shows which supplier needs which paid option. The only confirmed error is a harmless citation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The limits match what the design and factory need, and the supplier options are right. The unsuitable oxygen test is carried over from the live specification, and the workbook already lists it as a question for both suppliers.
- **Nothing** (the middle answer). Limits match the design memo and factory rules, and the supplier options are right. The oxygen test wording comes from the live older specification, and the workbook already lists it as a question for both suppliers.
- **Nothing**. The limits match the source documents and the arithmetic holds. The oxygen test wording comes unchanged from the live specification, and the workbook already lists it as a question for both suppliers. Remaining confirmations belong to the normal sign-off.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Keep the infrared oxygen test for the handle wafer only, name a suitable method such as SIMS for the device wafer, and update the specification, workbook and covering message.
- **30 minutes** (counts). Keep the infrared test for the handle wafer only, name a suitable oxygen test for the device wafer (such as SIMS, SEMI MF1366), and update the specification, workbook and message.
- **35 minutes**. Give the device wafer its own oxygen test suited to heavily doped silicon, such as SIMS, then update the specification, method list and workbook, and flag it in the message.

### Confirmed mistakes

Mistakes that matter:

1. The specification requires an infrared oxygen test (SEMI MF1188) on both wafers, but it does not work on the heavily doped device wafer. That wafer needs another method. The author noted this only in the internal workbook, not in the covering message. *(does not work)*

The verdict: The specification and basis sheet are complete, the limits are correctly worked out, and each supplier's needed options are clearly listed. One fault needs fixing before release: the oxygen test it requires cannot properly measure the heavily doped device wafer.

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
| What it does best | Every limit is worked out from the real design and factory needs at worst case, with each supplier's shortfall and option clearly named. | Every limit traces correctly to the die, line or parent need, with worst-case arithmetic and clear supplier options for the RFQ. | Every limit is worked out from the die and factory needs at worst case, then checked against both suppliers, with the needed order options named. |
| What holds it back | It keeps an infrared oxygen test that does not work on the heavily doped device wafer, and flags this only inside the workbook. | The spec calls for an infrared oxygen test that cannot read the heavily doped device wafer, and the covering message does not say so. | It keeps an infrared oxygen test that does not work on the heavily doped device wafer, and flags this only in the internal workbook. |
| Why this grade | The specification is complete, correctly calculated and nearly ready for the change board, with supplier options and open questions set out plainly. The oxygen test flaw was inherited from the old specification and is easily fixed. | The limits, stack-up, supplier options and quality actions are right and ready for the change board. The one real flaw, an unsuitable oxygen test inherited from the old spec, is noted internally and easily fixed. | The critical limits are correct, the open quality actions are closed, and purchasing gets a clear list of supplier options. The unsuitable oxygen test was inherited from the old specification and is easily fixed before release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Buried oxide floor recalculated from 7.65 pF and 0.42 mm²: 1.896 µm, so 1.90 to 2.10 µm is right. Capacitance is 7.63 pF at 1.90 µm and 8.06 pF at 1.80 µm
- Device layer: 1.0 % of 60 µm = ±0.6 µm; range 4.0 µm/min × 15 s = 1.0 µm. Both agree with the spec
- Worst-case stack: 735 + 60.6 + 2.10 + 2.20 = 799.9 µm, inside 800. Hokuei standard ±15 handle reaches 804.7 µm and fails. Both agree with the basis sheet
- Notch error 1.0° + bond rotation 1.0° = 2.0°, which meets the memo limit with no margin, and this is disclosed
- Every Cedar Mill limit for bonded SOI, plus marking, packing, label, data file and delivery address, checked against MS-0147: all present and correct
- All seven NCR spec actions and all five of Victoria Fields's notes traced into the spec: all present
- Rev C carry-over limits, construction text and sampling frequencies compared line by line: correct, and changes are explained
- Supplier capability compared row by row with the RFI sheet: the five RFQ lines (-DM, -9S, -T10, -R20, back oxide kept) are right and I found no others
- Budgetary totals recalculated: US\$30,275 and US\$28,236, correct
- DOC-003 format checked: header, footer, title block, section order, R1 to R30 without gaps, (C) marks, blank signatures and dates, no prices or design budgets in the spec. All in order
- Figure 1 checked against the table and site definitions: dimensions, site numbers and counterclockwise angles agree, and labels are legible
- All pages of both files viewed: no clipped or overlapping text that loses content
- Supplier code LS confirmed in the Rev C figure, as the message says

Inspector 2:

- Device layer limit: 60 µm × 1.0 % = ±0.6 µm at every site. Matches R15.
- Thickness range: 4.0 µm/min × 15 s = 1.0 µm. Matches R16.
- Buried oxide: the 7.65 pF budget on 0.42 mm² gives 1.896 µm minimum and the release process gives 2.10 µm maximum, so 2.00 ±0.10 µm. Matches R10. The quoted 7.63 pF and 8.06 pF also check.
- Total thickness stack: ±10 µm handle reaches 799.9 µm and passes; Hokuei's standard ±15 µm reaches 804.7 µm and fails. R8, R18 and the -T10 option are right.
- Spring alignment: 1.0° notch + 1.0° rotation = 2.0°. Matches EM-0461 section 4, and the lack of margin is disclosed.
- Cedar Mill section 2 limits (diameter, total thickness, TTV, bow, warp, terrace, back oxide, voids, particles, metals including Ca) all appear correctly in the spec.
- Cedar Mill marking, packing, label, shelf life, ship-to address and data file requirements are all in sections 6 to 8.
- Both suppliers' RFI answers compared line by line with R1 to R30: the options needed are Laurentide -DM and -9S, Hokuei -T10 and -R20, plus back oxide kept. All are reported correctly in the message and the workbook.
- Cost figures recalculated: US\$30,275 and US\$28,236 for 75 wafers, US\$403.67 and US\$376.48 each. Correct.
- All seven NCR entries with a spec action and Victoria's five notes traced to the spec. All are present.
- DOC-003 format: section order, header, footer, title block, approvers, R numbering without gaps, (C) marks, and blank signatures and effective date. All conform.
- Confidentiality: no prices, option suffixes, capacitance budget or etch data in the Word file, and no parent figure or hidden text left in the package.
- Figure 1 checked against the table: dimensions agree, the nine site positions and counterclockwise numbering match section 3, and all labels are readable.
- Verification methods checked for fit to the material: R9 names a method that does not suit the heavily doped device wafer.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Device layer 60 ±0.6 µm at every site: scale factor is proportional to thickness and the memo allocates ±1.0 % (EM-0461 s1). Suppliers' standard ±0.5 µm meets it; DOC-003 5.1 says do not tighten to supplier capability. Critical.
   - The work **agrees**
2. Device layer range within a wafer 1.0 µm maximum: 4.0 µm/min × 15 s landing spread (CMF-SM-200 s4). Critical; Rev C had 2.0 µm.
   - The work **agrees**
3. Buried oxide 2.0 ±0.1 µm: minimum from 3.9 × 8.854e-12 × 0.42e-6 m² / 7.65 pF = 1.896 µm; maximum 2.10 µm from release VHF-2. Critical, nine sites on every wafer; Rev C had ±0.2 µm on 2 wafers per lot.
   - The work **agrees**
4. Handle 725 ±10 µm, since all layers must total 750 to 800 µm: 735 + 2.1 + 60.6 + 2.2 back oxide = 799.9 µm; ±15 µm would reach about 805 µm. Handle p-type boron, 1 to 20 Ω·cm (floor from EM-0461 s5, ceiling and type from CMF-SM-200 s5).
   - The work **agrees**
5. Back surface polished with thermal oxide kept (2.2 µm maximum, nominally matching the 2.0 µm buried oxide), reversing Rev C's stripped back. Bow within ±60 µm and warp 80 µm maximum, every wafer; stripped wafers bow about 140 to 160 µm.
   - The work **agrees**
6. Notch &lt;110> ±1° plus device-to-handle rotation ±1.0° meets the 2.0° worst-case need. Other line limits: TTV 6 µm, terrace 1.5 to 3.0 mm, 5 mm edge exclusion (95 mm radius), 30 particles at 0.3 µm and larger, metals 5e10 atoms/cm² each including Ca, no void of 0.5 mm or larger.
   - The work **agrees**
7. Off-standard items for the RFQ: Laurentide needs -DM (T7 back mark, US\$650 setup) and -9S (nine-site data, no charge). Hokuei needs -T10 (handle ±10 µm, +4 %) and -R20 (handle 1 to 20 Ω·cm, no charge). These appear on the basis sheet, not in the specification.
   - The work **agrees**
8. NCR actions and notes picked up: void size limit by scanning acoustic on every wafer; thickness data by wafer and site; edge chips 0.25 mm radial maximum and no cracks; device side away from H-bar, slot order; final clean date and shelf life; unique IDs. Ship to Cedar Mill, data to both addresses 2 working days ahead, no Precita receiving inspection or Z1.4, Caldera removed as a source.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
