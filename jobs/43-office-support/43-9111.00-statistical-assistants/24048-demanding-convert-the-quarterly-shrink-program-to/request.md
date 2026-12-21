**From:** Kelly Turner, Inventory Control Statistics
**Date:** Tuesday, July 14, 2026, 9:12 AM
**Subject:** FW: Q2 shrink accrual

Hey, this one's yours if you're up for it. Background: our SAS license ran out June 30 and nobody renewed it, so Larry's old shrink program is just a text file now. I need it rewritten in Python.

Make it a straight conversion. Whatever SAS would have given us for Q2 is what the new one should give us, same four output files, same names and columns. Judy's going to schedule it, so it has to run like this and work for any quarter:

`python shrinkq.py 2026Q2`

Her box has Python 3.11 with pandas, numpy and scipy, and that's it. Let the input and output folders be settings.

Everything I've got is in the folder: Larry's two SAS files, the log and listing from the April run, the Q1 and Q2 data, the rate history, Graciela's methods write-up, and Reggie's email about the Q2 files. April was the last time it ran in SAS, so that's your yardstick.

Send me back:

- `shrinkq.py`
- the four csv files for Q1 and the four for Q2
- a note in Word, two pages tops, that I can pass to Marisol and Graciela. Tell them what the Q2 number is, how you know the program's right, and anything they ought to know before it gets booked. Marisol isn't a programmer, so plain English please.

I'm out at the Ames warehouse most of the week and won't be much use on questions. Use your judgment and say what you did.

Thanks!
Kelly

---------- Forwarded message ----------
**From:** Marisol Fernandez, Inventory Accounting
**Date:** Monday, July 13, 2026, 4:38 PM
**To:** Kelly Turner
**Subject:** Q2 shrink accrual

Hi Kelly,

Checking in on Q2 shrink. I'm booking it Monday the 20th and need the department accruals and the region split by then, same layout as always. April was $9,539,200 for the chain, so I've penciled in something in that neighborhood plus a bit for the Halvorsen stores.

I heard SAS went away. That's fine by me as long as the new version gives the number the old one would have. The outside auditors will ask, and I don't want to be explaining a method change in the middle of the year.

Thanks much,
Marisol
