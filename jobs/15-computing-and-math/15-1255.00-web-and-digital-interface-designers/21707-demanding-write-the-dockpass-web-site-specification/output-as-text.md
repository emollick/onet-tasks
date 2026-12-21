# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DockPass\_Web\_Site\_Specification\_v1.0.docx

[Open the file](output/DockPass_Web_Site_Specification_v1.0.docx) · Word document, 2.3 MB

Wabansia Digital will quote a fixed price from this document. They start on Thursday 20 August and send the number by 2 September. Anything changed after that is a change order, so these choices need your yes or no now.

What you are asked to approve

| 1   | **This specification** as the basis for Wabansia’s fixed price: carrier booking, driver check-in by phone and kiosk, lobby displays, booth tablets and five public site pages. Pilot at Cicero 11 January 2027, all five sites by 1 March 2027.                                                              |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2   | **\$5,001 of equipment** out of your \$8,000: four iPads and three belt printers, because the old ones cannot run DockPass.                                                                                                                                                                                  |
| 3   | **Text messages to tell drivers their door**, sent only to drivers who agree. At most about **\$247 a month**.                                                                                                                                                                                               |
| 4   | **One exception to our web standard**, also signed by Jose Bishop: driver phone pages, public pages and lobby displays are built without our Frostline kit. Frostline fails on 7.7% of driver phone visits and on all eight displays. New players for the displays would cost \$4,960 and break the \$8,000. |

What it costs

| **Item**                                        | **Cost**                | **When and whose budget**                                                                                                                |
|-------------------------------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| 4 iPads at \$429, 3 printers at \$1,095         | **\$5,001** once        | Project equipment money. Order before 31 December, when the quotes end. \$2,999 is left; up to \$858 of it may go on two more old iPads. |
| Door texts                                      | **up to \$247** a month | Infrastructure. 19,871 arrivals a month at November’s peak rate, 1.1 texts each, \$0.0113 a text, every driver agreeing.                 |
| Building the site                               | **Not known yet**       | Wabansia’s quote, 2 September. You approve that separately.                                                                              |
| Hosting, text registration fees, entrance signs | **Not priced**          | Nobody has quoted these. Hosting and messaging are Infrastructure’s; signs are Facilities’.                                              |

What the texts buy: to save one hour of door time a day they must save 5.2 seconds a truck (3,600 seconds over 688 arrivals a day). The average truck now waits 41 minutes for its door. We have not measured the saving; the weekly numbers will show it.

What you are not getting

- **Free browser notifications.** On iPhones they work only after the driver saves our site to his home screen, and 49% of driver phone visits are on Apple devices. Texts do the job instead.

- **Check-in by itself at half a mile.** A web page cannot follow a locked phone. The driver parks and taps Check in.

- **Face matching.** Illinois law and our own privacy rules stand in the way. Instead the guard checks the photo licence before an outbound load leaves.

- **A door on the display in 10 seconds.** It takes up to 70, about 35 on average. Korvane allows too few calls until release 9.4, planned for August 2027.

- **New Windows on the kiosks.** Not needed: their edition is supported to January 2032. That avoids \$2,310.

- **Live chat**, and **driver details for seven years.** Nobody staffs a chat, and our standard deletes driver details at 13 months. Korvane keeps the appointment for seven years.

| Items 1 to 4: Mark Bennett, VP Operations | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ |
|-------------------------------------------|--------------------------------------------------------------------------------------|
| Item 4: Jose Bishop, Infrastructure       | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ |

DockPass web site specification

For Hassan Mejia, Wabansia Digital. From Stony Island Cold Storage Co. Contact: Alice Vandenberg, alice.vandenberg@stonyislandcold.com.

This document stands by itself. Price from it and from nothing else. “We” means Stony Island; “you” means Wabansia Digital. Figures marked **assumption** are listed in section 22.

