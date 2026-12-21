# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_ money for the test tool.eml

[Open the file](inputs/RE_%20money%20for%20the%20test%20tool.eml) · email, 1 KB

```
From: Shirley Thibodeaux <shirley@headracegrain.com>
To: Fatima Hudson <fatima@headracegrain.com>
Cc: Roger Tanaka <roger@headracegrain.com>
Date: Mon, 13 Apr 2026 09:47:08 -0500
Subject: RE: money for the test tool

Morning Fatima,

There's $12,000 in this year's budget for this. That has to cover everything
we pay out in 2026: licenses, training, any equipment. The rest of the year is
spoken for.

For 2027 onward I need the yearly bill at $9,000 or less. Roger and I went
through it twice and that's the number.

I don't mind signing for longer than a year if it's a better deal for us. Just
tell me what we're committed to and when we can get out.

For costing people's time I use $52 an hour for you and $78 for Tariq or
Logan, 52 weeks. Nobody is getting hired for this.

When you've decided, send me the exact items and quantities so I can put the
order in once and not go back and forth with the vendor.

Shirley

> On Fri, Apr 10, 2026 at 3:30 PM, Fatima Hudson wrote:
> What do we have to spend on a test tool, this year and after? And what do
> you use for our hourly cost?
```

## RE\_ test boxes and what is coming.eml

[Open the file](inputs/RE_%20test%20boxes%20and%20what%20is%20coming.eml) · email, 2 KB

```
From: Tariq Holmes <tariq@headracegrain.com>
To: Fatima Hudson <fatima@headracegrain.com>
Cc: Roger Tanaka <roger@headracegrain.com>
Date: Fri, 10 Apr 2026 16:22:41 -0500
Subject: RE: test boxes and what's coming

Hi Fatima,

Answers in order.

Nightly window. The build lands on the share around 10:15 pm, so plan on
starting at 10:30. The backup freezes every VM from 2:00 to 3:00. Everything
has to be done by 6:00 am because that's when Arthur starts restoring customer
databases on the same host. He has it all weekend too, so weeknights only.

How many boxes. I can keep as many VM images on disk as you want, one for each
Windows and scaling combination if that helps. The host has memory for four
test VMs switched on at once, counting nothing else. I'll build whichever ones
you ask for, just send me a list. WEB-1 is a separate machine and it's free
day and night. Nothing else runs there.

Each VM has its own copy of the baseline database on the test SQL Server, so
two VMs never step on each other. I've moved that server's updates to Sundays.

What's coming. 2026.2 is ticket entry and settlement fixes, frozen August 14,
to customers August 24. Then nothing big until after harvest. 2027.1 is the
large one. Settlements, splits, contracts and storage leave TicketHouse and
become browser screens, so everything on the big grid. The grid control goes
away with them. We're aiming for April 2027. The first screens already work
and the contractor is signed, so I'd be surprised if it slid more than a
quarter. Ticket entry, scale capture, grading and bins stay on the desktop for
as long as scales have serial cables.

Logan. He's on leave from June 1 until after Labor Day. Between that and the
2027.1 work, please don't count on him or me to write or fix test scripts after
May. Happy to answer questions.

The portal scripts Josiah did in Playwright are tidy, by the way. I'd have
merged them.

Tariq

> On Fri, Apr 10, 2026 at 11:05 AM, Fatima Hudson wrote:
> Before I get into the tool thing, can you tell me: when can tests run at
> night, how many VMs can we have, what's on the roadmap that would change what
> we test, and can we borrow Logan?
```

## corbel\_quote\_Q-26-0418.pdf

[Open the file](inputs/corbel_quote_Q-26-0418.pdf) · PDF, 3 KB

```
Corbel Tools
Quote Q-26-0418  |  April 8, 2026  |  Good through May 15, 2026
For: Headrace Grain Systems LLC, Minneapolis, MN. Attn: Roger Tanaka
From: Albert Richards, Account Manager, arichards@corbeltools.com
Price list, per year
Item
What it does
Price
UITest Author
Named user. Writes and edits scripts, and runs them attended on
that user's own PC.
$3,360
UITest Runtime, node-locked
Unattended runs. One session at a time on one named machine.
Can be moved to another machine once every 90 days.
$1,260
UITest Runtime, floating
Unattended runs. One session at a time on any machine on your
network.
$1,680
Extended Controls Pack
Reads and drives third-party grids, trees and schedulers. Needed
on each Author and each Runtime that edits or runs a script using
one of these controls.
$600 per
license
Web Module
Adds browser tests in Edge, Chrome and Firefox desktop
windows. Priced on the Author license. Runtimes may use it at no
charge.
$900
One time
Item
What it does
Price
Onboarding
Two remote half days with an engineer, up to four people.
Required for new customers.
$1,400
Terms
One-year term, billed yearly in advance. Three-year term, billed yearly in advance: 20% off all yearly items for the
whole term. License counts can go up at any time. License counts and packs can go down only at the end of a term.
Your evaluation key for UITest, the Extended Controls Pack and the Web Module has been extended and works on
any machine until May 15, 2026. Scripts written on the evaluation key carry over.
Runs execute on your own machines. Scripts are stored as plain text files and can be kept in Git. Results export as
JUnit XML. Support by email and phone, 8 am to 6 pm Central.
All prices include Minnesota sales tax. Net 30.
Happy to change quantities, just tell me what you want on the order. Albert
```

## customer\_sites\_apr2026.xlsx

[Open the file](inputs/customer_sites_apr2026.xlsx) · Excel workbook, 14 KB

**Sheet: Sites**

