# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PLT-2291\_evaluation\_report.docx

[Open the file](output/PLT-2291_evaluation_report.docx) · Word document, 46 KB

For decision by Earl Stallworth, Wednesday 20 May 2026. Presented by Carolyn Dubois. Evaluated under PLT-EB-07 v1.2. Amounts are US dollars, excluding tax.

#### 1. Recommendation

**Sign the Halyard Business plan for 12 months from 1 July 2026, and give Corvane written notice that we will not renew.**

A node provider connects our systems to the public blockchains. Every QR check on a bottle and every lot we record goes through it. Corvane is our provider today.

- **Halyard scores highest:** 94.24 of 100 against 74.57 for Corvane. It answered 99.94% of our trial calls; Corvane answered 99.19% and had an outage of more than two hours.

- **It costs less to run:** \$13,006 a year against \$17,779. The first-year saving is only \$725, because moving takes 44 hours of our own time (\$4,048).

- **We can leave it:** Halyard allows us to end on 60 days’ notice. Corvane’s renewal is fixed for 12 months.

- **Quillstone is ruled out.** It is the cheapest, but it does not hold the older Polygon history our audit exports need.

|                                       | **Corvane (renew)** | **Halyard (recommended)** | **Quillstone**      |
|---------------------------------------|---------------------|---------------------------|---------------------|
| Mandatory requirements met            | 12 of 12            | 12 of 12                  | 11 of 12: ruled out |
| Recurring 12-month cost               | \$17,779            | \$13,006                  | \$11,160            |
| First-year total, with one-time costs | \$17,779            | \$17,054                  | \$16,076            |
| **Score out of 100**                  | **74.57**           | **94.24**                 | **Not scored**      |

##### Dates we have to act by

| **Date**                                        | **What has to happen**                                                                                                                     | **If we miss it**                                                                                   |
|-------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **Wed 20 May**                                  | Earl decides.                                                                                                                              | Less time for every step below.                                                                     |
| **Thu 21 May**                                  | Countersign Halyard’s proposal. It stays open until Fri 5 June, but it must be signed before we leave Corvane.                             | We would be giving up Corvane with no replacement under contract.                                   |
| **Thu 28 May**; last working day **Fri 29 May** | Email notice of non-renewal to contracts@corvane-systems.com. The contract deadline is 30 days before 30 June, which is **Sunday 31 May**. | Corvane renews by itself for 12 months, about \$17,779, and we cannot end it early for convenience. |
| **Tue 23 June**                                 | All production traffic is on Halyard.                                                                                                      | We lose the week in which we can still switch back.                                                 |
| **Tue 30 June**                                 | Corvane service ends.                                                                                                                      | QR checks lose live answers and no new lots can be recorded if we have not moved.                   |

**Decision needed:** approve the Halyard contract, and authorize the notice to Corvane once Halyard is signed.

#### 2. Mandatory requirements

PLT-EB-07 sets 12 requirements. Each must be in production when we sign, and one fail rules a vendor out. Corvane and Halyard pass all 12. Quillstone fails M2.

**Why M2 matters.** Our audit exports show a customer or the FDA what a lot record said on the day it was recorded. Our Polygon contract dates from 22 September 2023, at block 47,912,338. Quillstone’s Polygon history starts at block 60,000,000, in mid-2024. It refused all 666 of our trial calls for older history. It plans to add the missing history in Q4 2026 but will not put a date in the order form.

| **Ref** | **Requirement**                                                                              | **Corvane**                                           | **Halyard**                                                                          | **Quillstone**                                                                 |
|---------|----------------------------------------------------------------------------------------------|-------------------------------------------------------|--------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| M1      | Base, Polygon and Ethereum, plus test networks Base Sepolia and Polygon Amoy, on one account | Pass. All in production. Q3, L1                       | Pass. Amoy is missing from the PDF but confirmed in production since January. H2, L5 | Pass. Test networks included at 10 requests/s each. O1, O2, L11                |
| M2      | Past contract state, back to each contract’s first block, on all three main networks         | Pass. From the first block of every network. Q3       | Pass. From the first block of every network. H2                                      | **Fail.** Polygon history starts 12 million blocks too late. O1, L10           |
| M3      | Transaction tracing on Base and Polygon                                                      | Pass. Included. Q3                                    | Pass. Included. H2                                                                   | Pass. Paid add-on. O1                                                          |
| M4      | Log queries across at least 2,000 blocks                                                     | Pass. 10,000 blocks. Q3                               | Pass. 5,000 blocks. H2                                                               | Pass. 3,000 blocks. O1                                                         |
| M5      | Live feeds of new blocks and logs on all three main networks                                 | Pass. Q3                                              | Pass. Idle connections close after 10 minutes. H2                                    | Pass. O1                                                                       |
| M6      | Rate limit covers the June 2027 peak: 141.8 requests/s combined                              | Pass. 500/s for the account. Q3                       | Pass. 300/s for the account. H1                                                      | Pass. Base 100/s for a 90.4 peak, Polygon 50 for 45.2, Ethereum 25 for 6.2. O1 |
| M7      | Uptime commitment of 99.9% a month or better, with credits                                   | Pass. 99.9%. We must claim credits within 30 days. Q4 | Pass. 99.95%. Credits are automatic. H2                                              | Pass. 99.9%. O2                                                                |
| M8      | SOC 2 Type II (independent security audit), period ending 1 July 2025 or later               | Pass. Ended 31 Dec 2025. Q3, L14                      | Pass. Ended 30 Sep 2025. H2, L14                                                     | Pass. Ended 31 Mar 2026. O2, L14                                               |
| M9      | 24x7 support, with a first response within 60 minutes when a network is down (Severity 1)    | Pass. 15 minutes. Q4                                  | Pass. 30 minutes. H2                                                                 | Pass. 60 minutes. O2                                                           |
| M10     | Separate key for each application, limited by method and by origin or IP address             | Pass. Up to 50 keys. Q3                               | Pass. Unlimited keys. H1, H2                                                         | Pass. Up to 25 keys. O2, L12                                                   |
| M11     | Request contents kept no longer than 30 days                                                 | Pass. 7 days. L2                                      | Pass. 14 days, or 0 on request. L6                                                   | Pass. 24 hours. O2                                                             |
| M12     | At least two US regions with automatic failover                                              | Pass. Oregon, Virginia. Q3, L3                        | Pass. Oregon, Virginia. H2                                                           | Pass. Texas, Oregon, Virginia. O2                                              |

Sources. Q: Corvane quotation CV-Q-26-0418, by section. H: Halyard proposal HN-2026-137, by page. O: Quillstone offer QS-004862, by page. L: vendor clarifications log, by entry. The full evidence is on the Requirements sheet of the workbook.

#### 3. Cost

**Forecast.** It starts from average usage in February to April 2026 and grows 3% a month. Two things are treated differently, as PLT-EB-07 requires. The one-off reload of old data in March (the backfill) is left out. The indexer, which checks every new block, is held flat because it follows the blockchains and not our business.

**Plans.** Each vendor is costed on its cheapest plan that meets the requirements: Corvane Scale, Halyard Business, and Quillstone’s rate tiers as quoted. Halyard’s smaller Team plan fails five requirements, and at our volume it would also cost more.

