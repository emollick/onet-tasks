Victoria,

The new dispatcher, the results file and the board note (three pages) are ready. George's 32 workers does not fix the backlog.

**Needs doing today:** HCHE takes 15 business days to add connections. A CR-7 form received by 14:00 on Monday, May 18 gives us more on June 9. No date we can still make gets them by June 1. Ask for three and we open two. I have not sent it.

STAT results on time, all clients (standard is 95% within 15 minutes):

| Traffic | 16 workers | 32 workers | New design |
|---|---|---|---|
| May 4 | 85% | 87% | 100% |
| May 11 | 72% | 75% | 99% |
| May 4 + June | 41% | 40% | 100% |
| May 11 + June | 29% | 29% | 99% |

- **Why 32 fails:** HCHE takes one result at a time, about 6.5 seconds each, and the workers all end up waiting for it. On these two Mondays, 32 workers also doubled the number of charts left showing an older result.
- **The new design has one limit in June:** with all three groups on HCHE's one connection, about 40% of HCHE's routine results miss the hour.

**What I recommend**
- **May 30:** install the new dispatcher.
- **June 1:** move only Bastrop. It stays inside the standard, but narrowly: the longest routine wait was 53 minutes against 60. If HCHE ran 10% slower, it would miss.
- **June 15:** move Slaughter Lane and San Marcos. Patricia has to agree to that.

**Prediction against measurement:** 98% of the lines in `results.csv` came within one point. The note lists where they disagreed, mainly Onion Creek's outage and the clients that refuse results.

**What you should know before Tuesday**
- **SQL Server is untested.** I had none here, so the new dispatcher has only run on SQLite. The note asks Teresa to approve on condition that a rehearsal on T1 passes by May 28, and says you will report the result to her.
- **The replay ran on a simulated clock.** I checked it against real network connections for the worst hours of May 11, and it agreed.
- **Some patient results need checking now.** On those two Mondays clients refused 40 results that our log calls delivered, including two critical finals: 26124-06320 (Kyle Crossing) and 26131-07647 (Pecan Springs). Another 32 HCHE charts got an older result after a newer one. They are all in `results_to_check.csv` in the zip.

My assumptions, the steps for Carl, and the cause of each ticket this month are in the README.

Files are in output/:
- resultpump4.zip
- results.csv
- design_note.docx
