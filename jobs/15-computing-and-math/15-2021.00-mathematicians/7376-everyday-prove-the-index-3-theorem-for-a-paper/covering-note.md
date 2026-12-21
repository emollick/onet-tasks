Christine,

Section 4 is finished, with complete proofs for every finite G with an abelian normal subgroup of index 3 and every m ≥ 1. I'm sending `section4.tex` for pasting and `section4.pdf`, set on small pages for your phone.

**Theorem.** Put k = ⌊m/3⌋ and let t be any element outside A.
- **m = 3k or 3k+1:** P_m(G) = 1/3 + 2/(3 |[G′,G]^k|).
- **m = 3k+2:** P_m(G) = 1/9 + 2/(9|G′|) + (|E₊| + |E₋|)/(3|G′|). Put n = (m²−m+1)/3. Then E₊ is the set of c in G′ with cⁿ = 1 and tct⁻¹ = c^(−m), and E₋ is the same with t⁻¹ in place of t.

This explains Randy's "strange" column. The value moves away from the m = 2 value only when n shares a prime with |G′|: 7 at m = 5 and 17, 19 at m = 8, 13 at m = 17. He was right that t³ plays no part.

**Corollary, for 1(b).** The referee was right that no single constant works.

| m ≥ 2 | P_m(G) = 1 exactly when | Largest value below 1 | Attained by |
|---|---|---|---|
| 3k or 3k+1 | [G′,G]^k = 1 | 5/9 | C_{3k} ≀ C₃ |
| 2 | G is abelian | 11/27 | both non-abelian groups of order 27 |
| 3k+2, m ≥ 5 | G is abelian | 4/9 + 5/(9p), p the least prime dividing n | the non-abelian group of order 3p |

The last bound is 11/21 at m = 5, 9/19 at m = 8 and 17/37 at m = 11. Don't read the maximum off Randy's table: at m = 11 and 14 it has no group that attains it.

**Checks.** The formula matches all 255 of Randy's counts, which I also recounted independently. It also matches direct counts on 22 further cases, with orders up to 2187 and including non-split ones, for m up to at least 20.

**Before you submit**
- **Compile it once.** I had no LaTeX here. I checked the braces, environments and cross-references in the merged paper, and made the PDF from the same source by another route. Line breaks and the width of Table 2 are untested.
- **Where to paste.** Replace everything from the Section 4 `\section` line down to just before "Concluding remarks"; my file includes the heading. It needs no new packages or macros, and Sections 1 to 3 are untouched. The one extra lemma is Lemma 4.2.
- **Section 5 needs one change.** It says you do not know how far P_m(G) is governed by G′ alone "outside the groups considered here". Example 4.5 now shows that G′ alone is not enough in index 3: the two groups C₇²⋊C₃ differ at m = 5. You could write: "In index 3 the action of G on G′ is also needed (Example 4.5); we do not know what determines P_m(G) in general."
- **Abstract.** "Depends only on m and the derived subgroup" is true for index 2 only. For index 3, add "and the action of G on it".

I haven't logged any time against the college's research hours, so that still needs doing.

Deepa
