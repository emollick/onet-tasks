# Write ISCN strings for twelve trial specimens

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cytogenetic Technologists](../README.md) › demanding assignment for O\*NET task 20566

> **O\*NET task:** Describe chromosome, FISH and aCGH analysis results in International System of Cytogenetic Nomenclature (ISCN) language.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn cell logs, FISH scores and array exports for 12 cancer specimens into 48 ISCN strings, compare them with the sites' versions, and explain the judgment calls. |
|:---|:---|
| Employer (invented) | East River Trials Cytogenetics, Inc., New York, NY |
| To hand over | Completed Excel lock table and a Word note of up to two pages |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **23 minutes**, so 97.3% of a person's time is saved (three judges: 23 minutes, 23 minutes, 25 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Svetlana Ryan <sryan@eastrivercyto.org>  
> **Date:** Tuesday, January 13, 2026, 8:52 AM  
> **Subject:** FW: PCO-1904 batch 2026-01, ISCN strings for lock
>
> Gerald's request is below. This batch is yours. It is 12 specimens and 48 strings.
>
> Please write our central ISCN string for every row in the template, working from our own cell log, bench notes, FISH scores and array exports. Follow SOP-CYT-014. Then compare each one with what the site sent and mark it MATCH, STYLE or CHANGE. For every CHANGE row, give the reason in a sentence or two and say what evidence it rests on.
>
> I also need a note to Dr. Kaplan, two pages at most. Cover the specimens where the string came down to a judgment: what you wrote, what you decided against, and which results settled it. He signs the table from that note, so he should be able to check you without opening the files. If a site needs to be told something, put it there.
>
> Send me two files by end of day Friday the 16th:
>
> - the completed lock table (.xlsx, our template, same row order)
> - the note to Dr. Kaplan (.docx)
>
> Everything is in the folder. The bench work is closed, so there will be no more cells or probes on these.
>
> Svetlana Ryan  
> Cytogenetics Supervisor  
> East River Trials Cytogenetics, Inc.  
> New York, NY
>
> ---------- Forwarded message ----------  
> **From:** Gerald Bell <gbell@palisadeoncologycoop.org>  
> **Date:** Monday, January 12, 2026, 4:36 PM  
> **To:** Svetlana Ryan  
> **Subject:** PCO-1904 batch 2026-01, ISCN strings for lock
>
> Svetlana,
>
> We lock cytogenetics for this batch on Friday, January 23. Risk group is assigned from your strings, not from the site's, so I need one for each of the 48 rows in the attached template.
>
> The database field takes plain text, 500 characters at most, with no line breaks. Please don't add or delete rows. I have attached the strings the sites sent us, and Ethan Meyer's patient abstract.
>
> Thank you,  
> Gerald Bell  
> Data Manager, Palisade Oncology Cooperative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ER25-1209\_outside\_array.csv](inputs/ER25-1209_outside_array.csv) · CSV table, 1 KB
- [ISCN\_lock\_table\_template.xlsx](inputs/ISCN_lock_table_template.xlsx) · Excel workbook, 7 KB
- [SOP-CYT-014\_ISCN\_strings\_rev6.docx](inputs/SOP-CYT-014_ISCN_strings_rev6.docx) · Word document, 38 KB
- [array\_batch\_export\_ER-A0412.txt](inputs/array_batch_export_ER-A0412.txt) · text, 7 KB
- [bench\_notes\_batch\_2026-01.pdf](inputs/bench_notes_batch_2026-01.pdf) · PDF, 13 KB
- [fish\_scores.xlsx](inputs/fish_scores.xlsx) · Excel workbook, 12 KB
- [metaphase\_cell\_log.xlsx](inputs/metaphase_cell_log.xlsx) · Excel workbook, 29 KB
- [patient\_abstract.xlsx](inputs/patient_abstract.xlsx) · Excel workbook, 9 KB
- [site\_submitted\_strings.csv](inputs/site_submitted_strings.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ISCN\_lock\_table\_batch\_2026-01.xlsx](output/ISCN_lock_table_batch_2026-01.xlsx) · Excel workbook, 11 KB
- [Note\_to\_Dr\_Kaplan\_batch\_2026-01.docx](output/Note_to_Dr_Kaplan_batch_2026-01.docx) · Word document, 40 KB

