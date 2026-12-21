I've put Keith's report, the repro files, the test log and your memo in `output/`. Nothing has been sent to Keith or the Consortium.

**Needs action today:** report PR-2022-09 (case LH22-025) is wrong. The sire of AP0357 should be AP0286, not AP0200. The dam's own genotype is mistyped at two loci, and 2.4.1 cannot allow for that. QP-07 asks that you be told the same day, so please raise it with Beatriz and have the dam, AP0260, retyped.

**For Keith:** we ask him to hold the release for five problems, each of which gives wrong results with no warning:
1. The sampling rate in our panel file is ignored.
2. A parent with a blank hatch date loses its descendants.
3. UNK and MULT are treated as real animals.
4. Daughters' Z loci are scored against the wrong parent.
5. Half-typed genotypes are read as a real allele.

Four smaller points can wait. His other changes checked out, and the report lists them as confirmed.

**Decision:** accept rc2 for all three commands, but only with the changes to our input files listed in the memo.

| Command | rc2 as delivered | rc2 with our changes | 2.4.1 |
|---|---|---|---|
| **freq** | 5 of 12 loci outside limits | all pass | 8 of 12 outside |
| **assign** | 1 wrong parent at 95%, 4 true parents lost | 28 of 28 correct | passes, but got AP0357 wrong |
| **kin** | 77 of 139 living birds outside limits | all pass | 32 of 139 outside |

Steven's kin check looked clean because two of the faults nearly cancel in gene diversity.

**Consortium job:** I ran it through once, so Anita has the figures to check against. All five open chicks get a sire at 95%, and gene diversity is 0.966465. The lowest-kinship list has 21 birds because of a tie at 20th place. She should stay on rc2 even if 3.0.0 arrives, because any new build needs its own QP-07 test.

**Questions for you:**
- Should Anita enter the AP0357 correction before the kinship run? I assumed yes. Leaving it out changes neither the 21 birds nor gene diversity.
- Do you want earlier summaries made with 2.4.1 rerun? Their mean kinships are suspect, but I don't have those files.
- Will you tell Beatriz that 8 of the 21 birds have no recorded sire? Their kinship may be understated, which would put them too high for nest space.

I tested only on Python 3.13 under Linux. The fixes suggested to Keith come from reading his code; we have not tried them.
