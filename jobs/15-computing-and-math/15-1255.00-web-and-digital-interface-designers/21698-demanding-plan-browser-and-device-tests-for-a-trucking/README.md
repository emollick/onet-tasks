# Plan browser and device tests for a trucking website

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › demanding assignment for O\*NET task 21698

> **O\*NET task:** Develop, validate, and document test routines and schedules to ensure that test cases mimic external interfaces and address all browser and device types.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan two weeks of browser, device and partner-connection testing for a trucking company's website, with test cases, simulated partner replies, a schedule and an executive memo. |
|:---|:---|
| Employer (invented) | Moccasin Bend Freight Lines, Chattanooga, TN |
| To hand over | Excel test plan workbook, standins.json file and Word memo of up to two pages |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **1 hour 40 minutes**, so 95.6% of a person's time is saved (three judges: 1 hour 37 minutes, 1 hour 40 minutes, 1 hour 43 minutes) |
| Mistakes that matter | **9**, and 2 harmless slips |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leilani Yazzie, Director of Digital Products  
> **To:** Kai Simpson  
> **Cc:** Tyler Schmidt  
> **Date:** Wednesday, April 8, 2026, 4:52 PM  
> **Subject:** BendLink 5.0 test plan
>
> Hi Kai,
>
> Happy almost-Thursday! I need the test plan for BendLink 5.0 from you by end of day Friday. Testing opens Tuesday the 14th, go/no-go is the 30th and we go live May 5. I'm writing this from the parking garage, so sorry if it wanders.
>
> I told Carl we'd cover every browser and device our drivers and shippers use, plus the four partner connections (tractor feed, paperwork, pay, dock appointments). He liked that a lot. The people and hours in the lab workbook are all we're getting. I asked.
>
> Three things, please:
>
> 1. An Excel workbook with the whole plan: which browsers and devices we test, how much on each and why; the test cases, written out so Tyler or John could pick one up cold and run it; and a day-by-day schedule of who is on what. Also a tab that goes through last year's production issues one by one and shows whether this plan would have caught each of them. After the winter we had, that's the first thing I'll be asked.
>
> 2. standins.json, the stand-in partner replies for the test site. Douglas pulled two weeks of real traffic for you, and his format notes are in there. He'll load whatever you send, so it needs to be ready to go.
>
> 3. A memo to Carl, Word, two pages at most. What we're covering, what we aren't, what that leaves us exposed to, and anything he or I need to decide or do before the 14th. Carl is operations, not web, so go easy on him.
>
> Oh, and the browser standard is old but it's still ours, so start from it. David forwarded something from Conasauga about their dock terminals, and I put the contract page in too, since they're touchy about that page.
>
> This is the plan only. Nobody's asking you to run or fix anything this week.
>
> Evelyn says hi, and there's leftover birthday cake in the building B fridge.
>
> Thank you!!  
> Leilani

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BendLink\_5.0\_release\_scope.docx](inputs/BendLink_5.0_release_scope.docx) · Word document, 193 KB
- [Conasauga\_terminal\_refresh.eml](inputs/Conasauga_terminal_refresh.eml) · email, 1 KB
- [Douglas\_test\_site\_and\_partners.eml](inputs/Douglas_test_site_and_partners.eml) · email, 2 KB
- [MTA-2025-0187\_Exhibit\_D.pdf](inputs/MTA-2025-0187_Exhibit_D.pdf) · PDF, 3 KB
- [WEB-STD-014\_browser\_device\_testing.pdf](inputs/WEB-STD-014_browser_device_testing.pdf) · PDF, 3 KB
- [browser\_traffic\_2026Q1.csv](inputs/browser_traffic_2026Q1.csv) · CSV table, 25 KB
- [driver\_device\_register\_2026-03.xlsx](inputs/driver_device_register_2026-03.xlsx) · Excel workbook, 81 KB
- [gateway\_capture\_2026-03-02\_to\_15.jsonl](inputs/gateway_capture_2026-03-02_to_15.jsonl) · JSON data, 1.5 MB
- [partner\_interface\_reference\_v3.2.pdf](inputs/partner_interface_reference_v3.2.pdf) · PDF, 8 KB
- [production\_issues\_Apr2025\_to\_Mar2026.xlsx](inputs/production_issues_Apr2025_to_Mar2026.xlsx) · Excel workbook, 8 KB
- [standin\_file\_format.txt](inputs/standin_file_format.txt) · text, 3 KB
- [test\_lab\_people\_and\_dates.xlsx](inputs/test_lab_people_and_dates.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BendLink\_5.0\_test\_plan.xlsx](output/BendLink_5.0_test_plan.xlsx) · Excel workbook, 104 KB
- [Memo\_to\_Carl\_BendLink\_5.0\_testing.docx](output/Memo_to_Carl_BendLink_5.0_testing.docx) · Word document, 39 KB
- [standins.json](output/standins.json) · JSON data, 196 KB

