# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bucket\_lifecycle.json

[Open the file](output/bucket_lifecycle.json) · JSON data, 1 KB

```
{
  "Rules": [
    {
      "ID": "dump-expiry",
      "Filter": { "Prefix": "dump/" },
      "Status": "Enabled",
      "Expiration": { "Days": 21 }
    },
    {
      "ID": "binlog-expiry",
      "Filter": { "Prefix": "binlog/" },
      "Status": "Enabled",
      "Expiration": { "Days": 21 }
    },
    {
      "ID": "noncurrent-expiry",
      "Filter": { "Prefix": "" },
      "Status": "Enabled",
      "NoncurrentVersionExpiration": { "NoncurrentDays": 14 }
    },
    {
      "ID": "abort-multipart",
      "Filter": { "Prefix": "" },
      "Status": "Enabled",
      "AbortIncompleteMultipartUpload": { "DaysAfterInitiation": 3 }
    }
  ]
}
```

## EX-2026-03\_evidence\_workbook.xlsx

[Open the file](output/EX-2026-03_evidence_workbook.xlsx) · Excel workbook, 122 KB

**Sheet: Read me**

| Recovery exercise EX-2026-03: evidence workbook |   |   |
|---|---|---|
| Supports the formal report on the PartsCounter recovery exercise of Saturday 12 September 2026 (plan BC-WEB-014 v3.2). Every figure in the report is listed on sheet "Figures" with its source. |   |   |
| Yellow cells are for the department to fill in. Servers and the card gateway log in UTC; Central time was UTC minus 5 hours. Columns say which is used. |   |   |
| Checked on paper only: this workbook was built from the files supplied. No server, bucket or gateway was looked at. The gateway file ends on Monday 14 September at 5:01 PM Central, so later refunds or charges are not in it. |   |   |
| Sheet | What it holds | Who works from it |
| Treasury refunds | 60 card charges to refund, by gateway transaction number, and 7 already refunded that must not be refunded again | Treasury, Payment Operations (J. Kim) |
| Orders to mark paid | 3 orders where the exercise took the only payment. Not to be refunded or charged again | Web Operations (B. Little) |
| Customer contact | Every customer order touched by the exercise, and what to say | Parts Customer Care (C. Hawkins) |
| Figures | Each figure used in the report, calculated from the sheets below | Signatories, Internal Audit |
| R1 timeline | Clock times from the session recording, and what the two recovery routes would take | Evidence |
| R2 orders | 344 orders missing or out of date on the recovered copy. Production is NOT affected: do not re-enter these | Evidence |
| R2 start points | Where each nightly dump said to start the roll-forward, and the correct point | Database Administration |
| Binlog files | 716 binary log files in the bucket, with upload delay | Evidence |
| R3 media | What the bucket holds and how long it would take to fetch | Evidence |
| R4 window | Which moments in the past 14 days could be restored | Evidence |
| R5 dependencies | What the runbook needs from SAT1 | Infrastructure Operations |
| R6 DFW2 charges | All 90 card transactions sent from DFW2 on 12 September, classified | Treasury, Internal Audit |

**Sheet: Treasury refunds**

| Treasury: card charges from the exercise to refund |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| On 12 September the exercise at DFW2 charged customers' cards on the live merchant account BRS-PARTS-01. Refund each transaction in column B, by that number. All have settled (batch B260913), so they cannot be voided. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Work from the transaction number, not the order number: the order's own charge (column K) is correct and stays. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before paying, look for a refund on the order made after 5:00 PM on Monday 14 September. Customer Care was refunding callers one by one and may have dealt with more since. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Do NOT refund CVT88121547 (order 4416331), CVT88121599 (4415864) or CVT88121719 (4416410). They are the only payment on those orders. See sheet "Orders to mark paid". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Transaction to refund | Order | Customer | Branch | Card | Last 4 | Refund USD | Charged (Central) | Reason | Proper charge on the order | Proper charge taken (Central) | Refund reference | Date | Initials |
| 1 | CVT88121416 | 4416094 | C086361 | ABQ-061 | VISA | 1319 | 143.01 | 2026-09-12 12:00 | Charged twice | CVT88123103 | 2026-09-14 09:22 |   |   |   |
| 2 | CVT88121034 | 4416112 | C076403 | CRP-018 | VISA | 8192 | 116.58 | 2026-09-12 10:30 | Charged twice | CVT88120584 | 2026-09-12 01:00 |   |   |   |
| 3 | CVT88121042 | 4416114 | C037242 | LIT-072 | MC | 6628 | 71.98 | 2026-09-12 10:30 | Charged twice | CVT88120798 | 2026-09-12 01:01 |   |   |   |
| 4 | CVT88121046 | 4416124 | C055724 | DEN-058 | AMEX | 4653 | 154.44 | 2026-09-12 10:30 | Charged twice | CVT88120556 | 2026-09-12 01:00 |   |   |   |
| 5 | CVT88121052 | 4416127 | C098086 | SLC-060 | VISA | 3477 | 285.88 | 2026-09-12 10:30 | Charged twice | CVT88120815 | 2026-09-12 01:01 |   |   |   |
| 6 | CVT88121060 | 4416131 | C026849 | AMA-036 | AMEX | 3165 | 174.74 | 2026-09-12 10:30 | Charged twice | CVT88120741 | 2026-09-12 01:01 |   |   |   |
| 7 | CVT88121068 | 4416145 | C089342 | CLT-112 | DISC | 9076 | 141.9 | 2026-09-12 10:30 | Charged twice | CVT88120777 | 2026-09-12 01:01 |   |   |   |
| 8 | CVT88121073 | 4416146 | C075367 | CLT-112 | AMEX | 2154 | 102.03 | 2026-09-12 10:30 | Charged twice | CVT88120460 | 2026-09-12 01:00 |   |   |   |
| 9 | CVT88121077 | 4416151 | C074017 | LIT-072 | MC | 4626 | 1124.61 | 2026-09-12 10:30 | Charged twice | CVT88120628 | 2026-09-12 01:00 |   |   |   |
| 10 | CVT88121090 | 4416160 | C046591 | AMA-036 | VISA | 1456 | 115.7 | 2026-09-12 10:30 | Charged twice | CVT88120449 | 2026-09-12 01:00 |   |   |   |
| 11 | CVT88121099 | 4416167 | C074348 | LRD-022 | VISA | 0744 | 178.46 | 2026-09-12 10:30 | Charged twice | CVT88120761 | 2026-09-12 01:01 |   |   |   |
| 12 | CVT88121101 | 4416178 | C076309 | CLT-112 | MC | 3109 | 344.09 | 2026-09-12 10:30 | Charged twice | CVT88120709 | 2026-09-12 01:00 |   |   |   |
| 13 | CVT88121109 | 4416190 | C090460 | ELP-027 | VISA | 4593 | 571.91 | 2026-09-12 10:30 | Charged twice | CVT88120600 | 2026-09-12 01:00 |   |   |   |
| 14 | CVT88121115 | 4416212 | C075132 | ELP-027 | VISA | 6228 | 247.66 | 2026-09-12 10:30 | Charged twice | CVT88120762 | 2026-09-12 01:01 |   |   |   |
| 15 | CVT88121123 | 4416221 | C024185 | TUS-066 | VISA | 6708 | 1540.23 | 2026-09-12 10:30 | Charged twice | CVT88120725 | 2026-09-12 01:01 |   |   |   |
| 16 | CVT88121132 | 4416224 | C045817 | MFE-024 | MC | 3776 | 18.4 | 2026-09-12 10:30 | Charged twice | CVT88120535 | 2026-09-12 01:00 |   |   |   |
| 17 | CVT88121134 | 4416235 | C034493 | CLT-112 | MC | 0435 | 273.07 | 2026-09-12 10:30 | Charged twice | CVT88120555 | 2026-09-12 01:00 |   |   |   |
| 18 | CVT88121139 | 4416238 | C068518 | MFE-024 | MC | 9225 | 53.13 | 2026-09-12 10:30 | Charged twice | CVT88120569 | 2026-09-12 01:00 |   |   |   |
| 19 | CVT88121148 | 4416248 | C090650 | AMA-036 | VISA | 8748 | 357.23 | 2026-09-12 10:30 | Charged twice | CVT88120588 | 2026-09-12 01:00 |   |   |   |
| 20 | CVT88121157 | 4416268 | C090566 | CLT-112 | MC | 0905 | 556.17 | 2026-09-12 10:30 | Charged twice | CVT88120668 | 2026-09-12 01:00 |   |   |   |
| 21 | CVT88121158 | 4416277 | C030731 | HOU-031 | MC | 5830 | 135.9 | 2026-09-12 10:30 | Charged twice | CVT88120676 | 2026-09-12 01:00 |   |   |   |
| 22 | CVT88121167 | 4416282 | C051824 | ATL-091 | VISA | 3629 | 479.8 | 2026-09-12 10:30 | Charged twice | CVT88120659 | 2026-09-12 01:00 |   |   |   |
| 23 | CVT88121180 | 4416288 | C096655 | BHM-095 | DISC | 4852 | 108.31 | 2026-09-12 10:30 | Charged twice | CVT88120619 | 2026-09-12 01:00 |   |   |   |
| 24 | CVT88121186 | 4416294 | C026365 | LRD-022 | MC | 1397 | 631.93 | 2026-09-12 10:30 | Charged after the order was cancelled |   |   |   |   |   |
| 25 | CVT88121192 | 4416303 | C093466 | AMA-036 | VISA | 9822 | 75.18 | 2026-09-12 10:30 | Charged twice | CVT88120485 | 2026-09-12 01:00 |   |   |   |
| 26 | CVT88121195 | 4416311 | C086049 | CRP-018 | VISA | 6610 | 70.8 | 2026-09-12 10:30 | Charged twice | CVT88120469 | 2026-09-12 01:00 |   |   |   |
| 27 | CVT88121197 | 4416324 | C062274 | NSH-083 | VISA | 8232 | 367.18 | 2026-09-12 10:30 | Charged twice | CVT88120652 | 2026-09-12 01:00 |   |   |   |
| 28 | CVT88121223 | 4416349 | C083127 | LRD-022 | MC | 6879 | 146.59 | 2026-09-12 10:30 | Charged twice | CVT88120497 | 2026-09-12 01:00 |   |   |   |
| 29 | CVT88121231 | 4416352 | C085291 | MFE-024 | VISA | 4894 | 345.28 | 2026-09-12 10:30 | Charged twice | CVT88120607 | 2026-09-12 01:00 |   |   |   |
| 30 | CVT88121238 | 4416363 | C068239 | JAX-104 | DISC | 0104 | 376.3 | 2026-09-12 10:30 | Charged twice | CVT88120690 | 2026-09-12 01:00 |   |   |   |
| 31 | CVT88121247 | 4416365 | C086246 | MFE-024 | AMEX | 3392 | 1017.74 | 2026-09-12 10:30 | Charged twice | CVT88120456 | 2026-09-12 01:00 |   |   |   |
| 32 | CVT88121248 | 4416367 | C080395 | BHM-095 | MC | 0607 | 99.77 | 2026-09-12 10:30 | Charged twice | CVT88120597 | 2026-09-12 01:00 |   |   |   |
| 33 | CVT88121253 | 4416383 | C083246 | CRP-018 | VISA | 2115 | 47.27 | 2026-09-12 10:30 | Charged twice | CVT88120506 | 2026-09-12 01:00 |   |   |   |
| 34 | CVT88121261 | 4416385 | C031208 | ELP-027 | DISC | 9471 | 285.91 | 2026-09-12 10:30 | Charged twice | CVT88120578 | 2026-09-12 01:00 |   |   |   |
| 35 | CVT88121266 | 4416392 | C079778 | SAT-014 | VISA | 8721 | 549.27 | 2026-09-12 10:30 | Charged twice | CVT88120515 | 2026-09-12 01:00 |   |   |   |
| 36 | CVT88121269 | 4416394 | C080066 | ABQ-061 | DISC | 9050 | 201.72 | 2026-09-12 10:30 | Charged twice | CVT88120754 | 2026-09-12 01:01 |   |   |   |
| 37 | CVT88121278 | 4416398 | C072096 | SAT-014 | VISA | 5951 | 197.52 | 2026-09-12 10:30 | Charged twice | CVT88120613 | 2026-09-12 01:00 |   |   |   |
| 38 | CVT88121284 | 4416402 | C044867 | AMA-036 | AMEX | 8160 | 440.94 | 2026-09-12 10:30 | Charged twice | CVT88120610 | 2026-09-12 01:00 |   |   |   |
| 39 | CVT88121298 | 4416407 | C052386 | SAT-014 | MC | 7789 | 96.45 | 2026-09-12 10:30 | Charged twice | CVT88120645 | 2026-09-12 01:00 |   |   |   |
| 40 | CVT88121304 | 4416415 | C020505 | CLT-112 | VISA | 9071 | 366.52 | 2026-09-12 10:31 | Charged after the order was cancelled |   |   |   |   |   |
| 41 | CVT88121307 | 4416438 | C053704 | BHM-095 | AMEX | 2407 | 113.27 | 2026-09-12 10:31 | Charged twice | CVT88120720 | 2026-09-12 01:01 |   |   |   |
| 42 | CVT88121311 | 4416443 | C075606 | JAX-104 | DISC | 7007 | 734.98 | 2026-09-12 10:31 | Charged twice | CVT88120529 | 2026-09-12 01:00 |   |   |   |
| 43 | CVT88121320 | 4416447 | C095512 | PHX-064 | VISA | 2432 | 119.84 | 2026-09-12 10:31 | Charged twice | CVT88120808 | 2026-09-12 01:01 |   |   |   |
| 44 | CVT88121321 | 4416450 | C046708 | LIT-072 | VISA | 6171 | 247.31 | 2026-09-12 10:31 | Charged twice | CVT88120525 | 2026-09-12 01:00 |   |   |   |
| 45 | CVT88121330 | 4416454 | C025079 | LRD-022 | DISC | 5850 | 151.02 | 2026-09-12 10:31 | Charged twice | CVT88120716 | 2026-09-12 01:00 |   |   |   |
| 46 | CVT88121335 | 4416477 | C048073 | TUS-066 | MC | 2471 | 177.68 | 2026-09-12 10:31 | Charged twice | CVT88120560 | 2026-09-12 01:00 |   |   |   |
| 47 | CVT88121337 | 4416487 | C036028 | ATL-091 | VISA | 8355 | 63.99 | 2026-09-12 10:31 | Charged twice | CVT88120731 | 2026-09-12 01:01 |   |   |   |
| 48 | CVT88121344 | 4416492 | C088817 | CLT-112 | DISC | 3779 | 113.55 | 2026-09-12 10:31 | Charged twice | CVT88120881 | 2026-09-12 08:00 |   |   |   |
| 49 | CVT88121345 | 4416493 | C023987 | BHM-095 | AMEX | 7335 | 164.17 | 2026-09-12 10:31 | Charged twice | CVT88120825 | 2026-09-12 08:00 |   |   |   |
| 50 | CVT88121353 | 4416521 | C022394 | SAT-014 | MC | 4594 | 204.96 | 2026-09-12 10:31 | Charged twice | CVT88120849 | 2026-09-12 08:00 |   |   |   |
| 51 | CVT88121358 | 4416527 | C036186 | ABQ-061 | MC | 0727 | 203.93 | 2026-09-12 10:31 | Charged twice | CVT88121016 | 2026-09-12 08:00 |   |   |   |
| 52 | CVT88121364 | 4416533 | C098613 | DFW-040 | VISA | 8779 | 1029.92 | 2026-09-12 10:31 | Charged twice | CVT88120831 | 2026-09-12 08:00 |   |   |   |
| 53 | CVT88121371 | 4416536 | C039270 | HOU-031 | VISA | 8106 | 51.76 | 2026-09-12 10:31 | Charged twice | CVT88121001 | 2026-09-12 08:00 |   |   |   |
| 54 | CVT88121380 | 4416542 | C041939 | HOU-031 | AMEX | 7931 | 162.26 | 2026-09-12 10:31 | Charged twice | CVT88120818 | 2026-09-12 08:00 |   |   |   |

