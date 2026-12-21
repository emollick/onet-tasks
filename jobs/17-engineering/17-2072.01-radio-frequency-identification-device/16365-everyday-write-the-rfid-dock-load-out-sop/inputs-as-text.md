# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DockTrak\_go-live\_settings.xlsx

[Open the file](inputs/DockTrak_go-live_settings.xlsx) · Excel workbook, 13 KB

**Sheet: Settings**

| DockTrak 4.2 settings, outbound doors |   |   |   |   |
|---|---|---|---|---|
| Plant 1, NW St. Helens Rd. Go-live column frozen 02/09/2026 for go-live 03/09/2026. P. Medina |   |   |   |   |
| Setting | Pilot value (doors 5-6) | Go-live value (doors 5-12) | Unit | What it does |
| ReadTrigger | Entry eye | Entry eye |   | Read starts when a dolly breaks the entry photo-eye. Nothing is read before that. |
| SessionClose | 3 | 2 | s | Read ends this long after the exit eye clears, then the light changes. If a second dolly breaks the entry eye before the read ends, both land in the same read (E14). |
| PendingBlock | On | On |   | While a dolly is showing amber or red, the door will not take a read for any other dolly. |
| TxPower | 30 | 27.5 | dBm | Per antenna port. Turned down for go-live to cut reads from next door and from staged stacks. |
| RSSI\_Floor | -66 | -62 | dBm | Reads weaker than this are thrown out. |
| ShortSmall\_Max | 2 | 2 | trays | Short by this many or fewer is E10. Short by more is E11. |
| RepassLimit | 3 | 1 | re-passes | Re-passes allowed per dolly on E10, E11 and E12. After that the terminal only offers the hand-count buttons. TRAYS CHANGED sets it back to zero for that dolly. |
| LoaderConfirmLimit | none | 2 | per load | How many E10 hand counts a loader badge can confirm on one load. From the next one on, the terminal asks for a Shipping Lead badge. |
| E11\_ConfirmRole | Loader | Shipping Lead |   | Badge needed to confirm a hand count on E11. |
| HoldCheck | Off | On |   | Checks each dolly against the QA hold page (E22). Only runs while the door is talking to the network. It does not run for dollies on paper. |
| DoorCheckRequired | Off | On |   | A load will not open at a door until that door has passed a door check. |
| DoorCheckValid | n/a | 12 | h | How long a passed door check is good for. |
| DoorCheckExpected | n/a | 15 | trays | Tags on each check dolly (DC-A, DC-B), plus the dolly tag. Pass = green at 15 of 15. |
| HandheldLoad | On | On |   | Lets a Shipping Lead switch a load to handheld when the door reader is down but the network is up. Same checks, same codes, result shows on the handheld. Does not need a door check. |
| RepairFlag | Off | On |   | Any dolly closed with reason MT or DN is put on the returns crew tag-repair list automatically. |
| LoadFileCutoff | 05:30 | 05:30 | local | Load file goes to the depots. Anything not entered by then shows up short at receiving. |
| RecordRetention | 2 | 2 | years | Load records, door checks and confirmations. |

**Sheet: Lights and codes**

