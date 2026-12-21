# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rental\_4.1\_test\_report.docx

[Open the file](output/Rental_4.1_test_report.docx) · Word document, 44 KB

For Delia Bradley, Sven Gonzalez and Joyce Lawson \| Friday, February 20, 2026

#### The answer

| **No. Please do not switch to 4.1 on Saturday the 28th.** Second Horn can still open on Monday, March 2, at the price on the flyers, on the version you have now. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|

I ran the switch and all of March on the February 17 copy of the database. This is what would have happened:

- **Charged for months on hold.** 13 families who came back in February would be charged for the months they sat out: \$1,114.99 on March 1 and 2. Eight of them have a card on file, so the money would be taken straight away.

- **Charged early.** 70 contracts with a billing day on the 29th, 30th or 31st would be charged on March 28, and on the 28th of every month after that.

- **Not charged at all.** 7 families who have reserved an instrument for March would never get a bill.

- **Late fees doubled.** Every late fee goes on twice. Parents who split a payment would be treated as not having paid, and get late fees too.

- **Wrong buyout prices.** All rent credit notes are wiped in the switch, so on 209 contracts the family would be quoted too much. On another 11 they could buy their instrument for 25 cents or nothing.

- **A stranger's card.** A new contract can pick up the stored card of a family whose contract was voided. Sven's own two-instrument test contract picked one up.

The plan for going back does not work either. Following it as written damaged the database in my trial. Even done properly, going back loses everything entered since the switch.

Sven's tests could show little of this. They ran the upgrade with a different tool from the one the server uses, and checked January and a handful of contracts. Much of 4.1 is sound (see page 3).

#### What I need from you, Delia

- Your go-ahead to stay on 4.0 and run Second Horn as two contracts.

- A word on one cent. 4.1 rounds tax up, as Joyce asked, and on 146 contracts the family will owe a cent more a month. 53 of those have no card on file. If someone pays the old amount, the bill stays a cent short and a \$7.50 late fee follows. New Second Horn pairs can add to the 146. Tell them all beforehand, or let Sven know a cent short is fine?

#### When can we switch?

When Sven has a build that passes all 47 tests, the switch plan has been rewritten and tried on a copy, and I have rerun Joyce's comparison for the month ahead. I would pencil in **Saturday, March 21** at the earliest, and keep it only if this is GREEN on a fresh copy by Wednesday the 18th:

> python3 test_rental_app.py --switch 2026-03-21

Green counts only for the evening it prints. The date is my guess; Sven knows better.

#### What we do instead in the week of March 2

Keep 4.0 and write each Second Horn family **two contracts**: the first instrument at full rent, the second at 20% less. That is how Lisa already set up the 19 families with the sibling rate. I tried it on the copy with a clarinet and a cello. A Spokane family pays \$32.73 and \$40.80, the same as on 4.1, and each instrument earns its own rent credit. Where the tax lands on a half cent, 4.0 charges one cent less than 4.1 will: a second clarinet or trumpet with maintenance in Spokane is \$27.27 now and \$27.28 on 4.1.

The flyer says "same contract". On paper it can be: one signed agreement listing both instruments, with both contract numbers on it. A family already renting keeps the contract they have and gets a new one for the second instrument, dated the day they sign. They then have two billing days. (4.1 would have one.)

| **Who**   | **What**                                                                                                                                                                                                                                                                                  | **By**           |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **Delia** | Tell Lisa and the schools that Second Horn opens as advertised. The flyers stand.                                                                                                                                                                                                         | Fri, Feb 27      |
| **Sven**  | Leave the server on 4.0. On a test copy, try two cases with Lisa on the counter screen, since I could only test behind it: a new family with two contracts, and a second contract for a family already renting. Check that every new contract gets its first charge the day it is signed. | Fri, Feb 27      |
| **Lisa**  | New family: two contracts, both dated the day they sign. Both are charged that day, then on that day of every month.                                                                                                                                                                      | From Mon, Mar 2  |
| **Lisa**  | Family already renting: leave their contract as it is. Date the new one the day they sign, never back to the first one's start. Signed on March 3, it is charged on March 3, April 3 and so on. The first contract keeps its own day.                                                     | From Mon, Mar 2  |
| **Lisa**  | Every second instrument: rent from the table below, maintenance at full price. Note on it: "Second Horn, 20% off, with" and the other contract's full number, as printed (it may start with R23, R24, R25 or R26).                                                                        | From Mon, Mar 2  |
| **Lisa**  | If they want automatic payment, ask whether the card is for both contracts and store it on both. A card may be used only for the contract it was given for.                                                                                                                               | From Mon, Mar 2  |
| **Joyce** | If both contracts of a pair go late, 4.0 adds \$7.50 to each. The agreement promises one, so take the second off. If a card is on file, it is charged the same morning, so refund it instead. Find the pairs by the "Second Horn" note.                                                   | From Thu, Mar 12 |

**Monthly rent for the second instrument** (before maintenance and tax)

| **Instrument**  | **Full** | **Second** | **Instrument**     | **Full** | **Second** |
|-----------------|----------|------------|--------------------|----------|------------|
| Flute           | 24.00    | 19.20      | French horn        | 62.50    | 50.00      |
| Clarinet        | 25.00    | 20.00      | Oboe               | 58.00    | 46.40      |
| Trumpet         | 25.00    | 20.00      | Bell and snare kit | 18.00    | 14.40      |
| Trombone        | 27.50    | 22.00      | Violin             | 19.50    | 15.60      |
| Alto saxophone  | 42.00    | 33.60      | Viola              | 22.00    | 17.60      |
| Tenor saxophone | 56.00    | 44.80      | Cello              | 38.00    | 30.40      |

These pairs can stay as two contracts when 4.1 does arrive. The 19 sibling families came through with their rent unchanged. Where the tax lands on a half cent they will owe a cent more (see page 1). 4.1 also adds one late fee per contract, so Joyce's check on pairs goes on.

#### March side by side

Joyce, the sheet "March comparison" has all 1,066 contracts, with reasons. Monthly charges only:

| **If we switch on the 28th**                    | **Contracts** | **4.0**         | **4.1**         | **Difference** |
|-------------------------------------------------|---------------|-----------------|-----------------|----------------|
| Same day, same amount                           | 800           | \$29,497.08     | \$29,497.08     | 0.00           |
| On hold, no charge in either                    | 27            | 0.00            | 0.00            | 0.00           |
| One cent more tax (intended)                    | 135           | 4,532.53        | 4,533.88        | +1.35          |
| Scholarship: the \$0.00 line is gone (intended) | 14            | 0.00            | 0.00            | 0.00           |
| Wrong day: March 28, not 29, 30 or 31           | 70            | 2,555.52        | 2,555.62        | +0.10          |
| Charged for months on hold                      | 13            | 425.95          | 1,540.95        | +1,115.00      |
| Never charged                                   | 7             | 215.44          | 0.00            | -215.44        |
| **Total**                                       | **1,066**     | **\$37,226.52** | **\$38,127.53** | **+\$901.01**  |

The extra cent also falls on 10 wrong-day contracts and 1 charged for months on hold, 146 in all.

February 18 to 28 is worked forward from the February 17 copy, so contracts written, returned or put on hold since then are not in it. I also ran your January again. On 4.0 it matches your close to the cent. On 4.1 it gives 154 late fees instead of 59, which is \$712.50 too much. That assumes every family pays the extra cent where there is one. With the payments exactly as they came in, the count is over 330.

#### What is sound

Every past charge and payment came across to the cent, and closed months match January as filed. If the upgrade stops half way, nothing is changed. The 20% discount, tax rounding, scholarship loans, adding and returning an instrument, and picking up a missed morning all work as the notes and the agreement say.

#### For Sven: what I found

I have changed nothing. The workbook has, for each number below, the lines to look at (sheet "Findings") and commands to paste with what they print (sheet "How to repeat"). Line numbers are in 041_upgrade.sql; "app" means rental_app_v41.py.

| **No.** | **What you will see**                                                                                                                                                                                                                                                                                        | **Where**                       | **Tests**           |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|---------------------|
| **F01** | dbconn.py upgrade empties contract_events (1,108 rows) and credit_adjustments (409). Your run used the sqlite3 command line, where foreign keys are off. dbconn turns them on, and line 7 cannot turn them off inside a transaction.                                                                         | 6-7, 49; dbconn.py 17           | T05 T06 T42 T43     |
| **F02** | next_bill_on is empty for contracts not billed yet. They are never charged.                                                                                                                                                                                                                                  | 47                              | T12 T22             |
| **F03** | Billing days 29 to 31 drop to the 28th for good. A contract signed March 31 skips April. An agreed day changed since the last charge is ignored.                                                                                                                                                             | 47; app 55                      | T11 T16 T21 T22     |
| **F04** | After a hold the job charges one past month per run until it has caught up.                                                                                                                                                                                                                                  | 47; app 38, 125                 | T13 T14 T15 T19 T22 |
| **F05** | The 5:30 run adds each late fee again. Two unpaid instruments get two fees in a single run. The unique index does not stop rows with an empty line_id.                                                                                                                                                       | 100; app 58-63                  | T24 T25             |
| **F06** | Half payments never add up to PAID. 23 contracts pay this way.                                                                                                                                                                                                                                               | 144                             | T27 T28             |
| **F07** | "\$845" becomes 0 and "1,425.00" becomes \$1.00. 16 instruments, 11 on rent.                                                                                                                                                                                                                                 | 24                              | T09 T44             |
| **F08** | Two or more credit notes: rent is credited once per note. 28 contracts. **Hidden until F01 is fixed.**                                                                                                                                                                                                       | 165, 173                        | T43 T45             |
| **F09** | Two instruments: each gets the rent of both as credit.                                                                                                                                                                                                                                                       | 171-172                         | T45                 |
| **F10** | A voided contract's number is reused and its card is still there. Your TEST-1 is contract 1930, so \$32.70 and \$40.77 go on the card of a practice contract voided this week.                                                                                                                               | 33                              | T34 T35             |
| **F11** | The same instrument can go out on two contracts. 4.0 refuses. Lower priority.                                                                                                                                                                                                                                | 49                              | T37                 |
| **F12** | Voiding fails once a payment is taken, and returns are not written to the history. Lower priority.                                                                                                                                                                                                           | app 138, 114                    | T39 T40             |
| **F13** | Switch plan step 1: cp misses what is still in rentals.db-wal while the counter app runs. 8 payments were missing in my trial.                                                                                                                                                                               | server notes                    | by hand             |
| **F14** | Going back: the old -wal file is replayed onto the restored database, and the integrity check fails. Even done cleanly, going back on March 8 loses all 263 monthly charges 4.1 writes by then (\$9,213.96) and every payment since the 28th.                                                                | server notes                    | by hand             |
| **F15** | A contract paid and then voided in 4.0 stops the upgrade: FOREIGN KEY constraint failed, nothing changed. 4.0 deletes the charge and leaves the payment. None in this copy, but one void on the switch day can be enough. With only F01 fixed, the upgrade goes through and carries the stray payment along. | 105, 112; rental_app_v40.py 112 | T47                 |

##### Running the tests

Put test_rental_app.py in a folder with these five files, under exactly these names: 041_upgrade.sql, dbconn.py, rental_app_v41.py, rental_app_v40.py and a fresh rentals_copy_YYYY-MM-DD.db (made with .backup). On the server both apps are called rental_app.py, so copy each in under its name here. Then run, with the evening you plan to switch:

> python3 test_rental_app.py --switch 2026-03-21

It takes about 15 seconds, works on its own copies, and ends in GREEN or RED. This build is red: 26 of 47 fail. Without --switch it tests the last evening of the month the copy was taken in. It upgrades with dbconn.py, as the server does. The tests rely on the table and function names in your release notes.

Can you trust green? I repaired a private copy of the build and it went green for every switch evening in March and five other month ends. Then I put 59 faults in, one at a time, and each turned it red. Six of them show only when the first run after the switch or a hold does not happen, so the tests skip that run on purpose. Green counts only for the switch evening it names: one fault shows only for a switch in the middle of a month. I have not included that copy, since you asked to do the fixing.

##### What neither the tests nor I covered

- The counter screens and the card processor, which are not on the share.

- The first charge on the day a contract is signed. 4.0's nightly job does not write it, yet every contract has one, so the counter app must. Sven, please check that part against 4.1.

- The switch plan (F13, F14). It needs its own rehearsal on a copy, with the counter app running.

## Rental\_4.1\_test\_workbook.xlsx

[Open the file](output/Rental_4.1_test_workbook.xlsx) · Excel workbook, 171 KB

**Sheet: Summary**

