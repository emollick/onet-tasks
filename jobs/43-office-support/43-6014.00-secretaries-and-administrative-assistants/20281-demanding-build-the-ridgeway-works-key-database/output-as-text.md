# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ridgeway\_Cover\_Memo\_2026-08-20.docx

[Open the file](output/Ridgeway_Cover_Memo_2026-08-20.docx) · Word document, 38 KB

**Harlow-Bryce Building Services, Inc.** Memo

**To:** Diana Schultz, Property Manager, Stonebridge Flats Realty, LLC

**From:** Grace Vasquez, Ridgeway site office

**Cc:** John Thompson, Account Manager

**Date:** August 20, 2026

**Subject:** Ridgeway Works: cylinders to change on August 24, as of close of business August 14, 2026

**Plan on 77 cylinders, at 72 doors.** If master key AE-3 is back and you have signed for it before the work starts, the number is 55 cylinders at 51 doors.

##### What is behind the number

We have been given 339 keys since December 2019. Under section K‑3, 321 are accounted for and 18 are missing. Three of the 18 (AB6-4, AC3-2, SKD2-3) open nothing now because their cylinders were already changed. I found earlier loss reports to you for only five: AC-4, AB3-4, AB6-4, AJ1-17 and SKD2-3. Please take this memo as our report on the rest. The 15 that still open doors are:

| **Missing key**         | **What happened**                                                                                                                                                           | **Cylinders** |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| AE-3, Building 6 master | The holder, 5707, is away from work and says by phone that it is at home. Nobody saw it in the count.                                                                       | 22            |
| AJ1-11, AJ1-17, AJ1-22  | AJ1-17 was on the ring stolen in November 2024; the others never came back. They open all 16 janitor closets, which you left alone in 2024. Section K‑5 now calls for them. | 16            |
| AA5-4, AA7-5            | One never came back, one lost in 2021. Includes the Building 1 lobby doors.                                                                                                 | 9             |
| AB3-4                   | Lost June 2025. Re-core was quoted but not approved. Includes the Building 2 entrance.                                                                                      | 6             |
| AF4-3                   | Was on the stolen ring. Our 2024 loss report named AG3-2 by mistake; that key is in our cabinet. Includes the Building 7 entrance.                                          | 6             |
| AD1-3                   | Lost August 13, after the count. Includes the Building 5 entrances.                                                                                                         | 4             |
| AG6-3                   | Logged back in on May 22, but not in the cabinet or with anyone in the count.                                                                                               | 3             |
| AL4-2                   | Issued in 2022, never came back.                                                                                                                                            | 3             |
| AC-4                    | Lost March 2022. Opens only 3-118 and 3-M1, which were never re-cored.                                                                                                      | 2             |
| AD4-2                   | Issued in 2024, never came back.                                                                                                                                            | 2             |
| AH2-3                   | Broken in February. The locksmith has the head; the blade was not found.                                                                                                    | 2             |
| AH4-2                   | Logged as left at your front desk in October 2025. No signed receipt.                                                                                                       | 2             |
| **Total**               |                                                                                                                                                                             | **77**        |

##### What you need to decide or arrange

1.  **AE-3, by Friday.** The holder has agreed to let someone pick it up. Once we bring it to you, your signed receipt takes off 22 cylinders. Please also look for AH4-2, logged as left at your front desk on October 14, 2025; a receipt for it takes off 2 more. The locksmith can then skip the Rekey rows that list only AE-3 or AH4-2.

2.  **Fire department boxes.** Changing 5-100 means AD1 \#6 in the Building 5 box will no longer work. Please book the Fire Department to swap it that day. The same goes for AE1 \#5 at Building 6 if AE-3 is not back. The Building 1 box is fine if the new cylinders stay under master A.

3.  **Two doors left over from 2022.** Nobody let the locksmith into 3-118 on either visit, so the tenant needs notice. The lock on 3-M1 is seized and needs a new mortise case. I found no quote for it.

4.  **New keys.** 50 keys we hold, 24 of them AJ1, will stop working when their cylinders change, and so will any your tenants have. It will be more if Building 6 is changed. New ones need to be ordered now and handed out that day. Section K‑5 has us pay for cylinders but does not mention keys or the mortise case, so you and John need to settle those.

