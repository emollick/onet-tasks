# Prove the index 3 theorem for a paper

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7376

> **O\*NET task:** Conduct research to extend mathematical knowledge in traditional areas, such as algebra, geometry, probability, and logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and prove a formula for how often a power map is multiplicative in certain finite groups, and write it up as the missing section of a paper. |
|:---|:---|
| Employer (invented) | Ochlockonee Algebra, Tallahassee, FL |
| To hand over | Finished paper section, as LaTeX source and PDF |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Armstrong, Red Hills College  
> **To:** Deepa Diaz, Ochlockonee Algebra, Tallahassee <deepa.diaz@ochlockoneealgebra.com>  
> **Cc:** Randy Cruz  
> **Date:** Tuesday, August 18, 2026, 11:52 AM  
> **Subject:** Section 4 for the power maps paper, need it by Wed 26th
>
> Deepa,
>
> Ten minutes between a chairs' meeting and advising, so this is quick. Please put it on the college's research hours with Ochlockonee.
>
> The journal will take the power maps paper if we do index 3. Revision is due Aug 31. Randy and I have the index 2 case and a pile of computed values for index 3, but no theorem, and classes start Monday so neither of us is going to find one. I'd like you to do it.
>
> What I need is Section 4, finished:
>
> - the theorem: a formula for P_m(G) for every finite G with an abelian normal subgroup of index 3 and every m ≥ 1, with a complete proof
> - the corollary the referee wants in 1(b): exactly when P_m(G) = 1, and the largest value below 1 for each m ≥ 2, with groups that attain it, also proved
> - a short table of examples like our Table 1. Check the formula against all of Randy's counts first, please
>
> Send me section4.tex, which I can paste over the stub in power_maps_v3.tex (same macros, notation and style as Section 3, please), and a PDF of the section that I can read on my phone. If you need an extra lemma, put it in Section 4 and leave Sections 1 to 3 alone. I'll do the abstract, the intro and the reply to the referee from what you send. Index 5 and up can wait for another paper.
>
> Attached: the draft (.tex and PDF), the editor's letter with the report, Randy's notes, and his counts (csv).
>
> By end of day Wednesday the 26th, so I have the weekend to fold it in.
>
> Thanks, have to run,  
> Christine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SJGT-2026-0147\_decision\_and\_report.pdf](inputs/SJGT-2026-0147_decision_and_report.pdf) · PDF, 25 KB
- [index3\_counts.csv](inputs/index3_counts.csv) · CSV table, 7 KB
- [index3\_notes\_RC.txt](inputs/index3_notes_RC.txt) · text, 3 KB
- [power\_maps\_v3.pdf](inputs/power_maps_v3.pdf) · PDF, 172 KB
- [power\_maps\_v3.tex](inputs/power_maps_v3.tex) · LaTeX, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [section4.pdf](output/section4.pdf) · PDF, 509 KB
- [section4.tex](output/section4.tex) · LaTeX, 13 KB