| Light stack and event codes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Go-live behavior. "Logged reason" is what DockTrak stores when the event is closed out. |   |   |   |   |   |   |   |   |
| Code | Light | Horn | Terminal title | What triggers it | What clears it | Badge | Logged reason | In pilot? |
| none | Flashing blue |   | READING | Dolly is in the portal, read in progress | Read ends |   |   | Y |
| none | Solid green |   | OK | Dolly is on this load, trays read = trays expected | Goes out when the next dolly breaks the entry eye |   |   | Y |
| E10 | Solid amber |   | SHORT 1-2 | Trays read is 1 or 2 under expected | Re-pass matches, or CONFIRM COUNT, or TRAYS CHANGED and new read, or SHIP SHORT | Loader (first 2 per load), then Shipping Lead | MT if confirmed, SH if shipped short | Y |
| E11 | Solid amber |   | SHORT 3+ | Trays read is 3 or more under expected | Same as E10 | Shipping Lead | MT or SH | Y |
| E12 | Solid amber |   | OVER | Trays read is more than expected | Re-pass matches, or CONFIRM COUNT, or TRAYS CHANGED and new read | Shipping Lead to confirm. None for a clean re-pass | ST if confirmed | Y |
| E13 | Solid amber |   | NO DOLLY TAG | Trays read, no dolly tag | Scan the dolly plate or key the number. DockTrak then finishes the checks with the trays it already read and shows the result | Loader | DN | Y |
| E14 | Solid amber |   | TWO DOLLIES | Two dolly tags in one read | Both dollies back out past the entry eye. Read is thrown away. Does not count as a re-pass | None |   | Y |
| E20 | Solid red | 2 s | WRONG LOAD | Dolly belongs to another load. Screen shows its load and door | Dolly backs out past the entry eye. No override | None |   | Y |
| E21 | Solid red | 2 s | ALREADY LOADED | This dolly number is already counted on this load | REMOVE DOLLY, scan the plate, new read | Loader |   | Y |
| E22 | Solid red | 2 s | QA HOLD | Product on the dolly is on the QA hold page | QA releases it on the hold page, then new read. No shipping override | QA Tech |   | N, HoldCheck was off |
| E30 | Flashing red |   | READER FAULT | Reader, antenna or photo-eye not answering. Network is up | Fault clears and door passes a door check, or load is switched to handheld | Shipping Lead for handheld | HH on each dolly read by handheld | Y |
| E31 | Dark |   | OFFLINE | Terminal has lost the network or the server | Connection comes back | Shipping Lead to call paper | PT on each dolly entered from paper | Y |

**Sheet: Terminal**

| Door terminal buttons |   |   |
|---|---|---|
| Same screens on every RFID door. Tap badge when asked. |   |   |
| Button / screen | Who can use it | What it does |
| DOOR CHECK | Shipping Lead | Puts the door in check mode for one pass of the check dolly and logs pass or fail. |
| OPEN LOAD | Loader, Shipping Lead, Shipping Clerk | Scan the load sheet barcode. Opens only at the door the load is assigned to. Shows destination, trailer number, planned dollies and trays. |
| CONFIRM COUNT | Loader or Shipping Lead, see codes | Accepts a dolly as full after a hand count. |
| TRAYS CHANGED | Loader, Shipping Lead | Press after trays are added to or taken off a dolly, before it goes through again. |
| SHIP SHORT | Shipping Lead | Dolly or load goes with fewer trays than planned. Load file carries the real number. |
| REMOVE DOLLY | Loader, Shipping Lead | Takes a dolly off the load count. Press it and scan the plate whenever a dolly comes back off the trailer. |
| HANDHELD | Shipping Lead | Moves the open load to the handheld. |
| CLOSE LOAD | Loader when loaded = planned, otherwise Shipping Lead | Shows the close screen. Asks for the seal number. Prints the load confirmation in the shipping office. |
| REOPEN LOAD | Shipping Lead | Reopens a closed load while the trailer is still on the yard. New seal number needed when it closes again. |
| ASSIGN DOOR (office PC) | Shipping Clerk | Moves a load that has not been opened to a different door. |
| PAPER ENTRY (office PC) | Shipping Clerk | Adds dollies from the paper tally to the load by dolly number and tray count. Dollies that already went green stay as they are. Load closes from this screen if the door is still down. |

**Sheet: Doors**

| RFID doors |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Outbound doors only. Doors 1-4 are inbound and have no readers. "Left" and "right" are facing the trailer. |   |   |   |   |   |   |   |   |   |
| Door | Reader | Host name | Antennas | Terminal and light stack | Dock lock light | Staging lane | Check dolly | Installed | Notes |
| 5 | Zebra FX9600-4 | lbc-p1-dr05 | 4 | Right post | Wall, left of door | Lane 5 | DC-A | 01/12/2026 | Pilot door |
| 6 | Zebra FX9600-4 | lbc-p1-dr06 | 4 | Right post | Wall, left of door | Lane 6 | DC-A | 01/12/2026 | Pilot door |
| 7 | Zebra FX9600-4 | lbc-p1-dr07 | 4 | Right post | Wall, left of door | Lane 7 | DC-A | 02/02/2026 |   |
| 8 | Zebra FX9600-4 | lbc-p1-dr08 | 4 | Right post | Wall, left of door | Lane 8 | DC-A | 02/02/2026 |   |
| 9 | Zebra FX9600-4 | lbc-p1-dr09 | 4 | Right post | Wall, left of door | Lane 9 | DC-B | 02/03/2026 |   |
| 10 | Zebra FX9600-4 | lbc-p1-dr10 | 4 | Right post | Wall, left of door | Lane 10 | DC-B | 02/03/2026 |   |
| 11 | Zebra FX9600-4 | lbc-p1-dr11 | 4 | Right post | Wall, left of door | Lane 11 | DC-B | 02/05/2026 |   |
| 12 | Zebra FX9600-4 | lbc-p1-dr12 | 4 | Left post | Wall, left of door | Lane 12 | DC-B | 02/05/2026 | Building column is in the way on the right, so terminal and light stack are on the left post |

