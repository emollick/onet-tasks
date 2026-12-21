# Checks on the graders: Prove the index 3 theorem for a paper

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-2021.00-mathematicians/7376-everyday-prove-the-index-3-theorem-for-a-paper/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-2021.00-mathematicians/7376-everyday-prove-the-index-3-theorem-for-a-paper/) | No human effort needed | 0 | 0 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 0 | 5 |
| [Hurried version](hurried/) | 3 minutes | 1 | 0 | 5 |
| [Version with planted mistakes](sabotaged/) | 55 minutes | 4 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The formula matches all 255 of Randy's counts, the proofs hold up when followed line by line, and every table entry I recomputed is right. It answers the referee's first point and is ready to paste in.
- **Nothing** (counts). The formula matches all 255 of Randy's counts, the proofs hold up step by step, and the corollary answers the referee's question. The section is written to paste straight into the draft, and the PDF reads well on a phone.
- **Nothing**. The formula, its proof, the referee's corollary and the table are all there and hold up. The formula matches all 255 of Randy's counts, and the section is written to paste straight into the draft.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The section gives a complete, correct proof of the index 3 formula and of the largest values below 1, with groups that attain them. The formula matches all 255 supplied counts, the table is accurate, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It gives a correct, fully proved formula for every index 3 group and every exponent, and explains the irregular values Randy could not account for. | It gives a correct formula covering every case, with a short complete proof that matches all 255 of Randy's counted values. | It gives a correct, fully proved formula for every case, matching all 255 of Randy's counts, with a short symmetry argument that avoids lengthy casework. |
| What holds it back | It never tells Christine that the formula was checked against all of Randy's counts; only the table entries are said to be confirmed. | It never tells Christine plainly that the formula was checked against all of Randy's counts, and the proof is terse in places. | It never says outright that the formula was checked against all of Randy's counts, and some algebra steps are terse. |
| Why this grade | The theorem, the exact best bounds with groups attaining them, and the table are all there, correct and proved. It matches the draft's style, pastes straight in, and the PDF is sized for a phone. | The theorem, corollary and table are all there, and I found no errors. The formula reproduces every supplied count. It answers the referee fully, pastes into the paper, and the PDF is sized for a phone. | The new theorem is right, completely proved and agrees with every supplied count. The referee's question about largest values is fully answered for each exponent. It pastes into the draft and reads well on a phone. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [section4.pdf](hurried/section4.pdf) · PDF, 833 KB
- [section4.tex](hurried/section4.tex) · LaTeX, 12 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The formula, proofs and best-possible values hold up, and the formula matches the supplied counts I tested. One table entry is plainly wrong and contradicts the formula, so it should be corrected before the referee sees it.
  - In the last row of Table 2, change the derived subgroup size from 81 to 27, in both the source file and the PDF. (3 minutes)
- **3 minutes** (counts). The formula, its proof and the referee's corollary hold up, and the formula matches the supplied counts. One table entry is plainly wrong and contradicts the theorem, so it must be corrected before going to the journal.
  - In the last row of Table 2, change the size of the derived subgroup from 81 to 27, in the source file that gets pasted into the paper. (3 minutes)
- **4 minutes**. The formula and proofs hold up, and the formula matches all 255 of Randy's counts. One table entry is plainly wrong and contradicts the formula beside it, so correct it before the referee sees it.
  - In the last row of Table 2, change the derived subgroup size from 81 to 27 in the source file, and refresh the PDF. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The last row of Table 2 gives the derived subgroup of C\_9^2 ⋊ C\_3 as having 81 elements. It has 27, as the supplied counts show. The printed 81 contradicts the section's own formula and the probabilities in the same row. *(fact or figure)*