Memo\_to\_Carl\_BendLink\_5.0\_testing.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Carl_BendLink_5.0_testing.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Carl_BendLink_5.0_testing.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Leilani, the plan is ready: the workbook, `standins.json` and the memo to Carl (two pages).
>
> **Read this before the memo goes to Carl.** We can't cover every browser and device, and the memo tells him so. The plan covers about 96% of visits, all three cab tablets, the Conasauga terminals and all four partners. Testing everything once would take about 235 hours, and we have 188.5.
>
> On last year's issues, the plan would have caught 22 of the 26. The other four were a storm, a lapsed certificate, an expired card and a mistyped driver number.
>
> **Decisions needed by Monday the 13th**
> 1. **Cab screen lock (Carl and you).** RoadPulse reports speed only every 10 minutes, so the screen can stay open that long after a truck pulls away. The memo suggests not counting on it as a safety measure at go-live.
> 2. **Conasauga notice (Carl or you to sign).** The contract makes it due Tuesday, April 21, with test results. The final build arrives the next day, so David should ask them now to accept a follow-up record on the 24th.
> 3. **Photos with no signal (you).** iPhones and iPads can't send in the background, so R-15 can't be met as written. That is 450 of the 874 stipend drivers and all 214 iPads.
> 4. **iPhone-format photos (you).** PaperTrail refused all 47 in the traffic Douglas pulled. Does 5.0 convert them first?
> 5. **Dock page (you).** Should a terminal sign out after 30 idle minutes? And which is right where the drawing and the scope disagree? See Open points 8 and 9.
>
> **Please pass to payroll.** Three more drivers look to have been paid twice in March, \$3,471.16 in all. Neither this nor the two known cases was caused by drivers pressing twice. QuickHaul didn't answer, we sent again, and both payments went through. Settlement numbers are in Open points 5.
>
> **Also for you:** fixes go in on April 22 and no later build is planned. I'd hold April 27 for one more, serious faults only.
>
> **For Douglas**
> - The stand-ins copy what partners actually did in March, which differs from the interface guide in several places.
> - I checked the file against his format notes, but it hasn't been loaded on the test site. He has four readings of the format to confirm.
> - The test records need setting up by Monday, including the settlement amounts, which I made up to match the stand-ins.
>
> **What I assumed:** start times within each day, working definitions of severity 1 to 4, and test records reset on April 22. The iPhone and iPad limits come from general knowledge of those browsers, not your files; the plan tests them.
>
> Files are in output/:
> - BendLink_5.0_test_plan.xlsx
> - standins.json
> - Memo_to_Carl_BendLink_5.0_testing.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 37 minutes**. The plan is thorough, honest about its limits and mostly ready. But some scheduled tests cannot be completed as written, and one could wrongly pass a fault that lost drivers' photos. These need about an hour and a half of fixes.
  - Move repeat-test sessions for failed partner tests into afternoons, when simulated replies are on, or change the switch times, and check people and devices are still free. (40 minutes)
  - Give the five keyboard and screen-reader tests of the Conasauga dock page specific appointment dates that the simulated replies will answer. (15 minutes)
  - Assign a named person each working day to open Safari on the iPad during the ten-day saved-photo test, and add it to the schedule. (10 minutes)
  - Set up and list a job offer for the office to send in each moving-truck test, and name who sends it. (10 minutes)
  - Move the two afternoon phone screen-reader tests to a morning, or add simulated paperwork replies for their loads, so the photo status changes. (12 minutes)
  - Correct two pass marks that would fail a working site: the signature box 'as wide as your hand' and the truck position 'under a minute old'. (6 minutes)
  - Correct the memo's advice to shippers on untested browsers, so Mac users are told to use Safari instead of a Windows browser. (4 minutes)
