Ms. Gutierrez,

The completed SD-07F for REL-26-031 is attached. **The release is returned.** I recorded 15 findings, 11 of them Class 1. The system chart is approved with conditions; DMR205, DMR210 and DMR220 are each returned. Part A is as submitted.

**Findings that affect billing**
- **Wrong tariff revision:** DMR210 picks the revision by gate-out date, not discharge date. A 40' high cube discharged May 26 and out June 8 would be billed $1,450 instead of $935.
- **Terminal holds in free time:** these are miscounted, and the error can go either way.
- **Containers dropped without notice:** flat racks, open tops, containers with "N/A" in contract days, and inactive customers would get no invoice and no exception.
- **Double invoicing:** restarting the job after posting, as the instructions direct, invoices the whole day again.
- **Backout:** it leaves Revision 13 in the tables, so the old program would overbill.

**Password:** DMR210 contains the BILLING batch password in clear text, and it went out with this package. Please treat it as disclosed.

**May 30 window (for Ms. Knight):** It will not hold on this submission. It stays open only if a complete, retested and accepted package reaches me by noon on Wednesday, May 27, which I do not expect. Plan on June 6, with resubmission by noon on June 3.

**June billing on the current version until June 6:** The effect is small.
- Containers discharged by May 31 are billed correctly.
- At tariff free time, only reefers discharged from June 1 and out by June 5 are underbilled, by $335 at most. Containers with short contract free time would be short $15 to $35 a day.
- DMR205 must not be run ahead of the programs.

**Limits of the review**
- I ran DMR210 4.2.2 against the QA test units, using tariff tables built from the specification. I read DMR205 and DMR220 but did not run them.
- The current 4.1.0 source was not in the package. The form asks Mr. Burns to report by Friday, May 22, whether the password, dropped-customer and double-invoice faults are already in production.
- Two points need confirming: whether the production stage table has the new date columns, and whether AR410 prints them on the invoice.

The signature block is dated May 19.

The file is `output/SD-07F_REL-26-031.docx`.
