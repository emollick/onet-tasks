Hi Priya,

The package is ready for the October 22 board: the change plan, the numbered SQL, and your one-page note. I haven't sent anything to Gerald yet.

**The real date is Wednesday, November 25, the day before Thanksgiving.** Since August some lanes have been sending the same trip twice, and each repeat uses up a number. Segment 4 then adds 35 percent more traffic from November 14. Invoice line numbers run out around January 9, so the same work fixes both.

**What gives**
- **One night becomes two:** Sunday, October 25 and Sunday, November 8, from 1 to about 4 a.m. There's only disk room to rebuild one of the two big tables at a time. These are also the only two open nights before the numbers run out.
- **Reporting falls behind on both weekends.** It is current again by 8 p.m. each Sunday.
- **Someone will notice a little.** Drivers won't, but trip and invoice lookups are off during those hours.
- **Every existing trip keeps its number.**

**Samuel's idea is a no, even as plan B.** The interop hub refuses files whose numbers go backwards, so you'd lose the tolls other agencies owe you.

**What I need from you**
1. **By this Friday, October 16:** ask the Lone Star hub to move Sabine Pass to "storage profile C". Only BCMA can ask, and it takes 20 working days. October 26 is the last safe date.
2. **By October 22:** your OK on the plan.
3. **On October 28:** your written OK to delete the old trip table early. Without it by noon on November 5, the second night can't happen.

**What isn't settled yet**
- I ran all the scripts, including the backouts, on small test databases and took both counters past the limit. The full-size timings come from Samuel's log, and a few steps he didn't time are my estimates. The plan calls for a full staging run before the board meets.
- The nightly billing program can't read the longer numbers yet. Its fix has to move up to the November 11 release, and Anna needs to hear that by November 6.
- The plan asks the board to hold November 22 as a spare night in case we lose one of the two.

Tuan

Files are in /work/output:
- CHG0051877_Change_Plan.docx
- Note_to_Priya_Mendez.docx
- sql/ (01 to 29 in running order, 90 to 94 for backout and fallback)
