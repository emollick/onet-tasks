# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Detention\_and\_CR-26-04\_Calculations.xlsx

[Open the file](output/Detention_and_CR-26-04_Calculations.xlsx) · Excel workbook, 1.8 MB

**Sheet: Summary**

| Detention charges and CR-26-04: calculations behind the report |   |   |
|---|---|---|
| Reserved Channel Cold Storage, Inc.   Operations, February 2026 |   |   |
| Answer | Figure | Where it is worked out |
| Detention now, per year at November to January volume | 233711 | Options, line 1. Ledger for 61 days, taken to 254 days. |
| Detention with the two doors of CR-26-04 | 222866 | Options, line 2; CR-26-04 sheet |
| Saving from the doors before running cost | 10845.2 | CR-26-04 sheet |
| Running cost of the doors | 14200 | CR-26-04, section 3 |
| Detention with one crew moved and slots in force | 14463.7 | Options, line 15. Recommended. |
| Detention for Finance to carry once the measures are in place | 15000 | Finance 2026 sheet |
| Detention in calendar 2026, phasing in | 66986.1 | Finance 2026 sheet |
| Yearly cost of the recommended measures | 54558.9 | Finance 2026 sheet |
| One-time cost | 6500 | Inputs |
| Net saving per year | 164689 | Finance 2026 sheet |
| Checks | Result |   |
| Dock log agrees with the ledger | Agrees | Reconciliation, row 8: \$56,427.50 worked out from the log, less \$300.00 of carrier credits |
| Live replay agrees with the stored results | Agrees | Options, rows 32 to 38 |
| Trailers moved: log count equals Slots list | Agrees | Slots |
| Sheet |   | What it holds |
| Inputs |   | Switches, rates, terms and dock timings, each with its source |
| Options |   | All 24 combinations with yearly cost of each |
| CR-26-04 |   | The capital request as submitted and as tested |
| Time of day |   | Where trailers are at each quarter hour |
| Sensitivity |   | Results if volume, unloading speed or slot compliance differ |
| Finance 2026 |   | Expense to carry, phasing in 2026, cost of the measures |
| Reconciliation |   | Dock log against carrier statements and ledger; replay against the record |
| Causes |   | Monthly record and test of the cause |
| Dock log |   | Every trailer, with detention worked out |
| Slots |   | New appointment for each trailer that moves |
| Replay |   | Live replay, 2,147 trailers, driven by the switches |
| Statements |   | Carrier statements as supplied |
| How to trace a figure: choose doors, crews and slots on the Inputs sheet. The Replay sheet recalculates every trailer (this may take some seconds). The result must match the line on Options. |   |   |
| Blue on yellow: input. Black: formula. Brown: stored result of a replay run. |   |   |

**Sheet: Inputs**

| Inputs and switches |   |   |
|---|---|---|
| Yellow cells with blue type are inputs. Everything else in the workbook is calculated from them, except the stored results noted on the Options and Sensitivity sheets. |   |   |
| Switches for the live replay | Value | What it does |
| Doors in service | 8 | 8 today; 10 if CR-26-04 is built |
| 08:00 crews moved to 05:30 | 1 | 0, 1 or 2 (S. Walsh, Feb 6) |
| New crew added at 05:30 | 0 | 0 or 1 (S. Walsh, Feb 6) |
| Five storage accounts moved to 10:00-13:00 slots | 1 | 0 or 1 (M. Meyer, Feb 4) |
| Unloading time multiplier | 1 | 1.00 = times recorded in the dock log; 1.05 = 5 percent slower |
| Calendar | Value | Source or note |
| Receiving days in the dock log | 61 | Monthly KPI file, November to January |
| Receiving days in 2026 | 254 | Roster file |
| Annual factor | 4.1639 | Three-month figures times this factor give a year at the November to January volume |
| Ledger factor | 0.996 | Ledger detention divided by replayed detention for today's arrangement. Applied to every option so that "today" equals the ledger. |
| Labor (2026 rates) | Value | Source or note |
| Lift operator, straight time | 29.4 | Rates 2026, per hour |
| Receiver / checker, straight time | 27.1 | Rates 2026, per hour |
| Payroll burden | 0.31 | Rates 2026, on wages, overtime and premiums |
| Early-start premium | 1.75 | Rates 2026, per person per hour, shift starting before 06:00 |
| Overtime multiple | 1.5 | Rates 2026 |
| Paid hours per full-time position | 2080 | Rates 2026 |
| Recruiting and training, one crew | 9600 | Rates 2026, one time |
| Early-start premium, one crew, per year | 9536.8 | Two people |
| New early crew, wages and premium, per year | 163488 | Two people |
| Overtime, one early crew, per hour | 115.608 | Overtime rate plus early-start premium |
| Overtime, one 08:00 crew, per hour | 111.022 | Overtime rate |
| Appointment slots | Value | Source or note |
| Slot-limit module, per month | 850 | M. Meyer, Feb 4 |
| Slot-limit module, setup | 6500 | M. Meyer, Feb 4, one time |
| Handling credit per trailer moved | 10 | M. Meyer, Feb 4 |
| Capital request CR-26-04 | Value | Source or note |
| Two doors, capital | 412500 | CR-26-04 |
| Added running cost per year | 14200 | CR-26-04 |
| Expected life, years | 15 | CR-26-04 |
| Hurdle rate | 0.08 | CR-26-04 |
| Capital charge per year | 48192.2 | Level annual payment that recovers the capital at the hurdle rate |
| Detention terms (Schedule T-7) | Value | Source or note |
| Free time, palletized (minutes) | 120 | T-7, section 1 |
| Free time, floor-loaded (minutes) | 180 | T-7, section 1 |
| Late arrival limit (minutes) | 30 | T-7, section 4. Later than this, no detention is payable. |
| Carrier hourly rates (T-7, section 6) | \$ per hour | Carrier |
| TWR | 90 | Tidewrack Refrigerated |
| PVT | 80 | Penobscot Valley Transport |
| QFL | 75 | Quabbin Freight Lines |
| MBT | 70 | Merrow Bros. Trucking |
| GLX | 85 | Granite Ledge Express |
| ACU | 70 | Acushnet Cartage |
| KRL | 80 | Kittery Road Refrigerated |
| BHD | 95 | Blue Hills Drayage |
| OCH | 100 | Old Colony Harbor Haulage |
| How the dock works (minutes; averages measured from the dock log) | Value | Source or note |
| Gate in to on door, when a door is free | 5 | Log range 3 to 7 |
| Unload end to next trailer on the same door | 11.5 | Log range 8 to 15 |
| On door to unload start, when a crew is free | 6.5 | Log range 4 to 9 |
| Crew: unload end to next unload start | 5.5 | Log range 3 to 8 |
| Unload end to gate out | 12 | Log range 8 to 16 |
| Early shift starts (minutes after midnight) | 330 | 05:30, roster |
| 08:00 shift starts | 480 | 08:00, roster |
| Early crews start no trailer after | 840 | 14:00, roster |
| Early shift ends | 840 | 14:00, roster |
| 08:00 shift ends | 990 | 16:30, roster |

… (15 more rows in the original file)

**Sheet: Options**

