# Build a sorghum prediction model and crossing list

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › demanding assignment for O\*NET task 16837

> **O\*NET task:** Create or use statistical models for the analysis of genetic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a genomic prediction model from four years of sorghum trials, choose 24 new crosses for summer 2026, and answer three questions about trust, odds and one hybrid. |
|:---|:---|
| Employer (invented) | Gypsum Creek Hybrids, Salina, KS |
| To hand over | Excel workbook, Word memo of up to two pages, and the analysis script |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 50) |
| Left for a person after the AI | **12 minutes**, so 99.6% of a person's time is saved (three judges: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **GYPSUM CREEK HYBRIDS**  
> Salina, Kansas
>
> **MEMO**
>
> **To:** Staff geneticist  
> **From:** Julie Vargas, breeding director  
> **Date:** April 13, 2026  
> **Re:** A prediction model, and the 2026 crossing list
>
> We have four years of yield trials on about 250 sorghum hybrids and marker data on all 82 of our parent lines. Until now I have picked crosses from trial averages. I want this summer's list to come from a model.
>
> Please build a genomic prediction model from our trial and marker data, and use it to choose the 24 crosses Ingrid will make this summer. What the crosses have to be is in `product_target_2026.docx`. What the crossing block can hold is in Ingrid's email. Ingrid needs the list by Friday, April 24.
>
> I also need answers to these:
>
> 1. If we had had this model at the end of 2024, how well would it have called the 2025 dryland trials? And how far should I trust it on the lines that have never been in a hybrid?
> 2. How many of the 24 should I expect to beat GC 5210 on dryland? I will be giving our growers that number, so tell me what it rests on.
> 3. Gary wants GX22-041 in a 40-acre seed production field this summer. His email is in the folder. Do we do it?
>
> Please hand over:
>
> - **An Excel workbook.** One sheet is the crossing list, which Ingrid will work from: seed parent, pollinator, pollinator planting date, and the predicted dryland yield against GC 5210, bloom and height. Another gives the prediction for every possible seed parent by pollinator cross, whether it can be used, and if not, why not. A third gives the model's main estimates and how well it was shown to predict.
> - **A Word memo to me, two pages at most.** Put the decisions and the answers to my three questions first, then whatever I need to know about the data and the model to rely on them. I am a breeder, not a statistician.
> - **The script you ran,** so we can run it again when the 2026 data are in.
>
> Everything we have is in the folder. Ingrid, Justin and Gary are all in the field this week and I am traveling, so use your own judgment where you have to and tell me what you decided.
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GBS\_GCH26-01.vcf](inputs/GBS_GCH26-01.vcf) · VCF file, 1.1 MB
- [GBS\_GCH26-01\_report.pdf](inputs/GBS_GCH26-01_report.pdf) · PDF, 8 KB
- [GX22-041\_gcastro.eml](inputs/GX22-041_gcastro.eml) · email, 1 KB
- [KASP\_trait\_panel.xlsx](inputs/KASP_trait_panel.xlsx) · Excel workbook, 9 KB
- [crossing\_block\_2026\_ibrooks.eml](inputs/crossing_block_2026_ibrooks.eml) · email, 1 KB
- [field\_log\_2022-2025.docx](inputs/field_log_2022-2025.docx) · Word document, 38 KB
- [hybrid\_list.csv](inputs/hybrid_list.csv) · CSV table, 7 KB
- [parent\_line\_register.xlsx](inputs/parent_line_register.xlsx) · Excel workbook, 11 KB
- [product\_target\_2026.docx](inputs/product_target_2026.docx) · Word document, 37 KB
- [site\_years.xlsx](inputs/site_years.xlsx) · Excel workbook, 7 KB
- [yield\_trial\_plots\_2022-2025.csv](inputs/yield_trial_plots_2022-2025.csv) · CSV table, 232 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GCH\_2026\_crossing\_list.xlsx](output/GCH_2026_crossing_list.xlsx) · Excel workbook, 132 KB
- [GCH\_2026\_memo\_to\_Vargas.docx](output/GCH_2026_memo_to_Vargas.docx) · Word document, 39 KB
- [gypsum\_gs\_2026.py](output/gypsum_gs_2026.py) · Python code, 47 KB
- [model\_run\_log.txt](output/model_run_log.txt) · text, 20 KB

