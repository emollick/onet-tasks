**#data-warehouse**, Tuesday 14 April 2026

**Julia Henderson** 9:41 AM
I need a restart and recovery runbook for the nightly warehouse batch. Until now Ruben has answered every page. From Monday 4 May, Selam, Dylan and Dakota take it in weekly turns. They can use a terminal and psql. They have not read the batch code and they won't be reading it at 3 a.m.

It must cover:
- Every step, 010 to 170. Can it be run again, what has to be done first, the exact command, and the result that proves it worked. "Check that the data looks right" is not an instruction.
- Nights when the server goes down mid-batch, and nights that never ran.
- The latest time each step can be restarted and still make each delivery in the commitments workbook. Chicago time. Work from the slowest successful run of each step since the move to the new host (first batch date 14 March). No averages.
- The morning sign-off. Whoever is on call confirms the night before anyone uses the numbers.
- When to wake Ruben. Only if on-call can't fix it themselves and it can't wait until 8:00.

Word document, 20 pages at most, commands ready to paste. Someone who has just been paged must be able to use page one.

**Ruben Hudson** 9:52 AM
Everything is in the folder. Scripts and schema dump are what is running this morning. Step log goes back to 12 January. Tickets, host config, Ledgerline's guide and the GridBridge notice are there too, and Jeremy's 2023 runbook for reference. Restoring the database from backup is my own document. Leave that out.

**Julia Henderson** 9:58 AM
I want a new document, not an edit of Jeremy's.

Separately, one page to me, also in Word: what you found that should be fixed instead of written around, most urgent first. Keep that out of the runbook and don't change any scripts.

If the folder doesn't settle something, say so. Don't guess.

Both by noon on Friday the 17th.
