# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_Letter\_Ruben\_Morales.docx

[Open the file](output/Cover_Letter_Ruben_Morales.docx) · Word document, 38 KB

**Pond River Controls, Inc.**

Livermore, Kentucky

19 May 2026

Ruben Morales, Live Production Technology Manager  
Tradewater Farms, LLC, Providence, Kentucky

Dear Ruben,

The standard and the workbook are with this letter. Here are your answers, from our records as they stood on 18 May.

**5.8 is not ready.** Our old procedure would let it go today. The new standard stops it, for four reasons:

- A screen change made after the full test also touched the timers that run fan stages and alarm calls.

- 38 tunnel tests, wind-chill among them, have not been run on the rev D board. You have 91 of those.

- With the power out, the alarm call to the second contact failed 3 times in 14 tries. No cause was found.

- Two known faults were put off to a later version. After a short brown-out, a rev D house can come back on factory fan stages. And once a grower acknowledges a door or feed alarm, a high-temperature alarm in the next 30 minutes is not called out.

**July: not in every house.** If the code work starts tomorrow and nothing else turns up, 5.8 could start going into up to 40 first houses from about 15 June. They would run it for about one flock. The rest would follow from mid-August and finish in early October. Even if 5.8 were ready today, 42 of your houses have no empty day between now and 1 July, so C-5(c) has to change.

Please keep the other houses on 5.6 this summer. It has run 30,136 house-days in tunnel without a Class A Event in that mode. It has two known faults that good habits keep away. Please ask your growers to confirm day 1 on the panel at every placement, or the high-temperature alarm can sit 9 F too high. And have them change a setpoint once, not several times in a minute, or minimum vent can miss cycles.

**Bradley's two a year: the standard does not show you will get it, and no test can.** Proving it at 95 percent would take all 412 houses a year and a half without one event, or our benches 38 years. Going by the releases the standard would have let go, I would expect about 1.5 a year across your houses, and it could be as high as 2.4. Even at 1.5, about one year in five would go over two. C-4 as drafted would block every release, fixes included. The workbook has suggested wording for Bradley and our management to settle. Our management has not agreed to it yet.

**The trial.** Of 15 past releases the standard stops six: 4.8, 4.9, 5.1, 5.2, 5.3 and 5.4. Those had 50 of the 63 Class A Events. On 4.9 and 5.3, what it stops them for caused no event. It lets nine go, and six of those still had 13 events between them. I wrote it knowing this history, so 5.8 is its first fair test. 5.4 was the version in Josiah Diaz's house in February of last year. It had a late screen change that upset the fan arithmetic, and this standard would have stopped it.

**What I need from you:** your agreement to the first-house stage, and 40 houses for it. The workbook's house list shows 43 that fit. And Bradley's word on C-3 to C-6 before anyone signs.

Thank you for trusting us with this. I will gladly take you up on lunch.

Sincerely,

Quality, Pond River Controls, Inc.

## Exhibit\_D\_Release\_Readiness\_Standard.docx

[Open the file](output/Exhibit_D_Release_Readiness_Standard.docx) · Word document, 44 KB

PR-40 House Controller Software. Supply Agreement TW-2026-017 between Pond River Controls, Inc. ("Seller", "Pond River") and Tradewater Farms, LLC ("Buyer", "Tradewater"). Draft 1, May 2026, for signature with the Agreement.

#### D-1 The rule

This standard says what must be true before a Release goes into Tradewater's Houses, how that is measured, who decides, and what happens when something has to go out in a hurry. The words defined in Exhibit C mean the same here.

**A Release goes into up to 40 first houses only when it has passed Checks 1 to 5. It goes into the rest only after the first houses have run clean for about one flock, which is Check 6. The Quality lead signs for each step.** No pass rate, date or customer promise takes the place of a check.

#### D-2 Words used here

| **Word**           | **What it means**                                                                                                                                                                                                                                                                               |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Build**          | One exact version of the program, with its own number. Change one line and it is a new build.                                                                                                                                                                                                   |
| **Control code**   | Any part of the program that ventilation, heating, alarm, sensors or restart after a power loss depends on. Annex 1 lists the files. The file decides it, not the label the developer gave the change.                                                                                          |
| **Control test**   | Any test of ventilation, heating, alarm, sensors or power. There are 262 today. Those marked critical are the ones a hurry release must run as a minimum.                                                                                                                                       |
| **Full test**      | Every test, run on every board in service. It takes ten working days.                                                                                                                                                                                                                           |
| **Start-up set**   | 27 short tests that show a build starts and its main parts run. Useful, but never a stand-in for control tests.                                                                                                                                                                                 |
| **Board**          | The controller's hardware: rev B, rev C or rev D. Tradewater has all three.                                                                                                                                                                                                                     |
| **Class A fault**  | A known fault in the Software that could cause a Class A Event if nobody stepped in. Judge it by what it could do in a House with birds. It does not matter whether birds have died, what level was typed on the report, or whether there is a way around it. If in doubt, treat it as Class A. |
| **Bird house-day** | One House with birds in it for one day.                                                                                                                                                                                                                                                         |

#### D-3 The path of a Release

[TABLE]

If any check is not met, the Release waits. If code has to change, there is a new build, and the checks start over for what changed (see Check 1).

#### D-4 The six checks

[TABLE]

**Other tests.** A gap or failure in portal, screens, feed, lighting or water does not stop a Release by itself. The Quality lead and the Engineering Director may accept it together, in writing, and it goes on the list given to Tradewater.

#### D-5 Who decides

| **Who**                              | **What they do**                                                                                                                                  |
|--------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **Quality lead, Pond River**         | Runs the checks and makes Decision 1 and Decision 2. A "no" from the Quality lead is final.                                                       |
| **Engineering Director, Pond River** | Must also sign every "yes". Cannot turn a "no" into a "yes".                                                                                      |
| **Firmware, Pond River**             | Writes the changes, lists every file touched, finds causes. Does not decide.                                                                      |
| **Field Service, Pond River**        | Installs, and watches the first houses with Live Production. Any technician may stop an install on the spot.                                      |
| **Sales, Pond River**                | Has no part in the decision and may not ask for an exception.                                                                                     |
| **Live Production, Tradewater**      | Agrees the first houses. Agrees before any work with birds in the House. May decline a Release that does not meet this standard (Exhibit C, C-7). |

**Nobody may waive Checks 1 to 6.** If one cannot be done because a bench, a chamber or a person is not there, the Release waits. The person who signs must not have written any of the change. Pond River names a deputy in writing for when the Quality lead is away. The deputy may not come from Firmware or Sales.

#### D-6 Going into the Houses

- A Release is installed only in an empty House, after catch and before the next placement. Pond River's crews can do about 25 Houses a day.

- **First houses.** Up to 40, agreed with Live Production. They must include every board Tradewater has. Each must have a backup thermostat and a separate alarm dialer, both tested within the 30 days before installation.

- **The way back.** Before Decision 1, going back to the version now in the Houses has been tried on every board, with the grower's settings kept.

- **After each install** the technician and the grower check the stage table, the setpoints and one test call to each contact before birds are placed.

- **If a Class A Event happens on the new version, or a Class A fault is found in it,** installing stops everywhere that day. Pond River tells Live Production how to keep the birds safe. It starts again only with a build that has passed Checks 1 to 5, and the 1,500 bird house-days start again from zero.

#### D-7 When something has to go out in a hurry

A **hurry release** fixes one Class A fault that is already in Houses. It is never for a new feature, a date or a sale. It follows the steps below in place of the full test and first houses. Nothing goes out without them.

| **When**                    | **What happens**                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **First 24 hours**          | Pond River tells Live Production which Houses have the fault and how to keep the birds safe: run by hand, set the backup thermostat, or go back to the version before. Installing that version stops. **The birds are made safe first; the fix comes second.**                                                                                                                                        |
| **Finding the cause**       | Firmware finds the cause and shows the fault happening on a bench. This can take longer than the rest put together. Pond River gives Live Production an update every working day.                                                                                                                                                                                                                     |
| **Fix built**               | One fix and nothing else in the build. A second person reads the change. Every file touched is checked against Annex 1.                                                                                                                                                                                                                                                                               |
| **Four working days**       | The fault is shown on the old build and shown gone on the new one. Every critical control test in every group Annex 1 gives for those files is run on every board. The start-up set is run for the rest. Checks 1 to 4 hold for what was run. Any older Class A fault still in the build is listed for Tradewater. Benches run day and night, and a hurry release has first call on the test chamber. |
| **Decision**                | The Quality lead decides the same day the tests finish, and the Engineering Director signs. If it cannot wait for the meeting, by telephone and then in writing.                                                                                                                                                                                                                                      |
| **First day of installs**   | Not more than 25 Houses. Houses with the fault, with birds, and with no backup thermostat or separate dialer go first. With birds in the House, Live Production must agree and a technician must be on the farm.                                                                                                                                                                                      |
| **Next morning**            | Field Service looks at the alarm and fan records of those Houses. If they are clean, the rest go ahead.                                                                                                                                                                                                                                                                                               |
| **Within ten working days** | The remaining control tests are run on the same build. Pond River tells Live Production in writing why the fault got through and what has changed so that it will not happen again.                                                                                                                                                                                                                   |

If four working days is too long to wait, the steps that keep birds safe carry on. They are not a reason to ship an untested fix. Pond River's hurry releases of March 2023, June 2024 and February 2025 each ran the critical tests this section asks for in four days.

#### D-8 What Tradewater is told, and records

- **Before any install:** a signed Release Readiness Record (Annex 2), at least two working days ahead. For a hurry release, the same day and before the first House.

- **Each quarter:** Class A Events, bird house-days, the version in every House, and every open fault in control code with how it was judged.

- **Kept for the life of the Agreement:** the test log with every try, the list of changes and files, the fault list as it stood on the day, and the signed record. Each fix in the change log carries its fault number.

#### D-9 What this standard does not promise

It keeps out releases that were changed after testing, were not fully tested, or have a known serious fault. It will not catch every fault, and first houses show up only faults that are fairly common. No test can show beforehand that a Release will stay within the figure in C-3. Whether that figure is met is shown only by counting events in the field, under D-8.

#### D-10 Changes and signature

Pond River and Tradewater look at this standard together once a year, and after any Class A Event on a Release that had passed it. Changes are in writing and signed by both. For the PR-40 in Tradewater's Houses it takes the place of Pond River procedure QP-14.

[TABLE]

#### Annex 1 What counts as control code

From Pond River note EN-112, issue 6. A file not listed here counts as control code.

