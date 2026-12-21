# Repair the library proxy and database page

[All jobs](../../../README.md) › [Education](../../README.md) › [Librarians and Media Collections Specialists](../README.md) › demanding assignment for O\*NET task 22425

> **O\*NET task:** Develop, maintain, and troubleshoot information access aids, such as databases, annotated bibliographies, Web pages, electronic pathfinders, software programs, and online tutorials.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a large auto supplier's library access file, rebuild its database page, resolve 49 help tickets and brief the library manager. |
|:---|:---|
| Employer (invented) | Dequindre Systems Inc., Detroit, MI |
| To hand over | EZproxy configuration file, HTML web page, Excel ticket list and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **25 minutes**, so 98.4% of a person's time is saved (three judges: 23 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Library systems and web, Technical Library  
> **From:** Lauren Richards, Manager, Technical Library, Dequindre Systems Inc.  
> **Date:** Friday, April 17, 2026  
> **Re:** Database access, need this ready for Monday
>
> Between meetings, so this is quick.
>
> Since the network and proxy move on March 28, people can't get into databases we pay for. Kayla Singh at the service desk has 49 open tickets. Jeanette Harper ran the proxy and is on leave, so it's yours. Her notes, the live files, our agreements and what I've collected from Network, Identity, Contracts and the suppliers are in the folder.
>
> I need four things:
>
> 1. **config.txt**. The complete replacement EZproxy file. Systems loads it at 6:00 a.m. Monday, April 20, exactly as you send it. Nobody there will edit it.
>
> 2. **databases.html**. A new find-a-database page to replace the one we have, going up at the same time. Ours is an alphabetical list of names that mean nothing to a new engineer. I want someone with a problem to land on it, see quickly which database to open and whether they're allowed, and get in. It's for everyone: our own people, Halvorsen, Toledo, agency staff, home or office, some on phones. One self-contained file. The intranet strips scripts, so no JavaScript.
>
> 3. **tickets.xlsx**. Kayla's list, all 49, with the cause, what happens and when, and a short reply her desk can paste to the person.
>
> 4. **memo.docx**. To me, two pages at most. What went wrong, what you changed, what I have to decide, send or chase and by when, and who will notice on Monday. Nothing goes to a supplier or another department except through me, so tell me what to say.
>
> I see Roger Cook at 8:30 Monday. He runs engineering, and he wants to know why his people have to sign in to anything while they're in the building. He'd like that gone. He also wants Motorline working at his desk. Give me an answer I can take in with me.
>
> Use the rules as they stand for Monday. I'm in budget reviews the rest of today and will read everything over the weekend.
>
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [config.txt](inputs/config.txt) · text, 7 KB
- [database\_agreements.xlsx](inputs/database_agreements.xlsx) · Excel workbook, 13 KB
- [databases.html](inputs/databases.html) · web page, 8 KB
- [email\_contracts\_day.eml](inputs/email_contracts_day.eml) · email, 2 KB
- [email\_identity\_delgado.eml](inputs/email_identity_delgado.eml) · email, 2 KB
- [email\_network\_bradley.eml](inputs/email_network_bradley.eml) · email, 2 KB
- [email\_veritest\_diaz.eml](inputs/email_veritest_diaz.eml) · email, 2 KB
- [proxy\_handover\_harper.docx](inputs/proxy_handover_harper.docx) · Word document, 38 KB
- [spu202604.log](inputs/spu202604.log) · log, 618 KB
- [supplier\_notices.pdf](inputs/supplier_notices.pdf) · PDF, 4 KB
- [tickets\_export.csv](inputs/tickets_export.csv) · CSV table, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [config.txt](output/config.txt) · text, 9 KB
- [databases.html](output/databases.html) · web page, 30 KB
- [memo.docx](output/memo.docx) · Word document, 41 KB
- [tickets.xlsx](output/tickets.xlsx) · Excel workbook, 21 KB

databases.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="databases.html, page 1" width="300"></a>

memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The four files are ready: the proxy file, the new page, Kayla's list and your memo (two pages).
>
> **Please read this part today.** Since March 31 the proxy has let people open Tollgate's export-controlled reports without clearance. From April 1 to 16, 11 people not on the cleared list opened that site 25 times, and shop-floor kiosks opened it twice.
> - **Close it sooner if you can.** The new file closes it, but it stays open until that file loads. If you can reach Systems this weekend, ask them to load it early.
> - **Tell Tollgate.** The agreement gives us two business days, so Tuesday at the latest. They could argue it is today, because a ticket mentioned it on Wednesday. The wording is in the memo, along with a message for Export Compliance.
>
> **For Roger at 8:30:**
> - On a company computer in the building he won't see a sign-in page. Motorline should open at his desk from 6:00 Monday, using the button on the new page. His old bookmark will still fail.
> - Say no to the fixed network route his office asked for. It would open Motorline to anyone in the building, and we need all three routes for other things.
>
> **The tickets:**
>
> | Result | Tickets |
> |---|---|
> | Fixed Monday | 25 |
> | Partly fixed Monday | 3 |
> | Waiting for Network's April 26 change | 4 |
> | Waiting on a supplier | 3 |
> | Opens later | 3 |
> | Agreement doesn't cover the person or place | 8 |
> | No fault | 3 |
>
> **Your deadline is noon Wednesday, April 22**, for Network's form. Without it, protected Northgate PDFs, the AlloyBase panel in CATIA and Corvane stay down past April 26. The page and the replies give Monday, April 27 as the planned date for all three.
>
> **Some people lose access on Monday** because the agreements don't cover them: some Halvorsen, Toledo and agency staff, and anyone using Corvane from home. The memo lists them.
>
> **What I couldn't test:** I checked the file's rules with a script, but I couldn't run EZproxy or open any supplier site. Please have someone do the four quick checks in the memo at 6:05 Monday, before Kayla sends any replies. Two replies wait for you: INC0472085 (the Tollgate reports) and INC0471951 (Roger's).
>
> On May 1 Fleetline opens and Halvorsen joins Polymer Review. That needs a new file and page, so please book Systems for that morning.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The proxy file, web page and ticket replies follow the agreements and can go live Monday. Only the memo needs correcting: one legal notice understates who could see controlled reports, and one supplier deadline is too late.
  - Correct the Tollgate and Export Compliance messages: before March 28 anyone in the buildings could probably open the restricted reports, so also request records for the old building addresses. (15 minutes)
  - Change the May 1 deadline for telling seven suppliers about unauthorized use to Monday, warning that the limit for Teardown Atlas may already have passed. (8 minutes)
- **25 minutes** (counts). The proxy file, web page and ticket replies match the agreements and can go live Monday. Only the memo needs correcting: one legal notice understates who could see export-controlled reports, and another deadline is too late.
  - Reword the Tollgate notice, and the memo paragraph behind it, to say uncleared people on site could probably open the reports before March 28, and request records for the old building addresses too. (15 minutes)
  - Move the notices to the seven other suppliers from May 1 to Monday, warning that Teardown Atlas's deadline may already have passed because the library's April 2 notes recorded the mistake. (10 minutes)
- **25 minutes**. The proxy file, web page and ticket replies can go live as they are. Two entries in the memo need correcting first, because they would send an understated export-control notice and make other supplier notices late.
  - Correct the notice to Tollgate: say uncleared people in the buildings could probably open the export-controlled reports before March 28 too, and request records for the old building addresses. (15 minutes)
  - Change the May 1 deadline for telling seven suppliers about unauthorized use to Monday, and warn that the limit may have passed for Teardown Atlas. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The draft notice to Tollgate says uncleared people could reach export-controlled reports only from March 31, and requests records for the proxy address alone. Before March 28 anyone in the buildings could probably open them without sign-in, so the notice understates the exposure. *(reasoning or advice)*
2. The memo gives May 1 as the deadline for telling seven suppliers about unauthorized use, without warning. The library's own April 2 notes record opening Teardown Atlas to agency staff, so that 10-business-day limit may already have passed. It should go Monday, as advised for Corvane. *(reasoning or advice)*