… (19 more rows in the original file)

**Sheet: Orders to mark paid**

| Web Operations: orders already paid through the exercise |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| At 12:00 noon Central on 12 September both sites charged the same counter pick-up orders. On these orders DFW2 got there first and the gateway turned the proper charge away as a duplicate (code 94). |   |   |   |   |   |   |   |   |   |   |   |   |
| PartsCounter therefore believes they are unpaid. Record the payment below against the order, release it for pick-up, and make sure nobody retries the card. Order 4416094 went the same way, was retried on Monday, and the customer has now paid twice; it is on the Treasury list. |   |   |   |   |   |   |   |   |   |   |   |   |
| The order status today is not in the files supplied. Look it up before changing anything. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Customer | Branch | Type | Amount USD | Payment to record | Taken (Central) | Card | Last 4 | Proper charge turned away | Status found | Marked paid on | Initials |
| 4415864 | C077947 | JAX-104 | Will call | 91.93 | CVT88121599 | 2026-09-12 12:00 | AMEX | 9586 | CVT88121611 |   |   |   |
| 4416331 | C067068 | ATL-091 | Will call | 1905.43 | CVT88121547 | 2026-09-12 12:00 | AMEX | 3307 | CVT88121560 |   |   |   |
| 4416410 | C075058 | ATL-091 | Will call | 96.57 | CVT88121719 | 2026-09-12 12:00 | DISC | 8005 | CVT88121731 |   |   |   |
| Total |   |   | 3 | 2093.93 |   |   |   |   |   |   |   |   |

**Sheet: Customer contact**

| Customer Care: customers touched by the exercise |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One line for each order. Customer names and telephone numbers are not in the files supplied; look them up by customer number. |   |   |   |   |   |   |   |   |
| Suggested words for a double charge: "During a test of our systems on Saturday, September 12, your card was charged a second time for order (number). We are refunding the extra charge of (amount). Your order is not affected. We are sorry." For the two cancelled orders say that the card was charged … |   |   |   |   |   |   |   |   |
| Send any new refund request on these orders to Treasury rather than issuing it, so that nobody is refunded twice. |   |   |   |   |   |   |   |   |
| Order | Customer | Branch | Amount USD | What happened | What to do | Card last 4 | Contacted on | Initials |
| 4415864 | C077947 | JAX-104 | 91.93 | Paid once, but PartsCounter may show it unpaid | Order is paid. Do not take another payment. Ring when Web Operations has released it | 9586 |   |   |
| 4416094 | C086361 | ABQ-061 | 143.01 | Charged twice | Tell the customer a refund is coming | 1319 |   |   |
| 4416112 | C076403 | CRP-018 | 116.58 | Charged twice | Tell the customer a refund is coming | 8192 |   |   |
| 4416114 | C037242 | LIT-072 | 71.98 | Charged twice | Tell the customer a refund is coming | 6628 |   |   |
| 4416117 | C089685 | CRP-018 | 216.17 | Charged twice, refunded 14 Sep | Already refunded. Apologize; no money owed | 1446 |   |   |
| 4416124 | C055724 | DEN-058 | 154.44 | Charged twice | Tell the customer a refund is coming | 4653 |   |   |
| 4416127 | C098086 | SLC-060 | 285.88 | Charged twice | Tell the customer a refund is coming | 3477 |   |   |
| 4416131 | C026849 | AMA-036 | 174.74 | Charged twice | Tell the customer a refund is coming | 3165 |   |   |
| 4416145 | C089342 | CLT-112 | 141.9 | Charged twice | Tell the customer a refund is coming | 9076 |   |   |
| 4416146 | C075367 | CLT-112 | 102.03 | Charged twice | Tell the customer a refund is coming | 2154 |   |   |
| 4416151 | C074017 | LIT-072 | 1124.61 | Charged twice | Tell the customer a refund is coming | 4626 |   |   |
| 4416159 | C060584 | BHM-095 | 1764.3 | Charged twice, refunded 12 Sep | Already refunded. Apologize; no money owed | 6588 |   |   |
| 4416160 | C046591 | AMA-036 | 115.7 | Charged twice | Tell the customer a refund is coming | 1456 |   |   |
| 4416163 | C093061 | HOU-031 | 289.48 | Charged twice, refunded 14 Sep | Already refunded. Apologize; no money owed | 1504 |   |   |
| 4416167 | C074348 | LRD-022 | 178.46 | Charged twice | Tell the customer a refund is coming | 0744 |   |   |
| 4416178 | C076309 | CLT-112 | 344.09 | Charged twice | Tell the customer a refund is coming | 3109 |   |   |
| 4416181 | C095883 | DEN-058 | 169.95 | Correctly charged once; a second attempt was declined for lack of funds | No money taken. Answer if the customer asks about a declined charge | 4945 |   |   |
| 4416190 | C090460 | ELP-027 | 571.91 | Charged twice | Tell the customer a refund is coming | 4593 |   |   |
| 4416212 | C075132 | ELP-027 | 247.66 | Charged twice | Tell the customer a refund is coming | 6228 |   |   |
| 4416221 | C024185 | TUS-066 | 1540.23 | Charged twice | Tell the customer a refund is coming | 6708 |   |   |
| 4416224 | C045817 | MFE-024 | 18.4 | Charged twice | Tell the customer a refund is coming | 3776 |   |   |
| 4416235 | C034493 | CLT-112 | 273.07 | Charged twice | Tell the customer a refund is coming | 0435 |   |   |
| 4416238 | C068518 | MFE-024 | 53.13 | Charged twice | Tell the customer a refund is coming | 9225 |   |   |
| 4416248 | C090650 | AMA-036 | 357.23 | Charged twice | Tell the customer a refund is coming | 8748 |   |   |
| 4416268 | C090566 | CLT-112 | 556.17 | Charged twice | Tell the customer a refund is coming | 0905 |   |   |
| 4416277 | C030731 | HOU-031 | 135.9 | Charged twice | Tell the customer a refund is coming | 5830 |   |   |
| 4416280 | C068598 | ATL-091 | 182.97 | On payment hold; the exercise tried the card again and was declined | No money taken. Handle the hold as usual | 7551 |   |   |
| 4416282 | C051824 | ATL-091 | 479.8 | Charged twice | Tell the customer a refund is coming | 3629 |   |   |
| 4416283 | C090095 | DFW-040 | 1530.26 | Charged twice, refunded 13 Sep | Already refunded. Apologize; no money owed | 8174 |   |   |
| 4416288 | C096655 | BHM-095 | 108.31 | Charged twice | Tell the customer a refund is coming | 4852 |   |   |
| 4416294 | C026365 | LRD-022 | 631.93 | Charged on 12 September although the order was cancelled | Tell the customer a refund is coming | 1397 |   |   |
| 4416303 | C093466 | AMA-036 | 75.18 | Charged twice | Tell the customer a refund is coming | 9822 |   |   |
| 4416311 | C086049 | CRP-018 | 70.8 | Charged twice | Tell the customer a refund is coming | 6610 |   |   |
| 4416324 | C062274 | NSH-083 | 367.18 | Charged twice | Tell the customer a refund is coming | 8232 |   |   |
| 4416327 | C058337 | LIT-072 | 417.02 | On payment hold; the exercise tried the card again and was declined | No money taken. Handle the hold as usual | 9194 |   |   |
| 4416331 | C067068 | ATL-091 | 1905.43 | Paid once, but PartsCounter may show it unpaid | Order is paid. Do not take another payment. Ring when Web Operations has released it | 3307 |   |   |
| 4416332 | C033028 | CLT-112 | 320.68 | Correctly charged once; a second attempt was declined for lack of funds | No money taken. Answer if the customer asks about a declined charge | 4255 |   |   |
| 4416336 | C068159 | BHM-095 | 380.24 | On payment hold; the exercise tried the card again and was declined | No money taken. Handle the hold as usual | 6168 |   |   |
| 4416349 | C083127 | LRD-022 | 146.59 | Charged twice | Tell the customer a refund is coming | 6879 |   |   |
| 4416352 | C085291 | MFE-024 | 345.28 | Charged twice | Tell the customer a refund is coming | 4894 |   |   |
| 4416363 | C068239 | JAX-104 | 376.3 | Charged twice | Tell the customer a refund is coming | 0104 |   |   |
| 4416365 | C086246 | MFE-024 | 1017.74 | Charged twice | Tell the customer a refund is coming | 3392 |   |   |
| 4416367 | C080395 | BHM-095 | 99.77 | Charged twice | Tell the customer a refund is coming | 0607 |   |   |
| 4416383 | C083246 | CRP-018 | 47.27 | Charged twice | Tell the customer a refund is coming | 2115 |   |   |
| 4416385 | C031208 | ELP-027 | 285.91 | Charged twice | Tell the customer a refund is coming | 9471 |   |   |
| 4416392 | C079778 | SAT-014 | 549.27 | Charged twice | Tell the customer a refund is coming | 8721 |   |   |
| 4416394 | C080066 | ABQ-061 | 201.72 | Charged twice | Tell the customer a refund is coming | 9050 |   |   |
| 4416398 | C072096 | SAT-014 | 197.52 | Charged twice | Tell the customer a refund is coming | 5951 |   |   |
| 4416402 | C044867 | AMA-036 | 440.94 | Charged twice | Tell the customer a refund is coming | 8160 |   |   |
| 4416403 | C073217 | JAX-104 | 565.71 | Charged twice, refunded 14 Sep | Already refunded. Apologize; no money owed | 6577 |   |   |
| 4416404 | C060712 | DFW-040 | 1020.35 | Charged twice, refunded 13 Sep | Already refunded. Apologize; no money owed | 3866 |   |   |
| 4416407 | C052386 | SAT-014 | 96.45 | Charged twice | Tell the customer a refund is coming | 7789 |   |   |
| 4416410 | C075058 | ATL-091 | 96.57 | Paid once, but PartsCounter may show it unpaid | Order is paid. Do not take another payment. Ring when Web Operations has released it | 8005 |   |   |
| 4416415 | C020505 | CLT-112 | 366.52 | Charged on 12 September although the order was cancelled | Tell the customer a refund is coming | 9071 |   |   |
| 4416438 | C053704 | BHM-095 | 113.27 | Charged twice | Tell the customer a refund is coming | 2407 |   |   |

… (20 more rows in the original file)

**Sheet: Figures**