| **Your question of 13 August**        | **Section**  | **Your question of 13 August**           | **Section**      |
|---------------------------------------|--------------|------------------------------------------|------------------|
| 1\. Every page, controls, errors      | 10 to 16     | 6\. Kiosk and display layouts in numbers | 12.1, 12.2, 13.1 |
| 2\. Every field                       | 10 to 16, 23 | 7\. Server software, languages, versions | 5                |
| 3\. Browsers, systems, devices tested | 4            | 8\. Who supplies what                    | 19               |
| 4\. How current each screen is        | 6            | 9\. What we have decided not to do       | 20               |
| 5\. Each system you connect to        | 7 and 8      | Answers to our own staff’s 35 asks       | 2                |

Contents

[1 What DockPass is 3](#what-dockpass-is)

[2 Answers to the 35 asks of 5 August 4](#answers-to-the-35-asks-of-5-august)

[3 Volumes to design for 6](#volumes-to-design-for)

[4 Browsers and devices tested at acceptance 7](#browsers-and-devices-tested-at-acceptance)

[5 Software, languages and hosting 8](#software-languages-and-hosting)

[6 How current each screen is 9](#how-current-each-screen-is)

[7 Korvane 10](#korvane)

[8 Other connections 13](#other-connections)

[9 Rules for every screen 15](#rules-for-every-screen)

[10 Carrier office: C1 to C6 17](#carrier-office-c1-to-c6)

[11 Driver on a phone: P1 to P5 23](#driver-on-a-phone-p1-to-p5)

[12 Driver at a lobby kiosk: K1 to K6 26](#driver-at-a-lobby-kiosk-k1-to-k6)

[13 Lobby display: B1 29](#lobby-display-b1)

[14 Booth guard: G1 to G3 31](#booth-guard-g1-to-g3)

[15 Public site pages: W1 33](#public-site-pages-w1)

[16 Carrier Relations pages and weekly numbers 34](#carrier-relations-pages-and-weekly-numbers)

[17 What is kept, why and for how long 35](#what-is-kept-why-and-for-how-long)

[18 Accessibility, security, speed and load 36](#accessibility-security-speed-and-load)

[19 Who supplies what, and dates 37](#who-supplies-what-and-dates)

[20 Not in this work 38](#not-in-this-work)

[21 Acceptance tests 39](#acceptance-tests)

[22 Assumptions, checks and the one exception 40](#assumptions-checks-and-the-one-exception)

[23 Driver words in three languages 42](#driver-words-in-three-languages)

[24 Texts, emails, slip and gate pass 44](#texts-emails-slip-and-gate-pass)

#### What DockPass is

Trucks deliver to and collect from our five cold stores by appointment. DockPass is one web site with four groups of users, plus public pages and a small set of pages for our own Carrier Relations team. It replaces booking by phone and email, the paper sign-in sheet in the driver lobby, and an old iPad app called GateLog.

| **Who**             | **What they do**                                             | **Where**                               | **Screens**           |
|---------------------|--------------------------------------------------------------|-----------------------------------------|-----------------------|
| Carrier office      | Book, change and cancel dock appointments                    | Own computer, signed in                 | C1 to C6              |
| Driver              | Checks in on arrival, waits, is told which door to back into | Own phone, or a lobby kiosk; no account | P1 to P5, K1 to K6    |
| Anyone in the lobby | Reads doors called and trucks waiting                        | Wall display, nothing to touch          | B1                    |
| Booth guard         | Logs trucks in and out, prints the gate pass                 | iPad at the gate, signed in             | G1 to G3              |
| The public          | Finds a site: address, truck entrance, hours                 | Any phone or computer                   | W1, one for each site |
| Carrier Relations   | Opens carrier accounts, edits site page text                 | Office PC, signed in                    | S1, S2                |

DockPass sits in front of **Korvane**, our warehouse management system, and replaces no part of it. Korvane owns every appointment. Our dock clerks assign doors in Korvane and nowhere else; they get no DockPass screen. About 40% of appointments arrive by EDI (orders sent from computer to computer) straight into Korvane and never touch DockPass until the truck arrives. Their drivers still check in through DockPass, with a number but without our confirmation email or QR code.

##### A visit from booking to exit

| **Step**               | **Who**        | **In DockPass**              | **In Korvane**                                     |
|------------------------|----------------|------------------------------|----------------------------------------------------|
| 1\. Book               | Carrier office | C2 or C3                     | New appointment, status S, with an 8-digit number  |
| 2\. Arrive at the gate | Guard          | G2, Mark in                  | Nothing; kept in DockPass                          |
| 3\. Park and check in  | Driver         | P1 and P2, or K1 to K5       | Status A, arrival time, name, phone, trailer, note |
| 4\. Wait               | Driver         | P3, B1                       | Nothing                                            |
| 5\. Door given         | Dock clerk     | P4, B1, text message         | Status D and a door, set by the clerk in Korvane   |
| 6\. Load or unload     | Dock clerk     | P4 says “You are at door 31” | Status W, then C, set by the clerk                 |
| 7\. Leave              | Guard          | G2 Mark out, G3 gate pass    | Departure time and seal number                     |

##### Our five sites

| **Code** | **Site**      | **Address**                                  | **Doors** | **Open (site clock)** | **Time zone** | **Dock office** |
|----------|---------------|----------------------------------------------|-----------|-----------------------|---------------|-----------------|
| CIC      | Cicero        | 5218 W. 31st St, Cicero, IL 60804            | 38        | 24 hours, Mon–Sat     | Central       | 708-555-0142    |
| BDF      | Bedford Park  | 6900 S. Lavergne Ave, Bedford Park, IL 60638 | 54        | 24 hours, every day   | Central       | 708-555-0117    |
| PUL      | Pullman       | 11140 S. Langley Ave, Chicago, IL 60628      | 22        | 05:00–22:00, Mon–Sat  | Central       | 773-555-0186    |
| JOL      | Joliet        | 2405 Millsdale Rd, Joliet, IL 60436          | 46        | 24 hours, Mon–Sat     | Central       | 815-555-0129    |
| BEN      | Benton Harbor | 1480 Yore Ave, Benton Harbor, MI 49022       | 16        | 06:00–18:00, Mon–Sat  | **Eastern**   | 269-555-0164    |

176 doors in all. Phone signal in the yards is good except at Pullman, where it is fair and weak on the north side.

##### Words used here

| **Word**               | **Meaning**                                                                                                      |
|------------------------|------------------------------------------------------------------------------------------------------------------|
| **Appointment number** | Eight digits, given by Korvane. The driver’s key to everything.                                                  |
| **Carrier code**       | Four letters that identify a trucking company (SCAC), for example KTRN.                                          |
| **Check in**           | The driver tells us he has arrived and is parked. Not the same as **Mark in**, which the guard does at the gate. |
| **Clerk**              | A dock clerk in our dock office, working in Korvane.                                                             |
| **Copy**               | The DockPass database’s own copy of appointments read from Korvane (section 6).                                  |
| **CSS px**             | Layout pixels. On the kiosk one CSS px is three screen pixels.                                                   |
| **Frostline**          | Frostline UI 4.2.0, our React component and style package. We give you the package.                              |
| **Visit**              | One check-in by one driver against one appointment.                                                              |

#### Answers to the 35 asks of 5 August

Our staff made 35 asks at a workshop. This is the answer to each: **19 in, 10 in with a change, 6 out**. Price what the rest of this document specifies, not the ask.

| **No.** | **Ask**                                         | **Answer**           | **Reason, and what we do**                                                                                                                                                                                          |
|---------|-------------------------------------------------|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A-01    | Carrier accounts; one person manages colleagues | **In**               | Screen C6. Each carrier has at least one admin who invites and removes users. Carrier Relations opens the carrier itself on S1.                                                                                     |
| A-02    | Book an appointment, only open times            | **In**               | Screen C2. Times are read from Korvane when asked for. A time is not held until booked, so a lost race shows up to three nearest times.                                                                             |
| A-03    | Change or cancel up to 4 hours before           | **In**               | Screen C4. Inside 4 hours the buttons give way to the dock office number.                                                                                                                                           |
| A-04    | Repeat weekly, up to 8 weeks                    | **In**               | Screen C2. Korvane has no repeat, so DockPass makes one booking for each week and gives a result for each.                                                                                                          |
| A-05    | Upload up to 50 bookings, answer for each line  | **In with a change** | Screen C3. Every line gets an answer, but not at once: up to 13 minutes for 50 lines, because Korvane limits calls. Results fill in as they come and are emailed.                                                   |
| A-06    | Confirmation email, calendar file, QR code      | **In**               | Section 24.2. For bookings made in DockPass. EDI bookings do not pass through it and get none.                                                                                                                      |
| A-07    | Carrier’s own 90-day on-time record             | **In**               | Screen C5. Late means more than 30 minutes after the start, the same line as A-15.                                                                                                                                  |
| A-08    | Works on any browser                            | **In with a change** | Named versions instead (section 4). They cover 99.3% of carrier sessions, including the 23.5% on Windows 10. Chrome 109 on Windows 7 and 8.1 is out.                                                                |
| A-09    | Live chat                                       | **Out**              | Nobody is assigned to answer it. Carrier Relations’ phone and email are in Help on every carrier page.                                                                                                              |
| A-10    | Check in by number or QR, no account            | **In**               | Screens P1 and K2. On a phone, the phone’s own camera app opens the QR code, so the page needs no camera.                                                                                                           |
| A-11    | Automatic check-in within half a mile           | **Out**              | A browser gives a page no location once the phone is locked or the page is closed. Instead the driver taps Check in when parked, from a sign at the truck entrance. P1 opens with “Park first”.                     |
| A-12    | Door by free browser notification               | **Out**              | iPhones deliver these only if the driver first saves the site to his home screen. Instead: a text message to drivers who agree, at \$0.0113 each (section 8.2).                                                     |
| A-13    | English, Spanish, Polish                        | **In**               | All driver screens, the lobby display, texts, slip and public pages. Texts leave out some accents so each stays one paid segment.                                                                                   |
| A-14    | Wait in the cab, screen off                     | **In with a change** | P3 shows waiting or called. The screen-off part works by text, so only for drivers who agree to texts. Others keep the page open or watch the display.                                                              |
| A-15    | More than 30 minutes late                       | **In**               | Check-in goes on, the driver is told, and the clerk sees “LATE 45 MIN” in Korvane’s note field.                                                                                                                     |
| A-16    | Kiosk: same steps, 90 seconds                   | **In**               | Screens K1 to K6, one question to a screen. Time budget 79 seconds typing everything (section 12.4).                                                                                                                |
| A-17    | Scan licence to fill in the name                | **In**               | Screen K3a. The barcode is read on the kiosk; only the name is kept.                                                                                                                                                |
| A-18    | Match face to licence, refuse check-in          | **Out**              | A face match is biometric data: Illinois law requires written consent, and our standard requires Risk’s agreement first. Instead the guard must confirm the photo licence before Mark out of an outbound load (G2). |
| A-19    | Same header, language and Help top right        | **In with a change** | True on every page but the kiosk. There the top of the screen is 70.5 in from the floor and the reach limit is 48 in, so the logo stays on top, and language and Help sit in a bar at the bottom.                   |
| A-20    | Kiosk back to start after 30 seconds            | **In with a change** | At 30 seconds the details are covered and “Are you still there?” shows for 20 seconds, then the visit is erased. Accessibility rules require the warning.                                                           |
| A-21    | Print a slip, no dialog                         | **In**               | Screen K5. Edge starts with its kiosk printing switch, so no dialog can appear.                                                                                                                                     |
| A-22    | Replace Windows 10 on six kiosks                | **Out**              | The kiosks run Windows 10 IoT Enterprise LTSC 2021, which its maker supports to 13 January 2032. October 2025 was the end for ordinary Windows 10. Avoids \$2,310.                                                  |
| A-23    | Door on the display within 10 seconds           | **In with a change** | Within 70 seconds, about 35 on average. Ten seconds would need 138 Korvane calls a minute; DockPass has 44. Korvane 9.4 removes the cause (section 7.4).                                                            |
| A-24    | No driver names on the display                  | **In**               | B1 shows appointment number, carrier code and door.                                                                                                                                                                 |
| A-25    | Display built from Frostline                    | **Out**              | Frostline needs Chrome 111. Six displays run Chrome 53 and two run Chrome 79. Instead B1 is plain HTML using Frostline’s colours and type.                                                                          |
| A-26    | Guard finds a truck, marks in or out            | **In**               | Screens G1 and G2.                                                                                                                                                                                                  |
| A-27    | Gate pass to the belt printer by Bluetooth      | **In with a change** | Same belt printer, by Wi-Fi. Safari on the iPad cannot print to it by Bluetooth. The pass goes through the site’s print server. Three Bluetooth-only printers are replaced.                                         |
| A-28    | Guard signs in once a shift                     | **In**               | 12-hour session on the managed iPad, our standard’s limit.                                                                                                                                                          |
| A-29    | Check-in shows in Korvane at once               | **In with a change** | Within 10 seconds for 95 in 100 check-ins; they go ahead of every other call. Korvane cannot store most Polish letters, so it gets plain letters and DockPass keeps the real spelling.                              |
| A-30    | Wall-clock time at each site                    | **In**               | Korvane keeps all sites on Chicago time. DockPass converts for Benton Harbor, one hour ahead (section 9.1).                                                                                                         |
| A-31    | Around the clock, even with Korvane down        | **In**               | Check-ins are stored and sent later. Korvane’s interface stops every night from 02:00 to 02:40. New doors cannot be shown in that time; section 7.5 says what drivers see.                                          |
| A-32    | Public page for each site, found by search      | **In with a change** | W1, five sites in three languages, built to be indexed. Nobody can promise a place in search results, so we test that the pages can be indexed.                                                                     |
| A-33    | Meets the web platform standard                 | **In**               | One exception, to the front-end kit only (section 22.3). None to accessibility, privacy or security.                                                                                                                |
| A-34    | Weekly numbers                                  | **In**               | An email with a spreadsheet file every Monday at 06:00 (section 16.3). No report screen.                                                                                                                            |
| A-35    | Driver details for seven years                  | **In with a change** | Driver name, phone and consent are deleted 13 months after the visit, as our standard requires, in DockPass and in Korvane. The appointment stays in Korvane for seven years.                                       |

#### Volumes to design for

Source: every Korvane appointment at all five sites from 3 to 22 November 2025, our peak: 14,831 appointments. Times in that file are Chicago time. Design for twice the peak hour and the peak minute (section 18.4).

| **Measure**                                            | **Figure**                          | **Detail**                                                                                     |
|--------------------------------------------------------|-------------------------------------|------------------------------------------------------------------------------------------------|
| Appointments on the busiest day                        | 1,048                               | 18 November: BDF 318, JOL 268, CIC 236, PUL 138, BEN 88                                        |
| Arrivals, three weeks                                  | 13,757                              | 688 a day over 20 days; 833 on an average weekday; 959 on the busiest day                      |
| Arrivals a month at that rate                          | 19,871                              | 13,757 ÷ 3 weeks × 52 ÷ 12                                                                     |
| Busiest hour for arrivals                              | 94                                  | All sites, 18 November 09:00. Busiest hour at one site: BDF 35, JOL 30, CIC 25, PUL 14, BEN 13 |
| Busiest minute                                         | 7 arrivals                          | 12 arrivals and departures together                                                            |
| Wait from arrival to door                              | 41 minutes average                  | Median 35; one truck in ten waits over 72 minutes                                              |
| Most trucks waiting at once                            | 87                                  | At one site: BDF 41, JOL 28, CIC 24, PUL 14, BEN 12                                            |
| More than 30 minutes late                              | 8.2%                                | 1,127 of 13,757 arrivals                                                                       |
| Earliest arrival                                       | 109 minutes early                   | Sets how early check-in opens                                                                  |
| No-shows                                               | 3.3%                                | 475 of 14,232 appointments not cancelled. 599 were cancelled                                   |
| How booked                                             | EDI 40.5%, phone 34.6%, email 24.9% | The 59.5% by phone and email is what DockPass takes over                                       |
| Busiest hour for phone and email bookings              | 118 on a Saturday, 69 on a weekday  | Saturday 15 November 08:00; Monday 3 November 10:00                                            |
| Most phone and email bookings, one carrier, one Monday | 40                                  | Fits the upload limit of 50                                                                    |
| Carriers                                               | 22 codes                            | Each needs an account before its first booking                                                 |
| Arrivals between 02:00 and 02:40                       | 7.5 a night, 14 at most             | All sites, while Korvane’s interface is stopped                                                |

Even if every driver used a kiosk, one kiosk at 90 seconds a driver serves 40 an hour, above the busiest hour at every one-kiosk site. Bedford Park has two. The six already bought are enough.

#### Browsers and devices tested at acceptance

Source for shares: sessions on our present driver and carrier pages, 1 May to 31 July 2026 (54,197 driver, 21,048 carrier). **Runs on** is the oldest version you support. **Tested on** is the list we test at acceptance. On the day acceptance starts we add the then-current major version of Chrome, Edge, Safari and Firefox and write it in the test record.

[TABLE]

How sessions were counted: iPhone browsers by iOS version; Samsung Internet by the Chrome version inside it (18 is Chrome 99, 21 is 110, 22 is 111). On a browser below the limit, C, G and S pages show one line of plain HTML: “This browser is too old for DockPass. Use Chrome or Edge 111 or later, Safari 16.4 or later, or Firefox 128 or later.”

#### Software, languages and hosting

##### Versions

Our standard says a named version must receive security fixes from its maker, free, until at least 1 March 2028: twelve months after the last site goes live on 1 March 2027. Three versions in the standard’s own list fail that, so it tells us to name later ones.

| **Layer**                              | **Use**                                                                                      | **Fixes until**                              | **Not**                                                         |
|----------------------------------------|----------------------------------------------------------------------------------------------|----------------------------------------------|-----------------------------------------------------------------|
| Server application                     | ASP.NET Core on .NET 10 (LTS), C# 14                                                         | 14 November 2028                             | .NET 8: ends 10 November 2026                                   |
| Front-end build                        | Node.js 24 (LTS)                                                                             | 30 April 2028                                | Node.js 20: ended 30 April 2026. Node.js 22: ends 30 April 2027 |
| Database                               | PostgreSQL 17, SQL                                                                           | 8 November 2029                              | PostgreSQL 14: ends 12 November 2026                            |
| Front end, signed-in and kiosk screens | Frostline UI 4.2.0, React 19.1, TypeScript 5.8, Tailwind CSS 4.1, Vite 7, i18next 25.2       | We maintain Frostline and move these with it | Frostline 3: archived, no fixes                                 |
| Front end, P1 to P5, W1, B1            | HTML pages made on the server (Razor Pages), plain CSS, plain JavaScript. B1 in ECMAScript 5 | Not applicable                               | Frostline, React, Tailwind                                      |
| Print agent                            | Windows service on .NET 10, C# 14                                                            | 14 November 2028                             | n/a                                                             |
| Kiosk system                           | Windows 10 IoT Enterprise LTSC 2021 (already installed)                                      | 13 January 2032                              | n/a                                                             |
| Site print servers                     | Windows Server 2022 (already installed)                                                      | 14 October 2031                              | n/a                                                             |
| Source, deployment                     | GitHub Enterprise Cloud, GitHub Actions (YAML), in our organisation                          | Service                                      | n/a                                                             |
| Error and speed records                | Azure Application Insights                                                                   | Service                                      | n/a                                                             |

The dates are the makers’ published support dates. They were not in our project files; Infrastructure confirms them by 2 September (section 22.2).

##### Hosting

(picture: Diagram. Browsers, kiosks, displays and iPads connect to Azure Front Door, then to the DockPass web application. The application uses Entra for sign-in, Twilio for texts and Azure Communication Services for email. One worker makes all calls to Korvane. A print agent on each site server calls out to DockPass and prints to booth printers.)

Figure 1. The parts of DockPass and which way each connection is opened.

- Our Microsoft Azure subscription, Central US: App Service for Linux, Azure Database for PostgreSQL, Azure Front Door, Key Vault. We own and pay for it.

- Three environments: development, staging, production. Staging never holds real driver or carrier data. Deployment must not interrupt check-in; use App Service deployment slots.

- **Nothing in Azure can open a connection into a site network.** Site networks allow outbound port 443 only. Kiosks, displays, iPads and print servers always call out.

- Public address: stonyislandcold.com. Front Door sends these paths to DockPass: /driver, /d, /carriers, /sites, /es/sites, /pl/sites, /booth, /kiosk, /display, /staff, /hooks. /driver and /carriers replace pages that exist today.

#### How current each screen is

Korvane 9.2.6 cannot tell DockPass that something changed, so DockPass has to read. One background worker re-reads today’s list for every open site once every 60 seconds and stores it as the **copy**. Screens read the copy, never Korvane.

| **Screen**      | **Shows**                    | **How old at most**                                                           | **How it gets that way**                                                                        |
|-----------------|------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| B1 display      | Doors called, trucks waiting | **70 seconds** after the clerk’s change; 35 on average                        | 60 s until the page is read again + 1 s answer + 2 s to store + 5 s display refresh, rounded up |
| P3, P4 phone    | Waiting, door, door changed  | **75 seconds** while open; refreshed at once when the phone is woken          | Same, but the page refreshes every 10 s                                                         |
| Text message    | Door                         | Handed to Twilio within **70 seconds**                                        | Sent when the worker sees the change. Delivery after that is the phone network’s                |
| G1, G2 booth    | Today’s trucks               | 75 seconds for Korvane’s changes; at once for guard and driver actions        | Page refreshes every 10 s                                                                       |
| C2 open times   | Times that can be booked     | Read live on request; the time of reading is shown                            | One Korvane call for each request                                                               |
| C4 appointments | Today                        | 75 seconds                                                                    | The copy; page refreshes every 10 s                                                             |
| C4 appointments | Later dates                  | At once if made in DockPass. Phone, email and EDI bookings: by 06:00 next day | Night read of the next 9 days. Korvane is read live before any change or cancel                 |
| C5 our record   | Last 90 days                 | Complete to the end of yesterday                                              | Night read of yesterday                                                                         |
| K screens       | The driver’s own appointment | 75 seconds; read live if not in the copy                                      | The copy, then one call                                                                         |
| W1, S1, S2, C6  | DockPass’s own data          | W1 within 5 minutes of Publish; others at once                                | No Korvane call                                                                                 |

Every screen that shows copied data also shows **“Updated hh:mm:ss”**, the time the worker last read that site. After 2 minutes without a successful read the delay message in section 7.5 appears.

**After Korvane 9.4** (planned for August 2027, not part of this work) Korvane can send door changes within 2 seconds. Keep the reading of changes behind one interface, so that a message receiver can replace the 60-second read without touching any screen.

#### Korvane

##### What it is and how to reach it

| **What**             | Our warehouse management system, release **9.2.6**, one installation for all five sites, on our server in Bedford Park. Interface: Korvane Dock & Yard API, version 3. Questions go to Emeka Nunez through Alice Vandenberg. |
|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Protocol**         | JSON over HTTPS (HTTP/1.1, TLS 1.2 or later). Base address https://\<server\>/kv/dy/v3. Reached only from our Azure network by private link, which we set up.                                                                |
| **Sign-in**          | Header X-KV-Key. There is **one key for the whole company**, shared with our EDI bridge. No second key can be issued. It stays in Key Vault; only the worker reads it. No page, script or device holds it.                   |
| **No browser calls** | Korvane sends no CORS headers. Every call is made by the DockPass worker.                                                                                                                                                    |
| **Call limit**       | **60 calls in any 60 seconds for the whole installation.** Every call counts, errors too. Over the limit, every caller, EDI included, is refused for 60 seconds. The limit cannot be raised.                                 |
| **Page size**        | 50 at most. Larger pages, filters by status or change time, and events all need 9.4. Release 9.2.6 silently ignores those filters.                                                                                           |
| **Text**             | ISO-8859-1 (Latin-1). Any other letter is stored as “?” with no error (section 9.2). Send JSON as ASCII with \u00xx escapes (**assumption**).                                                                                |
| **Times**            | Chicago time, YYYY-MM-DD HH:MM, no zone, for every site (section 9.1).                                                                                                                                                       |
| **Nightly stop**     | 02:00 to 02:40 Chicago time every night. Calls get 503 and nothing is queued.                                                                                                                                                |
| **Database**         | Never write to it directly. That voids our support.                                                                                                                                                                          |


… (the rest is in the original file)