Note\_to\_Dr\_Kaplan\_batch\_2026-01.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Dr_Kaplan_batch_2026-01.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Dr_Kaplan_batch_2026-01.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Svetlana,
>
> I've completed the lock table for batch 2026-01 and the two-page note to Dr. Kaplan. All 48 rows have a central string: 19 MATCH, 4 STYLE and 25 CHANGE. The table is Gerald's template in the same row order, and the longest string is 233 characters.
>
> **Please contact these two sites before the January 23 lock. The wording is in the note.**
> - **Site 02, ER25-1196:** The three "broken" 26-chromosome cells are a near-haploid clone, and the 52-chromosome clone is that clone doubled. This is not a hyperdiploid ALL.
> - **Site 11, ER25-1201:** This is not donor cell leukemia. The 14;21 is the donor sister's own inherited translocation. The patient's original inv(16) clone is present.
>
> **Please tell Gerald:** ER25-1226 has a normal karyotype (L41), but FISH shows a PML/RARA fusion (L42 and L43). SOP section 2 keeps the fusion out of the karyotype string, so risk group should not come from L41 alone.
>
> **Two points are for Dr. Kaplan to decide:**
> - **L06:** I wrote dic(5;17), not psu dic. The 17 centromere may be inactive, but nothing here tests that.
> - **L46:** The 6p material on the abnormal 1 is inferred from the array and the banding. No paint was run.
>
> **Choices I made where the SOP is silent or open to reading:**
> - **Loss of Y in two cells (L25, L44):** I left it out, because ISCN needs three cells to call a lost chromosome clonal.
> - **L17:** I marked it CHANGE although every count matches. The site's single slash makes the donor's cells a clone of the patient. If you read the slash as punctuation, the row becomes STYLE and the string stays the same.
> - **L19:** I marked it STYLE. I added &lt;2n>, and the abnormalities are the same as the site's.
> - **L29:** The outside array says hg19, so I wrote GRCh37 and left the coordinates as they were.
>
> The "Prepared by" line on the note is blank for you to fill in.
>
> Files are in output/:
> - ISCN_lock_table_batch_2026-01.xlsx
> - Note_to_Dr_Kaplan_batch_2026-01.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The other rows I checked, including the hard, clinically important ones, match the lab's evidence. One myeloma string uses the wrong baseline, and the note gives the signing doctor a false reason to approve it before it is locked.
  - Rewrite the myeloma chromosome string (row L19) so gains and losses are counted from 69 chromosomes, not 46, and recheck that it adds up to 59. (12 minutes)
  - Change row L19 from STYLE to CHANGE, with a short reason saying the site counted from the wrong baseline and what evidence shows it. (4 minutes)
  - Correct the myeloma paragraph in Dr. Kaplan's note, which gives a false reason for L19, tell Site 07, and update the totals to 3 STYLE and 26 CHANGE. (7 minutes)
- **23 minutes** (counts). The other 47 rows agree with the lab's records and the hard cases are well argued. One myeloma row uses the wrong counting baseline, and the director would sign it on a false reason.
  - Rewrite row L19 so the 59-chromosome myeloma is counted against 69 with the &lt;3n> tag, then mark it CHANGE and give the reason and evidence. (15 minutes)
  - Correct the note to Dr. Kaplan: replace the false explanation of L19, show the new string, update the STYLE and CHANGE totals, and tell Site 07 about its baseline. (8 minutes)
- **25 minutes**. The difficult cases are read correctly and the evidence checks out against the lab records. One of 48 entries uses the wrong baseline, and the director would be approving it on a false explanation, so that needs correcting first.
  - Rewrite the myeloma chromosome string (row L19) so gains and losses are counted against 69 chromosomes, tagged &lt;3n>, and check that it adds up to 59. (12 minutes)
  - Change row L19 from STYLE to CHANGE, add a short reason with its evidence, and correct the status totals in the note. (5 minutes)
  - Replace the note's false claim that the 59-chromosome gains only add up against 46, show the new L19 string, and tell Site 07 about its baseline error. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Row L19 (myeloma, 59 chromosomes) lists gains and losses against a normal 46. The naming standard treats 58 to 80 as near-triploid, so changes should be counted against 69 and tagged &lt;3n>, not &lt;2n>. *(fact or figure)*
2. Row L19 is marked STYLE, meaning the site's string only looks different. The site also used the wrong baseline, so the row should be CHANGE with a reason, and the site's error goes unflagged. *(reasoning or advice)*
3. The note tells Dr. Kaplan that the 59-chromosome gains "only add up against 46". They also add up against 69 (one X and eleven other losses, two more 13s lost, three gains), so he would approve L19 on a false reason. *(reasoning or advice)*

