Karen, the April record (STR-2026-04) is done as a Word document. It keeps March's sections, numbering and way of counting. April 14 is a new section 8, so sections 1 to 7 line up with March in the binder. Larry's decision is on page 1.

**Sale 214, for Larry on Friday (about $77 extra in May)**

| Item | Cost | Why |
|---|---|---|
| **Buy:** larger web servers, May 16–22 | $22 | At the 540 bidders Lucas expects, the present ones would go over our act limit. |
| **Buy:** 50 GB more disk on each web server, by May 12 | $10 a month | The new zoom viewer's files are filling them. They pass our 90% act limit around May 13. |
| **Expect:** extra CDN (content delivery) charge | $45 | April used 95% of the allowance, and May will probably go over. |
| **Don't buy:** anything more for the database | $0 | It was doubled on April 14. Its connection limit does need raising before the sale, which is free. |

**April 14**
- **When:** the bid page slowed from about 1:45 to 3:30 pm.
- **Cause:** every open bid page made the database read the entire bids table every 5 seconds, because an index was missing. The database ran flat out and began refusing connections.
- **Is it fixed?** The cause is, since the index went in on April 22. But Sale 213 had only 186 bidders on the page at once, so it isn't proven at 540. I've put a rehearsal on May 16 or 17 in the work list to test it.

**Please check before filing**
- **"Prepared by" line:** it says [name]. Please fill that in.
- **Jin's dates:** section 7 gives Jin tasks and dates from May 12 to 22. These are my proposals and nobody has agreed them with him.
- **Brandon's watch items:** I moved these to Web Development, since he has left.
- **The $22:** this assumes Northmoor's daily rate is the monthly price divided by 31. Left in all month, the larger servers would cost $96.
- **The Sale 214 figures:** these are estimates scaled up from April's sales, using Lucas's 540.

The record is in `output/STR-2026-04_site-technical-record.docx`.