| **Vendor** | **Jul** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** | **Jan** | **Feb** | **Mar** | **Apr** | **May** | **Jun** |
|------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Corvane    | 1,351   | 1,373   | 1,395   | 1,417   | 1,441   | 1,465   | 1,490   | 1,515   | 1,542   | 1,569   | 1,597   | 1,625   |
| Halyard    | 983     | 1,000   | 1,017   | 1,034   | 1,052   | 1,071   | 1,090   | 1,110   | 1,130   | 1,151   | 1,173   | 1,195   |
| Quillstone | 930     | 930     | 930     | 930     | 930     | 930     | 930     | 930     | 930     | 930     | 930     | 930     |

Monthly vendor cost in dollars, July 2026 to June 2027. Months are rounded, so they may not add exactly to the totals below.

| **First-year cost**                    | **Corvane**  | **Halyard**    | **Quillstone**  |
|----------------------------------------|--------------|----------------|-----------------|
| Plan and add-on fees                   | \$16,080     | \$11,760       | \$11,160        |
| Usage above the monthly allowance      | \$1,699      | \$1,246        | None: flat rate |
| Recurring 12-month cost                | \$17,779     | \$13,006       | \$11,160        |
| Vendor setup fee                       | \$0          | \$0            | \$500           |
| Our own migration time at \$92 an hour | \$0 (0 h)    | \$4,048 (44 h) | \$4,416 (48 h)  |
| **First-year total**                   | **\$17,779** | **\$17,054**   | **\$16,076**    |

- **Halyard saves \$4,773 in recurring cost over the term.** The \$4,048 of migration is staff time, not a payment. The move pays for itself in May 2027. If migration runs past about 52 hours instead of 44, the first-year saving is gone.

- **Both Corvane and Halyard go over their monthly allowance from July.** The overage is in the figures. Repeating the March backfill would add about \$199 at Halyard or \$342 at Corvane.

- **Prepayment is not included.** Paying the year up front would take \$1,176 off Halyard (10% of the plan fee) or \$965 off Corvane (6%). We advise against prepaying Halyard: its proposal does not say what is refunded if we leave early.

#### 4. Trial results

We tested all three vendors from our own network in Oregon every 15 minutes from 20 to 26 April, on Base and Polygon.

| **Measure**       | **What it tells us**                                       | **Corvane** | **Halyard** | **Quillstone** |
|-------------------|------------------------------------------------------------|-------------|-------------|----------------|
| T1 Success rate   | Share of calls that worked                                 | 99.19%      | 99.94%      | 99.91%         |
| T2 p95 latency    | 95 of every 100 contract reads came back within this time  | 122.0 ms    | 149.5 ms    | 106.0 ms       |
| T3 Head freshness | How often the vendor was within 2 blocks of the newest one | 97.51%      | 99.47%      | 99.40%         |
| Calls counted     |                                                            | 5,328       | 5,328       | 4,662          |

- **Corvane’s outage decides its success rate.** On 24 April every Polygon call we sent it failed for two hours; its status page records 135 minutes. That accounts for 36 of its 43 failed calls. Production was affected too: QR checks on Polygon lots fell back to saved answers. A 99.9% commitment allows about 43 minutes in a 30-day month.

- **Halyard is the slowest.** At p95 it is 27.5 ms behind Corvane, under three hundredths of a second. A person scanning a bottle should not notice.

- **Two groups of calls are left out, as the rules require.** Six runs on 22 April failed for all three vendors because our own network gateway was being replaced (48 calls each). Quillstone’s 666 refused history calls are covered by M2.

#### 5. Scores

Only vendors that pass every requirement are scored, so Quillstone has no score.

[TABLE]

##### Does the result hold if we are wrong?

Yes. Halyard stays ahead in every case we tested, including the one that combines the cases against it.

| **If this were true**                                   | **Corvane** | **Halyard** | **Halyard’s lead** |
|---------------------------------------------------------|-------------|-------------|--------------------|
| Base case                                               | 74.57       | 94.24       | 19.67              |
| Corvane’s 24 April outage had not happened              | 82.57       | 94.24       | 11.67              |
| Halyard migration takes twice the hours                 | 76.00       | 88.73       | 12.73              |
| Our usage does not grow                                 | 75.41       | 94.24       | 18.83              |
| Our usage grows 6% a month                              | 73.53       | 94.24       | 20.71              |
| No outage, double the hours and no growth, all together | 84.00       | 87.58       | 3.58               |

#### 6. Main risks of choosing Halyard

| **Risk**                                                                                                                                                                  | **What we do about it**                                                                                                                                                                              |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **No fallback after 30 June.** Once notice is given, Corvane has no duty to keep serving us, and its quoted prices lapse on 31 May.                                       | Sign Halyard first. Move by 23 June, so Corvane is still there for a week if we need to switch back.                                                                                                 |
| **Some functions were not in the trial:** tracing, live feeds, Ethereum, the test networks, and log queries above 2,000 blocks. For these we rely on Halyard’s documents. | Test them as soon as keys arrive, before notice goes to Corvane if possible. A failure before then goes back to Earl: Corvane would still be available, and Halyard can be ended on 60 days’ notice. |
| **Key answers are not in the proposal.** The Amoy test network, 14-day retention and free early access were confirmed by email only.                                      | Attach clarifications 5 to 9 to the countersigned proposal. Ask for retention to be set to 0, which Halyard offers free.                                                                             |
| **The migration estimate is wrong.** Replacing Corvane’s own event query in audit-export is the largest item, at 16 hours.                                                | Start that item first. Compare old and new exports for the same lots before switching.                                                                                                               |
| **Halyard’s SOC 2 report is getting old.** It ends 30 September 2025, and the next is due in December 2026.                                                               | Ask at signing for a letter covering the gap. Check for the new report in December; if it is late or raises problems, the 60-day exit is there.                                                      |
| **Slower emergency response:** 30 minutes, against 15 at Corvane.                                                                                                         | Keep the saved-answer fallback for QR checks, and test it during the parallel run.                                                                                                                   |
| **Faster growth.** Halyard’s limit is 300 requests a second; we forecast a peak of 141.8 in June 2027.                                                                    | Review usage monthly. Growth would have to reach about 8.3% a month to hit the limit within the term.                                                                                                |

#### 7. From decision to cutover

| **When**                      | **Step**                                                                                                                                                                                            | **Owner (proposed)**            |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
| Wed 20 May                    | Decision on Halyard and on the Corvane notice.                                                                                                                                                      | Earl Stallworth                 |
| Thu 21 May                    | Countersign HN-2026-137, Business plan, with clarifications 5 to 9 attached. Email it and send the original to Halyard’s Denver address. Start the code changes.                                    | Carolyn Dubois; Platform        |
| By Tue 26 May                 | Keys due, two business days after signing (Mon 25 May is Memorial Day). Run the tests listed in section 6.                                                                                          | Platform; Anthony Garcia checks |
| Thu 28 May, latest Fri 29 May | Confirm Halyard has our signed copy, then email the notice to Corvane and keep its acknowledgment. **Do not hold the notice past 29 May for tests that have not run.** Stop only if one has failed. | Carolyn Dubois                  |
| Mon 1 to Fri 12 June          | Finish the code changes (40 of the 44 hours): keys, audit-export, indexer, retries, dashboards.                                                                                                     | Platform                        |
| Mon 15 to Mon 22 June         | Run both providers side by side and compare answers. Test the switch back to Corvane. Move test systems on 16 June, and the indexer and audit-export on 18 June. Go or no-go on 22 June.            | Platform; Anthony Garcia checks |
| Tue 23 June                   | Move lot recording and QR checks to Halyard. Corvane stays ready until 30 June.                                                                                                                     | Platform                        |
| Wed 1 July                    | Halyard’s paid term starts. Remove the Corvane keys.                                                                                                                                                | Platform                        |

