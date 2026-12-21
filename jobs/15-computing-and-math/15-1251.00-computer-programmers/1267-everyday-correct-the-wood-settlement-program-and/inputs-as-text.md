# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## advances.csv

[Open the file](inputs/advances.csv) · CSV table, 2 KB

| payee\_id | entry\_date | type | amount | recover\_pct | week\_ending | memo |
|---|---|---|---|---|---|---|
| O22 | 8/21/2026 | ADV | 10000.00 | 50 |   | Paid at contract signing, 26-109 |
| L01 | 9/4/2026 | ADV | 15000.00 | 15 |   | Skidder repair, per C. Kowalski |
| O22 | 9/11/2026 | REC | 2318.64 |   | 9/5/2026 | Weekly recovery |
| L01 | 9/18/2026 | REC | 1874.36 |   | 9/12/2026 | Weekly recovery |
| O22 | 9/18/2026 | REC | 2560.37 |   | 9/12/2026 | Weekly recovery |
| L01 | 9/25/2026 | REC | 1921.08 |   | 9/19/2026 | Weekly recovery |
| O22 | 9/25/2026 | REC | 1984.15 |   | 9/19/2026 | Weekly recovery |
| L01 | 10/2/2026 | REC | 1703.55 |   | 9/26/2026 | Weekly recovery |
| O21 | 10/2/2026 | ADV | 25000.00 | 50 |   | Paid at contract signing, 26-104 |
| O22 | 10/2/2026 | REC | 2247.92 |   | 9/26/2026 | Weekly recovery |
| L01 | 10/9/2026 | REC | 1966.12 |   | 10/3/2026 | Weekly recovery |
| L04 | 10/9/2026 | ADV | 6000.00 | 15 |   | Tires and fuel, FR7 |
| O22 | 10/9/2026 | REC | 888.92 |   | 10/3/2026 | Weekly recovery |
| L01 | 10/16/2026 | REC | 1812.47 |   | 10/10/2026 | Weekly recovery |
| O21 | 10/16/2026 | REC | 2105.83 |   | 10/10/2026 | Weekly recovery |
| L01 | 10/23/2026 | REC | 1239.90 |   | 10/17/2026 | Weekly recovery |
| L04 | 10/23/2026 | REC | 1218.05 |   | 10/17/2026 | Weekly recovery |
| O21 | 10/23/2026 | REC | 1876.20 |   | 10/17/2026 | Weekly recovery |
| L01 | 10/30/2026 | REC | 1948.71 |   | 10/24/2026 | Weekly recovery |
| L04 | 10/30/2026 | REC | 1096.71 |   | 10/24/2026 | Weekly recovery |
| O21 | 10/30/2026 | REC | 2342.77 |   | 10/24/2026 | Weekly recovery |
| L01 | 11/6/2026 | REC | 1921.36 |   | 10/31/2026 | Weekly recovery |
| L04 | 11/6/2026 | REC | 1164.38 |   | 10/31/2026 | Weekly recovery |
| O21 | 11/6/2026 | REC | 2011.49 |   | 10/31/2026 | Weekly recovery |
| L01 | 11/13/2026 | REC | 2077.38 |   | 11/7/2026 | Weekly recovery |
| L04 | 11/13/2026 | REC | 1486.37 |   | 11/7/2026 | Weekly recovery |
| O21 | 11/13/2026 | REC | 4829.00 |   | 11/7/2026 | Weekly recovery |
| O22 | 11/13/2026 | REC | 5359.60 |   | 11/7/2026 | Weekly recovery |

## items\_to\_correct.xlsx

[Open the file](inputs/items_to_correct.xlsx) · Excel workbook, 12 KB

**Sheet: Items**

| WOODPAY 3.0 - items to correct |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Pine Tree Hill Wood Company     D. Abernathy     11/17/2026 |   |   |   |   |   |   |   |   |   |
| Rule numbers are the sections of our Settlement Rules. Amounts are in dollars. |   |   |   |   |   |   |   |   |   |
| Item | Week ending | Payee | Contract | Mill and ticket | What is wrong | Program | Correct | How I figured it | Rule |
| 1 | 2026-11-07 | Luna Timber Harvesting, Inc. | 26-118 | KCM 40473 | Load scaled 11/3 was paid at the rates that did not start until 11/5. Cut and haul: | 544.39 | 527.86 | 27.55 tons x 19.16 (18.95 base + 0.21 fuel) | 4, 5 |
| 1 | 2026-11-07 | Rimini Road Hunt Club, Inc. | 26-118 | KCM 40473 | Same load, stumpage: | 205.25 | 185.96 | 27.55 tons x 6.75 | 4, 7 |
| 2 | 2026-11-07 | Wilson &amp; Sons Logging | 26-109 |   | The 25 load amounts printed on the statement do not add to the gross printed under them. | 11785.9 | 11785.9 | Added the column | 9 |
| 2 | 2026-11-07 | Kowalski Logging LLC | 26-104 | TPP 118439 | Load amount printed a cent low. | 501.29 | 501.3 | 26.75 tons x 18.74 = 501.295 | 9 |
| 2 | 2026-11-07 | Register, gross column |   |   | The column of payee figures does not add to the TOTAL line. This stopped our import. | 108736 | 108736 | Added the column as issued. The correct week will of course be a different total. | 9, 10 |
| 3 | 2026-11-07 | Luna Timber Harvesting, Inc. | 26-118 | LFL 40896 | Scaled Saturday 11/7 at 11:29. Not on the statement, and not on the list of tickets not paid. Cut and haul: | 0 | 556.3 | 27.35 tons x 20.34 (18.70 base + 1.43 extra haul + 0.21 fuel) | 1 |
| 3 | 2026-11-07 | Kowalski Logging LLC | 26-104 | KCM 40726 | Scaled Saturday 11/7 at 10:40. Same thing. Cut and haul: | 0 | 536.76 | 28.46 tons x 18.86 (18.65 base + 0.21 fuel) | 1 |
| 4 | 2026-11-07 | Luna Timber Harvesting, Inc. | 26-118 | KCM 40687 | Listed as a duplicate and not paid. It is not a duplicate. LFL 40687 on 11/2 is a different load at a different mill. Cut and haul: | 0 | 531.65 | 27.32 tons x 19.46 (19.25 base + 0.21 fuel) | 2 |
| 5 | 2026-11-14 | Flat Rock Harvesting LLC | 26-112 | LFL 40943 | Trial run. Fuel adjustment came out at 0.21 a ton. We posted diesel at 3.90, which is four full steps, 0.28 a ton. Cut and haul: | 459.87 | 461.62 | 25.02 tons x 18.45 (17.95 base + 0.22 extra haul + 0.28 fuel) | 6 |
| 6 | 2026-11-07 | Kowalski Logging LLC |   |   | Took back more advance than he owed. 15,000.00 advanced 9/4, and 14,387.55 recovered through the week ending 10/31. | 2077.38 | 612.45 | 15,000.00 - 14,387.55 | 8 |

