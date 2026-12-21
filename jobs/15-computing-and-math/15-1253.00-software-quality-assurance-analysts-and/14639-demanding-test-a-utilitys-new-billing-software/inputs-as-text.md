# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBS\_26.2\_release\_notes.txt

[Open the file](inputs/CBS_26.2_release_notes.txt) · text, 2 KB

```
CBS 26.2 RELEASE NOTES                         Customer Systems Development
Owner: Igor Garrett            Last update: 14-May-2026
Change request: CR-48817 (July 1 rates)
=====================================================================

26.2.0.118   14-May-2026   <-- build offered for release
  - TIME-LIB    Interval clock conversion now reads the billing clock from
                parameters (was fixed offset). Summer and winter periods
                unit tested.
  - BILL-PRINT  New line for super off-peak on Rate RTU.
  - Log level lowered on RATE-DATE, was filling the disk.

26.2.0.117   06-May-2026
  - TABLES      Final prices loaded from the May 1 compliance filing.
  - DEMAND      Ratchet percentage moved to parameters and set from the
                compliance filing.
  - ASSIST      Span bills: prior monthly credit through June, percentage
                from July 1.

26.2.0.116   22-Apr-2026
  - NEB-BANK    Bank lookup rewritten (PERF-2207). One read per customer in
                place of one per month. Nightly rating run down from 4h 50m
                to 3h 35m. No change to bills.
  - BILL-PRINT  Rate RTU messages, English and French.

26.2.0.115   09-Apr-2026
  - TABLES      Holiday table loaded for Rate RTU, 2026 and 2027.
  - TIME-LIB    First cut of on-peak, off-peak, super off-peak.

26.2.0.114   19-Mar-2026
  - RATE-DATE   Effective dates now held as UTC date-times in line with the
                new data standard. Replaces plain dates.
  - DEMAND      Ratchet, first cut at the proposed percentage.
  - ASSIST      Percentage credit, first cut.

Switches
  RTU_ACTIVE_SW   Y/N. N leaves enrolled customers on Rate A at the current
                  price set. No build needed.
  RATCHET_SW      Y/N. N bills measured demand only.
  Nothing else in 26.2 is on a switch.

Known issues
  None open against 26.2.0.118.

Not changed in 26.2
  Lighting. Meter read import. Payment posting. Collections.
```

## CR-48817\_July\_rates\_v1.2.docx

[Open the file](inputs/CR-48817_July_rates_v1.2.docx) · Word document, 38 KB

| Field            | Detail                                |
|------------------|---------------------------------------|
| System           | CBS, customer billing system          |
| Release          | 26.2                                  |
| Requested by     | Soo-ah Robinson, Rates and Regulatory |
| Business analyst | Jacob Ellis, Customer Systems         |
| Development      | Igor Garrett                          |
| Priority         | Regulatory                            |
| Version          | 1.2, March 3, 2026                    |

#### 1. What is changing

Kennebec Atlantic Power Delivery has asked the Maine Public Utilities Commission for new delivery prices from July 1, 2026 (Docket No. 2025-00318). CBS has to bill them from that date. The change has four parts.

| Part                  | Change                                                               | Rates   |
|-----------------------|----------------------------------------------------------------------|---------|
| 1\. Prices            | New delivery prices. Bills that span July 1 are divided by days.     | A, S, M |
| 2\. Time-of-use       | New optional residential rate billed from hourly interval data       | RTU     |
| 3\. Billing demand    | Billing demand may not fall below a share of the prior 11-month peak | M       |
| 4\. Assistance credit | Fixed monthly credit becomes a percentage of delivery charges        | A, RTU  |

Not in scope: outdoor lighting, net energy billing, supply prices, the bill design other than the new Rate RTU lines.

#### 2. Requirements

| ID   | Requirement                                                                                                            |
|------|------------------------------------------------------------------------------------------------------------------------|
| R1.1 | Bill the new prices for service on and after the effective date.                                                       |
| R1.2 | Divide a spanning bill by days as the tariff sets out.                                                                 |
| R1.3 | Keep existing treatment of short and long billing periods.                                                             |
| R2.1 | Convert MDM interval clock to the clock named in the tariff.                                                           |
| R2.2 | Assign every hour of the calendar month to on-peak, off-peak or super off-peak.                                        |
| R2.3 | Treat weekends and tariff holidays as having no on-peak hours.                                                         |
| R2.4 | Provide a switch so enrolled customers can stay on Rate A if the rate is not ready.                                    |
| R3.1 | Compare measured demand with the set share of the highest measured demand of the prior 11 months and bill the greater. |
| R3.2 | Apply R3.1 to service on and after the effective date only.                                                            |
| R4.1 | Apply the tier percentage to delivery charges for service on and after the effective date.                             |
| R4.2 | Divide the fixed credit by days on spanning bills.                                                                     |
| R5.1 | Customers and rates outside scope see no change in what they are billed or in the balances we hold for them.           |

Prices and percentages in this document are those proposed in the petition. Once the Commission has ruled, the compliance filing governs.

#### 3. Test deck

Christina Powell builds the deck from masked accounts. QA3 runs with the clock set forward. Make-up agreed on March 3:

| Scenario                  | What it is for                                                                          | Bills |
|---------------------------|-----------------------------------------------------------------------------------------|-------|
| PRICE-SPAN                | Bills that include June 30 and July 1                                                   | 173   |
| PRICE-FULL                | Bills wholly at the new prices                                                          | 87    |
| ASSIST-SPAN, ASSIST-FULL  | Customers on each assistance tier                                                       | 40    |
| NEB-SPAN, NEB-FULL        | Net energy billing accounts with a credit bank                                          | 32    |
| LONG-SHORT                | Billing periods under 26 or over 35 days                                                | 6     |
| RATCHET                   | Rate M accounts with measured demand between 60% and 80% of the prior peak              | 6     |
| CONTROL                   | Outdoor lighting                                                                        | 10    |
| RTU-JUL, RTU-NOV, RTU-JAN | 48 interval points, three months each. Mix of electric vehicles, heat pumps and neither | 144   |

#### 4. Sign-off needed

Rates and Regulatory, Billing Operations (Judy Marshall), QA (Pamela Long), then the change board (Tyrone Papadakis, chair).

#### Appendix A. Proposed prices

| Charge                 | A        | S        | M        |
|------------------------|----------|----------|----------|
| Customer, per month    | 29.88    | 34.75    | 52.35    |
| Demand, per kW         |          |          | 13.97    |
| Distribution, per kWh  | 0.079318 | 0.071360 | 0.020115 |
| Transmission, per kWh  | 0.046905 | 0.043240 | 0.023180 |
| Public policy, per kWh | 0.008240 | 0.008240 | 0.008240 |

| Rate RTU                | Proposed |
|-------------------------|----------|
| Customer, per month     | 32.50    |
| On-peak, per kWh        | 0.214600 |
| Off-peak, per kWh       | 0.079850 |
| Super off-peak, per kWh | 0.041200 |
| Public policy, per kWh  | 0.008240 |

| Other                            | Proposed                                                  |
|----------------------------------|-----------------------------------------------------------|
| Rate M billing demand floor      | 80% of the highest measured demand of the prior 11 months |
| Assistance credit, tiers 1, 2, 3 | 15%, 30%, 45% of delivery charges                         |

#### Revision history

| Version | Date         | Who      | Change                    |
|---------|--------------|----------|---------------------------|
| 1.0     | Jan 22, 2026 | J. Ellis | First issue               |
| 1.1     | Feb 20, 2026 | J. Ellis | Switch for Rate RTU added |
| 1.2     | Mar 3, 2026  | J. Ellis | Test deck make-up added   |

## Commission\_order\_2026-04-21.pdf

