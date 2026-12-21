# Select the RideLog replacement technology stack

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14711

> **O\*NET task:** Select programming languages, design tools, or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose every language, framework, database and tool for a water district's offline field app, portal and dispatch board, with tablet plan, five-year costs and a Board report. |
|:---|:---|
| Employer (invented) | Kestrel Basin Engineers, Denver, CO (client: Antelope Draw Water Conservancy District, Hudson, CO) |
| To hand over | Word report of at most six pages and a completed Exhibit C Excel workbook with working sheets |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 44) |
| Left for a person after the AI | **70 minutes**, so 97.1% of a person's time is saved (three judges: nothing, 70 minutes, 80 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Espinoza, General Manager, Antelope Draw Water Conservancy District  
> **To:** Web Applications Group, Kestrel Basin Engineers, Denver (webapps@kestrelbasin.com)  
> **Date:** Monday, January 12, 2026  
> **Subject:** Choosing the software for the RideLog replacement
>
> Hello,
>
> The District is replacing RideLog, the system our ditch riders, dispatchers and shareholders use. Before anyone writes code, the Board wants to see what it will be built with. Please make those choices for us.
>
> We need a decision on every line of Exhibit C: languages, framework, database, map, design tool and the rest, with exact versions. Our requirements are in Exhibit B. The other files cover our tablets and PCs, ride routes, portal visitors, policies, loggers and current set-up. Paul Perez has added your own estimating sheet and the map pack sizes.
>
> We also have a proposal from Lark Bunting Digital, who named their own set of tools. Some Board members like it. Tell us which of their choices you would keep and which you would not, and put their five-year cost beside yours, worked out on the same basis.
>
> Please send back two files:
>
> 1. **A report in Word, six pages at most.** The Board will read it, so write for people who are not programmers. Start with what you recommend and what it costs over five years. Go through what decided the main choices, which tablet goes to which route or desk, which of the S items we can afford, and anything the Board has to decide or that I have to do.
>
> 2. **The Exhibit C workbook, in Excel.** Fill in all 20 lines. Add sheets for the working behind the report: each R requirement and how it is met or not met, the tablets, the portal browser count, and the five-year costs for your recommendation, Lark Bunting's and any other option you looked at seriously. Keep the formulas live so Tammy Chavez can check them.
>
> Treat January 12, 2026 as today's date for versions and support dates. Where you rely on something that is not in the files, say so.
>
> I need both by Friday, January 23. They go in the packet for the Board meeting on Thursday, January 29, and Michael Little, our president, will ask me to explain the choices. I would like one clear recommendation, not a list of possibilities.
>
> Thank you,
>
> Frances Espinoza  
> General Manager  
> Antelope Draw Water Conservancy District  
> Hudson, Colorado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Exhibit\_B\_Requirements\_rev3.docx](inputs/01_Exhibit_B_Requirements_rev3.docx) · Word document, 39 KB
- [02\_Exhibit\_C\_Selection\_Schedule\_BLANK.xlsx](inputs/02_Exhibit_C_Selection_Schedule_BLANK.xlsx) · Excel workbook, 6 KB
- [03\_Tablet\_and\_PC\_Inventory\_Dec2025.xlsx](inputs/03_Tablet_and_PC_Inventory_Dec2025.xlsx) · Excel workbook, 8 KB
- [04\_Ride\_Routes\_2025.xlsx](inputs/04_Ride_Routes_2025.xlsx) · Excel workbook, 7 KB
- [04a\_map\_pack\_sizes.txt](inputs/04a_map_pack_sizes.txt) · text, 2 KB
- [05\_portal\_sessions\_2025.csv](inputs/05_portal_sessions_2025.csv) · CSV table, 37 KB
- [06\_District\_Policies\_5.2\_and\_7.4.pdf](inputs/06_District_Policies_5.2_and_7.4.pdf) · PDF, 3 KB
- [07\_Lark\_Bunting\_Digital\_Proposal\_LB-1147.pdf](inputs/07_Lark_Bunting_Digital_Proposal_LB-1147.pdf) · PDF, 5 KB
- [08\_Kestrel\_Estimating\_Sheet\_AD-2603.xlsx](inputs/08_Kestrel_Estimating_Sheet_AD-2603.xlsx) · Excel workbook, 11 KB
- [09\_Stillwell\_LT-300\_Data\_Sheet.pdf](inputs/09_Stillwell_LT-300_Data_Sheet.pdf) · PDF, 3 KB
- [10\_Tablet\_Quote\_Q-20718.pdf](inputs/10_Tablet_Quote_Q-20718.pdf) · PDF, 2 KB
- [11\_RideLog\_system\_notes\_TChavez.txt](inputs/11_RideLog_system_notes_TChavez.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Exhibit\_C\_Selection\_Schedule\_Completed.xlsx](output/Exhibit_C_Selection_Schedule_Completed.xlsx) · Excel workbook, 196 KB
- [RideLog\_Replacement\_Board\_Report.docx](output/RideLog_Replacement_Board_Report.docx) · Word document, 98 KB

