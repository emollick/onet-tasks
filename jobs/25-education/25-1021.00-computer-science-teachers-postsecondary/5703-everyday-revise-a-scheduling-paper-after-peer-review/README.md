# Revise a scheduling paper after peer review

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5703

> **O\*NET task:** Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The study in this assignment and its results are invented. They are not evidence of anything.

| What was asked | Revise a journal article on scheduling dye machines to answer two reviewers, adding new result tables, statistical tests and a figure, and write the point-by-point response. |
|:---|:---|
| Employer (invented) | Conestee Institute of Applied Computing, Greenville, SC |
| To hand over | Revised manuscript and response to reviewers (two Word documents) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **34 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 31 minutes, 34 minutes, 52 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Sandra Hunt <sandra.hunt@conesteeinstitute.edu>  
> **To:** Rachel Morrison <rachel.morrison@conesteeinstitute.edu>  
> **Date:** Tuesday, April 14, 2026, 8:12 AM  
> **Subject:** Fwd: Decision on JAPC-2025-0418 (minor revision!)
>
> Good morning Rachel,
>
> Lovely news to start the week, see below. The reviews are kind and fair, and I think everything they want is within reach. Would you take the revision from here? I'd like two Word files from you by Friday, April 24, so I can read them over and submit:
>
> 1. the revised manuscript, with new and changed text in blue
> 2. the response to reviewers
>
> Kyle ran the random-destruction and local-search versions last fall and we left them out for space, so the numbers for those comments are already in his run file. His README has the settings and the machine.
>
> On the genetic algorithm Reviewer 2 asks for, I've decided we won't add it. It was built for unrelated machines without capacity limits, we'd have to adapt and tune it ourselves, and that is a study of its own. Please say so graciously, cite the paper, and put it under future work.
>
> Earl Perez is happy for us to print hours saved. Please keep the mill unnamed, as before.
>
> If the numbers mean we have to soften what we claimed, soften it. I'd rather have a careful paper than a loud one.
>
> Thank you so much. I'm really proud of this one.
>
> Sandra
>
> Attached: JAPC-2025-0418_decision_and_reviews.pdf, JAPC-2025-0418_manuscript_as_submitted.docx, all_runs.csv, instances.csv, README_runs.txt
>
> ---------- Forwarded message ----------  
> **From:** Donald Knight, Associate Editor, Journal of Applied Production Computing  
> **Date:** Monday, April 13, 2026, 4:47 PM  
> **Subject:** Decision on JAPC-2025-0418
>
> Dear Dr. Hunt,
>
> I am pleased to tell you that your manuscript has been accepted subject to minor revision. My letter and both reviews are attached, with instructions for the files to return. The revision is due May 8, 2026.
>
> Donald Knight

Files that came with it ([all of them as text](inputs-as-text.md)):

