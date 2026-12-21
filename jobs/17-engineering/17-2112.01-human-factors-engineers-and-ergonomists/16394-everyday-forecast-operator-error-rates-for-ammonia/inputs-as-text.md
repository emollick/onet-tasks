# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-014\_LOPA\_human\_event\_list.xlsx

[Open the file](inputs/26-014_LOPA_human_event_list.xlsx) · Excel workbook, 8 KB

**Sheet: Scenarios**

| Echeconnee Cold Storage PHA revalidation 2026: LOPA scenarios needing human error numbers |   |   |   |   |
|---|---|---|---|---|
| Job 26-014. Prepared by Olga Day, 02/06/2026. LOPA session Thursday 02/19/2026. |   |   |   |   |
| Scenario | What happens | Human events, all must occur | What counts as one demand | How I use the number |
| S1 | Sustained liquid ammonia release at the oil pot drain. Pot is still open to the vessel when the drain is opened. | HFE-01 and HFE-02 | One completed SOP-07 oil drain, any of the three pots | Initiating event frequency, releases per year |
| S2 | Ammonia release when an evaporator line is opened. Unit not fully isolated, and nobody catches it. | HFE-03, HFE-04 and HFE-05 | One completed SOP-12 pump-out that ended with a line being opened | Initiating event frequency, releases per year |
| S3 | LTR-1 fills to the high-high cutout because the liquid feed is not stopped after the high level alarm. | HFE-06 when the engine room is staffed, HFE-07 when it is not | One real LAH-LTR1 alarm. A re-alarm within 60 minutes of the first is the same demand. Function tests do not count. | Probability of failure on demand for the operator response, all demands together, and whether the team can credit it. Also the expected failures per year. |
| Note | Use the 2025 counts as the annual demand rate. Bruce expects 2026 to run the same. |   |   |   |
| Note | The high-high level cutout is a separate protection layer. I handle it in the LOPA, so leave it out of S3. |   |   |   |
| Note | If only HFE-02 happens the pot holds a small residue. That is a different, minor scenario and the team has already closed it. |   |   |   |
| Note | I need both conditions: as the plant runs today, and with the changes Echeconnee has approved. |   |   |   |
| Note | For each event: stand-alone HEP, dependence level if any, and the HEP used in the scenario. For each scenario: probability per demand, demands per year, events per year. |   |   |   |
| Note | I carry point values. No uncertainty bounds needed. |   |   |   |

**Sheet: Human events**

| Event | Scenario | Who | SOP and step | Failure as the LOPA team defined it | Order and timing |
|---|---|---|---|---|---|
| HFE-01 | S1 | Technician | SOP-07 step 4 | Does not close the oil inlet valve on the pot being drained (left open, or the wrong valve closed) | First event in S1 |
| HFE-02 | S1 | Same technician | SOP-07 step 6 | Opens the drain without confirming the pot is pumped down | At least 30 minutes after step 4, at the same pot. Pot gauge and frost are there to be seen. |
| HFE-03 | S2 | Technician | SOP-12 steps 4 to 8 | Does not isolate the unit being worked on (wrong unit, or a valve in the group left open) | First event in S2 |
| HFE-04 | S2 | Shift lead | SOP-12 step 10 | Line opening permit check does not catch the bad isolation | 20 to 60 minutes after isolation, different person |
| HFE-05 | S2 | Technician from HFE-03 | SOP-12 step 12 | Opens the line without confirming zero pressure at the unit | Third in the sequence. At the unit in the freezer, one to two hours after isolation. Pressure gauge is a new cue. |
| HFE-06 | S3 | Technician on shift | SOP-21 LTR-1 entry | Does not work out what is needed and close the LTR-1 liquid feed (HV-118) before the level reaches the high-high cutout | Single event. 25 minutes from alarm (55%) to cutout (75%) at worst case feed. Calculation is in the PHA file. |
| HFE-07 | S3 | On-call technician | SOP-21 LTR-1 entry | Same failure, alarm received off site through the dialer | Single event. Same 25 minutes. |

## 26-014\_walkdown\_notes.docx

[Open the file](inputs/26-014_walkdown_notes.docx) · Word document, 39 KB

#### Walk-down and talk-through notes

Echeconnee Cold Storage, Byron GA. Job 26-014.  
On site Tuesday 02/03/2026 and Wednesday 02/04/2026. Notes by Jeremy Torres.  
Walked with Mark Foster (day shift lead) and technicians T1, T2, T3 and T4.

##### People and shifts

|           | **Time at plant**   | **Training**                                                          |
|-----------|---------------------|-----------------------------------------------------------------------|
| T1        | 11 years            | RETA CARO, all SOPs current                                           |
| T2        | 6 years             | All SOPs current                                                      |
| T3        | 4 years             | RETA CARO, all SOPs current                                           |
| T4        | 26 months           | All SOPs current, signed off Mar 2024 after doing each job supervised |
| M. Foster | 9 years, lead for 5 | RETA CIRO                                                             |

- All four do oil drains, pump-outs and alarm response, and all four take a turn on call. Two technicians plus the lead on day shift, two on evenings, one week in four on call.

- Nobody over 50 hours in the last two months. No complaints of fatigue. Nothing of concern.

- Binder SOPs are the same revisions as the ones Janice Rios sent us.

##### Oil drain, SOP-07 (watched OP-1 on 02/03 with T2 and T4, talked through OP-2 and OP-3)

- Job took 68 minutes. No rush. They said it is never hurried, and a drain gets skipped rather than squeezed in.

- Machine room is warm and lit, hearing protection on, normal for them.

