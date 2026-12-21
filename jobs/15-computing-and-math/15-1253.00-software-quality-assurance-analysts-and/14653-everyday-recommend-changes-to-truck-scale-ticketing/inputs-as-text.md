# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Beta2\_developer\_notes.txt

[Open the file](inputs/Beta2_developer_notes.txt) · text, 3 KB

```
YARDTICKET 4.0 BETA 2 - DEVELOPER NOTES
Sean Mitchell, March 16, 2026

1. WHAT IS IN THE FOLDER

YardTicket_4.0_beta2_demo.html
    The beta 2 screens as installed at Stony Ridge. Opens in Chrome or Edge.
    Nothing is saved; reload the page to start over. The yellow strip at the
    bottom stands in for the scale: choose a load and press Drive on. There is
    no printer. Tickets Today holds the tickets for Friday, March 13. I put two
    trucks in the In Yard list so you can try it. The Supervisor menu is not
    included.

YardTicket_4.0_beta2_screens.pdf
    Screen pictures from the same build.

StonyRidge_event_log_2026-03-02_to_2026-03-13.csv
    Everything the terminal logged in the ten working days of the trial.

2. READING THE LOG

Oper      VF Fisher, JM Mensah, HO Oliver, BS Snyder
Event     LOGIN, LOGOFF
          TRUCK            truck ID entered
          CUST             customer chosen (again if it was changed)
          PO, PRODUCT      entry filled in
          CAPTURE          weight captured; GROSS or TARE in Detail
          CAPTURE_REFUSED  Capture pressed while the scale was in motion
          HOLD, RECALL     put in the In Yard list, taken back out
          KEY_NOACTION     function key pressed that 4.0 does not use
          SAVE_REFUSED     Save & Print pressed, error 214; missing entry in
                           Detail
          SAVE_OK          ticket saved and printed; product, gross (G),
                           tare (T) and net (N) in Detail
          GROSS_NOTICE     80,000 lb message shown
          CLEAR            Clear pressed. unsaved= is the number of entries
                           thrown away; 0 means the ticket was already saved
          LOCK, UNLOCK     five-minute lock. unsaved= as above
          VOID_OPEN        void box opened
          VOID_CLOSE       void box closed with Cancel
          VOID_OK          ticket voided; reason in Detail
          REPRINT

Ticket time is from TRUCK to the SAVE_OK that follows it, for trucks with a
stored tare. If TRUCK was entered more than once, count from the last one. The
3.6 figure of 34 seconds was measured the same way.

3. WHAT I ALREADY KNOW

- F2 (capture) and F9 (save and print) from 3.6 were not carried over. No
  reason other than time.
- Tab order follows the order the fields were added, not the layout.
- The 80,000 in the gross message is fixed in the code. Max Gross is on the
  truck record but nothing reads it yet.

4. TIME FOR BETA 3

I start beta 3 on Monday, March 23, and have 30 hours for changes that come out
of the trial. Beta 3 goes to Stony Ridge on April 1 and 4.0 is released April 13.
Whatever does not fit goes on the list for 4.1 in June.

Rough sizes, to help with sorting:

  Wording on one screen or one message box ................... 1 hr
  Move, resize or recolor what is already on one screen ...... 2 hr
  Error 214: name the missing entry and put the cursor there . 3 hr
  Tab order and function keys, ticket screen, all together ... 3 hr
  Customer list: change the sort order ....................... 1 hr
  Customer list: find by typing part of the name ............. 6 hr
  Change a check, or add one, at capture, save or Clear ...... 4 hr each
  Change what the ticket screen does after a save ............ 4 hr
  Keep an unfinished ticket through a lock ................... 10 hr
  Remember the last customer for each truck .................. 8 hr
  Dark color scheme .......................................... 12 hr
  Anything with a new screen or a new database column ........ 4.1 or later
```

## Scale\_house\_visit\_notes\_Mar\_10-11.docx

[Open the file](inputs/Scale_house_visit_notes_Mar_10-11.docx) · Word document, 39 KB

#### Scale House Visit Notes

Stony Ridge Stone & Supply, March 10 and 11, 2026  
Notes by Olivia Mason, Installation and Training

I sat behind the operators for both days and wrote down what I saw on live trucks. I did not help unless asked. Times are from the terminal clock. All four operators used release 3.6 for at least a year before the trial and had a 30-minute introduction to 4.0 on February 27.

##### Vernon Fisher (VF), Tuesday March 10, 6:20 to 11:10 a.m.

Eleven years in the scale house. Wears reading glasses. Uses the keyboard for everything he can.

