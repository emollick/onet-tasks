Melissa, all four pieces are done, plus Anita's. Version 1.0 is ready for Graciela's team. Working through the pilot also turned up problems that need attention this week.

**First**
- **Send Doris her notice now.** For 16 pilot customers, anyone holding the ledger can work out one reading or curtailment figure. Separately, the Twin Ports event totals were visible to the other two aggregators and fail the 15/15 test. The practice gives two business days from finding it.
- **Take `pilot_meter_keys.csv` out of the shared folder.** Those keys are retired, but they still open every pilot reading on the ledger. I used them only to check the ledger against the meter data, and none of the files contain them.

**What the pilot shows**
- The pilot's settlement checks could have been passed with any total, so Brenda shouldn't describe the pilot as verified. The final readings do match the meter data, and I found no sign of tampering.
- The pilot underpaid by **$392.43** (paid $19,499.06, due $19,891.49). It let one customer's extra usage reduce the credit for others, which Rider FH doesn't allow.

**Anita**
- Her workbook has all 18 final credits, but they can't go to aggregators by event or onto the pilot ledger. Set beside the totals already there, they expose a few customers' usage.
- Northbeam and Twin Ports can each get one season figure. Harborline's correction has to wait. I suggest paying it inside Harborline's first season 2 settlement.
- Draft statements are ready, but hold them until Doris agrees.

**Attachment B**
- Everything the Commission requires is in. Beyond that, only baseline and actual for Harborline and Hermantown can be printed.
- Before filing, Joe should delete his "What we need" tab and the "DRAFT shell" line. I left both in.

**Reference code**
- All 18 settlements pass under 1.0, and a separate checker in Go agrees. Nothing has run on Fabric yet, so the size and timing figures are estimates for the September test to confirm.

**Before you send things on**
- The memo, notice and statements have blank date lines. The memo and notice also need a "From".
- The decisions for Brenda, Joe and Doris are on page 2 of the memo. My assumptions are in section 14 of the spec.
- Don't pass `internal_figures` on with the code.

Files are in `output/`:
- FlexHours_protocol_v1.0.docx
- Memo_Flex_Hours_1.0.docx
- Privacy_notice_pilot_ledger_INTERNAL.docx
- season_report_attachment_B.xlsx
- reference_code/ (start with README.md; test vectors are in vectors/)
- internal_figures/ (Anita's workbook)
- statements_for_Anita/
