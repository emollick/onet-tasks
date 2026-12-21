# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harborgate\_batch\_file\_guide\_v4.3.pdf

[Open the file](inputs/Harborgate_batch_file_guide_v4.3.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Harborgate Payments  |  Batch Instruction File Guide v4.3
Page 1
Harborgate Payments
Batch Instruction File Guide, version 4.3, effective 1 March 2026
This guide describes the file a merchant uploads to run many payment instructions at once. Harborgate checks
the file, then passes each instruction to the card networks, PayPal or the ACH operator. Harborgate checks
format, windows and limits only. Keeping to the rules of Visa, Mastercard, American Express, Discover, PayPal
and Nacha is the merchant's responsibility.
1. File basics
Plain CSV, UTF-8, comma separated, header row exactly as shown in section 2. Name it
CBWS_YYYYMMDD_nn.csv, using the upload date and a two-digit sequence. One row per instruction.
Amounts carry two decimals, with no currency symbol and no thousands separator. Dates are YYYYMMDD.
Leave a field empty when it does not apply. Extra columns are rejected.
The file ends with one trailer row: seq is the word TRAILER, action is the number of instruction rows, and
amount is the sum of the amount column over all instruction rows. All other trailer fields are empty.
Instructions run on banking days, Monday to Friday, in seq order. Files for same-day running must be in by
5:00 p.m. Eastern. A process_on date that falls on a weekend or bank holiday is rejected (E-07). process_on
may be today or up to 14 calendar days ahead.
2. Columns
Column
Contents
seq
1, 2, 3 and so on
action
One of the actions in section 3
process_on
Date the instruction runs
order_no
Merchant order number
txn_id
The Harborgate transaction the instruction acts on
token
Stored card or bank token, for CHARGE, ACH_DEBIT and PAUSE_PLAN
amount
Amount. 0.00 for VOID and PAUSE_PLAN
methods
PAYLINK only: CARD, ACH, PAYPAL, or several joined with a vertical bar, such as ACH|PAYPAL
entry_desc
ACH_DEBIT and ACH_RETRY only: the Company Entry Description the bank shows, up to 10 characters
merchant_ref
Merchant's own reference, up to 24 characters, letters, digits and hyphens. See section 6
3. Actions
Action
Needs
What it does
CAPTURE
txn_id, amount
Takes the money on an open authorization. Up to the authorized amount, never
more (E-11). One capture per authorization. Whatever is not captured is released
back to the customer.
VOID
txn_id
Releases an open authorization. Rejected (E-14) if the authorization has already
lapsed or been captured.
CHARGE
token, amount
Authorizes and captures in one step on a stored card. Sent to the networks as a
merchant-initiated transaction. Rejected (E-21) unless cof_consent is Y for the
token.
PAYLINK
amount, methods
E-mails the customer on file a secure payment page for the amount, limited to the
methods listed. The link is good for 7 days. Card payments through a link capture
at once.

--- page 2 of 3 ---
Harborgate Payments  |  Batch Instruction File Guide v4.3
Page 2
Action
Needs
What it does
REFUND
txn_id, amount
Returns money on a captured payment. Up to the captured amount less earlier
refunds (E-16). Cards: up to 365 days after capture. PayPal: up to 180 days after
capture (E-17).
REAUTH_PP
txn_id, amount
Renews the honor period on an open PayPal authorization. Same txn_id stays in
use. Once per authorization, from day 4 to day 29.
ACH_DEBIT
token, amount,
entry_desc
New debit to a stored bank account.
ACH_RETRY
txn_id, amount,
entry_desc
Presents a returned ACH debit again.
PAUSE_PLAN
token
Stops a recurring plan from charging the token until the merchant restarts it.
An instruction that fails is reported in the next morning's result file. The rest of the file still runs.
4. Authorization windows
Harborgate will not capture an authorization outside the window below, even where a network would allow
longer. The day of the authorization is day 0. The capture must run on or before the last day shown. Windows
count calendar days.
Network and type
Last day
Visa, customer-initiated (CIT)
Day 7
Visa, merchant-initiated (MIT)
Day 5
Mastercard, final authorization (FINAL)
Day 7
Mastercard, pre-authorization (PREAUTH)
Day 30
American Express
Day 7
Discover
Day 10
PayPal authorization
Day 29. Funds are assured through day 3 only (the honor period). A
capture after day 3 is attempted against whatever is available.
5. Limits
Harborgate enforces the high ticket set by your acquirer. Card authorizations and charges above it are rejected
with code LIM. Harborgate does not track your monthly approved volume. See your acquirer agreement.
6. merchant_ref and repeat instructions
Every new instruction needs a merchant_ref not used before. When Harborgate receives a merchant_ref it has
already seen for the same transaction, it does not run a second payment. It returns the result of the first, or
completes the first if it never reached the processor. A new merchant_ref is always treated as a new
instruction.
7. Fields in the queue and event log exports
Field
Meaning
avs
Address check from the issuer. Y street and ZIP match. A street only. Z five-digit ZIP only. W nine-digit
ZIP only. N neither. U unavailable. G issuer outside the US, not supported.
cvv
M match. N no match. P not processed.
eci
3-D Secure result as returned by the network.
cof_consent
Y where the customer agreed at checkout to the card being stored and charged later by the merchant
for that order or plan.

--- page 3 of 3 ---
Harborgate Payments  |  Batch Instruction File Guide v4.3
Page 3
Field
Meaning
resp_code, advice_code
Network response code, and Mastercard merchant advice code, passed through unchanged. ACH
return codes are passed through from the bank.
card_fp
Fingerprint of the card number. The same card always gives the same fingerprint.
device_id
Browser or phone used at checkout.
channel
AUTO captured by the store when the label prints. WEB customer checkout. MANUAL entered by
staff. RECURRING scheduled plan.
```

## Julie\_handoff\_2026-08-14.eml

[Open the file](inputs/Julie_handoff_2026-08-14.eml) · email, 1 KB

```
From: Julie Lindqvist <julie@cohasbrookweaving.com>
To: Olga Kennedy <olga@cohasbrookweaving.com>
Date: Fri, 14 Aug 2026 17:42:10 -0400
Subject: Payments handoff

Hi Olga,

Here is where I left things before I disappear. Back Tuesday September 8.

- The queue export and the event log are from the gateway. The log is set to run through Sunday night and the queue prints first thing Monday.
- The store sometimes puts pattern downloads on a velocity hold over a weekend. Usually it is people on slow wifi pressing the button twice. Release them once you are happy.
- CB-17239: I sent the capture Friday afternoon and the gateway never came back to me. I have not touched it since.
- CB-16350: the first authorization ran out waiting on the backorder, so I re-authorized it myself on Friday.
- CB-11887 (the walnut one): still waiting for him to answer Christian. I would sit on the deposit until he does.
- CB-15796: I answered that chargeback on the 13th. Nothing to do but wait.
- Yarn Club: we have 214 members, 206 went through last time. The next run is set up in the gateway for the 25th and goes by itself.
- I have never had trouble with Seacoast. We usually do somewhere in the 170s or 180s a month on cards.

Phone will be off. Sorry in advance!

Julie
```

## Seacoast\_limits\_letter\_2026-08-05.pdf

[Open the file](inputs/Seacoast_limits_letter_2026-08-05.pdf) · PDF, 3 KB

```
Reference MR-26-30871
Page 1
Seacoast Merchant Acquiring
Merchant Risk and Underwriting
400 Harbor Corporate Way, Portsmouth, NH 03801
August 5, 2026
Olga Kennedy
Cohas Brook Weaving Supply
88 Canal Yard, Unit 6, Manchester, NH 03101
Merchant ID ending 4417. Processing limits for the period through March 31, 2027
Dear Ms. Kennedy,
We have completed the annual review of your card account. Your limits stay as they were last year:
Limit
Amount
Approved monthly card volume
$190,000.00
High ticket (largest single card transaction)
$5,000.00
How volume is measured. Monthly volume is the gross amount of all Visa, Mastercard, American
Express and Discover sales captured under your merchant ID in a calendar month, by capture date, Eastern
time, however the sale was submitted. Refunds, voids and chargebacks do not reduce it. PayPal and ACH
payments are not part of it.
Where you stand. July closed at $183,503.03, which is 96.6 percent of your approved volume.
If volume is exceeded. When gross captures pass the approved monthly volume, all card settlement from
that point to the end of the month is placed in a reserve account and released 120 days after month end. A
second month over the limit within twelve months also opens a full account review.
Changing a limit. Requests for a higher monthly volume or high ticket need your last three months of
bank statements and a current balance sheet. Allow ten business days. Approved changes take effect on the
first day of the following month. We do not grant exceptions for single transactions.
Please keep this letter with your merchant agreement.
Sincerely,
Merchant Risk Team
Seacoast Merchant Acquiring
Reference MR-26-30871
```

## Terms\_of\_sale\_2026-02.pdf

[Open the file](inputs/Terms_of_sale_2026-02.pdf) · PDF, 3 KB

```
Cohas Brook Weaving Supply  |  Manchester, NH
Page 1
Cohas Brook Weaving Supply
Terms of sale, posted at cohasbrookweaving.com/terms, last changed February 2, 2026
1. Paying for stock items
We take cards, PayPal, and bank transfer (ACH) from US accounts. We authorize your card when you order
and charge it when the order ships. If an order ships in parts, we charge each part as it ships. Outbound freight
goes on the first part. Digital drafts are charged when the download is released.
2. Looms made to order
A loom made to order takes a deposit of 30 percent of the loom price. We charge the deposit when you place
the order. The balance, including freight, is charged to the card on file no earlier than 7 days before the loom
ships, and always before it leaves our building. Looms marked as stock are sold like any other stock item and
take no deposit.
Deposits go toward materials and shop time. They are not refundable once we have scheduled your build.
3. Stored cards
If you tick the box at checkout, we store a token for your card with our payment gateway and may charge it for
the rest of that order, or for your plan, as described on this page. We do not see or keep your full card number.
4. Shipping times
Each order shows a ship date. If we are going to miss it, we will write to you with a new one.
5. Returns
You may return unused stock items within 60 days of delivery. We refund the price of what comes back. We do
not refund outbound freight on a change of mind. If the mistake was ours, or the item arrived damaged, we
refund everything, including freight. Refunds are made within 3 business days of the return being checked in.
Winders and motors carry a one-year warranty for repair, replacement or refund of the item.
6. Returned bank payments
If an ACH payment is returned unpaid, we may collect a returned payment fee of $25.00 from the same
account.
7. Yarn Club
The Yarn Club is $42.00 a month, freight included. We charge your stored card on the 25th for the next month's
box, or on the next business day if the 25th is a weekend or holiday. Boxes ship only after the charge goes
through. Cancel any time before the 25th.
8. Sales tax
New Hampshire has no sales tax. We collect Massachusetts sales tax on merchandise shipped there.
```

## disputes\_and\_alerts\_2026-08-17.csv

[Open the file](inputs/disputes_and_alerts_2026-08-17.csv) · CSV table, 1 KB

| case\_id | opened | network | stage | reason | order\_no | txn\_id | amount | funds\_status | respond\_by | source\_note |
|---|---|---|---|---|---|---|---|---|---|---|
| SC-77418 | 2026-08-13 | Visa | CHARGEBACK | 13.6 Credit not processed | CB-15527 | hg\_q2uq2nte86 | 480.00 | Debited from 08/14 deposit | 2026-09-04 | Cardholder returned goods, no credit seen |
| SC-77433 | 2026-08-13 | Amex | INQUIRY | Goods returned, credit not received | CB-15716 | hg\_54bmw7baf8 | 742.00 | No funds moved | 2026-09-02 | Card member contacted Amex 08/12 |
| SC-77391 | 2026-08-06 | Mastercard | CHARGEBACK | 4853 Not as described | CB-15796 | hg\_mzekhzc88z | 468.40 | Debited from 08/07 deposit | 2026-08-21 | Answered by Julie 08/13, awaiting outcome |
| SC-77440 | 2026-08-15 | Visa | FRAUD REPORT (TC40) | Card-absent fraud reported by issuer | CB-17359 | hg\_tc59d6y7t4 | 368.50 | No funds moved |   | Information record from issuer |

## gateway\_event\_log\_2026-07-01\_to\_2026-08-16.csv

[Open the file](inputs/gateway_event_log_2026-07-01_to_2026-08-16.csv) · CSV table, 560 KB

| event\_time\_et | event | result | order\_no | customer\_id | method | network | last4 | card\_fp | amount | resp\_code | advice\_code | txn\_id | merchant\_ref | channel | device\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 06:44:47 | AUTH | APPROVED | CB-15289 | C-12172 | CARD | Visa | 3640 | fp\_brzrhkwq | 95.56 | 00 |   | hg\_keh2avpmfx | CB-15289-AUTH1 | AUTO | dv\_pmm6y2w5 |
| 2026-07-01 06:48:42 | AUTH | APPROVED | CB-15290 | C-10245 | CARD | Mastercard | 8552 | fp\_56cyudwk | 118.21 | 00 |   | hg\_m5q4kmcmcs | CB-15290-AUTH1 | AUTO | dv\_ar463uan |
| 2026-07-01 06:58:02 | AUTH | APPROVED | CB-15291 | C-12098 | CARD | Amex | 6220 | fp\_9jzhj959 | 169.43 | 00 |   | hg\_6dc3btfgpb | CB-15291-AUTH1 | AUTO | dv\_mfuetdgt |
| 2026-07-01 07:36:53 | AUTH | APPROVED | CB-15292 | C-11605 | CARD | Visa | 2439 | fp\_du67fb9j | 130.28 | 00 |   | hg\_jwnwepagkw | CB-15292-AUTH1 | AUTO | dv\_v6fvchfp |
| 2026-07-01 07:58:59 | AUTH | DECLINED | CB-15293 | C-11291 | CARD | Mastercard | 7733 | fp\_pxf6826b | 180.55 | 05 |   | hg\_mvzu3afubz | CB-15293-AUTH1 | AUTO | dv\_zphtc7vx |
| 2026-07-01 08:01:59 | AUTH | APPROVED | CB-15293 | C-11291 | CARD | Mastercard | 7733 | fp\_pxf6826b | 180.55 | 00 |   | hg\_fngfn536hs | CB-15293-AUTH1 | AUTO | dv\_zphtc7vx |
| 2026-07-01 08:33:14 | AUTH | APPROVED | CB-15294 | C-10390 | CARD | Visa | 7357 | fp\_k8at2tkw | 38.55 | 00 |   | hg\_73rvugwtvb | CB-15294-AUTH1 | AUTO | dv\_ndxgz78d |
| 2026-07-01 08:53:48 | AUTH | APPROVED | CB-15295 | C-12527 | CARD | Visa | 1138 | fp\_3248wcuh | 46.56 | 00 |   | hg\_xrat3xeg3t | CB-15295-AUTH1 | AUTO | dv\_jjfcmxb7 |
| 2026-07-01 09:01:22 | CAPTURE | SUCCESS | CB-15254 | C-12602 | CARD | Mastercard | 7810 |   | 80.57 |   |   | hg\_xxcv9t6eyt | CB-15254-CAP1 | AUTO |   |
| 2026-07-01 09:01:52 | CAPTURE | SUCCESS | CB-15288 | C-10201 | CARD | Discover | 0893 |   | 37.57 |   |   | hg\_usu564y45t | CB-15288-CAP1 | AUTO |   |
| 2026-07-01 09:02:19 | CAPTURE | SUCCESS | CB-15252 | C-10196 | CARD | Visa | 0731 |   | 64.49 |   |   | hg\_5hfud4as74 | CB-15252-CAP1 | AUTO |   |
| 2026-07-01 09:05:06 | CAPTURE | SUCCESS | CB-15267 | C-12561 | CARD | Visa | 0642 |   | 76.49 |   |   | hg\_kftsse48tf | CB-15267-CAP1 | AUTO |   |
| 2026-07-01 09:10:39 | CAPTURE | SUCCESS | CB-15279 | C-10677 | CARD | Visa | 4307 |   | 82.01 |   |   | hg\_7ezgv27ac3 | CB-15279-CAP1 | AUTO |   |
| 2026-07-01 09:16:33 | AUTH | APPROVED | CB-15296 | C-10663 | CARD | Visa | 6952 | fp\_7xpy46ng | 133.23 | 00 |   | hg\_muprek4pbd | CB-15296-AUTH1 | AUTO | dv\_fr6n9zgh |
| 2026-07-01 09:25:30 | AUTH | APPROVED | CB-15297 | C-10673 | CARD | Mastercard | 6939 | fp\_tjwafqrs | 73.25 | 00 |   | hg\_6kpsydgjtu | CB-15297-AUTH1 | AUTO | dv\_992azr4n |
| 2026-07-01 09:35:26 | CAPTURE | SUCCESS | CB-15273 | C-12107 | CARD | Mastercard | 2837 |   | 109.15 |   |   | hg\_wdg5kgqkwm | CB-15273-CAP1 | AUTO |   |
| 2026-07-01 09:37:47 | CAPTURE | SUCCESS | CB-15268 | C-10868 | CARD | Mastercard | 6505 |   | 49.57 |   |   | hg\_ama6u9csqk | CB-15268-CAP1 | AUTO |   |
| 2026-07-01 09:38:23 | CAPTURE | SUCCESS | CB-15248 | C-12309 | CARD | Visa | 4906 |   | 139.54 |   |   | hg\_z8ssqxennh | CB-15248-CAP1 | AUTO |   |
| 2026-07-01 09:42:17 | CAPTURE | SUCCESS | CB-15260 | C-10539 | CARD | Visa | 3449 |   | 53.59 |   |   | hg\_29hmxzdwbw | CB-15260-CAP1 | AUTO |   |
| 2026-07-01 09:54:47 | AUTH | APPROVED | CB-15298 | C-12471 | CARD | Visa | 1610 | fp\_vsvnykh4 | 180.40 | 00 |   | hg\_tbf65cpabb | CB-15298-AUTH1 | AUTO | dv\_55m9pv54 |
| 2026-07-01 09:57:04 | CAPTURE | SUCCESS | CB-15091 | C-12006 | CARD | Visa | 2006 |   | 715.61 |   |   | hg\_pubeb4js7g | CB-15091-CAP1 | MANUAL |   |
| 2026-07-01 10:14:11 | CAPTURE | SUCCESS | CB-15263 | C-10865 | CARD | Visa | 5016 |   | 118.00 |   |   | hg\_vttnbukask | CB-15263-CAP1 | AUTO |   |
| 2026-07-01 10:33:42 | AUTH | DECLINED | CB-15301 | C-11098 | CARD | Visa | 5782 | fp\_gzt3zauw | 83.39 | 05 |   | hg\_vac8k7a3m3 | CB-15301-AUTH1 | AUTO | dv\_x2wjd9jm |
| 2026-07-01 10:33:52 | AUTH | DECLINED | CB-15299 | C-10431 | CARD | Visa | 5772 | fp\_qc6hhnr8 | 245.55 | 05 |   | hg\_3c8kythj36 | CB-15299-AUTH1 | AUTO | dv\_bfns2rkq |
| 2026-07-01 10:35:28 | AUTH | DECLINED | CB-15300 | C-10456 | CARD | Amex | 0834 | fp\_jvgcm8ar | 52.77 | 05 |   | hg\_r8s3amuewj | CB-15300-AUTH1 | AUTO | dv\_vf3u8tvj |
| 2026-07-01 10:35:52 | AUTH | APPROVED | CB-15299 | C-10431 | CARD | Visa | 5772 | fp\_qc6hhnr8 | 245.55 | 00 |   | hg\_usrjwhs4ap | CB-15299-AUTH1 | AUTO | dv\_bfns2rkq |
| 2026-07-01 10:36:28 | AUTH | APPROVED | CB-15300 | C-10456 | CARD | Amex | 0834 | fp\_jvgcm8ar | 52.77 | 00 |   | hg\_6zcpbzt9c3 | CB-15300-AUTH1 | AUTO | dv\_vf3u8tvj |
| 2026-07-01 10:37:42 | AUTH | APPROVED | CB-15301 | C-11098 | CARD | Visa | 5782 | fp\_gzt3zauw | 83.39 | 00 |   | hg\_87jd5fkup7 | CB-15301-AUTH1 | AUTO | dv\_x2wjd9jm |
| 2026-07-01 10:38:53 | CAPTURE | SUCCESS | CB-15264 | C-11825 | CARD | Visa | 7785 |   | 134.08 |   |   | hg\_6c5p3zc8b5 | CB-15264-CAP1 | AUTO |   |
| 2026-07-01 10:44:37 | CAPTURE | SUCCESS | CB-15270 | C-12246 | CARD | Mastercard | 1495 |   | 84.78 |   |   | hg\_javr8jkcmq | CB-15270-CAP1 | AUTO |   |
| 2026-07-01 10:55:06 | CAPTURE | SUCCESS | CB-15245 | C-10132 | CARD | Visa | 8431 |   | 81.37 |   |   | hg\_vfevbcsw4r | CB-15245-CAP1 | AUTO |   |
| 2026-07-01 10:55:28 | CAPTURE | SUCCESS | CB-15281 | C-12137 | CARD | Mastercard | 1000 |   | 90.87 |   |   | hg\_v979hpva72 | CB-15281-CAP1 | AUTO |   |
| 2026-07-01 11:11:24 | AUTH | APPROVED | CB-15302 | C-11061 | CARD | Mastercard | 4026 | fp\_9eyxesa5 | 168.34 | 00 |   | hg\_wwu3bqhrv4 | CB-15302-AUTH1 | AUTO | dv\_u4f38bzj |
| 2026-07-01 11:12:01 | CAPTURE | SUCCESS | CB-15271 | C-11630 | CARD | Amex | 9752 |   | 100.31 |   |   | hg\_9k7f2pf2uy | CB-15271-CAP1 | AUTO |   |
| 2026-07-01 11:17:59 | CAPTURE | SUCCESS | CB-15278 | C-10685 | CARD | Mastercard | 2468 |   | 57.34 |   |   | hg\_dd35fw65cn | CB-15278-CAP1 | AUTO |   |
| 2026-07-01 11:28:38 | CAPTURE | SUCCESS | CB-15266 | C-10629 | PAYPAL | PayPal |   |   | 83.20 |   |   | hg\_mm4hyy78gq | CB-15266-CAP1 | AUTO |   |
| 2026-07-01 11:30:08 | CAPTURE | SUCCESS | CB-15274 | C-11473 | CARD | Visa | 8204 |   | 63.62 |   |   | hg\_dajxh793kw | CB-15274-CAP1 | AUTO |   |
| 2026-07-01 11:31:22 | AUTH | APPROVED | CB-15303 | C-11001 | CARD | Amex | 2736 | fp\_2p7qxjt2 | 57.75 | 00 |   | hg\_dmzmmqsvbn | CB-15303-AUTH1 | AUTO | dv\_wuyexbw7 |
| 2026-07-01 11:53:26 | CAPTURE | SUCCESS | CB-15246 | C-11534 | CARD | Mastercard | 8474 |   | 68.46 |   |   | hg\_ucy32vaq4h | CB-15246-CAP1 | AUTO |   |
| 2026-07-01 11:56:43 | CAPTURE | SUCCESS | CB-15256 | C-10763 | PAYPAL | PayPal |   |   | 74.18 |   |   | hg\_cqcwvnhear | CB-15256-CAP1 | AUTO |   |
| 2026-07-01 12:12:13 | CAPTURE | SUCCESS | CB-15259 | C-11530 | CARD | Visa | 8659 |   | 68.44 |   |   | hg\_edbtbeyng2 | CB-15259-CAP1 | AUTO |   |
| 2026-07-01 12:19:55 | AUTH | APPROVED | CB-15304 | C-11063 | CARD | Amex | 9203 | fp\_kkt6weg7 | 152.70 | 00 |   | hg\_98ncwmd6fs | CB-15304-AUTH1 | AUTO | dv\_5suk9yec |
| 2026-07-01 12:23:05 | CAPTURE | SUCCESS | CB-15247 | C-11265 | PAYPAL | PayPal |   |   | 44.51 |   |   | hg\_kevjff8y3n | CB-15247-CAP1 | AUTO |   |
| 2026-07-01 12:31:27 | CAPTURE | SUCCESS | CB-15249 | C-11369 | CARD | Mastercard | 0837 |   | 136.66 |   |   | hg\_n8a4fuwnnj | CB-15249-CAP1 | AUTO |   |
| 2026-07-01 12:32:43 | AUTH | DECLINED | CB-15305 | C-10121 | PAYPAL | PayPal |   |   | 164.23 | PP10417 |   | hg\_27sqn4zcsx | CB-15305-AUTH1 | AUTO | dv\_m9upjs98 |
| 2026-07-01 12:33:43 | AUTH | APPROVED | CB-15305 | C-10121 | PAYPAL | PayPal |   |   | 164.23 | 00 |   | hg\_5u6jhcgjdm | CB-15305-AUTH1 | AUTO | dv\_m9upjs98 |
| 2026-07-01 12:38:31 | CAPTURE | SUCCESS | CB-15241 | C-10333 | CARD | Amex | 4955 |   | 24.73 |   |   | hg\_vs55u7qjpw | CB-15241-CAP1 | AUTO |   |
| 2026-07-01 12:39:33 | AUTH | APPROVED | CB-15306 | C-12013 | CARD | Amex | 2128 | fp\_4hwys329 | 84.85 | 00 |   | hg\_56dp9jknpp | CB-15306-AUTH1 | AUTO | dv\_tpyevzts |
| 2026-07-01 12:46:36 | AUTH | APPROVED | CB-15307 | C-12239 | CARD | Amex | 7912 | fp\_a87yqx9e | 236.34 | 00 |   | hg\_vu5y7m65sb | CB-15307-AUTH1 | AUTO | dv\_8vqbsbey |
| 2026-07-01 12:47:13 | CAPTURE | SUCCESS | CB-15284 | C-10663 | CARD | Visa | 6952 |   | 72.98 |   |   | hg\_2vnjx6377x | CB-15284-CAP1 | AUTO |   |
| 2026-07-01 12:51:54 | AUTH | APPROVED | CB-15308 | C-12415 | CARD | Visa | 6204 | fp\_yywxjruj | 167.94 | 00 |   | hg\_e2q8wu7e8j | CB-15308-AUTH1 | AUTO | dv\_whxbbbes |
| 2026-07-01 13:13:08 | CAPTURE | SUCCESS | CB-15286 | C-11147 | PAYPAL | PayPal |   |   | 51.65 |   |   | hg\_4rateg846a | CB-15286-CAP1 | AUTO |   |
| 2026-07-01 13:17:48 | CAPTURE | SUCCESS | CB-15244 | C-11995 | CARD | Discover | 8563 |   | 395.50 |   |   | hg\_jqnf2nyf5w | CB-15244-CAP1 | AUTO |   |
| 2026-07-01 13:25:51 | CAPTURE | SUCCESS | CB-15251 | C-10969 | CARD | Mastercard | 6276 |   | 293.96 |   |   | hg\_7t337zxyys | CB-15251-CAP1 | AUTO |   |
| 2026-07-01 13:27:02 | CAPTURE | SUCCESS | CB-15280 | C-11439 | CARD | Visa | 9884 |   | 82.44 |   |   | hg\_932av76u9u | CB-15280-CAP1 | AUTO |   |
| 2026-07-01 13:29:21 | CAPTURE | SUCCESS | CB-15287 | C-10310 | CARD | Visa | 5232 |   | 70.02 |   |   | hg\_9benkcuntk | CB-15287-CAP1 | AUTO |   |
| 2026-07-01 13:29:53 | CAPTURE | SUCCESS | CB-15243 | C-11707 | CARD | Visa | 5885 |   | 61.55 |   |   | hg\_nuavuun3uz | CB-15243-CAP1 | AUTO |   |
| 2026-07-01 13:31:25 | CAPTURE | SUCCESS | CB-15262 | C-11818 | CARD | Visa | 1843 |   | 116.03 |   |   | hg\_dncaqhcsc8 | CB-15262-CAP1 | AUTO |   |
| 2026-07-01 13:36:01 | AUTH | APPROVED | CB-15309 | C-11444 | CARD | Visa | 3357 | fp\_meyt29n6 | 48.22 | 00 |   | hg\_kxmr8kkcj9 | CB-15309-AUTH1 | AUTO | dv\_np3wr5kx |

… (4,297 more rows and more columns in the original file)

## loom\_build\_schedule.xlsx

[Open the file](inputs/loom_build_schedule.xlsx) · Excel workbook, 6 KB

**Sheet: Loom builds**

| Order | Customer | Loom | Ordered | Deposit 30% | Balance incl. freight | Ship date given at order | Revised ship 1 | Revised ship 2 | Ship date now | Where it is | Notes (CC) | Updated Fri 8/14 p.m. - C. Carlson |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CB-12908 | C-12090 | Piscataquog 36 floor loom, cherry, made to order | 2026-05-12 | 945 | 2415 | 2026-08-21 |   |   | 2026-08-21 | Finishing | Crated Thursday, truck Friday |   |
| CB-13307 | C-11556 | Piscataquog 36 floor loom, cherry, made to order | 2026-05-20 | 744 | 1911 | 2026-08-27 |   |   | 2026-08-27 | Finishing |   |   |
| CB-13201 | C-11676 | Piscataquog 36 floor loom, cherry, made to order | 2026-05-18 | 795 | 2030 | 2026-08-28 | 2026-08-31 |   | 2026-08-31 | Assembly | Truck moved Fri to Mon |   |
| CB-12533 | C-12576 | Uncanoonuc 45 jack loom, 8 shaft | 2026-05-04 | 1305 | 3310 | 2026-08-28 | 2026-09-02 |   | 2026-09-02 | Assembly | Truck confirmed Wed 9/2 |   |
| CB-12356 | C-12003 | Amoskeag 60 countermarch loom | 2026-04-30 | 1494 | 3776 | 2026-09-03 |   |   | 2026-09-03 | Assembly |   |   |
| CB-12211 | C-10586 | Amoskeag 60 countermarch loom | 2026-04-27 | 1626 | 4084 | 2026-09-04 |   |   | 2026-09-04 | Finishing |   |   |
| CB-13577 | C-12108 | Piscataquog 36 floor loom, cherry, made to order | 2026-05-26 | 846 | 2164 | 2026-08-31 | 2026-09-10 |   | 2026-09-10 | Waiting on breast beam | Beam blank checked, recut |   |
| CB-14238 | C-11264 | Uncanoonuc 45 jack loom, 8 shaft | 2026-06-09 | 1305 | 3275 | 2026-09-25 |   |   | 2026-09-25 | Cut list |   |   |
| CB-14838 | C-12447 | Massabesic 24 workshop dobby | 2026-06-22 | 1380 | 3450 | 2026-10-02 |   |   | 2026-10-02 | Cut list |   |   |
| CB-15496 | C-11549 | Piscataquog 36 floor loom, cherry, made to order | 2026-07-06 | 846 | 2204 | 2026-10-09 |   |   | 2026-10-09 | Not started |   |   |
| CB-11887 | C-11396 | Piscataquog 36 floor loom, walnut, made to order | 2026-04-20 | 1185 | 2980 | 2026-06-26 | 2026-07-31 | 2026-10-16 | 10/16 if walnut lands | Stopped - no walnut | 1st delay emailed 6/19, customer OK 6/21. 2nd delay emailed 7/28, nothing back |   |
| CB-15885 | C-11049 | Amoskeag 60 countermarch loom | 2026-07-14 | 1494 | 3716 | 2026-10-23 |   |   | 2026-10-23 | Not started |   |   |
| CB-16625 | C-12027 | Piscataquog 36 floor loom, cherry, made to order | 2026-07-27 | 945 | 2435 | 2026-10-30 |   |   | 2026-10-30 | Not started |   |   |
| CB-17407 | C-10580 | Piscataquog 36 floor loom, cherry, made to order | 2026-08-14 | 945 | 2415 | 2026-11-13 |   |   | 2026-11-13 | Not started | Deposit to be taken |   |
| CB-17543 | C-12262 | Massabesic 24 workshop dobby | 2026-08-16 | 1380 | 3460 | 2026-11-20 |   |   | 2026-11-20 | Not started | Deposit to be taken |   |

## open\_payments\_queue\_2026-08-17.csv

[Open the file](inputs/open_payments_queue_2026-08-17.csv) · CSV table, 11 KB

| queue\_id | opened\_et | type | order\_no | customer\_id | method | network | last4 | amount | auth\_basis | mc\_auth\_type | avs | cvv | eci | resp\_code | advice\_code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q001 | 2026-04-21 10:14 | DEPOSIT\_HELD | CB-11887 | C-11396 | CARD | Visa | 5059 | 1185.00 |   |   |   |   |   |   |   |
| Q002 | 2026-07-27 06:07 | CHARGE\_FAILED | CB-16482 | C-10514 | CARD | Visa | 7853 | 42.00 | MIT |   |   |   |   | 43 |   |
| Q003 | 2026-08-03 08:10 | CHARGE\_FAILED | CB-16477 | C-10815 | CARD | Visa | 1174 | 42.00 | MIT |   |   |   |   | 46 |   |
| Q004 | 2026-08-03 08:13 | CHARGE\_FAILED | CB-16479 | C-10672 | CARD | Visa | 5195 | 42.00 | MIT |   |   |   |   | 54 |   |
| Q005 | 2026-08-03 08:34 | CHARGE\_FAILED | CB-16478 | C-12595 | CARD | Visa | 7773 | 42.00 | MIT |   |   |   |   | R1 |   |
| Q006 | 2026-08-06 10:41 | AUTH\_OPEN | CB-17027 | C-11328 | PAYPAL | PayPal |   | 614.90 | CIT |   |   |   |   | 00 |   |
| Q007 | 2026-08-07 16:00 | AUTH\_OPEN | CB-17088 | C-12099 | CARD | Amex | 9280 | 619.17 | CIT |   | Y | M | 07 | 00 |   |
| Q008 | 2026-08-08 14:23 | AUTH\_OPEN | CB-17127 | C-11617 | CARD | Discover | 0280 | 741.60 | CIT |   | Y | M | 07 | 00 |   |
| Q009 | 2026-08-09 17:17 | AUTH\_OPEN | CB-17169 | C-11477 | CARD | Visa | 5430 | 670.40 | CIT |   | Y | M | 07 | 00 |   |
| Q010 | 2026-08-10 08:11 | CHARGE\_FAILED | CB-16476 | C-11143 | CARD | Visa | 3721 | 42.00 | MIT |   |   |   |   | 51 |   |
| Q011 | 2026-08-10 08:16 | CHARGE\_FAILED | CB-16480 | C-12104 | CARD | Mastercard | 3529 | 42.00 | MIT |   |   |   |   | 05 | 03 |
| Q012 | 2026-08-10 08:39 | CHARGE\_FAILED | CB-16481 | C-12266 | CARD | Mastercard | 8405 | 42.00 | MIT |   |   |   |   | 51 | 02 |
| Q013 | 2026-08-10 10:31 | AUTH\_OPEN | CB-17191 | C-10395 | CARD | Visa | 4697 | 499.10 | CIT |   | Y | M | 07 | 00 |   |
| Q014 | 2026-08-11 08:44 | AUTH\_OPEN | CB-17234 | C-10263 | CARD | Mastercard | 8787 | 701.40 | CIT | FINAL | Y | M | 00 | 00 |   |
| Q015 | 2026-08-11 10:32 | REFUND\_REQUESTED | CB-15716 | C-10322 | CARD | Amex | 8039 | 742.00 |   |   |   |   |   |   |   |
| Q016 | 2026-08-11 14:24 | AUTH\_OPEN | CB-17255 | C-11694 | CARD | Amex | 7175 | 598.50 | CIT |   | Y | M | 07 | 00 |   |
| Q017 | 2026-08-11 18:31 | AUTH\_OPEN | CB-17263 | C-10773 | CARD | Visa | 8390 | 566.95 | CIT |   | Z | M | 07 | 00 |   |
| Q018 | 2026-08-11 21:33 | AUTH\_OPEN | CB-17276 | C-11933 | CARD | Visa | 4743 | 641.95 | CIT |   | Y | M | 07 | 00 |   |
| Q019 | 2026-08-12 08:37 | AUTH\_OPEN | CB-17283 | C-11690 | CARD | Discover | 0230 | 797.75 | CIT |   | Y | M | 07 | 00 |   |
| Q020 | 2026-08-12 10:50 | REFUND\_REQUESTED | CB-16008 | C-11469 | CARD | Visa | 9962 | 139.00 |   |   |   |   |   |   |   |
| Q021 | 2026-08-12 11:09 | AUTH\_OPEN | CB-17289 | C-10657 | CARD | Amex | 7650 | 716.45 | CIT |   | Y | M | 07 | 00 |   |
| Q022 | 2026-08-12 14:10 | REFUND\_REQUESTED | CB-15527 | C-12500 | CARD | Visa | 2031 | 480.00 |   |   |   |   |   |   |   |
| Q023 | 2026-08-12 16:28 | AUTH\_OPEN | CB-17308 | C-10465 | CARD | Mastercard | 4550 | 3960.00 | CIT | PREAUTH | Y | M | 00 | 00 |   |
| Q024 | 2026-08-12 18:00 | AUTH\_OPEN | CB-17310 | C-12687 | CARD | Mastercard | 1990 | 887.95 | CIT | FINAL | Y | M | 02 | 00 |   |
| Q025 | 2026-08-12 19:44 | AUTH\_OPEN | CB-17316 | C-12507 | CARD | Visa | 6081 | 597.75 | CIT |   | A | M | 07 | 00 |   |
| Q026 | 2026-08-13 09:15 | REFUND\_REQUESTED | CB-8330 | C-12567 | PAYPAL | PayPal |   | 229.00 |   |   |   |   |   |   |   |
| Q027 | 2026-08-13 09:22 | AUTH\_OPEN | CB-17339 | C-12347 | CARD | Visa | 3337 | 868.10 | CIT |   | Y | M | 05 | 00 |   |
| Q028 | 2026-08-13 10:18 | ACH\_RETURNED | CB-16095 | C-12399 | ACH | ACH |   | 945.00 |   |   |   |   |   | R01 |   |
| Q029 | 2026-08-13 11:21 | ACH\_RETURNED | CB-17223 | C-10420 | ACH | ACH |   | 1240.00 |   |   |   |   |   | R01 |   |
| Q030 | 2026-08-13 11:48 | REFUND\_REQUESTED | CB-14521 | C-10587 | CARD | Visa | 3251 | 543.25 |   |   |   |   |   |   |   |
| Q031 | 2026-08-13 12:40 | AUTH\_OPEN | CB-17347 | C-10353 | CARD | Visa | 9832 | 1180.00 | CIT |   | Y | M | 07 | 00 |   |
| Q032 | 2026-08-13 13:46 | AUTH\_OPEN | CB-17348 | C-10142 | CARD | Mastercard | 3212 | 752.10 | CIT | FINAL | Y | M | 00 | 00 |   |
| Q033 | 2026-08-13 14:41 | AUTH\_OPEN | CB-17352 | C-10288 | CARD | Visa | 4782 | 1894.00 | CIT |   | G | M | 05 | 00 |   |
| Q034 | 2026-08-13 15:49 | AUTH\_OPEN | CB-17356 | C-10729 | CARD | Visa | 5667 | 1486.00 | CIT |   | Y | M | 07 | 00 |   |
| Q035 | 2026-08-13 15:50 | AUTH\_OPEN | CB-17357 | C-12585 | CARD | Visa | 9459 | 994.40 | CIT |   | Y | M | 07 | 00 |   |
| Q036 | 2026-08-13 17:38 | AUTH\_OPEN | CB-17363 | C-10992 | CARD | Visa | 2770 | 489.95 | CIT |   | Y | M | 07 | 00 |   |
| Q037 | 2026-08-13 18:51 | AUTH\_OPEN | CB-17368 | C-11664 | CARD | Mastercard | 3371 | 791.75 | CIT | FINAL | Y | M | 00 | 00 |   |
| Q038 | 2026-08-13 19:07 | AUTH\_OPEN | CB-17371 | C-12679 | CARD | Visa | 1066 | 675.40 | CIT |   | Y | M | 07 | 00 |   |
| Q039 | 2026-08-13 19:10 | AUTH\_OPEN | CB-17371 | C-12679 | CARD | Visa | 1066 | 675.40 | CIT |   | Y | M | 07 | 00 |   |
| Q040 | 2026-08-13 19:12 | AUTH\_OPEN | CB-17372 | C-10139 | CARD | Mastercard | 7362 | 806.50 | CIT | FINAL | Z | M | 00 | 00 |   |
| Q041 | 2026-08-13 20:14 | PAYMENT\_NEEDED | CB-17376 | C-10890 | CARD | Visa | 8494 | 6940.00 | CIT |   |   |   |   | LIM |   |
| Q042 | 2026-08-13 21:45 | AUTH\_OPEN | CB-17383 | C-10884 | CARD | Mastercard | 6852 | 828.15 | CIT | FINAL | Y | M | 00 | 00 |   |
| Q043 | 2026-08-14 07:00 | BALANCE\_DUE | CB-12908 | C-12090 | CARD | Visa | 1428 | 2415.00 |   |   |   |   |   |   |   |
| Q044 | 2026-08-14 07:00 | BALANCE\_DUE | CB-13201 | C-11676 | CARD | Visa | 3282 | 2030.00 |   |   |   |   |   |   |   |
| Q045 | 2026-08-14 07:00 | BALANCE\_DUE | CB-12533 | C-12576 | CARD | Visa | 5327 | 3310.00 |   |   |   |   |   |   |   |
| Q046 | 2026-08-14 07:00 | BALANCE\_DUE | CB-12356 | C-12003 | CARD | Mastercard | 7469 | 3776.00 |   |   |   |   |   |   |   |
| Q047 | 2026-08-14 07:00 | BALANCE\_DUE | CB-12211 | C-10586 | CARD | Visa | 4278 | 4084.00 |   |   |   |   |   |   |   |
| Q048 | 2026-08-14 07:00 | BALANCE\_DUE | CB-13577 | C-12108 | CARD | Amex | 0298 | 2164.00 |   |   |   |   |   |   |   |
| Q049 | 2026-08-14 08:10 | CHARGE\_FAILED | CB-16483 | C-12064 | CARD | Visa | 4007 | 42.00 | MIT |   |   |   |   | 05 |   |
| Q050 | 2026-08-14 08:12 | BALANCE\_DUE | CB-13307 | C-11556 | CARD | Visa | 7840 | 1911.00 |   |   |   |   |   | 41 |   |
| Q051 | 2026-08-14 08:28 | AUTH\_OPEN | CB-17397 | C-11687 | PAYPAL | PayPal |   | 689.00 | CIT |   |   |   |   | 00 |   |
| Q052 | 2026-08-14 09:26 | ACH\_RETURNED | CB-17252 | C-11874 | ACH | ACH |   | 1580.00 |   |   |   |   |   | R08 |   |
| Q053 | 2026-08-14 09:31 | AUTH\_OPEN | CB-17401 | C-12609 | CARD | Visa | 1920 | 742.75 | CIT |   | Y | M | 07 | 00 |   |
| Q054 | 2026-08-14 10:41 | REFUND\_REQUESTED | CB-16824 | C-12617 | CARD | Discover | 5538 | 170.00 |   |   |   |   |   |   |   |
| Q055 | 2026-08-14 11:00 | AUTH\_OPEN | CB-17404 | C-10469 | CARD | Mastercard | 4580 | 1224.40 | CIT | FINAL | Y | M | 00 | 00 |   |
| Q056 | 2026-08-14 11:20 | AUTH\_OPEN | CB-17406 | C-11552 | CARD | Amex | 3238 | 1015.95 | CIT |   | Y | M | 07 | 00 |   |
| Q057 | 2026-08-14 11:20 | AUTH\_OPEN | CB-16350 | C-10905 | CARD | Visa | 3532 | 688.40 | MIT |   | Y | M | 07 | 00 |   |
| Q058 | 2026-08-14 11:26 | AUTH\_OPEN | CB-17407 | C-10580 | CARD | Visa | 6257 | 945.00 | CIT |   | Y | M | 07 | 00 |   |
| Q059 | 2026-08-14 11:48 | AUTH\_OPEN | CB-17409 | C-11474 | CARD | Visa | 4477 | 701.85 | CIT |   | Y | M | 05 | 00 |   |

… (27 more rows and more columns in the original file)

## orders\_export\_2026-08-17.xlsx

[Open the file](inputs/orders_export_2026-08-17.xlsx) · Excel workbook, 27 KB

**Sheet: Orders**

| order\_no | order\_date | customer\_id | account | status | ship\_date | ship\_method | ship\_to | city | state | zip | merchandise | shipping | sales\_tax | order\_total | order\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CB-11887 | 2026-04-20 | C-11396 | Individual | Delayed | 2026-10-16 | LTL freight | 195 School St | Peterborough | NH | 03458 | 3950 | 215 | 0 | 4165 |   |
| CB-12211 | 2026-04-27 | C-10586 | Individual | In build | 2026-09-04 | LTL freight | 189 Pleasant St | Peterborough | NH | 03458 | 5420 | 290 | 0 | 5710 |   |
| CB-12356 | 2026-04-30 | C-12003 | Individual | In build | 2026-09-03 | LTL freight | 73 Quarry Rd | Peterborough | NH | 03458 | 4980 | 290 | 0 | 5270 |   |
| CB-12533 | 2026-05-04 | C-12576 | Individual | In build | 2026-08-28 | LTL freight | 6 Ridge Rd | Berea | KY | 40403 | 4350 | 265 | 0 | 4615 |   |
| CB-12908 | 2026-05-12 | C-12090 | Individual | In build | 2026-08-21 | LTL freight | 233 Church St | Portland | ME | 04101 | 3150 | 210 | 0 | 3360 |   |
| CB-13201 | 2026-05-18 | C-11676 | Individual | In build | 2026-08-31 | LTL freight | 94 Bobbin Ct | Eugene | OR | 97401 | 2650 | 175 | 0 | 2825 |   |
| CB-13307 | 2026-05-20 | C-11556 | Individual | In build | 2026-08-27 | LTL freight | 21 Maple St | Bellingham | WA | 98225 | 2480 | 175 | 0 | 2655 |   |
| CB-13577 | 2026-05-26 | C-12108 | Individual | In build | 2026-08-31 | LTL freight | 57 Bobbin Ct | Taos | NM | 87571 | 2820 | 190 | 0 | 3010 |   |
| CB-14238 | 2026-06-09 | C-11264 | Individual | In build | 2026-09-25 | LTL freight | 260 Old Mill Ln | Ithaca | NY | 14850 | 4350 | 230 | 0 | 4580 |   |
| CB-14521 | 2026-06-15 | C-10587 | Individual | Delivered - return received 8/13 | 2026-06-18 | UPS Ground | 465 Pleasant St | Eugene | OR | 97401 | 522 | 21.25 | 0 | 543.25 | RMA 2243, bench crack from packing. Our mistake - full refund incl. freight |
| CB-14838 | 2026-06-22 | C-12447 | Individual | In build | 2026-10-02 | LTL freight | 183 Pleasant St | Decorah | IA | 52101 | 4600 | 230 | 0 | 4830 |   |
| CB-15476 | 2026-07-05 | C-10161 | Individual | Delivered - return received 8/14 | 2026-07-08 | UPS Ground | 117 Union St | Concord | NH | 03301 | 836 | 38 | 0 | 874 | RMA 2244, changed mind, all 7 pieces back unused |
| CB-15496 | 2026-07-06 | C-11549 | Individual | In build | 2026-10-09 | LTL freight | 238 Union St | Boulder | CO | 80302 | 2820 | 230 | 0 | 3050 |   |
| CB-15527 | 2026-07-06 | C-12500 | Individual | Delivered - return received 8/12 | 2026-07-09 | UPS Ground | 351 School St | Duluth | MN | 55802 | 480 | 16.5 | 0 | 496.5 | RMA 2241, all 6 reeds back in good order, freight not refundable |
| CB-15716 | 2026-07-11 | C-10322 | Individual | Delivered - return received 8/11 | 2026-07-14 | UPS Ground | 174 Ridge Rd | Bellingham | WA | 98225 | 707 | 35 | 0 | 742 | RMA 2238, mill arrived cracked, both pieces back. Our mistake - full refund |
| CB-15796 | 2026-07-13 | C-12212 | Individual | Delivered 7/21, signed | 2026-07-16 | UPS Ground | 249 Bobbin Ct | Boulder | CO | 80302 | 450 | 18.4 | 0 | 468.4 |   |
| CB-15885 | 2026-07-14 | C-11049 | Individual | In build | 2026-10-23 | LTL freight | 154 Maple St | Arcata | CA | 95521 | 4980 | 230 | 0 | 5210 |   |
| CB-16008 | 2026-07-17 | C-11469 | Individual | Delivered - return received 8/12 | 2026-07-20 | UPS Ground | 446 Orchard Hill Rd | Belfast | ME | 04915 | 213 | 14.95 | 0 | 227.95 | RMA 2242, changed mind, inkle loom only |
| CB-16095 | 2026-07-20 | C-12399 | Thistle &amp; Treadle Studio | Hold - payment |   | UPS Ground | 153 Bobbin Ct | Athens | GA | 30601 | 917 | 28 | 0 | 945 |   |
| CB-16350 | 2026-07-26 | C-10905 | Individual | Picked - ships on date | 2026-08-20 | UPS Ground | 451 Old Mill Ln | Decorah | IA | 52101 | 670 | 18.4 | 0 | 688.4 | Backorder in, repack Thurs |
| CB-16476 | 2026-07-27 | C-11143 | Individual | Club - hold until paid |   | USPS | 363 Bobbin Ct | Bellingham | WA | 98225 | 42 | 0 | 0 | 42 |   |
| CB-16477 | 2026-07-27 | C-10815 | Individual | Club - hold until paid |   | USPS | 468 Pleasant St | Athens | GA | 30601 | 42 | 0 | 0 | 42 |   |
| CB-16478 | 2026-07-27 | C-12595 | Individual | Club - hold until paid |   | USPS | 242 Pleasant St | Asheville | NC | 28801 | 42 | 0 | 0 | 42 |   |
| CB-16479 | 2026-07-27 | C-10672 | Individual | Club - hold until paid |   | USPS | 439 Old Mill Ln | Providence | RI | 02906 | 42 | 0 | 0 | 42 |   |
| CB-16480 | 2026-07-27 | C-12104 | Individual | Club - hold until paid |   | USPS | 442 Old Mill Ln | Brattleboro | VT | 05301 | 42 | 0 | 0 | 42 |   |
| CB-16481 | 2026-07-27 | C-12266 | Individual | Club - hold until paid |   | USPS | 349 Quarry Rd | Eugene | OR | 97401 | 42 | 0 | 0 | 42 |   |
| CB-16482 | 2026-07-27 | C-10514 | Individual | Club - hold until paid |   | USPS | 190 Ridge Rd | Belfast | ME | 04915 | 42 | 0 | 0 | 42 |   |
| CB-16483 | 2026-07-27 | C-12064 | Individual | Club - hold until paid |   | USPS | 240 Pond View Dr | Lancaster | PA | 17603 | 42 | 0 | 0 | 42 |   |
| CB-16625 | 2026-07-27 | C-12027 | Individual | In build | 2026-10-30 | LTL freight | 181 Church St | Taos | NM | 87571 | 3150 | 230 | 0 | 3380 |   |
| CB-16824 | 2026-08-01 | C-12617 | Individual | Delivered - return received 8/14 | 2026-08-04 | UPS Ground | 343 Ridge Rd | Peterborough | NH | 03458 | 170 | 16.2 | 0 | 186.2 | RMA 2245, changed mind, both back unused |
| CB-17027 | 2026-08-06 | C-11328 | Individual | Picked - ships on date | 2026-08-19 | UPS Ground | 329 Orchard Hill Rd | Peterborough | NH | 03458 | 596.5 | 18.4 | 0 | 614.9 |   |
| CB-17088 | 2026-08-07 | C-12099 | Individual | Shipped | 2026-08-12 | UPS Ground | 383 School St | Northampton | MA | 01060 | 567.5 | 16.2 | 35.47 | 619.17 |   |
| CB-17127 | 2026-08-08 | C-11617 | Individual | Shipped | 2026-08-14 | UPS Ground | 455 Old Mill Ln | Providence | RI | 02906 | 715.5 | 26.1 | 0 | 741.6 |   |
| CB-17169 | 2026-08-09 | C-11477 | Individual | Shipped | 2026-08-13 | UPS Ground | 13 Union St | Ithaca | NY | 14850 | 652 | 18.4 | 0 | 670.4 |   |
| CB-17186 | 2026-08-10 | C-12559 | Individual | Open | 2026-08-19 | UPS Ground | 3 Church St | Asheville | NC | 28801 | 186 | 14.95 | 0 | 200.95 |   |
| CB-17191 | 2026-08-10 | C-10395 | Individual | Shipped | 2026-08-13 | UPS Ground | 261 Maple St | Duluth | MN | 55802 | 473 | 26.1 | 0 | 499.1 |   |
| CB-17223 | 2026-08-10 | C-10420 | Lamprey River Handweavers Guild | Hold - payment |   | UPS Ground | 434 Tannery Ln | Durham | NH | 03824 | 1207 | 33 | 0 | 1240 |   |
| CB-17234 | 2026-08-11 | C-10263 | Individual | Shipped | 2026-08-14 | UPS Ground | 94 Church St | Boulder | CO | 80302 | 683 | 18.4 | 0 | 701.4 |   |
| CB-17239 | 2026-08-11 | C-12363 | Individual | Shipped | 2026-08-14 | UPS Ground | 242 Old Mill Ln | Asheville | NC | 28801 | 852 | 22.75 | 0 | 874.75 |   |
| CB-17252 | 2026-08-11 | C-11874 | Blue Heddle Fiber Shop | Hold - payment |   | UPS Ground | 290 Pond View Dr | Decorah | IA | 52101 | 1538 | 42 | 0 | 1580 |   |
| CB-17254 | 2026-08-11 | C-12414 | Individual | Picking | 2026-08-19 | UPS Ground | 132 Quarry Rd | Concord | NH | 03301 | 340 | 14.95 | 0 | 354.95 |   |
| CB-17255 | 2026-08-11 | C-11694 | Individual | Shipped | 2026-08-13 | UPS Ground | 97 Maple St | Ann Arbor | MI | 48104 | 586 | 12.5 | 0 | 598.5 |   |
| CB-17259 | 2026-08-11 | C-10730 | Individual | Open | 2026-08-18 | UPS Ground | 215 Old Mill Ln | Portland | ME | 04101 | 278 | 12.5 | 0 | 290.5 |   |
| CB-17260 | 2026-08-11 | C-11560 | Individual | Picking | 2026-08-18 | UPS Ground | 408 School St | Lowell | MA | 01852 | 298 | 14.95 | 18.62 | 331.57 |   |
| CB-17261 | 2026-08-11 | C-11837 | Individual | Open | 2026-08-18 | UPS Ground | 179 Bobbin Ct | Lancaster | PA | 17603 | 146 | 14.95 | 0 | 160.95 |   |
| CB-17263 | 2026-08-11 | C-10773 | Individual | Shipped | 2026-08-14 | UPS Ground | 96 Quarry Rd | Boulder | CO | 80302 | 552 | 14.95 | 0 | 566.95 |   |
| CB-17272 | 2026-08-11 | C-10312 | Individual | Open | 2026-08-17 | UPS Ground | 97 Bobbin Ct | Ithaca | NY | 14850 | 338 | 8.5 | 0 | 346.5 |   |
| CB-17276 | 2026-08-11 | C-11933 | Individual | Shipped | 2026-08-13 | UPS Ground | 273 Tannery Ln | Madison | WI | 53703 | 627 | 14.95 | 0 | 641.95 |   |
| CB-17283 | 2026-08-12 | C-11690 | Individual | Picked - ships on date | 2026-08-17 | UPS Ground | 101 Tannery Ln | Lancaster | PA | 17603 | 775 | 22.75 | 0 | 797.75 |   |
| CB-17289 | 2026-08-12 | C-10657 | Individual | Shipped | 2026-08-14 | UPS Ground | 321 Maple St | Duluth | MN | 55802 | 701.5 | 14.95 | 0 | 716.45 |   |
| CB-17308 | 2026-08-12 | C-10465 | Individual | Picked - ships on date | 2026-08-20 | LTL freight | 246 Orchard Hill Rd | Ann Arbor | MI | 48104 | 3828 | 132 | 0 | 3960 |   |
| CB-17310 | 2026-08-12 | C-12687 | Individual | Shipped | 2026-08-14 | UPS Ground | 470 School St | Ann Arbor | MI | 48104 | 873 | 14.95 | 0 | 887.95 |   |
| CB-17316 | 2026-08-12 | C-12507 | Individual | Shipped | 2026-08-14 | UPS Ground | 239 Orchard Hill Rd | Keene | NH | 03431 | 575 | 22.75 | 0 | 597.75 |   |
| CB-17339 | 2026-08-13 | C-12347 | Individual | Shipped | 2026-08-14 | UPS Ground | 123 Church St | Eugene | OR | 97401 | 842 | 26.1 | 0 | 868.1 |   |
| CB-17347 | 2026-08-13 | C-10353 | Individual | Picked - ships on date | 2026-08-19 | UPS 3 Day | 77 Tannery Ln | Arcata | CA | 95521 | 1169 | 95 | 0 | 1264 | Freight corrected 8/14, was 11.00 |
| CB-17348 | 2026-08-13 | C-10142 | Individual | Shipped | 2026-08-14 | UPS Ground | 478 Maple St | Providence | RI | 02906 | 726 | 26.1 | 0 | 752.1 |   |
| CB-17352 | 2026-08-13 | C-10288 | Individual | Picked - ships on date | 2026-08-18 | UPS Ground | c/o Border Parcel Depot, 77 Main St, Box 288 | Derby Line | VT | 05830 | 1846 | 48 | 0 | 1894 | Acct since 2019, 14 prior orders |
| CB-17356 | 2026-08-13 | C-10729 | Individual | Part shipped | 2026-08-24 | UPS Ground | 138 Pleasant St | Ithaca | NY | 14850 | 1402 | 84 | 0 | 1486 | Benches to follow |
| CB-17357 | 2026-08-13 | C-12585 | Individual | Picked - ships on date | 2026-08-17 | UPS Ground | 287 Bobbin Ct | Madison | WI | 53703 | 976 | 18.4 | 0 | 994.4 |   |

… (46 more rows in the original file)

**Sheet: Lines**

| order\_no | line | sku | description | qty | unit\_price | ext\_price | line\_ship\_date | line\_status |
|---|---|---|---|---|---|---|---|---|
| CB-11887 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, walnut, made to order | 1 | 3950 | 3950 | 2026-10-16 | To ship |
| CB-12211 | 1 | LM-AMO-60 | Amoskeag 60 countermarch loom | 1 | 5420 | 5420 | 2026-09-04 | To ship |
| CB-12356 | 1 | LM-AMO-60 | Amoskeag 60 countermarch loom | 1 | 4980 | 4980 | 2026-09-03 | To ship |
| CB-12533 | 1 | LM-UNC-45 | Uncanoonuc 45 jack loom, 8 shaft | 1 | 4350 | 4350 | 2026-08-28 | To ship |
| CB-12908 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 3150 | 3150 | 2026-08-21 | To ship |
| CB-13201 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 2650 | 2650 | 2026-08-31 | To ship |
| CB-13307 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 2480 | 2480 | 2026-08-27 | To ship |
| CB-13577 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 2820 | 2820 | 2026-08-31 | To ship |
| CB-14238 | 1 | LM-UNC-45 | Uncanoonuc 45 jack loom, 8 shaft | 1 | 4350 | 4350 | 2026-09-25 | To ship |
| CB-14521 | 1 | WB-PEG-10 | Warping board, 10 yd | 1 | 112 | 112 | 2026-06-18 | Shipped |
| CB-14521 | 2 | BN-ADJ-36 | Adjustable loom bench 36 in | 1 | 318 | 318 | 2026-06-18 | Shipped |
| CB-14521 | 3 | SH-BOAT-11 | Boat shuttle 11 in, closed bottom | 2 | 46 | 92 | 2026-06-18 | Shipped |
| CB-14838 | 1 | LM-MAS-24 | Massabesic 24 workshop dobby | 1 | 4600 | 4600 | 2026-10-02 | To ship |
| CB-15476 | 1 | BW-ELEC | Electric bobbin winder | 1 | 229 | 229 | 2026-07-08 | Shipped |
| CB-15476 | 2 | WM-FLR-14 | Floor warping mill, 14 yd | 1 | 389 | 389 | 2026-07-08 | Shipped |
| CB-15476 | 3 | SH-END-13 | End-feed shuttle 13 in | 1 | 148 | 148 | 2026-07-08 | Shipped |
| CB-15476 | 4 | YRN-8-2-CTN | 8/2 unmercerized cotton, 1 lb cone | 4 | 17.5 | 70 | 2026-07-08 | Shipped |
| CB-15496 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 2820 | 2820 | 2026-10-09 | To ship |
| CB-15527 | 1 | RD-SS-45-10 | Stainless reed 45 in, 10 dent | 3 | 86 | 258 | 2026-07-09 | Shipped |
| CB-15527 | 2 | RD-SS-36-12 | Stainless reed 36 in, 12 dent | 3 | 74 | 222 | 2026-07-09 | Shipped |
| CB-15716 | 1 | WM-FLR-14 | Floor warping mill, 14 yd | 1 | 389 | 389 | 2026-07-14 | Shipped |
| CB-15716 | 2 | BN-ADJ-36 | Adjustable loom bench 36 in | 1 | 318 | 318 | 2026-07-14 | Shipped |
| CB-15796 | 1 | RG-FLAX | Rug warp, linen 8/5, 1 lb tube | 1 | 34 | 34 | 2026-07-16 | Shipped |
| CB-15796 | 2 | YRN-WOOL-SH | Shetland 2-ply wool, 8 oz cone | 2 | 24.5 | 49 | 2026-07-16 | Shipped |
| CB-15796 | 3 | SH-BOAT-11 | Boat shuttle 11 in, closed bottom | 3 | 46 | 138 | 2026-07-16 | Shipped |
| CB-15796 | 4 | BW-ELEC | Electric bobbin winder | 1 | 229 | 229 | 2026-07-16 | Shipped |
| CB-15885 | 1 | LM-AMO-60 | Amoskeag 60 countermarch loom | 1 | 4980 | 4980 | 2026-10-23 | To ship |
| CB-16008 | 1 | IK-LOOM | Inkle loom, maple | 1 | 139 | 139 | 2026-07-20 | Shipped |
| CB-16008 | 2 | RD-SS-36-12 | Stainless reed 36 in, 12 dent | 1 | 74 | 74 | 2026-07-20 | Shipped |
| CB-16095 | 1 | WM-FLR-14 | Floor warping mill, 14 yd | 1 | 389 | 389 |   | To ship |
| CB-16095 | 2 | BN-ADJ-36 | Adjustable loom bench 36 in | 1 | 318 | 318 |   | To ship |
| CB-16095 | 3 | YRN-8-2-CTN | 8/2 unmercerized cotton, 1 lb cone | 12 | 17.5 | 210 |   | To ship |
| CB-16350 | 1 | TMP-30 | Maple temple, 24-30 in | 3 | 58 | 174 | 2026-08-20 | To ship |
| CB-16350 | 2 | SH-BOAT-11 | Boat shuttle 11 in, closed bottom | 4 | 46 | 184 | 2026-08-20 | To ship |
| CB-16350 | 3 | YRN-10-2-TEN | 10/2 Tencel, 1 lb cone | 8 | 39 | 312 | 2026-08-20 | To ship |
| CB-16476 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16477 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16478 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16479 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16480 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16481 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16482 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16483 | 1 | CLUB-MO | Yarn Club monthly box, August | 1 | 42 | 42 |   | To ship |
| CB-16625 | 1 | LM-PISC-36B | Piscataquog 36 floor loom, cherry, made to order | 1 | 3150 | 3150 | 2026-10-30 | To ship |
| CB-16824 | 1 | WB-PEG-10 | Warping board, 10 yd | 1 | 112 | 112 | 2026-08-04 | Shipped |
| CB-16824 | 2 | TMP-30 | Maple temple, 24-30 in | 1 | 58 | 58 | 2026-08-04 | Shipped |
| CB-17027 | 1 | SH-END-13 | End-feed shuttle 13 in | 1 | 148 | 148 | 2026-08-19 | To ship |
| CB-17027 | 2 | YRN-WOOL-SH | Shetland 2-ply wool, 8 oz cone | 1 | 24.5 | 24.5 | 2026-08-19 | To ship |
| CB-17027 | 3 | RG-FLAX | Rug warp, linen 8/5, 1 lb tube | 10 | 34 | 340 | 2026-08-19 | To ship |
| CB-17027 | 4 | UM-SWIFT | Umbrella swift, large | 1 | 84 | 84 | 2026-08-19 | To ship |
| CB-17088 | 1 | HD-TX-95 | Texsolv heddles 9.5 in, bundle of 100 | 6 | 18.75 | 112.5 | 2026-08-12 | Shipped |
| CB-17088 | 2 | RG-FLAX | Rug warp, linen 8/5, 1 lb tube | 3 | 34 | 102 | 2026-08-12 | Shipped |
| CB-17088 | 3 | BN-ADJ-36 | Adjustable loom bench 36 in | 1 | 318 | 318 | 2026-08-12 | Shipped |
| CB-17088 | 4 | YRN-8-2-CTN | 8/2 unmercerized cotton, 1 lb cone | 2 | 17.5 | 35 | 2026-08-12 | Shipped |
| CB-17127 | 1 | YRN-WOOL-SH | Shetland 2-ply wool, 8 oz cone | 1 | 24.5 | 24.5 | 2026-08-14 | Shipped |
| CB-17127 | 2 | WB-PEG-10 | Warping board, 10 yd | 1 | 112 | 112 | 2026-08-14 | Shipped |
| CB-17127 | 3 | SH-END-13 | End-feed shuttle 13 in | 1 | 148 | 148 | 2026-08-14 | Shipped |
| CB-17127 | 4 | YRN-10-2-TEN | 10/2 Tencel, 1 lb cone | 1 | 39 | 39 | 2026-08-14 | Shipped |
| CB-17127 | 5 | RD-SS-36-12 | Stainless reed 36 in, 12 dent | 1 | 74 | 74 | 2026-08-14 | Shipped |

… (203 more rows in the original file)

## payments\_house\_rules.docx

[Open the file](inputs/payments_house_rules.docx) · Word document, 37 KB

#### Payments: how we do it

Julie Lindqvist. Last tidied up May 2026.

##### The queue

- In-stock orders under \$400 capture themselves when the label prints. They never show up in the queue unless the store puts a hold on them.

- The queue is everything else: bigger orders, looms, anything that failed, refunds, returned bank payments.

- Each queue line ends up as something: take it, let it go, send a link, refund it, or wait. Nobody likes a line that just says "pending".

##### Taking money

- Capture on the day it ships. If it has already gone, capture today.

- Loom deposits are taken when the order comes in. Loom balances follow the terms of sale. I normally run them as soon as the 7 days open.

- Christian's build schedule is right for loom dates. For everything else Guadalupe's latest e-mail is right, then the order system.

- If the address check is not a match, be happy it is really them before you capture.

- ACH orders ship after four banking days with no return.

##### When it fails

- Failed cards: run them again in the morning. Keep going until it takes or they give us another card. Yarn Club people nearly always come good.

- Returned bank payment: add the \$25 and put it through again.

- Send a payment link only when we cannot use what we have. People ignore them, so write a proper note to go with it.

##### Money going back

- Check what came back against the order, then refund within 3 business days.

- Chargebacks: I answer them in the Seacoast portal. Put the case number on the line so we can find it.

- The fraud reports from the card companies are only for information. They are not chargebacks.

##### References

- merchant_ref is the order number plus what it is and a number: CB-12345-CAP1, -VOID1, -CHG1, -LNK1, -REF1, -ACH1, -FEE1, -REA1, -PSE1. Go up a number if that one has been used (it is in the event log).

- If a box needs to be stopped, tell Guadalupe before 2 p.m. UPS comes at 3.

## payments\_inbox\_printout\_2026-08-17.pdf

[Open the file](inputs/payments_inbox_printout_2026-08-17.pdf) · PDF, 8 KB

```
--- page 1 of 4 ---
Printed from payments@cohasbrookweaving.com
Page 1
payments@cohasbrookweaving.com
Shared inbox, printed Monday 08/17/2026 7:40 AM. Folder: Payments, open. 22 messages, oldest first.
1. Order CB-11887, new ship date
From: Store contact form, customer C-11396
Sent: 06/21/2026 7:14 PM
Thanks for letting me know about the walnut. July 31 is fine with me, please carry on.
Tunde Wang
2. Order CB-15476
From: Store contact form, customer C-10161
Sent: 07/22/2026 9:02 AM
Got your note about the scratch on the shuttle. $75 off works for me, I will keep it. Thank you for sorting it so
fast.
3. Four table looms
From: Purchasing, Ossipee College (contact form)
Sent: 08/10/2026 4:40 PM
Hello, our art department would like four of the 16 inch table looms and heddles. Is the educational lead time
still about a week? Order to follow once the department signs.
4. Return for CB-15476
From: Store contact form, customer C-10161
Sent: 08/12/2026 10:15 AM
Sending it all back, including the shuttle. We are moving and I will not have the room. Nothing has been used.
Please refund the card I paid with.
5. RMA 2241
From: Store contact form, customer C-12500
Sent: 08/12/2026 6:31 PM
I sent the six reeds back on July 22 and UPS took its time. It now shows them with you as of this morning.
When can I expect my $480?
6. Returned payment CB-17223
From: Store contact form, Lamprey River Handweavers Guild, customer C-10420
Sent: 08/13/2026 8:20 AM
So sorry about the bounced payment. Our dues money was sitting in the other account. The transfer lands on
the 19th, so please put it through again any day from the 20th on. We would like the loom for our September
class.
Treasurer

--- page 2 of 4 ---
Printed from payments@cohasbrookweaving.com
Page 2
7. RMA 2243, bench
From: Store contact form, customer C-10587
Sent: 08/13/2026 12:05 PM
You should have the cracked bench and the rest by now. One thing: I closed the Visa I used for this order last
month. Could you send the refund to my Venmo instead, or I can read you my new card number over the
phone?
8. Order CB-17352
From: Store contact form, customer C-10288
Sent: 08/13/2026 3:52 PM
Bonjour from Magog! I have ordered the little 8 shaft at last. As usual it goes to the parcel depot in Derby Line
and I drive down for it. My bank asked me to confirm on my phone the second time I tried, so I hope it went
through properly. If it could reach the depot by the 21st that would be perfect.
Yuki Collins
9. Order CB-17376 will not go through
From: Store contact form, customer C-10890
Sent: 08/13/2026 8:31 PM
I am trying to buy the Massabesic 32 you have in stock and checkout says the amount is too high. My card has
plenty of room on it. If it is a limit at your end, just run it as two charges of $3,470 and I will tell my bank to
expect both. I would love to have it before Labor Day.
Jonathan Harper
10. Freight on CB-17347
From: Guadalupe Ward <guadalupe@cohasbrookweaving.com>
Sent: 08/14/2026 9:48 AM
Olga, Julie, I had the freight wrong on CB-17347. The table loom to California is $95, not $11. I wrote to the
customer. The order is corrected in the system. It goes Wednesday the 19th.
G.
11. Re: Freight on CB-17347
From: Store contact form, customer C-10353
Sent: 08/14/2026 11:26 AM
No problem, I did think $11 was low. Go ahead and put the other $84 on the same card.
12. PO 26-1187, order CB-17411
From: Purchasing, Ossipee College (contact form)
Sent: 08/14/2026 1:10 PM
The order is in on the department card. If it is easier at your end we can pay by ACH just as well, we do that for
most vendors. Accounts payable needs about a day to release it. Classes start Monday the 31st, so the looms
need to be here by the Friday before.

--- page 3 of 4 ---
Printed from payments@cohasbrookweaving.com
Page 3
13. Benches and reeds
From: Guadalupe Ward <guadalupe@cohasbrookweaving.com>
Sent: 08/14/2026 2:37 PM
Two changes since I last touched the order system.
Benches for CB-17356 came in early. They go out Wednesday the 19th, not the 24th.
The 45 inch reeds did not come, so CB-17401 moves from the 20th to Tuesday the 25th.
G.
14. Loom dates
From: Christian Carlson <christian@cohasbrookweaving.com>
Sent: 08/14/2026 4:55 PM
Updated the build schedule this afternoon. Ignore the dates in the order system for looms, they are whatever
we promised at the start. The walnut for CB-11887 is now the middle of October if we are lucky. The customer
has not answered my note of the 28th.
C.
15. Draft 118
From: Store contact form, customer C-11206
Sent: 08/15/2026 9:20 AM
I bought the overshot draft first thing this morning and it still says processing. No rush, but I was hoping to warp
this weekend.
16. Order CB-17397, different address
From: Store contact form, customer C-11687
Sent: 08/15/2026 10:12 AM
Hi, I paid with PayPal yesterday. Could you send the box to my friend in Flagstaff instead of the address on the
order? 219 Juniper Run, Flagstaff, AZ 86001. She is expecting it. Thanks!
17. Balance on CB-13307
From: Store contact form, customer C-11556
Sent: 08/15/2026 11:40 AM
Christian says my loom is nearly done, hooray. I lost my wallet so the old card is dead. Please use the new one
for the balance:
4000 0566 5566 5556, exp 04/30, code 318
Same name and address. Let me know once it goes through so I can book the day off.
Ruben Padilla
18. Order CB-17462, pickup
From: Store contact form, customer C-11569
Sent: 08/15/2026 1:03 PM
Good afternoon. I placed an order last night for the Piscataquog 36 and bench. I have my own carrier already
booked in your area on Tuesday morning, so no need to arrange freight. Could you confirm the payment is
good and have it on a pallet by 10? Very much looking forward to it.
Robert Perez

--- page 4 of 4 ---
Printed from payments@cohasbrookweaving.com
Page 4
19. Color question
From: Store contact form, customer C-10992
Sent: 08/15/2026 5:18 PM
Is the Shetland in moss close to the old heather green? If not please leave my order as it is, I will pick
something up next time.
20. Re: Order CB-17462, pickup
From: Store contact form, customer C-11569
Sent: 08/16/2026 8:44 AM
Good morning, just checking on this. The driver needs a release number by Monday noon or I lose the slot. My
bank confirms the payment is approved on their side. Happy to answer anything you need.
Robert Perez
21. Order CB-17169 arrived
From: Store contact form, customer C-11477
Sent: 08/16/2026 12:30 PM
All arrived on Friday, beautifully packed. Thank you. I do not see the charge on my card yet, is that normal?
22. RMA 2240
From: Store contact form, customer C-12567
Sent: 08/16/2026 6:05 PM
Hello, did the winder reach you? Since you have none left I am happy with the refund. I paid by PayPal back in
February and still use the same account.
```
