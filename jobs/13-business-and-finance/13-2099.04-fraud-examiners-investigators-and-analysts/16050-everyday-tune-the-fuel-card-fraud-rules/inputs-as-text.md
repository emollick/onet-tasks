# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LP-114\_Fuel\_Card\_Alert\_Review\_rev\_F.docx

[Open the file](inputs/LP-114_Fuel_Card_Alert_Review_rev_F.docx) · Word document, 40 KB

| **Procedure** | LP-114                    | **Revision** | F                             |
|---------------|---------------------------|--------------|-------------------------------|
| **Effective** | 4/1/2026                  | **Rule set** | v4.2                          |
| **Owner**     | N. Grant, Loss Prevention | **Approved** | G. Hunter, VP Safety and Risk |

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

**Why it fired.** One diesel purchase was over 250 gallons. Our sleepers hold 240.

**Check.** Confirm the gallons on the receipt image. Confirm the product is ULSD. Look for other large fills at the same site.

**Close as F when** the network corrects the gallons.

**Open a case when** the gallons stand. The truck cannot have held them.

##### 5.2 R02 Repeat fill

**Why it fired.** The same unit bought diesel twice within 12 hours.

**Check.** Compare both fills with the miles driven between them on ELD. Check whether the unit runs as a team.

**Close as F when** the miles between fills account for the second purchase.

**Open a case when** the second fill is more than the truck could have burned since the first.

##### 5.3 R03 Truck not at pump

**Why it fired.** The last ELD ping was more than 2 miles from the pump.

**Check.** Pull the ELD trail for an hour on both sides of the purchase. If the truck was never there, have S. Choi block the card first and ask questions second. After hours, use the network block line.

**Close as F when** the trail shows the truck at the stop and the ping was late.

**Open a case when** the truck was somewhere else. If another company unit was fueled, use P.

##### 5.4 R04 Cash advance total

**Why it fired.** Cash advances on one card passed \$300 in 7 days.

**Check.** Match each advance to a load and a lumper or scale receipt.

**Close as F when** every advance has a receipt and a load.

**Open a case when** an advance has no load, or the receiver says it charged no lumper fee.

##### 5.5 R05 Gasoline on tractor card

**Why it fired.** Gasoline was bought. No tractor uses it.

**Check.** Look back 14 days, then 90, for other gasoline purchases on the card.

**Close as F when** the network corrects the product code.

**Open a case when** there is more than one purchase. A single purchase that the driver admits and repays is P.

##### 5.6 R06 Night fill

**Why it fired.** A diesel fill of 150 gallons or more between midnight and 4 a.m.

**Check.** Check that the driver was on duty and the truck was at the pump.

**Close as F when** the driver was on duty and the truck was there.

**Open a case when** either is not true.

##### 5.7 R07 Over-tank reefer fill

**Why it fired.** One reefer fuel purchase was over 50 gallons. The trailer tank holds 50.

**Check.** Confirm the gallons. Look at how often this unit goes over.

**Close as F when** the overage is a gallon or two on a full tank.

**Open a case when** the gallons are well over the tank, or it keeps happening.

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

- Retire a rule that has caught no case on its own in two tunings in a row.

##### 6.3 Records

- Update every tab of the rule workbook that changed. The Backtest tab is replaced each quarter; the Change log is added to and never overwritten.

- One Change log line for each rule added, changed or retired. Keep retired rules on the Rules tab with the status Retired. Do not reuse rule numbers.

- Revise this procedure so that section 5 matches the rules in force.

#### 7. Revision history

| **Rev** | **Effective** | **Change**                                         |
|---------|---------------|----------------------------------------------------|
| C       | 4/1/2025      | Added R02 and R03                                  |
| D       | 10/1/2025     | Added R04, R06 and R07                             |
| E       | 1/15/2026     | Added after-hours block line to R03                |
| F       | 4/1/2026      | R03 distance from 1 to 2 miles. Added section 6.2. |

## alert\_log\_2026-06-01\_to\_2026-08-30.csv

[Open the file](inputs/alert_log_2026-06-01_to_2026-08-30.csv) · CSV table, 128 KB