| **Files**               | **What they do**                                               | **Test groups to run if changed**      | **Control code?**                             |
|-------------------------|----------------------------------------------------------------|----------------------------------------|-----------------------------------------------|
| vent/                   | Fans, minimum vent timer, inlets, tunnel, cool cells           | Ventilation                            | Yes                                           |
| heat/                   | Brooders, heaters, heat and vent interlock                     | Heating                                | Yes                                           |
| alarm/                  | Limits, alarm queue, horn                                      | Alarm                                  | Yes                                           |
| sensor/                 | Probes, house average, static pressure                         | Sensors, ventilation, heating, alarm   | Yes                                           |
| power/                  | Restart, settings recovery, battery                            | Power                                  | Yes                                           |
| comm/dialer.c           | Places the alarm call                                          | Alarm, portal                          | **Yes**, though it sits with the portal files |
| shared/units.c          | Temperature and pressure arithmetic                            | Sensors, ventilation, heating, screens | **Yes**                                       |
| shared/timer_wheel.c    | All timed actions: stage delays, repeat calls, screen time-out | Ventilation, alarm, feed, screens      | **Yes**                                       |
| shared/config_store.c   | Reads and writes saved settings                                | Power, ventilation, heating            | **Yes**                                       |
| shared/ring_buffer.c    | Sample and message buffers                                     | Sensors, portal                        | **Yes**                                       |
| shared/strings.c        | Panel and portal wording                                       | Screens, portal                        | No                                            |
| comm/ (all other files) | Portal, house network, history                                 | Portal                                 | No                                            |
| ui/                     | Panel screens                                                  | Screens                                | No                                            |
| feed/, light/, water/   | Augers, dimmers, meters                                        | Feed, lighting, water                  | No                                            |
| docs/, tools/           | Notes, guides, build scripts                                   | None                                   | No                                            |

#### Annex 2 Release Readiness Record

One page for each Release. Filled in by the Quality lead and sent to Live Production before any install.

| **Release**                      |     | Build to be installed |     |
|----------------------------------|-----|-----------------------|-----|
| **Build that had the full test** |     | Full or hurry release |     |
| **Test dates**                   |     | Boards tested         |     |

[TABLE]

| **Gaps accepted in portal, screens, feed, lighting or water, and why** |     |
|------------------------------------------------------------------------|-----|
| **Going back to the version before: tried on which boards, and when**  |     |

| **Decision**                           | **Go or no go** | **Quality lead, name and date** | **Engineering Director, name and date** |
|----------------------------------------|-----------------|---------------------------------|-----------------------------------------|
| **1. First houses (or hurry release)** |                 |                                 |                                         |
| **2. Every other House**               |                 |                                 |                                         |

| **Live Production, Tradewater**                                      |
|----------------------------------------------------------------------|
| Received on: First houses agreed (list attached): Declined, and why: |

## PR-40\_Release\_Trial\_Workbook.xlsx

[Open the file](output/PR-40_Release_Trial_Workbook.xlsx) · Excel workbook, 114 KB

**Sheet: Summary**

| PR-40 release readiness: the standard tried on past releases and on 5.8 |   |   |
|---|---|---|
| Goes with Exhibit D, Release Readiness Standard. From Pond River Controls' records to 30 April 2026 and the 5.8 file and house list as they stood on 18 May 2026. |   |   |
| The short of it |   |   |
| Question | Answer | In a few words |
| 5.8 today | Stop | It fails Checks 1 to 4. A late change to the timers, 38 tunnel tests not run on rev D, an alarm call failure with no cause found, and two known faults that could leave birds without fans or without an alarm call. |
| Every house by 1 July | No | First houses from about 15 June at the earliest. Every house by about early October. Stay on 5.6 this summer. |
| Two events a year | Not shown | No test can show it. The releases this standard would have let go had a rate of about 1.5 a year over your houses, and it could be as high as 2.4. |
| Past releases stopped | 6 of 15 | 4.8, 4.9, 5.1, 5.2, 5.3 and 5.4. They had 50 of the 63 Class A Events. On 4.9 and 5.3 the reason for stopping caused no event. |
| Past releases let go | 9 of 15 | 4.6, 4.7, 4.8.1, 5.0, 5.2.1, 5.4.1, 5.5, 5.6 and 5.7. Six of them had 13 Class A Events between them. The checks lower the number. They do not bring it to nothing. |
| What is on each sheet |   |   |
| Sheet |   | What it shows |
| Past releases |   | The trial: each release, the four checks, and how it did in the field. |
| 5.8 today |   | The same checks on 5.8, with what clears each one. |
| 5.8 and July |   | House counts and the earliest schedule. You can change the dates. |
| Two a year |   | Bradley's figure, worked through. |
| Exhibit C points |   | Clauses that need to change before signing, with suggested wording. |
| Check 1 late changes |   | Every change made after the full test. |
| Check 2-3 tests |   | Tests not run, and failures with no cause. |
| Check 4 known faults |   | The faults behind the Class A Events, and the open ones in 5.8. |
| Field events |   | Every software case in ventilation, heat and alarm, with the Class A count. |
| House-days |   | Days in service by version. |
| House list |   | Your houses with their empty days. |
| What I assumed |   |   |
| •  Class A is counted as Exhibit C words it: software, birds in the house, ventilation, heat or alarm, ten minutes or longer, second reports left out. Birds do not have to be lost. |   |   |
| •  I took Field Service's cause as it stands. If a software case was put down to hardware or power, it is not counted here. |   |   |
| •  Field Service records start on 1 Sept 2022, so the first weeks of 4.6 are missing. |   |   |
| •  A house is empty from the day after catch to the day before placement. |   |   |
| •  The hotfixes are judged by the hurry rules in D-7, the others by the full rules. |   |   |
| •  Most fixes in our change log do not carry a fault number, so "fixed in" is taken from the fault system and I could not trace every fix to its change. The standard asks for the number from now on. |   |   |

**Sheet: Past releases**

| Every release since 4.6, put through the standard, next to how it did in the field |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Checks 1 to 4 are scored from our own records. Check 5 (a test for each change) and Check 6 (first houses) are not scored: we kept no list tying changes to tests, and there were no first houses. See the notes below the table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All 15 past releases went out under our old procedure, 7 of them with an exception signed off. Events are counted by the version in the panel that day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Release | Type | Went out | Old pass rate, % | Old exceptions | Check 1 same build | Check 2 nothing left out | Check 3 no mystery failure | Check 4 no known Class A fault | The standard says | Why | Bird house-days | Class A Events | Events per 100,000 bird house-days | Birds lost in those events | Of which Tradewater events |
| 4.6 | Full | 2022-06-13 | 97.9 | 4 water cases, no meter | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 45928 | 2 | 4.3546 | 0 | 0 |
| 4.7 | Full | 2022-10-10 | 98.3 | None | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 54782 | 2 | 3.6508 | 0 | 0 |
| 4.8 | Full | 2023-01-16 | 98.8 | None | Stop | OK | OK | Stop | Stop | Brooder control was changed after the full test. A failed-probe fault reported in Nov 2022 was still in it. | 9226 | 11 | 119.228 | 600 | 2 |
| 4.8.1 | Hurry | 2023-03-03 | 100 | None | OK | OK | OK | OK, old faults listed | Let go | One fix only. Every critical heat test was run on both boards. | 80648 | 0 | 0 | 0 | 0 |
| 4.9 | Full | 2023-05-15 | 97.7 | 16 heat cases rev B, load bank failed | OK | Stop | OK | OK | Stop | 16 heat tests on rev B never ran. | 79724 | 2 | 2.5087 | 0 | 0 |
| 5.0 | Full | 2023-08-28 | 95.4 | 9 lighting cases, rig on loan | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 70192 | 2 | 2.8493 | 0 | 1 |
| 5.1 | Full | 2023-11-13 | 99.6 | 30 tunnel cases on B and C, chamber out for repair. Code read through instead | OK | Stop | OK | OK | Stop | 60 tunnel tests never ran. The code was read through instead. | 98751 | 0 | 0 | 0 | 0 |
| 5.2 | Full | 2024-03-04 | 98.6 | Same 30 tunnel cases, chamber still out | OK | Stop | OK | OK | Stop | The same 60 tunnel tests, carried over again. | 57564 | 16 | 27.7951 | 1145 | 5 |
| 5.2.1 | Hurry | 2024-06-07 | 100 | None | OK | OK | OK | OK | Let go | One fix only. Every critical ventilation test was run on both boards. | 154229 | 3 | 1.9452 | 0 | 0 |
| 5.3 | Full | 2024-09-09 | 97.4 | None | Stop | OK | OK | Stop | Stop | The minimum vent timer was changed after the full test. The SD card restart fault was still in it. | 132749 | 2 | 1.5066 | 0 | 0 |
| 5.4 | Full | 2025-01-13 | 99.2 | None | Stop | OK | OK | Stop | Stop | A change labelled as a screen change also altered the temperature arithmetic the fans use, after the full test. Three known Class A faults were still in it. | 12259 | 19 | 154.988 | 21930 | 3 |
| 5.4.1 | Hurry | 2025-02-21 | 100 | None | OK | OK | OK | OK, old faults listed | Let go | One fix only. Every critical ventilation, heat and sensor test was run on all three boards. | 98860 | 0 | 0 | 0 | 0 |
| 5.5 | Full | 2025-04-07 | 98.5 | 6 panel cases rev B | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 88046 | 1 | 1.1358 | 1400 | 0 |
| 5.6 | Full | 2025-06-02 | 98.1 | 7 portal cases, test server down | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 277538 | 3 | 1.0809 | 600 | 1 |
| 5.7 | Full | 2025-12-08 | 98.8 | None | OK | OK | OK | OK | Let go | Nothing in Checks 1 to 4 stops it. | 105202 | 0 | 0 | 0 | 0 |
| 5.8 | Full | Not out | 99.1 | 38 tunnel cases rev D, chamber booked | Stop | Stop | Stop | Stop | Stop | See the sheet "5.8 today". | 0 | 0 |   | 0 | 0 |
| Totals for the 15 past releases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What the standard says |   |   | Releases | Bird house-days | Class A Events | Events per 100,000 | Birds lost |   |   |   |   |   |   |   |   |
| Stop |   |   | 6 | 390273 | 50 | 12.8115 | 23675 |   |   |   |   |   |   |   |   |
| Let go |   |   | 9 | 975425 | 13 | 1.3328 | 2000 |   |   |   |   |   |   |   |   |
| All 15 |   |   | 15 | 1365698 | 63 | 4.613 | 25675 |   |   |   |   |   |   |   |   |
| What to make of it |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  The pass rate told us nothing. 5.1 and 5.4 had the two best pass rates of any full release before 5.8. One carried the tunnel fault and the other had the worst field record of all. The 95 percent line never stopped anything; the lowest rate was 95.4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  Three faults (4.8, 5.2 and 5.4) caused 46 of the 63 events. In each case the standard stops the release for the very change or the very tests that let the fault through. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  17 events came from other faults and these four checks would not have kept them out. 4 were in code older than 4.6, 1 in a 4.6 change, and 12 in changes made from 4.7 to 5.6. In that time no new test was added: the same 434 were run on 4.6 and on 5.7. Check 5 is aimed at those 12. Scored … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  "Stop" means the release would have waited while a test was run or a fault fixed. It does not prove the extra test would have found the fault. For 5.2 we can say more, because test VNT-061 covers the exact fault. For 4.8 and 5.4 it is likely but not proven. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  The two cautious stops had a cost. 4.9 would have waited for a load bank and 5.3 for a repeat of the control tests and an old fault fix. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  The standard was written with this history in view, so it is bound to look good on it. 5.8 and what follows are the fair test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  The three hurry releases have no start-up set (27 short tests) on record. The new standard asks for it; it takes well under a day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| •  A test of the count: C-03/044 house 3 had the same trouble on 18 and 21 Feb 2023. It is counted as two events because the calls were three days apart. Count it as one and the total is 62. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 5.8 today**