| Live sites as of 4/6/2026, from the support check-ins. Windows and scaling are what the main scale house PC runs. Arthur |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Site | Customer | Town | State | Scale house PCs | Windows | Screen | Display scaling | Indicator | TicketHouse | Grower Portal | Tickets Sep-Nov 2025 |
| 1003 | Big Stone Farmers Co-op | Ada | MN | 2 | Windows 11 Pro | 2560x1440 | 125% | Cardinal 225 | 2025.2 | Y | 3697 |
| 1006 | Big Stone Farmers Co-op | Dawson | MN | 1 | Windows 11 Pro | 3840x2160 | 150% | Rice Lake 720i | 2025.1 | N | 3472 |
| 1009 | Big Stone Farmers Co-op | Benson | MN | 1 | Windows 10 Pro | 1680x1050 | 100% | Rice Lake 720i | 2025.2 | Y | 1998 |
| 1012 | Big Stone Farmers Co-op | Morris | MN | 2 | Windows 10 Pro | 1680x1050 | 100% | Cardinal 225 | 2025.1 | Y | 3367 |
| 1015 | Big Stone Farmers Co-op | Lisbon | ND | 2 | Windows 10 Pro | 1920x1080 | 125% | Rice Lake 720i | 2025.2 | Y | 2045 |
| 1018 | Big Stone Farmers Co-op | Pipestone | MN | 1 | Windows 11 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.2 | Y | 2190 |
| 1021 | Blue Mound Cooperative | Appleton | MN | 2 | Windows 10 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 1925 |
| 1024 | Blue Mound Cooperative | Milbank | SD | 4 | Windows 11 Pro | 2560x1600 | 150% | Cardinal 225 | 2025.2 | Y | 5857 |
| 1027 | Blue Mound Cooperative | Waseca | MN | 2 | Windows 11 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.2 | N | 1718 |
| 1030 | Blue Mound Cooperative | Wahpeton | ND | 3 | Windows 11 Pro | 3840x2160 | 150% | Cardinal 225 | 2025.2 | Y | 4265 |
| 1033 | Blue Mound Cooperative | Flandreau | SD | 2 | Windows 10 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 3489 |
| 1036 | Buffalo Ridge Elevator Co. | St. James | MN | 3 | Windows 11 Pro | 1920x1080 | 125% | Rice Lake 720i | 2025.2 | Y | 3769 |
| 1039 | Buffalo Ridge Elevator Co. | Redwood Falls | MN | 3 | Windows 11 Pro | 2560x1440 | 125% | Rice Lake 720i | 2025.1 | Y | 4501 |
| 1042 | Buffalo Ridge Elevator Co. | Brookings | SD | 1 | Windows 11 Pro | 1920x1080 | 125% | Rice Lake 720i | 2025.2 | Y | 1689 |
| 1045 | Buffalo Ridge Elevator Co. | Blooming Prairie | MN | 2 | Windows 11 Pro | 1920x1080 | 125% | Fairbanks FB2550 | 2025.2 | Y | 1668 |
| 1048 | Cannon River Feed &amp; Grain | Glencoe | MN | 3 | Windows 10 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.1 | Y | 1867 |
| 1051 | Cannon River Feed &amp; Grain | Casselton | ND | 1 | Server 2022 (remote desktop) | 1920x1080 | 100% | Fairbanks FB2550 | 2025.1 | N | 4495 |
| 1054 | Cannon River Feed &amp; Grain | Ortonville | MN | 3 | Windows 11 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 2605 |
| 1057 | Cannon River Feed &amp; Grain | Clear Lake | SD | 3 | Server 2022 (remote desktop) | 1920x1080 | 100% | Fairbanks FB2550 | 2025.1 | Y | 3373 |
| 1060 | Chippewa Valley Grain | Redfield | SD | 1 | Server 2022 (remote desktop) | 1920x1080 | 100% | Cardinal 225 | 2025.2 | Y | 3834 |
| 1063 | Chippewa Valley Grain | Fairmont | MN | 1 | Windows 11 Pro | 1920x1080 | 125% | Cardinal 225 | 2025.2 | Y | 2645 |
| 1066 | Chippewa Valley Grain | Jackson | MN | 2 | Windows 10 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 1544 |
| 1069 | Chippewa Valley Grain | Cooperstown | ND | 1 | Windows 11 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 2195 |
| 1072 | Chippewa Valley Grain | Elbow Lake | MN | 2 | Windows 10 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.1 | Y | 3425 |
| 1075 | Chippewa Valley Grain | Grafton | ND | 1 | Windows 10 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.2 | Y | 2449 |
| 1078 | Chippewa Valley Grain | Sisseton | SD | 3 | Server 2022 (remote desktop) | 1680x1050 | 100% | Fairbanks FB2550 | 2025.1 | Y | 4323 |
| 1081 | Chippewa Valley Grain | Webster | SD | 4 | Windows 11 Pro | 1920x1080 | 125% | Rice Lake 720i | 2025.2 | N | 4533 |
| 1084 | Coteau Ridge Cooperative | Langdon | ND | 2 | Windows 10 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.2 | Y | 2032 |
| 1087 | Coteau Ridge Cooperative | Fergus Falls | MN | 3 | Windows 11 Pro | 1680x1050 | 100% | Cardinal 225 | 2025.2 | Y | 2133 |
| 1090 | Coteau Ridge Cooperative | Estherville | IA | 1 | Windows 11 Pro | 2560x1440 | 125% | Rice Lake 720i | 2025.2 | Y | 1560 |
| 1093 | Coteau Ridge Cooperative | Thief River Falls | MN | 1 | Windows 10 Pro | 1920x1080 | 100% | Fairbanks FB2550 | 2025.2 | Y | 1827 |
| 1096 | Coteau Ridge Cooperative | Osage | IA | 3 | Windows 11 Pro | 1680x1050 | 100% | Fairbanks FB2550 | 2025.2 | Y | 1363 |
| 1099 | Coteau Ridge Cooperative | Crookston | MN | 1 | Windows 11 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.1 | N | 1751 |
| 1102 | Coteau Ridge Cooperative | New Richmond | WI | 2 | Windows 11 Pro | 3840x2160 | 150% | Fairbanks FB2550 | 2025.2 | N | 6578 |
| 1105 | Des Moines River Grain | Hector | MN | 1 | Windows 11 Pro | 1680x1050 | 100% | Cardinal 225 | 2025.1 | Y | 3070 |
| 1108 | Des Moines River Grain | Marshall | MN | 1 | Windows 11 Pro | 2560x1440 | 125% | Fairbanks FB2550 | 2025.2 | Y | 4288 |
| 1111 | Des Moines River Grain | Blue Earth | MN | 2 | Windows 10 Pro | 2560x1440 | 125% | Rice Lake 720i | 2025.1 | Y | 3695 |
| 1114 | Des Moines River Grain | Olivia | MN | 2 | Windows 11 Pro | 2560x1440 | 125% | Rice Lake 720i | 2025.2 | N | 3194 |
| 1117 | Des Moines River Grain | Hallock | MN | 2 | Windows 10 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.2 | Y | 2904 |
| 1120 | Des Moines River Grain | Wheaton | MN | 3 | Windows 11 Pro | 1680x1050 | 100% | Rice Lake 720i | 2025.2 | Y | 2525 |
| 1123 | Des Moines River Grain | Sleepy Eye | MN | 1 | Windows 10 Pro | 2560x1440 | 125% | Cardinal 225 | 2025.1 | Y | 2567 |
| 1126 | Des Moines River Grain | Clara City | MN | 1 | Windows 10 Pro | 2560x1440 | 125% | Cardinal 225 | 2025.2 | N | 3206 |
| 1129 | Heron Lake Grain | Emmetsburg | IA | 3 | Windows 11 Pro | 1920x1080 | 125% | Rice Lake 720i | 2025.2 | Y | 3567 |
| 1132 | Heron Lake Grain | Windom | MN | 1 | Windows 11 Pro | 2560x1440 | 125% | Fairbanks FB2550 | 2025.2 | Y | 3356 |
| 1135 | Heron Lake Grain | Madison | MN | 3 | Windows 11 Pro | 3840x2160 | 150% | Fairbanks FB2550 | 2025.1 | N | 4540 |
| 1138 | Heron Lake Grain | Canby | MN | 2 | Windows 10 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.2 | N | 1411 |
| 1141 | Heron Lake Grain | Oakes | ND | 2 | Windows 10 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.2 | Y | 2027 |
| 1144 | James River Ag | Mayville | ND | 3 | Windows 11 Pro | 2560x1600 | 150% | Cardinal 225 | 2025.2 | Y | 6333 |
| 1147 | James River Ag | Worthington | MN | 1 | Windows 10 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.1 | Y | 1183 |
| 1150 | James River Ag | Luverne | MN | 3 | Windows 11 Pro | 3840x2160 | 150% | Cardinal 225 | 2025.2 | Y | 8677 |
| 1153 | James River Ag | Litchfield | MN | 4 | Windows 11 Pro | 3840x2160 | 150% | Rice Lake 720i | 2025.2 | Y | 7037 |
| 1156 | James River Ag | Groton | SD | 3 | Windows 10 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.1 | Y | 3180 |
| 1159 | James River Ag | Breckenridge | MN | 3 | Windows 11 Pro | 1920x1080 | 100% | Rice Lake 720i | 2025.1 | Y | 2463 |
| 1162 | Lac Qui Parle Grain Co. | Hillsboro | ND | 2 | Windows 11 Pro | 2560x1440 | 125% | Cardinal 225 | 2025.2 | N | 2144 |
| 1165 | Lac Qui Parle Grain Co. | Willmar | MN | 2 | Windows 11 Pro | 1920x1080 | 100% | Cardinal 225 | 2025.1 | N | 1292 |
| 1168 | Lac Qui Parle Grain Co. | Ellsworth | WI | 3 | Windows 11 Pro | 1920x1080 | 125% | Cardinal 225 | 2025.1 | Y | 1917 |
| 1171 | Lac Qui Parle Grain Co. | Sheldon | IA | 2 | Windows 11 Pro | 2560x1440 | 125% | Cardinal 225 | 2025.2 | N | 3432 |
| 1174 | Lac Qui Parle Grain Co. | Warren | MN | 3 | Windows 11 Pro | 1680x1050 | 100% | Rice Lake 720i | 2025.2 | Y | 2008 |

… (74 more rows in the original file)

**Sheet: Portal visits**

| Browser | Device | Visits 1/1 to 3/31/2026 |
|---|---|---|
| Safari | iPhone / iPad | 41870 |
| Chrome | Windows | 16410 |
| Chrome | Android | 15530 |
| Edge | Windows | 11920 |
| Safari | Mac | 3290 |
| Firefox | Windows | 1460 |
| Samsung Internet | Android | 980 |

## larkwell\_heal\_events.csv

[Open the file](inputs/larkwell_heal_events.csv) · CSV table, 31 KB

