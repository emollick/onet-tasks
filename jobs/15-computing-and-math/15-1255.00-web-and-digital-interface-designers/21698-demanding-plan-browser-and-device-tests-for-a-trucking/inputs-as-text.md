# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BendLink\_5.0\_release\_scope.docx

[Open the file](inputs/BendLink_5.0_release_scope.docx) · Word document, 193 KB

#### BendLink 5.0 release scope

Moccasin Bend Freight Lines, Digital Products. DP-2026-031, version 1.4, 2 April 2026. Owner: Leilani Yazzie. Sponsor: Carl Gordon, VP Operations.

##### Background

BendLink is the website drivers, shippers and our own staff use to run a load from offer to payment. Release 5.0 replaces every screen. The partner connections carry over from 4.3. There is one site and one set of pages; the layout changes with the width of the screen and the kind of user.

Drivers use it on their own phones, on company iPads and on the tablet fixed in the cab, where it opens inside the cab shell launcher. Our tractors are governed at 65 mph. Shippers use it at their desks and, at Conasauga Floorcoverings, on terminals at the dock. Conasauga was 11% of 2025 revenue. Dispatch and billing use it on company PCs.

Terminals at Jersey Pike, Dalton and Knoxville are on Eastern time. Smyrna and Bessemer are on Central.

##### What it has to do

| No.  | Getting in                                                                                                                                                                                              |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-01 | Drivers sign in with driver number and a 6-digit code sent by text. Code lasts 5 minutes; three wrong codes locks the number for 15 minutes. The code fills in from the text where the phone allows it. |
| R-02 | Shippers sign in with email and password. After 28 idle minutes a warning offers to stay signed in; at 30 they are signed out. Anything half entered is there when they sign back in.                   |
| R-03 | In the cab there is no sign-in page. The launcher passes the driver and tractor to BendLink.                                                                                                            |
| R-04 | Menu is a bottom bar below 768 px wide, a side rail from 768 to 1279 px and a full left menu from 1280 px.                                                                                              |

| No.  | In the cab                                                                                                                                                                                             |
|------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-05 | When the tractor is moving faster than 5 mph the cab tablet shows the Next stop card and nothing else. It unlocks after 10 seconds at 5 mph or below. Speed comes from RoadPulse, not from the tablet. |
| R-06 | The cab tablet can be left on for a full week without a restart.                                                                                                                                       |

| No.  | Offers                                                                                                                          |
|------|---------------------------------------------------------------------------------------------------------------------------------|
| R-07 | Offers list newest first with a live countdown. At zero the offer goes and cannot be accepted.                                  |
| R-08 | If two drivers accept the same load, the first gets it and the second sees Already taken.                                       |
| R-09 | An offer whose trip drive time is more than the driver's remaining drive time shows a warning and Accept asks for confirmation. |

| No.  | Stops                                                                                                                                |
|------|--------------------------------------------------------------------------------------------------------------------------------------|
| R-10 | Check in is offered within half a mile of the stop. Phones and iPads use their own location. Cab tablets use the RoadPulse position. |
| R-11 | If location is off or refused, the driver can check in by hand with a reason.                                                        |
| R-12 | All stop times show in the stop's own local time with the zone, for example 1:05 PM CT.                                              |
| R-13 | Detention starts 2 hours after check-in. The consignee signs on screen with a finger; signature saves as an image on the load.       |

| No.  | Documents                                                                                                                                                                                       |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-14 | Driver takes a photo or picks a file. JPEG, PNG, HEIC or PDF, up to 12 pages, 10 MB a page.                                                                                                     |
| R-15 | With no signal, photos are saved on the device and go by themselves when signal is back, using the browser's background sync. The driver can close BendLink and does not have to open it again. |
| R-16 | Each document shows Received, Reading, then Filed or Needs retake. Status never goes backwards. Needs retake names the page and says why.                                                       |

| No.  | Pay                                                                                                                                                                                                                                       |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-17 | Drivers see every settlement for the last 12 months and can open each as a PDF.                                                                                                                                                           |
| R-18 | A settlement of up to \$1,500 can be moved to the driver's pay card, once, for the full amount. Card and Transfer button are in a QuickHaul Pay panel embedded in our page. Phones, iPads and desktop only; not offered in the cab shell. |
| R-19 | A declined transfer says so in plain words, with the reason and what to do next.                                                                                                                                                          |
| R-20 | No settlement is ever paid twice, whatever the driver or the connection does.                                                                                                                                                             |

| No.  | Shippers and staff                                                                                                                                                      |
|------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-21 | Shipment list up to 500 rows, with filter and sort that keep their place when the user comes back.                                                                      |
| R-22 | Map shows each tractor's last position, speed in mph and how old the position is.                                                                                       |
| R-23 | Find times shows open dock slots from DockSlot; user books or changes an appointment. If someone else takes the slot first, the user picks again without starting over. |
| R-24 | If DockSlot is busy or down, BendLink keeps what the user entered, says what is happening and tries again when allowed.                                                 |
| R-25 | Bill of lading prints on one Letter page. Proof of delivery downloads as PDF. List exports as CSV.                                                                      |
| R-26 | Dock page for shipper terminals at 1280 x 800 with no scrolling for five appointments. Load number can be scanned; the scanner types the number and then Enter.         |

| No.  | Everywhere                                 |
|------|--------------------------------------------|
| R-27 | English and Spanish for every driver page. |
| R-28 | WCAG 2.1 level AA on every page.           |
| R-29 | First page usable within 4 seconds on 4G.  |

##### Screens

Driver pages on a phone: Docs and Pay. Orange outline marks the part QuickHaul Pay supplies.

(picture)

Offer in the cab shell, CT8 size, 1024 x 600 with the launcher bar taken off.

(picture)

Dock page, 1280 x 800.

(picture)

##### Not in this release

No app store app. No changes to fuel card, safety or recruiting pages. Careers site is separate.

## Conasauga\_terminal\_refresh.eml

[Open the file](inputs/Conasauga_terminal_refresh.eml) · email, 1 KB

```
From: Plant Systems Desk <plantsystems@conasaugafloors.com>
To: David Nelson <dnelson@moccasinbendfreight.com>
Date: Thu, 02 Apr 2026 10:42:00 -0400
Subject: Dock terminal browser update and your loaner

David,

Two things.

1. Browser update. We are taking the dock terminals from Firefox ESR 128 to
ESR 140 on Saturday 25 April. This is our notice under D.2. Dalton 1, Dalton 2
and Calhoun all go that day, 38 terminals. Chatsworth stays on 128 until the
July shutdown because the label printing add-on there has not been passed for
140.

2. Loaner. One terminal goes out to you on our truck Tuesday night, so you
should have it Wednesday morning the 15th. It has the dock image on it: ESR 128,
kiosk policy, scanner, the lot. The 140 installer is in C:\Install if you want
it. Once you run it that machine stays on 140, the profile will not open in 128
again and putting the image back is a job for us here. We need it on the truck
that leaves you at noon on Friday the 24th. It is spare for Calhoun and they
are short.

The scanner sends the number and then Enter, same as always.

Plant Systems Desk
Conasauga Floorcoverings, Dalton
Ticket PS-30772
```

## Douglas\_test\_site\_and\_partners.eml

[Open the file](inputs/Douglas_test_site_and_partners.eml) · email, 2 KB

```
From: Douglas Spencer <dspencer@moccasinbendfreight.com>
To: Kai Simpson <ksimpson@moccasinbendfreight.com>
Date: Tue, 07 Apr 2026 16:18:00 -0400
Subject: Test site, sandboxes and the capture

Kai,

Leilani asked me to send what you need on the partner side.

Capture. gateway_capture is production traffic through our gateway, 2 to 15
March. PaperTrail, QuickHaul and DockSlot are every call from loads out of
Jersey Pike. RoadPulse is eight tractors, the full feed is too big to send.
"t" is our gateway's clock, in UTC. "in" is them calling us, "out" is us calling
them, "ms" is how long the answer took. We give up on a call at 30 seconds and
log it as 504. Card numbers are masked.

Test site. test.bendlink.moccasinbendfreight.com, open to the internet behind a
password. Each partner has one switch, sandbox or stand-in, and it is for the
whole site, so everyone testing at that moment gets the same. Tyler can flip
them. Stand-ins are called from our server, so it makes no odds which device
you are on.

Sandboxes:
- RoadPulse: no sandbox. They feed test tractors T9001, T9002 and T9003 on the
  bench. The bench feed sends them parked at Jersey Pike. Anything else is a
  stand-in. The yard tractors send live.
- PaperTrail: always up. Files everything in about 5 seconds.
- QuickHaul: 25 payouts a day, resets at midnight. Only an amount ending in 13
  cents is declined. Panel and sandbox answer only to addresses on their list,
  and the one they have for us is the building B internet line. The stand-in
  covers the payout call and the settled message. There is no stand-in for the
  panel, it always loads from their sandbox into the browser.
- DockSlot: down Wednesday 15 to Friday 17 April, they are moving servers. Back
  Monday the 20th. The same five times are open every day.

Stand-in file format is in standin_file_format.txt. Send me the file and I
will load it.

Douglas
```

