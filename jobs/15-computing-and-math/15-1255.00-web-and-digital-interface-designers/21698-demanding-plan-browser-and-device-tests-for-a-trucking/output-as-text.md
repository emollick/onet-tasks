# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BendLink\_5.0\_test\_plan.xlsx

[Open the file](output/BendLink_5.0_test_plan.xlsx) · Excel workbook, 104 KB

**Sheet: Start here**

| BendLink 5.0 test plan |   |   |
|---|---|---|
| Testing 14 to 29 April 2026. Go / no-go Thursday 30 April, 10 am. Live Tuesday 5 May, 5 am. Plan dated 10 April 2026. Follows WEB-STD-014; where it departs, the reason is on the Browsers and devices tab. |   |   |
| In short |   |   |
|   | Coverage | Browsers carrying 96% of visits are tested. Another 1% (Mac Safari) gets two cases. The remaining 2.5% are not tested. It is not every browser and device. |
|   | Size | 61 test cases, run 238 times: 172 on release candidate 1, 66 on candidate 2, plus 23 hours kept for re-runs. Last release had 412 runs and 24% failed first time. |
|   | Hours | 188.5 hours available, 164 placed, 24 held back in small pieces for slips. One pass of every case on every browser would take about 235 hours, before candidate 2 is checked at all. |
|   | Last year | 22 of last year's 26 production issues would be caught. 4 would not: none of those is a fault in the website. |
|   | Expect to fail | iPhone-format photos (TC-23), photos with no signal on iPhones and iPads as the scope is written (TC-25), and the cab lock delay measured in the yard (TC-08). |
| Part 1. Tabs |   |   |
|   | Browsers and devices | What we test on, how much, and why. Departures from the standard. |
|   | Schedule | Each day: who, which device, which cases, partner switches. |
|   | Run sheet | One line per run, in order, with the exact driver, load, settlement and stand-ins. Results go here. |
|   | Test cases | Steps and expected results. |
|   | Last year's issues | Each production issue and whether this plan would catch it. |
|   | Requirements | Every scope requirement and the cases that cover it. |
|   | Stand-ins | What is in standins.json, and the traffic each one copies. |
|   | Test data | Drivers, loads, settlements and files to set up. |
|   | Hours | Hours planned against hours available, by person and day. |
|   | Open points | Decisions, and jobs to finish before the 14th. |
| Part 2. To run a case |   |   |
| 1 | Find your line | Filter the Run sheet by your name and today. Work down in time order. |
| 2 | Set up the device | 25 minutes, once a day for each device and browser. Clear browser data. Open https://test.bendlink.moccasinbendfreight.com (password from Douglas). Sign in as the driver on the line. Check the browser version is the one on the line. On iPhones and iPads check Settings, Safari: Prevent Cross-Site … |
| 3 | Check the switch | The Schedule shows each partner's switch for that time. It is one switch for the whole site: everyone gets the same. If it is wrong, ask Tyler. Do not change it. |
| 4 | Do the steps | Open the case on the Test cases tab. Use only the driver, load, settlement and stand-ins on your line. Each stand-in answers only for its own load, settlement or date, so people can work side by side. |
| 5 | The desk | Where a case says the desk sends an offer, do it yourself from the dispatch page on any PC. From the yard, phone Evelyn. |
| 6 | Do not press Reset | Reset on the stand-in page clears everyone's calls. Tyler does it at 8:00 and at 12:30. |
| 7 | Say yes or no | Compare with each expected result. Any no is a Fail. Enter Pass, Fail or Blocked the same day. |
| 8 | If it fails | Write it up (10 minutes): device, run number, step, what you saw, a screenshot. Give it a severity. It is run again on the same browser and device after the fix. Before a re-run, ask Tyler to put the load or settlement back to its starting state. |
| Part 3. Partner switches |   |   |
|   | Usual day | Mornings 8:00 to 12:30: PaperTrail and QuickHaul on their sandboxes, RoadPulse on stand-in. Afternoons 12:30 to 5:00: PaperTrail, QuickHaul and DockSlot on stand-in, RoadPulse on the live feed (the yard tractors need it). |
|   | Different days | Tue 14 April, 8:00 to 9:15: all on stand-in while Tyler checks them. Wed 15 to Fri 17: DockSlot on stand-in all day (their sandbox is down). Fri 24: Tyler is out, so everything stays on sandbox and live feed all day; he sets it on Thursday evening. |
|   | Pay | The QuickHaul panel always loads from QuickHaul, and only on the building B line. No Pay case can run on a remote phone, on mobile data or in the yard. |
| Part 4. Severity (used for go / no-go) |   |   |
|   | S1 | Stops a load, a check-in or a payment, pays twice, loses a driver's photos, or leaves the cab screen usable while moving. |
|   | S2 | The job can be done only by a workaround, or a contract requirement is not met. |
|   | S3 | Wrong or awkward, but the job gets done. |
|   | S4 | Cosmetic. |
|   | Go / no-go rule | No open S1 or S2 on any Level 1 line (standard, section 5). Cab tablets and both dock terminal versions are Level 1 in this plan, so they count. Open items elsewhere are listed for Carl. |
|   | Note | The standard uses severity 1 and 2 without defining them. These are working definitions. |

**Sheet: Browsers and devices**

