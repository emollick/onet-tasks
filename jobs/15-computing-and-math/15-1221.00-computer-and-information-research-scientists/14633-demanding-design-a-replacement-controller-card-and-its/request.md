**From:** Mason Montgomery, Maintenance Manager, Press Street Bulk Coffee Terminal
**To:** Judy Kim, judy.kim@rampartlegacycontrols.com
**Date:** Tuesday, September 15, 2026
**Subject:** New processor card for our four BC-40 batch controllers

Judy,

Please go ahead and design a replacement for the CPU-2 card in our BC-40s, along with the program that runs on it. Line 4 is down now and the other three cards won't last. We need six cards: one for each line and two spares. Dwight's files from last week are in the folder with this.

What we need from it:

- It plugs into the CPU-2 slot. The other cards, the backplane and the operator panel stay exactly as they are.
- Batches run, weigh, total and print as they do today, with the same ticket.
- No battery. Settings, totals and ticket numbers have to survive power cuts for the next 15 years or so.
- Every chip sits in a socket so my electricians can change it. New parts only, from Cheryl's list, and in your shop by October 23. The first card goes into line 3 over the weekend of November 14.
- It drives the new SLT-80S ticket printers. We already own them.

Paul Abernathy runs our floor and thinks a faster processor would tighten up the batch weights. If he's right, do it. If he isn't, give me a short answer with numbers that I can pass on to him.

Please send:

1. A design report in Word or PDF. It should cover how the card works, the choices you made and why, bus timing, what changed in the program and why, how the first card gets tested before it touches coffee, and a one-page changeover procedure for my electricians.
2. An Excel workbook with the pin-by-pin connection list for the new card and the parts list for one card.
3. The source file for any programmable logic.
4. The program as a binary file ready to burn, plus an assembly listing of everything you changed.

We don't need a board layout yet. Dwight will wire the first card by hand straight from your connection list, so it has to be complete. I'd also like another shop to be able to build from this package if we ever need one.

Thanks,

Mason Montgomery
Press Street Bulk Coffee Terminal
New Orleans