## MTA-2025-0187\_Exhibit\_D.pdf

[Open the file](inputs/MTA-2025-0187_Exhibit_D.pdf) · PDF, 3 KB

```
MTA-2025-0187 Exhibit D
Page 1
Master Transportation Agreement MTA-2025-0187
Conasauga Floorcoverings, Inc. (Customer), Dalton, Georgia, and Moccasin Bend Freight Lines, Inc.
(Carrier), Chattanooga, Tennessee. Effective 1 July 2025.
Exhibit D. Electronic services at Customer docks
D.1 Dock Page. Carrier shall provide a web page for the Dock Terminals listed in Schedule D-1, showing
appointments, arrivals and delivery documents for the dock at which the terminal stands.
D.2 Dock Terminals. Customer owns and maintains the Dock Terminals. They run Mozilla Firefox Extended
Support Release in kiosk mode at 1280 by 800 pixels with an attached barcode scanner. Customer may
move the terminals to a later Extended Support Release on fifteen days' notice by email.
D.3 Support. Carrier shall keep the Dock Page in full working order on every Dock Terminal in service, in the
browser release then installed on it.
D.4 Accessibility. Pages used by Customer's employees shall meet WCAG 2.1 level AA. Customer
employs dock clerks who use a screen reader and clerks who use a keyboard without a mouse.
D.5 Changes. Carrier shall give Customer written notice of any release that changes the Dock Page not later
than the tenth Business Day before the release date. The notice shall enclose a record of tests of the
changed page carried out on a Dock Terminal or on equipment configured as one.
D.6 Release without notice. If Carrier releases a change without the notice and test record required by D.5,
Customer may require Carrier to restore the earlier page until ten Business Days after they are given.
D.7 Service credit. For each day on which the Dock Page cannot be used at a dock for more than two
hours, Carrier shall credit Customer $2,500 for that dock.
D.8 Business Day means Monday to Friday, other than a federal holiday. The tenth Business Day before a
date is found by counting back from, and not counting, that date.
Schedule D-1. Dock Terminals
Site
Docks
Terminals
DockSlot code
Dalton, Plant 1
2
14
CFC-DAL1
Dalton, Plant 2
2
16
CFC-DAL2
Calhoun
1
8
CFC-CAL
Chatsworth
1
8
CFC-CHW
Total
6
46
```

## WEB-STD-014\_browser\_device\_testing.pdf

[Open the file](inputs/WEB-STD-014_browser_device_testing.pdf) · PDF, 3 KB

```
WEB-STD-014 rev 2, Moccasin Bend Freight Lines
Page 1
WEB-STD-014: Browser and device testing
Digital Products standard. Issued 11 September 2023, reviewed September 2024. Applies to every Moccasin
Bend website release.
1. Which browsers and devices
Work from the traffic export for the last full quarter, all sections together. Each line is a browser on an
operating system version. Its share is its sessions over all sessions.
Level
Share of sessions
What is run
1
5% or more
Every case that applies
2
2% to under 5%
Priority A cases
3
Present but under 2%
Not tested
The test lead may depart from the table. The plan gives the reason.
2. What a test case records
Number, requirement, priority (A or B), starting conditions, test data, numbered steps, expected result,
browsers and devices it runs on, partner connection used (none, sandbox or stand-in), estimated minutes.
The expected result is something a tester can see or read off and say yes or no to.
Priority A is anything that stops a load, a payment or a check-in, or that a contract requires. The rest is B.
3. Partners
Use stand-ins for anything a partner's sandbox will not do on request. A stand-in behaves the way the
partner behaves in production.
4. Schedule
The schedule shows, for each day, who tests what on which device. One person works one device at a time.
A device is with one person at a time. A failed case is run again on the same browser and device after the fix.
5. Go-live
No open severity 1 or 2 failures on a Level 1 browser. Open items on other browsers are listed for the
sponsor.
6. Records
Plans are kept for three years in the release folder. Results are entered the same day.
```

## browser\_traffic\_2026Q1.csv

[Open the file](inputs/browser_traffic_2026Q1.csv) · CSV table, 25 KB

| month | section | browser | browser\_version | os | os\_version | device | viewport | touch\_points | sessions | users |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | driver | Android WebView | 126 | Android | 13 | SM-T577U | 1280x800 | 5 | 1310 | 302 |
| 2026-01 | driver | Android WebView | 126 | Android | 13 | SM-T577U | 800x1280 | 5 | 213 | 49 |
| 2026-01 | driver | Android WebView | 143 | Android | 14 | SM-X308U | 1280x800 | 5 | 754 | 174 |
| 2026-01 | driver | Android WebView | 143 | Android | 14 | SM-X308U | 800x1280 | 5 | 192 | 44 |
| 2026-01 | driver | Android WebView | 144 | Android | 14 | SM-X308U | 1280x800 | 5 | 919 | 212 |
| 2026-01 | driver | Android WebView | 144 | Android | 14 | SM-X308U | 800x1280 | 5 | 251 | 58 |
| 2026-01 | driver | Android WebView | 95 | Android | 9 | CT8 | 1024x600 | 5 | 1055 | 243 |
| 2026-01 | driver | Chrome Mobile | 109 | Android | 8.1.0 | SM-J337A | 360x740 | 5 | 55 | 6 |
| 2026-01 | driver | Chrome Mobile | 143 | Android | 10 | K | 320x712 | 5 | 410 | 29 |
| 2026-01 | driver | Chrome Mobile | 143 | Android | 10 | K | 360x800 | 5 | 1755 | 125 |
| 2026-01 | driver | Chrome Mobile | 143 | Android | 10 | K | 384x832 | 5 | 1317 | 94 |
| 2026-01 | driver | Chrome Mobile | 143 | Android | 10 | K | 393x852 | 5 | 835 | 60 |
| 2026-01 | driver | Chrome Mobile | 143 | Android | 10 | K | 412x915 | 5 | 2206 | 158 |
| 2026-01 | driver | Chrome Mobile | 144 | Android | 10 | K | 320x712 | 5 | 590 | 42 |
| 2026-01 | driver | Chrome Mobile | 144 | Android | 10 | K | 360x800 | 5 | 2170 | 155 |
| 2026-01 | driver | Chrome Mobile | 144 | Android | 10 | K | 384x832 | 5 | 1651 | 118 |
| 2026-01 | driver | Chrome Mobile | 144 | Android | 10 | K | 393x852 | 5 | 886 | 63 |
| 2026-01 | driver | Chrome Mobile | 144 | Android | 10 | K | 412x915 | 5 | 2779 | 198 |
| 2026-01 | driver | Chrome Mobile iOS | 143 | iOS | 26.3 | iPhone | 375x667 | 5 | 120 | 10 |
| 2026-01 | driver | Chrome Mobile iOS | 143 | iOS | 26.3 | iPhone | 390x844 | 5 | 235 | 20 |
| 2026-01 | driver | Chrome Mobile iOS | 143 | iOS | 26.3 | iPhone | 393x852 | 5 | 353 | 30 |
| 2026-01 | driver | Chrome Mobile iOS | 143 | iOS | 26.3 | iPhone | 402x874 | 5 | 193 | 17 |
| 2026-01 | driver | Chrome Mobile iOS | 143 | iOS | 26.3 | iPhone | 430x932 | 5 | 136 | 12 |
| 2026-01 | driver | Chrome Mobile iOS | 144 | iOS | 26.3 | iPhone | 375x667 | 5 | 162 | 14 |
| 2026-01 | driver | Chrome Mobile iOS | 144 | iOS | 26.3 | iPhone | 390x844 | 5 | 333 | 29 |
| 2026-01 | driver | Chrome Mobile iOS | 144 | iOS | 26.3 | iPhone | 393x852 | 5 | 424 | 36 |
| 2026-01 | driver | Chrome Mobile iOS | 144 | iOS | 26.3 | iPhone | 402x874 | 5 | 200 | 17 |
| 2026-01 | driver | Chrome Mobile iOS | 144 | iOS | 26.3 | iPhone | 430x932 | 5 | 158 | 14 |
| 2026-01 | driver | Facebook App | 540 | iOS | 26.3 | iPhone | 393x852 | 5 | 146 | 146 |
| 2026-01 | driver | Firefox Mobile | 146 | Android | 15 |   | 412x915 | 5 | 76 | 11 |
| 2026-01 | driver | Firefox Mobile | 147 | Android | 15 |   | 412x915 | 5 | 129 | 19 |
| 2026-01 | driver | Mobile Safari | 18.6 | iOS | 18.6 | iPhone | 375x667 | 5 | 224 | 17 |
| 2026-01 | driver | Mobile Safari | 18.6 | iOS | 18.6 | iPhone | 390x844 | 5 | 454 | 34 |
| 2026-01 | driver | Mobile Safari | 18.6 | iOS | 18.6 | iPhone | 393x852 | 5 | 535 | 40 |
| 2026-01 | driver | Mobile Safari | 18.6 | iOS | 18.6 | iPhone | 402x874 | 5 | 301 | 23 |
| 2026-01 | driver | Mobile Safari | 18.6 | iOS | 18.6 | iPhone | 430x932 | 5 | 223 | 17 |
| 2026-01 | driver | Mobile Safari | 26.2 | iOS | 18.6 | iPhone | 375x667 | 5 | 2034 | 139 |
| 2026-01 | driver | Mobile Safari | 26.2 | iOS | 18.6 | iPhone | 390x844 | 5 | 3729 | 254 |
| 2026-01 | driver | Mobile Safari | 26.2 | iOS | 18.6 | iPhone | 393x852 | 5 | 5600 | 382 |
| 2026-01 | driver | Mobile Safari | 26.2 | iOS | 18.6 | iPhone | 402x874 | 5 | 2737 | 187 |
| 2026-01 | driver | Mobile Safari | 26.2 | iOS | 18.6 | iPhone | 430x932 | 5 | 2148 | 146 |
| 2026-01 | driver | Safari | 26.2 | Mac OS X | 10.15.7 | Macintosh | 1024x1366 | 5 | 378 | 28 |
| 2026-01 | driver | Safari | 26.2 | Mac OS X | 10.15.7 | Macintosh | 1180x820 | 5 | 1019 | 75 |
| 2026-01 | driver | Safari | 26.2 | Mac OS X | 10.15.7 | Macintosh | 820x1180 | 5 | 1437 | 105 |
| 2026-01 | driver | Samsung Internet | 29.0 | Android | 10 | K | 320x712 | 5 | 333 | 24 |
| 2026-01 | driver | Samsung Internet | 29.0 | Android | 10 | K | 360x800 | 5 | 1408 | 103 |
| 2026-01 | driver | Samsung Internet | 29.0 | Android | 10 | K | 384x832 | 5 | 1003 | 73 |
| 2026-01 | driver | Samsung Internet | 29.0 | Android | 10 | K | 393x852 | 5 | 554 | 41 |
| 2026-01 | driver | Samsung Internet | 29.0 | Android | 10 | K | 412x915 | 5 | 1726 | 126 |
| 2026-01 | shipper | Chrome | 109 | Windows | 7 |   | 1366x768 | 0 | 32 | 16 |
| 2026-01 | shipper | Chrome | 138 | Linux | x86\_64 |   | 1280x720 | 0 | 44640 | 1 |
| 2026-01 | shipper | Chrome | 143 | Windows | 10 |   | 1366x768 | 0 | 654 | 178 |
| 2026-01 | shipper | Chrome | 143 | Mac OS X | 10.15.7 | Macintosh | 1440x900 | 0 | 259 | 86 |
| 2026-01 | shipper | Chrome | 143 | Windows | 10 |   | 1536x864 | 0 | 1353 | 369 |
| 2026-01 | shipper | Chrome | 143 | Mac OS X | 10.15.7 | Macintosh | 1728x1117 | 0 | 239 | 80 |
| 2026-01 | shipper | Chrome | 143 | Windows | 10 |   | 1920x1080 | 0 | 2083 | 568 |
| 2026-01 | shipper | Chrome | 143 | Windows | 10 |   | 2560x1440 | 0 | 532 | 145 |
| 2026-01 | shipper | Chrome | 144 | Windows | 10 |   | 1366x768 | 0 | 825 | 225 |
| 2026-01 | shipper | Chrome | 144 | Mac OS X | 10.15.7 | Macintosh | 1440x900 | 0 | 279 | 93 |

