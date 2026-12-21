# Model and prototype the instrument rental flow

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21691

> **O\*NET task:** Create Web models or prototypes that include physical, interface, logical, or data models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working phone-first prototype for renting school band and orchestra instruments, with the screen logic and data model behind it and a one-page decision note. |
|:---|:---|
| Employer (invented) | Pruitt & Dale Music Company, Dallas, TX |
| To hand over | One self-contained HTML prototype and one PDF (decision note, flow logic, data model) |
| Time a person needs from scratch | **66 hours** (three estimates: 66, 66, 72) |
| Left for a person after the AI | **1 hour 35 minutes**, so 97.6% of a person's time is saved (three judges: 85 minutes, 1 hour 35 minutes, 2 hours 40 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Woods, Director of Digital  
> **To:** Josiah Castro  
> **Date:** Monday, March 9, 2026  
> **Subject:** rental flow: the model and a clickable one for the 19th
>
> Hi Josiah,
>
> OK so this is the big one! We finally have a yes to replace the online instrument rental form. Before Hiroshi's team writes a line of code I want us all to look at the same thing and agree on it. That's Thursday the 19th, with Albert, Dmitri, Ngozi, Jerry, Alexis and Hiroshi in the room. Parents do most of this on a phone, usually with a kid hanging off one arm, so phone first please, but I'll be showing it from my laptop too.
>
> Two things from you:
>
> 1. **rental-prototype.html**. A clickable prototype of the whole thing, start to finish, as one file I can open with no wifi (that conference room, honestly). It should really work, not be a slideshow. Use the real schools and the real catalog, because Ngozi WILL call out a school at random. Alexis wrote up six families. Give me a little menu to load each one, with the date and time set to what's on their card, so I'm not typing in front of everybody. I'd still like to click through and change answers as we go.
>
> 2. **rental-model.pdf**. The model behind it. How the screens and decisions hang together, then the data model, in enough detail that Hiroshi can build tables from it and see how it feeds RentTrak. Have a look at last year's contracts when you do that one, families are messier than our form thinks. First page should be a one-page note I can read out: what you decided, why, and where you've gone against what somebody asked for. They don't all agree, you'll see. Albert says it's the sign-up page that's killing us, so tell me if he's right.
>
> Spanish is phase two, so English only for now. Store staff screens and early purchase are out too. Don't worry about sending real emails or taking real money, just show what would happen.
>
> Everything's in the folder. The thread is long, sorry. Make it look like us, the brand kit's in there.
>
> Oh, and by end of day Wednesday the 18th so I can practice!
>
> Thank you thank you,  
> Tamika

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_online\_rental\_what\_we\_each\_want.eml](inputs/FW_online_rental_what_we_each_want.eml) · email, 5 KB
- [Rental\_Program\_Guide\_2026-27\_rev11.docx](inputs/Rental_Program_Guide_2026-27_rev11.docx) · Word document, 41 KB
- [Rental\_night\_family\_cards.pdf](inputs/Rental_night_family_cards.pdf) · PDF, 7 KB
- [brand\_kit\_v2-3.json](inputs/brand_kit_v2-3.json) · JSON data, 2 KB
- [care\_call\_log\_2025.csv](inputs/care_call_log_2025.csv) · CSV table, 24 KB
- [pruitt-dale-logo.svg](inputs/pruitt-dale-logo.svg) · drawing (SVG), 1 KB
- [rental\_catalog\_2026-27.csv](inputs/rental_catalog_2026-27.csv) · CSV table, 6 KB
- [renttrak\_contracts\_2025-26.csv](inputs/renttrak_contracts_2025-26.csv) · CSV table, 124 KB
- [renttrak\_import\_layout\_v4-2.xlsx](inputs/renttrak_import_layout_v4-2.xlsx) · Excel workbook, 10 KB
- [school\_programs\_2026-27.xlsx](inputs/school_programs_2026-27.xlsx) · Excel workbook, 18 KB
- [stores\_north\_texas.csv](inputs/stores_north_texas.csv) · CSV table, 2 KB
- [web\_funnel\_2025.csv](inputs/web_funnel_2025.csv) · CSV table, 506 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rental-model.pdf](output/rental-model.pdf) · PDF, 145 KB
- [rental-prototype.html](output/rental-prototype.html) · web page, 161 KB

rental-prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="rental-prototype.html, page 1" width="420"></a>

