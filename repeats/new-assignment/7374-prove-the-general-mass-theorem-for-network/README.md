# Prove the general mass theorem for network indices

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 7374 of [Mathematicians](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/README.md)

> **O\*NET task:** Develop new principles and new relationships between existing mathematical principles to advance mathematical science.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/7374-everyday-prove-one-area-theorem-for-closed-traces/README.md).

| What was asked | Write two sections of a joint research paper, proving one theorem that unifies several network indices and solving the related question of where to place mass. |
|:---|:---|
| Employer (invented) | Halsted Research Institute, Mathematical Sciences Division, Chicago, IL |
| To hand over | Paper Sections 3 and 4 as a PDF with LaTeX source |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **15 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Black <i.black@halstedri.org>  
> **To:** Samantha Abebe <s.abebe@halstedri.org>  
> **Cc:** Wei Carpenter  
> **Date:** Thursday, February 12, 2026, 9:14 AM  
> **Subject:** FW: Mass experiments finished  
> **Attachments:** network_indices_draft_0.6.tex, network_indices_draft_0.6.pdf, mass_experiments_2026-02-10.xlsx
>
> Samantha,
>
> Wei's runs are done, see below. Please write Sections 3 and 4 of the network paper. The headings are in the draft with nothing under them.
>
> Section 3: one theorem for arbitrary vertex masses, zeros included, that has the rows of Table 1 as special cases. Then work through the four rows. The additive index has no spectral formula at present and I would like one. Settle Wei's inequality here too, including when equality holds.
>
> Section 4: fix the total mass at 1. How should it be placed to make S(μ) largest? Prove that there is exactly one best placement, give a test for recognizing it, and say when it can be written down directly from the conductances and resistances. Explain the zeros Wei sees and say what happens on trees. Put the values your result gives for T11, M8 and G12 beside his.
>
> I need full proofs, as we would submit them. Keep the Section 2 notation and cite the facts there without reproving them.
>
> Send me a PDF of the two sections and the .tex source, which I will paste into the draft. I am doing the introduction and the literature, and Wei has Section 5. The full draft goes to Earl Tanaka for internal review on Monday the 23rd, so I need yours by Thursday the 19th.
>
> Ingrid
>
> ---
>
> **From:** Wei Carpenter  
> **Sent:** Wednesday, February 11, 2026, 4:47 PM  
> **To:** Ingrid Black  
> **Subject:** Mass experiments finished
>
> Ingrid,
>
> Workbook attached. Two things I can't explain:
>
> 1. On all six networks Kf⁺/(n|s|) is at least Kf/n² + Kf^×/|s|². They are equal on R8 and K5.
> 2. The optimizer puts equal mass everywhere on R8 and K5, and unequal positive mass everywhere on M8. On the two trees it puts nothing on interior vertices, and on T11 leaves 1 and 9 also get nothing. On G12 only four vertices get any.
>
> Wei

Files that came with it ([all of them as text](inputs-as-text.md)):

- [mass\_experiments\_2026-02-10.xlsx](inputs/mass_experiments_2026-02-10.xlsx) · Excel workbook, 115 KB
- [network\_indices\_draft\_0.6.pdf](inputs/network_indices_draft_0.6.pdf) · PDF, 78 KB
- [network\_indices\_draft\_0.6.tex](inputs/network_indices_draft_0.6.tex) · LaTeX, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sections\_3\_4.pdf](output/sections_3_4.pdf) · PDF, 136 KB
- [sections\_3\_4.tex](output/sections_3_4.tex) · LaTeX, 28 KB

