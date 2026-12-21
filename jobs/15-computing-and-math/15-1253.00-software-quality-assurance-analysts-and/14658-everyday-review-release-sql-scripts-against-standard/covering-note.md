Tiffany,

The standards review for Landmark 26.10 is done, and the completed form is attached. None of the five scripts can be deployed as submitted. Seven of the nine objects fail, `rpt.vw_OutstandingCheck` passes with one advisory, and `cls.ufn_RecordingFee_Get` passes.

There are 47 findings: 42 required, 4 advisory, and 1 covered by waiver W-2026-03 (the trial balance cursor).

**Most serious for the Change Board**
- **Positive pay (Nos. 4, 9, 21):** full bank account numbers are copied into a new table that every login can read.
- **Trial balance (Nos. 37, 40):** anything posted after midnight at the start of the period's last day is left out. The sort option is also open to SQL injection.
- **Void check (Nos. 28, 29):** it can act on uncommitted data. Where a check number repeats, it can void the wrong check.
- **1099-S extract (Nos. 42, 44, 46):**
  - It will probably fail when run, because a table has no schema name.
  - One hand-keyed form in the year would empty the extract.
  - It writes full taxpayer IDs to a log that staff can read.

I applied all the proposed code to copies of the scripts, except the cursor rewrite, which waits for the waiver to end. The changes fit together on a read-through, but nothing was run on SQL Server. Scripts 01 and 02 must be fixed and deployed together.

**Questions for Marvin's team**
1. If two issued checks share a number, which one should be voided? I assumed the latest (No. 29).
2. Is `WORNALL\svc_escrow` in `role_lmk_app`? If the Disbursements screen uses that login and it isn't in the role, No. 25 will stop voids from working.
3. What date did Albert make the LMK-4427 change? The script doesn't show it, so No. 23 has a placeholder.
4. Does the trial balance now in production use the same date filter? If so, past reports may be missing last-day postings, and Escrow Accounting should know.

**Outside the standard, so not on the form**
- Two people voiding the same check at the same moment could still both post a reversal, even after the fixes.
- A check printed after the nightly positive pay run would never be sent to the bank, because each run picks up only one issue date.
- The 1099-S extract skips sellers with no proceeds amount and doesn't report them.

I dated the review October 13. I also added short notes under the checklist and one above the findings.

Linh

Files are in /work/output:
- QA-FRM-011_LMK_26.10.xlsx
