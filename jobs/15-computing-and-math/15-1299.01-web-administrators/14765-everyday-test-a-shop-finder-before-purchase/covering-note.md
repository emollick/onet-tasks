Hi Cheryl,

LotPin 2.3.1 isn't good to go on the page, and I'd hold off on paying the $349. I tested it on your Find a Shop page with your real shops and all 78 ZIPs, and it fails both your list and our testing rules.

**Why not**
- **It leaves out the closest shops.** 60 of the 78 ZIPs get the wrong list at 25 miles, which is 92,590 of your 123,294 cards. Someone scanning a 27405 card never sees East Bessemer, 1.5 miles away.
- **Holidays land a day early.** At 10 AM on Thanksgiving, 22 of your 27 open shops say "Open now." The day before, all 27 say closed.
- **A doctored link can change your page.** Someone could send out a link to your real address that shows their own message and phone number, or sends people to another site.
- **Some visitors can't use all of it.** It falls short for people who use a keyboard, and some of the text is too pale to read easily.

Ordinary-day hours, mileage, the coupon code and the QR link itself all worked.

**What I'd do next**
1. Send LotPin the "Defects for LotPin" tab. Copy it into its own file first, because other tabs show your card counts. Ask when a fixed version is coming, and whether they'll extend your free copy past September 25.
2. Wait to buy until a fixed version passes. Any new version has to be tested again.
3. Plan a backup for October 5. If nothing has passed by Monday, September 28, I suggest a plain list of your 27 open shops on the page. The QR link stays the same, so the cards don't have to wait.

**Not tested:** I only had Chrome, so it hasn't been run on an iPhone, and many of your scans will come from iPhones. I also couldn't place a call from an actual phone, use a screen reader, or check that your booking page picks up the coupon code. None of that changes the answer, but it needs doing before any version goes live.

**Two questions for you**
1. Should Truck & Fleet in Collinsville be in the finder? Your sheet doesn't list regular tires for it, but it would come up for people holding the tire coupon.
2. Is a shop missing from your list? The numbers skip 122.

The Excel file has the decision up top, then all 61 tests, the nine defects, the results for each ZIP, and the settings I used. It's at `output/LotPin-2.3.1-test-results.xlsx`.