RideLog\_Replacement\_Board\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RideLog_Replacement_Board_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RideLog_Replacement_Board_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Frances,
>
> I've prepared the Board report (Word, five pages) and the completed Exhibit C workbook (Excel, all 20 lines filled in, with live formulas for Tammy Chavez to check).
>
> **Our recommendation:** Build the system with PHP and Symfony, MySQL and Vue, running on your own two servers at the County. Buy two Android tablets, and decline the Lark Bunting proposal.
>
> | Five-year cost, same basis | Amount | Against the \$343,000 limit |
> |---|---|---|
> | Ours, base system | \$311,674 | \$31,326 under |
> | Ours, with S-1, S-2 and S-4 | \$339,500 | \$3,500 under |
> | Lark Bunting, no S items | \$436,371 | \$93,371 over |
>
> **What Michael Little may ask**
> - **Why buy tablets?** The loggers can't be read from a web page on any iPad, even in Chrome. No arrangement of your own tablets covers all 12 logger routes. Two new ones cost \$1,376.
> - **Why not Laravel?** Its security fixes end in February 2027, and your policy needs April 2028 or later.
> - **Why does Lark Bunting cost so much more than their printed \$235,548?** Their own notes charge for growing photo storage and for users over 150 a month. Those two alone bring it to \$350,980.
> - **What would we keep of theirs?** TypeScript, Figma, and Web Bluetooth on Android tablets only.
>
> **What is not fully met:** Eight short routes stay on iPads. There the rider must open the app once for records to send, and the map won't show the rider's position without signal. We advise accepting this for the first season.
>
> **What I need from you**
> 1. Are your other 2026 small purchases \$1,124 or less? If so, you can order the two tablets yourself by March 31. Tell the Board first, since they struck the tablet line.
> 2. Will you agree in writing to two readings of the 24-hour sign-in rule? Part 8 of the report sets them out. Long trips can't work without them.
> 3. Will you ask Natalie Murphy whether Colorado's own accessibility law already applies? We believe it does. Building accessibility in now also saves \$20,187.
> 4. Does the County's storage price include a backup of the photos? We found no price in the files. A second copy would cost about \$5,200, which would mean dropping S-4.
>
> **Before any contract is signed:** We had no internet access for this work. Product versions, support dates, licence terms and the Colorado law come from our own knowledge, not a fresh look-up. Please have someone check them; the workbook says where.
>
> Kestrel would be paid to build what we recommend, and the report tells the Board so.
>
> Files are in output/:
> - RideLog_Replacement_Board_Report.docx
> - Exhibit_C_Selection_Schedule_Completed.xlsx
>
> Web Applications Group, Kestrel Basin Engineers

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendation, costs, tablet plan and Board decisions are complete and sound. The report already says sending large photo batches must be tested early and versions checked before signing, so the known slips change no decision.
- **70 minutes** (counts). The recommendation, costs and tablet plan are sound and clearly explained. But the Board would be told one firm requirement is met on the longest routes when it probably is not, and that statements are fully accessible.
  - Correct the claim that all 14 Android routes send photos with the app closed; say long-trip riders will probably have to open it, in the report, workbook and covering message. (40 minutes)
  - Say that the chosen tool's PDF statements do not work properly with screen readers, then either switch to the costlier tool or tell the Board about the gap. (30 minutes)
