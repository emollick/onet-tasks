Isabella, 8.4.0 RC2 is **not ready** for Tuesday. Eight of the 43 cases fail, and 62 tickets in replay 2 don't match the CR. The CR needs both of those at zero. Kevin's workbook is filled in, including the sign-off page.

**For Dana:** across the replay tickets, growers come out **$839.46 over** in total. Soybean growers are $1,161.59 over and corn growers are $322.13 under.

| Problem | Failed cases | Replay 2 tickets | Growers |
|---|---|---|---|
| 1. Soybean shrink uses the exact tenth; it should still round up to the half point | 2 | 37 | $1,161.59 over |
| 2. LOCK25 corn is charged the 2026 drying rate | 2 | 19 | $226.32 under |
| 3. Corn at exactly 53.0, 52.0, 51.0 or 50.0 lb gets the next dock down; 50.0 also goes on HOLD | 4 | 4 | $95.81 under |
| 4. Voided corn under 50.0 lb changes from VOID to HOLD | 0 | 2 | $0; amounts stay zero |

**What's working:** all seven split cases pass. In replay 1, 14 tickets changed, all by a hundredth of a bushel from the new split rounding, and no dollars moved.

**Kai:** I added a Fix details tab with tickets that show each problem, the right numbers, where to look and what to retest. The causes are my read of the pattern, since I haven't seen the code.

**Not tested yet:**
- **Oats:** they share the new moisture routine and could have problem 1. No ticket in the cases or replays would show it.
- **HOLD:** nothing checks that it actually stops a check from being cut.

Both are on the Fix details tab with three smaller gaps, and I'd add them to the next round.

**Before you file it:**
- **Tested by** is blank for you to fill in. I put 08/20/2026 as the date finished.
- On the replay differences tab, a plus means RC2 pays the grower too much.

The file is `output/BB_8.4.0_test_run.xlsx`.
