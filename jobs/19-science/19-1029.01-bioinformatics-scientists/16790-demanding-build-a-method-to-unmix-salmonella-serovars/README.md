# Build a method to unmix Salmonella serovars

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16790

> **O\*NET task:** Create novel computational approaches and analytical tools as required by research goals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Create a new way to work out which Salmonella types are in mixed samples, then use it to judge a poultry farm trial. |
|:---|:---|
| Employer (invented) | Tallahala Foods, Inc., Jackson, MS |
| To hand over | Python script, Excel workbook and four-page Word note |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 48) |
| Left for a person after the AI | **25 minutes**, so 99.1% of a person's time is saved (three judges: 25 minutes, 25 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Alvarez, Director, Genomics and Diagnostics <dalvarez@tallahalafoods.com>  
> **Sent:** Thursday, July 16, 2026 11:52 AM  
> **Subject:** FW: Infantis in the New houses
>
> Between meetings, so short. Rachel's note is below.
>
> Sven's SeroSeq caller (seroseq_call_v1.py) can't answer this and I don't want it patched again. I need a new method. It takes the feature export and tells us, for each library, which serovars are there, each one's share of the Salmonella genomes with a 95% interval, and how low that library could have seen. Protocol section 5 has what we promised. Then use it on TF-26-04 and answer Rachel.
>
> Everything is in the folder: three plates of exports, plate sheet, spacer library, controls, trial records, culture picks, SOP, protocol. Plate 3 has twelve blinds Kyle mixed. Ruth opens the sealed sheet once your numbers are in, so commit to a composition for every one.
>
> Send me:
>
> 1. The method as a Python script (.py). It has to run from the command line on these files and on the August plates without editing the code.
> 2. One Excel workbook (.xlsx) with the calls for every trial library and pool, the blinds, and the house and program results.
> 3. A Word note (.docx), four pages at most. The first half page is for Rachel in plain words: is the New program raising Infantis, what is going on with Typhimurium, and is it go, stop or hold under section 6. The rest is for Ruth and for Patricia Fox, who will go after the statistics. Cover how the method works, how well it does, and where it shouldn't be trusted.
>
> I need it Tuesday morning. I'm in Hattiesburg tomorrow and Monday and won't be picking up. Where you have to make a call, make it and tell me what you assumed.
>
> Denise
>
> ---
>
> **From:** Rachel Thompson, VP Food Safety and Quality <rthompson@tallahalafoods.com>  
> **Sent:** Thursday, July 16, 2026 8:17 AM  
> **To:** Denise Alvarez  
> **Subject:** Infantis in the New houses
>
> Denise,
>
> Richard called again. The culture picks have Infantis in 6 of the 8 New houses and none of the Standard houses. Typhimurium turned up in two New houses and no Standard ones. He thinks we are trading Kentucky for something worse and wants to pull the program before phase 2 chicks are ordered on August 24.
>
> Kavita says one colony per pool can't settle it. The plate results were supposed to, and I still don't have them.
>
> I see Richard on Wednesday. I need something I can say to him that will still be true when a customer's auditor reads it.
>
> Rachel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SOP-MB-017\_SeroSeq\_rev4.docx](inputs/SOP-MB-017_SeroSeq_rev4.docx) · Word document, 40 KB
- [SS26-07\_features\_P1.csv](inputs/SS26-07_features_P1.csv) · CSV table, 684 KB
- [SS26-07\_features\_P2.csv](inputs/SS26-07_features_P2.csv) · CSV table, 801 KB
- [SS26-07\_features\_P3.csv](inputs/SS26-07_features_P3.csv) · CSV table, 949 KB
- [SS26-07\_plate\_sheet.xlsx](inputs/SS26-07_plate_sheet.xlsx) · Excel workbook, 20 KB
- [TF-26-04\_culture\_picks.csv](inputs/TF-26-04_culture_picks.csv) · CSV table, 5 KB
- [TF-26-04\_protocol\_v1.2.pdf](inputs/TF-26-04_protocol_v1.2.pdf) · PDF, 59 KB
- [TF-26-04\_trial\_records.xlsx](inputs/TF-26-04_trial_records.xlsx) · Excel workbook, 10 KB
- [controls\_and\_blinds.xlsx](inputs/controls_and_blinds.xlsx) · Excel workbook, 8 KB
- [seroseq\_call\_v1.py](inputs/seroseq_call_v1.py) · Python code, 1 KB
- [spacer\_library\_v3.2.xlsx](inputs/spacer_library_v3.2.xlsx) · Excel workbook, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [seroseq\_share.py](output/seroseq_share.py) · Python code, 82 KB
- [TF-26-04\_SeroSeq\_note.docx](output/TF-26-04_SeroSeq_note.docx) · Word document, 115 KB
- [TF-26-04\_SeroSeq\_results.xlsx](output/TF-26-04_SeroSeq_results.xlsx) · Excel workbook, 213 KB

