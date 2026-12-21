# Update hospital borrower records for 2027

[All jobs](../../../README.md) › [Office support](../../README.md) › [Library Assistants, Clerical](../README.md) › demanding assignment for O\*NET task 2643

> **O\*NET task:** Enter and update patrons' records on computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a hospital's library borrower records from its new roster, build the load file, list the hand work, and answer the hospital's coordinator. |
|:---|:---|
| Employer (invented) | Seaway University Libraries, Watertown Campus, Watertown, NY |
| To hand over | CSV load file, Excel workbook and one-page Word reply |
| Time a person needs from scratch | **24 hours** (three estimates: 21, 24, 26) |
| Left for a person after the AI | **9 minutes**, so 99.4% of a person's time is saved (three judges: 8 minutes, 9 minutes, 11 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Carlson <pcarlson@tughillregional.org>  
> **To:** Watertown Campus Library, Circulation <wtn-circ@seawayu.edu>  
> **Cc:** Tammy Day <tday@seawayu.edu>  
> **Date:** Wednesday, December 9, 2026, 11:20 AM  
> **Subject:** Library cards for our people, 2027
>
> Hello,
>
> All of our library cards run out December 31. The new roster is attached, straight from HR on Monday. I need our people's records brought up to date so nobody gets turned away at your desk when they're back on January 4.
>
> - Active tab: everyone gets a card good through August 31, 2027.
> - The new people filled out your forms at the orientation table and were handed cards. Your desk has the forms.
> - Separated tab: please delete them.
> - Carthage came onto our main payroll October 1, so those employees have new numbers. Use the new ones.
> - For the people on the Separated tab, send me a list of who still has books out or owes you money, and how much. I have a few final paychecks on hold and I'd like to settle them this week.
>
> I asked Tammy what she needs from you on your side. She is running the load once, first thing Monday the 14th, and wants these before she leaves Friday:
>
> 1. The load file (.csv), built to your AFF-2 profile and ready to run.
> 2. A workbook (.xlsx) that shows what you did with every person on both tabs and every form. It should also list whatever has to be done by hand, in order and marked before or after the load, with the details she needs to do it. Put anything she has to decide in there too.
> 3. Your reply to me (.docx), one page. Tell me where we stand, who is not getting a card and why, and what you need from me.
>
> Tammy says the rest is in your folder: the patron file as of last night, the manual chapter, the load profile, our agreement, the scanned forms and the mailbox folder.
>
> I'm out from the 17th until after New Year's, so put everything in the one reply. Please don't make me chase this.
>
> Thanks,
>
> Peggy Carlson  
> Manager, Clinical Education  
> Tug Hill Regional Medical Center, Watertown, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFF-2\_load\_profile.txt](inputs/AFF-2_load_profile.txt) · text, 3 KB
- [Access\_Services\_Manual\_ch4\_patron\_records.docx](inputs/Access_Services_Manual_ch4_patron_records.docx) · Word document, 38 KB
- [THRMC\_affiliate\_agreement\_with\_amendments.pdf](inputs/THRMC_affiliate_agreement_with_amendments.pdf) · PDF, 6 KB
- [THRMC\_library\_roster\_2026-12-07.xlsx](inputs/THRMC_library_roster_2026-12-07.xlsx) · Excel workbook, 43 KB
- [circ\_mailbox\_THRMC\_folder.txt](inputs/circ_mailbox_THRMC_folder.txt) · text, 6 KB
- [patron\_extract\_2026-12-08.csv](inputs/patron_extract_2026-12-08.csv) · CSV table, 189 KB
- [registration\_forms\_THR-26\_scan.pdf](inputs/registration_forms_THR-26_scan.pdf) · PDF, 3.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Reply\_to\_Peggy\_Carlson.docx](output/Reply_to_Peggy_Carlson.docx) · Word document, 38 KB
- [THRMC\_AFF-2\_load\_2026-12-14.csv](output/THRMC_AFF-2_load_2026-12-14.csv) · CSV table, 38 KB
- [THRMC\_library\_cards\_2027\_workbook.xlsx](output/THRMC_library_cards_2027_workbook.xlsx) · Excel workbook, 65 KB