| logged | run\_id | build | config | test\_id | step | original\_target | healed\_target | confidence | status |
|---|---|---|---|---|---|---|---|---|---|
| 2026-02-23 22:58:20 | 260136 | 4411 | Win11 125% | TH-16 | 2 Open ticket form | #ctl504 | #ctl899 | 0.91 | auto-applied |
| 2026-02-23 23:25:49 | 260150 | 4411 | Win11 125% | TH-30 | 6 Edit cell | #ctl248 | #ctl334 | 0.83 | auto-applied |
| 2026-02-24 23:14:38 | 260619 | 4412 | Safari | GP-19 | 3 Wait for table | #ctl707 | #ctl731 | 0.83 | auto-applied |
| 2026-02-25 23:01:33 | 260945 | 4413 | Safari | GP-05 | 3 Wait for table | #ctl287 | #ctl177 | 0.92 | auto-applied |
| 2026-02-26 22:53:54 | 261032 | 4414 | Win10 100% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.85 | auto-applied |
| 2026-02-26 22:53:28 | 261152 | 4414 | Win11 125% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.96 | auto-applied |
| 2026-02-27 22:55:08 | 261372 | 4415 | Win10 100% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.88 | auto-applied |
| 2026-02-27 22:56:54 | 261492 | 4415 | Win11 125% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.93 | auto-applied |
| 2026-03-02 22:54:09 | 261712 | 4416 | Win10 100% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.86 | auto-applied |
| 2026-03-02 23:07:30 | 261720 | 4416 | Win10 100% | TH-20 | 4 Pick commodity | #ctl139 | #ctl764 | 0.94 | auto-applied |
| 2026-03-02 22:54:47 | 261832 | 4416 | Win11 125% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.93 | auto-applied |
| 2026-03-03 22:31:54 | 262041 | 4417 | Win10 100% | TH-01 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-03 22:33:35 | 262042 | 4417 | Win10 100% | TH-02 | 7 Click Post | Post | Post Ticket | 0.89 | auto-applied |
| 2026-03-03 22:36:54 | 262044 | 4417 | Win10 100% | TH-04 | 7 Click Post | Post | Post Ticket | 0.85 | auto-applied |
| 2026-03-03 22:38:42 | 262045 | 4417 | Win10 100% | TH-05 | 7 Click Post | Post | Post Ticket | 0.86 | auto-applied |
| 2026-03-03 22:42:26 | 262047 | 4417 | Win10 100% | TH-07 | 7 Click Post | Post | Post Ticket | 0.95 | auto-applied |
| 2026-03-03 22:44:03 | 262048 | 4417 | Win10 100% | TH-08 | 7 Click Post | Post | Post Ticket | 0.82 | auto-applied |
| 2026-03-03 22:50:34 | 262050 | 4417 | Win10 100% | TH-10 | 7 Click Post | Post | Post Ticket | 0.96 | auto-applied |
| 2026-03-03 22:52:04 | 262051 | 4417 | Win10 100% | TH-11 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-03 22:53:52 | 262052 | 4417 | Win10 100% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.9 | auto-applied |
| 2026-03-03 23:06:04 | 262059 | 4417 | Win10 100% | TH-19 | 5 Tab to grade fields | #ctl382 | #ctl552 | 0.9 | auto-applied |
| 2026-03-03 23:21:15 | 262067 | 4417 | Win10 100% | TH-27 | 4 Select row | #ctl133 | #ctl170 | 0.84 | auto-applied |
| 2026-03-03 22:30:59 | 262161 | 4417 | Win11 125% | TH-01 | 7 Click Post | Post | Post Ticket | 0.93 | auto-applied |
| 2026-03-03 22:32:53 | 262162 | 4417 | Win11 125% | TH-02 | 7 Click Post | Post | Post Ticket | 0.96 | auto-applied |
| 2026-03-03 22:36:24 | 262164 | 4417 | Win11 125% | TH-04 | 7 Click Post | Post | Post Ticket | 0.95 | auto-applied |
| 2026-03-03 22:38:25 | 262165 | 4417 | Win11 125% | TH-05 | 7 Click Post | Post | Post Ticket | 0.89 | auto-applied |
| 2026-03-03 22:42:15 | 262167 | 4417 | Win11 125% | TH-07 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-03 22:44:05 | 262168 | 4417 | Win11 125% | TH-08 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-03 22:50:50 | 262170 | 4417 | Win11 125% | TH-10 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-03 22:52:25 | 262171 | 4417 | Win11 125% | TH-11 | 7 Click Post | Post | Post Ticket | 0.83 | auto-applied |
| 2026-03-03 22:54:11 | 262172 | 4417 | Win11 125% | TH-12 | 4 Click Void | button 'Void' | button 'Void Report' | 0.92 | auto-applied |
| 2026-03-04 22:31:51 | 262381 | 4418 | Win10 100% | TH-01 | 7 Click Post | Post | Post Ticket | 0.87 | auto-applied |
| 2026-03-04 22:33:39 | 262382 | 4418 | Win10 100% | TH-02 | 7 Click Post | Post | Post Ticket | 0.83 | auto-applied |
| 2026-03-04 22:37:05 | 262384 | 4418 | Win10 100% | TH-04 | 7 Click Post | Post | Post Ticket | 0.96 | auto-applied |
| 2026-03-04 22:38:59 | 262385 | 4418 | Win10 100% | TH-05 | 7 Click Post | Post | Post Ticket | 0.85 | auto-applied |
| 2026-03-04 22:42:43 | 262387 | 4418 | Win10 100% | TH-07 | 7 Click Post | Post | Post Ticket | 0.97 | auto-applied |
| 2026-03-04 22:44:27 | 262388 | 4418 | Win10 100% | TH-08 | 7 Click Post | Post | Post Ticket | 0.86 | auto-applied |
| 2026-03-04 22:51:26 | 262390 | 4418 | Win10 100% | TH-10 | 7 Click Post | Post | Post Ticket | 0.91 | auto-applied |
| 2026-03-04 22:52:52 | 262391 | 4418 | Win10 100% | TH-11 | 7 Click Post | Post | Post Ticket | 0.96 | auto-applied |
| 2026-03-04 22:31:37 | 262501 | 4418 | Win11 125% | TH-01 | 7 Click Post | Post | Post Ticket | 0.87 | auto-applied |
| 2026-03-04 22:33:26 | 262502 | 4418 | Win11 125% | TH-02 | 7 Click Post | Post | Post Ticket | 0.94 | auto-applied |
| 2026-03-04 22:36:54 | 262504 | 4418 | Win11 125% | TH-04 | 7 Click Post | Post | Post Ticket | 0.87 | auto-applied |
| 2026-03-04 22:38:45 | 262505 | 4418 | Win11 125% | TH-05 | 7 Click Post | Post | Post Ticket | 0.87 | auto-applied |
| 2026-03-04 22:42:30 | 262507 | 4418 | Win11 125% | TH-07 | 7 Click Post | Post | Post Ticket | 0.94 | auto-applied |
| 2026-03-04 22:44:18 | 262508 | 4418 | Win11 125% | TH-08 | 7 Click Post | Post | Post Ticket | 0.88 | auto-applied |
| 2026-03-04 22:50:56 | 262510 | 4418 | Win11 125% | TH-10 | 7 Click Post | Post | Post Ticket | 0.93 | auto-applied |
| 2026-03-04 22:52:25 | 262511 | 4418 | Win11 125% | TH-11 | 7 Click Post | Post | Post Ticket | 0.85 | auto-applied |
| 2026-03-06 22:32:20 | 263061 | 4420 | Win10 100% | TH-01 | 7 Click Post | Post | Post Ticket | 0.93 | auto-applied |
| 2026-03-06 22:34:00 | 263062 | 4420 | Win10 100% | TH-02 | 7 Click Post | Post | Post Ticket | 0.83 | auto-applied |
| 2026-03-06 22:37:23 | 263064 | 4420 | Win10 100% | TH-04 | 7 Click Post | Post | Post Ticket | 0.93 | auto-applied |
| 2026-03-06 22:39:11 | 263065 | 4420 | Win10 100% | TH-05 | 7 Click Post | Post | Post Ticket | 0.91 | auto-applied |
| 2026-03-06 22:43:06 | 263067 | 4420 | Win10 100% | TH-07 | 7 Click Post | Post | Post Ticket | 0.89 | auto-applied |
| 2026-03-06 22:44:55 | 263068 | 4420 | Win10 100% | TH-08 | 7 Click Post | Post | Post Ticket | 0.83 | auto-applied |
| 2026-03-06 22:49:57 | 263070 | 4420 | Win10 100% | TH-10 | 7 Click Post | Post | Post Ticket | 0.95 | auto-applied |
| 2026-03-06 22:51:27 | 263071 | 4420 | Win10 100% | TH-11 | 7 Click Post | Post | Post Ticket | 0.9 | auto-applied |
| 2026-03-06 23:56:40 | 263100 | 4420 | Win10 100% | TH-40 | 3 Open settlement screen | #ctl770 | #ctl274 | 0.84 | auto-applied |
| 2026-03-06 22:32:13 | 263181 | 4420 | Win11 125% | TH-01 | 7 Click Post | Post | Post Ticket | 0.92 | auto-applied |
| 2026-03-06 22:34:03 | 263182 | 4420 | Win11 125% | TH-02 | 7 Click Post | Post | Post Ticket | 0.92 | auto-applied |
| 2026-03-06 22:37:30 | 263184 | 4420 | Win11 125% | TH-04 | 7 Click Post | Post | Post Ticket | 0.82 | auto-applied |

