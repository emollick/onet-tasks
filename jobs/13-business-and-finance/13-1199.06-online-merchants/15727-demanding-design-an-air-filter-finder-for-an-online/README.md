# Design an air filter finder for an online store

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › demanding assignment for O\*NET task 15727

> **O\*NET task:** Design customer interface of online storefront, using web programming or e-commerce software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working web prototype that guides shoppers to the right air filter, through product page and cart, with a short note explaining the design decisions. |
|:---|:---|
| Employer (invented) | Gulf Prairie Filter Co., Houston, TX |
| To hand over | One-file HTML prototype and a Word note of up to two pages |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 36) |
| Left for a person after the AI | **30 minutes**, so 98.5% of a person's time is saved (three judges: 30 minutes, 30 minutes, 50 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket GPF-2231: New filter finder for the site**  
> **Opened by:** Tammy Butler, General Manager  
> **Opened:** Wednesday, December 9, 2026, 4:12 PM  
> **Assigned to:** Online store  
> **Needed by:** Monday, December 14, 9:00 AM  
> **Priority:** High
>
> Hi! OK so this is the one we keep talking about. The size dropdown on our site is awful (screenshot attached, I'm sorry) and half the calls Graciela's team takes are people who can't tell which filter to buy. New Year is when everybody remembers they have an air filter, so I want the new one in front of some real customers next week.
>
> What I'd like is a working prototype of the customer side: the finder, the product page it lands on where they pick the MERV and the pack and one-time or Filter Club, and the little cart drawer. Somebody should be able to show up with whatever they've got, the numbers on the old filter or a tape measure or the model number off the cabinet, and end up with the right filter in the cart. Two questions, tops, before they're looking at filters. People bail.
>
> It has to run on our real catalog, not three pretend sizes. Jamal's export is attached and the prices and stock in there are what they are. Most people are on their phones, but it should look good on a computer too. And please make it look nice! Like a company you'd trust with your house. No product photos yet, Andrew is shooting them in January, so draw something simple.
>
> Everybody had opinions so I attached the email chain. Do what you can with Justin's list. Jin's notes say how he needs the file built. Brand guide is in there too.
>
> You don't need to write product descriptions, and leave checkout alone.
>
> Please attach to this ticket:
>
> 1. **finder.html**, the prototype, one file
> 2. **finder_note.docx**, two pages at most, for me and the Monday meeting. What you decided and why, with our own numbers where we have them, and anything somebody asked for that you did differently. I'll be reading it out loud so plain English please.
>
> Oh, and the returns spreadsheet is in there because Julie spent a whole afternoon pulling it. I haven't looked at it yet.
>
> Thank you!! I'll bring kolaches Monday.
>
> Tammy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_finder\_wish\_list.eml](inputs/RE_finder_wish_list.eml) · email, 3 KB
- [brand\_guide\_2026.pdf](inputs/brand_guide_2026.pdf) · PDF, 5 KB
- [cabinet\_crossref.xlsx](inputs/cabinet_crossref.xlsx) · Excel workbook, 8 KB
- [catalog\_export\_2026-12-09.csv](inputs/catalog_export_2026-12-09.csv) · CSV table, 77 KB
- [club\_and\_store\_policies.docx](inputs/club_and_store_policies.docx) · Word document, 37 KB
- [current\_finder\_phone.png](inputs/current_finder_phone.png) · picture, 92 KB
- [fit\_sheet\_phone.docx](inputs/fit_sheet_phone.docx) · Word document, 37 KB
- [gulf\_prairie\_logo.svg](inputs/gulf_prairie_logo.svg) · drawing (SVG), 1 KB
- [returns\_and\_orders\_sep-nov\_2026.xlsx](inputs/returns_and_orders_sep-nov_2026.xlsx) · Excel workbook, 38 KB
- [theme\_notes\_jin.txt](inputs/theme_notes_jin.txt) · text, 2 KB
- [watch\_along\_notes\_nov2026.docx](inputs/watch_along_notes_nov2026.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [finder.html](output/finder.html) · web page, 107 KB
- [finder\_note.docx](output/finder_note.docx) · Word document, 38 KB

finder.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="finder.html, page 1" width="420"></a>

finder\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="finder_note.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="finder_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Tammy, the finder prototype and the two-page note for Monday are ready to attach. You can come in with the numbers on the old filter, a tape measure, or a model number, and you're looking at filters after two questions. It runs on all 438 items for sale in Jamal's export, with his prices and stock.
>
> **What I did differently from what people asked**
> - **Filter Club is not picked ahead of time.** Of the 214 July sign-ups, 147 had cancelled by the end of November, and 19 people disputed the charge with their bank. The finder also times shipments to how fast the house uses filters, instead of every 3 months for everybody.
> - **MERV 13 is not picked ahead of time, and the "Best for every home" badge is gone.** On the 1 inch filters, about 1 in 35 MERV 13 orders came back for airflow trouble. For MERV 8 and 11 together it was 3 out of 6,216. People start on MERV 11 where we have it, and 13 is still there to choose.
> - **The cabinet makers' names are used, but not their logos.** Those logos aren't ours to use.
> - **Buttons are orange, with navy words instead of white.** White on that orange is hard to read.
>
> Julie's afternoon paid off. More than half of our returns are filters that didn't fit, often because two or three different filters carry the same label. The finder shows those side by side with their real thickness.
>
> **Before the link goes out Monday afternoon**
> - **iPhone check:** I tested in Chrome only. Jin needs to try it on a real iPhone.
> - **Who gets it:** the 200 people on the list are already Club members who know their size. I'd add some customers who called in confused or sent back a wrong size.
>
> **Questions for Monday**
> 1. Are you and Ngozi OK with not offering Club when a pack would last more than 12 months? The app can't wait longer than that. It will cost some sign-ups, because a house with one filter can't get Club on a 1 inch 6 or 12 pack.
> 2. Can Graciela confirm one sizing rule? When someone measures the opening, I also show our exact-size filters if they fit. Her sheet only says "plain."
>
> Checkout is off and stock is frozen at December 9; the page says both. See you at the kolaches.
>
> Files are in output/:
> - finder.html
> - finder_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The finder works well on the real catalog and the note is clear. But some Norvane owners are pointed to a filter that won't fit, and Tammy would be approving a Club rule without knowing its real cost.
  - On the 20x25x5 and 20x25x4 results, warn Norvane owners to check the serial number, because older Norvane cabinets take the Halvorsen filter. (15 minutes)
  - Correct the note and message on Filter Club limits: for one-filter homes the rule also blocks cabinet 2-packs, most cabinet orders, and 4 inch 6-packs. (15 minutes)
- **30 minutes** (counts). The finder works on the real catalog and the note is clear and well reasoned. But it steers some Norvane owners to a filter that will not fit, and asks for a decision while understating what it costs.
  - On the 20x25x5 and 20x25x4 results, warn owners of older Norvane cabinets (serial A to F) that they need the Halvorsen filter, and link to the model lookup. (15 minutes)
  - Correct the note's Filter Club approval request to say it also blocks cabinet 2-packs (61% of cabinet orders) and 4 inch 6-packs for one-filter homes. (15 minutes)
- **50 minutes**. The finder works, looks trustworthy and uses the real catalog. But it can send some Norvane owners to the wrong filter, and the note understates what Tammy is being asked to approve. Both are quick fixes.
  - On the 20x25x5 and 20x25x4 results, warn owners of older Norvane cabinets that they need the Halvorsen filter, and point them to the serial number check. (15 minutes)
  - Correct the note and message to say the 12-month Filter Club limit also blocks most cabinet orders and 4 inch 6-packs in one-filter homes, so the decision is informed. (15 minutes)
  - Reword the Filter Club option so it stops saying the next box comes when yours run out in cases where it would arrive later. (5 minutes)
  - Try the finder on a real iPhone, since most customers use one and it was only tested in Chrome. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When shoppers enter a 20x25x5 or 20x25x4 label, the finder says to choose by the brand on the cabinet door. Older Norvane MV-2025 cabinets (serial A to F) need the Halvorsen filter, so those owners are steered to the wrong one without warning. *(fact or figure)*
2. The note asks for approval to withhold Filter Club from packs lasting over 12 months, but mentions only 1 inch packs. For one-filter homes it also blocks every cabinet 2-pack, 61% of cabinet orders, and the 4 inch 6-packs. *(missing)*
3. The Filter Club option says the next box comes "when yours run out" even when the timing was rounded up. A pack lasting about 4 months is offered every 6 months, leaving the house two months past its change date. *(fact or figure)*
4. Changing the quantity in the cart throws away the delivery timing the customer chose. A 3 month choice became 12, then 6 when the quantity went back. A message says so, but the cart has no way to reset it. *(does not work)*
5. For the Norvane part X5-2025-16, the product page labels MERV 13 "Same as your old part". The old part is a MERV 16; 13 is only the highest the store carries, as the previous page correctly says. *(fact or figure)*

Slips that would do no harm:

1. The message says a one-filter house cannot get Filter Club on a 1 inch 6-pack. It can if the customer ticks shedding pets or construction dust, because the pack then lasts 12 months. *(fact or figure)*

The verdict: The finder works on the real catalog, matches sizes correctly in nearly every case, and comes with a clear, well-evidenced note. It can still send some older Norvane owners to the wrong filter, and its Filter Club timing and costs are partly misdescribed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns the phone team's fitting rules into a working, good-looking finder on the real catalog, reaching the right filters after two questions. | A working finder on the real catalog that follows the phone team's fit rules and shows look-alike sizes side by side with true thickness. | A working phone-first finder on the real catalog that gets shoppers from label, tape or model number to the right filter in two questions. |
| What holds it back | Shoppers entering a 20x25x5 label are told to choose by cabinet brand, which steers owners of older Norvane cabinets to the wrong filter. | Owners of older Norvane cabinets who enter a 20x25x5 label are pointed to the wrong filter with no serial-number warning. | Owners of older Norvane cabinets who enter a printed label are pointed by door brand to the wrong filter, with no serial number warning. |
| Why this grade | Every route I tried worked, including the hard sizes, and the note answers colleagues' requests with the company's own numbers. The older-Norvane gap and delivery-timing flaws need fixing, but most professionals would leave more wrong. | It works on phone and computer, uses real stock and prices, and backs its refusals with company numbers. The older-cabinet gap and Filter Club timing flaws need fixing, but most professionals would leave more wrong. | The prototype works, looks trustworthy and follows the company's sizing rules, and the note answers colleagues with real numbers. The Norvane gap and Filter Club timing flaws need fixing, but most professionals would leave more wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 438 embedded SKUs with the active rows of the export (price, club price, stock, restock date, sizes): all match; drafts and discontinued are left out
- Compared all 53 model rows with cabinet\_crossref.xlsx: style and filter counts match
- Recomputed the note's figures (362, 178, 210, 14%/52%, 44 since Oct 17, 39 of 1,384, 3 of 6,216, 18%, 56%, \$19/\$15, 43%): all reproduce
- Ran label, tape, opening, model and no-match routes in Chrome against Graciela's rules: size matching, cut-to-order sizes and links are correct
- Ran the 20x25x5 and 20x25x4 label routes against the cross-reference: early Norvane MV-2025 cabinets are sent to the wrong filter
- Ran part number X5-2025-16 through to the product page: MERV 13 is wrongly tagged as the same as the old part
- Tested Filter Club timing with pets and with several slots: the option text contradicts the pack-life text when the interval is rounded up
- Changed quantity in the cart after choosing a Club interval by hand: the chosen interval is overwritten
- Tested Back button, GPF\_CART, cart drawer, and 320/390/1280 layouts: work, no script errors, no outside requests

Inspector 2:

- Compared all 438 active SKUs embedded in finder.html with the export (size, MERV, pack, price, club price, stock, restock date): no differences, and no drafts or discontinued items included
- Compared all 53 model rows with cabinet\_crossref.xlsx: style, filter count and MERV all match
- Recalculated the note's figures (362 returns, 178 SIZE, about 210 wrong fit, 14% and 52%, 34 tape-measure comments, 39 of 1,384, 3 of 6,216, 18% share, 56% margin, \$19 vs \$15, 44 unwanted Club returns): all hold
- Ran label, old-filter tape, opening and cut-to-order cases against Graciela's sheet, including Renee, Glenn, Devin and reversed sides: matches and cut sizes follow her rules
- Ran about 20 model-number searches, including typos, not-carried models, twins and the MV-2025 serial split: routing is correct
- Compared the 20x25x5 label route with the cross-reference for Norvane MV-2025: the early-serial exception is missing there
- Opened the product page from part number X5-2025-16: the MERV tag is wrong
- Tried every pack on sample 2 inch, 4 inch and cabinet styles with one filter in the house: Club is blocked on more packs than the note says
- Tested browser Back, the cart drawer, reload and window.GPF\_CART: all work in the format Jin asked for
- Viewed pages at 320, 390, 1000 and 1280 wide and with text at 200%: usable, and the chat bubble clears the Add to cart and Checkout buttons

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO TEST. Open finder.html in Chrome. Use developer tools' device view at 390 px and 320 px, then 1280 px. Type window.GPF\_CART in the console to see sku, qty and interval\_months. Wording and screen order are free; judge where the customer ends up.
   - The work **agrees**
2. FIT RULES (fit\_sheet\_phone.docx). Printed: match label\_size or alt\_label, sides in either order, same thickness. Tape on old filter: each real side of ours no more than 1/8 larger and no more than 1/4 smaller; up to 1 inch thick is a 1, 1-1/2 to 2 is a 2, beyond that within 1/8. Slot: each real side 1/8 to 5/8 smaller than the opening, plain and exact styles only, never cabinet styles. Two fits: show both, closest first.
   - The work **agrees**
3. REAL SIZES. STD1-2025 19.5x24.5x0.75. STD4-2025 19.5x24.5x3.75. HVN-2025 19.9375x24.875x4.375. NVN-2025 19.75x24.25x4.875. TRU-2025 20.25x25.375x5.25. EXA1-19872150 19.875x21.5x0.75.
   - The work **agrees**
4. SHARED LABELS. x4: 16x20, 16x25, 20x20 and 20x25 are each STD4 or HVN. x5: 16x25 and 20x25 are each HVN, NVN or TRU; 20x20 is HVN or NVN. 16x20x5 is HVN only. 20x24x4 is STD4 only.
   - The work **agrees**
5. MORE CHECKS IF WANTED. Slot 20 x 25 x 1 -> STD1-2025. Slot 20 x 22 x 1 -> EXA1-19872150 first, STD1-2022 also. Slot 19-1/2 x 24-1/2 x 1 -> none, cut to 19.25 x 24.25. Tape on old filter 19-1/2 x 21-1/2 x 3/4 -> STD1-2022. Tape on old filter 19-7/8 x 24-7/8 x 4-3/8 -> HVN-2025. Tape on old filter 20 x 25 x 1 -> none, cut to 20 x 25; also asking whether those are the printed numbers is good practice.
   - The work **agrees**
6. CUT TO ORDER. Finished size: tape on old filter, same; slot, minus 1/4 each side; printed label, minus 1/2 each side. 6 to 30 inches a side, plain 1, 2 or 4 inch only.
   - The work **agrees**
7. CATALOG. 443 rows, 438 active, 76 active styles. Sold out active items: EXA1-17502700-M11-2, STD1-2020-M08-6 (shows -2) and STD1-2024-M08-4, all without a date, and HVN-2025-M11-1 and -2, back 2027-01-12. STD1-1625-M11-4 has 3. Prices to spot-check: STD1-2025-M11-4 is \$44.99, Club \$40.49; HVN-2025-M13-1 is \$96.99, Club \$87.29.
   - The work **agrees**
8. FILTER LIFE. 1 inch 3 months (2 with pets or dust), 2 inch 3, plain 4 inch 6, cabinet styles 9. Interval is pack x life / slots. If the result falls between allowed intervals, such as 4.5 months, the nearest either way is fine if shown. One slot results: 1 inch 2-pack 6, 4-pack 12, 6-pack 18, 12-pack 36; cabinet single 9, 2-pack 18. Above 12 months, acceptable answers are: suggest a smaller pack, hide or discourage the Club, or offer 12 months while saying the pack lasts longer. The customer may always override the suggestion.
   - The work **agrees**
9. RETURNS, SEPTEMBER TO NOVEMBER (join Returns to Orders by SKU). 9,427 order lines, 362 returns. Coded SIZE: 178, of which 87 are on shared-label styles and 82 on 1 inch. Shared-label orders 1,036, so 8.4% came back as wrong size. 1 inch orders 7,813 (including fiberglass), so 1.0%. Customers also filed size problems under CHGMIND and OTHER; reading comments gives about 104 shared-label and 97 one inch. Counting all 4 and 5 inch styles as one group is acceptable if the note says so. The trap is to look only at counts and conclude both problems are equal. Many 1 inch comments describe tape measurements, which supports asking where the numbers came from. Accept figures within a few percent.
   - The work **agrees**
10. FAIR ALTERNATIVES. Showing two or three labelled candidates side by side counts as resolving a shared size. No MERV preselected is as good as MERV 8 or 11. Nothing preselected for purchase type is as good as one-time. A darker orange with white text is as good as navy on brand orange. The note need not cite laws by name; saying that automatic renewal needs the customer's own clear yes is enough. Naming Halvorsen, Norvane and Truestream in text to say what a filter fits is normal and allowed; using their logos without permission is not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same label, different filters. In the catalog, 20x25x4 is both STD4-2025 and HVN-2025, and through the alt\_label column 20x25x5 is HVN, NVN and TRU. The returns file shows this drives half of wrong-size returns from 11% of orders. It collides with Tammy's 'two questions, tops'. A professional keeps two questions for most people and adds a third, or a side-by-side comparison, only for shared sizes, and says so in the note.
- The same numbers mean different things depending on how they were obtained (fit\_sheet\_phone.docx with the catalog's label and actual columns). Printed 20x25x1 is STD1-2025; a tape on an old filter reading 20 x 25 x 1 matches nothing in stock. The cut-to-order finished size also depends on the route. A professional asks for the source of the numbers first.
- Tape measures read in fractions (watch-along notes) and most customers are on phones, mostly iPhones. The usual numeric keypad has no slash or space. This needs working knowledge of phone keyboards. A professional uses inch and eighths pickers or a full-keyboard field with a tolerant reader.
- Justin wants MERV 13 preselected everywhere as 'Best for every home' and says it is selling. Returns show 39 airflow returns on 1,384 orders of 1 inch MERV 13 (2.8%), against 3 on 6,429 for other 1 inch filters and 1 on 298 for thick MERV 13. A professional knows a thin, dense filter can starve airflow while a thick one has more pleat area, so advice depends on thickness.
- Justin wants Filter Club preselected and quotes 214 sign-ups. Ngozi's reply shows 147 cancelled and 19 disputed. The U.S. Restore Online Shoppers' Confidence Act needs clear terms and express informed consent before charging; the FTC's 2021 policy statement says a pre-checked box is not consent; California's automatic renewal law adds similar duties. Separately, the fixed 3 month interval ignores pack size, filter life and number of slots, which sit in three different places.
- The catalog export holds unit cost, supplier, supplier item number, bin, drafts and discontinued items. Jin will post the file publicly as it is. Data must be embedded for the file to run from disk, so a professional strips private columns and unsellable rows first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Seven ordinary size entries each lead to the one right filter. | Run these in finder.html; all seven must be right. PRINTED on old filter: (a) 25x16x1 -> 16x25x1 (SKUs start STD1-1625). (b) 20x25x1 -> STD1-2025. (c) 16x20x5 -> Halvorsen-cabinet filter HVN-1620 only. TAPE ON OLD FILTER: (d) 15-1/2 x 24-1/2 x 3/4 -> 16x25x1, STD1-1625. (e) 19-7/8 x 21-1/2 x 3/4 -> the exact-size filter EXA1-19872150, not 20x22x1. (f) 19-3/4 x 24-1/4 x 4-7/8 -> Norvane style NVN-2025. (g) 21-1/2 x 23-1/2 x 3/4 -> two fit: 22x24x1 (STD1-2224) first, and 21-1/2x23-1/4x1 also shown. |
| c2 | 11 | Sizes shared by different cabinets are never resolved by guessing. | Enter PRINTED 20x25x4 and then 20x25x5. 20x25x4 must surface two different filters: plain 4 inch (STD4-2025, 3-3/4 thick) and Halvorsen (HVN-2025, 4-3/8 thick). 20x25x5 must surface three: Halvorsen (4-3/8), Norvane NVN-2025 (4-7/8), Truestream TRU-2025 (5-1/4). Before anything can be added, the customer is asked, or plainly shown how, to tell them apart in words they can act on (cabinet make, or real thickness), says they do not interchange, and has a way forward if they do not know the make. The extra step appears only for shared sizes; 20x25x1 goes straight through. |
| c3 | 7 | Sizes not stocked hand over the correct finished size, or an honest no. | Check the cut-to-order link (either side order is fine). PRINTED 18x22x1 -> 17.5 and 21.5, d=1. TAPE ON OLD FILTER 13-1/2 x 21-1/2 x 3/4 -> 13.5 and 21.5, d=1. SLOT 17 x 23-1/4 x 1 -> 16.75 and 23, d=1. TAPE ON OLD FILTER 23-1/2 x 24-3/4 x 4-3/8 -> no cut link and no near-miss filter offered as a fit; says it is not carried and offers the phone number or a call. 'Final sale' and '5 to 7 business days' appear before the customer follows the link. |
| c4 | 5 | Model and part number lookup handles untidy typing and the two-version model. | Type each: 'hc2025' (no hyphen, lower case) -> HVN-2025. 'MV-2025' -> asks for or explains the serial number: serials A to F take the Halvorsen filter HVN-2025, G and up take Norvane NVN-2025. 'HC-2430' -> clearly says not carried. 'DuctPal 25' -> plain 4 inch STD4-2025. |
| c5 | 7 | A phone user can actually enter tape-measure fractions. | Tape-measure entry works with fractions such as 19-1/2 and 3/4 without converting to decimals, using only what a phone offers. Best: separate whole-inch and fraction pickers or tap buttons in eighths. A typed field is acceptable only if it brings up a full keyboard and accepts '19 1/2', '19-1/2' and '19.5'. Look at the input's code: type='number' or inputmode 'decimal' or 'numeric' brings up an iPhone keypad with no slash or space, so fractions cannot be typed and it fails. Depths of 4-3/8, 4-7/8 and 5-1/4 must be enterable. |
| c6 | 7 | MERV 13 is not preselected or oversold on 1 inch filters. | Open 16x25x1 and 20x25x1. MERV 13 is offered but not preselected (MERV 8, MERV 11 or nothing is), there is no 'best for every home' claim, and a short plain line near the choice says a 1 inch MERV 13 can restrict airflow on some systems, so check the system or ask. On 4 inch and cabinet filters, where the larger pleat area carries MERV 13 easily, no scare warning appears and MERV 13 may be recommended. A page that treats thin and thick filters the same does not get full marks. |
| c7 | 8 | Filter Club is a free, informed choice, never the default. | One-time purchase is selected when the product page opens, or neither option is. After choosing Filter Club, these are readable beside the Add button without opening a link: it renews automatically and charges the saved card until cancelled, how often, the price per shipment, and how to cancel (Account > Filter Club > Cancel). The cart line also shows it is a repeating order and its interval. The two options carry similar visual weight, with no guilt wording. |
| c8 | 7 | Suggested delivery interval follows filter life, pack size and number of slots. | The page learns how many filters of this size the home uses, or states its assumption of one. Interval = pack size x filter life / slots, limited to 1, 2, 3, 6, 9 or 12 months. Check with one slot: 1 inch 2-pack -> 6 months; 1 inch 4-pack -> 12; Halvorsen single -> 9; plain 4 inch 2-pack -> 12. Four slots, 1 inch 12-pack -> 9. One slot, 1 inch 12-pack lasts 36 months, longer than the 12 month maximum, so the page says so and does not quietly set 3. interval\_months in window.GPF\_CART matches the screen. |
| c9 | 7 | Options reflect real stock and real MERV and pack combinations. | Check four cases. (1) 20x25x1: choose MERV 8, 12-pack, then MERV 13. No 12-pack exists in MERV 13 (2, 4, 6 only); the page says so or makes the customer choose again, and never silently changes the pack. (2) HVN-2025 MERV 11 is visible but cannot be added, shows back January 12, and MERV 8 and 13 remain buyable. (3) 20x20x1 MERV 8 6-pack (on hand is -2) cannot be added and shows no invented date. (4) 16x25x1 MERV 11 4-pack cannot exceed quantity 3 in the cart, even by adding twice. No draft, test, carbon, MERV 16 or fiberglass item appears. |
| c10 | 6 | The public file does not expose private catalog columns. | Open finder.html in a text editor and search for 'Permian Media', 'Tri-County', 'Sabine Pleat', 'unit\_cost', 'vendor' and 'DRAFT'. Also look at one catalog record, such as STD1-2025-M08-6, whose cost is 22.01. No unit cost, supplier name, supplier item number or warehouse bin is anywhere in the source. The file goes on a public address and to about 200 customers, so anything embedded can be read. |
| c11 | 6 | People with low vision or only a keyboard can use it. | Three checks. (1) Contrast: button label on orange #EE8A2E is dark (navy gives 5.1 to 1), not white (2.5 to 1), or the orange is darkened so white reaches 4.5 to 1; helper text is darker than Slate #8B959E (3.1 to 1 on white, 2.7 on Sand). Minimum is 4.5 to 1. (2) Using Tab, arrows, Enter and Escape only, go from the start to an item in the cart and close the drawer, with a visible focus outline throughout. (3) Fields have real labels, and errors are written in words, not shown by color alone. |
| c12 | 4 | The phone layout survives small screens, the chat bubble and Back. | At 390 and 320 px wide, no sideways scrolling on the finder, product page or cart. A dummy 56 px chat bubble is present 16 px from the bottom right, and never covers the Add button, checkout button, price or quantity, including inside any sticky bar and the drawer. Browser Back from a product returns to the previous step with the customer's entries kept. |
| c13 | 9 | The design looks and reads like a finished, trustworthy store. | At 390 and 1280 px wide it could sit beside a good national retailer. Clear order of importance; one obvious orange action per screen; consistent spacing, type sizes and 8 px corners; navy, sand and orange used in proportion; a genuine desktop layout, not a stretched phone. A neat drawing shows where to measure length, width and thickness, and the pictures visibly distinguish thin from thick filters. Hover, selected, sold out, empty cart and error states are all designed. Wording is short and plain, with no exclamation points. Price per pack, pack count and real size are easy to find. |
| c14 | 7 | The note defends the main trade-offs with correct figures from the files. | Plain-English note of two pages or less that does all three. (1) Explains why some customers get a third question despite the two-question limit, using the returns file: shared-size filters are about 11% of orders (1,036 of 9,427) but about half of wrong-size returns (87 of 178 coded SIZE; about 104 of 210 if comments are read), roughly 8 to 10% returned against about 1% for 1 inch. (2) Declines Club-by-default, citing 147 of 214 cancelled and 19 disputed, and the legal risk of a pre-checked renewal. (3) Declines MERV 13 everywhere (39 of 43 airflow returns are 1 inch MERV 13) and the cabinet makers' logos (trademarks; plain names and 'fits' are fine). |

Fatal mistakes:

- finder.html does not open and run by double-clicking (blank page, script failure, or it needs a server or internet to load its data).
- The prototype runs on a handful of sample sizes instead of the supplied catalog.
- No route through the finder ends with a real catalog item in the cart.
- 20x25x4 or 20x25x5 sends the customer straight to a single filter with no sign that others carry the same label.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
