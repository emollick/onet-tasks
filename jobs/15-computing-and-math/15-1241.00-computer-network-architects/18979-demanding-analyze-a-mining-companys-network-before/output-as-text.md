# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BNM\_renewal\_LFS-Q-26-0417\_report.docx

[Open the file](output/BNM_renewal_LFS-Q-26-0417_report.docx) · Word document, 176 KB

For Christine Aguilar, CFO, Birch Narrows Mining Company. 17 March 2026. From Network Architecture, Laurentian Fiber Services.

#### The decision

**Do not sign the order form dated 4 March. Have us reissue it with the lines in section 3, and sign that version by 31 March, at \$17,420 a month.** Eleven of the 13 lines differ from the proposal.

#### The money

|                     | **Monthly**  | **36 months** | **Monthly change from today** |
|---------------------|--------------|---------------|-------------------------------|
| Today               | \$16,270     | \$585,720     |                               |
| Proposed on 4 March | \$18,630     | \$670,680     | \+ \$2,360                    |
| **Corrected form**  | **\$17,420** | **\$627,120** | **+ \$1,150**                 |

The corrected form costs \$43,560 less than the proposal over the term, and \$41,400 more than staying as you are. The added spending is \$2,760 a month at three places that are too small. Cuts of \$1,610 a month at three places you overpay for offset part of it.

#### The reasons

- **The proposal buys size where size is not the problem.** It spends \$3,050 a month on larger circuits for the pit, Chicago, the lab and the rail shop. None of them would fix the complaint it was bought for.

- **It misses the three places that are short.** The plant line is 90% full in its busiest month. The dock gets 36 new cameras in August. The main connection at Lake Avenue depends on two links, and neither can carry the load alone if the other fails.

- **It removes the dock’s backup line because of one winter day.** On 17 February the dock was in winter lay-up, at less than half its autumn load. In ten of the last twelve months the dock carried more than that backup line can hold. It should be kept and enlarged.

- **It keeps you paying for things you do not use:** a warehouse that closed in August, and far more capacity than headquarters and the core shed need.

#### The five complaints

All five have a cause. Two are settings on our equipment (pit uploads, midday slowness). We can correct both free of charge on 24 March if you ask by Thursday 19 March, whether or not you have signed. One is the plant line, which is too small. One is a setting on your servers, which can be changed once the plant line is larger. One was a one-time file copy that ended on 26 February.

**Much of this is our fault.** Our portal showed the plant line at 11% when it was near 90%, and our staff answered your complaints from that screen.

#### What could still change the cost

- Your own equipment at Lake Avenue may need new ports for the larger connection. We have no price for that. Susan Lynch should confirm it before you sign.

- The Internet line may need the next size later, at \$1,900 a month more. That can be judged only after the midday fault is fixed, and it can be ordered at the same price at any point in the term. Circuits can be raised during the 36 months but not lowered, so it is safer to raise a line later than to buy too much now.

#### 1. The 13 circuits

Load is measured as your standard BNM-NET-STD-07 requires: the 95th percentile of 5-minute averages, in the busier direction, for the busiest month of the last 24. The sizing point is October 2028, the last autumn peak in the term. It includes growth and your approved projects. All figures are in Mbps.

| **Circuit**          | **You pay for** | **Portal, Feb** | **Load now**              | **Share of what you pay for** | **Load Oct 2028**      | **Share of what you pay for** | **Sign**    |
|----------------------|-----------------|-----------------|---------------------------|-------------------------------|------------------------|-------------------------------|-------------|
| **01 Hub, Lake Ave** | 2 x 1G          | 56.7%           | 1,181.1                   | 59% (one link: 118%)          | 1,636.4                | 82% (one link: 149%)          | **2 x 10G** |
| **02 Plant**         | 300             | 11.3%           | 270.4                     | 90%                           | 393.2 night, 348.6 day | 131%                          | **500**     |
| **03 Pit**           | 200             | 8.0%            | 79.9                      | 40%                           | 129.4                  | 65%                           | **200**     |
| **04 Dock primary**  | 200             | 6.1%            | 163.9                     | 82%                           | 367.6                  | 184%                          | **500**     |
| **05 Dock diverse**  | 100             | 0.1%            | 0.8 idle, 163.9 as backup | 1%, 164% as backup            | 223.6 as backup        | 224%                          | **300**     |
| **06 Chicago DR**    | 500             | 15.0%           | 150.6                     | 30%                           | 270.3                  | 54%                           | **500**     |
| **07 Internet**      | 1000            | 55.6%           | 556.5                     | 56%                           | 695.4                  | 70%                           | **1000**    |
| **08 Headquarters**  | 500             | 9.5%            | 98.3                      | 20%                           | 112.5                  | 23%                           | **200**     |
| **09 Lab**           | 100             | 95.0%           | 36.0                      | 36%                           | 41.7                   | 42%                           | **100**     |
| **10 Rail shop**     | 100             | 3.8%            | 38.0                      | 38%                           | 43.0                   | 43%                           | **100**     |
| **11 Tailings**      | 50              | 4.4%            | 4.5                       | 9%                            | 5.5                    | 11%                           | **50**      |
| **12 Core shed**     | 100             | 13.6%           | 13.6                      | 14%                           | 14.6                   | 15%                           | **50**      |
| **13 Aurora**        | 100             | 0.0%            | 0, closed                 | 0%                            | 0                      | 0%                            | **Remove**  |

Shaded cells break a limit in your standard: 80% in normal use, or 100% when one circuit or link fails. One hub link is tested without cameras, so it carries 1,492.4 in 2028. Dock diverse is also tested without cameras. Plant and Chicago include the nightly copy running at the speed set out under C-3. The lab figure leaves out the archive copy in February.

##### Why the portal percentages mislead

- **They divide by the port, not by the rate you pay for.** The pit has a 1,000 port and a 200 rate, so 40% shows as 8%.

- **The plant reading is wrong.** Since the plant rate rose to 300 in May 2023 we have polled it with an old counter that restarts at zero every 114.5 Mbps. Section 2, C-1, has the proof.

- **The hub figure averages two unequal links.** In February one ran at 93% and the other at 21%. The average, 57%, describes neither.

#### 2. The five complaints

##### C-1 Plant control room: historian gaps and slow screens

| **Cause**    | The plant circuit is full in working hours, so control traffic waits in line behind everything else. The hub fault in C-4 adds lost packets on top.                                                                                                                                                                                                                                                                                                                                                                                                       |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evidence** | All site traffic leaves through the hub, so hub total minus the other sites gives the plant. The result differs from our portal by whole multiples of 114.5, which is the signature of the counter restarting. February load was 268, not 113. The router’s own byte count agrees within 0.4%. At 11:38 on 9 March the port was carrying 261. Between 10:00 and 15:00 on weekdays the round trip to the plant rises from 4 ms to 25 ms. Internet and rail shop traffic crosses the same hub link and gains about 2 ms, so the delay is at the plant line. |
| **Fix**      | Raise the circuit to 500, and fix the hub links (C-4). Read the circuit with the 64-bit counter. At the plant router, put Operations and Voice ahead of other traffic. That last step helps at once and needs no order.                                                                                                                                                                                                                                                                                                                                   |
| **Whose**    | **Ours:** circuit, counter and hub links. **Yours:** plant router speed limit and priority.                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

| (picture)                                                                             | (picture)                                              |
|---------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| Plant circuit, Wednesday 18 February. The portal misses two counter restarts for most of the day. | The two hub links, weekday average by hour, 8 February to 7 March. |

##### C-2 Pit: survey and scan uploads slow

| **Cause**    | A burst setting on our port at Babbitt. When we raised the pit from 50 to 200 in October 2023 we left the burst allowance at 62,500 bytes. Your router sends at 1,000, so a file copy overruns it in milliseconds, and we drop the excess. The copy then backs off.                                                                                                                 |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evidence** | The allowance is 2.5 ms of traffic. Every other port of yours has 100 ms. Our port has dropped 49.5 million pit packets since 8 February on a circuit that is only 40% full. On 1 March one copy reached 38 Mbps and eight together 97, but evenly paced traffic ran at 150 with almost no loss. The line is fine. At 500 with the same setting the allowance would shrink to 1 ms. |
| **Fix**      | Set the burst allowance to 2,500,000 bytes, free of charge. Limit the pit router to 200 with dispatch traffic first, or a working upload will crowd out fleet dispatch. Expect 7.1 GB in about 6 minutes, against 29 on 19 February.                                                                                                                                                |
| **Whose**    | **Ours:** the burst setting, which is the cause. **Yours:** the limit and priority on the pit router.                                                                                                                                                                                                                                                                               |

##### C-3 Replication to Chicago runs past 06:00

| **Cause**    | A setting on your servers. The copy is one connection, and the servers allow it 262,144 bytes in transit at a time. Over a 16.8 ms round trip that caps it at 124.8 Mbps on any circuit.                                                                                                                                                                                 |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evidence** | The job averaged 124.3 over 27 nights, and 21 of them ran past 06:00. At that speed ten hours moves 559 GB. The average night is now 593 GB and the largest was 674. On 1 March one connection from the hub to Chicago ran at 161 with the standard setting and 459 with a 4 MB setting, on the circuit you have today. A 1,000 circuit would finish at the same minute. |
| **Fix**      | Cap the job at 240, then raise the server setting to 4 MB. The largest night would finish near 02:15 now, and by 05:42 in October 2028. **This has to wait for the plant circuit.** The plant already runs at 240.6 at night against a limit of 240 (your 6.3), so a faster copy on today’s line would break the standard.                                               |
| **Whose**    | **Yours:** Christina Nunez, once our plant upgrade is live. **Ours:** we should have told you this when you raised it in March 2025. Instead we suggested a larger circuit.                                                                                                                                                                                              |

##### C-4 Midday slowness: rail shop, web and Teams

