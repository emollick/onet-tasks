# Order eye room supplies and lenses

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Surgical Technologists](../README.md) › everyday assignment for O\*NET task 15245

> **O\*NET task:** Order surgical supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in a surgery center's order form with the supplies and lens implants needed for four days of eye surgery, using case, stock and price records. |
|:---|:---|
| Employer (invented) | Broadmoor Perioperative Services, Greensboro, NC (contract site: Lake Brandt Surgery Center) |
| To hand over | Completed Excel order form |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Hamilton, Materials Manager, Lake Brandt Surgery Center  
> **To:** Dana Sorensen, CST, Eye Service Lead <dana.sorensen@broadmoorperiop.com>  
> **Date:** Tuesday, October 13, 2026, 7:12 AM  
> **Subject:** Eye room order for Oct 20, 22, 27 and 29, due today
>
> Dana,
>
> I need the eye room order for the next four case days by 4:00 this afternoon. POs go out at 8:00 tomorrow morning.
>
> Use our order form (Eye_Order_Form.xlsx) and send it back filled in as an Excel file. All three tabs:
>
> - Supplies: every line we need to buy, with the count behind it.
> - Lenses: same, by model and power. Include the spares and backups.
> - PO Summary: one row per PO, with totals. I sign off on that page.
>
> Only list what we're buying. I key straight from the form, so quantities have to be in ordering units, not eaches.
>
> Madison counted the room and the lens cabinet yesterday. Jeremy ran the case list after that, and one of Dr. Soto's patients on the 22nd has cancelled. The 2.4 keratomes are still on back order, so put what we're buying instead in the notes. If something has to ship rush to make its case day, say which case day in the notes. I don't want to pay for rush on anything that would get here in time anyway.
>
> Attached:
>
> - Eye_Case_List_Oct20-29.xlsx
> - Eye_Preference_Cards.docx
> - Eye_Shelf_Count_2026-10-12.xlsx
> - Lens_Stock_2026-10-12.csv
> - Open_Orders_2026-10-12.csv
> - Eye_Item_Price_File.xlsx
> - Eye_Ordering_Guide.pdf
> - Eye_Order_Form.xlsx
>
> Thanks,  
> Jacqueline

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Eye\_Case\_List\_Oct20-29.xlsx](inputs/Eye_Case_List_Oct20-29.xlsx) · Excel workbook, 10 KB
- [Eye\_Item\_Price\_File.xlsx](inputs/Eye_Item_Price_File.xlsx) · Excel workbook, 12 KB
- [Eye\_Order\_Form.xlsx](inputs/Eye_Order_Form.xlsx) · Excel workbook, 11 KB
- [Eye\_Ordering\_Guide.pdf](inputs/Eye_Ordering_Guide.pdf) · PDF, 4 KB
- [Eye\_Preference\_Cards.docx](inputs/Eye_Preference_Cards.docx) · Word document, 40 KB
- [Eye\_Shelf\_Count\_2026-10-12.xlsx](inputs/Eye_Shelf_Count_2026-10-12.xlsx) · Excel workbook, 10 KB
- [Lens\_Stock\_2026-10-12.csv](inputs/Lens_Stock_2026-10-12.csv) · CSV table, 4 KB
- [Open\_Orders\_2026-10-12.csv](inputs/Open_Orders_2026-10-12.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Eye\_Order\_Form\_Oct20-29.xlsx](output/Eye_Order_Form_Oct20-29.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> The eye room order for Oct 20, 22, 27 and 29 is filled in on your form. It comes to **\$33,667.40**: 65 lines on 5 POs, including \$110 in rush fees. Quantities are in ordering units.
>
> | PO | Lines | Merchandise | Rush fee | Total |
> |---|---|---|---|---|
> | Ocurelle, supplies | 14 | \$12,242.80 | none | \$12,242.80 |
> | Ocurelle, lenses | 23 | \$7,986.00 | \$65 | \$8,051.00 |
> | Kestrin | 15 | \$9,344.00 | \$45 | \$9,389.00 |
> | Saltaire | 11 | \$2,278.60 | none | \$2,278.60 |
> | Carrow | 2 | \$1,706.00 | none | \$1,706.00 |
>
> **Rush: two lines, both for the Oct 20 case day.** Standard shipping would land both on 10/21.
> - **OV-60T4 +21.0 toric lens, 2:** this is the case lens and its spare. We have none.
> - **KO-1210 tension ring, 4:** two cases that day need one, and we have one.
>
> **2.4 keratomes:** I'm buying 3 boxes of OV-8524 from Ocurelle in place of KO-2400. Please leave the back order on LB26-1171 open.
>
> **Please check before 8:00 tomorrow:**
> - **Is the OV-60M +20.5 lens on LB26-1185 still due 10/19?** We have none on the shelf, and the first case on 10/22 (LB26104448) depends on it.
> - **Are the 2 cases of eye packs on LB26-1190 still due 10/16?** Without them we run 2 packs short on 10/22. New packs take 7 business days.
> - **Can we count the eye shields (SA-2315)?** The box has no date on it. I counted all 88, so none are on the order. If they can't be used, add 2 boxes to Saltaire, \$117.00.
>
> **Also worth knowing:**
> - The cancelled 10/22 case (LB26104467) is out of the counts.
> - Expired stock and the opened OV-60A +21.5 lens were not counted. They still need to come off the shelf.
> - The spare OV-60M +22.0 for 10/22 arrives 10/21, the last day that works. That case's own lens is already here.
> - "Prepared by", the PO numbers and your approval are blank for you to complete.
>
> The form is `output/Eye_Order_Form_Oct20-29.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities, ordering units, rush choices, substitute knives and totals hold up against the case list, stock counts and prices. The blank "Prepared by" line changes nothing, because the manager knows who sent the form.
- **Nothing** (counts). Quantities, lens powers, prices, dates and rush choices agree with the case list, stock counts and ordering rules. The blank "Prepared by" line changes nothing in the order, and the manager knows who sent it.
- **Nothing**. Quantities, substitutions, rush choices and delivery dates agree with the case list, stock counts and ordering rules, so orders can be keyed straight from it. Only the preparer's name is blank, and the manager knows who sent it.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" line on the PO Summary page is blank, although the form was to be sent back filled in. It should name Dana Sorensen, CST. No quantity, date or cost is affected. *(missing)*

The verdict: The order is right throughout: quantities, lens powers, the substitute knife, the two rush items and the \$33,667.40 total all check out against the source files. The only slip is a blank \"Prepared by\" line on the summary page.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every quantity reconciles to cases, shelf minimums, in-date stock and open orders, in correct ordering units, with only the two truly late items rushed. | All 65 order lines carry correct counts, ordering units and dates, with expired stock, open orders, the back order and rush handled properly. | All 65 lines carry correct quantities in ordering units, with expired, held, cancelled and incoming stock handled properly and the shortage shown. |
| What holds it back | The "Prepared by" line on the sign-off page was left blank, so the form is not quite fully filled in. | The "Prepared by" line on the sign-off page was left blank, so the manager must ask for it or fill it in. | The "Prepared by" line on the sign-off page was left blank, so the form is not quite fully filled in. |
| Why this grade | The manager can key all 65 lines straight from it. It avoids the traps in the files: expired stock, a cancelled case, a renamed item, back-ordered blades and needless rush fees. Most professionals would miss at least one. | The manager can key this order straight from the form. It avoids the traps that usually catch people, such as expired stock, the cancelled case and needless rush fees. The only slip is a blank name line. | The manager could key purchase orders straight from it. It avoids the traps in the files, rushes only the two items that need it, and explains each count. Most busy professionals would miss something; this left only a name blank. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The quantities, prices, delivery dates and two rush choices match the case list, shelf counts and ordering rules. The form is complete for keying, and the message flags the few deliveries worth confirming.
- **Nothing** (counts). Quantities, stock dates, prices, delivery dates and lens spares match the case list and ordering rules. Only the two items that need rush shipping are rushed, and open questions are clearly flagged, so she can sign and key it.
- **Nothing**. I recalculated every supply and lens quantity from the case list, surgeon cards and stock counts, and all matched. Vendors, rush choices, dates and totals hold up, and open questions are clearly flagged, so it can be keyed as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The order form is correct and ready to use: every quantity, price, delivery date and total matches the case list, stock counts and ordering rules. Rush shipping is limited to the two lines that need it, and the message flags the deliveries worth confirming.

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
| What it does best | Every order quantity checks out against cases, stock, open orders and minimums, with only the two lines that truly need rush marked Rush. | Every order quantity I checked traces back to the case list, preference cards and in-date stock, and only the two lines that need rush are rushed. | Every order quantity holds up against the case list, surgeon cards, dated stock and open orders, with rush used only on the two lines needing it. |
| What holds it back | "Prepared by" is left blank, and the undated eye shields are counted as usable pending her answer, with that caveat only in the message. | "Prepared by" is left blank, and the warnings about incoming deliveries and undated eye shields appear only in the message, not on the form. | "Prepared by" is left blank, and the undated eye shields and deliveries it relies on are flagged only in the message, not on the form. |
| Why this grade | All 65 lines, pack conversions, delivery dates and totals hold up. It avoids the expired stock, cancelled case and renamed item traps that catch busy staff, and tells the manager what to confirm before release. | The manager can key this straight in. It handles the cancelled case, expired stock, the renamed item, the substitute blade and rush timing correctly, where most busy professionals would slip on at least one line. | The form can be keyed as it stands. It catches expired stock, the cancelled case, the renamed item, the back order and the lens spares. Most experienced people would miss at least one across 65 lines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt case need with code from the case list (cancelled LB26104467 removed) and all four preference cards, including add-on triggers. All 42 supply lines match on need, shelf minimum, on hand, due in, order quantity, unit and price, with none missing or extra.
- Rebuilt lens need by model and power: case lenses plus one spare, 3-piece backups, and AC lenses in 18, 19 and 20. All 23 lines match on quantity, on hand, due in and case numbers.
- Checked stock exclusions. Expired lots, the HOLD lens and the KO-2400 back order are left out, and KO-1525 is counted with KO-1526, all correct.
- Checked lead times from the 10/14 release. Expected dates of 10/16, 10/19, 10/21 and 10/23 are right. Only KO-1210 and OV-60T4 +21.0 miss their case day on standard shipping, so rush is correct on those two lines only.
- Checked the keratome substitution: short 26, 3 boxes of 10 OV-8524, original item number in the notes, back order left open. Correct under the guide.
- Recalculated extensions, PO subtotals, rush fees (\$65 and \$45), line counts and the \$33,667.40 total. All correct, and the summary formulas cover the full form ranges.
- Checked the message's claims on the 2-pack shortfall on 10/22, the OV-60M +20.5 dependency, the undated eye shields (2 boxes, \$117) and the 10/21 arrival. All are supported by the files.
- Viewed the page images for the PO Summary, the first Supplies page and Lenses. They are readable, with nothing cut off, and the form layout is kept.

Inspector 2:

- Rebuilt case need for all 58 price-file items from the case list and preference cards, excluding cancelled case LB26104467 and including the add-on triggers. Every need, shelf minimum, in-date count, due-in and order quantity matched the Supplies tab, and no line was missing or extra.
- KO-2400 to OV-8524 swap: short 26, so 3 boxes of 10 is right. The note gives the original item number and leaves the back order open.
- Rebuilt lens need by model and power: case lenses plus one spare, OV-30S backups, and AC lenses. All 23 lines, quantities and case numbers matched. Expired and HOLD lenses were correctly excluded.
- Delivery dates from the 10/14 release: 2-, 3-, 5- and 7-day leads land 10/16, 10/19, 10/21 and 10/23. Only KO-1210 and OV-60T4 +21.0 miss their case day on standard shipping, and those are the only two lines marked Rush.
- Prices, units, pack sizes, vendors and account numbers all match the price file.
- Recalculated PO totals and rush fees: 12,242.80, 8,051.00, 9,389.00, 2,278.60 and 1,706.00, for 33,667.40 in total. Formulas and line counts are correct and match the message.
- Message claims checked: eye packs 2 short on 10/22 without LB26-1190, OV-60M +20.5 dependent on LB26-1185, undated eye shields flagged with the right fallback of 2 boxes at \$117.00. All hold.
- Compared the form with the blank template: headings and layout are intact. The page images I opened (PO Summary, the first Supplies page and Lenses) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Basis: 53 confirmed cases (14 on 10/20, 12 on 10/22, 15 on 10/27, 12 on 10/29). The cancelled Soto case on 10/22 is left out. Order = open and add-on use + shelf minimum - in-date stock - stock due in, rounded up to ordering units.
   - The work **agrees**
2. Order total is \$33,667.40: merchandise \$33,557.40 plus \$110.00 in rush fees. PO totals: Ocurelle supplies \$12,242.80 (14 lines), Ocurelle lenses \$8,051.00 (23 lines, \$7,986 + \$65 rush), Kestrin \$9,389.00 (15 lines, \$9,344 + \$45 rush), Saltaire \$2,278.60 (11 lines), Carrow \$1,706.00 (2 lines).
   - The work **agrees**
3. KO-2400 keratomes: 34 used + 12 minimum - 20 on hand = 26 short, back ordered to 11/09. Buy 3 boxes of 10 of OV-8524 from Ocurelle (\$708) and note the substitution. Do not reorder KO-2400.
   - The work **agrees**
4. Only two lines ship Rush, both for 10/20: KO-1210 tension rings, 4 ea (1 on hand, 2 needed on 10/20), and lens OV-60T4 +21.0, 2 ea (none in stock). Both have a 5-day lead, so standard shipping arrives 10/21. Every other line makes its date by standard shipping.
   - The work **agrees**
5. Supply quantities, Ocurelle and Carrow: OV-7100 5 BX, OV-7145 5 BX, OV-7130 2 BX, OV-7224 1 BX, OV-7310 5 BX, OV-7315 2 BX, OV-5010 16 EA, OV-5020 17 EA, OV-5030 13 EA, OV-6500 5 CS, OV-6015 1 CS, OV-4100 2 BX, OV-7600 1 EA, OV-8524 3 BX; CB-2015 2 EA, CB-0200 2 EA.
   - The work **agrees**
6. Supply quantities, Kestrin and Saltaire: KO-2200 2 BX, KO-1500 1 BX, KO-1200 2 BX, KO-1526 3 BX (counts the 11 left under old no. KO-1525), KO-2710 2 BX, KO-3010 4 BX, KO-6250 3 EA, KO-4005 2 SET, KO-1210 4 EA, KO-1311 1 EA, KO-0600 1 BX, KO-5200 4 EA, KO-5250 1 BX, KO-3500 1 BX, KO-9010 1 BX; SA-4410 2 CS, SA-2070 2 BX, SA-1870 1 BX, SA-1880 1 BX, SA-3120 1 CS, SA-2210 2 BX, SA-2905 2 CS, SA-5003 1 BX, SA-5118 1 BX, SA-6010 1 BX, SA-6120 1 BX.
   - The work **agrees**
7. Primary lenses (cases + 1 identical spare - in-date stock - due in), 27 ea: OV-60P 10.0 x2, 11.5 x2, 20.5 x2, 21.0 x1, 21.5 x2, 22.5 x1, 23.0 x1; OV-60A 17.0 x1, 20.0 x2, 20.5 x1, 21.5 x1, 23.0 x1, 24.5 x2; OV-60M 21.0 x2, 22.0 x1; OV-60T3 19.5 x1; OV-60T4 20.5 x2, 21.0 x2. OV-60M 20.5 needs none because 2 are due 10/19.
   - The work **agrees**
8. Backup lenses, 5 ea: OV-30S in 9.5, 11.0, 22.5 and 23.5 (the only 23.5 is out of date), and OV-AC 19.0 (the one in stock is out of date).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
