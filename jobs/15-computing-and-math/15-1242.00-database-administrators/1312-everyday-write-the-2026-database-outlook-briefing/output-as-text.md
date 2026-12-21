# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Database\_Outlook\_2026.docx

[Open the file](output/Database_Outlook_2026.docx) · Word document, 353 KB

For the Member Council, meeting of June 11, 2026  
Nathan Wells, database administrator, Ninnescah Education Service Center

#### In brief

Agencies like ours are not dropping Microsoft. We can still cut our SQL Server bill by about 44% from FY28, almost all of it by moving one system to a cheaper Microsoft edition. FY27 is the heavy year for staff, because 13 databases need upgrading or converting.

- **Other agencies.** In 2026, 95% still run SQL Server, the same as in 2022. They are adding PostgreSQL (31% of agencies then, 59% now) and managed cloud databases (24% then, 55% now). In our size group the figures are 95%, 52% and 45%. Very few report moving anything back.

- **Our bill.** It rose 66% from FY22 to FY26, about half from price, over a third from growth, and the rest from the two combined. Other agencies report similar price increases.

- **Support dates.** 17 of our 31 production databases lose vendor support by June 30, 2029. Four lost it in April, and nine more will by November.

- **Licensing.** Of the \$157,470 SQL Server quote for FY27, about \$69,740 could realistically come off. Our application vendors control \$56,600.

- **AI.** We do not need to buy anything.

**We ask the council to decide four things on June 11:**

1.  Approve the FY27 license quotes as they stand (\$168,364 for SQL Server and Oracle). The notice date for lowering SQL Server is June 1, ten days before the meeting, and no system will be ready by then.

2.  Direct us to move the assessment warehouse to SQL Server Standard edition during FY27.

3.  Direct us to reserve a Ledgerline Cloud slot by June 30, 2027, and expect an unpriced finance subscription in the FY29 budget.

4.  Make managed cloud the default for new, small systems we build ourselves.

#### Ratings, and what changed from 2025

**Act:** needs money or staff time in the coming fiscal year. **Plan:** decide in the coming year, spend in the two years after. **Watch:** no spending, we report back next spring.

| **Trend**                                  | **2025**  | **2026**  | **What changed and why**                                                                                                                                                         |
|--------------------------------------------|-----------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Vendor support end dates**               | **Plan**  | **Act**   | The dates have arrived. MySQL 8.0 ended in April. Nine more databases lose support between July and November.                                                                    |
| **License prices**                         | **Plan**  | **Act**   | The FY27 quote is up another 8%. SQL Server 2025 raised the limits of the cheaper edition, so our costliest system now fits it. The work has to be done in FY27 to save in FY28. |
| **Managed cloud databases**                | **Plan**  | **Plan**  | No change. Adoption is still climbing, but nothing we run has to move. We need a rule for new systems, not a migration.                                                          |
| **PostgreSQL and other open source**       | **Watch** | **Plan**  | Two small systems can move in FY27 as part of their upgrades. A third needs a decision in FY27. Most of our vendors still say no.                                                |
| **Vendors hosting their own applications** | **Watch** | **Plan**  | Last year no vendor had set a date. Now two have: SubLine (December 31, 2027) and Ledgerline (June 30, 2028).                                                                    |
| **AI and vector search**                   | **Watch** | **Watch** | No change. Use is growing elsewhere, but it runs in databases agencies already have or at the vendor.                                                                            |

#### 1. What other agencies are doing

The figures come from the RETX survey of regional agencies, which had 111 answers in 2022, 129 in 2024 and 148 in 2026. Our size group (15 to 39 districts) had 42, 45 and 56, and we are one of them. PostgreSQL is a free, open-source alternative to SQL Server. A managed cloud database is one the cloud company runs and patches for you.

(picture: Two line charts, 2022 to 2026. All agencies: SQL Server 95, 94, 95 percent; PostgreSQL 31, 47, 59; managed cloud 24, 41, 55. Size group: SQL Server 93, 93, 95; PostgreSQL 26, 40, 52; managed cloud 17, 34, 45.)

*Figure 1. Share of agencies with at least one production database of each kind. RETX survey.*

**Are they leaving SQL Server?** No. They are adding PostgreSQL beside it. Eighty agencies answered all three surveys, so they show real change rather than a different mix of respondents. In 2022, 76 of them ran SQL Server, and all 76 still do. That includes all 30 in our size group. The 80 agencies do run fewer SQL Server databases: 1,477 now against 1,572, down 6%. Their PostgreSQL databases went from 116 to 312.