| ALERT\_ID | RUN\_DT | RULE | TXN\_ID | UNIT | CARD | DISP | CASE\_NO | REVIEWER | CLOSED\_DT | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|
| A61209 | 2026-06-02 | R06 | 88140233 | 4431 | 936749 | F |   | JD | 2026-06-03 | on duty per ELD |
| A61210 | 2026-06-02 | R06 | 88140242 | 4620 | 782877 | F |   | LJ | 2026-06-04 | night driver |
| A61211 | 2026-06-02 | R06 | 88140245 | 4121 | 793619 | F |   | JD | 2026-06-11 | on duty, truck at pump |
| A61212 | 2026-06-02 | R06 | 88140249 | 5015 | 516664 | F |   | LJ | 2026-06-04 | on duty, truck at pump |
| A61213 | 2026-06-02 | R06 | 88140254 | 4480 | 229026 | F |   | JD | 2026-06-05 | night driver |
| A61214 | 2026-06-02 | R01 | 88140258 | 5024 | 523782 | F |   | LJ | 2026-06-04 |   |
| A61215 | 2026-06-02 | R06 | 88140258 | 5024 | 523782 | F |   | LJ | 2026-06-09 | on duty, truck at pump |
| A61216 | 2026-06-02 | R03 | 88140623 | 4157 | 538586 | F |   | JD | 2026-06-04 | truck at stop, late ping |
| A61217 | 2026-06-02 | R03 | 88140689 | 4107 | 784766 | F |   | JD | 2026-06-05 |   |
| A61218 | 2026-06-02 | R07 | 88140959 | 5023 | 473948 | F |   | JD | 2026-06-15 | 50 gal tank, full |
| A61219 | 2026-06-02 | R02 | 88141127 | 4104 | 508809 | F |   | JD | 2026-06-05 | team truck |
| A61220 | 2026-06-02 | R03 | 88141196 | 4108 | 984620 | F |   | LJ | 2026-06-03 | ELD ping lag |
| A61221 | 2026-06-02 | R01 | 88141241 | 5002 | 704037 | F |   | JD | 2026-06-05 | 300 gal, fits tank |
| A61222 | 2026-06-02 | R03 | 88141273 | 4179 | 589544 | F |   | LJ | 2026-06-09 | ping lag, stop confirmed |
| A61223 | 2026-06-03 | R06 | 88141310 | 4127 | 873847 | F |   | LJ | 2026-06-15 | on duty, truck at pump |
| A61224 | 2026-06-03 | R02 | 88141347 | 4421 | 730568 | F |   | LJ | 2026-06-10 | partial fill earlier, topped off, route ok |
| A61225 | 2026-06-03 | R01 | 88141363 | 5012 | 903380 | F |   | LJ | 2026-06-05 | 300 gal tanks |
| A61226 | 2026-06-03 | R01 | 88141564 | 5026 | 201701 | F |   | JD | 2026-06-15 |   |
| A61227 | 2026-06-03 | R01 | 88141624 | 5009 | 682439 | F |   | JD | 2026-06-04 | 2027 KW, 300 gal |
| A61228 | 2026-06-03 | R01 | 88141795 | 5010 | 814233 | F |   | JD | 2026-06-05 | 300 gal tanks |
| A61229 | 2026-06-03 | R03 | 88141932 | 4103 | 709551 | F |   | JD | 2026-06-08 | ELD ping lag |
| A61230 | 2026-06-03 | R02 | 88142018 | 4106 | 539411 | F |   | LJ | 2026-06-08 | team truck |
| A61231 | 2026-06-03 | R02 | 88142078 | 4100 | 884047 | F |   | JD | 2026-06-08 |   |
| A61232 | 2026-06-03 | R01 | 88142267 | 5006 | 420147 | F |   | JD | 2026-06-05 | 2027 KW, 300 gal |
| A61233 | 2026-06-04 | R03 | 88142321 | 4104 | 508809 | F |   | LJ | 2026-06-08 | ELD ping lag |
| A61234 | 2026-06-04 | R06 | 88142365 | 5001 | 341716 | F |   | JD | 2026-06-15 | on duty per ELD |
| A61235 | 2026-06-04 | R01 | 88142426 | 5028 | 411536 | F |   | JD | 2026-06-11 | 2027 KW, 300 gal |
| A61236 | 2026-06-04 | R04 | 88142555 | 4104 | 508809 | F |   | JD | 2026-06-08 | receipts match loads |
| A61237 | 2026-06-04 | R03 | 88142596 | 4144 | 333758 | F |   | LJ | 2026-06-08 | truck at stop, late ping |
| A61238 | 2026-06-04 | R03 | 88142660 | 4180 | 816520 | F |   | LJ | 2026-06-05 | ELD ping lag |
| A61239 | 2026-06-04 | R01 | 88142683 | 5008 | 631679 | F |   | JD | 2026-06-09 | 300 gal, fits tank |
| A61240 | 2026-06-04 | R03 | 88143231 | 4107 | 784766 | F |   | JD | 2026-06-08 | truck at stop, late ping |
| A61241 | 2026-06-05 | R06 | 88143366 | 4190 | 447618 | F |   | JD | 2026-06-08 | on duty per ELD |
| A61242 | 2026-06-05 | R06 | 88143371 | 4424 | 432894 | F |   | JD | 2026-06-08 | night driver |
| A61243 | 2026-06-05 | R06 | 88143372 | 4432 | 355565 | F |   | LJ | 2026-06-15 | on duty, truck at pump |
| A61244 | 2026-06-05 | R06 | 88143400 | 4163 | 402612 | F |   | JD | 2026-06-08 | night driver |
| A61245 | 2026-06-05 | R06 | 88143408 | 4447 | 772105 | F |   | JD | 2026-06-15 | on duty, truck at pump |
| A61246 | 2026-06-05 | R01 | 88143493 | 5018 | 114931 | F |   | JD | 2026-06-10 | 300 gal, fits tank |
| A61247 | 2026-06-05 | R01 | 88143617 | 5013 | 439729 | F |   | LJ | 2026-06-16 | 300 gal tanks |
| A61248 | 2026-06-05 | R01 | 88143684 | 5019 | 860770 | F |   | LJ | 2026-06-12 | 300 gal tanks |
| A61249 | 2026-06-05 | R03 | 88143730 | 4136 | 650475 | F |   | JD | 2026-06-08 | truck at stop, late ping |
| A61250 | 2026-06-05 | R03 | 88143877 | 4107 | 784766 | F |   | LJ | 2026-06-09 | ELD ping lag |
| A61251 | 2026-06-05 | R03 | 88144154 | 4196 | 710835 | F |   | LJ | 2026-06-10 | truck at stop, late ping |
| A61252 | 2026-06-05 | R03 | 88144189 | 3214 | 657959 | F |   | LJ | 2026-06-08 | ELD ping lag |
| A61253 | 2026-06-06 | R06 | 88144326 | 4450 | 530374 | F |   | JD | 2026-06-08 | night driver |
| A61254 | 2026-06-06 | R06 | 88144343 | 4175 | 572735 | F |   | JD | 2026-06-08 | night driver |
| A61255 | 2026-06-06 | R06 | 88144372 | 4463 | 558222 | F |   | LJ | 2026-06-17 |   |
| A61256 | 2026-06-06 | R06 | 88144376 | 4187 | 218465 | F |   | LJ | 2026-06-08 |   |
| A61257 | 2026-06-06 | R02 | 88144404 | 4100 | 884047 | F |   | LJ | 2026-06-08 | team truck |
| A61258 | 2026-06-06 | R07 | 88144419 | 4100 | 884047 | F |   | JD | 2026-06-10 | topped to neck |
| A61259 | 2026-06-06 | R01 | 88144592 | 5029 | 320054 | F |   | JD | 2026-06-10 | 2027 KW, 300 gal |
| A61260 | 2026-06-06 | R03 | 88144658 | 4628 | 346523 | F |   | JD | 2026-06-09 |   |
| A61261 | 2026-06-06 | R04 | 88144682 | 4182 | 478997 | F |   | LJ | 2026-06-11 | lumper receipts ok |
| A61262 | 2026-06-06 | R04 | 88144992 | 4174 | 287339 | F |   | LJ | 2026-06-08 | receipts match loads |
| A61263 | 2026-06-06 | R02 | 88145036 | 4120 | 206014 | C | FC-26-047 | JD | 2026-08-13 |   |
| A61264 | 2026-06-06 | R03 | 88145150 | 4107 | 784766 | F |   | LJ | 2026-06-08 | ELD ping lag |
| A61265 | 2026-06-06 | R03 | 88145172 | 5022 | 193453 | F |   | JD | 2026-06-11 | ELD ping lag |
| A61266 | 2026-06-06 | R03 | 88145182 | 4487 | 790104 | F |   | JD | 2026-06-15 | ELD ping lag |
| A61267 | 2026-06-06 | R04 | 88145263 | 4103 | 709551 | F |   | JD | 2026-06-08 |   |

