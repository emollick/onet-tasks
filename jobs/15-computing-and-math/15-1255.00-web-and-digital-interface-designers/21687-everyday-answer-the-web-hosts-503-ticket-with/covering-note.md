Deborah,

The ticket reply and the evidence PDF (3 pages) are ready. Nothing has been sent. The reply is under the portal's 5,000-character limit.

**It's their setup, and the numbers don't support Pro.** Since the July 8 move, web12 has been running us on Basic plan limits while we pay for Plus:
- **Page requests:** we get 4 PHP workers instead of 12, so visitors queue and then see a 503. Lucas is right that we hit the limit, but it's the wrong limit. The July 2 newsletter hour was our busiest on the old server. It used 8 workers and had no errors.
- **Speed:** pages take 4.6 times as long to build, most likely because the Redis cache isn't running and another cache (OPcache) is half the size.
- **24x36 maps:** they need 171 MB of memory, and web12 allows 128. Plus allows 256.

That they missed applying our Plus settings in the move is my inference. The reply asks them to confirm it.

**Deadline in the reply:** 5:00 PM ET today. It asks for Sev 2 and Tier 2, because Lucas can't change server settings. Sev 2 promises an engineer within 4 hours, so please get it posted by 1:00 PM.

**Credit: $19.75 so far.** That is 82 qualifying minutes, or five 15-minute blocks at 5% of $79 each. Two of the outages are exactly 5 minutes, the minimum that counts. If they reject both, it drops to $15.80.

**On our side:** nothing that caused this. We keep trail status out of the page cache on purpose, which adds load, and the reply says so. Two harmless theme notices also need fixing.

**Check the refunds.** Deepa refunded 17 orders through July 19. The logs show 57 different order numbers with failed 24x36 maps by then, and 65 through last night. Some may be retries or unpaid, so she should compare them with the refund list. The $612 already refunded isn't covered by their credit terms, so I left it out of the claim.

**Question for you:** if they haven't confirmed the fix by this evening, do we hold tomorrow's newsletter? I would hold it. Nothing in the logs suggests tomorrow would go differently from the last two. Sending in small batches is the fallback, but it's untested.

Files are in output/:
- TSH-48213_ticket_reply.txt
- TSH-48213_evidence.pdf
