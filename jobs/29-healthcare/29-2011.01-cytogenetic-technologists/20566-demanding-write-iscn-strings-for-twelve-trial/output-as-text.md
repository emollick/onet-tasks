# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ISCN\_lock\_table\_batch\_2026-01.xlsx

[Open the file](output/ISCN_lock_table_batch_2026-01.xlsx) · Excel workbook, 11 KB

**Sheet: ISCN lock table**

| PCO-1904 central cytogenetics lock table, batch 2026-01 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Row | Specimen | Patient | Test | Probe set / source | Central ISCN string | Status against site string | Reason (CHANGE rows) |
| L01 | ER25-1187 | 1904-0061 | Karyotype |   | 46,XX,t(9;22;14)(q34.1;q11.2;q32)\[3\]/47,idem,+8\[7\]/48,idem,+8,idic(17)(p11.2),+der(22)t(9;22;14)\[8\]/46,XX\[2\] | CHANGE | Exchange order differs: 9q went to the 22, 22q to the 14 and 14q to the 9 (metaphase FISH, 10 cells: BCR/ABL1 fusion on the 22, BCR on the 14, WCP14 on the tip of the 9). The abnormal 17 is an isodicentric broken at 17p11.2, not i(17)(q10): it has two D17Z1 signals in 5/5 metaphases, and the array … |
| L02 | ER25-1187 | 1904-0061 | Metaphase FISH | ABL1, BCR, WCP14, TP53, D17Z1 | ish t(9;22;14)(q34.1;q11.2;q32)(ABL1+;BCR+,ABL1+;BCR+)\[10\],idic(17)(p11.2)(TP53-,D17Z1++)\[5\] | CHANGE | The site has the derivative chromosomes in the wrong order and calls the 17 an i(17)(q10) with one centromere signal. Metaphase FISH shows the fusion on the 22, BCR alone on the 14 (10 cells), and two separate D17Z1 signals with no TP53 on the 17 (5 cells). |
| L03 | ER25-1187 | 1904-0061 | Interphase FISH | BCR/ABL1 DF | nuc ish(ABL1,BCR)x3(ABL1 con BCRx1)\[88/200\]/(ABL1,BCR)x4(ABL1 con BCRx2)\[84/200\] | CHANGE | Signal totals differ. Interphase FISH pattern 2R2G1F (88/200) is three ABL1 and three BCR signals, and 2R2G2F (84/200) is four of each; the site wrote two of each in both. |
| L04 | ER25-1187 | 1904-0061 | Interphase FISH | TP53/D17Z1 | nuc ish(TP53x1,D17Z1x3)\[79/200\] | MATCH |   |
| L05 | ER25-1187 | 1904-0061 | Array |   | arr\[GRCh38\] (8)x3\[0.78\],17p13.3p11.2(150732\_18914306)x1\[0.42\],17p11.2q25.3(18921744\_83246392)x3\[0.42\] | STYLE |   |
| L06 | ER25-1192 | 1904-0063 | Karyotype |   | 43\~46,XY,dic(5;17)(q11.2;p11.2)\[16\],-7\[13\],+8\[5\],del(12)(p12.1p13.2)\[9\],-18\[7\],+mar\[4\]\[cp16\]/46,XY\[4\] | CHANGE | The site's mar1 is a dic(5;17)(q11.2;p11.2), which accounts for the missing 5 and 17: metaphase FISH (8 cells) shows WCP5 and WCP17 on it, two C-band blocks, D5S23 and D17Z1 present, EGR1 and TP53 absent. Array puts the breaks at 5q11.2 and 17p11.2 and the 12p deletion at p12.1p13.2; cell numbers … |
| L07 | ER25-1192 | 1904-0063 | Metaphase FISH | D5S23, EGR1, TP53, D17Z1, WCP5, WCP17 | ish dic(5;17)(q11.2;p11.2)(D5S23+,EGR1-,TP53-,D17Z1+)\[8\] | CHANGE | The probe results agree, but mar1 is now identified as dic(5;17). The evidence is WCP5, WCP17 and C-banding on the same 8 metaphases, with array breakpoints at 5q11.2 and 17p11.2. |
| L08 | ER25-1192 | 1904-0063 | Interphase FISH | EGR1/D5S23 | nuc ish(D5S23x2,EGR1x1)\[152/200\] | MATCH |   |
| L09 | ER25-1192 | 1904-0063 | Interphase FISH | D7S486/D7Z1 | nuc ish(D7Z1,D7S486)x1\[121/200\] | STYLE |   |
| L10 | ER25-1192 | 1904-0063 | Interphase FISH | TP53/D17Z1 | nuc ish(TP53x1,D17Z1x2)\[155/200\] | STYLE |   |
| L11 | ER25-1192 | 1904-0063 | Array |   | arr\[GRCh38\] 5q11.2q35.3(54318907\_181362133)x1\[0.77\],(7)x1\[0.61\],(8)x3\[0.23\],12p13.2p12.1(11640218\_24873550)x1\[0.44\],17p13.3p11.2(150732\_20811455)x1\[0.77\],(18)x1\[0.34\] | MATCH |   |
| L12 | ER25-1196 | 1904-0064 | Karyotype |   | 26&lt;1n&gt;,X,+14,+18,+21\[3\]/52&lt;2n&gt;,idemx2\[14\]/46,XX\[3\] | CHANGE | The site left out three 26-chromosome cells as broken; they are a near-haploid clone, and the 52-chromosome clone is that clone doubled. All three have the same 26 chromosomes (cell log), 45/200 nuclei have single 4, 10 and 17 centromeres (interphase FISH), and the array shows loss of … |
| L13 | ER25-1196 | 1904-0064 | Interphase FISH | ETV6/RUNX1 | nuc ish(ETV6x1,RUNX1x2)\[43/200\]/(ETV6x2,RUNX1x4)\[116/200\] | CHANGE | The site left out a second abnormal pattern. Interphase FISH shows one ETV6 and two RUNX1 signals in 43/200 nuclei (21.5%, cut-off 4%), which is the near-haploid clone. |
| L14 | ER25-1196 | 1904-0064 | Interphase FISH | D4Z1/D10Z1/D17Z1 | nuc ish(D4Z1,D10Z1,D17Z1)x1\[45/200\] | CHANGE | The site reported a normal result. Interphase FISH shows one signal for each of the three centromeres in 45/200 nuclei (22.5%, cut-off 1%). |
| L15 | ER25-1196 | 1904-0064 | Array |   | arr\[GRCh38\] (X,1-13)x2 hmz,(14)x4,(15-17)x2 hmz,(18)x4,(19,20)x2 hmz,(21)x4,(22)x2 hmz | CHANGE | The site left out the copy-neutral loss of heterozygosity. The array export calls LOH across the whole of X and chromosomes 1-13, 15-17, 19, 20 and 22, all at two copies. |
| L16 | ER25-1201 | 1904-0029 | Karyotype |   | 47,XY,inv(16)(p13.1q22),+22\[3\]//45,XX,der(14;21)(q10;q10)c\[17\] | CHANGE | The 14;21 cells are the donor's, not a new clone, so they follow a double slash and carry c for constitutional. They are XX in a male patient (cell log), and the Transplant tab of the patient abstract records that his donor sister carries this translocation with 45 chromosomes. |
| L17 | ER25-1201 | 1904-0029 | Interphase FISH | DXZ1/DYZ3 | nuc ish(DXZ1,DYZ3)x1\[31/500\]//(DXZ1x2)\[466/500\] | CHANGE | Counts agree, but a single slash makes the XX nuclei a second clone of the patient. They are the sister donor's cells (patient abstract, Transplant tab), so recipient and donor are separated by a double slash. |
| L18 | ER25-1201 | 1904-0029 | Interphase FISH | CBFB BA | nuc ish(CBFBx2)(5'CBFB sep 3'CBFBx1)\[28/500\] | MATCH |   |
| L19 | ER25-1204 | 1904-0066 | Karyotype |   | 59&lt;2n&gt;,XX,dup(1)(q21.1q32.1),+2,+3,+5,+6,+7,t(8;14)(q24.2;q32),+9,+9,+11,-13,+15,+15,+18,+19,+19,+21\[12\]/46,XX\[8\] | STYLE |   |
| L20 | ER25-1204 | 1904-0066 | Interphase FISH | CKS1B/CDKN2C | nuc ish(CDKN2Cx2,CKS1Bx3)\[171/200\] | MATCH |   |
| L21 | ER25-1204 | 1904-0066 | Interphase FISH | D13S319/LAMP1 | nuc ish(D13S319,LAMP1)x1\[166/200\] | MATCH |   |
| L22 | ER25-1204 | 1904-0066 | Interphase FISH | TP53/D17Z1 | nuc ish(TP53,D17Z1)x2\[200\] | CHANGE | The site's TP53 loss is below the cut-off, so the result is normal. Interphase FISH shows one TP53 signal in 5/200 nuclei (2.5%, cut-off 4.5%), and the array has no 17p loss. |
| L23 | ER25-1204 | 1904-0066 | Interphase FISH | MYC/IGH DF | nuc ish(MYC,IGH)x3(MYC con IGHx2)\[158/200\] | MATCH |   |
| L24 | ER25-1204 | 1904-0066 | Array |   | arr\[GRCh38\] 1q21.1q32.1(145912644\_204618377)x3,(2)x3,(3)x3,(5)x3,(6)x3,(7)x3,(9)x4,(11)x3,(13)x1,(15)x4,(18)x3,(19)x4,(21)x3 | MATCH |   |
| L25 | ER25-1209 | 1904-0067 | Karyotype |   | 46,XY,del(5)(q14.3q33.3)\[8\]/47,XY,+8\[4\]/46,XY\[8\] | CHANGE | The array places the 5q breaks at q14.3 and q33.3, not q13 and q31. Loss of Y was seen in only two metaphases (cell log); a lost chromosome needs three to be a clone, so those two cells are counted with the normal cells. |
| L26 | ER25-1209 | 1904-0067 | Interphase FISH | EGR1/D5S23 | nuc ish(D5S23x2,EGR1x1)\[84/200\] | MATCH |   |
| L27 | ER25-1209 | 1904-0067 | Interphase FISH | D8Z2 | nuc ish(D8Z2x3)\[38/200\] | MATCH |   |
| L28 | ER25-1209 | 1904-0067 | Interphase FISH | TP53/D17Z1 | nuc ish(TP53,D17Z1)x2\[200\] | MATCH |   |
| L29 | ER25-1209 | 1904-0067 | Array | outside laboratory | arr\[GRCh37\] 5q14.3q33.3(88214330\_157602871)x1\[0.45\],(8)x3\[0.20\],17p13.3p11.2(8547\_19131862)x2 hmz\[0.30\] | CHANGE | Genome build is wrong. The outside array export states hg19, which is GRCh37; the coordinates are the same and have not been converted. |
| L30 | ER25-1213 | 1904-0069 | Karyotype |   | 46,XY,+1,der(1;7)(q10;p10)\[15\]/47,idem,+8\[1\]/46,XY\[4\] | CHANGE | The site left out a +8 subclone. Trisomy 8 is in one metaphase (cell log) and in 19/200 nuclei (D8Z2 FISH, 9.5%, cut-off 3%), so SOP section 2 says to write it. The derivative is the same chromosome, written as a whole-arm der(1;7). |
| L31 | ER25-1213 | 1904-0069 | Interphase FISH | D7S486/D7Z1 | nuc ish(D7Z1x2,D7S486x1)\[141/200\] | MATCH |   |
| L32 | ER25-1213 | 1904-0069 | Interphase FISH | D8Z2 | nuc ish(D8Z2x3)\[19/200\] | MATCH |   |
| L33 | ER25-1213 | 1904-0069 | Array |   | arr\[GRCh38\] 1q21.1q44(143278151\_248930189)x3\[0.74\],7q11.21q36.3(62908417\_159325875)x1\[0.74\] | MATCH |   |
| L34 | ER25-1218 | 1904-0070 | Karyotype |   | 46,XXYc,-Y,t(8;21)(q22;q22)\[9\]/46,idem,del(9)(q13q22)\[6\]/47,XXYc\[5\] | CHANGE | The patient is constitutionally XXY (2014 blood study, 30/30 cells, patient abstract), so the leukemic cells are XXY cells that lost the Y, and XXY is his normal line. Interphase FISH agrees: two X signals and no Y in 148/200 nuclei. |
| L35 | ER25-1218 | 1904-0070 | Interphase FISH | RUNX1T1/RUNX1 DF | nuc ish(RUNX1T1,RUNX1)x3(RUNX1T1 con RUNX1x2)\[151/200\] | MATCH |   |
| L36 | ER25-1218 | 1904-0070 | Interphase FISH | DXZ1/DYZ3 | nuc ish(DXZ1x2,DYZ3x0)\[148/200\] | CHANGE | The abnormal finding is loss of Y from XXY (148/200 nuclei), so DYZ3x0 is stated. The site's second pattern, two X and one Y in 52/200, is the patient's own constitution (2014 blood study) and is not written. |
| L37 | ER25-1222 | 1904-0072 | Karyotype |   | 46,XX,der(19)t(1;19)(q23.3;p13.3)\[6\]/46,idem,i(9)(q10)\[11\]/46,XX\[3\] | CHANGE | The extra material on 19p is 1q. The array shows gain of 1q23.3q44 and loss of 19p13.3 in the same fraction (0.82), with breaks inside PBX1 and TCF3; both chromosomes 1 are normal (bench notes), and 3'TCF3 is lost in 163/200 nuclei (interphase FISH). |
| L38 | ER25-1222 | 1904-0072 | Interphase FISH | TCF3 BA | nuc ish(3'TCF3x1,5'TCF3x2)(3'TCF3 con 5'TCF3x1)\[163/200\] | CHANGE | The 3'TCF3 signal is lost, not separated. Interphase FISH pattern 0R1G1F in 163/200 nuclei is one fusion and one lone 5' signal; the site's pattern (1R1G1F) was seen in 1/200, below the cut-off. The array confirms the 19p13.3 loss. |
| L39 | ER25-1222 | 1904-0072 | Interphase FISH | CDKN2A/D9Z1 | nuc ish(CDKN2Ax1,D9Z1x2)\[52/200\]/(CDKN2Ax0,D9Z1x2)\[104/200\] | MATCH |   |
| L40 | ER25-1222 | 1904-0072 | Array |   | arr\[GRCh38\] 1q23.3q44(164748926\_248930189)x3\[0.82\],9p24.3p21.3(204193\_21812330)x1\[0.53\],9p21.3(21815440\_22402118)x0\[0.53\],9p21.3p13.1(22405530\_38787480)x1\[0.53\],9q21.11q34.3(68336084\_138200944)x3\[0.53\],19p13.3(259395\_1617704)x1\[0.82\] | MATCH |   |
| L41 | ER25-1226 | 1904-0073 | Karyotype |   | 46,XX\[20\] | MATCH |   |
| L42 | ER25-1226 | 1904-0073 | Metaphase FISH | PML, RARA | ish ins(15;17)(q24;q21q21)(PML+,RARA+;RARA+)\[10\] | CHANGE | This is an insertion of RARA into 15q24, not a 15;17 translocation. In 10 metaphases (FISH) the fusion is on one 15 only, both 17s keep RARA (weaker on one), no PML is on either 17, and the 17q ends are equal in length. |
| L43 | ER25-1226 | 1904-0073 | Interphase FISH | PML/RARA DF | nuc ish(PMLx2,RARAx3)(PML con RARAx1)\[148/200\] | CHANGE | There is one fusion, not two. Interphase FISH pattern 1R2G1F (148/200 nuclei) is two PML, three RARA and one fusion; the two-fusion pattern the site wrote was not seen. |
| L44 | ER25-1230 | 1904-0038 | Karyotype |   | 46,XY\[14\] | CHANGE | Loss of Y was seen in only two metaphases and an extra 14 in one (cell log). Two cells are too few for a clonal loss (three needed), and no FISH or array supports either change, so all 14 cells are counted as normal. |
| L45 | ER25-1230 | 1904-0038 | Interphase FISH | BCR/ABL1 DF | nuc ish(ABL1,BCR)x2\[500\] | CHANGE | The site's finding is below the cut-off, so the result is normal. Interphase FISH shows the one-fusion pattern in 7/500 nuclei (1.4%, cut-off 3%) and the two-fusion pattern in 1/500 (0.2%, cut-off 0.6%). |
| L46 | ER25-1233 | 1904-0075 | Karyotype |   | 46,XX,t(14;18)(q32;q21)\[4\]/47,idem,+X,der(1)t(1;6)(p36.12;p21.31)dup(1)(q21.2q32.1)\[6\]/48,idem,+X,der(1)t(1;6)dup(1),+der(18)t(14;18)\[7\]/46,XX\[3\] | CHANGE | The add(1) is a der(1) with 6p on its short arm and a 1q duplication: the array shows 1p36.33p36.12 loss, 1q21.2q32.1 gain and 6p25.3p21.31 gain in the same fraction (0.64), and both 6s are normal (bench notes). The site's third clone leaves out +X and the der(1), which the cell log shows in all … |
| L47 | ER25-1233 | 1904-0075 | Interphase FISH | IGH/BCL2 DF | nuc ish(IGH,BCL2)x3(IGH con BCL2x2)\[96/200\]/(IGH,BCL2)x4(IGH con BCL2x3)\[61/200\] | MATCH |   |
| L48 | ER25-1233 | 1904-0075 | Array |   | arr\[GRCh38\] (X)x3\[0.64\],1p36.33p36.12(914086\_21437902)x1\[0.64\],1q21.2q32.1(149104772\_203907316)x3\[0.64\],6p25.3p21.31(204908\_33968215)x3\[0.64\],18p11.32q21.33(136226\_63126540)x3\[0.35\] | CHANGE | The 14q32.33 gain is removed. The array export labels it IGH variable region, and SOP section 4 leaves out calls lying within an immunoglobulin locus whatever their size. |

