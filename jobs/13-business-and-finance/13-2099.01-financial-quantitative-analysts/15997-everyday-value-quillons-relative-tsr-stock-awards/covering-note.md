Melissa,

The Quillon exhibit workbook and the simulation script are ready for Jerry. The grant-date fair value is **$113.08 per target unit**, 130.85% of the $86.42 close.

| | Target PSUs | Aggregate fair value |
|---|---|---|
| Section 16 officers (8, shown individually in Exhibit 1) | 145,550 | $16,458,794 |
| All other grantees (27) | 94,800 | $10,719,984 |
| **Grand total (35)** | **240,350** | **$27,178,778** |

**Why it is above the stock price:** Roy or the auditors will likely ask. The average payout is only 95.6%, but payouts reach 200% and tend to be larger when Quillon's share price is higher. Exhibit 6 splits the two effects.

**Treatment of the award**
- **Peers:** Velden is out, leaving 17 peers and 18 ranked companies. Isotera uses its history since March 2024 and is footnoted.
- **Dividends:** No dividend yield is deducted, because dividend equivalents are credited as extra PSUs.
- **Withdrawn grant:** The VP, Customer Engineering award is excluded.
- **FI-12:** There are no departures, and all checks pass. The standard error is 0.06% of fair value, and the second seed is within 0.13%. The largest sensitivity move is about 2%, from the correlation shifts.

**For Jerry:** The run is 2,000,000 paths and took about 2.5 minutes here. I reran the script in a copy of the folder and it matched every pasted figure. A separately coded version gave $113.05, within simulation error. To rerun and compare, put both files in the engagement folder and use:
`python Quillon_FY27_PSU_simulation.py --check Quillon_FY27_PSU_exhibits.xlsx`

**Questions for Quillon**
1. When was the dividend with the August 24 ex-date paid? I assumed before September 14. Section 4 credits dividends by payment date, so a later date would add about $0.13 per unit, or $31,000 in total.
2. Does anything in the 2021 Equity Incentive Plan conflict with the award agreement? The Plan controls if so, and it wasn't in the folder. Exhibit 2 says it was not provided.

**Before it goes to Roy:** Exhibit 3 cites FI-12 v4.2 by name and names Nicole and Roy as the source of the client confirmations. Tab S1 lists every grant by title, without employee IDs. Please confirm you're comfortable with both.

Files are in output/:
- Quillon_FY27_PSU_exhibits.xlsx
- Quillon_FY27_PSU_simulation.py

Jesse
