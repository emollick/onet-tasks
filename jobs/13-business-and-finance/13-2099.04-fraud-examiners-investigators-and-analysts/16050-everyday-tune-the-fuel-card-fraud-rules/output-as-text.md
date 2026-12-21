# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fuel\_card\_rules\_v4.3.xlsx

[Open the file](output/fuel_card_rules_v4.3.xlsx) · Excel workbook, 17 KB

**Sheet: Rules**

| Fuel Card Exception Rules |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 4.3    Effective 10/1/2026    Owner: Loss Prevention (N. Grant)    Coded by: IT (T. Patel)    Approved: |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Name | Status | Severity | What it is after | Logic (as coded) | Setting 1 | Value 1 | Setting 2 | Value 2 | Fields used | Known false alarms | Last changed |
| R01 | Over-tank fill | Active | High | More diesel in one purchase than this truck can hold; a second vehicle or tank is being filled | PRODUCT = ULSD and GALLONS &gt; TANK\_GAL x MAX\_PCT / 100. TANK\_GAL is the purchasing UNIT's value in unit\_master. Blank TANK\_GAL does not alert. | MAX\_PCT | 105 |   |   | PRODUCT, GALLONS, UNIT, unit\_master.TANK\_GAL | None in the backtest. A wrong tank size in unit\_master would cause them. | v4.3 |
| R02 | Repeat fill | Active | High | Diesel bought in a short time adds up to more than the tank can hold; includes fills split into several swipes | PRODUCT = ULSD and at least one earlier ULSD purchase on the same UNIT &lt;= WINDOW\_HR hours before it, and sum of ULSD GALLONS on the UNIT over the trailing WINDOW\_HR hours, this one included, &gt; TANK\_GAL x MAX\_PCT / 100. All sites count, the same site included. TANK\_GAL is the UNIT's value in … | WINDOW\_HR | 12 | MAX\_PCT | 105 | PRODUCT, UNIT, TXN\_DT, GALLONS, unit\_master.TANK\_GAL | Driver fuels another company unit on a road call | v4.3 |
| R03 | Truck not at pump | Active | High | Skimmed or borrowed card; purchase made where the truck is not | TRUCK\_DIST\_MI &gt; MAX\_MI, any product. Blank distance does not alert. | MAX\_MI | 15 |   |   | TRUCK\_DIST\_MI | ELD unit down. Card loaned to another company unit (close as P). | v4.3 |
| R04 | Cash advance total | Active | Medium | Cash advances taken with no load expense behind them | PRODUCT = CASH and sum of CASH AMOUNT on the CARD over the trailing WINDOW\_DAY days, this one included, &gt; MAX\_USD | MAX\_USD | 500 | WINDOW\_DAY | 7 | PRODUCT, CARD, AMOUNT, TXN\_DT | Two or more real lumper fees in a week on grocery loads | v4.3 |
| R05 | Gasoline on tractor card | Active | High | Personal vehicle fueled on company card | PRODUCT = UNL |   |   |   |   | PRODUCT | None known | v3.0 |
| R06 | Night fill | Retired | Low | Large fills in the hours when reselling is least likely to be seen | PRODUCT = ULSD and time of TXN\_DT from 00:00 through 03:59 and GALLONS &gt;= MIN\_GAL | MIN\_GAL | 150 |   |   | PRODUCT, TXN\_DT, GALLONS | Night drivers | v4.3 |
| R07 | Over-tank reefer fill | Active | Medium | More reefer fuel than the trailer tank can hold | PRODUCT = ULSR and GALLONS &gt; MAX\_RF\_GAL | MAX\_RF\_GAL | 55 |   |   | PRODUCT, GALLONS | None in the backtest. A full tank reads up to about 53. | v4.3 |
| R08 | Reefer fuel, no reefer trailer | Active | Medium | Reefer diesel bought with no reefer trailer on the truck; it is going into another vehicle | PRODUCT = ULSR and (TRL\_TYPE is not R or TRL\_TYPE is blank). Any gallons. A blank TRL\_TYPE does alert. |   |   |   |   | PRODUCT, TRL\_TYPE | Not known yet; 11 alerts from the backtest have not been reviewed. Expect trailer swaps posted late in dispatch. | v4.3 |

