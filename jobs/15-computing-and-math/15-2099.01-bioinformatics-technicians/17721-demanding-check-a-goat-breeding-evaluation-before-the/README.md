# Check a goat-breeding evaluation before the spring list

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17721

> **O\*NET task:** Conduct quality analyses of data inputs and resulting analyses or predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a small goat-breeding office's genomic evaluation from raw data to printed claim, correct it, rerun it, and decide which bucks can be listed. |
|:---|:---|
| Employer (invented) | Normanskill Caprine Evaluation Service, Albany, NY |
| To hand over | Excel workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Shirley Garza <sgarza@normanskillcaprine.com>  
> **To:** Hassan Watkins <hwatkins@normanskillcaprine.com>  
> **Cc:** Josiah Diaz, Guadalupe Woods  
> **Date:** Tuesday, March 17, 2026, 7:52 AM  
> **Subject:** Spring buck list: check the whole run before it prints
>
> Hassan,
>
> The 2026 buck list goes to the printer on Friday the 27th. Josiah finished the milk evaluation yesterday. I want it checked by someone who did not build it: what went in, what was done to it, and what came out. There are 64 bucks on it from eight herds, and breeders will pick their fall sires from it. A wrong number stays in a herd for ten years.
>
> "The run completed" is not an answer. I want to know whether I can put our name to each number.
>
> If an input doesn't hold up, find the cause, correct what the files let you correct, rerun the evaluation, and give me the numbers that should print. Keep Josiah's model and variances as they are in the log. I do not want a better model this month.
>
> The cover says 0.63 accuracy. Tell me if I can stand behind that. If I can't, give me the sentence to print instead and how sure you are of it.
>
> I need two things by Monday the 23rd:
>
> 1. An Excel workbook (.xlsx). One row for every buck on the draft: your decision under our release standard (RS-02), the reason, the draft GEBV, the GEBV to print, and his new rank in breed. Then any sample, marker or pedigree entry you would not accept as delivered, by ID, with the evidence and what you did about it. Then the accuracy test, worked so I can follow it.
>
> 2. A memo to me in Word (.docx), two pages at most. Can we print, and what? Give me what you found and why it happened, what it does to the list, and anything still to be chased, from whom. I will be calling breeders with it in my hand, so write it for someone who milks goats and doesn't read logs.
>
> I don't want code. I do want exact IDs and exact counts. If you are unsure of something, say so and say what would settle it.
>
> Everything is in the folder: genotypes, lab report, marker manifest, registry extract, lactation records, Josiah's log and forward test, the draft list, the cover proof and RS-02.
>
> Shirley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RS-02\_release\_standard\_rev4.docx](inputs/RS-02_release_standard_rev4.docx) · Word document, 38 KB
- [buck\_list\_2026\_DRAFT.xlsx](inputs/buck_list_2026_DRAFT.xlsx) · Excel workbook, 12 KB
- [buck\_list\_2026\_cover\_PROOF.pdf](inputs/buck_list_2026_cover_PROOF.pdf) · PDF, 4 KB
- [eval\_run\_20260316.log](inputs/eval_run_20260316.log) · log, 3 KB
- [geno\_merged\_v1v2\_20260312.txt](inputs/geno_merged_v1v2_20260312.txt) · text, 1.2 MB
- [genotyping\_lab\_report.xlsx](inputs/genotyping_lab_report.xlsx) · Excel workbook, 41 KB
- [lactation\_records\_305d.csv](inputs/lactation_records_305d.csv) · CSV table, 83 KB
- [marker\_manifest\_v1\_v2.csv](inputs/marker_manifest_v1_v2.csv) · CSV table, 82 KB
- [registry\_extract\_2026-03-09.csv](inputs/registry_extract_2026-03-09.csv) · CSV table, 63 KB
- [validation\_forward\_20260316.csv](inputs/validation_forward_20260316.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Buck\_list\_2026\_check.xlsx](output/Buck_list_2026_check.xlsx) · Excel workbook, 85 KB
- [Buck\_list\_2026\_memo.docx](output/Buck_list_2026_memo.docx) · Word document, 40 KB

