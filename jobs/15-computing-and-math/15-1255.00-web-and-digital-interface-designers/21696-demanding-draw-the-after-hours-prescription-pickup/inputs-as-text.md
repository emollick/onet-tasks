# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-27\_Knight\_bench\_test.eml

[Open the file](inputs/2026-03-27_Knight_bench_test.eml) · email, 1 KB

```
From: Martha Knight <mknight@thirdcreekkiosk.com>
To: Raul Reed <raul@reedembedded.com>
Cc: Alan Valdez <avaldez@thirdcreekkiosk.com>, Nadia Cook <ncook@thirdcreekkiosk.com>
Date: Fri, 27 Mar 2026 16:48:03 -0400
Subject: Bench test, 240 openings

Raul,

The locker bank has had its 240 openings, 23 to 25 March, all on the bench with the real LBC-24 on firmware 2.3. The log is LBC24_bench_log_2026-03-23_to_25.csv. Every frame both ways is in it.

Set-up:
- Kiosk build 0.9.2, which is the one from the November demonstration. It gives each opening 5 seconds and then marks it as failed. Those rows are HOST / TIMER_5S.
- Each failed opening was followed by a STATUS? at 15 seconds so we had a record of the door.
- I put a weighted bag in every bay. I took it out most times. On some I shut the door with the bag still in, and on a few I left the door hanging.
- New gaskets went on bays 21 to 24 the week before.

Result: 16 of 240 failed, or 6.7 percent. That is more than we can live with in a pharmacy, so I have asked Ostrander for a price on stronger latches for the cold column.

I have not gone through the log line by line. Nadia, you are copied because you will want the timings, and because the March patient sessions (Kiosk_usability_timings_March2026.csv) were run on the same build. ScriptLedger was simulated for those, so nothing was locked.

Martha
```

## 2026-04-10\_Fields\_merchant\_profile.eml

[Open the file](inputs/2026-04-10_Fields_merchant_profile.eml) · email, 2 KB

```
From: Fatima Fields <fatima.fields@tillbridge.com>
To: Alan Valdez <avaldez@thirdcreekkiosk.com>
Cc: Nadia Cook <ncook@thirdcreekkiosk.com>
Date: Fri, 10 Apr 2026 11:05:17 -0400
Subject: RE: Merchant profile for Tazewell Pike Drug (case 118402)

Hello Alan,

The Tazewell Pike Drug profile is live in test. The settings are below.

  Merchant             Tazewell Pike Drug, Knoxville TN
  Category             5912, drug stores and pharmacies
  Reader               T3-0442 (test), T3-0471 (pilot unit, ships 15 May)
  Capture              automatic and manual both enabled, set on each payment
  Authorization life   24 hours from approval
  Partial approvals    off
  Webhook address      one per merchant. Please send me yours by 1 May.

You asked whether the kiosk could be told the result directly. It cannot. The reader talks only to our gateway, and our gateway talks only to the server that holds the secret key.

You also asked whether the authorization life can be made longer. For this category it is fixed, and I would not expect an exception for a pilot.

Kind regards,
Fatima

Fatima Fields
Solutions Engineer, Tillbridge Payments

> On Apr 8, 2026, Alan Valdez wrote:
> Fatima, we need manual capture available for the pilot merchant as well as
> automatic, as we have not settled which we will use. How long does an
> authorization last on this profile, and can we lengthen it? Also, can the
> reader report to the Kiosk App over the local network?
```

## 2026-04-14\_Campbell\_release\_and\_payment.eml

[Open the file](inputs/2026-04-14_Campbell_release_and_payment.eml) · email, 2 KB

```
From: Christine Campbell <ccampbell@tazewellpikedrug.com>
To: Helen Harris <hharris@thirdcreekkiosk.com>
Cc: Nadia Cook <ncook@thirdcreekkiosk.com>
Date: Tue, 14 Apr 2026 19:22:40 -0400
Subject: NightShelf - what I need before I sign

Helen,

You asked for my points in writing. I am pharmacist in charge, so what leaves that cabinet is on my license. These are the things I will look for when the diagrams come.

1. I want the card charged before any door opens. We used a courier drop box for part of 2024 and wrote off about $1,900 in copays from people who said they would settle later. I will not do that again.

2. At the same time I do not want a phone call from anyone who paid and went home without their medicine. If that happens once, my patients will stop using it.

3. Counselling. When I finish the call I put the counselling entry in from the ScriptLedger app on my phone, usually while the patient is still holding the handset. It should move on by itself when I have done that. Please do not make the patient start again.

4. On call. I am happy to be woken for a patient standing there without their medicine or for a bag nobody can account for. I am not happy to be woken because a computer is retrying something. If a receipt is late, that can wait for the morning.

5. If the money and the medicine disagree at the end of the night, I need to see which bay, which bag, what the door did and at what time. "Error" is of no use to me.

Andre and I will both be at the meeting on the 28th. He owns the store and will ask about the money. I will ask about the rest.

Christine

Christine Campbell, PharmD
Pharmacist in Charge, Tazewell Pike Drug
```

## Kiosk\_usability\_timings\_March2026.csv

[Open the file](inputs/Kiosk_usability_timings_March2026.csv) · CSV table, 3 KB

