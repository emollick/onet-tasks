Hi Alexis, the July data file and its Data Transfer Notification are ready for Andre's QC read on Thursday. The file has 6,969 records for 49 subjects and 183 accessions, cut-off June 30. The counts reconcile to all 8,153 rows in the LIS extract, and I rechecked every result and standard-unit conversion against the extract.

**Still to fill in:** the "Prepared by" entries in sections 1 and 9 are blank because they need a full name, signature and date. Andre's line and the release line are blank, as you asked.

**Please look at these before it goes out:**

1. **Two eosinophil results are negative, which isn't possible for a count.** They are M26-034884 (107-001, Week 4, -0.05) and M26-046348 (106-002, Week 12, -0.01). Both are final in the LIS, so I sent them as reported and noted them in the form's remarks. Could the lab check them? Any correction would go in the August transfer.
2. **One "not done" reason may touch the blinding.** At 101-004 Week 8, total and direct bilirubin go out as INTERFERING SUBSTANCE, as the spec requires. Our internal definition of that code includes lipemia, and the spec hides lipemia comments from Day 1 onward but not this reason. You may want to ask Victoria whether she's comfortable with it. I left it off the form.
3. **Jose's restricted file should include M26-042650 (104-007).** The log corrects that visit from Screening to Day 1, so I left its five lipid results out of our file. If he works from the uncorrected LIS visit, they would be missed. I left out 630 restricted records in total, which he can compare with his count.

**Corrections and results still pending:**
- **Corrections:** I applied all ten closed corrections that changed a value. RC-11 was closed with no change.
- **Open item (RC-12, M26-047174, 102-006):** its 28 records are sent as they stand in the LIS and listed on the form, with collection time still later than receipt.
- **Not final yet:** six results on two accessions, M26-047074 and M26-047174, wait for the next transfer.

If anyone opens the CSV in Excel, please don't save it. That can change the dates and trailing zeros, and the file would no longer match the size and MD5 on the form.

Files are in output/:
- CVN118202_HRL_LB_CUM_20260630.csv
- CVN118202_HRL_LB_CUM_20260630_DTN.docx