| Rental app 4.1: database test results |   |   |   |   |   |
|---|---|---|---|---|---|
| Build of February 16, 2026, tested on the database copy of February 17. Goes with the Word report of the same name. |   |   |   |   |   |
| No. Do not switch to 4.1 on February 28. Second Horn can still open March 2, on 4.0. |   |   |   |   |   |
| 15 findings: 13 must be fixed before any switch, 2 should go in the same build. Two of the 13 are in the switch plan, not the software. |   |   |   |   |   |
| Tests | Passed | Failed | Total |   |   |
| In Sven's test file (T) | 21 | 26 | 47 |   |   |
| Done by hand (H) | 5 | 6 | 13 | Two are notes, neither pass nor fail |   |
| Total | 26 | 32 | 60 |   |   |
| March, every contract that is not closed |   |   |   |   |   |
| What happens under 4.1 | Contracts | 4.0 charges | 4.1 charges | Difference | Why |
| Same | 800 | 29497.1 | 29497.1 | 0 |   |
| On hold, no charge | 27 | 0 | 0 | 0 | On hold in both versions |
| Scholarship, no \$0.00 line | 14 | 0 | 0 | 0 | Intended: no \$0.00 line any more |
| One cent more tax | 135 | 4532.53 | 4533.88 | 1.35 | Intended: half cents round up. The extra cent also falls on 10 of the wrong-day contracts and 1 of those charged for months on hold, 146 in all |
| Charged on the wrong day | 70 | 2555.52 | 2555.62 | 0.1 | Fault F03: 1 to 3 days early, and on the 28th from then on |
| Charged for months on hold | 13 | 425.95 | 1540.95 | 1115 | Fault F04: 34 extra charges on March 1 and 2 |
| Never charged | 7 | 215.44 | 0 | -215.44 | Fault F02: 7 contracts reserved for March |
| Total | 1066 | 37226.5 | 38127.5 | 901.01 |   |
| March by tax area |   |   |   |   |   |
| Tax area | Contracts | 4.0 charges | 4.1 charges | Difference |   |
| SPOK | 642 | 22427.8 | 23001.9 | 574.06 |   |
| VALY | 292 | 10271 | 10395.5 | 124.45 |   |
| CNTY | 132 | 4527.66 | 4730.16 | 202.5 |   |
| Total | 1066 | 37226.5 | 38127.5 | 901.01 |   |
| The sheets |   |   |   |   |   |
| Tests | Every test, where the rule comes from, and the result. |   |   |   |   |
| Findings | What is wrong, who it touches, and where to look. |   |   |   |   |
| How to repeat | Commands to paste for each finding, and what they print. |   |   |   |   |
| March comparison | Joyce: every contract, old and new side by side, with a reason for each difference. |   |   |   |   |
| March extra charges | The 34 charges for months on hold, one per row. |   |   |   |   |
| Buyout prices | Every contract on rent whose buyout price changes. |   |   |   |   |
| What the figures assume |   |   |   |   |   |
| •  February 18 to 28 is simulated with the real 4.0 job from the February 17 copy. New contracts, returns, holds and voids after February 17 are not in it. |   |   |   |   |   |
| •  March is each version's own job, run at 5:00 and 5:30 every morning as on the server. Monthly charges only, no late fees. |   |   |   |   |   |
| •  The 824 closed contracts are left out. Neither version charges them. |   |   |   |   |   |
| •  Family names in the copy are made up. Use the contract number. |   |   |   |   |   |
| •  Tests ran on Python 3.12 and SQLite 3.45, the versions on the server. The counter screens and the card processor were not on the share and are not tested. |   |   |   |   |   |

**Sheet: Tests**

| Tests run |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| T01 to T47 are the tests in test\_rental\_app.py, run on the February 16 build with a February 28 switch (--switch 2026-02-28). They add a few made-up contracts for the awkward cases. H01 to H13 were done by hand. |   |   |   |   |   |   |
| Test | Area | What was checked | Where the rule comes from | What happened | Result | Finding |
| T01 | Upgrade | The expected figures in this file agree with what 4.0 really does | Agreement 2, 4, and 4.0 | As it should be. | Pass |   |
| T02 | Upgrade | Upgrade finishes: version 41, file sound, no broken links between tables | Upgrade script header: all or nothing | As it should be. | Pass |   |
| T03 | Upgrade | Running the upgrade a second time is refused and changes nothing | Upgrade script header: all or nothing | As it should be. | Pass |   |
| T04 | Upgrade | If the upgrade stops half way the 4.0 database is left exactly as it was | Upgrade script header: all or nothing | As it should be. | Pass |   |
| T05 | Upgrade | No rows lost: contracts, history, charges, payments, rent credits, cards, families, students | Release notes, table changes | contract\_events and credit\_adjustments are empty. | Fail | F01 |
| T06 | Upgrade | Every past charge, payment, rent and credit is the same to the cent | Release notes 2; January close | All charges, payments and rents match. All rent credits are missing. | Fail | F01 |
| T07 | Upgrade | Closed months come out the same by tax area, January 2026 as Joyce filed it | Release notes 2; January close | As it should be. | Pass |   |
| T08 | Upgrade | Open balances are the same | Release notes, table changes | As it should be. | Pass |   |
| T09 | Upgrade | Retail prices carry over, including ones keyed with a \$ or a comma | Release notes 7; Agreement 8 | 19 prices wrong (16 real instruments, 3 made up): \$0.00 to \$3.00. | Fail | F07 |
| T10 | Billing | Ordinary contracts: next month on the usual day, right amount, once | Agreement 4; release notes 4 | As it should be. | Pass |   |
| T11 | Billing | Billing days 29, 30 and 31: last day of a short month, usual day again afterwards (13 months) | Agreement 4; release notes 4 | 73 of 73 wrong (70 real, 3 made up): the 28th in every month. | Fail | F03 |
| T12 | Billing | Contracts written ahead and not billed yet get their first charge on their start date | Agreement 2 | 9 of 9 never charged (7 real, 2 made up). | Fail | F02 |
| T13 | Billing | Back from hold before the switch: not charged for the months on hold | Agreement 5 | 14 of 14 charged for months on hold (13 real, 1 made up). | Fail | F04 |
| T14 | Billing | Back from hold after the switch: first charge on the next usual day, nothing for the months on hold | Agreement 5 | Three extra charges on March 6 and 7, before the usual day. | Fail | F04 |
| T15 | Billing | A month that passes while on hold under 4.1 is not charged afterwards | Agreement 5 | April, the month on hold, charged on April 21. | Fail | F04 |
| T16 | Billing | A billing day agreed with the family since their last charge is kept | Agreement 4; release notes 4 | Charged on the old day, March 10, not the agreed March 20. | Fail | F03 |
| T17 | Billing | Scholarship loans: no charge | Release notes 6 | As it should be. | Pass |   |
| T18 | Billing | Tax: an exact half cent goes up, everything else to the nearest cent | Release notes 3 | As it should be. | Pass |   |
| T19 | Billing | Running the job twice in a morning charges no monthly payment twice | Release notes 5; Agreement 4 | On March 1 the second run wrote 14 more charges. | Fail | F04 |
| T20 | Billing | A missed morning is picked up once, also across a month end and right after the switch or a hold; then back on the usual day | Release notes 4 | As it should be. | Pass |   |
| T21 | Billing | Contracts signed in 4.1 on the 29th, 30th or 31st: every month once, on the right day (14 months) | Agreement 4; release notes 4 | Signed March 31: next charge May 1, April skipped. Signed on the 29th or 30th: moves to March 1 or 2 after February. | Fail | F03 |
| T22 | Billing | The whole of next month: every contract, every charge, nothing extra and nothing missing | Agreement 4; release notes 4 | 97 contracts wrong (90 real, 7 made up). See March comparison. | Fail | F02 F03 F04 |
| T23 | Billing | The nightly job runs from the command line as in cron | Server notes, cron | As it should be. | Pass |   |
| T24 | Late fees and payments | One late fee of \$7.50, on the tenth day, however often the job runs | Agreement 6 | Two fees, \$15.00. | Fail | F05 |
| T25 | Late fees and payments | Two instruments, both unpaid: still one late fee for the contract | Agreement 6 | Two fees, \$15.00, from a single run. | Fail | F05 |
| T26 | Late fees and payments | Two instruments, one paid and one not: one late fee | Agreement 6 | As it should be. | Pass |   |
| T27 | Late fees and payments | Two people share a payment: paid once the pieces add up, and no late fee | Agreement 6 | Still open after both halves. | Fail | F06 |
| T28 | Late fees and payments | First half paid before the switch, second half after: paid | Agreement 6 | Still open after both halves. | Fail | F06 |
| T29 | Late fees and payments | Half a payment does get the late fee, a full payment does not | Agreement 6 | As it should be. | Pass |   |
| T30 | Second Horn | 20% off the rent of the second and third instrument, maintenance and tax in full, one charge each | Agreement 3; release notes 1 | As it should be. | Pass |   |
| T31 | Second Horn | An instrument added to a running contract joins in at the next billing date, 20% off | Release notes 1 | As it should be. | Pass |   |
| T32 | Second Horn | First instrument back: the other goes on at its rent. Last one back: contract closed, no more charges | Release notes 1 | As it should be. | Pass |   |
| T33 | Second Horn | Families who already have the sibling rate keep it and are not discounted twice | Release notes 1 | As it should be. | Pass |   |
| T34 | Cards and counter | Contract voided before the switch: its stored card is never charged for another family | Agreement 7 | The new contract got the voided contract's number and its card. | Fail | F10 |
| T35 | Cards and counter | Contract voided in 4.1: its stored card is never charged for the next family | Agreement 7 | Same, with a contract voided in 4.1. | Fail | F10 |
| T36 | Cards and counter | Card batch: every open charge of the day on a contract's own active card, once, full amount | Agreement 7 | As it should be. | Pass |   |
| T37 | Cards and counter | An instrument that is out cannot be put on a second contract; once it is back it can | As in 4.0; no change announced | Accepted twice. | Fail | F11 |
| T38 | Cards and counter | Voiding a contract takes it out altogether and puts the instruments back in stock | As in 4.0; no change announced | As it should be. | Pass |   |
| T39 | Cards and counter | A contract can still be voided after a payment has been taken, as in 4.0 | As in 4.0; no change announced | Stops: FOREIGN KEY constraint failed. | Fail | F12 |
| T40 | Cards and counter | Closing a contract is still written to its history, as in 4.0 | As in 4.0; no change announced | No CLOSED row written. | Fail | F12 |
| T41 | Buyout | Buyout price, contracts with no rent credit note | Release notes 7; Agreement 8 | As it should be. | Pass |   |
| T42 | Buyout | Buyout price, contracts with one rent credit note | Release notes 7; Agreement 8 | 170 of 196 too high (credit note lost). | Fail | F01 |
| T43 | Buyout | Buyout price, contracts with two or more rent credit notes | Release notes 7; Agreement 8 | 40 of 47 wrong. After F01 is fixed, F08 keeps this one red. | Fail | F01 F08 |
| T44 | Buyout | Buyout price, retail price keyed with a \$ or a comma | Release notes 7; Agreement 8 | 14 of 14 at \$0.00 or \$0.25 (11 real, 3 made up). | Fail | F07 |
| T45 | Buyout | Two instruments: each is credited with its own rent and its own credit notes only, never the other's | Agreement 8 | Both show the rent of both. After F09 is fixed, F08 keeps this one red. | Fail | F08 F09 |
| T46 | Buyout | Buyout credit stops at 75% of retail | Agreement 8 | As it should be. | Pass |   |
| T47 | Upgrade | A contract paid and then voided in 4.0 before the switch: the upgrade finishes and leaves no payment without a charge | Upgrade script header; server notes, voids | The upgrade stops: FOREIGN KEY constraint failed. | Fail | F15 |
| H01 | Sven's test notes | The same upgrade and counts, done the way the notes describe | Sven's test notes | Same figures. credit\_adjustments goes 409 to 406 because 3 notes (\$50 each) belong to contracts voided long ago. That loss is harmless. | Pass |   |
| H02 | Upgrade | Upgrade by both routes: sqlite3 command line and dbconn.py upgrade | Server notes, plan step 2 | The command line keeps history and credits, dbconn wipes them. The server will use dbconn. | Fail | F01 |
| H03 | Upgrade | Upgrade while the counter app still has the database open | Server notes, plan step 2 | Finishes, all rows there apart from F01. | Pass |   |
| H04 | Upgrade | A contract paid and then voided in 4.0 before the switch | Upgrade script header | The upgrade stops with "FOREIGN KEY constraint failed" and changes nothing. The evening would end there. None in this copy. | Fail | F15 |
| H05 | January replay | January run again from December 31 on 4.0, with the payments as received | January close | Matches the close to the cent in all three areas: 1,040 charges, 59 late fees. | Pass |   |
| H06 | January replay | The same January on 4.1, as if switched on December 31 | January close; Agreement 4, 6 | Rent and maintenance the same, tax up \$1.43 (intended). 154 late fees, not 59: \$712.50 too much. This assumes every family pays the extra cent where there is one. With the payments exactly as recorded there are over 330. 9 contracts on the wrong day. | Fail | F03 F05 F06 |
| H07 | March | Both versions through March, every contract | Agreement 2, 4, 5 | 90 contracts wrong, 149 differ as intended, 827 the same. | Fail | F02 F03 F04 |
| H08 | Switch plan | Step 1: copy with cp while the counter app is running | Server notes | 8 payments taken just before are not in the copy. | Fail | F13 |
| H09 | Switch plan | Going back: copy before\_41.db over the file and restart | Server notes | The database fails its integrity check. | Fail | F14 |
| H10 | Second Horn on 4.0 | Clarinet and cello as two contracts, second rent less 20%, March 2 | Agreement 3; flyer | \$32.73 and \$40.80 in Spokane, the same as on 4.1. Where the tax lands on a half cent, 4.0 is one cent lower: a second clarinet or trumpet with maintenance in Spokane is \$27.27, on 4.1 \$27.28. Both contracts go on the card once. Buyouts are separate and right. If both are late there are two late … | Pass |   |