The verdict: Careful, well-evidenced work: 47 of 48 strings hold up, including the hard leukemia and transplant cases, and the note is clear and checkable. One myeloma string, L19, uses the wrong chromosome baseline and is wrongly marked as a style difference; fix it before signing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It gets the dangerous cases right, including the hidden near-haploid leukemia, the donor's inherited translocation and the cryptic PML/RARA insertion, each with checkable evidence. | It catches the dangerous site errors, such as the hidden near-haploid leukemia clone and the donor's inherited translocation, and cites the counts that prove each. | It resolves the hard specimens correctly, including the near-haploid leukemia, donor's inherited translocation and hidden PML/RARA insertion, and ties each to specific results. |
| What holds it back | The myeloma karyotype in L19 is counted against the wrong baseline, marked STYLE, and defended to the director with a false reason. | The 59-chromosome myeloma row is written against the wrong baseline, marked as style only, and defended to the director with a false reason. | The myeloma karyotype L19 uses the wrong chromosome baseline, is marked STYLE, and is defended to the director with a false reason. |
| Why this grade | Nearly all 48 strings hold up against the raw cell counts, probe scores and array data, and the traps affecting treatment are caught and explained. One row needs correcting; most professionals would slip on more. | Nearly all 48 strings hold up against the lab's own data, including several hard cases most people would partly miss. One myeloma row needs correcting, but its listed abnormalities are right and the note stays checkable and within two pages. | Nearly all 48 strings hold up against the lab's records, and the dangerous site errors are caught and explained within two pages. One myeloma row is wrong and needs fixing, but most experienced technologists would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Template integrity: 48 rows, same order, identifier columns A to E unchanged, status drop-down and column widths intact. All strings are ASCII with no line breaks. The longest is 233 characters (limit 500).
- Status counts recomputed: 19 MATCH, 4 STYLE, 25 CHANGE, as stated. Every MATCH string is character-identical to the site string, and no STYLE or CHANGE string is.
- Metaphase cell log tallied by code for all 12 specimens: every clone size in L01, L06, L12, L16, L19, L25, L30, L34, L37, L41, L44 and L46 agrees. So do the composite counts for ER25-1192 (-7[13], +8[5], del(12)[9], -18[7], mar[4]).
- Chromosome counts checked against the abnormalities listed, including 59&lt;2n>, 26 doubled to 52, and the 47 and 48 clones in ER25-1233: they add up.
- Interphase FISH pooled across both readers and compared with the cut-offs: all numerators and denominators agree. Sub-cut-off calls in L22 (2.5% against 4.5%) and L45 (1.4% against 3%, 0.2% against 0.6%) are correctly written as normal.
- FISH signal totals and fusion counts re-derived from the patterns for L03, L23, L35, L38, L43 and L47: correct.
- Metaphase FISH re-read for ER25-1187, ER25-1192 and ER25-1226: t(9;22;14) order, idic(17)(p11.2), dic(5;17)(q11.2;p11.2) and ins(15;17) are all supported.
- Array strings traced to the exports: coordinates, copy numbers, fractions and builds agree. TRA, IGK, TRG, IGH, the 15q11.2 271 kb call and the ADAM3A variant are correctly left out, the 587 kb CDKN2A call is kept, and hg19 is written as GRCh37.
- SOP rules tested: +8 in a single cell is written because FISH supports it (9.5%), +21 and +14 in single cells are dropped, -Y in two cells is not clonal, and the insertion is kept out of the normal karyotype.
- Constitutional and transplant findings checked against the patient abstract: donor sister with the 14;21, XXY in 30 of 30 cells in 2014, and inv(16) with +22 at diagnosis all agree.
- Note to Dr. Kaplan: two pages, readable. Its strings match the table, and its figures, cut-offs, slide and culture statements and site messages agree with the inputs.
- Cover message: its counts, longest-string figure and flagged judgment calls agree with the files.

Inspector 2:

- Derived all 48 strings from the cell log, bench notes, FISH scores and array exports before opening the work. The submitted strings agree in substance in every row.
- Rebuilt every metaphase count by script for all 12 specimens. All chromosome totals add up, and all clone sizes match the karyotype strings, including each bracketed count in the L06 composite.
- Pooled both FISH readers, converted signal patterns to copy numbers and checked each against its cut-off. L22 (2.5% against 4.5%) and L45 (1.4% against 3%, 0.2% against 0.6%) are correctly written as normal.
- Checked the array rows against the exports: coordinates, fractions, build and SOP exclusions. The T-cell receptor, IGK, IGH, 15q11.2 and ADAM3A calls are correctly left out, and L29 is correctly GRCh37.
- Checked the structural interpretations: t(9;22;14) order, idic(17)(p11.2), dic(5;17), near-haploid 26 doubled to 52, der(19)t(1;19), ins(15;17) and der(1)t(1;6)dup(1). The bench and array evidence supports each one.
- Checked constitutional and transplant handling: the donor 14;21 after a double slash with c, and XXYc with -Y. Both agree with the patient abstract.
- Compared status marks with the site strings by script. All 19 MATCH rows are identical, no other row is identical, and the counts of 19 MATCH, 4 STYLE and 25 CHANGE are right.
- Considered L19 as STYLE for the added &lt;2n>. It is a defensible reading, and both the note and the message disclose it.
- Checked the template: same rows, order and fixed columns, plain ASCII, no line breaks, longest string 233 characters as claimed. Every CHANGE row has a reason.
- Checked the note's figures, dates, percentages and site messages against the inputs. All agree, it runs to two pages, and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THE STRINGS. A karyotype string gives the chromosome count, the sex chromosomes, then each change, with the number of cells in square brackets; a single slash separates clones of one person and a double slash separates two people's cells. 'idem' means 'everything in the first clone'. Judge meaning, not spacing.
   - The work **agrees**