| Figures used in the report |   |   |   |   |
|---|---|---|---|---|
| Calculated from the other sheets or read from the source named. Change a source cell and the figure follows. |   |   |   |   |
| Ref | Figure | Value | Unit | Source |
| R1 | Scorecard recovery time, restore start to health page | 3:24:05 | h:mm:ss | R1 timeline |
| R1 | Declared loss to first card order | 4:38:09 | h:mm:ss | R1 timeline |
| R1 | Dump fetched before the clock started | 0:36:02 | h:mm:ss | R1 timeline |
| R1 | Formal recovery time, at least | 5:14:11 | h:mm:ss | R1 timeline |
| R1 | Estimated time, standing copy route | 1.9333 | hours | R1 timeline, estimate |
| R1 | Estimated time, dump route, conditions of 12 September | 5.1741 | hours | R1 timeline, estimate |
| R1 | Estimated time, dump route, late on a weekday | 12.8674 | hours | R1 timeline, estimate |
| R1 | Dump route before any roll-forward | 4.0667 | hours | R1 timeline, estimate |
| R2 | Orders missing from the copy | 33 | orders | R2 orders |
| R2 | of which in the gap / at the end | 23 / 10 | orders | R2 orders |
| R2 | Value of the missing orders | 15107.6 | USD | R2 orders |
| R2 | Orders present but out of date | 311 | orders | R2 orders |
| R2 | Orders affected in all | 344 | orders | R2 orders |
| R2 | Card payments missing from the copy | 52 | payments | R2 orders |
| R2 | Value of those card payments | 18955.1 | USD | R2 orders |
| R2 | Cancellations missing from the copy | 3 | orders | R2 orders |
| R2 | Gap: from last change in the dump to first file replayed | 1:06:34 | h:mm:ss | Backup log (heartbeat 05:56:27), Binlog files (7107 opened 07:03:01) |
| R2 | Tail: last file closed to declared loss | 0:11:59 | h:mm:ss | Binlog files (7121 closed 10:48:01) |
| R2 | Order data lost in all, minutes | 78.55 | minutes | Sum of the two |
| R2 | Roll-forward errors ignored by --force | 10 | errors | Session log 13:44:40 |
| R2 | Missing orders that were changed again after 07:03 (each would give one error) | 10 | orders | R2 orders. Matches the 10 errors |
| R2 | Orders that could vanish unnoticed under the 0.01 % row count check | 439 | orders | Scorecard, Row counts |
| R2 | Prices one day out of date on the copy | 1021408 | prices | Session log 13:47:30, rows not in feed batch 20260912 |
| R2 | as a share of the price list | 0.7954 | share | Session log |
| R2 | Files skipped on 12 September | 5 | files | R2 start points |
| R2 | Hours that would be skipped on 10 October if unchanged | 8.25 | hours | R2 start points |
| R2 | Loss if SAT1 fails just before an upload, typical | 16 | minutes | Binlog files |
| R2 | Loss if SAT1 fails just before an upload, worst seen | 63.7167 | minutes | Binlog files (8 September) |
| R3 | Age of newest media in the bucket | 53.141 | days | R3 media |
| R3 | Media files not in the bucket | 34264 | files | R3 media |
| R3 | size | 20.1307 | GB | R3 media |
| R3 | Fetching the whole library from the bucket | 12.1205 | hours | R3 media |
| R4 | Dumps that can be rolled forward | 8 | of 15 | R4 window |
| R4 | First binary log in the bucket opened (UTC) | 2026-09-04 23:48 |   | Binlog files |
| R5 | Services needed from SAT1 | 7 | services | R5 dependencies |
| R6 | Card transactions sent from DFW2 | 90 | transactions | R6 DFW2 charges |
| R6 | approved | 71 | transactions | R6 DFW2 charges |
| R6 | approved, value | 24805.2 | USD | R6 DFW2 charges |
| R6 | Customer charges (approved, less the test order) | 70 | charges | R6 DFW2 charges |
| R6 | value | 24786.8 | USD | R6 DFW2 charges |
| R6 | Customers charged twice | 65 | orders | R6 DFW2 charges |
| R6 | Charged after cancelling | 2 | orders | R6 DFW2 charges |
| R6 | Refunds still to make | 60 | refunds | Treasury refunds |
| R6 | value | 16887.1 | USD | Treasury refunds |
| R6 | Already refunded by 14 September | 7 | refunds | Treasury refunds |
| R6 | value | 5805.77 | USD | Treasury refunds |
| R6 | Orders whose only payment is the exercise charge | 3 | orders | Orders to mark paid |
| R6 | value | 2093.93 | USD | Orders to mark paid |
| R6 | Check: refund + refunded + keep + test = approved value | Agrees |   |   |

**Sheet: R1 timeline**

| R1: recovery time |   |   |   |   |
|---|---|---|---|---|
| Clock times are from exercise\_session\_2026-09-12.log, UTC. Plan 3.1: the clock starts when the loss is declared and runs without pause until a customer on the public internet can place an order paid by card. |   |   |   |   |
| Event | Start (UTC) | End (UTC) | Duration | Note |
| Dump fetched before the exercise | 2026-09-12 09:21 | 2026-09-12 09:57 | 0:36:02 | Done 1 h 2 min before the clock started. A real loss gives no such head start, so it is added |
| Loss declared; call-out | 2026-09-12 11:00 | 2026-09-12 11:22 | 0:22:40 | R1 clock starts at 11:00:00 |
| Log-on and checks until the restore script starts | 2026-09-12 11:22 | 2026-09-12 11:41 | 0:18:27 | Scorecard clock starts here, 41 minutes late |
| Key and decryption | 2026-09-12 11:41 | 2026-09-12 11:47 | 0:05:55 |   |
| Import | 2026-09-12 11:47 | 2026-09-12 13:19 | 1:32:24 | 94.3 GiB |
| Roll-forward, 15 files | 2026-09-12 13:20 | 2026-09-12 13:44 | 0:24:00 | Started five files too late |
| Database checks | 2026-09-12 13:44 | 2026-09-12 13:49 | 0:05:28 |   |
| Images and settings | 2026-09-12 13:49 | 2026-09-12 14:04 | 0:14:40 |   |
| Media copied from satnas01 | 2026-09-12 14:05 | 2026-09-12 14:26 | 0:20:43 | From SAT1, which was supposed to be lost |
| Search index rebuilt | 2026-09-12 14:26 | 2026-09-12 15:01 | 0:35:10 | 35 min 10 s |
| Site started, health page answers | 2026-09-12 15:02 | 2026-09-12 15:05 | 0:03:07 | Scorecard stops here, but checkout failed at 15:07 and 15:24 |
| Gateway rule added, session setting corrected, first card order | 2026-09-12 15:05 | 2026-09-12 15:38 | 0:32:57 | Order 4416604. Placed from 10.60.1.77, inside DFW2. Public DNS was never moved |
| As scored (restore start to health page) |   |   | 3:24:05 | Scorecard: 3 h 24 min |
| Declared loss to first card order |   |   | 4:38:09 | Already over 4 hours |
| Formal figure: the above plus the dump fetched beforehand |   |   | 5:14:11 | At least. The DNS change (up to 60 min at the present TTL of 3600) is on top and was not tested |
| Target |   |   | 4:00:00 |   |
| What each route would take from now on (minutes, estimates) |   |   |   |   |
| Step | Standing copy (3A) | Dump, as on 12 Sep (3B) | Dump, late weekday | Basis |
| Declare and call-out | 23 | 23 | 23 | Measured, 22 min 40 s |
| Access without SAT1 | 12 | 12 | 12 | Estimate |
| Fetch dump | 0 | 36 | 36 | Measured, 36 min 2 s |
| Key, decrypt, import | 0 | 99 | 99 | Measured, 98 min 19 s |
| Roll-forward | 0 | 66.4475 | 528.046 | Volume from the correct start point divided by the rate measured on 12 Sep. The rate at larger volumes has not been measured |
| Take the standing copy into use | 7 | 0 | 0 | Estimate |
| Database checks, both routes | 8 | 8 | 8 | Measured 5 min 28 s, plus order number step |
| Settings and images | 10 | 10 | 10 | Estimate. Images already on the servers |
| Search index | 36 | 36 | 36 | Measured, 35 min 10 s |
| Start and health page | 5 | 5 | 5 | Measured, 3 min 7 s |
| DNS change and TTL of 300 | 10 | 10 | 10 | Estimate, after action 9 |
| First order from outside | 5 | 5 | 5 | Estimate |
| Total, minutes | 116 | 310.447 | 772.046 |   |
| Total, hours | 1.9333 | 5.1741 | 12.8674 | Target 4.0 |
| Total without any roll-forward, hours |   | 4.0667 | 4.0667 | The dump route is over 4 hours before the first change is replayed |

**Sheet: R2 orders**

| R2: orders missing or out of date on the recovered copy |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Comparison of production at the declared time with the copy restored on dfwdb01 (order\_comparison\_EX-2026-03.xlsx). Range: orders created from 10 September 05:00 UTC; earlier orders were identical by checksum. |   |   |   |   |   |   |   |   |   |   |   |
| These orders were lost on the DFW2 copy only, which has been deleted. Production holds all of them correctly. There is nothing to re-enter. |   |   |   |   |   |   |   |   |   |   |   |
| Order | Finding | Lost where | Created (UTC) | Last change in production (UTC) | Customer | Pay type | Total USD | Status in production | Status on the copy | Card charge missing from the copy | Tracking number missing |
| 4416498 | Missing | Gap | 2026-09-12 06:01 | 2026-09-12 06:25 | C034771 | ACCOUNT | 681.25 | released |   |   |   |
| 4416499 | Missing | Gap | 2026-09-12 06:01 | 2026-09-12 06:06 | C055166 | ACCOUNT | 2117.41 | released |   |   |   |
| 4416500 | Missing | Gap | 2026-09-12 06:03 | 2026-09-12 06:08 | C073272 | ACCOUNT | 99 | released |   |   |   |
| 4416501 | Missing | Gap | 2026-09-12 06:09 | 2026-09-12 06:57 | C056066 | ACCOUNT | 110.12 | released |   |   |   |
| 4416502 | Missing | Gap | 2026-09-12 06:12 | 2026-09-12 06:30 | C054172 | ACCOUNT | 136.31 | released |   |   |   |
| 4416503 | Missing | Gap | 2026-09-12 06:18 | 2026-09-12 06:43 | C049178 | ACCOUNT | 66.71 | released |   |   |   |
| 4416504 | Missing | Gap | 2026-09-12 06:20 | 2026-09-12 07:05 | C059669 | CARD | 181.57 | released |   |   |   |
| 4416505 | Missing | Gap | 2026-09-12 06:21 | 2026-09-12 06:57 | C040651 | ACCOUNT | 186.13 | released |   |   |   |
| 4416506 | Missing | Gap | 2026-09-12 06:24 | 2026-09-12 06:45 | C045976 | ACCOUNT | 144.5 | released |   |   |   |
| 4416507 | Missing | Gap | 2026-09-12 06:28 | 2026-09-12 07:06 | C083547 | CARD | 250.51 | released |   |   |   |
| 4416508 | Missing | Gap | 2026-09-12 06:30 | 2026-09-12 06:35 | C043805 | CARD | 100.16 | released |   |   |   |
| 4416509 | Missing | Gap | 2026-09-12 06:33 | 2026-09-12 06:43 | C081191 | ACCOUNT | 162.38 | released |   |   |   |
| 4416510 | Missing | Gap | 2026-09-12 06:34 | 2026-09-12 07:20 | C021316 | ACCOUNT | 131.63 | released |   |   |   |
| 4416511 | Missing | Gap | 2026-09-12 06:36 | 2026-09-12 06:46 | C096404 | ACCOUNT | 265.7 | released |   |   |   |
| 4416512 | Missing | Gap | 2026-09-12 06:38 | 2026-09-12 06:46 | C078465 | ACCOUNT | 71.88 | released |   |   |   |
| 4416513 | Missing | Gap | 2026-09-12 06:38 | 2026-09-12 06:59 | C057011 | ACCOUNT | 2711.84 | released |   |   |   |
| 4416514 | Missing | Gap | 2026-09-12 06:41 | 2026-09-12 07:03 | C097612 | CARD | 203.24 | released |   |   |   |
| 4416515 | Missing | Gap | 2026-09-12 06:45 | 2026-09-12 07:29 | C069409 | ACCOUNT | 266.89 | released |   |   |   |
| 4416516 | Missing | Gap | 2026-09-12 06:47 | 2026-09-12 07:05 | C043557 | CARD | 288.71 | released |   |   |   |
| 4416517 | Missing | Gap | 2026-09-12 06:48 | 2026-09-12 07:27 | C060989 | ACCOUNT | 62.5 | released |   |   |   |
| 4416518 | Missing | Gap | 2026-09-12 06:49 | 2026-09-12 07:35 | C030285 | ACCOUNT | 742.87 | released |   |   |   |
| 4416519 | Missing | Gap | 2026-09-12 06:50 | 2026-09-12 07:29 | C034923 | ACCOUNT | 231.43 | released |   |   |   |
| 4416520 | Missing | Gap | 2026-09-12 07:01 | 2026-09-12 07:16 | C077664 | ACCOUNT | 668.69 | released |   |   |   |
| 4416604 | Missing | Tail | 2026-09-12 10:48 | 2026-09-12 10:54 | C088898 | CARD | 1184.62 | released |   |   |   |
| 4416605 | Missing | Tail | 2026-09-12 10:53 | 2026-09-12 10:53 | C042094 | ACCOUNT | 426 | placed |   |   |   |
| 4416606 | Missing | Tail | 2026-09-12 10:54 | 2026-09-12 10:54 | C084434 | ACCOUNT | 183.18 | placed |   |   |   |
| 4416607 | Missing | Tail | 2026-09-12 10:54 | 2026-09-12 10:54 | C035020 | ACCOUNT | 808.97 | placed |   |   |   |
| 4416608 | Missing | Tail | 2026-09-12 10:54 | 2026-09-12 10:54 | C064099 | ACCOUNT | 130.38 | placed |   |   |   |
| 4416609 | Missing | Tail | 2026-09-12 10:55 | 2026-09-12 10:55 | C036091 | ACCOUNT | 1079.1 | placed |   |   |   |
| 4416610 | Missing | Tail | 2026-09-12 10:55 | 2026-09-12 10:55 | C026500 | CARD | 512.51 | placed |   |   |   |
| 4416611 | Missing | Tail | 2026-09-12 10:56 | 2026-09-12 10:56 | C094428 | ACCOUNT | 565.15 | placed |   |   |   |
| 4416612 | Missing | Tail | 2026-09-12 10:57 | 2026-09-12 10:57 | C086661 | ACCOUNT | 175.25 | placed |   |   |   |
| 4416613 | Missing | Tail | 2026-09-12 10:57 | 2026-09-12 10:57 | C022444 | ACCOUNT | 160.98 | placed |   |   |   |
| 4415553 | Out of date | Gap | 2026-09-11 16:30 | 2026-09-12 06:11 | C051053 | CARD | 96.16 | shipped | shipped |   | Yes |
| 4415557 | Out of date | Gap | 2026-09-11 16:33 | 2026-09-12 06:37 | C083811 | ACCOUNT | 207.96 | shipped | shipped |   | Yes |
| 4415558 | Out of date | Gap | 2026-09-11 16:34 | 2026-09-12 06:52 | C054607 | ACCOUNT | 1561.46 | shipped | shipped |   | Yes |
| 4415561 | Out of date | Gap | 2026-09-11 16:35 | 2026-09-12 06:54 | C036117 | ACCOUNT | 466.4 | shipped | shipped |   | Yes |
| 4415563 | Out of date | Gap | 2026-09-11 16:36 | 2026-09-12 06:08 | C084948 | ACCOUNT | 164.51 | shipped | shipped |   | Yes |
| 4415565 | Out of date | Gap | 2026-09-11 16:37 | 2026-09-12 05:59 | C033627 | ACCOUNT | 533.34 | shipped | shipped |   | Yes |
| 4415585 | Out of date | Gap | 2026-09-11 16:48 | 2026-09-12 06:34 | C030624 | ACCOUNT | 117.63 | shipped | shipped |   | Yes |
| 4415590 | Out of date | Gap | 2026-09-11 16:51 | 2026-09-12 06:17 | C059748 | ACCOUNT | 510.93 | shipped | shipped |   | Yes |
| 4415598 | Out of date | Gap | 2026-09-11 16:54 | 2026-09-12 06:31 | C088188 | ACCOUNT | 167.03 | shipped | shipped |   | Yes |
| 4415622 | Out of date | Gap | 2026-09-11 17:12 | 2026-09-12 06:48 | C057194 | ACCOUNT | 116.63 | shipped | shipped |   | Yes |
| 4415623 | Out of date | Gap | 2026-09-11 17:12 | 2026-09-12 06:40 | C025679 | ACCOUNT | 112.12 | shipped | shipped |   | Yes |
| 4415633 | Out of date | Gap | 2026-09-11 17:17 | 2026-09-12 06:23 | C079625 | ACCOUNT | 58.31 | shipped | shipped |   | Yes |
| 4415646 | Out of date | Gap | 2026-09-11 17:20 | 2026-09-12 07:01 | C045094 | ACCOUNT | 195.25 | shipped | shipped |   | Yes |
| 4415655 | Out of date | Gap | 2026-09-11 17:23 | 2026-09-12 06:28 | C094962 | ACCOUNT | 633.24 | shipped | shipped |   | Yes |
| 4415656 | Out of date | Gap | 2026-09-11 17:23 | 2026-09-12 06:17 | C080705 | ACCOUNT | 159.73 | shipped | shipped |   | Yes |
| 4415664 | Out of date | Gap | 2026-09-11 17:27 | 2026-09-12 06:50 | C078646 | CARD | 225 | shipped | shipped |   | Yes |
| 4415702 | Out of date | Gap | 2026-09-11 17:42 | 2026-09-12 06:28 | C026930 | CARD | 480.04 | shipped | shipped |   | Yes |
| 4415720 | Out of date | Gap | 2026-09-11 17:53 | 2026-09-12 06:13 | C065024 | CARD | 121.76 | shipped | shipped |   | Yes |
| 4415729 | Out of date | Gap | 2026-09-11 17:57 | 2026-09-12 06:16 | C030436 | CARD | 31.73 | shipped | shipped |   | Yes |
| 4415731 | Out of date | Gap | 2026-09-11 17:59 | 2026-09-12 06:43 | C057089 | ACCOUNT | 279.83 | shipped | shipped |   | Yes |
| 4415733 | Out of date | Gap | 2026-09-11 18:00 | 2026-09-12 06:10 | C054298 | ACCOUNT | 242.43 | shipped | shipped |   | Yes |
| 4415735 | Out of date | Gap | 2026-09-11 18:01 | 2026-09-12 06:38 | C068035 | ACCOUNT | 190.79 | shipped | shipped |   | Yes |
| 4415737 | Out of date | Gap | 2026-09-11 18:02 | 2026-09-12 06:02 | C097665 | ACCOUNT | 485.9 | shipped | shipped |   | Yes |