… (3 more rows in the original file)

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| F01 to F12 and F15 are in the build, F13 and F14 in the switch plan in server\_notes.txt. Nothing has been changed or fixed. The commands to see each one are on the next sheet. |   |   |   |   |   |   |   |
| No. | Priority | Finding | What happens | Who and how much | What it should be | Where to look | Tests |
| F01 | Must fix | The upgrade wipes every rent credit note and the whole contract history | After dbconn.py upgrade, contract\_events and credit\_adjustments are empty. It reports success, and the counts it prints do not include these two tables. | 1,108 history rows and 409 credit notes (\$75,428.50 on 406 of them) go to 0. 209 contracts on rent are then quoted too high a buyout, \$42,174.50 in all. | Release notes: contract\_events "No change"; buyout the same as 4.0. Agreement 8: credits noted on the contract count. | 041\_upgrade.sql lines 6-7 and 49; dbconn.py line 17. The foreign\_keys setting is ignored inside a transaction, so dropping contracts cascades. The sqlite3 command line starts with foreign keys off, dbconn turns them on: that is why your own run looked clean. | T05 T06 T42 T43 |
| F02 | Must fix | Contracts written ahead are never charged | A contract that has not had its first charge by the switch gets an empty next\_bill\_on, and the job never finds it again. No message. | The 7 contracts reserved for March: R26-0061, 0065, 0071, 0073, 0077, 0078, 0081. \$215.44 a month, every month. Anything else not yet billed on the evening of the 28th joins them. | Agreement 2: first payment on the start date. | 041\_upgrade.sql line 47: the date is worked out from last\_billed\_on, which is empty for these. | T12 T22 |
| F03 | Must fix | Families with billing day 29, 30 or 31 are charged early, for good; agreed days are lost | After the February run these contracts all carry the 28th, and stay there. A contract signed in 4.1 on March 31 is next charged May 1 (April is skipped). A billing day agreed since the last charge is ignored, and 4.1 has nowhere to keep one. | 70 contracts in March, 1 to 3 days early; 48 have a card on file. In the January replay 9 contracts with a newly agreed day were charged on the old one. | Agreement 4: last day of a short month, usual day again the month after; never before the billing date. | 041\_upgrade.sql line 47 (last\_billed\_on + 1 month, bill\_day dropped); rental\_app\_v41.py line 55 (next\_bill\_on + 1 month). | T11 T16 T21 T22 |
| F04 | Must fix | Families back from hold are charged for the months on hold | The job sees old dates as overdue and charges one past month per run until it has caught up. The 5:30 run counts as another run. | 13 contracts that came back in February: 34 extra charges, \$1,114.99, on March 1 and 2. 8 of them have a card on file, so \$616.50 would be taken at once. The 27 contracts on hold today would get the same when they come back. | Agreement 5: nothing for a month on hold, and we do not go back and charge for it. | 041\_upgrade.sql line 47; rental\_app\_v41.py line 38 (next\_bill\_on&lt;=today) and set\_status, line 125, which leaves next\_bill\_on alone. | T13 T14 T15 T19 T22 |
| F05 | Must fix | Every late fee is charged twice | The 5:30 run adds the late fees again. With two unpaid instruments on a contract a single run already writes two, so four in a morning. | Replaying January: all 59 real late fees doubled, \$442.50 extra. | Agreement 6: one fee of \$7.50 for the contract. Release notes 5: the job can run as often as we like. | 041\_upgrade.sql line 100: ux\_charges\_once does not stop late fees, because their line\_id is empty and SQLite treats empty values as all different. rental\_app\_v41.py lines 58-63. | T24 T25 |
| F06 | Must fix | A payment shared by two people never counts as paid | Each piece is compared with the full amount on its own. The charge stays open, gets the late fee, and the rent never counts toward buying the instrument. | 23 contracts pay this way every month. In the January replay 18 of them, who owed no late fee, got one (twice, because of F05): \$270. | Agreement 6: the payment counts once the pieces add up. | 041\_upgrade.sql line 144: compares NEW.amount\_cents only. 4.0 adds up all payments on the charge. | T27 T28 |
| F07 | Must fix | Instruments whose price was keyed with a \$ or a comma can be bought for a quarter, or nothing | "\$845" becomes \$0.00 and "1,425.00" becomes \$1.00. The buyout is then \$0.00 or \$0.25. | 16 instruments, 11 of them on rent now: \$9,426.40 of buyout shown as \$2.00. Example R24-0450: \$1,223.00 becomes \$0.25. | Release notes 7: buyout the same as 4.0. | 041\_upgrade.sql line 24: CAST(... AS REAL) stops at the \$ or the comma. 4.0 strips them first (money(), line 16). | T09 T44 |
| F08 | Must fix | Two or more credit notes on a contract: the rent is credited two or three times | Hidden behind F01 today, because the notes are gone. It appears as soon as F01 is fixed. | 28 of the 46 contracts with several notes, \$6,693.75 too low in all. Worst, R24-0614: \$1,948.00 becomes \$1,052.00. | Agreement 8; release notes 7. | 041\_upgrade.sql lines 165 and 173: joining the notes repeats the contract's rent once per note before it is summed. | T43 T45 |
| F09 | Must fix | Second Horn: each instrument is credited with the rent of both | The buyout view adds up the rent of the whole contract for every instrument on it. | Every Second Horn contract. After one month on a clarinet and a cello, both show \$55.40 credit; it should be \$25.00 and \$30.40. | Agreement 8: credit earned on one instrument cannot be used on another. Release notes 1. | 041\_upgrade.sql lines 171-172: grouped by contract\_id, not by line. | T45 |
| F10 | Must fix | A new family can be charged on a stranger's card | 4.1 reuses the number of a voided contract, and the voided contract's stored card is still filed under it, still active. | It happened in your own TEST-1: it is contract 1930, and 1930 still has the card from a practice contract voided on Feb 16 or 17. Both charges (\$32.70 and \$40.77) go in the batch on that card. It can recur whenever the newest contract is voided. | Agreement 7: a stored card is used only for the contract it was given for. | 041\_upgrade.sql line 33: AUTOINCREMENT is gone from contract\_id. void\_contract leaves the autopay\_cards row (4.0 does too, but never reuses a number). | T34 T35 |
| F11 | Should fix | The same instrument can be put on two running contracts | 4.0 refuses it. 4.1 accepts it without a word. The release notes do not mention the change. | Nobody today. A risk in a busy Second Horn week. | Release notes list what changed; this is not in them. | 041\_upgrade.sql: ux\_contracts\_instrument\_out goes with the old contracts table and nothing replaces it. | T37 |
| F12 | Should fix | Voiding a contract after a payment fails; returns are no longer written to the history | void\_contract stops with "FOREIGN KEY constraint failed" if any payment was taken. return\_instrument closes the contract but adds no CLOSED row to contract\_events. | Occasional. Every one of the 824 closed contracts has a CLOSED row today. | 4.0 does both. Release notes: contract\_events "No change". | rental\_app\_v41.py line 138 (payments now points at charges) and lines 114-122. | T39 T40 |
| F13 | Must fix | Switch plan, step 1: the safety copy can miss recent work | With the counter app still running, recent entries are in rentals.db-wal, not in rentals.db. cp takes only rentals.db. | In my trial the last 8 payments were missing from before\_41.db. | The copy should hold everything up to closing time. | server\_notes.txt, upgrade plan step 1. The 2 a.m. job uses .backup, which does not have this problem. | Not in the test file |
| F14 | Must fix | Switch plan, going back: it damages the database, and it drops everything since the switch | Copying before\_41.db over the file while the app is running left a database that says version 41 and fails its integrity check. Even done cleanly, all work since the switch is gone. | Going back on March 8 loses all 263 monthly charges 4.1 writes from March 1 to 8 (\$9,213.96, of which \$1,114.99 is the 34 charges for months on hold), and every payment and new contract since the 28th. Contracts with a billing day from the 1st to the 8th would not be charged again on 4.0 until … | "We can do that any time in the first week" does not hold. | server\_notes.txt, last paragraph of the upgrade plan. The old rentals.db-wal is replayed onto the restored file. | Not in the test file |
| F15 | Must fix | A contract paid and then voided before the switch stops the upgrade | In 4.0, voiding deletes the charge and leaves its payment behind. 4.1 insists that every payment has a charge, so the upgrade ends with "FOREIGN KEY constraint failed". Nothing is changed, but the evening is over. If F01 is fixed by turning foreign keys off, the upgrade goes through instead and … | None in this copy: 43 contracts have been voided so far and none left a payment without a charge. A few are voided most months, so one paid on the day of the switch can be enough. To look beforehand, run the SELECT payment\_id line under F15 on the next sheet. If the voided charge was the newest … | Script header: all or nothing, and it should get through an ordinary day's work. No payment without a charge afterwards. Whether a stray payment is dropped or kept on a list is for you and Joyce to say. | 041\_upgrade.sql line 105 (payments now points at charges) and lines 111-112 (copies every payment). rental\_app\_v40.py line 112: void\_contract deletes charges, not payments. | T47 |
| Also worth knowing, not faults in 4.1 |   |   |   |   |   |   |   |
| •  One cent more tax on 146 contracts (135 listed under that heading on the Summary sheet, 10 under the wrong day, 1 under months on hold), 53 of them with no card on file. If one of those families pays the old amount, the charge stays open by a cent and a \$7.50 late fee follows. Delia and Joyce … |   |   |   |   |   |   |   |
| •  20 stored cards belong to contracts that were voided and are still marked active. Harmless in 4.0, because it never reuses a number. In 4.1 they are what makes F10 possible. |   |   |   |   |   |   |   |
| •  quote\_buyout stops with an error for an instrument that has been returned. 4.0 gave a price. No test for it, as nobody should need one. |   |   |   |   |   |   |   |
| •  The job in 4.0 does not charge a contract signed after the morning run until the next month, yet every contract in the copy has a first charge on its start date. So the counter app does something that is not on the share. I could not test that part for 4.1. |   |   |   |   |   |   |   |
| •  A late fee is missed for good if the job does not run on the tenth day. Same in both versions. |   |   |   |   |   |   |   |

**Sheet: How to repeat**

| How to make it happen again |   |   |   |
|---|---|---|---|
| Copy the share files to an empty folder, open a terminal there, run the set-up once, then paste any block. Double-click a cell and copy the text inside it (copying the whole cell adds extra quotes). Each block was run exactly as written, twice. F10 is the TEST-1 contract from the test notes. |   |   |   |
| No. | Finding | Paste this | What it prints |
| Set-up | Set-up (once). Empty folder with a copy of the share files. | cp rentals\_copy\_2026-02-17.db eve.db<br>for d in \$(seq 18 28); do python3 rental\_app\_v40.py bill --db eve.db --date 2026-02-\$d; done<br>cp eve.db new.db; python3 dbconn.py upgrade --db new.db --script 041\_upgrade.sql<br>cp new.db mar41.db; cp eve.db mar40.db<br>for d in \$(seq -w 1 31); do for pass … | (daily lines from the 4.0 job)<br>version now 41<br>contracts           1890<br>contract\_lines      1890<br>charges            23120<br>payments           22634<br>2026-03-01  v4.1  monthly charges 34  late fees 31  card batch 45<br>2026-03-01  v4.1  monthly charges 13  late fees 31  card batch … |
| F01 | History and rent credits wiped | for f in eve.db new.db; do sqlite3 \$f "SELECT '\$f', (SELECT COUNT(\*) FROM contract\_events), (SELECT COUNT(\*) FROM credit\_adjustments)"; done<br>cp eve.db cli.db; sqlite3 cli.db &lt; 041\_upgrade.sql<br>sqlite3 cli.db "SELECT 'cli.db, the way the test notes did it', (SELECT COUNT(\*) FROM … | eve.db\|1108\|409<br>new.db\|0\|0<br>cli.db, the way the test notes did it\|1108\|406 |
| F02 | Reserved contracts never billed | sqlite3 mar41.db "SELECT contract\_no, start\_date, next\_bill\_on, (SELECT COUNT(\*) FROM charges h WHERE h.contract\_id=c.contract\_id) FROM contracts c WHERE status='ACTIVE' AND last\_billed\_on IS NULL" | R26-0061\|2026-03-02\|\|0<br>R26-0065\|2026-03-02\|\|0<br>R26-0071\|2026-03-02\|\|0<br>R26-0073\|2026-03-04\|\|0<br>R26-0077\|2026-03-09\|\|0<br>R26-0078\|2026-03-09\|\|0<br>R26-0081\|2026-03-16\|\|0 |
| F03 | Billing days 29, 30, 31 and moved days | for f in mar40.db mar41.db; do sqlite3 \$f "SELECT '\$f', contract\_no, charge\_date FROM charges JOIN contracts USING (contract\_id) WHERE contract\_no='R25-0291' AND kind='RENT' ORDER BY charge\_id DESC LIMIT 2"; done<br>sqlite3 :memory: "SELECT date('2026-03-31','+1 month'), date('2027-01-31','+1 … | mar40.db\|R25-0291\|2026-03-31<br>mar40.db\|R25-0291\|2026-02-28<br>mar41.db\|R25-0291\|2026-03-28<br>mar41.db\|R25-0291\|2026-02-28<br>2026-05-01\|2027-03-03 |
| F04 | Months on hold charged | sqlite3 mar41.db "SELECT contract\_no, event, event\_date FROM contract\_events JOIN contracts USING (contract\_id) WHERE contract\_no='R23-0138'"<br>sqlite3 eve.db "SELECT event, event\_date FROM contract\_events JOIN contracts USING (contract\_id) WHERE contract\_no='R23-0138'"<br>sqlite3 mar41.db "SELECT … | HOLD\|2025-11-19<br>RESUME\|2026-02-14<br>2025-12\|2026-03-01\|2998<br>2026-01\|2026-03-01\|2998<br>2026-02\|2026-03-02\|2998<br>2026-03\|2026-03-05\|2998 |
| F05 | Late fee twice | sqlite3 mar41.db "SELECT contract\_no, period, charge\_date, total\_cents FROM charges JOIN contracts USING (contract\_id) WHERE contract\_no='R23-0417' AND kind='LATE' AND charge\_date&gt;='2026-03-11'" | R23-0417\|2026-03\|2026-03-12\|750<br>R23-0417\|2026-03\|2026-03-12\|750 |
| F06 | Split payment never paid | cp new.db t.db; python3 -c "<br>from dbconn import connect; import rental\_app\_v41 as a<br>con=connect('t.db'); a.run\_billing(con,'2026-03-01')<br>h=con.execute(\\"SELECT \* FROM charges WHERE kind='RENT' AND charge\_date='2026-03-01' AND period='2026-03' LIMIT … | OPEN |
| F07 | Prices with \$ or comma | sqlite3 new.db "SELECT tag, retail\_price, retail\_cents FROM instruments WHERE typeof(retail\_price)='text'"<br>sqlite3 new.db "SELECT contract\_no, buyout\_cents FROM v\_buyout WHERE contract\_no IN ('R24-0450','R25-0274')"<br>python3 -c "<br>from dbconn import connect; import rental\_app\_v40 as … | CL-0002\|\$845\|0<br>FL-0038\|1,150.00\|100<br>TB-0115\|1,095.00\|100<br>FL-0117\|1,150\|100<br>AS-0197\|2,495.00\|200<br>FL-0355\|1,150.00\|100<br>HN-0420\|3,650.00\|300<br>CE-0535\|1,350.00\|100<br>VN-0640\|\$595\|0<br>TP-0671\|1,425.00\|100<br>AS-0724\|1,895.00\|100<br>CL-0762\|\$845\|0<br>FL-0801\|1,150\|100<br>TP-0847\|1,42 … |
| F08 | Two or more credit notes | sqlite3 cli.db "SELECT contract\_no, retail\_cents, credit\_cents, buyout\_cents FROM v\_buyout WHERE contract\_no='R24-0614'"<br>sqlite3 cli.db "SELECT amount\_cents, reason FROM credit\_adjustments JOIN contracts USING (contract\_id) WHERE contract\_no='R24-0614'"<br>python3 -c "<br>from dbconn import … | R24-0614\|299500\|194300\|105200<br>12600\|Exchange, credit carried from R23-0012<br>2500\|Referral credit<br>4.0 1948.0 |
| F09 | Second instrument credited with the first one's rent | cp new.db t.db; python3 -c "<br>from dbconn import connect; import rental\_app\_v41 as … | line 1 rent paid 2500 credit shown 5540<br>line 2 rent paid 3040 credit shown 5540 |
| F10 | Voided family's card charged | cp rentals\_copy\_2026-02-17.db t.db; python3 dbconn.py upgrade --db t.db --script 041\_upgrade.sql; python3 -c "<br>from dbconn import connect; import rental\_app\_v41 as … | version now 41<br>contracts           1890<br>contract\_lines      1890<br>charges            22554<br>payments           22634<br>TEST-1 is contract 1930<br>card batch: 3270 cents on the card of Victor Stanfield<br>card batch: 4077 cents on the card of Victor Stanfield |
| F11 | Same instrument out twice | cp new.db t.db; python3 -c "<br>from dbconn import connect; import rental\_app\_v41 as a<br>con=connect('t.db')<br>for no in ('TEST-A','TEST-B'): print(no, 'accepted, contract', a.new\_contract(con,no,4,'2026-03-02',\[dict(student\_id=4,instrument\_id=62,plan\_code='CL',maint=True)\]))" | TEST-A accepted, contract 1930<br>TEST-B accepted, contract 1931 |
| F12 | Void after a payment, and closing not in history | cp new.db t.db; python3 -c "<br>from dbconn import connect; import rental\_app\_v41 as a, sqlite3<br>con=connect('t.db')<br>c=a.new\_contract(con,'TEST-A',4,'2026-03-02',\[dict(student\_id=4,instrument\_id=62,plan\_code='CL',maint=True)\])<br>a.run\_billing(con,'2026-03-02')<br>h=con.execute('SELECT … | void: FOREIGN KEY constraint failed<br>CLOSED 0 history rows |
| F13 | The before\_41.db copy misses recent work | d=\$(mktemp -d); cp eve.db \$d/live.db; python3 -c "<br>import subprocess, sqlite3, sys<br>d=sys.argv\[1\]<br>from dbconn import connect; import rental\_app\_v40 as a<br>counter=connect(d+'/live.db')                       # the counter app, connection left open<br>for h in counter.execute(\\"SELECT … | live 22642 copy 22634 |
| F14 | Going back damages the database | d=\$(mktemp -d); cp eve.db \$d/live.db; cp \$d/live.db \$d/before\_41.db; python3 dbconn.py upgrade --db \$d/live.db --script 041\_upgrade.sql &gt; /dev/null; python3 -c "<br>import subprocess, sys<br>d=sys.argv\[1\]<br>from dbconn import connect; import rental\_app\_v41 as a<br>counter=connect(d+'/live.db'); … | 41<br>\*\*\* in database main \*\*\*<br>Tree 16 page 16 cell 0: 2nd reference to page 929<br>... and more |
| F15 | Paid, then voided, before the switch | cp eve.db t.db; python3 -c "<br>from dbconn import connect; import rental\_app\_v40 as a<br>con=connect('t.db')<br>c=a.new\_contract(con,'TEST-V',4,4,62,'CL','2026-02-28')<br>a.run\_billing(con,'2026-02-28')<br>h=con.execute('SELECT charge\_id,total FROM charges WHERE contract\_id=?',(c,)).fetchone(); … | 22635\|23121\|32.7\|no such charge<br>UPGRADE FAILED, nothing changed: FOREIGN KEY constraint failed<br>still version\|40<br>version\|41<br>payments\|22635\|charges\|0 |