- Both technicians had the SOP open and ticked the steps. Second person stood where he should. The work log always shows two.

- The oil inlet and the vent valve are side by side on every pot, same size, same handwheel, same paint. On OP-1 both tags are gone. On OP-2 the inlet tag is painted over. On OP-3 both are there but corroded past reading. T4 traced the pipe up to the vessel with his hand to pick the inlet.

- Finding the inlet wording in step 4 was no problem to any of them. They all described it the same way.

- Asked each one how he knows the pot is pumped down. T1: frost is gone. T2: half an hour. T3: gauge is "down near suction". T4: "when T1 says". SOP gives no pressure, no frost check and no hold after the vent is closed.

- Pot gauges are new in 2024, 4 inch dial, readable from the valve. All three read right against the test gauge.

- Once in the past year somebody found the inlet still open when the pot would not lose its frost. It is in the work log.

##### Pump-out, SOP-12 (walked EV-5 isolation in penthouse on 02/04 with T1 and T3, no line opened)

- Four valves to close in order, with an hour of fan time after the first, then a lock on each. Two levels: panel downstairs, valves in penthouse.

- Penthouse is heated, dry, enough light. No time pressure. Warehouse gives them the aisle for the day.

- T3 read "AU-3" off the SOP, went to the panel, then turned to the last page to find it is EV-5. Says he does it every time. T1 has pencilled EV numbers in his own copy. Everything they need is in the document, but they have to flip back and forth for it.

- Valve groups are in four bays, all alike. Tag survey below. Where tags are gone they trace the line to the roof penetration.

| **Bay** | **Units**         | **Groups with all four tags readable** | **Groups with tags missing or unreadable** |
|---------|-------------------|----------------------------------------|--------------------------------------------|
| A       | EV-1, 2, 5, 6     | EV-1, EV-2                             | EV-5, EV-6                                 |
| B       | EV-3, 4, 9, 10    | EV-4                                   | EV-3, EV-9, EV-10                          |
| C       | EV-7, 8, 11, 12   | EV-7, EV-12                            | EV-8, EV-11                                |
| D       | EV-15, 16, 13, 14 | EV-13, EV-16                           | EV-14, EV-15                               |
| Total   | 16                | 7                                      | 9                                          |

- Permit check by the lead. Mark was open about it. On a busy day he signs block 3 at his desk from what the technician tells him. I put the last 10 permits against the penthouse door log: on 6 of them he never went up. He signs when they radio down that they are ready to go to the unit, usually half an hour after the locks go on. When he does go up he has the same tag problem as everyone else and traces lines.

- Permit form itself is clear. It uses EV numbers and asks for each valve by name. Mark has no trouble with it, and the check is simple when he does it.

- The permit check caught two bad isolations in 2025. Both are in the work log.

- Zero pressure check at the unit (step 12). Everyone knows it, the step is plain and gives the value and the hold time. T3 showed me the gauge and the test port, both fine. One port per unit, marked. They say nobody skips the gauge and the permits I pulled all have block 4 filled in.

- Freezers run at -5 F. The check is done at the coil on a lift, freezer suit and heavy gloves, fan noise from the units next door. T3: "You want to be out of there." Cold hands were the first thing every one of them brought up.

##### LTR-1 high level alarm, SOP-21 (talk-through at the HMI, 02/04)

- Horn and strobe run until somebody acknowledges. They all know liquid can get to the compressors, and T2 said it is the one alarm that makes his stomach drop.

- Banner message is clear, LTR-1 level trend is on the same screen, and the level reading agrees with the sight column. Horn can be heard all over the engine room and shop.

- Four usual causes: sticking feed solenoid, float switch, units coming out of defrost together, transfer pump. On the trend they look the same for the first several minutes. They have to look in three places to tell which.

- SOP-21 has what they need, but HV-118 is the last thing in a long entry on an alphabetical list, after all the troubleshooting. Two of them started down the list and got to HV-118 at the end.

- Once they have decided, it is one valve. HV-118 has a good tag and a chain wheel at floor level, and nobody needed the book to close it.

- All four handled at least one real one last year.

Timed talk-through, minutes. I called the alarm and they walked it.

|         | **Alarm to decision to stop the feed** | **Decision to HV-118 closed** |
|---------|----------------------------------------|-------------------------------|
| T1      | 7                                      | 5                             |
| T2      | 9                                      | 4                             |
| T3      | 8                                      | 6                             |
| T4      | 8                                      | 5                             |
| Average | 8                                      | 5                             |

- After hours the dialer phones the on-call technician. He can see the HMI on his phone but cannot operate anything from it. HV-118 is a hand valve. Nobody else on site at night is allowed to touch the system.

- On-call technicians live 30 to 45 minutes away. The quickest arrival in the 2025 alarm log was 36 minutes after the alarm on a level call.

## Contreras\_approved\_changes\_2026-02-09.eml

[Open the file](inputs/Contreras_approved_changes_2026-02-09.eml) · email, 2 KB

