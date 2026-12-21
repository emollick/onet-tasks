Susan,

Attached are the September workbook, with the seven PL-014 sheets, and the Python script that builds it from your files as sent. Boardings agree across Route Day, Period, Stops and Trips for every service type and route. I also recalculated every figure with separate code, and all of them matched.

| | Weekday | Saturday | Sunday | Month |
|---|---|---|---|---|
| Boardings | 15,830 per day | 7,135 per day | 4,799 per day | 382,830 total |
| Boardings per revenue hour | 32.1 | 24.9 | 23.2 | |

- **Records:** Of 8,729 trip records, 8,031 are usable, which is 60.0% of trips operated. We rejected 59 as duplicates, 235 as incomplete, 137 with no count and 267 out of balance.
- **Heaviest load:** Route 4 southbound in the weekday PM peak averages 32.0 passengers leaving Sepulveda & Washington, a load factor of 0.84. On 28.8% of usable records there, the load was above the 38 seats.

**Two things to know before the packet goes out**

1. **Weekday block 1108 on Route 1 has no counts at all.** None of its 16 trips was counted in September, so all 16 are filled from other trips in the same period and direction, as Section 4b requires. They make up about 492 of Route 1's 4,705 weekday boardings (10%). Putting a counter-equipped bus on that block would fix this. Two Saturday trips are also filled: 120032 and 420045.
2. **Bus 4017 appears to have a failing exit counter.** From September 15 its offs run at about 60% of its ons, and 114 of its 135 records from then on failed the balance test. Another 13 passed, and I kept them because PL-014 has no rule for removing them. Leaving them out would change average daily boardings by less than 0.2% on any route, and no maximum load point would move. The bus should be checked before more October data is lost.

**Layout**

- **Printing:** Route Day prints on one letter landscape page and Max Load on two. I checked the pages in LibreOffice, not Excel, so please look at the print preview first.
- **Route names:** I added a route name column to every sheet except Stops and Trips.
- **Rounding:** Cells hold full precision, so displayed rows can differ from totals by 1.
- **For Jeffrey:** On Trips, scheduled start is text, as in the schedule file, because times run past 24:00. Service types use the WKD, SAT and SUN codes.

To rerun it: `python apc_monthly_processing.py <input folder> <output file>`. It needs pandas and openpyxl, and it stops with a message if boardings do not agree.

Files are in output/:
- APC_Ridership_Load_2026-09.xlsx
- apc_monthly_processing.py