**Sheet: Luna by hand**

| Luna Timber Harvesting, Inc. (L02)     Contract 26-118     Week ending 11/7/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Figured by hand from the mill tickets. Cut and haul only. Extra haul to Lynches Fork is 13 miles x 0.11. Fuel is three steps. |   |   |   |   |   |   |   |   |   |   |   |
| Scaled | Mill | Ticket | Product | Gross lb | Tare lb | Tons | Base rate | Extra haul | Fuel | Rate | Amount |
| 2026-11-02 | KCM | 40407 | HPW | 82320 | 27380 | 27.47 | 18.95 | 0 | 0.21 | 19.16 | 526.33 |
| 2026-11-02 | KCM | 40413 | HPW | 79080 | 27460 | 25.81 | 18.95 | 0 | 0.21 | 19.16 | 494.52 |
| 2026-11-02 | KCM | 40419 | HPW | 82220 | 28260 | 26.98 | 18.95 | 0 | 0.21 | 19.16 | 516.94 |
| 2026-11-02 | KCM | 40432 | PPW | 83000 | 29160 | 26.92 | 18.65 | 0 | 0.21 | 18.86 | 507.71 |
| 2026-11-02 | LFL | 40687 | PST | 79940 | 29400 | 25.27 | 18.15 | 1.43 | 0.21 | 19.79 | 500.09 |
| 2026-11-02 | MCB | 772521 | PPW | 83720 | 28060 | 27.83 | 18.65 | 0 | 0.21 | 18.86 | 524.87 |
| 2026-11-03 | KCM | 40473 | HPW | 82360 | 27260 | 27.55 | 18.95 | 0 | 0.21 | 19.16 | 527.86 |
| 2026-11-03 | LFL | 40714 | PST | 81680 | 28020 | 26.83 | 18.15 | 1.43 | 0.21 | 19.79 | 530.97 |
| 2026-11-03 | LFL | 40720 | PST | 83980 | 28080 | 27.95 | 18.15 | 1.43 | 0.21 | 19.79 | 553.13 |
| 2026-11-03 | LFL | 40746 | PST | 83960 | 27420 | 28.27 | 18.15 | 1.43 | 0.21 | 19.79 | 559.46 |
| 2026-11-04 | MCB | 772705 | HPW | 80500 | 29440 | 25.53 | 18.95 | 0 | 0.21 | 19.16 | 489.15 |
| 2026-11-04 | KCM | 40520 | PPW | 80500 | 27540 | 26.48 | 18.65 | 0 | 0.21 | 18.86 | 499.41 |
| 2026-11-04 | MCB | 772744 | HPW | 80440 | 29320 | 25.56 | 18.95 | 0 | 0.21 | 19.16 | 489.73 |
| 2026-11-04 | LFL | 40780 | PST | 79820 | 29380 | 25.22 | 18.15 | 1.43 | 0.21 | 19.79 | 499.1 |
| 2026-11-05 | MCB | 772849 | HPW | 78880 | 28160 | 25.36 | 19.55 | 0 | 0.21 | 19.76 | 501.11 |
| 2026-11-05 | KCM | 40598 | HPW | 79840 | 28260 | 25.79 | 19.55 | 0 | 0.21 | 19.76 | 509.61 |
| 2026-11-05 | LFL | 40790 | PST | 81300 | 29320 | 25.99 | 18.7 | 1.43 | 0.21 | 20.34 | 528.64 |
| 2026-11-05 | MCB | 772923 | PPW | 80940 | 28140 | 26.4 | 19.25 | 0 | 0.21 | 19.46 | 513.74 |
| 2026-11-05 | LFL | 40827 | PST | 81960 | 29480 | 26.24 | 18.7 | 1.43 | 0.21 | 20.34 | 533.72 |
| 2026-11-05 | KCM | 40632 | HPW | 83880 | 28120 | 27.88 | 19.55 | 0 | 0.21 | 19.76 | 550.91 |
| 2026-11-06 | LFL | 40843 | PST | 81400 | 28100 | 26.65 | 18.7 | 1.43 | 0.21 | 20.34 | 542.06 |
| 2026-11-06 | KCM | 40676 | PPW | 81300 | 27300 | 27 | 19.25 | 0 | 0.21 | 19.46 | 525.42 |
| 2026-11-06 | LFL | 40873 | PST | 83900 | 28260 | 27.82 | 18.7 | 1.43 | 0.21 | 20.34 | 565.86 |
| 2026-11-06 | KCM | 40687 | PPW | 82200 | 27560 | 27.32 | 19.25 | 0 | 0.21 | 19.46 | 531.65 |
| 2026-11-07 | KCM | 40743 | HPW | 80780 | 28040 | 26.37 | 19.55 | 0 | 0.21 | 19.76 | 521.07 |
| 2026-11-07 | LFL | 40896 | PST | 81960 | 27260 | 27.35 | 18.7 | 1.43 | 0.21 | 20.34 | 556.3 |
| 26 loads |   |   |   |   |   | 693.84 |   |   |   |   | 13599.4 |
| No advance on file. Net due is the gross. |   |   |   |   |   |   |   |   |   |   |   |

## rates.csv

[Open the file](inputs/rates.csv) · CSV table, 1 KB

