Kavita,

The workbook and LS-04 Rev 7 are ready. On the October 2025 test month, the new timetable recovers about four-fifths of the solar we curtailed, and every running rule holds.

| October 2025 | Before | After | Change |
|---|---|---|---|
| Solar used, kWh | 314,973 | 374,080 | +59,107 |
| Solar curtailed, kWh | 73,410 | 14,303 | −59,107 |
| Grid import, kWh | 1,050,752 | 991,980 | −58,772 |
| Highest campus load, solar at zero, kW | 2,458 | 2,692 | +234 |

**The timetable**

| | Mon–Fri | Saturday | Sunday |
|---|---|---|---|
| Ice bank chiller start | 09:00 | 09:00 | 10:00 |
| Both freezer machines on | 10:00–16:00 | 10:00–16:00 | 11:00–16:00 |
| Water heater start | 03:00 (as now) | 12:00 | 11:00 |
| Bank A chargers | 00:00–06:00 (as now) | 10:00–16:00 | Equalize 10:00–14:00 |

- **Weekday water heater and chargers:** these stay at night because the 2,750 kW limit has no room for them beside the chiller and both freezer machines. Without the limit, the month could use about 6,000 kWh more solar.
- **Ice bank:** the lowest level is 1,340 ton-h, against the 300 floor.
- **Freezer:** the room stays between -11.6 and -6.4 F and is back at -9.2 F every midnight. That is the starting temperature for Billy to set.

**Please watch three things**

1. **First night.** The 22:00 chiller build on Wednesday, September 30 must still run to full after Billy loads Rev 7. If it is skipped, the ice bank runs empty before 09:00 Thursday. With it, the bank holds, with a low of about 460 ton-h on Friday, October 2. That Friday's build will run until about 20:00.
2. **Headroom under the limit is 58 kW.** Starting the water heater or Bank A by hand on a weekday between 10:00 and 16:00 would put campus load over 2,750 kW if the solar dropped out.
3. **Freezer drift.** The machines now follow fixed hours instead of the thermostat, so small errors can add up from day to day. The weekend margin is only 0.4 F.

I added watch notes to Rev 7 for all three, including a midnight temperature check. Please confirm you are happy with that wording.

**Assumptions:** the ice bank figures use the average October glycol load for each day type. The test month runs as if the timetable were already settled in, and the real first days are on the Changeover sheet.

Rev 7 says "until replaced," like Rev 6, but it was only tested on October, so I would recheck it before November. The Checked and Loaded lines are blank for you and Billy.

Files are in output/:
- LS-04_Rev7_October_Before_and_After.xlsx
- LS-04_Load_Timetable_Rev7.pdf
