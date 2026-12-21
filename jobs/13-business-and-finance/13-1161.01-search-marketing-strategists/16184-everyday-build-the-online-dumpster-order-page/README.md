# Build the online dumpster order page

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 16184

> **O\*NET task:** Develop transactional Web applications, using Web programming software and knowledge of programming languages, such as hypertext markup language (HTML) and extensible markup language (XML).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a one-file web page where Los Angeles customers price and order a roll-off dumpster, and produce the order XML for five test orders. |
|:---|:---|
| Employer (invented) | Verdemar Waste & Recycling, Los Angeles, CA |
| To hand over | Working HTML order page and five order XML files |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **15 minutes**, so 98.9% of a person's time is saved (three judges: 15 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jerry Kealoha, Search Marketing <jerry.kealoha@verdemarwaste.com>  
> **Date:** Wednesday, April 15, 2026, 9:12 AM  
> **Subject:** Fwd: LA dumpster order page
>
> Hey, this one's yours if you're good with it. Right now our dumpster ads land on a "call us" page, and Ingrid wants people to be able to just order. Everything's attached.
>
> Could you build the order page and get it to me by end of day Monday the 20th? I need two things back:
>
> 1. The page, as one HTML file, `dumpster-order.html`. Build it in the page shell, and make sure it's easy to use on a phone, since that's where most of our clicks come from.
> 2. The order XML for the five UAT orders that should go through (T-01 to T-05), run through your page in test mode. One file each, named `T-01.xml` and so on. Frank will load them into staging.
>
> Run T-06 to T-09 too and make sure the page stops them. No need to send me anything on those.
>
> Thanks a bunch!  
> Jerry
>
> ---------- Forwarded message ----------  
> **From:** Ingrid Crawford, Roll-Off Services <ingrid.crawford@verdemarwaste.com>  
> **Date:** Tuesday, April 14, 2026, 4:47 PM  
> **To:** Jerry Kealoha  
> **Cc:** Frank Martin, Betty Green, Tammy Graham  
> **Subject:** LA dumpster order page
>
> Hi Jerry,
>
> We're all set on our side for online roll-off ordering in LA. The WEB40 ads start Monday, April 27, so I'd love to have the page live by then.
>
> Attached:
>
> - Betty's April rates, service ZIPs, permit fees and holidays
> - Frank's integration notes, the order schema and a sample phone order
> - Frank's UAT orders
> - Tammy's page copy, approved by Legal
> - The page shell from the web team
>
> The main thing for me is that the customer sees the real total before they order, and that it matches what dispatch gets.
>
> Thanks,  
> Ingrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LA\_Dumpster\_Order\_Page\_Copy\_APPROVED.docx](inputs/LA_Dumpster_Order_Page_Copy_APPROVED.docx) · Word document, 40 KB
- [RollOff\_WebOrder\_Integration\_Notes\_v2.3.pdf](inputs/RollOff_WebOrder_Integration_Notes_v2.3.pdf) · PDF, 94 KB
- [Rolloff\_Rates\_ServiceArea\_Apr2026.xlsx](inputs/Rolloff_Rates_ServiceArea_Apr2026.xlsx) · Excel workbook, 19 KB
- [UAT\_orders.xlsx](inputs/UAT_orders.xlsx) · Excel workbook, 7 KB
- [page-shell.html](inputs/page-shell.html) · web page, 4 KB
- [rolloff-order-2.3.xsd](inputs/rolloff-order-2.3.xsd) · XSD file, 9 KB
- [sample-phone-order.xml](inputs/sample-phone-order.xml) · XML, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [dumpster-order.html](output/dumpster-order.html) · web page, 73 KB
- [T-01.xml](output/T-01.xml) · XML, 2 KB
- [T-02.xml](output/T-02.xml) · XML, 1 KB
- [T-03.xml](output/T-03.xml) · XML, 2 KB
- [T-04.xml](output/T-04.xml) · XML, 2 KB
- [T-05.xml](output/T-05.xml) · XML, 1 KB

dumpster-order.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="dumpster-order.html, page 1" width="300"></a>

Covering note. The graders had it too.