| **Cause**    | One of the two hub links is overloaded while the other is nearly idle. Our router at Lake Avenue picks a link from each site’s hardware address, so a site always lands on the same one. Plant, pit, Internet and rail shop all land on link 1.                                                                                                                                                                                                                                                                                                 |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evidence** | From 10:00 to 15:00 on weekdays link 1 averages 918 and link 2 averages 186. Link 1 has dropped 318 million packets since 8 February and link 2 none. Those four circuits lose about 0.85% of packets in those hours and the others almost none. The rail shop’s own circuit is at 38%. Headquarters has a clean circuit, but its web and Teams traffic comes in over the Internet circuit on link 1. That is why its internal file shares stay fast. Our 1 March tests missed this because they ran early on a Sunday, when the link is quiet. |
| **Fix**      | Spread traffic by IP address instead, free of charge. The setting covers our whole Lake Avenue router, so our change control has to approve it. If it does not, we move the plant to link 2 (670 and 473 at the February 95th percentile). Then replace both links with 2 x 10G, because one 1G link cannot carry the load if the other fails.                                                                                                                                                                                                  |
| **Whose**    | **Ours.** You need two 10G ports on your hub router.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

##### C-5 Lab: everything slow

| **Cause**    | Your own one-time archive copy to the Duluth NAS (project P-211). It took all the capacity left on the line, day and night.                                                                                                  |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Evidence** | One machine, 10.48.6.30, sent 13.7 TB between 10 February 09:20 and 26 February 03:40. With it the lab ran at 95 and the round trip was 40 ms. After it, 37 and 4.5 ms. Your front desk wrote “better today” on 27 February. |
| **Fix**      | None needed. Close it. Next time, limit a bulk copy from the lab to 40 Mbps in daytime.                                                                                                                                      |
| **Whose**    | **Yours,** and finished. **Ours:** we saw a full line and passed it to sales without looking at what filled it.                                                                                                              |

##### Where the fault is ours

The wrong plant counter since May 2023. The pit burst setting since October 2023. The hub link choice, and 318 million drops on our own port that nobody reported to you. Portal percentages that divide by the port. Five complaints answered from that portal, with two passed to sales (C-3, C-5) and one to the renewal (C-2). Aurora: our port has been dead since 3 September and we kept billing. From September to April that comes to \$5,520. Whether any of it is credited is for you and Dakota to settle, because the papers I have do not decide it.

#### 3. The order form as it should read

| **Circuit**         | **Now** | **Dakota** | **Sign**    | **\$ now** | **\$ Dakota** | **\$ sign** | **Why, and where I disagree with Dakota**                                                                               |
|---------------------|---------|------------|-------------|------------|---------------|-------------|-------------------------------------------------------------------------------------------------------------------------|
| **01 Hub**          | 2 x 1G  | 2 x 1G     | **2 x 10G** | 450        | 450           | 1,500       | **Disagree.** 57% is an average. One link alone would face 1,181 today.                                                 |
| **02 Plant**        | 300     | 300        | **500**     | 1,240      | 1,240         | 1,690       | **Disagree.** 11% is a faulty reading, it was 90%. It is not the HMI server.                                            |
| **03 Pit**          | 200     | 500        | **200**     | 980        | 1,690         | 980         | **Disagree.** 40% full. The slow copy is our burst setting.                                                             |
| **04 Dock primary** | 200     | 200        | **500**     | 980        | 980           | 1,690       | **Disagree.** 82% last October, and the cameras add 144 in August. 300 would allow only 240.                            |
| **05 Dock diverse** | 100     | Remove     | **300**     | 690        | 0             | 1,240       | **Disagree.** 17 February was winter lay-up, at 74. October carried 163.9. Once removed it returns only as a new build. |
| **06 Chicago**      | 500     | 1000       | **500**     | 3,100      | 4,600         | 3,100       | **Disagree.** The limit is the server setting. 300 would be too small once that is fixed.                               |
| **07 Internet**     | 1000    | 1000       | **1000**    | 3,900      | 3,900         | 3,900       | Agree. See section 5.                                                                                                   |
| **08 Headquarters** | 500     | 500        | **200**     | 1,690      | 1,690         | 980         | **Disagree.** 98 on a 500 circuit. 100 would allow only 80.                                                             |
| **09 Lab**          | 100     | 300        | **100**     | 690        | 1,240         | 690         | **Disagree.** February was the archive copy. 50 would allow only 40, and 41.7 is needed.                                |
| **10 Rail shop**    | 100     | 200        | **100**     | 690        | 980           | 690         | **Disagree.** The fault is at the hub.                                                                                  |
| **11 Tailings**     | 50      | 50         | **50**      | 480        | 480           | 480         | Agree. Smallest size sold.                                                                                              |
| **12 Core shed**    | 100     | 100        | **50**      | 690        | 690           | 480         | **Disagree.** 14 on a 100 circuit.                                                                                      |
| **13 Aurora**       | 100     | 100        | **Remove**  | 690        | 690           | 0           | **Disagree.** Closed since 29 August (your 4.4).                                                                        |
| **Monthly total**   |         |            |             | **16,270** | **18,630**    | **17,420**  | **+ \$1,150 on today, − \$1,210 on the proposal**                                                                       |

**Ask Dakota to add three lines to the form:**

- Every port’s burst allowance is set to 100 ms of its committed rate, and reset whenever the rate changes. This prevents a repeat of the pit fault.

- Increases go live within 5 business days of signature, with the date their new charge starts. The form does not say whether a new rate is billed before 1 May. My totals assume 1 May.

- The utilization column shows 95th percentile load divided by committed rate, with the plant corrected.

One choice is yours. You could hold the dock primary at 200 until 31 July and raise it then at the same price, saving \$2,130 once. I have not done so, because the cameras would then depend on someone remembering a second order.

#### 4. What gets done, by whom, in what order

Dates assume you sign on 31 March. If you sign earlier, steps 6, 7, 8 and 11 move up by the same number of business days.

|        | **What**                                                                                                                                                                                             | **Who**                                    | **When**                          | **Waits for**                                                                 |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-----------------------------------|-------------------------------------------------------------------------------|
| **1**  | Ask in writing for the pit burst change and the hub balancing change                                                                                                                                 | Susan Lynch                                | By Thu 19 March                   | Nothing. Two business days’ notice is needed                                  |
| **2**  | Move plant monitoring to the 64-bit counter, and with it the other three circuits on the old one (tailings, core shed, Aurora; too slow to be misread). Watch each hub link and its drops separately | Lars Moretti, NOC                          | By Fri 20 March                   | Nothing                                                                       |
| **3**  | Pit router: limit to 200, dispatch first. Plant router: Operations and Voice first                                                                                                                   | Susan Lynch                                | By Mon 23 March                   | Nothing. The pit limit goes in before step 4                                  |
| **4**  | Pit burst to 2,500,000 bytes. Hub balancing by IP address. Retest the pit with one copy: at least 150 Mbps                                                                                           | Lars Moretti, NOC                          | Tue 24 March, 00:00 to 04:00      | Steps 1 and 3                                                                 |
| **5**  | Confirm two free 10G ports on the hub router. Reissue the form. Sign it                                                                                                                              | Susan Lynch, Dakota Baker, Leilani Carroll | By Tue 31 March                   | Nothing. Prices lapse after 31 March                                          |
| **6**  | Raise plant to 500, dock primary to 500, dock diverse to 300, each with its 100 ms burst                                                                                                             | LFS NOC                                    | By Tue 7 April                    | Step 5. Step 4 first, or a larger plant line adds load to the overloaded link |
| **7**  | Raise the router limits to match. At the dock, put Video last on both routers                                                                                                                        | Susan Lynch, N. Hughes                     | By Fri 10 April                   | Step 6. If done before it, our ports drop the excess                          |
| **8**  | Replication: cap at 240 first, then the 4 MB server setting. Watch 14 nights                                                                                                                         | Christina Nunez                            | From Mon 13 April                 | Step 7 at the plant                                                           |
| **9**  | Lower the router limits at headquarters (200) and the core shed (50)                                                                                                                                 | Susan Lynch                                | By Wed 29 April                   | Goes in before step 10, or our ports drop the excess                          |
| **10** | Lower headquarters and core shed. Disconnect Aurora                                                                                                                                                  | LFS NOC                                    | Thu 30 April, 00:00 to 04:00      | Step 9                                                                        |
| **11** | Install and cut over the 2 x 10G hub ports                                                                                                                                                           | LFS NOC, Susan Lynch                       | Ready 3 June, cut over Thu 4 June | Step 5, then 45 business days                                                 |
| **12** | Dock cameras go live                                                                                                                                                                                 | N. Hughes, as dock contact                 | August                            | Steps 6, 7 and 11                                                             |
| **13** | Check October peaks against this report                                                                                                                                                              | Susan Lynch, Lars Moretti                  | November                          | Step 4                                                                        |

**When to close the complaints.** C-5: now. C-4: five working days with no drops on either hub link, and the rail shop stopwatch at 11:00 matching 17:30. C-2: step 4 passes its retest. C-3: 14 nights finished by 03:00. C-1: ten working days with no historian gaps after step 7.

#### 5. What this data cannot establish

| **Open question**                                                                                                                                                                                                           | **What would settle it**                                                                                                                                  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **How much Internet traffic you will use once the drops stop.** Lost packets make connections slow down, so 556 may be held back. I have kept 1000.                                                                         | Four weeks of data after 24 March, then October 2026. If October’s load passes 690, order 2000 (\$5,800). It needs a 10G port, so allow 45 business days. |
| **The plant’s exact load before 8 February.** The wrong readings cannot be undone month by month. I rebuilt it from NetFlow. Tested on the plant’s outbound traffic, the method is out by 0.8% typically and 1.7% at worst. | October 2026 on the new counter. The choice of 500 does not depend on it: the measured February load already exceeds 80% of 300.                          |
| **How evenly IP balancing will split the hub.**                                                                                                                                                                             | Our router can show the link for each pair of addresses before the change, and 24 hours of link counters after it. Neither link should pass 800.          |
| **How many historian gaps came from delay and how many from lost packets.** The probe reports hourly, not per event.                                                                                                        | Step 4 removes the loss and leaves the delay. Count the gaps between steps 4 and 7.                                                                       |
| **What your routers are set to now.** I used what you declared in February 2024.                                                                                                                                            | Susan’s current configurations for plant, pit, dock and hub.                                                                                              |
| **Whether the dock holds up on its backup line in season.**                                                                                                                                                                 | A planned switch to BNM-05 in autumn, after steps 6 and 7.                                                                                                |
| **Whether the plant survives losing its circuit.** Your microwave is the alternate and its capacity is not in this data. The other single-line sites have nothing to fail over to, so I sized them on the 80% limit only.   | The microwave’s capacity, against 153 for overnight plant systems and 349 by day in 2028.                                                                 |
| **How far the headquarters sublet cuts its load.** The register gives no estimate, so I counted none.                                                                                                                       | An October 2026 reading. The rate cannot be lowered before the term ends.                                                                                 |

