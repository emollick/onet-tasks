# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Q2\_2026\_FV\_Memo.docx

[Open the file](output/Q2_2026_FV_Memo.docx) · Word document, 41 KB

**MEMORANDUM**

**To** Agnieszka Kaplan, Director, Market Risk

**From** Kwame Woods

**Date** July 9, 2026

**Subject June 30 derivative fair value: do not book the StratumRM number**

**Do not book StratumRM’s net liability of \$11,089,741. Book a net liability of \$10,954,095 by manual entry, split as in the first two tables.**

The two totals are only \$135,646 apart, but only by chance. Stratum’s errors are worth several million dollars in each direction and happen to cancel in the total, but not on the balance sheet: non-current derivative assets are understated by \$5.35 million and non-current derivative liabilities by \$5.07 million, both above the \$2.0 million materiality amount. Stratum passes the 1.0% portfolio test (0.15%) because that test nets. Eight deals fail the \$300,000 test.

**March 31 is also wrong.** We booked a net asset of \$21,021,037. It should have been \$25,301,724, which is \$4,280,687 higher and also above \$2.0 million. That needs a decision from Omar and Katherine (see below).

##### What to book at June 30

| **ISDA agreement (USD)**                | **Current**      | **Non-current** | **Fair value**   |
|-----------------------------------------|------------------|-----------------|------------------|
| Larkmoor Bank, N.A.                     | (1,569,928)      | 642,683         | (927,244)        |
| Cordillera National Bank                | (999,140)        | 3,316,683       | 2,317,543        |
| Hollis & Rhine Energy Trading LLC       | (910,095)        | 6,630,159       | 5,720,064        |
| Hollis & Rhine Bank AG, New York Branch | (292,055)        | (2,573,094)     | (2,865,150)      |
| Ostrander Global Commodities, Inc.      | (5,614,044)      | (5,490,042)     | (11,104,087)     |
| Union Prairie Bank, N.A.                | (1,881,114)      | (2,214,107)     | (4,095,221)      |
| **Total**                               | **(11,266,377)** | **312,282**     | **(10,954,095)** |

Parentheses are liabilities. The two Hollis & Rhine companies are shown apart because Legal’s register gives us no right to offset one against the other. These balances exclude June settlements, which were unpaid at June 30. Record those separately, without netting across agreements (TR-07 2.1, 5.1): about \$2.87 million receivable (Larkmoor, Cordillera, Hollis & Rhine Energy) and \$0.82 million payable (Ostrander, Union Prairie), before gas basis swap WM-25-0135. These are my estimates (Q2 settlements sheet); agree them to Treasury’s statements.

**Entry from the ledger.** In the A, B and C columns, positive is a debit and parentheses are a credit. Post A if March 31 is not corrected, or B and then C if it is. June 30 comes out the same. The other side of A and C is the change in fair value of derivatives. The other side of B is not second-quarter earnings. Omar, Katherine and the auditors must settle where it goes before B is posted.

| **Line (USD)**          | **Booked March 31\*** | **June 30 to book** | **A. March 31 left as booked** | **B. Correct March 31** | **C. After B, to June 30** |
|-------------------------|-----------------------|---------------------|--------------------------------|-------------------------|----------------------------|
| Current assets          | 15,920,296            | \-                  | (15,920,296)                   | 1,624,698               | (17,544,994)               |
| Non-current assets      | 11,625,021            | 10,589,526          | (1,035,495)                    | 2,737,794               | (3,773,289)                |
| Current liabilities     | (548,038)             | (11,266,377)        | (10,718,339)                   | (335,369)               | (10,382,970)               |
| Non-current liabilities | (5,976,252)           | (10,277,244)        | (4,300,992)                    | 253,574                 | (4,554,566)                |
| **Net**                 | **21,021,037**        | **(10,954,095)**    | **(31,975,132)**               | **4,280,687**           | **(36,255,819)**           |

\* Split re-created: I do not have the March 31 FV-215 report, only the \$21,021,037 net (the lines add to \$10 less, from rounding). Omar must agree the four opening lines to the ledger first. If March 31 is still undecided on Friday, post A. Second-quarter earnings then carry the \$4,280,687 until March 31 is corrected.

**The June 30 column is the target.** A and C work only if nothing has been posted to these accounts since March 31. If the June 11 premium on WM-26-0029, settlements or anything else has been posted there, book June 30 less the current ledger balance instead, line by line (after B, if B is posted).

##### Why Stratum is wrong

Amounts are the change in our fair value as each error is fixed in the order listed, including credit. Positive means Stratum understates our position.

| **Cause**                                                                                                                                                                                                                                                        | **June 30** | **March 31**  | **Quarters affected**                 |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|---------------|---------------------------------------|
| 1\. First-month gas. The contract for the month after quarter-end has already settled for good. Stratum uses the next contract’s price instead. June 30: August, \$3.180, for July gas fixed at \$2.948. March 31: May, \$2.694, for April gas fixed at \$2.614. | 567,409     | 188,952       | Q1 and Q2 2026; probably earlier      |
| 2a. Oil options, collars and puts. These pay on a monthly average price. Since release 9.4 (May 16), Stratum acts as if averaging began on June 30, not in the month itself. That makes later options look far less risky, and so less valuable, than they are.  | 1,658,111   | \-            | Q2 2026 only                          |
| 2b. The same error on the two extension rights (cause 4).                                                                                                                                                                                                        | (7,810,345) | \-            | Q2 2026 only                          |
| 3\. Oil average price. The contracts move to the next month’s futures price around the 20th. Stratum keeps the first price all month, which is too high while later prices are lower.                                                                            | 1,715,941   | 983,129       | Q1 and Q2 2026; probably earlier      |
| 4\. Extension rights. Ostrander (WM-26-0009) and Union Prairie (WM-26-0012) may each extend once, for a full year. Stratum gives them twelve separate monthly choices, which are worth more than one. Once 2b is fixed, this overstates what we owe.             | 3,894,467   | 3,030,641     | Q1 and Q2 2026 (traded February 2026) |
| 5\. Discounting to month-end, not payment date. Too small to matter.                                                                                                                                                                                             | 6,292       | (16,164)      | Every quarter                         |
| 6\. Hollis & Rhine. Stratum nets two companies as one. Small in total, but it removes \$2.6 million from both non-current assets and non-current liabilities.                                                                                                    | 103,773     | 94,138        | Q1 and Q2 2026                        |
| **Total (rows may miss it by up to \$10: Stratum rounds each leg)**                                                                                                                                                                                              | **135,646** | **4,280,687** |                                       |

**Read 2b and 4 together.** The split between them depends on the order of fixing; the total does not. Net, at June 30 Stratum understates what we owe on the extension rights by about \$4.0 million before credit (\$9.19 million against \$13.16 million). At March 31, before release 9.4, it overstated it by \$3.2 million.

Stratum’s deal terms, volumes, signs, market prices and credit spreads agree with the confirmations and Treasury’s file. I first reproduced its value on all 507 legs to within \$1, which leaves nothing unexplained.

##### March 31

The first-quarter check passed because it took its prices, volatilities and discount factors from Stratum’s own report. It tested Stratum’s arithmetic, not its inputs. Against March 31 market data, the difference is 3.0% of gross value, three times the limit, mostly cause 4.

Non-current derivative assets were understated by about \$2.74 million, the only line over \$2.0 million (booked split re-created; detail on the Q1 2026 sheet). Under the other extension assumptions tested, the net error is \$3.7 to \$5.2 million.

In the second quarter recorded fair value fell by **\$36.26 million** if March 31 is corrected and by **\$31.98 million** if it is not, because it then absorbs the \$4.28 million. I recommend we do not let that happen by default.

**Neither figure is the earnings charge.** Both are before tax, and Omar needs to bring in two more items, unless they were posted to the derivative accounts and so are already in the entry. The premium paid on June 11 for put WM-26-0029 makes the charge larger: the put is in the June 30 balances at \$6.75 million (before credit), but the amount paid must come from Treasury. April to June settlements make it smaller, by about \$3.3 million on my estimate, of which \$2.05 million net is June, unpaid at June 30. Swap WM-25-0135 adds roughly \$0.4 million.

Causes 1 and 3 probably also affected December 31, 2025, but without that date’s price curve I cannot give an amount. The oil curve on January 2 was much flatter than on March 31, so cause 3 should be under \$1 million.

##### How sure we are

Counterparty statements agree with this valuation far better than with Stratum. The largest gap on any deal is about \$77,000; against Stratum it is \$3.3 million. (Cordillera’s, dated June 29, is compared at estimated June 29 prices.)

The main judgement is how much oil prices may move before the two extension decisions. I used listed volatility, as TR-07 directs. A common alternative would cut the liability by \$1.39 million. Union Prairie’s own mark is within \$64,000 of mine and supports the approach used. Ostrander’s statement leaves its extension out, so our \$6.0 million on that right (before credit) has no outside check. None of the eleven assumptions tested in the workbook would make Stratum bookable.

##### Decisions and next steps

| **Action**                                                                                                                                                                                 | **Who**                             | **When**                                     |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|----------------------------------------------|
| Approve the manual June 30 entry; post nothing from Stratum                                                                                                                                | Agnieszka Kaplan                    | Before Friday’s booking                      |
| Agree the March 31 line split to the ledger; check for postings since then; get the WM-26-0029 premium from Treasury                                                                       | Omar Spencer                        | Before Friday’s booking                      |
| Decide with the auditors how March 31 is corrected, and the other side of B                                                                                                                | Omar Spencer, Katherine Murphy      | Before B is posted and Q2 earnings are final |
| Ask Ostrander for its WM-26-0009 extension value (it has offered)                                                                                                                          | Treasury Operations                 | Now; compare on receipt                      |
| Pull December 31, 2025 curve and deals, to value causes 1 and 3                                                                                                                            | Treasury Operations                 | Before March 31 decision                     |
| Approve splitting the Hollis & Rhine companies in Stratum (TR-07 7.3); have causes 1 to 4 and 6 repaired and retested                                                                      | Agnieszka Kaplan; StratumRM support | Manual entries until done                    |
| Base the quarterly check on the confirmations and Treasury’s prices, not FV-210. Raise the first-quarter control failure with Omar and Katherine; check how earlier quarters were verified | Agnieszka Kaplan                    | Raise now; change before September 30        |

## Q2\_2026\_FV\_Verification.xlsx

[Open the file](output/Q2_2026_FV_Verification.xlsx) · Excel workbook, 689 KB

**Sheet: Summary**

| Q2 2026 derivative fair value: independent verification |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Wray Mesa Resources, Inc.   Balance sheet date June 30, 2026   StratumRM run SRM-0630-004417   TR-07 section 6   USD, Company side, assets positive |   |   |   |   |   |   |
| Do not book the StratumRM number. Book a net liability of \$10,954,095 from this workbook by manual entry. |   |   |   |   |   |   |
| The totals are only \$135,646 apart, but only because large errors in Stratum cancel. Non-current assets and non-current liabilities are each understated by more than \$5 million, and eight deals fail the \$300,000 limit. |   |   |   |   |   |   |
| Fair value |   |   |   |   | Where to look |   |
|   | Supported | StratumRM | Difference | Over \$2.0 million? | FV by ISDA | Amounts to book, lines, entries |
| Risk-free value | -11,469,838.90 | -11345538 | -124301 |   | Causes | Each error, dollars, quarters, repair |
| Credit adjustment | 515744 | 255797 | 259947 |   | Deals | 32 deals, limit test |
| Net fair value | -10,954,094.58 | -11089741 | 135646 | No | Legs | 507 legs beside Stratum, live formulas |
| Non-current derivative assets | 10,589,525.88 | 5241630 | 5,347,895.88 | Yes - material | Leg check | Type a Leg ID to recompute it |
| Current derivative liabilities | -11,266,376.82 | -11126268 | -140109 | No | Statements | Counterparty marks |
| Non-current derivative liabilities | -10,277,243.64 | -5205102 | -5,072,141.64 | Yes - material | Q1 2026 | March 31 revalued |
|   |   |   |   |   | Q2 settlements | April to June, estimated |
| TR-07 tests |   |   |   |   | Assumptions | Sensitivities |
| Test | Result | Limit | Outcome |   | Checks | Controls |
| 6.2 Net risk-free difference / gross value | 0.0015 | 0.01 | Pass |   | Trade terms / Periods / Fixings | Confirmations, dates, forwards |
| 6.3 Deals with a difference over \$300,000 | 8 | 0 | Fail - explained on Deals |   | Extension / Steps / Credit | Calculations behind Legs |
| 7.2 Largest balance sheet line difference | 5,347,895.88 | 2000000 | Fail - material |   | Q1 legs / Market / Vols | March 31 legs; June 30 inputs |
| Leg differences added without offsetting | 51,355,133.50 |   | The 6.2 test passes only because these offset |   |   |   |
| From StratumRM to the supported value |   |   |   |   |   |   |
| Cause | June 30 fair value | March 31 fair value | Quarters |   |   |   |
| StratumRM as reported / booked | -11089741 | 21021037 |   |   |   |   |
| 1  First-month gas: contract had already expired | 567409 | 188952 | Q1, Q2, probably earlier |   |   |   |
| 2a  Option averaging starts too early: collars and puts | 1,658,110.70 | 0 | Q2 only |   |   |   |
| 2b  Option averaging starts too early: extension legs | -7,810,345.48 | 0 | Q2 only |   |   |   |
| 3  Oil average priced on one contract all month | 1,715,941.19 | 983129 | Q1, Q2, probably earlier |   |   |   |
| 4  Extension valued as twelve separate options | 3,894,466.59 | 3,030,641.18 | Q1, Q2 |   |   |   |
| 5  Discounted to period end, not Payment Date | 6291.74 | -16164 | Every quarter; immaterial |   |   |   |
| 6  Hollis &amp; Rhine: two companies netted as one | 103773 | 94138.1 | Q1, Q2 |   |   |   |
| 7  Rounding in the Stratum report | -0.3546 | -9.9631 |   |   |   |   |
| Supported value | -10,954,094.58 | 25,301,723.92 |   |   |   |   |
| Amounts follow the order of correction. Read 2b and 4 together: net, Stratum understates the June 30 extension liability by about \$4.0 million before credit. See Causes. |   |   |   |   |   |   |
| March 31 was booked \$4.28 million too low in net value, and non-current derivative assets \$2.74 million too low (booked split re-created). Both are above the \$2.0 million materiality amount. See Q1 2026. |   |   |   |   |   |   |
| Workbook controls | ALL OK |   |   |   |   |   |
| Prepared by | Kwame Woods, July 9, 2026 |   |   |   |   |   |
| Reviewed by |   |   |   |   |   |   |

**Sheet: FV by ISDA**

| Fair value supported at June 30, 2026, by ISDA agreement |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| USD, Company side. Current = Calculation Periods ending by June 30, 2027. Offset inside each agreement only, current and non-current separately (TR-07 5.1). |   |   |   |   |   |   |   |   |   |   |   |
| Live: sums of the Legs sheet. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Fair value to book |   |   |   |   |   |   |   |   |   |   |   |
| Register ref | Code | Counterparty | Risk-free value | Spread (bp) | Credit adjustment | Fair value | Current | Non-current | Stratum fair value | Stratum current | Stratum non-current |
| ISDA-01 | LKB | Larkmoor Bank, N.A. | -925688 | 310 | -1556.29 | -927244 | -1,569,927.59 | 642683 | -1,025,156.96 | -1,639,191.76 | 614035 |
| ISDA-02 | CNB | Cordillera National Bank | 2,364,344.34 | 92 | -46801.1 | 2,317,543.21 | -999140 | 3,316,683.46 | -461006 | -2,278,324.89 | 1,817,318.56 |
| ISDA-03 | HRE | Hollis &amp; Rhine Energy Trading LLC | 5,896,284.46 | 134 | -176221 | 5,720,063.85 | -910095 | 6,630,158.94 | 2,239,462.12 | -1,176,979.47 | 3,416,441.59 |
| ISDA-04 | HRB | Hollis &amp; Rhine Bank AG, New York Branch | -3,050,448.97 | 310 | 185299 | -2,865,149.62 | -292055 | -2,573,094.30 | -1,075,014.02 | -468847 | -606167 |
| ISDA-05 | OGC | Ostrander Global Commodities, Inc. | -11,476,650.49 | 310 | 372564 | -11,104,086.51 | -5,614,044.38 | -5,490,042.13 | -8,066,811.36 | -4,464,366.28 | -3,602,445.08 |
| ISDA-06 | UPB | Union Prairie Bank, N.A. | -4,277,680.42 | 310 | 182459 | -4,095,221.38 | -1,881,114.17 | -2,214,107.22 | -2,701,213.47 | -1,098,555.36 | -1,602,658.11 |
|   |   | Total | -11,469,838.90 |   | 515744 | -10,954,094.58 | -11,266,376.82 | 312282 | -11,089,740.02 | -11,126,264.46 | 36524.4 |
|   |   |   |   |   |   |   |   |   | Stratum split by agreement is re-created; FV-215 itself reports Hollis &amp; Rhine as one group. |   |   |
| 2. Balance sheet lines |   |   |   |   |   |   |   |   |   |   |   |
| Line |   |   | Supported |   | Stratum FV-215 | Difference | Over \$2.0 million? | Of which: netting the two H&amp;R entities |   |   |   |
| Current derivative assets |   |   | 0 |   | 0 | 0 | No | 0 |   |   |   |
| Non-current derivative assets |   |   | 10,589,525.88 |   | 5241630 | 5,347,895.88 | Yes - material | 2,573,094.30 |   |   |   |
| Current derivative liabilities |   |   | -11,266,376.82 |   | -11126268 | -140109 | No | 0 |   |   |   |
| Non-current derivative liabilities |   |   | -10,277,243.64 |   | -5205102 | -5,072,141.64 | Yes - material | -2,573,094.30 |   |   |   |
| Net |   |   | -10,954,094.58 |   | -11089740 | 135645 | No | 0 |   |   |   |
| FV-215 as reported |   | Fair value | Credit adj | Current | Non-current |   |   |   |   |   |   |
| Cordillera |   | -461003 | -66806 | -2278323 | 1817320 |   |   |   |   |   |   |
| Hollis &amp; Rhine |   | 1164449 | -62150 | -1645827 | 2810276 |   |   |   |   |   |   |
| Larkmoor |   | -1025159 | -882 | -1639192 | 614034 |   |   |   |   |   |   |
| Ostrander |   | -8066813 | 259418 | -4464367 | -3602446 |   |   |   |   |   |   |
| Union Prairie |   | -2701215 | 126217 | -1098559 | -1602656 |   |   |   |   |   |   |
| Total |   | -11089741 | 255797 | -11126268 | 36528 |   |   |   |   |   |   |
| 3. Entry from the booked March 31 balances to June 30 |   |   |   |   |   |   |   |   |   |   |   |
| Positive = debit, parentheses = credit. Use A alone if March 31 is not corrected, or B then C if it is. A and C hold only if nothing has been posted to these accounts since March 31 (note below). |   |   |   |   |   |   |   |   |   |   |   |
| Line |   |   | March 31 as booked (split re-created) |   | A. March 31 not corrected: entry to June 30 | B. Correct March 31 first | C. Then entry to June 30 | June 30 balance to book |   |   |   |
| Current derivative assets |   |   | 15,920,296.30 |   | -15,920,296.30 | 1,624,697.55 | -17,544,993.85 | 0 |   |   |   |
| Non-current derivative assets |   |   | 11,625,020.68 |   | -1,035,494.80 | 2,737,794.17 | -3,773,288.98 | 10,589,525.88 |   |   |   |
| Current derivative liabilities |   |   | -548038 |   | -10,718,338.53 | -335369 | -10,382,969.95 | -11,266,376.82 |   |   |   |
| Non-current derivative liabilities |   |   | -5,976,251.66 |   | -4,300,991.98 | 253574 | -4,554,565.73 | -10,277,243.64 |   |   |   |
| Rounding in the re-created split |   |   | 9.9631 |   | -9.9631 | -9.9631 | 0 | 0 |   |   |   |
| Net fair value |   |   | 21021037 |   | -31,975,131.58 | 4,280,686.92 | -36,255,818.50 | -10,954,094.58 |   |   |   |
| Other side of A and C: change in fair value of derivatives |   |   |   |   | 31,975,131.58 |   | 36,255,818.50 |   |   |   |   |
| Other side of B: first-quarter correction, account to be decided (note below) |   |   |   |   |   | -4,280,686.92 |   |   |   |   |   |
| The booked split between the four lines is re-created, because FV-215 for March 31 is not in the folder. Only the net of \$21,021,037 (JE 2026-03-0418) is known to be what was posted. Agree the four opening lines to the ledger before posting; a different split moves dollars between lines of A and B, … |   |   |   |   |   |   |   |   |   |   |   |
| The June 30 column is the target in every case. If the premium paid on June 11 for deal 0029, settlements or anything else has been posted to these accounts since March 31, replace A (or C) with the June 30 column less the current ledger balance (after B, if B is posted), line by line. The other … |   |   |   |   |   |   |   |   |   |   |   |
| The other side of A and C is the change in recorded fair value, not the whole earnings effect: see Q1 2026, section 3. The other side of B belongs to the first quarter, not to second-quarter earnings. The Controller, the CFO and the auditors must decide the account before B is posted. |   |   |   |   |   |   |   |   |   |   |   |
| These balances exclude June settlements, which were unpaid at June 30 and are recorded separately as receivable or payable, agreement by agreement (TR-07 2.1, 5.1). See Q2 settlements. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Reference only: correction if the Stratum balances have been loaded |   |   |   |   |   |   |   |   |   |   |   |
| Line |   |   | Debit |   | Credit |   |   |   |   |   |   |
| Current derivative assets |   |   | 0 |   | 0 |   |   |   |   |   |   |
| Non-current derivative assets |   |   | 5,347,895.88 |   | 0 |   |   |   |   |   |   |
| Current derivative liabilities |   |   | 0 |   | 140109 |   |   |   |   |   |   |
| Non-current derivative liabilities |   |   | 0 |   | 5,072,141.64 |   |   |   |   |   |   |
| Gain / loss on derivatives |   |   | 0 |   | 135645 |   |   |   |   |   |   |
| Total |   |   | 5,347,895.88 |   | 5,347,895.88 |   |   |   |   |   |   |
| Not needed if nothing is posted from Stratum. It moves Stratum's June 30 balances to the supported ones. FV-215's four lines add to \$1 less than its printed total, so the gain here is \$1 less than the \$135,646 on Summary. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Causes**