**Sheet: Backtest**

| Backtest for v4.3    Purchases 6/1/2026 - 8/30/2026 (13 weeks)    Run September 2026 by N. Grant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left block: alerts as they fired under v4.2. Right block: the same purchases re-run with v4.3 rules. Cases in period: 17. Cases alerted under v4.2: 14. Under v4.3: 17. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Old setting | Alerts | Confirmed (C) | Policy (P) | False (F) | Open (O) | Closed | Yield (C / closed) | Cases touched | Cases only this rule caught | New setting | Alerts on re-run | Of those, C | Cases touched on re-run | Not reviewed before |
| R01 | 250 gal | 236 | 9 | 0 | 213 | 14 | 222 | 0.0405 | 2 | 1 | 105% of tank | 18 | 18 | 3 | 0 |
| R02 | 12 hr | 528 | 32 | 0 | 449 | 47 | 481 | 0.0665 | 7 | 3 | 12 hr / 105% of tank | 36 | 32 | 7 | 0 |
| R03 | 2 mi | 277 | 21 | 9 | 228 | 19 | 258 | 0.0814 | 5 | 1 | 15 mi | 42 | 21 | 5 | 0 |
| R04 | \$300 / 7 days | 254 | 10 | 0 | 229 | 15 | 239 | 0.0418 | 2 | 2 | \$500 / 7 days | 48 | 9 | 2 | 0 |
| R05 | n/a | 13 | 8 | 5 | 0 | 0 | 13 | 0.6154 | 1 | 1 | n/a | 13 | 8 | 1 | 0 |
| R06 | 150 gal | 365 | 3 | 0 | 341 | 21 | 344 | 0.0087 | 3 | 0 | Retired | 0 | 0 | 0 | 0 |
| R07 | 50 gal | 79 | 7 | 0 | 66 | 6 | 73 | 0.0959 | 1 | 1 | 55 gal | 7 | 7 | 1 | 0 |
| R08 | Not in v4.2 | 0 | 0 | 0 | 0 | 0 | 0 | n/a | 0 | 0 | n/a | 30 | 19 | 2 | 11 |
| Total |   | 1752 | 90 | 14 | 1526 | 122 | 1630 | 0.0552 |   |   |   | 194 | 114 |   | 11 |
| Per week |   | 134.769 |   |   |   |   |   |   |   |   |   | 14.9231 |   |   |   |
| Notes on the right block |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C counts purchases on the confirmed case list. That includes 9 for R01 (case 059) and 19 for R08 (cases 061 and 062) that never alerted under v4.2 but were reviewed in the cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The other 80 alerts on the re-run: 14 closed P, 52 closed F, 3 still open (all R04), 11 not reviewed (all R08). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By purchase week the re-run gives 8 to 29 alerts. Two weeks are over 20: 8/3 - 8/9 (25) and 8/10 - 8/16 (29). The other 11 are at 19 or fewer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Change log**

