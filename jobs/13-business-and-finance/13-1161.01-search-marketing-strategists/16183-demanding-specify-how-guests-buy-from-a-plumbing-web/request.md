**From:** Joshua Diaz, Solution Architect, Pell Harbor Digital <jdiaz@pellharbordigital.com>
**To:** Ebony Silva, Search Marketing Strategist, Doan & Mather Supply Co. <esilva@doanmather.com>
**Cc:** Yolanda Gardner <ygardner@doanmather.com>
**Date:** Monday, September 14, 2026, 8:52 AM
**Subject:** Commerce specification for the open store, needed by September 25

Ebony,

We start building the guest store on September 28. Before then I need the commerce specification from you. My developers will build from it and my testers will test against it, so it has to stand on its own.

Please send two files.

**1. The specification (Word, .docx).** It should cover:

- price, shipping and the WELCOME10 code
- product pages, structured data and the Google product feed
- crawler access
- cart and checkout
- card payment, data security and tags

Write each rule so we can build it and tell whether it passes. Settle the five points the steering group left with you, and give the reason for each. Version 0.6 of our design is attached. Where you want something different from 0.6, name the section and say what replaces it. We will follow your document.

**2. The load workbook (Excel, .xlsx).** Three sheets:

- **SKUs.** One row for each of the 171 pilot items, with:
  - whether a guest can buy it, and the reason if not
  - selling unit and guest price
  - whether it can ship free, and whether it carries the handling charge
  - WELCOME10 on or off
  - availability based on the September 11 stock
  - the GTIN and multipack values for the feed
  - the shipping cost to send in the feed for one unit
- **Threshold.** The free shipping test for all four amounts, with the results.
- **Carts.** The expected result for each of our 16 QA carts: any line we should refuse, merchandise, discount, shipping, handling and total before tax. If one line is refused, price the rest of the cart.

Yolanda's team has put your internal documents in the same folder as ours: the item extract, shelf check, cash sales, carrier rates, vendor policies, the Schools Council agreement, Gerald's memo and the steering notes. Our files are the design, the tag export, the current robots.txt and the QA carts.

Use November 9, the opening date, for anything that depends on a date. I can't change the platform limits in section 9 of the design before then.

Thanks,

Joshua Diaz
Pell Harbor Digital