**Sheet: March comparison**

| March 2026, every contract: 4.0 and 4.1 side by side |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly charges only. 4.1 as if switched on the evening of February 28. Filter "Result" to see one kind of difference. Red = fault, yellow = intended change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | OLD VERSION, 4.0 |   |   |   |   | NEW VERSION, 4.1 |   |   |   |   |   |
| Contract | Family (made up) | Tax area | Status | Billing day | Day | Rent | Maint. | Tax | Total | Day, March charge | Rent | Maint. | Tax | Total | Extra charges |
| R23-0001 | Espinoza | SPOK | Active | 15 | 2026-03-15 | 27.5 | 0 | 2.5 | 30 | 2026-03-15 | 27.5 | 0 | 2.5 | 30 | 0 |
| R23-0006 | Benning | SPOK | Active | 18 | 2026-03-18 | 22 | 4.5 | 2.41 | 28.91 | 2026-03-18 | 22 | 4.5 | 2.41 | 28.91 | 0 |
| R23-0009 | Ellison | CNTY | Active | 18 | 2026-03-18 | 19.5 | 4.5 | 1.99 | 25.99 | 2026-03-18 | 19.5 | 4.5 | 1.99 | 25.99 | 0 |
| R23-0014 | Ridgeway | VALY | Active | 19 | 2026-03-19 | 15.6 | 0 | 1.4 | 17 | 2026-03-19 | 15.6 | 0 | 1.4 | 17 | 0 |
| R23-0015 | Talbot | CNTY | Active | 19 | 2026-03-19 | 24 | 0 | 1.99 | 25.99 | 2026-03-19 | 24 | 0 | 1.99 | 25.99 | 0 |
| R23-0022 | Eckhart | CNTY | Active | 20 | 2026-03-20 | 62.5 | 9 | 5.93 | 77.43 | 2026-03-20 | 62.5 | 9 | 5.93 | 77.43 | 0 |
| R23-0023 | Nguyen | SPOK | Active | 21 | 2026-03-21 | 25 | 0 | 2.27 | 27.27 | 2026-03-21 | 25 | 0 | 2.28 | 27.28 | 0 |
| R23-0026 | Knutson | CNTY | Active | 21 | 2026-03-21 | 24 | 0 | 1.99 | 25.99 | 2026-03-21 | 24 | 0 | 1.99 | 25.99 | 0 |
| R23-0027 | Eckhart | SPOK | Active | 21 | 2026-03-21 | 19.5 | 0 | 1.77 | 21.27 | 2026-03-21 | 19.5 | 0 | 1.77 | 21.27 | 0 |
| R23-0028 | Tanner | SPOK | Active | 22 | 2026-03-22 | 42 | 8 | 4.55 | 54.55 | 2026-03-22 | 42 | 8 | 4.55 | 54.55 | 0 |
| R23-0032 | Kirkland | SPOK | Active | 23 | 2026-03-23 | 24 | 0 | 2.18 | 26.18 | 2026-03-23 | 24 | 0 | 2.18 | 26.18 | 0 |
| R23-0033 | Hollis | SPOK | Active | 23 | 2026-03-23 | 25 | 0 | 2.27 | 27.27 | 2026-03-23 | 25 | 0 | 2.28 | 27.28 | 0 |
| R23-0040 | Norquist | CNTY | Active | 25 | 2026-03-25 | 42 | 0 | 3.49 | 45.49 | 2026-03-25 | 42 | 0 | 3.49 | 45.49 | 0 |
| R23-0051 | Briggs | SPOK | Active | 26 | 2026-03-26 | 24 | 5 | 2.64 | 31.64 | 2026-03-26 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0059 | Eastman | CNTY | Active | 26 | 2026-03-26 | 62.5 | 9 | 5.93 | 77.43 | 2026-03-26 | 62.5 | 9 | 5.93 | 77.43 | 0 |
| R23-0063 | Crenshaw | SPOK | Active | 27 | 2026-03-27 | 25 | 5 | 2.73 | 32.73 | 2026-03-27 | 25 | 5 | 2.73 | 32.73 | 0 |
| R23-0065 | Nystrom | CNTY | Active | 27 | 2026-03-27 | 25 | 5 | 2.49 | 32.49 | 2026-03-27 | 25 | 5 | 2.49 | 32.49 | 0 |
| R23-0066 | Crandall | CNTY | Active | 27 | 2026-03-27 | 56 | 9 | 5.4 | 70.4 | 2026-03-27 | 56 | 9 | 5.4 | 70.4 | 0 |
| R23-0068 | Skaggs | CNTY | Active | 27 | 2026-03-27 | 19.5 | 4.5 | 1.99 | 25.99 | 2026-03-27 | 19.5 | 4.5 | 1.99 | 25.99 | 0 |
| R23-0069 | Ledford | CNTY | Active | 27 | 2026-03-27 | 25 | 5 | 2.49 | 32.49 | 2026-03-27 | 25 | 5 | 2.49 | 32.49 | 0 |
| R23-0071 | Jacobsen | SPOK | Active | 27 | 2026-03-27 | 25 | 5 | 2.73 | 32.73 | 2026-03-27 | 25 | 5 | 2.73 | 32.73 | 0 |
| R23-0073 | Knutson | VALY | Active | 27 | 2026-03-27 | 22 | 4.5 | 2.38 | 28.88 | 2026-03-27 | 22 | 4.5 | 2.39 | 28.89 | 0 |
| R23-0079 | Trask | SPOK | Active | 28 | 2026-03-28 | 27.5 | 5 | 2.96 | 35.46 | 2026-03-28 | 27.5 | 5 | 2.96 | 35.46 | 0 |
| R23-0080 | Navarro | SPOK | Active | 28 | 2026-03-28 | 25 | 5 | 2.73 | 32.73 | 2026-03-28 | 25 | 5 | 2.73 | 32.73 | 0 |
| R23-0081 | Cortez | SPOK | Active | 28 | 2026-03-28 | 24 | 5 | 2.64 | 31.64 | 2026-03-28 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0085 | Hawley | VALY | Active | 28 | 2026-03-28 | 19.5 | 0 | 1.75 | 21.25 | 2026-03-28 | 19.5 | 0 | 1.76 | 21.26 | 0 |
| R23-0091 | Torgerson | VALY | Active | 5 | 2026-03-05 | 24 | 5 | 2.61 | 31.61 | 2026-03-05 | 24 | 5 | 2.61 | 31.61 | 0 |
| R23-0095 | Woodard | SPOK | Active | 29 | 2026-03-29 | 27.5 | 0 | 2.5 | 30 | 2026-03-28 | 27.5 | 0 | 2.5 | 30 | 0 |
| R23-0097 | Bixby | SPOK | Active | 29 | 2026-03-29 | 19.5 | 0 | 1.77 | 21.27 | 2026-03-28 | 19.5 | 0 | 1.77 | 21.27 | 0 |
| R23-0101 | Dobson | VALY | Active | 20 | 2026-03-20 | 25 | 5 | 2.7 | 32.7 | 2026-03-20 | 25 | 5 | 2.7 | 32.7 | 0 |
| R23-0103 | Takahashi | VALY | Active | 30 | 2026-03-30 | 24 | 5 | 2.61 | 31.61 | 2026-03-28 | 24 | 5 | 2.61 | 31.61 | 0 |
| R23-0104 | Tran | CNTY | Active | 30 | 2026-03-30 | 27.5 | 5 | 2.7 | 35.2 | 2026-03-28 | 27.5 | 5 | 2.7 | 35.2 | 0 |
| R23-0109 | McCabe | SPOK | Active | 15 | 2026-03-15 | 25 | 0 | 2.27 | 27.27 | 2026-03-15 | 25 | 0 | 2.28 | 27.28 | 0 |
| R23-0111 | Colburn | SPOK | Active | 1 | 2026-03-01 | 24 | 5 | 2.64 | 31.64 | 2026-03-01 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0117 | Cahill | SPOK | Active | 3 | 2026-03-03 | 24 | 5 | 2.64 | 31.64 | 2026-03-03 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0124 | Rhodes | VALY | Active | 4 | 2026-03-04 | 22 | 4.5 | 2.38 | 28.88 | 2026-03-04 | 22 | 4.5 | 2.39 | 28.89 | 0 |
| R23-0130 | Cahill | SPOK | Active | 4 | 2026-03-04 | 62.5 | 0 | 5.69 | 68.19 | 2026-03-04 | 62.5 | 0 | 5.69 | 68.19 | 0 |
| R23-0134 | Mattson | VALY | Active | 5 | 2026-03-05 | 25 | 0 | 2.25 | 27.25 | 2026-03-05 | 25 | 0 | 2.25 | 27.25 | 0 |
| R23-0135 | Kimura | SPOK | Active | 5 | 2026-03-05 | 25 | 5 | 2.73 | 32.73 | 2026-03-05 | 25 | 5 | 2.73 | 32.73 | 0 |
| R23-0137 | Calloway | VALY | Active | 5 | 2026-03-05 | 42 | 8 | 4.5 | 54.5 | 2026-03-05 | 42 | 8 | 4.5 | 54.5 | 0 |
| R23-0138 | Yates | VALY | Active | 5 | 2026-03-05 | 27.5 | 0 | 2.48 | 29.98 | 2026-03-05 | 27.5 | 0 | 2.48 | 29.98 | 89.94 |
| R23-0141 | Gustafson | SPOK | Active | 5 | 2026-03-05 | 15.6 | 0 | 1.42 | 17.02 | 2026-03-05 | 15.6 | 0 | 1.42 | 17.02 | 0 |
| R23-0150 | Nesbitt | SPOK | Active | 6 | 2026-03-06 | 18 | 3.5 | 1.96 | 23.46 | 2026-03-06 | 18 | 3.5 | 1.96 | 23.46 | 0 |
| R23-0157 | Ingram | SPOK | Active | 6 | 2026-03-06 | 25 | 5 | 2.73 | 32.73 | 2026-03-06 | 25 | 5 | 2.73 | 32.73 | 0 |
| R23-0163 | Dobson | SPOK | Active | 7 | 2026-03-07 | 24 | 0 | 2.18 | 26.18 | 2026-03-07 | 24 | 0 | 2.18 | 26.18 | 0 |
| R23-0174 | Monroe | SPOK | On hold | 7 |   |   |   |   | 0 |   |   |   |   | 0 | 0 |
| R23-0177 | Tran | SPOK | Active | 7 | 2026-03-07 | 24 | 5 | 2.64 | 31.64 | 2026-03-07 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0179 | Bixby | SPOK | Active | 7 | 2026-03-07 | 27.5 | 5 | 2.96 | 35.46 | 2026-03-07 | 27.5 | 5 | 2.96 | 35.46 | 0 |
| R23-0186 | Weaver | VALY | Active | 8 | 2026-03-08 | 62.5 | 0 | 5.62 | 68.12 | 2026-03-08 | 62.5 | 0 | 5.63 | 68.13 | 0 |
| R23-0188 | Krueger | SPOK | Active | 8 | 2026-03-08 | 24 | 0 | 2.18 | 26.18 | 2026-03-08 | 24 | 0 | 2.18 | 26.18 | 0 |
| R23-0193 | Calloway | VALY | Active | 8 | 2026-03-08 | 18 | 3.5 | 1.93 | 23.43 | 2026-03-08 | 18 | 3.5 | 1.94 | 23.44 | 0 |
| R23-0195 | Buckner | SPOK | Active | 9 | 2026-03-09 | 18 | 3.5 | 1.96 | 23.46 | 2026-03-09 | 18 | 3.5 | 1.96 | 23.46 | 0 |
| R23-0196 | Kirkland | SPOK | Active | 9 | 2026-03-09 | 24 | 5 | 2.64 | 31.64 | 2026-03-09 | 24 | 5 | 2.64 | 31.64 | 0 |
| R23-0199 | Moreland | SPOK | Active | 9 | 2026-03-09 | 19.5 | 4.5 | 2.18 | 26.18 | 2026-03-09 | 19.5 | 4.5 | 2.18 | 26.18 | 0 |
| R23-0200 | Knutson | VALY | Active | 9 | 2026-03-09 | 42 | 8 | 4.5 | 54.5 | 2026-03-09 | 42 | 8 | 4.5 | 54.5 | 0 |
| R23-0202 | Bertelsen | VALY | Active | 9 | 2026-03-09 | 19.5 | 0 | 1.75 | 21.25 | 2026-03-09 | 19.5 | 0 | 1.76 | 21.26 | 0 |