… (214 more rows in the original file)

## larkwell\_quote\_and\_snapshot.pdf

[Open the file](inputs/larkwell_quote_and_snapshot.pdf) · PDF, 3 KB

```
Larkwell Studio
Proposal LW-20931 for Headrace Grain Systems LLC
April 7, 2026. Pricing held until May 15, 2026
Bobby OBrien, Larkwell Software, bobby.obrien@larkwell.io
Team plan
Included
Price per year
2 users. 2 agents running at the same time, on any machines. Desktop and web recorder.
Image matching. Auto-heal with no limit. Cloud browsers including Safari. Email support.
Onboarding.
$4,188
Extra agent, each
$900
Extra user, each
$1,080
Yearly plan, renews each year unless cancelled 30 days before the date. Prices include Minnesota sales tax.
Your pilot at a glance
From your Larkwell project, February 23 to April 2, 2026. The night of March 5 is left out because your database
server was down.
Measure
Result
Test runs reported green
96.3%
Planted bugs where a Larkwell test went red
21 of 24
Steps healed without anyone touching a script
273
Estimated script repair time saved, at 15 minutes a heal
68 hours
Script repairs made after the four UI changes
0
Agent requirements
Windows 10, 11 or Server 2019 and later. 8 GB of memory per agent. Outbound HTTPS to Larkwell Cloud for results
and cloud browsers.
Roger, good talking Monday. If you can sign in April I'll throw in a third agent for the first year. Bobby
```

## pilot\_hours.xlsx

[Open the file](inputs/pilot_hours.xlsx) · Excel workbook, 11 KB

**Sheet: Hours**

| Date | Who | Tool | Activity | Area | Tests finished | Hours | Note |
|---|---|---|---|---|---|---|---|
| 2026-01-12 | Josiah | General | Setup | All |   | 7 | VM-A, VM-B, WEB-1, auto log-on, baseline DB |
| 2026-01-13 | Josiah | General | Setup | All |   | 3 | VM-A, VM-B, WEB-1, auto log-on, baseline DB |
| 2026-01-13 | Josiah | Larkwell | Learning | All |   | 4 | Bobby's walk-through, sample project |
| 2026-01-14 | Josiah | Larkwell | Learning | All |   | 2 | Bobby's walk-through, sample project |
| 2026-01-14 | Josiah | Larkwell | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-01-15 | Josiah | Larkwell | Authoring | Desktop-standard | 6 | 7 |   |
| 2026-01-16 | Josiah | Larkwell | Authoring | Desktop-standard | 0 | 0.5 | Working out test data and expected values as I go |
| 2026-01-16 | Josiah | Larkwell | Authoring | Desktop-standard | 11 | 6.5 |   |
| 2026-01-20 | Josiah | Larkwell | Authoring | Desktop-standard | 5 | 3 |   |
| 2026-01-20 | Josiah | Larkwell | Authoring | Desktop-grid | 4 | 4 |   |
| 2026-01-21 | Josiah | Larkwell | Authoring | Desktop-grid | 7 | 7 |   |
| 2026-01-22 | Josiah | Larkwell | Authoring | Desktop-grid | 3 | 3 | Expected values sheet done, reused for the other tools |
| 2026-01-22 | Josiah | Larkwell | Authoring | Web | 9 | 4 |   |
| 2026-01-23 | Josiah | General | Setup | All |   | 2 | With Tariq, picked the bugs to plant |
| 2026-01-23 | Josiah | Larkwell | Authoring | Web | 11 | 5 |   |
| 2026-01-26 | Josiah | Corbel | Learning | All |   | 3 | Albert's two sessions |
| 2026-01-26 | Josiah | General | Setup | All |   | 4 | With Tariq, picked the bugs to plant |
| 2026-01-26 | Logan | FlaUI + Playwright | Setup | Desktop |   | 5 | FlaUI project, page objects, DB restore step |
| 2026-01-27 | Josiah | Corbel | Learning | All |   | 7 | Albert's two sessions |
| 2026-01-27 | Logan | FlaUI + Playwright | Setup | Desktop |   | 5 | FlaUI project, page objects, DB restore step |
| 2026-01-28 | Josiah | Corbel | Authoring | Desktop-standard | 4 | 7 |   |
| 2026-01-28 | Logan | FlaUI + Playwright | Setup | Desktop |   | 4 | FlaUI project, page objects, DB restore step |
| 2026-01-28 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 1 | 1 |   |
| 2026-01-29 | Josiah | Corbel | Authoring | Desktop-standard | 4 | 7 | Slow start, object names |
| 2026-01-29 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-01-30 | Josiah | Corbel | Authoring | Desktop-standard | 8 | 7 |   |
| 2026-01-30 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-02-02 | Josiah | Corbel | Authoring | Desktop-standard | 8 | 7 |   |
| 2026-02-02 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-02-03 | Josiah | Corbel | Authoring | Desktop-standard | 2 | 2.25 |   |
| 2026-02-03 | Josiah | Corbel | Authoring | Desktop-grid | 2 | 4.75 |   |
| 2026-02-03 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-02-04 | Josiah | Corbel | Authoring | Desktop-grid | 2 | 5.25 | First grids, learning the controls pack |
| 2026-02-04 | Josiah | Corbel | Authoring | Desktop-grid | 1 | 1.75 |   |
| 2026-02-04 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 4 | 5 |   |
| 2026-02-05 | Josiah | Corbel | Authoring | Desktop-grid | 5 | 7 |   |
| 2026-02-05 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 3 | 5 |   |
| 2026-02-06 | Josiah | Corbel | Authoring | Desktop-grid | 4 | 6.25 |   |
| 2026-02-06 | Josiah | Corbel | Authoring | Web | 1 | 0.75 |   |
| 2026-02-06 | Logan | FlaUI + Playwright | Authoring | Desktop-standard | 0 | 2.5 |   |
| 2026-02-06 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 1 | 2.5 |   |
| 2026-02-09 | Josiah | Corbel | Authoring | Web | 4 | 4.75 |   |
| 2026-02-09 | Josiah | Corbel | Authoring | Web | 3 | 2.25 |   |
| 2026-02-09 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |
| 2026-02-10 | Josiah | Corbel | Authoring | Web | 10 | 7 |   |
| 2026-02-10 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |
| 2026-02-11 | Josiah | Corbel | Authoring | Web | 2 | 1.25 |   |
| 2026-02-11 | Josiah | FlaUI + Playwright | Learning | Web |   | 5 | Playwright, codegen, Logan showed me fixtures |
| 2026-02-11 | Josiah | FlaUI + Playwright | Authoring | Web | 1 | 0.75 |   |
| 2026-02-11 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |
| 2026-02-12 | Josiah | FlaUI + Playwright | Authoring | Web | 4 | 4.25 |   |
| 2026-02-12 | Josiah | FlaUI + Playwright | Authoring | Web | 5 | 2.75 |   |
| 2026-02-12 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |
| 2026-02-13 | Josiah | FlaUI + Playwright | Authoring | Web | 10 | 6.25 | Logan reviewed, few changes |
| 2026-02-13 | Josiah | FlaUI + Playwright | Authoring | Desktop-standard | 0 | 0.75 |   |
| 2026-02-13 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 2 | 5 |   |
| 2026-02-16 | Josiah | FlaUI + Playwright | Authoring | Desktop-standard | 2 | 7 |   |
| 2026-02-16 | Logan | FlaUI + Playwright | Authoring | Desktop-grid | 1 | 5 |   |
| 2026-02-17 | Josiah | FlaUI + Playwright | Authoring | Desktop-standard | 0 | 1.25 | FlaUI in C#, not my thing |