```
From: Bruce Contreras <bcontreras@echeconneecold.com>
To: Wanda Mensah <wanda@falllinesafety.com>
Cc: Janice Rios <jrios@echeconneecold.com>, Olga Day <olga@falllinesafety.com>
Date: Mon, 09 Feb 2026 14:22:08 -0500
Subject: Job 26-014: what we have approved so far

Wanda,

Good having Jeremy here last week. Janice and I went through the list with our plant manager this morning. Here is where we came out.

Approved and funded:

1. New engraved stainless tags on the oil inlet, vent and drain valves at OP-1, OP-2 and OP-3, and on all 16 evaporator valve groups in the penthouse. Tags will match the SOPs and the panel. Tag shop has the order. Done by March 13.

2. SOP-07 Rev 5. Step 6 will say what pumped down means: shell free of frost, at least 30 minutes since the inlet was closed, vent closed and no more than 5 psi rise in 10 minutes. Sign-off line for it. Done by March 27.

3. SOP-12 Rev 4. EV numbers all the way through, same as the panel and tags. Attachment A goes away. Steps stay the same. Done by March 27.

4. SOP-21 Rev 3. The LTR-1 high level entry comes out of the table and gets its own page, posted at the HMI. First step is to close HV-118, then look for the cause. Done by April 10.

Not approved this round:

- Anything on how the line opening permit gets signed. Mark and I want to talk that over with the shift leads first. We will pick it up next quarter.
- A motor operator on HV-118 so on-call can close it from home. It is in the 2027 capital request.

2026 should look a lot like 2025 for us. Same units, same customers, same PM schedule.

See you all on the 19th.

Bruce Contreras
Refrigeration Manager
Echeconnee Cold Storage, Byron, GA
```

## Echeconnee\_2025\_work\_and\_alarm\_logs.xlsx

[Open the file](inputs/Echeconnee_2025_work_and_alarm_logs.xlsx) · Excel workbook, 27 KB

**Sheet: Work log 2025**