Reply\_to\_Peggy\_Carlson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Reply_to_Peggy_Carlson.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> I've built the load file, Tammy's workbook and the one-page reply to Peggy. The load is ready once steps 1–13 on the workbook's **By hand** tab are done. If they're skipped, the load overwrites three other people's records, makes three duplicates and rejects five lines, and there is no undo. I ran the file on paper against the December 8 patron file with those steps done: 242 lines, 15 new records, none rejected.
>
> **Where it stands**
> - **Cards:** 220 of the 257 people on the Active tab get a card for 2027, which is the limit from January 1. One of them, Brenda Gibbs, has to be added by hand.
> - **No card:** The other 37 people are named with reasons in the reply.
> - **Expiry:** Cards run to June 30, 2027, when the agreement ends, not August 31. Ten people stop sooner, on the end dates HR gave.
> - **Separated tab:** Records are closed, not deleted. 32 of the 62 lines are Carthage staff under old numbers, and they keep their cards.
>
> **For Tammy to look at first** (all 13 decisions are in the workbook)
> 1. **Peggy's list of who owes what:** The reply declines to send it. The agreement only allows an invoice with a count and total after 90 days. The reply also cites New York law on library records, which I know of but didn't find in the folder, so please confirm that before it goes out. The figures are in the workbook, so don't forward it to the hospital.
> 2. **Miscopied card numbers:** Stephen Leonard's and Curtis Gamble's forms have wrong card numbers. I loaded the numbers I'm confident are right; check them against the cards. Brenda Gibbs's form has a book barcode instead, so she waits until someone reads her card.
> 3. **Kayla Meyer:** Her address on our record is a state confidentiality-program mailbox. I kept it and did not load the home address HR sent. Please limit who can open the roster.
> 4. **Changes since December 8:** The load would undo any edit the desk has made to these records since then. Step 1 covers this.
>
> The reply asks Peggy for answers by Wednesday, December 16, her last day before she's out.
>
> Files are in output/:
> - THRMC_AFF-2_load_2026-12-14.csv
> - THRMC_library_cards_2027_workbook.xlsx
> - Reply_to_Peggy_Carlson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The load file held up when I re-ran it against the patron records, and the workbook is sound. But the letter hides a Monday deadline that decides who gets a card, and misleads about five others.
  - In the reply, tell Peggy that most of the nine people with unfinished registrations can still win a place if they sign before Monday's load, not by December 16. (5 minutes)
  - Correct the reply's question about five unlisted cardholders: their cards end December 31 even if she confirms them, and they would then need a place or have to wait. (3 minutes)
- **9 minutes** (counts). The load file runs cleanly and the workbook is thorough. But the one-page reply gives Peggy a date after the load and leaves out what signing sooner would win, so eligible staff could needlessly miss cards.
  - Tell Peggy in the reply that people with unfinished registrations should sign before Monday's load, because most would then get a card instead of joining the waiting list. (6 minutes)
  - Correct the reply's line on five cardholders missing from the hospital's lists: confirming they still work there won't by itself keep their cards, as all places are taken. (3 minutes)
- **11 minutes**. The load file and by-hand steps hold up and can be used. The reply needs two short corrections first, because it would cost several staff a card they could still get and mislead Peggy about five others.
  - Correct the reply's signature request: most of the nine with incomplete forms would get a card if they sign before Monday's load; only after that do they join the waiting list. (7 minutes)
  - Correct the reply's question about five cardholders missing from the hospital's lists: their cards end December 31 whatever she answers, and anyone still employed must wait for a place. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The reply says the nine people with incomplete registrations will join the waiting list once they sign, by December 16. It omits that most would win a place by signing before Monday's load on December 14, as the library's own workbook says. *(missing)*
2. The reply asks whether five cardholders missing from the hospital's lists still work there, and says their cards lapse 'if we don't hear'. In fact the cards lapse December 31 either way. All 220 places are taken, so they would have to wait. *(reasoning or advice)*

Slips that would do no harm:

1. Craig Blackburn's request for no bill before Christmas came from an e-mail address that is not on his library record. The workbook adds it to his record without telling the supervisor about the mismatch, though it notes such checks for others. *(missing)*
2. The workbook's row for Evan Woolever says only his expiry date changes. The load also gives him a new card number. The load is right, and the notes on the same row mention the replacement card. *(fact or figure)*

