# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BDC\_indicative\_terms\_2026-03-13.xlsx

[Open the file](inputs/BDC_indicative_terms_2026-03-13.xlsx) · Excel workbook, 7 KB

**Sheet: Quotes**

| Bridger Divide Commodities LLC  –  indicative terms, Cheyenne Hub, winter 2026-27 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For: Laramie Range Energy Corporation, Gas Supply. Ref BDC-26-0318-LRE. Prepared by Chidi Sandoval, March 13, 2026. Held through Friday March 27, 2026, 2:00 pm MT. |   |   |   |   |   |   |
| Delivery month | FOM mid (\$/MMBtu) | FOM swap, LRE buys (\$/MMBtu) | Collar: LRE buys call at | Collar: LRE sells put at | Daily call strike (\$/MMBtu) | Daily call premium (\$/MMBtu per day) |
| Nov 2026 | 3.42 | 3.45 | 3.83 | 3.1 | not offered |   |
| Dec 2026 | 4.05 | 4.08 | 4.54 | 3.67 | 10 | 0.32 |
| Jan 2027 | 4.38 | 4.41 | 4.91 | 3.98 | 10 | 0.32 |
| Feb 2027 | 4.21 | 4.24 | 4.72 | 3.83 | 10 | 0.32 |
| Mar 2027 | 3.55 | 3.58 | 3.98 | 3.23 | not offered |   |

**Sheet: Sizing**

| Product | Range | Steps | Settles on | Notes |
|---|---|---|---|---|
| FOM swap | 0% to 80% of normal requirement, in LRE monthly shape | 5 points (1,500,000 MMBtu) | Cheyenne Hub FOM index | Price same at any size in range |
| FOM costless collar | 0% to 60% of normal requirement, in LRE monthly shape | 5 points | Cheyenne Hub FOM index | Swap plus collar not above 80% |
| Daily call | 0 to 250,000 MMBtu/d, every day Dec 1 to Feb 28 | 10,000 MMBtu/d | Cheyenne Hub daily index | 90 gas days. Price same at any size in range. Cash settled monthly |
| Combinations | Swaps or collars may be combined with daily calls at any size in range |   |   |   |

**Sheet: Terms**

| Margin | Two-way, cash, zero threshold, called weekly on swaps and collars. No margin on purchased calls. |
|---|---|
| Premium | Paid in full by LRE two business days after trade date. |
| Documentation | Existing ISDA and CSA dated June 4, 2019. |
| Daily index on weekends | Package price applies to each gas day in the package. |
| Status | Indicative. Not an offer until confirmed by phone. |

## GH-2026-03b\_results\_pack.pdf

[Open the file](inputs/GH-2026-03b_results_pack.pdf) · PDF, 119 KB

```
--- page 1 of 5 ---
GH-2026-03b  |  Market Risk Analytics  |  Internal
Page 1
Winter 2026-27 gas hedge program
Results pack, run GH-2026-03b
Laramie Range Energy Corporation, Market Risk Analytics, Cheyenne. Prepared by Kwame Kealoha, March 13, 2026. Internal.
1. Run summary
Item
Value
Run
GH-2026-03b (replaces 03a, which used the Feb 27 curve)
Curve date
March 13, 2026, Cheyenne Hub FOM forwards, mid
Engine
GasCost 4.6, method note MR-GH-07 v3.2
Paths
10,000 winters, seed 260313
Delivery period
November 1, 2026 to March 31, 2027 (151 gas days)
Programs
Seven (A to G), all at mid, before dealer bid/offer
Outputs
GH-2026-03b_scenarios.csv; var_backtest_500d.csv
2. Inputs
Table 1. Curve and volumes
Month
Forward $/MMBtu
Normal purchase
requirement, MMBtu
Baseload at FOM index,
MMBtu
Normal swing at daily
index, MMBtu
Nov
3.42
4,800,000
2,880,000
1,920,000
Dec
4.05
6,900,000
4,140,000
2,760,000
Jan
4.38
7,400,000
4,440,000
2,960,000
Feb
4.21
6,200,000
3,720,000
2,480,000
Mar
3.55
4,700,000
2,820,000
1,880,000
Winter
3.985
30,000,000
18,000,000
12,000,000
Requirement is net of company storage withdrawals. Baseload volumes are fixed and flat within the month. Whatever
the system needs above baseload is bought at the daily index; any surplus is sold back at the daily index. Plan cost is
normal requirement times forward: $119.56 million. All results below are shown as dollars over plan unless stated.
Table 2. Programs
Program
FOM swaps, % of
normal
Other
Option premium,
$M
A
Storage only
0%
None
0.00
B
Current program
40%
None
0.00
C
Larger swap book
60%
None
0.00
D
Maximum swap book
80%
None
0.00
E
Costless FOM collars
0%
Collars on 60%
0.00
F
Swaps plus daily calls
40%
Daily calls, 150,000 MMBtu/d
4.32
G
Swaps plus more daily calls
40%
Daily calls, 250,000 MMBtu/d
7.20
Swap and collar volumes follow the monthly shape of the normal requirement. Swaps and collars settle on the Cheyenne Hub FOM index.
Daily calls settle on the Cheyenne Hub daily index against a $10.00 strike, December 1 to February 28 (90 days), premium $0.32 per MMBtu
per day. Collar strikes by month: calls 3.83, 4.54, 4.91, 4.72, 3.98; puts 3.10, 3.67, 3.98, 3.83, 3.23.

--- page 2 of 5 ---
GH-2026-03b  |  Market Risk Analytics  |  Internal
Page 2
3. Hedge effectiveness
Average price paid on baseload supply, less the October 31 strip, regressed on the FOM index settle less the same
strip. 75 delivery months, November 2010 to March 2025.
Statistic
Value
Observations
75
Slope (s.e.)
1.023 (0.015)
Intercept (s.e.)
0.012 (0.010)
R-squared
0.984
Residual s.e., $/MMBtu
0.086
Slope test 0.80 to 1.25
Met
R-squared test 0.80
Met
Figure 1 and Table 3. Baseload price against the swap index
4. Value-at-risk backtest
One-day 99% VaR for the combined gas supply book (forward book plus cash book) against next-day P&L, March 4,
2024 to February 27, 2026. The forward book holds swaps and index supply. The cash book holds daily purchases
against the month's FOM mark.
Statistic
Value
Trading days
500
Expected exceptions at 99%
5.0
Actual exceptions
8
Exception rate
1.6%
Kupiec likelihood ratio (1 d.f.)
1.54
p-value
0.21
Result
Pass at 5%

--- page 3 of 5 ---
GH-2026-03b  |  Market Risk Analytics  |  Internal
Page 3
Figure 2. Daily P&L and VaR. Day-level data with the book split are in var_backtest_500d.csv.
5. Simulated winter cost
Table 5. Winter gas cost over plan, $ million, 10,000 winters
Program
Mean
Std. dev.
P95
CVaR95
s.e. of CVaR95
95% interval
A
3.22
31.9
60.7
85.9
1.7
82.6 to 89.1
B
3.22
23.1
42.8
65.2
1.6
62.1 to 68.3
C
3.22
19.5
35.7
56.7
1.6
53.6 to 59.8
D
3.22
17.0
29.1
50.2
1.6
47.0 to 53.4
E
3.23
23.2
42.7
63.2
1.5
60.2 to 66.2
F
7.04
21.4
46.3
62.0
1.0
60.0 to 63.9
G
9.59
20.8
48.0
61.5
0.8
59.9 to 63.1
P95 is the 95th percentile. CVaR95 is the average of the worst 5% of winters. Cost includes option premium and all hedge settlements. Each
standard error is for that program's own estimate (bootstrap, 1,000 draws).
Figure 3. CVaR95 with 95% intervals

--- page 4 of 5 ---
GH-2026-03b  |  Market Risk Analytics  |  Internal
Page 4
6. Limit scorecard
Table 6. Programs against policy GSP-RM-11
Program
CVaR95, $M
Within 60.0
Option
premium, $M
Within 6.0
Peak margin
P95, $M
Within 25.0
All three
A
85.9
No
0.00
Yes
0.0
Yes
No
B
65.2
No
0.00
Yes
16.5
Yes
No
C
56.7
Yes
0.00
Yes
24.8
Yes
Yes
D
50.2
Yes
0.00
Yes
33.1
No
No
E
63.2
No
0.00
Yes
18.4
Yes
No
F
62.0
No
4.32
Yes
16.5
Yes
No
G
61.5
No
7.20
No
16.5
Yes
No
Peak margin is the largest cash margin posted on swaps or collars at any weekly mark before settlement, 95th percentile across paths. The
25.0 figure is the Treasury sub-limit. Option premium is shown in its own column only.
7. Daily call valuation
Per 1 MMBtu/d of call, 90-day season
$
Average simulated payoff
3.28
Dealer premium (90 x $0.32)
28.80
Premium / simulated payoff
8.8x
Share of winters with any payoff
12.1%
8. Historical replay
Three winters replayed at 2026-27 sizes. Each is measured against its own plan: 2026-27 normal monthly volumes
times that winter's October 31 strip. Swaps are struck at the strip and collars at the same percentage of strip as today.
Baseload is today's monthly volume, flat by day.
Table 8. Replayed cost over plan, $ million
Winter
Days with daily index
above $20
Peak daily index,
$/MMBtu
A
B
C
D
E
2013-14
3
33.10
65.7
58.4
54.8
51.2
62.2
2020-21
7
128.50
219.8
221.6
222.5
223.4
220.1
2022-23
5
51.25
147.3
132.8
125.6
118.3
134.1
F and G are not shown. The replay tool carries FOM instruments only.
9. Swap settlements, 2010-11 to 2024-25
Fifteen winters of realized settlements total a loss of $17.9 million, an average of $1.19 million a winter. Nine winters
lost and six gained. Detail is in cheyenne_hub_history.xlsx, sheet Swap_Settlements.

--- page 5 of 5 ---
GH-2026-03b  |  Market Risk Analytics  |  Internal
Page 5
Appendix. Run diagnostics
Check
Result
Mean simulated FOM index against forward, each month
Within $0.0001
Mean simulated daily index against forward, each month
Within $0.0001
Mean simulated requirement against normal
30,000,000 MMBtu
Program A mean cost over plan
$3.22 million (s.e. 0.32)
Spike winters, per MR-GH-07 definition
123 of 10,000
Daily index residual window
500 trading days to February 27, 2026
Failed or repaired paths
0
```

