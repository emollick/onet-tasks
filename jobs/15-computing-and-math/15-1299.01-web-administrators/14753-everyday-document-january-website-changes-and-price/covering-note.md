Delia, the change log and the handbook are both done.

**Change log**
- January is 13 rows, C26-001 to C26-013. The Christmas notice is closed as of January 2, and Current versions is up to date.
- Ingrid's row-flow calculator isn't in the log because it's only on staging. Abebe will see a 2.9.0 test version in the code, but the live site is on 2.8.0.
- Carl's quote form change has no request number. Hector's notes say you OK'd it at the time, so I logged it that way.
- Where nobody wrote down a test, the row says so.

**Handbook**
- Section 4 is now the price file from start to finish, with a practice run on staging, what to do if something goes wrong, and the by-hand way for five items or fewer.
- I also fixed these:
  - PHP version
  - the Poly Pipe category name
  - shipping amounts
  - returns
  - the freight notice
  - who gets the form emails
  - the homepage steps
- Rolling back now has a warning. Some of January's older versions would break the homepage or cover the checkout button on phones.

I wrote the price steps from Hector's notes and what I know of Excel and WooCommerce, and nobody has run them as written. Barbara should do the staging part once before March.

**Questions for you**
1. If the March increase includes pipe, do growers who already pre-booked keep their price? The pre-book page changes as soon as the product prices do. In January they kept the old price, so the handbook has Barbara tell Ingrid the day.
2. When should the pre-book page come down? The banner and the link turn themselves off after March 13, but the page and form stay up until somebody removes them.
3. Has Hector's login been shut off? It was still in use Friday and nothing I have shows it closed. His host panel and code access should be checked too.

When Abebe starts Monday, he and Barbara will need to agree on when she practices. Copying the live site to staging writes over any pages or settings he has set up there.

Files are in output/:
- Site_Change_Log.xlsx
- Website_Handbook.docx