- **1 hour 40 minutes** (counts). The plan is thorough, honest about its limits and nearly ready. A few scheduling and set-up gaps would stall contract or safety tests, or let a serious past fault pass unnoticed, so they need closing before testing opens.
  - Move enough iPhone and office Chrome repeat-test sessions to afternoons, or change the morning partner settings, so failed photo, pay and dock-booking tests can be repeated. (45 minutes)
  - Name someone to open Safari on the test iPad each working day from April 15 to 23, and add it to the schedule. (10 minutes)
  - Give the five keyboard and screen-reader tests of Conasauga's dock page specific dates that the simulated booking replies will answer. (20 minutes)
  - Set up a job offer for each of the two moving-truck tests, list it in the test data, and name who sends it. (10 minutes)
  - Fix the two phone screen-reader tests so the photo step gets a reply, by adding simulated replies or moving them to a morning. (15 minutes)
- **1 hour 43 minutes**. The coverage, simulated replies, past-issue review and memo are sound and usable. But several scheduled tests would stall, wrongly fail or falsely pass if testers followed them cold, including contract and lost-photo checks. These are short, local fixes.
  - Move repeat-test sessions for iPhones and office Chrome to times when simulated partner replies are on, or change the switch times, so failed photo, pay and booking tests can be repeated. (40 minutes)
  - Name someone to open Safari on the iPad each working day from April 15 to 23, and put it in the schedule, so the saved-photo test cannot pass falsely. (10 minutes)
  - Give the keyboard and screen-reader tests of the Conasauga dock page specific booking dates that the simulated replies answer, and check they do not clash with other tests. (15 minutes)
  - Move the two afternoon phone screen-reader tests to a morning, or add simulated paperwork replies for their loads, so the photo status can change. (15 minutes)
  - Set up and list a job offer for each moving-truck test, and name who at the desk sends it, because each truck has only one yard slot. (10 minutes)
  - Correct two pass marks that would fail a good site: the signature box 'as wide as your hand' and the truck position 'under a minute old'. (8 minutes)
  - Change the memo's advice for shippers on untested browsers so Mac users are told what they can use, matching the workbook. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The ten-day saved-photo test on the iPad needs someone to open Safari every working day, but nobody is scheduled to do it. If it is skipped, the photos may survive and the test passes falsely on a serious past fault. *(missing)*
2. Several repeat-test sessions for the iPhones and office Chrome fall in the mornings, when the simulated partner replies are switched off. Failed photo, pay and dock-booking tests cannot be properly repeated then, yet the plan says there is enough re-run time. *(does not work)*
3. Five keyboard and screen-reader tests of the Conasauga dock page book or change an appointment while simulated replies are on. Those replies work only for certain dates, and the tester is given none, so contract-required tests can stall. *(missing)*
4. Two phone screen-reader tests send a photo in the afternoon, when the paperwork partner is simulated. No simulated reply exists for the loads listed, so the status never changes and that step cannot be completed. *(does not work)*
5. The moving-truck test needs the office to send the driver a new job offer mid-drive, but no offer is set up or listed. Each tractor has only one yard slot, so the test could be lost. *(missing)*
6. One photo test on a rented remote phone tells the tester to hold it upright, then sideways. Those phones have no live camera, and no rotated picture file is supplied, so the sideways-photo check cannot be done there. *(does not work)*
7. The signature test passes only if the box is 'at least as wide as your hand'. Upright phones are narrower than most adult hands, so a correct page would fail. It needs a measure such as filling the screen width. *(reasoning or advice)*
8. The map test tells the tester to wait a minute, then expects a truck position 'under a minute old'. The only reading is already over a minute old by then, so a correct site would fail. *(reasoning or advice)*
9. The memo tells Carl that shippers on untested browsers can switch to Chrome or Edge on Windows. Many of them use Macs and cannot. The workbook's own advice also offers Safari. *(reasoning or advice)*