… (93 more rows in the original file)

## pilot\_register.xlsx

[Open the file](inputs/pilot_register.xlsx) · Excel workbook, 12 KB

**Sheet: Pilot tests**

| Test ID | Title | Module | Area | Run on |
|---|---|---|---|---|
| TH-01 | Inbound ticket, corn, stored tare | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-02 | Inbound ticket, soybeans, weigh-out tare | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-03 | Re-weigh replaces stored tare on open ticket | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-04 | Post inbound ticket to bin | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-05 | Post outbound ticket to railcar | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-06 | Ticket number sequence across two scale operators | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-07 | Post ticket with remarks, two lines | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-08 | Post ticket, moisture 15.0% and under | Grading | Desktop-standard | VM-A, VM-B |
| TH-09 | Moisture shrink, corn, 14.0 / 15.0 / 15.1 / 18.5% | Grading | Desktop-standard | VM-A, VM-B |
| TH-10 | Post ticket with dockage, spring wheat | Grading | Desktop-standard | VM-A, VM-B |
| TH-11 | Post ticket, sample grade override | Grading | Desktop-standard | VM-A, VM-B |
| TH-12 | Void posted ticket as Scale Operator | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-13 | Look up ticket by truck ID | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-14 | Capture weight from indicator, truck rolling onto deck | Scale capture | Desktop-standard | VM-A, VM-B |
| TH-15 | Manual weight entry needs reason code | Scale capture | Desktop-standard | VM-A, VM-B |
| TH-16 | Indicator disconnect shows NO SIGNAL | Scale capture | Desktop-standard | VM-A, VM-B |
| TH-17 | Test weight discount table, corn 50 to 56 lb | Grading | Desktop-standard | VM-A, VM-B |
| TH-18 | Create bin and assign commodity | Bins | Desktop-standard | VM-A, VM-B |
| TH-19 | Bin capacity warning at 95% | Bins | Desktop-standard | VM-A, VM-B |
| TH-20 | Bin-to-bin transfer updates both balances | Bins | Desktop-standard | VM-A, VM-B |
| TH-21 | Bin history report for date range | Bins | Desktop-standard | VM-A, VM-B |
| TH-22 | Ticket print preview, all fields | Printing | Desktop-standard | VM-A, VM-B |
| TH-23 | Bin commodity change blocked when not empty | Bins | Desktop-standard | VM-A, VM-B |
| TH-24 | Operator permissions, Grader role | Setup | Desktop-standard | VM-A, VM-B |
| TH-25 | Hold and Reject flags on inbound ticket | Ticket entry | Desktop-standard | VM-A, VM-B |
| TH-26 | End-of-day position report totals | Reports | Desktop-standard | VM-A, VM-B |
| TH-27 | Split ticket, percents must total 100 | Splits | Desktop-grid | VM-A, VM-B |
| TH-28 | Settle single ticket, spot price | Settlements | Desktop-grid | VM-A, VM-B |
| TH-29 | Settle 12 tickets, one producer | Settlements | Desktop-grid | VM-A, VM-B |
| TH-30 | Edit settlement line and recalc | Settlements | Desktop-grid | VM-A, VM-B |
| TH-31 | Landlord / tenant split, four shares | Splits | Desktop-grid | VM-A, VM-B |
| TH-32 | Sort and filter settlement grid | Settlements | Desktop-grid | VM-A, VM-B |
| TH-33 | Storage charge, 45 days past free time | Storage | Desktop-grid | VM-A, VM-B |
| TH-34 | Storage ticket converted to sale | Storage | Desktop-grid | VM-A, VM-B |
| TH-35 | Apply tickets to partly filled contract | Contracts | Desktop-grid | VM-A, VM-B |
| TH-36 | Contract price to four decimals | Contracts | Desktop-grid | VM-A, VM-B |
| TH-37 | Roll contract to new delivery month | Contracts | Desktop-grid | VM-A, VM-B |
| TH-38 | Void settlement and check footer totals | Settlements | Desktop-grid | VM-A, VM-B |
| TH-39 | Delayed price contract, set price on part | Contracts | Desktop-grid | VM-A, VM-B |
| TH-40 | Checkoff deductions, soybeans and corn | Settlements | Desktop-grid | VM-A, VM-B |
| GP-01 | Grower login and log out | Login | Web | WEB-1 |
| GP-02 | Password reset link, used and expired | Login | Web | WEB-1 |
| GP-03 | Two growers on one email | Login | Web | WEB-1 |
| GP-04 | Ticket list loads, 500+ tickets | Tickets | Web | WEB-1 |
| GP-05 | Ticket list date filter | Tickets | Web | WEB-1 |
| GP-06 | Ticket detail matches TicketHouse | Tickets | Web | WEB-1 |
| GP-07 | Export tickets to CSV | Tickets | Web | WEB-1 |
| GP-08 | Download settlement statement PDF | Statements | Web | WEB-1 |
| GP-09 | Settlement list by crop year | Statements | Web | WEB-1 |
| GP-10 | Contract list, open and filled | Contracts | Web | WEB-1 |
| GP-11 | Accept cash offer | Contracts | Web | WEB-1 |
| GP-12 | Decline cash offer | Contracts | Web | WEB-1 |
| GP-13 | Set target price with expiry date | Contracts | Web | WEB-1 |
| GP-14 | Text alert opt-in | Alerts | Web | WEB-1 |
| GP-15 | Direct deposit form | Payments | Web | WEB-1 |
| GP-16 | Payment history | Payments | Web | WEB-1 |
| GP-17 | Split view, landlord and tenant | Tickets | Web | WEB-1 |
| GP-18 | Elevator hours and bids page | Bids | Web | WEB-1 |
| GP-19 | Menu and navigation at phone width | Navigation | Web | WEB-1 |

… (1 more rows in the original file)

**Sheet: Bugs in builds**