| 5.8, build 2216, put through the standard as it stood on 18 May 2026 |   |   |   |   |
|---|---|---|---|---|
| By our old procedure 5.8 could go as soon as someone signs: full test done, 99.1 percent passed, no Sev 1 open, start-up set passed. By the new standard it fails Checks 1 to 4, and Checks 5 and 6 are not done. |   |   |   |   |
| Check | Result | What we found | What clears it | Earliest |
| 1. The build we tested is the build we ship | Stop | The full test was on build 2213. Build 2215 then added "Dim screen after 5 min idle". It is labelled a screen change, but it also changed the shared timer file, which runs stage delays and alarm repeat calls. Only the 27-test start-up set was run after it. | Take that change out, or keep it and run every control test again. Since code has to change anyway, one new build and one new full test covers it. | With the new full test |
| 2. Nothing left out | Stop | 38 tunnel tests were not run on rev D. They include all 8 wind-chill tests, and wind-chill in tunnel is the main new feature. Tunnel passed on rev B and C. Tradewater has 91 houses on rev D. | Run all 38 on rev D in the chamber. | Chamber is free from Monday 1 June |
| 3. No mystery failures | Stop | Test ALM-010 on rev C, mains lost: the second contact was never dialled in 3 of 14 runs. It was run until it passed and marked Pass. No cause found and no fault report opened. | Open a report, find the cause, fix it, then 30 passes in a row. At the 3-in-14 rate seen, 30 straight passes by luck is less than 1 chance in 1,000. | Depends on finding the cause |
| 4. No known fault that could cause a Class A Event | Stop | Two, both marked Sev 3 and put off to a later version.<br>PR40-2254: on rev D, a short brown-out brings the panel back on the factory stage table, and it stays there until someone reloads the profile.<br>PR40-2263: acknowledging a door or feed alarm at the panel stops a high-temperature alarm in … | Fix both. Fix PR40-2261 (repeat calls 3 minutes late) in the same work; it is borderline. | Three or four working days of code work, by Firmware's estimate |
| 5. Every change has a test that would catch it | Not shown | 8 new tests were written for wind-chill. No new test covers the other control changes in 5.8, such as the rev D settings page or the new acknowledge rule, and both of those turned out to have faults. The existing brown-out test passed on rev D with the fault present. | A list of the 23 control-code changes since 5.7, each with the test that covers it. New tests where there is none. | Alongside the code work |
| 6. First houses | Not started | 5.8 has not run in a house with birds. | 40 houses for about one flock: 1,500 bird house-days, at least 500 of them in tunnel. Before that, try going back to 5.6 on each board, since 5.8 moves where rev D keeps its stage table. | From about 15 June to mid-August |
| The standard says | Stop | 5.8 does not go into Tradewater's houses yet, not even as a trial. |   |   |
| Where each finding comes from: the sheets "Check 1 late changes", "Check 2-3 tests" and "Check 4 known faults". |   |   |   |   |

**Sheet: 5.8 and July**

| Can 5.8 be in every house before the July heat? |   |   |   |   |
|---|---|---|---|---|
| No. It is not ready, and even if it were, 42 houses have no empty day between 19 May and 1 July. Change the yellow cells to try other dates. |   |   |   |   |
| How many houses can be done between two dates |   |   |   |   |
| First day we could install | 2026-06-15 |   |   | The crew limit of 25 houses a day does not bind. Scheduled day by day, weekdays only, every house with an empty day before 1 July can be reached. |
| Last day (C-5(c) says 1 July) | 2026-07-01 |   |   |   |
| Houses with an empty day in that time | 189 |   |   |   |
| Houses with none | 223 |   |   |   |
| The same sum for three starting days, with C-5(a) kept: empty houses only |   |   |   |   |
| If we could start on | First day | Can be done by 1 July | Cannot | What it means |
| Tomorrow, if 5.8 were ready today | 2026-05-19 | 370 | 42 | Of the 42 that cannot, 37 are not caught until 1 July or later and 5 are placed on 19 May. |
| The day Firmware's fixes could be done | 2026-05-27 | 310 | 102 | Fixed, but not tested. |
| The earliest day for first houses | 2026-06-15 | 189 | 223 | The most houses that could have it by 1 July even with no first-house stage. |
| The earliest honest schedule |   |   |   |   |
| Step | From | To | Working days | What it rests on |
| Code work: PR40-2254, 2263, 2261, the second-contact failure, the timer change | 2026-05-20 | 2026-05-26 | 4 | Firmware says three or four working days. Monday 25 May is Memorial Day. The second-contact failure has no known cause yet, so this is the step most likely to slip. |
| Full test on the new build, all three boards | 2026-05-27 | 2026-06-09 | 10 | Ten working days. In past full tests the chamber work fell in the last three days, so here 5 to 9 June. The chamber is ours again after 29 May. |
| Decision 1, and the record to Tradewater | 2026-06-10 | 2026-06-12 | 3 | Two working days for you to look it over. |
| First houses, up to 40, as they come empty | 2026-06-15 | 2026-07-15 | 23 | 43 houses with both a backup thermostat and a separate dialer have an empty day between 15 June and 1 July: 12 rev B, 21 rev C, 10 rev D. To see them, filter the House list for Y, Y and 1. |
| First houses run to 1,500 bird house-days, 500 in tunnel | 2026-06-16 | 2026-08-14 | 44 | An estimate from your placement dates and last summer's share of days in tunnel. House-days from other customers who agree to go first would shorten it. |
| Decision 2, then every other house at its next empty time | 2026-08-17 | 2026-10-07 | 38 | An estimate. Your houses turn over about every 65 days, 25 houses a day, weekdays. |
| Each day the code work starts late moves every later date by a day. A failed test moves it by more. |   |   |   |   |
| What to run this summer: stay on 5.6 |   |   |   |   |
|   | 5.6 | 5.7 |   | Where it comes from |
| House-days in tunnel so far | 30136 | 0 |   | House-days sheet |
| Class A Events in tunnel so far | 0 | 0 |   | Field events sheet |
| Class A Events in all modes | 3 | 0 |   | Field events sheet |
| •  5.7 passes Checks 1 to 4 and has had no Class A Event, but it changed tunnel code and has not run a day in tunnel in the field. July is not the time to find out. Other customers' houses on 5.7 will show us by midsummer. |   |   |   |   |
| •  5.6 still has two faults that 5.7 fixed. Two habits keep them away. (1) At every placement, confirm day 1 on the panel. Until that is done the high-temperature alarm can sit 9 F too high (PR40-2165; this is what happened at TW-012 house 3 in September). (2) Change a setpoint once and leave it. … |   |   |   |   |
| •  If you would rather have those two fixes now, a hurry release on top of 5.6 may be possible. Firmware would have to say. |   |   |   |   |

**Sheet: Two a year**

| Bradley's figure: not more than two Class A Events a year across 412 houses |   |   |
|---|---|---|
| The standard does not show that you will get it, and no test could. This sheet shows why, and what the record does say. Yellow cells can be changed. |   |   |
| Your houses |   |   |
| Houses | 412 | Exhibit C, C-1 |
| Share of days with birds in the house | 0.7499 | All PR-40 houses since Sept 2022. Your own list works out about the same: 48 days with birds, 16 empty. |
| Bird house-days in a year | 112769 |   |
| Events allowed in a year | 2 | C-3 |
| What it would take to prove it by test (C-4 as drafted) |   |   |
| Confidence asked for | 0.95 | C-4 |
| Bird house-days with no event at all that would show it | 168913 | With no events in N house-days, the highest rate that still fits at 95 percent is about 3 divided by N. This is the kindest case; one event along the way makes it longer. |
| Years, with all 412 houses running and not one event | 1.4979 |   |
| Years, on our 12 test benches running day and night | 38.5646 | Before every release, and again for every fix. |
| Years with all 412 houses, if "not more than two in any year" must itself be 95 percent sure | 3.6636 | To go over two in only one year in 20, the long-run average has to be about 0.8 a year, not 2. |
| What the record says |   |   |
|   | Number |   |
| Class A Events on the nine releases the standard would have let go | 13 | Past releases sheet |
| Bird house-days on those releases | 975425 |   |
| That rate over your houses, events a year | 1.5029 | Best single estimate of what the checks would give you. First houses and Check 5 should better it. We cannot say by how much. |
| Could be as high as, events a year | 2.3895 | Upper 95 percent line for that many events. It is above 2, so even this record does not prove the figure. |
| Chance of going over two in a year, at the best estimate | 0.1919 | About one year in five. This treats events as separate. In truth one bad fault hits many houses at once, so a bad year would be well over two, not three. |
| Class A Events on all 15 releases, as they really went out | 63 | The old way |
| Bird house-days on all 15 | 1365698 |   |
| That rate over your houses, events a year | 5.2021 |   |
| Class A Events on the last four releases, 5.4.1 to 5.7 | 4 | March 2025 to April 2026. A good stretch, chosen after the fact, so lean on it lightly. |
| Bird house-days on those four | 569646 |   |
| That rate over your houses, events a year | 0.7919 |   |
| Could be as high as, events a year | 1.8121 |   |
| Your own houses, by contract year (July to June) |   |   |
| Year | Class A Events |   |
| 1 Sept 2022 to 30 June 2023 (ten months) | 2 | 4.8 |
| July 2023 to June 2024 | 6 | 5 of the 6 were the 5.2 tunnel fault |
| July 2024 to June 2025 | 3 | All 3 were the 5.4 fault |
| July 2025 to 30 April 2026 (ten months) | 1 | 5.6, TW-012 house 3 |
| The limit of two would have been kept in the two ten-month years and missed in the two full ones. Only events that were reported to Field Service are counted. |   |   |
| Why the first-house stage is 1,500 bird house-days |   |   |
| Fault | Chance it shows up |   |
| 4.8, rear brooders | 0.8328 | In 1,500 bird house-days, at the rate seen in the field |
| 5.4, fans stopped after a setpoint change | 0.9022 | Same |
| 5.2, tunnel stage 6 | 0.7451 | In 500 house-days in tunnel |
| So first houses are a net for the big failures. They will not catch a fault that shows up once in a year or two. |   |   |