**Assumptions.** Halyard allows up to 30 days of free early access, so it runs from 1 June. Its proposal separately promises keys two business days after signing; if they come only on 1 June, the tests follow the notice. The plan needs about half of one engineer’s time from 1 to 12 June.

## PLT-2291\_evaluation\_workbook.xlsx

[Open the file](output/PLT-2291_evaluation_workbook.xlsx) · Excel workbook, 72 KB

**Sheet: Summary**

| Node provider evaluation, PLT-2291 |   |   |   |   |
|---|---|---|---|---|
| Granary Lot Registry. Evaluation basis PLT-EB-07 v1.2. Term 1 July 2026 to 30 June 2027. Figures at 14 May 2026. US dollars, excluding tax. |   |   |   |   |
| Highest score among vendors that pass every requirement | Halyard |   |   |   |
| Result | Corvane | Halyard | Quillstone | Where it comes from |
| Plan costed | Scale | Business | Base R100, Poly R50, Eth R25 | Costs |
| Mandatory requirements | Pass | Pass | Fail | Requirements |
| Recurring 12-month cost | 17779.1 | 13006.4 | 11160 | Costs, first-year total |
| One-time costs | 0 | 4048 | 4916 | Costs, first-year total |
| First-year total | 17779.1 | 17054.4 | 16076 | Costs, first-year total |
| T1 Success rate | 0.9919 | 0.9994 | 0.9991 | Trial |
| T2 p95 latency, ms | 122 | 149.5 | 106 | Trial |
| T3 Head freshness | 0.9751 | 0.9947 | 0.994 | Trial |
| Score out of 100 | 74.5733 | 94.2408 | Not scored | Scoring |
| How to use this workbook |   |   |   |   |
| Yellow cells with blue text are inputs. Prices, usage weights, growth, hours, scoring points and bands are all on the Inputs sheet. |   |   |   |   |
| Costs, scores and this page recalculate. Rate limits are rechecked against the new peak, and Quillstone’s tiers are picked again. |   |   |   |   |
| Requirement results other than M6 are judgements from the vendors’ documents. Change them on the Requirements sheet if the evidence changes. |   |   |   |   |
| Migration is our own staff time, not a payment to a vendor. |   |   |   |   |
| Sheets |   |   |   |   |
| Inputs | Every price, weight, rate and scoring rule, with its source |   |   |   |
| Requirements | 12 requirements for each vendor, with evidence and source |   |   |   |
| Costs | Each vendor month by month, one-time costs, payback, rate sizing |   |   |   |
| Forecast | Usage by line, July 2026 to June 2027 |   |   |   |
| Trial | Success rate, latency and freshness |   |   |   |
| Scoring | Points for each criterion |   |   |   |
| Sensitivity | Whether the result holds if an assumption is wrong |   |   |   |
| Trial latency | Samples behind the p95 figure |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Change only the yellow cells with blue text. Everything else in the workbook recalculates. US dollars, excluding tax. |   |   |   |   |   |
| 1. Forecast and migration |   |   |   |   |   |
| Item | Value |   |   | Unit | Source |
| Growth per month, compounded | 0.03 |   |   | per month | PLT-EB-07 s.2. Applies to every key except the indexer. |
| Baseline month | 2026-03-01 |   |   | month | PLT-EB-07 s.2 |
| First month of term | 2026-07-01 |   |   | month | PLT-EB-07 s.4 |
| Loaded cost of our own migration time | 92 |   |   | \$ per hour | PLT-EB-07 s.4 |
| Peak rate now: Base | 58 |   |   | requests/s | PLT-EB-07 s.2 |
| Peak rate now: Polygon PoS | 29 |   |   | requests/s | PLT-EB-07 s.2 |
| Peak rate now: Ethereum | 4 |   |   | requests/s | PLT-EB-07 s.2 |
| Peak rate now: combined | 91 |   |   | requests/s | Sum of the three. PLT-EB-07 s.2 states 91. |
| eth\_getLogs calls that replace one corvane\_getContractEvents | 5 |   |   | calls | Trial notes, last section |
| 2. Plan prices and terms: Corvane and Halyard |   |   |   |   |   |
| Item | Corvane Scale | Halyard Business | Halyard Team (not costed) | Unit | Source |
| Monthly fee | 1340 | 980 | 490 | \$ per month | Corvane quotation s.1; Halyard proposal, Plans |
| Units included each month | 1100 | 50 | 20 | million | Corvane compute units; Halyard credits. No rollover. |
| Overage | 0.85 | 14 | 22 | \$ per million | Pro rata. Same sources. |
| Rate limit, whole account | 500 | 300 | 100 | requests/s | Corvane quotation s.3; Halyard proposal, Plans |
| Setup fee | 0 | 0 |   | \$ one time | Corvane quotation s.1; Halyard proposal, below Plans |
| Annual prepayment discount on the monthly fee (not applied) | 0.06 | 0.1 |   |   | Corvane quotation s.1; Halyard proposal, below Plans |
| 3. Plan prices: Quillstone |   |   |   |   |   |
| Tier (per network, per month) | Rate, requests/s | Price, \$ |   |   | Source |
| R25 | 25 | 140 |   |   | Quillstone offer p.1. The workbook picks the lowest tier that covers the June 2027 peak. |
| R50 | 50 | 210 |   |   | Quillstone offer p.1 |
| R100 | 100 | 320 |   |   | Quillstone offer p.1 |
| R200 | 200 | 560 |   |   | Quillstone offer p.1 |
| R500 | 500 | 1150 |   |   | Quillstone offer p.1 |
| Add-on and setup | Price, \$ | Networks |   | Unit | Source |
| Archive state | 60 | 3 |   | \$ per network | Offer p.1; clarification 13. Three mainnets, per M2. Full price on Polygon. |
| Trace and debug methods | 40 | 2 |   | \$ per network | Offer p.1. Base and Polygon PoS, per M3 and actual use. |
| Account setup | 500 |   |   | \$ one time | Offer p.1 |
| 4. Usage weights: units charged per call |   |   |   |   |   |
| Method | Corvane, CU | Halyard, credits | Halyard calls per call today |   | Source |
| eth\_call (latest) | 26 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_call (archive) | 26 | 2 | 1 |   | Corvane: same weight at any depth. Halyard: 2 credits when over 128 blocks behind head. |
| eth\_getTransactionReceipt | 15 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_blockNumber | 10 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_chainId | 0 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_getBlockByNumber | 16 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_getLogs | 75 | 2 | 1 |   | Halyard: 2 credits at any depth, clarification 7. |
| eth\_subscribe:newHeads | 10 | 1 | 1 |   | Per message delivered. Halyard: clarification 8. |
| eth\_sendRawTransaction | 40 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_estimateGas | 20 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_getTransactionCount | 20 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| eth\_feeHistory | 10 | 1 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| debug\_traceTransaction | 170 | 10 | 1 |   | Corvane quotation s.2; Halyard proposal, Credits |
| corvane\_getContractEvents | 150 | 2 | 5 |   | Corvane only. Replaced by eth\_getLogs calls, at the eth\_getLogs weight. |
| 5. Migration hours |   |   |   |   |   |
| Work item | Corvane | Halyard | Quillstone | Unit | Source |
| Endpoints and keys, three environments | 0 | 6 | 6 | hours | Trial notes, Migration hours |
| audit-export: replace corvane\_getContractEvents, and tests | 0 | 16 | 16 | hours | Trial notes, Migration hours |
| indexer: WebSocket reconnect and resubscribe | 0 | 6 | 8 | hours | Trial notes, Migration hours |
| indexer: catch-up chunk size | 0 | 3 | 3 | hours | Trial notes, Migration hours |
| Retry and backoff, error code mapping | 0 | 4 | 6 | hours | Trial notes, Migration hours |
| Usage dashboards and alerts | 0 | 5 | 5 | hours | Trial notes, Migration hours |
| Parallel run, cutover, rollback test | 0 | 4 | 4 | hours | Trial notes, Migration hours |
| Total hours | 0 | 44 | 48 |   |   |
| 6. Contract terms used in scoring |   |   |   |   |   |
| Item | Corvane | Halyard | Quillstone | Unit | Source |