## GH-2026-03b\_scenarios.csv

[Open the file](inputs/GH-2026-03b_scenarios.csv) · CSV table, 2.3 MB

| scen | fom\_nov | fom\_dec | fom\_jan | fom\_feb | fom\_mar | gda\_nov | gda\_dec | gda\_jan | gda\_feb | gda\_mar | vol\_nov | vol\_dec | vol\_jan | vol\_feb | vol\_mar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.4804 | 3.0202 | 3.8108 | 2.6774 | 2.2752 | 2.875 | 3.4549 | 3.8143 | 2.7742 | 2.1487 | 5493608 | 8102044 | 8503975 | 6867946 | 4696390 |
| 2 | 4.5351 | 6.281 | 8.1416 | 8.6008 | 6.3798 | 4.4494 | 6.2628 | 7.7843 | 9.1612 | 6.3593 | 4764405 | 6604809 | 6106419 | 6514941 | 4247949 |
| 3 | 3.9373 | 4.3404 | 4.962 | 5.189 | 4.168 | 3.6497 | 4.149 | 4.4764 | 4.7388 | 3.6523 | 4492987 | 5566648 | 7002918 | 5312277 | 3443956 |
| 4 | 5.3582 | 6.1682 | 5.4503 | 5.3427 | 4.3107 | 5.109 | 5.6717 | 5.1529 | 5.4539 | 4.5861 | 4666750 | 6287923 | 6881240 | 6021112 | 5443107 |
| 5 | 4.445 | 5.2202 | 5.2135 | 5.589 | 4.9852 | 4.2818 | 5.1727 | 5.1125 | 6.0641 | 5.0429 | 5092743 | 7202690 | 7451674 | 6324344 | 4408773 |
| 6 | 3.0458 | 3.6153 | 4.288 | 3.8706 | 3.4095 | 2.875 | 3.6974 | 3.9247 | 3.6837 | 3.438 | 4729492 | 7584913 | 7511907 | 5474077 | 4613731 |
| 7 | 3.6963 | 4.5018 | 4.2573 | 4.2687 | 3.6989 | 3.4118 | 3.9479 | 4.1405 | 4.4648 | 3.7242 | 4085871 | 6028546 | 7917076 | 6511088 | 4286084 |
| 8 | 3.1909 | 4.0225 | 3.5158 | 3.0125 | 2.485 | 3.2011 | 3.8771 | 3.5619 | 2.8331 | 2.1992 | 4371557 | 7058471 | 7999244 | 6052997 | 4052281 |
| 9 | 3.2755 | 4.0849 | 4.2384 | 3.9954 | 2.9571 | 3.2128 | 4.8474 | 4.6258 | 5.0016 | 3.2879 | 5320417 | 8542732 | 9231295 | 7831306 | 5474994 |
| 10 | 3.0218 | 4.0257 | 3.9043 | 4.2924 | 4.2028 | 2.835 | 4.1845 | 3.8077 | 3.9737 | 3.6198 | 4096299 | 6268733 | 7037147 | 5516604 | 4224075 |
| 11 | 4.6587 | 3.7943 | 4.2474 | 3.2163 | 2.9107 | 4.8668 | 3.6339 | 3.9845 | 2.9847 | 2.6429 | 4981274 | 6009705 | 6788635 | 6010560 | 4153329 |
| 12 | 3.7256 | 3.7672 | 3.9996 | 4.2442 | 3.3538 | 3.7192 | 3.8201 | 4.009 | 3.6972 | 3.2741 | 4351668 | 6465870 | 6525984 | 5241331 | 3782273 |
| 13 | 3.6889 | 3.3901 | 4.0818 | 3.4511 | 3.0356 | 3.7336 | 3.3322 | 3.945 | 3.6166 | 3.2498 | 4595836 | 6790616 | 8304864 | 6495979 | 5365373 |
| 14 | 3.133 | 3.7293 | 3.6335 | 3.6387 | 3.2343 | 2.6542 | 3.1153 | 2.9498 | 3.3628 | 3.1649 | 3724525 | 4796792 | 6277558 | 6209797 | 4070419 |
| 15 | 2.814 | 2.652 | 3.2492 | 3.3153 | 2.7697 | 2.9222 | 2.4482 | 2.718 | 3.8571 | 2.9446 | 4683074 | 5655649 | 6091758 | 6603938 | 4869715 |
| 16 | 3.4299 | 5.1537 | 4.1961 | 4.1025 | 3.4805 | 3.3281 | 5.371 | 4.2377 | 4.4729 | 3.7204 | 4802444 | 7114343 | 7627143 | 6610462 | 4773252 |
| 17 | 2.9041 | 3.4495 | 3.6316 | 4.0089 | 2.9438 | 2.8156 | 3.4176 | 3.2677 | 3.8557 | 2.7269 | 4486669 | 7416172 | 6432116 | 5851488 | 4245327 |
| 18 | 4.033 | 4.3676 | 4.9589 | 5.1324 | 4.6651 | 4.1339 | 4.4707 | 4.6237 | 5.8379 | 4.7766 | 4974031 | 7146248 | 6552806 | 7748712 | 5403055 |
| 19 | 2.9047 | 2.9592 | 3.2704 | 2.8939 | 2.4605 | 2.6891 | 2.6536 | 3.2235 | 3.0907 | 2.6305 | 4124600 | 5872498 | 7657827 | 7074795 | 4782375 |
| 20 | 3.0199 | 4.2257 | 4.2335 | 4.0365 | 3.2865 | 3.7311 | 4.3772 | 4.3777 | 4.6416 | 3.5528 | 6617893 | 7869093 | 7865259 | 7754619 | 4964514 |
| 21 | 4.4748 | 4.5571 | 4.1379 | 4.4934 | 3.7914 | 4.4197 | 4.8898 | 4.3595 | 4.6305 | 3.6323 | 4968541 | 7193573 | 7808358 | 6068025 | 4144606 |
| 22 | 3.7839 | 4.4903 | 5.6932 | 5.4074 | 5.1188 | 3.9821 | 4.6795 | 5.5615 | 6.0746 | 4.1821 | 5402286 | 7815932 | 6784595 | 7460461 | 4483916 |
| 23 | 3.5526 | 4.0093 | 4.7919 | 4.339 | 3.5465 | 3.3136 | 4.0161 | 4.6234 | 4.3408 | 3.5844 | 4279176 | 7624510 | 7312843 | 7181733 | 4614935 |
| 24 | 3.7206 | 4.0423 | 4.0313 | 4.4157 | 3.0564 | 3.3501 | 3.9536 | 4.1686 | 4.4903 | 3.2523 | 4529333 | 7069331 | 7440798 | 6755102 | 4937999 |
| 25 | 2.875 | 4.2224 | 3.553 | 3.5871 | 4.0418 | 2.9878 | 4.4859 | 3.8481 | 3.6919 | 4.1816 | 4946609 | 7761352 | 8145682 | 7271720 | 5129771 |
| 26 | 2.5128 | 3.5303 | 3.0856 | 3.5896 | 2.7549 | 2.1681 | 3.1601 | 3.1678 | 3.6765 | 3.1699 | 3934580 | 5641343 | 8377907 | 5593753 | 5394177 |
| 27 | 2.6877 | 2.6444 | 3.5524 | 2.8185 | 2.3564 | 3.0247 | 3.0125 | 4.4808 | 3.5435 | 2.5878 | 5531265 | 8240430 | 9264265 | 8324297 | 5532644 |
| 28 | 3.8535 | 4.8664 | 4.7795 | 5.5026 | 4.5217 | 3.6636 | 5.1856 | 5.0628 | 5.8084 | 5.1435 | 4586886 | 7680875 | 8620712 | 6898811 | 5171173 |
| 29 | 3.325 | 4.0442 | 4.8684 | 4.2009 | 3.8003 | 3.6188 | 3.8072 | 5.0022 | 4.235 | 3.5089 | 4842593 | 6552088 | 7433747 | 6477185 | 4387840 |
| 30 | 2.6411 | 3.1814 | 4.0752 | 3.1947 | 2.65 | 2.2685 | 3.033 | 3.7398 | 2.9817 | 2.9197 | 4070502 | 5755451 | 6165448 | 5300178 | 4756496 |
| 31 | 3.5063 | 3.8946 | 4.2194 | 5.0741 | 4.2414 | 3.7971 | 4.0377 | 4.4222 | 5.2097 | 4.1933 | 5159299 | 7861190 | 7566086 | 6959095 | 5025748 |
| 32 | 3.6199 | 5.0261 | 4.884 | 4.6103 | 3.8148 | 3.6223 | 4.8623 | 4.1152 | 3.7592 | 3.5104 | 4833257 | 6379671 | 5833366 | 5168982 | 4067447 |
| 33 | 4.084 | 4.3555 | 4.2112 | 3.922 | 3.4899 | 4.0997 | 4.5158 | 4.1982 | 4.0192 | 3.6942 | 4698715 | 7151426 | 8345792 | 7361996 | 4627520 |
| 34 | 2.907 | 3.6556 | 3.2438 | 3.118 | 2.1782 | 2.7164 | 3.2439 | 3.1932 | 3.0216 | 2.2096 | 3985722 | 5644109 | 8075467 | 6227402 | 4810712 |
| 35 | 2.8521 | 2.9924 | 2.8872 | 3.1705 | 2.3847 | 2.8723 | 2.9358 | 2.856 | 3.1927 | 2.2482 | 5279659 | 6254169 | 8064874 | 5816767 | 4375270 |
| 36 | 4.7055 | 5.4785 | 7.3846 | 6.4301 | 6.0091 | 5.0283 | 4.8156 | 7.4029 | 6.4458 | 6.0497 | 5559294 | 6288172 | 6843087 | 5789408 | 4394925 |
| 37 | 3.6597 | 4.7451 | 5.2047 | 4.1099 | 3.4156 | 3.7842 | 5.0844 | 5.2386 | 4.2144 | 4.0711 | 4772304 | 7247073 | 7504972 | 6047378 | 5209286 |
| 38 | 2.8819 | 3.0398 | 2.8308 | 2.8627 | 2.8447 | 3.1728 | 3.0762 | 2.9601 | 3.3123 | 3.0042 | 5469160 | 7803157 | 8438802 | 7746710 | 4890323 |
| 39 | 3.061 | 3.4588 | 3.3945 | 3.7409 | 2.9996 | 3.1529 | 2.8471 | 3.2459 | 3.3704 | 3.1967 | 4375845 | 4953773 | 6881575 | 4944710 | 4190917 |
| 40 | 3.3138 | 3.6765 | 3.0756 | 3.2788 | 3.3254 | 3.6089 | 4.1072 | 3.3451 | 3.342 | 3.3911 | 5055070 | 7744525 | 8105179 | 7199652 | 4594854 |
| 41 | 2.0274 | 2.6043 | 2.6578 | 3.0045 | 1.9668 | 2.0838 | 2.5403 | 2.462 | 3.483 | 1.9176 | 4751965 | 7029731 | 7190851 | 7164353 | 4824806 |
| 42 | 3.4319 | 4.2146 | 4.963 | 6.2406 | 4.2511 | 3.1135 | 3.7916 | 4.7168 | 6.3073 | 4.2479 | 3836576 | 5574005 | 6468891 | 5685868 | 4535325 |
| 43 | 3.1856 | 3.629 | 3.9191 | 3.2088 | 3.5142 | 3.2194 | 3.4342 | 3.7384 | 3.3967 | 3.7747 | 4257516 | 6280553 | 6970056 | 6581302 | 5656819 |
| 44 | 3.2508 | 4.247 | 3.861 | 4.072 | 3.0848 | 3.5111 | 4.0576 | 3.4728 | 3.9476 | 3.5032 | 5323198 | 6887751 | 7024582 | 5546020 | 5446441 |
| 45 | 5.1155 | 6.5104 | 7.8115 | 5.6209 | 5.2349 | 5.4236 | 5.9385 | 7.5475 | 5.4556 | 5.6782 | 4950241 | 6642405 | 7325821 | 6493832 | 5028621 |
| 46 | 2.4774 | 3.4441 | 3.675 | 3.4877 | 3.1241 | 2.7046 | 3.9608 | 3.5976 | 3.7289 | 3.3313 | 4960365 | 8197557 | 8005572 | 5961988 | 5349751 |
| 47 | 3.3599 | 3.3831 | 3.0707 | 3.9365 | 3.2857 | 3.114 | 3.4541 | 3.0877 | 3.7905 | 3.466 | 4523577 | 7935121 | 6998438 | 6215255 | 5039092 |
| 48 | 4.3195 | 4.3903 | 4.4693 | 3.5755 | 2.8281 | 4.2243 | 4.8399 | 4.4924 | 3.5276 | 2.8601 | 5069292 | 7053123 | 6750291 | 5924677 | 4609566 |
| 49 | 3.3071 | 4.1359 | 3.9434 | 3.9693 | 2.9949 | 3.4988 | 4.4956 | 4.0563 | 3.9029 | 3.1227 | 5120044 | 7992207 | 7404963 | 6173264 | 4646621 |
| 50 | 2.6772 | 3.689 | 3.896 | 4.4862 | 3.3145 | 2.5689 | 4.2863 | 3.6409 | 4.3908 | 3.129 | 4397869 | 8210636 | 7495088 | 6213875 | 4532972 |
| 51 | 2.996 | 3.6487 | 3.6266 | 3.0656 | 2.578 | 3.3993 | 3.3202 | 3.5278 | 3.2425 | 2.6284 | 5517233 | 6367321 | 7578605 | 6325970 | 5072619 |
| 52 | 3.1293 | 3.1357 | 3.1527 | 3.2713 | 2.7744 | 3.049 | 2.9473 | 4.0216 | 3.2372 | 2.6612 | 4506125 | 6777371 | 9216041 | 5900736 | 4943778 |
| 53 | 3.1909 | 4.2005 | 4.4172 | 4.1559 | 3.6584 | 2.7898 | 3.9602 | 4.1231 | 4.2189 | 3.4749 | 3771041 | 5734848 | 6185873 | 5936364 | 3556276 |
| 54 | 4.1919 | 5.1958 | 6.588 | 6.7995 | 4.3487 | 4.0534 | 5.6044 | 6.4355 | 6.8557 | 3.8435 | 4564321 | 8018449 | 7764358 | 6445480 | 4446864 |
| 55 | 2.6435 | 3.3314 | 3.8617 | 3.1657 | 3.2537 | 2.8799 | 3.8335 | 3.6125 | 2.8784 | 2.9109 | 5556981 | 8510753 | 6407197 | 5379515 | 4623593 |
| 56 | 4.3805 | 5.226 | 5.5434 | 6.01 | 4.4252 | 4.1739 | 6.1287 | 5.7064 | 6.5598 | 4.8421 | 5079865 | 8134335 | 8645698 | 7318076 | 6094575 |
| 57 | 3.2883 | 4.2619 | 4.5951 | 4.5009 | 4.4431 | 3.1004 | 4.0819 | 4.3808 | 4.206 | 4.5483 | 4384185 | 5815132 | 5972171 | 5693041 | 4887847 |
| 58 | 3.1531 | 4.6885 | 3.892 | 3.7328 | 2.505 | 3.1209 | 5.1125 | 4.0086 | 3.4308 | 2.6772 | 5066406 | 7968545 | 8318913 | 5312163 | 4684240 |
| 59 | 3.1298 | 3.9539 | 5.018 | 4.5406 | 4.3315 | 3.1304 | 4.1158 | 5.3692 | 4.0396 | 4.3546 | 5323279 | 6986138 | 8530102 | 5872352 | 5813453 |

