# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Database\_Trends\_Briefing\_Spring\_2026.pptx

[Open the file](output/Database_Trends_Briefing_Spring_2026.pptx) · PowerPoint slides, 99 KB

**Slide 1**

Database trends and what they mean for us

Executive Committee briefing, Spring 2026 edition  
Denise Marquez, CIO  \|  March 26, 2026  
Internal use only. Includes WDTX member data and named companies that may not be shared outside Maumelle River.

*Speaker notes:* TIME: 15 seconds. The whole talk is about 13 minutes and leaves about 7 for questions.<br>SAY<br>Good morning. In September you told us two things: say more about what this means for us, and tell you whether our predictions came true. We have done both. We have also answered the questions you sent in.<br>IF TIME IS SHORT<br>Show slides 2, 6 and 7. They hold the answers, the support numbers and the dates.<br>HANDLING<br>WDTX allows its survey and roundtable comments, with company names, to be used inside member companies only. Please do not forward this deck outside.

---

**Slide 2**

We are about right on the trends, and late on retiring old versions

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

2

Peers = the 61 wholesale distributors with 1,000-4,999 employees in the January 2026 survey by our trade group, WDTX. We have about 2,150 employees. Same peer group as September.

| You asked | Short answer | Slide |
|---|---|---|
| Tamika: Are companies our size in the cloud? Are we late, early or about right? | About right. Just over a third run mostly in the cloud. 43% still run mostly in their own data center, as we do. We are slightly late on cloud reporting and a step behind on AI search. | 3, 5 |
| Joseph: What would leaving Oracle save? Is anyone our size doing it? | At most \$71,300 a year of the \$545,100 bill, before the cost of moving. The rest runs systems whose vendors require Oracle or charge for a new installation. Some peers are cutting back. Few plan to leave. | 4 |
| Joseph: What could hit us this year that is not in the budget? | Up to \$176,940 for paid support on two old products, SQL Server 2016 and IBM i 7.4. Upgrading on time avoids it. Cloud overruns are a smaller risk. | 7 |
| Willie: Do we need the \$140,000 vector database? | No. The item search we launched in January runs on a database that already includes the feature. We advise a small trial there. | 5 |
| Josiah: How many databases have lost vendor support, and how many will this year? | 1 of 45 production databases already has. 16 more will by November 12. Three of those run ordering, billing and store pricing. | 6 |

*Speaker notes:* TIME: about 1 minute 45 seconds.<br>SAY<br>Here are the short answers to what you asked.<br>Tamika, we are about right on the trends. A little late on cloud reporting, and a step behind on AI search. Where we really are late is our own housekeeping: old versions of database software that should have been replaced by now.<br>Joseph, leaving Oracle would save at most 71,300 dollars a year out of a bill of 545,100, and that is before the cost of moving. The surprises outside the budget could reach 176,940 dollars. We avoid that if we upgrade on time.<br>Willie, no, we do not need the 140,000 dollar product. The store complaints are real, though, and there is a cheaper way to work on them.<br>Josiah, one production database has no vendor support today. Sixteen more lose it by November 12.<br>You are not being asked to approve anything today.<br>IF ASKED: is there survey proof that we are late on old versions?<br>No. The survey does not ask about it. That is our own judgment, from our own list.<br>IF ASKED: how good is the survey?<br>61 companies our size answered. They choose to take part, and about 60 percent also answered the year before. Trust a trend that runs three or four years. Do not lean on a gap of two or three companies.<br>SOURCES<br>WDTX survey Q1, Q3, Q5 and Q9, 1,000 to 4,999 employee band. Inventory of March 13, 2026. Spend and renewals file.

---

**Slide 3**

Cloud: we are about right on databases and slightly late on reporting

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

3

Source: WDTX survey, 1,000-4,999 employees: 48, 52, 57 and 61 companies. The "where they run" question was reworded in 2025, so earlier years do not compare. Percentages may not add to 100.

A managed cloud database is one where the provider looks after the servers. Cloud, self-run means renting servers and looking after them yourself.

(chart)

(chart)

