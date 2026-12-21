Christine,

Section 4 is finished: `section4.tex` to paste in, and `section4.pdf` set on small pages for your phone. The theorem and corollary are both fully proved. The formula matches all 255 of Randy's counts, and I also recounted those pairs independently.

**Theorem.** Let k = ⌊m/3⌋, and let t be any element outside A.
- **m = 3k or 3k+1:** P_m(G) = 1/3 + 2/(3·|[G′,G]^k|).
- **m = 3k+2:** P_m(G) = (1/9)·(1 + 2/|G′| + 3/|α_k(G′)| + 3/|β_k(G′)|), where α_k(c) = c[c,t]^k and β_k(c) = c[c,t⁻¹]^k.

Split and non-split extensions are both covered, since t³ drops out. Randy's jumps at m = 5, 8 and 17 are the cases where α_k or β_k fails to be injective on G′.

**Corollary, for referee's point 1(b)**

| m | P_m(G) = 1 exactly when | Largest value below 1 | Attained by |
|---|---|---|---|
| 3k or 3k+1, k ≥ 1 | [G′,G]^k = 1 | 5/9 | C_{3k} ≀ C_3 |
| 2 | G is abelian | 11/27 | both non-abelian groups of order 27 |
| 3k+2, k ≥ 1 | G is abelian | (4p+5)/(9p) | the non-abelian group of order 3p |

Here p is the smallest prime factor of (m²−m+1)/3. The referee was right that no single constant works: the value is 11/21 at m = 5, 9/19 at m = 8 and 17/37 at m = 11.

**When you paste it in**
- Replace the whole stub, including its `\section` line, because my file has its own. It needs no new macros or packages.
- **Please compile it once before you submit.** I had no LaTeX here, so the PDF was made another way. I checked the labels, references and environments by script, but not line breaks. The PDF's numbering is what I expect in the paper: Theorem 4.1, Table 2, equations from (5).
- I added one lemma (4.2), and a remark (4.5) on Randy's two groups of order 147. They have isomorphic G′ but different P_5, so G′ alone does not determine P_m.

**Outside Section 4, for you to change**
- **Section 5:** "We do not know how far P_m(G) is governed by G′ alone outside the groups considered here" needs rewording, since Remark 4.5 shows G′ alone is not enough at index 3.
- **Abstract:** "depends only on m and the derived subgroup" should be clearly limited to index 2.

I haven't searched the literature for earlier index 3 results, so please keep any claim of novelty in the intro cautious.

Deepa