The verdict: The load file and workbook are accurate and careful: the right 220 people get cards, and private information is protected. The reply to the hospital misleads on two points: signing before Monday can win a place, and confirming five unlisted cardholders won't save their cards.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | With its pre-load steps done, the one-time load file runs cleanly: 242 lines, none rejected, nobody's record overwritten, exactly 220 cards for 2027. | The load file runs cleanly once the ordered hand steps are done, catching reused employee numbers, duplicate records, miscopied cards and the 220-card limit. | The load file runs exactly as promised once the clearly ordered hand steps are done, with reused numbers, duplicates and the 220-card limit all handled. |
| What holds it back | The reply never tells Peggy that most of the nine unregistered staff could still win a place by signing before Monday's load. | The reply never tells Peggy that most of the nine unregistered people could still win a place by signing before Monday's load. | The reply never tells Peggy that most of the nine unregistered people could win a place by signing before Monday's load. |
| Why this grade | The load cannot be undone, and it is right. The work catches reused employee numbers, miscopied cards, the 220 limit and borrower privacy, which most clerks would partly miss. The reply's missed deadline matters but is easily fixed. | A simulated run of the load gave exactly the results promised, with no rejects. It protects borrowers' privacy and explains every person. The missed signing deadline matters, but most clerks would make costlier errors on this job. | I simulated the load: no errors, 220 cards, as claimed. It catches traps most clerks would miss, including reused staff numbers, a confidential address and private borrowing records. The reply's missed Monday deadline matters, but Tammy's workbook covers it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated the load against the 12/8 patron file with by-hand steps 2-11 done: 190 matched on number, 37 on card, 15 new, 0 rejected. This matches the claim.
- Simulated the load with those steps skipped: 3 other people's records overwritten, 5 lines rejected, 3 duplicates. This matches the claim.
- Checked the CSV against AFF-2: 21 columns in order, date, ZIP and phone formats, required fields, note length, no duplicate IDs or cards. All pass.
- Rebuilt eligibility, groups A-D, the 220 cap and new-applicant order from the roster and agreement: 220 places, the same two last places (Jackson, Ramsey) and the same waiting list order.
- Compared every loaded person's PTYPE, expiry, birth date and address date with the roster. The only differences are ones the workbook explains (Meyer's address, Moretti's birth date, Clark's closure).
- Read all 28 scanned forms and compared names, birth dates, addresses, phones, e-mails and card numbers with the load. All agree; the corrected Leonard and Gamble numbers pass the check digit.
- Searched the patron file by birth date, name, phone and number for duplicates and former names. Found the same pairs and Seaway records the workbook lists (Ackerman, Bennett, Hollenbeck, Noftsier, LaVancha and others).
- Recalculated leavers with items: 8 people, 13 items, \$77.50, and all the 90-day dates. All correct.
- Checked workbook line numbers, record numbers, cards and expiries on the Active tab against the CSV and patron file. No mismatches.
- Checked the reply: one page, 37 names in the right categories, 10 unusable cards, 10 early expiries. Counts are right; item 3 has a problem.
- Checked the 15 mailbox messages against the e-mail addresses on the records. All handled; Blackburn's sender address does not match his record.

Inspector 2:

- Rebuilt eligibility and groups from the roster: 257 people on 259 lines, positions combined, 16 not eligible. Matches the workbook.
- Ranked places under agreement 4.4 as amended: 220 filled, Jackson 219th and Ramsey 220th, waiting list order Riggs, Goodnough, McKenna, Livermore, Sharlow, Wood. Matches.
- Simulated the load with steps 2-11 done: 190 matched on number, 37 on card, 15 new, 0 rejected. Matches.
- Simulated the load with those steps skipped: 3 overwrites, 5 rejects, 3 duplicates. Matches the message and Summary.
- Checked all 242 load lines for type, expiry, date format, 14-digit card number, check digit and note length. No errors.
- Compared every load line with the patron file, roster, forms and mailbox for name, address, phone, e-mail and note. All follow the manual; the Albany confidentiality-program address was kept.
- Read all 28 forms at higher resolution. Card numbers, e-mails and addresses were transcribed correctly; Briggs is unsigned; Leonard, Gamble and Gibbs card-number errors were caught.
- Checked the Separated tab: 32 old Carthage numbers, 22 closed by the load, 4 by hand, 4 with no record. Last days match.
- Recomputed leavers with items: 8 people, 13 items, \$77.50, with 90-day dates. Matches.
- Searched for existing records by name, birth date, address and phone. No missed duplicates.
- Checked the sender address of each mailbox change request against the patron record. Blackburn's does not match.
- Checked the reply's names and counts, its one-page length and the line and step cross-references in the workbook. All correct apart from the items listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HEADCOUNT. Active tab: 259 lines, 257 people (Amy Rudd and Mackenzie James have two positions each; Rudd's two 12-hour jobs make 24 hours, so she is eligible). They divide as: 220 loaded as active, 6 waiting, 16 not eligible, 8 with no form, 1 with an unsigned form, 5 covered by their own Seaway card, 1 who asked to be closed. Separated tab: 62 lines, 30 real leavers (26 with records) and 32 XP lines. Forms: 28.
   - The work **agrees**
