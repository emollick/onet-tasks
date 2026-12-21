# Prepare the third-quarter supplier usage statement: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1299.01-web-administrators/14749-demanding-prepare-the-third-quarter-supplier-usage/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1299.01-web-administrators/14749-demanding-prepare-the-third-quarter-supplier-usage/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [Q3-2026-memo-to-C-Ward.docx](output/Q3-2026-memo-to-C-Ward.docx) · Word document, 42 KB
- [Q3-2026-usage-statement.xlsx](output/Q3-2026-usage-statement.xlsx) · Excel workbook, 4.6 MB

## The covering note the AI wrote with it

Denise,

The third quarter statement (workbook) and the memorandum to Mr. Ward (three pages) are ready for you to read. The eight invoices come to **$130,020.42**.

| Supplier | Attainment | Amount due |
|---|---|---|
| Norvane | 95.5% | $24,569.50 |
| Calder Ridge | 83.3% | $13,738.42 |
| Pryor-Lund | 112.1% | $17,084.75 |
| Tri-Parish | 100.6% | $13,500.00 |
| Hadleigh | 113.1% | $24,837.50 |
| Ostrander | 85.8% | $10,488.50 |
| Wexcombe | 92.8% | $11,682.75 |
| Marlin Creek | 108.8% | $14,119.00 |

**Please arrange before October 16**

- **Find out who uses one outside address (12.204.77.18).** It carries 94 signed-in web accounts and 1,778 of the 35,664 views, 1,070 of them Tri-Parish's. I counted it because the evidence points to customers: the log format file defines these sign-ins as customer web accounts, remote staff and contractors come through our own VPN addresses, and nobody at any Company address signed in this way all quarter. The files do not say whose the address is. Please have the 94 accounts looked up in customer records; they are listed on the workbook's "Shared address" sheet. The memorandum tells Mr. Ward that Web Operations will do this and report to him before the 16th, so please change that sentence if it should fall to someone else.
- **What changes if it should not count.** If the users are Company contractors or automated, the Terms exclude them and the invoices fall by $6,307.91:
  - Tri-Parish falls to 74.5% and owes $3,447.44 less.
  - Pryor-Lund loses its $1,800.00 increase.
  - Calder Ridge owes $399.47 less and Ostrander $219.00 less.
  - Download charges for six suppliers fall by $442.00.

  This is item 4 of Mr. Ward's decisions. If there is no answer by the 16th, the memorandum recommends billing as stated; section 5.5 allows a correction within 180 days.

**Points to know before it goes to Mr. Ward**

- **I did not repeat last quarter's counting method.** Three changes broke it: advance page loading (August 17), the new branch addresses (August 22) and edge caching (September 9). It would have put six suppliers' fees wrong and billed $137,400.00 in all. I counted the stock check each page sends when it is displayed, and the page request itself for customers on purchasing systems. The workbook's "What if" sheet shows how each rule affects the amounts due.
- **Our records are incomplete from September 9.** The edge network answered 16,056 page requests that never reached our logs. The views are counted from the display records or, for customers on purchasing systems, from their page requests; the edge network passes both on to us, and nothing is estimated. Section 4.3 requires a notice. It is on the statement, and the memorandum gives a sentence for the supplier letters.
- **The 3,917 Norvane clicks cannot be used.** Our logs show 318 visitors, who made 395 views from the mailing's links and 488 Norvane views in all. The other clicks came from mail security systems testing the links, or displayed no page at all. Without these visitors Norvane would be at 88.5%, with a fee $2,755.68 lower and a download charge $348.50 lower. The Terms count them, so the memorandum recommends the full fee.
- **Only two suppliers moved beyond ordinary variation against the second quarter.** Hadleigh rose clearly; Ostrander fell, but only just beyond it. The memorandum marks the other six "No clear change".
- **The second quarter statement appears to be wrong in places.** Norvane was probably billed $2,607.19 too little, and others may be affected in either direction. This is an estimate, because the April to June logs were not in the folder. At the very bottom of its range the Norvane shortfall is only about $150. The last day to correct that statement is January 10, 2027, so please make sure those logs are kept.

**My other assumptions, for you to check**

- Branch kiosks and guest Wi-Fi count as customers, as the address register says. Without them the invoices would be $3,107.38 lower, including Pryor-Lund's $1,800.00 increase. The memorandum asks Mr. Ward to confirm this.
- I numbered the statement SDP-S-2026-03, following last quarter's. The memorandum is dated October 13 and is from "Web Operations"; please change either as you wish.

The workbook holds all eight suppliers' figures and customer account numbers, so it should not go whole to any supplier.

Files are in output/:
- Q3-2026-usage-statement.xlsx
- Q3-2026-memo-to-C-Ward.docx