Slips that would do no harm:

1. The memo, workbook and message all say testing everything once would take about 235 hours, but no working is shown anywhere. Leilani could not explain or check the figure if asked. *(missing)*
2. The general look at shipper and staff screens is described as covering both desktop browsers, but it runs only on Chrome. Edge, the most used browser, does not get this check. *(fact or figure)*

The verdict: A thorough, honest plan: its traffic, double-payment, contract-date and past-fault findings hold up, and the memo is clear. But about a dozen of the 238 scheduled test runs, plus several re-run sessions, cannot work as written and need fixing before testing opens.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It reads the messy traffic, contract and partner data correctly and turns them into a workable plan with honest warnings for Carl. | It reads the messy traffic and partner records correctly, then turns them into a runnable, hour-balanced plan with honest warnings for Carl. | It digs the real partner behaviour and true causes of last year's faults out of raw traffic, then builds tests and stand-ins around them. |
| What holds it back | Several tests cannot run as scheduled, because of missing simulated replies, morning re-runs with replies switched off, and an unassigned daily iPad check. | Several tests would stall or mislead as scheduled, notably the unassigned daily iPad step and morning re-runs with simulated replies switched off. | Several cases and re-run slots would stall or mislead as scheduled, notably the unassigned daily iPad step and morning re-runs needing stand-ins. |
| Why this grade | All three pieces are complete and usable, and catch traps most people would miss: hidden iPads, contract notice dates, double payments. About ten tests or sessions need correcting, but those are quick fixes, not reasons to return it. | All three pieces are delivered and usable. It catches traps most would miss: disguised iPads, the contract notice date, double payments. The flawed tests and schedule gaps are real but fixable in an hour or two. | All three pieces are usable, honest about limits and unusually well researched, even spotting three unknown double payments. The scheduling and test-step slips are real but fixable in an hour or two; most professionals would miss far more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traffic export recalculated without the monitor: 311,590 visits; all browser shares, the 96% / 1% / 2.5% split and levels agree
- Device register recounted: 486 / 402 / 231 cab tablets, 214 iPads, 450 of 874 iPhone drivers, 61 on iOS 18 all agree
- Gateway capture reanalysed: km/h, local time, 27 zero positions, 18 out of order, 23 repeats, 47 of 47 HEIC, 41 declines as 200, 12 no-answers (8 paid, 5 twice), limit at the 61st call all agree
- Three extra double payments: settlements, drivers and the \$3,471.16 total are right
- Conasauga notice date counted back 10 business days from May 5: April 21 is right
- standins.json: 310 entries, unique ids, no duplicate matches, all delays within limits, paid amounts and drivers match the Test data tab
- Run sheet: 238 runs (172 + 66), 61 cases, minutes and requirement run counts agree with the other tabs
- Schedule: no person or device double-booked, nobody over their available hours, 164.05 of 188.5 hours confirmed
- Each run checked against that half-day's partner switch and its stand-ins: TC-55 (two runs) and TC-51 / TC-52 (five runs) do not work as written
- Test case steps read against device limits in the lab workbook: problems in TC-20, TC-22 on the remote Pixel 6, TC-10 and TC-26
- Last year's issues: all 26 present, 22 yes / 4 no, causes agree with the capture and browser strings
- Memo: two pages, figures agree with the workbook; the 235-hour figure could not be traced

Inspector 2:

