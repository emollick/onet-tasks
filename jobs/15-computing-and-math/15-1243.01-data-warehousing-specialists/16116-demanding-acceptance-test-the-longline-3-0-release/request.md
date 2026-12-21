Hi,

Emeka here. I'm off from tomorrow (baby came early, all well!) and Longline 3.0 is landing with you. Sorry, I'd barely unpacked it.

Short version: Longline is our nightly warehouse loader. Production is on 2.6.4. Dmitri's team has built 3.0 and rc2 is the one they want to ship. It needs acceptance testing by us first, and Change Board decides on Thursday 12 March. Arthur Greene chairs it and wants our report by 10:00 on Wednesday the 11th.

It all runs on a laptop with plain Python. You've got both versions, the production feeds.json, a warehouse snapshot from after the 22 February load, and eleven nights of landing files. Copy the snapshot before you touch it, I learned that the slow way. Ruth's requirements are the yardstick. Release notes, the dev team's unit test output, the cutover plan, the production run log and a couple of emails are in there too.

What I'd planned to hand over:

1. Test report for the Board, Word, five pages at most. Start with the answer: does rc2 go, which of the options in the cutover plan (A, B or C), and on what date. Then what that rests on, and what has to happen next, who does it and by when. The Board aren't database people. Linda Austin in Settlement will read it too, and she wants dollars.

2. Test log, Excel. Every case you ran, the requirement it covers, what you expected, what you got, pass or fail. A sheet for defects that Dmitri's developers can work from without ringing you. And a sheet on where 2.6.4 and 3.0 come out differently over the eleven nights: which one is right, and what the difference comes to.

3. Your test scripts and any data you made up, in a zip, with one command that runs the lot. Pedro will use it on the next build.

Please don't patch rc2 itself, fixes are Dmitri's. If you want to show him a fix, put it in the defects sheet.

Oh, and Arthur likes option B, he'll ask about it. The cutover plan also has a runbook tab I hadn't got to yet, and it's part of what we're signing off.

Nobody's around for questions before the 11th (Dmitri's travelling, I'll be up to my elbows), so if you have to assume something just say so in the report.

Thank you, I owe you a very large coffee.

Emeka

Emeka Peters
Data Platform, Skerry Pacific Seafoods, Seattle
Friday 6 March 2026