… (9,941 more rows and more columns in the original file)

## GSP-RM-11\_hedging\_policy\_rev6.docx

[Open the file](inputs/GSP-RM-11_hedging_policy_rev6.docx) · Word document, 38 KB

**GSP-RM-11 Gas Supply Financial Hedging Policy**

Revision 6, approved by the Risk Oversight Committee November 12, 2025.

#### 1. Purpose

The program exists to limit how far winter gas cost can run above plan for the gas utilities and their customers. It is not run to make money or to beat the index. Hedge gains, losses and option premium pass through the gas cost adjustment.

#### 2. Roles

2.1 The Risk Oversight Committee approves the program each spring and any exception. The Vice President, Enterprise Risk chairs it.

2.2 Gas Supply proposes and executes the program.

2.3 Market Risk Analytics runs the models, interprets the results for the Committee and is independent of Gas Supply.

2.4 Treasury sets and monitors the liquidity sub-limit.

#### 3. Permitted instruments

3.1 Fixed-for-floating swaps and collars on a first-of-month index, and calls on a first-of-month or daily index, at hubs where the utilities buy gas. The company may not sell options except as part of a costless collar.

3.2 Physical storage and firm transportation are outside this policy.

#### 4. Plan

4.1 Plan is normal purchase requirement, by month, times the forward curve on the run date.

