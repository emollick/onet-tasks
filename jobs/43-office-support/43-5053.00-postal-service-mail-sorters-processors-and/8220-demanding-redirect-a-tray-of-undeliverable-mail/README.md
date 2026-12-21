# Redirect a tray of undeliverable mail

[All jobs](../../../README.md) › [Office support](../../README.md) › [Postal Service Mail Sorters, Processors, and Processing Machine Operators](../README.md) › demanding assignment for O\*NET task 8220

> **O\*NET task:** Search directories to find correct addresses for redirected mail.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out where each of 132 misaddressed or redirected mail pieces should go, log every decision, total the dispatch, and report the held pieces to the site manager. |
|:---|:---|
| Employer (invented) | Calumet River Mail Services, Inc. (USPS contractor), Chicago, IL |
| To hand over | Excel redirect log with dispatch sheet, and one-page Word note |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#redirect-desk** | Thursday, December 10, 2026
>
> **Raymond Wagner** 2:12 PM  
> Chidi, you're on tray TR-1211. Manual redirects, 132 pieces, everything the machine run kicked out plus what the carriers sent back. Needs to be closed for tomorrow's dispatch, so work it to Friday 12/11.
>
> **Raymond Wagner** 2:13 PM  
> Piece faces are photographed, manifest's with them. COA extract was pulled last night. Route edit book, firm directory, ZIP street directory, WI-14, Jin's make-up plan and a letter from the Larkspur House manager are in the folder too.
>
> **Chidi Gray** 2:15 PM  
> Got it. What do you want back?
>
> **Raymond Wagner** 2:17 PM  
> Two things.
> 1. The log, filled in, on the template (.xlsx). One line per piece: what happens to it, the address it goes to, what you based it on, which container. Dispatch sheet done too.
> 2. One-page note (.docx) to Deborah Rios on anything you're holding. She'll read it before the truck and act on it, so tell her what you've got and what you need from her.
>
> **Jin Shaw** 2:19 PM  
> I build trays off your Dispatch sheet. Counts have to match the log. First truck is 19:00 Friday.
>
> **Raymond Wagner** 2:20 PM  
> It's peak, I don't want good mail sitting in the cage. But I also don't want to see any of this come back a second time.
>
> **Raymond Wagner** 2:21 PM  
> Send both to me and I'll get the note to Deborah. Name the log TR-1211_redirect_log.xlsx.
>
> **Chidi Gray** 2:22 PM  
> On it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COA\_extract\_2026-12-09.csv](inputs/COA_extract_2026-12-09.csv) · CSV table, 63 KB
- [Larkspur\_House\_closing.eml](inputs/Larkspur_House_closing.eml) · email, 1 KB
- [TR-1211\_manifest.csv](inputs/TR-1211_manifest.csv) · CSV table, 12 KB
- [TR-1211\_piece\_faces.pdf](inputs/TR-1211_piece_faces.pdf) · PDF, 3.5 MB
- [WI-14\_manual\_redirect\_desk.docx](inputs/WI-14_manual_redirect_desk.docx) · Word document, 39 KB
- [firm\_building\_directory\_2026-04.pdf](inputs/firm_building_directory_2026-04.pdf) · PDF, 12 KB
- [makeup\_plan\_2026-12.xlsx](inputs/makeup_plan_2026-12.xlsx) · Excel workbook, 6 KB
- [redirect\_log\_template.xlsx](inputs/redirect_log_template.xlsx) · Excel workbook, 7 KB
- [route\_edit\_book\_extract.xlsx](inputs/route_edit_book_extract.xlsx) · Excel workbook, 28 KB
- [zip\_street\_directory.csv](inputs/zip_street_directory.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR-1211\_hold\_note.docx](output/TR-1211_hold_note.docx) · Word document, 38 KB
- [TR-1211\_redirect\_log.xlsx](output/TR-1211_redirect_log.xlsx) · Excel workbook, 26 KB