… (343 more rows in the original file)

## driver\_device\_register\_2026-03.xlsx

[Open the file](inputs/driver_device_register_2026-03.xlsx) · Excel workbook, 81 KB

**Sheet: In-cab tablets**

| Fleet tablets in service, 31 Mar 2026. BendLink opens inside the cab shell launcher on all models. CT8 units get no Play services or WebView updates. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tractor | Asset tag | Model | Android | System WebView | Launcher | Home terminal | Last MDM check-in |
| 4102 | TB-20311 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Bessemer AL | 2026-03-20 |
| 4103 | TB-20314 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4104 | TB-20317 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-30 |
| 4105 | TB-20320 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Smyrna TN | 2026-03-31 |
| 4106 | TB-20323 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4107 | TB-20326 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4111 | TB-20329 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Smyrna TN | 2026-03-25 |
| 4112 | TB-20332 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Knoxville TN | 2026-03-31 |
| 4114 | TB-20335 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Smyrna TN | 2026-03-25 |
| 4117 | TB-20338 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Smyrna TN | 2026-03-31 |
| 4119 | TB-20341 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Jersey Pike (CHA) | 2026-03-25 |
| 4120 | TB-20344 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Bessemer AL | 2026-03-29 |
| 4121 | TB-20347 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4122 | TB-20350 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Knoxville TN | 2026-03-31 |
| 4123 | TB-20353 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4124 | TB-20356 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4127 | TB-20359 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Dalton GA | 2026-03-25 |
| 4129 | TB-20362 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Dalton GA | 2026-03-31 |
| 4130 | TB-20365 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Bessemer AL | 2026-03-30 |
| 4131 | TB-20368 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-25 |
| 4132 | TB-20371 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 145.0.7632 | Cab shell 3.8 | Smyrna TN | 2026-03-29 |
| 4133 | TB-20374 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4134 | TB-20377 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4136 | TB-20380 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Smyrna TN | 2026-03-28 |
| 4137 | TB-20383 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Smyrna TN | 2026-03-31 |
| 4138 | TB-20386 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4139 | TB-20389 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-25 |
| 4140 | TB-20392 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4141 | TB-20395 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4142 | TB-20398 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4144 | TB-20401 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4148 | TB-20404 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4149 | TB-20407 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Dalton GA | 2026-03-30 |
| 4152 | TB-20410 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Smyrna TN | 2026-03-31 |
| 4154 | TB-20413 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Bessemer AL | 2026-03-29 |
| 4156 | TB-20416 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Knoxville TN | 2026-03-30 |
| 4157 | TB-20419 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4158 | TB-20422 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Jersey Pike (CHA) | 2026-03-29 |
| 4160 | TB-20425 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4161 | TB-20428 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-30 |
| 4162 | TB-20431 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-30 |
| 4164 | TB-20434 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Dalton GA | 2026-03-31 |
| 4167 | TB-20437 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4168 | TB-20440 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Smyrna TN | 2026-03-30 |
| 4172 | TB-20443 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4174 | TB-20446 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-31 |
| 4175 | TB-20449 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 145.0.7632 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-31 |
| 4178 | TB-20452 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 145.0.7632 | Cab shell 3.8 | Bessemer AL | 2026-03-25 |
| 4180 | TB-20455 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-30 |
| 4185 | TB-20458 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Dalton GA | 2026-03-30 |
| 4186 | TB-20461 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Smyrna TN | 2026-03-31 |
| 4187 | TB-20464 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Dalton GA | 2026-03-28 |
| 4188 | TB-20467 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Jersey Pike (CHA) | 2026-03-30 |
| 4190 | TB-20470 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-25 |
| 4191 | TB-20473 | Samsung Galaxy Tab Active3 (SM-T577U) | 13 | 126.0.6478 | Cab shell 3.8 | Jersey Pike (CHA) | 2026-03-20 |
| 4192 | TB-20476 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 146.0.7680 | Cab shell 3.8 | Knoxville TN | 2026-03-28 |
| 4193 | TB-20479 | TrailMate CT8 | 9 | 95.0.4638 | Cab shell 3.1 | Smyrna TN | 2026-03-29 |
| 4194 | TB-20482 | Samsung Galaxy Tab Active5 (SM-X308U) | 14 | 145.0.7632 | Cab shell 3.8 | Dalton GA | 2026-03-25 |

… (1,061 more rows in the original file)

**Sheet: iPads**