… (1,693 more rows in the original file)

## fuel\_card\_cases\_Jun-Aug\_2026.xlsx

[Open the file](inputs/fuel_card_cases_Jun-Aug_2026.xlsx) · Excel workbook, 15 KB

**Sheet: Cases**

| Fuel card cases with purchases 6/1/26 - 8/30/26, confirmed as of 9/11/26 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Case no. | Opened | Confirmed | Unit | Scheme | How found | Purchases in case | Loss (full amount of purchases) | Investigator |
| FC-26-041 | 2026-06-10 | 2026-07-17 | 4485 | Over-tank purchase; second vehicle filled at same pump | Alert R01 | 5 | 5277.7 | J. Davis |
| FC-26-043 | 2026-06-18 | 2026-06-25 | 4487 | Skimmed card used away from truck | Alert R03 | 4 | 1754.4 | L. Jacobs |
| FC-26-045 | 2026-06-25 | 2026-07-03 | 4123 | False lumper cash advances, no matching load | Alert R04 | 6 | 1875 | L. Jacobs |
| FC-26-046 | 2026-06-29 | 2026-08-14 | 4615 | Second fill on same card, fuel resold | Alert R02 | 5 | 2734.48 | J. Davis |
| FC-26-047 | 2026-07-10 | 2026-08-13 | 4120 | Second fill on same card, fuel resold | Alert R02 | 8 | 4192.14 | L. Jacobs |
| FC-26-048 | 2026-07-17 | 2026-07-31 | 4608 | Skimmed card used away from truck | Alert R03 | 3 | 1458.33 | J. Davis |
| FC-26-049 | 2026-07-22 | 2026-08-26 | 4409 | Card used by associate while truck parked at home | Alert R03 | 7 | 1907.45 | L. Jacobs |
| FC-26-050 | 2026-07-24 | 2026-08-28 | 3238 | Gasoline for personal vehicle | Alert R05 | 8 | 367.06 | J. Davis |
| FC-26-052 | 2026-07-27 | 2026-08-31 | 4183 | Reefer fuel over trailer tank size, excess into drums | Alert R07 | 7 | 1627.4 | L. Jacobs |
| FC-26-053 | 2026-07-30 | 2026-08-10 | 4197 | Over-tank purchase; second vehicle filled at same pump | Alert R01 | 4 | 4164.87 | L. Jacobs |
| FC-26-054 | 2026-08-03 | 2026-08-14 | 4144 | False lumper cash advances, no matching load | Alert R04 | 5 | 1625 | L. Jacobs |
| FC-26-055 | 2026-08-05 | 2026-08-28 | 4457 | Second fill on same card, fuel resold | Alert R02 | 6 | 3144.16 | L. Jacobs |
| FC-26-057 | 2026-08-14 | 2026-08-21 | 4169 | Skimmed card used away from truck | Alert R03 | 5 | 2586.18 | J. Davis |
| FC-26-058 | 2026-08-17 | 2026-08-28 | 4476 | Skimmed card used away from truck | Alert R03 | 2 | 995.62 | L. Jacobs |
| FC-26-059 | 2026-08-20 | 2026-08-27 | 3230 | Day cab over-tank purchases; pickup with transfer tank filled | Tip - terminal manager, Joplin | 9 | 4655.11 | L. Jacobs |
| FC-26-061 | 2026-08-24 | 2026-08-31 | 4413 | Reefer diesel bought with no reefer trailer, put in personal pickup | Tip - truck stop fuel desk | 11 | 1343.74 | J. Davis |
| FC-26-062 | 2026-08-28 | 2026-09-07 | 4622 | Reefer diesel bought with no reefer trailer, put in personal pickup | Found in review of reefer tax refund file | 8 | 798.86 | L. Jacobs |
|   |   |   |   |   | Total | 103 | 40507.5 |   |

**Sheet: Case purchases**