| session | date | bags | code\_entry\_s | dob\_entry\_s | order\_review\_s | counselling | counselling\_s | signature\_s | card\_attempts | card\_stage\_s | doors\_s | s19\_shown | s19\_ended\_session\_at | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U01 | 2026-03-16 | 1 | 20 | 14 | 13 | declined | 5 | 9 | 1 | 40 | 17 | 0 |   |   |
| U02 | 2026-03-16 | 1 | 17 | 20 | 12 | required | 412 | 14 | 1 | 32 | 26 | 0 |   |   |
| U03 | 2026-03-16 | 1 | 30 | 16 | 35 | declined | 8 | 30 | 1 | 42 | 30 | 1 | S-07 | uses screen magnifier; session ended by S-19, restarted by moderator (times are for the second run) |
| U04 | 2026-03-16 | 1 | 14 | 12 | 24 | declined | 5 | 23 | 0 | 0 | 29 | 0 |   | nothing to pay |
| U05 | 2026-03-16 | 1 | 30 | 10 | 23 | accepted | 288 | 13 | 1 | 19 | 17 | 0 |   |   |
| U06 | 2026-03-16 | 1 | 23 | 20 | 8 | none flagged | 0 | 13 | 1 | 35 | 25 | 1 |   |   |
| U07 | 2026-03-16 | 1 | 20 | 15 | 19 | declined | 5 | 25 | 2 | 92 | 23 | 0 |   |   |
| U08 | 2026-03-16 | 2 | 26 | 11 | 19 | required | 536 | 18 | 1 | 35 | 49 | 0 |   |   |
| U09 | 2026-03-16 | 1 | 37 | 24 | 24 | declined | 16 | 35 | 1 | 32 | 32 | 1 | S-10 | uses screen magnifier; session ended by S-19, restarted by moderator (times are for the second run) |
| U10 | 2026-03-17 | 1 | 23 | 10 | 9 | declined | 7 | 18 | 1 | 30 | 19 | 0 |   |   |
| U11 | 2026-03-17 | 3 | 21 | 20 | 8 | declined | 12 | 22 | 0 | 0 | 60 | 0 |   | nothing to pay |
| U12 | 2026-03-17 | 2 | 46 | 21 | 27 | required | 611 | 18 | 1 | 56 | 74 | 1 |   | hearing aids; asked for call to be repeated |
| U13 | 2026-03-17 | 1 | 14 | 9 | 18 | none flagged | 0 | 14 | 1 | 31 | 18 | 0 |   |   |
| U14 | 2026-03-17 | 1 | 26 | 18 | 20 | declined | 5 | 16 | 1 | 30 | 25 | 1 |   |   |
| U15 | 2026-03-17 | 1 | 28 | 15 | 20 | accepted | 231 | 26 | 1 | 38 | 18 | 0 |   |   |
| U16 | 2026-03-17 | 1 | 25 | 11 | 17 | declined | 10 | 24 | 2 | 99 | 26 | 0 |   |   |
| U17 | 2026-03-17 | 1 | 38 | 18 | 13 | none flagged | 0 | 22 | 1 | 64 | 40 | 1 | S-10 | arthritis in both hands; session ended by S-19, restarted by moderator (times are for the second run) |
| U18 | 2026-03-17 | 2 | 20 | 14 | 22 | none flagged | 0 | 13 | 0 | 0 | 40 | 0 |   | nothing to pay |
| U19 | 2026-03-18 | 1 | 24 | 19 | 24 | required | 374 | 10 | 1 | 28 | 15 | 0 |   |   |
| U20 | 2026-03-18 | 3 | 24 | 18 | 21 | declined | 9 | 17 | 3 | 263 | 64 | 0 |   |   |
| U21 | 2026-03-18 | 1 | 29 | 16 | 32 | declined | 10 | 16 | 1 | 46 | 30 | 1 | S-08 | reads slowly; first language Spanish; session ended by S-19, restarted by moderator (times are for the second run) |
| U22 | 2026-03-18 | 1 | 24 | 15 | 22 | accepted | 197 | 23 | 1 | 22 | 16 | 0 |   |   |
| U23 | 2026-03-18 | 1 | 21 | 13 | 20 | declined | 9 | 18 | 1 | 22 | 24 | 0 |   |   |
| U24 | 2026-03-18 | 2 | 28 | 18 | 14 | declined | 9 | 19 | 1 | 30 | 48 | 0 |   |   |
| U25 | 2026-03-18 | 2 | 19 | 15 | 8 | declined | 8 | 21 | 0 | 0 | 40 | 0 |   | nothing to pay |
| U26 | 2026-03-18 | 2 | 37 | 30 | 27 | declined | 14 | 42 | 1 | 30 | 75 | 1 |   | uses wheelchair |
| U27 | 2026-03-18 | 1 | 25 | 14 | 17 | required | 448 | 24 | 1 | 44 | 22 | 0 |   |   |
| U28 | 2026-03-19 | 1 | 25 | 16 | 19 | none flagged | 0 | 25 | 2 | 95 | 21 | 0 |   |   |
| U29 | 2026-03-19 | 1 | 23 | 19 | 22 | none flagged | 0 | 10 | 1 | 23 | 16 | 0 |   |   |
| U30 | 2026-03-19 | 1 | 43 | 22 | 21 | none flagged | 0 | 38 | 1 | 43 | 37 | 2 |   | tremor; typed code twice |
| U31 | 2026-03-19 | 1 | 21 | 9 | 23 | accepted | 305 | 17 | 1 | 30 | 15 | 0 |   |   |
| U32 | 2026-03-19 | 2 | 16 | 11 | 18 | declined | 10 | 20 | 1 | 30 | 45 | 0 |   |   |
| U33 | 2026-03-19 | 1 | 34 | 18 | 24 | none flagged | 0 | 37 | 1 | 64 | 43 | 1 | S-07 | low vision, held phone to screen; session ended by S-19, restarted by moderator (times are for the second run) |
| U34 | 2026-03-19 | 1 | 29 | 9 | 11 | none flagged | 0 | 9 | 3 | 227 | 25 | 0 |   |   |
| U35 | 2026-03-19 | 3 | 21 | 10 | 16 | required | 342 | 15 | 1 | 42 | 68 | 0 |   |   |
| U36 | 2026-03-19 | 2 | 24 | 9 | 14 | declined | 12 | 22 | 1 | 35 | 52 | 0 |   |   |

## LBC24\_bench\_log\_2026-03-23\_to\_25.csv

[Open the file](inputs/LBC24_bench_log_2026-03-23_to_25.csv) · CSV table, 93 KB

