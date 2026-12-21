# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHANGELOG.md

[Open the file](inputs/CHANGELOG.md) · text, 1 KB

# Roost platform: release notes

## r54 - 2026-09-08 (Noah)
- Support desk screen: sort by farm, show phone list. No change to calling.
- Load test harness added under `tools/loadgen`.

## r53 - 2026-07-28 (Kavita)
- Grower portal: password reset, house nicknames.
- OS patches on roost-app-1.

## r52 - 2026-06-09 (Noah)
- New voice message `alarm_v4.wav`, 26 s. Replaces `alarm_v3.wav`, 38 s. Live from 08:00.
- Message still plays twice.

## r51 - 2026-05-12 (Kavita)
- Gateway certificate renewal.
- Portal: export to CSV for growers.

## r49 - 2026-04-14 (Noah)
- WATER alarms now use the same call list as the other kinds.

## r47 - 2026-03-24 (Noah)
- Voice moved off the old PRI to the SIP trunk (group WIREGRASS-RAL-01). Cut over at 06:00.
- `max_calls` 24 -> 48.
- Desk phones use the same trunk group for outbound.

## r44 - 2026-01-13 (Kavita)
- Gateway: controllers get a faster reply, fewer resends.

## r41 - 2025-11-18 (Noah)
- `max_calls` 16 -> 24. Live from 09:00.

## r39 - 2025-09-30 (Noah)
- Purge job writes a row count to the log. Retention unchanged.

## README\_exports.txt

[Open the file](inputs/README_exports.txt) · text, 3 KB

```
Exports for the Schedule B answer
Pulled Monday 2026-10-12, 06:00 ET.  Noah Yoshida

alarm_log.csv      Whole table. One row per message taken in by the gateway.
  received_at      gateway time, UTC
  boot, seq        boot = the controller's cold-start count. seq = message count since that cold
                   start, begins at 1. ALARM and CLEAR both use it. Nothing else does.
  msg              ALARM or CLEAR
  raised_at        controller time, UTC. ALARM: when the controller raised the alarm, which is
                   after its input delay ran out. CLEAR: when the condition ended.
                   Controllers set their clock from the gateway. After a cold start with a dead
                   clock battery they read 2000-01-01 until the next check-in.
  incident_id      set by the gateway. Blank if the message matched no open incident.
  Controllers resend a message until the gateway answers, so the same message can be in here more
  than once.

dial_attempts.csv  Whole table. One row per call the dispatcher started. Server local time (Eastern).
  contact_no       1, 2 or 3 on the farm's list
  pass_no          1 = first time through the list, 2 = second
  queued_at        when the call became due
  started_at       when the dispatcher took it off the queue
  outcome          ACK         answered, 1 pressed
                   NO_ACK      answered, nothing pressed (voicemail lands here)
                   NO_ANSWER   rang out
                   BUSY        busy signal
                   FAILED      call did not set up
  ack_at           time of the keypress

trunk_cdr.csv      From the carrier portal. Every call sent to trunk group WIREGRASS-RAL-01, alarm
                   calls and desk calls, from the cutover on 2026-03-24. UTC.
  client_ref       our call_ref. Blank on desk calls.
  invite_utc       call reached the carrier
  ring_utc         far end started ringing. Blank if it never rang.
  end_utc          line released
  sip_code         final code
  There are no call records from the old PRI. That carrier closed the account.

farms.csv          Current table, active and cancelled. premises_id is the state premises number.
houses.csv         One row per controller. Delays are the settings in the controller.
                   heartbeat_min = check-in interval.

dispatcher.yaml    Production settings, copied the same morning.
CHANGELOG.md       Release notes back to r39.
loadtest_*         September test. Rows and my summary.

harpers_ford_growers.xlsx and Schedule_B_Service_Requirements.pdf are as received from
Harpers Ford.
```

## Schedule\_B\_Service\_Requirements.pdf

