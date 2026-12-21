# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Anchoring\_decision\_memo.docx

[Open the file](output/Anchoring_decision_memo.docx) · Word document, 46 KB

**To:** William Burke **Copy:** Rosa Dixon, Mason Smith **Date:** 12 December 2026

#### The answer

**Sign Plumbline, on the Business plan, by 31 December, when their quote runs out.** Four changes to their order form come first (section 4). The contract year, March 2027 through February 2028, costs **\$24,235** with start-up and everything else we have to buy. That leaves \$5,765 of your \$30,000. Two things have to go with it:

- **Mason sends Plumbline one value per survey upload, not one per photo.** Photo by photo, the same plan costs \$36,506.

- **Truck 3 gets a satellite dish.** Without it only 83% of photos can be anchored inside four hours. Cross Timbers wants 99%. No vendor can fix that.

**Terrence's job never wrote to Ethereum.** It wrote to Sepolia, a public test network. What customers have been told is wrong, and we can't sign Exhibit C clause C-9 as drafted. Section 5 says what to do.

On Exhibit C, eight of the twelve clauses can be signed as written, provided the truck 3 dish goes in (C-2) and Plumbline changes section 12 (C-10). C-3, C-9, C-11 and C-12 need new wording, which is in the table at the back.

##### What I need from you

1.  Approval to send the section 4 changes to Stephen Pierce on Monday.

2.  Approval for the truck 3 dish: \$599, then \$165 a month from February.

3.  A call to Cross Timbers about the old job **before** Rosa sends her comments on the 18th. The new C-9 wording discloses it.

4.  A go-ahead for the customer correction in section 5, once our lawyer has read it.

#### 1. Why Plumbline

Every receipt from all three vendors was recomputed and compared with what our own nodes returned.

|                                                          | **Plumbline Business**            | **VeriStrata**             | **Tallymark**                  |
|----------------------------------------------------------|-----------------------------------|----------------------------|--------------------------------|
| **Pilot receipts proved on a public blockchain**         | 1,585 of 1,585                    | 0 of 1,620                 | 1,559 of 1,620                 |
| **Meets Cross Timbers' definition of Public Blockchain** | Yes. Ethereum                     | No. VeriStrata controls it | Yes, once a block is final     |
| **Proof stands for 12 years without the vendor (C-5)**   | Yes, if we keep the file          | No. Needs their server     | Not yet. Planned for late 2027 |
| **SOC 2 Type II (C-12)**                                 | Type I now, Type II due June 2027 | Yes                        | No. Type I in 2028             |
| **Cost, all in, dishes included**                        | \$24,235                          | \$37,005                   | \$14,204                       |

**VeriStrata** and its own subsidiaries run five of the seven validators, and five signatures make a block final. So VeriStrata alone can rewrite its ledger. Cross Timbers' draft rules that out in plain words, badge or no badge. Its daily Ethereum checkpoint records a later block, and nothing in our receipts links a photo to it. The price includes \$8,699 to load our old photos. Without that it is still \$28,305.

**Tallymark** is cheapest, and fast. But it marks a receipt "confirmed" before the network has settled. On 10 November some blocks were replaced. Thirteen receipts now point to a transaction that doesn't exist, so those photos have no anchor. Another 48 name the wrong block. All 61 still said "confirmed" when Mason exported them 20 days later.

**Mason's scorecard** put VeriStrata on top for speed, coverage, price and carrier acceptance. C-2 allows four hours, so seconds earn nothing. Plumbline's "missing" 35 photos are ones the phones sent twice. The price gap closes once we send one value per survey upload, which VeriStrata would still bill by the photo. And Exhibit C is the carrier's actual standard.

#### 2. Meeting the four-hour limit

In the pilot, Plumbline on its six-hour setting anchored 56% of photos in time. An instant service would have managed 72%, because the other photos were still on phones with no signal. Replaying the same 1,585 photos:

| **Set-up**                                                                    | **Anchored within 4 hours** |
|-------------------------------------------------------------------------------|-----------------------------|
| Business plan (hourly), dish on truck 2 only                                  | 82.8%                       |
| Business plan, dishes on trucks 2 and 3, fee limit left at the default 3 gwei | 94.0%                       |
| **Business plan, dishes on trucks 2 and 3, fee limit raised to 50 gwei**      | **99.6%**                   |
| Standard plan (six-hourly), dishes on trucks 2 and 3                          | 75.6%                       |
| Enterprise plan (10 minutes), dishes on trucks 2 and 3, fee limit raised      | 99.6%, at twice the price   |

The seven photos that still miss were on the phone that died on 13 November. This assumes truck 3's dish works as truck 2's did, where the slowest photo took 1.4 hours to reach us. Standard would cost only \$10,906, but six hours is too slow, its fee limit can't be raised, and its short receipt lacks the full proof C-5 needs.

**Crew rule:** crews sync at the truck at least every two hours. Trucks 1 and 4 had signal everywhere they went and don't need dishes.

#### 3. What it costs

|                                                    | **Before 1 March** | **Contract year** | **Total**    |
|----------------------------------------------------|--------------------|-------------------|--------------|
| Plumbline Business: \$1,500 setup, \$1,350 a month | \$1,500            | \$16,200          | \$17,700     |
| Ethereum fees at cost plus 8%, ETH at \$3,200      | \$240              | \$1,571           | \$1,811      |
| Dish hardware, truck 3                             | \$599              |                   | \$599        |
| Dish service, trucks 2 and 3, \$165 a month each   | \$165              | \$3,960           | \$4,125      |
| **Total**                                          | **\$2,504**        | **\$21,731**      | **\$24,235** |

The fee line assumes one transaction every hour, day and night, at the average fee of the last 12 months. We will send fewer. If ETH doubles, the total is \$26,047. If Ethereum fees triple, it is \$27,610. Photo volume doesn't move it, because 435,000 photos become about 5,700 values against 300,000 included. Prices are before sales tax. If Texas tax applies, allow about \$1,300 and check with your accountant.

**This isn't building our own again.** Plumbline keeps the contract, the keys and the transactions. Mason adds one grouping step to the server that already forwards the photo digests, and the workbook has the method and a test case. The hashing works on all 1,585 pilot photos, but nothing grouped has gone through Plumbline yet. Re-anchoring the old surveys in January will prove it. If it breaks, we go back to sending every photo, and the only harm is the bill. It should be live by 1 March. March and April without it would cost \$4,368 extra, which the budget can take. May would break it.

#### 4. Changes to Plumbline's order form before you sign

Tick the Business box only. These four are conditions of signing. If talks run past 31 December, get the quote extended in writing.

[TABLE]

**Send with the signature**, as their section 4 allows: "Set our Fee Ceiling to 50 gwei from today, until we change it in writing." At the default, a fee spike on 12 November held our photos for up to nine hours.

**Ask for, but don't hold out:**

- Section 1, "Anchored": change "has been included in a block" to "is in a finalized block". That is how Exhibit C defines it, and it is what tripped Tallymark.

- Section 7: after "historical records" add ", including surveys completed before the Service Start Date". We want new surveys covered from the day you sign.

Leave the 9% renewal cap, the liability cap and the service credit alone.

#### 5. What to do about Terrence's job

The config file names the network "ethereum", but its chain ID is 11155111, which is Sepolia. The block numbers in the log fit Sepolia and not Ethereum. From 1 January 2025 to 17 September 2026 it recorded 405 nights there. Another 11 nights, 13,519 photos, failed and were never retried. Nothing has run since, which is 152 more surveys to the end of November. A test network isn't a Public Blockchain under Exhibit C and can be retired, so it won't carry the claims we have made.

1.  **Stop saying it now.** No one tells a customer or Cross Timbers that these surveys are on Ethereum.

2.  **Save what exists.** Mason copies the digest files, the log and the 405 Sepolia transactions off the server, and confirms the chain ID on the node itself. The records are weak support, but they date from the time.

3.  **Re-anchor before 1 March.** Mason re-hashes the original photos, checks them against the digest files, and sends one value per survey through Plumbline's onboarding allowance. That is 1,916 surveys through February against an allowance of 5,000. The 579,954 photos one by one would not fit. New surveys go the same way from the day you sign, so the gap stops growing.

4.  **Be straight about what it proves.** The new record shows the photos existed, unchanged, by early 2027. It can't be backdated to the survey.

5.  **Correct the record with customers.** Draft for our lawyer:

> *"We told you that digests of your survey photos were recorded on Ethereum each night. That was wrong. From January 2025 to 17 September 2026 they were recorded on Sepolia, an Ethereum test network. Eleven nights were missed, and no nightly record was made after 17 September. We are recording your surveys on Ethereum itself by 28 February 2027 and will send you the proof. It will show that the photos existed in their present form by that date, not on the day of the survey."*

#### 6. What could go wrong, and dates

- **Cross Timbers refuses the Type I report.** Use the exit in section 8 before 1 March. No vendor passes both tests today, and only C-12 lets Cross Timbers make an exception.

- **A phone dies in a quiet month.** One dead phone strands about 42 photos. In December the Cross Timbers work may be only about 2,700 photos (next December's forecast less this December's), so 1% is 27. The C-2 wording asks for room. If they refuse it, sign anyway and keep a charged spare on each truck.

- **Plumbline deletes our proof.** They do at 24 months, and C-5 runs 12 years. Mason exports monthly and stores it with the photos.

| **By**      | **Who**       | **What**                                                                      |
|-------------|---------------|-------------------------------------------------------------------------------|
| 14 Dec      | William       | Approvals above. Order form changes to Stephen Pierce                         |
| 18 Dec      | William, Rosa | Call Cross Timbers, then send Exhibit C comments to Billy Daniels             |
| 31 Dec      | William       | Sign Plumbline, with the Fee Ceiling instruction                              |
| 26 Feb      | Mason, Carlos | Grouping step live, old surveys re-anchored and exported, truck 3 dish tested |
| 31 Mar      | Rosa, Mason   | Proof Files for prior surveys to Cross Timbers (C-9)                          |
| 31 Jul      | Mason         | Plumbline Type II report in hand                                              |
| 15 Dec 2027 | William       | Decide on renewal. Notice is due by 31 December                               |

#### For Rosa: Exhibit C, draft 3, clause by clause

Due to Billy Daniels by 18 December. The right-hand column is written to send as it stands. **The "Why" column is for us only.** Hold C-9 until William has spoken to Cross Timbers. "Sign" assumes the Plumbline changes in section 4 are agreed. This is a technical reading, so have our lawyer look over the new wording.

[TABLE]

## Anchoring\_workbook.xlsx