| Version | Effective | Rule | Change | Before | After | Reason | Made by | Approved by | Approved on |
|---|---|---|---|---|---|---|---|---|---|
| 3.0 | 2024-07-01 | R01 | New rule | - | 250 gal | First automated set. Sleepers all spec'd with 240 gal. | S. Choi | G. Hunter | 2024-06-21 |
| 3.0 | 2024-07-01 | R05 | New rule | - | UNL | First automated set | S. Choi | G. Hunter | 2024-06-21 |
| 4.0 | 2025-04-01 | R02 | New rule | - | 12 hr | Two resale cases in Q1 2025 | N. Grant | G. Hunter | 2025-03-26 |
| 4.0 | 2025-04-01 | R03 | New rule | - | 1 mi | ELD position now joined to fuel feed | N. Grant | G. Hunter | 2025-03-26 |
| 4.1 | 2025-10-01 | R04 | New rule | - | \$300 in 7 days | Cash limit raised on reefer cards for lumpers | N. Grant | G. Hunter | 2025-09-24 |
| 4.1 | 2025-10-01 | R06 | New rule | - | 00:00-03:59, 150 gal | Investigator request | N. Grant | G. Hunter | 2025-09-24 |
| 4.1 | 2025-10-01 | R07 | New rule | - | 50 gal | Reefer trailer tanks are 50 gal | N. Grant | G. Hunter | 2025-09-24 |
| 4.2 | 2026-04-01 | R03 | Retune | 1 mi | 2 mi | 402 alerts, mostly position rounding | N. Grant | G. Hunter | 2026-03-25 |
| 4.3 | 2026-10-01 | R01 | Retune | 250 gal | 105% of TANK\_GAL | 42 tractors with 300 gal tanks set it off on normal fills, and 250 gal was too high for day cabs (case 059). Now uses each truck's own tank size. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R02 | Retune | 12 hr, any gallons | 12 hr, total over 105% of TANK\_GAL | Roadhaven put a \$500 limit on each diesel swipe from 7/6/2026, so one fill is now two swipes. Team trucks also set it off. Now alerts only when the gallons in 12 hr exceed the tank. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R03 | Retune | 2 mi | 15 mi | Late ELD pings ran up to 11.2 mi. Nearest confirmed purchase 22.8 mi. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R04 | Retune | \$300 in 7 days | \$500 in 7 days | Ordinary lumper weeks passed \$300. Both cases reached \$625 on the second advance. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R06 | Retire | 00:00-03:59, 150 gal | Retired | 365 alerts and no case of its own, second tuning in a row. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R07 | Retune | 50 gal | 55 gal | Full tanks read up to 53 gal. Smallest confirmed purchase 68.13 gal. | N. Grant |   |   |
| 4.3 | 2026-10-01 | R08 | New rule | - | ULSR with no reefer trailer, blank included | Cases 061 and 062 tripped no v4.2 rule. | N. Grant |   |   |

**Sheet: Fields**

| Table | Field | Meaning |
|---|---|---|
| fuel\_txns | TXN\_ID | Network transaction number, one per swipe |
| fuel\_txns | TXN\_DT | Purchase time, Central |
| fuel\_txns | CARD | Last 6 of card. One live card per unit; the number changes when a card is blocked and reissued. |
| fuel\_txns | UNIT | Tractor number |
| fuel\_txns | DRIVER\_ID | ID keyed at the pump |
| fuel\_txns | SITE, CITY, ST | Truck stop. RH Roadhaven, CL Crossline, TP TransPoint, BB Big Bend, MW Midway |
| fuel\_txns | PRODUCT | ULSD tractor diesel; ULSR reefer diesel, tax exempt; DEF; UNL gasoline; CASH cash advance |
| fuel\_txns | GALLONS, PPG | Blank on CASH |
| fuel\_txns | AMOUNT | Dollars |
| fuel\_txns | TRL\_TYPE | Trailer on the tractor at purchase time, from dispatch. R reefer, V dry van, F flatbed, blank none (bobtail or not yet hooked in system) |
| fuel\_txns | TRUCK\_DIST\_MI | Miles from the pump to the last ELD ping. Blank when there is no ping within 2 hours. |
| unit\_master | UNIT | Joins to fuel\_txns |
| unit\_master | CARD | Card live on the unit now |
| unit\_master | FLEET | RF reefer, VN dry van, FB flatbed, DC day cab |
| unit\_master | TANK\_GAL | Total tractor tank size, nominal |
| unit\_master | SEATS | 2 = team truck |
| unit\_master | MAKE\_MODEL, MODEL\_YR, IN\_SERVICE, TERMINAL | Descriptive |
| Nightly job | Run time | 02:30 for the prior calendar day |
| Nightly job | Alerts | One alert per rule per purchase. A purchase can trip more than one rule. |
| Nightly job | What a rule can use | Any column in either table, and any purchase on the same unit or card in the prior 14 days |
| Equipment | Reefer trailers | All company reefer trailers have one 50 gal tank |
| Equipment | Tractor tanks | Day cabs 100, 120 or 150 gal. Sleepers 240 gal, except the 42 Kenworths 5001-5042 at 300 gal. Rules read TANK\_GAL. |
| Fuel network | Roadhaven swipe limit | \$500 on each diesel swipe from 7/6/2026. A full fill takes two or more swipes, each with its own TXN\_ID. |

