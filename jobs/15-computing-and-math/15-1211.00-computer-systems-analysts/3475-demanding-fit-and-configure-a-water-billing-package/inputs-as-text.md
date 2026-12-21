# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Billing\_desk\_notes\_WHughes.docx

[Open the file](inputs/Billing_desk_notes_WHughes.docx) · Word document, 37 KB

#### How I do the water bills

Wanda Hughes, for Jeffrey. June 2025, last week before I go. Things I do without thinking, so ask me if it is not here.

##### The two months

- Last week of the even month Reggie reads, one route a day or so. Route 1 first. He has the handheld. It gives a csv when you put it on the cradle.

- I open the csv in Excel, look for anything silly, save it, and import it to the Access database. Form is called READS.

- Press CALC. Look at the list. Anybody over double last time, I have Reggie go look.

- Print on the 4th or 5th of the next month. Folding machine jams on Saturdays, I swear.

- Drafts and cards on the 20th.

##### Meters

- Most of them read in hundreds of cubic feet, so the number Reggie writes is the number that gets billed. Last reading from this reading.

- Since spring of 2021 every replacement meter has been the new kind that reads gallons. Reggie says drop the last three digits and it works like the others, so the database does that for any meter marked GAL.

- When an old meter goes past all the nines, the database asks. Say yes. It happened a few times.

- Four customers have two meters on one bill: the 36-unit building and the shop on Route 1, the 22 units and the care center on Route 2. The database adds them up. Each meter has its own service charge.

##### What gets charged

- Rates are in the RATES table. I typed them from the Resolution in January and Karen checked them against the paper.

- Outside people are time and a half on everything but the reservoir charge.

- Apartments: the database widens the blocks by the number of units. It knows them by class MF.

- Reservoir charge goes by the unit for anybody living there, so a house with a cottage pays two. For businesses and sprinkler meters it is by meter size.

- City people get the 5 percent last.

- Low income gets 40 percent off the service charge and the first block. Karen keeps the applications. No late charge for them.

- Fire lines are just inches times the rate.

- Sprinkler rate changes by the reading date. July through October is the high one.

##### People moving in and out

- Reggie gets a reading that day. I close the old number and open the next one, so the -02 turns into -03.

- If it is under 50 days I cut the service charge down by days over 60, and the blocks too, rounded up. The database has a box for it. I check these by hand because people call.

- The one moving out does not pay the reservoir charge.

##### Cards and drafts

- About seven people like me to run their card. I keep the number in the notes on their account and key it on the card machine on the 20th. Everybody else on autopay is a bank draft and the bank has those forms.

##### The computer

- It is the Dell under the counter, from 2016. Windows 10. It told me it cannot take Windows 11. The laser printer is plugged into it. Access 2010.

- Backup is the blue stick. Take it home Fridays.

You will be fine. W.

## Board\_minutes\_2025-11-19\_excerpt.docx

[Open the file](inputs/Board_minutes_2025-11-19_excerpt.docx) · Word document, 37 KB

#### Germantown Ridge Water District

Board of Commissioners, regular meeting. Wednesday, November 19, 2025, 6:30 p.m., District office.  
MINUTES (excerpt, items 5 to 7), approved December 17, 2025

Present: Sara Fontenot, President; Juan Simpson, Secretary-Treasurer; three other commissioners. Staff: Karen Gray, General Manager; Reggie Collins, Field Operator; Jeffrey Silva, Office Clerk. Also present: Ama Elliott, District counsel.

##### 5. Reservoir roof inspection

Mr. Collins reported on the October inspection of the Upper Zone tank. Two hatch gaskets need replacing. Estimate \$640, within budget. No action.

##### 6. Billing software

Ms. Gray reported that the Access billing database was written by a former employee and nobody can repair it. She recommended TapLedger UB, District plan, at \$4,380 a year plus \$1,450 to load. Three other small districts in the area use it.

Commissioner Simpson asked whether the price could creep. Ms. Gray said the fee is fixed for the three years. Commissioner Simpson asked that the yearly cost be held under \$5,000, and that anything above that come back to the Board.

President Fontenot asked whether customers would see a difference. Ms. Gray said it is the same rates, so the bills will be the same. President Fontenot said she does not want to be explaining to the neighbors that the new computer raised their bill, and asked that nobody's bill change because of the software. By consensus the Board directed staff accordingly.

MOTION (Simpson) to authorize the General Manager to order TapLedger UB, District plan, at a yearly cost not to exceed \$5,000, with a report to the Board at the January meeting before the cancellation period ends. Carried, 5 to 0.

##### 7. Accessory dwellings

Ms. Gray noted that the number of homes with a second unit has grown to thirteen. All are on record and pay the Reservoir Capital Charge for two Dwelling Units. No action.

Next regular meeting: Wednesday, December 17, 2025. The January meeting is set for Wednesday, January 28, 2026.

## Email\_thread\_Gonzales\_Jan\_2026.pdf

[Open the file](inputs/Email_thread_Gonzales_Jan_2026.pdf) · PDF, 3 KB

```
Karen Gray
From: Piotr Gonzales
Sent: Thursday, January 8, 2026 4:52 PM
To: Karen Gray
Subject: RE: RE: plan question before your board meeting
Hi Karen, happy new year. Answers in order.
Plan. I ran your rate sheet past our setup team. You have 5 kinds of customer (counting low-income), 7
meter sizes, 3 zones and inside/outside. Even leaving out the combinations you don't have, that is well past
the 20 rate codes on District. The summer irrigation rate also wants season tables, and those are
Professional only. So my honest advice is to move to Professional now, before we load anything. It is in
Schedule B of your order.
Apartments. Easy. Put the number of units on the account and set MultiplyByUnits to Y on the rate code.
The blocks widen by themselves.
The newer meters that read gallons. Use the Factor field on the meter. For gallons into hundred cubic
feet most of our customers put 0.0013.
Customers on autopay. If Jeffrey sends me the notes column with the card details I can have our people
key them into Wallet so nobody has to sign up again.
Timing. I have a go-live slot the week of February 23, so your February readings would be the first live bills.
Most districts your size just switch over. The next slot after that is the week of April 27.
Let me know on the plan by the end of the month and I'll send the paperwork.
Piotr
From: Karen Gray
Sent: Wednesday, January 7, 2026 7:38 AM
To: Piotr Gonzales
Subject: RE: plan question before your board meeting
Piotr, quick ones, I'm in and out all day. Are we on the right plan? What do we do about apartments, and the
gallon meters? Jeffrey has people on autopay in the old system, how do those come over? And when do we
start. Board wants to hear on the 28th.
K
From: Piotr Gonzales
Sent: Monday, January 5, 2026 10:15 AM
To: Karen Gray
Subject: plan question before your board meeting
Karen, your load workbook is attached. Let me know if you have questions on the plan. It would be good to
settle that before the load.
Piotr
```

## GRWD\_Resolution\_2024-11\_Rates.pdf