| timestamp | dir | frame | bay | txid | seq | detail |
|---|---|---|---|---|---|---|
| 2026-03-23 09:14:08.000 | TX | OPEN | 2 | 2A10 |   | C001 |
| 2026-03-23 09:14:08.048 | RX | ACK | 2 | 2A10 |   |   |
| 2026-03-23 09:14:08.681 | RX | DOOR\_OPEN | 2 | 2A10 | 1001 |   |
| 2026-03-23 09:14:08.721 | TX | EVT\_ACK | 2 |   | 1001 |   |
| 2026-03-23 09:14:21.450 | RX | DOOR\_CLOSED | 2 | 2A10 | 1002 |   |
| 2026-03-23 09:14:21.490 | TX | EVT\_ACK | 2 |   | 1002 |   |
| 2026-03-23 09:14:23.341 | RX | BAY\_CLEAR | 2 | 2A10 | 1003 |   |
| 2026-03-23 09:14:23.381 | TX | EVT\_ACK | 2 |   | 1003 |   |
| 2026-03-23 09:14:57.015 | TX | OPEN | 10 | 2A12 |   | C002 |
| 2026-03-23 09:14:57.037 | RX | ACK | 10 | 2A12 |   |   |
| 2026-03-23 09:14:57.432 | RX | DOOR\_OPEN | 10 | 2A12 | 1004 |   |
| 2026-03-23 09:14:57.472 | TX | EVT\_ACK | 10 |   | 1004 |   |
| 2026-03-23 09:15:02.291 | RX | DOOR\_CLOSED | 10 | 2A12 | 1005 |   |
| 2026-03-23 09:15:02.331 | TX | EVT\_ACK | 10 |   | 1005 |   |
| 2026-03-23 09:15:03.926 | RX | BAY\_CLEAR | 10 | 2A12 | 1006 |   |
| 2026-03-23 09:15:03.966 | TX | EVT\_ACK | 10 |   | 1006 |   |
| 2026-03-23 09:15:13.184 | TX | OPEN | 21 | 2A13 |   | C003 |
| 2026-03-23 09:15:13.221 | RX | ACK | 21 | 2A13 |   |   |
| 2026-03-23 09:15:13.696 | RX | DOOR\_OPEN | 21 | 2A13 | 1007 |   |
| 2026-03-23 09:15:13.736 | TX | EVT\_ACK | 21 |   | 1007 |   |
| 2026-03-23 09:15:20.864 | RX | DOOR\_CLOSED | 21 | 2A13 | 1008 |   |
| 2026-03-23 09:15:20.904 | TX | EVT\_ACK | 21 |   | 1008 |   |
| 2026-03-23 09:15:22.742 | RX | BAY\_CLEAR | 21 | 2A13 | 1009 |   |
| 2026-03-23 09:15:22.782 | TX | EVT\_ACK | 21 |   | 1009 |   |
| 2026-03-23 09:16:01.475 | TX | OPEN | 11 | 2A14 |   | C004 |
| 2026-03-23 09:16:01.532 | RX | ACK | 11 | 2A14 |   |   |
| 2026-03-23 09:16:02.466 | RX | DOOR\_OPEN | 11 | 2A14 | 1010 |   |
| 2026-03-23 09:16:02.506 | TX | EVT\_ACK | 11 |   | 1010 |   |
| 2026-03-23 09:16:12.852 | RX | DOOR\_CLOSED | 11 | 2A14 | 1011 |   |
| 2026-03-23 09:16:12.892 | TX | EVT\_ACK | 11 |   | 1011 |   |
| 2026-03-23 09:16:14.617 | RX | BAY\_CLEAR | 11 | 2A14 | 1012 |   |
| 2026-03-23 09:16:14.657 | TX | EVT\_ACK | 11 |   | 1012 |   |
| 2026-03-23 09:16:50.777 | TX | OPEN | 6 | 2A16 |   | C005 |
| 2026-03-23 09:16:50.811 | RX | ACK | 6 | 2A16 |   |   |
| 2026-03-23 09:16:51.590 | RX | DOOR\_OPEN | 6 | 2A16 | 1013 |   |
| 2026-03-23 09:16:51.630 | TX | EVT\_ACK | 6 |   | 1013 |   |
| 2026-03-23 09:17:01.873 | RX | DOOR\_CLOSED | 6 | 2A16 | 1014 |   |
| 2026-03-23 09:17:01.913 | TX | EVT\_ACK | 6 |   | 1014 |   |
| 2026-03-23 09:17:03.564 | RX | BAY\_CLEAR | 6 | 2A16 | 1015 |   |
| 2026-03-23 09:17:03.604 | TX | EVT\_ACK | 6 |   | 1015 |   |
| 2026-03-23 09:17:27.919 | TX | OPEN | 18 | 2A17 |   | C006 |
| 2026-03-23 09:17:27.986 | RX | ACK | 18 | 2A17 |   |   |
| 2026-03-23 09:17:28.998 | RX | DOOR\_OPEN | 18 | 2A17 | 1016 |   |
| 2026-03-23 09:17:29.038 | TX | EVT\_ACK | 18 |   | 1016 |   |
| 2026-03-23 09:17:44.546 | RX | DOOR\_CLOSED | 18 | 2A17 | 1017 |   |
| 2026-03-23 09:17:44.586 | TX | EVT\_ACK | 18 |   | 1017 |   |
| 2026-03-23 09:17:46.239 | RX | BAY\_CLEAR | 18 | 2A17 | 1018 |   |
| 2026-03-23 09:17:46.279 | TX | EVT\_ACK | 18 |   | 1018 |   |
| 2026-03-23 09:18:04.289 | TX | OPEN | 13 | 2A18 |   | C007 |
| 2026-03-23 09:18:04.324 | RX | ACK | 13 | 2A18 |   |   |
| 2026-03-23 09:18:04.771 | RX | DOOR\_OPEN | 13 | 2A18 | 1019 |   |
| 2026-03-23 09:18:04.811 | TX | EVT\_ACK | 13 |   | 1019 |   |
| 2026-03-23 09:18:23.134 | RX | DOOR\_CLOSED | 13 | 2A18 | 1020 |   |
| 2026-03-23 09:18:23.174 | TX | EVT\_ACK | 13 |   | 1020 |   |
| 2026-03-23 09:18:24.740 | RX | BAY\_OCCUPIED | 13 | 2A18 | 1021 |   |
| 2026-03-23 09:18:24.780 | TX | EVT\_ACK | 13 |   | 1021 |   |
| 2026-03-23 09:18:50.979 | TX | OPEN | 22 | 2A1A |   | C008 |
| 2026-03-23 09:18:50.999 | RX | ACK | 22 | 2A1A |   |   |
| 2026-03-23 09:18:51.915 | RX | DOOR\_OPEN | 22 | 2A1A | 1022 |   |