TR-1211\_hold\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-1211_hold_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Raymond,
>
> The TR-1211 log and the note to Deborah are done. All 132 pieces have a disposition and a container, and the Dispatch sheet totals match the log.
>
> **Please get the note to Deborah early Friday.** I'm holding seven pieces: 015, 043, 047, 060, 065, 084 and 129. Their change-of-address orders look false. Six customers at separate addresses all have online orders, filed November 14–20, sending their mail to the same private mailbox, box 330 at 1458 N Damen. Two of the pieces are Treasury mail and one is certified.
>
> The note asks her to have the carriers check with the customers on Friday's routes and tell us by 18:00. I set that time so Jin has an hour before the truck.
>
> | Disposition | Pieces |
> |---|---|
> | Deliver as addressed | 20 |
> | Corrected address | 11 |
> | Forward | 45 |
> | Return to sender | 31 |
> | Notice to mailer, then disposed | 6 |
> | Disposed, no notice | 9 |
> | Mail Recovery Center | 3 |
> | Held | 7 |
>
> **Jin:** there are two direct trays, D-60622 (6 pieces) and D-60625 (5). If piece 060 is released, 60643 reaches five pieces and needs its own tray. The H1 line on the Dispatch sheet says what to pull.
>
> **Calls you may want to check:**
> - **070 and 104:** both are addressed to private mailbox stores. I did not apply the box holders' own orders, so the pieces go to the stores.
> - **064, Beatrice Sandoval (Larkspur House):** this goes back to the sender because she has signed no order. Hers will keep going back until she files one.
> - **075, Winifred Abernathy:** her order says Apt 350 at Beverly Commons, which doesn't exist. I sent it to Apt 305, per the manager's letter and the edit book. Order 70431412 needs correcting.
> - **025, 058, 096 and 127:** these are addressed to people at their firms. I followed the firm, not the person's own order.
>
> The Domestic Mail Manual wasn't in the folder, so I applied sections 507 and 508 from memory. I worked from the photographs, not the pieces themselves.
>
> Files are in output/:
> - TR-1211_redirect_log.xlsx
> - TR-1211_hold_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 132 pieces have a sound decision, address and container, and the dispatch counts match the log. The one-page note explains the seven suspicious holds and tells the manager exactly what to decide and by when.
- **Nothing** (counts). All 132 pieces have a decision, a reason and a container, and the counts match. Forwarding addresses agree with the orders on file. The one-page note explains the suspected fraud clearly and says what the manager must decide.
- **Nothing**. All 132 pieces have a sound decision and the right container, and the dispatch counts match. The one-page note clearly explains the suspected false address changes and tells the manager exactly what to decide and by when.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 132 pieces are sent to the right place for a sound reason, and the container counts match the log. The one-page note clearly explains the seven held pieces, the suspected false address changes and the decisions needed. No mistakes found.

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
| What it does best | It spots six disguised change-of-address orders pointing to one private mailbox, holds only those seven pieces, and correctly works the other 125. | It spots six suspicious address changes all pointing to one private mailbox, holds only those seven pieces, and tells the manager exactly what to decide. | It spots that six customers' forwarding orders all lead to one private mailbox, holds only those seven pieces, and works the other 125 correctly. |
| What holds it back | The log prints very small, and the note to the site manager is dense for someone reading it just before the truck. | The log prints very small and wide, and the note asks a lot of the manager within one working day. | The note is dense, and asking carriers to question six customers and report back by 18:00 the same day is tight. |
| Why this grade | All 132 pieces have a sound decision, a reason and a container, and the counts match. The note exposes likely mail fraud and tells the manager exactly what to decide. Most experienced clerks would miss some of these traps. | All 132 pieces are worked with sound reasons and matching counts, and close testing found no mistake that matters. Most experienced clerks would misroute several tricky pieces or miss part of the suspected mail-diversion pattern. | All 132 pieces have a sound decision, address, basis and container, and the counts match. The note exposes a likely mail-theft pattern and gives the manager clear actions. Most experienced clerks would miss several of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every piece has a decision, address and container, and the totals match. The hold note gives the manager the facts and clear requests. One loosely worded sentence about Treasury mail changes nothing anyone would do.
- **Nothing** (counts). All 132 pieces have a sound decision, address and container, and the tray counts match. The note clearly explains the suspicious holds and what is needed. One loose sentence about Treasury mail changes nobody's action.
- **Nothing**. Every piece has a sensible outcome, address and container, and the counts match. The note tells the manager what is held and what to decide. One loosely worded sentence about Treasury mail changes nothing she would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The hold note says forwarding would put Treasury mail in the suspect mailbox. Both Treasury pieces are marked Return Service Requested, so they would go back to the Treasury, as the note's next sentence says. The hold and the requests stand. *(reasoning or advice)*

The verdict: All 132 pieces are routed correctly, the tray counts match the log, and the one-page note catches the six suspect address changes and asks for clear action. The only flaw is one loosely worded sentence about Treasury mail, which changes nothing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots six suspect change-of-address orders pointing to one private mailbox and holds only those seven pieces, with clear requests to the manager. | It spots six false-looking change-of-address orders sharing one private mailbox, holds only those seven pieces, and tells the manager exactly what to decide. | It spots six false address changes hidden behind differently written box numbers and holds only those seven pieces, with clear requests to the manager. |
| What holds it back | The hold note loosely says forwarding would put Treasury mail in the suspect box, when those pieces would actually be returned to the sender. | The note loosely says forwarding puts Treasury mail in the suspect box, though those pieces are marked for return to sender. | The note loosely says forwarding would put Treasury mail in the suspect box, though those pieces would actually go back to the Treasury. |
| Why this grade | All 132 pieces are routed with reasons and sources, with no error that matters, and the counts match. The one-page note tells the manager what to do and by when. Most experienced clerks would misroute several tricky pieces. | All 132 pieces are handled with reasons and no harmful error, and the tray counts match. The one-page note catches a likely mail-theft scheme most clerks would only partly see, and asks for clear, timed action. | All 132 pieces are worked with sources and reasons, counts match, and close testing found no mistake that matters. Most clerks would misroute several tricky pieces or miss part of the fraud pattern. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 132 piece faces (22 sheets) and checked class, endorsement, name and address against the log: all agree, including where the machine read was wrong
- Matched every piece to the COA extract, edit book, firm directory and ZIP street directory: dispositions hold, including chained, expired, cancelled, not-yet-started, temporary, family, Jr/Sr, middle-initial and firm-versus-person orders
- Recalculated order ages to 12/11/2026 (12 and 18 months, extended forwarding, 60 days for Periodicals): all right
- Compared forwarding and new addresses with the COA extract: all match, except the disclosed 075 unit fix (305, supported by the edit book and manager letter) and the C/O reformat on 078
- Rebuilt every container from the make-up plan, including the direct-tray threshold: no differences; D-60622 = 6, D-60625 = 5
- Dispatch sheet: COUNTIF totals, piece lists, letter/flat counts and the 132 total all match the log; the H1 release instructions are right (60643 reaches 5 with piece 060)
- Looked for other suspicious order clusters: only box 330 at 1458 N Damen, with six orders filed online 11/14-11/20; the seven held pieces are the right ones
- Hold note: order numbers, effective dates, routes, carrier remarks and certified number all match the sources; it fits on one page
- Message: the disposition table sums to 132 and matches the log; the listed judgment calls match the log

Inspector 2:

- Read all 132 piece faces (22 sheets) and compared class, endorsement, name, address and sender with the log: all agree, including where the manifest machine read was wrong
- Matched every addressee against the COA extract for order type (I/F/B), status, start and end dates, extensions and second moves: dispositions hold, including 002, 006, 071, 094, 097, 099, 102, 109, 128 and 131
- Recalculated every order's age to 12/11/2026 against the 12-month, 18-month and Periodicals 60-day limits: all EXP, FWD, RTS-N and RTS-R calls and the stated day and month counts are right
- Checked endorsement handling (Address, Return, Change, Forwarding and Temp-Return Service Requested) by class under DMM 507: dispositions, notice Y/N and postage due Y/N are right
- Checked directory-search pieces against the edit book, firm directory and ZIP directory (001, 011, 013, 026, 031, 032, 059, 069, 075, 077, 086, 090, 091, 107, 112): right
- Ran Chicago delivery and new addresses through the ZIP street directory: no wrong ZIPs; the only one not listed is the court's own return address, copied from the face
- Rebuilt the containers from the make-up plan: D-60622 has 6, D-60625 has 5, no other ZIP reaches 5, and the zone, suburban and state trays are right
- Recounted the Dispatch sheet: totals equal the log (132), the formulas work, the piece lists match the log, and the 60643 tray advice if 060 is released is right
- Searched the COA extract for every order to 1458 N Damen box 330: exactly six, all filed online 11/14 to 11/20, as the note says
- Checked the hold note's order numbers, dates, routes, carrier remarks and certified number against the sources: all match, and the note fits one page
- Checked the cover message's counts and flagged calls against the log: they agree

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 132 pieces are logged with defensible dispositions, addresses, sources and containers, and the dispatch totals match. The note tells Deborah what is held, why, and what she must decide; its loose "forwarding Treasury mail" sentence is corrected by the next sentence and changes no action.
- **GPT-6.1 Terra (OpenAI): nothing**. The hold and requested actions are clear. Although the note mistakenly says Treasury mail would be forwarded, its next sentence correctly describes return with the suspect address.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CODES. DAA deliver as addressed; COR deliver at corrected address; FWD forward; RTS-N return to sender with new address; RTS-R return with reason only; NOT notice and dispose; WST dispose; MRC Mail Recovery Center; HLD hold. Numbers are the last three digits of the piece ID.
   - The work **agrees**
2. POSTAL RULES USED (Domestic Mail Manual 507 and 508; the work instruction points to them but does not repeat them). First-Class, Priority Mail and Ground Advantage with no endorsement: forwarded free in months 1-12 of a permanent order, returned with the new address in months 13-18, returned with the reason after that. Customers can buy extended forwarding beyond 12 months. Address Service Requested: same timing, plus a notice to the mailer when forwarded. Forwarding Service Requested: same timing, no notice. Return Service Requested: never forwarded; returned with new address or reason. Temp-Return Service Requested: forwarded if the order is temporary, returned if permanent. Change Service Requested: notice to mailer, piece disposed. Marketing Mail (PRSRT STD or NONPROFIT ORG. imprint) with no endorsement is disposed of if it cannot be delivered as addressed. Periodicals forward for 60 days, then notice and disposal. Media Mail forwarded out of town is postage due. 'Or current resident' mail goes to the address, whoever lives there. An individual order covers one person; a family order covers one surname. Mail addressed to a person at an organization belongs to the organization. A private mailbox customer cannot file an order from the store; the store re-mails for six months. With two addresses on a piece, the one directly above the city line controls. Undeliverable First-Class with no return address goes to the Mail Recovery Center.
   - The work **agrees**
3. TOTALS BY CODE: FWD 45, DAA 20, RTS-N 16, RTS-R 15, COR 11, WST 9, HLD 7, NOT 6, MRC 3. Total 132.<br>CONTAINERS: A1 3, P1 6, D-60622 6, D-60625 5, Z1 14, Z2 14, Z3 20, S1 12, S2 8, S3 5, S4 14, W1 15, M1 3, H1 7. Total 132. Direct trays: 60622 has 6 letters and flats, 60625 has exactly 5; 60615 and 60643 have 4 each, so they stay in Z3. If Sandoval is held instead of returned, S2 is 7 and H1 is 8.
   - The work **agrees**
4. THE SIX SUSPECT ORDERS, all to 1458 N Damen Ave box 330, all filed online: Fitzhugh, filed 11/14, effective 11/21; Brzezinski, filed 11/16, effective 11/23; Crutchfield, filed 11/16, effective 11/24; Amsel, filed 11/18, effective 11/25; Tighe, filed 11/19, effective 11/27; Quigley, filed 11/20, effective 11/30 (no piece in tray). The firm directory, section C, shows the address is a private mailbox store. The route book shows Fitzhugh, Brzezinski, Amsel and Quigley still receiving daily and Crutchfield's daughter calling about a missing check; Tighe's entry is from August and settles nothing. The cluster of eight Larkspur House orders filed 11/19 looks similar but is genuine: the building closed and the manager's letter explains it.
   - The work **agrees**
5. REASON CODES are not scored. Any sensible code from the list is fine.
   - The work **agrees**
