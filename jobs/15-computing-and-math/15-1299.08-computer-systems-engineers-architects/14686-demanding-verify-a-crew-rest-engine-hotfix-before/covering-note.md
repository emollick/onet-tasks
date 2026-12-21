Rosemary,

**Go Wednesday night, but not the way it ships.** The memo, the workbook and Jeremy's test script are ready. I added two files that need to be on the ticket by noon.

**Please act on this today.** E216815 and E211783 finished a seventh day on Monday and need 72 hours. Today's engine gives them 48, so the board frees them early Wednesday, before the window. Hold both by hand until Thursday, 02:05 at Galesburg and 04:21 at Toledo. HF3 won't fix this.

I worked out the spec's answer separately for every tour in the feed and compared both engines with it:

- **As it ships:** HF3 counts evening starts on the wrong day. On the November 2 to 23 feed it missed the 48 or 72 hours on 39 tours and would have cleared one employee 62 hours early.
- **Why UAT missed it:** Jeremy tested the switches one at a time. This fault needs two of them on together.
- **With our settings:** two settings change. HF3 is still early on 41 of 4,087 tours, against 803 for today's engine. Four short desk rules catch all 41.
- **Desk load:** those rules would have meant 45 cases in 22 days, five on the worst day. That is right at Evelyn's limit.
- **Tickets:** two are fixed (4402, and 4471 except for one hour a year), three partly (4388, 4415, 4466), and two not (4430, 4459).
- **Earl's list:** 134 early starts by 77 employees in November.
- **Month totals:** the live file is short for 136 employees, by up to 62 hours. The corrected file has to go in with HF3.
- **Back-out:** Kestner's instructions would put all 256 employees on STOP. The memo has steps that work; I ran them on our real files.

Three things need an answer:

1. **Evelyn, by noon Wednesday:** can callers see day number, rest hours and last release on their screens? I assumed yes. If not, Crew Systems has to send each shift a list.
2. **Earl:** are my readings of the spec on D11 and D14 (defects sheet) right? Neither affects Wednesday.
3. **Miguel:** how does the scheduler set `--since`? I couldn't see it. The memo has a check after the second batch that nothing was counted twice.

To send Andrew his part, copy out only "HF3 defects" and "Feed rows for Kestner". The rest of the workbook is ours.

On HF3 with our settings, the script shows 18 known failures and no new ones. That is expected, and those are the ones to watch for in HF4.

Files are in output/:
- HF3_memo.docx
- HF3_findings.xlsx
- test_hos_engine.py
- ticket_files/hos_config_prod.json
- ticket_files/counters_corrected_2026-11-23.csv