| Bug | Origin | Test that covers it | Area | Severity | What is wrong | Step that should go red | First build with it | Last build with it | First night | Last night |
|---|---|---|---|---|---|---|---|---|---|---|
| BG-01 | Planted by Tariq | TH-03 | Desktop-standard | High | Re-weigh tare is ignored, net still uses the stored tare | 6 Verify net lb | 4412 | 4415 | 2026-02-24 | 2026-02-27 |
| BG-02 | Planted by Tariq | TH-27 | Desktop-grid | High | Split ticket accepts percents that total 100.01 | 8 Verify 'must total 100' message | 4413 | 4416 | 2026-02-25 | 2026-03-02 |
| BG-03 | Planted by Tariq | GP-02 | Web | High | Expired password reset link still works | 7 Verify 'link expired' page | 4411 | 4414 | 2026-02-23 | 2026-02-26 |
| BG-04 | Planted by Tariq | TH-09 | Desktop-standard | High | Moisture shrink applied to corn at 14.0% | 5 Verify shrink lb | 4415 | 4418 | 2026-02-27 | 2026-03-04 |
| BG-05 | Planted by Tariq | TH-29 | Desktop-grid | High | Net bushels on one settlement line have two digits swapped | 9 Verify line 7 net bu | 4417 | 4420 | 2026-03-03 | 2026-03-06 |
| BG-06 | Planted by Tariq | TH-12 | Desktop-standard | High | Void button missing for the Scale Operator role | 4 Click Void | 4414 | 4417 | 2026-02-26 | 2026-03-03 |
| BG-07 | Planted by Tariq | GP-05 | Web | Medium | Ticket list date filter is off by one day | 6 Verify first ticket date | 4416 | 4419 | 2026-03-02 | 2026-03-05 |
| BG-08 | Planted by Tariq | TH-14 | Desktop-standard | High | Weight can be captured while the scale is still in motion. Comes and goes, depends on timing | 5 Verify capture blocked until stable | 4420 | 4424 | 2026-03-06 | 2026-03-12 |
| BG-09 | Planted by Tariq | TH-31 | Desktop-grid | High | Third and fourth landlord shares not shown in the grid | 7 Verify four share rows | 4421 | 4424 | 2026-03-09 | 2026-03-12 |
| BG-10 | Planted by Tariq | TH-17 | Desktop-standard | Medium | Test weight discount picks the next bracket up at exact values | 8 Verify discount at 54.0 lb | 4422 | 4425 | 2026-03-10 | 2026-03-13 |
| BG-11 | Planted by Tariq | GP-08 | Web | High | 2025 statement link missing from the statements page | 4 Click '2025 Statement' | 4420 | 4423 | 2026-03-06 | 2026-03-11 |
| BG-12 | Planted by Tariq | TH-33 | Desktop-grid | Medium | Storage charge counts from ticket date, not end of free time | 10 Verify storage charge | 4423 | 4426 | 2026-03-11 | 2026-03-16 |
| BG-13 | Planted by Tariq | TH-20 | Desktop-standard | High | Bin transfer lowers the source bin but does not raise the destination | 7 Verify destination balance | 4425 | 4428 | 2026-03-13 | 2026-03-18 |
| BG-14 | Planted by Tariq | TH-35 | Desktop-grid | High | 'Apply to Contract' button missing when contract is partly filled | 6 Click Apply to Contract | 4426 | 4429 | 2026-03-16 | 2026-03-19 |
| BG-15 | Planted by Tariq | TH-22 | Desktop-standard | Low | Print preview drops the second line of remarks | n/a, shows on the rendered page only | 4430 | 4433 | 2026-03-20 | 2026-03-25 |
| BG-16 | Planted by Tariq | GP-11 | Web | High | Safari only: sticky footer covers the Accept button | 5 Tap Accept | 4425 | 4428 | 2026-03-13 | 2026-03-18 |
| BG-17 | Planted by Tariq | TH-36 | Desktop-grid | High | Contract price cut to two decimals in the grid | 6 Verify price | 4428 | 4431 | 2026-03-18 | 2026-03-23 |
| BG-18 | Planted by Tariq | TH-25 | Desktop-standard | Medium | Hold checkbox missing, only Reject is shown | 5 Tick Hold | 4430 | 4433 | 2026-03-20 | 2026-03-25 |
| BG-19 | Planted by Tariq | GP-13 | Web | Medium | Safari only: target price expiry date saves blank | 8 Verify expiry date | 4428 | 4431 | 2026-03-18 | 2026-03-23 |
| BG-20 | Planted by Tariq | TH-38 | Desktop-grid | High | Voided settlement still counted in the footer total | 9 Verify footer total | 4433 | 4436 | 2026-03-25 | 2026-03-30 |
| BG-21 | Planted by Tariq | GP-15 | Web | High | Direct deposit form has no Save button, only Save Draft | 9 Click Save | 4433 | 4436 | 2026-03-25 | 2026-03-30 |
| BG-22 | Planted by Tariq | TH-40 | Desktop-grid | High | Soybean checkoff line missing from deductions | 8 Verify deductions total | 4435 | 4438 | 2026-03-27 | 2026-04-01 |
| BG-23 | Planted by Tariq | GP-17 | Web | High | Split view shows the full ticket to each party, not the share | 6 Verify landlord bu | 4435 | 4438 | 2026-03-27 | 2026-04-01 |
| BG-24 | Planted by Tariq | GP-19 | Web | Medium | Safari only: menu does not open at phone width | 3 Open menu | 4436 | 4439 | 2026-03-30 | 2026-04-02 |
| RB-01 | Real, turned up during pilot | TH-06 | Desktop-standard | Medium | Two scale operators can get the same ticket number | 9 Verify ticket numbers differ | 4427 | 4429 | 2026-03-17 | 2026-03-19 |
| RB-02 | Real, turned up during pilot | GP-09 | Web | Low | Crop year 2024 listed twice in settlement list | 5 Verify crop year list | 4413 | 4415 | 2026-02-25 | 2026-02-27 |

**Sheet: Intended UI changes**

| Change | First build | First night | What changed (on purpose) | Tests that touch it | Corbel scripts fixed before run of | FlaUI / Playwright scripts fixed before run of | Larkwell scripts fixed |
|---|---|---|---|---|---|---|---|
| UI-1 | 4417 | 2026-03-03 | 'Post' button renamed 'Post Ticket' on the ticket form | TH-01, TH-02, TH-04, TH-05, TH-07, TH-08, TH-10, TH-11 | 2026-03-04 | 2026-03-05 | none needed |
| UI-2 | 4421 | 2026-03-09 | Bins menu moved under Inventory | TH-18, TH-19, TH-21, TH-23 | 2026-03-10 | 2026-03-10 | none needed |
| UI-3 | 4426 | 2026-03-16 | Settlement toolbar rebuilt, Recalc and Settle moved into a drop-down | TH-28, TH-30, TH-32, TH-34, TH-37, TH-39 | 2026-03-17 | 2026-03-19 | none needed |
| UI-4 | 4431 | 2026-03-23 | Portal top navigation redesigned | GP-01, GP-03, GP-04, GP-06, GP-07, GP-10 | 2026-03-24 | 2026-03-24 | none needed |

## pilot\_run\_log.csv

[Open the file](inputs/pilot_run_log.csv) · CSV table, 1.0 MB

| run\_id | night\_of | build | tool | machine | config | test\_id | attempt | started | duration\_s | result | failed\_step | message |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 260001 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-01 | 1 | 2026-02-23 22:30:16 | 83.3 | pass |   |   |
| 260002 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-02 | 1 | 2026-02-23 22:31:42 | 118.6 | pass |   |   |
| 260003 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-03 | 1 | 2026-02-23 22:33:43 | 114.0 | pass |   |   |
| 260004 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-04 | 1 | 2026-02-23 22:35:40 | 89.3 | pass |   |   |
| 260005 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-05 | 1 | 2026-02-23 22:37:13 | 110.8 | pass |   |   |
| 260006 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-06 | 1 | 2026-02-23 22:39:08 | 82.2 | pass |   |   |
| 260007 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-07 | 1 | 2026-02-23 22:40:33 | 134.8 | pass |   |   |
| 260008 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-08 | 1 | 2026-02-23 22:42:52 | 78.9 | pass |   |   |
| 260009 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-09 | 1 | 2026-02-23 22:44:14 | 125.4 | pass |   |   |
| 260010 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-10 | 1 | 2026-02-23 22:46:23 | 103.0 | pass |   |   |
| 260011 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-11 | 1 | 2026-02-23 22:48:10 | 77.6 | pass |   |   |
| 260012 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-12 | 1 | 2026-02-23 22:49:31 | 126.1 | pass |   |   |
| 260013 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-13 | 1 | 2026-02-23 22:51:40 | 86.4 | pass |   |   |
| 260014 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-14 | 1 | 2026-02-23 22:53:11 | 101.4 | pass |   |   |
| 260015 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-15 | 1 | 2026-02-23 22:54:57 | 95.8 | pass |   |   |
| 260016 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-16 | 1 | 2026-02-23 22:56:36 | 103.4 | pass |   |   |
| 260017 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-17 | 1 | 2026-02-23 22:58:23 | 143.4 | pass |   |   |
| 260018 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-18 | 1 | 2026-02-23 23:00:49 | 89.5 | pass |   |   |
| 260019 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-19 | 1 | 2026-02-23 23:02:21 | 79.0 | pass |   |   |
| 260020 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-20 | 1 | 2026-02-23 23:03:43 | 83.0 | pass |   |   |
| 260021 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-21 | 1 | 2026-02-23 23:05:10 | 94.4 | pass |   |   |
| 260022 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-22 | 1 | 2026-02-23 23:06:49 | 127.4 | pass |   |   |
| 260023 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-23 | 1 | 2026-02-23 23:09:01 | 131.2 | pass |   |   |
| 260024 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-24 | 1 | 2026-02-23 23:11:16 | 140.0 | pass |   |   |
| 260025 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-25 | 1 | 2026-02-23 23:13:39 | 116.4 | pass |   |   |
| 260026 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-26 | 1 | 2026-02-23 23:15:39 | 95.1 | pass |   |   |
| 260027 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-27 | 1 | 2026-02-23 23:17:16 | 154.8 | pass |   | visual check 0.98 (min 0.80) |
| 260028 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-28 | 1 | 2026-02-23 23:19:55 | 129.0 | pass |   | visual check 0.96 (min 0.80) |
| 260029 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-29 | 1 | 2026-02-23 23:22:06 | 104.8 | pass |   | visual check 0.98 (min 0.80) |
| 260030 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-30 | 1 | 2026-02-23 23:23:53 | 121.1 | pass |   | visual check 0.95 (min 0.80) |
| 260031 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-31 | 1 | 2026-02-23 23:25:57 | 175.9 | pass |   | visual check 0.94 (min 0.80) |
| 260032 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-32 | 1 | 2026-02-23 23:28:56 | 125.2 | pass |   | visual check 0.97 (min 0.80) |
| 260033 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-33 | 1 | 2026-02-23 23:31:05 | 121.3 | pass |   | visual check 0.99 (min 0.80) |
| 260034 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-34 | 1 | 2026-02-23 23:33:09 | 154.1 | pass |   | visual check 0.95 (min 0.80) |
| 260035 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-35 | 1 | 2026-02-23 23:35:46 | 108.2 | pass |   | visual check 0.96 (min 0.80) |
| 260036 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-36 | 1 | 2026-02-23 23:37:38 | 166.2 | pass |   | visual check 0.95 (min 0.80) |
| 260037 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-37 | 1 | 2026-02-23 23:40:28 | 163.7 | pass |   | visual check 0.95 (min 0.80) |
| 260038 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-38 | 1 | 2026-02-23 23:43:17 | 188.0 | pass |   | visual check 0.94 (min 0.80) |
| 260039 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-39 | 1 | 2026-02-23 23:46:28 | 171.1 | pass |   | visual check 0.94 (min 0.80) |
| 260040 | 2026-02-23 | 4411 | Larkwell | VM-A | Win10 100% | TH-40 | 1 | 2026-02-23 23:49:21 | 170.8 | pass |   | visual check 0.97 (min 0.80) |
| 260041 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-01 | 1 | 2026-02-23 23:52:17 | 88.6 | pass |   |   |
| 260042 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-02 | 1 | 2026-02-23 23:53:50 | 124.8 | pass |   |   |
| 260043 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-03 | 1 | 2026-02-23 23:55:57 | 105.2 | pass |   |   |
| 260044 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-04 | 1 | 2026-02-23 23:57:44 | 97.5 | pass |   |   |
| 260045 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-05 | 1 | 2026-02-23 23:59:25 | 140.0 | pass |   |   |
| 260046 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-06 | 1 | 2026-02-24 00:01:49 | 96.2 | pass |   |   |
| 260047 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-07 | 1 | 2026-02-24 00:03:29 | 140.6 | pass |   |   |
| 260048 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-08 | 1 | 2026-02-24 00:05:54 | 78.7 | pass |   |   |
| 260049 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-09 | 1 | 2026-02-24 00:07:16 | 124.0 | pass |   |   |
| 260050 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-10 | 1 | 2026-02-24 00:09:23 | 107.8 | pass |   |   |
| 260051 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-11 | 1 | 2026-02-24 00:11:15 | 84.0 | pass |   |   |
| 260052 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-12 | 1 | 2026-02-24 00:12:43 | 139.6 | pass |   |   |
| 260053 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-13 | 1 | 2026-02-24 00:15:06 | 95.7 | pass |   |   |
| 260054 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-14 | 1 | 2026-02-24 00:16:46 | 121.4 | pass |   |   |
| 260055 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-15 | 1 | 2026-02-24 00:18:50 | 94.5 | pass |   |   |
| 260056 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-16 | 1 | 2026-02-24 00:20:30 | 118.1 | pass |   |   |
| 260057 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-17 | 1 | 2026-02-24 00:22:32 | 147.5 | pass |   |   |
| 260058 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-18 | 1 | 2026-02-24 00:25:03 | 115.8 | pass |   |   |
| 260059 | 2026-02-23 | 4411 | OSS | VM-A | Win10 100% | TH-19 | 1 | 2026-02-24 00:27:03 | 85.5 | pass |   |   |

