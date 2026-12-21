Susan, I've finished the baseline (seven pages, the November page last) and the workbook behind it. To check a figure, look up the Ref. beside it on the workbook's Figures sheet. November refs start with N and are on the NOV model sheet.

**November 14: no.**
- **What gives out first:** the web server, at about 160 bidding pages open. We expect about 700. On September 19's pattern it fails around 8:15 AM, before the first lot closes.
- **Why:** it is what stopped the pages on September 19. The overnight photo job uses up the server's reserve before the sale starts.
- **What fixes it:** three changes by October 22, then a rehearsal October 27. All three are needed, because the database is the next thing to fail. The capacity figures are estimates scaled up from September 19, and the rehearsal is the proof.
- **What Gary has to accept:** about 15 minutes of downtime at 5:00 AM on October 22, and a higher monthly server charge. The price isn't in the folder.
- **October 17:** it needs nothing. Change nothing before it.

**The list you sign**
- **Last year's rule:** it would have left off 130 bidders who placed 23% of September's bids. Many were on older iPads that report themselves as Macs.
- **What the list covers:** every kind of device seen in September. No livestock video sale ran that month, so those bidders' machines aren't counted, and the document says so.

**Before it goes out**
- If the contractor gets the workbook, delete the three orange NOV sheets first. Nothing else depends on them. Bidder numbers are already replaced with random keys.
- The contractor is held to the figures from before 12:13 PM on September 19, when the site was working. Later ones are marked "held."
- I dated it October 15 and left off a preparer's name.

**Two things for Marcus, not in the document**
- The server has a nightly job called `logs-to-s3.sh`. The September 19 logs we think are gone may be in that storage.
- The commission report's query doesn't exclude voided bids. Someone should check that it isn't overstating commissions.

Files are in output/:
- Technical_Baseline_Sept_2026.docx
- Technical_Baseline_Sept_2026_Workbook.xlsx