| Why the StratumRM number differs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| USD, independent less Stratum. Positive = Stratum understates the Company's value. Risk-free columns are live from Legs; credit effects come from the model. |   |   |   |   |   |   |   |   |   |
| Each amount is the change from fixing that cause after the ones above it. Another order moves dollars between causes 2, 3 and 4 but not the total. Read 2b and 4 together (note below the table). |   |   |   |   |   |   |   |   |   |
| # | Cause | June 30 risk-free | June 30 credit effect | June 30 fair value | March 31 risk-free | March 31 fair value | Quarters affected | What Stratum does, and the evidence | Repair |
| 1 | First-month gas: contract had already expired | 568591 | -1182.29 | 567409 | 189166 | 188952 | Q1 2026 and Q2 2026. Same rule at earlier quarter-ends; cannot be priced from the folder. | Gas for the month after quarter-end is already fixed, because its contract has settled for the last time and left the curve. Stratum uses the nearest listed month instead (methods note, section 3). June 30: July (NGN6) settled June 26 at \$2.948; Stratum used August at \$3.180. Affects the July legs … | Load final settlements for contracts that have expired but whose month is not over. |
| 2a | Option averaging starts too early: collars and puts | 1,688,201.20 | -30090.5 | 1,658,110.70 | 0 | 0 | Q2 2026 only. Release 9.4 was installed May 16, 2026. March 31 used release 9.3.2 and its option averaging is right. | Monthly-average oil options are priced as if daily averaging began on June 30 instead of on the first day of each month. That removes about two-thirds of the variance on later months. The \$60 puts for December 2028 need about 27% volatility; Stratum in effect used 16%. The vendor tested only … | Return to release 9.3.2 averaging or obtain a vendor fix; retest on options out to 2028. |
| 2b | Option averaging starts too early: extension legs | -8,198,501.23 | 388156 | -7,810,345.48 | 0 | 0 | Q2 2026 only, as above. | Same error on the 24 extension legs of deals 0009 and 0012. At June 30 it more than offsets cause 4. | As above. |
| 3 | Oil average priced on one contract all month | 1,743,700.95 | -27759.8 | 1,715,941.19 | 994150 | 983129 | Q1 2026 and Q2 2026. Same rule at earlier quarter-ends; cannot be priced from the folder. | The confirmations average the First Nearby contract on each day. That contract rolls around the 20th, so roughly the last third of each month prices on the next one. July is 14 days at \$74.50 and 8 at \$73.35, an average of \$74.08. Stratum uses \$74.50 for all of July. Prices fall with time, so … | Build monthly-average forwards (and volatilities) from daily First Nearby contracts. |
| 4 | Extension valued as twelve separate options | 4,067,174.30 | -172708 | 3,894,466.59 | 3,144,849.95 | 3,030,641.18 | Q1 2026 and Q2 2026. Both deals were traded in February 2026, so no earlier quarter. | Ostrander (0009) and Union Prairie (0012) may extend once, for the whole year, or not at all. Stratum books twelve monthly calls, each exercised on its own (methods note, section 2). On the same volatility, twelve separate choices are worth more than one, so this overstates the liability once 2b is … | Book each extension as one option on the extension swap. |
| 5 | Discounted to period end, not Payment Date | 6533.27 | -241.53 | 6291.74 | -16181.8 | -16164 | Every quarter. Too small to matter. | TR-07 3.3 requires the Payment Date, about a week later than the period end Stratum uses. | Change when other repairs are made. |
| 6 | Hollis &amp; Rhine: two companies netted as one | 0 | 103773 | 103773 | 0 | 94138.1 | Q1 2026 and Q2 2026. All open deals with the Bank date from March 2026. | Stratum nets Energy Trading LLC and Bank AG and charges one spread. Legal's register shows two ISDA agreements with no set-off between them. The effect on net value is small, but netting removes about \$2.6 million from both non-current assets and non-current liabilities. | Split the two entities in the Admin parent table (TR-07 7.3 approval needed). |
| 7 | Rounding in the Stratum report | -1.2672 | -0.065 | -1.3322 | -10.4402 | -10.4402 | None | FV-210 rounds each leg to the dollar. | None needed. |
|   | Total difference | -124302 | 259947 | 135645 | 4,311,974.25 | 4,280,686.44 |   |   |   |
|   | Check: independent less Stratum | -124302 |   | 135645 |   |   |   |   |   |
| Credit effects of causes 1 to 5 keep Stratum's Hollis &amp; Rhine grouping; cause 6 is the effect of splitting it at the corrected values. |   |   |   |   |   |   |   |   |   |
| Read 2b and 4 together. At June 30, before credit, Stratum carries the two extension rights at \$(9.19) million; the supported value is \$(13.16) million. Stratum understates that liability by \$3.96 million. On those legs a \$(8.20) million understatement (2b), a \$4.07 million overstatement (4) and … |   |   |   |   |   |   |   |   |   |
|   | Checked and found right in Stratum |   |   |   |   |   |   |   |   |
|   | All 32 deals are there once. Counterparty, dates, daily volumes, prices and strikes match the signed confirmations on all 507 legs. |   |   |   |   |   |   |   |   |
|   | Futures, volatilities, basis, OIS rates and credit spreads match Treasury's June 30 file. Front-month futures also match the NYMEX history. |   |   |   |   |   |   |   |   |
|   | Gas options (other than July), basis swaps, gas swaps (other than July) and the bullet oil swap 0023 use the right contract and formula. |   |   |   |   |   |   |   |   |
|   | Signs, and the twelve-month split between current and non-current. |   |   |   |   |   |   |   |   |

**Sheet: Deals**

| Value by deal |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Risk-free value, USD, Company side. TR-07 6.3: differences over \$300,000 are investigated. All are explained by the causes shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Live: sums of the Legs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deal | ISDA | Type | Index | Start | End | Legs | Independent | Stratum | Difference | Over \$300,000? | 1 Expired gas contract | 2 Averaging start | 3 Contract roll | 4 Extension | 5 Payment Date |
| WM-25-0117 | LKB | Swap | WTI average | 2026-07-01 | 2026-12-31 | 6 | -470045 | -625505 | 155460 | No | 0 | 0 | 155127 | 0 | 333.751 |
| WM-25-0119 | CNB | Swap | NG last day | 2026-07-01 | 2027-03-31 | 9 | 683067 | 468616 | 214451 | No | 215098 | 0 | 0 | 0 | -646.482 |
| WM-25-0121 | CNB | Swap | WTI average | 2026-07-01 | 2027-06-30 | 12 | -2,024,383.23 | -2224148 | 199765 | No | 0 | 0 | 198424 | 0 | 1339.44 |
| WM-25-0124 | HRE | Swap | NG last day | 2026-07-01 | 2026-12-31 | 6 | -2995.57 | -289793 | 286797 | No | 286797 | 0 | 0 | 0 | 1.2457 |
| WM-25-0126 | HRE | Swap | WTI average | 2026-07-01 | 2026-12-31 | 6 | -195923 | -303133 | 107210 | No | 0 | 0 | 107067 | 0 | 142.958 |
| WM-25-0128 | LKB | Collar | NG last day | 2026-07-01 | 2026-10-31 | 8 | 69580.4 | 71607 | -2026.61 | No | -1970.24 | 0 | 0 | 0 | -56.2453 |
| WM-25-0130 | CNB | Collar | WTI average | 2026-07-01 | 2026-12-31 | 12 | -1,794,618.14 | -1515893 | -278725 | No | 0 | -399047 | 119110 | 0 | 1210.69 |
| WM-25-0133 | UPB | Three-way collar | WTI average | 2026-07-01 | 2027-06-30 | 36 | -2,219,839.75 | -1339862 | -879978 | Yes | 0 | -1,005,731.38 | 124368 | 0 | 1388.3 |
| WM-25-0135 | OGC | Basis swap | CIG basis | 2026-07-01 | 2026-12-31 | 6 | 125321 | 125390 | -68.7475 | No | 0 | 0 | 0 | 0 | -68.4588 |
| WM-26-0002 | LKB | Collar | WTI average | 2027-01-01 | 2027-12-31 | 24 | -1,294,978.54 | -1130473 | -164506 | No | 0 | -247528 | 82306.2 | 0 | 717.296 |
| WM-26-0003 | UPB | Swap | NG last day | 2027-01-01 | 2027-12-31 | 12 | 436212 | 436582 | -369.528 | No | 0 | 0 | 0 | 0 | -371.004 |
| WM-26-0004 | LKB | Swap | WTI average | 2027-01-01 | 2027-12-31 | 12 | 687010 | 577256 | 109754 | No | 0 | 0 | 110187 | 0 | -432.451 |
| WM-26-0005 | HRE | Basis swap | CIG basis | 2027-01-01 | 2027-12-31 | 12 | 610978 | 611364 | -385.701 | No | 0 | 0 | 0 | 0 | -387.047 |
| WM-26-0006 | HRE | Collar | WTI average | 2027-01-01 | 2027-12-31 | 24 | -1,263,517.14 | -1122363 | -141154 | No | 0 | -212879 | 71024.1 | 0 | 702.464 |
| WM-26-0007 | OGC | Three-way collar | WTI average | 2027-01-01 | 2027-12-31 | 36 | -2,739,899.56 | -654305 | -2,085,594.56 | Yes | 0 | -2,183,664.86 | 96509.2 | 0 | 1562.74 |
| WM-26-0009 | OGC | Extendible swap | WTI average | 2026-07-01 | 2027-12-31 | 18 | -7,853,837.79 | -6823423 | -1,030,414.79 | Yes | 0 | -4,214,780.58 | 345475 | 2,834,183.76 | 4706.89 |
| WM-26-0010 | CNB | Put | WTI average | 2027-01-01 | 2027-12-31 | 12 | 5,141,615.09 | 2535645 | 2,605,970.09 | Yes | 0 | 2,608,057.71 | 882.113 | 0 | -2970.07 |
| WM-26-0011 | OGC | Collar | NG last day | 2026-11-01 | 2027-03-31 | 10 | 381583 | 381832 | -249.076 | No | 0 | 0 | 0 | 0 | -248.393 |
| WM-26-0012 | UPB | Extendible swap | WTI average | 2027-01-01 | 2028-12-31 | 24 | -6,703,661.01 | -4107653 | -2,596,008.01 | Yes | 0 | -3,983,720.64 | 150541 | 1,232,990.55 | 4180.87 |
| WM-26-0014 | HRB | Three-way collar | NG last day | 2026-07-01 | 2027-06-30 | 36 | -28629.4 | -97211 | 68581.6 | No | 68666.2 | 0 | 0 | 0 | -84.2328 |
| WM-26-0015 | HRB | Three-way collar | WTI average | 2028-01-01 | 2028-12-31 | 36 | -2,745,053.84 | -623260 | -2,121,793.84 | Yes | 0 | -2,142,802.14 | 19281.4 | 0 | 1725.93 |
| WM-26-0016 | HRB | Basis swap | NWPL basis | 2026-07-01 | 2027-03-31 | 9 | -119218 | -119223 | 4.6369 | No | 0 | 0 | 0 | 0 | 5.0577 |
| WM-26-0017 | OGC | Collar | WTI average | 2028-01-01 | 2028-12-31 | 24 | -477708 | -443007 | -34700.7 | No | 0 | -48279.5 | 13284.2 | 0 | 293.934 |
| WM-26-0018 | UPB | Collar | NG last day | 2027-01-01 | 2027-12-31 | 24 | 154830 | 154968 | -138.255 | No | 0 | 0 | 0 | 0 | -137.232 |
| WM-26-0019 | UPB | Put | WTI average | 2028-01-01 | 2028-12-31 | 12 | 4,048,644.99 | 2057409 | 1,991,235.99 | Yes | 0 | 1,994,437.88 | -656.732 | 0 | -2545.98 |
| WM-26-0020 | HRB | Swap | WTI average | 2026-07-01 | 2027-03-31 | 9 | -157547 | -258799 | 101252 | No | 0 | 0 | 101098 | 0 | 152.703 |
| WM-26-0022 | OGC | Swap | NG last day | 2028-01-01 | 2028-12-31 | 12 | -935359 | -935960 | 601.179 | No | 0 | 0 | 0 | 0 | 601.538 |
| WM-26-0023 | OGC | Bullet swap | WTI last day | 2026-08-01 | 2027-01-31 | 6 | 23249.2 | 23244 | 5.2428 | No | 0 | 0 | 0 | 0 | 4.7365 |
| WM-26-0024 | LKB | Basis swap | NWPL basis | 2027-01-01 | 2027-12-31 | 12 | 82744.7 | 82840 | -95.345 | No | 0 | 0 | 0 | 0 | -95.1527 |
| WM-26-0025 | UPB | Collar | WTI average | 2027-01-01 | 2027-09-30 | 18 | 6133.15 | -28875 | 35008.1 | No | 0 | 1573.95 | 33454.3 | 0 | -20.1738 |
| WM-26-0027 | CNB | Swap | WTI average | 2028-01-01 | 2028-12-31 | 12 | 358664 | 341580 | 17083.5 | No | 0 | 0 | 17313.7 | 0 | -231.059 |
| WM-26-0029 | HRE | Put | WTI average | 2028-01-01 | 2028-12-31 | 12 | 6,747,741.64 | 3429016 | 3,318,725.64 | Yes | 0 | 3,324,063.13 | -1094.55 | 0 | -4243.29 |
| Total |   |   |   |   |   | 507 | -11,469,838.90 | -11345537 | -124302 | 8 deals | 568591 | -6,510,300.02 | 1,743,700.95 | 4,067,174.30 | 6533.27 |

… (more columns in the original file)

**Sheet: Legs**