**Sheet: Exhibit C points**

| Points in Exhibit C, draft 3, that do not fit with Exhibit D or with the facts |   |   |   |
|---|---|---|---|
| For Bradley Howard and Pond River's management to settle before signing. The wording is a suggestion from Quality. Pond River has not agreed to it as a company. |   |   |   |
| Clause | What it says | The trouble | Suggested wording |
| C-1 | Class A Event: works "other than as set, for ten minutes or longer". | Repeat alarm calls have been coming 3 minutes late (8 in place of 5). The record shows 1 to 5 minutes each time, so this workbook does not count those cases as Class A. A strict reader could. There are 7 such cases since 2022. | Add: "A late alarm call is counted by how late the call was. Delays to repeat calls in one alarm are added together." |
| C-3, C-8 | Not more than two events a year, with a credit of \$18,500 for each one over. | It can stand as a promise to pay. It cannot stand as a fact we can show beforehand. At our best estimate (1.5 a year) it would be missed about one year in five. One fault can hit many houses, so a bad year would be well over. See "Two a year". | Keep the figure as the level that triggers the credit. Add: "Seller shall report Class A Events and bird house-days to Buyer each quarter." |
| C-4 | Show "by test, at 95 percent confidence" that each Release meets C-3 before it is installed. | Takes about 169,000 bird house-days with no event: a year and a half of all 412 houses, or 38 years on our benches. It also covers every correction, so as written nothing could ever be installed, not even a fix for a Class A Event. | "Before any Release is installed in Buyer's Houses, Seller shall show Buyer by written record that the Release meets Exhibit D." |
| C-5(c) | 5.8 in all houses by 1 July 2026. | Cannot be done together with C-5(a), empty houses only. 42 houses have no empty day between 19 May and 1 July. 5.8 also does not meet the standard today. | "Seller shall install Release 5.8 in the first houses once it passes Decision 1 of Exhibit D, and in each other House at its next empty time after Decision 2." |
| C-6 | A correction within seven calendar days of the report. | We have not done it yet. The three hurry releases went out 18, 18 and 23 days after the first report, and finding the cause took most of that. The quickest fix of any Class A fault took 13 days. Once the fix is written, four working days of testing is what it takes to do it safely. The other 13 … | "Seller shall tell Buyer within 24 hours how to keep birds safe, shall report the cause within seven days, and shall deliver a correction that meets D-7 of Exhibit D within fourteen days of finding the cause." |
| C-5(b) | A correction may go in with birds in the house if your office agrees and our technician is on the farm. | No trouble. Exhibit D uses the same rule. | No change. |

**Sheet: Check 1 late changes**

| Check 1: changes made after the full test |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every change that went into a release after the build that had the full test. "Used by" comes from the file table in EN-112, not from the label the developer typed. Control = the file is used by ventilation, heating, alarm, sensors or power. |   |   |   |   |   |   |   |   |   |   |
| Release | Build fully tested | Build with change | Date | Change | Label typed | What the developer wrote | Files changed | Used by | Control code? | What came of it |
| 4.7 | 2017 | 2019 | 2022-09-29 12:21 | d44c1e17 | UI | Screen title wrap | ui/home\_screen.c | UI | No | No Class A Event traced to it. |
| 4.7 | 2017 | 2020 | 2022-10-03 13:21 | 6f84b534 | DOCS | Release notes | docs/release\_notes.md | None | No | No Class A Event traced to it. |
| 4.8 | 2034 | 2035 | 2023-01-03 11:22 | df56d619 | HEAT | Brooder stage-off delay tidy up after field feedback | heat/stage\_ctl.c | HEAT | Yes | Rear brooder zone stayed off. 11 Class A Events on 4.8. |
| 4.8 | 2034 | 2036 | 2023-01-06 11:13 | c99afa4f | DOCS | Release notes | docs/release\_notes.md | None | No | No Class A Event traced to it. |
| 4.9 | 2048 | 2050 | 2023-05-03 13:18 | f7116436 | UI | Icon cleanup | ui/icons.c | UI | No | No Class A Event traced to it. |
| 4.9 | 2048 | 2051 | 2023-05-08 16:33 | fca0b717 | UI | Profile name length | ui/setup\_menu.c | UI | No | No Class A Event traced to it. |
| 5.0 | 2089 | 2091 | 2023-08-18 11:45 | 8cff3b43 | COMM | Portal back-off ceiling 30 min | comm/portal\_sync.c | COMM | No | No Class A Event traced to it. |
| 5.0 | 2089 | 2092 | 2023-08-21 12:13 | f13ef752 | DOCS | Release notes | docs/release\_notes.md | None | No | No Class A Event traced to it. |
| 5.0 | 2089 | 2093 | 2023-08-22 14:07 | d69afe01 | UI | Graph gap shown as blank | ui/trend\_graph.c | UI | No | No Class A Event traced to it. |
| 5.3 | 2129 | 2130 | 2024-09-02 10:49 | 054ef761 | VENT | Cut debug logging in min-vent loop | vent/min\_timer.c | VENT | Yes | No field trouble traced to it. |
| 5.3 | 2129 | 2131 | 2024-09-02 15:01 | 2c17c490 | DOCS | Release notes | docs/release\_notes.md | None | No | No Class A Event traced to it. |
| 5.4 | 2139 | 2141 | 2025-01-02 12:07 | 16e8ddf1 | UI | Show setpoints to 0.1 deg on home screen | ui/home\_screen.c; shared/units.c | UI, SENSOR, VENT, HEAT | Yes | Rounded the setpoint arithmetic the fans use. 19 Class A Events on 5.4, 21,930 birds. |
| 5.4 | 2139 | 2142 | 2025-01-03 17:24 | c559f59c | DOCS | Release notes | docs/release\_notes.md | None | No | No Class A Event traced to it. |
| 5.5 | 2157 | 2159 | 2025-03-27 07:58 | ab978503 | UI | Sunlight contrast | ui/home\_screen.c | UI | No | No Class A Event traced to it. |
| 5.5 | 2157 | 2161 | 2025-03-31 12:49 | d302df29 | DOCS | Installer guide wiring table | docs/installer\_guide.md | None | No | No Class A Event traced to it. |
| 5.6 | 2179 | 2181 | 2025-05-23 16:14 | 7928232f | UI | Spanish text corrections | shared/strings.c; ui/setup\_menu.c | UI, COMM | No | No Class A Event traced to it. |
| 5.8 | 2213 | 2214 | 2026-04-29 13:21 | 64a76c0d | UI | Spanish text corrections | shared/strings.c | UI, COMM | No | Not control code. |
| 5.8 | 2213 | 2215 | 2026-05-05 15:51 | cebe3d0c | UI | Dim screen after 5 min idle | ui/backlight.c; shared/timer\_wheel.c | UI, VENT, ALARM, FEED | Yes | Not yet in any house. The timer file also runs stage delays and alarm repeat calls. Only the 27-test start-up set was run after it. |
| 5.8 | 2213 | 2216 | 2026-05-12 14:20 | a7341ec3 | DOCS | Release notes | docs/release\_notes.md | None | No | Not control code. |

**Sheet: Check 2-3 tests**

| Checks 2 and 3: tests not run, and failures with no cause |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Control tests are the tests of ventilation, heating, alarm, sensors and power. Each is run on every board in service at the time. Full releases: all control tests. Hurry releases (4.8.1, 5.2.1, 5.4.1): the tests marked critical in the groups the fix touched. |   |   |   |   |   |   |   |   |
| Counted from the test log, last attempt for each test and board. A repeat counts as explained when the log names a bench cause such as a loose lead. |   |   |   |   |   |   |   |   |
| Release | Boards | Control tests due | Passed | Failed | Not run | Failed first, bench cause found | Failed first, no cause found | What was missing |
| 4.6 | B, C | 508 | 508 | 0 | 0 | 6 | 0 | Nothing |
| 4.7 | B, C | 508 | 508 | 0 | 0 | 6 | 0 | Nothing |
| 4.8 | B, C | 508 | 508 | 0 | 0 | 1 | 0 | Nothing |
| 4.8.1 | B, C | 58 | 58 | 0 | 0 | 2 | 0 | Nothing |
| 4.9 | B, C | 508 | 492 | 0 | 16 | 5 | 0 | 16 heat tests on rev B. The rear load bank had failed. |
| 5.0 | B, C | 508 | 508 | 0 | 0 | 3 | 0 | Nothing |
| 5.1 | B, C | 508 | 448 | 0 | 60 | 4 | 0 | 30 tunnel tests on rev B and the same 30 on rev C. Chamber out for repair; the code was read through instead. |
| 5.2 | B, C | 508 | 448 | 0 | 60 | 5 | 0 | The same 60 again, carried over from 5.1. One of them, VNT-061, is "keeps fans on with outside temp equal to setpoint", which is the fault that then showed up in the field. |
| 5.2.1 | B, C | 130 | 130 | 0 | 0 | 2 | 0 | Nothing |
| 5.3 | B, C, D | 762 | 762 | 0 | 0 | 5 | 0 | Nothing |
| 5.4 | B, C, D | 762 | 762 | 0 | 0 | 10 | 0 | Nothing |
| 5.4.1 | B, C, D | 342 | 342 | 0 | 0 | 6 | 0 | Nothing |
| 5.5 | B, C, D | 762 | 762 | 0 | 0 | 12 | 0 | Nothing |
| 5.6 | B, C, D | 762 | 762 | 0 | 0 | 6 | 0 | Nothing |
| 5.7 | B, C, D | 762 | 762 | 0 | 0 | 15 | 0 | Nothing |
| 5.8 | B, C, D | 786 | 748 | 0 | 38 | 7 | 1 | 38 tunnel tests on rev D: 30 existing and the 8 new wind-chill tests. Chamber booked for the rev D certificate. Also ALM-010 on rev C, see below. |
| 5.8, test ALM-010 on rev C: "Dial-out reaches second contact when first does not answer, mains lost" |   |   |   |   |   |   |   |   |
| Attempt | Date | Time | Bench | Result | Note in the log |   |   |   |
| 1 | 2026-04-14 09:12 | 09:12 | B06 | Fail | second contact never dialled |   |   |   |
| 2 | 2026-04-14 10:02 | 10:02 | B06 | Pass |   |   |   |   |
| 3 | 2026-04-14 11:07 | 11:07 | B06 | Fail | second contact never dialled |   |   |   |
| 4 | 2026-04-14 11:42 | 11:42 | B06 | Pass |   |   |   |   |
| 5 | 2026-04-15 08:42 | 08:42 | B08 | Pass |   |   |   |   |
| 6 | 2026-04-15 09:17 | 09:17 | B08 | Pass |   |   |   |   |
| 7 | 2026-04-15 09:52 | 09:52 | B08 | Pass |   |   |   |   |
| 8 | 2026-04-15 10:42 | 10:42 | B08 | Pass |   |   |   |   |
| 9 | 2026-04-16 07:42 | 07:42 | B08 | Fail | second contact never dialled |   |   |   |
| 10 | 2026-04-16 08:17 | 08:17 | B08 | Pass |   |   |   |   |
| 11 | 2026-04-16 08:52 | 08:52 | B08 | Pass |   |   |   |   |
| 12 | 2026-04-16 09:27 | 09:27 | B08 | Pass |   |   |   |   |
| 13 | 2026-04-17 06:27 | 06:27 | B08 | Pass |   |   |   |   |
| 14 | 2026-04-17 07:32 | 07:32 | B08 | Pass | passes now, marking Pass |   |   |   |
| 3 failures in 14 runs |   |   |   |   |   |   |   |   |
| The same test passed first time on all 29 runs in the 12 full tests from 4.6 to 5.7, so this looks new in 5.8. No fault report has been opened for it. |   |   |   |   |   |   |   |   |