| **Time** | **Ticket** | **What happened**                                                                                                                                                   |
|----------|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6:39     | 52306      | Pressed F2 to take the weight. Nothing happened. Used the mouse. "That was the button on the old one."                                                              |
| 7:13     | 52307      | Truck still rocking. Clicked Capture four times. "Is it broken or is it thinking?" Then pressed F9 to save, waited, and used the mouse.                             |
| 7:16     | 52309      | Error 214. Went back over the truck, the product and the weight before he saw the PO was empty. Customer was Otter Creek.                                           |
| 7:18     | 52310      | Error 214 again on the next truck, Wolcott. PO again. "It could just say so."                                                                                       |
| 7:34     | 52311      | Weight was captured. Went to save and clicked Clear. The whole ticket went blank with the truck still on the scale. Typed it all again. "They are the same button." |
| 9:11     | 52320      | Four more clicks on Capture. Leaned in to within a foot of the monitor to look for the M or S. Did not know what the letters stood for until I told him.            |
| 9:58     | 52322      | Truck is Wolcott's. Chose Hartline Concrete, the next line down in the list. Saw it on the printed ticket, voided it and made 52323.                                |
| 10:15    | 52325      | From Truck ID pressed Tab and landed in Driver. Pressed it three more times to reach Customer. He does this on every ticket.                                        |
|          |            | Asked whether he could just type the weight in when the scale takes too long to settle.                                                                             |

##### Joan Mensah (JM), Tuesday March 10, 11:10 a.m. to close

Three years. Mixes mouse and keyboard.

| **Time** | **Ticket**   | **What happened**                                                                                                                                                                                                                                                                    |
|----------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:14    | 52330, 52331 | Clicked Save & Print. Looked at the screen, the ticket was still there, and the printer across the room had not started. Clicked again. Two tickets printed. Voided 52331.                                                                                                           |
| 11:18    | 52333        | Message that the gross was over 80,000 came up after the ticket had gone to the printer. Told the driver to go back and take some off. Opened the void box, pressed Cancel, cleared the screen and took the next truck. The same truck came back at 11:35 and was ticketed as 52339. |
| 12:14    | 52342        | Entered truck BX17, customer and product, then went out to talk to the loader operator. Screen was locked when she came back, and the ticket was blank after she unlocked it. Started again.                                                                                         |
| 12:21    | 52342        | Over 80,000. Opened the void box and pressed Cancel. Saw the ticket was still good in the list, opened it again and pressed OK. "Cancel what? The ticket or the question?"                                                                                                           |
| 12:38    | 52344        | Opened the customer list and typed G for Genoa. Nothing moved. Scrolled, chose Five Point Builders by mistake, then corrected it. "I don't know anybody's number."                                                                                                                   |

##### Hector Oliver (HO), Wednesday March 11, 6:25 to 11:25 a.m.

Six years. Said he kept reaching for F2 and F9 the first week and has mostly stopped.

| **Time** | **Ticket**   | **What happened**                                                                                                                                                                                       |
|----------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:39     | 52363        | Error 214, PO, Northwood. Then the 80,000 message on a Dussel gravel train. Pressed OK without reading it. "That comes up on every train. They are permitted. I don't look at it any more."             |
| 9:09     | 52369        | EB77 at 53,120. No message. Hector said he thought that truck was only good for 52,000.                                                                                                                 |
| 10:19    | 52375, 52376 | Another gravel train. Pressed OK on the 80,000 message, saw the ticket still on the screen and clicked Save & Print again. Two tickets. Voided 52376, pressing Cancel the first time and OK the second. |
| 10:25    | 52377        | BX14 at 82,340. Message after printing. Voided it (Cancel, then OK again) and sent the truck back.                                                                                                      |
| 10:36    | 52379        | Stepped out while CT03 was on the scale. Locked. Ticket was blank when he unlocked.                                                                                                                     |

##### Bobby Snyder (BS), Wednesday March 11, 11:25 a.m. to close

One year. Fastest of the four. Nearly all mouse.

| **Time** | **Ticket** | **What happened**                                                                                                                     |
|----------|------------|---------------------------------------------------------------------------------------------------------------------------------------|
| 12:35    | 52389      | Captured the weight and clicked Clear instead of Save & Print. Retyped it. "I do that when there's a line."                           |
| 13:25    | 52394      | Truck settling. Clicked Capture four times, then once more.                                                                           |
| 14:08    | 52401      | Vance Utility's load. Chose Rossford Paver & Patio, the next line down. Voided and redone as 52402.                                   |
| 15:04    | 52406      | BX14 at 81,040. Message after printing. Cancel, then OK to void. "If it told me before I printed, he'd never have left the scale."    |
|          |            | Said 3.6 filled in the last customer a truck hauled for and he would like that back. Also asked for a dark screen and a touch screen. |