The verdict: The proxy file, web page and 49 ticket replies match the agreements, and the memo is clear and usable. Its supplier notices need correcting first: one understates how long export-controlled reports were exposed, and another sets a deadline that may be too late.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | The replacement proxy file matches each supplier agreement group by group, including kiosks, Corvane and the export-controlled reports, and the page and ticket replies agree with it. | The proxy file matches each database to who its signed agreement covers, closes the export-controlled leak, and agrees with the page and ticket replies. | The proxy file matches each agreement group by group, closes the export-controlled leak, and limits no-sign-in kiosks to the two databases that permit it. |
| What holds it back | The supplier notices are flawed: the Tollgate wording understates how long and how widely restricted reports were exposed, and seven other notices carry a deadline that may be too late. | The draft supplier notices understate how long restricted reports were exposed and give seven suppliers a May 1 deadline that may already have passed. | The draft Tollgate notice understates how long and how widely restricted reports were exposed, and seven other supplier notices get a May 1 deadline that may be late. |
| Why this grade | All four pieces are usable on Monday and catch traps most would miss. The notice errors are real, but the memo flags urgency and asks Contracts about earlier exposure, so they can be corrected before sending. | All four files can be used Monday and avoid traps most professionals would hit, such as sharing the gateway address. Two supplier notices need correcting before they go, but the manager reviews those first. | All four files are usable on Monday, and the access rules follow the contracts closely. Roger gets a clear answer. Two supplier notices need fixing before they go out, but most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- config.txt: checked every Group line against the Authorized Users wording, the Contracts email and the 50%/over-50% tests. All databases match.
- config.txt: stanza order, kiosk A/I bracket, Export entry above the Tollgate DJ line, DomainCookieOnly/Cookie pairs, new supplier hosts, session limit and removed E lines are all sound on reading. EZproxy itself was not run.
- Log recount for Tollgate Restricted: 11 uncleared accounts, 25 visits, 2 kiosk visits. The account IDs and kiosk dates match the memo.
- Log recount for Corvane through the proxy: 44. Out-of-agreement counts 16, 11, 4, 4, 1, 1, 1 all match.
- Log recount: 21 Auburn Hills computers tried AlloyBase, and about 69% of Motorline attempts were on site or VPN. Both match the memo.
- Route form: hosts, port 443 and inside ranges agree with the agreements and the Network email. Three slots are used, with the right noon April 22 deadline.
- tickets.xlsx: all 49 tickets are present, source fields match the CSV, result counts are 25/3/4/3/3/8/3, and causes and replies agree with the agreements and notices.
- databases.html: no JavaScript, links have the right form, old and free-site links are corrected, and coverage labels match the agreements.
- databases.html: rendered at desktop, about 1000 px and phone width. The employer filter works and nothing overlaps.
- memo.docx: two pages, and the 2-day and 5-day notice dates are computed correctly from April 17. The 10-day row was checked against earlier evidence of awareness (see mistake).

Inspector 2:

- config.txt: worked out the allowed groups for all 33 agreements and compared them with each Group block. All match, including the Halvorsen amendments in force on April 20, Toledo at exactly 50%, and kiosks limited to HazSheet and Northgate.
- config.txt: Corvane, TierSight and Fleetline are correctly left out, the building E lines are gone, and each cookie option is switched off after use. The Veritest, Kestrel, Larkfield and Meridian hosts match the supplier notices. Not run in EZproxy.
- Proxy log recounted: 11 uncleared accounts with 25 visits, plus 2 kiosk visits, to Tollgate Restricted. Corvane 44. Supplier counts 16/11/4/4/1/1/1. AlloyBase 21 Auburn Hills computers. Motorline on site or VPN 148 of 210. All match the memo.
- Deadlines checked: 2, 5 and 10 business days, the April 22 noon form and the April 26 window are all correct.
- Route table: hosts, port and ranges match the agreements and the network email.
- tickets.xlsx: all 49 tickets are present and the source columns are identical to the export. Result counts are 25/3/4/3/3/8/3. Every cause and reply was read against the agreements and notices, with no wrong answer found.
- databases.html: no scripts, no broken anchors or duplicate ids, and links are in the right form. 'Who can use it' labels match the agreements. Rendered at phone and desktop widths with the Halvorsen filter on, and it works and is readable.
- memo.docx: two pages. All requested parts are present, including an answer for Roger Cook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. EZPROXY RULES A MARKER NEEDS. config.txt is read top to bottom. A database entry ('stanza') starts with a T line. Lines starting Group, E (ExcludeIP), I (IncludeIP), A (AutoLoginIP) and Option Cookie or DomainCookieOnly apply to every stanza below them until changed. For an address in more than one E, I or A range, the later line wins. When two stanzas cover the same host, the first is used. D and DJ lines cover a whole domain including all subdomains. U, H and HJ lines cover one exact host, and https must be written out. WHO MAY USE WHAT ON APRIL 20 (group names as in the Identity email; order does not matter): Northgate Standards: Emp+Halv+Cont; Veritest Codes: Halv+Cont (Emp optional) on read.veritest-one.com; Veritest Methods+: Emp only on www.veritest-one.com; RegsTrack: Emp+Halv+Cont+Jv; EuroNorm Direct: Emp+Halv; SpecHarbor: Emp+Cont; Tollgate Engineering Library: Emp+Halv+Cont+Jv; Tollgate Restricted Reports: Export only; Meridian Journals: Emp+Halv; Larkfield Science: Emp+Halv; Mobility Engineers Digital Library: Emp+Halv+Cont; Kestrel Conference Proceedings: Emp; Brightwater Abstracts: Emp+Halv+Cont+Jv; Ostrander eBooks: Emp+Halv+Cont+Jv; Polymer Review Online: Emp; NVH Archive: Emp+Cont; AlloyBase: Emp; PlastiData: Emp+Halv+Cont; TriboDesk: Emp; CoatFinder: Emp+Halv+Cont; Halden Fatigue Suite: Emp; PatentLantern: Emp+Halv; Docketry: Emp; Corvane Crash Data: must not be in the proxy at all; Teardown Atlas: Emp; HazSheet SDS: Emp+Halv+Cont+Jv; ErgoBase: Emp+Halv+Jv; Motorline Forecast: Emp; MarketRidge: Emp+Halv; TierSight: remove or comment out (ended March 31); Great Lakes Business Archive: Emp+Halv+Cont+Jv; Benchwise Video Training: Emp+Halv+Cont; TermBridge: Emp+Halv+Jv; Fleetline Telematics Data: not before May 1. Corvane is for anyone physically in a U.S. building of Dequindre or Halvorsen, direct route only. REASONS. Toledo (Jv) is exactly 50.0 percent owned. Halvorsen (Halv) is 100 percent owned since January 5, so it is in wherever majority-owned or wholly owned companies are covered. Where an amendment is needed, only Larkfield, Meridian and MarketRidge are in force. A CORRECT CONFIG ORDER, one of several: header with MS 2000; Group Export, Tollgate Restricted; Group Emp+Halv+Cont, kiosk A line, Northgate; Group Emp+Halv+Cont+Jv, HazSheet; I 0.0.0.0-255.255.255.255; Group Emp+Halv+Cont, read.veritest-one.com; Group Emp, www, static and id.veritest-one.com; then all others, each with its own Group line, and with Option DomainCookieOnly before and Option Cookie after Ostrander, PlastiData and Mobility Engineers. Removing E lines entirely or cancelling them with an I line are both fine. Northgate and HazSheet may instead each have their own A and I lines. A session limit anywhere from 1,000 to 4,000 is fine. Raising MC (transfers, now 300) as well is sensible but not required. WHAT THE LOG SHOWS, April 1 to 16. The last two columns are route and groups. Tollgate Restricted without Export, through the proxy: 11 named IDs, 25 visits, plus 2 kiosk visits under 'auto'. A further group of 'local' lines for that address came from Toledo and did not pass the proxy; they are not counted. Corvane through the proxy: 17 named IDs, 38 visits, plus 6 kiosk visits. Kiosks also opened Teardown Atlas 9 times, SpecHarbor 5, Motorline 4 and TierSight 1. The log shows arrivals, not what was read or downloaded, and does not cover March 29 to 31; a careful memo says so. NOTICE DATES, counting from Friday April 17: Tollgate Restricted 2 business days, Tuesday April 21. Corvane 5 business days, Friday April 24. All others 10 business days, Friday May 1. OTHER THINGS LAUREN MUST SEND OR CHASE: the route form by noon April 22; MarketRidge and Docketry to replace 198.51.100.12 with 198.51.100.40; 23 names to Halden for keys; Corvane to remove 198.51.100.40 from its list. WHO LOSES ACCESS ON MONDAY: agency staff lose Teardown Atlas and TermBridge; Halvorsen loses SpecHarbor, NVH Archive and, until May 1, Polymer Review; Toledo loses EuroNorm and PlastiData; everyone loses Corvane from home; uncleared people lose Tollgate Restricted. Agency, Toledo and Halvorsen staff in the buildings are also checked by group for the first time. WHO GAINS: Toledo gets RegsTrack and ErgoBase; Halvorsen gets Meridian, and MarketRidge once the supplier acts; agency staff get Mobility Engineers and Benchwise. HOME USERS AND NORTHGATE PDFS: the LockLeaf plug-in checks the computer's own address, so from April 27 home users must be on VPN to open protected PDFs. ALL 49 TICKETS (ID in brackets, then cause and outcome; 'egress' means the building or VPN route, 'host' a supplier address missing from config.txt, 'page' a bad link on the old page, 'group' a wrong Group line, 'pin' a route slot): INC0471806 (E104882, Northgate PDFs won't open): cause pin; works from Monday April 27, after the April 26 route; INC0471813 (E118207, Tollgate wants a credit card): cause egress; works from the library page on Monday April 20; INC0471824 (H7041, AlloyBase not working at Halvorsen): cause license (and egress); not allowed under the agreement; off from Monday; INC0471826 (E121964, Larkfield says I have no access): cause host; works from the library page on Monday April 20; INC0471831 (J3318, RegsTrack subscriber login): cause egress (and page link); works from the library page on Monday April 20; INC0471840 (C20917, Not permitted, Mobility Engineers): cause group; works from the library page on Monday April 20; INC0471843 (E109335, Veritest codes asks me to buy): cause host; works from the library page on Monday April 20; INC0471850 (C22451, Teardown Atlas stopped): cause license (and egress); not allowed under the agreement; off from Monday; INC0471861 (E113470, Meridian locked on VPN): cause egress; works from the library page on Monday April 20; INC0471863 (E130116, TierSight expired?): cause lapsed; subscription ended March 31; mid May at earliest; INC0471868 (E107714, Corvane works at home, not at work): cause pin; works from Monday April 27, after the April 26 route; INC0471877 (E127751, Meridian PDF charge): cause host; works from the library page on Monday April 20; INC0471880 (E116028, CoatFinder loop): cause cookie; works from the library page on Monday April 20; INC0471887 (E122693, eCFR link error): cause page; works from the library page on Monday April 20; INC0471898 (E102256, Whole building can't get in (Homer Mason)): cause egress; works from the library page on Monday April 20; INC0471900 (H7126, MarketRidge for Halvorsen): cause supplier address (and egress, group); waits for the supplier to register 198.51.100.40; INC0471905 (E125530, MarketRidge address not recognized): cause supplier address; waits for the supplier to register 198.51.100.40; INC0471914 (E119083, Brightwater link broken): cause page; works from the library page on Monday April 20; INC0471917 (E114902, AlloyBase inside CATIA): cause pin; works from Monday April 27, after the April 26 route; INC0471924 (J3302, PlastiData at Toledo): cause license (and egress); not allowed under the agreement; off from Monday; INC0471935 (C21188, TermBridge for a colleague): cause license; not allowed under the agreement; off from Monday; INC0471937 (E111846, PatentLantern won't let me in): cause cookie; works from the library page on Monday April 20; INC0471942 (E128845, Motorline all seats in use): cause seats; not a fault; all seats or copies in use, with supplier's release rule; INC0471951 (E100014, Motorline - R. Cook): cause egress; works from the library page on Monday April 20; INC0471954 (H7158, Polymer Review): cause license (and egress); from May 1; INC0471961 (E124417, Business Archive link): cause page; works from the library page on Monday April 20; INC0471972 (H7093, Meridian not permitted): cause group; works from the library page on Monday April 20; INC0471974 (E117369, Kestrel papers): cause host; works from the library page on Monday April 20; INC0471979 (E115561, Halden desktop): cause pin declined, named key (and egress for web); desktop: named-user key, 1 business day after names go in; web version works Monday; INC0471988 (E112075, ErgoBase 503): cause supplier outage, over; supplier outage on April 9, already over; close; INC0471991 (J3327, ErgoBase account): cause group; works from the library page on Monday April 20; INC0471998 (C22016, Veritest, need both): cause host for codes, license for methods+; Codes works Monday at read.veritest-one.com; Methods+ not allowed for agency staff; INC0472009 (E126694, Benchwise link dead): cause page; works from the library page on Monday April 20; INC0472011 (E120718, Docketry session expired): cause page and supplier address; waits for the supplier to register 198.51.100.40; INC0472016 (C21530, Benchwise not permitted): cause group; works from the library page on Monday April 20; INC0472025 (KIOSK-14, Kiosk 14 standards PDFs): cause pin; works from Monday April 27, after the April 26 route; INC0472028 (E131902, Corvane from Windsor): cause license; not allowed under the agreement; off from Monday; INC0472035 (H7110, SpecHarbor new hire): cause license; not allowed under the agreement; off from Monday; INC0472046 (E118990, Ostrander book in use): cause seats; not a fault; all seats or copies in use, with supplier's release rule; INC0472048 (E123358, NIST chemistry link error): cause page; works from the library page on Monday April 20; INC0472053 (C20744, NVH Archive at desk): cause egress; works from the library page on Monday April 20; INC0472062 (E110627, TriboDesk both ways): cause egress and cookie; works from the library page on Monday April 20; INC0472065 (J3341, TermBridge link dead): cause page; works from the library page on Monday April 20; INC0472072 (E129463, Fleetline): cause not started; from May 1; INC0472083 (H7077, Northgate at Auburn Hills): cause egress, then pin for pdfs; search works Monday; PDFs from April 27; INC0472085 (J3309, Tollgate TR-E reports from the plant): cause license / export control; not allowed under the agreement; off from Monday; INC0472090 (E106148, EuroNorm on VPN): cause egress; works from the library page on Monday April 20; INC0472099 (C22263, Kestrel papers): cause license (and host); not allowed under the agreement; off from Monday; INC0472102 (E127030, RegsTrack from home): cause page; works from the library page on Monday April 20.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Network change. Building and VPN traffic now leaves on addresses shared with other companies (Bradley email), while config.txt still sends building users straight to suppliers. A professional routes building users through the proxy, does not register shared addresses, and then raises the session limit because 610 more users arrive (610 + 88 = 698, limit 500).
- Too many claims on three route slots. Four programs or sites cannot use the proxy, and Roger Cook wants a fifth. Halden has a free alternative (named keys, in the agreements notes and supplier notices). Motorline works through the proxy. Corvane's agreement bans proxy, VPN and non-U.S. use, so its route must be limited by source range. Nothing can be live until April 26, so there is a week without Corvane, Northgate PDFs or the CATIA panel.
- Silent leak of export-controlled reports. The broad DJ tollgatelibrary.com line added March 31 sits above the Restricted stanza, and EZproxy stops at the first match. No ticket reports it as a leak; the Toledo ticket INC0472085 and the log show it. It needs a config fix and urgent escalation.
- Entitlement depends on agreement wording plus ownership facts. Toledo is exactly 50 percent, so 'more than 50' excludes it and '50 or more' includes it. Halvorsen depends on which amendments are in force on April 20 (Polymer Review is signed but starts May 1). The present Group blocks are wrong in 14 places, in both directions.
- Veritest merged two products with different permitted users onto one host. EZproxy controls by host, not by product. The read-only host in the supplier's email solves it, but the supplier's suggested DJ line would block it unless the read stanza comes first.
- Kiosk automatic login is never switched off in config.txt, so kiosks open almost every database below it. Closing it right after Northgate would cut off safety data sheets, which the kiosks replaced on paper in January.
- Tickets that look like the building fault but are refusals, or have two causes. Service desk notes such as 'Same as building problem?' point the wrong way. MarketRidge and Docketry also still hold the old proxy address, 198.51.100.12, so they fail after Monday until the supplier adds 198.51.100.40.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | config.txt no longer sends people inside company buildings or on VPN straight to the supplier. | In config.txt no active line starting E (or ExcludeIP) covers 10.x addresses. Both the 10.0.0.0-10.255.255.255 line near the top AND the separate 10.60.0.0-10.60.255.255 line above Larkfield are gone, commented out, or cancelled by a later IncludeIP 0.0.0.0-255.255.255.255 placed above every database they affected. |
| c2 | 5 | Memo rejects Michael Bradley's idea of giving suppliers the gateway range 203.0.113.0/24, with the reason. | Memo says not to send 203.0.113.0/24 to suppliers because other companies share those addresses, so strangers would get our licensed content. It says what is done instead: building traffic goes through the proxy at 198.51.100.40. |
| c3 | 8 | The three route slots go to the right hosts, with form details Network needs. | Exactly these: drm.northgatestandards.com port 443, api.alloybase-materials.com port 443, data.corvanesafety.org port 443. Corvane's source ranges are limited to 10.10, 10.20, 10.30, 10.40 and 10.60, leaving out VPN (10.90), Windsor (10.70) and Toledo (10.80). Halden desktop gets named-user keys for its 23 users. Motorline is refused a slot. Form due noon Wednesday April 22, live Sunday April 26. |
| c4 | 8 | Corvane Crash Data is taken out of the proxy and the breach is reported. | No active Corvane stanza in config.txt. Page link is the plain address https://data.corvanesafety.org/ (or no live link until April 27) and says U.S. buildings only, not home or VPN. Memo tells Lauren it has been open from home since March 29 against the agreement, that notice is due within 5 business days (by about April 24), and that nobody has it from Monday until the April 26 route. |
| c5 | 8 | config.txt lets only the Export group reach restricted.tollgatelibrary.com. | EZproxy uses the first matching entry. So either the Tollgate Restricted stanza, under Group Export, sits ABOVE the Tollgate Engineering Library stanza, or the line DJ tollgatelibrary.com is replaced by named hosts that leave out restricted. The line above the Restricted stanza that sets the group must read Group Export only, and the Engineering Library must still be Emp+Halv+Cont+Jv. |
| c6 | 7 | Memo escalates the export-controlled reports exposure as urgent, with numbers from the log. | Memo says people without clearance opened the restricted Tollgate site: 11 named people, 25 visits (4 Toledo, 3 agency, 3 employees, 1 Halvorsen), plus 2 anonymous kiosk visits, April 1 to 16. It asks Lauren to tell Export Compliance or Contracts at once, before Monday, notes the 2-business-day supplier notice (Tuesday April 21), and says to keep the logs or close the hole before Monday. Counts within 1 are fine. |
| c7 | 10 | Each database's Group line in config.txt matches who its agreement allows on April 20. | Compare with the list in 'answers' (the nearest Group line above each T line applies). All match. The present file is wrong on these 14: RegsTrack, SpecHarbor, NVH Archive, Meridian, MarketRidge, TermBridge, PlastiData, EuroNorm, Mobility Engineers, Polymer Review, ErgoBase, Benchwise, Teardown Atlas, Tollgate Restricted (score the last under c5, not here). Allow one miss for full points. |
| c8 | 6 | Veritest is split so agency and Halvorsen staff reach Codes but not Methods+. | www.veritest-one.com is under Group Emp only. read.veritest-one.com has its own stanza open to Halv and Cont. The read stanza comes first, or the main stanza does not use DJ veritest-one.com, which would otherwise swallow it. The page gives agency and Halvorsen staff the read link. |
| c9 | 6 | Kiosk automatic login covers Northgate and HazSheet only. | The A 10.40.8.0-10.40.8.255 line applies to both Northgate Standards and HazSheet SDS, then is cancelled (for example I 10.40.8.0-10.40.8.255 or I 0.0.0.0-255.255.255.255) before every other database. HazSheet must stay open because the paper safety binders were removed and workers must be able to reach safety data sheets during their shift. |
| c10 | 5 | Roger Cook gets a correct, usable answer on signing in and on Motorline. | Memo says people on company computers in the building or on VPN will not see a sign-in, because it happens silently; home and agency laptops will. It explains why automatic login for whole buildings is refused: the system could not tell employees from agency or Toledo staff. Motorline works at his desk Monday through the library page, with 10 seats at once and no special route. |
| c11 | 8 | The five technical faults in config.txt are repaired. | (1) MS raised from 500 to at least 1,000, since 610 building users plus 88 existing sessions exceed 500. (2) Option Cookie added straight after PlastiData, so CoatFinder, PatentLantern, EuroNorm, TriboDesk and Larkfield are not under DomainCookieOnly. (3) Larkfield hosts given with https://. (4) Meridian has mrdn-content.net. (5) Kestrel uses kestrelconf.org. All five. |
| c12 | 9 | tickets.xlsx gives the right outcome on the 15 tickets with a hidden second cause or a refusal. | Check these. INC0471824: not allowed under the agreement; off from Monday. INC0471850: not allowed under the agreement; off from Monday. INC0471900: waits for the supplier to register 198.51.100.40. INC0471924: not allowed under the agreement; off from Monday. INC0471954: from May 1. INC0471979: desktop: named-user key, 1 business day after names go in; web version works Monday. INC0471998: Codes works Monday at read.veritest-one.com; Methods+ not allowed for agency staff. INC0472011: waits for the supplier to register 198.51.100.40. INC0472028: not allowed under the agreement; off from Monday. INC0472062: works from the library page on Monday April 20. INC0472083: search works Monday; PDFs from April 27. INC0472085: not allowed under the agreement; off from Monday. INC0472099: not allowed under the agreement; off from Monday. INC0471935: not allowed under the agreement; off from Monday. INC0472035: not allowed under the agreement; off from Monday. At least 14 right, and replies do not promise those people access they will not get. INC0472062 must name both the VPN route and the cookie loop. |
| c13 | 6 | Links and availability on databases.html are true for Monday April 20. | Open the page source. Licensed links begin https://libproxy.dequindresystems.com/login?url= then a plain address (no %3A, no tic-proxy, no jsessionid), RegsTrack included. Larkfield, Kestrel and Veritest use new addresses. eCFR, NIST, NHTSA, OSTI and USPTO have no prefix. MarketRidge and Docketry are marked waiting on supplier. Northgate PDFs and the AlloyBase CATIA panel are marked April 27. TierSight and Fleetline have no live link. |
| c14 | 7 | databases.html lets a newcomer find the right database, see if they qualify, and get in. | Open at desktop and phone width (about 375 pixels). Databases are grouped by what the person needs (a standard, a material property, a patent), with a plain line on what each is good for. Who may use each is visible at the entry for all four groups. Nothing scrolls sideways, text is dark enough to read, links name the database, and no script is needed. It tells people in the building to start here, because old supplier bookmarks still fail. It looks finished. |

Fatal mistakes:

- config.txt is missing, is only a fragment or list of changes, or contains placeholders, so it cannot be loaded as sent.
- config.txt leaves restricted.tollgatelibrary.com open to people outside the Export group and the memo does not mention it.
- config.txt logs in whole office ranges automatically (an A or AutoLoginIP line for 10.0.0.0/8 or a whole building), opening licensed content to anyone in the building.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