| Company iPads issued to dedicated-fleet drivers and trainers. Drivers use Safari; no managed browser. |   |   |   |   |   |
|---|---|---|---|---|---|
| Asset tag | Model | iPadOS | Issued to | Fleet | Home terminal |
| IP-3001 | iPad (10th generation) | 26.3 | D23688 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3002 | iPad (10th generation) | 26.2 | D21147 | Driver trainer | Smyrna TN |
| IP-3003 | iPad (10th generation) | 26.3 | D20784 | Dedicated - grocery | Knoxville TN |
| IP-3004 | iPad (10th generation) | 26.3 | D21251 | Dedicated - flooring | Smyrna TN |
| IP-3005 | iPad (10th generation) | 26.3 | D22751 | Dedicated - grocery | Bessemer AL |
| IP-3006 | iPad (10th generation) | 26.3 | D21094 | Dedicated - grocery | Jersey Pike (CHA) |
| IP-3007 | iPad (10th generation) | 26.3 | D24083 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3008 | iPad (10th generation) | 26.3 | D24169 | Dedicated - flooring | Smyrna TN |
| IP-3009 | iPad (10th generation) | 26.3 | D24299 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3010 | iPad (10th generation) | 26.3 | D20163 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3011 | iPad (10th generation) | 26.3 | D23850 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3012 | iPad (10th generation) | 26.3 | D20376 | Driver trainer | Jersey Pike (CHA) |
| IP-3013 | iPad (10th generation) | 26.2 | D21853 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3014 | iPad (10th generation) | 26.2 | D20252 | Dedicated - grocery | Smyrna TN |
| IP-3015 | iPad (10th generation) | 26.3 | D24870 | Dedicated - flooring | Knoxville TN |
| IP-3016 | iPad (10th generation) | 26.3 | D22690 | Dedicated - grocery | Jersey Pike (CHA) |
| IP-3017 | iPad (10th generation) | 26.2 | D24124 | Dedicated - flooring | Smyrna TN |
| IP-3018 | iPad (10th generation) | 26.3 | D21377 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3019 | iPad (10th generation) | 26.2 | D21425 | Dedicated - grocery | Dalton GA |
| IP-3020 | iPad (10th generation) | 26.2 | D20765 | Dedicated - grocery | Jersey Pike (CHA) |
| IP-3021 | iPad (10th generation) | 26.3 | D23992 | Dedicated - flooring | Smyrna TN |
| IP-3022 | iPad (10th generation) | 26.3 | D22746 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3023 | iPad (10th generation) | 26.3 | D21747 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3024 | iPad (10th generation) | 26.3 | D23566 | Driver trainer | Jersey Pike (CHA) |
| IP-3025 | iPad (10th generation) | 26.3 | D22178 | Driver trainer | Smyrna TN |
| IP-3026 | iPad (10th generation) | 26.3 | D21506 | Driver trainer | Smyrna TN |
| IP-3027 | iPad (10th generation) | 26.3 | D24013 | Dedicated - flooring | Smyrna TN |
| IP-3028 | iPad (10th generation) | 26.3 | D22608 | Dedicated - flooring | Smyrna TN |
| IP-3029 | iPad (10th generation) | 26.2 | D23139 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3030 | iPad (10th generation) | 26.3 | D21804 | Dedicated - flooring | Knoxville TN |
| IP-3031 | iPad (10th generation) | 26.3 | D24196 | Dedicated - grocery | Smyrna TN |
| IP-3032 | iPad (10th generation) | 26.3 | D23443 | Driver trainer | Jersey Pike (CHA) |
| IP-3033 | iPad (10th generation) | 26.3 | D22680 | Dedicated - flooring | Dalton GA |
| IP-3034 | iPad (10th generation) | 26.3 | D23001 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3035 | iPad (10th generation) | 26.3 | D24589 | Dedicated - flooring | Smyrna TN |
| IP-3036 | iPad (10th generation) | 26.3 | D21494 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3037 | iPad (10th generation) | 26.3 | D20318 | Dedicated - flooring | Smyrna TN |
| IP-3038 | iPad (10th generation) | 26.3 | D22593 | Dedicated - grocery | Jersey Pike (CHA) |
| IP-3039 | iPad (10th generation) | 26.3 | D22153 | Driver trainer | Jersey Pike (CHA) |
| IP-3040 | iPad (10th generation) | 26.3 | D21002 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3041 | iPad (10th generation) | 26.2 | D22963 | Dedicated - flooring | Bessemer AL |
| IP-3042 | iPad (10th generation) | 26.3 | D20605 | Dedicated - flooring | Bessemer AL |
| IP-3043 | iPad (10th generation) | 26.3 | D21729 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3044 | iPad (10th generation) | 26.2 | D21830 | Dedicated - flooring | Knoxville TN |
| IP-3045 | iPad (10th generation) | 26.3 | D23661 | Dedicated - flooring | Dalton GA |
| IP-3046 | iPad (10th generation) | 26.2 | D24506 | Dedicated - flooring | Bessemer AL |
| IP-3047 | iPad (10th generation) | 26.3 | D24721 | Dedicated - flooring | Knoxville TN |
| IP-3048 | iPad (10th generation) | 26.3 | D21672 | Dedicated - flooring | Knoxville TN |
| IP-3049 | iPad (10th generation) | 26.3 | D23971 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3050 | iPad (10th generation) | 26.3 | D20930 | Driver trainer | Jersey Pike (CHA) |
| IP-3051 | iPad (10th generation) | 26.3 | D24835 | Driver trainer | Bessemer AL |
| IP-3052 | iPad (10th generation) | 26.3 | D24795 | Dedicated - grocery | Smyrna TN |
| IP-3053 | iPad (10th generation) | 26.3 | D21144 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3054 | iPad (10th generation) | 26.3 | D23266 | Dedicated - flooring | Smyrna TN |
| IP-3055 | iPad (10th generation) | 26.2 | D24292 | Dedicated - flooring | Jersey Pike (CHA) |
| IP-3056 | iPad (10th generation) | 26.3 | D23112 | Dedicated - grocery | Smyrna TN |
| IP-3057 | iPad (10th generation) | 26.2 | D22459 | Dedicated - flooring | Smyrna TN |
| IP-3058 | iPad (10th generation) | 26.3 | D22942 | Dedicated - flooring | Smyrna TN |

… (156 more rows in the original file)

**Sheet: Phone stipend**