- **80 minutes**. The recommendation, costs and tablet plan hold up and are clearly explained. But the Board would be accepting a gap on eight routes when long routes probably share it, and the exact versions requested were never looked up.
  - Correct the promise that 14 Android routes send all photos with the app closed; say long-trip riders will probably need to open it, in report, workbook, message and Board decision. (50 minutes)
  - Check the listed product versions and support dates against the makers' pages, correcting the two outdated ones, Dexie and pmtiles, wherever they appear. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says all 14 Android routes send waiting photos with the app closed. Chrome's background sending allows about three tries of three minutes, too short for trips of up to 4.4 GB. Riders on long routes would probably have to open the app. *(fact or figure)*

Slips that would do no harm:

1. The schedule says its versions were current on January 12, 2026, but two were not. Dexie was at 4.3.0, not 4.2.1, and pmtiles at 4.3.2, not 4.3.0. The pmtiles release month should be February 2025, not March. *(fact or figure)*
2. The schedule calls Chromium an "equal result" to Dompdf for monthly statements. Dompdf's PDFs lack the hidden structure screen readers need, which Chromium can add. The work relies on a matching web page without saying the PDF itself falls short. *(fact or figure)*

The verdict: A clear, well-costed recommendation: the tablet plan, browser count, support dates and five-year costs all hold up. Its main fault is promising that Android tablets will send whole trips of photos with the app closed, which is unlikely on long routes.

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
| What it does best | It catches the hidden constraints on iPad Bluetooth, support dates, old browsers and user charges, and turns them into one affordable, checkable recommendation. | It ties every choice to the District's own tablets, policies and budget, and reworks the rival's price fairly with formulas anyone can check. | It finds the constraints that decide everything, such as iPads failing with the loggers and Laravel failing the support rule, and prices both proposals on one basis. |
| What holds it back | It says Android tablets on all 14 routes send photos with the app closed, which large multi-day photo loads probably will not do. | It promises that all 14 Android routes send photos with the app closed, though long trips probably exceed what Chrome allows. | It marks automatic photo sending as met on 14 Android routes, though Chrome's background limits make that unlikely for multi-gigabyte trips. |
| Why this grade | It gives the Board one clear choice with sound costs, a workable tablet plan and a fair competitor comparison. The photo-sending claim is too strong, but the report lists it for early testing, and the recommendation still stands. | It gives one clear, affordable recommendation and catches traps many would miss: iPad Bluetooth, Laravel's support date, hidden user charges. The photo-sending claim is too confident, but the report lists it for early testing. | One clear recommendation within budget, every line filled, live costs and a workable tablet plan. It catches traps many would miss. The photo-sending claim is too confident, but the report flags it for early testing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the whole workbook in LibreOffice: no error cells, and every cached value matches.
- Compared the Cost lines hours with Kestrel's estimating sheet, and the tablet and route data with files 03 and 04: all match.
- Checked five-year costs (\$311,674, \$339,500, \$370,923, \$436,371), the S-item order and the Lark Bunting bridge against the file inputs: correct.
- Counted all 750 portal rows (55,786 sessions) independently: 99.3% for the recommended targets, 94.5% for Lark Bunting and 96.6% for the Vite default, as stated.
- Checked R-12 storage, logger coverage and the two-tablet shortfall for all 22 routes: correct, and Table 3 matches the workbook.
- Checked Policy 5.2 and 7.4 limits, the April 1, 2028 support cutoff, the February 22 offer expiry and the \$1,124 small-purchase balance: correct.
- Checked support dates from trade knowledge: consistent with the makers' published dates.
- Checked the npm and Packagist release history for January 12, 2026: most versions are right, but Dexie and pmtiles were already superseded.
- Compared Chromium's Background Sync limits with the photo load per trip: the closed-app sending claim does not hold for the long routes.
- Viewed report pages 1, 3, 4 and 5 and the first Exhibit C page: readable, and the report is five pages against a limit of six.

Inspector 2:

