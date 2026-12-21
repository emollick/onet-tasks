# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ADDR\_CHG\_2026-12-14.xlsx

[Open the file](output/ADDR_CHG_2026-12-14.xlsx) · Excel workbook, 12 KB

**Sheet: Import**

| ACCT\_NO | CHG\_TYPE | EFF\_DATE | END\_DATE | NAME\_LINE | ATTN\_LINE | MAIL\_ADDR | MAIL\_CITY | MAIL\_ST | MAIL\_ZIP | SVC\_ADDR | SVC\_CITY | SVC\_ZIP | SVC\_ROUTE | OLD\_MAIL | OLD\_SVC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20418 | M | 2026-12-29 |   |   |   | 418 JUNIPER RIDGE DR | PRESCOTT | AZ | 86305 |   |   |   |   | 1127 RAYMOND AVE GLENDALE CA 91201 |   |
| 20377 | M | 2027-01-01 |   |   | C/O HOLLIS AND CRANE BOOKKEEPING | 225 S LAKE AVE STE 300 | PASADENA | CA | 91101 |   |   |   |   | 2215 LAS COLINAS AVE LOS ANGELES CA 90041 |   |
| 30112 | M | 2027-01-04 |   |   | C/O BRANDVOLD PROPERTY MGMT | 2600 W OLIVE AVE STE 540 | BURBANK | CA | 91505 |   |   |   |   | 3550 WILSHIRE BLVD STE 1210 LOS ANGELES CA 90010 |   |
| 30113 | M | 2027-01-04 |   |   | C/O BRANDVOLD PROPERTY MGMT | 2600 W OLIVE AVE STE 540 | BURBANK | CA | 91505 |   |   |   |   | 3550 WILSHIRE BLVD STE 1210 LOS ANGELES CA 90010 |   |
| 30145 | M | 2027-01-04 |   |   | C/O BRANDVOLD PROPERTY MGMT | 2600 W OLIVE AVE STE 540 | BURBANK | CA | 91505 |   |   |   |   | 3550 WILSHIRE BLVD STE 1210 LOS ANGELES CA 90010 |   |
| 30188 | M | 2027-01-04 |   |   | C/O BRANDVOLD PROPERTY MGMT | 2600 W OLIVE AVE STE 540 | BURBANK | CA | 91505 |   |   |   |   | 3550 WILSHIRE BLVD STE 1210 LOS ANGELES CA 90010 |   |
| 30076 | M | 2027-01-02 |   |   | ATTN RUBEN AVAKIAN | PO BOX 90417 | PASADENA | CA | 91109 |   |   |   |   | 1190 N FAIR OAKS AVE PASADENA CA 91103 |   |
| 20859 | M | 2026-12-14 |   |   |   | 1355 N LAUREL AVE APT 9 | WEST HOLLYWOOD | CA | 90046 |   |   |   |   | 1355 N LAUREL AVE WEST HOLLYWOOD CA 90046 |   |
| 20094 | M | 2026-12-14 |   | ESTATE OF HAROLD WHITCOMB | C/O MARIAN WHITCOMB EXECUTOR | 2914 CASTRO WAY | SACRAMENTO | CA | 95818 |   |   |   |   | 2035 SHERWOOD RD SAN MARINO CA 91108 |   |
| 20702 | M | 2027-01-05 | 2027-04-15 |   |   | 73450 COUNTRY CLUB DR SPC 118 | PALM DESERT | CA | 92260 |   |   |   |   | 3847 LAUREL CANYON BLVD STUDIO CITY CA 91604 |   |
| 20911 | M | 2027-01-04 |   |   |   | 325 W 3RD ST APT 612 | LONG BEACH | CA | 90802 |   |   |   |   | 5041 KLUMP AVE UNIT 4 NORTH HOLLYWOOD CA 91601 |   |
| 30231 | B | 2026-12-15 |   |   | ATTN MANAGER | 4956 EAGLE ROCK BLVD | LOS ANGELES | CA | 90041 | 4956 EAGLE ROCK BLVD | LOS ANGELES | 90041 | 1 | 1716 W SUNSET BLVD LOS ANGELES CA 90026 | 1716 W SUNSET BLVD LOS ANGELES CA 90026 |
| 20926 | S | 2026-12-30 |   |   |   |   |   |   |   | 1015 S ARROYO BLVD | PASADENA | 91105 | 3 |   | 538 N AVENUE 54 LOS ANGELES CA 90042 |
| 20788 | B | 2026-12-28 |   |   |   | 1019 N SCREENLAND DR | BURBANK | CA | 91505 | 1019 N SCREENLAND DR | BURBANK | 91505 | 2 | 4211 BELLINGHAM AVE STUDIO CITY CA 91604 | 4211 BELLINGHAM AVE STUDIO CITY CA 91604 |