**Sheet: Check 4 known faults**

| Check 4: known faults that could cause a Class A Event |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The 16 faults that have caused a Class A Event since Sept 2022, then the open faults in 5.8. "Level typed" is what the person who opened the report put down. No fault report has ever carried Sev 1, so the old rule "no open Sev 1" could not stop a release. |   |   |   |   |   |   |   |   |   |   |   |   |
| A fault is "known and open" for a release when it was reported on or before the date the release went out and the fix was not in it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Fault no. | What it is | What it does in the house | Level typed | Status | First seen in | Reported | Fixed in | Fix went out | Days from report to fix | Class A Events | Change that caused it | Where that change came from |
| PR40-1588 | Inlets hold closed after pot fault clears | Inlets stay at crack until re-zeroed. | Sev 2 | Closed | 4.6 | 2022-10-22 | 4.8 | 2023-01-16 | 86 | 1 | e13242aa | 4.6, labelled VENT: "Inlet pot fault: hold last position" (vent/inlet.c) |
| PR40-1600 | Failed probe still counted in house average | Average pulled low by dead probe, fans under-stage. | Sev 2 | Closed | 4.6 | 2022-11-17 | 4.9 | 2023-05-15 | 179 | 2 | Before 4.6 | Code older than 4.6 |
| PR40-1644 | Rear brooder zone stays off after stage-off delay expires | Rear zone does not relight until the operator opens the heat page. House cools 6 to 14 F. | Sev 2 | Closed | 4.8 | 2023-02-13 | 4.8.1 | 2023-03-03 | 18 | 11 | df56d619 | 4.8, labelled HEAT: "Brooder stage-off delay tidy up after field feedback" (heat/stage\_ctl.c) |
| PR40-1648 | Alarm queue drops oldest entry when full | High-temperature call-out lost behind 32 door alarms. | Sev 2 | Closed | 4.7 | 2023-02-18 | 4.9 | 2023-05-15 | 86 | 1 | 629e72ca | 4.7, labelled ALARM: "Alarm queue depth 32" (alarm/queue.c) |
| PR40-1745 | Fan alternation skips a stage when one fan is in hand | Stage 4 runs no fan. | Sev 2 | Closed | 4.9 | 2023-07-07 | 5.0 | 2023-08-28 | 52 | 2 | 8e2a7929 | 4.9, labelled VENT: "Fan alternation by run hours" (vent/stage\_ctl.c) |
| PR40-1837 | Restores yesterday profile after a second power loss within 1 minute | Bird age goes back one day and stages with it. | Sev 2 | Closed | 5.0 | 2023-12-01 | 5.2 | 2024-03-04 | 94 | 1 | 05f46133 | 5.0, labelled POWER: "Settings last-good copy" (power/restart.c; shared/config\_store.c) |
| PR40-1842 | Second space heater never starts if first is in lockout | Second heater does not start; house runs cold. | Sev 2 | Closed | 5.0 | 2023-12-07 | 5.2 | 2024-03-04 | 88 | 1 | e158eeb3 | 5.0, labelled HEAT: "Space heater stagger 8 s" (heat/stage\_ctl.c) |
| PR40-1906 | Tunnel fans stop staging up when outside temperature is within 2 F of setpoint | Controller holds at stage 6 with house temperature climbing. Clears when operator goes to hand. | Sev 2 | Closed | 5.2 | 2024-05-20 | 5.2.1 | 2024-06-07 | 18 | 16 | 26780cbf | 5.1, labelled VENT: "Smooth fan stage-up when outside temp is close to setpoint" (vent/tunnel\_stage.c) |
| PR40-1923 | Watchdog restart leaves outputs off if SD card is missing | Fans and heat stay off after the restart until power is cycled. | Sev 2 | Closed | 5.2.1 | 2024-07-03 | 5.5 | 2025-04-07 | 278 | 2 | Before 4.6 | Code older than 4.6 |
| PR40-1925 | Dial list longer than six contacts skips the first | First contact is never called. | Sev 2 | Closed | 5.2.1 | 2024-07-09 | 5.3 | 2024-09-09 | 62 | 1 | d8c0b9d6 | 5.2, labelled COMM: "Dial list up to 8 contacts" (comm/dialer.c) |
| PR40-1994 | Inlet loop hunts in 600 ft houses until it times out closed | Inlets close in 600 ft houses. | Sev 2 | Closed | 5.3 | 2024-10-29 | 5.5 | 2025-04-07 | 160 | 1 | 85ccfd0a | 5.3, labelled VENT: "Static pressure loop gain by house length" (vent/inlet.c) |
| PR40-1998 | Average drops to one probe after two fail together | Fan stages follow one probe, then drop out. | Sev 2 | Closed | 5.3 | 2024-11-06 | 5.5 | 2025-04-07 | 152 | 1 | 86d59526 | 5.3, labelled SENSOR: "Average skips failed probe" (sensor/probe\_avg.c) |
| PR40-2028 | Fan stages fall back one step when setpoint has a tenth of a degree | Offset arithmetic rounds to whole degrees. Minimum vent fans stop until setpoint is re-entered. | Sev 2 | Closed | 5.4 | 2025-01-29 | 5.4.1 | 2025-02-21 | 23 | 19 | 16e8ddf1 | 5.4, labelled UI: "Show setpoints to 0.1 deg on home screen" (ui/home\_screen.c; shared/units.c) |
| PR40-2133 | Cellular fallback waits for land line time-out, 18 min | Alarm call goes out 18 minutes late. | Sev 2 | Closed | 5.5 | 2025-05-20 | 5.6 | 2025-06-02 | 13 | 1 | c59e77f5 | 5.5, labelled COMM: "Cellular fallback timer" (comm/dialer.c) |
| PR40-2165 | Age-adjusted high limit uses placement date of previous flock | High-temperature alarm set 9 F too high until day 1 is confirmed. | Sev 2 | Closed | 5.6 | 2025-09-21 | 5.7 | 2025-12-08 | 78 | 2 | 1b8fa6df | 5.6, labelled ALARM: "Age-adjusted high limit" (alarm/limits.c) |
| PR40-2177 | Minimum vent skips cycles after three setpoint edits in a minute | Minimum vent fans miss cycles. | Sev 2 | Closed | 5.6 | 2025-10-24 | 5.7 | 2025-12-08 | 45 | 1 | e827185d | 5.6, labelled VENT: "Min vent: keep phase after setpoint edit" (vent/min\_timer.c) |
|   | All 16 |   |   |   |   |   |   |   |   | 63 |   |   |
| Open faults that touch control code or were marked Sev 2 in 5.8, build 2216 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fault no. | What it is | What it does in the house | Level typed | Status | First seen in | Reported | Could it cause a Class A Event? |   |   |   | Counts under Check 4 | Why |
| PR40-2254 | Rev D: stage table shows factory values after short brown-out | Mains dip under 2 s. Panel restarts in about 40 s and loads factory stage table, not the grower table. Stays that way until someone logs in and reloads the profile. Workaround: reload profile. | Sev 3 | Deferred | 5.8 | 2026-04-21 | Yes |   |   |   | Yes | Fans run on the factory stage table, not the grower's, until someone logs in. Rev D boards: 91 of Tradewater's 412. Tests PWR-001 and PWR-008 ("keeps stage table") passed on rev D all the same, so the test has to be rewritten to show the fault. |
| PR40-2263 | Panel acknowledge holds off later alarms | If a grower acknowledges a door or feed alarm at the panel, a high-temperature alarm raised in the next 30 min is logged but not dialled out. Set for 5.9. | Sev 3 | Deferred | 5.8 | 2026-04-28 | Yes |   |   |   | Yes | A high-temperature alarm does not reach the grower for up to 30 minutes. All boards. 229 of Tradewater's houses have no separate alarm dialer. |
| ALM-010 (test) | Second contact never dialled, mains lost | Grower's second contact gets no call | None | Not opened | 5.8 | 2026-04-14 | Yes |   |   |   | Yes | Second contact not called in 3 of 14 runs. No fault report was opened. Counted under Check 3 here; once reported, it counts under Check 4 too. |
| PR40-2261 | Call-out repeats wait 3 min longer than set | First call is on time. Repeat calls at 8 min instead of 5. | Sev 2 | Open | 5.7 | 2026-04-24 | Borderline |   |   |   | Fix it now | First call is on time. Repeats are 3 minutes late each, so a run of unanswered calls could add up past ten minutes. Field cases so far show 1 to 5 minutes. Fix it in the same code work. |
| PR40-2193 | Fan outputs drop for a few minutes on profile load, then recover | Fans off for a few minutes after a profile is loaded, then back. | Sev 2 | Open | 5.6 | 2025-11-16 | No, under ten minutes |   |   |   | Listed | Field cases show 1 to 6 minutes. Goes on the list given to Tradewater. |
| PR40-2225 | Clean-out mode does not resume fans by itself | Empty house only. Leaves clean-out by itself when a placement date is entered. | Sev 2 | Open | 5.6 | 2026-02-26 | No, empty house |   |   |   | Listed | House is empty, and clean-out ends when a placement date is entered. |
| PR40-2253 | Panel reboots if USB stick is pulled during export | Outputs hold last state through the restart, back in control in 40 s. Reproduced 10 of 10. | Sev 2 | Open | 5.8 | 2026-04-17 | No, about 40 seconds |   |   |   | Listed | Outputs hold through the restart. Reproduced 10 of 10. |
| PR40-2260 | Portal shows wind-chill temperature as house temperature | Panel reads correctly. Portal label only. | Sev 2 | Open | 5.8 | 2026-04-23 | No, portal label |   |   |   | Listed | The panel is right. Tell growers, since someone could act on the portal number. |

