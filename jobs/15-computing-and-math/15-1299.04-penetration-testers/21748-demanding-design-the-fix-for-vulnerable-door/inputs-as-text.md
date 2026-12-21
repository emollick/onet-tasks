# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-2025-07\_Section\_281300\_Add2.pdf

[Open the file](inputs/CR-2025-07_Section_281300_Add2.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
CR-2025-07   Addendum 2   28 13 00
Page 1
SECTION 28 13 00
ACCESS CONTROL SYSTEMS
Capitol Ridge Regional School District, Security Upgrade Phase 2
Project CR-2025-07, Addendum 2, issued 19 December 2025
PART 1 GENERAL
1.1 SUMMARY
A. Section covers door control panels, door hardware interfaces, field communications and related software at
five buildings.
B. Existing panels and door devices may remain if they are brought into compliance with Part 2.
1.2 SUBMITTALS
A. Product data for each device type.
B. Statement of compliance with each paragraph of 2.4, by panel. Exceptions shall be listed individually.
C. Calculations for 2.4.D and 2.4.E for each panel with its actual door count.
1.3 QUALITY ASSURANCE
A. Work shall comply with the Connecticut State Building Code and State Fire Safety Code.
B. Contractor shall hold a Connecticut L-5, L-6, C-5 or C-6 license as applicable.
1.4 COORDINATION
A. Work in occupied buildings between 3:30 pm and 10:00 pm or on non-school days unless the Owner
agrees otherwise in writing.
B. Notify the Owner 5 working days before any door is taken out of service.
PART 2 PRODUCTS
2.1 PANELS
A. Microprocessor based, battery backed for not less than 4 hours, local decision for all enrolled credentials.
2.2 READERS
A. Existing proximity readers may remain. New readers shall support 13.56 MHz credentials.
2.3 LOCKING HARDWARE
A. See Section 08 71 00. Electric locks in the path of egress shall release as required by code.
2.4 SECURITY AND PERFORMANCE
A. Firmware in door devices shall be accepted only if issued by the manufacturer.
B. Default, shared or published credentials and keys are not acceptable.
C. Commands and status between panel and door device shall be authenticated using a published algorithm
with a key of not less than 128 bits and an authentication tag of not less than 64 bits. Repeated or out-of-date
messages shall be rejected. Credential numbers shall be encrypted.
D. Time from credential presentation to lock release shall not exceed 1.0 second, worst case, with every door
on the panel in service.
E. On activation of the lockdown input every door on the panel shall be locked within 0.5 second.
F. Removal of, or extraction of data from, any one door device shall not enable release of any other door.
G. Doors assigned to fire release shall be released within 5 seconds of the fire alarm input.
H. Loss of communication with the panel shall not prevent exit.
PART 3 EXECUTION

--- page 2 of 2 ---
CR-2025-07   Addendum 2   28 13 00
Page 2
3.1 EXAMINATION
A. Verify existing cable lengths and device types before submitting calculations.
3.2 FIELD QUALITY CONTROL
A. Test every door for release, lock, request to exit and lockdown after any change to device firmware.
B. Demonstrate 2.4.D and 2.4.E at the panel with the highest door count in each building.
3.3 CLOSEOUT
A. Deliver a device register listing location, serial number, hardware revision and firmware version.
END OF SECTION 28 13 00
```

## PR-25-118\_door\_node\_report.pdf

[Open the file](inputs/PR-25-118_door_node_report.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PR-25-118 final   Park River Device Security LLC   Confidential to Shuttle Meadow Controls
Page 1
MeadowLine Door Node Assessment
Report PR-25-118, final, 21 November 2025
Client: Shuttle Meadow Controls, Inc., New Britain, CT
Testing: Ravi Brooks, Wei Abebe. Review: Rosa Medina
Park River Device Security LLC, Hartford, CT
1. Scope and sample
Testing ran from 3 to 14 November 2025 on a bench bus of 12 nodes supplied by the client (DN-1 at
addresses 1, 2, 6, 7; DN-2 at 3, 4, 8, 9, 10; DN-3 at 5, 11, 12), one MP-2 panel at 9600 bit/s and firmware
4.0.2 throughout. The attacker position is a person at a door with the node cover off and the bus pair in hand,
who has no panel credentials. The panel, its network side and the dealer portal were out of scope.
2. Findings
ID
Finding
Boards
Severity
F-01
Door nodes accept firmware from anyone on the bus
DN-1, DN-2, DN-3
Critical
F-02
Bus commands are not authenticated and can be replayed
DN-1, DN-2, DN-3
Critical
F-03
Card numbers on the bus are hidden with one table shared by
every node sold
DN-1, DN-2, DN-3
High
F-04
Firmware and data can be read through the debug header
DN-1, DN-2, DN-3
High
F-01 Firmware from anyone on the bus
With a USB to RS-485 adapter clipped to the bus pair at node 4 we sent BOOT_ENTER to the running
application, then BOOT_START, BOOT_DATA and BOOT_END with an image of our own. The node
checked the CRC-32 in the header and ran it. Our image answered polls normally and opened the lock on a
card number we chose. The same worked on one node of each board type. An image built from 4.0.2 with the
header changed loaded the same way, as did 3.6.1 over 4.0.2. The CRC is an error check and offers no
protection against a deliberate change.
Loader source was not supplied for this engagement. What we say about the loader is from outside
observation, and we entered it only through the application.
F-02 Commands can be replayed
We recorded a GRANT to node 7 and sent the same 9 bytes 26 seconds later. The lock opened, with no card
and no panel involvement. LOCKDOWN_CLEAR and RELEASE_ALL built from the protocol document were
accepted on the first try. The replay is frame 2499 of the bench capture.
F-03 Shared table for card numbers
Card numbers in STATUS are combined by XOR with a four-byte table. The table was the same in all 12
nodes, in three firmware versions and in a DN-1 bought second-hand. One known card is enough to recover
it. Recorded numbers can be written to blank cards.
F-04 Debug header
A hobby debug pod on the header reads all of flash on all three boards in under 20 seconds. That gives the
firmware, the table from F-03, the config and the offline access list, and would give any key placed there later.

--- page 2 of 2 ---
PR-25-118 final   Park River Device Security LLC   Confidential to Shuttle Meadow Controls
Page 2
3. General recommendations
Authenticate firmware before it runs. Authenticate and freshness-check every bus command. Replace the
shared table. Turn on read protection where the part has it. This report does not include a detailed design. A
remediation design can be quoted separately.
4. Test log, extract
Date
Node
Action
Result
4 Nov
7 (DN-1)
Debug read, 64 KB
Full image, 9 s
4 Nov
4 (DN-2)
Debug read, 128 KB
Full image, 17 s
5 Nov
11 (DN-3)
Debug read after soldering header
Full image, 14 s
6 Nov
4 (DN-2)
BOOT_ENTER, modified 4.0.2
Accepted
6 Nov
7 (DN-1)
BOOT_ENTER, modified 4.0.2
Accepted
7 Nov
11 (DN-3)
BOOT_ENTER, 3.6.1 over 4.0.2
Accepted
7 Nov
4 (DN-2)
Pulled supply at block 600 of a load
Node stayed in loader, recovered
by a second load
11 Nov
all
Bench capture, 52 s, 5 cards, lockdown set and
cleared
Saved as
bench_capture_2025-11-11.csv
11 Nov
7 (DN-1)
Replay of GRANT
Lock opened, ACK returned
12 Nov
all
RELEASE_ALL built by hand, broadcast
All 12 unlocked
13 Nov
2, 8, 12
XOR table recovered from one known card
Same table
```

## RE\_Door\_nodes\_where\_we\_are.eml

[Open the file](inputs/RE_Door_nodes_where_we_are.eml) · email, 3 KB

```
From: Cheyenne Dubois <cdubois@shuttlemeadowcontrols.com>
To: Tuan Tran <ttran@shuttlemeadowcontrols.com>, Michael Bergstrom <mbergstrom@shuttlemeadowcontrols.com>
Cc: Brenda Warren <bwarren@shuttlemeadowcontrols.com>
Date: Mon, 12 Jan 2026 16:48:00 -0500
Subject: Re: Door nodes - where we are before Park River starts

Both,

Thanks. I'll send this thread to Park River with the rest so they have it first hand.

One design for everyone, please. I don't want a Capitol Ridge version and an everybody-else version, so their Section 28 13 00 is the target for all panels, not only the school ones. Dealers have been told secured firmware goes out in the second quarter.

Brenda confirmed the board count. 60 finished DN-3 on the shelf, and the next build lands in the second week of June. Those 60 are for this job. Warranty returns come out of a separate box.

No new cable. I'm not asking a customer to open walls for this.

Cheyenne

--
Cheyenne Dubois
VP Engineering, Shuttle Meadow Controls, Inc.
New Britain, CT


On Fri, Jan 9, 2026 at 3:31 PM Michael Bergstrom wrote:
> Lists attached, pulled this afternoon. The node list has every serial we have
> on record. Rows marked removed are boards that came off the wall and went in
> the bin. Two panels are decommissioned and I left them in for warranty.
>
> What I can work with:
> - 4 techs, 2 debug pods between them.
> - Every active panel is reachable from here. If a job can be done from the
>   panel we do it from my desk between 1 and 5 am and nobody drives anywhere.
>   That is how 4.0.2 went out, about 550 nodes over two weeks. Three of them
>   didn't come back and needed a visit.
> - Bus speed is changed from the panel console, no visit. We have never had a
>   reason to bother on most of them.
> - Changing a board is 25 minutes a door with the config copied over from the
>   panel. Reloading one with a pod is about 15 if the box is easy to get at.
>
> I'd like as much of this as possible done overnight from the desk.
>
> Michael
>
> On Thu, Jan 8, 2026 at 11:05 AM Tuan Tran wrote:
>> Status on my side.
>>
>> 4.1 is done. Main change is that it sets RDLOCK on DN-2 and DN-3 the first
>> time it runs, which takes care of F-04 on those two boards. It's been on
>> both beta sites (Hop Brook Village and Talcott Mountain) since December 2
>> as 4.1.0b, no complaints. I have the general push to DN-2 and DN-3 set for
>> Monday, February 9, so at least one finding is off the list while the
>> bigger work is designed.
>>
>> For F-01 my thinking is ECDSA on the image, checked by the application
>> before it hands over to the loader. I'd leave the loader as it is on
>> boards in the field. If power goes while page 0 is erased the node is
>> dead on the wall, and I've never had to touch it since 2016.
>>
>> For F-02 and F-03, a new key per bus, sent down by the panel, CCM on every
>> frame with a 4-byte counter and an 8-byte tag. One key for the bus keeps
>> the broadcasts working, and lockdown has to be a broadcast. Sizes and
>> times for the crypto are in the spreadsheet from December. I haven't run
>> the bus timing with the extra bytes yet.
>>
>> I haven't settled where the counter lives when a node loses power. Config
>> page, probably.
>>
>> Tuan
```

## SMC-ENG-0142\_MeadowBus\_r2.4.docx

[Open the file](inputs/SMC-ENG-0142_MeadowBus_r2.4.docx) · Word document, 40 KB

Document SMC-ENG-0142, revision 2.4. Applies to MP-2 panel software 5.x and door node firmware 3.2 and later.

| Rev | Date       | By      | Change                                                                      |
|-----|------------|---------|-----------------------------------------------------------------------------|
| 2.0 | 2013-05-20 | W. Abel | First release with DN-1                                                     |
| 2.1 | 2016-08-22 | W. Abel | Loader commands moved to section 6                                          |
| 2.2 | 2017-06-01 | T. Tran | DN-2 turnaround                                                             |
| 2.3 | 2021-03-08 | T. Tran | DN-3 turnaround, 38400 rate                                                 |
| 2.4 | 2024-03-14 | T. Tran | Worst-case timing method (section 7) at request of Capitol Ridge consultant |

#### 1. Physical layer

Two-wire RS-485, half duplex, 8 data bits, no parity, 1 stop bit (10 bit times per byte). The panel is the only master. Four-conductor cable carries the data pair and 12 V node power from the panel. The 12 V output has a self-resetting 4 A thermal fuse and is battery backed for 8 hours.

The MP-2 has one bus port and supports 1 to 32 door nodes on it. All nodes on a bus run at the same rate. The panel can change the rate from the console; it commands each node to the new rate and falls back if any node fails to answer.

Rates and the cable lengths we have qualified on the unshielded 22 AWG station cable our dealers pull (total of main run and drops):

| Rate (bit/s) | Maximum cable | Boards qualified                                                 |
|--------------|---------------|------------------------------------------------------------------|
| 9600         | 1,200 m       | DN-1, DN-2, DN-3                                                 |
| 19200        | 900 m         | DN-1, DN-2, DN-3                                                 |
| 38400        | 500 m         | DN-2, DN-3. The optocouplers on DN-1 are too slow for this rate. |

#### 2. Frame

| Field | Bytes   | Notes                                                                                                               |
|-------|---------|---------------------------------------------------------------------------------------------------------------------|
| SOF   | 1       | 0x5A                                                                                                                |
| ADDR  | 1       | 0x01 to 0x20 node address. 0xFF broadcast. A reply carries the address of the node that sends it.                   |
| LEN   | 1       | Number of DATA bytes, 0 to 57                                                                                       |
| SEQ   | 1       | Increments per request from the panel, wraps at 255. A reply repeats the SEQ of the request. Nodes do not check it. |
| CMD   | 1       | Section 3                                                                                                           |
| DATA  | 0 to 57 |                                                                                                                     |
| CRC   | 2       | CRC-16/CCITT-FALSE over ADDR to end of DATA, high byte first                                                        |

A frame without DATA is 7 bytes. The longest is 64 bytes, which is the size of the receive buffer in the DN-1 UART driver.

#### 3. Commands

| CMD  | Name           | From             | DATA                                                | Reply                |
|------|----------------|------------------|-----------------------------------------------------|----------------------|
| 0x01 | POLL           | panel            | none                                                | STATUS               |
| 0x05 | INFO           | panel            | none                                                | INFO_R               |
| 0x10 | GRANT          | panel            | 2: strike time in 0.1 s                             | ACK                  |
| 0x11 | LOCK           | panel            | 1: reason                                           | ACK                  |
| 0x12 | UNLOCK         | panel            | 1: reason. Holds unlocked until LOCK                | ACK                  |
| 0x13 | SET_CFG        | panel            | up to 16: parameter, value                          | ACK                  |
| 0x14 | SET_RATE       | panel            | 1: rate code                                        | ACK                  |
| 0x41 | LOCKDOWN       | panel, broadcast | 1: reason                                           | none                 |
| 0x42 | LOCKDOWN_CLEAR | panel, broadcast | 1: reason                                           | none                 |
| 0x43 | RELEASE_ALL    | panel, broadcast | 1: reason. All nodes unlock and hold                | none                 |
| 0x44 | TIME_SYNC      | panel, broadcast | 4: Unix time                                        | none                 |
| 0x4F | BOOT_ENTER     | panel            | none                                                | ACK unless broadcast |
| 0x81 | STATUS         | node             | 8: see below                                        | \-                   |
| 0x85 | INFO_R         | node             | 20: board, firmware, loader version, 96-bit chip ID | \-                   |
| 0x90 | ACK            | node             | 1: result                                           | \-                   |
| 0x91 | NAK            | node             | 1: reason                                           | \-                   |

STATUS is always 8 DATA bytes, card or no card, so that the poll cycle does not vary:

| Byte   | Content                                                                                           |
|--------|---------------------------------------------------------------------------------------------------|
| 0      | Door flags: bit 0 door contact, bit 1 lock relay, bit 2 lockdown active, bit 3 held, bit 4 forced |
| 1      | Input flags: bit 0 REX, bit 1 tamper, bit 2 low supply                                            |
| 2      | Event count, wraps                                                                                |
| 3      | Card bits (0 if no card waiting)                                                                  |
| 4 to 7 | Card number, left justified, XOR with the fleet table. Zero if no card waiting                    |

#### 4. Broadcast commands

Broadcast frames are not acknowledged. The panel waits for the exchange in progress to finish, then sends the frame three times with 5 ms between copies. A node acts on the first good copy.

LOCKDOWN is raised from the lockdown input or the console. While lockdown is active a node ignores GRANT. RELEASE_ALL is raised by the fire alarm input on the panel. LOCKDOWN_CLEAR is raised from the console only.

#### 5. Panel behaviour

The panel polls addresses in order and goes straight to the next. When a STATUS reports a card, the panel looks up the card and then sends GRANT ahead of the next POLL. If a node misses three polls the panel marks the door offline. An offline node keeps its last lock state and continues to serve its REX input.

#### 6. Loading firmware

BOOT_ENTER makes the application set the boot flag and reset into the loader. The rest of the exchange is with the loader:

| CMD  | Name       | DATA                                | Reply      |
|------|------------|-------------------------------------|------------|
| 0x50 | BOOT_START | 16: image header                    | ACK or NAK |
| 0x51 | BOOT_DATA  | 2 block number, then 48 image bytes | ACK or NAK |
| 0x52 | BOOT_END   | none                                | ACK or NAK |

The panel loads nodes one at a time. Allow 2 ms per block for flash programming in addition to the turnaround in section 7. Polling of the other nodes is interleaved only between nodes, not between blocks. The other doors on the bus therefore run on their last state for the length of one load.

#### 7. Timing

| Item                                                       | DN-1   | DN-2   | DN-3   |
|------------------------------------------------------------|--------|--------|--------|
| Node turnaround, maximum, end of request to start of reply | 5.0 ms | 2.5 ms | 1.0 ms |
| Panel gap, end of reply to start of next request           | 1.0 ms | 1.0 ms | 1.0 ms |

An exchange takes the bytes in both frames at 10 bit times each, plus the node turnaround, plus the panel gap. Any processing a node has to do on the request or the reply before it can answer is added to its turnaround.

Worst-case badge-to-unlock is figured as a card presented just after its door was polled: one full poll cycle of every node on the bus, plus 40 ms for the panel decision, plus one GRANT exchange with the slowest node on the bus.

Example, protocol as it stands today, 32 DN-1 at 9600: POLL 7 bytes and STATUS 15 bytes take 22.9 ms, plus 5.0 and 1.0, is 28.9 ms per node and 925.3 ms for 32. GRANT 9 bytes and ACK 8 bytes take 17.7 ms, plus 6.0, is 23.7 ms. Total 925.3 + 40 + 23.7 = 989 ms.

## SMC-ENG-0167\_Door\_node\_hardware\_D.pdf

[Open the file](inputs/SMC-ENG-0167_Door_node_hardware_D.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
SMC-ENG-0167 rev D   Shuttle Meadow Controls, Inc.   Confidential
Page 1
Door Node Hardware Notes
SMC-ENG-0167 rev D, 4 November 2025. Prepared by T. Tran for Park River Device Security.
1. What a door node does
One node sits at each door in a single-gang box. It reads the card reader, watches the door contact and the
exit (REX) input, and drives one lock relay. It talks to the MP-2 panel over MeadowBus and takes its 12 V from
the same cable. The tamper input is wired to the cover screw on DN-2 and DN-3. DN-1 has no tamper switch.
Boxes on the unsecured side are held with two security Torx screws.
2. Boards
DN-1
DN-2
DN-3
Built
2013 to 2017
2017 to 2021
2021 to now
Microcontroller
NV30F064, Cortex-M0, 8
MHz
NV32F128, Cortex-M3, 48 MHz
NV34G256, Cortex-M4, 80
MHz
Flash / RAM
64 KB, 1 KB pages / 8 KB
128 KB, 1 KB pages / 20 KB
2 banks of 128 KB, 2 KB
pages / 64 KB
Flash endurance
10,000 erase cycles per page
10,000 erase cycles per page
10,000 erase cycles per page
External memory
none
512 KB serial flash, 8-pin, next
to the bus connector
none
Crypto hardware
none
none
AES-128 unit, random
number generator
Random number
source
none
none
yes
Real-time clock
none. Time comes from
TIME_SYNC
none. Time comes from
TIME_SYNC
none. Time comes from
TIME_SYNC
Backup registers
20 bytes, kept while 12 V is
up
20 bytes, kept while 12 V is up
64 bytes, kept while 12 V is
up
Debug header
5 pads, populated
5 pads, populated
5 pads, not populated
Read lock
not available on this part
RDLOCK option, see 3.2
RDLOCK option, see 3.3
Chip ID
96-bit, factory set, returned by
INFO
same
same
DN-3 is a drop-in for DN-1 and DN-2: same box, same terminals, same 12 V budget.
3. Notes on the microcontrollers
3.1 DN-1 (NV30F064)
Firmware can erase and program any page, including the one it is not running from. There is no write
protection and no way to stop a debugger reading or writing the chip.
3.2 DN-2 (NV32F128)
Firmware can erase and program any page. Code can run from RAM while flash is being erased. Option bytes
can be set by firmware and take effect at the next reset.
RDLOCK set: the debug port can no longer read flash or RAM, and flash pages 0 to 7 are write-protected at
the same time. The protection on those pages applies to firmware as well as the debugger and follows

--- page 2 of 2 ---
SMC-ENG-0167 rev D   Shuttle Meadow Controls, Inc.   Confidential
Page 2
RDLOCK; it has no separate control. Clearing RDLOCK is possible only through the debug port and erases
the whole chip, config pages included. As shipped, RDLOCK is clear.
3.3 DN-3 (NV34G256)
RDLOCK stops debug reads and has no effect on write protection. Write protection is set separately, per 2 KB
page, and can be locked until the next full erase. A BANK option bit selects which 128 KB bank is mapped at
address 0 at reset. Firmware running in one bank can erase and program the other, and flip BANK, which
takes effect as one step at reset. As shipped, RDLOCK is clear and BANK is 0.
4. Lock and exit wiring
The lock relay is driven by one output pin. With the pin low the relay is released.
lock_type in the node list
Relay energized
Relay released
strike FSE (fail-secure)
Strike open. Outside lever or pull works
Strike locked. Inside lever always opens the
door mechanically
strike FSA (fail-safe)
Strike locked. Inside lever always opens the
door mechanically
Strike open
maglock
Magnet holds the door shut
Magnet off, door free
REX is a dry contact from a motion sensor or button on the inside. The application polls the input every 20 ms
and moves the relay. rex_wiring in the node list says what else the exit device does. "Node only": the contact
goes to the node and nowhere else. "Direct + node": a second contact on the exit button is also in series with
the magnet supply. "None": no exit device, normal for strikes.
Fire release reaches the doors as RELEASE_ALL on the bus. We do not bring a separate fire relay to the
nodes.
5. Panel
The MP-2 runs Linux on a 1 GHz processor with 4 GB of storage, a hardware random number generator and
a secure element that holds keys. It is in a locked cabinet and takes signed updates over its own network
connection. It has room for whatever the bus side needs. Crypto time on the panel is under 0.1 ms per frame
and can be ignored. The existing panel update system already holds a company signing key in a hardware
module in the New Britain office.
6. Factory
Boards are built and loaded by a contract assembler in Waterbury. They get one image per board type and a
test jig. Nothing on the board is unique except the printed serial and the chip ID.
```

## bench\_capture\_2025-11-11.csv

[Open the file](inputs/bench_capture_2025-11-11.csv) · CSV table, 216 KB

| frame | start\_ms | end\_ms | bytes\_hex |
|---|---|---|---|
| 1 | 0.00 | 7.29 | 5A 01 00 3F 01 F7 FE |
| 2 | 11.84 | 27.46 | 5A 01 08 3F 81 00 00 40 00 00 00 00 00 E0 A9 |
| 3 | 28.41 | 35.70 | 5A 02 00 40 01 74 45 |
| 4 | 39.80 | 55.43 | 5A 02 08 40 81 00 00 53 00 00 00 00 00 B8 62 |
| 5 | 56.32 | 63.61 | 5A 03 00 41 01 31 C0 |
| 6 | 65.93 | 81.56 | 5A 03 08 41 81 00 00 32 00 00 00 00 00 CE EA |
| 7 | 82.48 | 89.77 | 5A 04 00 42 01 35 BE |
| 8 | 92.07 | 107.69 | 5A 04 08 42 81 00 00 3D 00 00 00 00 00 B2 6D |
| 9 | 108.57 | 115.86 | 5A 05 00 43 01 70 3B |
| 10 | 116.76 | 132.39 | 5A 05 08 43 81 00 00 31 00 00 00 00 00 D5 BE |
| 11 | 133.30 | 140.59 | 5A 06 00 44 01 72 70 |
| 12 | 144.95 | 160.58 | 5A 06 08 44 81 00 00 1D 00 00 00 00 00 F2 30 |
| 13 | 161.45 | 168.74 | 5A 07 00 45 01 37 F5 |
| 14 | 173.28 | 188.90 | 5A 07 08 45 81 00 00 4A 00 00 00 00 00 26 D5 |
| 15 | 189.79 | 197.08 | 5A 08 00 46 01 B6 48 |
| 16 | 199.22 | 214.84 | 5A 08 08 46 81 00 00 79 00 00 00 00 00 65 95 |
| 17 | 215.73 | 223.02 | 5A 09 00 47 01 F3 CD |
| 18 | 224.95 | 240.58 | 5A 09 08 47 81 00 00 8E 00 00 00 00 00 50 58 |
| 19 | 241.56 | 248.85 | 5A 0A 00 48 01 78 2F |
| 20 | 251.10 | 266.72 | 5A 0A 08 48 81 00 00 9C 00 00 00 00 00 92 B2 |
| 21 | 267.71 | 275.00 | 5A 0B 00 49 01 3D AA |
| 22 | 275.78 | 291.40 | 5A 0B 08 49 81 00 00 3C 00 00 00 00 00 1F AA |
| 23 | 292.33 | 299.62 | 5A 0C 00 4A 01 39 D4 |
| 24 | 300.25 | 315.88 | 5A 0C 08 4A 81 00 00 25 00 00 00 00 00 F4 48 |
| 25 | 316.85 | 324.14 | 5A 01 00 4B 01 33 63 |
| 26 | 328.81 | 344.43 | 5A 01 08 4B 81 00 00 40 00 00 00 00 00 92 1D |
| 27 | 345.31 | 352.61 | 5A 02 00 4C 01 31 28 |
| 28 | 356.97 | 372.59 | 5A 02 08 4C 81 00 00 53 00 00 00 00 00 5F 1C |
| 29 | 373.46 | 380.75 | 5A 03 00 4D 01 74 AD |
| 30 | 382.94 | 398.56 | 5A 03 08 4D 81 00 00 32 00 00 00 00 00 29 94 |
| 31 | 399.54 | 406.83 | 5A 04 00 4E 01 70 D3 |
| 32 | 409.19 | 424.81 | 5A 04 08 4E 81 00 00 3D 00 00 00 00 00 55 13 |
| 33 | 425.78 | 433.07 | 5A 05 00 4F 01 35 56 |
| 34 | 433.96 | 449.59 | 5A 05 08 4F 81 00 00 31 00 00 00 00 00 32 C0 |
| 35 | 450.48 | 457.77 | 5A 06 00 50 01 BD C7 |
| 36 | 462.37 | 478.00 | 5A 06 08 50 81 00 00 1D 00 00 00 00 00 CB 93 |
| 37 | 478.98 | 486.28 | 5A 07 00 51 01 F8 42 |
| 38 | 491.16 | 506.78 | 5A 07 08 51 81 00 00 4A 00 00 00 00 00 1F 76 |
| 39 | 507.68 | 514.98 | 5A 08 00 52 01 79 FF |
| 40 | 517.14 | 532.77 | 5A 08 08 52 81 00 00 79 00 00 00 00 00 5C 36 |
| 41 | 533.74 | 541.03 | 5A 09 00 53 01 3C 7A |
| 42 | 543.32 | 558.94 | 5A 09 08 53 81 00 00 8E 00 00 00 00 00 69 FB |
| 43 | 559.85 | 567.15 | 5A 0A 00 54 01 3E 31 |
| 44 | 569.34 | 584.96 | 5A 0A 08 54 81 00 00 9C 00 00 00 00 00 E1 5A |
| 45 | 585.90 | 593.19 | 5A 0B 00 55 01 7B B4 |
| 46 | 593.87 | 609.49 | 5A 0B 08 55 81 00 00 3C 00 00 00 00 00 6C 42 |
| 47 | 610.43 | 617.72 | 5A 0C 00 56 01 7F CA |
| 48 | 618.44 | 634.07 | 5A 0C 08 56 81 00 00 25 00 00 00 00 00 87 A0 |
| 49 | 634.94 | 642.23 | 5A 01 00 57 01 75 7D |
| 50 | 646.97 | 662.60 | 5A 01 08 57 81 00 00 40 00 00 00 00 00 E1 F5 |
| 51 | 663.45 | 670.74 | 5A 02 00 58 01 FE 9F |
| 52 | 675.63 | 691.25 | 5A 02 08 58 81 00 00 53 00 00 00 00 00 66 BF |
| 53 | 692.11 | 699.40 | 5A 03 00 59 01 BB 1A |
| 54 | 701.62 | 717.24 | 5A 03 08 59 81 00 00 32 00 00 00 00 00 10 37 |
| 55 | 718.21 | 725.50 | 5A 04 00 5A 01 BF 64 |
| 56 | 727.78 | 743.40 | 5A 04 08 5A 81 00 00 3D 00 00 00 00 00 6C B0 |
| 57 | 744.32 | 751.61 | 5A 05 00 5B 01 FA E1 |
| 58 | 752.29 | 767.91 | 5A 05 08 5B 81 00 00 31 00 00 00 00 00 0B 63 |
| 59 | 768.84 | 776.13 | 5A 06 00 5C 01 F8 AA |

… (3,874 more rows in the original file)

## bus\_list.xlsx

[Open the file](inputs/bus_list.xlsx) · Excel workbook, 11 KB

**Sheet: Buses**

| Shuttle Meadow Controls, Inc. - MeadowLine panels and buses |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Field service list, M. Bergstrom, pulled 9 Jan 2026. One MP-2 panel = one bus. Cable lengths are as-built totals, main run plus drops. |   |   |   |   |   |   |   |   |   |   |
| Bus ID | Site ID | Site | Town | Dealer | Bus speed | Cable (m) | Remote access | Last visit | Status | Notes |
| MP2-0363 | S101 | Capitol Ridge High School | Wethersfield | Valley Door Systems | 9600 | 640 | yes | 2024-05-05 | active |   |
| MP2-0702 | S101 | Capitol Ridge High School | Wethersfield | Valley Door Systems | 9600 | 710 | yes | 2024-09-15 | active | Panel in IDF 2, key from office |
| MP2-1439 | S101 | Capitol Ridge High School | Wethersfield | Valley Door Systems | 9600 | 290 | yes | 2023-06-18 | active |   |
| MP2-1625 | S101 | Capitol Ridge High School | Wethersfield | Valley Door Systems | 9600 | 200 | yes | 2023-07-06 | active |   |
| MP2-0716 | S102 | Capitol Ridge Middle School | Rocky Hill | Cole Electronic Security | 9600 | 340 | yes | 2025-07-06 | active |   |
| MP2-0947 | S102 | Capitol Ridge Middle School | Rocky Hill | Cole Electronic Security | 9600 | 340 | yes | 2023-03-17 | active | Panel in IDF 2, key from office |
| MP2-1192 | S102 | Capitol Ridge Middle School | Rocky Hill | Cole Electronic Security | 19200 | 290 | yes | 2025-02-25 | active |   |
| MP2-0722 | S103 | Goff Brook Elementary | Wethersfield | Cole Electronic Security | 9600 | 790 | yes | 2023-05-07 | active |   |
| MP2-1480 | S103 | Goff Brook Elementary | Wethersfield | Cole Electronic Security | 9600 | 600 | yes | 2025-02-25 | active |   |
| MP2-0260 | S104 | Dividend Pond Elementary | Rocky Hill | Cole Electronic Security | 9600 | 450 | yes | 2024-07-09 | active |   |
| MP2-1607 | S104 | Dividend Pond Elementary | Rocky Hill | Cole Electronic Security | 9600 | 450 | yes | 2023-04-23 | active |   |
| MP2-0706 | S105 | Capitol Ridge Central Office | Wethersfield | Cole Electronic Security | 9600 | 420 | yes | 2025-01-13 | active |   |
| MP2-0812 | S106 | Tunxis Plain Regional High School | Farmington | Cole Electronic Security | 9600 | 820 | yes | 2024-01-08 | active |   |
| MP2-0860 | S106 | Tunxis Plain Regional High School | Farmington | Cole Electronic Security | 9600 | 280 | yes | 2023-10-01 | active |   |
| MP2-1292 | S106 | Tunxis Plain Regional High School | Farmington | Cole Electronic Security | 9600 | 320 | yes | 2024-06-01 | active | Dealer holds panel key |
| MP2-0287 | S107 | Roaring Brook Academy | Avon | Cole Electronic Security | 9600 | 250 | yes | 2024-09-01 | active |   |
| MP2-0581 | S107 | Roaring Brook Academy | Avon | Cole Electronic Security | 9600 | 260 | yes | 2025-08-18 | active |   |
| MP2-1763 | S108 | Mount Southington Montessori | Southington | Nutmeg Lock &amp; Alarm | 9600 | 730 | yes | 2025-02-13 | active |   |
| MP2-0737 | S109 | Hubbard Park Charter School | Meriden | Cole Electronic Security | 9600 | 260 | yes | 2025-03-06 | active | Call ahead, loading dock only |
| MP2-1241 | S109 | Hubbard Park Charter School | Meriden | Cole Electronic Security | 19200 | 540 | yes | 2023-01-09 | active |   |
| MP2-0736 | S110 | Bradley Field Vocational Center | Windsor Locks | Cole Electronic Security | 9600 | 830 | yes | 2025-03-24 | active |   |
| MP2-1436 | S110 | Bradley Field Vocational Center | Windsor Locks | Cole Electronic Security | 9600 | 60 | yes | 2025-01-04 | active |   |
| MP2-1008 | S111 | Parkville Lofts | Hartford | Valley Door Systems | 9600 | 560 | yes | 2025-04-06 | active |   |
| MP2-1398 | S111 | Parkville Lofts | Hartford | Valley Door Systems | 9600 | 400 | yes | 2023-06-28 | active |   |
| MP2-1252 | S112 | Colt Meadows Apartments | Hartford | Cole Electronic Security | 9600 | 460 | yes | 2025-10-25 | active |   |
| MP2-1751 | S112 | Colt Meadows Apartments | Hartford | Cole Electronic Security | 9600 | 330 | yes | 2024-02-28 | active |   |
| MP2-1640 | S113 | Frog Hollow Senior Housing | Hartford | Nutmeg Lock &amp; Alarm | 9600 | 420 | yes | 2024-08-07 | active |   |
| MP2-0238 | S114 | Asylum Hill Commons | Hartford | Nutmeg Lock &amp; Alarm | 9600 | 620 | yes | 2025-01-13 | active |   |
| MP2-0995 | S114 | Asylum Hill Commons | Hartford | Nutmeg Lock &amp; Alarm | 9600 | 180 | yes | 2024-01-14 | active |   |
| MP2-1761 | S115 | Trout Brook Condominiums | West Hartford | Valley Door Systems | 19200 | 340 | yes | 2025-05-11 | active | Dealer holds panel key |
| MP2-1793 | S116 | Elmwood Square | West Hartford | Valley Door Systems | 9600 | 280 | yes | 2024-11-10 | active |   |
| MP2-1469 | S117 | Cedar Crest Apartments | Newington | Valley Door Systems | 19200 | 490 | yes | 2023-07-25 | active | Panel in IDF 2, key from office |
| MP2-1221 | S118 | Walnut Hill Residences | New Britain | Cole Electronic Security | 9600 | 640 | yes | 2025-08-12 | active |   |
| MP2-1599 | S118 | Walnut Hill Residences | New Britain | Cole Electronic Security | 19200 | 480 | yes | 2024-10-24 | active |   |
| MP2-0710 | S119 | Broad Street Lofts | New Britain | Valley Door Systems | 9600 | 790 | yes | 2023-07-17 | active | Dealer holds panel key |
| MP2-0398 | S120 | Hop Brook Village | Manchester | Valley Door Systems | 9600 | 510 | yes | 2025-12-02 | active | 4.1 beta site since 2 Dec 2025 |
| MP2-1721 | S120 | Hop Brook Village | Manchester | Valley Door Systems | 9600 | 220 | yes | 2025-12-02 | active | 4.1 beta site since 2 Dec 2025 |
| MP2-1260 | S121 | Cheney Mill No. 4 | Manchester | Cole Electronic Security | 9600 | 830 | yes | 2024-03-23 | active |   |
| MP2-1307 | S121 | Cheney Mill No. 4 | Manchester | Cole Electronic Security | 9600 | 610 | yes | 2024-01-02 | active |   |
| MP2-1123 | S122 | Union Pond Housing | Manchester | Valley Door Systems | 19200 | 210 | yes | 2024-05-06 | active |   |
| MP2-1301 | S123 | Farmington Valley Orthopaedics | Avon | Valley Door Systems | 19200 | 170 | yes | 2025-03-01 | active |   |
| MP2-1642 | S124 | Connecticut Retina Partners | Glastonbury | Cole Electronic Security | 19200 | 170 | yes | 2024-07-10 | active | New superintendent, ask for Walter Luna |
| MP2-1017 | S125 | Glastonbury Surgical Suites | Glastonbury | Cole Electronic Security | 9600 | 280 | yes | 2024-05-05 | active |   |
| MP2-1303 | S125 | Glastonbury Surgical Suites | Glastonbury | Cole Electronic Security | 9600 | 320 | yes | 2024-03-03 | active |   |
| MP2-0423 | S126 | Nutmeg Pediatric Dentistry | Newington | Cole Electronic Security | 9600 | 80 | yes | 2024-02-03 | active |   |
| MP2-0648 | S127 | Middletown Dialysis Center | Middletown | Valley Door Systems | 19200 | 390 | yes | 2024-09-25 | active |   |
| MP2-1374 | S128 | South Green Family Health | Hartford | Nutmeg Lock &amp; Alarm | 9600 | 300 | yes | 2025-03-22 | active |   |
| MP2-0721 | S129 | Westlake Behavioral Health | Middletown | Valley Door Systems | 9600 | 390 | yes | 2025-10-16 | active |   |
| MP2-1786 | S129 | Westlake Behavioral Health | Middletown | Valley Door Systems | 9600 | 430 | yes | 2023-05-17 | active |   |
| MP2-0225 | S130 | Naugatuck Valley Imaging | Waterbury | Nutmeg Lock &amp; Alarm | 9600 | 260 | yes | 2024-04-28 | active | Call ahead, loading dock only |
| MP2-1082 | S131 | Town of Cromwell Public Works | Cromwell | Valley Door Systems | 9600 | 320 | yes | 2025-08-19 | active | Alarm company must be put on test first |
| MP2-0703 | S132 | Berlin Town Hall | Berlin | Cole Electronic Security | 9600 | 60 | yes | 2025-02-06 | active |   |
| MP2-1842 | S133 | Portland Police Annex | Portland | Nutmeg Lock &amp; Alarm | 9600 | 340 | yes | 2025-05-18 | active |   |
| MP2-0916 | S134 | Plainville Public Library | Plainville | Valley Door Systems | 9600 | 380 | yes | 2025-10-14 | active | Panel in IDF 2, key from office |
| MP2-1593 | S135 | East Hampton Water Dept | East Hampton | Nutmeg Lock &amp; Alarm | 9600 | 180 | yes | 2025-09-18 | active |   |
| MP2-1094 | S136 | Bloomfield Senior Center | Bloomfield | Cole Electronic Security | 9600 | 420 | yes | 2023-11-19 | active |   |
| MP2-1262 | S137 | Enfield Town Garage | Enfield | Nutmeg Lock &amp; Alarm | 9600 | 290 | yes | 2024-02-24 | active |   |

… (27 more rows in the original file)

## dn\_loader.c

[Open the file](inputs/dn_loader.c) · C file, 6 KB

```
/*
 * dn_loader.c - MeadowLine door node loader
 * Shuttle Meadow Controls, Inc.
 *
 * One source for all node boards. Build with -DHW_REV=1, 2 or 3.
 * Loader version 1.7 is in every DN-1, DN-2 and DN-3 shipped. It has not
 * changed since DN-3 support went in.
 *
 * 2013-06-03  WA   first release, DN-1
 * 2014-11-18  WA   relay state kept through a load, customers complained of
 *                  doors clicking open overnight
 * 2016-08-22  WA   service listen after reset, so a node with a bad app can be
 *                  recovered without opening the wall (RMA 16-0311)
 * 2017-05-09  TT   DN-2
 * 2021-02-26  TT   DN-3
 */
#include <stdint.h>
#include <string.h>
#include "board.h"
#include "bus.h"
#include "flash.h"
#include "crc.h"

#define LOADER_VER        0x0107

#if   HW_REV == 1
  #define APP_BASE        0x00001000u     /* pages 4..61  */
  #define APP_END         0x0000F800u
  #define PAGE_SIZE       1024u
#elif HW_REV == 2
  #define APP_BASE        0x00002000u     /* pages 8..123 */
  #define APP_END         0x0001F000u
  #define PAGE_SIZE       1024u
#elif HW_REV == 3
  #define APP_BASE        0x00004000u     /* bank 1 only  */
  #define APP_END         0x0001F000u
  #define PAGE_SIZE       2048u
#else
  #error "HW_REV"
#endif

#define APP_HDR_MAGIC     0x4D4C4150u     /* "MLAP" */
#define BOOT_REQ          0xB007u
#define LISTEN_MS         3000u
#define IDLE_MS           3000u
#define BLOCK             48u

#define CMD_BOOT_ENTER    0x4F
#define CMD_BOOT_START    0x50
#define CMD_BOOT_DATA     0x51
#define CMD_BOOT_END      0x52
#define RSP_ACK           0x90
#define RSP_NAK           0x91

typedef struct {
    uint32_t magic;
    uint16_t hw;                /* 1, 2, 3                      */
    uint16_t ver;               /* 0x0402 = 4.0.2               */
    uint32_t len;               /* bytes following the header   */
    uint32_t crc;               /* CRC-32 of those bytes        */
} app_hdr_t;

static const node_cfg_t *cfg = (const node_cfg_t *)CFG_BASE;
static app_hdr_t hdr;
static uint32_t  wr;            /* next write offset from APP_BASE */

/* ------------------------------------------------------------------ */

static void ack(uint8_t seq, uint8_t code)
{
    bus_send(cfg->addr, seq, RSP_ACK, &code, 1);
}

static void nak(uint8_t seq, uint8_t code)
{
    bus_send(cfg->addr, seq, RSP_NAK, &code, 1);
}

/* The app writes the relay state to the backup register each time it moves
 * the lock. Backup registers hold as long as the 12 V supply is up. */
static void relay_restore(void)
{
    uint16_t s = BKP->LOCK_STATE;

    gpio_output(PIN_LOCK_RELAY);
    if ((s & 0xFF00u) == 0xA500u)
        gpio_write(PIN_LOCK_RELAY, s & 1u);
    else
        gpio_write(PIN_LOCK_RELAY, 0);
}

static int app_ok(void)
{
    const app_hdr_t *h = (const app_hdr_t *)APP_BASE;

    if (h->magic != APP_HDR_MAGIC)
        return 0;
    if (h->len == 0 || h->len > APP_END - APP_BASE - sizeof *h)
        return 0;
    return crc32((const uint8_t *)(APP_BASE + sizeof *h), h->len) == h->crc;
}

static void jump_app(void)
{
    const uint32_t *v = (const uint32_t *)(APP_BASE + 0x100);

    bus_deinit();
    irq_disable_all();
    vector_base(APP_BASE + 0x100);
    set_msp(v[0]);
    ((void (*)(void))v[1])();
}

static int for_me(const frame_t *f)
{
    return f->addr == cfg->addr || f->addr == BUS_BROADCAST;
}

/* ------------------------------------------------------------------ */

static int do_start(const frame_t *f)
{
    uint32_t a;

    if (f->len != sizeof hdr)
        return 0;
    memcpy(&hdr, f->data, sizeof hdr);
    if (hdr.magic != APP_HDR_MAGIC)
        return 0;
    if (hdr.len == 0 || hdr.len > APP_END - APP_BASE - sizeof hdr)
        return 0;

    flash_unlock();
    for (a = APP_BASE; a < APP_END; a += PAGE_SIZE) {
        flash_erase_page(a);
        wdt_kick();
    }
    wr = sizeof hdr;
    return 1;
}

static int do_data(const frame_t *f)
{
    uint16_t blk;

    if (f->len < 3)
        return 0;
    blk = (uint16_t)(f->data[0] | (f->data[1] << 8));
    if (sizeof hdr + (uint32_t)blk * BLOCK != wr)
        return 0;                               /* out of order, host resends */
    if (wr + (f->len - 2u) > APP_END - APP_BASE)
        return 0;
    flash_program(APP_BASE + wr, &f->data[2], f->len - 2u);
    wr += f->len - 2u;
    return 1;
}

static int do_end(void)
{
    if (crc32((const uint8_t *)(APP_BASE + sizeof hdr), hdr.len) != hdr.crc)
        return 0;
    flash_program(APP_BASE, (const uint8_t *)&hdr, sizeof hdr);
    flash_lock();
    return 1;
}

static void load_loop(void)
{
    frame_t  f;
    uint32_t last = tick_ms();

    for (;;) {
        wdt_kick();
        led_toggle_every(125);

        if (!bus_receive(&f)) {
            if (tick_ms() - last > IDLE_MS && app_ok())
                return;                         /* host went away, app intact */
            continue;
        }
        if (!for_me(&f))
            continue;
        last = tick_ms();

        switch (f.cmd) {
        case CMD_BOOT_ENTER:
            if (f.addr != BUS_BROADCAST)
                ack(f.seq, 0);
            break;
        case CMD_BOOT_START:
            do_start(&f) ? ack(f.seq, 0) : nak(f.seq, 1);
            break;
        case CMD_BOOT_DATA:
            do_data(&f) ? ack(f.seq, 0) : nak(f.seq, 2);
            break;
        case CMD_BOOT_END:
            if (do_end()) {
                ack(f.seq, 0);
                bus_flush();
                return;
            }
            nak(f.seq, 3);
            break;
        default:
            break;                              /* not a loader command */
        }
    }
}

/* ------------------------------------------------------------------ */

int main(void)
{
    frame_t  f;
    uint32_t t0;

    clock_init();
    wdt_init(2000);
    tick_init();
    relay_restore();
    bus_init(cfg->baud);
    led_init();

    if (BKP->BOOT_FLAG == BOOT_REQ || !app_ok()) {
        BKP->BOOT_FLAG = 0;
        load_loop();
    } else {
        t0 = tick_ms();
        while (tick_ms() - t0 < LISTEN_MS) {
            wdt_kick();
            if (bus_receive(&f) && for_me(&f) && f.cmd == CMD_BOOT_ENTER) {
                load_loop();
                break;
            }
        }
    }

    while (!app_ok())
        load_loop();

    jump_app();
    return 0;
}
```

## installed\_nodes\_2026-01-09.csv

[Open the file](inputs/installed_nodes_2026-01-09.csv) · CSV table, 127 KB

| site\_id | bus\_id | addr | serial | hw\_rev | fw\_version | lock\_type | rex\_wiring | mount\_side | door | installed | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S101 | MP2-0363 | 1 | D1-1731-0029 | DN-1 | 3.2.4 | strike FSE | node only | secured | Art wing | 2018-01-26 | active |
| S101 | MP2-0363 | 2 | D1-1508-0752 | DN-1 | 3.6.1 | strike FSE | none | secured | Stair C grade | 2015-05-15 | active |
| S101 | MP2-0363 | 3 | D1-1336-0440 | DN-1 | 3.2.4 | strike FSE | none | secured | Gym east | 2013-12-24 | active |
| S101 | MP2-0363 | 4 | D1-1415-0163 | DN-1 | 3.6.1 | strike FSE | none | secured | Custodial | 2014-10-13 | active |
| S101 | MP2-0363 | 4 | D1-1540-0368 | DN-1 | 3.6.1 | strike FSE | none | secured | Custodial | 2016-03-22 | removed |
| S101 | MP2-0363 | 5 | D1-1332-0279 | DN-1 | 3.2.4 | strike FSE | none | unsecured | Stair B grade | 2014-01-09 | active |
| S101 | MP2-0363 | 5 | D1-1431-0693 | DN-1 | 3.6.1 | strike FSE | none | unsecured | Stair B grade | 2014-11-27 | removed |
| S101 | MP2-0363 | 6 | D1-1511-0299 | DN-1 | 3.6.2 | strike FSE | node only | secured | Music wing | 2015-04-09 | active |
| S101 | MP2-0363 | 7 | D1-1627-0064 | DN-1 | 3.6.2 | strike FSE | node only | unsecured | Auditorium lobby | 2016-11-18 | active |
| S101 | MP2-0363 | 8 | D1-1602-0785 | DN-1 | 3.6.1 | strike FSE | none | secured | Admin suite | 2016-04-01 | active |
| S101 | MP2-0363 | 9 | D1-1532-0636 | DN-1 | 3.2.4 | strike FSE | node only | secured | Library | 2016-02-09 | active |
| S101 | MP2-0363 | 10 | D1-1444-0543 | DN-1 | 3.6.1 | strike FSE | node only | secured | Tech ed shop | 2014-12-02 | active |
| S101 | MP2-0363 | 11 | D1-1510-0467 | DN-1 | 3.6.1 | strike FSE | none | secured | Pool deck | 2015-05-05 | active |
| S101 | MP2-0363 | 12 | D1-1422-0684 | DN-1 | 3.6.1 | strike FSE | none | secured | Boiler room | 2014-07-16 | active |
| S101 | MP2-0363 | 13 | D1-1515-0419 | DN-1 | 3.6.2 | strike FSE | none | secured | Gym west | 2015-08-03 | active |
| S101 | MP2-0363 | 14 | D2-1731-0550 | DN-2 | 4.0.2 | strike FSE | none | unsecured | Cafeteria patio | 2017-12-18 | active |
| S101 | MP2-0363 | 15 | D1-1532-0046 | DN-1 | 3.6.1 | strike FSE | none | secured | Weight room | 2015-10-29 | active |
| S101 | MP2-0363 | 16 | D1-1514-0865 | DN-1 | 3.6.2 | strike FSE | none | secured | Science prep | 2015-07-29 | active |
| S101 | MP2-0363 | 17 | D2-1728-0262 | DN-2 | 3.6.1 | strike FSE | none | unsecured | Cafeteria east | 2017-12-15 | active |
| S101 | MP2-0363 | 18 | D1-1504-0581 | DN-1 | 3.6.1 | strike FSA | none | unsecured | Loading dock | 2015-03-10 | active |
| S101 | MP2-0363 | 19 | D1-1417-0300 | DN-1 | 3.2.4 | strike FSA | none | unsecured | Stair A grade | 2014-10-07 | active |
| S101 | MP2-0363 | 20 | D1-1538-0708 | DN-1 | 3.6.1 | strike FSE | none | secured | Press box | 2015-12-10 | active |
| S101 | MP2-0363 | 21 | D1-1448-0924 | DN-1 | 3.2.4 | strike FSE | none | secured | Server closet | 2014-12-19 | active |
| S101 | MP2-0363 | 22 | D1-1717-0075 | DN-1 | 3.6.1 | strike FSE | none | unsecured | Field house | 2017-07-07 | active |
| S101 | MP2-0363 | 23 | D1-1405-0568 | DN-1 | 3.6.1 | strike FSE | none | secured | Staff lot entry | 2014-06-03 | active |
| S101 | MP2-0363 | 24 | D1-1403-0224 | DN-1 | 3.6.1 | strike FSE | node only | secured | Nurse | 2014-04-17 | active |
| S101 | MP2-0363 | 25 | D1-1346-0839 | DN-1 | 3.6.1 | strike FSE | node only | unsecured | Portable 2 | 2014-01-17 | active |
| S101 | MP2-0363 | 26 | D3-2402-0861 | DN-3 | 4.0.0 | strike FSE | node only | unsecured | Kitchen delivery | 2024-05-07 | active |
| S101 | MP2-0363 | 27 | D1-1617-0820 | DN-1 | 3.6.2 | strike FSE | none | secured | Room corridor 120 | 2016-06-22 | active |
| S101 | MP2-0363 | 28 | D1-1504-0561 | DN-1 | 3.6.2 | strike FSE | node only | unsecured | Bus loop entry | 2015-03-02 | active |
| S101 | MP2-0363 | 29 | D1-1640-0844 | DN-1 | 3.6.1 | strike FSE | none | secured | Storage 114 | 2016-11-25 | active |
| S101 | MP2-0363 | 30 | D1-1603-0107 | DN-1 | 3.6.2 | strike FSE | none | secured | Guidance | 2016-07-12 | active |
| S101 | MP2-0363 | 31 | D1-1649-0298 | DN-1 | 3.6.1 | strike FSE | none | secured | Room corridor 200 | 2017-05-30 | active |
| S101 | MP2-0363 | 32 | D1-1619-0144 | DN-1 | 3.6.2 | strike FSE | none | secured | Room corridor 220 | 2016-09-16 | active |
| S101 | MP2-0702 | 1 | D1-1731-0493 | DN-1 | 3.6.1 | strike FSE | none | secured | Guidance | 2017-09-21 | active |
| S101 | MP2-0702 | 2 | D2-2102-0342 | DN-2 | 4.0.2 | strike FSE | node only | secured | Main office inner | 2021-03-03 | active |
| S101 | MP2-0702 | 2 | D2-1743-0229 | DN-2 | 3.6.1 | strike FSE | node only | secured | Main office inner | 2017-12-07 | removed |
| S101 | MP2-0702 | 3 | D1-1417-0875 | DN-1 | 3.6.1 | strike FSE | node only | unsecured | Loading dock | 2014-05-14 | active |
| S101 | MP2-0702 | 4 | D1-1704-0044 | DN-1 | 3.2.4 | strike FSA | none | secured | Library | 2017-02-13 | active |
| S101 | MP2-0702 | 5 | D1-1627-0153 | DN-1 | 3.6.2 | strike FSE | none | secured | Admin suite | 2016-09-13 | active |
| S101 | MP2-0702 | 6 | D1-1343-0716 | DN-1 | 3.6.2 | strike FSE | node only | secured | Cafeteria east | 2014-01-06 | active |
| S101 | MP2-0702 | 7 | D1-1442-0931 | DN-1 | 3.2.4 | strike FSE | none | secured | Server closet | 2014-12-17 | active |
| S101 | MP2-0702 | 8 | D1-1522-0860 | DN-1 | 3.2.4 | strike FSE | node only | secured | Stair B grade | 2015-07-30 | active |
| S101 | MP2-0702 | 9 | D1-1724-0105 | DN-1 | 3.6.2 | strike FSE | none | secured | Nurse | 2017-09-14 | active |
| S101 | MP2-0702 | 10 | D1-1611-0758 | DN-1 | 3.2.4 | strike FSE | node only | secured | Room corridor 220 | 2016-06-20 | active |
| S101 | MP2-0702 | 11 | D1-1327-0619 | DN-1 | 3.2.4 | strike FSE | none | secured | Room corridor 120 | 2013-09-11 | active |
| S101 | MP2-0702 | 12 | D1-1505-0435 | DN-1 | 3.2.4 | strike FSA | node only | unsecured | Field house | 2015-07-07 | active |
| S101 | MP2-0702 | 13 | D2-2125-0309 | DN-2 | 3.6.1 | strike FSE | node only | secured | Music wing | 2021-12-16 | active |
| S101 | MP2-0702 | 14 | D1-1635-0349 | DN-1 | 3.6.2 | strike FSE | none | secured | Stair C grade | 2016-11-07 | active |
| S101 | MP2-0702 | 15 | D1-1332-0412 | DN-1 | 3.6.1 | strike FSE | node only | secured | Boiler room | 2013-10-11 | active |
| S101 | MP2-0702 | 16 | D1-1639-0151 | DN-1 | 3.6.2 | strike FSE | node only | unsecured | Cafeteria patio | 2016-12-02 | active |
| S101 | MP2-0702 | 17 | D3-2422-0807 | DN-3 | 4.0.0 | strike FSE | node only | secured | Storage 114 | 2024-09-23 | active |
| S101 | MP2-0702 | 18 | D1-1737-0854 | DN-1 | 3.6.2 | strike FSA | none | unsecured | Kitchen delivery | 2017-12-15 | active |
| S101 | MP2-0702 | 19 | D2-1750-0894 | DN-2 | 3.6.1 | strike FSE | none | unsecured | Main entry | 2018-01-05 | active |
| S101 | MP2-0702 | 20 | D1-1410-0313 | DN-1 | 3.6.1 | strike FSE | none | secured | Custodial | 2014-06-26 | active |
| S101 | MP2-0702 | 21 | D1-1333-0601 | DN-1 | 3.2.4 | strike FSE | node only | secured | Tech ed shop | 2013-12-18 | active |
| S101 | MP2-0702 | 22 | D1-1739-0900 | DN-1 | 3.6.2 | strike FSE | none | unsecured | Stair A grade | 2017-11-24 | active |
| S101 | MP2-0702 | 23 | D1-1406-0120 | DN-1 | 3.6.1 | strike FSE | none | secured | Auditorium lobby | 2014-04-04 | active |
| S101 | MP2-0702 | 24 | D1-1348-0064 | DN-1 | 3.6.2 | strike FSE | none | secured | Room corridor 140 | 2014-02-21 | active |

… (1,261 more rows in the original file)

## node\_flash\_and\_crypto\_trials.xlsx

[Open the file](inputs/node_flash_and_crypto_trials.xlsx) · Excel workbook, 8 KB

**Sheet: Flash maps**

| Flash as used by firmware 4.0.2 / loader 1.7, bytes |   |   |   |   |
|---|---|---|---|---|
| Region | DN-1 | DN-2 | DN-3 (bank 1) | Notes |
| Loader region | 4096 | 8192 | 16384 | Starts at address 0 |
| loader 1.7 code in it | 3180 | 3420 | 3610 |   |
| Application region | 59392 | 118784 | 110592 | From the end of the loader region to the config pages |
| application 4.0.2 in it | 54784 | 72704 | 82944 | -Os, link-time optimization on, dead code removed |
| Config pages | 2048 | 4096 | 4096 | Address, rate, lock type, calibration. Last pages of flash / bank |
| Total | 65536 | 131072 | 131072 |   |
| DN-3 bank 2 |   |   | 131072 | Unused today |
| External serial flash |   | 524288 |   | DN-2 only. 262,144 used for the offline event log, rest blank |
| T. Tran, 12 Dec 2025. Sizes from the linker map files. |   |   |   |   |

**Sheet: App modules**

| Application 4.0.2 by module, bytes |   |   |   |
|---|---|---|---|
| Module | DN-1 | DN-2 | DN-3 |
| Startup, HAL, drivers | 9216 | 11840 | 15872 |
| Bus driver and protocol | 6420 | 7180 | 7640 |
| Reader (Wiegand, mag stripe) | 7012 | 8344 | 8920 |
| Lock, REX, door contact logic | 8256 | 9012 | 9436 |
| Offline access list | 9728 | 12288 | 13312 |
| Event log | 4864 | 10752 | 11520 |
| Diagnostics and INFO | 3412 | 5108 | 6760 |
| C library | 5876 | 8180 | 9484 |
| Total | 54784 | 72704 | 82944 |

**Sheet: Crypto trials**

| Trial builds on each board, Dec 2025. Code in bytes, time in milliseconds |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Code sizes add up; nothing below includes another row unless it says so |   |   |   |   |   |   |   |
| Routine | DN-1 code | DN-2 code | DN-3 code | DN-1 time | DN-2 time | DN-3 time | What was timed |
| AES-128, small (encrypt direction) | 880 | 800 | 210 | 0.75 | 0.12 | 0.01 | One 16-byte block. DN-3 uses the AES unit |
| CMAC on top of AES | 410 | 370 | 180 | 2.3 | 0.4 | 0.04 | One bus frame with up to 16 DATA bytes, make or check |
| CCM on top of AES | 700 | 680 | 260 | 3.8 | 0.6 | 0.05 | Same frame, encrypt and tag or check and decrypt |
| SHA-256, small | 920 | 880 | 880 | 11.2 | 2.6 | 1.5 | 1 KB |
| HMAC on top of SHA-256 | 340 | 320 | 320 | 6.8 | 1.9 | 0.9 | One bus frame |
| SHA-512 | 2050 | 1980 | 1980 | 19 | 4.4 | 2.6 | 1 KB |
| ECDSA P-256 verify, small build, needs SHA-256 | 4080 | 3960 | 3960 | 4900 | 1150 | 690 | One verify |
| ECDSA P-256 verify, fast build, needs SHA-256 | 7690 | 7420 | 7420 | 1870 | 260 | 155 | One verify |
| Ed25519 verify, small build, needs SHA-512 | 6380 | 6240 | 6240 | 3800 | 870 | 520 | One verify |
| Loader core: bus receive, page write, start app | 2610 | 2940 | 3020 |   |   |   | Cut down from loader 1.7 |
| Loader core: page write from serial flash, start app, no bus |   | 2180 |   |   |   |   | DN-2 only |
| Session and key handling in the app | 1120 | 1050 | 1050 |   |   |   | Prototype branch, no crypto included |
| Receive an image to serial flash / bank 2 in the app |   | 860 | 790 |   |   |   | Prototype branch |
| Page erase 22 ms and 1 KB program 30 ms on DN-1 and DN-2. DN-3 page is 2 KB: 22 ms and 18 ms. |   |   |   |   |   |   |   |