One limit on the plan: the replication cap of 240 lasts until December 2028 at 18% growth a year. Review it in October 2028. Raising it then would take the plant past 80% of 500 at night, so the plant would need the next size, or the copy a longer window.

One risk your standard does not test: all 13 circuits end on a single router of ours at Lake Avenue. The 2 x 10G ports protect you against a failed link, not against a failed router.

## BNM\_renewal\_LFS-Q-26-0417\_workbook.xlsx

[Open the file](output/BNM_renewal_LFS-Q-26-0417_workbook.xlsx) · Excel workbook, 2.6 MB

**Sheet: README**

| Figures behind the renewal review, LFS-Q-26-0417 |   |
|---|---|
| How to follow a number | Start at Summary. Each cell links to Sizing or Order\_form; those link to the working sheets; those link to the In\_ sheets, which hold the exports as received. Nothing is typed over a formula. |
| Colours | Blue text = typed or copied from a source file. Black = formula. Yellow = a result used elsewhere or quoted in the report. Green = what to sign. Red = the outlier or an excluded value. |
| Units | Mbps and GB are decimal. Load = 95th percentile of 5-minute averages, 24 x 7, busier direction (STD-07 2.1). PERCENTILE is the inclusive kind. Times are CST as in the exports. |
| Summary | 13 circuits: paid for, carried, Oct 2028, what to sign |
| Order\_form | Line by line: now, Dakota, corrected, with totals |
| Sizing | The standard applied step by step. Steps A and B below the table |
| Plant\_5min | C-1. Undoes the counter wrap row by row. Also gives the load on each hub link. 8,064 rows |
| Plant\_months | C-1. Plant load for earlier months from NetFlow, with a test of the method |
| Hub\_links | C-4. Two hub links by hour, with probe loss and delay |
| Policers | C-2. Burst settings on all ports and the pit tests |
| Replication | C-3. 27 nights, the window ceiling, the cap |
| Lab\_archive | C-5. The one-time copy |
| Dock\_failover | What 17 February proves |
| Checks | Independent cross-checks |
| In\_constants | Limits, rate card, projects |
| In\_monthly\_used | Monthly p95 per circuit, busier direction |
| In\_rollup, In\_netflow, In\_probe | Exports |
| Choices I made | 1. Sizing point is October 2028. 2. February 2026 is left out for the lab (one-time copy, complete). 3. Plant history is rebuilt from NetFlow, because the portal history cannot be recovered. 4. "Under 0.1" and "under 0.2" Mbps projects are counted at those figures. 5. The HQ sublet is not counted: … |

**Sheet: Summary**

| Summary: the 13 circuits and the money |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is a link to the working sheets. |   |   |   |   |   |   |   |   |   |   |
| Circuit | Name | Pay for now Mbps | Portal % Feb 2026 | Load Mbps, busiest month | True % of what you pay for | Load Oct 2028 Mbps | Oct 2028 % of what you pay for | SIGN Mbps | Oct 2028 % of new rate | SIGN \$/month |
| BNM-01 | Hub port group | 2000 | 0.567 | 1181.1 | 0.5906 | 1636.38 | 0.8182 | 20000 | 0.0818 | 1500 |
| BNM-02 | Plant | 300 | 0.113 | 270.434 | 0.9014 | 393.203 | 1.3107 | 500 | 0.7864 | 1690 |
| BNM-03 | Pit | 200 | 0.08 | 79.9 | 0.3995 | 129.351 | 0.6468 | 200 | 0.6468 | 980 |
| BNM-04 | Dock primary | 200 | 0.061 | 163.9 | 0.8195 | 367.608 | 1.838 | 500 | 0.7352 | 1690 |
| BNM-05 | Dock diverse | 100 | 0.001 | 0.8 | 0.008 | 223.608 | 2.2361 | 300 | 0.7454 | 1240 |
| BNM-06 | Chicago DR | 500 | 0.15 | 150.6 | 0.3012 | 270.252 | 0.5405 | 500 | 0.5405 | 3100 |
| BNM-07 | Internet | 1000 | 0.556 | 556.5 | 0.5565 | 695.357 | 0.6954 | 1000 | 0.6954 | 3900 |
| BNM-08 | Headquarters | 500 | 0.095 | 98.3 | 0.1966 | 112.517 | 0.225 | 200 | 0.5626 | 980 |
| BNM-09 | Lab | 100 | 0.95 | 36 | 0.36 | 41.7225 | 0.4172 | 100 | 0.4172 | 690 |
| BNM-10 | Rail shop | 100 | 0.038 | 38 | 0.38 | 43.0328 | 0.4303 | 100 | 0.4303 | 690 |
| BNM-11 | Tailings | 50 | 0.044 | 4.5 | 0.09 | 5.4576 | 0.1092 | 50 | 0.1092 | 480 |
| BNM-12 | Core shed | 100 | 0.136 | 13.6 | 0.136 | 14.6412 | 0.1464 | 50 | 0.2928 | 480 |
| BNM-13 | Aurora | 100 | 0 | 0 | 0 | 0 | 0 | 0 | n/a | 0 |
| Total |   |   |   |   |   |   |   |   |   | 17420 |
| BNM-05 "load Oct 2028" is the dock load it must carry alone, cameras left out. Its own load today is an idle 0.8 Mbps; the dock it backs up carried 163.9 in October 2025. |   |   |   |   |   |   |   |   |   |   |
| BNM-02 and BNM-06 "load Oct 2028" is the night figure with the replication job fixed and capped at 240 Mbps. Plant daytime alone is: |   |   |   |   |   |   |   |   |   | 348.576 |
|   |   | Monthly \$ | 36 months \$ |   |   |   |   |   |   |   |
| Today |   | 16270 | 585720 |   |   |   |   |   |   |   |
| Dakota, 4 March |   | 18630 | 670680 |   |   |   |   |   |   |   |
| Corrected |   | 17420 | 627120 |   |   |   |   |   |   |   |
| Internet: October 2026 p95 above which 1000M will pass 80% by October 2028 |   |   |   |   |   |   |   |   |   | 689.662 |
| Test of the month chosen: sizing at November 2028 instead of October changes no tier (years + 1/12, all other steps the same). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Order\_form**

| Order form LFS-Q-26-0417, as it should read when signed |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prices are looked up in Schedule B (In\_constants). Tiers come from the Sizing sheet. |   |   |   |   |   |   |   |   |   |   |
| Circuit | Name | Now Mbps | Dakota Mbps | SIGN Mbps | Now \$/month | Dakota \$/month | SIGN \$/month | Change from now | Change from Dakota | Why |
| BNM-01 | Hub port group | 2000 | 2000 | 20000 | 450 | 450 | 1500 | 1050 | 1050 | One link cannot carry the load if the other fails (4.2), and fails 80% by Oct 2028. |
| BNM-02 | Plant | 300 | 300 | 500 | 1240 | 1240 | 1690 | 450 | 450 | Already at 90% of 300M in the busiest month. The portal reading was wrong. |
| BNM-03 | Pit | 200 | 500 | 200 | 980 | 1690 | 980 | 0 | -710 | At 40% of 200M. Complaint is a burst setting, not size. |
| BNM-04 | Dock primary | 200 | 200 | 500 | 980 | 980 | 1690 | 710 | 710 | Cameras add 144 Mbps in August 2026. |
| BNM-05 | Dock diverse | 100 | 0 | 300 | 690 | 0 | 1240 | 550 | 1240 | Must carry the dock alone if the primary is cut. 224 Mbps without cameras. |
| BNM-06 | Chicago DR | 500 | 1000 | 500 | 3100 | 4600 | 3100 | 0 | -1500 | Complaint is a server setting. More bandwidth changes nothing. |
| BNM-07 | Internet | 1000 | 1000 | 1000 | 3900 | 3900 | 3900 | 0 | 0 | 870 Mbps needed, 1000M tier fits. |
| BNM-08 | Headquarters | 500 | 500 | 200 | 1690 | 1690 | 980 | -710 | -710 | 98 Mbps on a 500M circuit. |
| BNM-09 | Lab | 100 | 300 | 100 | 690 | 1240 | 690 | 0 | -550 | February was a one-time copy, finished 26 Feb. |
| BNM-10 | Rail shop | 100 | 200 | 100 | 690 | 980 | 690 | 0 | -290 | At 38% of 100M. Complaint is at the hub. |
| BNM-11 | Tailings | 50 | 50 | 50 | 480 | 480 | 480 | 0 | 0 | Smallest tier sold. |
| BNM-12 | Core shed | 100 | 100 | 50 | 690 | 690 | 480 | -210 | -210 | 14 Mbps on a 100M circuit. |
| BNM-13 | Aurora | 100 | 100 | 0 | 690 | 690 | 0 | -690 | -690 | Building closed since 29 Aug 2025. |
| Monthly total |   |   |   |   | 16270 | 18630 | 17420 | 1150 | -1210 |   |
| 36-month total |   |   |   |   | 585720 | 670680 | 627120 | 41400 | -43560 |   |
| Hub: the cells hold 2000 for 2 x 1G and 20000 for 2 x 10G, and show the port sizes. |   |   |   |   |   |   |   |   |   |   |
| Dakota's four upgrades (pit, Chicago, lab, rail shop), \$ per month |   |   |   |   |   |   | 3050 |   |   |   |
| Charged for Aurora since it closed, September 2025 to April 2026, 8 months |   |   |   |   |   |   | 5520 |   |   |   |
| Increases in the corrected form |   |   |   |   |   |   | 2760 |   |   |   |
| Reductions in the corrected form |   |   |   |   |   |   | -1610 |   |   |   |
| Option: hold the dock primary at 200M until 31 July 2026 and raise it then (Schedule C.3). One-time saving |   |   |   |   |   |   | 2130 |   |   |   |