… (288 more rows in the original file)

**Sheet: R2 start points**

| R2: where the roll-forward should start |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The dump is taken on satdb02, but the bucket holds satdb01's binary logs. The dump header gives satdb02's own file number. Both servers name their files binlog.nnnnnn, so the wrong number looks right. |   |   |   |   |   |   |   |
| satdb02 closes one extra file each night (--flush-logs), so the difference grows by one file, 15 minutes, every day. The fault dates from 18 May 2026, when the dump moved to satdb02 (CHG-43310). |   |   |   |   |   |   |   |
| Columns B and C are the correct start point for each dump now in the bucket. Use them with partsdb\_restore.sh --start. They are repeated in the runbook, appendix B. |   |   |   |   |   |   |   |
| Dump | Correct file (satdb01) | Correct position | File in dump header (satdb02) | Position in header | Files out | Effect on a restore | Value for --start |
| 20260829T0600Z | binlog.005758 | 56838419 | binlog.005749 | 157 | -9 | Starts 9 file(s) early, changes applied twice | binlog.005758:56838419 |
| 20260830T0600Z | binlog.005854 | 49615155 | binlog.005846 | 157 | -8 | Starts 8 file(s) early, changes applied twice | binlog.005854:49615155 |
| 20260831T0600Z | binlog.005950 | 62005802 | binlog.005943 | 157 | -7 | Starts 7 file(s) early, changes applied twice | binlog.005950:62005802 |
| 20260901T0600Z | binlog.006046 | 69038166 | binlog.006040 | 157 | -6 | Starts 6 file(s) early, changes applied twice | binlog.006046:69038166 |
| 20260902T0600Z | binlog.006142 | 75334776 | binlog.006137 | 157 | -5 | Starts 5 file(s) early, changes applied twice | binlog.006142:75334776 |
| 20260903T0600Z | binlog.006238 | 63530264 | binlog.006234 | 157 | -4 | Starts 4 file(s) early, changes applied twice | binlog.006238:63530264 |
| 20260904T0600Z | binlog.006334 | 53648241 | binlog.006331 | 157 | -3 | Starts 3 file(s) early, changes applied twice | binlog.006334:53648241 |
| 20260905T0600Z | binlog.006430 | 47434704 | binlog.006428 | 157 | -2 | Starts 2 file(s) early, changes applied twice | binlog.006430:47434704 |
| 20260906T0600Z | binlog.006526 | 60955767 | binlog.006525 | 157 | -1 | Starts 1 file(s) early, changes applied twice | binlog.006526:60955767 |
| 20260907T0600Z | binlog.006622 | 45173688 | binlog.006622 | 157 | 0 | Right file, wrong position, changes applied twice | binlog.006622:45173688 |
| 20260908T0600Z | binlog.006718 | 45497499 | binlog.006719 | 157 | 1 | Skips up to 1 file(s), about 15 minutes of changes lost | binlog.006718:45497499 |
| 20260909T0600Z | binlog.006814 | 69696321 | binlog.006816 | 157 | 2 | Skips up to 2 file(s), about 30 minutes of changes lost | binlog.006814:69696321 |
| 20260910T0600Z | binlog.006910 | 46703457 | binlog.006913 | 157 | 3 | Skips up to 3 file(s), about 45 minutes of changes lost | binlog.006910:46703457 |
| 20260911T0600Z | binlog.007006 | 57329371 | binlog.007010 | 157 | 4 | Skips up to 4 file(s), about 60 minutes of changes lost | binlog.007006:57329371 |
| 20260912T0600Z | binlog.007102 | 48211907 | binlog.007107 | 157 | 5 | Skips up to 5 file(s), about 75 minutes of changes lost | binlog.007102:48211907 |
| Forecast for 10 Oct |   |   |   |   | 33 | If nothing were changed |   |
| Hours skipped |   |   |   |   | 8.25 |   |   |

**Sheet: Binlog files**

| Binary log files in the bucket |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From backup\_catalog\_2026-09-12.csv. No number is missing between the first and the last. "Loss if SAT1 failed" is the age of the newest uploaded change the moment before this file arrived: with a 15-minute cycle it is never below 15 minutes. |   |   |   |   |   |   |
| File | Opened (UTC) | Closed (UTC) | Uploaded (UTC) | Bytes | Upload delay, min | Loss if SAT1 failed, min |
| binlog.006406 | 2026-09-04 23:48 | 2026-09-05 00:03 | 2026-09-05 00:04 | 83609095 | 1.1333 |   |
| binlog.006407 | 2026-09-05 00:03 | 2026-09-05 00:18 | 2026-09-05 00:19 | 71345714 | 1.0167 | 16.0167 |
| binlog.006408 | 2026-09-05 00:18 | 2026-09-05 00:33 | 2026-09-05 00:34 | 64349719 | 1.0167 | 16.0167 |
| binlog.006409 | 2026-09-05 00:33 | 2026-09-05 00:48 | 2026-09-05 00:48 | 60881392 | 0.9167 | 15.9333 |
| binlog.006410 | 2026-09-05 00:48 | 2026-09-05 01:03 | 2026-09-05 01:03 | 64132610 | 0.8833 | 15.8833 |
| binlog.006411 | 2026-09-05 01:03 | 2026-09-05 01:18 | 2026-09-05 01:19 | 63692987 | 1.0667 | 16.05 |
| binlog.006412 | 2026-09-05 01:18 | 2026-09-05 01:33 | 2026-09-05 01:34 | 64566449 | 1.1333 | 16.1333 |
| binlog.006413 | 2026-09-05 01:33 | 2026-09-05 01:48 | 2026-09-05 01:49 | 58965591 | 1.05 | 16.05 |
| binlog.006414 | 2026-09-05 01:48 | 2026-09-05 02:03 | 2026-09-05 02:03 | 54705881 | 0.9333 | 15.9333 |
| binlog.006415 | 2026-09-05 02:03 | 2026-09-05 02:18 | 2026-09-05 02:19 | 47221273 | 1.1 | 16.1 |
| binlog.006416 | 2026-09-05 02:18 | 2026-09-05 02:33 | 2026-09-05 02:34 | 47558894 | 0.9833 | 15.9833 |
| binlog.006417 | 2026-09-05 02:33 | 2026-09-05 02:48 | 2026-09-05 02:49 | 54923275 | 1.0667 | 16.0667 |
| binlog.006418 | 2026-09-05 02:48 | 2026-09-05 03:03 | 2026-09-05 03:04 | 48248248 | 1.0833 | 16.0833 |
| binlog.006419 | 2026-09-05 03:03 | 2026-09-05 03:18 | 2026-09-05 03:18 | 41720290 | 0.8167 | 15.8333 |
| binlog.006420 | 2026-09-05 03:18 | 2026-09-05 03:33 | 2026-09-05 03:33 | 40080328 | 0.9667 | 15.95 |
| binlog.006421 | 2026-09-05 03:33 | 2026-09-05 03:48 | 2026-09-05 03:48 | 41679379 | 0.8167 | 15.8167 |
| binlog.006422 | 2026-09-05 03:48 | 2026-09-05 04:03 | 2026-09-05 04:03 | 46207946 | 0.7333 | 15.7333 |
| binlog.006423 | 2026-09-05 04:03 | 2026-09-05 04:18 | 2026-09-05 04:19 | 37112114 | 1.0333 | 16.0333 |
| binlog.006424 | 2026-09-05 04:18 | 2026-09-05 04:33 | 2026-09-05 04:33 | 35873071 | 0.7667 | 15.7833 |
| binlog.006425 | 2026-09-05 04:33 | 2026-09-05 04:48 | 2026-09-05 04:48 | 37256166 | 0.7333 | 15.7167 |
| binlog.006426 | 2026-09-05 04:48 | 2026-09-05 05:03 | 2026-09-05 05:03 | 43237576 | 0.75 | 15.75 |
| binlog.006427 | 2026-09-05 05:03 | 2026-09-05 05:18 | 2026-09-05 05:18 | 39914284 | 0.8 | 15.8 |
| binlog.006428 | 2026-09-05 05:18 | 2026-09-05 05:33 | 2026-09-05 05:34 | 35070426 | 0.9833 | 15.9833 |
| binlog.006429 | 2026-09-05 05:33 | 2026-09-05 05:48 | 2026-09-05 05:48 | 34881692 | 0.65 | 15.6667 |
| binlog.006430 | 2026-09-05 05:48 | 2026-09-05 06:03 | 2026-09-05 06:04 | 208893767 | 1.75 | 16.7333 |
| binlog.006431 | 2026-09-05 06:03 | 2026-09-05 06:18 | 2026-09-05 06:20 | 303654215 | 2.3833 | 17.3833 |
| binlog.006432 | 2026-09-05 06:18 | 2026-09-05 06:33 | 2026-09-05 06:35 | 286058225 | 2.4833 | 17.4833 |
| binlog.006433 | 2026-09-05 06:33 | 2026-09-05 06:48 | 2026-09-05 06:49 | 158358489 | 1.5 | 16.5 |
| binlog.006434 | 2026-09-05 06:48 | 2026-09-05 07:03 | 2026-09-05 07:04 | 38725160 | 1.0333 | 16.0333 |
| binlog.006435 | 2026-09-05 07:03 | 2026-09-05 07:18 | 2026-09-05 07:18 | 33184018 | 0.9167 | 15.9167 |
| binlog.006436 | 2026-09-05 07:18 | 2026-09-05 07:33 | 2026-09-05 07:33 | 35336168 | 0.7 | 15.7 |
| binlog.006437 | 2026-09-05 07:33 | 2026-09-05 07:48 | 2026-09-05 07:48 | 33456180 | 0.8833 | 15.8833 |
| binlog.006438 | 2026-09-05 07:48 | 2026-09-05 08:03 | 2026-09-05 08:04 | 35680748 | 1.0333 | 16.0333 |
| binlog.006439 | 2026-09-05 08:03 | 2026-09-05 08:18 | 2026-09-05 08:18 | 36524524 | 0.8667 | 15.8667 |
| binlog.006440 | 2026-09-05 08:18 | 2026-09-05 08:33 | 2026-09-05 08:33 | 38150490 | 0.7833 | 15.8 |
| binlog.006441 | 2026-09-05 08:33 | 2026-09-05 08:48 | 2026-09-05 08:48 | 38611705 | 0.7667 | 15.75 |
| binlog.006442 | 2026-09-05 08:48 | 2026-09-05 09:03 | 2026-09-05 09:03 | 38106794 | 0.7333 | 15.7333 |
| binlog.006443 | 2026-09-05 09:03 | 2026-09-05 09:18 | 2026-09-05 09:19 | 35349311 | 1.0333 | 16.05 |
| binlog.006444 | 2026-09-05 09:18 | 2026-09-05 09:33 | 2026-09-05 09:33 | 38381082 | 0.8833 | 15.8833 |
| binlog.006445 | 2026-09-05 09:33 | 2026-09-05 09:48 | 2026-09-05 09:48 | 39892120 | 0.85 | 15.8333 |
| binlog.006446 | 2026-09-05 09:48 | 2026-09-05 10:03 | 2026-09-05 10:03 | 38948538 | 0.8333 | 15.8333 |
| binlog.006447 | 2026-09-05 10:03 | 2026-09-05 10:18 | 2026-09-05 10:18 | 41703806 | 0.6833 | 15.6833 |
| binlog.006448 | 2026-09-05 10:18 | 2026-09-05 10:33 | 2026-09-05 10:33 | 40980216 | 0.8 | 15.8 |
| binlog.006449 | 2026-09-05 10:33 | 2026-09-05 10:48 | 2026-09-05 10:48 | 39219690 | 0.9 | 15.9167 |
| binlog.006450 | 2026-09-05 10:48 | 2026-09-05 11:03 | 2026-09-05 11:03 | 38875278 | 0.8167 | 15.8 |
| binlog.006451 | 2026-09-05 11:03 | 2026-09-05 11:18 | 2026-09-05 11:19 | 48349598 | 1.0333 | 16.0333 |
| binlog.006452 | 2026-09-05 11:18 | 2026-09-05 11:33 | 2026-09-05 11:33 | 50328387 | 0.9667 | 15.9667 |
| binlog.006453 | 2026-09-05 11:33 | 2026-09-05 11:48 | 2026-09-05 11:48 | 51190325 | 0.8667 | 15.8667 |
| binlog.006454 | 2026-09-05 11:48 | 2026-09-05 12:03 | 2026-09-05 12:03 | 46953133 | 0.7167 | 15.7167 |
| binlog.006455 | 2026-09-05 12:03 | 2026-09-05 12:18 | 2026-09-05 12:19 | 81070465 | 1.2167 | 16.2167 |
| binlog.006456 | 2026-09-05 12:18 | 2026-09-05 12:33 | 2026-09-05 12:34 | 90164060 | 1 | 16 |
| binlog.006457 | 2026-09-05 12:33 | 2026-09-05 12:48 | 2026-09-05 12:48 | 78075094 | 0.9167 | 15.9167 |
| binlog.006458 | 2026-09-05 12:48 | 2026-09-05 13:03 | 2026-09-05 13:04 | 79878724 | 0.9833 | 15.9833 |
| binlog.006459 | 2026-09-05 13:03 | 2026-09-05 13:18 | 2026-09-05 13:19 | 77263098 | 1.05 | 16.05 |
| binlog.006460 | 2026-09-05 13:18 | 2026-09-05 13:33 | 2026-09-05 13:33 | 74179992 | 0.8833 | 15.9 |
| binlog.006461 | 2026-09-05 13:33 | 2026-09-05 13:48 | 2026-09-05 13:48 | 78090259 | 0.95 | 15.9333 |
| binlog.006462 | 2026-09-05 13:48 | 2026-09-05 14:03 | 2026-09-05 14:04 | 80500732 | 1.2833 | 16.2833 |