| Case no. | TXN\_ID | Date/time (CT) | Unit | Site | Product | Gallons | Amount |
|---|---|---|---|---|---|---|---|
| FC-26-041 | 88146439 | 2026-06-06 23:55 | 4485 | CL557 | ULSD | 274.05 | 989.05 |
| FC-26-041 | 88173251 | 2026-07-01 20:17 | 4485 | CL841 | ULSD | 295.65 | 1105.73 |
| FC-26-041 | 88177979 | 2026-07-06 05:17 | 4485 | BB727 | ULSD | 301.15 | 1127.2 |
| FC-26-041 | 88180562 | 2026-07-08 09:16 | 4485 | MW443 | ULSD | 264.7 | 986.54 |
| FC-26-041 | 88187076 | 2026-07-13 22:16 | 4485 | MW187 | ULSD | 295.11 | 1069.18 |
| FC-26-043 | 88154142 | 2026-06-13 23:38 | 4487 | TP765 | ULSD | 141.39 | 499.53 |
| FC-26-043 | 88154194 | 2026-06-14 01:01 | 4487 | CL481 | ULSD | 158.66 | 553.56 |
| FC-26-043 | 88154336 | 2026-06-14 06:52 | 4487 | TP171 | ULSD | 97.67 | 346.14 |
| FC-26-043 | 88154553 | 2026-06-14 10:55 | 4487 | TP171 | ULSD | 99.1 | 355.17 |
| FC-26-045 | 88153279 | 2026-06-13 08:02 | 4123 | RH486 | CASH |   | 300 |
| FC-26-045 | 88155250 | 2026-06-15 02:42 | 4123 | RH486 | CASH |   | 325 |
| FC-26-045 | 88157298 | 2026-06-16 21:14 | 4123 | RH486 | CASH |   | 300 |
| FC-26-045 | 88159315 | 2026-06-18 21:24 | 4123 | RH242 | CASH |   | 325 |
| FC-26-045 | 88161401 | 2026-06-20 18:29 | 4123 | TP469 | CASH |   | 300 |
| FC-26-045 | 88163541 | 2026-06-22 17:12 | 4123 | TP469 | CASH |   | 325 |
| FC-26-046 | 88164036 | 2026-06-23 06:13 | 4615 | MW816 | ULSD | 158.72 | 575.84 |
| FC-26-046 | 88167423 | 2026-06-26 09:30 | 4615 | TP257 | ULSD | 133.51 | 540.72 |
| FC-26-046 | 88201295 | 2026-07-26 09:19 | 4615 | CL688 | ULSD | 136.47 | 475.46 |
| FC-26-046 | 88213937 | 2026-08-06 11:54 | 4615 | TP794 | ULSD | 166.4 | 630.32 |
| FC-26-046 | 88216997 | 2026-08-09 06:56 | 4615 | TP565 | ULSD | 145.33 | 512.14 |
| FC-26-047 | 88145036 | 2026-06-05 15:02 | 4120 | BB442 | ULSD | 112.31 | 398.36 |
| FC-26-047 | 88148334 | 2026-06-08 14:21 | 4120 | MW199 | ULSD | 138.32 | 504.73 |
| FC-26-047 | 88155903 | 2026-06-15 16:38 | 4120 | BB775 | ULSD | 119.86 | 455.71 |
| FC-26-047 | 88165780 | 2026-06-24 20:38 | 4120 | CL414 | ULSD | 150.94 | 539.31 |
| FC-26-047 | 88175624 | 2026-07-04 04:43 | 4120 | BB352 | ULSD | 164.71 | 605.97 |
| FC-26-047 | 88200831 | 2026-07-25 23:27 | 4120 | BB825 | ULSD | 162.6 | 648.45 |
| FC-26-047 | 88205947 | 2026-07-30 10:31 | 4120 | MW711 | ULSD | 116.07 | 491.09 |
| FC-26-047 | 88211597 | 2026-08-04 10:45 | 4120 | BB454 | ULSD | 147.57 | 548.52 |
| FC-26-048 | 88180282 | 2026-07-08 05:47 | 4608 | MW301 | ULSD | 157.31 | 563.96 |
| FC-26-048 | 88180708 | 2026-07-08 11:57 | 4608 | BB126 | ULSD | 133.96 | 475.56 |
| FC-26-048 | 88180910 | 2026-07-08 17:12 | 4608 | TP469 | ULSD | 111.15 | 418.81 |
| FC-26-049 | 88152527 | 2026-06-12 15:20 | 4409 | CL121 | ULSD | 62.71 | 228.2 |
| FC-26-049 | 88170248 | 2026-06-29 03:27 | 4409 | CL303 | ULSD | 93.34 | 349.28 |
| FC-26-049 | 88173348 | 2026-07-01 22:48 | 4409 | MW295 | ULSD | 60.93 | 246.04 |
| FC-26-049 | 88200884 | 2026-07-26 01:52 | 4409 | TP563 | ULSD | 83.52 | 305.1 |
| FC-26-049 | 88217753 | 2026-08-09 23:39 | 4409 | TP433 | ULSD | 78.93 | 299.07 |
| FC-26-049 | 88227721 | 2026-08-18 14:25 | 4409 | CL736 | ULSD | 74.04 | 269.73 |
| FC-26-049 | 88230770 | 2026-08-21 06:58 | 4409 | BB340 | ULSD | 60.72 | 210.03 |
| FC-26-050 | 88157081 | 2026-06-16 17:02 | 3238 | TP565 | UNL | 13.55 | 39.62 |
| FC-26-050 | 88172414 | 2026-07-01 01:32 | 3238 | MW590 | UNL | 16.89 | 50.08 |
| FC-26-050 | 88177443 | 2026-07-05 16:22 | 3238 | MW139 | UNL | 11.17 | 33.31 |
| FC-26-050 | 88185508 | 2026-07-12 16:13 | 3238 | CL377 | UNL | 18.54 | 53.41 |
| FC-26-050 | 88187231 | 2026-07-14 00:49 | 3238 | BB152 | UNL | 15.77 | 45.51 |
| FC-26-050 | 88192989 | 2026-07-18 22:18 | 3238 | CL620 | UNL | 17.59 | 51.82 |
| FC-26-050 | 88221326 | 2026-08-13 00:57 | 3238 | MW590 | UNL | 13.96 | 40.2 |
| FC-26-050 | 88229309 | 2026-08-20 00:10 | 3238 | MW347 | UNL | 18.98 | 53.11 |
| FC-26-052 | 88163900 | 2026-06-23 02:45 | 4183 | TP292 | ULSR | 85.88 | 276.19 |
| FC-26-052 | 88187033 | 2026-07-13 21:42 | 4183 | BB752 | ULSR | 71.7 | 222.63 |
| FC-26-052 | 88191848 | 2026-07-18 00:06 | 4183 | CL672 | ULSR | 76.17 | 242.91 |
| FC-26-052 | 88217990 | 2026-08-10 05:26 | 4183 | BB352 | ULSR | 77.05 | 234.62 |
| FC-26-052 | 88220344 | 2026-08-12 04:57 | 4183 | BB752 | ULSR | 69.07 | 211.7 |
| FC-26-052 | 88228976 | 2026-08-19 17:11 | 4183 | CL688 | ULSR | 68.13 | 201.39 |
| FC-26-052 | 88235954 | 2026-08-25 16:34 | 4183 | TP257 | ULSR | 71.46 | 237.96 |
| FC-26-053 | 88198823 | 2026-07-24 05:08 | 4197 | BB469 | ULSD | 276.23 | 1006.31 |
| FC-26-053 | 88202828 | 2026-07-27 19:45 | 4197 | TP288 | ULSD | 269.24 | 1002.11 |
| FC-26-053 | 88209003 | 2026-08-02 03:00 | 4197 | TP794 | ULSD | 286.21 | 1058.98 |
| FC-26-053 | 88211352 | 2026-08-04 06:24 | 4197 | BB220 | ULSD | 292.58 | 1097.47 |
| FC-26-054 | 88204676 | 2026-07-29 07:38 | 4144 | BB802 | CASH |   | 325 |
| FC-26-054 | 88207376 | 2026-07-31 16:07 | 4144 | MW212 | CASH |   | 300 |

… (44 more rows in the original file)

## fuel\_card\_rules\_v4.2.xlsx

