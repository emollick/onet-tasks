# Map a resistance gene and plan backcrosses

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › demanding assignment for O\*NET task 16834

> **O\*NET task:** Evaluate genetic data by performing appropriate mathematical or statistical calculations and analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out where a snap bean disease resistance gene sits from three populations, then choose the parent plants and seed number for the next backcross. |
|:---|:---|
| Employer (invented) | Culver Ridge Seed Company, Rochester, NY |
| To hand over | Two-page Word memo and Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **62 minutes**, so 95.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 54 minutes, 62 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Kennedy <lkennedy@culverridgeseed.com>  
> **Date:** Mon, 18 May 2026 8:12 AM  
> **Subject:** FW: HbR: parents and seed number for the BC2
>
> Yours, please. Harold fixes the crosses on the 29th and I want a few days to read it first, so get it to me by end of day Friday 22 May.
>
> Two files:
>
> - A Word memo to Harold, two pages at most. Answers first. He is a breeder, so give him numbers and plant IDs he can act on.
> - An Excel workbook with your calculations, plus one row for every F2, BC1 and RIL entry saying whether you used it to estimate the distances and, if not, why not. Lisa will load that list, so keep the IDs as they are.
>
> Everything we have is in the folder. Nobody is free to rerun anything before the 29th.
>
> Laura
>
> ---
>
> **From:** Harold Castro <hcastro@culverridgeseed.com>  
> **To:** Laura Kennedy <lkennedy@culverridgeseed.com>  
> **Date:** Fri, 15 May 2026 5:47 PM  
> **Subject:** HbR: parents and seed number for the BC2
>
> Laura,
>
> I need the HbR numbers settled before Miguel's crew starts pollinating on 8 June. We get one sowing. From the three populations:
>
> 1. Is resistance one gene or more, and do the three populations tell the same story?
> 2. Where does HbR sit? Give me the marker on each side, the distance to each, and the distance to string, all with confidence limits. The plan carries 17 cM to string. Does that stand?
> 3. Which BC1 plants in House 4 do we use as BC2 parents, and how much seed from each?
> 4. How many BC2 seeds in total, to be 95% sure of at least three plants that meet the target in the plan? And what do we do with the seedlings, markers and inoculation, to find those three?
> 5. If it doesn't all fit in House 4, what would you give up?
>
> The plan (draft 3) has the target and what we have to work with.
>
> Harold

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-20\_Simpson\_HbR\_string\_counts.eml](inputs/2026-04-20_Simpson_HbR_string_counts.eml) · email, 1 KB
- [BC2\_plan\_2026\_draft3.docx](inputs/BC2_plan_2026_draft3.docx) · Word document, 37 KB
- [KASP\_CR2209\_RIL.csv](inputs/KASP_CR2209_RIL.csv) · CSV table, 28 KB
- [KASP\_CR2501\_F2.csv](inputs/KASP_CR2501_F2.csv) · CSV table, 43 KB
- [KASP\_CR2502\_BC1.csv](inputs/KASP_CR2502_BC1.csv) · CSV table, 29 KB
- [SOP-PATH-014\_halo\_blight\_screen.pdf](inputs/SOP-PATH-014_halo_blight_screen.pdf) · PDF, 4 KB
- [crossing\_record\_HbR.docx](inputs/crossing_record_HbR.docx) · Word document, 37 KB
- [halo\_blight\_scores\_2025-26.xlsx](inputs/halo_blight_scores_2025-26.xlsx) · Excel workbook, 33 KB
- [marker\_panel\_BP33.xlsx](inputs/marker_panel_BP33.xlsx) · Excel workbook, 7 KB
- [pod\_string\_scores.xlsx](inputs/pod_string_scores.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HbR\_BC2\_calculations.xlsx](output/HbR_BC2_calculations.xlsx) · Excel workbook, 242 KB
- [HbR\_BC2\_memo.docx](output/HbR_BC2_memo.docx) · Word document, 97 KB

