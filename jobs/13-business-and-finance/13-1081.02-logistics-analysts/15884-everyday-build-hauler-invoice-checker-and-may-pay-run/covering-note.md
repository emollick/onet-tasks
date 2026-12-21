Natalie, HP2605A is loaded and ready for you to approve: **$117,060.92** to pay on $120,714.81 billed. The AP import file has 24 rows and ties to the workbook to the cent, by invoice and by GL account. I re-rated all 219 lines separately as a check and every line matched.

| Hauler | Billed | We pay | What changed |
|---|---|---|---|
| Crabtree | 8,381.97 | 8,129.97 | Detention on 3 loads billed without taking off the free hour |
| Howell | 30,071.43 | 29,486.85 | One ticket already paid in HP2604B ($475.99), one multiplication error ($100.80), two loads billed on origin weight |
| Little Butte | 43,002.76 | 41,344.16 | One ticket billed twice ($689.07), one with no such ticket ($506.44), and 5 cuts: wrong minimum, redirect paid at the wrong lane, May rates on April loads, live floor at the yard |
| Sams Valley | 17,002.68 | 16,951.34 | Fuel billed at 11% instead of 10% from 5/12. Pays to Siskiyou (2940). |
| Evans Creek | 22,255.97 | 21,148.60 | April rates used through 5/8, and one load that is on Howell's ticket ($949.48, held) |

**Underbilled:** 16 lines are short by $225.74 in total, mostly Evans Creek. They are paid as billed.

**Not billed yet:** 6 loads, up to $3,001.87. One goes back to 4/29.

**Please look at these before you approve:**
1. **Ticket 61637:** Howell and Evans Creek both billed it. The ticket shows Howell's truck, and both Evans Creek trucks on file were on Canyon loads at that time. I paid Howell $951.46 and held Evans Creek.
2. **Crabtree ticket 16645:** I corrected it to 61645. Hauler, date, lane and tons all match that one unbilled load. It pays $247.10.

**Questions for you before Jessica runs 05B:**
1. How should we handle rebills of underbilled loads? AP-07 lets haulers rebill the difference, but it also denies any ticket already paid. The workbook will deny them, so Jessica needs your answer.
2. Is the pay date still 6/6? It falls on a Saturday. Settings has a cell to override it.

The How_To sheet has Jessica's steps. The paid register must include this run before she starts 05B. To send each hauler its part, she picks the hauler number on the Hauler_Notice sheet and prints it.

I tested the workbook in LibreOffice, not Excel. When you open it in Excel, confirm the Summary still shows $117,060.92 and all 17 checks say OK.

Files are in output/:
- Hauler_Pay_Check_HP2605A.xlsx
- APIMPORT_HP2605A.csv