Are companies our size in the cloud?  
Partly. We are about right  
36% run mostly in the cloud and 59% have at least one managed cloud database. We have 4 of 45, plus 2 on cloud servers we run.

Where do they do their reporting?  
More in the cloud. We are slightly late  
Cloud leads by 28 companies to 25. Ours runs in Little Rock and serves about 310 people.

How solid is this?  
Cloud reporting: solid on direction, four years running. The lead itself is thin: three companies.  
Cloud databases: fair. Only two years can be compared.  
What it costs  
19 of 36 peers pay more than they planned. So did we: \$64,900 in 2025 against a budget of \$48,000, or 35% over.  
Our advice  
Use managed cloud for small new systems.  
Upgrade our warehouse where it is first. Then try one report area in the cloud, with a spending cap.

*Speaker notes:* TIME: about 1 minute 45 seconds.<br>SAY<br>Tamika asked whether companies our size are really in the cloud. Partly. Just over a third run mostly there. Own data centers are still the largest group at 43 percent, and that is where we are. Most peers have at least one managed cloud database, meaning the provider looks after the servers. So do we. We have four, up from one in September. That is why I say about right.<br>Reporting is different. Three years ago cloud was 15 percent of peers. Today it is 46 percent, and it has just passed in-house. We are slightly late there. The lead is only three companies, so this is no emergency.<br>One caution is cost. Half of peers on managed cloud pay more than they planned, and so did we. We were 35 percent over last year, because test copies were left running and storage grew.<br>So our advice is to keep cloud for small new systems. Upgrade the reporting warehouse where it sits, because its software loses support in July. Then try one report area in the cloud with a firm cap.<br>IF ASKED: why not go straight to the cloud before July?<br>There is not enough time. Tri-Lakes Hardware moved a smaller warehouse, 5 terabytes against our 6.8, and ran old and new side by side for five months. Its first full year cost 35 percent more than planned. With limits on queries it is now about 5 percent over.<br>IF ASKED: would cloud reporting save staff?<br>Tri-Lakes says it did not, and that nobody should promise it.<br>IF ASKED: is the cloud more reliable?<br>Not automatically. On October 29 an Azure network fault cut off our vendor portal and store audit app for about eight hours. The databases themselves stayed up.<br>SOURCES<br>Survey Q3: 2026 counts are 26 own data center, 6 hosted, 9 self-run cloud, 13 managed, 7 mixed, of 61. "Mostly in the cloud" is 9 plus 13, or 36 percent. Q3b: 36 of 61. Q7: 11 up to 20 percent over and 8 more than 20 percent over, of 36. Q9: 28 cloud, 25 in-house, 8 neither. Ours: 39 production databases in Little Rock, 4 managed and 2 on cloud servers we run.

---

**Slide 4**

Oracle: only \$71,300 of the \$545,100 bill is ours to change

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

4

Sources: WDTX survey, 1,000-4,999 employees (48, 52, 57 and 61 companies); WDTX roundtable, February 2026; Oracle 2026 renewal.

PostgreSQL is a free, open source database. The software costs nothing. Moving to it and getting support for it do.

(chart)

(chart)

Is anyone our size really leaving?  
Partly. Few plan to leave  
27 peers run it, the same count as in 2024. Of those, 8 plan to use it less and 3 to retire it. New work is moving to PostgreSQL.

What would we actually save?  
At most \$71,300 a year  
Nearer \$55,000 after PostgreSQL support, before the cost of rewriting about 140 program packages. Oracle may also reprice what stays.

What happened to a peer  
Gulf Plains Foodservice (2,600 employees) moved 11 of its own systems. It took 26 months, not 14, and saves \$310,000 a year, not \$480,000. Its warehouse and truck systems stayed on Oracle.  
How solid is this?  
PostgreSQL growth: solid, four years running.  
Savings: thin. 34 finished moves, all company sizes. Of 21 that moved systems they wrote, 9 saved what they planned. Of 13 that moved bought systems, 1 did.  
Our advice  
Use PostgreSQL by default for what we write. Leave bought systems on Oracle. Do not move VDB for the savings alone.