[Open the file](inputs/fuel_card_rules_v4.2.xlsx) · Excel workbook, 15 KB

**Sheet: Rules**

| Fuel Card Exception Rules |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Version 4.2    Effective 4/1/2026    Owner: Loss Prevention (N. Grant)    Coded by: IT (T. Patel)    Approved: G. Hunter 3/25/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Name | Status | Severity | What it is after | Logic (as coded) | Setting 1 | Value 1 | Setting 2 | Value 2 | Fields used | Known false alarms | Last changed |
| R01 | Over-tank fill | Active | High | More diesel than the tractor can hold; a second vehicle or tank is being filled | PRODUCT = ULSD and GALLONS &gt; MAX\_GAL | MAX\_GAL | 250 |   |   | PRODUCT, GALLONS | Few. Every sleeper has 240 gal tanks. | v3.0 |
| R02 | Repeat fill | Active | High | Second diesel fill before the first could have been burned | PRODUCT = ULSD and hours since the previous ULSD purchase on the same UNIT &lt;= WINDOW\_HR. Alert goes on the later purchase. | WINDOW\_HR | 12 |   |   | PRODUCT, UNIT, TXN\_DT | Team trucks | v4.0 |
| R03 | Truck not at pump | Active | High | Skimmed or borrowed card; purchase made where the truck is not | TRUCK\_DIST\_MI &gt; MAX\_MI, any product. Blank distance does not alert. | MAX\_MI | 2 |   |   | TRUCK\_DIST\_MI | Late ELD pings | v4.2 |
| R04 | Cash advance total | Active | Medium | Cash advances taken with no load expense behind them | PRODUCT = CASH and sum of CASH AMOUNT on the CARD over the trailing WINDOW\_DAY days, this one included, &gt; MAX\_USD | MAX\_USD | 300 | WINDOW\_DAY | 7 | PRODUCT, CARD, AMOUNT, TXN\_DT | Lumper fees on grocery loads | v4.1 |
| R05 | Gasoline on tractor card | Active | High | Personal vehicle fueled on company card | PRODUCT = UNL |   |   |   |   | PRODUCT | None known | v3.0 |
| R06 | Night fill | Active | Low | Large fills in the hours when reselling is least likely to be seen | PRODUCT = ULSD and time of TXN\_DT from 00:00 through 03:59 and GALLONS &gt;= MIN\_GAL | MIN\_GAL | 150 |   |   | PRODUCT, TXN\_DT, GALLONS | Night drivers | v4.1 |
| R07 | Over-tank reefer fill | Active | Medium | More reefer fuel than the trailer tank can hold | PRODUCT = ULSR and GALLONS &gt; MAX\_RF\_GAL | MAX\_RF\_GAL | 50 |   |   | PRODUCT, GALLONS | Full tank that reads a little over | v4.1 |

**Sheet: Backtest**

| Backtest for v4.2    Purchases 12/1/2025 - 3/1/2026 (13 weeks)    Run 3/12/2026 by N. Grant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left block: alerts as they fired under v4.1. Right block: the same purchases re-run with v4.2 settings. Cases in period: 11. Cases alerted under v4.1: 11. Under v4.2: 11. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | Old setting | Alerts | Confirmed (C) | Policy (P) | False (F) | Open (O) | Closed | Yield (C / closed) | Cases touched | Cases only this rule caught | New setting | Alerts on re-run | Of those, C | Cases touched on re-run | Not reviewed before |
| R01 | 250 gal | 19 | 12 | 0 | 7 | 0 | 19 | 0.6316 | 3 | 2 | 250 gal | 19 | 12 | 3 | 0 |
| R02 | 12 hr | 171 | 14 | 3 | 150 | 4 | 167 | 0.0838 | 4 | 2 | 12 hr | 171 | 14 | 4 | 0 |
| R03 | 1 mi | 402 | 17 | 5 | 372 | 8 | 394 | 0.0431 | 4 | 2 | 2 mi | 188 | 17 | 4 | 0 |
| R04 | \$300 / 7 days | 148 | 6 | 1 | 137 | 4 | 144 | 0.0417 | 1 | 1 | \$300 / 7 days | 148 | 6 | 1 | 0 |
| R05 | n/a | 9 | 5 | 4 | 0 | 0 | 9 | 0.5556 | 1 | 1 | n/a | 9 | 5 | 1 | 0 |
| R06 | 150 gal | 241 | 5 | 0 | 231 | 5 | 236 | 0.0212 | 2 | 0 | 150 gal | 241 | 5 | 2 | 0 |
| R07 | 50 gal | 44 | 6 | 0 | 37 | 1 | 43 | 0.1395 | 1 | 1 | 50 gal | 44 | 6 | 1 | 0 |
| Total |   | 1034 | 65 | 13 | 934 | 22 | 1012 | 0.0642 |   |   |   | 820 | 65 |   | 0 |
| Per week |   | 79.5385 |   |   |   |   |   |   |   |   |   | 63.0769 |   |   |   |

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

## fuel\_txns\_2026-06-01\_to\_2026-08-30.csv

[Open the file](inputs/fuel_txns_2026-06-01_to_2026-08-30.csv) · CSV table, 1.8 MB