… (24 more rows in the original file)

**Sheet: Requirements**

| Mandatory requirements |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PLT-EB-07 s.3. Pass or fail on what is in production at signing. One fail rules a vendor out. |   |   |   |   |   |   |   |   |   |   |
| Ref | Requirement | Corvane | Evidence | Source | Halyard | Evidence | Source | Quillstone | Evidence | Source |
| M1 | Mainnets Base, Polygon PoS and Ethereum, and testnets Base Sepolia and Polygon Amoy, on one account | Pass | All three mainnets and both testnets in production on our account. | Corvane quotation CV-Q-26-0418 s.3; Clarifications log no. 1 | Pass | All three mainnets and Base Sepolia listed. Amoy is missing from the PDF, which is out of date. In production since January. | Halyard proposal HN-2026-137 p.2, Technical schedule; Clarifications log no. 5 | Pass | All three mainnets. Base Sepolia and Amoy included at 10 requests/s each. | Quillstone offer QS-004862 p.1 Coverage, p.2 FAQ; Clarifications log no. 11 |
| M2 | Archive state on all three mainnets, back to each contract’s deployment block (Polygon 47,912,338; Ethereum 18,214,902; Base 36,489,126) | Pass | From genesis on all three. Trial calls at Polygon block 47,950,000 and Base block 36,600,000 answered. | Corvane quotation CV-Q-26-0418 s.3; trial probe log | Pass | Full state from genesis on every mainnet. Trial calls at the same two blocks answered. | Halyard proposal HN-2026-137 p.2, Archive; trial probe log | Fail | Polygon state starts at block 60,000,000, which is 12,087,662 blocks after our contract was deployed. Every trial call at block 47,950,000 was refused. Full history is planned for Q4 2026 with no contract date; roadmap items do not count. | Quillstone offer QS-004862 p.1 Coverage note 1; Clarifications log no. 10; trial probe log; trial notes |
| M3 | debug\_traceTransaction with callTracer on Base and Polygon PoS | Pass | callTracer on Base and Polygon PoS. In use today. | Corvane quotation CV-Q-26-0418 s.3 | Pass | callTracer on Base and Polygon PoS. Not exercised in the trial. | Halyard proposal HN-2026-137 p.2, Debug | Pass | callTracer, as a paid add-on on each network. Not exercised in the trial. | Quillstone offer QS-004862 p.1 Coverage and trace note |
| M4 | eth\_getLogs over at least 2,000 blocks per call, with address filter, on Base and Polygon PoS | Pass | 10,000 blocks, or 10,000 results if that comes first. | Corvane quotation CV-Q-26-0418 s.3; trial probe log | Pass | 5,000 blocks. Address filter required above 500 blocks; we use one. | Halyard proposal HN-2026-137 p.2, eth\_getLogs; trial probe log | Pass | 3,000 blocks. | Quillstone offer QS-004862 p.1 Coverage; trial probe log |
| M5 | WebSocket eth\_subscribe for newHeads and logs on all three mainnets | Pass | newHeads and logs on all mainnets. | Corvane quotation CV-Q-26-0418 s.3 | Pass | newHeads and logs on every mainnet. Idle sockets close after 10 minutes. Not exercised in the trial. | Halyard proposal HN-2026-137 p.2, WebSocket | Pass | newHeads and logs on all three. Not exercised in the trial. | Quillstone offer QS-004862 p.1 Coverage |
| M6 | Rate limit at or above the June 2027 forecast peak on the plan or tier costed | Pass | Limit 500 requests/s across the account. Forecast peak 141.8. | Corvane quotation CV-Q-26-0418 s.3; Costs sheet, rate sizing | Pass | Business limit 300 requests/s across the account. Forecast peak 141.8. | Halyard proposal HN-2026-137 p.1, Plans; Costs sheet, rate sizing | Pass | Tier per network: Base R100 for 90.4, Polygon R50 for 45.2, Ethereum R25 for 6.2. | Quillstone offer QS-004862 p.1 tiers; Costs sheet, rate sizing |
| M7 | Uptime commitment of 99.9% or better per calendar month, with service credits | Pass | 99.9% per network. Credits of 10%, 25% and 50%, which we must claim within 30 days. | Corvane quotation CV-Q-26-0418 s.4 | Pass | 99.95% per network. Credits of 10%, 30% and 100%, applied automatically. | Halyard proposal HN-2026-137 p.2, Service level | Pass | 99.9%. Credit of 5% for each full 0.1% below, up to 50%. | Quillstone offer QS-004862 p.2 Service |
| M8 | SOC 2 Type II report with a period ending on or after 1 July 2025 | Pass | Period ended 31 December 2025. Read by Dana Franklin, unqualified opinion. | Corvane quotation CV-Q-26-0418 s.3; Clarifications log no. 14 | Pass | Period ended 30 September 2025. Read by Dana Franklin, unqualified opinion. Next report due December 2026. | Halyard proposal HN-2026-137 p.2, Audit; Clarifications log no. 14 | Pass | Period ended 31 March 2026. Read by Dana Franklin, unqualified opinion. | Quillstone offer QS-004862 p.2 Service; Clarifications log no. 14 |
| M9 | 24x7 support with first response to a Severity 1 within 60 minutes | Pass | 15 minutes, 24x7. | Corvane quotation CV-Q-26-0418 s.4 | Pass | 30 minutes, 24x7. | Halyard proposal HN-2026-137 p.2, Service level | Pass | 60 minutes, 24x7. | Quillstone offer QS-004862 p.2 Service |
| M10 | Separate API key per application, each with a method allow-list and an origin or IP allow-list | Pass | Up to 50 keys. Method, origin and IP allow-lists per key. | Corvane quotation CV-Q-26-0418 s.3 | Pass | Unlimited keys. Method allow-list plus origin or IP allow-list per key. | Halyard proposal HN-2026-137 p.1 Plans, p.2 Keys | Pass | Up to 25 keys. Method and IP allow-lists per key. | Quillstone offer QS-004862 p.2 FAQ; Clarifications log no. 12 |
| M11 | Request payloads kept no longer than 30 days | Pass | 7 days. | Clarifications log no. 2 | Pass | 14 days. Can be set to 0 on Business, on request, at no charge. | Clarifications log no. 6 (Halyard proposal HN-2026-137 p.2 refers to the privacy policy) | Pass | 24 hours. | Quillstone offer QS-004862 p.2 Service |
| M12 | Served from at least two US regions with automatic failover | Pass | Oregon and Virginia, automatic failover by health check. | Corvane quotation CV-Q-26-0418 s.3; Clarifications log no. 3 | Pass | Oregon and Virginia, active-active, automatic failover. | Halyard proposal HN-2026-137 p.2, Regions | Pass | Dallas, Oregon and Virginia. Traffic moves automatically when a site fails. | Quillstone offer QS-004862 p.2 Service |
|   | Overall | Pass | 12 of 12 met |   | Pass | 12 of 12 met |   | Fail | 11 of 12 met |   |

