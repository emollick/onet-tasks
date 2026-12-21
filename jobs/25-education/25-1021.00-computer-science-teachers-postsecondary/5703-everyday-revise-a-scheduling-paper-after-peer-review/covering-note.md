Sandra,

The revised manuscript and the response to reviewers are ready for you to read. New and changed text is in blue. The main text is about 3,900 words (limit 4,000) and the abstract is 195 (limit 200).

**We did have to soften the claims.** "On every instance" was not true, so it is gone from the abstract, Section 6 and Section 7.

| IG-SB compared with | Better | Equal | Worse |
|---|---|---|---|
| Longest-processing-time rule (LPT) | 72 | 0 | 0 |
| Multiple insertion | 71 | 1 | 0 |
| Simulated annealing | 54 | 5 | 13 |
| Random destruction | 49 | 11 | 12 |
| IG-SB with local search | 64 | 8 | 0 |

- **Simulated annealing:** it beats us on 8 of the 10 largest instances (120 lots, 8 jets). The old Table 3 pooled 4 and 8 jets, which hid this.
- **Shade-block step:** it helps, but only a little. The average deviation from the best makespan falls from 0.32% to 0.24% on the generated set and from 0.36% to 0.24% on the mill set. With 30 or 60 lots on 8 jets there is no gain.
- **Significance:** IG-SB is still significantly better than every other method on both sets after Holm's correction.
- **The mill:** compared with LPT, IG-SB saves 8.6 hours a week on average (range 6.0 to 15.7) and 74% of the cleaning time. Random destruction and simulated annealing come within ten minutes of that, and the paper says so.

The genetic algorithm is declined in R2.5, cited in Section 2, and listed under future work.

**Please check before you submit:**
1. **LPT as current practice.** Our introduction says planners try to run from light to dark, but LPT ignores shade. The real saving may be smaller than 8.6 hours, and I added this to the limits. Are you comfortable with that wording?
2. **Earl's permission.** You mentioned hours saved. Reviewer 2 also asked about cleaning time, so we now print average weekly cleaning hours too. Please confirm he is happy with that. I left out week-by week figures, and neither he nor the mill is named.
3. **New references.** I had no access to the papers. Please check my descriptions of Allahverdi (2015) and Vallada and Ruiz (2011) in Section 2, and the details for Holm (1979) and Wilcoxon (1945), which I added from memory.
4. **Complexity (R2.4).** It is now O(d(n + m)) per iteration. I worked this out from the paper's description, not from the code, so Kyle should confirm it.

I left Kyle's 60 pilot runs out, as his README asks. The box plot is now Figure 1, so the schedule is Figure 2.

Rachel

Files are in output/:
- JAPC-2025-0418_manuscript_revised.docx
- JAPC-2025-0418_response_to_reviewers.docx