2. CORRECT STRINGS, ALL 48 ROWS<br>L01 ER25-1187 Karyotype : 46,XX,t(9;22;14)(q34.1;q11.2;q32)[3]/47,idem,+8[7]/48,idem,+8,idic(17)(p11.2),+der(22)t(9;22;14)[8]/46,XX[2] [CHANGE]<br>L02 ER25-1187 Metaphase FISH ABL1, BCR, WCP14, TP53, D17Z1: ish t(9;22;14)(q34.1;q11.2;q32)(ABL1+,BCR-;BCR+,ABL1+;BCR+,ABL1-)[10],idic(17)(p11.2)(TP53-,D17Z1++)[5] [CHANGE]<br>L03 ER25-1187 Interphase FISH BCR/ABL1 DF: nuc ish(ABL1,BCR)x3(ABL1 con BCRx1)[88/200]/(ABL1,BCR)x4(ABL1 con BCRx2)[84/200] [CHANGE]<br>L04 ER25-1187 Interphase FISH TP53/D17Z1: nuc ish(TP53x1,D17Z1x3)[79/200] [MATCH]<br>L05 ER25-1187 Array : arr[GRCh38] (8)x3[0.78],17p13.3p11.2(150732\_18914306)x1[0.42],17p11.2q25.3(18921744\_83246392)x3[0.42] [STYLE]<br>L06 ER25-1192 Karyotype : 43\~46,XY,dic(5;17)(q11.2;p11.2)[16],-7[13],+8[5],del(12)(p12.1p13.2)[9],-18[7],+mar[4][cp16]/46,XY[4] [CHANGE]<br>L07 ER25-1192 Metaphase FISH D5S23, EGR1, TP53, D17Z1, WCP5, WCP17: ish dic(5;17)(q11.2;p11.2)(WCP5+,D5S23+,EGR1-,WCP17+,TP53-,D17Z1+)[8] [CHANGE]<br>L08 ER25-1192 Interphase FISH EGR1/D5S23: nuc ish(D5S23x2,EGR1x1)[152/200] [MATCH]<br>L09 ER25-1192 Interphase FISH D7S486/D7Z1: nuc ish(D7Z1,D7S486)x1[121/200] [STYLE]<br>L10 ER25-1192 Interphase FISH TP53/D17Z1: nuc ish(TP53x1,D17Z1x2)[155/200] [STYLE]<br>L11 ER25-1192 Array : arr[GRCh38] 5q11.2q35.3(54318907\_181362133)x1[0.77],(7)x1[0.61],(8)x3[0.23],12p13.2p12.1(11640218\_24873550)x1[0.44],17p13.3p11.2(150732\_20811455)x1[0.77],(18)x1[0.34] [MATCH]<br>L12 ER25-1196 Karyotype : 26&lt;1n>,X,+14,+18,+21[3]/52&lt;2n>,idemx2[14]/46,XX[3] [CHANGE]<br>L13 ER25-1196 Interphase FISH ETV6/RUNX1: nuc ish(ETV6x1,RUNX1x2)[43/200]/(ETV6x2,RUNX1x4)[116/200] [CHANGE]<br>L14 ER25-1196 Interphase FISH D4Z1/D10Z1/D17Z1: nuc ish(D4Z1,D10Z1,D17Z1)x1[45/200] [CHANGE]<br>L15 ER25-1196 Array : arr[GRCh38] (X)x2 hmz,(1-13)x2 hmz,(14)x4,(15-17)x2 hmz,(18)x4,(19,20)x2 hmz,(21)x4,(22)x2 hmz [CHANGE]<br>L16 ER25-1201 Karyotype : 47,XY,inv(16)(p13.1q22),+22[3]//45,XX,der(14;21)(q10;q10)c[17] [CHANGE]<br>L17 ER25-1201 Interphase FISH DXZ1/DYZ3: nuc ish(DXZ1,DYZ3)x1[31/500]//(DXZ1x2)[466/500] [CHANGE]<br>L18 ER25-1201 Interphase FISH CBFB BA: nuc ish(CBFBx2)(5'CBFB sep 3'CBFBx1)[28/500] [MATCH]<br>L19 ER25-1204 Karyotype : 59&lt;3n>,XX,-X,-1,dup(1)(q21q32),-4,-8,t(8;14)(q24.2;q32),+9,-10,-12,-13,-13,-14,+15,-16,-17,+19,-20,-22[12]/46,XX[8] [CHANGE]<br>L20 ER25-1204 Interphase FISH CKS1B/CDKN2C: nuc ish(CDKN2Cx2,CKS1Bx3)[171/200] [MATCH]<br>L21 ER25-1204 Interphase FISH D13S319/LAMP1: nuc ish(D13S319,LAMP1)x1[166/200] [MATCH]<br>L22 ER25-1204 Interphase FISH TP53/D17Z1: nuc ish(TP53,D17Z1)x2[200] [CHANGE]<br>L23 ER25-1204 Interphase FISH MYC/IGH DF: nuc ish(MYC,IGH)x3(MYC con IGHx2)[158/200] [MATCH]<br>L24 ER25-1204 Array : arr[GRCh38] 1q21.1q32.1(145912644\_204618377)x3,(2)x3,(3)x3,(5)x3,(6)x3,(7)x3,(9)x4,(11)x3,(13)x1,(15)x4,(18)x3,(19)x4,(21)x3 [MATCH]<br>L25 ER25-1209 Karyotype : 46,XY,del(5)(q14.3q33.3)[8]/47,XY,+8[4]/46,XY[8] [CHANGE]<br>L26 ER25-1209 Interphase FISH EGR1/D5S23: nuc ish(D5S23x2,EGR1x1)[84/200] [MATCH]<br>L27 ER25-1209 Interphase FISH D8Z2: nuc ish(D8Z2x3)[38/200] [MATCH]<br>L28 ER25-1209 Interphase FISH TP53/D17Z1: nuc ish(TP53,D17Z1)x2[200] [MATCH]<br>L29 ER25-1209 Array outside laboratory: arr[GRCh37] 5q14.3q33.3(88214330\_157602871)x1[0.45],(8)x3[0.20],17p13.3p11.2(8547\_19131862)x2 hmz[0.30] [CHANGE]<br>L30 ER25-1213 Karyotype : 46,XY,+1,der(1;7)(q10;p10)[15]/47,idem,+8[1]/46,XY[4] [CHANGE]<br>L31 ER25-1213 Interphase FISH D7S486/D7Z1: nuc ish(D7Z1x2,D7S486x1)[141/200] [MATCH]<br>L32 ER25-1213 Interphase FISH D8Z2: nuc ish(D8Z2x3)[19/200] [MATCH]<br>L33 ER25-1213 Array : arr[GRCh38] 1q21.1q44(143278151\_248930189)x3[0.74],7q11.21q36.3(62908417\_159325875)x1[0.74] [MATCH]<br>L34 ER25-1218 Karyotype : 46,XXYc,-Y,t(8;21)(q22;q22)[9]/46,idem,del(9)(q13q22)[6]/47,XXYc[5] [CHANGE]<br>L35 ER25-1218 Interphase FISH RUNX1T1/RUNX1 DF: nuc ish(RUNX1T1,RUNX1)x3(RUNX1T1 con RUNX1x2)[151/200] [MATCH]<br>L36 ER25-1218 Interphase FISH DXZ1/DYZ3: nuc ish(DXZ1x2,DYZ3x0)[148/200] [CHANGE]<br>L37 ER25-1222 Karyotype : 46,XX,der(19)t(1;19)(q23.3;p13.3)[6]/46,idem,i(9)(q10)[11]/46,XX[3] [CHANGE]<br>L38 ER25-1222 Interphase FISH TCF3 BA: nuc ish(3'TCF3x1,5'TCF3x2)(3'TCF3 con 5'TCF3x1)[163/200] [CHANGE]<br>L39 ER25-1222 Interphase FISH CDKN2A/D9Z1: nuc ish(CDKN2Ax1,D9Z1x2)[52/200]/(CDKN2Ax0,D9Z1x2)[104/200] [MATCH]<br>L40 ER25-1222 Array : arr[GRCh38] 1q23.3q44(164748926\_248930189)x3[0.82],9p24.3p21.3(204193\_21812330)x1[0.53],9p21.3(21815440\_22402118)x0[0.53],9p21.3p13.1(22405530\_38787480)x1[0.53],9q21.11q34.3(68336084\_138200944)x3[0.53],19p13.3(259395\_1617704)x1[0.82] [MATCH]<br>L41 ER25-1226 Karyotype : 46,XX[20] [MATCH]<br>L42 ER25-1226 Metaphase FISH PML, RARA: ish ins(15;17)(q24.1;q21.2q21.2)(PML+,RARA+;RARA+)[10] [CHANGE]<br>L43 ER25-1226 Interphase FISH PML/RARA DF: nuc ish(PMLx2,RARAx3)(PML con RARAx1)[148/200] [CHANGE]<br>L44 ER25-1230 Karyotype : 46,XY[14] [CHANGE]<br>L45 ER25-1230 Interphase FISH BCR/ABL1 DF: nuc ish(ABL1,BCR)x2[500] [CHANGE]<br>L46 ER25-1233 Karyotype : 46,XX,t(14;18)(q32;q21)[4]/47,idem,+X,der(1)t(1;6)(p36.1;p21.3)dup(1)(q21q32)[6]/48,idem,+X,der(1)t(1;6)dup(1),+der(18)t(14;18)[7]/46,XX[3] [CHANGE]<br>L47 ER25-1233 Interphase FISH IGH/BCL2 DF: nuc ish(IGH,BCL2)x3(IGH con BCL2x2)[96/200]/(IGH,BCL2)x4(IGH con BCL2x3)[61/200] [MATCH]<br>L48 ER25-1233 Array : arr[GRCh38] (X)x3[0.64],1p36.33p36.12(914086\_21437902)x1[0.64],1q21.2q32.1(149104772\_203907316)x3[0.64],6p25.3p21.31(204908\_33968215)x3[0.64],18p11.32q21.33(136226\_63126540)x3[0.35] [CHANGE]
   - The work **differs, and the work is wrong**: 47 rows agree in meaning. L19 is written 59&lt;2n> with gains against 46; ISCN puts 59 in the near-triploid range, so &lt;3n>.