… (more columns in the original file)

**Sheet: Field guide**

| Field | What goes in |
|---|---|
| ACCT\_NO | Account number. One record per account. |
| CHG\_TYPE | M = mailing address only.  S = service address only.  B = both. |
| EFF\_DATE | Date the customer asks for. For S and B, the date they take over the new premises. If they give no date, the date of entry. |
| END\_DATE | Temporary changes only: last day at the temporary address. The old address comes back by itself the next day. |
| NAME\_LINE | Only if the name on the bill changes. Otherwise blank. |
| ATTN\_LINE | M and B records: the attention or C/O line that should print from now on, even if it is the same as before. Blank prints nothing. |
| MAIL\_ADDR, MAIL\_CITY, MAIL\_ST, MAIL\_ZIP | M and B records: the new mailing address, complete. Blank on S records. |
| SVC\_ADDR, SVC\_CITY, SVC\_ZIP | S and B records: the new service address, complete. Blank on M records. |
| SVC\_ROUTE | S and B records: route number for the new ZIP, from the route table. |
| OLD\_MAIL / OLD\_SVC | The address being replaced, on one line, as it stands in the customer file. Fill the one(s) that change. |
| NEW\_PHONE | Only if the customer gives a different number. |
| REQ\_NO / DO\_NO | Request number. Order number too if a discontinuance order goes with it. |
| ENTERED\_BY / ENTERED\_DATE | Your initials and the date of entry. |
| Style | Postal style, capitals, no punctuation: standard abbreviations for street type, direction and unit (ST, AVE, BLVD, N, SW, APT, STE, UNIT). Unit goes on the street line. 5-digit ZIP. Dates MM/DD/YYYY. The import rejects merged cells, extra columns and blank rows between records. |

**Sheet: Last batch 12-04**

| ACCT\_NO | CHG\_TYPE | EFF\_DATE | END\_DATE | NAME\_LINE | ATTN\_LINE | MAIL\_ADDR | MAIL\_CITY | MAIL\_ST | MAIL\_ZIP | SVC\_ADDR | SVC\_CITY | SVC\_ZIP | SVC\_ROUTE | OLD\_MAIL | OLD\_SVC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20126 | M | 2026-12-04 |   |   |   | 1840 OCEAN PARK BLVD APT 206 | SANTA MONICA | CA | 90405 |   |   |   |   | 2960 COLFAX AVE VALLEY VILLAGE CA 91607 |   |
| 20069 | B | 2026-12-05 |   |   |   | 715 S EUCLID AVE | PASADENA | CA | 91106 | 715 S EUCLID AVE | PASADENA | 91106 | 3 | 1288 N OXFORD AVE PASADENA CA 91104 | 1288 N OXFORD AVE PASADENA CA 91104 |
| 20152 | S | 2026-12-05 |   |   |   |   |   |   |   | 1406 N LIMA ST | BURBANK | 91505 | 2 |   | 320 W CEDAR AVE APT C BURBANK CA 91506 |

… (more columns in the original file)

## DO\_batch\_2026-12-14.pdf

[Open the file](output/DO_batch_2026-12-14.pdf) · PDF, 280 KB