**Are they moving to managed cloud?** Yes, but partway. More than half of agencies now use it somewhere, yet it holds only 18% of databases, and 11% in our size group. Most databases are still in the agency’s own data center. We have two small databases in managed cloud already. We recommend it as the default for new, small systems we build, with a price check each time. Nothing we already run needs to move.

**All agencies and our size group (“Ours”), 2022 to 2026**

|                                                                      | **All 2022** | **All 2024** | **All 2026** | **Ours 2022** | **Ours 2024** | **Ours 2026** |
|----------------------------------------------------------------------|--------------|--------------|--------------|---------------|---------------|---------------|
| **Share of all databases that are:**                                 |              |              |              |               |               |               |
| **SQL Server**                                                       | 78%          | 75%          | 71%          | 76%           | 76%           | 73%           |
| **PostgreSQL**                                                       | 6%           | 11%          | 15%          | 4%            | 8%            | 10%           |
| **In a managed cloud service**                                       | 7%           | 13%          | 18%          | 4%            | 10%           | 11%           |
| **In the agency’s own data center**                                  | 86%          | 80%          | 76%          | 91%           | 84%           | 82%           |
| **Agencies that:**                                                   |              |              |              |               |               |               |
| **Plan to replace a SQL Server or Oracle database with open source** | 13%          | 19%          | 31%          | 14%           | 18%           | 36%           |
| **Moved a database back from the cloud**                             | not asked    | 5 of 129     | 5 of 148     | not asked     | 3 of 45       | 4 of 56       |

**What you may have read.** The Stack Overflow survey of 2025 found 56% of developers using PostgreSQL and 30% using SQL Server. Those are individual developers worldwide, in every industry, who chose to take part and could tick several products. It does not show agencies like ours replacing anything.

**What the survey cannot tell us**

- **Whether moving back is growing.** Five agencies said yes in 2024 and five in 2026. That is too few to call a trend, and the survey does not ask why. No agency in the repeat group that used managed cloud in 2022 has stopped using it.

- **Whether PostgreSQL replaced SQL Server.** It counts databases and does not track conversions. Some SQL Server databases left the count because the application moved to its vendor’s hosting; 61% of agencies moved at least one that way in the past two years.

- **Whether the plans will happen.** Of 15 repeat agencies that planned a replacement in 2024, only five ran fewer SQL Server or Oracle databases by 2026.

- **Whether cloud is cheaper.** It does not ask about cost.

- **Small shifts in our size group.** The four-year rise is clear. With 56 agencies, the rise since 2024 alone could be chance.

#### 2. Our SQL Server and Oracle bill

The bill went from \$93,980 in FY22 to \$155,908 in FY26, up 66%. The FY27 quote is \$168,364, which would make it 79%.

(picture: Waterfall from 94.0 thousand dollars in FY22: price alone adds 31.4, growth alone 22.9, price on the growth 7.7, giving 155.9 in FY26; FY27 price rise adds 12.5 to reach 168.4. Bar chart of renewal increases: all agencies 4, 7, 8.5 percent; size group 4, 7.5, 8; NESC 4.5, 10, 8.)

*Figure 2. Left: what moved our bill. Right: price change at the latest renewal (median; NESC is our own answer).*

- **Price: \$31,368, about half.** Had we added nothing, the bill would still be up 33%.

- **Growth: \$22,880, over a third.** Had prices stood still, the bill would be up 24%. All of it came in FY24. The larger part was doubling the warehouse’s query server on Enterprise edition. The rest was three Standard servers, for student information, enrollment forms and SubLine.

- **Both: \$7,680, about an eighth.** This is the price rise on the licenses we added.

Every dollar of increase since FY24 has been price. **Others see the same.** The typical renewal increase across the survey was 4% in 2022, 7% in 2024 and 8.5% in 2026. Ours were 4.5%, 10% and 8%, and the FY27 quote is another 8%. We are not being singled out, and we should budget for about 8% a year.

#### 3. Which databases lose vendor support, and when

After these dates the maker no longer issues security fixes. Seventeen production databases are affected by June 30, 2029. Three more lose their home because the application vendor is ending the version we host.

(picture: Timeline. Four databases on MySQL 8.0 in April 2026, seven on SQL Server 2016 and MariaDB 10.6 in July 2026, two on PostgreSQL 14 in November 2026, two on SQL Server 2017 in October 2027, two on PostgreSQL 16 in November 2028, seven on SQL Server 2019 in January 2030. SubLine ends December 2027 (one database) and Ledgerline June 2028 (two).)

*Figure 3. Number of production databases losing support, by date. Grey falls just after FY29.*