| TXN\_ID | TXN\_DT | CARD | UNIT | DRIVER\_ID | SITE | CITY | ST | PRODUCT | GALLONS | PPG | AMOUNT | TRL\_TYPE | TRUCK\_DIST\_MI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88140224 | 2026-06-01 00:02 | 702090 | 4446 | 23073 | BB507 | DALTON | GA | DEF | 9.73 | 3.810 | 37.07 | V | 0.4 |
| 88140226 | 2026-06-01 00:02 | 854740 | 4119 | 25435 | RH154 | LIMON | CO | ULSR | 36.08 | 3.179 | 114.70 | R | 0.4 |
| 88140233 | 2026-06-01 00:17 | 936749 | 4431 | 23831 | CL692 | BIG CABIN | OK | ULSD | 212.50 | 3.485 | 740.56 | V | 0.1 |
| 88140242 | 2026-06-01 01:34 | 782877 | 4620 | 23192 | BB340 | OKLAHOMA CITY | OK | ULSD | 186.97 | 3.493 | 653.09 | F | 0.2 |
| 88140245 | 2026-06-01 02:01 | 793619 | 4121 | 24948 | MW200 | MEMPHIS | TN | ULSD | 174.68 | 3.619 | 632.17 | R | 0.3 |
| 88140249 | 2026-06-01 02:08 | 516664 | 5015 | 25353 | BB454 | LIMON | CO | ULSD | 150.24 | 3.739 | 561.75 | V | 0.7 |
| 88140253 | 2026-06-01 02:11 | 516664 | 5015 | 25353 | BB454 | LIMON | CO | DEF | 6.77 | 3.835 | 25.96 | V | 0.1 |
| 88140254 | 2026-06-01 02:13 | 229026 | 4480 | 22860 | MW743 | CHEYENNE | WY | ULSD | 176.45 | 3.679 | 649.16 | V | 0.3 |
| 88140258 | 2026-06-01 02:18 | 523782 | 5024 | 28206 | BB220 | COUNCIL BLUFFS | IA | ULSD | 265.44 | 3.684 | 977.88 | V | 0.7 |
| 88140264 | 2026-06-01 02:50 | 751236 | 4461 | 25781 | CL121 | SAINT ROBERT | MO | ULSD | 149.32 | 3.506 | 523.52 | V | 0.7 |
| 88140272 | 2026-06-01 02:56 | 884047 | 4100 | 26468 | BB448 | JACKSON | TN | ULSD | 91.35 | 3.634 | 331.97 | R | 0.1 |
| 88140278 | 2026-06-01 03:15 | 539411 | 4106 | 28533 | RH828 | CARLISLE | PA | ULSD | 110.35 | 4.220 | 465.68 | R | 0.3 |
| 88140281 | 2026-06-01 03:20 | 539411 | 4106 | 28533 | RH828 | CARLISLE | PA | ULSR | 38.66 | 3.723 | 143.93 | R | 0.6 |
| 88140289 | 2026-06-01 03:37 | 111530 | 4105 | 29394 | TP153 | CARLISLE | PA | ULSD | 113.10 | 4.271 | 483.05 | R | 0.5 |
| 88140290 | 2026-06-01 03:40 | 570736 | 3209 | 28724 | BB152 | ROLLA | MO | ULSD | 80.59 | 3.529 | 284.40 | V | 0.2 |
| 88140291 | 2026-06-01 03:44 | 242164 | 4102 | 20392 | CL481 | HOUSTON | TX | ULSD | 96.86 | 3.497 | 338.72 | R | 0.1 |
| 88140299 | 2026-06-01 04:14 | 636489 | 4210 | 28217 | BB526 | SALINA | KS | ULSD | 119.46 | 3.563 | 425.64 | R | 0.5 |
| 88140300 | 2026-06-01 04:25 | 749382 | 5007 | 22839 | TP109 | SIKESTON | MO | ULSD | 186.11 | 3.485 | 648.59 | R | 0.0 |
| 88140308 | 2026-06-01 04:28 | 547772 | 4455 | 21413 | CL143 | MILWAUKEE | WI | ULSD | 144.21 | 3.668 | 528.96 | V | 0.5 |
| 88140315 | 2026-06-01 04:29 | 749382 | 5007 | 22839 | TP109 | SIKESTON | MO | ULSR | 21.96 | 3.050 | 66.98 | R | 0.1 |
| 88140318 | 2026-06-01 04:34 | 191381 | 4608 | 26368 | CL601 | MINNEAPOLIS | MN | ULSD | 181.11 | 3.651 | 661.23 | F | 0.4 |
| 88140325 | 2026-06-01 04:34 | 561515 | 4202 | 22204 | BB340 | OKLAHOMA CITY | OK | ULSD | 192.44 | 3.543 | 681.81 | R | 0.9 |
| 88140330 | 2026-06-01 04:37 | 596549 | 4426 | 20593 | BB292 | NASHVILLE | TN | ULSD | 112.51 | 3.557 | 400.20 | V | 0.0 |
| 88140335 | 2026-06-01 04:38 | 387870 | 4478 | 21489 | TP397 | LAREDO | TX | ULSD | 172.09 | 3.528 | 607.13 | V | 0.2 |
| 88140338 | 2026-06-01 04:45 | 561515 | 4202 | 22204 | BB340 | OKLAHOMA CITY | OK | ULSR | 43.10 | 3.024 | 130.33 | R | 0.1 |
| 88140344 | 2026-06-01 05:06 | 947349 | 4186 | 23001 | MW200 | MEMPHIS | TN | ULSD | 92.14 | 3.629 | 334.38 | R | 0.3 |
| 88140350 | 2026-06-01 05:10 | 947349 | 4186 | 23001 | MW200 | MEMPHIS | TN | ULSR | 27.08 | 3.076 | 83.30 | R | 0.3 |
| 88140357 | 2026-06-01 05:18 | 565798 | 4457 | 22520 | BB498 | MILWAUKEE | WI | ULSD | 182.05 | 3.614 | 657.93 | V | 0.5 |
| 88140358 | 2026-06-01 05:21 | 749382 | 5007 | 22839 | TP109 | SIKESTON | MO | CASH |   |   | 165.00 | R | 0.1 |
| 88140361 | 2026-06-01 05:22 | 920797 | 4469 | 27601 | MW659 | BIRMINGHAM | AL | ULSD | 108.80 | 3.622 | 394.07 | V | 0.1 |
| 88140364 | 2026-06-01 05:24 | 264284 | 4183 | 22033 | TP718 | DENVER | CO | ULSD | 199.83 | 3.673 | 733.98 | R | 0.5 |
| 88140372 | 2026-06-01 05:27 | 125527 | 4110 | 21876 | MW328 | DAYTON | OH | ULSD | 186.23 | 3.848 | 716.61 | R | 0.2 |
| 88140378 | 2026-06-01 05:32 | 419906 | 4142 | 20458 | CL677 | MERIDIAN | MS | ULSD | 187.32 | 3.586 | 671.73 | R | 0.2 |
| 88140385 | 2026-06-01 05:34 | 125527 | 4110 | 21876 | MW328 | DAYTON | OH | ULSR | 41.85 | 3.365 | 140.83 | R | 1.2 |
| 88140392 | 2026-06-01 05:37 | 264284 | 4183 | 22033 | TP718 | DENVER | CO | ULSR | 37.41 | 3.148 | 117.77 | R | 0.9 |
| 88140396 | 2026-06-01 05:44 | 107048 | 4464 | 20244 | BB352 | MERIDIAN | MS | ULSD | 175.61 | 3.489 | 612.70 | V | 0.0 |
| 88140403 | 2026-06-01 05:45 | 419906 | 4142 | 20458 | CL677 | MERIDIAN | MS | ULSR | 26.24 | 2.973 | 78.01 | R | 0.6 |
| 88140405 | 2026-06-01 05:51 | 504993 | 4412 | 29363 | BB352 | MERIDIAN | MS | ULSD | 206.18 | 3.544 | 730.70 | V | 0.4 |
| 88140407 | 2026-06-01 06:02 | 128499 | 4123 | 22166 | RH219 | LOUISVILLE | KY | ULSD | 97.34 | 3.671 | 357.34 | R | 0.4 |
| 88140413 | 2026-06-01 06:03 | 277426 | 4134 | 23032 | CL672 | KNOXVILLE | TN | ULSD | 137.01 | 3.639 | 498.58 | R | 0.1 |
| 88140422 | 2026-06-01 06:08 | 504993 | 4412 | 29363 | BB352 | MERIDIAN | MS | DEF | 16.78 | 3.787 | 63.55 | V | 0.7 |
| 88140428 | 2026-06-01 06:12 | 482442 | 4609 | 21029 | CL121 | SAINT ROBERT | MO | ULSD | 136.45 | 3.484 | 475.39 | F | 0.2 |
| 88140434 | 2026-06-01 06:45 | 705095 | 3229 | 28904 | CL121 | SAINT ROBERT | MO | ULSD | 85.01 | 3.578 | 304.17 | V | 0.5 |
| 88140437 | 2026-06-01 06:46 | 496208 | 5017 | 20964 | TP288 | ATLANTA | GA | ULSD | 216.47 | 3.673 | 795.09 | R | 0.3 |
| 88140440 | 2026-06-01 06:47 | 144682 | 3217 | 26772 | BB152 | ROLLA | MO | ULSD | 76.85 | 3.520 | 270.51 | V | 0.5 |
| 88140446 | 2026-06-01 06:49 | 964175 | 4211 | 22227 | MW500 | DALLAS | TX | ULSD | 192.30 | 3.446 | 662.67 | R | 0.0 |
| 88140453 | 2026-06-01 06:52 | 496208 | 5017 | 20964 | TP288 | ATLANTA | GA | ULSR | 37.54 | 3.100 | 116.37 | R | 0.1 |
| 88140454 | 2026-06-01 06:53 | 144682 | 3217 | 26772 | BB152 | ROLLA | MO | DEF | 15.97 | 3.799 | 60.67 | V | 0.1 |
| 88140459 | 2026-06-01 06:57 | 964175 | 4211 | 22227 | MW500 | DALLAS | TX | DEF | 16.81 | 3.780 | 63.54 | R | 0.3 |
| 88140465 | 2026-06-01 07:03 | 964175 | 4211 | 22227 | MW500 | DALLAS | TX | ULSR | 33.96 | 2.916 | 99.03 | R | 0.1 |
| 88140466 | 2026-06-01 07:07 | 984620 | 4108 | 20624 | BB154 | MOUNT VERNON | IL | ULSD | 96.08 | 4.012 | 385.47 | R | 0.3 |
| 88140467 | 2026-06-01 07:11 | 114877 | 4462 | 29546 | BB572 | CHEYENNE | WY | ULSD | 126.63 | 3.694 | 467.77 | R | 0.2 |
| 88140473 | 2026-06-01 07:12 | 287313 | 3234 | 22667 | CL121 | SAINT ROBERT | MO | ULSD | 106.06 | 3.529 | 374.29 | V | 0.6 |
| 88140478 | 2026-06-01 07:15 | 114877 | 4462 | 29546 | BB572 | CHEYENNE | WY | ULSR | 40.29 | 3.122 | 125.79 | R | 0.5 |
| 88140480 | 2026-06-01 07:17 | 292759 | 3254 | 23208 | MW816 | BIG CABIN | OK | ULSD | 86.39 | 3.500 | 302.37 | V | 1.1 |
| 88140487 | 2026-06-01 07:30 | 650917 | 3225 | 29812 | MW214 | KANSAS CITY | MO | ULSD | 71.53 | 3.543 | 253.43 | V | 0.3 |
| 88140491 | 2026-06-01 07:30 | 287313 | 3234 | 22667 | CL121 | SAINT ROBERT | MO | DEF | 11.42 | 3.743 | 42.75 | V | 0.0 |
| 88140497 | 2026-06-01 07:35 | 865002 | 4192 | 25721 | TP765 | WACO | TX | ULSD | 122.27 | 3.470 | 424.28 | R | 0.4 |
| 88140504 | 2026-06-01 07:36 | 351665 | 5004 | 20405 | TP288 | ATLANTA | GA | ULSD | 212.35 | 3.664 | 778.05 | V | 0.4 |