5.  **A key with no stamp.** Employee 6619 has one that works 2-206. It is on no locksmith record, so it is not in the workbook or in the 77. I suggest we hand it to you and the locksmith reads the cuts before starting Building 2. It may be an AB4 copy or a master, and you would then decide whether to add doors.

6.  **Alarm codes.** Four of our log entries had alarm or panel codes written in, for Buildings 3, 5, 9 and 12. I left them out of the workbook. Please have those codes changed.

7.  **Who gets the workbook, and when.** It shows which doors missing keys open. I suggest the bidders get it only after the cylinders are changed.

## Ridgeway\_Key\_Database\_2026-08-14.xlsx

[Open the file](output/Ridgeway_Key_Database_2026-08-14.xlsx) · Excel workbook, 111 KB

**Sheet: Fields**

| Table | Field | What goes in it |
|---|---|---|
| Doors | DoorNo | As on the schedule. One row per door that exists today. |
| Doors | Bldg |   |
| Doors | Location |   |
| Doors | Cyls | Number of cylinders on the door. |
| Doors | KeysetToday | What the cylinder is keyed to on the report date. |
| Doors | OperatedBy | Every key symbol that turns it today. Separate with semicolons. |
| Doors | LastWO | Work order that last changed it. Blank if as built. |
| Keys | KeyID | Symbol, hyphen, copy number, such as AB4-3. One per actual key, never repeated. |
| Keys | Symbol |   |
| Keys | CopyNo |   |
| Keys | DateCut |   |
| Keys | Status | Held, Cabinet, Fire box, Returned to owner, Destroyed, or Unaccounted. |
| Keys | HolderNo | Who has it. If Unaccounted, the last person known to have had it. Roster Emp No. If the person has no Emp No, use F and the Former No, such as F3120. |
| Keys | RingNo | If it is on a ring. |
| Keys | LastProof | Date of the latest paper that shows where the key is, or was. |
| Keys | Source | Which paper. |
| Keys | DoorsOpened | How many doors it opens on the report date. |
| Keys | Note |   |
| Movements | MoveNo | Your own running number. |
| Movements | Date |   |
| Movements | KeyOrRing | KeyID, or ring number. Leave a ring as one line. |
| Movements | Action |   |
| Movements | EmployeeNo | Same rule as HolderNo. |
| Movements | SourceLine | Ledger line or KeyDesk TxnID. |
| Movements | Remark |   |
| Rekey | DoorNo |   |
| Rekey | Cyls |   |
| Rekey | KeysetToday |   |
| Rekey | MissingKeyIDs | Every unaccounted key that opens it today. |
| Movements | (table) | Both logs in one table. Each time a key or ring changed hands, once. |
| Rekey | (table) | One row per door the locksmith has to change. |

**Sheet: Doors**