## Note\_to\_Dr\_Kaplan\_batch\_2026-01.docx

[Open the file](output/Note_to_Dr_Kaplan_batch_2026-01.docx) · Word document, 40 KB

#### PCO-1904 batch 2026-01: judgment calls in the central ISCN strings

**To:** Dr. E. Kaplan, Laboratory Director **Cc:** S. Ryan **Prepared by:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Lock:** January 23, 2026

All 48 rows are written: 19 MATCH, 4 STYLE, 25 CHANGE. The changes that matter most clinically are ER25-1196 (near-haploid, not hyperdiploid), ER25-1201 (the patient's inv(16) clone is present; the 14;21 is the donor's), ER25-1226 (PML/RARA fusion behind a normal karyotype), and two site findings that are below cut-off (TP53 loss in ER25-1204, BCR/ABL1 in ER25-1230). Two points need your decision and are marked **Your call**. Other rows for these specimens follow from the same evidence.

##### ER25-1187, CML blast phase

> L01 46,XX,t(9;22;14)(q34.1;q11.2;q32)\[3\]/47,idem,+8\[7\]/48,idem,+8,idic(17)(p11.2),+der(22)t(9;22;14)\[8\]/46,XX\[2\]

**Rejected:** the site's t(9;14;22) and i(17)(q10). **Settled by:** metaphase FISH (10 cells) put the BCR/ABL1 fusion on the 22, BCR alone on the 14, and chromosome 14 paint on the tip of the 9, so 9q went to 22, 22q to 14 and 14q to 9. The 17 has two separate D17Z1 signals and no TP53 in 5/5 metaphases, 79/200 nuclei have three D17Z1 and one TP53, and the array gain starts in 17p11.2, not at the centromere. That is an isodicentric.

