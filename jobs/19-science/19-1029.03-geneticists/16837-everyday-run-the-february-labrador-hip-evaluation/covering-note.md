Hi Thuy,

The February release workbook and the script are done. Joshua is right, so I've switched to the litter model for this release.

**For Gloria to ring before Friday**

Two pairings are over the 6.25% COI limit. Both are Merrow Hill dam and sire.
- **SP26-05:** Zara (L02893) × Warren (L02876), 9.38%, planned for early March.
- **SP26-06:** Hattie (L03100) × Buddy (L02940), 12.50%, planned for early April.

If Merrow Hill wants an alternative, Quincy (L02909, PSD) is the top-ranked male. He would give 2.34% with Zara and 3.12% with Hattie, but he is already down for three pairings. SP26-04 and SP26-14 sit at exactly 6.25%, which is allowed.

**The litter effect**
- **Test:** the likelihood ratio is 19.9 (p = 0.000004). Litter accounts for 15% of the variation in DI, and heritability drops from 0.55 to 0.46.
- **Not just Merrow Hill:** it holds with any one school's dogs left out, including theirs.
- **Cause:** the test shows littermates are more alike than their parents explain, not why. I checked whether being filmed on the same day could explain it, and it doesn't.

**What the schools will ask**
- **Movers:** 11 active breeders moved 4 points or more, all upwards and mostly because of the new model. The sheet splits each change into new data and new model.
- **Going up doesn't mean better hips:** the new model stretches the RBV scale by about 17%, so dogs above 100 drift up and dogs below drift down. Others rose because a loose litter no longer counts fully against them.
- **Accuracies are lower:** about 0.06 on average for active breeders. The old model was overstating them.
- **Lance (L02606):** PSD are asking whether to keep him. He isn't on Movers, but at 85.5 he ranks last of the 15 males. Five more of his pups have been filmed since November.

**Checks and assumptions**
- The new script reproduces Raul's November figures for all 1,154 dogs.
- GE-04 gives no significance level for the litter test, so I used 0.05.
- Dexter (L02457) is on Movers at exactly 4.0 on the published figures (3.93 before rounding).
- Three dogs on the breeding list have no film yet, so they are ranked on relatives only: Pippa (L03200), Jenny (L03177) and Liberty (L03198, MHG).

**Before it goes out**
- GE-04 section 2 needs the litter term added to the model.
- I left the release date off the EBVs sheet. You can type it in or rerun with `--released`.

The May command is at the top of the script, and I tested it on mock May data. It repeats the litter test each time and drafts the Movers reasons, so please read those before release.

Files are in output/:
- LAB_hip_evaluation_2026-02_release.xlsx
- lab_hip_evaluation.py
