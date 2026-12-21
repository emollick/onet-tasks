Malia,

Homework 4 is ready: the handout, the key for Anita, the two lab scripts and a one-page reply to Karen. The reply can't confirm Karen's headline. **Jose's trace shows Repeatable Read would have prevented two of the four discrepancies, not all four.**

| Record | What the trace shows | Prevented by Repeatable Read? |
|---|---|---|
| 1. Cabbagetown | The payouts overlapped, and both were already at Repeatable Read. This is write skew. | No |
| 2. Old Fourth | Lost update, as Jose says. | Yes, but the fee must then be run again |
| 3. Westview | Nothing was overwritten. The payout was refused with a 40001 and never run again. | No |
| 4. Payout report | Two payouts landed mid-report. They explain the whole difference. | Yes |

Jose used the times from one server whose clock was 2.4 seconds ahead. I tested his four changes on PostgreSQL 16:
- **Change A** works for records 2 and 4.
- **Change B** is rejected as written, but works once it locks the rows first and the refused payout is run again.
- **Change C** fails on every try.
- **Change D** would have stopped nothing.

Learners test the changes instead of showing that each one closes the gap. Jose should hear this before his November 9 release.

**Dates:** it goes out Tuesday, October 20, and is due Thursday, November 5. With your revised schedule, month-end close and Test 2, that is the only due date that fits. It depends on row locks being taught on October 20; if that slips, October 22 is the last possible release date. Planned time is 4 h 35 min, against the five hours allowed.

**Moved to Homework 5:** the deadlock problem, because you teach that on November 5. The code for Change C also waits for your November 10 class, though I haven't assigned it to a homework. Homework 4 covers the idea in words.

**Before you send or teach:**
1. **Correct the sessions 15–17 handout before Thursday's class.** Part 3 says the snapshot is taken when the transaction starts. PostgreSQL takes it at the first read. Homework 4 corrects this.
2. **Run `hw4_instructor.sql` once on the lab server.** I tested both scripts and every lab step on a local copy with the learner settings, not on the lab server itself.
3. **Keep the key away from learners.** It links the invented names to the real ones.
4. **Check the reply before it goes.** It is written in your name, commits you to deadlock in Homework 5, and asks Jose for corrections by noon on October 20.

Files are in output/:
- HW4_handout.docx
- HW4_instructor_key.docx
- hw4_load.sql
- hw4_instructor.sql
- Reply_to_Karen_Armstrong.docx