**Sheet: Who to call**

| Who to call, night shift |   |   |   |
|---|---|---|---|
| Nights run 21:30 to 05:30. Job titles for anything posted or controlled, names are for us. |   |   |   |
| Job title | Name | Radio / phone | Calls for |
| Shipping Lead | Walter Morris | Radio 2 | Anything amber or red the loader cannot clear, all paper decisions |
| Shipping Clerk | Logan Maldonado | Radio 2, ext. 4212 | Load sheets, door assignments, paper entry |
| Pick Lead | Marvin Lopez | Radio 4 | Short stacks, extra trays |
| QA Tech (on shift) | rotates | Radio 3 | QA HOLD |
| Night Shipping Supervisor | Marcus Carlson | Radio 2, ext. 4205 | Rejected trailers, dollies that missed their trailer |
| IT help desk | 24 h | ext. 4400 | E30, E31, failed door checks. Give the door number |

## SOP-DST-012\_RevC\_Load-out\_by\_Tray\_Tally.pdf

[Open the file](inputs/SOP-DST-012_RevC_Load-out_by_Tray_Tally.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
LINNTON BAKING
Plant 1, Portland, OR
Load-out by Tray Tally
SOP-DST-012   Rev C
Effective 06/14/2021
Page 1 of 3
Controlled document. Printed copies are for reference only unless stamped.
1. Purpose
To make sure each outbound depot trailer leaves Plant 1 with the dollies and trays on its load sheet, in the right
order, safely loaded and sealed.
2. Scope
Outbound depot trailers at doors 5 through 12, night shift. Does not cover local route trucks, which load at the
north yard, or inbound empties.
3. Responsibilities
Loader: inspects the trailer, counts and loads dollies, secures and seals the load.
Shipping Lead: assigns loaders to doors, checks the QA hold list, settles short and over counts.
Shipping Clerk: prints load sheets, keys tray tallies, files paperwork.
4. Forms
F-DST-014 Tray Tally, one per trailer. Load sheet, printed from the route system. Kept 2 years in the shipping
office.
5. Dock safety and trailer inspection
5.1   Check that the trailer number matches the load sheet.
5.2   Hang the driver's keys on the hook at the door. Keys stay on the hook until the dock lock is released.
5.3   Engage the dock lock. Do not enter the trailer until the inside dock lock light is green.
5.4   If the dock lock will not engage, chock both rear wheels and tell the Shipping Lead before loading.
5.5   Set the dock leveler with the lip fully on the trailer bed.
5.6   Inspect the trailer. It must be clean, dry and free of odor, pests, holes, broken floor boards and loose
debris.
5.7   If the trailer fails inspection, do not load it. Close the dock door and call the Night Shipping Supervisor.
5.8   Push one dolly at a time. Push, do not pull. Keep stacks at 15 trays or fewer.
5.9   Do not stop or stage a dolly on the dock leveler.
6. Counting and loading
6.1   Shipping Lead: check the QA hold list in the shipping office before the first dolly is loaded. Dollies on the
list go to the QA cage.
6.2   Loader: check that the destination on the dolly card matches the load sheet.
6.3   Loader: count the trays on the dolly from bottom to top.
6.4   Loader: write the dolly number and tray count on F-DST-014.
6.5   Loader: load in the order shown on the load sheet, last stop first.
6.6   Loader: if the count does not match the dolly card, stop and call the Shipping Lead.
6.7   Loader: when the last dolly is on, add up the tally and sign it.

--- page 2 of 3 ---
LINNTON BAKING
Plant 1, Portland, OR
Load-out by Tray Tally
SOP-DST-012   Rev C
Effective 06/14/2021
Page 2 of 3
Controlled document. Printed copies are for reference only unless stamped.
6.8   Shipping Clerk: key the totals into the route system.
7. Load security and sealing
7.1   Fit a load bar behind every sixth row of dollies and behind the last row.
7.2   Check that no dolly can roll when pushed by hand.
7.3   Clear everyone out of the trailer and return the dock leveler to its stored position.
7.4   Pull down the trailer's roll door and latch it. Close the dock door.
7.5   Apply a numbered seal to the latch through the seal port. Pull on it to check that it holds.
7.6   Write the seal number on the load sheet.
8. Release
8.1   Shipping Clerk: have the driver sign the load sheet and give the driver a copy.
8.2   Loader: release the dock lock and hand the keys to the driver.
9. Revision history
Rev
Date
Change
A
03/02/2015
First issue
B
09/18/2018
Added trailer inspection items after audit. Seal numbers now recorded
C
06/14/2021
Doors 5-12 only. Stack limit lowered from 16 to 15 trays
Approvals
Name
Title
Signed
Lawrence Spencer
Director of Distribution
L. Spencer 06/09/2021
Marcus Carlson
Night Shipping Supervisor
M. Carlson 06/08/2021
Larry Fields
Food Safety and Quality Manager
L. Fields 06/10/2021
Tyrone Gardner
Safety Manager
T. Gardner 06/08/2021

--- page 3 of 3 ---
LINNTON BAKING
Plant 1, Portland, OR
Load-out by Tray Tally
SOP-DST-012   Rev C
Effective 06/14/2021
Page 3 of 3
Controlled document. Printed copies are for reference only unless stamped.
Attachment: F-DST-014 Tray Tally (rev 06/21)
Load ID:
Trailer no.:
Door:
Depot:
Date:
Loader:
#
Dolly no.
Tray count
OK
#
Dolly no.
Tray count
OK
1
23
2
24
3
25
4
26
5
27
6
28
7
29
8
30
9
31
10
32
11
33
12
34
13
35
14
36
15
37
16
38
17
39
18
40
19
41
20
42
21
43
22
44
Total dollies: ________   Total trays: ________   Loader signature: ________________   Keyed by: ________
Use a second sheet for dollies past 44.
```

## SOP\_Template\_T-DOC-003.docx

[Open the file](inputs/SOP_Template_T-DOC-003.docx) · Word document, 43 KB

#### House rules for SOPs (delete this page)

- Blue italic text is guidance. Delete it as you fill each section in.

- New documents start at Rev A. Status stays DRAFT until every approver has signed.

- Use job titles in the body. Names go only in the approval block.

- Write steps for the person doing them: one action to a step, start with the verb, short words.

- Number steps by section (7.1.1, 7.1.2 and so on) so people can call them out over the radio.

- If a group of steps runs past 12, split it.

- Warnings go before the step they apply to, not after.

- If the document relies on a system setting, list it in section 11 so we know what to revise when IT changes it.

- Door cards and other posted sheets show the SOP number, rev and effective date. They cannot say anything the SOP does not.

Questions: Document Control, ext. 4130.

#### 1. Purpose

Two or three lines. What this procedure makes sure of.

#### 2. Scope

Where, when, which equipment and loads. Say what is not covered and where to find it.

#### 3. Roles

| **Job title** | **What they do in this procedure** |
|---------------|------------------------------------|
|               |                                    |
|               |                                    |
|               |                                    |

#### 4. Terms

Only words a new hire would not know.

| **Term** | **Meaning** |
|----------|-------------|
|          |             |
|          |             |

#### 5. Process flow

Swimlanes, one lane per job title, on this landscape page. Rounded box = start or end, box = step, diamond = decision with every branch labeled. Must be readable printed on letter paper. Put the section 7 to 9 step numbers on the boxes.

#### 6. Equipment and forms

What has to be on hand before starting. Form numbers where there are forms.

#### 7. Procedure

One sub-heading per stage of the work. Name the job title at the start of each stage, or on the step if it changes.

##### 7.1 \[Stage\]

| **Step** | **Who** | **Action** |
|----------|---------|------------|
| 7.1.1    |         |            |
| 7.1.2    |         |            |

##### 7.2 \[Stage\]

| **Step** | **Who** | **Action** |
|----------|---------|------------|
| 7.2.1    |         |            |
| 7.2.2    |         |            |

#### 8. When something is not right

Every alarm, light or message the person can get.

| **What you see** | **What it means** | **What to do** | **Who can clear it** |
|------------------|-------------------|----------------|----------------------|
|                  |                   |                |                      |
|                  |                   |                |                      |

#### 9. When the system is down

Who decides, what to use instead, and how the records get caught up.

#### 10. Records

| **Record** | **Where it is kept** | **How long** |
|------------|----------------------|--------------|
|            |                      |              |
|            |                      |              |

#### 11. System settings this procedure relies on

| **Setting** | **Value** | **Steps affected** |
|-------------|-----------|--------------------|
|             |           |                    |
|             |           |                    |

#### 12. Related documents

Include any document this one replaces.

#### 13. Revision history

| **Rev** | **Date** | **Change** |
|---------|----------|------------|
| A       |          |            |

#### Approvals

| **Name** | **Title** | **Signature** | **Date** |
|----------|-----------|---------------|----------|
|          |           |               |          |
|          |           |               |          |
|          |           |               |          |
|          |           |               |          |

## Walter\_how\_we\_run\_doors\_5\_and\_6.eml

[Open the file](inputs/Walter_how_we_run_doors_5_and_6.eml) · email, 5 KB

```
From: Walter Morris <wmorris@linntonbaking.com>
To: Maxine Holmes <mholmes@linntonbaking.com>
Cc: Marcus Carlson <mcarlson@linntonbaking.com>
Date: Thu, 05 Feb 2026 05:48:12 -0800
Subject: how we really run doors 5 and 6

Maxine,

You asked me to write down how it goes at the pilot doors so whoever writes it up isn't guessing. Here it is in order. Where I give a number that doesn't match Peter's sheet, go with Peter's sheet, he changed a few after the pilot.

START OF SHIFT
I do the door check around 9:30, before any trailer gets opened up. Wipe the photo-eyes and the antenna faces first, dry microfiber only, no spray. Flour gets on everything and when a door acts up it's flour on the eyes more often than not. Look that the yellow hatch is empty. Then DOOR CHECK on the terminal, roll the check dolly through, want green. If it isn't green I wipe it down and look for stray empties and try one more time. If it still isn't green I call IT with the door number and we run that door on the handheld until they fix it. Check dollies go back to the office after, they do NOT go in a trailer (ask me how I know).

Logan prints the load sheets and sets which door each load is on.

OPENING A LOAD
Trailer safety and inspection first, same as always, then scan the barcode on the load sheet. Read the screen: destination and trailer number have to match the sheet. If it says the load belongs to another door, call Logan, he can move it.

LOADING
One dolly at a time out of the lane, load sheet order. Push it through at a normal walk, don't stop in the portal. Blue flashes while it reads. Roll up onto the wait pad and STOP there till the light goes solid. The next guy does not start through until the one ahead has its light and is off the pad. Most of our two-dolly reads were people walking on each other's heels.
Green, go on in the trailer and park it.
New guys mix up the dock lock light on the wall with our light stack. Dock lock has two lamps, ours has four and it's on the portal post. Say that on the card please.
If a dolly comes back off the trailer for any reason (fixing the order, getting a load bar in) hit REMOVE DOLLY and scan the plate, or it screams at you when it goes back on.

WHEN IT ISN'T GREEN
Short: back it all the way out past the yellow line, spin it half way round so the other side faces the light stack, push it through again. That fixes most of them. We were giving it up to three more tries and I can tell you after the first one it hardly ever changes anything. Foil bag garlic bread is the worst for it. Then hand count, bottom to top. If the trays are all there, CONFIRM COUNT. If it's really short I call the Pick Lead on the radio and they bring the trays, then TRAYS CHANGED and back through. If they can't get it to me in 10 minutes I ship it short. Marcus is good with 10.
Over: nearly always somebody parked a dolly or leaned empties in the hatch. Clear it, send it through again. If it's still over, count. Extra tray really on there, take it off, give it to the Pick Lead, TRAYS CHANGED, back through. Count is right, I confirm it.
No dolly tag: don't push it through again, just scan the plate on the side of the dolly or key the number. Then you get your real light.
Two dollies: back both out, send them one at a time.
Wrong load: screen tells you whose it is. Take it to the lane with that door number. If that trailer is already gone it goes in Lane H and you tell Marcus.
Already loaded: if it just came off the trailer, REMOVE DOLLY and scan and go again. If it never came off, stop and get me. We had two dollies with the same plate number one night. Set both aside in Lane H till the numbers are sorted out.
QA hold we never saw because it was turned off. Larry's rule is the dolly goes to the QA cage and you call QA. If QA hasn't let it go by the time the rest is loaded, I close the load short.

Flashing red is the reader itself. Wipe the eyes, if it comes back I run a door check with the load still open and we carry on. If not I switch the load to the handheld. Stand about 4 feet off the stack, pull the trigger, sweep slow top to bottom on one long side and then the other. Handheld shows the same colors and messages. Call IT either way.
Light stack dark and the screen says OFFLINE, stop loading and get me. I give it 10 minutes and then go to paper, the old tray tally. Only the dollies that haven't gone green yet go on the paper. Nothing is checking holds or wrong loads for you on paper so it's the hold list on the office board and the dolly card, the way we used to. Once a trailer is on paper it stays on paper even if the screen comes back, less confusing. Logan keys it after. Depots get their file at 5:30 so it has to be in before that.

CLOSING
Check loaded against planned on the screen BEFORE you pull the trailer door down. Learned that one twice. If it doesn't match, find the dolly or get me. Then load bars, door, seal, same as always, then CLOSE LOAD, key the seal number, tap your badge. Confirmation prints in the office and Logan gets the driver to sign it and gives him a copy, then you release the dock lock and give the keys back.

It's a good system. I complained a lot in January and I take about half of it back.

Walter
```

## dock\_door\_layout.png

[Open the file](inputs/dock_door_layout.png) · picture, 261 KB

Picture, 2100 x 1500 pixels (261 KB).

## pilot\_exceptions\_doors\_5-6.csv

[Open the file](inputs/pilot_exceptions_doors_5-6.csv) · CSV table, 19 KB

| event\_time | door | load\_id | dest | dolly | trays\_expected | trays\_read | code | passes | outcome | badge | reason | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-18 22:27:56 | 5 | L-0118-02 | OLY | D-0256 | 6 | 6 | E13 | 1 | Plate scanned, loaded | B2231 | DN | tag gone from dolly |
| 2026-01-18 22:29:15 | 6 | L-0118-01 | VAN | D-0295 | 15 | 21 | E12 | 2 | Cleared box, cleared on re-pass | B2231 |   | empties leaned on the post |
| 2026-01-18 23:06:16 | 6 | L-0118-01 | VAN | D-0961 | 15 | 15 | E20 | 1 | Moved to its own lane | B2412 |   | was in lane 6 |
| 2026-01-18 23:51:09 | 5 | L-0118-03 | SAL | D-5752 / D-0346 |   | 29 | E14 | 2 | Backed out, sent one at a time | B2231 |   | new guy |
| 2026-01-18 23:53:26 | 5 | L-0118-03 | SAL | D-0029 | 15 | 14 | E10 | 3 | Cleared on re-pass | B2318 |   |   |
| 2026-01-19 00:15:00 | 6 | L-0118-04 | TAC | D-1707 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2318 |   | garlic bread on top |
| 2026-01-19 00:25:25 | 6 | L-0118-04 | TAC | D-1424 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2412 |   |   |
| 2026-01-19 01:25:50 | 5 | L-0118-05 | TCW | D-5152 | 15 | 16 | E12 | 2 | Cleared box, cleared on re-pass | B2231 |   | dolly parked in the box |
| 2026-01-19 01:35:25 | 5 | L-0118-05 | TCW | D-3392 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2390 |   | turned it around |
| 2026-01-19 02:24:08 | 5 | L-0118-07 | AST | D-2436 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2390 | DN |   |
| 2026-01-19 02:57:06 | 6 | L-0118-08 | TDL | D-2631 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2231 |   |   |
| 2026-01-19 03:06:00 | 5 | L-0118-07 | AST | D-3147 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2207 | DN |   |
| 2026-01-19 03:12:18 | 5 | L-0118-07 | AST | D-5526 / D-1140 |   | 29 | E14 | 2 | Backed out, sent one at a time | B2346 |   |   |
| 2026-01-19 22:05:27 | 6 | L-0119-01 | OLY | D-1653 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2390 |   |   |
| 2026-01-19 22:06:52 | 6 | L-0119-01 | OLY | D-4685 | 15 | 14 | E10 | 4 | Hand count right, confirmed | B2207 | MT |   |
| 2026-01-19 22:12:06 | 6 | L-0119-01 | OLY | D-6153 / D-0029 |   | 26 | E14 | 2 | Backed out, sent one at a time | B2318 |   |   |
| 2026-01-19 22:19:34 | 6 | L-0119-01 | OLY | D-3645 / D-4729 |   | 30 | E14 | 2 | Backed out, sent one at a time | B2412 |   |   |
| 2026-01-19 22:25:46 | 6 | L-0119-01 | OLY | D-1855 | 15 | 13 | E10 | 2 | Cleared on re-pass | B2318 |   |   |
| 2026-01-19 22:38:02 | 5 | L-0119-02 | CRV | D-1807 | 12 | 13 | E12 | 3 | Hand count right, confirmed | B1054 | ST |   |
| 2026-01-19 22:47:27 | 6 | L-0119-01 | OLY | D-3898 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2412 | DN |   |
| 2026-01-19 22:47:46 | 5 | L-0119-02 | CRV | D-5745 / D-4045 |   | 30 | E14 | 2 | Backed out, sent one at a time | B2231 |   |   |
| 2026-01-19 23:22:11 | 5 | L-0119-02 | CRV | D-5201 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2318 | DN |   |
| 2026-01-20 00:04:04 | 6 | L-0119-03 | TCW | D-5401 / D-5228 |   | 30 | E14 | 2 | Backed out, sent one at a time | B2412 |   |   |
| 2026-01-20 00:19:44 | 5 | L-0119-04 | SAL | D-5929 / D-5697 |   | 27 | E14 | 2 | Backed out, sent one at a time | B2231 |   |   |
| 2026-01-20 00:35:39 | 6 | L-0119-05 | TDL | D-5596 / D-1810 |   | 30 | E14 | 2 | Backed out, sent one at a time | B2346 |   |   |
| 2026-01-20 00:43:40 | 6 | L-0119-05 | TDL | D-1029 | 15 | 14 | E10 | 4 | Hand count right, confirmed | B2231 | MT | tag cracked |
| 2026-01-20 00:53:42 | 6 | L-0119-05 | TDL | D-4637 | 15 | 12 | E11 | 2 | Cleared on re-pass | B2318 |   | garlic bread |
| 2026-01-20 01:14:39 | 6 | L-0119-05 | TDL | D-3323 | 15 | 15 | E21 | 2 | Removed, sent through again | B2231 |   | had it back out to fix order |
| 2026-01-20 01:17:33 | 6 | L-0119-05 | TDL | D-2946 | 15 | 12 | E11 | 2 | Cleared on re-pass | B2231 |   | foil bags again |
| 2026-01-20 01:48:44 | 5 | L-0119-06 | MFR |   |   |   | E30 |   | Reader back after eyes wiped | B1054 |   | flour on entry eye |
| 2026-01-20 01:50:14 | 6 | L-0119-07 | EUG | D-3977 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2412 | DN |   |
| 2026-01-20 02:02:50 | 5 | L-0119-06 | MFR | D-1182 | 15 | 13 | E10 | 3 | Hand count right, confirmed | B2412 | MT | tag cracked |
| 2026-01-20 03:25:05 | 5 | L-0119-08 | TAC | D-4904 | 15 | 14 | E10 | 3 | Hand count right, confirmed | B2207 | MT |   |
| 2026-01-20 22:11:39 | 6 | L-0120-02 | MFR | D-1569 | 15 | 13 | E10 | 2 | Cleared on re-pass | B2412 |   |   |
| 2026-01-20 22:18:11 | 6 | L-0120-02 | MFR | D-1078 | 15 | 15 | E21 | 2 | Removed, sent through again | B2412 |   | had it back out to fix order |
| 2026-01-20 22:33:33 | 5 | L-0120-01 | BND | D-2785 | 15 | 17 | E12 | 2 | Cleared box, cleared on re-pass | B2231 |   | empties by the portal |
| 2026-01-20 23:45:55 | 5 | L-0120-03 | OLY | D-5791 | 15 | 12 | E11 | 2 | Cleared on re-pass | B2207 |   | garlic bread on top |
| 2026-01-21 00:08:40 | 6 | L-0120-04 | VAN | D-1754 | 11 | 10 | E10 | 3 | Hand count right, confirmed | B2346 | MT |   |
| 2026-01-21 00:15:23 | 6 | L-0120-04 | VAN | D-2377 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2318 | DN |   |
| 2026-01-21 01:14:45 | 5 | L-0120-06 | SAL | D-5311 | 15 | 14 | E10 | 2 | Hand count right, confirmed | B2390 | MT | garlic bread, foil bags |
| 2026-01-21 01:32:19 | 5 | L-0120-06 | SAL | D-1614 | 15 | 21 | E12 | 2 | Cleared box, cleared on re-pass | B2231 |   | empties leaned on the post |
| 2026-01-21 01:35:37 | 6 | L-0120-05 | TCW | D-5752 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2231 |   | garlic bread |
| 2026-01-21 02:26:57 | 6 | L-0120-07 | EUG | D-2174 | 8 | 8 | E13 | 1 | Plate scanned, loaded | B2412 | DN |   |
| 2026-01-21 02:44:59 | 6 | L-0120-07 | EUG | D-1118 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2412 |   |   |
| 2026-01-21 22:27:14 | 6 | L-0121-01 | OLY | D-3257 | 15 | 12 | E11 | 2 | Really short, shipped short | B1054 | SH | waited 10 min, no product |
| 2026-01-21 22:53:21 | 6 | L-0121-01 | OLY | D-2810 | 15 | 15 | E20 | 1 | Moved to its own lane | B2346 |   | was in lane 6 |
| 2026-01-21 23:03:26 | 6 | L-0121-01 | OLY | D-3893 | 15 | 15 | E20 | 1 | Moved to its own lane | B2318 |   | staged wrong |
| 2026-01-21 23:13:19 | 6 | L-0121-01 | OLY | D-3489 | 15 | 15 | E20 | 1 | Moved to its own lane | B2390 |   |   |
| 2026-01-22 00:16:31 | 6 | L-0121-03 | AST | D-4092 | 14 | 14 | E13 | 1 | Plate scanned, loaded | B2412 | DN |   |
| 2026-01-22 00:43:47 | 6 | L-0121-03 | AST | D-3627 / D-2357 |   | 26 | E14 | 2 | Backed out, sent one at a time | B2346 |   |   |
| 2026-01-22 01:38:45 | 5 | L-0121-05 | SAL | D-1646 | 15 | 13 | E10 | 2 | Cleared on re-pass | B2318 |   | garlic bread, foil bags |
| 2026-01-22 02:20:47 | 6 | L-0121-06 | EUG | D-0309 | 15 | 15 | E21 | 2 | Removed, sent through again | B2207 |   |   |
| 2026-01-22 03:12:08 | 5 | L-0121-07 | TDL | D-5314 / D-1233 |   | 30 | E14 | 2 | Backed out, sent one at a time | B2318 |   |   |
| 2026-01-22 03:22:19 | 5 | L-0121-07 | TDL | D-3718 | 13 | 13 | E13 | 1 | Plate scanned, loaded | B2207 | DN |   |
| 2026-01-22 03:33:34 | 6 | L-0121-08 | CRV | D-1626 | 15 | 14 | E10 | 2 | Cleared on re-pass | B2207 |   | turned it around |
| 2026-01-22 22:01:08 | 5 | L-0122-01 | EUG | D-2044 | 15 | 15 | E13 | 1 | Plate scanned, loaded | B2346 | DN |   |
| 2026-01-22 22:07:09 | 5 | L-0122-01 | EUG | D-4701 | 10 | 9 | E10 | 2 | Really short, topped up by pick | B1054 |   | 1 white sandwich |
| 2026-01-22 22:29:17 | 5 | L-0122-01 | EUG | D-3117 | 12 | 12 | E13 | 1 | Plate scanned, loaded | B2346 | DN | plate dirty, keyed it |
| 2026-01-22 22:38:14 | 6 | L-0122-02 | TAC | D-1788 | 15 | 17 | E12 | 2 | Cleared box, cleared on re-pass | B2231 |   | empties by the portal |

… (136 more rows in the original file)

## terminal\_screen\_E10.png

[Open the file](inputs/terminal_screen_E10.png) · picture, 91 KB

Picture, 1280 x 800 pixels (91 KB).

## terminal\_screen\_close\_load.png

[Open the file](inputs/terminal_screen_close_load.png) · picture, 84 KB

Picture, 1280 x 800 pixels (84 KB).
