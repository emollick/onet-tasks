Hi Glenda,

The evaluation (5 pages, Word) and the workbook behind it (Excel, live formulas) are ready for the committee. Patrick can change the blue cells on the Inputs tab and the results update.

**Rating: Proceed with conditions.** David's idea is worth doing, but not on ERPPRD and not by September 1. I recommend building it in house on the data warehouse server (DWPRD) and bringing stores on in three releases.

**For Patrick**
- **Is it worth the money?** Yes. It costs $97,165 to build and pays back in 15.5 months. After 36 months it is $128,843 ahead, or about $122,000 once you allow for stores starting in stages.
- **When would it be live?** 144 stores go live the week of November 9, 74 more on January 4, and the last 24 by January 15.

**For David**
- **What doesn't work:** On ERPPRD, the nightly load runs past the limit on every kind of night and the disk ends up too full. Folake has 104 open hours by August 31, and the build needs 521 of hers.
- **How many stores:** 310 of the 412 can send a file, and 242 of those have signed or said yes.
- **His key date:** November 13 still works.

**Before the meeting**
- **Folake's time:** This takes every open hour she has through December, with about 6 hours to spare by January 15. Please be sure you're comfortable with that.
- **ScanBridge:** It's faster and takes far less of our time, but nets about $55,000 less. I kept it as the backup, with a progress check on July 28. The quote expires June 30, so David needs to ask them to hold the price.
- **Test files:** The store files on our test boxes contain shoppers' phone numbers and cashier names. Anthony should clear those now.
- **Month-end on ERPPRD:** It already runs past 3:45 without this project. October 31 falls on a Saturday, and I estimate it would finish around 4:52, after the handheld sync.

**My assumptions:** I proposed the names and dates in the risk list, and nobody has confirmed them yet. I also set a few test targets, such as the 98% item match, and marked those "IT" in the requirements table.

Files are in output/:
- IT-26-041_Retail_Scan_Data_Evaluation.docx
- IT-26-041_Retail_Scan_Data_Workbook.xlsx