section4.pdf (the first 4 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="section4.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="section4.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="section4.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="section4.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> Section 4 is finished, with complete proofs for every finite G with an abelian normal subgroup of index 3 and every m ≥ 1. I'm sending `section4.tex` for pasting and `section4.pdf`, set on small pages for your phone.
>
> **Theorem.** Put k = ⌊m/3⌋ and let t be any element outside A.
> - **m = 3k or 3k+1:** P_m(G) = 1/3 + 2/(3 |[G′,G]^k|).
> - **m = 3k+2:** P_m(G) = 1/9 + 2/(9|G′|) + (|E₊| + |E₋|)/(3|G′|). Put n = (m²−m+1)/3. Then E₊ is the set of c in G′ with cⁿ = 1 and tct⁻¹ = c^(−m), and E₋ is the same with t⁻¹ in place of t.
>
> This explains Randy's "strange" column. The value moves away from the m = 2 value only when n shares a prime with |G′|: 7 at m = 5 and 17, 19 at m = 8, 13 at m = 17. He was right that t³ plays no part.
>
> **Corollary, for 1(b).** The referee was right that no single constant works.
>
> | m ≥ 2 | P_m(G) = 1 exactly when | Largest value below 1 | Attained by |
> |---|---|---|---|
> | 3k or 3k+1 | [G′,G]^k = 1 | 5/9 | C_{3k} ≀ C₃ |
> | 2 | G is abelian | 11/27 | both non-abelian groups of order 27 |
> | 3k+2, m ≥ 5 | G is abelian | 4/9 + 5/(9p), p the least prime dividing n | the non-abelian group of order 3p |
>
> The last bound is 11/21 at m = 5, 9/19 at m = 8 and 17/37 at m = 11. Don't read the maximum off Randy's table: at m = 11 and 14 it has no group that attains it.
>
> **Checks.** The formula matches all 255 of Randy's counts, which I also recounted independently. It also matches direct counts on 22 further cases, with orders up to 2187 and including non-split ones, for m up to at least 20.
>
> **Before you submit**
> - **Compile it once.** I had no LaTeX here. I checked the braces, environments and cross-references in the merged paper, and made the PDF from the same source by another route. Line breaks and the width of Table 2 are untested.
> - **Where to paste.** Replace everything from the Section 4 `\section` line down to just before "Concluding remarks"; my file includes the heading. It needs no new packages or macros, and Sections 1 to 3 are untouched. The one extra lemma is Lemma 4.2.
> - **Section 5 needs one change.** It says you do not know how far P_m(G) is governed by G′ alone "outside the groups considered here". Example 4.5 now shows that G′ alone is not enough in index 3: the two groups C₇²⋊C₃ differ at m = 5. You could write: "In index 3 the action of G on G′ is also needed (Example 4.5); we do not know what determines P_m(G) in general."
> - **Abstract.** "Depends only on m and the derived subgroup" is true for index 2 only. For index 3, add "and the action of G on it".
>
> I haven't logged any time against the college's research hours, so that still needs doing.
>
> Deepa

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The formula matches all 255 of Randy's counts, the proofs hold at every step, and the referee's questions are answered in full. The section uses the paper's own notation and can be pasted straight in.
- **Nothing** (counts). The formula matches all 255 of Randy's counts, and I followed the proofs through without finding a gap. The referee's three index 3 requests are met, and the file is written to paste straight in.
- **Nothing**. The formula matches all 255 of Randy's counts, the proofs hold up line by line, the referee's questions are answered, and the section is ready to paste in, with a readable phone version.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The section gives a correct formula for every case, with a complete proof, sharp upper bounds and groups that attain them. The formula matches all 255 supplied counts, and every table entry checks out. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A correct, fully proved formula for every exponent, in exactly the terms the referee asked for, with a short symmetry argument that halves the casework. | It gives a correct, fully proved index 3 formula and sharp bounds for every m, and the formula matches all of Randy's counts. | It gives a correct, fully proved formula for every case, and it reproduces all 255 of Randy's counted values. |
| What holds it back | It never says outright that the formula was checked against all of Randy's counts, only that the table entries were confirmed. | It never tells Christine that the formula was checked against all 255 of Randy's counts; only the table entries are said to be confirmed. | No cover note tells Christine that all of Randy's counts were checked and matched; she must infer it from a line about the table. |
| Why this grade | The theorem, the sharp maximum for each exponent and the examples are all right and fully proved. The section pastes straight into the paper, and the PDF is sized for a phone. Few professionals would deliver this so cleanly. | The theorem, corollary and table answer every part of the referee's first point, with complete proofs. I ran the formula against all 255 supplied counts and every one agreed. It pastes straight in, and the PDF reads well on a phone. | The theorem, the corollary with sharp bounds for every exponent, and the table are all there and correct. The proofs are short and complete, the style matches the paper, and the PDF is sized for a phone. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The formula, proofs, corollary and table are complete and correct. The formula matches all 255 supplied counts. The section meets the referee's demands and pastes into the draft using the same notation; compiling happens anyway when pasting.
- **Nothing** (counts). The formula is fully proved, matches all 255 supplied counts, and answers every point the referee raised. The section is written to paste straight into the paper, and the phone PDF reads cleanly.
- **Nothing**. The formula and proofs hold up, and the formula matches all 255 supplied counts. Every point the referee raised about index 3 is answered. The file pastes straight into the draft, and compiling it is part of normal assembly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The section delivers the full formula, the corollary and the examples table, with complete and correct proofs. The formula matches all 255 supplied counts, every table entry checks out, and the file compiles cleanly when pasted into the paper. No mistakes were found.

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
| What it does best | A correct, complete and short proof of the full index 3 formula, with the exact largest value below 1 for every m. | A correct, fully proved formula covering every case, with a sharp corollary that explains the odd jumps in the computed values. | It gives a correct, fully proved index 3 formula and sharp bounds for every exponent, and the formula matches all 255 supplied counts. |
| What holds it back | The LaTeX was never compiled, so the author must check line breaks and the wide table herself before submitting. | The source was never compiled in LaTeX, so line breaks and table width are left for Christine to check. | The LaTeX was never compiled, so the PDF comes from another route and Christine must check line breaks and table width herself. |
| Why this grade | It proves everything the referee demanded, explains the puzzling data, matches all the supplied counts and pastes into the paper. It also flags sentences elsewhere that need changing. Only a test compile remains. | The theorem, proofs, corollary and table are complete and hold up when checked. They answer the referee point by point. The note flags needed edits elsewhere in the paper. Only an untested compile and a slightly plain PDF detract. | The new theorem and corollary are right, completely proved and answer every part of the referee's main demand. It is ready to paste in, with useful warnings about other sections. Only a compile check is left. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted P\_m by brute force for all 15 of Randy's groups, m = 1..23: every count matches the csv (255 rows) and Theorem 4.1.
- Brute-force counts on 6 extra groups (C6 wr C3, C37:C3, C61:C3, C91:C3, C49:C3, and a further group of order 81 with t^3 nontrivial), m = 1..23: all match the formula.
- Checked the proof of Lemma 4.2 (a), (b), (c) line by line, including the exponent identities and k = 0: correct.
- Checked the proof of Theorem 4.1: the permutation theta, the coset orbits, the cube formula, both cases, and which of E+ and E- goes with N01 and N02: correct.
- Checked Corollary 4.4: index at least 3 argument, 5/9 with C\_{3k} wr C\_3, 11/27, 4/9 + 5/(9p), and existence of the order 3p group: correct. The values were also attained in direct counts (m = 5, 6, 7, 8, 11, 14, 17).
- Checked the listed maxima 11/21, 9/19, 17/37, 83/183, 11/21 and the condition m = 5 or 17 mod 21: correct.
- Checked Table 2 entries against the csv and my own counts: all correct.
- Pasted section4.tex over the stub and compiled with pdflatex: no errors, undefined references or overfull boxes. Numbering agrees with the PDF and the message.
- Looked at all 8 PDF pages: readable, nothing overlapping or missing, and they match the tex.
- Checked the message's statements on the formula, corollary, Randy's jumps, Section 5 and the abstract: consistent with the files.

Inspector 2:

- Worked through the proofs of Lemma 4.2, Theorem 4.1 and Corollary 4.4 line by line, including the exponent identities, the k=0 cases and the order-3 permutation theta: no gap or error found
- Coded the formula and compared it with all 255 rows of index3\_counts.csv (pairs, P\_m, |G'|): 255 match, 0 mismatches
- Brute-force pair counts of my own for A4, C7:C3, C2^2:C9, C7:C9, C37:C3, C61:C3 and a non-split group with A = C2^2 x C9, at m = 2, 3, 5, 8, 11, 14, 17, 20: all agree with the formula
- Brute-force count for C6 wr C3 (order 648) at m = 6 and 7: 5/9 both times, as the corollary says; the formula also gives 5/9 for C9 wr C3 at m = 9
- Recomputed the largest values below 1: 11/27 (m=2), 11/21, 9/19, 17/37, 83/183, 11/21 for m = 5, 8, 11, 14, 17, with p = 7, 19, 37, 61, 7, and the condition m = 5 or 17 mod 21: all correct
- Recomputed every entry of Table 2, including |G'| and |[G',G]|: all correct
- Pasted section4.tex over the stub in power\_maps\_v3.tex and compiled with pdflatex: no errors, undefined references or overfull boxes; Table 2 fits the text width
- Compared theorem, lemma, equation and table numbers in section4.pdf with the compiled merged paper: they match (Theorem 4.1 to Example 4.5, equations 5 to 11, Table 2)
- Looked at all 8 PDF pages: legible, nothing clipped or overlapping, content matches the .tex
- Checked the brief and referee points 1(a) to 1(c): theorem for all m >= 1 covering split and non-split groups, corollary with attaining groups, and table are all present
- Checked the mathematical claims in message.md (formula, corollary table, m = 11 and 14 remark, Section 5 and abstract advice) against the section and the csv: consistent

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Setup: let s be conjugation by t on A (t generates G/A). G' = (1-s)A and 1+s+s^2 kills G', so G' is a finite module over Z[w], w a primitive cube root of unity, with w acting as s. Write m = 3q + r, 0 &lt;= r &lt;= 2. Equivalent forms of everything below are fine.
   - The work **agrees**
2. Theorem, r = 0 or 1: P\_m(G) = 1/3 + 2/(3 |q(1-w)G'|). In multiplicative terms the subgroup is {[c,t]^q : c in G'}. The pairs in A x A and the pairs with both entries in the same nontrivial coset of A (3 of 9 coset pairs) always satisfy the identity; the other 6 coset pairs each contribute 1/|q(1-w)G'|.
   - The work **agrees**
3. Theorem, r = 2: P\_m(G) = (1/9)(1 + 2/|G'| + 3/|alpha G'| + 3/|alphabar G'|), alpha = 1 + q(2+w) = (2q+1) + q w, alphabar its conjugate, both of norm 3q^2+3q+1 = (q+1)^3 - q^3. At q = 0 (m = 2) it is the known 1/9 + 8/(9|G'|). alpha and alphabar are coprime, and if gcd(|G'|, 3q^2+3q+1) = 1 the value is the m = 2 value. t^3 plays no role, so split and non-split cases agree.
   - The work **agrees**
4. When P\_m(G) = 1: for m = 0 or 1 mod 3, exactly when q(1-w)G' = 0, i.e. [c,t]^q = 1 for all c in G'; for m = 2 mod 3, exactly when G is abelian.
   - The work **agrees**
5. Largest value below 1 for m = 0 or 1 mod 3, m >= 3: 5/9, since a nonzero finite Z[w]-module has order at least 3. Attained when |q(1-w)G'| = 3, e.g. A = Z[w]/(q(1-w)^3) with t acting as w and G = A:C3 (for m = 3, 4 this includes C3 wr C3, which the counts confirm).
   - The work **agrees**
6. Largest value below 1 for m = 2: 11/27, attained by either nonabelian group of order 27 (|G'| = 3). For m = 3q+2 with q >= 1: (4p+5)/(9p) = 4/9 + 5/(9p), where p is the smallest prime factor of 3q^2+3q+1 (always p = 1 mod 3), attained by the Frobenius group C\_p:C\_3. Examples: m=5: 11/21 (p=7); m=8: 9/19 (p=19); m=11: 17/37; m=14: 83/183 (p=61); m=17: 11/21 (p=7). So no value over this residue class exceeds 11/21.
   - The work **agrees**
7. Agreement with data: the formula reproduces all 255 rows of index3\_counts.csv. Spot values: A4 m=3: 1/2, m=5: 1/3, m=6: 1; C7:C3 m=2: 5/21, m=3: 3/7, m=5: 11/21; C13:C3 m=17: 19/39; C19:C3 m=8: 9/19; C7^2:C3 (a) m=5: 67/147, (b) m=5: 31/147; C9^2:C3 m=9: 1.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [7376-everyday](../../../../grader-tests/7376-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
