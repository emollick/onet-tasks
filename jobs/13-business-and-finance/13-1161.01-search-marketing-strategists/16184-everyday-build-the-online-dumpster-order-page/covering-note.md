Jerry,

The order page and the five order files are ready. The page posts to Frank's staging gateway for now, so that address has to be switched before the ads start on April 27.

T-01 to T-05 went through the page in test mode, and each file validates against Frank's schema. The total on screen matches the total in the file:

| Order | Dumpster | Delivery | Pickup | Total |
|---|---|---|---|---|
| T-01 | 20-yard mixed construction, WEB40 | Wed, Apr 29 | Wed, May 6 | $677.60 |
| T-02 | 10-yard concrete or dirt | Thu, Apr 30 | Thu, May 7 | $655.20 |
| T-03 | 30-yard mixed construction, street permit, WEB40 | Fri, May 8 | Fri, May 22 | $1,045.32 |
| T-04 | 20-yard roofing, WEB40 | Wed, May 27 | Mon, June 8 | $731.36 |
| T-05 | 20-yard green waste, code ended | Sat, June 6 | Sat, June 13 | $626.08 |

T-04's 10 days end on Saturday, June 6. Long Beach has no Saturday service, so pickup moves to Monday at no charge.

The page stopped T-06 to T-09, each for the reason Frank listed. I also ran 558 made-up orders covering every ZIP customers can order from online. Prices and dates all matched Betty's workbook and Frank's rules.

**Before launch**
- **Frank, gateway address:** it's one line near the top of the page script, `ORDER_URL`.
- **Frank, live post:** I could only test sending against a simulated gateway. Please send one order from the staging site without `mode=test`, and make sure the gateway accepts the browser's preflight (OPTIONS) request.
- **You, phones:** I tested in Chrome at phone, tablet and desktop sizes, not in Safari, Edge or Firefox. Please try it on a real iPhone.
- **Tammy, wording:** her approved copy is used as written. I added short labels where it had none:
  - **Buttons:** "Start my order", "Pick this size"
  - **Headings:** "Your dumpster", "Your price", "Your details"
  - **Messages:** prompts such as "Pick a delivery date", "Too big for [ZIP]", and notices that a date, size or total has changed

**For Frank:** if an order times out and the customer edits it before retrying, the reference stays the same, as his notes say. If the gateway then answers 409 (already received), the page shows the customer the earlier version, since that's most likely the one dispatch has.

When Betty sends new rates, swap the block marked RATE DATA. The prices, "From" prices, fees and dates all update from it.

Files are in output/:
- dumpster-order.html
- T-01.xml
- T-02.xml
- T-03.xml
- T-04.xml
- T-05.xml
