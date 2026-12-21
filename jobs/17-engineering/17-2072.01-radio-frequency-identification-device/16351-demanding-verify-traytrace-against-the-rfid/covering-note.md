Betty, Sean,

The verification of TrayTrace 3.2.0 is in two files: the report (five pages) and the workbook.

**No feed can be connected on November 9 as 3.2.0 stands.** All five can still go that day on a corrected release, 3.2.1. It has to be on your staging Gateway by 6:30 am on Wednesday, October 28, and our verification of it has to reach you on Tuesday, November 3. There is no spare day after that. Joe has not estimated the changes; we assumed two days is enough.

Of the 45 requirements:

| Verdict | Count |
|---|---|
| Conforms | 28 |
| Conforms under deviation | 1 |
| Does not conform | 15 |
| Not demonstrated | 1 |

- **FCC limit:** By calculation, our shipping door reaches 37.1 dBm EIRP when a count is short; the limit is 36.0. Maumee has to correct this now, whatever you decide about connection. It is a one-line settings change, and the files do not show it as done.
- **Withheld list:** 585 of the 2,218 live trays carry an EPC that cannot be relied on. The causes are a wrong trauma prefix and lost leading zeros.
- **Packing feed:** At first, about half the case events would be kept back because one tray in the case is on the list. If that is too much, you could hold packing and connect the other four feeds.
- **Joe's self-assessment:** We differ on 14 results. On 13 we are stricter. The other is E-02, which he failed and which conforms.

What we need from you:
1. **By October 27:** Can you confirm that switching the address from staging to production, and updating the withheld list, do not count as new releases under section 3.9? We assumed they do not; otherwise each needs another 72 hours on staging.
2. **By October 27:** Which Gateway answers mean "invalid event"? We assumed 400 and 422.
3. **By 8 am on November 3:** Please send us the staging capture for October 28 to November 2.
4. **By November 6:** Please decide the first deviation request, for permanently locked tags already on 566 trays. The second, extending DEV-0117, can wait until December.

We worked from the files only and did not inspect readers, tags or the live server. The GS1 standards and FCC rule were applied from working knowledge, because their texts were not in the files. The verifier's signature line in the report is blank and needs signing.

Files are in output/:
- TrayTrace_3.2.0_verification_report.docx
- TrayTrace_3.2.0_verification_workbook.xlsx