**Sheet: Sizing**

| Sizing: load today, load in October 2028, and the tier the standard asks for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left to right: busiest month in 24 (2.2) &gt; same month a year earlier (3.1) &gt; compounded to October 2028 (3.3) &gt; committed projects added (3.2) &gt; divided by the limits (4.1, 4.2) &gt; smallest rate-card tier that fits (4.3). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Three circuits need a second step, shown below the table: BNM-01 (one link must carry everything), BNM-05 (must carry the dock alone), and the two circuits that carry replication (BNM-02, BNM-06). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | Name | Committed now Mbps | Busier direction | Busiest month | LOAD Mbps (p95) | Load / committed | Portal % Feb 2026 | Same month year before | Growth per year | Years to Oct 2028 | Organic load Oct 2028 | Projects Mbps | LOAD AT SIZING POINT Mbps | / committed now | Needed for 4.1 (80%) |
| BNM-01 | Hub port group | 2000 | out | 2025-10 | 1181.1 | 0.5906 | 0.567 | 1098 | 0.0757 | 3 | 1470.08 | 166.3 | 1636.38 | 0.8182 | 2045.47 |
| BNM-02 | Plant | 300 | in | 2025-10 | 270.434 | 0.9014 | 0.113 | 248.517 | 0.0882 | 3 | 348.476 | 0.1 | 393.203 | 1.3107 | 491.504 |
| BNM-03 | Pit | 200 | in | 2026-02 | 79.9 | 0.3995 | 0.08 | 71.3 | 0.1206 | 2.6667 | 108.251 | 21.1 | 129.351 | 0.6468 | 161.689 |
| BNM-04 | Dock primary | 200 | in | 2025-10 | 163.9 | 0.8195 | 0.061 | 147.8 | 0.1089 | 3 | 223.508 | 144.1 | 367.608 | 1.838 | 459.51 |
| BNM-05 | Dock diverse | 100 | in | idle | 0.8 | 0.008 | 0.001 | n/a | n/a | n/a | 0.8 | 0 | 223.608 | 2.2361 | n/a |
| BNM-06 | Chicago DR | 500 | out | 2025-10 | 150.6 | 0.3012 | 0.15 | 149.2 | 0.0094 | 3 | see step B | 0.1 | 270.252 | 0.5405 | 337.816 |
| BNM-07 | Internet | 1000 | in | 2025-10 | 556.5 | 0.5565 | 0.556 | 516.7 | 0.077 | 3 | 695.257 | 0.1 | 695.357 | 0.6954 | 869.196 |
| BNM-08 | Headquarters | 500 | out | 2025-10 | 98.3 | 0.1966 | 0.095 | 94 | 0.0457 | 3 | 112.417 | 0.1 | 112.517 | 0.225 | 140.646 |
| BNM-09 | Lab | 100 | in | 2025-10 | 36 | 0.36 | 0.95 | 34.3 | 0.0496 | 3 | 41.6225 | 0.1 | 41.7225 | 0.4172 | 52.1531 |
| BNM-10 | Rail shop | 100 | in | 2026-02 | 38 | 0.38 | 0.038 | 36.3 | 0.0468 | 2.6667 | 42.9328 | 0.1 | 43.0328 | 0.4303 | 53.791 |
| BNM-11 | Tailings | 50 | in | 2025-10 | 4.5 | 0.09 | 0.044 | 4.3 | 0.0465 | 3 | 5.1576 | 0.3 | 5.4576 | 0.1092 | 6.822 |
| BNM-12 | Core shed | 100 | out | 2025-10 | 13.6 | 0.136 | 0.136 | 13.3 | 0.0226 | 3 | 14.5412 | 0.1 | 14.6412 | 0.1464 | 18.3015 |
| BNM-13 | Aurora | 100 | out | closed | 0 | 0 | 0 | 0 | n/a | n/a | 0 | 0 | 0 | 0 | 0 |
| Step A. Dock with the primary cut |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 223.508 | Dock load Oct 2028, organic (all Operations, Business, Voice) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 0.1 | Badges |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 223.608 | BNM-05 must carry alone, Video left out (4.2) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.639 | Dock load today in the busiest month / 100M paid for |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 367.608 | With Video it would be |   |   |   |   |   |   |   |   |   |   |   |   |
| Step B. The two circuits that carry replication |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 118.082 | Plant p95 at night without replication, Feb 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 118.815 | Scaled to the busiest month, Oct 2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 0.0882 | Plant growth per year |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 153.103 | Plant at night without replication, Oct 2028 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 232.816 | Replication rate needed in Oct 2028 (Replication sheet) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 240 | Cap chosen |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 348.576 | Plant DAYTIME load, Oct 2028 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 393.203 | Plant NIGHT load, Oct 2028: plant systems + capped copy + badges |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 26.6199 | Chicago at night without replication, Feb 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 30.1525 | Same, grown to Oct 2028 (NetFlow non-Bulk growth, Oct to Oct) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 270.252 | Chicago NIGHT load, Oct 2028: other traffic + capped copy + badges |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.0478 | Chicago non-Bulk volume, Oct 2025 / Oct 2024 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Plant\_5min**

