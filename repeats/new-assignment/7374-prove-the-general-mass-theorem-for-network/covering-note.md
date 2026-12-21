Ingrid,

Sections 3 and 4 are finished, with full proofs: a 10-page PDF and the .tex source to paste over the two empty headings. **I had no LaTeX on this machine**, so the PDF was typeset another way from the same source. I checked the source for balanced environments, resolved references and use of your macros only. Please compile once after pasting.

**Section 3**
- **Main theorem:** for any masses, zeros included, |μ| S(μ) = Σ_{i<j} μ_i μ_j R_ij. The four rows of Table 1 follow from it.
- **Additive index:** Kf⁺ = (n+|s|) S(**1**+s) − n S(**1**) − |s| S(s). It uses eigenvalues only and reproduces Wei's values on all six networks.
- **Wei's inequality:** it always holds. The difference is dᵀL⁺d with d = **1**/n − s/|s|, so equality holds exactly when all strengths are equal. This is the case for R8 and K5 only.

**Section 4**
- **Best placement and test:** there is exactly one. μ is best if and only if (Rμ)_i ≤ 2S(μ) at every vertex.
- **Direct formula:** μ_i = 1 − ½ Σ_j c_ij R_ij is the best placement exactly when no sum Σ_j c_ij R_ij exceeds 2. M8, R8, K5 and P6 qualify; T11 and G12 do not.
- **Zeros:** a vertex whose sum is 2 or more gets nothing, and this includes every cut vertex. Removing such vertices and recomputing on the reduced network can remove others. This always ends at the best placement, after two rounds for T11 and G12.
- **Trees:** only leaves can carry mass. On a path each end gets ½; on any other tree at least three leaves get mass. T11's leaves 1 and 9 get nothing because their edges have too little resistance.
- **Against Wei's search:** my values for T11, M8 and G12 agree with his in every decimal he reports.

| | T11 | M8 | G12 |
|---|---|---|---|
| Largest S, from the theorem | 1.769590 | 0.307199 | 0.668982 |
| Largest S, Wei | 1.76959 | 0.3072 | 0.66898 |

**For you to do**
1. Change "none that we have" in the last row of Table 1 to point to Corollary 3.4.
2. Check the literature before claiming novelty. I had no access to it, so these are from memory:
   - Devriendt, Martin-Gutierrez and Lambiotte, "Variance and covariance of distributions on graphs" (SIAM Review, 2022), seems to treat the same maximization and may overlap much of Section 4.
   - Devriendt and Lambiotte on resistance curvature use the numbers 1 − ½ Σ_j c_ij R_ij.
   - Fiedler's *Matrices and Graphs in Geometry* has the identity in Lemma 4.2(b).
   - Wang, Dubbeldam and Van Mieghem relate Kemeny's constant to effective resistance.

   I cite none of these in the text.

Files are in output/:
- sections_3_4.pdf
- sections_3_4.tex