**Sheet: Costs**

| Costs |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each month is plan fee, plus add-ons, plus overage on that month’s forecast. US dollars, excluding tax. Monthly billing prices. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corvane, Scale plan | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 12 months |
| Compute units used, millions | 1113.26 | 1138.44 | 1164.38 | 1191.09 | 1218.61 | 1246.95 | 1276.14 | 1306.2 | 1337.17 | 1369.07 | 1401.93 | 1435.77 | 15199 |
| Compute units over the allowance, millions | 13.2596 | 38.4401 | 64.3759 | 91.0898 | 118.605 | 146.946 | 176.137 | 206.204 | 237.173 | 269.07 | 301.925 | 335.765 | 1998.99 |
| Plan fee | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 1340 | 16080 |
| Overage | 11.2707 | 32.6741 | 54.7195 | 77.4264 | 100.814 | 124.904 | 149.716 | 175.273 | 201.597 | 228.71 | 256.636 | 285.401 | 1699.14 |
| Total for the month | 1351.27 | 1372.67 | 1394.72 | 1417.43 | 1440.81 | 1464.9 | 1489.72 | 1515.27 | 1541.6 | 1568.71 | 1596.64 | 1625.4 | 17779.1 |
| Halyard, Business plan | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 12 months |
| Credits used, millions | 50.2261 | 51.4075 | 52.6242 | 53.8775 | 55.1684 | 56.498 | 57.8675 | 59.278 | 60.7309 | 62.2274 | 63.7688 | 65.3564 | 689.031 |
| Credits over the allowance, millions | 0.2261 | 1.4075 | 2.6242 | 3.8775 | 5.1684 | 6.498 | 7.8675 | 9.278 | 10.7309 | 12.2274 | 13.7688 | 15.3564 | 89.0307 |
| Plan fee | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 980 | 11760 |
| Overage | 3.1658 | 19.7045 | 36.7393 | 54.2851 | 72.3574 | 90.9718 | 110.145 | 129.893 | 150.233 | 171.184 | 192.763 | 214.989 | 1246.43 |
| Total for the month | 983.166 | 999.705 | 1016.74 | 1034.29 | 1052.36 | 1070.97 | 1090.14 | 1109.89 | 1130.23 | 1151.18 | 1172.76 | 1194.99 | 13006.4 |
| Quillstone, rate tiers | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 12 months |
| Base tier | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 320 | 3840 |
| Polygon PoS tier | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 210 | 2520 |
| Ethereum tier | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 140 | 1680 |
| Archive add-on | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 2160 |
| Trace add-on | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 960 |
| Total for the month | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 930 | 11160 |
| First-year total |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Corvane | Halyard | Quillstone |   |   |   |   |   |   |   |   |   |   |
| Recurring 12-month cost | 17779.1 | 13006.4 | 11160 |   |   |   |   |   |   |   |   |   |   |
| Vendor setup fee | 0 | 0 | 500 |   |   |   |   |   |   |   |   |   |   |
| Migration hours | 0 | 44 | 48 |   |   |   |   |   |   |   |   |   |   |
| Our own migration time | 0 | 4048 | 4416 |   |   |   |   |   |   |   |   |   |   |
| One-time costs | 0 | 4048 | 4916 |   |   |   |   |   |   |   |   |   |   |
| First-year total | 17779.1 | 17054.4 | 16076 |   |   |   |   |   |   |   |   |   |   |
| First-year total less Corvane | 0 | -724.712 | -1703.14 |   |   |   |   |   |   |   |   |   |   |
| Recurring cost less Corvane | 0 | -4772.71 | -6619.14 |   |   |   |   |   |   |   |   |   |   |
| Prepayment discount available, not applied | 964.8 | 1176 | None offered |   |   |   |   |   |   |   |   |   |   |
| Payback of moving to Halyard |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cumulative | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |   |
| Saving against Corvane to date, after one-time costs | -3679.9 | -3306.93 | -2928.95 | -2545.8 | -2157.35 | -1763.41 | -1363.84 | -958.462 | -547.099 | -129.573 | 294.301 | 724.712 |   |
| First month the move has paid for itself | 2027-05-01 |   |   |   |   |   |   |   |   |   |   |   |   |
| Migration hours at which the first-year saving is nil | 51.8773 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate sizing for June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Network | Peak now | June 2027 peak | Quillstone tier | Tier price |   |   |   |   |   |   |   |   |   |
| Base | 58 | 90.3621 | R100 | 320 |   |   |   |   |   |   |   |   |   |
| Polygon PoS | 29 | 45.1811 | R50 | 210 |   |   |   |   |   |   |   |   |   |
| Ethereum | 4 | 6.2319 | R25 | 140 |   |   |   |   |   |   |   |   |   |
| Combined | 91 | 141.775 |   |   |   |   |   |   |   |   |   |   |   |
| Combined limits: Corvane and Halyard Business, requests/s | 500 | 300 |   |   |   |   |   |   |   |   |   |   |   |
| Growth a month at which Halyard’s limit is reached by June 2027 |   | 0.0828 |   |   |   |   |   |   |   |   |   |   |   |
| Why not the cheaper Halyard plan (Team) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Halyard, Team plan | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | 12 months |
| Total for the month if it qualified | 1154.97 | 1180.96 | 1207.73 | 1235.31 | 1263.7 | 1292.96 | 1323.08 | 1354.12 | 1386.08 | 1419 | 1452.91 | 1487.84 | 15758.7 |
| Team fails M6: its 100 requests/s is below the June 2027 peak of 141.8. Team also fails M2, M3, M7 and M9 (Halyard proposal, Plans). It would also cost more than Business at this volume. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trial**

| Trial results, 20 to 26 April 2026 |   |   |   |   |
|---|---|---|---|---|
| 672 runs, every 15 minutes, from our own network in Oregon. Yellow counts are taken from the probe log; rates are formulas. |   |   |   |   |
| T1 Success rate | Corvane | Halyard | Quillstone | Note |
| Probes in the log | 5376 | 5376 | 5376 |   |
| Left out: our own network fault | 48 | 48 | 48 | Runs 229 to 234, 22 April, 09:00 to 10:15 UTC. Our NAT gateway was being replaced. Trial notes. |
| Left out: refused because the data is not held | 0 | 0 | 666 | Quillstone, archive calls on Polygon, error -32000. Covered by M2. |
| Probes counted | 5328 | 5328 | 4662 |   |
| Failed: Corvane outage, 24 April | 36 | 0 | 0 | Runs 441 to 449, HTTP 503 on Polygon. Counted, as PLT-EB-07 s.5 requires. |
| Failed: no response or timeout | 4 | 1 | 1 |   |
| Failed: HTTP 502 | 2 | 2 | 1 |   |
| Failed: rate limited, error -32005 | 1 | 0 | 2 |   |
| Probes that succeeded | 5285 | 5325 | 4658 |   |
| T1 Success rate | 0.9919 | 0.9994 | 0.9991 | HTTP 200 and no RPC error, as a share of probes counted. |
| Base: probes counted | 2664 | 2664 | 2664 |   |
| Base: succeeded | 2661 | 2663 | 2661 |   |
| Base: success rate | 0.9989 | 0.9996 | 0.9989 |   |
| Polygon: probes counted | 2664 | 2664 | 1998 |   |
| Polygon: succeeded | 2624 | 2662 | 1997 |   |
| Polygon: success rate | 0.985 | 0.9992 | 0.9995 |   |
| T2 p95 latency, eth\_call at the latest block, ms | Corvane | Halyard | Quillstone | Note |
| Successful samples | 1321 | 1331 | 1331 |   |
| T2 p95 latency, Base and Polygon pooled | 122 | 149.5 | 106 | 95 in 100 calls were answered at least this fast. Excel PERCENTILE.INC. |
| p95, Base only | 117 | 147.75 | 104 |   |
| p95, Polygon only | 129.25 | 149.8 | 108 |   |
| Median, pooled | 65 | 80 | 57 |   |
| T3 Head freshness | Corvane | Halyard | Quillstone | Note |
| Successful eth\_blockNumber probes | 1323 | 1332 | 1332 |   |
| No more than 2 blocks behind | 1290 | 1325 | 1324 |   |
| T3 Head freshness | 0.9751 | 0.9947 | 0.994 | Share of checks where the vendor was within 2 blocks of the newest block seen. |
| Context: Corvane Polygon outage, 24 April | Value |   |   | Note |
| Start, UTC | 2026-04-24 13:52 |   |   | Corvane status page, quoted in the trial notes |
| End, UTC | 2026-04-24 16:07 |   |   |   |
| Length, minutes | 135 |   |   |   |
| Polygon uptime in April if nothing else failed | 0.9969 |   |   |   |
| Minutes allowed in a 30-day month at 99.9% | 43.2 |   |   |   |
| Checks | Corvane | Halyard | Quillstone |   |
| Base plus Polygon counted equals total | OK | OK | OK |   |
| Base plus Polygon succeeded equals total | OK | OK | OK |   |