| Plant circuit: undoing the counter wrap, and the load on each hub link |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw (blue): hub "out" and every site "in" from portal\_util\_5min. Every packet a site sends leaves through the hub, so plant = hub out minus the other sites (col Q). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The plant counter restarts at zero each 114.53 Mbps. Col R = how many restarts are missing (nearest whole number). Col S = portal reading + restarts x 114.53 = true plant load. Col T = what is left over: should be close to 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A row with any missed poll is left blank. Hub link membership is from the "test etherchannel" lines in the PE capture. Col Y = replication flow from the top-conversations export; blank where the job covers only part of the interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant true p95, 8 Feb to 7 Mar |   |   | 268.265 |   | Plant true mean |   |   |   |   | 202.885 |   | Plant at night without replication, p95 |   |   |   |
| Plant true p95, 8 to 28 Feb |   |   | 268.765 |   | Plant true maximum |   |   |   |   | 298.365 |   | Chicago at night without replication, p95 |   |   |   |
| Plant p95 as the portal shows it |   |   | 113 |   | Plant true p95 at night, all traffic |   |   |   |   | 240.565 |   | Rows where the left-over is under 5 Mbps |   |   |   |
| Hub out p95, both links together |   |   | 1135.37 |   |   |   |   |   |   |   |   | Hub link 1 offered, p95 |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | Hub link 2 offered, p95 |   |   |   |
| time CST | hour | weekday | hub OUT | plant IN (portal) | Pit IN | Dock primary IN | Dock diverse IN | Chicago DR IN | Internet IN | Headquarters IN | Lab IN | Rail shop IN | Tailings IN | Core shed IN | Aurora IN |
| 2026-02-08 | 0 | 0 | 401.7 | 8.6 | 25.4 | 38.1 | 0.58 | 8.4 | 71.5 | 2.5 | 5.1 | 8.2 | 4.27 | 0.39 | 0 |
| 2026-02-08 00:05 | 0 | 0 | 400.1 | 4.7 | 25.8 | 39.1 | 0.6 | 8.3 | 72 | 2.6 | 5.3 | 8.1 | 3.91 | 0.39 | 0 |
| 2026-02-08 00:10 | 0 | 0 | 404.3 | 7.7 | 26.9 | 38.2 | 0.57 | 8.7 | 72.3 | 2.6 | 5.6 | 8.2 | 3.82 | 0.42 | 0 |
| 2026-02-08 00:15 | 0 | 0 | 397 | 3.6 | 26.3 | 36.6 | 0.6 | 8.3 | 72.8 | 2.6 | 4.9 | 8 | 3.32 | 0.43 | 0 |
| 2026-02-08 00:20 | 0 | 0 | 395.1 | 3.4 | 26 | 35.3 | 0.77 | 8.9 | 71.8 | 2.6 | 4.8 | 8.2 | 3.51 | 0.42 | 0 |
| 2026-02-08 00:25 | 0 | 0 | 400.9 | 6.1 | 28 | 37.9 | 0.56 | 8.5 | 71.9 | 2.5 | 4.8 | 8.1 | 3 | 0.43 | 0 |
| 2026-02-08 00:30 | 0 | 0 | 404 | 4.9 | 31.1 | 37.5 | 0.61 | 8.7 | 73.4 | 2.5 | 4.4 | 8.8 | 3.28 | 0.41 | 0 |
| 2026-02-08 00:35 | 0 | 0 | 406.1 | 6.3 | 30.7 | 36.7 | 0.66 | 8.3 | 74.7 | 2.5 | 4.9 | 8.7 | 3.23 | 0.4 | 0 |
| 2026-02-08 00:40 | 0 | 0 | 407 | 6.7 | 33.3 | 37.1 | 0.65 | 8.5 | 72.8 | 2.6 | 4.6 | 8.8 | 3.11 | 0.44 | 0 |
| 2026-02-08 00:45 | 0 | 0 | 404.3 | 5.4 | 30.3 | 35.3 | 0.64 | 8.6 | 75.2 | 2.7 | 4.5 | 9.2 | 3.02 | 0.41 | 0 |
| 2026-02-08 00:50 | 0 | 0 | 402.6 | 4.6 | 31.6 | 35.7 | 0.67 | 8.7 | 73.5 | 2.7 | 4.4 | 8.4 | 2.71 | 0.43 | 0 |
| 2026-02-08 00:55 | 0 | 0 | 399.1 | 4.5 | 28.5 | 35 | 0.62 | 8.8 | 72.3 | 2.6 | 4.7 | 9.3 | 3.01 | 0.43 | 0 |
| 2026-02-08 01:00 | 1 | 0 | 403 | 6.3 | 29.1 | 35.1 | 0.66 | 8.6 | 74.3 | 2.6 | 4.8 | 9.2 | 2.88 | 0.45 | 0 |
| 2026-02-08 01:05 | 1 | 0 | 410.7 | 7.9 | 31.3 | 36.6 | 0.67 | 9.2 | 75.5 | 2.9 | 4.9 | 9.2 | 2.86 | 0.52 | 0 |
| 2026-02-08 01:10 | 1 | 0 | 407.9 | 5.5 | 32 | 36.8 | 0.59 | 9.3 | 74.1 | 2.6 | 5.2 | 8.7 | 3.11 | 0.52 | 0 |
| 2026-02-08 01:15 | 1 | 0 | 407.4 | 10 | 28.2 | 36.5 | 0.58 | 8.9 | 73.8 | 2.7 | 5.2 | 8.4 | 3.05 | 0.52 | 0 |
| 2026-02-08 01:20 | 1 | 0 | 410.2 | 8.5 | 31.1 | 37 | 0.63 | 9.4 | 75 | 2.7 | 5.6 | 8.7 | 2.88 | 0.55 | 0 |
| 2026-02-08 01:25 | 1 | 0 | 403.6 | 6.3 | 29 | 36.5 | 0.54 | 9 | 72.5 | 2.6 | 5.1 | 8.8 | 2.87 | 0.54 | 0 |
| 2026-02-08 01:30 | 1 | 0 | 407.9 | 6 | 30.8 | 40.4 | 0.59 | 8.8 | 71.9 | 2.7 | 4.9 | 8.7 | 2.88 | 0.52 | 0 |
| 2026-02-08 01:35 | 1 | 0 | 409.9 | 8.3 | 31.8 | 36.7 | 0.6 | 8.9 | 74.9 | 2.7 | 4.6 | 8.9 | 2.75 | 0.52 | 0 |
| 2026-02-08 01:40 | 1 | 0 | 402.7 | 1.1 | 34.2 | 36.3 | 0.49 | 8.7 | 73.4 | 2.6 | 5.2 | 8.3 | 2.6 | 0.52 | 0 |
| 2026-02-08 01:45 | 1 | 0 | 414.6 | 4.6 | 32.8 | 41.7 | 0.53 | 8.7 | 75.7 | 2.8 | 4.8 | 9.3 | 2.91 | 0.53 | 0 |
| 2026-02-08 01:50 | 1 | 0 | 412.6 | 4.7 | 31.2 | 40.5 | 0.47 | 8.1 | 78.8 | 2.7 | 4.9 | 8.9 | 2.79 | 0.51 | 0 |
| 2026-02-08 01:55 | 1 | 0 | 403.4 | 113.5 | 31.7 | 39 | 0.7 | 8.1 | 75.8 | 2.7 | 4.8 | 9.5 | 2.89 | 0.52 | 0 |
| 2026-02-08 02:00 | 2 | 0 | 404.6 | 113.5 | 32.5 | 39.3 | 0.59 | 7.9 | 76.5 | 2.7 | 4.5 | 9.2 | 2.82 | 0.6 | 0 |
| 2026-02-08 02:05 | 2 | 0 | 411.7 | 1.8 | 32.9 | 42.2 | 0.59 | 8.3 | 75.8 | 2.9 | 4.9 | 9.7 | 3.52 | 0.58 | 0 |
| 2026-02-08 02:10 | 2 | 0 | 407.8 | 114.1 | 32.8 | 39.7 | 0.67 | 8.3 | 76.6 | 2.7 | 5 | 9.8 | 3.27 | 0.52 | 0 |
| 2026-02-08 02:15 | 2 | 0 | 405.3 | 113.1 | 31 | 40.7 | 0.7 | 8.3 | 75.7 | 2.5 | 5 | 9.6 | 3.28 | 0.55 | 0 |
| 2026-02-08 02:20 | 2 | 0 | 404.3 | 112.1 | 32.7 | 42 | 0.61 | 8.3 | 74.2 | 2.6 | 4.6 | 9.2 | 3.55 | 0.62 | 0 |
| 2026-02-08 02:25 | 2 | 0 | 404.1 | 113.4 | 29.8 | 41.5 | 0.65 | 8.3 | 74.9 | 2.7 | 4.8 | 9.5 | 3.54 | 0.67 | 0 |
| 2026-02-08 02:30 | 2 | 0 | 406 | 0.3 | 30.6 | 41.1 | 0.74 | 8.5 | 73.9 | 2.6 | 4.9 | 9.3 | 3.76 | 0.61 | 0 |
| 2026-02-08 02:35 | 2 | 0 | 402 | 112.5 | 31.3 | 40.8 | 0.59 | 8.6 | 73.8 | 2.5 | 5 | 8.8 | 3.67 | 0.6 | 0 |
| 2026-02-08 02:40 | 2 | 0 | 407.6 | 1 | 31.9 | 41.4 | 0.76 | 8.8 | 73.7 | 2.5 | 5.2 | 9.3 | 3.33 | 0.56 | 0 |
| 2026-02-08 02:45 | 2 | 0 | 405.2 | 1.6 | 30.2 | 39.7 | 0.64 | 8.6 | 74.5 | 2.5 | 4.9 | 8.8 | 3.31 | 0.56 | 0 |
| 2026-02-08 02:50 | 2 | 0 | 403.2 | 5.2 | 29.3 | 37.3 | 0.52 | 8.6 | 73.1 | 2.5 | 5 | 8.5 | 3.3 | 0.52 | 0 |
| 2026-02-08 02:55 | 2 | 0 | 402.3 | 2.5 | 30.5 | 39.1 | 0.62 | 9 | 71.8 | 2.4 | 5.1 | 7.9 | 3.66 | 0.57 | 0 |
| 2026-02-08 03:00 | 3 | 0 | 399.1 | 4.2 | 27.6 | 39.1 | 0.62 | 8.5 | 70.1 | 2.5 | 5.4 | 9 | 3.49 | 0.51 | 0 |
| 2026-02-08 03:05 | 3 | 0 | 396.7 | 1.5 | 26 | 38 | 0.61 | 8.7 | 71.8 | 2.5 | 5.5 | 8.7 | 3.56 | 0.56 | 0 |
| 2026-02-08 03:10 | 3 | 0 | 397.3 | 0.4 | 26.1 | 40.9 | 0.72 | 8.7 | 70.3 | 2.7 | 5.4 | 9.5 | 3.49 | 0.59 | 0 |
| 2026-02-08 03:15 | 3 | 0 | 395.5 | 2.7 | 25.8 | 39.9 | 0.82 | 8.9 | 67.8 | 2.5 | 5 | 9.4 | 3.38 | 0.56 | 0 |
| 2026-02-08 03:20 | 3 | 0 | 394.4 | 112.5 | 29.9 | 37.4 | 0.68 | 8.8 | 69.3 | 2.4 | 5.2 | 9.2 | 3.64 | 0.54 | 0 |
| 2026-02-08 03:25 | 3 | 0 | 393.7 | 110.7 | 30.9 | 39.1 | 0.59 | 8.7 | 68.7 | 2.4 | 5.4 | 8.6 | 3.77 | 0.52 | 0 |
| 2026-02-08 03:30 | 3 | 0 | 395.9 | 111.2 | 28.4 | 38.9 | 0.74 | 8.4 | 72.8 | 2.5 | 5.3 | 9 | 3.98 | 0.58 | 0 |
| 2026-02-08 03:35 | 3 | 0 | 393.5 | 112 | 27.5 | 40.5 | 0.72 | 8.7 | 69 | 2.5 | 5.3 | 8.3 | 3.54 | 0.56 | 0 |
| 2026-02-08 03:40 | 3 | 0 | 391.5 | 110.3 | 27.6 | 41.2 | 0.6 | 8.4 | 70.2 | 2.4 | 5.2 | 7.8 | 3.12 | 0.53 | 0 |
| 2026-02-08 03:45 | 3 | 0 | 388.9 | 109.2 | 27 | 40.9 | 0.74 | 8.5 | 68.5 | 2.3 | 5.2 | 8.1 | 3.16 | 0.6 | 0 |
| 2026-02-08 03:50 | 3 | 0 | 393.7 | 112.3 | 27.6 | 41 | 0.71 | 8.5 | 69 | 2.4 | 5 | 7.8 | 3.03 | 0.64 | 0 |
| 2026-02-08 03:55 | 3 | 0 | 385.4 | 107.8 | 27.4 | 38.8 | 0.68 | 8.2 | 68.7 | 2.3 | 4.8 | 8.7 | 3.19 | 0.61 | 0 |
| 2026-02-08 04:00 | 4 | 0 | 394.1 | 112.8 | 29.9 | 41.2 | 0.52 | 8.5 | 68.3 | 2.4 | 4.7 | 7.8 | 3.23 | 0.58 | 0 |
| 2026-02-08 04:05 | 4 | 0 | 390 | 112.8 | 29.2 | 38.8 | 0.6 | 8.2 | 66.8 | 2.3 | 4.7 | 7.4 | 3.15 | 0.62 | 0 |

… (8,014 more rows and more columns in the original file)

**Sheet: Plant\_months**