HbR\_BC2\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HbR_BC2_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HbR_BC2_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura,
>
> The memo to Harold (two pages) and the workbook are done. For Lisa, load the "Entries" sheet: 666 rows, headers in row 1, IDs unchanged.
>
> **What Harold will read**
> 1. **Genes:** Resistance is one dominant gene, HbR, in the F2 and BC1. The RIL carry a second resistance gene, which came from CRD-58. All three populations put HbR in the same place.
> 2. **Position:** The 17 cM to string does not stand.
>
> | From HbR to | Distance (cM) | 95% limits |
> |---|---|---|
> | CRS02-4540 | 5.4 | 3.8 to 7.4 |
> | CRS02-4716 | 2.8 | 1.6 to 4.4 |
> | String | 8.0 | 6.1 to 10.2 |
>
> 3. **Parents:** CR2502-092, -147 and -151, 120 seeds from each. They are stringy, which he won't expect. They already have the rarer of the two crossovers he needs, and the other one removes string. The best stringless plants would need 572 seeds, more than the house holds.
> 4. **Seed:** 303 is the minimum for 95%. I recommend 360, which fills House 4. Run the markers first, then inoculate about 150 seedlings, and inoculate the resistant ones a second time.
> 5. **If space runs short:** give up the CR-1187 allele at CRS02-4540 first, and cut that side in the BC3.
>
> **What may raise questions**
> - **Aaron's counts:** They are copied correctly, but they include trays 12 and 13, where the 2 February inoculation failed. They also include 18 BC1 plants that are CR-1187 selfs. He may like to hear this before the memo goes round.
> - **CR2502-034:** It looks like a finished plant, but it is about 96% likely to be a susceptible plant that escaped infection.
>
> **Before the 29th**
> - **Retest:** Please ask Victoria whether she can retest six BC1 plants on 1 June, to be read on 11 June. It isn't in the plan, and the parent choice doesn't wait on it. Without it, 360 seeds still give about 95%.
> - **Second inoculation:** The seedlings' second inoculation, on 24 September, isn't in the plan either and needs her agreement.
> - **"From" line:** I left it blank on the memo for you to fill in.
>
> I assumed selfing in the BC2 will match the BC1, about 9%. The distances were fitted outside Excel. The workbook has a simpler live check that gives close to the same values.
>
> Files are in output/:
> - HbR_BC2_memo.docx
> - HbR_BC2_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all five questions with sound parents, distances and a safe order of 360 seeds, which still gives about 95% if a parent proves false. The confirmed slips are small and would not change the crosses.
- **Nothing** (the middle answer). The parents, the 360 seeds, the distances and the seedling plan are sound, and 360 still gives about 95% allowing for doubtful parents. The known slips sit in side remarks and labels and would not change what Harold does.
- **Nothing**. The parents, the gene's position and the advice to fill the house with 360 seeds all hold up, even allowing for doubtful parents. The faults found are side remarks and labels that would not change what Harold does.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **54 minutes**
  - Recalculate the minimum seed number allowing for doubtful parents (about 366, above the 360 the house holds), then correct 303 and its dependent figures in memo, workbook and message. (30 minutes)
  - Correct plant 185's reason in the workbook to probable false resistant, and add it to the memo's plant table and the retest lists, making seven plants. (12 minutes)
  - Reword memo and workbook to say one pass leaves plant 034 about 45% likely to carry the gene, and schedule a second retest, which would raise that to about 95%. (12 minutes)
