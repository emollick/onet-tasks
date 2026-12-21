**Release meeting, Monday, March 16, 2026**
Priya Kelly, Grace Pruitt, Judy Ray, Gabriel Harris (web). Jonathan Watson by phone.

- The Feb 12 release charged parcel rates on freight orders for six days. Judy caught it. Our website check could not have.
- From April: Jonathan puts each release on staging the second Tuesday of the month. Grace tests Wednesday, 8:30 to 11:30. Judy covers if she's out. I decide go or no-go at noon.
- Live Thursday 7 a.m. Gabriel checks live straight after, 15 minutes. If it fails, Jonathan puts the old version back. He's reachable until 9.
- No-go means the release waits a week and gets retested.
- Any wrong amount, or any order that can't be completed, stops a release. The rest is my call.

**ACTION, Gabriel: write the cart and checkout test we run on every release. Due to me Friday, March 27. First use April 15.**

Hand over two files:

1. Excel workbook: the staging test cases, the short live check, and a sheet for recording each run.
2. Word, two pages at most: the procedure. Who does what and when, how a failure gets written up, what stops a release.

What I expect:

- Every rule in rev. 7 is tested. Every cart or checkout problem in the issue log has a case, so none comes back unnoticed. Show which case covers which.
- Grace can run it without asking anyone. Give the SKU, quantity, account, address and card each time.
- Expected results are exact. Order amounts to the cent: merchandise, discount, shipping, tax, total. "Works correctly" is not a result.
- It fits Grace's three hours.
- The browsers we test cover at least 90% of checkout sessions between them. Not the full set in each.
- On live, one order only: a $4 sample, will call, company card. Grace refunds it the same day.

Gallery, blog and the rest of the site are out of this.

Everything is in the folder: rules, catalog, rates, staging setup, screens, issue log, browser counts, and the old check this replaces.

Priya