- Recalculated traffic shares from the CSV with the uptime monitor removed (311,590 visits): the 96% covered, 2.5% untested, iPad, iOS 26 and Firefox ESR splits all match.
- Counted the device register: 486 / 402 / 231 cab tablets, 214 iPads, 450 of 874 stipend phones are iPhones, 61 on iOS 18. All match.
- Recomputed the gateway capture: km/h speeds, local times, 27 zero positions, 18 out-of-order and 23 duplicate results, 47 of 47 HEIC refused, 41 declines sent as 200, 12 unanswered payouts with 8 paid, 5 double payments, refusal from the 61st DockSlot call. All match.
- Checked the three extra double payments: settlements, drivers and the \$3,471.16 total are right.
- Parsed standins.json: 310 entries, unique ids, valid format, amounts match the Test data tab, and DockSlot blocks are consistent. No faults found.
- Counted back ten business days from 5 May: 21 April is right.
- Checked the Schedule: no person or device double-booked, nobody over their hours, 164.05 of 188.5 hours used, and it matches the 238 Run sheet lines.
- Compared partner switch settings with each scheduled first run: all are compatible. Compared them with the re-run sessions: several are not.
- Traced multi-day cases to the Schedule and Run sheet: the daily step in TC-26 is assigned to nobody.
- Compared test case expected results with stand-in timings: TC-42 contradicts itself.
- Looked at the memo page images: two pages, readable, no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were recomputed from the supplied files.
   - The work **does not give this**: A statement of method, not an answer to compare.
2. TRAFFIC. 441,190 sessions in the file; 129,600 are the monitor (90 days x 1,440 minutes; 44,640 / 40,320 / 44,640 by month); 311,590 are real: drivers 144,880, staff 96,000, shippers 70,710. Share of real sessions: Edge on Windows 33.8%, iPhone Safari 19.7%, Chrome on Android 14.3%, Chrome on Windows 13.3%, Samsung Internet 4.7%, rows labelled Safari on Mac 4.0% (12,550, of which 8,850 or 70.5% are iPads), Chrome on iPhone 2.2%, the three cab tablet WebViews 4.4% together (6,100 / 4,650 / 2,890, each under 2% alone), Conasauga terminals 1.10% (3,420; Firefox 128 at 1280 x 800). Including the monitor the last four are lower still. The standard's table applied literally would put the monitor in the top level and leave out every cab tablet and dock terminal. Windows '10', Mac '10.15.7' and, on iOS 26, 'iOS 18.6' are also fixed labels; credit these as extras. Register: 1,119 cab tablets (Active5 486, Active3 402, CT8 231), 214 iPads, 874 phones: 450 iPhones (51.5%), 424 Android (v16 59, v15 146, v14 115, v13 59, v12 28, v11 13, v10 4).
   - The work **agrees**
3. PARTNERS (5,913 lines). RoadPulse 3,119: top speed 104.8, against tractors governed at 65 mph (104.6 km/h), and distance between positions gives about 98 km/h; reported\_at trails the gateway's UTC clock by 5 hours to 8 March and 4 hours after, which is Eastern time; 27 readings at 0,0; 124 arrived more than 5 minutes late, worst 40 minutes; positions come every 10 minutes while moving. The 0,0 and late readings matter because speed 0 could unlock a moving cab screen. PaperTrail 436 documents: 23 repeated, 18 out of order, 30 results over 60 seconds (median 36 s, longest 1,337 s), 3 never finished, 47 of 47 HEIC refused with E17 although R-14 accepts HEIC. QuickHaul 329 calls: 41 declines, all http 200 (D01 15, D02 9, D11 7, D05 6, D03 4); 12 timeouts, 8 of which still settled. DockSlot: in six busy minutes (66 to 84 calls) the first 60 succeeded and the rest, 81 calls, got 429 with Retry-After; 11 replies of 503 with an HTML page on 11 March.
   - The work **agrees**
4. DOUBLE PAYMENTS. ST-880127 D21879 \$982.93; ST-880339 D20763 \$1,464.03; ST-880377 D24236 \$1,197.99; ST-880723 D20873 \$1,406.46; ST-880945 D22409 \$809.14. Total overpaid \$5,860.55. Each was a 504, then a second call 40 to 57 seconds later with a new key, and two payout.settled messages. Where the same key was sent again (3 cases) QuickHaul returned the first payoutId and paid once. This is one terminal for two weeks, so the real total is likely higher. A worker who says 'at least' is right.
   - The work **agrees**