| All 507 legs: independent value beside StratumRM |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Company side, assets positive. Blue = from signed confirmation or Stratum report; black = formula. Time is Act/365 to the last price fixing, or to the notice date for extensions. Effective volatility = total standard deviation / square root of time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit values and forwards are undiscounted. Stratum columns are FV-210 as reported. Cause columns follow the order on the Causes sheet and are built on the Steps sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade (signed confirmation) |   |   |   |   |   |   |   | Independent valuation |   |   |   |   |   |   |   |
| Leg ID | Deal | ISDA | Index | Position | Period | Quantity | Fixed / strike | Contract 1 | Days 1 | Price 1 | Contract 2 | Days 2 | Price 2 | Forward | Strike / price 1 |
| 0117-0001 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-07-01 | 93000 | 70.85 | CLQ6 | 14 | 74.5 | CLU6 | 8 | 73.35 | 74.0818 |   |
| 0117-0002 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-08-01 | 93000 | 70.85 | CLU6 | 14 | 73.35 | CLV6 | 7 | 72.33 | 73.01 |   |
| 0117-0003 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-09-01 | 90000 | 70.85 | CLV6 | 15 | 72.33 | CLX6 | 6 | 71.36 | 72.0529 |   |
| 0117-0004 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-10-01 | 85250 | 70.85 | CLX6 | 14 | 71.36 | CLZ6 | 8 | 70.51 | 71.0509 |   |
| 0117-0005 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-11-01 | 82500 | 70.85 | CLZ6 | 15 | 70.51 | CLF7 | 5 | 69.76 | 70.3225 |   |
| 0117-0006 | WM-25-0117 | LKB | WTI average | Receive fixed | 2026-12-01 | 85250 | 70.85 | CLF7 | 15 | 69.76 | CLG7 | 7 | 69.05 | 69.5341 |   |
| 0119-0007 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-07-01 | 930000 | 3.685 | NGN6 | 1 | 2.948 |   |   |   | 2.948 |   |
| 0119-0008 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-08-01 | 930000 | 3.685 | NGQ6 | 1 | 3.18 |   |   |   | 3.18 |   |
| 0119-0009 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-09-01 | 900000 | 3.685 | NGU6 | 1 | 3.217 |   |   |   | 3.217 |   |
| 0119-0010 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-10-01 | 930000 | 3.685 | NGV6 | 1 | 3.356 |   |   |   | 3.356 |   |
| 0119-0011 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-11-01 | 900000 | 3.685 | NGX6 | 1 | 3.689 |   |   |   | 3.689 |   |
| 0119-0012 | WM-25-0119 | CNB | NG last day | Receive fixed | 2026-12-01 | 930000 | 3.685 | NGZ6 | 1 | 3.996 |   |   |   | 3.996 |   |
| 0119-0013 | WM-25-0119 | CNB | NG last day | Receive fixed | 2027-01-01 | 930000 | 3.685 | NGF7 | 1 | 4.18 |   |   |   | 4.18 |   |
| 0119-0014 | WM-25-0119 | CNB | NG last day | Receive fixed | 2027-02-01 | 840000 | 3.685 | NGG7 | 1 | 4.095 |   |   |   | 4.095 |   |
| 0119-0015 | WM-25-0119 | CNB | NG last day | Receive fixed | 2027-03-01 | 930000 | 3.685 | NGH7 | 1 | 3.807 |   |   |   | 3.807 |   |
| 0121-0016 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-07-01 | 77500 | 67.4 | CLQ6 | 14 | 74.5 | CLU6 | 8 | 73.35 | 74.0818 |   |
| 0121-0017 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-08-01 | 77500 | 67.4 | CLU6 | 14 | 73.35 | CLV6 | 7 | 72.33 | 73.01 |   |
| 0121-0018 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-09-01 | 75000 | 67.4 | CLV6 | 15 | 72.33 | CLX6 | 6 | 71.36 | 72.0529 |   |
| 0121-0019 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-10-01 | 77500 | 67.4 | CLX6 | 14 | 71.36 | CLZ6 | 8 | 70.51 | 71.0509 |   |
| 0121-0020 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-11-01 | 75000 | 67.4 | CLZ6 | 15 | 70.51 | CLF7 | 5 | 69.76 | 70.3225 |   |
| 0121-0021 | WM-25-0121 | CNB | WTI average | Receive fixed | 2026-12-01 | 77500 | 67.4 | CLF7 | 15 | 69.76 | CLG7 | 7 | 69.05 | 69.5341 |   |
| 0121-0022 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-01-01 | 77500 | 67.4 | CLG7 | 12 | 69.05 | CLH7 | 7 | 68.45 | 68.8289 |   |
| 0121-0023 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-02-01 | 70000 | 67.4 | CLH7 | 15 | 68.45 | CLJ7 | 4 | 67.91 | 68.3363 |   |
| 0121-0024 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-03-01 | 77500 | 67.4 | CLJ7 | 16 | 67.91 | CLK7 | 6 | 67.42 | 67.7764 |   |
| 0121-0025 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-04-01 | 75000 | 67.4 | CLK7 | 14 | 67.42 | CLM7 | 8 | 66.92 | 67.2382 |   |
| 0121-0026 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-05-01 | 77500 | 67.4 | CLM7 | 14 | 66.92 | CLN7 | 6 | 66.53 | 66.803 |   |
| 0121-0027 | WM-25-0121 | CNB | WTI average | Receive fixed | 2027-06-01 | 75000 | 67.4 | CLN7 | 15 | 66.53 | CLQ7 | 6 | 66.15 | 66.4214 |   |
| 0124-0028 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-07-01 | 1240000 | 3.395 | NGN6 | 1 | 2.948 |   |   |   | 2.948 |   |
| 0124-0029 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-08-01 | 1240000 | 3.395 | NGQ6 | 1 | 3.18 |   |   |   | 3.18 |   |
| 0124-0030 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-09-01 | 1200000 | 3.395 | NGU6 | 1 | 3.217 |   |   |   | 3.217 |   |
| 0124-0031 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-10-01 | 1240000 | 3.395 | NGV6 | 1 | 3.356 |   |   |   | 3.356 |   |
| 0124-0032 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-11-01 | 1200000 | 3.395 | NGX6 | 1 | 3.689 |   |   |   | 3.689 |   |
| 0124-0033 | WM-25-0124 | HRE | NG last day | Receive fixed | 2026-12-01 | 1240000 | 3.395 | NGZ6 | 1 | 3.996 |   |   |   | 3.996 |   |
| 0126-0034 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-07-01 | 62000 | 71.15 | CLQ6 | 14 | 74.5 | CLU6 | 8 | 73.35 | 74.0818 |   |
| 0126-0035 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-08-01 | 62000 | 71.15 | CLU6 | 14 | 73.35 | CLV6 | 7 | 72.33 | 73.01 |   |
| 0126-0036 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-09-01 | 60000 | 71.15 | CLV6 | 15 | 72.33 | CLX6 | 6 | 71.36 | 72.0529 |   |
| 0126-0037 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-10-01 | 62000 | 71.15 | CLX6 | 14 | 71.36 | CLZ6 | 8 | 70.51 | 71.0509 |   |
| 0126-0038 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-11-01 | 60000 | 71.15 | CLZ6 | 15 | 70.51 | CLF7 | 5 | 69.76 | 70.3225 |   |
| 0126-0039 | WM-25-0126 | HRE | WTI average | Receive fixed | 2026-12-01 | 62000 | 71.15 | CLF7 | 15 | 69.76 | CLG7 | 7 | 69.05 | 69.5341 |   |
| 0128-0040 | WM-25-0128 | LKB | NG last day | Long put | 2026-07-01 | 775000 | 3 | NGN6 | 1 | 2.948 |   |   |   | 2.948 |   |
| 0128-0041 | WM-25-0128 | LKB | NG last day | Long put | 2026-08-01 | 775000 | 3 | NGQ6 | 1 | 3.18 |   |   |   | 3.18 | 0.9434 |
| 0128-0042 | WM-25-0128 | LKB | NG last day | Long put | 2026-09-01 | 750000 | 3 | NGU6 | 1 | 3.217 |   |   |   | 3.217 | 0.9325 |
| 0128-0043 | WM-25-0128 | LKB | NG last day | Long put | 2026-10-01 | 775000 | 3 | NGV6 | 1 | 3.356 |   |   |   | 3.356 | 0.8939 |
| 0128-0044 | WM-25-0128 | LKB | NG last day | Short call | 2026-07-01 | 775000 | 3.68 | NGN6 | 1 | 2.948 |   |   |   | 2.948 |   |
| 0128-0045 | WM-25-0128 | LKB | NG last day | Short call | 2026-08-01 | 775000 | 3.68 | NGQ6 | 1 | 3.18 |   |   |   | 3.18 | 1.1572 |
| 0128-0046 | WM-25-0128 | LKB | NG last day | Short call | 2026-09-01 | 750000 | 3.68 | NGU6 | 1 | 3.217 |   |   |   | 3.217 | 1.1439 |
| 0128-0047 | WM-25-0128 | LKB | NG last day | Short call | 2026-10-01 | 775000 | 3.68 | NGV6 | 1 | 3.356 |   |   |   | 3.356 | 1.0965 |
| 0130-0048 | WM-25-0130 | CNB | WTI average | Long put | 2026-07-01 | 93000 | 57.5 | CLQ6 | 14 | 74.5 | CLU6 | 8 | 73.35 | 74.0818 | 0.7718 |
| 0130-0049 | WM-25-0130 | CNB | WTI average | Long put | 2026-08-01 | 93000 | 57.5 | CLU6 | 14 | 73.35 | CLV6 | 7 | 72.33 | 73.01 | 0.7839 |
| 0130-0050 | WM-25-0130 | CNB | WTI average | Long put | 2026-09-01 | 90000 | 57.5 | CLV6 | 15 | 72.33 | CLX6 | 6 | 71.36 | 72.0529 | 0.795 |
| 0130-0051 | WM-25-0130 | CNB | WTI average | Long put | 2026-10-01 | 93000 | 57.5 | CLX6 | 14 | 71.36 | CLZ6 | 8 | 70.51 | 71.0509 | 0.8058 |
| 0130-0052 | WM-25-0130 | CNB | WTI average | Long put | 2026-11-01 | 90000 | 57.5 | CLZ6 | 15 | 70.51 | CLF7 | 5 | 69.76 | 70.3225 | 0.8155 |
| 0130-0053 | WM-25-0130 | CNB | WTI average | Long put | 2026-12-01 | 93000 | 57.5 | CLF7 | 15 | 69.76 | CLG7 | 7 | 69.05 | 69.5341 | 0.8243 |
| 0130-0054 | WM-25-0130 | CNB | WTI average | Short call | 2026-07-01 | 93000 | 72.25 | CLQ6 | 14 | 74.5 | CLU6 | 8 | 73.35 | 74.0818 | 0.9698 |

… (453 more rows and more columns in the original file)

**Sheet: Leg check**

| Recompute one leg step by step |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Type any Leg ID in the yellow cell. Swaps, oil average options and gas options: prices and volatilities are read again from Market and Vols, then the value is rebuilt and compared with Legs. |   |   |   |   |   |   |   |   |   |   |
| Extension legs: forward, time and standard deviation are copied from the Extension sheet, where they are built step by step. Here only unit value, discounting and quantity are recomputed. |   |   |   |   |   |   |   |   |   |   |
| Leg ID | 0015-0340 |   |   |   |   |   |   |   |   |   |
| Row on Legs | 340 | Pricing day | Date | Price | Volatility | Years | Contract | Pair sum | Price (number) | Row on Market |
| Deal | WM-26-0015 | 1 | 2028-07-03 | 63.81 | 0.2881 | 2.011 | CLQ8 | 187493 | 63.81 | 25 |
| ISDA | HRB | 2 | 2028-07-05 | 63.81 | 0.2881 | 2.0164 | CLQ8 | 177951 | 63.81 | 25 |
| Index | WTI average | 3 | 2028-07-06 | 63.81 | 0.2881 | 2.0192 | CLQ8 | 168362 | 63.81 | 25 |
| Position | Long put | 4 | 2028-07-07 | 63.81 | 0.2881 | 2.0219 | CLQ8 | 158769 | 63.81 | 25 |
| Period | 2028-07-01 | 5 | 2028-07-10 | 63.81 | 0.2881 | 2.0301 | CLQ8 | 149239 | 63.81 | 25 |
| Quantity | 62000 | 6 | 2028-07-11 | 63.81 | 0.2881 | 2.0329 | CLQ8 | 139632 | 63.81 | 25 |
| Fixed price / strike | 58 | 7 | 2028-07-12 | 63.81 | 0.2881 | 2.0356 | CLQ8 | 130021 | 63.81 | 25 |
| Row on Periods | 25 | 8 | 2028-07-13 | 63.81 | 0.2881 | 2.0384 | CLQ8 | 120406 | 63.81 | 25 |
| Kind | Average option | 9 | 2028-07-14 | 63.81 | 0.2881 | 2.0411 | CLQ8 | 110786 | 63.81 | 25 |
|   |   | 10 | 2028-07-17 | 63.81 | 0.2881 | 2.0493 | CLQ8 | 101208 | 63.81 | 25 |
| Step 1. Forward |   | 11 | 2028-07-18 | 63.81 | 0.2881 | 2.0521 | CLQ8 | 91575.3 | 63.81 | 25 |
| Forward | 63.7785 | 12 | 2028-07-19 | 63.81 | 0.2881 | 2.0548 | CLQ8 | 81938.1 | 63.81 | 25 |
|   |   | 13 | 2028-07-20 | 63.81 | 0.2881 | 2.0575 | CLQ8 | 72296.5 | 63.81 | 25 |
| Step 2. Total standard deviation |   | 14 | 2028-07-21 | 63.72 | 0.2866 | 2.0603 | CLU8 | 62518.4 | 63.72 | 26 |
| Second moment / forward squared (oil) | 1.1834 | 15 | 2028-07-24 | 63.72 | 0.2866 | 2.0685 | CLU8 | 52935.9 | 63.72 | 26 |
| Listed volatility (gas) | n/a | 16 | 2028-07-25 | 63.72 | 0.2866 | 2.0712 | CLU8 | 43321 | 63.72 | 26 |
| Time (years) | 2.0877 | 17 | 2028-07-26 | 63.72 | 0.2866 | 2.074 | CLU8 | 33701.7 | 63.72 | 26 |
| Standard deviation | 0.4104 | 18 | 2028-07-27 | 63.72 | 0.2866 | 2.0767 | CLU8 | 24078 | 63.72 | 26 |
| Effective volatility | 0.284 | 19 | 2028-07-28 | 63.72 | 0.2866 | 2.0795 | CLU8 | 14450.1 | 63.72 | 26 |
|   |   | 20 | 2028-07-31 | 63.72 | 0.2866 | 2.0877 | CLU8 | 4819.95 | 63.72 | 26 |
| Step 3. Unit value |   | 21 |   |   | 0 | 0 |   | 0 | 0 |   |
| d1 | 0.4366 | 22 |   |   | 0 | 0 |   | 0 | 0 |   |
| d2 | 0.0263 | 23 |   |   | 0 | 0 |   | 0 | 0 |   |
| Unit value | 7.2696 | 99 |   |   | 0 |   |   |   | 0 |   |
| Step 4. Discount |   |   |   |   |   |   |   |   |   |   |
| Payment Date | 2028-08-07 |   |   |   |   |   |   |   |   |   |
| Zero rate | 0.0322 |   |   |   |   |   |   |   |   |   |
| Discount factor | 0.9344 |   |   |   |   |   |   |   |   |   |
| Step 5. Value |   |   |   |   |   |   |   |   |   |   |
| Quantity x unit value x discount factor | 421133 |   |   |   |   |   |   |   |   |   |
| Legs sheet | 421133 |   |   |   |   |   |   |   |   |   |
| Difference | 0 |   |   |   |   |   |   |   |   |   |
| StratumRM FV-210 | 197706 |   |   |   |   |   |   |   |   |   |
| Cause of Stratum difference | 2 Averaging start. 3 Contract roll. 5 Payment Date. |   |   |   |   |   |   |   |   |   |

**Sheet: Statements**

| Counterparty statements compared |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| USD, sign reversed to the Company side. Supporting evidence only (TR-07 6.4). Bank marks exclude credit, so they are compared with risk-free values. |   |   |   |   |   |   |   |   |   |   |
| Cordillera's statement is dated June 29. Column H revalues its deals on an estimated June 29 curve: actual June 29 settlements for the first three contracts, with the one-day change fading at the same rate beyond them. |   |   |   |   |   |   |   |   |   |   |
| Deal | ISDA | Counterparty ref | Type | Statement date | Statement mark | Independent value, June 30 | Independent value on statement date / basis | Mark less independent | Mark less Stratum | Note |
| WM-25-0117 | LKB | LB-70687-C | Swap | 2026-06-30 | -444522 | -470045 | -470045 | 25522.8 | 180983 |   |
| WM-25-0119 | CNB | CMDTY9037500 | Swap | 2026-06-29 | 985726 | 683067 | 980027 | 5698.78 | 517110 | June 29 mark. Oil rose about \$1.60 and gas \$0.07 on June 30. |
| WM-25-0121 | CNB | CMDTY5893000 | Swap | 2026-06-29 | -988695 | -2,024,383.23 | -1,040,178.91 | 51484 | 1,235,453.05 | June 29 mark. Oil rose about \$1.60 and gas \$0.07 on June 30. |
| WM-25-0124 | HRE | HR45013/US | Swap | 2026-06-30 | -35108.1 | -2995.57 | -2995.57 | -32112.6 | 254685 |   |
| WM-25-0126 | HRE | HR28158/US | Swap | 2026-06-30 | -204835 | -195923 | -195923 | -8911.75 | 98298.5 |   |
| WM-25-0128 | LKB | LB-34398-C | Collar | 2026-06-30 | 75654.9 | 69580.4 | 69580.4 | 6074.55 | 4047.94 |   |
| WM-25-0130 | CNB | CMDTY9868900 | Collar | 2026-06-29 | -1,358,268.68 | -1,794,618.14 | -1,353,588.87 | -4679.81 | 157624 | June 29 mark. Oil rose about \$1.60 and gas \$0.07 on June 30. |
| WM-25-0133 | UPB | UPB-SW-10843 | Three-way collar | 2026-06-30 | -2,237,756.75 | -2,219,839.75 | -2,219,839.75 | -17917 | -897895 |   |
| WM-25-0135 | OGC | OGC.54345.1 | Basis swap | 2026-06-30 | 124737 | 125321 | 125321 | -584.153 | -652.9 |   |
| WM-26-0002 | LKB | LB-75900-C | Collar | 2026-06-30 | -1,249,867.36 | -1,294,978.54 | -1,294,978.54 | 45111.2 | -119394 |   |
| WM-26-0003 | UPB | UPB-SW-70780 | Swap | 2026-06-30 | 400153 | 436212 | 436212 | -36059.3 | -36428.8 |   |
| WM-26-0004 | LKB | LB-89259-C | Swap | 2026-06-30 | 732120 | 687010 | 687010 | 45109.6 | 154864 |   |
| WM-26-0005 | HRE | HR20592/US | Basis swap | 2026-06-30 | 608339 | 610978 | 610978 | -2639.48 | -3025.18 |   |
| WM-26-0006 | HRE | HR53781/US | Collar | 2026-06-30 | -1,279,055.79 | -1,263,517.14 | -1,263,517.14 | -15538.7 | -156693 |   |
| WM-26-0007 | OGC | OGC.82649.1 | Three-way collar | 2026-06-30 | -2,704,931.59 | -2,739,899.56 | -2,739,899.56 | 34968 | -2,050,626.59 |   |
| WM-26-0009 | OGC | OGC.90825.1 | Extendible swap | 2026-06-30 | -1,851,817.91 | -7,853,837.79 | -1,847,733.91 | -4084 | 211316 | Ostrander's mark leaves out the extension. Compared with the swap to December 2026 only. The extension has no outside mark. |
| WM-26-0010 | CNB | CMDTY1536000 | Put | 2026-06-29 | 5,389,565.47 | 5,141,615.09 | 5,312,892.47 | 76673 | 2,853,920.47 | June 29 mark. Oil rose about \$1.60 and gas \$0.07 on June 30. |
| WM-26-0011 | OGC | OGC.59678.1 | Collar | 2026-06-30 | 373362 | 381583 | 381583 | -8220.67 | -8469.75 |   |
| WM-26-0012 | UPB | UPB-SW-32205 | Extendible swap | 2026-06-30 | -6,767,284.97 | -6,703,661.01 | -6,703,661.01 | -63624 | -2,659,631.97 | Mark includes the extension. It supports one option on the whole strip at listed volatility. |
| WM-26-0014 | HRB | NYB-69247-26 | Three-way collar | 2026-06-30 | -45298.4 | -28629.4 | -28629.4 | -16669 | 51912.6 |   |
| WM-26-0015 | HRB | NYB-65389-26 | Three-way collar | 2026-06-30 | -2,747,910.69 | -2,745,053.84 | -2,745,053.84 | -2856.85 | -2,124,650.69 |   |
| WM-26-0016 | HRB | NYB-30598-26 | Basis swap | 2026-06-30 | -122588 | -119218 | -119218 | -3369.86 | -3365.22 |   |
| WM-26-0017 | OGC | OGC.32076.1 | Collar | 2026-06-30 | -473319 | -477708 | -477708 | 4388.28 | -30312.5 |   |
| WM-26-0018 | UPB | UPB-SW-41196 | Collar | 2026-06-30 | 141800 | 154830 | 154830 | -13029.9 | -13168.2 |   |
| WM-26-0019 | UPB | UPB-SW-16728 | Put | 2026-06-30 | 4,079,791.19 | 4,048,644.99 | 4,048,644.99 | 31146.2 | 2,022,382.19 |   |
| WM-26-0020 | HRB | NYB-24542-26 | Swap | 2026-06-30 | -159266 | -157547 | -157547 | -1718.34 | 99533.3 |   |
| WM-26-0022 | OGC | OGC.27357.1 | Swap | 2026-06-30 | -958757 | -935359 | -935359 | -23397.8 | -22796.6 |   |
| WM-26-0023 | OGC | OGC.76357.1 | Bullet swap | 2026-06-30 | 22231.2 | 23249.2 | 23249.2 | -1018.09 | -1012.85 |   |
| WM-26-0024 | LKB | LB-87388-C | Basis swap | 2026-06-30 | 81219 | 82744.7 | 82744.7 | -1525.68 | -1621.03 |   |
| WM-26-0025 | UPB | UPB-SW-18300 | Collar | 2026-06-30 | 3471.06 | 6133.15 | 6133.15 | -2662.09 | 32346.1 |   |
| WM-26-0027 | CNB | CMDTY6028700 | Swap | 2026-06-29 | 570806 | 358664 | 517256 | 53549.6 | 229226 | June 29 mark. Oil rose about \$1.60 and gas \$0.07 on June 30. |
| WM-26-0029 | HRE | HR23326/US | Put | 2026-06-30 | 6,748,697.69 | 6,747,741.64 | 6,747,741.64 | 956.047 | 3,319,681.69 |   |
| Total |   |   |   |   | -3,291,608.10 | -11,469,838.90 | -3,411,671.19 | 120063 | 3,293,639.90 |   |
| Largest single gap |   |   |   |   |   |   |   | 76673 | 3,319,681.69 |   |
| Sum of absolute gaps |   |   |   |   |   |   |   | 641301 | 19,553,128.20 |   |

**Sheet: Q1 2026**

