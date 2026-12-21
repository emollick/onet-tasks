Agnieszka,

The program, the workbook and the memo (two pages) for Edward are ready for you to read.

**The picks:** 26-E05, 26-E08, 26-A17, 26-F12, 26-C22 and 26-B09. All six have Sol9, are clear of pale shoulder and have set fruit. Three have all of qSol2, and F12 has the part with the peak. No mother is used more than twice.

The one rule I gave up is the 88%: A17 is at 82.8%. Outside BC1-E only four plants are clear of pale shoulder, and all four are picked. A17 is the only one of those with all of qSol2.

**Read these before it goes out:**

1. **We swapped 16 samples.** On plate P2, columns 4 and 5 changed places, probably when the strips were re-ligated on 19 February. These 16 agree with Edward's KASP at 70% as labeled and 99.8% once swapped back. E05 and E08 are among them. Uncorrected, we would have told him to cross D27 and D30, which both carry pale shoulder. The memo tells him this plainly, so check you are happy with the wording, and M. Silva should know.

2. **The v3 assembly has a block beyond Sol9 back to front.** Pale shoulder is 2.5 cM from Sol9, not the 7.5 cM in his plan.
   - This explains his 7 breaks in 256 gametes.
   - His best-looking plant with qSol2, 26-A05, would need 442 seedlings, more than his bench of 384. The v3 distance would have said 170.
   - The evidence is inheritance in his plants only, with no Hi-C behind it. The pale shoulder calls do not depend on it, but the distances and seedling numbers do.

3. **Pale shoulder has no KASP marker.** Overall the calls agree with KASP at 99.4% of 6,640 points, with no misses on the six picks. For pale shoulder itself, the support is our read counts and simulated plants. The simulation takes my corrected marker order as right.

**Judgment calls:**
- I left 26-C07 and 26-F25 uncalled because they had almost no reads.
- I ruled out five plants on Aisha's log: D02, B14, C28, E19 and F20.
- I added one thing Edward did not ask for: how to use his 330 spare seedling places to shorten the donor piece on the other side of Sol9.

The program runs in about half a minute with `python cvs2611_haplotype_caller.py`, from the folder that holds `inputs/`. If Edward asks about a call, add `--explain 26-F12 chr02` (any plant and chromosome) to print the reads and the probability at each marker. The program writes the workbook; the memo was written separately.

The memo is dated 11 March and goes out under Jordan's name.

Files are in output/:
- cvs2611_haplotype_caller.py
- CVS-2611_BC2F1_calls.xlsx
- CVS-2611_memo_to_Edward_Scott.docx