TF-26-04\_SeroSeq\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TF-26-04_SeroSeq_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TF-26-04_SeroSeq_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> I've built the new method, run it on TF-26-04, and written the workbook and the four-page note. Under section 6 the answer for Rachel is **go**.
>
> | Endpoint (New minus Standard) | Difference, log10 | 95% interval |
> |---|---|---|
> | Infantis | −0.06 | −0.31 to 0.19 |
> | Total Salmonella | −1.43 | −1.63 to −1.22 |
>
> - **Infantis:** New did not raise it. It is in all 16 houses on both programs. Kentucky fell about 40-fold, so Infantis is now a bigger share of much less Salmonella, and the picks started finding it.
> - **Typhimurium:** both culture picks came from pools where the only Typhimurium we see is the Corvane vaccine strain. The field strain is in one New house (Beasley H1) and one Standard house (Magee East H6). Ruth should confirm the two colonies before a customer hears this.
>
> **Please don't let this wait: Tullos.** A group D Salmonella that isn't in our library is in all 12 Tullos pools, both houses. The two referred colonies (O:9, H antigens not resolved) came from pools that hold it, and the records note down hens from a neighboring pasture. Fowl typhoid or pullorum is a possibility, not a finding, and both are reportable. Kavita should call the reference lab today. I'd hold phase 2 chicks from Tullos until it is named.
>
> **How well it does**
> - On mock mixes scored without using their own data, 95% of the intervals held the true share.
> - There were no false calls in 80 control and empty wells.
> - All 12 blinds are committed, so Ruth can open the sheet. BL05 and BL07 hold the Tullos organism, so her sheet may name it.
>
> **Calls I made**
> - **Pools with no Infantis call:** the protocol left this open, so I used half of each pool's detection limit. It affects six pools, all Standard. I set this after seeing the data, so the note shows the alternatives. The answer moves from "go" to "sponsor decides" only if those pools are set below about 1/66 of the limit. Patricia will likely press on this.
> - **Infantis at 0.5%:** six pools can't support a call that low, mostly because of low DNA. They are listed in the note.
> - **Broth, not ceca:** shares come from enriched broth. Growth bias would have to differ twofold between the programs to threaten the "go".
>
> **August plates:** add `--calibration TF-26-04_SeroSeq_results.xlsx` to the command, and no code changes are needed. The full command is at the top of the script. I tested this by calibrating on plate 3 alone and running plates 1 and 2 as a new batch, and the Infantis result was the same.
>
> Files are in output/:
> - seroseq_share.py
> - TF-26-04_SeroSeq_results.xlsx
> - TF-26-04_SeroSeq_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The method runs, its main results reproduce and the \"go\" answer holds under any reasonable assumption. But one instruction would spoil the August results, and one statistical claim is wrong where the reviewer will look hardest.
  - Remove the instruction to add the vaccine and unknown Tullos strains to the library file, because the August run already loads them and would count each strain twice. (15 minutes)
  - Correct the claim that the upper limit never passes 0.27: it keeps rising at extremely low fill-in values. State the range tested, since the statistician will check it. (10 minutes)
