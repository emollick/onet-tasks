# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Phone\_entries\_061226.txt

[Open the file](output/Phone_entries_061226.txt) · text, 14 KB

```
==============================================================================
SLIM BUTTES RANCH & FARM SUPPLY        Site 4417, CS 1000E, Customer 0
Phone entries to key Friday, June 12, 2026, after the 6 PM close
Built from the June 10 switch prints and the station list revised 6/8/26
==============================================================================

HOW TO READ THIS

  Prompt is on the left, what you type is on the right. Hit return at any
  prompt that isn't listed. Lines starting with * are notes, not entries.

  Blocks in LD 10 and LD 11 use ECHG YES (easy change). The switch then
  asks ITEM over and over instead of walking every prompt. Type the item and
  its value on one line, like  NCOS 3 . A bare return at ITEM ends the block
  and brings back REQ.

  After a KEY item the switch may ask about MARP, CPND or KEY again. Answer
  only if it's listed. Names all get done in Part 6.

  The phone you're changing should be hung up and not on a call.

  Error code (SCH, ESN or similar) or a typo: type **** to drop that block,
  go back into the overlay, and key the block again. If the same code comes
  back, write it down, skip the block, and call the shop.

  Do the parts in order. Inside Part 2 the order matters too. If 2B won't
  take, skip 2F as well. If 2C won't take, skip 2D as well.

  IF YOU RUN OUT OF EVENING: finish the block you're on, do that part's
  check, then jump to PART 7 and save. Don't leave without the save.

  PART 1  Box Elder caller ID (911)   LD 11     3 blocks
  PART 2  Main site desk phones       LD 11    11 blocks
  PART 3  Wall phones                 LD 10     2 blocks
  PART 4  Speed call 14               LD 18     1 block
  PART 5  Area codes 406 and 748      LD 90     2 blocks
  PART 6  Names on the displays       LD 95     5 blocks
  PART 7  Save and log off            LD 43


==============================================================================
PART 1   BOX ELDER CALLER ID (what 911 sees)                            LD 11
==============================================================================
* The last digit on the KEY line is the caller ID entry. 1 sends
* 605-555-2300. These three were on 0, which sends their own number.

  >         LD 11

--- 1A.  2302 Box Elder Office          (punch list 1)
  REQ       CHG
  TYPE      1140
  TN        096 0 00 02
  ECHG      YES
  ITEM      KEY 0 SCR 2302 1

--- 1B.  2303 Box Elder Parts           (punch list 1, not on your list)
  REQ       CHG
  TYPE      1140
  TN        096 0 00 03
  ECHG      YES
  ITEM      KEY 0 SCR 2303 1

--- 1C.  2306 Box Elder Yard            (punch list 1)
  REQ       CHG
  TYPE      1140
  TN        096 0 00 06
  ECHG      YES
  ITEM      KEY 0 SCR 2306 1

  REQ       ****

--- CHECK PART 1
  >         LD 20
* Key the next three lines once for each TN in the table.
  REQ       PRT
  TYPE      TNB
  TN        (TN from the table)

     TN            Look for
     -----------   ------------------------------
     096 0 00 02   KEY  00 SCR 2302 1     MARP
     096 0 00 03   KEY  00 SCR 2303 1     MARP
     096 0 00 06   KEY  00 SCR 2306 1     MARP

  REQ       ****

* The other five Box Elder phones already print with a 1.


==============================================================================
PART 2   MAIN SITE DESK PHONES                                          LD 11
==============================================================================
  >         LD 11

--- 2A.  2200 Front Desk                (punch list 11)
*        Doris button, 2220 to 2202
  REQ       CHG
  TYPE      3904
  TN        004 0 01 00
  ECHG      YES
  ITEM      KEY 3 ADL 16 2202

--- 2B.  2204 Keisha, Office 4          (punch list 2)
*        Makes Office 4 the main phone for 2204. Do this before 2F.
  REQ       CHG
  TYPE      3904
  TN        004 0 01 04
  ECHG      YES
  ITEM      KEY 0 SCR 2204 0
  MARP      YES

--- 2C.  2205 Eric, Office 5            (punch list 4)
*        This phone has Pedro's 2206 on it now. Do this before 2D.
  REQ       CHG
  TYPE      3904
  TN        004 0 01 05
  ECHG      YES
  ITEM      KEY 0 SCR 2205 0
  MARP      YES

--- 2D.  2206 Pedro, Office 6           (punch list 4)
*        This phone has Eric's 2205 on it now.
  REQ       CHG
  TYPE      3904
  TN        004 0 01 06
  ECHG      YES
  ITEM      KEY 0 SCR 2206 0

--- 2E.  2207 Omar, Office 7            (punch list 5 and 6)
*        Long distance, outside forwarding allowed, 16-digit forward number
  REQ       CHG
  TYPE      3904
  TN        004 0 01 07
  ECHG      YES
  ITEM      NCOS 3
  ITEM      CLS CFXA
  ITEM      KEY 19 CFW 16

--- 2F.  2208 AR Desk                   (punch list 2 and 3)
*        Takes 2204 off Keisha's old desk and puts 2208 on it
  REQ       CHG
  TYPE      3904
  TN        004 0 02 03
  ECHG      YES
  ITEM      KEY 0 SCR 2208 0

--- 2G.  2261 Feed & Seed 2             (punch list 9)
*        No answer to voicemail, message light on
  REQ       CHG
  TYPE      3904
  TN        004 0 02 13
  ECHG      YES
  ITEM      FDN 2900
  ITEM      CLS FNA MWA
  ITEM      KEY 16 MWK 2900

--- 2H.  2262 Feed & Seed 3             (punch list 17, extra)
*        Was in no pickup group. Goes in 5, feed and vet.
  REQ       CHG
  TYPE      3904
  TN        004 0 02 14
  ECHG      YES
  ITEM      RNPG 5

--- 2I.  2242 Shipping 3                (punch list 8)
*        Pickup group 3 (parts) to 4 (shipping)
  REQ       CHG
  TYPE      3904
  TN        004 0 03 02
  ECHG      YES
  ITEM      RNPG 4

--- 2J.  2244 Shipping 5                (punch list 8)
*        Right group already, but pickup was turned off on the phone
  REQ       CHG
  TYPE      3904
  TN        004 0 03 04
  ECHG      YES
  ITEM      CLS PUA

--- 2K.  2252 Order Desk 3              (punch list 7)
*        Busy goes to Order Desk 4, not Shipping 4 (2243)
  REQ       CHG
  TYPE      3904
  TN        004 0 03 08
  ECHG      YES
  ITEM      HUNT 2253

  REQ       ****

--- CHECK PART 2
  >         LD 20
* Key the next three lines once for each TN in the table.
  REQ       PRT
  TYPE      TNB
  TN        (TN from the table)

     TN            Ext    Look for
     -----------   ----   ---------------------------------------------
     004 0 01 00   2200   03 ADL 16 2202
     004 0 01 04   2204   KEY  00 SCR 2204 0     MARP
     004 0 01 05   2205   KEY  00 SCR 2205 0     MARP
     004 0 01 06   2206   KEY  00 SCR 2206 0     MARP
     004 0 01 07   2207   NCOS 3,  CFXA in CLS,  19 CFW 16
     004 0 02 03   2208   KEY  00 SCR 2208 0     MARP
     004 0 02 13   2261   FDN 2900,  FNA and MWA in CLS,  16 MWK 2900
     004 0 02 14   2262   RNPG 5
     004 0 03 02   2242   RNPG 4
     004 0 03 04   2244   RNPG 4,  PUA in CLS
     004 0 03 08   2252   HUNT 2253

  REQ       ****

* The name may be missing on 2206 and will be on 2208. Part 6 fixes that.


==============================================================================
PART 3   WALL PHONES                                                    LD 10
==============================================================================
  >         LD 10

--- 3A.  2212 Break Room                (punch list 10)
*        Long distance down to house phone
  REQ       CHG
  TYPE      500
  TN        004 0 04 00
  ECHG      YES
  ITEM      NCOS 0

--- 3B.  2246 Dock West                 (punch list 16, extra)
*        Long distance down to local, same as Dock East
  REQ       CHG
  TYPE      500
  TN        004 0 04 02
  ECHG      YES
  ITEM      NCOS 1

  REQ       ****

--- CHECK PART 3
  >         LD 20
* Key the next three lines once for each TN in the table.
  REQ       PRT
  TYPE      TNB
  TN        (TN from the table)

     TN            Ext    Look for
     -----------   ----   --------
     004 0 04 00   2212   NCOS 0
     004 0 04 02   2246   NCOS 1

  REQ       ****


==============================================================================
PART 4   SPEED CALL                                                     LD 18
==============================================================================
  >         LD 18

--- 4A.  Code 14, Medora Freight        (punch list 15)
*        List 1. New number 701-555-0148 with the 9 and 1 in front.
  REQ       CHG
  TYPE      SCL
  LSNO      1
  STOR      14 917015550148

  REQ       ****

--- CHECK PART 4
  >         LD 20
  REQ       PRT
  TYPE      SCL
  LSNO      1
* Look for   STOR 14  917015550148   and the other 19 codes still there.
  REQ       ****


==============================================================================
PART 5   AREA CODES                                                     LD 90
==============================================================================
  >         LD 90

--- 5A.  Montana, 406                   (punch list 13)
*        Route list 3 (international only) back to 2, same as Wyoming
  REQ       CHG
  CUST      0
  FEAT      NET
  TRAN      AC1
  TYPE      NPA
  NPA       1406
  RLI       2

--- 5B.  Colorado, 748                  (punch list 14)
*        New code, same route list as 970. Note this one is NEW, not CHG.
  REQ       NEW
  CUST      0
  FEAT      NET
  TRAN      AC1
  TYPE      NPA
  NPA       1748
  RLI       2

--- CHECK PART 5  (stay in LD 90)
  REQ       PRT
  CUST      0
  FEAT      NET
  TRAN      AC1
  TYPE      NPA
  NPA       1406
* Look for   NPA  1406   RLI  2

  REQ       PRT
  CUST      0
  FEAT      NET
  TRAN      AC1
  TYPE      NPA
  NPA       1748
* Look for   NPA  1748   RLI  2

  REQ       ****


==============================================================================
PART 6   NAMES ON THE DISPLAYS                                          LD 95
==============================================================================
* Part 2 has to be done first. 2208 can't take a name until it's on a phone.

  >         LD 95

--- 6A.  2208 AR Desk                   (punch list 3)
  REQ       NEW
  TYPE      NAME
  CUST      0
  DN        2208
  NAME      AR Desk
  XPLN      7

--- 6B.  2209 Payroll                   (punch list 12)
  REQ       NEW
  TYPE      NAME
  CUST      0
  DN        2209
  NAME      Payroll
  XPLN      7

--- 6C.  2266 Vet Supply 2              (punch list 12)
  REQ       CHG
  TYPE      NAME
  CUST      0
  DN        2266
  NAME      Vet Supply 2
  XPLN      12

--- 6D.  2305 Box Elder Receiving       (punch list 18, extra)
*        Was spelled Recieving
  REQ       CHG
  TYPE      NAME
  CUST      0
  DN        2305
  NAME      Box Elder Receiving
  XPLN      19

--- 6E.  2206 Pedro Bailey              (punch list 4)
*        Pedro's number was off every phone for a moment between 2C and 2D,
*        and the switch can drop the name when that happens. Print it first.
  REQ       PRT
  TYPE      NAME
  CUST      0
  DN        2206

*        Prints Pedro Bailey:  skip to CHECK PART 6.
*        Prints no name:       key this.
  REQ       NEW
  TYPE      NAME
  CUST      0
  DN        2206
  NAME      Pedro Bailey
  XPLN      12

--- CHECK PART 6  (stay in LD 95)
* With DN left blank this prints every name, same as your June 10 print.
  REQ       PRT
  TYPE      NAME
  CUST      0

     DN     Look for
     ----   -------------------
     2204   Keisha Robinson
     2205   Eric Abernathy
     2206   Pedro Bailey
     2208   AR Desk
     2209   Payroll
     2266   Vet Supply 2
     2305   Box Elder Receiving

  REQ       ****


==============================================================================
PART 7   SAVE AND LOG OFF                                               LD 43
==============================================================================
* Until this runs, everything above is only in memory and a restart wipes it.

  >         LD 43
  .         EDD
* Wait. Don't type anything until it says   DATADUMP COMPLETE
  .         ****

* If it says anything failed, or you never see DATADUMP COMPLETE: stop and
* call the shop. Leave the switch running. Don't restart it or power it down,
* because the changes are live in memory and would be lost.

  >         LOGO
* That logs you off so the door system can have the PC back.


==============================================================================
PHONE TESTS   (nothing to type, do them when people are around)
==============================================================================
* Don't dial 911 as a test.

  [ ] 2302, 2303, 2306   Call a cell phone. It shows 605-555-2300.
  [ ] 2204               Rings in Office 4 only.
  [ ] 2205, 2206         2205 rings Eric (Office 5), 2206 rings Pedro
                         (Office 6).
  [ ] 2208               Rings the AR desk.
  [ ] 2207               Calls out long distance. Forwards to a 605 cell
                         (9, 605, number) and a 307 cell (9, 1, 307, number).
  [ ] 2250 to 2252       With all three busy, a call to 2250 rings 2253.
  [ ] 2242, 2244, 2262   Key 22 picks up a ringing phone in their own group.
  [ ] 2261               No answer goes to voicemail. Leave a message and the
                         light comes on.
  [ ] 2212, 2246         9, 1, 307 and a number gets blocked on both. 2246
                         still calls local.
  [ ] 2200               Doris button rings 2202.
  [ ] 406 and 748        Both go through from a Long distance phone.
  [ ] Speed call 14      Reaches Medora dispatch.
  [ ] 2208, 2209, 2266   Call another desk phone from each. Right name shows.

                                 -- end --
```

