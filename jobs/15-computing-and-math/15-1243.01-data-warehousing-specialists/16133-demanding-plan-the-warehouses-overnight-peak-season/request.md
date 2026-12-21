**ALTAMAHA EXPRESS, INC.**
**Enterprise Data Services, Atlanta, GA**

**MEMORANDUM**

**To:** Senior Data Warehouse Specialist, EDW Platform
**From:** Nancy Hall, Vice President, Enterprise Data Services
**Date:** Monday, November 16, 2026
**Subject:** Overnight operating plan for the warehouse, peak season 2026

Please prepare the plan by which the enterprise data warehouse will run each night of peak, from business date Monday, November 23, 2026 through Sunday, January 3, 2027. It must meet our customers' requirements as far as the platform allows, on the equipment and within the rules we have. Where a requirement cannot be met in full, I need to know what we can commit to instead, and why.

The folder contains the customer requirements, the platform note, the batch inventory and run log, feed arrivals, the volume forecast, the structure register and definitions, a sample of interactive use, Ms. Wells's message on the scorecard contracts, and the October health check by Northlake Data Advisors.

I require three items:

1. **An Excel workbook, `edw_peak_plan.xlsx`.** It should contain:
   - a run sheet for each night that decides whether the plan holds, listing every job run with its start, finish, degree of parallelism and parallel servers used;
   - the batch load on the platform through those nights, against the limit;
   - a decision, with the reason, on every index and materialized view in the register, every open request, and every Northlake recommendation;
   - the time we will commit to for each customer, beside the time requested;
   - the basis of your run-time estimates.

2. **A memorandum to me in Word, `edw_peak_memo.docx`, of no more than three pages.** I will forward it to the customers named in the requirements, so it must be plain to readers who do not run databases. State what each will receive and when, what we are declining, and what could still go wrong and what we will do on the night if it does.

3. **The change script, `edw_peak_change.sql`,** for Mr. Adams to run in the window on Sunday, November 22, with its back-out. Scheduler settings that Mr. King must change may be listed in the workbook.

There will be no opportunity to revise the plan once the freeze begins. Please treat the figures you give me as the ones we shall be held to.

Nancy Hall