… (1,011 more rows and more columns in the original file)

**Sheet: March extra charges**

| Charges 4.1 would make for months on hold |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 13 contracts that came back from hold in February. One row per charge, in addition to the normal March charge. |   |   |   |   |   |   |
| Contract | Came back | Usual day | For month | Charged on | Amount | Card on file |
| R23-0138 | 2026-02-14 | 5 | 2025-12-01 | 2026-03-01 | 29.98 | Yes |
| R23-0138 | 2026-02-14 | 5 | 2026-01-01 | 2026-03-01 | 29.98 | Yes |
| R23-0138 | 2026-02-14 | 5 | 2026-02-01 | 2026-03-02 | 29.98 | Yes |
| R24-0326 | 2026-02-17 | 7 | 2025-12-01 | 2026-03-01 | 21.27 | Yes |
| R24-0326 | 2026-02-17 | 7 | 2026-01-01 | 2026-03-01 | 21.27 | Yes |
| R24-0326 | 2026-02-17 | 7 | 2026-02-01 | 2026-03-02 | 21.27 | Yes |
| R24-0345 | 2026-02-13 | 8 | 2025-12-01 | 2026-03-01 | 68.19 | No |
| R24-0345 | 2026-02-13 | 8 | 2026-01-01 | 2026-03-01 | 68.19 | No |
| R24-0345 | 2026-02-13 | 8 | 2026-02-01 | 2026-03-02 | 68.19 | No |
| R24-0585 | 2026-02-13 | 6 | 2025-12-01 | 2026-03-01 | 25.99 | No |
| R24-0585 | 2026-02-13 | 6 | 2026-01-01 | 2026-03-01 | 25.99 | No |
| R24-0585 | 2026-02-13 | 6 | 2026-02-01 | 2026-03-02 | 25.99 | No |
| R25-0098 | 2026-02-10 | 6 | 2025-12-01 | 2026-03-01 | 31.64 | Yes |
| R25-0098 | 2026-02-10 | 6 | 2026-01-01 | 2026-03-01 | 31.64 | Yes |
| R25-0098 | 2026-02-10 | 6 | 2026-02-01 | 2026-03-02 | 31.64 | Yes |
| R25-0284 | 2026-02-12 | 3 | 2026-01-01 | 2026-03-01 | 26.18 | No |
| R25-0284 | 2026-02-12 | 3 | 2026-02-01 | 2026-03-01 | 26.18 | No |
| R25-0292 | 2026-02-10 | 5 | 2026-01-01 | 2026-03-01 | 26.18 | Yes |
| R25-0292 | 2026-02-10 | 5 | 2026-02-01 | 2026-03-01 | 26.18 | Yes |
| R25-0333 | 2026-02-15 | 7 | 2026-01-01 | 2026-03-01 | 23.28 | Yes |
| R25-0333 | 2026-02-15 | 7 | 2026-02-01 | 2026-03-01 | 23.28 | Yes |
| R25-0345 | 2026-02-10 | 7 | 2026-01-01 | 2026-03-01 | 32.7 | No |
| R25-0345 | 2026-02-10 | 7 | 2026-02-01 | 2026-03-01 | 32.7 | No |
| R25-0360 | 2026-02-15 | 8 | 2026-01-01 | 2026-03-01 | 54.55 | Yes |
| R25-0360 | 2026-02-15 | 8 | 2026-02-01 | 2026-03-01 | 54.55 | Yes |
| R25-0362 | 2026-02-14 | 8 | 2025-12-01 | 2026-03-01 | 32.73 | No |
| R25-0362 | 2026-02-14 | 8 | 2026-01-01 | 2026-03-01 | 32.73 | No |
| R25-0362 | 2026-02-14 | 8 | 2026-02-01 | 2026-03-02 | 32.73 | No |
| R25-0364 | 2026-02-14 | 8 | 2025-12-01 | 2026-03-01 | 27.28 | Yes |
| R25-0364 | 2026-02-14 | 8 | 2026-01-01 | 2026-03-01 | 27.28 | Yes |
| R25-0364 | 2026-02-14 | 8 | 2026-02-01 | 2026-03-02 | 27.28 | Yes |
| R25-0368 | 2026-02-10 | 8 | 2025-12-01 | 2026-03-01 | 25.99 | Yes |
| R25-0368 | 2026-02-10 | 8 | 2026-01-01 | 2026-03-01 | 25.99 | Yes |
| R25-0368 | 2026-02-10 | 8 | 2026-02-01 | 2026-03-02 | 25.99 | Yes |
| Total |   |   |   |   | 1114.99 |   |

**Sheet: Buyout prices**

| Buyout prices that change |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every contract on rent or on hold on February 17 whose price before tax differs from 4.0. "As the server would do it" is the real upgrade. "Once F01 is fixed" shows what is left when the credit notes survive. |   |   |   |   |   |   |   |   |   |
| Contract | Instrument | Retail price as keyed | Credit notes | 4.0 price | 4.1, as the server would do it | Difference | 4.1, once F01 is fixed | Difference | Finding |
| R23-0001 | TB-0001 | 1095 | 1 | 273.75 | 352.5 | 78.75 | 273.75 | 0 | F01 |
| R23-0022 | HN-0022 | 3195 | 1 | 1349 | 1445 | 96 | 1349 | 0 | F01 |
| R23-0040 | AS-0040 | 2495 | 1 | 1091 | 1235 | 144 | 1091 | 0 | F01 |
| R23-0059 | HN-0059 | 3650 | 1 | 1500 | 1775 | 275 | 1500 | 0 | F01 |
| R23-0066 | TS-0066 | 2495 | 1 | 623.75 | 871 | 247.25 | 623.75 | 0 | F01 |
| R23-0080 | CL-0080 | 1195 | 1 | 298.75 | 445 | 146.25 | 298.75 | 0 | F01 |
| R23-0117 | FL-0117 | 1,150 | 0 | 430 | 0.25 | -429.75 | 0.25 | -429.75 | F07 |
| R23-0130 | HN-0130 | 3650 | 1 | 1550 | 1775 | 225 | 1550 | 0 | F01 |
| R23-0135 | CL-0135 | 1195 | 2 | 298.75 | 445 | 146.25 | 298.75 | 0 | F01 |
| R23-0188 | FL-0188 | 1150 | 1 | 287.5 | 430 | 142.5 | 287.5 | 0 | F01 |
| R23-0234 | TP-0234 | 1425 | 1 | 450 | 675 | 225 | 450 | 0 | F01 |
| R23-0264 | FL-0264 | 1150 | 1 | 320 | 430 | 110 | 320 | 0 | F01 |
| R23-0269 | OB-0269 | 2395 | 1 | 598.75 | 655 | 56.25 | 598.75 | 0 | F01 |
| R23-0348 | TS-0348 | 2995 | 1 | 1293 | 1371 | 78 | 1293 | 0 | F01 |
| R23-0355 | FL-0355 | 1,150.00 | 0 | 454 | 0.25 | -453.75 | 0.25 | -453.75 | F07 |
| R23-0375 | FL-0375 | 1150 | 2 | 377 | 502 | 125 | 287.5 | -89.5 | F01, F08 |
| R23-0419 | CE-0418 | 1795 | 1 | 448.75 | 731 | 282.25 | 448.75 | 0 | F01 |
| R23-0459 | VN-0175 | 895 | 1 | 223.75 | 388 | 164.25 | 223.75 | 0 | F01 |
| R24-0033 | FL-0475 | 945 | 1 | 236.25 | 321 | 84.75 | 236.25 | 0 | F01 |
| R24-0057 | CE-0496 | 1795 | 1 | 515 | 845 | 330 | 515 | 0 | F01 |
| R24-0066 | AS-0407 | 1895 | 1 | 695 | 929 | 234 | 695 | 0 | F01 |
| R24-0129 | VA-0542 | 725 | 1 | 181.25 | 241 | 59.75 | 181.25 | 0 | F01 |
| R24-0151 | TB-0270 | 895 | 1 | 223.75 | 372.5 | 148.75 | 223.75 | 0 | F01 |
| R24-0158 | FL-0140 | 1150 | 1 | 442 | 694 | 252 | 442 | 0 | F01 |
| R24-0164 | HN-0410 | 3195 | 1 | 1545.5 | 2007.5 | 462 | 1545.5 | 0 | F01 |
| R24-0182 | FL-0560 | 1150 | 1 | 618 | 718 | 100 | 618 | 0 | F01 |
| R24-0216 | CL-0203 | 845 | 1 | 211.25 | 420 | 208.75 | 211.25 | 0 | F01 |
| R24-0226 | FL-0136 | 945 | 2 | 332 | 513 | 181 | 236.25 | -95.75 | F01, F08 |
| R24-0231 | TB-0573 | 895 | 2 | 223.75 | 400 | 176.25 | 223.75 | 0 | F01 |
| R24-0239 | FL-0576 | 1150 | 1 | 568 | 718 | 150 | 568 | 0 | F01 |
| R24-0265 | TB-0044 | 895 | 2 | 223.75 | 372.5 | 148.75 | 223.75 | 0 | F01 |
| R24-0267 | VN-0295 | 895 | 1 | 352 | 544 | 192 | 352 | 0 | F01 |
| R24-0283 | FL-0596 | 695 | 1 | 173.75 | 287 | 113.25 | 173.75 | 0 | F01 |
| R24-0294 | AS-0221 | 2495 | 1 | 1506 | 1781 | 275 | 1506 | 0 | F01 |
| R24-0309 | TP-0325 | 895 | 1 | 223.75 | 445 | 221.25 | 223.75 | 0 | F01 |
| R24-0311 | CL-0611 | 1195 | 1 | 470 | 745 | 275 | 470 | 0 | F01 |
| R24-0325 | AS-0621 | 2495 | 1 | 1583 | 1739 | 156 | 1583 | 0 | F01 |
| R24-0339 | VN-0629 | 595 | 1 | 185.5 | 244 | 58.5 | 185.5 | 0 | F01 |
| R24-0356 | AS-0184 | 1895 | 1 | 974 | 1139 | 165 | 974 | 0 | F01 |
| R24-0360 | AS-0342 | 1495 | 2 | 373.75 | 739 | 365.25 | 373.75 | 0 | F01 |
| R24-0362 | TS-0232 | 2495 | 1 | 1267 | 1487 | 220 | 1267 | 0 | F01 |
| R24-0383 | HN-0666 | 3195 | 3 | 1620 | 2070 | 450 | 798.75 | -821.25 | F01, F08 |
| R24-0387 | VN-0670 | 595 | 1 | 148.75 | 244 | 95.25 | 148.75 | 0 | F01 |
| R24-0397 | CL-0678 | 1195 | 1 | 615 | 835 | 220 | 615 | 0 | F01 |
| R24-0410 | CL-0689 | 845 | 1 | 336.5 | 395 | 58.5 | 336.5 | 0 | F01 |
| R24-0420 | VN-0697 | 595 | 1 | 148.75 | 244 | 95.25 | 148.75 | 0 | F01 |
| R24-0428 | AS-0705 | 1495 | 1 | 686.5 | 823 | 136.5 | 686.5 | 0 | F01 |
| R24-0450 | AS-0724 | 1,895.00 | 0 | 1223 | 0.25 | -1222.75 | 0.25 | -1222.75 | F07 |
| R24-0451 | TB-0725 | 895 | 1 | 274 | 400 | 126 | 274 | 0 | F01 |
| R24-0457 | CL-0730 | 695 | 1 | 173.75 | 345 | 171.25 | 173.75 | 0 | F01 |
| R24-0476 | TS-0746 | 2495 | 1 | 1151 | 1487 | 336 | 1151 | 0 | F01 |
| R24-0483 | CL-0753 | 1195 | 1 | 580 | 745 | 165 | 580 | 0 | F01 |
| R24-0494 | CL-0764 | 845 | 1 | 270 | 470 | 200 | 270 | 0 | F01 |
| R24-0512 | AS-0781 | 2495 | 1 | 1656 | 1781 | 125 | 1656 | 0 | F01 |
| R24-0534 | FL-0801 | 1,150 | 0 | 742 | 0.25 | -741.75 | 0.25 | -741.75 | F07 |
| R24-0543 | VA-0809 | 725 | 1 | 214.5 | 351 | 136.5 | 214.5 | 0 | F01 |
| R24-0547 | FL-0811 | 695 | 1 | 173.75 | 287 | 113.25 | 173.75 | 0 | F01 |