| DoorNo | Bldg | Location | Cyls | KeysetToday | OperatedBy | LastWO |
|---|---|---|---|---|---|---|
| 1-100 | 1 | Main lobby entrance, pair | 2 | XAA1 | A; AA; AA1; AA2; AA3; AA4; AA5; AA6; AA7; AA8; AA9; AA11 | H26-0498 |
| 1-102 | 1 | Copy room | 1 | AA4 | A; AA; AA4 |   |
| 1-104 | 1 | File room | 1 | AA8 | A; AA; AA8 |   |
| 1-106 | 1 | Copy room | 1 | AA3 | A; AA; AA3 |   |
| 1-108 | 1 | File room | 1 | AA2 | A; AA; AA2 |   |
| 1-112 | 1 | Office | 1 | AA6 | A; AA; AA6 |   |
| 1-114 | 1 | Storage | 1 | AA6 | A; AA; AA6 |   |
| 1-116 | 1 | Office | 1 | AA8 | A; AA; AA8 |   |
| 1-117 | 1 | Janitor closet | 1 | AK1 | A; AK1 | H26-0498 |
| 1-118 | 1 | Training room | 1 | AA2 | A; AA; AA2 |   |
| 1-122 | 1 | Open office | 1 | AA7 | A; AA; AA7 |   |
| 1-124 | 1 | Conference room | 1 | AA7 | A; AA; AA7 |   |
| 1-126 | 1 | File room | 1 | AA3 | A; AA; AA3 |   |
| 1-130 | 1 | Office | 1 | AA10 | A; AA; AA10 |   |
| 1-201 | 1 | Office | 1 | AA9 | A; AA; AA9 |   |
| 1-203 | 1 | Office | 1 | AA10 | A; AA; AA10 |   |
| 1-205 | 1 | Break room | 1 | AA3 | A; AA; AA3 |   |
| 1-207 | 1 | Suite entry | 1 | AA4 | A; AA; AA4 |   |
| 1-210 | 1 | Break room | 1 | AA11 | A; AA; AA11 | H26-0498 |
| 1-211 | 1 | Training room | 1 | AA2 | A; AA; AA2 |   |
| 1-212 | 1 | Conference room | 1 | AA11 | A; AA; AA11 | H26-0498 |
| 1-215 | 1 | Break room | 1 | AA9 | A; AA; AA9 |   |
| 1-217 | 1 | Open office | 1 | AA7 | A; AA; AA7 |   |
| 1-218 | 1 | Janitor closet | 1 | AJ1 | A; AJ1 |   |
| 1-219 | 1 | File room | 1 | AA3 | A; AA; AA3 |   |
| 1-220 | 1 | Electric room | 1 | AK1 | A; AK1 |   |
| 1-221 | 1 | Storage | 1 | AA7 | A; AA; AA7 |   |
| 1-223 | 1 | Open office | 1 | AA4 | A; AA; AA4 |   |
| 1-225 | 1 | Office | 1 | AA5 | A; AA; AA5 |   |
| 1-227 | 1 | Conference room | 1 | AA5 | A; AA; AA5 |   |
| 1-229 | 1 | Break room | 1 | AA5 | A; AA; AA5 |   |
| 1-231 | 1 | Conference room | 1 | AA2 | A; AA; AA2 |   |
| 1-233 | 1 | Office | 1 | AA8 | A; AA; AA8 |   |
| 1-235 | 1 | Storage | 1 | AA6 | A; AA; AA6 |   |
| 1-B01 | 1 | Electric room | 1 | AK1 | A; AK1 |   |
| 1-B04 | 1 | Janitor closet | 1 | AJ1 | A; AJ1 |   |
| 2-100 | 2 | Front entrance, pair | 2 | XAB1 | A; AB; AB1; AB2; AB3; AB4; AB5; AB7; AB8; AB9; AB12 | H24-1418 |
| 2-102 | 2 | Lab | 1 | AB7 | A; AB; AB7 |   |
| 2-104 | 2 | Office | 1 | AB7 | A; AB; AB7 |   |
| 2-106 | 2 | Lab | 1 | AB12 | A; AB; AB12 | H24-1418 |
| 2-108 | 2 | Lab | 1 | AB9 | A; AB; AB9 |   |
| 2-110 | 2 | Cold room | 1 | AB8 | A; AB; AB8 |   |
| 2-112 | 2 | Lab | 1 | AB5 | A; AB; AB5 |   |
| 2-115 | 2 | Janitor closet | 1 | AJ1 | A; AJ1 |   |
| 2-116 | 2 | Storage | 1 | AB2 | A; AB; AB2 |   |
| 2-118 | 2 | Office | 1 | AB2 | A; AB; AB2 |   |
| 2-120 | 2 | Office | 1 | AB3 | A; AB; AB3 |   |
| 2-122 | 2 | Lab | 1 | AB8 | A; AB; AB8 |   |
| 2-124 | 2 | Instrument room | 1 | AB12 | A; AB; AB12 | H24-1418 |
| 2-126 | 2 | Suite entry | 1 | AB3 | A; AB; AB3 |   |
| 2-202 | 2 | Sample storage | 1 | AB12 | A; AB; AB12 | H24-1418 |
| 2-204 | 2 | Prep room | 1 | AB4 | A; AB; AB4 |   |
| 2-206 | 2 | Cold room | 1 | AB4 | A; AB; AB4 |   |
| 2-208 | 2 | Lab | 1 | AB4 | A; AB; AB4 |   |
| 2-210 | 2 | Office | 1 | AB3 | A; AB; AB3 |   |
| 2-216 | 2 | Instrument room | 1 | AB7 | A; AB; AB7 |   |
| 2-217 | 2 | Janitor closet | 1 | AJ1 | A; AJ1 |   |
| 2-218 | 2 | Cold room | 1 | AB5 | A; AB; AB5 |   |
| 2-219 | 2 | Electric room | 1 | AK1 | A; AK1 |   |