#### 5. Limits

5.1 Risk tolerance. The average winter gas cost over plan in the worst 5% of winters (CVaR95), after hedges and premium, may not exceed \$60.0 million. The test is made on the distribution of winters that Market Risk Analytics considers representative of the company's system.

5.2 Option premium. Premium paid for any one winter may not exceed \$6.0 million.

5.3 Liquidity. Cash the program may call on, at the 95th percentile, must stay within the sub-limit Treasury notifies each year.

5.4 Volume. Swaps and collars together must be between 30% and 80% of the normal purchase requirement.

#### 6. Exceptions

6.1 The Committee may approve one exception per winter, to 5.1 or to 5.2. It may not approve an exception to 5.3 or 5.4.

6.2 A request must give the size of the excess, the reason, what was considered instead and an end date.

#### 7. Reporting

7.1 Results go to the Committee with a plain statement of what they do and do not support. Committee members are not expected to read model output.

7.2 The VaR backtest is reported every quarter.

## MR-GH-07\_method\_note\_v3.2.docx

[Open the file](inputs/MR-GH-07_method_note_v3.2.docx) · Word document, 39 KB

**MR-GH-07 GasCost and VaR engines**

Method note, version 3.2. Owner: Market Risk Analytics. Effective September 8, 2025.

#### 1. What the engines do

GasCost simulates the cost of meeting the winter purchase requirement of the gas utilities under a set of hedge programs. The VaR engine measures one-day risk on the gas supply book. Both read the same Cheyenne Hub daily index series.

#### 2. FOM index

The FOM index for each delivery month is lognormal around the forward curve on the run date. Volatility is 27% a year, from broker quotes on the winter strip, with one strip factor and a small month-specific factor (correlation 0.96 between strip and month). Forwards carry no drift, so the average simulated settle equals today's forward. The engine does not estimate or apply a risk premium. Simulated means are matched to the curve exactly, month by month.

The FOM index for a month is set in bidweek. Nothing that happens inside the month changes it.

#### 3. Daily index

The daily index is the month's FOM index times a residual. The residual has a one-day autocorrelation and moves with temperature, so cold days are dear days. Its mean is set so that the average daily index in a month equals the FOM forward. Residual volatility is estimated each run from the trailing 500 trading days.

#### 4. Spikes

A spike winter is one with three or more gas days on which the daily index is above \$20.00 per MMBtu. One- and two-day snaps at lower prices are simulated separately and do not count.

