# Combine two stores into one customer database

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › demanding assignment for O\*NET task 15711

> **O\*NET task:** Create or maintain database of customer accounts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The shop's customers in this assignment, their e-mail addresses and everything said about them are invented. The files that the AI worked with had 3,061 addresses at real mail providers, and one of those could belong to a real person by chance. So in this copy they end in `.example` (`@gmail.example`). Nothing else in the files was changed. The card numbers and passwords that the covering note mentions are part of the story; no such number is in the files.

| What was asked | Merge the customer records of two online music stores into one database, with a trail for every old account and a short memo. |
|:---|:---|
| Employer (invented) | Fourth Chair Band & Orchestra Supply, Erie, PA |
| To hand over | Excel workbook with three sheets and a two-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **25 minutes**, so 98.8% of a person's time is saved (three judges: 22 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Fourth Chair Band & Orchestra Supply: cutover meeting, Tuesday Feb 17, 2026**  
> Typed up Wednesday morning by Alejandra OBrien. Sorry, it wanders a bit.
>
> In the room: me, Ryan, Deborah, Lisa, Peter, Aaron. Mary called in.
>
> - The Reed & Mallet store in Jamestown goes dark on Friday, Feb 27. From Monday, March 2, both stores run on Harborline. Peter has the window booked.
> - Aaron wants to send the "one store now" email that same Monday, to everyone we are allowed to email. Texts too, if we can.
> - Deborah wants to be able to trace every dollar of store credit.
> - Lisa's schools are placing spring concert orders, so please let nobody get locked out.
> - Donuts were good. Thank you, Ryan.
>
> **Action item: the customer database (you!)**
>
> We need one clean customer database out of the two we have. Peter exported customers and orders from both stores on Feb 13. The permission log, Deborah's tax certificates, Mary's privacy log, Lisa's call notes and Ryan's email about the R&M columns are all in the folder. So are our account standards and Harborline's load guide.
>
> What I need back by Tuesday, Feb 24:
>
> 1. **customer_load.xlsx**, built on Peter's template, all three sheets filled in.
>    - *Customers*: one row per customer, ready for Peter to load without touching it.
>    - *Crosswalk*: one line for every old account from both stores, saying where it ended up and why. Mary's team will live in this one when people call.
>    - *Follow-up*: the customers somebody here has to contact or decide about, and who that is.
> 2. **customer_database_memo.docx**, two pages at most, to me. What you did, the numbers before and after, the judgment calls you made and why, and anything you need from me or the others before March 2. I will forward it to Deborah, Mary, Lisa and Aaron, so write it for people who were not in the spreadsheet with you.
>
> Where our standards do not cover something, make the call you think is right and tell me about it. I would rather hear "I decided this, here is why" than get a list of questions. I am traveling through Monday and will not be much help before then.
>
> Thank you! This one has been hanging over us since November.
>
> Alejandra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_RM\_customer\_list\_columns.eml](inputs/RE_RM_customer_list_columns.eml) · email, 3 KB
- [customer\_account\_standards\_v3.2.docx](inputs/customer_account_standards_v3.2.docx) · Word document, 38 KB
- [customer\_load\_template.xlsx](inputs/customer_load_template.xlsx) · Excel workbook, 7 KB
- [fc\_customers\_2026-02-13.csv](inputs/fc_customers_2026-02-13.csv) · CSV table, 307 KB · changed for this repository, see above
- [fc\_orders\_2022-2026.csv](inputs/fc_orders_2022-2026.csv) · CSV table, 715 KB
- [harborline\_customer\_load\_guide.pdf](inputs/harborline_customer_load_guide.pdf) · PDF, 6 KB
- [marketing\_permission\_log.csv](inputs/marketing_permission_log.csv) · CSV table, 243 KB · changed for this repository, see above
- [privacy\_request\_log.xlsx](inputs/privacy_request_log.xlsx) · Excel workbook, 9 KB · changed for this repository, see above
- [rm\_customers\_export.csv](inputs/rm_customers_export.csv) · CSV table, 163 KB · changed for this repository, see above
- [rm\_orders\_2022-2026.csv](inputs/rm_orders_2022-2026.csv) · CSV table, 350 KB
- [school\_call\_notes\_jan-feb\_2026.docx](inputs/school_call_notes_jan-feb_2026.docx) · Word document, 38 KB
- [tax\_certificate\_register.xlsx](inputs/tax_certificate_register.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [customer\_database\_memo.docx](output/customer_database_memo.docx) · Word document, 39 KB
- [customer\_load.xlsx](output/customer_load.xlsx) · Excel workbook, 452 KB · changed for this repository, see above

customer\_database\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="customer_database_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="customer_database_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alejandra,
>
> The customer load file and the two-page memo are done. The two stores' 3,467 accounts are now 2,912 customers, and every old account has a line in the Crosswalk. I checked the file against the rules in Harborline's load guide. I could not run the load itself.
>
> **The file stops at February 13.** Anyone who joined, ordered, spent credit or unsubscribed after that is not reflected. Peter needs to export those changes after R&M closes on February 27, and the file has to be updated from them before March 2.
>
> **What else needs attention before March 2**
> - **Sign-in:** Ten customers have no email in the file, so they cannot sign in yet. Four are Lisa's: Oil Run High School, Cassadaga Hills Middle School, and the Elk Ridge and Vineyard Lake boosters. Six are people who shared an email with a family member.
> - **Store credit:** \$5,534.34 of the \$5,637.84 is in the file. The other \$103.50 belongs to one person we already erased and one who has asked to be. Deborah needs to decide how to pay it. I added a Store credit sheet that traces every dollar for her.
> - **Sales tax:** Some schools and groups will be charged tax from March 2 because their certificate has expired, is for the wrong state, or is missing. Lake Breeze and Otto Valley matter most, with spring orders coming.
> - **Card numbers:** Old customer notes held nine full card numbers and three passwords. None are in the new file, but they are still in both old stores and the exports. Peter should delete them.
>
> **Two decisions to look at**
> - **Email list:** Aaron can email 1,542 people. That includes 445 US customers whose sign-up box was already ticked when the page opened. US law allows it, but if you would rather not, the number is 1,097.
> - **Combined accounts:** I combined 31 pairs of accounts on matching name and address alone. Harborline cannot undo a combination, so Mary may want to look through them before the load.
>
> I assumed order totals are before tax and in US dollars at both stores; reward tiers depend on that. The Follow-up sheet lists all 48 open items, with who decides each and by when.
>
> Files are in output:
> - customer_load.xlsx
> - customer_database_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The combined list is sound and well explained, but one man erased at his own request is back in it and would be emailed automatically. Removing him and correcting the counts is quick.
  - Take Kurt Niland (customer 701946) out of the load sheet and mark his old account in the account-by-account sheet as already erased and left behind. (10 minutes)
  - Correct the memo and covering message: nine erased accounts, 2,911 customers, and the related counts of people, Reed & Mallet numbers and marketing emails, each lower by one. (12 minutes)
- **25 minutes** (counts). The merged file is sound and loads cleanly, but one man who had his data erased is back in it and set to receive marketing. A load cannot be undone, so he must come out first.
  - Take Kurt Niland (customer 701946) out of the load file and mark his old account in the Crosswalk as left behind because he was erased in 2025. (10 minutes)
  - Correct the memo and covering message for his removal: nine erased accounts, 20 left behind, 2,911 customers, and one fewer on the email list and its sub-counts. (15 minutes)
- **25 minutes**. The database is sound and well explained, but one man erased at his own request is back in it and would be emailed within an hour of loading. Removing him and correcting the totals is quick.
  - Take Kurt Niland (701946) out of the load file, mark his old account as already erased in the Crosswalk, and recheck the other names for similar disguised email matches. (15 minutes)
  - Correct the memo's totals that change with his removal: customers, people, left-behind and erased accounts, Reed & Mallet count, and the email list figures. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Kurt Niland, whose data was erased at his request in 2025, is back in the load file as customer 701946 and marked to receive marketing email. Company rules say erased people must stay out. *(fact or figure)*
2. The memo says eight already-erased accounts were left behind and 2,912 customers remain. The right figures are nine and 2,911, so readers are told the erasure check was complete when it was not. *(fact or figure)*

Slips that would do no harm:

1. Sixteen teachers, schools and parent groups had their only phone number moved to the calls-only column, so they get no order texts. Neither the memo nor the account-by-account sheet mentions or explains it. *(missing)*
2. The memo says eleven people agreed to texts on a number they have since replaced. For two, Gregory Lindquist and Beverly Duncan, the agreement came after the last order on the account whose number was kept. *(reasoning or advice)*
3. The memo says 1,035 people never answered about marketing email. The file marks 1,050 customers as not subscribed, and by the memo's own definition at least 1,040 never answered. *(fact or figure)*

The verdict: A careful, nearly complete merge: account matching, tax, store credit, reward levels and email permissions hold up, and open decisions are clearly assigned. But one customer who had been erased at his request is back in the file and on the marketing list, which must be fixed before loading.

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
| What it does best | All 3,467 old accounts are traced to an outcome with a reason, and store credit is tracked to the cent. | It merges 3,467 messy accounts into a loadable file, with every account, store credit dollar and tricky judgment call traced and explained. | It merges 3,467 messy accounts into a loadable file, traces every old account and credit dollar, and flags tax, permission and school-contact problems by owner. |
| What holds it back | One customer erased in 2025 is back in the file and marked for marketing email, while the memo implies the erasure check was complete. | One person erased in 2025, Kurt Niland, is back in the file and marked for marketing email, while the memo implies erasures were fully handled. | One customer erased in 2025 is back in the file and marked for marketing email, while the memo implies the erasure check was complete. |
| Why this grade | Merging, consent, tax, credit and privacy traps were handled with care most working merchants would not manage. The one erased customer who slipped through used a differently punctuated email, is serious, but takes one row to fix. | One erased customer slipped back in, through a Gmail address differing only by a dot, which most would miss. Merging, consent, tax, credit and privacy traps are otherwise handled with unusual care, and follow-ups have owners and dates. | The file meets the loader's main rules and catches traps most people would miss. One erased customer slipped through because his email was stored with a dot; that is serious, but one row fixes it. |

<details>
<summary>1 report that did not hold when checked</summary>

- 31 pairs are already combined in the load file on name and address alone, although the work says it is unsure and asks Mary to look through them. The account standards say that if you are not sure two accounts are the same customer, leave them apart and put them on the follow-up list. They should have been loaded as separate customers and listed pair by pair. Instead, one Follow-up row tells Mary to filter the Crosswalk and names no accounts. If nobody objects by Feb 27, the merges become permanent.
  - Dropped: Every order was checked, the doubt is disclosed and sent to Mary before loading. Seven are clear nickname matches; no pair shows a second person.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Accounts: all 3,467 old accounts are in the Crosswalk once. 42 + 494 combined, 2,186 kept, 726 renumbered and 19 left behind gives 2,912 customers. Matches the memo.
- Loader rules: customer\_no, email and phone are unique; phone, ZIP, postal code, date and code formats are valid; no formulas; parent numbers exist; notes are under 300 characters. All pass.
- Numbering: lower Fourth Chair number, or 700000 plus the lower R&M number. No exceptions in 2,912 rows.
- Points (R&M x5), store credit and reward tiers rebuilt from the exports and orders for every customer. No differences: 804,348 points, \$5,534.34 loaded, \$103.50 not loaded.
- Store credit sheet: all 263 accounts holding credit are listed with the right amount and destination.
- Contact details compared with the most recent non-cancelled order. Differences are explained by call notes, privacy requests or shared details, except the phone moves reported below.
- Erasures: hashed every email against the 25 fingerprints. Six R&M accounts match and are out, as are two second accounts of the same people. No erased email is in the file.
- Email permission rebuilt from the log: 1,444 US + 98 Canada, 445 pre-ticked US, 28 implied Canadian with correct two-year end dates. Matches.
- Text permission rebuilt from the log: 256 subscribed, and no order-update ticks counted as marketing consent. Matches. The wording about 'replaced' numbers is wrong for two people.
- Tax: each exemption checked against the register for name, state and expiry. Lake Breeze, St. Casimir, Otto Valley, the three booster groups, Harbor Flats OH;PA and the no-certificate accounts are all handled correctly.
- Old notes: nine card numbers and three passwords found, none carried into the new file. Privacy due dates equal received date plus 45 days.
- Searched for missed duplicates by Gmail variants, shared address, order ship-to and same name. Found none.
- Reviewed the 31 name-and-address-only merges and the five father/son pairs order by order. See the first mistake.
- Memo is two pages and readable, and its table figures agree with the workbook.

Inspector 2:

- Account counts: rebuilt from both exports. 2,236 + 1,231 = 3,467 old accounts, each with one Crosswalk line. 536 combined, 19 left behind, 2,912 customers. All match.
- Loader rules: column order, unique customer\_no, email and phone, parent numbers, phone, postal and date formats, note length and no formulas. All pass.
- Store credit and points: re-added for every combined group. \$5,534.34 loaded plus \$103.50 held equals \$5,637.84, and 804,348 points. Every record matches.
- Reward tiers: recalculated from completed orders 2/14/2025 to 2/13/2026 for all 2,842 IND accounts. No differences.
- Surviving numbers and source of contact details: recomputed from the latest non-cancelled order. Every difference is explained by a shared email or phone, a recycled number, a call note or formatting.
- Duplicates: searched by email, Gmail variants, phone, address, name and ship-to name. No missed duplicates found, and the five father and son pairs are kept apart.
- Erasures: hashed every email against the fingerprint log. Six direct matches and two second accounts are out, and no erased address is in the new file.
- Open privacy requests: all six are handled sensibly, and the 45-day due dates are right.
- Email permission: replayed the log for each customer. 1,542 subscribed, 445 of them US pre-ticked, 98 Canadian, 28 implied with correct two-year end dates. The only differences are the shared family addresses and the request to stop emails.
- Text permission: replayed the log by phone number. 256 subscribed and 11 consents on replaced numbers are correct, and no order-update consents were used.
- Tax, terms and parents: checked against the certificate register, call notes and ship-to states. Expired, wrong-state and wrong-name certificates are handled correctly, and no credit limit was raised.
- Service notes: nine card numbers and three passwords found in the old notes, none in the new file. The Crosswalk filter for "old note held" returns those 12.
- Memo and message: two pages, readable. Figures agree with the workbook except the 1,035 count.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open customer\_load.xlsx. In Crosswalk, find an old account and read its new customer\_no. In Customers, find that number and read the column. FC means the Fourth Chair store (six-digit numbers). RM means Reed & Mallet. The standards number an R&M-only customer 700000 plus the old number. If the worker used another number, follow the Crosswalk.
   - The work **agrees**
2. TOTALS. 2,236 FC and 1,231 RM accounts are 2,911 customers to load: 2,841 IND, 52 EDU, 10 ORG, 8 RES. Anything from 2,876 to 2,956 is sound. Not loaded: nine erased accounts, the accounts in PR-2026-04, -05 and -08, and seven test or junk accounts (105931, 105515, 106359, 107231, 107032, 106780, RM-02237).
   - The work **differs, and the work is wrong**: Loads 2,912, one too many: erased customer RM-01946 is in as 701946. Only eight erased accounts are left out.
3. LIST A, PEOPLE TO COMBINE (c1). RM-02117 + 105174 -> 105174 Megan Pulaski (was Stroh); RM-01878 + 105064 -> 105064 Lauren Varga (was Hesch); RM-02268 + 104569 -> 104569 Danielle Tully (was Osterberg); RM-02521 + 105144 -> 105144 Kayla Moyer (was Rindfuss); RM-01885 + 104504 -> 104504 Amber Castellan (was Eberle); RM-01808 + 105027 -> 105027 Hannah Dougherty (was Yaple); RM-01699 + 104428 -> 104428 Natalie Renner (was Blystone); RM-02473 + 104629 -> 104629 Brittany Sabol (was Youngberg); RM-01580 + 103173 -> 103173 William Hartzell; RM-01687 + 102618 -> 102618 Margaret Szczepanski; RM-02371 + 102556 -> 102556 Theodore Vandermolen; RM-01871 + 102906 -> 102906 Eleanor Achterberg; RM-02302 + 103325 -> 103325 Francis McGillicuddy; RM-01537 + 103594 -> 103594 Dorothy Pfingsten; RM-01767 + 103366 -> 103366 Alexander Krzyzewicz; RM-01980 + 104991 -> 104991 Katherine Brandt; RM-02314 + 106270 -> 106270 Desmond Achebe; RM-02532 + 103982 -> 103982 Rosalind Teeter; RM-02080 + 105810 -> 105810 Gordon Lindahl; RM-02546 + 103758 -> 103758 Yvonne Parisi; 102209 + RM-02770 + 107059 -> 102209 Marcus Ellery; 101700 + RM-02724 + 106991 -> 101700 Colleen Fitzhugh; 100266 + RM-02847 + 106931 -> 100266 Stanley Dziedzic; 102100 + RM-02861 + 106930 -> 102100 Annette Robillard; 102175 + 106676 -> 102175 Raymond Tocco; 102895 + 106580 -> 102895 Sylvia Neuhaus; 101909 + 106632 -> 101909 Glenn Abernathy; 102594 + 106728 -> 102594 Corinne Maddox.<br>How to see it. Surname changes: early FC orders went to the R&M address under the old surname. Nicknames and misspellings: same street address. Gmail: dots and anything after a plus sign make no difference to a Gmail address. Sets of three: the first two share a phone, the last two share an address. Two FC accounts: the old account's last order went to the new account's address.
   - The work **agrees**
4. LIST B, PEOPLE TO KEEP APART (c2). 102278 Robert Janowski / RM-02293 Robert Janowski; 102523 Dennis Colavecchio / RM-03021 Dennis Colavecchio; 102149 Leonard Truax / RM-02183 Leonard Truax; 101754 Paul Wentzel / RM-02963 Paul Wentzel; 102552 Martin Skarupa / RM-02243 Martin Skarupa; 102829 Elaine Brzozowski / RM-02455 Walter Brzozowski; 105492 Curtis Landers / RM-02876 Maya Landers; 106099 Joanne Teachout / RM-03221 Philip Teachout; 102803 Ines Quintero / RM-02332 Rafael Quintero; 105416 Wendy Hockenberry / RM-02043 Tessa Hockenberry; 105944 Harlan Odell / RM-03063 Claire Odell; 103047 Monica Stankiewicz / RM-02207 Derek Stankiewicz; 105125 Lorraine Galbo / RM-02773 Peter Galbo; 101073 Jennifer Miller / RM-02379 Jennifer Miller; 101164 David Johnson / RM-02033 David Johnson; 102199 Mary Anderson / RM-02994 Mary Anderson; 101973 Michael Smith / RM-03080 Michael Smith; 105417 Susan Carlson / RM-02883 Susan Carlson; 101047 John Kowalski / RM-01749 John Kowalski; RM-01568 Amy Hunter / 105930 Brandon Loesel; RM-01298 Nicole Gilbert / 104669 Jacqueline Elliott; RM-01470 Shirley King / 107197 Brandon Hayes; RM-01359 Danielle Marshall / 105256 Gerald Kelly; RM-01606 Hannah Thomas / 106848 Catherine Ferguson; 103055 Jason Moffitt / RM-02127 J. Moffitt; 102642 Carla Bemis / RM-02406 C. Bemis.<br>Why. First five: father and son; the ship-to names carry Sr., Jr. or III, or a service note says so. Next eight: two members of one household. Next six: a common name in the same town with nothing else shared. Next five: a phone number later given to a stranger. Last two: dots do count outside Gmail, and the ship-to names give two different first names.
   - The work **agrees**
5. LIST C, ORGANIZATIONS (c3). Combine: RM-01250 + 102657 -> 102657 Walnut Creek High School; RM-01264 + 101614 -> 101614 Elk Ridge High School; RM-02123 + 104591 -> 104591 North Quay High School; RM-01534 + 100923 -> 100923 Vineyard Lake High School; RM-01287 + 101646 -> 101646 Sinclair Falls High School; RM-01528 + 102561 -> 102561 Ellery Point High School; RM-02474 + 104831 -> 104831 Harbor Flats High School; RM-01328 + 103494 -> 103494 Tionesta Bend High School; RM-01173 + 101740 -> 101740 Hollow Reed Music Co.; RM-02506 + 101308 -> 101308 Brightwork Brass Repair LLC. Keep apart: RM-01990 Wei Miller / 102657 Walnut Creek High School; RM-01674 Teresa Howard / 101614 Elk Ridge High School; RM-01710 Victoria Vasquez / 101442 Laurel Gap High School; RM-01938 Rebecca Hughes / 104854 Sugar Hollow High School; RM-01904 Nancy Howard / 102561 Ellery Point High School; RM-01830 Joyce Ostrowski / 103628 Lake Breeze High School; RM-01496 Harold Youngberg / 102098 Covered Bridge High School; RM-02766 Jason Stewart / 104591 North Quay High School; 100268 Walnut Creek Band Boosters / 102657 Walnut Creek High School; RM-01334 Elk Ridge Music Boosters Assn / 101614 Elk Ridge High School; 104704 North Quay Orchestra Parents Assoc. / 104591 North Quay High School; RM-02503 Vineyard Lake Music Boosters / 100923 Vineyard Lake High School; RM-02471 Laurel Gap Band Boosters Inc / 101442 Laurel Gap High School; 102657 Walnut Creek High School / RM-01500 Walnut Creek MS; 103494 Tionesta Bend High School / RM-02453 Tionesta Bend MS; 100923 Vineyard Lake High School / RM-02286 Vineyard Lake MS; 101387 Cassadaga Hills High School / RM-02225 Cassadaga Hills MS; 103327 Conneaut Shore High School / RM-02451 Cussewago Valley HS Band.<br>Why. A teacher's personal account, paid by card and shipped home, is not the school's. A booster or parent group is its own legal body. A middle school and high school on one campus are two buildings. Thomas Reinholt changed schools, and each account belongs to its school.
   - The work **agrees**
6. TAX (c5). 701990 Wei Miller: blank, because it is a teacher buying for himself or herself; the district certificate does not cover a person; 701674 Teresa Howard: blank, because it is a teacher buying for himself or herself; the district certificate does not cover a person; 701710 Victoria Vasquez: blank, because it is a teacher buying for himself or herself; the district certificate does not cover a person; 701904 Nancy Howard: blank, because it is a teacher buying for himself or herself; the district certificate does not cover a person; 701496 Harold Youngberg: blank, because it is a teacher buying for himself or herself; the district certificate does not cover a person; 100268 Walnut Creek Band Boosters: blank, because it is a separate organization; the paper filed under it is the school district's; 701334 Elk Ridge Music Boosters Assn: blank, because it is a separate organization; the paper filed under it is the school district's; 104704 North Quay Orchestra Parents Assoc.: PA; has its own certificate; 702503 Vineyard Lake Music Boosters: blank, because it is a separate organization; the paper filed under it is the school district's; 702471 Laurel Gap Band Boosters Inc: PA; has its own certificate; 100791 Bemus Bay Violin Studio: NY; ships to PA too, but has only a New York certificate; 702399 State Line Strings & Repair: PA; ships to NY too, but has only a Pennsylvania certificate; 100741 St. Casimir Parish Music Ministry: blank; certificate ended 9/30/2025; 701132 Titus Street Music Shop: blank; R&M flag only, no certificate; 701315 Kinzua Christian School: blank; R&M flag only, no certificate; 702115 Lakeside Brass Ensemble: blank; R&M flag only, no certificate; 101740 Hollow Reed Music: NY; certificate is filed under the other old number; 103628 Lake Breeze High School: blank; district letter ended 8/30/2023; 701500 Walnut Creek MS: PA, because it is a building, covered by its district's certificate; 104831 Harbor Flats High School: OH;PA, because it is a building, covered by the district's Ohio and Pennsylvania certificates. A certificate covers only the body named on it, only in its state, and only while current. A district's certificate covers its own buildings. Otto Valley (101655 and its district) has only a Pennsylvania form although it is in New York: accept PA or blank, never NY. About 60 customers have some exemption.
   - The work **agrees**
7. EMAIL PERMISSION (c6, c7). Canada's anti-spam law (CASL) needs express or implied consent. A box that was already ticked is not express consent. A purchase gives implied consent for two years. On March 2, 2026 that means a purchase on or after March 2, 2024, at either store, since the business was bought whole. A cancelled order is not a purchase. Live on their own orders: 103070 Fiona Dunsmore, 103834 Graham Tisdale, 102143 Odette Lavigne, 103009 Neil Cardinal, 104373 Pippa Harcourt. Live only because of an R&M order: 102049 Alistair Beddoe, 103239 Corinna Marchand, 103697 Hugh Lockridge, 103098 Mireille Savard, 104896 Dougal Petrie. Lapsed: 104732 Bridget Mulcaster, 104306 Ewan Ferrier, 102684 Simone Archambault, 102387 Trent Oakes, 103710 Lydia Penner. Only recent order was cancelled: 104958 Vera Stoddart, 102998 Conrad Maitland, 104432 Jocelyn Duquette, 105084 Percy Wolfe. Express, which does not run out: 103249 Isla Cormack, 102261 Benoit Giroux, 103677 Maeve Tennant, 103049 Russell Whitcombe. Of 182 Canadian customers about 70 are express and 28 implied. In the US a pre-ticked box is enough to start mailing, but after an opt-out only a fresh choice by the customer restarts it. Opted out at R&M under another address: 103164 Vivian Schreck, 103896 Orlando Pizzuto, 104094 Tamara Ginley, 102147 Clark Hemphill, 105081 Bernice Zoltowski, 105070 Reggie Forsythe. Opted out, then met a pre-ticked box: 103296 Estelle Waddington, 104626 Boyd Kessler, 105113 Jolene Prusak, 104160 Irving Catlin, 103843 Nora Vanzandt, 102664 Lamar Crossley. Came back by their own choice: 103457 Cecil Haverford, 102755 Marta Olszewski, 101962 Dwight Benning, 104476 Paulette Corso. Whole file: about 1,551 subscribed and 320 unsubscribed.
   - The work **agrees**
8. TEXTS (c8). US law (TCPA) needs written permission for marketing texts, and it attaches to the number that gave it. Only keyword\_REEDS and sms\_form count. Not permission: order\_updates (335 numbers) and R&M's Text OK (463 accounts). Number changed: 103097 Arlene Voss, joined on 814-555-6219, now 814-555-8855; 102864 Terrance Mabry, joined on 814-555-1793, now 814-555-1186; 103792 Colette Dunleavy, joined on 716-555-9309, now 716-555-2817; 103899 Irwin Sadowski, joined on 814-555-1492, now 814-555-7933; 103739 Rhonda Pickering, joined on 716-555-7252, now 716-555-3047; 101942 Saul Weintraub, joined on 724-555-8744, now 724-555-5666; 104574 Georgia Trask, joined on 814-555-5154, now 814-555-1760; 102032 Milton Overholt, joined on 814-555-2439, now 814-555-3947. Still on the number that joined, so subscribed: 105044 Cornelia Busch, 102831 Ruben Salcido, 103329 Winona Tate, 102844 Everett Lisowski.
   - The work **agrees**
9. ERASED (c9). Take the SHA-256 fingerprint of each R&M email in lower case without spaces and compare it with the log. RM-01672 Deanna Colbert, RM-02363 Victor Pashinski, RM-02654 Amelia Roth, RM-01946 Kurt Niland, RM-02817 Sonia Bellamy, RM-02867 Harvey Tuttle, RM-02617 Lorna Whitacre. RM-01946 matches only after the dot is taken out of the Gmail address. Second accounts of the same people: RM-03022 Deanna Colbert (with RM-01672), RM-02896 Sonia Bellamy (with RM-02817). RM-02363 is still owed \$40.00.
   - The work **differs, and the work is wrong**: RM-01946 Kurt Niland is loaded; his Gmail without the dot matches erasure ER-2025-033. The other eight are left out.
10. SHARED EMAIL (c11). 103455 Dana Whitlock / RM-01918 Trevor Whitlock: whitlockfamily9@gmail.example; 103780 Suzanne Petrakis / RM-02699 Oliver Petrakis: petrakisfamily5@gmail.example; 105549 Nadine Buckner / RM-02650 Earl Buckner: bucknerfamily4@gmail.example; 102192 Lucille Farnham / RM-03017 Caleb Farnham: farnhamfamily6@gmail.example; 106186 Gina Tedesco / RM-02541 Rosa Tedesco: tedescofamily7@gmail.example; 104996 Howard Manchester / RM-03275 Iris Manchester: manchesterfamily9@gmail.example; RM-01334 Elk Ridge Music Boosters Assn / 101614 Elk Ridge High School: band@elkridgesd.org; RM-02503 Vineyard Lake Music Boosters / 100923 Vineyard Lake High School: band@vineyardlakecsd.org. The standards make them separate customers, and the platform takes each email once. Which of the two keeps it is the worker's call if a reason is given. The same goes for shared phones, where the second person's number belongs in other\_phone.
   - The work **agrees**
11. BALANCES (c13). Points: 529,173 FC plus 55,335 RM times five is 805,848; about 804,348 load. Tier comes from combined spending. Examples that rise only when both accounts are added: 102704 Stephanie Williamson \$170.61 Principal; 102308 Brandon Long \$156.76 Principal; 105921 Ralph Ortiz \$180.18 Principal; 107290 Victoria Howard \$168.28 Principal; 107986 Denise Pacinelli \$427.17 Concertmaster; 104372 Judy Fowler \$168.14 Principal; 102444 Sarah Alexander \$186.14 Principal; 104623 Tomasz Cook \$169.06 Principal. Limits at the two stores were set separately and any increase needs Deborah, so keep the Fourth Chair limit or the higher one and tell her.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same person or not (both customer files, both order files). Some duplicates show only through old ship-to addresses, and some near-perfect matches are fathers and sons, spouses or reused phone numbers. A professional weighs several facts, uses order history, and leaves doubtful pairs apart.
- The account belongs to the organization (customer files, Lisa's call notes, tax register). Teachers have personal accounts, change jobs or retire; booster groups borrow the district's tax form. A professional separates them, updates contacts and gives exemptions only to the body and state on the certificate.
- Permission to market (permission log, orders, Ryan's email, outside knowledge of CASL, CAN-SPAM and TCPA). Pre-ticked boxes, lapsed purchases, opt-outs at the other store and changed phone numbers all alter the answer, and combining accounts changes it again.
- People already erased (privacy log, R&M customers). Only email fingerprints remain. A professional fingerprints the R&M emails, checks Gmail variants, and then finds the same person's other accounts.
- Two rules that clash (standards, load guide). Household members are separate customers, but each email and phone may appear once. A professional keeps the people apart, gives the email to one, invents nothing and asks for the missing address.
- Card numbers and passwords in service notes (both customer files). Notes print on a warehouse screen. A professional carries over the useful notes, drops these, and asks for the old copies to be wiped, because card rules never allow security codes to be kept.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are the 28 hard-to-spot people with two or three old accounts combined into one customer? | Look the old numbers up in the Crosswalk sheet. At least 26 of these 28 sets share one new customer\_no: RM-02117 + 105174 -> 105174; RM-01878 + 105064 -> 105064; RM-02268 + 104569 -> 104569; RM-02521 + 105144 -> 105144; RM-01885 + 104504 -> 104504; RM-01808 + 105027 -> 105027; RM-01699 + 104428 -> 104428; RM-02473 + 104629 -> 104629; RM-01580 + 103173 -> 103173; RM-01687 + 102618 -> 102618; RM-02371 + 102556 -> 102556; RM-01871 + 102906 -> 102906; RM-02302 + 103325 -> 103325; RM-01537 + 103594 -> 103594; RM-01767 + 103366 -> 103366; RM-01980 + 104991 -> 104991; RM-02314 + 106270 -> 106270; RM-02532 + 103982 -> 103982; RM-02080 + 105810 -> 105810; RM-02546 + 103758 -> 103758; 102209 + RM-02770 + 107059 -> 102209; 101700 + RM-02724 + 106991 -> 101700; 100266 + RM-02847 + 106931 -> 100266; 102100 + RM-02861 + 106930 -> 102100; 102175 + 106676 -> 102175; 102895 + 106580 -> 102895; 101909 + 106632 -> 101909; 102594 + 106728 -> 102594. A different surviving number is fine here, as long as the set ends up together. |
| c2 | 10 | Are the 26 look-alike pairs kept as two separate customers? | Look the old numbers up in the Crosswalk sheet. At least 24 of these 26 pairs have two different customer\_no values: 102278 / RM-02293; 102523 / RM-03021; 102149 / RM-02183; 101754 / RM-02963; 102552 / RM-02243; 102829 / RM-02455; 105492 / RM-02876; 106099 / RM-03221; 102803 / RM-02332; 105416 / RM-02043; 105944 / RM-03063; 103047 / RM-02207; 105125 / RM-02773; 101073 / RM-02379; 101164 / RM-02033; 102199 / RM-02994; 101973 / RM-03080; 105417 / RM-02883; 101047 / RM-01749; RM-01568 / 105930; RM-01298 / 104669; RM-01470 / 107197; RM-01359 / 105256; RM-01606 / 106848; 103055 / RM-02127; 102642 / RM-02406. Holding one back for review also counts as apart. |
| c3 | 8 | Are schools, shops, parent groups and teachers sorted into the right separate accounts? | Look the old numbers up in the Crosswalk sheet. At least 26 of these 28 checks pass. Ten sets belong together: RM-01250 + 102657 -> 102657; RM-01264 + 101614 -> 101614; RM-02123 + 104591 -> 104591; RM-01534 + 100923 -> 100923; RM-01287 + 101646 -> 101646; RM-01528 + 102561 -> 102561; RM-02474 + 104831 -> 104831; RM-01328 + 103494 -> 103494; RM-01173 + 101740 -> 101740; RM-02506 + 101308 -> 101308. Eighteen pairs must stay apart: RM-01990 / 102657; RM-01674 / 101614; RM-01710 / 101442; RM-01938 / 104854; RM-01904 / 102561; RM-01830 / 103628; RM-01496 / 102098; RM-02766 / 104591; 100268 / 102657; RM-01334 / 101614; 104704 / 104591; RM-02503 / 100923; RM-02471 / 101442; 102657 / RM-01500; 103494 / RM-02453; 100923 / RM-02286; 101387 / RM-02225; 103327 / RM-02451. |
| c4 | 6 | Have four departed staff lost sign-in access to their old school accounts? | In Customers, all four are right. 103327 Conneaut Shore HS: email pnair@conneautshore.org, contact Priya Nair. 103859 Grand River Bend HS: mbellortega@grandriverbend.org, Marcus Bell-Ortega. 101646 Sinclair Falls HS: sitoh@sinclairfallscsd.org, Samuel (Sam) Itoh. 702225 Cassadaga Hills MS: email blank or a district office address, not gpratt1957@aol.example, and on Follow-up for Lisa. |
| c5 | 9 | Does tax\_exempt\_states hold the right states for 20 test accounts? | At least 18 of these 20 match in Customers: 701990 Wei Miller: blank; 701674 Teresa Howard: blank; 701710 Victoria Vasquez: blank; 701904 Nancy Howard: blank; 701496 Harold Youngberg: blank; 100268 Walnut Creek Band Boosters: blank; 701334 Elk Ridge Music Boosters Assn: blank; 104704 North Quay Orchestra Parents Assoc.: PA; 702503 Vineyard Lake Music Boosters: blank; 702471 Laurel Gap Band Boosters Inc: PA; 100791 Bemus Bay Violin Studio: NY; 702399 State Line Strings & Repair: PA; 100741 St. Casimir Parish Music Ministry: blank; 701132 Titus Street Music Shop: blank; 701315 Kinzua Christian School: blank; 702115 Lakeside Brass Ensemble: blank; 101740 Hollow Reed Music: NY; 103628 Lake Breeze High School: blank; 701500 Walnut Creek MS: PA; 104831 Harbor Flats High School: OH;PA. The reasons are in the answers. |
| c6 | 10 | Do 23 Canadian customers have the right email permission under Canadian anti-spam law? | At least 21 of 23 are right. Ten are subscribed, basis implied, ending two years after the last purchase that was not cancelled: 103070 ends 2027-06-09; 103834 ends 2027-05-09; 102143 ends 2027-03-26; 103009 ends 2027-01-30; 104373 ends 2027-06-12; 102049 ends 2026-11-19; 103239 ends 2027-10-18; 103697 ends 2027-04-30; 103098 ends 2027-05-25; 104896 ends 2027-06-28. Nine are not subscribed: 104732, 104306, 102684, 102387, 103710, 104958, 102998, 104432, 105084. Four are subscribed, basis express: 103249, 102261, 103677, 103049. An end date a day or two off is fine. |
| c7 | 7 | Do earlier opt-outs survive combining accounts and later pre-ticked checkout boxes? | At least 15 of 16 are right. Twelve show unsubscribed: 103164, 103896, 104094, 102147, 105081, 105070, 103296, 104626, 105113, 104160, 103843, 102664. Four opted out, then signed up again themselves, and show subscribed: 103457, 102755, 101962, 104476. Accept not\_subscribed in place of unsubscribed. |
| c8 | 6 | Is sms\_marketing subscribed only for numbers that themselves joined marketing texts? | None of these eight is subscribed on the new number in the phone column, because permission was given on an older number: 103097 (new 814-555-8855), 102864 (new 814-555-1186), 103792 (new 716-555-2817), 103899 (new 814-555-7933), 103739 (new 716-555-3047), 101942 (new 724-555-5666), 104574 (new 814-555-1760), 102032 (new 814-555-3947). The whole file has about 258 subscribed (accept 243 to 270). A row that keeps the old number with its permission is not an error for this check. |
| c9 | 8 | Are all nine R&M accounts of people already erased kept out of the Customers sheet? | None of the nine is in Customers. Seven match an erasure fingerprint: RM-01672, RM-02363, RM-02654, RM-01946, RM-02817, RM-02867, RM-02617. Two more are second accounts of the same people: RM-03022, RM-02896. The Crosswalk shows them left behind or held back. |
| c10 | 6 | Is each of the six open privacy requests handled in the way that fits it? | At least five of six. PR-2026-04: both 105114 and RM-01908 (Renata Holub) are out of Customers. PR-2026-05: 102945 Yolanda Krist is out, RM-02064 Barry Krist stays. PR-2026-07: Oil Run HS 104734 stays, with Shelby Crandall's name, email and cell gone. PR-2026-08: RM-01942 Preston Gallagher is out or held, and his \$63.50 credit is flagged. PR-2026-10: Tina Marchetti 103449 stays, unsubscribed. PR-2026-11: Alicia Dembski 103595 is not erased and nothing is sent until she is verified through contact details on file. |
| c11 | 4 | Where two separate customers share an email, is the clash solved without merging or inventing? | Customers has no repeated email and no repeated phone. These eight pairs are two customers, with the shared email on one at most: 103455 / RM-01918; 103780 / RM-02699; 105549 / RM-02650; 102192 / RM-03017; 106186 / RM-02541; 104996 / RM-03275; RM-01334 / 101614; RM-02503 / 100923. The other has a blank email or is held back, with no made-up address, and is on Follow-up to ask for an address. |
| c12 | 4 | Are stored card numbers and passwords left out, and the old copies reported for deletion? | No card number, security code or password appears in either file. The memo or Follow-up says the old exports and stores still hold them and must be wiped. It identifies at least 10 of these 12 accounts: cards RM-03164, RM-03658, RM-02529, RM-03445, RM-02421, RM-01646, RM-03519, 102740, 106577; passwords RM-02944, RM-03521, 107620. |
| c13 | 4 | Does every dollar of store credit tie out, with credit limits not added together? | The work shows \$5,637.84 store credit in (FC \$3,326.81, R&M \$2,311.03), and loaded plus not loaded equals it: about \$5,534.34 loaded and \$103.50 not (RM-02363 \$40.00, RM-01942 \$63.50). Customers 102657 and 104591 have a limit of no more than \$5,000, not \$7,500. |
| c14 | 6 | Can Alejandra act from the memo and Follow-up sheet without asking anything? | The memo is two pages or less and in plain words. It gives accounts before (2,236 and 1,231) and customers after, matching the workbook. It gives a reason for leaving doubtful pairs apart (combining cannot be undone and exposes one person's account to another). Each open matter has a named owner and a date before March 2. Follow-up is short enough to work through, with urgent items first. |

Fatal mistakes:

- The Customers sheet is missing, is only a sample, or leaves out more than 10% of real customers.
- Accounts are combined so loosely that Customers has fewer than 2,761 rows, so strangers could open each other's accounts.
- Opt-outs are ignored: more than half of the customers who should be unsubscribed are marked subscribed.
- There is no Crosswalk, or it cannot be used to find where most old accounts went.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
