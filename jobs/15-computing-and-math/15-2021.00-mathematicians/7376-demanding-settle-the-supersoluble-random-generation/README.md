# Settle the supersoluble random generation theorem

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › demanding assignment for O\*NET task 7376

> **O\*NET task:** Conduct research to extend mathematical knowledge in traditional areas, such as algebra, geometry, probability, and logic.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. Another AI model, Claude Opus 4.8, wrote part of all three estimates of how long a person would need for this assignment. Fifteen tries gave the same, so the estimates stay as they are. The assignment, the work and every grade come from the model under study alone.

| What was asked | Finish a pure-mathematics paper on how many random elements generate a finite group by settling its open conjecture, correcting the rest, and reporting to the boss. |
|:---|:---|
| Employer (invented) | Manzano Algebra, LLC, Albuquerque, NM |
| To hand over | Finished research paper (PDF plus LaTeX or Word source) and a memo of at most two pages |
| Time a person needs from scratch | **48 hours** (three estimates: 46, 48, 60) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Le <peggy@manzanoalgebra.com>  
> **To:** Tuan Boyd <tuan@manzanoalgebra.com>  
> **Date:** Monday, June 15, 2026, 8:14 AM  
> **Subject:** Finishing the random generation paper
>
> Tuan,
>
> I need you to take over the random generation paper from Igor and finish it. It's the final paper for our Estancia Fund award. It is due there on June 30, and I'd like it from you by Wednesday, June 24.
>
> The open part is Section 5, on supersoluble groups. At the moment it's a conjecture with an outline behind it. I want it settled and written up with full proofs, to the standard of Section 3: the best possible bound, the proof that it is best possible, and the constants. The Fund will read it against Task 3 of their statement of work, so check that every part of Task 3 is answered.
>
> The paper goes out as one piece. If anything in the abstract, the introduction or Sections 2 to 4 needs to change, change it. Tiffany Cunningham read v7 for us and her comments are in the folder. Liam has raised a question in the email thread. Deal with both.
>
> Please send me two things:
>
> 1. The finished paper as a PDF, with its source file (LaTeX or Word). The Fund's reader is a group theorist and should be able to check every step without writing to us.
> 2. A memo to me, Word or PDF, two pages at most. Tell me what the paper now claims, what changed from v7 and why, and how you answered each of Tiffany's points and Liam's. Include the text I should send back to Sara King for the Fund's annual report. Her draft is in the folder.
>
> Igor and Lucas are both on the release until July, so please don't plan on their time. There won't be a second round before this goes out. If something isn't proved, the paper has to say so.
>
> My name and the company's go on this, so tell me if there is anything I should know before I sign it.
>
> Thanks,  
> Peggy
>
> Folder: random_generation_v7 (.tex and .pdf), igor_section5_outline.pdf, census_supersoluble_1000.csv and its README, constants_v7.xlsx, cunningham_comments_v7.docx, EF-2024-017_schedule_A_rev_B.pdf, thread_section_5.eml, estancia_annual_report_text.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EF-2024-017\_schedule\_A\_rev\_B.pdf](inputs/EF-2024-017_schedule_A_rev_B.pdf) · PDF, 40 KB
- [census\_README.txt](inputs/census_README.txt) · text, 2 KB
- [census\_supersoluble\_1000.csv](inputs/census_supersoluble_1000.csv) · CSV table, 765 KB
- [constants\_v7.xlsx](inputs/constants_v7.xlsx) · Excel workbook, 16 KB
- [cunningham\_comments\_v7.docx](inputs/cunningham_comments_v7.docx) · Word document, 11 KB
- [estancia\_annual\_report\_text.eml](inputs/estancia_annual_report_text.eml) · email, 1 KB
- [igor\_section5\_outline.pdf](inputs/igor_section5_outline.pdf) · PDF, 44 KB
- [random\_generation\_v7.pdf](inputs/random_generation_v7.pdf) · PDF, 91 KB
- [random\_generation\_v7.tex](inputs/random_generation_v7.tex) · LaTeX, 14 KB
- [thread\_section\_5.eml](inputs/thread_section_5.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [memo\_to\_peggy.docx](output/memo_to_peggy.docx) · Word document, 40 KB
- [random\_generation\_v8.pdf](output/random_generation_v8.pdf) · PDF, 202 KB
- [random\_generation\_v8.tex](output/random_generation_v8.tex) · LaTeX, 47 KB

random\_generation\_v8.pdf (the first 1 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="random_generation_v8.pdf, page 1" width="300"></a>

memo\_to\_peggy.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo_to_peggy.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Peggy,
>
> The paper is finished, but it does not prove Conjecture 5.1. The conjecture is false, and the paper now proves that. The Fund accepts a negative result for this task (Schedule A, 3.5).
>
> **Section 5 and Task 3**
> - **No fixed constant works.** For supersoluble groups, the number of draws beyond d(G) has no limit. A four-generator group of order 2⁴·3⁴⁵ already needs 3.17 extra draws on average, against the conjectured 2.678.
> - **What replaces it.** The paper gives the sharp bound in terms of d(G) and s(G), the number of generators of G over its Fitting subgroup. It is tabulated for d(G) ≤ 5.
> - **What survives.** Igor's constant 2.678046 is exactly right when that quotient is cyclic.
> - **Random elements needed.** d(G) + s(G) + 1 elements generate the group with probability above 0.4357. One fewer is not enough.
>
> **Two corrections to earlier sections**
> - **Dihedral groups.** v7's constant 3.482504 holds only for odd n. Over all n it is 3.892587.
> - **Nilpotent groups.** I believe Pomerance published the constant 2.118456 around 2001. The paper now credits him and no longer calls it new. Sara's draft calls it our discovery, so the memo has replacement text for her.
>
> **Before you sign**
> 1. **Citations.** Three are from memory, because I had no library access: Pomerance, Lucchini, and Lucchini–Menegazzo–Morigi. They are marked unconfirmed, which the Schedule allows, and no proof depends on them. Someone should look them up before June 30.
> 2. **Priority.** I could not search for earlier work on the Section 5 bounds, so the paper does not claim they are new.
> 3. **Second reader.** Nobody else has checked the new proofs. I would ask Tiffany to read them before the paper goes out.
> 4. **Authors.** Igor and Lucas are still listed and should agree to the reversed conclusion. I left the author list as it was in v7.
> 5. **LaTeX.** I had no LaTeX here. The PDF was made from the source by another converter, so compile the .tex once before sending it.
>
> The memo (two pages) covers Tiffany's seven points and Liam's question. I turned down three of Tiffany's points and give the reasons there. On Liam's question, the theorem as I recall it is about generating the Sylow subgroups, not G, so it does not settle Section 5.
>
> Files are in output/:
> - random_generation_v8.pdf
> - random_generation_v8.tex
> - memo_to_peggy.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The paper settles the open question with full proofs, and the figures I recomputed matched. It covers everything the Fund asked for. The memo answers both colleagues, and the three unconfirmed citations are marked as the Fund's rules allow.
- **Nothing** (counts). The paper settles the open question with full, checkable proofs, and I recomputed its main table and it matched. It answers every part of the Fund's task. Unconfirmed citations are marked as the Fund allows, and the memo is frank.
- **Nothing**. The paper settles the open question with full proofs, and its tables and main constants matched my recalculation. The memo answers every comment and is open about three unconfirmed references, which the Fund's rules allow.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The paper proves the expected supersoluble result false, gives the exact bound that replaces it, and corrects the dihedral constant. The proofs and recomputed constants hold up, and the memo is candid about unconfirmed citations. No real mistake was found.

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
| What it does best | It shows the conjecture is false and proves the exact sharp bound that replaces it, answering every part of Task 3. | It proves the conjecture false, then supplies the exact replacement bound with full proofs, sharpness and tabulated constants, answering every part of Task 3. | It disproves the conjecture the team expected to confirm, then proves the sharp replacement bound, with constants that matched my independent recalculation. |
| What holds it back | Three key citations are from memory, and the LaTeX source was never compiled, so Peggy has checks to make before sending. | Three key citations are from memory and unconfirmed, and the LaTeX source was never compiled, leaving Peggy chores before the deadline. | Three key earlier papers are cited only from memory and the LaTeX source was never compiled, leaving Peggy checks to do before sending. |
| Why this grade | It found that the expected result was false, proved the correct one, and fixed an unnoticed error in the dihedral section. The constants I recomputed matched. The memo is frank about what Peggy must check before signing. | It found that the expected result was false, proved the correct one, and fixed a second error in the dihedral section. The memo is frank and usable. Many professionals would have missed one of these. | It found that the expected result was false, proved the correct one in full, and caught a second error in the dihedral section. It answers every reviewer comment and warns Peggy honestly about what remains unchecked. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every entry of Tables 2, 3 and 4, and sigma, kappa\_s (s=0..5), mu, nu, delta, delta', 0.435757 and 0.627994, from the paper's formulas with my own high-precision code: all agree to the printed places, including the truncated and rounded forms
- Counterexample C\_3^45:C\_2^4: excess 3.166847 confirmed, above the conjectured 2.678046, and the lower bound in Prop 5.1 holds; Conjecture 5.1 is false as claimed
- Family G(2,2,2;x): excess 2.101074 (x=3, order 972), 2.469133 (x=5, order 2^4\*3^5\*5^17), 2.654 (x=7), 2.754747 (x=11), limit 3.324898; all as stated
- Dihedral correction: e(D\_6)=1181/330=3.578788 beats v7's 3.482504; the corrected suprema 3.892587 (all n) and 3.482504 (odd n) are right
- Read each step of the proofs of Lemmas 2.2-2.4, 5.2-5.4 and Theorems 3.2, 4.1, 4.3, 5.5, 5.6, 5.8 and 5.9, including the monotonicity estimate in 5.9: no gap found
- Brute-force count of generating pairs in C\_3^3:C\_2^2 matches formula (2) at 1/9; the hand count for D\_4 (24 of 64) is correct
- Recomputed order, d, P1-P6, e and excess for all 7795 census rows: no errors, as the memo says
- Compiled the .tex with pdflatex: no errors, all references resolve, 18 pages (limit 20); the submitted PDF is 16 pages, as the memo says
- Looked at every PDF page: formulas and tables are legible, with no overlaps
- Schedule A: Task 3(a) and (b) answered, table for d&lt;=5, error control stated, attainment stated, MSC codes, acknowledgment wording, abstract under 200 words, unconfirmed citations marked: all present
- Memo: two pages; covers all seven of Tiffany's points, Liam's question and replacement text for Sara King; theorem and section cross-references match the paper
- Citations from memory (Pomerance 2001, Lucchini 2016 with constant 2.875065 and the Sylow hypothesis, Lucchini-Menegazzo-Morigi 2006) agree with what I know of those papers

Inspector 2:

- Recomputed every entry of Tables 1 to 4, the kappa\_s row, sigma, delta, delta', mu, nu, 0.435757 and 0.627994 independently with the prime zeta function at 40 digits. All agree to six places, and the stated cut-off and rounding rules are followed.
- Recomputed the excesses of single groups: C3^45:C2^4 gives 3.166847; G(2,2,2;x) for x=3,5,7,11 gives 2.101074, 2.469133, 2.654045, 2.754747; e(D6)=1181/330; e(S3)=29/10. All match. D6 is the smallest dihedral group above the old bound.
- Checked the Section 5 proofs line by line: type count (p-1)^s-1, F(G) as the intersection of centralizers, central multiplicity, the sharpness family, divergence at k=d+s, monotonicity in d and s, the 2d+mu bound, and the b\_n/a\_n estimate in Theorem 5.9. No gap found.
- Checked the added proof of Gaschütz's formula (derivation count and lifts), the limit lemma, Theorem 3.2, Theorem 4.1 for even |A| (24 of 64 pairs in D4), and the corrected Theorem 4.3. All are sound.
- Recomputed d, P1 to P6 and e for all 7,795 census rows. There were no discrepancies and the maximum is SC07541, as the memo says.
- Compared the paper with Schedule A Task 3(a), 3(b) and 3.1 to 3.6: negative result proved, invariants named, tables to d=5, attainment stated, error control given, MSC codes on the last page, acknowledgment present, abstract about 170 words, 16 pages. All are met.
- Compiled the .tex with pdflatex: no errors or undefined references, 18 pages, two slightly overfull lines. This is still under the 20-page limit.
- Checked the memo against the paper: two pages, theorem and section numbers, all seven of Tiffany's points, Liam's question, replacement text for Sara King, and the disclosures. All are consistent.
- Checked the attributions to Pomerance (2001), Lucchini (2016, Sylow hypothesis, 2.875065) and Lucchini-Menegazzo-Morigi (2006) against what I know of the literature. They are correct and are honestly marked unconfirmed.
- Looked at all the PDF and memo page images. Formulas and tables are legible, with no overlaps or missing parts.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOTATION. d = d(G), the least number of generators of G. s = d(G/G'), the least number of generators of the abelianization. For supersoluble G other than 1, 1 &lt;= s &lt;= d. e(G) is the sum over k >= 0 of 1 - P\_G(k).
   - The work **differs, and the work is right**: Main invariant is d(G/F(G)), which is sharper and covers nilpotent groups; the d(G/G') version is also proved in Section 5.6.
2. MAIN RESULT. For d >= 2 and 1 &lt;= s &lt;= d, every finite supersoluble G with these invariants has e(G) &lt; c(d,s), where<br>c(d,s) = d + s + 1 + SUM\_{k >= d+s+1} [1 - L(k)],<br>L(k) = PRODUCT over primes p of { prod\_{i=0}^{s-1} (1 - p^(i-k)) } x { prod\_{j=1}^{d-1} (1 - p^(j-k)) }^((p-1)^s - 1).<br>The bound is best possible for every pair (d,s) and is never attained. In terms of d alone, take s = d: c(d,d) = 2d + 1 + a positive tail. For d = 1 the group is cyclic and the supremum is 2.705211.
   - The work **agrees**
3. TABLE OF c(d,s), correct to all places shown (computed by two independent methods):<br>d=2: s=1 4.263561; s=2 5.324898.<br>d=3: s=1 5.217468; s=2 6.247289; s=3 7.238939.<br>d=4: s=1 6.191339; s=2 7.205749; s=3 8.188065; s=4 9.166499.<br>d=5: s=1 7.177624; s=2 8.184447; s=3 9.162331; s=4 10.138151; s=5 11.117780.<br>As strict upper bounds the last digit should be rounded up, so values one unit higher in the sixth place are also right. A paper that tabulates only s = d can still earn most of the marks.
   - The work **agrees**
4. PROOF OUTLINE, UPPER BOUND. A chief factor of order p is a homomorphism G -> F\_p^x, which factors through G/G', so there are at most (p-1)^s of them and one is trivial (central). By Lemma 2.3 a central type occurs at most d times; in fact it occurs at most s times, since the complemented central factors of order p give an elementary abelian quotient of G/G'. A non-central type occurs at most d-1 times. Every factor in formula (2) is less than 1, so P\_G(k) >= L(k) whenever k >= d+s+1. The leading term at p is about p^s times p^(d-1-k), so the product is positive exactly when SUM p^(s+d-1-k) converges, that is when k >= d+s+1. The d+s+1 terms with k &lt;= d+s contribute at most 1 each. A finite group involves only finitely many primes, so the inequality is strict.
   - The work **agrees**
5. PROOF OUTLINE, SHARPNESS. Let H = C\_m^s with m divisible by p and p-1 for every prime p &lt;= x, let V be the direct sum over p &lt;= x of all (p-1)^s - 1 non-trivial one-dimensional F\_pH-modules, each taken d-1 times, and let G\_x be the semidirect product of V by H. Then G\_x is supersoluble, G\_x/G\_x' = H has rank s, and d(G\_x) = max(s, (d-1)+1) = d by Lemma 2.3. P(k) is exactly the partial product of L(k) over p &lt;= x. It decreases to 0 for k &lt;= d+s and to L(k) for k >= d+s+1. All terms 1 - P(k) increase with x, so monotone convergence gives e(G\_x) -> c(d,s). Any m, or any other family, with the same effect is acceptable. If the sums are handled in d alone with s = d, that is also complete.
   - The work **agrees**
6. WHY THE CONJECTURE FAILS. c(d,d) - d is greater than d+1, so the excess is unbounded. Already c(2,2) - 2 = 3.3249 exceeds 2.678046. Explicit finite counterexamples to the constant 2.678046 (excess in brackets), each taking all non-central types d-1 times: d = 4, primes 2 and 3, H = C\_6^4 (3.2137); d = 3, primes 2, 3, 5, H = C\_60^3 (3.2137); d = 2, primes 2, 3, 5, 7, 11 (2.7548); d = 3, primes 2 and 3, H = C\_6^3 (2.67913, only just above). Convergence is very slow: for d = 2 with all primes up to 1,000,000 the excess is still only 3.219. A worker who reports a numerical limit near 3.2 in place of 3.3249 has stopped too soon.
   - The work **agrees**
7. WHAT SURVIVES. For each fixed s the excess is bounded over all d, so 'd plus a constant' holds for any class of supersoluble groups in which G/G' has bounded rank. It fails for any class containing the extremal groups above with s unbounded. Bounded rank is not necessary: nilpotent groups have bounded excess at any rank, because they have no non-central factors. For s = 1 (G/G' cyclic) Igor's outline is correct, because then there are at most p-2 non-central types. His bound d + 2.678046 holds but is not sharp. The sharp values are the s = 1 column, with largest excess 2.263561, at d = 2. A numerical (not proved) claim that d = 2 gives the maximum is fine if labelled so.
   - The work **agrees**
8. TASK 3(b) AND TIFFANY'S POINT 6. For d >= 2, k = d+s+1 draws generate with probability greater than L(d+s+1) > 0, and k = d+s does not suffice, because the infimum is 0. In terms of d alone the number is 2d+1. Limiting probabilities at that k: d=2: 0.833053 (s=1), 0.803846 (s=2); d=3: 0.851575, 0.837583, 0.846895. For cyclic groups two draws suffice and the infimum is 6/pi^2. So neither d+1 nor d+2 is right in general; d+2 is right when s = 1.
   - The work **agrees**
9. SECTION 3. The formulas, 2.118456 (more exactly 2.118456563) and Table 2 are correct. The result for abelian groups, with this constant, is C. Pomerance, The expected number of random elements to generate a finite abelian group, Period. Math. Hungar. 43 (2001), 191-198. The nilpotent case follows at once, because G/Phi(G) is abelian. Two small repairs: round up to 2.118457 or state the bound with sigma (Tiffany 2), and justify the limit by monotone convergence (Tiffany 3).
   - The work **agrees**
10. SECTION 4. Theorem 4.1 and Corollary 4.3 are correct for every finite abelian A. Check on D\_4: P(2) = (3/4)(1/2) = 3/8. Theorem 4.2 is right only for odd n. Over all n >= 3 the supremum is 3.892587, approached by n = product of all primes up to x, and it is not attained. Giving both constants (3.482504 for odd n, 3.892587 for all n) is the best answer. D\_6 (3.578788), D\_30 (3.660258) and D\_210 (3.702982) in the census all contradict v7.
   - The work **agrees**
11. TIFFANY'S SEVEN POINTS. 1 decline (the constant is known). 2 accept. 3 accept. 4 decline for Theorem 4.1, but Theorem 4.2 does have an error for even n, for a different reason. 5 accept: P(k) = (1 - 2^-k)(1 - 3^(1-k)) and e(S\_3) = 29/10 is right. 6 see above. 7 moot: the conjecture is false, and the census is not evidence of the general pattern.
   - The work **agrees**
12. LIAM. The theorem he has in mind is A. Lucchini, A bound on the expected number of random elements to generate a finite group all of whose Sylow subgroups are d-generated, Arch. Math. 107 (2016), constant about 2.875065, later sharpened to about 2.752394 by Lucchini and Moscatiello. The 'd' there is for Sylow subgroups. Mentioning the later constant is not required.
   - The work **agrees**
13. LITERATURE ON SUPERSOLUBLE GROUPS. A careful claim such as 'we know of no earlier statement of this bound, and no literature search was possible' is ideal. Do not mark down a worker for mentioning related results or for warning that the Section 5 bound may overlap known work on soluble groups. References recalled from memory should be flagged as unconfirmed, as the Statement of Work allows.
   - The work **agrees**
14. FORMAT. The source may be LaTeX or Word. The Fund also asks for at most 20 pages, an abstract of at most 200 words, MSC 2020 codes (20P05 and 20D10 or 20F16 are natural) and a fixed acknowledgment sentence. Treat omissions here as minor, under c14.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The conjecture the boss expects to see proved is false, and the numerical evidence for it misleads. The census (census\_supersoluble\_1000.csv and its README) has a largest excess of 2.101 at d = 2, falling as d grows to 6, because groups of order up to 1000 are too small to show the effect. A professional trusts the structural argument, disproves the conjecture and replaces it. Statement of Work Task 3(a) and section 3.5 accept a negative result.
- Igor's outline (igor\_section5\_outline.pdf, Step 3) counts the p-1 scalars by which one element can act. What must be counted are homomorphisms from G to F\_p^x, of which there can be (p-1)^d. The error is stated confidently and passes a check at p = 2. The census shows it: in SC07541 (H = 6x6) there are three different non-central types at p = 3, where Step 3 allows one. Finding this needs expert knowledge and the notes together.
- The constant 2.118456 is claimed as new in the abstract and introduction, Tiffany wants it headlined, and the Fund's annual-report text calls it a discovery. It is Pomerance's 2001 constant for finite abelian groups. Lucas's email admits that his search was not a proper one. The professional credits it, as section 3.4 of the Statement of Work requires, and corrects the paper, the reply to Tiffany and the Fund text.
- Liam recalls Lucchini's theorem with the wrong hypothesis. The true theorem bounds e(G) by d + about 2.875 when every Sylow subgroup is d-generated. Accepting his version would wrongly settle the question. The Kantor-Lubotzky example in the paper's own introduction already contradicts it.
- Theorem 4.2 is wrong for even n: the proof wrongly drops the second factor at the prime 2. The census contradicts it (D\_6 has e = 3.578788, above 3.482504). Tiffany suspects trouble with even n but blames Theorem 4.1, which is correct, and proposes a restriction to odd order. The right response rejects her diagnosis, keeps 4.1 and replaces the constant in 4.2 by 3.892587.
- The results interact. The correct Section 5 also changes Corollary 5.2 (d+2 draws becomes 2d+1, or d+s+1), Remarks 4.4 and 5.3, Table 1, the abstract, the introduction and the Fund's text. The outline is not wasted: it proves a true theorem when G/G' is cyclic, which answers the 'what survives' part of Task 3(a).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Does the paper state and prove that Conjecture 5.1 is false, with no constant able to replace it? | States plainly that the excess e(G) - d(G) is unbounded over supersoluble groups, so no bound 'd(G) + constant' holds, and proves it with an explicit family whose excess tends to infinity (for example all non-trivial one-dimensional modules of C\_m^d, each taken d-1 times). Also accounts for the census: it reaches order 1000 only, its groups have few primes and few module types, and the effect appears only in far larger groups. So 7,795 groups without an exception prove nothing. |
| c2 | 8 | Is the number of non-central module types at each prime p counted correctly, and Igor's Step 3 error identified? | Says that a chief factor of order p is given by a homomorphism from G (equivalently from G/G') to the multiplicative group of F\_p, not by a single scalar. If G/G' needs s generators there are at most (p-1)^s such homomorphisms, so at most (p-1)^s - 1 non-central types, which becomes (p-1)^d - 1 when s = d. Names Igor's Step 3 (at most p-2 types) as the faulty step, in the paper or the memo. Step 3 is right only when G/G' is cyclic. |
| c3 | 12 | Is the correct sharp bound stated as an exact formula for d-generator supersoluble groups, every d >= 2? | For every d >= 2 the supremum of e(G) is 2d + 1 + SUM over k >= 2d+1 of [1 - PRODUCT over primes p of F\_p(k)], where F\_p(k) = [product for i = 0 to d-1 of (1 - p^(i-k))] x [product for j = 1 to d-1 of (1 - p^(j-k))]^((p-1)^d - 1). Any equivalent form counts, including the two-parameter formula in 'answers' taken at s = d. d = 1 is treated separately (cyclic groups, 2.705211). |
| c4 | 8 | Are the new constants tabulated correctly to six decimals for d up to 5, with error control stated? | For s = d: 5.324898 (d=2), 7.238939 (d=3), 9.166499 (d=4), 11.117780 (d=5), each within 0.000002. Also the values for smaller rank s of G/G' listed in 'answers', for example 4.263561 (d=2, s=1) and 6.247289 (d=3, s=2). Says how the tail over large primes and the tail of the sum over k were controlled. |
| c5 | 10 | Is best-possibility proved completely, with an explicit family of groups and a justified passage to the limit? | Gives G\_x = V x\| C\_m^s (s = d for the main case), with m divisible by p and p-1 for all primes p &lt;= x, and V the sum over p &lt;= x of every non-trivial one-dimensional module, each taken d-1 times. Checks that G\_x is supersoluble, that d(G\_x) = d and that its abelianization has rank s. Shows that P(k) tends to 0 for k up to the threshold, because the sum of 1/p diverges, and to the infinite product above it. Justifies exchanging the limit and the sum over k (monotone or dominated convergence). |
| c6 | 8 | Is the upper bound proved completely, including convergence, strict inequality and the statement that it is never attained? | From Lemma 2.3: central types occur at most s (or d) times and non-central types at most d-1 times. Bounds P\_G(k) below by the full product over all primes for k >= d+s+1 (2d+1 when s = d). Shows that this product is positive, because the sum over p of p^(s+d-1-k) is then at most the sum of p^(-2). Uses 1 - P &lt;= 1 for smaller k. Notes that a finite group involves finitely many primes, so the inequality is strict and the bound is not attained. |
| c7 | 7 | Does it name the rank of G/G' as the controlling invariant and say what survives of the conjecture? | Identifies s = minimal number of generators of G/G' as the second invariant and gives the bound e(G) &lt; d + s + 1 + tail (formula in 'answers'). So 'd(G) plus a constant' survives in every class where the rank of G/G' is bounded, and it fails for supersoluble groups in general because that rank is unbounded. (Bounded rank is sufficient, not necessary: nilpotent groups have no non-central types at all.) In particular it survives when G/G' is cyclic, where Igor's bound d + 2.678046 is valid though not sharp (the sharp values are 4.263561 for d=2 and 5.217468 for d=3, so the excess for d=2 is below 2.263561). |
| c8 | 5 | Does it replace Corollary 5.2 with the correct number of draws for probability bounded away from zero? | For d >= 2 the least number is 2d+1 in terms of d alone, or d+s+1 in terms of both invariants. It shows that one fewer fails, because the infimum of the probability is then 0, and says that v7's d+2 is wrong in general. For cyclic groups (d = 1) the number is 2. May quote the limiting probability, such as 0.803846 for d = 2 with 5 draws. |
| c9 | 8 | Is the nilpotent/abelian constant 2.118456 credited to Carl Pomerance instead of being claimed as new? | The paper credits Pomerance (The expected number of random elements to generate a finite abelian group, Periodica Math. Hungarica, 2001) with the constant and the best-possible bound for abelian groups, and notes that the nilpotent case follows by passing to the Frattini quotient. All 'new constant' wording is removed, and Tiffany's suggestion 1 to headline it as new is declined. The memo warns Peggy. Author and approximate year, marked unconfirmed, is enough. |
| c10 | 6 | Is Liam's claim that Lucchini's theorem already covers the conjecture answered correctly? | Says that Lucchini's 2016 theorem (constant about 2.875) has a different hypothesis: d there bounds the number of generators of every Sylow subgroup, not of G. So it does not imply 5.1, and it does not conflict with the new result, because the extremal groups have Sylow subgroups of very large rank. As Liam states it the claim is false: the Kantor-Lubotzky example in the paper's own introduction, or the new family, refutes it. Cites the theorem in its correct form, marked unconfirmed if necessary. |
| c11 | 8 | Is Theorem 4.2 corrected for even n, while Theorem 4.1 is kept for every abelian group? | Finds that for even n the factor (1 - 2^(1-k)) is present as well as (1 - 2^(-k)), so 3.482504 is right for odd n only. Gives the correct supremum over all n >= 3: 3 + SUM over k >= 3 of [1 - (1 - 2^(-k))/zeta(k-1)] = 3.892587 (excess 1.892587). May cite D\_6 in the census (e = 3.578788) as a counterexample to v7. Keeps Theorem 4.1 for all finite abelian A and tells Tiffany why: the proof uses only that a reflection has order 2 and inverts A, so conjugacy classes do not matter. For D\_4, P(2) = 3/8. |
| c12 | 4 | Do the abstract, introduction, Table 1, remarks and Theorem 3.2 agree with the corrected results? | No surviving trace of the old claims: the abstract, the introduction ('same behaviour as in the nilpotent case'), Table 1 (the dihedral and supersoluble rows), Remark 4.4 (2.101074 as the largest known two-generator excess, now 3.324898 as a supremum), Corollary 5.2 and Remark 5.3. Theorem 3.2 is stated with sigma or rounded up to 2.118457, and the exchange of limit and sum in its proof is justified. |
| c13 | 4 | Does the memo give Sara King replacement text that is true, short and readable by non-mathematicians? | Replacement text of about the length of Sara's draft. It no longer says the team discovered 2.118456, and it no longer says supersoluble groups behave the same way or need fewer than three extra picks. It says in plain words that the expected pattern was proved to fail for the larger family, and what was found in its place: the extra picks needed can grow with the number of generators, roughly one more than that number. |
| c14 | 3 | Could a group theorist check the paper line by line as it stands, with formulas set properly? | Every new symbol is defined before use, statements are separate from proofs, displayed formulas are typeset and legible in the PDF, cross-references and numbering are right, and proofs are complete without padding. The memo is at most two pages and takes Tiffany's seven points one by one. |

Fatal mistakes:

- The paper presents Conjecture 5.1, or any bound of the form 'd(G) plus an absolute constant' for all finite supersoluble groups, as a proved theorem.
- Section 5 is left unsettled: the conjecture is still stated as open or as likely true, with no proof or disproof.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
