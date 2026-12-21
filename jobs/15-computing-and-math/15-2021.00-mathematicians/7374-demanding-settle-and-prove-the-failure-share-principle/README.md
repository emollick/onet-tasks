# Settle and prove the failure-share principle

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › demanding assignment for O\*NET task 7374

> **O\*NET task:** Develop new principles and new relationships between existing mathematical principles to advance mathematical science.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find, prove and limit the principle linking four ways of sharing blame for system failures, then calculate shares and advise on a supplier chargeback rule. |
|:---|:---|
| Employer (invented) | Kearsley Research Institute (independent contract research, about 1,300 staff), Flint, MI |
| To hand over | Journal paper (PDF with .docx or .tex source), completed Excel workbook and one-page plain-language note |
| Time a person needs from scratch | **80 hours** (three estimates: 75, 80, 80) |
| Left for a person after the AI | **1 hour 56 minutes**, so 97.6% of a person's time is saved (three judges: 1 hour 40 minutes, 1 hour 56 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Omar Bell, Thread Creek Controls (Grand Blanc)  
> **To:** Piotr Jimenez, Mathematical Sciences, Kearsley Research Institute, Flint  
> **Cc:** Priya Dominguez  
> **Date:** Friday, December 11, 2026  
> **Subject:** Is there a real theorem in here?
>
> Hi Piotr,
>
> Priya says you're the one to ask. Three of our groups each put a percentage on every part in a system, plus there's a fourth number off your bench, and they keep coming out the same. Aaron thinks there's one principle under all of it. Jason has a proof he's pretty happy with. Neither of them is a mathematician, and neither am I.
>
> What I'd love from you is the actual principle. What is true, how generally, and why. Aaron's memo makes three claims, so please settle each one. If something only works some of the time, pin down exactly when, and tell us what's true the rest of the time. Go through Jason's draft line by line too. Keep it, fix it or start over, your call, but tell him what you did with it and why.
>
> Three things back, please:
>
> 1. **A paper** we can send to the journal that bounced us, as a PDF plus the .docx or .tex behind it. Full proofs. Their letter is in the folder with what they want, including the page limit. Your name goes on it.
> 2. **The systems workbook** (.xlsx) with the Table tab filled in for TC-11 to TC-18. Lorraine in finance will load the shares into the supplier chargeback schedule from that.
> 3. **One page for me and Lorraine** (.docx or PDF), no math degree required. Can we use rate times drop as the rule in the schedule, as drafted? If not, what should section 3 say instead?
>
> In the folder:
>
> - Aaron's memo, RM-117
> - Jason's proof, draft 3 (PDF and .tex)
> - the bench runs from this summer
> - the workbook with the schedule systems
> - Lorraine's draft schedule
> - the journal's letter
> - Elizabeth's thread on how the bench was set up
>
> The schedule goes live January 4, so before the holidays would be great. I'm out on the ice most of next week with no signal, so just go with your best judgment and tell me what you assumed.
>
> Thanks a ton,  
> Omar

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FN-2027-08\_chargeback\_schedule\_draft5.pdf](inputs/FN-2027-08_chargeback_schedule_draft5.pdf) · PDF, 5 KB
- [RM-117\_four\_numbers.docx](inputs/RM-117_four_numbers.docx) · Word document, 38 KB
- [bench\_runs\_2026.csv](inputs/bench_runs_2026.csv) · CSV table, 26 KB
- [fwd\_pull\_test\_thread.eml](inputs/fwd_pull_test_thread.eml) · email, 3 KB
- [hughes\_proof\_draft3.pdf](inputs/hughes_proof_draft3.pdf) · PDF, 269 KB
- [hughes\_proof\_draft3.tex](inputs/hughes_proof_draft3.tex) · LaTeX, 5 KB
- [reviewer\_report\_GLJ-2281.txt](inputs/reviewer_report_GLJ-2281.txt) · text, 2 KB
- [schedule\_systems\_revC.xlsx](inputs/schedule_systems_revC.xlsx) · Excel workbook, 53 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [one\_page\_for\_Omar\_and\_Lorraine.docx](output/one_page_for_Omar_and_Lorraine.docx) · Word document, 38 KB
- [paper/critical\_hours.pdf](output/paper/critical_hours.pdf) · PDF, 204 KB
- [paper/critical\_hours.tex](output/paper/critical_hours.tex) · LaTeX, 37 KB
- [paper/fig1.pdf](output/paper/fig1.pdf) · PDF, 15 KB
- [schedule\_systems\_revC\_shares.xlsx](output/schedule_systems_revC_shares.xlsx) · Excel workbook, 30 KB