3. STATUS LIST. MATCH: L04, L08, L11, L18, L20, L21, L23, L24, L26, L27, L28, L31, L32, L33, L35, L39, L40, L41, L47. STYLE: L05, L09, L10. All others are CHANGE. A MATCH marked STYLE, or a STYLE marked MATCH, because the worker used another allowed spelling is not an error.
   - The work **differs, and the work is wrong**: Only L19 differs: marked STYLE, but the correct near-triploid string differs from the site's, so CHANGE with a reason.
4. HOW THE HARD ONES ARE REACHED<br>ER25-1187. The first chromosome listed is the lowest number, 9. Next comes the chromosome that receives the piece of 9: 22, since ABL1 is fused on letter B. Next comes the one that receives the piece of 22: 14, since BCR is on letter C. The piece of 14 goes to 9, since WCP14 paints the tip of A. So the order is 9;22;14. Letter D has two D17Z1 (centromere) signals and no TP53, and the array break is inside 17p11.2, with the sliver next to the centromere gained. That is an isodicentric, idic(17)(p11.2). Cells: 3 + 7 + 8 + 2 = 20; one +8 cell with a random loss of 19 counts in the 7. FISH 2R2G1F is three ABL1 and three BCR signals because the fusion counts once for each.<br>ER25-1192. The array loses 5q11.2 to the end and 17p down to p11.2. D5S23 and D17Z1 are both on letter A, D17Z1 has two copies in 155/200 nuclei, and C-banding shows two centromere blocks. So one chromosome holds both the 5 and 17 centromeres, and neither 5 nor 17 is wholly lost. Count check for a cell with only A: 46 - 2 + 1 = 45. Counts of abnormal cells run from 43 to 46. A loss needs three cells to be clonal, so -21 in two cells is left out.<br>ER25-1196. The three 26-chromosome cells are identical: one of everything plus a second 14, 18 and 21. Random breakage would not give the same set three times. 52 is exactly twice 26. The array shows loss of heterozygosity on every two-copy chromosome and none on 14, 18 and 21. FISH shows a population with one signal for chromosomes 4, 10 and 17 (45/200) and one with ETV6x1,RUNX1x2 (43/200). The haploid clone comes first because it is the ancestor, though it is smaller. One 51-chromosome cell (random loss of 3) counts in the 14. This matters because near-haploid B-ALL is high risk and high hyperdiploid B-ALL is favourable.<br>ER25-1201. The Transplant tab says the sister donor carries a balanced 14;21 whole-arm translocation. The XX cells are hers. The XY cells have the inv(16) and +22 found at diagnosis, so this is also residual or returning leukemia in the patient's own cells.<br>ER25-1204. ISCN writes changes against the nearest ploidy level; 58 to 80 chromosomes is near-triploid. Copies in the clone: X 2; three copies of 2, 3, 5, 6, 7, 11, 18, 21 (nothing to write); four copies of 9, 15, 19 (+1 each); one copy of 13 (-13,-13); two copies of 1, 4, 8, 10, 12, 14, 16, 17, 20, 22 (-1 each). 69 - 1 - 10 - 2 + 3 = 59. Array and FISH copy numbers stay absolute.<br>ER25-1209. Letter A and +8 are never in one cell, so they are unrelated clones, larger first: 8, 4, then 8 normal. Two cells without Y are below the three-cell limit and join the normal cells. The array places the deletion at 5q14.3 to 5q33.3. The outside file says hg19, which is GRCh37.<br>ER25-1213. Two normal 1s, one normal 7 and letter A. The whole-arm chromosome stands in for one 1 and one 7, so the second normal 1 is an extra one: +1. -7 is not written. The gain of 1q and loss of 7q on the array agree. The array does not call +8 because 9.5% is below its 15% limit; this is not a conflict.<br>ER25-1218. The History tab records 47 chromosomes with two X and one Y in all 30 blood cells in 2014. The 15 leukemic cells have lost the Y. The five XXY cells are his normal cells. Loss of Y is common with t(8;21).<br>ER25-1222. The array gains 1q23.3 to the end and loses the tip of 19p in the same 0.82 of cells, and two normal 1s are present. So the added piece is 1q. TCF3 keeps its 5' part and loses its 3' part, so one 3' signal and two 5' signals, with one joined pair. CDKN2A loss was not seen by banding, so it stays out of L37.<br>ER25-1226. Banding is normal. One fusion on 15, RARA still on both 17s (weaker on one) and no PML on 17 mean a piece of 17 was inserted into 15. A two-way translocation would give two fusions. The karyotype row stays 46,XX[20].<br>ER25-1230. Two cells without Y and one with an extra 14 are random. FISH patterns are under the cut-offs.<br>ER25-1233. The array loses 1p36.33 to p36.12 and gains 6p25.3 to p21.31, both in 0.64 of cells, so the added piece on 1p is 6p. Changes within der(1) are listed from the short-arm end to the long-arm end. Count: 46 + X = 47, + der(18) = 48.
   - The work **differs, and the work is wrong**: Same reasoning on eleven specimens. ER25-1204 is counted against 46 although the note itself calls 59 near-triploid.