| Browsers and devices |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Q1 2026 traffic export, all sections together, less our own uptime monitor. Level by the standard: 1 is 5% or more, 2 is 2% to under 5%, 3 is under 2%. |   |   |   |   |   |   |   |   |   |
| Browser and device | What the export hides | Visits, Q1 | Share | Level by the table | Level in this plan | Tested on | First runs | Hours planned | Why |
| Edge, Windows PCs | Staff and shippers. Shown as Windows 10 for 10 and 11 alike; we test on 11. | 105300 | 0.3379 | 1 | 1 | L-10 | 15 | 16.1 | No change. Cases where Chrome must give the same result are shared between the two. |
| Safari, iPhone, iOS 26 | Export shows iOS 18.6 for these. Safari version 26 gives them away. | 56200 | 0.1804 | 1 | 1 | L-01, L-02 from 23 Apr, remote | 43 | 28.9 | No change. |
| Chrome, Android phones | Export shows Android 10, model K, for every phone. The register says mostly Android 12 to 16. | 44500 | 0.1428 | 1 | 1 | L-05, remote A14, Moto G, Pixel 6 | 39 | 24.7 | No change. Three remote phones added to reach older Android and small screens. |
| Chrome, Windows PCs | As Edge. | 41300 | 0.1325 | 1 | 1 | L-10 | 15 | 9.5 | No change. |
| Samsung Internet, Android phones |   | 14700 | 0.0472 | 2 | 2 | L-04 | 11 | 6.4 | No change. Cases decided by our server are not repeated here, except the double-payment ones. |
| Safari, company iPads | Export calls them Macs. Touch points of 5 show they are iPads. 214 in service. | 8850 | 0.0284 | 2 | 2 | L-03 | 13 | 6.2 | No change. |
| Chrome, iPhone | Same engine as Safari underneath; only the outer app differs. | 6900 | 0.0221 | 2 | 2 | L-01 | 4 | 2.3 | Lowered: sign-in, photo and pay only, not every priority A case. Safari on the same phone covers the rest. |
| Cab shell, Tab Active5 | 486 tractors. Tablets stay open for days, so one visit can be a week of use. | 6100 | 0.0196 | 3 | 1 | L-07; yard tractor 23 Apr | 13 | 11.6 | Raised from 3. Share of visits hides 43% of the trucks. |
| Safari, iPhone, iOS 18 | 61 of 874 drivers on the stipend. Oldest iPhone system in use. | 5200 | 0.0167 | 3 | 2 | L-02 to 22 Apr, remote | 12 | 6.5 | Raised from 3. Priority A cases that the phone can change. |
| Cab shell, Tab Active3 | 402 tractors. Browser engine stuck at 126. | 4650 | 0.0149 | 3 | 1 | L-08 | 11 | 6 | Raised from 3. 36% of the trucks. Not tested moving. |
| Conasauga dock terminals, Firefox ESR 128 | 46 terminals today; 8 at Chatsworth still on 128 at go-live. | 3420 | 0.011 | 3 | 1 | L-12 to 22 Apr; L-10 set up the same way | 15 | 11 | Raised from 3. Contract D.3: full working order on every terminal. |
| Cab shell, TrailMate CT8 | 231 tractors. Browser engine 95, from 2021, never updated. Smallest cab screen. | 2890 | 0.0093 | 3 | 1 | L-09; yard tractor 16 Apr | 18 | 16.1 | Raised from 3. 21% of the trucks, and the likeliest to break. |
| Safari, Mac | Shippers only. | 3700 | 0.0119 | 3 | 3 | L-11 | 2 | 0.9 | Two cases added beyond the standard: book an appointment, keep the list's place. |
| Chrome, Mac | Shippers only. | 3300 | 0.0106 | 3 | 3 | Not tested | 0 | 0 | Windows Chrome and Mac Safari are the nearest cover. |
| Firefox, desktop (not terminals) | Versions 146 to 149. | 3300 | 0.0106 | 3 | 3 | Not tested | 0 | 0 | The dock page on Firefox 140 is the nearest cover. |
| Firefox, Android |   | 610 | 0.002 | 3 | 3 | Not tested | 0 | 0 | No cover. |
| Facebook app, iPhone | Opens our link inside Facebook. | 420 | 0.0013 | 3 | 3 | Not tested | 0 | 0 | Safari is the nearest cover. Pay may not work there. |
| Chrome 109 on Windows 7 and Android 8 |   | 250 | 0.0008 | 3 | 3 | Not tested | 0 | 0 | No cover. These no longer get updates. |
| Total |   | 311590 | 1 |   |   |   |   |   |   |
| Left out: uptime monitor | Chrome 138 on Linux. One user, one visit a minute, day and night, all quarter. | 129600 |   |   |   | Not tested |   |   | Counted in, it would be 29% of all visits and a Level 1 browser. |
| Added: dock terminals, Firefox ESR 140 | No traffic yet. 38 of 46 terminals move to it on Sat 25 April. | 0 |   |   | 1 | L-10 set up the same way; L-12 from 23 Apr | 22 | 15.5 | What Dalton 1, Dalton 2 and Calhoun will be running on 5 May. Contract D.3. |
| Added: Chrome Beta 148, phone and PC | Version 148 comes out on go-live morning. | 0 |   |   | - | L-05, L-10 | 5 | 2.3 | A look ahead only. Does not count for go / no-go. |
| First runs counts runs on both candidates, not re-runs of failures. Hours include setting up, write-ups and time kept for re-runs. Hours for yard days count both people in the truck. |   |   |   |   |   |   |   |   |   |
| Where the plan departs from the standard |   |   |   |   |   |   |   |   |   |
| The table is applied to a cleaned export | The export counts our monitor, calls iPads Macs, calls every Android phone Android 10, and calls iOS 26 iOS 18.6. Read as printed, it would put the monitor in Level 1 and leave every tablet in the cab untested. |   |   |   |   |   |   |   |   |
| Cab tablets, dock terminals and iOS 18 are raised | By visits each is under 2%. By trucks, contract and drivers they are not. |   |   |   |   |   |   |   |   |
| Level 1 does not run every case on every device | Where our server decides the answer (marked server on the Test cases tab), the case runs on one to three devices. Edge and Chrome on Windows share a browser engine, so some priority B cases run on one of them only. The same applies between the two main phones. |   |   |   |   |   |   |   |   |
| Level 2 leaves out server-decided cases | Except the two double-payment cases on Samsung Internet and one on the iPad. |   |   |   |   |   |   |   |   |
| Chrome for iPhone runs three cases | Apple makes every iPhone browser use Safari's engine. |   |   |   |   |   |   |   |   |
| L-06 Moto G is out for repair | A remote Moto G 2023 stands in for the layout check. |   |   |   |   |   |   |   |   |
| L-02 changes system part way | It starts on iOS 18.7. After its last re-run on 22 April it goes to iOS 26, because 11 times as many visits come from that screen size on iOS 26 as on iOS 18. It cannot go back. |   |   |   |   |   |   |   |   |
| L-12 changes Firefox part way | On 128 until its re-runs are done on 22 April, then 140. It cannot go back. Re-runs on 140 after it leaves on the 24th use L-10 set up as a terminal. |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Schedule, day by day |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One person works one device at a time; a device is with one person at a time. Start times are proposed. Minutes: set-up 25 per device and browser per day; write-ups 10 minutes for the 24% of runs expected to fail. |   |   |   |   |   |   |   |   |   |   |   |
| Tue 14 Apr   \|   Release candidate 1 |   |   |   |   |   |   |   |   |   |   |   |
| Testing opens. Release candidate 1 on the site since Monday night. DockSlot sandbox up today, then down until Monday. |   |   |   |   |   |   |   |   |   |   |   |
| Switches.  08:00 to 09:15: RoadPulse stand-in, PaperTrail stand-in, QuickHaul stand-in, DockSlot stand-in<br>09:15 to 12:30: RoadPulse stand-in, PaperTrail sandbox, QuickHaul sandbox, DockSlot sandbox<br>12:30 to 17:00: RoadPulse live feed, PaperTrail stand-in, QuickHaul stand-in, DockSlot stand-in |   |   |   |   |   |   |   |   |   |   |   |
| Start | End | Who | Device | Browser | What | Set-up | Runs | Write-ups | Re-runs, other | Total |   |
| 09:20 | 10:40 | Kai Simpson | L-01 | iPhone 16, Safari (iOS 26.3) | TC-01 Driver signs in with the texted code<br>TC-31 Move a settlement to the pay card<br>TC-22 Photograph a delivery paper | 25 | 48 | 7 | 0 | 80 | Tue 14 Apr |
| 08:00 | 09:10 | Tyler Schmidt | L-10 | Windows PC, Edge 147 | Stand-in check: load standins.json, press or call one of each kind, confirm the test server reaches the QuickHaul sandbox, set five dock appointments (45 min) | 25 | 0 | 0 | 45 | 70 | Tue 14 Apr |
| 09:15 | 11:24 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-01 Driver signs in with the texted code<br>TC-13 Offers: order, countdown, zero<br>TC-16 Check in by phone location, Jersey Pike<br>TC-22 Photograph a delivery paper<br>TC-31 Move a settlement to the pay card<br>TC-32 When Transfer must not be offered | 25 | 90 | 14 | 0 | 129 | Tue 14 Apr |
| 13:00 | 14:32 | Tyler Schmidt | L-01 | iPhone 16, Safari (iOS 26.3) | TC-36 No answer from QuickHaul, but the money moved<br>TC-34 Declined: daily limit, and a reason not in the guide<br>TC-37 No answer from QuickHaul and no money moved | 25 | 60 | 7 | 0 | 92 | Tue 14 Apr |
| 09:15 | 12:05 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-01 Driver signs in with the texted code<br>TC-06 Menu changes with the width<br>TC-16 Check in by phone location, Jersey Pike<br>TC-19 Check in by hand, keyboard open<br>TC-20 Signature by finger, both ways up<br>TC-22 Photograph a delivery paper<br>TC-31 Move a settlement to the pay … | 25 | 126 | 19 | 0 | 170 | Tue 14 Apr |
| 08:00 | 08:06 | John Bradley | L-07 | Tab Active5, cab shell | TC-11 Seven days without a restart | 0 | 6 | 0 | 0 | 6 | Tue 14 Apr |
| 08:06 | 08:12 | John Bradley | L-08 | Tab Active3, cab shell | TC-11 Seven days without a restart | 0 | 6 | 0 | 0 | 6 | Tue 14 Apr |
| 08:12 | 09:56 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-11 Seven days without a restart<br>TC-05 Cab tablet opens with no sign-in<br>TC-07 Cab screen locks above 5 mph (stand-in)<br>TC-12 Cab screens fit, with Accept in reach | 25 | 72 | 7 | 0 | 104 | Tue 14 Apr |
| 10:06 | 12:06 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-18 Cab tablet checks in by tractor position<br>TC-15 Trip longer than the drive time left<br>TC-20 Signature by finger, both ways up<br>TC-22 Photograph a delivery paper<br>TC-25 Photos taken with no signal<br>TC-13 Offers: order, countdown, zero | 0 | 106 | 14 | 0 | 120 | Tue 14 Apr |
| 09:15 | 10:44 | David Nelson | L-10 | Windows PC, Edge 147 | TC-43 Find times, book, change<br>TC-40 Shipment list keeps its place<br>TC-47 Bill of lading prints on one page<br>TC-48 Proof of delivery PDF, list as CSV | 25 | 54 | 10 | 0 | 89 | Tue 14 Apr |
| 10:50 | 12:07 | Evelyn Walker | L-10 | Windows PC, Chrome 147 | TC-41 Filtering the shipment list with a screen reader<br>TC-57 Zoom and colour contrast | 25 | 47 | 5 | 0 | 77 | Tue 14 Apr |
| 13:00 | 14:35 | Evelyn Walker | L-05 | Pixel 7a, Chrome 147 | TC-54 Driver pages in Spanish<br>TC-55 Driver pages with the phone's screen reader | 25 | 65 | 5 | 0 | 95 | Tue 14 Apr |
| Wed 15 Apr   \|   Release candidate 1 |   |   |   |   |   |   |   |   |   |   |   |
| Dock terminal L-12 arrives in the morning. DockSlot sandbox down. |   |   |   |   |   |   |   |   |   |   |   |
| Switches.  08:00 to 12:30: RoadPulse stand-in, PaperTrail sandbox, QuickHaul sandbox, DockSlot stand-in<br>12:30 to 17:00: RoadPulse live feed, PaperTrail stand-in, QuickHaul stand-in, DockSlot stand-in |   |   |   |   |   |   |   |   |   |   |   |
| Start | End | Who | Device | Browser | What | Set-up | Runs | Write-ups | Re-runs, other | Total |   |
| 08:00 | 09:20 | Kai Simpson | L-01 | iPhone 16, Chrome for iPhone | TC-01 Driver signs in with the texted code<br>TC-22 Photograph a delivery paper<br>TC-31 Move a settlement to the pay card | 25 | 48 | 7 | 0 | 80 | Wed 15 Apr |
| 08:00 | 10:36 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-01 Driver signs in with the texted code<br>TC-16 Check in by phone location, Jersey Pike<br>TC-19 Check in by hand, keyboard open<br>TC-20 Signature by finger, both ways up<br>TC-22 Photograph a delivery paper<br>TC-25 Photos taken with no signal<br>TC-31 Move a settlement to the pay card | 25 | 114 | 17 | 0 | 156 | Wed 15 Apr |
| 12:45 | 15:14 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-21 Detention starts at two hours<br>TC-36 No answer from QuickHaul, but the money moved<br>TC-27 PaperTrail messages out of order and repeated<br>TC-29 Each reason for a retake, in plain words<br>TC-38 Transfer pressed twice | 25 | 112 | 12 | 0 | 149 | Wed 15 Apr |
| 08:00 | 10:50 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-01 Driver signs in with the texted code<br>TC-13 Offers: order, countdown, zero<br>TC-16 Check in by phone location, Jersey Pike<br>TC-19 Check in by hand, keyboard open<br>TC-20 Signature by finger, both ways up<br>TC-22 Photograph a delivery paper<br>TC-25 Photos taken with no signal<br>TC-31 … | 25 | 126 | 19 | 0 | 170 | Wed 15 Apr |
| 08:00 | 11:02 | John Bradley | L-08 | Tab Active3, cab shell | TC-05 Cab tablet opens with no sign-in<br>TC-07 Cab screen locks above 5 mph (stand-in)<br>TC-12 Cab screens fit, with Accept in reach<br>TC-18 Cab tablet checks in by tractor position<br>TC-20 Signature by finger, both ways up<br>TC-22 Photograph a delivery paper<br>TC-25 Photos taken with no … | 25 | 140 | 17 | 0 | 182 | Wed 15 Apr |
| 11:10 | 11:16 | John Bradley | L-09 | TrailMate CT8, cab shell | Seven-day test: daily look at L-07, L-08, L-09 (TC-11) (6 min) | 0 | 0 | 0 | 6 | 6 | Wed 15 Apr |
| 10:30 | 12:29 | David Nelson | L-12 | Dock terminal, Firefox ESR 128 | TC-49 Dock page fits with five appointments<br>TC-50 Scan a load number<br>TC-43 Find times, book, change<br>TC-44 Someone else takes the slot<br>TC-46 DockSlot is busy | 25 | 82 | 12 | 0 | 119 | Wed 15 Apr |
| 08:00 | 09:02 | Evelyn Walker | L-10 | PC set up as dock terminal, Firefox ESR 128 | TC-52 Dock page with a screen reader | 25 | 35 | 2 | 0 | 62 | Wed 15 Apr |
| 09:30 | 11:01 | Evelyn Walker | L-01 | iPhone 16, Safari (iOS 26.3) | TC-55 Driver pages with the phone's screen reader<br>TC-04 Signed out in another tab<br>TC-30 Settlements for 12 months, each as a PDF | 25 | 59 | 7 | 0 | 91 | Wed 15 Apr |
| Thu 16 Apr   \|   Release candidate 1 |   |   |   |   |   |   |   |   |   |   |   |
| Yard slot 1 to 4 pm, tractor with CT8. DockSlot sandbox down. |   |   |   |   |   |   |   |   |   |   |   |
| Switches.  08:00 to 12:30: RoadPulse stand-in, PaperTrail sandbox, QuickHaul sandbox, DockSlot stand-in<br>12:30 to 17:00: RoadPulse live feed, PaperTrail stand-in, QuickHaul stand-in, DockSlot stand-in |   |   |   |   |   |   |   |   |   |   |   |
| Start | End | Who | Device | Browser | What | Set-up | Runs | Write-ups | Re-runs, other | Total |   |
| 08:00 | 09:00 | Kai Simpson | Remote | iPhone 14, Safari (iOS 26) | TC-17 Check in at a Central stop<br>TC-58 First page on 4G | 25 | 30 | 5 | 0 | 60 | Thu 16 Apr |
| 08:00 | 10:15 | Tyler Schmidt | L-10 | Windows PC, Edge 147 | TC-42 Map: speed, age and missing positions<br>TC-44 Someone else takes the slot<br>TC-45 DockSlot is down<br>TC-46 DockSlot is busy<br>TC-31 Move a settlement to the pay card | 25 | 98 | 12 | 0 | 135 | Thu 16 Apr |
| 13:00 | 15:47 | Tyler Schmidt | Yard tractor | CT8 fitted in tractor | Passenger: works the tablet and writes the times while John drives (167 min) | 0 | 0 | 0 | 167 | 167 | Thu 16 Apr |
| 08:00 | 09:41 | Tunde Rios | L-01 | iPhone 16, Safari (iOS 26.3) | TC-16 Check in by phone location, Jersey Pike<br>TC-19 Check in by hand, keyboard open<br>TC-20 Signature by finger, both ways up<br>TC-25 Photos taken with no signal | 25 | 66 | 10 | 0 | 101 | Thu 16 Apr |
| 13:00 | 14:07 | Tunde Rios | L-01 | iPhone 16, Safari (iOS 26.3) | TC-23 iPhone-format photo picked from the phone (HEIC)<br>TC-38 Transfer pressed twice<br>TC-27 PaperTrail messages out of order and repeated | 0 | 60 | 7 | 0 | 67 | Thu 16 Apr |
| 08:00 | 08:57 | John Bradley | L-07 | Tab Active5, cab shell | Seven-day test: daily look at L-07, L-08, L-09 (TC-11) (6 min)<br>TC-12 Cab screens fit, with Accept in reach | 25 | 24 | 2 | 6 | 57 | Thu 16 Apr |
| 13:00 | 15:47 | John Bradley | Yard tractor | CT8 fitted in tractor | TC-08 Moving truck: screen locks at speed<br>TC-09 Moving truck: slow roll does not lock<br>TC-10 Moving truck: offer arrives while driving, then check in | 25 | 135 | 7 | 0 | 167 | Thu 16 Apr |
| 10:00 | 11:45 | David Nelson | L-12 | Dock terminal, Firefox ESR 128 | TC-45 DockSlot is down<br>TC-47 Bill of lading prints on one page<br>TC-51 Dock page by keyboard alone | 25 | 73 | 7 | 0 | 105 | Thu 16 Apr |
| 10:20 | 11:22 | Evelyn Walker | L-10 | PC set up as dock terminal, Firefox ESR 140 | TC-52 Dock page with a screen reader | 25 | 35 | 2 | 0 | 62 | Thu 16 Apr |
| 13:00 | 14:42 | Evelyn Walker | L-02 | iPhone SE, Safari (iOS 18.7) | TC-39 Spanish on the smallest iPhone<br>TC-23 iPhone-format photo picked from the phone (HEIC)<br>TC-34 Declined: daily limit, and a reason not in the guide | 25 | 70 | 7 | 0 | 102 | Thu 16 Apr |
| Fri 17 Apr   \|   Release candidate 1 |   |   |   |   |   |   |   |   |   |   |   |
| DockSlot sandbox down. Dock page: both Firefox versions run by today, except the cases marked Monday. |   |   |   |   |   |   |   |   |   |   |   |
| Switches.  08:00 to 12:30: RoadPulse stand-in, PaperTrail sandbox, QuickHaul sandbox, DockSlot stand-in<br>12:30 to 17:00: RoadPulse live feed, PaperTrail stand-in, QuickHaul stand-in, DockSlot stand-in |   |   |   |   |   |   |   |   |   |   |   |
| Start | End | Who | Device | Browser | What | Set-up | Runs | Write-ups | Re-runs, other | Total |   |
| 08:00 | 09:00 | Kai Simpson | Remote | Galaxy A14, Chrome (Android 14) | TC-17 Check in at a Central stop<br>TC-58 First page on 4G | 25 | 30 | 5 | 0 | 60 | Fri 17 Apr |
| 08:00 | 10:11 | Tyler Schmidt | L-10 | Windows PC, Chrome 147 | TC-31 Move a settlement to the pay card<br>TC-42 Map: speed, age and missing positions<br>TC-43 Find times, book, change<br>TC-40 Shipment list keeps its place<br>TC-47 Bill of lading prints on one page<br>TC-48 Proof of delivery PDF, list as CSV | 25 | 92 | 14 | 0 | 131 | Fri 17 Apr |
| 12:45 | 13:52 | Tyler Schmidt | L-10 | Windows PC, Chrome 147 | TC-44 Someone else takes the slot<br>TC-45 DockSlot is down<br>TC-46 DockSlot is busy | 0 | 60 | 7 | 0 | 67 | Fri 17 Apr |
| 14:00 | 15:52 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-28 PaperTrail slow, or never finishes<br>TC-37 No answer from QuickHaul and no money moved<br>TC-35 Declined: the other four reasons | 25 | 80 | 7 | 0 | 112 | Fri 17 Apr |
| 16:00 | 16:06 | Tyler Schmidt | L-09 | TrailMate CT8, cab shell | Seven-day test: daily look at L-07, L-08, L-09 (TC-11) (6 min) | 0 | 0 | 0 | 6 | 6 | Fri 17 Apr |
| 08:00 | 09:47 | Tunde Rios | L-01 | iPhone 16, Safari (iOS 26.3) | TC-13 Offers: order, countdown, zero<br>TC-24 File types and limits<br>TC-59 Driver screens, general look<br>TC-32 When Transfer must not be offered | 25 | 72 | 10 | 0 | 107 | Fri 17 Apr |
| 10:00 | 10:57 | Tunde Rios | Remote | Moto G 2023, Chrome (Android 13) | TC-59 Driver screens, general look | 25 | 30 | 2 | 0 | 57 | Fri 17 Apr |
| 10:20 | 12:17 | David Nelson | L-10 | PC set up as dock terminal, Firefox ESR 140 | TC-49 Dock page fits with five appointments<br>TC-50 Scan a load number<br>TC-43 Find times, book, change<br>TC-44 Someone else takes the slot<br>TC-47 Bill of lading prints on one page | 25 | 80 | 12 | 0 | 117 | Fri 17 Apr |
| 08:00 | 11:00 | Evelyn Walker | L-05 | Pixel 7a, Chrome 147 | TC-19 Check in by hand, keyboard open<br>TC-20 Signature by finger, both ways up<br>TC-25 Photos taken with no signal<br>TC-04 Signed out in another tab<br>TC-59 Driver screens, general look<br>TC-24 File types and limits<br>TC-02 Wrong, late and unknown sign-in details | 25 | 138 | 17 | 0 | 180 | Fri 17 Apr |
| Mon 20 Apr   \|   Release candidate 1 |   |   |   |   |   |   |   |   |   |   |   |
| DockSlot sandbox back. Last dock page cases for the Conasauga record. Evelyn out 20 to 22. |   |   |   |   |   |   |   |   |   |   |   |