*Speaker notes:* TIME: about 2 minutes.<br>SAY<br>Joseph, the articles are half right. PostgreSQL is growing fast, from 31 percent of peers to 62 percent in three years. The Oracle line slopes down, but look at the count: 27 companies in 2024 and 27 now. The survey grew and Oracle did not. What we see is companies putting new work elsewhere.<br>On savings, most of the bill runs systems we bought. Lodestar, our warehouse vendor, supports only Oracle. RouteLine, for transportation, now also supports SQL Server, but would bill a switch as a brand new installation. The one Oracle system we wrote ourselves is vendor deals and billbacks, known as VDB. That is 71,300 dollars. Take off PostgreSQL support and it is nearer 55,000. Then we would have to pay for rewriting it, and Oracle could raise the price of what stays.<br>A company our size did this. Gulf Plains moved eleven of its own systems. It took 26 months, not 14, and it saves about two thirds of what it planned. In their words: "We didn't leave Oracle. We stopped adding to it." That is our advice too.<br>IF ASKED: what would the rewrite cost?<br>We do not have an estimate. As a yardstick, at 55,000 dollars a year a 275,000 dollar project takes five years to pay back.<br>IF ASKED: what about the 8 percent increase?<br>It has been 8 percent in each of the last two years. Before that it was 6 and 7. Another 8 percent would take 2027 to about 588,700 dollars.<br>IF ASKED: could we do it this year?<br>Not realistically. Oracle needs notice of any change by May 1.<br>IF ASKED: what if RouteLine moved?<br>Its Oracle support is 76,800 dollars a year. We have no quote for the new installation. It makes sense to look only if we were replacing or redoing that system anyway.<br>IF ASKED: is PostgreSQL really free?<br>The software is. We budgeted 48,000 dollars for support this year, and people who know it are in demand.<br>SOURCES<br>Survey Q1 and Q4 (of 27 peers on Oracle: 8 reduce, 3 retire, 14 hold, 2 increase). Q6, all sizes, any commercial database and not only Oracle: 21 moves of applications companies wrote and 13 of packaged ones. Among the 21, 9 saved what they planned. Vendor deals (71,300) and Little Rock warehouse (162,300) are on one Oracle order, OD-2014-0611, which is why Oracle could reprice. Our estimate for PostgreSQL support: 48,000 divided by the 9 servers we run ourselves is about 5,300 each. VDB would need three, or about 16,000 a year.

---

**Slide 5**

AI search: worth a small trial, without the \$140,000 database

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

5

Source: WDTX survey, 1,000-4,999 employees: 52, 57 and 61 companies; storage chart covers the 19 and 34 using it. Largest = 5,000 or more. WDTX roundtable.

Vector search finds items by meaning and not by exact words. A dedicated vector database is a separate product that does only this.

(chart)

(chart)

Are we behind?  
By a step  
34 of 61 peers run it or are piloting it. We do neither. The trial we proposed in September never started because nobody had time.

Do we need the \$140,000 product?  
No  
Our item search database already has the feature, switched off. Even among the 29 largest distributors, only 4 run a dedicated product.

What happened to a peer  
Cumberland Grocers (3,900 employees) bought a dedicated product in 2024 and turned it off in 2025. The database it already had searched 60,000 items just as well. Cleaning up item descriptions first took four months.  
How solid is this?  
Growth in AI search: fair, three years running.  
Leaving dedicated products: thin. 8 companies down to 6, and one story.  
Our advice  
Decline the offer (\$420,000 over three years). Fix item descriptions, then try it with a few stores. It needs a named business owner and protected time.

