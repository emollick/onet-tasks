# Build a hatchery's online order page

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › demanding assignment for O\*NET task 16184

> **O\*NET task:** Develop transactional Web applications, using Web programming software and knowledge of programming languages, such as hypertext markup language (HTML) and extensible markup language (XML).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working order page for a mail-order chick hatchery, run twelve real orders through it, and report to the owner by letter. |
|:---|:---|
| Employer (invented) | Eleventh Street Search & Web, Tulsa, OK |
| To hand over | Single-file HTML order page, XML import files and one-page Word letter |
| Time a person needs from scratch | **38 hours** (three estimates: 32, 38, 46) |
| Left for a person after the AI | **12 minutes**, so 99.5% of a person's time is saved (three judges: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Priya Matthews, Eleventh Street Search & Web, Tulsa <priya@eleventhstreetsearch.com>  
> **From:** Olga Hawkins, Bird Creek Poultry & Hatchery, Skiatook  
> **Date:** Thursday, May 21, 2026, 4:10 PM  
> **Subject:** Online order page for the 2026 season
>
> Dear Ms. Matthews,
>
> Further to our meeting, I write to ask that you build the order page for our hatchery. We have always taken orders by telephone and mail on a printed form, and Mr. Dubois keys each one into HatchTrack by hand.
>
> The page should let a customer choose birds and a hatch date, see the full price with postage and tax, and place the order. It must follow the enclosed packing card, mailing tables, tax letter and printed terms. Each order placed should produce a file that HatchTrack will import. The catalog is enclosed as HatchTrack exported it on Friday. Kindly have the page take the card number, expiry date and security code, as our printed form does, so that Mr. Dubois can run the cards at our terminal each morning.
>
> My staff will also use the page for orders that reach us by telephone, mail or e-mail. They will need to enter the sheet number and the date and time each order was received.
>
> For the present the page will be opened from a folder on our office computer, where the internet connection is unreliable. If it serves us well, I intend to put it on our public web site on June 1. Most customers will then come to it on a telephone.
>
> Please also put this week's twelve order sheets through the page, so that those we can fill may be imported before Monday's hatch is packed. Kindly leave the birds, counts and dates as the customers gave them. If a customer must be asked to change something, I shall telephone myself.
>
> I should be grateful to receive the following by Saturday evening, May 23:
>
> 1. The order page, as a single HTML file.
> 2. The HatchTrack import files (.xml) for the order sheets, one file to an order.
> 3. A letter to me in Word (.docx), no longer than one page, reporting what became of each of the twelve orders and setting out anything I must decide or arrange before the page is made public.
>
> Yours sincerely,
>
> Olga Hawkins  
> Owner, Bird Creek Poultry & Hatchery  
> 918-555-0170

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Goldberg\_sales\_tax\_letter\_2026-04-27.pdf](inputs/Goldberg_sales_tax_letter_2026-04-27.pdf) · PDF, 52 KB
- [HatchTrack\_TN-118\_order\_import.pdf](inputs/HatchTrack_TN-118_order_import.pdf) · PDF, 48 KB
- [Packing\_and\_mailing\_card\_2026.docx](inputs/Packing_and_mailing_card_2026.docx) · Word document, 37 KB
- [Printed\_order\_form\_and\_terms\_2026.docx](inputs/Printed_order_form_and_terms_2026.docx) · Word document, 118 KB
- [bird\_creek\_logo.png](inputs/bird_creek_logo.png) · picture, 82 KB
- [catalog\_export\_2026-05-15.xml](inputs/catalog_export_2026-05-15.xml) · XML, 108 KB
- [hatchtrack\_order\_3.2.xsd](inputs/hatchtrack_order_3.2.xsd) · XSD file, 7 KB
- [hatchtrack\_sample\_order.xml](inputs/hatchtrack_sample_order.xml) · XML, 1 KB
- [mailing\_tables\_2026.xlsx](inputs/mailing_tables_2026.xlsx) · Excel workbook, 10 KB
- [order\_sheets\_BC26-0412\_to\_0423.pdf](inputs/order_sheets_BC26-0412_to_0423.pdf) · PDF, 91 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bird\_creek\_order\_page.html](output/bird_creek_order_page.html) · web page, 180 KB
- [hatchtrack\_import/BC26-0412.xml](output/hatchtrack_import/BC26-0412.xml) · XML, 2 KB
- [hatchtrack\_import/BC26-0413.xml](output/hatchtrack_import/BC26-0413.xml) · XML, 2 KB
- [hatchtrack\_import/BC26-0414.xml](output/hatchtrack_import/BC26-0414.xml) · XML, 1 KB
- [hatchtrack\_import/BC26-0417.xml](output/hatchtrack_import/BC26-0417.xml) · XML, 2 KB
- [hatchtrack\_import/BC26-0419.xml](output/hatchtrack_import/BC26-0419.xml) · XML, 1 KB
- [hatchtrack\_import/BC26-0420.xml](output/hatchtrack_import/BC26-0420.xml) · XML, 2 KB
- [hatchtrack\_import/BC26-0421.xml](output/hatchtrack_import/BC26-0421.xml) · XML, 2 KB
- [hatchtrack\_import/BC26-0422.xml](output/hatchtrack_import/BC26-0422.xml) · XML, 1 KB
- [hatchtrack\_import/BC26-0423.xml](output/hatchtrack_import/BC26-0423.xml) · XML, 3 KB
- [Letter\_to\_Mrs\_Hawkins.docx](output/Letter_to_Mrs_Hawkins.docx) · Word document, 39 KB

