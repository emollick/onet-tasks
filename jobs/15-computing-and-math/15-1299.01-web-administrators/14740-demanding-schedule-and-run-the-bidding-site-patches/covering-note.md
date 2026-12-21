Justin,

The letter (2 pages), the patch schedule and the run sheet (12 pages) are ready. The letter and schedule go to Ms. Webb; the run sheet goes to Nicholas only.

**Before 5:00 p.m. today**
1. **Put the BidFrame block in before you send the letter.** The letter and schedule say it is in force today, and I can't make that true from here. It is step T1 in the run sheet: start at 3:15, then check Comal Ridge's 4:10 feed pull. If the block isn't working by 4:45, don't send the letter as written.
2. **The letter must arrive by 5:00.** After that it counts as Wednesday, and you lose Sunday for BidFrame.

**The plan**

| When | What | What bidders notice |
|---|---|---|
| Wed Mar 11, midnight to 5:00 a.m. | Six fixes on all 14 servers | Seven breaks, each under 60 seconds |
| Fri Mar 13, early morning | BidFrame database work while the site runs | Nothing |
| Sun Mar 15, 1:30 a.m. | BidFrame 7.4.3 | 17 minutes down |
| Fri Mar 20, 1:30 a.m. | BidFrame fallback | Same |

nginx has been fixed since February 22. BidFrame will miss its March 13 deadline, so the letter asks for a deferral.

**Where I departed from Nicholas's notes**
- **OpenSSL is not done.** Only web2 is finished. Twelve servers still run the old copy, and lb2 never got the update. Reporting it closed would be a material breach.
- **BidFrame needs 17 minutes, not ten.** About 2,400 lots will be open, against 412 on staging. March has 21 minutes left.
- **December's steps would now cause outages.** Rebooting redis1 would sign everyone out, and rebooting db2 would stop bids.
- **Settlement now starts at 3:00 a.m.**, because the clocks changed.
- **The first quiet period starts Wednesday at 10:00 a.m.** Comal Ridge has 26 lots in the March 12 sale.

**For you and Nicholas**
- **Private reserves:** the export also printed reserve prices marked private, with no sign-in needed. Should consignors be told? The letter says only that the column will be blank from Sunday.
- **Other consignors:** they need notice of Sunday too. Those using the old feed address are cut off until then.
- **Promises in your name:** the letter commits you to written confirmations by 5:00 p.m. Thursday and Monday. Thursday's must also say whether our logs show any attempt on the export.
- **Gavelworks:** book their engineer by noon Thursday.
- **Phone numbers:** Nicholas needs to add your team's to the run sheet. They weren't in the folder.

I tried the main database and Redis steps on small test copies, not on your versions or data. I could not test the load balancer block or any BidFrame command. Thursday's staging rehearsal is the first full BidFrame test. The run sheet lists my other assumptions.

Files are in /work/output:
- Letter_to_Comal_Ridge_2026-03-10.docx
- Patch_Schedule_2026-03-10.xlsx
- Run_Sheet_for_N_Murray_2026-03-10.docx