| Echeconnee Cold Storage, Byron GA: refrigeration work log, 01/01/2025 to 12/31/2025 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 02/05/2026 for PHA revalidation. T1 to T4 are technicians. Permit no. is the line opening permit. |   |   |   |   |   |   |   |   |   |   |   |   |
| WO no. | Date | Start | End | Equipment | Job | SOP | Tech 1 | Tech 2 | Line opened | Permit no. | Status | Remarks |
| 25-101 | 2025-01-02 | 07:40 | 08:24 | EC-1 | Water treatment check |   | T1 |   |   |   | Completed |   |
| 25-102 | 2025-01-07 | 08:15 | 09:23 | OP-1 | Oil drain | SOP-07 | T1 | T4 |   |   | Completed |   |
| 25-103 | 2025-01-07 | 11:45 | 12:09 | P-1B | Seal pot level |   | T2 |   |   |   | Completed |   |
| 25-104 | 2025-01-09 | 10:45 | 11:36 | OP-2 | Oil drain | SOP-07 | T4 | T1 |   |   | Completed | trace only |
| 25-105 | 2025-01-10 | 11:30 | 12:12 | HPR-1 | Visual MI inspection |   | T1 |   |   |   | Completed | No issues |
| 25-106 | 2025-01-13 | 14:50 | 16:17 | C-1 | Oil filter change | SOP-05 | T4 |   |   |   | Completed |   |
| 25-107 | 2025-01-14 | 07:20 | 10:52 | EV-7 | Pump-out | SOP-12 | T1 | T4 | N |   | Completed | Replace fan motor 2, pumped down to clear frost, no line opening |
| 25-108 | 2025-01-14 | 08:00 | 09:18 | OP-1 | Oil drain | SOP-07 | T2 | T3 |   |   | Completed | less than 1 qt |
| 25-109 | 2025-01-15 | 13:40 | 14:45 | IC-1 / OP-3 | Oil drain | SOP-07 | T3 | T2 |   |   | Completed | 1 qt |
| 25-110 | 2025-01-16 | 15:10 | 16:58 | C-3 | Oil filter change | SOP-05 | T3 |   |   |   | Completed |   |
| 25-111 | 2025-01-21 | 08:15 | 09:33 | OP-1 | Oil drain | SOP-07 | T4 | T3 |   |   | Completed | 2 qt |
| 25-112 | 2025-01-21 | 14:40 | 15:11 | EC-2 | Water treatment check |   | T2 |   |   |   | Completed |   |
| 25-113 | 2025-01-23 | 10:45 | 11:50 | OP-2 | Oil drain | SOP-07 | T2 | T3 |   |   | Completed | 1 qt |
| 25-114 | 2025-01-24 | 17:40 | 19:25 | C-3 | Oil filter change | SOP-05 | T3 |   |   |   | Completed | No issues |
| 25-115 | 2025-01-28 | 07:30 | 12:20 | EV-3 | Pump-out | SOP-12 | T1 | T2 | Y | LO-25-01 | Completed | Liquid feed strainer |
| 25-116 | 2025-01-28 | 08:00 | 09:16 | OP-1 | Oil drain | SOP-07 | T2 | T1 |   |   | Completed |   |
| 25-117 | 2025-01-28 | 14:05 | 14:31 | EC-1 | Water treatment check |   | T4 |   |   |   | Completed |   |
| 25-118 | 2025-01-31 | 17:50 | 18:46 | PG-1 | Purger service | SOP-09 | T3 |   |   |   | Completed | ok |
| 25-119 | 2025-02-04 | 07:30 | 07:56 | EC-1 | Water treatment check |   | T1 |   |   |   | Completed | Reading in binder |
| 25-120 | 2025-02-04 | 08:15 | 09:29 | OP-1 | Oil drain | SOP-07 | T4 | T2 |   |   | Completed |   |
| 25-121 | 2025-02-06 | 10:45 | 11:58 | OP-2 | Oil drain | SOP-07 | T4 | T1 |   |   | Completed | 2 qt |
| 25-122 | 2025-02-07 | 07:45 | 08:21 | EC-1 | Water treatment check |   | T3 |   |   |   | Completed |   |
| 25-123 | 2025-02-11 | 07:50 | 11:10 | EV-12 | Pump-out | SOP-12 | T3 | T1 | Y | LO-25-02 | Completed | Suction stop valve repack |
| 25-124 | 2025-02-11 | 08:15 | 09:36 | OP-1 | Oil drain | SOP-07 | T1 | T4 |   |   | Completed | 1.5 qt |
| 25-125 | 2025-02-11 | 15:45 | 16:13 | EC-1 | Water treatment check |   | T4 |   |   |   | Completed | Reading in binder |
| 25-126 | 2025-02-17 | 13:30 | 14:33 | IC-1 / OP-3 | Oil drain | SOP-07 | T3 | T2 |   |   | Completed | trace only |
| 25-127 | 2025-02-18 | 08:50 | 10:02 | OP-1 | Oil drain | SOP-07 | T1 | T3 |   |   | Completed | 1 qt |
| 25-128 | 2025-02-18 | 09:40 | 10:12 | EC-1 | Water treatment check |   | T1 |   |   |   | Completed | Reading in binder |
| 25-129 | 2025-02-20 | 10:10 | 11:02 | OP-2 | Oil drain | SOP-07 | T1 | T3 |   |   | Completed | 1 qt |
| 25-130 | 2025-02-20 | 15:10 | 16:00 | HPR-1 | Visual MI inspection |   | T3 |   |   |   | Completed | No issues |
| 25-131 | 2025-02-24 | 15:15 | 16:34 | EC-1 | Fan belt |   | T3 |   |   |   | Completed |   |
| 25-132 | 2025-02-25 | 08:00 | 09:09 | OP-1 | Oil drain | SOP-07 | T3 | T2 |   |   | Completed |   |
| 25-133 | 2025-02-26 | 06:15 | 06:51 | C-2 | Coupling grease |   | T4 |   |   |   | Completed |   |
| 25-134 | 2025-02-27 | 07:50 | 12:17 | EV-9 | Pump-out | SOP-12 | T1 | T2 | Y | LO-25-03 | Completed | Feed solenoid coil and pilot |
| 25-135 | 2025-02-28 | 11:45 | 12:16 | P-1A | Seal pot level |   | T4 |   |   |   | Completed |   |
| 25-136 | 2025-03-03 | 11:10 | 11:39 | EC-1 | Water treatment check |   | T2 |   |   |   | Completed | OK |
| 25-137 | 2025-03-04 | 08:40 | 10:02 | OP-1 | Oil drain | SOP-07 | T2 | T1 |   |   | Completed | 2 qt |
| 25-138 | 2025-03-06 | 10:15 | 11:23 | OP-2 | Oil drain | SOP-07 | T1 | T4 |   |   | Completed |   |
| 25-139 | 2025-03-06 | 14:00 | 14:21 | P-1B | Seal pot level |   | T2 |   |   |   | Completed | Reading in binder |
| 25-140 | 2025-03-11 | 08:20 |   | OP-1 | Oil drain | SOP-07 | T2 | T3 |   |   | Cancelled | Defrost fault on EV-9, crew tied up. Pick up next week. |
| 25-141 | 2025-03-11 | 11:40 | 12:32 | C-2 | Coupling grease |   | T3 |   |   |   | Completed | OK |
| 25-142 | 2025-03-13 | 07:45 | 12:37 | EV-1 | Pump-out | SOP-12 | T3 | T2 | Y | LO-25-04 | Completed | Liquid feed strainer |
| 25-143 | 2025-03-17 | 13:50 | 14:48 | IC-1 / OP-3 | Oil drain | SOP-07 | T3 | T2 |   |   | Completed | trace only |
| 25-144 | 2025-03-18 | 08:40 | 09:54 | OP-1 | Oil drain | SOP-07 | T2 | T1 |   |   | Completed | 2 qt |
| 25-145 | 2025-03-18 | 17:50 | 18:46 | E-STOP | Emergency stop test | SOP-19 | T2 |   |   |   | Completed | Reading in binder |
| 25-146 | 2025-03-20 | 07:00 |   | EV-6 | Pump-out | SOP-12 | T3 | T1 |   |   | Cancelled | Parts not in. Rescheduled. |
| 25-147 | 2025-03-20 | 07:50 | 09:34 | C-3 | Oil filter change | SOP-05 | T4 |   |   |   | Completed |   |
| 25-148 | 2025-03-20 | 10:20 | 11:34 | OP-2 | Oil drain | SOP-07 | T4 | T1 |   |   | Completed |   |
| 25-149 | 2025-03-24 | 07:30 | 07:51 | P-1A | Seal pot level |   | T4 |   |   |   | Completed | No issues |
| 25-150 | 2025-03-25 | 08:05 | 09:04 | OP-1 | Oil drain | SOP-07 | T1 | T4 |   |   | Completed |   |
| 25-151 | 2025-03-27 | 07:20 | 12:33 | EV-15 | Pump-out | SOP-12 | T3 | T2 | Y | LO-25-05 | Completed | Hot gas solenoid rebuild |
| 25-152 | 2025-03-27 | 17:20 | 18:31 | EC-1 | Fan belt |   | T1 |   |   |   | Completed |   |
| 25-153 | 2025-03-31 | 07:45 | 08:21 | C-2 | Coupling grease |   | T4 |   |   |   | Completed | ok |
| 25-154 | 2025-04-01 | 08:15 | 09:21 | OP-1 | Oil drain | SOP-07 | T1 | T3 |   |   | Completed | 2 qt |
| 25-155 | 2025-04-03 | 09:10 | 10:23 | PG-1 | Purger service | SOP-09 | T1 |   |   |   | Completed |   |
| 25-156 | 2025-04-03 | 10:10 | 11:25 | OP-2 | Oil drain | SOP-07 | T4 | T2 |   |   | Completed | 1 qt |
| 25-157 | 2025-04-07 | 11:45 | 12:32 | HPR-1 | Visual MI inspection |   | T3 |   |   |   | Completed | Reading in binder |