| **Support ends**           | **Product**          | **Our systems (databases)**                                                              | **Where it goes**                                                                         |
|----------------------------|----------------------|------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **Apr 30, 2026 (passed)**  | MySQL 8.0            | TrayCount meals (3), district website (1)                                                | MySQL 8.4. TrayCount needs its free 7.3 update first.                                     |
| **Jul 6, 2026**            | MariaDB 10.6         | Internal monitoring (1)                                                                  | MariaDB 11.4, which itself ends in May 2029.                                              |
| **Jul 14, 2026**           | SQL Server 2016      | PlanBridge IEP (2), assessment warehouse (2), FixTrack work orders (1), service desk (1) | PlanBridge to SQL Server 2022, warehouse to SQL Server 2025, the other two to PostgreSQL. |
| **Nov 12, 2026**           | PostgreSQL 14        | Shelfmark library (2)                                                                    | PostgreSQL 17.                                                                            |
| **Oct 12, 2027**           | SQL Server 2017      | RouteWise (2)                                                                            | SQL Server 2022.                                                                          |
| **Nov 9, 2028**            | PostgreSQL 16        | District data API (1), rostering sync (1)                                                | PostgreSQL 18.                                                                            |
| **Application ends first** |                      |                                                                                          |                                                                                           |
| **Dec 31, 2027**           | SubLine, our copy    | Substitute staffing (1)                                                                  | SubLine’s own hosting.                                                                    |
| **Jun 30, 2028**           | Ledgerline, our copy | Finance (2)                                                                              | Ledgerline Cloud. Oracle 19c itself is supported past FY29.                               |
| **Just after FY29**        |                      |                                                                                          |                                                                                           |
| **Jan 8, 2030**            | SQL Server 2019      | Student information (5), state reporting (1), Papertrail imaging (1)                     | SQL Server 2022 or 2025. The work starts in FY29.                                         |

- **PlanBridge is the tightest.** Our release 8 runs only on old SQL Server, and release 9 only on newer versions, so the application and its two databases must move together. The change cannot be undone. PlanBridge supports release 8 only to December 31, 2026, and asks customers not to upgrade from February to May. That leaves this summer or fall.

- **Some systems will run past their date.** We will not finish all six SQL Server 2016 databases by July 14. Microsoft sells extra security updates, but our subscription does not include them and we have no price. We would rather finish quickly than buy them. We will get a quote now in case the warehouse or PlanBridge is not on schedule by October 1.

#### 4. What SQL Server licensing could move

We pay for SQL Server by the “pack” of two processor cores. The FY27 quote is 50 Standard packs at \$1,415 and 16 Enterprise packs at \$5,420, for \$157,470 in all.

(picture: Stacked bar of 157,470 dollars: warehouse cheaper edition 64,080 (41 percent), work orders and service desk to PostgreSQL 5,660 (4 percent), ours but stays for now 31,130 (20 percent), vendors hands 56,600 (36 percent).)

*Figure 4. The FY27 SQL Server quote, by what could happen to it.*

**Why the warehouse can change now.** We bought Enterprise because Standard could not use enough memory. Standard was capped at 128 GB and our servers have 192 GB. SQL Server 2025 lifts that cap to 256 GB, and our subscription already covers the new version. The other two features the warehouse relies on are also in Standard, but with lower limits, so it must pass a full load test first. If it fails, we upgrade on Enterprise: support is restored, but the saving is lost.

**Leaving Microsoft would save little.** Moving work orders and the service desk to PostgreSQL saves 4%. Open-source support is a flat fee, so they add nothing there. Rewriting the warehouse for PostgreSQL could save a further \$22,640 a year, but it is a major rebuild of a system all 34 districts use. We do not recommend it now.

| **System**                                        | **Packs** | **FY27 quote** | **Decided by** | **What is realistic**                                                                     |
|---------------------------------------------------|-----------|----------------|----------------|-------------------------------------------------------------------------------------------|
| **Assessment warehouse**                          | 16 Ent.   | \$86,720       | Us             | Move to Standard edition. **Saves \$64,080.** The other \$22,640 stays.                   |
| **FixTrack work orders, service desk**            | 4         | \$5,660        | Us             | Move to PostgreSQL. **Saves \$5,660.**                                                    |
| **Enrollment and parent forms**                   | 2         | \$2,830        | Us             | Possible later. Not counted until we have reviewed the code.                              |
| **State reporting**                               | 4         | \$5,660        | Us             | Leave. About 140 procedures would be rewritten, and state submissions are at risk.        |
| **Cornerpost, PlanBridge, RouteWise, Papertrail** | 38        | \$53,770       | Vendors        | Nothing. None supports PostgreSQL. RouteWise is studying it and says not to budget on it. |
| **SubLine**                                       | 2         | \$2,830        | Vendor         | Ends when we move to SubLine’s hosting. Its fee, not yet quoted, replaces this.           |
| **Total**                                         | **66**    | **\$157,470**  |                | **\$69,740 (44%) can come off**                                                           |