*Speaker notes:* TIME: about 1 minute 45 seconds.<br>SAY<br>Willie, the short answer is no to the product and yes to the problem.<br>AI search is real now. 23 percent of peers have it working, up from 9 percent a year ago, and another third are piloting it. We are a step behind. In September we said we would run a trial. We did not. Nobody had time. I would rather say that plainly.<br>But look at the right-hand chart. The growth is in databases companies already had. Dedicated products went from eight companies to six. The vendor says every major distributor will have one by next year. Among the 29 largest in the survey, four do today.<br>Cumberland Grocers bought one, turned it off last September, and got the same results from the database it already had.<br>We launched a new item search in January. It matches exact words only, but the feature for searching by meaning is there, switched off. So first we fix item descriptions, then we try it with a few stores. What we need is a business owner and protected time.<br>IF ASKED: what would the trial cost?<br>We have no estimate yet. There is no new product to buy. Expect some extra Azure charges and staff time. Cleaning up descriptions is the larger job.<br>IF ASKED: have we promised the vendor anything?<br>No. The vendor is Fathomly. Nothing has been promised.<br>IF ASKED: will this fix the store complaints?<br>We do not know yet. First we should collect the searches that fail. Some will turn out to be poor descriptions and not poor search.<br>IF ASKED: when would you reconsider?<br>If our trial shows that the database we own cannot do the job.<br>SOURCES<br>Survey Q5, Q5b and Q1. Dedicated products across all company sizes went from 19 to 15 while users of AI search went from 50 to 85. The survey does not follow the same companies each year, so we cannot say that two left. Fathomly quote of February 19, 2026: 140,000 dollars a year for three years.

---

**Slide 6**

Support: one database has none today, and 16 more lose it this year

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

6

Sources: database inventory, March 13, 2026; vendor support dates from the vendor watch log. Counts are active production databases. Software keeps running after support ends, but security fixes stop.

| Support ends | Software | Count | Production databases | How we fix it |
|---|---|---|---|---|
| Already ended<br>July 9, 2024 | SQL Server 2014 | 1 | Shelf tag and label print | Replace it. The print vendor is out of business |
| April 30 | MySQL 8.0 | 3 | Member portal content, learning management, weekly ad and recipe site | Free upgrade |
| July 14 | SQL Server 2016 | 9 | PriceBook (retail pricing), reporting warehouse and its report server, register sales collector, time and attendance, document imaging, fleet maintenance, credit and collections, produce inspection | Upgrade. New version is already paid for. Or buy paid support |
| September 30 | IBM i 7.4 | 2 | Order entry, billing, member accounts, purchasing (LRPROD); retail host pricing, store accounting (LRRETL) | Upgrade to 7.5 or 7.6. Or buy paid support |
| November 12 | PostgreSQL 14 | 2 | Fleet tracking feed, dock appointments | Free upgrade |

For the audit report  
As of March 13, 2026: 1 of 45 production databases is unsupported. If nothing changes, 17 of 45 (38%) will be by November 12. Counting standby and test copies: 1 of 91 today, 29 of 91 by then.

Which would hurt  
The three systems in bold. If one fails, ordering, billing or store pricing can stop within a day. Nine of the others become serious after a day or two. The other five can wait a week.

*Speaker notes:* TIME: about 1 minute 30 seconds.<br>SAY<br>Josiah, here is your number. Of 45 production databases, one has already lost vendor support. Sixteen more lose it between April 30 and November 12. If we did nothing, that would be 17 of 45.<br>Losing support does not mean a system stops. It means security fixes stop, and nobody at the vendor has to help us if it breaks.<br>Three would hurt most, and they are in bold: order entry and billing, retail host pricing, and PriceBook. If one of those goes down, we feel it the same day.<br>The first date, April 30, is five weeks away. Those three are free upgrades.<br>The one already out of support prints shelf tags. The vendor has gone out of business, and a rewrite was requested in 2024. That needs a decision from the business as well as from IT.<br>The upgrade plan is coming to me separately.<br>IF ASKED: did we buy paid support for the one that has ended?<br>No. It is offered until July 2027, and we did not buy it.<br>IF ASKED: are we worse than other companies?<br>We cannot tell. The survey does not ask.<br>IF ASKED: what comes after this year?<br>SQL Server 2017 on October 12, 2027, with four production databases. One is the EDI translator, which is also same-day critical.<br>IF ASKED: what about SQL Server 2019?<br>Still supported to January 2030. It has had security fixes only since February 2025, so it is not in the count.<br>FOR THE AUDIT REPORT<br>Use the counts on this slide. Please do not quote WDTX or name other companies in a report that could leave the company.<br>SOURCES<br>Inventory of March 13, 2026, active rows only. Two retired systems are left out. All active copies, including standby, test and development: 91. Affected: SQL Server 2014, 1. MySQL 8.0, 4. SQL Server 2016, 15. IBM i 7.4, 5. PostgreSQL 14, 4. Total 29. "Would hurt" uses the importance levels in the inventory: 3 at level 1, 9 at level 2, 5 at level 3.