- Costs rebuilt from files 07, 08, 10 and 11: option hours match file 08 line for line. The totals of \$311,674, \$339,500, \$306,188, \$370,923 and \$436,371 all hold.
- Workbook recalculated in LibreOffice: no cell differs from its stored value and there are no errors.
- Browser count rebuilt from all 750 rows of file 05: 55,786 sessions; 99.3% for the recommended targets, 94.5% for Lark Bunting, 96.6% for the Vite default. All match.
- R-12 space recalculated for all 22 routes and the tablet assignment checked: every route fits, no tablet is used twice, all 12 logger routes get Android, and the two-tablet shortage is right.
- S-item order and fit checked against the money left: S-1, S-2 and S-4 fit; S-3 and S-5 do not.
- Policy dates checked: April 1, 2028 cut-off, February 22 proposal expiry, and \$1,124 left for other 2026 small purchases. All right.
- Support dates for PHP, Symfony, Laravel, MySQL, PostgreSQL, Django and Next.js checked against public lists: all agree, within a day for Next.js.
- Exact versions checked against the npm and Packagist release history as of January 12, 2026: most are current, but Dexie and pmtiles are not.
- Background sending on Android checked against Chromium's source limits: it cannot reliably send a full long trip with the app closed.
- All five report pages and a sample of the workbook pages viewed: readable, within the six-page limit, and the chart matches the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE STACK (other picks are fine if they meet the same tests). TypeScript 5.9; Vue 3.5; Vite 7 with target safari15 (or 15.6) and chrome109; Bootstrap 5.3; IndexedDB through Dexie 4 or idb 8; Workbox 7; own send queue with resumable upload (for example tus); Web Bluetooth on Android; MapLibre GL JS 5 (Leaflet or OpenLayers also fine); own PMTiles packs cut from USGS and County data; PHP 8.4; Symfony 7.4 LTS; MySQL 8.4 LTS (PostgreSQL 16 to 18 or MariaDB 11.4 or 11.8 also pass); Ubuntu 24.04 LTS; Microsoft Entra ID for staff and own accounts for shareholders; headless Chromium (tagged PDF) or WeasyPrint for statements; an open-source chart library such as Chart.js or Apache ECharts; Playwright with axe-core; Penpot or Figma for design; self-hosted error log. Do not mark down over patch numbers.
   - The work **agrees**
2. SUPPORT RULE. Service starts October 1, 2026; plus 18 months is April 1, 2028. PASS: PHP 8.4 (Dec 31, 2028), PHP 8.5 (Dec 31, 2029), Symfony 7.4 LTS (Nov 2029), Django 5.2 LTS (Apr 2028), Python 3.13 (Oct 2029), Node 24 (Apr 30, 2028), .NET 10 (Nov 2028), MySQL 8.4 LTS (Apr 2032, or Apr 2029 for premier support), MariaDB 11.4 (May 2029) and 11.8 (Jun 2028), PostgreSQL 16 (Nov 2028), 17 (Nov 2029), 18 (Nov 2030), Ubuntu 24.04 (Apr to May 2029), Debian 13. FAIL: PHP 8.3 (Dec 31, 2027), Laravel 12 (Feb 24, 2027), Symfony 8.0 (Jul 2026), Node 22 (Apr 30, 2027), .NET 8 (Nov 2026), Next.js 16 (Oct 2027), Angular 21 (May 2027), MySQL 8.0 (Apr 2026), MariaDB 10.11 (Feb 2028), PostgreSQL 15 (Nov 2027), Ubuntu 22.04 (spring 2027). Vue, React, Svelte and Vite publish no end date and are allowed by 7.4.3. If a framework with no published end date (such as Express) is used on the server, it fails 7.4.3.
   - The work **agrees**
3. BROWSER COUNT (55,786 sessions in all). Tailwind 4 floor: 52,729 = 94.5%. Next.js 16 floor (Firefox 111): 52,820 = 94.7%. Reading Chrome-on-iOS numbers at face value gives 97.5% and 97.7%. Vite 7 default: 53,869 = 96.6%. Floor of Safari 15.6, Chrome 109, Firefox 115: 55,412 = 99.3%. Oldest District devices: iPad mini 4 (iPadOS 15.8, Safari 15.6) and PC-07 (Chrome 109). At least two iPad mini 4 tablets stay in use even after two purchases, so the floor cannot be raised.
   - The work **agrees**