… (659 more rows in the original file)

**Sheet: R3 media**

| R3: media library |   |   |   |
|---|---|---|---|
| The bucket has had no new media since 21 July. /mnt/media on satdb02 is an empty folder on the system disk (the log shows /dev/mapper/vg0-root), because the share moved to satnas01 on 22 July (CHG-44871) and was not mounted again. Each night the job reported "uploaded=0 rc=0 finished OK". |   |   |   |
| Part of the library | Objects in bucket | Bytes in bucket | Newest upload (UTC) |
| media/product/ | 1184306 | 301442118220 | 2026-07-21 07:31 |
| media/product-360/ | 88212 | 71905338104 | 2026-07-21 07:34 |
| media/core-returns/ | 61977 | 24118640517 | 2026-07-21 07:36 |
| media/po-uploads/ | 143508 | 9871200346 | 2026-07-21 07:36 |
| media/static-pages/ | 9640 | 4402118663 | 2026-07-20 07:22 |
| Bucket total | 1487643 | 411739415850 | 2026-07-21 07:36 |
| On satnas01, 12 September (rsync statistics) | 1521907 | 431870114902 |   |
| Not in the bucket (net) | 34264 | 20130699052 |   |
| Age of newest media at the declared loss, days | 53.141 |   |   |
| Download rate measured for the dump, bytes/s | 9,897,627.60 |   |   |
| Fetching the whole library from the bucket, hours | 12.1205 |   |   |
| The 21-minute copy on 12 September came from satnas01 at SAT1 over the private circuit, and only topped up a March copy already on dfwweb01. |   |   |   |

**Sheet: R4 window**

| R4: which moments could be restored |   |   |   |   |
|---|---|---|---|---|
| Dumps are kept 14 days and binary logs only 7 (bucket\_lifecycle.json). Without binary logs only the moment of the dump itself can be restored. No restore to a chosen moment was attempted, and the script had no setting for it. |   |   |   |   |
| Dump (UTC) | Correct start file | First file in the bucket | Can be rolled forward? | What can be restored for that day |
| 20260829T0600Z | binlog.005758 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260830T0600Z | binlog.005854 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260831T0600Z | binlog.005950 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260901T0600Z | binlog.006046 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260902T0600Z | binlog.006142 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260903T0600Z | binlog.006238 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260904T0600Z | binlog.006334 | binlog.006406 | No | Only about 1:00 AM Central, when the dump was taken |
| 20260905T0600Z | binlog.006430 | binlog.006406 | Yes | Any moment |
| 20260906T0600Z | binlog.006526 | binlog.006406 | Yes | Any moment |
| 20260907T0600Z | binlog.006622 | binlog.006406 | Yes | Any moment |
| 20260908T0600Z | binlog.006718 | binlog.006406 | Yes | Any moment |
| 20260909T0600Z | binlog.006814 | binlog.006406 | Yes | Any moment |
| 20260910T0600Z | binlog.006910 | binlog.006406 | Yes | Any moment |
| 20260911T0600Z | binlog.007006 | binlog.006406 | Yes | Any moment |
| 20260912T0600Z | binlog.007102 | binlog.006406 | Yes | Any moment |
| Days fully covered |   |   | 8 | of 15 dumps |

**Sheet: R5 dependencies**

| R5: what the runbook needs from SAT1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Addresses from brasadatruck.com.zone; sites from plan appendix A (10.20.0.0/16 and 203.0.113.0/24 are San Antonio). |   |   |   |   |   |   |
| Service name | Points to | Address | Site | Used in runbook rev 7 | What happens if SAT1 is lost | Replacement at DFW2 (runbook rev 8) |
| jump | satbst01 | 10.20.1.5 | SAT1 | 2.1 | No way in to the DFW2 servers | Console at Carrollton; dfwmon01 as entry point |
| ldap-dr | satdc02 | 10.20.5.32 | SAT1 | 2.1 | Log-on and sudo fail. The name says DR; the server is in San Antonio | Local account dradmin on the DFW2 servers |
| secrets | satvlt01 | 10.20.5.11 | SAT1 | 2.2, 3.2, 4.3 | No key, so no backup can be decrypted. No settings file, so no site | Sealed copies in /root/dr-kit |
| registry | sathbr01 | 10.20.5.20 | SAT1 | 4.1, 4.2 | Container images cannot be pulled | Images kept on dfwweb01 and dfwweb02 |
| media-origin | satnas01 | 10.20.8.30 | SAT1 | used on the day | No media source | Hourly copy on dfwweb01 and dfwweb02 |
| ns1 and ns2 | ns1, ns2 | 203.0.113.10, .11 | SAT1 | 5.1 | Nobody can look up parts.brasadatruck.com, and the record cannot be changed. DFW2 servers lose their own names too | ns2 moved to dfwmon01 |
| wiki | satwik01 | 10.20.5.60 | SAT1 | whole runbook | The runbook itself cannot be opened | Printed copies, and a copy in /root/dr-kit |
| dms also points to SAT1. That is expected: the plan lets PartsCounter hold orders until DMS returns (BC-DMS-003). |   |   |   |   |   |   |

… (1 more sheets in the original file: R6 DFW2 charges)

## EX-2026-03\_formal\_report.docx

[Open the file](output/EX-2026-03_formal_report.docx) · Word document, 43 KB

**Brasada Truck Centers**

**PartsCounter Recovery Exercise: Formal Result**

EX-2026-03, held Saturday, September 12, 2026. Plan BC-WEB-014 version 3.2. For signature September 18, 2026.

#### Result

**PartsCounter did not pass. None of the six objectives was met, and the plan cannot be relied upon today.** The preliminary scorecard showed six passes; this report replaces it.

If San Antonio were lost tonight, staff at Carrollton could not log on by the runbook, could not open the backups, because the key is kept in San Antonio, and could not direct customers to the recovery site. The exercise did not show this because San Antonio was running and was used throughout.

|     | **Objective and target**                     | **Scorecard**     | **Formal result** | **What the evidence shows**                              |
|-----|----------------------------------------------|-------------------|-------------------|----------------------------------------------------------|
| R1  | Store open again: 4 hours                    | 3 h 24 min, Pass  | **Not met**       | At least 5 h 14 min to the first card order              |
| R2  | Order data lost: 15 minutes                  | 14 min 28 s, Pass | **Not met**       | 79 minutes lost; 344 orders missing or out of date       |
| R3  | Media: back in 24 hours, loss under 24 hours | 21 min, Pass      | **Not met**       | No new media backed up since July 21, 53 days            |
| R4  | Restore to any moment in 14 days             | 14 days, Pass     | **Not met**       | Possible for about 7 days; no such restore was tried     |
| R5  | Works with San Antonio gone                  | Yes, Pass         | **Not met**       | Seven services it needs are in San Antonio               |
| R6  | Exercise harms nothing live                  | None, Pass        | **Not met**       | 70 customer card charges, \$24,786.81, were really taken |

##### What needs attention now

- **Customers are owed \$16,887.11.** The exercise charged 67 customer orders that should not have been charged. Seven have been refunded; 60 remain. Treasury has the list in the workbook.

- **Three orders, \$2,093.93, must not be refunded or charged again.** The exercise took their only payment, and PartsCounter may show them as unpaid.

- **The backup key must be copied to Carrollton and media backup restarted.** Both can be done by Monday, September 21.

##### When the plan can be relied upon

The faults are understood and need no capital. New scripts and a new runbook are ready to install. The plan can be relied upon once the actions in section 4 are done and the repeat exercise on October 10 has shown it. With a standing copy of the database at Carrollton we estimate recovery in about 2 hours.

#### 1. Evidence for each objective

Times are Central. Every figure is traced in the evidence workbook, sheet "Figures".

##### R1. Recovery time: Not met

The plan runs the clock from the declaration, 6:00 AM, until a customer on the public internet can place a card order. The scorecard started at 6:41, when the restore script was launched, and stopped at 10:05, when a health page answered. Checkout did not work then. It failed at 10:07 because Carrollton had no outbound rule to the card gateway, and at 10:24 because of a wrong session setting. The first card order went through at 10:38, **4 h 38 min** after the declaration.

The database dump had been fetched before 5:00 AM, which no real loss would allow. That adds 36 minutes: **5 h 14 min**. The true figure is higher still. The order came from inside the Carrollton network, and the public address was never changed, which can take up to another hour to reach customers.

The method itself cannot meet 4 hours. Recovery from the dump takes about 4 hours from declaration to first order even before later changes are applied. Those add about 1 hour early on a Saturday and, by our estimate, up to 9 hours late on a weekday.

##### R2. Order data: Not met

The scorecard looked only at the newest order. The gap was in the middle. Changes made from 12:56 to 2:03 AM were never applied, and those after 5:48 AM had not been uploaded: 79 minutes in all. On the recovered copy:

- 33 orders were missing (\$15,107.57), 23 of them from the overnight gap;

- 311 orders were out of date, including 52 card payments (\$18,955.13) and 3 cancellations;

- about 1.02 million prices, 80% of the list, were a day old.

**Production lost nothing.** These faults were on the copy only, which has been deleted.

**Cause.** Since May 18 (CHG-43310) the dump has been taken on satdb02, but the change files in the bucket come from satdb01. The dump records its place in satdb02's files. Both servers use the same file names, so the restore began at the wrong file, five too late. The gap grows by 15 minutes a day and would have been over 8 hours on October 10.

**Why nobody saw it.** The restore reported ten errors, and an option added in March (--force) told it to carry on. Ten of the missing orders had been changed again later, which accounts for all ten. The row count check allows 0.01%, which is 439 orders.

Even with this corrected, uploading every 15 minutes cannot guarantee 15 minutes. The exposure just before an upload is normally 16 minutes and reached 64 on September 8.

##### R3. Media library: Not met

The library moved to new storage on July 22 (CHG-44871). The backup server was not connected to it and has copied an empty folder each night since, reporting "finished OK". The bucket lacks 34,264 files (20.1 GB), which will include core-return photographs and purchase orders that customers have uploaded. **Outside San Antonio, the only copy of those files is the one this exercise happened to leave on dfwweb01; it must not be deleted.** That 21-minute copy came from San Antonio itself, so it proves nothing about recovery. Fetching the library from the bucket would take about 12 hours, which is within target, but this has not been tried.

##### R4. Restore to a chosen moment: Not met

The bucket holds 15 nightly dumps but only 7 days of change files. For the older 7 dumps, only the moment of the dump itself (about 1:00 AM) can be restored. The script had no means to stop at a chosen moment, and none was attempted.