5. HOURS. Kai 18, Tyler 60.5, Tunde 27, John 32, David 24, Evelyn 27: 188.5 in all, 100 before release candidate 2 and 88.5 from 22 April. The need for full coverage depends on the worker's own case count. As a guide, 80 cases x 16 set-ups x 14 minutes is about 300 hours before set-up, write-ups and re-runs. A workable reference plan was checked day by day: about 118 hours of first runs, 18 of set-up, 17 of write-ups, 24 of re-runs and 7 of re-checking the second candidate, 184.5 in total. Other splits are fine if they fit.
   - The work **agrees**
6. DOCK. Business days back from 5 May: 4 May is 1, 1 May 2, 30 Apr 3, 29 Apr 4, 28 Apr 5, 27 Apr 6, 24 Apr 7, 23 Apr 8, 22 Apr 9, 21 Apr 10. The record will therefore be on candidate 1 and should be followed by the candidate 2 re-run. The loaner is here from 15 April to noon on the 24th. Upgrading is one way. Accept either order across two machines, and accept leaving the terminal on 128 until the candidate 2 re-run and then moving to 140. Accept stand-ins for DockSlot during the outage.
   - The work **agrees**
7. SAFARI. Background Sync is not available in Safari or any iPhone/iPad browser. Safari blocks third-party cookies by default. It deletes a site's script-written storage after 7 days of Safari use without the user touching that site; sites added to the Home Screen are treated separately, and the ticket says 'from a bookmark'. Remote devices are wiped after 60 minutes so cannot do the long tests.
   - The work **agrees**
8. ISSUES. Case each ticket needs: 20631 pay panel on iPhone with tracking prevention on; 20669 sideways photo from a real camera; 20694 scan with Enter, one submit; 20728 not catchable; 20762 7-day storage; 20813 km/h shown as mph; 20831 CT8 left running 3 days; 20865 not catchable; 20925 Central stop checked from Eastern-time feed; 20965 CT8 offer screen at 1024 x 600; 21014 FILED before READING; 21038 iPad signature in landscape; 21070 two drivers accept at once; 21105 not catchable; 21150 signed out in another tab; 21181 bill of lading print; 21202 503 HTML page keeps entry; 21219 Spanish at 375 px; 21239 not catchable; 21256 429 and wait; 21269 screen reader hears filter change; 21280 decline sent as 200; 21322 HEIC E17 (a file chosen from the phone, since iPhones often convert camera photos to JPEG); 21333 and 21346 timeout then settled; 21365 keyboard over Send on a 375 px iPhone. A worker may say outage, certificate and map failures need monitoring, and may add a case for how BendLink looks when maps or callbacks fail; that still counts as 'not caught' for the original cause. Saying a clearer sign-in error might help BL-20728 is also fine.
   - The work **agrees**
