Kenneth,

The MIR-B1 use profile workbook is ready for Yasmin, and the Summary tab prints on one landscape page. I rebuilt the monthly hours and needs in a separate calculation, and they match. I viewed it in LibreOffice, not Excel, so please open it once in Excel before it goes out.

**Annual needs at the space, June 2025 to May 2026**

| End use | Annual need | Largest share |
|---|---|---|
| Lighting | 285,136 kWh | Bays, 59% |
| Equipment | 361,812 kWh | Bays, 47% |
| Heating | 250.1 MMBtu (2,501 therms) | Bays, 78% |
| Cooling | 482.4 MMBtu (40,197 ton-hours) | Dispatch, 47% |

- **Lighting and equipment:** These change little with the season. Only the yard lights follow it.
- **Heating:** 87% falls in November through March.
- **Cooling:** It runs all year because internal heat and sun drive it.

**For Tunde**
- The Profiles tab has one header row and one profile per row, hours 0 to 23. The Calendar tab says which profile applies on each date.
- Monthly figures are live formulas back to the hourly tabs. The Notes tab traces one number all the way through.
- For exact HVAC mode, use the BAS rows on Inputs_BAS. The mode profiles by day type are averages, because the BAS runs by weekday and the day types run by service level.

**Please know**
- **BAS and service differ on three dates:** 11/28, 1/19 and 2/16 ran Saturday service, but the BAS ran its normal weekday schedule in the bays and parts. I followed EP-07 and used the BAS. A Saturday schedule on those dates would cut bay heating by about 3.9 MMBtu, or 2%.
- **LL-16:** I used its 20 complete days and dropped the partial day, May 17. It counts equally with LL-15. Using LL-15 alone would raise bay lighting 0.6%.
- **Admin Saturdays:** One or two people for a few hours falls under the 10% test, so they count as unoccupied even though the BAS conditions the space from 7:00 to 13:00.
- **Training days without class:** This profile rests on five logged days, the week of 4/27, which Rebecca called normal.

**Question for you**
- Does admin use change with the season? Your notes cover maintenance and transportation but not admin, so I applied the spring profile all year, as EP-07 directs. If you know otherwise, the admin rows would change.

The workbook is at `/work/output/MIR-B1_use_profile.xlsx`.