> Jerry,
>
> The order page and the five order files are ready. The page posts to Frank's staging gateway for now, so that address has to be switched before the ads start on April 27.
>
> T-01 to T-05 went through the page in test mode, and each file validates against Frank's schema. The total on screen matches the total in the file:
>
> | Order | Dumpster | Delivery | Pickup | Total |
> |---|---|---|---|---|
> | T-01 | 20-yard mixed construction, WEB40 | Wed, Apr 29 | Wed, May 6 | \$677.60 |
> | T-02 | 10-yard concrete or dirt | Thu, Apr 30 | Thu, May 7 | \$655.20 |
> | T-03 | 30-yard mixed construction, street permit, WEB40 | Fri, May 8 | Fri, May 22 | \$1,045.32 |
> | T-04 | 20-yard roofing, WEB40 | Wed, May 27 | Mon, June 8 | \$731.36 |
> | T-05 | 20-yard green waste, code ended | Sat, June 6 | Sat, June 13 | \$626.08 |
>
> T-04's 10 days end on Saturday, June 6. Long Beach has no Saturday service, so pickup moves to Monday at no charge.
>
> The page stopped T-06 to T-09, each for the reason Frank listed. I also ran 558 made-up orders covering every ZIP customers can order from online. Prices and dates all matched Betty's workbook and Frank's rules.
>
> **Before launch**
> - **Frank, gateway address:** it's one line near the top of the page script, `ORDER_URL`.
> - **Frank, live post:** I could only test sending against a simulated gateway. Please send one order from the staging site without `mode=test`, and make sure the gateway accepts the browser's preflight (OPTIONS) request.
> - **You, phones:** I tested in Chrome at phone, tablet and desktop sizes, not in Safari, Edge or Firefox. Please try it on a real iPhone.
> - **Tammy, wording:** her approved copy is used as written. I added short labels where it had none:
>   - **Buttons:** "Start my order", "Pick this size"
>   - **Headings:** "Your dumpster", "Your price", "Your details"
>   - **Messages:** prompts such as "Pick a delivery date", "Too big for [ZIP]", and notices that a date, size or total has changed
>
> **For Frank:** if an order times out and the customer edits it before retrying, the reference stays the same, as his notes say. If the gateway then answers 409 (already received), the page shows the customer the earlier version, since that's most likely the one dispatch has.
>
> When Betty sends new rates, swap the block marked RATE DATA. The prices, "From" prices, fees and dates all update from it.
>
> Files are in output/:
> - dumpster-order.html
> - T-01.xml
> - T-02.xml
> - T-03.xml
> - T-04.xml
> - T-05.xml

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page prices, dates and blocks orders correctly, and all five order files are valid with the right totals. The only flaw hides a copyright line on phones, which affects no customer or order.
- **Nothing** (counts). The page prices orders correctly, stops the bad ones, and the five order files pass the format check with correct totals. The only fault is a copyright line hidden on phones, which affects no customer or order.
- **Nothing**. Rates, ZIPs, permit fees, dates and totals match the source files, and all five order files pass the official format check. The total bar hiding the copyright line on phones doesn't affect ordering.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On phones, once a price is showing, the fixed "Your total" bar covers the copyright line at the very bottom of the page, and it cannot be scrolled into view. The page needs extra space at the bottom equal to the bar's height. *(layout or craft)*

The verdict: The order page works on a phone, prices and dates every test order correctly, blocks the four that should fail, and produces five valid order files. The only flaw is cosmetic: on phones the total bar hides the footer's copyright line.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The price the customer sees, the order file sent to dispatch and the ad-tracking figure all come from one correct calculation. | The price, dates and order file all come from one calculation, so the customer's total matches what dispatch gets in all five test orders. | Prices, delivery dates and order files all follow the rate workbook and integration rules exactly, and the customer's total matches what dispatch receives. |
| What holds it back | On phones the fixed total bar hides the copyright line at the very bottom of the page. | On phones the fixed total bar covers the copyright line at the very bottom of the page. | On phones, the fixed total bar hides the copyright line at the bottom of the page once a price is showing. |
| Why this grade | All five order files match the required format, with correct prices and dates. The page blocks the orders it should, uses the approved wording and works well on a phone. The only flaw found is cosmetic. | All five order files pass the format check with correct prices and dates, and the page stops the four bad orders. It works well on a phone and handles retries and cutoffs most builders would miss. | The page works on a phone, shows the true total before ordering and handles tricky holidays, permits and expired codes correctly. All five order files pass the schema. Most professionals would miss at least one of these rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. Prices, dates and all five order files are right, and the page works on upright phones. But on a common tablet width the last size card runs off the screen, which should be fixed before paid ads start.
  - Fix the page layout so the dumpster size cards, with their prices and buttons, are not cut off on tablets and some sideways phones, then recheck those screen widths. (15 minutes)