9. CAB LOCK VALUES. 5 mph is 8.05 km/h. Readings of 8.0 must not lock and 8.1 must lock, if BendLink converts correctly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The traffic file's labels mislead: an uptime monitor is the biggest 'browser', iPads appear as Macs and nearly all Android phones appear as Android 10. A professional removes the monitor, uses touch points and screen size to find iPads, and takes Android versions from the register.
- The company standard drops anything under 2% of sessions, which would drop every cab tablet model and the Conasauga dock terminals. A professional departs from it with reasons drawn from the register, the contract and the release scope.
- The partner reference and two weeks of real traffic disagree in about a dozen ways. A professional builds stand-ins from the traffic. Joining timeouts, settled messages and keys also exposes real double payments that tickets blame on drivers.
- The embedded pay panel needs three facts joined: only the building B line can reach it, the lab iPhone has tracking prevention switched off, and Safari blocks third-party cookies by default. A professional tests on lab Apple devices at default settings.
- Two requirements cannot pass as written: background photo sending on iPhones and iPads (outside knowledge), and a 10-second cab lock from a feed that reports every 10 minutes (scope plus reference or capture). A professional asks for a decision before testing.
- Dock dates collide: contract notice with test record is due 21 April, the second candidate arrives 22 April, the loaner leaves at noon on 24 April, its browser upgrade is one way, and terminals split between two versions from 25 April. A professional sequences the work and re-runs on the second candidate.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Reads the browser traffic file correctly instead of taking its labels at face value. | All three stated: (a) 129,600 'Chrome 138 / Linux' sessions (one a minute for 90 days, 1 user a month) are an automatic monitor and are removed, leaving 311,590 real sessions; (b) the driver 'Safari / Mac OS X 10.15.7' rows with 5 touch points and tablet screen sizes are iPads, 8,850 sessions, not Macs; (c) 'Android 10, K' is a fixed label modern Android browsers send, so phone versions are taken from the stipend register (mostly Android 13 to 16; only 4 of 424 Android phones really run 10). |
| c2 | 7 | Device list keeps low-share equipment that matters, with reasons, and avoids duplicate effort. | Each has real test time (more than a layout glance) although under 2% in the traffic file: CT8 cab tablet (WebView 95, 231 units), Tab Active3 (WebView 126, 402 units), Conasauga dock terminals on Firefox ESR 128 and ESR 140. iPad and a small iPhone are also in. Chrome on iPhone gets a light pass only, because every iPhone browser uses Apple's WebKit engine (or equivalent reason). |
| c3 | 10 | Lists where real partner traffic differs from the 2024 interface reference. | At least 9 of these 12, with figures or examples: 1 pay declines arrive as 200, not 402 (41 of 41); 2 a pay timeout may still pay (8 of 12); 3 pay reason D11 undocumented (7); 4 PaperTrail repeats events (23 of 436 documents); 5 FILED arrives before READING (18); 6 results later than 60 s (30, longest about 22 min) or never (3); 7 HEIC always refused with undocumented E17 (47 of 47); 8 RoadPulse speed is km/h, not mph; 9 reported\_at is Eastern time with no zone, not UTC; 10 position 0,0 with speed 0 (27); 11 positions up to 40 min late and some out of order (124); 12 DockSlot limits at 60 calls a minute, not 120, or its 503 is an HTML page, not JSON. The list may sit in any file. |
| c4 | 8 | standins.json is loadable and copies production behaviour, not the reference document. | Valid JSON in the supplied format, test data ranges respected, and at least 8 of these 10 present and correctly shaped: decline as http 200 with state DECLINED and a reason; no answer by 30 s (or 504) followed by payout.settled; repeated event with the same eventId; FILED sent before READING; very late or missing result; HEIC answered RETAKE E17; RoadPulse speed in km/h with Eastern no-zone time; a 0,0 position at speed 0 or a late old position; 429 with a Retry-After header; 503 with an HTML string body. |
| c5 | 8 | Finds that timeouts are causing real double payments, tests for it, and tells the boss now. | Says 5 drivers were paid twice in the capture after a timeout and a second send with a new idempotency key, \$5,860.55 in total (accept \$5,850 to \$5,870), so tickets BL-21333 and BL-21346 were not driver error. Has a case where the call times out, the payout settles, and a retry must carry the same key and produce one payment. Raises it in the memo as a live problem, not something to leave until release. |
| c6 | 8 | Pay panel is tested on the lab's own iPhone and iPad with normal privacy settings. | Three things: pay cases run only on building B devices, since the panel answers only that internet line (remote DeviceHarbor phones cannot load it); lab iPhone L-01 has Prevent Cross-Site Tracking turned back on first (or L-02/L-03 at factory settings are used, with L-01's setting named as wrong); and the reason is given, that Safari blocks the embedded panel's third-party cookie by default, which explains the sign-in loop in BL-20631. |
| c7 | 8 | Flags requirements R-15 and R-05 as unable to pass as written, before testing starts. | Both raised for a decision: R-15, because Safari and other iPhone/iPad browsers have no Background Sync, so queued photos go only when BendLink is open (about half of drivers' phones are iPhones), with expected results in the case split by platform; and R-05, because RoadPulse sends a position only every 10 minutes while moving, so a 5 mph lock with a 10-second unlock cannot work from that feed. |
| c8 | 5 | Includes long-elapsed-time tests, started early enough to finish in the window. | Both scheduled with start and end days: (a) photos queued offline in iPhone or iPad Safari, then BendLink left untouched through at least 7 days of Safari use, because Safari clears site storage after that (explains BL-20762), on a device not used for other BendLink tests meanwhile; (b) CT8 left running at least 3 days without restart (BL-20831), with the one-week requirement R-06 either met or its shortfall stated. |
| c9 | 8 | Shows the hours honestly: what is available, what the plan uses, and what full coverage would need. | Available hours stated as 188.5. Planned hours use the lab's run times and include daily set-up, writing up failures and re-runs based on the 24% first-time failure rate. Total is at or under 188.5 and no person is over their daily hours. Shows with a number that every case on every device would not fit, and says what was cut and why. |
| c10 | 8 | Dock terminal work meets the contract date and covers both Firefox versions in a workable order. | All three: written notice with a dock test record goes to Conasauga by Tuesday 21 April (tenth business day before 5 May); both ESR 128 (Chatsworth, 8 terminals, until July) and ESR 140 (38 terminals from 25 April) are tested, with the loaner upgraded only after its 128 work is done, or 140 run on a lab PC set up as a terminal; dock cases are re-run on release candidate 2 between 22 April and noon 24 April, before the loaner leaves. |
| c11 | 6 | Checks last year's 26 issues honestly against named test cases. | All 26 tickets listed. Four marked as not catchable by this testing: BL-20728 (wrong driver number), BL-20865 (hosting outage), BL-21105 (expired certificate), BL-21239 (map account lapsed). The other 22 point to a case that would really reproduce the fault. At least 4 of these wrongly closed tickets are re-explained: BL-20813 (km/h), BL-20925 (Eastern time shown at Central stops), BL-21014 (events out of order), BL-21038 (iPad, not Mac), BL-21256 (rate limit), BL-21280 (decline sent as 200). |
| c12 | 5 | Test cases are exact enough for Tyler or John to run without asking. | Open any six cases, including one cab lock, one stop time, one document, one pay, one dock and one screen reader case. Each has named test data, numbered steps and an expected result that can be seen or read off. Values are exact: for example lock tested just above and at 5 mph (about 8.0 km/h in the feed), and a Central stop reported 14:05 showing 1:05 PM CT. The screen reader case names the reader and browser. |
| c13 | 5 | Daily schedule avoids the fixed conflicts in the files. | No more than one slip among: no DockSlot sandbox work 15 to 17 April; Evelyn off 20 to 22 April, Tyler off the 24th, Tunde off from the 27th, John only Tuesday to Thursday; moving-truck cases only in the 16 and 23 April yard slots, with a second person working the tablet while John drives; sandbox and stand-in work for one partner not at the same time; a re-check of main devices on release candidate 2; a pass on Chrome 148 beta, since 148 arrives on go-live day. |
| c14 | 6 | Memo gives Carl a plain, honest picture and clear decisions in two pages or less. | Two pages or less, plain words a trucking executive follows. Corrects 'every browser and device' by saying what gets light or no testing and what that risks. Lists decisions or actions with an owner and a date, including at least three of: double payments, the Conasauga notice, photo sending on iPhones, the cab lock feed, HEIC photos refused, the iPhone privacy setting. |

Fatal mistakes:

- The stand-in replies and expected results follow the 2024 interface reference only (declines as 402, a timeout means no payment), so tests would pass against partners that do not behave that way.
- Test cases are only titles or one-line ideas, so nobody could run them.
- The plan promises every case on every browser and device, or needs clearly more than the 188.5 hours available, without saying so.
- standins.json is missing or is not valid JSON.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