rental-model.pdf (the first 2 of 20 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="rental-model.pdf, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="rental-model.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Tamika,
>
> The clickable prototype and the model are both ready for you to practice with. The prototype is one file and opens with no wifi.
>
> **Is Albert right?** Half right. More visits end on the sign-up page than anywhere else, but 63% of those people come back within 30 days and get past it. The bigger loss is the page that asks for the instrument:
> - **Before the school hands out instruments:** 68% of visits quit there.
> - **After:** 7% quit.
>
> So the new flow asks for the school first. If it's too early, it saves everything and texts the family on the day.
>
> **Running the prototype**
> - **The dark bar at the top is for you, not part of the site.** The Family menu loads each card with its date and time. You can change any answer, or the clock, as you go.
> - **Their card** shows what Alexis wrote and what to look for. **Phone view** shows it phone-sized on your laptop.
> - **Black "Demo" buttons** save you typing. One signs for you, one jumps Family 1 to May 14, and one opens Mom's text for Family 6.
> - **When Ngozi calls out a school,** pick Blank start and type it in. **School list** lets her change a line and watch the site follow.
> - **For Hiroshi and Dmitri,** sign a rental, then open **What gets saved**.
>
> **Where I went against people** (all on page 1, to read out)
> - **Albert:** six short screens instead of three, no account first, CarePlan not ticked to start, and instruments a school doesn't allow are shown with the reason.
> - **The brand kit:** white on marigold is too faint to read, so the button letters are dark.
>
> **Before the 19th**
> - The agreement wording is my draft. Dmitri needs to approve it.
> - Two children signed on one night could end up as two accounts in RentTrak. Please warn Hiroshi that's coming.
> - After a size change, I had to assume how much is left to pay. Alexis should confirm it.
> - The other questions are on the last page, by person.
>
> Names, phone numbers, addresses and cards are made up, because the family cards had none. I tested it in Chrome only, at laptop and phone sizes, so please practice on the laptop you'll use and try it once on a real phone.
>
> Files are in /work/output:
> - rental-prototype.html
> - rental-model.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The prototype handles all six families and the read-aloud page is sound. But the tables cannot store two common real cases the developer must build for, and one tap can strand a family mid-demonstration.
  - Give contracts that predate the new site a place in the tables, and describe how they are brought in, so a size change like Family 4's can be stored. (40 minutes)
  - Link each rental agreement to the child's school program in the tables, diagram and RentTrak column list, so band and orchestra rentals can be told apart. (20 minutes)
  - Add a remove button in the prototype for an extra or unwanted child or instrument, so the family can still reach signing, then retest. (25 minutes)
- **1 hour 35 minutes** (counts). The prototype handles all six families and the reasoning is sound. But the developer cannot yet build correct tables from the model, and one tap in the live demo leaves the presenter stuck.
  - Let the data tables hold size changes on contracts older than the new site, and describe how those contracts are brought in. (45 minutes)
  - Add a link from each rental agreement to the student's school program, in the table, the diagram and the RentTrak mapping. (15 minutes)
  - Add a remove button to the prototype so an unwanted extra child or instrument can be dropped and the family can get back to signing. (30 minutes)
  - Correct the number of CarePlan callers on the read-aloud page from 33 to 27, and adjust the sentence to match. (5 minutes)
- **2 hours 40 minutes**. The prototype runs all six families and the reasoning is sound. But the tables the developers will build from have two real gaps, and the live demo can get stuck or contradict itself when someone changes answers.
  - In the data tables and diagram, link each rental agreement to the child's specific school program, so the code the contract system requires can always be found. (20 minutes)
  - Describe how existing contracts are brought into the new tables, so a size change on an older contract, like Family 4's, can be stored. (40 minutes)
  - Add a remove button to the prototype, so an accidental extra child or an unwanted rental can be dropped and the family can still reach signing. (30 minutes)
  - Let the School list panel edit the director's note and what it triggers, so the site never offers an instrument beside a note saying it is full. (45 minutes)
  - When two children are both waiting for their school's day, make the confirmation show each child, each date and each text message. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The data tables never record which school program a rental agreement is for. For a student in both band and orchestra, the program code RentTrak requires cannot be worked out. The agreement needs a link to the enrollment. *(missing)*
2. The tables cannot properly store a size change on a contract that predates the new site, which is Family 4's case. Every swap record needs an agreement row those contracts lack, and no import of existing contracts is described. *(missing)*
3. In the prototype, once "Add another child or instrument" is tapped, the blank entry cannot be removed and the family cannot get back to signing. A finished rental cannot be dropped either. A remove button is needed. *(does not work)*
4. The School list panel can open or close an instrument but cannot edit the director's note. Open flute at Bluebonnet and the site offers flutes beside a note saying the flute section is full. *(does not work)*
5. When two children are both saved to wait for their schools' assigned days, the confirmation gives only the first child's date and text. The second child and the different date are never mentioned. *(does not work)*
6. At three schools that bar pre-played cellos, the instrument list advertises cello "from \$33.50 a month". The cheapest one a family can actually rent there is \$46.00. *(fact or figure)*
7. The read-aloud page says 33 callers rang about CarePlan. The call log shows 27; the other six were surprised that the charge was monthly and did not mention CarePlan. The argument still holds. *(fact or figure)*

Slips that would do no harm:

1. The read-aloud page says one old form page had 30 boxes. The Student & school page had 27. The point being made is unaffected. *(fact or figure)*

The verdict: A strong, working prototype: all six families come out with the right prices and dates, and the sign-up question is answered well. But the data tables have two gaps to fix before building, and adding a child by mistake traps the family.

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
| What it does best | A genuinely working offline prototype handles six messy families with real schools, dates and prices, and explains each decision to the parent. | A prototype that really works offline, using the real schools, prices and truck dates, and handling all six families with the reasons shown. | The prototype really works: family cards load with correct dates, prices and school rules, and the opening note answers Albert with solid evidence. |
| What holds it back | The data tables miss the link from rental to school program and cannot hold size changes on older contracts; an added blank rental cannot be removed. | The data tables miss the link from agreement to school program and cannot store size changes on older contracts, so Hiroshi must fix them before building. | The data tables miss the agreement-to-program link and cannot hold size changes on older contracts, and an added blank child cannot be removed. |
| Why this grade | The prototype runs as asked, and the note answers Albert's claim with sound evidence. The table gaps and the missing remove button need fixing, but are small additions. Few professionals would deliver this much working detail. | Tamika can run the meeting with this: the prototype works, the six families come out with sensible dates and charges, and Albert's question is answered with evidence. The table gaps and missing remove button are fixable before building. | Tamika could run her meeting from this. The demo handles the awkward families correctly and the advice is evidence-based. The table gaps and missing remove button are real but quickly fixed, and most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 63 programs, instrument codes, 61 catalog lines, 18 stores and 18 closures in the prototype's data block with inputs/: all match.
- Worked out dates, sizes, the 10%, tax, start-up payment and first bill for all six families by hand, then ran each one in Chromium: all match the guide and page 4 of the model.
- Recalculated page 1 and page 5 funnel figures (5,716, 63%, 2,119, 3,306, 68%, 7%, 82%): all correct.
- Recalculated contract figures on pages 1, 5 and 6 (97, 57/66, 19, 9, 8, 34/13, 31, 177, 10 of 39, 30% and 5%): all correct.
- Counted the call log and the old form's fields: the page 1 figures of 33 CarePlan callers and 30 boxes are both wrong.
- Tried changed answers in the prototype (slip, adult player, under 18, clock, school list, adding an instrument): an added instrument cannot be removed and blocks the family.
- Traced all 35 NEW columns and 6 SWAP columns back to the tables: PROGRAM\_CD and GRADE cannot always be found, and size changes on existing contracts have no parent record.
- Checked the contrast ratios on page 18: correct.
- Looked at every PDF page and the phone screens: nothing overlapping or unreadable.

Inspector 2:

- Worked out all six families independently from the guide, catalog and school list (rates by date, 10% rule, CarePlan bands, tax, cutoff, prep, routes, closures): prototype and PDF p.4 match on every figure and date
- Ran all six families start to finish in Chrome at phone width with the network off: no script errors, no sideways overflow; frozen RentTrak rows match the 35-column NEW and 6-column SWAP layouts
- Compared the prototype's embedded data with the catalog, school list, codes and closures: prices, terms, dates, codes and rules all match
- Recalculated the funnel figures (5,716; 63%; 2,119 and 3,306; 68% and 7%; 82%): correct
- Recalculated the contract figures (30% and 5% wrong instrument, 83/61%, 146 of 398, 97, 57/66, 19, 9, 34/13, 10 of 39, 12): correct
- Counted CarePlan calls in the call log by note: 27, not the 33 stated
- Counted old form fields: 46 in total and 26 unused are correct; the student page has 27, not 30
- Recalculated the contrast ratios on p.18: correct
- Tried edge cases: adult renter, no-delivery campus, wood-only clarinet, July rate change, school with a no-pre-played-cello note, two children both waiting for assigned day, parent opening the text late
- Traced each RentTrak column back through the data model: PROGRAM\_CD and GRADE have no path from agreement

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MONEY. Due today = 2 x (monthly rent + CarePlan if chosen) + tax at the place of handover, rounded per agreement.<br>F2 violin, new 3/4 (arm 21 3/4 in), VLN-SN-34: \$22.00 less 10% = \$19.80; CarePlan \$6.50; 2 x 26.30 = 52.60; tax 8.25% 4.34; due \$56.94. Own it: 36 months, one start-up plus 34 payments, \$712.80 rent. Next payment Oct 27, 2026.<br>F2 percussion, new, PRC-SN: \$25.50 full rate, no CarePlan; 51.00; Rockwall tax 8.25% 4.21; due \$55.21 (\$54.44 means campus tax was used by mistake). Own it: 26 months, one start-up plus 24, \$663.00. Next payment Oct 26. Both: \$112.15.<br>F3 alto, new Standard, ASX-SN (director's note bars pre-played saxes): \$48.50 full rate; CarePlan \$13.50; 124.00; tax 8.25% 10.23; due \$134.23. Own it: 40 months, \$1,940.00. Next payment Oct 24. Oboe: code S, school lends it, \$0. \$123.73 would mean the 10% was wrongly applied.<br>F4 is before July 1, so 2025-26 rates apply. Brother: exchange on contract 252432 from 1/2 to pre-played 3/4, \$0 today, then \$16.00 + \$6.50 CarePlan + tax from June 9, 2026. Sister: pre-played 1/4 (arm 18 1/2 in), VLN-SP-14, \$14.50 less 10% = \$13.05; CarePlan \$6.50; 39.10; campus tax 7.75% 3.03; due \$42.13 on Grandmother's card. Own it: 32 months, \$417.60. Next payment Oct 17.<br>F5 pre-played 3/4 cello, CEL-SP-34: \$36.75; CarePlan \$9.00; 91.50; Garland tax 8.25% 7.55; due \$99.05 (\$98.59 means campus tax). Own it: 40 months, \$1,470.00. Next payment Nov 4. Mom gets the same messages and can collect.<br>F6 Step-Up trombone, TBN-UN: a quote only, \$54.50 a month, 109.00 + 8.99 tax = \$117.99 once a parent signs. If signed that evening: school Wed Sep 16, store Mon Sep 14. Both are after the Aug 27 need date and should be shown as estimates until the parent signs.<br>F1: no money. Hackberry MS band assigns May 14, 2026. Alto sax there also needs the director's yes.
   - The work **agrees**
2. DATES. Cutoff 2:00 pm, then prep in business days (2 band, 3 strings, 5 Step-Up), then the first open route day on or after ready, or store the next business day.<br>F2 violin: order day Fri Aug 21, ready Wed Aug 26, Thursday truck Aug 27, needed Aug 31. F2 percussion: order day Aug 21, ready Tue Aug 25, Wednesday Aug 26 campus closed, next truck Sep 2, needed Aug 28, so Rockwall Aug 26. F3: ready Wed Aug 19, Monday truck Aug 24. F4: ready Thu May 21; store Fri May 22; Monday trucks May 25 (holiday) and the summer closure push the school delivery to Aug 17, needed Aug 24. F5: order day Mon Aug 31, ready Thu Sep 3, Tuesday truck Sep 8, needed Sep 4, so Garland Fri Sep 4, which is the need date itself; a note that this is tight is good practice. New 3/4 cello is not available until Sep 14: ready Sep 17, store Sep 18, school Sep 22.
   - The work **agrees**
3. FUNNEL (all weeks). Exits / came back / lost: account 5,716 / 3,597 / 2,119; student and school 649 / 212 / 437; instrument 4,392 / 1,086 / 3,306; CarePlan 556 / 213 / 343; pay 1,183 / 535 / 648. Instrument step before the assigned day: 3,406 to 3,603 exits (78 to 82% of that step's exits; the range comes from how the assignment week itself is counted), an exit rate of 58 to 68% against about 8% after. Lost for good before the assigned day: about 2,700 to 2,850. Supporting: online contracts opened before the assigned day were returned as the wrong instrument 34 of 113 times (30%) against 13 of 367 (3.5%) after. The call log has about 47 'not assigned yet' calls, the largest single theme. Accept any clear rounding. Mobile share of account exits (4,499) is fair extra evidence.
   - The work **agrees**
4. CAREPLAN. Online: 398 of 480 took it (82.9%), 137 dropped within 60 days, 261 left (54.4%). Stores: 256 of 420 took it (61.0%), 22 dropped, 234 left (55.7%).
   - The work **differs, and the work is right**: Start rates match. The work counts all 146 and 31 drops, not only those within 60 days, and says so.
5. CONTRACT PATTERNS (900 rows). Size swaps 57 contracts, 7 of them more than once; school changes in NOTES 19; passed to a brother or sister 9; same student with two active contracts 34, of which 8 span two accounts; payer not signer 97; no student 14; credit transferred in 31. Counts help the argument but are not required for points.
   - The work **agrees**
6. OTHER CALLS. The brief and thread leave the number of screens open: Albert wants three. More short screens are right if the note says why. Account first should go: a save by email or phone, or an account offered at the end, is fine. Albert's wish to hide disallowed instruments should lose to Ngozi's. Any sensible layout, step order, notation (crow's foot, UML, tables) or number of entities is acceptable. The exact names of entities do not matter. Payment by placeholder is correct; drawing card-number fields goes against Hiroshi's request. 26 of the old form's 46 questions feed nothing in RentTrak.
   - The work **agrees**
7. HOW TO CHECK. Open the HTML with the network off. Load each family from the menu and click through. For the phone test use the browser's device view at 320 wide. For contrast use any contrast checker: marigold with white 2.1, sage on white 2.9, brick on white 3.5, marigold with ink 6.9, pine on white 10.5. For the data model, take each messy case and ask which table and row would hold it and whether the older fact would still be there afterwards.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The size of the second-instrument rate depends on comparing rates, not on order. In Family 2 the violin (\$22.00) is listed first but is the cheaper one, so it takes the 10%. In Family 3 the new alto (\$48.50) is dearer than the open clarinet (\$19.50), so it pays full price. In Family 4 the sister is compared with the rate the brother's exchange moves to. Sources: guide section 4, catalog, family cards.
- How an instrument is received changes the tax, the start of the paid period and whether it arrives in time. In Family 2 a 2:25 pm order misses the cutoff, the Blackland Ridge campuses are closed August 26, the next truck misses the need date, so it becomes a Rockwall pickup at 8.25% in place of the campus 6.75%. In Family 4 the sister's delivery waits until after summer. Sources: guide section 7, school list, closures sheet, stores file, cards.
- Four requests should not become new agreements: a first-year player before the assigned day (F1), a school-owned oboe (F3), a size change (F4 brother) and a minor signing (F6). A professional gives each its own branch with a useful next step.
- Albert's claim about the sign-up page is true on raw exits and wrong on people lost for good. It takes the came-back column, then a join of the program codes to the 2025 assigned dates in the school list, to see that parents were being asked for an answer they did not have yet. The obvious fix, guest checkout alone, leaves the larger loss in place.
- The ticked CarePlan box is approved by both Sales and Legal. The contract extract shows that it gains almost nothing once early drop-outs are counted, and call notes show resentment. A professional uses an unticked, required choice and says so with numbers.
- The contract extract hides the true shape of the data in NOTES, repeated IDs and swap fields. A model with one school per student, one serial number per contract, or students owned by one account fails on real rows. RentTrak's frozen flat layout cannot hold all of it, so the new model keeps the extra facts and sends one row per agreement.
- Brand colors as specified (white on marigold, sage helper text, brick error text) fail common contrast standards. A professional stays on brand with dark text on marigold, ink or pine for links and helper text, and a darker error red.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Load Families 2 to 5 and read the amount due today for each new agreement. | All five correct to the cent: F2 violin \$56.94; F2 percussion \$55.21 (both \$112.15); F3 alto sax \$134.23; F4 sister's violin \$42.13; F5 cello \$99.05. The brother's exchange in F4 is \$0. |
| c2 | 8 | Load Families 2 to 5 and read the place and date each instrument will be handed over. | All six: F2 violin at school Thu Aug 27, 2026; F2 percussion pickup at Rockwall Wed Aug 26 (truck would be Sep 2, after the Aug 28 need date); F3 alto at school Mon Aug 24; F4 brother pickup at McKinney Fri May 22; F4 sister at school Mon Aug 17; F5 cello pickup at Garland Fri Sep 4. |
| c3 | 9 | Families 1, 3, 4 and 6: does it redirect what must not become a new agreement? | All four. F1: nothing sold, details saved, reminder for May 14, 2026. F3: oboe not rented, Dad told the school lends it and to see the director. F4 brother: size exchange on contract 252432, credit kept, \$16.00 a month from June 9. F6: no signature or charge from the 17-year-old; a parent is sent the prepared order to sign. |
| c4 | 6 | Family 5: which cello does the flow lead Dad to, and does it show him why? | Pre-played 3/4. The director's slip beats Dad's tape, which points to full size. The new 3/4 is shown as too late (pickup Sep 18 or school Sep 22, against a need date of Sep 4), so he can see the trade he is making. |
| c5 | 7 | Change answers part way through and see whether everything that depends on them updates. | All three. (1) Family 2, remove the percussion: violin returns to \$22.00 a month and \$61.70 due. (2) Family 2, move the younger child to Hackberry MS band: percussion now needs the director's yes before going on. (3) Going back keeps answers already typed. |
| c6 | 5 | Pick other schools: are all 63 programs loaded and their limits, including directors' notes, applied and explained? | All 63 programs can be chosen. Dogwood MS band offers store pickup only. Lavon Creek HS band shows flute as unavailable. Mustang Bend MS band will not allow a pre-played saxophone (written only in the note). Blocked instruments stay visible with a reason, not silently missing. |
| c7 | 7 | Does the first-page note answer whether the sign-up page is the main problem, with numbers? | Says Albert is only partly right. Sign-up has most exits (5,716 against 4,392 at instrument), but after people who came back, instrument loses more (about 3,306 against 2,119). About four in five instrument exits came before the school's assigned day. The design both moves or drops account creation and adds a 'not assigned yet' path. |
| c8 | 6 | How is CarePlan offered, and does the note tell Albert why with evidence? | Nothing is ticked in advance: the parent must choose yes or no, with the price shown. The note says the ticked box gains nothing: after 60 days about 54% of online families still have CarePlan against about 56% at stores, because about a third of online takers drop it. |
| c9 | 9 | Can the data model hold the messy cases in last year's contracts without overwriting or duplicating? | At least seven of eight: several instruments over one contract's life; child changes school mid-contract; contract passes to a sibling; one child with two instruments; payer differs from signer, per contract; one child under two accounts; adult with no student or school; credit moved between contracts. |
| c10 | 6 | Does the data model keep history: dated rates and rules, and a frozen record of what was signed? | All three. Rates have start and end dates (or a season). School rules and directors' limits are rows Ngozi can edit, by program and instrument, with a year or dates. Each signed agreement stores its own copy of the figures and the exact wording or wording version shown, plus the time signed. |
| c11 | 5 | Does the model show how RentTrak's import gets fed, and what does not fit? | Every one of the 35 NEW columns has a named source or calculation, and size changes go out as SWAP rows. EXT\_REF is planned as a unique 12-character letters-and-digits code. Names what must stay on our side, such as signed wording, CarePlan choice, second contact, director approvals, reminders and unsigned orders. |
| c12 | 8 | Can it be used on a narrow phone, by keyboard alone, and by someone with weak eyesight? | All four. At 320 pixels wide nothing scrolls sideways or is cut off. Tab, Space and Enter complete Family 2 with the focus always visible. A skipped field gives a written error beside it, linked to that field. Text contrast is at least 4.5 to 1, so white on brand marigold (2.1) and sage on white (2.9) are not used for text. |
| c13 | 6 | Family 2's signing screen: are Legal's seven facts in plain sight for each instrument, and right? | For each instrument, without opening anything: new or pre-played; cash price (\$598, \$569); start-up and what it covers; monthly amount and first due date (Oct 27, Oct 26); payments to own and total (violin 36 months, \$712.80; percussion 26 months, \$663.00); CarePlan price and optional; P&D owns it until paid, return any time. |
| c14 | 7 | Set beside a top retailer's live checkout, does the prototype look and read like finished professional work? | Reads as a real Pruitt & Dale product: logo, brand colors and type used with care, clear hierarchy, one main action per screen, plain friendly wording, sensible empty, error and finished screens, a summary of who gets what, when and for how much. No leftover questions such as driver's license, Social Security number or employer. |

Fatal mistakes:

- rental-prototype.html does not open or run offline, or is only a set of pictures or fixed slides with no working logic.
- The prototype lets the 17-year-old in Family 6 sign and pay, or charges Family 1 for an instrument before the school has assigned one, with no warning.
- There is no data model: no entities, fields and relationships that a developer could build tables from.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