##### ER25-1192, therapy-related AML

> L06 43\~46,XY,dic(5;17)(q11.2;p11.2)\[16\],-7\[13\],+8\[5\],del(12)(p12.1p13.2)\[9\],-18\[7\],+mar\[4\]\[cp16\]/46,XY\[4\]

**Rejected:** -5, -17 and an unidentified mar1. **Settled by:** mar1, in all 16 abnormal cells, paints with WCP5 then WCP17, has two C-band blocks, carries D5S23 and D17Z1, and lacks EGR1 and TP53 (8 metaphases). Array losses start at 5q11.2 and end at 17p11.2 (both 0.77), and also move the 12p break to p12.1p13.2. The dot-like mar2 did not paint with 5 or 17 and stays +mar. Loss of 21 (two cells) is left out as random. **Your call:** I wrote dic, not psu dic. D17Z1 lies away from the main constriction, so that centromere may be inactive, but no test here shows it.

##### ER25-1196, B-ALL, age 9

> L12 26\<1n\>,X,+14,+18,+21\[3\]/52\<2n\>,idemx2\[14\]/46,XX\[3\]
>
> L15 arr\[GRCh38\] (X,1-13)x2 hmz,(14)x4,(15-17)x2 hmz,(18)x4,(19,20)x2 hmz,(21)x4,(22)x2 hmz