| March 31, 2026 revalued |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The same model on the March 31 market data, compared with the amount booked (JE 2026-03-0418). USD, Company side. |   |   |   |   |   |   |   |
| Leg detail is on Q1 legs. FV-215 for March 31 is not in the folder; its split is re-created and its credit total matches the booked \$107,397. |   |   |   |   |   |   |   |
| 1. Result |   |   |   |   |   |   |   |
|   | Booked | Supported | Difference | Over \$2.0 million? |   |   |   |
| Risk-free value | 20913640 | 25,225,614.25 | 4,311,974.25 |   |   |   |   |
| Credit adjustment | 107397 | 76109.7 | -31287.3 |   |   |   |   |
| Fair value | 21021037 | 25,301,723.92 | 4,280,686.92 | Yes - material |   |   |   |
| Current derivative assets | 15,920,296.30 | 17,544,993.85 | 1,624,697.55 | No |   |   |   |
| Non-current derivative assets | 11,625,020.68 | 14,362,814.86 | 2,737,794.17 | Yes - material |   |   |   |
| Current derivative liabilities | -548038 | -883407 | -335369 | No |   |   |   |
| Non-current derivative liabilities | -5,976,251.66 | -5,722,677.91 | 253574 | No |   |   |   |
| Difference as a share of gross value (limit 1.0%) |   |   | 0.03 |   |   |   |   |
| 2. Supported value by agreement |   |   |   |   |   |   |   |
| Agreement | Risk-free | Credit | Fair value | Current | Non-current | Booked current (re-created) | Booked non-current (re-created) |
| ISDA-01 Larkmoor Bank, N.A. | 9,397,502.88 | -66818.2 | 9,330,684.69 | 5,389,129.59 | 3,941,555.10 | 5,190,012.68 | 3,887,443.37 |
| ISDA-02 Cordillera National Bank | 11,546,925.05 | -101378 | 11,445,547.13 | 5,558,012.81 | 5,887,534.32 | 5,284,706.38 | 5,875,494.07 |
| ISDA-03 Hollis &amp; Rhine Energy Trading LLC | 5,720,648.53 | -44246.2 | 5,676,402.28 | 4,098,702.44 | 1,577,699.84 | 3,942,476.00 | 1,559,293.10 |
| ISDA-04 Hollis &amp; Rhine Bank AG, New York Branch | -2,474,578.71 | 168297 | -2,306,282.18 | -421122 | -1,885,160.06 | -435302 | -1,975,445.46 |
| ISDA-05 Ostrander Global Commodities, Inc. | -1,480,057.42 | 141689 | -1,338,368.84 | 2,499,149.01 | -3,837,517.86 | 1,938,402.75 | -5,560,099.30 |
| ISDA-06 Union Prairie Bank, N.A. | 2,515,173.93 | -21433.1 | 2,493,740.84 | -462285 | 2,956,025.60 | -548038 | 1,862,083.25 |
| Total | 25,225,614.25 | 76109.7 | 25,301,723.92 | 16,661,586.98 | 8,640,136.94 | 15,372,258.01 | 5,648,769.03 |
| 3. Second quarter: change in recorded fair value (not the earnings charge) |   |   |   |   |   |   |   |
| Change in fair value from March 31 to June 30, before tax. To reach the earnings figure, include second-quarter settlements and deduct the premium paid on deal 0029, unless they were posted to the derivative accounts: the entry on FV by ISDA then already includes them. A charge is negative. |   |   |   |   |   |   |   |
| March 31 left as booked, June 30 at supported value | -31,975,131.58 | Second quarter absorbs the first-quarter error |   |   |   |   |   |
| March 31 corrected, June 30 at supported value | -36,255,818.50 | Each quarter stands on its own |   |   |   |   |   |
| Difference | 4,280,686.92 | First-quarter correction that would fall in the second quarter |   |   |   |   |   |
| Include: April to June settlements (estimate) | 3,255,960.00 | Reduces the charge. Oil and gas deals only; see Q2 settlements |   |   |   |   |   |
| Deduct: premium paid June 11 on deal 0029 | Not in folder | Adds to the charge. Amount from Treasury. The put is in the June 30 value at \$6.75 million before credit |   |   |   |   |   |
| 4. Why the March 31 check passed |   |   |   |   |   |   |   |
| The Check sheet took forward, volatility, time and discount factor from the FV-210 extract (its own note says so). It re-ran Stratum's arithmetic on Stratum's inputs, so it could only agree. Largest leg difference: \$26. |   |   |   |   |   |   |   |
| It valued the extensions as twelve calls because FV-210 lists them that way. It did not go back to the confirmations. |   |   |   |   |   |   |   |
| Checked against March 31 market data, the risk-free difference is 3.0% of gross value, three times the limit. Two deals (0009 and 0012) exceed \$300,000. |   |   |   |   |   |   |   |
| 5. Before 2026 |   |   |   |   |   |   |   |
| Causes 1 and 3 follow from standing rules that no release note shows as new, so they probably affected December 31, 2025 and earlier quarter-ends since go-live in August 2024. The folder has no curve for those dates, so no amount is given. |   |   |   |   |   |   |   |
| Indications for December 31, 2025, on the nine open deals traded by then: the oil curve on January 2, 2026 fell about \$0.27 a month near the front, against \$0.75 on March 31, so cause 3 should be well below its March 31 size of \$1.0 million. Cause 1 is \$93,000 for each \$0.10 between the January … |   |   |   |   |   |   |   |

**Sheet: Q2 settlements**

| Second-quarter settlements, estimated |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Not part of June 30 fair value (TR-07 2.1). USD, Company side, positive = receivable. For Calculation Periods April to June 2026 on the open deals. |   |   |   |   |   |   |   |   |   |   |
| Estimate from NYMEX settlements in the folder. Agree to Treasury's settlement statements before recording. Blue = read from NYMEX history, March 31 quotes or confirmation. |   |   |   |   |   |   |   |   |   |   |
| Month | WTI average | Pricing days | Gas final settlement | CIG basis, March 31 quote | Payment Date | Paid by June 30? |   |   |   |   |
| 2026-04-01 | 72.9476 | 21 | 2.614 | -0.4875 | 2026-05-07 | Yes |   |   |   |   |
| 2026-05-01 | 76.582 | 20 | 2.324 | -0.47 | 2026-06-05 | Yes |   |   |   |   |
| 2026-06-01 | 74.7633 | 21 | 1.959 | -0.4675 | 2026-07-08 | No |   |   |   |   |
| Oil and gas deals, by agreement | April | May | June: unpaid at June 30 | Quarter |   |   |   |   |   |   |
| LKB  Larkmoor Bank, N.A. | 69252 | -98022 | 369854 | 341084 |   |   |   |   |   |   |
| CNB  Cordillera National Bank | 485046 | 151249 | 774956 | 1,411,250.50 |   |   |   |   |   |   |
| HRE  Hollis &amp; Rhine Energy Trading LLC | 937200 | 1328040 | 1723200 | 3988440 |   |   |   |   |   |   |
| HRB  Hollis &amp; Rhine Bank AG, New York Branch | 0 | 0 | 0 | 0 |   |   |   |   |   |   |
| OGC  Ostrander Global Commodities, Inc. | -455712 | -921568 | -673596 | -2050876 |   |   |   |   |   |   |
| UPB  Union Prairie Bank, N.A. | -32856 | -259284 | -141798 | -433938 |   |   |   |   |   |   |
| Total, oil and gas | 1002930 | 200415 | 2052615 | 3,255,960.00 |   |   |   |   |   |   |
| Left out: basis swap 0135 (OGC), indication | 147000 | 130200 | 123000 | 400200 |   |   |   |   |   |   |
| Basis swap 0135 settles on the published CIG index, which is not in the folder. The indication uses the March 31 broker quotes; each cent of basis is worth \$36,400 for the quarter. All deals open at March 31 are still open, so no closed deal from that date is missing. |   |   |   |   |   |   |   |   |   |   |
| June to receive: agreements that owe us |   |   | 2868009 |   |   |   |   |   |   |   |
| June to pay: agreements we owe |   |   | -815394 |   |   |   |   |   |   |   |
| Record these two amounts separately, agreement by agreement (TR-07 5.1). They exclude basis swap 0135, which would reduce the amount payable to Ostrander. |   |   |   |   |   |   |   |   |   |   |
| Legs |   |   |   |   |   |   |   |   |   |   |
| Deal | ISDA | Index | Position | Period | Quantity | Fixed / strike | Floating price | Unit amount | Amount | Floating price from |
| WM-25-0117 | LKB | WTI average | Receive fixed | 2026-04-01 | 105000 | 70.85 | 72.9476 | -2.0976 | -220248 | Average of First Nearby daily settlements |
| WM-25-0119 | CNB | NG last day | Receive fixed | 2026-04-01 | 900000 | 3.685 | 2.614 | 1.071 | 963900 | Final settlement (flag FS) |
| WM-25-0121 | CNB | WTI average | Receive fixed | 2026-04-01 | 75000 | 67.4 | 72.9476 | -5.5476 | -416070 | Average of First Nearby daily settlements |
| WM-25-0124 | HRE | NG last day | Receive fixed | 2026-04-01 | 1200000 | 3.395 | 2.614 | 0.781 | 937200 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Long put | 2026-04-01 | 750000 | 3 | 2.614 | 0.386 | 289500 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Short call | 2026-04-01 | 750000 | 3.68 | 2.614 | 0 | 0 | Final settlement (flag FS) |
| WM-25-0130 | CNB | WTI average | Long put | 2026-04-01 | 90000 | 57.5 | 72.9476 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0130 | CNB | WTI average | Short call | 2026-04-01 | 90000 | 72.25 | 72.9476 | -0.6976 | -62784 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short put | 2026-04-01 | 60000 | 50 | 72.9476 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Long put | 2026-04-01 | 60000 | 60 | 72.9476 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short call | 2026-04-01 | 60000 | 72.4 | 72.9476 | -0.5476 | -32856 | Average of First Nearby daily settlements |
| WM-25-0135 | OGC | CIG basis | Receive fixed | 2026-04-01 | 1200000 | -0.365 | -0.4875 | 0.1225 | 147000 | March 31 broker quote, indication only |
| WM-26-0009 | OGC | WTI average | Receive fixed | 2026-04-01 | 120000 | 69.15 | 72.9476 | -3.7976 | -455712 | Average of First Nearby daily settlements |
| WM-25-0117 | LKB | WTI average | Receive fixed | 2026-05-01 | 108500 | 70.85 | 76.582 | -5.732 | -621922 | Average of First Nearby daily settlements |
| WM-25-0119 | CNB | NG last day | Receive fixed | 2026-05-01 | 930000 | 3.685 | 2.324 | 1.361 | 1265730 | Final settlement (flag FS) |
| WM-25-0121 | CNB | WTI average | Receive fixed | 2026-05-01 | 77500 | 67.4 | 76.582 | -9.182 | -711605 | Average of First Nearby daily settlements |
| WM-25-0124 | HRE | NG last day | Receive fixed | 2026-05-01 | 1240000 | 3.395 | 2.324 | 1.071 | 1328040 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Long put | 2026-05-01 | 775000 | 3 | 2.324 | 0.676 | 523900 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Short call | 2026-05-01 | 775000 | 3.68 | 2.324 | 0 | 0 | Final settlement (flag FS) |
| WM-25-0130 | CNB | WTI average | Long put | 2026-05-01 | 93000 | 57.5 | 76.582 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0130 | CNB | WTI average | Short call | 2026-05-01 | 93000 | 72.25 | 76.582 | -4.332 | -402876 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short put | 2026-05-01 | 62000 | 50 | 76.582 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Long put | 2026-05-01 | 62000 | 60 | 76.582 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short call | 2026-05-01 | 62000 | 72.4 | 76.582 | -4.182 | -259284 | Average of First Nearby daily settlements |
| WM-25-0135 | OGC | CIG basis | Receive fixed | 2026-05-01 | 1240000 | -0.365 | -0.47 | 0.105 | 130200 | March 31 broker quote, indication only |
| WM-26-0009 | OGC | WTI average | Receive fixed | 2026-05-01 | 124000 | 69.15 | 76.582 | -7.432 | -921568 | Average of First Nearby daily settlements |
| WM-25-0117 | LKB | WTI average | Receive fixed | 2026-06-01 | 105000 | 70.85 | 74.7633 | -3.9133 | -410896 | Average of First Nearby daily settlements |
| WM-25-0119 | CNB | NG last day | Receive fixed | 2026-06-01 | 900000 | 3.685 | 1.959 | 1.726 | 1553400 | Final settlement (flag FS) |
| WM-25-0121 | CNB | WTI average | Receive fixed | 2026-06-01 | 75000 | 67.4 | 74.7633 | -7.3633 | -552248 | Average of First Nearby daily settlements |
| WM-25-0124 | HRE | NG last day | Receive fixed | 2026-06-01 | 1200000 | 3.395 | 1.959 | 1.436 | 1723200 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Long put | 2026-06-01 | 750000 | 3 | 1.959 | 1.041 | 780750 | Final settlement (flag FS) |
| WM-25-0128 | LKB | NG last day | Short call | 2026-06-01 | 750000 | 3.68 | 1.959 | 0 | 0 | Final settlement (flag FS) |
| WM-25-0130 | CNB | WTI average | Long put | 2026-06-01 | 90000 | 57.5 | 74.7633 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0130 | CNB | WTI average | Short call | 2026-06-01 | 90000 | 72.25 | 74.7633 | -2.5133 | -226197 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short put | 2026-06-01 | 60000 | 50 | 74.7633 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Long put | 2026-06-01 | 60000 | 60 | 74.7633 | 0 | 0 | Average of First Nearby daily settlements |
| WM-25-0133 | UPB | WTI average | Short call | 2026-06-01 | 60000 | 72.4 | 74.7633 | -2.3633 | -141798 | Average of First Nearby daily settlements |
| WM-25-0135 | OGC | CIG basis | Receive fixed | 2026-06-01 | 1200000 | -0.365 | -0.4675 | 0.1025 | 123000 | March 31 broker quote, indication only |

… (1 more rows in the original file)

**Sheet: Assumptions**

| Assumptions, and what the answer moves if each is wrong |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| USD change in the supported June 30 value. Positive = smaller net liability. |   |   |   |   |   |   |
| # | Assumption | What was done and why | If wrong | Risk-free value | Fair value | Does it change the decision not to book Stratum? |
| 1 | Volatility for the extension options | Each contract's listed volatility is used unchanged up to the notice date, as TR-07 3.2 reads. Volatility usually rises as delivery nears, so a contract may move less than that before the notice date. | Use only the part of listed variance that the volatility curve assigns to the time before notice | 1,453,127.34 | 1,389,021.92 | No. But this is the largest judgement: \$875k is Ostrander (no outside mark) and \$578k Union Prairie. Union Prairie's mark supports the assumption used. |
| 2 | Correlation between oil contracts in an extension year | Contracts move together (correlation 1). | Correlation 0.95 | 372386 | 354532 | No |
| 3 | Level of extension volatility | Mid of listed settlements. | One volatility point higher | -585410 | -556976 | No |
| 4 | Correlation between the two contracts in one monthly average | Correlation 1. | Correlation 0.95 | -32053.4 | -32644.5 | No |
| 5 | All listed volatilities | June 30 settlements. | One point higher, all contracts and strikes | -601437 | -567405 | No |
| 6 | End date for gas options | Contract's last trading day, because that day's price settles the trade. The listed option expires one business day earlier. | Use option expiry | 8204.16 | 7992.24 | No. Too small to matter |
| 7 | July Rockies index | June 30 broker basis for July is used. The index is published around July 1, after the balance sheet date. | Index one cent higher than broker quote (July legs only) | -20074.3 | -20009.7 | No |
| 8 | Broker basis quotes | Mid of two quotes, not exchange prices. | One cent higher in every month | -316439 | -311067 | No |
| 9 | Company credit spread | 310 bp from Treasury, already adjusted for recovery, flat to three years. | 50 bp wider | 0 | 115654 | No |
| 10 | Counterparty credit spreads | Treasury's file. The Hollis &amp; Rhine LLC spread is its guarantor's. | 50 bp wider, all six | 0 | -89586 | No |
| 11 | Hollis &amp; Rhine set-off | None between the two entities, per Legal's register (checked February 2026). | A cross-affiliate netting agreement exists | 0 | -103773 | No on the total. Non-current assets and liabilities would each fall about \$2.6 million |
|   | March 31: the understatement of \$4.28 million becomes \$5.24 million under assumption 1, \$4.64 million under 2 and \$3.68 million under 3. It stays above \$2.0 million in each case. |   |   |   |   |   |
|   | March 31 balance sheet lines: the booked split is re-created, because the March 31 FV-215 is not in the folder. If the ledger split differs, the entry on FV by ISDA moves between lines by that difference. The net does not change. |   |   |   |   |   |
|   | No bid-offer adjustment is made: TR-07 calls for settlement prices and the mid of broker quotes. |   |   |   |   |   |
|   | The counterparty is assumed to extend whenever the extension is worth exercising on the notice date. Nothing in the folder says whether either intends to. |   |   |   |   |   |
|   | Extension value is spread over the twelve months by discounted volume (TR-07 5.3). For deal 0009 that puts January to June 2027 in current and July to December 2027 in non-current. |   |   |   |   |   |
|   | Price rounding to four decimals in the confirmations is ignored in forward values. Effect under \$1,000. |   |   |   |   |   |

**Sheet: Checks**

| Controls on this workbook |   |   |   |   |   |
|---|---|---|---|---|---|
| Live where a formula is shown. |   |   |   |   |   |
| # | Check | Value | Expected | Difference | Result |
| 1 | Deals valued = signed confirmations | 32 | 32 | 0 | OK |
| 2 | Legs valued = FV-210 legs | 507 | 507 | 0 | OK |
| 3 | Legs whose quantity, strike and counterparty match FV-210 | 507 | 507 | 0 | OK |
| 4 | Deals whose terms match DL-100 | 32 | 32 | 0 | OK |
| 5 | FV-210 risk-free value: sum of legs against report total | -11345537 | -11345538 | 1 | OK |
| 6 | StratumRM re-created: largest error on any of 507 legs, USD | 0.5 | 0 | 0.5 | OK |
| 7 | StratumRM credit adjustment re-created against FV-215 | 255797 | 255797 | -0.0224 | OK |
| 8 | March 31 StratumRM re-created: largest error on any of 465 legs, USD | 0.4991 | 0 | 0.4991 | OK |
| 9 | March 31 credit adjustment re-created against amount booked | 107397 | 107397 | 0.4772 | OK |
| 10 | Workbook risk-free value against Python model | -11,469,838.90 | -11,469,838.90 | 0 | OK |
| 11 | Workbook fair value against Python model | -10,954,094.58 | -10,954,094.58 | 0 | OK |
| 12 | Causes add to the risk-free difference | -124302 | -124302 | 0 | OK |
| 13 | Causes add to the fair value difference | 135645 | 135645 | 0 | OK |
| 14 | Credit by leg = credit by agreement and Calculation Period (TR-07 4.3) | 515744 | 515744 | 0 | OK |
| 15 | Current + non-current = total fair value | -10,954,094.58 | -10,954,094.58 | 0 | OK |
| 16 | Balance sheet lines add to total fair value | -10,954,094.58 | -10,954,094.58 | 0 | OK |
| 17 | Entry A = entries B + C (FV by ISDA, section 3) | -31,975,131.58 | -31,975,131.58 | 0 | OK |
| 18 | March 31 lines re-created against amount booked (rounding only) | 21,021,027.04 | 21021037 | -9.9631 | OK |
| 19 | Second-quarter settlements: sheet against Python model | 3,656,160.00 | 3,656,160.00 | 0 | OK |
| 20 | Extension legs add to the Extension sheet | -13,157,090.90 | -13,157,090.90 | 0 | OK |
| 21 | Unit value of leg 0007-0190 against a 1,000,000-path simulation | 2.4053 | 2.4109 | -0.0055 | OK |
| 22 | Unit value of leg 0015-0340 against a 1,000,000-path simulation | 7.2632 | 7.2696 | -0.0064 | OK |
| 23 | Unit value of leg 0017-0386 against a 1,000,000-path simulation | 7.0893 | 7.082 | 0.0073 | OK |
| 24 | Unit value of leg 0029-0507 against a 1,000,000-path simulation | 8.9141 | 8.9154 | -0.0013 | OK |
| 25 | Extension unit value, deal WM-26-0009, against numerical integration | 4.2615 | 4.2617 | -0.0002 | OK |
| 26 | Extension unit value, deal WM-26-0012, against numerical integration | 6.9624 | 6.9624 | -0.0001 | OK |
|   | All checks |   |   |   | ALL OK |

**Sheet: Trade terms**