```
--- page 1 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0431
Order date
12/14/2026
Type
Full stop
Prepared by
N. Mendez
Request no.
R-01 (week of 12/07)
Request received
12/07/2026, email
1. ACCOUNT
Account no.
20418
Account name
LAWRENCE JEAN
Service address
1127 RAYMOND AVE, GLENDALE CA 91201
Phone
818-555-0113
Route / day
Route 2 / Tuesday
Requested by
Jean Lawrence, account holder
Reason code
MV  moved out of area
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
Garage, left side
Pull
38.50
1
RO4
RO drinking water unit, 4-stage / RO-21-0388
Under kitchen sink
Pull
26.95
3. DATES
Last day at address, 
or stop date asked
Moving out; last day Mon 12/28/2026
Pull date
Tue 12/22/2026
Notice runs to
Mon 12/21/2026
Rent stops
Tue 12/22/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
65.45
Rent adjustment
65.45 x 9 unused days / 31 (Dec 23-31)
(19.00)
Annual prepay refund
Not an annual account
0.00
Early removal charge
Installed 05/14/2019 and 08/03/2021, over 12 months
0.00
Deposit returned
None held
0.00
NET: due / (refund)
65.45 - 19.00; due on final statement
46.45
Final statement to
JEAN LAWRENCE, 418 JUNIPER RIDGE DR, PRESCOTT AZ 86305 (from 12/29/2026)
5. DRIVER INSTRUCTIONS
Pull 1 soft tank, set loop to bypass, run cold tap until clear, check for leaks.
Pull RO unit RO-21-0388, storage tank and faucet. Cap feed at angle stop, close drain saddle, plug faucet hole.
Soft tank is in the garage, left side. The garage side door will be unlocked.
RO unit is under the kitchen sink. Customer will be home packing; knock to be let in to the kitchen.
The house is sold and the buyers do not want either item. Take both.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 2 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0432
Order date
12/14/2026
Type
Full stop
Prepared by
N. Mendez
Request no.
R-04 (week of 12/07)
Request received
12/08/2026, web form
1. ACCOUNT
Account no.
30076
Account name
FAIR OAKS HAND LAUNDRY
Service address
1190 N FAIR OAKS AVE, PASADENA CA 91103
Phone
626-555-0146
Route / day
Route 3 / Wednesday
Requested by
Ruben Avakian, owner
Reason code
CL  business closed
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
3
SW12
Soft water exchange tank, 12 x 52
Behind boiler
Pull
186.00
3. DATES
Last day at address, 
or stop date asked
Closing; last day Thu 12/31/2026
Pull date
Wed 12/30/2026
Notice runs to
Tue 12/22/2026
Rent stops
Wed 12/30/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
372.00
Rent adjustment
186.00 x 1 unused day / 31 (Dec 31)
(6.00)
Annual prepay refund
Not an annual account
0.00
Early removal charge
Tanks installed 02/11/2015, over 12 months
0.00
Deposit returned
Whole deposit held
(150.00)
NET: due / (refund)
372.00 - 6.00 - 150.00; due on final statement
216.00
Final statement to
FAIR OAKS HAND LAUNDRY, ATTN RUBEN AVAKIAN
PO BOX 90417, PASADENA CA 91109 (from 01/02/2027)
5. DRIVER INSTRUCTIONS
Pull 3 soft tanks, set loop to bypass, run cold tap until clear, check for leaks.
Arrive between 8 AM and noon. Mr. Avakian will be there clearing out. Come to the rear alley door and ring.
All three tanks are in the back room, behind the boiler.
The shop is closed to customers. The old "no stops 11-2" limit no longer applies.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 3 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0433
Order date
12/14/2026
Type
Full stop
Prepared by
N. Mendez
Request no.
R-05 (week of 12/07)
Request received
12/08/2026, phone
1. ACCOUNT
Account no.
20633
Account name
QUIROZ TEODORO & ANA
Service address
921 N LAMER ST, BURBANK CA 91506
Phone
818-555-0187
Route / day
Route 2 / Tuesday
Requested by
Teodoro Quiroz, account holder
Reason code
EQ  own equipment
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
2
SW9
Soft water exchange tank, 9 x 40
Laundry porch, rear
Pull
72.00
3. DATES
Last day at address, 
or stop date asked
Fri 01/15/2027; staying
Pull date
Tue 01/19/2027
Notice runs to
Tue 12/22/2026
Rent stops
Tue 01/19/2027
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
72.00 x 19 days used / 31 (Jan 1-19)
44.13
Annual prepay refund
Not an annual account
0.00
Early removal charge
Tanks installed 07/12/2022, over 12 months
0.00
Deposit returned
None held
0.00
NET: due / (refund)
Due on final statement
44.13
Final statement to
TEODORO & ANA QUIROZ, 921 N LAMER ST, BURBANK CA 91506
5. DRIVER INSTRUCTIONS
Pull 2 soft tanks, set loop to bypass, run cold tap until clear, check for leaks.
Tanks are on the laundry porch at the rear of the house. Ours are the two on the left.
The new unit next to them is the customer's own conditioner. Do not take it or disconnect it.
Customer's plumber (due Thu 1/14) will have our tanks off the loop already, so you only need to check the bypass. If they are 
still connected, do the first line in full.
No gate code or lock is noted for this address.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 4 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0434
Order date
12/14/2026
Type
Full stop
Prepared by
N. Mendez
Request no.
R-07 (week of 12/07)
Request received
12/09/2026, letter
1. ACCOUNT
Account no.
20094
Account name
WHITCOMB HAROLD
Service address
2035 SHERWOOD RD, SAN MARINO CA 91108
Phone
916-555-0148 (executor)
Route / day
Route 3 / Wednesday
Requested by
Marian Whitcomb, executor
Reason code
DC  account holder deceased
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
South side yard
Pull
36.00
1
RO4
RO drinking water unit, 4-stage / RO-18-0092
Under kitchen sink
Pull
25.95
3. DATES
Last day at address, 
or stop date asked
ASAP; estate is keeping the house
Pull date
Wed 12/16/2026
Notice runs to
No notice: account holder died
Rent stops
Wed 12/16/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
Annual account, see next line
0.00
Annual prepay refund
681.45 x 166 unused days / 365 (12/17/26 to 05/31/27)
(309.92)
Early removal charge
Not charged, account holder deceased
0.00
Deposit returned
None held
0.00
NET: due / (refund)
Refund check, payable to Estate of Harold Whitcomb
(309.92)
Final statement to
ESTATE OF HAROLD WHITCOMB, C/O MARIAN WHITCOMB EXECUTOR
2914 CASTRO WAY, SACRAMENTO CA 95818
5. DRIVER INSTRUCTIONS
Pull 1 soft tank, set loop to bypass, run cold tap until clear, check for leaks.
Pull RO unit RO-18-0092, storage tank and faucet. Cap feed at angle stop, close drain saddle, plug faucet hole.
House is empty; nobody will be there. Gate code 4471. There is no dog any more.
Soft tank is in the south side yard.
RO unit is under the kitchen sink. The kitchen key is in the lockbox on the front door, code 1931. Lock up and put the key 
back in the lockbox when done.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 5 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0435
Order date
12/14/2026
Type
Partial stop
Prepared by
N. Mendez
Request no.
R-08 (week of 12/07)
Request received
12/09/2026, email
1. ACCOUNT
Account no.
20571
Account name
PADILLA FOLAKE
Service address
3318 GRIFFITH PARK BLVD, LOS ANGELES CA 90027
Phone
323-555-0164
Route / day
Route 4 / Thursday
Requested by
Folake Padilla, account holder
Reason code
NU  no longer used
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
Water heater closet
Leave
38.50
1
RO4
RO drinking water unit, 4-stage / RO-26-0127
Under kitchen sink
Pull
27.95
3. DATES
Last day at address, 
or stop date asked
As soon as possible; staying
Pull date
Thu 12/17/2026
Notice runs to
Wed 12/23/2026
Rent stops
Wed 12/23/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
27.95 x 8 unused days / 31 (Dec 24-31)
(7.21)
Annual prepay refund
Not an annual account
0.00
Early removal charge
RO unit installed 03/12/2026, under 12 months
95.00
Deposit returned
None held
0.00
NET: due / (refund)
95.00 - 7.21; carried to next invoice
87.79
Final statement to
None sent. Net is carried on the account to the next invoice.
5. DRIVER INSTRUCTIONS
Pull RO unit RO-26-0127, storage tank and faucet. Cap feed at angle stop, close drain saddle, plug faucet hole.
PARTIAL STOP: the soft water tank in the water heater closet STAYS IN SERVICE. Do not pull it and do not set the loop to 
bypass.
RO unit is under the kitchen sink. The customer will have cleared out the cabinet.
Someone will be home (customer works from home Thursdays). The side gate is open on Thursdays.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 6 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0436
Order date
12/14/2026
Type
Full stop
Prepared by
N. Mendez
Request no.
R-10 (week of 12/07)
Request received
12/10/2026, email
1. ACCOUNT
Account no.
20911
Account name
RAMASWAMY DEV
Service address
5041 KLUMP AVE UNIT 4, NORTH HOLLYWOOD CA 91601
Phone
818-555-0176
Route / day
Route 5 / Friday
Requested by
Dev Ramaswamy, account holder
Reason code
MV  moved out of area
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
Garage 4
Pull
39.50
3. DATES
Last day at address, 
or stop date asked
Moving out; last day Sun 01/03/2027
Pull date
Sat 01/02/2027
Notice runs to
Thu 12/24/2026
Rent stops
Sat 01/02/2027
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
39.50 x 2 days used / 31 (Jan 1-2)
2.55
Annual prepay refund
Not an annual account
0.00
Early removal charge
Tank installed 02/13/2026, under 12 months
95.00
Deposit returned
None held
0.00
NET: due / (refund)
95.00 + 2.55; due on final statement
97.55
Final statement to
DEV RAMASWAMY, 325 W 3RD ST APT 612, LONG BEACH CA 90802 (from 01/04/2027)
5. DRIVER INSTRUCTIONS
Pull 1 soft tank, set loop to bypass, run cold tap until clear, check for leaks.
This is the Saturday run for the holiday week.
Tank is in garage 4. Get the garage remote from the manager in Unit 1, who is there every day, including this weekend.
Close garage 4 and give the remote back to the manager when done.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 7 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0437
Order date
12/14/2026
Type
Transfer
Prepared by
N. Mendez
Request no.
R-11 (week of 12/07)
Request received
12/10/2026, web form
1. ACCOUNT
Account no.
30231
Account name
HALFDAY COFFEE
Service address
1716 W SUNSET BLVD, LOS ANGELES CA 90026
Phone
213-555-0122
Route / day
Route 4 / Thursday
Requested by
Manager on duty
Reason code
TR  transfer
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
2
SW10
Soft water exchange tank, 10 x 44
Under back counter
Pull
98.00
3. DATES
Last day at address, 
or stop date asked
Moving; last day Sun 12/20/2026
Pull date
Thu 12/17/2026
Notice runs to
No notice on a transfer
Rent stops
Thu 12/17/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
98.00
Rent adjustment
98.00 x 14 unused days / 31 (Dec 18-31)
(44.26)
Annual prepay refund
Not an annual account
0.00
Early removal charge
Not charged on a transfer
0.00
Deposit returned
100.00 held, stays on the account
0.00
NET: due / (refund)
98.00 - 44.26; carried to next invoice
53.74
Final statement to
None sent. Net is carried on the account to the next invoice.
5. DRIVER INSTRUCTIONS
Pull 2 soft tanks, set loop to bypass, run cold tap until clear, check for leaks.
Go to the OLD shop, 1716 W Sunset Blvd, not the new address in Eagle Rock.
Arrive before 7 AM or after 2 PM only. Use the rear door.
Both tanks are under the back counter. The shop knows it will be without soft water for its last weekend there.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 8 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0438
Order date
12/14/2026
Type
Transfer
Prepared by
N. Mendez
Request no.
R-12 (week of 12/07)
Request received
12/11/2026, email
1. ACCOUNT
Account no.
20926
Account name
FRIEDMAN JOSIAH
Service address
538 N AVENUE 54, LOS ANGELES CA 90042
Phone
323-555-0198
Route / day
Route 1 / Monday
Requested by
Josiah Friedman, account holder
Reason code
TR  transfer
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
Under rear stairs
Pull
41.00
3. DATES
Last day at address, 
or stop date asked
Moving; last day Thu 12/31/2026
Pull date
Mon 12/28/2026
Notice runs to
No notice on a transfer
Rent stops
Mon 12/28/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
41.00 x 3 unused days / 31 (Dec 29-31)
(3.97)
Annual prepay refund
Not an annual account
0.00
Early removal charge
Not charged on a transfer
0.00
Deposit returned
None held
0.00
NET: due / (refund)
Credit carried to next invoice
(3.97)
Final statement to
None sent. Net is carried on the account to the next invoice.
5. DRIVER INSTRUCTIONS
Pull 1 soft tank, set loop to bypass, run cold tap until clear, check for leaks.
Walkway gate now has a padlock, combination 5-1-9. Lock it again when you leave.
Tank is under the rear stairs.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file

--- page 9 of 9 ---
Arroyo Seco Soft Water Service, Inc.
2940 N San Fernando Rd, Los Angeles, CA 90065    323-555-0100    service@arroyosecosoft.com
SERVICE DISCONTINUANCE ORDER
Order no.
DO-26-0439
Order date
12/14/2026
Type
Transfer
Prepared by
N. Mendez
Request no.
R-13 (week of 12/07)
Request received
12/11/2026, web form
1. ACCOUNT
Account no.
20788
Account name
HAVERFORD PRIYA & COLIN
Service address
4211 BELLINGHAM AVE, STUDIO CITY CA 91604
Phone
818-555-0140
Route / day
Route 5 / Friday
Requested by
Colin Haverford, account holder
Reason code
TR  transfer
2. EQUIPMENT
Qty
Item
Description / serial no.
Location
Pull or leave
Mo. rate
1
SW9
Soft water exchange tank, 9 x 40
Garage
Pull
39.50
1
RO4
RO drinking water unit, 4-stage / RO-24-0540
Under kitchen sink
Pull
27.95
3. DATES
Last day at address, 
or stop date asked
Moving; last day Wed 12/30/2026
Pull date
Sat 12/26/2026
Notice runs to
No notice on a transfer
Rent stops
Sat 12/26/2026
4. FINAL ACCOUNT  (credits in brackets)
Line
Working
Amount
Open balance
Per customer file
0.00
Rent adjustment
67.45 x 5 unused days / 31 (Dec 27-31)
(10.88)
Annual prepay refund
Not an annual account
0.00
Early removal charge
Not charged on a transfer
0.00
Deposit returned
None held
0.00
NET: due / (refund)
Credit carried to next invoice
(10.88)
Final statement to
None sent. Net is carried on the account to the next invoice.
5. DRIVER INSTRUCTIONS
Pull 1 soft tank, set loop to bypass, run cold tap until clear, check for leaks.
Pull RO unit RO-24-0540, storage tank and faucet. Cap feed at angle stop, close drain saddle, plug faucet hole.
This is the Saturday run for Christmas week. Someone will be home all weekend.
Gate code 0816. Soft tank is in the garage. RO unit is under the kitchen sink.
Take both items. The customer wants both at the new house; that install is on a separate order.
6. FIELD COMPLETION  (driver fills in)
Date pulled
Tanks / RO units out
Loop tested, no leaks
Driver
Form CS-12, rev. 03/26.  Copies: route desk, billing, account file
```