… (149 more rows in the original file)

**Sheet: Alarm log 2025**

| Engine room HMI alarm history, 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Engine room staffed Mon to Fri 05:00 to 21:00 and Sat 06:00 to 14:00. All other hours the dialer calls the on-call technician. |   |   |   |   |   |   |
| Alarm time | Tag | Message | Priority | Acknowledged | Ack by | Technician note |
| 2025-01-06 23:40 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-01-06 23:57 | On-call (phone) |   |
| 2025-01-17 05:17 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-01-17 05:22 | T3 | watching |
| 2025-01-18 08:51 | TAH-C3 | COMPR C-3 HIGH DISCHARGE TEMP | 2 | 2025-01-18 08:53 | T3 |   |
| 2025-01-22 10:14 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-01-22 10:16 | T3 | Feed solenoid sticking. HV-118 closed, coil replaced. |
| 2025-01-25 18:29 | COM-PLC | PLC COMM TIMEOUT | 4 | 2025-01-25 18:44 | On-call (phone) | cleared |
| 2025-01-27 01:43 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-01-27 01:48 | On-call (phone) |   |
| 2025-01-30 19:29 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-01-30 19:33 | T3 | watching |
| 2025-02-02 02:01 | PAH-HPR | HP RECEIVER HIGH PRESSURE | 2 | 2025-02-02 02:08 | On-call (phone) |   |
| 2025-02-04 10:47 | LAL-LTR1 | LTR-1 LOW LEVEL | 3 | 2025-02-04 10:51 | T2 |   |
| 2025-02-07 22:52 | PDL-P1A | PUMP P-1A LOW DIFF PRESS | 3 | 2025-02-07 23:03 | On-call (phone) | cleared |
| 2025-02-09 01:26 | LAH-MTR1 | MTR-1 HIGH LEVEL | 2 | 2025-02-09 01:31 | On-call (phone) |   |
| 2025-02-10 08:01 | PDL-P1A | PUMP P-1A LOW DIFF PRESS | 3 | 2025-02-10 08:07 | T2 | watching |
| 2025-02-10 21:43 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-02-10 21:50 | On-call (phone) | cleared |
| 2025-02-12 23:47 | TAH-C1 | COMPR C-1 HIGH DISCHARGE TEMP | 2 | 2025-02-13 00:06 | On-call (phone) | cleared |
| 2025-02-13 00:23 | TAH-C3 | COMPR C-3 HIGH DISCHARGE TEMP | 2 | 2025-02-13 00:42 | On-call (phone) | reset |
| 2025-02-13 02:53 | COM-PLC | PLC COMM TIMEOUT | 4 | 2025-02-13 02:58 | On-call (phone) |   |
| 2025-02-13 10:43 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-02-13 10:45 | T1 |   |
| 2025-02-15 23:41 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-02-15 23:47 | On-call (phone) | On-call in 00:22. Compressors down on cutout. Feed solenoid. |
| 2025-02-16 00:10 | LSHH-LTR1 | LTR-1 HIGH-HIGH LEVEL CUTOUT, COMPR TRIP | 1 | 2025-02-16 00:19 | On-call |   |
| 2025-02-20 23:04 | LAH-MTR1 | MTR-1 HIGH LEVEL | 2 | 2025-02-20 23:11 | On-call (phone) | reset |
| 2025-02-21 14:46 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-02-21 14:48 | T3 | cleared |
| 2025-02-23 00:31 | LAH-MTR1 | MTR-1 HIGH LEVEL | 2 | 2025-02-23 00:49 | On-call (phone) |   |
| 2025-02-24 00:39 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-02-24 00:46 | On-call (phone) |   |
| 2025-02-24 03:26 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-02-24 03:39 | On-call (phone) | cleared |
| 2025-02-25 02:13 | LAL-LTR1 | LTR-1 LOW LEVEL | 3 | 2025-02-25 02:29 | On-call (phone) | cleared |
| 2025-02-27 02:48 | COM-PLC | PLC COMM TIMEOUT | 4 | 2025-02-27 02:58 | On-call (phone) | cleared |
| 2025-03-03 11:02 | TAH-C1 | COMPR C-1 HIGH DISCHARGE TEMP | 2 | 2025-03-03 11:06 | T2 |   |
| 2025-03-04 00:59 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-03-04 01:12 | On-call (phone) |   |
| 2025-03-09 08:34 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-03-09 08:54 | On-call (phone) |   |
| 2025-03-10 15:55 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-03-10 16:00 | T4 |   |
| 2025-03-12 20:08 | PAH-HPR | HP RECEIVER HIGH PRESSURE | 2 | 2025-03-12 20:11 | T1 |   |
| 2025-03-19 14:37 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-03-19 14:39 | T4 | Two units in defrost together. HV-118 closed until level fell. |
| 2025-03-19 15:06 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-03-19 15:07 | T2 | Re-alarm, level hunting |
| 2025-03-21 18:18 | LAL-LTR1 | LTR-1 LOW LEVEL | 3 | 2025-03-21 18:18 | T3 |   |
| 2025-03-24 18:34 | TAH-C1 | COMPR C-1 HIGH DISCHARGE TEMP | 2 | 2025-03-24 18:40 | T2 | reset |
| 2025-03-30 04:12 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-03-30 04:32 | On-call (phone) |   |
| 2025-04-02 20:47 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-04-02 20:53 | T1 |   |
| 2025-04-06 03:39 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-04-06 03:50 | On-call (phone) | reset |
| 2025-04-10 07:14 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-04-10 07:19 | T3 |   |
| 2025-04-12 23:19 | COM-PLC | PLC COMM TIMEOUT | 4 | 2025-04-12 23:32 | On-call (phone) | cleared |
| 2025-04-13 22:59 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-04-13 23:19 | On-call (phone) | cleared |
| 2025-04-16 19:36 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-04-16 19:42 | T4 | cleared |
| 2025-04-18 16:02 | DFR-EV | EVAPORATOR DEFROST OVERRUN | 4 | 2025-04-18 16:07 | T2 |   |
| 2025-04-19 07:57 | TAH-C1 | COMPR C-1 HIGH DISCHARGE TEMP | 2 | 2025-04-19 08:00 | T3 | watching |
| 2025-04-23 19:04 | TAH-C1 | COMPR C-1 HIGH DISCHARGE TEMP | 2 | 2025-04-23 19:06 | T3 | cleared |
| 2025-04-24 08:52 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-04-24 08:53 | T1 | Float switch. HV-118 closed. |
| 2025-04-24 23:45 | PDL-P1A | PUMP P-1A LOW DIFF PRESS | 3 | 2025-04-24 23:57 | On-call (phone) | reset |
| 2025-04-25 16:36 | TAH-C3 | COMPR C-3 HIGH DISCHARGE TEMP | 2 | 2025-04-25 16:41 | T4 |   |
| 2025-04-28 12:17 | LAH-MTR1 | MTR-1 HIGH LEVEL | 2 | 2025-04-28 12:19 | T3 | watching |
| 2025-05-03 21:09 | PDL-P1A | PUMP P-1A LOW DIFF PRESS | 3 | 2025-05-03 21:23 | On-call (phone) | watching |
| 2025-05-04 01:20 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-05-04 01:40 | On-call (phone) | cleared |
| 2025-05-11 14:44 | COM-PLC | PLC COMM TIMEOUT | 4 | 2025-05-11 15:03 | On-call (phone) |   |
| 2025-05-11 19:28 | VFD-EC2 | COND EC-2 FAN VFD FAULT | 3 | 2025-05-11 19:41 | On-call (phone) | reset |
| 2025-05-14 19:02 | AAH-ER | ENGINE ROOM NH3 25 PPM | 1 | 2025-05-14 19:04 | T2 |   |
| 2025-05-15 17:36 | TAH-C3 | COMPR C-3 HIGH DISCHARGE TEMP | 2 | 2025-05-15 17:37 | T2 | watching |
| 2025-05-18 04:09 | LAH-LTR1 | LTR-1 HIGH LEVEL | 2 | 2025-05-18 04:15 | On-call (phone) | On-call in 04:52. Tripped before arrival. |
| 2025-05-18 04:41 | LSHH-LTR1 | LTR-1 HIGH-HIGH LEVEL CUTOUT, COMPR TRIP | 1 | 2025-05-18 04:55 | On-call |   |

