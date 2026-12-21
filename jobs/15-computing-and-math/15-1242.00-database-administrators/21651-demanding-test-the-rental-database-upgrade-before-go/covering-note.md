Delia, my answer is **no: please don't switch to 4.1 on the 28th.** Second Horn can still open Monday, March 2, at the flyer price, on the version you have now.

I ran the switch and all of March on the February 17 copy. With 4.1:
- **Months on hold:** 13 families back from hold would be charged $1,114.99 for the months they sat out.
- **Wrong day:** 70 contracts with a billing day on the 29th, 30th or 31st would be charged early, on the 28th.
- **Never billed:** 7 families with instruments reserved for March would never get a bill.
- **Late fees:** every late fee would go on twice.
- **Buyout prices:** 220 would be wrong, because the switch wipes the rent credit notes and misreads some instrument prices.
- **Cards:** a new family could be charged on a stranger's card.
- **Going back:** the plan for returning to 4.0 damaged the database when I followed it.

**That week instead:** write each Second Horn family two contracts, the second at 20% less rent, as Lisa did for the 19 sibling families. On the copy, each charge came out to the cent what 4.1 would charge. The report has Lisa's price table and who does what. I could only test behind the counter screen, so Sven and Lisa should try one pair on a test copy by Friday the 27th.

**Joyce:** all 1,066 open contracts are in the workbook, with a reason beside each difference. March comes to $37,226.52 on the old version and $38,127.53 on the new. Running your January again on 4.0 matched your close to the cent.

**Sven:** I fixed nothing. There are 14 findings, each with commands to paste. Put the test file in the build folder and run `python3 test_rental_app.py`. This build fails 25 of 46. The tests don't cover the counter screens, the card processor, or your backup and going-back steps.

Questions for Delia:
1. Are you happy to run Second Horn as two contracts on 4.0?
2. What should happen when a family pays a cent short? Once we do switch, 146 contracts owe one cent more tax a month, as Joyce asked. Anyone who pays the old amount would get a $7.50 late fee, so either tell families first or have Sven allow it.

I'd pencil in Saturday, March 21 at the earliest for the switch. That date is my guess, and only holds if the tests are green by the 18th.

Files are in output/:
- Rental_4.1_test_report.docx
- Rental_4.1_test_workbook.xlsx
- test_rental_app.py