**Sheet: Field events**

| Every software case in ventilation, heating or alarm, 1 Sept 2022 to 30 April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per Field Service case. Class A = 1 when all three are true: birds in the house (mode is not Empty), ten minutes or longer, and not a second report of the same trouble. That is the wording of Exhibit C, C-1 and C-2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cases in screens, portal, feed, lighting and water are left out, as are cases Field Service put down to hardware, wiring, power or the operator. Other customers are shown by code. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Class A total |
| Case | Date | Customer | Farm | House | Board | Version | Mode | Bird age, days | Function | What was reported | Minutes | Birds lost | Case status | Second report of | Fault no. |
| FS-3023 | 2022-10-18 | C-07 | C-07/023 | 5 | B | 4.6 | Minimum | 29 | Ventilation | Fans dropped out and came back | 4 | 0 | Closed |   | PR40-1587 |
| FS-3025 | 2022-10-21 | C-10 | C-10/008 | 5 | C | 4.6 | Minimum | 19 | Ventilation | Inlets shut, pressure alarm ignored by inlets | 18 | 0 | Closed |   | PR40-1588 |
| FS-3026 | 2022-10-22 | C-02 | C-02/001 | 3 | C | 4.7 | Minimum | 2 | Alarm | Alarm call came late | 2 | 0 | Closed |   | PR40-1590 |
| FS-3029 | 2022-10-27 | C-09 | C-09/012 | 3 | C | 4.6 | Minimum | 9 | Ventilation | Fans dropped out and came back | 6 | 0 | Closed |   | PR40-1587 |
| FS-3035 | 2022-11-16 | C-03 | C-03/046 | 1 | B | 4.6 | Minimum | 30 | Ventilation | House hot, one probe reading 32 | 18 | 0 | Closed |   | PR40-1600 |
| FS-3067 | 2023-01-24 | C-02 | C-02/037 | 4 | B | 4.7 | Minimum | 26 | Ventilation | Average temp wrong, fans low | 90 | 0 | Closed |   | PR40-1600 |
| FS-3074 | 2023-02-12 | C-06 | C-06/017 | 1 | C | 4.8 | Minimum | 12 | Heating | Rear brooders off, house cold at rear | 90 | 0 | Closed |   | PR40-1644 |
| FS-3075 | 2023-02-14 | C-04 | C-04/016 | 2 | B | 4.8 | Minimum | 10 | Heating | Rear brooders off, house cold at rear | 180 | 0 | Closed |   | PR40-1644 |
| FS-3076 | 2023-02-14 | C-04 | C-04/024 | 1 | C | 4.8 | Minimum | 19 | Heating | House down 11 F at rear, brooders never relit | 22 | 0 | Closed |   | PR40-1644 |
| FS-3077 | 2023-02-17 | C-05 | C-05/032 | 5 | C | 4.7 | Minimum | 23 | Alarm | No call on high temp | 70 | 0 | Closed |   | PR40-1648 |
| FS-3078 | 2023-02-18 | C-03 | C-03/044 | 3 | C | 4.8 | Minimum | 8 | Heating | Rear brooders off, house cold at rear | 70 | 0 | Closed |   | PR40-1644 |
| FS-3079 | 2023-02-20 | C-10 | C-10/008 | 5 | C | 4.8 | Minimum | 12 | Heating | Rear zone not heating, birds piled | 55 | 40 | Closed |   | PR40-1644 |
| FS-3080 | 2023-02-20 | C-10 | C-10/008 | 5 | C | 4.8 | Minimum | 12 | Heating | Second call, same trouble | 55 | 40 | Duplicate | FS-3079 | PR40-1644 |
| FS-3081 | 2023-02-21 | C-03 | C-03/044 | 3 | C | 4.8 | Minimum | 11 | Heating | Rear zone not heating, birds piled | 22 | 0 | Closed |   | PR40-1644 |
| FS-3086 | 2023-02-25 | C-03 | C-03/011 | 1 | C | 4.8 | Minimum | 23 | Heating | House down 11 F at rear, brooders never relit | 240 | 0 | Closed |   | PR40-1644 |
| FS-3087 | 2023-02-25 | C-05 | C-05/025 | 5 | C | 4.8 | Minimum | 21 | Heating | Rear zone not heating, birds piled | 22 | 0 | Closed |   | PR40-1644 |
| FS-3089 | 2023-02-26 | Tradewater | TW-021 | 2 | B | 4.8 | Minimum | 22 | Heating | Rear brooders off, house cold at rear | 55 | 350 | Closed |   | PR40-1644 |
| FS-3090 | 2023-03-02 | Tradewater | TW-036 | 2 | B | 4.8 | Minimum | 26 | Heating | Rear zone not heating, birds piled | 110 | 0 | Closed |   | PR40-1644 |
| FS-3091 | 2023-03-03 | C-04 | C-04/029 | 3 | C | 4.8 | Empty |   | Alarm | No test call, house empty | 30 | 0 | Closed |   | PR40-1654 |
| FS-3092 | 2023-03-05 | C-03 | C-03/043 | 3 | B | 4.8 | Minimum | 22 | Heating | Rear zone not heating, birds piled | 180 | 210 | Closed |   | PR40-1644 |
| FS-3099 | 2023-03-29 | C-05 | C-05/005 | 1 | B | 4.8.1 | Minimum | 30 | Ventilation | Fans dropped out and came back | 2 | 0 | Closed |   | PR40-1666 |
| FS-3115 | 2023-05-01 | C-02 | C-02/042 | 3 | B | 4.8.1 | Transitional | 47 | Heating | Heater skipped one cycle | 4 | 0 | Closed |   | PR40-1686 |
| FS-3128 | 2023-06-02 | C-03 | C-03/036 | 3 | B | 4.9 | Minimum | 1 | Ventilation | Fans dropped out and came back | 3 | 0 | Closed |   | PR40-1700 |
| FS-3137 | 2023-06-20 | Tradewater | TW-069 | 3 | C | 4.9 | Empty |   | Alarm | No test call, house empty | 30 | 0 | Closed |   | PR40-1726 |
| FS-3144 | 2023-07-06 | C-15 | C-15/001 | 3 | C | 4.9 | Transitional | 25 | Ventilation | Stage 4 on, no fan running | 240 | 0 | Closed |   | PR40-1745 |
| FS-3153 | 2023-07-26 | C-04 | C-04/013 | 1 | C | 4.9 | Tunnel | 23 | Ventilation | Stage 4 on, no fan running | 35 | 0 | Closed |   | PR40-1745 |
| FS-3222 | 2023-11-30 | C-09 | C-09/016 | 6 | C | 5.0 | Minimum | 42 | Ventilation | Fans low after power blinked twice | 35 | 0 | Closed |   | PR40-1837 |
| FS-3226 | 2023-12-06 | Tradewater | TW-058 | 5 | B | 5.0 | Minimum | 41 | Heating | House cold, only one heater | 70 | 0 | Closed |   | PR40-1842 |
| FS-3248 | 2024-01-19 | C-04 | C-04/022 | 1 | C | 5.1 | Empty |   | Alarm | No test call, house empty | 60 | 0 | Closed |   | PR40-1860 |
| FS-3296 | 2024-04-09 | C-06 | C-06/006 | 5 | B | 5.1 | Transitional | 35 | Ventilation | Fans dropped out and came back | 1 | 0 | Closed |   | PR40-1890 |
| FS-3301 | 2024-04-16 | Tradewater | TW-092 | 1 | C | 5.2 | Empty |   | Heating | Preheat would not start, house empty | 120 | 0 | Closed |   | PR40-1894 |
| FS-3319 | 2024-05-19 | Tradewater | TW-013 | 2 | C | 5.2 | Tunnel | 46 | Ventilation | Not enough fans on in tunnel, went to hand | 40 | 120 | Closed |   | PR40-1906 |
| FS-3320 | 2024-05-19 | C-02 | C-02/016 | 4 | C | 5.2 | Tunnel | 46 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 35 | 0 | Closed |   | PR40-1906 |
| FS-3323 | 2024-05-20 | C-04 | C-04/024 | 1 | C | 5.2 | Tunnel | 48 | Ventilation | Not enough fans on in tunnel, went to hand | 35 | 0 | Closed |   | PR40-1906 |
| FS-3324 | 2024-05-22 | Tradewater | TW-015 | 5 | C | 5.2 | Tunnel | 28 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 55 | 0 | Closed |   | PR40-1906 |
| FS-3325 | 2024-05-22 | C-02 | C-02/037 | 3 | B | 5.2 | Tunnel | 42 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 35 | 0 | Closed |   | PR40-1906 |
| FS-3326 | 2024-05-23 | Tradewater | TW-039 | 5 | B | 5.2 | Tunnel | 33 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 25 | 0 | Closed |   | PR40-1906 |
| FS-3328 | 2024-05-23 | C-04 | C-04/013 | 2 | C | 5.2 | Tunnel | 24 | Ventilation | Not enough fans on in tunnel, went to hand | 110 | 0 | Closed |   | PR40-1906 |
| FS-3329 | 2024-05-24 | C-08 | C-08/017 | 3 | C | 5.2 | Transitional | 40 | Heating | Heater skipped one cycle | 3 | 0 | Closed |   | PR40-1908 |
| FS-3333 | 2024-05-26 | C-02 | C-02/020 | 1 | C | 5.2 | Tunnel | 39 | Ventilation | Not enough fans on in tunnel, went to hand | 18 | 0 | Closed |   | PR40-1906 |
| FS-3334 | 2024-05-27 | C-06 | C-06/023 | 4 | C | 5.2 | Tunnel | 45 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 55 | 0 | Closed |   | PR40-1906 |
| FS-3343 | 2024-06-02 | C-10 | C-10/004 | 4 | C | 5.2 | Tunnel | 35 | Ventilation | Fans 8-10 never came on, birds panting | 140 | 40 | Closed |   | PR40-1906 |
| FS-3344 | 2024-06-02 | C-03 | C-03/025 | 2 | C | 5.2 | Tunnel | 35 | Ventilation | Fans 8-10 never came on, birds panting | 240 | 900 | Closed |   | PR40-1906 |
| FS-3350 | 2024-06-05 | C-06 | C-06/005 | 3 | C | 5.2 | Tunnel | 28 | Ventilation | Not enough fans on in tunnel, went to hand | 25 | 0 | Closed |   | PR40-1906 |
| FS-3352 | 2024-06-06 | Tradewater | TW-018 | 6 | C | 5.2 | Empty |   | Ventilation | Fans off in empty house during wash-down | 400 | 0 | Closed |   | PR40-1918 |
| FS-3353 | 2024-06-06 | Tradewater | TW-066 | 1 | C | 5.2 | Tunnel | 33 | Ventilation | Not enough fans on in tunnel, went to hand | 25 | 0 | Closed |   | PR40-1906 |
| FS-3354 | 2024-06-09 | C-03 | C-03/015 | 5 | C | 5.2 | Tunnel | 45 | Ventilation | Not enough fans on in tunnel, went to hand | 14 | 0 | Closed |   | PR40-1906 |
| FS-3355 | 2024-06-11 | Tradewater | TW-080 | 2 | C | 5.2 | Tunnel | 30 | Ventilation | Fans 8-10 never came on, birds panting | 180 | 0 | Closed |   | PR40-1906 |
| FS-3357 | 2024-06-11 | C-04 | C-04/027 | 1 | C | 5.2 | Tunnel | 30 | Ventilation | Tunnel fans stuck at stage 6, house climbing | 55 | 85 | Closed |   | PR40-1906 |
| FS-3370 | 2024-07-02 | C-03 | C-03/045 | 3 | C | 5.2.1 | Tunnel | 34 | Ventilation | Panel restarted, everything off | 14 | 0 | Closed |   | PR40-1923 |
| FS-3377 | 2024-07-08 | C-04 | C-04/020 | 8 | B | 5.2.1 | Transitional | 20 | Alarm | First contact never called | 14 | 0 | Closed |   | PR40-1925 |
| FS-3378 | 2024-07-10 | C-04 | C-04/013 | 1 | C | 5.2.1 | Tunnel | 49 | Ventilation | Fans dropped out and came back | 4 | 0 | Closed |   | PR40-1890 |
| FS-3383 | 2024-07-23 | C-06 | C-06/028 | 5 | C | 5.2.1 | Minimum | 5 | Alarm | Alarm call came late | 2 | 0 | Closed |   | PR40-1933 |
| FS-3399 | 2024-08-15 | C-04 | C-04/016 | 3 | B | 5.2.1 | Transitional | 35 | Ventilation | Controller rebooted, fans off until power cycled | 55 | 0 | Closed |   | PR40-1923 |
| FS-3455 | 2024-10-28 | C-07 | C-07/011 | 2 | B | 5.3 | Minimum | 16 | Ventilation | Inlets hunting then closed | 35 | 0 | Closed |   | PR40-1994 |