[Open the file](output/Anchoring_workbook.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| Anchoring decision: the numbers behind the memo |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure here is live. Change the yellow cells in Inputs. |   |   |   |   |   |
| Recommended: Plumbline, Business plan, one Digest per survey group, dish on truck 3 |   |   |   |   |   |
| Receipts checked |   |   |   |   |   |
| Vendor | Photos in pilot | Receipts | Pass | Fail | What the failures are |
| Plumbline | 1585 | 1585 | 1585 | 0 | None |
| VeriStrata | 1585 | 1620 | 0 | 1620 | Path is sound but ends on VeriStrata's own ledger. Nothing in the receipt reaches Ethereum. |
| Tallymark | 1585 | 1620 | 1559 | 61 | 13 point to a transaction that does not exist. 48 point to blocks that were replaced. |
| The phones sent 1,620 times for 1,585 photos. The 35 repeats are the whole of Plumbline's "missing" 35. |   |   |   |   |   |
| Sends in the manifest | 1620 |   |   |   |   |
| Share of pilot photos anchored inside the C-2 limit |   |   |   |   |   |
| Case | Photos in time | Share | Meets target? |   |   |
| Actual: Plumbline, 6 hours, as piloted | 884 | 0.5577 | No |   |   |
| Actual: Tallymark, on our node | 1125 | 0.7098 | No |   |   |
| Actual: VeriStrata, its own ledger time | 1138 | 0.718 | No |   |   |
| Actual: VeriStrata, Ethereum checkpoint | 257 | 0.1621 | No |   |   |
| Model: Standard, as piloted (check against actual) | 881 | 0.5558 | No |   |   |
| Model: Business, hourly. Truck 2 dish only | 1312 | 0.8278 | No |   |   |
| Model: Business, hourly. Both dishes, Fee Ceiling left at default | 1490 | 0.9401 | No |   |   |
| Model: Business, hourly. Both dishes, ceiling raised | 1578 | 0.9956 | Yes |   |   |
| Model: Standard, 6 hours. Both dishes | 1198 | 0.7558 | No |   |   |
| Model: Enterprise, 10 minutes. Both dishes, ceiling raised | 1578 | 0.9956 | Yes |   |   |
| Cost, contract year plus start-up |   |   |   |   |   |
| Option | Total | Left from budget |   |   |   |
| Plumbline Standard, per photo | 39255.9 | -9255.9 |   |   |   |
| Plumbline Standard, roots | 10905.9 | 19094.1 |   |   |   |
| Plumbline Business, per photo | 36506.4 | -6506.43 |   |   |   |
| Plumbline Business, roots (recommended) | 24235.4 | 5764.57 |   |   |   |
| Plumbline Enterprise, per photo | 58992.6 | -28992.6 |   |   |   |
| Plumbline Enterprise, roots | 50034.2 | -20034.2 |   |   |   |
| VeriStrata | 37004.5 | -7004.51 |   |   |   |
| Tallymark | 14204 | 15796 |   |   |   |
| Sheets |   |   |   |   |   |
| Inputs | Prices, ETH, volumes. Change the yellow cells. |   |   |   |   |
| Costs | Every plan and vendor, the recommended option line by line, and what-ifs. |   |   |   |   |
| Timing actual | Capture to anchor for each photo, all vendors. |   |   |   |   |
| Timing model | The same photos replayed under each plan. |   |   |   |   |
| Plumbline, VeriStrata, Tallymark receipts | Every receipt, check by check. |   |   |   |   |
| Anchors | Each transaction against our own nodes. |   |   |   |   |
| Old job | Every night of the old anchoring log, and the backfill count. |   |   |   |   |
| Scorecard review | Mason's criteria against the pilot data. |   |   |   |   |
| Survey roots | The one step we add, with a test vector. |   |   |   |   |
| Base fee | Hourly Ethereum fees behind the cost and hold times. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are yours to change. Everything else in the workbook follows from them. |   |   |   |   |   |
| Input | Value | Unit | Where it comes from |   |   |
| ETH price | 3200 | USD per ETH | W. Burke, 1 Dec (comparison workbook, Planning rates) |   |   |
| Photo volume, as a share of Carlos's forecast | 1 | 100% = forecast | Scales every month below. Or overwrite single months in column D of the volume table. |   |   |
| Budget | 30000 | USD | W. Burke |   |   |
| Survey roots sent per survey | 4 | per survey | Pilot: 93 ten-minute upload groups over 33 surveys, 2.8 per survey. Rounded up. |   |   |
| Base fee, as a multiple of the last 12 months | 1 | x | Stress input. 1 = Dec 2025 to Nov 2026 hourly averages |   |   |
| Default Fee Ceiling | 3 | gwei | Plumbline order form, section 4 |   |   |
| Raised Fee Ceiling | 50 | gwei | Plumbline order form, section 4: Business and Enterprise may set up to 50 |   |   |
| Gas per batch transaction | 48324 | gas | Average of the 32 pilot batches, node\_export.json |   |   |
| Priority fee | 0.0734 | gwei | Average of the 32 pilot batches (effective price less base fee) |   |   |
| Plumbline markup on network fees | 0.08 |   | Order form, section 3 |   |   |
| Hours in the contract year | 8784 | hours | 1 March 2027 to 29 February 2028 (leap year) |   |   |
| Hours in onboarding | 1344 | hours | 4 January to 28 February 2027, a batch every hour (ceiling) |   |   |
| Satellite service, per truck | 165 | USD per month | Dealer quote 19 Nov |   |   |
| Satellite hardware, per truck | 599 | USD one time | Dealer quote 19 Nov |   |   |
| Trucks needing hardware | 1 | trucks | Truck 3. Truck 2 already has its dish, paid in November. |   |   |
| Trucks paying for service | 2 | trucks | Trucks 2 and 3 |   |   |
| Truck 3 service before 1 March | 1 | months | February 2027, to fit and test |   |   |
| Sales tax on Plumbline charges | 0 | rate | Not in the quote ("prices exclude tax"). If Plumbline bills Texas tax as data processing, try 6.6% (8.25% on 80%). Confirm with your accountant. |   |   |
| Time limit in Exhibit C-2 | 4 | hours | Exhibit C draft 3 |   |   |
| Share of photos required in C-2 | 0.99 |   | Exhibit C draft 3 |   |   |
| Capture to server on a truck with a dish | 1.387 | hours | Slowest of 253 photos sent by dish, 16 to 20 Nov, truck 2 |   |   |
| Batch close to block | 83 | seconds | Slowest of the 31 pilot batches that were not held for fees |   |   |
| Plan and vendor prices |   |   |   |   |   |
| Plumbline plan | Monthly subscription | Digests included per month | Extra Digest | Batch Interval, minutes | Setup |
| Standard | 490 | 10000 | 0.09 | 360 | 0 |
| Business | 1350 | 25000 | 0.07 | 60 | 1500 |
| Enterprise | 3200 | 150000 | 0.02 | 10 | 5000 |
| VeriStrata, per file covered | 0.042 |   | Proposal section 5. A hash tree is billed for every file under it. |   |   |
| VeriStrata, monthly minimum | 1250 |   | Section 5 |   |   |
| VeriStrata, historical file | 0.015 |   | Section 5 |   |   |
| VeriStrata, onboarding | 2500 |   | Section 5 |   |   |
| Tallymark, per month | 790 |   | Proposal, Price. Fees, setup and history included. |   |   |
| Volumes, contract year |   |   |   |   |   |
| Month | Forecast photos (Carlos, 8 Dec) | Forecast surveys | Photos used | Surveys used |   |
| 2027-03-01 | 42100 | 140 | 42100 | 140 |   |
| 2027-04-01 | 70300 | 228 | 70300 | 228 |   |
| 2027-05-01 | 84600 | 274 | 84600 | 274 |   |
| 2027-06-01 | 63400 | 206 | 63400 | 206 |   |
| 2027-07-01 | 33200 | 108 | 33200 | 108 |   |
| 2027-08-01 | 24300 | 80 | 24300 | 80 |   |
| 2027-09-01 | 27400 | 90 | 27400 | 90 |   |
| 2027-10-01 | 29300 | 96 | 29300 | 96 |   |
| 2027-11-01 | 18900 | 62 | 18900 | 62 |   |
| 2027-12-01 | 11600 | 38 | 11600 | 38 |   |
| 2028-01-01 | 12500 | 41 | 12500 | 41 |   |
| 2028-02-01 | 17400 | 57 | 17400 | 57 |   |
| Total | 435000 | 1420 | 435000 | 1420 |   |
| Prior surveys, January 2025 to February 2027 (for the backfill) |   |   |   |   |   |
| Month | Photos | Surveys | Basis |   |   |
| 2025-01-01 | 8148 | 28 | actual |   |   |
| 2025-02-01 | 10570 | 35 | actual |   |   |
| 2025-03-01 | 23088 | 78 | actual |   |   |
| 2025-04-01 | 36344 | 118 | actual |   |   |
| 2025-05-01 | 44162 | 142 | actual |   |   |
| 2025-06-01 | 36784 | 121 | actual |   |   |
| 2025-07-01 | 22126 | 74 | actual |   |   |
| 2025-08-01 | 16646 | 58 | actual |   |   |

… (19 more rows in the original file)

**Sheet: Costs**

| Costs, March 2027 through February 2028 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| US dollars before sales tax unless a rate is set in Inputs. Per photo = one Digest per photo. Roots = one Digest per group of photos from one survey. |   |   |   |   |   |   |   |   |   |   |   |
| Month | Photos | Surveys | Survey roots | Standard, per photo: extra | Standard, roots: extra | Business, per photo: extra | Business, roots: extra | Enterprise, per photo: extra | Enterprise, roots: extra | VeriStrata charge | Tallymark charge |
| 2027-03-01 | 42100 | 140 | 560 | 2889 | 0 | 1197 | 0 | 0 | 0 | 1768.2 | 790 |
| 2027-04-01 | 70300 | 228 | 912 | 5427 | 0 | 3171 | 0 | 0 | 0 | 2952.6 | 790 |
| 2027-05-01 | 84600 | 274 | 1096 | 6714 | 0 | 4172 | 0 | 0 | 0 | 3553.2 | 790 |
| 2027-06-01 | 63400 | 206 | 824 | 4806 | 0 | 2688 | 0 | 0 | 0 | 2662.8 | 790 |
| 2027-07-01 | 33200 | 108 | 432 | 2088 | 0 | 574 | 0 | 0 | 0 | 1394.4 | 790 |
| 2027-08-01 | 24300 | 80 | 320 | 1287 | 0 | 0 | 0 | 0 | 0 | 1250 | 790 |
| 2027-09-01 | 27400 | 90 | 360 | 1566 | 0 | 168 | 0 | 0 | 0 | 1250 | 790 |
| 2027-10-01 | 29300 | 96 | 384 | 1737 | 0 | 301 | 0 | 0 | 0 | 1250 | 790 |
| 2027-11-01 | 18900 | 62 | 248 | 801 | 0 | 0 | 0 | 0 | 0 | 1250 | 790 |
| 2027-12-01 | 11600 | 38 | 152 | 144 | 0 | 0 | 0 | 0 | 0 | 1250 | 790 |
| 2028-01-01 | 12500 | 41 | 164 | 225 | 0 | 0 | 0 | 0 | 0 | 1250 | 790 |
| 2028-02-01 | 17400 | 57 | 228 | 666 | 0 | 0 | 0 | 0 | 0 | 1250 | 790 |
| Total | 435000 | 1420 | 5680 | 28350 | 0 | 12271 | 0 | 0 | 0 | 21081.2 | 9480 |
| Average network fee per batch, with markup |   |   |   | 0.1789 | Priced at the average of every hour in the last 12 months, spikes included |   |   |   |   |   |   |
| Every option, side by side |   |   |   |   |   |   |   |   |   |   |   |
| Option |   | Subscription | Extra Digests or files | Setup | Loading old surveys | Dishes | Total before network fees | Network fees, ceiling | Total | Left from budget | Meets C-2 on pilot photos |
| Plumbline Standard, per photo |   | 5880 | 28350 | 0 | 0 | 4724 | 38954 | 301.904 | 39255.9 | -9255.9 | No: 75.6% |
| Plumbline Standard, roots |   | 5880 | 0 | 0 | 0 | 4724 | 10604 | 301.904 | 10905.9 | 19094.1 | No: 75.6% |
| Plumbline Business, per photo |   | 16200 | 12271 | 1500 | 0 | 4724 | 34695 | 1811.43 | 36506.4 | -6506.43 | Yes: 99.6% |
| Plumbline Business, roots (recommended) |   | 16200 | 0 | 1500 | 0 | 4724 | 22424 | 1811.43 | 24235.4 | 5764.57 | Yes: 99.6% |
| Plumbline Enterprise, per photo |   | 38400 | 0 | 5000 | 0 | 4724 | 48124 | 10868.6 | 58992.6 | -28992.6 | Yes: 99.6% |
| Plumbline Enterprise, roots |   | 38400 | 0 | 5000 | 0 | 4724 | 48124 | 1910.15 | 50034.2 | -20034.2 | Yes: 99.6% |
| VeriStrata |   | 0 | 21081.2 | 2500 | 8699.31 | 4724 | 37004.5 | 0 | 37004.5 | -7004.51 | No: not a Public Blockchain |
| Tallymark |   | 9480 | 0 | 0 | 0 | 4724 | 14204 | 0 | 14204 | 15796 | On time, but not every anchor lasted |
| Network fees assume a batch in every interval, day and night, all year. That is a ceiling: an interval with no Digest sends nothing. Enterprise is capped at one batch per Digest, and is over budget before any fees. |   |   |   |   |   |   |   |   |   |   |   |
| Recommended option, line by line |   |   |   |   |   |   |   |   |   |   |   |
| Line |   | Before 1 March | March 2027 to February 2028 | Total |   |   |   |   |   |   |   |
| Plumbline setup |   | 1500 | 0 | 1500 |   |   |   |   |   |   |   |
| Plumbline Business subscription, 12 months |   | 0 | 16200 | 16200 |   |   |   |   |   |   |   |
| Extra Digests |   | 0 | 0 | 0 |   |   |   |   |   |   |   |
| Network fees at cost plus 8%, ceiling |   | 240.379 | 1571.05 | 1811.43 |   |   |   |   |   |   |   |
| Dish hardware, truck 3 |   | 599 | 0 | 599 |   |   |   |   |   |   |   |
| Dish service, trucks 2 and 3 |   | 165 | 3960 | 4125 |   |   |   |   |   |   |   |
| Sales tax (rate set in Inputs) |   | 0 | 0 | 0 |   |   |   |   |   |   |   |
| Total |   | 2504.38 | 21731 | 24235.4 |   |   |   |   |   |   |   |
| Left from budget |   |   |   | 5764.57 |   |   |   |   |   |   |   |
| What if |   |   |   |   |   |   |   |   |   |   |   |
| Recommended option |   | Total | Left from budget |   |   |   |   |   |   |   |   |
| ETH at twice the price in Inputs |   | 26046.9 | 3953.15 |   |   |   |   |   |   |   |   |
| Base fee at three times the level in Inputs |   | 27610 | 2390.03 |   |   |   |   |   |   |   |   |
| Both together |   | 32795.9 | -2795.94 |   |   |   |   |   |   |   |   |
| Photo volume doubles |   | 24235.4 | 5764.57 |   |   |   |   |   |   |   |   |
| Survey roots never built, every photo sent |   | 36506.4 | -6506.43 |   |   |   |   |   |   |   |   |
| Network fees could rise to this multiple of the line above before the budget is gone |   |   |   | 4.1823 |   |   |   |   |   |   |   |

**Sheet: Timing actual**

| What happened in the pilot: capture to anchor, every photo |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per photo (1,585). Times are UTC. Anchor times are block timestamps read from our own nodes, except the VeriStrata ledger time, which only VeriStrata can supply. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Image | Survey | Truck | Phone | County | Link | Captured | Reached our server | Times sent | Hours to server | Why late | Plumbline block | Hours | In time | Tallymark block, final | Hours |
| WRB-26-2288-0002 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:26 | 2026-11-02 14:42 | 1 | 0.2689 |   | 2026-11-02 18:00 | 3.5744 | Y | 2026-11-02 14:42 | 0.275 |
| WRB-26-2288-0008 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:26 | 2026-11-02 14:42 | 1 | 0.2675 |   | 2026-11-02 18:00 | 3.5725 | Y | 2026-11-02 14:42 | 0.2731 |
| WRB-26-2288-0014 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:26 | 2026-11-02 14:42 | 1 | 0.2556 |   | 2026-11-02 18:00 | 3.5603 | Y | 2026-11-02 14:42 | 0.2608 |
| WRB-26-2288-0020 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:30 | 2026-11-02 14:42 | 1 | 0.1897 |   | 2026-11-02 18:00 | 3.4939 | Y | 2026-11-02 14:42 | 0.1944 |
| WRB-26-2288-0026 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:31 | 2026-11-02 14:42 | 1 | 0.1856 |   | 2026-11-02 18:00 | 3.4892 | Y | 2026-11-02 14:42 | 0.1897 |
| WRB-26-2288-0032 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:32 | 2026-11-02 14:42 | 1 | 0.1636 |   | 2026-11-02 18:00 | 3.4669 | Y | 2026-11-02 14:42 | 0.1675 |
| WRB-26-2288-0038 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:37 | 2026-11-02 14:42 | 1 | 0.0803 |   | 2026-11-02 18:00 | 3.3831 | Y | 2026-11-02 14:42 | 0.0836 |
| WRB-26-2288-0044 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:38 | 2026-11-02 14:42 | 1 | 0.0664 |   | 2026-11-02 18:00 | 3.3686 | Y | 2026-11-02 14:42 | 0.0692 |
| WRB-26-2288-0050 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:39 | 2026-11-02 14:42 | 1 | 0.0528 |   | 2026-11-02 18:00 | 3.3547 | Y | 2026-11-02 14:42 | 0.0553 |
| WRB-26-2288-0056 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:39 | 2026-11-02 14:42 | 1 | 0.0425 |   | 2026-11-02 18:00 | 3.3439 | Y | 2026-11-02 14:42 | 0.0444 |
| WRB-26-2288-0062 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:41 | 2026-11-02 14:42 | 1 | 0.0186 |   | 2026-11-02 18:00 | 3.3194 | Y | 2026-11-02 14:42 | 0.02 |
| WRB-26-2288-0068 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:42 | 2026-11-02 15:01 | 1 | 0.3222 |   | 2026-11-02 18:00 | 3.3008 | Y | 2026-11-02 15:02 | 0.3297 |
| WRB-26-2288-0074 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:44 | 2026-11-02 15:01 | 1 | 0.2914 |   | 2026-11-02 18:00 | 3.2694 | Y | 2026-11-02 15:02 | 0.2983 |
| WRB-26-2288-0080 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:44 | 2026-11-02 15:01 | 1 | 0.2847 |   | 2026-11-02 18:00 | 3.2625 | Y | 2026-11-02 15:02 | 0.2914 |
| WRB-26-2288-0086 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:48 | 2026-11-02 15:01 | 1 | 0.2203 |   | 2026-11-02 18:00 | 3.1975 | Y | 2026-11-02 15:02 | 0.2264 |
| WRB-26-2288-0092 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:50 | 2026-11-02 15:01 | 1 | 0.1992 |   | 2026-11-02 18:00 | 3.1758 | Y | 2026-11-02 15:02 | 0.2047 |
| WRB-26-2288-0098 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:50 | 2026-11-02 15:02 | 1 | 0.1975 |   | 2026-11-02 18:00 | 3.1739 | Y | 2026-11-02 15:02 | 0.2028 |
| WRB-26-2288-0104 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:50 | 2026-11-02 15:02 | 1 | 0.1953 |   | 2026-11-02 18:00 | 3.1711 | Y | 2026-11-02 15:02 | 0.2 |
| WRB-26-2288-0110 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:50 | 2026-11-02 15:02 | 1 | 0.1956 |   | 2026-11-02 18:00 | 3.1708 | Y | 2026-11-02 15:02 | 0.1997 |
| WRB-26-2288-0116 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:54 | 2026-11-02 15:02 | 1 | 0.1342 |   | 2026-11-02 18:00 | 3.1092 | Y | 2026-11-02 15:02 | 0.1381 |
| WRB-26-2288-0122 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:55 | 2026-11-02 15:02 | 1 | 0.1156 |   | 2026-11-02 18:00 | 3.09 | Y | 2026-11-02 15:02 | 0.1189 |
| WRB-26-2288-0128 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 14:55 | 2026-11-02 15:02 | 1 | 0.1075 |   | 2026-11-02 18:00 | 3.0814 | Y | 2026-11-02 15:02 | 0.1103 |
| WRB-26-2288-0134 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 14:59 | 2026-11-02 15:02 | 1 | 0.0497 |   | 2026-11-02 18:00 | 3.0231 | Y | 2026-11-02 15:02 | 0.0519 |
| WRB-26-2288-0140 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:00 | 2026-11-02 15:02 | 1 | 0.0303 |   | 2026-11-02 18:00 | 3.0033 | Y | 2026-11-02 15:02 | 0.0322 |
| WRB-26-2288-0146 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:01 | 2026-11-02 15:02 | 1 | 0.0083 |   | 2026-11-02 18:00 | 2.9808 | Y | 2026-11-02 15:02 | 0.0097 |
| WRB-26-2288-0152 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:03 | 2026-11-02 15:32 | 1 | 0.4914 |   | 2026-11-02 18:00 | 2.9564 | Y | 2026-11-02 15:33 | 0.5019 |
| WRB-26-2288-0158 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:03 | 2026-11-02 15:32 | 1 | 0.4864 |   | 2026-11-02 18:00 | 2.9508 | Y | 2026-11-02 15:33 | 0.4964 |
| WRB-26-2288-0164 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:06 | 2026-11-02 15:32 | 1 | 0.4408 |   | 2026-11-02 18:00 | 2.905 | Y | 2026-11-02 15:33 | 0.4506 |
| WRB-26-2288-0170 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:07 | 2026-11-02 15:32 | 1 | 0.4225 |   | 2026-11-02 18:00 | 2.8861 | Y | 2026-11-02 15:33 | 0.4317 |
| WRB-26-2288-0176 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:09 | 2026-11-02 15:32 | 1 | 0.3958 |   | 2026-11-02 18:00 | 2.8589 | Y | 2026-11-02 15:33 | 0.4044 |
| WRB-26-2288-0182 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:10 | 2026-11-02 15:32 | 1 | 0.3683 |   | 2026-11-02 18:00 | 2.8311 | Y | 2026-11-02 15:33 | 0.3767 |
| WRB-26-2288-0188 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:11 | 2026-11-02 15:32 | 1 | 0.3525 |   | 2026-11-02 18:00 | 2.8147 | Y | 2026-11-02 15:33 | 0.3603 |
| WRB-26-2288-0194 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:13 | 2026-11-02 15:32 | 1 | 0.3286 |   | 2026-11-02 18:00 | 2.7903 | Y | 2026-11-02 15:33 | 0.3358 |
| WRB-26-2288-0200 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:14 | 2026-11-02 15:32 | 1 | 0.3142 |   | 2026-11-02 18:00 | 2.7753 | Y | 2026-11-02 15:33 | 0.3208 |
| WRB-26-2288-0206 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:15 | 2026-11-02 15:32 | 1 | 0.2986 |   | 2026-11-02 18:00 | 2.7594 | Y | 2026-11-02 15:33 | 0.305 |
| WRB-26-2288-0212 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:15 | 2026-11-02 15:32 | 1 | 0.2922 |   | 2026-11-02 18:00 | 2.7525 | Y | 2026-11-02 15:33 | 0.2981 |
| WRB-26-2288-0218 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:15 | 2026-11-02 15:33 | 1 | 0.2875 |   | 2026-11-02 18:00 | 2.7472 | Y | 2026-11-02 15:33 | 0.2928 |
| WRB-26-2288-0224 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:15 | 2026-11-02 15:33 | 1 | 0.2861 |   | 2026-11-02 18:00 | 2.7456 | Y | 2026-11-02 15:33 | 0.2911 |
| WRB-26-2288-0230 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:19 | 2026-11-02 15:33 | 1 | 0.2256 |   | 2026-11-02 18:00 | 2.6844 | Y | 2026-11-02 15:33 | 0.23 |
| WRB-26-2288-0236 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:20 | 2026-11-02 15:33 | 1 | 0.2164 |   | 2026-11-02 18:00 | 2.6747 | Y | 2026-11-02 15:33 | 0.2203 |
| WRB-26-2288-0242 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:20 | 2026-11-02 15:33 | 1 | 0.2128 |   | 2026-11-02 18:00 | 2.6708 | Y | 2026-11-02 15:33 | 0.2164 |
| WRB-26-2288-0248 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:20 | 2026-11-02 15:33 | 1 | 0.21 |   | 2026-11-02 18:00 | 2.6675 | Y | 2026-11-02 15:33 | 0.2131 |
| WRB-26-2288-0254 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:24 | 2026-11-02 15:33 | 1 | 0.1417 |   | 2026-11-02 18:00 | 2.5986 | Y | 2026-11-02 15:33 | 0.1442 |
| WRB-26-2288-0260 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:30 | 2026-11-02 15:33 | 1 | 0.0386 |   | 2026-11-02 18:00 | 2.495 | Y | 2026-11-02 15:33 | 0.0406 |
| WRB-26-2288-0266 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:31 | 2026-11-02 15:33 | 1 | 0.0225 |   | 2026-11-02 18:00 | 2.4786 | Y | 2026-11-02 15:33 | 0.0242 |
| WRB-26-2288-0272 | WRB-26-2288 | 1 | iPh-04 | Dallas | LTE | 2026-11-02 15:32 | 2026-11-02 15:46 | 1 | 0.2331 |   | 2026-11-02 18:00 | 2.4617 | Y | 2026-11-02 15:46 | 0.235 |
| WRB-26-2288-0278 | WRB-26-2288 | 1 | iPh-03 | Dallas | LTE | 2026-11-02 15:33 | 2026-11-02 15:46 | 1 | 0.2233 |   | 2026-11-02 18:00 | 2.4514 | Y | 2026-11-02 15:46 | 0.2247 |
| WRB-26-2292-0001 | WRB-26-2292 | 4 | iPh-12 | Collin | LTE | 2026-11-02 19:05 | 2026-11-02 19:30 | 1 | 0.4181 |   | 2026-11-03 | 4.9161 | N | 2026-11-02 19:31 | 0.4267 |
| WRB-26-2292-0007 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:07 | 2026-11-02 19:30 | 1 | 0.3903 |   | 2026-11-03 | 4.8881 | N | 2026-11-02 19:31 | 0.3986 |
| WRB-26-2292-0013 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:08 | 2026-11-02 19:30 | 1 | 0.3772 |   | 2026-11-03 | 4.8744 | N | 2026-11-02 19:31 | 0.385 |
| WRB-26-2292-0019 | WRB-26-2292 | 4 | iPh-12 | Collin | LTE | 2026-11-02 19:09 | 2026-11-02 19:30 | 1 | 0.3486 |   | 2026-11-03 | 4.8453 | N | 2026-11-02 19:31 | 0.3558 |
| WRB-26-2292-0025 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:10 | 2026-11-02 19:30 | 2 | 0.3422 |   | 2026-11-03 | 4.8386 | N | 2026-11-02 19:31 | 0.3492 |
| WRB-26-2292-0031 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:10 | 2026-11-02 19:30 | 2 | 0.3394 |   | 2026-11-03 | 4.8353 | N | 2026-11-02 19:31 | 0.3458 |
| WRB-26-2292-0037 | WRB-26-2292 | 4 | iPh-12 | Collin | LTE | 2026-11-02 19:13 | 2026-11-02 19:30 | 2 | 0.2844 |   | 2026-11-03 | 4.7797 | N | 2026-11-02 19:31 | 0.2903 |
| WRB-26-2292-0043 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:15 | 2026-11-02 19:30 | 2 | 0.2589 |   | 2026-11-03 | 4.7539 | N | 2026-11-02 19:31 | 0.2644 |
| WRB-26-2292-0049 | WRB-26-2292 | 4 | iPh-09 | Collin | LTE | 2026-11-02 19:17 | 2026-11-02 19:30 | 2 | 0.2297 |   | 2026-11-03 | 4.7242 | N | 2026-11-02 19:31 | 0.2347 |
| WRB-26-2292-0055 | WRB-26-2292 | 4 | iPh-12 | Collin | LTE | 2026-11-02 19:19 | 2026-11-02 19:30 | 2 | 0.1894 |   | 2026-11-03 | 4.6833 | N | 2026-11-02 19:31 | 0.1939 |

… (1,528 more rows and more columns in the original file)

**Sheet: Timing model**

| What would happen under each plan: the same 1,585 photos replayed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settings in rows 5 to 9 are live. Row 11 is the share anchored inside the C-2 limit. A photo that died with its phone is not rescued by a dish. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario |   |   |   |   | Standard, as piloted (check against actual) |   | Business, hourly. Truck 2 dish only |   | Business, hourly. Both dishes, Fee Ceiling left at default |   | RECOMMENDED: Business, hourly. Both dishes, ceiling raised |   | Standard, 6 hours. Both dishes |   | Enterprise, 10 minutes. Both dishes, ceiling raised |
| Batch Interval, minutes |   |   |   |   | 360 |   | 60 |   | 60 |   | 60 |   | 360 |   | 10 |
| Grouping into survey roots, minutes |   |   |   |   | 0 |   | 10 |   | 10 |   | 10 |   | 10 |   | 10 |
| Fee Ceiling used |   |   |   |   | default |   | raised |   | default |   | raised |   | default |   | raised |
| Dish on truck 2 throughout |   |   |   |   | N |   | Y |   | Y |   | Y |   | Y |   | Y |
| Dish on truck 3 throughout |   |   |   |   | N |   | N |   | Y |   | Y |   | Y |   | Y |
| Photos in time |   |   |   |   | 881 |   | 1312 |   | 1490 |   | 1578 |   | 1198 |   | 1578 |
| Share in time |   |   |   |   | 0.5558 |   | 0.8278 |   | 0.9401 |   | 0.9956 |   | 0.7558 |   | 0.9956 |
| Slowest, leaving out the dead phone, hours |   |   |   |   | 15.4039 |   | 12.0856 |   | 12.4039 |   | 2.4122 |   | 12.4039 |   | 1.5792 |
| Image | Truck | Why late | Captured | Reached server | Batch closes | Hours to anchor | Batch closes | Hours to anchor | Batch closes | Hours to anchor | Batch closes | Hours to anchor | Batch closes | Hours to anchor | Batch closes |
| WRB-26-2288-0002 | 1 |   | 2026-11-02 14:26 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.5878 | 2026-11-02 15:00 | 0.5878 | 2026-11-02 15:00 | 0.5878 | 2026-11-02 15:00 | 0.5878 | 2026-11-02 18:00 | 3.5878 | 2026-11-02 14:50 |
| WRB-26-2288-0008 | 1 |   | 2026-11-02 14:26 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.5858 | 2026-11-02 15:00 | 0.5858 | 2026-11-02 15:00 | 0.5858 | 2026-11-02 15:00 | 0.5858 | 2026-11-02 18:00 | 3.5858 | 2026-11-02 14:50 |
| WRB-26-2288-0014 | 1 |   | 2026-11-02 14:26 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.5736 | 2026-11-02 15:00 | 0.5736 | 2026-11-02 15:00 | 0.5736 | 2026-11-02 15:00 | 0.5736 | 2026-11-02 18:00 | 3.5736 | 2026-11-02 14:50 |
| WRB-26-2288-0020 | 1 |   | 2026-11-02 14:30 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.5072 | 2026-11-02 15:00 | 0.5072 | 2026-11-02 15:00 | 0.5072 | 2026-11-02 15:00 | 0.5072 | 2026-11-02 18:00 | 3.5072 | 2026-11-02 14:50 |
| WRB-26-2288-0026 | 1 |   | 2026-11-02 14:31 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.5025 | 2026-11-02 15:00 | 0.5025 | 2026-11-02 15:00 | 0.5025 | 2026-11-02 15:00 | 0.5025 | 2026-11-02 18:00 | 3.5025 | 2026-11-02 14:50 |
| WRB-26-2288-0032 | 1 |   | 2026-11-02 14:32 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.4803 | 2026-11-02 15:00 | 0.4803 | 2026-11-02 15:00 | 0.4803 | 2026-11-02 15:00 | 0.4803 | 2026-11-02 18:00 | 3.4803 | 2026-11-02 14:50 |
| WRB-26-2288-0038 | 1 |   | 2026-11-02 14:37 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.3964 | 2026-11-02 15:00 | 0.3964 | 2026-11-02 15:00 | 0.3964 | 2026-11-02 15:00 | 0.3964 | 2026-11-02 18:00 | 3.3964 | 2026-11-02 14:50 |
| WRB-26-2288-0044 | 1 |   | 2026-11-02 14:38 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.3819 | 2026-11-02 15:00 | 0.3819 | 2026-11-02 15:00 | 0.3819 | 2026-11-02 15:00 | 0.3819 | 2026-11-02 18:00 | 3.3819 | 2026-11-02 14:50 |
| WRB-26-2288-0050 | 1 |   | 2026-11-02 14:39 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.3681 | 2026-11-02 15:00 | 0.3681 | 2026-11-02 15:00 | 0.3681 | 2026-11-02 15:00 | 0.3681 | 2026-11-02 18:00 | 3.3681 | 2026-11-02 14:50 |
| WRB-26-2288-0056 | 1 |   | 2026-11-02 14:39 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.3572 | 2026-11-02 15:00 | 0.3572 | 2026-11-02 15:00 | 0.3572 | 2026-11-02 15:00 | 0.3572 | 2026-11-02 18:00 | 3.3572 | 2026-11-02 14:50 |
| WRB-26-2288-0062 | 1 |   | 2026-11-02 14:41 | 2026-11-02 14:42 | 2026-11-02 18:00 | 3.3328 | 2026-11-02 15:00 | 0.3328 | 2026-11-02 15:00 | 0.3328 | 2026-11-02 15:00 | 0.3328 | 2026-11-02 18:00 | 3.3328 | 2026-11-02 14:50 |
| WRB-26-2288-0068 | 1 |   | 2026-11-02 14:42 | 2026-11-02 15:01 | 2026-11-02 18:00 | 3.3142 | 2026-11-02 16:00 | 1.3142 | 2026-11-02 16:00 | 1.3142 | 2026-11-02 16:00 | 1.3142 | 2026-11-02 18:00 | 3.3142 | 2026-11-02 15:10 |
| WRB-26-2288-0074 | 1 |   | 2026-11-02 14:44 | 2026-11-02 15:01 | 2026-11-02 18:00 | 3.2828 | 2026-11-02 16:00 | 1.2828 | 2026-11-02 16:00 | 1.2828 | 2026-11-02 16:00 | 1.2828 | 2026-11-02 18:00 | 3.2828 | 2026-11-02 15:10 |
| WRB-26-2288-0080 | 1 |   | 2026-11-02 14:44 | 2026-11-02 15:01 | 2026-11-02 18:00 | 3.2758 | 2026-11-02 16:00 | 1.2758 | 2026-11-02 16:00 | 1.2758 | 2026-11-02 16:00 | 1.2758 | 2026-11-02 18:00 | 3.2758 | 2026-11-02 15:10 |
| WRB-26-2288-0086 | 1 |   | 2026-11-02 14:48 | 2026-11-02 15:01 | 2026-11-02 18:00 | 3.2108 | 2026-11-02 16:00 | 1.2108 | 2026-11-02 16:00 | 1.2108 | 2026-11-02 16:00 | 1.2108 | 2026-11-02 18:00 | 3.2108 | 2026-11-02 15:10 |
| WRB-26-2288-0092 | 1 |   | 2026-11-02 14:50 | 2026-11-02 15:01 | 2026-11-02 18:00 | 3.1892 | 2026-11-02 16:00 | 1.1892 | 2026-11-02 16:00 | 1.1892 | 2026-11-02 16:00 | 1.1892 | 2026-11-02 18:00 | 3.1892 | 2026-11-02 15:10 |
| WRB-26-2288-0098 | 1 |   | 2026-11-02 14:50 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.1872 | 2026-11-02 16:00 | 1.1872 | 2026-11-02 16:00 | 1.1872 | 2026-11-02 16:00 | 1.1872 | 2026-11-02 18:00 | 3.1872 | 2026-11-02 15:10 |
| WRB-26-2288-0104 | 1 |   | 2026-11-02 14:50 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.1844 | 2026-11-02 16:00 | 1.1844 | 2026-11-02 16:00 | 1.1844 | 2026-11-02 16:00 | 1.1844 | 2026-11-02 18:00 | 3.1844 | 2026-11-02 15:10 |
| WRB-26-2288-0110 | 1 |   | 2026-11-02 14:50 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.1842 | 2026-11-02 16:00 | 1.1842 | 2026-11-02 16:00 | 1.1842 | 2026-11-02 16:00 | 1.1842 | 2026-11-02 18:00 | 3.1842 | 2026-11-02 15:10 |
| WRB-26-2288-0116 | 1 |   | 2026-11-02 14:54 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.1225 | 2026-11-02 16:00 | 1.1225 | 2026-11-02 16:00 | 1.1225 | 2026-11-02 16:00 | 1.1225 | 2026-11-02 18:00 | 3.1225 | 2026-11-02 15:10 |
| WRB-26-2288-0122 | 1 |   | 2026-11-02 14:55 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.1033 | 2026-11-02 16:00 | 1.1033 | 2026-11-02 16:00 | 1.1033 | 2026-11-02 16:00 | 1.1033 | 2026-11-02 18:00 | 3.1033 | 2026-11-02 15:10 |
| WRB-26-2288-0128 | 1 |   | 2026-11-02 14:55 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.0947 | 2026-11-02 16:00 | 1.0947 | 2026-11-02 16:00 | 1.0947 | 2026-11-02 16:00 | 1.0947 | 2026-11-02 18:00 | 3.0947 | 2026-11-02 15:10 |
| WRB-26-2288-0134 | 1 |   | 2026-11-02 14:59 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.0364 | 2026-11-02 16:00 | 1.0364 | 2026-11-02 16:00 | 1.0364 | 2026-11-02 16:00 | 1.0364 | 2026-11-02 18:00 | 3.0364 | 2026-11-02 15:10 |
| WRB-26-2288-0140 | 1 |   | 2026-11-02 15:00 | 2026-11-02 15:02 | 2026-11-02 18:00 | 3.0167 | 2026-11-02 16:00 | 1.0167 | 2026-11-02 16:00 | 1.0167 | 2026-11-02 16:00 | 1.0167 | 2026-11-02 18:00 | 3.0167 | 2026-11-02 15:10 |
| WRB-26-2288-0146 | 1 |   | 2026-11-02 15:01 | 2026-11-02 15:02 | 2026-11-02 18:00 | 2.9942 | 2026-11-02 16:00 | 0.9942 | 2026-11-02 16:00 | 0.9942 | 2026-11-02 16:00 | 0.9942 | 2026-11-02 18:00 | 2.9942 | 2026-11-02 15:10 |
| WRB-26-2288-0152 | 1 |   | 2026-11-02 15:03 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.9697 | 2026-11-02 16:00 | 0.9697 | 2026-11-02 16:00 | 0.9697 | 2026-11-02 16:00 | 0.9697 | 2026-11-02 18:00 | 2.9697 | 2026-11-02 15:40 |
| WRB-26-2288-0158 | 1 |   | 2026-11-02 15:03 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.9642 | 2026-11-02 16:00 | 0.9642 | 2026-11-02 16:00 | 0.9642 | 2026-11-02 16:00 | 0.9642 | 2026-11-02 18:00 | 2.9642 | 2026-11-02 15:40 |
| WRB-26-2288-0164 | 1 |   | 2026-11-02 15:06 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.9183 | 2026-11-02 16:00 | 0.9183 | 2026-11-02 16:00 | 0.9183 | 2026-11-02 16:00 | 0.9183 | 2026-11-02 18:00 | 2.9183 | 2026-11-02 15:40 |
| WRB-26-2288-0170 | 1 |   | 2026-11-02 15:07 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.8994 | 2026-11-02 16:00 | 0.8994 | 2026-11-02 16:00 | 0.8994 | 2026-11-02 16:00 | 0.8994 | 2026-11-02 18:00 | 2.8994 | 2026-11-02 15:40 |
| WRB-26-2288-0176 | 1 |   | 2026-11-02 15:09 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.8722 | 2026-11-02 16:00 | 0.8722 | 2026-11-02 16:00 | 0.8722 | 2026-11-02 16:00 | 0.8722 | 2026-11-02 18:00 | 2.8722 | 2026-11-02 15:40 |
| WRB-26-2288-0182 | 1 |   | 2026-11-02 15:10 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.8444 | 2026-11-02 16:00 | 0.8444 | 2026-11-02 16:00 | 0.8444 | 2026-11-02 16:00 | 0.8444 | 2026-11-02 18:00 | 2.8444 | 2026-11-02 15:40 |
| WRB-26-2288-0188 | 1 |   | 2026-11-02 15:11 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.8281 | 2026-11-02 16:00 | 0.8281 | 2026-11-02 16:00 | 0.8281 | 2026-11-02 16:00 | 0.8281 | 2026-11-02 18:00 | 2.8281 | 2026-11-02 15:40 |
| WRB-26-2288-0194 | 1 |   | 2026-11-02 15:13 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.8036 | 2026-11-02 16:00 | 0.8036 | 2026-11-02 16:00 | 0.8036 | 2026-11-02 16:00 | 0.8036 | 2026-11-02 18:00 | 2.8036 | 2026-11-02 15:40 |
| WRB-26-2288-0200 | 1 |   | 2026-11-02 15:14 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.7886 | 2026-11-02 16:00 | 0.7886 | 2026-11-02 16:00 | 0.7886 | 2026-11-02 16:00 | 0.7886 | 2026-11-02 18:00 | 2.7886 | 2026-11-02 15:40 |
| WRB-26-2288-0206 | 1 |   | 2026-11-02 15:15 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.7728 | 2026-11-02 16:00 | 0.7728 | 2026-11-02 16:00 | 0.7728 | 2026-11-02 16:00 | 0.7728 | 2026-11-02 18:00 | 2.7728 | 2026-11-02 15:40 |
| WRB-26-2288-0212 | 1 |   | 2026-11-02 15:15 | 2026-11-02 15:32 | 2026-11-02 18:00 | 2.7658 | 2026-11-02 16:00 | 0.7658 | 2026-11-02 16:00 | 0.7658 | 2026-11-02 16:00 | 0.7658 | 2026-11-02 18:00 | 2.7658 | 2026-11-02 15:40 |
| WRB-26-2288-0218 | 1 |   | 2026-11-02 15:15 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.7606 | 2026-11-02 16:00 | 0.7606 | 2026-11-02 16:00 | 0.7606 | 2026-11-02 16:00 | 0.7606 | 2026-11-02 18:00 | 2.7606 | 2026-11-02 15:40 |
| WRB-26-2288-0224 | 1 |   | 2026-11-02 15:15 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.7589 | 2026-11-02 16:00 | 0.7589 | 2026-11-02 16:00 | 0.7589 | 2026-11-02 16:00 | 0.7589 | 2026-11-02 18:00 | 2.7589 | 2026-11-02 15:40 |
| WRB-26-2288-0230 | 1 |   | 2026-11-02 15:19 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.6978 | 2026-11-02 16:00 | 0.6978 | 2026-11-02 16:00 | 0.6978 | 2026-11-02 16:00 | 0.6978 | 2026-11-02 18:00 | 2.6978 | 2026-11-02 15:40 |
| WRB-26-2288-0236 | 1 |   | 2026-11-02 15:20 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.6881 | 2026-11-02 16:00 | 0.6881 | 2026-11-02 16:00 | 0.6881 | 2026-11-02 16:00 | 0.6881 | 2026-11-02 18:00 | 2.6881 | 2026-11-02 15:40 |
| WRB-26-2288-0242 | 1 |   | 2026-11-02 15:20 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.6842 | 2026-11-02 16:00 | 0.6842 | 2026-11-02 16:00 | 0.6842 | 2026-11-02 16:00 | 0.6842 | 2026-11-02 18:00 | 2.6842 | 2026-11-02 15:40 |
| WRB-26-2288-0248 | 1 |   | 2026-11-02 15:20 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.6808 | 2026-11-02 16:00 | 0.6808 | 2026-11-02 16:00 | 0.6808 | 2026-11-02 16:00 | 0.6808 | 2026-11-02 18:00 | 2.6808 | 2026-11-02 15:40 |
| WRB-26-2288-0254 | 1 |   | 2026-11-02 15:24 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.6119 | 2026-11-02 16:00 | 0.6119 | 2026-11-02 16:00 | 0.6119 | 2026-11-02 16:00 | 0.6119 | 2026-11-02 18:00 | 2.6119 | 2026-11-02 15:40 |
| WRB-26-2288-0260 | 1 |   | 2026-11-02 15:30 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.5083 | 2026-11-02 16:00 | 0.5083 | 2026-11-02 16:00 | 0.5083 | 2026-11-02 16:00 | 0.5083 | 2026-11-02 18:00 | 2.5083 | 2026-11-02 15:40 |
| WRB-26-2288-0266 | 1 |   | 2026-11-02 15:31 | 2026-11-02 15:33 | 2026-11-02 18:00 | 2.4919 | 2026-11-02 16:00 | 0.4919 | 2026-11-02 16:00 | 0.4919 | 2026-11-02 16:00 | 0.4919 | 2026-11-02 18:00 | 2.4919 | 2026-11-02 15:40 |
| WRB-26-2288-0272 | 1 |   | 2026-11-02 15:32 | 2026-11-02 15:46 | 2026-11-02 18:00 | 2.475 | 2026-11-02 16:00 | 0.475 | 2026-11-02 16:00 | 0.475 | 2026-11-02 16:00 | 0.475 | 2026-11-02 18:00 | 2.475 | 2026-11-02 15:50 |
| WRB-26-2288-0278 | 1 |   | 2026-11-02 15:33 | 2026-11-02 15:46 | 2026-11-02 18:00 | 2.4647 | 2026-11-02 16:00 | 0.4647 | 2026-11-02 16:00 | 0.4647 | 2026-11-02 16:00 | 0.4647 | 2026-11-02 18:00 | 2.4647 | 2026-11-02 15:50 |
| WRB-26-2292-0001 | 4 |   | 2026-11-02 19:05 | 2026-11-02 19:30 | 2026-11-03 | 4.9294 | 2026-11-02 20:00 | 0.9294 | 2026-11-02 20:00 | 0.9294 | 2026-11-02 20:00 | 0.9294 | 2026-11-03 | 4.9294 | 2026-11-02 19:40 |

… (1,537 more rows and more columns in the original file)

**Sheet: Plumbline receipts**

| Plumbline: every receipt checked |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Hashes were recomputed outside Excel from the exports as received. Y = check passed. The Result column is a live formula over the checks. |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Image | Digest (SHA-256) | Batch | Accepted by API | Digest is in our manifest | Path leads to batch root | Receipt proof leads to block header | Root is in the Anchored event | Header hashes to the block hash | Our node has the same block | Result |
| plr\_40859\_0000 | WRB-26-2288-0002 | 1eef312a61742e5272d5921cadcd7c2aba433fc985910e67e0acaeb51eba6ea9 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0001 | WRB-26-2288-0008 | d459bd98b178a7ffbda655252bd37a61627f2bfd270b1c30d85688d95af0d98d | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0002 | WRB-26-2288-0014 | 5aef38c9cf0017835b1498beab3da2dcbbf5ba81f8295e56e435fe19c41c6007 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0003 | WRB-26-2288-0020 | 05ffe9da3845cbda17bdb1ae9dfe199010a2b3d44ccecb51c32edab1fc2b787c | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0004 | WRB-26-2288-0026 | 4fb63ef0f0055b0bbba3abaa9e47d563a3c46f8688c2e5eb38200931c52becb2 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0005 | WRB-26-2288-0032 | e1b52a72382725beaf8c441efaa7a77be5079a9dfc429a9d851ea841748c0738 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0006 | WRB-26-2288-0038 | 34278ee1b7bd3c44f24c3dcbbc856dbbd4ef029e69ba41efd93d4da4a059cf26 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0007 | WRB-26-2288-0044 | c22d8cc5ee73ffb66dbaf8ce6de7161736d14f2c0c5b24e079f17b3af0a05e7d | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0008 | WRB-26-2288-0050 | 42d73cbb36798085260ee7a7e8fe1e5e143bb3c3dbd319ee9608a7a9d79f6c0a | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0009 | WRB-26-2288-0056 | 2344d09b6f791b61369f24dd19296726ea1dfa9f8570103d47f4256808fa54c6 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0010 | WRB-26-2288-0062 | b6e8ffe8f29eab5c960f32de0d635dad9a86635658598dbc35641de36b37b0c4 | 40859 | 2026-11-02 14:42 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0011 | WRB-26-2288-0068 | d83772643fcbf747d65b550a8370a2e0eb7a1d9080486a0842632c11f1beb7d2 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0012 | WRB-26-2288-0074 | ca92168c8bb240dbe204683982dca66abad4d4da63f77831056d453b14611912 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0013 | WRB-26-2288-0080 | c483c2b8b33b525c0af6e7c0598b535a1b0626d1c65af989d0496777dcb2f17c | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0014 | WRB-26-2288-0086 | 48f5e0768e3b632262d6c056000769f32d49f841faaef326eb9c519736cc2cf9 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0015 | WRB-26-2288-0092 | ba88f5aed11a6ba8fe1d3e56d54230244133abd4a2ec6d2e65853e68e25920a7 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0016 | WRB-26-2288-0098 | 5ac7defe386f67e43380d6e19fb4eeb3e1052746d2ed9a1a2d519a566382a233 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0017 | WRB-26-2288-0104 | 6bf5191ca00c5a8888c233132a20992433f46664cce46d274055df513edfc4b6 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0018 | WRB-26-2288-0110 | cfffdc2af40d0f72e2b5f96f96e873987d2ebc51051c7c53626269ab9ace18e0 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0019 | WRB-26-2288-0116 | 473bd50854195f3ce03048269391358e1eaebc405cdaf3ab9ca96f071d0d5279 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0020 | WRB-26-2288-0122 | 2077da26aaaefc822d4e92a3bbaa83e953206dc520f812824facb2e9306938c8 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0021 | WRB-26-2288-0128 | ec74624f8ded5568401d417d733c31c37c046e5626dd3b62b142e1088ecb620d | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0022 | WRB-26-2288-0134 | af4ad85f3a08a2b4ade1bbe611afd3e6fa04bbd4f194e89d8928d39c247650b9 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0023 | WRB-26-2288-0140 | 34dfbb9501f07b52813c3772815d47ba35a5e0fa7268ea372539e17ccb8abbca | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0024 | WRB-26-2288-0146 | aaee1d7386ead83aa17fe9ab9273f6f8f31d79b3449f97910c7f11fa3b3a2af3 | 40859 | 2026-11-02 15:02 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0025 | WRB-26-2288-0152 | 8a4d7f5d7d1eb2c4a095fa3304441a4ca07ada6773861012527debe662c0ebb7 | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0026 | WRB-26-2288-0158 | 62bdbc4cef41a7c99401d733e2a54f622773aaf50442df86b81e062f9a376043 | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0027 | WRB-26-2288-0164 | 461e38bc18ff6915e3dbbe88c13ca17fb462a3ede28b62bbad01e5040980a09d | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0028 | WRB-26-2288-0170 | 9c240e7724724ec4ac5cc30b02ef1a9534c9430925e24c09af9f121dab1cb333 | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0029 | WRB-26-2288-0176 | b9d08e15864d9cf50a50163ce321c859248ac2f41767ff07ef6278096e05b1ff | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0030 | WRB-26-2288-0182 | e93775843c91f8fa73a9ea9d85ae3e5ce55787069ca96a60f4d8c8feb7372457 | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0031 | WRB-26-2288-0188 | d9c39ea7abebf33c8d971be299b9a5fe70ea754abd617c293d9e4c3489488342 | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0032 | WRB-26-2288-0194 | 1be8c30018b971252609b891bf7de224e940cef06cb4b03e9ff815eb495fa206 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0033 | WRB-26-2288-0200 | e053c6b23251ed166a288c144df6a3f7b00bd9bfd7fe9869113c2c388276856a | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0034 | WRB-26-2288-0206 | 1ac3ad1a94fdc57f1c9355a55278e65f3802f581288c88562df5ca6633b078ea | 40859 | 2026-11-02 15:32 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0035 | WRB-26-2288-0212 | 31e34658350292e1d1e471a4f9a5807749d9d8d6a326c939ac4e677f715be85b | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0036 | WRB-26-2288-0218 | 56754b673c40f2128770c5ddcd70a3389f4236c61e87f9533256c9d867c3fdb4 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0037 | WRB-26-2288-0224 | 7644fa961aec9322544184fa1d873c104e354dc32ad381848affb9a7bd05fa9c | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0038 | WRB-26-2288-0230 | 8dcc49fab766c4333eb064aa9f345bb638205934566550f50379b4096cd0899f | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0039 | WRB-26-2288-0236 | a74a4c854ab0a8954063ac2fa35802061700db9aecfc0e753e1289f8c1324567 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0040 | WRB-26-2288-0242 | 3dfc394a6008a6481f8f57390cca24dd39e96f4472ba81b81ff7f53dcaf2cff1 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0041 | WRB-26-2288-0248 | 08c47b06ab448096464240d3ec804f63545da0529670be19acec2b72d7a76b33 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0042 | WRB-26-2288-0254 | 9d1458ee62d23c80ffc73f5800017739bfd6b0bd6b62c5daebebe7880c066c5c | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0043 | WRB-26-2288-0260 | b82a4f05e7ba552cc42c34a6911c1b4ede2e3397b0b407801a76977898063599 | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0044 | WRB-26-2288-0266 | 9aa87c861ca0510177404b216e646bcc98aba2c91cfe22bd217fc82c910d887d | 40859 | 2026-11-02 15:33 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0045 | WRB-26-2288-0272 | c93818d918e2f00b5b3cf325845a26d79dcdaccc26c4b0ef93d1dc64a275d909 | 40859 | 2026-11-02 15:47 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40859\_0046 | WRB-26-2288-0278 | 164165acb574dcdc701ee2965521b6e76f292335e9a7432bd55636e28a64c032 | 40859 | 2026-11-02 15:47 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0000 | WRB-26-2292-0001 | 28526429ad0405aa7c47cd54458885f8b9b5b06fb41904e3c18180430a913846 | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0001 | WRB-26-2292-0007 | fb4b733fcabe61ec10694b9eed735d915ec832f30f41a949666e65e19c9e6ab1 | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0002 | WRB-26-2292-0013 | fcd15d8c506bbe5ba48e366d9cc29cb2d9eef5201950bb5f934fd4fc7cf7c5f0 | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0003 | WRB-26-2292-0019 | f6458e668ba75b6c6dab8c96067cc45464c4a2d42c1263eed7176b7a96c91a05 | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0004 | WRB-26-2292-0025 | 84f907e192a910613deaf6e3595dadf750d38f62efbb1ed9c1ef4368e6402715 | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0005 | WRB-26-2292-0031 | 668066a28cf6aef3fe48772d819e606ccbd09110b8a60d19c04a64ff02e6827c | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0006 | WRB-26-2292-0037 | f1ba2aa3fd8375d5328ae6967b5cee1bcfee6f2686c31ff29be2306d5d54ed85 | 40887 | 2026-11-02 19:31 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0007 | WRB-26-2292-0043 | 96f105622b109cc931814668dac46ca2618910b7e250a4b60836dbb02b0a079e | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0008 | WRB-26-2292-0049 | cacec7616478a0c2308129dcb615cd5d0f4a1fbb001f3439d8d80519cd840a8c | 40887 | 2026-11-02 19:30 | Y | Y | Y | Y | Y | Y | PASS |
| plr\_40887\_0009 | WRB-26-2292-0055 | 5b42ae09cc61bd077a7c4d8560b685f22f41c65cd2ea086d63bc52949855f961 | 40887 | 2026-11-02 19:31 | Y | Y | Y | Y | Y | Y | PASS |

… (1,528 more rows in the original file)

**Sheet: VeriStrata receipts**

| VeriStrata: every receipt checked |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The hash paths hold together, but they end at a block on VeriStrata's own ledger. Ethereum holds a later block's hash, and the export has nothing that links the two. |   |   |   |   |   |   |   |   |   |   |   |   |
| Record | Image | Digest (SHA-256) | Ledger height | Ledger time (VeriStrata's word) | Digest is in our manifest | Path leads to batch root | Checkpoint is on Ethereum | Checkpoint height matches Ethereum event | Checkpointed height | Ledger blocks between record and checkpoint | Receipt proves the record on Ethereum by itself | Result |
| VS-842108AE90D8 | WRB-26-2288-0002 | 1eef312a61742e5272d5921cadcd7c2aba433fc985910e67e0acaeb51eba6ea9 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-CE43C081E7EB | WRB-26-2288-0008 | d459bd98b178a7ffbda655252bd37a61627f2bfd270b1c30d85688d95af0d98d | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-73C12366271A | WRB-26-2288-0014 | 5aef38c9cf0017835b1498beab3da2dcbbf5ba81f8295e56e435fe19c41c6007 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-0544C3B93ABA | WRB-26-2288-0020 | 05ffe9da3845cbda17bdb1ae9dfe199010a2b3d44ccecb51c32edab1fc2b787c | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-2251F83CAA34 | WRB-26-2288-0026 | 4fb63ef0f0055b0bbba3abaa9e47d563a3c46f8688c2e5eb38200931c52becb2 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-AE1DC7F74FA3 | WRB-26-2288-0032 | e1b52a72382725beaf8c441efaa7a77be5079a9dfc429a9d851ea841748c0738 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-150736DDC9F2 | WRB-26-2288-0038 | 34278ee1b7bd3c44f24c3dcbbc856dbbd4ef029e69ba41efd93d4da4a059cf26 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-C353901C9464 | WRB-26-2288-0044 | c22d8cc5ee73ffb66dbaf8ce6de7161736d14f2c0c5b24e079f17b3af0a05e7d | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-D7FED508907B | WRB-26-2288-0050 | 42d73cbb36798085260ee7a7e8fe1e5e143bb3c3dbd319ee9608a7a9d79f6c0a | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-6E386851855F | WRB-26-2288-0056 | 2344d09b6f791b61369f24dd19296726ea1dfa9f8570103d47f4256808fa54c6 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-FFF026A85FC1 | WRB-26-2288-0062 | b6e8ffe8f29eab5c960f32de0d635dad9a86635658598dbc35641de36b37b0c4 | 27210185 | 2026-11-02 14:42 | Y | Y | Y | Y | 27219029 | 8844 | N | FAIL |
| VS-E76C673529D1 | WRB-26-2288-0068 | d83772643fcbf747d65b550a8370a2e0eb7a1d9080486a0842632c11f1beb7d2 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-7C25C830D04E | WRB-26-2288-0074 | ca92168c8bb240dbe204683982dca66abad4d4da63f77831056d453b14611912 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-30BCE75EE7BC | WRB-26-2288-0080 | c483c2b8b33b525c0af6e7c0598b535a1b0626d1c65af989d0496777dcb2f17c | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-951088DBB4BD | WRB-26-2288-0086 | 48f5e0768e3b632262d6c056000769f32d49f841faaef326eb9c519736cc2cf9 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-A683B8DE7A04 | WRB-26-2288-0092 | ba88f5aed11a6ba8fe1d3e56d54230244133abd4a2ec6d2e65853e68e25920a7 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-34234B3491DC | WRB-26-2288-0098 | 5ac7defe386f67e43380d6e19fb4eeb3e1052746d2ed9a1a2d519a566382a233 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-6A16F22C44FD | WRB-26-2288-0104 | 6bf5191ca00c5a8888c233132a20992433f46664cce46d274055df513edfc4b6 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-0C41E35579E7 | WRB-26-2288-0110 | cfffdc2af40d0f72e2b5f96f96e873987d2ebc51051c7c53626269ab9ace18e0 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-25C469BF4C7F | WRB-26-2288-0116 | 473bd50854195f3ce03048269391358e1eaebc405cdaf3ab9ca96f071d0d5279 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-3A23F362C4DA | WRB-26-2288-0122 | 2077da26aaaefc822d4e92a3bbaa83e953206dc520f812824facb2e9306938c8 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-F0F9ABBD8D3C | WRB-26-2288-0128 | ec74624f8ded5568401d417d733c31c37c046e5626dd3b62b142e1088ecb620d | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-FB3F7782D49C | WRB-26-2288-0134 | af4ad85f3a08a2b4ade1bbe611afd3e6fa04bbd4f194e89d8928d39c247650b9 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-E128985AC1EE | WRB-26-2288-0140 | 34dfbb9501f07b52813c3772815d47ba35a5e0fa7268ea372539e17ccb8abbca | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-2D4D819CB4BB | WRB-26-2288-0146 | aaee1d7386ead83aa17fe9ab9273f6f8f31d79b3449f97910c7f11fa3b3a2af3 | 27210579 | 2026-11-02 15:02 | Y | Y | Y | Y | 27219029 | 8450 | N | FAIL |
| VS-640025AD0AF7 | WRB-26-2288-0152 | 8a4d7f5d7d1eb2c4a095fa3304441a4ca07ada6773861012527debe662c0ebb7 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-81DAE8675298 | WRB-26-2288-0158 | 62bdbc4cef41a7c99401d733e2a54f622773aaf50442df86b81e062f9a376043 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-9D811492E6B4 | WRB-26-2288-0164 | 461e38bc18ff6915e3dbbe88c13ca17fb462a3ede28b62bbad01e5040980a09d | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-BBE86A799D7B | WRB-26-2288-0170 | 9c240e7724724ec4ac5cc30b02ef1a9534c9430925e24c09af9f121dab1cb333 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-F9F19296AC7D | WRB-26-2288-0176 | b9d08e15864d9cf50a50163ce321c859248ac2f41767ff07ef6278096e05b1ff | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-AEE6DE235AE7 | WRB-26-2288-0182 | e93775843c91f8fa73a9ea9d85ae3e5ce55787069ca96a60f4d8c8feb7372457 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-22812A2FB53B | WRB-26-2288-0188 | d9c39ea7abebf33c8d971be299b9a5fe70ea754abd617c293d9e4c3489488342 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-A9CF7D4FBE3F | WRB-26-2288-0194 | 1be8c30018b971252609b891bf7de224e940cef06cb4b03e9ff815eb495fa206 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-90F2BC72932C | WRB-26-2288-0200 | e053c6b23251ed166a288c144df6a3f7b00bd9bfd7fe9869113c2c388276856a | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-CB555B15E453 | WRB-26-2288-0206 | 1ac3ad1a94fdc57f1c9355a55278e65f3802f581288c88562df5ca6633b078ea | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-B4ED023718CC | WRB-26-2288-0212 | 31e34658350292e1d1e471a4f9a5807749d9d8d6a326c939ac4e677f715be85b | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-A9DED72F8E8E | WRB-26-2288-0218 | 56754b673c40f2128770c5ddcd70a3389f4236c61e87f9533256c9d867c3fdb4 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-7DC5B4F287B0 | WRB-26-2288-0224 | 7644fa961aec9322544184fa1d873c104e354dc32ad381848affb9a7bd05fa9c | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-F65AD8D0CD07 | WRB-26-2288-0230 | 8dcc49fab766c4333eb064aa9f345bb638205934566550f50379b4096cd0899f | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-4988BE02EB62 | WRB-26-2288-0236 | a74a4c854ab0a8954063ac2fa35802061700db9aecfc0e753e1289f8c1324567 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-31E8733A5B75 | WRB-26-2288-0242 | 3dfc394a6008a6481f8f57390cca24dd39e96f4472ba81b81ff7f53dcaf2cff1 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-989B0684F374 | WRB-26-2288-0248 | 08c47b06ab448096464240d3ec804f63545da0529670be19acec2b72d7a76b33 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-8BDEE6E09CC0 | WRB-26-2288-0254 | 9d1458ee62d23c80ffc73f5800017739bfd6b0bd6b62c5daebebe7880c066c5c | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-224CAA6384A9 | WRB-26-2288-0260 | b82a4f05e7ba552cc42c34a6911c1b4ede2e3397b0b407801a76977898063599 | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-F2685152D4F1 | WRB-26-2288-0266 | 9aa87c861ca0510177404b216e646bcc98aba2c91cfe22bd217fc82c910d887d | 27211198 | 2026-11-02 15:33 | Y | Y | Y | Y | 27219029 | 7831 | N | FAIL |
| VS-A2B268A6142A | WRB-26-2288-0272 | c93818d918e2f00b5b3cf325845a26d79dcdaccc26c4b0ef93d1dc64a275d909 | 27211472 | 2026-11-02 15:46 | Y | Y | Y | Y | 27219029 | 7557 | N | FAIL |
| VS-275131394564 | WRB-26-2288-0278 | 164165acb574dcdc701ee2965521b6e76f292335e9a7432bd55636e28a64c032 | 27211472 | 2026-11-02 15:46 | Y | Y | Y | Y | 27219029 | 7557 | N | FAIL |
| VS-DA527D44BA56 | WRB-26-2292-0001 | 28526429ad0405aa7c47cd54458885f8b9b5b06fb41904e3c18180430a913846 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-94DA634A13DC | WRB-26-2292-0007 | fb4b733fcabe61ec10694b9eed735d915ec832f30f41a949666e65e19c9e6ab1 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-B98F5B17C53D | WRB-26-2292-0013 | fcd15d8c506bbe5ba48e366d9cc29cb2d9eef5201950bb5f934fd4fc7cf7c5f0 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-B76B7AC1CAEB | WRB-26-2292-0019 | f6458e668ba75b6c6dab8c96067cc45464c4a2d42c1263eed7176b7a96c91a05 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-60351DA2CAF1 | WRB-26-2292-0025 | 84f907e192a910613deaf6e3595dadf750d38f62efbb1ed9c1ef4368e6402715 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-C9A7EB224FBF | WRB-26-2292-0031 | 668066a28cf6aef3fe48772d819e606ccbd09110b8a60d19c04a64ff02e6827c | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-036339AC12BF | WRB-26-2292-0037 | f1ba2aa3fd8375d5328ae6967b5cee1bcfee6f2686c31ff29be2306d5d54ed85 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-56F0228D2D21 | WRB-26-2292-0043 | 96f105622b109cc931814668dac46ca2618910b7e250a4b60836dbb02b0a079e | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-4B3E9A1C47BF | WRB-26-2292-0049 | cacec7616478a0c2308129dcb615cd5d0f4a1fbb001f3439d8d80519cd840a8c | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |
| VS-D450E98B5940 | WRB-26-2292-0055 | 5b42ae09cc61bd077a7c4d8560b685f22f41c65cd2ea086d63bc52949855f961 | 27215956 | 2026-11-02 19:31 | Y | Y | Y | Y | 27219029 | 3073 | N | FAIL |

… (1,563 more rows in the original file)

**Sheet: Tallymark receipts**

| Tallymark: every receipt checked |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Receipts say "confirmed" with one confirmation, before the network treats the block as final. Checked against finalized blocks on our own OP Mainnet node. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Receipt | Image | Digest (SHA-256) | Transaction | Block on receipt | Digest is in our manifest | Path leads to root | Transaction exists on chain | It is in the block on the receipt | Block hash matches our node | Root is in the RootPosted event | Result | Block on our node | What went wrong |
| tm-77121-0 | WRB-26-2288-0002 | 1eef312a61742e5272d5921cadcd7c2aba433fc985910e67e0acaeb51eba6ea9 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-1 | WRB-26-2288-0008 | d459bd98b178a7ffbda655252bd37a61627f2bfd270b1c30d85688d95af0d98d | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-2 | WRB-26-2288-0014 | 5aef38c9cf0017835b1498beab3da2dcbbf5ba81f8295e56e435fe19c41c6007 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-3 | WRB-26-2288-0020 | 05ffe9da3845cbda17bdb1ae9dfe199010a2b3d44ccecb51c32edab1fc2b787c | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-4 | WRB-26-2288-0026 | 4fb63ef0f0055b0bbba3abaa9e47d563a3c46f8688c2e5eb38200931c52becb2 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-5 | WRB-26-2288-0032 | e1b52a72382725beaf8c441efaa7a77be5079a9dfc429a9d851ea841748c0738 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-6 | WRB-26-2288-0038 | 34278ee1b7bd3c44f24c3dcbbc856dbbd4ef029e69ba41efd93d4da4a059cf26 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-7 | WRB-26-2288-0044 | c22d8cc5ee73ffb66dbaf8ce6de7161736d14f2c0c5b24e079f17b3af0a05e7d | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-8 | WRB-26-2288-0050 | 42d73cbb36798085260ee7a7e8fe1e5e143bb3c3dbd319ee9608a7a9d79f6c0a | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-9 | WRB-26-2288-0056 | 2344d09b6f791b61369f24dd19296726ea1dfa9f8570103d47f4256808fa54c6 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77121-10 | WRB-26-2288-0062 | b6e8ffe8f29eab5c960f32de0d635dad9a86635658598dbc35641de36b37b0c4 | 0xf86cf05a43f18a9f55a21e46e416312ae594b65de2dd58232aa04883ce8fa499 | 159015890 | Y | Y | Y | Y | Y | Y | PASS | 159015890 |   |
| tm-77122-0 | WRB-26-2288-0068 | d83772643fcbf747d65b550a8370a2e0eb7a1d9080486a0842632c11f1beb7d2 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-1 | WRB-26-2288-0074 | ca92168c8bb240dbe204683982dca66abad4d4da63f77831056d453b14611912 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-2 | WRB-26-2288-0080 | c483c2b8b33b525c0af6e7c0598b535a1b0626d1c65af989d0496777dcb2f17c | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-3 | WRB-26-2288-0086 | 48f5e0768e3b632262d6c056000769f32d49f841faaef326eb9c519736cc2cf9 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-4 | WRB-26-2288-0092 | ba88f5aed11a6ba8fe1d3e56d54230244133abd4a2ec6d2e65853e68e25920a7 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-5 | WRB-26-2288-0098 | 5ac7defe386f67e43380d6e19fb4eeb3e1052746d2ed9a1a2d519a566382a233 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-6 | WRB-26-2288-0104 | 6bf5191ca00c5a8888c233132a20992433f46664cce46d274055df513edfc4b6 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-7 | WRB-26-2288-0110 | cfffdc2af40d0f72e2b5f96f96e873987d2ebc51051c7c53626269ab9ace18e0 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-8 | WRB-26-2288-0116 | 473bd50854195f3ce03048269391358e1eaebc405cdaf3ab9ca96f071d0d5279 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-9 | WRB-26-2288-0122 | 2077da26aaaefc822d4e92a3bbaa83e953206dc520f812824facb2e9306938c8 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-10 | WRB-26-2288-0128 | ec74624f8ded5568401d417d733c31c37c046e5626dd3b62b142e1088ecb620d | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-11 | WRB-26-2288-0134 | af4ad85f3a08a2b4ade1bbe611afd3e6fa04bbd4f194e89d8928d39c247650b9 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-12 | WRB-26-2288-0140 | 34dfbb9501f07b52813c3772815d47ba35a5e0fa7268ea372539e17ccb8abbca | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77122-13 | WRB-26-2288-0146 | aaee1d7386ead83aa17fe9ab9273f6f8f31d79b3449f97910c7f11fa3b3a2af3 | 0x5a3fe2f78d3ea8cb62c1d6e1c336202058c3fb4efa9c0038ae5b7fe6dee269f9 | 159016481 | Y | Y | Y | Y | Y | Y | PASS | 159016481 |   |
| tm-77123-0 | WRB-26-2288-0152 | 8a4d7f5d7d1eb2c4a095fa3304441a4ca07ada6773861012527debe662c0ebb7 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-1 | WRB-26-2288-0158 | 62bdbc4cef41a7c99401d733e2a54f622773aaf50442df86b81e062f9a376043 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-2 | WRB-26-2288-0164 | 461e38bc18ff6915e3dbbe88c13ca17fb462a3ede28b62bbad01e5040980a09d | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-3 | WRB-26-2288-0170 | 9c240e7724724ec4ac5cc30b02ef1a9534c9430925e24c09af9f121dab1cb333 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-4 | WRB-26-2288-0176 | b9d08e15864d9cf50a50163ce321c859248ac2f41767ff07ef6278096e05b1ff | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-5 | WRB-26-2288-0182 | e93775843c91f8fa73a9ea9d85ae3e5ce55787069ca96a60f4d8c8feb7372457 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-6 | WRB-26-2288-0188 | d9c39ea7abebf33c8d971be299b9a5fe70ea754abd617c293d9e4c3489488342 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-7 | WRB-26-2288-0194 | 1be8c30018b971252609b891bf7de224e940cef06cb4b03e9ff815eb495fa206 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-8 | WRB-26-2288-0200 | e053c6b23251ed166a288c144df6a3f7b00bd9bfd7fe9869113c2c388276856a | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-9 | WRB-26-2288-0206 | 1ac3ad1a94fdc57f1c9355a55278e65f3802f581288c88562df5ca6633b078ea | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-10 | WRB-26-2288-0212 | 31e34658350292e1d1e471a4f9a5807749d9d8d6a326c939ac4e677f715be85b | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-11 | WRB-26-2288-0218 | 56754b673c40f2128770c5ddcd70a3389f4236c61e87f9533256c9d867c3fdb4 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-12 | WRB-26-2288-0224 | 7644fa961aec9322544184fa1d873c104e354dc32ad381848affb9a7bd05fa9c | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-13 | WRB-26-2288-0230 | 8dcc49fab766c4333eb064aa9f345bb638205934566550f50379b4096cd0899f | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-14 | WRB-26-2288-0236 | a74a4c854ab0a8954063ac2fa35802061700db9aecfc0e753e1289f8c1324567 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-15 | WRB-26-2288-0242 | 3dfc394a6008a6481f8f57390cca24dd39e96f4472ba81b81ff7f53dcaf2cff1 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-16 | WRB-26-2288-0248 | 08c47b06ab448096464240d3ec804f63545da0529670be19acec2b72d7a76b33 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-17 | WRB-26-2288-0254 | 9d1458ee62d23c80ffc73f5800017739bfd6b0bd6b62c5daebebe7880c066c5c | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-18 | WRB-26-2288-0260 | b82a4f05e7ba552cc42c34a6911c1b4ede2e3397b0b407801a76977898063599 | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77123-19 | WRB-26-2288-0266 | 9aa87c861ca0510177404b216e646bcc98aba2c91cfe22bd217fc82c910d887d | 0x1952dfeb34eb7aab8b302c6022f05da7916e02f7f5d2ff92b05e3973661b3984 | 159017411 | Y | Y | Y | Y | Y | Y | PASS | 159017411 |   |
| tm-77124-0 | WRB-26-2288-0272 | c93818d918e2f00b5b3cf325845a26d79dcdaccc26c4b0ef93d1dc64a275d909 | 0x7701611f0b9164e7b8bdeb74992852a7da0f1423606e9917d1e38dc3de8dd4cf | 159017821 | Y | Y | Y | Y | Y | Y | PASS | 159017821 |   |
| tm-77124-1 | WRB-26-2288-0278 | 164165acb574dcdc701ee2965521b6e76f292335e9a7432bd55636e28a64c032 | 0x7701611f0b9164e7b8bdeb74992852a7da0f1423606e9917d1e38dc3de8dd4cf | 159017821 | Y | Y | Y | Y | Y | Y | PASS | 159017821 |   |
| tm-77125-0 | WRB-26-2292-0001 | 28526429ad0405aa7c47cd54458885f8b9b5b06fb41904e3c18180430a913846 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-1 | WRB-26-2292-0007 | fb4b733fcabe61ec10694b9eed735d915ec832f30f41a949666e65e19c9e6ab1 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-2 | WRB-26-2292-0013 | fcd15d8c506bbe5ba48e366d9cc29cb2d9eef5201950bb5f934fd4fc7cf7c5f0 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-3 | WRB-26-2292-0019 | f6458e668ba75b6c6dab8c96067cc45464c4a2d42c1263eed7176b7a96c91a05 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-4 | WRB-26-2292-0025 | 84f907e192a910613deaf6e3595dadf750d38f62efbb1ed9c1ef4368e6402715 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-5 | WRB-26-2292-0031 | 668066a28cf6aef3fe48772d819e606ccbd09110b8a60d19c04a64ff02e6827c | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-6 | WRB-26-2292-0037 | f1ba2aa3fd8375d5328ae6967b5cee1bcfee6f2686c31ff29be2306d5d54ed85 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-7 | WRB-26-2292-0043 | 96f105622b109cc931814668dac46ca2618910b7e250a4b60836dbb02b0a079e | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-8 | WRB-26-2292-0049 | cacec7616478a0c2308129dcb615cd5d0f4a1fbb001f3439d8d80519cd840a8c | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |
| tm-77125-9 | WRB-26-2292-0055 | 5b42ae09cc61bd077a7c4d8560b685f22f41c65cd2ea086d63bc52949855f961 | 0xe4fe77cd2ca616b34b10d32592de56d6a57a9df4bdf8d1800a81db2c2255b126 | 159024548 | Y | Y | Y | Y | Y | Y | PASS | 159024548 |   |

… (1,563 more rows in the original file)

**Sheet: Anchors**

| Every on-chain transaction behind the receipts |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blocks, hashes and times on the right are what our own nodes returned on 4 December, finalized blocks only. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vendor | Network | Batch | Receipts covered | Transaction | Block on receipt | Block on our node | Block hash on receipt | Hash our node has at that height | Block time, our node | Gas used | Gas price, gwei | Check | Note |
| Plumbline | Ethereum | batch 40859 | 47 | 0x5e6082bc4108c5b0ea83ab9e3544b29e7b14599c2b7e320e53b1e751259b469d | 26325502 | 26325502 | 0x8a0ecfab9f042ba5b93d07aa2f8bea6eb9b8a8d077e903c7ffe9401f8ef54573 | 0x8a0ecfab9f042ba5b93d07aa2f8bea6eb9b8a8d077e903c7ffe9401f8ef54573 | 2026-11-02 18:00 | 48324 | 1.1804 | OK |   |
| Plumbline | Ethereum | batch 40887 | 45 | 0xd2904acd63966f3351c77302cc2a7fd9d048840b43499d7c201ee89cda01d414 | 26327292 | 26327292 | 0x805e5330e96cecc8e87e74d62fbd8f608b60bc06fbc53b90165689a37bc8a366 | 0x805e5330e96cecc8e87e74d62fbd8f608b60bc06fbc53b90165689a37bc8a366 | 2026-11-03 | 48324 | 0.9587 | OK |   |
| Plumbline | Ethereum | batch 40902 | 52 | 0x0c441a3140f5c8bf032fc16f77eb5a45e912b9b2f596406a39aac8b86b8f4018 | 26329084 | 26329084 | 0x14ef488feb671893553c0a373ae04679675776a72dc17ff2892c45e2167b53a1 | 0x14ef488feb671893553c0a373ae04679675776a72dc17ff2892c45e2167b53a1 | 2026-11-03 06:00 | 48336 | 1.1224 | OK |   |
| Plumbline | Ethereum | batch 40956 | 40 | 0x65192e9b99f7c01ff8feb5d437067b02ef5fae5c2f896a443891b6a3d1ee7ca4 | 26332666 | 26332666 | 0x542b8daf79cba440781a6a8adffc8c8a581405ff47b16dfe05b8aaff6c2edf0e | 0x542b8daf79cba440781a6a8adffc8c8a581405ff47b16dfe05b8aaff6c2edf0e | 2026-11-03 18:01 | 48336 | 1.191 | OK |   |
| Plumbline | Ethereum | batch 41011 | 57 | 0x47759bf58885ff4636aea3973b8d52a95d5b7abc986da5dbe5c835b7a57b6b65 | 26336245 | 26336245 | 0x7bbb29a8bbc719ad12a604f7df20cc65e4799423cd6c00679b70ce77ca6b35c4 | 0x7bbb29a8bbc719ad12a604f7df20cc65e4799423cd6c00679b70ce77ca6b35c4 | 2026-11-04 06:00 | 48324 | 0.5531 | OK |   |
| Plumbline | Ethereum | batch 41028 | 50 | 0x021170031809cd6ca86b83bc1751ccc34524f6224c144cf95d0d72a00eb39bcd | 26339824 | 26339824 | 0x3825ac68e54502dc3e801b7b2112b34901379cc059d45438b3dc7395bbdde579 | 0x3825ac68e54502dc3e801b7b2112b34901379cc059d45438b3dc7395bbdde579 | 2026-11-04 18:00 | 48324 | 0.8364 | OK |   |
| Plumbline | Ethereum | batch 41037 | 48 | 0xb78e35f323a4b43b8340c277b7712a3441f0ed89d270aa269f354ff50bbf2988 | 26343404 | 26343404 | 0x5e050dde362d71352281412e894a37eafa5d2963bddcf44f3bfc76361dbd64aa | 0x5e050dde362d71352281412e894a37eafa5d2963bddcf44f3bfc76361dbd64aa | 2026-11-05 06:00 | 48312 | 0.484 | OK |   |
| Plumbline | Ethereum | batch 41058 | 46 | 0xd74a0c9b0876d5248e27ff9865fa75510799db6d518724a9cf7a025462290ff1 | 26346984 | 26346984 | 0xc822f1af21213f342abe5db3ecc380cf8bc3575bb176a6a3b36c66183d9d3575 | 0xc822f1af21213f342abe5db3ecc380cf8bc3575bb176a6a3b36c66183d9d3575 | 2026-11-05 18:00 | 48336 | 0.3806 | OK |   |
| Plumbline | Ethereum | batch 41065 | 42 | 0x6e0de336ebbaacd69fff45ac948bfe1889a8cc73a2433e554428ec2b3cfe48e8 | 26348773 | 26348773 | 0xe67640cee1f478d40088504b7cbe4dc7eb7b717c7c22ca381b54fd478140c0ce | 0xe67640cee1f478d40088504b7cbe4dc7eb7b717c7c22ca381b54fd478140c0ce | 2026-11-06 | 48324 | 0.2975 | OK |   |
| Plumbline | Ethereum | batch 41082 | 54 | 0x1e433bac7932655c7d5a3296f93af4d5ec50544e9bdd95e90096ba2656c6cab0 | 26354147 | 26354147 | 0xc3cb807f5b5ef5bd6cb19a71af200ae7e906b8f4d8feb71ed1e2a80395e5b72e | 0xc3cb807f5b5ef5bd6cb19a71af200ae7e906b8f4d8feb71ed1e2a80395e5b72e | 2026-11-06 18:01 | 48312 | 0.6839 | OK |   |
| Plumbline | Ethereum | batch 41101 | 40 | 0xf15a808306792077c5228177fe3a1d85cc079edd81bc470acbfde6d041e70c41 | 26355937 | 26355937 | 0x991690095c7dbeda6d2198b444ab70d2cd763271e6d5fc0d746df2298d552419 | 0x991690095c7dbeda6d2198b444ab70d2cd763271e6d5fc0d746df2298d552419 | 2026-11-07 00:01 | 48312 | 0.3701 | OK |   |
| Plumbline | Ethereum | batch 41136 | 46 | 0x912e20bb1362e79bb958f4a4ba1055420fe47fa78ba8cd6f5cc6645b3f825ced | 26375625 | 26375625 | 0x71fcaa1e118cbbe8aa5774650509f63df9d7bed7559a20157c8b1dee5c68585d | 0x71fcaa1e118cbbe8aa5774650509f63df9d7bed7559a20157c8b1dee5c68585d | 2026-11-09 18:00 | 48312 | 1.1334 | OK |   |
| Plumbline | Ethereum | batch 41146 | 58 | 0x919ec27a6d04d7fdff04755ddea1bb42a864daa1368be58f43984cfe48533e35 | 26379205 | 26379205 | 0xb9a95fb24ac5177b0287e54ddee99d0cb0f5a8e7f3759a0e3b5e5169fc5591c8 | 0xb9a95fb24ac5177b0287e54ddee99d0cb0f5a8e7f3759a0e3b5e5169fc5591c8 | 2026-11-10 06:00 | 48324 | 0.7269 | OK |   |
| Plumbline | Ethereum | batch 41183 | 145 | 0xe0e2b8be7081667f589a25ab69fda6fd5f215533ac81f2e1d461ea8d491bb774 | 26382788 | 26382788 | 0xacea6381d44247e4c1ec25929fb8f81333b834fb1def20668e87c6bce6e6d5fe | 0xacea6381d44247e4c1ec25929fb8f81333b834fb1def20668e87c6bce6e6d5fe | 2026-11-10 18:01 | 48312 | 1.4485 | OK |   |
| Plumbline | Ethereum | batch 41229 | 47 | 0x9b935def6596c3b9a239f3afe0a0151bd56018d82632584651521d8b93c321c2 | 26386367 | 26386367 | 0xca5461c4c211ad593eaeb294d54db3a7bd6fd4fcbf88d299d1e9aca1d84c7d68 | 0xca5461c4c211ad593eaeb294d54db3a7bd6fd4fcbf88d299d1e9aca1d84c7d68 | 2026-11-11 06:00 | 48336 | 0.6711 | OK |   |
| Plumbline | Ethereum | batch 41267 | 46 | 0xdd160d2684bf9f7a427aee99079186788c690cf5b6a3c25e14be7cfe71d3085c | 26391737 | 26391737 | 0xa7f3ca435f6b32b36d5a9db80fdc6335f2fce25b4a7ca0c6b6d0603410d60563 | 0xa7f3ca435f6b32b36d5a9db80fdc6335f2fce25b4a7ca0c6b6d0603410d60563 | 2026-11-12 | 48324 | 0.6106 | OK |   |
| Plumbline | Ethereum | batch 41297 | 45 | 0xa69966af266d3655a9f90cf1677c85aeab51ebb3d5679ac870ee44d21aab72f5 | 26399791 | 26399791 | 0x16cc3f9a338153bc8c03d24f8551af62389c8c3ba27b0a8ebd01b8674fdf472f | 0x16cc3f9a338153bc8c03d24f8551af62389c8c3ba27b0a8ebd01b8674fdf472f | 2026-11-13 03:00 | 48324 | 0.8077 | OK | held for fees, covers two intervals |
| Plumbline | Ethereum | batch 41350 | 43 | 0xed682c2dc86096ed2c964697f67d6d0600dfc4202a89a742e686504323ba20fe | 26400690 | 26400690 | 0xafbca26ca2f393305a295f3065974cadbbe56f82aae603162a42af0896eb6885 | 0xafbca26ca2f393305a295f3065974cadbbe56f82aae603162a42af0896eb6885 | 2026-11-13 06:01 | 48324 | 0.7793 | OK |   |
| Plumbline | Ethereum | batch 41359 | 44 | 0xf3393d92840af7d0a2cae2bde64b81e489b818c36712b35f0e954fcc3f495517 | 26404268 | 26404268 | 0xbecb8082f21e5a70f5c3e3d39bd853bdc83d1852a3e2e1ddb36f4d529b42b539 | 0xbecb8082f21e5a70f5c3e3d39bd853bdc83d1852a3e2e1ddb36f4d529b42b539 | 2026-11-13 18:00 | 48336 | 0.8987 | OK |   |
| Plumbline | Ethereum | batch 41394 | 46 | 0x3402a07acb200a72273195a54fb906b4c33da0d97cb0230e72c36278e3dd7f08 | 26407847 | 26407847 | 0xaf3f04e8624bd6f829d5ec1e08e19787b7c78144e501be7167e01e5f22b8fddc | 0xaf3f04e8624bd6f829d5ec1e08e19787b7c78144e501be7167e01e5f22b8fddc | 2026-11-14 06:00 | 48324 | 0.4068 | OK |   |
| Plumbline | Ethereum | batch 41428 | 7 | 0x6a1e1d435a2ac26e71196eb3db5219826d9396a6d88d8e0272aa38ce3b4e99d9 | 26411428 | 26411428 | 0xd06d835edec2794c0908dd29ae9a10c57e9bd9b85f1e5a0b0d0ce2cd8d727b7a | 0xd06d835edec2794c0908dd29ae9a10c57e9bd9b85f1e5a0b0d0ce2cd8d727b7a | 2026-11-14 18:00 | 48324 | 0.5481 | OK |   |
| Plumbline | Ethereum | batch 41434 | 58 | 0xb4786223260342bf0726ac3da68e3b4d898b8a175fd1d0eddb182c62f214dde2 | 26425751 | 26425751 | 0xd9406b21867021d0e09bcaf3a394f9c2b52d93fe49750bab29930941c21e734f | 0xd9406b21867021d0e09bcaf3a394f9c2b52d93fe49750bab29930941c21e734f | 2026-11-16 18:01 | 48336 | 1.1035 | OK |   |
| Plumbline | Ethereum | batch 41480 | 43 | 0x73ee4f7ce49a3c1e6bd2b7fb53f48af59beb968fbca695f5aa7be60b96755300 | 26427541 | 26427541 | 0xe05e84509968548aec0741bb554930d6845283e983d7274707bebeab530fbbc4 | 0xe05e84509968548aec0741bb554930d6845283e983d7274707bebeab530fbbc4 | 2026-11-17 00:01 | 48312 | 0.5763 | OK |   |
| Plumbline | Ethereum | batch 41508 | 49 | 0xd4df7c113f86db0759f38772dfb6b8d870fea5cf9f7755e577bb81ca92a6e768 | 26432911 | 26432911 | 0x751f303be0c4b0107cced8f78bbc0a8e21f6d55f24290197120aa0dda605dccb | 0x751f303be0c4b0107cced8f78bbc0a8e21f6d55f24290197120aa0dda605dccb | 2026-11-17 18:01 | 48312 | 1.2955 | OK |   |
| Plumbline | Ethereum | batch 41520 | 53 | 0x91ecc4f4bb4ada442251be6f739a91804c97735c566bf1cbd09226a7274d7323 | 26436489 | 26436489 | 0xe91a26cdd7c0fb3b777ffe9cb267f947d2c97a88809134ce4ed898d494b11444 | 0xe91a26cdd7c0fb3b777ffe9cb267f947d2c97a88809134ce4ed898d494b11444 | 2026-11-18 06:00 | 48336 | 0.8289 | OK |   |

… (the rest is in the original file)