##### All four

- Every ticket ends with a click on Clear, because the finished ticket stays on the screen after it is saved.

- None of them noticed the "Ticket saved" message at the lower right until I pointed to it.

- All of them like the size of the weight display, the tare filling in by itself, and the In Yard list. Vernon said the In Yard list is the best thing in the new version: "I used to keep that on a clipboard."

## StonyRidge\_event\_log\_2026-03-02\_to\_2026-03-13.csv

[Open the file](inputs/StonyRidge_event_log_2026-03-02_to_2026-03-13.csv) · CSV table, 247 KB

| Seq | Date | Time | Oper | Event | Ticket | Truck | Acct | Detail |
|---|---|---|---|---|---|---|---|---|
| 1 | 03/02/2026 | 06:28:40 | VF | LOGIN |   |   |   |   |
| 2 | 03/02/2026 | 06:33:40 | VF | LOCK |   |   |   | unsaved=0 |
| 3 | 03/02/2026 | 06:37:34 | VF | UNLOCK |   |   |   |   |
| 4 | 03/02/2026 | 06:37:45 | VF | TRUCK |   | HP02 |   |   |
| 5 | 03/02/2026 | 06:38:03 | VF | CUST |   | HP02 | 20068 |   |
| 6 | 03/02/2026 | 06:38:15 | VF | PRODUCT |   | HP02 | 20068 | 411 |
| 7 | 03/02/2026 | 06:38:23 | VF | CAPTURE |   | HP02 |   | GROSS 48340 |
| 8 | 03/02/2026 | 06:38:29 | VF | SAVE\_OK | 52001 | HP02 | 20068 | 411 G48340 T23240 N25100 |
| 9 | 03/02/2026 | 06:38:35 | VF | CLEAR |   |   |   | unsaved=0 |
| 10 | 03/02/2026 | 06:43:35 | VF | LOCK |   |   |   | unsaved=0 |
| 11 | 03/02/2026 | 06:59:33 | VF | UNLOCK |   |   |   |   |
| 12 | 03/02/2026 | 06:59:40 | VF | TRUCK |   | WP06 |   |   |
| 13 | 03/02/2026 | 07:00:07 | VF | CUST |   | WP06 | 10012 |   |
| 14 | 03/02/2026 | 07:00:18 | VF | PRODUCT |   | WP06 | 10012 | SND |
| 15 | 03/02/2026 | 07:00:23 | VF | KEY\_NOACTION |   | WP06 |   | F2 |
| 16 | 03/02/2026 | 07:00:32 | VF | CAPTURE |   | WP06 |   | GROSS 79240 |
| 17 | 03/02/2026 | 07:00:39 | VF | KEY\_NOACTION |   | WP06 |   | F9 |
| 18 | 03/02/2026 | 07:00:44 | VF | SAVE\_REFUSED |   | WP06 | 10012 | E214 PO |
| 19 | 03/02/2026 | 07:01:20 | VF | PO |   | WP06 | 10012 |   |
| 20 | 03/02/2026 | 07:01:26 | VF | SAVE\_OK | 52002 | WP06 | 10012 | SND G79240 T30340 N48900 |
| 21 | 03/02/2026 | 07:01:34 | VF | CLEAR |   |   |   | unsaved=0 |
| 22 | 03/02/2026 | 07:02:14 | VF | REPRINT | 52002 |   |   |   |
| 23 | 03/02/2026 | 07:07:14 | VF | LOCK |   |   |   | unsaved=0 |
| 24 | 03/02/2026 | 07:19:15 | VF | UNLOCK |   |   |   |   |
| 25 | 03/02/2026 | 07:19:23 | VF | TRUCK |   | ST61 |   |   |
| 26 | 03/02/2026 | 07:19:38 | VF | CUST |   | ST61 | 20120 |   |
| 27 | 03/02/2026 | 07:19:49 | VF | PRODUCT |   | ST61 | 20120 | RRC |
| 28 | 03/02/2026 | 07:19:55 | VF | KEY\_NOACTION |   | ST61 |   | F2 |
| 29 | 03/02/2026 | 07:20:03 | VF | CAPTURE |   | ST61 |   | GROSS 75540 |
| 30 | 03/02/2026 | 07:20:11 | VF | SAVE\_OK | 52003 | ST61 | 20120 | RRC G75540 T30600 N44940 |
| 31 | 03/02/2026 | 07:20:17 | VF | CLEAR |   |   |   | unsaved=0 |
| 32 | 03/02/2026 | 07:25:04 | VF | TRUCK |   | HP02 |   |   |
| 33 | 03/02/2026 | 07:25:23 | VF | CUST |   | HP02 | 20068 |   |
| 34 | 03/02/2026 | 07:25:32 | VF | PRODUCT |   | HP02 | 20068 | 411 |
| 35 | 03/02/2026 | 07:25:37 | VF | KEY\_NOACTION |   | HP02 |   | F2 |
| 36 | 03/02/2026 | 07:25:44 | VF | CAPTURE |   | HP02 |   | GROSS 44380 |
| 37 | 03/02/2026 | 07:25:50 | VF | SAVE\_OK | 52004 | HP02 | 20068 | 411 G44380 T23240 N21140 |
| 38 | 03/02/2026 | 07:25:54 | VF | CLEAR |   |   |   | unsaved=0 |
| 39 | 03/02/2026 | 07:30:54 | VF | LOCK |   |   |   | unsaved=0 |
| 40 | 03/02/2026 | 07:32:34 | VF | UNLOCK |   |   |   |   |
| 41 | 03/02/2026 | 07:32:41 | VF | TRUCK |   | KV44 |   |   |
| 42 | 03/02/2026 | 07:33:10 | VF | CUST |   | KV44 | 10182 |   |
| 43 | 03/02/2026 | 07:33:25 | VF | PO |   | KV44 | 10182 |   |
| 44 | 03/02/2026 | 07:33:36 | VF | PRODUCT |   | KV44 | 10182 | 304 |
| 45 | 03/02/2026 | 07:33:43 | VF | KEY\_NOACTION |   | KV44 |   | F2 |
| 46 | 03/02/2026 | 07:33:45 | VF | CAPTURE\_REFUSED |   | KV44 |   | MOTION |
| 47 | 03/02/2026 | 07:33:52 | VF | CAPTURE |   | KV44 |   | GROSS 73980 |
| 48 | 03/02/2026 | 07:34:01 | VF | KEY\_NOACTION |   | KV44 |   | F9 |
| 49 | 03/02/2026 | 07:34:06 | VF | SAVE\_OK | 52005 | KV44 | 10182 | 304 G73980 T30900 N43080 |
| 50 | 03/02/2026 | 07:34:16 | VF | CLEAR |   |   |   | unsaved=0 |
| 51 | 03/02/2026 | 07:39:03 | VF | TRUCK |   | EB77 |   |   |
| 52 | 03/02/2026 | 07:39:13 | VF | CAPTURE |   | EB77 |   | TARE 23360 |
| 53 | 03/02/2026 | 07:39:20 | VF | HOLD |   | EB77 |   |   |
| 54 | 03/02/2026 | 07:44:20 | VF | LOCK |   |   |   | unsaved=0 |
| 55 | 03/02/2026 | 07:46:20 | VF | UNLOCK |   |   |   |   |
| 56 | 03/02/2026 | 07:46:25 | VF | TRUCK |   | GR07 |   |   |
| 57 | 03/02/2026 | 07:46:50 | VF | CUST |   | GR07 | 20003 |   |
| 58 | 03/02/2026 | 07:47:01 | VF | PRODUCT |   | GR07 | 20003 | 411 |
| 59 | 03/02/2026 | 07:47:05 | VF | KEY\_NOACTION |   | GR07 |   | F2 |

