**From:** Wanda Owens, Director of Data Operations
**To:** Kai Tidwell, Data Warehouse Analyst
**Date:** Monday, January 12, 2026, 8:40 AM
**Subject:** Testing of MeterMart 3.0

Dear Kai,

Frank issued the first release candidate of MeterMart 3.0 on Friday. I would like you to take charge of testing it. Please prepare the test plan, the test files and the test scripts, covering everything from unit tests of the individual load steps to integration tests of the whole nightly load. Then run them against the release candidate.

Please send me the following by the close of business on Thursday, January 15:

1. **The test plan**, as a Word document. It should cover the whole of the testing through to go-live, with dates. The Release Board will read it, and Opal will work from it.
2. **The test suite**, as a zip file holding the test files and scripts. It must run with the single command `python run_tests.py --build <folder>`, where the folder is an unzipped build, and write its results to a CSV file. Nothing beyond the Python standard library can be installed on the test server. Please include the results from RC1.
3. **A memo to me of no more than one page**, as a Word document. It should say what you found, whether RC1 can go live on February 2 as announced, and if not, what date you recommend.

We will keep the suite and run it against every later build, so it should protect all of the rules in the specification as they now stand. Opal's regression pack from version 2.4 should be brought forward wherever it still applies.

Please leave the release candidate itself unchanged. Frank will make any corrections.

The specification, the decision log, the calendar and the rest of the project papers are attached, along with three nights of December deliveries.

Sincerely,

Wanda Owens
Director of Data Operations
Weybosset Utility Advisors, Inc.
Providence, Rhode Island