[Open the file](inputs/GRWD_Resolution_2024-11_Rates.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Germantown Ridge Water District   Resolution No. 2024-11   page 1
GERMANTOWN RIDGE WATER DISTRICT
Multnomah County, Oregon
RESOLUTION NO. 2024-11
A RESOLUTION ADOPTING RATES AND CHARGES FOR WATER SERVICE, AND
REPEALING RESOLUTION NO. 2022-07
WHEREAS, the Board of Commissioners held a public hearing on the proposed rates on November 20,
2024, after published notice; and
WHEREAS, the Board finds the rates below necessary to operate the system and to repay the 2019
Reservoir Bonds;
NOW, THEREFORE, BE IT RESOLVED by the Board of Commissioners that the following rates and
charges apply to every bill with a reading date on or after January 1, 2025:
Section 1. Definitions
(a) "ccf" means one hundred cubic feet of water.
(b) "Dwelling Unit" means a house, an apartment, a manufactured home space, or any other separate set
of rooms with its own kitchen, and includes an accessory dwelling unit on the same service.
(c) "Residential" means a service whose water is used by one or more Dwelling Units. "Irrigation"
means a service used only for landscape watering. "Non-residential" means any other service.
(d) "Reading period" means the period between two regular readings, about two months. The six
regular readings are taken in the last week of February, April, June, August, October and December.
Section 2. Measurement of usage
(a) Usage is billed in whole ccf. Any fraction of a ccf is left unbilled for the period and is picked up at
the next reading, so that over time every customer pays for all water delivered and for no more. A
register that does not read in ccf is converted to ccf.
(b) Where one customer at one premises is served by more than one meter, usage on all the meters is
added together before Section 4 is applied, and a Service Charge is due for each meter.
Section 3. Service Charge
A Service Charge is due for each meter in each reading period, whether or not water is used:

--- page 2 of 3 ---
Germantown Ridge Water District   Resolution No. 2024-11   page 2
Meter size
Service Charge
Meter equivalents
5/8 inch
$36.20
1
3/4 inch
$50.80
1.5
1 inch
$81.90
2.5
1 1/2 inch
$156.40
5
2 inch
$246.10
8
3 inch
$486.00
16
4 inch
$753.50
25
Section 4. Volume Charge
(a) Residential, for each reading period:
Block
Usage for each Dwelling Unit
Per ccf
1
First 12 ccf
$3.42
2
Over 12 and up to 30 ccf
$5.16
3
Over 30 ccf
$8.07
The limits of the blocks are multiplied by the number of Dwelling Units on the service.
(b) Non-residential: $4.31 per ccf.
(c) Irrigation: $7.28 per ccf at reading dates from July 1 through October 31, and $4.90 per ccf at all
other reading dates.
Section 5. Pumping Charge
For every ccf billed to a service in the Middle Zone, $0.58. For every ccf billed to a service in the
Upper Zone, $1.24. There is no Pumping Charge in the Lower Zone.
Section 6. Service outside the District
For a service outside the boundary of the District, the charges in Sections 3 and 4 are multiplied by 1.5.
No other charge is multiplied.
Section 7. Reservoir Capital Charge
(a) A Reservoir Capital Charge of $17.25 is due in each reading period for each Dwelling Unit on a
Residential service, and for each meter equivalent on a Non-residential or Irrigation service. Meter
equivalents are those in Section 3, added together where there is more than one meter.
(b) The Reservoir Capital Charge is charged in full to the customer of record at each regular reading. It
is not charged on a closing bill, and it is not prorated or discounted.

--- page 3 of 3 ---
Germantown Ridge Water District   Resolution No. 2024-11   page 3
Section 8. City fee
For a service inside the area annexed to the City, a fee of 5 percent of the charges in Sections 3, 4, 5 and
10 is added and is paid over to the City under the franchise agreement. The City fee is not taken on the
Reservoir Capital Charge.
Section 9. Low-Income Assistance
For a customer enrolled in Low-Income Assistance, the Service Charge and the Block 1 Volume
Charge are reduced by 40 percent. Other charges are not reduced.
Section 10. Private fire lines
For each private fire line, $9.10 for each inch of diameter in each reading period. Fire lines are not
metered.
Section 11. Opening and closing bills
Where a customer opens or closes an account and the bill covers fewer than 50 days, the charges in
Sections 3 and 10 are multiplied by the number of days divided by 60. The block limits in Section 4(a),
after multiplying by Dwelling Units, are multiplied in the same way and rounded up to a whole ccf.
Section 12. Form of bill, rounding and late payment
(a) Each bill shows the usage, the total due and, each as its own line, the Reservoir Capital Charge and
the City fee. Other charges may be shown separately or together.
(b) Each charge is worked out to the nearest cent, a half cent going up.
(c) A late charge of $12.00 is added once to any bill unpaid 30 days after the bill date. Customers
enrolled in Low-Income Assistance are not charged it.
Section 13. No variance
No officer or employee of the District may charge more or less than the rates in this Resolution. The
rates may be changed only by resolution of the Board.
ADOPTED by the Board of Commissioners this 11th day of December, 2024.
Sara Fontenot (signed)
President
Juan Simpson (signed)
Secretary-Treasurer
```

## GRWD\_accounts\_export\_2026-01-09.xlsx

[Open the file](inputs/GRWD_accounts_export_2026-01-09.xlsx) · Excel workbook, 50 KB

**Sheet: Accounts**

| Acct | Status | ServiceAddr | Class | DU | District | Zone | City | LIA | FireDia | Route | Seq | Opened | Closed | Balance | Autopay |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1007-01 | A | 5404 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 10 | 1997-09-21 |   | 74.08 |   |
| 1045-01 | A | 6150 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 20 | 2019-03-26 |   | 74.08 | Y |
| 1074-02 | A | 6219 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 30 | 1999-06-11 |   | 0 |   |
| 1098-01 | A | 7483 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 40 | 2018-04-08 |   | 96.59 |   |
| 1079-01 | A | 8011 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 50 | 2023-08-20 |   | 92.03 | Y |
| 1139-01 | A | 8234 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 60 | 2001-12-11 |   | 104.63 | Y |
| 1158-01 | A | 8327 NW Ferrymans Ct | MF | 4 | IN | L | Y |   |   | 1 | 70 | 1993-09-04 |   | 269.77 | Y |
| 1044-01 | A | 8845 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 80 | 1995-06-17 |   | 81.26 |   |
| 1076-01 | A | 8931 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 90 | 2021-04-08 |   | 84.85 |   |
| 1067-01 | A | 9428 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 100 | 1988-01-02 |   | 0 |   |
| 1018-01 | A | 10200 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 110 | 2015-02-09 |   | 99.21 | Y |
| 1003-01 | A | 10512 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 120 | 1994-03-10 |   | -83.09 |   |
| 1126-03 | A | 10967 NW Ferrymans Ct | SF | 1 | IN | L |   |   |   | 1 | 130 | 2010-07-19 |   | 91.07 | Y |
| 1143-02 | A | 11399 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 140 | 1988-04-03 |   | 115.47 |   |
| 1061-01 | A | 11698 NW Ferrymans Ct | SF | 2 | IN | L | Y |   |   | 1 | 150 | 2018-02-28 |   | 0 |   |
| 1049-01 | A | 12065 NW Ferrymans Ct | NR |   | IN | L | Y |   |   | 1 | 160 | 1993-03-06 |   | 130.29 |   |
| 1146-01 | A | 12694 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 170 | 2020-07-19 |   | 84.85 | Y |
| 1100-01 | A | 12792 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 180 | 2005-10-27 |   | 0 |   |
| 1155-01 | C | 13372 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 190 | 2006-08-20 | 2025-01-08 | 0 |   |
| 1155-02 | A | 13372 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 190 | 2025-01-08 |   | 77.67 |   |
| 1071-01 | A | 14080 NW Ferrymans Ct | IR |   | IN | L | Y |   |   | 1 | 200 | 2019-02-02 |   | 136.43 | Y |
| 1046-01 | A | 14452 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 210 | 2020-04-22 |   | 74.08 | Y |
| 1121-02 | A | 14511 NW Ferrymans Ct | SF | 1 | IN | L | Y |   |   | 1 | 220 | 2006-08-16 |   | 99.21 |   |
| 1147-01 | A | 5863 NW Old Tannery Ave | SF | 2 | IN | L | Y |   |   | 1 | 230 | 2015-05-10 |   | 128.16 |   |
| 1140-01 | A | 5997 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 240 | 2008-06-07 |   | 0 |   |
| 1090-02 | A | 6555 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 250 | 2018-12-25 |   | 0 |   |
| 1050-01 | A | 6832 NW Old Tannery Ave | SF | 1 | IN | L | Y | Y |   | 1 | 260 | 2013-05-13 |   | 0 |   |
| 1124-01 | A | 6868 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 270 | 2005-11-04 |   | -53.65 |   |
| 1068-01 | C | 7085 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 280 | 2007-03-12 | 2025-09-22 | 0 |   |
| 1068-02 | A | 7085 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 280 | 2025-09-22 |   | 181.28 |   |
| 1054-01 | A | 7219 NW Old Tannery Ave | NR |   | IN | L | Y |   | 6 | 1 | 290 | 1991-09-01 |   | 0 |   |
| 1105-01 | A | 7678 NW Old Tannery Ave | NR |   | IN | L | Y |   |   | 1 | 300 | 2005-03-21 |   | 0 |   |
| 1132-01 | A | 7924 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 310 | 2012-02-23 |   | 195.44 | Y |
| 1020-01 | A | 9191 NW Old Tannery Ave | SF | 1 | IN | L | Y | Y |   | 1 | 320 | 1988-01-15 |   | 53.84 |   |
| 1022-04 | A | 9278 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 330 | 2022-02-14 |   | 84.23 | Y |
| 1138-01 | A | 9425 NW Old Tannery Ave | NR |   | IN | L | Y |   |   | 1 | 340 | 1990-11-26 |   | 83.28 | Y |
| 1119-02 | A | 9727 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 350 | 1999-09-22 |   | 99.21 |   |
| 1081-02 | A | 10791 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 360 | 2012-09-23 |   | 102.25 | Y |
| 1036-01 | A | 11277 NW Old Tannery Ave | MF | 12 | IN | L | Y |   |   | 1 | 370 | 2008-06-16 |   | 874.36 |   |
| 1096-03 | A | 11607 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 380 | 2012-12-22 |   | 67.13 |   |
| 1042-01 | A | 11856 NW Old Tannery Ave | NR |   | IN | L |   |   | 4 | 1 | 390 | 1994-04-26 |   | 0 |   |
| 1134-01 | A | 13030 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 400 | 2009-06-21 |   | 0 |   |
| 1019-01 | A | 14194 NW Old Tannery Ave | SF | 1 | IN | L |   |   |   | 1 | 410 | 2001-05-12 |   | 94.49 |   |
| 1013-01 | A | 14432 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 420 | 1997-05-17 |   | 0 |   |
| 1011-02 | A | 14636 NW Old Tannery Ave | MF | 6 | IN | L | Y |   |   | 1 | 430 | 1994-08-19 |   | 955.17 |   |
| 1078-03 | A | 14727 NW Old Tannery Ave | SF | 1 | IN | L | Y |   |   | 1 | 440 | 2006-10-14 |   | 0 |   |
| 1060-01 | A | 5710 NW Quarry St | NR |   | IN | L |   |   |   | 1 | 450 | 2013-02-22 |   | 224.16 |   |
| 1152-01 | A | 5736 NW Quarry St | SF | 1 | IN | L | Y | Y |   | 1 | 460 | 2019-07-06 |   | 53.84 |   |
| 1027-01 | A | 6298 NW Quarry St | NR |   | IN | L | Y |   | 8 | 1 | 470 | 2015-10-25 |   | 5171.63 |   |
| 1069-01 | A | 6826 NW Quarry St | SF | 1 | IN | L | Y |   |   | 1 | 480 | 2006-08-17 |   | 81.26 |   |
| 1154-01 | A | 7444 NW Quarry St | SF | 1 | IN | L | Y |   |   | 1 | 490 | 2012-06-12 |   | 0 |   |
| 1016-02 | A | 7672 NW Quarry St | SF | 1 | IN | L | Y |   |   | 1 | 500 | 2010-06-05 |   | 0 |   |
| 1108-01 | A | 7678 NW Quarry St | MF | 8 | IN | L | Y |   |   | 1 | 510 | 2019-10-10 |   | 492.26 |   |
| 1012-02 | A | 7949 NW Quarry St | SF | 1 | IN | L |   |   |   | 1 | 520 | 2004-03-06 |   | 87.65 |   |
| 1062-01 | A | 8522 NW Quarry St | SF | 1 | IN | L | Y |   |   | 1 | 530 | 1994-09-21 |   | 81.26 |   |
| 1112-02 | A | 8945 NW Quarry St | NR |   | IN | L | Y |   |   | 1 | 540 | 1990-08-04 |   | 798.84 |   |
| 1130-02 | A | 9176 NW Quarry St | SF | 1 | IN | L | Y |   |   | 1 | 550 | 1991-12-12 |   | 0 |   |
| 1001-02 | A | 9914 NW Quarry St | SF | 2 | IN | L |   |   |   | 1 | 560 | 2000-09-12 |   | 94.64 |   |
| 1033-02 | A | 10967 NW Quarry St | MF | 3 | IN | L |   |   |   | 1 | 570 | 1990-11-22 |   | 205.47 |   |

… (382 more rows and more columns in the original file)

**Sheet: Meters**

| Acct | MeterNo | Size | Dials | ReadsIn | Installed |
|---|---|---|---|---|---|
| 1007-01 | 70204965 | 5/8 | 5 | CCF | 2005-07-13 |
| 1045-01 | 70704242 | 5/8 | 5 | CCF | 2007-06-22 |
| 1074-02 | 70149365 | 5/8 | 5 | CCF | 1999-07-12 |
| 1098-01 | 70761561 | 3/4 | 4 | CCF | 2008-10-04 |
| 1079-01 | 70204215 | 5/8 | 4 | CCF | 2000-11-27 |
| 1139-01 | 70653518 | 5/8 | 5 | CCF | 1994-10-17 |
| 1158-01 | 58133065 | 1 | 5 | CCF | 2001-08-20 |
| 1044-01 | 70246699 | 5/8 | 5 | CCF | 2014-11-19 |
| 1076-01 | 70122252 | 5/8 | 5 | CCF | 2003-08-03 |
| 1067-01 | 58384699 | 5/8 | 5 | CCF | 2004-03-22 |
| 1018-01 | 58952593 | 5/8 | 5 | CCF | 2007-10-19 |
| 1003-01 | 70806922 | 5/8 | 4 | CCF | 2003-08-19 |
| 1126-03 | 63756876 | 5/8 | 5 | CCF | 2000-10-01 |
| 1143-02 | 58507370 | 5/8 | 4 | CCF | 2009-10-27 |
| 1061-01 | 63593039 | 3/4 | 5 | CCF | 2003-05-18 |
| 1049-01 | 70890355 | 3/4 | 5 | CCF | 1995-06-02 |
| 1146-01 | 58689211 | 5/8 | 4 | CCF | 2004-03-13 |
| 1100-01 | 70301402 | 5/8 | 5 | CCF | 2014-07-10 |
| 1155-02 | 70906769 | 5/8 | 5 | CCF | 2012-03-07 |
| 1071-01 | 58244164 | 1 | 5 | CCF | 2004-10-21 |
| 1046-01 | 63650155 | 5/8 | 4 | CCF | 1994-10-12 |
| 1121-02 | 63750697 | 5/8 | 4 | CCF | 2011-12-01 |
| 1147-01 | 58722966 | 5/8 | 5 | CCF | 1995-03-10 |
| 1140-01 | 63956378 | 5/8 | 5 | CCF | 2001-10-04 |
| 1090-02 | 58328887 | 3/4 | 5 | CCF | 1994-04-23 |
| 1050-01 | 58459312 | 5/8 | 4 | CCF | 2014-09-06 |
| 1124-01 | 70762905 | 5/8 | 5 | CCF | 1998-11-01 |
| 1068-02 | 58118796 | 3/4 | 5 | CCF | 1996-03-12 |
| 1054-01 | 58425533 | 2 | 6 | CCF | 2007-04-21 |
| 1105-01 | 70989332 | 1 | 5 | CCF | 2000-07-08 |
| 1132-01 | 63522889 | 5/8 | 4 | CCF | 2009-06-11 |
| 1020-01 | 63666072 | 5/8 | 5 | CCF | 2018-10-22 |
| 1022-04 | 58510523 | 5/8 | 5 | CCF | 2006-03-15 |
| 1138-01 | 58834507 | 5/8 | 5 | CCF | 2008-05-07 |
| 1119-02 | 58983858 | 5/8 | 5 | CCF | 2017-08-25 |
| 1081-02 | 70767264 | 3/4 | 5 | CCF | 1995-11-28 |
| 1036-01 | 70145887 | 2 | 6 | CCF | 2008-05-11 |
| 1096-03 | 70784242 | 5/8 | 5 | CCF | 2002-11-23 |
| 1042-01 | 58532463 | 1.5 | 5 | CCF | 1998-11-03 |
| 1134-01 | 70671506 | 3/4 | 4 | CCF | 2010-08-13 |
| 1019-01 | 70320555 | 5/8 | 4 | CCF | 1997-09-25 |
| 1013-01 | 58537089 | 5/8 | 4 | CCF | 2014-06-18 |
| 1011-02 | 63138701 | 1.5 | 5 | CCF | 2001-06-27 |
| 1078-03 | 63972388 | 5/8 | 4 | CCF | 2007-11-27 |
| 1060-01 | 58541679 | 1 | 5 | CCF | 2008-11-11 |
| 1152-01 | 58644453 | 5/8 | 4 | CCF | 1999-04-25 |
| 1027-01 | 63183047 | 4 | 6 | CCF | 2008-03-03 |
| 1069-01 | 70691610 | 5/8 | 5 | CCF | 1997-10-12 |
| 1154-01 | 70827845 | 3/4 | 5 | CCF | 2001-09-17 |
| 1016-02 | 63592393 | 5/8 | 5 | CCF | 2005-08-03 |
| 1108-01 | 63970946 | 1.5 | 4 | CCF | 1996-09-01 |
| 1012-02 | 70480331 | 5/8 | 5 | CCF | 2009-06-13 |
| 1062-01 | 70627017 | 5/8 | 4 | CCF | 2015-08-03 |
| 1112-02 | 70985041 | 2 | 6 | CCF | 2001-12-27 |
| 1112-02 | 70684781 | 5/8 | 5 | CCF | 1998-04-16 |
| 1130-02 | 70970356 | 3/4 | 4 | CCF | 2015-09-21 |
| 1001-02 | 70500304 | 5/8 | 4 | CCF | 2019-08-22 |
| 1033-02 | 70310361 | 1 | 5 | CCF | 2000-10-07 |
| 1128-05 | 63541233 | 3/4 | 5 | CCF | 2013-07-19 |

… (368 more rows in the original file)

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Status | A / C | active / closed (closed in 2025 only; older ones are in the archive file) |
| Class | SF | single family |
| Class | MF | multi-family, incl. duplex and up |
| Class | NR | non-residential |
| Class | IR | irrigation only |
| DU | number | dwelling units on the service (residential only) |
| District | IN / OUT | inside or outside District boundary |
| Zone | L / M / U | lower, middle, upper pressure zone |
| City | Y | inside the annexed area, City fee applies |
| LIA | Y | on Low-Income Assistance |
| FireDia | inches | private fire line diameter |
| Balance |   | owed as of the export, 1/9/2026, after the January 5 bills. Minus is a credit |
| ReadsIn | CCF / GAL | what the register shows (CCF = the dial reads hundreds of cubic feet; GAL = gallons) |
| Dials | number | digits in the reading as Reggie keys it |
| Meters sheet |   | each meter in the ground is listed once, under the account that has it now |

## GRWD\_bills\_2025.csv

[Open the file](inputs/GRWD_bills_2025.csv) · CSV table, 181 KB

| BillNo | Cycle | Acct | From | To | Days | UsageCCF | Water | Reservoir | CityFee | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 48211 | 2025-02 | 1007-01 | 12/30/2024 | 02/25/2025 | 57 | 5 | 53.30 | 17.25 | 3.53 | 74.08 |
| 48212 | 2025-02 | 1045-01 | 12/30/2024 | 02/25/2025 | 57 | 5 | 53.30 | 17.25 | 3.53 | 74.08 |
| 48213 | 2025-02 | 1074-02 | 12/30/2024 | 02/25/2025 | 57 | 12 | 77.24 | 17.25 | 4.72 | 99.21 |
| 48214 | 2025-02 | 1098-01 | 12/30/2024 | 02/25/2025 | 57 | 8 | 78.16 | 17.25 | 4.77 | 100.18 |
| 48215 | 2025-02 | 1079-01 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 4.21 | 88.44 |
| 48216 | 2025-02 | 1139-01 | 12/30/2024 | 02/25/2025 | 57 | 11 | 73.82 | 17.25 | 4.55 | 95.62 |
| 48217 | 2025-02 | 1158-01 | 12/30/2024 | 02/25/2025 | 57 | 27 | 174.24 | 69.00 | 12.16 | 255.40 |
| 48218 | 2025-02 | 1044-01 | 12/30/2024 | 02/25/2025 | 57 | 7 | 60.14 | 17.25 | 3.87 | 81.26 |
| 48219 | 2025-02 | 1076-01 | 12/30/2024 | 02/25/2025 | 57 | 8 | 63.56 | 17.25 | 4.04 | 84.85 |
| 48220 | 2025-02 | 1067-01 | 12/30/2024 | 02/25/2025 | 57 | 8 | 63.56 | 17.25 | 4.04 | 84.85 |
| 48221 | 2025-02 | 1018-01 | 12/30/2024 | 02/25/2025 | 57 | 11 | 73.82 | 17.25 | 4.55 | 95.62 |
| 48222 | 2025-02 | 1003-01 | 12/30/2024 | 02/25/2025 | 57 | 21 | 123.68 | 17.25 | 7.05 | 147.98 |
| 48223 | 2025-02 | 1126-03 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 0 | 84.23 |
| 48224 | 2025-02 | 1143-02 | 12/30/2024 | 02/25/2025 | 57 | 15 | 92.72 | 17.25 | 5.50 | 115.47 |
| 48225 | 2025-02 | 1061-01 | 12/30/2024 | 02/25/2025 | 57 | 10 | 85.00 | 34.50 | 5.98 | 125.48 |
| 48226 | 2025-02 | 1049-01 | 12/30/2024 | 02/25/2025 | 57 | 11 | 98.21 | 25.88 | 6.20 | 130.29 |
| 48227 | 2025-02 | 1146-01 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 4.21 | 88.44 |
| 48228 | 2025-02 | 1100-01 | 12/30/2024 | 02/25/2025 | 57 | 4 | 49.88 | 17.25 | 3.36 | 70.49 |
| 48229 | 2025-02 | 1155-01 | 12/30/2024 | 01/08/2025 | 9 | 1 | 8.85 | 0 | 0.44 | 9.29 |
| 48230 | 2025-02 | 1155-02 | 01/08/2025 | 02/25/2025 | 48 | 5 | 46.06 | 17.25 | 3.17 | 66.48 |
| 48231 | 2025-02 | 1071-01 | 12/30/2024 | 02/25/2025 | 57 | 0 | 81.90 | 43.13 | 6.25 | 131.28 |
| 48232 | 2025-02 | 1046-01 | 12/30/2024 | 02/25/2025 | 57 | 6 | 56.72 | 17.25 | 3.70 | 77.67 |
| 48233 | 2025-02 | 1121-02 | 12/30/2024 | 02/25/2025 | 57 | 10 | 70.40 | 17.25 | 4.38 | 92.03 |
| 48234 | 2025-02 | 1147-01 | 12/30/2024 | 02/25/2025 | 57 | 15 | 92.72 | 34.50 | 6.36 | 133.58 |
| 48235 | 2025-02 | 1140-01 | 12/30/2024 | 02/25/2025 | 57 | 13 | 82.40 | 17.25 | 4.98 | 104.63 |
| 48236 | 2025-02 | 1090-02 | 12/30/2024 | 02/25/2025 | 57 | 5 | 67.90 | 17.25 | 4.26 | 89.41 |
| 48237 | 2025-02 | 1050-01 | 12/30/2024 | 02/25/2025 | 57 | 14 | 56.66 | 17.25 | 3.70 | 77.61 |
| 48238 | 2025-02 | 1124-01 | 12/30/2024 | 02/25/2025 | 57 | 5 | 53.30 | 17.25 | 0 | 70.55 |
| 48239 | 2025-02 | 1068-01 | 12/30/2024 | 02/25/2025 | 57 | 7 | 74.74 | 17.25 | 0 | 91.99 |
| 48240 | 2025-02 | 1054-01 | 12/30/2024 | 02/25/2025 | 57 | 110 | 774.80 | 138.00 | 45.64 | 958.44 |
| 48241 | 2025-02 | 1105-01 | 12/30/2024 | 02/25/2025 | 57 | 43 | 267.23 | 43.13 | 15.52 | 325.88 |
| 48242 | 2025-02 | 1132-01 | 12/30/2024 | 02/25/2025 | 57 | 29 | 164.96 | 17.25 | 0 | 182.21 |
| 48243 | 2025-02 | 1020-01 | 12/30/2024 | 02/25/2025 | 57 | 7 | 36.08 | 17.25 | 2.67 | 56.00 |
| 48244 | 2025-02 | 1022-04 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 0 | 84.23 |
| 48245 | 2025-02 | 1138-01 | 12/30/2024 | 02/25/2025 | 57 | 6 | 62.06 | 17.25 | 3.97 | 83.28 |
| 48246 | 2025-02 | 1119-02 | 12/30/2024 | 02/25/2025 | 57 | 13 | 82.40 | 17.25 | 4.98 | 104.63 |
| 48247 | 2025-02 | 1081-02 | 12/30/2024 | 02/25/2025 | 57 | 9 | 81.58 | 17.25 | 0 | 98.83 |
| 48248 | 2025-02 | 1036-01 | 12/30/2024 | 02/25/2025 | 57 | 114 | 635.98 | 207.00 | 42.15 | 885.13 |
| 48249 | 2025-02 | 1096-03 | 12/30/2024 | 02/25/2025 | 57 | 3 | 46.46 | 17.25 | 0 | 63.71 |
| 48250 | 2025-02 | 1042-01 | 12/30/2024 | 02/25/2025 | 57 | 84 | 554.84 | 86.25 | 0 | 641.09 |
| 48251 | 2025-02 | 1134-01 | 12/30/2024 | 02/25/2025 | 57 | 4 | 64.48 | 17.25 | 4.09 | 85.82 |
| 48252 | 2025-02 | 1019-01 | 12/30/2024 | 02/25/2025 | 57 | 10 | 70.40 | 17.25 | 0 | 87.65 |
| 48253 | 2025-02 | 1013-01 | 12/30/2024 | 02/25/2025 | 57 | 6 | 56.72 | 17.25 | 3.70 | 77.67 |
| 48254 | 2025-02 | 1011-02 | 12/30/2024 | 02/25/2025 | 57 | 59 | 358.18 | 103.50 | 23.08 | 484.76 |
| 48255 | 2025-02 | 1078-03 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 4.21 | 88.44 |
| 48256 | 2025-02 | 1060-01 | 12/30/2024 | 02/25/2025 | 57 | 23 | 181.03 | 43.13 | 0 | 224.16 |
| 48257 | 2025-02 | 1152-01 | 12/30/2024 | 02/25/2025 | 57 | 7 | 36.08 | 17.25 | 2.67 | 56.00 |
| 48258 | 2025-02 | 1027-01 | 12/30/2024 | 02/25/2025 | 57 | 890 | 4662.20 | 431.25 | 254.67 | 5348.12 |
| 48259 | 2025-02 | 1069-01 | 12/30/2024 | 02/25/2025 | 57 | 8 | 63.56 | 17.25 | 4.04 | 84.85 |
| 48260 | 2025-02 | 1154-01 | 12/30/2024 | 02/25/2025 | 57 | 18 | 122.80 | 17.25 | 7.00 | 147.05 |
| 48261 | 2025-02 | 1016-02 | 12/30/2024 | 02/25/2025 | 57 | 18 | 108.20 | 17.25 | 6.27 | 131.72 |
| 48262 | 2025-02 | 1108-01 | 12/30/2024 | 02/25/2025 | 57 | 54 | 341.08 | 138.00 | 23.95 | 503.03 |
| 48263 | 2025-02 | 1012-02 | 12/30/2024 | 02/25/2025 | 57 | 9 | 66.98 | 17.25 | 0 | 84.23 |
| 48264 | 2025-02 | 1062-01 | 12/30/2024 | 02/25/2025 | 57 | 8 | 63.56 | 17.25 | 4.04 | 84.85 |
| 48265 | 2025-02 | 1112-02 | 12/30/2024 | 02/25/2025 | 57 | 87 | 657.27 | 155.25 | 40.63 | 853.15 |
| 48266 | 2025-02 | 1130-02 | 12/30/2024 | 02/25/2025 | 57 | 9 | 81.58 | 17.25 | 4.94 | 103.77 |
| 48267 | 2025-02 | 1001-02 | 12/30/2024 | 02/25/2025 | 57 | 8 | 63.56 | 34.50 | 0 | 98.06 |
| 48268 | 2025-02 | 1033-02 | 12/30/2024 | 02/25/2025 | 57 | 20 | 150.30 | 51.75 | 0 | 202.05 |
| 48269 | 2025-02 | 1128-04 | 12/30/2024 | 02/25/2025 | 57 | 5 | 67.90 | 17.25 | 4.26 | 89.41 |

… (2,485 more rows in the original file)

## GRWD\_meter\_reads\_2025.csv

[Open the file](inputs/GRWD_meter_reads_2025.csv) · CSV table, 155 KB

| Cycle | Acct | MeterNo | PrevDate | PrevRead | CurrDate | CurrRead | ReadCode |
|---|---|---|---|---|---|---|---|
| 2025-02 | 1007-01 | 70204965 | 12/30/2024 | 49974 | 02/25/2025 | 49979 | A |
| 2025-02 | 1045-01 | 70704242 | 12/30/2024 | 44786 | 02/25/2025 | 44791 | A |
| 2025-02 | 1074-02 | 70149365 | 12/30/2024 | 40710 | 02/25/2025 | 40722 | A |
| 2025-02 | 1098-01 | 70761561 | 12/30/2024 | 3717 | 02/25/2025 | 3725 | A |
| 2025-02 | 1079-01 | 70204215 | 12/30/2024 | 5188 | 02/25/2025 | 5197 | A |
| 2025-02 | 1139-01 | 70653518 | 12/30/2024 | 70660 | 02/25/2025 | 70671 | A |
| 2025-02 | 1158-01 | 58133065 | 12/30/2024 | 31140 | 02/25/2025 | 31167 | A |
| 2025-02 | 1044-01 | 70246699 | 12/30/2024 | 61368 | 02/25/2025 | 61375 | A |
| 2025-02 | 1076-01 | 70122252 | 12/30/2024 | 54487 | 02/25/2025 | 54495 | A |
| 2025-02 | 1067-01 | 58384699 | 12/30/2024 | 36795 | 02/25/2025 | 36803 | A |
| 2025-02 | 1018-01 | 58952593 | 12/30/2024 | 75287 | 02/25/2025 | 75298 | A |
| 2025-02 | 1003-01 | 70806922 | 12/30/2024 | 3511 | 02/25/2025 | 3532 | A |
| 2025-02 | 1126-03 | 63756876 | 12/30/2024 | 72574 | 02/25/2025 | 72583 | A |
| 2025-02 | 1143-02 | 58507370 | 12/30/2024 | 4968 | 02/25/2025 | 4983 | A |
| 2025-02 | 1061-01 | 63593039 | 12/30/2024 | 72273 | 02/25/2025 | 72283 | A |
| 2025-02 | 1049-01 | 70890355 | 12/30/2024 | 46633 | 02/25/2025 | 46644 | A |
| 2025-02 | 1146-01 | 58689211 | 12/30/2024 | 5014 | 02/25/2025 | 5023 | A |
| 2025-02 | 1100-01 | 70301402 | 12/30/2024 | 56697 | 02/25/2025 | 56701 | A |
| 2025-02 | 1155-01 | 70906769 | 12/30/2024 | 60716 | 01/08/2025 | 60717 | C |
| 2025-02 | 1155-02 | 70906769 | 01/08/2025 | 60717 | 02/25/2025 | 60722 | O |
| 2025-02 | 1071-01 | 58244164 | 12/30/2024 | 74296 | 02/25/2025 | 74296 | A |
| 2025-02 | 1046-01 | 63650155 | 12/30/2024 | 6946 | 02/25/2025 | 6952 | A |
| 2025-02 | 1121-02 | 63750697 | 12/30/2024 | 3314 | 02/25/2025 | 3324 | A |
| 2025-02 | 1147-01 | 58722966 | 12/30/2024 | 66818 | 02/25/2025 | 66833 | A |
| 2025-02 | 1140-01 | 63956378 | 12/30/2024 | 72245 | 02/25/2025 | 72258 | A |
| 2025-02 | 1090-02 | 58328887 | 12/30/2024 | 44219 | 02/25/2025 | 44224 | A |
| 2025-02 | 1050-01 | 58459312 | 12/30/2024 | 6251 | 02/25/2025 | 6265 | A |
| 2025-02 | 1124-01 | 70762905 | 12/30/2024 | 68208 | 02/25/2025 | 68213 | A |
| 2025-02 | 1068-01 | 58118796 | 12/30/2024 | 58383 | 02/25/2025 | 58390 | A |
| 2025-02 | 1054-01 | 58425533 | 12/30/2024 | 33844 | 02/25/2025 | 33954 | A |
| 2025-02 | 1105-01 | 70989332 | 12/30/2024 | 66757 | 02/25/2025 | 66800 | A |
| 2025-02 | 1132-01 | 63522889 | 12/30/2024 | 6293 | 02/25/2025 | 6322 | A |
| 2025-02 | 1020-01 | 63666072 | 12/30/2024 | 57112 | 02/25/2025 | 57119 | A |
| 2025-02 | 1022-04 | 58510523 | 12/30/2024 | 25150 | 02/25/2025 | 25159 | A |
| 2025-02 | 1138-01 | 58834507 | 12/30/2024 | 43362 | 02/25/2025 | 43368 | A |
| 2025-02 | 1119-02 | 58983858 | 12/30/2024 | 34372 | 02/25/2025 | 34385 | A |
| 2025-02 | 1081-02 | 70767264 | 12/30/2024 | 40848 | 02/25/2025 | 40857 | A |
| 2025-02 | 1036-01 | 70145887 | 12/30/2024 | 14672 | 02/25/2025 | 14786 | A |
| 2025-02 | 1096-03 | 70784242 | 12/30/2024 | 43795 | 02/25/2025 | 43798 | A |
| 2025-02 | 1042-01 | 58532463 | 12/30/2024 | 29888 | 02/25/2025 | 29972 | A |
| 2025-02 | 1134-01 | 70671506 | 12/30/2024 | 6340 | 02/25/2025 | 6344 | A |
| 2025-02 | 1019-01 | 70320555 | 12/30/2024 | 7264 | 02/25/2025 | 7274 | A |
| 2025-02 | 1013-01 | 58537089 | 12/30/2024 | 6290 | 02/25/2025 | 6296 | A |
| 2025-02 | 1011-02 | 63138701 | 12/30/2024 | 28962 | 02/25/2025 | 29021 | A |
| 2025-02 | 1078-03 | 63972388 | 12/30/2024 | 4269 | 02/25/2025 | 4278 | A |
| 2025-02 | 1060-01 | 58541679 | 12/30/2024 | 70380 | 02/25/2025 | 70403 | A |
| 2025-02 | 1152-01 | 58644453 | 12/30/2024 | 3780 | 02/25/2025 | 3787 | A |
| 2025-02 | 1027-01 | 63183047 | 12/30/2024 | 21055 | 02/25/2025 | 21945 | E |
| 2025-02 | 1069-01 | 70691610 | 12/30/2024 | 32654 | 02/25/2025 | 32662 | A |
| 2025-02 | 1154-01 | 70827845 | 12/30/2024 | 75766 | 02/25/2025 | 75784 | A |
| 2025-02 | 1016-02 | 63592393 | 12/30/2024 | 70119 | 02/25/2025 | 70137 | A |
| 2025-02 | 1108-01 | 63970946 | 12/30/2024 | 4627 | 02/25/2025 | 4681 | A |
| 2025-02 | 1012-02 | 70480331 | 12/30/2024 | 69775 | 02/25/2025 | 69784 | A |
| 2025-02 | 1062-01 | 70627017 | 12/30/2024 | 5602 | 02/25/2025 | 5610 | A |
| 2025-02 | 1112-02 | 70985041 | 12/30/2024 | 40915 | 02/25/2025 | 40983 | A |
| 2025-02 | 1112-02 | 70684781 | 12/30/2024 | 38374 | 02/25/2025 | 38393 | A |
| 2025-02 | 1130-02 | 70970356 | 12/30/2024 | 4634 | 02/25/2025 | 4643 | A |
| 2025-02 | 1001-02 | 70500304 | 12/30/2024 | 5129 | 02/25/2025 | 5137 | A |
| 2025-02 | 1033-02 | 70310361 | 12/30/2024 | 66521 | 02/25/2025 | 66541 | A |

… (2,509 more rows in the original file)

## TapLedger\_UB\_6.2\_Load\_Workbook.xlsx

[Open the file](inputs/TapLedger_UB_6.2_Load_Workbook.xlsx) · Excel workbook, 11 KB

**Sheet: README**

- TapLedger UB 6.2  -  Load Workbook
- Customer: Germantown Ridge Water District          Order: TL-25-1187          Plan: District
- Fill in every sheet and return the workbook. Setup Guide chapter 14 gives the rules for each sheet.
- Do not rename sheets or headings, and do not add columns. Grey rows are examples: delete them.
- Dates as mm/dd/yyyy. Money and rates as plain numbers. Leave a cell empty when it does not apply.
- Accounts: Name and MailAddr may be left empty and loaded later from your own file.
- Load order: Company, Classes, RateCodes, SizeTable, Blocks, Accounts, Meters, ServiceLines. The load stops at the first sheet with an error.

**Sheet: Company**

| Setting | Value | Allowed |
|---|---|---|
| BILL\_UNIT |   | CCF or KGAL |
| CYCLE |   | MONTHLY, BIMONTHLY or QUARTERLY |
| PRORATE |   | Y or N |
| PRORATE\_BELOW |   | days, 1 to 99 |
| NOMINAL\_DAYS |   | days, 1 to 99 |
| FINAL\_FLAT |   | Y or N |
| LATE\_TYPE |   | FLAT or PERCENT |
| LATE\_AMOUNT |   | dollars, or percent |
| LATE\_DAYS |   | days after bill date, 1 to 99 |
| LATE\_REPEAT |   | Y or N |
| HIGH\_PCT |   | reading check, percent of same cycle last year |
| LOW\_PCT |   | reading check, percent of same cycle last year |

**Sheet: Classes**

| Class | Description | LateExempt |
|---|---|---|
| SAMPLE | Sample class | N |

**Sheet: RateCodes**

| Code | Type | BillText | MultiplyByUnits | InPercentBase | Prorate | Rate |
|---|---|---|---|---|---|---|
| SAMPLE | FLAT | Sample charge | N | Y | Y | 1 |

**Sheet: SizeTable**

| Code | Effective | Size | Amount |
|---|---|---|---|
| SAMPLE | 01/01/2026 | 5/8 | 1 |

**Sheet: Blocks**

| Code | Effective | Block | UpTo | Rate |
|---|---|---|---|---|
| SAMPLE | 01/01/2026 | 1 |   | 1 |

**Sheet: Accounts**

| Account | Status | Name | ServiceAddr | MailAddr | Class | Units | Route | Seq | OpeningBalance | Memo |
|---|---|---|---|---|---|---|---|---|---|---|
| 0000-00 | A | Sample | 1 Sample St |   | SAMPLE | 1 | 1 | 10 | 0 |   |

**Sheet: Meters**

| MeterID | Account | Size | Dials | Factor | StartDate | StartRead | CombineInto |
|---|---|---|---|---|---|---|---|
| 00000000 | 0000-00 | 5/8 | 5 | 1 | 12/31/2025 | 0 |   |

**Sheet: ServiceLines**

| Account | Line | Code | MeterID | Quantity |
|---|---|---|---|---|
| 0000-00 | 1 | SAMPLE | 00000000 | 1 |

## TapLedger\_UB\_6.2\_Setup\_Guide.pdf

[Open the file](inputs/TapLedger_UB_6.2_Setup_Guide.pdf) · PDF, 23 KB

```
--- page 1 of 12 ---
TapLedger UB
Setup Guide, release 6.2
Utility billing for small water and sewer systems
District and Professional plans. Document UB62-SG rev. C, September 2025
TapLedger Software. Licensed customers may copy this guide for their own use.

--- page 2 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
2
1. Plans and limits
TapLedger UB is a hosted billing system. Your staff reach it through a web browser. Two plans are sold.
Both run the same software, and the plan sets what is switched on.
District
Professional
Active accounts
500
5,000
Active rate codes
20
400
Service lines on one account
4
12
Blocks in one rate code
4
8
Size rows in one rate code (per effective date)
12
40
Effective dates held for one rate code
10
40
Season tables
not included
included
Prorated blocks
not included
included
Test company
included
included
TapLedger Wallet (stored cards and bank drafts)
included
included
Work orders, inventory
not included
included
A rate code is active when at least one active account uses it or when its Active box is ticked. Rate codes
that are loaded count as active. A rate code with several effective dates is one rate code.
An account counts as active until its final bill is paid and it has been archived.
The load stops, with message L-40, if a limit in this table is passed. It does not load part of an account.
1.1 Words used in this guide
Word
Meaning
Billing unit
The unit usage is priced in. One for the whole company: hundred cubic feet (CCF) or
thousand gallons (KGAL).
Account
One customer at one service address. It receives one bill each cycle.
Service line
One charge on an account: a rate code, and where needed a meter and a quantity. Each
service line prints as one line on the bill.
Rate code
How a charge is worked out. See chapter 7.
Reading
The whole number shown on a register on a date.

--- page 3 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
3
2. Users and roles
Each person signs in with their own name. Shared sign-ins are not supported. Roles are Clerk, Supervisor
and Read-only. Only a Supervisor can change company settings, rate codes or the opening balance of an
account.
Action
Clerk
Supervisor
Read-only
Enter payments and adjustments
yes
yes
no
Import readings, run bills
yes
yes
no
Approve a bill run
no
yes
no
Change rate codes and company settings
no
yes
no
Reports
yes
yes
yes
An adjustment over $250.00 waits for a Supervisor who is not the person who entered it. In a one-person
office, ask Support to set up the approval by e-mail.
Every change to a rate code, setting or balance is written to the audit log with the old value, the new value,
the user and the time. The log cannot be edited.
2.1 Sign-in
A password of at least twelve characters and a code from an authenticator app are required. Sessions close
after 30 minutes without activity.

--- page 4 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
4
3. Company settings
Company settings apply to every account. They cannot be overridden by class or by account.
Setting
What it does
BILL_UNIT
CCF or KGAL. Cannot be changed after the first bill run.
CYCLE
MONTHLY, BIMONTHLY or QUARTERLY.
PRORATE
Y turns on proration of short bills. See chapter 10.
PRORATE_BELOW
A bill with fewer days than this number is a short bill.
NOMINAL_DAYS
The number of days that counts as a full period. A short bill is charged days /
NOMINAL_DAYS.
FINAL_FLAT
Y or N. Whether FLAT codes that are not prorated are charged on a final bill. See
10.3.
LATE_TYPE, LATE_AMOUNT
Late charge, as dollars or as a percent of the unpaid balance.
LATE_DAYS
Days after the bill date when the late charge is posted.
LATE_REPEAT
Y posts the late charge again each LATE_DAYS while the balance is unpaid. N
posts it once for each bill.
HIGH_PCT, LOW_PCT
Readings outside these limits are held for review. See chapter 6.
4. Classes
A class is a label for reports and for late charges. You choose the class codes, up to 8 characters. Classes
do not affect how a bill is worked out. A class marked Late Exempt never receives a late charge. There is
no late charge exemption on the account itself.
Up to 15 classes may be used on either plan.

--- page 5 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
5
5. Meters and registers
5.1 Size
Each meter has a size code of up to 8 characters. Size codes are yours to name. A size code only has
meaning when a rate code has a size table (7.2): the code on the meter is matched to the row with the
same code. If there is no matching row the bill stops with message B-12.
5.2 Dials
Dials is the number of digits at which the reading returns to zero. When a reading is lower than the one
before it, the system assumes the register has passed zero once and adds 10 to the power of Dials. If the
resulting usage is above HIGH_PCT the reading is held for review.
5.3 Factor
Factor turns one count of the register into billing units. It accepts 0.0001 to 100.0000, to four decimal
places. A register that already reads in the billing unit has a Factor of 1.0000.
Usage is the current reading less the previous reading, times Factor. Any fraction of a billing unit in the
result is dropped. Dropped fractions are not kept for the next bill.
5.4 Combined meters
Where one account is served by two or three meters and their usage should be added together before
pricing, create a combined meter. Enter a row for the combined meter with its own Meter ID and size code,
leave its Dials, Factor and reading empty, and put its Meter ID in the CombineInto column of each of the
component meters.
The component meters must all have the same Factor. Usage is worked out for each component, as in 5.3,
and then added. A rate code charged on a combined meter uses the size code of the combined meter. The
size codes of the components are for information only.
A combined meter is the meter named on the service line. Component meters may not be named on a
service line.
5.5 Meter change-outs
Enter the last reading of the old meter and the first reading of the new one on the Change Meter screen.
Usage on both is added on the next bill.
6. Importing readings
Readings are imported as a CSV file with a heading row and these columns, in this order: MeterID,
ReadDate, Reading, ReadCode. Any program can prepare the file. Column order is fixed, and the import
does no arithmetic on the readings.
Column
Rule
MeterID
As loaded. Combined meters have no reading.
ReadDate
mm/dd/yyyy
Reading
Whole number, 0 to 999999999. No commas, no decimals.
ReadCode
A actual, E estimated, O opening, C closing.

--- page 6 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
6
After the import, the Held Readings list shows readings that are missing, negative after the dial test, or
outside HIGH_PCT and LOW_PCT compared with the same cycle last year. In the first year there is no last
year to compare with unless history has been loaded, and every reading passes.
The read date on the file becomes the To date of the bill. Days on the bill are the To date less the From
date.
6.1 Sample
MeterID,ReadDate,Reading,ReadCode
58201177,06/26/2025,4418,A
58201190,06/26/2025,902,A
63117720,06/26/2025,12277,E

--- page 7 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
7
7. Rate codes
A rate code has a code of up to 8 letters and digits, a type, and text of up to 24 characters that prints on the
bill. There are three types.
Type
Charge
MTR
Needs a meter. A size table amount, or priced blocks of usage, or both.
FLAT
One rate times the Quantity on the service line. No meter needed.
PCT
A percent of other charges on the same bill.
7.1 Fields
Field
Used by
Meaning
MultiplyByUnits
MTR
Y applies the Units on the account to the rate code. See 9.2 for what
is multiplied.
InPercentBase
MTR, FLAT
Y includes this charge in the amount that PCT codes are taken on.
Prorate
MTR, FLAT
Y lets the charge be prorated on a short bill. See chapter 10.
Rate
FLAT, PCT
Dollars, or percent as a decimal (0.0750 is 7.5 percent). Four
decimal places.
7.2 Size table
A size table gives one amount for each size code. Amounts accept four decimal places. An MTR code may
have a size table and no blocks.
7.3 Blocks
Blocks are numbered from 1. UpTo is the last billing unit priced at that block's rate, counted from the start of
the bill, and the last block has UpTo empty. UpTo is a whole number. Rates accept four decimal places. An
MTR code may have blocks and no size table.
7.4 Effective dates
Size tables and blocks carry an effective date. A bill uses the set with the latest effective date that is on or
before the To date of the bill. A bill is never split between two sets. Sets may be entered ahead of time.
FLAT and PCT codes carry one rate, changed on the Rate Codes screen on the day it takes effect.
7.5 Season tables
On the Professional plan an MTR code may hold a summer and a winter set of blocks that change over on
the same dates every year.
7.6 Percent codes
A PCT code is taken on the sum of the charges on the bill whose rate codes have InPercentBase set to Y. It
is worked out last, wherever its line falls. A PCT code is not itself included in the base of another PCT code.
There is no way to apply a PCT code to part of a charge.

--- page 8 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
8
7.7 Changing a rate code
A change affects every account that uses the code from the next bill run. Print the Rate Code report before
and after a change and keep both.
8. Service lines
Service lines say what each account is charged. They are numbered from 1 and print on the bill in that
order. A line that points to an MTR code must name a meter or a combined meter belonging to the account.
Two or more lines may name the same meter.
Quantity applies to FLAT codes only. It is a whole number from 1 to 999 and does not print. For MTR and
PCT codes, enter 1.
The same FLAT or MTR code may be used on more than one line of an account. A PCT code may be used
once.
8.1 What the customer sees
Each line prints its bill text and its amount. Below an MTR line that has blocks, the bill prints the units and
rate for each block used. Previous reading, current reading and usage print once for each meter.
Sample bill, lower part
Water, 3/4 in. meter
  10 at 2.1100    4 at 3.0500
59.80
Hydrant charge
3.00
State testing fee
1.25
Total this period
64.05
Balance from last bill
0.00

--- page 9 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
9
9. How a bill is worked out
9.1 Order
1. Usage is worked out for each meter (5.3) and for each combined meter (5.4).
2. The system decides whether the bill is a short bill (chapter 10).
3. Each MTR and FLAT line is worked out and rounded to the cent, a half cent going up.
4. Each PCT line is worked out on the rounded amounts and is itself rounded.
5. The lines are added. Adjustments posted since the last bill are then added and print under the lines.
9.2 An MTR line
Units below is the Units field on the account, or 1 when MultiplyByUnits is N.
Step
Rule
a
Size amount = amount for the meter size, times Units. Prorated if the bill is short and Prorate is Y.
b
Block limits = each UpTo, times Units.
c
Block amount = usage in each block times the rate of the block, added up.
d
Line = a + c, rounded once.
9.3 A FLAT line
Line = Rate times Quantity, prorated if the bill is short and Prorate is Y, then rounded. Units on the account
are not used.
10. Opening, final and short bills
10.1 What is prorated
When PRORATE is Y, a bill with fewer days than PRORATE_BELOW is a short bill. Its size amounts and
FLAT charges are multiplied by days / NOMINAL_DAYS, for rate codes with Prorate set to Y. The test is on
days alone. It is applied to every bill, not only opening and final bills.
10.2 Blocks
On the Professional plan, block limits on a short bill are also multiplied by days / NOMINAL_DAYS, and
rounded up to a whole unit. On the District plan block limits are used in full on every bill.
10.3 Final bills
A bill with read code C is a final bill. When FINAL_FLAT is N, FLAT codes with Prorate set to N are left off
final bills. When it is Y they are charged in full. Codes with Prorate set to Y are prorated on a final bill like
any other, if it is short.
10.4 New customer at the same address
Close the old account with a closing reading and open the new account, with the next suffix, on the same
reading and date. The meter moves to the new account.

--- page 10 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
10
11. Adjustments and late charges
An adjustment is a one-time amount, up or down, posted to an account with a reason code and a note. It
prints on the next bill under the service lines. It is not a service line and does not count toward the limit in
chapter 1. Adjustments may be imported from a CSV file with the columns Account, Date, Amount,
ReasonCode, Note. On a final bill the adjustment must be posted before the bill is approved.
Late charges follow the company settings and the class of the account. They are posted by the overnight
run.
Shutoff notices are printed from the Past Due report. The system does not decide who is shut off.
12. Payments and TapLedger Wallet
Payments may be keyed at the counter, imported from a lockbox file, or made by customers on the web
page. Customers who want automatic payment enrol their card or bank account in TapLedger Wallet from
the web page or from a link sent by e-mail. The card number is held by the payment processor, and
TapLedger keeps only a token and the last four digits.
The automatic payment date is the twentieth of the month in which the bill falls due, or a date the customer
picks.
13. Office equipment
TapLedger UB runs in the current release of Chrome, Edge or Firefox. Bills and receipts print through a
small program, Print Bridge, on one office computer.
Print Bridge needs
Operating system
Windows release that is receiving security updates from Microsoft without a paid
extension
Memory
8 GB
Printer
Any laser printer with a PCL 6 driver. 8.5 x 11 perforated stock TL-110 or plain paper
Connection
10 Mbps down, 3 Mbps up
Support will not install Print Bridge on an operating system outside this rule.

--- page 11 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
11
14. The load workbook
We send a load workbook with each order. Fill in one row for each item. The load runs in the test company
first.
Sheet
Rules
Company
One value for each setting. No blanks except HIGH_PCT and LOW_PCT.
Classes
Each class used on the Accounts sheet.
RateCodes
One row for each code. MultiplyByUnits is N for FLAT and PCT. Rate is empty for MTR.
SizeTable
One row for each code, effective date and size.
Blocks
One row for each code, effective date and block.
Accounts
All active accounts, with Status A. Also any closed account with a balance, with Status F (final
billed). Units is 1 or more on every account. OpeningBalance is the balance on the load date, a
credit as a minus. Memo is seen by all users and prints on the route sheet.
Meters
Every meter in service, and each combined meter. StartDate and StartRead are the date and
reading of the last bill sent from your old system. StartRead must be in the same terms as the
readings you will import.
ServiceLines
One row for each line on each active account. Status F accounts have none.
Before the load is accepted, compare the count of accounts and the total of OpeningBalance with your old
system.
15. Test company and going live
Your test company has the same plan limits as your live company and can be emptied and reloaded as
often as you like. Old readings may be imported and billed in it, using the dates of the old readings,
provided that the rate codes have sets effective on those dates. Bills run in the test company are never sent
and cannot be paid.
Going live copies the settings, codes, accounts, meters and lines from the test company. Balances and start
readings are loaded again on the day.
A live bill run may be reversed until the next reading import. After that, use adjustments.

--- page 12 of 12 ---
TapLedger UB Setup Guide 6.2   UB62-SG rev. C
12
Appendix A. Messages
Message
Meaning
L-12
A heading or sheet name has been changed
L-21
Account has no service line
L-22
Meter on a service line does not belong to the account
L-23
A component meter is named on a service line
L-31
Factor has more than four decimal places or is zero
L-32
Component meters have different Factors
L-40
A plan limit has been passed. The message names the limit and the account or code
L-44
Quantity is not a whole number
B-12
No row in the size table for this size
B-15
No set of rates effective on the To date
B-19
Reading missing
B-27
Bill has no lines after final bill rules
R-03
Reading is not a whole number
Changes in 6.2
•
Block limits on short bills may be prorated (Professional plan).
•
Size codes may now be up to 8 characters.
•
Print Bridge no longer runs on Windows releases that are out of support.
•
Adjustment import accepts a note of 120 characters.
```

## TapLedger\_order\_TL-25-1187.pdf

[Open the file](inputs/TapLedger_order_TL-25-1187.pdf) · PDF, 3 KB

```
TapLedger Software
Order form TL-25-1187
Customer
Germantown Ridge Water District, Portland, Oregon
Order Date
December 1, 2025
Signed for Customer
Karen Gray, General Manager
Account manager
Piotr Gonzales
Subscription term
36 months, February 1, 2026 to January 31, 2029
Billing
Annually in advance. Net 30.
Schedule A. What is ordered
Item
One-time
Per year
TapLedger UB, District plan
$4,380.00
Data load and one test company (load workbook filled in by Customer)
$1,450.00
Two remote training sessions
included
Schedule B. Optional, prices held for the subscription term
Item
One-time
Per year
TapLedger UB, Professional plan, in place of District plan
$3,250.00 migration
$9,840.00
Custom report
$600.00 each
Extra training session
$275.00 each
History load, readings and bills, per year of history
$480.00
Terms
1. Fees in Schedule A do not rise during the subscription term.
2. Customer may cancel this order for any reason by written notice received by TapLedger Software no
later than 5:00 p.m. Pacific time on the sixtieth calendar day after the Order Date. All amounts paid are
refunded. After that day the order runs for the full subscription term and fees for the remaining term are
due.
3. Customer may move from the District plan to the Professional plan on the first day of any month. The
yearly fee is charged for the part of the year left. A move from the Professional plan to the District plan is
not available during the subscription term.
4. Customer is responsible for the rates, settings and data in the load workbook, and for checking bills
before they are sent.
5. TapLedger Software keeps Customer data for 90 days after the end of the subscription and will supply
it in CSV form on request.
Accepted: K. Gray (signed) 12/1/2025      P. Gonzales (signed) 12/1/2025
```