| Terms read from the signed confirmations, compared with the Stratum deal list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Volumes are per day. "Match" means counterparty, trade date, type, dates, volume, price, strikes and extension terms all agree with DL-100. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deal | ISDA | Counterparty ref | Trade date | Type | Index | Start | End | Volume per day | Unit | Fixed price | Sold put | Put | Call | Ext start | Ext end |
| WM-25-0117 | LKB | LB-70687-C | 2025-09-18 | Swap | WTI average | 2026-01-01 | 2026-12-31 | 3,500 (Jan-26 to Jun-26); 3,000 (Jul-26 to Sep-26); 2,750 (Oct-26 to Dec-26) | bbl | 70.85 |   |   |   |   |   |
| WM-25-0119 | CNB | CMDTY9037500 | 2025-09-30 | Swap | NG last day | 2026-01-01 | 2027-03-31 | 30,000 | MMBtu | 3.685 |   |   |   |   |   |
| WM-25-0121 | CNB | CMDTY5893000 | 2025-10-07 | Swap | WTI average | 2026-01-01 | 2027-06-30 | 2,500 | bbl | 67.4 |   |   |   |   |   |
| WM-25-0124 | HRE | HR45013/US | 2025-10-22 | Swap | NG last day | 2026-04-01 | 2026-12-31 | 40,000 | MMBtu | 3.395 |   |   |   |   |   |
| WM-25-0126 | HRE | HR28158/US | 2025-10-30 | Swap | WTI average | 2026-07-01 | 2026-12-31 | 2,000 | bbl | 71.15 |   |   |   |   |   |
| WM-25-0128 | LKB | LB-34398-C | 2025-11-06 | Collar | NG last day | 2026-04-01 | 2026-10-31 | 25,000 | MMBtu |   |   | 3 | 3.68 |   |   |
| WM-25-0130 | CNB | CMDTY9868900 | 2025-11-13 | Collar | WTI average | 2026-01-01 | 2026-12-31 | 3,000 | bbl |   |   | 57.5 | 72.25 |   |   |
| WM-25-0133 | UPB | UPB-SW-10843 | 2025-12-04 | Three-way collar | WTI average | 2026-01-01 | 2027-06-30 | 2,000 | bbl |   | 50 | 60 | 72.4 |   |   |
| WM-25-0135 | OGC | OGC.54345.1 | 2025-12-11 | Basis swap | CIG basis | 2026-04-01 | 2026-12-31 | 40,000 | MMBtu | -0.365 |   |   |   |   |   |
| WM-26-0002 | LKB | LB-75900-C | 2026-01-14 | Collar | WTI average | 2027-01-01 | 2027-12-31 | 3,000 | bbl |   |   | 57.5 | 71.1 |   |   |
| WM-26-0003 | UPB | UPB-SW-70780 | 2026-01-15 | Swap | NG last day | 2027-01-01 | 2027-12-31 | 30,000 (Jan-27 to Mar-27); 27,500 (Apr-27 to Jun-27); 25,000 (Jul-27 to Dec-27) | MMBtu | 3.81 |   |   |   |   |   |
| WM-26-0004 | LKB | LB-89259-C | 2026-01-21 | Swap | WTI average | 2027-01-01 | 2027-12-31 | 3,000 (Jan-27 to Mar-27); 2,750 (Apr-27 to Jun-27); 2,500 (Jul-27 to Sep-27); 2,250 (Oct-27 to Dec-27) | bbl | 67.35 |   |   |   |   |   |
| WM-26-0005 | HRE | HR20592/US | 2026-01-28 | Basis swap | CIG basis | 2027-01-01 | 2027-12-31 | 30,000 | MMBtu | -0.31 |   |   |   |   |   |
| WM-26-0006 | HRE | HR53781/US | 2026-02-03 | Collar | WTI average | 2027-01-01 | 2027-12-31 | 2,500 | bbl |   |   | 58 | 70.25 |   |   |
| WM-26-0007 | OGC | OGC.82649.1 | 2026-02-05 | Three-way collar | WTI average | 2027-01-01 | 2027-12-31 | 3,000 | bbl |   | 50 | 60 | 72.8 |   |   |
| WM-26-0009 | OGC | OGC.90825.1 | 2026-02-12 | Extendible swap | WTI average | 2026-04-01 | 2026-12-31 | 4,000 | bbl | 69.15 |   |   |   | 2027-01-01 | 2027-12-31 |
| WM-26-0010 | CNB | CMDTY1536000 | 2026-02-18 | Put | WTI average | 2027-01-01 | 2027-12-31 | 2,500 | bbl |   |   | 62.5 |   |   |   |
| WM-26-0011 | OGC | OGC.59678.1 | 2026-02-24 | Collar | NG last day | 2026-11-01 | 2027-03-31 | 30,000 | MMBtu |   |   | 3.5 | 5.4 |   |   |
| WM-26-0012 | UPB | UPB-SW-32205 | 2026-02-26 | Extendible swap | WTI average | 2027-01-01 | 2027-12-31 | 3,000 | bbl | 66.9 |   |   |   | 2028-01-01 | 2028-12-31 |
| WM-26-0014 | HRB | NYB-69247-26 | 2026-03-05 | Three-way collar | NG last day | 2026-07-01 | 2027-06-30 | 25,000 | MMBtu |   | 2.5 | 3.25 | 4.55 |   |   |
| WM-26-0015 | HRB | NYB-65389-26 | 2026-03-11 | Three-way collar | WTI average | 2028-01-01 | 2028-12-31 | 2,000 | bbl |   | 48 | 58 | 71 |   |   |
| WM-26-0016 | HRB | NYB-30598-26 | 2026-03-17 | Basis swap | NWPL basis | 2026-07-01 | 2027-03-31 | 25,000 | MMBtu | -0.2125 |   |   |   |   |   |
| WM-26-0017 | OGC | OGC.32076.1 | 2026-03-19 | Collar | WTI average | 2028-01-01 | 2028-12-31 | 2,000 | bbl |   |   | 55 | 70 |   |   |
| WM-26-0018 | UPB | UPB-SW-41196 | 2026-03-24 | Collar | NG last day | 2027-01-01 | 2027-12-31 | 20,000 | MMBtu |   |   | 3.4 | 4.65 |   |   |
| WM-26-0019 | UPB | UPB-SW-16728 | 2026-03-26 | Put | WTI average | 2028-01-01 | 2028-12-31 | 1,500 | bbl |   |   | 60 |   |   |   |
| WM-26-0020 | HRB | NYB-24542-26 | 2026-04-15 | Swap | WTI average | 2026-07-01 | 2027-03-31 | 1,500 | bbl | 70.2 |   |   |   |   |   |
| WM-26-0022 | OGC | OGC.27357.1 | 2026-04-29 | Swap | NG last day | 2028-01-01 | 2028-12-31 | 20,000 | MMBtu | 3.765 |   |   |   |   |   |
| WM-26-0023 | OGC | OGC.76357.1 | 2026-05-06 | Bullet swap | WTI last day | 2026-08-01 | 2027-01-31 | 1,000 | bbl | 72.1 |   |   |   |   |   |
| WM-26-0024 | LKB | LB-87388-C | 2026-05-12 | Basis swap | NWPL basis | 2027-01-01 | 2027-12-31 | 20,000 | MMBtu | -0.235 |   |   |   |   |   |
| WM-26-0025 | UPB | UPB-SW-18300 | 2026-05-13 | Collar | WTI average | 2027-01-01 | 2027-09-30 | 1,500 | bbl |   |   | 60 | 73.5 |   |   |
| WM-26-0027 | CNB | CMDTY6028700 | 2026-05-20 | Swap | WTI average | 2028-01-01 | 2028-12-31 | 1,500 | bbl | 64.6 |   |   |   |   |   |
| WM-26-0029 | HRE | HR23326/US | 2026-06-09 | Put | WTI average | 2028-01-01 | 2028-12-31 | 2,500 | bbl |   |   | 60 |   |   |   |

… (more columns in the original file)

… (8 more sheets in the original file: Periods, Fixings, Extension, Steps, Credit, Q1 legs, Market, Vols)

## model/build\_workbook.py

[Open the file](output/model/build_workbook.py) · Python code, 86 KB