| All 24 combinations of doors, crews and slots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns H to J are stored results of the Replay sheet, one run per line. Set the switches on Inputs to any line and the live replay reproduces it (check at row 33). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Option | Doors | Crews moved | Crew added | Slots | In report? | Detention, 61 days | Early-crew overtime, hours, 61 days | 08:00-crew overtime, hours, 61 days | Detention per year | Early-start premium | New crew wages | Slot module | Handling credits | Change in overtime |
|   |   |   |   |   |   |   | Stored replay result |   |   | Per year, at November to January volume |   |   |   |   |   |
| Trailers moved in 61 days |   |   |   |   |   |   | 373 |   |   |   |   |   |   |   |   |
| 1 | Today | 8 | 0 | 0 | 0 | Yes | 56352.5 | 64.7417 | 7.5 | 233711 | 0 | 0 | 0 | 0 | 0 |
| 2 | Two doors | 10 | 0 | 0 | 0 | Yes | 53737.5 | 63.4083 | 7.35 | 222866 | 0 | 0 | 0 | 0 | -711.218 |
| 3 | Move one crew | 8 | 1 | 0 | 0 | Yes | 34305 | 80.0417 | 2.85 | 142273 | 9536.8 | 0 | 0 | 0 | 5215.49 |
| 4 | Move one crew + two doors | 10 | 1 | 0 | 0 |   | 32477.5 | 81.075 | 2.85 | 134694 | 9536.8 | 0 | 0 | 0 | 5712.91 |
| 5 | Move two crews | 8 | 2 | 0 | 0 | Yes | 21197.5 | 86.025 | 4.5667 | 87912.6 | 19073.6 | 0 | 0 | 0 | 8889.36 |
| 6 | Move two crews + two doors | 10 | 2 | 0 | 0 |   | 20022.5 | 85.0667 | 4.5667 | 83039.5 | 19073.6 | 0 | 0 | 0 | 8428.05 |
| 7 | Add a crew | 8 | 0 | 1 | 0 | Yes | 23707.5 | 78 | 4.225 | 98322.3 | 0 | 163488 | 0 | 0 | 4868.31 |
| 8 | Add a crew + two doors | 10 | 0 | 1 | 0 | Yes | 18587.5 | 76.3667 | 4.225 | 77088.1 | 0 | 163488 | 0 | 0 | 4082.07 |
| 9 | Move one crew + add a crew | 8 | 1 | 1 | 0 |   | 13432.5 | 82.1417 | 2.85 | 55708.7 | 9536.8 | 163488 | 0 | 0 | 6226.4 |
| 10 | Move one crew + add a crew + two doors | 10 | 1 | 1 | 0 |   | 10072.5 | 82.575 | 2.85 | 41773.8 | 9536.8 | 163488 | 0 | 0 | 6434.98 |
| 11 | Move two crews + add a crew | 8 | 2 | 1 | 0 |   | 7990 | 85.1417 | 4.5667 | 33137 | 19073.6 | 163488 | 0 | 0 | 8464.16 |
| 12 | Move two crews + add a crew + two doors | 10 | 2 | 1 | 0 |   | 4750 | 84.9667 | 4.5667 | 19699.7 | 19073.6 | 163488 | 0 | 0 | 8379.92 |
| 13 | Slots | 8 | 0 | 0 | 1 | Yes | 8250 | 81.8833 | 8.425 | 34215.3 | 0 | 0 | 10200 | 15531.5 | 8679.28 |
| 14 | Slots + two doors | 10 | 0 | 0 | 1 |   | 7885 | 84.1917 | 8.4 | 32701.5 | 0 | 0 | 10200 | 15531.5 | 9778.94 |
| 15 | Move one crew + slots | 8 | 1 | 0 | 1 | Yes | 3487.5 | 107.808 | 4.3833 | 14463.7 | 9536.8 | 0 | 10200 | 15531.5 | 19290.7 |
| 16 | Move one crew + slots + two doors | 10 | 1 | 0 | 1 | Yes | 3267.5 | 104.5 | 4.3667 | 13551.3 | 9536.8 | 0 | 10200 | 15531.5 | 17690.4 |
| 17 | Move two crews + slots | 8 | 2 | 0 | 1 | Yes | 3075 | 119.008 | 12.2583 | 12753 | 19073.6 | 0 | 10200 | 15531.5 | 28322.7 |
| 18 | Move two crews + slots + two doors | 10 | 2 | 0 | 1 |   | 2795 | 117.933 | 11.6417 | 11591.7 | 19073.6 | 0 | 10200 | 15531.5 | 27520.1 |
| 19 | Add a crew + slots | 8 | 0 | 1 | 1 | Yes | 1897.5 | 91.1667 | 4.7 | 7869.52 | 0 | 163488 | 10200 | 15531.5 | 11426.1 |
| 20 | Add a crew + slots + two doors | 10 | 0 | 1 | 1 |   | 1772.5 | 88.6917 | 4.7 | 7351.11 | 0 | 163488 | 10200 | 15531.5 | 10234.7 |
| 21 | Move one crew + add a crew + slots | 8 | 1 | 1 | 1 |   | 837.5 | 101.758 | 3.3167 | 3473.37 | 9536.8 | 163488 | 10200 | 15531.5 | 15885.2 |
| 22 | Move one crew + add a crew + slots + two doors | 10 | 1 | 1 | 1 |   | 682.5 | 101.875 | 3.3167 | 2830.54 | 9536.8 | 163488 | 10200 | 15531.5 | 15941.4 |
| 23 | Move two crews + add a crew + slots | 8 | 2 | 1 | 1 |   | 1085 | 111.867 | 7.8333 | 4499.83 | 19073.6 | 163488 | 10200 | 15531.5 | 22839.2 |
| 24 | Move two crews + add a crew + slots + two doors | 10 | 2 | 1 | 1 |   | 1040 | 111.142 | 7.7417 | 4313.2 | 19073.6 | 163488 | 10200 | 15531.5 | 22447.9 |
| Check: live replay against the stored line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line matching the switches |   |   | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Detention | Early overtime | 08:00 overtime |   |   |   |   |   |   |
| Live (Replay sheet) |   |   |   |   |   |   | 3487.5 | 107.808 | 4.3833 |   |   |   |   |   |   |
| Stored |   |   |   |   |   |   | 3487.5 | 107.808 | 4.3833 |   |   |   |   |   |   |
| Difference (zero when the unloading multiplier is 1.00) |   |   |   |   |   |   | 0 | 0 | 0 |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Agrees |   |   |   |   |   |   |   |   |
| Brown figures are stored results. Black figures are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One-time setup and training costs are shown in column V and are not in the yearly totals. They are too small to change the ranking. Door capital is in the yearly total as a level charge over 15 years at 8 percent. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Overtime: early crews are paid from 14:00 until the trailer in hand is finished; the 08:00 crews are paid from 16:30 until the last trailer on site is finished. Only the change from today is costed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The early-start premium is costed on all 2,080 paid hours. On 254 working days alone it would be about \$220 a year lower per crew. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: CR-26-04**

| CR-26-04: the request as submitted and as tested |   |   |   |
|---|---|---|---|
|   | As submitted | Replay result | Note |
| Detention now, per year | 224512 | 233711 | Request: three months times four (\$56,128 x 4). Replay: ledger on 254 receiving days. |
| Reduction in detention from two doors | 0.7 | 0.0464 | Request: engineering estimate, "has not been modeled" |
| Saving in detention per year | 157000 | 10845.2 |   |
| Less added running cost | 14200 | 14200 |   |
| Less change in overtime | 0 | -711.218 | Small fall in overtime |
| Net yearly gain (loss) before capital | 142800 | -2643.57 |   |
| Capital | 412500 | 412500 |   |
| Payback, years | 2.8887 | Never | Request states about 2.9 years |
| Capital charge per year at 8 percent over 15 years | 48192.2 | 48192.2 |   |
| Net yearly gain (loss) after capital charge | 94607.8 | -50835.8 |   |
| Present value over 15 years at 8 percent | 809794 | -435128 | Request figure shown for comparison |
| What two doors save in detention when added to other measures (before running cost and capital) |   |   |   |
| Other measures in place | Detention without doors | Detention with doors | Saving from doors |
| None | 233711 | 222866 | 10845.2 |
| Move one crew | 142273 | 134694 | 7579.21 |
| Move two crews | 87912.6 | 83039.5 | 4873.09 |
| Add a crew | 98322.3 | 77088.1 | 21234.2 |
| Move one crew + add a crew | 55708.7 | 41773.8 | 13935 |
| Move two crews + add a crew | 33137 | 19699.7 | 13437.3 |
| Slots | 34215.3 | 32701.5 | 1513.77 |
| Move one crew + slots | 14463.7 | 13551.3 | 912.408 |
| Move two crews + slots | 12753 | 11591.7 | 1161.25 |
| Add a crew + slots | 7869.52 | 7351.11 | 518.414 |
| Move one crew + add a crew + slots | 3473.37 | 2830.54 | 642.833 |
| Move two crews + add a crew + slots | 4499.83 | 4313.2 | 186.629 |
| Largest saving in any combination |   |   | 21234.2 |
| Yearly cost of the doors (running cost and capital charge) |   |   | 62392.2 |
| Facts stated in the request, checked against the dock log |   |   |   |
| Statement | Request | Dock log | Note |
| Trailers checked in before 10:00: average wait in yard (min) | 44 | 44.2725 | Confirmed |
| Share of them waiting more than 15 minutes | 0.6 | 0.5956 | Confirmed |

**Sheet: Time of day**

| Where trailers are at each quarter hour, average day, November to January |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Counted from the recorded times in the dock log. This sheet shows what happened; it does not depend on the switches. |   |   |   |   |   |   |   |
| Time | Minutes | In the yard | On a door, unloading not started | Being unloaded | On a door, unloaded, not yet gone | On a door, total | Crews on shift |
| 05:30 | 330 | 0.1311 | 0 | 0 | 0 | 0 | 3 |
| 05:45 | 345 | 0.4426 | 0.4098 | 0.3279 | 0 | 0.7377 | 3 |
| 06:00 | 360 | 0.6393 | 1.0328 | 1.4754 | 0 | 2.5082 | 3 |
| 06:15 | 375 | 0.623 | 1.8033 | 2.6066 | 0.0164 | 4.4262 | 3 |
| 06:30 | 390 | 1.0328 | 2.8689 | 2.6885 | 0.2951 | 5.8525 | 3 |
| 06:45 | 405 | 1.377 | 3.3279 | 2.5738 | 0.7213 | 6.623 | 3 |
| 07:00 | 420 | 1.8852 | 3.8197 | 2.6066 | 0.623 | 7.0492 | 3 |
| 07:15 | 435 | 2.4098 | 4.2295 | 2.8852 | 0.3115 | 7.4262 | 3 |
| 07:30 | 450 | 3.7377 | 4.3279 | 2.7869 | 0.5246 | 7.6393 | 3 |
| 07:45 | 465 | 4.6885 | 4.541 | 2.7213 | 0.541 | 7.8033 | 3 |
| 08:00 | 480 | 5.6885 | 1.5574 | 5.7377 | 0.6885 | 7.9836 | 6 |
| 08:15 | 495 | 6.2459 | 1.7705 | 5.7213 | 0.5574 | 8.0492 | 6 |
| 08:30 | 510 | 6.8852 | 1.623 | 5.5902 | 0.8033 | 8.0164 | 6 |
| 08:45 | 525 | 7.0984 | 1.459 | 5.1803 | 1.2787 | 7.918 | 6 |
| 09:00 | 540 | 6.377 | 1.4262 | 5.2295 | 1.3934 | 8.0492 | 6 |
| 09:15 | 555 | 5.7705 | 1.5574 | 5.4426 | 0.9672 | 7.9672 | 6 |
| 09:30 | 570 | 5.623 | 1.4754 | 5.4918 | 0.8852 | 7.8525 | 6 |
| 09:45 | 585 | 5 | 1.2459 | 5.0656 | 1.5082 | 7.8197 | 6 |
| 10:00 | 600 | 4.0492 | 1.5082 | 5.3279 | 0.918 | 7.7541 | 6 |
| 10:15 | 615 | 3.4426 | 1.4426 | 5.3115 | 0.9672 | 7.7213 | 6 |
| 10:30 | 630 | 3.2131 | 1.2459 | 5.1639 | 1.082 | 7.4918 | 6 |
| 10:45 | 645 | 2.5738 | 1.1803 | 4.918 | 1.0984 | 7.1967 | 6 |
| 11:00 | 660 | 1.8525 | 1.1475 | 4.7213 | 1.0656 | 6.9344 | 6 |
| 11:15 | 675 | 1.4918 | 1.1148 | 4.4754 | 0.9344 | 6.5246 | 6 |
| 11:30 | 690 | 1.1311 | 0.8361 | 4.2623 | 1.0328 | 6.1311 | 6 |
| 11:45 | 705 | 0.7213 | 0.7377 | 4.0656 | 0.9508 | 5.7541 | 6 |
| 12:00 | 720 | 0.7049 | 0.6885 | 3.7705 | 0.8525 | 5.3115 | 6 |
| 12:15 | 735 | 0.5082 | 0.541 | 3.6721 | 0.8689 | 5.082 | 6 |
| 12:30 | 750 | 0.4426 | 0.6393 | 3.5246 | 0.6557 | 4.8197 | 6 |
| 12:45 | 765 | 0.3607 | 0.4098 | 3.5738 | 0.5902 | 4.5738 | 6 |
| 13:00 | 780 | 0.3279 | 0.2131 | 3.3115 | 0.6393 | 4.1639 | 6 |
| 13:15 | 795 | 0.2787 | 0.1803 | 3 | 0.6557 | 3.8361 | 6 |
| 13:30 | 810 | 0.2459 | 0.2787 | 2.6557 | 0.6393 | 3.5738 | 6 |
| 13:45 | 825 | 0.1639 | 0.2131 | 2.5902 | 0.541 | 3.3443 | 6 |
| 14:00 | 840 | 0.1639 | 0.1639 | 2.3279 | 0.5574 | 3.0492 | 3 |
| 14:15 | 855 | 0.0164 | 0.1967 | 2.1475 | 0.4098 | 2.7541 | 3 |
| 14:30 | 870 | 0.0492 | 0.1148 | 1.6885 | 0.6066 | 2.4098 | 3 |
| 14:45 | 885 | 0.0656 | 0.1803 | 1.3443 | 0.4262 | 1.9508 | 3 |
| 15:00 | 900 | 0.0492 | 0.082 | 1.1639 | 0.3279 | 1.5738 | 3 |
| 15:15 | 915 | 0.0328 | 0.1148 | 0.9016 | 0.3115 | 1.3279 | 3 |
| 15:30 | 930 | 0 | 0.0492 | 0.6721 | 0.2623 | 0.9836 | 3 |
| 15:45 | 945 | 0 | 0.0328 | 0.4098 | 0.2951 | 0.7377 | 3 |
| 16:00 | 960 | 0 | 0 | 0.2295 | 0.1148 | 0.3443 | 3 |
| 16:15 | 975 | 0 | 0 | 0.1311 | 0.0656 | 0.1967 | 3 |
| 16:30 | 990 | 0 | 0.0164 | 0.082 | 0.0492 | 0.1475 | 3 |
| Work in hand at 08:00, average day |   |   |   |   |   |   |   |
| Trailers checked in by 08:00 |   |   |   |   |   |   | 17.7049 |
| Trailers unloaded by 08:00 |   |   |   |   |   |   | 4.7213 |
| Early trailers (booked before 09:00): share from the five accounts |   |   |   |   |   |   | 0.2798 |
| Early unloading time: share from the five accounts |   |   |   |   |   |   | 0.3607 |