## LP-114\_Fuel\_Card\_Alert\_Review\_rev\_G.docx

[Open the file](output/LP-114_Fuel_Card_Alert_Review_rev_G.docx) · Word document, 41 KB

| **Procedure** | LP-114                    | **Revision** | G    |
|---------------|---------------------------|--------------|------|
| **Effective** | 10/1/2026                 | **Rule set** | v4.3 |
| **Owner**     | N. Grant, Loss Prevention | **Approved** |      |

#### 1. Purpose

This procedure tells investigators how to work the alerts that the nightly fuel card job produces, and how Loss Prevention keeps the rules current.

#### 2. Scope

All purchases on company fuel cards. Bulk fuel at the yards is covered by LP-118. Miles-per-gallon exceptions are run by Maintenance and are not part of this rule set.

#### 3. Who does what

| **Role**                            | **Duty**                                                                |
|-------------------------------------|-------------------------------------------------------------------------|
| Investigators (J. Davis, L. Jacobs) | Work every alert and record a disposition                               |
| Fraud analyst (N. Grant)            | Owns the rules, runs the quarterly tuning, keeps this procedure current |
| Fuel program manager (S. Choi)      | Card limits, network contacts, card blocks in business hours            |
| IT (T. Patel)                       | Codes the rules from the Rules tab of the rule workbook                 |
| VP Safety and Risk (G. Hunter)      | Approves rule and procedure changes                                     |

#### 4. Working an alert

- Work High alerts the same business day, Medium within 3 business days, Low within 5.

- Open the purchase, then look at 14 days of purchases on the same unit before you decide anything.

- Do the checks in section 5 for the rule that fired. If two rules fired on one purchase, do both sets and close both alerts.

- Do not call the driver until the checks are done. If the checks point to fraud, do not call the driver at all; open a case.

- Record one disposition code and a short note on every alert.

| **Code** | **Meaning**                                                       |
|----------|-------------------------------------------------------------------|
| C        | Confirmed fraud. Case number required.                            |
| P        | Policy violation, no intent to steal. Sent to the driver manager. |
| F        | False alarm. The purchase was proper.                             |
| O        | Open, not yet decided.                                            |

#### 5. Checks by rule

##### 5.1 R01 Over-tank fill

**Why it fired.** One diesel purchase was over 105% of this truck's tank. That is 105 gallons on a 100 gallon tank, 126 on a 120, 157.5 on a 150, 252 on a 240 and 315 on a 300.

**Check.** Confirm the gallons on the receipt image. Confirm the product is ULSD. Confirm the truck's tank size against the unit master. Look for other large fills at the same site.

**Close as F when** the network corrects the gallons, or the tank size in the unit master was wrong and the fill fits the real tank. Tell N. Grant about the wrong tank size.

**Open a case when** the gallons stand. The truck cannot have held them.

##### 5.2 R02 Repeat fill

**Why it fired.** The unit bought diesel two or more times within 12 hours, and together the purchases were over 105% of its tank (the same gallon limits as R01). Roadhaven stops each diesel swipe at \$500, so drivers there swipe twice or more to fill up. That alone does not set off this rule.

**Check.** List every diesel purchase in the 12 hours and add up the gallons. Treat swipes a few minutes apart at one stop as one fill. Compare the total with the tank size and with the miles driven between fills on ELD. Ask dispatch whether the driver fueled another company unit on a road call.

**Close as F when** the miles between fills account for the gallons over the tank, or dispatch confirms the road call and the unit that was fueled.

**Open a case when** the total is more than the tank could hold plus what the truck burned between fills. This includes extra swipes at one stop.

##### 5.3 R03 Truck not at pump

**Why it fired.** The last ELD ping was more than 15 miles from the pump.

**Check.** Pull the ELD trail for an hour on both sides of the purchase. If the truck was never there, have S. Choi block the card first and ask questions second. After hours, use the network block line.

**Close as F when** the trail shows the truck at the stop and the ping was late, or the ELD unit was down and both the receipt and the stop are confirmed.