#### 5. Do we need to buy anything for AI?

No. In 2026, 51 of 148 agencies (34%) were using vector search, the technique behind “search by meaning,” up from 9% in 2024. Only 17 of them were past the pilot stage. Of the 51, 27 use a database they already had, 19 use their application vendor’s, and 5 use a separate product. In our size group nobody uses a separate product.

None of our vendors asks us for a new database. Shelfmark’s version runs inside its current one, and is off unless we turn it on. Cornerpost and TrayCount run theirs in their own cloud, so the question there is whether districts are comfortable with how student data is used, not what we buy. SQL Server 2025 also includes these features at no added license cost to us.

#### 6. What we recommend, in order of priority

**FY27 (July 2026 to June 2027): get back into support, and earn the saving**

1\. **Upgrade what is out of support, starting this June.** TrayCount and the website come first and PlanBridge over the summer. Next are FixTrack and the service desk (to PostgreSQL) and monitoring, then Shelfmark by November 12.

2\. **Move the warehouse to SQL Server 2025 Standard by December 31, 2026.** This closes its support gap and leaves five months to fix problems before we give notice on the licenses. We will first confirm with the consortium that our Enterprise packs cover a Standard server until July 1, 2027.

3\. **Give notice by June 1, 2027 to lower the July 1 renewal.** Packs can be cut only once a year. Missing this date costs about \$70,000.

4\. **Reserve the Ledgerline slot by June 30, 2027.** The price is quoted only when we reserve, so we want to do this by winter, in time for FY29 budgeting.

5\. **Ask SubLine for its hosting quote in December, and move by June 2027.** Moving later means paying for its two packs through FY28.

6\. **Decide whether enrollment forms should move to PostgreSQL,** and apply the cloud default to anything new.

**FY28 (July 2027 to June 2028): take the saving, and prepare finance**

1\. **Prepare the Ledgerline move,** for a July 1, 2028 start. Our version ends the day before.

2\. **Move RouteWise to SQL Server 2022 in summer 2027,** ahead of October 12.

3\. **Renew at the lower pack count.**

4\. **Convert enrollment forms,** if approved, and give notice by June 1, 2028.

**FY29 (July 2028 to June 2029): finish finance, and start on SQL Server 2019**

1\. **Go live on Ledgerline Cloud on July 1, 2028** and drop Oracle support.

2\. **Upgrade the data API and rostering sync** by November 9, 2028.

3\. **Start replacing the seven SQL Server 2019 databases,** student information first. Cornerpost expects to support SQL Server 2025 from early 2027. The last must be done by January 8, 2030.

4\. **Move internal monitoring again** before May 2029.

**What this does to the license budget**

| **License budget**                                     | **FY27**      | **FY28**        | **FY29**                          |
|--------------------------------------------------------|---------------|-----------------|-----------------------------------|
| **SQL Server if nothing changes, at FY27 prices**      | \$157,470     | \$157,470       | \$157,470                         |
| **SQL Server as recommended, at FY27 prices**          | **\$157,470** | **\$84,900**    | **\$82,070**                      |
| **SQL Server if nothing changes, prices up 8% a year** | \$157,470     | \$170,068       | \$183,673                         |
| **SQL Server as recommended, prices up 8% a year**     | **\$157,470** | **\$91,692**    | **\$95,726**                      |
| **Oracle support, prices up 8% a year**                | \$10,894      | \$11,766        | \$0                               |
| **Not yet quoted, must be added**                      |               | SubLine hosting | SubLine hosting, Ledgerline Cloud |

The FY28 figure is 60 Standard packs, with SubLine already moved. FY29 is 58, with enrollment forms converted; if they are not, add two packs. Do not treat the Oracle line as a saving, because the Ledgerline subscription replaces it and could well cost more.

**Sources and assumptions**

RETX Data Platforms Survey, release 1.0 (unweighted; agencies that skipped a question are left out of its percentage). NESC database inventory, April 30, 2026. Business Services cost file, May 6, 2026. Application vendor statements, January to April 2026. Our industry notes, May 4, 2026, for support dates. License figures exclude staff time, servers and storage. They also leave out open-source support and Azure, which together cost \$17,620 in FY26. FY28 and FY29 assume no further growth. We have no processor-use figures, so we have not assumed that any server could run on fewer cores.