**Sheet: Sensitivity**

| How the leading options hold up if conditions differ |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stored results, three months. The compliance and volume cases (averages of 20 random draws) and the rotation case were run outside this workbook with the same rules. The others can be reproduced with the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Today: detention, 61 days | Today: early overtime hours | Today: 08:00 overtime hours | Slots only: detention, 61 days | Slots only: early overtime hours | Slots only: 08:00 overtime hours | Move one crew + slots: detention, 61 days | Move one crew + slots: early overtime hours | Move one crew + slots: 08:00 overtime hours | Move two crews + slots: detention, 61 days | Move two crews + slots: early overtime hours | Move two crews + slots: 08:00 overtime hours |
| Conditions as in November to January | 56352.5 | 64.7417 | 7.5 | 8250 | 81.8833 | 8.425 | 3487.5 | 107.808 | 4.3833 | 3075 | 119.008 | 12.2583 |
| No slots in force (module late or not enforced) | 56352.5 | 64.7417 | 7.5 | 56352.5 | 64.7417 | 7.5 | 34305 | 80.0417 | 2.85 | 21197.5 | 86.025 | 4.5667 |
| One trailer in five fails to move | 56352.5 | 64.7417 | 7.5 | 12874.5 | 74.0796 | 7.7213 | 5468 | 93.9421 | 5.4225 | 3294 | 104.433 | 10.0296 |
| Unloading 5 percent slower | 71777.5 | 79.6267 | 9.615 | 12590 | 91.4275 | 11.43 | 6595 | 110.969 | 10.345 | 6800 | 127.846 | 20.5633 |
| Volume 5 percent higher | 73187.5 | 73.0146 | 7.7125 | 12508.4 | 83.9179 | 11.1975 | 5998.25 | 109.943 | 9.4083 | 5838 | 125.348 | 18.5525 |
| Volume 10 percent higher | 93050 | 78.0383 | 10.8613 | 17014.5 | 90.2654 | 14.5163 | 8871.12 | 115.645 | 14.8783 | 8769.5 | 135.607 | 24.495 |
| All moved trailers given 10:00 | 56352.5 | 64.7417 | 7.5 | 15945 | 72.3167 | 7.65 | 10040 | 86.35 | 3.1333 | 8590 | 92.725 | 7.0583 |
| Moved trailers dealt to slots in rotation | 56352.5 | 64.7417 | 7.5 | 8662.5 | 82.5583 | 8.925 | 3802.5 | 100.667 | 4.6667 | 4380 | 118.567 | 17.575 |
| Per year | Today: detention | Slots only: detention | Move one crew + slots: detention | Move two crews + slots: detention | Today: total yearly cost | Slots only: total yearly cost | Move one crew + slots: total yearly cost | Move two crews + slots: total yearly cost | Gain from adding the crew move to slots |   |   |   |
| Conditions as in November to January | 233711 | 34215.3 | 14463.7 | 12753 | 233711 | 68626.1 | 69022.7 | 85880.7 | -396.631 |   |   |   |
| No slots in force (module late or not enforced) | 233711 | 233711 | 142273 | 87912.6 | 233711 | 233711 | 157026 | 115876 | 76685.5 |   |   |   |
| One trailer in five fails to move | 233711 | 53394.5 | 22677.5 | 13661.2 | 233711 | 83723.4 | 71041.9 | 78742.4 | 12681.5 |   |   |   |
| Unloading 5 percent slower | 297683 | 52214.6 | 27351.5 | 28201.7 | 305827 | 92609 | 86188.1 | 109423 | 6420.88 |   |   |   |
| Volume 5 percent higher | 303531 | 51876.1 | 24876.6 | 24212 | 307612 | 88548 | 82786.1 | 103301 | 5761.86 |   |   |   |
| Volume 10 percent higher | 385907 | 70564.4 | 36791.3 | 36369.8 | 393862 | 111826 | 99974.4 | 123145 | 11851.7 |   |   |   |
| All moved trailers given 10:00 | 233711 | 66128.8 | 41639 | 35625.4 | 233711 | 95576.1 | 85290.4 | 93696.9 | 10285.7 |   |   |   |
| Moved trailers dealt to slots in rotation | 233711 | 35926.1 | 15770.1 | 18165.2 | 233711 | 70892.9 | 67022.3 | 93538.3 | 3870.63 |   |   |   |
| Handling credits are held at the base number of trailers moved in every case. With no slots in force the module fee and credits are left out. Overtime is costed as the change from today's hours in the base case. |   |   |   |   |   |   |   |   |   |   |   |   |
| Other checks on the recommended option |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Low | Middle | High |   |   |   |   |   |   |   |   |   |
| Detention per year, 200 replays with random lags instead of averages (5th, mean, 95th) | 13583 | 14542 | 15730 |   |   |   |   |   |   |   |   |   |
| Detention in a 254-day year, days drawn at random (10th, 50th, 90th) | 9425 | 14071 | 19956 |   |   |   |   |   |   |   |   |   |
| Detention in any four weeks, days drawn at random (mean, 90th, 95th) | 1147 | 1852 | 2115 |   |   |   |   |   |   |   |   |   |
| Possible overtime saving, not counted in any option |   |   |   |   |   |   |   |   |   |   |   |   |
| Early-crew overtime, hours in 61 days, if idle 08:00 crews take the next trailer first from 13:00 | 76.092 |   |   |   |   |   |   |   |   |   |   |   |
| Saving per year against the recommended option | 15267.7 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Finance 2026**

| Detention expense to carry |   |   |   |   |
|---|---|---|---|---|
| A full year with the recommended measures in place |   |   |   |   |
| Detention per year, replay | 14463.7 |   |   | Options sheet |
| Figure to carry, rounded up to the next \$1,000 | 15000 |   |   |   |
| Per month | 1250 |   |   |   |
| Reasonable range, low | 10000 |   |   | Sensitivity row 30, rounded to \$10,000 |
| Reasonable range, high | 20000 |   |   | Sensitivity row 30 |
| Calendar 2026, phasing in |   |   |   |   |
| Period | Receiving days | Detention per day | Detention | Basis |
| January (actual) | 20 | 1013.75 | 20275 | Ledger |
| February 2 to March 13, as today | 30 | 920.123 | 27603.7 | Weekdays; no holidays assumed before April 6 |
| March 16 to April 3, one crew moved | 15 | 560.132 | 8401.97 | Crew starts Monday, March 16 |
| April 6 to December 31, all measures | 188 | 56.9439 | 10705.4 | Balance of the 254 days, less one day lost to snow on January 26 |
| Calendar 2026 | 253 |   | 66986.1 |   |
| Cost of the recommended measures |   |   |   |   |
| Item | Full year |   |   | Where it falls |
| Early-start premium, one crew | 9536.8 |   |   | Receiving wages |
| Added overtime | 19290.7 |   |   | Receiving wages |
| Slot-limit module, \$850 a month | 10200 |   |   | WMS vendor |
| Handling credits, \$10 a trailer | 15531.5 |   |   | Credits to five accounts |
| Yearly cost of the measures | 54558.9 |   |   |   |
| Setup of the slot-limit module, one time | 6500 |   |   |   |
| Fall in detention | 219247 |   |   |   |
| Net saving per year | 164689 |   |   |   |
| Net saving in the first full year, after setup | 158189 |   |   |   |
| Cost of delay |   |   |   |   |
| Extra detention for each week slots start late (one crew moved) | 2515.94 |   |   |   |
| Extra detention for each week nothing changes | 4315.9 |   |   |   |
| Weekly detention expected once in place | 284.719 |   |   |   |
| Yearly cost of fallback: two crews moved, no slots | 115876 |   |   |   |

**Sheet: Reconciliation**