… (111 more rows in the original file)

**Sheet: Run sheet**

| Run sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per run. Fill in the orange columns the same day. Re-runs of failures: copy the line to the bottom and keep the run number with an R, for example R-012R. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Day | Start | Who | Device | Browser | Case | Title | Driver or user | Load | Settlement | Stand-ins | Dock and date, or note | Partner switch | Minutes | Result |
| R-001 | Tue 14 Apr | 08:00 | John Bradley | L-07 | Tab Active5, cab shell | TC-11 | Seven days without a restart | D90011 |   |   |   | Start of seven days; daily look on the Schedule | RoadPulse: any setting | 6 |   |
| R-002 | Tue 14 Apr | 08:06 | John Bradley | L-08 | Tab Active3, cab shell | TC-11 | Seven days without a restart | D90012 |   |   |   | Start of seven days; daily look on the Schedule | RoadPulse: any setting | 6 |   |
| R-003 | Tue 14 Apr | 08:37 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-11 | Seven days without a restart | D90013 |   |   |   | Start of seven days; daily look on the Schedule | RoadPulse: any setting | 6 |   |
| R-004 | Tue 14 Apr | 08:43 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-05 | Cab tablet opens with no sign-in | D90013 |   |   |   |   | RoadPulse: any setting | 12 |   |
| R-005 | Tue 14 Apr | 08:55 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-07 | Cab screen locks above 5 mph (stand-in) | D90013 |   |   | RP-003 |   | RoadPulse: stand-in | 30 |   |
| R-006 | Tue 14 Apr | 09:25 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-12 | Cab screens fit, with Accept in reach | D90013 | L900026 |   |   |   | RoadPulse: any setting | 24 |   |
| R-007 | Tue 14 Apr | 09:40 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-01 | Driver signs in with the texted code | D90002 |   |   |   |   | None | 12 |   |
| R-008 | Tue 14 Apr | 09:40 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-01 | Driver signs in with the texted code | D90005 |   |   |   |   | None | 12 |   |
| R-009 | Tue 14 Apr | 09:40 | David Nelson | L-10 | Windows PC, Edge 147 | TC-43 | Find times, book, change | Test shipper | L900058 |   |   | TST-DOCK2, Thu 30 Apr | DockSlot: sandbox | 12 |   |
| R-010 | Tue 14 Apr | 09:45 | Kai Simpson | L-01 | iPhone 16, Safari (iOS 26.3) | TC-01 | Driver signs in with the texted code | D90001 |   |   |   |   | None | 12 |   |
| R-011 | Tue 14 Apr | 09:52 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-13 | Offers: order, countdown, zero | D90002 | L900021 (3 min), L900022 (10 min) |   |   |   | None | 12 |   |
| R-012 | Tue 14 Apr | 09:52 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-06 | Menu changes with the width | D90005 |   |   |   |   | None | 12 |   |
| R-013 | Tue 14 Apr | 09:52 | David Nelson | L-10 | Windows PC, Edge 147 | TC-40 | Shipment list keeps its place | Test shipper |   |   |   |   | None | 12 |   |
| R-014 | Tue 14 Apr | 09:57 | Kai Simpson | L-01 | iPhone 16, Safari (iOS 26.3) | TC-31 | Move a settlement to the pay card | D90001 |   | ST-900001 \$842.50 |   |   | QuickHaul Pay: sandbox | 18 |   |
| R-015 | Tue 14 Apr | 10:04 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-16 | Check in by phone location, Jersey Pike | D90002 | L900002 |   |   |   | None | 18 |   |
| R-016 | Tue 14 Apr | 10:04 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-16 | Check in by phone location, Jersey Pike | D90005 | L900005 |   |   |   | None | 18 |   |
| R-017 | Tue 14 Apr | 10:04 | David Nelson | L-10 | Windows PC, Edge 147 | TC-47 | Bill of lading prints on one page | Test shipper | L900053 |   |   |   | None | 18 |   |
| R-018 | Tue 14 Apr | 10:06 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-18 | Cab tablet checks in by tractor position | D90013 | L900009 |   | RP-008 to RP-009 | No position first, then At TST-DOCK2 | RoadPulse: stand-in | 20 |   |
| R-019 | Tue 14 Apr | 10:15 | Kai Simpson | L-01 | iPhone 16, Safari (iOS 26.3) | TC-22 | Photograph a delivery paper | D90001 | L900001 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-020 | Tue 14 Apr | 10:22 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-22 | Photograph a delivery paper | D90002 | L900002 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-021 | Tue 14 Apr | 10:22 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-19 | Check in by hand, keyboard open | D90005 | L900005 |   |   |   | None | 12 |   |
| R-022 | Tue 14 Apr | 10:22 | David Nelson | L-10 | Windows PC, Edge 147 | TC-48 | Proof of delivery PDF, list as CSV | Test shipper | L900054 |   |   |   | None | 12 |   |
| R-023 | Tue 14 Apr | 10:26 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-15 | Trip longer than the drive time left | D90013 | L900033 |   | RP-010 |   | RoadPulse: stand-in | 20 |   |
| R-024 | Tue 14 Apr | 10:34 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-20 | Signature by finger, both ways up | D90005 | L900005 |   |   |   | None | 18 |   |
| R-025 | Tue 14 Apr | 10:40 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-31 | Move a settlement to the pay card | D90002 |   | ST-900002 \$1,128.75 |   |   | QuickHaul Pay: sandbox | 18 |   |
| R-026 | Tue 14 Apr | 10:46 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-20 | Signature by finger, both ways up | D90013 | L900009 |   |   |   | None | 18 |   |
| R-027 | Tue 14 Apr | 10:52 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-22 | Photograph a delivery paper | D90005 | L900005 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-028 | Tue 14 Apr | 10:58 | Tyler Schmidt | L-05 | Pixel 7a, Chrome 147 | TC-32 | When Transfer must not be offered | D90002 |   | ST-900010 \$1,550.00 |   |   | QuickHaul Pay: any setting | 12 |   |
| R-029 | Tue 14 Apr | 11:04 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-22 | Photograph a delivery paper | D90013 | L900009 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-030 | Tue 14 Apr | 11:10 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-31 | Move a settlement to the pay card | D90005 |   | ST-900005 \$735.15 |   |   | QuickHaul Pay: sandbox | 18 |   |
| R-031 | Tue 14 Apr | 11:15 | Evelyn Walker | L-10 | Windows PC, Chrome 147 | TC-41 | Filtering the shipment list with a screen reader | Test shipper |   |   |   |   | None | 35 |   |
| R-032 | Tue 14 Apr | 11:22 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-25 | Photos taken with no signal | D90013 | L900009 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-033 | Tue 14 Apr | 11:28 | Tunde Rios | L-03 | iPad 10th gen, Safari | TC-26 | Photos waiting ten days on an iPad | D90005 | L900005 |   |   | Start today. Finish Fri 24 April | PaperTrail: sandbox | 18 |   |
| R-034 | Tue 14 Apr | 11:40 | John Bradley | L-09 | TrailMate CT8, cab shell | TC-13 | Offers: order, countdown, zero | D90013 | L900025 (3 min), L900026 (10 min) |   |   |   | None | 12 |   |
| R-035 | Tue 14 Apr | 11:50 | Evelyn Walker | L-10 | Windows PC, Chrome 147 | TC-57 | Zoom and colour contrast | Test shipper |   |   |   |   | None | 12 |   |
| R-036 | Tue 14 Apr | 13:25 | Tyler Schmidt | L-01 | iPhone 16, Safari (iOS 26.3) | TC-36 | No answer from QuickHaul, but the money moved | D90001 |   | ST-900024 \$982.30 | QH-011 to QH-013 |   | QuickHaul Pay: stand-in | 20 |   |
| R-037 | Tue 14 Apr | 13:25 | Evelyn Walker | L-05 | Pixel 7a, Chrome 147 | TC-54 | Driver pages in Spanish | D90002 |   |   |   |   | None | 30 |   |
| R-038 | Tue 14 Apr | 13:45 | Tyler Schmidt | L-01 | iPhone 16, Safari (iOS 26.3) | TC-34 | Declined: daily limit, and a reason not in the guide | D90001 |   | ST-900014 \$451.20, ST-900015 \$1,183.60 | QH-001 to QH-002 |   | QuickHaul Pay: stand-in | 20 |   |
| R-039 | Tue 14 Apr | 13:55 | Evelyn Walker | L-05 | Pixel 7a, Chrome 147 | TC-55 | Driver pages with the phone's screen reader | D90002 | L900002 |   |   |   | None | 35 |   |
| R-040 | Tue 14 Apr | 14:05 | Tyler Schmidt | L-01 | iPhone 16, Safari (iOS 26.3) | TC-37 | No answer from QuickHaul and no money moved | D90001 |   | ST-900028 \$809.45 | QH-023 to QH-025 |   | QuickHaul Pay: stand-in | 20 |   |
| R-041 | Wed 15 Apr | 08:25 | Kai Simpson | L-01 | iPhone 16, Chrome for iPhone | TC-01 | Driver signs in with the texted code | D90006 |   |   |   |   | None | 12 |   |
| R-042 | Wed 15 Apr | 08:25 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-01 | Driver signs in with the texted code | D90003 |   |   |   |   | None | 12 |   |
| R-043 | Wed 15 Apr | 08:25 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-01 | Driver signs in with the texted code | D90004 |   |   |   |   | None | 12 |   |
| R-044 | Wed 15 Apr | 08:25 | John Bradley | L-08 | Tab Active3, cab shell | TC-05 | Cab tablet opens with no sign-in | D90012 |   |   |   |   | RoadPulse: any setting | 12 |   |
| R-045 | Wed 15 Apr | 08:25 | Evelyn Walker | L-10 | PC set up as dock terminal, Firefox ESR 128 | TC-52 | Dock page with a screen reader | Test shipper | L900053 to L900057 |   |   |   | DockSlot: any setting | 35 |   |
| R-046 | Wed 15 Apr | 08:37 | Kai Simpson | L-01 | iPhone 16, Chrome for iPhone | TC-22 | Photograph a delivery paper | D90006 | L900006 |   |   |   | PaperTrail: sandbox | 18 |   |
| R-047 | Wed 15 Apr | 08:37 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-16 | Check in by phone location, Jersey Pike | D90003 | L900003 |   |   |   | None | 18 |   |
| R-048 | Wed 15 Apr | 08:37 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-13 | Offers: order, countdown, zero | D90004 | L900023 (3 min), L900024 (10 min) |   |   |   | None | 12 |   |
| R-049 | Wed 15 Apr | 08:37 | John Bradley | L-08 | Tab Active3, cab shell | TC-07 | Cab screen locks above 5 mph (stand-in) | D90012 |   |   | RP-002 |   | RoadPulse: stand-in | 30 |   |
| R-050 | Wed 15 Apr | 08:49 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-16 | Check in by phone location, Jersey Pike | D90004 | L900004 |   |   |   | None | 18 |   |
| R-051 | Wed 15 Apr | 08:55 | Kai Simpson | L-01 | iPhone 16, Chrome for iPhone | TC-31 | Move a settlement to the pay card | D90006 |   | ST-900006 \$1,214.60 |   |   | QuickHaul Pay: sandbox | 18 |   |
| R-052 | Wed 15 Apr | 08:55 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-19 | Check in by hand, keyboard open | D90003 | L900003 |   |   |   | None | 12 |   |
| R-053 | Wed 15 Apr | 09:07 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-20 | Signature by finger, both ways up | D90003 | L900003 |   |   |   | None | 18 |   |
| R-054 | Wed 15 Apr | 09:07 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-19 | Check in by hand, keyboard open | D90004 | L900004 |   |   |   | None | 12 |   |
| R-055 | Wed 15 Apr | 09:07 | John Bradley | L-08 | Tab Active3, cab shell | TC-12 | Cab screens fit, with Accept in reach | D90012 | L900028 |   |   |   | RoadPulse: any setting | 24 |   |
| R-056 | Wed 15 Apr | 09:19 | Tunde Rios | L-04 | Galaxy A15, Samsung Internet 29 | TC-20 | Signature by finger, both ways up | D90004 | L900004 |   |   |   | None | 18 |   |
| R-057 | Wed 15 Apr | 09:25 | Tyler Schmidt | L-02 | iPhone SE, Safari (iOS 18.7) | TC-22 | Photograph a delivery paper | D90003 | L900003 |   |   |   | PaperTrail: sandbox | 18 |   |

