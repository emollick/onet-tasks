Christina, the memo, the workbook and the two retest files are ready.

**Does the software work?** No. The doors read 99.8% of what went through them, which meets the contract. But TideTrack put only 93.3% on the right shipment with the right serial number, and the contract requires 99.5%. I make it 16 tests passed and 10 failed. That looks close to Raymond's 17, but nine individual results change. Of the 17 ship notices (ASNs) it released on its own, six were wrong, with no alert. I found six faults, and five are Severity 1. The contract doesn't let us sign with even one Severity 1 fault open.

**Will the setting change fix it?** No. It fixes none of the six faults and clears one of the eight failures. It also makes iced product worse, and accuracy drops to about 92.1%.

**Do we sign?** Not by October 30, and no cutover on November 1. The clocks also go back that night, and 4.2 is fixed on summer time. The earliest date is **Sunday, November 15**, and only if a corrected build passes the retest by November 12. After that the dock freeze pushes it to **Sunday, January 10**. There is no spare day before November 15. Sending the fault list today instead of Friday would gain one.

**Before you use these**
- **Clock fault:** this comes from the settings file. An October test could not show it, but the retest will.
- **Setting change figures:** these are predictions. They come from my model of 4.2, which matches every item and time in the October 13 output.
- **Network dropout fault:** I graded this Severity 1 although both loads were held on the day. A shorter dropout would send wrong times with no alert. If Gregory argues for Severity 2, the answer on signing is the same.
- **Retest files:** I checked these against the spec with my own program, not on TideTrack. Five checks must still be done live on the dock, and they are listed in the workbook.
- **Blanks to fill:** the "From" line on the memo, and the date sent on the fault list.

The whole workbook can go to Quayline along with the two retest files. Keep the memo internal, because it covers costs and what to ask Gregory for on Friday.

Files are in output/:
- TideTrack_4.2_acceptance_memo.docx
- TideTrack_4.2_test_review.xlsx
- retest_reader_log.csv
- retest_dock_schedule.csv
