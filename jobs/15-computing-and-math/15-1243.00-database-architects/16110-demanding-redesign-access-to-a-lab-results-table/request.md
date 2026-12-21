**From:** Virginia Mason <vmason@tobesofkeeclay.com>
**To:** Crystal Hudson
**Date:** Tuesday, 12 May 2026, 8:47 AM
**Subject:** QLab LAB_RESULT: partitions, indexes, certificate temp table, warehouse feed

Crystal,

This is the work we talked about. QLab, our lab system here in Macon, keeps every result from every program in one generic table, LAB_RESULT. It has never been purged and the searches now take minutes. The columns and the vendor's own code have to stay as they are. The files are attached.

We need five things designed and scripted.

1. Partitioning for LAB_RESULT, with a monthly job that removes expired results. I would like the copy in the warehouse, QWH, partitioned the same way. From the row counts through 30 April, tell me how many rows we keep and how many go at cutover, by program.

2. Indexes for the statements in the workload file. Say which existing ones go. This includes the numeric search on VALUE_TEXT. Run your numeric rule over the sample extract and give me the number of results outside the limits for each analyte, whatever their status, and anything the rule cannot decide.

3. The certificate interface. Gabriel has drafted a temp table, a package and the Java that calls it. Finish it or change it so it can go live behind the service.

4. The hourly warehouse feed. Ravi's reconciliation shows the warehouse has drifted from QLab. Tell me what caused it, with a count for each cause, and how to put the warehouse right. Igor wants to run the feed every ten minutes to fix it. Tell me if we should. Then design what replaces it.

5. The cutover on Sunday 14 June, 06:00 to 12:00: the steps, the time, disk space and standby traffic worked out from Gabriel's test copy, and how we back out.

Please send:

- A design document in Word, 12 pages at most. Put the decisions you need from me on the first page. Gabriel and I both sign it, so he needs the reasons as well as the result.
- A zip of numbered .sql files in the order Gabriel should run them on QLABT, with any Java changes as a separate file in the same zip.

You have no access to our databases, so nothing has to be run before you send it.

I need it by Friday 22 May so Gabriel has three weeks to test.

Thanks,

Virginia Mason
Manager, Laboratory and Plant Systems
Tobesofkee Clay & Minerals Company
Macon, Georgia