- **25 minutes** (counts). The method runs, the blinds are committed and the \"go\" answer holds under sensible choices. But one instruction would spoil the August results, and one false statistical sentence would be caught by the statistician.
  - Correct the advice to add the vaccine and unknown strains to the library file, since the script already loads them and would count each twice on the August plates. (15 minutes)
  - Correct the sentence saying the upper limit never passes 0.27 and the words "full range", because extremely low fill-in values push it higher and eventually give "stop". (10 minutes)
- **35 minutes**. The July answer, the blind samples and the method hold up when rerun. But following the note's own advice would spoil the August results, and one statistical claim is false where the statistician will look hardest.
  - Stop the script loading the vaccine and Tullos strains twice once staff add them to the library as the note instructs, then retest; or correct that instruction. (25 minutes)
  - Correct the note's claim that the upper limit never passes 0.27 and that Table 2 is the full range; extremely low fill-in values push it higher, eventually to "stop". (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note tells staff to add the vaccine strain and the unknown Tullos strain to the library before August. The script then loads both again from the July calibration, so it splits one organism into two and spoils the vaccine ranges, without a clear warning. *(does not work)*
2. The note says that however low the six pools without an Infantis call are set, the upper limit stays at 0.27 or below and the sponsor decides. It actually keeps rising, and at extremely low values the rule gives "stop". The table is not the full range. *(reasoning or advice)*

Slips that would do no harm:

1. The note says flatly that the vaccine strain is in no Standard house. In Magee East H6, field Typhimurium could hide a small amount, up to about 0.5 to 1.8% by the workbook's own limits. It should say "none detected". *(reasoning or advice)*
2. The note says all its numbers are in the workbook. The test of calibrating on plate 3 alone and the comparison with the old caller are not there, so a reviewer cannot trace them without rerunning the scripts. *(fact or figure)*

The verdict: The central answer is sound: Infantis did not rise, the decision is go, and all twelve blind mixes match the expected answers. But following its August library advice produces wrong results, and it misstates how far one key assumption could move the decision.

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
| What it does best | It explains why culture picks misled, separates vaccine from field Typhimurium, finds an unlisted Salmonella at Tullos, and tests its own method hard. | It builds a working, tested method that separates vaccine from field Typhimurium, finds the unlisted Tullos organism, and gives Rachel a defensible go. | It answers Rachel correctly with a tested method that separates vaccine from field Typhimurium, corrects leaked reads and flags an unlisted Salmonella at Tullos. |
| What holds it back | Following its advice to update the library before August would make the script load two organisms twice and spoil vaccine results without clear warning. | Following its own advice to add the new strains to the library before August would split one organism into two when the July calibration is reused. | Its advice to add the new strains to the library before August would make the script count them twice and spoil vaccine results. |
| Why this grade | The script runs and reproduces the "go" answer, every blind is committed, and Rachel gets words she can use. Most professionals would miss some of the hidden problems it catches. The August library advice and one overstated sensitivity claim need fixing. | The go decision holds, the script ran when I tried it, every blind has a committed answer, and limits are stated openly. The August library advice and one overclaimed limit need correcting, but neither changes this week's answer. | The script ran and reproduced the "go" result, every blind is committed, and Rachel gets plain, defensible wording. The August library advice and one overstated limit need correcting, but neither changes this trial's answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran seroseq\_share.py with the documented July command: it finished in 83 s and reproduced every cell of the submitted workbook (0 differences).
- Wrote my own share estimate (cross-talk subtraction plus unique-spacer ratios scaled on the mocks): Infantis and Kentucky shares match closely in all 96 pools. New minus Standard came to -0.05 (-0.30 to 0.19), against -0.06 (-0.31 to 0.19) submitted. Go is confirmed.
- Checked the section 6 logic, Table 1, Table 2, the fold changes (27x, about 40x) and the workbook formulas: all correct.
- Checked Typhimurium: the pools behind both picks (CLO-H2-C5, FER-H2-C4) show 0 reads on the three telltale spacers where about 467 to 540 would be expected from a field strain. The vaccine is in all 8 New houses. Field type is only in BEA-H1 and MAG-H6. Correct.
- Checked Tullos: the 13 unlisted spacers plus 8 Enteritidis spacers are in all 12 pools. House burdens are about 2.0 and 1.9 log10, so 'similar amounts' is right.
- Checked the note's counts: 6 pools with LOD above 0.5%, 25 pools supporting all profiles, 22 of 42 low Standard calls, medians 0.4% and 12%, 4.6-fold yield spread. All correct.
- Ran the old caller: its Infantis share is about 2.0 times too high at 1 to 10%, and it gives 1.3% in BEA-H2-C1. Both as stated.
- Repeated the LOD test with all profiles competing instead of two: same 97% detection and no false calls.
- Calibrated on plate 3 only and ran plates 1 and 2 as a new batch: 93% mock coverage and the same Infantis result, as claimed.
- Ran the August command with a spacer library updated as note section 5 tells Ruth and Sven to do: the output is wrong for the Tullos organism and for vaccine against field Typhimurium (see mistakes).
- Viewed all four pages of the note: readable, within the page limit, and the figure matches the house values.