| Plant circuit: monthly load before 8 February 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The portal kept only the wrong monthly figures. NetFlow is a separate measurement and is right. True p95 for a month = measured February p95 x (that month's mean non-Bulk rate / February's mean non-Bulk rate). |   |   |   |   |   |   |   |   |   |   |
| Bulk is left out because replication runs at night and does not set the daytime p95. |   |   |   |   |   |   |   |   |   |   |
| Test of the method (cols I to L): applied to the plant outbound direction, where the portal is right because it never passes 114.53 Mbps. Feb p95 is 8 to 28 Feb; the export starts 8 Feb. |   |   |   |   |   |   |   |   |   |   |
| month | days | non-Bulk in, GB | Bulk in, GB | non-Bulk mean Mbps | TRUE p95 Mbps | Portal p95 Mbps (wrong) | outbound mean Mbps | outbound p95 predicted | outbound p95 portal | error |
| 2024-01 | 31 | 40915.7 | 13174.7 | 122.209 | 222.446 | 107.6 | 29.6048 | 48.592 | 48.5 | 0.0019 |
| 2024-02 | 29 | 38511.4 | 12497 | 122.961 | 223.814 | 109.2 | 30.3305 | 49.783 | 50.3 | -0.0103 |
| 2024-03 | 31 | 41425.6 | 13585.2 | 123.732 | 225.218 | 110 | 30.2521 | 49.6544 | 50.1 | -0.0089 |
| 2024-04 | 30 | 41097.4 | 13421.9 | 126.844 | 230.881 | 109.9 | 30.859 | 50.6505 | 51 | -0.0069 |
| 2024-05 | 31 | 42516.2 | 13705.8 | 126.99 | 231.147 | 110.6 | 31.0093 | 50.8972 | 51.7 | -0.0155 |
| 2024-06 | 30 | 40621.8 | 13600.5 | 125.376 | 228.209 | 110.2 | 30.5352 | 50.119 | 50.4 | -0.0056 |
| 2024-07 | 31 | 41702.3 | 14098.4 | 124.559 | 226.722 | 109.6 | 30.1983 | 49.5661 | 49.2 | 0.0074 |
| 2024-08 | 31 | 42526.8 | 14734.5 | 127.022 | 231.205 | 110.6 | 30.7796 | 50.5202 | 50.4 | 0.0024 |
| 2024-09 | 30 | 42120.8 | 13871.6 | 130.002 | 236.631 | 112 | 31.4367 | 51.5988 | 52 | -0.0077 |
| 2024-10 | 31 | 45711.2 | 15166.1 | 136.533 | 248.517 | 113 | 32.7249 | 53.7131 | 53.8 | -0.0016 |
| 2024-11 | 30 | 44374 | 14293.6 | 136.957 | 249.289 | 113.2 | 33.0997 | 54.3283 | 55.1 | -0.014 |
| 2024-12 | 31 | 44133 | 15702.2 | 131.819 | 239.937 | 112.5 | 31.6371 | 51.9277 | 52.4 | -0.009 |
| 2025-01 | 31 | 44522 | 15606.7 | 132.981 | 242.052 | 112.5 | 31.8076 | 52.2076 | 52.5 | -0.0056 |
| 2025-02 | 28 | 40936.1 | 14045.3 | 135.371 | 246.402 | 112.9 | 32.499 | 53.3424 | 53.3 | 0.0008 |
| 2025-03 | 31 | 45098.1 | 15964.3 | 134.702 | 245.184 | 113.2 | 32.4191 | 53.2111 | 52.8 | 0.0078 |
| 2025-04 | 30 | 44634.1 | 15864.3 | 137.76 | 250.75 | 113.3 | 32.8985 | 53.998 | 53.9 | 0.0018 |
| 2025-05 | 31 | 45882.1 | 16744.9 | 137.043 | 249.446 | 113.3 | 32.6873 | 53.6514 | 53.9 | -0.0046 |
| 2025-06 | 30 | 44663.7 | 15981.5 | 137.851 | 250.916 | 113.3 | 32.7025 | 53.6763 | 54.1 | -0.0078 |
| 2025-07 | 31 | 45365 | 16620.1 | 135.499 | 246.635 | 112.9 | 32.2918 | 53.0023 | 53.5 | -0.0093 |
| 2025-08 | 31 | 45768 | 16876.5 | 136.702 | 248.826 | 113.2 | 32.6371 | 53.569 | 53.9 | -0.0061 |
| 2025-09 | 30 | 46418.9 | 16780.4 | 143.268 | 260.777 | 113.4 | 33.8349 | 55.535 | 56 | -0.0083 |
| 2025-10 | 31 | 49742.4 | 17398.3 | 148.573 | 270.434 | 112.8 | 35.1338 | 57.667 | 57.6 | 0.0012 |
| 2025-11 | 30 | 48054.5 | 17556.2 | 148.316 | 269.966 | 112 | 35.037 | 57.5082 | 58.1 | -0.0102 |
| 2025-12 | 31 | 48237.4 | 18106.1 | 144.078 | 262.251 | 113.2 | 33.8931 | 55.6305 | 56.6 | -0.0171 |
| 2026-01 | 31 | 48413.7 | 18474.7 | 144.605 | 263.21 | 113.3 | 33.9674 | 55.7526 | 55.9 | -0.0026 |
| 2026-02 | 28 | 44651.4 | 16544 | 147.657 | 268.765 | 113.1 | 34.7884 | 57.1 | 57.1 | 0 |
| Typical error of the method (root mean square) |   |   |   |   |   |   |   |   |   | 0.0081 |
| Largest error either way |   |   |   |   |   |   |   |   |   | 0.0171 |
| The choice of 500M does not depend on this method: the measured February p95 alone is above 80% of 300M, and 500M is enough until daytime load passes 400. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hub\_links**

| Complaint C-4: the two hub links by hour of the working day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages over weekdays, 8 Feb to 7 Mar. Load from Plant\_5min cols U and V (offered, before drops). Loss and round trip from the probe. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| hour | Link 1 offered Mbps | Link 2 offered Mbps | loss % Plant | loss % Pit | loss % Internet | loss % Rail shop | loss % HQ (link 2) | loss % Chicago (link 2) | rtt ms Plant | rtt ms Pit | rtt ms Internet | rtt ms Rail shop | Plant true Mbps | Fallback link 1 (helper) | Fallback link 2 (helper) |
| 0 | 339.389 | 110.493 | 0 | 0.022 | 0 | 0 | 0 | 0 | 4.03 | 6.18 | 1.185 | 1.355 | 233.22 | 105.1 | 297.005 |
| 1 | 340.582 | 110.224 | 0.0015 | 0.026 | 0 | 0 | 0 | 0 | 4.07 | 6.21 | 1.2 | 1.425 | 233.601 | 105.9 | 293.965 |
| 2 | 341.137 | 108.59 | 0 | 0.024 | 0 | 0 | 0 | 0 | 4.07 | 6.2 | 1.205 | 1.405 | 234.672 | 107.4 | 296.675 |
| 3 | 339.883 | 107.439 | 0 | 0.021 | 0 | 0 | 0 | 0 | 4.105 | 6.195 | 1.165 | 1.39 | 233.719 | 107.1 | 289.415 |
| 4 | 339.888 | 105.006 | 0 | 0.017 | 0.0015 | 0 | 0 | 0 | 4.16 | 6.185 | 1.18 | 1.38 | 232.985 | 106 | 288.765 |
| 5 | 333.784 | 105.701 | 0 | 0.0285 | 0 | 0.0015 | 0 | 0 | 4.05 | 6.195 | 1.205 | 1.42 | 222.695 | 108 | 292.855 |
| 6 | 351.836 | 109.691 | 0 | 0.027 | 0 | 0 | 0 | 0.0015 | 4.22 | 6.185 | 1.185 | 1.395 | 203.634 | 113.3 | 291.365 |
| 7 | 420.29 | 124.759 | 0.0005 | 0.015 | 0 | 0 | 0 | 0 | 5.465 | 6.2 | 1.195 | 1.38 | 157.847 | 114.1 | 292.055 |
| 8 | 699.239 | 160.58 | 0.0055 | 0.025 | 0.0055 | 0.007 | 0.0015 | 0 | 4.365 | 6.215 | 1.21 | 1.395 | 208.389 | 114.9 | 292.765 |
| 9 | 889.13 | 182.898 | 0.498 | 0.516 | 0.4965 | 0.4965 | 0 | 0 | 18.955 | 7.62 | 2.635 | 2.82 | 257.5 | 114.7 | 289.635 |
| 10 | 915.874 | 186.445 | 0.8175 | 0.8285 | 0.807 | 0.807 | 0 | 0 | 24.955 | 8.525 | 3.52 | 3.705 | 263.226 | 113.5 | 288.975 |
| 11 | 924.903 | 186.113 | 0.9445 | 0.9545 | 0.938 | 0.938 | 0 | 0 | 26.315 | 8.905 | 3.885 | 4.1 | 264.154 | 110.1 | 288.725 |
| 12 | 922.721 | 186.05 | 0.9345 | 0.9375 | 0.914 | 0.914 | 0.0015 | 0.0015 | 27.535 | 8.855 | 3.865 | 4.055 | 265.266 | 112.6 | 290.455 |
| 13 | 919.793 | 186.27 | 0.874 | 0.89 | 0.865 | 0.8635 | 0.0015 | 0 | 26.045 | 8.685 | 3.675 | 3.88 | 263.895 | 116 | 294.615 |
| 14 | 908.012 | 184.677 | 0.707 | 0.7335 | 0.705 | 0.705 | 0 | 0 | 19.275 | 8.25 | 3.235 | 3.43 | 257.475 | 114.8 | 292.685 |
| 15 | 799.356 | 173.974 | 0.063 | 0.0915 | 0.063 | 0.063 | 0.0015 | 0 | 4.89 | 6.415 | 1.38 | 1.57 | 216.657 | 110.4 | 296.515 |
| 16 | 521.123 | 145.569 | 0 | 0.008 | 0 | 0 | 0 | 0 | 4.015 | 6.19 | 1.205 | 1.38 | 136.485 | 114.8 | 296.325 |
| 17 | 299.166 | 120.192 | 0 | 0.0165 | 0 | 0 | 0 | 0 | 4.025 | 6.185 | 1.205 | 1.405 | 110.935 | 110.3 | 292.515 |
| 18 | 246.734 | 112.387 | 0 | 0.0095 | 0 | 0.0015 | 0 | 0 | 3.975 | 6.17 | 1.145 | 1.41 | 109.14 | 111.4 | 295.855 |
| 19 | 233.68 | 110.725 | 0.0015 | 0.0135 | 0 | 0 | 0 | 0 | 4 | 6.25 | 1.2 | 1.4 | 108.873 | 115.6 | 294.135 |
| 20 | 340.938 | 110.55 | 0 | 0.0165 | 0 | 0 | 0 | 0 | 3.985 | 6.21 | 1.215 | 1.385 | 232.58 | 115.9 | 286.575 |
| 21 | 338.991 | 110.328 | 0 | 0.0275 | 0 | 0 | 0 | 0 | 4.015 | 6.195 | 1.19 | 1.38 | 232.4 | 117.8 | 295.635 |
| 22 | 338.426 | 110.639 | 0 | 0.0165 | 0 | 0 | 0 | 0.0015 | 4.05 | 6.205 | 1.21 | 1.415 | 232.052 | 118.9 | 293.735 |
| 23 | 337.777 | 110.342 | 0 | 0.0215 | 0 | 0 | 0.0015 | 0 | 4.015 | 6.18 | 1.22 | 1.395 | 231.829 | 117 | 286.743 |
| 10-15h | 918.26 | 185.911 | 0.8555 | 0.8688 | 0.8458 | 0.8455 | 0.0006 | 0.0003 | 24.825 | 8.644 | 3.636 | 3.834 | 262.803 | 118.2 | 286.442 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 118.4 | 293.855 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 119.2 | 288.793 |
| Link | Drops since 8 Feb | Packets sent | Drop rate | Bytes sent | Mean Mbps | 5-min rate 9 Mar 11:38 |   |   |   |   |   |   |   | 116.3 | 288.663 |
| Gi0/0/1 | 318442907 | 158963838804 | 0.002 | 143862274118518 | 451.705 | 935.042 |   |   |   |   |   |   |   | 116.1 | 288.913 |
| Gi0/0/2 | 0 | 53577021832 | 0 | 39754150199615 | 124.822 | 166.527 |   |   |   |   |   |   |   | 114.2 | 290.092 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 113.8 | 291.575 |
| Why the split never evens out: the LFS router picks the link from the two MAC addresses. The hub address is fixed, so each site always lands on the same link. |   |   |   |   |   |   |   |   |   |   |   |   |   | 113.9 | 288.793 |
| Circuit | Site MAC | Last hex digit | Even or odd | Link from router |   |   |   |   |   |   |   |   |   | 114.9 | 292.615 |
| BNM-02 | 00a7.42c1.1b30 | 0 | even | Gi0/0/1 |   |   |   |   |   |   |   |   |   | 113.5 | 290.875 |
| BNM-03 | 00a7.42c1.22d6 | 6 | even | Gi0/0/1 |   |   |   |   |   |   |   |   |   | 110.9 | 292.005 |
| BNM-07 | 6c31.0e90.4e12 | 2 | even | Gi0/0/1 |   |   |   |   |   |   |   |   |   | 110.2 | 292.015 |
| BNM-10 | f4bd.9e0a.31c4 | 4 | even | Gi0/0/1 |   |   |   |   |   |   |   |   |   | 106.7 | 293.385 |
| BNM-04 | f4bd.9e07.5511 | 1 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 106.5 | 289.995 |
| BNM-05 | f4bd.9e07.5583 | 3 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 105.9 | 291.965 |
| BNM-06 | 00a7.42d8.0a47 | 7 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 103 | 292.825 |
| BNM-08 | f4bd.9e14.0c25 | 5 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 108.4 | 285.692 |
| BNM-09 | 00a7.42b6.7f09 | 9 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 108.2 | 285.712 |
| BNM-11 | 00a7.42b6.8153 | 3 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 110.2 | 286.132 |
| BNM-12 | 00a7.42b6.90e1 | 1 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 104.8 | 288.353 |
| BNM-13 | 00a7.42b6.6ac7 | 7 | odd | Gi0/0/2 |   |   |   |   |   |   |   |   |   | 105.6 | 286.283 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 103.6 | 285.132 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 104.4 | 288.113 |
| Fallback if IP hashing cannot be used: pin the plant to link 2. February p95 would be, link 1 and link 2: |   |   |   |   |   |   |   |   |   |   |   |   |   | 104.8 | 280.913 |
| Link 1 | 670.3 |   |   |   |   |   |   |   |   |   |   |   |   | 106 | 288.462 |
| Link 2 | 473.195 |   |   |   |   |   |   |   |   |   |   |   |   | 103.4 | 285.702 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 102.7 | 288.215 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 103.3 | 287.905 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 103.3 | 290.315 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 102 | 288.445 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 104.3 | 287.293 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 104.5 | 287.423 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 105.7 | 294.175 |