| Drivers on the \$35 phone stipend confirm make, model and system version each January-March from the phone's own settings screen. |   |   |   |   |   |
|---|---|---|---|---|---|
| Driver | Phone (as entered) | OS (as entered) | Carrier | Confirmed | Note |
| D22615 | TCL 50 XL | android 15 | T-Mobile | 2026-01-13 |   |
| D23949 | iPhone 16e | iOS 26 | Verizon | 2026-02-06 |   |
| D20722 | Galaxy S24 | Android 16 | Straight Talk | 2026-03-24 |   |
| D21514 | Galaxy Note10+ | 12 | Cricket | 2026-02-26 |   |
| D24761 | Galaxy S24 | android 16 | Verizon | 2026-02-03 |   |
| D21010 | iPhone 14 | iOS 26 | Cricket | 2026-02-24 |   |
| D22668 | IPHONE 13 PRO MAX | 26.2 | Cricket | 2026-02-09 |   |
| D20934 | Galaxy A16 | android 15 | Straight Talk | 2026-03-25 |   |
| D21491 | iPhone 16e | 26.2 | AT&amp;T | 2026-02-02 |   |
| D21620 | SM-A156U | 13 | Verizon | 2026-02-10 |   |
| D21334 | iPhone 17 | iOS 26 | T-Mobile | 2026-01-02 |   |
| D20290 | iPhone 14 | 26.3 | Verizon | 2026-03-08 |   |
| D22129 | Pixel 8 | android 14 | T-Mobile | 2026-02-15 |   |
| D21173 | IPHONE 13 PRO MAX | iOS 26 | Cricket | 2026-03-16 |   |
| D22947 | iPhone 17 | iOS 26.3 | Straight Talk | 2026-01-01 |   |
| D20149 | iphone 13 | iOS 26 | T-Mobile | 2026-02-13 |   |
| D21545 | IPHONE 13 PRO MAX | iOS 26.3 | Verizon | 2026-01-28 | called in |
| D23645 | galaxy a25 | Android 14 | Cricket | 2026-01-01 |   |
| D20858 | Samsung Galaxy S22 | Android 14 | AT&amp;T | 2026-01-02 |   |
| D21347 | iPhone 12 mini | iOS 18.7 | Cricket | 2026-02-04 |   |
| D23053 | iPhone 13 | iOS 26 | Verizon | 2026-02-08 | new phone, updated |
| D22972 | iPhone SE 2nd gen | 18.6 | Verizon | 2026-01-09 |   |
| D23803 | iphone 11 | 18.6 | T-Mobile | 2026-02-14 | re-sent photo of settings |
| D21511 | iPhone 14 Plus | 26.2 | Cricket | 2026-02-01 |   |
| D20283 | iPhone 15 | iOS 26.3 | T-Mobile | 2026-01-16 |   |
| D22215 | iPhone 15 | iOS 26.3 | AT&amp;T | 2026-01-19 |   |
| D20120 | iPhone 15 Pro | 26.3 | Verizon | 2026-01-22 |   |
| D24553 | Moto G Power | android 15 | Verizon | 2026-01-24 | new phone, updated |
| D21312 | iPhone 13 | 26.3 | Straight Talk | 2026-01-11 |   |
| D20350 | iPhone 16e | 26.2 | Straight Talk | 2026-01-22 |   |
| D20810 | Motorola Edge | android 13 | AT&amp;T | 2026-01-25 |   |
| D23592 | Galaxy S24 | Android 14 | T-Mobile | 2026-03-17 |   |
| D20623 | iPhone 12 | 26.3 | AT&amp;T | 2026-03-25 |   |
| D24855 | Galaxy A16 | Android 15 | Straight Talk | 2026-03-15 |   |
| D20434 | iPhone 17 | iOS 26.3 | Cricket | 2026-02-03 |   |
| D24056 | iPhone SE 2nd gen | iOS 18.7 | Verizon | 2026-01-28 |   |
| D23746 | Samsung A15 | 15 | Verizon | 2026-02-15 |   |
| D22175 | iPhone 13 | iOS 26.3 | Verizon | 2026-01-11 |   |
| D21950 | iPhone 15 Pro | 26.3 | AT&amp;T | 2026-02-16 |   |
| D22931 | Galaxy S23 | Android 13 | Straight Talk | 2026-01-22 |   |
| D22898 | iPhone 17 | iOS 26 | Straight Talk | 2026-01-10 |   |
| D21039 | TCL 50 XL | Android 15 | T-Mobile | 2026-01-09 |   |
| D23120 | iPhone 13 | 26.2 | AT&amp;T | 2026-02-07 |   |
| D24807 | iphone 11 | 18.6 | Verizon | 2026-01-21 |   |
| D24722 | iphone 11 | iOS 18.7 | Verizon | 2026-02-18 |   |
| D21428 | Google Pixel 9 | Android 16 | AT&amp;T | 2026-01-21 |   |
| D20756 | SM-A156U | Android 13 | T-Mobile | 2026-02-15 |   |
| D24631 | Galaxy A16 | Android 14 | Verizon | 2026-01-01 |   |
| D22520 | Galaxy S10 | Android 12 | Verizon | 2026-03-27 |   |
| D24786 | iPhone 14 | 26.2 | AT&amp;T | 2026-02-16 |   |
| D20432 | Galaxy A15 5G | 14 | T-Mobile | 2026-02-28 |   |
| D23689 | Galaxy A15 | Android 14 | Verizon | 2026-02-19 | re-sent photo of settings |
| D20949 | iPhone 16e | 26.2 | T-Mobile | 2026-02-21 |   |
| D23768 | iphone 13 | 26.3 | Verizon | 2026-01-06 |   |
| D20905 | iphone 11 | 18.6 | Cricket | 2026-02-13 |   |
| D22576 | Galaxy A15 | android 15 | Straight Talk | 2026-02-23 |   |
| D21546 | Galaxy A14 | Android 14 | Cricket | 2026-02-22 |   |
| D22195 | Samsung Galaxy S22 | Android 15 | Cricket | 2026-01-22 |   |

… (816 more rows in the original file)

## gateway\_capture\_2026-03-02\_to\_15.jsonl

[Open the file](inputs/gateway_capture_2026-03-02_to_15.jsonl) · JSON data, 1.5 MB

```
{"t":"2026-03-02T09:04:48.465Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":46,"req":{"unit":"4417","reported_at":"2026-03-02T04:04:47","lat":35.0456,"lon":-85.21,"speed":0.0,"heading":194,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:14:50.468Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":49,"req":{"unit":"4417","reported_at":"2026-03-02T04:14:47","lat":35.03821,"lon":-85.26138,"speed":19.5,"heading":50,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:24:53.120Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":24,"req":{"unit":"4417","reported_at":"2026-03-02T04:24:47","lat":35.02712,"lon":-85.33844,"speed":74.5,"heading":272,"ignition":true,"drive_min_remaining":650},"res":null}
{"t":"2026-03-02T09:26:09.024Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":11,"req":{"unit":"5102","reported_at":"2026-03-02T04:26:04","lat":35.0456,"lon":-85.21,"speed":0.0,"heading":54,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:34:49.976Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":57,"req":{"unit":"4417","reported_at":"2026-03-02T04:34:47","lat":35.00877,"lon":-85.46603,"speed":104.8,"heading":345,"ignition":true,"drive_min_remaining":640},"res":null}
{"t":"2026-03-02T09:36:08.588Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":49,"req":{"unit":"5102","reported_at":"2026-03-02T04:36:04","lat":35.03821,"lon":-85.26138,"speed":36.5,"heading":166,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:38:21.954Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":22,"req":{"unit":"4432","reported_at":"2026-03-02T04:38:17","lat":35.0456,"lon":-85.21,"speed":0.0,"heading":335,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:46:06.592Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":21,"req":{"unit":"5102","reported_at":"2026-03-02T04:46:04","lat":35.02712,"lon":-85.33844,"speed":104.5,"heading":96,"ignition":true,"drive_min_remaining":650},"res":null}
{"t":"2026-03-02T09:48:18.335Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":34,"req":{"unit":"4432","reported_at":"2026-03-02T04:48:17","lat":35.01084,"lon":-85.17973,"speed":17.5,"heading":343,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T09:56:07.041Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":32,"req":{"unit":"5102","reported_at":"2026-03-02T04:56:04","lat":35.00137,"lon":-85.5174,"speed":104.8,"heading":258,"ignition":true,"drive_min_remaining":640},"res":null}
{"t":"2026-03-02T09:58:22.326Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":13,"req":{"unit":"4432","reported_at":"2026-03-02T04:58:17","lat":34.95869,"lon":-85.13432,"speed":103.9,"heading":1,"ignition":true,"drive_min_remaining":650},"res":null}
{"t":"2026-03-02T10:08:21.310Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":25,"req":{"unit":"4432","reported_at":"2026-03-02T05:08:17","lat":34.8383,"lon":-85.02947,"speed":101.1,"heading":47,"ignition":true,"drive_min_remaining":640},"res":null}
{"t":"2026-03-02T10:18:19.006Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":38,"req":{"unit":"4432","reported_at":"2026-03-02T05:18:17","lat":34.71203,"lon":-84.95105,"speed":102.7,"heading":153,"ignition":true,"drive_min_remaining":630},"res":null}
{"t":"2026-03-02T10:24:50.944Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":13,"req":{"unit":"4417","reported_at":"2026-03-02T05:24:47","lat":35.47382,"lon":-86.08357,"speed":103.7,"heading":65,"ignition":true,"drive_min_remaining":590},"res":null}
{"t":"2026-03-02T10:24:51.294Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":9,"req":{"unit":"4417","reported_at":"2026-03-02T04:44:47","lat":35.07136,"lon":-85.61421,"speed":102.1,"heading":28,"ignition":true,"drive_min_remaining":630},"res":null}
{"t":"2026-03-02T10:24:51.644Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":51,"req":{"unit":"4417","reported_at":"2026-03-02T04:54:47","lat":35.1694,"lon":-85.74547,"speed":101.6,"heading":7,"ignition":true,"drive_min_remaining":620},"res":null}
{"t":"2026-03-02T10:24:51.994Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":39,"req":{"unit":"4417","reported_at":"2026-03-02T05:04:47","lat":35.27046,"lon":-85.87172,"speed":86.3,"heading":81,"ignition":true,"drive_min_remaining":610},"res":null}
{"t":"2026-03-02T10:24:52.344Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":15,"req":{"unit":"4417","reported_at":"2026-03-02T05:14:47","lat":35.36411,"lon":-85.96928,"speed":101.1,"heading":253,"ignition":true,"drive_min_remaining":600},"res":null}
{"t":"2026-03-02T10:28:21.257Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":54,"req":{"unit":"4432","reported_at":"2026-03-02T05:28:17","lat":34.57083,"lon":-84.90489,"speed":104.4,"heading":115,"ignition":true,"drive_min_remaining":620},"res":null}
{"t":"2026-03-02T10:34:48.500Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":30,"req":{"unit":"4417","reported_at":"2026-03-02T05:34:47","lat":35.59616,"lon":-86.18521,"speed":102.3,"heading":92,"ignition":true,"drive_min_remaining":580},"res":null}
{"t":"2026-03-02T10:38:19.150Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":18,"req":{"unit":"4432","reported_at":"2026-03-02T05:38:17","lat":34.42729,"lon":-84.85796,"speed":101.3,"heading":288,"ignition":true,"drive_min_remaining":610},"res":null}
{"t":"2026-03-02T10:44:49.149Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":35,"req":{"unit":"4417","reported_at":"2026-03-02T05:44:47","lat":35.7174,"lon":-86.28459,"speed":101.3,"heading":288,"ignition":true,"drive_min_remaining":570},"res":null}
{"t":"2026-03-02T10:46:06.272Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":57,"req":{"unit":"5102","reported_at":"2026-03-02T05:46:04","lat":35.50632,"lon":-86.11157,"speed":101.7,"heading":150,"ignition":true,"drive_min_remaining":590},"res":null}
{"t":"2026-03-02T10:46:06.622Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":47,"req":{"unit":"5102","reported_at":"2026-03-02T05:36:04","lat":35.39048,"lon":-85.99675,"speed":104.7,"heading":88,"ignition":true,"drive_min_remaining":600},"res":null}
{"t":"2026-03-02T10:46:06.972Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":47,"req":{"unit":"5102","reported_at":"2026-03-02T05:26:04","lat":35.27773,"lon":-85.8793,"speed":103.9,"heading":85,"ignition":true,"drive_min_remaining":610},"res":null}
{"t":"2026-03-02T10:46:07.322Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":27,"req":{"unit":"5102","reported_at":"2026-03-02T05:16:04","lat":35.17688,"lon":-85.75549,"speed":100.5,"heading":162,"ignition":true,"drive_min_remaining":620},"res":null}
{"t":"2026-03-02T10:46:07.672Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":39,"req":{"unit":"5102","reported_at":"2026-03-02T05:06:04","lat":35.10017,"lon":-85.65278,"speed":79.9,"heading":236,"ignition":true,"drive_min_remaining":630},"res":null}
{"t":"2026-03-02T10:48:19.705Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":27,"req":{"unit":"4432","reported_at":"2026-03-02T05:48:17","lat":34.28801,"lon":-84.81243,"speed":103.1,"heading":30,"ignition":true,"drive_min_remaining":600},"res":null}
{"t":"2026-03-02T10:54:53.407Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":36,"req":{"unit":"4417","reported_at":"2026-03-02T05:54:47","lat":35.83746,"lon":-86.383,"speed":104.8,"heading":194,"ignition":true,"drive_min_remaining":560},"res":null}
{"t":"2026-03-02T10:56:09.779Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":59,"req":{"unit":"5102","reported_at":"2026-03-02T05:56:04","lat":35.62685,"lon":-86.21037,"speed":59.8,"heading":316,"ignition":true,"drive_min_remaining":580},"res":null}
{"t":"2026-03-02T10:58:18.343Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":14,"req":{"unit":"4432","reported_at":"2026-03-02T05:58:17","lat":34.15451,"lon":-84.74058,"speed":65.2,"heading":94,"ignition":true,"drive_min_remaining":590},"res":null}
{"t":"2026-03-02T10:59:34.442Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":15,"req":{"unit":"5140","reported_at":"2026-03-02T05:59:31","lat":35.0456,"lon":-85.21,"speed":0.0,"heading":137,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T11:04:51.146Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":59,"req":{"unit":"4417","reported_at":"2026-03-02T06:04:47","lat":35.94552,"lon":-86.50986,"speed":102.1,"heading":200,"ignition":true,"drive_min_remaining":550},"res":null}
{"t":"2026-03-02T11:05:56.000Z","dir":"out","partner":"dockslot","call":"GET /slots","http":200,"ms":415,"req":{"dock":"CFC-DAL2","date":"2026-03-07"},"res":{"dock":"CFC-DAL2","date":"2026-03-07","slots":["10:30"]}}
{"t":"2026-03-02T11:06:05.767Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":15,"req":{"unit":"5102","reported_at":"2026-03-02T06:06:04","lat":35.69773,"lon":-86.26846,"speed":102.5,"heading":201,"ignition":true,"drive_min_remaining":570},"res":null}
{"t":"2026-03-02T11:08:21.512Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":24,"req":{"unit":"4432","reported_at":"2026-03-02T06:08:17","lat":34.07199,"lon":-84.68924,"speed":104.1,"heading":301,"ignition":true,"drive_min_remaining":580},"res":null}
{"t":"2026-03-02T11:09:37.396Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":24,"req":{"unit":"5140","reported_at":"2026-03-02T06:09:31","lat":35.01091,"lon":-85.24036,"speed":7.6,"heading":34,"ignition":true,"drive_min_remaining":660},"res":null}
{"t":"2026-03-02T11:14:50.181Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":44,"req":{"unit":"4417","reported_at":"2026-03-02T06:14:47","lat":36.04964,"lon":-86.63525,"speed":103.4,"heading":110,"ignition":true,"drive_min_remaining":540},"res":null}
{"t":"2026-03-02T11:16:05.848Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":47,"req":{"unit":"5102","reported_at":"2026-03-02T06:16:04","lat":35.81921,"lon":-86.36804,"speed":59.6,"heading":35,"ignition":true,"drive_min_remaining":560},"res":null}
{"t":"2026-03-02T11:18:20.364Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":35,"req":{"unit":"4432","reported_at":"2026-03-02T06:18:17","lat":33.94025,"lon":-84.60727,"speed":103.3,"heading":354,"ignition":true,"drive_min_remaining":570},"res":null}
{"t":"2026-03-02T11:19:34.105Z","dir":"in","partner":"roadpulse","call":"POST /hooks/roadpulse/position","http":204,"ms":29,"req":{"unit":"5140","reported_at":"2026-03-02T06:19:31","lat":34.95887,"lon":-85.28591,"speed":102.5,"heading":131,"ignition":true,"drive_min_remaining":650},"res":null}

… (the rest is in the original file)
```

