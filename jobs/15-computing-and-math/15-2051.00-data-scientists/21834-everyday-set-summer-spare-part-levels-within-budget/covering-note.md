Beverly,

I've attached the workbook, the three-page technical note and the script. The proposal is to buy **79 units across 39 parts for $2,399,500**. It meets all your conditions on the MPS-07 measure, with one caution on the engine FADEC below.

| | Today | 95% rule | Plan |
|---|---|---|---|
| Cost at the quotes | $0 | $4,678,150 | $2,399,500 |
| Priority-weighted expected shortage | 8.79 | 0.26 | 1.36 |
| NO-GO parts below 90% fill (of 20) | 18 | 0 | 0 |

This is the true optimum. Two independent exact methods gave the same shortage at every budget. A ranked list cut off at the budget ends slightly worse, at 1.362 against 1.357. The note and the workbook take their figures from the same run.

**Before Friday's committee**
- **The engine FADEC probably misses your 90% floor in practice.** Its removals come in clusters, so I estimate 87% fill at the proposed level of 5, not the 93% that Poisson gives. Holding 90% takes a sixth unit. Only two are quoted and the plan buys both, so Natalie would need another source. At the quoted price that is $118,500 beyond the budget.
- **Some GO-IF parts stay thin.** The integrated drive generator, air cycle machine and weather radar end near 50% fill. The APU FADEC stays at 49% because its 75-day lead misses June 1.
- **If turn times run 20% long, shortage rises to 2.62.** That is still 81% below what today's levels would give, but eight NO-GO parts slip below 90%, the lowest to 84.8%. One more of each except the FADEC would fix that for $354,300. I tested protecting the floor within the $2.4M, and it left more shortage overall, so I don't recommend it.

**Assumptions to confirm**
- Levels owned are the February 28 figures. The files show no spares already on order, so I counted none. Natalie should confirm before releasing POs.
- I dated the note March 18 and put it out from Operations Analytics, with no author named.

For the fall, change the settings at the top of the script. They cover files, dates, budget and the summer-only rule for hot-season parts. It writes plain result tables, not this formatted workbook.

Files are in output/:
- Summer_2026_rotables_plan.xlsx
- Summer_2026_rotables_technical_note.docx
- rotable_pool_levels.py