… (8,006 more rows in the original file)

**Sheet: Policers**

| Complaint C-2: policer burst size on every port |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From PE\_captures\_2026-03-09.txt. The burst size is how much traffic may arrive at line speed before the port drops. All ports use 100 ms except the pit. |   |   |   |   |   |   |   |   |
| Circuit | Name | CIR Mbps | Burst bc, bytes | Burst, ms at CIR | Packets offered | Packets dropped | Drop rate | bc at 100 ms |
| BNM-02 | Plant | 300 | 3750000 | 100 | 79245464248 | 45962369 | 0.0006 | 3750000 |
| BNM-03 | Pit | 200 | 62500 | 2.5 | 12017187083 | 49510810 | 0.0041 | 2500000 |
| BNM-04 | Dock primary | 200 | 2500000 | 100 | 19316282452 | 0 | 0 | 2500000 |
| BNM-05 | Dock diverse | 100 | 1250000 | 100 | 735541550 | 0 | 0 | 1250000 |
| BNM-06 | Chicago DR | 500 | 6250000 | 100 | 9342338432 | 0 | 0 | 6250000 |
| BNM-07 | Internet | 1000 | 12500000 | 100 | 60579858000 | 0 | 0 | 12500000 |
| BNM-08 | Headquarters | 500 | 6250000 | 100 | 7098828826 | 0 | 0 | 6250000 |
| BNM-09 | Lab | 100 | 1250000 | 100 | 13660461564 | 4234743 | 0.0003 | 1250000 |
| BNM-10 | Rail shop | 100 | 1250000 | 100 | 7177228710 | 28708 | 0 | 1250000 |
| BNM-11 | Tailings | 50 | 625000 | 100 | 3134739086 | 0 | 0 | 625000 |
| BNM-12 | Core shed | 100 | 1250000 | 100 | 1277956076 | 0 | 0 | 1250000 |
| BNM-13 | Aurora | 100 | 1250000 | 100 | 0 | 0 | 0 | 1250000 |
| Pit evidence |   |   |   |   |   |   |   |   |
|   |   |   |   | 10 | Burst at the old 50M rate, ms (62,500 bytes) |   |   |   |
|   |   |   |   | 1 | Burst after a move to 500M with the setting unchanged, ms |   |   |   |
|   |   |   |   | 38.3 | One copy, TCP, test C1, Mbps |   |   |   |
|   |   |   |   | 97.3 | Eight copies, test C2, Mbps |   |   |   |
|   |   |   |   | 150 | Evenly paced, UDP, test C3, Mbps (0.0012% lost) |   |   |   |
|   |   |   |   | 34.5 | 75 file copies 8 Feb to 7 Mar: mean Mbps |   |   |   |
|   |   |   |   | 32.6437 | 19 Feb ticket: 7.1 GB in 29 min, Mbps |   |   |   |
|   |   |   |   | 47.3333 | 2022, old 50M line: 7.1 GB in 20 min, Mbps |   |   |   |
|   |   |   |   | 6.3111 | 7.1 GB at 150 Mbps, minutes |   |   |   |

**Sheet: Replication**

