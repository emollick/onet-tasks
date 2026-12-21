Ms. Russell,

The exercise report, evidence workbook, runbook revision 8 and corrected scripts for WO-118264 are ready. **None of the six objectives was met, and the plan cannot be relied upon today.** The preliminary scorecard showed six passes.

**Please act on these before you read the rest**
- **Customers' cards were really charged.** The exercise took 70 live charges totalling $24,786.81. Customer Care has already refunded 7 of them.
- **60 refunds are still owed, $16,887.11.** Ms. Kim's list is in the workbook, sheet "Treasury refunds".
- **Three orders must not be refunded or charged again:** 4415864, 4416331 and 4416410. The exercise took their only payment, and PartsCounter may show them as unpaid. Mr. Little should mark them paid.
- **Three things at Carrollton must not be used or deleted yet:**
  - Runbook revision 7 must not be used. Its step 4.9 is what charged the cards.
  - The media files now on dfwweb01 must be kept. They are the only copy outside San Antonio of anything added since July 21.
  - Any backup key left on dfwdb01 must stay until a sealed copy is made.

**Formal results**

| Objective | Scorecard | Formal finding |
|---|---|---|
| R1 Recovery time (4 hours) | 3 h 24 min | At least 5 h 14 min |
| R2 Order data (15 minutes) | 14 min 28 s | 79 minutes lost; 344 orders missing or out of date on the recovered copy only |
| R3 Media library | 21 min | Nothing new backed up for 53 days |
| R4 Restore to any moment in 14 days | 14 days | About 7 days |
| R5 Works without San Antonio | Yes | Needs seven services located there |
| R6 Harms nothing live | None | Real card charges |

The present method cannot meet 4 hours. The remedy is a standing copy of the database on dfwdb01, which is idle now. I estimate that gives recovery in about 2 hours, with no capital spending. The report lists 16 actions with owners and dates. The owners have not yet agreed to them.

**What has been checked**
- **Scripts:** I ran both only against stand-ins for the database and storage. They passed all 22 tests, but they have not run against MySQL or the storage bucket.
- **Runbook:** its procedures have been checked on paper only. It depends on the set-up in its appendix A, so it opens with a go or no-go list for October 7.
- **Orders and refunds:** the gateway file ends at 5:01 PM on September 14. Treasury should look for later refunds before paying.

**To complete before signing or use**
- The "Prepared by" line in the report, the telephone numbers in the runbook, and the change number in both scripts.
- Mr. Moore must confirm one database column name, `charged_at`, in runbook step 6.2.
- Ms. Graham must assign a public address for the name server at Carrollton.

The report also recommends that Mr. Rice not rely on the five earlier "Met" results until they are reviewed. Carrollton appears to have had no connection to the card gateway before September 12.

I also included a new retention file for the storage bucket. It keeps backups for 21 days, which R4 needs.

Files are in output/:
- EX-2026-03_formal_report.docx
- EX-2026-03_evidence_workbook.xlsx
- Runbook_RB-WEB-014_rev8.docx
- webops_backup.sh
- partsdb_restore.sh
- bucket_lifecycle.json