| contract | product | effective | stumpage\_per\_ton | cut\_haul\_per\_ton |
|---|---|---|---|---|
| 26-104 | PST | 2026-08-31 | 25.50 | 17.65 |
| 26-104 | CNS | 2026-08-31 | 17.25 | 17.65 |
| 26-104 | PPW | 2026-08-31 | 8.35 | 18.15 |
| 26-104 | HPW | 2026-08-31 | 7.15 | 18.45 |
| 26-104 | PPW | 2026-10-12 | 8.60 | 18.35 |
| 26-104 | HPW | 2026-10-12 | 7.35 | 18.65 |
| 26-109 | PST | 2026-08-17 | 26.15 | 17.45 |
| 26-109 | CNS | 2026-08-17 | 18.05 | 17.45 |
| 26-109 | PPW | 2026-08-17 | 8.75 | 18.05 |
| 26-112 | PST | 2026-10-05 | 24.85 | 17.95 |
| 26-112 | CNS | 2026-10-05 | 16.95 | 17.95 |
| 26-112 | PPW | 2026-10-05 | 8.15 | 18.55 |
| 26-112 | HPW | 2026-10-05 | 6.85 | 18.75 |
| 26-115 | PST | 2026-10-19 | 25.75 | 17.55 |
| 26-115 | CNS | 2026-10-19 | 17.65 | 17.55 |
| 26-115 | PPW | 2026-10-19 | 8.45 | 18.25 |
| 26-118 | PST | 2026-09-14 | 24.35 | 18.15 |
| 26-118 | PPW | 2026-09-14 | 7.95 | 18.65 |
| 26-118 | HPW | 2026-09-14 | 6.75 | 18.95 |
| 26-118 | PST | 2026-11-05 | 24.35 | 18.70 |
| 26-118 | PPW | 2026-11-05 | 8.55 | 19.25 |
| 26-118 | HPW | 2026-11-05 | 7.45 | 19.55 |
| 26-121 | PST | 2026-11-09 | 26.45 | 17.35 |
| 26-121 | CNS | 2026-11-09 | 18.15 | 17.35 |
| 26-121 | PPW | 2026-11-09 | 8.95 | 17.95 |
| 26-127 | PST | 2026-10-26 | 25.15 | 17.75 |
| 26-127 | CNS | 2026-10-26 | 17.45 | 17.75 |
| 26-127 | PPW | 2026-10-26 | 8.25 | 18.35 |
| 26-127 | PST | 2026-11-12 | 24.65 | 18.05 |
| 26-127 | CNS | 2026-11-12 | 16.80 | 18.05 |
| 26-127 | PPW | 2026-11-12 | 8.25 | 18.70 |
| 26-130 | PST | 2026-12-01 | 25.05 | 17.95 |
| 26-130 | CNS | 2026-12-01 | 17.15 | 17.95 |
| 26-130 | PPW | 2026-12-01 | 8.35 | 18.55 |
| 26-130 | HPW | 2026-12-01 | 7.05 | 18.75 |

## register\_2026-11-07\_as\_issued.csv

[Open the file](inputs/register_2026-11-07_as_issued.csv) · CSV table, 1 KB

| week\_ending | payee\_id | payee\_name | payee\_type | loads | tons | gross | advance\_recovered | net |
|---|---|---|---|---|---|---|---|---|
| 2026-11-07 | L01 | Kowalski Logging LLC | LOGGER | 28 | 745.90 | 13849.22 | 2077.38 | 11771.84 |
| 2026-11-07 | L02 | Luna Timber Harvesting, Inc. | LOGGER | 23 | 612.80 | 12207.88 | 0.00 | 12207.88 |
| 2026-11-07 | L03 | Wilson &amp; Sons Logging | LOGGER | 25 | 647.07 | 11785.87 | 0.00 | 11785.87 |
| 2026-11-07 | L04 | Flat Rock Harvesting LLC | LOGGER | 20 | 527.32 | 9909.16 | 1486.37 | 8422.79 |
| 2026-11-07 | L05 | Twenty Mile Logging, Inc. | LOGGER | 27 | 716.63 | 13089.21 | 0.00 | 13089.21 |
| 2026-11-07 | O21 | Colonels Branch Properties LP | LANDOWNER | 28 | 745.90 | 9658.01 | 4829.00 | 4829.00 |
| 2026-11-07 | O22 | Bailey Family Trust | LANDOWNER | 25 | 647.07 | 10719.20 | 5359.60 | 5359.60 |
| 2026-11-07 | O23 | Spears Pond Farms LLC | LANDOWNER | 20 | 527.32 | 6900.45 | 0.00 | 6900.45 |
| 2026-11-07 | O24 | Rimini Road Hunt Club, Inc. | LANDOWNER | 23 | 612.80 | 8773.51 | 0.00 | 8773.51 |
| 2026-11-07 | O25 | Scott Sanders | LANDOWNER | 5 | 134.69 | 775.18 | 0.00 | 775.18 |
| 2026-11-07 | O26 | Laura Bailey | LANDOWNER | 5 | 134.69 | 775.18 | 0.00 | 775.18 |
| 2026-11-07 | O27 | Cedar Fork Land Co. | LANDOWNER | 27 | 716.63 | 10293.39 | 0.00 | 10293.39 |
| 2026-11-07 | TOTAL |   |   |   |   | 108736.24 | 13752.36 | 94983.88 |

## settlement\_rules\_rev7.pdf