… (1,911 more rows in the original file)

## Ostrander\_LBC-24\_host\_protocol\_v2.3.pdf

[Open the file](inputs/Ostrander_LBC-24_host_protocol_v2.3.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Ostrander Controls   LBC-24 Locker Bank Controller   Host Protocol, firmware 2.3   Doc 60-1124-07
Page 1
LBC-24 Host Protocol
Firmware 2.3. Document 60-1124-07, issued November 2025. For use by the maker of the host
equipment.
1. The link
RS-485, half duplex, 57,600 baud, 8N1. One host, one controller. The controller never starts a
command. It answers host frames and raises events. Frames carry a CRC-16 and are dropped without
notice if the CRC is wrong. The host should allow 250 ms for an ACK or NAK and may then send the
frame again.
2. Host frames
Frame
Fields
Meaning
OPEN
bay, txid
Release the latch of one bay. txid is a 16-bit number chosen by
the host.
STATUS?
bay (0 for all)
Report door and bay state. May be sent at any time, also after a
power cycle.
EVT_ACK
seq
Event received.
HELLO
none
Returns model, firmware and the last event seq.
3. Controller answers
Frame
Fields
Meaning
ACK
txid
Frame accepted and queued. An ACK says nothing about the
latch or the door.
NAK 04
txid
Bay number out of range.
NAK 07
txid
A door in the bank is open, or another OPEN is in progress. One
bay is worked at a time.
NAK 09
txid
Supply voltage low.
STATUS
bay, door, bay state
door: OPEN or CLOSED. bay: CLEAR, OCCUPIED or UNREAD.
4. Latch sequence
On OPEN the controller pulses the latch. If the door sensor does not move it pulses again 4 seconds
later, and a third time at 8 seconds. The door is spring loaded and swings free when the latch lets go.
Pulses stop as soon as the door sensor moves.
If the door sensor has not moved 12 seconds after the OPEN, the controller gives up and raises
LATCH_FAIL. The bank is then free for another OPEN.
An OPEN with a txid already used in the last 120 seconds is answered ACK and is not carried out
again. An OPEN with a new txid is always a new request.

--- page 2 of 3 ---
Ostrander Controls   LBC-24 Locker Bank Controller   Host Protocol, firmware 2.3   Doc 60-1124-07
Page 2
host                          LBC-24
  | OPEN bay=07 txid=1F03       |
  |--------------------------->|
  | ACK txid=1F03               |   pulse 1 at 0 s
  |<---------------------------|   pulse 2 at 4 s  (if no movement)
  |                             |   pulse 3 at 8 s  (if no movement)
  | DOOR_OPEN bay=07 seq=0412   |
  |<---------------------------|
  | EVT_ACK seq=0412            |
  |--------------------------->|
5. Events
Event
Raised when
DOOR_OPEN
The door sensor moves after an OPEN, or a door is forced.
DOOR_CLOSED
The door sensor returns.
DOOR_AJAR
A door has been open for 45 seconds. Repeated every 60 seconds until the door is closed.
BAY_CLEAR
The bay is empty. Raised once, within 2 seconds of DOOR_CLOSED.
BAY_OCCUPIED
The bay is not empty. Raised once, within 2 seconds of DOOR_CLOSED.
LATCH_FAIL
See section 4.
Each event carries a sequence number. If no EVT_ACK arrives the event is sent again after 500 ms, up
to three times in all, and is then dropped. A repeat has the same sequence number as the first.
The bay sensor is an infrared curtain across the inside of the bay. It is switched off while the door is
open, and STATUS gives bay=UNREAD for that time.
6. Power
On power-up the controller sends nothing until it receives a frame. All latches stay locked. Event history
is not kept. STATUS? gives the state of every door and bay as found.
7. Refrigerated columns
Doors on refrigerated columns have a magnetic gasket. With a new gasket the first latch pulse may not
be enough to free the door. This is normal and does not shorten the life of the latch. A door left open
raises the column temperature by about 1 degree C a minute.
8. Electrical and environment
Item
Value
Supply
24 V DC, 6 A peak at latch pulse
Latch pulse
180 ms
Operating temperature
0 to 45 degrees C
Cable length, host to controller
Up to 30 m
Connector
5-way Phoenix, 3.81 mm

--- page 3 of 3 ---
Ostrander Controls   LBC-24 Locker Bank Controller   Host Protocol, firmware 2.3   Doc 60-1124-07
Page 3
9. Change record
Firmware
Date
Change
2.1
May 2024
First release of the 24-bay model.
2.2
Feb 2025
NAK 09 added. Ajar time raised from 30 to 45 seconds.
2.3
Nov 2025
Third latch pulse added. LATCH_FAIL moved from 8 to 12 seconds.
```

## TCK-PRD-014\_NightShelf\_pilot\_scope\_RevC.docx

[Open the file](inputs/TCK-PRD-014_NightShelf_pilot_scope_RevC.docx) · Word document, 41 KB

**NightShelf After-Hours Pickup**

Pilot scope and operating rules

Document TCK-PRD-014, Rev C, 2 April 2026. Prepared by Alan Valdez. Approved by Helen Harris.

#### 1. Purpose

NightShelf lets a pharmacy patient collect a filled prescription from a locker bank when the pharmacy is closed. The pilot is one unit in the front vestibule of Tazewell Pike Drug, 24 bays, going live on Monday 8 June 2026. This document sets out what the pilot does and the rules it runs under. It does not set out how the parts talk to one another in the course of a pickup. That belongs in the sequence diagrams.

#### 2. The parts

| **Part**           | **What it is**                                                                                                                             | **Connected to**                                                                                  |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| Kiosk              | Our touchscreen unit. 15.6 inch screen, speaker, pharmacy handset. Runs the Kiosk App. Keeps an encrypted drive that survives a power cut. | NightShelf Cloud, through the cellular router in the cabinet. Locker controller, by RS-485 cable. |
| Locker controller  | Ostrander LBC-24. Drives 24 latches and reads the door and bay sensors.                                                                    | Kiosk only.                                                                                       |
| NightShelf Cloud   | Our hosted service. Holds pickup codes, sessions, the event history and the Morning List.                                                  | Kiosk, ScriptLedger, Tillbridge, text message service.                                            |
| ScriptLedger       | The pharmacy's dispensing system. Holds the order, the amounts due and the sale record.                                                    | NightShelf Cloud only. It does not accept calls from the kiosk and it does not send us notices.   |
| Tillbridge gateway | Card payment service.                                                                                                                      | NightShelf Cloud, and its own card reader.                                                        |
| Card reader        | Tillbridge T3, mounted below the screen. It has no link to the Kiosk App.                                                                  | Tillbridge gateway, through the same cellular router.                                             |
| Handset            | Rings the on-call pharmacist's mobile over the phone network.                                                                              | Not part of the data path.                                                                        |

Site survey, 2 to 15 February 2026: the cellular router lost service nine times in fourteen days. Six were under 30 seconds. The longest was 11 minutes, at 19:42 on Saturday 14 February.

#### 3. Hours

| **Day**          | **Pharmacy staffed** | **NightShelf available**         |
|------------------|----------------------|----------------------------------|
| Monday to Friday | 08:30 to 18:00       | 18:00 to 08:30 next day          |
| Saturday         | 09:00 to 13:00       | From 13:00                       |
| Sunday           | Closed               | All day, through to 08:30 Monday |

One pharmacist is on call whenever NightShelf is available, on a rota kept by Christine Campbell. The on-call pharmacist works from a phone and is normally not on site.

#### 4. Operating rules

##### 4.1 Finding the order

| **No.** | **Rule**                                                                                                                                                                                                            |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-01    | Before closing, staff load each filled order into bays and mark it loaded. The patient is then sent a text message with a six-digit pickup code. Loading is a separate piece of work and is outside these diagrams. |
| R-02    | The patient enters the pickup code and the date of birth. Both must match the order.                                                                                                                                |
| R-03    | Three failed tries on a code lock it until the pharmacy next opens.                                                                                                                                                 |
| R-04    | An order has one to three bags. Each bag has its own bay and its own amount due.                                                                                                                                    |
| R-05    | If nobody touches the screen for 45 seconds the kiosk shows S-19. If there is no answer in 10 seconds the session ends and the screen returns to S-01.                                                              |

##### 4.2 Before release

| **No.** | **Rule**                                                                                                                                                                                                                                 |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-06    | Each order arrives from ScriptLedger with a counselling mark: none, offer or required.                                                                                                                                                   |
| R-07    | Required: nothing is released until the pharmacist has spoken with the patient and has recorded the counselling in ScriptLedger. Offer: the patient is asked, and the answer is recorded. A patient who says yes is treated as required. |
| R-08    | Counselling is by handset with the on-call pharmacist. No limit is set on the length of the call.                                                                                                                                        |
| R-09    | The patient signs on screen before any bay is opened.                                                                                                                                                                                    |
| R-10    | No order with an amount due is released without an approved card payment for the full amount due.                                                                                                                                        |
| R-11    | A patient may try up to three card payments in a session.                                                                                                                                                                                |
| R-12    | Orders with nothing to pay go through without the card reader. About one in five of the pharmacy's orders is like this. Everything else applies to them.                                                                                 |

##### 4.3 Release

| **No.** | **Rule**                                                                                                                                          |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| R-13    | The kiosk opens a bay only on a release instruction from NightShelf Cloud. A release instruction names one session, one bay and a release number. |
| R-14    | Bays 21 to 24 are refrigerated. Where an order has a cold bag, it is the last one opened.                                                         |
| R-15    | A patient who closes a door with the bag still inside is told so and is offered one more opening of that bay.                                     |
| R-16    | If a bay does not open, the patient is told and pointed to the handset. Any other bags in the order are still released.                           |
| R-17    | No patient pays for a bag that the patient did not receive.                                                                                       |
| R-18    | A power cut or a lost connection must not leave the pharmacy without a record of a bay that was opened.                                           |

##### 4.4 Afterwards

| **No.** | **Rule**                                                                                                                                                                                                                                                                     |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-19    | Every pickup is recorded in ScriptLedger, bag by bag: sold, or held at the pharmacy.                                                                                                                                                                                         |
| R-20    | The patient receives a text message receipt showing the amount collected.                                                                                                                                                                                                    |
| R-21    | NightShelf Cloud pages the on-call pharmacist by text message when a patient is at the kiosk without medicine the patient came for, or when medicine cannot be accounted for. Anything else goes on the Morning List, which staff work through when the pharmacy next opens. |
| R-22    | The on-call pharmacist can settle an open pickup from the NightShelf console on a phone, by stating for each bay whether the bag was taken.                                                                                                                                  |

#### 5. Screens

Screens S-01 to S-21 are shown in TCK-UX-031, Screen inventory. The inventory was drawn for the November demonstration and has been tested with patients, but it has not been reconciled with this revision of the rules.

#### 6. Sample orders

These five orders are loaded in the ScriptLedger sandbox and on the bench unit. Bags are listed in the order ScriptLedger returns them.

| **Order**    | **Counselling** | **Bag** | **Bay**   | **Amount due** |
|--------------|-----------------|---------|-----------|----------------|
| A (NS-20411) | none            | 1 of 1  | 04        | \$12.50        |
| B (NS-20418) | offer           | 1 of 1  | 16        | \$0.00         |
| C (NS-20422) | offer           | 1 of 3  | 22 (cold) | \$35.00        |
|              |                 | 2 of 3  | 07        | \$10.00        |
|              |                 | 3 of 3  | 11        | \$4.15         |
| D (NS-20427) | required        | 1 of 2  | 09        | \$0.00         |
|              |                 | 2 of 2  | 18        | \$62.80        |
| E (NS-20430) | none            | 1 of 1  | 23 (cold) | \$47.00        |

#### 7. Not in the pilot

Controlled substances, pickups by a third party without the code, cash, over-the-counter items, refunds at the kiosk, and card payment at the time the text message is sent.

#### 8. Revision history

| **Rev** | **Date**    | **Change**                                                                                           |
|---------|-------------|------------------------------------------------------------------------------------------------------|
| A       | 12 Jan 2026 | First issue, from the November 2025 demonstration.                                                   |
| B       | 27 Feb 2026 | Site survey results added. Orders of more than one bag added (R-04, R-14, R-16).                     |
| C       | 2 Apr 2026  | Counselling rules agreed with Christine Campbell. R-15, R-21 and R-22 added. Sample orders replaced. |

## TCK-UX-031\_screen\_inventory.pdf

[Open the file](inputs/TCK-UX-031_screen_inventory.pdf) · PDF, 13 KB

```
--- page 1 of 3 ---
NightShelf screen inventory
TCK-UX-031, 14 November 2025. Wireframes at kiosk proportions, 1920 x 1080.
Third Creek Kiosk Company
Sheet 1 of 3
S-01
Start
NightShelf   Tazewell Pike Drug
English | Español
Pick up your prescription
Tazewell Pike Drug is closed. You can collect a filled
prescription here.
Start
S-02
Pickup code
NightShelf   Tazewell Pike Drug
English | Español
Enter your 6-digit code
The code is in the text message
we sent you.
1
2
3
4
5
6
7
8
9
C
0
<
Next
S-03
Code not found
NightShelf   Tazewell Pike Drug
English | Español
We can't find an order with that code
Check the text message and try again.
Try again
S-04
Date of birth
NightShelf   Tazewell Pike Drug
English | Español
Enter your date of
birth
Month, day and year.
1
2
3
4
5
6
7
8
9
C
0
<
Next
S-05
Date of birth wrong
NightShelf   Tazewell Pike Drug
English | Español
That date of birth does not match this
order
Try again.
Try again
S-06
Code locked
NightShelf   Tazewell Pike Drug
English | Español
Too many tries
Please come back when the pharmacy is open.
Finish
S-07
Your order
NightShelf   Tazewell Pike Drug
English | Español
Hello, Maria
3 bags ready. Amount due $49.15
Cancel
Continue
S-08
Counselling offer
NightShelf   Tazewell Pike Drug
English | Español
Would you like to talk with a
pharmacist?
You can ask about your medicine now, by phone.
No, thank you
Yes
S-09
Counselling call
NightShelf   Tazewell Pike Drug
English | Español
Pick up the handset
We are calling the on-call pharmacist.
Cancel

--- page 2 of 3 ---
NightShelf screen inventory
TCK-UX-031, 14 November 2025. Wireframes at kiosk proportions, 1920 x 1080.
Third Creek Kiosk Company
Sheet 2 of 3
S-10
Signature
NightShelf   Tazewell Pike Drug
English | Español
Sign for your order
Use your finger or the stylus.
X
Clear
Done
S-11
Card payment
NightShelf   Tazewell Pike Drug
English | Español
Amount due $49.15
Follow the steps on the card reader below.
Cancel
S-12
Payment complete
NightShelf   Tazewell Pike Drug
English | Español
Payment complete
$49.15 has been charged to your card.
S-13
Card declined
NightShelf   Tazewell Pike Drug
English | Español
Your card was declined
You can try again or use another card.
Cancel
Try again
S-14
Bay open
NightShelf   Tazewell Pike Drug
English | Español
Bay 07 is open
Take your bag and close the
door. Bag 1 of 3.
S-15
Close the door
NightShelf   Tazewell Pike Drug
English | Español
Please close the door
of bay 07
S-16
Bay did not open
NightShelf   Tazewell Pike Drug
English | Español
Bay 07 did not open
Pick up the handset to talk with a pharmacist.
Finish
S-17
All done
NightShelf   Tazewell Pike Drug
English | Español
All done
You have everything. We will text you a receipt.
Finish
S-18
Canceled
NightShelf   Tazewell Pike Drug
English | Español
Your pickup is canceled
You have not been charged.
Finish

--- page 3 of 3 ---
NightShelf screen inventory
TCK-UX-031, 14 November 2025. Wireframes at kiosk proportions, 1920 x 1080.
Third Creek Kiosk Company
Sheet 3 of 3
S-19
More time
NightShelf   Tazewell Pike Drug
English | Español
Do you need more time?
This session will end in 10 seconds.
Yes, keep going
S-20
Not available
NightShelf   Tazewell Pike Drug
English | Español
This order is not available tonight
Please call the pharmacy on 865-555-0148 when it is
open.
Finish
S-21
Out of service
NightShelf   Tazewell Pike Drug
English | Español
Out of service
Please come back later.
```

## Tillbridge\_terminal\_payments\_guide.pdf

[Open the file](inputs/Tillbridge_terminal_payments_guide.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Tillbridge Payments   Terminal Payments Integration Guide   API version 2026-02
Page 1
Terminal Payments Integration Guide
API version 2026-02. For partners who take card payments on a Tillbridge T3 reader that is controlled from a
server.
1. How a terminal payment works
Your server creates a payment and names a reader. The gateway wakes the reader, the cardholder presents a card,
and the gateway obtains an answer from the card issuer. The create call returns at once. The result comes later.
Your secret key belongs on your server only.
2. Create
POST /v2/terminal-payments
Authorization: Bearer sk_...
Idempotency-Key: <your key, up to 64 characters>
{ "reader": "T3-0442", "amount": 1250, "currency": "usd",
  "capture": "automatic",            // or "manual"
  "reference": "your reference",
  "description": "optional text" }
202 Accepted
{ "id": "tp_5d0a77", "status": "waiting_for_card" }
Amounts are in cents and must be at least 50. A second create with the same Idempotency-Key within 24 hours
returns the first payment. A reader works on one payment at a time, and a create sent to a busy reader returns 409
reader_busy.
Field
Use
capture
automatic: the money is taken when the issuer approves. manual: the issuer approves and holds the
amount, and you capture later. The default is automatic.
reference
Your own reference, up to 40 characters. Shown in the dashboard and in exports.
description
Up to 120 characters. Printed on reader receipts, shown to the cardholder on e-receipts and in the
dashboard, and included in the settlement files sent to your bank.

--- page 2 of 3 ---
Tillbridge Payments   Terminal Payments Integration Guide   API version 2026-02
Page 2
3. Status
Status
Meaning
waiting_for_card
The reader is asking for a card. This lasts up to 90 seconds.
processing
A card has been presented. Normally 2 to 5 seconds, and up to 20 seconds.
authorized
Approved and held. Manual capture only.
captured
The money has been taken.
declined
The issuer said no. Final. A further try is a new payment.
expired
No card was presented in 90 seconds. Final.
canceled
Canceled before a card was presented. Final.
voided
An authorization was given up. Final. The hold on the cardholder's account is lifted, normally
within minutes.
lapsed
An authorization was neither captured nor voided in time. Final.
GET /v2/terminal-payments/{id} gives the current status at any time. GET /v2/terminal-payments?reference=
finds a payment by your reference.
4. Cancel
POST /v2/terminal-payments/{id}/cancel
200  { "status": "canceled" }
409  { "error": "card_presented", "status": "processing" }
A cancel takes effect only while the status is waiting_for_card. After a card has been presented the payment runs
on to its normal outcome.
5. Capture and void
POST /v2/terminal-payments/{id}/capture     { "amount": 1250 }
POST /v2/terminal-payments/{id}/void
An authorization can be captured once. The amount may be less than the amount authorized, and any remainder is
let go at that time. It cannot be more. Both calls take an Idempotency-Key. An authorization that has not been
captured can be voided. A captured payment cannot be voided. It can be refunded, and a refund reaches the
cardholder in 3 to 5 business days.
The time allowed between approval and capture is set on the merchant profile.
6. Webhooks
The gateway posts an event to your server each time a status changes. Events are: payment.authorized,
payment.captured, payment.declined, payment.expired, payment.canceled, payment.voided, payment.lapsed.
POST https://your-server/hooks
Tillbridge-Signature: t=1775062811,v1=9c1f...
{ "event_id": "ev_88d1", "type": "payment.authorized",
  "payment": { "id": "tp_5d0a77", "reference": "...", "amount": 1250,
               "status": "authorized", "approved_at": "2026-04-01T17:00:11Z" } }

--- page 3 of 3 ---
Tillbridge Payments   Terminal Payments Integration Guide   API version 2026-02
Page 3
Answer with a 2xx within 10 seconds. If you do not, the event is sent again at growing intervals for 24 hours. An
event may be delivered more than once. Events may arrive out of order. In March 2026 half of all events were
delivered within 1.6 seconds and 99 in 100 within 11 seconds.
7. The reader
The T3 shows its own messages: Present card, Processing, Approved, Declined. They cannot be changed. The
reader needs a connection to the gateway throughout. It does not store payments to send later. If the connection
drops after a card has been presented, the issuer may have approved the payment even though the reader shows
No connection.
8. Errors
Code
Error
Meaning
400
amount_too_small
Below 50 cents.
404
not_found
No such payment.
409
reader_busy
The reader has a payment in progress.
409
card_presented
See section 4.
409
already_captured
The payment has been captured.
409
not_authorized
Capture or void sent before approval, or after a final status.
5xx
server_error
Repeat with the same Idempotency-Key.
9. Test cards
Test card
Behavior
TB-01
Approved
TB-02
Declined
TB-07
Approved after 18 seconds in processing
TB-09
Approved, webhook held back for 60 seconds
```

## nightshelf\_happy\_path\_v0.4.png

[Open the file](inputs/nightshelf_happy_path_v0.4.png) · picture, 105 KB

Picture, 1045 x 1151 pixels (105 KB).

## nightshelf\_happy\_path\_v0.4.puml

[Open the file](inputs/nightshelf_happy_path_v0.4.puml) · PUML file, 1 KB

```
@startuml
' NightShelf pickup, happy path, v0.4
' drawn for the November 2025 demonstration - A. Valdez - 2025-11-06
title NightShelf pickup - happy path (v0.4)
actor Patient
participant "Kiosk App" as K
participant "NightShelf Cloud" as C
participant "ScriptLedger" as S
participant "Tillbridge" as T
participant "LBC-24" as L

Patient -> K : code, DOB
K -> C : find order
C -> S : GET /pickups
S --> C : order
C -> S : POST /checkout-lock
S --> C : lock token
C --> K : order, bags, drug names, amount
K -> Patient : S-07 order
Patient -> K : sign (S-10)
K -> C : pay
C -> T : create payment, capture=automatic,\ndescription="Rx + drug name"
T --> C : captured
C --> K : paid
K -> Patient : S-12 Payment complete
C -> S : POST /sale
S --> C : ok
C --> K : open bay
K -> L : OPEN bay
L --> K : ACK
K -> Patient : S-14 Bay is open
note over K,L : if no DOOR_OPEN in 5 s, refund and show S-16
Patient -> K : takes bag
K -> Patient : S-17 All done
@enduml
```

## scriptledger\_partner\_api\_v3.4.1.json

[Open the file](inputs/scriptledger_partner_api_v3.4.1.json) · JSON data, 13 KB

```
{
  "openapi": "3.0.3",
  "info": {
    "title": "ScriptLedger Partner API",
    "version": "3.4.1",
    "x-issued": "2026-03-30",
    "contact": {
      "name": "Darnell Diaz, Partner Integrations",
      "email": "ddiaz@scriptledger.com"
    },
    "description": "Server-to-server API for approved partners. Calls are accepted only from the partner's registered addresses. ScriptLedger does not push events to partners. Partners who need to follow an order should read it no more often than once every 5 seconds.\n\nDaily maintenance runs from 02:00 to 02:20 Eastern. All calls return 503 during that time.\n\nThe return-to-stock job runs at 01:30 Eastern. Orders that have been in will-call for more than 10 days are reversed with the payer and leave will-call."
  },
  "servers": [
    {
      "url": "https://sandbox.scriptledger.com/partner/v3",
      "description": "Sandbox"
    },
    {
      "url": "https://api.scriptledger.com/partner/v3",
      "description": "Production"
    }
  ],
  "paths": {
    "/pickups": {
      "get": {
        "operationId": "findPickup",
        "summary": "Find a will-call order by pickup code and date of birth",
        "parameters": [
          {
            "name": "code",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string",
              "pattern": "^[0-9]{6}$"
            }
          },
          {
            "name": "dob",
            "in": "query",
            "required": true,
            "schema": {
              "type": "string",
              "format": "date"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Code and date of birth match",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Order"
                }
              }
            }
          },
          "404": {
            "description": "code_unknown. No will-call order has this code."
          },
          "422": {
            "description": "dob_mismatch. The code exists and the date of birth does not match."
          },
          "503": {
            "description": "maintenance"
          }
        }
      }
    },
    "/orders/{order_id}": {
      "get": {
        "operationId": "getOrder",
        "summary": "Read an order",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Order",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Order"
                }
              }
            }
          },
          "404": {
            "description": "not_found"
          },
          "503": {
            "description": "maintenance"
          }
        }
      }
    },
    "/orders/{order_id}/checkout-lock": {
      "post": {
        "operationId": "lockOrder",
        "summary": "Lock an order for checkout",
        "description": "Holds the order still while it is being paid for and handed over. The lock lasts 240 seconds. While it is in force every change to the order is refused with 423, including edits, counselling entries made from the ScriptLedger desktop or mobile app, and return to stock. An order can be locked again after a lock has been released or has run out.",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          }
        ],
        "responses": {
          "201": {
            "description": "Locked",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Lock"
                }
              }
            }
          },
          "409": {
            "description": "order_changed. The order is no longer ready in will-call."
          },
          "423": {
            "description": "already_locked"
          },
          "503": {
            "description": "maintenance"
          }
        }
      },
      "put": {
        "operationId": "renewLock",
        "summary": "Renew a lock that is still in force",
        "description": "Sets the expiry to 240 seconds from the time of the renewal. A lock can be renewed once.",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          },
          {
            "name": "X-Lock-Token",
            "in": "header",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "200": {
            "description": "Renewed",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Lock"
                }
              }
            }
          },
          "409": {
            "description": "renewal_used"
          },
          "410": {
            "description": "lock_expired"
          },
          "503": {
            "description": "maintenance"
          }
        }
      },
      "delete": {
        "operationId": "unlockOrder",
        "summary": "Release a lock",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          },
          {
            "name": "X-Lock-Token",
            "in": "header",
            "required": true,
            "schema": {
              "type": "string"
            }
          }
        ],
        "responses": {
          "204": {
            "description": "Released"
          },
          "410": {
            "description": "lock_expired"
          },
          "503": {
            "description": "maintenance"
          }
        }
      }
    },
    "/orders/{order_id}/counselling": {
      "post": {
        "operationId": "recordCounselling",
        "summary": "Record the outcome of counselling",
        "description": "Partners may record declined. Completed may be recorded only by a pharmacist signed in to ScriptLedger desktop or mobile.",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "type": "object",
                "required": [
                  "result",
                  "recorded_at"
                ],
                "properties": {
                  "result": {
                    "type": "string",
                    "enum": [
                      "declined",
                      "completed"
                    ]
                  },
                  "recorded_at": {
                    "type": "string",
                    "format": "date-time"
                  }
                }
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Recorded"
          },
          "403": {
            "description": "pharmacist_only"
          },
          "423": {
            "description": "order_locked"
          },
          "503": {
            "description": "maintenance"
          }
        }
      }
    },
    "/orders/{order_id}/sale": {
      "post": {
        "operationId": "postSale",
        "summary": "Record the sale of an order",
        "description": "One sale is accepted for each order. The sale lists every bag, each as sold or held. Held bags stay in will-call under a new order number. amount_collected must equal the sum of amount_due for the bags marked sold.\n\nSend the lock token while the lock is in force. If the lock has run out, send release_ref in its place. The sale is then accepted as a late sale and is listed for the pharmacist to review.\n\nA repeat of a sale with the same client_ref returns the first result and does not post again.",
        "parameters": [
          {
            "name": "order_id",
            "in": "path",
            "required": true,
            "schema": {
              "type": "string",
              "example": "NS-20422"
            }
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/Sale"
              },
              "example": {
                "client_ref": "ns-sess-8f21c0",
                "lock_token": "lk_7Qe2",
                "signature_ref": "sig_01HV9",
                "payment_id": "tp_5d0a77",
                "amount_collected": 12.5,
                "lines": [
                  {
                    "bag_id": "NS-20411-1",
                    "outcome": "sold"
                  }
                ]
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Posted. The lock is released."
          },
          "202": {
            "description": "Posted as a late sale. Listed for review."
          },
          "409": {
            "description": "already_sold"
          },
          "410": {
            "description": "lock_expired, and no release_ref given"
          },
          "422": {
            "description": "amount_mismatch"
          },
          "503": {
            "description": "maintenance"
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "Order": {
        "type": "object",
        "properties": {
          "order_id": {
            "type": "string"
          },
          "status": {
            "type": "string",
            "enum": [
              "in_will_call",
              "locked",
              "sold",
              "returned_to_stock",
              "on_hold"
            ]
          },
          "patient_first_name": {
            "type": "string"
          },
          "patient_phone": {
            "type": "string"
          },
          "counselling": {
            "type": "string",
            "enum": [
              "none",
              "offer",
              "required",
              "declined",
              "completed"
            ]
          },
          "amount_due": {
            "type": "number",
            "description": "Sum over bags"
          },
          "bags": {
            "type": "array",
            "minItems": 1,
            "maxItems": 3,
            "items": {
              "$ref": "#/components/schemas/Bag"
            }
          }
        }
      },
      "Bag": {
        "type": "object",
        "properties": {
          "bag_id": {
            "type": "string"
          },
          "rx_numbers": {
            "type": "array",
            "items": {
              "type": "string"
            }
          },
          "drug_names": {
            "type": "array",
            "items": {
              "type": "string"
            }
          },
          "storage": {
            "type": "string",
            "enum": [
              "room",
              "refrigerated"
            ]
          },
          "amount_due": {
            "type": "number"
          }
        }
      },
      "Lock": {
        "type": "object",

… (the rest is in the original file)
```