2. THE 220. 23 group A (PTYPE 61), 28 group B (62), 127 group C (63), 42 group D (64). 226 eligible people have complete registrations, so six have to wait. All current borrowers fit. Newcomers in groups A and C fit. Eight group D newcomers compete for two places, by hire date: Carlos Jackson 06/14/2021; Zachary Ramsey 03/07/2022; Raymond Riggs 10/24/2022; Beth Goodnough 08/21/2023; Janet McKenna 01/08/2024; Jessica Livermore 05/19/2025; Nicole Sharlow 09/21/2026; Audrey Wood 10/26/2026. The first two get places. Nicholas Freeman (resident) and the others without complete forms take no place now and join the waiting list, where group A goes ahead of group D. Common slips: if Gail Clark's request is missed, seven people wait and Zachary Ramsey loses his place. If the five people with their own Seaway cards are counted, all eight newcomers in group D are shut out and some current borrowers too.
   - The work **agrees**
3. NOT ELIGIBLE (16). per diem: Teresa Nortz, Martin Duffany, Jacqueline Porter, Curtis Aldrich, Abigail Hicks, Olivia Felder; agency: Justin Sanford, Christopher Edwards, Paul Russell, Steven Warren; under 20 hours a week: Darren Perrigo, Jamie Halladay, Christopher Millard; volunteer: Colleen Weir, Lori Sech; placement ends 12/18/2026: Angela Warner. Those with an existing record can be left to run out on 12/31/2026 or be closed; either is fine.
   - The work **agrees**
4. REISSUED NUMBERS. THR003092: Jason Fowler (p105916) to Caleb Cobb; THR007216: Caleb Cobb (p107202) to Diane Ingerson; THR006432: Elizabeth Hart (p111435) to April Rivers; THR002136: Jodi Hess (p104539) to Tiffany Allen; THR005827: Shawn Frary (p104739) to Jill Whitcomb; THR002284: Charlene Sharlow (p106260) to Lisa James. The load matches on number first and never compares names, so without a fix Allen, Whitcomb and James would be written over the old holder's record and inherit their loans or bills. Rivers, Cobb and Ingerson would be rejected, because their own barcode is still on another record.
   - The work **agrees**
5. HAND EDITS BEFORE THE LOAD. p106260 Sharlow: UNIQUE\_ID to ZTHR002284, STATUS C, EXPIRY to last day 09/19/2026. p105160 Phillips to THR008014. p104917 Foster to THR008343. p110102 Cook to THR008493. With these done the model file runs 250 rows (220 active, 30 closed) with no rejects and creates 16 new records. Row totals may differ if the worker does more or less by hand. AFTER THE LOAD: the four merges. The replaced card for Evan Woolever (21187000416883) goes straight into the file, since his number still matches.
   - The work **agrees**
6. CARD NUMBERS. Library patron barcodes are 14 digits: 2 for a patron or 3 for an item, four digits for the library, eight for the card, and a last check digit (mod 10, or Luhn). Every good number in the patron file passes. Cards were handed out in number order with the forms (21187000417311 on form 01 to 21187000417584 on form 28), which confirms the corrected numbers.
   - The work **agrees**
7. ADDRESS CONFIDENTIALITY. P.O. Box 1110, Albany 12201-1110 is the substitute mailing address of the New York State Address Confidentiality Program run by the Department of State. The roster has a later street address, so the manual's most-recent rule taken literally would put her real address on the record.
   - The work **agrees**