… (42 more rows and more columns in the original file)

**Sheet: House-days**

| House-days by month, version and board |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One house for one day is one house-day. All PR-40 houses, all customers, Sept 2022 to April 2026. Bird house-days = all house-days less those with the house empty, because a Class A Event needs birds in the house. |   |   |   |   |   |   |   |   |
| Month | Version | Board | Empty | Minimum | Transitional | Tunnel | All | Bird house-days |
| 2022-09 | 4.6 | B | 3503 | 2977 | 4864 | 1166 | 12510 | 9007 |
| 2022-09 | 4.6 | C | 1863 | 1710 | 3419 | 680 | 7672 | 5809 |
| 2022-10 | 4.6 | B | 2030 | 4424 | 5192 | 0 | 11646 | 9616 |
| 2022-10 | 4.6 | C | 1606 | 2818 | 3173 | 0 | 7597 | 5991 |
| 2022-10 | 4.7 | B | 875 | 406 | 0 | 0 | 1281 | 406 |
| 2022-10 | 4.7 | C | 710 | 425 | 5 | 0 | 1140 | 430 |
| 2022-11 | 4.6 | B | 566 | 4563 | 319 | 0 | 5448 | 4882 |
| 2022-11 | 4.6 | C | 239 | 3335 | 177 | 0 | 3751 | 3512 |
| 2022-11 | 4.7 | B | 2958 | 4104 | 0 | 0 | 7062 | 4104 |
| 2022-11 | 4.7 | C | 1850 | 3443 | 2 | 0 | 5295 | 3445 |
| 2022-12 | 4.6 | B | 375 | 1830 | 0 | 0 | 2205 | 1830 |
| 2022-12 | 4.6 | C | 332 | 1065 | 0 | 0 | 1397 | 1065 |
| 2022-12 | 4.7 | B | 2499 | 8223 | 0 | 0 | 10722 | 8223 |
| 2022-12 | 4.7 | C | 2436 | 7416 | 0 | 0 | 9852 | 7416 |
| 2023-01 | 4.6 | B | 440 | 1316 | 0 | 0 | 1756 | 1316 |
| 2023-01 | 4.6 | C | 202 | 928 | 0 | 0 | 1130 | 928 |
| 2023-01 | 4.7 | B | 2487 | 8054 | 0 | 0 | 10541 | 8054 |
| 2023-01 | 4.7 | C | 2397 | 7969 | 0 | 0 | 10366 | 7969 |
| 2023-01 | 4.8 | B | 515 | 115 | 0 | 0 | 630 | 115 |
| 2023-01 | 4.8 | C | 529 | 236 | 0 | 0 | 765 | 236 |
| 2023-02 | 4.6 | B | 25 | 884 | 0 | 0 | 909 | 884 |
| 2023-02 | 4.6 | C | 20 | 539 | 0 | 0 | 559 | 539 |
| 2023-02 | 4.7 | B | 385 | 5335 | 0 | 0 | 5720 | 5335 |
| 2023-02 | 4.7 | C | 341 | 4762 | 0 | 0 | 5103 | 4762 |
| 2023-02 | 4.8 | B | 2231 | 2816 | 0 | 0 | 5047 | 2816 |
| 2023-02 | 4.8 | C | 2403 | 3440 | 0 | 0 | 5843 | 3440 |
| 2023-03 | 4.6 | B | 59 | 225 | 0 | 0 | 284 | 225 |
| 2023-03 | 4.6 | C | 18 | 82 | 1 | 0 | 101 | 83 |
| 2023-03 | 4.7 | B | 160 | 1801 | 23 | 0 | 1984 | 1824 |
| 2023-03 | 4.7 | C | 224 | 1390 | 18 | 0 | 1632 | 1408 |
| 2023-03 | 4.8 | B | 579 | 1160 | 0 | 0 | 1739 | 1160 |
| 2023-03 | 4.8 | C | 596 | 1459 | 0 | 0 | 2055 | 1459 |
| 2023-03 | 4.8.1 | B | 2748 | 5997 | 175 | 0 | 8920 | 6172 |
| 2023-03 | 4.8.1 | C | 2915 | 6680 | 252 | 0 | 9847 | 6932 |
| 2023-04 | 4.6 | B | 2 | 53 | 61 | 0 | 116 | 114 |
| 2023-04 | 4.6 | C | 0 | 7 | 11 | 0 | 18 | 18 |
| 2023-04 | 4.7 | B | 43 | 212 | 240 | 0 | 495 | 452 |
| 2023-04 | 4.7 | C | 26 | 210 | 187 | 0 | 423 | 397 |
| 2023-04 | 4.8.1 | B | 2660 | 5736 | 3503 | 0 | 11899 | 9239 |
| 2023-04 | 4.8.1 | C | 3226 | 6505 | 4132 | 0 | 13863 | 10637 |
| 2023-05 | 4.6 | B | 40 | 27 | 11 | 0 | 78 | 38 |
| 2023-05 | 4.7 | B | 62 | 60 | 87 | 2 | 211 | 149 |
| 2023-05 | 4.7 | C | 20 | 17 | 85 | 7 | 129 | 109 |
| 2023-05 | 4.8.1 | B | 2833 | 2440 | 5969 | 451 | 11693 | 8860 |
| 2023-05 | 4.8.1 | C | 3709 | 3353 | 7782 | 566 | 15410 | 11701 |
| 2023-05 | 4.9 | B | 699 | 246 | 0 | 0 | 945 | 246 |
| 2023-05 | 4.9 | C | 968 | 285 | 104 | 31 | 1388 | 420 |
| 2023-06 | 4.6 | B | 0 | 1 | 24 | 35 | 60 | 60 |
| 2023-06 | 4.7 | B | 0 | 5 | 39 | 74 | 118 | 118 |
| 2023-06 | 4.7 | C | 20 | 14 | 14 | 18 | 66 | 46 |
| 2023-06 | 4.8.1 | B | 399 | 632 | 1994 | 3037 | 6062 | 5663 |
| 2023-06 | 4.8.1 | C | 734 | 1140 | 2828 | 4253 | 8955 | 8221 |
| 2023-06 | 4.9 | B | 2389 | 2109 | 1163 | 609 | 6270 | 3881 |
| 2023-06 | 4.9 | C | 3248 | 2736 | 1469 | 936 | 8389 | 5141 |
| 2023-07 | 4.6 | B | 0 | 0 | 0 | 11 | 11 | 11 |
| 2023-07 | 4.7 | B | 0 | 0 | 0 | 10 | 10 | 10 |
| 2023-07 | 4.7 | C | 11 | 14 | 12 | 25 | 62 | 51 |

… (300 more rows in the original file)

**Sheet: House list**

