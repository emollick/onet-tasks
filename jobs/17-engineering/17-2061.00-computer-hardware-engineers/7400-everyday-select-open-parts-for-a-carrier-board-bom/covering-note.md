Svetlana,

The Rev C BOM workbook is finished, with all ten lines closed and ready for Donald on Thursday. Nine lines have a primary and an alternate. The camera connectors (J3-J6) have no alternate and are marked single source.

| Line | Primary | Alternate | Tightest check on the primary (applied / limit, lead time aside) |
|---|---|---|---|
| Laminate | NC-370ML | YM-6N | Decomposition temperature, 0.94 |
| F1 | HS24-4000 (4 A) | BTS2410-4R0 | Continuous current, 0.93 |
| D1 | TSB33CA | NSMB-33B | Working voltage, 0.97 |
| Q1 | TPD100P060 | NKP10P055D | Junction temperature, 0.93 |
| C1/C2 | VHY101M1H1010 | KHL50V101-F10 | Surge, 0.95 (0.97 with the alternate D1) |
| eMMC | OME128T3-I | SVE128-T5W | Write endurance, 0.70 |
| Magnetics | PM5G-24P720 | EV10G-1P1000 | Isolation, 1.00; PoE current, 0.98 |
| Connectors | LM12X-8F-PR16 | None | Mating cycles, 1.00 |
| Oscillator | CX32-50.0-33-25 | QO3225-50M0-3V3-B | Frequency error, 0.74 |
| Gap pad | TV-A40-200 | GSF-35-2.0 | SoC lid 77.6 °C against 80 °C, 0.97 |

- **D1 clamp voltage:** it clamps at 47.74 V, or 48.62 V with the alternate. I checked Q1 and C1/C2 against both, so any mix of primaries and alternates works.
- **Magnetics:** the primary is class A because no class P part passes. The 600 mA class P part derates to 510 mA.
- **Cost and lead:** material comes to $671.77 per board, and the longest quoted lead is 7 weeks.

**To settle before Carlos orders on Friday the 24th**
1. **Board lead time:** the laminate is quoted at 4 weeks and Cascade's process-only fab at another 4. If Cascade can't start until the laminate arrives, that is 8 weeks, one week past 12 June. NC-370ML is already the fastest laminate that passes, so someone needs to ask Cascade whether they hold stock or can overlap the two.
2. **Minimum order quantities:** at the library minimums, the ten primaries cost about $13,400, against about $2,700 for what 25 boards use. The eMMC (152 pieces), Q1 (2,500) and the magnetics (500) account for most of that. Carlos may want to ask for smaller lots.
3. **Connector seal material:** the library doesn't name it. Please have Lindqvist confirm it isn't silicone (ENV-05).

**For the assembly drawing:** C1/C2 (10.2 mm) and J3-J6 (18 mm) are over 8 mm tall, so ENV-06 requires staking. MP7 is already on the BOM for this.

I changed the BOM status to "COMPLETE, 0 lines open, for review". The completed, reviewed and released fields are blank for signature, and your BT1 and MP5 entries are unchanged.

The file is `output/610-0487_RevC_BOM.xlsx`.