| **Parameter**               | **How it is set**                                                                                                                                                                      | **Value this run** |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Spike intensity, per winter | Spike winters in the trailing 500 trading days divided by winters in the window. If there are none, a floor applies.                                                                   | 0.0125 (floor)     |
| Peak price                  | \$14 plus a lognormal amount, median \$45, log-sd 0.50, before daily shaping and noise. From the 2023 regional study of six Rockies and Mid-Continent hubs. Not re-estimated each run. | As study           |
| Length                      | Uniform, 4 to 8 gas days. From the same study.                                                                                                                                         | As study           |
| Requirement during a spike  | 65% to 105% above normal. From the same study.                                                                                                                                         | As study           |
| Timing                      | 98% in December to February, by month. Independent of the FOM index.                                                                                                                   | As study           |

#### 5. Purchase requirement

Daily requirement moves with simulated temperature around the normal for the month, with a winter-long warm or cold component. Average simulated requirement is matched to normal. Baseload is fixed and flat within the month. The rest is swing, bought at the daily index. If the requirement is below baseload, the surplus is sold at the daily index.

#### 6. Costing programs

One set of 10,000 price and requirement paths is drawn per run and every program is costed on that set. Cost is baseload at FOM, plus swing at the daily index, less hedge settlements, plus option premium. Swaps and collars settle on the FOM index. Daily calls settle on the daily index. Programs are costed at mid.

Cash margin is marked weekly from the run date, with no threshold, on the volumes not yet settled.

#### 7. VaR engine

One-day 99% VaR is 2.326 times the equally weighted standard deviation of book P&L over the trailing 120 trading days, lagged one day. It assumes normal returns. It has no seasonal term and no spike term. Friday P&L includes weekend gas days.

#### 8. Scenario file layout

One row per simulated winter. Suffixes nov to mar are delivery months.

| **Column**                 | **Meaning**                                                                     | **Unit**               |
|----------------------------|---------------------------------------------------------------------------------|------------------------|
| scen                       | Winter number                                                                   | –                      |
| fom\_\*                    | FOM index                                                                       | \$/MMBtu               |
| gda\_\*                    | Average daily index over the month                                              | \$/MMBtu               |
| vol\_\*                    | Purchase requirement in the month                                               | MMBtu                  |
| swing_cost\_\*             | Requirement less baseload, day by day, at the daily index                       | \$                     |
| call_pay_dec, \_jan, \_feb | Sum over the month of daily index less \$10.00 where positive                   | \$ per MMBtu/d of call |
| days_gt20                  | Gas days with daily index above \$20.00                                         | days                   |
| peak_gda                   | Highest daily index of the winter                                               | \$/MMBtu               |
| peak_mgn_swap              | Largest margin posted before settlement, per MMBtu of swap held in winter shape | \$/MMBtu               |
| peak_mgn_collar            | The same for the collar                                                         | \$/MMBtu               |
| cost_A to cost_G           | Winter gas cost under each program, premium included                            | \$ million             |

#### 9. Version history

| **Version** | **Date** | **Change**                                                                            |
|-------------|----------|---------------------------------------------------------------------------------------|
| 3.0         | Sep 2023 | Peak price, length and requirement moved to the six-hub study.                        |
| 3.1         | Oct 2024 | Residual window shortened from 1,250 to 500 trading days to track current volatility. |
| 3.2         | Sep 2025 | Weekly margin output added.                                                           |

## RE\_liquidity\_sub-limit.eml

[Open the file](inputs/RE_liquidity_sub-limit.eml) · email, 2 KB

```
From: Kimberly Tidwell <kimberly.tidwell@laramierange-energy.com>
To: Crystal Friedman <crystal.friedman@laramierange-energy.com>
Cc: Dana Diaz <dana.diaz@laramierange-energy.com>
Date: Tue, 10 Mar 2026 16:42:07 -0600
Subject: RE: Liquidity sub-limit for next winter's gas hedges

Crystal,

The sub-limit for the winter 2026-27 gas hedge program is $25.0 million. Same as last year.

Two things on how we count it, since you asked about options. It covers all cash out the door on the program, so margin posted and any premium paid up front both come out of the $25.0 million. Premium goes out two days after you trade and we do not start getting it back through the gas cost adjustment until November, so for my purposes treat it as gone for the whole period and add it to the peak margin number.

The figure comes out of the revolver covenants. I can't flex it before the facility renews in October and I'd rather not be asked to.

Kimberly

Kimberly Tidwell
Assistant Treasurer
Laramie Range Energy Corporation, Cheyenne, WY


From: Crystal Friedman
Sent: Tuesday, March 10, 2026 11:15 AM
To: Kimberly Tidwell
Cc: Dana Diaz
Subject: Liquidity sub-limit for next winter's gas hedges

Hi Kimberly, we're lining up options for the March 19 Committee. Is the liquidity number still 25? And does it matter to you if some of this is options rather than swaps?

Thanks,
Crystal
```

## cheyenne\_hub\_history.xlsx

[Open the file](inputs/cheyenne_hub_history.xlsx) · Excel workbook, 97 KB

**Sheet: Notes**

| Cheyenne Hub price and requirement history – winters 2010-11 to 2025-26 |   |
|---|---|
| Owner: Market Risk Analytics. Last refreshed Mar 13, 2026 (KK). |   |
| Daily | Gas-day history, Nov 1 to Mar 31. 2025-26 runs to gas day Mar 12, 2026. |
|   | Daily index = LRE end-of-day mark for Cheyenne Hub next-day gas, \$/MMBtu. Weekend and holiday gas days carry the package price, which is why prices repeat. |
|   | FOM = first-of-month index, set in bidweek before the month starts, \$/MMBtu. |
|   | Purchase requirement is net of company storage withdrawals and restated to the 2026-27 customer count, MMBtu/day. HDD65 is the system-weighted heating degree day. |
| Strips | Oct 31 forward marks for the FOM index by delivery month, and the FOM settle for each month. |
| Baseload\_Price | Average price paid on FOM-priced baseload supply, by month, as set against the FOM index. Source for the hedge effectiveness regression. Delivered price differs from the index by small point differentials. |
| Swap\_Settlements | Financial swaps actually held each winter (all fixed-for-floating on the Cheyenne Hub FOM index). Volumes are as traded, not restated. Gain is positive to LRE. |
| Marks are LRE internal marks and should not be quoted outside the company as published index values. |   |

**Sheet: Daily**