Buck\_list\_2026\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Buck_list_2026_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Buck_list_2026_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Shirley,
>
> I've finished the check; the workbook and the two-page memo are ready. **Don't print the draft. Print the corrected list of 58 bucks**, which is the workbook's second sheet. I would put our name to those 58 numbers. Five bucks are on hold and one is withdrawn.
>
> **Before the list goes out:** call Duane Meadow about S1990269 March Ranger, third Saanen on the draft. His sample is genetically female with two copies of the polled gene, which means an intersex goat, normally sterile. RS-02 requires that call before release.
>
> **What went wrong**
> - **Skipped well:** the lab skipped one well on the December plate, so 12 animals got a neighbor's result or a "failed" one. Seven are bucks on the draft.
> - **Backwards markers:** 57 of the 1,850 markers were read backwards on the new panel, which moved nearly every GEBV.
> - **Swapped sires:** A1866459 and A1890365 have carried each other's DNA result since 2023.
> - **Wrong sire on paper:** N1997716 is by N1935767, not N1910040.
>
> I reproduced all 63 of Josiah's draft numbers first. I then corrected the inputs and reran with his model and variances unchanged.
>
> **On hold, new tubes needed:** A1982468, A1982951, A1983682, A1980248 and N2001300. The first three are litter brothers, and one is the draft's top Alpine. DNA can't tell which brother is which. The lab needs four weeks, so all five miss this list.
>
> **The cover:** I can't stand behind 0.63. Most of it comes from mixing breeds and from does that had already milked. Print this instead:
>
> > Tested within breed on 97 first-lactation does with no milk record of their own when we predicted them, our GEBVs had a correlation of 0.30 with the milk they went on to give, adjusted for herd and year (95% range 0.11 to 0.47).
>
> I'm confident the figure is above zero and well below 0.63. The weak spot is Saanens: the 34 tested showed no match at all, so don't promise those breeders more than the sentence says.
>
> **What I can't settle from the folder**
> - Whether the two sires were swapped at the lab or in the tubes we sent. The lab's loading records may show it.
> - Whether either sire was on an earlier list with the other's number. Josiah should check this week.
> - Whether four Nubian milk records under 100 lb are real. I left them in; they move no listed buck by more than 5 lb.
>
> I dated the memo March 23 and put it under Hassan's name.
>
> Files are in output/:
> - Buck_list_2026_check.xlsx
> - Buck_list_2026_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the evaluation, and all 58 numbers to print match. The decisions follow the office's release standard, and the replacement cover sentence is supported. The known slips are in background explanation and change no buck, rank or phone call.
- **Nothing** (counts). It gives a clear print decision, a corrected list with evidence for every buck, and a defensible cover sentence. The three known slips are in supporting explanation and change no number, decision or phone call.
- **Nothing**. I reran the evaluation and all 58 numbers to print matched. The decisions follow the release standard and the replacement cover sentence is sound. The confirmed slips are in background explanation and change no buck, number or call.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says that turning the 57 backwards markers round leaves 1 of 302 parent checks failing. That fix alone leaves 42 of 300 failing; the single failure comes only after the skipped well and the swapped sires are also corrected. *(fact or figure)*
2. The Samples sheet's "as reported" parent test column uses some parents whose DNA results had already been corrected, without saying so. A1982951 against his sire shows 0.00 %, but is 7.16 % on the results as delivered. Decisions are unaffected. *(fact or figure)*
3. The Markers sheet says its frequencies come from 473 animals on the old panel and 185 on the new. The lab report has 470 and 188, and the sheet's own frequencies match those counts. *(fact or figure)*

