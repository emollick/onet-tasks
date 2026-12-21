**From:** Keith Knight, Director of Data and Applications
**To:** Leilani Scott, Database Architect
**Cc:** Michelle Salazar; Justin Morris
**Date:** Monday, October 12, 2026
**Subject:** Stemline: review against DBS-100 and correction

Dear Ms. Scott,

Our largest supermarket customer will audit us on November 9. Its auditors will compare the stemline production database with our own Database Development Standard, DBS-100 version 4.2. I would like us to have made that comparison first, and to have put right what we can.

Please review the whole of stemline against the standard and prepare the corrections. I need three things from you:

1. **A deviation register (.xlsx)**, in the form set out in section 10 of the standard. It should list every deviation and say what is being done about each one.
2. **The change scripts (.sql, in one folder)**, numbered in the order Justin is to run them and written to section 9 of the standard. He will run them exactly as you hand them over, so they must run from first to last against the UAT copy he has supplied, which is PostgreSQL 16. The same scripts will then be run on production.
3. **A memorandum to the Change Advisory Board (.docx, no more than two pages)**. Pamela Franklin chairs the Board, and it meets on Friday, October 16. The members run operations, sales and finance, and most of them are not database people. Tell them what will change, when, how long each part will take, what could go wrong and what will be left for later. Set out clearly any decision you need from them or from Ms. Salazar.

The one outage before the holiday freeze is on the night of Saturday, October 24. Justin's message gives the hours, the timings he measured and the disk space. Work that can be done safely while the applications are running may be scheduled on the weeknights he mentions.

The daily operation must carry on as before once we have finished. The interface inventory and the job statements show who uses the database and how. If a program or job outside the database has to change, please say which one, what the change is and who must make it.

The attached files are everything we hold on this. Where you have had to make an assumption, state it in the memorandum or the register.

Yours sincerely,

Keith Knight
Director of Data and Applications
Biscayne Stem Importers, LLC
Miami, Florida
