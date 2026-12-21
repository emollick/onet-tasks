# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cabinet\_Layout.png

[Open the file](inputs/Cabinet_Layout.png) · picture, 102 KB

Picture, 1190 x 1462 pixels (102 KB).

## Front\_Panels.png

[Open the file](inputs/Front_Panels.png) · picture, 233 KB

Picture, 1360 x 1972 pixels (233 KB).

## Handover\_Notes.docx

[Open the file](inputs/Handover_Notes.docx) · Word document, 39 KB

**Kent Creek Communications**

**Handover notes: Lindqvist Hardware & Rental, six stores**

Project 26-0318 Account 40-22817 July 24, 2026  
From: Martha Tanaka, Field Engineering  
To: Pamela Banks, Director of Store Operations

##### 1. What is there now

Every box has a white number label and every power cord has a matching tag at the battery end: 1 is the ONT (fiber box), 2 the gateway, 3 the PoE switch, 4 the LTE unit, B the UPS. The numbers are also the restart order. Box 4 takes its power from Box 2 over its one cable, so it has no cord and restarts along with Box 2. Phones and ceiling Wi-Fi units take power from Box 3 the same way. Models and locations are in the equipment list.

The old phone adapter is gone. The burglar and fire panels have had their own cellular communicators since changeover and do not depend on our gear. The fax lines were cancelled. The office phone is now an ordinary desk phone.

##### 2. When the main line fails

Box 2 fails over to LTE in about a minute. A call in progress drops and has to be redialed. The INTERNET light on Box 2 goes from green to amber. When the main line has been stable for 5 minutes it goes back by itself, with a gap of about 10 seconds. Nobody in the store does anything either way.

Working on backup: registers, card readers, inventory, rental contracts, desk phones (4 outside calls at once, instead of the usual 10), staff Wi-Fi for scanners and handheld readers.

Held off on backup to save data: guest Wi-Fi, remote camera viewing (cameras keep recording in the store), the training videos, software updates.

Our monitoring sees the failover and opens a ticket within 10 minutes. The store does not have to call. Call us if INTERNET is still amber after 4 hours, or if something on the working list is not working.

Do not restart anything while INTERNET is amber. It cuts a working connection for about a quarter of an hour and does not bring the main line back any sooner.

##### 3. Full restart

For INTERNET blinking red only. Once. If LOS on Box 1 is red, skip it and call us. A restart will not mend glass. Same at Byron if LINK on Box 1 is amber: the radio has power but no signal. Call.

- Pull tagged plugs 3, 2, 1 at the battery. There are no power switches. Leave the battery itself alone. Wait 60 seconds.

- Plug in 1. PON goes solid green within 3 minutes. Byron: LINK goes solid green within 4. If it does not, carry on to Box 2 anyway, since the backup may still come up.

- Plug in 2. INTERNET blinks green while it starts, up to 5 minutes, then goes solid green (main line) or solid amber (backup). Either one is good.

- Plug in 3. Its POWER light is solid in 2 minutes. Phones are back 3 minutes after that and the ceiling units 4 minutes after that.

Counting the 60 seconds off, allow 15 minutes before deciding it has not worked, 16 at Byron. Most of the long outages since June were a second restart on top of a first one that had not finished. If INTERNET is blinking red or dark after that, call. Do not go round again.

##### 4. Other lights on Box 2

- Solid green and one item is out: it is that item. See section 6.

- Solid green and many wired items are out together (all the phones, several registers): restart Box 3 only. Plug out 60 seconds, back in, allow 7 minutes in all. If that does not do it, call.

- Blinking green: starting. Wait 5 minutes.

- Green and amber by turns: loading new software. Never unplug it then. Up to 10 minutes. We schedule these for 2 to 4 a.m. on Tuesdays so you will rarely see one.

- No lights on any box: no power. Look at the battery. If its display is dark, check its wall plug and press its power button once.

##### 5. RESET and the fiber cord