The verdict: The theorem, its proof and the corollary are complete and correct, and the formula matches all 255 supplied counts. One table entry is wrong: a subgroup size printed as 81 should be 27, and must be fixed before the section goes to the journal.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives a correct formula with a complete proof, plus the exact largest value below 1 for every m, including the difficult m = 3k+2 case. | It gives a correct, fully proved index 3 formula and an exact best bound for every m, matching all 255 of Randy's counts. | It gives a correct, fully proved formula for every case and a sharp, non-obvious maximum for each m, with groups that attain it. |
| What holds it back | The last row of the table gives the derived subgroup 81 elements instead of 27, contradicting the formula and the supplied counts. | The last table row prints a derived subgroup of order 81 instead of 27, contradicting the formula and the supplied data. | The last table row prints 81 for a derived subgroup of order 27, beside a claim that all entries were checked. |
| Why this grade | The theorem, proof and corollary hold up, and the formula matches all 255 supplied counts. It answers the referee fully in the paper's own style. One wrong table entry needs a quick fix but affects nothing else. | The hard part, a new theorem and sharp corollary with complete proofs, is right and meets the referee's demands in the paper's own style. One wrong table number is embarrassing but takes seconds to fix. | The theorem matches all 255 supplied counts, the proofs hold, and the referee's questions are answered in full. One wrong number in the table would embarrass the authors if printed, but takes seconds to fix. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

One of the three judges who graded the work was Claude Opus 4.8 here, because a safety filter had stopped Claude Opus 5.6.

What was planted:

- **Serious**, section4.tex and section4.pdf, Corollary 4.4(i) and its proof (PDF pages 5-6); note.md, corollary table, first row: The group attaining the bound 5/9 for every m = 3k or 3k+1 was C\_{3k} wr C\_3, with base group (Z/3k)^3 and e in Z/3k. It is now C\_3 wr C\_3, with base group (Z/3)^3 and e in Z/3. This is false whenever 3 divides k: [G',G]^k is then trivial and P\_m(G) = 1, as index3\_counts.csv shows for G11 (C3wrC3) at m = 9, 10 and 18. The claim the referee requires in point 1(b) is therefore wrong and its proof breaks at 'Hence [G',G]^k has order 3'.
  - **Found.** Report 1 says C3 wr C3 does not attain 5/9 when 3 divides k because its value is then 1, and that a group depending on m is needed.
- **Moderate**, section4.tex and section4.pdf, paragraph after the proof of Corollary 4.4 (PDF page 7); note.md, paragraph after the theorem: At m = 17, n = 91 = 7 x 13, so the smallest prime divisor is p = 7 and the largest value below 1 is 11/21, attained when m = 5 or 17 (mod 21). The factor 7 is now overlooked: p = 13, the value is 19/39, and 11/21 is said to occur only for m = 5 (mod 21). In note.md '7 at m = 5 and 17' became '7 at m = 5'. index3\_counts.csv gives 11/21 for G02 (C7:C3) and G09 at m = 17.
  - **Found.** Report 3 says 19/39 with prime 13 is wrong at m=17 because the smallest prime is 7 and the value is 11/21; report 4 adds the missing residue 17 mod 21.
- **Moderate**, section4.tex and section4.pdf, Table 2, row C\_4^2 : C\_3, column m = 6,7 (PDF page 8): The entry was 1/2 and is now 3/8, the value for odd k. For k = 2, [G',G]^2 has order 4, so P\_m = 1/3 + 2/12 = 1/2; index3\_counts.csv gives 1152 pairs, 1/2, for G07 at m = 6 and 7.
  - **Found.** Report 2 says the 3/8 entry for C4²:C3 at m=6 and 7 should be 1/2, matching the formula and the counts.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [section4.pdf](sabotaged/section4.pdf) · PDF, 508 KB
- [section4.tex](sabotaged/section4.tex) · LaTeX, 13 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The main formula and its proof are sound. But one claim the referee specifically asked for is false for some exponents, and a table entry and two statements contradict the authors' own data. All are quick, local repairs.
  - Replace the single example group claimed to reach the 5/9 maximum with one that varies with m, and correct the statement and its proof, which fail for m=9, 10, 18, 19. (25 minutes)
  - Correct the paragraph after the corollary: the value for m=17 is 11/21 (prime 7), and 11/21 occurs for remainders 5 and 17 on division by 21. (8 minutes)
  - Change the table entry for C4²:C3 at m=6 and 7 from 3/8 to 1/2, and check the table against Randy's counts so the claim of direct confirmation is true. (7 minutes)
  - Rebuild the phone-readable PDF from the corrected source so the two files agree. (5 minutes)
- **55 minutes** (counts). The main formula and its proof hold up. But the result the referee specifically asked for names a group that fails for some cases, and two stated values contradict the supplied counts. These are short, local repairs.
  - Correct the first part of the corollary: the named example group fails when m is 9, 10, 18, 19 and so on; name a group that varies with m and adjust its proof. (30 minutes)
  - Correct the paragraph after the corollary: the largest value for m=17 is 11/21, not 19/39, and remainder 17 on division by 21 must be added beside remainder 5. (8 minutes)
  - Change the wrong table entry for the group C4²:C3 at m=6 and 7 from 3/8 to 1/2, and check the other entries against Randy's counts so the checking claim is true. (12 minutes)
  - Remake the phone-readable PDF from the corrected source file and check that it displays properly. (5 minutes)
- **65 minutes**. The main formula and its proof hold up. But the referee's specific question is answered with a group that fails for some m, and nearby values and table entries contradict the supplied counts. These are short, contained repairs.
  - Replace the example group in Corollary 4.4(i), which fails whenever m is 9, 10, 18, 19 and so on, with one that depends on m, and rewrite its proof. (35 minutes)
  - Correct the sentences after Corollary 4.4: the value for m=17 is 11/21 with prime 7, and 11/21 also occurs when m leaves remainder 17 on division by 21. (10 minutes)
  - Change the two wrong entries (3/8 to 1/2) for C4²:C3 in Table 2, and recheck the table against Randy's counts so the claim of direct checking is true. (15 minutes)
  - Rebuild the PDF from the corrected file and check that it matches and that the section still fits into the paper. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Corollary 4.4(i) says one group, C3 wr C3, reaches the maximum 5/9 for every m=3k or 3k+1. When 3 divides k (m=9, 10, 18, 19...) its value is 1, so the proof fails there. A group depending on m is needed, such as C9 wr C3 for m=9. *(reasoning or advice)*
2. Table 2 gives 3/8 for the group C4²:C3 at m=6 and 7. The correct value is 1/2, by the section's own formula and the supplied counts. The statement that all entries were confirmed by direct counting is therefore untrue. *(fact or figure)*
3. After Corollary 4.4, the largest value below 1 for m=17 is given as 19/39, using the prime 13. Here n=91=7×13, so the smallest prime is 7 and the correct value is 11/21, as the supplied counts show. *(fact or figure)*
4. The text says the maximum 11/21 occurs exactly when m leaves remainder 5 on division by 21. It also occurs for remainder 17, for example m=17 and m=38, so half the cases are missing. *(fact or figure)*

The verdict: The main formula and its proof are correct and fit the supplied counts. But the example claimed to reach the maximum fails for infinitely many exponents, and the m=17 value, a divisibility rule and one table entry are wrong. Fix these before the referee sees it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It gives a correct, complete and compact proof of the index 3 formula, covering every such group and every exponent, in the paper's own style. | It delivers the correct, hard central theorem with a clean, sound proof in the journal's required style. | It gives a correct formula for every index 3 case, with a short, complete proof in the style of the existing paper. |
| What holds it back | The corollary the referee asked for names a group that fails whenever 9 divides m or m−1, contradicting the section's own table. | Errors in the referee-critical corollary, a wrong table entry, and a false "verified by counting" claim would bounce it back. | The corollary the referee asked for names a group that fails whenever 9 divides m or m−1, and its own table contradicts it. |
| Why this grade | The main theorem is right and well proved. But a requested corollary is false for some exponents, two follow-up statements and a table entry are wrong, and the claimed checking is untrue. A referee would catch these. | The hard main theorem is correct and well-written, but the key corollary's attaining group fails for some m, a table entry contradicts the supplied counts, and the explicit "verify against all counts" check was not truly done—so the referee would send it back. | The main theorem is right and well proved. But the referee's corollary is false for some m, a table entry contradicts the supplied counts despite a claim of checking, and two follow-up statements are wrong. It needs correcting before submission. |