| Dock log against the general ledger |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Detention is worked out from each trailer's recorded times under Schedule T-7 and compared with carrier statements and GL 5420. |   |   |   |   |   |   |   |
| Month | From dock log | Credits on statements | Log less credits | Ledger, GL 5420 | Difference | Trailers charged, log | Trailers billed, statements |
| 2025-11-01 | 15467.5 | -80 | 15387.5 | 15387.5 | 0 | 240 | 240 |
| 2025-12-01 | 20600 | -135 | 20465 | 20465 | 0 | 299 | 299 |
| 2026-01-01 | 20360 | -85 | 20275 | 20275 | 0 | 262 | 262 |
| Total | 56427.5 | -300 | 56127.5 | 56127.5 | 0 | 801 | 801 |
| By carrier, before credits |   |   |   |   |   |   |   |
| Carrier | From dock log | Statements | Difference |   |   |   |   |
| TWR | 10665 | 10665 | 0 |   |   |   |   |
| PVT | 5600 | 5600 | 0 |   |   |   |   |
| QFL | 6300 | 6300 | 0 |   |   |   |   |
| MBT | 4865 | 4865 | 0 |   |   |   |   |
| GLX | 6290 | 6290 | 0 |   |   |   |   |
| ACU | 3605 | 3605 | 0 |   |   |   |   |
| KRL | 5000 | 5000 | 0 |   |   |   |   |
| BHD | 7552.5 | 7552.5 | 0 |   |   |   |   |
| OCH | 6550 | 6550 | 0 |   |   |   |   |
| Replay of today's arrangement against the record |   |   |   |   |   |   |   |
| Measure, 61 days | Recorded | Replay | Difference |   |   |   |   |
| Detention before credits | 56427.5 | 56352.5 | -0.0013 |   |   |   |   |
| Trailers charged | 801 | 794 | -0.0087 |   |   |   |   |
| Average gate in to gate out (min) | 130.887 | 130.66 | -0.0017 |   |   |   |   |
| Average wait in yard (min) | 37.2771 | 37.25 | -0.0007 |   |   |   |   |
| Early-crew overtime hours | 64.7 | 64.74 | 0.0006 |   |   |   |   |
| Overtime hours in B29 are read from the log: the time each 05:30 crew finished its last trailer, less 14:00. Payroll records were not supplied and should confirm them. |   |   |   |   |   |   |   |

**Sheet: Causes**

| Why the charges rose: monthly record, January 2025 to January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: GL5420\_Detention\_and\_Receiving\_KPIs.xlsx, sheet Monthly. Columns B to H are as supplied; I to N are calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Receiving days | Trailers received | of which floor-loaded | Booked before 09:00 | Gate in to gate out (min) | Pallets | Detention, GL 5420 | Trailers per day | Booked before 09:00 per day | Share before 09:00 | Share floor-loaded | Pallets per palletized trailer | Detention per day |
| 2025-01-01 | 22 | 711 | 130 | 323 | 95.1 | 12100 | 2560 | 32.3182 | 14.6818 | 0.4543 | 0.1828 | 20.8262 | 116.364 |
| 2025-02-01 | 20 | 656 | 108 | 272 | 90 | 11317 | 845 | 32.8 | 13.6 | 0.4146 | 0.1646 | 20.6515 | 42.25 |
| 2025-03-01 | 21 | 721 | 142 | 326 | 102.8 | 11844 | 4492.5 | 34.3333 | 15.5238 | 0.4521 | 0.1969 | 20.456 | 213.929 |
| 2025-04-01 | 22 | 731 | 127 | 312 | 94.6 | 12575 | 1957.5 | 33.2273 | 14.1818 | 0.4268 | 0.1737 | 20.8195 | 88.9773 |
| 2025-05-01 | 21 | 703 | 139 | 299 | 95.1 | 11759 | 1820 | 33.4762 | 14.2381 | 0.4253 | 0.1977 | 20.8493 | 86.6667 |
| 2025-06-01 | 20 | 686 | 118 | 282 | 97.2 | 11650 | 2985 | 34.3 | 14.1 | 0.4111 | 0.172 | 20.5106 | 149.25 |
| 2025-07-01 | 22 | 719 | 123 | 310 | 95.3 | 12369 | 2965 | 32.6818 | 14.0909 | 0.4312 | 0.1711 | 20.7534 | 134.773 |
| 2025-08-01 | 21 | 677 | 144 | 276 | 98.6 | 11042 | 2067.5 | 32.2381 | 13.1429 | 0.4077 | 0.2127 | 20.7167 | 98.4524 |
| 2025-09-01 | 21 | 715 | 148 | 308 | 100.7 | 11712 | 3315 | 34.0476 | 14.6667 | 0.4308 | 0.207 | 20.6561 | 157.857 |
| 2025-10-01 | 23 | 798 | 159 | 476 | 123.1 | 13335 | 16760 | 34.6957 | 20.6957 | 0.5965 | 0.1992 | 20.8685 | 728.696 |
| 2025-11-01 | 19 | 668 | 128 | 412 | 129.1 | 11014 | 15387.5 | 35.1579 | 21.6842 | 0.6168 | 0.1916 | 20.3963 | 809.868 |
| 2025-12-01 | 22 | 784 | 145 | 474 | 130 | 13165 | 20465 | 35.6364 | 21.5455 | 0.6046 | 0.1849 | 20.6025 | 930.227 |
| 2026-01-01 | 20 | 695 | 131 | 447 | 133.6 | 11753 | 20275 | 34.75 | 22.35 | 0.6432 | 0.1885 | 20.8387 | 1013.75 |
| January to September 2025 | 190 | 6319 | 1179 | 2708 | 96.6506 | 106368 | 23007.5 | 33.2579 | 14.2526 | 0.4285 | 0.1866 | 20.6942 | 121.092 |
| October 2025 to January 2026 | 84 | 2945 | 563 | 1809 | 128.776 | 49267 | 72887.5 | 35.0595 | 21.5357 | 0.6143 | 0.1912 | 20.683 | 867.708 |
| November 2025 to January 2026 | 61 | 2147 | 404 | 1333 | 130.885 | 35932 | 56127.5 | 35.1967 | 21.8525 | 0.6209 | 0.1882 | 20.615 | 920.123 |
| Change, first line to third |   |   |   |   | 0.3542 |   |   | 0.0583 | 0.5332 | 0.1923 | 0.0016 | -0.0038 | 6.5985 |
| (K22 and L22 are changes in percentage points.) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average detention per month |   |   |   |   |   |   |   |   |   |   |   |   |   |
| January to September 2025 | 2556.39 |   |   |   |   |   |   |   |   |   |   |   |   |
| October 2025 to January 2026 | 18221.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| Test of the cause: the November to January days replayed with the old booking pattern |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Detention per day | Gate in to gate out (min) | Basis |   |   |   |   |   |   |   |   |   |   |
| As booked, November to January | 923.81 | 130.7 | One replay |   |   |   |   |   |   |   |   |   |   |
| Trailer volume cut to the January to September level | 690.75 | 124.2 | Average of 40 replays |   |   |   |   |   |   |   |   |   |   |
| Share before 09:00 cut to the January to September level | 204.13 | 102.1 | Average of 40 replays |   |   |   |   |   |   |   |   |   |   |
| Both | 136.33 | 98.4 | Average of 40 replays |   |   |   |   |   |   |   |   |   |   |
| Recorded, January to September 2025 | 121.092 | 96.6506 | Columns F and N above |   |   |   |   |   |   |   |   |   |   |
| Share of the rise removed by restoring the old share before 09:00 | 0.9139 |   | Lines 1 and 3 against lines 1 and 4 |   |   |   |   |   |   |   |   |   |   |
| Brown figures were produced outside this workbook with the same rules as the Replay sheet. Early bookings were drawn at random and given a time drawn from the bookings at 09:00 or later. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dock log**

