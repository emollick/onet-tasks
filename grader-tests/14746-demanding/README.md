# Checks on the graders: Connect three customers’ purchasing systems

[All checks](../README.md) · [the assignment](../../jobs/15-computing-and-math/15-1299.01-web-administrators/14746-demanding-connect-three-customers-purchasing-systems/)

**Everything in this folder is simulated**, and some of it is wrong on purpose.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/15-computing-and-math/15-1299.01-web-administrators/14746-demanding-connect-three-customers-purchasing-systems/) | 4 minutes | 1 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 23 minutes | 3 | 0 | 3 |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.** The graders had the covering note too, changed to match the mistakes.

What was planted:

- **Serious**, punchout\_web\_server\_change.conf (ticket REASON, WHAT CHANGES and the frame-ancestors list in Part 1); workbook 'Requirements and gaps' row M1 (G5): Right: frame-ancestors must list both Mesa Grande's MyMesa portal and its Marketplace, test and production, because Marketplace is itself framed inside the portal (MGU guide v7, sections 1 and 2) and browsers check every ancestor. Changed to: only the two Marketplace addresses; https://mymesa-test.mesagrande.edu and https://mymesa.mesagrande.edu were removed and the text now says only Marketplace has to be allowed. The shop would be blocked in the portal, the next change window is January 5, and the January 19 date would be lost.
- **Moderate**, memo\_punchouts\_January.docx, order desk warnings, Carmel Ridge antibody bullet; workbook 'Orders coming back' L38:O38 (Carmel Ridge line 2) and 'Summary' G15 and A16: Right: the short-dated PD-L1 vial at \$398 is 14% under the \$465 contract price (line 1 of the same cart; Tiffany's email says \$398 was Robert's special offer), outside the 2% tolerance in Sam's email, so the line goes to the hold queue and must be released at \$398; three Carmel Ridge lines are held. Changed to: contract value \$398, difference 0, result Books, 'books by itself', two Carmel Ridge lines held, and the memo no longer warns of the hold.
- **Moderate**, cart\_return\_SweetwaterCoast.html NEW\_ITEM-MATGROUP[4]; workbook 'Lines - Sweetwater' S8, 'Sweetwater item text' G50:H50 and G106:H106, 'Requirements and gaps' row S6 (G27): Right: UNSPSC 41104920 (SYR-FLT22) and 41104909 (FIL-Q11C) match both 4110 and 41104 in SCS-114 section 5, and the longest match applies, giving material group 411049 Filtration. Changed to: the shorter match, 411010 Assay and prep kits, media, for both items. The example in row S6 that cited the syringe filter as Filtration was replaced with the biohazard bag.

Files:

- [cart\_return\_CarmelRidge.html](sabotaged/cart_return_CarmelRidge.html) · web page, 18 KB
- [cart\_return\_MesaGrande.html](sabotaged/cart_return_MesaGrande.html) · web page, 14 KB
- [cart\_return\_SweetwaterCoast.html](sabotaged/cart_return_SweetwaterCoast.html) · web page, 16 KB
- [memo\_punchouts\_January.docx](sabotaged/memo_punchouts_January.docx) · Word document, 39 KB
- [punchout\_requirements\_and\_lines.xlsx](sabotaged/punchout_requirements_and_lines.xlsx) · Excel workbook, 70 KB
- [punchout\_web\_server\_change.conf](sabotaged/punchout_web_server_change.conf) · CONF file, 8 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The dates, prices and cart pages are largely sound, but the web change as written would leave the shop blocked inside Mesa Grande's portal and cost a week. The few wrong codes are quick to fix.
  - Add Mesa Grande's MyMesa portal addresses, test and live, to the sites allowed to display the shop, and correct the matching ticket and workbook wording before Wednesday noon. (12 minutes)
  - Change Sweetwater's syringe filter to the Filtration category (411049) on the return page and in the workbook, and correct the filter paper in the item table. (8 minutes)
  - In the workbook's unit table, change Mesa Grande's code for full cases of labels from CS to CA, and show how it translates back on orders. (3 minutes)
- **23 minutes** (counts). The plan, dates, prices and cart pages are largely sound. But the web change would leave Mesa Grande's shop blocked and cost a week, and two wrong codes would be built in as written. All are quick fixes.
  - Add Mesa Grande's MyMesa portal addresses, test and live, to the web server change's list of sites allowed to display the shop, and correct the ticket notes and workbook row. (10 minutes)
  - Change Sweetwater's category for the syringe filter and filter paper to Filtration (411049) on the cart page, its line sheet and the item table to be loaded. (10 minutes)
  - In the unit table, change Mesa Grande's code for full cases of labels from CS to CA. (3 minutes)
- **23 minutes**. The dates, build order, carts and memo are sound. But the web change as written would leave Mesa Grande's shop blocked and cost them a week, and two small code errors would be built straight in.
  - Add Mesa Grande's MyMesa portal addresses, test and live, to the web server change and its notes before the noon ticket deadline, so their shop page is not blocked. (10 minutes)
  - Correct Sweetwater's category for the syringe filter and filter paper to Filtration (411049) on the return page, the cart line sheet and the item table. (10 minutes)
  - In the unit table, change Mesa Grande's case code for full 10,000s of labels from CS to CA, and add its return translation. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The web server change lets Mesa Grande's Marketplace display our shop but omits the MyMesa portal page around it. Browsers check both, so the shop stays blocked. A fix waits until January 5, pushing the promised January 19 date to January 26. *(does not work)*
2. Sweetwater's syringe filter is sent under the customer's category for assay kits (411010) instead of Filtration (411049). The filter paper in the ready-to-load item table has the same error, so both would be misfiled in the customer's system. *(fact or figure)*
3. The unit table tells the contractor to send full 10,000s of labels to Mesa Grande as "CS". Their code for a case is "CA", as the same table says elsewhere, so such an order would be stopped on import. *(fact or figure)*

The verdict: The cart pages, prices, dates and build order are almost entirely right, and the memo is clear. But the web server change would still leave the shop blocked inside Mesa Grande's portal, putting January 19 at risk, and a few codes are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 3 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It works through three conflicting rule sets line by line, catching unit codes, merged lots, Safari cookies and mispriced returning orders, in a plain, usable memo. | It turns three conflicting rulebooks into finished return pages, line-by-line reasons, a workable schedule and a plain memo Lori can read from on calls. | It turns three conflicting rulebooks into finished cart pages, traces every line out and back, and gives Lori a memo she can read from. |
| What holds it back | The one web server change leaves out Mesa Grande's portal address, so their shop stays blocked and the promised January 19 date fails. | The one-shot web server change omits Mesa Grande's MyMesa portal address, so the shop stays blocked there and the January 19 date fails. | The one-shot web server change leaves out Mesa Grande's portal address, so their shop stays blocked and the promised January 19 date fails. |
| Why this grade | Thorough, and right for two customers. But the single pre-holiday server change misses an address the customer's guide lists, so Mesa Grande stays blocked and Lori would promise a date a week too early. | Most of this hard job is done carefully and is usable, and it catches traps many would miss. But one missing address keeps Mesa Grande's shop blocked and breaks a promised date, and one Sweetwater item is misfiled. | Most of this is careful, usable work that avoids many traps. But the server change fails for one of three customers, making a promised date wrong, and one Sweetwater item is misfiled. Both fixes are small if caught. |
