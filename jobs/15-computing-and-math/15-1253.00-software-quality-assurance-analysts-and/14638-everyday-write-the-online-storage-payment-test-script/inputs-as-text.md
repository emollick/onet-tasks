# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-212\_Online\_Storage\_and\_Release\_v1.3.docx

[Open the file](inputs/FS-212_Online_Storage_and_Release_v1.3.docx) · Word document, 182 KB

Coral Gate Cargo Terminals, Inc.

**FS-212 Online Storage Payment and Release**

| **Item**             | **Detail**                                         |
|----------------------|----------------------------------------------------|
| **System**           | ImportDesk customer portal, release 4.6            |
| **Version / status** | 1.3, approved for build 3 Sep 2026                 |
| **Author**           | Cheyenne Bell, Business Analyst                    |
| **Product owner**    | Mary Brooks, Import Services Manager               |
| **Development lead** | Joshua OBrien                                      |
| **Finance reviewer** | Kathleen Lee                                       |
| **Go-live**          | Thursday 1 October 2026, same day as Tariff No. 14 |

#### 1. Purpose

Today a forwarder or broker who wants import freight has to phone or visit the import counter to find out what is owed, pay, and get a release number before sending a truck. Release 4.6 lets them do this themselves in ImportDesk. They look up an air waybill (AWB), choose a pickup date, see the charges, pay, and receive a release number by email.

#### 2. Scope

In scope: AWB lookup, charge quote, payment by card or on account, release number and email, and extending a pickup date after payment.

Out of scope for 4.6: the special services in section 6 of the tariff (forklift loading, after-hours release, missed appointment and so on), refunds, splitting one AWB across several pickups, holds placed after payment, and the mobile layout. These stay with the import counter.

#### 3. Users

Forwarders, brokers and consignees with an ImportDesk sign-in. Each sign-in belongs to one company account. A company may or may not have a credit account with us.

#### 4. Screens

Figure 1. Lookup, shipment panel and quote. Sample shows the portal on Wed 21 Oct 2026.

(picture)

Figure 2. Payment, and the confirmation that follows a successful payment.

(picture)

#### 5. Requirements

##### 5.1 Lookup

| **Ref** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                       |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R1**  | The AWB number is 11 digits: a 3-digit airline prefix and an 8-digit serial. It is accepted with a hyphen after the prefix, with spaces, or with neither. The 8th digit of the serial is a check digit and equals the remainder when the first 7 digits of the serial are divided by 7. If the entry is not 11 digits or the check digit is wrong, show message M1 and do not search. |
| **R2**  | If the AWB is not on file, or is on file but belongs to another company account, show M2. The wording is the same in both cases so that nobody can tell whether another company has a shipment with us.                                                                                                                                                                               |
| **R3**  | If the AWB is found, the shipment panel shows the fields in Figure 1.                                                                                                                                                                                                                                                                                                                 |
| **R4**  | If the cargo is not yet available (no available date and time), show the shipment panel and M3. No pickup date or quote is offered.                                                                                                                                                                                                                                                   |
| **R5**  | If fewer pieces have been received than are on the AWB, show the shipment panel and M4. No pickup date or quote is offered.                                                                                                                                                                                                                                                           |
| **R6**  | Cargo with an available date and time before 12:00 AM on 1 October 2026 is on the old tariff. Show the shipment panel and M5. No pickup date or quote is offered. This looks at the actual time stamp, not the availability day in R7.                                                                                                                                                |

R4, R5 and R6 are checked in that order and the first one met applies. In all three cases Last free day shows a dash.

##### 5.2 Quote

