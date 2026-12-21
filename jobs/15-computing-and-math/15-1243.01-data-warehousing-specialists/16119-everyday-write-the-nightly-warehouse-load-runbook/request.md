Monday, June 22

Hi Winona,

Today is my last day before leave, and the warehouse is yours. Thank you for taking it on. It behaves itself most nights, I promise.

There is one thing I meant to finish and didn't: the runbook for the overnight loads. From July 1 Jack Dixon has the on-call phone. He is good with SQL Server but has never looked inside our warehouse, and until now the instructions have mostly been in my head. He needs something he can open at 3 in the morning, find the step that failed, and know what to do.

Please write it up as RB-07, Nightly Warehouse Load, in Word. Cover both jobs, the nightly load and the evening rack price load. Ravi's RB-03 is the layout Russell likes, so follow that.

For each step I'd like Jack to see:

- what it does, in plain words
- how long it normally takes
- whether it can simply be run again, and what to do first if it can't
- what usually goes wrong and how to fix it, with the commands ready to paste
- for the nightly load, the latest time he can restart from that step and still have the marts ready for the 5:15 refresh. Use May, and add up the slowest good time for each step still to go. Sundays need their own times.

He also needs to know how to start over from the top, how to catch up a missed night, how to check in the morning that it really worked, and who to tell and when.

I've left you the job script, the procedures, May's job history, my incident log, my notes and an email from Yolanda and Edward about what they need. I never wrote down which steps are safe to run twice, so go by the procedures for that.

Russell will sign it on Monday the 29th, so please have it to him by Friday.

You'll be great at this. Thank you, truly.

Nadia
