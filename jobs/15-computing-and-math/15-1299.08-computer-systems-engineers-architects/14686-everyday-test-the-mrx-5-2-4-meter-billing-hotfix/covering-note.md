Malia,

The answer is no: please don't install 5.2.4 on the 20th. Two of the five fixes work completely. The other three only partly work, and two of those break things that are right today. The CC-07 is filled in, with the reason and the May steps on the Summary page for Crystal.

| Fix | Result |
|---|---|
| Rollover | Works. The nursing home, 0305500-01, comes out at 477.25 CCF instead of NEG. |
| Meter exchange | Works. 0304934-01 comes out at 29.84 CCF. |
| Gallon rounding | Partly. The lines are right, but the total at the bottom no longer matches them, and the spec says Harbor CIS rejects the whole file when that happens. April is off by 0.04. It also failed in 10 of 12 months I made up. |
| Duplicate rows | Partly. The double lines are gone, but a technician's read is ignored when there is also an automatic row (even a failed one) that day. In April that puts 7 accounts on the wrong read; 0303041-01 would be 148.38 CCF instead of 46.25. |
| Evening reads | Partly. Route 10 (34 accounts) goes a day early again from November to February, because the winter clock change isn't handled. |

**May run:** stay on 5.2.3 for June 1. The steps are on the Summary page:
- Take any May 31 re-reads before 8 pm.
- Clear out rows the head-end sent twice.
- Work out by hand the NEG rollovers and any exchange where the multiplier or unit changed.

`check_month.py` in the zip can list the lines that need fixing. On April it found 19.

**Please check in April:** 5.2.3 gets mixed-unit exchanges wrong without flagging them. If you haven't already corrected these three, they went out low:

| Account | 5.2.3 gave (CCF) | Should be (CCF) |
|---|---|---|
| 0304076-03 | 15.53 | 21.77 |
| 0305340-01 | 17.98 | 31.66 |
| 0306889-01 | 20.88 | 24.12 |

**For Teresa:** the Issues page gives her the three corrections needed. I made just those three on a scratch copy and all 115 tests passed (5.2.4 as sent fails 33). She can rerun everything with one command. The zip includes your real April accounts and reads, with the street addresses blanked. Please make sure you're happy for Tidemark to have that. The other months are invented, so never load them into Harbor CIS.

**Limits and blanks:** I tested on a separate computer, not your server, and loaded nothing into Harbor CIS. On the CC-07, the tester's name, the test dates and Crystal's approval still need filling in.

Files are in output/:
- CC-07_MRX_5.2.4.xlsx
- MRX_5.2.4_test_files.zip