---

**Slide 7**

Coming up: as much as \$176,940 outside the budget, and six dates to plan

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

7

Nothing here needs approval today. Deadlines in the first column come from vendors and contracts. "Decide by" dates are our suggestion. Sources: renewals file, vendor watch log.

| Deadline | What you will need to decide | Decide by | Money | Our advice today |
|---|---|---|---|---|
| May 31<br>Oracle renewal | Whether to change anything. Oracle needs 30 days notice | May 1 | \$545,100<br>In budget, up 8% | Renew as it is |
| July 14<br>SQL Server 2016 support ends | Whether to pay for an extra year on systems not yet upgraded | Mid-June | Up to \$138,440<br>Not in budget | Upgrade first, pay only for stragglers. The warehouse is \$83,840 of this |
| September 30<br>IBM i 7.4 support ends | When order entry and billing can be down for the upgrade, or pay to extend | End of July | Up to \$38,500<br>Not in budget | Upgrade before the date |
| October 1<br>Cyber insurance renewal | Shelf tag printing: pay to replace it, or accept the risk in writing | September | No estimate yet<br>Not in budget | Replace it. Two peers had to list unsupported databases for insurers |
| Fall<br>2027 budget | Whether to fund a capped trial of cloud reporting | October | No estimate yet | Yes, if the warehouse upgrade is done |
| December 31<br>Microsoft agreement ends | Length and size of the next agreement. It covers SQL Server, Azure and Office | November<br>Talks start August | Amount not known yet | Avoid a large cloud commitment before the trial reports |

Also watch Azure. We budgeted \$84,000 for 2026. If it runs 35% over again, as in 2025, that is about \$30,000 more. The \$176,940 is \$138,440 plus \$38,500, and covers the first year of each.

*Speaker notes:* TIME: about 1 minute 45 seconds.<br>SAY<br>Nothing here needs your approval today. I want you to hear it from us now.<br>Two items are not in the budget: up to 138,440 dollars for SQL Server 2016, and up to 38,500 for IBM i. Together that is 176,940. Both are optional. We pay only if we are late.<br>The warehouse is the big piece, at 83,840 dollars. Paying does not solve that one for long, because our report tool drops the old version this fall.<br>By mid-June I expect to come back and tell you which systems will miss July 14, if any. By the end of July we need to agree when order entry and billing can be down for an upgrade. Willie and Joseph, that affects both of you.<br>In September, shelf tag printing: replace it, or accept the risk in writing.<br>In the fall, two linked choices: a small trial of cloud reporting in the 2027 budget, and the next Microsoft agreement. We should not sign up for a lot of cloud before we know what we need.<br>IF ASKED: what does the 138,440 cover?<br>The first year only, for the nine production servers: 83,840 for the warehouse and 54,600 for the other eight. PriceBook alone would be 10,920. We buy it only for servers that are still on the old version.<br>IF ASKED: is upgrade work in these numbers?<br>No. New SQL Server versions are covered by what we already pay Microsoft. Staff time and any outside help are not in these figures.<br>IF ASKED: what does the insurance item mean?<br>Two companies at the winter roundtable were asked by their insurers for a list of unsupported databases. Ours has not asked. We do not know whether it would change the premium.<br>IF ASKED: is the Oracle bill a surprise?<br>No. 545,100 dollars is in the budget. If you want any change this year, we must tell Oracle by May 1.<br>SOURCES<br>Renewals and quotes sheet. Reseller quote 2026-0388: 8 Enterprise packs at 10,480 and 20 Standard packs at 2,730. IBM partner estimate: 38,500. Azure: 84,000 times 35.2 percent is about 29,600. Deltaform notice of January 22, 2026.

