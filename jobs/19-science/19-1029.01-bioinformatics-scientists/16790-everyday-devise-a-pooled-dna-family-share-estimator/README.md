# Devise a pooled-DNA family share estimator

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › everyday assignment for O\*NET task 16790

> **O\*NET task:** Create novel computational approaches and analytical tools as required by research goals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Devise a reusable method that estimates each oyster family's share of pooled DNA samples, prove it on known mixtures, and identify the best low-salinity survivors. |
|:---|:---|
| Employer (invented) | Fort George Shellfish Genetics, LLC, Jacksonville, FL |
| To hand over | Python command-line script, Excel results workbook and two-page Word methods note |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **1 hour 30 minutes**, so 95% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 85 minutes, 1 hour 30 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Wanda Burns, Larry Rodriguez, Joseph Okafor**  
> Fort George Shellfish Genetics, Jacksonville  
> Tuesday, June 16, 2026
>
> **Wanda Burns, 9:04 AM**  
> Good morning, Dr. Okafor. The sequencing data for Salt Run's low-salinity trial, LS-26, are complete. We require a method for estimating the share of each family in a pooled sample from the allele counts and the parental genotypes. We have no existing tool for this, and I should like you to devise one.
>
> **Wanda Burns, 9:07 AM**  
> Please provide three items:
>
> 1. A Python script, run from the command line, that takes the broodstock VCF, the pool counts and the sample sheet and writes the results. It will be used again for LS-26B in July, which has different crosses, so the families should be read from the files.
> 2. An Excel workbook of the LS-26 results: family shares with intervals for every pool, recovery of the mock pools, and family survival at each salinity.
> 3. A methods note in Word, two pages at most. It should explain how the method works, how it performed on the mock pools and where its limits lie, and name the four families that Salt Run should retain. I will attach it to our report to Ms. Diaz.
>
> The trial plan sets out what the analysis must provide and the terms on which we accept the method.
>
> **Larry Rodriguez, 9:15 AM**  
> Dr. Okafor, the sample sheet is final. Pool P12 (tank L1, day 45) gave a poor library and the extract is exhausted, so please use the data as they stand.
>
> **Wanda Burns, 9:18 AM**  
> Our workstation has Python 3 with numpy, pandas, scipy, matplotlib and openpyxl. Please keep to those. Ms. Diaz must decide which families to carry forward on Wednesday, June 24, so I would be grateful to have everything by Monday, June 22. Thank you.
>
> *Attached:*
> - FG26_broodstock_panel_v2.vcf
> - LS26_pool_allele_counts.csv
> - LS26_sample_sheet.xlsx
> - LS26_trial_plan.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FG26\_broodstock\_panel\_v2.vcf](inputs/FG26_broodstock_panel_v2.vcf) · VCF file, 113 KB
- [LS26\_pool\_allele\_counts.csv](inputs/LS26_pool_allele_counts.csv) · CSV table, 296 KB
- [LS26\_sample\_sheet.xlsx](inputs/LS26_sample_sheet.xlsx) · Excel workbook, 10 KB
- [LS26\_trial\_plan.docx](inputs/LS26_trial_plan.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [family\_shares.py](output/family_shares.py) · Python code, 48 KB
- [LS26\_methods\_note.docx](output/LS26_methods_note.docx) · Word document, 119 KB
- [LS26\_results.xlsx](output/LS26_results.xlsx) · Excel workbook, 89 KB

LS26\_methods\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LS26_methods_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LS26_methods_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Burns, the script, the LS-26 workbook and the two-page methods note are ready. **Salt Run should retain F08, F05, F10 and F02**, and the method meets all three acceptance terms on the mock pools.
>
> **Survival to day 45**
>
> | Family | At 12 ppt | 95% interval | At 25 ppt |
> |---|---|---|---|
> | F08 | 3.5% | 2.5 to 5.2% | 6.1% |
> | F05 | 2.7% | 2.1 to 3.4% | 7.8% |
> | F10 | 2.5% | 1.9 to 3.2% | 6.2% |
> | F02 | 2.5% | 1.8 to 3.2% | 7.3% |
>
> - **Separation:** these four led every other family in all three 12 ppt tanks. F02, the lowest of them, survived about twice as well as F04, the next family (2.1 times, interval 1.3 to 3.7). The order among the four is not settled.
> - **F07:** it was the best family at 25 ppt and the worst at 12 ppt. Ms. Diaz may wish to know this before she gives up its silo.
>
> **Mock pools**
>
> | Measure | Result | Limit |
> |---|---|---|
> | Root mean square error, points | 0.97 | 1.5 |
> | Largest error for one family, points | 2.7 | 4 |
> | Highest estimate for an absent family | 0.15% | 2% |
>
> The known shares were not used in fitting, so all six pools are a fair test. The method corrects for unequal amplification of the two alleles. Without that correction it fails all three terms.
>
> **Before you send the report**
> - **Pool P12 falls short of the accepted accuracy.** I used it as Mr. Rodriguez asked. However, mock pools cut to its depth met the terms in only 2 of 50 trials, so please do not quote its shares as meeting the standard. The same four families lead with or without it.
> - **F09 is the one exclusion that is not firm.** It was only about 2% of the day 1 stock, so its survival at 12 ppt (0.7%) has an interval of 0.1 to 2.3%.
>
> **For LS-26B in July**, put the new files in place of the capitalized names:
>
> `python family_shares.py --vcf BROODSTOCK.vcf --counts COUNTS.csv --samples SHEET.xlsx --out RESULTS.xlsx`
>
> Families, pools and mock pools are read from the files. The LS-26 run took under a minute here. I also tested the script on simulated trials with different crosses. It warns you if the mock pools fail or if a listed parent does not fit the data. The LS-26 parentage checked out.
>
> I took the day 1 share as the mean of the two stock extractions, and I treated the live counts as exact.
>
> Files are in output/:
> - family_shares.py
> - LS26_results.xlsx
> - LS26_methods_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 30 minutes | 2 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reran and gave the same workbook, the method meets all three acceptance limits, and the four families are clearly supported. The crash on a completely empty sample is rare, obvious and avoided by removing that sample.
- **Nothing** (counts). The script runs and reproduces the results, the method passes every agreed accuracy test, and the four families are clearly separated. The crash needs a completely empty sample, which is rare, gives no wrong answer and is easily worked around.
- **Nothing**. Rerunning the script reproduced every figure. The method passes all three acceptance tests, and the four families are clearly supported, with limits stated honestly. The crash needs a completely empty sample, which is rare and cannot produce wrong results.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If a sample in a later trial has no reads at all, the script crashes with a technical error, does not name the sample and writes no results. It should warn and leave that sample out. The LS-26 results are unaffected. *(does not work)*

The verdict: The work names the right four families, meets all three acceptance limits and states its limits honestly; rerunning the script reproduces the workbook. The only fault found is that the script crashes if a future sample has no reads at all.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It corrects allele bias using the parents' own reads, passes every acceptance test on untouched mock pools, and names four clearly separated families. | It corrects allele bias from the broodstock reads, passes every acceptance limit without tuning on the mock pools, and names four clearly separated families. | It corrects uneven allele amplification using the parents' own reads, so all six mock pools remain a fair test, which the method passes comfortably. |
| What holds it back | The script crashes without naming the culprit if a future sample has no reads at all. | The reusable script crashes without naming the sample if a future pool has no reads at all. | The script crashes without naming the sample if a future pool has no reads at all, which could hold up the July run. |
| Why this grade | All three items are ready to use. The script reran cleanly and gave the same results, the method passes the agreed tests, and the two-page note names the families and is honest about the weak sample. | The script reran cleanly in ten seconds and reproduced the reported results. The method passes all the agreed tests, the weak sample is handled honestly, and the two-page note gives the client a clear, supported choice. | The script runs and reproduces the results, the method passes every acceptance test, and the four families are clearly named. The note is honest about the weak sample. Only a rare-case crash was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reproduces the headline results, meets all three accuracy terms and clearly supports the four families. The crash needs a rare case and is obvious when it happens. Swapped parents still trigger a loud mock-pool warning.
- **Nothing** (the middle answer). The four families are clearly separated, the method passes all three agreed accuracy tests, and rerunning the script gave the same results. The crash needs a rare case and is obvious; swapped parents still trigger the test-mixture warning.
- **Nothing**. The script reran cleanly and gave the same results. It passes all three accuracy tests, and the four families are clearly ahead. The known faults need unusual July data, and swapped parents still trigger a loud warning through the mock pools.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **85 minutes**
  - Change the script's survival, ranking, warning and chart steps to label a family with 0% on day 1 "not estimable" and rank the rest, then test with such a case. (35 minutes)
  - Add a check comparing mock pools' known shares with swapped parents, name suspect families, and state in the message and Checks sheet that swaps are undetectable without mock pools. (50 minutes)
- **1 hour 30 minutes** (counts)
  - Make the script label a family with no day 1 share "not estimable", leave it out of rankings, comparisons and charts, then test with a zero-share family and recheck LS-26. (45 minutes)
  - Add a check for swapped families against the mock pools' known shares, state in the message and Checks sheet that other pools cannot reveal swaps, then test and regenerate the workbook. (45 minutes)
- **1 hour 40 minutes**
  - Make the survival, ranking, comparison and chart steps skip a family with no day 1 share, label it "not estimable", and test with a family set to zero. (40 minutes)
  - Add a check that tries swapping parents between families against the mock pools' known shares, warns by name, and correct the Checks sheet wording and the message. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script crashes and writes no workbook if any family is estimated at exactly 0% in the day 1 stock, as can happen with a failed cross. It should mark that family's survival as not estimable and still report everything else. *(does not work)*
2. The message says the script warns if a listed parent does not fit the data. If two families' parents are swapped, no parentage warning appears and the Checks sheet says the wrong parents fit best. Only the mock pools would reveal a problem. *(reasoning or advice)*

The verdict: The LS-26 results are sound: the four families are well supported, the method passes all three acceptance terms, and its limits are stated frankly. The script needs two repairs before July: it can crash on a failed family, and it misses swapped parents.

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
| What it does best | It finds and corrects the uneven allele amplification from the parents alone, so the six mock pools stay an honest test, and all three terms are met. | It finds and corrects the uneven allele amplification, passes all three mock-pool terms without tuning on them, and names four clearly separated families. | It corrects allele bias from the parents' own reads, passes all three mock-pool terms, and names four clearly separated families with honest uncertainty. |
| What holds it back | The script crashes if a family is estimated at zero in the day 1 stock, and its parentage warning misses swapped parents, which matters for July. | The script crashes if a family is estimated at zero in the day 1 stock, and its promised parentage warning misses swapped parents. | The script crashes if a family is estimated at zero in the day 1 stock, and its promised parentage warning misses swapped parents. |
| Why this grade | The LS-26 answer is sound, reproducible and ready for the client, with the weak pool and uncertain family openly flagged. The script faults affect unusual cases in July, not this month's decision. | The June decision is well supported: the script reruns cleanly, accuracy terms are met, and the weak pool is openly flagged. The two script faults threaten only unusual July cases, and most professionals' scripts would have similar gaps. | The LS-26 answer is sound, reproducible and ready for the client, with the weak pool tested and disclosed. The script faults could hurt in July's trial, but most professionals would leave comparable gaps and test less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent estimator (bias from heterozygote read depths, then non-negative least squares). Mock RMSE was 1.01 points and the largest error 2.9, with bias correction; without it, 3.7 and 8.3. This agrees with the submitted 0.97 and 2.7, and 3.34 and 7.1.
- Re-ran family\_shares.py on the inputs. It took 51 seconds, and every workbook value compared (all rows of the Mock pools, Survival, Survival by tank and Checks tabs, the first rows of the others) matched except the Summary title.
- Compared the VCF with the counts file: 288 loci, no duplicates, no allele or position mismatches. All crosses, live counts and mock shares were read correctly.
- Recalculated survival from the trial plan formula. F08, F05, F10 and F02 are the top four and lead every other family in L1, L2 and L3. They also lead with L1 left out.
- Checked the note and message against the workbook: survival table, 2.1 times (1.3 to 3.7), 97%, 94% coverage, 23% to 78% bias range, three changed genotypes, P12 depth of 86, 2 of 50 trials. All agree.
- Checked the claim that F11 and F12 errors offset. The bootstrap correlation is about -0.73 to -0.79, the strongest of any pair, so the claim holds.
- Simulated two new trials with 14 families and different crosses in the same layout. The script ran, read the families from the files, and gave mock RMSE of 1.02 and 1.12.
- Ran edge cases. A missing Mocks tab and a missing live count were handled sensibly. One wrong sire (F01 given reserve male S07) was flagged correctly.
- Exchanged the sires of two families on the sample sheet, four different pairs. The parentage warning never fired. The mock pool warning fired whenever the Mocks tab was present.
- Viewed both pages of the note, pages 1, 2 and 8 of the supplied workbook images, and the Survival sheet with its charts. They are legible, and the note is two pages as asked.

Inspector 2:

- Independent estimator (heterozygote bias correction, robust weighted NNLS) built from the inputs: mock RMSE 0.98, largest error 2.5 points; shares agree closely with the submission
- Re-ran family\_shares.py on the LS-26 files: every workbook cell reproduced apart from the custom title
- Acceptance terms (0.97 / 2.71 / 0.15%) confirmed from the workbook's known and estimated shares
- Survival formula, overall averages (1.29% and 6.57%), the top four, 'led in all three tanks' and the result without L1: all correct
- Note and message figures checked against the workbook (intervals, SDs, bias range 23-78%, three changed calls, P12 depth): all match
- Note is two pages, and its figure and tables are readable and match the data
- Simulated trials with other crosses, each dam used once: RMSE about 1.0 and interval coverage 92-95%, in line with the claim
- Script with no Mocks tab, with a missing live count, and with one wrong unspawned sire: runs and warns sensibly
- Script with a 13th family estimated at zero in both day 1 pools: crashes and writes no workbook
- Script with parents exchanged between two families: no parentage warning

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Families to retain: F08, F05, F10 and F02. Mean day 1 to day 45 survival at 12 ppt is about 3.5%, 2.8%, 2.5% and 2.5%; the next family (F04 or F11) is about 1.1%. The group of four is clear of the rest, but the order within it is not resolved (tank SD 0.3 to 0.85).
   - The work **agrees**
2. Model: expected ALT frequency in a pool is the sum over families of share x (dam ALT count + sire ALT count)/4, with shares non-negative and summing to 1. The 288 x 12 family matrix has full rank 12, so all families are identifiable. About 269 loci have all 18 parents called at GQ 20 or above.
   - The work **agrees**
3. Allelic amplification bias must be corrected. It can be estimated per locus from ALT:REF reads in heterozygous broodstock (log-odds SD about 0.45). Without it the mock RMSE is about 3.2 points, the maximum error about 8.3 and an absent family reads about 4.8%, so all three acceptance terms fail.
   - The work **agrees**
4. With the correction, mock pools give RMSE of about 1.0 percentage point (limit 1.5), maximum error about 2.5 to 2.9 (limit 4), and absent families in MK3 at most about 0.3% (limit 2%). The method is accepted.
   - The work **agrees**
5. Day 1 stock shares, mean of P01 and P02 (percent): F01 9.1, F02 7.3, F03 11.2, F04 6.5, F05 8.0, F06 12.7, F07 10.9, F08 4.9, F09 2.1, F10 8.9, F11 10.9, F12 7.6; reasonable methods should agree within about 1.5 points.
   - The work **agrees**
6. Mean survival at 25 ppt is highest in F07 (about 10.4%), then F05 (7.9%) and F11 (7.7%). F07 is among the poorest at 12 ppt (about 0.4%), so family rank changes with salinity.
   - The work **agrees**
7. 95% intervals average about 4 points wide for normal pools, and about 7 points for P12, which has a mean depth near 86 reads per locus against 600 to 800 elsewhere. They should come from resampling loci or chromosomes or from an overdispersed model, because read-count (binomial) error alone is too narrow.
   - The work **agrees**
8. Limits to state: shares near or below 2% are not reliably quantified, so F09 survival is poorly determined (F09 is about 2% of the stock); F11 and F12 share a sire and have full-sib dams, which makes them the hardest pair to separate; day 45 pools hold only 480 animals.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