**Sheet: Scoring**

| Scoring |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PLT-EB-07 s.6. Only vendors that pass all 12 mandatory requirements are scored. "Lowest" means lowest among those vendors. |   |   |   |   |   |   |
| Ref | Measure |   | Corvane | Halyard | Quillstone | Source |
|   | Passes all 12 requirements |   | Yes | Yes | No | Requirements sheet |
| C1 | First-year total cost |   | 17779.1 | 17054.4 | 16076 | Costs sheet |
| C2 | Success rate (T1) |   | 0.9919 | 0.9994 | 0.9991 | Trial sheet |
| C3 | p95 latency (T2), ms |   | 122 | 149.5 | 106 | Trial sheet |
| C4 | Head freshness (T3) |   | 0.9751 | 0.9947 | 0.994 | Trial sheet |
| C5 | Severity 1 response, minutes |   | 15 | 30 | 60 | Inputs sheet, section 6 |
| C6 | No vendor-specific method |   | No | Yes | Yes | Inputs sheet, section 6 |
| C6 | Can end on 60 days’ notice or less |   | No | Yes | Yes | Inputs sheet, section 6 |
| Ref | Criterion | Points | Corvane | Halyard | Quillstone | Rule |
| C1 | First-year total cost | 35 | 33.5733 | 35 | Not scored | Points x lowest cost / vendor’s cost |
| C2 | Success rate | 25 | 10 | 25 | Not scored | 99.9% or better: 25. 99.5% to under 99.9%: 18. 99.0% to under 99.5%: 10. Below: 0 |
| C3 | p95 latency | 15 | 15 | 12.2408 | Not scored | Points x lowest p95 / vendor’s p95 |
| C4 | Head freshness | 10 | 6 | 10 | Not scored | 99% or better: 10. 97% to under 99%: 6. Below 97%: 2 |
| C5 | Severity 1 first response | 10 | 10 | 7 | Not scored | 15 minutes or less: 10. 30 or less: 7. 60 or less: 4 |
| C6 | Portability | 5 | 0 | 5 | Not scored | Both true: 5. One true: 3. Neither: 0 |
|   | Total | 100 | 74.5733 | 94.2408 | Not scored |   |
| Helper rows: lowest cost and lowest p95 are taken from these. |   |   |   |   |   |   |
|   | Cost, if scored |   | 17779.1 | 17054.4 |   |   |
|   | p95, if scored |   | 122 | 149.5 |   |   |
|   | Highest score |   | Halyard |   |   |   |
|   | Lead over the next vendor, points |   | 19.6675 |   |   |   |

**Sheet: Sensitivity**

| Sensitivity: Corvane against Halyard |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Does the result hold if an assumption is wrong? Yellow cells are the assumption changed. Scores use the Scoring sheet rules. Shows n/a if either vendor fails a requirement. |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Growth per month | Halyard migration hours | Corvane outage probes left out | Corvane first-year cost | Halyard first-year cost | C1 Corvane | C1 Halyard | C2 Corvane | C2 Halyard | Total Corvane | Total Halyard | Higher score |
| Base case | 0.03 | 44 | 0 | 17779.1 | 17054.4 | 33.5733 | 35 | 10 | 25 | 74.5733 | 94.2408 | Halyard |
| Corvane’s 24 April outage left out | 0.03 | 44 | 36 | 17779.1 | 17054.4 | 33.5733 | 35 | 18 | 25 | 82.5733 | 94.2408 | Halyard |
| Halyard migration takes twice the hours | 0.03 | 88 | 0 | 17779.1 | 21102.4 | 35 | 29.4881 | 10 | 25 | 76 | 88.7289 | Halyard |
| No growth | 0 | 44 | 0 | 16080 | 15808 | 34.408 | 35 | 10 | 25 | 75.408 | 94.2408 | Halyard |
| Growth of 6% a month | 0.06 | 44 | 0 | 21154.4 | 19662.5 | 32.5317 | 35 | 10 | 25 | 73.5317 | 94.2408 | Halyard |
| All against Halyard: outage left out, double hours, no growth | 0 | 88 | 36 | 16080 | 19856 | 35 | 28.3441 | 18 | 25 | 84 | 87.5849 | Halyard |
| Monthly usage behind the cases, millions at baseline |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |   |   |   |   |   |
| Corvane compute units, indexer (flat) | 273.912 |   |   |   |   |   |   |   |   |   |   |   |
| Corvane compute units, everything that grows | 745.75 |   |   |   |   |   |   |   |   |   |   |   |
| Halyard credits, indexer (flat) | 10.8484 |   |   |   |   |   |   |   |   |   |   |   |
| Halyard credits, everything that grows | 34.9866 |   |   |   |   |   |   |   |   |   |   |   |
| Other checks |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Corvane | Halyard |   |   |   |   |   |   |   |   |   |   |
| Corvane success rate with the outage left out | 0.9987 |   |   |   |   |   |   |   |   |   |   |   |
| Cost of one backfill the size of March’s, at overage rates | 342.23 | 199.276 |   |   |   |   |   |   |   |   |   |   |
| Base case agrees with Scoring sheet | OK | OK |   |   |   |   |   |   |   |   |   |   |

**Sheet: Forecast**

| Forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Requests by line. Baseline is the plain average of February to April 2026. Usage weights come from Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month number from baseline |   |   |   |   |   |   |   |   |   | 4 | 5 | 6 | 7 | 8 | 9 |
| Growth factor |   |   |   |   |   |   |   |   |   | 1.1255 | 1.1593 | 1.1941 | 1.2299 | 1.2668 | 1.3048 |
| API key | Network | Method | Block tag | Feb 2026 | Mar 2026 | Apr 2026 | In baseline | Grows | Baseline | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 |
| verify-web | base-mainnet | eth\_blockNumber |   | 1450422 | 1501939 | 1574713 | Yes | Yes | 1,509,024.67 | 1,698,420.56 | 1,749,373.17 | 1,801,854.37 | 1,855,910.00 | 1,911,587.30 | 1,968,934.92 |
| verify-web | base-mainnet | eth\_call | latest | 13649409 | 14057829 | 14653847 | Yes | Yes | 14,120,361.67 | 15,892,591.46 | 16,369,369.20 | 16,860,450.28 | 17,366,263.78 | 17,887,251.70 | 18,423,869.25 |
| verify-web | base-mainnet | eth\_chainId |   | 840493 | 878750 | 912908 | Yes | Yes | 877384 | 987503 | 1,017,128.14 | 1,047,641.98 | 1,079,071.24 | 1,111,443.38 | 1,144,786.68 |
| verify-web | base-mainnet | eth\_getTransactionReceipt |   | 2013201 | 2098859 | 2205729 | Yes | Yes | 2,105,929.67 | 2,370,242.39 | 2,441,349.66 | 2,514,590.15 | 2,590,027.86 | 2,667,728.70 | 2,747,760.56 |
| verify-web | polygon-mainnet | eth\_blockNumber |   | 1413467 | 1502338 | 1545606 | Yes | Yes | 1487137 | 1,673,785.80 | 1,723,999.37 | 1,775,719.35 | 1,828,990.93 | 1,883,860.66 | 1,940,376.48 |
| verify-web | polygon-mainnet | eth\_call | latest | 8163078 | 8558144 | 9028383 | Yes | Yes | 8,583,201.67 | 9,660,469.09 | 9,950,283.17 | 10,248,791.66 | 10,556,255.41 | 10,872,943.07 | 11,199,131.37 |
| verify-web | polygon-mainnet | eth\_chainId |   | 513801 | 538300 | 552964 | Yes | Yes | 535022 | 602172 | 620237 | 638844 | 658009 | 677749 | 698082 |
| verify-web | polygon-mainnet | eth\_getTransactionReceipt |   | 1282737 | 1353136 | 1389484 | Yes | Yes | 1,341,785.67 | 1,510,191.59 | 1,555,497.34 | 1,602,162.26 | 1,650,227.12 | 1,699,733.94 | 1,750,725.96 |
| verify-web | ethereum-mainnet | eth\_call | latest | 332546 | 350617 | 369511 | Yes | Yes | 350891 | 394931 | 406779 | 418983 | 431552 | 444499 | 457834 |
| verify-web | ethereum-mainnet | eth\_getTransactionReceipt |   | 39089 | 41163 | 42737 | Yes | Yes | 40996.3 | 46141.7 | 47526 | 48951.8 | 50420.3 | 51932.9 | 53490.9 |
| anchor-svc | base-mainnet | eth\_estimateGas |   | 58943 | 61932 | 65021 | Yes | Yes | 61965.3 | 69742.5 | 71834.8 | 73989.8 | 76209.5 | 78495.8 | 80850.7 |
| anchor-svc | base-mainnet | eth\_feeHistory |   | 122829 | 128405 | 134444 | Yes | Yes | 128559 | 144695 | 149036 | 153507 | 158112 | 162855 | 167741 |
| anchor-svc | base-mainnet | eth\_getTransactionCount |   | 61976 | 64466 | 66889 | Yes | Yes | 64443.7 | 72531.9 | 74707.9 | 76949.1 | 79257.6 | 81635.3 | 84084.4 |
| anchor-svc | base-mainnet | eth\_getTransactionReceipt |   | 234618 | 243051 | 251989 | Yes | Yes | 243219 | 273746 | 281958 | 290417 | 299129 | 308103 | 317346 |
| anchor-svc | base-mainnet | eth\_sendRawTransaction |   | 59177 | 62066 | 64556 | Yes | Yes | 61933 | 69706.1 | 71797.3 | 73951.2 | 76169.8 | 78454.9 | 80808.5 |
| anchor-svc | ethereum-mainnet | eth\_estimateGas |   | 28 | 31 | 30 | Yes | Yes | 29.6667 | 33.3901 | 34.3918 | 35.4236 | 36.4863 | 37.5808 | 38.7083 |
| anchor-svc | ethereum-mainnet | eth\_getTransactionReceipt |   | 392 | 434 | 420 | Yes | Yes | 415.333 | 467.461 | 481.485 | 495.93 | 510.808 | 526.132 | 541.916 |
| anchor-svc | ethereum-mainnet | eth\_sendRawTransaction |   | 28 | 31 | 30 | Yes | Yes | 29.6667 | 33.3901 | 34.3918 | 35.4236 | 36.4863 | 37.5808 | 38.7083 |
| indexer | base-mainnet | eth\_getBlockByNumber | latest | 1209078 | 1338848 | 1294220 | Yes | No | 1,280,715.33 | 1,280,715.33 | 1,280,715.33 | 1,280,715.33 | 1,280,715.33 | 1,280,715.33 | 1,280,715.33 |
| indexer | base-mainnet | eth\_getLogs |   | 1206498 | 1337697 | 1293853 | Yes | No | 1,279,349.33 | 1,279,349.33 | 1,279,349.33 | 1,279,349.33 | 1,279,349.33 | 1,279,349.33 | 1,279,349.33 |
| indexer | base-mainnet | eth\_subscribe:newHeads |   | 1209541 | 1338932 | 1290152 | Yes | No | 1,279,541.67 | 1,279,541.67 | 1,279,541.67 | 1,279,541.67 | 1,279,541.67 | 1,279,541.67 | 1,279,541.67 |
| indexer | polygon-mainnet | eth\_getBlockByNumber | latest | 1151259 | 1275122 | 1233643 | Yes | No | 1220008 | 1220008 | 1220008 | 1220008 | 1220008 | 1220008 | 1220008 |
| indexer | polygon-mainnet | eth\_getLogs |   | 1151621 | 1274665 | 1234361 | Yes | No | 1,220,215.67 | 1,220,215.67 | 1,220,215.67 | 1,220,215.67 | 1,220,215.67 | 1,220,215.67 | 1,220,215.67 |
| indexer | polygon-mainnet | eth\_subscribe:newHeads |   | 1151089 | 1274532 | 1234175 | Yes | No | 1219932 | 1219932 | 1219932 | 1219932 | 1219932 | 1219932 | 1219932 |
| indexer | ethereum-mainnet | eth\_getBlockByNumber | latest | 200048 | 221847 | 214663 | Yes | No | 212186 | 212186 | 212186 | 212186 | 212186 | 212186 | 212186 |
| indexer | ethereum-mainnet | eth\_getLogs |   | 200180 | 221819 | 214786 | Yes | No | 212262 | 212262 | 212262 | 212262 | 212262 | 212262 | 212262 |
| indexer | ethereum-mainnet | eth\_subscribe:newHeads |   | 200465 | 221945 | 214658 | Yes | No | 212356 | 212356 | 212356 | 212356 | 212356 | 212356 | 212356 |
| audit-export | base-mainnet | corvane\_getContractEvents |   | 28320 | 31910 | 32377 | Yes | Yes | 30869 | 34743.3 | 35785.6 | 36859.2 | 37965 | 39103.9 | 40277 |
| audit-export | base-mainnet | debug\_traceTransaction |   | 16771 | 17856 | 18857 | Yes | Yes | 17828 | 20065.6 | 20667.5 | 21287.6 | 21926.2 | 22584 | 23261.5 |
| audit-export | base-mainnet | eth\_call | archive | 220927 | 237506 | 253698 | Yes | Yes | 237377 | 267170 | 275185 | 283441 | 291944 | 300702 | 309723 |
| audit-export | polygon-mainnet | corvane\_getContractEvents |   | 53617 | 59168 | 59318 | Yes | Yes | 57367.7 | 64567.8 | 66504.8 | 68500 | 70555 | 72671.6 | 74851.8 |
| audit-export | polygon-mainnet | debug\_traceTransaction |   | 24366 | 26409 | 27280 | Yes | Yes | 26018.3 | 29283.9 | 30162.4 | 31067.3 | 31999.3 | 32959.2 | 33948 |
| audit-export | polygon-mainnet | eth\_call | archive | 606144 | 617366 | 604702 | Yes | Yes | 609404 | 685890 | 706466 | 727660 | 749490 | 771975 | 795134 |
| audit-export | ethereum-mainnet | eth\_call | archive | 18829 | 19472 | 21173 | Yes | Yes | 19824.7 | 22312.8 | 22982.2 | 23671.7 | 24381.8 | 25113.3 | 25866.7 |
| ci | base-sepolia | eth\_call | latest | 139553 | 151118 | 151678 | Yes | Yes | 147450 | 165956 | 170935 | 176063 | 181344 | 186785 | 192388 |
| ci | base-sepolia | eth\_getLogs |   | 16410 | 18573 | 17804 | Yes | Yes | 17595.7 | 19804.1 | 20398.2 | 21010.1 | 21640.5 | 22289.7 | 22958.4 |
| ci | base-sepolia | eth\_getTransactionReceipt |   | 62147 | 67832 | 69304 | Yes | Yes | 66427.7 | 74764.9 | 77007.9 | 79318.1 | 81697.7 | 84148.6 | 86673 |
| ci | base-sepolia | eth\_sendRawTransaction |   | 19105 | 21523 | 22500 | Yes | Yes | 21042.7 | 23683.7 | 24394.2 | 25126 | 25879.8 | 26656.2 | 27455.9 |
| ci | polygon-amoy | eth\_call | latest | 78718 | 83675 | 88559 | Yes | Yes | 83650.7 | 94149.6 | 96974 | 99883.3 | 102880 | 105966 | 109145 |
| ci | polygon-amoy | eth\_getLogs |   | 9143 | 9522 | 9784 | Yes | Yes | 9483 | 10673.2 | 10993.4 | 11323.2 | 11662.9 | 12012.8 | 12373.2 |
| ci | polygon-amoy | eth\_getTransactionReceipt |   | 33504 | 35711 | 39400 | Yes | Yes | 36205 | 40749 | 41971.5 | 43230.7 | 44527.6 | 45863.4 | 47239.3 |
| ci | polygon-amoy | eth\_sendRawTransaction |   | 11305 | 11018 | 11600 | Yes | Yes | 11307.7 | 12726.9 | 13108.7 | 13501.9 | 13907 | 14324.2 | 14753.9 |
| backfill-0326 | polygon-mainnet | eth\_getBlockByNumber | latest |   | 3790442 |   | No | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| backfill-0326 | polygon-mainnet | eth\_getLogs |   |   | 4118306 |   | No | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| backfill-0326 | polygon-mainnet | eth\_getTransactionReceipt |   |   | 2206915 |   | No | No | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total requests |   |   |   | 39254872 | 51471220 | 42511806 |   |   | 41040745 | 45,170,509.39 | 46,281,527.70 | 47,425,876.57 | 48,604,555.89 | 49,818,595.60 | 51,069,056.50 |
| Backfill lines are shown for completeness and left out of the baseline. The indexer key is held flat. Both rules are in PLT-EB-07 s.2. Yellow cells are the usage export, unaltered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Trial latency**

