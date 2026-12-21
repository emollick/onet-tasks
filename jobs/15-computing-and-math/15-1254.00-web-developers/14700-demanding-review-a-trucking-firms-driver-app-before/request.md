**From:** Rosa Fowler <rfowler@clinchridgefreight.com>
**Sent:** Monday, March 16, 2026, 8:52 AM
**Subject:** DriverLine 3.9 review, for Thursday's board

Morning! Hope the weekend was good. I got about half of mine done, the other half was the gutter.

So, DriverLine 3.9. Can you do the code review on rc2? It's Josiah's release, the one where drivers can file detention from the dock with no signal. He's in Memphis all week on the dock scanners, so don't wait on him. His write-up is in the folder (PR-1187.md) and he's pretty thorough.

Edward's change board looks at it Thursday at 10 and I need to tell them something they can act on. We're aiming for the March 29 window. The new detention pay starts April 1 and drivers have been told, so Adam is, let's say, keen. If the answer is no, I need to know what would make it a yes, and by when.

What I need from you, by end of day Wednesday:

1. A note to the board, Word (.docx), two pages tops. Your recommendation and why, in words Edward and the payroll folks can follow. It goes out under my name, so write it so I can just forward it.
2. The findings log, Excel (.xlsx). Our usual, per WES-07.
3. A patch (.patch) against rc2 with whatever you'd insist on before it goes live. Finished code please, Josiah will apply it from his hotel and cut rc3 that night.

Everything's in the folder: source for the app, the service worker that's live now, the CI log, Priya's test results and scans, and Anthony's tablet and browser numbers. WES-07 is in there too, since we changed it in January and I can never remember what it says about late changes.

Oh, and the source is flat in one folder because I dragged it out of the repo by hand. Paths in the patch can just be the file names, he'll sort it.

Coffee's on me Thursday either way. Thank you!!

Rosa

Rosa Fowler
Manager, Web Engineering
Clinch Ridge Motor Freight, Knoxville, TN