RESET on Box 2 is for our technicians. It returns the box to factory state, which removes the store's setup and the backup with it. Only a technician visit puts it back, which takes about three hours. Never use it.

The thin yellow cord on Box 1 stays plugged in. The end is glass, and dust or a fingertip on it is enough to stop it working. If it does come out, do not look into it, touch the end or push it back in. Call us.

##### 6. One item out

- Desk phone: pull the network cable from the back of the phone, wait 10 seconds, push it in until it clicks. 3 minutes.

- Register: check that the network cable at the back has clicked in. Then Manager \> Restart on the screen. 3 minutes.

- Card reader: lane readers, check the cable. Any reader, hold the power key 5 seconds until the screen goes off, then press it again. 2 minutes. Your own rule about readers showing STORED still applies.

- Ceiling Wi-Fi unit: solid blue is normal. If it is dark or blinking and the others are fine, call. Nobody needs a ladder.

The cabinet is not part of any of these. If the item is still out after that, call, and it will be handled as a normal ticket.

##### 7. Power cut

The battery picks up the cabinet, so phones, Wi-Fi and backup stay up. It beeps every few seconds. That is normal. Run times measured at changeover are in the equipment list. Leave every plug where it is. When the battery runs out it all goes off, and when power returns it all restarts by itself in the right order. Allow 15 minutes (16 at Byron) and then look at Box 2.

##### 8. Phones and 911

If a store's phones have been offline for 2 minutes our voice platform sends its incoming calls to the store cell, and stops when the phones return. Nothing to dial. \*72 and \*73 do nothing now. Someone has to have the store cell in hand and charged.

911 from a desk phone works on the main line and on backup, and gives the dispatcher the store's street address. If the phones are down use any cell phone, and say the address, because a cell phone does not pass on the store address.

##### 9. Store differences

- 01 East State: two switches, 3A and 3B. Where it says Box 3, do both together.

- 03 Loves Park: Box 4 is on the break room wall by the window for signal. Leave it there.

- 04 Belvidere: Box 1 is in the electrical room by receiving on its own small battery. For a full restart pull 3 and 2 at the cabinet, then 1 at the electrical room, wait 60 seconds, plug in 1 and watch PON there, then go back to the cabinet for 2 and 3. Take both keys.

- 05 Freeport: the rental building has its own switch, 3R, under the rental counter on a wall outlet with no battery. If only rental is out, look there first: is it plugged in and is POWER green? If not, plug it in. If it is, unplug it 60 seconds and plug it back. 5 minutes for phones. It does not need restarting along with the main cabinet. In a power cut the rental phones go off at once; use a phone in the main building or a cell.

- 06 Byron: no fiber on that stretch of Blackhawk Dr. The main line is a radio on the roof and Box 1 is its power unit, with one light. Very heavy rain or wet snow can drop it for an hour or so and the store runs on backup. Nobody goes on the roof.

##### 10. Calling us

Kent Creek Business Support, (815) 555-0140, 24 hours, every day. Press 1 for service down. Use a cell phone if the desk phones are out. We ask for the store number, the circuit ID, what INTERNET on Box 2 is doing, what the lights on Box 1 are doing, and whether anything has been restarted. You get a ticket number.

Call-back is within 30 minutes for a store that is down and within 4 hours for anything else. If 30 minutes pass with the store down, call again, give the ticket number and ask for the duty supervisor.

## Light\_Reference\_FE-112.pdf