… (94 more rows in the original file)

## Echeconnee\_SOP-07\_SOP-12\_SOP-21.pdf

[Open the file](inputs/Echeconnee_SOP-07_SOP-12_SOP-21.pdf) · PDF, 41 KB

```
--- page 1 of 4 ---
ECHECONNEE COLD STORAGE, BYRON GA   Ammonia refrigeration operating procedures
Controlled copy in the engine room binder. Printed 02/03/2026.
Page 1
SOP-07
Draining oil from oil pots OP-1, OP-2, OP-3
Rev 4
Effective 06/14/2021
Approved: J. Rios
Purpose
Remove oil from the pots under the low temperature recirculator (LTR-1), medium temperature recirculator (MTR-1)
and intercooler (IC-1). OP-1 weekly, OP-2 every two weeks, OP-3 monthly, or when a compressor is carrying oil.
Safety
Two trained people. Second person stays upwind at the machine room door with the emergency stop in reach. Face
shield, ammonia gloves and apron. Full face respirator on before step 7. Detector and exhaust fan running.
Eyewash checked.
Oil pot layout, all three pots the same
Steps
1.
Tell the shift lead. Sign the work log.
2.
Check exhaust fan and detector. Put on PPE. Set the bucket under the drain line.
3.
Look at the pot gauge and write down the pressure.
4.
Close the oil inlet valve, the one between the vessel and the pot. Turn the handwheel clockwise until it seats.
5.
Leave the vent valve open to suction so the liquid in the pot boils off. This normally takes 30 minutes or more.
6.
Allow the pot to pump down. When it is pumped down, close the vent valve.
7.
Remove the drain plug. Hold the spring closing valve open and crack the drain valve. Stay at the valve.
8.
Drain until the oil foams or the stream thins. Let go of the spring closing valve and close the drain valve.
9.
Replace the plug.
10. Open the vent valve, then slowly open the oil inlet valve.
11. Weigh or measure the oil. Write it in the work log.
Revision record
Rev
Date
Change
2
03/2014
Spring closing valves added
3
05/2018
PPE section updated
4
06/2021
Second person added after PHA

--- page 2 of 4 ---
ECHECONNEE COLD STORAGE, BYRON GA   Ammonia refrigeration operating procedures
Controlled copy in the engine room binder. Printed 02/03/2026.
Page 2
SOP-12
Evaporator pump-out and line opening
Rev 3
Effective 09/22/2017
Approved: J. Rios
Purpose
Take an air unit out of service, remove the ammonia and open the line for maintenance. Valve groups for every unit
are in the roof penthouse.
Safety
Two technicians, and the shift lead for the permit. Lockout per LOTO-02. Respirators at hand for step 12 and worn
for step 13. Units are numbered AU-1 to AU-16 in this procedure. See Attachment A for the numbers used on the
panel and the valve tags.
Steps
1.
Open a line opening permit. Write the air unit number, the line to be opened and the reason.
2.
Tell the warehouse supervisor which aisle will be closed.
3.
At the defrost panel put the air unit in OFF and lock it. It must not start a defrost during the job.
4.
In the penthouse find the valve group for the air unit. Close the liquid feed hand valve. Leave fans running.
5.
Run fans until the coil stops frosting, normally 60 minutes. The suction stays open for this step.
6.
Close the hot gas hand valve.
7.
Close the defrost relief outlet valve.
8.
Close the suction stop valve. Open the pump-out valve to the pump-out header.
9.
Lock and tag all four closed valves. Stop and lock the fans.
10. Shift lead checks the isolation against the permit and signs block 3. Check each valve in the group is closed,
locked and belongs to this unit.
11. Let the unit pump out. Go to the unit.
12. Fit the gauge at the unit test port. Confirm 0 psig. Close the pump-out valve and confirm the gauge stays at 0
psig for 15 minutes. If it rises, stop and go back to step 4.
13. Respirators on. Open the line at the flange away from you. Vent any residue to the water barrel.
14. Do the repair. Pressure test per MI-06.
15. Return to service in reverse order. Shift lead closes the permit.
Revision record
Rev
Date
Change
1
02/2009
First issue, AU-1 to AU-12
2
08/2013
AU-13 to AU-16 added with freezer 3
3
09/2017
Fifteen minute hold added at step 12

--- page 3 of 4 ---
ECHECONNEE COLD STORAGE, BYRON GA   Ammonia refrigeration operating procedures
Controlled copy in the engine room binder. Printed 02/03/2026.
Page 3
SOP-12 Attachment A: air unit cross reference
Panel, valve tags and work orders use EV numbers, assigned when the controls were replaced in 2016.
This SOP
Panel and tags
Room
Penthouse bay
AU-1
EV-1
Freezer 1
A1
AU-2
EV-2
Freezer 1
A2
AU-3
EV-5
Freezer 1
A3
AU-4
EV-6
Freezer 1
A4
AU-5
EV-3
Freezer 1
B1
AU-6
EV-4
Freezer 1
B2
AU-7
EV-9
Freezer 2
B3
AU-8
EV-10
Freezer 2
B4
AU-9
EV-7
Freezer 2
C1
AU-10
EV-8
Freezer 2
C2
AU-11
EV-11
Freezer 2
C3
AU-12
EV-12
Freezer 2
C4
AU-13
EV-15
Freezer 3
D1
AU-14
EV-16
Freezer 3
D2
AU-15
EV-13
Freezer 3
D3
AU-16
EV-14
Freezer 3
D4
SOP-12 Attachment B: line opening permit, blank form
1. Request
Unit no. (EV) ______ Line ______________ Reason ______________________ Date ________
2. Isolation by technician
Liquid feed tag ______ closed [ ] Hot gas tag ______ closed [ ] Defrost relief tag ______ closed [ ]
Suction tag ______ closed [ ] Initials ____ Time ____
3. Shift lead check at the
valves
Right unit [ ] Four valves closed [ ] Locks on [ ] Signature ____________ Time ____
4. Pressure at unit
0 psig [ ] Held 15 min [ ] Initials ____ Time ____
5. Closed out
Signature ____________ Time ____

--- page 4 of 4 ---
ECHECONNEE COLD STORAGE, BYRON GA   Ammonia refrigeration operating procedures
Controlled copy in the engine room binder. Printed 02/03/2026.
Page 4
SOP-21
Engine room alarm responses
Rev 2
Effective 11/05/2018
Approved: J. Rios
Purpose
What to do for each alarm at the engine room HMI. After hours the dialer calls the on-call technician, who comes to
site and follows the same entry. Alarms are listed by equipment name.
Alarm
Set point
Response
Ammonia detector, engine room
25 ppm
Leave the room. Check exhaust fan has started. Find the source with a
portable detector from the door. Above 150 ppm the emergency stop trips and
the emergency plan starts.
Compressor C-1, C-2, C-3 high
discharge temperature
205 F
Check thermosiphon supply and oil temperature. Check condenser fans and
pumps. Unload the machine. If temperature keeps climbing stop the machine
and start the standby.
Compressor low oil pressure
15 psid
Machine trips. Check filter drop and oil level. Do not restart more than once.
Condenser EC-1, EC-2 fan VFD
fault
Fault
Read the fault code at the drive. Reset once. If it returns, lock out the fan and
write a work order.
Defrost overrun
45 min
Check hot gas solenoid and termination sensor. End the defrost from the panel.
High pressure receiver HPR-1
high pressure
210 psig
Check condensers. Check for air at the purger. Cut load.
Intercooler IC-1 high level
60%
Check float switch and feed solenoid. Close HV-131 if level climbs.
Low temperature recirculator
LTR-1 high level
55%
Check level transmitter against the sight column. Check float switch. Check
feed solenoid for sticking or dirt. Check the panel for units in defrost or just out
of defrost. Check transfer pump. Write up whatever is found. Call the shift lead
if the cause is not clear. If level continues to rise close hand valve HV-118,
liquid feed to LTR-1. Compressors trip at 75%.
Low temperature recirculator
LTR-1 low level
25%
Check feed solenoid is open and strainer is clear. Watch pump differential.
Medium temperature recirculator
MTR-1 high level
60%
Check float switch and feed solenoid. Check dock units for defrost. Close
HV-124 if level climbs.
PLC communication timeout
30 s
Reset from HMI. If it returns call the controls contractor.
Pump P-1A, P-1B low differential
pressure
20 psid
Check LTR-1 level. Check for cavitation. Switch to the standby pump.
Revision record
Rev
Date
Change
1
10/2016
New controls
2
11/2018
MTR-1 and pump entries added
```