| **Ref** | **Requirement**                                                                                                                                                                                                                                                                                                              |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R7**  | Availability day. Cargo made available before 6:00 PM counts as available that day. At 6:00 PM or later it counts as available the next calendar day. This applies to all classes.                                                                                                                                           |
| **R8**  | Last free day. Free time starts after the availability day. GEN: 2 business days. DGR: 1 business day. PER: 1 calendar day. A business day is Monday to Friday, excluding the terminal holidays in section 5 of the tariff.                                                                                                  |
| **R9**  | Storage days. Every calendar day after the last free day, up to and including the pickup date, is a storage day. Weekends and holidays count once storage has started.                                                                                                                                                       |
| **R10** | Chargeable weight. The greater of gross weight and volume weight, rounded up to the next half kilogram. A weight already on a whole or half kilogram is not changed.                                                                                                                                                         |
| **R11** | Storage charge. For each storage day, chargeable weight times the daily rate for the class, or the daily minimum if that is greater. Storage days 1 to 5 use the first rate and day 6 onward the second (tariff section 4). Each day's charge is rounded to the nearest cent, half a cent upward, before the days are added. |
| **R12** | Import service charge. Chargeable weight times the rate in tariff section 2, rounded to the nearest cent, half a cent upward, subject to the minimum and maximum. Charged once per AWB.                                                                                                                                      |
| **R13** | Pickup date. The calendar offers today through today plus 7 days. Sundays and terminal holidays are greyed out and cannot be selected. Today is selected at first; if today cannot be selected, the next open day is. Changing the date recalculates the quote at once.                                                      |
| **R14** | The quote shows the import service charge, one line for storage days 1 to 5, one line for day 6 onward when there are any, and the total due. Each storage line shows the number of days and the daily charge.                                                                                                               |

Worked example, as in Figure 1. GEN cargo, gross 331.4 kg, volume weight 349.7 kg, available Thu 15 Oct at 2:10 PM. Chargeable weight 350.0 kg. Free days are Fri 16 and Mon 19 Oct. Pickup on Mon 26 Oct gives 7 storage days (20 to 26 Oct). Five days at \$77.00 and two at \$115.50 is \$616.00. The import service charge works out at \$31.50, so the \$65.00 minimum applies. Total due \$681.00.

##### 5.3 Payment and release

| **Ref** | **Requirement**                                                                                                                                                                                                                                                                    |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R15** | If there is a CBP or USDA hold, the pickup date and quote still work and storage still runs, but the Continue to payment button is greyed out and M6 is shown.                                                                                                                     |
| **R16** | Every company can pay by card. "Charge to account" appears only for companies whose credit account is Active. It shows the available credit.                                                                                                                                       |
| **R17** | A charge to account goes through if the total due is equal to or less than the available credit, and the available credit goes down by that amount. If the total is more than the available credit, show M7 and charge nothing.                                                    |
| **R18** | If the card is declined, show M8. The shipment stays Not paid, no release number is issued, the quote is kept, and the user can try again.                                                                                                                                         |
| **R19** | When payment succeeds, show M9 and the confirmation in Figure 2. The release number is CG, the payment date as YYMMDD, a hyphen and a 4-digit sequence. An email with the release PDF goes to the sign-in address. The shipment status becomes "Paid through" and the pickup date. |

##### 5.4 Changing the pickup date after payment

| **Ref** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                                         |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R20** | When a paid AWB is looked up again, the shipment panel shows the release number and the paid-through date, and the user can choose another pickup date. For a later date the total due is only the storage added after the paid-through date. The day count carries on from the first storage day, so day 6 onward is still charged at the second rate. The import service charge is not charged again. |
| **R21** | If the date chosen is on or before the paid-through date, show M10. Nothing is due and the current release number stays valid.                                                                                                                                                                                                                                                                          |
| **R22** | When an extension is paid, a new release number is issued and emailed, and it replaces the old one in the shipment panel.                                                                                                                                                                                                                                                                               |

#### 6. Messages

| **Ref** | **Text**                                                                                 |
|---------|------------------------------------------------------------------------------------------|
| **M1**  | That air waybill number is not valid. Please check it and try again.                     |
| **M2**  | We could not find that air waybill under your account.                                   |
| **M3**  | This shipment is not yet available. Please check again later.                            |
| **M4**  | Not all pieces have been received. Please contact the Import Counter.                    |
| **M5**  | This shipment is on an earlier tariff. Please contact the Import Counter.                |
| **M6**  | This shipment has a government hold and cannot be paid online until the hold is removed. |
| **M7**  | This total is more than your available credit. Please pay by card.                       |
| **M8**  | Your card was declined. No payment has been taken.                                       |
| **M9**  | Payment received. Your release number is \[release number\]. Pickup by \[pickup date\].  |
| **M10** | You are already paid through \[paid-through date\]. Your release number is still valid.  |

#### 7. Version history