… (20,483 more rows in the original file)

## unit\_master.csv

[Open the file](inputs/unit_master.csv) · CSV table, 22 KB

| UNIT | FLEET | MAKE\_MODEL | MODEL\_YR | TANK\_GAL | SEATS | IN\_SERVICE | TERMINAL | CARD |
|---|---|---|---|---|---|---|---|---|
| 3200 | DC | INTL LT625 DAYCAB | 2020 | 150 | 1 | 2019-12-01 | JOPLIN | 741004 |
| 3201 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 150 | 1 | 2021-03-03 | SPRINGFIELD | 197945 |
| 3202 | DC | FREIGHTLINER CASCADIA DAYCAB | 2019 | 120 | 1 | 2019-02-08 | SPRINGFIELD | 911418 |
| 3203 | DC | INTL LT625 DAYCAB | 2021 | 100 | 1 | 2021-02-07 | JOPLIN | 449107 |
| 3204 | DC | INTL LT625 DAYCAB | 2021 | 120 | 1 | 2020-11-22 | SPRINGFIELD | 145666 |
| 3205 | DC | INTL LT625 DAYCAB | 2020 | 150 | 1 | 2020-01-17 | KANSAS CITY | 122168 |
| 3206 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2023-02-01 | JOPLIN | 580991 |
| 3207 | DC | INTL LT625 DAYCAB | 2020 | 120 | 1 | 2019-12-22 | SPRINGFIELD | 432674 |
| 3208 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 120 | 1 | 2020-03-11 | KANSAS CITY | 781146 |
| 3209 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 150 | 1 | 2020-09-25 | KANSAS CITY | 570736 |
| 3210 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 100 | 1 | 2023-02-18 | SPRINGFIELD | 780936 |
| 3211 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 150 | 1 | 2023-02-10 | SPRINGFIELD | 688744 |
| 3212 | DC | INTL LT625 DAYCAB | 2021 | 150 | 1 | 2021-02-25 | JOPLIN | 881854 |
| 3213 | DC | INTL LT625 DAYCAB | 2019 | 120 | 1 | 2019-04-28 | JOPLIN | 826260 |
| 3214 | DC | INTL LT625 DAYCAB | 2021 | 100 | 1 | 2020-09-02 | SPRINGFIELD | 657959 |
| 3215 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2023-03-16 | JOPLIN | 219474 |
| 3216 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 150 | 1 | 2022-12-08 | SPRINGFIELD | 766661 |
| 3217 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2022-09-06 | JOPLIN | 144682 |
| 3218 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2022-12-24 | KANSAS CITY | 732504 |
| 3219 | DC | FREIGHTLINER CASCADIA DAYCAB | 2019 | 120 | 1 | 2018-11-22 | KANSAS CITY | 380838 |
| 3220 | DC | INTL LT625 DAYCAB | 2021 | 120 | 1 | 2021-01-17 | KANSAS CITY | 248443 |
| 3221 | DC | INTL LT625 DAYCAB | 2023 | 120 | 1 | 2022-09-22 | SPRINGFIELD | 776606 |
| 3222 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 100 | 1 | 2021-02-26 | KANSAS CITY | 883638 |
| 3223 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 100 | 1 | 2021-01-20 | JOPLIN | 823498 |
| 3224 | DC | INTL LT625 DAYCAB | 2021 | 150 | 1 | 2021-01-26 | SPRINGFIELD | 171783 |
| 3225 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 100 | 1 | 2021-04-14 | SPRINGFIELD | 650917 |
| 3226 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 120 | 1 | 2023-02-03 | SPRINGFIELD | 438614 |
| 3227 | DC | INTL LT625 DAYCAB | 2020 | 100 | 1 | 2020-02-20 | SPRINGFIELD | 452541 |
| 3228 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 100 | 1 | 2020-08-27 | JOPLIN | 424547 |
| 3229 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 150 | 1 | 2020-04-18 | SPRINGFIELD | 705095 |
| 3230 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 100 | 1 | 2022-11-02 | JOPLIN | 416600 |
| 3231 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 100 | 1 | 2019-09-23 | JOPLIN | 297180 |
| 3232 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 100 | 1 | 2020-03-23 | SPRINGFIELD | 143454 |
| 3233 | DC | INTL LT625 DAYCAB | 2020 | 100 | 1 | 2020-03-06 | SPRINGFIELD | 976279 |
| 3234 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 150 | 1 | 2022-11-27 | SPRINGFIELD | 287313 |
| 3235 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 150 | 1 | 2019-12-27 | SPRINGFIELD | 347974 |
| 3236 | DC | INTL LT625 DAYCAB | 2020 | 100 | 1 | 2019-10-23 | KANSAS CITY | 417488 |
| 3237 | DC | FREIGHTLINER CASCADIA DAYCAB | 2021 | 100 | 1 | 2020-08-17 | SPRINGFIELD | 782256 |
| 3238 | DC | INTL LT625 DAYCAB | 2019 | 100 | 1 | 2018-09-21 | JOPLIN | 384309 |
| 3239 | DC | INTL LT625 DAYCAB | 2020 | 100 | 1 | 2019-10-04 | KANSAS CITY | 851141 |
| 3240 | DC | INTL LT625 DAYCAB | 2023 | 120 | 1 | 2022-12-20 | JOPLIN | 232392 |
| 3241 | DC | FREIGHTLINER CASCADIA DAYCAB | 2019 | 120 | 1 | 2018-11-21 | JOPLIN | 175285 |
| 3242 | DC | INTL LT625 DAYCAB | 2019 | 100 | 1 | 2018-09-27 | SPRINGFIELD | 341861 |
| 3243 | DC | INTL LT625 DAYCAB | 2023 | 150 | 1 | 2022-11-10 | JOPLIN | 238126 |
| 3244 | DC | INTL LT625 DAYCAB | 2020 | 100 | 1 | 2020-03-18 | SPRINGFIELD | 418916 |
| 3245 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2022-12-17 | SPRINGFIELD | 928649 |
| 3246 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2023-02-19 | SPRINGFIELD | 934270 |
| 3247 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 150 | 1 | 2022-11-18 | SPRINGFIELD | 783460 |
| 3248 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 150 | 1 | 2019-08-02 | SPRINGFIELD | 997620 |
| 3249 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 150 | 1 | 2020-03-08 | KANSAS CITY | 797388 |
| 3250 | DC | INTL LT625 DAYCAB | 2019 | 120 | 1 | 2018-11-16 | KANSAS CITY | 719757 |
| 3251 | DC | FREIGHTLINER CASCADIA DAYCAB | 2019 | 120 | 1 | 2019-02-15 | KANSAS CITY | 308183 |
| 3252 | DC | INTL LT625 DAYCAB | 2019 | 150 | 1 | 2018-11-22 | SPRINGFIELD | 428094 |
| 3253 | DC | INTL LT625 DAYCAB | 2023 | 100 | 1 | 2022-11-06 | SPRINGFIELD | 750775 |
| 3254 | DC | FREIGHTLINER CASCADIA DAYCAB | 2023 | 120 | 1 | 2022-11-28 | KANSAS CITY | 292759 |
| 3255 | DC | FREIGHTLINER CASCADIA DAYCAB | 2019 | 120 | 1 | 2018-11-04 | KANSAS CITY | 504342 |
| 3256 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 100 | 1 | 2019-09-13 | SPRINGFIELD | 325047 |
| 3257 | DC | FREIGHTLINER CASCADIA DAYCAB | 2020 | 150 | 1 | 2020-03-22 | SPRINGFIELD | 684403 |
| 4100 | RF | FREIGHTLINER CASCADIA | 2025 | 240 | 2 | 2024-11-16 | SPRINGFIELD | 884047 |

… (277 more rows in the original file)