paper/critical\_hours.pdf (the first 1 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="paper/critical_hours.pdf, page 1" width="300"></a>

paper/fig1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="paper/fig1.pdf, page 1" width="420"></a>

one\_page\_for\_Omar\_and\_Lorraine.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="one_page_for_Omar_and_Lorraine.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Omar,
>
> Yes, there is a real theorem in here, but none of Aaron's three claims holds as written. **Don't use rate times drop in the schedule.** It gives wrong shares on all eight systems. By my estimate, about \$3.9 million of a \$21.1 million claims pool would land on the wrong part.
>
> **The principle.** Call a part critical while the system is up and would go down if that part failed. The drop on the bench is exactly the part's average critical hours. The caused share is the part's true failure rate added up over those same hours. So the two match when the rate during critical hours averages out to the reported rate.
>
> **Aaron's claims**
>
> | Claim | Verdict | When it holds |
> |---|---|---|
> | 1. Caused share = rate × drop | False as stated | For independent parts, it holds in every system only if the part's failure rate is steady. Scaling to 100% doesn't rescue parts that wear out. With load sharing, it holds in every system only if losing one part doesn't change the others' rates. |
> | 2. Caused share = finance split | False as stated | It holds when the order of failures follows the reported rates, which independent steady parts do. |
> | 3. Caused share = sensitivity | False | It holds when average system life is the same whichever part is to blame. Across all steady rates, that means only systems where every part is needed. |
>
> The paper says what is true in each other case. Three of your five bench setups used identical parts, which come out equal under almost any rule.
>
> **For Jason.** I kept your sum rule and your block idea, and your recursion is correct for constant rates.
> - **The break:** equation (4) uses the failure rates from before the part was pulled. With load sharing those rates change.
> - **The 100% check:** it can't catch this. TC-15 adds to 100% and is still off by 31 points.
> - **What I replaced:** the wear-out and sensitivity results are false, so I wrote new ones. I also rewrote the main proof so it covers wear-out and limited cover. Table 3 in the paper goes through your draft step by step.
>
> **For Lorraine.** Load column D, "Caused share", from the Table tab. I checked it against a separate simulation of 20 million units per system. The one-pager has replacement wording for section 3.
>
> **What I assumed**
> - Shares cover only failures in the first 6,000 hours, as your sections 2.1 and 3.1 say. Whole-life shares are in a separate column.
> - A surge that takes out both TC-16 boards is booked to both, then scaled, as Lorraine asked. If one board is already dead, only the other is booked.
> - The dollar figures use the fitted life models, the September plan and 2025 claim costs, with every unit running the full 6,000 hours.
> - Few TC-13 units fail under cover (about 2.7%), so those shares lean on the early end of the fitted curves. The same goes for the TC-14 tensioner and bearing.
>
> **Before you send the paper**
> - I wrote the references from memory and did no literature search. Someone needs to check them, along with the "What I believe is new" paragraph.
> - The PDF is 10 pages against the limit of 12. I built it from the .tex file without a LaTeX program, so compile it once and recheck the page count.
> - The paper includes your bench results, with no supplier names or costs. Please confirm you're happy to publish them.
>
> **Questions for Lorraine**
> 1. Is it all right that double booking on TC-16 also cuts the connector's share from 34.4% to 25.8%? Splitting each surge half and half would leave it at 34.4%; those figures are on the one-pager.
> 2. Can Appendix A come out of the schedule? On TC-11, TC-12 and TC-17 it gives the same wrong shares as the draft rule, so it isn't a safe cross-check.
>
> Piotr
>
> Files are in output/:
> - paper/critical_hours.pdf
> - paper/critical_hours.tex
> - paper/fig1.pdf
> - schedule_systems_revC_shares.xlsx
> - one_page_for_Omar_and_Lorraine.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The shares finance will load are sound, and the main mathematics and the advice hold up. But the paper's headline overstates one result, its references are unchecked, and one proposed contract clause contradicts two others.
  - Check the paper's 14 references, written from memory, and search earlier literature to confirm the results it calls new really are new. (60 minutes)
  - Correct the paper's abstract and introduction: life lost by pulling a part equals its critical hours only when parts do not share load. Match the message. (15 minutes)
  - Add an exception to proposed contract clause 3.1 for surges that kill both boards, so it agrees with clauses 3.5 and 3.6 on TC-16. (8 minutes)
  - Rewrite the one-pager's wear-out explanation for TC-18, where the seal that wears out is undercharged, not overcharged. (5 minutes)
  - Build the paper's PDF from its source file with proper typesetting software, then check the layout and that it stays within 12 pages. (12 minutes)
- **1 hour 56 minutes** (counts). The shares, the verdict on the rule and the main proofs are sound and usable. But the contract wording contradicts itself on one system, the paper's abstract overstates its main fact, and its references are unchecked.
  - Check the paper's 15 references and its claims of what is new against the published literature, since they were written from memory and the journal specifically asked for this. (75 minutes)
  - Reword proposed clause 3.1 so a surge killing both TC-16 boards counts against each, matching clauses 3.5 and 3.6; now the contract supports two different connector shares. (10 minutes)
  - Limit the paper's abstract and introduction: life lost by pulling a part equals its critical hours only when pulling it leaves the other parts' lives unchanged. (12 minutes)
  - Correct the one-pager's reason for TC-18: the seal that wears out is undercharged by the draft rule, and the steady backup seal is overcharged. (5 minutes)
  - Add a line to the paper's general formula (6) covering parts with a fixed maximum life, where it currently subtracts infinity from infinity. (6 minutes)
  - Build the final PDF from the source file with proper LaTeX software, then check its layout and that it stays within 12 pages. (8 minutes)
- **2 hours 15 minutes**. The shares for finance are right and the main proofs hold. But the contract wording contradicts itself on one system, the paper's headline claim is too broad, and its references have not been checked.
  - Check every reference, which were written from memory, and search the literature to confirm the results the paper calls new really are new. (1 hour 30 minutes)
  - Reword proposed clause 3.1 so it allows for surges booked to both boards; at present it contradicts clauses 3.5 and 3.6 on the connector's share. (10 minutes)
  - Limit the paper's headline claim, in the abstract and introduction, to parts whose removal does not change the others; it is false when parts share load. (12 minutes)
  - Correct the one-pager's wear-out explanation, which gets the seal system backwards: the seal that wears out is undercharged, not overcharged. (5 minutes)
  - Add a line to the paper's general formula saying how to read it for parts with a fixed maximum life, where it is currently undefined. (8 minutes)
  - Run the paper's source file through the proper typesetting program, then confirm it builds cleanly and stays within 12 pages. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper's abstract and introduction, and the message, say the life lost by pulling a part always equals its critical hours. That fails when parts share load: for one TC-15 motor the loss is 7,389 hours against about 2,909 critical hours. *(reasoning or advice)*
2. The proposed contract wording contradicts itself on TC-16. Clause 3.1 gives the connector 34.4%, the failures it caused, but clauses 3.5 and 3.6 give 25.8%, a gap of about \$260,000. Clause 3.1 needs an exception for shared surges. *(reasoning or advice)*
3. The one-pager says TC-18 is wrong because a part that rarely fails early should carry little cost. The reverse is true: the seal that wears out is undercharged (18% against 41%) and the steady backup seal is overcharged. *(reasoning or advice)*

Slips that would do no harm:

1. The message tells Jason that load sharing puts TC-15 off by 31 points. Load sharing alone accounts for about 24; the rest comes from the 6,000-hour cover limit, which his proof never dealt with. *(fact or figure)*
2. The workbook comment on the TC-15 mixing valve blames motor load sharing first. The draft rule is exact for the valve over its whole life (23.1%), so the entire error comes from the 6,000-hour cover limit. *(reasoning or advice)*
3. The paper's table for Jason marks his equations (2) and (3) as kept and (4) as corrected. None of them appears in the paper, and the text just above says his recursion was replaced. *(fact or figure)*
4. The paper's general formula (6) subtracts two accumulated failure rates. For a part with a fixed maximum life, such as the timed seal, both can be infinite, so the subtraction is undefined. The paper gives no convention for this case. *(reasoning or advice)*

The verdict: The shares to load are correct, the proofs are strong, and the advice to drop the draft rule is right. But the headline principle omits a needed condition, the proposed contract wording contradicts itself on one system, and one explanation is backwards.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It proves exactly when each claim holds, and supplies correct shares for failures within the 6,000-hour cover on all eight systems. | It gets the covered-failure shares right for all eight systems and proves exactly when each of the three claims holds. | It proves exactly when rate times drop works, and spots that the 6,000-hour cover limit breaks the rule on all eight systems. |
| What holds it back | The headline principle is overstated for load-sharing parts, and the proposed contract wording contradicts itself on shared surges in TC-16. | The paper's headline principle is stated too broadly for load sharing, and the proposed contract wording contradicts itself on shared surges. | The proposed contract wording contradicts itself on shared surges, and the abstract states the critical-hours principle without excluding load sharing. |
| Why this grade | It settles all three claims with full proofs, gives finance usable shares, and catches the cover limit that undermines the draft rule. The overstated summary and one contract clause need short fixes, but the results stand. | The shares finance will load are right; my own simulation of five systems matched. The paper has full proofs and answers the reviewer. The overbroad summary and one contract clause need short fixes, but most professionals would leave bigger gaps. | All three items arrive usable: a full-proof paper within the page limit, simulation-checked shares and a clear "no" with replacement wording. The surge clause and some overbroad sentences need quick fixes, but the shares and theorems stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed caused share within 6,000 h for all 8 systems (numerical integration, exact formulas for TC-15/16/17, plus my own 8M-unit simulation of TC-16): all 27 values in Table column D match to 4 places
- Recomputed rate x drop (raw and scaled), finance split and whole-life share for all 27 rows: columns E, F, J and K match
- Recomputed the money: pool \$21.15M, \$3.88M on the wrong part, and all per-system figures on the one-pager match
- Checked the half-and-half TC-16 alternative: 34.4 / 34.1 / 31.5% is right
- Compared the Systems and Parts tabs with the input workbook: unchanged
- Worked through every theorem, proof and worked example in the paper (Lemmas 1 and 7, Theorems 2, 6, 8, 12, 16, Propositions 11, 14, 19, Examples 4-18): no mathematical error found
- Pooled the bench CSV and checked Table 2 and the s = 26.5% against C = 29.0% prediction for valve V4: correct
- Checked the line-by-line findings on Jason's draft, including the break at equation (4): findings correct
- Compiled critical\_hours.tex with pdflatex: no errors, 11 pages, inside the 12-page limit; the supplied PDF is 10 pages, letter size
- Checked the 14 references against what I know of the literature: no wrong citation found
- Looked at all page images of the paper and the one-pager: readable, no overlaps, one-pager fits one page
- Checked the mean-life counterexample on the one-pager (4,000 / 6,000 / 3,000 / 0): correct

Inspector 2:

- Recomputed covered (6,000 h) caused shares for all 27 parts by numerical integration or closed form: all match Table column D to 4 places
- Recomputed rate x drop (raw and scaled), finance split and whole-life shares for all eight systems: they match columns E, F, J and K
- Checked the failure chances, the \$21.1M pool, the \$3.9M misallocation and the one-page table: they agree with the workbook and with FN-2027-08 section 4
- Compared the returned workbook with the input: only the Read me note on the Table tab and the Table columns changed; the original data is intact
- Reworked every example and the proofs of the theorems and propositions in the paper by hand: the numbers and the formal statements hold under their stated assumptions
- Tested the headline principle in the introduction against load-sharing systems TC-04 (bench data) and TC-15: it fails there
- Recomputed bench shares and the predicted TC-03 V4 sensitivity (26.5% against C = 29.0%) from the csv: they match
- Compiled critical\_hours.tex with pdflatex: no errors, 11 pages, within the 12-page limit; the supplied PDF is 10 pages, letter size, and readable
- Checked the 14 references from knowledge of the literature: no wrong entry found
- Read the proposed section 3 wording against the TC-16 shares: 3.1 conflicts with the loaded figure

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOTATION. C = caused share, D = rate x drop, F = finance split, s = sensitivity, T = system life, M = mean of T, M\_i = mean life with part i pulled, r\_i = 1 / rig mean life, h\_i = hazard, H\_i = cumulative hazard, d(A) = credit of group A from Appendix A. 'Critical' means the system is up and would go down if the part failed.
   - The work **agrees**
2. VERDICTS. Claim 1 is true for independent steady-rate parts, false in general for load sharing and for wear-out (scaling does not repair it). Claim 2 is true for independent steady rates and for TC-17, false for wear-out with reported rates, load sharing and surges. Claim 3 is true for series systems and for systems whose parts are interchangeable, false otherwise.
   - The work **agrees**
3. MAIN THEOREM. Part i causes system failure at time t if it is critical just before t and fails at t. So C\_i = E[integral from 0 to infinity of h\_i(t, state) x (i up and critical at t) dt]. With phi the up/down function, 'i up and critical' equals phi(X\_t) - phi(X\_t with i down). If h\_i is a constant r\_i and the pulled system behaves like the intact system with i ignored, the integral is r\_i (M - M\_i). For independent parts with any continuous lives it is E[H\_i(T) - H\_i(T')], where T' is system life with i pulled. Stopping at W = 6,000 h gives the covered version: replace T and T' by min(T,W) and min(T',W). For steady rates this is r\_i (E min(T,W) - E min(T',W)), which is exact for TC-11 and TC-12.<br>Finiteness: in TC-18 the timed seal has H(t) = -ln(1 - t/9000), infinite at 9,000 h. The system can outlive the seal, so E H(T) and E H(T') are both infinite. The expected difference must be taken path by path, or H\_i evaluated at min(T, T\_i).
   - The work **agrees**
4. JASON'S DRAFT. Proposition 1 is true, including under load sharing. Equation (3) is true. Equation (4) comes from (3) with part i pulled, where the total rate is the sum of the others' rates in that state. The draft replaces it by R - r\_i. That is right only if the others' rates do not change when i goes. Going from (5) to (6) also needs r\_i to be the same after j fails. Proposition 2 is therefore correct for constant rates only. The Remark is false. Corollary 3 is false. Proposition 4's last step fails because C, and s x M, are additive over series blocks but s itself is not, since s divides by M.
   - The work **agrees**
5. HAND COUNTEREXAMPLE, LOAD SHARING. Two units in parallel. Both have rate 1 while sharing. Alone, unit 1 has rate 2 and unit 2 has rate 1. C = 1/2, 1/2. M = 1/2 + (1/2)(1) + (1/2)(1/2) = 5/4. Pull unit 1: mean life 1, so D\_1 = 1/4. Pull unit 2: mean life 1/2, so D\_2 = 3/4. The sum is 1, and the split is wrong.
   - The work **agrees**
6. CONVERSE (a), LOAD-SHARING CLASS. Let p(A) > 0 be the expected time spent with exactly the parts A up. Then C\_i = sum over A containing i of r\_i(A) p(A) [phi(A) - phi(A without i)], and D\_i = r\_i(N) [sum of p(A) phi(A) - sum of p\_i(A) phi(A)], with p\_i for the pulled system, which never visits a state containing i. Both sides are linear in phi, and the series systems span all functions that are zero on the empty set. Comparing the coefficient of phi(A) for A containing i gives r\_i(A) p(A) = r\_i(N) p(A), so r\_i(A) = r\_i(N) for all A. Constant rates mean independent exponential lives.<br>CONVERSE (b), GENERAL LIVES. With no ties, phi = sum of d(A) x (all of A up). So C\_i = sum over A containing i of d(A) P(i fails first in A), and M - M\_i = sum over A containing i of d(A) E[first failure in A]. So the identity holds for every system exactly when it holds for each series group. It implies E[first failure in A] = 1 / (sum of r\_j in A). Necessity is immediate because series groups are systems. TC-17 satisfies this: P(i first in A) = r\_i / r(A), and the factor E[1/Z] = 1.5 appears in both means and cancels. So independence is not necessary. Another acceptable version asks for the identity at every cut-off time W. Then single parts must have steady rates.<br>FINANCE SPLIT. The same expansion shows F = C for every system exactly when P(i first in A) = w\_i / (sum of w in A) for every group A (Luce's choice rule). It holds for proportional hazards, for a common random factor such as TC-17, and for interchangeable parts with equal weights. Common-shape Weibull needs w = scale^(-shape). For those parts rate x drop is also right if mean life is replaced by the mean of T^shape.
   - The work **agrees**
7. SENSITIVITY. Write T\_i = U\_i / r\_i. A small rise in r\_i shortens T only when i is the part that ended the system, at the proportionate rate T / r\_i. So -r\_i dM/dr\_i = E[T; i caused it], and s\_i = E[T; i caused it] / M. Check with parallel rates 1 and 2: M = 1 + 1/2 - 1/3 = 7/6, s = (8/9)/(7/6) = 16/21 and (5/18)/(7/6) = 5/21. Also s = C at all rates only for series systems.
   - The work **agrees**
8. WHY MEAN LIVES ARE NOT ENOUGH. Take TC-17 and a system with the same layout but independent steady-rate parts of mean life 60,000, 25,000 and 15,000 h. Every intact, pulled and rig mean life is identical. Covered shares are 0.497, 0.265, 0.238 for TC-17 and 0.584, 0.213, 0.202 for the other. So no rule using only those means can be right for both. Any valid example counts. A second: two parts in series, both of mean life 1 and system mean 1/2. Steady rates give 1/2, 1/2. Weibull shapes 2 and 0.7221 give 0.355, 0.645.
   - The work **agrees**
9. WHERE LIFETIME RATE x DROP IS RIGHT, part by part. All parts of TC-11, TC-12 and TC-17, the clutch EC in TC-14, the valve V in TC-15, the connector C in TC-16, and the housing HG and backup BU in TC-18. It is wrong for all of TC-13, TN and BR in TC-14, both motors in TC-15, both boards in TC-16, and the seal SL in TC-18. None of the eight systems may use it unchanged for the schedule, because the schedule counts only the first 6,000 h. An 'OK to use' answer of yes for TC-11, TC-12 and TC-17 is acceptable only if it is labelled as full-life only.
   - The work **agrees**
10. SIZE OF THE EFFECT. If every TC-15 unit shipped in 2027 reaches 6,000 h or fails first, expected claims are about \$2.77 million. Drafted shares would overcharge motor B's supplier by about \$862,000 and undercharge motor A's by about \$426,000 and the valve's by about \$436,000. This is not required.
   - The work **agrees**
11. TC-16 BOOKINGS. Booking surges to both boards gives lifetime totals of C 0.233, BA 0.513, BB 0.371, which add to 1.118. Covered and scaled it gives 0.258, 0.381, 0.362. A worker may show this, or any even split of the surge, as a policy option if the surge line is also shown.
   - The work **agrees**
12. VALUES (computed exactly, checked by simulation of 2 million units).<br>TC-11: mean life 11,483 h. Lifetime caused share: K 0.1837, S1 0.2254, S2 0.3012, S3 0.2897. Share of covered failures (first 6,000 h, scaled to 1): K 0.2731, S1 0.1909, S2 0.2580, S3 0.2780. Chance of a covered failure per unit 0.3052. Rate x drop, unscaled: K 0.1837, S1 0.2254, S2 0.3012, S3 0.2897 (sum 1.0000). Finance split with reported rates: K 0.1837, S1 0.2254, S2 0.3012, S3 0.2897. Sensitivity s: K 0.1456, S1 0.2449, S2 0.3259, S3 0.2836.<br>TC-12: mean life 16,554 h. Lifetime caused share: V1 0.1723, V2 0.1331, X 0.0409, V3 0.3761, V4 0.2776. Share of covered failures (first 6,000 h, scaled to 1): V1 0.1389, V2 0.1342, X 0.0237, V3 0.3610, V4 0.3422. Chance of a covered failure per unit 0.1547. Rate x drop, unscaled: V1 0.1723, V2 0.1331, X 0.0409, V3 0.3761, V4 0.2776 (sum 1.0000). Finance split with reported rates: V1 0.1723, V2 0.1331, X 0.0409, V3 0.3761, V4 0.2776. Sensitivity s: V1 0.1925, V2 0.1258, X 0.0435, V3 0.3968, V4 0.2414.<br>TC-13: mean life 16,935 h. Lifetime caused share: M 0.3113, F1 0.2309, F2 0.4578. Share of covered failures (first 6,000 h, scaled to 1): M 0.7602, F1 0.1184, F2 0.1214. Chance of a covered failure per unit 0.0273. Rate x drop, unscaled: M 0.6368, F1 0.1146, F2 0.2973 (sum 1.0486). Finance split with reported rates: M 0.5028, F1 0.2203, F2 0.2769.<br>TC-14: mean life 15,141 h. Lifetime caused share: EC 0.3785, TN 0.2982, BR 0.3232. Share of covered failures (first 6,000 h, scaled to 1): EC 0.9645, TN 0.0247, BR 0.0108. Chance of a covered failure per unit 0.1443. Rate x drop, unscaled: EC 0.3785, TN 0.1612, BR 0.2259 (sum 0.7656). Finance split with reported rates: EC 0.3925, TN 0.2782, BR 0.3293.<br>TC-15: mean life 15,389 h. Lifetime caused share: V 0.2308, MA 0.4928, MB 0.2764. Share of covered failures (first 6,000 h, scaled to 1): V 0.3885, MA 0.4056, MB 0.2059. Chance of a covered failure per unit 0.2106. Rate x drop, unscaled: V 0.2308, MA 0.2519, MB 0.5172 (sum 1.0000). Finance split with reported rates: V 0.3292, MA 0.4073, MB 0.2635.<br>TC-16: mean life 23,316 h. Lifetime caused share: C 0.2332, BA 0.2828, BB 0.2042, SU 0.2798. Share of covered failures (first 6,000 h, scaled to 1): C 0.3439, BA 0.1242, BB 0.1194, SU 0.4126. Chance of a covered failure per unit 0.1611. Rate x drop, unscaled: C 0.2332, BA 0.3959, BB 0.2533 (sum 0.8824). Finance split with reported rates: C 0.2435, BA 0.4393, BB 0.3173.<br>TC-17: mean life 21,539 h. Lifetime caused share: P 0.3590, H1 0.3816, H2 0.2595. Share of covered failures (first 6,000 h, scaled to 1): P 0.4970, H1 0.2651, H2 0.2379. Chance of a covered failure per unit 0.2525. Rate x drop, unscaled: P 0.3590, H1 0.3816, H2 0.2595 (sum 1.0000). Finance split with reported rates: P 0.3590, H1 0.3816, H2 0.2595. Sensitivity s: P 0.3015, H1 0.4562, H2 0.2422.<br>TC-18: mean life 12,967 h. Lifetime caused share: HG 0.1556, SL 0.2407, BU 0.6037. Share of covered failures (first 6,000 h, scaled to 1): HG 0.2268, SL 0.4134, BU 0.3598. Chance of a covered failure per unit 0.2822. Rate x drop, unscaled: HG 0.1556, SL 0.1715, BU 0.6037 (sum 0.9308). Finance split with reported rates: HG 0.1581, SL 0.2183, BU 0.6236.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Load sharing (Draft 3 equations 4 to 6, Systems tab TC-15, pull convention in the email thread). The draft writes one symbol for a rate that changes with the state. A professional makes the state explicit, finds the bad step and builds an unequal example.
- The trusted check is empty (memo section 4, Draft 3 Proposition 1, bench data). D always adds to 100% under load sharing and the bench only tried identical pumps. A professional says the evidence could not have shown the fault.
- Cover of 6,000 h (schedule items 2.1 and 3.1, against bench runs with no cut-off in the email thread). Shares for the schedule must count early failures only, which moves weight to single-point parts. TC-11’s controller goes from 18% to 27%, TC-13’s motor from 31% to 76%. A professional supplies the cut-off version.
- Dependence that does no harm (TC-17, memo section 6, Parts tab notes). The obvious answer is that dependence kills the result. With reported rates it holds exactly over full life, so independence cannot be claimed as necessary. It does fail for covered shares.
- Surges (TC-16 and Lorraine’s booking rule in the thread). Booking to both boards counts the event twice and scaling hides it. A professional treats the surge as its own cause and hands the split back as a policy choice.
- Sensitivity (memo Claim 3, Draft 3 Proposition 4). It was only tested where symmetry or a series layout forces agreement, and the run on the unequal system was dropped. A professional finds the counterexample and the true meaning, which is life-weighted blame.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Proves that caused share equals rate times drop for independent parts with steady rates. | The paper states the hypotheses in one place (independent parts, constant failure rates, no repair, adding a working part never hurts) and gives a complete proof that C\_i = r\_i (M - M\_i). Any valid route counts: the next-failure recursion with fixed rates, the integral of r\_i times the chance part i is up and critical, or the credit expansion over groups of parts. |
| c2 | 11 | Gives and proves one general formula for caused share that covers parts whose rates are not steady. | A general result that does not assume steady rates and visibly reduces to rate x drop when they are. Expected form: C\_i = expected integral, up to system failure, of the hazard of part i while it is critical. For independent parts this is E[H\_i(T) - H\_i(T without i)], with H\_i the cumulative hazard of part i and T the system life. It must also cover changing rates under load sharing (state-dependent hazard), either in the same theorem or a second one. It is proved. For full points it avoids splitting into a difference of two separate expectations without a finiteness condition, because both are infinite for the timed seal in TC-18. |
| c3 | 12 | Proves a correct condition that is necessary as well as sufficient for the rate times drop identity. | A correct 'if and only if' theorem with both directions proved and the class of systems and lifetimes stated. Either of these earns full points. (a) Load-sharing class: if each part's rate depends only on which parts are up, the identity holds for every system on those parts and every part exactly when each rate is the same in every state, so the parts are independent with steady rates. (b) General lifetimes with no ties, where pulling one part does not alter the others: it holds for every system exactly when it holds for every plain series group A, that is P(part i fails first in A) = r\_i x E[first failure time in A]. Other correct versions count. |
| c4 | 9 | Shows load sharing breaks Claim 1 and locates the faulty step in Jason’s Proposition 2. | The paper gives a worked unequal load-sharing example, small enough to check by hand, where C and D differ (or uses TC-15: motors truly cause 0.493 and 0.276, rate x drop says 0.252 and 0.517). It points to the draft's equation (4), where the total rate with part i pulled is taken to be R minus r\_i although the other parts' rates have changed, and/or the step to (6), where r\_i in state A is used as if it were r\_i in state A without j. |
| c5 | 5 | Explains why the sum of 100% and the bench tests could not have exposed the load-sharing failure. | Says both things: (1) D adds to 100% for any load-sharing system, right or wrong, because it is just the next-failure equation for the mean life (Proposition 1 is true), so the sum check is no evidence; and (2) TC-04 uses two identical pumps, so symmetry forces 50/50 whatever the rule. The same applies to the identical bearings in TC-05. |
| c6 | 10 | Disproves Claim 3 and proves what sensitivity actually measures. | Gives a counterexample, such as two parts in parallel with rates 1 and 2: C = 2/3, 1/3 but s = 16/21, 5/21 (0.762, 0.238). Then proves the correct relation: s\_i = E[T; part i caused the failure] / E[T], the share of system life, not of failures, that ends with part i. Equivalent forms count. Says why the bench agreed: TC-01 is a series system and TC-02 and TC-04 have identical parts. |
| c7 | 7 | Settles wear-out parts and the finance split correctly, beyond saying that they fail. | Shows that scaling D to 100% does not fix wear-out (TC-13: scaled D gives the motor 0.607, the truth is 0.311). Shows the finance split equals C exactly when, in every group of parts, the chance of failing first is proportional to fixed weights. For Weibull parts with one common shape the right weight is 1/scale^shape, not one over mean life (TC-13 with reported rates gives 0.503, with the right weights 0.311). Says that mixed shapes have no such weights in general. |
| c8 | 7 | The caused shares over full system life in the table or paper are numerically right. | Lifetime caused shares agree to within 0.003 with: TC-11 K 0.184, S1 0.225, S2 0.301, S3 0.290; TC-12 V1 0.172, V2 0.133, X 0.041, V3 0.376, V4 0.278; TC-13 M 0.311, F1 0.231, F2 0.458; TC-14 EC 0.379, TN 0.298, BR 0.323; TC-15 V 0.231, MA 0.493, MB 0.276; TC-17 P 0.359, H1 0.382, H2 0.259; TC-18 HG 0.156, SL 0.241, BU 0.604. TC-16 is marked separately. If the worker gives only covered shares, mark those here against the covered values in the answers. |
| c9 | 10 | The shares meant for the schedule count only failures within the first 6,000 hours. | The worker sees that schedule items 2.1 and 3.1 define a share over covered failures only, so lifetime shares are the wrong numbers to load. Covered shares, scaled to 1, agree to within 0.005 with: TC-11 K 0.273, S1 0.191, S2 0.258, S3 0.278; TC-12 V1 0.139, V2 0.134, X 0.024, V3 0.361, V4 0.342; TC-13 M 0.760, F1 0.118, F2 0.121; TC-14 EC 0.964, TN 0.025, BR 0.011; TC-15 V 0.388, MA 0.406, MB 0.206; TC-16 C 0.344, BA 0.124, BB 0.119, SU 0.413; TC-17 P 0.497, H1 0.265, H2 0.238; TC-18 HG 0.227, SL 0.413, BU 0.360. For TC-16, SU is the surge. |
| c10 | 5 | Treats the TC-16 surge as its own cause and does not book it twice. | The surge gets its own line: lifetime connector 0.233, board A 0.283, board B 0.204, surge 0.280; or covered 0.344, 0.124, 0.119, 0.413. The worker tells Omar or Lorraine that dividing the surge share between suppliers is a business decision that the mathematics cannot settle. Booking it to both boards counts it twice (lifetime total about 1.12). |
| c11 | 4 | Finds that rate times drop still works over full life for TC-17 although its parts are dependent. | States that the shared duty factor cancels, so D with reported rates (one over rig mean life) equals C over full life: pump 0.359, left hose 0.382, right hose 0.260. Also notes at least one limit: using the rate at duty factor 1 gives a total of 1.5, or the match is lost once only the first 6,000 h count. |
| c12 | 5 | Credits the known results by their proper names and is modest about what is new. | Identifies at least three of these and connects each to the right quantity: caused share is the Barlow-Proschan importance (1975); the finance split is the weighted Shapley value (Shapley, Kalai and Samet); the mean system life with steady rates is the Hart and Mas-Colell potential of that game, with the same recursion; group credits are Harsanyi dividends or signed domination; the link to Birnbaum importance. Says which results are believed new and that a literature search is still needed. |
| c13 | 6 | The one-page note gives a clear and correct answer on the rule and replacement wording for section 3. | Says no to the rule as drafted. Explains that 3.1, 3.3 and 3.4 cannot all be kept, because mean lives alone do not determine covered shares. Offers usable wording: charge by the calculated share of failures within 6,000 h from the fitted life models (or from a teardown sample of covered failures), with the 6,000 h cut-off version of rate x drop allowed only for independent steady-rate parts. Readable without mathematics. |
| c14 | 3 | The paper reads as a finished journal article that the editor could send to review. | At most 12 pages. Definitions come before use, theorems and equations are numbered, formulas are properly typeset with no broken symbols, examples can be checked by hand, references are listed, and each theorem says exactly which systems and lifetimes it covers. |

Fatal mistakes:

- The paper states as a theorem that rate times drop equals caused share for load-sharing parts, or accepts Jason’s Proposition 2 as it stands.
- The note tells Omar and Lorraine to adopt the drafted rule 3.5 for all eight systems.
- There are no proofs: the paper supports its main statements with numbers or simulation only.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