```
"""
Builds Q2_2026_FV_Verification.xlsx from fv_model.py. Every leg value in the workbook is a live Excel
formula back to the market data sheets; the Python result is used only to check the workbook, and for the
sensitivities, the credit effect of each cause and the March 31 comparison.

Usage:  python build_workbook.py <inputs_dir> <output.xlsx>
        Then open and save once in Excel (or LibreOffice) so that formula results are stored.
"""
import re
import subprocess
import sys

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation

import fv_model as fm
from fv_model import ISDA, OWN, STRATUM_GROUP, CAUSES

INP, OUT = sys.argv[1], sys.argv[2]
Q2, Q1 = pd.Timestamp('2026-06-30'), pd.Timestamp('2026-03-31')
R2, R1 = fm.run(Q2, INP), fm.run(Q1, INP)
L, M, D = R2['L'], R2['M'], R2['deals']
CP = list(ISDA)

# ------------------------------------------------------------------ Stratum report, matched on deal / position / month
S = pd.read_excel(f'{INP}/StratumRM_FV210_20260630.xlsx', sheet_name='FV-210 Legs')
S.columns = ['deal', 'leg', 'cp_s', 'com', 'idx_s', 'model', 'pos', 'per', 'q_s', 'k_s', 'f_s', 'u_s', 'df_s', 'fv_s']
S['order'] = range(len(S))
L = L.merge(S, on=['deal', 'pos', 'per'], how='outer', indicator=True, validate='1:1').sort_values('order').reset_index(drop=True)
assert (L._merge == 'both').all() and len(L) == 507
assert (L.q == L.q_s).all() and (L.k == L.k_s).all() and (L.cp == L.cp_s).all()
assert (L.v_str - L.fv_s).abs().max() < 1.0
C1 = pd.read_excel(f'{INP}/FV_Verification_2026Q1.xlsx', sheet_name='Check', header=4).iloc[:, :14]
C1.columns = ['deal', 'cp_s', 'pos', 'per', 'q_s', 'k_s', 'f_s', 'vol_s', 'T_s', 'df_s', 'd1', 'd2', 'u_s', 'fv_s']
L1 = C1.merge(R1['L'], on=['deal', 'pos', 'per'], how='outer', indicator=True, validate='1:1', sort=False)
assert (L1._merge == 'both').all() and (L1.q == L1.q_s).all() and (L1.k == L1.k_s).all()
assert (L1.v_str - L1.fv_s).abs().max() < 1.0
L1 = L1.sort_values(['deal', 'pos', 'per'], key=lambda s: s.map({'Receive fixed': 0, 'Short put': 1, 'Long put': 2}).fillna(3)
                    if s.name == 'pos' else s).reset_index(drop=True)
FV215 = pd.read_excel(f'{INP}/StratumRM_FV210_20260630.xlsx', sheet_name='FV-215 Credit')


def credit_steps(M, L):
    """Credit effect of each cause, in the order shown on Causes, with Stratum's grouping, then the grouping itself."""
    e = L.pos.str.contains('extension')
    step = {'x_expired': L.x_expired, 'avg_opt': L.x_average.where(~e, 0.), 'avg_ext': L.x_average.where(e, 0.),
            'x_roll': L.x_roll, 'x_ext': L.x_ext, 'x_pay': L.x_pay}
    cum = L.v_str.copy(); out = {}; prev = fm.credit(M, L.assign(c=cum), 'c', 'stratum')[0].sum()
    for c in step:
        cum = cum + step[c]
        now = fm.credit(M, L.assign(c=cum), 'c', 'stratum')[0].sum(); out[c] = now - prev; prev = now
    out['group'] = L.cr.sum() - prev
    return out


CR2, CR1 = credit_steps(M, L), credit_steps(R1['M'], L1)


def ext_first(M, L):
    """Fair value effect of fixing the extension before anything else (cause 2b is then nil)."""
    e = L.pos.str.contains('extension'); c = L.v_str.where(~e, L.q * L.df_end * L.u)
    return (c - L.v_str).sum() + (fm.credit(M, L.assign(c=c), 'c', 'stratum')[0] - fm.credit(M, L, 'v_str', 'stratum')[0]).sum()


EXT_STR = {k: l[l.pos.str.contains('extension')].v_str.sum() / 1e6 for k, l in (('Q2', L), ('Q1', L1))}
EXT_SUP = {k: l[l.pos.str.contains('extension')].value.sum() / 1e6 for k, l in (('Q2', L), ('Q1', L1))}
EXT_1ST = ext_first(M, L) / 1e6
ST = fm.settlements(D, INP, '2026-04-01', '2026-06-01', R1['M'])

# ------------------------------------------------------------------ styles
F = 'Arial'
NAVY, GREY, PALE, AMB, GRN, YEL = '1F3864', 'D9D9D9', 'EEF2F8', 'FCE4D6', 'E2EFDA', 'FFF2CC'
fill = lambda c: PatternFill('solid', fgColor=c)
thin = Side(style='thin', color='BFBFBF')
wb = Workbook(); wb.remove(wb.active)
USD, USD2, PX, VOL, DFF, DT, MON = '#,##0;(#,##0);"-"', '#,##0.00;(#,##0.00)', '0.0000;-0.0000', '0.00%', '0.000000', 'mm/dd/yyyy', 'mmm-yy'


def sheet(name, title, sub, widths, tab=None):
    ws = wb.create_sheet(name)
    ws['A1'] = title; ws['A1'].font = Font(name=F, size=14, bold=True, color=NAVY)
    for i, s in enumerate([sub] if isinstance(sub, str) else sub):
        ws.cell(2 + i, 1, s).font = Font(name=F, size=9, italic=True, color='595959')
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[CL(i)].width = w
    ws.sheet_view.showGridLines = False
    ws.page_margins.left = ws.page_margins.right = 0.4; ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    if tab:
        ws.sheet_properties.tabColor = tab
    return ws


def put(ws, r, c, v, fmt=None, bold=False, color='000000', bg=None, wrap=False, al=None, size=10, box=False):
    x = ws.cell(r, c, v)
    x.font = Font(name=F, size=size, bold=bold, color=color)
    if fmt: x.number_format = fmt
    if bg: x.fill = fill(bg)
    txt_ = isinstance(v, str) and (not v.startswith('=') or v.startswith('=IF(ABS(') or 'OK' in v)
    x.alignment = Alignment(wrap_text=wrap, vertical='top' if wrap else 'center', horizontal=al or ('left' if txt_ and c > 1 else None),
                            indent=1 if txt_ and c > 1 and al is None else 0)
    if box: x.border = Border(top=thin, bottom=thin, left=thin, right=thin)
    return x


def head(ws, r, labels, c0=1, h=None, bg=NAVY):
    for i, t in enumerate(labels):
        put(ws, r, c0 + i, t, bold=True, color='FFFFFF', bg=bg, wrap=True, al='center', size=9)
        ws.cell(r, c0 + i).alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
    if h: ws.row_dimensions[r].height = h


def para(ws, r, text, c1=1, c2=8, h=15, bold=False, bg=None, color='000000'):
    ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
    put(ws, r, c1, text, wrap=True, bold=bold, bg=bg, color=color); ws.row_dimensions[r].height = h


BLUE = '0000FF'      # figures typed or read in; black = formula

# ================================================================== Market
ws = sheet('Market', 'Market data at June 30, 2026', 'Copied unchanged from MktData_20260630.xlsx; final settlement from '
           'NYMEX_Settlements_2026H1.csv (flag FS). Blue = input.',
           [10, 9, 12, 9, 3, 10, 9, 12, 9, 3, 10, 10, 10, 3, 8, 10, 3, 40, 10, 3, 13, 3, 12, 13, 10], '7F7F7F')
put(ws, 3, 1, 'As-of date', bold=True); put(ws, 3, 3, Q2, DT, color=BLUE)
ASOF = 'Market!$C$3'
head(ws, 5, ['WTI contract', 'Code', 'Last trade date', 'Settle']); head(ws, 5, ['NG contract', 'Code', 'Last trade date', 'Settle'], 6)
head(ws, 5, ['Basis month', 'CIG', 'NWPL'], 11); head(ws, 5, ['OIS days', 'Zero rate'], 15)
head(ws, 5, ['Entity', 'Spread (bp)'], 18); head(ws, 5, ['NYMEX holidays'], 21); head(ws, 5, ['Expired contract', 'Final date', 'Final settle'], 23)
for c, c0 in (('WTI', 1), ('NG', 6)):
    for i, (m, r) in enumerate(M.fut[c].iterrows()):
        for j, (v, f) in enumerate(((m, MON), (r.Code, None), (r['Last trade date'], DT), (float(r.Settle), '0.000'))):
            put(ws, 6 + i, c0 + j, v, f, color=BLUE)
for i, (m, r) in enumerate(M.basis.iterrows()):
    for j, (v, f) in enumerate(((m, MON), (float(r['CIG Rockies']), PX), (float(r['NWPL Rockies']), PX))):
        put(ws, 6 + i, 11 + j, v, f, color=BLUE)
for i, (a, b) in enumerate(zip(M.od, M.oz)):
    put(ws, 6 + i, 15, int(a), color=BLUE); put(ws, 6 + i, 16, float(b), '0.00%', color=BLUE)
for i, (e, s) in enumerate(M.spread.items()):
    put(ws, 6 + i, 18, e, color=BLUE); put(ws, 6 + i, 19, s, '0', color=BLUE)
for i, h in enumerate(sorted(M.hol)):
    put(ws, 6 + i, 21, h, DT, color=BLUE)
fs, fd = M.final[('NG', pd.Timestamp('2026-07-01'))]
put(ws, 6, 23, 'NGN6', color=BLUE); put(ws, 6, 24, fd, DT, color=BLUE); put(ws, 6, 25, fs, '0.000', color=BLUE)
ws.freeze_panes = 'A6'
HOL = f'Market!$U$6:$U${5 + len(M.hol)}'
NF = len(M.fut['WTI']); LASTF = 5 + NF
SPR = {e: f'Market!$S${6 + i}' for i, e in enumerate(M.spread)}

# ================================================================== Vols
ws = sheet('Vols', 'Implied volatility at June 30, 2026', 'Copied unchanged from MktData_20260630.xlsx. Columns are strike / '
           'futures price. WTI left, natural gas right. Read linearly between ratios, flat outside them (TR-07 3.2).',
           [10, 12] + [8] * 9 + [3, 10, 12] + [8] * 9, '7F7F7F')
for c, c0 in (('WTI', 1), ('NG', 13)):
    put(ws, 4, c0, c, bold=True); head(ws, 5, ['Contract', 'Option expiry'], c0)
    for j, g in enumerate(M.grid[c]):
        put(ws, 5, c0 + 2 + j, g, '0%', bold=True, color='FFFFFF', bg=NAVY, al='center')
    for i, (m, r) in enumerate(M.vol[c].iterrows()):
        put(ws, 6 + i, c0, m, MON, color=BLUE); put(ws, 6 + i, c0 + 1, r['Option expiry'], DT, color=BLUE)
        for j, k in enumerate([x for x in r.index if str(x).endswith('%')]):
            put(ws, 6 + i, c0 + 2 + j, float(r[k]), VOL, color=BLUE)
ws.freeze_panes = 'A6'
assert list(M.fut['WTI'].index) == list(M.vol['WTI'].index) and list(M.fut['NG'].index) == list(M.vol['NG'].index)


def volf(c, ratio, ix):
    """Excel text: linear interpolation in strike / futures, flat outside."""
    a, b = ('C', 'K') if c == 'WTI' else ('O', 'W')
    g = f'Vols!${a}$5:${b}$5'; t = f'Vols!${a}$6:${b}${LASTF}'
    x = f'MEDIAN({M.grid[c][0]},{ratio},{M.grid[c][-1]})'; j = f'MIN(8,MATCH({x},{g},1))'
    return (f'=INDEX({t},{ix},{j})+({x}-INDEX({g},{j}))*(INDEX({t},{ix},{j}+1)-INDEX({t},{ix},{j}))'
            f'/(INDEX({g},{j}+1)-INDEX({g},{j}))')


def zerof(d):
    o, p = 'Market!$O$6:$O$11', 'Market!$P$6:$P$11'; x = f'MEDIAN(30,{d},1095)'; j = f'MIN(5,MATCH({x},{o},1))'
    return f'=INDEX({p},{j})+({x}-INDEX({o},{j}))*(INDEX({p},{j}+1)-INDEX({p},{j}))/(INDEX({o},{j}+1)-INDEX({o},{j}))'


# ================================================================== Periods
PERS = list(pd.date_range('2026-07-01', '2028-12-01', freq='MS')); PR = {p: 6 + i for i, p in enumerate(PERS)}
ws = sheet('Periods', 'Calculation Periods: dates, discount factors and forwards',
           ['One row per month. All black cells are formulas on Market. Payment Date = fifth NYMEX business day after period end.',
            'WTI average: days before and after the First Nearby contract rolls, each at its own settlement price.'],
           [9, 11, 11, 7, 8, 9, 10, 7, 9, 10, 8, 7, 9, 8, 7, 9, 10, 8, 9, 8, 9, 11, 16, 9, 9, 10, 10, 12, 6, 6, 6], '7F7F7F')
heads = ['Period', 'Period end', 'Payment Date', 'Days to pay', 'Years to pay', 'Zero rate', 'Discount factor',
         'Days to period end', 'Zero rate (Stratum)', 'DF to period end (Stratum)', 'WTI contract 1', 'Pricing days 1', 'Price 1',
         'WTI contract 2', 'Pricing days 2', 'Price 2', 'WTI average forward', 'WTI delivery month', 'Price', 'NG contract', 'NG price',
         'NG fixing date', 'NG price source', 'CIG basis', 'NWPL basis', 'Stratum WTI forward', 'Stratum NG forward',
         'Current / Non-current', 'WTI row 1', 'WTI row 2', 'NG row']
head(ws, 5, heads, h=45)
A, Dt, LT = 'Market!$D$6:$D$' + str(LASTF), 'Market!$B$6:$B$' + str(LASTF), 'Market!$C$6:$C$' + str(LASTF)
for p, r in PR.items():
    f = {1: p, 2: f'=EOMONTH(A{r},0)', 3: f'=WORKDAY(B{r},5,{HOL})', 4: f'=C{r}-{ASOF}', 5: f'=D{r}/365', 6: zerof(f'D{r}'),
         7: f'=EXP(-F{r}*E{r})', 8: f'=B{r}-{ASOF}', 9: zerof(f'H{r}'), 10: f'=EXP(-I{r}*H{r}/365)',
         29: f'=IFERROR(MATCH(A{r}-1,{LT},1),0)+1', 30: f'=AC{r}+1',
         11: f'=INDEX({Dt},AC{r})', 12: f'=NETWORKDAYS(A{r},INDEX({LT},AC{r}),{HOL})', 13: f'=INDEX({A},AC{r})',
         14: f'=INDEX({Dt},AD{r})', 15: f'=NETWORKDAYS(INDEX({LT},AC{r})+1,B{r},{HOL})', 16: f'=INDEX({A},AD{r})',
         17: f'=(L{r}*M{r}+O{r}*P{r})/(L{r}+O{r})',
         26: f'=INDEX({A},MATCH(EDATE(A{r},1),Market!$A$6:$A${LASTF},0))', 27: f'=INDEX(Market!$I$6:$I${LASTF},MAX(1,AE{r}))',
         28: f'=IF(B{r}<=EDATE({ASOF},12),"Current","Non-current")',
         24: f'=INDEX(Market!$L$6:$L$35,MATCH(A{r},Market!$K$6:$K$35,0))', 25: f'=INDEX(Market!$M$6:$M$35,MATCH(A{r},Market!$K$6:$K$35,0))',
         31: f'=IFERROR(MATCH(A{r},Market!$F$6:$F${LASTF},0),0)'}
    if p == PERS[0]:
        f.update({18: 'n/a', 20: '=Market!W6', 21: '=Market!Y6', 22: '=Market!X6', 23: 'Final settlement'})
    else:
        f.update({18: f'=INDEX({Dt},MATCH(A{r},Market!$A$6:$A${LASTF},0))', 19: f'=INDEX({A},MATCH(A{r},Market!$A$6:$A${LASTF},0))',
                  20: f'=INDEX(Market!$G$6:$G${LASTF},AE{r})', 21: f'=INDEX(Market!$I$6:$I${LASTF},AE{r})',
                  22: f'=INDEX(Market!$H$6:$H${LASTF},AE{r})', 23: 'June 30 settlement'})
    fm_ = {1: MON, 2: DT, 3: DT, 5: '0.0000', 6: '0.000%', 7: DFF, 9: '0.000%', 10: DFF, 13: '0.00', 16: '0.00', 17: '0.0000', 19: '0.00',
           21: '0.000', 22: DT, 24: PX, 25: PX, 26: '0.00', 27: '0.000'}
    for c, v in f.items():
        put(ws, r, c, v, fm_.get(c), color=BLUE if c == 1 else '000000')
ws.freeze_panes = 'B6'

# ================================================================== Fixings
ws = sheet('Fixings', 'WTI Pricing Dates in each Calculation Period',
           ['Pricing Dates in order. The first "Days 1" dates use contract 1, the rest contract 2 (see Periods).',
            'Used in the two-moment calculation: for dates in order, the earlier date of each pair sets the shared variance.'],
           [9, 7, 7, 7] + [9.5] * 23, '7F7F7F')
head(ws, 5, ['Period', 'Days', 'Days 1', 'Days 2'] + list(range(1, 24)))
for p, r in PR.items():
    put(ws, r, 1, f'=Periods!A{r}', MON); put(ws, r, 2, f'=C{r}+D{r}'); put(ws, r, 3, f'=Periods!L{r}'); put(ws, r, 4, f'=Periods!O{r}')
    for j in range(23):
        put(ws, r, 5 + j, f'=IF({CL(5 + j)}$5<=$B{r},WORKDAY($A{r}-1,{CL(5 + j)}$5,{HOL}),0)', 'mm/dd/yy;;', size=9)
ws.freeze_panes = 'E6'


def sdf(r, v1, v2, f1, f2):
    """Excel text: total standard deviation of the monthly average (two contracts, correlation 1)."""
    h, t = 'Fixings!$E$5:$AA$5', f'(Fixings!$E${r}:$AA${r}-{ASOF})/365'
    n, n1, n2 = f'Fixings!$B${r}', f'Fixings!$C${r}', f'Fixings!$D${r}'
    a11 = f'SUMPRODUCT(({h}<={n1})*(2*({n1}-{h})+1)*EXP({v1}^2*{t}))'
    a12 = f'{n2}*SUMPRODUCT(({h}<={n1})*EXP({v1}*{v2}*{t}))'
    a22 = f'SUMPRODUCT(({h}>{n1})*({h}<={n})*(2*({n}-{h})+1)*EXP({v2}^2*{t}))'
    return f'=SQRT(LN(({f1}^2*{a11}+2*{f1}*{f2}*{a12}+{f2}^2*{a22})/({n1}*{f1}+{n2}*{f2})^2))'


def sd1f(r, v):
    h, t = 'Fixings!$E$5:$AA$5', f'(Fixings!$E${r}:$AA${r}-{ASOF})/365'; n = f'Fixings!$B${r}'
    return f'=SQRT(LN(SUMPRODUCT(({h}<={n})*(2*({n}-{h})+1)*EXP({v}^2*{t}))/{n}^2))'


def optf(f, k, sd, call, sign):
    d1 = f'(LN({f}/{k})/{sd}+{sd}/2)'
    return (f'={sign}({f}*NORMSDIST({d1})-{k}*NORMSDIST({d1}-{sd}))' if call else
            f'={sign}({k}*NORMSDIST({sd}-{d1})-{f}*NORMSDIST(-{d1}))')


# ================================================================== Extension
ws = sheet('Extension', 'Extension rights: one option on the whole extension swap',
           ['The counterparty decides once, on the notice date, for all twelve months together. Value = annuity x Black(average forward of the strip).',
            'Forward and weights are by discounted volume, so each month carries the same unit value (TR-07 5.3). Yellow cell = assumption you can change.'],
           [15, 14, 12, 11, 13, 10, 9, 10, 9, 11, 3, 8, 8, 9, 11, 9, 9, 9, 3] + [8.5] * 13, '7F7F7F')
EX = {}
dd = D.set_index('deal')
for b, (deal, cp) in enumerate((('WM-26-0009', 'OGC'), ('WM-26-0012', 'UPB'))):
    d = dd.loc[deal]; r0 = 5 + b * 32
    put(ws, r0, 1, f'{deal}   {ISDA[cp][1]}', bold=True, color=NAVY, size=12)
    for i, (t, v, f, col) in enumerate((('Extension price', d.ext_price, '0.00', BLUE), ('Barrels per day', d.ext_vol, '#,##0', BLUE),
                                        ('Notice date', d.ext_expiry, DT, BLUE), ('Years to notice', f'=(C{r0 + 3}-{ASOF})/365', '0.0000', '000000'),
                                        ('Correlation between contracts', 1.0, '0.00', BLUE))):
        put(ws, r0 + 1 + i, 1, t); put(ws, r0 + 1 + i, 3, v, f, color=col, bg=YEL if i == 4 else None)
    K, V, T, RHO = f'$C${r0 + 1}', f'$C${r0 + 2}', f'$C${r0 + 4}', f'$C${r0 + 5}'
    h = r0 + 7; head(ws, h, ['Month', 'Days', 'Barrels', 'Discount factor', 'Discounted barrels', 'WTI row 1', 'Days 1', 'WTI row 2', 'Days 2', 'Average forward'], h=30)
    ps = list(pd.date_range(d.ext_start, d.ext_end, freq='MS')); a, z = h + 1, h + 12
    for i, p in enumerate(ps):
        r, q = h + 1 + i, PR[p]
        for c, v, f in ((1, f'=Periods!A{q}', MON), (2, f'=DAY(Periods!B{q})', None), (3, f'=B{r}*{V}', '#,##0'), (4, f'=Periods!G{q}', DFF),
                        (5, f'=C{r}*D{r}', '#,##0.0'), (6, f'=Periods!AC{q}', None), (7, f'=Periods!L{q}', None), (8, f'=Periods!AD{q}', None),
                        (9, f'=Periods!O{q}', None), (10, f'=Periods!Q{q}', '0.0000')):
            put(ws, r, c, v, f)
    put(ws, z + 1, 1, 'Total', bold=True); put(ws, z + 1, 3, f'=SUM(C{a}:C{z})', '#,##0', bold=True); put(ws, z + 1, 5, f'=SUM(E{a}:E{z})', '#,##0.0', bold=True)
    head(ws, h, ['WTI row', 'Code', 'Price', 'Weight', 'Strike / futures', 'Volatility', 'Weight x price'], 12)
    head(ws, h, [f'{i + 1}' for i in range(13)], 20); put(ws, h - 1, 20, 'Second-moment matrix: (weight x price)i x (weight x price)j x exp(correlation x vol i x vol j x years)', size=9)
    z2 = h + 13
    for i in range(13):
        r = h + 1 + i
        put(ws, r, 12, f'=F{a}+{i}'); put(ws, r, 13, f'=INDEX({Dt},L{r})'); put(ws, r, 14, f'=INDEX({A},L{r})', '0.00')
        put(ws, r, 15, f'=(SUMPRODUCT(($F${a}:$F${z}=L{r})*$E${a}:$E${z}*$G${a}:$G${z}/($G${a}:$G${z}+$I${a}:$I${z}))+SUMPRODUCT(($H${a}:$H${z}=L{r})*$E${a}:$E${z}*$I${a}:$I${z}/($G${a}:$G${z}+$I${a}:$I${z})))/$E${z + 1}', '0.0000%')
        put(ws, r, 16, f'={K}/N{r}', '0.0000'); put(ws, r, 17, volf('WTI', f'P{r}', f'L{r}'), VOL); put(ws, r, 18, f'=O{r}*N{r}', '0.0000')
        for j in range(13):
            c = CL(20 + j)
            put(ws, r, 20 + j, f'=$R{r}*$R{h + 1 + j}*EXP({"1" if i == j else RHO}*$Q{r}*$Q{h + 1 + j}*{T})', '0.000', size=8)
    r = z + 3
    for t, v, f in (('Average forward', f'=SUM(R{a}:R{z2})', '0.0000'), ('Total standard deviation', f'=SQRT(LN(SUM(T{a}:AF{z2})/C{r}^2))', '0.000000'),
                    ('Effective volatility', f'=C{r + 1}/SQRT({T})', VOL), ('d1', f'=LN(C{r}/{K})/C{r + 1}+C{r + 1}/2', '0.0000'),
                    ('Unit value (short)', f'=-(C{r}*NORMSDIST(C{r + 3})-{K}*NORMSDIST(C{r + 3}-C{r + 1}))', '0.0000'),
                    ('Risk-free value, USD', f'=C{r + 4}*E{z + 1}', USD)):
        put(ws, r, 1, t, bold=t.startswith('Risk')); put(ws, r, 3, v, f, bold=t.startswith('Risk')); r += 1
    EX[deal] = dict(f=f'Extension!$C${z + 3}', sd=f'Extension!$C${z + 4}', T=f'Extension!{T}', u=f'Extension!$C${z + 7}', val=f'Extension!$C${z + 8}')

# ================================================================== Legs + Steps
G0 = 7; LR = {i: G0 + i for i in range(len(L))}; LZ = G0 + len(L) - 1
wl = sheet('Legs', 'All 507 legs: independent value beside StratumRM',
           ['Company side, assets positive. Blue = from signed confirmation or Stratum report; black = formula. Time is Act/365 to the last price fixing, '
            'or to the notice date for extensions. Effective volatility = total standard deviation / square root of time.',
            'Unit values and forwards are undiscounted. Stratum columns are FV-210 as reported. Cause columns follow the order on the Causes sheet and are built on the Steps sheet.'],
           [11, 12, 7, 12, 21, 9, 12, 9, 9, 6, 8, 7, 6, 8, 10, 8, 8, 8, 8, 8, 9.5, 9, 11, 8, 10, 10, 13, 9, 10, 10, 13, 13, 12, 12, 12, 12, 11, 9, 36, 8, 11, 13, 12, 11, 13, 12], '2E75B6')
ws = sheet('Steps', 'How each difference is measured', ['StratumRM is re-created first (u0). Then one Stratum assumption at a time is replaced, in order, and the change in unit value is '
           'multiplied by quantity and Stratum discount factor.',
           'u0 Stratum as run;  u1 expired gas contract at its final settlement;  u2 averaging starts in the Calculation Period;  u3 First Nearby contract on each Pricing Date;  '
           'u4 extension as one option (independent unit value).'],
           [11, 10, 10, 9, 9, 9, 10, 10, 13, 13, 9, 10, 10, 10, 10, 10, 9, 9, 9, 9, 10], '7F7F7F')
wst = ws
hl = ['Leg ID', 'Deal', 'ISDA', 'Index', 'Position', 'Period', 'Quantity', 'Fixed / strike', 'Contract 1', 'Days 1', 'Price 1', 'Contract 2', 'Days 2', 'Price 2',
      'Forward', 'Strike / price 1', 'Volatility 1', 'Strike / price 2', 'Volatility 2', 'Time (years)', 'Total std deviation', 'Effective volatility', 'Payment Date', 'Years to payment',
      'Discount factor', 'Unit value', 'Independent risk-free value', 'Forward', 'Unit value', 'Discount factor', 'Stratum risk-free value', 'Difference (independent less Stratum)',
      '1 Expired gas contract', '2 Averaging start', '3 Contract roll', '4 Extension', '5 Payment Date', 'Rounding', 'Cause', 'Spread (bp)', 'Credit adjustment',
      'Independent fair value', 'Current / Non-current', 'Stratum credit adj (re-created)', 'Stratum fair value', 'Difference in fair value']
head(wl, 6, hl, h=54)
for c0, c1, t, col in ((1, 8, 'Trade (signed confirmation)', '44546A'), (9, 27, 'Independent valuation', NAVY), (28, 31, 'StratumRM FV-210', '7F6000'),
                       (32, 39, 'Risk-free difference by cause', '833C0B'), (40, 46, 'Fair value including credit', '375623')):
    wl.merge_cells(start_row=5, start_column=c0, end_row=5, end_column=c1); put(wl, 5, c0, t, bold=True, color='FFFFFF', bg=col, al='center')
    for c in range(c0, c1 + 1): wl.cell(6, c).fill = fill(col)
put(wl, 4, 1, 'Total', bold=True)
head(ws, 6, ['Leg ID', 'Stratum DF', 'Stratum forward', 'Strike / fwd', 'Volatility', 'Years to period end', 'Stratum std dev', 'u0 Stratum', 'u0 value, USD', 'FV-210 value, USD',
             'Re-creation error', 'Std dev, averaging in period', 'u1', 'u2', 'u3', 'u4', 'Ext: strike / price 1', 'Ext: vol 1', 'Ext: strike / price 2', 'Ext: vol 2', 'Ext: std dev'], h=45)
bi = {c: 8 + i for i, c in enumerate(CP)}        # rows of the ISDA table on 'FV by ISDA'
gi = {}
for i, g in enumerate(['Cordillera', 'Hollis & Rhine', 'Larkmoor', 'Ostrander', 'Union Prairie']):
    gi[g] = i
for i, x in L.iterrows():
    r, p = LR[i], PR[x.per]; swap = x.pos == 'Receive fixed'; ext = 'extension' in x.pos; call = 'call' in x.pos
    sign = '-' if x.pos.startswith('Short') else ''
    P = lambda c: f'=Periods!{c}{p}'
    v = {1: x.leg, 2: x.deal, 3: x.cp, 4: x['index'], 5: x.pos, 6: x.per, 7: float(x.q), 8: float(x.k), 23: P('C'), 24: P('E'), 25: P('G')}
    s = {1: f'=Legs!A{r}', 2: f'=Periods!J{p}', 6: f'=Periods!H{p}/365'}
    if x['index'] == 'WTI average':
        s[3] = P('Z')
        if ext:
            e = EX[x.deal]
            v.update({9: 'Strip', 15: '=' + e['f'], 20: '=' + e['T'], 21: '=' + e['sd'], 22: f'=U{r}/SQRT(T{r})', 26: '=' + e['u']})
            s.update({17: f'=Legs!H{r}/Periods!M{p}', 18: volf('WTI', f'Q{r}', f'Periods!AC{p}'), 19: f'=Legs!H{r}/Periods!P{p}', 20: volf('WTI', f'S{r}', f'Periods!AD{p}'),
                      21: sdf(p, f'R{r}', f'T{r}', f'Periods!M{p}', f'Periods!P{p}')})
        else:
            v.update({9: P('K'), 10: P('L'), 11: P('M'), 12: P('N'), 13: P('O'), 14: P('P'), 15: f'=(J{r}*K{r}+M{r}*N{r})/(J{r}+M{r})'})
            if not swap:
                v.update({16: f'=H{r}/K{r}', 17: volf('WTI', f'P{r}', f'Periods!AC{p}'), 18: f'=H{r}/N{r}', 19: volf('WTI', f'R{r}', f'Periods!AD{p}'),
                          20: f'=(MAX(Fixings!E{p}:AA{p})-{ASOF})/365', 21: sdf(p, f'Q{r}', f'S{r}', f'K{r}', f'N{r}')})
        if not swap:
            s.update({4: f'=Legs!H{r}/C{r}', 5: volf('WTI', f'D{r}', f'Periods!AC{p}'),
                      7: f'=SQRT(LN(2*(EXP(E{r}^2*F{r})-1-E{r}^2*F{r})/(E{r}^2*F{r})^2))', 12: sd1f(p, f'E{r}')})
    elif x['index'] == 'WTI last day':
        v.update({9: P('R'), 10: 1, 11: P('S'), 15: f'=K{r}'}); s[3] = P('S')
    elif 'basis' in x['index']:
        c = 'X' if 'CIG' in x['index'] else 'Y'
        v.update({9: x['index'], 10: 1, 11: P(c), 15: f'=K{r}'}); s[3] = P(c)
    else:
        v.update({9: P('T'), 10: 1, 11: P('U'), 15: f'=K{r}'}); s[3] = P('AA')
        if not swap:
            s.update({4: f'=Legs!H{r}/C{r}', 5: volf('NG', f'D{r}', f'MAX(1,Periods!AE{p})')})
            if x.per == PERS[0]:
                v.update({20: 0, 21: 0}); s[6] = f'=(Market!H6-{ASOF})/365'
            else:
                v.update({16: f'=H{r}/K{r}', 17: volf('NG', f'P{r}', f'Periods!AE{p}'), 20: f'=(Periods!V{p}-{ASOF})/365', 21: f'=Q{r}*SQRT(T{r})'}); s[6] = f'=T_{r}'.replace('T_', 'Legs!T')
            s[7] = f'=E{r}*SQRT(F{r})'
    if swap:
        v[26] = f'=H{r}-O{r}'; s[8] = f'=Legs!H{r}-C{r}'
    else:
        s[8] = optf(f'C{r}', f'Legs!H{r}', f'G{r}', call, sign)
        if not ext:
            zero_vol = x['index'] == 'NG last day' and x.per == PERS[0]
            v[22] = 0 if zero_vol else f'=U{r}/SQRT(T{r})'
            v[26] = (f'={sign}MAX(O{r}-H{r},0)' if call else f'={sign}MAX(H{r}-O{r},0)') if zero_vol else optf(f'O{r}', f'H{r}', f'U{r}', call, sign)
    s[13] = f'=Legs!Z{r}' if x['index'] == 'NG last day' else f'=H{r}'
    s[14] = optf(f'C{r}', f'Legs!H{r}', f'L{r}', call, sign) if (x['index'] == 'WTI average' and not swap) else f'=M{r}'
    s[15] = optf(f'Periods!Q{p}', f'Legs!H{r}', f'U{r}', True, '-') if ext else (f'=Legs!Z{r}' if x['index'] == 'WTI average' else f'=N{r}')
    s[16] = f'=Legs!Z{r}'
    s[9] = f'=Legs!G{r}*B{r}*H{r}'; s[10] = f'=Legs!AE{r}'; s[11] = f'=I{r}-J{r}'
    w = f'$G{r}*Steps!$B{r}'
    v.update({27: f'=G{r}*Y{r}*Z{r}', 28: float(x.f_s), 29: float(x.u_s), 30: float(x.df_s), 31: float(x.fv_s), 32: f'=AA{r}-AE{r}',
              33: f'={w}*(Steps!M{r}-Steps!H{r})', 34: f'={w}*(Steps!N{r}-Steps!M{r})', 35: f'={w}*(Steps!O{r}-Steps!N{r})', 36: f'={w}*(Steps!P{r}-Steps!O{r})',
              37: f'=G{r}*(Y{r}-Steps!B{r})*Z{r}', 38: f'=AF{r}-SUM(AG{r}:AK{r})',
              39: f'=IF(ABS(AF{r})<1,"None (under $1)",IF(ABS(AG{r})>=1,"1 Expired contract. ","")&IF(ABS(AH{r})>=1,"2 Averaging start. ","")&IF(ABS(AI{r})>=1,"3 Contract roll. ","")'
                  f'&IF(ABS(AJ{r})>=1,"4 Extension. ","")&IF(ABS(AK{r})>=1,"5 Payment Date. ","")&IF(ABS(AF{r})<1000,"Too small to matter.",""))',
              40: f"=INDEX('FV by ISDA'!$E$8:$E$13,MATCH(C{r},'FV by ISDA'!$B$8:$B$13,0))", 41: f'=AA{r}*(EXP(-AN{r}/10000*X{r})-1)', 42: f'=AA{r}+AO{r}', 43: P('AB'),
              44: f"=AE{r}*(EXP(-INDEX(Credit!$D$47:$D$52,MATCH(C{r},Credit!$B$47:$B$52,0))/10000*X{r})-1)", 45: f'=AE{r}+AR{r}', 46: f'=AP{r}-AS{r}'})
    fmts = {6: MON, 7: '#,##0', 8: PX, 11: '0.0000', 14: '0.00', 15: PX, 16: '0.0000', 17: VOL, 18: '0.0000', 19: VOL, 20: '0.0000', 21: '0.000000', 22: VOL, 23: DT, 24: '0.0000', 25: DFF,
            26: PX, 28: PX, 29: PX, 30: DFF, 38: '0.00', 40: '0'}
    inputs = {1, 2, 3, 4, 5, 6, 7, 8, 28, 29, 30, 31}
    for c, val in v.items():
        fmt = fmts.get(c) or (USD if c in (27, 31, 32, 33, 34, 35, 36, 37, 41, 42, 44, 45, 46) else None)
        put(wl, r, c, val, fmt, color=BLUE if c in inputs else '000000', size=9, bg=PALE if c in (27, 31) else None, al='center' if c in (9, 12, 43) else None)
    sf = {2: DFF, 3: PX, 4: '0.0000', 5: VOL, 6: '0.0000', 7: '0.000000', 8: PX, 9: USD2, 10: USD, 11: '0.00', 12: '0.000000', 13: PX, 14: PX, 15: PX, 16: PX, 17: '0.0000', 18: VOL, 19: '0.0000', 20: VOL, 21: '0.000000'}
    for c, val in s.items():
        put(wst, r, c, val, sf.get(c), size=9)
for c in (27, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 44, 45, 46):
    put(wl, 4, c, f'=SUM({CL(c)}{G0}:{CL(c)}{LZ})', USD, bold=True, size=9)
wl.freeze_panes = 'G7'; wl.auto_filter.ref = f'A6:AT{LZ}'; wst.freeze_panes = 'B7'
put(wst, 4, 1, 'Total', bold=True); put(wst, 4, 9, f'=SUM(I{G0}:I{LZ})', USD, bold=True, size=9); put(wst, 4, 10, f'=SUM(J{G0}:J{LZ})', USD, bold=True, size=9)
put(wst, 4, 11, f'=MAX(MAX(K{G0}:K{LZ}),-MIN(K{G0}:K{LZ}))', '"max "0.00', bold=True, size=9)
rng = lambda c: f'Legs!${c}${G0}:${c}${LZ}'

# ================================================================== Credit
ws = sheet('Credit', 'Credit adjustment by ISDA agreement and Calculation Period (TR-07 section 4)',
           ['Left: net risk-free value for the month. Right: that value x (exp(-spread x years to payment) - 1). Below: StratumRM FV-215 re-created from its own legs to show the method is understood.',
            'Company spread applies when the agreement is a net liability, counterparty spread when it is a net asset.'],
           [10, 12, 13, 13, 13, 13, 13, 13, 3, 13, 13, 13, 13, 13, 13, 13], '7F7F7F')
head(ws, 5, ['Period', 'Years to pay'] + CP, h=20); head(ws, 5, CP + ['Total'], 10)
put(ws, 4, 1, 'Spread (bp)', bold=True)
for j, c in enumerate(CP):
    put(ws, 4, 3 + j, f"='FV by ISDA'!E{bi[c]}", '0', bold=True)
for p, r in PR.items():
    put(ws, r, 1, p, MON); put(ws, r, 2, f'=Periods!E{r}', '0.0000')
    for j, c in enumerate(CP):
        put(ws, r, 3 + j, f'=SUMIFS({rng("AA")},{rng("C")},{CL(3 + j)}$5,{rng("F")},$A{r})', USD)
        put(ws, r, 10 + j, f'={CL(3 + j)}{r}*(EXP(-{CL(3 + j)}$4/10000*$B{r})-1)', USD)
    put(ws, r, 16, f'=SUM(J{r}:O{r})', USD)
t = 36; put(ws, t, 1, 'Total', bold=True)
for c in list(range(3, 9)) + list(range(10, 17)):
    put(ws, t, c, f'=SUM({CL(c)}6:{CL(c)}35)', USD, bold=True)
put(ws, 39, 1, 'StratumRM FV-215 re-created', bold=True, color=NAVY, size=12)
head(ws, 40, ['Group', 'Risk-free value', 'Net asset or liability', 'Spread (bp)', 'Credit adj (re-created)', 'FV-215 credit adj', 'Difference', 'FV-215 spread'], h=30)
# group table rows 41-45; entity lookup rows 47-52
for i, g in enumerate(gi):
    r = 41 + i; ents = [c for c in CP if STRATUM_GROUP[c] == g]; row = FV215[FV215['Counterparty group'] == g].iloc[0]
    put(ws, r, 1, g); put(ws, r, 2, '=' + '+'.join(f'SUMIFS({rng("AE")},{rng("C")},"{c}")' for c in ents), USD)
    put(ws, r, 3, f'=IF(B{r}>=0,"Asset","Liability")')
    put(ws, r, 4, f'=IF(B{r}>=0,MAX({",".join(SPR[ISDA[c][1]] for c in ents)}),{SPR[OWN]})', '0')
    put(ws, r, 5, '=' + '+'.join(f'SUMIFS({rng("AR")},{rng("C")},"{c}")' for c in ents), USD)
    put(ws, r, 6, float(row['Credit adj']), USD, color=BLUE); put(ws, r, 7, f'=E{r}-F{r}', '0.0'); put(ws, r, 8, float(row['Spread used (bp)']), '0', color=BLUE)
put(ws, 46, 1, 'Spread Stratum applies to each agreement', size=9)
for i, c in enumerate(CP):
    put(ws, 47 + i, 1, STRATUM_GROUP[c]); put(ws, 47 + i, 2, c); put(ws, 47 + i, 4, f'=D{41 + gi[STRATUM_GROUP[c]]}', '0')
ws.freeze_panes = 'C6'

# ================================================================== FV by ISDA
ws = sheet('FV by ISDA', 'Fair value supported at June 30, 2026, by ISDA agreement', ['USD, Company side. Current = Calculation Periods ending by June 30, 2027. Offset inside each agreement only, '
           'current and non-current separately (TR-07 5.1).', 'Live: sums of the Legs sheet.'], [12, 8, 40, 16, 15, 15, 17, 17, 18, 3, 17, 17, 17], 'C00000')
put(ws, 5, 1, '1. Fair value to book', bold=True, color=NAVY, size=12)
head(ws, 7, ['Register ref', 'Code', 'Counterparty', 'Risk-free value', 'Spread (bp)', 'Credit adjustment', 'Fair value', 'Current', 'Non-current'], h=30)
head(ws, 7, ['Stratum fair value', 'Stratum current', 'Stratum non-current'], 11, bg='7F6000')
for c, r in bi.items():
    put(ws, r, 1, ISDA[c][0]); put(ws, r, 2, c); put(ws, r, 3, ISDA[c][1])
    put(ws, r, 4, f'=SUMIFS({rng("AA")},{rng("C")},B{r})', USD); put(ws, r, 5, f'=IF(D{r}>=0,{SPR[ISDA[c][1]]},{SPR[OWN]})', '0')
    put(ws, r, 6, f'=SUMIFS({rng("AO")},{rng("C")},B{r})', USD); put(ws, r, 7, f'=D{r}+F{r}', USD, bold=True)
    for j, b in ((8, 'Current'), (9, 'Non-current')):
        put(ws, r, j, f'=SUMIFS({rng("AP")},{rng("C")},$B{r},{rng("AQ")},"{b}")', USD, bold=True, bg=GRN)
        put(ws, r, j + 4, f'=SUMIFS({rng("AS")},{rng("C")},$B{r},{rng("AQ")},"{b}")', USD)
    put(ws, r, 11, f'=L{r}+M{r}', USD)
r = 14; put(ws, r, 3, 'Total', bold=True)
for c in (4, 6, 7, 8, 9, 11, 12, 13):
    put(ws, r, c, f'=SUM({CL(c)}8:{CL(c)}13)', USD, bold=True); ws.cell(r, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 15, 11, 'Stratum split by agreement is re-created; FV-215 itself reports Hollis & Rhine as one group.', size=8, color='595959')
put(ws, 17, 1, '2. Balance sheet lines', bold=True, color=NAVY, size=12)
head(ws, 18, ['Line', '', '', 'Supported', '', 'Stratum FV-215', 'Difference', 'Over $2.0 million?', 'Of which: netting the two H&R entities'], h=42)
g215 = FV215.set_index('Counterparty group')
put(ws, 23, 1, 'Net', bold=True)
gr = {g: 27 + i for g, i in gi.items()}
for i, (nm, col, gc, sg) in enumerate((('Current derivative assets', 'H', 'E', '>'), ('Non-current derivative assets', 'I', 'F', '>'),
                                       ('Current derivative liabilities', 'H', 'E', '<'), ('Non-current derivative liabilities', 'I', 'F', '<'))):
    r = 19 + i; put(ws, r, 1, nm)
    put(ws, r, 4, f'=SUMIF({col}8:{col}13,"{sg}0")', USD, bold=True, bg=GRN); put(ws, r, 6, f'=SUMIF({gc}27:{gc}31,"{sg}0")', USD); put(ws, r, 7, f'=D{r}-F{r}', USD, bold=True)
    put(ws, r, 8, f'=IF(ABS(G{r})>=2000000,"Yes - material","No")', bold=True)
    mm = 'MAX' if sg == '>' else 'MIN'
    put(ws, r, 9, f'=({mm}({col}{bi["HRE"]},0)+{mm}({col}{bi["HRB"]},0))-{mm}({col}{bi["HRE"]}+{col}{bi["HRB"]},0)', USD)
for c in (4, 6, 7):
    put(ws, 23, c, f'=SUM({CL(c)}19:{CL(c)}22)', USD, bold=True); ws.cell(23, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 23, 8, '=IF(ABS(G23)>=2000000,"Yes - material","No")', bold=True)
put(ws, 23, 9, '=SUM(I19:I22)', USD, bold=True)
head(ws, 26, ['FV-215 as reported', '', 'Fair value', 'Credit adj', 'Current', 'Non-current'], bg='7F6000')
for g, r in gr.items():
    x = g215.loc[g]; put(ws, r, 1, g)
    for c, k in ((3, 'Fair value'), (4, 'Credit adj'), (5, 'Current'), (6, 'Non-current')):
        put(ws, r, c, float(x[k]), USD, color=BLUE)
put(ws, 32, 1, 'Total', bold=True)
for c in (3, 4, 5, 6): put(ws, 32, c, f'=SUM({CL(c)}27:{CL(c)}31)', USD, bold=True)
put(ws, 35, 1, '3. Entry from the booked March 31 balances to June 30', bold=True, color=NAVY, size=12)
put(ws, 36, 1, 'Positive = debit, parentheses = credit. Use A alone if March 31 is not corrected, or B then C if it is. A and C hold only if nothing has been posted to these accounts since March 31 (note below).', size=9)
head(ws, 37, ['Line', '', '', 'March 31 as booked (split re-created)', '', 'A. March 31 not corrected: entry to June 30', 'B. Correct March 31 first', 'C. Then entry to June 30', 'June 30 balance to book'], h=54)
JL = ['Current derivative assets', 'Non-current derivative assets', 'Current derivative liabilities', 'Non-current derivative liabilities']
for i, nm in enumerate(JL):
    r = 38 + i; put(ws, r, 1, nm); put(ws, r, 4, f"='Q1 2026'!B{10 + i}", USD); put(ws, r, 9, f'=D{19 + i}', USD, bold=True, bg=GRN)
    put(ws, r, 6, f'=I{r}-D{r}', USD, bold=True); put(ws, r, 7, f"='Q1 2026'!C{10 + i}-D{r}", USD); put(ws, r, 8, f"=I{r}-'Q1 2026'!C{10 + i}", USD)
put(ws, 42, 1, 'Rounding in the re-created split'); put(ws, 42, 4, "='Q1 2026'!B9-SUM(D38:D41)", USD); put(ws, 42, 6, '=-D42', USD); put(ws, 42, 7, '=-D42', USD); put(ws, 42, 8, 0, USD); put(ws, 42, 9, 0, USD)
put(ws, 43, 1, 'Net fair value', bold=True)
for c in (4, 6, 7, 8, 9):
    put(ws, 43, c, f'=SUM({CL(c)}38:{CL(c)}42)', USD, bold=True); ws.cell(43, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 44, 1, 'Other side of A and C: change in fair value of derivatives')
for c in (6, 8): put(ws, 44, c, f'=-{CL(c)}43', USD)
put(ws, 45, 1, 'Other side of B: first-quarter correction, account to be decided (note below)'); put(ws, 45, 7, '=-G43', USD)
for i, (t, h) in enumerate((
        ('The booked split between the four lines is re-created, because FV-215 for March 31 is not in the folder. Only the net of $21,021,037 (JE 2026-03-0418) is known to be what was posted. Agree the four opening lines to the ledger before posting; a different split moves dollars between lines of A and B, not the net.', 29),
        ('The June 30 column is the target in every case. If the premium paid on June 11 for deal 0029, settlements or anything else has been posted to these accounts since March 31, replace A (or C) with the June 30 column less the current ledger balance (after B, if B is posted), line by line. The other side then already includes those items, so do not add them to earnings again.', 42),
        ('The other side of A and C is the change in recorded fair value, not the whole earnings effect: see Q1 2026, section 3. The other side of B belongs to the first quarter, not to second-quarter earnings. The Controller, the CFO and the auditors must decide the account before B is posted.', 28),
        ('These balances exclude June settlements, which were unpaid at June 30 and are recorded separately as receivable or payable, agreement by agreement (TR-07 2.1, 5.1). See Q2 settlements.', 28))):
    para(ws, 46 + i, t, 1, 9, h)
put(ws, 51, 1, '4. Reference only: correction if the Stratum balances have been loaded', bold=True, color=NAVY, size=12)
head(ws, 52, ['Line', '', '', 'Debit', '', 'Credit'])
for i, (nm, ref) in enumerate(list(zip(JL, ('G19', 'G20', 'G21', 'G22'))) + [('Gain / loss on derivatives', '-G23')]):
    r = 53 + i; put(ws, r, 1, nm); put(ws, r, 4, f'=MAX({ref},0)', USD); put(ws, r, 6, f'=MAX(-({ref}),0)' if ref[0] == '-' else f'=MAX(-{ref},0)', USD)
put(ws, 58, 1, 'Total', bold=True); put(ws, 58, 4, '=SUM(D53:D57)', USD, bold=True); put(ws, 58, 6, '=SUM(F53:F57)', USD, bold=True)
para(ws, 59, 'Not needed if nothing is posted from Stratum. It moves Stratum\'s June 30 balances to the supported ones. FV-215\'s four lines add to $1 less than its printed total, so the gain here is $1 less than the $135,646 on Summary.', 1, 9, 28)

# ================================================================== Deals
st = {}
txt = subprocess.run(['pdftotext', '-layout', f'{INP}/Counterparty_Statements_20260630.pdf', '-'], capture_output=True, text=True).stdout
for ref, wm, ty, v in re.findall(r'(\S+)\s+(WM-\d\d-\d{4})\s+(.+?)\s+\d\d/\d\d/\d{4}\s+(\(?[\d,]+\.\d\d\)?)', txt):
    st[wm] = (ref, -float(v.strip('()').replace(',', '')) * (-1 if v.startswith('(') else 1))
assert len(st) == 32 and all(st[d.deal][0] == d.cpty_ref for d in D.itertuples())
# Cordillera's marks are dated June 29: estimate that day's curve from the three contracts in the NYMEX history
m29 = fm.Market(f'{INP}/MktData_20260630.xlsx', f'{INP}/NYMEX_Settlements_2026H1.csv', Q2)
hist = pd.read_csv(f'{INP}/NYMEX_Settlements_2026H1.csv'); CHG = {}
for c, pc in (('WTI', 'CL'), ('NG', 'NG')):
    a, b = [hist[(hist['product'] == pc) & (hist.trade_date == x)].set_index('contract').settle for x in ('2026-06-29', '2026-06-30')]
    d3 = (b - a).loc[m29.fut[c].Code[:3]].values; q = (d3[2] / d3[0]) ** .5
    CHG[c] = np.r_[d3, d3[2] * q ** np.arange(1, NF - 2)]; m29.fut[c]['Settle'] = m29.fut[c]['Settle'] - CHG[c]
l29, _ = fm.value_legs(m29, D, fm.make_legs(D, Q2), '9.4')
v29 = l29.groupby('deal').value.sum()

NM = {'x_expired': '1 Expired gas contract', 'x_average': '2 Averaging start', 'x_roll': '3 Contract roll', 'x_ext': '4 Extension', 'x_pay': '5 Payment Date'}
ws = sheet('Deals', 'Value by deal', ['Risk-free value, USD, Company side. TR-07 6.3: differences over $300,000 are investigated. All are explained by the causes shown.', 'Live: sums of the Legs sheet.'],
           [12, 7, 17, 13, 10, 10, 7, 14, 14, 14, 12, 12, 13, 12, 12, 10, 9, 52], '2E75B6')

… (the rest is in the original file)
```