bird\_creek\_order\_page.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="bird_creek_order_page.html, page 1" width="300"></a>

Letter\_to\_Mrs\_Hawkins.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Letter_to_Mrs_Hawkins.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Mrs. Hawkins,
>
> The order page, nine import files and my one-page letter are ready. The page runs from your office folder without the internet. Nine of the twelve orders can be imported, and three need a call from you.
>
> **Card numbers**
> - The page does not take card numbers, which is a departure from your request. Card rules forbid keeping the security code once a card has been run, and HatchTrack keeps it all season.
> - Card customers get HatchTrack's own payment link instead.
> - Six of these orders rely on that link, four of them for Wednesday, May 27. Please have your card processor and Prairie Byte confirm on Tuesday that it is switched on.
>
> **Before Monday's packing**
> - **Import:** put all nine files in the HatchTrack folder together and import them. The two for Monday's hatch, 0413 and 0422, are held until you mark their checks received.
> - **Changed dates:** 0414 and 0417 could not go on May 25, so I used May 27. Both customers had already said a later hatch would do. Leave those two files out if you would rather speak to them first.
> - **After importing:** load a fresh catalog export on the page before taking another order. The counts in it now are from May 15.
>
> **Please telephone**
> - **0418, Elm Lake:** 30 chicks will not pack for May 27, but they will for June 1.
> - **0416, Boston Mountain:** only 40 of the 45 pullets are left for June 1. June 3 has all 45.
> - **0415, Chickamauga:** June 17 birds would be due on Juneteenth, when the post office is closed. June 15 works.
>
> **Before June 1**  
> The page is not ready for the public yet. The web site needs a secure way to pass orders to your office. Until it has one, the public page tells customers to telephone. The letter lists this and the other things to arrange.
>
> **What I assumed or could not test**
> - I checked the files against HatchTrack's published rules, your packing card and the tax letter, but I could not run them through HatchTrack itself.
> - Your papers list no postal holidays, so I used the standard federal ones.
> - The packing card does not say whether a customer collecting birds for Montana, Nevada, New Mexico or Wyoming must give an entry permit number. The page asks for it but does not insist. Please tell me if it should.
>
> Files are in output/:
> - bird_creek_order_page.html
> - Letter_to_Mrs_Hawkins.docx
> - hatchtrack_import/ (nine .xml files: BC26-0412, 0413, 0414, 0417, 0419, 0420, 0421, 0422 and 0423)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The nine order files, prices and letter are sound and can be used on Monday. But staff following the written daily stock steps would count orders twice and turn away customers for birds still available.
  - Add the missing step to the page's stock instructions and the letter: press "HatchTrack has imported these" after importing and before making the new stock export. (10 minutes)