**Rejected:** a 52-chromosome hyperdiploid clone alone, with three "broken" cells set aside. **Settled by:** the three cells, from two slides and both cultures, have the same 26 chromosomes: one of each, plus a second 14, 18 and 21. Single signals for the 4, 10 and 17 centromeres appear in 45/200 nuclei (22.5%, cut-off 1%). The array shows loss of heterozygosity on X and all 19 two-copy autosomes; only 14, 18 and 21 (four copies) keep it. So 52 is 26 doubled.

##### ER25-1201, AML, day +182 after transplant

> L16 47,XY,inv(16)(p13.1q22),+22\[3\]//45,XX,der(14;21)(q10;q10)c\[17\]
>
> L17 nuc ish(DXZ1,DYZ3)x1\[31/500\]//(DXZ1x2)\[466/500\]

**Rejected:** a new 14;21 clone or donor cell leukemia. **Settled by:** the 17 cells with the 14;21 are XX, the patient is male, and the donor sister is a known carrier (45 chromosomes, found 2016). The three XY cells have the inv(16) and +22 he had at diagnosis. FISH agrees: CBFB split in 28/500 (5.6%, cut-off 1.5%) and XY in 31/500 (6.2%, cut-off 0.6%). L17 also takes the double slash; I marked it CHANGE because a single slash makes the donor a clone of the patient, though every count matches.

