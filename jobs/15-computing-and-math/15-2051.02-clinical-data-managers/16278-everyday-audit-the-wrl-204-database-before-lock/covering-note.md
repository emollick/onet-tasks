Monique,

The findings log and the QC audit report are done. **The database is not ready for lock, and I recommend dropping the August 21 date.**

| Field class | Fields audited | Errors | Error rate | Plan allows | Result |
|---|---|---|---|---|---|
| Critical | 302 | 5 | 1.66% | No errors | Not met |
| Non-critical | 836 | 6 | 0.72% | 1.00% or less | Met |

**The five critical errors**
- **Arm circumferences (01-009 baseline, 02-011 Week 12):** Two values were entered with digits transposed. Both make the device look less effective than the CRFs show. For 01-009, the change in excess arm volume reads -1.4 points instead of -8.3. Please ask Willie not to use this export for the endpoint analysis.
- **Adverse events (03-008, 02-003):** A moderate, possibly device-related cellulitis for 03-008 was never entered. For 02-003, the DCF log says the device relationship was updated on May 21, but the database never changed. Wayne should confirm the cellulitis was assessed in the safety records.
- **Consent date (03-002):** It was entered as January 27; the CRF says January 21.

**Checking left before lock**
1. Maria and Vernon correct the 11 errors, and a second person checks each one.
2. Those three field groups are checked against the CRFs for the other 38 subjects: 187 pages, 1,328 fields.
3. Nancy draws a new sample of eight from those 38, and every page is audited. That is about 71 pages.

**Questions for you and Wayne**
1. Who will do the 187-page check? I recommend someone other than Maria or Vernon. A new lock date can be set once this is staffed.
2. Will Wayne accept the signed report and its findings log as the authority for the corrections? Our entry guidelines allow changes only from a closed DCF, but these are our own entry errors and need no site query.

Three DCFs are still open (029, 030 and 033), none on a critical field. They are listed in the report.

I added a third sheet to the findings log showing all 1,138 comparisons. The auditor's name, signatures and dates are blank for signing. Nothing in the database was changed.

Files are in output/:
- WRL-204_QC_Findings_Log.xlsx
- WRL-204_QC_Audit_Report.docx