… (10,554 more rows in the original file)

## pilot\_wrapup\_notes.docx

[Open the file](inputs/pilot_wrapup_notes.docx) · Word document, 38 KB

#### Test tool pilot, wrap-up notes

Josiah Price, Friday April 3, 2026. Last day, so this is everything I know. The run log, register and hours are in the same folder.

##### What we ran

Same 60 regression cases scripted three times: 40 for TicketHouse (26 ordinary forms, 14 on the big settlement grid) and 20 for Grower Portal. Every weeknight from Monday 2/23 to Thursday 4/2, 29 nights, builds 4411 to 4439.

- Larkwell Studio. Recorder, no code. Finds objects first and falls back to pictures of the screen, which is how it handles the grid. If it can't find something it heals to the closest match and carries on.

- Corbel UITest. Object based, scripts are keywords in a table. We had their Extended Controls Pack on the eval key, which is what lets it read cells in the grid.

- FlaUI for the desktop and Playwright for the portal, both free. Logan built the FlaUI side in C#. I did the Playwright scripts and four of the FlaUI ones.

I wrote them in that order: Larkwell first, then Corbel, then Playwright. Expected values are the same in all three.

##### How the nights went

VM-A is Windows 10 at 100% scaling, VM-B is Windows 11 at 125%. Each VM starts at 10:30 pm and goes through Larkwell, then FlaUI, then Corbel. WEB-1 does the portal scripts: Larkwell in Edge and its cloud Safari, Playwright in Edge and WebKit, Corbel in Edge only. The VMs log themselves on at boot. Nothing runs from 2 to 3 am because of the backup.

Larkwell retries a red test up to two more times. That's how it ships and I left it. The last try is what it reports. The other two run once.

Tariq planted 24 bugs, each in four or five nightly builds, then took them out. The register says which test covers each one and which step should go red. We also hit two real bugs on our own and they're in the register too. Four UI changes went in on purpose along the way.

##### Log columns

night_of is the evening the run started, so a 1 am test belongs to the night before. One row per attempt. duration_s includes restoring the baseline database. failed_step and message come straight from the tool. A run_id is one test, one tool, one config, one night.

##### Diary, the bits worth keeping

- Tue 3/3. Post button became Post Ticket. Larkwell healed right through it. Corbel took me an hour and a bit the next day. Logan needed two.

- Thu 3/5. Test SQL Server didn't come back after updates. Tariq got it up around 11:20 pm. Larkwell was first in line and lost the whole night.

- Thu 3/12. Up late, so I remoted into VM-B at about 12:40 to pull the Larkwell heal log, watched a few tests go by, closed the window about ten to one.

- Fri 3/13. Corbel red top to bottom on VM-B. Logged on and ran it again by hand with nothing changed, all good.

- Mon 3/16. New settlement toolbar. Larkwell fine, Corbel an hour, FlaUI broken until Thursday.

- Thu 3/19. Pulled the heal log off VM-B again before bed, same time as last week. Fri 3/20 Corbel red again on VM-B. Re-ran, fine.

- Mon 3/23. Portal navigation redesign. Playwright took half an hour to fix.

- Thu 3/26. Cleared disk space on both VMs around quarter to one. Fri 3/27 Corbel red on both. Asked Albert, he hasn't seen it before and asked for logs. Didn't get to it.

- Mondays I skimmed the Larkwell heal list and accepted the ones for the UI changes.

##### Where it came out

|                                                           | Larkwell | Corbel | FlaUI + Playwright |
|-----------------------------------------------------------|----------|--------|--------------------|
| Runs reported green                                       | 93.0%    | 87.0%  | 87.7%              |
| Planted bugs where the test went red at least once, of 24 | 21       | 20     | 22                 |
| Average seconds per attempt                               | 87       | 150    | 91                 |
| Hours logged, build and upkeep                            | 77.8     | 98.8   | 150.8              |

They all catch about the same. Larkwell is greener, quicker to write and shrugs off UI changes. Corbel reads the grid nicely but had those bad Thursdays. FlaUI needs a programmer. If it was me I'd go Larkwell.

Pilot scripts for all three are in the repo under /pilot. Both vendors left the eval keys running.

## regression\_cases\_2026.2.xlsx

[Open the file](inputs/regression_cases_2026.2.xlsx) · Excel workbook, 23 KB

**Sheet: Regression 2026.2**

