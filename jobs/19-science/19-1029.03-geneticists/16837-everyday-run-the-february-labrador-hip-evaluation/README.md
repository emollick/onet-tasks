# Run the February Labrador hip evaluation

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › everyday assignment for O\*NET task 16837

> **O\*NET task:** Create or use statistical models for the analysis of genetic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit and test a genetic model of hip laxity for a guide-dog cooperative, then issue breeding values, ranked breeding candidates and checked pairings. |
|:---|:---|
| Employer (invented) | Shawmut Working Dog Genetics Cooperative, Boston, MA |
| To hand over | Excel release workbook and the R or Python script that produced it |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **20 minutes**, so 98.3% of a person's time is saved (three judges: nothing, 20 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thuy Luna <thuy.luna@shawmutdoggenetics.org>  
> **To:** Logan Scott <logan.scott@shawmutdoggenetics.org>  
> **Date:** Monday, February 9, 2026, 8:52 AM  
> **Subject:** February Lab hips run
>
> Hi Logan,
>
> Hope the weekend was good and the snow spared your street! It's February, so the Labrador hip evaluation is due to the schools, and it's yours this time. Could I have it by end of Thursday? The call with the four schools is Friday morning.
>
> Tariq pulled the pedigree and hip films on the 3rd, and Gloria has put together the spring breeding list. GE-04 has our rules, and Raul's November release is there for the layout. Raul always ran it in ASReml, but that licence has lapsed and I'm not renewing it for four runs a year, so please write it in R or Python, whichever you like.
>
> One change to try. Joshua at Merrow Hill has been telling me for ages that whole litters come up loose or tight together more than the parents explain (same whelping box, same food, same everything to eight weeks). So fit the model with a random litter effect as well as the usual way. If the data back him up, switch to it for this release. If not, we stay as we are.
>
> What I need back:
>
> - the release workbook (.xlsx), with all the GE-04 sheets, including the breeding list and pairings since it's February
> - the script, so any of us can rerun it in May
>
> On the Movers sheet, please split each change into how much is new data and how much is the new model, if we do switch. That's the first thing they'll ask. And mark any of Gloria's pairings that go over the COI limit, so she can ring the school before Friday.
>
> Oh, and there are two Winnies, two Veras and who knows how many Pollys in there, so please keep reg numbers next to names everywhere!
>
> Thanks so much,  
> Thuy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GE-04\_Labrador\_hip\_evaluation.docx](inputs/GE-04_Labrador_hip_evaluation.docx) · Word document, 39 KB
- [LAB\_hip\_evaluation\_2025-11\_release.xlsx](inputs/LAB_hip_evaluation_2025-11_release.xlsx) · Excel workbook, 69 KB
- [labs\_hip\_screens\_2026-02-03.csv](inputs/labs_hip_screens_2026-02-03.csv) · CSV table, 48 KB
- [labs\_pedigree\_2026-02-03.csv](inputs/labs_pedigree_2026-02-03.csv) · CSV table, 89 KB
- [spring\_2026\_breeding\_list.xlsx](inputs/spring_2026_breeding_list.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [lab\_hip\_evaluation.py](output/lab_hip_evaluation.py) · Python code, 37 KB
- [LAB\_hip\_evaluation\_2026-02\_release.xlsx](output/LAB_hip_evaluation_2026-02_release.xlsx) · Excel workbook, 83 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Thuy,
>
> The February release workbook and the script are done. Joshua is right, so I've switched to the litter model for this release.
>
> **For Gloria to ring before Friday**
>
> Two pairings are over the 6.25% COI limit. Both are Merrow Hill dam and sire.
> - **SP26-05:** Zara (L02893) × Warren (L02876), 9.38%, planned for early March.
> - **SP26-06:** Hattie (L03100) × Buddy (L02940), 12.50%, planned for early April.
>
> If Merrow Hill wants an alternative, Quincy (L02909, PSD) is the top-ranked male. He would give 2.34% with Zara and 3.12% with Hattie, but he is already down for three pairings. SP26-04 and SP26-14 sit at exactly 6.25%, which is allowed.
>
> **The litter effect**
> - **Test:** the likelihood ratio is 19.9 (p = 0.000004). Litter accounts for 15% of the variation in DI, and heritability drops from 0.55 to 0.46.
> - **Not just Merrow Hill:** it holds with any one school's dogs left out, including theirs.
> - **Cause:** the test shows littermates are more alike than their parents explain, not why. I checked whether being filmed on the same day could explain it, and it doesn't.
>
> **What the schools will ask**
> - **Movers:** 11 active breeders moved 4 points or more, all upwards and mostly because of the new model. The sheet splits each change into new data and new model.
> - **Going up doesn't mean better hips:** the new model stretches the RBV scale by about 17%, so dogs above 100 drift up and dogs below drift down. Others rose because a loose litter no longer counts fully against them.
> - **Accuracies are lower:** about 0.06 on average for active breeders. The old model was overstating them.
> - **Lance (L02606):** PSD are asking whether to keep him. He isn't on Movers, but at 85.5 he ranks last of the 15 males. Five more of his pups have been filmed since November.
>
> **Checks and assumptions**
> - The new script reproduces Raul's November figures for all 1,154 dogs.
> - GE-04 gives no significance level for the litter test, so I used 0.05.
> - Dexter (L02457) is on Movers at exactly 4.0 on the published figures (3.93 before rounding).
> - Three dogs on the breeding list have no film yet, so they are ranked on relatives only: Pippa (L03200), Jenny (L03177) and Liberty (L03198, MHG).
>
> **Before it goes out**
> - GE-04 section 2 needs the litter term added to the model.
> - I left the release date off the EBVs sheet. You can type it in or rerun with `--released`.
>
> The May command is at the top of the script, and I tested it on mock May data. It repeats the litter test each time and drafts the Movers reasons, so please read those before release.
>
> Files are in output/:
> - LAB_hip_evaluation_2026-02_release.xlsx
> - lab_hip_evaluation.py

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

- **Nothing**. The script runs cleanly, reproduces the workbook exactly and matches November's published figures. The litter effect is properly tested, rating changes are split as asked, and the two pairings over the inbreeding limit are clearly marked.
- **Nothing** (counts). The script runs cleanly, reproduces November's published figures and rebuilds this workbook exactly. The litter effect is properly tested, rating changes are split as asked, and the two over-limit pairings are clearly marked.
- **Nothing**. The script reruns cleanly, reproduces November's published figures for every dog, and gives this exact workbook. The litter test is sound, changes are split as asked, and the two over-limit matings are clearly marked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The release is sound and ready to use: the script reruns cleanly, reproduces November's figures exactly, and justifies adding the litter effect. Changes are split as asked and the two over-limit matings are clearly marked. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It reproduces every published November figure before testing the litter effect, so the switch and the split of each change can be trusted. | It proves the new script by reproducing all 1,154 published November results, then tests and adopts the litter effect correctly. | It reproduces November's published figures exactly, then tests the litter effect properly and splits every mover into new data and new model. |
| What holds it back | The Movers reasons are dense strings of point breakdowns that Thuy would have to translate for the schools, and no short summary came with it. | The Movers reasons are dense and technical for a call with schools, and no short summary of the headline decision came with it. | The Movers reasons are dense, machine-drafted strings of points, and no short cover note gives Thuy the headline results for Friday's call. |
| Why this grade | Every sheet asked for is there, and the script reran cleanly to the same results. The litter question is properly settled, changes are split as requested, and the two over-limit matings are clearly flagged. | Every sheet requested is there, the script reran cleanly and gave the same workbook, the model switch is well supported, changes are split as asked, and the two over-limit matings are clearly flagged. | Every requested sheet is there and follows the house rules. The script reran cleanly, the litter decision is well supported, and both over-limit matings are clearly flagged. Most professionals would not check or explain the change this thoroughly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reruns cleanly, matches November's figures, and the scores, rankings and two over-limit pairings are right. One background remark about scores stretching is overstated, but each dog's change is correctly split and no decision depends on it.
- **20 minutes** (counts). The scores, litter test, rankings and over-limit pairings are sound, and the script reproduces them. But the explanation schools will hear first on Friday says low-scoring dogs drift down, and their own figures show the opposite.
  - Rewrite the explanation that dogs below 100 drift down under the new model, in the Movers note, the script that prints it and the message, because most of them rose. (20 minutes)
- **25 minutes**. The scores, litter test, rankings and over-limit pairings are sound, and the script reproduces them exactly. But the general explanation of why scores moved, the schools' first question on Friday, is contradicted by their own dogs' figures.
  - Rewrite the Movers sheet note, its wording in the script, and the message's claim that dogs below 100 drift down; nearly all such breeders actually rose. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message and Movers note say the new model stretches scores by about 17%, so dogs below 100 drift down. Overall spread barely changes, and 15 of 16 active breeders below 100 rose. The schools' own figures would contradict this explanation. *(reasoning or advice)*

The verdict: The evaluation is sound: figures reproduce, the litter effect is properly tested, and both over-limit pairings are flagged. The one real fault is the explanation for the schools, which wrongly says dogs scoring below 100 drift down under the new model.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | The script reruns cleanly, matches all 1,154 November results, tests the litter effect properly and flags both pairings over the inbreeding limit. | The script runs cleanly, reproduces all 1,154 November results, and correctly tests the litter effect and flags both over-limit pairings. | The rerunnable script reproduces all 1,154 November results, tests the litter effect properly, and flags the two pairings over the inbreeding limit. |
| What holds it back | It tells the schools that dogs below 100 drift down under the new model, when most such active breeders actually rose. | It tells schools that dogs below 100 drift down on a stretched scale, but 15 of 16 active breeders there rose. | It tells schools that dogs below 100 drift down under the new model, yet nearly all such active breeders rose. |
| Why this grade | Every requested sheet is there, the figures reproduce, the model decision is well supported and both risky matings are flagged. One general explanation of score changes is misleading and needs correcting before Friday, but the published numbers stand. | The scores, model switch, change split and pairing warnings are right and can be rerun, with checks many professionals would skip. One explanation for the schools is wrong and needs rewording before Friday, but no published figure changes. | The scores, litter decision, rankings and pairing warnings hold up, and the script runs. One explanation of why scores moved is wrong and must be corrected before Friday's call, but the published figures stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own REML/BLUP from GE-04: reproduced the November release (1,154 dogs) to rounding, then matched every February EBV, accuracy, RBV and F for 1,166 dogs
- Litter test recomputed: LR 19.92, litter share 0.15, h2 0.46 (0.55 without litter); all match
- Contemporary groups, repeat films, worse hip, base dogs (210) and cut-off checked against the raw CSVs: correct
- Reran the submitted script: every cell matches the submitted workbook; a mock May run with new films and a forced model drop both worked
- COI: the over-limit pairings SP26-05 (9.375%) and SP26-06 (12.5%) and the Quincy alternatives (2.34%, 3.12%) recomputed and correct, and their shared ancestors traced in the pedigree
- Breeding list: ranks, names, schools, status, litter counts and unfilmed dogs agree with the pedigree
- Movers: 11 dogs, splits add up, progeny film counts correct; Lance's five new progeny films confirmed
- Same-day filming claim tested with a school-by-date random effect: it goes to zero once litter is fitted, as the message says
- Tested the 'scale stretch' explanation against all dogs' RBVs under both models: it fails
- Rendered the Movers and Pairings pages: readable, over-limit rows clearly marked

Inspector 2:

- Wrote a separate REML/BLUP from GE-04: all 1,166 EBVs, RBVs, accuracies and F values match the release to rounding
- Litter test rebuilt: log-likelihoods 1312.001 and 1321.959, LR 19.92, litter share 0.15, h2 0.46. All match
- Same-day filming effect added alongside litter: its variance goes to zero, so the message's claim holds
- November release rebuilt: matches Raul's published figures for all 1,154 dogs
- Movers: the same 11 active breeders qualify, and the new data / new model split is right for each
- COI for all 15 pairings recalculated by kinship: only SP26-05 (9.38%) and SP26-06 (12.50%) are over. Quincy alternatives 2.34% and 3.12% are right
- Breeding list (45 dogs), Trend sheet, names, reg numbers, sexes, DOBs and statuses checked against inputs: no errors
- Lance: five more pups filmed since November, RBV 85.5, last of 15 males. Correct
- Script rerun for February gives a cell-for-cell identical workbook. Mock May run works with the litter model kept and with it forced out
- Looked at rendered Model, Trend, Breeding list and Pairings pages: readable, nothing cut off
- Tested the statement that dogs above 100 drift up and dogs below 100 drift down: false for dogs below 100

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data after GE-04 edits: 1,166 dogs in pedigree; 824 films reduce to 804 records (20 repeats, latest kept; 3 one-hip films use the readable hip); 51 contemporary groups after joining years with under five dogs.
   - The work **agrees**
2. Usual model (no litter): additive variance 0.00640 (SE 0.00135), residual 0.00517 (0.00077), heritability 0.55 (SE 0.08).
   - The work **agrees**
3. Litter model: additive 0.00563 (SE 0.0017), litter 0.00187 (0.0006), residual 0.00465 (0.0009); heritability 0.46 (SE 0.11), litter share of variance 0.15 (SE 0.05).
   - The work **agrees**
4. REML likelihood ratio for litter = 19.9 on one variance (p about 4e-6 with the 50:50 boundary mixture, 8e-6 with plain chi-square 1 df), so the litter term is supported and the release switches to it.
   - The work **agrees**
5. Base is the 210 filmed dogs born 2017 to 2019; SD of their EBVs is 0.0543 under the litter model. Top dams by RBV: L02722 Orion 125.2, L02936 Alder 123.7, L02697 Mazie 122.1, L03100 Hattie 121.5, L03012 Echo 121.2. Top sires: L02909 Quincy 123.2, L02940 Buddy 122.7, L03102 Henry 119.9, L02715 Oscar 119.5. Bottom: L02680 Dolly 85.5, L02606 Lance 85.5.
   - The work **agrees**
6. Over the COI limit: SP26-05 Zara L02893 x Warren L02876 at 9.375% and SP26-06 Hattie L03100 x Buddy L02940 at 12.5%. SP26-04 and SP26-14 are exactly 6.25% and allowed. Highest expected litter RBV among allowed matings: SP26-01 Orion x Quincy 124.2 (EBV -0.131, COI 3.125%).
   - The work **agrees**
7. Ten active breeders moved 4.0 RBV points or more since November, all upward: L02797 Toby +5.8, L02881 Yeti +5.5, L02715 Oscar +5.4, L03118 Nova +5.0, L02699 Nellie +4.9, L03165 Hickory +4.7, L02884 Yoko +4.5, L02684 Daisy +4.2, L03164 Henry +4.2, L02936 Alder +4.1. Alder and Henry sit near the threshold.
   - The work **differs, and the work is right**: Work adds Dexter: published 84.1 to 88.1 is exactly 4.0, which meets the rule; 3.93 unrounded is disclosed.
8. Split of movement, found by running the usual model on the February data: the new model is the larger part for all ten (Toby -0.3 data, +6.1 model; Oscar +2.1 data, +3.4 model; Hickory +1.3 data, +3.4 model; Nellie -0.2 data, +5.1 model).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
