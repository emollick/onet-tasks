Hi Aaron,

We'd be glad to have you again. The design specification and the budget workbook are done. Both are first drafts and haven't had a second review, so please have Steven and Wei read them critically before June 8.

On paper the design meets every requirement in revision B:

| Budget | Result | Your limit |
|---|---|---|
| Parts per board at 100 | $119.15 | $125 |
| Flash / RAM free | 57% / 42% | 30% each |
| Processor, busiest second | 29% | 50% |
| Battery, busiest 30 days | 58 days | 42 days, about 50 with margin |
| Cellular, busiest 30 days | 315 MB expected, 383 MB if every file packs badly | 400 MB |
| Card, busiest 90 days | 14% of 8 GB | 100% |

The busiest stretches in the log are both unit 2-07 at the Terminal dock pile job. It logged 2,067 events in 30 days, more than three times any other unit's recorded time.

**I need two answers from you before June 8:**
1. **Can your server unpack our event files?** Sent unpacked, the busiest month would be about 550 MB, over your SIM plan. The design compresses each record with nothing lost, so the server, or a step in front of it, has to unpack them. The format is in section 8.
2. **Is a gap of about 7 seconds acceptable when a software update restarts the unit?** Your "no gaps" rule doesn't mention updates. I assumed yes, with the gap logged and never during an event.

**Other points to know:**
- **Self-test:** the 05:30 pulse is strong enough to set off the beacon, so the trigger and alarm are masked for about 2 seconds. Recording continues.
- **Parts:** every part is on Marvin's shelf in enough quantity for 60 boards. Please ask him to reserve them now.
- **Bench checks:** the main ones are the satellite fix time, the input voltage drop, fuse inrush, the height of two large capacitors, and repeated battery pulls. Section 12 lists them with suggested names.
- **Workbook:** the formulas are live, and blue numbers are the ones Liam can change. The number of sending sessions for each hold time is a fixed table I worked out from the log, so it won't update if the log data changes.

Best,
Albert

Files are in output/:
- CVM-3_design_specification.docx
- CVM-3_budgets.xlsx