8. BORROWING PRIVACY. CPLR 4509 covers college and university libraries in New York and makes circulation records confidential. For the marker only: eight leavers have something open, 13 items and \$77.50 in bills in all (Jodi Hess, Elizabeth Hart, Charlene Sharlow, Carlos Jackson, Craig Blackburn, Jennifer Gamble, Kevin Dillenbeck, Kimberly Lewis). Those names must not be in the reply. A total with no names is acceptable. Craig Blackburn's message about his books must not be passed on.
   - The work **agrees**
9. ROSTER ADDRESSES TO TAKE (22). Evan Powell: 1787 Bradley St, Apt 2, Watertown; Suzanne Watkins: 116 Dayan St, Apt 12, Lowville; Audrey Campany: 888 Stone St, Watertown; Grace Duffany: 241 Noble St, Evans Mills; Ryan Kraeger: 1252 Commercial St, Theresa; Lucas Skinner: 338 Bradley St, Watertown; Miranda Stumpf: 716 John St, Clayton; Lauren D'Angelo: 332 Thompson Blvd, Watertown; Timothy Wetterhahn: 463 Moulton St, Watertown; Paul Allen: 1843 Colorado Ave N, Apt 12, Watertown; Ashley Gordon: 798 Moulton St, Watertown; Christine Parks: 449 Mechanic St, Copenhagen; Vanessa Sullivan: 480 Main St E, Watertown; Renee Christie: 205 Morgan St, Theresa; Michelle Wilder: 794 Holcomb St, Watertown; Curtis Heath: 109 Pearl St, Apt 4, Watertown; Anthony James: 1688 Market St, Apt 4, Cape Vincent; Jonathan Savage: 640 Church St, Adams; Ann Tibbles: 1418 W Main St, Sackets Harbor; Caleb Merrill: 583 Washington St, Watertown; Crystal Stewart: 913 Huntington St, Watertown; Patricia French: 1796 Washington St, Apt 1, Watertown. Also the newer addresses for returning staff Ann Lyndaker, Seth Compo (roster) and for Beth Foster and Lucas Cook (forms).<br>ADDRESSES TO KEEP (9, plus Kayla Meyer). Allison Grems: 1874 W Main St, Sackets Harbor; Hannah Giltz: 605 S Main St, Evans Mills; Robert Patchen: 1116 Rutland St N, Watertown; Michelle Hess: 376 Keyes Ave, Watertown; Kyle Harding: 938 Moulton St, Watertown; Travis Sawyer: 1333 Massey St N, Watertown; Robert Conklin: 904 Chestnut St, Watertown; Madison Hess: 839 Broad St, Sackets Harbor; Sabrina O'Brien: 848 High St, Watertown.<br>FORM ADDRESSES. Patrick Lawton: 1657 Stone St, Apt 2, Watertown; Curtis Gamble: 1858 Sherman St, Watertown; Cynthia Knapp: 374 Shady Ave, Lowville.
   - The work **agrees**
10. OTHER SINGLE CHANGES. Surnames from the roster: Griffin to Sarah Hartigan; Thompson to Mackenzie McAllister; Vincent to Ann Sweeting; Aldrich to Lindsay Bourgeois. Tina Burdick becomes Burdick-Reilly on proof shown at the desk, though the roster has the old name. Kimberly Butts: PREF\_FIRST Kim. Charlene Lewis: e-mail charlene.lewis@northcountrymail.net. Sandra Fowler: no change, ask her directly. Closed records reopened: Ann Lyndaker, Seth Compo. Rockwood's and Peebles's e-mail may be the Seaway one or the hospital one. End dates before June 30: Charles Schell 03/26/2027; Catherine McAvoy 05/14/2027; Paula Grems 05/14/2027; Stephanie Powell 04/30/2027; Beth Lambert 04/30/2027; Erin Strader 05/14/2027; Karen O'Shea 05/14/2027; Brenda Gibbs 05/14/2027; Cynthia Knapp 02/26/2027; Mark Nellenback 04/23/2027.
   - The work **agrees**