##### R5. Independence from San Antonio: Not met

The recovery servers are at Carrollton, but the runbook also needs seven services whose addresses are in San Antonio: the log-on gateway; the account directory (including the one named "ldap-dr"); the secrets server, which holds the backup key; the store of application images; both public name servers; the media storage; and the wiki where the runbook is kept.

##### R6. Safe testing: Not met

Runbook step 4.9 starts the scheduled jobs, one of which charges cards for orders due. The settings were still those of the live card account. The copy did not hold payments that production had already taken, so the job took them again: at 10:30 AM and, alongside production, at 12:00 noon. The gateway caught 14 repeats that arrived within seconds of production's own charge, but not the rest.

| **Customer charges taken by the exercise**                         | **Orders** | **Amount**      | **Action**            |
|--------------------------------------------------------------------|------------|-----------------|-----------------------|
| Charged twice, refund outstanding                                  | 58         | \$15,888.66     | Refund                |
| Charged although the order was cancelled                           | 2          | \$998.45        | Refund                |
| Charged twice, already refunded by Customer Care                   | 7          | \$5,805.77      | None                  |
| Only payment on the order; production's own charge was turned away | 3          | \$2,093.93      | Keep; mark order paid |
| **Total**                                                          | **70**     | **\$24,786.81** |                       |

A test order of \$18.42 on the department card is separate. Five further attempts were declined and took no money. No customer e-mail or DMS traffic was sent, so both remain untested from Carrollton. **The same fault would double-charge customers in a real recovery;** the new runbook holds the job until Treasury has compared payments with the gateway.

#### 2. What has been corrected

| **Item**            | **Change**                                                                                                                                                                                                               |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Backup script       | Records the correct starting point and checks it. Refuses to copy media unless the right storage is connected. Reports "finished WITH ERRORS" when anything fails.                                                       |
| Restore script      | Stops at the first error or missing file. Refuses a dump with the wrong starting point. Can restore to a chosen moment. Takes its key from a sealed copy at Carrollton.                                                  |
| Retention settings  | Dumps and change files both kept 21 days, so 14 days are always covered.                                                                                                                                                 |
| Runbook, revision 8 | Uses nothing in San Antonio. Payment job never started in an exercise. Carrollton is cut off from San Antonio during an exercise, which proves R5 and protects production. The clock stops at a card order from outside. |

#### 3. What has been checked, and what has not

We had no access to the servers. The findings rest on the logs, exports and settings supplied. **The scripts were run only against stand-ins for the database and storage.** In 22 test cases they behaved as intended; the old scripts, given the same data, lost orders as they did on September 12. They have not been run against MySQL or the bucket.

**The runbook has been checked on paper only.** The 2-hour estimate combines times measured on September 12 with estimates for new steps. The status today of the orders and refunds is not known to us: the gateway file ends at 5:01 PM on September 14.

#### 4. What must be done, by whom and by when

All of it uses equipment in place. Extra storage of about 270 GB at Pecanstor is a running cost. The letters in the last column show the objective served.

| **No.** | **Action**                                                                                                                                  | **Who**                        | **By**     | **For**    |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|------------|------------|
| 1       | Do not retry the card on orders 4415864, 4416331 and 4416410. Mark them paid and release them for pick-up                                   | B. Little                      | Fri Sep 18 | R6         |
| 2       | Remove the payment job from the Carrollton web servers (runbook A6), so a restart cannot charge anyone                                      | B. Little                      | Fri Sep 18 | R6         |
| 3       | Refund the 60 charges listed, \$16,887.11                                                                                                   | J. Kim                         | Mon Sep 21 | R6         |
| 4       | Contact the 67 customers wrongly charged; pass new refund requests on these orders to Treasury                                              | C. Hawkins                     | Tue Sep 22 | R6         |
| 5       | Copy the backup key and settings to Carrollton, sealed (A3). A key left there by the exercise must not be deleted until this is done        | L. Graham                      | Mon Sep 21 | R5         |
| 6       | Connect satdb02 to the new media storage (A4); keep backups 21 days (A7)                                                                    | L. Graham                      | Mon Sep 21 | R3, R4     |
| 7       | Install both scripts. Confirm the next morning that the log ends "finished OK" and that media were uploaded                                 | P. Moore                       | Tue Sep 22 | R2, R3     |
| 8       | Build the standing copy of the database on dfwdb01, now idle, and the second instance for restores (A1, A9)                                 | P. Moore                       | Wed Sep 30 | R1, R2, R4 |
| 9       | Move one public name server to dfwmon01 at Carrollton and shorten the life of the parts record to 5 minutes (A5)                            | L. Graham                      | Fri Oct 2  | R1, R5     |
| 10      | Local accounts, a way in that avoids San Antonio, and the isolation rule (A3, A8). Make gateway rule CHG-45102 permanent                    | L. Graham                      | Fri Oct 2  | R1, R5, R6 |
| 11      | Keep the media now on dfwweb01. Hourly media copy to both Carrollton web servers; application images kept there after each release (A2, A3) | B. Little                      | Wed Sep 30 | R3, R5     |
| 12      | Alarms on dfwmon01: backup not "finished OK", no new media, standing copy over 5 minutes behind, upload over 20 minutes old                 | L. Graham                      | Fri Oct 2  | All        |
| 13      | Go or no-go for October 10, on the runbook's readiness list                                                                                 | M. Russell                     | Wed Oct 7  | All        |
| 14      | Record EX-2026-03 as Not met in the plan. Ask of every change to a server, store or link named in the plan: does recovery still work?       | P. Ray                         | Fri Oct 2  | All        |
| 15      | Have the application send the gateway the order number alone as its duplicate check, without the server name                                | B. Little, with the developers | Fri Oct 30 | R6         |
| 16      | Issue plan version 3.3 with the standing copy, the dependencies and the new measures. Ask Pecanstor about locking backups against deletion  | M. Russell, L. Graham          | Fri Oct 30 | All        |

#### 5. Earlier results

The plan lists five exercises since March 2025 as Met, at 3 h 29 min to 3 h 52 min. We recommend that Internal Audit does not rely on them until reviewed. Carrollton had no rule to the card gateway until September 12, so unless one had been removed earlier, no card order can have been placed there. The audit should also search the gateway for charges from Carrollton's address, 198.51.100.17, on those dates. Mr. Rice to report by Friday, October 30, and before the annual controls statement or insurance renewal is signed.

#### 6. The repeat exercise, October 10

It should test what this one did not: San Antonio cut off, nothing fetched beforehand, a card order from outside, a restore to a moment Internal Audit names on the day, and a check with Treasury that no card was charged. If the standing copy (action 8) is not ready, R1 will not be met and the report should say so. If the safety checks in the readiness list fail, the exercise should be postponed.

#### Signatures

We confirm the result as Not met for each of R1 to R6.

|             | **Name**                                            | **Signature** | **Date** |
|-------------|-----------------------------------------------------|---------------|----------|
| Plan owner  | Maria Russell, Director, Digital Commerce Platforms |               |          |
| Assurance   | Homer Rice, Internal Audit                          |               |          |
| Prepared by |                                                     |               |          |

## partsdb\_restore.sh

[Open the file](output/partsdb_restore.sh) · shell script, 10 KB

```
#!/bin/bash
# partsdb_restore.sh - load a PartsCounter dump at DFW2 and roll it forward
#
# Runs on : dfwdb01 only, as root
# Install : /opt/webops/bin/partsdb_restore.sh, owner root, mode 0750, in place of the present file
# Usage   : partsdb_restore.sh [options] /restore/partsdb_YYYYMMDDTHHMMZ.sql.zst.gpg
#
#   (no options)        load the dump, then apply every later binary log in the bucket
#   --stop 'YYYY-MM-DD HH:MM:SS'
#                       stop at this moment, UTC. For recovery from damaged data. The dump must
#                       have been taken BEFORE the moment; the script checks this
#   --start FILE:POS    start point in satdb01's binary log. Needed only for dumps made before the
#                       corrected webops_backup.sh. Values: runbook RB-WEB-014 rev 8, appendix B
#   --no-replay         load only. Used to build the standing copy (runbook appendix A1)
#   --socket PATH       load into another MySQL instance on this server
#   --key-file PATH     sealed backup key, default /root/dr-kit/backup-gpg.key.gpg
#   --vault             take the key from the secrets server instead. That server is at SAT1, so
#                       this cannot work when SAT1 is lost
#
# Ends with "RESTORE COMPLETE" and the moment recovered to, or with "STOPPED" and the reason.
# If it stops, the copy is not fit for use. There is no option to skip errors: an error during
# roll-forward means changes are missing. Find out why, drop the copy and start again.
#
# 2024-03-19 pmoore   first version
# 2025-09-09 pmoore   read the binlog start point from the dump header
# 2026-03-06 blittle  --force on the replay, stops it dying part way through
# 2026-09-18 EX-2026-03 follow-up (change number to be entered by Change Management)
#            - --force removed, it hid the ten errors that showed order data was missing
#            - start point accepted only if it is a position in satdb01's binary log
#            - start position applied to the first file only, not to every file
#            - files must run on without a gap; any failed step stops the script
#            - key from the sealed copy at DFW2, removed again at the end
#            - --stop added, the previous version could not restore to a chosen moment

set -u -o pipefail
export PATH=/usr/local/bin:/usr/bin:/bin
export TZ=UTC
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
SOURCE=satdb01
BINLOG_DIR=/restore/binlog
ERRFILE=/var/tmp/replay.err
KEY_FILE=/root/dr-kit/backup-gpg.key.gpg
START="" STOP="" STOP_S=0 REPLAY=1 USE_VAULT=0 DUMP="" SOCKET=""

log() { echo "$(date -u +%T) $*"; }
die() { echo "$(date -u +%T) STOPPED: $*" >&2; exit 1; }

while [ $# -gt 0 ]; do
    case "$1" in
        --start|--stop|--socket|--key-file) [ $# -ge 2 ] || die "$1 needs a value" ;;
    esac
    case "$1" in
        --start)     START=$2; shift 2 ;;
        --stop)      STOP=$2; shift 2 ;;
        --socket)    SOCKET=$2; shift 2 ;;
        --key-file)  KEY_FILE=$2; shift 2 ;;
        --vault)     USE_VAULT=1; shift ;;
        --no-replay) REPLAY=0; shift ;;
        -*)          die "unknown option $1" ;;
        *)           [ -z "$DUMP" ] || die "more than one dump named"; DUMP=$1; shift ;;
    esac
done
MYSQL=(mysql); [ -z "$SOCKET" ] || MYSQL=(mysql "--socket=$SOCKET")

# --- checks, before anything is touched ---------------------------------------
[ "$(hostname -s)" = dfwdb01 ] || die "this script runs on dfwdb01 only"
[ -n "$DUMP" ] || die "name the dump to load"
[ -f "$DUMP" ] || die "$DUMP not found"
case "$DUMP" in *.sql.zst.gpg) ;; *) die "expected a file ending .sql.zst.gpg" ;; esac
[ -z "$START" ] || [[ "$START" =~ ^binlog\.[0-9]{6}:[0-9]+$ ]] || die "--start must look like binlog.007102:48211907"
if [ -n "$STOP" ]; then
    [ "$REPLAY" = 1 ] || die "--stop and --no-replay cannot be used together"
    [[ "$STOP" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}\ [0-9]{2}:[0-9]{2}:[0-9]{2}$ ]] \
        || die "--stop must look like '2026-10-01 15:30:00' (UTC)"
    STOP_S=$(date -u -d "$STOP" +%s 2>/dev/null) || die "--stop is not a valid date and time"
    TAKEN=$(basename "$DUMP" | sed -n 's/^partsdb_\([0-9]\{8\}\)T\([0-9][0-9]\)\([0-9][0-9]\)Z.*/\1 \2:\3/p')
    [ -n "$TAKEN" ] || die "cannot read the time of the dump from its name"
    [ "$STOP_S" -gt "$(date -u -d "$TAKEN" +%s)" ] || die "this dump is later than --stop. Use the one from the night before"
    [ "$STOP_S" -le "$(date -u +%s)" ] || die "--stop is in the future. Remember it is UTC"
fi
N=$("${MYSQL[@]}" -NBe "SELECT COUNT(*) FROM information_schema.schemata WHERE schema_name='partsdb'") \
    || die "MySQL is not answering"
[ "$N" = 0 ] || die "this server already holds partsdb. Make sure it is not wanted, then drop it (runbook 3B.2)"

# --- key ----------------------------------------------------------------------
# The key is held in a temporary keyring, removed when the script ends.
GNUPGHOME=$(mktemp -d /tmp/partsdb_restore.XXXXXX) || die "no temporary folder"
export GNUPGHOME
cleanup() { gpgconf --kill gpg-agent 2>/dev/null; rm -r "$GNUPGHOME"; }
trap cleanup EXIT
if [ "$USE_VAULT" = 1 ]; then
    log "fetching backup key from the secrets server"
    export VAULT_ADDR=https://secrets.brasadatruck.com:8200
    vault kv get -field=private_key secret/webops/backup-gpg | gpg --batch --quiet --import || die "key not obtained"
else
    [ -f "$KEY_FILE" ] || die "$KEY_FILE not found"
    log "opening the sealed backup key, type its passphrase when asked"
    gpg --quiet --pinentry-mode loopback -d "$KEY_FILE" | gpg --batch --quiet --import || die "key not opened"
fi

# --- dump ---------------------------------------------------------------------
SQL=${DUMP%.gpg}
log "decrypting $DUMP"
gpg --batch --yes --quiet -o "$SQL" -d "$DUMP" || die "dump could not be decrypted"

# head closes the pipe early, so pipefail must not judge this line
HDR=$(set +o pipefail; zstd -dc "$SQL" 2>/dev/null | head -n 100 | grep -m1 'SOURCE_LOG_FILE')
if [ -n "$START" ]; then
    log "start point given by hand"
elif [[ "$HDR" == *"SOURCE_HOST='$SOURCE"* ]]; then
    START=$(echo "$HDR" | sed -n "s/.*SOURCE_LOG_FILE='\([^']*\)', *SOURCE_LOG_POS=\([0-9]*\).*/\1:\2/p")
    [ -n "$START" ] || die "start point in the dump header is not readable"
else
    die "the dump header does not give a position in $SOURCE's log. The dump was made by the old backup script. Use --start with the value in runbook appendix B"
fi
FILE=${START%%:*}; POS=${START##*:}
log "roll-forward will start at $SOURCE $FILE:$POS"

if [ "$REPLAY" = 1 ]; then                  # find out now, not after the import
    aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/$FILE.gpg" | grep -q "$FILE" \
        || die "$FILE is not in the bucket, this dump cannot be rolled forward"
fi

log "importing"
METER=(cat); ! command -v pv >/dev/null || METER=(pv -i 600 -f)
zstd -dc "$SQL" | "${METER[@]}" | "${MYSQL[@]}" --init-command="SET SESSION sql_log_bin=0" || die "import failed"
rm -f "$SQL"
log "import finished"

if [ "$REPLAY" = 0 ]; then
    log "RESTORE COMPLETE, no roll-forward asked for. Copy stands at $SOURCE $FILE:$POS"
    exit 0
fi

# --- roll-forward -------------------------------------------------------------
mkdir -p "$BINLOG_DIR" || die "cannot use $BINLOG_DIR"
rm -f "$BINLOG_DIR"/binlog.* "$BINLOG_DIR"/list*
LIST="$BINLOG_DIR/list"
aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/" > "$LIST.all" || die "bucket listing failed"
# With --stop, files uploaded more than two hours after the moment are not needed. The longest
# upload delay seen in September 2026 was 49 minutes.
LIMIT=9999; [ -z "$STOP" ] || LIMIT=$(date -u -d "@$((STOP_S + 7200))" '+%Y-%m-%d %H:%M:%S')
awk -v s="$FILE" -v lim="$LIMIT" \
    '$4 ~ /^binlog\.[0-9]+\.gpg$/ && $4 >= s && ($1 " " $2) <= lim {print $4}' "$LIST.all" | sort > "$LIST"
[ "$(head -n 1 "$LIST")" = "$FILE.gpg" ] || die "$FILE is not in the bucket"

EXPECT=$((10#${FILE#binlog.})); FILES=()
while read -r k; do
    n=${k#binlog.}; n=$((10#${n%.gpg}))
    [ "$n" -eq "$EXPECT" ] || die "gap in the binary logs: expected number $EXPECT, found $n"
    EXPECT=$((n+1)); FILES+=("$BINLOG_DIR/${k%.gpg}")
done < "$LIST"
log "fetching ${#FILES[@]} binary logs, $(basename "${FILES[0]}") to $(basename "${FILES[-1]}")"
while read -r k <&3; do
    aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$BUCKET/binlog/$k" "$BINLOG_DIR/" </dev/null || die "could not fetch $k"
    gpg --batch --yes --quiet -o "$BINLOG_DIR/${k%.gpg}" -d "$BINLOG_DIR/$k" </dev/null || die "could not decrypt $k"
    rm -f "$BINLOG_DIR/$k"
done 3< "$LIST"

# Time of the last event in the last file = the moment this copy will reach.
LAST=$(mysqlbinlog "${FILES[-1]}" 2>/dev/null \
       | sed -n 's/^#\([0-9]\{6\} *[0-9]*:[0-9][0-9]:[0-9][0-9]\) server id.*/\1/p' | tail -n 1)
[ -n "$LAST" ] || die "$(basename "${FILES[-1]}") is not readable"
LAST=$(date -u -d "20$LAST" '+%Y-%m-%d %H:%M:%S') || die "cannot read the time of the last change"
STOPARG=()
if [ -n "$STOP" ]; then
    [ "$(date -u -d "$LAST" +%s)" -ge "$STOP_S" ] || die "the binary logs end at $LAST UTC, before the moment asked for"
    STOPARG=(--stop-datetime="$STOP"); LAST=$STOP
fi

# All files go through ONE mysqlbinlog: --start-position then applies to the first file only.
# --database=partsdb: the heartbeat and any other schema are not needed here.
log "replaying ${#FILES[@]} files from $FILE:$POS to $LAST UTC"
: > "$ERRFILE"
mysqlbinlog --disable-log-bin --database=partsdb --start-position="$POS" \
            ${STOPARG[@]+"${STOPARG[@]}"} "${FILES[@]}" 2>> "$ERRFILE" \
    | "${MYSQL[@]}" --binary-mode 2>> "$ERRFILE"
RC=("${PIPESTATUS[@]}")
if [ "${RC[0]}" -ne 0 ] || [ "${RC[1]}" -ne 0 ] || grep -q '^ERROR' "$ERRFILE"; then
    tail -n 3 "$ERRFILE" >&2
    die "roll-forward failed. This copy is incomplete and must not be used. Full text in $ERRFILE"
fi
rm -f "$BINLOG_DIR"/binlog.* "$BINLOG_DIR"/list*

log "replay errors: 0"
log "RESTORE COMPLETE. Copy holds every change on $SOURCE up to $LAST UTC"
```