## model/fv\_model.py

[Open the file](output/model/fv_model.py) · Python code, 20 KB

```
"""
Independent fair value model for the quarterly derivative verification (TR-07 section 6).

What it does
------------
1. Reads the signed confirmations (PDF) and turns each into trade terms. Trade terms come from
   the confirmations only; the Stratum deal list is compared with them, never used as an input.
2. Reads futures, implied volatility, basis, SOFR OIS, spreads and NYMEX holidays from the market
   data workbook, and final settlements of expired contracts from the NYMEX history.
3. Values every Calculation Period leg (TR-07 section 3) and applies credit by ISDA agreement
   (section 4) and current / non-current presentation (section 5).
4. Re-creates StratumRM's own numbers leg by leg, then replaces one Stratum assumption at a time,
   so that each difference has a cause and an amount rather than a residual.

Conventions: Company's side, assets positive. Time is Act/365 from the balance sheet date.

Usage:  from fv_model import run;  res = run('2026-06-30', inputs_dir)
"""
import os
import re
import subprocess

import numpy as np
import pandas as pd
from scipy.stats import norm

N = norm.cdf
MONTH = pd.offsets.MonthEnd(0)

ISDA = {  # code: (register ref, legal entity)      source: ISDA_Register.xlsx
    'LKB': ('ISDA-01', 'Larkmoor Bank, N.A.'),
    'CNB': ('ISDA-02', 'Cordillera National Bank'),
    'HRE': ('ISDA-03', 'Hollis & Rhine Energy Trading LLC'),
    'HRB': ('ISDA-04', 'Hollis & Rhine Bank AG, New York Branch'),
    'OGC': ('ISDA-05', 'Ostrander Global Commodities, Inc.'),
    'UPB': ('ISDA-06', 'Union Prairie Bank, N.A.'),
}
OWN = 'Wray Mesa Resources, Inc.'
STRATUM_GROUP = {'LKB': 'Larkmoor', 'CNB': 'Cordillera', 'HRE': 'Hollis & Rhine',
                 'HRB': 'Hollis & Rhine', 'OGC': 'Ostrander', 'UPB': 'Union Prairie'}


# ---------------------------------------------------------------- confirmations
def read_confirmations(pdf):
    """One dict of trade terms per signed confirmation (one page each)."""
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True,
                         check=True).stdout
    deals = []
    for page in txt.split('\f'):
        if not page.strip():
            continue
        s = re.sub(r'\s+', ' ', page)
        g = lambda p, f=str, d=None: (f(re.search(p, s).group(1)) if re.search(p, s) else d)
        num = lambda x: float(x.replace(',', ''))
        date = lambda x: pd.Timestamp(x)
        d = dict(deal=g(r'Your reference (WM-\d\d-\d{4})'), cpty_ref=g(r'Our reference (\S+?)\. Your'),
                 type=g(r'TRANSACTION CONFIRMATION: ([A-Z\- ]+?) Our reference'),
                 trade_date=g(r'Trade Date (\w+ \d+, \d{4}) Effective', date),
                 start=g(r'Effective Date (\w+ \d+, \d{4}) Termination', date),
                 end=g(r'Termination Date (\w+ \d+, \d{4})', date))
        name = g(r'returning this letter\. For (.+?) For Wray Mesa Resources')
        d['cp'] = [k for k, v in ISDA.items() if v[1] == name][0]
        assert s.count(ISDA[d['cp']][1]) >= 3, d['deal']
        d['unit'] = 'bbl' if 'Commodity Crude oil' in s else 'MMBtu'
        # volume: a single rate, or steps "3,500 barrels per day, Jan 2026 through Jun 2026; ..."
        q = re.search(r'Notional Quantity (.+?) Monthly quantity', s).group(1)
        st = re.findall(r'([\d,]+) (?:barrels|MMBtu) per day, (\w{3} \d{4}) through (\w{3} \d{4})', q)
        d['vol'] = [(num(a), pd.Timestamp('1 ' + b), pd.Timestamp('1 ' + c) + MONTH) for a, b, c in st] \
            or [(num(re.match(r'([\d,]+)', q).group(1)), d['start'], d['end'])]
        if 'Fixed Price Payer Counterparty' in s:
            m = re.search(r'Fixed Price (minus )?USD ([\d.]+) per', s)
            d['fixed'] = num(m.group(2)) * (-1 if m.group(1) else 1)
        # a strike belongs to the option whose label precedes "Seller ... Buyer ... Strike"
        for a, b, k in re.findall(r'Seller (Counterparty|Wray Mesa)\. Buyer (Counterparty|Wray Mesa)\. '
                                  r'Strike USD ([\d.]+)', s):
            pre = s[:s.index(f'Seller {a}. Buyer {b}. Strike USD {k}')].rstrip()
            lab = 'sold_put' if pre.endswith('Sold Put') else 'call' if pre.endswith('Call') else 'put'
            d[lab] = num(k)
            assert (lab == 'put') == (b == 'Wray Mesa'), (d['deal'], lab)
        if 'arithmetic average of the Settlement Price' in s:
            d['index'] = 'WTI average'
        elif "Light Sweet Crude Oil (CL) futures contract for delivery in the month" in s:
            d['index'] = 'WTI last day'
        elif 'Colorado Interstate Gas' in s:
            d['index'] = 'CIG basis'
        elif 'Northwest Pipeline' in s:
            d['index'] = 'NWPL basis'
        else:
            assert 'NYMEX Henry Hub Natural Gas (NG) futures contract' in s
            d['index'] = 'NG last day'
        m = re.search(r'extend the Termination Date to (\w+ \d+, \d{4}) by notice .*? on (\w+ \d+, \d{4})\. '
                      r'.*?from (\w+ \d+, \d{4}) through .*? at ([\d,]+) barrels per day and a .*?USD ([\d.]+)', s)
        if m:
            d.update(ext_end=date(m[1]), ext_expiry=date(m[2]), ext_start=date(m[3]),
                     ext_vol=num(m[4]), ext_price=num(m[5]))
        assert 'fifth NYMEX business day after the last day of the Calculation' in s
        assert 'Counterparty' in s and '/s/ Authorized Signatory' in s and '/s/ Guadalupe Hansen' in s
        deals.append(d)
    return pd.DataFrame(deals)


def make_legs(deals, asof):
    """Expand trades into Calculation Period legs still inside their period (TR-07 2.1)."""
    out = []
    for d in deals.to_dict('records'):
        comps = []
        if d.get('fixed') == d.get('fixed') and d.get('fixed') is not None:
            comps.append(('Receive fixed', d['fixed'], d['start'], d['end'], None))
        for key, lab in (('sold_put', 'Short put'), ('put', 'Long put'), ('call', 'Short call')):
            if d.get(key) == d.get(key) and d.get(key) is not None:
                comps.append((lab, d[key], d['start'], d['end'], None))
        if d.get('ext_price') == d.get('ext_price') and d.get('ext_price') is not None:
            comps.append(('Short call (extension)', d['ext_price'], d['ext_start'], d['ext_end'], d['ext_vol']))
        for pos, k, a, b, v in comps:
            for per in pd.date_range(a, b, freq='MS'):
                end = per + MONTH
                if end <= asof:
                    continue
                daily = v or [q for q, x, y in d['vol'] if x <= per <= y][0]
                out.append(dict(deal=d['deal'], cp=d['cp'], index=d['index'], pos=pos, per=per, end=end,
                                q=daily * end.day, k=k, ext_expiry=d.get('ext_expiry')))
    return pd.DataFrame(out)


# ---------------------------------------------------------------- market data
class Market:
    def __init__(self, xlsx, history, asof):
        self.asof = pd.Timestamp(asof)
        rd = lambda n: pd.read_excel(xlsx, sheet_name=n)
        mon = lambda s: pd.to_datetime(s, format='%b-%y')
        self.fut, self.vol, self.grid = {}, {}, {}
        for c in ('WTI', 'NG'):
            f = rd(c + '_Futures'); f['m'] = mon(f.Contract); self.fut[c] = f.set_index('m')
            v = rd(c + '_OptVol'); v['m'] = mon(v.Contract); self.vol[c] = v.set_index('m')
            self.grid[c] = [float(x[:-1]) / 100 for x in v.columns if x.endswith('%')]
        b = rd('Basis'); b['m'] = mon(b.Month); self.basis = b.set_index('m')
        o = rd('OIS'); self.od, self.oz = o['Days'].astype(float).values, o['Zero rate'].values
        self.spread = rd('Credit').set_index('Entity')['Spread (bp)'].astype(float).to_dict()
        self.hol = set(rd('NYMEX_Holidays').iloc[:, 0])
        h = pd.read_csv(history, parse_dates=['trade_date', 'delivery_month'])
        h = h[(h.flag == 'FS') & (h.trade_date <= self.asof)]
        self.final = {(r['product'], r.delivery_month): (r.settle, r.trade_date) for _, r in h.iterrows()}
        self._fix = {}

    def is_bd(self, d):
        return d.weekday() < 5 and d not in self.hol

    def pay_date(self, end):
        d, n = end, 0
        while n < 5:
            d += pd.Timedelta(days=1); n += self.is_bd(d)
        return d

    def t(self, d):
        return (d - self.asof).days / 365

    def zero(self, d):
        return float(np.interp((d - self.asof).days, self.od, self.oz))   # np.interp is flat outside

    def df(self, d):
        return float(np.exp(-self.zero(d) * self.t(d)))

    def sigma(self, c, m, k):
        """Implied volatility at strike / that contract's own futures price (TR-07 3.2)."""
        row = self.vol[c].loc[m]
        v = row[[x for x in row.index if str(x).endswith('%')]].astype(float).values
        return float(np.interp(k / self.fut[c].Settle[m], self.grid[c], v))

    def fixings(self, per):
        """Pricing Dates of a WTI average and the First Nearby contract on each of them."""
        if per not in self._fix:
            w = self.fut['WTI']
            self._fix[per] = [(d, w.index[w['Last trade date'] >= d][0])
                              for d in pd.date_range(per, per + MONTH) if self.is_bd(d)]
        return self._fix[per]


# ---------------------------------------------------------------- formulas
def black(f, k, sd, cp):
    """Undiscounted Black (1976); sd is total standard deviation to expiry."""
    if sd <= 0:
        return max(f - k, 0.) if cp == 'c' else max(k - f, 0.)
    d1 = np.log(f / k) / sd + sd / 2
    d2 = d1 - sd
    return float(f * N(d1) - k * N(d2) if cp == 'c' else k * N(-d2) - f * N(-d1))


def average_moments(M, per, k, rho=1.0):
    """Forward and total standard deviation of the calendar month average, matching two moments over
    the actual Pricing Dates. Each date uses its own First Nearby contract and volatility.
    k=None returns the forward only."""
    fx = M.fixings(per)
    F = np.array([M.fut['WTI'].Settle[m] for _, m in fx])
    if k is None:
        return F.mean(), None
    t = np.array([M.t(d) for d, _ in fx])
    sg = {m: M.sigma('WTI', m, k) for m in {m for _, m in fx}}
    s = np.array([sg[m] for _, m in fx])
    same = np.equal.outer([m.value for _, m in fx], [m.value for _, m in fx])
    cov = np.where(same, 1.0, rho) * np.outer(s, s) * np.minimum.outer(t, t)
    m2 = (np.outer(F, F) * np.exp(cov)).mean()
    return F.mean(), float(np.sqrt(np.log(m2 / F.mean() ** 2)))


def average_single(M, per, k):
    """Averaging method of Stratum release 9.3.2 and earlier: correct averaging window, one contract."""
    m = per + pd.DateOffset(months=1)
    t = np.array([M.t(d) for d, _ in M.fixings(per)])
    m2 = np.exp(M.sigma('WTI', m, k) ** 2 * np.minimum.outer(t, t)).mean()
    return M.fut['WTI'].Settle[m], float(np.sqrt(np.log(m2)))


def average_from_today(sig, T):
    """Averaging method of Stratum release 9.4: Turnbull-Wakeman moments for an average that starts on the
    valuation date and ends at T. Right for a month that starts now, wrong for any later month."""
    x = sig * sig * T
    return float(np.sqrt(np.log(2 * (np.exp(x) - 1 - x) / x ** 2)))


def extension(M, deal, rho=1.0, vol_mode='listed', bump=0.0):
    """One European option on the whole extension swap, exercised once on the notice date."""
    W, A, pers = {}, 0.0, []
    for per in pd.date_range(deal.ext_start, deal.ext_end, freq='MS'):
        end = per + MONTH
        q = deal.ext_vol * end.day
        d = M.df(M.pay_date(end))
        fx = M.fixings(per)
        pers.append(dict(per=per, q=q, df=d, f=average_moments(M, per, None)[0]))
        A += q * d
        for _, m in fx:
            W[m] = W.get(m, 0.) + q * d / len(fx)
    ms = sorted(W)
    w = np.array([W[m] / A for m in ms]); F = np.array([M.fut['WTI'].Settle[m] for m in ms])
    T = M.t(deal.ext_expiry)
    s = np.array([M.sigma('WTI', m, deal.ext_price) for m in ms]) + bump
    if vol_mode == 'decay':
        # sensitivity: futures volatility rises as delivery nears, so a contract uses less than its listed
        # variance before the notice date. Forward variance is stripped from the at-the-money term structure.
        v = M.vol['WTI']; X = np.array([M.t(x) for x in v['Option expiry']]); atm = v['100%'].astype(float).values
        tv = lambda x: np.interp(x, np.r_[0, X], np.r_[0, atm ** 2 * X])
        s = np.array([si / atm[v.index.get_loc(m)] * np.sqrt((tv(M.t(v['Option expiry'][m])) -
                      tv(M.t(v['Option expiry'][m]) - T)) / T) for si, m in zip(s, ms)])
    R = np.full((len(ms),) * 2, rho); np.fill_diagonal(R, 1.0)
    f = float(w @ F)
    sd = float(np.sqrt(np.log((np.outer(w * F, w * F) * np.exp(R * np.outer(s, s) * T)).sum() / f ** 2)))
    u = black(f, deal.ext_price, sd, 'c')
    return dict(f=f, sd=sd, T=T, u=u, A=A, value=-A * u, months=ms, w=w, F=F, s=s, periods=pers)


# ---------------------------------------------------------------- valuation
def value_legs(M, deals, legs, release):
    """Adds the independent value, the Stratum re-creation and the step values. release is '9.3' or '9.4'."""
    L = legs.copy()
    D = deals.set_index('deal')
    ext_pay = {d: extension(M, D.loc[d]) for d in L[L.pos.str.contains('extension')].deal.unique()}
    first_listed = M.fut['NG'].index[0]
    rows = []
    for r in L.itertuples():
        sgn = -1 if r.pos.startswith('Short') else 1
        cp = 'c' if 'call' in r.pos else 'p'
        swap = r.pos == 'Receive fixed'
        pay = M.pay_date(r.end)
        o = dict(pay=pay, t_pay=M.t(pay), df=M.df(pay), df_end=M.df(r.end),
                 c1='', n1=np.nan, p1=np.nan, v1=np.nan, c2='', n2=np.nan, p2=np.nan, v2=np.nan,
                 f=np.nan, sd=np.nan, T=np.nan)
        val = lambda f, sd: (r.k - f) if swap else sgn * black(f, r.k, sd, cp)
        # u0..u4: unit value after each correction. u0 = Stratum's method, u4 = independent
        if r.index == 'WTI average':
            fx = M.fixings(r.per); ms = sorted({m for _, m in fx})
            for i, m in enumerate(ms, 1):
                o[f'c{i}'] = M.fut['WTI'].Code[m]; o[f'n{i}'] = sum(x == m for _, x in fx)
                o[f'p{i}'] = M.fut['WTI'].Settle[m]
                if not swap:
                    o[f'v{i}'] = M.sigma('WTI', m, r.k)
            m1 = r.per + pd.DateOffset(months=1)
            fs = M.fut['WTI'].Settle[m1]
            if swap:
                o['f'] = average_moments(M, r.per, None)[0]
                u0 = u1 = u2 = val(fs, 0); u3 = u4 = val(o['f'], 0)
            else:
                f, sd = average_moments(M, r.per, r.k)
                f2, sd2 = average_single(M, r.per, r.k)
                sd0 = average_from_today(M.sigma('WTI', m1, r.k), M.t(r.end)) if release == '9.4' else sd2
                o.update(f=f, sd=sd, T=M.t(fx[-1][0]))
                u0 = u1 = val(f2, sd0); u2 = val(f2, sd2); u3 = u4 = val(f, sd)
                if 'extension' in r.pos:
                    x = ext_pay[r.deal]
                    o.update(f=x['f'], sd=x['sd'], T=x['T'], c1='Strip', c2='', n1=np.nan, n2=np.nan,
                             p1=np.nan, p2=np.nan, v1=np.nan, v2=np.nan)
                    u4 = -x['u']
        elif r.index == 'WTI last day':
            o.update(c1=M.fut['WTI'].Code[r.per], n1=1, p1=M.fut['WTI'].Settle[r.per], f=M.fut['WTI'].Settle[r.per])
            u0 = u1 = u2 = u3 = u4 = val(o['f'], 0)
        elif r.index in ('CIG basis', 'NWPL basis'):
            f = float(M.basis[r.index.replace('basis', 'Rockies')][r.per])
            o.update(c1=r.index, n1=1, p1=f, f=f)
            u0 = u1 = u2 = u3 = u4 = val(f, 0)
        else:
            def ng(m):
                f = M.fut['NG'].Settle[m]
                if swap:
                    return f, 0., np.nan, np.nan
                T = M.t(M.fut['NG']['Last trade date'][m]); s = M.sigma('NG', m, r.k)
                return f, s * np.sqrt(T), T, s
            f0, s0, _, _ = ng(max(r.per, first_listed))
            if r.per < first_listed:                       # contract expired before the balance sheet date
                f, _ = M.final[('NG', r.per)]
                o.update(c1='NG' + 'FGHJKMNQUVXZ'[r.per.month - 1] + str(r.per.year % 10), n1=1, p1=f, f=f,
                         sd=np.nan if swap else 0., T=np.nan if swap else 0.)
                u1 = val(f, 0)
            else:
                o.update(c1=M.fut['NG'].Code[r.per], n1=1, p1=f0, f=f0)
                if not swap:
                    o.update(sd=s0, T=ng(r.per)[2], v1=ng(r.per)[3])
                u1 = val(f0, s0)
            u0 = val(f0, s0); u2 = u3 = u4 = u1
        o.update(u_str=u0, u=u4)
        qd = r.q * o['df_end']
        o['v_str'] = qd * u0
        o['x_expired'] = qd * (u1 - u0)
        o['x_average'] = qd * (u2 - u1)
        o['x_roll'] = qd * (u3 - u2)
        o['x_ext'] = qd * (u4 - u3)
        o['value'] = r.q * o['df'] * u4
        o['x_pay'] = o['value'] - qd * u4
        o['current'] = r.end <= M.asof + pd.DateOffset(months=12) + MONTH
        rows.append(o)
    return pd.concat([L.reset_index(drop=True), pd.DataFrame(rows)], axis=1), ext_pay


def credit(M, L, col, group='isda'):
    """Adjustment per leg. group='isda' is TR-07 section 4; group='stratum' re-creates FV-215."""
    key = L.cp if group == 'isda' else L.cp.map(STRATUM_GROUP)
    out = pd.Series(0.0, index=L.index); used = {}
    for g, ix in L.groupby(key).groups.items():
        net = L.loc[ix, col].sum()
        s = max(M.spread[ISDA[c][1]] for c in L.loc[ix, 'cp'].unique()) if net >= 0 else M.spread[OWN]
        used[g] = s
        out[ix] = L.loc[ix, col] * (np.exp(-s / 1e4 * L.loc[ix, 't_pay']) - 1)
    return out, used


def lines(L, col, key):
    """Balance sheet lines: current and non-current offset separately inside each agreement (TR-07 5.1)."""
    g = L.assign(g=key).groupby(['g', 'current'])[col].sum()
    f = lambda cur, sg: float(sum(v for (a, c), v in g.items() if c == cur and v * sg > 0))
    return {'Current derivative assets': f(True, 1), 'Non-current derivative assets': f(False, 1),
            'Current derivative liabilities': f(True, -1), 'Non-current derivative liabilities': f(False, -1)}


def settlements(deals, inputs, first, last, quotes):
    """Estimated cash settlements for Calculation Periods first..last that have already ended. Oil averages and
    gas final settlements come from the NYMEX history. The Rockies index is not in the folder, so basis swaps
    use the broker quote in `quotes` (a Market) and are flagged as an indication. Quarter-end fair value excludes
    these amounts (TR-07 2.1)."""
    h = pd.read_csv(os.path.join(inputs, 'NYMEX_Settlements_2026H1.csv'), parse_dates=['trade_date', 'delivery_month'])
    # First Nearby on each Pricing Date = earliest delivery month still listed that day
    near = h[h['product'] == 'CL'].sort_values('delivery_month').groupby('trade_date').settle.first()
    final = h[(h['product'] == 'NG') & (h.flag == 'FS')].set_index('delivery_month').settle
    L = make_legs(deals, pd.Timestamp(first) - pd.Timedelta(days=1))
    L = L[(L.per <= pd.Timestamp(last)) & ~L.pos.str.contains('extension')].reset_index(drop=True)
    out = []
    for r in L.itertuples():
        days = near[(near.index >= r.per) & (near.index <= r.end)]
        f = (round(days.mean(), 4) if r.index == 'WTI average' else float(final[r.per]) if r.index == 'NG last day'
             else float(quotes.basis[r.index.replace('basis', 'Rockies')][r.per]))
        u = (r.k - f if r.pos == 'Receive fixed' else
             (-1 if r.pos.startswith('Short') else 1) * (max(f - r.k, 0.) if 'call' in r.pos else max(r.k - f, 0.)))
        out.append(dict(f=f, u=u, amount=r.q * u, days=len(days), pay=quotes.pay_date(r.end), known='basis' not in r.index))
    return pd.concat([L, pd.DataFrame(out)], axis=1)


CAUSES = ['x_expired', 'x_average', 'x_roll', 'x_ext', 'x_pay']


def run(asof, inputs):
    asof = pd.Timestamp(asof)
    M = Market(os.path.join(inputs, f'MktData_{asof:%Y%m%d}.xlsx'),
               os.path.join(inputs, 'NYMEX_Settlements_2026H1.csv'), asof)
    deals = read_confirmations(os.path.join(inputs, 'Confirmations_Open_20260630.pdf'))
    deals = deals[deals.trade_date <= asof].reset_index(drop=True)
    legs = make_legs(deals, asof)
    L, ext = value_legs(M, deals, legs, '9.4' if asof >= pd.Timestamp('2026-05-16') else '9.3')
    L['cr'], spreads = credit(M, L, 'value')
    L['cr_str'], spreads_str = credit(M, L, 'v_str', 'stratum')
    L['fv'] = L.value + L.cr
    L['fv_str'] = L.v_str + L.cr_str
    return dict(M=M, deals=deals, L=L, ext=ext, spreads=spreads, spreads_str=spreads_str)


if __name__ == '__main__':
    import sys
    r = run(sys.argv[1] if len(sys.argv) > 1 else '2026-06-30', sys.argv[2] if len(sys.argv) > 2 else 'inputs')
    L = r['L']
    print(len(r['deals']), 'deals', len(L), 'legs')
    print(L.groupby('cp')[['v_str', 'value', 'cr', 'fv']].sum().round(0))
    print(L[['v_str'] + CAUSES + ['value', 'cr_str', 'cr', 'fv_str', 'fv']].sum().round(0))
```
