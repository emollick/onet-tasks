Andrew, the program, the July 31 workbook, the test evidence and Charlotte's memo are done. The Stage 1 number won't be what Charlotte hopes: **central review confirms 4 responders of 24, and the protocol needs 5 to continue.**

Of the sites' 15:
- **4 count.**
- **4 are outside Stage 1.**
- **7 differ from us.** The memo explains each one.

**The 4 could still rise to as many as 7.** I used the export as it is and assumed none of these answers. The memo suggests Charlotte ask the committee to set a later decision date, which the protocol allows.

| Participant | Who to chase | What to ask for |
|---|---|---|
| 102-005 | Otis | Re-read T02 at W06 (recorded as 2.1 mm, between 28 and 20 mm) |
| 105-001 | Thuy | T03 at W12, which has no entry |
| 101-007 | Ethan, with site 101 | The W33 scan, due August 14–28, uploaded and read first |

- **Order matters with Thuy.** She reads 105-001 and also reviews the results before release. Please get her measurement before she sees the memo or workbook. Send both readers only the request, not what depends on it.
- **iRECIST doesn't change Stage 1.** It shows 6 of the same 24 responding, but the protocol treats it as exploratory.
- **Nothing goes to Charlotte yet.** The charter requires Wayne's review and Thuy's sign-off first. I left the memo date as "August 2026" for you to fill in.

**For Wayne:** all 41 treated participants and all 129 follow-up visits are worked by hand next to the program's answers, and they match. I corrected two of my hand entries along the way, and both are noted in the file. I also added a zip of test inputs so he can rerun the tests. The `RULES` tab lists ten choices I made where the charter and protocol are silent. One matters for Stage 1: I treated 105-001's missing reading as not evaluable.

**For Ethan:** run `python hb208_response.py <folder> <output.xlsx>`, with nothing to edit. He should put the updated data dictionary in the September folder, because the program reads the cutoff date from it. If the dictionary is out of date or missing, the program says so on the `ISSUES` tab. I ran it on Python 3.13 and only checked the code's syntax against 3.10, so he should try it on his own machine before September.

The `ISSUES` tab also has three overdue scans for Ethan and one iRECIST question for Thuy. None of these changes the July 31 Stage 1 count.

Files are in /work/output:
- hb208_response.py
- HB208-201_results_2026-07-31.xlsx
- HB208-201_test_evidence.xlsx
- HB208-201_Stage1_memo.docx
- HB208-201_test_inputs.zip