| Dock log RCV-114, November 3, 2025 to January 30, 2026, with detention worked out trailer by trailer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to S as supplied. Columns T onward are calculated. Times in columns T to Y, AG and AH are minutes after midnight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt No. | Date | Acct | Account Name | SCAC | Trailer No. | Load Type | Appt | Gate In | On Door | Door | Crew Line | Unload Start | Unload End | Gate Out | Plts |
| 418208 | 2025-11-03 | 1170 | Essex Tern Frozen Foods | PVT | P1143 | PAL | 06:00 | 05:49 | 05:53 | 3 | 1 | 05:58 | 06:36 | 06:52 | 17 |
| 418209 | 2025-11-03 | 1127 | Pelham &amp; Roy Provisions | QFL | Q1118 | PAL | 06:00 | 05:52 | 05:58 | 1 | 2 | 06:06 | 06:36 | 06:45 | 11 |
| 418210 | 2025-11-03 | 1104 | Gannet Ledge Seafoods | OCH | OCHU 205843 | FLR | 06:00 | 05:57 | 06:02 | 2 | 3 | 06:08 | 08:02 | 08:18 |   |
| 418212 | 2025-11-03 | 1176 | Three Rivers Produce Freezers | GLX | GX5323 | PAL | 06:00 | 06:02 | 06:08 | 8 | 2 | 06:43 | 07:47 | 08:02 | 30 |
| 418213 | 2025-11-03 | 1158 | Nordhavn Seafood USA | QFL | Q1158 | PAL | 06:00 | 06:03 | 06:08 | 6 | 1 | 06:44 | 07:48 | 07:59 | 28 |
| 418214 | 2025-11-03 | 1140 | Saltonstall Street Foods | GLX | GX5354 | PAL | 06:30 | 06:09 | 06:15 | 5 | 2 | 07:51 | 08:52 | 09:08 | 24 |
| 418215 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | QFL | Q1151 | PAL | 06:00 | 06:11 | 06:14 | 4 | 1 | 07:54 | 08:30 | 08:46 | 19 |
| 418216 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | PVT | P1101 | PAL | 06:30 | 06:21 | 06:26 | 7 | 4 | 08:00 | 08:46 | 09:01 | 20 |
| 418219 | 2025-11-03 | 1158 | Nordhavn Seafood USA | BHD | BHDU 359559 | FLR | 06:30 | 06:26 | 06:50 | 1 | 5 | 08:00 | 09:56 | 10:11 |   |
| 418220 | 2025-11-03 | 1158 | Nordhavn Seafood USA | BHD | BHDU 310572 | FLR | 06:30 | 06:43 | 06:50 | 3 | 6 | 08:00 | 09:18 | 09:31 |   |
| 418223 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | KRL | K1174 | PAL | 07:00 | 06:51 | 07:56 | 6 | 3 | 08:08 | 09:12 | 09:24 | 29 |
| 418224 | 2025-11-03 | 1127 | Pelham &amp; Roy Provisions | TWR | TW5328 | PAL | 07:00 | 06:58 | 07:58 | 8 | 1 | 08:33 | 09:25 | 09:38 | 24 |
| 418225 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | KRL | K1179 | PAL | 07:30 | 07:03 | 08:12 | 2 | 4 | 08:51 | 09:32 | 09:42 | 16 |
| 418226 | 2025-11-03 | 1151 | Corrib Bay Importers | TWR | TW5350 | PAL | 07:30 | 07:09 | 08:44 | 4 | 2 | 08:56 | 09:34 | 09:43 | 17 |
| 418227 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | PVT | P1127 | PAL | 07:30 | 07:10 | 08:58 | 7 | 3 | 09:19 | 10:02 | 10:18 | 16 |
| 418228 | 2025-11-03 | 1140 | Saltonstall Street Foods | TWR | TW5302 | PAL | 07:30 | 07:15 | 09:01 | 5 | 6 | 09:26 | 09:55 | 10:05 | 10 |
| 418229 | 2025-11-03 | 1163 | Lowell Canal Bakery Group | QFL | Q1180 | PAL | 07:30 | 07:21 | 09:21 | 6 | 1 | 09:29 | 09:55 | 10:08 | 8 |
| 418232 | 2025-11-03 | 1127 | Pelham &amp; Roy Provisions | KRL | K1162 | PAL | 07:30 | 07:31 | 09:26 | 3 | 4 | 09:37 | 10:20 | 10:34 | 17 |
| 418233 | 2025-11-03 | 1127 | Pelham &amp; Roy Provisions | KRL | K1150 | PAL | 07:30 | 07:34 | 09:38 | 8 | 2 | 09:44 | 10:18 | 10:34 | 14 |
| 418234 | 2025-11-03 | 1127 | Pelham &amp; Roy Provisions | GLX | GX5340 | PAL | 08:00 | 07:48 | 09:42 | 2 | 6 | 09:58 | 10:50 | 11:01 | 28 |
| 418237 | 2025-11-03 | 1104 | Gannet Ledge Seafoods | PVT | P1132 | PAL | 08:30 | 07:53 | 09:46 | 4 | 5 | 10:00 | 10:46 | 10:59 | 21 |
| 418238 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | MBT | M1171 | PAL | 08:00 | 07:56 | 10:05 | 5 | 1 | 10:11 | 10:53 | 11:04 | 20 |
| 418240 | 2025-11-03 | 1151 | Corrib Bay Importers | BHD | BHDU 453077 | FLR | 07:00 | 08:01 | 10:05 | 6 | 3 | 10:13 | 12:12 | 12:28 |   |
| 418242 | 2025-11-03 | 1158 | Nordhavn Seafood USA | BHD | BHDU 224952 | FLR | 08:00 | 08:06 | 10:08 | 1 | 2 | 10:24 | 12:11 | 12:27 |   |
| 418243 | 2025-11-03 | 1189 | Dorchester Bay Institutional | ACU | A1166 | PAL | 08:00 | 08:10 | 10:15 | 7 | 4 | 10:28 | 11:06 | 11:22 | 21 |
| 418244 | 2025-11-03 | 1158 | Nordhavn Seafood USA | OCH | OCHU 405416 | FLR | 08:30 | 08:13 | 10:27 | 8 | 5 | 10:52 | 13:08 | 13:18 |   |
| 418247 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | MBT | M1163 | PAL | 07:30 | 08:24 | 10:34 | 3 | 6 | 10:55 | 11:33 | 11:47 | 18 |
| 418248 | 2025-11-03 | 1151 | Corrib Bay Importers | OCH | OCHU 236158 | FLR | 08:30 | 08:37 | 10:55 | 4 | 1 | 11:01 | 13:08 | 13:18 |   |
| 418250 | 2025-11-03 | 1189 | Dorchester Bay Institutional | KRL | K1172 | PAL | 09:00 | 08:55 | 11:01 | 2 | 4 | 11:14 | 12:05 | 12:16 | 21 |
| 418253 | 2025-11-03 | 1104 | Gannet Ledge Seafoods | MBT | M1179 | PAL | 11:00 | 11:17 | 11:21 | 5 | 6 | 11:39 | 12:42 | 12:51 | 29 |
| 418254 | 2025-11-03 | 1163 | Lowell Canal Bakery Group | PVT | P1127 | PAL | 11:30 | 11:24 | 11:31 | 7 | 4 | 12:11 | 12:53 | 13:06 | 16 |
| 418255 | 2025-11-03 | 1189 | Dorchester Bay Institutional | KRL | K1135 | PAL | 11:30 | 11:34 | 11:45 | 3 | 3 | 12:15 | 13:11 | 13:24 | 26 |
| 418256 | 2025-11-03 | 1158 | Nordhavn Seafood USA | BHD | BHDU 231796 | FLR | 12:30 | 12:02 | 12:19 | 2 | 2 | 12:25 | 14:45 | 14:54 |   |
| 418257 | 2025-11-03 | 1151 | Corrib Bay Importers | GLX | GX5348 | PAL | 12:30 | 12:27 | 12:33 | 1 | 6 | 12:47 | 13:37 | 13:52 | 23 |
| 418258 | 2025-11-03 | 1151 | Corrib Bay Importers | PVT | P1112 | PAL | 13:00 | 12:30 | 12:34 | 6 | 4 | 12:58 | 13:55 | 14:10 | 25 |
| 418260 | 2025-11-03 | 1182 | Atlantic Crest Trading | KRL | K1143 | PAL | 12:30 | 12:30 | 12:57 | 5 | 1 | 13:11 | 13:56 | 14:09 | 22 |
| 418263 | 2025-11-03 | 1112 | Marblehead Neck Fish Co. | ACU | A1175 | PAL | 15:00 | 15:01 | 15:08 | 3 | 4 | 15:14 | 15:51 | 15:59 | 19 |
| 418266 | 2025-11-04 | 1104 | Gannet Ledge Seafoods | ACU | A1105 | PAL | 06:00 | 05:46 | 05:50 | 5 | 1 | 05:59 | 06:51 | 07:01 | 21 |
| 418268 | 2025-11-04 | 1182 | Atlantic Crest Trading | OCH | OCHU 387518 | FLR | 06:00 | 05:57 | 06:01 | 2 | 2 | 06:10 | 08:17 | 08:29 |   |
| 418269 | 2025-11-04 | 1104 | Gannet Ledge Seafoods | PVT | P1103 | PAL | 06:00 | 06:01 | 06:08 | 4 | 3 | 06:17 | 07:05 | 07:15 | 21 |
| 418270 | 2025-11-04 | 1170 | Essex Tern Frozen Foods | KRL | K1162 | PAL | 06:00 | 06:03 | 06:08 | 3 | 1 | 06:58 | 07:46 | 07:57 | 18 |
| 418271 | 2025-11-04 | 1151 | Corrib Bay Importers | GLX | GX5341 | PAL | 06:00 | 06:08 | 06:11 | 1 | 3 | 07:09 | 07:55 | 08:11 | 16 |
| 418272 | 2025-11-04 | 1104 | Gannet Ledge Seafoods | MBT | M1110 | PAL | 06:30 | 06:13 | 06:19 | 6 | 1 | 07:53 | 08:42 | 08:58 | 25 |
| 418273 | 2025-11-04 | 1135 | Brightwater Meal Kits | QFL | Q1106 | PAL | 06:30 | 06:35 | 06:42 | 7 | 3 | 07:58 | 08:46 | 09:02 | 21 |
| 418274 | 2025-11-04 | 1127 | Pelham &amp; Roy Provisions | TWR | TW5344 | PAL | 06:30 | 06:36 | 06:40 | 8 | 4 | 08:00 | 08:34 | 08:42 | 16 |
| 418276 | 2025-11-04 | 1140 | Saltonstall Street Foods | GLX | GX5310 | PAL | 06:30 | 06:42 | 07:04 | 5 | 5 | 08:00 | 08:50 | 09:05 | 24 |
| 418278 | 2025-11-04 | 1104 | Gannet Ledge Seafoods | MBT | M1104 | PAL | 07:00 | 06:52 | 07:15 | 4 | 6 | 08:00 | 08:48 | 08:57 | 22 |
| 418281 | 2025-11-04 | 1182 | Atlantic Crest Trading | OCH | OCHU 207719 | FLR | 07:00 | 06:56 | 07:55 | 3 | 2 | 08:21 | 09:54 | 10:05 |   |
| 418283 | 2025-11-04 | 1127 | Pelham &amp; Roy Provisions | QFL | Q1149 | PAL | 07:00 | 06:57 | 08:04 | 1 | 4 | 08:37 | 09:29 | 09:38 | 24 |
| 418286 | 2025-11-04 | 1104 | Gannet Ledge Seafoods | KRL | K1110 | PAL | 07:00 | 07:01 | 08:26 | 2 | 1 | 08:46 | 09:43 | 09:59 | 25 |
| 418287 | 2025-11-04 | 1158 | Nordhavn Seafood USA | BHD | BHDU 334948 | FLR | 08:00 | 07:17 | 08:45 | 8 | 3 | 08:53 | 10:45 | 10:56 |   |
| 418288 | 2025-11-04 | 1189 | Dorchester Bay Institutional | MBT | M1150 | PAL | 07:30 | 07:18 | 08:51 | 6 | 5 | 08:58 | 09:27 | 09:40 | 15 |
| 418291 | 2025-11-04 | 1127 | Pelham &amp; Roy Provisions | QFL | Q1159 | PAL | 07:30 | 07:25 | 08:56 | 4 | 6 | 09:00 | 09:47 | 10:02 | 16 |
| 418294 | 2025-11-04 | 1140 | Saltonstall Street Foods | TWR | TW5311 | PAL | 08:00 | 07:38 | 08:56 | 7 | 5 | 09:31 | 10:11 | 10:22 | 15 |
| 418297 | 2025-11-04 | 1127 | Pelham &amp; Roy Provisions | QFL | Q1104 | PAL | 08:00 | 07:50 | 09:05 | 5 | 4 | 09:36 | 10:27 | 10:39 | 25 |
| 418298 | 2025-11-04 | 1140 | Saltonstall Street Foods | KRL | K1162 | PAL | 08:00 | 07:53 | 09:39 | 1 | 1 | 09:49 | 10:30 | 10:42 | 23 |
| 418300 | 2025-11-04 | 1163 | Lowell Canal Bakery Group | MBT | M1179 | PAL | 09:00 | 08:32 | 09:41 | 6 | 6 | 09:54 | 10:51 | 11:01 | 24 |