sections\_3\_4.pdf (the first 2 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="sections_3_4.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="sections_3_4.pdf, page 2" width="300"></a>

Covering note. The graders did not see it.

> Ingrid,
>
> Sections 3 and 4 are finished, with full proofs: a 10-page PDF and the .tex source to paste over the two empty headings. **I had no LaTeX on this machine**, so the PDF was typeset another way from the same source. I checked the source for balanced environments, resolved references and use of your macros only. Please compile once after pasting.
>
> **Section 3**
> - **Main theorem:** for any masses, zeros included, |μ| S(μ) = Σ_{i&lt;j} μ_i μ_j R_ij. The four rows of Table 1 follow from it.
> - **Additive index:** Kf⁺ = (n+|s|) S(**1**+s) − n S(**1**) − |s| S(s). It uses eigenvalues only and reproduces Wei's values on all six networks.
> - **Wei's inequality:** it always holds. The difference is dᵀL⁺d with d = **1**/n − s/|s|, so equality holds exactly when all strengths are equal. This is the case for R8 and K5 only.
>
> **Section 4**
> - **Best placement and test:** there is exactly one. μ is best if and only if (Rμ)_i ≤ 2S(μ) at every vertex.
> - **Direct formula:** μ_i = 1 − ½ Σ_j c_ij R_ij is the best placement exactly when no sum Σ_j c_ij R_ij exceeds 2. M8, R8, K5 and P6 qualify; T11 and G12 do not.
> - **Zeros:** a vertex whose sum is 2 or more gets nothing, and this includes every cut vertex. Removing such vertices and recomputing on the reduced network can remove others. This always ends at the best placement, after two rounds for T11 and G12.
> - **Trees:** only leaves can carry mass. On a path each end gets ½; on any other tree at least three leaves get mass. T11's leaves 1 and 9 get nothing because their edges have too little resistance.
> - **Against Wei's search:** my values for T11, M8 and G12 agree with his in every decimal he reports.
>
> | | T11 | M8 | G12 |
> |---|---|---|---|
> | Largest S, from the theorem | 1.769590 | 0.307199 | 0.668982 |
> | Largest S, Wei | 1.76959 | 0.3072 | 0.66898 |
>
> **For you to do**
> 1. Change "none that we have" in the last row of Table 1 to point to Corollary 3.4.
> 2. Check the literature before claiming novelty. I had no access to it, so these are from memory:
>    - Devriendt, Martin-Gutierrez and Lambiotte, "Variance and covariance of distributions on graphs" (SIAM Review, 2022), seems to treat the same maximization and may overlap much of Section 4.
>    - Devriendt and Lambiotte on resistance curvature use the numbers 1 − ½ Σ_j c_ij R_ij.
>    - Fiedler's *Matrices and Graphs in Geometry* has the identity in Lemma 4.2(b).
>    - Wang, Dubbeldam and Van Mieghem relate Kemeny's constant to effective resistance.
>
>    I cite none of these in the text.
>
> Files are in output/:
> - sections_3_4.pdf
> - sections_3_4.tex

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every question asked is answered with sound proofs, and the figures match when recalculated. One side remark gives a wrong reason for a true conclusion, but nothing depends on it, so the sections can go into the draft.
- **Nothing** (the middle answer). Every question asked is answered with full proofs, and the recomputed figures match. The one slip is a supporting inequality in a side remark; its conclusion still holds, nothing else relies on it, and the draft goes to review next.
- **Nothing**. Every question asked is answered with full proofs, and the results match Wei's numbers. One side remark gives a wrong reason for a true statement, but nothing depends on it, so the draft can go to internal review.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. In Remark 3.3, replace the vertex's strength with its strength in the network left after removing zero-mass vertices, note this stays positive and fixed, and reissue the PDF.
- **15 minutes** (counts). In Remark 3.3, replace the vertex's strength with its strength in the network reduced to mass-carrying vertices, note this is positive and fixed, keep the limit, and rebuild the PDF.
- **15 minutes**. In Remark 3.3, replace the vertex's strength with its strength in the network reduced to the mass-carrying vertices, say why that is positive and fixed, then rebuild the PDF.

### Confirmed mistakes

Mistakes that matter:

1. Remark 3.3 says the largest eigenvalue is at least a vertex's strength divided by its mass. That fails when other vertices have zero mass: Wei's T11 load run gives 5.64, not at least 17.86. The reduced network's strength is needed; the limit claimed still holds. *(reasoning or advice)*

The verdict: The two sections prove everything requested, and the figures match the workbook in every decimal it reports. One side remark states a lower bound that is false when other vertices have zero mass; no theorem depends on it, but it needs correcting before review.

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
| What it does best | It proves one clean formula for all masses, then gives a finite elimination procedure that finds the best placement exactly and explains every zero. | One short theorem covers every mass vector, and a finite, fully proved elimination procedure finds the best placement and explains every zero Wei saw. | Proves every requested result in full, including an exact step-by-step rule that explains the zeros and reproduces Wei's numbers. |
| What holds it back | Remark 3.3 states a lower bound on the largest eigenvalue that is false when other vertices already have zero mass. | Remark 3.3 states a false lower bound on the largest eigenvalue when other vertices have zero mass, and Wei's own T11 run contradicts it. | A side remark gives a false lower bound for the largest eigenvalue when other masses are zero, which a careful reviewer would catch. |
| Why this grade | Every question asked is answered with a full, checkable proof, and recomputing the networks reproduces its tables. The one false statement sits in a side remark that no theorem uses and is a one-line fix. | Everything asked for is proved, and the results match Wei's numbers to every reported decimal. The one confirmed error sits in a side remark, supports no theorem and takes one line to fix. | Everything asked for is proved and matches Wei's computed values, with a clear explanation of why some vertices get nothing. The one false statement sits in a side remark, no theorem depends on it, and it is quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all six networks from the Edges sheet: Kf, Kf\_x, Kf\_plus, the spectral sums and formula (3.7) all agree with the submission and the workbook
- Recomputed the gap d^T L^+ d: 0.016084 (P6), 0.148508 (T11), 0.000437 (M8), 0.019285 (G12), 0 for R8 and K5, all as stated
- Ran the vertex-removal procedure of Theorem 4.6 independently: every entry of Tables 2 and 3 is reproduced, and the optima pass test (4.3)
- Checked the exact T11 fractions and the values 0.8015 and 0.5845: correct
- Checked the sum c\_ij R\_ij range for M8 (1.6240 to 1.8736) and the six G12 vertices above 2: correct
- Went line by line through the proofs of 3.1, 3.2, 3.4, 3.6 and 4.1 to 4.8: no gap found
- Tested the eigenvalue bound in Remark 3.3 against a 3-vertex path and Wei's load runs: it fails when other masses are zero
- Checked cross-references against the draft: all resolve, and the two repeated section labels are the headings to be replaced. No LaTeX installed, so the .tex was not compiled
- Viewed all 10 PDF pages: legible, nothing missing or overlapping

Inspector 2:

- Recomputed S(mu), Kf+ and the gap d^T L+ d for all six networks from the edge list: they match the workbook and the text, including S(1+s)=41.774468 for T11.
- Read every proof in Sections 3 and 4 line by line (quadratic form, Table 1 rows, inequality and equality case, uniqueness and test, tau lemma, direct formula, removal procedure, trees): no gap or false step found.
- Ran the removal procedure of Theorem 4.6(b) on all six networks: every entry of Tables 2 and 3 is reproduced, and the best placements agree with Wei's optimizer to the decimals he gives.
- Applied the optimality test (R mu)\_i &lt;= 2S(mu) to the final placements: it holds at every vertex, with equality on the support.
- Checked the exact fractions for T11, the leaf thresholds 0.8015 and 0.5845, the M8 range 1.6240 to 1.8736, and the G12 vertices whose sum exceeds 2: all correct.
- Spliced the .tex into draft 0.6 and checked labels: no duplicates and no unresolved references. No LaTeX compiler was available, so it was not compiled.
- Looked at all 10 PDF pages: readable, no overlaps, and the references to Section 2 items, Table 1 and Section 5 are numbered correctly.
- Compared with the brief: the general theorem, four rows, additive spectral formula, inequality with equality case, uniqueness, test, direct formula, zeros, trees and the T11/M8/G12 comparison are all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. General identity: for every mass vector mu (zeros allowed), |mu| S(mu) = sum\_{i&lt;j} mu\_i mu\_j R\_ij = (1/2) mu^T R mu. One proof: with G = (I - 1 mu^T/|mu|) L^+ (I - mu 1^T/|mu|), the nonzero eigenvalues of GM are 1/lambda\_2,...,1/lambda\_r, G mu = 0 and R\_ij = G\_ii + G\_jj - 2G\_ij, so taking the trace gives the identity. Zero masses can also be removed by Kron reduction. It matches all 18 rows of Spectral\_sums (e.g. G12 load: |mu| = 24.1, S = 6.535648).
   - The work **agrees**
2. Special cases: mu = 1 gives Kf = n S(1); mu = s gives Kf^x = |s| S(s); Fact 2.3 gives sum\_j pi\_j h\_ij = (1/(2|s|)) s^T R s = S(s) for every i, which is Kemeny's constant. For general positive masses S(mu) is the mean passage time of the continuous-time chain to a target drawn from mu/|mu|.
   - The work **agrees**
3. Additive index: Kf^+ = s^T R 1 = (n+|s|) S(1+s) - n S(1) - |s| S(s), by polarizing the quadratic form (equivalent polarizations, such as with 1/n and s/|s|, are also correct). Values: R8 168, K5 32, P6 154.13, T11 994.3705, M8 117.212919, G12 619.066781.
   - The work **agrees**
4. Wei's inequality is true in general: Kf^+/(n|s|) - Kf/n^2 - Kf^x/|s|^2 = v^T L^+ v >= 0 with v = 1/n - s/|s|, because x^T R x = -2 x^T L^+ x when the entries of x sum to 0. Equality holds exactly when all strengths s\_i are equal (as on R8 and K5). Differences: P6 0.016084, T11 0.148508, M8 0.000437, G12 0.019285.
   - The work **agrees**
5. Best placement with |mu| = 1: S(mu) = (1/2) mu^T R mu is strictly concave on the simplex, so the maximizer exists and is unique. Test: mu is optimal if and only if (R mu)\_i = 2S(mu) on the support and (R mu)\_i &lt;= 2S(mu) elsewhere.
   - The work **agrees**
6. Direct formula: let p\_i = 1 - (1/2) sum\_j c\_ij R\_ij; Foster gives sum p\_i = 1, and R p is a constant vector. The maximizer equals p if and only if all p\_i >= 0. Always mu\_i &lt;= max(p\_i, 0), so a vertex with p\_i &lt;= 0 gets no mass. Otherwise the maximizer is the vector p of the network Kron-reduced to the support; deleting vertices with p\_i &lt;= 0 and repeating reaches it in finitely many steps.
   - The work **agrees**
7. Trees: c\_ij R\_ij = 1 on every edge, so p\_i = 1 - deg(i)/2 &lt;= 0 at every interior vertex and all mass sits on leaves, at most 1/2 on each. Some leaves can get zero. A path has 1/2 at each end (P6: S = 1.3875). R8 and K5 are uniform, with S = 0.65625 and 0.16.
   - The work **agrees**
8. Values: M8 equals p = (0.14907, 0.08901, 0.14458, 0.10957, 0.18801, 0.14314, 0.11341, 0.06322), S = 0.307199. T11 has support {6, 8, 10, 11} with masses 0.299616, 0.207774, 0.291075, 0.201536, S = 1.769590. G12 has support {1, 3, 8, 12} with masses 0.128509, 0.130436, 0.343037, 0.398018, S = 0.668982. All agree with the Optimizer sheet to the decimals shown.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
