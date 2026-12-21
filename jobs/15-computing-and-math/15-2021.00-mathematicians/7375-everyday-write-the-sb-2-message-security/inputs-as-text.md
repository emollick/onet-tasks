# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AM20\_module\_reference\_extract.pdf

[Open the file](inputs/AM20_module_reference_extract.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
AM-20 Programmer's Reference 3.1, extract   Tessera Vault Semiconductor
Page 1
AM-20 Security Module
Extract from the Programmer's Reference, issue 3.1, January 2026: sections 2, 4, 5 and 7. Tessera Vault
Semiconductor. The same part is fitted in the SB-2 terminal and the SB-2 console.
2. Status
The AM-20 is validated to FIPS 140-3 at overall Level 2 and level 3 for physical security. All services in this
extract are available in the approved mode of operation.
4. Cryptographic services
Service
Standard
Options
Notes
AES-CTR,
AES-CBC
FIPS 197, SP
800-38A
256-bit keys
No authentication
AES-CMAC
SP 800-38B
256-bit keys, tag 4 to 16 bytes
Authentication only
AES-CCM
SP 800-38C
256-bit keys; nonce 7 to 13 bytes; tag 4,
6, 8, 10, 12, 14 or 16 bytes; associated
data up to 64 bytes
Formatting and counter blocks as
SP 800-38C Appendix A. On a bad
tag the module returns an error
and no plaintext.
AES-GCM
SP 800-38D
256-bit keys; IV 12 bytes; tag 12 to 16
bytes; associated data up to 64 bytes
Same behaviour on a bad tag
AES-KW
SP 800-38F
256-bit wrapping key; wraps one 256-bit
key into 40 bytes
UNWRAP places the key straight
into a slot
KDF
SP 800-108, counter
mode
PRF is CMAC-AES-256 or
HMAC-SHA-256. 32-bit counter, output
up to 64 bytes
PRF input is [i] || Label || 0x00 ||
Context || [L], with i and L (in bits)
as 32-bit big-endian numbers
RNG
SP 800-90A/B/C
CTR_DRBG AES-256
Can generate a key directly into a
slot
A CCM or GCM call on 208 bytes takes 0.9 ms. A KDF or KW call takes less than 0.5 ms.
5. Key slots
There are 8 slots, each holding one 256-bit key. Slots keep their contents without power. When a key is placed
in a slot the slot is given one use, and any other service that names the slot is refused. The uses are:
Use
Services allowed
DATA
CTR, CBC, CCM, GCM
MAC
CMAC
WRAP
KW wrap and unwrap
DERIVE
KDF
A key can enter a slot from the RNG, from a KDF output, from UNWRAP, or through the fill port. Keys never
appear on the processor bus in clear. A key can leave its slot in two ways: wrapped with AES-KW under a key in
a WRAP slot, or through the fill port to another AM-20 while a key officer is logged in with both units on the
cable. ERASE clears a slot. Loading a key into an occupied slot replaces the old key in one step.
Plaintext and ciphertext of the DATA services do cross the processor bus.

--- page 2 of 2 ---
AM-20 Programmer's Reference 3.1, extract   Tessera Vault Semiconductor
Page 2
7. Non-volatile counters
The AM-20 has four 32-bit counters that only go up. They start at 0 and cannot be set back or cleared, including
by ERASE or a firmware update.
Command
Action
CTR_READ(n)
Returns the value of counter n
CTR_ADVANCE(n, k)
Adds k (1 to 65,535) to counter n, stores it and returns the new value. Refused if it would
pass 232 - 1.
An advance is complete when the command returns, which takes 8 ms. If power fails during the command, the
counter holds either the old or the new value. Each counter is rated for 100,000 advances, whatever the size of
k.
End of extract.
```

## SB2\_air\_interface\_revD.pdf

[Open the file](inputs/SB2_air_interface_revD.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PG-2025-031 Rev D   Pryor Gap Radio Works LLC
Page 1
SB-2 Switchback Terminal
Air Interface Description
Document PG-2025-031, Revision D, 22 April 2026. Prepared by Abigail Jensen, Pryor Gap Radio Works LLC,
Billings, Montana.
1. Channel
Each home net has one 12.5 kHz VHF channel, and the regional mutual-aid net has another. Bit rate on air is
9,600 bit/s. Time is cut into slots of 80 ms, so a channel carries 12.5 slots per second and no more. Slot timing
comes from GPS. A frame starts on a slot edge and takes 1, 3 or 5 slots.
2. Frame sizes
The information field has three fixed sizes. The size is signalled by the sync word, so the receiver knows it
before it decodes anything. The link header, information field and checksum are coded at rate 1/2. Sync and
training add 96 bits, uncoded.
Size
Link header
(bytes)
Information
field (bytes)
Checksum
(bytes)
Bits on air
Time on air
Slots
Slot time
S
6
32
2
736
76.7 ms
1
80 ms
M
6
112
2
2,016
210.0 ms
3
240 ms
L
6
208
2
3,552
370.0 ms
5
400 ms
The information field is always sent full length. In the pilot release (protocol version 1) the message body sits at
the front of it, in clear, and the rest is filled with 0x00. Nothing in the 6-byte link header or the 2-byte checksum is
spare. Anything added for security has to come out of the information field.
3. Link header
All multi-byte numbers in the air interface are big-endian.
Byte
Field
Use
0, high 4 bits
Protocol version
1 = pilot, clear. 2 = production, protected.
0, low 4 bits
Hop count
Set to 3 by the sender. Each repeater subtracts 1 before it sends the frame
on, and drops a frame that arrives with 0.
1
Net ID
1 to 6 for the home nets, 7 for the regional net.
2-3
Source ID
Unit that created the message. IDs are unique across all nets and stay with
one unit for life; a replacement terminal or console gets a new ID. Consoles
are 0xF0nn.
4-5
Destination ID
A single unit, or 0xFFFF for everyone on the net.
The checksum (CRC-16) covers the link header and information field. Repeaters work on the link header only:
they change the hop count, recompute the checksum and pass the information field through as received. They
hold no keys.
4. Message bodies
Byte 0 of every body is the type code and bytes 1-4 are the time of creation as an unsigned Unix time (UTC).
Latitude and longitude are signed 32-bit, in units of 10-7 degree. Text is ASCII with a one-byte length in front of
it. Length in the table is the longest body of that type; types without text are always that length.

--- page 2 of 2 ---
PG-2025-031 Rev D   Pryor Gap Radio Works LLC
Page 2
Code
Short
name
Message
Body after type and time
Length
Frame
0x01
POS
Position report
lat 4, lon 4, altitude m 2, speed mph 1,
heading/2 1, unit status 1, battery and fix 1
19
S
0x02
STA
Status change
status 1, incident no. 4
10
S
0x03
EMG
Emergency button
lat 4, lon 4, kind 1, people 1
15
S
0x04
ACK
Acknowledgement
source acknowledged 2, type 1, time 4
12
S
0x05
ASG
Incident assignment
incident no. 4, priority 1, lat 4, lon 4, text length
1, text up to 60
79
M
0x06
QRY
Plate or person
query
kind 1, state 2, text length 1, text up to 40
49
M
0x07
RTN
Query return
incident no. 4, text length 1, text up to 160
170
L
0x08
TXS
Short text
text length 1, text up to 90
96
M
0x09
TXL
Long text
text length 1, text up to 160
166
L
0x20-0x2F
-
Reserved for
security and key
messages
to be defined
-
-
ACK is sent for STA, EMG, ASG, TXS and TXL when they go to a single unit. Anyone on the net can hear, and
needs to read, any message on the net: deputies follow each other's positions and traffic on the map screen. An
operator types a text once and the terminal picks TXS or TXL by its length.
5. Reporting intervals
Position reports go out every 60 s when moving, every 10 minutes when parked and every 5 s in pursuit mode.
A message that gets no acknowledgement is tried twice more with a fresh creation time, at intervals of 10 s or
longer.
6. Repeaters
A net has up to three hilltop repeaters, all on the one channel. A receiver can hear the same frame up to four
times. A repeater that finds the channel busy stores a frame for up to 90 s and then drops it, so frames from one
unit can arrive late and out of order.
7. Time
A terminal does not enable its transmitter or its map screen after power-up until it has GPS time. Consoles take
time from the GPS antenna on the dispatch roof. Any two units agree to within 1 s.
8. Receiver memory
The application processor has 64 kB of RAM free for message handling in the terminal and considerably more in
the console. The RAM is lost at power-off. The only non-volatile store that may be written in normal running is
the one in the security module (see the AM-20 reference).
Rev
Date
Change
B
2025-11-14
Frame sizes fixed after range tests
C
2026-02-20
Issued for pilot
D
2026-04-22
TXS/TXL split; net ID 7 added; codes 0x20-0x2F reserved
```

## SB2\_fleet\_and\_pilot\_traffic.xlsx

[Open the file](inputs/SB2_fleet_and_pilot_traffic.xlsx) · Excel workbook, 48 KB

**Sheet: Fleet plan**

| Middle Yellowstone Sheriffs' Data Net - fleet plan for production terminals |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Planned counts for roll-out from October 2026. Lost/stolen column is the voice portable fleet, from the property rooms' lists. |   |   |   |   |   |   |   |
| Net ID | Net | Terminals | Consoles | Terminal source IDs | Console source IDs | Portables lost or stolen, 2021-2025 | Remarks |
| 1 | Yellowstone Valley | 164 | 3 | 0x0101 - 0x01A4 | 0xF011 - 0xF013 | 9 | Third console is the backup dispatch room; only one dispatches at a time |
| 2 | Pryor | 41 | 1 | 0x0201 - 0x0229 | 0xF021 | 4 |   |
| 3 | Bull Mountains | 38 | 1 | 0x0301 - 0x0326 | 0xF031 | 3 |   |
| 4 | Clarks Fork | 26 | 1 | 0x0401 - 0x041A | 0xF041 | 2 | Pilot net, clear traffic, since March 2026 |
| 5 | Upper Stillwater | 34 | 1 | 0x0501 - 0x0522 | 0xF051 | 3 |   |
| 6 | Boulder River | 22 | 1 | 0x0601 - 0x0616 | 0xF061 | 2 | Includes 4 search-and-rescue packs |
| 7 | Regional (mutual aid) |   |   | all of the above | all of the above |   | Carried by every terminal and console in addition to its home net |
|   | Total | 325 | 8 |   |   | 23 |   |

**Sheet: Pilot May 2026**

| Date | Source ID | Kind | POS | STA | EMG | ACK | ASG | QRY | RTN | TXS | TXL | Total sent | Restarts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-01 | 0x0401 | patrol | 535 | 28 | 0 | 16 | 0 | 6 | 0 | 3 | 3 | 591 | 1 |
| 2026-05-01 | 0x0402 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0403 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0404 | patrol | 381 | 39 | 0 | 14 | 0 | 5 | 0 | 4 | 1 | 444 | 1 |
| 2026-05-01 | 0x0405 | patrol | 404 | 38 | 0 | 18 | 0 | 16 | 0 | 3 | 3 | 482 | 1 |
| 2026-05-01 | 0x0406 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0407 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0408 | patrol | 466 | 21 | 0 | 13 | 0 | 10 | 0 | 5 | 2 | 517 | 2 |
| 2026-05-01 | 0x0409 | patrol | 393 | 25 | 0 | 13 | 0 | 11 | 0 | 1 | 3 | 446 | 4 |
| 2026-05-01 | 0x040A | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x040B | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x040C | patrol | 345 | 20 | 0 | 7 | 0 | 18 | 0 | 1 | 1 | 392 | 1 |
| 2026-05-01 | 0x040D | patrol | 467 | 34 | 0 | 17 | 0 | 3 | 0 | 1 | 3 | 525 | 1 |
| 2026-05-01 | 0x040E | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x040F | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0410 | patrol | 598 | 22 | 0 | 15 | 0 | 10 | 0 | 1 | 0 | 646 | 2 |
| 2026-05-01 | 0x0411 | patrol | 496 | 36 | 0 | 7 | 0 | 3 | 0 | 5 | 2 | 549 | 4 |
| 2026-05-01 | 0x0412 | patrol | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |
| 2026-05-01 | 0x0413 | patrol | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 1 |
| 2026-05-01 | 0x0414 | sergeant | 471 | 29 | 0 | 15 | 0 | 8 | 0 | 6 | 0 | 529 | 2 |
| 2026-05-01 | 0x0415 | sergeant | 563 | 43 | 0 | 10 | 0 | 7 | 0 | 0 | 1 | 624 | 4 |
| 2026-05-01 | 0x0416 | sergeant | 392 | 38 | 0 | 7 | 0 | 15 | 0 | 2 | 1 | 455 | 2 |
| 2026-05-01 | 0x0417 | SAR pack | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0418 | SAR pack | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x0419 | spare | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0x041A | spare | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-01 | 0xF041 | console | 0 | 0 | 0 | 425 | 131 | 0 | 112 | 15 | 7 | 690 | 0 |
| 2026-05-02 | 0x0401 | patrol | 526 | 38 | 0 | 12 | 0 | 19 | 0 | 6 | 2 | 603 | 3 |
| 2026-05-02 | 0x0402 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x0403 | patrol | 585 | 41 | 0 | 12 | 0 | 17 | 0 | 3 | 2 | 660 | 1 |
| 2026-05-02 | 0x0404 | patrol | 349 | 28 | 0 | 18 | 0 | 6 | 0 | 1 | 1 | 403 | 2 |
| 2026-05-02 | 0x0405 | patrol | 584 | 28 | 0 | 9 | 0 | 6 | 0 | 2 | 1 | 630 | 3 |
| 2026-05-02 | 0x0406 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x0407 | patrol | 555 | 39 | 0 | 13 | 0 | 3 | 0 | 6 | 1 | 617 | 1 |
| 2026-05-02 | 0x0408 | patrol | 423 | 43 | 0 | 13 | 0 | 19 | 0 | 0 | 0 | 498 | 1 |
| 2026-05-02 | 0x0409 | patrol | 447 | 39 | 0 | 19 | 0 | 16 | 0 | 3 | 2 | 526 | 2 |
| 2026-05-02 | 0x040A | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x040B | patrol | 402 | 23 | 0 | 10 | 0 | 5 | 0 | 1 | 1 | 442 | 1 |
| 2026-05-02 | 0x040C | patrol | 312 | 36 | 0 | 17 | 0 | 11 | 0 | 5 | 1 | 382 | 3 |
| 2026-05-02 | 0x040D | patrol | 566 | 34 | 0 | 10 | 0 | 16 | 0 | 3 | 2 | 631 | 3 |
| 2026-05-02 | 0x040E | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x040F | patrol | 335 | 34 | 0 | 16 | 0 | 3 | 0 | 0 | 0 | 388 | 4 |
| 2026-05-02 | 0x0410 | patrol | 734 | 30 | 0 | 10 | 0 | 17 | 0 | 0 | 2 | 793 | 4 |
| 2026-05-02 | 0x0411 | patrol | 560 | 32 | 0 | 9 | 0 | 9 | 0 | 0 | 2 | 612 | 3 |
| 2026-05-02 | 0x0412 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x0413 | patrol | 473 | 23 | 0 | 14 | 0 | 5 | 0 | 4 | 2 | 521 | 3 |
| 2026-05-02 | 0x0414 | sergeant | 553 | 32 | 0 | 10 | 0 | 17 | 0 | 3 | 3 | 618 | 3 |
| 2026-05-02 | 0x0415 | sergeant | 407 | 38 | 0 | 8 | 0 | 8 | 0 | 4 | 2 | 467 | 3 |
| 2026-05-02 | 0x0416 | sergeant | 476 | 40 | 0 | 15 | 0 | 19 | 0 | 5 | 1 | 556 | 1 |
| 2026-05-02 | 0x0417 | SAR pack | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x0418 | SAR pack | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x0419 | spare | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0x041A | spare | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-02 | 0xF041 | console | 0 | 0 | 0 | 649 | 176 | 0 | 196 | 27 | 14 | 1062 | 0 |
| 2026-05-03 | 0x0401 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05-03 | 0x0402 | patrol | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 1 |
| 2026-05-03 | 0x0403 | patrol | 761 | 23 | 0 | 10 | 0 | 5 | 0 | 1 | 0 | 800 | 1 |
| 2026-05-03 | 0x0404 | patrol | 573 | 38 | 0 | 18 | 0 | 12 | 0 | 2 | 2 | 645 | 1 |
| 2026-05-03 | 0x0405 | patrol | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (778 more rows in the original file)

**Sheet: Notes**

- Pilot count notes - K. Cooper, 3 June 2026
- Counts are messages sent, taken from each terminal's own log at the end of the month, one row per terminal per day. Message type codes are those in the SB-2 air interface.
- Retries are counted as messages sent. Copies made by the repeaters are not.
- Restarts = power-ups plus resets. 0x0404 on 14 May had a loose battery clip; fixed the same day.
- 0x0407 on 22 May was the long pursuit on the county line road. That is the heaviest terminal day we have seen.
- 0x040D was in the shop 11-15 May and 0x0419 covered for it.
- Console: acknowledges every STA, EMG and text it receives. Terminals acknowledge ASG and texts addressed to them. Everyone-texts are not acknowledged.
- Production terminals run the same message types and reporting intervals as the pilot.

## SDN-TR-04\_message\_security\_requirements.docx

[Open the file](inputs/SDN-TR-04_message_security_requirements.docx) · Word document, 39 KB

Middle Yellowstone Sheriffs' Data Net (MYSDN), Technical Committee  
Document SDN-TR-04, version 1.2, approved 28 May 2026  
Contact: Lorraine Walsh, Communications Lieutenant. Security reviewer: Carl Burns, Information Security Officer.

#### 1. Background

The six offices of the data net will replace clear status messaging with protected messaging on the SB-2 terminal from October 2026. The messages carry deputies' positions, assignments, and returns from state and national criminal justice records, so they fall under the CJIS Security Policy. The people we want to keep out are those with a scanner or software radio, some of whom can also transmit, and anyone who picks up one of our terminals.

#### 2. Requirements

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Encryption and authentication use FIPS-approved algorithms with 256-bit keys, run inside a FIPS 140 validated module.                                                                                                                                                                                                                                                                                           |
| R2      | Everything in the message body is confidential, including the type of message. Someone listening may learn the link header, the frame size, the time of sending and any housekeeping numbers the scheme has to send in clear, but nothing about the content. In particular, they must not be able to tell a position report from a status change or an emergency.                                               |
| R3      | A receiver acts on a message only if it was made by a holder of the key and has not been altered. This covers the body, the net ID, the source ID and the destination ID. Over the whole time a net key is in use, the chance that an outsider gets even one forged message accepted on a net must be no more than 1 in 1,000,000,000, assuming that he transmits into every slot on the channel day and night. |
| R4      | A recording of a message that is sent again more than 2 minutes after the message was created is always rejected. Sent again sooner, it is rejected by any receiver that has already accepted the message and has not been restarted since. Normal delays and duplicates from the repeaters must not cause good messages to be lost.                                                                            |
| R5      | No message type may need a larger frame than it uses in the pilot. The valley channel is already well used on weekend nights.                                                                                                                                                                                                                                                                                   |
| R6      | Loss of power or a restart at any moment, in a terminal or a console, must not weaken the protection of any message sent before or after it. Deputies pull batteries.                                                                                                                                                                                                                                           |
| R7      | The scheme must run for a service life of 10 years in the busiest terminal and the busiest console of the planned fleet without wearing out memory or running out of numbers.                                                                                                                                                                                                                                   |
| R8      | A net's traffic cannot be read with the keys of another net. All terminals can read the regional net.                                                                                                                                                                                                                                                                                                           |
| R9      | Net keys are changed over the air on the first Monday of each quarter. No net key is in use for more than 100 days. A terminal that was switched off during a change gets the current keys over the air when it is next switched on in coverage, without a visit to the shop.                                                                                                                                   |
| R10     | When a terminal is reported lost or stolen, its home net and the regional net get new keys over the air, and the lost terminal cannot get them. Every other terminal of a net that is switched on and in coverage has the new keys within 2 hours of the report. The key change takes no more than 10% of the slots on a home channel. Allow for three attempts per terminal.                                   |
| R11     | Keys that belong to one terminal are loaded by the key officer over a cable, when the terminal is issued and again at each annual service. The console keeps count of these loads for each terminal (the issue number: 1, 2, 3 and so on).                                                                                                                                                                      |
| R12     | Secret keys are never readable in clear outside the module, in a terminal, in a console or in transit on the air.                                                                                                                                                                                                                                                                                               |

#### 3. Accepted limits

The committee has discussed these and accepts them. The specification should state them.

- Source and destination IDs, frame sizes and transmission times are visible to a listener.

- Jamming is a radio matter and is dealt with elsewhere.

- All members of a net hold the same net key. A member could pass himself off as another member of the net, and a stolen terminal can read its nets' traffic under the key it holds, including recordings, until the key is changed.

#### 4. How the net runs

Each home net has its own consoles, and any console of a net can do any console job. The consoles of a net share that net's master key, which the key officer loads over the cable. New keys for a home net are made at its console. New regional keys are made at the Yellowstone Valley console and reach the other consoles over the county fiber under procedure SDN-PR-07, which is not part of this work. Each dispatch room sends both its home key and the regional key to the terminals of its own net, on its home channel. All six dispatch rooms are staffed at all hours.

#### 5. What the committee needs for approval

A specification that a firmware engineer can build from and a security reviewer can check. For each of R1 to R12 it should say how the requirement is met, with the figures where the requirement has a figure in it.

| **Version** | **Date**   | **Change**                              |
|-------------|------------|-----------------------------------------|
| 1.0         | 2026-03-19 | First issue                             |
| 1.1         | 2026-04-30 | R10 added after committee meeting       |
| 1.2         | 2026-05-28 | R3 figure agreed; accepted limits added |

## Washington\_firmware\_needs.eml

[Open the file](inputs/Washington_firmware_needs.eml) · email, 2 KB

```
From: Ruben Washington <ruben@pryorgapradio.com>
To: Andre Sandoval <andre@pryorgapradio.com>
Cc: Cheryl Medina <cheryl@pryorgapradio.com>
Date: Mon, 08 Jun 2026 10:22:41 -0600
Subject: What I need in the SB-2 security spec

Andre,

Cheryl says you're starting on the security spec. Here is what would let me
code it without coming back to you every hour:

- Byte-by-byte layouts for everything that goes in the information field,
  for the nonce, for the associated data and for each KDF input. Say which
  end comes first.
- The sender's steps and the receiver's steps, in order, including what
  happens at power-up and what gets thrown away when.
- What goes in each of the 8 slots, for terminal and console.
- The key messages (type codes 0x20 and up): layouts, who sends what when,
  and how we get a terminal current that was off during a change.
- Every constant with a number on it: window size, time limit, how far to
  advance the counter and when, how long an old key stays loaded.

Test vectors: my bench inputs are in vector_inputs.json, keys included.
Please send them back as a JSON file with the same case IDs. For each case
I'd like the derived keys if there are any, the associated data, the nonce,
the plaintext as it goes into the cipher, the ciphertext, the tag, and the
complete frame as link header plus information field (leave the CRC to me),
all in hex. For the reject cases I need the frame and which check should
throw it out.

I start on this code Monday the 15th.

Ruben
```

## vector\_inputs.json

[Open the file](inputs/vector_inputs.json) · JSON data, 6 KB

```
{
  "about": "SB-2 bench inputs for the message-security test vectors. Requested by R. Washington, prepared 2026-06-08. All multi-byte numbers are big-endian. Message bodies follow the SB-2 air interface Rev D, section 4.",
  "warning": "BENCH KEYS ONLY. Never load into a fielded terminal or console.",
  "keys": {
    "net1_master_key": "130ecc54b2fc6934ad77d571102b8ea4595a1b56fc978bcb3c5b07f93dc94b72",
    "net1_net_key_number": 5,
    "net1_net_key": "4ea938488adc4b80f725bf39d1bf6f2ca6b03238f4c98d6427d9be6c95d9a0c4",
    "regional_net_key_number": 9,
    "regional_net_key": "f0bcae95b14cda7571fc44fc5c14445894eae4a17a811ee0bee66d41bb71e42c",
    "net1_new_net_key_number": 6,
    "net1_new_net_key": "728195b911e583522322d12c515258deedb6d745f3fdcfe237fc577cb03240f9",
    "terminal_0x012C_unit_key_issue": 1
  },
  "cases": [
    {
      "id": "TV-01",
      "what": "Position report, everyone on home net",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0x012C",
        "destination_id": "0xFFFF",
        "header_hex": "2301012cffff"
      },
      "frame_size": "S",
      "key": "net1_net_key",
      "sender_message_count": 70412,
      "body_hex": "016a282b6a1b49fa28bf541b6803b73671029b",
      "body_length": 19,
      "expect": "accept",
      "body_time_utc": "2026-06-09T15:04:10Z"
    },
    {
      "id": "TV-02",
      "what": "Status change to console",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0x012C",
        "destination_id": "0xF011",
        "header_hex": "2301012cf011"
      },
      "frame_size": "S",
      "key": "net1_net_key",
      "sender_message_count": 70413,
      "body_hex": "026a282b800c018da983",
      "body_length": 10,
      "expect": "accept",
      "body_time_utc": "2026-06-09T15:04:32Z"
    },
    {
      "id": "TV-03",
      "what": "Assignment from console",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0xF011",
        "destination_id": "0x012C",
        "header_hex": "2301f011012c"
      },
      "frame_size": "M",
      "key": "net1_net_key",
      "sender_message_count": 1048577,
      "body_hex": "056a282bd9018da986021b420700bf3e87f82a34343130204845535045522052442c204741544520322c20475241592053544f434b20545241494c4552",
      "body_length": 61,
      "expect": "accept",
      "body_time_utc": "2026-06-09T15:06:01Z"
    },
    {
      "id": "TV-04",
      "what": "Query return from console",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0xF011",
        "destination_id": "0x012C",
        "header_hex": "2301f011012c"
      },
      "frame_size": "L",
      "key": "net1_net_key",
      "sender_message_count": 1048578,
      "body_hex": "076a282c44018da9868d5245472056414c494420544852552031322f32362e203230313420464541544845524c4954452053544f434b2054524c52204752592e2056494e204c4153542036203131393034322e20524f204c415552454c204d542e204e4f2057414e5453204e4f2053544f50532e20434845434b204252414e4420494e535020504150455253204946204c4f414445442e",
      "body_length": 151,
      "expect": "accept",
      "body_time_utc": "2026-06-09T15:07:48Z"
    },
    {
      "id": "TV-05",
      "what": "Emergency on the regional net",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 7,
        "source_id": "0x012C",
        "destination_id": "0xFFFF",
        "header_hex": "2307012cffff"
      },
      "frame_size": "S",
      "key": "regional_net_key",
      "sender_message_count": 70420,
      "body_hex": "036a282ca01b41eba8bf3eb6d80102",
      "body_length": 15,
      "expect": "accept",
      "body_time_utc": "2026-06-09T15:09:20Z"
    },
    {
      "id": "TV-06",
      "what": "New net key sent by the console to one terminal. Body as laid out in the specification",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0xF011",
        "destination_id": "0x012C",
        "header_hex": "2301f011012c"
      },
      "key": "keys of terminal 0x012C, derived from net1_master_key",
      "new_key": "net1_new_net_key",
      "takes_effect_unix": 1781020800,
      "takes_effect_utc": "2026-06-09T16:00:00Z",
      "sent_unix": 1781017800,
      "sent_utc": "2026-06-09T15:10:00Z",
      "sender_message_count": 1048579,
      "expect": "accept"
    },
    {
      "id": "TV-07",
      "what": "TV-01 as heard after two repeaters (hop count now 1), by a receiver that has not had it yet",
      "based_on": "TV-01",
      "change": "hop_count 3 -> 1",
      "link_header": {
        "version": 2,
        "hop_count": 1,
        "net_id": 1,
        "source_id": "0x012C",
        "destination_id": "0xFFFF",
        "header_hex": "2101012cffff"
      },
      "expect": "accept"
    },
    {
      "id": "TV-08",
      "what": "TV-01 with the lowest bit of the last byte of the information field flipped",
      "based_on": "TV-01",
      "change": "last information-field byte XOR 0x01",
      "expect": "reject"
    },
    {
      "id": "TV-09",
      "what": "TV-01 with the source ID altered",
      "based_on": "TV-01",
      "change": "source_id 0x012C -> 0x012D",
      "link_header": {
        "version": 2,
        "hop_count": 3,
        "net_id": 1,
        "source_id": "0x012D",
        "destination_id": "0xFFFF",
        "header_hex": "2301012dffff"
      },
      "expect": "reject"
    },
    {
      "id": "TV-10",
      "what": "TV-01 heard a second time by the same receiver, 4 seconds later",
      "based_on": "TV-01",
      "change": "none",
      "expect": "reject"
    }
  ]
}
```