… (4,787 more rows in the original file)

## YardTicket\_4.0\_Requirements\_Sec3\_Ticket\_Screen.docx

[Open the file](inputs/YardTicket_4.0_Requirements_Sec3_Ticket_Screen.docx) · Word document, 37 KB

#### YardTicket 4.0 Requirements

Section 3: Ticket Screen  
Maumee Bay Scale & Systems, Inc., Toledo, Ohio  
Revision C, November 14, 2025. Approved: L. Ross. Pilot customer: Stony Ridge Stone & Supply.

##### 3.1 Who uses it and where

Scale house operators at quarries and material yards. One terminal per scale, with a 19-inch monitor (1280 x 1024), keyboard and mouse. The operator usually stands at the window, about three feet from the monitor, and may be wearing gloves. The ticket printer is often on a counter away from the terminal. Most trucks have a stored tare and cross the scale once, loaded.

##### 3.2 Requirements

| **No.** | **Requirement**                                                                                                                                                                             |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.2.1   | The median ticket time for a truck with a stored tare shall be 40 seconds or less. (Release 3.6 at Stony Ridge, October 2025: median 34 seconds.)                                           |
| 3.2.2   | Weights come from the scale indicator. The program shall not capture a weight while the scale is in motion. This follows NIST Handbook 44 and is not a setting.                             |
| 3.2.3   | A manual weight may be entered only from the Supervisor menu with a supervisor PIN, for use when the indicator is out of service. The ticket prints MANUAL WT.                              |
| 3.2.4   | When a truck with a stored tare is entered, the tare shall fill in without operator action.                                                                                                 |
| 3.2.5   | A ticket requires truck, customer, product, gross and tare. Accounts marked PO Required also require a PO or job number.                                                                    |
| 3.2.6   | When a required entry is missing, the program shall tell the operator which one.                                                                                                            |
| 3.2.7   | Every step of an ordinary ticket shall be possible from the keyboard.                                                                                                                       |
| 3.2.8   | The customer list shall show both the account number and the name.                                                                                                                          |
| 3.2.9   | The gross weight shall be compared with the Max Gross on the truck record, or with 80,000 lb where Max Gross is blank.                                                                      |
| 3.2.10  | If the gross is over that limit, the operator shall be warned before the ticket is saved, while the truck is still on the scale. The warning shall not prevent the ticket from being saved. |
| 3.2.11  | Ticket numbers run in sequence and are not reused. A saved ticket cannot be edited or deleted. It can be voided, with a reason, and stays on file as void.                                  |
| 3.2.12  | The terminal shall lock after five minutes without keyboard or mouse input. The period is set by Stony Ridge's own security policy and shall not be lengthened.                             |
| 3.2.13  | All text on the ticket screen shall be readable from three feet, with a contrast ratio of at least 4.5 to 1 against its background.                                                         |