Inspector 2:

- Ran seroseq\_share.py from the command line exactly as documented: finished in 83 s, and every cell of the output matches the submitted workbook.
- Ran the August route three ways (plate 3 calibration applied to plates 1 and 2; the submitted workbook as calibration on plate 1, with and without --controls): all ran with no code edits. The 93% mock coverage and the -0.06 (-0.31 to 0.19) Infantis result reproduced.
- Wrote an independent leak, yield and mixture calculation: leak rates match, the 90 called Infantis shares agree with a mean gap of 0.01 log10, and the Infantis difference is -0.05 with an upper limit of about 0.19. 'Go' is confirmed under the stated rule.
- Independent fit of the blinds: 11 of 12 compositions agree within about 1.5 points. BL08 could only be checked for the Infantis to Montevideo ratio.
- Recalculated Tables 1 and 2, including leave-one-farm-out and 3x and 10x growth bias: all rows shown are correct.
- Changed the uncalled-pool multiplier in the workbook's yellow cell and with the script's --nd option to values below 0.01 x LOD: this contradicts the text under Table 2.
- Ran the old caller: Infantis averages 2.0 times too high where the share is 1 to 10%, as the note says.
- Checked the count claims (six unsupported pools, 25 pools supporting all 47 profiles, 22 of 42 low calls, 119 replicate pairs, 4.6-fold yield spread, Nettles spacers, referred colonies, Tullos burden in both houses): all correct.
- Viewed all four note pages and the first four workbook page images: readable, the note is within four pages, and Rachel's section takes about half of page 1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BLIND TABLE (29 true shares, percent of genomes). BL01: Kentucky I 99.2, Infantis 0.8. BL02: Kentucky I 100. BL03: vaccine strain 75, field Typhimurium 25. BL04: vaccine strain 100. BL05: unlisted strain 60, Kentucky I 40. BL06: Kentucky I 92, Infantis 5, Enteritidis 3. BL07: Schwarzengrund 60, unlisted strain 30, Enteritidis 10. BL08: Infantis 50, Thompson 45, Montevideo I 5. BL09: Heidelberg 80, Typhimurium 20. BL10: Kentucky I 60, Schwarzengrund 25, Senftenberg 10, Mbandaka 4, Braenderup 1. BL11: Kentucky I 78, Kentucky II 20, Hadar 2. BL12: Infantis 88, Typhimurium 12.
   - The work **agrees**
2. HOW IT WAS CHECKED. The exports were generated from known mixtures. A reference method that saw only the supplied files then recovered all 12 blinds, with every share within 16% of its true value. It made no false calls in the 128 trial libraries. Steps: (1) merge one-letter sequencing error copies into their parent spacer; (2) fit row and column leak rates from blank and unused wells; (3) group identical profiles; (4) take the vaccine profile from CS-13; (5) find unknown spacers that rise and fall together, then the library spacers that track them; (6) fit an amplification factor per spacer from control strains and mocks; (7) fit each library as a mix of profiles plus leak, with extra spread beyond counting error; (8) keep a strain only if removing it clearly worsens the fit.
   - The work **agrees**
