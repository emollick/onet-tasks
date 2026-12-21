Glenda,

CAL-012 Rev A is ready as one workbook with everything in criteria section 11. All 30 segments pass every limit, and cable at order quantity comes to $2,768,810 at the November 6 prices. No cheaper set passes, with or without waste and rounding. An independent optimization on installed footage gave the same set.

**Tightest margins**

| Limit | Worst case | Allowed | Where |
|---|---|---|---|
| Ampacity | 396.4 A | 402.1 A | C5-1 |
| Voltage rise | 2.440% | 2.50% | T01 on F2 |
| System losses | 1.0887% | 1.10% | 13.8 kW to spare |
| Conductor fault | 10.19 kA | 13.60 kA | C3-6 |
| Neutral fault | 9.6 kA | 11.63 kA | 1/0 and 4/0 |

F2 has almost no room. About 750 ft more plan length on C2-1 would break the voltage limit.

**Above the ampacity size:** five segments go from 1/0 to 4/0.
- **Short circuit:** C5-2
- **Voltage rise:** C2-5 and C4-4
- **System losses:** C3-3 and C3-5

**For Rosa**

| Size | Order, ft | Reels |
|---|---|---|
| 1/0 AWG | 68,000 | 18 |
| 4/0 AWG | 117,000 | 33 |
| 500 kcmil | 106,000 | 45 |
| 1000 kcmil | 59,000 | 27 |
| 1250 kcmil | 84,000 | 42 |

The cable has to be ordered on cut-length reels. On full 2,500 ft reels, 59,000 ft of 1000 kcmil is fewer than 24 reels, and the runs need 27. I added a Reel Plan sheet with the cut lengths and splice positions; all splices clear the bores.

**For Dwight**

| Feeder | Full-load current, A | Charging, kvar |
|---|---|---|
| F1 | 475.6 | 836.1 |
| F2 | 475.6 | 1,239.7 |
| F3 | 396.4 | 916.3 |
| F4 | 396.4 | 680.2 |
| F5 | 396.4 | 508.2 |

Current is at 0.95 power factor and 1.00 pu voltage, without cable charging. Total charging is 4,180.5 kvar.

**Before it goes out**
1. The "Checked" box on the schedule and the revision record is blank and needs your checker.
2. Send Mark only the Cable Schedule sheet, which prints on one 11x17 page. Other sheets carry budget prices.
3. How far did T21 and T22 move at Rev C? The thermal survey used Rev B and allows shifts up to 1,000 ft within the same soil unit. C4-4 and C4-5 would still pass ampacity at the worst soil value on the data sheet.
4. The ICEA fault constants are standard values I supplied, not from your documents. Please have the checker confirm them.

**An option, not in the workbook:** the shared three-circuit trench at the substation forces 1250 kcmil on F1 and F2. Giving F1 its own trench for those 1,835 ft would drop 1250 kcmil entirely and save about $103,000 in cable, less the cost of the extra trench. Routing is frozen, so I left it alone, but it matters before the 1250 is reserved.

Files are in /work/output:
- 4173-E-CAL-012_RevA_CollectionCableSizing.xlsx