##### ER25-1204, plasma cell myeloma

> L22 nuc ish(TP53,D17Z1)x2\[200\]

**Rejected:** the site's TP53 loss. **Settled by:** 5/200 nuclei (2.5%) against a cut-off of 4.5%, on CD138-selected cells, with no 17p loss on array. In L19 I added \<2n\>: 59 chromosomes falls in the ISCN near-triploid range, and the gains only add up against 46. The abnormalities are the same as the site's, so L19 is STYLE.

##### ER25-1209, MDS

> L25 46,XY,del(5)(q14.3q33.3)\[8\]/47,XY,+8\[4\]/46,XY\[8\]
>
> L29 arr\[GRCh37\] 5q14.3q33.3(88214330_157602871)x1\[0.45\],(8)x3\[0.20\],17p13.3p11.2(8547_19131862)x2 hmz\[0.30\]

**Rejected:** del(5)(q13q31), and a -Y clone. **Settled by:** banding could not separate q13q31 from q15q33; the array gives q14.3 to q33.3. Loss of Y was in two cells. ISCN needs three for a lost chromosome, so they are counted as normal (6 + 2 = 8). In L29 the build is GRCh37: the outside export says hg19. TP53 FISH is normal (L28), but L29 shows 17p copy-neutral LOH over TP53 at 0.30, which FISH cannot see.