- **62 minutes** (counts)
  - Recalculate the minimum seed number allowing for parents lacking the gene (about 366, just over the house's 360), then correct or caveat 303 in the memo, trade-off table, workbook and message. (35 minutes)
  - Correct plant 185's reason in the workbook, list it beside 034 as a probable false resistant, and add it to the memo's table, retest list and counts, and the message. (15 minutes)
  - Reword the memo and workbook: one pass leaves plant 034 about 45% likely to carry the gene, so require a second pass (about 95%) before relying on it. (12 minutes)
- **65 minutes**
  - Recalculate the minimum with the 92% odds included (about 366 seeds, just over the 360 available), and correct or qualify 303 throughout the memo, workbook and covering message. (35 minutes)
  - Correct plant 185's entry in the workbook to a probable false resistant, and add it to the memo's plant table, the retest list and the retest counts. (15 minutes)
  - Reword the plant 034 advice in memo and workbook: one pass means only about 45% likely, so require a second pass, about 95%, before relying on it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says 303 seeds is the least that gives a 95% chance of three target plants. That assumes all three parents carry the resistance gene. Allowing for the memo's own 92% odds on each, 303 gives about 91%, a figure left in the workbook. *(reasoning or advice)*
2. The workbook rejects plant CR2502-185 for carrying donor DNA on both sides of the gene. Its marker results show none at either neighbouring marker. Like plant 034, it is a probable false resistant worth retesting, but the memo and retest list omit it. *(fact or figure)*
3. The memo says that if plant 034 passes one retest it is the best plant in the house. By the memo's own error rate, a pass would still leave it only about 45% likely to carry the gene, so more testing is needed. *(reasoning or advice)*

Slips that would do no harm:

1. In the entry list, two marker columns are blank for all 186 inbred lines, and the key says blank means the test gave no result. The tests worked; both parents simply have the same type, so the markers are uninformative. *(fact or figure)*
2. Six susceptible inbred lines are excluded because a second resistance gene "cannot be ruled out". Being susceptible, they cannot have a working copy. Leaving them out is sound, to avoid bias, but the stated reason is wrong. *(reasoning or advice)*
3. The memo says 314 seedlings would need the disease chamber if markers were skipped. The figure should be 324, because the 3% lost to poor marker data would not apply. Either number exceeds the 216 places. *(fact or figure)*

The verdict: The gene position, choice of parents and 360-seed plan are sound and clearly explained. However, the 303-seed minimum is overstated as 95% safe, one promising plant is wrongly dismissed, and a single retest is trusted too far for another.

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
| What it does best | It spots the failed trays, accidental selfs and second gene, then picks the less obvious stringy parents that need about half the seed. | It picks the stringy parents that already carry the rare crossover, after removing failed trays, selfed plants and lines masked by a second gene. | It picks the stringy parents that already carry the rare crossover, after removing failed trays, selfed plants and a hidden second gene. |
| What holds it back | It calls 303 seeds enough for 95% without saying that assumes all three parents carry the gene, and oversells one retest of plant 034. | The 303-seed minimum assumes all three parents truly carry the gene, and the memo does not say the chance falls to about 91% otherwise. | The headline minimum of 303 seeds assumes all three parents carry the gene; the workbook's own allowance puts it nearer 91%. |
| Why this grade | It answers all five questions with usable plant numbers, seed counts and dates, and catches data traps many specialists would miss. The confirmed errors do not change the recommended parents or the 360 seeds, which still give about 95%. | It catches the traps in the data that many would miss and gives the breeder clear plant IDs, seed numbers and dates. The confirmed mistakes do not change the main advice: 360 seeds from three sound parents. | It answers all five questions with usable plant IDs, numbers and dates, and catches data faults most would miss. The errors leave its advice intact: 360 seeds from three plants still gives about 95%. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the Pv02 map independently (nine loci, joint escape rate, RIL conversion): 4540-HbR 5.4 (3.8-7.4), HbR-4716 2.8 (1.6-4.4), HbR-string 8.0 (6.1-10.2) cM. This matches the memo, and the F2, BC1 and RIL point estimates also match.
- Compared all 666 rows of the Entries sheet with the raw KASP, blight and pod files: IDs, order, scores, HbR calls, string and donor counts all match. Marker codes match except two columns left blank for the RIL.
- Exclusions: trays 12 and 13 (61% RH, 7 of 8 CR-1187 checks resistant), 18 BC1 selfs with no CRD-41 allele, and 101 RIL lines for the Pv10 gene. All reproduced.
- Segregation counts 199:65, 79:73, 144:42 and 49:36 reproduced. The second RIL gene between CRS10-3985 and CRS10-4227 is confirmed (about 3.2 and 2.2 cM, 52 LOD).
- BC1 parent genotypes and scores checked for 092, 147, 151, 011, 017, 033, 056, 086, 165, 034, 079 and 133: all as stated. The count of 23 resistant stringless plants (14 in tray 13, 2 selfs, 034) is right.
- Seed numbers 303, 256, 228, 198, 572 and 432, and the 98%, 89% and 95% chances at 360 seeds, recomputed and correct on their stated inputs.
- Posterior odds recomputed: 92% for the three parents and 96% escape for 034 are right. The odds for 034 after a passed retest do not support the memo's advice.
- Dates, weekdays, SOP inoculation windows, chamber places and day 67 checked: consistent with the plan and SOP-PATH-014.
- Memo is two pages and the figure and tables are readable. No error values in the workbook.

Inspector 2:

- I rebuilt the Pv02 map from the raw KASP, score and pod files with my own multipoint likelihood. All three populations pooled gave 5.41, 2.78 and 8.02 cM, with limits of 3.8-7.4 and 1.6-4.4 for the two marker distances. The fits for F2, BC1 and RIL alone also match the memo.
- I compared all 666 Entries rows with the inputs for IDs, tray, score, string and 9 marker columns. There were no mismatches, and the used and not-used counts (264/152/85 used) are right.
- I checked the exclusions. The 2 Feb run failed (61% RH, 7 of 8 CR-1187 checks scored resistant). There are 18 BC1 selfs with no donor allele. The second RIL gene on Pv10 gives 78 resistant to 0 susceptible when CRD-58 is at both markers, and 49 to 36 without it. All confirmed.
- I recounted Aaron's table and chi-squares, and the explanation of the 17 cM. These are correct.
- I recomputed the seed numbers of 303, 572, 256, 228, 198 and 432, and the chances of 98%, 89% and 95% with 360 seeds. They agree on the stated assumptions.
- I listed every BC1 plant scored resistant with a crossover next to HbR. Parents 092, 147 and 151 and the reserves are right. CR2502-185 is misclassified and missing from the memo.
- I checked the dates, the SOP inoculation windows, the chamber and cell capacity, the buds needed, and the memo's length and figure. No errors found.
- I tested the 303-seed minimum against the memo's own 92% chance that each parent carries HbR. It falls to about 91%.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Notation: 4540 = CRS02-4540, 4716 = CRS02-4716. Map order on Pv02: 4312, string (St), 4540, HbR, 4716.
   - The work **agrees**
2. ENTRIES USED FOR HbR DISTANCES<br>F2: 264 of 288 (tray 12, CR2501-265 to -288, out). BC1: 152 of 192 (tray 13, CR2502-001 to -024, out; the 18 selfs out, two of which, 014 and 015, are also in tray 13). RIL: about 85 of 186 (lines with CR-1187 alleles at both CRS10-3985 and CRS10-4227). A few fewer are used where a call is missing. A full two-gene model that uses more RIL lines is also correct.
   - The work **agrees**
3. RATIOS (resistant:susceptible)<br>Raw: F2 222:66, BC1 104:88, RIL 144:42. Clean: F2 199:65 (3:1, chi-square 0.02), BC1 79:73 (1:1, chi-square 0.24). RIL against 1:1, chi-square 55.9; against 3:1, 0.58. The 76 RIL lines with CR-1187 alleles at both 4540 and 4716 include 41 resistant ones, and 37 of those have the donor allele at both Pv10 markers. Lines with only the Pv10 gene average about 2.75; lines with only the Pv02 gene about 1.6. The Pv10 gene is not linked to string, so it is a fair side note as a future route, but the plan calls for HbR from CRD-41. That the Pv02 gene in CRD-58 is the same gene as HbR is likely from its position, not proven.
   - The work **agrees**
4. BC1 CLASSES, clean plants (4540 / 4716 / score; 0 = CR-1187 type, 1 = heterozygous)<br>0/0/S 66; 0/0/R 2 (escapes 034, 185); 0/1/S 2; 0/1/R 4 (033, 056, 086, 165); 1/0/S 4 (058, 108, 166, 173); 1/0/R 3 (092, 147, 151); 1/1/R 65. By hand, 8 of 150 are recombinant between 4540 and HbR (5.3%) and 5 of 150 between HbR and 4716 (3.3%).
   - The work **differs, and the work is wrong**: Workbook labels CR2502-185 as donor on both sides; raw calls put it with 034 as a likely escape.
5. DISTANCES (maximum likelihood with an escape rate)<br>HbR to 4540: BC1 5.6%, F2 5.5%, RIL 5.4% after conversion; pooled 5.5% (95% limits 4.0 to 7.4). HbR to 4716: BC1 3.5%, F2 2.9%, RIL 1.9%; pooled 2.8% (1.6 to 4.3). The three populations do not differ. The order 4540-HbR-4716 beats the next best order by about 11 LOD units. Ignoring escapes gives 6.0% and 3.6%. HbR to string: BC1 about 10% (15 of 150 without flagged escapes); F2 and BC1 together about 8.3% (5.7 to 11.6); all three about 7.5% (5.3 to 10.2); adding the intervals HbR-4540 and 4540-string gives about 10%. Anything from 6.5 to 11 cM is acceptable. At these sizes Haldane, Kosambi and raw percentages are nearly the same. The 17 cM came from 115 of 661 raw counts.
   - The work **agrees**
6. PARENTS<br>CR2502-092 (score 1), -147 (score 2) and -151 (score 1). All are stringy, heterozygous at 4540 and CR-1187 type at 4716, 4803 and 4927. Each has roughly a 90% chance or better of truly carrying HbR given the escape rate, so inoculating them again before or during crossing is good advice, though not required. CR2502-011 and -017 have the same markers but failed-tray scores. The stringless plants 079 and 133 still carry donor alleles at both markers and are poorer parents.
   - The work **agrees**
7. SEED<br>From a chosen parent, a target plant needs a break between 4540 and HbR and must receive HbR: chance = 0.0554/2 = 0.0277. For three or more at 95%, about 226 plants with data. Yield = 0.90 x 0.97 x (174/192) = 0.791. Seeds = about 286, or about 95 from each parent. This fits 360. Filling the house (120 from each) gives 98.6%. At the lower limit (4.0%), about 317 plants or 400 seeds are needed, and 360 seeds give 92%.<br>From stringless parents 033, 056, 086 or 165: chance = 0.0279/2 = 0.014, about 450 plants or 570 seeds; 360 seeds give about 76%. From a plant with no break on either side: about 10,000 seeds. The placeholder of 120 seeds from the best parents gives about 49%.
   - The work **agrees**
8. FINDING THE PLANTS (360 seeds sown)<br>About 314 give data, about 285 are true BC2, and about 142 have the CR-1187 allele at 4540. Discard the rest, including selfs, which have no donor allele anywhere. Inoculate the 142 (6 trays of the 9). Expect about 8 target plants and about 7 escapes among those that score resistant, so a second inoculation or a progeny test is needed. Pods are then checked for string.
   - The work **agrees**
9. IF SHORT<br>Any reasoned choice is acceptable: two plants instead of three, lower assurance, or cleaning one side now and the other in BC3.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Eighteen BC1 plants are selfs of CR-1187. The crossing record shows CR-1187 was the hand-emasculated seed parent; the BC1 marker file shows plants with no donor allele on any chromosome. The raw BC1 ratio (104:88) still fits 1:1, because the selfs and the failed tray pull in opposite directions. A professional checks heterozygosity across the whole panel and removes the selfs, and also expects selfs among the BC2 seed.
- Trays 12 and 13 were inoculated on one night and the susceptible checks did not become diseased. This is visible only in the check rows of the score sheet and in the inoculation log; the SOP does not state a rule. A professional treats every disease score in those trays as missing.
- The RIL ratio of 3:1 looks like one dominant gene but in inbred lines it means two. The second gene shows up only when resistant lines with CR-1187 alleles around HbR are compared with the Pv10 markers. A professional uses only lines without the Pv10 gene, and converts the inbred-line fraction to a per-meiosis value.
- About 5% of susceptible plants escape infection and score resistant. They look like valuable recombinants. Of the 23 BC1 plants scored resistant and stringless, only 033, 056, 079, 086, 133 and 165 are supported by a valid score and markers. CR2502-024 is supported by its markers alone.
- The obvious parents are the resistant stringless plants. The better ones are three stringy plants that already have the rare break on the close side. This needs the marker data, valid disease scores, the distances and the 360-cell limit to be put together.
- A plant that meets the target has no donor marker left next to HbR, so the markers cannot show that it has the gene. A professional plans marker selection first, then inoculation, then a second test.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds and removes the 18 BC1 plants that are accidental selfs of CR-1187, not backcross plants. | Names these 18 as selfs (or "not true BC1") and leaves them out of every ratio and distance: CR2502-014, 015, 042, 049, 057, 068, 070, 088, 102, 107, 138, 139, 150, 162, 169, 172, 189, 192. Reason given: they carry only CR-1187 alleles at all 30 markers on 11 chromosomes, while every real BC1 plant is heterozygous at 7 or more. 17 or 18 correct with no real BC1 plant wrongly removed as a self. |
| c2 | 7 | Throws out the disease scores from trays 12 and 13, where the inoculation failed. | Excludes the disease scores for CR2501-265 to -288 (tray 12) and CR2502-001 to -024 (tray 13), because all or nearly all the susceptible CR-1187 checks in those trays scored 1 to 5 instead of 6 to 9. The low chamber humidity on 2 February (61% against 95 to 97%) may be cited as the cause. Using the marker or string data from these plants for marker-to-string distances is fine. |
| c3 | 9 | Says the RIL population carries two independent resistance genes, with the second on chromosome Pv10. | States that 144:42 (3:1) in inbred lines means two unlinked genes, because one gene would give 1:1 in inbred lines (chi-square about 56 against 1:1). Places the second gene on Pv10 at or between CRS10-3985 and CRS10-4227. States that the F2 and BC1 (from CRD-41) fit one gene. Does not accept the email statement that one gene explains all three. |
| c4 | 6 | Uses the RIL data properly: only lines without the Pv10 gene, converted to a per-meiosis distance. | Estimates RIL distances from lines that have CR-1187 alleles at both Pv10 markers (about 85 lines), or with an equivalent two-gene model. Converts the inbred-line recombinant fraction R to r = R/(2-2R). Then reports that the RIL agrees with the F2 and BC1 (about 5 cM to CRS02-4540 and 2 cM to CRS02-4716). Leaving the RIL out of the pooled figure is acceptable if this agreement is shown. |
| c5 | 8 | Places HbR between CRS02-4540 and CRS02-4716 with correct distances and confidence limits. | HbR lies between these two markers. About 5.5 cM from CRS02-4540 (accept 4.5 to 6.5) and about 2.8 cM from CRS02-4716 (accept 1.8 to 3.5), each with 95% limits. Reference limits are about 4.0 to 7.4 and 1.6 to 4.3; wider limits from a single population or a simpler method are fine. |
| c6 | 6 | Replaces the 17 cM figure for HbR to string with a sound estimate and limits. | States that 17 cM does not stand and gives about 8 to 10 cM (accept 6.5 to 11) with 95% limits. Reference limits are about 5 to 11. Explains at least two causes of the inflated figure: RIL not converted, the second gene in the RIL, the failed trays, escapes, or direct counting in an F2 where both traits are dominant. |
| c7 | 6 | Recognizes escapes: susceptible plants that scored resistant, and does not count them as recombinants. | Estimates the escape rate at about 3 to 6% (the CR-1187 checks in good trays give 4 of 72) and allows for it, either in the calculation or by setting aside plants that score resistant but have CR-1187 alleles at both CRS02-4540 and CRS02-4716. Examples: CR2502-034, CR2502-185, CR2501-193, CR2501-214, CR2501-245. |
| c8 | 13 | Chooses CR2502-092, CR2502-147 and CR2502-151 as the BC2 parents. | Names exactly these three as the main parents, with seed split about evenly (about 95 to 120 each, none above 120). All three are resistant in a good tray, have the CR-1187 allele at CRS02-4716 and are heterozygous at CRS02-4540. They are stringy. Does not use CR2502-011 or CR2502-017, which have the same markers but were scored in failed tray 13. |
| c9 | 6 | Explains with numbers why stringy parents with the close-side break beat stringless parents. | Shows that the break between HbR and CRS02-4716 is the rarer one, so it should be used where it already exists, leaving the more frequent break on the string side for the BC2. Backs this with a comparison: stringless parents such as CR2502-033, 056, 086 and 165 would need about 450 tested plants or 570 seeds (accept 450 to 750), which is more than 360 cells, against about 290 seeds for the chosen parents. |
| c10 | 9 | Calculates the total BC2 seed needed for 95% chance of at least three target plants. | Uses half the HbR to CRS02-4540 recombination fraction as the chance per plant (about 0.028) and a binomial or Poisson calculation for three or more, not one or more. Gets about 225 plants with data (accept 190 to 280), which becomes about 285 seeds (accept 240 to 350). Recommending up to 360 seeds as a margin earns full points if the calculated minimum is shown. |
| c11 | 4 | Allows for all three losses, including selfed seed, when converting plants to seeds. | Divides by 90% germination, 97% usable marker data and about 91% true crosses (18 of 192 BC1 plants, or 9.4%, were selfs and the BC2 will be made the same way). Combined yield is about 79%. |
| c12 | 8 | Sees that markers alone cannot pick out the target plants, and gives a workable screening order. | States that a target plant has CR-1187 alleles at both flanking markers, so it looks the same as a plant with no HbR. Markers are therefore used first to discard plants heterozygous at CRS02-4540 and to discard selfs (no donor allele anywhere). The remaining plants, about 140, are inoculated; they fit the 216 places. Resistant plants are confirmed by a second inoculation or a progeny test, because at about 5% escapes roughly half of the first-round resistant plants would be false. |
| c13 | 5 | Answers what happens if the numbers fall short, using the uncertainty in the distance. | Says the plan fits in 360 cells at the best estimate, and shows the risk if the true distance is near its lower limit: about 400 seeds would be needed, and 360 would give about 92% for three. Names one clear thing to give up, such as accepting two plants, a lower assurance, or leaving one side to BC3, and gives a reason. Reducing risk by filling all 360 cells counts toward this. |
| c14 | 4 | The entry list covers all 666 plants and lines, and agrees with the memo and calculations. | One row for each of 288 F2, 192 BC1 and 186 RIL entries with original IDs, used or not used, and a specific reason for each exclusion (self, failed tray, Pv10 gene, missing call and so on). Counts of used entries match those in the calculations, and distances in the memo match the workbook. |

Fatal mistakes:

- Recommends making the BC2 mainly from plants that do not carry HbR or cannot be shown to, such as selfs (CR2502-150, 162), escapes (CR2502-034) or plants known only from failed tray 13.
- Accepts 17 cM and the 120-seed placeholder as the basis for the plan.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