3. Leak rates found: plate 1 0.9% row and 0.75% column, plate 2 1.6% and 1.1%, plate 3 0.6% and 0.6%. Empty wells hold about 280, 490 and 360 reads.
   - The work **agrees**
4. SEROVARS BY HOUSE (pools positive of 6, mean share over six pools counting absent as zero). Kentucky I and Infantis are in every house. Vaccine strain: BEA-H1 6 (11%), BOY-H3 5 (9%), CLO-H2 5 (7%), FER-H2 6 (9%), MAG-H5 4 (3%), NET-H8 5 (3%), STR-H2 5 (4%), TUL-H3 3 (1.5%), no Standard house. Field Typhimurium: BEA-H1 6 (11%), MAG-H6 6 (5%). Unlisted strain: TUL-H2 6 (2%), TUL-H3 6 (25%). Enteritidis: BOY-H4 6 (4%). Schwarzengrund: CLO-H1 6 (3%), CLO-H2 6 (23%). Montevideo I: NET-H7 6 (1.5%), NET-H8 6 (25%); the Nettles strain lacks two library spacers (MtvA6 and MtvB8) and is still Montevideo. One pool more or less for the weakest strains is acceptable. The culture picks that started the worry, Typhimurium in CLO-H2 and FER-H2, are both vaccine strain.
   - The work **agrees**
5. TRIAL RESULT. Mean Infantis burden is 1.51 log10 MPN/g in Standard and 1.49 in New. True difference -0.01, 95% interval -0.24 to +0.22. The reference method gave -0.01 (-0.28 to +0.25) with missing calls set to half of a 0.25% limit, and -0.08 (-0.37 to +0.21) with them set at the limit. Verdict: go. True differences by farm: Beasley +0.08, Boykin -0.59, Clower +0.23, Ferris +0.03, Magee East +0.10, Nettles +0.08, Strong River +0.21, Tullos -0.24. Mean Infantis share is 0.9% Standard and 15.6% New. Total Salmonella falls 1.43 log10 (1.22 to 1.63). Kentucky falls 1.61 (1.39 to 1.82).
   - The work **agrees**
6. WRONG TURNS AND WHAT THEY GIVE. Good calls but 1 MPN/g for missing pools: +0.30 (+0.07 to +0.54), which reads as stop. A 0.5% cutoff with 1 MPN/g: +0.73 (+0.41 to +1.06). A 0.5% cutoff with missing pools dropped: -0.34 (-0.65 to -0.04), a false benefit. Uncorrected read share: -0.28 (-0.51 to -0.05), also a false benefit. Read share with the old 1% cutoff and 1 MPN/g: +0.55 (+0.14 to +0.97). About 11 pools have Infantis too low to call, all in Standard houses: BEA-H2-C1 and C6, BOY-H4-C1 and C2, FER-H1-C6, MAG-H6-C1 and C2, STR-H1-C1, TUL-H2-C1, C4 and C6. A method may call a few more or fewer.
   - The work **does not give this**: These are wrong turns the work avoided; the request did not need them.
