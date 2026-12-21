# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TWFCU\_CFP\_Workbook\_2026-08-31.xlsx

[Open the file](output/TWFCU_CFP_Workbook_2026-08-31.xlsx) · Excel workbook, 61 KB

**Sheet: Read me**

| Contingency funding workbook |   |
|---|---|
| Tacony Works Federal Credit Union. Supports the Contingency Funding Plan for the Board vote of September 24, 2026. Balances at August 31, 2026. |   |
| What it is for | Shows what each funding source is good for and whether the sources cover the stress runs ALCO accepted on September 9, 2026. |
| Tabs | Summary: the answer. Sources: haircuts and caps. Coverage: both policy tests. Draw plan: who uses what, with whose approval. What if: deputies alone, fixes, policy limits. Currency: branch cash. Color today: the stage triggers. History: triggers tested on the past year. Stress needs, Securities, … |
| Cell colors | Yellow with blue type is typed in. Everything else is a formula. |
| To refresh each month | Update Inputs, Securities, branch cash on Currency, and balances on Stress needs. New stress rates come from each accepted stress run. Update row 30 on Stress needs from the new run so the check in row 31 stays at zero. Then read Summary. |
| Daily use | On Color today, type the 10:00 am readings in column B over the month-end values. Keep the thresholds in columns D to F as the Board approved them. |
| Rule: usable amount | What the source could deliver after haircuts, existing usage, stock purchase and Policy 4.20 caps (section 2 definition of contingent capacity). |
| Rule: borrowing cap | 15% of month-end assets less \$5.0M already borrowed. The \$1.5M letter of credit uses FHLBank capacity but is not a borrowing. |
| Rule: timing | A source counts at day 7, 30 or 90 only if its first-cash day is on or before that day. Day 1 is 9/1/2026. |
| Assumption: FHLBank first | When lenders share the cap, FHLBank is filled first. See the note on Sources. |
| Assumption: deputies | The \$1.0M Controller limit is read as one total for borrowing and sales together. |
| Assumption: Penn-Jersey | Never drawn. Policy requires a live test of any line counted. No test result depends on this line. |
| Assumption: strike timing | The stress run starts 9/1. A walkout would start about 11/1, so the same 90 days would run to late January. Rerun on fresh balances in October. |
| Sources used | Month-end numbers (9/8/2026), investment holdings, credit line statements, Policy 4.20, NCUA finding item 3, contacts and authorities (9/9/2026), August stress file. |

**Sheet: Summary**

| Do the sources cover the stress runs? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Both Policy 4.20 section 6 tests, on August 31, 2026 balances. Whole dollars |   |   |   |   |   |   |
| All sources open | Need | Capacity | Cover | Standard | Result | Left over |
| S0 Base, day 7 | 440624 | 41,937,619.65 | 95.1778 | 1.1 | Pass | 41,496,995.65 |
| S0 Base, day 30 | 1490565 | 48,010,010.25 | 32.2093 | 1.1 | Pass | 46,519,445.25 |
| S0 Base, day 90 | 3951652 | 52,478,010.25 | 13.28 | 1.1 | Pass | 48,526,358.25 |
| S1 Sponsor strike, day 7 | 4234179 | 41,844,695.97 | 9.8826 | 1.1 | Pass | 37,610,516.97 |
| S1 Sponsor strike, day 30 | 9816091 | 47,917,086.57 | 4.8815 | 1.1 | Pass | 38,100,995.57 |
| S1 Sponsor strike, day 90 | 15472037 | 52,375,086.57 | 3.3851 | 1.1 | Pass | 36,903,049.57 |
| S2 Market squeeze, day 7 | 2010407 | 41,463,790.46 | 20.6246 | 1.1 | Pass | 39,453,383.46 |
| S2 Market squeeze, day 30 | 8216121 | 44,499,985.76 | 5.4162 | 1.1 | Pass | 36,283,864.76 |
| S2 Market squeeze, day 90 | 18949052 | 48,837,985.76 | 2.5773 | 1.1 | Pass | 29,888,933.76 |
| S3 Run on shares, day 7 | 16459979 | 41,212,923.71 | 2.5038 | 1.1 | Pass | 24,752,944.71 |
| S3 Run on shares, day 30 | 28248969 | 41,212,923.71 | 1.4589 | 1.1 | Pass | 12,963,954.71 |
| S3 Run on shares, day 90 | 32299954 | 41,710,923.71 | 1.2914 | 1.1 | Pass | 9,410,969.71 |
| Day 7, FHLBank (largest source) out | Need | Capacity | Cover | Standard | Result | Left over |
| S0 Base | 440624 | 24,724,110.32 | 56.1116 | 1 | Pass | 24,283,486.32 |
| S1 Sponsor strike | 4234179 | 24,631,186.63 | 5.8172 | 1 | Pass | 20,397,007.63 |
| S2 Market squeeze | 2010407 | 21,815,919.62 | 10.8515 | 1 | Pass | 19,805,512.62 |
| S3 Run on shares | 16459979 | 19,130,691.37 | 1.1623 | 1 | Pass | 2,670,712.37 |
| What to take from this |   |   |   |   |   |   |
| •  Every test passes. The tight one is a run on shares (S3) with FHLBank out in week one. |   |   |   |   |   |   |
| •  The policy borrowing cap, not FHLBank, limits what we can borrow: \$23.0M of room against \$34.7M of FHLBank capacity. |   |   |   |   |   |   |
| •  The S3 week-one result leans on selling the mortgage bonds within the week. Without that sale it falls below 100% (What if, part 2). |   |   |   |   |   |   |
| •  If the CEO and CFO are both unreachable, the deputies can raise less than half of the S3 week-one need (What if, part 1). |   |   |   |   |   |   |
| •  Two fixes, pledging the HTM bonds to the Fed and taking two bonds back from Penn-Jersey, clear that gap (What if, part 2). |   |   |   |   |   |   |
| Color at August 31 | Green |   |   |   |   |   |

**Sheet: Sources**