- **15 minutes** (counts). Prices, dates and all five order files are right, and the page works on ordinary phones. But paid ads will send people here, and on some tablets the size cards visibly run off the screen. That needs a quick fix first.
  - Fix the size cards so they fit on small tablets, iPads held sideways and narrow windows, where some prices and buttons are now cut off, then recheck those widths. (15 minutes)
- **20 minutes**. Ordering, prices, dates and all five order files are right, and the page works on ordinary phones. But at some common screen widths prices and buttons are cut off, and one Legal-approved sentence was changed without saying so.
  - Fix the dumpster size cards so prices and buttons are not cut off at the right edge on small tablets, sideways phones and narrow desktop windows, then recheck those widths. (15 minutes)
  - Tell Tammy that the green waste rental sentence differs from the Legal-approved wording, and get her approval for it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On small tablets, some sideways phones and narrow desktop windows (about 600–650 and 940–1,040 pixels wide), the size cards run off the right edge. Some prices and "Pick this size" buttons are cut off. The cards should fit the screen. *(layout or craft)*

Slips that would do no harm:

1. For green waste, the page replaces the Legal-approved sentence about \$18 extra days with "Green waste is a 7-day rental only." The change is sensible, but the message says approved copy is used as written and never lists it for sign-off. *(wording)*
2. The contact fields ask the phone keyboard to show a "next" key, but the page's script responds to Enter by leaving the field and closing the keyboard. It should move to the next field or be labelled "done". *(does not work)*

The verdict: The order page works: prices, dates and all five order files are correct, and the four bad orders are stopped. The main fault is that size cards run off the screen at some tablet and small-desktop widths, hiding some prices and buttons.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Prices, dates and fees follow the rate workbook and rules exactly, so the customer's total matches the order file dispatch receives. | Prices, dates and rules are right throughout, so the customer sees the same total that dispatch receives in the order file. | Prices, dates and fees follow the rules exactly, and one calculation feeds the screen, the order file and the ad-tracking event. |
| What holds it back | Size cards run off the right edge at some tablet and narrow desktop widths, cutting off some prices and buttons. | At some in-between screen widths the size cards run off the right edge, cutting off prices and buttons. | Size cards run off the right edge on some small tablets and narrow windows, cutting off a few buttons. |
| Why this grade | All five order files are correct and pass the schema, bad orders are stopped, and the page works well on ordinary phones. The cut-off cards affect only some screen widths and are a quick styling fix. | The page works well on phones, all five order files are valid with correct totals, and launch steps are flagged. The cut-off cards affect only some screen widths, are quickly fixed, and don't block ordering. | All five order files are valid with correct totals, and the page works well on ordinary phones. It handles retries and cutoffs that most people would miss. The card overflow affects few visitors and is quick to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the page's rate block with Betty's workbook in code: all 52 rates, 189 ZIPs, 44 permit jurisdictions and 7 no-service days match.
- Worked out T-01 to T-05 by hand (rates, promo, extra days, fee, permit, delivery and pickup dates): every figure in the five XML files and in the message table is right.
- Validated all five XML files against rolloff-order-2.3.xsd: all pass.
- Re-ran T-01 to T-05 through the page in Chrome at 375 px: the output matches the submitted files apart from the random order reference.
- Ran T-06 to T-09: each was stopped for the reason listed in the UAT sheet.
- Ran 558 generated orders (3 per active ZIP, device set to a New Zealand time zone) against my own date and price calculator: 0 mismatches.
- Simulated the gateway: 201, 409, 422, 15-second timeout, double click, and retry with the same reference all behave as the notes say. The purchase event is correct and fires once.
- Tested the 2 p.m. cutoff passing and the promo ending while the page is open: the order is held and the customer is told.
- Checked title, meta description, canonical, card text and 'From' prices (\$555, \$615, \$705, \$873): correct.
- Checked layout from 320 to 1400 px wide: no sideways overflow on portrait phones, but overflow at about 600-650 px and 940-1038 px.