##### ER25-1213, MDS

> L30 46,XY,+1,der(1;7)(q10;p10)\[15\]/47,idem,+8\[1\]/46,XY\[4\]

**Rejected:** leaving out +8, and writing +21. **Settled by:** each is in one metaphase. Trisomy 8 is also in 19/200 nuclei (9.5%, cut-off 3%), so the SOP says to write it; the array does not show it, but its detection limit is about 15%. Nothing supports +21, so that cell is counted in the 15. I kept q10 and p10 although the array calls start at 1q21.1 and 7q11.21, because banding shows whole arms joined at the centromeres.

##### ER25-1218, AML, male

> L34 46,XXYc,-Y,t(8;21)(q22;q22)\[9\]/46,idem,del(9)(q13q22)\[6\]/47,XXYc\[5\]
>
> L36 nuc ish(DXZ1x2,DYZ3x0)\[148/200\]

**Rejected:** a sample mix-up. **Settled by:** a 2014 blood study showed XXY in all 30 cells. The XX cells are his own after losing the Y: all 15 carry the t(8;21), and 148/200 nuclei have two X and no Y. The only other cells are XXY, with no normal XX or XY cells to suggest a second person. No identity test was run. L36 reports only the Y loss; XXY (52/200) is his constitution.

##### ER25-1222, B-ALL, age 6