##### 3.3 Not in this release

Touch screen operation, unattended kiosks, a second scale on one terminal, and pricing on the ticket screen.

## YardTicket\_4.0\_beta2\_demo.html

[Open the file](inputs/YardTicket_4.0_beta2_demo.html) · web page, 24 KB

```
YardTicket 4.0 beta 2 (demo) 

  YardTicket  4.0 beta 2  |  Stony Ridge Stone & Supply  |  Scale 1 
  Ticket  Tickets Today  Trucks  
      Operator: DEMO  Lock 

   Scale 1
 0
  LB  S 

   Capture 

   Ticket
 
    Truck ID  

    Hauler  

    Customer     

    PO / Job  

    Product   

    Driver  

    Ship To  

    Remarks  

     Gross (lb)    
  Tare (lb)    
  Net (lb)    
  Net (tons)    

    Hold in Yard    Clear  Save & Print 

   In Yard

   Reprint  Void 
     Ticket  Time  Oper  Truck  Customer  Product  Gross  Tare  Net  Tons  Status 

     Truck ID  Hauler  Type  Stored Tare  Tare Date  Max Gross 

   YardTicket is locked
 Unlock 

  DEMO SCALE  (not part of the program)    Drive on  Drive off
```

## YardTicket\_4.0\_beta2\_screens.pdf

[Open the file](inputs/YardTicket_4.0_beta2_screens.pdf) · PDF, 1.1 MB

```
--- page 1 of 11 ---
Screen 1.  Ticket screen at start
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
1 of 11

--- page 2 of 11 ---
Screen 2.  Truck on scale, weight not yet settled
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
2 of 11

--- page 3 of 11 ---
Screen 3.  Weight captured, ready to save
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
3 of 11

--- page 4 of 11 ---
Screen 4.  Customer list open
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
4 of 11

--- page 5 of 11 ---
Screen 5.  Save & Print pressed with the PO blank (account marked PO Required)
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
5 of 11

--- page 6 of 11 ---
Screen 6.  Immediately after Save & Print
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
6 of 11

--- page 7 of 11 ---
Screen 7.  Two seconds after Save & Print
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
7 of 11

--- page 8 of 11 ---
Screen 8.  Gross message, shown after the ticket is saved and printed
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
8 of 11

--- page 9 of 11 ---
Screen 9.  Tickets Today, one ticket selected
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
9 of 11

--- page 10 of 11 ---
Screen 10.  Void pressed on the selected ticket
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
10 of 11

--- page 11 of 11 ---
Screen 11.  Trucks
YardTicket 4.0 beta 2, Stony Ridge Stone & Supply. Captured March 16, 2026.
11 of 11
```