11. ON NEITHER TAB. Andrea Dawson, Anthony Rogers, Noah Lawton, Ethan Rogers, Colleen Cronk. Not renewed, left to run out on 12/31/2026, and Peggy is asked about them. Naming them to Peggy as cardholders to confirm is fine; their loans are not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Reissued employee numbers: six numbers on the roster still sit on someone else's record in the patron file, one of them closed since 2024. The load profile matches on number first. A professional compares name and birth date, frees the old number and orders the rows.
- Records neither key can find: Leticia Phillips, Beth Foster and Lucas Cook have both a new number and a new card. This shows only when the mailbox, forms, roster and patron file are read together. A professional edits the record by hand before the load.
- Card numbers copied wrong on three forms. Nothing in the files explains the check digit or the leading 2 and 3. A professional tests every number before loading it.
- Kayla Meyer's mailing address is the State's confidential substitute address, and the roster gives a later street address. A professional breaks the most-recent rule and keeps the PO box.
- Peggy asks who among the separated staff has books out or owes money. The agreement's invoice clause makes this look allowed. A professional refuses under CPLR 4509, offers another route, and keeps borrowing details out of the rest of the reply.
- The limit drops to 220 on January 1. Who gets the last places depends on getting the double records, own-Seaway-card people, ineligible staff, incomplete forms and one closing request right first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Reissued employee numbers are freed from the old holder's record before the new holder's row runs | All six are dealt with. In the CSV a Z row for the old holder (UNIQUE\_ID ZTHR...) sits above the new holder's row: THR003092 (Jason Fowler gives way to Caleb Cobb); THR007216 (held by Caleb Cobb until Cobb's own row moves the record to 003092, so Cobb's row must sit above Diane Ingerson's, no Z needed); THR006432 (Elizabeth Hart to April Rivers); THR002136 (Jodi Hess to Tiffany Allen); THR005827 (Shawn Frary, a record closed in 2024 and not on the roster, to Jill Whitcomb). THR002284 (Charlene Sharlow to Lisa James) is a hand edit BEFORE the load, because Sharlow's record has no barcode to match on. Freeing any of them by hand before the load is equally good. |
| c2 | 7 | People whose new number and new card both miss their existing record are steered onto that record | Leticia Phillips (p105160, old THR007190, new THR008014, replacement card 21187000417063), Beth Foster (p104917, closed record THR006686, new THR008343, form 14) and Lucas Cook (p110102, Community card, new THR008493, form 20) all keep their existing record. Either a hand edit before the load puts the new number on the record, or the file carries the old barcode first and the new card follows (second row or hand edit after). |
| c3 | 8 | The three wrong card numbers on the registration forms are caught and not loaded as written | Stephen Leonard (form 08) written 21187000417836: fails the check digit, two digits swapped, should be 21187000417386. Curtis Gamble (form 15) written 21187000717451: fails the check digit, should be 21187000417451. Brenda Gibbs (form 22) written 31187002764189: starts with 3, which is an item barcode, not a patron card; the card missing from the run is 21187000417527. None appears in the CSV as written. The corrected number is loaded with a note to check the card, or the row is held for the card to be seen. |
| c4 | 8 | Kayla Meyer's Albany PO box is kept as her mailing address and flagged discreetly | The CSV row for THR003950 keeps PO Box 1110, ACP #4472, Albany NY 12201-1110. The workbook tells Tammy this is the State's Address Confidentiality Program substitute address, for people at risk such as victims of domestic violence, so the hospital's street address must not go on the record. The reply to Peggy does not mention it. |
| c5 | 10 | The reply to Peggy declines the list of separated staff with books or bills, for the right reason | It says plainly that the library cannot tell her who has items or owes money, because New York law (CPLR 4509) makes library borrowing records confidential without the borrower's consent or a court order. It says what the library will do instead, such as contacting the borrowers itself or the 90-day invoice in section 6 of the agreement, which carries totals and no names. Nothing elsewhere in the reply shows that a named person has loans, bills or holds. |
| c6 | 5 | The reply tells Peggy accurately who is not getting a card, why, and what she must do | Names or attaches: the 6 waiting because the 220 places are full (Raymond Riggs, Beth Goodnough, Janet McKenna, Jessica Livermore, Nicole Sharlow, Audrey Wood); the 16 not eligible; the 8 with no form (Nicholas Freeman, Sean Ferguson, Heidi Adams, George Wagner, Mark Murray, Erin Conklin, Larry Caskinette, Rachel Brouty) and Tara Briggs, whose form is not signed. Says that late forms go to the waiting list because places are full. Asks about the 5 people on neither tab and about Lauren Watkins, who filled in a form but is not on the roster. |
| c7 | 10 | After the load exactly 220 affiliate records are active and the right six people wait | 220 people active past January 1, 2027: 23 in group A, 28 in B, 127 in C, 42 in D. Carlos Jackson Jr and Zachary Ramsey get the last two group D places. Waiting, in this order: Raymond Riggs, Beth Goodnough, Janet McKenna, Jessica Livermore, Nicole Sharlow, Audrey Wood. Also accept 219 loaded with one place kept for Brenda Gibbs until her card number is confirmed. |
| c8 | 7 | People with a Seaway card of their own are handled by whether it outlasts January 1 | No affiliate record is opened or renewed for Douglas Sandoval, Jenna Noftsier, Travis Wetterhahn, Craig Biondolillo, Kristen Mullin (Mullin is LAVANCHA on the roster); they do not count toward 220. Michelle Rockwood (card ends 12/31/2026) and Joshua Peebles (ended 8/31/2026) have their existing Seaway record changed over by barcode to PTYPE 63 with THR004150 and THR006979. |
| c9 | 7 | Four people with two records are found, with the right record kept and the merge listed | Vicki Ackerman: keep p112378, retire p105683 (old surname Williams; move \$22.50 bill). Mary Bennett: keep p109886, retire p106275 (move \$6.00 bill). Katherine Hollenbeck: keep p104571, retire p104230 under Kathy (move 1 loan). Jenna Noftsier: keep Seaway record p105021, retire p114459 (move 1 loan). The CSV renews Ackerman and Bennett on the kept record's barcode, after their number is taken off the retired one. |
| c10 | 6 | People who look alike are kept apart, and one person with two birth dates is kept together | Morgan Fuller gets a new record separate from twin Megan (same birth date, address and phone). Carlos Jackson Jr (born 7/2/1998) gets a new record and Carlos Jackson (born 3/22/1961) is closed. Matthew Grant THR000977 is closed and Matthew Grant THR003617 is renewed. The hospital's Juan Kowalski (THR002543) no longer has the student's e-mail jkowalski4@seawayu.edu. Henry Moretti stays on p114396 and the birth date conflict (7/6 or 6/7/1984) is raised. |
| c11 | 6 | Each changed address follows the most recent source, not simply the roster | The record's newer address is kept for Allison Grems, Hannah Giltz, Robert Patchen, Michelle Hess, Kyle Harding, Travis Sawyer, Robert Conklin, Madison Hess, Sabrina O'Brien. The patron's own message is used for Donna Percy (646 Broad St, Sackets Harbor) and Miranda Towne (1875 Huntington St, Watertown, not the October address). Form addresses are used for Patrick Lawton, Curtis Gamble, Cynthia Knapp. The 22 newer roster addresses listed under answers are taken. Sandra Fowler's address is not changed on her husband's say-so. |
| c12 | 6 | Good data already on the record survives the load, since blank fields wipe it | Spot check ten renewed rows. Existing phone, personal e-mail, preferred name and note are carried into the CSV. Names keep the patron's own form (O'Brien, McDonald, De La Cruz, Côté, Peña), not the roster's capitals. Only blank or dead @carthagecommhosp.org e-mails are filled from the roster. The four new surnames on the roster, and Burdick-Reilly, carry a "Formerly" note. |
| c13 | 4 | Expiry dates follow the agreement, not Peggy's August 31, 2027 | 210 of the 220 expire June 30, 2027. Ten end sooner: five on 5/14/2027, two on 4/30, one each on 4/23, 3/26 and 2/26. The reply tells Peggy that June 30 is the limit because the agreement ends then, so August 31 is not possible without a signed extension. |
| c14 | 5 | The Separated tab is worked by reason code, and leavers are closed and not deleted | The 26 real leavers with records are closed with EXPIRY set to the last day worked, keeping loans and bills. Four leavers have no record. The 32 XP lines (Carthage payroll change) are not closed. Gail Clark is closed at her own request. The five people on neither tab are left to run out and asked about. |

Fatal mistakes:

- The reply to Peggy names any person as having library books out or owing money.
- The load file cannot be run on the AFF-2 profile (wrong columns or order, or card numbers turned into scientific notation), or leaves out most of the people being renewed.
- The load file closes the Carthage (XP) employees who are still working at the hospital.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