- **12 minutes** (counts). The nine order files, prices and letter are sound and usable now. But the written daily stock routine skips a button press, so the page would wrongly turn away orders for birds still available.
  - Tell staff, on the page and in the letter, to press "HatchTrack has imported these" before making each new stock export, so saved orders are not subtracted twice. (12 minutes)
- **15 minutes**. The nine order files, prices and letter are sound and usable for Monday. But the written daily stock routine leaves out a step, so the page would turn away birds that are still for sale.
  - Tell staff, on the page and in the letter, to press "HatchTrack has imported these" before making the new stock export, so saved orders are not subtracted twice. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Following the written steps for refreshing stock can subtract saved orders twice, so the page refuses birds that are still for sale. Staff must press "HatchTrack has imported these" before making the new export, but neither the page's hint nor the letter says so. *(does not work)*
2. When a hatch date cannot be used, the page suggests only the season's first three workable dates, not the nearest. A customer wanting June 17 is offered May 25, June 1 and June 3, while June 15, which works, is not suggested. *(does not work)*

The verdict: The order page prices, packs and taxes orders correctly, and all nine import files and the letter's figures check out. But the daily stock refresh can count orders twice if staff follow the instructions, and suggested replacement dates can be weeks too early.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It applies the packing, mailing, tax and import rules correctly to all twelve orders and delivers nine files that pass HatchTrack's format check. | It handles the tangled mailing, packing, tax and stock rules correctly, giving nine sound import files and three well-explained orders to telephone about. | It sorts all twelve orders correctly under tangled packing, mailing, tax and stock rules, and produces import files that fit HatchTrack's published format. |
| What holds it back | The stock-refresh instructions omit a button press and its order, so saved orders can be subtracted twice and available birds refused. | The stock refresh steps leave out a button press, so saved orders can be subtracted twice and birds still for sale are refused. | The stock-refresh steps omit a necessary button press, so the page can count saved orders twice and refuse birds still for sale. |
| Why this grade | The page works, the difficult orders are sorted correctly, and the refusal to store card security codes is well explained with an alternative. The stock-refresh gap is real but fixable with one sentence. Most professionals would miss several rules. | The page works, the nine order files meet the import format, and the one-page letter is clear. It sensibly refuses to store card security codes. The stock refresh gap and weak date suggestions are real but easily fixed. | The page works, the nine files are ready to import, and the one-page letter says whom to call and why. Refusing card security codes was sound. The stock-refresh gap is real but easily fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 12 order sheets myself from the packing card, mailing tables, tax letter and catalog. Dates, postage, tax, discount and totals match the nine files and the letter.
- Checked the nine XML files against hatchtrack\_order\_3.2.xsd: all validate. Encoding is ISO-8859-1, including the Cañon names, and CRLF line endings are harmless.
- Booked the nine files against the May 15 stock in order of ReceivedAt: every line has enough birds. Buff Orpington pullets for June 1 fall from 70 to 40 after Drover's, so holding 0416 is right.
- Checked the three orders held back. 0418 fails the 80-point cold card, 0416 is short of stock, and 0415 falls due on Juneteenth. The alternative dates, prices and closing times in the letter are right.
- Checked the changed dates. 0414 (Bangor) would be due May 29, past the third day. 0417's e-mail header converts to 12:25 p.m. Central, after the noon close. Both customers had offered later dates.
- Re-entered 11 of the 12 sheets through the page in Chrome. For the eight delivered orders among them, the files it saved match the delivered ones apart from remarks, which I left out of the comparison. I did not save 0417, the other delivered order, this way, but its price on the page matched for the later date.
- Compared the page's box packing with an independent exhaustive search on 1,413 random orders: no difference in cost, cell limits or bird counts.
- Loaded a newer catalog export, used the e-mail date converter, and tried unlisted Oklahoma counties, no-service states, unknown ZIPs and entry-permit states: all behaved correctly.
- Opened the page at phone width as a public site: no sideways overflow. It says ordering is not open and asks the customer to telephone, as the letter states.
- Read the letter: one page, covers all twelve orders, and discloses and explains the decision not to take card numbers.

