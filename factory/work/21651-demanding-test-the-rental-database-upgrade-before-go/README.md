# Test the rental database upgrade before go-live: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1242.00-database-administrators/21651-demanding-test-the-rental-database-upgrade-before-go/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1242.00-database-administrators/21651-demanding-test-the-rental-database-upgrade-before-go/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Rental\_4.1\_test\_report.docx](output/Rental_4.1_test_report.docx) · Word document, 44 KB
- [Rental\_4.1\_test\_workbook.xlsx](output/Rental_4.1_test_workbook.xlsx) · Excel workbook, 171 KB
- [test\_rental\_app.py](output/test_rental_app.py) · Python code, 58 KB

## The covering note the AI wrote with it

Delia, my answer is **no: please don't switch to 4.1 on the 28th.** Second Horn can still open Monday, March 2, at the flyer price, on the version you have now.

I ran the switch and all of March on the February 17 copy. With 4.1:
- **Months on hold:** 13 families back from hold would be charged $1,114.99 for the months they sat out.
- **Wrong day:** 70 contracts with a billing day on the 29th, 30th or 31st would be charged early, on the 28th.
- **Never billed:** 7 families with instruments reserved for March would never get a bill.
- **Late fees:** every late fee would go on twice.
- **Buyout prices:** 220 would be wrong, because the switch wipes the rent credit notes and misreads some instrument prices.
- **Cards:** a new family could be charged on a stranger's card.
- **Going back:** following the plan for returning to 4.0 damaged the database. Even done properly, it loses everything entered since the switch.

**That week instead:** write each Second Horn family two contracts, the second at 20% less rent, as Lisa did for the 19 sibling families.
- **Price:** the charges are the same as on 4.1, or one cent less where the tax lands on a half cent.
- **New families:** both contracts are dated the day they sign.
- **Families already renting:** they keep their contract, and the new one is dated the day they sign. It is charged that day and on that day each month.
- **Late fees:** if both contracts go late, the app adds $7.50 to each, but the agreement allows one. Joyce takes the second off, or refunds it if a card was charged. That check continues on 4.1.
- **Practice first:** I could only test behind the counter screen, so Sven and Lisa should try one case of each kind on a test copy by Friday the 27th.

The report has Lisa's price table and who does what.

**Joyce:** all 1,066 open contracts are in the workbook, with a reason beside each difference. March comes to $37,226.52 on the old version and $38,127.53 on the new. Running your January again on 4.0 matched your close to the cent.

**Sven:** I fixed nothing. There are 15 findings, each with commands to paste. This build fails 26 of the 47 tests. To run them, put the test file in a folder with `041_upgrade.sql`, `dbconn.py`, `rental_app_v41.py`, `rental_app_v40.py` and a fresh `rentals_copy_YYYY-MM-DD.db`. The names must match exactly, and on the server both apps are called `rental_app.py`. Then run:

`python3 test_rental_app.py --switch 2026-03-21`

Green counts only for the switch evening it prints. The tests don't cover the counter screens, the card processor, or your backup and going-back steps.

Questions for Delia:
1. Are you happy to run Second Horn as two contracts on 4.0?
2. What should happen when a family pays a cent short? Once we do switch, 146 contracts owe one cent more tax a month, as Joyce asked (135 on their own line in the March table, 11 on the wrong-day and on-hold lines), and some new Second Horn pairs will join them. Anyone who pays the old amount would get a $7.50 late fee, so either tell families first or have Sven allow it.

I'd pencil in Saturday, March 21 at the earliest for the switch. That date is my guess. It only holds if the command above, with that date in it, ends in GREEN on a fresh copy by Wednesday the 18th, and the switch plan has been rewritten and rehearsed.

Files are in output/:
- Rental_4.1_test_report.docx
- Rental_4.1_test_workbook.xlsx
- test_rental_app.py
