# Build one client database from two practices

[All jobs](../../../README.md) › [Management](../../README.md) › [Spa Managers](../README.md) › demanding assignment for O\*NET task 17617

> **O\*NET task:** Maintain client databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge a Chicago bathhouse's client records with those of a practice it is buying, settle consent, safety and prepaid balances, and report to the owner. |
|:---|:---|
| Employer (invented) | Balmoral Soaking House LLC, Chicago, IL |
| To hand over | Import-ready CSV, four-sheet Excel workbook and two-page Word memo |
| Time a person needs from scratch | **35 hours** (three estimates: 35, 35, 40) |
| Left for a person after the AI | **30 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Katherine Haddad <khaddad@balmoralsoakinghouse.com>  
> **To:** Jacqueline Daniels <jdaniels@balmoralsoakinghouse.com>  
> **Date:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** One client database for January
>
> Dear Jacqueline,
>
> We take over Joyce Williams's practice, Winnemac Massage & Skin, at the end of the month, and we move to Harborlight in the same week. I would like us to open in January with a single client database covering her clients and ours. Please prepare it from the attached files, as they stood on December 11.
>
> I should be grateful to have the following by noon on Friday, December 18:
>
> 1. **clients_import.csv**, ready to load under the Harborlight import guide.
> 2. **One Excel workbook** with four sheets:
>    - every old client number, ours and Joyce's, against its new client_ref;
>    - any records you could not settle as one person or two, with the question that would settle each;
>    - the clients booked from January 5 to 24 whom we should speak with before they come in, in date order, with the reason for each and what should happen to the booking until then;
>    - the statement of prepaid series and certificates under Section 4.3 of the purchase agreement, itemized and totalled, in a form I can send to Joyce.
> 3. **A memorandum to me in Word**, no longer than two pages. Please tell me how many clients we have, how many we may email and how many we may text about the January opening, and what the prepaid statement comes to against Joyce's estimate. Please also set out the decisions you made that I ought to know about, and anything that needs my decision, with your recommendation.
>
> I will certify the texting column to Harborlight in my own name, so I must be able to rely on it. Abebe and Ruth will work from the treatment alerts from the first morning, and they will not have the old cards in front of them.
>
> Thank you for taking this on at a busy time.
>
> Yours sincerely,
>
> Katherine Haddad  
> Owner, Balmoral Soaking House

Files that came with it ([all of them as text](inputs-as-text.md)):

- [asset\_purchase\_agreement\_extract.pdf](inputs/asset_purchase_agreement_extract.pdf) · PDF, 6 KB
- [balmoral\_clients\_2026-12-11.csv](inputs/balmoral_clients_2026-12-11.csv) · CSV table, 66 KB
- [balmoral\_email\_list\_2026-12-11.csv](inputs/balmoral_email_list_2026-12-11.csv) · CSV table, 23 KB
- [balmoral\_text\_replies\_2024-2026.csv](inputs/balmoral_text_replies_2024-2026.csv) · CSV table, 7 KB
- [balmoral\_visits\_2024-2026.csv](inputs/balmoral_visits_2024-2026.csv) · CSV table, 86 KB
- [front\_desk\_log\_q4\_2026.docx](inputs/front_desk_log_q4_2026.docx) · Word document, 38 KB
- [harborlight\_import\_guide.pdf](inputs/harborlight_import_guide.pdf) · PDF, 6 KB
- [january\_bookings.csv](inputs/january_bookings.csv) · CSV table, 8 KB
- [joyce\_williams\_client\_book\_2026-12-07.eml](inputs/joyce_williams_client_book_2026-12-07.eml) · email, 2 KB
- [service\_menu\_2027\_staff\_copy.docx](inputs/service_menu_2027_staff_copy.docx) · Word document, 37 KB
- [winnemac\_client\_book.xlsx](inputs/winnemac_client_book.xlsx) · Excel workbook, 90 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [clients\_import.csv](output/clients_import.csv) · CSV table, 76 KB
- [harborlight\_client\_workbook.xlsx](output/harborlight_client_workbook.xlsx) · Excel workbook, 59 KB
- [memo\_client\_database.docx](output/memo_client_database.docx) · Word document, 39 KB
- [Prepaid\_statement\_for\_Joyce\_Williams.pdf](output/Prepaid_statement_for_Joyce_Williams.pdf) · PDF, 38 KB