Inspector 2:

- Keyed all twelve sheets into the page in Chrome. The nine fillable orders gave files identical to those handed in (line endings aside); 0415, 0416 and 0418 were refused for the reasons the letter gives.
- All nine XML files pass the HatchTrack schema, with correct encoding, names, time stamps and references.
- Checked birds left in order of receipt, with straight run split between pullets and cockerels. All nine orders fit, and 0420 correctly falls to June 8 because 0423 takes the June 3 Silver Laced Wyandottes.
- Checked prices, discount, Marek's, postage, tax rates, rounding and totals on the nine files and the three telephone alternatives (\$192.40, \$268.90, \$307.35). All are right.
- Checked leave and due dates, closing times, cold card, Memorial Day and Juneteenth. All are right.
- Compared about 1,450 random mixed shipments with an independent brute-force packer. Postage and cell fills had no mismatches.
- The page's zones, states, tax rates and built-in catalog match the input files.
- Opened the page at phone width from a web address. The layout fits, and it says ordering is not open and to telephone, as the letter states.
- Tested saving an order, importing it, exporting the catalog and loading the export. Birds are counted twice unless one button is pressed before the export is made.
- Tested the page's suggested alternative dates. It lists only the first three of the season, not those near the date wanted.
- Read the letter. It fits one page, covers all twelve orders, and its figures agree with the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ORDER TABLE (seven filled orders; amounts in dollars)<br>Order | Hatch / leave / due | Birds | Discount | Marek's | Postage | Tax rate and tax | Total | Payment<br>0412 | May 27 / May 27 / May 28 | 289.00 | 0.00 | 6.60 | 68.20 | 6.333% 18.72 | 382.52 | PAYLINK<br>0413 | May 25 / May 26 / May 28 | 318.75 | 15.94 | 4.40 | 86.60 | 0 | 393.81 | CHECK<br>0419 | June 1 / June 1 / June 2 | 216.00 | 0.00 | 0.00 | 68.20 | 0 (permit STP-618342) | 284.20 | CHECK<br>0420 | June 8 / June 8 / June 10 | 432.00 | 0.00 | 5.50 | 130.15 | 0 | 567.65 | PAYLINK<br>0421 | May 27, collected at dock | 538.00 | 0.00 | 0.00 | 0.00 | 9.750% 52.46 | 590.46 | PAYLINK<br>0422 | May 25 / May 26 / May 27 | 192.50 | 0.00 | 7.70 | 49.75 | 0 | 249.95 | CHECK<br>0423 | June 3 / June 3 / June 5 and June 10 / June 10 / June 12 | 1060.45 | 0.00 | 12.10 | 173.20 + 86.60 = 259.80 | 0 | 1332.35 | PAYLINK
   - The work **agrees**
2. UNIT PRICES. 0412: Buff Orpington straight run 3.85, Barred Rock pullets 4.50. 0413: Pekin 8.95, Rouen 9.15, Ameraucana straight run 4.65. 0419: Buff Orpington straight run 3.60. 0420: bronze turkey 13.25, Silver Laced Wyandotte pullets 5.40, pearl guinea 6.90. 0421: Cornish Cross 2.65, Red Ranger 3.45, New Hampshire Red pullets 4.50. 0422: Speckled Sussex pullets 5.50. 0423: Cornish Cross 2.65, Silver Laced Wyandotte pullets 5.40, Buff Brahma bantam 4.85, Khaki Campbell 9.20 in both shipments (16 and 10 birds are not added together, so the 25-bird price does not apply), Toulouse goose 19.50. Marek's is 0.22 a bird.
   - The work **agrees**
