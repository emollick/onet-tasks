Dear Janet,

The December rules file and the November review workbook are ready.

In November, 3,361 of 13,471 searches (24.9%) showed the customer nothing, up from 7.9% in October. The new file answers 2,338 of those. At November volumes, the rate would fall to about 7.7%. Most of what remains is goods we do not carry, or small one-off terms below the 10-search cut-off.

I could not run the importer itself. Instead I rebuilt the search from WS-07 and ran all 778 November terms through it. It matched the export on every term before I used it to test the new rules. The file also passes the import checks listed in WS-07.

**Rules file: 36 new rules, 8 updates, 1 deletion**
- **Deadbolt is settled.** Rule R-003 treated lock, latch and deadbolt as one word, so "deadbolt" showed 127 products. I have deleted it, and the search will now show 14. Two small searches, "gate latch" (6) and "lock box" (5), will then show nothing. Each was showing one unrelated item.
- **Two redirects led to pages that had been taken down.** Clearance and sale searches still went to the Fall Sale page, and 68 of those 88 searches ended with the customer leaving the site. Automatic door bottom searches went to a page that has since been merged, and 37 of 47 left. Both now go to live pages.

**For Thomas:** the Not carried sheet has 15 entries.
- Hager, black hinges, door window kits, and screen and storm door closers are new this month.
- Floor closers are also listed. We carry two, but both are backordered.
- I carried his October replies forward, marked "October".

**For Guadalupe:** please import the CSV without opening and saving it in Excel, which may change sizes such as 4-1/2 into dates.

**Judgment calls you may want to check**
- "Push bar" now shows exit devices as well as our storefront push bar sets.
- "1601" on its own is treated as our HX-1601, although Norton uses the same number (4 searches).
- "Pneumatic door closer" goes to our Door Closers page (6 searches).
- I left the hinge redirect on Butt Hinges. The page is live, and customers leave it at about the same rate as the door closer page.

The Summary sheet names Rebecca as preparer and December 10 as the import date. Please correct either if it is wrong.

Files are in output/:
- search_rules_import_2026-12.csv
- search_review_2026-11.xlsx