… (164 more rows in the original file)

## test\_rental\_app.py

[Open the file](output/test_rental_app.py) · Python code, 58 KB

```
#!/usr/bin/env python3
"""Tests for each new build of the rental app, 4.0 -> 4.1.   Plain Python, nothing to install.

HOW TO RUN
    Put this file in the folder with the build and name the evening you plan to switch:

        python3 test_rental_app.py --switch 2026-03-21

    The folder needs these five files, under exactly these names:
        041_upgrade.sql              the upgrade script of the build
        dbconn.py                    the same file as on the server
        rental_app_v41.py            the new app (called rental_app.py in app-4.1 on the server: copy it under this name)
        rental_app_v40.py            the old app (called rental_app.py in app-4.0 on the server: copy it under this name)
        rentals_copy_YYYY-MM-DD.db   a fresh 4.0 copy made with .backup; the newest one is used

    GREEN at the bottom (exit code 0): every test ran and passed, for a switch on the evening it names.
    RED (exit code 1):                 at least one failed. Do not install that build.
    One test only:                     python3 test_rental_app.py T11
    Build in another folder:           python3 test_rental_app.py --build /path/to/folder --switch 2026-03-21

WHAT IT DOES
    Copies the newest rentals_copy_*.db to a temporary folder (your files are only read, never written), runs the
    4.0 job up to the switch evening, adds a few made-up contracts for the awkward cases, upgrades with
    "dbconn.py upgrade" exactly as on the server, then uses the app's own functions and looks at what was written.
    The expected dates and amounts are worked out in this file from the rental agreement (RA-7) and the 4.0 data,
    not from the 4.1 code.

    Switch evening: the one given with --switch. Without it, the last day of the month the copy was taken in.
    A build can be right for a switch at the end of a month and wrong for one in the middle, so before a real switch
    run it with --switch and that date. The evening tested is printed at the top and again next to GREEN.

WHAT IT RELIES ON
    Table, column and function names as in the 4.1 release notes. If you rename one, the tests that use it go red.

WHAT GREEN DOES NOT COVER
    Any switch evening other than the one printed. The counter screens, the card processor, and the backup /
    going-back steps in server_notes.txt.
"""
import argparse
import calendar
import datetime as dt
import glob
import hashlib
import importlib.util
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP

sys.dont_write_bytecode = True

# January 2026 as closed and filed by Joyce: rent, maintenance, tax, late fees, total (cents)
JANUARY_CLOSE = {"SPOK": (1813640, 248900, 187664, 22500, 2272704),
                 "VALY": (820880, 124600, 85058, 17250, 1047788),
                 "CNTY": (365610, 51700, 34645, 4500, 456455)}

LATE_FEE = 750
X = argparse.Namespace()          # everything set up once in prepare()


# =============================================================================== small helpers
def day(s):
    return dt.date.fromisoformat(s)


def days(first, last):
    d = day(first)
    while d <= day(last):
        yield d.isoformat()
        d += dt.timedelta(1)


def plus(s, n):
    return (day(s) + dt.timedelta(n)).isoformat()


def month_end(s):
    d = day(s)
    return d.replace(day=calendar.monthrange(d.year, d.month)[1]).isoformat()


def add_months(ym, n):
    y, m = int(ym[:4]), int(ym[5:7]) - 1 + n
    return f"{y + m // 12:04d}-{m % 12 + 1:02d}"


def date_in(ym, usual_day):
    """RA-7 clause 4: the usual day, or the last day of a month that does not have it."""
    return f"{ym}-{min(usual_day, calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]):02d}"


def cents(v):
    """Dollars as stored or keyed ('$1,095.00', 1095, 27.5) to whole cents."""
    s = str(v).replace("$", "").replace(",", "").strip()
    return int((Decimal(s) * 100).quantize(Decimal(1), ROUND_HALF_UP))


def tax_on(base, rate):
    return int((Decimal(base) * Decimal(str(rate))).quantize(Decimal(1), ROUND_HALF_UP))


def show(items, n=5):
    items = list(items)
    return "\n".join("    " + str(i) for i in items[:n]) + (f"\n    ... and {len(items) - n} more" if len(items) > n else "")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def copy_db(src, dst):
    shutil.copyfile(src, dst)
    if os.path.exists(src + "-wal") and os.path.getsize(src + "-wal"):
        shutil.copyfile(src + "-wal", dst + "-wal")


def settle(path):
    con = sqlite3.connect(path)
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()


def run_upgrade(db, script=None):
    return subprocess.run([sys.executable, "-B", X.dbconn_file, "upgrade", "--db", db, "--script", script or X.script],
                          capture_output=True, text=True, cwd=X.tmp)


# =============================================================================== what should happen (the ruler)
def usual_charges(con40, first, last):
    """{contract_id: [(charge_date, rent, maint, tax, total), ...]} for running contracts, from the 4.0 data and RA-7."""
    rates = defaultdict(list)
    for r in con40.execute("SELECT tax_area, effective_from, rate FROM tax_rates ORDER BY effective_from"):
        rates[r[0]].append((r[1], r[2]))
    out = {}
    for c in con40.execute("SELECT c.*, f.tax_area FROM contracts c JOIN families f USING (family_id) WHERE c.status='ACTIVE'"):
        rent, maint, got, ym = cents(c["monthly_rent"]), cents(c["maint_fee"]), [], first[:7]
        while ym <= last[:7]:
            on = date_in(ym, c["bill_day"])
            if (first <= on <= last and on >= c["start_date"] and (c["last_billed_on"] or "")[:7] != ym and rent + maint):
                rate = [r for since, r in rates[c["tax_area"]] if since <= on][-1]
                t = tax_on(rent + maint, rate)
                got.append((on, rent, maint, t, rent + maint + t))
            ym = add_months(ym, 1)
        out[c["contract_id"]] = got
    return out


def buyout_rule(retail, rent_paid, credits):
    """RA-7 clause 8, in cents."""
    return retail - min(retail * 75 // 100, rent_paid + credits)


# =============================================================================== set-up, once per run
def made_up(con, no, start, usual_day, last_billed, kind="CL", rent=25.0, maint=5.0, note=None, instrument=None):
    """Write a made-up contract straight into the 4.0 tables, with its last charge paid by check."""
    if instrument is None:
        instrument = con.execute("SELECT instrument_id FROM instruments WHERE tag LIKE 'ZT-%' AND status='IN' "
                                 "ORDER BY instrument_id LIMIT 1").fetchone()[0]
    cid = con.execute(
        "INSERT INTO contracts (contract_no, family_id, student_id, instrument_id, plan_code, created_on, start_date, bill_day, "
        "monthly_rent, maint_fee, last_billed_on, status, note) VALUES (?,?,?,?,?,?,?,?,?,?,?,'ACTIVE',?)",
        (no, X.family, X.student, instrument, kind, min(start, X.switch), start, usual_day, rent, maint, last_billed, note)).lastrowid
    con.execute("UPDATE instruments SET status='OUT' WHERE instrument_id=?", (instrument,))
    if last_billed and rent + maint:
        base = cents(rent) + cents(maint)
        t = tax_on(base, X.rate)
        h = con.execute("INSERT INTO charges (contract_id, period, kind, charge_date, rent, maint, tax, total, status) "
                        "VALUES (?,?,'RENT',?,?,?,?,?,'OPEN')",
                        (cid, last_billed[:7], last_billed, rent, maint, t / 100, (base + t) / 100)).lastrowid
        con.execute("INSERT INTO payments (charge_id, paid_on, amount, method) VALUES (?,?,?,'CHECK')",
                    (h, last_billed, (base + t) / 100))
    X.made[no] = cid
    return cid


def last_time(usual_day):
    """Most recent billing date for that day, on or before the switch evening."""
    on = date_in(X.switch[:7], usual_day)
    return on if on <= X.switch else date_in(add_months(X.switch[:7], -1), usual_day)


def prepare():
    X.tmp = tempfile.mkdtemp(prefix="rental_tests_")
    sys.path.insert(0, X.build)
    X.dbconn = load(X.dbconn_file, "dbconn")
    X.v40 = load(X.old_app, "rental_app_old")
    X.v41 = load(X.new_app, "rental_app_new")

    # 4.0 up to the switch evening ---------------------------------------------------------
    X.eve40 = os.path.join(X.tmp, "eve40.db")
    copy_db(X.copy, X.eve40)
    con = X.dbconn.connect(X.eve40)
    if con.execute("PRAGMA user_version").fetchone()[0] != 40:
        sys.exit("The database copy is not a 4.0 one (user_version 40).")
    taken = con.execute("SELECT MAX(charge_date) FROM charges").fetchone()[0]
    X.switch = X.switch_arg or month_end(taken)
    X.assumed = "" if X.switch_arg else "  (no --switch given, so the end of the copy's month)"
    if X.switch < taken:
        sys.exit(f"The copy already has charges up to {taken}; the switch evening cannot be before that.")
    for d in days(plus(taken, 1), X.switch):
        X.v40.run_billing(con, d)
        X.v40.run_billing(con, d)

    # made-up contracts for the awkward cases ----------------------------------------------
    X.made = {}
    X.family, X.student, X.area = con.execute(
        "SELECT s.family_id, s.student_id, f.tax_area FROM students s JOIN families f USING (family_id) "
        "WHERE f.tax_area='SPOK' ORDER BY s.student_id LIMIT 1").fetchone()
    X.rate = con.execute("SELECT rate FROM tax_rates WHERE tax_area=? AND effective_from<=? ORDER BY effective_from DESC LIMIT 1",
                         (X.area, X.switch)).fetchone()[0]
    for i in range(40):
        con.execute("INSERT INTO instruments (tag, kind, retail_price, status) VALUES (?,?,?,'IN')", (f"ZT-{i:04d}", "Clarinet", 845))
    long_ago = (day(X.switch) - dt.timedelta(400)).isoformat()
    for d in (29, 30, 31):
        made_up(con, f"ZT-DAY{d}", long_ago, d, last_time(d))
    next_month = add_months(X.switch[:7], 1)
    made_up(con, "ZT-RES1", plus(X.switch, 1), day(plus(X.switch, 1)).day, None, note="Reserved")
    made_up(con, "ZT-RES2", date_in(next_month, 16), 16, None, note="Reserved")
    three_back = date_in(add_months(X.switch[:7], -3), 1)
    resumed = made_up(con, "ZT-BACK", long_ago, 1, three_back)
    onhold = made_up(con, "ZT-HOLD", long_ago, 12, date_in(add_months(X.switch[:7], -3), 12))
    for cid, what, on in ((resumed, "HOLD", plus(three_back, 5)), (resumed, "RESUME", X.switch), (onhold, "HOLD", plus(three_back, 20))):
        con.execute("INSERT INTO contract_events (contract_id, event, event_date) VALUES (?,?,?)", (cid, what, on))
    con.execute("UPDATE contracts SET status='HOLD' WHERE contract_id=?", (onhold,))
    made_up(con, "ZT-MOVED", long_ago, 20, last_time(10))                   # agreed day moved from the 10th to the 20th
    made_up(con, "ZT-FREE", long_ago, 14, last_time(14), "SCH", 0.0, 0.0)
    half = made_up(con, "ZT-HALF", long_ago, day(X.switch).day, X.switch)    # one of two parents has paid so far
    h = con.execute("SELECT charge_id, total FROM charges WHERE contract_id=?", (half,)).fetchone()
    X.half_charge, X.half_rest = h[0], cents(h[1]) - cents(h[1]) // 2
    con.execute("DELETE FROM payments WHERE charge_id=?", (h[0],))
    con.execute("UPDATE charges SET status='OPEN' WHERE charge_id=?", (h[0],))
    con.execute("INSERT INTO payments (charge_id, paid_on, amount, method) VALUES (?,?,?,'CHECK')", (h[0], X.switch, cents(h[1]) // 2 / 100))
    many = made_up(con, "ZT-CREDITS", long_ago, 8, last_time(8))
    for amount in (100.0, 25.0, 15.5):
        con.execute("INSERT INTO credit_adjustments (contract_id, adj_date, amount, reason) VALUES (?,?,?,'Test')", (many, X.switch, amount))
    for no, price in (("ZT-PRICE1", "$845"), ("ZT-PRICE2", "1,095.00"), ("ZT-PRICE3", "$1,295.50")):
        i = con.execute("INSERT INTO instruments (tag, kind, retail_price, status) VALUES (?,'Clarinet',?,'IN')", (no, price)).lastrowid
        made_up(con, no, long_ago, 9, last_time(9), instrument=i)
    practice = made_up(con, "ZT-VOID", X.switch, day(X.switch).day, None)    # written by mistake, card stored, voided
    con.execute("INSERT INTO autopay_cards (contract_id, cardholder, processor_token, active) VALUES (?,'Voided Family','tok_VOIDED',1)", (practice,))
    con.commit()
    X.v40.void_contract(con, practice)
    del X.made["ZT-VOID"]
    con.close()
    settle(X.eve40)
    X.before = sqlite3.connect(X.eve40)
    X.before.row_factory = sqlite3.Row

    # the upgrade, the way the server does it ------------------------------------------------
    X.eve41 = os.path.join(X.tmp, "eve41.db")
    copy_db(X.eve40, X.eve41)
    X.upgrade = run_upgrade(X.eve41)
    if X.upgrade.returncode == 0:
        settle(X.eve41)
    X.n = 0
    X.month = next_month
    X.usual_month = usual_charges(X.before, plus(X.switch, 1), month_end(next_month + "-01"))


# =============================================================================== the tests
class Base(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        if X.upgrade.returncode:
            self.fail("the upgrade itself failed: " + (X.upgrade.stderr or X.upgrade.stdout).strip())

    def db(self):
        """A fresh copy of the upgraded database, opened the way the app opens it."""
        X.n += 1
        p = os.path.join(X.tmp, f"t{X.n}.db")
        copy_db(X.eve41, p)
        con = X.dbconn.connect(p)
        con.execute("PRAGMA synchronous=OFF")
        self.path = p

        def clear():
            con.close()
            for end in ("", "-wal", "-shm"):
                if os.path.exists(p + end):
                    os.remove(p + end)
        self.addCleanup(clear)
        return con

    def same(self, got, want, what=""):
        if got != want:
            cut = lambda v: str(v) if len(str(v)) < 400 else str(v)[:400] + " ..."
            self.fail((what + "\n" if what else "") + f"expected {cut(want)}\ngot      {cut(got)}")

    def none(self, bad, what):
        if bad:
            self.fail(f"{what}\n{show(bad, 9 if len(bad) < 10 else 5)}")

    def mornings(self, con, first, last, passes=2):
        """Cron runs the job at 5:00 and again at 5:30."""
        for d in days(first, last):
            for _ in range(passes):
                X.v41.run_billing(con, d)

    def rents(self, con, after):
        out = defaultdict(list)
        for r in con.execute("SELECT * FROM charges WHERE kind='RENT' AND charge_date>? ORDER BY charge_date, charge_id", (after,)):
            out[r["contract_id"]].append((r["charge_date"], r["rent_cents"], r["maint_cents"], r["tax_cents"], r["total_cents"]))
        return out

    def lates(self, con, cid):
        return con.execute("SELECT COUNT(*), COALESCE(SUM(total_cents),0) FROM charges WHERE kind='LATE' AND contract_id=?", (cid,)).fetchone()

    def names(self):
        return dict(X.before.execute("SELECT contract_id, contract_no FROM contracts").fetchall())

    def compare(self, want, got, what):
        """want / got: {contract_id: [...]}; only the contracts in want are looked at."""
        self.assertTrue(want, "no contracts of this kind in the copy, so nothing was tested")
        nm = self.names()
        bad = [f"{nm[c]}: expected {[w[0] + ' ' + format(w[4] / 100, '.2f') for w in want[c]]}, "
               f"got {[g[0] + ' ' + format(g[4] / 100, '.2f') for g in got.get(c, [])]}" for c in want if want[c] != got.get(c, [])]
        if bad:
            self.fail(f"{len(bad)} of {len(want)} {what} are wrong\n{show(bad)}")

    def spare(self, con, n=0):
        return con.execute("SELECT instrument_id FROM instruments WHERE tag LIKE 'ZT-%' AND status='IN' ORDER BY instrument_id LIMIT 1 OFFSET ?",
                           (n,)).fetchone()[0]

    def sign(self, con, no, start, plans=("CL",), maint=True, instruments=None):
        ins = instruments or [self.spare(con, k) for k in range(len(plans))]
        return X.v41.new_contract(con, no, X.family, start, [
            dict(student_id=X.student, instrument_id=i, plan_code=p, maint=maint) for i, p in zip(ins, plans)])

    def lines(self, con, cid):
        return con.execute("SELECT * FROM contract_lines WHERE contract_id=? ORDER BY line_no", (cid,)).fetchall()

    def plan(self, con, code):
        r = con.execute("SELECT monthly_rent, maint_fee FROM rate_plans WHERE plan_code=?", (code,)).fetchone() \
            if con is X.before else X.before.execute("SELECT monthly_rent, maint_fee FROM rate_plans WHERE plan_code=?", (code,)).fetchone()
        return cents(r[0]), cents(r[1])

    def open_rent(self, con, cid):
        return con.execute("SELECT charge_id, total_cents, status FROM charges WHERE contract_id=? AND kind='RENT' ORDER BY charge_id", (cid,)).fetchall()


class A_Upgrade(Base):
    def test_T01(self):
        """The expected figures in this file agree with what 4.0 really does"""
        p = os.path.join(X.tmp, "ruler.db")
        copy_db(X.eve40, p)
        con = X.dbconn.connect(p)
        con.execute("PRAGMA synchronous=OFF")
        last = month_end(X.month + "-01")
        for d in days(plus(X.switch, 1), last):
            X.v40.run_billing(con, d)
        got = defaultdict(list)
        for r in con.execute("SELECT * FROM charges WHERE kind='RENT' AND charge_date>? AND total>0", (X.switch,)):
            got[r["contract_id"]].append((r["charge_date"], cents(r["rent"]), cents(r["maint"]), cents(r["tax"])))
        con.close()
        bad = []
        for c, want in X.usual_month.items():
            g = got.get(c, [])
            if [w[:3] for w in want] != [x[:3] for x in g] or any(w[3] - x[3] not in (0, 1) for w, x in zip(want, g)):
                bad.append((c, want, g))
        self.none(bad, f"{len(bad)} differ")
        self.assertGreater(sum(map(len, X.usual_month.values())), 500)

    def test_T02(self):
        """Upgrade finishes: version 41, file sound, no broken links between tables"""
        con = self.db()
        self.same(con.execute("PRAGMA user_version").fetchone()[0], 41, "version")
        self.same(con.execute("PRAGMA integrity_check").fetchone()[0], "ok", "integrity_check")
        self.same([tuple(r) for r in con.execute("PRAGMA foreign_key_check")], [], "foreign_key_check")

    def test_T03(self):
        """Running the upgrade a second time is refused and changes nothing"""
        con = self.db()
        count = lambda: [con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("contracts", "contract_lines", "charges", "payments")]
        was = count()
        r = run_upgrade(self.path)
        self.assertNotEqual(r.returncode, 0, "a second upgrade was accepted")
        self.same(count(), was, "row counts")

    def test_T04(self):
        """If the upgrade stops half way the 4.0 database is left exactly as it was"""
        with open(X.script, encoding="utf-8") as f:
            sql = f.read()
        at = [m.start() for m in re.finditer(r"(?im)^\s*COMMIT\s*;", sql)]
        self.assertTrue(at, "no COMMIT in the upgrade script")
        bad = os.path.join(X.tmp, "stops_half_way.sql")
        with open(bad, "w", encoding="utf-8") as f:
            f.write(sql[:at[-1]] + "\nINSERT INTO no_such_table VALUES (1);\n" + sql[at[-1]:])
        p = os.path.join(X.tmp, "half.db")
        copy_db(X.eve40, p)
        self.assertNotEqual(run_upgrade(p, bad).returncode, 0, "the broken script was reported as a success")
        con = sqlite3.connect(p)
        same = list(con.iterdump()) == list(X.before.iterdump())
        ver = con.execute("PRAGMA user_version").fetchone()[0]
        con.close()
        self.assertTrue(same and ver == 40, "the database was changed although the upgrade failed")

    def test_T05(self):
        """No rows lost: contracts, history, charges, payments, rent credits, cards, families, students"""
        con, bad = self.db(), []
        real = " WHERE contract_id IN (SELECT contract_id FROM contracts)"
        linked = " WHERE charge_id IN (SELECT charge_id FROM charges)"          # the others: see T47
        for t, key, where in (("contracts", "contract_id", ""), ("contract_events", "event_id", ""), ("charges", "charge_id", ""),
                              ("payments", "payment_id", linked), ("families", "family_id", ""), ("students", "student_id", ""),
                              ("instruments", "instrument_id", ""), ("credit_adjustments", "adj_id", real), ("autopay_cards", "contract_id", real)):
            a = {r[0] for r in X.before.execute(f"SELECT {key} FROM {t}{where}")}
            b = {r[0] for r in con.execute(f"SELECT {key} FROM {t}{where}")}
            if a != b:
                bad.append(f"{t}: {len(a)} before, {len(b)} after")
        for t, key in (("contract_events", "event_id"), ("families", "family_id"), ("students", "student_id")):
            q = f"SELECT * FROM {t} ORDER BY {key}"
            if len(con.execute(q).fetchall()) == len(X.before.execute(q).fetchall()):
                if [tuple(r) for r in con.execute(q)] != [tuple(r) for r in X.before.execute(q)]:
                    bad.append(f"{t}: contents changed")
        self.none(bad, "rows lost or added")

    def test_T06(self):
        """Every past charge, payment, rent and credit is the same to the cent"""
        con, bad, n = self.db(), [], 0
        new = {r["charge_id"]: r for r in con.execute("SELECT * FROM charges")}
        for r in X.before.execute("SELECT * FROM charges"):
            x, n = new.get(r["charge_id"]), n + 1
            if x is None or any(cents(r[k]) != x[k + "_cents"] for k in ("rent", "maint", "tax", "total")) \
                    or any(r[k] != x[k] for k in ("contract_id", "period", "kind", "charge_date", "status")):
                bad.append(f"charge {r['charge_id']}")
        new = {r["payment_id"]: r for r in con.execute("SELECT * FROM payments")}
        for r in X.before.execute("SELECT * FROM payments WHERE charge_id IN (SELECT charge_id FROM charges)"):
            x = new.get(r["payment_id"])
            if x is None or cents(r["amount"]) != x["amount_cents"] or any(r[k] != x[k] for k in ("charge_id", "paid_on", "method", "ref")):
                bad.append(f"payment {r['payment_id']}")
        new = {r["contract_id"]: r for r in con.execute("SELECT * FROM contract_lines WHERE line_no=1")}
        for r in X.before.execute("SELECT * FROM contracts"):
            x = new.get(r["contract_id"])
            if x is None or (cents(r["monthly_rent"]), cents(r["maint_fee"]), r["instrument_id"], r["student_id"], r["plan_code"]) != \
                    (x["rent_cents"], x["maint_cents"], x["instrument_id"], x["student_id"], x["plan_code"]):
                bad.append(f"contract {r['contract_no']}")
        new = {r["adj_id"]: r for r in con.execute("SELECT * FROM credit_adjustments")}
        for r in X.before.execute("SELECT * FROM credit_adjustments WHERE contract_id IN (SELECT contract_id FROM contracts)"):
            x = new.get(r["adj_id"])
            if x is None:
                bad.append(f"rent credit {r['adj_id']} of {cents(r['amount']) / 100:.2f} is missing")
            elif cents(r["amount"]) != x["amount_cents"] or r["contract_id"] != x["contract_id"]:
                bad.append(f"rent credit {r['adj_id']}")
        self.assertGreater(n, 1000)
        self.none(bad, f"{len(bad)} do not match")

    def test_T07(self):
        """Closed months come out the same by tax area, January 2026 as Joyce filed it"""
        con, bad = self.db(), []
        new = {(r["month"], r["tax_area"]): tuple(r[k + "_cents"] for k in ("rent", "maint", "tax", "late", "total"))
               for r in con.execute("SELECT * FROM v_monthly_revenue")}
        old = {(r["month"], r["tax_area"]): tuple(cents(r[k]) for k in ("rent", "maint", "tax", "late", "total"))
               for r in X.before.execute("SELECT * FROM v_monthly_revenue")}
        self.assertGreater(len(old), 10)
        bad = [f"{k}: 4.0 {old.get(k)}, 4.1 {new.get(k)}" for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k)]
        own = [0] * 5                                             # take this file's own made-up contracts out of January
        for r in X.before.execute("SELECT h.* FROM charges h JOIN contracts c USING (contract_id) "
                                  "WHERE c.contract_no LIKE 'ZT-%' AND h.charge_date LIKE '2026-01-%'"):
            for k, v in enumerate((r["rent"], r["maint"], r["tax"], 0, r["total"])):
                own[k] += cents(v)
        for a, filed in JANUARY_CLOSE.items():
            got = new.get(("2026-01", a), (0,) * 5)
            got = tuple(g - o for g, o in zip(got, own)) if a == X.area else got
            if got != filed:
                bad.append(f"January 2026 {a}: filed {filed}, 4.1 {got}")
        self.none(bad, "these differ")

    def test_T08(self):
        """Open balances are the same"""
        con = self.db()
        new = {r["contract_no"]: (r["open_charges"], r["owed_cents"], r["oldest"]) for r in con.execute("SELECT * FROM v_open_balances")}
        old = {r["contract_no"]: (r["open_charges"], cents(r["owed"]), r["oldest"]) for r in X.before.execute("SELECT * FROM v_open_balances")}
        self.assertTrue(old)
        self.none([f"{k}: 4.0 {old.get(k)}, 4.1 {new.get(k)}" for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k)], "open balances differ")

    def test_T09(self):
        """Retail prices carry over, including ones keyed with a $ or a comma"""
        con = self.db()
        new = dict(con.execute("SELECT instrument_id, retail_cents FROM instruments").fetchall())
        bad = [f"{r['tag']}: keyed {r['retail_price']!r}, 4.1 has {new.get(r['instrument_id'], 0) / 100:.2f}"
               for r in X.before.execute("SELECT * FROM instruments") if new.get(r["instrument_id"]) != cents(r["retail_price"])]
        self.none(bad, f"{len(bad)} prices are wrong")

    def test_T47(self):
        """A contract paid and then voided in 4.0 before the switch: the upgrade finishes and leaves no payment without a charge"""
        p = os.path.join(X.tmp, "paid_void.db")
        copy_db(X.eve40, p)
        con = X.dbconn.connect(p)
        cid = X.v40.new_contract(con, "ZT-PAIDVOID", X.family, X.student, self.spare(con), "CL", X.switch)
        X.v40.run_billing(con, X.switch)
        h = con.execute("SELECT charge_id, total FROM charges WHERE contract_id=?", (cid,)).fetchone()
        X.v40.post_payment(con, h[0], h[1], "CASH", X.switch)
        X.v40.void_contract(con, cid)                             # 4.0 takes the charge out and leaves the payment behind
        stray = "SELECT payment_id, charge_id FROM payments WHERE charge_id NOT IN (SELECT charge_id FROM charges)"
        self.assertTrue(con.execute(stray).fetchall(), "4.0 left no stray payment, so nothing was tested")
        keep = {r[0] for r in con.execute("SELECT payment_id FROM payments WHERE charge_id IN (SELECT charge_id FROM charges)")}
        con.close()
        settle(p)
        r = run_upgrade(p)
        if r.returncode:
            self.fail("the upgrade stopped: " + (r.stderr or r.stdout).strip())
        con = sqlite3.connect(p)
        self.addCleanup(con.close)
        self.same([tuple(r) for r in con.execute(stray)], [], "payments that point at a charge that does not exist (payment, charge)")
        self.same([tuple(r) for r in con.execute("PRAGMA foreign_key_check")], [], "foreign_key_check")
        self.same(len(keep - {r[0] for r in con.execute("SELECT payment_id FROM payments")}), 0, "other payments lost")


class B_Billing(Base):
    def month_of(self, pick):
        """Run next month on 4.1 and compare the contracts that pick(contract row) chooses."""
        con = self.db()
        self.mornings(con, plus(X.switch, 1), month_end(X.month + "-01"))
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE'") if pick(c)]
        return {i: X.usual_month[i] for i in ids}, self.rents(con, X.switch)

    @staticmethod
    def behind(c):
        """Billed before the previous usual date: it has been on hold."""
        if not c["last_billed_on"]:
            return False
        return c["last_billed_on"][:7] < last_time(c["bill_day"])[:7]

    def missed(self, pick, what, only_first=False):
        """The job does not run on the first morning after the switch, nor on the following ones until one of these contracts
        falls due. The next run charges each contract that fell due meanwhile, once, and the month after is on the usual day."""
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE'") if pick(c)]
        first = plus(X.switch, 1)
        usual = usual_charges(X.before, first, month_end(X.month + "-01"))
        off = min(g[0] for i in ids for g in usual[i])            # the last morning without a run
        end = month_end(add_months(off[:7], 1) + "-01")
        usual = usual_charges(X.before, first, end)
        if only_first:
            ids = [i for i in ids if usual[i] and usual[i][0][0] <= off]
        back = plus(off, 1)
        con = self.db()
        self.mornings(con, back, end)
        got = self.rents(con, X.switch)
        plain = lambda g, on: (on, g[1], g[2], 0, g[1] + g[2])    # before tax, in case the rate changes in between
        self.compare({i: [plain(g, max(g[0], back)) for g in usual[i]] for i in ids},
                     {i: [plain(g, g[0]) for g in got.get(i, [])] for i in ids},
                     f"{what} (no run from {first} to {off}, then every morning; amounts before tax)")

    def test_T10(self):
        """Ordinary contracts: next month on the usual day, right amount, once"""
        want, got = self.month_of(lambda c: c["last_billed_on"] and c["bill_day"] <= 28 and not self.behind(c) and c["contract_no"] != "ZT-MOVED"
                                  and c["monthly_rent"] + c["maint_fee"] > 0)
        self.compare(want, got, "ordinary contracts")

    def test_T11(self):
        """Billing days 29, 30 and 31: last day of a short month, usual day again afterwards (13 months)"""
        con = self.db()
        last = month_end(add_months(X.switch[:7], 13) + "-01")
        self.mornings(con, plus(X.switch, 1), last, passes=1)
        usual = usual_charges(X.before, plus(X.switch, 1), last)
        ids = [c["contract_id"] for c in X.before.execute("SELECT * FROM contracts WHERE status='ACTIVE' AND bill_day>28")
               if c["last_billed_on"] and not self.behind(c)]
        got = self.rents(con, X.switch)
        nm = self.names()
        self.assertGreaterEqual(len(ids), 3)
        bad = []
        for i in ids:
            w, g = [x[0] for x in usual[i]], [x[0] for x in got.get(i, [])]
            if w != g:
                bad.append(f"{nm[i]}: expected {w[0]}, {w[1]}, {w[2]} ...  got {', '.join(g[:3])} ...")
        self.none(bad, f"{len(bad)} of {len(ids)} contracts are charged on the wrong day")

    def test_T12(self):
        """Contracts written ahead and not billed yet get their first charge on their start date"""
        want, got = self.month_of(lambda c: not c["last_billed_on"] and c["start_date"] > X.switch)
        self.compare(want, got, "reserved contracts")
        self.missed(lambda c: not c["last_billed_on"] and c["start_date"] > X.switch, "reserved contracts")

    def test_T13(self):
        """Back from hold before the switch: not charged for the months on hold"""
        want, got = self.month_of(self.behind)
        self.compare(want, got, "contracts back from hold")
        self.missed(self.behind, "contracts back from hold")

    def test_T14(self):
        """Back from hold after the switch: first charge on the next usual day, nothing for the months on hold"""
        con = self.db()
        cid = X.made["ZT-HOLD"]                                   # usual day the 12th, on hold for about three months
        self.mornings(con, plus(X.switch, 1), X.month + "-05")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-05")
        self.mornings(con, X.month + "-06", add_months(X.month, 1) + "-15")
        got = [g[0] for g in self.rents(con, X.switch).get(cid, [])]
        self.same(got, [X.month + "-12", add_months(X.month, 1) + "-12"])
        con = self.db()                                           # back on the 11th, and the morning of the 12th is missed
        self.mornings(con, plus(X.switch, 1), X.month + "-11")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-11")
        self.mornings(con, X.month + "-13", add_months(X.month, 1) + "-15")
        self.same([g[0] for g in self.rents(con, X.switch).get(cid, [])], [X.month + "-13", add_months(X.month, 1) + "-12"],
                  "back from hold on the 11th, no run on the 12th")

    def test_T15(self):
        """A month that passes while on hold under 4.1 is not charged afterwards"""
        con = self.db()
        cid = self.sign(con, "ZT-N15", X.month + "-03")
        self.mornings(con, X.month + "-03", X.month + "-20")
        X.v41.set_status(con, cid, "HOLD", X.month + "-20")
        m2, m3 = add_months(X.month, 1), add_months(X.month, 2)
        self.mornings(con, X.month + "-21", m2 + "-20")
        X.v41.set_status(con, cid, "ACTIVE", m2 + "-20")
        self.mornings(con, m2 + "-21", m3 + "-10")
        self.same([g[0] for g in self.rents(con, X.switch)[cid]], [X.month + "-03", m3 + "-03"])

    def test_T16(self):
        """A billing day agreed with the family since their last charge is kept"""
        want, got = self.month_of(lambda c: c["contract_no"] == "ZT-MOVED")
        self.compare(want, got, "contracts with a moved billing day")

    def test_T17(self):
        """Scholarship loans: no charge"""
        want, got = self.month_of(lambda c: c["monthly_rent"] + c["maint_fee"] == 0)
        self.assertTrue(want)
        self.none([self.names()[i] for i in want if got.get(i)], "scholarship loans were charged")

    def test_T18(self):
        """Tax: an exact half cent goes up, everything else to the nearest cent"""
        con = self.db()
        area = {}
        for r in X.before.execute("SELECT tax_area, rate FROM tax_rates WHERE effective_from<=? ORDER BY effective_from", (X.switch,)):
            area[r[0]] = r[1]
        bad, halves = [], 0
        for a, rate in area.items():
            got = X.v41.tax_rate(con, a, X.switch)
            for base in range(500, 15000, 10):
                halves += (Decimal(base) * Decimal(str(rate))) % 1 == Decimal("0.5")
                if X.v41.tax_cents(base, got) != tax_on(base, rate):
                    bad.append(f"{a} tax on {base / 100:.2f}: expected {tax_on(base, rate)}, got {X.v41.tax_cents(base, got)} cents")
        self.assertGreater(halves, 0)
        self.none(bad, "these differ")

    def test_T19(self):
        """Running the job twice in a morning charges no monthly payment twice"""
        con = self.db()
        for d in days(plus(X.switch, 1), X.month + "-10"):
            X.v41.run_billing(con, d)
            n, _ = X.v41.run_billing(con, d)
            self.same(n, 0, f"{d}: monthly charges written by the second run")

    def test_T20(self):
        """A missed morning is picked up once, also across a month end and right after the switch or a hold; then back on the usual day"""
        con = self.db()
        cid = self.sign(con, "ZT-N20", X.month + "-10")
        m2, m3 = add_months(X.month, 1), add_months(X.month, 2)
        self.mornings(con, X.month + "-10", m2 + "-09")           # the 10th of the second month is missed
        self.mornings(con, m2 + "-11", m3 + "-12")
        self.same([g[0] for g in self.rents(con, X.switch)[cid]], [X.month + "-10", m2 + "-11", m3 + "-10"])
        # due on the 30th, the last day of a month, and picked up on the 1st: it counts for the month it was due in.
        # (The 30th and not the 31st, so that this stays a test of missed mornings. T11 and T21 look after the 31st.)
        m1 = next(m for m in (add_months(X.month, k) for k in range(12)) if month_end(add_months(m, 1) + "-01")[8:] == "30")
        m2, m3 = add_months(m1, 1), add_months(m1, 2)
        con = self.db()
        cid = self.sign(con, "ZT-N20B", m1 + "-30")
        self.mornings(con, m1 + "-30", m2 + "-29")
        self.mornings(con, m3 + "-01", m3 + "-31")
        self.same([(g["period"], g["charge_date"]) for g in con.execute(
            "SELECT period, charge_date FROM charges WHERE contract_id=? AND kind='RENT' ORDER BY charge_id", (cid,))],
            [(m1, m1 + "-30"), (m2, m3 + "-01"), (m3, m3 + "-30")], "due on the 30th, picked up on the 1st (month, charged on)")
        # carried-over contracts, when the first run after the switch is the one that is missed
        # (reserved contracts and those back from hold are looked at in the same way in T12 and T13)
        self.missed(lambda c: c["last_billed_on"] and not self.behind(c) and c["contract_no"] != "ZT-MOVED"
                    and c["monthly_rent"] + c["maint_fee"] > 0, "carried-over contracts", only_first=True)
        # a short hold with no billing date in it, and the first run after coming back is missed (longer holds: T14)
        con = self.db()
        cid = X.made["ZT-CREDITS"]                                # usual day the 8th
        self.mornings(con, plus(X.switch, 1), X.month + "-02")
        X.v41.set_status(con, cid, "HOLD", X.month + "-02")
        self.mornings(con, X.month + "-03", X.month + "-07")
        X.v41.set_status(con, cid, "ACTIVE", X.month + "-07")
        m2 = add_months(X.month, 1)
        self.mornings(con, X.month + "-09", m2 + "-10")           # no run on the 8th
        self.same([g[0] for g in self.rents(con, X.month)[cid]], [X.month + "-09", m2 + "-08"], "back from hold on the 7th, no run on the 8th")

    def test_T21(self):
        """Contracts signed in 4.1 on the 29th, 30th or 31st: every month once, on the right day (14 months)"""
        con, want = self.db(), {}
        m = next(x for x in (add_months(X.month, k) for k in range(12)) if month_end(x + "-01")[8:] == "31")
        for d in (29, 30, 31):
            want[self.sign(con, f"ZT-N21-{d}", f"{m}-{d}")] = [date_in(add_months(m, k), d) for k in range(14)]
        self.mornings(con, m + "-29", month_end(add_months(m, 13) + "-01"), passes=1)
        got = self.rents(con, X.switch)
        bad = []
        for c, w in want.items():
            g = [x[0] for x in got[c]]
            if g != w:
                k = next((k for k, (x, y) in enumerate(zip(w, g)) if x != y), min(len(w), len(g)))
                bad.append(f"signed {w[0]}: expected ... {', '.join(w[max(k - 1, 0):k + 2])} ...  got ... {', '.join(g[max(k - 1, 0):k + 2])} ...")
        self.none(bad, "wrong days")

    def test_T22(self):
        """The whole of next month: every contract, every charge, nothing extra and nothing missing"""
        con = self.db()
        self.mornings(con, plus(X.switch, 1), month_end(X.month + "-01"))
        got = self.rents(con, X.switch)
        want = dict(X.usual_month)
        for i in got:
            want.setdefault(i, [])
        self.compare(want, got, "contracts")

    def test_T23(self):
        """The nightly job runs from the command line as in cron"""
        con = self.db()
        d = plus(X.switch, 1)
        r = subprocess.run([sys.executable, "-B", X.new_app, "bill", "--db", self.path, "--date", d], capture_output=True, text=True, cwd=X.build)
        self.same(r.returncode, 0, r.stderr)
        self.assertGreater(con.execute("SELECT COUNT(*) FROM charges WHERE kind='RENT' AND charge_date=?", (d,)).fetchone()[0], 0)


class C_LateFees(Base):
    def test_T24(self):
        """One late fee of $7.50, on the tenth day, however often the job runs"""
        con = self.db()
        cid = self.sign(con, "ZT-N24", X.month + "-02")

… (the rest is in the original file)
```
