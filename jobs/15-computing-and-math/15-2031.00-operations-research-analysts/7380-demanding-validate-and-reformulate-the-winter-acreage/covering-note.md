Leticia,

The report, the workbook and the model script are ready. The report is five pages, and page one stands alone for Tyrone.

**Is v2.3 adequate? No.** It treats shipments as demand. In the last four sales years, 62 of 122 hybrid-years sold out, so shipments show our supply and not what dealers wanted. v2.3 therefore cuts every forecast by 11%. Once sell-outs are read correctly, the forecast is right on average.

**Acres:** release 6,000 acres (75 pivots), not v2.3's 4,560. The acres by hybrid are on page one, and the workbook has a sheet for Sergio.

**The 24 extra pivots: no.** They lower the expected season by $0.3M and the one-in-ten bad season by $3.5M. They would break even at a standby fee of about $460 an acre. Los Ceibos need the answer by noon on Wednesday the 18th.

**For Martha, both plans on the same basis:**

| | v2.3 plan | v3.0 plan |
|---|---|---|
| Expected season | $515.6M | $517.3M |
| One-in-ten bad season | $493.4M | $492.4M |
| Due to growers | $21.4M | $28.2M |

v3.0 earns more on average but does worse in a bad season. Tyrone should know he is accepting that trade.

**Joan:** her averages and spreads are right as arithmetic, but short supply produces them. No haircut is needed. The panel may have helped, but two sold-out seasons cannot show it. Using her spread alone would move only two pivots.

**Before you sign:**
- **Dealer switching is the main risk.** We have no data on what dealers do when a hybrid runs out. If about 30% of unmet demand moves to another of our hybrids, v3.0's advantage is gone.
- **The past-season evidence is mixed in dollars.** v3.0 predicted better in all six test seasons. Its dollar gain is clear only where we know what demand was, and is $1.6M there.
- **v3.0 needs its own independent check.** I ran v2.3 this year and I built v3.0. I suggest Adam reruns the script before Wednesday.

I checked 246 report figures against the workbook and found no differences. The script, run from a clean copy of the folder, gives the same plan. Adding `--tests` reruns the validation in a few minutes.

Sean

Files are in /work/output:
- SY2027_Winter_Acres_Report.docx
- SY2027_Winter_Acres_Workbook.xlsx
- wpm_v3_0.py