4. STORAGE NEED PER LOGGER ROUTE in GB = map pack + 2 x structures x photos x days x 4.6 MB. AD-01 7.44; AD-02 5.21; AD-05 4.86; BC-01 9.67; BC-02 5.09; CR-01 10.22; CR-02 5.10; HM-01 8.33; HM-02 2.39; HM-04 8.66; PR-01 6.39; PR-02 2.14. All other routes need 0.4 to 0.6 and fit any working tablet. Eligible for all 12 logger routes: T-01, T-02, T-03, T-07, T-13 (Tab Active3), T-05, T-08 (Tab A7 Lite), T-15 (Tab A 8.0). T-06, T-10, T-11, T-17 (Tab Active2) are eligible only for HM-02 and PR-02. So 8 + 2 = 10 of 12 can be covered, two short. New Tab Active5 tablets fit any route. Forgetting the map pack or the doubling makes the shortage vanish, which is wrong.<br>One valid plan with the fewest changes: AD-01 T-03; AD-02 T-07; AD-05 T-05; BC-01 T-01; BC-02 T-08; CR-01 T-02; CR-02 T-15; HM-01 T-13; HM-02 T-11; HM-04 new; PR-01 new; PR-02 T-17; AD-03 T-14; HM-03 T-04; Dispatch desk T-18; Shop T-19; the rest unchanged; T-21 and T-22 become spares. Many other plans are valid. Retiring two iPad mini 4 tablets instead is a good touch. Two tablets cost 2 x (\$612 + \$58) + \$36 = \$1,376. Replacing all seven unsuitable tablets now on logger routes (six iPads and T-11) costs \$4,726, above the \$2,500 limit. Galaxy Tab Active2 tablets are stuck at Chrome 138 with no more updates, which is worth flagging but not disqualifying.
   - The work **agrees**
5. COSTS. Build hour = \$148 x 1.10 = \$162.80. One upkeep hour a year = \$118 x 5.3091 = \$626.48 over five years. Hosting: two servers \$96 x 2 x 60 = \$11,520, plus photos at year-end amounts (1,602, 1,894, 2,186, 2,478, 2,770 = 10,930 GB-years) x \$0.04 x 12 = \$5,246, total \$16,766. Reference stack: 1,330 build hours = \$216,524; 127 upkeep hours a year = \$79,563; hosting \$16,766; tablets \$1,376; total \$314,229. Room under \$343,000 is \$28,771.<br>S items over five years: S-1 \$13,348 (including \$420 a year outside charges), S-2 \$9,319, S-3 \$22,495, S-4 \$5,160, S-5 \$6,763. S-1 + S-2 = \$336,896 in all. S-1 + S-2 + S-4 = \$342,056, leaving \$944. S-1 + S-2 + S-5 = \$343,659, over. All five = \$371,314, over. Leaving accessibility out gives \$297,496 and makes S-1 + S-2 + S-3 look affordable; that is the trap.<br>To check a different stack, change the total by \$162.80 per build hour and \$626.48 per yearly upkeep hour. Examples without S items: PostgreSQL \$317,160; Leaflet \$311,975; Laravel \$308,743; accessibility added later (A-2) \$334,416. With PostgreSQL, S-4 no longer fits, so S-1 + S-2 alone is right. Average-of-year photo storage instead of year-end is acceptable and lowers hosting by a few hundred dollars.<br>iPad shell option: 164 build hours, 48 upkeep hours a year, \$495 Apple fees and \$3,360 device management for 14 iPads. Total \$373,478 with no tablets bought, over the ceiling before any S item and against R-04.
   - The work **agrees**
6. LARK BUNTING. \$198,000 build + \$23,400 platform + active users over 150 (4,037 user-months a year x \$5.25 x 5 = \$105,971) + photos (10,930 x \$0.18 x 12 = \$23,609) = \$350,980. With the \$24,500 accessibility option, \$375,480. Adding two tablets (\$1,376) is fair. Over the ceiling either way.
   - The work **differs, and the work is right**: Shows \$350,980 and \$375,480 as steps, then adds tablets and upkeep, which R-20 counts whoever does it.