## HF-03\_SPAR-H\_method\_card.pdf

[Open the file](inputs/HF-03_SPAR-H_method_card.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Fall Line Refrigeration Safety, LLC   Macon, Georgia
Method card HF-03, rev 2, 08/2024
Page 1
SPAR-H for operator actions at ammonia plants
Source: NUREG/CR-6883, The SPAR-H Human Reliability Analysis Method (2005), at-power tables. House rules are
in section 6.
1. Nominal values
Diagnosis 1E-2. Action 1E-3. Use action alone where the person is carrying out known steps. Use diagnosis plus
action, added together, where the person first has to work out what is happening or what to do.
2. Performance shaping factors and multipliers
Factor
Level
Diagnosis
Action
Available time, diagnosis
Inadequate
HEP = 1.0
Barely adequate, about 2/3 of nominal time
10
Nominal time
1
Extra time, 1 to 2 times nominal and more than 30 min
0.1
Expansive, over 2 times nominal and more than 30 min
0.01
Available time, action
Inadequate
HEP = 1.0
Time available is about the time required
10
Nominal time
1
At least 5 times the time required
0.1
At least 50 times the time required
0.01
Stress and stressors
Extreme
5
5
High
2
2
Nominal
1
1
Complexity
Highly complex
5
5
Moderately complex
2
2
Nominal
1
1
Obvious diagnosis
0.1
Experience and training
Low
10
3
Nominal
1
1
High
0.5
0.5
Procedures
Not available
50
50
Incomplete
20
20
Available, but poor
5
5
Nominal
1
1
Diagnostic or symptom oriented
0.5
Ergonomics and HMI
Missing or misleading
50
50
Poor
10
10
Nominal
1
1
Good
0.5
0.5
Fitness for duty
Unfit
HEP = 1.0
HEP = 1.0
Degraded
5
5
Nominal
1
1
Work processes
Poor
2
5
Nominal
1
1
Good
0.8
0.5

--- page 2 of 3 ---
Fall Line Refrigeration Safety, LLC   Macon, Georgia
Method card HF-03, rev 2, 08/2024
Page 2
3. How we read the levels
Factor
Reading
Stress
High: above what the person is used to. Alarms sounding, consequences they can see coming, cold, noise or heat
that gets in the way of the work. Extreme: threat to life or sudden severe onset.
Complexity
Moderate: several variables or several valves in a set order, some ambiguity about cause. High: many variables at
once, more than one diagnosis running together.
Experience
Low: under 6 months, or not trained on this task. Nominal: over 6 months and trained. High: long and proven
practice on this particular task.
Procedures
Incomplete: information the person needs is not in the document, such as an acceptance value. Poor: the
information is in there but hard to use because of wording, order, numbering or layout. Nominal: usable as written.
Ergonomics
Missing or misleading: the instrument or label is not there at all or tells the person something false, with nothing
else to go by. Poor: labels absent or unreadable in places, look-alike controls, but the person can work it out by
tracing lines. Nominal: supports the task. Good: design actively prevents the error, such as an interlock.
Work processes
Poor: a check or control that should happen is often skipped or done on paper only. Rate it for the event it affects,
and leave the other events alone.
4. Adjustment for three or more negative factors
Where three or more factors in a diagnosis or an action have multipliers above 1, use HEP = NHEP x PSF / (NHEP x
(PSF - 1) + 1), where PSF is the product of all the multipliers. Otherwise HEP = NHEP x PSF. Count diagnosis and
action separately.
5. Dependence
Applied when an event follows another failure in the same sequence. Rate against the failure before it.
Crew
Time
Location
Cues
Dependence
Same
Close
Same
Any
Complete
Same
Close
Different
Any
High
Same
Not close
Same
None added
High
Same
Not close
Same
Additional
Moderate
Same
Not close
Different
None added
Moderate
Same
Not close
Different
Additional
Low
Different
Close
Any
Any
Moderate
Different
Not close
Any
Any
Low
Close in time means within a few minutes. If the event is the third in the sequence, dependence is at least moderate. If
it is the fourth or later, at least high.
With P the HEP without dependence: complete = 1; high = (1 + P)/2; moderate = (1 + 6P)/7; low = (1 + 19P)/20; zero =
P.
6. House rules
1.
Routine work the technician paces himself has no clock on it. Rate time nominal. The 5 times and 50 times credits
are for timed responses only.
2.
For timed responses, time available for diagnosis is the whole window less the action time. Time available for
action is the window less the nominal diagnosis time.
3.
For changes that are approved but not in place, move only the factors the change deals with directly, and never
better than nominal. We go back and re-rate after we have seen it working.
4.
If there is nothing in the evidence that moves a factor, it is nominal. Write the evidence next to every factor that is
not nominal.

--- page 3 of 3 ---
Fall Line Refrigeration Safety, LLC   Macon, Georgia
Method card HF-03, rev 2, 08/2024
Page 3
5.
No single HEP below 1E-5.
6.
LOPA credit for an operator response is 0.1 at best, and only where the probability of failure over all the demands
is 0.1 or lower.
7.
Carry full precision in the workbook. Report two significant figures.
8.
Compare the forecast with what the plant has seen. If they are far apart, say so.
```