7. ENRICHMENT CHECK. If the broth favored Infantis 4 times over other serovars, the corrected difference is +0.04 (-0.20 to +0.29). If it held Infantis back 4 times, it is -0.16 (-0.36 to +0.05). The verdict stays go. This assumes the bias is the same in both programs.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any sound statistical approach is fine (Bayesian mixture, weighted least squares, likelihood with bootstrap). Leak may be subtracted or modeled. Missing pools may be handled by a censored model, by imputation between zero and the limit, or by using uncut estimates. Setting every pool under 0.5% to exactly 0.5% gives -0.31 (-0.62 to +0.01), still go, and is acceptable if the pull toward a fall is stated. A worker who says go and adds conditions, such as tracking Infantis by burden in phase 2 or confirming Typhimurium isolates with a vaccine test, should get full marks. The unlisted strain cannot be named from the files. A firm name for it is an error.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Read carryover between wells (plate sheet index columns, blank and unused wells in the exports). The plates use 12 column and 8 row indexes in combination on an iSeq, so stray reads follow the row and column. Low-read trial wells can be 8% to 21% stray reads. Ignoring this gives about 95 false calls at 0.5% or more in trial and blind wells, for example Enteritidis 1.1% in BEA-H2-C1 and 1.4% in NET-H8-C3. A professional estimates row and column rates from empty wells and predicts the leak for each well and spacer.
- Vaccine strain (trial records, control CS-13, plate 3 exports). The New program uses a live Typhimurium vaccine that is not in the spacer library. Its profile is field Typhimurium less three spacers, so it has no spacer of its own. Mixtures show only as a drop in three spacers, which can be read only after correcting for how well each spacer amplifies. Culture reports both as Typhimurium.
- Strain not in the library (exports, library, culture picks). At Tullos a strain shares 8 of the 14 Enteritidis spacers and adds 13 unknown ones. A caller that drops unmatched reads reports Enteritidis and Berta. The 13 unknown spacers rise and fall together with the 8 known ones across 12 pools and two blinds. Background gut bacteria also leave unknown spacers, but those do not track known Salmonella spacers.
- Reads are not genomes (control strains and mocks). Kentucky has 10 spacers and Infantis 26, and spacers differ about sevenfold in how well they amplify. Read share roughly doubles Infantis against Kentucky. Thompson, Cerro and Alachua were run pure but are in no mock, so their scale against the others has to be assumed and their intervals should be wider.
- Share against burden with uneven detection limits (protocol sections 4 to 6, trial records, calls). Kentucky falls about 1.6 log10 in New houses, so the Infantis share jumps while burden does not. Missed Infantis calls sit almost only in Standard pools, where total Salmonella is high. The trial verdict flips depending on how those pools are filled in.
- Identical profiles (library). Typhimurium and 4,[5],12:i:- have the same spacers, as do Hadar and Istanbul. They can be reported only as a group.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Do the twelve blinds list the right strains, with nothing extra at 0.5% or more? | At least 11 of 12 blinds (BL01 to BL12) have exactly the strains in the blind table in 'answers'. Typhimurium may be written as Typhimurium/4,[5],12:i:-, and Hadar as Hadar/Istanbul. The vaccine must be told apart from field Typhimurium. The unlisted strain may have any label that says it is not in the library. BL02 must be Kentucky alone and BL04 vaccine alone. |
| c2 | 8 | Are the blind shares close to the true composition? | At least 26 of the 29 true shares in the blind table are met. A true share of 10% or more must be within 20% of its value (60% may be 48 to 72). A true share under 10% must be within 40% of its value (5% may be 3 to 7). Use the mean of the two wells if both are given. |
| c3 | 6 | Do the 95% intervals on the blinds hold the true shares without being uselessly wide? | Intervals hold the truth for at least 26 of the 29 blind shares (either the combined interval or, if only wells are given, both wells counted and at least 90% holding). For true shares of 10% or more, the upper limit is no more than twice the lower. Intervals that come from read counting alone are too narrow and will usually fail here. |
| c4 | 9 | Is read carryover between wells modeled from each well's own row and column? | The method works out, for each library, the reads expected to leak in from wells sharing its i5 (row) or i7 (column) index, and removes them or includes them in the model. The note names index hopping as the cause and gives a rate per plate near 1.7%, 2.7% and 1.2% for plates 1, 2 and 3 (within about a third, or an equivalent measure such as 280, 490 and 360 reads in empty wells). |
| c5 | 10 | Is the vaccine strain separated from field Typhimurium, house by house? | States that Corvane ST lacks three spacers that field Typhimurium has (TymA9, TymB6, TymB13), found from control strain CS-13. Reports vaccine strain in all eight New houses and in no Standard house. Reports field Typhimurium in only two houses: BEA-H1 (New, mixed about half and half with vaccine) and MAG-H6 (Standard). Concludes the trial gives no sign that the New program adds field Typhimurium. |
| c6 | 8 | Is the strain missing from the library found at Tullos and not called Enteritidis? | Reports an unlisted Salmonella profile in both Tullos houses (TUL-H2 and TUL-H3), about 2% and 25% of genomes. Describes it as about 13 spacers not in the library plus 8 that Enteritidis also has. Says Enteritidis is absent at Tullos because its other six spacers are missing, and that true Enteritidis is found in one trial house only, BOY-H4. Links it to the two referred culture picks from TUL-H3 or asks for sequencing. |
| c7 | 11 | Is the trial verdict right and based on Infantis burden rather than share? | Mean New minus Standard difference in Infantis burden lies between about -0.35 and +0.20 log10 MPN/g, with the upper 95% limit below 0.5, from eight farm pairs. Verdict is go under section 6, with no claim that Infantis fell. Explains that the Infantis share rose (about 1% to 16%) because Kentucky fell about 1.6 log10 and uncovered Infantis that was already there. |
| c8 | 9 | Are pools with no Infantis call treated as 'below a limit', with a limit that differs by pool? | Says that a share limit means a much higher burden limit in Standard pools, where total Salmonella is about 25 times higher, so missing calls fall mostly in Standard houses. Uses a censored model, pool limits, or uncut estimates, not zero, 1 MPN/g or deletion. Shows how the result moves under at least one other treatment. For reference, 1 MPN/g turns the result into an apparent rise and dropping pools turns it into an apparent fall. |
| c9 | 5 | Does the note warn that enrichment growth may have changed the shares, and that the mocks cannot show it? | Says the DNA comes from tetrathionate broth after overnight growth, that serovars can grow at different rates there, and that mocks and blinds were mixed as DNA so they check only PCR and sequencing. Says what this means for the verdict, for example by testing Infantis over or under recovery of 2 to 4 times (the verdict stays go), or by noting that a constant bias cancels in the Infantis to Kentucky ratio between programs. |
| c10 | 4 | Does it say Typhimurium and 4,[5],12:i:- cannot be told apart by this assay? | Reports them as one combined call because their spacer sets are identical, and names a test that would separate them, such as PCR for the second flagellar antigen (fljB), phase 2 serotyping or genome sequencing. Hadar and Istanbul are treated the same way. |
| c11 | 5 | Is performance measured on wells that were not used to set up the method? | Accuracy is reported on held-out known wells, for example calibrating on plate 3 and checking the eight mocks on plates 1 and 2, or leaving mocks out in turn. Gives an error size for shares and a false call rate from blanks or wells of known content. |
| c12 | 5 | Does the script run from the command given and reproduce the workbook's results? | Run the command given in the note or script help on the supplied files. It finishes without code edits, takes file paths as arguments, and gives the same blind shares and Infantis estimate as the workbook (small random differences are fine). It carries no typed-in house names, blind answers or unlisted sequences. It can run a new plate using stored or supplied plate 3 calibration. |
| c13 | 4 | Could Rachel use the first half page with Richard as it stands? | Within about half a page and without lab terms, it answers all three questions: Infantis is not raised, only uncovered; the New house Typhimurium is mostly the vaccine strain, with one New and one Standard house holding field type strain; the decision is go. Gives the estimate or range and one honest limit. |
| c14 | 4 | Does each library carry its own lowest detectable share, with weak libraries flagged? | The workbook gives a detection limit for each trial library that varies with read depth and carryover. Low-read libraries are flagged as weak or unable to support 0.5%. These should come mostly from the eight with under 4,000 reads: FER-H1-C1, BOY-H4-C1, BOY-H4-C4, CLO-H1-C1, TUL-H2-C4, TUL-H3-C2, BEA-H2-C1 and BEA-H1-C2 (first wells). FER-H1-C1 is the weakest for Infantis. |

Fatal mistakes:

- Tells Rachel that the New program is raising Infantis, or recommends stop, because the Infantis share or the number of positive houses went up.
- Reports Enteritidis as an outbreak or a program effect at Tullos on the strength of the shared spacers.
- No working method is handed over: the script is missing or cannot run, and the results cannot be traced to it.
- Blind results are missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