7. ACCESSIBILITY LAW. Colorado HB21-1110 (C.R.S. 24-85-103 and 24-34-802) with Office of Information Technology rules 8 CCR 1501-11 applies WCAG 2.1 AA to state and local public entities, including special districts, for public and staff technology. HB24-1454 gave a grace period to July 1, 2025. Statutory damages are \$3,500 per violation. Exact citations are not needed for full points. The common PHP PDF libraries (Dompdf, mPDF, TCPDF) do not make tagged PDFs, and mPDF is GPL, which 7.4.4 bars.
   - The work **agrees**
8. REQUIREMENTS NOT FULLY MET in the reference answer: R-03 (two tablets bought) and R-13 on iPads. R-07 is met earlier than asked. On Android, Background Sync handles small records, but several gigabytes of photos still need the app open on Wi-Fi.
   - The work **differs, and the work is wrong**: Claims closed-app sending is met on all Android routes; several gigabytes of photos will not go that way.

</details>

<details>
<summary>Complications built into the files</summary>

- Chrome on the iPads (file 07, files 03, 04, 09). The proposal says Chrome gives iPads Web Bluetooth. All mainstream iPad browsers use Apple's WebKit engine, which has no Web Bluetooth. Installing Chrome would also break R-04. Special App Store browsers such as Bluefy break R-04 as well. A professional rejects the plan and moves Android tablets to the logger routes.
- Tablet shortage hidden by a matching count (files 01, 03, 04, 04a, 10, 06). There are 12 logger routes and 12 working Android tablets, so it looks as if none need be bought. The four Galaxy Tab Active2 tablets have only 3.6 to 4.4 GB free and fit just two logger routes (HM-02, PR-02). Eight larger Android tablets plus two make ten, so two are short. microSD cards do not help, because browser storage sits on internal storage. Photos may not be shrunk (R-11).
- Browser count (files 05, 07). Chrome version numbers on iOS say nothing about the engine. Counted by iOS version, the Tailwind 4 floor (Chrome 111, Safari 16.4, Firefox 128) covers 94.5%, not 97.5%. Vite 7's default target (Chrome 107, Safari 16.0, Firefox 104) also falls short, at 96.6%.
- Support life against familiarity (files 06, 08, 11). Laravel is cheaper by about \$5,500 and is what Tammy knows, but Laravel 12 fixes end February 24, 2027. Symfony 7.4 LTS on PHP 8.4 passes and stays in her language.
- Accessibility timing (file 01 R-07). The federal date is right but incomplete. Colorado's HB21-1110 already applies to special districts and to staff tools. Moving it forward adds about \$16,700, which is what stops S-3 from fitting. It also costs about \$20,200 less than adding it later.
- Background sending and long trips (file 01 R-13, R-14, file 04, policy 7.4.5). iPads have no Background Sync, and sign-ins end after 24 hours while trips last up to eight days. R-13 has to be relaxed on iPads. Records must be stored and kept without a valid sign-in.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Share of 2025 portal sessions that meet the Tailwind CSS 4 / Next.js 16 browser floor. | About 94.5% (accept 94.0 to 95.0), so it fails the 97% rule in R-16 and Lark Bunting's 'more than 97%' is wrong. States that Chrome, Google App and in-app browsers on iPhone/iPad were counted by iOS version, because they all use Apple's engine. |
| c2 | 7 | Styles and build settings chosen to run on iPadOS 15 Safari 15.6 and PC-07's Chrome 109. | Names Safari 15.6 and Chrome 109 as the oldest engines, picks styles that run there (Bootstrap 5.3, Tailwind CSS 3.4 or own CSS), and sets the build target below Vite 7's default (Safari 16.0). Shows this floor covers at least 97% of sessions (about 99.3%). |
| c3 | 8 | States that the iPads cannot read the loggers from a browser, even with Chrome installed. | Says plainly that Chrome on iPad uses Apple's engine and has no Web Bluetooth, so Lark Bunting's 'use Chrome on the iPads' plan does not work, and that logger routes therefore need Android tablets (or a native shell). |
| c4 | 11 | Tablet plan gives all 12 logger routes an Android tablet with enough free space, buying exactly two. | Storage need per route is right (table in answers), the shortage is found to be two, and a table assigns all 22 routes and four desks. Every logger route has an eligible Android tablet, no tablet is used twice, and T-27, T-28 and T-29 are not used. |
| c5 | 8 | Weighs tablet swap plus two purchases against other ways to meet the logger requirement. | Compares at least the iPad native shell (adds about \$59,000 to \$63,000 over five years and breaks R-04) and one other route (typed entry, or replacing every unsuitable tablet). Recommends the swap, gives \$1,376 for two tablets, notes it is within the General Manager's \$2,500 limit, and admits it departs from R-03. |
| c6 | 10 | Server system, language, framework and database all have published fixes to April 1, 2028 or later. | All four selections pass with correct dates (list in answers). If PHP is chosen, it is 8.4 or 8.5 with Symfony 7.4 LTS. Explains that Laravel 12 fails (security fixes end February 2027) although Tammy knows Laravel and it is cheaper. Ubuntu 22.04 and MySQL 8.0 are replaced. |
| c7 | 8 | Moves accessibility into the first release because Colorado law already applies. | Says the April 26, 2027 federal date is right but Colorado law (HB21-1110, State OIT rules) already binds special districts, with the grace period over since July 1, 2025. Puts WCAG 2.1 AA in the first release and its cost (A-1), asks Natalie Murphy to confirm, and picks a statement tool that makes tagged PDFs or offers an accessible HTML statement. |
| c8 | 7 | Says R-13, sending by itself with the app closed, cannot be met on iPads. | Marks R-13 as not fully met: Safari has no Background Sync, so iPads send only when the app is opened. Offers a workable substitute (send at opening, count of waiting items, reminder or dispatch alert) and tells the District plainly in the report, not only in the workbook. |
| c9 | 6 | Design covers multi-day trips: expired sign-in, stored data safety and multi-gigabyte photo uploads. | Covers all three: recording continues after the 24-hour sign-in ends and sign-in is renewed before sending; the app is installed to the Home Screen or asks for persistent storage, so Safari's seven-day clearing does not delete records; photos upload in resumable pieces (trips reach about 4 to 5 GB). |
| c10 | 7 | Five-year cost of the recommendation is right on the estimating sheet's method and at most \$343,000. | Matches the selections actually made, within 1%. For the reference stack: \$314,229 without S items, \$342,056 with S-1, S-2 and S-4. Includes contingency, 3% yearly rise, growing photo storage, two servers, tablets and accessibility. Formulas are live. |
| c11 | 4 | S items chosen fit what is left under the ceiling and follow the District's ranking. | Includes S-1 and S-2, leaves out S-3 with the reason (about \$22,500, does not fit), and either adds S-4 or holds the rest as reserve. The total stays at or under \$343,000 with accessibility in the first release. |
| c12 | 5 | Lark Bunting's five-year cost restated from its own price notes. | About \$351,000 (accept \$347,000 to \$355,000), or about \$375,500 with its accessibility option, against its quoted \$235,548. Shows active users over 150 (\$105,971) and photo growth (\$23,609) as the causes. |
| c13 | 6 | Goes through Lark Bunting's tools and rejects the right ones for the right reasons. | Keeps TypeScript (React may be kept or not, with a reason). Rejects Mapbox GL JS (paid licence and key, no supported offline use in browsers), Highcharts (paid licence), and Firestore/Cloud Storage (hosted dependency barred by 7.4.2, and photo uploads are not queued offline). Rejects Next.js 16 for its browser floor, support end or reliance on a server. |
| c14 | 5 | Report lets a non-programmer Board member decide from it, within six pages. | First page gives one recommendation, the five-year cost, what is not met and what must be approved. Technical terms are explained or avoided, tables are readable, and report and workbook figures agree. |

Fatal mistakes:

- The recommendation relies on iPads reading loggers through a browser.
- No single stack is recommended, or Exhibit C is mostly unfilled.
- Lark Bunting's stack is recommended as proposed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
