# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## THGC\_Telephone\_DR\_Plan\_2026-10-23.docx

[Open the file](output/THGC_Telephone_DR_Plan_2026-10-23.docx) · Word document, 127 KB

Ten telephone numbers answered for **Tres Hermanas Gas Company** by **Halvorsen Contact Services, Las Cruces**

Version 1, October 23, 2026. Required by Exhibit F, MSA THG-2026-0417. Replaces every earlier plan. Times are Mountain time. Keep a printed copy at the NOC and on the Gas Control desk.

#### Start here

**NOC:** find what you see in the table and go to that page. **Gas Control:** your page is the last one, page [18](#gas-control-desk-if-halvorsens-phones-fail).

| **What you see**                                                     | **What it is**                  | **Go to**                                                    |
|----------------------------------------------------------------------|---------------------------------|--------------------------------------------------------------|
| **Las Cruces evacuated, on fire, or nobody there can work**          | Building lost                   | 2.1, page [4](#las-cruces-building-lost)                     |
| **WAN-1 and WAN-2 alarms at Las Cruces**                             | Network connections lost        | 2.2, page [5](#las-cruces-network-connections-lost)          |
| **Las Cruces on generator or on battery**                            | Utility power lost              | 2.3, page [6](#utility-power-lost-at-las-cruces)             |
| **Phoenix or Dallas not answering, the other one fine**              | One data center lost            | 2.4, page [7](#one-data-center-lost)                         |
| **Robot test calls to 888-555-0142 fail on TransWest or on Corvane** | Toll-free carrier down          | 2.5 A to C, page [8](#a-carrier-lost-toll-free)              |
| **PRI alarm at Las Cruces, or 575-555-0121 does not ring through**   | Local telephone company trouble | 2.5 D to E, page [9](#continued-the-local-telephone-company) |
| **Phoenix and Dallas both not answering**                            | Both data centers lost          | 2.6, page [10](#both-data-centers-lost-the-last-resort)      |

###### Four rules for every event

- **The clock starts with the first call affected,** not when somebody declares it. Emergency numbers (Tier 1) must be back with a live agent in 15 minutes, at any hour.

- **Emergency numbers need no permission.** The NOC shift lead acts at once. If unsure, and the phone platform is up, switch on DR-THG-T1 first and find the cause afterwards.

- **Phone Gas Control within 10 minutes** whenever an emergency number is affected: 575-555-0190, then Richard Carroll at 575-555-0193. Do it even if the fix is not finished.

- **Write down the time of each step.** The incident report needs it.

###### The short version

In the 2026 tests, calls to the main emergency number reached Lubbock in 7 minutes with the building down, Dallas in 6 with Phoenix down, and the second carrier in 11 with TransWest down. The limit is 15. This winter’s recovery staff could have carried every hour of the January 23 to 25 storm. It is tight on storm weekends, and section 5 says where and what is being done. Two pieces have not been proved with real calls yet: several local calls redirecting at once, and the last-resort route to Gas Control. Both are in the test on **Tuesday, November 10, 2026**.

**Words used.** **ACD:** the phone system that queues calls and rings agents. **NOC:** Halvorsen’s Network Operations Center. **PRI:** the local circuit that brings the four 575 numbers into the Las Cruces building. **Redirect:** Border Valley’s automatic forwarding of those numbers when the PRI is down. **WAN-1, -2, -3:** the three data links at Las Cruces. **LeakDesk:** Tres Hermanas’s leak ticket web app. **TFN Registry, RespOrg:** where toll-free numbers are assigned to a carrier, and the account allowed to change them.

#### 1 The ten numbers

The phone system moved out of Las Cruces to Phoenix and Dallas in June, but the four 575 numbers still enter through the Las Cruces building on one local circuit (the PRI). They recover differently from the toll-free numbers.

[TABLE]

0150, 0151 and 0156 are closed on Thanksgiving, Christmas and New Year’s Day.

##### What happens to each number, and how long it takes

[TABLE]

**No change to any number:** utility power lost at Las Cruces while the generator runs (2.3), Dallas lost (2.4 B), Corvane down (2.5 C), or only one Las Cruces link lost (2.2 A). “About” marks an estimate; the other times were measured in the April and September 2026 tests. Times for 0150, 0151, 0156, 0158 and 0164 count within open hours.

#### 2 What to do

“By” is minutes from the first affected call. DR-THG-T1, -T2 and -BLDR are on/off profiles in the ACD admin page. They work the same whether Phoenix or Dallas is running the phone system.

##### 2.1 Las Cruces building lost

**What callers notice.** Calls in progress drop. Emergency callers wait on the line for about 7 minutes at first, then reach a live agent in Lubbock or Pueblo. Customer service is out for up to about 2 hours, then slow until at-home agents sign in. Pay by phone works as usual. Builders reach voicemail.

|     | **By**     | **Who**                       | **Do this**                                                                                                                                                                                                                                   |
|-----|------------|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | At once    | Las Cruces supervisor on duty | Get everyone out. From a mobile, phone the NOC: 602-555-0100. Say “Las Cruces is evacuated.” Send customer service agents home to their at-home kits.                                                                                         |
| 2   | 5 min      | NOC shift lead                | Switch on **DR-THG-T1**. No permission needed.                                                                                                                                                                                                |
| 3   | 5 min      | NOC                           | Friday 19:00 to Monday 07:00, November to March: send the on-call text to the four at-home emergency agents.                                                                                                                                  |
| 4   | 7 min      | NOC                           | **Shut the PRI, even if it still works.** On LCR-VGW01: configure terminal, controller T1 0/1/0, shutdown. The local numbers then redirect to Dallas by themselves. Skip this if the PRI is already down, or if Corvane is also down (2.5 C). |
| 5   | 10 min     | NOC                           | Phone Gas Control: 575-555-0190, then 575-555-0193.                                                                                                                                                                                           |
| 6   | 12 min     | NOC                           | Call 888-555-0142 (English, then press 2), 575-555-0121, -0147 and -0170. A live agent must answer each one.                                                                                                                                  |
| 7   | If needed  | NOC                           | **A local number fails its test, or you cannot reach the gateway:** phone Border Valley, 888-555-0114. Ask for a manual redirect to 214-555-0131, order BVT-26-07718. Allow 34 minutes. Tell Gas Control.                                     |
| 8   | 20 min     | NOC                           | Phone Kyle Bishop, 575-555-0119. If he does not answer, Roy Fowler, 806-555-0122.                                                                                                                                                             |
| 9   | 30 min     | Kyle Bishop or Roy Fowler     | Say go for Tier 2 and Tier 3. NOC switches on **DR-THG-T2** and **DR-THG-BLDR**. At night, have agents signed in before 07:00 (08:00 Saturday).                                                                                               |
| 10  | 60 min     | Jessica Rodriguez             | Tell Pamela Wheeler, 575-555-0196. Send Gas Control the first written update, then one at least every hour.                                                                                                                                   |
| 11  | 1 h 50 min | Roy Fowler; Pueblo            | Move customer service agents over (Pueblo: weekdays only).                                                                                                                                                                                    |
| 12  | 2 h 35 min | Sven Stephens                 | Have at-home agents signed in: at least 5 on a weekday, 6 on a Saturday.                                                                                                                                                                      |
| 13  | Then       | NOC                           | Test 0150, 0151, 0156, 0158 and 0164. To go back, see section 3.                                                                                                                                                                              |

| **Numbers**              | **Expected**                 | **Exhibit F limit** | **Result**                |
|--------------------------|------------------------------|---------------------|---------------------------|
| 0142                     | 7 min (Pueblo 9, at-home 12) | 15 min              | **Met in April**          |
| 0121, 0147, 0170         | About 8 min                  | 15 min              | **Expected to meet\***    |
| 0121, 0147, 0170 by hand | 34 min from the request      | 15 min              | **Misses. Fallback only** |
| 0150, 0151, 0156, 0158   | 1 h 50 min to 2 h 35 min     | 4 open hours        | **Met in April\***        |
| 0160; 0164               | No change; about 30 min      | 24 h                | **Expected to meet**      |

\* The redirect has been tried with one call only (July, 40 seconds) and never with 0158. Both are in the November 10 test.

##### 2.2 Las Cruces network connections lost

###### A. One link down (WAN-1 or WAN-2)

Callers notice nothing. Traffic moves to the other link in about 3 seconds. NOC: open a ticket with the carrier (Desert Fiber for WAN-1, 888-555-0171; Organ View for WAN-2, 888-555-0136) and check that WAN-3 is up and ready. Both links hang on the same poles on Foothills Rd for 0.4 mile, so the second may follow the first.

###### B. Both links down, WAN-3 cellular working

**What callers notice.** Calls in progress drop. Emergency callers wait up to about 7 minutes, then reach Lubbock or Pueblo, and Las Cruces again once agents have signed back in. Customer service is back in about 15 minutes.

|     | **By**                                           | **Who**                       | **Do this**                                                                                                                                            |
|-----|--------------------------------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 1 min                                            | Automatic                     | WAN-3 comes up by itself in about 45 seconds, for Tres Hermanas seats and the voice gateway only. Other programs stay blocked: do not open it to them. |
| 2   | 5 min                                            | NOC shift lead                | Switch on **DR-THG-T1** so Lubbock and Pueblo answer while Las Cruces signs in. Friday 19:00 to Monday 07:00, also send the on-call text.              |
| 3   | 5 min                                            | Las Cruces supervisor on duty | Have every Tres Hermanas agent sign in again, emergency desk first.                                                                                    |
| 4   | 10 min                                           | NOC                           | Phone Gas Control: 575-555-0190, then 575-555-0193.                                                                                                    |
| 5   | 12 min                                           | NOC                           | Test 0142, 0121, 0147 and 0170, then 0150 and 0158 in open hours. If the local numbers fail, check whether the PRI dropped and redirected.             |
| 6   | 15 min                                           | NOC                           | Open tickets with both carriers. Say it may be the shared pole line on Foothills Rd, east of the building.                                             |
| 7   | 60 min                                           | Jessica Rodriguez             | Tell Pamela Wheeler. Hourly written updates to Gas Control until normal.                                                                               |
| 8   | When Las Cruces is signed in and tests are clean | NOC shift lead                | DR-THG-T1 may go off if Gas Control agrees and it is outside 06:00-09:00 and 16:00-20:00. Otherwise leave it on.                                       |

###### C. All three links down

Treat it as a lost building. Go to 2.1, step 2. The gateway drops the PRI by itself when it can reach neither data center, so step 4 should already be done. Check it with a test call. Customer service agents go home to their kits.

[TABLE]

April’s test used a loaner cellular unit. The installed WAN-3 unit gets its first test on November 10.

##### 2.3 Utility power lost at Las Cruces

**What callers notice.** Nothing while the generator runs. Batteries hold the equipment rooms and all agent desks for 30 minutes, and the generator takes the load in 11 seconds. A full tank (600 gallons at 17.5 an hour) lasts **34 hours**. Fuel is guaranteed within 24 hours of the call, so the call must never wait past hour 10. We make it in the first hour.

| **If the generator does not start, or stops:** you have 30 minutes of battery. Do not wait for a repair. Go to 2.1, step 2, now. |
|----------------------------------------------------------------------------------------------------------------------------------|

|     | **Time on generator** | **Who**                                 | **Do this**                                                                                                                                       |
|-----|-----------------------|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | First 15 min          | Willie Armstrong, Las Cruces facilities | Confirm that the generator has the load. Read the tank. Tell the NOC, 602-555-0100.                                                               |
| 2   | Within 1 hour         | Willie Armstrong                        | Phone Rincon Fuel & Lube, 575-555-0168, account 4410. Order a full fill and write down the promised time.                                         |
| 3   | Within 1 hour         | NOC                                     | Warn Roy Fowler, the Pueblo floor desk and Sven Stephens that a move may follow. Tell Gas Control and Pamela Wheeler as a courtesy.               |
| 4   | Hour 12               | Willie Armstrong                        | Read the tank: about 390 gallons should be left. If it is lower, work out the new empty time and tell the NOC. Chase the delivery.                |
| 5   | Each delivery         | Willie Armstrong                        | Order the next one the same hour.                                                                                                                 |
| 6   | Hour 25, no fuel      | Kyle Bishop (Roy Fowler if not reached) | Say go for a planned move. About 160 gallons, or 9 hours, are left. NOC switches on DR-THG-T2 and DR-THG-BLDR; agents sign in at the other sites. |
| 7   | Hour 28, no fuel      | NOC shift lead                          | Switch on DR-THG-T1. Phone Gas Control first. Test 0142, then shut the PRI and test 0121, 0147, 0170 and 0158, as in 2.1.                         |
| 8   | Hour 31               | Willie Armstrong                        | If there is still no fuel, shut the building systems down in order, with about 3 hours in hand.                                                   |

| **Numbers**                 | **Expected**                                    | **Exhibit F limit** | **Result**                   |
|-----------------------------|-------------------------------------------------|---------------------|------------------------------|
| All ten, generator running  | No interruption                                 | As tier             | **Met in April, 4-hour run** |
| All ten, generator fails    | As 2.1, started on battery                      | As tier             | **As 2.1**                   |
| All ten, no fuel by hour 25 | Planned move, few seconds’ gap on local numbers | As tier             | **Expected to meet**         |

**In a wide outage, at-home agents may have no power either.** Count only the ones who have signed in. See section 5, thin spots 1 and 4.

##### 2.4 One data center lost

###### A. Phoenix lost

**What callers notice.** Calls in progress drop. For about 6 minutes, new emergency calls may wait or fail; then a live agent answers. Customer service is back in about 11 minutes and pay by phone in 6.

|     | **By** | **Who**                                       | **Do this**                                                                                                                                                                   |
|-----|--------|-----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 1 min  | Automatic                                     | Toll-free calls roll to the Dallas trunks in 8 seconds. The phone system starts up in Dallas by itself. The Las Cruces gateway sends local calls to Dallas.                   |
| 2   | 5 min  | NOC                                           | Confirm ACD-DAL is active. If the NOC’s own Phoenix lines are down, use and give out 214-555-0100.                                                                            |
| 3   | 5 min  | Supervisors in Las Cruces, Lubbock and Pueblo | Every agent signs in again, emergency desk first.                                                                                                                             |
| 4   | 10 min | NOC                                           | Phone Gas Control: 575-555-0190, then 575-555-0193.                                                                                                                           |
| 5   | 10 min | NOC                                           | Test 0142 (both languages), 0121, 0147, 0170 and 0160; then 0150 and 0158 in open hours. **If no live agent has answered 0142 by now,** the shift lead switches on DR-THG-T1. |
| 6   | 60 min | Jessica Rodriguez                             | Tell Pamela Wheeler. Hourly written updates to Gas Control until normal.                                                                                                      |

###### B. Dallas lost

**What callers notice.** Nothing. Phoenix is the live side. But the local redirect points at Dallas, so until it is moved a lost building would strand the local numbers.

|     | **By**                                    | **Who** | **Do this**                                                                                                                                       |
|-----|-------------------------------------------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 15 min                                    | NOC     | Phone Border Valley repair, 888-555-0114. Ask them to point redirect order BVT-26-07718 at the Phoenix spare, **602-555-0177**. Allow 34 minutes. |
| 2   | When Border Valley confirms               | NOC     | Note the new target in the shift log. If the building is lost before then, leave the PRI up for as long as it works.                              |
| 3   | When Dallas is back and steady for 60 min | NOC     | Have Border Valley point it back to **214-555-0131**. Place a test call.                                                                          |

| **Numbers**            | **Expected**    | **Exhibit F limit**         | **Result**           |
|------------------------|-----------------|-----------------------------|----------------------|
| 0142, Phoenix lost     | 6 min           | 15 min                      | **Met in April**     |
| 0121, 0147, 0170       | About 6 min     | 15 min                      | **Expected to meet** |
| 0150, 0151, 0156, 0164 | 11 min          | 4 open hours; 24 h for 0164 | **Met in April**     |
| 0158                   | About 11 min    | 4 open hours                | **Expected to meet** |
| 0160                   | 6 min           | 24 h                        | **Met in April**     |
| All ten, Dallas lost   | No interruption | As tier                     | **Expected to meet** |

April’s times were not split out for the local numbers, and the test ran before Phoenix and Dallas went live in June. We will repeat it on the live system in the spring 2027 test.

##### 2.5 A carrier lost: toll-free

A robot calls 888-555-0142 through each toll-free carrier every 5 minutes, so the NOC hears about a toll-free failure quickly. It does not check the local numbers (open item 8).

###### A. TransWest, Phoenix trunks only

Callers notice 8 seconds of extra ringing. Calls roll to Dallas by themselves. NOC: open a TransWest ticket, 888-555-0107, account HCS-55120.

###### B. TransWest down

**What callers notice.** All six toll-free numbers fail, including 888-555-0142. The four local numbers still work.

|     | **By** | **Who**           | **Do this**                                                                                                                                                        |
|-----|--------|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 5 min  | NOC               | Robot alarm on TransWest. Dial 888-555-0142 once from an outside line to confirm.                                                                                  |
| 2   | 7 min  | NOC shift lead    | In the TFN Registry, activate **THGC-ALT**. It is pre-approved and moves all six numbers to Corvane. Portal down? Phone the registry, 888-555-0175, RespOrg HVC01. |
| 3   | 10 min | NOC               | Phone Gas Control, 575-555-0190. Say that the local numbers still work.                                                                                            |
| 4   | 12 min | NOC               | Test 0142 (both languages), then 0150, 0151, 0156, 0160 and 0164.                                                                                                  |
| 5   | 15 min | NOC               | Open a TransWest ticket, 888-555-0107.                                                                                                                             |
| 6   | 60 min | Jessica Rodriguez | Tell Pamela Wheeler. Hourly written updates to Gas Control until normal.                                                                                           |

###### C. Corvane down

Callers notice nothing, but two safety nets are gone: the second toll-free carrier, and **both** redirect targets for the local numbers (Dallas and the Phoenix spare). NOC: open a ticket, 888-555-0162, account C-90418. Tell Sean Harper. If Las Cruces has to be evacuated while Corvane is out, switch on DR-THG-T1 but **leave the PRI up**. If the PRI drops anyway, William Haddad and Gas Control may agree to point the redirect at 575-555-0190.

| **Numbers**                        | **Expected**            | **Exhibit F limit** | **Result**              |
|------------------------------------|-------------------------|---------------------|-------------------------|
| Six toll-free, TransWest down      | 11 min (retest, Sept 9) | 15 min for 0142     | **Met, 4 min to spare** |
| Six toll-free, Phoenix trunks only | 8 sec                   | 15 min for 0142     | **Met in April**        |
| All ten, Corvane down              | No interruption         | As tier             | **Expected to meet**    |

##### 2.5 continued: the local telephone company

###### D. Local circuit (PRI) down, Border Valley otherwise working

Callers to the four local numbers notice a short gap, then reach the usual Las Cruces agents through Dallas. Calls in progress on those numbers drop. NOC: test 0121, 0147, 0170 and 0158; phone Gas Control within 10 minutes; open a ticket with Border Valley, 888-555-0114, PRI 31/HCGS/018842/BVT. **If the test calls fail, go to E.**

###### E. Border Valley’s Las Cruces switch down

**What callers notice.** 575-555-0121, -0147, -0170 and -0158 are dead, and so is the redirect. Nothing at our end can move them. 888-555-0142 works.

|     | **By**     | **Who**                                                       | **Do this**                                                                                                                                                                                                                                                                                                  |
|-----|------------|---------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 10 min     | NOC                                                           | Phone Gas Control, 575-555-0190, then 575-555-0193. **In the same call, ask Tres Hermanas to send callers to 888-555-0142 and technicians to the same number.** Exhibit F requires this request within 30 minutes. Their own 575 lines may be down too; keep trying, and phone Pamela Wheeler, 575-555-0196. |
| 2   | 15 min     | NOC                                                           | Phone Border Valley, 888-555-0114. Get a ticket number and a time for repair.                                                                                                                                                                                                                                |
| 3   | 20 min     | Gas Control                                                   | Tell field technicians to dial 888-555-0142 in place of 575-555-0170.                                                                                                                                                                                                                                        |
| 4   | 30 min     | Tres Hermanas (Pamela Wheeler; IT service desk, 575-555-0199) | Put 888-555-0142 on the website banner and any other channel you use.                                                                                                                                                                                                                                        |
| 5   | Every hour | Jessica Rodriguez                                             | Written update to Gas Control until Border Valley is back. NOC then tests all four local numbers.                                                                                                                                                                                                            |

[TABLE]

##### 2.6 Both data centers lost: the last resort

**What callers notice.** At first, every number fails. Then emergency callers reach Gas Control directly. The other toll-free numbers play a recording in English and Spanish: leave the area and call 911 if you smell gas; for other business, call back later. Calls that reach Gas Control are not recorded by us.

|     | **By** | **Who**                                      | **Do this**                                                                                                                                                                                                                    |
|-----|--------|----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | 10 min | NOC                                          | Phone Gas Control, 575-555-0190, then 575-555-0193. Open the conference bridge, 602-555-0109, code 44718#. **Ask them to stay on it from a phone that is not one of the six emergency lines.**                                 |
| 2   | 10 min | NOC                                          | Phone William Haddad, 602-555-0112, and bring him onto the bridge.                                                                                                                                                             |
| 3   | 15 min | William Haddad, with Gas Control on the line | Say go.                                                                                                                                                                                                                        |
| 4   | 15 min | NOC                                          | **Start the slow part first.** Phone Border Valley, 888-555-0114: point redirect order BVT-26-07718 at Gas Control, **575-555-0190**. Allow 34 minutes. Minute 25 is the latest this call can go in and still meet 60 minutes. |
| 5   | 20 min | NOC                                          | In the TransWest portal, switch on route list **TW-THGC-LAST** (about 5 minutes). If THGC-ALT is active, put the registry back to THGC-NORM first, because this route works only on TransWest.                                 |
| 6   | 22 min | NOC                                          | Test 888-555-0142. Gas Control must answer.                                                                                                                                                                                    |
| 7   | 50 min | NOC                                          | When Border Valley confirms, check that the PRI is down. If it is still up, shut it (2.1, step 4). Test 0121, 0147 and 0170. Tell Gas Control on the bridge.                                                                   |
| 8   | 60 min | Jessica Rodriguez                            | Tell Pamela Wheeler. Hourly written updates to Gas Control until normal.                                                                                                                                                       |

[TABLE]

**It is six lines for everything.** When they are full, callers to 0142 hear the recording and callers to the local numbers hear a busy signal. Six lines carry an ordinary January hour (about 20 emergency calls) comfortably. At the peak of the January storm (85 calls an hour), about 3 in 10 would not get through on the first try, even with six people answering.

#### 3 Who can activate, and going back to normal

| **What**                                               | **Who decides**                                             | **If not reached**                    |
|--------------------------------------------------------|-------------------------------------------------------------|---------------------------------------|
| **Tier 1: DR-THG-T1, shutting the PRI, THGC-ALT**      | NOC shift lead, at once. No permission needed.              | The shift lead is always on duty      |
| **Tier 2 and Tier 3: DR-THG-T2, DR-THG-BLDR**          | Kyle Bishop, 575-555-0119                                   | Roy Fowler, 806-555-0122              |
| **Last resort: TW-THGC-LAST, redirect to Gas Control** | William Haddad, 602-555-0112, with Gas Control on the phone | **No deputy named yet (open item 7)** |

##### Going back

Wait until all of these are true:

- The cause is fixed, and everything has been steady for 60 minutes.

- Kyle Bishop and the Gas Control desk have both said yes.

- For Tier 1: it is not between 06:00 and 09:00 or between 16:00 and 20:00, and not in the middle of a cold snap.

|     | **Who**                       | **Do this**                                                                                                |
|-----|-------------------------------|------------------------------------------------------------------------------------------------------------|
| 1   | NOC                           | Put back builders (0164) and Tier 2 first: DR-THG-BLDR off, DR-THG-T2 off. Test 0150, 0151, 0156 and 0164. |
| 2   | Las Cruces supervisor on duty | Confirm to the NOC that emergency agents are signed in and ready.                                          |
| 3   | NOC                           | Put back carriers and circuits that were moved, using the table below. Test each one.                      |
| 4   | NOC shift lead                | Put back Tier 1 last: DR-THG-T1 off. At-home standby stays signed in until the tests pass.                 |
| 5   | NOC                           | Test every number that moved. Test 0142 in English and Spanish.                                            |
| 6   | NOC                           | Phone Gas Control: “Service is back to normal as of \[time\].” Log it. The 5-day report clock starts here. |

After a last resort, William Haddad and Gas Control may agree to come back sooner, as soon as one data center is answering, because six lines is worse than either site.

| **If you changed this**                                | **Put it back like this**                                                                                                        |
|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **PRI shut on LCR-VGW01**                              | controller T1 0/1/0, no shutdown. The redirect clears when the PRI is up. Test 0121, 0147, 0170 and 0158 (0158 in open hours).   |
| **Redirect target (Border Valley order BVT-26-07718)** | Phone 888-555-0114. Point it to Dallas, 214-555-0131. Allow 34 minutes. **Never leave it on Gas Control or Phoenix by mistake.** |
| **THGC-ALT (TFN Registry)**                            | Activate THGC-NORM.                                                                                                              |
| **TW-THGC-LAST (TransWest portal)**                    | Switch off. Confirm TW-THGC-01 is active. Test 0142 and 0150.                                                                    |

#### 4 Notices and contacts

| **Notice (Exhibit F.5)**                | **Who does it**                                                | **To**                                                             | **Deadline**                            |
|-----------------------------------------|----------------------------------------------------------------|--------------------------------------------------------------------|-----------------------------------------|
| **Phone call, any Tier 1 interruption** | NOC                                                            | Gas Control desk, 575-555-0190, then Richard Carroll, 575-555-0193 | 10 minutes from the first affected call |
| **Notice, Tier 2 or Tier 3**            | Jessica Rodriguez; the NOC if she is not reached in 15 minutes | Pamela Wheeler, 575-555-0196                                       | 60 minutes from the first affected call |
| **Written updates, Tier 1**             | Jessica Rodriguez; the NOC if she is not reached               | Gas Control desk, copy to Pamela Wheeler                           | At least every hour until normal        |
| **Written incident report**             | Jessica Rodriguez, from the NOC log                            | Pamela Wheeler                                                     | 5 business days after normal            |

| **What the NOC says to Gas Control:** “This is the Halvorsen NOC. At \[time\] we lost \[what\]. These numbers are affected: \[list\]. Calls are going to \[where\] now / by \[time\]. You need to \[nothing / send technicians to 888-555-0142 / stand by for calls\]. Next update at \[time\].” |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

Halvorsen Contact Services (all 24 hours unless noted)

[TABLE]

Tres Hermanas Gas Company (email addresses are open item 12)

| **Who**                                         | **Phone**              | **Call for**                      |
|-------------------------------------------------|------------------------|-----------------------------------|
| **Gas Control desk, 24 hours**                  | 575-555-0190 (6 lines) | Any Tier 1 interruption, by phone |
| **Richard Carroll, Gas Control supervisor**     | 575-555-0193           | If the desk does not pick up      |
| **Pamela Wheeler, customer operations manager** | 575-555-0196           | All tiers, updates, planned tests |
| **IT service desk**                             | 575-555-0199           | LeakDesk web app, website banner  |

Carriers and suppliers (all repair desks are 24 hours)

| **Company**                    | **Phone**    | **Our account** | **What it carries, and what to quote**                                        |
|--------------------------------|--------------|-----------------|-------------------------------------------------------------------------------|
| **TransWest Carrier Services** | 888-555-0107 | HCS-55120       | Toll-free, outbound. Trunk groups TW-TG-60177 (Phoenix), TW-TG-21440 (Dallas) |
| **Corvane Communications**     | 888-555-0162 | C-90418         | Second toll-free carrier, redirect numbers. CVN-PHX-0093, CVN-DAL-0094        |
| **Border Valley Telecom**      | 888-555-0114 | 575-0121-004    | Four local numbers. PRI 31/HCGS/018842/BVT, redirect order BVT-26-07718       |
| **TFN Registry help desk**     | 888-555-0175 | RespOrg HVC01   | Toll-free records. Only if the web portal is down                             |
| **Desert Fiber Networks**      | 888-555-0171 | DFN-3307        | LCR-WAN-1. DFN/ETH/204471                                                     |
| **Organ View Broadband**       | 888-555-0136 | OVB-70021       | LCR-WAN-2, OVB-LC-88213. Lubbock WAN-2, OVB-LB-40127                          |
| **BluePeak Wireless**          | 888-555-0129 | BP-1180-22      | LCR-WAN-3, fixed wireless 575-555-0183. Pueblo WAN-2, 719-555-0186            |

… (the rest is in the original file)