---

**Slide 8**

Our positions: four moved and three stayed

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

8

Adopt = use by default.  Trial = one or two real uses, with a limit.  Watch = follow it, spend nothing.  Hold = do not start.  Arrows mark positions that moved.

| Trend | Sept. | Now | Why it moved, or did not | We would change this if |
|---|---|---|---|---|
| PostgreSQL for applications we write | Trial | ▲ Adopt | Both tests met. A second administrator finished training in January. Lot traceability has run 20 months with no major outage | We drop back to one trained administrator, or have a major outage (then Trial) |
| Managed cloud databases | Trial | Trial | Test not met. We needed to finish within 10% of budget. 2025 finished 35% over | Azure database spend finishes 2026 within 10% of its \$84,000 budget (then Adopt) |
| Cloud data warehouse or lakehouse | Watch | ▲ Trial | Either test was enough and both were met. More peers report from the cloud, and our warehouse (MRDW) must leave SQL Server 2016 | The trial stays within its cap for six months (then Adopt) or goes 20% over (then Watch) |
| Vector search inside a database we own | Watch | ▲ Trial | Both tests met. It now ships in databases we run or are licensed for, and Willie raised the store need | Stores find items measurably more often (then Adopt) or do not (then Watch) |
| Dedicated vector database | Trial | ▼ Hold | Test met. Peers using one fell from 8 to 6 while AI search grew. Our own trial never started | Our trial shows the database we own cannot do the job (then Trial) |
| Moving packaged applications off Oracle | Hold | Hold | Half met. RouteLine now supports SQL Server but bills it as a new installation. Lodestar still requires Oracle | Lodestar supports another database, or RouteLine is being replaced anyway, and the numbers work |
| Db2 for i (LRPROD) | Watch | Watch | Neither test met. One version loses support September 30. The platform has newer versions with no end date | IBM sets an end for the platform, or we can no longer staff it |

*Speaker notes:* TIME: about 1 minute.<br>SAY<br>This is the same table as September, with a column for what changed. In September we wrote down what would change our minds, and we have held ourselves to it.<br>Four moved. PostgreSQL is now our default for systems we write, because both tests were met. Cloud reporting and AI search in a database we own move up to a trial. The dedicated AI database moves down to Hold. In September we proposed trying one. The evidence went the other way, so we changed our minds.<br>Three stayed. Managed cloud stays at Trial because we missed the budget test by a wide margin. Bought systems stay on Oracle. The IBM platform stays at Watch. The September 30 date is for one version and not for the platform.<br>IF ASKED: does moving to Trial mean you are spending money?<br>Not yet. Trial means we would support one small, capped use. The cloud reporting trial would come to you with the 2027 budget.<br>IF ASKED: did Willie's question really count as a business request?<br>We treated it as one, because he passed on a store complaint. The trial still needs a named owner. Member Services owns the item search today.<br>IF ASKED: is two trained people enough for PostgreSQL?<br>It is the minimum. Four of the nine companies at our roundtable table have a PostgreSQL job open, two of them for more than six months. If we lose one person, we go back to Trial.<br>IF ASKED: what about IBM skills?<br>Nobody at the roundtable table plans to replace this platform in the next two years. Three said their last RPG programmer retires within five. We should put our own number on that before fall.<br>SOURCES<br>September 18, 2025 positions table. Vendor notices: RouteLine November 6, 2025 and Lodestar February 3, 2026. Azure actual 64,900 against a budget of 48,000.

---

**Slide 9**

Last September we made six predictions: four right, two wrong

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

9

Source: WDTX survey, January 2026, 61 companies with 1,000-4,999 employees; Microsoft and Oracle announcements.

