Wanda,

The decision memo, the workbook (review log and run sheet) and the chart for Operations are done. The memo's signature line is blank.

**Decision:** only the move to the new bank connection goes in Saturday night. If the conditions below are met, I expect the 24th and the 31st to pay correctly.

| Request | Decision |
|---|---|
| CR-2310 bank file, CR-2312 schema, CR-2315 schedule | Approved with conditions, bank parts only |
| CR-2307 faster gross pay, CR-2304 two-hourly punches, CR-2291 punch trim | Not approved |
| Charts SC-2607 | Not approved |

- **It can be split.** Ethan read the bank's cut-off as Tuesday 23:00. It is Wednesday 23:00 for Friday pay, so the bank file does not need the faster gross pay program.
- **The bank job as scheduled could have paid everyone twice**, about $10.1 million extra. New settings fix this, and the run sheet says nobody resends until the bank confirms it has no file.
- **The $66,533.59 test difference is lost overtime, not rounding.** I recalculated District 14, and the faster program shorts 26 of its 521 people.
- **The punch trim would delete records New York requires us to keep for six years.** Counsel should confirm the period.
- **The check issue file and Treasury's balance file were left off the bank move.** They are now in.
- **Anita's open defect, D-118, is not a defect.** The program is right.

**Conditions before 22:00 Saturday:**
- The new bank program has only been tested against a simulator. It must send a test file to the bank itself by Saturday noon. If that fails, the 21st runs on the old service as it did last week.
- I had no source for the check and balance programs, so their sign-on to the new connection must also be tested.
- I ran the reduced schema script on a small test database only. Eric still has to rehearse it.

**What may come to you:**
- If a bank test fails, I will need your approval for a change outside a window before 27 July.
- Guadalupe's supervisors will not get two-hourly punches in July. The earliest is 23 August, after the 22 August window.

Files are in output/:
- Release_26.07_decision_memo.docx
- Release_26.07_review_log_and_run_sheet.xlsx
- Batch_chart_Tuesday_21_July_2026.pdf