**Open a case when** the truck was somewhere else. If another company unit was fueled, use P.

##### 5.4 R04 Cash advance total

**Why it fired.** Cash advances on one card passed \$500 in 7 days.

**Check.** Match each advance to a load and a lumper or scale receipt.

**Close as F when** every advance has a receipt and a load.

**Open a case when** an advance has no load, or the receiver says it charged no lumper fee.

##### 5.5 R05 Gasoline on tractor card

**Why it fired.** Gasoline was bought. No tractor uses it.

**Check.** Look back 14 days, then 90, for other gasoline purchases on the card.

**Close as F when** the network corrects the product code.

**Open a case when** there is more than one purchase. A single purchase that the driver admits and repays is P.

##### 5.6 R06 Night fill (retired)

**Retired October 1, 2026.** Any R06 alert still open from before that date must still be closed.

**Check.** For those alerts, check that the driver was on duty and the truck was at the pump. Close as F if both are true. Open a case if either is not.

##### 5.7 R07 Over-tank reefer fill

**Why it fired.** One reefer fuel purchase was over 55 gallons. The trailer tank holds 50, and a full one can read up to about 53.

**Check.** Confirm the gallons on the receipt image. Confirm the product is ULSR. Look at how often this unit goes over.

**Close as F when** the network corrects the gallons or the product code.

**Open a case when** the gallons stand. The trailer tank cannot have held them.

##### 5.8 R08 Reefer fuel, no reefer trailer

**Why it fired.** Reefer diesel was bought while dispatch showed a dry van, a flatbed or no trailer on the truck.

**Check.** Pull the dispatch trailer history and find out what was on the truck at the time of the purchase. Check whether a trailer swap was posted late. Look back 14 days, then 90, for other reefer fuel bought by this unit without a reefer trailer.

**Close as F when** a company reefer trailer was on the truck and the dispatch record was late or wrong.

**Open a case when** no reefer trailer was on the truck. If another company reefer trailer was fueled, use P.

#### 6. Quarterly tuning

The analyst tunes the rules each quarter on 13 full weeks of purchases. New rules take effect on the first day of the next quarter.

##### 6.1 Measures

- Volume: all alerts, open ones included, divided by 13 weeks.

- Yield: C divided by closed alerts (C + P + F). Open alerts are left out.

- Case capture: confirmed cases with at least one purchase in the case alerted, divided by all confirmed cases in the period. Cases found by tips count.

- Re-run alerts that nobody has reviewed are shown in their own column. Do not count them as false alarms.

##### 6.2 Setting values

- Use round numbers that an investigator can remember.

- Leave room between the setting and the nearest confirmed purchase, so that a thief who takes a little less is still caught.

- Tank sizes are nominal. Pump reading and filling to the neck can put a full tank up to about 3% over for tractors and about 3 gallons over for reefers.

- R01 and R02 read tank sizes from the unit master. When tractors are added, confirm their tank sizes are in it before their cards are used.

- Retire a rule that has caught no case on its own in two tunings in a row.

##### 6.3 Records

- Update every tab of the rule workbook that changed. The Backtest tab is replaced each quarter; the Change log is added to and never overwritten.

- One Change log line for each rule added, changed or retired. Keep retired rules on the Rules tab with the status Retired. Do not reuse rule numbers.

- Revise this procedure so that section 5 matches the rules in force.

#### 7. Revision history

| **Rev** | **Effective** | **Change**                                                                                                                                                                                         |
|---------|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C       | 4/1/2025      | Added R02 and R03                                                                                                                                                                                  |
| D       | 10/1/2025     | Added R04, R06 and R07                                                                                                                                                                             |
| E       | 1/15/2026     | Added after-hours block line to R03                                                                                                                                                                |
| F       | 4/1/2026      | R03 distance from 1 to 2 miles. Added section 6.2.                                                                                                                                                 |
| G       | 10/1/2026     | Rule set v4.3. R01 and R02 now use each truck's tank size. R03 from 2 to 15 miles. R04 from \$300 to \$500. R07 from 50 to 55 gallons. R06 retired. Added R08 (5.8). Added tank size check to 6.2. |
