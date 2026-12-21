Teresa, Jamal,

The program and the finished report for April 13 through 19 are ready. I recalculated the queue, hourly and representative figures and the callback list separately from the export, and they agreed.

**The week, all four queues together**

| | Result | Target |
|---|---|---|
| Calls offered | 1,873 | |
| Service level | 68.1% | 80% or more |
| Abandoned rate | 8.7% | 5% or less |
| Average wait to answer | 0:47 | |
| Longest wait | 8:10 | |

- **By queue:** only General Homeowner Services met both targets. Architectural Requests was weakest, with a 52.7% service level and 17.1% abandoned.
- **Thursday the 16th:** this was the worst day, with 71 of the week's 163 abandoned calls. Service level was 14.6% in the hour from 1:00 p.m. Six of the seven representatives took queue calls that day; on the other weekdays all seven did.

**Teresa, before you use it**
- **Lower totals than before:** the Queue Activity screen counts a call again when it rolls over. By its method this week would show about 2,008, against 1,922 here (1,873 offered plus 49 short hang-ups).
- **Callback list:** it has 64 numbers. Three more abandoned calls came from withheld numbers and are noted below the list. As of 5:00 p.m. Monday the 20th, where the export ends, none of the 64 had been reached. Anyone reached since then will still be on the list.
- **Two numbers to consider adding:** the phone system cannot tell a person from an answering machine. 725-555-3206 and 702-555-1307 are off the list only because we called and the call was answered, but those calls lasted 21 and 16 seconds.

**Jamal, for the reporting PC**
- **Testing:** I ran it on Python 3.12 with openpyxl 3.1, but on Linux, so please run it once on the Windows PC. It does not use pandas.
- **Export days:** the export must run through the Monday after the week, as this one does. The program refuses a file that is cut short or does not cover the week. The instructions at the top explain this.

**My readings of the requirements**
- "One of us called" means a call from any staff extension.
- If a queue is missing from the setup list, its calls appear under the queue number, count in the totals and are flagged. Nothing was missing this week.
- Average times are rounded so that talk, hold and wrap-up add up exactly, which can move one of them by a second.

Files are in output/:
- phone_report.py
- Phone_Report_2026-04-13.xlsx