| No. | What we predicted | What happened | Result | What we take from it |
|---|---|---|---|---|
| 1 | PostgreSQL in production at more than 55% of peers | 62% (38 of 61), up from 51% | Right | Moving faster than we thought |
| 2 | At least 20% of peers run or pilot a dedicated vector database | 10% (6 of 61), down from 14% | Wrong | We had the direction wrong. Peers used what they already had. We have dropped our own plan to try one |
| 3 | SQL Server 2025 released by year-end with vector search built in | Released November 18. One part, the fast index, is still a preview | Right | Usable for small trials |
| 4 | More peers report mainly from the cloud than in-house | 46% against 41% (28 companies to 25) | Right | Only just. A few different answers would reverse it |
| 5 | Managed cloud is the main home for at least 25% of peers | 21% (13 of 61), up from 14% | Wrong | Right direction, too fast. Companies our size are moving carefully |
| 6 | Oracle keeps its December 2029 support date for version 19c | Date unchanged | Right | No Oracle deadline is pushing us |

*Speaker notes:* TIME: about 45 seconds.<br>SAY<br>Four right, two wrong.<br>The miss that matters is number two. We thought dedicated AI databases would grow to 20 percent of peers. They fell to 10. We had the direction wrong, and it was behind our September advice to try one. That advice is withdrawn.<br>Number five was right on direction but too fast. Managed cloud went from 14 to 21 percent, not 25.<br>Number four was right, but only by three companies. I would not make much of it.<br>IF ASKED: is number three fully right?<br>SQL Server 2025 came out on November 18 with vector search built in. The index that makes it fast on large data is still labeled preview. We count it as right because the prediction was about release.<br>SOURCES<br>Survey Q1 (38 of 61), Q5b (6 of 61, the same measure as the 8 of 57 in September), Q9 (28 and 25 of 61), Q3 (13 of 61). Vendor watch log.

---

**Slide 10**

Five new predictions to check in September

Maumelle River Wholesale Grocers  \|  Data Platforms  \|  March 2026  \|  Internal use only

10

The WDTX survey runs each January, so none of these depend on it. Survey predictions return in the spring edition. How sure = our own judgment, not a calculation.

| No. | By September 1, 2026 | How sure | How we will check | Why it matters |
|---|---|---|---|---|
| 1 | Lodestar will still support only Oracle for our warehouse and labor systems | Very<br>(90%) | Lodestar's list of supported databases | It decides 73% of the Oracle bill |
| 2 | At least one SQL Server 2016 system will have missed July 14 and be on paid support | Fairly<br>(70%) | Database inventory and the Microsoft invoice | It would be a cost outside the budget |
| 3 | Azure database spend through August will be within 10% of the budget for those months | Somewhat<br>(60%) | Finance's spend file. Eight months of budget is \$56,000 | Tells us if we have cost under control |
| 4 | Our cyber insurer will ask for a list of unsupported databases | Somewhat<br>(60%) | October 1 renewal questionnaire | Two peers have been asked already |
| 5 | A trial of item search by meaning will be running with at least one group of stores | Even odds<br>(50%) | Item search service, and the name of its business owner | The last trial never started |

*Speaker notes:* TIME: about 45 seconds, then questions.<br>SAY<br>Five new ones, all things we can check in September. This time we have said how sure we are.<br>Number two is uncomfortable. We think at least one of the nine SQL Server 2016 systems will miss the July date. We would like to be wrong. Number five is even odds, because the last trial never started. A named owner would improve those odds more than anything else.<br>So please take three things away. We are about right on the trends. The risk this year is old versions, and upgrading on time keeps it out of the budget. And I will be back in June with what is left.<br>I am happy to take questions.<br>IF ASKED: why expect to miss July 14?<br>It is a forecast and not a plan. It is under four months for nine systems. Four of them are bought software, and for three of those we have no word on file from the vendor about which newer versions they support. Most database moves in the survey ran late. Those were moves to a different database, which is harder than an upgrade, so treat that as a hint only.<br>SOURCES<br>The Azure check is eight twelfths of 84,000 dollars, or 56,000. Within 10 percent means between 50,400 and 61,600. Lodestar systems are 397,000 of the 545,100 dollar Oracle bill, or 73 percent.
