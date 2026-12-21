I've written the SAT1 recovery plan (15 pages) and the recovery sequence (39 tasks). Every task, time and predecessor matches between the two files. Only your signature and the approval date are open.

## What the plan delivers

| Tier | RTO | Last system released | Result |
|---|---|---|---|
| 1 (5 systems) | 4:00 | 3:50, online orders (ORD-01) | All met, by 10 minutes |
| 2 (8 systems) | 8:00 | 9:15, commissary (MES-01) | Seven met; MES-01 is late |
| 3 (7 systems) | 48:00 | 42:55, data warehouse (BIW-01) | All met |

The main change from May is SQL Server before Oracle. May's order would put ORD-01 at 4:45 even with no holds.

## Objectives we do not meet today

| Objective | Approved | Today | Short by | Remedy |
|---|---|---|---|---|
| MES-01 RTO | 8:00 | 9:15 | 1:15 | Replication license, budgeted Q4 |
| MES-01 RPO | 1:00 | 27:40 | 26:40 | Same license |
| Warehouse (WMS-01) RPO | 0:15 | 0:22 | 0:07 | Copy job moves July 26; the August report is the first that can prove it |
| File services (FIL-01) RPO | 36:00 | 50:35 | 14:35 | Alert on failed copies, due August 31 |

The Tier 4 RTO of 10 business days is also not assured if we lose the building. DFW2 cannot hold those systems, and I found no other capacity arranged.

## Before you sign
- **Tier 1 margin:** the new order has not been exercised, and Tier 1 has only 10 minutes in hand. November is its first test.
- **The MES-01 license creates a new miss:** once the restore is gone, supplier EDI (EDI-01) finishes at 8:25, 25 minutes late. Corporate Applications must split into two crews before the license goes live.
- **Two people hold two roles:** Kai Garcia and Sven Foster are each a team lead and an alternate. The roster has them hand over early and rest, so nobody passes 12 hours.

## Please confirm
These are my additions; nobody has agreed to them yet.
1. Will Trinity Mills staff open the break-glass envelope, on a call from Sven Foster or Janet Howard? Our own people are 4½ hours away, and it is needed at 1:45.
2. Can Brian Ivanova own the Tier 4 fix, with a date of October 30?
3. Will Schertz keep its floor sheets until two later backups succeed, and will Storage & Backup check the copy report by hand each morning until the alert is live?
4. If a business owner cannot be reached to accept a system, do you decide? The plan says so.
5. Who are the business owners by name and number? The contact list has none, so the plan uses titles and the text group. Each release waits on one of them, the first at 2:45.

On August 1 July becomes the month of record, so the recovery point figures will need updating from the July report.

The workbook is locked, without a password, except for the entry cells. Type in the declaration time and the clock times fill in.

Files are in output/:
- DRP-SAT1_v1.0_Recovery_Plan.docx
- DRP-SAT1_v1.0_Recovery_Sequence.xlsx