[Open the file](inputs/Light_Reference_FE-112.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
FE-112 rev 3
Page 1
Customer equipment light reference
Kent Creek Communications, Field Engineering. Document FE-112, revision 3, May 2026. Covers the equipment we install at
business sites.
Corvane 410G optical network terminal
Light
Looks like
Means
POWER
Solid green
Has power
Off
No power
PON
Solid green
Registered on the fiber network
Blinking green
Ranging or registering. Normal for up to 3 minutes after power-up
Off
Not registered
LOS
Off
Normal. Light is being received
Solid or blinking red
Loss of signal. No light on the fiber, or too little: cut, unplugged or dirty
connector
LAN
Solid or blinking green
Connected to the gateway. Blinks with traffic
Off
Gateway off or cable out
Corvane FW-60 radio power unit (fixed wireless sites)
Light
Looks like
Means
LINK
Solid green
Radio has power and is linked to the tower
Blinking green
Radio starting or aligning. Normal for up to 4 minutes after power-up
Solid amber
Radio has power but no link to the tower
Off
No power
Hallmont EG-240 and EG-480 gateway
Light
Looks like
Means
POWER
Solid green
Has power
Off
No power
INTERNET
Solid green
Online, main line in use
Solid amber
Online, cellular backup in use
Blinking red
Offline. Neither main line nor backup available
Blinking green
Starting. Up to 5 minutes
Green and amber alternating
Updating firmware. Up to 10 minutes. Do not remove power
CELL
Solid green
Backup unit ready
Blinking green
Backup unit carrying traffic
Off
Backup unit not ready or not connected
Hallmont CX-5 cellular unit
Light
Looks like
Means
SIGNAL
1 to 3 bars lit
Signal strength. 1 bar is enough to run on
No bars lit
No service, or no power from the gateway

--- page 2 of 2 ---
FE-112 rev 3
Page 2
Hallmont SP-8P, SP-24P and SP-48P PoE switches
Light
Looks like
Means
POWER
Solid green
Ready
Blinking green
Starting. Up to 2 minutes
Solid amber
PoE budget exceeded. Call support
Off
No power
Port lights
Solid or blinking green
Device connected. Blinks with traffic
Off
Nothing connected, or device off
Hallmont W6 ceiling access point
Light
Looks like
Means
Ring
Solid blue
Normal
Blinking blue
Cannot reach the network
Solid amber
Starting. Up to 4 minutes
Off
No power from the switch
Tavox D330 desk phone
Light
Looks like
Means
Screen
Extension number and time
Normal
Registering...
Starting. Up to 3 minutes
No Service
Has power, cannot reach the voice platform
Blank
No power. Cable out, or switch off
Ardent 1000 battery (UPS)
Light
Looks like
Means
Display
ON LINE
Wall power present, battery charging
ON BATTERY, beep every few
seconds
Wall power lost, running on battery
ON BATTERY, continuous tone
Less than 5 minutes left
REPLACE BATTERY
Battery worn. Call support, not urgent
Dark
Off, or fully discharged
```

## Outage\_Guide\_v3.1\_with\_comments.docx

[Open the file](inputs/Outage_Guide_v3.1_with_comments.docx) · Word document, 42 KB

For all Lindqvist stores. Keep in the red binder, tab 4. Replaces v3.0.

| **Version** | **Date**      | **By**    | **What changed**                                   |
|-------------|---------------|-----------|----------------------------------------------------|
| 1.0         | March 2017    | A. Harvey | First issue                                        |
| 2.0         | May 2019      | A. Harvey | Firewall added at all stores                       |
| 3.0         | February 2021 | A. Harvey | Offline card sales added                           |
| 3.1         | November 2022 | A. Harvey | New Stateline phone number. Log form moved to back |

#### 1. About this guide

Too long before it tells anyone what to do. Nobody reads this with customers waiting.The internet connection carries our registers, card readers, inventory, rental contracts and cameras. The purpose of this guide is to give store personnel an understanding of the equipment and the steps to be taken in the event that the internet connection or the telephone lines should become unavailable. Please read the whole guide before an outage happens so that you are familiar with it.

The store manager is responsible for making sure every shift lead knows where the guide and the equipment are.

#### 2. Who to call

| **Who**                      | **For**                                       | **Number**       |
|------------------------------|-----------------------------------------------|------------------|
| Stateline Cable Business     | Internet down, 7 am to 7 pm                   | \(815\) 555-0118 |
| Prairie Bell repair          | Phone lines                                   | \(815\) 555-0103 |
| Ann Harvey, Store Operations | Tell her if you are down more than 30 minutes | \(815\) 555-0151 |

East State: one of my leads called Stateline from this page in July and lost 25 minutes. Kent Creek number needs to be the first thing you see. And they always ask for a circuit number that nobody here knows.Have the store number ready. Use a cell phone if the store phones are out.

#### 3. The equipment

Not true at Belvidere any more. Box 1 is in the electrical room by receiving, not in the cabinet. Two different people have stood at the cabinet looking for it.In the network cabinet in the store office you will find:

- Cable modem: the black box that stands on its edge. Five lights on the front.

- Firewall: the small gray box. One green light.

- Switch: the blue box with all the cables in it.

- Phone adapter: the white box next to the modem. The alarm and fax lines go through it.

- None of these boxes are here now. Could we have pictures? New people can't tell one box from another, and the labels on them now are numbers.Battery: the heavy box at the bottom. Runs everything for about 15 minutes if the power goes out.

#### 4. If the internet is down

Signs: registers show OFFLINE in a yellow bar, card readers say No Connection, web pages will not load.

Restart the equipment:

They do this for everything. One dead phone and the whole store goes off. See the ticket list.1. Unplug every power cord in the cabinet from the battery.

2\. Wait 30 seconds.

3\. Plug in the cable modem. Wait until four lights are on.

4\. Plug in the firewall, then the switch, then the phone adapter.

"A few minutes" is the problem. How long do I wait before I decide it hasn't worked? We pulled it again while it was still coming up. Give a time for each box and what the light should look like.5. Wait a few minutes and try a register.

6\. If it still does not work, repeat steps 1 to 5.

This one cost Loves Park and Freeport three hours each. Martha's note covers it.7. If it still does not work, press and hold the RESET button on the firewall with a paper clip for 10 seconds, then wait 5 minutes.

8\. If it still does not work, call Stateline.

You can restart the equipment any time the internet seems slow.

#### 5. If the phones are down

The store has two phone lines. If callers cannot get through, send the lines to the store cell phone:

1\. Go to the office phone, which is on the alarm line and works when the others do not.

Goes. The new phones forward by themselves, see Martha's note. People still need to know to pick up the store cell.2. Dial \*72, wait for the tone, then dial the store cell phone number.

3\. Wait for someone to answer on the cell phone, then hang up.

4\. When the phones are back, dial \*73 from the same phone to turn forwarding off.

In an emergency call 911 from the office phone.

#### 6. Selling while offline

Sections 6 and 7 are still right apart from the card limit below. Keep the rules as they are. Tidy the layout if you want.The registers keep selling without the internet. They switch to offline by themselves after about a minute and show the yellow OFFLINE bar.

- Cash and checks: ring up as normal.

- Limit is \$200 per sale since the new readers went in this June.Cards: customer must insert or tap. Limit \$100 per sale. The reader stores the sale and shows STORED. Never key in a card number.

- Not available offline: gift cards, house accounts, rental deposits by card, refunds to a card.

- Rentals: write the contract on paper form R-2 and take the deposit in cash or by check.

- Do not turn off a register or a card reader that shows STORED. The sales on it are lost if you do.

- No power: the registers are not on battery. Use the paper sales book, cash only, with the manager's approval.

#### 7. When service comes back

1\. Wait for the yellow OFFLINE bar to clear on every register.

2\. On each register open Manager \> Stored Sales and press Send.

3\. Check that the stored sales count goes to 0. If it does not, leave the register on and call Store Operations.

4\. Enter any paper R-2 contracts and paper sales book entries the same day.

5\. Fill in the outage log and send a copy to Store Operations with the day's paperwork.

#### 8. Store list

Freeport: the rental counter is in its own building with its own little switch, 3R. If only rental is out, the answer is there and not in the office cabinet. Please put that on our page.Store cell phones are kept on the charger at the service desk.

| **No.** | **Store**                                                                                                                            | **Main number**  | **Store cell**   | **Stateline account** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------|------------------|------------------|-----------------------|
| 01      | 6210 E State St, Rockford                                                                                                            | \(815\) 555-0101 | \(815\) 555-0171 | 8841-20117            |
| 02      | 3415 N Main St, Rockford                                                                                                             | \(815\) 555-0102 | \(815\) 555-0172 | 8841-20118            |
| 03      | 5720 N Second St, Loves Park                                                                                                         | \(815\) 555-0105 | \(815\) 555-0173 | 8841-20126            |
| 04      | 1840 N State St, Belvidere                                                                                                           | \(815\) 555-0106 | \(815\) 555-0174 | 8841-20131            |
| 05      | Byron (06) opened in 2023 and was never added. Each store should have its own page instead of this table.1255 W Galena Ave, Freeport | \(815\) 555-0107 | \(815\) 555-0175 | 8841-21440            |

#### 9. Outage log

Keep the form. Add a column for the Kent Creek ticket number.Store no. \_\_\_\_\_\_\_\_ Month \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Copy to Store Operations with the day's paperwork.

| **Date** | **Time down** | **Time back** | **What was down** | **What you did** | **Offline sales? (Y/N)** | **Initials** |
|----------|---------------|---------------|-------------------|------------------|--------------------------|--------------|
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |
|          |               |               |                   |                  |                          |              |

## Portal\_Tickets\_Jun-Aug\_2026.csv

[Open the file](inputs/Portal_Tickets_Jun-Aug_2026.csv) · CSV table, 6 KB

| Ticket | Opened | Store | Store name | Reported by | Type | Subject | What we found | Minutes store was down | Status |
|---|---|---|---|---|---|---|---|---|---|
| 2606-0407 | 2026-06-11 07:18 | 01 | East State | Shift lead | Internet | Registers and phones all down | Store had gone to cell backup at 06:52 (fault on our side) and was trading normally. Caller saw the amber light on Box 2 and unplugged the whole cabinet. Back on backup 07:31, back on fiber 08:20. | 15 | Closed |
| 2606-0421 | 2026-06-12 09:40 | 01 | East State | Manager | Request | Rename ext. 104 to Garden Center | Done. | 0 | Closed |
| 2606-0434 | 2026-06-15 13:05 | 01 | East State | Cashier | Phone | Paint desk phone dead | Whole cabinet had been restarted to fix it, which took registers down too. Cause was a loose cable at the back of the phone. | 15 | Closed |
| 2606-0445 | 2026-06-17 06:41 | 02 | North Main | Shift lead | Internet | Restarted twice, still nothing | Pulled the plugs again after 2 min because the light was still blinking. Box 2 was still starting. Asked caller to leave it. Up 06:58. | 34 | Closed |
| 2606-0458 | 2026-06-18 10:12 | 02 | North Main | Manager | Internet | Guest Wi-Fi off | On cell backup 09:55 to 11:30, planned splice work. Guest Wi-Fi is held off on backup. Registers, readers and phones fine. | 0 | Closed |
| 2606-0465 | 2026-06-22 16:30 | 01 | East State | Shift lead | Internet | Fiber light red after restart | Yellow fiber cord had been pulled out of Box 1 during a restart and left on the cabinet floor. Ran on backup. Tech cleaned and reseated 18:10. | 15 | Closed |
| 2606-0478 | 2026-06-24 08:02 | 03 | Loves Park | Shift lead | Internet | No internet. Held RESET like the binder says | Reset wipes the setup on Box 2, including backup. Tech sent to reload. | 205 | Closed |
| 2606-0485 | 2026-06-26 11:15 | 03 | Loves Park | Manager | Request | Voicemail box for rental desk | Done. | 0 | Closed |
| 2606-0498 | 2026-06-29 14:22 | 02 | North Main | Cashier | Register | Lane 3 register offline | Whole cabinet had been restarted. Cause was lane 3 network cable kicked loose at the register. | 15 | Closed |
| 2607-0131 | 2026-07-01 17:48 | 01 | East State | Shift lead | Power | Power out on E State. Should we unplug anything? | No. Cabinet ran on battery 17:31 to 17:59. Phones stayed up. | 0 | Closed |
| 2607-0136 | 2026-07-07 16:20 | 04 | Belvidere | Manager | Request | Need second charger for store cell | Passed to Lindqvist Store Operations. | 0 | Closed |
| 2607-0148 | 2026-07-08 06:55 | 04 | Belvidere | Shift lead | Internet | Cannot find Box 1 | Box 1 at this store is in the electrical room by receiving, not in the cabinet. Walked caller there, restart done together. Up 07:21. | 38 | Closed |
| 2607-0165 | 2026-07-09 12:30 | 04 | Belvidere | Manager | Internet | Cannot see cameras from my phone | On cell backup 12:10 to 13:05. Remote viewing is held off on backup. Cameras still recording. | 0 | Closed |
| 2607-0172 | 2026-07-10 15:10 | 02 | North Main | Shift lead | Internet | Light went amber, restarted, now all down | Was trading on cell backup until the restart. Came back on backup. Fiber back 15:50. | 15 | Closed |
| 2607-0186 | 2026-07-11 07:05 | 03 | Loves Park | Shift lead | Internet | Restarted 3 times | Each restart cut off before Box 2 had finished starting. Left alone, up 07:22. | 40 | Closed |
| 2607-0191 | 2026-07-15 09:20 | 05 | Freeport | Rental clerk | Internet | Rental building dead, main store OK | Small switch 3R under rental counter unplugged to run a fan. Plugged in, phones back in 5 min. Rental only. | 45 | Closed |
| 2607-0208 | 2026-07-16 07:50 | 04 | Belvidere | Cashier | Phone | \*72 does not work from office phone | Old forwarding codes are not used. Phones had dropped after a restart and calls were already going to the store cell. | 15 | Closed |
| 2607-0225 | 2026-07-17 10:05 | 05 | Freeport | Shift lead | Internet | Rental phones and card reader out | Main cabinet had been restarted first, which took the main store down. Cause was 3R again, plug loose at the wall. | 15 | Closed |
| 2607-0232 | 2026-07-20 18:12 | 03 | Loves Park | Shift lead | Internet | Amber light, then everything down after restart | Was on cell backup and working. Restart cut it off. Back on backup 18:25. | 15 | Closed |
| 2607-0239 | 2026-07-22 07:31 | 06 | Byron | Shift lead | Internet | There is no fiber box here | Correct, Byron has a radio on the roof. Box 1 is the radio power unit. Walked through restart. Up 07:52. | 28 | Closed |
| 2607-0246 | 2026-07-23 11:00 | 06 | Byron | Manager | Request | Change after-hours greeting | Done. | 0 | Closed |
| 2607-0258 | 2026-07-27 13:44 | 05 | Freeport | Rental clerk | Power | Rental building lost power, phones dead | 3R has no battery. Main store not affected. Came back by itself 5 min after power. Rental only. | 22 | Closed |
| 2607-0272 | 2026-07-28 08:15 | 01 | East State | Shift lead | Internet | Down, called the number in the binder first | Binder number is the old cable company. Lost 25 min before calling us. One restart cleared it. | 40 | Closed |
| 2607-0288 | 2026-07-29 14:05 | 02 | North Main | Shift lead | Wi-Fi | Scanners drop at back of store | Ceiling unit at aisle 14 had no light. Unit replaced 7/30. | 0 | Closed |
| 2607-0294 | 2026-07-30 16:20 | 04 | Belvidere | Cashier | Card reader | Lane 2 reader says No Connection | Whole cabinet had been restarted first. Reader restarted with its power key, OK. | 15 | Closed |
| 2608-0049 | 2026-08-01 07:12 | 06 | Byron | Shift lead | Internet | Amber light in heavy rain, restarted | Radio link down in rain, store was on cell backup and working. Restart cut it off. Radio back 09:05. | 16 | Closed |
| 2608-0054 | 2026-08-03 09:33 | 05 | Freeport | Manager | Internet | Pressed RESET, nothing works | Same as 2606-0478. Tech sent to reload Box 2. | 190 | Closed |
| 2608-0064 | 2026-08-04 10:40 | 03 | Loves Park | Shift lead | Internet | Is the internet out? Light is amber | Road crew cut fiber on N Second St. On cell backup 10:31 to 17:15. Store left it alone and traded all day. | 0 | Closed |
| 2608-0079 | 2026-08-05 06:48 | 02 | North Main | Shift lead | Internet | Light blinking, restarted again | Box 2 was still starting. Left alone, up 07:04. | 31 | Closed |
| 2608-0092 | 2026-08-06 15:25 | 04 | Belvidere | Shift lead | Internet | Thin yellow cord came off Box 1 | Unplugged to move a shelf. Store went to backup by itself. Tech cleaned and reseated 17:40. | 0 | Closed |
| 2608-0105 | 2026-08-08 19:05 | 06 | Byron | Manager | Internet | Guest Wi-Fi off during storm | On cell backup 18:40 to 20:10. Normal. | 0 | Closed |
| 2608-0118 | 2026-08-11 17:15 | 05 | Freeport | Shift lead | Power | Power out 52 min | Cabinet battery ran out after 45 min. Everything restarted by itself when power came back. Asked caller to wait and not unplug anything. | 22 | Closed |
| 2608-0130 | 2026-08-12 12:08 | 02 | North Main | Shift lead | Internet | Went amber, restarted, registers down | Was on cell backup and working. Restart cut it off. | 15 | Closed |
| 2608-0147 | 2026-08-13 07:26 | 04 | Belvidere | Shift lead | Internet | Gave up after 3 min and restarted again | Box 2 needs up to 5 min. Left alone, up 07:41. | 29 | Closed |

## Store\_Equipment\_List.xlsx

[Open the file](inputs/Store_Equipment_List.xlsx) · Excel workbook, 9 KB

**Sheet: Stores**

| Store list |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kent Creek Communications   Project 26-0318 Lindqvist Hardware &amp; Rental   Account 40-22817   As installed, issued July 24, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Store | Name | Address (also the 911 address on file) | Main number | Store cell | Circuit ID | Main line | Changeover date | Cabinet location | Cabinet key | Cabinet battery, minutes measured at changeover | Registers | Desk phones | Ceiling Wi-Fi units |
| 01 | East State | 6210 E State St, Rockford, IL 61108 | (815) 555-0101 | (815) 555-0171 | KCC-4022817-01 | Fiber | 2026-06-09 | Store office, 2nd floor, behind the door | Service desk key ring, tag NET | 35 | 6 | 14 | 5 |
| 02 | North Main | 3415 N Main St, Rockford, IL 61103 | (815) 555-0102 | (815) 555-0172 | KCC-4022817-02 | Fiber | 2026-06-16 | Store office, left of the safe | Service desk key ring, tag NET | 50 | 4 | 10 | 4 |
| 03 | Loves Park | 5720 N Second St, Loves Park, IL 61111 | (815) 555-0105 | (815) 555-0173 | KCC-4022817-03 | Fiber | 2026-06-23 | Break room, above the time clock | Service desk key ring, tag NET | 50 | 4 | 9 | 4 |
| 04 | Belvidere | 1840 N State St, Belvidere, IL 61008 | (815) 555-0106 | (815) 555-0174 | KCC-4022817-04 | Fiber | 2026-07-07 | Store office. Box 1 is NOT here, see Equipment | Service desk key ring, tags NET and ELEC | 55 | 4 | 9 | 4 |
| 05 | Freeport | 1255 W Galena Ave, Freeport, IL 61032 | (815) 555-0107 | (815) 555-0175 | KCC-4022817-05 | Fiber | 2026-07-14 | Store office, main building | Service desk key ring, tag NET | 45 | 4 | 11 | 5 |
| 06 | Byron | 230 W Blackhawk Dr, Byron, IL 61010 | (815) 555-0109 | (815) 555-0176 | KCC-4022817-06 | Fixed wireless | 2026-07-21 | Stock room, end of aisle S3 | Service desk key ring, tag NET | 40 | 3 | 7 | 3 |

**Sheet: Equipment**

| Equipment by store |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Kent Creek Communications   Project 26-0318 Lindqvist Hardware &amp; Rental   Account 40-22817   As installed, issued July 24, 2026 |   |   |   |   |   |   |   |
| Store | Label on box | Label text | Model | Location | Power from | Serial no. | Notes |
| 01 | 1 | FIBER BOX | Corvane 410G | Network cabinet | Battery | CVGA4C123B1 |   |
| 01 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEG612DD272 |   |
| 01 | 3A | SWITCH | Hallmont SP-48P | Network cabinet | Battery | HSPD1371C17 | Registers, lane card readers, service desk and paint desk phones |
| 01 | 3B | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSP149D4395 | Garden center, upstairs offices, ceiling Wi-Fi |
| 01 | 4 | CELL BACKUP | Hallmont CX-5 | On top of cabinet | Box 2, through its cable | HCX36B3216F |   |
| 01 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | ARDAEEB975 |   |
| 02 | 1 | FIBER BOX | Corvane 410G | Network cabinet | Battery | CVG729FAE92 |   |
| 02 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEG3D5A4FD1 |   |
| 02 | 3 | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSP2AABFE22 |   |
| 02 | 4 | CELL BACKUP | Hallmont CX-5 | On top of cabinet | Box 2, through its cable | HCX8F219E9C |   |
| 02 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | ARB0EB53F1 |   |
| 03 | 1 | FIBER BOX | Corvane 410G | Network cabinet | Battery | CVG6947CCF2 |   |
| 03 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEG5EC84D8D |   |
| 03 | 3 | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSPBC742547 |   |
| 03 | 4 | CELL BACKUP | Hallmont CX-5 | Break room wall by the window, 12 ft from the cabinet | Box 2, through its cable | HCX70F58904 |   |
| 03 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | ARDBA41ECC |   |
| 04 | 1 | FIBER BOX | Corvane 410G | Electrical room, on the wall by receiving dock door (locked, tag ELEC) | Own small battery under it | CVGCC3FC162 | Own battery runs about 120 min |
| 04 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEG6E53A130 |   |
| 04 | 3 | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSP43B026C4 |   |
| 04 | 4 | CELL BACKUP | Hallmont CX-5 | On top of cabinet | Box 2, through its cable | HCX8BBF33FE |   |
| 04 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | ARFF9243A8 |   |
| 05 | 1 | FIBER BOX | Corvane 410G | Network cabinet | Battery | CVGF506B409 |   |
| 05 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEG28B5B7A7 |   |
| 05 | 3 | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSP67C76FB0 |   |
| 05 | 3R | SWITCH (RENTAL) | Hallmont SP-8P | Rental building, shelf under the rental counter | Wall outlet, no battery | HSP08F86BEB | 3 phones, 1 register, 1 card reader, 1 ceiling Wi-Fi unit in rental building. Fed from Box 3 by buried cable |
| 05 | 4 | CELL BACKUP | Hallmont CX-5 | On top of cabinet | Box 2, through its cable | HCXB2737F6A |   |
| 05 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | AR6F0FB23C |   |
| 06 | 1 | RADIO POWER | Corvane FW-60 power unit | Network cabinet | Battery | CFW6F5DA2CE | No fiber at this store. Cable goes up to the radio on the roof (northeast corner) |
| 06 | 2 | GATEWAY | Hallmont EG-240 | Network cabinet | Battery | HEGC255404E |   |
| 06 | 3 | SWITCH | Hallmont SP-24P | Network cabinet | Battery | HSP4FB44003 |   |
| 06 | 4 | CELL BACKUP | Hallmont CX-5 | On top of cabinet, antenna lead to outside wall | Box 2, through its cable | HCX4D660869 | Usually shows 1 or 2 bars, that is normal here |
| 06 | B | BATTERY | Ardent 1000 | Bottom of cabinet | Wall outlet | AR7A8D41BE |   |