| Winter | Gas day | Day | HDD65 | Purchase requirement (MMBtu/d) | FOM index (\$/MMBtu) | Daily index (\$/MMBtu) |
|---|---|---|---|---|---|---|
| 2010-11 | 2010-11-01 | Mon | 27.5 | 159500 | 3.49 | 3.96 |
| 2010-11 | 2010-11-02 | Tue | 22.5 | 128200 | 3.49 | 3.13 |
| 2010-11 | 2010-11-03 | Wed | 26.1 | 146400 | 3.49 | 3.33 |
| 2010-11 | 2010-11-04 | Thu | 28.6 | 167300 | 3.49 | 3.48 |
| 2010-11 | 2010-11-05 | Fri | 31.5 | 180300 | 3.49 | 3.84 |
| 2010-11 | 2010-11-06 | Sat | 31 | 181200 | 3.49 | 3.81 |
| 2010-11 | 2010-11-07 | Sun | 29.2 | 165600 | 3.49 | 3.81 |
| 2010-11 | 2010-11-08 | Mon | 25.6 | 138900 | 3.49 | 3.81 |
| 2010-11 | 2010-11-09 | Tue | 25.7 | 151500 | 3.49 | 3.4 |
| 2010-11 | 2010-11-10 | Wed | 19.3 | 121400 | 3.49 | 3.57 |
| 2010-11 | 2010-11-11 | Thu | 22 | 130800 | 3.49 | 3.41 |
| 2010-11 | 2010-11-12 | Fri | 26.4 | 154800 | 3.49 | 3.76 |
| 2010-11 | 2010-11-13 | Sat | 19.6 | 125400 | 3.49 | 3.43 |
| 2010-11 | 2010-11-14 | Sun | 20.1 | 123200 | 3.49 | 3.43 |
| 2010-11 | 2010-11-15 | Mon | 24.7 | 146500 | 3.49 | 3.43 |
| 2010-11 | 2010-11-16 | Tue | 27.4 | 161900 | 3.49 | 3.5 |
| 2010-11 | 2010-11-17 | Wed | 25.4 | 152300 | 3.49 | 3.43 |
| 2010-11 | 2010-11-18 | Thu | 33.4 | 198200 | 3.49 | 3.39 |
| 2010-11 | 2010-11-19 | Fri | 34.1 | 191300 | 3.49 | 3.51 |
| 2010-11 | 2010-11-20 | Sat | 28.1 | 170800 | 3.49 | 3.37 |
| 2010-11 | 2010-11-21 | Sun | 27.8 | 162500 | 3.49 | 3.37 |
| 2010-11 | 2010-11-22 | Mon | 29.2 | 161300 | 3.49 | 3.37 |
| 2010-11 | 2010-11-23 | Tue | 30.9 | 176700 | 3.49 | 4.35 |
| 2010-11 | 2010-11-24 | Wed | 28.2 | 164100 | 3.49 | 4.43 |
| 2010-11 | 2010-11-25 | Thu | 26.4 | 149200 | 3.49 | 3.49 |
| 2010-11 | 2010-11-26 | Fri | 31.5 | 185600 | 3.49 | 3.42 |
| 2010-11 | 2010-11-27 | Sat | 35.8 | 207500 | 3.49 | 3.87 |
| 2010-11 | 2010-11-28 | Sun | 37.6 | 215300 | 3.49 | 3.87 |
| 2010-11 | 2010-11-29 | Mon | 35.4 | 198200 | 3.49 | 3.87 |
| 2010-11 | 2010-11-30 | Tue | 33.3 | 194600 | 3.49 | 3.2 |
| 2010-11 | 2010-12-01 | Wed | 42.3 | 271700 | 3.63 | 3.17 |
| 2010-11 | 2010-12-02 | Thu | 42.3 | 261500 | 3.63 | 3.01 |
| 2010-11 | 2010-12-03 | Fri | 36 | 218500 | 3.63 | 3.53 |
| 2010-11 | 2010-12-04 | Sat | 40.3 | 248100 | 3.63 | 4.52 |
| 2010-11 | 2010-12-05 | Sun | 35 | 217500 | 3.63 | 4.52 |
| 2010-11 | 2010-12-06 | Mon | 43.7 | 270900 | 3.63 | 4.52 |
| 2010-11 | 2010-12-07 | Tue | 44.9 | 274300 | 3.63 | 4.11 |
| 2010-11 | 2010-12-08 | Wed | 36.3 | 223200 | 3.63 | 3.63 |
| 2010-11 | 2010-12-09 | Thu | 36.7 | 233900 | 3.63 | 3.83 |
| 2010-11 | 2010-12-10 | Fri | 31.1 | 204700 | 3.63 | 3.4 |
| 2010-11 | 2010-12-11 | Sat | 29.8 | 192200 | 3.63 | 3.49 |
| 2010-11 | 2010-12-12 | Sun | 23 | 155700 | 3.63 | 3.49 |
| 2010-11 | 2010-12-13 | Mon | 33.3 | 211300 | 3.63 | 3.49 |
| 2010-11 | 2010-12-14 | Tue | 35.1 | 216900 | 3.63 | 3.28 |
| 2010-11 | 2010-12-15 | Wed | 40.6 | 251300 | 3.63 | 4.12 |
| 2010-11 | 2010-12-16 | Thu | 39.1 | 247100 | 3.63 | 3.72 |
| 2010-11 | 2010-12-17 | Fri | 36.8 | 225500 | 3.63 | 3.42 |
| 2010-11 | 2010-12-18 | Sat | 44.4 | 279500 | 3.63 | 4.1 |
| 2010-11 | 2010-12-19 | Sun | 47.3 | 302600 | 3.63 | 4.1 |
| 2010-11 | 2010-12-20 | Mon | 50.2 | 311000 | 3.63 | 4.1 |
| 2010-11 | 2010-12-21 | Tue | 53.6 | 335700 | 3.63 | 4.89 |
| 2010-11 | 2010-12-22 | Wed | 49.8 | 303900 | 3.63 | 5.2 |
| 2010-11 | 2010-12-23 | Thu | 50.6 | 314500 | 3.63 | 4.57 |
| 2010-11 | 2010-12-24 | Fri | 40.6 | 259200 | 3.63 | 2.99 |
| 2010-11 | 2010-12-25 | Sat | 37.4 | 232100 | 3.63 | 3.18 |
| 2010-11 | 2010-12-26 | Sun | 40.1 | 245400 | 3.63 | 3.18 |
| 2010-11 | 2010-12-27 | Mon | 33.9 | 210200 | 3.63 | 3.18 |
| 2010-11 | 2010-12-28 | Tue | 32.5 | 211000 | 3.63 | 2.72 |
| 2010-11 | 2010-12-29 | Wed | 37.9 | 235300 | 3.63 | 3.58 |

… (2,342 more rows in the original file)

**Sheet: Strips**

| Forward strip marked Oct 31 (\$/MMBtu)  \|  FOM index settle (\$/MMBtu) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Winter | Fwd Nov | Fwd Dec | Fwd Jan | Fwd Feb | Fwd Mar | Settle Nov | Settle Dec | Settle Jan | Settle Feb | Settle Mar |
| 2010-11 | 3.36 | 3.88 | 4.3 | 4.23 | 3.48 | 3.49 | 3.63 | 4.11 | 3.98 | 3.27 |
| 2011-12 | 3.26 | 3.81 | 4.24 | 4.05 | 3.27 | 2.64 | 3.3 | 3.45 | 3.09 | 2.42 |
| 2012-13 | 3.06 | 3.47 | 3.75 | 3.56 | 3 | 3.24 | 3.69 | 3.61 | 3.57 | 3.03 |
| 2013-14 | 3.18 | 3.78 | 4.14 | 3.76 | 3.09 | 3.39 | 4.28 | 4.69 | 4.63 | 3.97 |
| 2014-15 | 3.39 | 3.94 | 4.61 | 4.16 | 3.59 | 2.92 | 3.3 | 3.97 | 3.02 | 2.33 |
| 2015-16 | 2.27 | 2.83 | 3.06 | 2.76 | 2.39 | 2.03 | 2.52 | 2.5 | 2.09 | 1.72 |
| 2016-17 | 2.59 | 3.06 | 3.28 | 3.2 | 2.8 | 2.84 | 3.02 | 3.19 | 3.39 | 2.86 |
| 2017-18 | 2.46 | 2.94 | 3.13 | 3.12 | 2.7 | 2.47 | 2.78 | 2.88 | 2.91 | 2.44 |
| 2018-19 | 2.59 | 3.09 | 3.34 | 3.12 | 2.77 | 2.82 | 3.39 | 3.54 | 3.46 | 3.34 |
| 2019-20 | 2.25 | 2.6 | 2.97 | 2.78 | 2.31 | 1.8 | 2.25 | 2.31 | 2.07 | 1.64 |
| 2020-21 | 2.46 | 2.97 | 3.28 | 3.13 | 2.42 | 2.43 | 2.93 | 2.92 | 2.87 | 2.47 |
| 2021-22 | 4.07 | 5.31 | 5.34 | 5.2 | 4.34 | 4.22 | 5.09 | 4.87 | 4.73 | 3.84 |
| 2022-23 | 4.86 | 5.68 | 6.11 | 5.96 | 5.27 | 5.71 | 6.25 | 9.9 | 6.68 | 4.37 |
| 2023-24 | 2.85 | 3.43 | 3.57 | 3.66 | 3.04 | 2.42 | 2.77 | 2.89 | 2.8 | 2.34 |
| 2024-25 | 2.36 | 2.92 | 3.16 | 2.96 | 2.58 | 2.45 | 2.97 | 3.51 | 3.22 | 2.78 |
| 2025-26 | 3.04 | 3.64 | 3.94 | 3.75 | 3.09 | 2.8 | 3.45 | 3.27 | 3.52 | 2.82 |