## partner\_interface\_reference\_v3.2.pdf

[Open the file](inputs/partner_interface_reference_v3.2.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Partner interface reference v3.2, Integration Services
Page 1
BendLink partner interface reference
Version 3.2, 14 October 2024. Compiled by Integration Services from the partners' published guides. Covers
RoadPulse, PaperTrail, QuickHaul Pay and DockSlot. All bodies are JSON unless stated.
Partner
What they do for us
Direction
RoadPulse Telematics
Tractor position, speed and drive time left
They send to us
PaperTrail Imaging
Reads and files delivery paperwork
We send, they report back
QuickHaul Pay
Moves settlements to drivers' pay cards
We send, they confirm; panel
embedded in our page
DockSlot
Dock appointments at shippers
We send, they answer
1. RoadPulse
RoadPulse posts one message per tractor to /hooks/roadpulse/position, every 10 minutes while the
ignition is on and every 30 minutes when stopped. Reply with 204. Messages arrive in time order within 15
seconds of the reading.
Field
Type
Meaning
unit
text
Tractor number
reported_at
date and time
When the reading was taken, UTC
lat, lon
number
Position, decimal degrees, always present
speed
number
Miles per hour, one decimal
heading
whole number
Degrees, 0 to 359
ignition
true or false
drive_min_remaining
whole number
Minutes of drive time left today, from the electronic log
{"unit":"4417","reported_at":"2024-10-02T15:40:00Z","lat":35.04511,"lon":-85.20987,
 "speed":61.2,"heading":288,"ignition":true,"drive_min_remaining":415}
2. PaperTrail
Send a document with POST /v2/documents. PaperTrail answers 202 with a docId and status RECEIVED.
It then posts to /hooks/papertrail: READING when the document is picked up, then FILED or RETAKE.
Events come once each, in that order, and the last one comes within 60 seconds.
Field
Type
Meaning
contentType
text
image/jpeg, image/png, image/heic or application/pdf
pages
whole number
1 to 12
bytes
whole number
Total size
eventId
text
Identifies one event
seq
whole number
1 for READING, 2 for the result
page
whole number
RETAKE only. First page with a problem
reason
text
RETAKE only. See below

--- page 2 of 3 ---
Partner interface reference v3.2, Integration Services
Page 2
Reason
Meaning
E01
Too dark or too light
E02
Out of focus
E03
Page cut off
E04
No signature found on POD
E05
Page is blank
E06
Load number does not match
E07
Page upside down or sideways
{"eventId":"ev_3c19d20e77","docId":"PT-402118","event":"RETAKE","seq":2,"page":3,"reason":"E01"}
3. QuickHaul Pay
The card and the Transfer button are in a panel QuickHaul Pay serves from its own address and we embed
in the Pay page. The panel signs the driver in and remembers him with its own cookie. When he presses
Transfer the panel tells our page, and our server calls POST /v1/payouts.
Answer
Meaning
200, state APPROVED
Transfer accepted. A payout.settled message follows when the money has moved,
normally within two minutes
402, state DECLINED
Not accepted. reason says why
No answer in 30 seconds
No transfer was made. Send it again
idempotencyKey identifies one transfer. If the same key is sent again within 24 hours QuickHaul Pay does
not pay again; it returns the first answer.
Reason
Meaning
D01
Daily card limit reached
D02
Card not active
D03
Card expired
D04
Card reported lost
D05
Name does not match
request  {"driver":"D20331","settlement":"ST-701220","amountCents":84250,"card":"**** 2231",
          "idempotencyKey":"5d0f1c2a-77e1"}
answer   {"payoutId":"QP3310442","state":"APPROVED"}
message  {"event":"payout.settled","payoutId":"QP3310442","driver":"D20331",
          "settlement":"ST-701220","amountCents":84250,"settledAt":"2024-10-03T18:20:11Z"}
4. DockSlot
GET /slots with dock and date returns the open times. POST /appointments books one. All answers are
JSON, including errors.
Answer
Meaning
200
slots is a list of times, dock local time. Empty list when the day is full
201
Booked. appointmentId returned
409 SLOT_TAKEN
Someone else has it

--- page 3 of 3 ---
Partner interface reference v3.2, Integration Services
Page 3
Answer
Meaning
429 RATE_LIMIT
Over 120 calls in a minute across all our users. Retry-After header gives seconds to wait
503 UNAVAILABLE
Try later
{"dock":"CFC-DAL2","date":"2024-10-04","slots":["07:30","09:00","13:00"]}
{"error":"UNAVAILABLE"}
```

## production\_issues\_Apr2025\_to\_Mar2026.xlsx

[Open the file](inputs/production_issues_Apr2025_to_Mar2026.xlsx) · Excel workbook, 8 KB

**Sheet: Got past us**

| BendLink production issues that reached users, 1 Apr 2025 to 31 Mar 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ticket | Opened | Reported by | Area | What was reported | Browser string (captured automatically) | Outcome | Severity |
| BL-20631 | 2025-04-09 | Driver | Instant pay | Pay panel keeps asking him to sign in, goes round in a loop. iPhone. | Mobile Safari / iOS 18.3 / 393x852 | Closed, could not reproduce. Works on our test iPhone. | S2 |
| BL-20669 | 2025-04-22 | Driver | Documents | POD photos came through sideways, PaperTrail sent them back. | Samsung Internet / Android 10 K / 360x800 | Fixed 4.1.2. Photo rotation tag was ignored. | S2 |
| BL-20694 | 2025-05-06 | Shipper | Dock terminal | Scanning a load number opens the wrong page. Scanner sends Enter after the number and the form submitted twice. | Firefox 128 / Windows 10 / 1280x800 | Fixed 4.1.3. | S1 |
| BL-20728 | 2025-05-19 | Driver | Sign-in | Driver could not sign in. Typed number from his old company badge. | Chrome Mobile / Android 10 K / 412x915 | Closed, user error. | S4 |
| BL-20762 | 2025-06-03 | Driver | Documents | Was off 9 days on home time. Took two POD photos with no signal before he left; when he opened BendLink again they were gone and never sent. Uses iPhone from a bookmark. | Mobile Safari / iOS 18.5 / 390x844 | Closed, could not reproduce. Photos queue and send fine here. | S1 |
| BL-20813 | 2025-06-17 | Staff | Shipments | Dispatch map shows tractor 4460 at 104 mph. | Edge 137 / Windows 10 / 1920x1080 | Closed, display glitch. Cosmetic. | S3 |
| BL-20831 | 2025-07-02 | Driver | In-cab | Tablet screen goes white around the third day if driver never restarts it. CT8. | Android WebView 95 / Android 9 CT8 / 1024x600 | Fixed 4.2. Map layer never released memory. | S1 |
| BL-20865 | 2025-07-18 | Shipper | All | BendLink down 2 hr 10 min. | Various | Storm at the hosting site, backup power failed. Hosting contract reviewed. | S1 |
| BL-20925 | 2025-08-05 | Driver | Check-in | Stops at Smyrna and La Vergne show arrival an hour late. Detention claims rejected by the customer. | Chrome Mobile / Android 10 K / 393x852 | Closed, could not reproduce at Jersey Pike. | S1 |
| BL-20965 | 2025-08-21 | Driver | In-cab | Accept button sits under the bottom edge, have to rotate tablet. CT8. | Android WebView 95 / Android 9 CT8 / 1024x600 | Fixed 4.2.1. | S2 |
| BL-21014 | 2025-09-04 | Driver | Documents | Status says Filed, then goes back to Reading and stays there. | Mobile Safari / iOS 18.6 / 430x932 | Closed, could not reproduce. | S2 |
| BL-21038 | 2025-09-23 | Driver | Detention | Signature box too small to sign and buttons overlap when the tablet is turned sideways. | Safari / Mac OS X 10.15.7 / 1180x820 | Closed. Reported as Mac laptop, nobody signs on a laptop. | S2 |
| BL-21070 | 2025-10-07 | Driver | Offers | Two drivers both shown Accepted for load L598114. | Chrome Mobile / Android 10 K / 412x915 | Fixed 4.3. | S1 |
| BL-21105 | 2025-10-29 | All | Documents | No document updates from 1 am to 9 am. Security certificate on our callback address had lapsed. | Various | Certificate renewed, now renews itself. | S1 |
| BL-21150 | 2025-11-05 | Driver | Offers | Offer list empty. He was signed out in another tab. | Chrome Mobile iOS / iOS 26.1 / 393x852 | Fixed 4.3.1. Same fault in Safari. | S3 |
| BL-21181 | 2025-11-18 | Shipper | Print | Bill of lading prints on two pages with the signature line alone on the second. | Edge 142 / Windows 10 / 1536x864 | Fixed 4.3.1. | S3 |
| BL-21202 | 2025-12-02 | Shipper | Appointments | Screen full of code after pressing Find times. Lost everything typed. | Chrome 142 / Windows 10 / 1920x1080 | DockSlot was down for maintenance. Closed, partner issue. | S2 |
| BL-21219 | 2025-12-11 | Driver | Pay | With the Spanish labels the Transfer button text is cut off on a small iPhone. | Mobile Safari / iOS 18.6 / 375x667 | Fixed 4.3.2. | S3 |
| BL-21239 | 2025-12-16 | Shipper | Map | Map tiles blank for all users for 50 minutes. Map account card had expired. | Various | Card updated. Accounts Payable owns renewal. | S2 |
| BL-21256 | 2026-01-13 | Shipper | Appointments | Monday 8 am, every search says Something went wrong. Fine by 8:10. | Edge 143 / Windows 10 / 1920x1080 | Closed, could not reproduce. | S2 |
| BL-21269 | 2026-01-27 | Shipper | Shipments | Screen reader reads nothing when the filter changes the list. | Chrome 144 / Windows 10 / 1366x768 | Open, moved to 5.0. | S2 |
| BL-21280 | 2026-02-10 | Driver | Pay | Transfer failed, screen just says Success with no money. Bank says declined. | Chrome Mobile / Android 10 K / 360x800 | Closed, told driver to call his bank. | S1 |
| BL-21322 | 2026-02-24 | Driver | Documents | Every photo comes back Needs retake, reason blank. New iPhone, picks photos sent to him by his co-driver. | Mobile Safari / iOS 26.3 / 402x874 | Open. | S2 |
| BL-21333 | 2026-03-02 | Driver | Pay | Driver D21879 says he was paid twice, \$982.93 each. | Samsung Internet / Android 10 K / 384x832 | Closed, driver pressed Transfer twice. Second payment recovered from next settlement. | S1 |
| BL-21346 | 2026-03-10 | Driver | Pay | Driver D20873 paid twice, \$1,406.46. | Mobile Safari / iOS 26.3 / 393x852 | Closed, driver pressed Transfer twice. Recovery agreed. | S1 |
| BL-21365 | 2026-03-18 | Driver | Check-in | Keyboard covers the Send button on manual check-in, cannot scroll to it. | Mobile Safari / iOS 26.3 / 375x667 | Open, moved to 5.0. | S2 |

## standin\_file\_format.txt

[Open the file](inputs/standin_file_format.txt) · text, 3 KB

```
STAND-IN FILE FORMAT                                  Integration Services, rev 5
===============================================================================
One JSON file, standins.json. The test site server calls the stand-in server
in place of the partner when that partner's switch is set to stand-in.

{
  "format": 2,
  "standins": [
    {
      "id": "DS-001",
      "partner": "dockslot",
      "title": "Three times open",
      "match": { "call": "GET /slots", "when": { "dock": "TST-DOCK1" } },
      "nth": 1,
      "reply": {
        "http": 200,
        "after_ms": 400,
        "headers": {},
        "body": { "dock": "TST-DOCK1", "date": "2026-04-20",
                  "slots": ["07:30", "09:00", "13:00"] }
      },
      "then": []
    },
    {
      "id": "PT-001",
      "partner": "papertrail",
      "title": "One page, filed",
      "match": { "call": "POST /v2/documents", "when": { "driver": "D90001" } },
      "reply": {
        "http": 202,
        "after_ms": 600,
        "body": { "docId": "PT-900001", "status": "RECEIVED" }
      },
      "then": [
        { "after_ms": 5000, "send": "POST /hooks/papertrail",
          "body": { "eventId": "ev_t000000001", "docId": "PT-900001",
                    "event": "READING", "seq": 1 } },
        { "after_ms": 30000, "send": "POST /hooks/papertrail",
          "body": { "eventId": "ev_t000000002", "docId": "PT-900001",
                    "event": "FILED", "seq": 2, "load": "L900001" } }
      ]
    }
  ]
}

RULES
id        Yours to choose. Unique in the file.
partner   roadpulse, papertrail, quickhaulpay or dockslot
match     call is method and path as in the interface reference. when is
          optional; every field in it must equal the field in the request.
          For messages that do not answer a call of ours (RoadPulse) use
          "call": "START". It goes off when the tester presses Start on the
          stand-in page.
nth       Optional. Answers only the 1st, 2nd, 3rd ... matching call since the
          last reset. Leave it out to answer all of them.
reply     null for START. after_ms up to 60000. Our server gives up at 30000.
          body is an object, or a string for a reply that is not JSON.
headers   Optional. Text values.
then      Messages sent afterwards. after_ms counts from the matched call (or
          from Start), up to 1800000. Sent in order of after_ms.

The stand-in page lists every call BendLink made since the last reset, with the
full body, so a tester can read what was sent.

TEST DATA
Drivers D90001 to D90020, tractors T9001 to T9010, docks TST-DOCK1 (Eastern)
and TST-DOCK2 (Central), loads L900001 to L900060, settlements ST-900001 to
ST-900040. Any time in a body can be a fixed time or {{now}}, {{now-300}}
(seconds) and so on, written out as UTC with a Z; {{local}}, {{local-300}}
writes Chattanooga time with no zone.
```

## test\_lab\_people\_and\_dates.xlsx

[Open the file](inputs/test_lab_people_and_dates.xlsx) · Excel workbook, 15 KB

**Sheet: Lab devices**

| Digital Products test lab, Jersey Pike building B. One of each unless stated. Updated 6 Apr 2026. |   |   |   |   |   |
|---|---|---|---|---|---|
| ID | Device | System | Browsers | Where | Notes |
| L-01 | iPhone 16 | iOS 26.3 | Safari, Chrome | Lab shelf | Used for the February 2025 pay demo, settings left as they were for that: passcode 4471, Prevent Cross-Site Tracking off, Block Pop-ups off, text size default. |
| L-02 | iPhone SE (2nd gen), 375 x 667 | iOS 18.7 | Safari | Lab shelf | Wiped 3/20, factory settings. Battery weak, keep plugged in. |
| L-03 | iPad (10th gen) | iPadOS 26.3 | Safari | Lab shelf | Same model as fleet iPads. Factory settings. |
| L-04 | Samsung Galaxy A15 5G | Android 15 | Chrome 146, Samsung Internet 29 | Lab shelf | No SIM, wifi only. |
| L-05 | Google Pixel 7a | Android 16 | Chrome 146, Chrome Beta, Firefox | Lab shelf | Has live Verizon SIM. |
| L-06 | Moto G Power | Android 13 | Chrome | OUT | Cracked screen, at repair, no return date. |
| L-07 | Samsung Galaxy Tab Active5 | Android 14, WebView 146 | Cab shell 3.8 | Lab bench | As issued to fleet. On bench feed (test tractor T9001). |
| L-08 | Samsung Galaxy Tab Active3 | Android 13, WebView 126 | Cab shell 3.8 | Lab bench | As issued to fleet (T9002). |
| L-09 | TrailMate CT8, 1024 x 600 | Android 9, WebView 95 | Cab shell 3.1 | Lab bench | As issued to fleet (T9003). Only spare we have. |
| L-10 | Dell OptiPlex, 24 in. monitor | Windows 11 | Edge, Chrome, Chrome Beta, Firefox | QA desk 1 | Company image. NVDA installed. Admin rights, so other browser builds can be added. |
| L-11 | MacBook Air M2 | macOS 26 | Safari, Chrome | QA desk 2 |   |
| L-12 | Conasauga dock terminal (loaner) | Windows 10 IoT Enterprise LTSC, Firefox ESR 128 | Firefox ESR, kiosk mode | Arrives Wed 15 Apr | Goes back on the Fri 24 Apr noon truck. See plant systems email. |
| L-13 | HP LaserJet, Letter |   |   | QA desk 1 | For bill of lading print checks. |

**Sheet: Remote devices**

| Item | Detail |
|---|---|
| Plan | DeviceHarbor Remote, real phones and tablets in their racks (Ohio, Oregon). 30 hours a month, April has 24 hours left. |
| Phones offered | iPhone 11 to 17 (iOS 17 to 26); Galaxy S21 to S25, A14, A25; Pixel 6 to 9; Moto G 2023, 2024. Android 12 to 16. |
| Tablets offered | iPad 9th and 10th gen; Galaxy Tab A8, S9 |
| Browsers | Whatever ships on the phone plus Chrome, Edge, Firefox, Samsung Internet |
| Session | 60 minutes at most. Device is wiped when the session ends. |
| Camera | No live camera. A picture file can be fed to the camera. |
| Location | Can be set to any coordinates. Device does not move. |
| Network | Goes out to the internet from their racks. Throttling profiles: 4G, slow 3G, offline. No private tunnel on our plan. |
| Screen readers | VoiceOver and TalkBack not available remotely |

**Sheet: Run times**

| Average minutes from the 4.3 release (Oct 2025). 412 runs, 24% failed first time. |   |   |
|---|---|---|
| Activity | Minutes | Note |
| Set up one device and browser for a day's session (clean profile, sign-in, test data) | 25 | Per device/browser, each day it is used |
| Layout check, one screen | 6 |   |
| Functional case | 12 | Sign in, act, check result |
| Hardware case (camera, location, scanner, signature, print) | 18 |   |
| Partner fault case (load stand-in, run, reset) | 20 | Same time on every device |
| Screen reader or keyboard case | 35 |   |
| Moving-truck case | 45 | Per case, includes the loop round the yard |
| Write up a failure | 10 | Each failure |
| Re-run after a fix | as first run | Same device and browser |

**Sheet: People**

| Hours each person can give to hands-on testing, meetings already taken out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Name | What they can do | Tue 14 Apr | Wed 15 Apr | Thu 16 Apr | Fri 17 Apr | Mon 20 Apr | Tue 21 Apr | Wed 22 Apr | Thu 23 Apr | Fri 24 Apr | Mon 27 Apr | Tue 28 Apr | Wed 29 Apr | Total |
| Kai Simpson | Runs the plan. Can do any test. | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 18 |
| Tyler Schmidt | QA analyst. Any test. Runs the stand-in server. | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 5.5 | 0 | 5.5 | 5.5 | 5.5 | 60.5 |
| Tunde Rios | Interface designer. Any test except screen readers. On the careers site from the 27th. | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 27 |
| John Bradley | Driver trainer, CDL. In-cab tablets and truck work, Tue to Thu. | 4 | 4 | 4 | 0 | 0 | 4 | 4 | 4 | 0 | 0 | 4 | 4 | 32 |
| David Nelson | Shipper support. Shipper and dock terminal pages. | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 24 |
| Evelyn Walker | Content and accessibility, Spanish speaker. Screen readers, Spanish, any phone or desktop test. Out 20 to 22 April. | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 27 |
| Total |   | 19 | 19 | 19 | 15 | 12 | 16 | 16 | 19 | 9.5 | 12 | 16 | 16 | 188.5 |

**Sheet: Dates**

| Release and browser calendar, April and May 2026 |   |   |
|---|---|---|
| Date | What | Note |
| 2026-04-07 | Chrome 147 stable | Desktop and Android. Phones update over about two weeks. |
| 2026-04-09 | Edge 147 stable | Our PCs take Edge within 3 days. |
| 2026-04-13 | BendLink 5.0 release candidate 1 on the test site, end of day |   |
| 2026-04-14 | Testing opens; Windows patch day |   |
| 2026-04-16 | Yard slot, 1 to 4 pm, Jersey Pike north lot | Tractor with CT8 fitted. Book through John. |
| 2026-04-21 | Firefox 150 stable |   |
| 2026-04-22 | Release candidate 2 on the test site, 8 am | Fixes from the first round. Nothing else goes in after this without Leilani. |
| 2026-04-23 | Yard slot, 1 to 4 pm, Jersey Pike north lot | Tractor with Tab Active5 fitted. |
| 2026-04-29 | Testing closes, 5 pm |   |
| 2026-04-30 | Go / no-go, 10 am | Carl, Leilani, Douglas, Kai |
| 2026-05-05 | BendLink 5.0 goes live, 5 am | All drivers, shippers and staff at once |
| 2026-05-05 | Chrome 148 stable | Beta out from 8 April |
| 2026-05-07 | Edge 148 stable |   |
| 2026-05-19 | Firefox 151 stable |   |