… (156 more rows in the original file)

**Sheet: Keys**

| KeyID | Symbol | CopyNo | DateCut | Status | HolderNo | RingNo | LastProof | Source | DoorsOpened | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| A-2 | A | 2 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 205 |   |
| A-3 | A | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 205 | KeyDesk shows it out to 5955. |
| A-4 | A | 4 | 2019-11-26 | Returned to owner |   |   | 2025-12-09 | Receipt R-15 | 205 | Not entered in KeyDesk as returned. |
| A-5 | A | 5 | 2019-11-26 | Fire box |   |   | 2026-03-18 | Fire box check | 205 | Bldg 1, main lobby box |
| A-6 | A | 6 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 205 |   |
| CTL-2 | CTL | 2 | 2019-11-26 | Returned to owner |   |   | 2023-05-11 | Receipt R-11 | 0 | Control key. Pulls cores; not counted as opening doors. Owner received it from the locksmith. |
| AA-2 | AA | 2 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 31 |   |
| AA-3 | AA | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 31 |   |
| AA-4 | AA | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 31 |   |
| AA-5 | AA | 5 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 31 |   |
| AB-2 | AB | 2 | 2019-11-26 | Held | 4051 |   | 2026-08-11 | Nights count sheet | 26 |   |
| AB-3 | AB | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 26 | KeyDesk shows it out to 5631. |
| AB-4 | AB | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 26 |   |
| AB-5 | AB | 5 | 2019-11-26 | Held | 6572 |   | 2026-08-11 | Nights count sheet | 26 |   |
| AC-2 | AC | 2 | 2019-11-26 | Destroyed |   |   | 2022-06-21 | WO H22-0644 | 0 |   |
| AC-3 | AC | 3 | 2019-11-26 | Destroyed |   |   | 2022-06-21 | WO H22-0644 | 0 |   |
| AC-4 | AC | 4 | 2019-11-26 | Unaccounted | F5274 |   | 2022-03-15 | Ledger 672 | 2 | Logged lost 3/15/2022, owner told 3/16/2022. Still opens the two Bldg 3 doors that were never re-cored. |
| AC-5 | AC | 5 | 2019-11-26 | Destroyed |   |   | 2022-06-21 | WO H22-0644 | 0 |   |
| AD-2 | AD | 2 | 2019-11-26 | Held | 5884 |   | 2026-08-12 | Days count sheet | 22 |   |
| AD-3 | AD | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 22 |   |
| AD-4 | AD | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 22 |   |
| AD-5 | AD | 5 | 2019-11-26 | Held | 6536 |   | 2026-08-12 | Days count sheet | 22 |   |
| AE-2 | AE | 2 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 21 |   |
| AE-3 | AE | 3 | 2019-11-26 | Unaccounted | 5707 |   | 2025-01-27 | KeyDesk K230881 | 21 | Not seen in the count. On the Nights sheet from a phone call only. Needs to be seen or receipted under K-3. |
| AE-4 | AE | 4 | 2019-11-26 | Held | 5529 |   | 2026-08-12 | Days count sheet | 21 |   |
| AE-5 | AE | 5 | 2019-11-26 | Held | 4105 |   | 2026-08-12 | Days count sheet | 21 |   |
| AF-2 | AF | 2 | 2019-11-26 | Held | 6491 |   | 2026-08-11 | Nights count sheet | 18 |   |
| AF-3 | AF | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 18 |   |
| AF-4 | AF | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 18 |   |
| AF-5 | AF | 5 | 2019-11-26 | Held | 5844 |   | 2026-08-12 | Days count sheet | 18 |   |
| AG-2 | AG | 2 | 2019-11-26 | Held | 3937 |   | 2026-08-12 | Days count sheet | 19 |   |
| AG-3 | AG | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 19 |   |
| AG-4 | AG | 4 | 2019-11-26 | Held | 6032 |   | 2026-08-12 | Floor care count sheet | 19 |   |
| AG-5 | AG | 5 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 19 |   |
| AH-2 | AH | 2 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 15 |   |
| AH-3 | AH | 3 | 2019-11-26 | Held | 6154 |   | 2026-08-12 | Floor care count sheet | 15 |   |
| AH-4 | AH | 4 | 2019-11-26 | Held | 5900 |   | 2026-08-12 | Days count sheet | 15 | KeyDesk shows it out to 5905. |
| AH-5 | AH | 5 | 2019-11-26 | Held | 6648 |   | 2026-08-12 | Floor care count sheet | 15 |   |
| AL-2 | AL | 2 | 2022-06-21 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 23 |   |
| AL-3 | AL | 3 | 2022-06-21 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 23 |   |
| AL-4 | AL | 4 | 2022-06-21 | Held | 6491 |   | 2026-08-11 | Nights count sheet | 23 |   |
| AL-5 | AL | 5 | 2022-06-21 | Held | 4033 |   | 2026-08-12 | Days count sheet | 23 | KeyDesk shows it out to 6536. |
| AA1-2 | AA1 | 2 | 2019-11-26 | Held | 5631 | 11 | 2026-08-11 | Nights count sheet | 1 |   |
| AA1-3 | AA1 | 3 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 1 |   |
| AA1-4 | AA1 | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 1 |   |
| AA2-2 | AA2 | 2 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 5 |   |
| AA2-3 | AA2 | 3 | 2019-11-26 | Held | 6648 |   | 2026-08-12 | Floor care count sheet | 5 | KeyDesk shows it out to 5672. |
| AA2-4 | AA2 | 4 | 2019-11-26 | Cabinet |   | 6 | 2026-08-10 | Cabinet count sheet | 5 |   |
| AA3-2 | AA3 | 2 | 2019-11-26 | Held | 6790 |   | 2026-08-12 | Days count sheet | 5 | KeyDesk shows it out to 3724. |
| AA3-3 | AA3 | 3 | 2019-11-26 | Held | 5827 | 10 | 2026-08-12 | Days count sheet | 5 |   |
| AA3-4 | AA3 | 4 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 5 |   |
| AA3-5 | AA3 | 5 | 2019-11-26 | Held | 3724 |   | 2026-08-12 | Days count sheet | 5 | KeyDesk shows it out to 6790. |
| AA3-6 | AA3 | 6 | 2019-11-26 | Cabinet |   |   | 2026-08-10 | Cabinet count sheet | 5 |   |
| AA4-2 | AA4 | 2 | 2019-11-26 | Cabinet |   | 13 | 2026-08-10 | Cabinet count sheet | 4 |   |
| AA4-3 | AA4 | 3 | 2019-11-26 | Held | 6589 | 4 | 2026-08-11 | Nights count sheet | 4 |   |
| AA4-4 | AA4 | 4 | 2019-11-26 | Held | 5695 |   | 2026-08-11 | Nights count sheet | 4 |   |
| AA4-5 | AA4 | 5 | 2019-11-26 | Held | 5884 |   | 2026-08-12 | Days count sheet | 4 |   |
| AA5-2 | AA5 | 2 | 2019-11-26 | Cabinet |   | 15 | 2026-08-10 | Cabinet count sheet | 4 |   |
| AA5-3 | AA5 | 3 | 2019-11-26 | Held | 5262 | 7 | 2026-08-12 | Days count sheet | 4 |   |