[Open the file](inputs/Schedule_B_Service_Requirements.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harpers Ford Poultry Company   HFP-AG-2026-031   Schedule B, Rev 2, 10/06/2026
Page 1
Harpers Ford Poultry Company
Siler City, North Carolina
Schedule B: Service Requirements
Farm Alarm Service Agreement HFP-AG-2026-031    Revision 2    October 6, 2026
1. Scope
This schedule applies to alarm service at the Company’s contract grower farms (“Company farms”). The
Company’s grower list gives the farms, the houses, the controller settings and the call list for each farm. The
Provider takes the controller settings and the call lists as they are.
2. Definitions
Start of the condition. The moment the power fails at the house, or the reading leaves its set range. Any
delay set in the controller comes after the start of the condition and is part of the Provider’s time.
Farm alarm. All houses at one farm that go into alarm together count as one farm alarm. It starts with the
first house.
First ring. A phone on the farm’s call list starts to ring. A call that was placed but did not ring is not a first
ring.
Person reached. Someone on the farm’s call list has answered and pressed the key to accept the alarm.
Voicemail is not a person reached.
Alarms that count. Every farm alarm counts, whether or not a call was made. The one exception is an alarm
whose condition ended less than 3 minutes after it started. That one is left out.
Regional event. 10% or more of all farms on the Provider’s service lose power within 60 minutes. “All
farms” means Company farms and the Provider’s other customers together.
Design event. 40% of all farms on the Provider’s service lose power, spread evenly over 10 minutes, with
the same share of Company farms as of other farms. Power stays off for at least one hour.

--- page 2 of 2 ---
Harpers Ford Poultry Company   HFP-AG-2026-031   Schedule B, Rev 2, 10/06/2026
Page 2
3. Requirements
Line
Requirement
Measure
B-1
First ring within 3 minutes of the start of the condition.
At least 95% of farm alarms, each calendar
month
B-2
Person reached within 10 minutes of the start of the
condition.
At least 90% of farm alarms, each calendar
month
B-3
B-1 and B-2 also hold in a regional event, up to and
including the design event.
Each event measured by itself, not averaged
with other days
B-4
Alarm and clear messages sent by house controllers arrive
at the Provider.
No more than 1 in 1,000 lost, over 12 months.
A message that arrives late or more than once is
not lost.
B-5
If contact with a house is lost, the Provider’s system finds
it and starts the call to the farm.
Within 30 minutes of the loss of contact, every
house
B-6
Alarm and call records are kept and can be produced on
request.
24 months for every alarm and every call
B-1, B-2 and B-3 are measured on Company farms. The load in an event is the load from all farms on the
service.
4. The Provider’s answer
Before signing, the Provider states for each line whether its system meets it today and whether it will meet it
with all Company farms on the service. The answer gives the figure and says whether the figure was
measured or worked out.
For B-3 the Provider gives its figures for the design event. If the Provider cannot take all Company farms at
first, it states how many it can take while meeting every line.
5. Contacts
Service questions: Oscar Hudson, Live Production Manager. Agreement: Natalie Begay, Purchasing.
```

## alarm\_log.csv

[Open the file](inputs/alarm_log.csv) · CSV table, 931 KB

| log\_id | received\_at | controller\_id | boot | seq | msg | kind | raised\_at | incident\_id |
|---|---|---|---|---|---|---|---|---|
| 2210458 | 2025-09-07T15:06:27Z | C70157 | 3 | 1 | ALARM | POWER | 2025-09-07T15:06:25Z | 48212 |
| 2210459 | 2025-09-07T16:09:07Z | C70157 | 3 | 2 | CLEAR | POWER | 2025-09-07T16:09:04Z | 48212 |
| 2210460 | 2025-09-07T16:38:29Z | C72853 | 5 | 152 | ALARM | HITEMP | 2025-09-07T16:38:28Z | 48213 |
| 2210461 | 2025-09-07T17:03:11Z | C72853 | 5 | 153 | CLEAR | HITEMP | 2025-09-07T17:03:08Z | 48213 |
| 2210462 | 2025-09-07T23:58:08Z | C70817 | 4 | 1 | ALARM | POWER | 2025-09-07T23:58:06Z | 48214 |
| 2210463 | 2025-09-07T23:58:36Z | C70817 | 4 | 2 | CLEAR | POWER | 2025-09-07T23:58:35Z | 48214 |
| 2210464 | 2025-09-08T01:38:23Z | C70424 | 7 | 23 | ALARM | VENT | 2025-09-08T01:38:20Z | 48215 |
| 2210465 | 2025-09-08T01:58:05Z | C70424 | 7 | 24 | CLEAR | VENT | 2025-09-08T01:58:03Z | 48215 |
| 2210466 | 2025-09-08T07:33:50Z | C72813 | 7 | 13 | ALARM | VENT | 2025-09-08T07:33:41Z | 48216 |
| 2210467 | 2025-09-08T07:37:55Z | C72813 | 7 | 14 | CLEAR | VENT | 2025-09-08T07:37:45Z | 48216 |
| 2210468 | 2025-09-08T07:55:13Z | C71920 | 8 | 1 | ALARM | POWER | 2025-09-08T07:55:11Z | 48217 |
| 2210469 | 2025-09-08T08:32:43Z | C71920 | 8 | 2 | CLEAR | POWER | 2025-09-08T08:32:42Z | 48217 |
| 2210470 | 2025-09-08T10:11:01Z | C73192 | 9 | 18 | ALARM | HITEMP | 2025-09-08T10:10:50Z | 48218 |
| 2210471 | 2025-09-08T10:17:31Z | C73192 | 9 | 19 | CLEAR | HITEMP | 2025-09-08T10:17:23Z | 48218 |
| 2210472 | 2025-09-08T12:40:07Z | C70567 | 9 | 5 | ALARM | WATER | 2025-09-08T12:40:06Z | 48219 |
| 2210473 | 2025-09-08T13:05:56Z | C70567 | 9 | 6 | CLEAR | WATER | 2025-09-08T13:05:54Z | 48219 |
| 2210474 | 2025-09-09T01:23:58Z | C71344 | 4 | 145 | ALARM | POWER | 2025-09-09T01:23:57Z | 48220 |
| 2210475 | 2025-09-09T01:24:00Z | C71347 | 8 | 30 | ALARM | POWER | 2025-09-09T01:23:58Z | 48220 |
| 2210476 | 2025-09-09T01:51:46Z | C71344 | 4 | 146 | CLEAR | POWER | 2025-09-09T01:51:45Z | 48220 |
| 2210477 | 2025-09-09T01:52:51Z | C71347 | 8 | 31 | CLEAR | POWER | 2025-09-09T01:52:48Z | 48220 |
| 2210478 | 2025-09-09T13:12:04Z | C70259 | 3 | 57 | ALARM | POWER | 2025-09-09T13:12:01Z | 48221 |
| 2210479 | 2025-09-09T13:44:50Z | C72083 | 7 | 74 | ALARM | WATER | 2025-09-09T13:44:47Z | 48222 |
| 2210480 | 2025-09-09T13:52:45Z | C72083 | 7 | 75 | CLEAR | WATER | 2025-09-09T13:52:42Z | 48222 |
| 2210481 | 2025-09-09T14:04:25Z | C70128 | 7 | 68 | ALARM | POWER | 2025-09-09T14:04:22Z | 48223 |
| 2210482 | 2025-09-09T14:25:12Z | C70259 | 3 | 58 | CLEAR | POWER | 2025-09-09T14:25:11Z | 48221 |
| 2210483 | 2025-09-09T14:56:34Z | C70128 | 7 | 69 | CLEAR | POWER | 2025-09-09T14:56:32Z | 48223 |
| 2210484 | 2025-09-09T19:57:15Z | C71921 | 2 | 7 | ALARM | HITEMP | 2025-09-09T19:57:13Z | 48224 |
| 2210485 | 2025-09-09T21:14:39Z | C71921 | 2 | 8 | CLEAR | HITEMP | 2025-09-09T21:14:38Z | 48224 |
| 2210486 | 2025-09-10T01:29:24Z | C71525 | 1 | 83 | ALARM | POWER | 2025-09-10T01:29:23Z | 48225 |
| 2210487 | 2025-09-10T01:29:28Z | C71528 | 8 | 1 | ALARM | POWER | 2025-09-10T01:29:26Z | 48225 |
| 2210488 | 2025-09-10T01:47:38Z | C71528 | 8 | 2 | CLEAR | POWER | 2025-09-10T01:47:35Z | 48225 |
| 2210489 | 2025-09-10T01:48:38Z | C71525 | 1 | 84 | CLEAR | POWER | 2025-09-10T01:48:35Z | 48225 |
| 2210490 | 2025-09-10T05:06:36Z | C71506 | 6 | 65 | ALARM | VENT | 2025-09-10T05:06:27Z | 48226 |
| 2210491 | 2025-09-10T05:41:43Z | C71506 | 6 | 66 | CLEAR | VENT | 2025-09-10T05:41:37Z | 48226 |
| 2210492 | 2025-09-10T06:03:36Z | C71676 | 4 | 14 | ALARM | HITEMP | 2025-09-10T06:03:33Z | 48227 |
| 2210493 | 2025-09-10T07:14:38Z | C71676 | 4 | 15 | CLEAR | HITEMP | 2025-09-10T07:14:37Z | 48227 |
| 2210494 | 2025-09-10T23:12:46Z | C72952 | 6 | 100 | ALARM | LOTEMP | 2025-09-10T23:12:33Z | 48228 |
| 2210495 | 2025-09-11T00:28:48Z | C72952 | 6 | 101 | CLEAR | LOTEMP | 2025-09-11T00:28:39Z | 48228 |
| 2210496 | 2025-09-11T05:17:36Z | C71682 | 9 | 65 | ALARM | HITEMP | 2025-09-11T05:17:35Z | 48229 |
| 2210497 | 2025-09-11T06:32:57Z | C71682 | 9 | 66 | CLEAR | HITEMP | 2025-09-11T06:32:56Z | 48229 |
| 2210498 | 2025-09-11T09:21:03Z | C73464 | 10 | 1 | ALARM | POWER | 2025-09-11T09:21:02Z | 48230 |
| 2210499 | 2025-09-11T09:37:33Z | C73464 | 10 | 2 | CLEAR | POWER | 2025-09-11T09:37:32Z | 48230 |
| 2210500 | 2025-09-11T15:23:18Z | C73371 | 9 | 117 | ALARM | POWER | 2025-09-11T15:23:16Z | 48231 |
| 2210501 | 2025-09-11T15:23:21Z | C73369 | 4 | 139 | ALARM | POWER | 2025-09-11T15:23:19Z | 48231 |
| 2210502 | 2025-09-11T15:29:21Z | C73369 | 4 | 140 | CLEAR | POWER | 2025-09-11T15:29:18Z | 48231 |
| 2210503 | 2025-09-11T15:30:36Z | C73371 | 9 | 118 | CLEAR | POWER | 2025-09-11T15:30:35Z | 48231 |
| 2210504 | 2025-09-11T18:23:14Z | C71732 | 7 | 1 | ALARM | POWER | 2025-09-11T18:23:09Z | 48232 |
| 2210505 | 2025-09-11T18:23:14Z | C71740 | 9 | 105 | ALARM | POWER | 2025-09-11T18:23:05Z | 48232 |
| 2210506 | 2025-09-11T18:23:15Z | C71736 | 9 | 22 | ALARM | POWER | 2025-09-11T18:23:07Z | 48232 |
| 2210507 | 2025-09-11T18:53:14Z | C70778 | 5 | 38 | ALARM | LOTEMP | 2025-09-11T18:53:09Z | 48233 |
| 2210508 | 2025-09-11T18:59:20Z | C70778 | 5 | 39 | CLEAR | LOTEMP | 2025-09-11T18:59:10Z | 48233 |
| 2210509 | 2025-09-11T19:04:43Z | C71740 | 9 | 106 | CLEAR | POWER | 2025-09-11T19:04:39Z | 48232 |
| 2210510 | 2025-09-11T19:04:44Z | C71736 | 9 | 23 | CLEAR | POWER | 2025-09-11T19:04:33Z | 48232 |
| 2210511 | 2025-09-11T19:05:09Z | C71732 | 7 | 2 | CLEAR | POWER | 2025-09-11T19:05:03Z | 48232 |
| 2210512 | 2025-09-11T21:17:11Z | C73092 | 5 | 51 | ALARM | POWER | 2025-09-11T21:17:08Z | 48234 |
| 2210513 | 2025-09-11T21:23:06Z | C73092 | 5 | 52 | CLEAR | POWER | 2025-09-11T21:23:03Z | 48234 |
| 2210514 | 2025-09-12T05:43:25Z | C70824 | 1 | 30 | ALARM | POWER | 2025-09-12T05:43:21Z | 48235 |
| 2210515 | 2025-09-12T05:50:32Z | C70824 | 1 | 31 | CLEAR | POWER | 2025-09-12T05:50:23Z | 48235 |
| 2210516 | 2025-09-12T05:50:48Z | C70824 | 1 | 31 | CLEAR | POWER | 2025-09-12T05:50:23Z | 48235 |

… (11,698 more rows in the original file)

## dial\_attempts.csv

[Open the file](inputs/dial_attempts.csv) · CSV table, 639 KB

| call\_ref | incident\_id | farm\_id | contact\_no | pass\_no | phone | queued\_at | started\_at | outcome | ack\_at |
|---|---|---|---|---|---|---|---|---|---|
| W311901 | 48212 | WF1030 | 1 | 1 | 252-555-6702 | 2025-09-07 11:06:47 | 2025-09-07 11:06:50 | NO\_ANSWER |   |
| W311902 | 48212 | WF1030 | 2 | 1 | 252-555-5376 | 2025-09-07 11:07:50 | 2025-09-07 11:07:50 | NO\_ACK |   |
| W311903 | 48212 | WF1030 | 3 | 1 | 910-555-3009 | 2025-09-07 11:10:19 | 2025-09-07 11:10:20 | NO\_ACK |   |
| W311904 | 48212 | WF1030 | 1 | 2 | 252-555-6702 | 2025-09-07 11:11:20 | 2025-09-07 11:11:20 | BUSY |   |
| W311905 | 48212 | WF1030 | 2 | 2 | 252-555-5376 | 2025-09-07 11:11:55 | 2025-09-07 11:11:55 | NO\_ACK |   |
| W311906 | 48212 | WF1030 | 3 | 2 | 910-555-3009 | 2025-09-07 11:14:28 | 2025-09-07 11:14:30 | NO\_ACK |   |
| W311907 | 48213 | WF2557 | 1 | 1 | 252-555-2926 | 2025-09-07 12:38:49 | 2025-09-07 12:38:50 | NO\_ANSWER |   |
| W311908 | 48213 | WF2557 | 2 | 1 | 336-555-2143 | 2025-09-07 12:39:49 | 2025-09-07 12:39:50 | ACK | 2025-09-07 12:40:40 |
| W311909 | 48214 | WF1400 | 1 | 1 | 910-555-1131 | 2025-09-07 19:58:28 | 2025-09-07 19:58:30 | NO\_ACK |   |
| W311910 | 48215 | WF1191 | 1 | 1 | 336-555-9551 | 2025-09-07 21:38:43 | 2025-09-07 21:38:45 | NO\_ACK |   |
| W311911 | 48215 | WF1191 | 2 | 1 | 919-555-9168 | 2025-09-07 21:41:18 | 2025-09-07 21:41:20 | NO\_ACK |   |
| W311912 | 48215 | WF1191 | 1 | 2 | 336-555-9551 | 2025-09-07 21:43:51 | 2025-09-07 21:43:55 | NO\_ANSWER |   |
| W311913 | 48215 | WF1191 | 2 | 2 | 919-555-9168 | 2025-09-07 21:44:52 | 2025-09-07 21:44:55 | ACK | 2025-09-07 21:45:56 |
| W311914 | 48216 | WF2540 | 1 | 1 | 910-555-4704 | 2025-09-08 03:34:10 | 2025-09-08 03:34:10 | ACK | 2025-09-08 03:35:12 |
| W311915 | 48217 | WF2032 | 1 | 1 | 336-555-8346 | 2025-09-08 03:55:33 | 2025-09-08 03:55:35 | NO\_ACK |   |
| W311916 | 48217 | WF2032 | 2 | 1 | 252-555-1263 | 2025-09-08 03:58:07 | 2025-09-08 03:58:10 | NO\_ACK |   |
| W311917 | 48217 | WF2032 | 1 | 2 | 336-555-8346 | 2025-09-08 03:59:07 | 2025-09-08 03:59:10 | ACK | 2025-09-08 04:00:00 |
| W311918 | 48218 | WF2758 | 1 | 1 | 910-555-7762 | 2025-09-08 06:11:21 | 2025-09-08 06:11:25 | NO\_ACK |   |
| W311919 | 48218 | WF2758 | 2 | 1 | 910-555-6086 | 2025-09-08 06:13:54 | 2025-09-08 06:13:55 | ACK | 2025-09-08 06:14:50 |
| W311920 | 48219 | WF1275 | 1 | 1 | 336-555-9487 | 2025-09-08 08:40:27 | 2025-09-08 08:40:30 | NO\_ANSWER |   |
| W311921 | 48219 | WF1275 | 2 | 1 | 336-555-7458 | 2025-09-08 08:41:29 | 2025-09-08 08:41:30 | ACK | 2025-09-08 08:41:56 |
| W311922 | 48220 | WF1687 | 1 | 1 | 919-555-7958 | 2025-09-08 21:24:18 | 2025-09-08 21:24:20 | ACK | 2025-09-08 21:25:07 |
| W311923 | 48221 | WF1093 | 1 | 1 | 252-555-9320 | 2025-09-09 09:12:24 | 2025-09-09 09:12:25 | ACK | 2025-09-09 09:13:12 |
| W311924 | 48222 | WF2127 | 1 | 1 | 336-555-3948 | 2025-09-09 09:45:10 | 2025-09-09 09:45:10 | NO\_ACK |   |
| W311925 | 48222 | WF2127 | 2 | 1 | 252-555-2166 | 2025-09-09 09:46:13 | 2025-09-09 09:46:15 | ACK | 2025-09-09 09:46:56 |
| W311926 | 48223 | WF1014 | 1 | 1 | 252-555-8717 | 2025-09-09 10:04:45 | 2025-09-09 10:04:45 | ACK | 2025-09-09 10:05:41 |
| W311927 | 48224 | WF2032 | 1 | 1 | 336-555-8346 | 2025-09-09 15:57:35 | 2025-09-09 15:57:35 | NO\_ANSWER |   |
| W311928 | 48224 | WF2032 | 2 | 1 | 252-555-1263 | 2025-09-09 15:58:35 | 2025-09-09 15:58:35 | ACK | 2025-09-09 15:59:05 |
| W311929 | 48225 | WF1816 | 1 | 1 | 336-555-4044 | 2025-09-09 21:29:44 | 2025-09-09 21:29:45 | ACK | 2025-09-09 21:30:17 |
| W311930 | 48226 | WF1801 | 1 | 1 | 336-555-3097 | 2025-09-10 01:06:56 | 2025-09-10 01:07:00 | NO\_ANSWER |   |
| W311931 | 48226 | WF1801 | 2 | 1 | 252-555-4274 | 2025-09-10 01:07:57 | 2025-09-10 01:08:00 | ACK | 2025-09-10 01:08:30 |
| W311932 | 48227 | WF1896 | 1 | 1 | 910-555-1531 | 2025-09-10 02:03:56 | 2025-09-10 02:04:00 | NO\_ACK |   |
| W311933 | 48227 | WF1896 | 2 | 1 | 910-555-1156 | 2025-09-10 02:06:33 | 2025-09-10 02:06:35 | ACK | 2025-09-10 02:07:35 |
| W311934 | 48228 | WF2631 | 1 | 1 | 252-555-9673 | 2025-09-10 19:13:06 | 2025-09-10 19:13:10 | ACK | 2025-09-10 19:14:06 |
| W311935 | 48229 | WF1898 | 1 | 1 | 252-555-4618 | 2025-09-11 01:17:56 | 2025-09-11 01:18:00 | ACK | 2025-09-11 01:18:55 |
| W311936 | 48230 | WF2882 | 1 | 1 | 910-555-1924 | 2025-09-11 05:21:23 | 2025-09-11 05:21:25 | NO\_ACK |   |
| W311937 | 48230 | WF2882 | 2 | 1 | 910-555-1081 | 2025-09-11 05:23:58 | 2025-09-11 05:24:00 | ACK | 2025-09-11 05:24:34 |
| W311938 | 48231 | WF2843 | 1 | 1 | 336-555-5493 | 2025-09-11 11:23:38 | 2025-09-11 11:23:40 | NO\_ACK |   |
| W311939 | 48231 | WF2843 | 2 | 1 | 336-555-9228 | 2025-09-11 11:26:10 | 2025-09-11 11:26:10 | ACK | 2025-09-11 11:26:45 |
| W311940 | 48232 | WF1922 | 1 | 1 | 336-555-2706 | 2025-09-11 14:23:34 | 2025-09-11 14:23:35 | ACK | 2025-09-11 14:24:18 |
| W311941 | 48233 | WF1374 | 1 | 1 | 910-555-4239 | 2025-09-11 14:53:34 | 2025-09-11 14:53:35 | NO\_ANSWER |   |
| W311942 | 48233 | WF1374 | 2 | 1 | 919-555-9226 | 2025-09-11 14:54:33 | 2025-09-11 14:54:35 | ACK | 2025-09-11 14:55:15 |
| W311943 | 48234 | WF2713 | 1 | 1 | 919-555-2495 | 2025-09-11 17:17:31 | 2025-09-11 17:17:35 | ACK | 2025-09-11 17:18:25 |
| W311944 | 48235 | WF1407 | 1 | 1 | 910-555-8430 | 2025-09-12 01:43:45 | 2025-09-12 01:43:45 | ACK | 2025-09-12 01:44:25 |
| W311945 | 48236 | WF1191 | 1 | 1 | 336-555-9551 | 2025-09-12 02:22:01 | 2025-09-12 02:22:05 | ACK | 2025-09-12 02:23:00 |
| W311946 | 48237 | WF1860 | 1 | 1 | 910-555-1469 | 2025-09-12 03:35:08 | 2025-09-12 03:35:10 | ACK | 2025-09-12 03:35:57 |
| W311947 | 48238 | WF2760 | 1 | 1 | 910-555-8045 | 2025-09-12 04:01:47 | 2025-09-12 04:01:50 | NO\_ANSWER |   |
| W311948 | 48238 | WF2760 | 2 | 1 | 910-555-1527 | 2025-09-12 04:02:48 | 2025-09-12 04:02:50 | ACK | 2025-09-12 04:03:40 |
| W311949 | 48239 | WF2880 | 1 | 1 | 252-555-1155 | 2025-09-12 07:10:38 | 2025-09-12 07:10:40 | NO\_ACK |   |
| W311950 | 48239 | WF2880 | 2 | 1 | 910-555-2982 | 2025-09-12 07:11:38 | 2025-09-12 07:11:40 | NO\_ANSWER |   |
| W311951 | 48239 | WF2880 | 1 | 2 | 252-555-1155 | 2025-09-12 07:12:38 | 2025-09-12 07:12:40 | NO\_ACK |   |
| W311952 | 48239 | WF2880 | 2 | 2 | 910-555-2982 | 2025-09-12 07:15:08 | 2025-09-12 07:15:10 | NO\_ACK |   |
| W311953 | 48240 | WF1068 | 1 | 1 | 336-555-7387 | 2025-09-12 12:33:21 | 2025-09-12 12:33:25 | ACK | 2025-09-12 12:33:58 |
| W311954 | 48241 | WF2410 | 1 | 1 | 252-555-6191 | 2025-09-12 13:44:44 | 2025-09-12 13:44:45 | ACK | 2025-09-12 13:45:18 |
| W311955 | 48242 | WF2224 | 1 | 1 | 252-555-7246 | 2025-09-12 14:21:06 | 2025-09-12 14:21:10 | ACK | 2025-09-12 14:22:14 |
| W311956 | 48243 | WF2792 | 1 | 1 | 252-555-6457 | 2025-09-12 14:39:09 | 2025-09-12 14:39:10 | ACK | 2025-09-12 14:39:58 |
| W311957 | 48244 | WF2265 | 1 | 1 | 910-555-7470 | 2025-09-12 17:06:34 | 2025-09-12 17:06:35 | NO\_ACK |   |
| W311958 | 48244 | WF2265 | 2 | 1 | 336-555-9516 | 2025-09-12 17:09:03 | 2025-09-12 17:09:05 | ACK | 2025-09-12 17:09:57 |
| W311959 | 48245 | WF1763 | 1 | 1 | 919-555-1402 | 2025-09-12 17:25:36 | 2025-09-12 17:25:40 | ACK | 2025-09-12 17:26:11 |

… (6,777 more rows in the original file)

## dispatcher.yaml

[Open the file](inputs/dispatcher.yaml) · YAML, 1 KB

```
# /etc/roost/dispatcher.yaml  (prod, roost-app-1)
# copied 2026-10-12  release r54

ingest:
  dedupe_key: [controller_id, boot, seq]
  coalesce_s: 20            # wait after a farm's first alarm arrives, then one incident per farm
                            # later houses join the open incident; it closes when every house has cleared

dispatch:
  poll_interval_s: 5        # queue is read on this tick
  queue: fifo               # ordered by queued_at; first calls and repeat calls share it
  max_calls: 48             # outbound calls in progress
  order: [contact_1, contact_2, contact_3]
  passes: 2                 # times through the list, then the incident goes to the support desk screen
  next_contact_wait_s: 30   # after a call ends with no keypress
  setup_retry_s: 20         # call did not set up (5xx): same contact again, back of the queue
  stop_on: [ack, incident_closed]

call:
  ring_timeout_s: 25
  message: alarm_v4.wav     # 26 s
  message_plays: 2
  digit_wait_s: 10          # after each play
  ack_digit: "1"

supervision:
  offline_after_missed: 3   # house is offline when now - last_seen > missed * heartbeat_min
  sweep_min: 5              # how often the offline check runs
  offline_calls: true       # opens an incident like any other alarm

retention:
  alarm_log_days: 400
  dial_attempts_days: 400
  purge_job: "15 3 * * *"
```

## farms.csv

[Open the file](inputs/farms.csv) · CSV table, 86 KB

| farm\_id | farm\_name | county | premises\_id | type | status | enrolled\_on | contact\_1 | phone\_1 | contact\_2 | phone\_2 | contact\_3 | phone\_3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF1004 | Barefoot Farms 2 | Robeson | 00EQ3DL | swine | cancelled | 2015-04-18 | Roy Barefoot | 919-555-2223 | Kelly Britt | 252-555-8167 | Thomas Lee | 910-555-6617 |
| WF1009 | Phillips Farm | Randolph | 00GF37X | swine | active | 2024-04-11 | Brenda Phillips | 252-555-1555 | Dale Best | 919-555-7641 | Jorge Honeycutt | 336-555-8657 |
| WF1011 | Kidd Farms 1 | Robeson | 00SFQWN | swine | cancelled | 2015-10-31 | Carlton Kidd | 910-555-6936 | Alton Dunn | 910-555-8832 | Roy Faircloth | 336-555-8913 |
| WF1014 | Phillips Farm 2 | Bladen | 00FBWLQ | swine | active | 2015-12-25 | Dwight Phillips | 252-555-8717 | Carla Kornegay | 910-555-3498 | Alton Tart | 336-555-1206 |
| WF1016 | Beal &amp; Sons | Duplin | 00N4M9A | swine | active | 2016-09-27 | Tri-County Swine Mgmt on-call | 910-555-1967 | Roger Maness | 919-555-9602 | Clifton Hancock | 336-555-3431 |
| WF1019 | Boone Poultry Road | Sampson | 00P56LW | turkey | active | 2014-03-11 | Wade Boone | 336-555-8522 | Bobby Moffitt | 252-555-7544 |   |   |
| WF1024 | Deaton Farm 1 | Duplin | 00Q7BH3 | swine | active | 2017-01-25 | Ricky Deaton | 336-555-4188 | Phyllis Jernigan | 919-555-1077 | Curtis Hunt | 919-555-8506 |
| WF1025 | Brewer Family Farm East | Duplin | 00AZ4BT | turkey | active | 2025-03-19 | Darlene Brewer | 336-555-1914 | Ricky Britt | 919-555-6504 | Melvin Cheek | 910-555-4879 |
| WF1030 | Ritter Family Farm | Wayne | 005PQFV | layer | active | 2014-08-18 | Joyce Ritter | 252-555-6702 | Larry Dowdy | 252-555-5376 | Tammy Warren | 910-555-3009 |
| WF1032 | Maness Hog Farm 2 | Bladen | 00STE8W | broiler | cancelled | 2017-05-08 | Bobby Maness | 336-555-9004 | Amber Vestal | 919-555-6039 | Roy Parker | 336-555-8534 |
| WF1036 | Ritter Nursery 2 | Lenoir | 0063UWK | turkey | active | 2018-01-24 | Rhonda Ritter | 919-555-8708 | Sheila Pope | 910-555-7053 | Gail Mejia | 910-555-2016 |
| WF1038 | Dowdy &amp; Sons | Sampson | 00JAT8P | turkey | active | 2021-07-26 | Kelly Dowdy | 910-555-5686 | Thomas Deaton | 336-555-9331 |   |   |
| WF1041 | Cheek &amp; Sons | Greene | 0062FCR | broiler | active | 2017-10-23 | Donnie Cheek | 919-555-4578 | Dale Ortiz | 910-555-3669 | Thomas Maness | 919-555-8203 |
| WF1044 | Locklear &amp; Sons | Lenoir | 00GDPAB | layer | active | 2015-05-08 | Maria Locklear | 252-555-9323 | Megan Brady | 919-555-2583 | Janet Comer | 919-555-6562 |
| WF1046 | Phillips Farm East | Duplin | 007SQFE | swine | active | 2019-05-20 | Sheila Phillips | 336-555-9799 | Hector Pope | 336-555-1161 |   |   |
| WF1050 | Dunn Family Farm | Duplin | 00FZGEX | layer | active | 2015-02-24 | Harold Dunn | 910-555-6997 | Larry McLamb | 910-555-6851 |   |   |
| WF1054 | Jackson Farms | Duplin | 00J6TXX | turkey | active | 2014-08-24 | Wanda Jackson | 252-555-3340 | Dale Ritter | 336-555-9924 | Dwight Hunt | 252-555-4331 |
| WF1055 | Hunt Nursery | Sampson | 00JCUST | turkey | active | 2015-09-24 | Thomas Hunt | 252-555-3216 | Marvin Carter | 252-555-6661 | Thomas Faircloth | 336-555-4437 |
| WF1058 | Hancock Hog Farm | Duplin | 008ACXY | broiler | active | 2018-11-25 | Randy Hancock | 252-555-7586 | Randy Vestal | 919-555-2314 | Harold Stout | 336-555-7954 |
| WF1063 | Parker &amp; Sons 1 | Duplin | 00AKJCJ | swine | active | 2022-06-29 | Alton Parker | 919-555-5486 | Jorge Locklear | 919-555-5863 | Dale Naylor | 336-555-5327 |
| WF1065 | Siler Poultry 2 | Lenoir | 00H8Z29 | turkey | active | 2016-04-02 | Wade Siler | 910-555-4563 | Vernon Comer | 336-555-4695 | Wanda Maness | 336-555-8195 |
| WF1068 | Dowdy Hog Farm 1 | Sampson | 00MUR4L | broiler | active | 2022-07-04 | Linwood Dowdy | 336-555-7387 | Megan Honeycutt | 919-555-1055 | Wesley Warren | 910-555-9218 |
| WF1072 | Cox Hog Farm East | Duplin | 00VTAD7 | swine | active | 2023-09-21 | Melvin Cox | 910-555-2727 | Roy Stout | 252-555-1208 | Keith Butler | 919-555-2707 |
| WF1074 | Beal Brothers Farm Road | Johnston | 00LE7KT | swine | active | 2019-08-06 | Roy Beal | 910-555-5774 | Roy Kidd | 919-555-6201 | Faye Royal | 252-555-1391 |
| WF1076 | Comer &amp; Sons 1 | Duplin | 00RN7HG | swine | cancelled | 2017-08-18 | Carlton Comer | 919-555-7014 | Tammy Bass | 919-555-1473 |   |   |
| WF1081 | Hunt Brothers Farm 1 | Duplin | 00LBBSP | swine | active | 2022-05-21 | Tony Hunt | 336-555-2101 | Brenda Maness | 252-555-8853 |   |   |
| WF1082 | Garner &amp; Sons Road | Duplin | 005UY7V | swine | active | 2021-04-12 | Wesley Garner | 252-555-8993 | Wanda Comer | 919-555-2728 | Kelly Brewer | 910-555-4964 |
| WF1086 | Warren Hog Farm 2 | Wayne | 00V96YH | swine | active | 2019-02-10 | Phyllis Warren | 910-555-9386 | Roger Hunt | 910-555-4456 | Rhonda Bass | 910-555-8324 |
| WF1089 | Oxendine &amp; Sons East | Robeson | 00AM74F | turkey | active | 2015-06-05 | Kelly Oxendine | 919-555-9442 | Bobby Vestal | 252-555-9709 |   |   |
| WF1093 | Garner Family Farm 2 | Wayne | 004EXJ7 | swine | active | 2020-10-09 | Wanda Garner | 252-555-9320 | Maria Faircloth | 919-555-3540 | Larry Grady | 252-555-5685 |
| WF1096 | Jackson Farms East | Johnston | 003QY3K | swine | active | 2016-12-06 | Joyce Jackson | 910-555-2480 | Donnie Cheek | 336-555-8927 | Tony Hinson | 910-555-1725 |
| WF1097 | Butler Poultry 2 | Harnett | 00CDTM5 | broiler | active | 2023-12-23 | Brenda Butler | 336-555-2481 | Travis Stout | 252-555-7216 | Alton Peterson | 919-555-2234 |
| WF1100 | Cox Hog Farm | Sampson | 00HTKZE | swine | active | 2021-05-12 | Kelly Cox | 252-555-1880 | Hector Best | 919-555-9458 | Dale Pope | 919-555-3480 |
| WF1104 | Best Nursery | Sampson | 00UVK4A | turkey | cancelled | 2017-08-20 | Maria Best | 336-555-3363 | Carla Naylor | 910-555-7979 | Dustin Boone | 919-555-3901 |
| WF1106 | Hunt Hog Farm | Duplin | 008NL9Z | turkey | active | 2021-09-24 | Tri-County Swine Mgmt on-call | 910-555-1967 | Dwight Pope | 252-555-2125 |   |   |
| WF1109 | Matthis Family Farm | Bladen | 003VUK5 | layer | cancelled | 2018-05-29 | Earl Matthis | 910-555-9020 | Alton Kornegay | 919-555-3310 | Sheila Hussey | 910-555-1318 |
| WF1114 | Kornegay Nursery | Johnston | 00ZQWGF | turkey | active | 2017-10-31 | Ricky Kornegay | 252-555-4922 | Tony Kidd | 252-555-6967 |   |   |
| WF1115 | Dunn Farms | Bladen | 00SQ6LK | swine | active | 2014-04-17 | Roy Dunn | 252-555-8208 | Phyllis Moffitt | 919-555-4948 | Earl Locklear | 336-555-8172 |
| WF1118 | Peterson Family Farm | Duplin | 00PNAEJ | turkey | active | 2014-09-21 | Luis Peterson | 919-555-9997 | Joyce Hussey | 910-555-7072 | Wanda Siler | 336-555-7568 |
| WF1122 | Warren Poultry Road | Wayne | 0076CMT | swine | active | 2020-09-30 | Donnie Warren | 910-555-6381 | Maria Deaton | 919-555-6460 | Glenn Cagle | 919-555-9591 |
| WF1125 | Outlaw &amp; Sons | Sampson | 00Q25AL | swine | active | 2021-12-03 | Clifton Outlaw | 910-555-7412 | Thomas Dunn | 910-555-2186 | Tammy Barefoot | 336-555-1012 |
| WF1129 | Comer Hog Farm | Duplin | 0086CA3 | broiler | active | 2017-11-28 | Tri-County Swine Mgmt on-call | 910-555-1967 | Phyllis Bass | 336-555-8064 | Amber Ortiz | 336-555-6470 |
| WF1130 | Hunt Brothers Farm 2 | Duplin | 00ZMRFP | swine | cancelled | 2024-10-09 | Ricky Hunt | 336-555-2601 | Steve Dowdy | 252-555-5808 |   |   |
| WF1134 | Herring &amp; Sons Road | Duplin | 006RQAT | broiler | active | 2017-01-21 | Tri-County Swine Mgmt on-call | 910-555-1967 | Randy Bass | 252-555-6184 |   |   |
| WF1137 | Godwin &amp; Sons 2 | Bladen | 00E7RSW | layer | active | 2020-06-24 | Janet Godwin | 336-555-4239 | Phyllis Parker | 919-555-8457 | Janet Lambert | 336-555-9173 |
| WF1139 | Barefoot Hog Farm 2 | Sampson | 00B936A | layer | active | 2019-09-07 | Dustin Barefoot | 336-555-6739 | Tammy Brewer | 910-555-5802 |   |   |
| WF1143 | Ritter &amp; Sons Road | Duplin | 006S4ZY | broiler | active | 2020-09-08 | Luis Ritter | 910-555-3034 | Melvin Carter | 919-555-9225 | Curtis Cheek | 910-555-3761 |
| WF1147 | Dowdy Brothers Farm 2 | Randolph | 00D9ADX | swine | active | 2021-04-26 | Alton Dowdy | 336-555-9160 | Alton Mejia | 919-555-3880 | Faye Carter | 252-555-1078 |
| WF1150 | Comer Brothers Farm | Duplin | 00G64TH | turkey | active | 2023-03-01 | Glenn Comer | 919-555-9614 | Ricky Carter | 252-555-8588 |   |   |
| WF1153 | Lee Nursery Road | Robeson | 00PDRUT | broiler | active | 2022-03-04 | Carlton Lee | 336-555-8794 | Ricky Ortiz | 919-555-4530 | Sheila Lee | 919-555-7722 |
| WF1156 | Britt &amp; Sons | Wayne | 00MPCBH | broiler | active | 2024-12-08 | Travis Britt | 252-555-3597 | Connie Pope | 910-555-3812 | Teresa Oxendine | 336-555-2504 |
| WF1159 | Pope Farm | Sampson | 00FPPSJ | swine | active | 2024-11-04 | Alton Pope | 252-555-7195 | Linwood Teague | 252-555-5049 |   |   |
| WF1161 | Langley Family Farm Road | Harnett | 00BXGLW | broiler | active | 2014-05-05 | Megan Langley | 336-555-6309 | Kelly Garner | 336-555-7104 |   |   |
| WF1164 | Best Farms | Randolph | 00L6H3H | swine | active | 2018-07-12 | Amber Best | 336-555-1076 | Dale Lee | 336-555-5126 |   |   |
| WF1166 | Kidd Poultry | Lenoir | 008D4PK | swine | active | 2020-01-30 | Thomas Kidd | 252-555-3324 | Carlton Strickland | 252-555-6099 | Connie Lambert | 919-555-6689 |
| WF1170 | Autry Hog Farm Road | Johnston | 00BRCH6 | swine | active | 2022-04-01 | Carlton Autry | 919-555-2426 | Glenn Autry | 252-555-5129 |   |   |
| WF1174 | Outlaw Family Farm East | Wayne | 00WW2CG | swine | active | 2015-11-05 | Rhonda Outlaw | 336-555-1601 | Hector Hunt | 919-555-4179 |   |   |
| WF1177 | Barefoot Family Farm | Moore | 003EWEZ | swine | active | 2023-05-13 | Gail Barefoot | 919-555-5473 | Steve Sutton | 252-555-2716 | Kelly Siler | 919-555-3544 |
| WF1180 | Phillips Hog Farm Road | Wayne | 00BXS67 | swine | active | 2024-05-22 | Randy Phillips | 919-555-6428 | Rhonda Rojas | 919-555-6867 |   |   |

… (582 more rows in the original file)

## harpers\_ford\_growers.xlsx

[Open the file](inputs/harpers_ford_growers.xlsx) · Excel workbook, 79 KB

**Sheet: Farms**

| Harpers Ford Poultry Company - contract growers for alarm service |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Live Production, list as of 10/02/2026 |   |   |   |   |   |   |   |   |   |   |   |
| HFP farm no. | Farm name | County | Complex | Premises ID | 1st call | 1st call phone | 2nd call | 2nd call phone | 3rd call | 3rd call phone | Houses |
| 2001 | Stout Farm | Chatham | Siler City | 00LSEL2 | Connie Stout | 919-555-6931 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 3 |
| 2003 | Herring Farm 1 | Chatham | Siler City | 00H9PEH | Randy Herring | 336-555-9362 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 3 |
| 2004 | Honeycutt Family Farm East | Montgomery | Robbins | 00U66BE | Janet Honeycutt | 919-555-8316 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2010 | Langley Farms 2 | Randolph | Siler City | 003GZNX | Roger Langley | 336-555-1519 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 2 |
| 2013 | Grady Farm East | Lee | Siler City | 00NVY7K | Luis Grady | 919-555-8456 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2015 | Phillips Farms 2 | Moore | Robbins | 00PVEJH | Amber Phillips | 919-555-3388 | After-hours duty phone, Robbins | 910-555-5474 | Teresa Teague | 919-555-1988 | 4 |
| 2021 | Locklear Farm | Moore | Robbins | 0044C6U | Luis Locklear | 910-555-2039 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2023 | Cain Brothers Farm | Randolph | Siler City | 00TYSTP | Gail Cain | 919-555-5886 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2025 | Carter &amp; Sons | Randolph | Siler City | 00YF6AE | Glenn Carter | 336-555-8990 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 3 |
| 2027 | Kidd Poultry 1 | Harnett | Robbins | 004WX5A | Bobby Kidd | 910-555-1296 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 2 |
| 2030 | Teague Brothers Farm | Lee | Siler City | 00TTVCZ | Roy Teague | 919-555-7606 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2035 | Jernigan Poultry | Montgomery | Robbins | 00EN95U | Alton Jernigan | 919-555-7320 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2038 | Langley &amp; Sons 2 | Chatham | Siler City | 0033E2F | Thomas Langley | 336-555-6827 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2041 | Comer Family Farm | Chatham | Siler City | 00TK2HT | Teresa Comer | 336-555-1809 | After-hours duty phone, Siler City | 919-555-2259 | Thomas Sutton | 919-555-6557 | 3 |
| 2042 | Langley Farm | Harnett | Robbins | 00UFEMZ | Maria Langley | 336-555-9168 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2043 | Hussey Farm East | Randolph | Siler City | 003FFML | Randy Hussey | 919-555-3700 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 2 |
| 2045 | Naylor Brothers Farm 2 | Harnett | Robbins | 00WBWJN | Megan Naylor | 910-555-4592 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2049 | Bass Farms Road | Randolph | Siler City | 00CL3WB | Clifton Bass | 919-555-7598 | After-hours duty phone, Siler City | 919-555-2259 | Rhonda Kornegay | 919-555-9927 | 6 |
| 2051 | Siler Farm 1 | Chatham | Siler City | 00U23CN | Marvin Siler | 336-555-9291 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 2 |
| 2052 | Teague Family Farm | Moore | Robbins | 00WPHGF | Earl Teague | 336-555-3661 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2053 | Grady Farms 1 | Lee | Siler City | 00TRF2G | Amber Grady | 919-555-8419 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 2 |
| 2054 | Siler Poultry | Randolph | Siler City | 006BNVR | Tammy Siler | 336-555-7786 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 2 |
| 2055 | Peterson Brothers Farm 2 | Randolph | Siler City | 00RHREL | Connie Peterson | 910-555-9398 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 5 |
| 2057 | Vestal Family Farm Road | Chatham | Siler City | 006XR9D | Thomas Vestal | 919-555-9180 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 6 |
| 2059 | Cain Farm | Randolph | Siler City | 006UXGX | Luis Cain | 910-555-9110 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 6 |
| 2061 | McLamb Brothers Farm | Lee | Siler City | 00MVRV7 | Travis McLamb | 336-555-4607 | After-hours duty phone, Siler City | 919-555-2259 | Glenn Lambert | 919-555-1596 | 5 |
| 2062 | Locklear Brothers Farm | Montgomery | Robbins | 00F9K95 | Jorge Locklear | 910-555-9012 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 6 |
| 2063 | Hussey Farm 1 | Chatham | Siler City | 00APEBL | Melvin Hussey | 910-555-1008 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2072 | Comer &amp; Sons 1 | Moore | Robbins | 00CCHHW | Connie Comer | 336-555-1220 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2073 | Hinson Farm | Moore | Robbins | 00HYT3M | Roger Hinson | 910-555-4361 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2077 | Beal Farm | Chatham | Siler City | 00B57TH | Travis Beal | 910-555-7366 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2079 | Langley Brothers Farm | Randolph | Siler City | 00UHFLT | Randy Langley | 910-555-7831 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2083 | Honeycutt Poultry 1 | Randolph | Siler City | 00YSV6H | Joyce Honeycutt | 336-555-5940 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 6 |
| 2086 | Maness Farm 1 | Chatham | Siler City | 00RR73H | Brenda Maness | 910-555-8986 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 5 |
| 2088 | Sutton Farm 2 | Harnett | Robbins | 003L4K3 | Keith Sutton | 919-555-3937 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 5 |
| 2092 | Carter Poultry Road | Chatham | Siler City | 008KJH9 | Vernon Carter | 910-555-2666 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2098 | Pope Poultry 2 | Randolph | Siler City | 00GVVHC | Donnie Pope | 336-555-3565 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 3 |
| 2099 | Ritter Farm | Randolph | Siler City | 007MSDJ | Janet Ritter | 336-555-4048 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2100 | Ritter &amp; Sons | Moore | Robbins | 00Z3WBG | Darlene Ritter | 910-555-7779 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 6 |
| 2101 | Royal Farms East | Moore | Robbins | 005LQ3V | Rhonda Royal | 910-555-1005 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2102 | Cain Farm | Harnett | Robbins | 00HKW8W | Ricky Cain | 336-555-9718 | After-hours duty phone, Robbins | 910-555-5474 | Maria Teague | 919-555-5530 | 4 |
| 2104 | Melvin Farms | Chatham | Siler City | 00VVY8G | Brenda Melvin | 919-555-9349 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 6 |
| 2105 | Lambert Farms East | Montgomery | Robbins | 00APLWN | Brenda Lambert | 919-555-6593 | After-hours duty phone, Robbins | 910-555-5474 | Connie Cain | 919-555-5644 | 4 |
| 2106 | Peterson Family Farm 1 | Moore | Robbins | 00RYCV7 | Curtis Peterson | 910-555-2579 | After-hours duty phone, Robbins | 910-555-5474 | Roger Mejia | 919-555-2950 | 4 |
| 2112 | Ortiz &amp; Sons East | Moore | Robbins | 00P8ZAU | Harold Ortiz | 336-555-1757 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2114 | Dunn Farm 2 | Randolph | Siler City | 00SK897 | Sheila Dunn | 919-555-3790 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2115 | Stout Brothers Farm East | Moore | Robbins | 00AGKM3 | Kelly Stout | 910-555-9038 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 2 |
| 2117 | Kornegay Poultry Road | Moore | Robbins | 00ML4Y7 | Vernon Kornegay | 910-555-4996 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 3 |
| 2119 | Brewer Farms Road | Lee | Siler City | 00CVTGW | Randy Brewer | 919-555-5711 | After-hours duty phone, Siler City | 919-555-2259 | Glenn Langley | 919-555-2104 | 2 |
| 2121 | Mejia &amp; Sons 1 | Chatham | Siler City | 00VYF7P | Randy Mejia | 919-555-9516 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2122 | Bass Family Farm Road | Chatham | Siler City | 00LHRH3 | Darlene Bass | 336-555-3284 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2126 | Peterson Farm 2 | Randolph | Siler City | 003URYU | Larry Peterson | 336-555-2941 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2127 | Teague Farms East | Chatham | Siler City | 0068W5H | Ricky Teague | 910-555-3222 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |
| 2130 | Cain Farm 2 | Montgomery | Robbins | 0025P2C | Harold Cain | 336-555-5858 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2133 | Faircloth Farm 2 | Moore | Robbins | 00ZPQCD | Kelly Faircloth | 336-555-1793 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 4 |
| 2135 | Mejia Farm 1 | Moore | Robbins | 00Z3N5E | Donnie Mejia | 910-555-5583 | After-hours duty phone, Robbins | 910-555-5474 |   |   | 3 |
| 2138 | Phillips Farms | Randolph | Siler City | 002KH9W | Thomas Phillips | 910-555-7607 | After-hours duty phone, Siler City | 919-555-2259 |   |   | 4 |

… (341 more rows in the original file)

**Sheet: Houses**

| HFP farm no. | House | Width x length (ft) | Controller | Connection | Power-fail delay (sec) | Temp/vent delay (sec) | Check-in interval (min) |
|---|---|---|---|---|---|---|---|
| 2001 | 1 | 43 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2001 | 2 | 43 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2001 | 3 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2003 | 1 | 66 x 600 | KT-100 | Wired | 120 | 60 | 5 |
| 2003 | 2 | 66 x 600 | KT-100 | Wired | 120 | 60 | 5 |
| 2003 | 3 | 66 x 600 | KT-100 | Wired | 120 | 60 | 5 |
| 2004 | 1 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2004 | 2 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2004 | 3 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2004 | 4 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2010 | 1 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2010 | 2 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2013 | 1 | 43 x 500 | KT-100 | Wired | 120 | 60 | 5 |
| 2013 | 2 | 43 x 500 | KT-100 | Wired | 120 | 60 | 5 |
| 2013 | 3 | 43 x 500 | AV-3 | Wired | 120 | 60 | 5 |
| 2013 | 4 | 43 x 500 | KT-100 | Wired | 120 | 60 | 5 |
| 2015 | 1 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2015 | 2 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2015 | 3 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2015 | 4 | 50 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2021 | 1 | 43 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2021 | 2 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2021 | 3 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2021 | 4 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2023 | 1 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2023 | 2 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2023 | 3 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2023 | 4 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2025 | 1 | 66 x 600 | AV-3 | Cellular | 120 | 60 | 15 |
| 2025 | 2 | 66 x 600 | KT-100 | Cellular | 120 | 60 | 15 |
| 2025 | 3 | 66 x 600 | KT-100 | Cellular | 120 | 60 | 15 |
| 2027 | 1 | 66 x 600 | KT-100 | Cellular | 120 | 60 | 15 |
| 2027 | 2 | 66 x 600 | KT-100 | Cellular | 120 | 60 | 15 |
| 2030 | 1 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2030 | 2 | 43 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2030 | 3 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2030 | 4 | 43 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2035 | 1 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2035 | 2 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2035 | 3 | 50 x 500 | KT-100 | Cellular | 120 | 60 | 15 |
| 2035 | 4 | 50 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2038 | 1 | 50 x 500 | KT-100 | Wired | 120 | 60 | 5 |
| 2038 | 2 | 50 x 500 | AV-3 | Wired | 120 | 60 | 5 |
| 2038 | 3 | 50 x 500 | AV-3 | Wired | 120 | 60 | 5 |
| 2038 | 4 | 50 x 500 | AV-3 | Wired | 120 | 60 | 5 |
| 2041 | 1 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2041 | 2 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2041 | 3 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2042 | 1 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2042 | 2 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2042 | 3 | 54 x 550 | AV-3 | Cellular | 120 | 60 | 15 |
| 2042 | 4 | 54 x 550 | KT-100 | Cellular | 120 | 60 | 15 |
| 2043 | 1 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2043 | 2 | 43 x 500 | AV-3 | Cellular | 120 | 60 | 15 |
| 2045 | 1 | 66 x 600 | AV-3 | Wired | 120 | 60 | 5 |
| 2045 | 2 | 66 x 600 | AV-3 | Wired | 120 | 60 | 5 |
| 2045 | 3 | 66 x 600 | KT-100 | Wired | 120 | 60 | 5 |
| 2045 | 4 | 66 x 600 | KT-100 | Wired | 120 | 60 | 5 |
| 2049 | 1 | 43 x 500 | KT-100 | Wired | 120 | 60 | 5 |

… (1,640 more rows in the original file)

**Sheet: Notes**

- 1. Power-fail delay is 120 seconds at every house. That covers generator start and transfer plus one restart. It is in our grower contracts.
- 2. Cellular houses check in every 15 minutes because of the data plan (company plan, all growers).
- 3. The duty phone at each complex is one cell phone carried by whoever is on call that night or weekend. On weekdays it stays with the live production clerk.
- 4. New growers come on about every six weeks. Nobody is leaving the list before spring.

## houses.csv

[Open the file](inputs/houses.csv) · CSV table, 50 KB

| controller\_id | farm\_id | house\_no | model | link | power\_delay\_s | other\_delay\_s | heartbeat\_min |
|---|---|---|---|---|---|---|---|
| C70113 | WF1004 | 1 | AV-2 | wired | 60 | 60 | 5 |
| C70116 | WF1009 | 1 | AV-2 | wired | 30 | 60 | 5 |
| C70120 | WF1009 | 2 | AV-3 | wired | 30 | 30 | 5 |
| C70122 | WF1009 | 3 | KT-100 | wired | 30 | 30 | 5 |
| C70124 | WF1011 | 1 | KT-100 | wired | 30 | 30 | 5 |
| C70126 | WF1011 | 2 | AV-2 | wired | 30 | 60 | 5 |
| C70128 | WF1014 | 1 | AV-2 | wired | 60 | 60 | 5 |
| C70129 | WF1016 | 1 | KT-100 | wired | 60 | 60 | 5 |
| C70131 | WF1016 | 2 | AV-2 | wired | 60 | 30 | 5 |
| C70135 | WF1016 | 3 | AV-2 | wired | 60 | 30 | 5 |
| C70136 | WF1016 | 4 | KT-100 | wired | 60 | 60 | 5 |
| C70138 | WF1019 | 1 | KT-100 | cell | 30 | 30 | 5 |
| C70140 | WF1019 | 2 | KT-100 | cell | 30 | 60 | 5 |
| C70142 | WF1024 | 1 | AV-3 | cell | 30 | 30 | 5 |
| C70145 | WF1024 | 2 | KT-100 | cell | 30 | 60 | 5 |
| C70147 | WF1024 | 3 | AV-2 | cell | 30 | 30 | 5 |
| C70151 | WF1024 | 4 | KT-100 | cell | 30 | 30 | 5 |
| C70152 | WF1025 | 1 | AV-3 | cell | 30 | 60 | 5 |
| C70153 | WF1025 | 2 | KT-100 | cell | 30 | 60 | 5 |
| C70157 | WF1030 | 1 | AV-2 | wired | 30 | 30 | 5 |
| C70161 | WF1032 | 1 | AV-2 | wired | 60 | 60 | 5 |
| C70165 | WF1032 | 2 | AV-3 | wired | 60 | 60 | 5 |
| C70166 | WF1036 | 1 | AV-2 | wired | 60 | 30 | 5 |
| C70170 | WF1038 | 1 | AV-2 | wired | 30 | 30 | 5 |
| C70174 | WF1041 | 1 | AV-2 | wired | 60 | 30 | 5 |
| C70178 | WF1041 | 2 | AV-2 | wired | 60 | 30 | 5 |
| C70181 | WF1044 | 1 | AV-3 | wired | 60 | 60 | 5 |
| C70182 | WF1046 | 1 | AV-3 | wired | 60 | 30 | 5 |
| C70186 | WF1046 | 2 | AV-2 | wired | 60 | 30 | 5 |
| C70187 | WF1050 | 1 | KT-100 | wired | 30 | 60 | 5 |
| C70188 | WF1050 | 2 | AV-2 | wired | 30 | 60 | 5 |
| C70191 | WF1054 | 1 | AV-3 | wired | 30 | 60 | 5 |
| C70193 | WF1055 | 1 | AV-2 | wired | 30 | 60 | 5 |
| C70194 | WF1058 | 1 | KT-100 | wired | 30 | 60 | 5 |
| C70197 | WF1058 | 2 | AV-3 | wired | 30 | 30 | 5 |
| C70198 | WF1063 | 1 | AV-3 | wired | 30 | 30 | 5 |
| C70201 | WF1065 | 1 | KT-100 | wired | 30 | 30 | 5 |
| C70203 | WF1065 | 2 | AV-2 | wired | 30 | 60 | 5 |
| C70206 | WF1068 | 1 | KT-100 | wired | 30 | 30 | 5 |
| C70209 | WF1068 | 2 | KT-100 | wired | 30 | 30 | 5 |
| C70210 | WF1072 | 1 | KT-100 | wired | 30 | 30 | 5 |
| C70214 | WF1074 | 1 | AV-2 | wired | 30 | 30 | 5 |
| C70216 | WF1076 | 1 | AV-2 | wired | 60 | 30 | 5 |
| C70218 | WF1076 | 2 | AV-3 | wired | 60 | 30 | 5 |
| C70222 | WF1076 | 3 | AV-2 | wired | 60 | 30 | 5 |
| C70226 | WF1076 | 4 | KT-100 | wired | 60 | 60 | 5 |
| C70228 | WF1076 | 5 | KT-100 | wired | 60 | 30 | 5 |
| C70231 | WF1076 | 6 | AV-3 | wired | 60 | 60 | 5 |
| C70233 | WF1081 | 1 | AV-3 | wired | 60 | 30 | 5 |
| C70234 | WF1081 | 2 | AV-3 | wired | 60 | 60 | 5 |
| C70236 | WF1081 | 3 | AV-2 | wired | 60 | 60 | 5 |
| C70240 | WF1082 | 1 | AV-3 | wired | 30 | 60 | 5 |
| C70244 | WF1082 | 2 | KT-100 | wired | 30 | 30 | 5 |
| C70247 | WF1086 | 1 | AV-2 | wired | 30 | 30 | 5 |
| C70251 | WF1086 | 2 | KT-100 | wired | 30 | 60 | 5 |
| C70255 | WF1086 | 3 | AV-2 | wired | 30 | 60 | 5 |
| C70256 | WF1089 | 1 | AV-2 | wired | 30 | 30 | 5 |
| C70258 | WF1089 | 2 | AV-2 | wired | 30 | 60 | 5 |
| C70259 | WF1093 | 1 | AV-3 | wired | 30 | 30 | 5 |

… (1,348 more rows in the original file)

## loadtest\_2026-09-17.csv

[Open the file](inputs/loadtest_2026-09-17.csv) · CSV table, 45 KB

| test\_incident | opened\_at | dest\_ext | dial\_at | answer\_at | ack\_at | hangup\_at |
|---|---|---|---|---|---|---|
| LT-0001 | 2026-09-17 10:00:03 | 7001 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0002 | 2026-09-17 10:00:03 | 7002 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0003 | 2026-09-17 10:00:03 | 7003 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0004 | 2026-09-17 10:00:06 | 7004 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0005 | 2026-09-17 10:00:06 | 7005 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0006 | 2026-09-17 10:00:07 | 7006 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:44 |
| LT-0007 | 2026-09-17 10:00:08 | 7007 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0008 | 2026-09-17 10:00:08 | 7008 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0009 | 2026-09-17 10:00:09 | 7009 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0010 | 2026-09-17 10:00:10 | 7010 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0011 | 2026-09-17 10:00:12 | 7011 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:49 |
| LT-0012 | 2026-09-17 10:00:13 | 7012 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:48 |
| LT-0013 | 2026-09-17 10:00:15 | 7013 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:48 |
| LT-0014 | 2026-09-17 10:00:16 | 7001 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0015 | 2026-09-17 10:00:17 | 7002 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0016 | 2026-09-17 10:00:18 | 7003 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0017 | 2026-09-17 10:00:19 | 7014 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0018 | 2026-09-17 10:00:19 | 7015 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0019 | 2026-09-17 10:00:23 | 7004 | 2026-09-17 10:00:45 | 2026-09-17 10:00:46 | 2026-09-17 10:00:54 | 2026-09-17 10:00:59 |
| LT-0020 | 2026-09-17 10:00:31 | 7001 | 2026-09-17 10:00:55 | 2026-09-17 10:00:56 | 2026-09-17 10:01:04 | 2026-09-17 10:01:09 |
| LT-0021 | 2026-09-17 10:00:32 | 7002 | 2026-09-17 10:00:55 | 2026-09-17 10:00:56 | 2026-09-17 10:01:04 | 2026-09-17 10:01:08 |
| LT-0022 | 2026-09-17 10:00:35 | 7003 | 2026-09-17 10:00:55 | 2026-09-17 10:00:56 | 2026-09-17 10:01:04 | 2026-09-17 10:01:08 |
| LT-0023 | 2026-09-17 10:00:36 | 7004 | 2026-09-17 10:01:00 | 2026-09-17 10:01:01 | 2026-09-17 10:01:09 | 2026-09-17 10:01:13 |
| LT-0024 | 2026-09-17 10:00:40 | 7005 | 2026-09-17 10:01:00 | 2026-09-17 10:01:01 | 2026-09-17 10:01:09 | 2026-09-17 10:01:14 |
| LT-0025 | 2026-09-17 10:00:41 | 7006 | 2026-09-17 10:01:05 | 2026-09-17 10:01:06 | 2026-09-17 10:01:14 | 2026-09-17 10:01:19 |
| LT-0026 | 2026-09-17 10:00:42 | 7007 | 2026-09-17 10:01:05 | 2026-09-17 10:01:06 | 2026-09-17 10:01:14 | 2026-09-17 10:01:19 |
| LT-0027 | 2026-09-17 10:00:44 | 7008 | 2026-09-17 10:01:05 | 2026-09-17 10:01:06 | 2026-09-17 10:01:14 | 2026-09-17 10:01:18 |
| LT-0028 | 2026-09-17 10:00:45 | 7009 | 2026-09-17 10:01:05 | 2026-09-17 10:01:06 | 2026-09-17 10:01:14 | 2026-09-17 10:01:19 |
| LT-0029 | 2026-09-17 10:00:45 | 7010 | 2026-09-17 10:01:05 | 2026-09-17 10:01:06 | 2026-09-17 10:01:14 | 2026-09-17 10:01:18 |
| LT-0030 | 2026-09-17 10:00:47 | 7001 | 2026-09-17 10:01:10 | 2026-09-17 10:01:11 | 2026-09-17 10:01:19 | 2026-09-17 10:01:23 |
| LT-0031 | 2026-09-17 10:00:48 | 7002 | 2026-09-17 10:01:10 | 2026-09-17 10:01:11 | 2026-09-17 10:01:19 | 2026-09-17 10:01:23 |
| LT-0032 | 2026-09-17 10:00:48 | 7003 | 2026-09-17 10:01:10 | 2026-09-17 10:01:11 | 2026-09-17 10:01:19 | 2026-09-17 10:01:23 |
| LT-0033 | 2026-09-17 10:00:55 | 7004 | 2026-09-17 10:01:15 | 2026-09-17 10:01:16 | 2026-09-17 10:01:24 | 2026-09-17 10:01:28 |
| LT-0034 | 2026-09-17 10:00:57 | 7005 | 2026-09-17 10:01:20 | 2026-09-17 10:01:21 | 2026-09-17 10:01:29 | 2026-09-17 10:01:34 |
| LT-0035 | 2026-09-17 10:01:02 | 7001 | 2026-09-17 10:01:25 | 2026-09-17 10:01:26 | 2026-09-17 10:01:34 | 2026-09-17 10:01:38 |
| LT-0036 | 2026-09-17 10:01:04 | 7002 | 2026-09-17 10:01:25 | 2026-09-17 10:01:26 | 2026-09-17 10:01:34 | 2026-09-17 10:01:38 |
| LT-0037 | 2026-09-17 10:01:05 | 7003 | 2026-09-17 10:01:25 | 2026-09-17 10:01:26 | 2026-09-17 10:01:34 | 2026-09-17 10:01:38 |
| LT-0038 | 2026-09-17 10:01:06 | 7004 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0039 | 2026-09-17 10:01:06 | 7006 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0040 | 2026-09-17 10:01:06 | 7007 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:44 |
| LT-0041 | 2026-09-17 10:01:07 | 7008 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:44 |
| LT-0042 | 2026-09-17 10:01:08 | 7009 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0043 | 2026-09-17 10:01:08 | 7010 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0044 | 2026-09-17 10:01:08 | 7011 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0045 | 2026-09-17 10:01:09 | 7012 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0046 | 2026-09-17 10:01:10 | 7013 | 2026-09-17 10:01:30 | 2026-09-17 10:01:31 | 2026-09-17 10:01:39 | 2026-09-17 10:01:43 |
| LT-0047 | 2026-09-17 10:01:12 | 7005 | 2026-09-17 10:01:35 | 2026-09-17 10:01:36 | 2026-09-17 10:01:44 | 2026-09-17 10:01:49 |
| LT-0048 | 2026-09-17 10:01:13 | 7014 | 2026-09-17 10:01:35 | 2026-09-17 10:01:36 | 2026-09-17 10:01:44 | 2026-09-17 10:01:49 |
| LT-0049 | 2026-09-17 10:01:17 | 7001 | 2026-09-17 10:01:40 | 2026-09-17 10:01:41 | 2026-09-17 10:01:49 | 2026-09-17 10:01:53 |
| LT-0050 | 2026-09-17 10:01:18 | 7002 | 2026-09-17 10:01:40 | 2026-09-17 10:01:41 | 2026-09-17 10:01:49 | 2026-09-17 10:01:53 |
| LT-0051 | 2026-09-17 10:01:19 | 7003 | 2026-09-17 10:01:40 | 2026-09-17 10:01:41 | 2026-09-17 10:01:49 | 2026-09-17 10:01:53 |
| LT-0052 | 2026-09-17 10:01:20 | 7015 | 2026-09-17 10:01:40 | 2026-09-17 10:01:41 | 2026-09-17 10:01:49 | 2026-09-17 10:01:53 |
| LT-0053 | 2026-09-17 10:01:20 | 7016 | 2026-09-17 10:01:40 | 2026-09-17 10:01:41 | 2026-09-17 10:01:49 | 2026-09-17 10:01:54 |
| LT-0054 | 2026-09-17 10:01:23 | 7004 | 2026-09-17 10:01:45 | 2026-09-17 10:01:46 | 2026-09-17 10:01:54 | 2026-09-17 10:01:58 |
| LT-0055 | 2026-09-17 10:01:25 | 7006 | 2026-09-17 10:01:45 | 2026-09-17 10:01:46 | 2026-09-17 10:01:54 | 2026-09-17 10:01:59 |
| LT-0056 | 2026-09-17 10:01:25 | 7007 | 2026-09-17 10:01:45 | 2026-09-17 10:01:46 | 2026-09-17 10:01:54 | 2026-09-17 10:01:58 |
| LT-0057 | 2026-09-17 10:01:25 | 7008 | 2026-09-17 10:01:45 | 2026-09-17 10:01:46 | 2026-09-17 10:01:54 | 2026-09-17 10:01:59 |
| LT-0058 | 2026-09-17 10:01:27 | 7005 | 2026-09-17 10:01:50 | 2026-09-17 10:01:51 | 2026-09-17 10:01:59 | 2026-09-17 10:02:03 |
| LT-0059 | 2026-09-17 10:01:29 | 7009 | 2026-09-17 10:01:50 | 2026-09-17 10:01:51 | 2026-09-17 10:01:59 | 2026-09-17 10:02:03 |

… (341 more rows in the original file)

## loadtest\_2026-09-17\_summary.txt

[Open the file](inputs/loadtest_2026-09-17_summary.txt) · text, 1 KB

```
Roost load test, Thursday 2026-09-17, 10:00 ET
Run by: Noah Yoshida      Release: r54      Host: roost-app-1 (prod, maintenance window)

Why          Harpers Ford size check. 40% of about 1,000 farms = 400 incidents.
Load         400 test incidents over 10 minutes, one per farm, random spacing.
Called       Loopback extensions 7001-7048 on the office PBX.
             Auto-answer after 1 s, digit 1 sent 8 s after answer.
Settings     Production dispatcher.yaml, nothing changed.

Result
  Incidents opened             400
  Incidents dialed             400
  Acknowledged on first call   400
  Failed calls                 0
  Opened to dialed, p50        22 s
  Opened to dialed, p95        24 s
  Opened to dialed, max        24 s
  App CPU peak                 31%
  Database CPU peak            12%

PASS. Dispatcher kept up the whole run.

Rows are in loadtest_2026-09-17.csv (local time).
```

## trunk\_cdr.csv

[Open the file](inputs/trunk_cdr.csv) · CSV table, 616 KB

| cdr\_id | trunk\_group | client\_ref | from\_number | to\_number | invite\_utc | ring\_utc | answer\_utc | end\_utc | sip\_code | bill\_sec |
|---|---|---|---|---|---|---|---|---|---|---|
| 90114202 | WIREGRASS-RAL-01 | W314943 | +19195550140 | +19195556763 | 2026-03-24 14:35:55 | 2026-03-24 14:36:00 | 2026-03-24 14:36:21 | 2026-03-24 14:37:59 | 200 | 98 |
| 90114210 | WIREGRASS-RAL-01 | W314944 | +19195550140 | +13365552709 | 2026-03-24 14:38:30 | 2026-03-24 14:38:32 |   | 2026-03-24 14:38:57 | 487 | 0 |
| 90114211 | WIREGRASS-RAL-01 | W314945 | +19195550140 | +19195556763 | 2026-03-24 14:39:30 | 2026-03-24 14:39:33 | 2026-03-24 14:39:36 | 2026-03-24 14:40:23 | 200 | 47 |
| 90114213 | WIREGRASS-RAL-01 | W314946 | +19195550140 | +13365553961 | 2026-03-24 15:38:45 | 2026-03-24 15:38:50 |   | 2026-03-24 15:39:15 | 487 | 0 |
| 90114217 | WIREGRASS-RAL-01 | W314947 | +19195550140 | +13365551897 | 2026-03-24 15:39:45 | 2026-03-24 15:39:50 | 2026-03-24 15:40:02 | 2026-03-24 15:40:50 | 200 | 48 |
| 90114223 | WIREGRASS-RAL-01 | W314948 | +19195550140 | +19105556474 | 2026-03-24 16:27:50 | 2026-03-24 16:27:52 | 2026-03-24 16:28:02 | 2026-03-24 16:28:22 | 200 | 20 |
| 90114232 | WIREGRASS-RAL-01 |   | +19195550142 | +19195556126 | 2026-03-24 20:58:58 | 2026-03-24 20:59:01 | 2026-03-24 20:59:09 | 2026-03-24 21:00:52 | 200 | 103 |
| 90114239 | WIREGRASS-RAL-01 | W314949 | +19195550140 | +13365554163 | 2026-03-24 21:30:35 | 2026-03-24 21:30:37 | 2026-03-24 21:30:51 | 2026-03-24 21:31:12 | 200 | 21 |
| 90114241 | WIREGRASS-RAL-01 | W314950 | +19195550140 | +12525552839 | 2026-03-24 21:31:45 | 2026-03-24 21:31:47 | 2026-03-24 21:32:09 | 2026-03-24 21:33:46 | 200 | 97 |
| 90114247 | WIREGRASS-RAL-01 | W314951 | +19195550140 | +19195558025 | 2026-03-24 21:34:20 | 2026-03-24 21:34:24 |   | 2026-03-24 21:34:49 | 487 | 0 |
| 90114252 | WIREGRASS-RAL-01 | W314952 | +19195550140 | +13365554163 | 2026-03-24 21:35:20 | 2026-03-24 21:35:22 |   | 2026-03-24 21:35:47 | 487 | 0 |
| 90114254 | WIREGRASS-RAL-01 | W314953 | +19195550140 | +12525552839 | 2026-03-24 21:36:20 | 2026-03-24 21:36:22 | 2026-03-24 21:36:45 | 2026-03-24 21:38:21 | 200 | 96 |
| 90114257 | WIREGRASS-RAL-01 | W314954 | +19195550140 | +19195558025 | 2026-03-24 21:38:55 | 2026-03-24 21:38:58 | 2026-03-24 21:39:08 | 2026-03-24 21:39:50 | 200 | 42 |
| 90114259 | WIREGRASS-RAL-01 | W314955 | +19195550140 | +13365553948 | 2026-03-24 21:56:30 | 2026-03-24 21:56:32 | 2026-03-24 21:56:45 | 2026-03-24 21:57:27 | 200 | 42 |
| 90114262 | WIREGRASS-RAL-01 | W314956 | +19195550140 | +19195557564 | 2026-03-24 22:31:20 | 2026-03-24 22:31:22 |   | 2026-03-24 22:31:47 | 487 | 0 |
| 90114264 | WIREGRASS-RAL-01 | W314957 | +19195550140 | +12525555347 | 2026-03-24 22:32:20 | 2026-03-24 22:32:23 |   | 2026-03-24 22:32:48 | 487 | 0 |
| 90114273 | WIREGRASS-RAL-01 | W314958 | +19195550140 | +19195557564 | 2026-03-24 22:33:20 | 2026-03-24 22:33:25 | 2026-03-24 22:33:40 | 2026-03-24 22:34:19 | 200 | 39 |
| 90114280 | WIREGRASS-RAL-01 | W314959 | +19195550140 | +19105551967 | 2026-03-25 01:31:15 | 2026-03-25 01:31:20 | 2026-03-25 01:31:37 | 2026-03-25 01:33:13 | 200 | 96 |
| 90114283 | WIREGRASS-RAL-01 | W314960 | +19195550140 | +19105552558 | 2026-03-25 01:33:45 | 2026-03-25 01:33:48 | 2026-03-25 01:33:59 | 2026-03-25 01:34:47 | 200 | 48 |
| 90114290 | WIREGRASS-RAL-01 | W314961 | +19195550140 | +19195554863 | 2026-03-25 01:44:05 | 2026-03-25 01:44:07 | 2026-03-25 01:44:24 | 2026-03-25 01:44:54 | 200 | 30 |
| 90114299 | WIREGRASS-RAL-01 | W314962 | +19195550140 | +12525552082 | 2026-03-25 01:50:55 | 2026-03-25 01:50:57 | 2026-03-25 01:51:00 | 2026-03-25 01:51:45 | 200 | 45 |
| 90114304 | WIREGRASS-RAL-01 |   | +19195550142 | +13365552481 | 2026-03-25 04:24:21 | 2026-03-25 04:24:24 | 2026-03-25 04:24:32 | 2026-03-25 04:32:51 | 200 | 499 |
| 90114312 | WIREGRASS-RAL-01 | W314963 | +19195550140 | +19105558802 | 2026-03-25 12:52:40 | 2026-03-25 12:52:42 | 2026-03-25 12:52:54 | 2026-03-25 12:53:17 | 200 | 23 |
| 90114318 | WIREGRASS-RAL-01 | W314964 | +19195550140 | +13365558794 | 2026-03-25 14:33:30 | 2026-03-25 14:33:35 | 2026-03-25 14:33:50 | 2026-03-25 14:34:21 | 200 | 31 |
| 90114325 | WIREGRASS-RAL-01 | W314965 | +19195550140 | +19105558430 | 2026-03-25 15:01:30 | 2026-03-25 15:01:34 | 2026-03-25 15:01:52 | 2026-03-25 15:03:30 | 200 | 98 |
| 90114326 | WIREGRASS-RAL-01 | W314966 | +19195550140 | +19195557245 | 2026-03-25 15:04:00 | 2026-03-25 15:04:03 | 2026-03-25 15:04:26 | 2026-03-25 15:04:46 | 200 | 20 |
| 90114335 | WIREGRASS-RAL-01 | W314967 | +19195550140 | +19195554778 | 2026-03-26 02:49:10 | 2026-03-26 02:49:15 | 2026-03-26 02:49:35 | 2026-03-26 02:51:13 | 200 | 98 |
| 90114340 | WIREGRASS-RAL-01 | W314968 | +19195550140 | +19195557829 | 2026-03-26 02:51:45 | 2026-03-26 02:51:48 | 2026-03-26 02:52:07 | 2026-03-26 02:53:43 | 200 | 96 |
| 90114343 | WIREGRASS-RAL-01 | W314969 | +19195550140 | +19195553183 | 2026-03-26 02:54:15 | 2026-03-26 02:54:18 |   | 2026-03-26 02:54:43 | 487 | 0 |
| 90114351 | WIREGRASS-RAL-01 | W314970 | +19195550140 | +19195554778 | 2026-03-26 02:55:15 | 2026-03-26 02:55:20 | 2026-03-26 02:55:42 | 2026-03-26 02:57:19 | 200 | 97 |
| 90114359 | WIREGRASS-RAL-01 | W314971 | +19195550140 | +19195557829 | 2026-03-26 02:57:50 | 2026-03-26 02:57:52 | 2026-03-26 02:58:02 | 2026-03-26 02:58:36 | 200 | 34 |
| 90114368 | WIREGRASS-RAL-01 | W314972 | +19195550140 | +12525557786 | 2026-03-26 02:59:55 | 2026-03-26 02:59:57 | 2026-03-26 03:00:10 | 2026-03-26 03:00:57 | 200 | 47 |
| 90114374 | WIREGRASS-RAL-01 | W314973 | +19195550140 | +19195555501 | 2026-03-26 06:17:25 | 2026-03-26 06:17:29 |   | 2026-03-26 06:17:54 | 487 | 0 |
| 90114376 | WIREGRASS-RAL-01 | W314974 | +19195550140 | +19195556315 | 2026-03-26 06:18:25 | 2026-03-26 06:18:30 | 2026-03-26 06:18:52 | 2026-03-26 06:20:28 | 200 | 96 |
| 90114377 | WIREGRASS-RAL-01 | W314975 | +19195550140 | +13365559491 | 2026-03-26 06:21:00 | 2026-03-26 06:21:05 | 2026-03-26 06:21:18 | 2026-03-26 06:21:50 | 200 | 32 |
| 90114386 | WIREGRASS-RAL-01 | W314976 | +19195550140 | +19195557584 | 2026-03-26 11:43:00 | 2026-03-26 11:43:03 | 2026-03-26 11:43:23 | 2026-03-26 11:44:59 | 200 | 96 |
| 90114388 | WIREGRASS-RAL-01 | W314977 | +19195550140 | +13365559105 | 2026-03-26 11:45:30 | 2026-03-26 11:45:34 | 2026-03-26 11:45:45 | 2026-03-26 11:46:14 | 200 | 29 |
| 90114392 | WIREGRASS-RAL-01 |   | +19195550143 | +12525555545 | 2026-03-26 18:18:23 | 2026-03-26 18:18:26 | 2026-03-26 18:18:34 | 2026-03-26 18:19:34 | 200 | 60 |
| 90114394 | WIREGRASS-RAL-01 | W314978 | +19195550140 | +19105554688 | 2026-03-26 21:56:35 | 2026-03-26 21:56:39 | 2026-03-26 21:56:53 | 2026-03-26 21:57:40 | 200 | 47 |
| 90114400 | WIREGRASS-RAL-01 | W314979 | +19195550140 | +12525552488 | 2026-03-26 23:23:45 | 2026-03-26 23:23:47 | 2026-03-26 23:23:54 | 2026-03-26 23:24:41 | 200 | 47 |
| 90114404 | WIREGRASS-RAL-01 | W314980 | +19195550140 | +12525556874 | 2026-03-27 00:50:10 | 2026-03-27 00:50:14 | 2026-03-27 00:50:38 | 2026-03-27 00:52:15 | 200 | 97 |
| 90114407 | WIREGRASS-RAL-01 | W314981 | +19195550140 | +12525554303 | 2026-03-27 00:52:45 | 2026-03-27 00:52:47 | 2026-03-27 00:52:59 | 2026-03-27 00:53:41 | 200 | 42 |
| 90114414 | WIREGRASS-RAL-01 | W314982 | +19195550140 | +13365552068 | 2026-03-27 03:28:00 | 2026-03-27 03:28:03 | 2026-03-27 03:28:09 | 2026-03-27 03:28:25 | 200 | 16 |
| 90114420 | WIREGRASS-RAL-01 | W314983 | +19195550140 | +12525551014 | 2026-03-27 03:28:55 | 2026-03-27 03:28:59 | 2026-03-27 03:29:11 | 2026-03-27 03:29:47 | 200 | 36 |
| 90114423 | WIREGRASS-RAL-01 | W314984 | +19195550140 | +19105553354 | 2026-03-27 05:43:15 | 2026-03-27 05:43:20 | 2026-03-27 05:43:27 | 2026-03-27 05:43:48 | 200 | 21 |
| 90114426 | WIREGRASS-RAL-01 | W314985 | +19195550140 | +13365556590 | 2026-03-27 06:23:00 | 2026-03-27 06:23:05 | 2026-03-27 06:23:29 | 2026-03-27 06:25:05 | 200 | 96 |
| 90114432 | WIREGRASS-RAL-01 | W314986 | +19195550140 | +19105554057 | 2026-03-27 06:25:35 | 2026-03-27 06:25:40 | 2026-03-27 06:25:45 | 2026-03-27 06:26:28 | 200 | 43 |
| 90114437 | WIREGRASS-RAL-01 |   | +19195550143 | +19105555625 | 2026-03-27 09:31:48 | 2026-03-27 09:31:51 | 2026-03-27 09:31:59 | 2026-03-27 09:32:32 | 200 | 33 |
| 90114438 | WIREGRASS-RAL-01 | W314987 | +19195550140 | +12525554036 | 2026-03-27 11:09:55 | 2026-03-27 11:09:59 | 2026-03-27 11:10:04 | 2026-03-27 11:10:46 | 200 | 42 |
| 90114441 | WIREGRASS-RAL-01 | W314988 | +19195550140 | +13365551674 | 2026-03-27 11:28:30 | 2026-03-27 11:28:35 | 2026-03-27 11:28:52 | 2026-03-27 11:30:29 | 200 | 97 |
| 90114445 | WIREGRASS-RAL-01 | W314989 | +19195550140 | +13365559440 | 2026-03-27 11:31:00 | 2026-03-27 11:31:05 | 2026-03-27 11:31:17 | 2026-03-27 11:31:58 | 200 | 41 |
| 90114451 | WIREGRASS-RAL-01 | W314990 | +19195550140 | +12525555098 | 2026-03-27 11:42:55 | 2026-03-27 11:42:59 |   | 2026-03-27 11:43:24 | 487 | 0 |
| 90114459 | WIREGRASS-RAL-01 | W314991 | +19195550140 | +12525554802 | 2026-03-27 11:43:55 | 2026-03-27 11:43:58 | 2026-03-27 11:44:13 | 2026-03-27 11:44:35 | 200 | 22 |
| 90114464 | WIREGRASS-RAL-01 |   | +19195550143 | +19195556428 | 2026-03-27 11:44:54 | 2026-03-27 11:44:57 | 2026-03-27 11:45:05 | 2026-03-27 11:47:33 | 200 | 148 |
| 90114473 | WIREGRASS-RAL-01 | W314992 | +19195550140 | +19195552426 | 2026-03-27 11:57:00 | 2026-03-27 11:57:02 | 2026-03-27 11:57:13 | 2026-03-27 11:57:53 | 200 | 40 |
| 90114480 | WIREGRASS-RAL-01 | W314993 | +19195550140 | +13365553423 | 2026-03-27 14:34:05 | 2026-03-27 14:34:09 | 2026-03-27 14:34:17 | 2026-03-27 14:34:58 | 200 | 41 |
| 90114487 | WIREGRASS-RAL-01 | W314994 | +19195550140 | +12525556537 | 2026-03-27 17:27:45 | 2026-03-27 17:27:48 | 2026-03-27 17:27:52 | 2026-03-27 17:28:37 | 200 | 45 |
| 90114490 | WIREGRASS-RAL-01 | W314995 | +19195550140 | +19195552863 | 2026-03-27 18:03:35 | 2026-03-27 18:03:39 | 2026-03-27 18:03:53 | 2026-03-27 18:04:42 | 200 | 49 |
| 90114496 | WIREGRASS-RAL-01 | W314996 | +19195550140 | +19105556474 | 2026-03-27 23:36:10 | 2026-03-27 23:36:14 | 2026-03-27 23:36:25 | 2026-03-27 23:36:59 | 200 | 34 |

… (4,424 more rows in the original file)