[Open the file](inputs/settlement_rules_rev7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Settlement Rules, Revision 7
Page 1
Pine Tree Hill Wood Company
Settlement Rules    Revision 7    In effect from September 1, 2026
1. Settlement week
The week runs Sunday through Saturday. A load belongs to the week in which it was scaled out at the
mill, at any hour of those seven days. Checks go out the Friday after the week ends.
2. Tickets
Every load is identified by its mill and its ticket number together. Each mill numbers its own tickets.
A ticket keyed twice is paid once. A ticket marked V is void and is not paid. If a voided ticket was
keyed again under the same number, the good entry is paid.
The program lists every ticket it did not pay and the reason.
3. Tons
Tons are gross pounds less tare pounds, divided by 2,000, carried to two decimals.
4. Rates
Stumpage and cut-and-haul rates are set by contract and product. A load is paid at the rates in effect on
the day it was scaled. When a rate changes during a week, loads scaled before the effective date keep
the old rate, and loads scaled on or after it get the new one.
5. Cut and haul
The logger is paid, for each load, tons times the sum of the cut-and-haul rate, the extra haul and the fuel
adjustment. The cut-and-haul rate covers the first 50 loaded miles. Extra haul is $0.11 a ton for each
mile over 50, using the mileage on file for that contract and mill.
6. Fuel adjustment
Our office posts one diesel price for each settlement week. For each full $0.10 that the posted price is
over the base of $3.50, the logger is paid $0.07 a ton. Part of a step does not count. There is no
deduction when the price is under the base.
Posted price
Over base
Full steps
Per ton
$3.46
none
0
$0.00
$3.69
$0.19
1
$0.07
$3.70
$0.20
2
$0.14
$3.84
$0.34
3
$0.21
7. Stumpage and shared tracts
The landowner is paid tons times the stumpage rate for each load. Where a tract has more than one
owner, the contract total for the week is divided by the shares on file and each share is rounded to the
cent. The last owner listed takes what is left, so that the shares add to the contract total.

--- page 2 of 2 ---
Settlement Rules, Revision 7
Page 2
8. Advances
An advance is recovered from each weekly settlement at the percentage written on the advance, taken
on the payee's gross for the week. Recovery stops when the advance is paid back. It is never more than
the balance still owed, which is the amount advanced less all recoveries posted for earlier weeks.
9. Rounding
Every load amount is rounded to the cent before it is added to anything. Half a cent rounds up. The
recovery is rounded the same way. Gross is the sum of the rounded amounts, and net is gross less
recovery. Every statement must add.
10. Register
The register has one line for each payee with loads in the week, and a TOTAL line that equals the sum
of the lines above it. Our accounting package imports the file, so its name, columns and order stay as
they are.
11. Posting and re-running
Posting writes the recoveries for the week to the advance ledger. If a posted week is run and posted
again, the new recoveries replace the old ones for that week. Weeks are posted in order, because the
next week starts from the balance the last one left.
```

## setup.json

[Open the file](inputs/setup.json) · JSON data, 3 KB

```
{
  "company": {
    "name": "Pine Tree Hill Wood Company",
    "address": "Lugoff, South Carolina"
  },
  "fuel": {
    "base_price": 3.50,
    "step": 0.10,
    "per_ton_per_step": 0.07,
    "posted_price": {
      "2026-10-24": 3.79,
      "2026-10-31": 3.82,
      "2026-11-07": 3.84,
      "2026-11-14": 3.90
    }
  },
  "haul": {
    "included_miles": 50,
    "per_ton_mile": 0.11
  },
  "mills": {
    "LFL": "Lynches Fork Lumber, Bishopville",
    "TPP": "Tidal Pine Products, Bethune",
    "KCM": "Kingville Chip Mill, Kingville",
    "MCB": "Midlands Containerboard, Eastover"
  },
  "payees": [
    {"id": "L01", "name": "Kowalski Logging LLC", "type": "LOGGER"},
    {"id": "L02", "name": "Luna Timber Harvesting, Inc.", "type": "LOGGER"},
    {"id": "L03", "name": "Wilson & Sons Logging", "type": "LOGGER"},
    {"id": "L04", "name": "Flat Rock Harvesting LLC", "type": "LOGGER"},
    {"id": "L05", "name": "Twenty Mile Logging, Inc.", "type": "LOGGER"},
    {"id": "O21", "name": "Colonels Branch Properties LP", "type": "LANDOWNER"},
    {"id": "O22", "name": "Bailey Family Trust", "type": "LANDOWNER"},
    {"id": "O23", "name": "Spears Pond Farms LLC", "type": "LANDOWNER"},
    {"id": "O24", "name": "Rimini Road Hunt Club, Inc.", "type": "LANDOWNER"},
    {"id": "O25", "name": "Scott Sanders", "type": "LANDOWNER"},
    {"id": "O26", "name": "Laura Bailey", "type": "LANDOWNER"},
    {"id": "O27", "name": "Cedar Fork Land Co.", "type": "LANDOWNER"}
  ],
  "contracts": [
    {
      "contract": "26-104", "tract": "Colonels Branch 310 ac", "county": "Richland",
      "logger": "L01",
      "owners": [{"payee": "O21", "share": "1"}],
      "miles": {"LFL": 41, "TPP": 58, "KCM": 33, "MCB": 22}
    },
    {
      "contract": "26-109", "tract": "Bailey Home Place", "county": "Kershaw",
      "logger": "L03",
      "owners": [{"payee": "O22", "share": "1"}],
      "miles": {"LFL": 24, "TPP": 31, "KCM": 61, "MCB": 47}
    },
    {
      "contract": "26-112", "tract": "Spears Pond North", "county": "Kershaw",
      "logger": "L04",
      "owners": [{"payee": "O23", "share": "1"}],
      "miles": {"LFL": 52, "TPP": 66, "KCM": 37, "MCB": 43}
    },
    {
      "contract": "26-115", "tract": "Sanders-Bailey Heirs", "county": "Lee",
      "logger": "L05",
      "owners": [{"payee": "O25", "share": "1/3"}, {"payee": "O26", "share": "1/3"}, {"payee": "O27", "share": "1/3"}],
      "miles": {"LFL": 29, "TPP": 19, "KCM": 72, "MCB": 57}
    },
    {
      "contract": "26-118", "tract": "Hunt Club Block B", "county": "Clarendon",
      "logger": "L02",
      "owners": [{"payee": "O24", "share": "1"}],
      "miles": {"LFL": 63, "TPP": 71, "KCM": 28, "MCB": 36}
    },
    {
      "contract": "26-121", "tract": "Sanders Pond Field", "county": "Kershaw",
      "logger": "L01",
      "owners": [{"payee": "O25", "share": "1"}],
      "miles": {"LFL": 18, "TPP": 36, "KCM": 55, "MCB": 44}
    },
    {
      "contract": "26-127", "tract": "Cedar Fork Compt. 7", "county": "Sumter",
      "logger": "L05",
      "owners": [{"payee": "O27", "share": "1"}],
      "miles": {"LFL": 46, "TPP": 39, "KCM": 49, "MCB": 54}
    },
    {
      "contract": "26-130", "tract": "Spears Pond South", "county": "Kershaw",
      "logger": "L04",
      "owners": [{"payee": "O23", "share": "1"}],
      "miles": {"LFL": 38, "TPP": 45, "KCM": 30, "MCB": 27}
    }
  ]
}
```

## tickets.csv

[Open the file](inputs/tickets.csv) · CSV table, 18 KB

| ticket\_no | mill | scaled\_out | contract | product | truck | gross\_lb | tare\_lb | status | keyed\_by | keyed\_on |
|---|---|---|---|---|---|---|---|---|---|---|
| 772326 | MCB | 2026-11-02 06:52 | 26-104 | PPW | K11 | 83740 | 27320 |   | DA | 2026-11-03 |
| 772355 | MCB | 2026-11-02 08:23 | 26-112 | PPW | FR7 | 78360 | 28620 |   | SD | 2026-11-03 |
| 40663 | LFL | 2026-11-02 08:34 | 26-104 | PST | K14 | 82520 | 27080 |   | DA | 2026-11-03 |
| 40399 | KCM | 2026-11-02 09:55 | 26-112 | HPW | FR8 | 80940 | 27840 |   | SD | 2026-11-03 |
| 40407 | KCM | 2026-11-02 10:04 | 26-118 | HPW | LT5 | 82320 | 27380 |   | SD | 2026-11-03 |
| 40669 | LFL | 2026-11-02 10:44 | 26-104 | PST | K12 | 83860 | 29840 |   | SD | 2026-11-03 |
| 118219 | TPP | 2026-11-02 11:22 | 26-104 | CNS | K11 | 82900 | 27460 |   | SD | 2026-11-03 |
| 40413 | KCM | 2026-11-02 11:40 | 26-118 | HPW | LT5 | 79080 | 27460 |   | SD | 2026-11-03 |
| 40672 | LFL | 2026-11-02 11:51 | 26-127 | PST | 204 | 81700 | 29360 |   | SD | 2026-11-03 |
| 40419 | KCM | 2026-11-02 12:00 | 26-118 | HPW | LT3 | 82220 | 28260 |   | DA | 2026-11-03 |
| 772369 | MCB | 2026-11-02 12:19 | 26-127 | PPW | 204 | 80780 | 29180 |   | SD | 2026-11-03 |
| 40430 | KCM | 2026-11-02 12:42 | 26-109 | PPW | W4 | 82120 | 29960 |   | SD | 2026-11-03 |
| 772382 | MCB | 2026-11-02 12:51 | 26-109 | PPW | W4 | 82560 | 30080 |   | SD | 2026-11-03 |
| 40682 | LFL | 2026-11-02 13:44 | 26-109 | PST | W2 | 83360 | 29160 |   | SD | 2026-11-03 |
| 772409 | MCB | 2026-11-02 14:13 | 26-104 | PPW | K12 | 80100 | 29600 |   | SD | 2026-11-03 |
| 772446 | MCB | 2026-11-02 14:26 | 26-104 | PPW | K14 | 83320 | 27160 |   | DA | 2026-11-03 |
| 118242 | TPP | 2026-11-02 14:35 | 26-127 | CNS | 201 | 78380 | 27260 |   | SD | 2026-11-03 |
| 772481 | MCB | 2026-11-02 14:55 | 26-127 | PPW | 201 | 82760 | 27220 |   | DA | 2026-11-03 |
| 772509 | MCB | 2026-11-02 15:18 | 26-127 | PPW | 207 | 82800 | 27100 |   | DA | 2026-11-03 |
| 40432 | KCM | 2026-11-02 15:21 | 26-118 | PPW | LT6 | 83000 | 29160 |   | SD | 2026-11-03 |
| 40687 | LFL | 2026-11-02 15:27 | 26-118 | PST | LT6 | 79940 | 29400 |   | SD | 2026-11-03 |
| 772521 | MCB | 2026-11-02 15:29 | 26-118 | PPW | LT3 | 83720 | 28060 |   | SD | 2026-11-03 |
| 40443 | KCM | 2026-11-02 15:36 | 26-109 | PPW | W2 | 81740 | 29300 |   | DA | 2026-11-03 |
| 40695 | LFL | 2026-11-02 16:13 | 26-112 | PST | FR8 | 78900 | 27880 |   | DA | 2026-11-03 |
| 40700 | LFL | 2026-11-02 16:41 | 26-109 | PST | W2 | 80540 | 29040 |   | SD | 2026-11-03 |
| 118254 | TPP | 2026-11-02 16:48 | 26-112 | CNS | FR8 | 79920 | 28020 |   | DA | 2026-11-03 |
| 118271 | TPP | 2026-11-03 07:07 | 26-104 | CNS | K14 | 81660 | 27040 |   | DA | 2026-11-04 |
| 772557 | MCB | 2026-11-03 07:08 | 26-104 | PPW | K12 | 82080 | 29600 |   | SD | 2026-11-04 |
| 118303 | TPP | 2026-11-03 07:36 | 26-109 | CNS | W4 | 79120 | 29960 |   | SD | 2026-11-04 |
| 118312 | TPP | 2026-11-03 08:13 | 26-127 | CNS | 204 | 84080 | 29160 |   | DA | 2026-11-04 |
| 772566 | MCB | 2026-11-03 08:40 | 26-109 | PPW | W1 | 80640 | 29060 |   | SD | 2026-11-04 |
| 40473 | KCM | 2026-11-03 09:08 | 26-118 | HPW | LT5 | 82360 | 27260 |   | SD | 2026-11-04 |
| 772590 | MCB | 2026-11-03 09:30 | 26-104 | HPW | K14 | 83640 | 27260 |   | SD | 2026-11-04 |
| 118324 | TPP | 2026-11-03 10:13 | 26-127 | CNS | 204 | 78620 | 29300 |   | DA | 2026-11-04 |
| 40714 | LFL | 2026-11-03 10:50 | 26-118 | PST | LT3 | 81680 | 28020 |   | SD | 2026-11-04 |
| 118349 | TPP | 2026-11-03 11:02 | 26-127 | CNS | 204 | 80700 | 29300 |   | DA | 2026-11-04 |
| 772604 | MCB | 2026-11-03 11:09 | 26-112 | PPW | FR7 | 78600 | 28780 |   | SD | 2026-11-04 |
| 40477 | KCM | 2026-11-03 11:33 | 26-109 | PPW | W1 | 82800 | 29000 |   | SD | 2026-11-04 |
| 118384 | TPP | 2026-11-03 11:38 | 26-104 | CNS | K14 | 79060 | 26980 |   | SD | 2026-11-04 |
| 40720 | LFL | 2026-11-03 11:48 | 26-118 | PST | LT3 | 83980 | 28080 |   | SD | 2026-11-04 |
| 40730 | LFL | 2026-11-03 11:51 | 26-112 | PST | FR8 | 82800 | 27900 |   | DA | 2026-11-04 |
| 118402 | TPP | 2026-11-03 12:04 | 26-127 | CNS | 207 | 80700 | 26820 |   | SD | 2026-11-04 |
| 118439 | TPP | 2026-11-03 12:23 | 26-104 | CNS | K11 | 80940 | 27440 |   | SD | 2026-11-04 |
| 118452 | TPP | 2026-11-03 12:59 | 26-127 | CNS | 201 | 78940 | 27360 |   | DA | 2026-11-04 |
| 40479 | KCM | 2026-11-03 13:41 | 26-104 | PPW | K12 | 81680 | 29740 |   | SD | 2026-11-04 |
| 40741 | LFL | 2026-11-03 14:38 | 26-109 | PST | W1 | 82640 | 29000 |   | DA | 2026-11-04 |
| 772642 | MCB | 2026-11-03 14:58 | 26-112 | HPW | FR8 | 78840 | 27740 |   | DA | 2026-11-04 |
| 40746 | LFL | 2026-11-03 15:10 | 26-118 | PST | LT5 | 83960 | 27420 |   | SD | 2026-11-04 |
| 40485 | KCM | 2026-11-03 16:05 | 26-112 | PPW | FR7 | 80400 | 28740 |   | SD | 2026-11-04 |
| 772668 | MCB | 2026-11-03 16:13 | 26-112 | HPW | FR8 | 83740 | 27800 |   | SD | 2026-11-04 |
| 772705 | MCB | 2026-11-04 06:57 | 26-118 | HPW | LT6 | 80500 | 29440 |   | SD | 2026-11-05 |
| 772717 | MCB | 2026-11-04 07:55 | 26-104 | HPW | K14 | 78300 | 27240 |   | DA | 2026-11-05 |
| 40749 | LFL | 2026-11-04 08:15 | 26-112 | PST | FR7 | 82620 | 28820 |   | DA | 2026-11-05 |
| 40755 | LFL | 2026-11-04 08:50 | 26-127 | PST | 207 | 84120 | 27060 |   | DA | 2026-11-05 |
| 40510 | KCM | 2026-11-04 09:12 | 26-112 | HPW | FR8 | 79480 | 27980 |   | SD | 2026-11-05 |
| 40520 | KCM | 2026-11-04 09:51 | 26-118 | PPW | LT5 | 80500 | 27540 |   | SD | 2026-11-05 |
| 772744 | MCB | 2026-11-04 10:49 | 26-118 | HPW | LT6 | 80440 | 29320 |   | SD | 2026-11-05 |
| 40763 | LFL | 2026-11-04 11:04 | 26-127 | PST | 207 | 80860 | 26920 |   | DA | 2026-11-05 |
| 40527 | KCM | 2026-11-04 11:06 | 26-104 | PPW | K11 | 83160 | 27480 |   | DA | 2026-11-05 |

… (203 more rows in the original file)

## woodpay.py

[Open the file](inputs/woodpay.py) · Python code, 17 KB

```
#!/usr/bin/env python3
"""
woodpay.py  -  weekly wood settlement for Pine Tree Hill Wood Company

Reads the scale tickets for one settlement week, prices each load, and writes
the payee statements and the settlement register.

    python woodpay.py --week-ending 2026-11-07
    python woodpay.py --week-ending 2026-11-07 --post

Files read, from the same folder as the program:
    setup.json      payees, mills, contracts, fuel and haul settings
    rates.csv       stumpage and cut-and-haul rates by contract and product
    tickets.csv     scale tickets as keyed
    advances.csv    advance ledger (advances and recoveries)

Files written:
    register_YYYY-MM-DD.csv      imported by the accounting package
    statements_YYYY-MM-DD.txt    one page per payee
    advances.csv                 only with --post

--post writes the week's recoveries to the advance ledger.  If the week was
posted before, its old recovery lines are replaced.

Needs Python 3.9 or later.  No other packages.

Revision history
    3.0   2026-10-30   Rewritten in Python to replace the Access program
                       (WOODPAY 2.x).  In use from the week ending 11/7/2026.

Granby Lane Software, LLC, Columbia, SC
"""

import argparse
import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

VERSION = "3.0"
HERE = Path(__file__).resolve().parent

PRODUCTS = {
    "PST": "Pine sawtimber",
    "CNS": "Pine chip-n-saw",
    "PPW": "Pine pulpwood",
    "HPW": "Hardwood pulpwood",
}

REGISTER_COLUMNS = [
    "week_ending", "payee_id", "payee_name", "payee_type",
    "loads", "tons", "gross", "advance_recovered", "net",
]

LEDGER_COLUMNS = [
    "payee_id", "entry_date", "type", "amount",
    "recover_pct", "week_ending", "memo",
]


# ---------------------------------------------------------------------------
# dates
# ---------------------------------------------------------------------------

def parse_iso(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d")


def mdy(d):
    """Date as the advance ledger and the statements carry it: 11/7/2026."""
    return f"{d.month}/{d.day}/{d.year}"


# ---------------------------------------------------------------------------
# input files
# ---------------------------------------------------------------------------

def load_setup(folder):
    with open(folder / "setup.json", encoding="utf-8") as f:
        setup = json.load(f)
    setup["payee_by_id"] = {p["id"]: p for p in setup["payees"]}
    setup["contract_by_no"] = {c["contract"]: c for c in setup["contracts"]}
    return setup


def load_rates(folder):
    rates = []
    with open(folder / "rates.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rates.append({
                "contract": row["contract"],
                "product": row["product"],
                "effective": parse_iso(row["effective"]),
                "stumpage": float(row["stumpage_per_ton"]),
                "cut_haul": float(row["cut_haul_per_ton"]),
            })
    return rates


def load_tickets(folder):
    tickets = []
    with open(folder / "tickets.csv", newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                tickets.append({
                    "ticket": row["ticket_no"].strip(),
                    "mill": row["mill"].strip(),
                    "scaled": datetime.strptime(row["scaled_out"].strip(),
                                                "%Y-%m-%d %H:%M"),
                    "contract": row["contract"].strip(),
                    "product": row["product"].strip().upper(),
                    "truck": row["truck"].strip(),
                    "gross": int(row["gross_lb"]),
                    "tare": int(row["tare_lb"]),
                    "status": row["status"].strip().upper(),
                })
            except ValueError as e:
                sys.exit(f"tickets.csv line {line_no}: {e}")
    return tickets


def load_ledger(folder):
    with open(folder / "advances.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------------------
# picking the week's loads
# ---------------------------------------------------------------------------

def select_loads(tickets, week_ending):
    """Return (loads to pay, tickets skipped with the reason)."""
    week_start = week_ending - timedelta(days=6)
    loads, skipped = [], []
    seen = set()
    for t in tickets:
        if not (week_start <= t["scaled"] <= week_ending):
            continue
        if t["status"] == "V":
            skipped.append((t, "void"))
            continue
        if t["ticket"] in seen:
            skipped.append((t, "duplicate"))
            continue
        seen.add(t["ticket"])
        loads.append(t)
    loads.sort(key=lambda t: (t["contract"], t["scaled"], t["ticket"]))
    return loads, skipped


# ---------------------------------------------------------------------------
# pricing
# ---------------------------------------------------------------------------

def find_rate(rates, contract, product, on_date):
    best = None
    for r in rates:
        if r["contract"] != contract or r["product"] != product:
            continue
        if r["effective"] > on_date:
            continue
        if best is None or r["effective"] > best["effective"]:
            best = r
    return best


def fuel_per_ton(setup, week_ending):
    """Fuel adjustment in dollars per ton for the settlement week."""
    fuel = setup["fuel"]
    key = week_ending.strftime("%Y-%m-%d")
    if key not in fuel["posted_price"]:
        sys.exit(f"No posted diesel price in setup.json for week ending {key}")
    over = fuel["posted_price"][key] - fuel["base_price"]
    if over <= 0:
        return 0.0
    steps = int(over / fuel["step"])
    return steps * fuel["per_ton_per_step"]


def haul_per_ton(setup, contract, mill):
    """Extra haul in dollars per ton for miles beyond the included miles."""
    haul = setup["haul"]
    if mill not in contract["miles"]:
        sys.exit(f"No mileage for contract {contract['contract']} to {mill}")
    extra = contract["miles"][mill] - haul["included_miles"]
    return max(extra, 0) * haul["per_ton_mile"]


def price_loads(setup, rates, loads, week_ending):
    fuel = fuel_per_ton(setup, week_ending)
    priced = []
    for t in loads:
        contract = setup["contract_by_no"].get(t["contract"])
        if contract is None:
            sys.exit(f"Ticket {t['mill']} {t['ticket']}: "
                     f"contract {t['contract']} is not set up")
        rate = find_rate(rates, t["contract"], t["product"], week_ending)
        if rate is None:
            sys.exit(f"Ticket {t['mill']} {t['ticket']}: no {t['product']} "
                     f"rate for contract {t['contract']}")
        tons = (t["gross"] - t["tare"]) / 2000
        logger_rate = (rate["cut_haul"]
                       + haul_per_ton(setup, contract, t["mill"])
                       + fuel)
        priced.append({
            **t,
            "tons": tons,
            "logger_rate": logger_rate,
            "logger_amount": tons * logger_rate,
            "stumpage_rate": rate["stumpage"],
            "stumpage_amount": tons * rate["stumpage"],
        })
    return priced


# ---------------------------------------------------------------------------
# settlement by payee
# ---------------------------------------------------------------------------

def share_value(text):
    """'1/3' -> one third, '1' -> the whole."""
    num, _, den = text.partition("/")
    return float(num) / float(den or 1)


def split_stumpage(contract, total):
    """Divide a contract's stumpage among its owners.

    The last owner listed takes what is left so the parts add to the total.
    """
    parts = []
    left = total
    owners = contract["owners"]
    for owner in owners[:-1]:
        part = total * share_value(owner["share"])
        parts.append((owner, part))
        left -= part
    parts.append((owners[-1], left))
    return parts


def open_advance(ledger, payee_id, week_ending):
    """Return (balance still owed going into the week, recovery percent)."""
    week_text = mdy(week_ending)
    balance = 0.0
    pct = 0.0
    for row in ledger:
        if row["payee_id"] != payee_id:
            continue
        if row["type"] == "ADV":
            entry = datetime.strptime(row["entry_date"], "%m/%d/%Y")
            if entry <= week_ending:
                balance += float(row["amount"])
                pct = float(row["recover_pct"])
        elif row["type"] == "REC":
            if row["week_ending"] < week_text:
                balance -= float(row["amount"])
    return balance, pct


def settle(setup, rates, tickets, ledger, week_ending):
    loads, skipped = select_loads(tickets, week_ending)
    priced = price_loads(setup, rates, loads, week_ending)

    accounts = {}

    def account(payee_id):
        if payee_id not in accounts:
            payee = setup["payee_by_id"][payee_id]
            accounts[payee_id] = {
                "payee": payee, "sections": [],
                "loads": 0, "tons": 0, "gross": 0,
            }
        return accounts[payee_id]

    for contract in setup["contracts"]:
        mine = [p for p in priced if p["contract"] == contract["contract"]]
        if not mine:
            continue
        tons = sum(p["tons"] for p in mine)

        amount = sum(p["logger_amount"] for p in mine)
        acct = account(contract["logger"])
        acct["sections"].append({
            "contract": contract, "lines": mine, "kind": "logger",
            "total": amount, "share": "1", "amount": amount,
        })
        acct["loads"] += len(mine)
        acct["tons"] += tons
        acct["gross"] += amount

        total = sum(p["stumpage_amount"] for p in mine)
        for owner, part in split_stumpage(contract, total):
            acct = account(owner["payee"])
            acct["sections"].append({
                "contract": contract, "lines": mine, "kind": "stumpage",
                "total": total, "share": owner["share"], "amount": part,
            })
            acct["loads"] += len(mine)
            acct["tons"] += tons
            acct["gross"] += part

    for payee_id, acct in accounts.items():
        balance, pct = open_advance(ledger, payee_id, week_ending)
        recovered = 0
        if balance > 0:
            recovered = min(acct["gross"] * pct / 100, balance)
        acct["balance_before"] = balance
        acct["recovered"] = recovered
        acct["net"] = acct["gross"] - recovered

    ordered = [accounts[k] for k in sorted(accounts)]
    return ordered, priced, skipped


# ---------------------------------------------------------------------------
# output files
# ---------------------------------------------------------------------------

def write_register(path, accounts, week_ending):
    week = week_ending.strftime("%Y-%m-%d")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(REGISTER_COLUMNS)
        for a in accounts:
            w.writerow([
                week, a["payee"]["id"], a["payee"]["name"], a["payee"]["type"],
                a["loads"], f"{a['tons']:.2f}", f"{a['gross']:.2f}",
                f"{a['recovered']:.2f}", f"{a['net']:.2f}",
            ])
        w.writerow([
            week, "TOTAL", "", "", "", "",
            f"{sum(a['gross'] for a in accounts):.2f}",
            f"{sum(a['recovered'] for a in accounts):.2f}",
            f"{sum(a['net'] for a in accounts):.2f}",
        ])


def statement_page(setup, acct, week_ending):
    payee = acct["payee"]
    out = []
    out.append(f"{setup['company']['name']:<50}{'SETTLEMENT STATEMENT':>28}")
    out.append(f"{setup['company']['address']:<50}"
               f"{'Week ending ' + mdy(week_ending):>28}")
    out.append("")
    out.append(f"{payee['id']}  {payee['name']}")
    out.append("")
    for s in acct["sections"]:
        c = s["contract"]
        what = "Cut and haul" if s["kind"] == "logger" else "Stumpage"
        out.append(f"Contract {c['contract']}  {c['tract']}, "
                   f"{c['county']} County  -  {what}")
        out.append(f"  {'Scaled':<12}{'Mill':<6}{'Ticket':<9}{'Prod':<6}"
                   f"{'Net lb':>8}{'Tons':>9}{'Rate':>9}{'Amount':>12}")
        for p in s["lines"]:
            if s["kind"] == "logger":
                rate, amount = p["logger_rate"], p["logger_amount"]
            else:
                rate, amount = p["stumpage_rate"], p["stumpage_amount"]
            out.append(f"  {mdy(p['scaled']):<12}{p['mill']:<6}"
                       f"{p['ticket']:<9}{p['product']:<6}"
                       f"{p['gross'] - p['tare']:>8,}{p['tons']:>9.2f}"
                       f"{rate:>9.2f}{amount:>12,.2f}")
        tons = sum(p["tons"] for p in s["lines"])
        out.append(f"  {len(s['lines'])} loads{'':<25}"
                   f"{'':>8}{tons:>9.2f}{'':>9}{s['total']:>12,.2f}")
        if s["share"] != "1":
            label = f"Your share, {s['share']}"
            out.append(f"  {label:<59}{s['amount']:>12,.2f}")
        out.append("")
    out.append(f"  {'Gross':<59}{acct['gross']:>12,.2f}")
    if acct["recovered"]:
        out.append(f"  {'Less advance recovered':<59}"
                   f"{-acct['recovered']:>12,.2f}")
    out.append(f"  {'NET DUE':<59}{acct['net']:>12,.2f}")
    if acct["balance_before"] > 0:
        left = acct["balance_before"] - acct["recovered"]
        out.append("")
        out.append(f"  {'Advance balance after this statement':<59}"
                   f"{left:>12,.2f}")
    return "\n".join(out)


def write_statements(path, setup, accounts, week_ending):
    pages = [statement_page(setup, a, week_ending) for a in accounts]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\f\n".join(pages))
        f.write("\n")


def post_recoveries(folder, ledger, accounts, week_ending):
    week_text = mdy(week_ending)
    check_date = week_ending + timedelta(days=6)        # checks go out Friday
    keep = [r for r in ledger
            if not (r["type"] == "REC" and r["week_ending"] == week_text)]
    for a in accounts:
        if a["recovered"]:
            keep.append({
                "payee_id": a["payee"]["id"],
                "entry_date": mdy(check_date),
                "type": "REC",
                "amount": f"{a['recovered']:.2f}",
                "recover_pct": "",
                "week_ending": week_text,
                "memo": "Weekly recovery",
            })
    with open(folder / "advances.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LEDGER_COLUMNS)
        w.writeheader()
        w.writerows(keep)


def print_summary(accounts, priced, skipped, week_ending):
    print(f"woodpay {VERSION}   week ending {mdy(week_ending)}")
    print(f"  loads paid     {len(priced):>12}")
    print(f"  tons           {sum(p['tons'] for p in priced):>12,.2f}")
    print(f"  gross          {sum(a['gross'] for a in accounts):>12,.2f}")
    print(f"  recovered      {sum(a['recovered'] for a in accounts):>12,.2f}")
    print(f"  net            {sum(a['net'] for a in accounts):>12,.2f}")
    if skipped:
        print("  tickets not paid:")
        for t, why in skipped:
            print(f"    {t['mill']} {t['ticket']}  {mdy(t['scaled'])}"
                  f"  {t['contract']}  {why}")


# ---------------------------------------------------------------------------

def main(argv=None):
    ap = argparse.ArgumentParser(description="Weekly wood settlement")
    ap.add_argument("--week-ending", required=True, metavar="YYYY-MM-DD",
                    help="Saturday that ends the settlement week")
    ap.add_argument("--post", action="store_true",
                    help="write the week's recoveries to advances.csv")
    args = ap.parse_args(argv)

    try:
        week_ending = parse_iso(args.week_ending)
    except ValueError:
        ap.error("--week-ending must be a date such as 2026-11-07")
    if week_ending.weekday() != 5:
        ap.error("--week-ending must be a Saturday")

    setup = load_setup(HERE)
    rates = load_rates(HERE)
    tickets = load_tickets(HERE)
    ledger = load_ledger(HERE)

    accounts, priced, skipped = settle(setup, rates, tickets, ledger,
                                       week_ending)
    if not accounts:
        sys.exit("No loads found for that week.")

    stamp = week_ending.strftime("%Y-%m-%d")
    write_register(HERE / f"register_{stamp}.csv", accounts, week_ending)
    write_statements(HERE / f"statements_{stamp}.txt", setup, accounts,
                     week_ending)
    if args.post:
        post_recoveries(HERE, ledger, accounts, week_ending)
    print_summary(accounts, priced, skipped, week_ending)


if __name__ == "__main__":
    main()
```