… (280 more rows in the original file)

**Sheet: Movements**

| MoveNo | Date | KeyOrRing | Action | EmployeeNo | SourceLine | Remark |
|---|---|---|---|---|---|---|
| 1 | 2019-12-05 | AJ1-11 | Out | F4329 | Ledger 1 |   |
| 2 | 2019-12-09 | AB9-3 | Out | F4232 | Ledger 2 | vacation cover |
| 3 | 2019-12-09 | AC3-3 | Out | F3422 | Ledger 3 |   |
| 4 | 2019-12-09 | AF1-2 | Out | F4386 | Ledger 4 |   |
| 5 | 2019-12-11 | AB6-4 | Out | F4386 | Ledger 5 |   |
| 6 | 2019-12-12 | AA7-4 | Out | F4232 | Ledger 6 |   |
| 7 | 2019-12-13 | AE-4 | Out | F3629 | Ledger 7 |   |
| 8 | 2019-12-16 | AH4-4 | Out | F4329 | Ledger 8 | project clean |
| 9 | 2019-12-17 | AA5-5 | Out | F3481 | Ledger 9 |   |
| 10 | 2019-12-19 | AJ1-7 | Out | F4063 | Ledger 10 |   |
| 11 | 2019-12-23 | AH3-2 | Out | F4386 | Ledger 11 |   |
| 12 | 2019-12-25 | AC8-4 | Out | F3594 | Ledger 12 |   |
| 13 | 2019-12-27 | AC-3 | Out | F5075 | Ledger 13 | project clean |
| 14 | 2019-12-30 | AE2-5 | Out | F3938 | Ledger 14 |   |
| 15 | 2020-01-06 | AA4-4 | Out | F3230 | Ledger 15 | temp |
| 16 | 2020-01-06 | AC5-2 | Out | F4791 | Ledger 16 |   |
| 17 | 2020-01-06 | AE3-4 | Out | F3230 | Ledger 17 |   |
| 18 | 2020-01-08 | AB-4 | Out | F5075 | Ledger 18 |   |
| 19 | 2020-01-08 | AE-5 | Out | F4027 | Ledger 19 |   |
| 20 | 2020-01-08 | AH4-4 | In | F4329 | Ledger 20 |   |
| 21 | 2020-01-10 | AF-5 | Out | F4159 | Ledger 21 |   |
| 22 | 2020-01-13 | AE2-3 | Out | F4368 | Ledger 22 |   |
| 23 | 2020-01-13 | AF1-3 | Out | 6289 | Ledger 23 |   |
| 24 | 2020-01-13 | AG3-3 | Out | F4027 | Ledger 24 |   |
| 25 | 2020-01-13 | AH1-3 | Out | F5074 | Ledger 25 | vacation cover |
| 26 | 2020-01-14 | A-5 | Out | KNOX 1 | Ledger 26 | fire dept box |
| 27 | 2020-01-14 | AD1-6 | Out | KNOX 5 | Ledger 27 | fire dept box |
| 28 | 2020-01-14 | AE1-5 | Out | KNOX 6 | Ledger 28 | fire dept box |
| 29 | 2020-01-14 | AG1-4 | Out | KNOX 9 | Ledger 29 | fire dept box |
| 30 | 2020-01-16 | AF2-4 | Out | F4504 | Ledger 30 |   |
| 31 | 2020-01-17 | AC6-4 | Out | F4159 | Ledger 31 |   |
| 32 | 2020-01-20 | AC6-2 | Out | 6289 | Ledger 32 | vacation cover |
| 33 | 2020-01-20 | AF3-2 | Out | F3594 | Ledger 33 |   |
| 34 | 2020-01-20 | AH2-4 | Out | F5274 | Ledger 34 |   |
| 35 | 2020-01-21 | AJ1-19 | Out | F3230 | Ledger 35 |   |
| 36 | 2020-01-22 | A-2 | Out | F4159 | Ledger 36 | new hire |
| 37 | 2020-01-22 | AA6-2 | Out | F3629 | Ledger 37 | cover |
| 38 | 2020-01-23 | AA5-3 | Out | F5074 | Ledger 38 |   |
| 39 | 2020-01-27 | AA7-5 | Out | F4027 | Ledger 39 |   |
| 40 | 2020-01-27 | AD1-2 | Out | F3230 | Ledger 40 | temp |
| 41 | 2020-01-27 | AD4-4 | Out | F4386 | Ledger 41 | temp |
| 42 | 2020-01-30 | AF-5 | In | F4159 | Ledger 42 |   |
| 43 | 2020-01-31 | AB5-4 | Out | F3230 | Ledger 43 |   |
| 44 | 2020-01-31 | AC3-3 | In | F3422 | Ledger 44 |   |
| 45 | 2020-01-31 | AE5-4 | Out | F3687 | Ledger 45 |   |
| 46 | 2020-02-03 | AA10-2 | Out | F3481 | Ledger 46 |   |
| 47 | 2020-02-03 | AE3-3 | Out | F4027 | Ledger 47 |   |
| 48 | 2020-02-03 | AJ1-13 | Out | F3422 | Ledger 48 |   |
| 49 | 2020-02-04 | AA5-2 | Out | F4058 | Ledger 49 |   |
| 50 | 2020-02-04 | AD-5 | Out | F4792 | Ledger 50 | new hire |
| 51 | 2020-02-05 | AA5-4 | Out | F3676 | Ledger 51 | project clean |
| 52 | 2020-02-10 | AE6-3 | Out | F4033 | Ledger 52 |   |
| 53 | 2020-02-10 | AG-5 | Out | F4329 | Ledger 53 |   |
| 54 | 2020-02-12 | AA4-2 | Out | F4791 | Ledger 54 |   |
| 55 | 2020-02-14 | AD4-4 | In | F4386 | Ledger 55 |   |
| 56 | 2020-02-17 | AA1-3 | Out | F4504 | Ledger 56 |   |
| 57 | 2020-02-18 | AE3-3 | In | F4027 | Ledger 57 |   |
| 58 | 2020-02-18 | SKD1-4 | Out | F4033 | Ledger 58 |   |
| 59 | 2020-02-19 | AB6-2 | Out | F5074 | Ledger 59 | project clean |