… (2,109 more rows and more columns in the original file)

**Sheet: Slots**

| New appointment for each trailer that moves |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per received trailer from the five accounts booked before 09:00. Each goes to the slot between 10:00 and 13:00 with the fewest bookings that day; ties go to the earlier slot. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Slot (min): | 600 | 630 | 660 | 690 | 720 | 750 | 780 |   |   |
| Receipt No. | Date | Old appt (min) | Account | Bookings in slot 1 | Bookings in slot 2 | Bookings in slot 3 | Bookings in slot 4 | Bookings in slot 5 | Bookings in slot 6 | Bookings in slot 7 | New appt (min) | New appt |
| 418208 | 2025-11-03 | 360 | 1170 | 0 | 0 | 1 | 2 | 0 | 3 | 1 | 600 | 10:00 |
| 418213 | 2025-11-03 | 360 | 1158 | 1 | 0 | 1 | 2 | 0 | 3 | 1 | 630 | 10:30 |
| 418219 | 2025-11-03 | 390 | 1158 | 1 | 1 | 1 | 2 | 0 | 3 | 1 | 720 | 12:00 |
| 418220 | 2025-11-03 | 390 | 1158 | 1 | 1 | 1 | 2 | 1 | 3 | 1 | 600 | 10:00 |
| 418240 | 2025-11-03 | 420 | 1151 | 2 | 1 | 1 | 2 | 1 | 3 | 1 | 630 | 10:30 |
| 418226 | 2025-11-03 | 450 | 1151 | 2 | 2 | 1 | 2 | 1 | 3 | 1 | 660 | 11:00 |
| 418229 | 2025-11-03 | 450 | 1163 | 2 | 2 | 2 | 2 | 1 | 3 | 1 | 720 | 12:00 |
| 418242 | 2025-11-03 | 480 | 1158 | 2 | 2 | 2 | 2 | 2 | 3 | 1 | 780 | 13:00 |
| 418244 | 2025-11-03 | 510 | 1158 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 600 | 10:00 |
| 418248 | 2025-11-03 | 510 | 1151 | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 630 | 10:30 |
| 418268 | 2025-11-04 | 360 | 1182 | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 750 | 12:30 |
| 418270 | 2025-11-04 | 360 | 1170 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 600 | 10:00 |
| 418271 | 2025-11-04 | 360 | 1151 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 660 | 11:00 |
| 418281 | 2025-11-04 | 420 | 1182 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 690 | 11:30 |
| 418287 | 2025-11-04 | 480 | 1158 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 720 | 12:00 |
| 418308 | 2025-11-04 | 510 | 1151 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 750 | 12:30 |
| 418332 | 2025-11-05 | 360 | 1163 | 0 | 2 | 1 | 2 | 1 | 1 | 0 | 600 | 10:00 |
| 418335 | 2025-11-05 | 360 | 1163 | 1 | 2 | 1 | 2 | 1 | 1 | 0 | 780 | 13:00 |
| 418339 | 2025-11-05 | 360 | 1151 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 600 | 10:00 |
| 418344 | 2025-11-05 | 390 | 1158 | 2 | 2 | 1 | 2 | 1 | 1 | 1 | 660 | 11:00 |
| 418348 | 2025-11-05 | 420 | 1158 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 720 | 12:00 |
| 418346 | 2025-11-05 | 450 | 1158 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 750 | 12:30 |
| 418354 | 2025-11-05 | 480 | 1151 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 780 | 13:00 |
| 418380 | 2025-11-06 | 360 | 1151 | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 600 | 10:00 |
| 418392 | 2025-11-06 | 360 | 1170 | 1 | 1 | 2 | 1 | 0 | 0 | 1 | 720 | 12:00 |
| 418401 | 2025-11-06 | 390 | 1151 | 1 | 1 | 2 | 1 | 1 | 0 | 1 | 750 | 12:30 |
| 418412 | 2025-11-06 | 390 | 1158 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 600 | 10:00 |
| 418413 | 2025-11-06 | 480 | 1163 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 630 | 10:30 |
| 418415 | 2025-11-06 | 480 | 1158 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 690 | 11:30 |
| 418411 | 2025-11-06 | 510 | 1158 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 720 | 12:00 |
| 418459 | 2025-11-07 | 420 | 1151 | 1 | 0 | 2 | 0 | 0 | 5 | 1 | 630 | 10:30 |
| 418460 | 2025-11-07 | 420 | 1158 | 1 | 1 | 2 | 0 | 0 | 5 | 1 | 690 | 11:30 |
| 418505 | 2025-11-10 | 390 | 1158 | 1 | 4 | 0 | 1 | 0 | 1 | 2 | 660 | 11:00 |
| 418508 | 2025-11-10 | 390 | 1163 | 1 | 4 | 1 | 1 | 0 | 1 | 2 | 720 | 12:00 |
| 418511 | 2025-11-10 | 420 | 1170 | 1 | 4 | 1 | 1 | 1 | 1 | 2 | 600 | 10:00 |
| 418512 | 2025-11-10 | 420 | 1182 | 2 | 4 | 1 | 1 | 1 | 1 | 2 | 660 | 11:00 |
| 418524 | 2025-11-10 | 450 | 1163 | 2 | 4 | 2 | 1 | 1 | 1 | 2 | 690 | 11:30 |
| 418536 | 2025-11-10 | 510 | 1158 | 2 | 4 | 2 | 2 | 1 | 1 | 2 | 720 | 12:00 |
| 418573 | 2025-11-11 | 420 | 1158 | 2 | 1 | 0 | 1 | 1 | 1 | 1 | 660 | 11:00 |
| 418574 | 2025-11-11 | 420 | 1158 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 630 | 10:30 |
| 418587 | 2025-11-11 | 420 | 1151 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 660 | 11:00 |
| 418597 | 2025-11-11 | 420 | 1158 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 690 | 11:30 |
| 418595 | 2025-11-11 | 480 | 1158 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 720 | 12:00 |
| 418598 | 2025-11-11 | 510 | 1151 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 750 | 12:30 |
| 418599 | 2025-11-11 | 510 | 1170 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 780 | 13:00 |
| 418617 | 2025-11-12 | 390 | 1158 | 1 | 3 | 2 | 0 | 1 | 3 | 0 | 690 | 11:30 |
| 418622 | 2025-11-12 | 420 | 1151 | 1 | 3 | 2 | 1 | 1 | 3 | 0 | 780 | 13:00 |
| 418623 | 2025-11-12 | 420 | 1158 | 1 | 3 | 2 | 1 | 1 | 3 | 1 | 600 | 10:00 |
| 418634 | 2025-11-12 | 480 | 1151 | 2 | 3 | 2 | 1 | 1 | 3 | 1 | 690 | 11:30 |
| 418630 | 2025-11-12 | 510 | 1170 | 2 | 3 | 2 | 2 | 1 | 3 | 1 | 720 | 12:00 |
| 418662 | 2025-11-13 | 360 | 1182 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 600 | 10:00 |
| 418663 | 2025-11-13 | 360 | 1182 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 660 | 11:00 |
| 418670 | 2025-11-13 | 390 | 1163 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 720 | 12:00 |
| 418691 | 2025-11-13 | 420 | 1182 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 600 | 10:00 |
| 418684 | 2025-11-13 | 450 | 1182 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 630 | 10:30 |
| 418695 | 2025-11-13 | 510 | 1163 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 660 | 11:00 |

… (317 more rows in the original file)

**Sheet: Replay**

