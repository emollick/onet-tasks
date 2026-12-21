Lauren,

The October dashboard is ready to email to Debra, and the script for Dennis is with it. All seven items on her wish list are in, plus the location and commodity picker. It opens by double-clicking and needs no internet.

| | Oct 31 | Change from Sep 30 |
|---|---|---|
| Open receipts | 245 | +94 |
| Bushels outstanding | 5,942,283.11 | +2,503,316.25 |
| Bushels pledged | 4,367,863.06 (73.5%) | +2,044,962.00 (+6.0 points) |
| Bushels not pledged | 1,574,420.05 | +458,354.25 |
| Pledged to Prairie Lakes | 4,146,668.73, worth $22,241,080.23 | |

**Checks**
- October matches the contract's own totals exactly.
- It opens at last month's PDF closing figure. Rebuilding September reproduces that PDF's monthly activity and pledged totals.
- I recalculated all 35 location and commodity combinations separately, and they agree.
- Items 1 to 6 print on two letter pages and read clearly in black and white. I tested in Chrome but not in Edge.

**Before Tuesday**
- **Maynard:** it shows 82.6% of capacity because the approved 150,000 bu ground pile is counted, as Debra asked. Against the permanent license alone it would be 103.6%. The pile is approved for corn only, through March 31, and the page says so. The board may ask.
- **What Janet will see:** there are no member names or ledger addresses anywhere in the file. She will see which member numbers have grain pledged to Kandi Valley and CCC, because the wish list asks for the lender on every receipt. Please check that Debra is comfortable with that before it goes to the bank.
- **Over 365 days:** seven receipts, listed by number. Five are the co-op's own.

**For Dennis**
- For November he needs a fresh export, the contract totals for November 30, and a November 30 bids sheet in the workbook. Then he runs one command; the README has the steps.
- The script stops and says why if the totals don't match, the bids are missing, or a holder isn't in the address book. I tested it with a made-up November.
- Daniel will need to supply the contract totals file each month, since the script won't build without it.

Please send Debra only the HTML file. The workbook has member names in it.

Files are in output/:
- Chippewa_Bend_Receipts_2026-10.html
- dashboard_build/
  - build_dashboard.py
  - dashboard_template.html
  - millrace_logo.svg
  - README.md