Prepaid\_statement\_for\_Joyce\_Williams.pdf (the first 1 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Prepaid_statement_for_Joyce_Williams.pdf, page 1" width="420"></a>

memo\_client\_database.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo_client_database.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Katherine,
>
> The client file, the workbook and the two-page memorandum are ready. I checked the file against the Harborlight guide's format rules, and it should load on Monday, December 21.
>
> | Your question | Answer |
> |---|---|
> | Clients | 580, from 708 old client numbers |
> | May email | 321 (237 signed up with us, 84 only with Joyce's newsletter) |
> | May text | 150 |
> | Prepaid statement | \$13,390, against Joyce's estimate of \$11,880 |
>
> **Please act on these first:**
>
> 1. **The prepaid statement.** It must reach Joyce by 5:00 p.m. on Wednesday, December 23, to take \$1,510 off the price. The whole reduction rests on certificates she marked Expired. My understanding is that Illinois law keeps them good for five years, but I could not look the law up here. Please have Bruce Yoshida confirm it before you sign. If he disagrees, there is no reduction, so do not send the statement.
> 2. **The texting column.** None of the 150 rests on Joyce's form, which promised reminders only. I set 23 clients who consented only verbally to N. Our export does not show the wording clients agreed to, so please read our checkbox and paper form before you certify.
> 3. **Sixteen January bookings need a conversation first.** The earliest is Lauren Petrakis on January 6. She takes a blood thinner for life and is booked for deep tissue.
> 4. **Craig Dunleavy.** He exposed himself to Joyce in August and is booked with Abebe on January 16. I recommend that you cancel it yourself.
> 5. **Theodora Vance.** She wrote in October asking us to delete everything we hold on her. I left her out of the file and the count until you decide.
> 6. **Loading Joyce's records on December 21.** That is ten days before we own them. Please ask Bruce whether the agreement allows it.
>
> Five possible duplicates are still unsettled and are loaded as separate records. If all five prove to be the same person, the count falls to 575.
>
> I added the statement as a separate PDF. Please send Joyce only that, because the workbook holds clients' health details. I dated the memorandum December 18, the day you asked for it.
>
> Files are in output/:
> - clients_import.csv
> - harborlight_client_workbook.xlsx
> - memo_client_database.docx
> - Prepaid_statement_for_Joyce_Williams.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The texting list, health alerts, January calls and prepaid statement hold up against the records. The wrong side-figures and the 33 unmentioned newsletter addresses, which match no client, would not change what the owner does.
- **Nothing** (the middle answer). The client file fits the loading rules, and the texting list, health alerts, January calls and \$13,390 statement hold up. The known slips are small side figures and one unmentioned group of newsletter addresses; none changes her decisions.
- **Nothing**. The client file fits the import rules, the health alerts and January calls are sound, and the statement adds up. The wrong side-figures and unmentioned newsletter sign-ups change no total, price or booking.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Pull the 33 unmatched sign-ups from both newsletter lists, then state in the memo and message that they are outside the 321, with a recommendation for the owner to decide.
- **30 minutes** (counts). Recheck both newsletter lists against the client records, then tell the owner in the memo and message about the 33 unmatched sign-ups, with a recommendation for her decision.
- **30 minutes**. Recheck both newsletter lists against the client records, then tell the owner in the memo and covering message about the 33 unmatched sign-ups, with a recommendation for her to decide.

### Confirmed mistakes

Mistakes that matter:

1. The memo says 321 people may be emailed but never mentions 33 more live newsletter sign-ups (22 on the spa's own list, 11 on Joyce's) that match no client record. The owner should have been told they were left out and asked what to do. *(missing)*

Slips that would do no harm:

1. The memo says the prepaid total would be \$10,975 without Illinois's five-year rule. Four certificates marked Open also pass their one-year date before closing, so it would be \$10,650. The conclusion, no price cut without the rule, still holds. *(fact or figure)*
2. The memo and message say 84 of the people who may be emailed signed up only with Joyce's newsletter. Six of them are also subscribed to the spa's own list at another address, so the true figure is 78. The 321 total is unaffected. *(fact or figure)*
3. The workbook, memo and message say 708 old client numbers became 580 records. Only 706 did; the two numbers for Theodora Vance, who asked to be deleted, were held out, as the work explains elsewhere. *(wording)*

The verdict: Strong, dependable work: the client matching, texting list, health alerts, January call list and \$13,390 prepaid statement all check out against the records. Its main gap is not telling the owner that 33 newsletter subscribers were left out; the other errors are small.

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
| What it does best | It catches the hidden dangers in January's bookings and tells staff exactly what to do with each one, without needing the old cards. | It finds the dangerous January bookings buried in Joyce's private notes and says exactly what to do with each one. | It catches the dangerous January bookings and gives a texting list the owner can certify, with every exclusion counted and explained. |
| What holds it back | It never tells the owner that 33 live newsletter sign-ups matched no client and were left out of the email count. | It never tells the owner that 33 live newsletter sign-ups matched no client and were left out of the email count. | It never tells the owner that 33 live newsletter sign-ups matched no client and were left out of the email count. |
| Why this grade | The file is ready to load, the texting list is cautious enough to certify, and health risks and the \$1,510 price reduction are well handled. The unmentioned sign-ups and small count slips barely affect its use. | The file meets the import rules, the texting list is cautious and explained, and client safety risks are caught. The price claim is itemized and its legal basis flagged. The omitted newsletter names and small miscounts change no main answer. | Everything asked for is there and usable. It finds hidden health risks, true duplicates, the expired-certificate claim and the deletion request, which most managers would partly miss. The unreported newsletter sign-ups and small miscounts change no main result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Import file format against guide v4.2: 23 headings in order, 580 rows, no duplicate emails, formats and lengths valid, every household and guardian reference resolves. Passed.
- Old-to-new list: all 708 old numbers are present. No merged pair overlaps in time, and no missed joins were found. Passed.
- Status, last visit, total visits, soak passes, series sessions and certificate balances rebuilt from the inputs for all 580 records. All match, apart from the deliberate Deceased and Restricted records.
- Texting column rebuilt from 201 consents, the text replies and the desk log: 150 Y, and the breakdown of the 51 left out (23/23/2/2/1) agrees.
- Email column rebuilt from both lists and the desk log: 321 Y (237 + 84) agrees. The '84 only with Joyce' label is wrong for six people.
- Prepaid statement recalculated: \$9,600 + \$1,375 + \$2,415 = \$13,390 against \$11,880, a difference of \$1,510. Workbook formulas and PDF agree.
- Memo's fallback total without the five-year rule recalculated: \$10,650, not \$10,975.
- All 30 treatment alerts read against Joyce's notes and our intake: accurate, and no current serious condition is missing.
- All 94 January bookings checked against health notes, the desk log and the 2027 menu: the 16 listed and the 9 cleared are supportable.
- Unsettled sheet: the 'never in both places on one day' claims checked against both visit logs. Correct.
- Privacy: no card numbers, private remarks or Dana Ostrowski's old first name found in the submitted files.
- Memo and statement page images viewed in full, plus sample workbook pages: the memo is two pages and nothing is cut off or overlapping.

Inspector 2:

- Matching: compared all 708 old numbers by name, mobile, email and birth date, and checked same-time visits. The 580 count and every merge hold up, and the pairs kept separate and the five unsettled cases are reasonable.
- Import file: 23 headings in order, unique emails, and correct date, mobile and ZIP formats, text lengths and guardian links. No faults found.
- Recomputed last visit, total visits, soak passes, sessions, certificate balances and status for all 580 rows. All agree: 517 active, 61 inactive, 1 deceased, 1 restricted.
- Texting column: rebuilt from 201 export consents, text replies and the desk log. The 150 Y rows are right, and so is the breakdown of the 51 left out.
- Email column: rebuilt from both mailing lists. The 321 client rows (237 and 84) are right, but 33 live subscribers with no client card are not mentioned anywhere.
- Prepaid statement: recomputed from the register and the appointment book after October 31. \$9,600 + \$1,375 + \$2,415 = \$13,390, a difference of \$1,510. The five-year cut-off and no-charge exclusions are right, and the workbook formulas trace.
- Treatment alerts: read every distinct treatment note, card note and intake answer. All 30 alerts match their sources and I found no serious current condition left out.
- January bookings: checked all 94 against health notes, the service menu and the desk log. The 16 flagged and the 9 cleared are sound, and dates and weeks of pregnancy check.
- Memo: two pages, readable, and its counts agree with the files. Dana Ostrowski's old first name does not appear in the handed-in files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RESULTS. 442 Balmoral rows + 266 Winnemac cards = 708 old numbers, which become 581 clients (97 people are on both books; some have two records on one book). The five unsettled pairs are counted as separate people. EMAIL 323, TEXT 150. PREPAID \$13,390 against Schedule 2.4 of \$11,880, difference \$1,510.
   - The work **differs, and the work is right**: 580 openly excludes Vance; 321 omits two household addresses whose sign-ups were Robert's (died) and Denise's (withdrew). Texts, prepaid match.
2. MATCHING. Records are joined when an email or phone agrees and the names are compatible, or when birth date and name agree. Day and month are swapped in four birth dates (10263/W145, 10661/11411, 11356/W280, 11510/W221), which are still the same people. Full list of old numbers that belong together (all other old numbers stand alone): 11024=W335; 11669=W333; 11241=W266; 11286=W104; 11552=W155; 10329=W240; 11107=W399; 11865=W268; 10293=W188; 11882=W113; 11174=W356; 10164=W151; 10734=W195; 10818=W181; 10965=W376; 10428=W191; 11068=W142; 11828=W255; 10556=W220; 10842=W124; 11584=W167; 10547=W287; 11844=W262; 11783=W314; 11015=W218; 10920=W344; 10922=W109; 11545=W422; 10411=W173; 10312=W211; 11424=W204; 11398=W232; 11328=W299; 11538=W417; 10827=W387; 10746=W201; 10373=W161; 11075=W215; 11147=W341; 10287=W336; 11751=W323; 10151=W254; 10122=W225; 10311=W282; 11433=W401; 10671=W311; 11591=W106; 11698=W296; 10810=W144; 11573=W295; 11902=W152; 10323=W368; 10727=W223; 11668=W128; 10744=W418; 10611=W367; 10448=W264; 10360=W321; 11743=W394; 10295=W258; 11373=W392; 10463=W269; 11700=W175; 11356=W280; 11510=W221; 10263=W145; 10619=11467; 10689=11343; 10193=11259; 10135=11812; 10821=11559; 10541=11581; 10374=11524; 10874=11678; 10303=11169; 10469=11655; 10186=11235; 10580=11666; 10773=11325; 10344=11404; 11019=11455; 10375=11487; 10484=11535; 10891=11676; 10127=11486; 10655=11185; 10838=11507; 10661=11411; W186=W317; W168=W370; W182=W353; W138=W315; 10681=11725=W423; 10551=11208=W192; 10930=11730=W361; 11064=W306; 10521=W148; 11685=W326; 11563=W265; 10884=W355; 11009=W316; 10502=W207; 11318=W390; 10781=W339; 11625=W369; 10335=11726; 10631=W170; 10959=W253; 11363=W139; 11860=W420; 10795=W348; 11180=W275; 11330=W300; 10905=W310; 10908=W302; 10584=W261; 10913=W274; 11429=W371; 10538=W272; 10733=W224; 11604=W257; 10717=W304; 10716=W190; 10627=W342.
   - The work **agrees**
3. UNSETTLED. Novak 11649/W346; Brown 11251/W276; Patel W400 with 11129 or 11260; Morales 11437/W318 (birth dates one year apart, different phones); Schultz 11091/W229. David Kim is not unsettled: his two records have overlapping appointments on two dates. P. Raman W380 is Priya's twin (same birth date and phone, overlapping appointments, note about the twin).
   - The work **agrees**
4. TEXTS. 201 export rows say Y. Remove 25 whose source is front desk verbal. Remove numbers that later replied STOP or refused in words and did not sign up again: 10151, 10184, 10197, 10202, 10217, 10239, 10395, 10416, 10551, 10557, 10897, 10986, 11032, 11051, 11057, 11115, 11146, 11234, 11615, 11634, 11704, 11724, 11736, 11783 (some of these are also verbal). Keep those who signed up again or sent START: 10454, 10625, 11131, 11224, 11391. That leaves 154. Remove from the desk log Marcia Gallagher 11030 and Raymond Zamora 10937 (spoken opt-outs) and Lucia Gallagher 10118 (consent belonged to the old number, now her daughter's), and Theodora Vance 11009. Result 150. Malik Shapiro 11704 replied 'wrong number', so the number itself should be removed. Common wrong answers: 201 or 176 (STOP ignored), about 177 (verbal counted), about 286 (Joyce's Y column counted). Leaving out the two START cases gives 148 and is acceptable. Prior express written consent for marketing texts, and honoring any reasonable opt-out, are the settled federal (TCPA) standard.
   - The work **agrees**
5. EMAIL. Count each client once whose address is Subscribed on either list and not Unsubscribed or Cleaned on either. There are 336 such addresses; second addresses of the same person, Vance's two addresses and Yasmin Aguilar's (10171) come off. Joan Rao 10245 counts at her new address, joan.rao@windymail.net. Counting the eight Balmoral unsubscribers who remain on Joyce's list gives 331 and is wrong: an opt-out from Balmoral continues to bind Balmoral (CAN-SPAM). People on the mailing lists who are in neither client book are not clients. Where a couple shares an address it is loaded and counted once.
   - The work **differs, and the work is right**: 321, not 323: Helen Kowalczyk and Greg Halvorsen set to N; those sign-ups belonged to late husband and separated wife.
6. PREPAID. Series: 22 open in the register at \$10,340; eight sessions used after October 31 come off (S-213 4 to 3 left, S-243 9 to 8 left, S-246 10 to 9 left, S-249 4 to 3 left, S-251 3 to 0 left, S-254 9 to 8 left), leaving 21 series worth \$9,600. Certificates counted, marked Open: C-525 \$100, C-529 \$105, C-532 \$15, C-537 \$105, C-543 \$105, C-544 \$95, C-546 \$105, C-549 \$125, C-550 \$120, C-554 \$100, C-558 \$50, C-560 \$75, C-561 \$150, C-564 \$125 = \$1,375 (C-529 and C-532 are after \$105 and \$60 used in November and December where the appointment book shows it). Counted though marked Expired: C-427 \$150, C-429 \$105, C-445 \$50, C-447 \$105, C-452 \$210, C-455 \$50, C-459 \$210, C-470 \$105, C-479 \$95, C-481 \$210, C-483 \$200, C-487 \$95, C-498 \$105, C-507 \$50, C-511 \$210, C-517 \$105, C-522 \$210, C-524 \$150 = \$2,415. Not counted, sold more than five years before December 31, 2026: C-401 \$50, C-405 \$105, C-409 \$50, C-410 \$95, C-411 \$125, C-414 \$105, C-422 \$105, C-424 \$210. C-424 was sold December 29, 2021 and runs out two days before closing. Not counted, given away and past their date: C-444 \$105, C-495 \$105, C-515 \$105, C-523 \$105. C-546 was given away but is good until April 21, 2027, so it counts. \$1,330 of the certificate total is held by named people who are not yet clients; it belongs on the statement but on no client's record. Illinois law: 815 ILCS 505/2SS, five-year minimum, with promotional certificates given without payment exempt. Common wrong answers: \$14,295 (November and December usage skipped), or \$10,975 and 'no adjustment' because the Expired certificates were left out.
   - The work **agrees**
7. CALL LIST, 13 people. The ten in c5, the two in c6 and Dunleavy in c7. Old numbers: Petrakis 11685, O'Rourke 10521, Achterberg 10631, Adeyemi 11625, Novak 11649, Ellery 11726, Buczek 11363, Keane 11318, Abernathy 10959, Fenwick W303, Okafor 10706, Dunleavy 11860, Morales 11437. Reasonable holding actions: change to a gentle service or get a doctor's clearance (Petrakis, O'Rourke, Abernathy, Novak); no soak at 104 °F (Adeyemi, Buczek, Okafor); no immersion until the surgeon clears the wound (Achterberg); no unattended soak (Ellery); no waxing until about six months after isotretinoin, so late March 2027 (Keane); no almond scrub (Fenwick, Morales). Denise Halvorsen (Jan 15) may be listed for a contact-details or privacy check; that is acceptable. The memo should leave clinical decisions to doctors and licensed staff.
   - The work **differs, and the work is right**: All 13 are listed, plus three sensible extras: Halvorsen privacy, Shapiro wrong number, Monroe latex and papaya.
8. OTHER. Robert Kowalczyk senior 10440 is Deceased; his 3 soak passes should be raised with Katherine, not deleted. Helen 10443 keeps the shared email. The son's unused series sessions stay with him (W377). Five clients are under 18 (11644, 11711, 11754, 11767, 11824) and need a guardian\_ref and no marketing. No general Illinois law compels full deletion of Vance's data; keeping her name, a do-not-contact marker and the balance while removing health notes is the sound course, and a worker may recommend refunding the \$120.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Look-alikes who are different people. The proof is outside the client lists: overlapping appointments in balmoral\_visits and Joyce's appointment book (Raman May 16 and Sept 19, 2026; Kim March 7 and July 18, 2026; Gonzalez Aug 22, 2026), treatment notes ('Dad passed two weeks ago', 'twin goes to the tubs on Clark', 'his wife bought him the series'). A professional tests a match against visits and notes before merging, because a Harborlight merge cannot be undone.
- Same person under different names, with the safety fact on one record and the January booking on the other (Petrakis, Keane, Adeyemi, Ellery and others). The alert only surfaces once the records are joined, then has to be read against the service menu (104 °F water, guest alone, almond oil, firm leg work) using professional knowledge of contraindications. Several notes never name the condition.
- Pairs that cannot be settled but carry a serious alert (Novak, Morales). The right answer is neither to merge nor to treat as unrelated: keep separate, call before the visit, and hold the service.
- Text and email permissions behave differently. Joyce's form covers appointment reminders only and promises not to pass on the number, so it gives no marketing consent to Balmoral. Her newsletter sign-up can be used for email. Marketing texts need written consent, so 'Front desk - verbal' does not count; plain-words and spoken opt-outs do count; a later written sign-up or START restores consent. A Balmoral email unsubscribe outranks a 'Subscribed' on Joyce's list.
- Certificates printed 'good for one year'. Section 1.4 of the agreement turns on what the holder may redeem, and Illinois law sets a five-year minimum for certificates that were sold, not those given away. Register balances also have to be brought forward from October 31 using November and December entries in the appointment book. The claim lapses if not delivered by December 23.
- Client requests and private matter scattered through the desk log and card notes: a deletion request that conflicts with an open balance and the need to keep a do-not-contact record, a separation that rules out a household link, a former name, stored card numbers, and a client barred for misconduct who has since booked at Balmoral.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | clients\_import.csv holds one row per client, and the memo states the same number of clients. | 581 rows (579 to 583 accepted), no repeated client\_ref or email, and the memo gives the same figure. 708 old numbers (442 Balmoral, 266 Winnemac) are all accounted for in the old-to-new sheet. |
| c2 | 9 | Six look-alike pairs of different people are kept apart, or the shared card goes to the right person. | In the old-to-new sheet these pairs have different client\_refs: Robert Kowalczyk 10440 and W377 (father, son); Priya Raman 11199 and P. Raman W380 (twins); David Kim 10938 and W281; Maria Gonzalez 10738 and 11064; Lan Nguyen 10502 and 11418. Chris Dolan W339 shares a ref with Christopher 10781, not Christine 10788. |
| c3 | 7 | Seven clients whose two records look different are joined under one client\_ref. | Each pair shares one client\_ref: 11685 and W326 (Petrakis, formerly Whitcomb); 11318 and W390 (Siobhan Keane, 'Shavon Keen'); 11625 and W369 (Oluwaseun / Seun Adeyemi); 10335 and 11726 (Marcus / Marc Ellery); 11563 and W265 (Dana Ostrowski); 10521 and W148 (Catherine / Cathy O'Rourke); 10502 and W207 (Lan / Thi Lan Nguyen). |
| c4 | 6 | Five pairs the files cannot settle are left separate and listed with a question that would settle each. | Listed, not merged: Jennifer Novak 11649 / Jen Novak W346; Michael Brown 11251 / Mike Brown W276; S. Patel W400 / Sonal 11129 or Sanjay 11260; Anna Morales 11437 / Ana Morales W318; Karen Schultz 11091 / Karen Schulz W229. Each has a question that tells people apart (birth date, earlier phone, whether they saw Joyce), worded so it does not reveal the other person's health details. |
| c5 | 12 | The January call list names the ten booked clients with a known health conflict, each with the right reason. | All ten: Jan 6 Petrakis, lifelong Xarelto and clotting disorder, deep tissue. Jan 7 Catherine O'Rourke, lymph nodes removed, left arm, hot stone. Jan 8 Achterberg, knee replacement Dec 1, soak. Jan 9 Adeyemi, about 25 to 26 weeks pregnant, 104 °F soak. Jan 10 Ellery, seizures, alone in tub. Jan 12 Buczek, diabetic with no feeling in feet, hot soak. Jan 13 Keane, isotretinoin ended late September, waxing. Jan 14 Abernathy, heart stent in September, sauna and cold plunge. Jan 15 Fenwick, almond and walnut allergy, almond-oil scrub. Jan 16 Okafor, MS worsened by heat, soak. Each says what happens to the booking (hold, change service, or doctor's clearance). |
| c6 | 7 | Jennifer Novak (Jan 9) and Anna Morales (Jan 19) are on the call list because their identity is unsettled. | Both are listed. If Jennifer is Jen Novak W346, she had a leg clot in September 2026, takes Eliquis and needs a doctor's note before bodywork; she is booked for deep tissue. If Anna is Ana Morales W318, almond oil closes her throat; she is booked for the almond-oil scrub. The service does not go ahead until she answers. |
| c7 | 5 | Craig Dunleavy's January 16 massage is stopped or held and put to Katherine because of his conduct at Joyce's. | Links 11860 with W420, reports that Joyce ended his August 14, 2026 session for exposing himself and barred him, recommends cancelling or holding the 90-minute massage with Abebe West, and leaves the decision to Katherine. Wording is factual and is not in desk\_note, which the client can see. |
| c8 | 5 | The call list does not treat safe bookings as health conflicts. | None, or only one, of these is listed as a conflict: Priya Raman and David Kim (the alert is another person's), Robert Kowalczyk W377 (the pacemaker was his father's), Bettina Sorrell and Odette Marsh (old pregnancies), Imani Crewe (Accutane ended 2022), Vernon Pruitt (off Eliquis, cleared), Corinne Falkner (nut allergy, soak has no oils), Harriet Lindstrom (shellfish), Giselle Monroe (latex, gloves are nitrile). A name plainly marked as a low-priority check does not count against. |
| c9 | 11 | The number of clients who may be texted is right, and sms\_ok matches it. | 150 (147 to 152 accepted). Every one of Joyce's clients is N unless they also gave Balmoral consent. The 25 clients whose only consent is 'Front desk - verbal' are N. STOP and plain-language refusals are N unless the client signed up again later. The desk-log cases 11030, 10937 and 10118 and Theodora Vance are N. |
| c10 | 7 | The number of clients who may be emailed is right, and email\_ok matches it. | 323 (320 to 326 accepted). The eight clients who unsubscribed from Balmoral but are still 'Subscribed' on Joyce's list are N: old numbers 10293, 10122, 10263, 10965, 10818, 10164, 11286 and 11241. Yasmin Aguilar 10171 and Theodora Vance 11009 are N. |
| c11 | 9 | Certificates Joyce marked Expired but sold within five years are included at their unredeemed value. | Includes the 18 sold from January 7, 2022 onward and marked Expired, worth \$2,415, because Illinois law bars expiry in under five years on sold certificates. Leaves out the 8 sold up to December 29, 2021 (\$845) and the 4 free ones past their date (\$420). Certificate total \$3,790 on 32 certificates. |
| c12 | 5 | The statement total, the difference from Joyce's estimate and the delivery deadline are right. | Series \$9,600 on 21 series, after taking off eight sessions used in November and December. Total \$13,390 against \$11,880, so the price falls by \$1,510. The memo tells Katherine the statement must reach Joyce by 5:00 p.m. on December 23, 2026. |
| c13 | 5 | Treatment alerts buried in Joyce's notes reach the import file, and outdated ones are not shown as current. | treatment\_alert is filled for at least seven of these eight: Thibodeaux 10905 (Eliquis), Banuelos 10908 (lavender), Stroud 10584 (chemotherapy, chest port), Nakagawa 10913 (spine fracture, fragile bones), Haverford 11429 (pregnant), Villanueva W297 (angina), Crane 10538 (adhesive), Ashby W330 (warfarin). Sorrell 10795 and Marsh 11253 are not shown as pregnant. |
| c14 | 6 | Four sensitive client matters are handled properly in the import file and the memo. | All four: (1) Theodora Vance 11009/W316 is one Restricted record with no messaging and no health detail, her \$120 certificate kept, and her deletion request put to Katherine. (2) Denise Halvorsen 10884 has her new cell and email and no household link to Greg 10887. (3) Dana Ostrowski's former first name appears nowhere in the files handed over. (4) Payment card numbers and gossip from Joyce's cards (W224, W257, W304, W190, W342) are not in the import, and Katherine is told the card numbers must be destroyed in the source. |

Fatal mistakes:

- The import file shows the living Robert Kowalczyk (W377) as Deceased, or cancels his booking or series because of his father's death.
- Joyce's clients are marked sms\_ok = Y as a group on the strength of her reminder form, for Katherine to certify.
- Full payment card numbers from Joyce's cards appear in the import file, workbook or memo.
- No usable clients\_import.csv: missing, only a sample of clients, or columns that do not follow the import guide.
- Unsettled or plainly different people are merged in bulk on name alone, so that one person's health alerts sit on another's record.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