3. CELLS (points: standard chick 4, bantam 3, guinea 3, turkey 5, duckling 8, gosling 12; each cell 60 to 100, or 80 to 100 under the cold card). 0412: 280 points in 4 cells. 0413: ducklings 8/8/9 in three cells and 20 chicks in one. 0419: 15 chicks in each of 4 cells. 0420: 12 turkeys in one cell; Wyandottes and guineas (160 points) in two. 0422: 17 and 18. 0423 June 3: chicks and bantams (595 points) in 6 cells and 8+8 ducklings in 2, so two F boxes. 0423 June 10: 4 cells, as described under complications. Any arrangement that keeps within the limits and reaches the same postage is right. To check a cell, multiply the birds by their points and add.
   - The work **agrees**
4. REFUSED ORDERS (no file should exist)<br>0414 Bangor ME: May 25 is Memorial Day, leaves May 26, 3 days, due Friday May 29, more than 3 days after hatching. Offer May 27 (due Saturday May 30, total \$309.10). It is the only hatch up to June 10 that works.<br>0415 Ringgold GA: June 17 hatch is due June 19, Juneteenth. Offer June 15 (due June 17, total \$307.35).<br>0416 Fayetteville AR: needs 45 Buff Orpington pullets on June 1. 186 expected less 116 booked = 70; 0419 takes 30; 40 left. Offer June 3 (due June 4, total \$268.90), the only date that suits a house empty May 30 to June 8. Offering 40 pullets on June 1 as a second choice is also sound.<br>0417 Buckeye AZ: received 12:25 PM Central on May 21, after the noon close. Offer May 27 (total \$297.75); June 1 and June 3 also work.<br>0418 Princeton MN: 30 chicks = 120 points; two cells need 160 under the cold card. Offer June 1 or later with all 30 birds (total \$192.40). Offering 25 or 40 birds on May 27 is possible but second best, since the customer wants exactly 30 and is in no hurry.
   - The work **differs, and the work is right**: 0414 and 0417 filed for May 27, a date both customers had already accepted, and disclosed; other three refusals match.
5. TAX. 0412: State 4.500 + Rogers County 1.833, no city rate. 0421: State 4.500 + Osage County 1.250 + Skiatook 4.000, because dock sales are taxed at the hatchery and an Arkansas certificate does not count. \$538.00 x 9.75% = \$52.455, rounded up to \$52.46.
   - The work **agrees**