| What each source is good for |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| August 31 amount, less haircuts, usage, stock purchase and policy caps. Whole dollars |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | 8/31 amount it starts from | First day cash arrives | S0 | S1 | S2 | S3 | Usable S0 | Usable S1 | Usable S2 | Usable S3 | Who approves | What to know |
| Cash and overnight above minimums | 6944435 | 1 | 1 | 1 | 1 | 1 | 6944435 | 6944435 | 6944435 | 6944435 | Controller moves it | Leaves \$2.5M at the Fed and \$1.2M in branches. \$884,310 of this is branch currency |
| Sell Treasuries and agencies (AFS, unpledged) | 7423015 | 2 | 0.995 | 0.99 | 0.965 | 0.95 | 7,385,899.92 | 7,348,784.85 | 7,163,209.47 | 7,051,864.25 | CFO to \$2.0M a day; above, CEO + CFO | Trade today, cash next business day. Two bids over \$1M |
| Sell MBS, CMO and SBA pools (AFS, unpledged) | 5580861 | 5 | 0.99 | 0.98 | 0.945 | 0.92 | 5,525,052.39 | 5,469,243.78 | 5,273,913.64 | 5,134,392.12 | Same as above | 3 to 4 business days. Selling all of it books a loss at today's prices |
| Bank CDs, at maturity | 498000 | Maturity | 1 | 1 | 1 | 1 | 498000 | 498000 | 498000 | 498000 | None needed | \$249,000 on 10/19 and \$249,000 on 11/16. Counted at day 90 only |
| FHLBank Pittsburgh advances | 34698334 | 1 | 1 | 1 | 0.85 | 0.75 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | CFO to \$3M, CEO + CFO to \$10M, Exec. Committee above (rolling 30 days, all lenders) | Policy borrowing cap, not FHLBank, is the limit. 4% of each advance comes back out as stock. By 2:00 pm for same day |
| Penn-Jersey Corporate line | 4868723 | 1 | 1 | 1 | 0.5 | 0 | 4868723 | 4868723 | 2,434,361.50 | 0 | Same as FHLBank | Line says \$6.0M; the bonds behind it support less. Can be refused. Never drawn. By 1:00 pm |
| Discount window, Philadelphia Fed | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | Same as FHLBank | Papers on file, nothing pledged. Zero until bonds are in the pledge account |
| Nonmember certificates | 6,072,390.60 | 15 | 1 | 1 | 0.5 | 0 | 6,072,390.60 | 6,072,390.60 | 3,036,195.30 | 0 | CFO to \$1M; above, ALCO | Room left under the 5% cap after \$1.95M of public unit shares. Not used since 2023 |
| Indirect auto participation sale | 4000000 | 45 | 0.9925 | 0.99 | 0.96 | 0 | 3970000 | 3960000 | 3840000 | 0 | ALCO, with notice to the Board | Took 38 days in June 2024. Day 90 only |
| Usable = each source on its own. The three lenders share one borrowing cap, so their usable amounts do not add up. The sharing is below. |   |   |   |   |   |   |   |   |   |   |   |   |
| The borrowing cap and how the lenders share it |   |   |   |   |   |   |   |   |   |   |   |   |
| 15% of total assets | 28,002,325.35 |   |   |   |   |   |   |   |   |   |   |   |
| Room for new borrowing | 23,002,325.35 |   |   |   |   |   |   |   |   |   |   |   |
| Counted when all lenders are open |   |   |   |   |   |   | S0 | S1 | S2 | S3 |   |   |
| FHLBank advance, before stock |   |   |   |   |   |   | 23,002,325.35 | 23,002,325.35 | 23,002,325.35 | 23,002,325.35 |   |   |
| FHLBank cash, after 4% stock |   |   |   |   |   |   | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 |   |   |
| Penn-Jersey |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   |
| Discount window |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   |
| Counted when FHLBank is out |   |   |   |   |   |   | S0 | S1 | S2 | S3 |   |   |
| Penn-Jersey |   |   |   |   |   |   | 4868723 | 4868723 | 2,434,361.50 | 0 |   |   |
| Discount window |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   |
| FHLBank is filled first because it is the cheapest (4.02% overnight against 4.35% at Penn-Jersey) and has the later cutoff. It fills the cap in every scenario, so Penn-Jersey adds nothing to the all-sources total. Filling Penn-Jersey first instead would add at most \$194,749 (saved stock purchase), … |   |   |   |   |   |   |   |   |   |   |   |   |
| Not counted at all: HTM bonds (cannot be sold), bonds pledged to Penn-Jersey, \$612,000 of contributed capital, early CD withdrawals, the 9/30 Treasury maturing at par (already counted as a sale, at a small haircut), monthly paydowns on pools, and the NCUA Central Liquidity Facility (the 2019 plan … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Coverage**

| Coverage of net cash need by scenario and day |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Policy 4.20 section 6(a): at least 110% at day 7, 30 and 90. Section 6(b): at least 100% at day 7 with the single largest source taken out |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | 7 | 30 | 90 | 7 | 30 | 90 | 7 | 30 | 90 | 7 | 30 | 90 |
|   | S0 day 7 | S0 day 30 | S0 day 90 | S1 day 7 | S1 day 30 | S1 day 90 | S2 day 7 | S2 day 30 | S2 day 90 | S3 day 7 | S3 day 30 | S3 day 90 |
| Cash and overnight above minimums | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 | 6944435 |
| Sell Treasuries and agencies | 7,385,899.92 | 7,385,899.92 | 7,385,899.92 | 7,348,784.85 | 7,348,784.85 | 7,348,784.85 | 7,163,209.47 | 7,163,209.47 | 7,163,209.47 | 7,051,864.25 | 7,051,864.25 | 7,051,864.25 |
| Sell MBS, CMO and SBA pools | 5,525,052.39 | 5,525,052.39 | 5,525,052.39 | 5,469,243.78 | 5,469,243.78 | 5,469,243.78 | 5,273,913.64 | 5,273,913.64 | 5,273,913.64 | 5,134,392.12 | 5,134,392.12 | 5,134,392.12 |
| Bank CDs maturing | 0 | 0 | 498000 | 0 | 0 | 498000 | 0 | 0 | 498000 | 0 | 0 | 498000 |
| FHLBank, after stock and cap | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 | 22,082,232.34 |
| Penn-Jersey line | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Discount window | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nonmember certificates | 0 | 6,072,390.60 | 6,072,390.60 | 0 | 6,072,390.60 | 6,072,390.60 | 0 | 3,036,195.30 | 3,036,195.30 | 0 | 0 | 0 |
| Auto participation sale | 0 | 0 | 3970000 | 0 | 0 | 3960000 | 0 | 0 | 3840000 | 0 | 0 | 0 |
| Contingent capacity | 41,937,619.65 | 48,010,010.25 | 52,478,010.25 | 41,844,695.97 | 47,917,086.57 | 52,375,086.57 | 41,463,790.46 | 44,499,985.76 | 48,837,985.76 | 41,212,923.71 | 41,212,923.71 | 41,710,923.71 |
| Net cash need | 440624 | 1490565 | 3951652 | 4234179 | 9816091 | 15472037 | 2010407 | 8216121 | 18949052 | 16459979 | 28248969 | 32299954 |
| Left over | 41,496,995.65 | 46,519,445.25 | 48,526,358.25 | 37,610,516.97 | 38,100,995.57 | 36,903,049.57 | 39,453,383.46 | 36,283,864.76 | 29,888,933.76 | 24,752,944.71 | 12,963,954.71 | 9,410,969.71 |
| Coverage | 95.1778 | 32.2093 | 13.28 | 9.8826 | 4.8815 | 3.3851 | 20.6246 | 5.4162 | 2.5773 | 2.5038 | 1.4589 | 1.2914 |
| 110% test | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Pass |
| Day 7, taking out one source at a time |   |   |   |   |   |   |   |   |   |   |   |   |
| Source taken out | S0 left | S1 left | S2 left | S3 left | S0 cover | S1 cover | S2 cover | S3 cover |   |   |   |   |
| FHLBank | 24,724,110.32 | 24,631,186.63 | 21,815,919.62 | 19,130,691.37 | 56.1116 | 5.8172 | 10.8515 | 1.1623 |   |   |   |   |
| Cash and overnight | 34,993,184.65 | 34,900,260.97 | 34,519,355.46 | 34,268,488.71 | 79.4173 | 8.2425 | 17.1703 | 2.0819 |   |   |   |   |
| Treasuries and agencies | 34,551,719.73 | 34,495,911.12 | 34,300,580.98 | 34,161,059.46 | 78.4154 | 8.147 | 17.0615 | 2.0754 |   |   |   |   |
| MBS, CMO and SBA pools | 36,412,567.26 | 36,375,452.19 | 36,189,876.81 | 36,078,531.59 | 82.6386 | 8.5909 | 18.0013 | 2.1919 |   |   |   |   |
| Penn-Jersey line | 41,937,619.65 | 41,844,695.97 | 41,463,790.46 | 41,212,923.71 | 95.1778 | 9.8826 | 20.6246 | 2.5038 |   |   |   |   |
| Largest source at day 7 |   |   |   |   | FHLBank, after stock and cap | FHLBank, after stock and cap | FHLBank, after stock and cap | FHLBank, after stock and cap |   |   |   |   |
| Cover without it |   |   |   |   | 56.1116 | 5.8172 | 10.8515 | 1.1623 |   |   |   |   |
| 100% test |   |   |   |   | Pass | Pass | Pass | Pass |   |   |   |   |
| Left over without it |   |   |   |   | 24,283,486.32 | 20,397,007.63 | 19,805,512.62 | 2,670,712.37 |   |   |   |   |
| FHLBank is the largest source in every scenario. With it out, the borrowing cap stops binding, so Penn-Jersey counts again where the planning factors let it (S1 in full, S2 at half, S3 not at all). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Draw plan**

| How the cash would actually be raised |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| An illustration of which sources to use, how much, and whose approval it takes. Cumulative by day. Not a limit on judgment on the day |   |   |   |   |   |   |   |   |   |
| Cash raised, cumulative | S1 day 7 | S1 day 30 | S1 day 90 | S2 day 7 | S2 day 30 | S2 day 90 | S3 day 7 | S3 day 30 | S3 day 90 |
| FHLBank advances taken (before stock) | 3000000 | 7500000 | 7500000 | 3000000 | 7500000 | 15000000 | 10000000 | 15000000 | 18000000 |
| FHLBank cash after 4% stock | 2880000 | 7200000 | 7200000 | 2880000 | 7200000 | 14400000 | 9600000 | 14400000 | 17280000 |
| Cash and overnight used | 3000000 | 3000000 | 3000000 | 0 | 2000000 | 2000000 | 3000000 | 3000000 | 3000000 |
| Sell all unpledged Treasuries and agencies | 0 | 0 | 0 | 0 | 0 | 0 | 7,051,864.25 | 7,051,864.25 | 7,051,864.25 |
| Sell all unpledged MBS, CMO and SBA pools | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5,134,392.12 | 5,134,392.12 |
| Bank CDs maturing | 0 | 0 | 498000 | 0 | 0 | 498000 | 0 | 0 | 498000 |
| Nonmember certificates | 0 | 0 | 3000000 | 0 | 0 | 3000000 | 0 | 0 | 0 |
| Auto participation sale | 0 | 0 | 3960000 | 0 | 0 | 0 | 0 | 0 | 0 |
| Cash raised | 5880000 | 10200000 | 17658000 | 2880000 | 9200000 | 19898000 | 19,651,864.25 | 29,586,256.37 | 32,964,256.37 |
| Net cash need | 4234179 | 9816091 | 15472037 | 2010407 | 8216121 | 18949052 | 16459979 | 28248969 | 32299954 |
| Over / (short) | 1645821 | 383909 | 2185963 | 869593 | 983879 | 948948 | 3,191,885.25 | 1,337,287.37 | 664302 |
| Total borrowings after draws, % of assets | 0.0429 | 0.067 | 0.067 | 0.0429 | 0.067 | 0.1071 | 0.0804 | 0.1071 | 0.1232 |
| Cash and overnight left (8/31 balance less cash used, plus over) | 9290256 | 8028344 | 9830398 | 11514028 | 9628314 | 9593383 | 10,836,320.25 | 8,981,722.37 | 8,308,737.37 |
| Borrowed inside 30 days | 3000000 | 7500000 | 7500000 | 3000000 | 7500000 | 7500000 | 10000000 | 15000000 | 15000000 |
| Who must approve the borrowing | CFO | CEO + CFO | CEO + CFO | CFO | CEO + CFO | CEO + CFO | CEO + CFO | Executive Committee | Executive Committee |
| Loss booked if all Treasuries and agencies are sold | 148915 |   |   | 334491 |   |   | 445836 |   |   |
| Loss booked if all MBS, CMO and SBA pools are sold | 425286 |   |   | 620616 |   |   | 760138 |   |   |
| Both | 574201 |   |   | 955107 |   |   | 1,205,973.63 |   |   |
| A realized loss over \$250,000 in a quarter goes to the Board within 2 business days (Policy 4.20 section 4). Bonds are sold in full only in S3. In S2 prices are down, so the draw plan borrows instead.<br>The S3 day-30 and day-90 draws pass \$10M in 30 days and need both Executive Committee members. … |   |   |   |   |   |   |   |   |   |

**Sheet: What if**

| Other things the Board should see |   |   |   |   |   |
|---|---|---|---|---|---|
| What the deputies can reach alone, what the proposed fixes add, and what happens to policy limits |   |   |   |   |   |
| 1. The CEO and CFO are both out of reach: what can the Controller and VP Operations do by day 7? |   |   |   |   |   |
|   | S0 | S1 | S2 | S3 | Note |
| Cash and overnight above minimums | 6944435 | 6944435 | 6944435 | 6944435 |   |
| Controller's borrowing and sale authority | 1000000 | 1000000 | 1000000 | 1000000 | Penn-Jersey draw; in S3, a bond sale instead |
| Deputies can reach | 7944435 | 7944435 | 7944435 | 7944435 |   |
| Net cash need, day 7 | 440624 | 4234179 | 2010407 | 16459979 |   |
| Cover | 18.03 | 1.8763 | 3.9517 | 0.4827 | No FHLBank access, no discount window, no sale or wire above \$1.0M |
| 2. A run on shares with FHLBank out, day 7: what the proposed fixes add (not counted in the tests) |   |   |   |   |   |
| S3, FHLBank taken out | Capacity | Cover | Without the MBS sale | Cover | Note |
| Today | 19,130,691.37 | 1.1623 | 13,996,299.25 | 0.8503 | MBS need 3 to 4 business days. If they settle late, today's cover is below 100% |
| Pledge the four HTM bonds to the discount window | 24,614,188.83 | 1.4954 | 19,479,796.71 | 1.1835 | Adds lendable value without touching the liquidity ratio |
| Take two of three bonds back from Penn-Jersey | 22,421,985.37 | 1.3622 | 17,287,593.25 | 1.0503 | Counted as sellable at the S3 factor |
| Both | 27,905,482.83 | 1.6954 | 22,771,090.71 | 1.3834 |   |
| Lendable value of the four HTM bonds at the Fed | 5,483,497.46 |   |   |   |   |
| Market value of the two bonds taken back (91282ZT18, 3130ZZMH6) | 3464520 |   |   |   | Leaves 3133ZZKN9 pledged |
| Penn-Jersey line still available after that | 1577429 |   |   |   | Enough for the Controller's \$1.0M draw |
| 3. Liquidity ratio in the base case (no stress, nothing done) |   |   |   |   |   |
|   | 8/31 | Day 30 | Day 90 |   | Note |
| On-balance-sheet liquidity | 23648311 | 22157746 | 20194659 |   |   |
| Total assets | 186682169 | 186341604 | 186170517 |   |   |
| Liquidity ratio | 0.1267 | 0.1189 | 0.1085 |   | Yellow is below 12.0%, Orange below 11.0% |
| Ratio if the two Penn-Jersey bonds come back | 0.1452 | 0.1375 | 0.1271 |   |   |
| Ratio with a \$3.0M FHLBank term advance instead | 0.1399 | 0.1322 | 0.122 |   | The alternative if ALCO wants to leave the bonds |
| 4. Policy limits when the stress runs hit, after every permitted source is used |   |   |   |   |   |
| Day 90 unless stated | S1 | S2 | S3 day 30 | S3 day 90 | Note |
| On-balance-sheet liquidity left | 40,788,896.94 | 34,155,686.64 | 17,481,574.34 | 13,928,589.34 | Borrowed to the cap, bonds kept, not sold |
| Total assets | 202,544,847.95 | 196,331,637.65 | 182,415,525.35 | 175,874,540.35 |   |
| Liquidity ratio (minimum 9%) | 0.2014 | 0.174 | 0.0958 | 0.0792 | Below 9% needs a Board exception (section 7) |
| with the two Penn-Jersey bonds back | 0.2185 | 0.1916 | 0.1148 | 0.0989 |   |
| Loans to shares (maximum 95%), members only | 0.9585 | 0.9796 | 1.0596 | 1.1144 | Loans held at the 8/31 balance. Over 95% needs a Board exception |
| Loans to shares at day 7 | 0.9011 | 0.8888 |   | 0.975 |   |
| These are estimates to show direction. Assets move with share runoff and new funding only; loan growth, earnings and price changes are left out. |   |   |   |   |   |

**Sheet: Currency**

| Branch and ATM cash in a run |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| S3 currency demand against cash on hand, order limits and bond coverage |   |   |   |   |   |   |   |
| Location | On hand 8/31 | Operating minimum | Above minimum | Bond coverage | Room under bond | Special order split | On hand after order |
| Main office – Torresdale Ave | 1084310 | 600000 | 484310 | 1800000 | 715690 | 640000 | 1724310 |
| Mayfair – Frankford Ave | 492600 | 260000 | 232600 | 900000 | 407400 | 370000 | 862600 |
| Bridesburg – Orthodox St | 318400 | 190000 | 128400 | 650000 | 331600 | 300000 | 618400 |
| ATMs (7 machines) | 189000 | 150000 | 39000 | 420000 | 231000 | 190000 | 379000 |
| Total | 2084310 | 1200000 | 884310 | 3770000 | 1685690 | 1500000 | 3584310 |
| Every location inside its bond coverage after the order? |   |   |   |   |   |   | Pass |
| S3 currency demand |   |   |   |   |   |   |   |
| Share runoff, days 1 to 7 | 15709979 |   |   |   |   |   |   |
| Leaves as currency | 0.15 |   |   |   |   |   |   |
| Currency needed, days 1 to 7 | 2,356,496.85 |   |   |   |   |   |   |
| Peak day share of that | 0.35 |   |   |   |   |   |   |
| Peak day, extra currency | 824774 |   |   |   |   |   |   |
| Normal weekday paid out (all locations) | 222000 |   |   |   |   |   |   |
| Peak day if normal payouts also continue | 1,046,773.90 |   |   |   |   |   |   |
| Is there enough? |   |   |   |   |   |   |   |
| On hand above minimums, less peak day | 59536.1 | Enough on day one if the cash is in the right branch |   |   |   |   |   |
| Same, if normal payouts also continue | -162464 | Short. Stage extra cash before the contract date |   |   |   |   |   |
| after a standard \$600,000 order is staged ahead | 437536 |   |   |   |   |   |   |
| On hand plus one \$1.5M special order, less days 1 to 7 | 27813.2 | One special order covers the week, with little to spare |   |   |   |   |   |
| Standard order limit, less peak day | -224774 | Standard orders do not keep up with a peak day |   |   |   |   |   |
| Orders: call Delaware Valley Armored by 11:00 am for next business day. Standard limit \$600,000 a day. Special order up to \$1,500,000 a day needs CEO or CFO sign-off, any location, any weekday. Currency is paid for from the Penn-Jersey overnight account, so leave \$1.5M there. If branch cash has … |   |   |   |   |   |   |   |

**Sheet: Color today**

| What color are we? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Type the day's reading in column B. The highest color on any one measure is the color of the credit union |   |   |   |   |   |   |
| Measure | Reading | Color | Yellow at | Orange at | Red at | How it is read |
| Liquidity ratio | 0.1267 | Green | 0.12 | 0.11 | 0.09 | Below. Cash and overnight plus unpledged AFS, over last month-end assets. Orange is the ALCO action level, Red the policy minimum |
| Cash and overnight, all accounts | 10644435 | Green | 7500000 | 6000000 | 4500000 | Below. 10:00 am position. Operating minimums add up to \$3.7M |
| Net share outflow, one day | 57946 | Green | 1000000 | 2000000 | 4000000 | At or above. Shown: worst day, week of 8/28. Outflow positive |
| Net share outflow, 5 business days | -1530571 | Green | 1500000 | 3000000 | 6000000 | At or above. Shown: week of 8/28. Negative means shares grew |
| Net share outflow, 30 days | -416875 | Green | 2500000 | 5000000 | 10000000 | At or above. Shown: month of August |
| Strike fund withdrawals, 5 business days | 0 | Green | 250000 | 1000000 | – | At or above. R-01 only. No August activity data in the files; shown as zero |
| Loans to shares | 0.8795 | Green | 0.9 | 0.92 | – | At or above. Orange is the ALCO action level. Over 95% breaks policy and goes to the Board |
| FHLBank remaining borrowing capacity | 34698334 | Green | 30000000 | 23000000 | – | Below. Under \$23.0M, FHLBank rather than policy becomes the limit. Red if FHLBank declines an advance |
| Core or online banking down, hours | 0 | Green | 4 | 24 | 48 | At or above. Hours in a row. The vendor contract promises recovery in 24 hours |
| Members asking if their money is safe, one day | 0 | Green | 10 | 30 | – | At or above. Branch, phone and social media combined. No history yet, so these are starting values |
| Labor: 0 none, 1 no ratified contract by 10/19 or strike authorized, 2 walkout | 0 | Green | 1 | 2 | – | Contract runs out Saturday 10/31/2026. Yellow starts Monday 10/19 if nothing is ratified |
| Lender news: 0 none, 1 Penn-Jersey cuts or ends the line, 3 FHLBank declines an advance | 0 | Green | 1 | – | 3 | Any refusal counts, whatever the reason given |
| Color of the credit union |   | Green |   |   |   |   |
| What color would each stress run be, if we did nothing? |   |   |   |   |   |   |
| Measure | S1 day 7 | S1 day 30 | S2 day 7 | S2 day 30 | S3 day 7 | Note |
| Share outflow | 3844179 | 8496091 | 1665407 | 6926121 | 15709979 | 5-day trigger at day 7, 30-day trigger at day 30 |
| Cash and overnight left | 6410256 | 828344 | 8634028 | 2428314 | -5815544 | Negative means the cash is gone |
| Liquidity ratio | 0.1062 | 0.0776 | 0.117 | 0.0859 | 0.042 |   |
| Color by the numbers alone | Orange | Red | Yellow | Red | Red |   |

**Sheet: History**

| Would the triggers have gone off last year? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trigger settings run against the weekly liquidity log, 8/29/2025 to 8/28/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net change and worst day: negative is an outflow. Ratio uses the latest month-end bonds and assets. Colors use the settings on Color today. The log is weekly, so this is a close stand-in for the daily measures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Total cash | Total shares | Net change | Worst day | Liquidity ratio | Cash | 5 days | One day | 4 weeks | Ratio | Color | Note in log | Month end | AFS unpledged | Total assets |
| 2025-08-29 | 11269170 | 160263211 | 613211 | -342282 | 0.1473 | Green | Green | Green | – | Green | Green |   | 2025-08-29 | 15640536 | 182653171 |
| 2025-09-05 | 11504387 | 160666785 | 403574 | -624909 | 0.1486 | Green | Green | Green | – | Green | Green |   | 2025-09-30 | 15585753 | 183249403 |
| 2025-09-12 | 11323964 | 160553886 | -112899 | -329565 | 0.1476 | Green | Green | Green | – | Green | Green |   | 2025-10-31 | 15468352 | 183971411 |
| 2025-09-19 | 11252838 | 160303460 | -250426 | -392458 | 0.1472 | Green | Green | Green | – | Green | Green |   | 2025-11-28 | 15167665 | 182229688 |
| 2025-09-26 | 11139516 | 160388103 | 84643 | -364708 | 0.1466 | Green | Green | Green | Green | Green | Green |   | 2025-12-31 | 15101372 | 180499487 |
| 2025-10-03 | 11006053 | 160178303 | -209800 | -264621 | 0.1451 | Green | Green | Green | Green | Green | Green | Quarter-end dividend posted | 2026-01-30 | 14982772 | 182455283 |
| 2025-10-10 | 11641745 | 160917607 | 739304 | -352313 | 0.1486 | Green | Green | Green | Green | Green | Green |   | 2026-02-27 | 14477365 | 183766382 |
| 2025-10-17 | 11446605 | 160843664 | -73943 | -201661 | 0.1475 | Green | Green | Green | Green | Green | Green |   | 2026-03-31 | 14382652 | 187591675 |
| 2025-10-24 | 11267557 | 160554009 | -289655 | -595059 | 0.1465 | Green | Green | Green | Green | Green | Green |   | 2026-04-30 | 13827723 | 187056331 |
| 2025-10-31 | 11524888 | 161052253 | 498244 | -214488 | 0.1467 | Green | Green | Green | Green | Green | Green |   | 2026-05-29 | 13758873 | 186793864 |
| 2025-11-07 | 8945279 | 158473056 | -2579197 | -2095181 | 0.1327 | Green | Yellow | Orange | Green | Green | Orange | Final holiday club payout Mon 11/3, product retired | 2026-06-30 | 13260118 | 186489915 |
| 2025-11-14 | 8439471 | 157931622 | -541434 | -331302 | 0.13 | Green | Green | Green | Yellow | Green | Yellow |   | 2026-07-31 | 13084937 | 186180952 |
| 2025-11-21 | 8526762 | 157990526 | 58904 | -497401 | 0.1304 | Green | Green | Green | Yellow | Green | Yellow |   | 2026-08-31 | 13003876 | 186682169 |
| 2025-11-28 | 9694443 | 159223797 | 1233271 | -150026 | 0.1364 | Green | Green | Green | Green | Green | Green | Thanksgiving |   |   |   |
| 2025-12-05 | 9393067 | 158962983 | -260814 | -267907 | 0.1348 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2025-12-12 | 8371970 | 157864749 | -1098234 | -738446 | 0.1292 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2025-12-19 | 8456815 | 157911282 | 46533 | -534978 | 0.1296 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2025-12-26 | 7877524 | 157453515 | -457767 | -320651 | 0.1265 | Green | Green | Green | Green | Green | Green | Holiday week |   |   |   |
| 2026-01-02 | 8078388 | 157698161 | 244646 | -513171 | 0.1284 | Green | Green | Green | Green | Green | Green | New Year short week |   |   |   |
| 2026-01-09 | 9033411 | 158448696 | 750535 | -258909 | 0.1337 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-01-16 | 9680446 | 158942399 | 493703 | -313128 | 0.1373 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-01-23 | 9051039 | 158307788 | -634611 | -210565 | 0.1338 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-01-30 | 10221090 | 159195134 | 887346 | -141166 | 0.1381 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-02-06 | 9162182 | 158133745 | -1061389 | -511510 | 0.1323 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-02-13 | 9816390 | 158689580 | 555835 | -83753 | 0.1359 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-02-20 | 10251718 | 158893167 | 203587 | -570722 | 0.1383 | Green | Green | Green | Green | Green | Green | Tax refunds starting |   |   |   |
| 2026-02-27 | 11650459 | 160292054 | 1398887 | 0 | 0.1422 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-03-06 | 11258909 | 160061080 | -230974 | -454615 | 0.14 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-03-13 | 11347577 | 160124246 | 63166 | -126543 | 0.1405 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-03-20 | 14320604 | 161418138 | 1293892 | -81702 | 0.1567 | Green | Green | Green | Green | Green | Green | New \$2.0M FHLBank advance 3/16 |   |   |   |
| 2026-03-27 | 14801397 | 162122800 | 704662 | -397393 | 0.1593 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-04-03 | 14823354 | 162199364 | 76564 | -171804 | 0.1557 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-04-10 | 13761917 | 161273337 | -926027 | -580218 | 0.15 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-04-17 | 13267176 | 160865200 | -408137 | -574887 | 0.1474 | Green | Green | Green | Green | Green | Green | Tax payments |   |   |   |
| 2026-04-24 | 13052647 | 160706356 | -158844 | -354086 | 0.1463 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-05-01 | 13459953 | 161293439 | 587083 | -93573 | 0.1459 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-05-08 | 11986766 | 160047613 | -1245826 | -832504 | 0.138 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-05-15 | 12078370 | 160198498 | 150885 | -193121 | 0.1385 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-05-22 | 11349039 | 159849533 | -348965 | -723278 | 0.1346 | Green | Green | Green | Green | Green | Green | 14-month certificate special ended |   |   |   |
| 2026-05-29 | 12395584 | 160889069 | 1039536 | -698696 | 0.14 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-06-05 | 11539138 | 160340165 | -548904 | -357555 | 0.1354 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-06-12 | 11001889 | 159703314 | -636851 | -281508 | 0.1326 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-06-19 | 12285165 | 161026816 | 1323502 | -399710 | 0.1394 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-06-26 | 11696136 | 160453908 | -572908 | -453482 | 0.1363 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-07-03 | 11220178 | 160123121 | -330787 | -169145 | 0.1313 | Green | Green | Green | Green | Green | Green | Holiday week |   |   |   |
| 2026-07-10 | 11359508 | 160382026 | 258905 | -322897 | 0.132 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-07-17 | 10843564 | 159861721 | -520305 | -393607 | 0.1292 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-07-24 | 10165783 | 159406449 | -455272 | -294941 | 0.1256 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-07-31 | 10526164 | 160030937 | 624488 | -217026 | 0.1268 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-08-07 | 10909906 | 160112059 | 81122 | -714888 | 0.1289 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-08-14 | 9970614 | 159474654 | -637405 | -395949 | 0.1238 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-08-21 | 9312222 | 158998301 | -476353 | -288649 | 0.1203 | Green | Green | Green | Green | Green | Green |   |   |   |   |
| 2026-08-28 | 10706329 | 160528872 | 1530571 | -57946 | 0.1278 | Green | Green | Green | Green | Green | Green |   |   |   |   |
|   | Green | Yellow | Orange | Red |   |   |   |   |   |   |   |   |   |   |   |
| Weeks | 50 | 2 | 1 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Lowest | 7877524 |   | -2579197 | -2095181 | 0.1203 |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Stress needs**

| Net cash need |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the stress run accepted by ALCO on 9/9/2026. Runoff rates and cash flows are unchanged |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share category | Balance | S0 day 7 | S0 day 30 | S0 day 90 | S1 day 7 | S1 day 30 | S1 day 90 | S2 day 7 | S2 day 30 | S2 day 90 | S3 day 7 | S3 day 30 | S3 day 90 |
| Local 1190 strike &amp; relief fund (R-01, full balance) | 3882978 | 0 | 0 | 0 | 0.35 | 0.7 | 1 | 0 | 0.05 | 0.1 | 0.6 | 0.85 | 1 |
| Other uninsured balances, excl. R-01 and public unit | 6502279 | 0 | 0.01 | 0.02 | 0.04 | 0.08 | 0.12 | 0.05 | 0.18 | 0.35 | 0.45 | 0.65 | 0.75 |
| Regular shares – insured | 51527996 | 0 | 0 | 0 | 0.015 | 0.035 | 0.055 | 0.005 | 0.02 | 0.045 | 0.06 | 0.11 | 0.135 |
| Share drafts – insured | 30228934 | 0.004 | 0.005 | 0.005 | 0.035 | 0.075 | 0.11 | 0.01 | 0.025 | 0.04 | 0.13 | 0.215 | 0.24 |
| Money market – insured | 18332529 | 0 | 0.002 | 0.003 | 0.015 | 0.03 | 0.05 | 0.02 | 0.08 | 0.16 | 0.12 | 0.22 | 0.26 |
| Share certificates – insured | 39708271 | 0.001 | 0.002 | 0.004 | 0.003 | 0.015 | 0.035 | 0.01 | 0.055 | 0.15 | 0.03 | 0.085 | 0.12 |
| IRA – insured | 8314825 | 0 | 0.001 | 0.002 | 0 | 0.005 | 0.01 | 0.002 | 0.015 | 0.04 | 0.005 | 0.02 | 0.04 |
| Public unit (R-25) | 1950000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 | 0 | 0.5 |
| Total shares | 160447812 | Ties to balance sheet |   |   |   |   |   |   |   |   |   |   |   |
| Cumulative cash flow |   | S0 day 7 | S0 day 30 | S0 day 90 | S1 day 7 | S1 day 30 | S1 day 90 | S2 day 7 | S2 day 30 | S2 day 90 | S3 day 7 | S3 day 30 | S3 day 90 |
| Runoff: Local 1190 strike &amp; relief fund (R-01, full balance) |   | 0 | 0 | 0 | 1359042 | 2718085 | 3882978 | 0 | 194149 | 388298 | 2329787 | 3300531 | 3882978 |
| Runoff: Other uninsured balances, excl. R-01 and public unit |   | 0 | 65023 | 130046 | 260091 | 520182 | 780273 | 325114 | 1170410 | 2275798 | 2926026 | 4226481 | 4876709 |
| Runoff: Regular shares – insured |   | 0 | 0 | 0 | 772920 | 1803480 | 2834040 | 257640 | 1030560 | 2318760 | 3091680 | 5668080 | 6956279 |
| Runoff: Share drafts – insured |   | 120916 | 151145 | 151145 | 1058013 | 2267170 | 3325183 | 302289 | 755723 | 1209157 | 3929761 | 6499221 | 7254944 |
| Runoff: Money market – insured |   | 0 | 36665 | 54998 | 274988 | 549976 | 916626 | 366651 | 1466602 | 2933205 | 2199903 | 4033156 | 4766458 |
| Runoff: Share certificates – insured |   | 39708 | 79417 | 158833 | 119125 | 595624 | 1389789 | 397083 | 2183955 | 5956241 | 1191248 | 3375203 | 4764993 |
| Runoff: IRA – insured |   | 0 | 8315 | 16630 | 0 | 41574 | 83148 | 16630 | 124722 | 332593 | 41574 | 166297 | 332593 |
| Runoff: Public unit (R-25) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 975000 | 0 | 0 | 975000 |
| Total share runoff |   | 160624 | 340565 | 511652 | 3844179 | 8496091 | 13212037 | 1665407 | 6926121 | 16389052 | 15709979 | 27268969 | 33809954 |
| New loan fundings |   | 850000 | 3630000 | 10900000 | 850000 | 3300000 | 8200000 | 850000 | 3450000 | 9000000 | 850000 | 2300000 | 3600000 |
| HELOC and card draws, net |   | 60000 | 240000 | 710000 | 140000 | 520000 | 1280000 | 110000 | 420000 | 1150000 | 420000 | 950000 | 1450000 |
| Operating expense, dividends and interest paid |   | 190000 | 810000 | 2430000 | 190000 | 810000 | 2430000 | 190000 | 850000 | 2610000 | 260000 | 980000 | 2740000 |
| Loan payments received |   | -820000 | -3530000 | -10600000 | -790000 | -3310000 | -9650000 | -805000 | -3430000 | -10200000 | -780000 | -3250000 | -9300000 |
| Net cash need |   | 440624 | 1490565 | 3951652 | 4234179 | 9816091 | 15472037 | 2010407 | 8216121 | 18949052 | 16459979 | 28248969 | 32299954 |
| Net cash need in the accepted stress file |   | 440624 | 1490565 | 3951652 | 4234179 | 9816091 | 15472037 | 2010407 | 8216121 | 18949052 | 16459979 | 28248969 | 32299954 |
| Difference |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Sheet: Securities**

| Investment holdings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 8/31/2026. Prices from the Bartram month-end file |   |   |   |   |   |   |   |   |   |   |   |   |
| CUSIP | Class | Type | Description | Coupon % | Maturity | Book | Par | Market value | Pledged to | Group | Discount window % | Lendable if pledged to the Fed |
| 91282ZRJ1 | AFS | US Treasury | US Treasury Note | 0.875 | 2026-09-30 | 999800 | 1000000 | 997420 | None | T&amp;A | 0.97 | 967497 |
| 91282ZC32 | AFS | US Treasury | US Treasury Note | 2.625 | 2027-05-31 | 1497150 | 1500000 | 1484415 | None | T&amp;A | 0.97 | 1,439,882.55 |
| 3130ZZ924 | AFS | Agency | FHLB Bullet | 1.25 | 2026-12-21 | 1000000 | 1000000 | 991680 | None | T&amp;A | 0.97 | 961930 |
| 3135ZZ0M8 | AFS | Agency | FNMA Bullet | 0.75 | 2027-10-08 | 1498950 | 1500000 | 1448220 | None | T&amp;A | 0.97 | 1,404,773.40 |
| 3133ZZA67 | AFS | Agency | FFCB Bullet | 4.125 | 2028-03-20 | 1501800 | 1500000 | 1505130 | None | T&amp;A | 0.97 | 1,459,976.10 |
| 3130ZZ239 | AFS | Agency | FHLB Callable | 3.875 | 2029-06-15 | 1000000 | 1000000 | 996150 | None | T&amp;A | 0.97 | 966266 |
| 3132ZZT28 | AFS | MBS | FHLMC 15-yr pool | 2 | 2036-04-01 | 1868477 | 1842316 | 1702982 | None | MBS | 0.95 | 1,617,832.90 |
| 3135ZZTD7 | AFS | MBS | FNMA 15-yr pool | 2.5 | 2035-09-01 | 1299386 | 1275408 | 1200389 | None | MBS | 0.95 | 1,140,369.55 |
| 3618ZZQF0 | AFS | MBS | GNMA II 30-yr pool | 5 | 2053-07-20 | 1152012 | 1156290 | 1151480 | None | MBS | 0.95 | 1093906 |
| 3132ZZEV0 | AFS | CMO | FHLMC REMIC PAC, seq. pay | 3 | 2042-11-15 | 955131 | 948115 | 912134 | None | MBS | 0.95 | 866527 |
| 8316ZZTH9 | AFS | SBA | SBA 7(a) pool, Prime-based floater | 5.625 | 2044-03-25 | 619524 | 612480 | 613876 | None | MBS | 0.95 | 583182 |
| 91282ZT18 | AFS | US Treasury | US Treasury Note | 3.5 | 2028-01-31 | 1994000 | 2000000 | 1985940 | Penn-Jersey Corp. FCU | T&amp;A | 0.97 | 0 |
| 3133ZZKN9 | AFS | Agency | FFCB Bullet | 1 | 2028-08-17 | 1749125 | 1750000 | 1660452 | Penn-Jersey Corp. FCU | T&amp;A | 0.97 | 0 |
| 3130ZZMH6 | AFS | Agency | FHLB Bullet | 2.75 | 2027-12-10 | 1501200 | 1500000 | 1478580 | Penn-Jersey Corp. FCU | T&amp;A | 0.97 | 0 |
| 3135ZZNY7 | HTM | MBS | FNMA 15-yr pool | 1.5 | 2036-02-01 | 2258060 | 2214870 | 1991301 | None | MBS | 0.95 | 1,891,735.95 |
| 3132ZZJF0 | HTM | MBS | FHLMC 20-yr pool | 2 | 2041-05-01 | 2013726 | 1968452 | 1708853 | None | MBS | 0.95 | 1,623,410.35 |
| 3130ZZUN4 | HTM | Agency | FHLB Bullet | 1.05 | 2030-02-12 | 1250000 | 1250000 | 1128588 | None | T&amp;A | 0.97 | 1,094,730.36 |
| 3133ZZ8P8 | HTM | Agency | FFCB Bullet | 1.72 | 2031-03-04 | 1000000 | 1000000 | 900640 | None | T&amp;A | 0.97 | 873621 |
| Totals |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | AFS, all |   |   | 18636555 | 18584609 | 18128848 |   |   |   |   |
|   |   |   | AFS unpledged – Treasuries, agencies |   |   | 7497700 | 7500000 | 7423015 |   |   |   |   |
|   |   |   | AFS unpledged – MBS, CMO, SBA |   |   | 5894530 | 5834609 | 5580861 |   |   |   |   |
|   |   |   | AFS unpledged, total |   |   | 13392230 | 13334609 | 13003876 |   |   |   |   |
|   |   |   | HTM, all |   |   | 6521786 | 6433322 | 5729382 |   |   |   | 5,483,497.46 |
|   |   |   | Check: AFS total to balance sheet |   |   |   |   | 0 |   |   |   |   |
|   |   |   | Pledged to Penn-Jersey |   |   | 5244325 | 5250000 | 5124972 |   |   |   |   |
| HTM bonds cannot be sold without calling the whole classification into question, but they can be pledged. They are not in the liquidity ratio either, so pledging them to the discount window costs nothing in the ratio. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Every typed-in number lives here or on Stress needs, Securities, Currency and History (yellow cells, blue type) |   |   |
| Item | Value | Where it comes from |
| Balance sheet |   |   |
| Balance date | 2026-08-31 | Month-end file |
| Vault, teller and ATM cash | 2084310 | Month-end file, Balance sheet N6 |
| Federal Reserve account | 4612905 | Month-end file, N7 |
| Penn-Jersey Corporate overnight shares | 3947220 | Month-end file, N8. Perpetual contributed capital (\$612,000) is left out |
| Loans | 141119288 | Month-end file, N15 |
| Total assets | 186682169 | Month-end file, N20 |
| Public unit shares | 1950000 | Month-end file, N27 |
| Total shares | 160447812 | Month-end file, N28 |
| Total shares, prior month end | 160030937 | Month-end file, M28 |
| FHLBank advances outstanding | 5000000 | Month-end file, N29. Agrees with FHLBank statement (\$3.0M + \$2.0M) |
| Net worth | 20318446 | Month-end file, N31 |
| Nonmember shares | 0 | None shown in the month-end file. Listing service not used since 2023 |
| Policy 4.20 |   |   |
| Operating minimum, Federal Reserve account | 2500000 | Section 3 |
| Operating minimum, vault, teller and ATM cash | 1200000 | Section 3 |
| Total borrowings, maximum % of total assets | 0.15 | Section 3. ALCO action level is 12% |
| Public unit and nonmember shares, maximum % of total shares | 0.05 | Section 3. ALCO action level is 4% |
| Liquidity ratio, minimum | 0.09 | Section 3 |
| Liquidity ratio, ALCO action level | 0.11 | Section 3 |
| Loans to shares, maximum | 0.95 | Section 3. ALCO action level is 92% |
| Coverage standard, all sources | 1.1 | Section 6(a) |
| Coverage standard, largest source out, day 7 | 1 | Section 6(b) |
| Controller borrowing and sale authority when CFO is away | 1000000 | Section 4. Read as one combined total, the tighter reading |
| Lenders and other sources |   |   |
| FHLBank maximum borrowing capacity | 41198334 | Statement 8/31/2026 |
| FHLBank usage (advances and \$1.5M letter of credit) | 6500000 | Statement 8/31/2026 |
| FHLBank remaining borrowing capacity | 34698334 | Agrees with statement: \$34,698,334 |
| FHLBank activity stock, % of each new advance | 0.04 | Statement 8/31/2026. Taken from our account at funding |
| Penn-Jersey line amount | 6000000 | Confirmation dated 9/1/2026. Advised, not committed |
| Penn-Jersey lendable % | 0.95 | Confirmation. 95% of market value pledged |
| Penn-Jersey available (lesser of line and lendable value) | 4868723 | Agrees with confirmation: \$4,868,723 |
| Discount window lendable value | 0 | Status report 8/31/2026. Nothing pledged, so nothing is counted |
| Bank CDs maturing in 90 days | 498000 | Maturity only. Early withdrawal is at the bank's discretion |
| Auto participation, planning size | 4000000 | ALCO planning size. \$11.2M qualifies. Last sale June 2024, \$4.1M |
| Bank CD – Conestoga Valley Bank | 249000 | 2026-10-19 |
| Bank CD – First Piedmont Savings | 249000 | 2026-11-16 |
| Bank CD – Lakeland Merchants Bank | 249000 | 2027-01-25 |
| Bank CD – Great Plains State Bank | 249000 | 2027-03-15 |
| Bank CD – Harbor Point Bank, N.A. | 249000 | 2027-05-24 |
| Bank CD – Bitterroot Community Bank | 249000 | 2027-08-09 |
| Bank CD – Cumberland Trust Bank | 249000 | 2027-11-22 |
| Bank CD – Red River National Bank | 249000 | 2028-02-14 |
| Bank CD – Oconee Savings Bank | 249000 | 2028-06-12 |
| Bank CD – Three Forks Bank | 249000 | 2028-09-18 |

… (1 more sheets in the original file: Test log)

## TWFCU\_Contingency\_Funding\_Plan\_2026.docx

[Open the file](output/TWFCU_Contingency_Funding_Plan_2026.docx) · Word document, 103 KB

Tacony Works Federal Credit Union

| **For Board vote**    | September 24, 2026. Takes effect when adopted        | **Balances as of** | August 31, 2026                    |
|-----------------------|------------------------------------------------------|--------------------|------------------------------------|
| **Replaces**          | Plan approved March 28, 2019                         | **Owner**          | Gloria Gonzalez, CFO               |
| **Next Board review** | By September 2027, and after any Orange or Red event | **Backup file**    | TWFCU_CFP_Workbook_2026-08-31.xlsx |

#### 1. Where we stand

On August 31 balances, the credit union can meet all three stress runs that ALCO accepted on September 9, and it passes both tests in Policy 4.20. The color is **Green**. The tight case is a run on shares. If FHLBank Pittsburgh could not be used in the first week of a run, everything else would cover **116%** of the cash needed, with \$2.7M left over.

[TABLE]

Three weak spots sit behind those results. Section 10 has the fixes, with a name and a date for each.

- **Two people hold the keys to the biggest source.** Only Marvin Petrov and Gloria Gonzalez can draw at FHLBank. With both out of reach, the rest of the team can raise \$7.9M. That is 188% of the first-week need in a strike but only 48% in a run.

- **The first week of a run leans on selling mortgage bonds in time.** They take three to four business days to settle. Without them, and without FHLBank, cover falls to 85%.

- **Ordinary business is wearing down the cushion.** The liquidity ratio fell from 15.5% in March to 12.7% in August. With no strike and no action, the base run puts it near 11.9% at the end of September, which is Yellow, and 10.8% at the end of November, below the 11.0% level where ALCO must act.

Two low-cost moves do most of the repair: pledge the held-to-maturity bonds to the Federal Reserve, and take two bonds back from Penn-Jersey Corporate. Together they lift the 116% to 170%, and they keep the base-case liquidity ratio at 12.7% at the end of November. Neither is counted in the results above.

**Contents**

| [1. Where we stand](#where-we-stand)                                                  | [1](#where-we-stand)                         | [9. What we say, and who says it](#what-we-say-and-who-says-it)                                  | [8](#what-we-say-and-who-says-it)                    |
|---------------------------------------------------------------------------------------|----------------------------------------------|--------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [2. Who does what](#who-does-what)                                                    | [2](#who-does-what)                          | [10. What to fix ahead of time](#what-to-fix-ahead-of-time)                                      | [9](#what-to-fix-ahead-of-time)                      |
| [3. What color are we?](#what-color-are-we)                                           | [3](#what-color-are-we)                      | [11. Testing and keeping it current](#testing-and-keeping-it-current)                            | [10](#testing-and-keeping-it-current)                |
| [4. What we do at each color](#what-we-do-at-each-color)                              | [4](#what-we-do-at-each-color)               | [Appendix A. How this plan answers NCUA](#appendix-a.-how-this-plan-answers-ncua)                | [10](#appendix-a.-how-this-plan-answers-ncua)        |
| [5. Where the money comes from](#where-the-money-comes-from)                          | [5](#where-the-money-comes-from)             | [Appendix B. Contacts and access](#appendix-b.-contacts-and-access)                              | [11](#appendix-b.-contacts-and-access)               |
| [6. Does it cover the stress runs?](#does-it-cover-the-stress-runs)                   | [6](#does-it-cover-the-stress-runs)          | [Appendix C. Resolutions for September 24, 2026](#appendix-c.-resolutions-for-september-24-2026) | [12](#appendix-c.-resolutions-for-september-24-2026) |
| [7. Three kinds of trouble, three responses](#three-kinds-of-trouble-three-responses) | [6](#three-kinds-of-trouble-three-responses) | [Appendix D. First-day sheet](#appendix-d.-first-day-sheet)                                      | [13](#appendix-d.-first-day-sheet)                   |
| [8. Cash in the branches](#cash-in-the-branches)                                      | [7](#cash-in-the-branches)                   | [Appendix E. Holding statement for members](#appendix-e.-holding-statement-for-members)          | [14](#appendix-e.-holding-statement-for-members)     |

#### 2. Who does what

Policy 4.20 section 4 sets who may approve what. This plan does not change it. Resolution 2 in Appendix C would add to it.

[TABLE]

##### Who may approve

| **Action**                                   | **One signature**                                                 | **Two signatures**   | **Higher**                        |
|----------------------------------------------|-------------------------------------------------------------------|----------------------|-----------------------------------|
| New borrowing, all lenders, any 30 days      | CFO to \$3.0M                                                     | CEO + CFO to \$10.0M | Executive Committee above \$10.0M |
| Sale of AFS bonds, per trade date            | CFO to \$2.0M                                                     | CEO + CFO above      |                                   |
| Nonmember certificates                       | CFO to \$1.0M                                                     |                      | ALCO above                        |
| Auto participation sale                      |                                                                   |                      | ALCO, with notice to the Board    |
| Slow or stop new loans                       | CEO, on ALCO's recommendation                                     |                      |                                   |
| Pledge bonds to the Fed or FHLBank           | CFO                                                               |                      |                                   |
| Use the \$2.5M and \$1.2M operating minimums | CEO, in declared Red only                                         |                      |                                   |
| Release an outgoing wire                     | Petrov \$10.0M, Gonzalez \$5.0M, Rivera and Gutierrez \$1.0M each |                      |                                   |

One person may not fill both seats where two must approve. When the CFO is out, the Controller acts for her with a \$1.0M limit. This plan reads that as one total for borrowing and sales together.

#### 3. What color are we?

Joshua Rivera reads these measures every business day and posts the color by 10:00 am. **The highest color on any one line is our color.**

| **Measure**                                    | **Aug 31**   | **Yellow**                                                 | **Orange**    | **Red**             |
|------------------------------------------------|--------------|------------------------------------------------------------|---------------|---------------------|
| Liquidity ratio                                | 12.7%        | Below 12.0%                                                | Below 11.0%   | Below 9.0%          |
| Cash and overnight, all accounts               | \$10.6M      | Below \$7.5M                                               | Below \$6.0M  | Below \$4.5M        |
| Net share outflow, one day                     | \$0.06M\*    | \$1.0M                                                     | \$2.0M        | \$4.0M              |
| Net share outflow, 5 business days             | None\*       | \$1.5M                                                     | \$3.0M        | \$6.0M              |
| Net share outflow, 30 days                     | None         | \$2.5M                                                     | \$5.0M        | \$10.0M             |
| Strike fund withdrawals, 5 business days       | Not in files | \$250,000                                                  | \$1.0M        | –                   |
| Loans to shares                                | 88.0%        | 90.0%                                                      | 92.0%         | –                   |
| FHLBank remaining capacity                     | \$34.7M      | Below \$30.0M                                              | Below \$23.0M | Declines an advance |
| Penn-Jersey line                               | \$4.9M       | Cut or ended                                               | –             | –                   |
| Core or online banking down                    | None         | 4 hours                                                    | 24 hours      | 48 hours            |
| Members asking if their money is safe, one day | Not tracked  | 10                                                         | 30            | –                   |
| Local 1190 contract                            | Open         | No ratified contract by Mon., Oct 19, or strike authorized | Walkout       | –                   |

\* Week of August 28. Outflow, loan and question triggers are “at or above.” The ratio uses the day's cash and overnight funds plus unpledged AFS bonds, over last month-end assets.

##### Rules that settle arguments

1.  The numbers set the color. Nobody votes, and nobody may lower it. The CFO may raise it.

2.  When a measure hits Red, the CEO signs a Red declaration the same day. If he is away, the CFO signs. Until it is signed, the operating minimums (\$2.5M at the Fed, \$1.2M in branches and ATMs) stay untouched.

3.  We step down one color at a time, after 10 business days in a row with every measure inside the lower color. The CFO approves leaving Yellow or Orange. The CEO approves leaving Red.

4.  A known, one-time payout may be left out of the outflow lines only if the Controller wrote it in the log at least 5 business days before.

5.  If the CEO and CFO are both out of reach, the color still stands and the first-day sheet (Appendix D) takes over.

**Would these have cried wolf?** Run against the past 53 weekly readings, they give 50 Green, 2 Yellow, 1 Orange and no Red. All three alerts come from the final holiday club payout in November 2025, a product now retired. With no action from us, the strike run turns Orange in week one, the market squeeze turns Yellow, and the run on shares turns Red.

#### 4. What we do at each color

**Green.** Daily cash position, monthly measures to ALCO, and the tests in section 11. Each color below adds to the one before it.

| **Color**  | **Action**                                                                                                                  | **Who**                                    | **When**                                |
|------------|-----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|-----------------------------------------|
| **Yellow** | Email the color and cash position to ALCO                                                                                   | Rivera                                     | Daily, 10:30 am                         |
| **Yellow** | Name the cause: strike, market, run or not known. Short team call                                                           | Gonzalez                                   | Within 1 business day, then weekly      |
| **Yellow** | Call FHLBank and Penn-Jersey to confirm what is available today                                                             | Gonzalez                                   | Same day, then weekly                   |
| **Yellow** | Compare cash in each branch and ATM with its minimum and bond coverage. Order if short                                      | Gutierrez                                  | Daily, by 11:00 am                      |
| **Yellow** | Count member questions. Keep the holding statement ready                                                                    | McDonald                                   | Daily                                   |
| **Yellow** | List loans due to fund in 30 days. Refresh the participation data tape                                                      | Berry                                      | Within 2 business days                  |
| **Orange** | Call ALCO to meet. Tell the Board Chair                                                                                     | Gonzalez                                   | ALCO within 24 hours; Chair same day    |
| **Orange** | Draw at FHLBank to cover the next 5 business days and keep cash above \$7.5M                                                | Gonzalez                                   | By 2:00 pm                              |
| **Orange** | Place a special currency order, if the cause is a run, an outage or not known                                               | Gutierrez, with CEO or CFO sign-off        | By 11:00 am                             |
| **Orange** | Recommend which loans to slow, indirect auto first. CEO decides                                                             | ALCO, Petrov                               | At the ALCO meeting                     |
| **Orange** | Strike or market only: start the participation sale (cash in about 45 days) and list nonmember certificates (about 15 days) | Berry, Gonzalez                            | Within 2 business days of ALCO approval |
| **Orange** | Release the holding statement if the questions line is at Orange or an outage passes 24 hours                               | McDonald, after counsel                    | Same day                                |
| **Orange** | Courtesy call to NCUA                                                                                                       | Gonzalez                                   | Within 1 business day                   |
| **Red**    | Sign the Red declaration                                                                                                    | Petrov                                     | Same day                                |
| **Red**    | Draw at FHLBank up to \$10.0M. Put the Executive Committee on call for more                                                 | Petrov and Gonzalez                        | By 2:00 pm                              |
| **Red**    | In a run, sell Treasuries and agencies. Start mortgage bond sales the same day, because they settle in 3 to 4 business days | Petrov and Gonzalez                        | Same morning                            |
| **Red**    | Call the Board Chair, then NCUA. Brief the full Board                                                                       | Petrov; Gonzalez for NCUA                  | Same day; Board within 24 hours         |
| **Red**    | ALCO meets                                                                                                                  | Gonzalez                                   | Daily, 10:30 am                         |
| **Red**    | Stop new loans except share-secured loans and those already committed                                                       | Petrov, on ALCO's recommendation           | Same day                                |
| **Red**    | Use the operating minimums, last                                                                                            | Petrov approves, or Gonzalez if he is away | Only after every other same-day source  |

**Afterward.** Any Orange or Red event triggers this plan for Policy 4.20 section 6. Gloria Gonzalez writes it up within 30 days and the Board reviews the plan at its next meeting.

#### 5. Where the money comes from

This is what each source is good for after haircuts, existing use, required stock and policy caps. **The policy cap sets our borrowing limit.** FHLBank shows \$34.7M of capacity, but Policy 4.20 holds total borrowings to 15% of assets. With \$5.0M already out, that leaves \$23.0M across all lenders.

[TABLE]

Each line stands alone. The three lenders share the one cap, so their amounts do not add up. FHLBank is used first because it is cheapest and has the later cutoff, and it fills the cap by itself. Penn-Jersey and the discount window matter when FHLBank cannot be used.

**Not sources:** held-to-maturity bonds (they can be pledged, not sold), bonds already pledged to Penn-Jersey, the \$612,000 of contributed capital at Penn-Jersey, and three items from the 2019 plan: Commonwealth Corporate, its \$4.0M unsecured line, and the Central Liquidity Facility. The current files show no Facility membership.

#### 6. Does it cover the stress runs?

Yes, on both tests. In normal operations (the base run) sources cover the need more than 13 times over at every date. The run on shares is the case to watch.

**Run on shares: cash we can raise against cash needed (red line)**

(picture: Stacked bars for the run on shares. Cover is 250% at day 7, 116% at day 7 without FHLBank, 146% at day 30 and 129% at day 90.)

**Passing is not the same as comfortable.** If a run lasted 90 days and we used every source, the liquidity ratio would end near 7.9%, below the 9.0% minimum. Fix 5 brings it back to about 9.9%. As shares leave, loans to shares would pass the 95% limit: within the first week of a run (97.5%), and by day 90 in a strike (95.8%) or market squeeze (98.0%). The Board would need to approve or ratify those exceptions under Policy 4.20 section 7.

#### 7. Three kinds of trouble, three responses

The cause decides which sources hold up. **If the cause is not known, treat it as a run on shares.** That is the fastest and tightest case.

[TABLE]

##### How the cash would be raised

An illustration, to show size and who has to sign. Amounts are cumulative.

[TABLE]

The CEO and CFO together can fund the first week of a run. By day 30 it takes \$15.0M of new FHLBank money, so both Executive Committee members must approve. Selling every unpledged bond in a run would book a loss of about \$1.2M. Realized losses over \$250,000 in a quarter go to the Board within 2 business days.

#### 8. Cash in the branches

Members in a run want paper money, and in an outage the branches are the only place to get it. The run on shares calls for \$2.36M of currency in the first week and \$824,774 on the peak day, on top of a normal \$222,000. Branches and ATMs held \$884,310 above minimums on August 31.

[TABLE]

- **The standard order is too small.** It stops at \$600,000 a day. A special order goes up to \$1.5M a day, needs the CEO or CFO to sign, and arrives the next business day if called in by 11:00 am.

- **One special order plus cash on hand covers the week**, with only \$27,813 to spare. Order it on the first Orange day of a run or outage.

- **Stay inside bond coverage.** If branches already hold extra cash, shrink the order so no location goes over.

- **Leave \$1.5M at Penn-Jersey.** Currency is paid for from the overnight account there.

#### 9. What we say, and who says it

- **One voice.** Marvin Petrov speaks for the credit union, or Gloria Gonzalez if he is away. Samantha McDonald posts. Everyone else says: “Our branches are open and your insured savings are protected by the NCUA. Let me get you the official statement.”

- **Counsel first.** Garrison & Pell reviews any public statement about the safety of shares. The holding statement in Appendix E should be cleared now (fix 8).

- **Never say “all deposits are insured.”** \$11.6M of shares was over the insurance limit on August 31. \$1.5M of that is the sewer authority's, backed by an FHLBank letter of credit.

- **Never discuss a member's account.** That includes the strike fund. Directors and staff who know people at the plant or the local send account questions to Marvin Petrov.

- **NCUA.** Gloria Gonzalez makes the calls in section 4. A reportable cyber incident, including one at a vendor, has its own clock: NCUA must hear within 72 hours (12 CFR 748.1(c)). Maxine Gutierrez owns that notice.

#### 10. What to fix ahead of time

Local 1190's contract ends Saturday, October 31. Everything that matters for a strike or a run is due before then. The four fixes in bold matter most.

| **\#** | **Problem**                                                                                                       | **Fix**                                                                                                                                                                      | **Who**           | **By**                    |
|--------|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|---------------------------|
| **1**  | **No one can approve more than \$1.0M if the CEO and CFO are both out of reach**                                  | Vote on Resolution 2 (Appendix C)                                                                                                                                            | Katherine Webb    | Sep 24                    |
| 2      | The Executive Committee needs both members and has no alternate                                                   | Ask the Board to name one at this meeting                                                                                                                                    | Katherine Webb    | Sep 24                    |
| 3      | NCUA wants the approved plan **and the minutes** by September 30, six days after the vote                         | Have the Board approve the minutes of this item before it adjourns. Send both                                                                                                | Gloria Gonzalez   | Sep 30                    |
| **4**  | **Nothing is pledged at the discount window**                                                                     | Pledge the four held-to-maturity bonds (\$5.7M market, about \$5.5M lendable). Allow 2 business days. Add Joshua Rivera as a borrower. Take a \$100,000 test loan            | Gloria Gonzalez   | Pledge Sep 30; test Oct 7 |
| **5**  | **\$5.1M of good bonds sits at Penn-Jersey, behind a line worth nothing in a run**                                | Ask for two back (91282ZT18 and 3130ZZMH6, \$3.5M). The third still supports a \$1.6M line. Or, if ALCO prefers, take a \$3.0M FHLBank term advance, approved by CEO and CFO | Gloria Gonzalez   | Ask Sep 28; back Oct 5    |
| 6      | Four managers have no named backup, including the one who runs the daily cash position                            | Name and train one for each                                                                                                                                                  | Marvin Petrov     | Oct 2                     |
| 7      | Only Samantha McDonald has the website and social media logins                                                    | Give Maxine Gutierrez access                                                                                                                                                 | Samantha McDonald | Oct 2                     |
| 8      | The holding statement has not been to counsel                                                                     | Clear it with Garrison & Pell                                                                                                                                                | Samantha McDonald | Oct 2                     |
| 9      | \$12.3M of certificates matures by November 29, the most in the past year                                         | Set renewal offers. Report renewals weekly                                                                                                                                   | Gloria Gonzalez   | Oct 7                     |
| 10     | The Penn-Jersey line has never been drawn                                                                         | After the bonds are back, draw \$250,000 overnight and repay                                                                                                                 | Joshua Rivera     | Oct 8                     |
| **11** | **Only two people can draw at FHLBank. One is away October 12–16**                                                | Add Joshua Rivera to the portal. He makes a \$250,000 overnight draw to prove it                                                                                             | Gloria Gonzalez   | Oct 9                     |
| 12     | Deputies cannot release a wire over \$1.0M, and the armored service may not know they can sign for the CEO or CFO | Set up two-person release under Resolution 2. Put both deputies on file for special currency orders                                                                          | Maxine Gutierrez  | Oct 9                     |
| 13     | The strike fund could ask for \$1.4M to \$2.3M in one week                                                        | Ask its officers, privately, for 2 business days' notice of large withdrawals                                                                                                | Marvin Petrov     | Oct 9                     |
| 14     | The plan has never been practiced                                                                                 | Run the drill while Marvin Petrov is away. Gloria Gonzalez watches and does not help                                                                                         | Maxine Gutierrez  | Oct 14                    |
| 15     | In an outage, tellers see last night's balances                                                                   | Set a cash limit per member for offline mode and try it at one branch                                                                                                        | Maxine Gutierrez  | Oct 16                    |
| 16     | A participation sale takes about 45 days                                                                          | Refresh the data tape and confirm buyers are still interested                                                                                                                | Oscar Berry       | Oct 16                    |
| 17     | The stress runs start September 1. A walkout would run into late January                                          | Rerun the workbook on September 30 balances for ALCO on October 21. Ask Wissahickon Risk Services for stress dates starting November 1                                       | Joshua Rivera     | Oct 16                    |
| 18     | Branches would be about \$160,000 short on a peak day of a run                                                    | Take a standard \$600,000 order into the branches, inside bond coverage                                                                                                      | Maxine Gutierrez  | Oct 30                    |
| 19     | The sewer authority's letter of credit ends January 5, 2027 and covers its uninsured \$1.5M exactly               | Renew it                                                                                                                                                                     | Gloria Gonzalez   | Dec 4                     |

#### 11. Testing and keeping it current

NCUA found no record that the plan or any line had been tested. From now on every test goes in the Test log tab of the workbook, with the time asked and the time the cash arrived.

| **What**                                                  | **How often**                                                              | **Who**           | **Passes when**                                                                |
|-----------------------------------------------------------|----------------------------------------------------------------------------|-------------------|--------------------------------------------------------------------------------|
| Live draw at FHLBank, Penn-Jersey and the discount window | Every year. First round by October 9, 2026                                 | Gloria Gonzalez   | Cash is in the Fed account the same day. At least one draw is made by a backup |
| Drill using the first-day sheet                           | Every year. First on October 14, 2026                                      | Maxine Gutierrez  | The deputies finish by 4:30 pm without the CEO or CFO                          |
| Call-through of every phone number                        | Twice a year, April and October                                            | Samantha McDonald | Every number answers or is corrected                                           |
| Coverage on new balances                                  | Monthly, with the month-end numbers                                        | Joshua Rivera     | Both policy tests pass. A shortfall goes to the Board with a fix               |
| Stress runs                                               | Quarterly, accepted by ALCO                                                | Gloria Gonzalez   | New run is loaded in the workbook                                              |
| Color triggers                                            | Every year with the plan review                                            | Gloria Gonzalez   | Reset to current balances and outflow history                                  |
| Full plan                                                 | Board approves every year, by September, and after any Orange or Red event | Gloria Gonzalez   | Minutes show approval                                                          |

A line that has not had a live draw in the past 12 months is not counted as a source at the next annual review. FHLBank was last used on March 16, 2026. The Penn-Jersey line has never been used, and no result in this plan depends on it.

#### Appendix A. How this plan answers NCUA

| **Requirement or finding**                                                  | **Where**                                              |
|-----------------------------------------------------------------------------|--------------------------------------------------------|
| 12 CFR 741.12(d)(1). Sources are sufficient for normal and contingent needs | Sections 1 and 6; workbook, Coverage                   |
| 12 CFR 741.12(d)(2). Contingent sources are identified                      | Section 5; workbook, Sources                           |
| 12 CFR 741.12(d)(3). Range of stress events and likely responses            | Sections 4 and 7                                       |
| 12 CFR 741.12(d)(4). Lines of responsibility                                | Section 2; Appendix B                                  |
| 12 CFR 741.12(d)(5). Implementation and escalation procedures               | Sections 3 and 4; Appendix D                           |
| 12 CFR 741.12(d)(6). How often the plan is tested and updated               | Section 11                                             |
| Finding 3(a). Old sources listed, with no amounts                           | Section 5 states what each can provide today           |
| Finding 3(b). Stress results not connected to the plan                      | Section 6 sets sources against the runs ALCO accepted  |
| Finding 3(c). Same response whatever the cause                              | Section 7 separates strike, market and run             |
| Finding 3(d). Triggers in words; unclear who decides                        | Section 3 uses numbers. The Controller posts the color |
| Finding 3(e). Jobs given to positions that no longer exist                  | Section 2 names current staff and backups              |
| Finding 3(f). No testing; nothing pledged at the discount window            | Section 11, and fixes 4, 10, 11 and 14                 |

The rule on access to a federal source (12 CFR 741.12(c)) starts at \$250 million in assets. At \$186.7 million it does not apply to us, though fix 4 would put a working federal source in place.

#### Appendix B. Contacts and access

| **Name**          | **Office**       | **Cell**         | **Wire limit** | **FHLBank** | **Penn-Jersey** | **Discount window** |
|-------------------|------------------|------------------|----------------|-------------|-----------------|---------------------|
| Marvin Petrov     | \(215\) 555-0110 | \(267\) 555-0141 | \$10.0M        | Yes         | Yes             | Yes                 |
| Gloria Gonzalez   | \(215\) 555-0112 | \(267\) 555-0142 | \$5.0M         | Yes         | Yes             | Yes                 |
| Joshua Rivera     | \(215\) 555-0115 | \(267\) 555-0147 | \$1.0M         | View only   | Yes             | No                  |
| Maxine Gutierrez  | \(215\) 555-0118 | \(267\) 555-0150 | \$1.0M         | No          | View only       | No                  |
| Oscar Berry       | \(215\) 555-0121 | \(267\) 555-0153 | None           | No          | No              | No                  |
| Samantha McDonald | \(215\) 555-0124 | \(267\) 555-0158 | None           | No          | No              | No                  |
| Katherine Webb    | \(215\) 555-0163 | \(267\) 555-0164 | None           | No          | No              | No                  |
| Elijah Williamson | \(215\) 555-0166 | \(267\) 555-0167 | None           | No          | No              | No                  |

| **Outside contact**                 | **Phone**        | **Hours and cutoffs (ET)**          | **Use**                                |
|-------------------------------------|------------------|-------------------------------------|----------------------------------------|
| FHLBank Pittsburgh, Member Services | \(412\) 555-0171 | 8:30–5:00. Same-day advance by 2:00 | Advances, capacity                     |
| Penn-Jersey Corporate, Funds desk   | \(856\) 555-0174 | 8:00–4:30. Line draw by 1:00        | Overnight account, line                |
| Philadelphia Fed, Discount window   | \(215\) 555-0177 | 8:30–5:00. Same day by 4:00         | Primary credit, once bonds are pledged |
| Schuylkill Trust Custody            | \(215\) 555-0179 | 8:30–4:00                           | Pledges. 2 business days to the Fed    |
| Bartram Securities                  | \(610\) 555-0182 | 8:00–5:00                           | Bond sales                             |
| Liberty Bell Loan Exchange          | \(610\) 555-0185 | 9:00–5:00                           | Participation sale                     |
| CertBoard Listing Service           | \(800\) 555-0188 | 9:00–5:00                           | Nonmember certificates                 |
| Delaware Valley Armored             | \(215\) 555-0190 | By 11:00 am for next business day   | Currency                               |
| Ardmore Core Systems                | \(800\) 555-0193 | 24 hours, incident line             | Core, online, mobile                   |
| NCUA Eastern Region                 | \(703\) 555-0196 | 8:00–4:30. Region line after hours  | Regulator notice                       |
| Pa. Dept. of Banking & Securities   | \(717\) 555-0198 | 8:30–5:00                           | Courtesy notice only                   |
| Garrison & Pell LLP                 | \(215\) 555-0199 | On call                             | Public statements                      |

#### Appendix C. Resolutions for September 24, 2026

Two separate votes. The plan works without the second, but with a lower ceiling on what the deputies can do.

##### Resolution 1. Adopt the plan

RESOLVED, that the Board of Directors of Tacony Works Federal Credit Union approves the Contingency Funding Plan presented at this meeting, under Policy 4.20 section 6 and 12 CFR 741.12. It replaces the plan approved March 28, 2019.

RESOLVED FURTHER, that the Board has received the coverage results as of August 31, 2026, which meet both standards in Policy 4.20 section 6, and the list of fixes in section 10 of the plan. The CFO will report progress on the fixes at each Board meeting until they are done.

RESOLVED FURTHER, that the CFO will send the approved plan and the minutes approving it to NCUA by September 30, 2026.

##### Resolution 2. Cover for the CEO and CFO

RESOLVED, that when the color is Orange or Red and neither the CEO nor the CFO can be reached after 30 minutes of trying, the Board Chair and the Treasurer, acting together and in writing (email is enough), may approve the following for the Controller to carry out:

- new borrowing above the Controller's \$1,000,000 limit, within the 15% borrowing limit in Policy 4.20;

- sales of available-for-sale securities above that limit;

- outgoing wires above \$1,000,000 and up to \$5,000,000, released by the Controller and the VP Operations together.

This authority ends as soon as the CEO or CFO is reached. It is added to Policy 4.20 section 4 and will be reviewed with that policy in February 2027. It does not permit use of the operating minimums.

Adopted on: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Board Secretary: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Appendix D. First-day sheet

**For Joshua Rivera or Maxine Gutierrez.** Use it when the color is Orange or Red and Marvin and Gloria have not answered after 30 minutes. Keep trying them every 30 minutes. If one answers, they take over.

| Marvin (267) 555-0141 / (215) 555-0110         | Gloria (267) 555-0142 / (215) 555-0112            |
|------------------------------------------------|---------------------------------------------------|
| Joshua (267) 555-0147 / (215) 555-0115         | Maxine (267) 555-0150 / (215) 555-0118            |
| Katherine Webb (267) 555-0164 / (215) 555-0163 | Elijah Williamson (267) 555-0167 / (215) 555-0166 |

[TABLE]

| **You can, on your own**                                                                                                                                               | **You cannot**                                                                                                                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Move the overnight money. Borrow **or** sell up to \$1.0M in total (Joshua). Release wires up to \$1.0M each. Order currency. Switch tellers to offline mode (Maxine). | Go below \$2.5M at the Fed or \$1.2M in branches and ATMs. Use the discount window. Promise anything about a member's account, or discuss one. Stop withdrawals. |

**If only one of you is here:** Joshua can do every line. Maxine cannot draw on Penn-Jersey or sell bonds. She orders cash, calls the Board, keeps branches open and keeps calling. With both FHLBank users out, we can raise about \$7.9M: enough for week one of a strike, about half of week one of a run. **Finding Marvin or Gloria is the most useful thing you can do.**

#### Appendix E. Holding statement for members


… (the rest is in the original file)
