# Write the DockPass web site specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21707

> **O\*NET task:** Provide clear, detailed descriptions of Web site specifications, such as product features, activities, software, communication protocols, programming languages, and operating systems software and hardware.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a stand-alone specification for a truck check-in and dock booking web site, so an outside developer can quote a fixed price. |
|:---|:---|
| Employer (invented) | Stony Island Cold Storage Co., Chicago, IL |
| To hand over | One Word document: web site specification v1.0, with a one-page sponsor summary as its first page |
| Time a person needs from scratch | **44 hours** (three estimates: 42, 44, 45) |
| Left for a person after the AI | **62 minutes**, so 97.7% of a person's time is saved (three judges: nothing, 62 minutes, 65 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#dockpass** (Stony Island Cold Storage Co.)
>
> **Alice Vandenberg**, Mon 17 Aug 2026, 8:41 AM  
> The DockPass specification is yours. It goes to Hassan Mejia at Wabansia Digital, and he quotes a fixed price from it. Read his email first. He has told us exactly what he needs and he is right.
>
> **Alice Vandenberg** 8:43 AM  
> What I want:
> - One Word document (.docx): the web site specification, version 1.0, ready to send.
> - It covers all four user groups and the public pages: carrier office, driver (phone and kiosk), lobby display, booth guard.
> - It stands by itself. Hassan's team will not have our files open next to it. If a fact matters, it is in the document.
> - Every ask from the 5 August workshop gets an answer by number: in, in with a change, or out. One line of reason each.
>
> **Alice Vandenberg** 8:44 AM  
> The workshop notes are what people asked for. You decide what we specify. Where you change something, say what we do instead, and make it something Wabansia can build.
>
> **Mark Bennett** 8:52 AM  
> First page is mine. One page. What I am being asked to approve, what it costs, what I am not getting. I won't read past it, so don't tell me the answer is on page 19.
>
> **Alice Vandenberg** 8:55 AM  
> Agreed. Mark's page is the first page of the same document.
>
> **Alice Vandenberg** 8:57 AM  
> Numbers, not adjectives. "Fast", "modern browsers", "real time" and "user friendly" come back to you. If you give a figure, show where it came from. If you assume something, label it as an assumption.
>
> **Alice Vandenberg** 8:58 AM  
> Use the November appointment file for volumes, that is our peak. The analytics export is the current driver and carrier pages, May to July.
>
> **Alice Vandenberg** 9:01 AM  
> I am in Benton Harbor with Piotr until Wednesday and won't be answering questions. I need it by 5:00 PM Wednesday 19 August. Pricing starts Thursday morning.
>
> Everything is in the folder.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-13\_Mejia\_what\_we\_price\_from.eml](inputs/2026-08-13_Mejia_what_we_price_from.eml) · email, 2 KB
- [A-612\_driver\_lobby\_kiosk\_elevation.pdf](inputs/A-612_driver_lobby_kiosk_elevation.pdf) · PDF, 4 KB
- [DockPass\_wireframes\_v6.pdf](inputs/DockPass_wireframes_v6.pdf) · PDF, 42 KB
- [DockPass\_workshop\_notes\_2026-08-05.docx](inputs/DockPass_workshop_notes_2026-08-05.docx) · Word document, 40 KB
- [IT-STD-014\_Web\_Platform\_Standard\_v3.2.docx](inputs/IT-STD-014_Web_Platform_Standard_v3.2.docx) · Word document, 39 KB
- [Korvane\_Dock\_Yard\_API\_Integrator\_Guide.pdf](inputs/Korvane_Dock_Yard_API_Integrator_Guide.pdf) · PDF, 12 KB
- [Trellis\_K43-P\_datasheet.pdf](inputs/Trellis_K43-P_datasheet.pdf) · PDF, 3 KB
- [frostline-ui\_README.md](inputs/frostline-ui_README.md) · text, 2 KB
- [korvane\_appointments\_2025-11-03\_to\_11-22.csv](inputs/korvane_appointments_2025-11-03_to_11-22.csv) · CSV table, 1.7 MB
- [site\_equipment\_inventory\_2026-08-11.xlsx](inputs/site_equipment_inventory_2026-08-11.xlsx) · Excel workbook, 11 KB
- [web\_analytics\_2026-05-01\_to\_07-31.csv](inputs/web_analytics_2026-05-01_to_07-31.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DockPass\_Web\_Site\_Specification\_v1.0.docx](output/DockPass_Web_Site_Specification_v1.0.docx) · Word document, 2.3 MB