[Open the file](inputs/Commission_order_2026-04-21.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Order
- 1 -
Docket No. 2025-00318
STATE OF MAINE
PUBLIC UTILITIES COMMISSION
KENNEBEC ATLANTIC POWER DELIVERY COMPANY
Docket No. 2025-00318
Request for Approval of Delivery Prices and Rate Design
April 21, 2026
ORDER
I. SUMMARY
We approve a stipulation that sets delivery prices for Kennebec Atlantic Power Delivery Company (the
Company) for service from July 1, 2026. We direct two changes to Rate M, approve a residential
time-of-use rate, and replace the fixed Assistance Program credit with a percentage credit.
II. BACKGROUND
The Company filed its petition on October 17, 2025. The Office of the Public Advocate, an association of
lodging and seafood businesses, and two individual customers intervened. Public hearings were held in
Portland on January 13, 2026 and in Bangor on January 15, 2026. A stipulation signed by all parties but one
was filed on March 20, 2026.
III. DISCUSSION
A. Delivery prices. The stipulated prices produce an increase of $46.8 million a year in distribution revenue
and pass through the transmission charges that take effect on the same date. No party opposed the prices for
residential and small general service customers. We find them just and reasonable.
B. Rate M. The Company now bills demand at the level measured each month. It proposed to bill no less
than 80 percent of the highest demand of the preceding 11 months. The intervening association showed that
inns, processors and boatyards that run for part of the year would bear a large share of the increase. The
Company answered that its equipment must be sized for the peak whether or not it is used. Both points have
merit. We set the share at 60 percent, and reduce the proposed demand charge to $13.42 per kW.
C. Time-of-use rate. Rate RTU is optional. The Company told us it would be ready on July 1 and has begun
to enroll customers. Commission staff asked for room for the billing work. We do not wish to see the rate
rushed, and we do not wish to see it drift. We set an outer date.
D. Assistance Program. A fixed credit gives the most help to those who use the least. The percentage credit
moves with the bill. The agencies that certify customers have confirmed that they can support the change for
July 1.
E. Timing. The Company asked for leave to defer any revenue lost if its billing system is not ready. We
decline. The Company chose the date and controls the work.
IV. ORDERING PARAGRAPHS
1. The stipulation filed on March 20, 2026 is approved as modified in this Order.
2. The Company shall file tariff sheets that comply with this Order by May 1, 2026.

--- page 2 of 2 ---
Order
- 2 -
Docket No. 2025-00318
3. The prices for Rates A, S and M, the Rate M billing demand provision and the Assistance Program credit
shall apply to service rendered on and after July 1, 2026.
4. Rate RTU shall be open to customers, and customers who have enrolled shall be billed on it, no later than
October 1, 2026.
5. Amounts not billed because of a delay in putting these prices into effect shall not be deferred or recovered
from customers later.
6. The Company shall report the number of customers on Rate RTU by January 31, 2027 and yearly after
that.
Dated at Hallowell, Maine, this 21st day of April, 2026.
BY ORDER OF THE COMMISSION
```

## QA3\_run\_log\_R0515.txt

[Open the file](inputs/QA3_run_log_R0515.txt) · text, 13 KB

```
2026-05-15 18:02:41 INFO  QA3 batch start  operator=cpowell  deck=test_deck_R0515.csv rows=498
2026-05-15 18:11:51 INFO  [R0515B] build 26.1.4.209 deployed, checksum ok
2026-05-15 18:14:32 INFO  [R0515B] accounts loaded 402, bills requested 498
2026-05-15 18:15:18 INFO  [R0515B] bank balances loaded for 32 net energy billing accounts
2026-05-15 18:17:38 INFO  [R0515B] clock set 2026-07-01
2026-05-15 18:18:09 INFO  [R0515B] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 18:26:21 INFO  [R0515B] clock set 2026-07-02
2026-05-15 18:26:24 INFO  [R0515B] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-15 18:30:54 INFO  [R0515B] clock set 2026-07-06
2026-05-15 18:32:18 INFO  [R0515B] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 18:38:10 INFO  [R0515B] clock set 2026-07-07
2026-05-15 18:39:50 INFO  [R0515B] rated 12 bills, 0 rejected  (A:8, S:2, M:2)
2026-05-15 18:41:32 INFO  [R0515B] clock set 2026-07-08
2026-05-15 18:42:28 INFO  [R0515B] rated 12 bills, 0 rejected  (A:8, S:2, M:2)
2026-05-15 18:49:19 INFO  [R0515B] clock set 2026-07-09
2026-05-15 18:51:01 INFO  [R0515B] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-15 18:59:28 INFO  [R0515B] clock set 2026-07-10
2026-05-15 18:59:36 INFO  [R0515B] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 19:04:34 INFO  [R0515B] clock set 2026-07-13
2026-05-15 19:05:02 INFO  [R0515B] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 19:13:32 INFO  [R0515B] clock set 2026-07-14
2026-05-15 19:14:46 INFO  [R0515B] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 19:20:13 INFO  [R0515B] clock set 2026-07-15
2026-05-15 19:20:41 INFO  [R0515B] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-15 19:23:22 INFO  [R0515B] clock set 2026-07-16
2026-05-15 19:24:02 INFO  [R0515B] rated 11 bills, 0 rejected  (A:7, S:2, M:2)
2026-05-15 19:25:27 INFO  [R0515B] clock set 2026-07-17
2026-05-15 19:25:47 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 19:28:02 INFO  [R0515B] clock set 2026-07-20
2026-05-15 19:29:26 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 19:36:43 INFO  [R0515B] clock set 2026-07-21
2026-05-15 19:36:55 INFO  [R0515B] rated 11 bills, 0 rejected  (A:7, S:2, M:1, L:1)
2026-05-15 19:45:15 INFO  [R0515B] clock set 2026-07-22
2026-05-15 19:46:19 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 19:48:16 INFO  [R0515B] clock set 2026-07-23
2026-05-15 19:49:05 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 19:52:08 INFO  [R0515B] clock set 2026-07-24
2026-05-15 19:52:47 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 19:58:11 INFO  [R0515B] clock set 2026-07-27
2026-05-15 19:58:26 INFO  [R0515B] rated 12 bills, 0 rejected  (A:7, S:2, M:2, L:1)
2026-05-15 20:02:10 INFO  [R0515B] clock set 2026-07-28
2026-05-15 20:02:46 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 20:07:55 INFO  [R0515B] clock set 2026-07-29
2026-05-15 20:08:41 INFO  [R0515B] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-15 20:13:14 INFO  [R0515B] clock set 2026-07-31
2026-05-15 20:13:21 INFO  [R0515B] rated 48 bills, 0 rejected
2026-05-15 20:16:22 INFO  [R0515B] clock set 2026-08-03
2026-05-15 20:16:25 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 20:21:44 INFO  [R0515B] clock set 2026-08-04
2026-05-15 20:21:54 INFO  [R0515B] rated 8 bills, 0 rejected  (A:4, S:2, M:1, L:1)
2026-05-15 20:26:50 INFO  [R0515B] clock set 2026-08-05
2026-05-15 20:28:11 INFO  [R0515B] rated 8 bills, 0 rejected  (A:5, S:2, M:1)
2026-05-15 20:30:32 INFO  [R0515B] clock set 2026-08-06
2026-05-15 20:30:37 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 20:34:01 INFO  [R0515B] clock set 2026-08-07
2026-05-15 20:35:12 INFO  [R0515B] rated 8 bills, 0 rejected  (A:4, S:3, M:1)
2026-05-15 20:37:15 INFO  [R0515B] clock set 2026-08-10
2026-05-15 20:38:54 INFO  [R0515B] rated 8 bills, 0 rejected  (A:5, S:1, M:1, L:1)
2026-05-15 20:39:45 INFO  [R0515B] clock set 2026-08-11
2026-05-15 20:40:06 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 20:47:14 INFO  [R0515B] clock set 2026-08-12
2026-05-15 20:47:47 INFO  [R0515B] rated 7 bills, 0 rejected  (A:4, S:2, M:1)
2026-05-15 20:48:20 WARN  [R0515B] database connection dropped, retry 1 ok
2026-05-15 20:52:46 INFO  [R0515B] clock set 2026-08-13
2026-05-15 20:52:48 INFO  [R0515B] rated 7 bills, 0 rejected  (A:5, S:1, M:1)
2026-05-15 20:54:33 INFO  [R0515B] clock set 2026-08-14
2026-05-15 20:54:56 INFO  [R0515B] rated 7 bills, 0 rejected  (A:4, S:1, M:1, L:1)
2026-05-15 21:01:39 INFO  [R0515B] clock set 2026-08-17
2026-05-15 21:01:44 INFO  [R0515B] rated 8 bills, 0 rejected  (A:4, S:3, M:1)
2026-05-15 21:08:01 INFO  [R0515B] clock set 2026-08-18
2026-05-15 21:08:17 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 21:15:20 INFO  [R0515B] clock set 2026-08-19
2026-05-15 21:16:42 INFO  [R0515B] rated 5 bills, 0 rejected  (A:3, S:1, M:1)
2026-05-15 21:23:22 INFO  [R0515B] clock set 2026-08-20
2026-05-15 21:23:55 INFO  [R0515B] rated 7 bills, 0 rejected  (A:3, S:2, M:1, L:1)
2026-05-15 21:29:19 INFO  [R0515B] clock set 2026-08-21
2026-05-15 21:29:32 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 21:34:41 INFO  [R0515B] clock set 2026-08-24
2026-05-15 21:35:14 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 21:43:00 INFO  [R0515B] clock set 2026-08-25
2026-05-15 21:43:16 INFO  [R0515B] rated 7 bills, 0 rejected  (A:4, S:2, M:1)
2026-05-15 21:51:43 INFO  [R0515B] clock set 2026-08-26
2026-05-15 21:53:20 INFO  [R0515B] rated 7 bills, 0 rejected  (A:4, S:1, M:1, L:1)
2026-05-15 21:55:46 INFO  [R0515B] clock set 2026-08-27
2026-05-15 21:56:16 INFO  [R0515B] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-15 22:03:43 INFO  [R0515B] clock set 2026-08-28
2026-05-15 22:03:50 INFO  [R0515B] rated 6 bills, 0 rejected  (A:3, S:2, M:1)
2026-05-15 22:05:14 INFO  [R0515B] clock set 2026-11-30
2026-05-15 22:06:00 INFO  [R0515B] rated 48 bills, 0 rejected
2026-05-15 22:12:54 INFO  [R0515B] clock set 2027-01-31
2026-05-15 22:14:33 INFO  [R0515B] rated 48 bills, 0 rejected
2026-05-15 22:18:43 INFO  [R0515B] complete, 498 bills written, 0 rejected, 0 errors
2026-05-15 23:40:41 INFO  [R0515C] build 26.2.0.118 deployed, checksum ok
2026-05-15 23:43:54 INFO  [R0515C] accounts loaded 402, bills requested 498
2026-05-15 23:44:02 INFO  [R0515C] bank balances loaded for 32 net energy billing accounts
2026-05-15 23:44:23 INFO  [R0515C] parameters read from cbs_params_QA3.json
2026-05-15 23:45:29 INFO  [R0515C] price set 2026-07 active from 2026-07-01T00:00:00Z
2026-05-15 23:46:10 INFO  [R0515C] switches RTU_ACTIVE_SW=Y RATCHET_SW=Y
2026-05-15 23:48:45 INFO  [R0515C] clock set 2026-07-01
2026-05-15 23:50:27 INFO  [R0515C] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-15 23:56:47 INFO  [R0515C] clock set 2026-07-02
2026-05-15 23:56:55 INFO  [R0515C] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-16 00:01:43 INFO  [R0515C] clock set 2026-07-06
2026-05-16 00:03:10 INFO  [R0515C] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-16 00:10:26 INFO  [R0515C] clock set 2026-07-07
2026-05-16 00:12:00 INFO  [R0515C] rated 12 bills, 0 rejected  (A:8, S:2, M:2)
2026-05-16 00:20:20 INFO  [R0515C] clock set 2026-07-08
2026-05-16 00:20:36 INFO  [R0515C] rated 12 bills, 0 rejected  (A:8, S:2, M:2)
2026-05-16 00:25:11 INFO  [R0515C] clock set 2026-07-09
2026-05-16 00:25:32 INFO  [R0515C] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-16 00:32:43 INFO  [R0515C] clock set 2026-07-10
2026-05-16 00:33:44 INFO  [R0515C] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-16 00:39:28 INFO  [R0515C] clock set 2026-07-13
2026-05-16 00:40:04 INFO  [R0515C] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-16 00:45:15 INFO  [R0515C] clock set 2026-07-14
2026-05-16 00:45:48 INFO  [R0515C] rated 11 bills, 0 rejected  (A:8, S:2, M:1)
2026-05-16 00:52:54 INFO  [R0515C] clock set 2026-07-15
2026-05-16 00:52:59 INFO  [R0515C] rated 12 bills, 0 rejected  (A:8, S:2, M:1, L:1)
2026-05-16 00:57:58 INFO  [R0515C] clock set 2026-07-16
2026-05-16 00:59:37 INFO  [R0515C] rated 11 bills, 0 rejected  (A:7, S:2, M:2)
2026-05-16 01:04:02 INFO  [R0515C] clock set 2026-07-17
2026-05-16 01:04:05 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:09:37 INFO  [R0515C] clock set 2026-07-20
2026-05-16 01:09:57 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:10:33 WARN  [R0515C] disk 91 percent on /qa3/work, old logs purged
2026-05-16 01:13:47 INFO  [R0515C] clock set 2026-07-21
2026-05-16 01:15:00 INFO  [R0515C] rated 11 bills, 0 rejected  (A:7, S:2, M:1, L:1)
2026-05-16 01:18:47 INFO  [R0515C] clock set 2026-07-22
2026-05-16 01:19:41 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:21:28 INFO  [R0515C] clock set 2026-07-23
2026-05-16 01:22:19 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:30:01 INFO  [R0515C] clock set 2026-07-24
2026-05-16 01:30:49 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:32:47 INFO  [R0515C] clock set 2026-07-27
2026-05-16 01:34:13 INFO  [R0515C] rated 12 bills, 0 rejected  (A:7, S:2, M:2, L:1)
2026-05-16 01:35:40 INFO  [R0515C] clock set 2026-07-28
2026-05-16 01:35:45 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:40:44 INFO  [R0515C] clock set 2026-07-29
2026-05-16 01:42:15 INFO  [R0515C] rated 10 bills, 0 rejected  (A:7, S:2, M:1)
2026-05-16 01:47:44 INFO  [R0515C] clock set 2026-07-31
2026-05-16 01:49:06 INFO  [R0515C] TIME-LIB period 2026-07 points=48 hours per point=744 gaps=0
2026-05-16 01:50:05 INFO  [R0515C] rated 48 bills, 0 rejected
2026-05-16 01:53:36 INFO  [R0515C] clock set 2026-08-03
2026-05-16 01:55:11 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 01:56:43 INFO  [R0515C] clock set 2026-08-04
2026-05-16 01:57:54 INFO  [R0515C] rated 8 bills, 0 rejected  (A:4, S:2, M:1, L:1)
2026-05-16 02:05:46 INFO  [R0515C] clock set 2026-08-05
2026-05-16 02:06:24 INFO  [R0515C] rated 8 bills, 0 rejected  (A:5, S:2, M:1)
2026-05-16 02:08:16 INFO  [R0515C] clock set 2026-08-06
2026-05-16 02:09:23 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 02:15:45 INFO  [R0515C] clock set 2026-08-07
2026-05-16 02:16:47 INFO  [R0515C] rated 8 bills, 0 rejected  (A:4, S:3, M:1)
2026-05-16 02:23:42 INFO  [R0515C] clock set 2026-08-10
2026-05-16 02:24:44 INFO  [R0515C] rated 8 bills, 0 rejected  (A:5, S:1, M:1, L:1)
2026-05-16 02:27:04 INFO  [R0515C] clock set 2026-08-11
2026-05-16 02:27:52 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 02:30:33 INFO  [R0515C] clock set 2026-08-12
2026-05-16 02:31:16 INFO  [R0515C] rated 7 bills, 0 rejected  (A:4, S:2, M:1)
2026-05-16 02:32:25 INFO  [R0515C] clock set 2026-08-13
2026-05-16 02:32:35 INFO  [R0515C] rated 7 bills, 0 rejected  (A:5, S:1, M:1)
2026-05-16 02:35:19 INFO  [R0515C] clock set 2026-08-14
2026-05-16 02:36:02 INFO  [R0515C] rated 7 bills, 0 rejected  (A:4, S:1, M:1, L:1)
2026-05-16 02:38:40 INFO  [R0515C] clock set 2026-08-17
2026-05-16 02:39:01 INFO  [R0515C] rated 8 bills, 0 rejected  (A:4, S:3, M:1)
2026-05-16 02:46:27 INFO  [R0515C] clock set 2026-08-18
2026-05-16 02:46:52 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 02:47:51 INFO  [R0515C] clock set 2026-08-19
2026-05-16 02:48:01 INFO  [R0515C] rated 5 bills, 0 rejected  (A:3, S:1, M:1)
2026-05-16 02:49:31 INFO  [R0515C] clock set 2026-08-20
2026-05-16 02:50:45 INFO  [R0515C] rated 7 bills, 0 rejected  (A:3, S:2, M:1, L:1)
2026-05-16 02:53:51 INFO  [R0515C] clock set 2026-08-21
2026-05-16 02:54:54 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 02:58:57 INFO  [R0515C] clock set 2026-08-24
2026-05-16 03:00:39 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 03:01:37 INFO  [R0515C] clock set 2026-08-25
2026-05-16 03:02:36 INFO  [R0515C] rated 7 bills, 0 rejected  (A:4, S:2, M:1)
2026-05-16 03:06:31 INFO  [R0515C] clock set 2026-08-26
2026-05-16 03:06:56 INFO  [R0515C] rated 7 bills, 0 rejected  (A:4, S:1, M:1, L:1)
2026-05-16 03:13:01 INFO  [R0515C] clock set 2026-08-27
2026-05-16 03:14:33 INFO  [R0515C] rated 6 bills, 0 rejected  (A:4, S:1, M:1)
2026-05-16 03:18:25 INFO  [R0515C] clock set 2026-08-28
2026-05-16 03:18:48 INFO  [R0515C] rated 6 bills, 0 rejected  (A:3, S:2, M:1)
2026-05-16 03:20:35 INFO  [R0515C] clock set 2026-11-30
2026-05-16 03:22:07 INFO  [R0515C] TIME-LIB period 2026-11 points=48 hours per point=720 gaps=0
2026-05-16 03:22:55 INFO  [R0515C] rated 48 bills, 0 rejected
2026-05-16 03:31:20 INFO  [R0515C] clock set 2027-01-31
2026-05-16 03:31:41 INFO  [R0515C] TIME-LIB period 2027-01 points=48 hours per point=744 gaps=0
2026-05-16 03:31:54 INFO  [R0515C] rated 48 bills, 0 rejected
2026-05-16 03:39:00 INFO  [R0515C] complete, 498 bills written, 0 rejected, 0 errors
2026-05-16 03:39:49 INFO  [R0515C] output bill_out_R0515C_26.2.0.118.csv
2026-05-16 03:41:12 INFO  QA3 batch end  rc=0
```

## Tariff\_compliance\_filing\_2026-05-01.pdf

[Open the file](inputs/Tariff_compliance_filing_2026-05-01.pdf) · PDF, 14 KB

```
--- page 1 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 1
Kennebec Atlantic Power Delivery Company
44 Thames Landing, Portland, Maine 04101
May 1, 2026
Administrative Director
Maine Public Utilities Commission
Augusta, Maine
Re: Docket No. 2025-00318, delivery prices effective July 1, 2026. Compliance filing.
Enclosed are the tariff sheets required by the Order of April 21, 2026. They take effect for service rendered
on and after July 1, 2026.
The sheets differ from those proposed with our petition in two places, both on Rate M and both directed by
the Order. The demand charge is $13.42 per kW, where we had proposed $13.97. The share of the prior peak
used to set billing demand is 60 percent, where we had proposed 80 percent. All other prices are as
proposed.
Sheets enclosed:
Sheet
Revision
Subject
2.1
Fourth
Terms that apply to all delivery rates
3.1
Seventh
Rate A: Residential delivery
3.4
Original
Rate RTU: Residential time-of-use delivery
4.1
Sixth
Rate S: Small general service delivery
5.1
Sixth
Rate M: Medium general service delivery
6.1
Fifth
Rate L: Outdoor lighting
8.1
Third
Assistance Program credit
8.2
Fourth
Net energy billing credits
Questions may be directed to the undersigned.
Soo-ah Robinson
Senior Analyst, Rates and Regulatory
soo-ah.robinson@kennebecatlantic.com

--- page 2 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 2
Kennebec Atlantic Power Delivery Company
Sheet 2.1
Delivery tariff, M.P.U.C. No. 4
Fourth Revision
Terms that apply to all delivery rates
1. Service date. The prices on these sheets apply to service rendered on and after July 1, 2026. Service
rendered through June 30, 2026 is billed at the superseded prices, which are shown for reference.
2. Billing period. A billing period starts on the day after the previous meter reading and ends on the day of
the current meter reading. Both of those days are included.
3. Billing periods that include June 30 and July 1, 2026. For rates that are not billed from interval data,
the customer charge, demand charge and energy of the billing period are divided between the superseded
and the new prices by the number of days of the billing period on each side of the change.
4. Short and long billing periods. The customer charge is for one month. A billing period of 26 to 35 days
is one month. For a shorter or longer period the customer charge is multiplied by the number of days and
divided by 30.
5. Rounding. Each charge on the bill is worked out in full and then rounded once to the nearest cent. Half a
cent is rounded up. Where a charge has a part at each price, the parts are added before rounding.
6. Time. Hours stated in these sheets are Eastern prevailing time.
7. Holidays. Where a rate refers to holidays, they are the off-peak holidays designated by the North
American Electric Reliability Corporation (NERC).
8. Measurement. Demand is the highest average kilowatts over any 15 minutes of the billing period, to one
tenth of a kilowatt. Energy on interval-billed rates is the sum of the hourly readings.
Issued May 1, 2026. Effective July 1, 2026.

--- page 3 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 3
Kennebec Atlantic Power Delivery Company
Sheet 3.1
Delivery tariff, M.P.U.C. No. 4
Seventh Revision
Rate A: Residential delivery
Available to individual residences for domestic use.
Charge
Through June 30, 2026
From July 1, 2026
Customer charge, per month
$27.15
$29.88
Distribution, per kWh
$0.071846
$0.079318
Transmission, per kWh
$0.043127
$0.046905
Public policy charge, per kWh
$0.008240
$0.008240
A customer on the Assistance Program also receives the credit on Sheet 8.1. A customer with a net energy
billing account is billed for energy after the credits on Sheet 8.2.
Issued May 1, 2026. Effective July 1, 2026.

--- page 4 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 4
Kennebec Atlantic Power Delivery Company
Sheet 3.4
Delivery tariff, M.P.U.C. No. 4
Original sheet
Rate RTU: Residential time-of-use delivery
Available to residential customers with an interval meter, at the customer's election. This is a new rate.
Billing periods are calendar months.
Charge
From July 1, 2026
Customer charge, per month
$32.50
On-peak delivery, per kWh
$0.214600
Off-peak delivery, per kWh
$0.079850
Super off-peak delivery, per kWh
$0.041200
Public policy charge, per kWh, all hours
$0.008240
On-peak: 4:00 p.m. to 9:00 p.m., Monday through Friday, except holidays.
Super off-peak: midnight to 6:00 a.m., every day.
Off-peak: all other hours.
A customer who leaves Rate RTU may not return to it for 12 months.
Issued May 1, 2026. Effective July 1, 2026.

--- page 5 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 5
Kennebec Atlantic Power Delivery Company
Sheet 4.1
Delivery tariff, M.P.U.C. No. 4
Sixth Revision
Rate S: Small general service delivery
Available to non-residential customers with measured demand under 25 kW.
Charge
Through June 30, 2026
From July 1, 2026
Customer charge, per month
$31.90
$34.75
Distribution, per kWh
$0.064920
$0.071360
Transmission, per kWh
$0.039815
$0.043240
Public policy charge, per kWh
$0.008240
$0.008240
Issued May 1, 2026. Effective July 1, 2026.

--- page 6 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 6
Kennebec Atlantic Power Delivery Company
Sheet 5.1
Delivery tariff, M.P.U.C. No. 4
Sixth Revision
Rate M: Medium general service delivery
Available to non-residential customers with measured demand of 25 kW to 400 kW.
Charge
Through June 30, 2026
From July 1, 2026
Customer charge, per month
$48.60
$52.35
Demand charge, per kW of billing demand
$11.96
$13.42
Distribution, per kWh
$0.018420
$0.020115
Transmission, per kWh
$0.021560
$0.023180
Public policy charge, per kWh
$0.008240
$0.008240
Billing demand, service through June 30, 2026: the measured demand of the billing period.
Billing demand, service from July 1, 2026: the greater of (a) the measured demand of the billing period
and (b) 60 percent of the highest measured demand in the preceding 11 months. Months before July 2026
count toward (b).
Issued May 1, 2026. Effective July 1, 2026.

--- page 7 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 7
Kennebec Atlantic Power Delivery Company
Sheet 6.1
Delivery tariff, M.P.U.C. No. 4
Fifth Revision
Rate L: Outdoor lighting
Prices on this sheet do not change.
Fixture
Per month
LED, 50 watt class
$11.42
LED, 100 watt class
$14.87
The price covers the fixture, its energy and its upkeep. It is charged per fixture for each monthly bill.
Issued May 1, 2026. Effective July 1, 2026.

--- page 8 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 8
Kennebec Atlantic Power Delivery Company
Sheet 8.1
Delivery tariff, M.P.U.C. No. 4
Third Revision
Assistance Program credit
Available to Rate A and Rate RTU customers certified by the administering agency. The agency assigns the
tier.
Tier
Through June 30, 2026
From July 1, 2026
1
$12.00 per month
15% of delivery charges
2
$26.00 per month
30% of delivery charges
3
$41.00 per month
45% of delivery charges
Delivery charges are all charges on the bill, including the customer charge and the public policy charge. The
percentage is applied to the charges before they are rounded, and the credit is rounded once.
For a billing period that includes June 30 and July 1, 2026, the monthly credit is multiplied by the share of
days through June 30. The percentage is applied to the part of the charges that falls on and after July 1. The
two are added and rounded once.
Issued May 1, 2026. Effective July 1, 2026.

--- page 9 of 9 ---
Kennebec Atlantic Power Delivery Company   Docket No. 2025-00318   Compliance filing of May 1, 2026
Page 9
Kennebec Atlantic Power Delivery Company
Sheet 8.2
Delivery tariff, M.P.U.C. No. 4
Fourth Revision
Net energy billing credits
This sheet is restated without change.
1. Energy a customer sends to the grid in excess of use earns kilowatt-hour credits. Credits are recorded by
the month in which they are earned.
2. Credits reduce billed energy, one for one, down to zero. They do not reduce the customer charge.
3. The oldest credits are used first.
4. A credit not used by the end of the twelfth month after the month in which it was earned expires. Expired
credits are not paid out or restored.
Issued May 1, 2026. Effective July 1, 2026.
```

## auto\_compare\_R0515.xlsx

[Open the file](inputs/auto_compare_R0515.xlsx) · Excel workbook, 281 KB

**Sheet: Summary**

| Auto-compare R0515: CBS 26.2.0.118 vs rate calculator |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run finished 16-May-2026 03:41. Report written 16-May-2026 04:02 by C. Powell |   |   |   |   |   |   |
| Rate | Scenario | Bills | Pass | Fail | Pass % | Net difference \$ |
| A | PRICE-SPAN | 112 | 112 | 0 | 1 | 31.26 |
| A | ASSIST-SPAN | 22 | 18 | 4 | 0.8182 | 4.29 |
| A | NEB-SPAN | 16 | 16 | 0 | 1 | 1.49 |
| A | PRICE-FULL | 42 | 42 | 0 | 1 | 0 |
| A | ASSIST-FULL | 18 | 18 | 0 | 1 | 0 |
| A | NEB-FULL | 16 | 16 | 0 | 1 | 0 |
| A | LONG-SHORT | 4 | 0 | 4 | 0 | -4.98 |
| S | PRICE-SPAN | 40 | 40 | 0 | 1 | 18.3 |
| S | PRICE-FULL | 28 | 28 | 0 | 1 | 0 |
| S | LONG-SHORT | 2 | 0 | 2 | 0 | -2.32 |
| M | PRICE-SPAN | 21 | 10 | 11 | 0.4762 | -370.24 |
| M | RATCHET | 6 | 1 | 5 | 0.1667 | -256.49 |
| M | PRICE-FULL | 17 | 0 | 17 | 0 | -826.05 |
| L | CONTROL | 10 | 10 | 0 | 1 | 0 |
| RTU | RTU-JUL | 48 | 48 | 0 | 1 | 0 |
| RTU | RTU-NOV | 48 | 48 | 0 | 1 | 0 |
| RTU | RTU-JAN | 48 | 48 | 0 | 1 | 0 |
| All |   | 498 | 455 | 43 | 0.9137 | -1404.74 |

**Sheet: Detail**

| Test ID | Account | Rate | Scenario | Bill from | Bill to | Expected \$ | Billed \$ | Difference \$ | Tolerance \$ | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| T0001 | 3015630490 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 88.54 | 88.82 | 0.28 | 0.44 | PASS |
| T0002 | 3091045961 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 112.12 | 112.47 | 0.35 | 0.56 | PASS |
| T0003 | 3020058254 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 77.88 | 78.1 | 0.22 | 0.39 | PASS |
| T0004 | 3011254018 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 106.23 | 106.53 | 0.3 | 0.53 | PASS |
| T0005 | 3061212550 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 60.81 | 60.98 | 0.17 | 0.3 | PASS |
| T0006 | 3059179855 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 97.37 | 97.67 | 0.3 | 0.49 | PASS |
| T0007 | 3057477920 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 54.17 | 54.33 | 0.16 | 0.27 | PASS |
| T0008 | 3063988679 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 105.07 | 105.36 | 0.29 | 0.53 | PASS |
| T0009 | 3027316143 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 87.19 | 87.42 | 0.23 | 0.44 | PASS |
| T0010 | 3058893521 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 84.86 | 85.09 | 0.23 | 0.42 | PASS |
| T0011 | 3027436561 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 69.46 | 69.66 | 0.2 | 0.35 | PASS |
| T0012 | 3099158171 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 113.13 | 113.46 | 0.33 | 0.57 | PASS |
| T0013 | 3048592545 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 59.87 | 60.05 | 0.18 | 0.3 | PASS |
| T0014 | 3011074920 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 73.35 | 73.55 | 0.2 | 0.37 | PASS |
| T0015 | 3048178438 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 150.23 | 150.67 | 0.44 | 0.75 | PASS |
| T0016 | 3027509331 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 87.77 | 88.03 | 0.26 | 0.44 | PASS |
| T0017 | 3022640471 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 174.37 | 174.88 | 0.51 | 0.87 | PASS |
| T0018 | 3076093775 | A | PRICE-SPAN | 2026-06-26 | 2026-07-27 | 132.42 | 132.79 | 0.37 | 0.66 | PASS |
| T0019 | 3048146814 | A | PRICE-SPAN | 2026-06-27 | 2026-07-28 | 113.77 | 114.07 | 0.3 | 0.57 | PASS |
| T0020 | 3094603663 | A | PRICE-SPAN | 2026-06-30 | 2026-07-29 | 135.72 | 136.1 | 0.38 | 0.68 | PASS |
| T0021 | 3095185562 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 65.67 | 65.88 | 0.21 | 0.33 | PASS |
| T0022 | 3051134967 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 93.78 | 94.07 | 0.29 | 0.47 | PASS |
| T0023 | 3064981803 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 76.5 | 76.71 | 0.21 | 0.38 | PASS |
| T0024 | 3039296141 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 107.74 | 108.04 | 0.3 | 0.54 | PASS |
| T0025 | 3020146506 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 67.36 | 67.55 | 0.19 | 0.34 | PASS |
| T0026 | 3010450618 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 55 | 55.17 | 0.17 | 0.28 | PASS |
| T0027 | 3096464847 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 106.04 | 106.36 | 0.32 | 0.53 | PASS |
| T0028 | 3056960856 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 85.42 | 85.65 | 0.23 | 0.43 | PASS |
| T0029 | 3059483260 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 93.07 | 93.32 | 0.25 | 0.47 | PASS |
| T0030 | 3098927802 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 97.82 | 98.08 | 0.26 | 0.49 | PASS |
| T0031 | 3071966630 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 117.2 | 117.53 | 0.33 | 0.59 | PASS |
| T0032 | 3033574865 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 156.87 | 157.32 | 0.45 | 0.78 | PASS |
| T0033 | 3033686701 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 132.82 | 133.18 | 0.36 | 0.66 | PASS |
| T0034 | 3089231006 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 82.21 | 82.43 | 0.22 | 0.41 | PASS |
| T0035 | 3070117345 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 70.3 | 70.51 | 0.21 | 0.35 | PASS |
| T0036 | 3079496977 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 82.5 | 82.74 | 0.24 | 0.41 | PASS |
| T0037 | 3021776958 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 78.52 | 78.75 | 0.23 | 0.39 | PASS |
| T0038 | 3058072588 | A | PRICE-SPAN | 2026-06-26 | 2026-07-27 | 94.61 | 94.88 | 0.27 | 0.47 | PASS |
| T0039 | 3028439743 | A | PRICE-SPAN | 2026-06-27 | 2026-07-28 | 56.41 | 56.56 | 0.15 | 0.28 | PASS |
| T0040 | 3098213005 | A | PRICE-SPAN | 2026-06-30 | 2026-07-29 | 82.22 | 82.45 | 0.23 | 0.41 | PASS |
| T0041 | 3082170756 | A | PRICE-SPAN | 2026-06-02 | 2026-07-01 | 74.45 | 74.69 | 0.24 | 0.37 | PASS |
| T0042 | 3057966874 | A | PRICE-SPAN | 2026-06-03 | 2026-07-02 | 113.11 | 113.46 | 0.35 | 0.57 | PASS |
| T0043 | 3045447062 | A | PRICE-SPAN | 2026-06-04 | 2026-07-06 | 147.53 | 147.93 | 0.4 | 0.74 | PASS |
| T0044 | 3040194954 | A | PRICE-SPAN | 2026-06-05 | 2026-07-07 | 95.92 | 96.2 | 0.28 | 0.48 | PASS |
| T0045 | 3049795497 | A | PRICE-SPAN | 2026-06-06 | 2026-07-08 | 104.13 | 104.41 | 0.28 | 0.52 | PASS |
| T0046 | 3023240192 | A | PRICE-SPAN | 2026-06-09 | 2026-07-09 | 81.56 | 81.8 | 0.24 | 0.41 | PASS |
| T0047 | 3043984011 | A | PRICE-SPAN | 2026-06-10 | 2026-07-10 | 85.12 | 85.36 | 0.24 | 0.43 | PASS |
| T0048 | 3088471830 | A | PRICE-SPAN | 2026-06-11 | 2026-07-13 | 191.23 | 191.75 | 0.52 | 0.96 | PASS |
| T0049 | 3054596706 | A | PRICE-SPAN | 2026-06-12 | 2026-07-14 | 83.09 | 83.31 | 0.22 | 0.42 | PASS |
| T0050 | 3081028538 | A | PRICE-SPAN | 2026-06-13 | 2026-07-15 | 80.24 | 80.45 | 0.21 | 0.4 | PASS |
| T0051 | 3075926633 | A | PRICE-SPAN | 2026-06-16 | 2026-07-16 | 81.2 | 81.43 | 0.23 | 0.41 | PASS |
| T0052 | 3013303954 | A | PRICE-SPAN | 2026-06-17 | 2026-07-17 | 78.72 | 78.95 | 0.23 | 0.39 | PASS |
| T0053 | 3020300821 | A | PRICE-SPAN | 2026-06-18 | 2026-07-20 | 144.01 | 144.4 | 0.39 | 0.72 | PASS |
| T0054 | 3057306287 | A | PRICE-SPAN | 2026-06-19 | 2026-07-21 | 59.27 | 59.43 | 0.16 | 0.3 | PASS |
| T0055 | 3055424564 | A | PRICE-SPAN | 2026-06-23 | 2026-07-22 | 79.62 | 79.86 | 0.24 | 0.4 | PASS |
| T0056 | 3015977729 | A | PRICE-SPAN | 2026-06-24 | 2026-07-23 | 48.35 | 48.49 | 0.14 | 0.25 | PASS |
| T0057 | 3011641130 | A | PRICE-SPAN | 2026-06-25 | 2026-07-24 | 96.37 | 96.65 | 0.28 | 0.48 | PASS |
| T0058 | 3042058797 | A | PRICE-SPAN | 2026-06-26 | 2026-07-27 | 106.15 | 106.45 | 0.3 | 0.53 | PASS |
| T0059 | 3017679414 | A | PRICE-SPAN | 2026-06-27 | 2026-07-28 | 121.88 | 122.21 | 0.33 | 0.61 | PASS |

… (439 more rows in the original file)

**Sheet: Setup**

| Candidate | CBS 26.2.0.118, run R0515C |
|---|---|
| Deck | test\_deck\_R0515.csv, 498 bills. Built 3-Mar-2026, interval points added 13-May-2026 |
| Expected amounts | rate\_calc\_v3.xlsx, I. Garrett, 24-Feb-2026. Prices keyed from CR-48817 Appendix A |
| Field compared | TOTAL\_DUE |
| Tolerance | Greater of \$0.25 or 0.5% of the expected total |
| Rate RTU | Calculator has no interval input. ON\_KWH, OFF\_KWH and SOP\_KWH are read from the CBS bill record and priced |
| Rates A, S, M | KWH, KW and dates from the deck. Monthly charge is taken as one full month on every bill |
| Assistance credit | Deck tier, CR-48817 Appendix A percentages |
| Baseline run | R0515B (26.1.4.209) kept for reference, not part of this report |

## bill\_out\_R0515B\_26.1.4.csv

[Open the file](inputs/bill_out_R0515B_26.1.4.csv) · CSV table, 67 KB

| RUN\_ID | BUILD | TEST\_ID | ACCT\_NO | RATE | BILL\_FROM | BILL\_TO | DAYS | BILLED\_KWH | ON\_KWH | OFF\_KWH | SOP\_KWH | BILLED\_KW | CUST\_CHG | DIST\_CHG | TRANS\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0515B | 26.1.4.209 | T0001 | 3015630490 | A | 2026-06-02 | 2026-07-01 | 30 | 496 |   |   |   |   | 27.15 | 35.64 | 21.39 |
| R0515B | 26.1.4.209 | T0002 | 3091045961 | A | 2026-06-03 | 2026-07-02 | 30 | 684 |   |   |   |   | 27.15 | 49.14 | 29.50 |
| R0515B | 26.1.4.209 | T0003 | 3020058254 | A | 2026-06-04 | 2026-07-06 | 33 | 401 |   |   |   |   | 27.15 | 28.81 | 17.29 |
| R0515B | 26.1.4.209 | T0004 | 3011254018 | A | 2026-06-05 | 2026-07-07 | 33 | 625 |   |   |   |   | 27.15 | 44.90 | 26.95 |
| R0515B | 26.1.4.209 | T0005 | 3061212550 | A | 2026-06-06 | 2026-07-08 | 33 | 262 |   |   |   |   | 27.15 | 18.82 | 11.30 |
| R0515B | 26.1.4.209 | T0006 | 3059179855 | A | 2026-06-09 | 2026-07-09 | 31 | 549 |   |   |   |   | 27.15 | 39.44 | 23.68 |
| R0515B | 26.1.4.209 | T0007 | 3057477920 | A | 2026-06-10 | 2026-07-10 | 31 | 206 |   |   |   |   | 27.15 | 14.80 | 8.88 |
| R0515B | 26.1.4.209 | T0008 | 3063988679 | A | 2026-06-11 | 2026-07-13 | 33 | 602 |   |   |   |   | 27.15 | 43.25 | 25.96 |
| R0515B | 26.1.4.209 | T0009 | 3027316143 | A | 2026-06-12 | 2026-07-14 | 33 | 460 |   |   |   |   | 27.15 | 33.05 | 19.84 |
| R0515B | 26.1.4.209 | T0010 | 3058893521 | A | 2026-06-13 | 2026-07-15 | 33 | 440 |   |   |   |   | 27.15 | 31.61 | 18.98 |
| R0515B | 26.1.4.209 | T0011 | 3027436561 | A | 2026-06-16 | 2026-07-16 | 31 | 317 |   |   |   |   | 27.15 | 22.78 | 13.67 |
| R0515B | 26.1.4.209 | T0012 | 3099158171 | A | 2026-06-17 | 2026-07-17 | 31 | 653 |   |   |   |   | 27.15 | 46.92 | 28.16 |
| R0515B | 26.1.4.209 | T0013 | 3048592545 | A | 2026-06-18 | 2026-07-20 | 33 | 239 |   |   |   |   | 27.15 | 17.17 | 10.31 |
| R0515B | 26.1.4.209 | T0014 | 3011074920 | A | 2026-06-19 | 2026-07-21 | 33 | 341 |   |   |   |   | 27.15 | 24.50 | 14.71 |
| R0515B | 26.1.4.209 | T0015 | 3048178438 | A | 2026-06-23 | 2026-07-22 | 30 | 921 |   |   |   |   | 27.15 | 66.17 | 39.72 |
| R0515B | 26.1.4.209 | T0016 | 3027509331 | A | 2026-06-24 | 2026-07-23 | 30 | 444 |   |   |   |   | 27.15 | 31.90 | 19.15 |
| R0515B | 26.1.4.209 | T0017 | 3022640471 | A | 2026-06-25 | 2026-07-24 | 30 | 1097 |   |   |   |   | 27.15 | 78.82 | 47.31 |
| R0515B | 26.1.4.209 | T0018 | 3076093775 | A | 2026-06-26 | 2026-07-27 | 32 | 776 |   |   |   |   | 27.15 | 55.75 | 33.47 |
| R0515B | 26.1.4.209 | T0019 | 3048146814 | A | 2026-06-27 | 2026-07-28 | 32 | 633 |   |   |   |   | 27.15 | 45.48 | 27.30 |
| R0515B | 26.1.4.209 | T0020 | 3094603663 | A | 2026-06-30 | 2026-07-29 | 30 | 790 |   |   |   |   | 27.15 | 56.76 | 34.07 |
| R0515B | 26.1.4.209 | T0021 | 3095185562 | A | 2026-06-02 | 2026-07-01 | 30 | 311 |   |   |   |   | 27.15 | 22.34 | 13.41 |
| R0515B | 26.1.4.209 | T0022 | 3051134967 | A | 2026-06-03 | 2026-07-02 | 30 | 536 |   |   |   |   | 27.15 | 38.51 | 23.12 |
| R0515B | 26.1.4.209 | T0023 | 3064981803 | A | 2026-06-04 | 2026-07-06 | 33 | 390 |   |   |   |   | 27.15 | 28.02 | 16.82 |
| R0515B | 26.1.4.209 | T0024 | 3039296141 | A | 2026-06-05 | 2026-07-07 | 33 | 637 |   |   |   |   | 27.15 | 45.77 | 27.47 |
| R0515B | 26.1.4.209 | T0025 | 3020146506 | A | 2026-06-06 | 2026-07-08 | 33 | 314 |   |   |   |   | 27.15 | 22.56 | 13.54 |
| R0515B | 26.1.4.209 | T0026 | 3010450618 | A | 2026-06-09 | 2026-07-09 | 31 | 214 |   |   |   |   | 27.15 | 15.38 | 9.23 |
| R0515B | 26.1.4.209 | T0027 | 3096464847 | A | 2026-06-10 | 2026-07-10 | 31 | 615 |   |   |   |   | 27.15 | 44.19 | 26.52 |
| R0515B | 26.1.4.209 | T0028 | 3056960856 | A | 2026-06-11 | 2026-07-13 | 33 | 448 |   |   |   |   | 27.15 | 32.19 | 19.32 |
| R0515B | 26.1.4.209 | T0029 | 3059483260 | A | 2026-06-12 | 2026-07-14 | 33 | 506 |   |   |   |   | 27.15 | 36.35 | 21.82 |
| R0515B | 26.1.4.209 | T0030 | 3098927802 | A | 2026-06-13 | 2026-07-15 | 33 | 541 |   |   |   |   | 27.15 | 38.87 | 23.33 |
| R0515B | 26.1.4.209 | T0031 | 3071966630 | A | 2026-06-16 | 2026-07-16 | 31 | 687 |   |   |   |   | 27.15 | 49.36 | 29.63 |
| R0515B | 26.1.4.209 | T0032 | 3033574865 | A | 2026-06-17 | 2026-07-17 | 31 | 991 |   |   |   |   | 27.15 | 71.20 | 42.74 |
| R0515B | 26.1.4.209 | T0033 | 3033686701 | A | 2026-06-18 | 2026-07-20 | 33 | 800 |   |   |   |   | 27.15 | 57.48 | 34.50 |
| R0515B | 26.1.4.209 | T0034 | 3089231006 | A | 2026-06-19 | 2026-07-21 | 33 | 409 |   |   |   |   | 27.15 | 29.39 | 17.64 |
| R0515B | 26.1.4.209 | T0035 | 3070117345 | A | 2026-06-23 | 2026-07-22 | 30 | 313 |   |   |   |   | 27.15 | 22.49 | 13.50 |
| R0515B | 26.1.4.209 | T0036 | 3079496977 | A | 2026-06-24 | 2026-07-23 | 30 | 404 |   |   |   |   | 27.15 | 29.03 | 17.42 |
| R0515B | 26.1.4.209 | T0037 | 3021776958 | A | 2026-06-25 | 2026-07-24 | 30 | 372 |   |   |   |   | 27.15 | 26.73 | 16.04 |
| R0515B | 26.1.4.209 | T0038 | 3058072588 | A | 2026-06-26 | 2026-07-27 | 32 | 491 |   |   |   |   | 27.15 | 35.28 | 21.18 |
| R0515B | 26.1.4.209 | T0039 | 3028439743 | A | 2026-06-27 | 2026-07-28 | 32 | 202 |   |   |   |   | 27.15 | 14.51 | 8.71 |
| R0515B | 26.1.4.209 | T0040 | 3098213005 | A | 2026-06-30 | 2026-07-29 | 30 | 391 |   |   |   |   | 27.15 | 28.09 | 16.86 |
| R0515B | 26.1.4.209 | T0041 | 3082170756 | A | 2026-06-02 | 2026-07-01 | 30 | 382 |   |   |   |   | 27.15 | 27.45 | 16.47 |
| R0515B | 26.1.4.209 | T0042 | 3057966874 | A | 2026-06-03 | 2026-07-02 | 30 | 692 |   |   |   |   | 27.15 | 49.72 | 29.84 |
| R0515B | 26.1.4.209 | T0043 | 3045447062 | A | 2026-06-04 | 2026-07-06 | 33 | 957 |   |   |   |   | 27.15 | 68.76 | 41.27 |
| R0515B | 26.1.4.209 | T0044 | 3040194954 | A | 2026-06-05 | 2026-07-07 | 33 | 543 |   |   |   |   | 27.15 | 39.01 | 23.42 |
| R0515B | 26.1.4.209 | T0045 | 3049795497 | A | 2026-06-06 | 2026-07-08 | 33 | 606 |   |   |   |   | 27.15 | 43.54 | 26.13 |
| R0515B | 26.1.4.209 | T0046 | 3023240192 | A | 2026-06-09 | 2026-07-09 | 31 | 424 |   |   |   |   | 27.15 | 30.46 | 18.29 |
| R0515B | 26.1.4.209 | T0047 | 3043984011 | A | 2026-06-10 | 2026-07-10 | 31 | 450 |   |   |   |   | 27.15 | 32.33 | 19.41 |
| R0515B | 26.1.4.209 | T0048 | 3088471830 | A | 2026-06-11 | 2026-07-13 | 33 | 1277 |   |   |   |   | 27.15 | 91.75 | 55.07 |
| R0515B | 26.1.4.209 | T0049 | 3054596706 | A | 2026-06-12 | 2026-07-14 | 33 | 428 |   |   |   |   | 27.15 | 30.75 | 18.46 |
| R0515B | 26.1.4.209 | T0050 | 3081028538 | A | 2026-06-13 | 2026-07-15 | 33 | 404 |   |   |   |   | 27.15 | 29.03 | 17.42 |
| R0515B | 26.1.4.209 | T0051 | 3075926633 | A | 2026-06-16 | 2026-07-16 | 31 | 408 |   |   |   |   | 27.15 | 29.31 | 17.60 |
| R0515B | 26.1.4.209 | T0052 | 3013303954 | A | 2026-06-17 | 2026-07-17 | 31 | 387 |   |   |   |   | 27.15 | 27.80 | 16.69 |
| R0515B | 26.1.4.209 | T0053 | 3020300821 | A | 2026-06-18 | 2026-07-20 | 33 | 886 |   |   |   |   | 27.15 | 63.66 | 38.21 |
| R0515B | 26.1.4.209 | T0054 | 3057306287 | A | 2026-06-19 | 2026-07-21 | 33 | 233 |   |   |   |   | 27.15 | 16.74 | 10.05 |
| R0515B | 26.1.4.209 | T0055 | 3055424564 | A | 2026-06-23 | 2026-07-22 | 30 | 384 |   |   |   |   | 27.15 | 27.59 | 16.56 |
| R0515B | 26.1.4.209 | T0056 | 3015977729 | A | 2026-06-24 | 2026-07-23 | 30 | 145 |   |   |   |   | 27.15 | 10.42 | 6.25 |
| R0515B | 26.1.4.209 | T0057 | 3011641130 | A | 2026-06-25 | 2026-07-24 | 30 | 507 |   |   |   |   | 27.15 | 36.43 | 21.87 |
| R0515B | 26.1.4.209 | T0058 | 3042058797 | A | 2026-06-26 | 2026-07-27 | 32 | 578 |   |   |   |   | 27.15 | 41.53 | 24.93 |
| R0515B | 26.1.4.209 | T0059 | 3017679414 | A | 2026-06-27 | 2026-07-28 | 32 | 694 |   |   |   |   | 27.15 | 49.86 | 29.93 |

… (439 more rows and more columns in the original file)

## bill\_out\_R0515C\_26.2.0.118.csv

[Open the file](inputs/bill_out_R0515C_26.2.0.118.csv) · CSV table, 71 KB

| RUN\_ID | BUILD | TEST\_ID | ACCT\_NO | RATE | BILL\_FROM | BILL\_TO | DAYS | BILLED\_KWH | ON\_KWH | OFF\_KWH | SOP\_KWH | BILLED\_KW | CUST\_CHG | DIST\_CHG | TRANS\_CHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0515C | 26.2.0.118 | T0001 | 3015630490 | A | 2026-06-02 | 2026-07-01 | 30 | 496 |   |   |   |   | 27.33 | 35.88 | 21.52 |
| R0515C | 26.2.0.118 | T0002 | 3091045961 | A | 2026-06-03 | 2026-07-02 | 30 | 684 |   |   |   |   | 27.42 | 49.65 | 29.76 |
| R0515C | 26.2.0.118 | T0003 | 3020058254 | A | 2026-06-04 | 2026-07-06 | 33 | 401 |   |   |   |   | 27.73 | 29.45 | 17.62 |
| R0515C | 26.2.0.118 | T0004 | 3011254018 | A | 2026-06-05 | 2026-07-07 | 33 | 625 |   |   |   |   | 27.81 | 46.04 | 27.53 |
| R0515C | 26.2.0.118 | T0005 | 3061212550 | A | 2026-06-06 | 2026-07-08 | 33 | 262 |   |   |   |   | 27.89 | 19.36 | 11.57 |
| R0515C | 26.2.0.118 | T0006 | 3059179855 | A | 2026-06-09 | 2026-07-09 | 31 | 549 |   |   |   |   | 28.03 | 40.77 | 24.35 |
| R0515C | 26.2.0.118 | T0007 | 3057477920 | A | 2026-06-10 | 2026-07-10 | 31 | 206 |   |   |   |   | 28.12 | 15.35 | 9.16 |
| R0515C | 26.2.0.118 | T0008 | 3063988679 | A | 2026-06-11 | 2026-07-13 | 33 | 602 |   |   |   |   | 28.31 | 45.16 | 26.93 |
| R0515C | 26.2.0.118 | T0009 | 3027316143 | A | 2026-06-12 | 2026-07-14 | 33 | 460 |   |   |   |   | 28.39 | 34.61 | 20.63 |
| R0515C | 26.2.0.118 | T0010 | 3058893521 | A | 2026-06-13 | 2026-07-15 | 33 | 440 |   |   |   |   | 28.47 | 33.21 | 19.78 |
| R0515C | 26.2.0.118 | T0011 | 3027436561 | A | 2026-06-16 | 2026-07-16 | 31 | 317 |   |   |   |   | 28.65 | 24.07 | 14.33 |
| R0515C | 26.2.0.118 | T0012 | 3099158171 | A | 2026-06-17 | 2026-07-17 | 31 | 653 |   |   |   |   | 28.74 | 49.75 | 29.59 |
| R0515C | 26.2.0.118 | T0013 | 3048592545 | A | 2026-06-18 | 2026-07-20 | 33 | 239 |   |   |   |   | 28.89 | 18.31 | 10.88 |
| R0515C | 26.2.0.118 | T0014 | 3011074920 | A | 2026-06-19 | 2026-07-21 | 33 | 341 |   |   |   |   | 28.97 | 26.20 | 15.57 |
| R0515C | 26.2.0.118 | T0015 | 3048178438 | A | 2026-06-23 | 2026-07-22 | 30 | 921 |   |   |   |   | 29.24 | 71.45 | 42.39 |
| R0515C | 26.2.0.118 | T0016 | 3027509331 | A | 2026-06-24 | 2026-07-23 | 30 | 444 |   |   |   |   | 29.33 | 34.55 | 20.49 |
| R0515C | 26.2.0.118 | T0017 | 3022640471 | A | 2026-06-25 | 2026-07-24 | 30 | 1097 |   |   |   |   | 29.43 | 85.65 | 50.76 |
| R0515C | 26.2.0.118 | T0018 | 3076093775 | A | 2026-06-26 | 2026-07-27 | 32 | 776 |   |   |   |   | 29.54 | 60.83 | 36.03 |
| R0515C | 26.2.0.118 | T0019 | 3048146814 | A | 2026-06-27 | 2026-07-28 | 32 | 633 |   |   |   |   | 29.62 | 49.76 | 29.47 |
| R0515C | 26.2.0.118 | T0020 | 3094603663 | A | 2026-06-30 | 2026-07-29 | 30 | 790 |   |   |   |   | 29.88 | 62.66 | 37.05 |
| R0515C | 26.2.0.118 | T0021 | 3095185562 | A | 2026-06-02 | 2026-07-01 | 30 | 311 |   |   |   |   | 27.33 | 22.50 | 13.49 |
| R0515C | 26.2.0.118 | T0022 | 3051134967 | A | 2026-06-03 | 2026-07-02 | 30 | 536 |   |   |   |   | 27.42 | 38.91 | 23.32 |
| R0515C | 26.2.0.118 | T0023 | 3064981803 | A | 2026-06-04 | 2026-07-06 | 33 | 390 |   |   |   |   | 27.73 | 28.64 | 17.13 |
| R0515C | 26.2.0.118 | T0024 | 3039296141 | A | 2026-06-05 | 2026-07-07 | 33 | 637 |   |   |   |   | 27.81 | 46.92 | 28.06 |
| R0515C | 26.2.0.118 | T0025 | 3020146506 | A | 2026-06-06 | 2026-07-08 | 33 | 314 |   |   |   |   | 27.89 | 23.20 | 13.87 |
| R0515C | 26.2.0.118 | T0026 | 3010450618 | A | 2026-06-09 | 2026-07-09 | 31 | 214 |   |   |   |   | 28.03 | 15.89 | 9.49 |
| R0515C | 26.2.0.118 | T0027 | 3096464847 | A | 2026-06-10 | 2026-07-10 | 31 | 615 |   |   |   |   | 28.12 | 45.82 | 27.35 |
| R0515C | 26.2.0.118 | T0028 | 3056960856 | A | 2026-06-11 | 2026-07-13 | 33 | 448 |   |   |   |   | 28.31 | 33.61 | 20.04 |
| R0515C | 26.2.0.118 | T0029 | 3059483260 | A | 2026-06-12 | 2026-07-14 | 33 | 506 |   |   |   |   | 28.39 | 38.07 | 22.69 |
| R0515C | 26.2.0.118 | T0030 | 3098927802 | A | 2026-06-13 | 2026-07-15 | 33 | 541 |   |   |   |   | 28.47 | 40.83 | 24.32 |
| R0515C | 26.2.0.118 | T0031 | 3071966630 | A | 2026-06-16 | 2026-07-16 | 31 | 687 |   |   |   |   | 28.65 | 52.17 | 31.05 |
| R0515C | 26.2.0.118 | T0032 | 3033574865 | A | 2026-06-17 | 2026-07-17 | 31 | 991 |   |   |   |   | 28.74 | 75.50 | 44.91 |
| R0515C | 26.2.0.118 | T0033 | 3033686701 | A | 2026-06-18 | 2026-07-20 | 33 | 800 |   |   |   |   | 28.89 | 61.28 | 36.42 |
| R0515C | 26.2.0.118 | T0034 | 3089231006 | A | 2026-06-19 | 2026-07-21 | 33 | 409 |   |   |   |   | 28.97 | 31.42 | 18.67 |
| R0515C | 26.2.0.118 | T0035 | 3070117345 | A | 2026-06-23 | 2026-07-22 | 30 | 313 |   |   |   |   | 29.24 | 24.28 | 14.41 |
| R0515C | 26.2.0.118 | T0036 | 3079496977 | A | 2026-06-24 | 2026-07-23 | 30 | 404 |   |   |   |   | 29.33 | 31.44 | 18.64 |
| R0515C | 26.2.0.118 | T0037 | 3021776958 | A | 2026-06-25 | 2026-07-24 | 30 | 372 |   |   |   |   | 29.43 | 29.04 | 17.21 |
| R0515C | 26.2.0.118 | T0038 | 3058072588 | A | 2026-06-26 | 2026-07-27 | 32 | 491 |   |   |   |   | 29.54 | 38.49 | 22.80 |
| R0515C | 26.2.0.118 | T0039 | 3028439743 | A | 2026-06-27 | 2026-07-28 | 32 | 202 |   |   |   |   | 29.62 | 15.88 | 9.40 |
| R0515C | 26.2.0.118 | T0040 | 3098213005 | A | 2026-06-30 | 2026-07-29 | 30 | 391 |   |   |   |   | 29.88 | 31.01 | 18.34 |
| R0515C | 26.2.0.118 | T0041 | 3082170756 | A | 2026-06-02 | 2026-07-01 | 30 | 382 |   |   |   |   | 27.33 | 27.64 | 16.57 |
| R0515C | 26.2.0.118 | T0042 | 3057966874 | A | 2026-06-03 | 2026-07-02 | 30 | 692 |   |   |   |   | 27.42 | 50.23 | 30.11 |
| R0515C | 26.2.0.118 | T0043 | 3045447062 | A | 2026-06-04 | 2026-07-06 | 33 | 957 |   |   |   |   | 27.73 | 70.27 | 42.04 |
| R0515C | 26.2.0.118 | T0044 | 3040194954 | A | 2026-06-05 | 2026-07-07 | 33 | 543 |   |   |   |   | 27.81 | 40.00 | 23.92 |
| R0515C | 26.2.0.118 | T0045 | 3049795497 | A | 2026-06-06 | 2026-07-08 | 33 | 606 |   |   |   |   | 27.89 | 44.77 | 26.76 |
| R0515C | 26.2.0.118 | T0046 | 3023240192 | A | 2026-06-09 | 2026-07-09 | 31 | 424 |   |   |   |   | 28.03 | 31.48 | 18.80 |
| R0515C | 26.2.0.118 | T0047 | 3043984011 | A | 2026-06-10 | 2026-07-10 | 31 | 450 |   |   |   |   | 28.12 | 33.52 | 20.01 |
| R0515C | 26.2.0.118 | T0048 | 3088471830 | A | 2026-06-11 | 2026-07-13 | 33 | 1277 |   |   |   |   | 28.31 | 95.80 | 57.12 |
| R0515C | 26.2.0.118 | T0049 | 3054596706 | A | 2026-06-12 | 2026-07-14 | 33 | 428 |   |   |   |   | 28.39 | 32.20 | 19.19 |
| R0515C | 26.2.0.118 | T0050 | 3081028538 | A | 2026-06-13 | 2026-07-15 | 33 | 404 |   |   |   |   | 28.47 | 30.49 | 18.16 |
| R0515C | 26.2.0.118 | T0051 | 3075926633 | A | 2026-06-16 | 2026-07-16 | 31 | 408 |   |   |   |   | 28.65 | 30.98 | 18.44 |
| R0515C | 26.2.0.118 | T0052 | 3013303954 | A | 2026-06-17 | 2026-07-17 | 31 | 387 |   |   |   |   | 28.74 | 29.48 | 17.54 |
| R0515C | 26.2.0.118 | T0053 | 3020300821 | A | 2026-06-18 | 2026-07-20 | 33 | 886 |   |   |   |   | 28.89 | 67.87 | 40.34 |
| R0515C | 26.2.0.118 | T0054 | 3057306287 | A | 2026-06-19 | 2026-07-21 | 33 | 233 |   |   |   |   | 28.97 | 17.90 | 10.64 |
| R0515C | 26.2.0.118 | T0055 | 3055424564 | A | 2026-06-23 | 2026-07-22 | 30 | 384 |   |   |   |   | 29.24 | 29.79 | 17.67 |
| R0515C | 26.2.0.118 | T0056 | 3015977729 | A | 2026-06-24 | 2026-07-23 | 30 | 145 |   |   |   |   | 29.33 | 11.28 | 6.69 |
| R0515C | 26.2.0.118 | T0057 | 3011641130 | A | 2026-06-25 | 2026-07-24 | 30 | 507 |   |   |   |   | 29.43 | 39.58 | 23.46 |
| R0515C | 26.2.0.118 | T0058 | 3042058797 | A | 2026-06-26 | 2026-07-27 | 32 | 578 |   |   |   |   | 29.54 | 45.31 | 26.84 |
| R0515C | 26.2.0.118 | T0059 | 3017679414 | A | 2026-06-27 | 2026-07-28 | 32 | 694 |   |   |   |   | 29.62 | 54.56 | 32.31 |

… (439 more rows and more columns in the original file)

## cbs\_params\_QA3.json

[Open the file](inputs/cbs_params_QA3.json) · JSON data, 2 KB

```
{
  "environment": "QA3",
  "build": "26.2.0.118",
  "exported": "2026-05-15T16:22:07-04:00",
  "exported_by": "cpowell",
  "rate_effective": {
    "PRICE_SET_ID": "2026-07",
    "PRICE_SOURCE": "Compliance filing 2026-05-01"
  },
  "price_sets": {
    "2026-07": {
      "A": {
        "MONTHLY": 29.88,
        "DIST": 0.079318,
        "TRANS": 0.046905,
        "PPC": 0.00824
      },
      "S": {
        "MONTHLY": 34.75,
        "DIST": 0.07136,
        "TRANS": 0.04324,
        "PPC": 0.00824
      },
      "M": {
        "MONTHLY": 52.35,
        "DEMAND_KW": 13.42,
        "DIST": 0.020115,
        "TRANS": 0.02318,
        "PPC": 0.00824
      },
      "RTU": {
        "MONTHLY": 32.5,
        "ON": 0.2146,
        "OFF": 0.07985,
        "SOP": 0.0412,
        "PPC": 0.00824
      },
      "L": {
        "L50": 11.42,
        "L100": 14.87
      }
    }
  },
  "assistance": {
    "METHOD": "PERCENT",
    "TIER_PCT": {
      "1": 0.15,
      "2": 0.3,
      "3": 0.45
    },
    "PRIOR_FLAT": {
      "1": 12.0,
      "2": 26.0,
      "3": 41.0
    }
  },
  "demand": {
    "RATCHET_SW": "Y",
    "RATCHET_PCT": 0.6,
    "RATCHET_MONTHS": 11
  },
  "time_of_use": {
    "RTU_ACTIVE_SW": "Y",
    "RTU_ACTIVE_NOTE": "N leaves enrolled customers on Rate A",
    "INTERVAL_CLOCK": "EST5",
    "BILLING_CLOCK": "America/New_York",
    "ON_PEAK": "16:00-21:00",
    "SUPER_OFF": "00:00-06:00",
    "WEEKEND_ON_PEAK": "N"
  },
  "HOLIDAY_TBL": {
    "loaded": "2026-04-09",
    "source": "Corporate calendar",
    "dates": [
      "2026-07-03",
      "2026-09-07",
      "2026-11-26",
      "2026-12-25",
      "2027-01-01",
      "2027-05-31",
      "2027-07-05",
      "2027-09-06",
      "2027-11-25",
      "2027-12-24",
      "2027-12-31"
    ]
  },
  "rounding": {
    "MODE": "HALF_UP",
    "PLACES": 2
  },
  "neb": {
    "BANK_MONTHS": 12
  },
  "bill": {
    "LONG_SHORT_MIN": 26,
    "LONG_SHORT_MAX": 35,
    "DAILY_DIVISOR": 30
  }
}
```

## mdm\_interval\_extract\_RTU.csv

[Open the file](inputs/mdm_interval_extract_RTU.csv) · CSV table, 653 KB

| # MDM EXTRACT X-20260513-07  channel=1 kWh delivered  interval=60min  points=48 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Clock: EST (UTC-5) all year. HEnn = hour ending nn.  Masked copy of AMI history | re-dated for QA3 run R0515 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SVC\_PT | USAGE\_DT | HE01 | HE02 | HE03 | HE04 | HE05 | HE06 | HE07 | HE08 | HE09 | HE10 | HE11 | HE12 | HE13 | HE14 |
| SP7041021 | 2026-06-30 | 0.19 | 0.31 | 0.23 | 0.23 | 0.35 | 0.30 | 0.78 | 0.45 | 0.35 | 0.49 | 0.62 | 1.20 | 1.20 | 1.34 |
| SP7041021 | 2026-07-01 | 0.20 | 0.32 | 0.14 | 0.23 | 0.42 | 0.61 | 0.44 | 0.58 | 0.37 | 0.90 | 0.93 | 1.01 | 0.92 | 1.32 |
| SP7041021 | 2026-07-02 | 0.30 | 0.16 | 0.33 | 0.19 | 0.26 | 0.62 | 0.58 | 0.45 | 0.31 | 0.48 | 0.84 | 0.80 | 1.34 | 1.39 |
| SP7041021 | 2026-07-03 | 0.31 | 0.34 | 0.28 | 0.23 | 0.30 | 0.54 | 0.72 | 0.68 | 0.60 | 0.44 | 0.50 | 1.04 | 1.05 | 1.34 |
| SP7041021 | 2026-07-04 | 0.37 | 0.22 | 0.19 | 0.21 | 0.30 | 0.61 | 0.40 | 0.70 | 0.94 | 1.07 | 0.98 | 1.18 | 1.20 | 1.05 |
| SP7041021 | 2026-07-05 | 0.31 | 0.27 | 0.14 | 0.16 | 0.37 | 0.43 | 0.78 | 0.70 | 0.74 | 1.26 | 0.56 | 1.48 | 1.38 | 1.22 |
| SP7041021 | 2026-07-06 | 0.26 | 0.18 | 0.24 | 0.31 | 0.21 | 0.44 | 0.86 | 0.74 | 0.34 | 0.81 | 0.55 | 1.25 | 1.44 | 1.09 |
| SP7041021 | 2026-07-07 | 0.31 | 0.15 | 0.22 | 0.16 | 0.28 | 0.56 | 0.64 | 0.66 | 0.39 | 0.83 | 0.69 | 0.89 | 1.63 | 1.56 |
| SP7041021 | 2026-07-08 | 0.25 | 0.15 | 0.30 | 0.30 | 0.42 | 0.44 | 0.56 | 0.47 | 0.33 | 0.91 | 0.78 | 1.52 | 1.16 | 1.08 |
| SP7041021 | 2026-07-09 | 0.27 | 0.30 | 0.17 | 0.23 | 0.22 | 0.45 | 0.52 | 0.39 | 0.47 | 0.94 | 0.82 | 1.49 | 1.38 | 1.25 |
| SP7041021 | 2026-07-10 | 0.19 | 0.18 | 0.18 | 0.22 | 0.41 | 0.30 | 0.61 | 0.46 | 0.49 | 0.54 | 0.73 | 1.45 | 1.02 | 1.02 |
| SP7041021 | 2026-07-11 | 0.32 | 0.16 | 0.21 | 0.30 | 0.23 | 0.66 | 0.79 | 0.35 | 0.68 | 1.27 | 0.77 | 1.70 | 1.90 | 1.38 |
| SP7041021 | 2026-07-12 | 0.25 | 0.16 | 0.27 | 0.15 | 0.36 | 0.41 | 0.70 | 0.78 | 0.49 | 0.75 | 1.25 | 1.07 | 0.79 | 1.76 |
| SP7041021 | 2026-07-13 | 0.21 | 0.25 | 0.20 | 0.20 | 0.37 | 0.64 | 0.81 | 0.53 | 0.56 | 0.56 | 0.48 | 1.39 | 0.78 | 1.34 |
| SP7041021 | 2026-07-14 | 0.29 | 0.30 | 0.18 | 0.29 | 0.45 | 0.57 | 0.48 | 0.79 | 0.48 | 0.71 | 0.53 | 1.39 | 1.04 | 1.10 |
| SP7041021 | 2026-07-15 | 0.20 | 0.16 | 0.24 | 0.19 | 0.30 | 0.49 | 0.66 | 0.37 | 0.37 | 0.85 | 0.63 | 1.03 | 1.52 | 1.08 |
| SP7041021 | 2026-07-16 | 0.37 | 0.24 | 0.22 | 0.21 | 0.28 | 0.60 | 0.59 | 0.81 | 0.66 | 0.64 | 0.66 | 1.08 | 1.02 | 1.13 |
| SP7041021 | 2026-07-17 | 0.34 | 0.16 | 0.16 | 0.23 | 0.43 | 0.37 | 0.50 | 0.74 | 0.65 | 0.55 | 0.73 | 0.80 | 0.70 | 1.18 |
| SP7041021 | 2026-07-18 | 0.21 | 0.31 | 0.20 | 0.22 | 0.34 | 0.37 | 0.66 | 0.54 | 0.48 | 1.10 | 0.69 | 1.66 | 1.08 | 0.97 |
| SP7041021 | 2026-07-19 | 0.35 | 0.34 | 0.21 | 0.31 | 0.21 | 0.49 | 0.67 | 0.64 | 0.55 | 1.22 | 0.89 | 1.66 | 1.07 | 1.34 |
| SP7041021 | 2026-07-20 | 0.29 | 0.32 | 0.33 | 0.17 | 0.31 | 0.62 | 0.37 | 0.61 | 0.43 | 0.48 | 0.48 | 1.03 | 0.93 | 1.19 |
| SP7041021 | 2026-07-21 | 0.21 | 0.24 | 0.20 | 0.31 | 0.43 | 0.29 | 0.59 | 0.35 | 0.47 | 0.47 | 0.79 | 1.56 | 1.27 | 1.10 |
| SP7041021 | 2026-07-22 | 0.24 | 0.23 | 0.23 | 0.28 | 0.44 | 0.64 | 0.79 | 0.51 | 0.71 | 0.67 | 0.62 | 1.15 | 1.10 | 0.96 |
| SP7041021 | 2026-07-23 | 0.23 | 0.17 | 0.14 | 0.18 | 0.31 | 0.49 | 0.54 | 0.78 | 0.69 | 0.49 | 0.97 | 1.23 | 1.40 | 0.88 |
| SP7041021 | 2026-07-24 | 0.28 | 0.22 | 0.19 | 0.22 | 0.34 | 0.48 | 0.44 | 0.71 | 0.39 | 0.73 | 0.90 | 1.06 | 1.50 | 1.20 |
| SP7041021 | 2026-07-25 | 0.19 | 0.19 | 0.16 | 0.21 | 0.34 | 0.55 | 0.77 | 0.60 | 0.66 | 0.91 | 0.96 | 1.85 | 1.22 | 1.48 |
| SP7041021 | 2026-07-26 | 0.32 | 0.30 | 0.26 | 0.32 | 0.33 | 0.65 | 0.84 | 0.36 | 0.96 | 1.22 | 1.03 | 1.22 | 1.41 | 1.63 |
| SP7041021 | 2026-07-27 | 0.23 | 0.25 | 0.20 | 0.24 | 0.28 | 0.60 | 0.82 | 0.36 | 0.65 | 0.95 | 0.75 | 0.70 | 0.76 | 0.93 |
| SP7041021 | 2026-07-28 | 0.27 | 0.16 | 0.29 | 0.16 | 0.22 | 0.38 | 0.51 | 0.80 | 0.36 | 0.94 | 0.61 | 1.07 | 0.93 | 1.15 |
| SP7041021 | 2026-07-29 | 0.24 | 0.24 | 0.16 | 0.31 | 0.33 | 0.66 | 0.73 | 0.44 | 0.61 | 0.44 | 0.65 | 0.90 | 1.32 | 1.65 |
| SP7041021 | 2026-07-30 | 0.35 | 0.25 | 0.20 | 0.28 | 0.19 | 0.37 | 0.44 | 0.78 | 0.40 | 0.49 | 0.85 | 1.36 | 1.01 | 1.03 |
| SP7041021 | 2026-07-31 | 0.24 | 0.23 | 0.27 | 0.29 | 0.43 | 0.53 | 0.60 | 0.68 | 0.67 | 0.43 | 0.80 | 0.89 | 1.35 | 1.04 |
| SP7041021 | 2026-08-01 | 0.18 | 0.17 | 0.27 | 0.17 | 0.39 | 0.44 | 0.82 | 0.60 | 0.41 | 0.86 | 1.11 | 1.71 | 0.97 | 1.64 |
| SP7041021 | 2026-10-31 | 0.86 | 0.75 | 0.42 | 0.44 | 0.92 | 0.87 | 0.77 | 0.98 | 0.77 | 1.41 | 0.84 | 1.69 | 1.29 | 1.26 |
| SP7041021 | 2026-11-01 | 0.87 | 0.75 | 0.77 | 0.66 | 0.72 | 0.50 | 0.92 | 1.09 | 1.21 | 1.27 | 1.37 | 1.56 | 1.29 | 0.97 |
| SP7041021 | 2026-11-02 | 0.58 | 0.59 | 0.60 | 0.80 | 0.92 | 0.91 | 0.71 | 1.09 | 0.89 | 0.85 | 1.47 | 1.20 | 0.91 | 0.67 |
| SP7041021 | 2026-11-03 | 0.79 | 0.49 | 0.85 | 0.77 | 0.49 | 0.91 | 0.71 | 1.22 | 0.89 | 0.56 | 0.80 | 1.12 | 1.20 | 1.16 |
| SP7041021 | 2026-11-04 | 0.94 | 0.79 | 0.84 | 0.47 | 0.89 | 1.17 | 0.61 | 1.44 | 1.13 | 0.63 | 1.15 | 1.18 | 0.97 | 1.31 |
| SP7041021 | 2026-11-05 | 0.64 | 0.66 | 0.69 | 0.80 | 0.63 | 1.01 | 0.95 | 1.13 | 1.12 | 1.05 | 1.03 | 1.41 | 1.12 | 1.38 |
| SP7041021 | 2026-11-06 | 0.97 | 0.75 | 0.63 | 0.37 | 0.59 | 0.92 | 0.62 | 0.94 | 0.79 | 1.14 | 0.90 | 1.17 | 1.17 | 1.12 |
| SP7041021 | 2026-11-07 | 0.87 | 0.76 | 0.61 | 0.52 | 0.46 | 1.12 | 0.71 | 1.00 | 1.10 | 1.38 | 1.14 | 1.75 | 1.36 | 1.24 |
| SP7041021 | 2026-11-08 | 0.75 | 0.50 | 0.87 | 0.57 | 0.62 | 0.83 | 0.93 | 1.34 | 1.21 | 1.03 | 1.68 | 1.27 | 1.34 | 1.02 |
| SP7041021 | 2026-11-09 | 0.69 | 0.89 | 0.90 | 0.69 | 0.78 | 0.60 | 0.88 | 1.01 | 0.85 | 0.99 | 1.41 | 0.97 | 1.28 | 1.45 |
| SP7041021 | 2026-11-10 | 0.87 | 0.57 | 0.79 | 0.69 | 0.75 | 0.95 | 0.95 | 1.51 | 1.16 | 0.98 | 1.49 | 0.91 | 0.98 | 0.90 |
| SP7041021 | 2026-11-11 | 0.62 | 0.55 | 0.57 | 0.59 | 0.47 | 0.91 | 0.82 | 1.45 | 0.80 | 0.90 | 1.14 | 0.74 | 1.34 | 0.74 |
| SP7041021 | 2026-11-12 | 0.56 | 0.49 | 0.64 | 0.49 | 0.69 | 0.96 | 0.88 | 0.83 | 1.11 | 0.83 | 1.08 | 1.44 | 1.03 | 1.41 |
| SP7041021 | 2026-11-13 | 0.69 | 0.53 | 0.79 | 0.73 | 0.65 | 1.10 | 1.03 | 1.06 | 0.94 | 1.20 | 0.81 | 0.95 | 1.23 | 1.05 |
| SP7041021 | 2026-11-14 | 0.44 | 0.56 | 0.66 | 0.65 | 0.37 | 0.91 | 1.00 | 1.39 | 0.84 | 1.03 | 1.25 | 1.19 | 1.75 | 1.80 |
| SP7041021 | 2026-11-15 | 0.54 | 0.58 | 0.82 | 0.56 | 0.71 | 0.98 | 0.95 | 1.15 | 1.02 | 1.51 | 0.96 | 1.48 | 1.66 | 1.48 |
| SP7041021 | 2026-11-16 | 0.57 | 0.95 | 0.73 | 0.75 | 0.72 | 0.67 | 1.09 | 1.11 | 1.28 | 0.90 | 1.36 | 1.18 | 0.74 | 0.83 |
| SP7041021 | 2026-11-17 | 0.53 | 0.93 | 0.77 | 0.60 | 0.91 | 0.87 | 0.61 | 0.93 | 1.20 | 1.10 | 1.11 | 1.37 | 1.12 | 1.09 |
| SP7041021 | 2026-11-18 | 0.87 | 0.89 | 0.57 | 0.40 | 0.54 | 0.58 | 0.74 | 0.96 | 1.00 | 1.09 | 1.02 | 1.13 | 0.97 | 1.03 |
| SP7041021 | 2026-11-19 | 0.64 | 0.88 | 0.62 | 0.71 | 0.36 | 0.59 | 0.69 | 1.27 | 0.84 | 0.89 | 0.77 | 1.00 | 0.71 | 0.95 |
| SP7041021 | 2026-11-20 | 0.84 | 0.83 | 0.83 | 0.62 | 0.60 | 0.95 | 0.92 | 1.38 | 1.22 | 1.06 | 1.21 | 0.82 | 1.06 | 0.86 |
| SP7041021 | 2026-11-21 | 0.88 | 0.75 | 0.61 | 0.85 | 0.44 | 0.97 | 0.92 | 1.50 | 1.19 | 0.96 | 0.92 | 1.38 | 1.84 | 1.25 |
| SP7041021 | 2026-11-22 | 0.68 | 0.44 | 0.78 | 0.55 | 0.48 | 0.68 | 1.23 | 1.35 | 1.20 | 1.32 | 1.47 | 1.24 | 1.56 | 1.45 |
| SP7041021 | 2026-11-23 | 0.64 | 0.58 | 0.51 | 0.43 | 0.71 | 0.97 | 1.28 | 1.16 | 0.84 | 0.89 | 0.92 | 0.79 | 0.98 | 0.98 |

… (4,647 more rows and more columns in the original file)

## release\_calendar\_and\_volumes.xlsx

[Open the file](inputs/release_calendar_and_volumes.xlsx) · Excel workbook, 39 KB

**Sheet: Windows**

| Customer Systems release windows, May to December 2026 |   |   |   |
|---|---|---|---|
| Window (weekend) | Sign-off pack due (end of day) | Status | Note |
| Jun 6-7, 2026 | Wed Jun 3 | Open |   |
| Jun 20-21, 2026 | Wed Jun 17 | Open | CBS 26.2 is booked here |
| Jun 24 - Jul 10, 2026 |   | FREEZE | Quarter-end. No production changes to CBS, code or tables, no exceptions |
| Jul 18-19, 2026 | Wed Jul 15 | Open |   |
| Aug 15-16, 2026 |   | Closed | General ledger upgrade has the weekend |
| Sep 12-13, 2026 | Wed Sep 9 | Open |   |
| Nov 14-15, 2026 | Tue Nov 10 | Open | Last window of the year |
| Nov 25, 2026 - Jan 8, 2027 |   | FREEZE | Holiday and year-end |
| Change board rules |   |   |   |
| 1. Development on a board decision starts the next working day. |   |   |   |
| 2. A release goes in as one build. CBS builds cannot be split by part. Switches in the parameter file can be set either way on release day. |   |   |   |
| 3. Any new CBS build needs a full regression cycle on that build before sign-off. Partial cycles are not accepted for the rating core. |   |   |   |
| 4. Working days exclude weekends, May 25, June 19 and July 3. |   |   |   |
| 5. Once bills have gone out on a build, the build is not backed out. Corrections go forward. |   |   |   |

**Sheet: Turnaround**

| CBS turnaround by module (working days), revised January 2026 |   |   |   |   |
|---|---|---|---|---|
| Module | What it covers | Development days | Who | Note |
| RATE-DATE | Effective dates, day counts, price spans | 3 | Caleb Ivanova | Rating core |
| NEB-BANK | Net energy billing credit bank | 4 | Caleb Ivanova | Rating core |
| TIME-LIB | Interval clock conversion, time-of-use periods | 6 | Caleb Ivanova | Rating core. Shared with the MDM interface |
| DEMAND | Billing demand | 3 | Caleb Ivanova | Rating core |
| ASSIST | Assistance credit | 2 | Caleb Ivanova | Rating core |
| BILL-PRINT | Bill layout and messages | 3 | Vendor |   |
| Reference tables | Prices, holidays, parameters | 1 | Rates configuration | No build. Goes into the next regression cycle |
| Rating core jobs run one after another. Caleb is the only rating core developer until September. |   |   |   |   |
| Full regression cycle on QA3: 8 working days (load 1, run 2, review 5). Starts the working day after the build is delivered. One cycle at a time. |   |   |   |   |
| Extra test cases on a build already in QA3: 2 working days. QA3 is free whenever a cycle is not running. |   |   |   |   |

**Sheet: Volumes**

| Customers by rate and read cycle, April 2026 billing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cycle | June read | July read | Rate A | Rate S | Rate M | Lighting |
| 1 | 2026-06-01 | 2026-07-01 | 30508 | 3822 | 647 | 219 |
| 2 | 2026-06-02 | 2026-07-02 | 31557 | 3178 | 544 | 225 |
| 3 | 2026-06-03 | 2026-07-06 | 32029 | 3855 | 555 | 175 |
| 4 | 2026-06-04 | 2026-07-07 | 33329 | 3156 | 521 | 222 |
| 5 | 2026-06-05 | 2026-07-08 | 31541 | 3665 | 517 | 196 |
| 6 | 2026-06-08 | 2026-07-09 | 33151 | 3143 | 503 | 209 |
| 7 | 2026-06-09 | 2026-07-10 | 25266 | 3011 | 544 | 174 |
| 8 | 2026-06-10 | 2026-07-13 | 29120 | 3934 | 597 | 176 |
| 9 | 2026-06-11 | 2026-07-14 | 33337 | 3231 | 492 | 185 |
| 10 | 2026-06-12 | 2026-07-15 | 30738 | 3238 | 610 | 232 |
| 11 | 2026-06-15 | 2026-07-16 | 32962 | 4052 | 551 | 186 |
| 12 | 2026-06-16 | 2026-07-17 | 26009 | 3935 | 546 | 220 |
| 13 | 2026-06-17 | 2026-07-20 | 29150 | 3316 | 634 | 231 |
| 14 | 2026-06-18 | 2026-07-21 | 27186 | 4030 | 575 | 231 |
| 15 | 2026-06-22 | 2026-07-22 | 29809 | 3582 | 547 | 195 |
| 16 | 2026-06-23 | 2026-07-23 | 30076 | 3729 | 575 | 195 |
| 17 | 2026-06-24 | 2026-07-24 | 25125 | 3226 | 614 | 206 |
| 18 | 2026-06-25 | 2026-07-27 | 26923 | 4008 | 502 | 221 |
| 19 | 2026-06-26 | 2026-07-28 | 27477 | 3742 | 661 | 180 |
| 20 | 2026-06-29 | 2026-07-29 | 33107 | 4047 | 505 | 228 |
| All |   |   | 598400 | 71900 | 11240 | 4106 |
| Average month, Rate A |   |   | 562 | kWh |   |   |
| Average month, Rate S |   |   | 1180 | kWh |   |   |
| Average month, Rate M |   |   | 27000 | kWh, at 84 kW |   |   |
| On assistance (in Rate A) |   |   | 41700 | customers |   |   |
| Net energy billing (in Rate A) |   |   | 14860 | customers |   |   |
| Pre-enrolled for Rate RTU |   |   | 3412 | customers. 286 are on assistance. Letters say "starting as early as July 1" |   |   |

**Sheet: Rate M demand**

| Rate M customers by the month's measured demand as a share of the highest of the prior 11 months |   |   |   |
|---|---|---|---|
| Share | July 2025 | October 2025 | January 2026 |
| under 40% | 212 | 388 | 871 |
| 40% to under 60% | 662 | 905 | 1439 |
| 60% to under 80% | 2118 | 2740 | 2655 |
| 80% to under 100% | 5037 | 5211 | 4402 |
| 100% and over | 3211 | 1996 | 1873 |
| All | 11240 | 11240 | 11240 |

**Sheet: Billing operations**

| Billing exceptions desk, J. Marshall, May 2026 |   |
|---|---|
| Bills worked by hand, most in a day | 900 |
| Bills sent out on an average working day | about 34,000 |
| Longest a bill can be held after the read | 5 working days |
| Rate RTU | Billed by calendar month, sent the third working day of the next month |
| Net energy billing credits | Expired credits drop off in the month-end job. The job cannot be reversed |

## test\_deck\_R0515.csv

[Open the file](inputs/test_deck_R0515.csv) · CSV table, 38 KB

| TEST\_ID | ACCT\_NO | RATE | SCENARIO | CYCLE | PREV\_READ | CURR\_READ | KWH | KW\_MEAS | KW\_PRIOR11 | ASSIST\_TIER | NEB\_OPEN | LAMP\_50 | LAMP\_100 | SVC\_PT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T0001 | 3015630490 | A | PRICE-SPAN | 1 | 2026-06-01 | 2026-07-01 | 496 |   |   |   |   |   |   |   |
| T0002 | 3091045961 | A | PRICE-SPAN | 2 | 2026-06-02 | 2026-07-02 | 684 |   |   |   |   |   |   |   |
| T0003 | 3020058254 | A | PRICE-SPAN | 3 | 2026-06-03 | 2026-07-06 | 401 |   |   |   |   |   |   |   |
| T0004 | 3011254018 | A | PRICE-SPAN | 4 | 2026-06-04 | 2026-07-07 | 625 |   |   |   |   |   |   |   |
| T0005 | 3061212550 | A | PRICE-SPAN | 5 | 2026-06-05 | 2026-07-08 | 262 |   |   |   |   |   |   |   |
| T0006 | 3059179855 | A | PRICE-SPAN | 6 | 2026-06-08 | 2026-07-09 | 549 |   |   |   |   |   |   |   |
| T0007 | 3057477920 | A | PRICE-SPAN | 7 | 2026-06-09 | 2026-07-10 | 206 |   |   |   |   |   |   |   |
| T0008 | 3063988679 | A | PRICE-SPAN | 8 | 2026-06-10 | 2026-07-13 | 602 |   |   |   |   |   |   |   |
| T0009 | 3027316143 | A | PRICE-SPAN | 9 | 2026-06-11 | 2026-07-14 | 460 |   |   |   |   |   |   |   |
| T0010 | 3058893521 | A | PRICE-SPAN | 10 | 2026-06-12 | 2026-07-15 | 440 |   |   |   |   |   |   |   |
| T0011 | 3027436561 | A | PRICE-SPAN | 11 | 2026-06-15 | 2026-07-16 | 317 |   |   |   |   |   |   |   |
| T0012 | 3099158171 | A | PRICE-SPAN | 12 | 2026-06-16 | 2026-07-17 | 653 |   |   |   |   |   |   |   |
| T0013 | 3048592545 | A | PRICE-SPAN | 13 | 2026-06-17 | 2026-07-20 | 239 |   |   |   |   |   |   |   |
| T0014 | 3011074920 | A | PRICE-SPAN | 14 | 2026-06-18 | 2026-07-21 | 341 |   |   |   |   |   |   |   |
| T0015 | 3048178438 | A | PRICE-SPAN | 15 | 2026-06-22 | 2026-07-22 | 921 |   |   |   |   |   |   |   |
| T0016 | 3027509331 | A | PRICE-SPAN | 16 | 2026-06-23 | 2026-07-23 | 444 |   |   |   |   |   |   |   |
| T0017 | 3022640471 | A | PRICE-SPAN | 17 | 2026-06-24 | 2026-07-24 | 1097 |   |   |   |   |   |   |   |
| T0018 | 3076093775 | A | PRICE-SPAN | 18 | 2026-06-25 | 2026-07-27 | 776 |   |   |   |   |   |   |   |
| T0019 | 3048146814 | A | PRICE-SPAN | 19 | 2026-06-26 | 2026-07-28 | 633 |   |   |   |   |   |   |   |
| T0020 | 3094603663 | A | PRICE-SPAN | 20 | 2026-06-29 | 2026-07-29 | 790 |   |   |   |   |   |   |   |
| T0021 | 3095185562 | A | PRICE-SPAN | 1 | 2026-06-01 | 2026-07-01 | 311 |   |   |   |   |   |   |   |
| T0022 | 3051134967 | A | PRICE-SPAN | 2 | 2026-06-02 | 2026-07-02 | 536 |   |   |   |   |   |   |   |
| T0023 | 3064981803 | A | PRICE-SPAN | 3 | 2026-06-03 | 2026-07-06 | 390 |   |   |   |   |   |   |   |
| T0024 | 3039296141 | A | PRICE-SPAN | 4 | 2026-06-04 | 2026-07-07 | 637 |   |   |   |   |   |   |   |
| T0025 | 3020146506 | A | PRICE-SPAN | 5 | 2026-06-05 | 2026-07-08 | 314 |   |   |   |   |   |   |   |
| T0026 | 3010450618 | A | PRICE-SPAN | 6 | 2026-06-08 | 2026-07-09 | 214 |   |   |   |   |   |   |   |
| T0027 | 3096464847 | A | PRICE-SPAN | 7 | 2026-06-09 | 2026-07-10 | 615 |   |   |   |   |   |   |   |
| T0028 | 3056960856 | A | PRICE-SPAN | 8 | 2026-06-10 | 2026-07-13 | 448 |   |   |   |   |   |   |   |
| T0029 | 3059483260 | A | PRICE-SPAN | 9 | 2026-06-11 | 2026-07-14 | 506 |   |   |   |   |   |   |   |
| T0030 | 3098927802 | A | PRICE-SPAN | 10 | 2026-06-12 | 2026-07-15 | 541 |   |   |   |   |   |   |   |
| T0031 | 3071966630 | A | PRICE-SPAN | 11 | 2026-06-15 | 2026-07-16 | 687 |   |   |   |   |   |   |   |
| T0032 | 3033574865 | A | PRICE-SPAN | 12 | 2026-06-16 | 2026-07-17 | 991 |   |   |   |   |   |   |   |
| T0033 | 3033686701 | A | PRICE-SPAN | 13 | 2026-06-17 | 2026-07-20 | 800 |   |   |   |   |   |   |   |
| T0034 | 3089231006 | A | PRICE-SPAN | 14 | 2026-06-18 | 2026-07-21 | 409 |   |   |   |   |   |   |   |
| T0035 | 3070117345 | A | PRICE-SPAN | 15 | 2026-06-22 | 2026-07-22 | 313 |   |   |   |   |   |   |   |
| T0036 | 3079496977 | A | PRICE-SPAN | 16 | 2026-06-23 | 2026-07-23 | 404 |   |   |   |   |   |   |   |
| T0037 | 3021776958 | A | PRICE-SPAN | 17 | 2026-06-24 | 2026-07-24 | 372 |   |   |   |   |   |   |   |
| T0038 | 3058072588 | A | PRICE-SPAN | 18 | 2026-06-25 | 2026-07-27 | 491 |   |   |   |   |   |   |   |
| T0039 | 3028439743 | A | PRICE-SPAN | 19 | 2026-06-26 | 2026-07-28 | 202 |   |   |   |   |   |   |   |
| T0040 | 3098213005 | A | PRICE-SPAN | 20 | 2026-06-29 | 2026-07-29 | 391 |   |   |   |   |   |   |   |
| T0041 | 3082170756 | A | PRICE-SPAN | 1 | 2026-06-01 | 2026-07-01 | 382 |   |   |   |   |   |   |   |
| T0042 | 3057966874 | A | PRICE-SPAN | 2 | 2026-06-02 | 2026-07-02 | 692 |   |   |   |   |   |   |   |
| T0043 | 3045447062 | A | PRICE-SPAN | 3 | 2026-06-03 | 2026-07-06 | 957 |   |   |   |   |   |   |   |
| T0044 | 3040194954 | A | PRICE-SPAN | 4 | 2026-06-04 | 2026-07-07 | 543 |   |   |   |   |   |   |   |
| T0045 | 3049795497 | A | PRICE-SPAN | 5 | 2026-06-05 | 2026-07-08 | 606 |   |   |   |   |   |   |   |
| T0046 | 3023240192 | A | PRICE-SPAN | 6 | 2026-06-08 | 2026-07-09 | 424 |   |   |   |   |   |   |   |
| T0047 | 3043984011 | A | PRICE-SPAN | 7 | 2026-06-09 | 2026-07-10 | 450 |   |   |   |   |   |   |   |
| T0048 | 3088471830 | A | PRICE-SPAN | 8 | 2026-06-10 | 2026-07-13 | 1277 |   |   |   |   |   |   |   |
| T0049 | 3054596706 | A | PRICE-SPAN | 9 | 2026-06-11 | 2026-07-14 | 428 |   |   |   |   |   |   |   |
| T0050 | 3081028538 | A | PRICE-SPAN | 10 | 2026-06-12 | 2026-07-15 | 404 |   |   |   |   |   |   |   |
| T0051 | 3075926633 | A | PRICE-SPAN | 11 | 2026-06-15 | 2026-07-16 | 408 |   |   |   |   |   |   |   |
| T0052 | 3013303954 | A | PRICE-SPAN | 12 | 2026-06-16 | 2026-07-17 | 387 |   |   |   |   |   |   |   |
| T0053 | 3020300821 | A | PRICE-SPAN | 13 | 2026-06-17 | 2026-07-20 | 886 |   |   |   |   |   |   |   |
| T0054 | 3057306287 | A | PRICE-SPAN | 14 | 2026-06-18 | 2026-07-21 | 233 |   |   |   |   |   |   |   |
| T0055 | 3055424564 | A | PRICE-SPAN | 15 | 2026-06-22 | 2026-07-22 | 384 |   |   |   |   |   |   |   |
| T0056 | 3015977729 | A | PRICE-SPAN | 16 | 2026-06-23 | 2026-07-23 | 145 |   |   |   |   |   |   |   |
| T0057 | 3011641130 | A | PRICE-SPAN | 17 | 2026-06-24 | 2026-07-24 | 507 |   |   |   |   |   |   |   |
| T0058 | 3042058797 | A | PRICE-SPAN | 18 | 2026-06-25 | 2026-07-27 | 578 |   |   |   |   |   |   |   |
| T0059 | 3017679414 | A | PRICE-SPAN | 19 | 2026-06-26 | 2026-07-28 | 694 |   |   |   |   |   |   |   |

… (439 more rows in the original file)