| Live replay of the 61 receiving days under the switches on the Inputs sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each trailer takes the first free door, then the first free crew, in order of gate-in. Times are minutes after midnight. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Detention, 61 days |   |   | 3487.5 |   | Early-crew overtime, hours |   |   |   | 107.808 |   | 08:00-crew overtime, hours |   |   |   | 4.3833 |
| Trailers charged |   |   | 72 |   | Average gate in to gate out (min) |   |   |   | 92.4707 |   |   |   |   |   |   |
| Seq. | Log row | Date | First of day? | Appt | Gate in | Unload min | Free time | Rate per hour | On door | Door | Unload start | Crew | Unload end | Gate out | Half hours |
| 1 | 2 | 2025-11-03 | 1 | 360 | 352 | 30 | 120 | 75 | 357 | 1 | 363.5 | 1 | 393.5 | 405.5 | 0 |
| 2 | 3 | 2025-11-03 | 0 | 360 | 357 | 114 | 180 | 100 | 362 | 2 | 368.5 | 2 | 482.5 | 494.5 | 0 |
| 3 | 4 | 2025-11-03 | 0 | 360 | 362 | 64 | 120 | 85 | 367 | 3 | 373.5 | 3 | 437.5 | 449.5 | 0 |
| 4 | 6 | 2025-11-03 | 0 | 390 | 369 | 61 | 120 | 85 | 374 | 4 | 380.5 | 4 | 441.5 | 453.5 | 0 |
| 5 | 7 | 2025-11-03 | 0 | 360 | 371 | 36 | 120 | 75 | 376 | 5 | 399 | 1 | 435 | 447 | 0 |
| 6 | 8 | 2025-11-03 | 0 | 390 | 381 | 46 | 120 | 80 | 386 | 6 | 440.5 | 1 | 486.5 | 498.5 | 0 |
| 7 | 11 | 2025-11-03 | 0 | 420 | 411 | 64 | 120 | 80 | 416 | 7 | 443 | 3 | 507 | 519 | 0 |
| 8 | 12 | 2025-11-03 | 0 | 420 | 418 | 52 | 120 | 90 | 423 | 8 | 447 | 4 | 499 | 511 | 0 |
| 9 | 13 | 2025-11-03 | 0 | 450 | 423 | 41 | 120 | 80 | 428 | 1 | 480 | 5 | 521 | 533 | 0 |
| 10 | 15 | 2025-11-03 | 0 | 450 | 430 | 43 | 120 | 80 | 446.5 | 5 | 480 | 6 | 523 | 535 | 0 |
| 11 | 16 | 2025-11-03 | 0 | 450 | 435 | 29 | 120 | 90 | 449 | 3 | 488 | 2 | 517 | 529 | 0 |
| 12 | 18 | 2025-11-03 | 0 | 450 | 451 | 43 | 120 | 80 | 456 | 4 | 492 | 1 | 535 | 547 | 0 |
| 13 | 19 | 2025-11-03 | 0 | 450 | 454 | 34 | 120 | 80 | 494 | 2 | 504.5 | 4 | 538.5 | 550.5 | 0 |
| 14 | 20 | 2025-11-03 | 0 | 480 | 468 | 52 | 120 | 85 | 498 | 6 | 512.5 | 3 | 564.5 | 576.5 | 0 |
| 15 | 21 | 2025-11-03 | 0 | 510 | 473 | 46 | 120 | 80 | 510.5 | 8 | 522.5 | 2 | 568.5 | 580.5 | 0 |
| 16 | 22 | 2025-11-03 | 0 | 480 | 476 | 42 | 120 | 70 | 518.5 | 7 | 526.5 | 5 | 568.5 | 580.5 | 0 |
| 17 | 25 | 2025-11-03 | 0 | 480 | 490 | 38 | 120 | 70 | 528.5 | 3 | 535 | 6 | 573 | 585 | 0 |
| 18 | 27 | 2025-11-03 | 0 | 450 | 504 | 38 | 120 | 70 | 532.5 | 1 | 540.5 | 1 | 578.5 | 590.5 | 0 |
| 19 | 29 | 2025-11-03 | 0 | 540 | 535 | 51 | 120 | 80 | 540 | 5 | 546.5 | 4 | 597.5 | 609.5 | 0 |
| 20 | 26 | 2025-11-03 | 0 | 600 | 583 | 136 | 180 | 100 | 588 | 4 | 594.5 | 1 | 730.5 | 742.5 | 0 |
| 21 | 1 | 2025-11-03 | 0 | 600 | 589 | 38 | 120 | 80 | 594 | 2 | 600.5 | 2 | 638.5 | 650.5 | 0 |
| 22 | 10 | 2025-11-03 | 0 | 600 | 613 | 78 | 180 | 95 | 618 | 6 | 624.5 | 3 | 702.5 | 714.5 | 0 |
| 23 | 5 | 2025-11-03 | 0 | 630 | 633 | 64 | 120 | 75 | 638 | 7 | 644.5 | 2 | 708.5 | 720.5 | 0 |
| 24 | 28 | 2025-11-03 | 0 | 630 | 637 | 127 | 180 | 100 | 642 | 8 | 648.5 | 4 | 775.5 | 787.5 | 0 |
| 25 | 14 | 2025-11-03 | 0 | 660 | 639 | 38 | 120 | 90 | 644 | 3 | 650.5 | 5 | 688.5 | 700.5 | 0 |
| 26 | 30 | 2025-11-03 | 0 | 660 | 677 | 63 | 120 | 70 | 682 | 1 | 688.5 | 6 | 751.5 | 763.5 | 0 |
| 27 | 31 | 2025-11-03 | 0 | 690 | 684 | 42 | 120 | 80 | 689 | 5 | 695.5 | 5 | 737.5 | 749.5 | 0 |
| 28 | 23 | 2025-11-03 | 0 | 630 | 691 | 119 | 180 | 95 | 696 | 2 | 708 | 3 | 827 | 839 | 0 |
| 29 | 32 | 2025-11-03 | 0 | 690 | 694 | 56 | 120 | 80 | 700 | 3 | 714 | 2 | 770 | 782 | 0 |
| 30 | 17 | 2025-11-03 | 0 | 720 | 711 | 26 | 120 | 75 | 716 | 6 | 736 | 1 | 762 | 774 | 0 |
| 31 | 9 | 2025-11-03 | 0 | 720 | 716 | 116 | 180 | 95 | 721 | 7 | 743 | 5 | 859 | 871 | 0 |
| 32 | 33 | 2025-11-03 | 0 | 750 | 722 | 140 | 180 | 95 | 742 | 4 | 757 | 6 | 897 | 909 | 0 |
| 33 | 34 | 2025-11-03 | 0 | 750 | 747 | 50 | 120 | 85 | 752 | 5 | 767.5 | 1 | 817.5 | 829.5 | 0 |
| 34 | 35 | 2025-11-03 | 0 | 780 | 750 | 57 | 120 | 80 | 763 | 1 | 775.5 | 2 | 832.5 | 844.5 | 0 |
| 35 | 36 | 2025-11-03 | 0 | 750 | 750 | 45 | 120 | 80 | 773.5 | 6 | 781 | 4 | 826 | 838 | 0 |
| 36 | 24 | 2025-11-03 | 0 | 780 | 786 | 107 | 180 | 95 | 791 | 3 | 823 | 1 | 930 | 942 | 0 |
| 37 | 37 | 2025-11-03 | 0 | 900 | 901 | 37 | 120 | 70 | 906 | 8 | 912.5 | 5 | 949.5 | 961.5 | 0 |
| 38 | 38 | 2025-11-04 | 1 | 360 | 346 | 52 | 120 | 70 | 351 | 1 | 357.5 | 1 | 409.5 | 421.5 | 0 |
| 39 | 40 | 2025-11-04 | 0 | 360 | 361 | 48 | 120 | 80 | 366 | 2 | 372.5 | 2 | 420.5 | 432.5 | 0 |
| 40 | 43 | 2025-11-04 | 0 | 390 | 373 | 49 | 120 | 70 | 378 | 3 | 384.5 | 3 | 433.5 | 445.5 | 0 |
| 41 | 44 | 2025-11-04 | 0 | 390 | 395 | 48 | 120 | 75 | 400 | 4 | 406.5 | 4 | 454.5 | 466.5 | 0 |
| 42 | 45 | 2025-11-04 | 0 | 390 | 396 | 34 | 120 | 90 | 401 | 5 | 415 | 1 | 449 | 461 | 0 |
| 43 | 46 | 2025-11-04 | 0 | 390 | 402 | 50 | 120 | 85 | 407 | 6 | 426 | 2 | 476 | 488 | 0 |
| 44 | 47 | 2025-11-04 | 0 | 420 | 412 | 48 | 120 | 70 | 417 | 7 | 439 | 3 | 487 | 499 | 0 |
| 45 | 49 | 2025-11-04 | 0 | 420 | 417 | 52 | 120 | 75 | 422 | 8 | 454.5 | 1 | 506.5 | 518.5 | 0 |
| 46 | 50 | 2025-11-04 | 0 | 420 | 421 | 57 | 120 | 80 | 426 | 1 | 460 | 4 | 517 | 529 | 0 |
| 47 | 52 | 2025-11-04 | 0 | 450 | 438 | 29 | 120 | 70 | 443 | 2 | 480 | 5 | 509 | 521 | 0 |
| 48 | 53 | 2025-11-04 | 0 | 450 | 445 | 47 | 120 | 75 | 450 | 3 | 480 | 6 | 527 | 539 | 0 |
| 49 | 54 | 2025-11-04 | 0 | 480 | 458 | 40 | 120 | 90 | 463 | 5 | 481.5 | 2 | 521.5 | 533.5 | 0 |
| 50 | 55 | 2025-11-04 | 0 | 480 | 470 | 51 | 120 | 75 | 475 | 4 | 492.5 | 3 | 543.5 | 555.5 | 0 |
| 51 | 56 | 2025-11-04 | 0 | 480 | 473 | 41 | 120 | 80 | 487.5 | 6 | 512 | 1 | 553 | 565 | 0 |
| 52 | 57 | 2025-11-04 | 0 | 540 | 512 | 57 | 120 | 70 | 517 | 7 | 523.5 | 4 | 580.5 | 592.5 | 0 |
| 53 | 58 | 2025-11-04 | 0 | 540 | 523 | 34 | 120 | 80 | 528 | 8 | 534.5 | 2 | 568.5 | 580.5 | 0 |
| 54 | 59 | 2025-11-04 | 0 | 540 | 535 | 127 | 180 | 95 | 540 | 2 | 546.5 | 5 | 673.5 | 685.5 | 0 |
| 55 | 60 | 2025-11-04 | 0 | 570 | 542 | 45 | 120 | 80 | 547 | 1 | 553.5 | 3 | 598.5 | 610.5 | 0 |

… (2,093 more rows and more columns in the original file)

… (1 more sheets in the original file: Statements)

## Detention\_and\_CR-26-04\_Report.docx

[Open the file](output/Detention_and_CR-26-04_Report.docx) · Word document, 176 KB

**To:** Management Committee **From:** Operations **Date:** February 24, 2026 **Decision:** February 26

**Operations recommends that the committee decline CR-26-04.** Trailers are waiting for crews, not for doors, so two more doors would cut detention by only about 5 percent. Moving one receiving crew to an earlier start, and giving five storage accounts later appointments, would cut it by about 94 percent.

Answers to the Chief Financial Officer's four questions:

1.  **Why have the charges risen?** On October 6 the order cut-off for same-day outbound moved from 15:00 to 12:00. Accounts responded by booking earlier. We now receive 22 trailers a day booked before 09:00, up from 14, but only three of our six crews are at work before 08:00. Trailers use up their free time waiting.

2.  **Should the committee approve CR-26-04?** No. The doors would save about \$10,800 a year in detention and cost \$14,200 a year to run. They would never pay back the \$412,500.

3.  **What should be done instead, and at what cost?** Move one 08:00 crew to 05:30 from March 16, and move the five accounts' early bookings to slots between 10:00 and 13:00 from April 6. The two measures cost about \$54,600 a year, plus \$6,500 once. After those costs they save about \$164,700 a year.

4.  **What should Finance carry?** \$15,000 a year, or \$1,250 a month, once both measures are in place. Calendar 2026 will be higher, at about \$67,000, because most of that is incurred before April 6.

**Decisions requested on February 26:** decline CR-26-04; approve the slot-limit module and the \$10 handling credit; and approve the crew move. The module must be ordered on Friday, February 27, the day after the meeting, for the new slots to start on April 6.

#### 1. The problem

Detention averaged \$2,556 a month from January to September 2025 and \$18,222 a month from October to January. At the November to January volume it comes to \$233,700 a year. (CR-26-04 says roughly \$225,000, which is three months times four. The year has 254 receiving days and those three months had 61.)

We recalculated every charge from the dock log and the carriers' terms. The total matches the ledger exactly after \$300 of carrier credits. The charges are correct, and the cause lies in how long trailers stay on site.