| Tradewater house list, with the days each house is empty |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the list dated 18 May 2026. First and last empty day are worked out: the day after catch to the day before placement. "Can be done" follows the dates on the sheet "5.8 and July". First-house candidates have a backup thermostat and a separate alarm dialer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Farm | Farm name | County | House | Board | Version today | Backup thermostat | Backup last tested | Separate alarm dialer | Last catch | Planned catch | Next placement | First empty day | Last empty day | Can be done in the dates set? |
| TW-001 | Glenville | Henderson | 1 | C | 5.6 | N |   | Y | 2026-04-29 |   | 2026-05-19 | 2026-04-30 | 2026-05-18 | 0 |
| TW-001 | Glenville | Henderson | 2 | C | 5.6 | N |   | Y |   | 2026-07-06 | 2026-07-22 | 2026-07-07 | 2026-07-21 | 0 |
| TW-001 | Glenville | Henderson | 3 | C | 5.6 | N |   | Y |   | 2026-07-05 | 2026-07-21 | 2026-07-06 | 2026-07-20 | 0 |
| TW-002 | Lisman | Muhlenberg | 1 | C | 5.6 | N |   | N | 2026-05-08 |   | 2026-05-20 | 2026-05-09 | 2026-05-19 | 0 |
| TW-002 | Lisman | Muhlenberg | 2 | C | 5.6 | N |   | N | 2026-05-07 |   | 2026-05-19 | 2026-05-08 | 2026-05-18 | 0 |
| TW-002 | Lisman | Muhlenberg | 3 | C | 5.6 | N |   | N | 2026-05-08 |   | 2026-05-20 | 2026-05-09 | 2026-05-19 | 0 |
| TW-002 | Lisman | Muhlenberg | 4 | C | 5.6 | N |   | N | 2026-05-07 |   | 2026-05-19 | 2026-05-08 | 2026-05-18 | 0 |
| TW-003 | Elk Creek | Hopkins | 1 | C | 5.6 | N |   | Y |   | 2026-06-23 | 2026-07-09 | 2026-06-24 | 2026-07-08 | 1 |
| TW-003 | Elk Creek | Hopkins | 2 | C | 5.6 | N |   | Y |   | 2026-06-21 | 2026-07-07 | 2026-06-22 | 2026-07-06 | 1 |
| TW-003 | Elk Creek | Hopkins | 3 | C | 5.6 | N |   | Y |   | 2026-06-22 | 2026-07-08 | 2026-06-23 | 2026-07-07 | 1 |
| TW-003 | Elk Creek | Hopkins | 4 | C | 5.6 | N |   | Y |   | 2026-06-22 | 2026-07-08 | 2026-06-23 | 2026-07-07 | 1 |
| TW-004 | Rumsey | Union | 1 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-08 |   | 2026-05-26 | 2026-05-09 | 2026-05-25 | 0 |
| TW-004 | Rumsey | Union | 2 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   | 2026-05-27 | 2026-05-10 | 2026-05-26 | 0 |
| TW-004 | Rumsey | Union | 3 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-07 |   | 2026-05-25 | 2026-05-08 | 2026-05-24 | 0 |
| TW-004 | Rumsey | Union | 4 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   | 2026-05-27 | 2026-05-10 | 2026-05-26 | 0 |
| TW-004 | Rumsey | Union | 5 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-07 |   | 2026-05-25 | 2026-05-08 | 2026-05-24 | 0 |
| TW-004 | Rumsey | Union | 6 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   | 2026-05-27 | 2026-05-10 | 2026-05-26 | 0 |
| TW-005 | Old Sebree Road | Hopkins | 1 | C | 5.6 | N |   | Y |   | 2026-06-15 | 2026-06-30 | 2026-06-16 | 2026-06-29 | 1 |
| TW-005 | Old Sebree Road | Hopkins | 2 | C | 5.6 | N |   | Y |   | 2026-06-16 | 2026-07-01 | 2026-06-17 | 2026-06-30 | 1 |
| TW-006 | Wheatcroft | Hopkins | 1 | D | 5.6 | N |   | N |   | 2026-05-19 | 2026-06-01 | 2026-05-20 | 2026-05-31 | 0 |
| TW-006 | Wheatcroft | Hopkins | 2 | D | 5.6 | N |   | N | 2026-05-17 |   | 2026-05-30 | 2026-05-18 | 2026-05-29 | 0 |
| TW-007 | Buttonsberry | Muhlenberg | 1 | C | 5.6 | N |   | Y |   | 2026-06-28 | 2026-07-11 | 2026-06-29 | 2026-07-10 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 2 | C | 5.6 | N |   | Y |   | 2026-06-30 | 2026-07-13 | 2026-07-01 | 2026-07-12 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 3 | C | 5.6 | N |   | Y |   | 2026-06-28 | 2026-07-11 | 2026-06-29 | 2026-07-10 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 4 | C | 5.6 | N |   | Y |   | 2026-06-28 | 2026-07-11 | 2026-06-29 | 2026-07-10 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 5 | C | 5.6 | N |   | Y |   | 2026-06-29 | 2026-07-12 | 2026-06-30 | 2026-07-11 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 6 | C | 5.6 | N |   | Y |   | 2026-06-30 | 2026-07-13 | 2026-07-01 | 2026-07-12 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 7 | C | 5.6 | N |   | Y |   | 2026-06-29 | 2026-07-12 | 2026-06-30 | 2026-07-11 | 1 |
| TW-007 | Buttonsberry | Muhlenberg | 8 | C | 5.6 | N |   | Y |   | 2026-06-29 | 2026-07-12 | 2026-06-30 | 2026-07-11 | 1 |
| TW-008 | Weirs Creek | Hopkins | 1 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-05-21 | 2026-06-07 | 2026-05-22 | 2026-06-06 | 0 |
| TW-008 | Weirs Creek | Hopkins | 2 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-05-20 | 2026-06-06 | 2026-05-21 | 2026-06-05 | 0 |
| TW-008 | Weirs Creek | Hopkins | 3 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-05-21 | 2026-06-07 | 2026-05-22 | 2026-06-06 | 0 |
| TW-008 | Weirs Creek | Hopkins | 4 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-05-22 | 2026-06-08 | 2026-05-23 | 2026-06-07 | 0 |
| TW-009 | Beulah Church | Hopkins | 1 | C | 5.6 | Y | 2026-04-04 | Y |   | 2026-06-14 | 2026-07-02 | 2026-06-15 | 2026-07-01 | 1 |
| TW-009 | Beulah Church | Hopkins | 2 | C | 5.6 | Y | 2026-04-04 | Y |   | 2026-06-15 | 2026-07-03 | 2026-06-16 | 2026-07-02 | 1 |
| TW-010 | Pratt Hollow | Hopkins | 1 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-05-19 | 2026-06-06 | 2026-05-20 | 2026-06-05 | 0 |
| TW-010 | Pratt Hollow | Hopkins | 2 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-05-20 | 2026-06-07 | 2026-05-21 | 2026-06-06 | 0 |
| TW-010 | Pratt Hollow | Hopkins | 3 | B | 5.6 | Y | 2026-03-07 | N | 2026-05-18 |   | 2026-06-05 | 2026-05-19 | 2026-06-04 | 0 |
| TW-010 | Pratt Hollow | Hopkins | 4 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-05-19 | 2026-06-06 | 2026-05-20 | 2026-06-05 | 0 |
| TW-011 | Jewel City | Union | 1 | B | 5.6 | N |   | N |   | 2026-07-04 | 2026-07-19 | 2026-07-05 | 2026-07-18 | 0 |
| TW-011 | Jewel City | Union | 2 | C | 5.6 | N |   | N |   | 2026-07-04 | 2026-07-19 | 2026-07-05 | 2026-07-18 | 0 |
| TW-012 | Island Station | Hopkins | 1 | C | 5.6 | N |   | N | 2026-05-05 |   | 2026-05-20 | 2026-05-06 | 2026-05-19 | 0 |
| TW-012 | Island Station | Hopkins | 2 | C | 5.6 | N |   | N | 2026-05-06 |   | 2026-05-21 | 2026-05-07 | 2026-05-20 | 0 |
| TW-012 | Island Station | Hopkins | 3 | C | 5.6 | N |   | N | 2026-05-07 |   | 2026-05-22 | 2026-05-08 | 2026-05-21 | 0 |
| TW-012 | Island Station | Hopkins | 4 | C | 5.6 | N |   | N | 2026-05-07 |   | 2026-05-22 | 2026-05-08 | 2026-05-21 | 0 |
| TW-012 | Island Station | Hopkins | 5 | C | 5.6 | N |   | N | 2026-05-05 |   | 2026-05-20 | 2026-05-06 | 2026-05-19 | 0 |
| TW-012 | Island Station | Hopkins | 6 | C | 5.6 | N |   | N | 2026-05-07 |   | 2026-05-22 | 2026-05-08 | 2026-05-21 | 0 |
| TW-013 | Vaughn Ridge | Hopkins | 1 | C | 5.6 | N |   | N |   | 2026-07-01 | 2026-07-20 | 2026-07-02 | 2026-07-19 | 0 |
| TW-013 | Vaughn Ridge | Hopkins | 2 | C | 5.6 | N |   | N |   | 2026-07-01 | 2026-07-20 | 2026-07-02 | 2026-07-19 | 0 |
| TW-013 | Vaughn Ridge | Hopkins | 3 | C | 5.6 | N |   | N |   | 2026-07-01 | 2026-07-20 | 2026-07-02 | 2026-07-19 | 0 |
| TW-013 | Vaughn Ridge | Hopkins | 4 | B | 5.6 | N |   | N |   | 2026-06-29 | 2026-07-18 | 2026-06-30 | 2026-07-17 | 1 |
| TW-013 | Vaughn Ridge | Hopkins | 5 | B | 5.6 | N |   | N |   | 2026-06-29 | 2026-07-18 | 2026-06-30 | 2026-07-17 | 1 |
| TW-014 | Deer Creek | Henderson | 1 | D | 5.6 | N |   | Y |   | 2026-05-22 | 2026-06-10 | 2026-05-23 | 2026-06-09 | 0 |
| TW-014 | Deer Creek | Henderson | 2 | D | 5.6 | N |   | Y |   | 2026-05-22 | 2026-06-10 | 2026-05-23 | 2026-06-09 | 0 |
| TW-014 | Deer Creek | Henderson | 3 | D | 5.6 | N |   | Y |   | 2026-05-22 | 2026-06-10 | 2026-05-23 | 2026-06-09 | 0 |
| TW-014 | Deer Creek | Henderson | 4 | D | 5.6 | N |   | Y |   | 2026-05-23 | 2026-06-11 | 2026-05-24 | 2026-06-10 | 0 |
| TW-014 | Deer Creek | Henderson | 5 | D | 5.6 | N |   | Y |   | 2026-05-22 | 2026-06-10 | 2026-05-23 | 2026-06-09 | 0 |

… (355 more rows in the original file)