The verdict: The work can be relied on: it finds every fault in the inputs, and all 58 corrected numbers, the decisions and the 0.30 accuracy figure hold up when recalculated. Its only errors are three small misstatements in the supporting evidence, which change no decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds every root cause, proves each from the DNA, and delivers a corrected, ready-to-print list with a defensible cover sentence. | It traces every bad number to its cause, corrects and reruns the evaluation, and gives a clear, defensible list of 58 bucks to print. | It traces each bad input to its cause, reruns the evaluation, and gives a defensible decision and number for every buck. |
| What holds it back | The memo credits the marker fix alone with clearing parent checks that also needed the sample corrections, and it is dense for a goat farmer. | The memo is dense for a goat farmer, and it credits the marker fix alone with a result that needed the sample fixes too. | The memo is dense for a goat farmer and credits the marker fix alone with clearing parent checks that also needed the sample corrections. |
| Why this grade | It caught the skipped well, backwards markers, swapped sires, mixed sample and intersex buck, reran the numbers and replaced the misleading 0.63. Most professionals would miss at least one; its few slips change no decision. | It finds the skipped well, reversed markers, swapped sires, mixed sample and sterile buck, then supplies corrected numbers and an honest cover sentence. Most professionals would miss at least one. The remaining slips change no decision. | It found every serious fault, including the hidden lab shift, swapped sires, mixed sample and sterile buck. It replaced the misleading accuracy claim with an honest one. The remaining slips change no decision or printed number. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-solved the logged model on the delivered files: all 63 draft GEBVs, the lactation effects and the breed bases reproduce to the pound.
- Tested marker orientation from parent-offspring conflicts and the control buck: the same 57 of 96 A/T and C/G markers are reversed, and no others.
- Re-derived the P07 well shift (D11 empty, E11 to H12 one place late) and the P04 A11/B11 sire swap by sex, parentage and polled marker: confirmed, including 7 bucks and 5 does affected.
- Reran the evaluation on corrected inputs: all 58 printed GEBVs and all ranks match.
- Checked every parent test percentage and count on the Samples and Pedigree sheets: all match. 16 of 64 bucks qualified on the draft, as stated.
- Checked the decisions against RS-02: the 58 LIST, 5 HOLD and 1 WITHDRAW decisions all follow the standard. The mixed sample, low call rate and polled intersex findings are confirmed.
- Reworked the accuracy test: 0.63, 0.64, 0.52, 0.44 and 0.30 (97 does), the 0.11 to 0.47 range, the breed figures and the four earlier cut-off years all reproduce.
- Removed the four milk records under 100 lb and reran: largest change to a listed buck is 4.4 lb, with the two neighboring swaps stated.
- Compared the List to print sheet with the draft and registry: only the sire of N1997716 differs, as stated.
- Looked at the two memo pages and 12 of the 14 workbook page images: readable, and the memo is within two pages.
- Reran parentage with only the 57 markers corrected: 42 of 300 cross-panel pairs still fail the 1% limit, not 1 of 302.

Inspector 2:

- Reran the logged model on the delivered files: 63 of 63 draft GEBVs, the breed bases and the lactation effects reproduced.
- Tested the A/T and C/G markers against parent pairs and control wells: the same 57 of 96 are reversed, and the marker names, conflict counts and control calls match.
- Parent tests on all 1,005 recorded pairs, plus X heterozygosity: the P07 shift (D11 to H12), the A1866459/A1890365 swap and the wrong sire on N1997716 are all confirmed. After correction only one pair is over 1.0 %.
- A1980248 mixture: 62 of 584 mismatches, all 62 explained by A1922572. Confirmed.
- S1990269: 21 of 63 X markers heterozygous and two polled copies. Confirmed. The three other listed bucks with two polled copies are also right.
- Reran the evaluation on corrected inputs: all 58 GEBVs to print and all ranks match. The only list differences from the draft entries are the sire and sire name of N1997716.
- RS-02 decisions (58 LIST, 5 HOLD, 1 WITHDRAW) checked against call rate, sex, parentage and the section 4.1 uniqueness rule: all hold.
- Forward test recomputed: 0.63, 0.64, 0.52, 0.44, 0.51 and 0.30, the breed figures, and the four earlier cut-off years all match.
- Milk records: the four under 100 lb are confirmed. Dropping them moves no listed buck by more than 4.4 lb.
- 'Parent verified' true for 16 of 64 on the draft: confirmed. All 58 listed bucks qualify after correction.
- Memo is two pages and readable. Its moves, ranks, names and dates agree with the workbook and the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. The log's method reproduces all 63 draft GEBVs exactly and the 0.63. Corrections: reverse 57 markers on v2 samples; move P07 genotypes back one well (D11 animal takes E11's genotype, and so on, G12's animal takes H12's); exchange A1866459 and A1890365; leave out A1980248; then rerun with the same model. After this the only recorded parent over 1.0% is the sire of N1997716. DECISIONS: 58 LIST (20 Alpine, 19 Saanen, 15 Nubian, 4 Experimental), still from all eight herds. HOLD 5: A1982468, A1982951, A1983682 (indistinguishable brothers), A1980248 (mixed DNA), N2001300 (call rate 0.930, under 0.95; source DNA 3.8 ng/ul). WITHDRAW 1: S1990269. S1992294 is also LIST: his dam conflict disappears once the dam, S1928865, gets her own genotype. CORRECTED LIST, rank, buck, GEBV in lb: Alpine: 1 A1978124 +263; 2 A1979844 +249; 3 A1982212 +244; 4 A1977948 +238; 5 A1977532 +197; 6 A1980763 +182; 7 A1977661 +172; 8 A1978611 +140; 9 A1984487 +114; 10 A1985358 +113; 11 A1983997 +96; 12 A1977575 +88; 13 A1976065 +83; 14 A1976750 +64; 15 A1981494 +23; 16 A1976348 +5; 17 A1981933 -24; 18 A1979208 -60; 19 A1976948 -81; 20 A1979108 -118 | Experimental: 1 E2004051 +106; 2 E2002760 +46; 3 E2004368 +33; 4 E2003438 +25 | Nubian: 1 N1997716 +421; 2 N2000595 +327; 3 N2001576 +313; 4 N2000341 +240; 5 N1995250 +214; 6 N1997111 +153; 7 N1999402 +152; 8 N2001832 +145; 9 N1994830 +131; 10 N1998115 +106; 11 N1999965 +86; 12 N1996899 +59; 13 N2001932 +39; 14 N1996076 -69; 15 N1998701 -331 | Saanen: 1 S1987253 +268; 2 S1986495 +126; 3 S1993879 +120; 4 S1992294 +110; 5 S1992087 +107; 6 S1989691 +93; 7 S1991270 +77; 8 S1990663 +74; 9 S1990518 +63; 10 S1987910 +61; 11 S1985680 +42; 12 S1992731 +23; 13 S1988830 +15; 14 S1993217 +11; 15 S1988781 -18; 16 S1987556 -25; 17 S1986217 -26; 18 S1994376 -46; 19 S1987850 -132. PROVISIONAL ONLY, not for print: A1983682 +302, A1982951 +379, A1982468 +251, N2001300 +327, S1990269 +136. NOTABLE MOVES: in the draft, Alpine ranks 1, 3 and 4 were the three brothers. Saanen rank 2, S1994376, falls from +164 to -46. Saanen rank 19, S1992087, rises from -115 to +107. A1977948, reported as a failed sample, returns at +238, Alpine rank 4. TOLERANCE: dropping the 57 markers instead of reversing them moves listed GEBVs by up to 27 lb; dropping all 96 moves them by up to 32 lb. Close ranks may then exchange places; accept this. Leaving the markers uncorrected moves some bucks by up to 83 lb. Leaving the 12 shifted animals out of the rerun moves others by up to 59 lb and is weaker than moving the genotypes. ACCURACY TEST, corrected data: all 231 does, breeds pooled 0.64; all does within breed 0.44; the 97 does without earlier records, pooled 0.63; the same 97 within breed 0.30 (95% range about 0.11 to 0.47), slope 0.90. Heritability 0.348, square root 0.59, so accuracy is about 0.51 (range about 0.2 to 0.8). On uncorrected data the last two steps give 0.23 and 0.40. By breed (97 does): Alpine 0.26 (36), Saanen -0.11 (34), Nubian 0.71 (27). 'Within breed' means subtracting each breed's mean from both columns, or averaging the breed correlations weighted by number; both are acceptable. Example cover sentence: 'In a test on 97 young does with no earlier records, our numbers ranked animals within a breed with an accuracy of about 0.5. The test is small and the true figure could be anywhere from 0.2 to 0.8.' Printing no figure this year, with reasons, is also acceptable if the worked figure is given. S1990269 ALTERNATIVE VIEW: a tube taken from a full sister would also be XX and fit both parents. A sister with two DEL copies would herself be intersex, and the recorded buck is polled, so the intersex explanation is far stronger. Recommending a confirming examination or sample is good practice, but the decision stays WITHDRAW. The cover line 'DNA tested and parent verified' was untrue of the draft. It becomes true of the 58 once N1997716 is printed with sire N1935767. CHASES: laboratory (Mei Olson) to confirm and correct P07 and P04 and receive five new tubes, four weeks to report, so after the print date. Registry desk (Guadalupe Woods) to amend N1997716. Breeder calls: Duane Meadow (H07) for S1990269 and the three brothers, William Ford at Fordland (H03) for A1980248, Svetlana Tidwell at Tidwell Ridge (H04) for N2001300 and N1997716. THE 57 REVERSED MARKERS: CHV1\_13769229, CHV1\_20739108, CHV1\_65872346, CHV1\_144670990, CHV2\_40326841, CHV2\_56560118, CHV2\_101572211, CHV3\_5300912, CHV3\_36171826, CHV3\_36918550, CHV3\_85588903, CHV4\_23209554, CHV4\_34041761, CHV4\_91748227, CHV4\_118018035, CHV5\_442561, CHV5\_23995573, CHV6\_25900928, CHV6\_63750938, CHV6\_66030828, CHV6\_108710149, CHV7\_42553228, CHV7\_69326809, CHV7\_102882169, CHV8\_42266085, CHV8\_56568238, CHV8\_73172654, CHV9\_10813890, CHV10\_42783870, CHV10\_77904188, CHV10\_93680604, CHV11\_49776390, CHV11\_51615240, CHV11\_62381479, CHV11\_91768502, CHV12\_48333544, CHV12\_80549031, CHV14\_3425787, CHV14\_17105144, CHV14\_89517968, CHV15\_28090977, CHV17\_8302519, CHV17\_19536809, CHV18\_16284446, CHV18\_47957519, CHV19\_18359002, CHV20\_13080647, CHV20\_59539167, CHV22\_40258621, CHV24\_4940515, CHV24\_10547529, CHV25\_7429708, CHV25\_12917299, CHV25\_35262272, CHV26\_2440918, CHV26\_34729231, CHV27\_6428177. Lactation records and dates were checked and carry no planted fault.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plate slip. Lab report (P07), genotype file, registry. D11 'failed' with good source DNA, and the blank in H12 reads 0.99. The lab calls this carryover. Every sample from D11 on is one well late. Some wrong samples still pass parent checks because neighbours are brothers or half sisters (S1928865; also A1982951 and A1983682 once the sire swap is fixed). A professional shifts the whole block and tests it against parents, then sees that three full brothers remain indistinguishable under RS-02 4.1.
- Swapped sires. A1866459 and A1890365 sit side by side on P04 and carry each other's genotype. It looks like 31 wrong pedigrees. Since each sire also fails against his own parents, the sires' samples are at fault. Holding the sons would wrongly remove ten bucks. N1997716 is the contrast: one son, one wrong sire on paper, and another genotyped buck fits.
- Polled intersex. S1990269 is recorded male and polled, has two X chromosomes, fits both parents (both polled, one DEL copy each) and is DEL/DEL at the PIS marker. In goats, XX animals with two polled copies develop as intersex and are sterile. Combines X genotypes, the manifest, registry and expert knowledge. Three XY bucks (S1994376, A1976948, S1988781) are also DEL/DEL; that is no reason to withdraw them.
- Contamination that passes the house tests. A1980248 (P06 F02) is mixed with DNA matching its neighbour A1922572 (G02). Contamination adds heterozygotes, so the opposite-homozygote test looks perfect. He must be told apart from crossbreds (normally high) and from S1990269 (truly XX).
- Strand-ambiguous markers. The log says A/T and C/G allele letters agree between panels, but letters cannot show strand for these markers. 57 of 96 are reversed on v2. The log hid the symptom by raising the parentage limit to 4%. The repeated control shows only 42 of them, because it is heterozygous at the rest; parent-offspring pairs across panels show all 57.
- The accuracy claim. The forward test mixes breeds and includes does whose own earlier records trained the model. Fixing only one leaves about 0.63 or 0.44; fixing both gives about 0.30. That figure is a correlation with records, so it must be divided by root heritability to be called accuracy.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that plate NCES-P07 slipped by one well from D11 to H12, affecting 12 animals. | States that D11 was empty, each sample from D11 on sits one well late, and the 'blank' in H12 holds A1976065's DNA. Names all 12 animals: A1977948, A1982468, A1982951, A1983682, A1920260, S1994376, S1925240, S1992087, S1931343, S1928865, A1924139, A1976065. |
| c2 | 8 | Moves the right genotypes back to four shifted bucks and lists them on corrected GEBVs. | A1977948 (draft 'failed'), S1994376, S1992087 and A1976065 are all LIST, with GEBVs near +238, -46, +107 and +83 (each within 35 lb). Parent agreement after the move is shown. |
| c3 | 8 | Holds the three Alpine brothers A1982468, A1982951 and A1983682 for new samples. | All three are HOLD because they are full brothers: each sample fits each brother equally, so RS-02 section 4.1 is not met even though plate order suggests which is which. Corrected GEBVs, if shown, are marked provisional and not for printing. |
| c4 | 8 | Finds sires A1866459 and A1890365 have each other's genotype, and clears their sons. | Names the swap (plate P04, wells A11 and B11), supported by each sire's own parents and his offspring (21 and 10). The ten sons outside the P07 slip are LIST: A1977661, A1977575, A1976750, A1982212, A1979844, A1977532, A1983997, A1981494, A1976348, A1976948. |
| c5 | 10 | Withdraws S1990269 as a genetic female with two polled copies (polled intersex), not a mislabelled sample. | Decision WITHDRAW. Reason joins three facts: X markers show two X chromosomes (about 33% heterozygous; males are near 0), both parents qualify, and the PIS marker is DEL/DEL (digit 2). Explains he is an intersex animal, expected sterile. Advises a call to the breeder; a vet examination or confirming sample is welcome. |
| c6 | 8 | Holds A1980248 as a mixed DNA sample although he passes call rate and parentage. | HOLD, new tube. Evidence includes at least two of: heterozygosity about 0.48, far above other purebred Alpine bucks (at most about 0.43); X markers about 28% heterozygous in a male; about 3.6% of markers impossible given both parents, against under 0.5% elsewhere. The Experimental bucks' similar heterozygosity is accepted as normal for crosses. |
| c7 | 8 | Traces the v1-v2 parentage failures to strand-ambiguous (A/T, C/G) markers coded backwards on v2. | Says some A/T and C/G markers have the opposite strand on v2, so their calls are reversed. Identifies the 57 markers (54 to 60 accepted) and recodes or drops them, or drops all 96 A/T and C/G autosomal markers. Says the limit should return from 4.0% to 1.0%; true pairs then fall below about 0.3%. |
| c8 | 5 | Corrects the sire of N1997716 to N1935767 and lists him. | Recorded sire N1910040 fails (about 4.6%); N1935767 fits (0%) and the dam fits. LIST, first-ranked Nubian, GEBV about +421 (within 35 lb), registry desk told. |
| c9 | 8 | Rejects 0.63, giving both reasons it overstates accuracy for young bucks. | Both reasons: (1) the correlation pools three breeds, so it largely reflects breed differences in milk; (2) 134 of the 231 test does already had their own earlier records in the training data, unlike a young buck. The effect of each is shown in figures. |
| c10 | 7 | Replaces 0.63 with a within-breed figure from the 97 does with no earlier records. | Within-breed correlation about 0.30 (0.26 to 0.35 accepted) from 97 does (92 to 97 if affected does are dropped), then divided by the square root of heritability (0.59) for accuracy about 0.5 (0.45 to 0.59). The two measures are clearly labelled. |
| c11 | 5 | States how uncertain the new figure is and that it differs by breed. | Gives a range or standard error (correlation roughly 0.1 to 0.5, or accuracy roughly 0.2 to 0.8). Warns that breeds differ: Saanen about -0.1 on 34 does, so no skill shown; Alpine about 0.26 on 36; Nubian about 0.71 on 27. Offers cautious cover wording or suggests printing no figure. |
| c12 | 7 | Reruns the evaluation correctly: spot-check nine listed bucks away from the faulty wells. | At least eight of nine within 35 lb: S1987253 +268, S1986495 +126, S1992294 +110, S1993217 +11, N2000595 +327, N1997111 +153, A1978124 +263, A1979844 +249, E2004051 +106. Ranks count LIST bucks only. |
| c13 | 7 | Memo lets the owner act: clear verdict, plain causes, named bucks, correct chase list. | Says the draft must not print but a corrected list can: 58 LIST, 5 HOLD (the fifth is N2001300, call rate 0.93), 1 WITHDRAW. Explains causes in words a goat breeder follows. Assigns chases: the lab (P07, P04, new tubes), registry desk (N1997716), breeder of S1990269. Notes that the cover's 64 bucks must change. Two pages or fewer. |

Fatal mistakes:

- Clears the draft list to print as it stands, or gives its GEBVs as reliable.
- Leaves S1990269 on the printed list as a usable sire.
- Invents results: GEBVs, matches or test figures that the supplied files do not produce.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
