**From:** Brenda Clark <brenda@simsbayoumicro.com>
**To:** Keoni Singh <keoni@simsbayoumicro.com>
**Date:** Monday, March 16, 2026, 9:22 AM
**Subject:** query script for Larry's numbers

Hey Keoni,

Larry Harvey at Palmetto Bend wants his Q1 numbers, and he wants the same thing every quarter from now on. His email's in the folder, three questions, pretty clear. Since Tyler left we've got his old SQL and nobody who loves it, so I'd like you to write us a proper query script against the lab database and use it to answer Larry.

What I need back:

1. **The script.** Python, with pandas if you want it, reading `sbm_lab.sqlite` and never writing to it. Client code and round codes go in on the command line, a CSV comes out. Teresa's going to run it for Chocolate Bayou (CBR) as soon as you're done and for everybody after that, so it can't be wired to Palmetto Bend. Put a few lines at the top, or a short readme, on how to run it.
2. **The bug list.** Which names count as sulfate reducers, methanogens and other sulfide makers, in its own CSV that the script reads. We've never had one written down. Use what you know, and cover more than what happens to turn up at Palmetto Bend.
3. **The results for Palmetto Bend (PBM).** The script's CSV, one row per tap per quarterly round, all three rounds, with the change from the round before. Columns are your call, but I want to be able to tell from the row itself why a number is or isn't there.
4. **A note to Larry.** Word, one page, two at the outside, from me. Answer his three questions so he can act on them. He's a pipeline guy, not a biologist. He'll have the October report open next to it, so if anything we told him then has changed, say so and say what it means for him.

Skip acid producers this time. Nobody's asking.

Everything's in the folder: database, Tyler's notes and SQL, the qPCR SOP, the October report, Latoya's tag list. Friday's fine.

Thanks!
Brenda
