Judith,

December is a **HOLD**. Five of the seven Critical checks fail, so don't let the Service Scorecard refresh until Minh's fixes are in and the checks have been rerun. The register itself ties to SVC-410 exactly.

**The bridge closes to zero.** The fact is over the register by 76 rows and $75,170.12:

| What happened in the load | Rows | Net sales |
|---|---|---|
| 12/11 job abended after committing 100 rows; the restart inserted them again | +100 | +105,745.00 |
| 12/19 Joliet extract was missing; the branch was skipped and never picked up | −28 | −32,480.94 |
| 12/22 customer extract was stale; lines for three new accounts were rejected | −7 | −6,760.36 |
| Voids made in DMS 1/2 to 1/5, ignored because the job had moved to January close dates | +11 | +11,370.76 |
| Corrections made in DMS 1/2 to 1/5, ignored for the same reason (34 rows) | 0 | −2,704.34 |
| **Total** | **+76** | **+75,170.12** |

**Rochelle and the realignment don't move the total:**
- **Rochelle:** 10 lines ($12,814.34) sit on the Unknown branch because its branch row was added two days after it opened.
- **Realignment:** 26 lines closed 12/15 and 12/16 are still in the old territories.

**Fixes:** Exceptions has 228 bad rows, one line each, with the fix order at the top. Minh has 219:
1. Close three old customer versions.
2. Delete the 100 second copies.
3. Reload 116 RO and pay type keys.
4. Clear the seven reloaded lines from the error queue, so they can't load a second time.

**Tie-out:** Only Peoria ties today. I applied the listed fixes to a copy of the extracts, and every branch then ties to the penny. I changed nothing in the live tables.

**Friday:** If the live rerun matches my copy, the status becomes RELEASE WITH EXCEPTIONS and the Scorecard can refresh.

**Still open after the fixes:** Nine lines go to Kathryn Nelson, and they don't block release.
- **Open dates:** Five lines have an open date after the close date. The register doesn't show the true date, so I left it for the branch to confirm.
- **Labor hours:** Four lines look ten times too high, 130.5 hours in all. My corrected hours are estimates. Dollars aren't in question.

If she corrects any of them, those lines need their own reload, because the nightly job now ignores December.

The January cutoff will cause the same problem every month that DMS keeps correcting after the 1st. I'd have Minh keep the prior month in the nightly run until final close.

The workbook is `output/DW-QA-04_SVC_202512.xlsx`.