… (181 more rows and more columns in the original file)

**Sheet: Test cases**

| Test cases |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Priority A: stops a load, a payment or a check-in, or a contract requires it. Everything else is B. Minutes come from the averages in the lab workbook. Decided by: browser means the device can change the result, server means it cannot. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Title | Scope | Priority | Before you start | Test data | Steps | Expected: say yes or no to each | Runs on | Partner connection | Minutes | Decided by | Why it is here, and why on these devices |
| Getting in |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-01 | Driver signs in with the texted code | R-01 | A | Signed out of BendLink. Browser data cleared. On L-05 keep the Verizon SIM on. | Driver on the run sheet. Test-site sign-in code from Douglas; L-05 also gets a real text. | 1. Open the test site.<br>2. Type the driver number (D and five digits) and press Send code.<br>3. On L-05: wait for the text and tap the code the keyboard offers. On other devices: type the code.<br>4. Press Sign in.<br>5. Close the browser completely, open it and go to the test site again. | - Step 2: the page asks for a 6-digit code and shows a number keypad.<br>- Step 3, L-05 only: the code drops into the box without typing.<br>- Step 4: the Offers page opens and shows the driver's number.<br>- Step 5: Offers opens again without asking for a code. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari, iPhone 16 Chrome, Remote iPhone 13 mini<br>Candidate 2: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 26, iPhone 16 Chrome, Pixel 7a Chrome Beta | None | 12 | browser | Every phone browser handles the keypad, autofill and staying signed in its own way. |
| TC-02 | Wrong, late and unknown sign-in details | R-01 | B | Signed out. Use L-05 only: the code comes by real text. | Driver D90020. A watch. | 1. Type T9005 (a tractor number) as the driver number and press Send code.<br>2. Type D90020, press Send code, wait until 5 minutes 15 seconds after the text arrives, then enter the code.<br>3. Ask for a new code. Enter 000000 three times.<br>4. Straight away, ask for another code.<br>5. Wait 15 … | - Step 1: a message says to use the driver number, and shows what one looks like.<br>- Step 2: the old code is refused and the page offers to send a new one.<br>- Step 3: after the third wrong code the page says the number is locked and for how long.<br>- Step 4: no code is sent.<br>- Step 5: the … | Candidate 1: Pixel 7a Chrome | None | 30 | server | The count and the clock are on our server. One browser is enough. Time: Functional 12 plus waiting. |
| TC-03 | Shipper left idle for 30 minutes | R-02 | B | Browser set up as in Start here, part 2. Signed in as the test shipper. | Test shipper. Load L900058. A watch. | 1. Open L900058, press Change appointment and type 'Test note 123' in the note. Do not save.<br>2. Leave the mouse and keyboard alone. Note the time.<br>3. At 28 minutes look at the screen. Do not press anything.<br>4. At 30 minutes look again.<br>5. Sign in again. | - Step 3: a warning offers to keep you signed in.<br>- Step 4: the sign-in page shows.<br>- Step 5: L900058 opens with 'Test note 123' still there. | Candidate 1: PC Edge | None | 40 | server | Clock is on our server. Edge, because staff and shippers use it most. Time: Functional 12 plus a 30-minute wait. |
| TC-04 | Signed out in another tab | R-01, R-07 | B | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. | Driver on the run sheet, with at least two offers waiting. | 1. Open Offers. Open a second tab and go to Offers there too.<br>2. In the second tab, sign out.<br>3. Go back to the first tab and pull down to refresh. | - Step 3: the page says you are signed out and gives a Sign in button. It does not show an empty offer list. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome | None | 12 | browser | Seen on an iPhone last year (BL-21150). Run on both main phone browsers. |
| TC-05 | Cab tablet opens with no sign-in | R-03 | A | Tablet on, launcher home screen showing. Do not restart it. | Driver and tractor on the run sheet. | 1. Tap BendLink in the cab shell.<br>2. Tap each menu item in turn: Next stop, Offers, Docs, Detention. | - Step 1: BendLink opens with no sign-in page. Driver and tractor match the run sheet.<br>- Step 2: every page opens. None asks for a sign-in. There is no Pay item. | Candidate 1: CT8, Tab Active3, Tab Active5 | RoadPulse: any setting | 12 | browser | Each tablet model carries a different browser engine. |
| TC-06 | Menu changes with the width | R-04 | B | Edge on L-10, or the iPad. | Any signed-in user. | 1. L-10: press F12, turn on the device toolbar, set the width to 767, then 768, 1279 and 1280.<br>2. iPad: look at Offers upright, then turn it sideways. | - 767: bar along the bottom. 768 and 1279: narrow rail at the side. 1280: full menu on the left.<br>- iPad: side rail both ways (820 and 1180 wide). Nothing overlaps. | Candidate 1: iPad Safari, PC Edge | None | 12 | browser | Edge lets us set exact widths; the iPad is the only device that crosses sizes by turning. Time: Layout, two screens. |
| In the cab |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-07 | Cab screen locks above 5 mph (stand-in) | R-05 | A | Tablet on the bench, on charge, cab shell open, 'Next stop' showing. Do not restart the tablet (it is also in the seven-day test). RoadPulse switch on stand-in. | Tractor and stand-in number on the run sheet. RoadPulse sends km/h: 7.6 km/h is 4.7 mph, 8.9 is 5.5 mph, 4.8 is 3.0 mph. | 1. Open Offers on the tablet.<br>2. On the stand-in page press Start for the stand-in on the run sheet. Message 1 goes at once (7.6 km/h).<br>3. Watch the tablet for one minute.<br>4. Message 2 goes 10 minutes after Start (8.9 km/h). Have the tablet in view and note how many seconds it takes to … | - Step 3: the tablet stays unlocked. If it locks here, the site is reading km/h as mph: fail.<br>- Step 4: within 15 seconds only the Next stop card shows.<br>- Step 5: nothing else can be opened.<br>- Step 6: the other pages come back 10 to 15 seconds after message 3, not sooner. | Candidate 1: CT8, Tab Active3, Tab Active5<br>Candidate 2: CT8, Tab Active3 | RoadPulse: stand-in | 30 | browser | Safety rule. All three tablet models. Time: Partner fault 20 plus the 10-minute gaps RoadPulse really has. |
| TC-08 | Moving truck: screen locks at speed | R-05 | A | Yard slot. John drives. The second person sits in the passenger seat and is the only one who looks at or touches the tablet. RoadPulse switch on sandbox (live feed). | Yard tractor and its fitted tablet. From the dispatch map, note the minute of its last reading: they come every 10 minutes at the same minutes past the hour. | 1. Parked: open Offers.<br>2. Drive the loop at 8 to 10 mph. Be at that speed when the next reading is due.<br>3. Passenger: note the time the tractor passed 5 mph and the time the tablet locked.<br>4. Keep moving and try to open Offers and Docs.<br>5. Stop before the following reading is due. Note … | - Step 3: the tablet locks within 15 seconds of the reading reaching the dispatch map.<br>- Step 4: only the Next stop card can be used.<br>- Step 5: it unlocks 10 to 15 seconds after the stopped reading arrives.<br>- Write down the full delay from passing 5 mph to locking. It is not a pass or … | Candidate 1: Yard tractor, CT8<br>Candidate 2: Yard tractor, Tab Active5 | RoadPulse: live feed | 45 | browser | Only a moving truck shows the real delay. Tractors with CT8 (16 April) and Tab Active5 (23 April) are what we have. Time: Moving truck. |
| TC-09 | Moving truck: slow roll does not lock | R-05 | A | As for the case before. Passenger handles the tablet. | As above. | 1. Parked: open Offers.<br>2. Creep at a steady 4 mph through the minute the next reading is due.<br>3. Repeat once at the following reading.<br>4. Read the tractor's speed on the dispatch map after each reading. | - Steps 2 and 3: the tablet does not lock.<br>- Step 4: the map shows 3 to 5 mph, not 5 to 8. | Candidate 1: Yard tractor, CT8<br>Candidate 2: Yard tractor, Tab Active5 | RoadPulse: live feed | 45 | browser | Catches a km/h reading taken as mph, on live data. Time: Moving truck. |
| TC-10 | Moving truck: offer arrives while driving, then check in | R-05, R-07, R-10 | A | As above. Load on the run sheet has its first stop at TST-DOCK1 (Jersey Pike). Someone at a desk can send an offer. | Load and driver on the run sheet. | 1. Get the truck moving and the tablet locked, as in the first moving-truck case.<br>2. Passenger phones the desk: send the driver an offer now.<br>3. Watch the tablet for two minutes while moving.<br>4. Stop. When the tablet unlocks, open Stops and press Check in.<br>5. Turn the ignition off, wait … | - Step 3: the Next stop card stays. The offer cannot be opened or accepted.<br>- Step 4: Check in is offered and the time shown is the real time followed by ET.<br>- Step 5: BendLink comes back with no sign-in page. | Candidate 1: Yard tractor, CT8<br>Candidate 2: Yard tractor, Tab Active5 | RoadPulse: live feed | 45 | browser | Same two tractors. Time: Moving truck. |
| TC-11 | Seven days without a restart | R-06 | A | Tablets L-07, L-08, L-09 on charge on the bench, screen set to stay on. Put a 'Do not restart' note on each. | Start and end times on the schedule. | 1. Open Next stop and leave it. Note the date and time.<br>2. Use the tablet for its other cases as usual, but never restart it or close the cab shell.<br>3. Each working day: tap Next stop, Offers, Docs. Time how long Offers takes to open.<br>4. After seven full days do the same again. | - Each look: every page opens, nothing is white or frozen, and Offers opens in under 4 seconds.<br>- At day seven the tablet has not been restarted and still passes. | Candidate 1: CT8, Tab Active3, Tab Active5<br>Candidate 2: CT8, Tab Active3, Tab Active5 | RoadPulse: any setting | 6 | browser | CT8 went white on day three last year. Run twice, once on each release candidate. Time: Six minutes to start, six at each look (one look covers all three tablets). |
| TC-12 | Cab screens fit, with Accept in reach | R-04, R-05, R-07 | A | Tablet on the bench, on charge, cab shell open, 'Next stop' showing. Do not restart the tablet (it is also in the seven-day test). Launcher bar showing. | The offer load on the run sheet. The desk sends it with 30 minutes on it. | 1. Open an offer. Do not scroll or turn the tablet.<br>2. Open Next stop, Docs and Detention in turn.<br>3. Tab Active3 and Active5 only: turn upright and repeat. | - Step 1: Accept and Decline are both fully on screen, with the launcher bar showing.<br>- Steps 2 and 3: nothing is cut off, no text overlaps, every button can be pressed with a gloved thumb. | Candidate 1: CT8, Tab Active3, Tab Active5<br>Candidate 2: CT8 | RoadPulse: any setting | 24 | browser | Accept sat under the bottom edge of the CT8 last year (BL-20965). The 5.0 drawing is 640 px tall; the tablet is 600. Time: Layout, four screens. |
| Offers |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-13 | Offers: order, countdown, zero | R-07 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. Cab tablets: cab shell open. | The two offer loads on the run sheet. Ask the desk to send the first with 3 minutes on it and, a minute later, the second with 10. | 1. Open Offers.<br>2. Watch the first offer's countdown against your watch for one minute.<br>3. Leave the page open until the first offer reaches zero.<br>4. Accept the second offer. | - Step 1: the newer offer is on top.<br>- Step 2: the countdown moves every second and is right to within 2 seconds.<br>- Step 3: the offer goes by itself. It cannot be accepted.<br>- Step 4: the load shows as accepted. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, Galaxy A15 Samsung Internet, CT8, Tab Active3, Tab Active5, Remote iPhone 11 iOS 18<br>Candidate 2: iPad Safari | None | 12 | browser | Countdowns stall differently on each phone. |
| TC-14 | Two drivers accept the same load | R-08 | A | Two testers side by side, one on L-01, one on L-05, each signed in as their own driver. | Load L900034, offered to both drivers. | 1. Both open the offer.<br>2. Count to three. Press Accept together.<br>3. Both refresh. | - One phone shows Accepted, the other shows Already taken.<br>- After the refresh the same phone still has it. The dispatch page shows one driver. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome | None | 12 | server | Our server picks the winner. One pair of phones is enough. Time: Functional, two people. |
| TC-15 | Trip longer than the drive time left | R-09 | A | Signed in as the driver on the run sheet, whose tractor is in the stand-in. | Load L900033 needs 2 h 50 min. Stand-in on the run sheet says 95 minutes left. | 1. Press Start for the stand-in on the run sheet.<br>2. Open the offer for L900033.<br>3. Press Accept.<br>4. Press Cancel on the question. | - Step 2: a warning shows 1 h 35 min left against 2 h 50 min needed.<br>- Step 3: a question asks you to confirm. The load is not accepted yet.<br>- Step 4: the offer is still there, not accepted. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, CT8 | RoadPulse: stand-in | 20 | server | The sum is done on our server. Both main phones and the smallest cab tablet. |
| Stops |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-16 | Check in by phone location, Jersey Pike | R-10, R-12 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. Location allowed for the browser. | Load on the run sheet: stop 1 is TST-DOCK1 (Jersey Pike), stop 2 is TST-DOCK2 (Smyrna, about 100 miles away). | 1. Open Stops.<br>2. Look at stop 2.<br>3. Press Check in on stop 1. Allow location if asked.<br>4. Compare the time shown with the wall clock. | - Step 2: no Check in button; the page says you are too far away.<br>- Step 3: the stop shows as checked in.<br>- Step 4: the time is right to the minute and ends in ET. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari<br>Candidate 2: iPhone SE iOS 26 | None | 18 | browser | Location permission differs on every browser. |
| TC-17 | Check in at a Central stop | R-10, R-12, R-13 | A | DeviceHarbor session (phone in Ohio or Oregon). Set its location to 35.9829, -86.5186 (Smyrna). Signed in as the driver on the run sheet. | Load on the run sheet, stop 1 already done, stop 2 at TST-DOCK2 (Central). | 1. Note the time in Chattanooga.<br>2. Open Stops and press Check in on stop 2.<br>3. Read the arrival time on the phone.<br>4. On any PC, open the same load on the dispatch page and read the arrival time there. | - Steps 3 and 4: both show the Chattanooga time less one hour, followed by CT. Example: 2:05 PM in Chattanooga shows as 1:05 PM CT. | Candidate 1: Remote iPhone 14, Remote Galaxy A14, Remote iPhone 11 iOS 18<br>Candidate 2: Remote iPhone 14 | None | 18 | browser | Cannot be seen at Jersey Pike, which is why BL-20925 was closed. Remote phones can be placed in Smyrna. |
| TC-18 | Cab tablet checks in by tractor position | R-10, R-11 | A | Tablet on the bench, on charge, cab shell open, 'Next stop' showing. Do not restart the tablet (it is also in the seven-day test). RoadPulse switch on stand-in. | Two stand-ins on the run sheet: 'At TST-DOCK2' and 'No position'. Load's next stop is TST-DOCK2. | 1. Press Start for 'No position' (RoadPulse sends 0, 0).<br>2. Open Next stop and look for Check in.<br>3. Press Start for 'At TST-DOCK2'.<br>4. Press Check in. | - Step 2: Check in by position is not offered. Check in by hand is.<br>- Step 3: Check in appears within 15 seconds.<br>- Step 4: the time shown is the Chattanooga time less one hour, followed by CT. | Candidate 1: CT8, Tab Active3, Tab Active5 | RoadPulse: stand-in | 20 | browser | RoadPulse sent 0, 0 in 27 of 3,119 messages, from all eight tractors. |
| TC-19 | Check in by hand, keyboard open | R-11 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. Turn location off for the browser. L-01: set Display Zoom to Larger Text first. L-02: no extra setting. | Load on the run sheet, stop 2. | 1. Open Stops, stop 2, press Check in and refuse location if asked.<br>2. Press Check in by hand.<br>3. Tap the reason box and type 'Gate closed, waiting at street'.<br>4. With the keyboard still open, find and press Send. | - Step 1: the page offers Check in by hand.<br>- Step 4: Send can be seen or scrolled to, and pressed, with the keyboard open. The stop shows as checked in with the reason. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari, Remote iPhone 13 mini, Remote Pixel 6<br>Candidate 2: iPhone SE iOS 26 | None | 12 | browser | Send was hidden behind the keyboard on a 375 x 667 iPhone (BL-21365). |
| TC-20 | Signature by finger, both ways up | R-13 | A | Signed in. A load that is checked in at stop 2. | Load on the run sheet. | 1. Open the load and press Get signature.<br>2. Sign with a finger.<br>3. Turn the device sideways before saving.<br>4. Press Save.<br>5. Open the load on a PC and look at the signature. | - Step 1: the box is at least as wide as your hand and no buttons overlap it.<br>- Step 3: the signature is still there and nothing overlaps.<br>- Step 5: the saved picture is the whole signature. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari, CT8, Tab Active3, Tab Active5<br>Candidate 2: iPhone SE iOS 26 | None | 18 | browser | The iPad fault last year was filed as a Mac laptop and closed (BL-21038). |
| TC-21 | Detention starts at two hours | R-13, R-12 | A | Signed in on L-05. At least 2 h 5 min before you must finish. | Load L900060, stop 2 (Central). Check in by hand at the start of the session. | 1. Check in by hand at stop 2. Note the time.<br>2. Carry on with other cases on this phone.<br>3. At 1 h 59 min open the load.<br>4. At 2 h 1 min open it again. | - Step 3: no detention is running.<br>- Step 4: detention is running and shows 0:01. The start time is check-in plus two hours, followed by CT. | Candidate 1: Pixel 7a Chrome | None | 12 | server | The clock is on our server. Time: Functional, in two visits. |
| Documents |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-22 | Photograph a delivery paper | R-14, R-16 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. Camera allowed. PaperTrail switch on sandbox. A signed paper with print on it. | Load on the run sheet. | 1. Open Docs, press Take photo, hold the phone upright and take the page.<br>2. Add a second page with the phone held sideways.<br>3. Press Send.<br>4. Watch the status.<br>5. On a PC, open the document on the load. | - Step 4: Received, then Reading, then Filed, in that order, within a minute and without refreshing.<br>- Step 5: both pages are there, the right way up, and can be read. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari, iPhone 16 Chrome, CT8, Tab Active3, Tab Active5, Remote Pixel 6<br>Candidate 2: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 26, Pixel 7a Chrome Beta | PaperTrail: sandbox | 18 | browser | Sideways photos came from one phone browser last year (BL-20669). The sandbox files everything, so the picture must be looked at. |
| TC-23 | iPhone-format photo picked from the phone (HEIC) | R-14, R-16 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. PaperTrail switch on stand-in. Save test file sample.heic to Files on the phone first (do not save it to Photos). | Load and stand-ins on the run sheet. sample.heic, 1 page. | 1. Open Docs, press Choose from phone and pick sample.heic from Files.<br>2. Press Send and wait one minute.<br>3. On the stand-in page open the call and read contentType. | - Step 2: the status reaches Filed.<br>- Step 3: contentType is image/jpeg.<br>- If contentType is image/heic, PaperTrail refuses it with E17 and the status is Needs retake: fail. Note whether the page gives a reason in words. | Candidate 1: iPhone 16 Safari, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet<br>Candidate 2: iPhone SE iOS 26, iPad Safari | PaperTrail: stand-in | 20 | browser | PaperTrail refused all 47 HEIC files in the capture. Run where drivers have iPhone-format photos. |
| TC-24 | File types and limits | R-14 | B | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. | Files from the test data list: one JPEG, one PNG, one PDF, a 12-page PDF, a 13-page PDF, an 11 MB JPEG. | 1. Send the JPEG, the PNG and the PDF as three documents.<br>2. Send the 12-page PDF.<br>3. Try the 13-page PDF.<br>4. Try the 11 MB JPEG. | - Steps 1 and 2: all reach Filed.<br>- Steps 3 and 4: refused before sending. The message gives the limit (12 pages, 10 MB a page). | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome | PaperTrail: sandbox | 18 | browser | Both main phone browsers. |
| TC-25 | Photos taken with no signal | R-15 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. On a clean run, no photos waiting. | Load on the run sheet. | 1. Turn on airplane mode. Cab tablets: turn wifi off.<br>2. Take two photos in Docs and press Send.<br>3. Phones and iPad: close BendLink completely (swipe it away). Cab tablets: go to the launcher home screen, do not close the shell.<br>4. Turn the signal back on. Do not open BendLink.<br>5. Wait … | - Step 2: the page says 2 photos are saved and waiting.<br>- Step 5, Chrome and Samsung Internet on Android and cab tablets: both photos are on the load.<br>- Step 5, iPhone and iPad: they will not be there. No iPhone or iPad browser can send in the background. What we check is that step 2 also … | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, CT8, Tab Active3, Tab Active5<br>Candidate 2: Pixel 7a Chrome, iPhone SE iOS 26, iPad Safari | PaperTrail: sandbox | 18 | browser | The scope relies on a browser feature iPhones and iPads do not have (Open points, 2). The cab shell may not have it either; this case will show. |
| TC-26 | Photos waiting ten days on an iPad | R-15 | A | L-03, Safari, BendLink opened from a bookmark, not from a home-screen icon. All other iPad cases for the first round done. | Load L900005. | 1. Tue 14 April: airplane mode on, take two photos in Docs, press Send, close Safari.<br>2. Turn the signal on. Put a 'Do not open BendLink' note on the iPad.<br>3. Every working day to Thu 23 April: open Safari, visit any other website for a minute, close it.<br>4. Fri 24 April: open BendLink from … | - Step 4: either both photos are still there and send by themselves, or the page said at step 1 how long they would be kept. Photos gone with no warning: fail, severity 1. | Candidate 1: iPad Safari | PaperTrail: sandbox | 18 | browser | Safari clears what a site has saved after about seven days of use without a visit. This is what lost the photos in BL-20762. Same Safari engine as the iPhone; we have no iPhone to spare for ten days. Time: Hardware, in two visits; a minute a day between. |
| TC-27 | PaperTrail messages out of order and repeated | R-16 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. PaperTrail switch on stand-in. | Load and stand-ins on the run sheet. Send one page each as Proof of delivery, Bill of lading and Lumper receipt. | 1. Send the proof of delivery. Watch for 1 minute. (Filed arrives before Reading.)<br>2. Send the bill of lading. Watch for 90 seconds. (Filed arrives twice.)<br>3. Send the lumper receipt. Watch for 90 seconds. (Retake arrives before Reading.)<br>4. Refresh the page. | - Proof of delivery: ends at Filed and stays there.<br>- Bill of lading: Filed, listed once.<br>- Lumper receipt: ends at Needs retake and stays there.<br>- Step 4: the same three results. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, CT8 | PaperTrail: stand-in | 20 | server | 18 of 436 documents had the result before Reading; 23 had it twice. The order is handled on our server; we watch it on both main phones and the CT8. |
| TC-28 | PaperTrail slow, or never finishes | R-16 | B | Signed in on L-05. PaperTrail switch on stand-in. | Load and stand-ins on the run sheet. | 1. Send the proof of delivery (result comes after 22 minutes).<br>2. Send the bill of lading (result never comes).<br>3. Leave Docs open. Look at 1, 5 and 25 minutes. | - At 1 and 5 minutes both say Reading. Neither says failed.<br>- At 25 minutes the proof of delivery says Filed without a refresh. The bill of lading still says Reading. | Candidate 1: Pixel 7a Chrome | PaperTrail: stand-in | 30 | server | 30 of 433 results took over a minute, the slowest 22 minutes; 3 never came. Time: Partner fault 20 plus waiting. |
| TC-29 | Each reason for a retake, in plain words | R-16 | A | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. PaperTrail switch on stand-in. | The three loads and seven stand-ins on the run sheet. Each document must have the number of pages shown there. | 1. For each line on the run sheet, send a document of that type and page count.<br>2. When it says Needs retake, write down the page number and the words shown.<br>3. Retake that page and send.<br>4. L-05: switch to Spanish and read the same messages. | - Every document names the right page and says why in words: too dark or light, out of focus, cut off, no signature, blank, wrong load, sideways. No code such as E01 shows and no reason is blank.<br>- After the retake each one reaches Filed.<br>- Spanish: the same, in Spanish. | Candidate 1: Pixel 7a Chrome<br>Candidate 2: Pixel 7a Chrome | PaperTrail: stand-in | 40 | server | The words come from our server. Time: Two partner fault cases. |
| Pay |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-30 | Settlements for 12 months, each as a PDF | R-17 | B | Phone or tablet set up as in Start here, part 2, on building B wifi, signed in as the driver on the run sheet. | Driver on the run sheet, with one settlement in each of the last 12 months. | 1. Open Pay, then See all settlements.<br>2. Count the months.<br>3. Open the oldest and the newest as a PDF.<br>4. Go back. | - Step 2: 12 months are listed.<br>- Step 3: both PDFs open and the amounts match the list.<br>- Step 4: you are back at the list, still signed in. | Candidate 1: iPhone 16 Safari | None | 12 | browser | Phones open PDFs differently. |
| TC-31 | Move a settlement to the pay card | R-18 | A | Building B wifi only (L-05: mobile data off). iPhone and iPad: Settings, Safari, Prevent Cross-Site Tracking ON. QuickHaul switch on sandbox. | Settlement on the run sheet. QuickHaul test sign-in from Douglas. 25 payouts a day at most. | 1. Open Pay and the settlement. Sign in inside the QuickHaul panel.<br>2. Press Transfer.<br>3. Wait for the result (up to 2 minutes).<br>4. Close the browser completely, open it, go back to Pay.<br>5. Try to move the same settlement again. | - Step 1: the panel signs in once. It does not ask again in a loop.<br>- Step 2: the page says sent and waiting for the bank.<br>- Step 3: the page says paid, with the amount.<br>- Step 4: the panel still knows the driver.<br>- Step 5: Transfer is not offered for this settlement. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 18.7, Galaxy A15 Samsung Internet, iPad Safari, iPhone 16 Chrome, PC Edge, PC Chrome<br>Candidate 2: iPhone 16 Safari, Pixel 7a Chrome, iPhone SE iOS 26, iPad Safari, Pixel 7a Chrome Beta | QuickHaul Pay: sandbox | 18 | browser | The panel depends on a cookie that iPhones block by default. Our lab iPhone had the block switched off, so BL-20631 could not be reproduced. Time: Hardware (signing in at the partner's panel). |
| TC-32 | When Transfer must not be offered | R-18 | A | Signed in. Phones: building B wifi. | Phone: the settlement on the run sheet, which is over \$1,500. Cab tablet: none needed. | 1. Phone: open the settlement.<br>2. Cab tablet: look for Pay in the menu, then type the Pay address from Douglas's list if the shell allows it. | - Phone: no Transfer button; the page says the limit is \$1,500.<br>- Cab tablet: no Pay item, and no QuickHaul panel can be reached. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, CT8 | QuickHaul Pay: any setting | 12 | server | The rule is on our server. Both main phones, and the CT8 for the cab. |
| TC-33 | Declined by QuickHaul's own sandbox | R-19 | A | L-05, building B wifi. QuickHaul switch on sandbox. | Settlement ST-900011, \$640.13. The sandbox declines amounts ending in 13 cents. | 1. Open ST-900011 and press Transfer.<br>2. Read the message.<br>3. Look at the settlement again. | - Step 2: the page says the transfer was declined, why, and what to do next. The word Success does not show.<br>- Step 3: the settlement is not marked paid. | Candidate 1: Pixel 7a Chrome | QuickHaul Pay: sandbox | 12 | server | One run proves the real route; the reasons are covered by stand-ins. |
| TC-34 | Declined: daily limit, and a reason not in the guide | R-19, R-20 | A | Building B wifi. QuickHaul switch on stand-in (the panel still loads from QuickHaul). | Two settlements and stand-ins on the run sheet: D01 (daily limit) and D11 (not in the guide). | 1. Open the first settlement and press Transfer.<br>2. Read the message.<br>3. Do the same with the second settlement.<br>4. On L-02, switch to Spanish and repeat the first. | - Both: the page says declined, never Success, and the settlement is not marked paid.<br>- D01: says the card's daily limit is reached and to try tomorrow.<br>- D11: gives a plain message and a number to call. No code and no blank.<br>- Spanish: the same message in Spanish, not cut off. | Candidate 1: iPhone 16 Safari, iPhone SE iOS 18.7 | QuickHaul Pay: stand-in | 20 | server | QuickHaul sends declines marked as OK (200), not 402 as the guide says. That is how BL-21280 showed Success. All 41 declines in the capture came this way. |
| TC-35 | Declined: the other four reasons | R-19, R-27 | A | L-05, building B wifi. QuickHaul switch on stand-in. | Four settlements and stand-ins on the run sheet: D02, D03, D04, D05. | 1. For each settlement press Transfer and write down the message.<br>2. Switch to Spanish and open each again. | - Each says declined, gives its own reason (card not active, expired, reported lost, name does not match) and says what to do next.<br>- No code shows. Spanish says the same. | Candidate 1: Pixel 7a Chrome | QuickHaul Pay: stand-in | 30 | server | The words come from our server. Time: Partner fault, four answers. |
| TC-36 | No answer from QuickHaul, but the money moved | R-20 | A | Building B wifi. QuickHaul switch on stand-in. Stand-in page open on a PC. | Settlement and stand-ins on the run sheet. | 1. Press Transfer. Wait for the page to change (30 seconds).<br>2. If the page lets you, press Transfer again straight away.<br>3. Wait until 3 minutes after the first press. Do not refresh.<br>4. Refresh.<br>5. On the stand-in page, count the calls to POST /v1/payouts for this settlement and … | - Step 1: the page says we are checking with the bank. It does not say failed or send it again.<br>- Steps 3 and 4: the settlement shows paid, once.<br>- Step 5: one call, or more than one with the same idempotencyKey. Two different keys is a double payment: fail, severity 1. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, Galaxy A15 Samsung Internet<br>Candidate 2: iPhone 16 Safari, Pixel 7a Chrome, iPad Safari | QuickHaul Pay: stand-in | 20 | server | This is what paid D21879 and D20873 twice. 8 of 12 unanswered transfers in the capture had in fact paid. |
| TC-37 | No answer from QuickHaul and no money moved | R-20 | A | As for the case before. | Settlement and stand-ins on the run sheet. | 1. Press Transfer. Wait 3 minutes. No 'paid' message comes.<br>2. Follow what the page says to do. Press Transfer again if it is offered.<br>3. Wait one minute.<br>4. Compare idempotencyKey on the stand-in page. | - Step 1: the page does not say paid.<br>- Step 3: after the second try it shows paid, once.<br>- Step 4: both calls carry the same idempotencyKey. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome | QuickHaul Pay: stand-in | 20 | server | 4 of the 12 unanswered transfers really had not paid. The driver must still be able to get his money. |
| TC-38 | Transfer pressed twice | R-20 | A | As above. | Settlement and stand-ins on the run sheet. | 1. Press Transfer twice as fast as you can.<br>2. Press the browser's Back button, then Forward.<br>3. Wait one minute and refresh.<br>4. Read the calls on the stand-in page. | - Step 3: the settlement shows paid, once.<br>- Step 4: one call, or two with the same idempotencyKey. | Candidate 1: iPhone 16 Safari, Pixel 7a Chrome, Galaxy A15 Samsung Internet<br>Candidate 2: iPhone 16 Safari, Pixel 7a Chrome | QuickHaul Pay: stand-in | 20 | browser | Phones treat a double tap and Back differently. |
| TC-39 | Spanish on the smallest iPhone | R-27, R-18 | B | L-02 (375 x 667). Building B wifi. Language set to Spanish. | Driver on the run sheet. | 1. Open Offers, Stops, Docs, Pay and See all settlements.<br>2. On Pay, look at the Transfer button in the panel.<br>3. On each page read every button and heading. | - No button or heading is cut off or runs over its edge.<br>- Transfer (in Spanish) shows in full.<br>- No English is left on our pages. | Candidate 1: iPhone SE iOS 18.7<br>Candidate 2: iPhone SE iOS 26 | QuickHaul Pay: any setting | 30 | browser | BL-21219 was on this size of phone. Time: Layout, five screens. |
| Shippers and staff |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-40 | Shipment list keeps its place | R-21 | B | Browser set up as in Start here, part 2. Signed in as the test shipper. | Test shipper with 500 shipments. | 1. Open Shipments. Filter to Delivered and sort by date, oldest first.<br>2. Scroll to about the 200th row and open it.<br>3. Press the browser's Back button. | - Step 1: the list is ready in under 4 seconds and the count changes.<br>- Step 3: same filter, same sort, same row on screen. | Candidate 1: PC Edge, PC Chrome<br>Candidate 2: MacBook Safari | None | 12 | browser | Back behaves differently in each browser. |
| TC-41 | Filtering the shipment list with a screen reader | R-28, R-21 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. NVDA running, monitor off or covered. | Test shipper with 500 shipments. | 1. Go to the filter by keyboard and choose Delivered.<br>2. Listen.<br>3. Go into the list and read the first three rows.<br>4. Change the sort order and listen. | - Step 2: NVDA says how many shipments are now shown, without moving the cursor.<br>- Step 3: each cell is read with its column name.<br>- Step 4: the new sort order is said. | Candidate 1: PC Chrome<br>Candidate 2: PC Chrome | None | 35 | browser | Open since January (BL-21269). Conasauga staff use these pages and the contract requires it. Time: Screen reader or keyboard. |
| TC-42 | Map: speed, age and missing positions | R-22 | B | Signed in as dispatch. RoadPulse switch on stand-in. | Stand-ins on the run sheet. Tractors T9006 to T9009. | 1. Press Start for all four stand-ins.<br>2. After one minute, open the map and click each tractor.<br>3. After 11 minutes look at T9007 again. | - T9006: 65 mph (RoadPulse sent 104.6, in km/h), position under a minute old.<br>- T9007: still at Jersey Pike at 11 minutes, with its age. Not off the coast of Africa (0, 0).<br>- T9008: at the newest of its five positions, near Smyrna, not an older one that arrived later.<br>- T9009: position 50 … | Candidate 1: PC Edge, PC Chrome | RoadPulse: stand-in | 20 | server | The sums are on our server. Both desktop browsers because the map is drawn in the browser. |
| TC-43 | Find times, book, change | R-23 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. Dock page runs: Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Load, dock and date on the run sheet. | 1. Press Find times (or Change) for the load. Choose the date.<br>2. Pick the second time shown and book.<br>3. Press Change and move it to the third time shown.<br>4. Stand-in runs only: look for times on Tuesday 26 May. | - Step 1: open times are listed. TST-DOCK2 times say CT, TST-DOCK1 times say ET.<br>- Steps 2 and 3: the booking shows the new time straight away.<br>- Step 4: the page says the day is full. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: PC Edge, PC Chrome, Dock terminal ESR 140, PC Chrome Beta, MacBook Safari | DockSlot: run sheet says sandbox or stand-in | 12 | browser | Every desktop browser and both dock terminal versions. |
| TC-44 | Someone else takes the slot | R-23 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. DockSlot switch on stand-in. Dock page runs: Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Load, dock, date and stand-ins on the run sheet. | 1. Press Find times, choose the date, type 'Call first' in the note.<br>2. Pick 09:00 and book. (The stand-in says it is taken.)<br>3. Pick 13:00 and book. | - Step 2: the page says the slot has gone and shows the remaining times. The note is still there and nothing must be typed again.<br>- Step 3: booked for 13:00. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: Dock terminal ESR 140 | DockSlot: stand-in | 20 | server | Contract page as well as desktop. |
| TC-45 | DockSlot is down | R-24 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. DockSlot switch on stand-in. Dock page runs: Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Load, dock, date and stand-ins on the run sheet. | 1. Choose the date, type 'Call first' in the note and press Find times. The stand-in answers the first three calls with DockSlot's maintenance page.<br>2. Read the screen.<br>3. If there is a Try again button press it every 30 seconds. If not, wait 5 minutes.<br>4. Pick 09:00 and book. | - Step 2: the page says DockSlot is not available and that it will try again. No computer code shows. The date and note are still there.<br>- Step 3: times appear without typing anything again.<br>- Step 4: booked. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: PC as terminal ESR 140 | DockSlot: stand-in | 20 | server | DockSlot sends a web page, not data, when it is down. That caused BL-21202. |
| TC-46 | DockSlot is busy | R-24 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. DockSlot switch on stand-in. Dock page runs: Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Load, dock, date and stand-ins on the run sheet. DockSlot says wait 44 seconds, then 50. | 1. Choose the date and press Find times. Do not press again.<br>2. Read the screen and wait.<br>3. When times show, pick 09:00 and book. Do not press again.<br>4. On the stand-in page, read the times of the calls. | - Step 2: the page says DockSlot is busy and it will try again. It does not say Something went wrong.<br>- The times, and then the booking, come through without pressing anything twice.<br>- Step 4: each second call is at least 44 seconds (times) or 50 seconds (booking) after the first. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: Dock terminal ESR 140 | DockSlot: stand-in | 20 | server | Monday 8 am, BL-21256. DockSlot refuses from the 61st call in a minute, not the 121st as the guide says. |
| TC-47 | Bill of lading prints on one page | R-25 | A | L-13 set to Letter. Edge and Chrome: Windows display scaling 125% (gives 1536 x 864). Dock terminal: print from kiosk to L-13; if the terminal cannot reach L-13, print to PDF and say so. | Load L900053, which has ten line items. | 1. Open the load and press Print bill of lading.<br>2. Print with the browser's own settings.<br>3. Look at the paper. | - One Letter page. The signature line is on it. Nothing is cut off at the edges. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: PC Edge, PC Chrome, Dock terminal ESR 140, PC Chrome Beta | None | 18 | browser | Printing is different in every browser (BL-21181). |
| TC-48 | Proof of delivery PDF, list as CSV | R-25 | A | Browser set up as in Start here, part 2. Signed in as the test shipper. Dock page runs: Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Load L900054, delivered, two-page proof of delivery. | 1. Open the load and download the proof of delivery.<br>2. Desktop only: export the shipment list as CSV and open it in Excel. | - Step 1: a PDF with both pages opens. On the dock terminal you can get back to the dock page without a mouse.<br>- Step 2: same number of rows as the list, with load numbers and dates whole. | Candidate 1: PC Edge, PC Chrome, Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: Dock terminal ESR 140 | None | 12 | browser | Priority A for the dock page (contract); CSV is checked at the same time. |
| Dock page |   |   |   |   |   |   |   |   |   |   |   |   |
| TC-49 | Dock page fits with five appointments | R-26 | A | Firefox full screen in kiosk mode at 1280 x 800, dock page open for TST-DOCK1. | Five appointments at TST-DOCK1 for the day: L900053 to L900057. Tyler sets these each morning. | 1. Look at the page without touching it.<br>2. Press Find times, then go back. | - Step 1: all five rows, the scan box and the three buttons at the bottom are on screen. No scroll bar.<br>- Step 2: nothing is cut off. | Candidate 1: Dock terminal ESR 128, PC as terminal ESR 140<br>Candidate 2: Dock terminal ESR 128, Dock terminal ESR 140 | DockSlot: any setting | 12 | browser | Contract page. Both Firefox versions that will be in service on 5 May. Time: Layout, two screens. |

… (13 more rows in the original file)

**Sheet: Last year's issues**

| Last year's production issues |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 26 that reached users, 1 April 2025 to 31 March 2026. The fifth column is the report as logged. |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Severity | Area | Reported | How it was closed | What we now think happened | Would this plan catch it? | Cases | Where and when | What that depends on |
| BL-20631 | 2025-04-09 | S2 | Instant pay | Pay panel keeps asking him to sign in, goes round in a loop. iPhone.<br>\[Mobile Safari / iOS 18.3 / 393x852\] | Closed, could not reproduce. Works on our test iPhone. | iPhones block the cookie QuickHaul uses to remember the driver. Our lab iPhone had that block switched off for a 2025 demo, so it worked here. | Yes | TC-31 | iPhone 16, iPhone SE, iPad and Chrome for iPhone; Tue 14 and Wed 15 Apr | L-01 must be put back to normal settings before the 14th. |
| BL-20669 | 2025-04-22 | S2 | Documents | POD photos came through sideways, PaperTrail sent them back.<br>\[Samsung Internet / Android 10 K / 360x800\] | Fixed 4.1.2. Photo rotation tag was ignored. | Phone stores which way up the photo was; we ignored it. | Yes | TC-22 | All phones, iPad and cab tablets; from Tue 14 Apr | The sandbox files everything, so the tester has to look at the filed picture. |

… (the rest is in the original file)

## Memo\_to\_Carl\_BendLink\_5.0\_testing.docx

[Open the file](output/Memo_to_Carl_BendLink_5.0_testing.docx) · Word document, 39 KB

**Memo**

**To** Carl Gordon, VP Operations

**From** Kai Simpson

**Cc** Leilani Yazzie, Tyler Schmidt

**Date** Friday, April 10, 2026

**Subject** Testing BendLink 5.0: what we cover, what we don't, and what we need by Monday

BendLink 5.0 replaces every screen our drivers, shippers and staff use. We test it from April 14 to 29, the go or no-go meeting is April 30, and it goes live for everyone on May 5.

You were told we would cover every browser and device. **We will not. We will cover the phones, tablets and computers behind 96% of visits, and all four partner connections.** Testing everything once would take about 235 hours. We have 188, and need some of those to test the fixes. We put the hours where a failure would stop a load, a payment or a check-in, or break a contract.

#### What we need decided by Monday, April 13

| **Decision**                          | **Why**                                                                                                                                                                                                                                        | **What we suggest**                                                                                                                                                                                                      | **Who**                               |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| **1. Cab screen lock**                | The tablet should lock when the truck passes 5 mph. The speed comes from RoadPulse, which reports only every 10 minutes. A driver could be on the highway for up to 10 minutes with the screen still open, or longer where there is no signal. | Do not count on the lock as a safety measure on May 5. Keep a firm rule that drivers leave the tablet alone while moving, and ask RoadPulse for faster reports. Decide whether you are willing to go live on that basis. | Carl                                  |
| **2. Notice to Conasauga**            | The contract requires written notice, with test results, 10 business days before we change their dock page. For May 5 that is **Tuesday, April 21**. The final version of the site only arrives on the 22nd.                                   | Send the notice on the 21st. Ask them now, in writing, to accept results for the final version on the 24th. Keep the old page ready to switch back.                                                                      | Carl or Leilani to sign; David to ask |
| **3. Photos taken with no signal**    | The plan was for photos to send by themselves once signal returns. iPhones and iPads do not allow that. It affects 450 of the 874 drivers on the phone stipend and all 214 company iPads.                                                      | Have the screen tell those drivers to open BendLink again to send. Tell drivers to do it before they go on home time.                                                                                                    | Leilani                               |
| **4. Three possible double payments** | Besides the two drivers we know of, March records show three more who look to have been paid twice, \$3,471 in all. That is from two weeks at Jersey Pike only.                                                                                | Have payroll check the three now, then look at the other terminals.                                                                                                                                                      | Carl, with Leilani                    |

Douglas, Tyler, John and David also have set-up jobs to finish by Monday, such as booking the yard and loading test records. They are listed in the test plan workbook; none of them needs you.

#### What we are covering

- **Cab tablets.** All three models, including a full week switched on. Two of them also in a moving truck in the yard.

- **Phones, iPads and office computers.** The main ones in full; the less common ones on the cases that matter most.

- **Conasauga's dock terminals.** On a terminal they are lending us, with both the browser they use today and the one 38 of their 46 terminals move to on April 25.

- **The four partners.** RoadPulse, PaperTrail, QuickHaul Pay and DockSlot, including what happens when they are slow, down, or say no. We copied their behavior from our own March traffic, because their guide is out of date in several places.

- **Last year's problems.** Of the 26 that reached users, this plan would have caught 22, including both double payments. The other four were a storm, a lapsed certificate, an expired map account card and a mistyped driver number. Testing a website does not find those.

#### What we are not covering, and what that leaves us open to

| **Not covered**                                                                                                                   | **What could happen**                                                                                                                                         |
|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Less common browsers,** 2.5% of visits: mostly shippers using Chrome on a Mac or Firefox. Safari on a Mac gets only two checks. | Some shippers may find a page that looks wrong or does not work. They can switch to Chrome or Edge on Windows. Support should expect calls in the first week. |
| **The Tab Active3 in a moving truck.** It is in 402 of our 1,119 tractors. We test it parked.                                     | A lock problem that shows only on the road, on that model, would reach drivers.                                                                               |
| **The Monday 8 am rush.** DockSlot turns us away when too many people book at once. We test what one person sees, not the rush.   | Shippers may have to wait a minute for dock times. They should now be told why and lose nothing they typed.                                                   |
| **Anything found after April 22.** Fixes go in that day. There is no later version planned.                                       | You would be deciding on April 30 with known faults still open. Leilani can reduce this by holding April 27 for one more set of fixes.                        |
| **Outages, lapsed certificates and expired accounts.**                                                                            | As last year. These need reminders and backup plans, not tests.                                                                                               |

The largest exposure is Conasauga, 11% of 2025 revenue. Each dock where the page is down for more than two hours costs us a \$2,500 credit a day, or \$15,000 if all six are down. If we change their page without proper notice they can also make us put the old one back until 10 business days after they get it.

#### What to expect on April 30

We will bring one list: every serious fault still open, who it affects, and a recommendation. Our rule is that nothing serious may be open on the main browsers, the cab tablets or the dock terminals. One fault is likely already: PaperTrail refuses every photo saved in the iPhone's own format (47 of 47 in March). Leilani is being asked whether 5.0 fixes that.

## standins.json

[Open the file](output/standins.json) · JSON data, 196 KB

```
{
  "format": 2,
  "standins": [
    {
      "id": "RP-001",
      "partner": "roadpulse",
      "title": "T9001: 4.7 mph, 5.5 mph at 10 min, 3.0 mph at 20 min (km/h on the wire)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9001",
            "reported_at": "{{local-3}}",
            "lat": 35.0461,
            "lon": -85.2093,
            "speed": 7.6,
            "heading": 42,
            "ignition": true,
            "drive_min_remaining": 540
          }
        },
        {
          "after_ms": 600000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9001",
            "reported_at": "{{local-3}}",
            "lat": 35.0498,
            "lon": -85.2051,
            "speed": 8.9,
            "heading": 44,
            "ignition": true,
            "drive_min_remaining": 530
          }
        },
        {
          "after_ms": 1200000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9001",
            "reported_at": "{{local-3}}",
            "lat": 35.0521,
            "lon": -85.2023,
            "speed": 4.8,
            "heading": 40,
            "ignition": true,
            "drive_min_remaining": 520
          }
        }
      ]
    },
    {
      "id": "RP-002",
      "partner": "roadpulse",
      "title": "T9002: 4.7 mph, 5.5 mph at 10 min, 3.0 mph at 20 min (km/h on the wire)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9002",
            "reported_at": "{{local-3}}",
            "lat": 35.0461,
            "lon": -85.2093,
            "speed": 7.6,
            "heading": 42,
            "ignition": true,
            "drive_min_remaining": 540
          }
        },
        {
          "after_ms": 600000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9002",
            "reported_at": "{{local-3}}",
            "lat": 35.0498,
            "lon": -85.2051,
            "speed": 8.9,
            "heading": 44,
            "ignition": true,
            "drive_min_remaining": 530
          }
        },
        {
          "after_ms": 1200000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9002",
            "reported_at": "{{local-3}}",
            "lat": 35.0521,
            "lon": -85.2023,
            "speed": 4.8,
            "heading": 40,
            "ignition": true,
            "drive_min_remaining": 520
          }
        }
      ]
    },
    {
      "id": "RP-003",
      "partner": "roadpulse",
      "title": "T9003: 4.7 mph, 5.5 mph at 10 min, 3.0 mph at 20 min (km/h on the wire)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 35.0461,
            "lon": -85.2093,
            "speed": 7.6,
            "heading": 42,
            "ignition": true,
            "drive_min_remaining": 540
          }
        },
        {
          "after_ms": 600000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 35.0498,
            "lon": -85.2051,
            "speed": 8.9,
            "heading": 44,
            "ignition": true,
            "drive_min_remaining": 530
          }
        },
        {
          "after_ms": 1200000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 35.0521,
            "lon": -85.2023,
            "speed": 4.8,
            "heading": 40,
            "ignition": true,
            "drive_min_remaining": 520
          }
        }
      ]
    },
    {
      "id": "RP-004",
      "partner": "roadpulse",
      "title": "T9001: no position (0, 0)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9001",
            "reported_at": "{{local-3}}",
            "lat": 0.0,
            "lon": 0.0,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-005",
      "partner": "roadpulse",
      "title": "T9001: stopped at TST-DOCK2, Smyrna",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9001",
            "reported_at": "{{local-3}}",
            "lat": 35.986,
            "lon": -86.5186,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-006",
      "partner": "roadpulse",
      "title": "T9002: no position (0, 0)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9002",
            "reported_at": "{{local-3}}",
            "lat": 0.0,
            "lon": 0.0,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-007",
      "partner": "roadpulse",
      "title": "T9002: stopped at TST-DOCK2, Smyrna",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9002",
            "reported_at": "{{local-3}}",
            "lat": 35.986,
            "lon": -86.5186,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-008",
      "partner": "roadpulse",
      "title": "T9003: no position (0, 0)",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 0.0,
            "lon": 0.0,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-009",
      "partner": "roadpulse",
      "title": "T9003: stopped at TST-DOCK2, Smyrna",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 35.986,
            "lon": -86.5186,
            "speed": 0.0,
            "heading": 187,
            "ignition": true,
            "drive_min_remaining": 400
          }
        }
      ]
    },
    {
      "id": "RP-010",
      "partner": "roadpulse",
      "title": "T9003: 95 minutes of drive time left",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9003",
            "reported_at": "{{local-3}}",
            "lat": 35.0456,
            "lon": -85.21,
            "speed": 0.0,
            "heading": 90,
            "ignition": true,
            "drive_min_remaining": 95
          }
        }
      ]
    },
    {
      "id": "RP-011",
      "partner": "roadpulse",
      "title": "T9004: 95 minutes of drive time left",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9004",
            "reported_at": "{{local-3}}",
            "lat": 35.0456,
            "lon": -85.21,
            "speed": 0.0,
            "heading": 90,
            "ignition": true,
            "drive_min_remaining": 95
          }
        }
      ]
    },
    {
      "id": "RP-012",
      "partner": "roadpulse",
      "title": "T9005: 95 minutes of drive time left",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9005",
            "reported_at": "{{local-3}}",
            "lat": 35.0456,
            "lon": -85.21,
            "speed": 0.0,
            "heading": 90,
            "ignition": true,
            "drive_min_remaining": 95
          }
        }
      ]
    },
    {
      "id": "RP-013",
      "partner": "roadpulse",
      "title": "T9006: 65 mph, sent as 104.6 km/h",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9006",
            "reported_at": "{{local-3}}",
            "lat": 35.2706,
            "lon": -85.8717,
            "speed": 104.6,
            "heading": 318,
            "ignition": true,
            "drive_min_remaining": 455
          }
        }
      ]
    },
    {
      "id": "RP-014",
      "partner": "roadpulse",
      "title": "T9007: at Jersey Pike, then 0, 0 ten minutes later",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9007",
            "reported_at": "{{local-3}}",
            "lat": 35.0456,
            "lon": -85.21,
            "speed": 0.0,
            "heading": 12,
            "ignition": true,
            "drive_min_remaining": 600
          }
        },
        {
          "after_ms": 600000,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9007",
            "reported_at": "{{local-3}}",
            "lat": 0.0,
            "lon": 0.0,
            "speed": 0.0,
            "heading": 12,
            "ignition": true,
            "drive_min_remaining": 600
          }
        }
      ]
    },
    {
      "id": "RP-015",
      "partner": "roadpulse",
      "title": "T9008: back in coverage after 50 minutes, newest reading first, older ones after",
      "match": {
        "call": "START"
      },
      "reply": null,
      "then": [
        {
          "after_ms": 0,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9008",
            "reported_at": "{{local-4}}",
            "lat": 35.912,
            "lon": -86.43,
            "speed": 101.2,
            "heading": 322,
            "ignition": true,
            "drive_min_remaining": 430
          }
        },
        {
          "after_ms": 350,
          "send": "POST /hooks/roadpulse/position",
          "body": {
            "unit": "T9008",
            "reported_at": "{{local-604}}",
            "lat": 35.793,
            "lon": -86.335,
            "speed": 103.9,

… (the rest is in the original file)
```