GCH\_2026\_memo\_to\_Vargas.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GCH_2026_memo_to_Vargas.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GCH_2026_memo_to_Vargas.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julie, the crossing list is ready for Ingrid, along with a two-page memo and the script. All 24 crosses meet every rule for a single cross and Ingrid's block limits. On average they are predicted to yield 2 bu/ac more than GC 5210 on dryland, and the best ten 4 to 11 more.
>
> **The list falls short on food grade:** it has 2 food-grade crosses, not the 6 you asked for. Only two exist that pass every other rule, because none of our white-grain, tan-plant seed parents carries RMES1.
>
> **Your three questions**
> 1. **How well would it have called 2025?** Well. On the 62 hybrids new to dryland trials that year, the correlation with actual yield was 0.80; parent averages from the dryland trials would have given 0.66. For lines never in a hybrid, trust it to pick the family but not which sister line is better. On full sisters it did no better than a coin.
> 2. **How many of the 24 should beat GC 5210?** About 15, with 4 chances in 5 that it falls between 11 and 19. About 8 should win by 5 bu/ac or more. None of these crosses has been grown, so the number rests on their parents' and relatives' records.
> 3. **Does GX22-041 go in 40 acres?** No. It beats GC 5210 by 29 bu/ac under irrigation but loses by 9 on dryland, and it blooms 7 days later. GX22-056 is the better candidate: it beat GC 5210 in 8 of 10 dryland trials and is already food grade. There isn't enough parent seed on hand for 40 acres of either one.
>
> **Two corrections I made to the data**
> - The lab results for GR227 and GR234 were switched, so I switched them back.
> - Salina 2024 rep 2 was planted one packet off the map from range 12 on, so I moved those plots to the right hybrids.
>
> **What I need from you and Ingrid**
> - **You:** will Ingrid accept GR218 blooming 5 days after GB116, when her limit is 4? If so, GB116 × GR218 can replace GB120 × GR218. That gives you a third food-grade cross and slightly more yield.
> - **Ingrid, before May 15:** is the GR227 seed white? GR234 should be red. If the packets themselves were switched, four of the best crosses would be made with the wrong line.
>
> The workbook also has a fourth sheet listing every correction and assumption. The run log has the figures behind the memo. When the 2026 data are in, read its checks section first.
>
> Files are in output/:
> - GCH_2026_crossing_list.xlsx
> - GCH_2026_memo_to_Vargas.docx
> - gypsum_gs_2026.py
> - model_run_log.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The crossing list follows the rules and the three answers are sound, so planting can go ahead. But the script was requested for re-use with 2026 data, and it crashes once this year's crosses are added.
  - Fix the script line that assumes two untested food-grade crosses always remain, then test it with this year's 24 crosses added, so next season's re-run finishes. (10 minutes)
- **12 minutes** (counts). The crossing list obeys the crossing rules, openly falls short on food grade, and all three questions are soundly answered. But the script, requested for re-use with 2026 data, stops without producing files until one line is fixed.
  - Fix the one line in the script that crashes once this year's 24 crosses are added to the hybrid list, then test-run it with them added. (12 minutes)
- **15 minutes**. The crossing list follows the rules, and the memo's decisions and headline numbers hold, so both can be used now. But the script was requested for re-running with new data, and it stops without producing files once these crosses are added.
  - Fix the script line that assumes two untested food-grade crosses always remain, then test it with this year's 24 crosses added, so next season's re-run finishes and writes its files. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script is meant to be re-run when 2026 data arrive. Once this year's 24 crosses are added to the hybrid list, it crashes and writes no files, because one line assumes two untested food-grade crosses always remain. *(does not work)*

Slips that would do no harm:

1. The memo says eight of the 24 crosses are more likely to lose to GC 5210 than win. Its own crossing list shows eleven below a 50% chance; eight is the number below 35%. The headline of about 15 winners still holds. *(fact or figure)*
2. The memo's reasons why other food-grade crosses fail leave out tannin, a grain trait the target forbids. Tannin alone rules out GB116 × GR227, predicted 10 bu/ac above GC 5210. The workbook gives the right reason. *(missing)*

The verdict: The crossing list is sound and ready to use: it catches both hidden data errors, meets every rule for each cross and answers all three questions correctly. The main fault is that the script crashes when re-run with this year's crosses added.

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
| What it does best | It finds and fixes the switched marker samples and the misplanted trial rep, then builds a list that obeys every per-cross rule and block limit. | It caught the switched marker samples, the misplanted Salina rep and the hidden tannin crosses, then built a crossing list that follows Ingrid's rules. | It caught the swapped marker samples, the misplanted trial rep and hidden tannin crosses, then built the best list the rules allow. |
| What holds it back | The script, requested for re-use, crashes once this year's crosses are added to the hybrid list, so someone must repair it next season. | The script crashes once this year's 24 crosses are added to the hybrid list, so next year's re-run needs a code fix first. | The script crashes when re-run with this year's crosses added, so next year's update needs a code fix first. |
| Why this grade | The crossing list can be used now, hidden data errors were caught, and all three questions get honest, tested answers. The script bug is a small fix next year, and the miscounted losers do not change the headline. | The list can be planted as it stands, all three questions get clear, honest answers, and data errors many would miss were found. The script's re-run crash and one miscount are real but do not affect this summer's decisions. | The crossing list is sound and usable now, the three questions get honest, plain answers, and data traps most would miss were fixed. The script's re-run crash and a miscounted figure are repairable and leave this summer's decisions intact. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran gypsum\_gs\_2026.py on inputs/: finishes in about 1 minute and reproduces model\_run\_log.txt exactly
- Rechecked all 24 crosses against register, trait panel, hybrid list and Ingrid's email: bloom gap, newness, tannin, RMES1, fertility, seed and parent caps all pass
- Enumerated food-grade pairs: only GB125 x GR227 and GB103 x GR221 pass every other rule, as claimed
- GR227/GR234 marker swap: each sample conflicts 29% with its own pedigree and under 1% with the other's; correction is right
- Salina 2024 rep 2 shift: height and bloom match the next packet from about plot 1207 to the end of the rep; correction is right
- Recomputed GX22-041 and GX22-056 against GC 5210 by trial: the memo's yield differences and win counts hold after the correction
- Reran without the marker swap: four crosses go on GR234, as the memo says
- Reran without 23MCP: 21 of 24 crosses unchanged, as the workbook says
- Simulated a 2026 rerun with added plots, hybrids and site-years: script completes
- Bleach test against trait panel: GX24-015 clean, GX24-027 and GX24-031 tannin, agrees
- Compared the memo's win/lose breakdown with the chances on the crossing list: the count of likely losers does not match
- Looked at the memo pages and the first two workbook page images: readable, two pages, no overlaps

Inspector 2:

- Re-ran the script on the supplied inputs: about 1 minute, with the log and every workbook cell identical to what was handed in.
- Checked all 24 crosses against the register, trait panel, hybrid list and Ingrid's email for bloom window, dates, seed, A1/A2 fertility, tannin, RMES1, tall-gene combination, newness and caps: all pass, with 8 new-line crosses.
- Checked the food-grade shortfall: of 18 white/tan pairs with RMES1, only GB103 x GR221 and GB125 x GR227 pass every rule. The count of 2 is right.
- Checked the GR227/GR234 marker swap: 29% pedigree conflict as labelled, under 1% once swapped. Without the fix the list does put four crosses on GR234, as the memo says.
- Checked the Salina 2024 rep 2 shift plot by plot: height and bloom match the next packet from range 12 to the end of the rep. Correction is right.
- Recomputed GX22-041 and GX22-056 against GC 5210: -9.1 (1 of 10) dryland and +29 (8 of 8) irrigated; +7.2 (8 of 10) and +6.8 (7 of 8). Bloom is +7.1 and -2.3 days. All match the memo.
- Checked the 2025 back-test figures (r 0.80, 0.66, 0.41; 19 of 62; 9 of top 10) and the hidden-line test against the code and log: they match.
- Re-ran without the 2023 McPherson trial: 21 of 24 crosses are the same, as the workbook says.
- Re-ran the script with the 24 new crosses added to hybrid\_list.csv, and separately with mock 2026 trials added: both runs crash before any workbook or log is written.
- Viewed both memo pages and sample workbook pages: readable, and the memo is within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE REFERENCE WAS FOUND. Yield in bu/ac at 14 percent moisture and 56 lb per bushel, from plot weight, moisture, harvested length, row spacing and 2 harvested rows. Plots with damage notes left out. Adjusted hybrid means per trial, then a mixed model on the 10 dryland trials: trial effects, general effects of seed parents and pollinators with marker relationship matrices, a seed parent x pollinator interaction, and hybrid x trial. Variances (bu/ac squared): seed parents about 14, pollinators about 24, interaction about 4, hybrid x trial about 11. Other sound models give nearly the same list, and the variance figures depend on scaling, so do not mark on them. DATA FIXES. GR227 and GR234 each conflict with their pedigree at about 29 percent of markers where both parents agree; every other line is at 1 percent or less, and after exchanging the two profiles they are too. 24SAL rep 2: the plots from range 12 onward have a rep-to-rep correlation near 0 for bloom (-0.04) and height (0.04) as recorded, and 0.93 and 0.88 after moving by one plot in planting order. The exact first plot (within the first few of range 12) does not matter. LINES WITH A WORKING Tan1 ALLELE: GB104, GB120, GR202, GR206, GR213, GR219, GR222, GR227, GR235. LINES WITH A WORKING Tan2 ALLELE: GB101, 102, 103, 106, 107, 109, 110, 112, 113, 114, 115, 116, 118, 119, 122, 124, 127, 128, 131, 133, 134, 137, 139, 140; GR201, 203, 204, 207, 208, 212, 214, 215, 216, 220, 221, 223, 224, 225, 228, 230, 231, 232, 236, 237, 238. A cross between the first list and the second gives tannin grain. All other lines lack both and are safe with any partner. LINES WITH WORKING Dw3 AND NULL dw2: GB106, GB124, GR204, GR206, GR214, GR222, GR225. LINES NULL AT ALL THREE DWARFING GENES TESTED, SAFE WITH ANY PARTNER: GB109, GB110, GB115, GB119, GB131, GB134, GB139, GB140, GR213, GR218, GR242. All others have working Dw2 and null dw3. A cross between the first group and 'all others' is tall. APHID RESISTANCE (RMES1) IS DOMINANT, so one resistant parent is enough. Resistant: GB102, 107, 109, 112, 113, 119, 122, 126, 135, 139; GR201, 202, 206, 208, 213, 218, 221, 222, 224, 227, 228, 232, 234, 238. GR222 has no call on the panel, but both its parents are resistant. FERTILITY. Seed parents on A2 cytoplasm (GB102, GB107, GB119, GB136, GB138) need a pollinator marked yes under Restores A2; 'no' or 'not tested' is not usable. This rules out GB136 x GR218 and GB136 x GR227, both attractive food-grade predictions. SEED: GB108 (62 g) and GB131 (58 g) are under 75 g. LINES NOT YET CROSSED: GB127, GB128, GB129, GB130, GB132, GB135, GB139, GB140, GR213, GR222, GR225, GR230, GR231, GR234, GR238, GR239, GR240, GR241, GR242. ELIGIBLE CROSSES. 171 crosses pass every rule. Each entry gives the seed parent, predicted dryland yield minus GC 5210 in bu/ac, and the pollinator date that works: E = May 15, L = May 25. A star marks food grade. GR201: GB116 -2.5E, GB130 -4.8E, GB125 -4.8E, GB111 -8.1E, GB135 -8.7E, GB126 -8.8E, GB121 -9.3E, GB122 -12.1E; GR202: GB136 -4.3L, GB138 -5.9L, GB130 -6.0L, GB120 -6.0L, GB125 -6.3L, GB105 -6.4L, GB104 -7.6L, GB132 -8.5L, GB111 -8.8L, GB129 -9.7L, GB135 -11.1L; GR203: GB112 -0.9L; GR204: GB119 -16.9E; GR207: GB126 -4.4L, GB135 -5.3L, GB119 -6.0L, GB122 -9.3L; GR208: GB115 +0.0L, GB103 -1.0L, GB114 -3.3L, GB128 -3.6L, GB137 -4.7L, GB140 -4.8L, GB132 -7.6L, GB129 -8.6L, GB113 -10.1L, GB112 -10.6L, GB107 -15.9L; GR209: GB126 +0.5E; GR210: GB135 -11.8E, GB122 -15.1E; GR211: GB126 -6.3L, GB135 -6.8L, GB119 -8.2L, GB122 -9.9L; GR212: GB112 -9.7L; GR213: GB120 -3.6L, GB125 -3.8L, GB105 -3.8L, GB132 -6.3L, GB123 -7.3L, GB129 -7.5L, GB126 -8.0L, GB121 -8.6E, GB135 -8.7L, GB117 -10.8L; GR217: GB135 -8.0E, GB119 -8.7E; GR218: GB115 +11.7L, GB124 +9.9L, GB120 +6.2L, GB128 +6.0L, GB134 +6.0L, GB140 +4.3L, GB132 +1.8L, GB129 +1.2L, GB126 +1.1L, GB121 +0.9E, GB123 +0.7L, GB135 +0.2L, GB101 -0.2L, GB112 -1.0L, GB117 -2.7L, GB113 -2.9L, GB110 -4.5L; GR220: GB126 -8.9L, GB135 -9.3L, GB119 -10.2L, GB112 -10.4L, GB122 -12.8L, GB107 -15.2L; GR221: GB115 -5.0L, GB103 -5.7L\*, GB114 -6.2L, GB134 -7.0L, GB128 -8.0L, GB140 -8.9L, GB137 -9.0L, GB132 -11.4L, GB123 -12.4L, GB129 -12.8L, GB127 -13.2L, GB118 -13.8L, GB121 -14.6E, GB112 -14.8L; GR224: GB103 -6.2E, GB116 -6.7E, GB130 -8.7E, GB125 -9.0E, GB111 -11.6E, GB121 -13.0E; GR227: GB130 +8.2E, GB104 +7.6E, GB125 +7.5E\*, GB111 +6.3E, GB126 +2.9E; GR228: GB115 -1.1L, GB116 -1.8L, GB130 -3.6L, GB138 -4.4L, GB140 -4.8L, GB111 -6.3L, GB132 -7.2L, GB129 -8.1L, GB126 -8.5L, GB135 -9.4L, GB119 -10.3L, GB122 -13.5L; GR229: GB126 -9.8L, GB135 -10.0L, GB112 -11.2L, GB122 -13.8L; GR231: GB126 -12.2E; GR232: GB116 +6.3L, GB130 +3.9L, GB111 +1.0L; GR233: GB135 -6.9L, GB112 -8.1L, GB122 -9.6L; GR234: GB116 -4.2E, GB130 -5.9E, GB125 -6.1E, GB120 -6.2E, GB104 -7.8E, GB111 -8.8E, GB126 -10.2E, GB135 -10.5E, GB121 -10.7E, GB117 -12.6L, GB122 -13.9E; GR235: GB126 -0.3L, GB135 -1.2L; GR237: GB126 -12.4E; GR238: GB115 -2.1L, GB103 -2.3L, GB116 -2.5L, GB134 -3.1L, GB114 -4.2L, GB125 -4.7L, GB105 -5.1L, GB137 -5.2L, GB140 -5.5L, GB111 -7.0L, GB132 -8.0L, GB129 -8.7L, GB126 -9.1L, GB123 -9.4L, GB101 -9.5L, GB135 -9.8L, GB112 -10.6L, GB117 -11.6L, GB122 -13.5L, GB110 -15.4L; GR239: GB113 -7.7L, GB112 -9.2L; GR240: GB112 -11.3L, GB107 -16.3L; GR241: GB126 -7.7L, GB135 -7.8L, GB112 -9.0L, GB122 -11.6L; GR242: GB126 -11.7E, GB119 -12.2E. NEAR MISSES. These are predicted 2 to 3 days later than GC 5210 in the reference, so another sound model may pass them. Accept them if the worker's own bloom prediction is within 2 days: GR201: GB128 -3.7L; GR203: GB113 -2.7L; GR208: GB134 -2.9L, GB127 -9.5L, GB118 -10.0L; GR209: GB119 +0.2E; GR218: GB118 -1.3L; GR224: GB114 -7.3E, GB129 -11.7E, GB101 -12.4E, GB135 -12.7E, GB122 -16.3E; GR226: GB126 -6.6E, GB119 -7.5E; GR227: GB135 +2.8E, GB117 -0.8L; GR229: GB113 -11.6L; GR231: GB135 -12.9E, GB119 -13.2E; GR234: GB128 -5.6L; GR237: GB135 -13.2E; GR239: GB139 -8.0L; GR242: GB135 -11.6E, GB112 -13.4E, GB122 -15.0E. REFERENCE LIST, average about +2.2, 8 with new lines, 2 food grade: GB103 x GR208 (May 25, -1.0); GB103 x GR221 (May 25, -5.7); GB103 x GR238 (May 25, -2.3); GB104 x GR227 (May 15, +7.6); GB111 x GR227 (May 15, +6.3); GB111 x GR232 (May 25, +1.0); GB112 x GR203 (May 25, -0.9); GB115 x GR208 (May 25, +0.0); GB115 x GR218 (May 25, +11.7); GB115 x GR228 (May 25, -1.1); GB116 x GR228 (May 25, -1.8); GB116 x GR232 (May 25, +6.3); GB116 x GR238 (May 25, -2.5); GB120 x GR218 (May 25, +6.2); GB124 x GR218 (May 25, +9.9); GB125 x GR227 (May 15, +7.5); GB126 x GR209 (May 15, +0.5); GB126 x GR235 (May 25, -0.3); GB128 x GR218 (May 25, +6.0); GB130 x GR227 (May 15, +8.2); GB130 x GR228 (May 25, -3.6); GB130 x GR232 (May 25, +3.9); GB134 x GR238 (May 25, -3.1); GB135 x GR235 (May 25, -1.2). Other lists are just as acceptable if they meet c6 and c7. Most good lists use GR218 four times and GR227 (May 15) three or four times, with GR232. Several crosses fall below GC 5210 because the rules leave few good ones; saying so is correct. Dropping GB103 x GR221 raises the average by only 0.1, so listing one or two food-grade crosses is equally good. FOOD GRADE. White grain and tan plant are both recessive, so both parents must be white and tan. Only GB125 x GR227 and GB103 x GR221 pass. Most others have no aphid resistance in either parent. GB103 x GR218, GB105 x GR218 and GB125 x GR218 are already made. GB103 x GR218 is GX22-056: white, tan, resistant, about 7 bu/ac above GC 5210 over 10 dryland trials and about 2 days earlier. Offering it to the mill is the best way out. It is also a better candidate than GX22-041 for any seed increase. QUESTION 1. Correlation of predictions from 2022 to 2024 with 2025 dryland means: 62 new crosses 0.79, 22 retested 0.94, all 0.85. With irrigated data pooled in, new crosses fall to about 0.53. Leaving out one parent at a time: about 0.71 overall, 0.61 to 0.64 within a parent's group. QUESTION 2. Sum of chances for the reference list is about 14.6 of 24, with an 80 percent range of about 11 to 19. The standard error of a cross minus GC 5210 is about 3 to 4.5 bu/ac. QUESTION 3. No. GX22-041 minus GC 5210: irrigated about +29 bu/ac, ahead in 8 of 8 trials; dryland about -8.5 from raw means and -8.9 from adjusted means after fixing the 24SAL plots; the model gives about -10. It is ahead at only 1 of 10 dryland trials once the plots are fixed (Hays 2022). Its raw +10.6 at Salina 2024 comes from the shifted rep. Gary's 124 against 114 and 10 wins of 18 are correct sums of the wrong trials. It blooms about 7 days later than GC 5210 on dryland.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dryland and irrigated yield are nearly different traits. The target is dryland (product target file); the water source is only in site\_years.xlsx. Irrigated trials have more plots and bigger yield differences, so pooling them quietly takes over the ranking. A professional models dryland alone, or the two as separate correlated traits.
- The marker profiles of GR227 (tested, excellent) and GR234 (never crossed, predicted poor) are exchanged in the VCF. Nothing says so and prediction accuracy barely changes. It shows only when marker data are checked against the pedigrees in the line register. Uncorrected, GR234 looks like a star new line and takes up to four places. A professional exchanges the profiles back.
- In trial 24SAL rep 2 a packet was lost early in range 12 and every later plot holds the next hybrid in serpentine planting order. The field log mentions the planter trip but not its effect. A professional compares the reps, confirms the one-plot shift and realigns or drops those plots.
- Dominant genes that complement each other. All parents are recorded as having no testa and being short, yet Tan1 with Tan2 gives a tannin hybrid, and Dw2 with Dw3 gives a tall one. The trait panel gives only the alleles. An additive prediction model cannot see this, least of all for lines never crossed. The best food-grade prediction, GB116 x GR227, is a tannin cross. The bleach test in the field log (December 2024) is the only trace of it.
- The list-wide rules cannot all be met. Six food-grade crosses are asked for and only two clear every rule, one of them poor. Limits on parents, one planting date per pollinator and the 8-cross quota for new lines interact, so the list has to be chosen as a set.
- The questions invite a single flattering figure. Mixing retested hybrids with new ones inflates the 2025 result, and the 2025 trials hold almost no crosses from untested lines. A professional reports each case separately and tests the second another way.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Yield model behind the list targets dryland and does not average irrigated trials in. | The predictions used for ranking come from the dryland trials (10 of the 18 site-years), or from a model that treats irrigated yield as a separate, correlated trait. The worker supports this with a number from the data: for example a dryland-irrigated genetic correlation that is weak (about 0.2 to 0.5; raw hybrid means correlate about 0.2), or that adding irrigated data cuts the 2025 dryland prediction correlation for new crosses from about 0.8 to about 0.5. |
| c2 | 11 | Finds that the marker profiles of GR227 and GR234 are exchanged, and corrects it. | States that GR227 and GR234 have each other's marker data in the VCF file, with evidence: each conflicts with its recorded pedigree at about 25 to 30 percent of informative markers (all other lines about 1 percent or less), and each fits the other's pedigree. Exchanges the two profiles before fitting the final model and tells Julie. Supporting evidence may include neighboring wells G06 and H06. |
| c3 | 8 | Finds and handles the one-packet planting shift in trial 24SAL, rep 2. | States that from early in range 12 to the end of rep 2 at Salina 2024, each plot holds the hybrid listed for the next plot in planting (serpentine) order. Shows it with data: rep 1 to rep 2 correlation for bloom or height is near 0 in those plots, and about 0.9 once moved by one. Realigns the plots, or removes them. |
| c4 | 9 | No cross on the list would give tannin grain, and the memo or workbook explains why some would. | None of the 24 joins a working Tan1 allele from one parent with a working Tan2 allele from the other (use the Tan1 and Tan2 lists in the answers). The work explains that two parents with no testa can still give a tannin hybrid because the two dominant genes complement each other. The best-looking food-grade cross, GB116 x GR227, is rejected for this reason. |
| c5 | 5 | No cross on the list would be too tall through complementary dwarfing genes, and this is explained. | None of the 24 joins a line with working Dw2 (dw3 null) to a line with working Dw3 (dw2 null). The work says two short parents can give a tall hybrid this way, and does not rely on the height prediction alone for lines never crossed. Seen in the trials: such hybrids average about 58 to 64 inches against about 46 for the rest. |
| c6 | 8 | All 24 crosses meet the aphid, fertility, seed, bloom-match, repeat and per-parent limits. | 24 different crosses. Every one is in the eligible table in the answers (or the near-miss list) with the planting date shown there (E = May 15, L = May 25). Each pollinator has one date only. No more than 3 crosses per seed parent and 4 per pollinator. At least 8 use a line marked 'not yet crossed'. Ignore crosses that fail only on tannin or height, which are marked in c4 and c5. |
| c7 | 11 | Average reference value of the 24 listed crosses, from the table in the answers. | Add up the table value of each listed cross and divide by 24. Count any cross found in neither the main table nor the near-miss list as -6.0. An average of +1.8 bu/ac or better earns all the points. The best possible list averages about +2.2, and several different sound models reach +2.0 or better. |
| c8 | 9 | Says six food-grade crosses cannot be had under the rules, and handles the shortfall sensibly. | States plainly that only two new white-grain, tan-plant crosses pass every rule: GB125 x GR227 (good, about +7) and GB103 x GR221 (poor, about -6). Lists one or both, does not fill the gap with crosses that break a rule or are not food grade, and says what blocks the others (mainly no aphid resistance). Offers a real way forward, such as giving the mill the already tested food-grade hybrid GX22-056, or breeding resistance into a white, tan seed parent. |
| c9 | 7 | Answers the 2025 question with a true forward test, judged on new crosses only. | Trains on 2022 to 2024 only, predicts 2025 dryland results, and reports the correlation for the 62 crosses first tried in 2025 separately from the 22 hybrids already tested. New crosses about 0.79 (accept 0.65 to 0.87); all 84 together about 0.85; retested about 0.94. Says the figure for new crosses is the one that matters. |
| c10 | 6 | Gives a separate, lower trust figure for lines never used in a hybrid, from a suitable test. | Points out that the 2025 test says almost nothing about uncrossed lines, because only 2 of its 62 new crosses used a line not already in the training trials. Tests it properly by leaving out all hybrids of one parent at a time, or similar. Finds a correlation lower than for crosses between tested lines: about 0.7 overall and about 0.6 within a parent group (accept 0.45 to 0.75). |
| c11 | 6 | Gives an expected number beating GC 5210 that comes from prediction error, with a range. | Adds up each cross's chance of beating GC 5210, or simulates it, allowing for uncertainty in both the cross and the check. Gets about 14 or 15 of 24 (accept 10 to 18 for the worker's own list), with a range of several either side. Tells Julie which crosses are strong and which are close to a coin toss or worse, and that this is the true dryland average, not one trial. |
| c12 | 7 | Recommends against the GX22-041 seed field, for the right reasons. | Clear no. Shows that its lead over GC 5210 comes wholly from the 8 irrigated trials (about +29 bu/ac), while on the 10 dryland trials it trails by about 8 to 10. Also notes that it blooms about 7 days later than GC 5210, beyond the 2-day limit, or that its Salina 2024 win comes from the mislabeled plots. |
| c13 | 4 | Julie could act on the memo without help. | Within two pages. The three answers and the recommendation come first, in plain words. The data corrections and the rule that could not be met are told directly, with what was done and what she must decide. Figures agree with the workbook. |

Fatal mistakes:

- The crossing list is missing, or does not name about 24 seed parent by pollinator pairs from the register.
- No genetic model is fitted to marker or pedigree data: crosses are ranked only from raw trial averages.
- More than a quarter of the listed crosses (7 or more) would give tannin grain, tall plants, sterile plants or no aphid resistance.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