| **Version** | **Date**    | **Change**                                                       |
|-------------|-------------|------------------------------------------------------------------|
| **1.0**     | 27 Jul 2026 | First draft for review (C. Bell)                                 |
| **1.1**     | 11 Aug 2026 | Check digit added to R1; holds may quote but not pay (M. Brooks) |
| **1.2**     | 24 Aug 2026 | Rounding wording in R11 and R12 (K. Lee)                         |
| **1.3**     | 3 Sep 2026  | R6 wording; sample screens updated. Approved for build           |

## Import\_Terminal\_Tariff\_No\_14.pdf

[Open the file](inputs/Import_Terminal_Tariff_No_14.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tariff No. 14   Issued August 17, 2026
Page 1
Coral Gate Cargo Terminals, Inc.
Import Terminal Tariff No. 14
Effective 12:00 AM Thursday, October 1, 2026. Replaces Tariff No. 13. Applies to import air cargo handled at the
Coral Gate terminal, Miami International Airport. All amounts in US dollars.
1. Chargeable weight
Charges are based on the greater of gross weight and volume weight on the air waybill, rounded up to the next 0.5
kg.
2. Import service charge
Rate per kg
Minimum per AWB
Maximum per AWB
$0.09
$65.00
$325.00
Payable on every import air waybill, whether or not storage is due.
3. Free time
Class
Description
Free time after availability day
GEN
General cargo
2 business days
PER
Perishable cargo held in coolers
1 calendar day
DGR
Dangerous goods in the DG cage
1 business day
Cargo made available at or after 6:00 PM is treated as available the next calendar day. Business days are Monday
through Friday, excluding the holidays in section 5.
4. Storage
Class
Days 1 to 5, per kg per
day
Daily minimum
Day 6 onward, per kg per
day
Daily minimum
GEN
$0.22
$45.00
$0.33
$65.00
PER
$0.34
$60.00
$0.48
$85.00
DGR
$0.46
$95.00
$0.68
$140.00
Storage is charged per air waybill for each calendar day after free time ends, including weekends, holidays and the
day of pickup. Storage continues during any government hold.
5. Terminal holidays
Holiday
Date observed
Columbus Day
Monday, October 12, 2026
Thanksgiving Day
Thursday, November 26, 2026
Christmas Day
Friday, December 25, 2026
New Year's Day
Friday, January 1, 2027
Memorial Day
Monday, May 31, 2027
Independence Day
Monday, July 5, 2027
Labor Day
Monday, September 6, 2027
Import release hours: Monday to Friday 7:00 AM to 7:00 PM, Saturday 8:00 AM to 1:00 PM. Closed Sundays and
terminal holidays.

--- page 2 of 2 ---
Tariff No. 14   Issued August 17, 2026
Page 2
6. Special services
Arranged and paid at the Import Counter.
Service
Charge
Forklift loading, piece over 1,000 kg
$55.00 per piece
After-hours release (by arrangement)
$185.00 per call-out
Missed pickup appointment
$40.00
USDA or CBP exam handling, per AWB
$95.00
Shrink wrap, per skid
$18.00
Copy of air waybill or delivery receipt
$10.00
Questions: Import Counter, imports@coralgatecargo.com
```

## QA2\_Test\_Data\_FS-212.xlsx

[Open the file](inputs/QA2_Test_Data_FS-212.xlsx) · Excel workbook, 12 KB

**Sheet: Environment**

| Item | Detail |
|---|---|
| Environment | QA2, https://qa2.importdesk.coralgatecargo.com |
| Build | 4.6.0-rc1, Tariff No. 14 loaded |
| Business date | Fixed at Friday 9 October 2026. The date does not roll over during the day. |
| Data reset | Every night at 2:00 AM QA2 goes back to the data in this workbook. There is no reset during the day, so a payment made in the morning stays made. |
| Sign-ins | Each company has two sign-ins so two people can work at once. Both see the same shipments and share the same credit. |
| Email | All QA2 mail goes to the mail viewer at https://qa2-mail.coralgatecargo.com, whatever the address. No sign-in needed. |
| Payments log | https://qa2.importdesk.coralgatecargo.com/paylog lists every payment attempt with AWB, amount, method and result. No sign-in needed. |
| Card payments | Sandbox. Use only the test cards on the Sign-ins and cards sheet. |
| AWB list | These are all the shipments loaded in QA2. Available times are local. |
| Maintained by | Joshua OBrien. Last loaded Tue 8 Sep 2026. |

**Sheet: AWBs**

| AWB no. | Company acct | Flight | Flight date | Class | Contents | Pcs on AWB | Pcs received | Gross kg | Volume wt kg | Available | Hold | Paid through | Release no. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 001-24301690 | BRK-1042 | AA8092 | 2026-10-07 | GEN | Garments | 48 | 36 | 1096 | 1210.6 | 2026-10-07 16:45 | None |   |   |
| 001-35885533 | BRK-1042 | AA4732 | 2026-10-04 | GEN | Ceramic tile samples | 30 | 30 | 722 | 690.5 | 2026-10-05 08:30 | None |   |   |
| 001-55976012 | BRK-1042 | AA5325 | 2026-10-08 | GEN | Footwear | 26 | 26 | 655.5 | 701.2 | 2026-10-08 11:20 | None |   |   |
| 001-74432680 | BRK-1042 | AA6439 | 2026-10-07 | GEN | Hand tools | 14 | 14 | 318.2 | 290.6 | 2026-10-07 10:25 | None |   |   |
| 045-46809685 | BRK-1042 | LA2700 | 2026-10-01 | GEN | Cotton fabric | 33 | 33 | 840 | 795.2 | 2026-10-01 15:40 | None | 2026-10-09 | CG261008-0031 |
| 045-50688864 | BRK-1042 | LA3319 | 2026-09-29 | GEN | Garments | 12 | 12 | 368 | 402.7 | 2026-09-29 10:05 | None |   |   |
| 045-80182244 | BRK-1042 | LA5226 | 2026-10-07 | GEN | Generator sets | 6 | 6 | 3611.5 | 2904 | 2026-10-07 12:15 | None |   |   |
| 202-45807646 | BRK-1042 | TA4403 | 2026-10-04 | GEN | Ceramic tile samples | 30 | 30 | 722.5 | 690.5 | 2026-10-05 08:30 | None |   |   |
| 202-61333333 | BRK-1042 | TA3072 | 2026-09-30 | GEN | Printed matter | 9 | 9 | 240.5 | 198 | 2026-09-30 19:20 | None |   |   |
| 230-71463125 | BRK-1042 | CM8631 | 2026-10-02 | GEN | Ceramics | 20 | 20 | 505 | 533 | 2026-10-02 22:40 | None |   |   |
| 369-22644160 | BRK-1042 | 5Y1151 | 2026-10-06 | GEN | Pump spares | 7 | 7 | 205 | 161.3 | 2026-10-06 15:10 | None |   |   |
| 369-40272411 | BRK-1042 | 5Y1875 | 2026-10-07 | GEN | Generator sets | 6 | 6 | 3611 | 2904 | 2026-10-07 12:15 | None |   |   |
| 369-44030022 | BRK-1042 | 5Y2182 | 2026-10-08 | GEN | Books | 11 | 11 | 296 | 310.4 | 2026-10-08 09:05 | None | 2026-10-09 | CG261008-0044 |
| 369-48223965 | BRK-1042 | 5Y1937 | 2026-10-02 | GEN | Cosmetics | 15 | 15 | 467.5 | 420.9 | 2026-10-02 13:30 | CBP |   |   |
| 729-32592442 | BRK-1042 | QT2253 | 2026-10-09 | GEN | Electronics | 22 | 0 | 538 | 571.4 |   | None |   |   |
| 729-62231234 | BRK-1042 | QT4353 | 2026-10-06 | GEN | Pump spares | 7 | 7 | 204.5 | 161.3 | 2026-10-06 14:30 | None |   |   |
| 729-85825014 | BRK-1042 | QT7439 | 2026-10-07 | DGR | UN1263 Paint | 3 | 3 | 262 | 244.1 | 2026-10-07 13:00 | None |   |   |
| 865-31244194 | BRK-1042 | MY2584 | 2026-10-06 | GEN | Auto parts | 18 | 18 | 412 | 388.4 | 2026-10-06 17:59 | None |   |   |
| 865-46946200 | BRK-1042 | MY928 | 2026-10-06 | GEN | Auto parts | 18 | 18 | 412 | 388.4 | 2026-10-06 18:00 | None |   |   |
| 865-47992022 | BRK-1042 | MY932 | 2026-10-08 | GEN | Dental supplies | 5 | 5 | 128.4 | 96 | 2026-10-09 07:50 | None |   |   |
| 865-71735565 | BRK-1042 | MY2417 | 2026-10-01 | GEN | Machine tools | 41 | 41 | 1180 | 964.8 | 2026-10-01 09:45 | None |   |   |
| 001-38160920 | BRK-1077 | AA4581 | 2026-10-07 | GEN | Bicycle parts | 16 | 16 | 377.6 | 351 | 2026-10-07 15:20 | None |   |   |
| 045-64748412 | BRK-1077 | LA8501 | 2026-10-09 | GEN | Furniture parts | 37 | 0 | 925 | 880 |   | None |   |   |
| 045-77230753 | BRK-1077 | LA6635 | 2026-10-07 | PER | Fresh asparagus | 54 | 54 | 810 | 1022.3 | 2026-10-08 04:50 | USDA |   |   |
| 230-21783613 | BRK-1077 | CM4352 | 2026-10-06 | GEN | Steel fittings | 34 | 34 | 1485 | 1272.2 | 2026-10-06 09:35 | None |   |   |
| 230-26808515 | BRK-1077 | CM2141 | 2026-10-05 | GEN | Toys | 8 | 8 | 197 | 180.2 | 2026-10-05 16:20 | None |   |   |
| 369-22911895 | BRK-1077 | 5Y253 | 2026-10-05 | GEN | Toys | 8 | 8 | 196.5 | 180.2 | 2026-10-05 16:20 | None |   |   |
| 369-34435251 | BRK-1077 | 5Y1413 | 2026-10-08 | DGR | UN3480 Lithium batteries | 2 | 2 | 184 | 139.7 | 2026-10-08 14:05 | None |   |   |
| 865-42661065 | BRK-1077 | MY3308 | 2026-10-05 | GEN | Kitchenware | 21 | 21 | 599 | 557.7 | 2026-10-05 10:10 | None |   |   |
| 865-73773162 | BRK-1077 | MY4827 | 2026-10-03 | GEN | Lighting | 10 | 10 | 342.5 | 342.5 | 2026-10-03 11:00 | None |   |   |
| 045-32675300 | BRK-1103 | LA3325 | 2026-10-06 | PER | Orchids | 11 | 11 | 139.5 | 176.5 | 2026-10-07 07:30 | None |   |   |
| 045-42540002 | BRK-1103 | LA6631 | 2026-10-07 | PER | Cut roses | 44 | 44 | 702 | 913.4 | 2026-10-07 20:10 | None |   |   |
| 045-58695615 | BRK-1103 | LA5039 | 2026-10-03 | PER | Cut roses | 60 | 60 | 948 | 1235.7 | 2026-10-03 09:15 | None |   |   |
| 045-65854261 | BRK-1103 | LA3818 | 2026-10-06 | PER | Orchids | 11 | 11 | 139.5 | 175.9 | 2026-10-07 07:30 | None |   |   |
| 202-36581171 | BRK-1103 | TA6114 | 2026-10-04 | PER | Chrysanthemums | 38 | 38 | 611 | 792.6 | 2026-10-05 06:45 | USDA |   |   |
| 202-55925634 | BRK-1103 | TA6203 | 2026-10-08 | PER | Alstroemeria | 75 | 75 | 1204 | 1561.1 | 2026-10-09 06:20 | None |   |   |
| 202-83377943 | BRK-1103 | TA1099 | 2026-10-04 | PER | Cut greens | 29 | 29 | 460 | 598.3 | 2026-10-05 05:55 | None | 2026-10-10 | CG261008-0052 |
| 230-63427781 | BRK-1103 | CM623 | 2026-10-05 | PER | Gypsophila | 24 | 24 | 377 | 489.3 | 2026-10-06 08:05 | None |   |   |
| 230-65121733 | BRK-1103 | CM7934 | 2026-10-07 | PER | Carnations | 52 | 52 | 838 | 1090 | 2026-10-08 05:40 | None |   |   |
| 729-51792436 | BRK-1103 | QT4011 | 2026-10-09 | PER | Cut roses | 66 | 0 | 1050 | 1364 |   | None |   |   |
| 202-26348792 | BRK-1118 | TA1473 | 2026-10-02 | GEN | Aircraft seat covers | 13 | 13 | 588 | 601.1 | 2026-10-02 17:10 | None |   |   |
| 230-25407395 | BRK-1118 | CM3572 | 2026-10-06 | DGR | UN2800 Batteries, wet | 6 | 6 | 410 | 366.9 | 2026-10-06 16:15 | CBP |   |   |
| 369-55078085 | BRK-1118 | 5Y8505 | 2026-10-08 | DGR | UN1950 Aerosols | 4 | 4 | 233.5 | 201.6 | 2026-10-09 08:10 | None |   |   |
| 369-83281343 | BRK-1118 | 5Y8784 | 2026-10-01 | DGR | UN1866 Resin solution | 5 | 5 | 318.6 | 277 | 2026-10-01 17:20 | None |   |   |
| 729-38687865 | BRK-1118 | QT8214 | 2026-10-07 | DGR | UN3481 Li-ion w/ equipment | 3 | 3 | 206.5 | 150 | 2026-10-07 11:40 | None |   |   |
| 729-61112811 | BRK-1118 | QT3070 | 2026-10-07 | DGR | UN3481 Li-ion w/ equipment | 3 | 3 | 207 | 150 | 2026-10-07 11:40 | None |   |   |
| 865-84185496 | BRK-1118 | MY7740 | 2026-10-07 | DGR | UN3268 Safety devices | 2 | 2 | 155 | 121.8 | 2026-10-07 09:50 | None | 2026-10-09 | CG261008-0029 |

**Sheet: Sign-ins and cards**

| Company acct | Company | Sign-in 1 | Sign-in 2 | Password (both) | Credit account | Available credit |
|---|---|---|---|---|---|---|
| BRK-1042 | Aventura Freight Forwarders LLC | qa1@aventuraff.test | qa2@aventuraff.test | Qa2-Import! | Active | 10000 |
| BRK-1077 | Las Olas Customs Brokers Inc | qa1@lasolascb.test | qa2@lasolascb.test | Qa2-Import! | Active | 460.34 |
| BRK-1103 | Redland Blooms Import Co | qa1@redlandblooms.test | qa2@redlandblooms.test | Qa2-Import! | None |   |
| BRK-1118 | Doral Avionics Supply LLC | qa1@doralavionics.test | qa2@doralavionics.test | Qa2-Import! | Suspended |   |
| Test card | Number | Expiry | CVC | Result |   |   |
| Visa, approves | 4111 1111 1111 1111 | 12/28 | 123 | Approved |   |   |
| Visa, declines | 4000 0000 0000 0002 | 12/28 | 123 | Declined |   |   |
| Mastercard, approves | 5555 5555 5555 4444 | 12/28 | 123 | Approved |   |   |

## QT-03\_Test\_Script\_Template.xlsx

[Open the file](inputs/QT-03_Test_Script_Template.xlsx) · Excel workbook, 12 KB

**Sheet: Cover**

- Test Script
- Coral Gate Cargo Terminals, Inc.   QA template QT-03, rev. F
- Script no.
- Feature
- Spec and version
- Application and build
- Environment
- Written by
- Date written
- Reviewed by
- Testers
- Planned run date
- Number of cases
- Before you start (sign-ins, links, anything to have open)
- Things to know on the day (order, shared data)

**Sheet: Test cases**

| Case ID | Run order | Tester | Req. ref | Title | Priority | Set-up / preconditions | Test data | Steps | Expected result | Actual result | Pass / Fail / Blocked | Defect no. | Run by / time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Traceability**

| Req. ref | Requirement (short) | Case IDs | Notes |
|---|---|---|---|

**Sheet: Example (TS-198)**

| Case ID | Run order | Tester | Req. ref | Title | Priority | Set-up / preconditions | Test data | Steps | Expected result | Actual result | Pass / Fail / Blocked | Defect no. | Run by / time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TS-198-04 | 4 | C. Bell | R3 | Flight found by number and date | High | Signed in to ImportDesk. On the Flight Status screen. | Flight: CM 438<br>Date: 06/11/2026 | 1. In Flight number, type CM438.<br>2. In Date, pick 06/11/2026.<br>3. Click Search. | One row is shown:<br>Flight CM 438, from PTY, scheduled 2:35 PM, actual 2:51 PM, status Arrived.<br>No message is shown. |   |   |   |   |
| TS-198-05 | 5 | C. Bell | R3 | Flight number typed in lower case with a space | Medium | As TS-198-04. Click Clear first. | Flight: cm 438<br>Date: 06/11/2026 | 1. In Flight number, type cm 438 (small letters, one space).<br>2. In Date, pick 06/11/2026.<br>3. Click Search. | Same single row as TS-198-04. |   |   |   |   |
| TS-198-09 | 9 | C. Bell | R6 | Date more than 30 days back is refused | Medium | On the Flight Status screen. QA2 business date is 06/12/2026. | Flight: CM 438<br>Date: 05/12/2026 | 1. In Flight number, type CM438.<br>2. In Date, type 05/12/2026.<br>3. Click Search. | Message: "Flight status is kept for 30 days. Please choose a later date."<br>No rows are shown. |   |   |   |   |

**Sheet: Filling this in**

| No. | House rules |
|---|---|
| 1 | Case IDs: script number, then a two-digit case number (TS-212-01). |
| 2 | One case checks one thing. If a step can fail for two different reasons, make it two cases. |
| 3 | Steps say what to click and type. Write them for someone who has not read the spec. |
| 4 | Expected result is what the tester will see: the exact message, the exact amount, the status. Do not write "correct amount" or "works as expected". |
| 5 | Test data gives the actual sign-in, AWB, date and card to use. |
| 6 | Run order is per tester, top to bottom. Say in Set-up if a case depends on an earlier one. |
| 7 | Priority. High: wrong money, wrong release, or the customer cannot finish. Medium: a rule or message is wrong but there is a way round. Low: appearance or wording. |
| 8 | Traceability lists every requirement in the spec, with the cases that cover it. If something is not covered, say why in Notes. |
| 9 | Leave Actual result, Pass / Fail / Blocked, Defect no. and Run by / time empty. The tester fills them in. |
| 10 | Delete this sheet and the example before the script goes out. |

## RE\_FS-212\_four\_small\_questions.eml

[Open the file](inputs/RE_FS-212_four_small_questions.eml) · email, 2 KB

```
From: Mary Brooks <mbrooks@coralgatecargo.com>
To: Cheyenne Bell <cbell@coralgatecargo.com>
Cc: Joshua OBrien <jobrien@coralgatecargo.com>, Rebecca Olson <rolson@coralgatecargo.com>, Kathleen Lee <klee@coralgatecargo.com>
Date: Tue, 08 Sep 2026 15:22:41 -0400
Subject: RE: FS-212 - four small questions before testing

Hi Cheyenne,

Hope you got some rest over the long weekend. Answers below, next to your
questions. Kathleen and I talked through 1 and 2 this morning, so those are
from both of us. Joshua says all four match what he has built.

> 1. Pickup inside free time. Do we hide the storage line, or show it at zero?

Show it. "Storage, days 1-5", 0 days, $0.00. They still owe the import
service charge, so the total is never zero on a first payment.

> 2. Customer has paid, then picks a later date that is still inside free
>    time. There is no added storage. What happens?

Total due shows $0.00 and the button reads "Update release" instead of
"Continue to payment". One click, no payment screen. They get a new release
number and the new paid-through date, and the email goes out as usual.

> 3. Extension quote. Do we show the whole history or only the new days?

Only the new days, on the same two storage lines. So if one added day falls in
days 1-5 and three fall in day 6 onward, it shows 1 day and 3 days. The import
service charge line shows $0.00.

> 4. Can they extend on account as well as by card?

Yes, same payment screen and same rules as the first payment.

Thanks for being so careful with this one. The counter is looking forward to it.

Mary

Mary Brooks
Import Services Manager
Coral Gate Cargo Terminals, Inc.


On Tue, Sep 8, 2026 at 10:40 AM Cheyenne Bell wrote:
> Hi Mary, Joshua,
>
> v1.3 is signed off and I don't want to reissue it for these, but four small
> things came up while I was redoing the sample screens. I'll file your answers
> with the spec. (Questions as quoted above.)
>
> Thank you both,
> Cheyenne
```
