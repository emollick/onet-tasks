Hi!

I'm off to the routing project as of tomorrow, so sysdata is yours now. Sorry in advance for the state of my desk, the good snacks are in the bottom drawer.

January's extracts are in from Anita but I haven't loaded them. Up to now I've done it by hand every month (import, fix, paste into Excel, swear), and I'd love for you not to inherit that. So what's needed is:

1. A Python script that loads a month of extracts into `sysdata.db` and then writes the monthly pull. February should just be a matter of giving it a different month. It also has to be safe to run twice, because I have absolutely run things twice. Keep the queries in a .sql file next to it, since Carolyn likes to run them herself.
2. January loaded.
3. The January pull, `sysdata_pull_2026-01.xlsx`. Same four tabs and columns as December, plus a new Requirements tab.

The new tab is for Carolyn Hill. She's sizing up the Laurel Gap stores and has a list of 25 requirements (`laurel_gap_requirements_v3.xlsx`). For each one she'd like the measured value for November, December and January side by side, the target, the January margin, and met or not met on January. Please put her list in the database as its own table too, so she can join to it.

She only needs the numbers. What to do about them is her meeting, Thursday the 5th, so please get it to her by Wednesday end of day.

So that's four things to hand over: the script (.py), the queries (.sql), the updated `sysdata.db` and the January workbook (.xlsx).

My notes are in `repo_notes.md`, with every definition I use and the odd bits about January at the bottom. December's workbook came straight out of what's in the database now, so if your script gives you the same December, you're good.

Oh, and Anita says the February files will have the same layout.

Thanks a million,
Oscar Ross
Merchandising Systems, Henry Fork Wholesale Grocers, Hickory