- [JAPC-2025-0418\_decision\_and\_reviews.pdf](inputs/JAPC-2025-0418_decision_and_reviews.pdf) · PDF, 27 KB
- [JAPC-2025-0418\_manuscript\_as\_submitted.docx](inputs/JAPC-2025-0418_manuscript_as_submitted.docx) · Word document, 103 KB · marked "simulated" for this repository
- [README\_runs.txt](inputs/README_runs.txt) · text, 3 KB
- [all\_runs.csv](inputs/all_runs.csv) · CSV table, 162 KB
- [instances.csv](inputs/instances.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [JAPC-2025-0418\_manuscript\_revised.docx](output/JAPC-2025-0418_manuscript_revised.docx) · Word document, 201 KB · marked "simulated" for this repository
- [JAPC-2025-0418\_response\_to\_reviewers.docx](output/JAPC-2025-0418_response_to_reviewers.docx) · Word document, 44 KB

JAPC-2025-0418\_manuscript\_revised.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="JAPC-2025-0418_manuscript_revised.docx, page 1" width="300"></a>

JAPC-2025-0418\_response\_to\_reviewers.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="JAPC-2025-0418_response_to_reviewers.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Sandra,
>
> The revised manuscript and the response to reviewers are ready for you to read. New and changed text is in blue. The main text is about 3,900 words (limit 4,000) and the abstract is 195 (limit 200).
>
> **We did have to soften the claims.** "On every instance" was not true, so it is gone from the abstract, Section 6 and Section 7.
>
> | IG-SB compared with | Better | Equal | Worse |
> |---|---|---|---|
> | Longest-processing-time rule (LPT) | 72 | 0 | 0 |
> | Multiple insertion | 71 | 1 | 0 |
> | Simulated annealing | 54 | 5 | 13 |
> | Random destruction | 49 | 11 | 12 |
> | IG-SB with local search | 64 | 8 | 0 |
>
> - **Simulated annealing:** it beats us on 8 of the 10 largest instances (120 lots, 8 jets). The old Table 3 pooled 4 and 8 jets, which hid this.
> - **Shade-block step:** it helps, but only a little. The average deviation from the best makespan falls from 0.32% to 0.24% on the generated set and from 0.36% to 0.24% on the mill set. With 30 or 60 lots on 8 jets there is no gain.
> - **Significance:** IG-SB is still significantly better than every other method on both sets after Holm's correction.
> - **The mill:** compared with LPT, IG-SB saves 8.6 hours a week on average (range 6.0 to 15.7) and 74% of the cleaning time. Random destruction and simulated annealing come within ten minutes of that, and the paper says so.
>
> The genetic algorithm is declined in R2.5, cited in Section 2, and listed under future work.
>
> **Please check before you submit:**
> 1. **LPT as current practice.** Our introduction says planners try to run from light to dark, but LPT ignores shade. The real saving may be smaller than 8.6 hours, and I added this to the limits. Are you comfortable with that wording?
> 2. **Earl's permission.** You mentioned hours saved. Reviewer 2 also asked about cleaning time, so we now print average weekly cleaning hours too. Please confirm he is happy with that. I left out week-by week figures, and neither he nor the mill is named.
> 3. **New references.** I had no access to the papers. Please check my descriptions of Allahverdi (2015) and Vallada and Ruiz (2011) in Section 2, and the details for Holm (1979) and Wilcoxon (1945), which I added from memory.
> 4. **Complexity (R2.4).** It is now O(d(n + m)) per iteration. I worked this out from the paper's description, not from the code, so Kyle should confirm it.
>
> I left Kyle's 60 pilot runs out, as his README asks. The box plot is now Figure 1, so the schedule is Figure 2.
>
> Rachel
>
> Files are in output/:
> - JAPC-2025-0418_manuscript_revised.docx
> - JAPC-2025-0418_response_to_reviewers.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 34 minutes | 3 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every reviewer comment is answered, and the results I recalculated from the run file match. The abstract's "largest instances" is slightly loose, but the tables, discussion, conclusion and cover letter say exactly which ones.
- **Nothing** (the middle answer). Every reviewer comment is answered, the results I recomputed match the run file, and claims are suitably softened. The abstract's loose phrase "largest instances" errs against the authors' own method and is spelled out elsewhere.
- **Nothing**. Every reviewer comment is answered, and the main results I recalculated match the run data. The abstract's "largest instances" is slightly loose, but it understates the authors' own method, and the paper gives the exact group and counts.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the abstract and the reply to R1.4, say simulated annealing is better on most instances with 120 lots on 8 jets, keeping the abstract within 200 words.
- **5 minutes** (counts). In the abstract and reply R1.4, replace "most of the largest instances" with "most instances with 120 lots on 8 jets", keeping the abstract within its 200-word limit.
- **6 minutes**. In the abstract and the reply to R1.4, replace "most of the largest instances" with "most instances with 120 lots on 8 jets", in blue in the abstract, within its 200-word limit.

**Confirmed mistakes**

Mistakes that matter:

1. The abstract, echoed in the reply to comment R1.4, says simulated annealing is better on most of the largest instances. That holds only for 120 lots on 8 jets (8 of 10). With 120 lots on 4 jets the new method wins all ten. *(wording)*

The verdict: A careful, complete revision: every reviewer comment is answered, the figures match the run data, and the overclaim is withdrawn. One abstract sentence is too broad, because simulated annealing wins only on the 120-lot, 8-jet cases, not on the largest instances generally.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every reviewer comment is answered with correctly recomputed results, and the paper's claims are honestly softened to match the numbers. | Every reviewer comment is quoted, answered and traced to a change, and the new averages, counts and tests match the run file when recomputed. | Every reviewer comment is answered with correctly computed results, an exact location in the paper, and claims honestly softened to fit the data. |
| What holds it back | The abstract says simulated annealing wins on most of the largest instances without saying this holds only for 120 lots on 8 jets. | The abstract says simulated annealing wins on most of the largest instances, which is true only for 120 lots on 8 jets, not 4. | The abstract says simulated annealing wins on most of the largest instances, which is true only for 120 lots on 8 jets, not 4. |
| Why this grade | I recomputed the main averages, win counts, tests and hours saved from the run file, and they match. All comments are answered, with changes in blue. The one loose phrase in the abstract is a quick fix. | The recomputed figures match the data, trial runs were left out, claims were honestly softened and the genetic algorithm was declined graciously. One loosely worded abstract sentence needs a few words added; otherwise it is ready to submit. | I recomputed the main tables, tests and mill savings from the run file and they matched. Both files follow the journal's rules and Sandra's instructions. One loosely worded abstract sentence needs a few words' fix before submission. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every reviewer comment is answered, and the main results match the run data when recalculated. The overclaim is gone and the limits are stated openly. The remaining wording slips would not change the journal's decision.
- **Nothing** (the middle answer). Every reviewer comment is answered, the main results match the run file, and the overclaims are gone. The remaining faults are loose phrases; the tables and stated limits already give readers the true picture.
- **Nothing**. Every reviewer comment is answered, the results I recomputed from the run file match, and overclaims are softened. The loose wording about the comparison rule and largest instances is already qualified elsewhere and would not change the editor's decision.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **31 minutes**
  - Reword the caution in the paper's limits, reply R2.1 and the message: the rule counts cleaning but tends to run dark to light, so savings may be considerably overstated. (15 minutes)
  - Work out weekly cleaning hours for each method from the run file, then limit "within ten minutes" to finishing time and state annealing's 3.5 extra cleaning hours throughout. (12 minutes)
  - In the abstract and reply R1.4, replace "most of the largest instances" with "most instances with 120 lots on 8 jets", keeping the abstract under 200 words. (4 minutes)
- **34 minutes** (counts)
  - Rewrite the caveat in the paper's limits, reply R2.1 and the message: the rule counts cleaning but tends to run dark to light, so savings may be considerably overstated. (15 minutes)
  - Say in Section 5.5, reply R2.1 and the message that ten minutes covers finishing time only, and add the weekly cleaning hours for all three methods from the run file. (14 minutes)
  - Reword the abstract and reply R1.4 to say simulated annealing wins on most instances with 120 lots on 8 jets, keeping the abstract under 200 words. (5 minutes)
- **52 minutes**
  - Rewrite the caveat in the paper's limits, the mill reply and the message: the rule counts cleaning but tends to run dark to light, so savings may be well overstated. (25 minutes)
  - Work out weekly cleaning hours per method from the run file, then limit the ten-minute claim to finishing time and state annealing's extra 3.5 cleaning hours in paper, replies and message. (20 minutes)
  - Name the group with 120 lots on 8 jets in the abstract and in the reply on win counts, keeping the abstract within its 200-word limit. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper and message say the longest-first comparison rule ignores shade. It counts cleaning, and because dark lots take longest it tends to run dark to light, the costliest order. The 8.6-hour and 74% savings may therefore overstate the real gain more than the caveat suggests. *(reasoning or advice)*
2. The message says simulated annealing and random removal come within ten minutes of the mill savings, and Section 5.5 calls the choice worth under ten minutes. That holds only for finishing time: simulated annealing leaves about 3.5 more hours of cleaning a week. *(fact or figure)*
3. The abstract and one reply say simulated annealing is better on most of the largest instances. That is true only for 120 lots on 8 jets; across all 120-lot instances the authors' method wins 12 of 20. The abstract should name the 8-jet group. *(wording)*

The verdict: A careful, complete revision: every reviewer comment is answered, the tables match the run data and the overclaim is gone. Before submission, correct how the mill comparison rule is described, the ten-minute claim that ignores cleaning time, and the abstract's loose \"largest instances\".

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers every reviewer comment with correctly recomputed results and openly softens the paper's claims where the data do not support them. | It answers every reviewer comment with correctly recomputed results, and openly withdraws the false "on every instance" claim, showing exactly where rivals win. | Every reviewer comment is quoted, answered with correct recalculated figures, and tied to the exact place in the paper that changed. |
| What holds it back | It says the longest-first rule ignores shade and underplays how far that weak baseline may inflate the mill savings quoted in the abstract. | It says the longest-first rule ignores shade, when that rule counts cleaning and tends toward the costliest order, so the headline mill savings are under-cautioned. | It says the longest-first rule ignores shade, so the caveat on the 8.6-hour and 74% savings is incomplete and slightly wrong. |
| Why this grade | Both files are nearly ready to submit. The averages and significance tests I recomputed match, every comment is answered, and overclaims are removed. The remaining faults are a few loosely worded sentences that are quickly fixed. | Both files are nearly ready to submit. The averages I recomputed match, every comment is answered with its location, and claims are honestly softened. The remaining faults are a few loosely worded sentences, fixable in minutes. | The results I recalculated matched the run file, overclaims were honestly withdrawn, and all reviewer points were answered within limits. The remaining wording slips need a few sentences fixed, and most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the RPD for all 72 instances from the 3,024 OK rows, with pilot runs excluded: every cell of Table 3 matches.
- Recounted better/equal/worse on mean makespan by group: Table 4, the response table and the message table all match.
- Re-ran the two-sided Wilcoxon tests with Holm correction for each set: Table 5 matches, and so does the 0.021 quoted for the makespan version.
- Recomputed the mill figures (8.6 h, 10.4%, range 6.0 to 15.7, median 7.3, cleaning 42.7 to 11.0 h, 74%, 72 to 78%): all match.
- Compared the Figure 1 box plot with the quartiles, medians and maxima I calculated: it agrees and is readable.
- Checked time limits, hardware, seeds, temperature formula and iteration counts against the README and run file: correct.
- Checked the O(d(n + m)) complexity by reasoning from the described algorithm: correct.
- Compared all reviewer comments quoted in the response with the PDF: all are quoted in full and all are answered.
- Compared the text colour of the revised and submitted manuscripts: the new and changed text is blue.
- Counted words: main text about 3,870 (limit 4,000), abstract 195 (limit 200).
- Checked the 'Where changed' pointers and the new references: correct.
- Compared the mill cleaning hours of IG-RD and SA with IG-SB: the message's 'within ten minutes' statement fails for cleaning time.
- Checked how LPT orders shades, using the dyeing-time ranges and a fit to the mill weeks: it runs dark to light, which the paper does not say.

Inspector 2:

- Recomputed all of Tables 3 and 4 from the 3,024 OK runs (60 PILOT runs excluded): every RPD and every better/equal/worse count matches
- Re-ran the Wilcoxon tests (exact for mill, normal approximation for generated) with Holm's correction on RPD and on minutes: all Table 5 values and the quoted p = 0.021 match
- Recomputed the mill results: 8.6 h mean, 7.3 h median, 6.0-15.7 h range, 10.4%, cleaning 42.7 to 11.0 h, 74%, weekly 72-78%: all match
- Checked cleaning hours for the other methods on the mill set: IG-RD 11.4 h, SA 14.5 h, IG-SB 11.0 h. The SA gap is not reported
- Checked iteration counts, cleaning per jet by group, time limits, machine and temperature formula against the run file and README: all match
- Compared the Figure 1 box plot with computed quartiles, medians and extremes: matches. Figure 2 (W03, run 3, 3,565 min = 59.4 h) matches
- Compared every quoted reviewer comment with the decision PDF: all verbatim and complete
- Word counts: abstract 195, main text about 3,870 without captions and tables: within limits
- Checked text colour run by run against the submitted manuscript: new and changed text is blue
- Checked the 'Where changed' pointers against the revised manuscript: no wrong pointer found
- Checked the new references and descriptions from my own knowledge, without opening the papers: no error found
- Viewed all page images: no overlaps or unreadable parts
- Genetic algorithm declined, cited and put under future work; mill and Earl Perez not named in either file: as asked

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mean RPD (%) from the best makespan per instance over all methods, status OK rows only (PILOT rows excluded), as LPT / MI / SA / IG-RD / IG-SB-LS / IG-SB: 30x4 15.18/9.18/0.48/0.11/0.21/0.07; 30x8 24.11/15.02/0.53/0.22/0.64/0.25; 60x4 14.67/9.17/0.41/0.22/0.27/0.12; 60x8 18.56/15.44/0.54/0.32/0.64/0.31; 120x4 10.50/3.47/0.37/0.37/0.37/0.13; 120x8 10.50/8.02/0.37/0.70/0.78/0.59; mill 12.10/7.72/0.44/0.36/0.55/0.25. All 60 generated: 15.59/10.05/0.45/0.32/0.48/0.25.
   - The work **differs, and the work is right**: Only IG-SB overall averages differ: both are 0.2448%, which rounds to 0.24, not 0.25. All else matches.
2. Wilcoxon signed-rank on instance means of RPD, IG-SB against five methods, Holm-adjusted. Generated (60): LPT and MI about 1e-10, IG-SB-LS about 1e-9, SA and IG-RD about 1.5e-5. Mill (12): LPT, MI, IG-SB-LS 0.0024, IG-RD 0.0029, SA 0.012. All are significant at 0.05. Small differences from zero handling, or from comparing fewer methods or raw makespan, are acceptable.
   - The work **agrees**
3. Better/equal/worse counts for IG-SB on instance means. Generated: LPT 60/0/0, MI 59/1/0, SA 44/5/11, IG-RD 38/11/11, IG-SB-LS 52/8/0. Mill: LPT, MI and IG-SB-LS 12/0/0, SA 10/0/2, IG-RD 11/0/1. The 'every instance' claim is therefore false and must be reworded in the abstract, Section 6 and Section 7.
   - The work **agrees**
4. The exception to report: on the 120-lot, 8-jet class SA is better than IG-SB (0.37% against 0.59%), winning 8 of 10 instances. On 30x8 and 60x8 IG-SB and IG-RD are about equal (3 better, 2 equal, 5 worse in each), so the shade block helps mainly with 4 jets, with 120 lots and on the mill weeks.
   - The work **agrees**
5. Mill weeks, IG-SB against LPT: mean makespan 82.74 h to 74.17 h, a saving of 8.6 h a week (range 6.0 to 15.7 h, about 10.4%). Cleaning time summed over jets 42.7 h to 11.0 h a week, 31.8 jet-hours or about 74% less.
   - The work **agrees**
6. Local search was tried (IG-SB-LS) and is worse under the same CPU limit: 0.48% against 0.25% generated, 0.55% against 0.25% mill, never better on any instance mean. It completes far fewer iterations in the time available.
   - The work **differs, and the work is right**: Same finding; IG-SB's averages are 0.2448%, correctly printed as 0.24%, not 0.25%.
7. Definitions and corrections: no cleaning before the first lot, so s = 0 for position 0 (jets start the week clean); T = tau \* sum(p\_j) / (10 n), with tau = 0.4; one iteration costs O(d(n + m)), not O(d n^2); CPU limit n x m milliseconds (120 to 960 ms), same for all random methods, on an Intel Core i7-12700 with 32 GB, single thread, gcc 11.4 -O2.
   - The work **agrees**
8. All 14 comments are answered. The genetic algorithm of Vallada and Ruiz (2011) is declined with Sandra's reasons and placed in future work, both references are added, a limits passage is added, the two typos are fixed, the mill stays unnamed, main text is at most 4,000 words, abstract at most 200, and changes are in blue.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
