Rachel, the simulation, the workbook and Stephanie's two-page note are done. Brittany's split doesn't pass, but another six-desk split does, so Stephanie doesn't need a seventh desk.

**Where Brittany's split fails:** Desks 3 and 4.
- **Test B, both shifts:** only about 93% of P1 upsets start within 3 minutes, and the limit is 95%. Each desk pairs two segments fed from the same substation, so their P1 upsets arrive together about twice a week.
- **Test A, nights:** 7.6% and 9.7% of hours are over 42 busy minutes, and the limit is 7.0%.

**What I recommend:**

| Desk | From 1 September | Training order |
|---|---|---|
| 1 | OC-01, OC-02, OC-03 | none |
| 2 | OC-04, OC-05, then NB-4 from 13 October | NB-4, fourth |
| 3 | OC-06, OC-07, OC-08, OC-09 | OC-06, third |
| 4 | OC-10, OC-11, OC-12, OC-13 | OC-13, first |
| 5 | OC-14, OC-15, NB-5 | NB-5, second |
| 6 | NB-1, NB-2, NB-3 | none |

This needs four training sets, and only three fit before 1 September. The seller therefore keeps NB-4 through October for $77,000, with written notice due by 31 July. No split that takes all five Nueces Bend segments on 1 September passes with three sets or fewer.

**Before it goes to Stephanie:**
- **The margin is thin.** The split fails if tasks take about 7% longer than we timed, or if Nueces Bend tasks take about 12% longer than ours. The model does match the 40 watched shifts closely.
- **Day and night handling times are separate.** The May study says nights are no slower, but task by task they run about 30% longer. Brittany and Wayne may ask about this.
- **Nueces Bend phone calls are assumed.** We had no records, so I used our own call volumes. The split still passes at twice that volume.
- **Karen's alarm comparison (6.6):** average rates are manageable, but Desks 2, 5 and 6 go over the 1% flood benchmark. I quoted the ISA-18.2 and API RP 1167 figures from memory, so she should check them against the current editions.
- **Nick needs to settle one thing.** His email doesn't say how NB-4 passes from the Corpus Christi room to Houston on 1 September.

Wayne can rerun the simulation by editing `desk_splits.csv` and running the script. It takes about a minute, and the instructions are at the top of the script.

Files are in output/:
- Note_to_Stephanie_six_desk_split.docx
- Desk_workload_results.xlsx
- desk_workload_sim.py
- desk_splits.csv