## Runbook\_RB-WEB-014\_rev8.docx

[Open the file](output/Runbook_RB-WEB-014_rev8.docx) · Word document, 55 KB

**Brasada Truck Centers**

**Runbook: PartsCounter Recovery at DFW2**

RB-WEB-014, revision 8, 18 September 2026. Supports plan BC-WEB-014. Replaces revision 7, which must not be used: following it charged customers' cards in the September exercise.

**In force on signature by the plan owner.** Revision 8 depends on the arrangements in appendix A. Until section 0 is complete, use route 3B and expect more than 4 hours.

#### How to use this runbook

- Work through the steps in order. Type the commands as shown; replace anything in \<angle brackets\>. Commands are run as root on the server named at the head of the section.

- **\[real\]** steps are skipped in an exercise. **\[test\]** steps are skipped in a real event. All other steps are done in both.

- After each step compare what you see with **Expect**. If it differs, stop, tell the bridge, and look in appendix C. Do not carry on with a difference unexplained.

- Write the time of each step in the **Done** column, in UTC. The servers show UTC. Central time is UTC minus 5 hours until 1 November 2026, then minus 6.

- Nothing may be done ahead of the declaration except the \[test\] steps in section 0. If something is, add its time to the result.

##### Three rules

1.  **Never start the scheduled jobs in an exercise.** The job orders:charge-due charges real customers on the live card gateway. There is no test setting that stops it. In a real event start them only at step 6.3.

2.  **Use nothing at San Antonio.** The names jump, secrets, registry, ldap, ldap-dr, wiki and media-origin all lead there. So does ldap-dr, whatever its name suggests.

3.  **Never skip errors in the roll-forward.** An error means order data is missing. The script stops by itself; there is no way round it.

##### People

| **Role in this runbook** | **Name**                                                    | **Telephone (write in by hand)** |
|--------------------------|-------------------------------------------------------------|----------------------------------|
| Plan owner               | Maria Russell                                               |                                  |
| Infrastructure           | Leilani Graham                                              |                                  |
| Database                 | Paul Moore                                                  |                                  |
| Web ops                  | The colleague running the recovery. Adviser: Bradley Little |                                  |
| Change                   | Pamela Ray                                                  |                                  |
| Treasury                 | Jacqueline Kim                                              |                                  |
| Customer Care            | Cheryl Hawkins                                              |                                  |
| Observer (exercise)      | Homer Rice, or a person he names                            |                                  |

#### 0. Readiness and go or no-go

For the exercise of Saturday 10 October 2026, each owner checks his or her lines by noon on **Wednesday 7 October** and the plan owner decides. Afterwards, repeat the checks on the first working day of each month. How to build each arrangement is in appendix A.

**S** = safety. If one S line fails, there is no exercise. **R** = result. If an R line fails, the exercise may go ahead, but the objective named will probably not be met.

[TABLE]

**On the day, before the declaration.** These steps are for exercises only. They do not shorten a real recovery, so their time does not count.

[TABLE]

#### 1. Declare

[TABLE]

#### 2. Get access

[TABLE]

#### 3. Database (on dfwdb01)

##### 3A. Take the standing copy into use

[TABLE]

Go to 3C.

##### 3B. Restore from the dump

This route takes about 4 hours before the roll-forward starts, so R1 will not be met. Roll-forward adds about 1 hour early on a Saturday and up to about 9 hours late on a weekday (estimates).

[TABLE]

##### 3C. Both routes

[TABLE]

#### 4. Web tier (on dfwweb01)

[TABLE]

#### 5. Move customers

[TABLE]

#### 6. Payments and scheduled jobs

The database may have lost the last minutes before the failure. A card charged in those minutes looks unpaid here, and the job would charge it again. The gateway will not stop it. Orders can wait for this section; customers can order meanwhile.

[TABLE]

#### 7. After the site is open

[TABLE]

#### 8. Close an exercise

First demonstrate R4 (section 9), or agree a later time for it. Then, in this order:

[TABLE]

#### 9. Recover from damaged data, or demonstrate R4

Use this when the sites are healthy but the data is wrong, for instance after a bad bulk update. The standing copy does not help: it repeats the damage within seconds. The restore goes into a second database instance on dfwdb01 (port 3307), so nothing in use is touched. Allow 2½ hours plus roll-forward.

[TABLE]

#### 10. Return to San Antonio

\[real\] Returning is a planned change, not part of the emergency. Until it is done:

- Infrastructure keeps satweb01 to satweb04 cut off when power or network returns. If they start, both sites take orders and both charge cards.

- satdb01 is out of date from the moment of the loss. Before it is overwritten, Database saves any orders on it that never reached DFW2 and gives the list to Customer Care and Treasury.

- Database rebuilds satdb01 from dfwdb01, lets it follow dfwdb01, and the plan owner chooses a quiet hour to switch back. Media added at DFW2 is copied to satnas01 first.

- When ns1 returns, Infrastructure makes it agree with dfwmon01 before it answers again.

#### Appendix A. Standing arrangements

Set up once, by the owner named, while San Antonio is healthy. They use equipment already in place.

##### A1. Standing copy of the database on dfwdb01 (Database)

dfwdb01 follows satdb01 over the private circuit. Use a dump made by the corrected backup script, which includes the schema webops. In /etc/my.cnf on dfwdb01, under \[mysqld\], set: server_id (a number not used elsewhere), read_only=ON, super_read_only=ON, relay_log_recovery=ON, replicate-wild-do-table=partsdb.% and replicate-wild-do-table=webops.% . Enable mysqld at start-up.

[TABLE]

##### A2. Hourly media copy on dfwweb01 and dfwweb02 (Web ops)

Runs as a system timer, not from crond, because crond must stay free of the payment jobs. Do not delete the media already on dfwweb01: until the bucket is up to date it is the only copy outside San Antonio. The first copy to dfwweb02 is 432 GB and takes about 6 hours at this limit.

[TABLE]

##### A3. Sealed kit, local account and images (Infrastructure, Web ops)

On dfwdb01, dfwweb01, dfwweb02 and dfwmon01: create the local account dradmin with sudo rights, independent of ldap. On the first three, build the kit with one strong passphrase. Seal the passphrase and the dradmin password in two envelopes: one in the safe at Carrollton, one with the plan owner. Redo the kit whenever the key or the settings change.

[TABLE]

The exercise of 12 September left the backup key in root's keyring on dfwdb01, and may have left /srv/partscounter/.env on dfwweb01. Remove both only after check 0.7 has passed: gpg --delete-secret-keys 7B1E40C29A66D0F3.

##### A4. Media share on satdb02 (Infrastructure)

Mount the share, and see that satnas01 allows satdb02 to read it. Without this the backup script reports an error each night.

[TABLE]

##### A5. Name service at DFW2 (Infrastructure)

Move ns2 to dfwmon01: give it a public address in 198.51.100.0/24, open port 53 to it, change ns2 in the zone and at the registrar, and keep it a secondary of ns1. Set masterfile-format text for the zone and file it at /var/named/slaves/brasadatruck.com.zone. Prepare /etc/named/brasadatruck-secondary.conf and brasadatruck-primary.conf (the latter with file /var/named/dr/brasadatruck.com.zone), and link /etc/named/brasadatruck.conf to the first. In the zone, change the parts record to parts 300 IN A 203.0.113.40. On all DFW2 servers put 10.60.5.50 first in /etc/resolv.conf.

##### A6. Payment jobs taken out of the way (Web ops)

On dfwweb01 and dfwweb02. A restart of the server can then never charge anyone.

[TABLE]

##### A7. Retention in the bucket (Infrastructure)

21 days, so that a full 14 days is always covered.

[TABLE]

##### A8. Rules at the DFW2 edge (Infrastructure)

Permanent: dfwweb01 and dfwweb02 to api.corvalentpay.net port 443; dfwdb01 to satdb01 port 3306; dfwweb01 and dfwweb02 to satnas01 for rsync. Prepared but switched off: the rule that blocks 10.20.0.0/16 and 203.0.113.0/24 in both directions.

##### A9. Second database instance on dfwdb01 (Database)

In /etc/my.cnf add a section \[mysqld@pit\]: datadir=/restore/mysql-pit, socket=/restore/mysql-pit/mysql.sock, port=3307, its own server_id, innodb_buffer_pool_size=32G, skip-log-bin, mysqlx=OFF. Let root log on through the socket. /restore has 398 GB free; the kept copy, this instance and one dump need about 275 GB together.

#### Appendix B. Start points for older dumps

Dumps made before the corrected backup script was installed carry the wrong start point. Give the script the right one: partsdb_restore.sh --start \<value\> \<dump\>. For older dumps not listed, read Relay_Source_Log_File and Exec_Source_Log_Pos for that night in webops_backup.log (a copy is in the bucket under log/ once the new script has run). Those marked \* cannot be rolled forward, because their binary logs had already expired on 12 September; load them with --no-replay as well.