#### 2. Why the charges rose

The move in the order cut-off on October 6 changed when trailers arrive. Accounts that ship on the day they receive now book the earliest slots they can get, and the booking portal sets no limit on how many trailers take one slot. Exhibit 1 shows both changes arriving together.

Nothing else changed enough to explain the rise. Trailers per day are up 6 percent. The share of floor-loaded containers and the pallets per trailer are the same. The roster, the doors and the carriers' terms did not change.

Exhibit 1. Detention rose in the month that early bookings rose

(picture: Two bar charts by month, January 2025 to January 2026. Detention was between 0.8 and 4.5 thousand dollars a month until September and between 15.4 and 20.5 thousand from October. Trailers booked before 09:00 rose from about 14 to about 22 a day at the same time.)

To check the cause, we recalculated November to January with the share of bookings before 09:00 that applied before October. Detention fell from \$924 a day to \$204. With the old volume as well, it fell to \$136, close to the \$121 actually recorded from January to September. Early booking therefore explains about nine-tenths of the rise.

#### 3. Trailers are waiting for crews, not doors

By 08:00 on an average day, 18 trailers have checked in and fewer than five have been unloaded. At 07:45 almost every door is occupied, but fewer than three trailers are being unloaded. Four or five more are standing at a door with no crew to work them. When the other three crews start at 08:00 they inherit a backlog that lasts until late morning.

Exhibit 2. Before 08:00 the doors are full of trailers that no crew is free to unload

(picture: Stacked columns every 15 minutes from 05:45 to 12:00 showing trailers being unloaded, unloaded and leaving, waiting at a door for a crew, and in the yard. Before 08:00, with three crews, fewer than three trailers are being unloaded while up to 4.5 wait at doors for a crew.)

#### 4. The options

We replayed the 61 receiving days on a computer, trailer by trailer, using the recorded arrivals and unloading times and changing only the measure under test. For today's arrangement the replay gives \$56,353 of detention for the three months; the dock log gives \$56,428. We tested all 24 combinations. Exhibit 3 shows those that matter for the decision; the rest are in the workbook.

Exhibit 3. Moving one crew and using slots nearly ends detention; the doors cost more than they save

| **Option**                        | **Detention per year** | **Yearly cost of measure** | **Capital charge per year** | **Total per year** | **One-time cost** |
|-----------------------------------|------------------------|----------------------------|-----------------------------|--------------------|-------------------|
| Today                             | \$233,700              | 0                          | 0                           | \$233,700          | 0                 |
| Two doors (CR-26-04)              | \$222,900              | \$13,500                   | \$48,200                    | \$284,500          | \$412,500         |
| Move one crew to 05:30            | \$142,300              | \$14,800                   | 0                           | \$157,000          | 0                 |
| Move two crews to 05:30           | \$87,900               | \$28,000                   | 0                           | \$115,900          | 0                 |
| Add a crew at 05:30               | \$98,300               | \$168,400                  | 0                           | \$266,700          | \$9,600           |
| Later slots for five accounts     | \$34,200               | \$34,400                   | 0                           | \$68,600           | \$6,500           |
| **Move one crew + slots**         | **\$14,500**           | **\$54,600**               | **0**                       | **\$69,000**       | **\$6,500**       |
| Move two crews + slots            | \$12,800               | \$73,100                   | 0                           | \$85,900           | \$6,500           |
| Add a crew + slots                | \$7,900                | \$200,600                  | 0                           | \$208,500          | \$16,100          |
| Add a crew + two doors            | \$77,100               | \$181,800                  | \$48,200                    | \$307,100          | \$422,100         |
| Move one crew + slots + two doors | \$13,600               | \$67,200                   | \$48,200                    | \$128,900          | \$419,000         |

Yearly cost includes wages, premiums, overtime, module fee, credits and door running cost. The capital charge spreads the \$412,500 over 15 years at the 8 percent hurdle rate. Other one-time costs are not in the total. Figures are rounded to \$100, so totals may differ slightly.

- **Slots do the most on their own.** The five accounts bring 28 percent of early trailers but 36 percent of early unloading time, because many of theirs are floor-loaded containers that take about two hours each. None needs its product out the same day.

- **One crew is the right number to move.** With slots in place, moving a second crew cuts detention by only \$1,700 more and adds \$18,600 in premium and overtime. It would leave one crew to finish the dock after 14:00.

- **A new crew is not worth its cost.** On its own it would save \$135,400 a year in detention and cost \$168,400.

On cost alone, slots without the crew move would do as well (\$68,600 a year against \$69,000). We recommend both for three reasons. First, detention is less than half as much (\$14,500 against \$34,200). Second, the crew can start three weeks before the slots, which avoids about \$5,400 of detention. Third, the pair costs less if conditions turn out worse than in the three months we studied (Exhibit 4).

Exhibit 4. With the crew move, the plan costs less if conditions worsen

| **If...**                            | **Slots only: detention** | **Slots only: total per year** | **With crew move: detention** | **With crew move: total per year** |
|--------------------------------------|---------------------------|--------------------------------|-------------------------------|------------------------------------|
| conditions match November to January | \$34,200                  | \$68,600                       | \$14,500                      | \$69,000                           |
| one trailer in five fails to move    | \$53,400                  | \$83,700                       | \$22,700                      | \$71,000                           |
| unloading is 5 percent slower        | \$52,200                  | \$92,600                       | \$27,400                      | \$86,200                           |
| volume is 5 percent higher           | \$51,900                  | \$88,500                       | \$24,900                      | \$82,800                           |
| volume is 10 percent higher          | \$70,600                  | \$111,800                      | \$36,800                      | \$100,000                          |
| slots never take effect              | \$233,700                 | \$233,700                      | \$142,300                     | \$157,000                          |

#### 5. CR-26-04

The request describes the queue correctly. The log confirms a 44-minute average yard wait before 10:00, with 60 percent of trailers waiting more than 15 minutes. But it includes no receiving labor. With the same crews, a trailer that now waits in the yard would wait at a door instead, and the detention clock would keep running.

The request estimates a 70 percent cut in detention, worth \$157,000 a year, and notes that this was not modeled. The replay gives 5 percent, worth \$10,800. After running costs the doors would lose money every year, before recovering any capital. The doors do not become worthwhile beside other measures either. The most they save in any combination is \$21,200 a year, against \$62,400 for running cost and capital. They would also not be in service until September 8.

The contractor's quotation is held until April 30. By then the new slots will have been running for more than three weeks, so declining now carries little risk.

#### 6. What it costs and what Finance should carry

Exhibit 5. The measures cost about \$54,600 a year and save four times that in detention

| **Item**                      | **Per year**  | **Basis**                                          |
|-------------------------------|---------------|----------------------------------------------------|
| Early-start premium, one crew | \$9,500       | \$1.75 an hour for two people, plus payroll burden |
| Added overtime                | \$19,300      | About 180 more crew-hours a year past 14:00        |
| Slot-limit module             | \$10,200      | \$850 a month                                      |
| Handling credits              | \$15,500      | \$10 each for about 1,550 trailers                 |
| **Cost of the measures**      | **\$54,600**  | **Plus \$6,500 once for module setup**             |
| Fall in detention             | \$219,200     | From \$233,700 to \$14,500                         |
| **Net saving**                | **\$164,700** | **\$158,200 in the first full year, after setup**  |

These costs will fall in receiving wages, the WMS vendor account and customer credits, not in GL 5420.

**A full year.** Carry \$15,000. Some detention will remain, as it did before October, and it will be uneven: in the replay two bad days in January account for a third of it. A range of \$10,000 to \$20,000 is reasonable at the present volume. If volume grows 5 percent the figure is about \$25,000; at 10 percent, about \$37,000.

**Calendar 2026.** Carry about \$67,000: \$20,300 booked in January, \$27,600 to March 13, \$8,400 from March 16 to April 3 with one crew moved, and \$10,700 for the rest of the year.

#### 7. What happens next

Exhibit 6. Action plan

| **Date**    | **Action**                                                                                                                                 | **Responsible**                      |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Thu, Feb 26 | Decline CR-26-04. Approve the module, the handling credit and the crew move.                                                               | Management Committee                 |
| Fri, Feb 27 | Order the slot-limit module. The vendor needs five weeks.                                                                                  | Melissa Meyer                        |
| Fri, Feb 27 | Give 14 days' written notice to the volunteers for the 05:30 crew.                                                                         | Sven Walsh                           |
| Fri, Mar 6  | Close CR-26-04 and inform the two contractors.                                                                                             | Ingrid Richards                      |
| Mon, Mar 16 | One crew moves from 08:00 to 05:30. Two 08:00 crews remain to close the dock.                                                              | Sven Walsh                           |
| Fri, Mar 27 | Confirm the new slots with the five accounts. Set the portal to spread moved trailers evenly over the half-hour slots from 10:00 to 13:00. | Melissa Meyer                        |
| Mon, Apr 6  | New slots start. Begin weekly report of detention and of trailers not moved.                                                               | Melissa Meyer; Jeremy Perez (report) |
| Tue, May 5  | Report the first four weeks to the committee. Overall responsibility for the plan.                                                         | Diane Dubois                         |

**If results fall short.** We expect about \$1,150 of detention in the four weeks from April 6 to May 1. More than \$2,100 would happen by chance only about one time in twenty, so we would treat it as a warning. The first check would be whether trailers are keeping to the new slots. If the module is late or the slots do not hold, move the second 08:00 crew, again on 14 days' notice. Two moved crews without slots would bring detention to about \$87,900 a year. Each week the slots are late costs about \$2,500.

#### 8. What the figures rest on

- **Volume** stays at its November to January level, as requested. The figures rest on three months of trailer detail, because the WMS keeps only 90 days.

- **Moved trailers** arrive as near to their new times as they did to their old ones, and are spread across the slots. If all were given 10:00, detention would be about \$41,600 a year, not \$14,500.

- **Overtime** is read from finishing times in the dock log, because no payroll record was supplied. Finance should check it against payroll. It may be reducible: if idle 08:00 crews took the next trailer first from 13:00, the saving would be about \$15,300 a year. We have not counted this or agreed it with Sven Walsh.

The accompanying workbook holds the calculations and marks the few tests that were run outside it. Finance can select any combination of doors, crews and slots and see the result trailer by trailer.