| Trial latency samples |   |   |   |   |   |
|---|---|---|---|---|---|
| Latency in ms of every successful eth\_call probe at the latest block, in run order. Feeds T2 on the Trial sheet. |   |   |   |   |   |
| Corvane Base | Corvane Polygon | Halyard Base | Halyard Polygon | Quillstone Base | Quillstone Polygon |
| 65 | 45 | 66 | 66 | 61 | 48 |
| 65 | 59 | 37 | 48 | 45 | 58 |
| 34 | 33 | 100 | 136 | 63 | 27 |
| 34 | 100 | 119 | 71 | 34 | 34 |
| 46 | 87 | 111 | 91 | 63 | 39 |
| 33 | 36 | 55 | 75 | 40 | 37 |
| 76 | 58 | 84 | 48 | 67 | 56 |
| 53 | 38 | 97 | 50 | 79 | 65 |
| 53 | 48 | 61 | 57 | 44 | 52 |
| 63 | 64 | 29 | 62 | 52 | 75 |
| 40 | 69 | 99 | 60 | 69 | 58 |
| 60 | 79 | 150 | 177 | 60 | 46 |
| 40 | 60 | 138 | 32 | 99 | 74 |
| 57 | 51 | 47 | 62 | 53 | 61 |
| 64 | 62 | 62 | 140 | 36 | 58 |
| 74 | 41 | 53 | 65 | 103 | 43 |
| 28 | 94 | 83 | 33 | 45 | 72 |
| 90 | 143 | 115 | 105 | 48 | 67 |
| 33 | 66 | 82 | 47 | 43 | 23 |
| 40 | 37 | 53 | 90 | 44 | 33 |
| 50 | 32 | 64 | 95 | 58 | 61 |
| 39 | 76 | 55 | 115 | 33 | 33 |
| 57 | 44 | 86 | 89 | 63 | 47 |
| 84 | 43 | 90 | 78 | 31 | 58 |
| 56 | 49 | 88 | 85 | 43 | 76 |
| 58 | 51 | 61 | 47 | 40 | 44 |
| 45 | 60 | 51 | 49 | 49 | 54 |
| 35 | 88 | 52 | 72 | 45 | 61 |
| 37 | 45 | 57 | 129 | 64 | 51 |
| 101 | 48 | 48 | 121 | 72 | 58 |
| 38 | 55 | 109 | 52 | 24 | 61 |
| 85 | 106 | 68 | 73 | 48 | 45 |
| 56 | 52 | 79 | 64 | 60 | 55 |
| 62 | 54 | 58 | 63 | 62 | 50 |
| 57 | 53 | 114 | 83 | 39 | 47 |
| 47 | 63 | 60 | 70 | 78 | 33 |
| 88 | 51 | 58 | 36 | 35 | 63 |
| 48 | 41 | 94 | 49 | 48 | 83 |
| 73 | 56 | 89 | 87 | 56 | 75 |
| 55 | 128 | 92 | 45 | 104 | 77 |
| 49 | 102 | 90 | 119 | 56 | 57 |
| 67 | 36 | 78 | 72 | 62 | 44 |
| 108 | 70 | 37 | 77 | 44 | 53 |
| 55 | 70 | 41 | 124 | 97 | 37 |
| 51 | 121 | 97 | 69 | 74 | 64 |
| 60 | 80 | 73 | 169 | 52 | 66 |
| 34 | 40 | 87 | 78 | 45 | 88 |
| 101 | 72 | 73 | 115 | 46 | 42 |
| 55 | 57 | 43 | 141 | 100 | 34 |
| 53 | 160 | 75 | 60 | 62 | 130 |
| 76 | 129 | 79 | 141 | 37 | 85 |
| 96 | 48 | 218 | 84 | 64 | 82 |
| 81 | 60 | 66 | 51 | 62 | 31 |
| 93 | 63 | 85 | 64 | 44 | 41 |
| 116 | 48 | 42 | 79 | 53 | 59 |
| 58 | 74 | 104 | 83 | 56 | 74 |
| 84 | 64 | 78 | 72 | 86 | 59 |

… (609 more rows in the original file)
