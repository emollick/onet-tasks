**From:** Carlos Reyes <creyes@pontotocridge.com>
**Date:** Wednesday, August 12, 2026, 8:17 AM
**Subject:** FW: detention out of the warehouse

Morning. This one's yours. Tammy's note is below and her rules are in the Word doc. Rosa has signed off on them.

Need a stored procedure, `etl.usp_load_fact_detention_charge`, that fills `dw.fact_detention_charge` for a range of stop dates. Table's already there. Build it the way Jin built the fuel surcharge one (attached): same parameters, logging and rerun behavior. Rates and free time should come out of the ref tables so nobody has to open the proc when a contract changes. Give me one .sql file I can run in SSMS, SQL Server 2019.

Also send the July lines in Excel so Tammy can hold them up against her spreadsheet before we turn it on. Same columns as the table, plus customer name. Skip detention_key, run id and load time, and invoice_no will just be blank. Your dev login still isn't fixed, so I dumped July to csv. Load it into whatever you like to get the numbers.

Friday's fine. I want it in the job before the August close.

Carlos

---

**From:** Tammy Yoshida <tyoshida@pontotocridge.com>
**Sent:** Tuesday, August 11, 2026, 4:42 PM
**To:** Carlos Reyes
**Subject:** detention out of the warehouse

Hey Carlos,

The new detention rules started July 1 and we're still figuring every one by hand. It took two of us most of last week to get through July. Can the warehouse just do it?

Rules are attached. Contract terms are all loaded in your tables and I checked them last week. I'd like to see the ones we waive and the ones on hold too, not just what we bill, since George keeps asking what late trucks cost us.

Thanks!
Tammy
Billing, Pontotoc Ridge Transport