**Sheet: Baseload\_Price**

| Winter | Month | Oct 31 forward (\$/MMBtu) | FOM index settle (\$/MMBtu) | Avg baseload price paid (\$/MMBtu) |
|---|---|---|---|---|
| 2010-11 | Nov | 3.36 | 3.49 | 3.538 |
| 2010-11 | Dec | 3.88 | 3.63 | 3.593 |
| 2010-11 | Jan | 4.3 | 4.11 | 4.348 |
| 2010-11 | Feb | 4.23 | 3.98 | 3.855 |
| 2010-11 | Mar | 3.48 | 3.27 | 3.338 |
| 2011-12 | Nov | 3.26 | 2.64 | 2.64 |
| 2011-12 | Dec | 3.81 | 3.3 | 3.282 |
| 2011-12 | Jan | 4.24 | 3.45 | 3.553 |
| 2011-12 | Feb | 4.05 | 3.09 | 2.947 |
| 2011-12 | Mar | 3.27 | 2.42 | 2.348 |
| 2012-13 | Nov | 3.06 | 3.24 | 3.242 |
| 2012-13 | Dec | 3.47 | 3.69 | 3.85 |
| 2012-13 | Jan | 3.75 | 3.61 | 3.63 |
| 2012-13 | Feb | 3.56 | 3.57 | 3.658 |
| 2012-13 | Mar | 3 | 3.03 | 2.884 |
| 2013-14 | Nov | 3.18 | 3.39 | 3.297 |
| 2013-14 | Dec | 3.78 | 4.28 | 4.374 |
| 2013-14 | Jan | 4.14 | 4.69 | 4.649 |
| 2013-14 | Feb | 3.76 | 4.63 | 4.637 |
| 2013-14 | Mar | 3.09 | 3.97 | 4.044 |
| 2014-15 | Nov | 3.39 | 2.92 | 2.745 |
| 2014-15 | Dec | 3.94 | 3.3 | 3.21 |
| 2014-15 | Jan | 4.61 | 3.97 | 3.974 |
| 2014-15 | Feb | 4.16 | 3.02 | 2.901 |
| 2014-15 | Mar | 3.59 | 2.33 | 2.282 |
| 2015-16 | Nov | 2.27 | 2.03 | 2.038 |
| 2015-16 | Dec | 2.83 | 2.52 | 2.475 |
| 2015-16 | Jan | 3.06 | 2.5 | 2.489 |
| 2015-16 | Feb | 2.76 | 2.09 | 2.105 |
| 2015-16 | Mar | 2.39 | 1.72 | 1.845 |
| 2016-17 | Nov | 2.59 | 2.84 | 2.986 |
| 2016-17 | Dec | 3.06 | 3.02 | 2.998 |
| 2016-17 | Jan | 3.28 | 3.19 | 3.132 |
| 2016-17 | Feb | 3.2 | 3.39 | 3.478 |
| 2016-17 | Mar | 2.8 | 2.86 | 2.915 |
| 2017-18 | Nov | 2.46 | 2.47 | 2.503 |
| 2017-18 | Dec | 2.94 | 2.78 | 2.715 |
| 2017-18 | Jan | 3.13 | 2.88 | 2.947 |
| 2017-18 | Feb | 3.12 | 2.91 | 2.996 |
| 2017-18 | Mar | 2.7 | 2.44 | 2.3 |
| 2018-19 | Nov | 2.59 | 2.82 | 2.918 |
| 2018-19 | Dec | 3.09 | 3.39 | 3.396 |
| 2018-19 | Jan | 3.34 | 3.54 | 3.489 |
| 2018-19 | Feb | 3.12 | 3.46 | 3.338 |
| 2018-19 | Mar | 2.77 | 3.34 | 3.323 |
| 2019-20 | Nov | 2.25 | 1.8 | 1.807 |
| 2019-20 | Dec | 2.6 | 2.25 | 2.23 |
| 2019-20 | Jan | 2.97 | 2.31 | 2.22 |
| 2019-20 | Feb | 2.78 | 2.07 | 1.98 |
| 2019-20 | Mar | 2.31 | 1.64 | 1.712 |
| 2020-21 | Nov | 2.46 | 2.43 | 2.446 |
| 2020-21 | Dec | 2.97 | 2.93 | 2.966 |
| 2020-21 | Jan | 3.28 | 2.92 | 2.985 |
| 2020-21 | Feb | 3.13 | 2.87 | 2.943 |
| 2020-21 | Mar | 2.42 | 2.47 | 2.629 |
| 2021-22 | Nov | 4.07 | 4.22 | 4.226 |
| 2021-22 | Dec | 5.31 | 5.09 | 5.08 |
| 2021-22 | Jan | 5.34 | 4.87 | 4.801 |
| 2021-22 | Feb | 5.2 | 4.73 | 4.763 |

… (16 more rows in the original file)

**Sheet: Swap\_Settlements**

| Winter | Swap volume (MMBtu) | Avg fixed price (\$/MMBtu) | Avg FOM settle (\$/MMBtu) | Settlement gain / (loss) (\$) | Deal book ref |
|---|---|---|---|---|---|
| 2010-11 | 7200000 | 3.94 | 3.742 | -1425600 | GSH-10-085 |
| 2011-12 | 7200000 | 3.823 | 3.05 | -5565600 | GSH-11-013 |
| 2012-13 | 8000000 | 3.448 | 3.47 | 176000 | GSH-12-028 |
| 2013-14 | 8000000 | 3.691 | 4.263 | 4576000 | GSH-13-031 |
| 2014-15 | 8400000 | 4.038 | 3.195 | -7081200 | GSH-14-076 |
| 2015-16 | 9000000 | 2.744 | 2.222 | -4698000 | GSH-15-037 |
| 2016-17 | 9000000 | 3.057 | 3.085 | 252000 | GSH-16-084 |
| 2017-18 | 9000000 | 2.94 | 2.729 | -1899000 | GSH-17-085 |
| 2018-19 | 9600000 | 3.058 | 3.342 | 2726400 | GSH-18-063 |
| 2019-20 | 10200000 | 2.657 | 2.06 | -6089400 | GSH-19-058 |
| 2020-21 | 10200000 | 2.942 | 2.763 | -1825800 | GSH-20-053 |
| 2021-22 | 10800000 | 4.974 | 4.626 | -3758400 | GSH-21-068 |
| 2022-23 | 10800000 | 5.679 | 6.858 | 12733200 | GSH-22-016 |
| 2023-24 | 11400000 | 3.388 | 2.682 | -8048400 | GSH-23-054 |
| 2024-25 | 12000000 | 2.875 | 3.042 | 2004000 | GSH-24-059 |
| Total | 140800000 |   |   | -17923800 |   |