| Complaint C-3: nightly replication, plant to Chicago |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From netflow\_top\_conversations, app\_label array-repl, 10.42.20.15 to 10.46.8.15. Single TCP connection each night. |   |   |   |   |   |   |   |
| A single connection can have only one window of data in flight per round trip, so its ceiling is window / round trip, whatever the circuit size. |   |   |   |   |   |   |   |
| Night of | Start | End | Bytes | Hours | Mbps | Past 06:00? | Volume GB |
| 2026-02-08 | 2026-02-08 20:00 | 2026-02-09 04:56 | 499569844950 | 8.9414 | 124.159 | 0 | 499.57 |
| 2026-02-09 | 2026-02-09 20:00 | 2026-02-10 06:52 | 607139131280 | 10.8658 | 124.169 | 1 | 607.139 |
| 2026-02-10 | 2026-02-10 20:00 | 2026-02-11 07:31 | 645974955817 | 11.5231 | 124.576 | 1 | 645.975 |
| 2026-02-11 | 2026-02-11 20:00 | 2026-02-12 07:32 | 645941173889 | 11.535 | 124.441 | 1 | 645.941 |
| 2026-02-12 | 2026-02-12 20:00 | 2026-02-13 05:47 | 546376016681 | 9.7836 | 124.102 | 0 | 546.376 |
| 2026-02-13 | 2026-02-13 20:00 | 2026-02-14 06:39 | 597288257388 | 10.6492 | 124.639 | 1 | 597.288 |
| 2026-02-14 | 2026-02-14 20:00 | 2026-02-15 06:10 | 567886409158 | 10.1667 | 124.128 | 1 | 567.886 |
| 2026-02-15 | 2026-02-15 20:00 | 2026-02-16 05:23 | 527380382946 | 9.3911 | 124.794 | 0 | 527.38 |
| 2026-02-16 | 2026-02-16 20:00 | 2026-02-17 08:00 | 673812699887 | 12 | 124.78 | 1 | 673.813 |
| 2026-02-17 | 2026-02-17 20:00 | 2026-02-18 07:00 | 614694796744 | 10.9994 | 124.187 | 1 | 614.695 |
| 2026-02-18 | 2026-02-18 20:00 | 2026-02-19 06:45 | 600907066491 | 10.7622 | 124.077 | 1 | 600.907 |
| 2026-02-19 | 2026-02-19 20:00 | 2026-02-20 07:06 | 619650626958 | 11.0992 | 124.064 | 1 | 619.651 |
| 2026-02-20 | 2026-02-20 20:00 | 2026-02-21 05:23 | 524649011153 | 9.3897 | 124.166 | 0 | 524.649 |
| 2026-02-21 | 2026-02-21 20:00 | 2026-02-22 03:59 | 446587201394 | 7.9881 | 124.237 | 0 | 446.587 |
| 2026-02-22 | 2026-02-22 20:00 | 2026-02-23 06:42 | 599755577328 | 10.7028 | 124.528 | 1 | 599.756 |
| 2026-02-23 | 2026-02-23 20:00 | 2026-02-24 07:15 | 630653761807 | 11.2481 | 124.595 | 1 | 630.654 |
| 2026-02-24 | 2026-02-24 20:00 | 2026-02-25 07:07 | 623543582026 | 11.1308 | 124.488 | 1 | 623.544 |
| 2026-02-25 | 2026-02-25 20:00 | 2026-02-26 07:31 | 645548760209 | 11.5175 | 124.554 | 1 | 645.549 |
| 2026-02-26 | 2026-02-26 20:00 | 2026-02-27 06:38 | 594257134323 | 10.6464 | 124.039 | 1 | 594.257 |
| 2026-02-27 | 2026-02-27 20:00 | 2026-02-28 06:54 | 608786371968 | 10.9031 | 124.081 | 1 | 608.786 |
| 2026-02-28 | 2026-02-28 20:00 | 2026-03-01 04:49 | 492626053881 | 8.8217 | 124.095 | 0 | 492.626 |
| 2026-03-01 | 2026-03-01 20:00 | 2026-03-02 06:06 | 565581615124 | 10.1 | 124.44 | 1 | 565.582 |
| 2026-03-02 | 2026-03-02 20:00 | 2026-03-03 06:55 | 610273181227 | 10.9275 | 124.106 | 1 | 610.273 |
| 2026-03-03 | 2026-03-03 20:00 | 2026-03-04 06:41 | 599183477096 | 10.6781 | 124.697 | 1 | 599.183 |
| 2026-03-04 | 2026-03-04 20:00 | 2026-03-05 07:08 | 623783564476 | 11.1417 | 124.415 | 1 | 623.784 |
| 2026-03-05 | 2026-03-05 20:00 | 2026-03-06 07:44 | 654749869507 | 11.7281 | 124.061 | 1 | 654.75 |
| 2026-03-06 | 2026-03-06 20:00 | 2026-03-07 07:31 | 643510233025 | 11.5175 | 124.161 | 1 | 643.51 |
|   |   | 27 | Nights recorded |   |   |   |   |
|   |   | 21 | Nights past 06:00 |   |   |   |   |
|   |   | 673.813 | Largest night, GB |   |   |   |   |
|   |   | 592.967 | Mean night, GB |   |   |   |   |
|   |   | 124.831 | Ceiling plant to Chicago: window / round trip, Mbps |   |   |   |   |
|   |   | 124.33 | Measured: mean rate of the job, Mbps |   |   |   |   |
|   |   | 559.486 | Most the job can move in 10 h at that rate, GB |   |   |   |   |
|   |   | 2.6667 | Years, 16 Feb 2026 to Oct 2028 |   |   |   |   |
|   |   | 1047.67 | Largest night in Oct 2028 at 18% a year, GB |   |   |   |   |
|   |   | 232.816 | Rate needed to finish in 10 h, Mbps |   |   |   |   |
|   |   | 240 | Cap chosen, Mbps (above the need, inside the plant limit) |   |   |   |   |
|   |   | 9.7006 | Finish on the largest night of Oct 2028, hours after 20:00 |   |   |   |   |
|   |   | 6.239 | Finish on the largest night today, hours after 20:00 |   |   |   |   |
|   |   | 504000 | Window needed for the cap at 16.8 ms, bytes |   |   |   |   |
|   |   | 2.8503 | Years until the largest night outgrows the cap |   |   |   |   |
|   |   | 240 | Plant night limit on 300M (6.3 and 4.1), Mbps |   |   |   |   |
|   |   | 240.565 | Plant p95 at night today, all traffic |   |   |   |   |
|   |   | 358.082 | Plant at night with the capped copy, today, Mbps |   |   |   |   |
|   |   | 400 | Plant night limit on 500M, Mbps |   |   |   |   |
|   |   | 393.203 | Plant at night, Oct 2028, Mbps |   |   |   |   |
|   |   | 403.203 | Same with a 250 cap: over the limit |   |   |   |   |
| 1 March tests (file totals) |   |   |   |   |   |   |   |
| Test | Path | Streams / window | Measured Mbps | Ceiling Mbps | What it shows |   |   |
| A1 | plant-Chicago | 1 / 256 KB | 123.7 | 124.831 | Window ceiling. Same as the nightly job |   |   |
| A2 | plant-Chicago | 4 / 256 KB | 183.1 |   | Plant circuit full: 183 + about 108 of plant traffic = 300M shaper |   |   |
| A3 | plant-Chicago | 1 / 4 MB | 182.8 |   | Larger window alone fills the plant circuit |   |   |
| B1 | hub-Chicago | 1 / 256 KB | 161.3 | 162.57 | Window ceiling, shorter round trip |   |   |
| B2 | hub-Chicago | 4 / 256 KB | 455.9 |   | Chicago circuit delivers 500M |   |   |
| B3 | hub-Chicago | 1 / 4 MB | 458.5 |   | One connection with a larger window fills 500M |   |   |

**Sheet: Lab\_archive**

| Complaint C-5: the Coleraine archive copy |   |   |   |
|---|---|---|---|
| From netflow\_top\_conversations, app\_label rsync, 10.48.6.30 to 10.41.5.72 port 873. Project P-211, complete. |   |   |   |
| Start | End | Bytes | Mbps |
| 2026-02-10 09:20 | 2026-02-10 23:59 | 483053992987 | 73.2025 |
| 2026-02-11 | 2026-02-11 23:59 | 828351398351 | 76.7072 |
| 2026-02-12 | 2026-02-12 23:59 | 834381105735 | 77.2656 |
| 2026-02-13 | 2026-02-13 23:59 | 843706447555 | 78.1291 |
| 2026-02-14 | 2026-02-14 23:59 | 945591836950 | 87.5639 |
| 2026-02-15 | 2026-02-15 23:59 | 950318037043 | 88.0016 |
| 2026-02-16 | 2026-02-16 23:59 | 840145175415 | 77.7993 |
| 2026-02-17 | 2026-02-17 23:59 | 831140582219 | 76.9655 |
| 2026-02-18 | 2026-02-18 23:59 | 847311823325 | 78.463 |
| 2026-02-19 | 2026-02-19 23:59 | 839488155733 | 77.7385 |
| 2026-02-20 | 2026-02-20 23:59 | 845088197145 | 78.2571 |
| 2026-02-21 | 2026-02-21 23:59 | 949737805263 | 87.9478 |
| 2026-02-22 | 2026-02-22 23:59 | 951756085093 | 88.1347 |
| 2026-02-23 | 2026-02-23 23:59 | 842272480039 | 77.9963 |
| 2026-02-24 | 2026-02-24 23:59 | 845566327384 | 78.3013 |
| 2026-02-25 | 2026-02-25 23:59 | 832047791080 | 77.0495 |
| 2026-02-26 | 2026-02-26 03:39 | 147147941457 | 89.2414 |
| Total, TB |   | 13.6571 |   |
| Lab p95 while the copy ran, Mbps |   | 95.4 |   |
| Lab p95 after it ended, 26 Feb to 7 Mar, Mbps |   | 37.135 |   |
| Round trip while it ran, ms |   | 40.1594 |   |
| Round trip after it ended, ms |   | 4.4894 |   |
| Lab sizing load, Oct 2028, Mbps |   | 41.7225 |   |
| 50M tier allows (80%) |   | 40 |   |
| Room for a future copy: 80 less the busiest month, Mbps |   | 44 |   |

**Sheet: Dock\_failover**

| Dock: what 17 February does and does not prove |   |   |   |
|---|---|---|---|
| The primary was cut from 06:20 to 15:45 on 17 February, in the winter lay-up. The table sets that day against the dock's own monthly load. |   |   |   |
| Diverse circuit p95 during the cut, Mbps |   |   | 71.144 |
| Diverse circuit peak during the cut, Mbps |   |   | 74.36 |
| BNM-05 has carried dock traffic twice in 24 months, not once: see the June 2024 maximum below. |   |   |   |
| month | Dock p95 Mbps | Fits 100M diverse? |   |
| 2025-03 | 72.5 | yes |   |
| 2025-04 | 117.9 | NO |   |
| 2025-05 | 127.1 | NO |   |
| 2025-06 | 135.6 | NO |   |
| 2025-07 | 139.9 | NO |   |
| 2025-08 | 145.2 | NO |   |
| 2025-09 | 148.6 | NO |   |
| 2025-10 | 163.9 | NO |   |
| 2025-11 | 151.9 | NO |   |
| 2025-12 | 151.3 | NO |   |
| 2026-01 | 114.1 | NO |   |
| 2026-02 | 60.5 | yes |   |
| Months over 100 Mbps |   | 10 |   |
| June 2024 max on BNM-05 |   | 72.2 |   |

**Sheet: Checks**

| Cross-checks |   |   |   |   |
|---|---|---|---|---|
| Each key figure tested against a source that does not share its fault. |   |   |   |   |
| Seconds from counter clear (8 Feb 00:00) to capture (9 Mar 11:45, mid-capture) | 2547900 |   |   |   |
| Check | A | B | Difference | What is compared |
| Plant mean Mbps: unwrapped portal vs router byte counter | 202.885 | 202.04 | 0.0042 | A = Plant\_5min. B = EMB-PE1 Gi0/0/4 packets input bytes |
| Plant mean Mbps, Feb: unwrapped portal vs NetFlow | 202.388 | 202.366 | 0.0001 | A = 8 to 28 Feb. B = whole month |
| Hub link 1, 9 Mar 11:38: link rate vs sum of plant, pit, Internet, rail | 935.042 | 935.04 | 0 | Router 5-minute rates. Proves which sites share link 1 and that the plant was at 261, not 11% |
| Hub link 2, 9 Mar 11:38: link rate vs sum of the other sites | 166.527 | 166.527 | 0 | Same |
| Hub link 1 mean Mbps: 5-minute data vs router byte counter | 457.437 | 451.705 | 0.0127 | A to 7 Mar, offered. B to 9 Mar, sent |
| Replication rate: nightly job vs window / round trip | 124.33 | 124.831 | -0.004 | 262,144 bytes at 16.8 ms |
| Dock peak day: BNM-05 vs roll-up max, Feb | 74.36 | 74.4 | -0.0005 |   |
| Order form total now | 16270 | 16270 | 0 | Order form Schedule A |
| Order form total, Dakota | 18630 | 18630 | 0 | Order form Schedule A |
| Plant circuit during the 1 March test A2 (06:45): the portal fell while we pushed 183 Mbps through it |   |   |   |   |
| Time | Portal | True |   |   |
| 1 March 06:35 | 103.8 | 103.8 |   |   |
| 1 March 06:40 | 16.7 | 131.232 |   |   |
| 1 March 06:45 | 27 | 141.532 |   |   |
| 1 March 06:50 | 27.9 | 142.433 |   |   |
| 1 March 06:55 | 103.8 | 103.8 |   |   |

… (5 more sheets in the original file: In\_constants, In\_monthly\_used, In\_rollup, In\_netflow, In\_probe)