Inspector 2:

- Worked out T-01 to T-05 by hand from the workbook and integration notes: rates, dates, fee, permit and totals all match (677.60, 655.20, 1045.32, 731.36, 626.08)
- Validated the five XML files against rolloff-order-2.3.xsd: all pass
- Re-ran T-01 to T-05 through the page in Chromium at 390 px: output is identical to the submitted files apart from the random reference
- Ran T-06 to T-09: each is stopped for the reason in the UAT sheet
- Compared the RATE DATA block with the workbook: all 52 rates, every ZIP and every permit fee match; fees, promo dates and holidays are also right
- Recomputed the From prices: \$555, \$615, \$705 and \$873 are correct
- Simulated the gateway with 201, 422, 500, 409, timeout and a double click: one post per order, the reference is reused, entries are kept, and the purchase event fires once with the right values
- Tried a Tokyo device clock, asof without test mode, several click IDs, accents and special characters: all handled, and the XML validates
- Tried promo not started, ended, on a 10-yard and unknown; switching green waste, street and ZIP; holiday and cutoff dates: all correct
- Measured page width at every pixel from 320 to 1120 in several fonts: no overflow at phone portrait widths, but overflow at about 600-650 and 940-1040 px

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. T-01: rate code A20-MCD, 3.0 tons. HAUL 645.00, PROMO -40.00, FEF 72.60 (12% of 605), total 677.60. Delivery 2026-04-29, pickup 2026-05-06. Customer type RES, gclid passed through.
   - The work **agrees**
2. T-02: rate code C10-INERT, 10.0 tons. HAUL 585.00, FEF 70.20, total 655.20. Delivery 2026-04-30, pickup 2026-05-07. Address2 'Rear unit'. Attribution holds LandingPage only, as there are no campaign tags.
   - The work **agrees**
3. T-03: rate code B30-MCD, 4.0 tons, STREET. HAUL 725.00, PROMO -40.00, XDAY qty 7 = 126.00, FEF 97.32 (12% of 811), PERMIT 137.00 (City of Los Angeles), total 1045.32. Placed Thu Apr 30 after 2 p.m., so received Fri May 1; fifth working day after is Fri May 8, the earliest delivery. Pickup 2026-05-22. Type COM, company 'Ryan Kitchen & Bath' with the ampersand escaped, msclkid passed through.
   - The work **agrees**
4. T-04: rate code D20-ROOF, 5.0 tons. HAUL 639.00, PROMO -40.00, XDAY qty 3 = 54.00, FEF 78.36 (12% of 653), total 731.36. Placed Fri May 22 after 2 p.m.; Memorial Day May 25 is skipped, so received Tue May 26 and earliest delivery is Wed May 27. Ten days lands on Sat June 6, and 90807 has no Saturday service, so pickup is Mon 2026-06-08 with no extra charge. Type COM.
   - The work **agrees**
5. T-05: rate code B20-GRN, 3.0 tons. HAUL 559.00, FEF 67.08, total 626.08, no PROMO line because WEB40 ended May 31 and the order is placed June 2. Delivery Sat 2026-06-06 (91344 has Saturday service), pickup Sat 2026-06-13.
   - The work **agrees**
6. Page stops T-06 (92660 is not in the service ZIPs), T-07 (90068 has a 20-yard maximum), T-08 (placed 2:05 p.m. Mon May 4, so earliest delivery is Wed May 6) and T-09 (Beverly Hills does not allow street placement).
   - The work **agrees**
7. Size card 'from' prices are lowest April 2026 haul rate times 1.12, rounded up: 10-yard \$555 (495.00), 20-yard \$615 (549.00), 30-yard \$705 (629.00), 40-yard \$873 (779.00).
   - The work **agrees**
8. All five XML files validate against rolloff-order-2.3.xsd, with Channel WEB, Environment TEST, PlacedAt at the UAT clock time with offset -07:00, and WebOrderRef starting W260428, W260428, W260430, W260522 and W260602.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