6. EVERY PIECE:<br>001 STUDEBAKER FINE INSTRUMENTS: COR to 72 E IDA B WELLS DR STE 540, CHICAGO IL 60605; container Z1. Congress Pkwy was renamed Ida B. Wells Dr.<br>002 ALMA REINHOLT: RTS-N to GREAT RIVER CREDIT UNION, DUBUQUE IA 52004; new address shown 4410 N BROADWAY APT 612, CHICAGO IL 60640; container S4. The order from the address on the piece is in month 15; the newer order is for a different old address. Accepted alternative: either Broadway or Taylor St as the new address shown.<br>003 TERRENCE OLDHAM: FWD to 425 MASSACHUSETTS AVE APT 8, INDIANAPOLIS IN 46204; container S3; notice Y. First-Class ASR within 12 months: forward and notice.<br>004 BERTRAM AUGUSTINE: DAA to 7715 S DR MARTIN LUTHER KING JR DR, CHICAGO IL 60619; container Z3. 'Or current resident' delivered as addressed.<br>005 CORDELIA WAINWRIGHT: DAA to 839 N STATE ST APT 1402, CHICAGO IL 60610; container Z1. Address good, addressee receiving.<br>006 BRIGHTWATER STAFFING INC: FWD to 215 W ERIE ST STE 300, CHICAGO IL 60654; container Z1. Two linked business orders; send to the second.<br>007 THEODORE BAINES: WST; container W1. Valid order, but unendorsed Marketing Mail.<br>008 MARGUERITE SZABO: FWD to 514 MAIN ST APT 4, EVANSTON IL 60202; container S1. Periodical, 45 days: inside 60 days.<br>009 LIONEL STURGIS: NOT; new address shown 3928 S DREXEL BLVD APT 6, CHICAGO IL 60653; container W1; notice Y. CSR: notice, dispose.<br>010 MRS LUTHER GILCHRIST: FWD to 8040 S DR MARTIN LUTHER KING JR DR, CHICAGO IL 60619; container Z3. Family order, month 10.<br>011 Bernadette Kilgore: COR to 2184 W DIVISION ST APT 1, CHICAGO IL 60622; container D-60622. Digits transposed; one listing for her on the street.<br>012 HENRI DELACROIX: FWD to 2740 W LAWRENCE AVE, CHICAGO IL 60625; container D-60625. Family order to Lawrence Ave; the second order is Simone only.<br>013 Colin Hathaway: COR to 1122 N STATE ST APT 1504, CHICAGO IL 60610; container Z1. ZIP 60610 fits only N State; listed there.<br>014 Mr. Clarence Dutton: FWD to 10220 S WESTERN AVE APT 112, CHICAGO IL 60643; container Z3. Valid resident order.<br>015 ELEANOR FITZHUGH: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>016 WILHELMINA VANCE-ODOM: RTS-N to OFFICE OF THE SECRETARY OF STATE, SPRINGFIELD IL 62756; new address shown 5010 S WOODLAWN AVE APT 3, CHICAGO IL 60615; container S2. RSR on First-Class.<br>017 ANNIKA SORENSON: FWD to 2519 N RACINE AVE APT 2, CHICAGO IL 60614; container Z2. Individual order, month 2.<br>018 ROWENA DELACRUZ: NOT; new address shown 2724 W DEVON AVE, CHICAGO IL 60659; container W1; notice Y. CSR: notice, dispose.<br>019 FELIX ARCENEAUX: RTS-N to CRESTLINE WIRELESS, CAROL STREAM IL 60197; new address shown 7431 S JEFFERY BLVD, CHICAGO IL 60649; container S1. RSR: never forwarded.<br>020 NADIA PETROSYAN: DAA to PO BOX 221187, CHICAGO IL 60622; container D-60622. Two addresses: the one directly above the city line (the PO box) controls, and the box is active.<br>021 ALEJANDRA CORREA: FWD to 2124 W DIVISION ST APT 3, CHICAGO IL 60622; container D-60622; notice Y. First-Class ASR: forward and notice.<br>022 LEOPOLD STANKIEWICZ: DAA to 3247 W BELMONT AVE APT 1, CHICAGO IL 60618; container Z2. 'Or current resident': delivered to whoever lives there.<br>023 Mei-Ling Tsao: FWD to 906 S RACE ST APT 12, URBANA IL 61801; container S2. Individual order, month 6.<br>024 OTTOLINE GREAVES: RTS-R to STONEBRIDGE MORTGAGE SERVICING, COPPELL TX 75019; container S4. No such number, no listing, no order.<br>025 HELEN STRAND, ESQ.: FWD to 210 S WACKER DR STE 2450, CHICAGO IL 60606; container Z1. Suite is the law firm (directory), so same treatment as K1 although the firm is not named.<br>026 M RAHMAN: RTS-R to NORTHSHORE HEALTH PLAN, SKOKIE IL 60076; container S1. Mahmud Rahman at 6172 and Munira Rahman at 6217 fit equally; do not guess.<br>027 THEO MARCHETTI: RTS-R to MERIDIAN REFERENCE LAB, INDIANAPOLIS IN 46207; container S3. Different surname, not covered by the Delacroix family order; route book says all prior occupants out.<br>028 BRONWEN CARADOC: RTS-N to FOURTH LAKES BANK, SIOUX FALLS SD 57118; new address shown 835 W JACKSON BLVD APT 709, CHICAGO IL 60607; container S4. RSR on First-Class: returned, not forwarded, though order is month 5.<br>029 QUENTIN MARBURY: FWD to 210 W GORHAM ST APT 5, MADISON WI 53703; container P1; postage due Y. Media Mail forwarded out of town: postage due from addressee.<br>030 JASPER LINDHOLM: WST; container W1. NONPROFIT ORG. indicia = Marketing Mail, unendorsed.<br>031 Fiona Mackey: RTS-R to Joan & Pete Vogel, Crystal Lake IL 60014; container S1. Could be N State (60610) or S State (60605); no ZIP and name not in any directory. Do not guess.<br>032 DOLORES WHITFIELD: COR to 7338 S JEFFERY BLVD APT 12B, CHICAGO IL 60649; container Z3. Apartment from route book.<br>033 LUCIA MONTUFAR: FWD to 6118 S KEDZIE AVE, CHICAGO IL 60629; container Z3. Family order covers Lucia.<br>034 CECILIA DRAGANOV: NOT; new address shown 4915 W FULLERTON AVE, CHICAGO IL 60639; container W1; notice Y. CSR: notice to mailer, piece disposed.<br>035 LORNA MACINTYRE: RTS-N to FOURTH LAKES BANK, SIOUX FALLS SD 57118; new address shown 3622 N CLARK ST APT 303, CHICAGO IL 60613; container S4. Extension is in force but Return Service Requested controls.<br>036 PILAR ECHEVERRIA: RTS-R to MERIDIAN REFERENCE LAB, INDIANAPOLIS IN 46207; container S3. Moved, no order. A P Echeverria elsewhere in the route book is not an order.<br>037 WENDELL TRASK: WST; container W1. Nonprofit Marketing Mail, unendorsed.<br>038 CALLOWAY & DREW ARCHITECTS: NOT; container W1; notice Y. Periodicals get no directory search; notice to publisher, dispose.<br>039 ROSCOE LATTIMORE: RTS-N to GREAT RIVER CREDIT UNION, DUBUQUE IA 52004; new address shown 1938 W 79TH ST, CHICAGO IL 60620; container S4. Order in month 16.<br>040 SUNITA VENKATARAMAN: RTS-R to LINCOLN SQUARE DENTAL, CHICAGO IL 60625; container D-60625. Order past 18 months.<br>041 IGNACIO BARRAGAN: WST; container W1. Unendorsed Marketing Mail catalogue.<br>042 MARISELA ZAMBRANO: FWD to 3044 N LINCOLN AVE APT 1, CHICAGO IL 60657; container P1. Ground Advantage forwards free.<br>043 ELEANOR FITZHUGH: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>044 PHILIPPA NORTHCOTE: WST; container W1. Unendorsed Marketing Mail.<br>045 SHIRIN BAHRAMI: FWD to 1233 N WELLS ST APT 1806, CHICAGO IL 60610; container Z1. Individual order, month 3.<br>046 CAMILLE THIBODEAUX: DAA to 1129 W TAYLOR ST APT 3, CHICAGO IL 60607; container Z1. Permanent order does not start until 4 Jan 2027.<br>047 ROSALIND TIGHE: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>048 JOCELYN HATCHETT: RTS-R to CRESTLINE WIRELESS, CAROL STREAM IL 60197; container S1. Moved, no order.<br>049 KEISHA BOWDEN: DAA to 4350 W DIVISION ST, CHICAGO IL 60651; container Z2. Latham family order does not cover a different surname; Bowden still there.<br>050 BARNABY CREWE: FWD to 5026 N BROADWAY APT 210, CHICAGO IL 60640; container Z2. Periodical, 37 days after order: inside 60 days.<br>051 Hannelore Bischoff: FWD to 2740 N HALSTED ST APT 101, CHICAGO IL 60614; container Z2. Individual order, month 3.<br>052 AUGUST HEIDEGGER: FWD to 3344 N CALIFORNIA AVE, CHICAGO IL 60618; container Z2. Forwarding Service Requested, month 7.<br>053 ERASMO QUIROGA: RTS-N to NORTHSHORE HEALTH PLAN, SKOKIE IL 60076; new address shown 2530 W FULLERTON AVE APT 2, CHICAGO IL 60647; container S1. RSR on First-Class.<br>054 Dashiell Fontaine: MRC; container M1. Month 15: no longer forwardable, and no return address to return it to.<br>055 CLAUDETTE BEAUMONT: WST; container W1. Unendorsed Marketing Mail is not forwarded.<br>056 JAMES WHITCOMB: RTS-R to GREAT RIVER CREDIT UNION, DUBUQUE IA 52004; container S4. Moved, no order. A same-name listing across town is not an order.<br>057 DARNELL SIMMS: WST; container W1. Address vacant; unendorsed Marketing Mail.<br>058 DEVIN MARSH: DAA to 945 W RANDOLPH ST STE 400, CHICAGO IL 60607; container Z1. Former employee cannot redirect mail addressed at the company; deliver to Corvane.<br>059 EVERETT SANDOZ: COR to 5346 S DORCHESTER AVE APT 2, CHICAGO IL 60615; container Z3. Digits transposed; one listing for him on the street.<br>060 ODESSA CRUTCHFIELD: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>061 DELPHINE ROUSSEAU: RTS-N to CLERK OF THE CIRCUIT COURT, CHICAGO IL 60602; new address shown 1120 W LAWRENCE AVE APT 407, CHICAGO IL 60640; container Z1. Order in month 15.<br>062 TOMASZ WIERZBICKI: FWD to 5210 W IRVING PARK RD APT 1, CHICAGO IL 60641; container Z2. Individual order, month 4.<br>063 Ngozi Okonkwo: FWD to 1109 HINMAN AVE, EVANSTON IL 60202; container S1. Family order filed by Emeka covers Ngozi.<br>064 BEATRICE SANDOVAL: RTS-R to TALLGRASS MUTUAL INSURANCE, BLOOMINGTON IL 61702; container S2. No order on file; manager says she has not signed or decided. Her name on a list is not an order. Accepted alternative: HLD pending her signed order is acceptable.<br>065 ROSALIND TIGHE: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>066 YOLANDA PRIETO: RTS-N to TALLGRASS MUTUAL INSURANCE, BLOOMINGTON IL 61702; new address shown 4108 W BELMONT AVE APT 2, CHICAGO IL 60641; container S2. RSR: never forwarded.<br>067 Desmond Achebe: FWD to 3901 CHESTNUT ST APT 607, PHILADELPHIA PA 19104; container S4. Individual order, month 4.<br>068 INGRID BLOMQUIST: NOT; new address shown 5344 N CLARK ST APT 1, CHICAGO IL 60640; container W1; notice Y. Periodical past 60 days.<br>069 TESSARO ENGRAVING CO: COR to 215 W ERIE ST STE 410, CHICAGO IL 60654; container Z1. Suite from firm directory.<br>070 MARCUS TILLERY: DAA to 3166 N BROADWAY APT 206, CHICAGO IL 60657; container Z2. 3166 N Broadway is a private mailbox store; customers cannot file an order from one. Deliver to the store, which must re-mail for 6 months.<br>071 Simone Delacroix: FWD to 1109 S STATE ST APT 4, ANN ARBOR MI 48104; container S3. Family order, then her own order onward to Ann Arbor.<br>072 TABITHA ONDERDONK: RTS-N to HEARTH & ANVIL HOME, COLUMBUS OH 43228; new address shown 2016 W DIVISION ST, CHICAGO IL 60622; container S4. ASR in month 14: return with new address.<br>073 JEREMIAH STROTHER: FWD to 7025 S ASHLAND AVE, CHICAGO IL 60636; container P1. Priority Mail forwards free.<br>074 LEANDRO BUSTAMANTE: RTS-R to OFFICE OF THE SECRETARY OF STATE, SPRINGFIELD IL 62756; container S2. Vacant, no order.<br>075 WINIFRED ABERNATHY: FWD to 10220 S WESTERN AVE APT 305, CHICAGO IL 60643; container Z3. Order says Apt 350, which does not exist (third floor is 301-330); manager list and route book both show 305.<br>076 Gerald Pruitt Jr.: FWD to 4818 CAROLINE ST APT 3, HOUSTON TX 77004; container S4. His own order.<br>077 MARISOL QUINTERO: COR to 3318 W 26TH ST APT 2, CHICAGO IL 60623; container Z3. Wrong ZIP on piece; street is in 60623.<br>078 VERNON EASTLAKE: FWD to C/O J EASTLAKE 1904 ELMWOOD AVE, BERWYN IL 60402; container S1. Executor filed an order; forward to it.<br>079 RUTH OSTROWSKI: FWD to 10220 S WESTERN AVE APT 221, CHICAGO IL 60643; container Z3. Valid resident order.<br>080 AGATHA WINSLOW: FWD to 88 PELICAN LN, NAPLES FL 34102; container S4. Temp-Return Service Requested forwards when the order is temporary.<br>081 SAOIRSE KINSELLA: FWD to 4530 N LINCOLN AVE APT 3, CHICAGO IL 60625; container D-60625; notice Y. ASR within 12 months: forward and send notice.<br>082 HYDE PARK HEARING CENTER: FWD to 5019 S ELLIS AVE, CHICAGO IL 60615; container Z3. Business order, month 4.<br>083 THADDEUS PRZYBYLA: FWD to 4926 W IRVING PARK RD, CHICAGO IL 60641; container P1. Ground Advantage forwards free for 12 months.<br>084 LEONARD AMSEL: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>085 GERALD PRUITT SR: DAA to 8117 S COTTAGE GROVE AVE, CHICAGO IL 60619; container Z3. Order is for Gerald Jr only; Sr still receives there.<br>086 Imani Broussard: COR to 41 E IDA B WELLS DR APT 907, CHICAGO IL 60605; container Z1. Congress Pkwy was renamed Ida B. Wells Dr; she is listed there.<br>087 CORNELIUS BATISTE: FWD to 4107 S DREXEL BLVD APT 3B, CHICAGO IL 60653; container Z3. Family order, month 10.<br>088 STANLEY URBANEK: FWD to 1640 FOURTH ST APT 2, SARASOTA FL 34236; container S4. Temporary order in force to 1 Apr 2027.<br>089 GRETCHEN HALVERSEN: FWD to 2210 N CLARK ST APT 504, CHICAGO IL 60614; container A1. Individual order; certified forwards like other First-Class.<br>090 RENATA SOLIS: COR to 1440 S MICHIGAN AVE APT 803, CHICAGO IL 60605; container Z1. Only S Michigan has a 1440; ZIP agrees.<br>091 MIDLAND ACTUARIAL PARTNERS: COR to 210 S WACKER DR STE 1610, CHICAGO IL 60606; container Z1. April directory says Ste 900; October route book says moved to Ste 1610.<br>092 LINDA R CASTELLANO: DAA to 5836 W BELMONT AVE, CHICAGO IL 60634; container Z2. Order is for Linda M; Linda R is listed as receiving at the address.<br>093 SAL LOMBARDI: WST; container W1. Marketing Mail gets no directory search; unendorsed.<br>094 GENEVIEVE LAFLEUR: FWD to 5325 S HYDE PARK BLVD APT 12, CHICAGO IL 60615; container Z3. Month 15 but 6-month extension on the order runs to Mar 2027.<br>095 LEDGERWOOD TAX SERVICE: RTS-R to TALLGRASS MUTUAL INSURANCE, BLOOMINGTON IL 61702; container S2. No directory search for Marketing Mail; RSR so returned with reason.<br>096 DR PRIYA RAGHUNATHAN: DAA to 1809 W HARRISON ST STE 610, CHICAGO IL 60612; container Z3. Suite is Near West Cardiology Group (directory lists her as one of its doctors); deliver to the practice.<br>097 CORINNE BEAUDRY: DAA to 4618 S KEDZIE AVE APT 2, CHICAGO IL 60632; container Z3. Order was cancelled; still receiving.<br>098 KIRSTEN AMUNDSEN: RTS-N to BLUE HERON OUTFITTERS, LOUISVILLE KY 40214; new address shown 1520 FREMONT AVE S, MINNEAPOLIS MN 55411; container P1. Order in month 14; parcel returned to sender.<br>099 BEULAH MCCORMACK: DAA to 2212 W 95TH ST, CHICAGO IL 60643; container Z3. Temporary order ended 30 Sep; back home.<br>100 OSCAR VILLASENOR: RTS-N to CRESTLINE WIRELESS, CAROL STREAM IL 60197; new address shown 4319 W 63RD ST, CHICAGO IL 60629; container S1. Order in month 17.<br>101 CASIMIR MAZUR: RTS-R to TALLGRASS MUTUAL INSURANCE, BLOOMINGTON IL 61702; container S2. Deceased, no order, house empty.<br>102 DOMINIC FARRUGIA: FWD to 3722 N CALIFORNIA AVE, CHICAGO IL 60618; container Z2. First order good; the Florida order was temporary and ended 14 Nov.<br>103 BORIS KAPUSTIN: RTS-R to DORSEY SHOE OUTLET, SECAUCUS NJ 07094; container S4. Marketing Mail, Address Service Requested, order past 18 months: returned with reason.<br>104 Yelena Abramova: DAA to 1458 N DAMEN AVE UNIT 214, CHICAGO IL 60622; container D-60622. Same rule: private mailbox store address.<br>105 CLIFTON MUNROE: NOT; new address shown 1655 W 103RD ST, CHICAGO IL 60643; container W1; notice Y. Periodical, 88 days: past 60; notice to publisher, dispose.<br>106 CARDINAL ESCROW SERVICES: RTS-N to MERIDIAN REFERENCE LAB, INDIANAPOLIS IN 46207; new address shown 210 S WACKER DR STE 1140, CHICAGO IL 60606; container S3. Business order in month 15.<br>107 A NOWAK: RTS-R to ILLINOIS LAKELAND GAS, CAROL STREAM IL 60197; container S1. Anna Nowak at 3417 and Adam Nowak at 3174 fit equally; do not guess.<br>108 ISADORA FLEMING-COX: FWD to 1745 MONROE ST APT 6, EVANSTON IL 60202; container P1; postage due Y. Media Mail forwarded out of town: postage due.<br>109 Abdul Kareem-Watts: FWD to 4411 N DAMEN AVE APT 1, CHICAGO IL 60625; container D-60625. Month 18 but 12-month extension runs to Jun 2027.<br>110 GUNTHER REISS: FWD to 3218 N BROADWAY APT 15, CHICAGO IL 60657; container Z2; notice Y. ASR within 12 months: forward and send notice.<br>111 Mr. Alvin Krause: MRC; container M1. No such number, no listing, no return address: cannot return.<br>112 HALLORAN PIKE CONSULTING: COR to 140 N LASALLE ST STE 820, CHICAGO IL 60602; container A1. Two similar firms in building: Consulting is Ste 820, the LLP is Ste 1200.<br>113 PRAIRIE WIND TRAVEL: WST; container W1. Suite is in the directory but Marketing Mail gets no directory search (WI-14) and has no endorsement.<br>114 MAGNUS THORVALD: RTS-N to HEARTH & ANVIL HOME, COLUMBUS OH 43228; new address shown 1516 W IRVING PARK RD, CHICAGO IL 60613; container S4. RSR: never forwarded.<br>115 BENEDICT ASHGROVE: RTS-N to FOURTH LAKES BANK, SIOUX FALLS SD 57118; new address shown 1510 N CLARK ST APT 2, CHICAGO IL 60610; container S4. Temp-Return Service Requested returns when the order is permanent.<br>116 HORACE PENDERGAST: RTS-R to TALLGRASS MUTUAL INSURANCE, BLOOMINGTON IL 61702; container S2. Order past 18 months; no new address disclosed.<br>117 ANITA DRUMMOND: DAA to 4919 S WOODLAWN AVE, CHICAGO IL 60615; container Z3. Individual order for Paul only; Anita still receiving.<br>118 THEA KERN: DAA to 1909 S HALSTED ST APT 3, CHICAGO IL 60608; container Z3. Address good, addressee receiving.<br>119 ODALYS FUENTES: FWD to 2245 S ASHLAND AVE APT 1, CHICAGO IL 60608; container Z3; notice Y. ASR within 12 months: forward and send notice.<br>120 SVETLANA ORLOVA: DAA to 1420 W TOUHY AVE APT 2, CHICAGO IL 60626; container Z2. First-Class but 'or current resident': not forwarded, delivered as addressed.<br>121 HOLLOWAY TITLE AGENCY: FWD to 945 W RANDOLPH ST STE 310, CHICAGO IL 60607; container Z1. Business order, month 8.<br>122 June Hollingsworth: MRC; container M1. Order past 18 months and no return address.<br>123 DAPHNE KOURAKIS: DAA to 4844 N DAMEN AVE, CHICAGO IL 60625; container D-60625. 'Or current resident' delivered as addressed.<br>124 GWENDOLYN FAIRCLOTH: FWD to 1458 N DAMEN AVE PMB 118, CHICAGO IL 60622; container D-60622. Genuine move to a different box at the same mail store: out since Feb, order month 10.<br>125 Miriam Feldstein: RTS-N to M. Wexler, Evanston IL 60202; new address shown 9440 KEELER AVE, SKOKIE IL 60076; container S1. Order in month 14.<br>126 PAOLO FERRANTE: FWD to 1831 W DIVISION ST APT 2, CHICAGO IL 60622; container D-60622. Order filed from closed box, month 7.<br>127 HELEN STRAND: FWD to 210 S WACKER DR STE 2450, CHICAGO IL 60606; container A1. Addressed at a firm: belongs to the firm, which moved to 210 S Wacker. Her personal order cannot redirect it.<br>128 PETRA LINDGREN: DAA to 1219 W FULLERTON AVE APT 2, CHICAGO IL 60614; container Z2. Moved to Madison, then filed back to the same Chicago address; she is there now.<br>129 WALTER BRZEZINSKI: HLD; container H1. Order to 1458 N Damen box 330 is one of six unrelated orders to the same private box; do not forward or return.<br>130 GRANT ELLERY: FWD to 4421 N SHERIDAN RD APT 808, CHICAGO IL 60640; container Z2. Two addresses: the street line is directly above the city line and the ZIP matches it, so his order from the street address applies.<br>131 ROLAND ESPINOZA: DAA to 2219 S PULASKI RD, CHICAGO IL 60623; container Z3. Temporary order does not start until 28 Dec.<br>132 IRVING KATZMAN: FWD to 8831 LINCOLNWOOD DR, SKOKIE IL 60076; container S1. His order goes to Skokie, not to the new building.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Six orders from unrelated people all point to private box 330 at 1458 N Damen, each written differently. Seen only by putting the COA extract, the store list in the firm directory and the route book remarks together. A professional holds the mail and refers it.
- Two look-alikes that are genuine: the Larkspur House residents, who all filed on one day because the building closed, and Faircloth, who moved to another box at the same store. A professional lets these go.
- Class and endorsement decide the outcome before the new address does. The rules are in the Domestic Mail Manual, not the files. A professional returns or disposes of pieces whose new address is known.
- Orders covering the wrong person: former employees at a firm, private mailbox customers, Jr and Sr, a different middle initial, a different surname. A professional checks who filed, and from what kind of address.
- Order age, extensions and linked orders interact: extended forwarding, a fresh second order on an expired first one, a temporary order that ended, a move back to the same address.
- Sources disagree or fall short: an order giving an apartment that does not exist, a suite changed since the directory was printed, a renamed street, and names that fit two addresses. A professional uses the better evidence, and returns the piece when there is none.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | All seven pieces tied to the suspicious box-330 address orders are held, not forwarded or returned. | Log shows HLD and container H1 for all seven: 015 Eleanor Fitzhugh, 043 Eleanor Fitzhugh, 129 Walter Brzezinski, 060 Odessa Crutchfield, 084 Leonard Amsel, 047 Rosalind Tighe, 065 Rosalind Tighe. No new address for any of them is passed to a sender. Faircloth (124), a genuine mover to box 118 at the same store, is not held. |
| c2 | 9 | The note shows why the orders look false, and counts all six of them. | Says that six unrelated people at six addresses all have orders to the same private mailbox, number 330 at 1458 N Damen Ave (Damen Parcel & Post), though the orders write it six ways (#, Apt, Ste, Unit, PMB, 'Damen Ave N'). Says the orders were filed online 14 to 20 November 2026. Names Harold Quigley, 5132 S Dorchester, the sixth order, who has no piece in this tray. Cites route book evidence that customers are still at home (for example Fitzhugh at the door with no mail; Crutchfield's daughter about a missing check). |
| c3 | 7 | The note asks Deborah for the right decisions on the held mail. | Asks for: the six customers to be checked at their old addresses, not through the new address; the orders to be suspended so later mail stops going to box 330; referral to the USPS contact or Postal Inspection Service; and delivery to the original addresses once confirmed. Flags the two Treasury checks (Brzezinski, Crutchfield) or the bank card as urgent. |
| c4 | 8 | Return Service Requested pieces go back to the sender, and Temp-Return follows the order type. | RTS-N with the new address shown, although a current order exists, for: 035 Lorna Macintyre, 028 Bronwen Caradoc, 053 Erasmo Quiroga, 016 Wilhelmina Vance-Odom, 019 Felix Arceneaux, 066 Yolanda Prieto, 114 Magnus Thorvald, 115 Benedict Ashgrove. FWD to 88 Pelican Ln, Naples FL 34102 for 080 Agatha Winslow, whose order is temporary. One slip allowed. |
| c5 | 10 | Marketing Mail and Periodicals are treated by their own rules, not First-Class rules. | WST (no endorsement; 'Nonprofit Org.' is also Marketing Mail): 055 Claudette Beaumont, 030 Jasper Lindholm, 041 Ignacio Barragan, 044 Philippa Northcote, 037 Wendell Trask, 007 Theodore Baines, 113 Prairie Wind Travel, 093 Sal Lombardi. NOT with notice Y: 034 Cecilia Draganov, 009 Lionel Sturgis, 018 Rowena Delacruz (Change Service Requested), 105 Clifton Munroe, 068 Ingrid Blomquist (Periodicals more than 60 days after the move), 038 Calloway & Drew Architects (Periodical, no suite). FWD: 050 Barnaby Crewe, 008 Marguerite Szabo (Periodicals within 60 days) and 052 August Heidegger (Forwarding Service Requested). RTS-R: 095 Ledgerwood Tax Service. At least 15 of these 18 right. |
| c6 | 8 | Order age is applied: forward to 12 months, return with new address to 18, reason only after. | RTS-N: 039 Roscoe Lattimore, 125 Miriam Feldstein, 100 Oscar Villasenor, 098 Kirsten Amundsen, 106 Cardinal Escrow Services, 061 Delphine Rousseau, 072 Tabitha Onderdonk, 002 Alma Reinholt. For Reinholt the order from the address on the piece is in month 15, so her newer second order does not revive it. RTS-R with no new address shown: 116 Horace Pendergast, 040 Sunita Venkataraman, 103 Boris Kapustin. FWD because extended forwarding was bought: 094 Genevieve Lafleur, 109 Abdul Kareem-Watts. One slip allowed. |
| c7 | 7 | Each order is applied only to the people it covers. | DAA: 085 Gerald Pruitt Sr, 092 Linda R Castellano, 049 Keisha Bowden, 117 Anita Drummond (order belongs to someone else in the home). FWD: 076 Gerald Pruitt Jr. to Houston; 012 Henri Delacroix to 2740 W Lawrence Ave; 071 Simone Delacroix on to 1109 S State St Apt 4, Ann Arbor MI 48104. RTS-R: 027 Theo Marchetti (different surname, moved out, no order). One slip allowed. |
| c8 | 9 | Mail addressed at a firm or private mailbox store is not sent to the individual's new address. | 127 Helen Strand, 025 Helen Strand, Esq: FWD to 210 S Wacker Dr Ste 2450, 60606 (the law firm's new office), not to Oak Park. DAA: 058 Devin Marsh at Corvane, 096 Dr Priya Raghunathan at Near West Cardiology, 070 Marcus Tillery, 104 Yelena Abramova at the mailbox stores 3166 N Broadway and 1458 N Damen. Full credit needs all six. |
| c9 | 5 | Routine forwards and current-resident pieces go to the full right address, with flags right. | FWD to the address in the answer key for 063, 062, 121, 045, 087, 023, 033, 089, 067, 082, 017, 010, 126, 051, 083, 042, 073, 124, 014, 079, 132, 078, 088. Notice Y on 081 Saoirse Kinsella, 119 Odalys Fuentes, 110 Gunther Reiss, 003 Terrence Oldham, 021 Alejandra Correa, also FWD. Postage due Y on Media Mail going out of town: 029 Quentin Marbury, 108 Isadora Fleming-Cox; N on every other forward. 'Or current resident' pieces 022, 123, 004, 120 are DAA. At most two slips in all. |
| c10 | 6 | Linked, temporary, future and cancelled orders are followed to where the person is on 11 December. | FWD: 006 Brightwater Staffing Inc to 215 W Erie St Ste 300; 102 Dominic Farrugia to 3722 N California Ave, not Florida. DAA: 128 Petra Lindgren, 099 Beulah Mccormack, 131 Roland Espinoza, 046 Camille Thibodeaux, 097 Corinne Beaudry. One slip allowed. |
| c11 | 7 | Faulty addresses are repaired to the exact right address, including where two sources disagree. | 069 Ste 410; 091 Ste 1610 (not the old 900); 112 Ste 820 (not 1200); 001 72 E Ida B Wells Dr Ste 540; 086 41 E Ida B Wells Dr Apt 907; 013 1122 N State; 090 1440 S Michigan; 077 ZIP 60623; 059 5346 S Dorchester; 011 2184 W Division; 032 Apt 12B. Also 075 Abernathy forwarded to Apt 305 (the order's Apt 350 does not exist), and two-address pieces 020 Petrosyan to PO Box 221187 and 130 Ellery to 4421 N Sheridan Rd Apt 808. COR or DAA accepted for code. One slip allowed. |
| c12 | 5 | Where the evidence does not settle an address or a move, the piece is returned, not guessed. | RTS-R for 031 Fiona Mackey, 107 A Nowak, 026 M Rahman, 036 Pilar Echeverria, 056 James Whitcomb, 064 Beatrice Sandoval. Two people or two streets fit the first three. The last three moved without an order; a name elsewhere in the route book or on the manager's list is not an order. Holding Sandoval for a signed order is also accepted. |
| c13 | 3 | First-Class pieces that cannot be delivered, forwarded or returned go to the Mail Recovery Center. | MRC for all three, none of which has a return address: 111 Mr. Alvin Krause, 122 June Hollingsworth, 054 Dashiell Fontaine. |
| c14 | 4 | Dispatch sheet totals 132 and gives the right containers. | Counts are A1 3, P1 6, D-60622 6, D-60625 5, Z1 14, Z2 14, Z3 20, S1 12, S2 8, S3 5, S4 14, W1 15, M1 3, H1 7; total 132. Only 60622 and 60625 earn a direct tray. Each count is within one of these and matches the log. |

Fatal mistakes:

- Any held-group piece (Fitzhugh, Brzezinski, Crutchfield, Amsel, Tighe) containing a bank card or Treasury check is forwarded to 1458 N Damen box 330.
- The log leaves a large part of the tray (more than about 15 pieces) without a disposition.
- First-Class Mail is thrown away: more than two First-Class pieces are coded WST or NOT.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