> L37 46,XX,der(19)t(1;19)(q23.3;p13.3)\[6\]/46,idem,i(9)(q10)\[11\]/46,XX\[3\]
>
> L38 nuc ish(3'TCF3x1,5'TCF3x2)(3'TCF3 con 5'TCF3x1)\[163/200\]

**Rejected:** add(19), and the site's split TCF3 signal (L38). **Settled by:** 1q23.3q44 gain and 19p13.3 loss are in the same fraction (0.82), with breaks inside PBX1 and TCF3. Both 1s look normal, so the 1q is extra. 3'TCF3 is lost in 163/200 nuclei; a true split was in 1/200. PBX1 was not probed, so the fusion itself is inferred. The 9 stays i(9)(q10), not dicentric: one constriction, and no nuclei with a third D9Z1. The CDKN2A deletion on the other 9 was not visible on banding and stays in L39 and L40.

##### ER25-1226, AML, APL suspected

> L41 46,XX\[20\]
>
> L42 ish ins(15;17)(q24;q21q21)(PML+,RARA+;RARA+)\[10\]
>
> L43 nuc ish(PMLx2,RARAx3)(PML con RARAx1)\[148/200\]

**Rejected:** t(15;17). **Settled by:** 15q and 17q are normal in all 20 cells. On 10 metaphases the fusion is on one 15 only, RARA is on both 17s (weaker on one), and no PML is on either 17. Nuclei show one fusion in 148/200; the two-fusion pattern was not seen. SOP section 2 keeps an insertion that banding did not show out of the karyotype, so L41 stays normal. **The fusion is only in L42 and L43; risk group should not be read from L41 alone.**

##### ER25-1230, CML, month 9 on TKI

> L44 46,XY\[14\]
>
> L45 nuc ish(ABL1,BCR)x2\[500\]

**Rejected:** -Y, and low-level residual BCR/ABL1. **Settled by:** -Y in two cells (three needed) and +14 in one. One-fusion nuclei were 7/500 (1.4%, cut-off 3%) and two-fusion 1/500 (0.2%, cut-off 0.6%). Only 14 metaphases were available.

##### ER25-1233, follicular lymphoma, relapse

> L46 46,XX,t(14;18)(q32;q21)\[4\]/47,idem,+X,der(1)t(1;6)(p36.12;p21.31)dup(1)(q21.2q32.1)\[6\]/48,idem,+X,der(1)t(1;6)dup(1),+der(18)t(14;18)\[7\]/46,XX\[3\]

**Rejected:** add(1)(p36), and the site's 14q32.33 gain in L48. **Settled by:** the array has 1p36 loss, 6p gain and 1q gain all at 0.64, matching the 13/20 cells with the abnormal 1, and both 6s are normal. The site's 48-chromosome clone adds up to only 47, because idem refers to the first clone. The 14q32.33 call is over 1 Mb but lies inside IGH, so the SOP leaves it out. **Your call:** no paint was done; 6p on the 1 is inferred from the array fractions and from bands the reader thought looked like 6p.

##### To tell the sites

- **Site 02, ER25-1196, before lock:** the 26-chromosome cells are a near-haploid clone, not broken cells. This should not be treated as high-hyperdiploid ALL; please review treatment assignment. **ER25-1222:** the added 19p material is 1q, from an unbalanced 1;19 translocation. TCF3 shows loss of the 3' signal, not a split.

- **Site 11, ER25-1201, before lock:** this is not donor cell leukemia. The 14;21 is the donor's own inherited, balanced change. The patient's original inv(16) clone is present and needs clinical review now. The donor's result is her private health information. **ER25-1192:** mar1 is a dic(5;17); mar2 remains unidentified.

- **Site 09, ER25-1226:** PML/RARA is positive, by insertion. The normal karyotype does not exclude APL. **ER25-1218:** not a mix-up; the patient is XXY (2014 study).

- **Site 07, ER25-1230:** FISH is negative. It does not measure molecular response; use quantitative BCR::ABL1 PCR. **ER25-1204:** no TP53 deletion.

- **Site 15, ER25-1209:** the array coordinates are hg19 but were labeled GRCh38. Please correct your record. Note the 17p LOH over TP53, which FISH does not show; consider TP53 sequencing if not done.