| Regression cases for 2026.2. Priority 1 = wrong weight, wrong money or a stopped scale line. 2 = people notice. 3 = nice to have. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Automate column agreed with Tariq 3/27. Pilot test = already scripted in all three tools. |   |   |   |   |   |   |   |   |   |   |
| Case | Module | Title | Platform | On big grid | Priority | Manual minutes | Automate | Why not | Pilot test | Last run for |
| RG-001 | Ticket entry | Inbound ticket, soybeans, weigh-out tare | Desktop | N | 1 | 8 | Y |   | TH-02 | 2025.2 |
| RG-002 | Ticket entry | Post inbound ticket to bin | Desktop | N | 1 | 15 | Y |   | TH-04 | 2025.2 |
| RG-003 | Ticket entry | Copy previous ticket with F6 | Desktop | N | 3 | 15 | Y |   |   | 2025.2 |
| RG-004 | Ticket entry | Ticket number sequence across two scale operators | Desktop | N | 1 | 15 | Y |   | TH-06 | 2025.2 |
| RG-005 | Ticket entry | Inbound ticket, spring wheat, two-axle truck | Desktop | N | 2 | 12 | Y |   |   | 2025.1 |
| RG-006 | Ticket entry | Search by driver name, partial | Desktop | N | 3 | 15 | Y |   |   | 2025.1 |
| RG-007 | Ticket entry | Ticket color flag by commodity | Desktop | N | 3 | 15 | Y |   |   | 2025.1 |
| RG-008 | Ticket entry | Edit open ticket, change commodity before posting | Desktop | N | 1 | 12 | Y |   |   | 2025.2 |
| RG-009 | Ticket entry | Void posted ticket as Scale Operator | Desktop | N | 1 | 12 | Y |   | TH-12 | 2025.2 |
| RG-010 | Ticket entry | Ticket notes over 250 characters | Desktop | N | 3 | 15 | Y |   |   | 2025.1 |
| RG-011 | Ticket entry | Ticket list column widths remembered | Desktop | N | 3 | 8 | Y |   |   | 2025.2 |
| RG-012 | Ticket entry | Edit posted ticket asks for reason and keeps original | Desktop | N | 1 | 15 | Y |   |   | 2025.2 |
| RG-013 | Ticket entry | Exploratory session, new ticket form | Desktop | N | 1 | 12 | N | Exploratory |   | 2025.2 |
| RG-014 | Ticket entry | Look up ticket by truck ID | Desktop | N | 2 | 8 | Y |   | TH-13 | 2025.2 |
| RG-015 | Ticket entry | Outbound ticket, semi, weigh empty then full | Desktop | N | 1 | 10 | Y |   |   | 2025.2 |
| RG-016 | Ticket entry | Re-weigh replaces stored tare on open ticket | Desktop | N | 1 | 15 | Y |   | TH-03 | 2025.2 |
| RG-017 | Ticket entry | Inbound ticket, corn, stored tare | Desktop | N | 1 | 10 | Y |   | TH-01 | 2025.2 |
| RG-018 | Ticket entry | Post outbound ticket to railcar | Desktop | N | 1 | 15 | Y |   | TH-05 | 2025.2 |
| RG-019 | Ticket entry | Hold and Reject flags on inbound ticket | Desktop | N | 1 | 12 | Y |   | TH-25 | 2025.2 |
| RG-020 | Ticket entry | Duplicate truck ID warning | Desktop | N | 2 | 12 | Y |   |   | 2025.2 |
| RG-021 | Ticket entry | Post ticket with remarks, two lines | Desktop | N | 2 | 10 | Y |   | TH-07 | 2025.2 |
| RG-022 | Ticket entry | Open ticket survives TicketHouse restart | Desktop | N | 1 | 15 | Y |   |   | 2025.2 |
| RG-023 | Scale capture | Over-capacity weight 120,000 lb flagged | Desktop | N | 2 | 15 | Y |   |   | 2025.2 |
| RG-024 | Scale capture | Pull serial cable mid-capture | Desktop | N | 1 | 15 | N | Needs a person |   | 2025.2 |
| RG-025 | Scale capture | Indicator power loss and recovery | Desktop | N | 1 | 10 | N | Needs a person |   | 2025.2 |
| RG-026 | Scale capture | Fairbanks FB2550 over Ethernet | Desktop | N | 1 | 8 | N | Needs the indicator on the bench |   | 2025.2 |
| RG-027 | Scale capture | Rice Lake 720i on real serial cable | Desktop | N | 1 | 8 | N | Needs the indicator on the bench |   | 2025.2 |
| RG-028 | Scale capture | Axle scale sum of three | Desktop | N | 2 | 15 | N | Needs the indicator on the bench |   | 2025.2 |
| RG-029 | Scale capture | Indicator capture, Cardinal 225 emulator, stable weight | Desktop | N | 1 | 8 | Y |   |   | 2025.2 |
| RG-030 | Scale capture | USB serial adapter unplugged and moved to new port | Desktop | N | 2 | 12 | N | Needs a person |   | 2025.1 |
| RG-031 | Scale capture | Capture weight from indicator, truck rolling onto deck | Desktop | N | 1 | 12 | Y |   | TH-14 | 2025.2 |
| RG-032 | Scale capture | Remote display board shows weight outdoors | Desktop | N | 3 | 8 | N | Needs the board |   | 2025.2 |
| RG-033 | Scale capture | Switch between inbound and outbound scale | Desktop | N | 3 | 10 | Y |   |   | 2025.2 |
| RG-034 | Scale capture | Remote display mirrors captured weight | Desktop | N | 3 | 10 | Y |   |   | 2025.2 |
| RG-035 | Scale capture | Gross under tare is refused | Desktop | N | 1 | 12 | Y |   |   | 2025.2 |
| RG-036 | Scale capture | Two indicators, two COM ports | Desktop | N | 2 | 12 | N | Needs both indicators |   | 2025.2 |
| RG-037 | Scale capture | Indicator capture, Rice Lake 720i emulator, stable weight | Desktop | N | 1 | 10 | Y |   |   | 2025.2 |
| RG-038 | Scale capture | Indicator clock drift message | Desktop | N | 3 | 15 | N | Needs the indicator on the bench |   | 2025.2 |
| RG-039 | Scale capture | Indicator disconnect shows NO SIGNAL | Desktop | N | 1 | 8 | Y |   | TH-16 | 2025.2 |
| RG-040 | Scale capture | Manual weight entry needs reason code | Desktop | N | 1 | 15 | Y |   | TH-15 | 2025.2 |
| RG-041 | Scale capture | Cardinal 225 on real serial cable | Desktop | N | 1 | 15 | N | Needs the indicator on the bench |   | 2025.2 |
| RG-042 | Grading | Grade sheet easy to read at arm's length | Desktop | N | 3 | 15 | N | Judgment |   | 2025.2 |
| RG-043 | Grading | Moisture meter unplugged | Desktop | N | 2 | 10 | N | Needs the meter |   | 2025.1 |
| RG-044 | Grading | Barley, plump and thin entry | Desktop | N | 3 | 10 | Y |   |   | 2025.2 |
| RG-045 | Grading | Moisture shrink, corn, 14.0 / 15.0 / 15.1 / 18.5% | Desktop | N | 1 | 12 | Y |   | TH-09 | 2025.2 |
| RG-046 | Grading | Sunflowers, oil content entry | Desktop | N | 3 | 15 | Y |   |   | 2025.2 |
| RG-047 | Grading | Canola, dockage entry | Desktop | N | 3 | 10 | Y |   |   | 2025.2 |
| RG-048 | Grading | Test weight discount table, corn 50 to 56 lb | Desktop | N | 1 | 8 | Y |   | TH-17 | 2025.2 |
| RG-049 | Grading | Oats, test weight discount | Desktop | N | 3 | 10 | Y |   |   | 2025.2 |
| RG-050 | Grading | Post ticket, moisture 15.0% and under | Desktop | N | 1 | 15 | Y |   | TH-08 | 2025.2 |
| RG-051 | Grading | Protein premium scale, spring wheat 13.0 to 15.5 | Desktop | N | 1 | 10 | Y |   |   | 2025.2 |
| RG-052 | Grading | Moisture shrink, spring wheat, 13.5 / 14.5% | Desktop | N | 1 | 10 | Y |   |   | 2025.2 |
| RG-053 | Grading | Foreign material deduction, soybeans over 1.0% | Desktop | N | 1 | 15 | Y |   |   | 2025.2 |
| RG-054 | Grading | Post ticket with dockage, spring wheat | Desktop | N | 2 | 12 | Y |   | TH-10 | 2025.2 |
| RG-055 | Grading | Moisture meter reading over USB, GAC 2500 | Desktop | N | 1 | 8 | N | Needs the meter |   | 2025.2 |
| RG-056 | Grading | Damage discount, corn, total over 5.0% | Desktop | N | 2 | 15 | Y |   |   | 2025.1 |
| RG-057 | Grading | Change of discount table applies only from effective date | Desktop | N | 1 | 10 | Y |   |   | 2025.2 |

… (227 more rows in the original file)