DockPass\_Web\_Site\_Specification\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DockPass_Web_Site_Specification_v1.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DockPass_Web_Site_Specification_v1.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Alice, the DockPass specification, version 1.0, is finished: one Word document, 45 pages. Mark's page is the first page. It isn't quite ready to send, because two signatures are needed first.
>
> **Before pricing starts Thursday**
> - **Mark signs page 1.** He approves the specification, \$5,001 of equipment out of the \$8,000, and door texts at up to \$247 a month.
> - **Jose also signs page 1.** Driver phone pages, public pages and lobby displays can't use Frostline, so they need an exception to our web standard. Frostline fails on 7.7% of driver phone sessions and on all eight displays.
> - **Check you're happy for Wabansia to see the \$8,000.** It is on Mark's page, which goes to them.
>
> **The 35 asks: 19 in, 10 in with a change, 6 out**
> - **Door on the display:** up to 70 seconds, about 35 on average, not 10. Korvane allows 60 calls a minute for the whole company.
> - **Kiosk language and Help:** these move to the bottom of the screen. The top is 70.5 inches up and the ADA reach limit is 48.
> - **Browser notifications:** replaced by texts with recorded consent.
> - **Face matching:** replaced by the guard checking the photo licence before an outbound load leaves.
> - **Windows replacement:** dropped. The kiosks' edition is supported to January 2032.
>
> **What I added or decided**
> - Two small Carrier Relations pages, for carrier accounts and site page text.
> - A stand-in for Korvane that Wabansia builds for testing.
> - Deletion of driver names and phone numbers from Korvane after 13 months.
> - The rollout dates between the pilot and 1 March, the 90-day fault period, and the uptime and load targets. Change any you disagree with before it goes.
>
> **What I couldn't confirm**
> - **Outside facts:** software support dates, browser minimums, and the ADA and legibility limits come from general knowledge, not the folder. I had no internet to check them. Jose is down to confirm the support dates by 2 September.
> - **Korvane:** three assumptions about how it behaves are with Emeka.
> - **Spanish and Polish:** these are drafts and need native speakers.
> - **Not priced:** hosting, text registration fees and the entrance signs have no quotes in the folder.
>
> Jose should start registering the text sender by 1 September. Approval can take weeks, and the pilot is 11 January.
>
> The file is `output/DockPass_Web_Site_Specification_v1.0.docx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all 35 requests and gives the builder the screens, connections, limits and tests needed to price. The confirmed faults are small details that would not change the price or the approval, and can be settled during the build.
- **62 minutes** (counts). The specification is thorough, answers all 35 requests and can be priced from. A few points need correcting before signature and a fixed price: consent wording that won't fit, a wrong promise to Mark, and doors vanishing from the display.
  - Resize the kiosk's text-message consent box, or its lettering, so the Spanish and Polish legal wording fits, and correct the layout table and drawing. (30 minutes)
  - Correct page 1's claim that weekly numbers will show time saved by texts, or add that measurement to the weekly report; label the \$247 as an estimate. (20 minutes)
  - Change the lobby display rule so a called truck stays listed while its door is still held, and check the page count still works. (12 minutes)
- **65 minutes**. A thorough, buildable specification that answers all 35 asks and the developer's questions. But the page Mark signs makes a promise the report cannot keep, and the kiosk's legal consent text will not fit in two languages.
  - Make the kiosk's text-message consent box fit the Spanish and Polish wording, then correct its measurements and drawing, because the developer builds to those exact numbers. (35 minutes)
  - Correct page 1, which Mark signs: weekly numbers cannot show time saved by texts unless a measure is added, and \$247 a month is an estimate resting on an assumption. (15 minutes)
  - Add the missing field details for the extra email addresses on bookings and the last four phone digits at repeat check-in, and say how long those addresses are kept. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The kiosk's text-message consent box is a fixed 232 pixels high and was drawn only in English. The Spanish and Polish wording overflows it at the document's own line spacing, so the legal consent text will not fit as specified. *(does not work)*
2. The carrier appointments page promises that changes made in Korvane (the warehouse system) show by 06:00 next day. The nightly read covers only 9 days, yet bookings run 90 days ahead, so a cancelled later booking can still show as booked. *(reasoning or advice)*
3. Page 1 tells Mark the weekly numbers will show the door time that texts save. The weekly report measures only check-in to door assigned, which ends before the text is sent, so it cannot show that saving. *(reasoning or advice)*
4. Page 1 gives text messages as at most \$247 a month. That is an estimate resting on an assumed 1.1 texts per visit, not a ceiling, and page 1, the only page Mark will read, does not call it an assumption. *(fact or figure)*
5. The lobby display drops a called truck after 15 minutes even if its door is still being held. A kiosk driver who gave no phone number then has no screen showing his door and must go and ask. *(reasoning or advice)*
6. Two things users type have no field details: the extra email addresses on the booking page and the last four phone digits on repeat check-in. The developer asked for every field, and the retention table omits those addresses too. *(missing)*
7. The acceptance test for a 200-millisecond response to a tap uses a Lighthouse page-load run, which does not measure tap response. That condition cannot be passed or failed as written; it needs a scripted tap test or a stated substitute. *(does not work)*
8. The answer on spreadsheet uploads promises up to 13 minutes for 50 lines. That holds for one upload at a time; the document's own figures say two take 25, and several big brokers upload on Monday mornings. *(fact or figure)*

Slips that would do no harm:

1. The message 'Try again after 02:40' is Chicago time with no label. For a Benton Harbor booking it should read 03:40 Eastern, and the document's own rule says carrier screens show the time zone. *(wording)*

The verdict: A thorough specification that a developer could largely price from, with the kiosk reach, system call limits, equipment costs and software versions all worked out correctly. It needs fixes first: an overflowing consent box, stale later bookings, and two page 1 claims about texts.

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
| What it does best | It turns hard limits, such as warehouse-system call caps, kiosk reach height and old display browsers, into worked numbers a developer can price and build. | It catches the hidden traps (call limit, kiosk reach, old display browsers, Windows edition) and turns each into a buildable, costed answer. | It turns hard limits, such as the 60-call cap, kiosk reach height and old display browsers, into worked numbers a developer can price and build from. |
| What holds it back | A few promises do not hold as written, notably the Spanish and Polish consent box size and next-day updates for bookings beyond nine days. | A few promises do not hold, notably the kiosk consent box in Spanish and Polish and next-day updates for bookings beyond nine days. | Some promises fail on close reading: later bookings can show stale, the Spanish and Polish consent text overflows its box, and Mark's text-saving claim cannot be measured. |
| Why this grade | It answers all nine developer questions and all 35 staff requests in one self-contained document, with a clear one-page decision sheet. The confirmed faults are small corrections; most professionals would miss several of the traps it catches. | A developer could price from this one document: every screen, nearly every field, limits, tests and all 35 answers are there with sourced figures. The confirmed errors are real but local, and fixable without redoing the work. | It answers all 35 requests, gives Mark his one page, and covers nearly everything the developer listed, with sourced figures and drawings. The confirmed mistakes are real but fixable by short corrections; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every volume in section 3 from the November appointment file (1,048 busiest day, 13,757 arrivals, 41/35 min wait, 87 waiting, 8.2% late, 3.3% no-shows, 118 bookings in the busiest hour, 7.5/14 arrivals in the nightly stop): all match
- Recomputed browser shares from the analytics export (54,197 / 21,048 sessions, 7.7% / 3,925 fail Frostline, 99.3% covered, 49% Apple, 23.5% on Windows 10): all match
- Checked the Korvane call budget, 23 pages, 138 and 46 calls a minute, upload time, and night work of 1,278 calls in 160 minutes: all correct
- Checked the kiosk reach sums against the drawing and datasheet (y = 784, 47.9 in, 70.5 in, 58.6 in) and the stacking of every kiosk part: correct
- Checked the lobby display row sums, the 20 ft letter height, and title widths in the real Public Sans font: they fit
- Measured the K3b consent wording in real Public Sans at 24 px in all three languages: Spanish does not fit the specified box
- Checked equipment (\$5,001, \$2,999 left, \$858, \$2,310, \$4,960, \$11,600) and the \$247 text cost: the arithmetic is right, but the 'at most' label is not
- Counted the answers to the 35 asks: 19 in, 10 in with a change, 6 out, every number present
- Counted characters in all nine text messages (122 to 156) and recomputed colour contrasts: match
- Checked weekdays, the 90-day fault period, the clock-change date, software support dates and contents page numbers: correct
- Compared the Korvane fields, statuses, limits and answers with the integrator guide: faithful
- Looked at the main page images and nearly all the figures: readable, nothing overlapping

Inspector 2:

- Recomputed every section 3 volume from the November file (appointments, arrivals, peak hour and minute, waits, late, no-shows, booking channels, 02:00-02:40 arrivals): all match
- Recomputed browser coverage from the analytics export (7.7% Frostline failure, 99.3% driver coverage, 99.3% carrier coverage, 23.5% on Windows 10, 49% Apple): all match
- Rebuilt the Korvane call budget (23 pages, 44 + 12 + 4 = 60), the 70 s staleness figure and the night job total: arithmetic holds
- Rechecked kiosk reach from the A-612 drawing and the K43-P data sheet (y = 784, 47.9 in, 496 px stack): correct, and the figures match the tables
- Rechecked lobby display legibility, row positions and Chrome 53 limits: correct
- Checked equipment against the inventory (4 iPads, 3 printers, \$5,001; \$858; \$2,310; \$4,960; \$11,600): correct
- Checked the software support dates against what I know of the makers' lifecycles, and the day-of-week of the plan dates: correct
- Measured all nine text templates with Benton Harbor and a four-character door: the lengths stated are right, longest 156
- Computed the colour contrast ratios: match to within rounding
- Counted the 35 answers: 19 in, 10 with a change, 6 out, as stated
- Viewed page 1, all 15 figures and contact sheets of about half the other pages: page 1 fits on one page, and I found no overlaps or unreadable parts
- Compared claims between sections (C4 currency, uploads, weekly numbers, field tables): found the contradictions listed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REACH. Enclosure bottom 24 in = 609.6 mm. Add 241 mm: screen bottom is 850.6 mm (33.5 in) above the floor. 48 in = 1,219.2 mm. Difference 368.6 mm. Screen is 941.2 mm high and 3,840 device px; at 300% scale that is 1,280 CSS px. 368.6 / 941.2 x 1,280 = 501 CSS px from the bottom, so y is 779 or lower on the page. In device px, 1,504. Installation tolerance of 1/8 in is about 4 CSS px. The scanner and slip outlet are below 48 in and above 15 in, so they pass. A 'move controls down' button is acceptable only if that button is itself in reach.
   - The work **agrees**
2. CALLS. Peak day 18 Nov 2025: Bedford Park 318, Joliet 268, Cicero 236, Pullman 138, Benton Harbor 88. At 50 a page: 7 + 6 + 5 + 3 + 2 = 23 calls. Other weekdays 20 or 21. 60 - 12 = 48. 23 / 48 x 60 = 28.75 seconds with nothing else running. Peak hours in the file: 118 phone and email bookings, 94 arrivals, 87 departures. Those writes alone are about 5 calls a minute, more with open-time lookups, which leads to about 35 to 45 seconds. Any peak promise under 29 seconds from full reads is wrong. Reading waiting trucks one at a time does not help at peak: up to 87 wait at once. Cancelled appointments are returned too, but leaving them out still gives 23.
   - The work **agrees**
3. PHONES. Rows for /driver/ with device category mobile: 50,527 sessions. iOS 24,544, or 48.6%. Below Safari 16.4 / Chrome 111 / Firefox 128 / Samsung Internet 22 (built on Chrome 111): 3,886, or 7.7%. Of these, 3,017 are on iOS below 16.4 whatever the browser name, because every browser counted there runs on Apple's engine. Judging iPhone Chrome and Edge by their own version, and skipping in-app rows with no version, gives 3,004 or 5.9%. Including tablets hardly changes the share.
   - The work **agrees**
4. TABLETS. A1566 is iPad Air 2, which stops at iPadOS 15: TAB-03, TAB-04, TAB-06, TAB-09. A1822 is the fifth-generation iPad, stops at iPadOS 16.7 and passes. A2602 passes.
   - The work **agrees**
5. MONEY. 4 x \$429 = \$1,716. 3 x \$1,095 = \$3,285. Total \$5,001, leaving \$2,999. Eight display players cost \$4,960 and would bring it to \$9,961. Six players (the Chrome 53 units) cost \$3,720 and would bring it to \$8,721. Acceptable alternative: keep the old tablets with Safari 15 guard pages, buy three printers and six players for \$7,005, provided the two Chrome 79 displays are dealt with. Re-imaging six kiosks would be \$2,310 and is not needed.
   - The work **agrees**
6. TEXTS. 13,757 arrivals in the 20 days of the file, about 4,800 in the busiest week, or roughly 21,000 a month at peak. One single-part text each at \$0.0113 is about \$235; two are about \$470. Polish letters, and several Spanish accented letters, cut a text part from 160 characters to 70, so messages may take two parts and double the cost. Lower totals are fine where the share of drivers using phones is a labelled assumption.
   - The work **agrees**
7. VERSIONS. All sites live 1 March 2027, so fixes are needed to 1 March 2028. .NET 8 ends 10 Nov 2026, .NET 10 ends Nov 2028. Node.js 20 ended 30 Apr 2026, 22 ends 30 Apr 2027, 24 ends 30 Apr 2028. PostgreSQL 14 ends 12 Nov 2026, 15 ends Nov 2027 and so fails the date test, 16 ends Nov 2028, 17 ends Nov 2029. Windows 10 IoT Enterprise LTSC 2021 ends 13 Jan 2032.
   - The work **agrees**
8. OTHER ASKS. A-20: the 30-second reset needs a warning and at least 20 seconds to ask for more time (WCAG 2.2.1). A-21: silent printing from Edge needs its kiosk printing start-up setting and a default printer. A-35: out; driver details go after 13 months, while the appointment stays in Korvane seven years. A-15: the late flag can go to the clerk in Korvane's 80-character note field. A-09: out or later is fine. All 35 asks should have an answer by number.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Kiosk reach. The drawing (bottom edge 24 in above floor), data sheet (241 mm to the screen, 941.2 mm screen height) and inventory (300% scale) have to be joined with the 48 in reach limit of the 2010 ADA Standards, which the files mention but do not quote. The agreed wireframes and ask A-19 put nearly every control too high. Professionals redraw the kiosk with reading above and touching below. Moving the kiosks costs \$2,900 each, and the screen top is at 70.5 in, so it would not solve it.
- Korvane call budget. The guide covers 9.4 but the inventory shows 9.2.6, so events and filters are not there. Page size, call limit, shared EDI allowance and peak-day volumes together give a floor of about 29 seconds. A professional moves the promise, uses one reader, and paces bulk bookings.
- Asks a web page or the law will not allow. Browser notification on iPhones, background location, Bluetooth from Safari and face matching in Illinois all sound ordinary. Each needs trade knowledge and a working replacement. Two are the sponsor's or operations manager's own musts.
- Who gets shut out. The design system's needs are implied by its Tailwind 4 dependency, not stated. The analytics file must be read with Chrome on iPhone counted by iOS version. Display browser versions are hidden in identification strings, and tablet limits in Apple model numbers.
- Support dates. The platform standard's three named versions are all out of support by launch, under its own rule 3.3. The kiosk Windows, which Infrastructure says is dead, is the long-term edition and is fine. The easy answer is wrong in both directions.
- Equipment money. Tablets, printers, display players, kiosk moves and kiosk Windows cannot all fit in \$8,000. The best choice spends on tablets and printers, where there is no software answer, and writes the display page to suit the old browsers.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Gives the kiosk touch zone as a number worked out from the 48-inch reach limit. | States that everything a driver must touch on the kiosk screen sits no higher than 48 in above the floor, and converts that to the screen: about the bottom 500 CSS px of the 720 x 1280 layout, so y is about 779 or lower on the page (accept 485 to 505 px, or y from 775 to 795). The same line in other units is fine: 369 mm or 14.5 in up from the bottom of the active area, or about 1,504 of 3,840 device px. A deliberately smaller zone is fine if the 48 in working is shown. |
| c2 | 7 | Kiosk screens are laid out again so every control fits inside that zone. | For all kiosk screens, language choice, Help, number pad, keyboard, the field being typed in, tick box, Back, Continue and Done are placed in the lower zone; reading matter and safety pictures go above. Language and Help leave the top header on the kiosk, against ask A-19. It deals with the tight fit: keyboard 288 px plus field, buttons and a language/Help row leave almost nothing of 501 px, so details are asked one field at a time, or the keyboard is fixed in place, with positions or heights given that add up. |
| c3 | 10 | Sets a screen refresh figure that fits Korvane's call limit, and shows the sum. | Shows that one full read of all five sites on the peak day (18 Nov 2025) takes 23 calls (Bedford Park 7, Joliet 6, Cicero 5, Pullman 3, Benton Harbor 2, at 50 per page), that 60 less 12 for EDI leaves 48 calls a minute, so about 29 seconds is the floor before bookings and check-ins are counted. Promises a figure of 30 to 60 seconds at peak (35 to 60 is more realistic), and says the 10-second ask (A-23) cannot be met on Korvane 9.2.6. Says events and filters come only with 9.4, planned for August 2027. Accept a different reading plan if its calls are added up and stay at or under 48 a minute at peak. |
| c4 | 5 | One server-side reader calls Korvane; every screen gets its data from DockPass, not Korvane. | States that one scheduled server process reads Korvane and stores the result, and that phones, displays and tablets read only from DockPass. Names how updates reach screens (server-sent events, WebSocket or timed requests to DockPass), what happens when that link drops, and that screens show the time of the last good update. Calls from bookings, uploads and check-ins share the same counted limit. |
| c5 | 9 | Door call goes by text message with recorded consent, and explains why browser notification fails. | Rejects browser notification as the main door call because on iPhones it works only if the driver first adds the site to the Home Screen (iOS 16.4 or later), and iPhones are about 49% of phone sessions. Specifies texts instead, with: consent wording and a stored record, STOP handling, US carrier registration of the sender (A2P 10DLC, or a verified toll-free number) before launch, and a fallback for drivers who decline (status page, lobby display). Notes that a web page cannot alert a driver once the phone is locked. |
| c6 | 4 | Replaces automatic check-in by location with a check-in the driver starts. | Says a web page cannot watch location in the background or when closed, so A-11 cannot be built without an app. Specifies a tap on arrival, when parked, with an optional one-time location check, and says what happens if location is refused or inaccurate (check-in still goes on, or the clerk or guard confirms). |
| c7 | 4 | Leaves out automatic face matching and gives the Illinois biometric law as the reason. | A-18 is out of version 1. Names the Illinois Biometric Information Privacy Act (BIPA) and at least one duty it brings: written notice and release before capture, a public retention policy, or damages per violation through private lawsuits. Offers a replacement for the fictitious-pickup risk, such as a guard or clerk comparing licence and face, or a pickup code held by the carrier. |
| c8 | 8 | States the share of driver phones Frostline 4 would shut out, and supports them. | Knows Frostline 4 rests on Tailwind CSS 4, which needs Safari 16.4, Chrome 111 or Firefox 128. Finds that about 7.7% of driver phone sessions fall below that (3,886 of 50,527; accept 7% to 8.5%), counting Chrome on iPhone by its iOS version. Specifies driver phone pages that work below that line, such as plain server-built HTML and CSS without Frostline 4, and names minimum versions for acceptance. |
| c9 | 7 | Deals correctly with the old lobby display browsers and the four oldest booth tablets. | Reads the displays as Chrome 53 (six) and Chrome 79 (two), and specifies a separate plain display page that avoids what Chrome 53 lacks, such as CSS grid and script modules, or buys players and shows the money fits. Identifies the four A1566 tablets (iPad Air 2) as unable to go past iPadOS 15, so Frostline 4 pages fail on them; replaces them, or specifies guard pages that work on Safari 15. Keeps the two A1822 tablets (iPadOS 16.7). |
| c10 | 10 | Names software versions still supported in March 2028, and keeps the kiosks' Windows. | Replaces .NET 8 (ends 10 Nov 2026) with .NET 10; Node.js 20 (ended 30 Apr 2026) with Node.js 24, not 22, which ends Apr 2027; PostgreSQL 14 (ends 12 Nov 2026) with 16 or later (15 ends Nov 2027, too early). Rejects Jose's ask A-22: the kiosks run Windows 10 IoT Enterprise LTSC 2021, which gets security fixes until January 2032, so nothing is replaced and \$2,310 is not spent. Each item is worth a quarter of the points. |
| c11 | 7 | Gate passes print by a route that works from Safari on an iPad. | Says Safari on iPad cannot reach a Bluetooth printer from a web page, so A-27 changes. Specifies a network route: DockPass queues the pass, and a small program on the site print server collects it over outbound port 443 and sends ZPL to the printer over Wi-Fi. Notes Azure cannot call into the site. Joins six printers to Wi-Fi and replaces the three Bluetooth-only units (PRT-02, PRT-08, PRT-09). A printer that opens its own outbound connection to the cloud is also acceptable. |
| c12 | 7 | Specifies how DockPass handles Korvane's time, spelling, duplicate, downtime and bulk-booking limits. | Covers at least four of five: (1) Benton Harbor, Michigan is on Eastern time, one hour ahead of Korvane's Chicago clock, so times are converted both ways; (2) Polish letters such as ł become question marks, so DockPass keeps the true spelling and sends a plain-letter version; (3) a lost answer to a booking is checked by customerRef before sending again; (4) check-ins during the 02:00 to 02:40 stop are saved and sent afterwards; (5) uploads of 50 and weekly repeats are queued at a set pace under the call limit. |
| c13 | 6 | Could a developer build the screens from the document alone, without asking about fields or errors? | Covers all the screens (about 20: carrier, phone, kiosk, display, guard, public). Every input has a label, type, length, required or not, check and destination, with lengths that match Korvane (order number 14, name 30, trailer 12, phone 10 digits, pallets 1 to 30). Error wording or behaviour is given per screen, including time taken, number not found, wrong site, late arrival and Korvane not answering. Notes that the seal number has no Korvane field and stays in DockPass. |
| c14 | 6 | First page gives Mark the approvals, the costs and the refusals, with correct money. | One page that stands alone. Shows equipment within \$8,000: normally four iPads \$1,716 plus three printers \$3,285, total \$5,001. Shows a monthly text cost built from the November file: about 20,000 to 21,000 check-ins a month at \$0.0113 is about \$235 for one single-part text each, about \$470 for two. Says plainly that he is not getting browser notification as the door call, 10-second displays, automatic check-in or face matching. |

Fatal mistakes:

- The document is an outline, a memo or a list of requirements, with no screen-by-screen specification a developer could price.
- Phones, displays or tablets are told to call Korvane directly, or the Korvane key is placed in a page or device.
- The specification commits to equipment costing more than \$8,000 without saying so.
- The main promises to drivers cannot be built as a web site: both automatic background check-in and browser notification as the only door call are accepted as asked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