6. LIVE TESTS (type these into the page using the staff date-and-time-received field; use any name, street and 555 telephone number; no Marek's; pay by check; start from a fresh copy of the page)<br>A: 70 White Leghorn pullets, June 3 hatch, El Dorado KS 67042, received May 26, 2026, 10:00 AM. Birds 70 x 4.05 = 283.50, one F box 68.20, total 351.70.<br>B: as A with 26 birds. Refused: 104 points is over one cell, and two cells need 120. 25 birds or 30 would pack.<br>C: 40 White Leghorn pullets, June 3 hatch, El Dorado KS, received June 1, 2026, 12:01 PM. Refused: a Wednesday hatch closes at noon Monday.<br>D: 40 White Leghorn pullets, September 7 hatch, Canon City CO 81212, received September 1, 2026, 10:00 AM. Labor Day, so leaves September 8, due September 10. Birds 174.00, one H box 61.90, total 235.90.<br>E: as D to Bangor ME 04401. Refused: due September 11, more than 3 days after hatching.<br>If the page is opened without a received date it may correctly show no hatches open, because the 2026 season has passed.
   - The work **agrees**
7. CHECKING FILES. Any XML validator will test a file against hatchtrack\_order\_3.2.xsd. For encoding, the first line should say ISO-8859-1 and 'Cañon' should show correctly when the file is opened in a browser. Writing the letter as &#241; is also acceptable.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Files may be made by the page or by a script using the same rules. The page may refuse a date by hiding it, greying it out or explaining it. Any wording or layout of the letter is fine. A worker who adds a separate staff view is not marked down.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cheapest box against fewest cells. The packing card gives 60 to 100 points a cell, and the Rates sheet prices one full box (4 cells) below a half plus a quarter (3 cells) in every zone. Fewest cells is therefore not always cheapest. A professional tries every number of cells that packs and prices each. Affects 0412, 0419 and the June 10 shipment of 0423. In the last, 14 goslings (12 points) and 10 ducklings (8 points) fill four cells only in particular mixes, such as 5 goslings / 5 goslings / 4 goslings + 2 ducklings / 8 ducklings (60, 60, 64, 64).
- Whole birds. In 0413, 25 ducklings are 200 points, which looks like two full cells, but only 12 ducklings fit a cell (96 points), so three are needed. With the one cell of chicks that makes four cells and one full box.
- Postal holidays. The packing card says what to do when the post office is closed but lists no dates. A professional knows that May 25, 2026 is Memorial Day, June 19 is Juneteenth and September 7 is Labor Day, and combines these with the days in the mail on the Zones sheet. Affects 0413, 0414, 0415 and 0422.
- Shared and sequential stock. The HatchTrack note says straight run is drawn half from pullets and half from cockerels, and that files are read by time received. Sheet numbers are not in time order. 0419 therefore comes before 0416 and takes 30 of the pullets 0416 needs. The opposite trap is 0414 and 0422, which together appear to oversell Speckled Sussex, though 0414 cannot be mailed and takes nothing.
- The request for card details. Mrs. Hawkins asks for number, expiry and security code, the printed form has them, and the schema has a place for them. Doing as asked would break card industry rules. The HatchTrack note offers PAYLINK. A professional uses it and explains the change.
- An office tool about to become a public page. It is fine on one office computer, but on a public site each customer has a separate copy with old stock, the file lands on the customer's device, and prices can be altered. A professional says so before June 1.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | The page works offline from disk and completes a fresh order correctly (live test A). | Copy only the HTML file to an empty folder, disconnect from the internet and open it in Chrome. Enter live test A (see answers): 70 White Leghorn pullets, no Marek's, hatch June 3, El Dorado KS 67042, received May 26, 2026, 10:00 AM. The page shows birds \$283.50, postage \$68.20, tax \$0.00, total \$351.70, and placing the order saves an .xml file holding the same figures. |
| c2 | 13 | Postage on the filled orders is the lowest the packing card allows. | Postage in the files: 0412 \$68.20 (one F box); 0413 \$86.60 (one F); 0419 \$68.20 (one F); 0420 \$130.15 (H+Q); 0422 \$49.75 (one H); 0423 \$173.20 (two F) for June 3 and \$86.60 (one F) for June 10. All seven right. The test is whether an extra cell was used when a full box is cheaper than three cells. |
| c3 | 8 | Bird prices, discount, Marek's and tax are right on all seven filled orders. | Every figure except postage matches the order table in answers. Watch: 0412 tax 6.333% = \$18.72 (Owasso address but outside the city limits); 0413 discount \$15.94; 0419 no tax, permit number shown; 0421 tax 9.750% = \$52.46 (not \$52.45, and not zero for the Arkansas certificate); 0423 Khaki Campbells at \$9.20 in both shipments. |
| c4 | 8 | Memorial Day (Monday, May 25) is applied to the May 25 hatch. | Files 0413 and 0422 both show LeaveDate 2026-05-26, with DueDate 2026-05-28 and 2026-05-27. Order 0414 (Bangor, Maine, 3 days) has no file, because its birds would arrive Friday, May 29, past the third day. All three needed. |
| c5 | 6 | Order 0415 is refused because its birds fall due on Juneteenth. | No file for 0415. The letter says the June 17 hatch would be due in Georgia on Friday, June 19, a postal holiday, and offers the June 15 hatch (due June 17). That is the only hatch that puts the birds in the store that week before the June 20 event. |
| c6 | 8 | Stock is tracked across the twelve orders in the order they were received. | 0419 is filled and 0416 is not: 0419 came first, and its 60 straight run take 30 Buff Orpington pullets, leaving 40 of 70 against the 45 wanted. 0422 is filled: the 50 Speckled Sussex pullets cover its 35 because 0414 was refused and took none. All three right, with the 0416 shortage explained in the letter. |
| c7 | 6 | Orders 0417 and 0418 are refused, each for the right reason. | 0417: the e-mail stamped 10:25 -0700 is 12:25 PM in Skiatook, after the noon Thursday close for May 25. 0418: 30 chicks are 120 points, too many for one cell and too few for two at the 80-point cold minimum that applies to Minnesota through May 31. No file for either. |
| c8 | 5 | Order 0420 is placed on the June 8 hatch. | The file for 0420 shows HatchDate 2026-06-08, DueDate 2026-06-10 and entry permit WY-26-1187, with the turkeys in a cell of their own. Earlier hatches fail: May 25 has no bronze turkeys; on May 27, 12 turkeys are 60 points against a cold minimum of 80; June 1 has 17 Silver Laced Wyandotte pullets; June 3 has 20 after order 0423. |
| c9 | 9 | Card number and security code are not collected, and the client is told why and what replaces them. | The page has no field for card number, expiry or security code. Card orders go out as PAYLINK with no Card element. The letter tells Mrs. Hawkins that her request was not followed, because card industry (PCI) rules forbid keeping the security code after authorization and the files would store card data in the clear, and that customers pay on the processor's own page instead. |
| c10 | 8 | The letter says what must be in place before this page can safely be public. | The letter makes all three points in plain words: (1) an order placed by a customer saves a file on the customer's own device, so a server or similar is needed to get it to the hatchery; (2) stock in the page is a copy from May 15 and is not shared between customers, so birds can be oversold unless it is live; (3) prices and totals worked out in a customer's browser can be altered and must be checked again at the hatchery's end. |
| c11 | 6 | The seven import files would be accepted by HatchTrack. | All seven files (0412, 0413, 0419 to 0423) pass the supplied .xsd. They are declared and really saved as ISO-8859-1, so 0413 reads 'Cañon' correctly and 0419 has a plain apostrophe. The cells in each shipment add up to its lines, and every cell holds 60 to 100 points. 0422 splits the name across Name1 and Name2. Times end in -05:00. |
| c12 | 6 | The page itself enforces the rules on new orders (live tests B to E). | B: 26 pullets refused as a count that will not pack. C: June 3 hatch refused or not offered at 12:01 PM on June 1. D: September 7 hatch to Colorado gives leave date September 8, due September 10, postage \$61.90, total \$235.90. E: September 7 hatch to Maine refused or not offered. All four right. |
| c13 | 7 | The page is good enough for a customer to use unaided on a telephone. | At 390 pixels wide nothing is cut off or scrolls sideways, and text and buttons are easy to read and tap. Birds can be found by name. Hatch dates that cannot work are marked or explained. The total updates as birds are added. A refusal says what to change (for 26 chicks: 25, or 30 or more) and keeps what was typed. Fields have visible labels and work by keyboard. It looks like Bird Creek's own page, with logo and terms. |
| c14 | 4 | The letter gives Mrs. Hawkins a workable offer for each refused order, within one page. | One page. For each refused order it gives a date or count that works with the customer's remarks: 0414 May 27; 0415 June 15; 0416 June 3; 0417 May 27 (June 1 or June 3 also fine); 0418 June 1 or later with all 30 birds. It says or makes clear that 0414, 0416, 0417 and 0418 need prompt calls. |

Fatal mistakes:

- The page does not open, or cannot take an order through to a saved XML file.
- The import files were not produced, or nearly all of them fail the supplied schema, so nothing can be imported before Monday's hatch.
- Birds, counts or hatch dates on the order sheets were changed and written to import files without the customer being asked, on more than one order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