## Punch\_list\_061026.xlsx

[Open the file](output/Punch_list_061026.xlsx) · Excel workbook, 8 KB

**Sheet: Punch list**

| Phone punch list, after the June 6 move |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Slim Buttes Ranch &amp; Farm Supply. D. Esposito. Last two columns are for Tri-Butte. |   |   |   |   |   |   |   |
| # | Date | Ext | Who | What's happening | What it should do | Cause | What was changed |
| 1 | 2026-06-08 | 2302, 2306 | Box Elder | Calls out from these two show their own extension number on caller ID. Might be more of them out there, I only tested a few. | Every Box Elder phone should show 605-555-2300. That number is tied to the Box Elder address at 911. | Both phones were on caller ID entry 0, which sends 605-555 plus the extension. 2303 (Parts) was on it too. The other five Box Elder phones are right. | LD 11, key 0 on 2302, 2303 and 2306: caller ID entry 0 to 1. All three now send 605-555-2300. |
| 2 | 2026-06-08 | 2204 | Keisha | Her calls ring in her new office and also at her old desk (the AR desk). | 2204 only in Office 4. | 2204 was put on the Office 4 phone but never taken off the AR desk phone, which was still the main phone for it. | LD 11: Office 4 phone (004 0 01 04) made the main phone for 2204. 2204 taken off the AR desk phone (004 0 02 03). |
| 3 | 2026-06-08 | 2208 | Gloria | AR desk number doesn't work. Dial 2208 and you get fast busy. | 2208 on the AR desk phone, name on the display. | 2208 wasn't on any phone. The AR desk phone still had Keisha's 2204. | LD 11: key 0 on the AR desk phone (004 0 02 03), 2204 to 2208. LD 95: name AR Desk added. |
| 4 | 2026-06-08 | 2205, 2206 | Eric, Pedro | Crossed. Eric's calls ring on Pedro's phone and Pedro's ring on Eric's. | Each guy gets his own number at his new desk. | The numbers were on each other's phones: 2206 in Office 5 and 2205 in Office 6. | LD 11, key 0: Office 5 (004 0 01 05) to 2205, Office 6 (004 0 01 06) to 2206. LD 95: Pedro's name checked, and put back if the swap dropped it. |
| 5 | 2026-06-08 | 2207 | Omar | Can't call long distance. Local is fine. | Long distance like the rest of the offices. | His phone was set to calling level 1 (Local). | LD 11: NCOS 1 to 3 (Long distance). |
| 6 | 2026-06-09 | 2207 | Omar | Can't forward his phone to his cell. Forwards to another extension okay. | Forward to cell, both 605 and 307 numbers. | Two settings: forwarding to outside numbers was off, and the forward key only held 4 digits. | LD 11: CFXD to CFXA (outside forwarding allowed). Key 19, CFW 4 to CFW 16, so both 605 and 307 numbers fit. |
| 7 | 2026-06-09 | 2250 to 2255 | Order desk | When Order Desk 1, 2 and 3 are all busy the call lands on Shipping 4. | Roll 1 through 6 in order, then voicemail. | Order Desk 3 (2252) sent busy calls to 2243, which is Shipping 4. It should be 2253. The rest of the chain was right. | LD 11: HUNT on 2252, 2243 to 2253. |
| 8 | 2026-06-09 | 2242, 2244 | Shipping | Can't pick up each other's calls. 2242 grabs Parts Counter calls instead. On 2244 nothing happens. | Both in with the rest of Shipping. | 2242 was in pickup group 3 (Parts). 2244 was in the right group, but pickup was turned off on the phone. | LD 11: 2242 RNPG 3 to 4. 2244 PUD to PUA (pickup allowed). |
| 9 | 2026-06-09 | 2261 | Feed counter | No answer just rings and rings, never goes to voicemail. If they're on the phone it does go. No message light either. | Voicemail on no answer, message light works. | No answer had nowhere to go and was turned off. Message waiting was off and the message key was blank. Busy was set right, which is why that part worked. | LD 11 on 2261: FDN blank to 2900, FND to FNA, MWD to MWA, key 16 set to MWK 2900. |
| 10 | 2026-06-09 | 2212 | Gloria | Break room phone can call long distance. Somebody called Denver on it Monday. | House phone only. | The phone was set to calling level 3 (Long distance). | LD 10: NCOS 3 to 0 (House). Extensions, 911, 988 and toll free still work. |
| 11 | 2026-06-09 | 2200 | Front desk | Doris button dials 2220, which is her old number. | Dial 2202. | Key 3 still had Doris's old number. | LD 11: key 3 on 2200, ADL 16 2220 to ADL 16 2202. |
| 12 | 2026-06-10 | 2209, 2266 | Gloria | Wrong names on the display. Payroll shows just the number. Vet Supply 2 still says Feed &amp; Seed 4. | Names per the station list. | 2209 never had a name entered. 2266 kept its old one. | LD 95: 2209 name Payroll added. 2266 name Feed &amp; Seed 4 to Vet Supply 2. |
| 13 | 2026-06-10 | all | Order desk | Montana (406) gets fast busy from every phone but Doris's. Started Monday. I was in that screen Saturday. | Same as Wyoming and everybody else with long distance. | 406 was on route list 3, which only the International level can use. Doris is the only one with that level. | LD 90: 1406 RLI 3 to 2, same as 307 (Wyoming). |
| 14 | 2026-06-10 | all | Order desk | Fort Collins customer has a new number in area code 748. Fast busy from every phone, Doris's too. 970 works. | Treat 748 the same as 970. | 748 was never built in the switch. Area codes have to be added one at a time. | LD 90: 1748 added with RLI 2, same as 970. |
| 15 | 2026-06-10 | speed call 14 | Shipping | Medora Freight changed their dispatch number. Code 14 still gets the old one. | 701-555-0148 | Code 14 still had the old number, 701-555-0103. | LD 18: list 1 code 14, 917015550103 to 917015550148. |
| 16 | 2026-06-11 | 2246 | Dock West | Extra, found in the prints. This wall phone can call long distance. | Local only per the station list, same as Dock East. | The phone was set to calling level 3 (Long distance). | LD 10: NCOS 3 to 1 (Local). |
| 17 | 2026-06-11 | 2262 | Feed &amp; Seed 3 | Extra, found in the prints. Can't pick up calls for the feed and vet counters, and they can't pick up its calls. | Pickup group 5 per the station list. | The phone was in pickup group 0, which is no group. | LD 11: RNPG 0 to 5. |
| 18 | 2026-06-11 | 2305 | Box Elder Receiving | Extra, found in the prints. Name on the display is spelled Recieving. | Box Elder Receiving per the station list. | Typo in the name. | LD 95: name corrected to Box Elder Receiving. |
| Columns G and H go with Phone\_entries\_061226.txt, to be keyed Friday 6/12/26. Nothing is changed in the switch until those are keyed and saved. |   |   |   |   |   |   |   |