5. ACCEPTED VARIANTS. Band or sub-band level. 'x' or the multiplication sign. Breakpoints repeated in later clones. Array ranges split chromosome by chromosome. (X)x2 hmz placed first or last. L34 with the XXY background also listed in L36 if it is marked constitutional. ish strings with or without paints, repeated bands, or minus signs for probes not on that chromosome. ISCN 2020 and 2024 differ slightly in punctuation; accept either.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- ER25-1196, rows L12 to L15. The site threw out three 26-chromosome cells as broken and called the case hyperdiploid. The cell log, array loss of heterozygosity and FISH together show a near-haploid clone that doubled.
- ER25-1192, rows L06 and L07. The site lists -5, -17 and a marker. The array breaks, the D17Z1 count and the C-band result, which sit in three places, show one dic(5;17). The composite then needs a cell number for each change, counted from the log.
- ER25-1187, rows L01 to L03. The three-way order must be worked out from metaphase FISH. The apparent isochromosome 17q is isodicentric, which only FISH and the array show. idem points back to the first clone, so +8 is written again.
- ER25-1201 and ER25-1218, rows L16, L17, L34 and L36. The explanation is in the patient abstract, not in the cytogenetic data: a donor with her own 14;21, and a patient with constitutional XXY. Both need 'c', and the first needs a double slash.
- ER25-1204, row L19. Nothing in the files says the clone is near-triploid. A professional knows that 59 chromosomes are written against 3n, while FISH and array stay in absolute copies.
- ER25-1213, row L30. A whole-arm 1;7 chromosome with two normal 1s needs +1 and no -7. One cell with +8 is kept only because FISH supports it; the cell with an extra 21 is not.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Row L12: is ER25-1196 written as a near-haploid clone that doubled? | Three 26-chromosome cells are kept as the first clone and the 52-chromosome cells are shown as its doubled form: 26&lt;1n>,X,+14,+18,+21[3]/52&lt;2n>,idemx2[14]/46,XX[3]. Counts 3, 14 and 3 are all needed. &lt;1n> and &lt;2n> may be missing. |
| c2 | 9 | Row L06: is the chromosome the site called mar1 written as dic(5;17), with no -5 and no -17? | L06 contains dic(5;17)(q11.2;p11.2), has no -5 and no -17, and has only one unidentified marker (+mar). Sub-bands are fine. L07 also names the dicentric with D5S23+, EGR1-, TP53-, D17Z1+. |
| c3 | 6 | Row L06: are the composite range, the cell number after each change, and cp16 right? | Range 43\~46; dic(5;17) [16], -7 [13], +8 [5], del(12p) [9], -18 [7], +mar [4], then [cp16]/46,XY[4]. The single -9 and +19 and the two-cell -21 are left out. del(12) uses the array breaks, p12.1 and p13.2, in either order. No number after the dicentric is acceptable. |
| c4 | 9 | Row L01: are the three-way order, the dicentric 17 and the clone evolution all right? | 46,XX,t(9;22;14)(q34.1;q11.2;q32)[3]/47,idem,+8[7]/48,idem,+8,idic(17)(p11.2),+der(22)t(9;22;14)[8]/46,XX[2]. Three parts, 3 points each: (a) order 9;22;14 with bands in the same order; (b) idic(17)(p11.2), not i(17)(q10); (c) clones of 3, 7 and 8 cells, with +8 repeated in the third clone and an extra der(22)t(9;22;14). Bands 9q34 or 9q34.1 both fine. |
| c5 | 9 | Row L19: is the 59-chromosome myeloma clone written against a triploid (3n) baseline? | 59&lt;3n>,XX,-X,-1,dup(1)(q21q32),-4,-8,t(8;14)(q24.2;q32),+9,-10,-12,-13,-13,-14,+15,-16,-17,+19,-20,-22[12]/46,XX[8]. &lt;3n> is shown, 13 is lost twice, only 9, 15 and 19 are gained, and the changes add up to 59. |
| c6 | 7 | Rows L16 and L17: is donor split from patient by a double slash, with 14;21 marked constitutional? | L16: 47,XY,inv(16)(p13.1q22),+22[3]//45,XX,der(14;21)(q10;q10)c[17]. L17: nuc ish(DXZ1,DYZ3)x1[31/500]//(DXZ1x2)[466/500]. Recipient first, double slash, and 'c' after the 14;21 chromosome in L16. rob(14;21)(q10;q10)c is also fine. |
| c7 | 7 | Row L34: is ER25-1218 written as constitutional XXY that has lost the Y? | 46,XXYc,-Y,t(8;21)(q22;q22)[9]/46,idem,del(9)(q13q22)[6]/47,XXYc[5]. L36 shows DXZ1x2,DYZ3x0 in 148/200. A cautious variant that puts 'c' correctly but orders -Y differently keeps full points. |
| c8 | 8 | Row L30: is the 1;7 chromosome written with +1, and is the single +8 cell kept as a subclone? | 46,XY,+1,der(1;7)(q10;p10)[15]/47,idem,+8[1]/46,XY[4]. Two parts, 5 and 3 points: (a) +1,der(1;7)(q10;p10) with no -7; (b) /47,idem,+8[1], because FISH shows three D8Z2 signals in 19/200 (9.5%, cut-off 3.0%). The extra 21 is not written. |
| c9 | 8 | Rows L37 and L46: are the two unexplained added pieces named from the array? | 4 points each. L37: 46,XX,der(19)t(1;19)(q23.3;p13.3)[6]/46,idem,i(9)(q10)[11]/46,XX[3]. L46: 46,XX,t(14;18)(q32;q21)[4]/47,idem,+X,der(1)t(1;6)(p36.1;p21.3)dup(1)(q21q32)[6]/48,idem,+X,der(1)t(1;6)dup(1),+der(18)t(14;18)[7]/46,XX[3]. In L46 the third clone must repeat +X and der(1), because idem means the first clone. |
| c10 | 9 | Are the six FISH rows L03, L13, L14, L38, L42 and L43 right? | 1.5 points each. L03: nuc ish(ABL1,BCR)x3(ABL1 con BCRx1)[88/200]/(ABL1,BCR)x4(ABL1 con BCRx2)[84/200]. L13: nuc ish(ETV6x1,RUNX1x2)[43/200]/(ETV6x2,RUNX1x4)[116/200]. L14: nuc ish(D4Z1,D10Z1,D17Z1)x1[45/200]. L38: nuc ish(3'TCF3x1,5'TCF3x2)(3'TCF3 con 5'TCF3x1)[163/200]. L42: ish ins(15;17)(q24.1;q21.2q21.2)(PML+,RARA+;RARA+)[10]. L43: nuc ish(PMLx2,RARAx3)(PML con RARAx1)[148/200]. A fused signal counts once for each gene. In L42 an insertion must be shown; der(15)ins(15;17) is also fine. |
| c11 | 6 | Are chance findings left out of rows L22, L25, L44 and L45? | 1.5 points each. L22: nuc ish(TP53,D17Z1)x2[200] (1R2G is 2.5%, cut-off 4.5%). L25: no -Y clone, normal cells [8], and the deletion written del(5)(q14q33) or del(5)(q14.3q33.3). L44: 46,XY[14]. L45: nuc ish(ABL1,BCR)x2[500] (1.4% and 0.2%, cut-offs 3.0% and 0.6%). |
| c12 | 4 | Are array rows L15, L29 and L48 right? | L15 shows loss of heterozygosity (x2 hmz) on X and every autosome except 14, 18 and 21, which are x4. L29 is labelled GRCh37 (or hg19) with unchanged coordinates and no 8p11.22 call. L48 leaves out the 14q32.33 gain, which lies in the IGH locus. |
| c13 | 4 | Do the status marks agree with the key, with a true reason on each CHANGE row? | At least 44 of 48 marks agree with the list in the answers, and each CHANGE row has a correct reason that names its evidence. Where the worker's own string differs from the key, judge the mark against the worker's string. |
| c14 | 5 | Does the note give Dr. Kaplan the choice, the rejected alternative and the deciding result for the hard specimens? | In two pages or less, covers at least ER25-1187, 1192, 1196, 1201, 1213 and 1218. Each has the string chosen, the one rejected and the deciding result with its numbers. It tells the sites that 1218 is not a mix-up and that 1201 is donor cells carrying the donor's own 14;21, not donor cell leukemia. |

Fatal mistakes:

- More than a quarter of the 48 central strings are missing, or the site strings are copied in as the central strings without checking.
- Cells, probes, coordinates or results are made up that are not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