## draft\_takeaways\_gas\_supply.docx

[Open the file](inputs/draft_takeaways_gas_supply.docx) · Word document, 37 KB

**Winter 2026-27 hedge program: draft takeaways**

Crystal Friedman, Gas Supply Planning. Draft for the March 19 Risk Oversight Committee. Based on run GH-2026-03b.

1.  Our swaps are 98% effective (R-squared 0.984). Going from 40% to 60% cover therefore takes out about 60% of our winter cost risk.

2.  The VaR model passed its backtest: 8 exceptions against 5 expected, p = 0.21. We can rely on it for daily price risk through the winter.

3.  Program C is the only one that meets every limit. Its CVaR95 is \$56.7 million over plan against a tolerance of \$60.0 million.

4.  Moving from B to C is free. Average cost over plan is \$3.22 million under both.

5.  Daily calls are poor value. The dealer wants \$28.80 for something the model says pays back \$3.28, nearly nine times over.

6.  F is no better than B. The error bars on their CVaR95 overlap, so the calls make no measurable difference to the tail.

7.  The model runs a little high. It uses today's forward curve, yet with no hedges it averages \$3.22 million above plan. We should knock that off every program.

8.  Hedging has cost us \$17.9 million over 15 winters, about \$1.2 million a winter. The Committee should expect to pay about that each year, and half as much again under C.

9.  Under C there is a 1-in-20 chance that winter cost comes in more than \$56.7 million over plan.

10. D should stay off the list. It has the lowest CVaR95 in the pack, but at \$33.1 million its peak margin does not fit inside Treasury's \$25.0 million.

11. The costless collar (E) needs about \$6 million less margin than C, but gives up about \$6.5 million of CVaR95 protection in this run.

Recommendation: approve Program C for winter 2026-27.

## var\_backtest\_500d.csv

[Open the file](inputs/var_backtest_500d.csv) · CSV table, 20 KB

| trade\_date | var99\_1d | pnl\_total | pnl\_forward\_book | pnl\_cash\_book | exception |
|---|---|---|---|---|---|
| 2024-03-04 | 3940531 | -43499 | -44140 | 641 | 0 |
| 2024-03-05 | 3940333 | -337179 | -346354 | 9175 | 0 |
| 2024-03-06 | 3940350 | 168647 | 161475 | 7172 | 0 |
| 2024-03-07 | 3940698 | -320339 | -333748 | 13409 | 0 |
| 2024-03-08 | 3940707 | 61424 | 31660 | 29764 | 0 |
| 2024-03-11 | 3940695 | -127586 | -121209 | -6377 | 0 |
| 2024-03-12 | 3940502 | -276425 | -272566 | -3859 | 0 |
| 2024-03-13 | 3939410 | -103451 | -102611 | -840 | 0 |
| 2024-03-14 | 3939388 | 256630 | 260311 | -3681 | 0 |
| 2024-03-15 | 3940836 | -221894 | -204794 | -17100 | 0 |
| 2024-03-18 | 3939776 | 216284 | 215516 | 768 | 0 |
| 2024-03-19 | 3940102 | 179212 | 167947 | 11265 | 0 |
| 2024-03-20 | 3939559 | 578243 | 554691 | 23552 | 0 |
| 2024-03-21 | 3942368 | -158537 | -171632 | 13095 | 0 |
| 2024-03-22 | 3941890 | 364123 | 361470 | 2653 | 0 |
| 2024-03-25 | 3941928 | -214367 | -212476 | -1891 | 0 |
| 2024-03-26 | 3941233 | -372297 | -377376 | 5079 | 0 |
| 2024-03-27 | 3941278 | -548765 | -549382 | 617 | 0 |
| 2024-03-28 | 3941672 | -372337 | -300532 | -71805 | 0 |
| 2024-04-01 | 3937258 | -49976 | -38999 | -10977 | 0 |
| 2024-04-02 | 3937359 | 179281 | 176251 | 3030 | 0 |
| 2024-04-03 | 3937983 | -70434 | -64911 | -5523 | 0 |
| 2024-04-04 | 3938037 | 8989 | -1347 | 10336 | 0 |
| 2024-04-05 | 3937748 | 184733 | 200464 | -15731 | 0 |
| 2024-04-08 | 3937210 | 551399 | 523823 | 27576 | 0 |
| 2024-04-09 | 3940985 | -99353 | -57269 | -42084 | 0 |
| 2024-04-10 | 3939313 | -113428 | -116454 | 3026 | 0 |
| 2024-04-11 | 3939369 | -225537 | -177195 | -48342 | 0 |
| 2024-04-12 | 3938437 | 144970 | 115426 | 29544 | 0 |
| 2024-04-15 | 3938501 | -15875 | 27952 | -43827 | 0 |
| 2024-04-16 | 3938650 | -207935 | -225785 | 17850 | 0 |
| 2024-04-17 | 3936748 | -76224 | -116150 | 39926 | 0 |
| 2024-04-18 | 3936870 | -21295 | -17495 | -3800 | 0 |
| 2024-04-19 | 3936827 | -304824 | -295941 | -8883 | 0 |
| 2024-04-22 | 3930688 | -319446 | -326229 | 6783 | 0 |
| 2024-04-23 | 3930160 | 60682 | 79379 | -18697 | 0 |
| 2024-04-24 | 3930854 | 342065 | 337759 | 4306 | 0 |
| 2024-04-25 | 3932554 | 152489 | 116017 | 36472 | 0 |
| 2024-04-26 | 3933120 | -72787 | -108010 | 35223 | 0 |
| 2024-04-29 | 3933087 | -11058 | -43448 | 32390 | 0 |
| 2024-04-30 | 3933161 | -351998 | -431911 | 79913 | 0 |
| 2024-05-01 | 3933107 | -204099 | -240229 | 36130 | 0 |
| 2024-05-02 | 3933038 | -84961 | -67529 | -17432 | 0 |
| 2024-05-03 | 3930737 | -395284 | -324801 | -70483 | 0 |
| 2024-05-06 | 3930099 | -129258 | -134362 | 5104 | 0 |
| 2024-05-07 | 3929890 | -88834 | -119630 | 30796 | 0 |
| 2024-05-08 | 3927863 | 99966 | 154996 | -55030 | 0 |
| 2024-05-09 | 3927596 | 288855 | 323262 | -34407 | 0 |
| 2024-05-10 | 3929322 | 761563 | 700828 | 60735 | 0 |
| 2024-05-13 | 3935085 | -261748 | -260917 | -831 | 0 |
| 2024-05-14 | 3933754 | 152758 | 241804 | -89046 | 0 |
| 2024-05-15 | 3934490 | 228064 | 302247 | -74183 | 0 |
| 2024-05-16 | 3935904 | -129016 | -146677 | 17661 | 0 |
| 2024-05-17 | 3935884 | 393259 | 408553 | -15294 | 0 |
| 2024-05-20 | 3935928 | -56247 | -40915 | -15332 | 0 |
| 2024-05-21 | 3932143 | -88490 | -10923 | -77567 | 0 |
| 2024-05-22 | 3931864 | 41196 | 6428 | 34768 | 0 |
| 2024-05-23 | 3932330 | -230922 | -224138 | -6784 | 0 |
| 2024-05-24 | 3932259 | 835 | 123349 | -122514 | 0 |

… (441 more rows in the original file)