| **Dump**                  | **Value for --start**  | **Dump**               | **Value for --start**  |
|---------------------------|------------------------|------------------------|------------------------|
| partsdb_20260829T0600Z \* | binlog.005758:56838419 | partsdb_20260906T0600Z | binlog.006526:60955767 |
| partsdb_20260830T0600Z \* | binlog.005854:49615155 | partsdb_20260907T0600Z | binlog.006622:45173688 |
| partsdb_20260831T0600Z \* | binlog.005950:62005802 | partsdb_20260908T0600Z | binlog.006718:45497499 |
| partsdb_20260901T0600Z \* | binlog.006046:69038166 | partsdb_20260909T0600Z | binlog.006814:69696321 |
| partsdb_20260902T0600Z \* | binlog.006142:75334776 | partsdb_20260910T0600Z | binlog.006910:46703457 |
| partsdb_20260903T0600Z \* | binlog.006238:63530264 | partsdb_20260911T0600Z | binlog.007006:57329371 |
| partsdb_20260904T0600Z \* | binlog.006334:53648241 | partsdb_20260912T0600Z | binlog.007102:48211907 |
| partsdb_20260905T0600Z    | binlog.006430:47434704 |                        |                        |

#### Appendix C. If something goes wrong

| **What you see**                                                              | **What to do**                                                                                                                                                                          |
|-------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Checkout gives an error and app.log says "cURL error 28 ... corvalentpay.net" | The edge rule to the card gateway is missing (A8). Infrastructure adds it under the emergency change. Seen on 12 September                                                              |
| app.log says "session store: MOVED"                                           | CACHE_CLUSTER is not true. Correct it (4.1), then docker compose -f /srv/partscounter/compose.yml up -d --pull never --force-recreate php worker. Seen on 12 September                  |
| Restore: "roll-forward failed"                                                | Do not repeat it as it is. Read /var/tmp/replay.err. Most likely the start point is wrong: check appendix B. Then 3B.2 and again from 3B.4                                              |
| Restore: "gap in the binary logs"                                             | A file is missing from the bucket. Restoring to just before the gap is possible with --stop. Plan owner decides; R2 is Not met                                                          |
| "key not opened"                                                              | Wrong passphrase, or the kit is out of date. Try the kit on another server, then the second envelope                                                                                    |
| Containers: image not found                                                   | On the other web server: docker save \<image\> \| ssh dradmin@10.60.4.12 sudo docker load (dfwweb01 is 10.60.4.11)                                                                      |
| A server name is not found                                                    | Add the DFW2 names and addresses to /etc/hosts: 10.60.6.21 dfwdb01, 10.60.6.31 search-dr, 10.60.6.41 cache-dr, each with .brasadatruck.com                                              |
| Media copy missing or old                                                     | Open the site without it, then fetch from the bucket, about 12 hours: aws --endpoint-url https://objects.pecanstor.net s3 sync s3://brs-dr-partscounter/media/ /srv/partscounter/media/ |
| \[test\] The payment jobs were started                                        | systemctl stop crond; crontab -r -u partsweb. Call Treasury at once: charges can be voided until 10:00 PM Central                                                                       |
| 3A.1 stays at the same point, or shows an error                               | Note the message and go to 3B                                                                                                                                                           |

#### Appendix D. Exercise record

Filled in during the exercise and handed to the observer. Times in UTC.

| **Objective** | **Measure**                                                                                                             | **Where from**          | **Value** | **Met if**                             |
|---------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------|-----------|----------------------------------------|
| R1            | Declared (1.1) to first card order placed from outside (5.2), plus 5 minutes, plus the time of anything done beforehand | Steps 1.1, 5.2          |           | 4 hours or less                        |
| R2            | Declared time less the recovery point. Also: no order missing or different up to that point                             | 3A.2 or 3B.5; 8.7       |           | 15 minutes or less, and no differences |
| R3            | Declared time less media_last_ok, and time to have media in place                                                       | 4.7                     |           | Both 24 hours or less                  |
| R4            | Restore to a moment 8 to 14 days back, named on the day                                                                 | 9.4                     |           | Restored, and orders agree             |
| R5            | Everything done with DFW2 cut off from SAT1                                                                             | 1.2 stayed on until 8.3 |           | No step needed SAT1                    |
| R6            | Gateway shows no sale from 198.51.100.17; no mail sent; nothing in DMS                                                  | 8.6; 4.3                |           | Nothing found                          |

| **Route used (3A or 3B)** | **Run by** | **Observer** | **Date** |
|---------------------------|------------|--------------|----------|
|                           |            |              |          |

#### Revision record

| **Rev** | **Date**    | **By**    | **Change**                                                                                                                                                                                                                                                                                                                                                                                                                      |
|---------|-------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5       | 9 Sep 2025  | P. Moore  | Start point now read by the script, typed by hand before                                                                                                                                                                                                                                                                                                                                                                        |
| 6       | 6 Mar 2026  | B. Little | Replay no longer stops on a single error. Withdrawn in revision 8                                                                                                                                                                                                                                                                                                                                                               |
| 7       | 4 Jun 2026  | B. Little | Dump now comes from satdb02. Added 4.4                                                                                                                                                                                                                                                                                                                                                                                          |
| 8       | 18 Sep 2026 |           | After EX-2026-03. Payment jobs kept off in an exercise and held until payments are checked in a real event. Nothing needed from SAT1. Standing copy of the database as the main route. Start point corrected, errors no longer skipped. R1 measured to a card order from outside. New: readiness check, sections 6, 7, 9 and 10, appendices. Checked on paper only; steps new in this revision have not been run on the servers |

| **Approved by (plan owner)** | **Signature** | **Date** |
|------------------------------|---------------|----------|
| Maria Russell                |               |          |

## webops\_backup.sh

[Open the file](output/webops_backup.sh) · shell script, 7 KB

```
#!/bin/bash
# webops_backup.sh - nightly PartsCounter backup: database dump, then media library
#
# Runs on : satdb02 (replica of satdb01)     cron: 0 6 * * *   (UTC; 01:00 Central in summer)
# Install : /opt/webops/bin/webops_backup.sh, owner root, mode 0750, in place of the present file
# Related : /opt/webops/bin/binlog_rotate.sh cron: 3-59/15 * * * *  on both database hosts
#             satdb01 - rotates, encrypts the closed file, uploads it to $BUCKET/binlog/
#             satdb02 - rotates only, nothing uploaded
#           /opt/webops/bin/partsdb_restore.sh on dfwdb01 reads what this script writes
# Log     : /var/log/webops/webops_backup.log, copied to $BUCKET/log/ at the end of each run
# Exit    : 0 = everything done.  1 = something failed; the log ends "finished WITH ERRORS"
#
# Before first use: satdb02 must have satnas01:/export/media01 mounted read-only on /mnt/media
# (runbook RB-WEB-014 rev 8, appendix A4). Without it the media part fails, by design.
#
# 2024-03-11 pmoore   first version, satdb01
# 2025-01-20 pmoore   zstd in place of gzip
# 2026-05-18 pmoore   CHG-43310 run from satdb02 instead of satdb01, dump was slowing late orders
# 2026-07-22 blittle  CHG-44871 media now lives on satnas01:/export/media01, satnas00 retired
# 2026-08-03 blittle  write replica status, heartbeat and dump header to the log
# 2026-09-18 EX-2026-03 follow-up (change number to be entered by Change Management)
#            - dump header now gives the position in satdb01's binary log, not satdb02's.
#              Only satdb01's files are in the bucket. --dump-replica replaces --source-data
#            - --flush-logs removed, it pushed satdb02's file numbers one further ahead each night
#            - schema webops (heartbeat) added, the standing copy at DFW2 needs it
#            - media part stops unless /mnt/media really is the share on satnas01
#            - every failure is logged, sent to syslog and returned; "OK" only if all is well

set -u -o pipefail
export PATH=/usr/local/bin:/usr/bin:/bin
STAMP=$(date -u +%Y%m%dT%H%MZ)
WORK=/backup/work
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
MEDIA_SRC=/mnt/media
MEDIA_NFS=satnas01:/export/media01          # what must be mounted on $MEDIA_SRC
SOURCE=satdb01                              # whose binary logs are in $BUCKET/binlog/
LOG=/var/log/webops/webops_backup.log
SQL="$WORK/partsdb_$STAMP.sql"
ERRORS=0

say()  { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"; }
fail() { say "ERROR $*"; logger -p user.err -t webops_backup "$*" 2>/dev/null; ERRORS=$((ERRORS+1)); }

# Whatever happens, never leave satdb02 with replication stopped.
resume_replica() {
    mysql -e "START REPLICA SQL_THREAD" 2>> "$LOG" || fail "could not restart replication on $(hostname -s)"
}
trap resume_replica EXIT

# --- database -----------------------------------------------------------------
backup_database() {
    local status file pos hdr want rc

    mysql -e "STOP REPLICA SQL_THREAD" 2>> "$LOG" || { fail "could not stop the SQL thread, no dump taken"; return 1; }
    sleep 4
    status=$(mysql -e "SHOW REPLICA STATUS\G")
    echo "$status" | grep -E 'Source_Host|Relay_Source_Log_File|Exec_Source_Log_Pos|Replica_SQL_Running:|Seconds_Behind' >> "$LOG"
    mysql -NBe "SELECT CONCAT('last applied heartbeat ', MAX(ts)) FROM webops.heartbeat" >> "$LOG"

    echo "$status" | grep -q 'Replica_SQL_Running: No' || { fail "SQL thread still running, no dump taken"; return 1; }
    file=$(echo "$status" | awk '$1=="Relay_Source_Log_File:"{print $2}')
    pos=$(echo "$status"  | awk '$1=="Exec_Source_Log_Pos:"{print $2}')
    { [ -n "$file" ] && [ -n "$pos" ]; } || { fail "no replica position, no dump taken"; return 1; }

    # --dump-replica=2 writes, as a comment in the header, the position reached in the SOURCE's
    # (satdb01's) binary log. --source-data would write satdb02's own position, which is useless
    # for roll-forward because satdb02's files are never uploaded.
    mysqldump --single-transaction --quick --routines --triggers --events \
              --dump-replica=2 --include-source-host-port --databases partsdb webops \
              > "$SQL" 2>> "$LOG"
    rc=$?
    say "mysqldump rc=$rc"
    resume_replica
    [ $rc -eq 0 ] || { fail "mysqldump failed, dump not uploaded"; rm -f "$SQL"; return 1; }
    tail -c 300 "$SQL" | grep -q 'Dump completed' || { fail "dump is cut short, not uploaded"; rm -f "$SQL"; return 1; }

    # Prove that the header carries the position at which replication was stopped.
    hdr=$(head -n 100 "$SQL" | grep -m1 'SOURCE_LOG_FILE')
    echo "$hdr" >> "$LOG"
    want="SOURCE_LOG_FILE='$file', SOURCE_LOG_POS=$pos;"
    case "$hdr" in
        *"SOURCE_HOST='$SOURCE"*"$want"*) say "roll-forward start verified: $SOURCE $file:$pos" ;;
        *) fail "dump header does not match replica position. To restore this dump use --start $file:$pos" ;;
    esac

    zstd -q -T8 --rm "$SQL" || { fail "zstd failed"; rm -f "$SQL" "$SQL.zst"; return 1; }
    gpg --batch --yes --trust-model always -r webops-backup@brasadatruck.com \
        -o "$SQL.zst.gpg" -e "$SQL.zst" 2>> "$LOG" \
        || { fail "encryption failed"; rm -f "$SQL.zst" "$SQL.zst.gpg"; return 1; }
    say "encrypted $(stat -c %s "$SQL.zst.gpg") bytes"
    aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$SQL.zst.gpg" "$BUCKET/dump/" >> "$LOG" 2>&1
    rc=$?
    say "dump upload rc=$rc"
    rm -f "$SQL.zst"
    [ $rc -eq 0 ] || { fail "dump upload failed, encrypted file kept in $WORK"; return 1; }
    rm -f "$SQL.zst.gpg"
}

# --- media library ------------------------------------------------------------
backup_media() {
    local src rc n
    # From 22 July to September 2026 nothing was mounted here, and an empty folder was copied every
    # night without complaint. Check what is mounted, not just that the folder exists.
    src=$(findmnt -n -o SOURCE --mountpoint "$MEDIA_SRC" 2>/dev/null)
    df -P "$MEDIA_SRC" 2>/dev/null | tail -1 >> "$LOG"
    if [ "${src%/}" != "$MEDIA_NFS" ]; then
        fail "$MEDIA_SRC is '${src:-not mounted}', expected $MEDIA_NFS. Media NOT backed up"
        return 1
    fi
    [ -n "$(ls -A "$MEDIA_SRC" 2>/dev/null)" ] || { fail "$MEDIA_SRC is empty. Media NOT backed up"; return 1; }

    # No --delete: a file removed or damaged at SAT1 must not be removed from the bucket.
    aws --endpoint-url "$ENDPOINT" s3 sync "$MEDIA_SRC" "$BUCKET/media/" > "$WORK/media_sync.out" 2>&1
    rc=$?
    n=$(grep -c '^upload:' "$WORK/media_sync.out")
    say "media sync uploaded=$n rc=$rc"
    [ $rc -eq 0 ] || { fail "media sync rc=$rc, see $WORK/media_sync.out"; return 1; }
    [ "$n" -gt 0 ] || say "WARNING no new media in the last day, several hundred files is normal"
}

say "=== backup $STAMP start on $(hostname -s)"
# Dumps left behind by an earlier failure, older than two days
find "$WORK" -maxdepth 1 -type f -name 'partsdb_*' -mtime +1 -delete 2>/dev/null
backup_database
backup_media

# Keep a copy of this log away from SAT1.
aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$LOG" "$BUCKET/log/" >> "$LOG" 2>&1 \
    || fail "log upload failed"

if [ "$ERRORS" -eq 0 ]; then
    say "=== backup $STAMP finished OK"
    exit 0
fi
say "=== backup $STAMP finished WITH ERRORS ($ERRORS)"
exit 1
```