… (1,868 more rows in the original file)

**Sheet: Rekey**

| DoorNo | Cyls | KeysetToday | MissingKeyIDs |
|---|---|---|---|
| 1-100 | 2 | XAA1 | AA5-4; AA7-5 |
| 1-122 | 1 | AA7 | AA7-5 |
| 1-124 | 1 | AA7 | AA7-5 |
| 1-217 | 1 | AA7 | AA7-5 |
| 1-218 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 1-221 | 1 | AA7 | AA7-5 |
| 1-225 | 1 | AA5 | AA5-4 |
| 1-227 | 1 | AA5 | AA5-4 |
| 1-229 | 1 | AA5 | AA5-4 |
| 1-B04 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 2-100 | 2 | XAB1 | AB3-4 |
| 2-115 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 2-120 | 1 | AB3 | AB3-4 |
| 2-126 | 1 | AB3 | AB3-4 |
| 2-210 | 1 | AB3 | AB3-4 |
| 2-217 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 2-226 | 1 | AB3 | AB3-4 |
| 3-115 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 3-116 | 1 | AL4 | AL4-2 |
| 3-118 | 1 | AC5 | AC-4 |
| 3-215 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 3-220 | 1 | AL4 | AL4-2 |
| 3-226 | 1 | AL4 | AL4-2 |
| 3-M1 | 1 | AC2 | AC-4 |
| 5-100 | 2 | AD1 | AD1-3 |
| 5-101 | 1 | AD1 | AD1-3 |
| 5-113 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 5-116 | 1 | AD4 | AD4-2 |
| 5-210 | 1 | AD4 | AD4-2 |
| 5-211 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 5-D1 | 1 | AD1 | AD1-3 |
| 6-100 | 2 | AE1 | AE-3 |
| 6-101 | 1 | AE1 | AE-3 |
| 6-106 | 1 | AE6 | AE-3 |
| 6-108 | 1 | AE5 | AE-3 |
| 6-110 | 1 | AE4 | AE-3 |
| 6-112 | 1 | AE5 | AE-3 |
| 6-113 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 6-114 | 1 | AE6 | AE-3 |
| 6-116 | 1 | AE7 | AE-3 |
| 6-118 | 1 | AE2 | AE-3 |
| 6-120 | 1 | AE3 | AE-3 |
| 6-124 | 1 | AE2 | AE-3 |
| 6-202 | 1 | AE5 | AE-3 |
| 6-204 | 1 | AE6 | AE-3 |
| 6-208 | 1 | AE5 | AE-3 |
| 6-210 | 1 | AE2 | AE-3 |
| 6-212 | 1 | AE2 | AE-3 |
| 6-213 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 6-214 | 1 | AE4 | AE-3 |
| 6-216 | 1 | AE3 | AE-3 |
| 6-218 | 1 | AE4 | AE-3 |
| 6-222 | 1 | AE3 | AE-3 |
| 6-B03 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 7-100 | 2 | XAF1 | AF4-3 |
| 7-108 | 1 | AF4 | AF4-3 |
| 7-110 | 1 | AF4 | AF4-3 |
| 7-113 | 1 | AJ1 | AJ1-11; AJ1-17; AJ1-22 |
| 7-122 | 1 | AF4 | AF4-3 |

… (13 more rows in the original file)
