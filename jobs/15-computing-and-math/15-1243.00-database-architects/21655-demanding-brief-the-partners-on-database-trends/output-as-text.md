# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Databases\_briefing.docx

[Open the file](output/Databases_briefing.docx) · Word document, 223 KB

To: Janice Knight, Randy Robinson, Gabriel Singh From: Wei Hill August 26, 2026, for the partners' meeting on August 28

PostgreSQL is where many new systems now start. But companies already on SQL Server are mostly staying, and most of our clients have to. The "three quarters are on Postgres" slide rests on one survey that changed its question. Asked the same way as before, PostgreSQL went from 17% to 26% in four years, and SQL Server from 41% to 38%.

The trend that decides our next two years is a different one: **clients want their own copy of their data, every day.** Since January 2025 that is the main reason we lost 10 enquiries worth \$371,000 a year in fees, and all 12 enquiries still open want it. I am about 90% sure of this one.

| **Something urgent that nobody has raised.** Microsoft stopped supporting SQL Server 2016 on July 14. Two of our servers, S1 and S2, run it. Twelve clients on our newer contract wording, paying \$612,100 a year (half our fees), were owed written notice by August 13. I can find no sign that it went. **From October 12 each of them can take 10% off its monthly fee and leave on 15 days' notice.** We can be clear by October 4 if we start next week. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **You asked**                               | **My answer**                                                                                                                                                                                                                                                                                                                                      | **How sure** |
|---------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Does Randy's line go in the October letter? | **No, please don't sign it.** 22 of our 33 clients, paying 84% of our fees, work in CoreLedger. It does not run on PostgreSQL and has no plans to before 2029. Promise nightly data instead; wording is on page 4. Randy is right about the Microsoft bill, though: it can fall from \$75,000 to about \$30,000 a year without leaving SQL Server. | Certain      |
| Gabriel's photo search                      | **Try the button, skip the \$18,000 contract.** A PostgreSQL server we already run can do the searching. A trial on one client's photos takes about 40 hours and \$500, done by the end of March.                                                                                                                                                  | Fairly sure  |
| What do we tell Carlos?                     | **Yes to what he needs.** Yesterday's data each morning, complete, sample IDs kept as text, with a document explaining every column. We send Parquet files, which he says his group can read. He doesn't need Iceberg.                                                                                                                             | Very sure    |
| How did Tyler's 2023 calls turn out?        | One right, one half right, three not. His advice was better than his forecasts. See page 5.                                                                                                                                                                                                                                                        |              |

**What we do, in order**

1.  **By October 12:** get S1 and S2 off SQL Server 2016.

2.  **By November 12:** upgrade our PostgreSQL server, whose version also runs out of support.

3.  **By January 15:** nightly data live for Tintic Ridge, before Carlos renews on January 31. The other five clients who have asked follow by April.

4.  **By March 31:** the photo search trial.

5.  **By April 30:** S1 onto the cheaper SQL Server edition, saving about \$3,300 a month.

6.  **By September 30, 2027:** every CoreLedger client on its next release.

This takes 608 of our 620 spare hours and \$27,100 of the \$45,000, including \$12,000 held back for outside help. **We leave alone** a separate vector database, an Iceberg lakehouse and moving more databases to PostgreSQL. A SOC 2 security report is worth having, but it waits for 2028.

**What I need:** the overdue notices sent now, without waiting for Friday. On Friday, agreement that S1 and S2 take nearly all our spare time until October 12, and a yes to the plan above.

#### 1. What is coming at us that nobody raised

##### SQL Server 2016 has run out, and our contracts notice

Since 2023 our contracts promise to run client data only on versions the publisher still issues security updates for (section 6.2). Microsoft's last free updates for 2016 came out on July 14. S1 and S2 hold 19 databases for 18 clients. They are running well, as Luis says. They just won't be patched again.

| **Who**                 | **Clients** | **Fees a year** | **What the contract gives them**                                                   |
|-------------------------|-------------|-----------------|------------------------------------------------------------------------------------|
| On S1, 2023 wording     | 7           | \$456,600       | Notice by August 13. From October 12: 10% credit, and can leave on 15 days' notice |
| On S2, 2023 wording     | 5           | \$155,500       | The same                                                                           |
| On either, 2019 wording | 6           | \$258,800       | Only our "commercially reasonable efforts". I would write to them too              |

The twelve include Keg Mountain, listed on the 2019 form but amended in 2024. They do not include Wah Wah, who never signed the new one. The credits come to \$5,101 a month. The larger risk is Tintic Ridge, Confusion Range, Sheeprock and Keg Mountain, who all renew between November 30 and January 31.

##### How we fix it

- **Send the notices now.** Suggested core wording: "Microsoft ended support for the version of SQL Server that holds your data on July 14, 2026. We will move your data to a supported version by October 12, and will agree a test date with you. This notice was due by August 13; we are sorry it is late." Have our lawyer read it first. Carlos should get his before our answer about his data.

- **S2 first, September 19 to 20.** Move its eight databases onto S4, which runs a supported version (2019) and averaged 5% busy in July. Then close S2. That saves \$12,500 a year and gives us a rehearsal.

- **S1 next, October 3 to 4,** to SQL Server 2022, with October 10 to 11 in reserve. Not to 2025: today's CoreLedger won't run on that. The next release will, but it is planned for November 17.

- **Have a fallback.** Microsoft sells paid extended updates for 2016, and our contract accepts them. I have no price. Luis should ask Peakline this week.

The catch is time. This is six months of our spare hours in six weeks, so nearly everything else waits. If we fall behind, I would spend the \$12,000 held back on an outside database administrator. If S1 alone were two months late, credits would cost about \$7,600, on top of the fees of anyone who left.

##### Two things to check this week

- **Our Microsoft licence.** As I understand the rules, the monthly licence we rent through Peakline has not been allowed on Amazon's servers since October 1, 2025. Ours are all on Amazon. Please have Peakline answer in writing. If I'm right, we switch to the licence Amazon offered Luis in February, for about \$200 a month more as we stand, and take advice on the months since.

- **Whether our patches took.** The server register shows older builds than Luis's July patching would leave. Probably the register is stale, but he should look.

##### Also on the way

**PostgreSQL 14** on our server G1 runs out on November 12, so open source has the same clock. It holds our two pilot clients, both on 2023 wording. **SOC 2:** four lost enquiries since April 2025, worth \$138,500 a year, wanted this independent security report; none asked before that. **CoreLedger's own hosting partner** has beaten us three times since 2023, once by bundling the licence. I have no fix for that one, but we should watch it.

#### 2. Which trends are real

The "three quarters are on Postgres" figure in the keynote, Halvorsen Pratt, Pelorus and IDMF is **one survey, not several.** Halvorsen took it from Pelorus, and Pelorus took it from IDMF. Pelorus sells PostgreSQL hosting. It paid for the survey's outreach and supplied 343 of the 1,127 responses.

The question also changed. In 2022 people named their one main database, and 17% said PostgreSQL. The 75% counts anyone using it anywhere. I went back to the raw answers, kept the question the same, and counted each member organization once:

(picture: Two line charts. As published, PostgreSQL goes from 17% in 2022 to 75% in 2026 and SQL Server from 41% to 29%. Asked the same way of the same member list, PostgreSQL goes from 17% to 26% and SQL Server from 41% to 38%.)

Share of organizations. Right: main production database, IDMF member list, one answer per organization (548, 574 and 537 organizations).

So PostgreSQL's growth is real, but it has reached 26%, not 75%. SQL Server's three-point slip is within the survey's margin of error. **Planning to leave is not leaving:** of 95 members who told the survey they would move off SQL Server within two years, 12 had. **In mining,** 10 of PostgreSQL's 12 answers came from Pelorus's own list. Among the 14 mining members, none has it as the main database and eight have SQL Server.

| **Trend**                                  | **Real?**                                                                      | **Sure** | **What it means for us**                                   | **I'd change my mind if**                                   |
|--------------------------------------------|--------------------------------------------------------------------------------|----------|------------------------------------------------------------|-------------------------------------------------------------|
| New systems start on PostgreSQL            | Yes: 31% to 49% of members' new systems since 2022                             | 90%      | Start new portal-only clients on it                        | A new portal client needs CoreLedger                        |
| SQL Server shops moving off it             | Mostly not: 99 of 113 still there after four years                             | 85%      | Stay where CoreLedger needs it                             | CoreLedger announces a PostgreSQL version                   |
| Clients want their own copy of their data  | Yes: 10 of this year's 15 enquiries, against 2 of 23 in 2023                   | 90%      | Build the nightly drop. Our biggest chance of new work     | The first three clients switched on aren't using it by July |
| Open formats (Parquet, Iceberg)            | Files, yes: 16% to 31% of members in two years. Iceberg itself, not for us yet | 80%      | Send Parquet. Iceberg is built on it, so nothing is wasted | A client can't load plain files                             |
| Vector search                              | Yes, inside the database people already have (24%). Separate products: 6%      | 85%      | Try it on our own server                                   | The trial works but is too slow there                       |
| Proof of security (SOC 2)                  | Yes, and growing                                                               | 75%      | Next in line. Decide July 2027                             | A current client asks, or we lose two more                  |
| Support ends and licence prices rise       | Yes, for every product                                                         | 95%      | Keep a dated list, and look at it each quarter             | Nothing I can foresee                                       |
| Renting managed databases                  | Yes for others                                                                 | 65%      | Look again when a server next needs replacing              | We lose a person from the team                              |
| AI helpers for database staff              | Yes, modestly                                                                  | 70%      | Use what comes with our tools. No budget                   | One saves real hours on support                             |
| Distributed SQL, all-in-one engines, graph | Not for us                                                                     | 95%      | Nothing. Our busiest server peaks at 238 requests a second | We grow many times over                                     |

"Sure" is my own estimate that the call will still look right at the end of 2027.

#### 3. Randy's question: every client on PostgreSQL by the end of 2027?

No. CoreLedger is the reason for 22 clients, and no amount of work on our side changes it. For the rest, it does not pay:

- **Hours.** The two pilots were planned at 60 hours each and took 208 and 164. At the second one's pace, the six databases on S4 need 984 hours. We have 620 for everything.

- **Money.** Emptying S4 would save at most \$12,500 a year and cost about \$90,500 of our time: seven years to pay back. Closing S2 saves the same amount in work we have to do anyway.

- **Where the savings really are.** S1 is 72% of the Microsoft bill because it needs the Enterprise edition. SQL Server 2025 puts the three features we bought that for into the Standard edition. With S2 closed and S1 on Standard, the bill falls from \$75,300 to between \$28,500 and \$33,600 a year, depending on whose licence we use.

- **Where PostgreSQL does fit.** New clients who only need our portal can start on it, once G1 is upgraded. That is the part of the trend that is real for us.

Randy's nine lost enquiries and his \$327,500 are both correct. PostgreSQL came up in all nine, but it decided **one**: Currie Hills, whose policy bars Microsoft servers. Five wanted their own data out, two went on price and one needed SOC 2. Of the five, Cobre Siding told us "you can host it on anything, we need the files". Kinsley Draw went to a host that runs SQL Server.

(picture: Bar chart of enquiries that ended since January 2025, by main reason. Could not get at their own data: 10, \$371,000. Price 6, their side 6, SOC 2 report 4, on-site 2, would not have SQL Server 1, CoreLedger host 1, too small 1.)

Enquiries from January 2025 to July 2026 that ended without a contract, by main reason (my reading of the log), with fees a year. We won none in that time, and 12 are still open.

[TABLE]

#### 4. Gabriel's photo search

You said you don't care what it runs on, and that makes this cheap. Finding similar photos means turning each one into a list of numbers and looking for the nearest lists. All 1.34 million of our core photos would come to about 4 GB, which G1 can hold, using a free add-on to PostgreSQL. The separate product would cost about \$40,000 in its first year, counting 240 of our hours. The "71% growth" is from a tiny base: those products are 0.3% of the database market.

I suggest Beaver Lake Copper, with its permission: 19,700 photos, and it chose us partly for the photo viewer. Photos featured in two of the last four clients we won, so it is worth trying, though no prospect has yet asked for search. **Pass mark:** you and their geologist each pick 25 photos, and on average at least six of the ten results are ones you would have wanted. If it passes, I would guess another 60 to 100 hours to put it in the portal properly.

#### 5. What we tell Carlos

He asked for something simpler than Iceberg, and it is already on our ideas list: a nightly drop of files into the client's own storage, with a written schema. CoreLedger permits it. It works whatever database we run. At 41 million assay rows, his is not a large job.

[TABLE]

**Price.** The current contract gives him one free copy a month, so nightly is new. I would include it in the renewal at Tintic Ridge, our biggest account, and have you set a price for everyone else. The build is about \$13,800 of our time plus \$2,400 a year. The 12 open enquiries average \$30,750 a year each, so one signature would bring in about twice that.

**What it won't do.** It gives people files, not a login. Of the 10 enquiries we lost over data, files would clearly have answered six. Four wanted to query directly. Loading the files into their own tool may be enough; let's ask Dolly Varden and Tempiute, who are open now and want the same. Show the September sample to Chief Range, Goldstrike and Delamar Flat too. Janice asked Chief Range to wait until October.

#### 6. How Tyler's 2023 calls turned out

| **His call**                                                  | **Verdict** | **What happened**                                                                                                                  |
|---------------------------------------------------------------|-------------|------------------------------------------------------------------------------------------------------------------------------------|
| SQL Server fades: main database for under one in four by 2026 | Not yet     | 38% of members, or 29% on the published figure. He was right about where new systems would go.                                     |
| Everyone needs a separate vector database                     | Half right  | Vectors arrived: 30% of members now store them. They went into databases people already had. Separate products fell from 8% to 6%. |
| Open source means no licence surprises                        | No          | Redis, a popular open source database, changed its licence in 2024. The call does hold for PostgreSQL, which no one company owns.  |
| Clients wanting their own data is a passing thing             | No          | Two of 23 enquiries in 2023, 10 of 15 this year. This is the miss that has cost us most.                                           |
| Requests for a server at the mine go away                     | **Right**   | Six in 2023, then three, then two, and none so far this year.                                                                      |

What he told us to **do** was sound: try one or two portal databases on PostgreSQL, hold off on vectors, and leave the CoreLedger databases where they were. The pilots are the only reason we know the real cost of Randy's plan. He also wrote calls we could check, so I have copied that. Page 3 says what would prove me wrong.

#### 7. The plan to the end of 2027

In the order we would start them. Hours are from the ideas list where it has them; the starred ones are my estimates.

|     | **What**                                                                                                                               | **Done by**  | **Hours** | **Cash**     | **Who leads** |
|-----|----------------------------------------------------------------------------------------------------------------------------------------|--------------|-----------|--------------|---------------|
| 1   | S1 and S2 off SQL Server 2016                                                                                                          | Oct 12, 2026 | 230       | \$6,000      | Luis          |
| 2   | G1 to a supported PostgreSQL, on a new server                                                                                          | Nov 12, 2026 | 24\*      | \$300\*      | Luis          |
| 3   | Nightly data drop: build, sample by September 30, Tintic Ridge live                                                                    | Jan 15, 2027 | 150       | \$2,800      | Wei           |
|     | Switch on for all six who asked, 8 hours each: Tintic Ridge, then Confusion Range, Sheeprock, Silver Island, Stockton Bar, Beaver Lake | Apr 30, 2027 | 48        |              | Wei, Tyler    |
| 4   | Photo search trial, one client                                                                                                         | Mar 31, 2027 | 40\*      | \$500\*      | Tyler         |
| 5   | S1 to SQL Server 2025 Standard, with CoreLedger 9.2. Pays for itself in about four months                                              | Apr 30, 2027 | 90\*      | \$5,500\*    | Luis          |
| 6   | CoreLedger 9.2 for the other 13 databases. Fixes for 9.1 stop on November 30                                                           | Sep 30, 2027 | 26\*      |              | Tyler         |
|     | Held back for outside help, if October or S1 overruns                                                                                  |              |           | \$12,000\*   |               |
|     | **Total, against 620 hours and \$45,000**                                                                                              |              | **608**   | **\$27,100** |               |

**There is almost no slack in hours,** and our pilots ran to about three times their estimate. If we overrun, the photo trial slips first, then the last of the switch-ons. New clients need about 8 hours each to switch on, and I would happily bump something for that. The savings from S2 and S1 are extra; I have not counted them in the cash.

##### What we leave alone

- **A separate vector database, and an Iceberg lakehouse.** The lakehouse was my idea: 460 hours and \$26,000 a year for something no client needs yet.

- **Moving the S4 databases to PostgreSQL.** New portal-only clients start there instead, once G1 is upgraded.

- **Single sign-on for the portal.** Fine idea, but no enquiry has asked for it.

- **SOC 2, until 2028.** At 280 hours and \$34,000 it doesn't fit beside items 1 to 3, and lost enquiries say the data drop matters more. Decide in July 2027, when the S1 saving could help pay for it. The auditor's quote lapses on December 31, so expect a new one.

##### What I am least sure of

- **Whether the drop wins clients.** I know why people say they left, not that they would have stayed. The lost fees are not money we were owed. If none of the 12 open enquiries has signed by June, we should ask what else is wrong. Price lost us six.

- **CoreLedger 9.2 arriving on time.** If it slips, so does item 5, at about \$3,300 a month. Nothing else in the plan depends on it until late 2027.

- **Facts from outside the folder.** Support dates, what SQL Server 2025 Standard includes, the Amazon licence rule and the Redis change are from my own knowledge. The workbook lists each one to check before we quote it to a client.

- **The contract reading.** I have seen section 6 only. Our lawyer should confirm the dates and whether the notice did go out late.

Every figure here is in the workbook, "Databases_briefing_figures.xlsx". Its first sheet lists the main numbers, the page each one is on and where it was worked out.

## Databases\_briefing\_figures.xlsx

[Open the file](output/Databases_briefing_figures.xlsx) · Excel workbook, 395 KB

**Sheet: Start here**

| Databases briefing, August 26, 2026: figures worked out |   |   |   |   |
|---|---|---|---|---|
| Find the number from the Word document in column A, then follow it to the sheet named in column D. Every value in column B is live. |   |   |   |   |
| Number in the Word document | Value | Page | Sheet | How it is worked out |
| PostgreSQL as main database, like for like, 2022 | 0.1734 | 1, 3 | Survey, section A | Members only, one response per organization |
| PostgreSQL as main database, like for like, 2026 | 0.2607 | 1, 3 | Survey, section A | Same |
| SQL Server as main database, like for like, 2022 | 0.4124 | 1, 3 | Survey, section A | Same |
| SQL Server as main database, like for like, 2026 | 0.378 | 1, 3, 5 | Survey, section A | Same |
| Published 2026 figures: PostgreSQL used anywhere | 0.7533 | 1, 3 | Survey, section B | Question 7a, new in 2026, all responses |
| PostgreSQL main, sponsor's contact list | 0.6647 | 3 | Survey, section B | 343 responses supplied by Pelorus |
| New systems choosing PostgreSQL, 2022 | 0.3127 | 3 | Survey, section E | Members that started a new system |
| New systems choosing PostgreSQL, 2026 | 0.4866 | 3 | Survey, section E | Same |
| SQL Server members planning to move | 0.33 | 3 | Survey, section C | Published as 43% |
| Planned to move and did, two years on | 12 | 3 | Survey, section C | Out of 95 member organizations |
| On SQL Server in 2022, still on it in 2026 | 99 | 3 | Survey, section C | Out of 113 member organizations that answered both times |
| Mining members with PostgreSQL as main database | 0 | 3 | Survey, section D | Out of 14; SQL Server has 8 |
| Deliver open-format data, 2024 | 0.1568 | 3 | Survey, section E | Like for like |
| Deliver open-format data, 2026 | 0.3054 | 3 | Survey, section E | Like for like; published as 39% |
| Store vectors in the database they already have | 0.2402 | 3 | Survey, section E | Like for like |
| Run a separate vector database | 0.0615 | 3, 5 | Survey, section E | Like for like; 8% in 2024 |
| Clients owed notice on SQL Server 2016 | 12 | 1, 2 | Support clock, section C | 2023 wording, database on S1 or S2 |
| Their fees a year | 612100 | 1, 2 | Support clock, section C | Sum from the register |
| Share of all our fees | 0.5039 | 1, 2 | Support clock, section C | Over \$1,214,700 |
| Credit each month from October 12 | 5100.83 | 2 | Support clock, section C | 10% of their monthly fees |
| Clients on CoreLedger, who cannot move | 22 | 1, 4 | Postgres case, section A | At least one CoreLedger database |
| Their share of our fees | 0.837 | 1, 4 | Postgres case, section A |   |
| Pilot hours, first move | 208 | 4 | Postgres case, section B | Planned at 60 |
| Pilot hours, second move | 164 | 4 | Postgres case, section B | Planned at 60 |
| Hours to move the six S4 databases | 984 | 4 | Postgres case, section C | At the second pilot's rate |
| Years to pay back | 7.2462 | 4 | Postgres case, section D |   |
| Fees on Randy's nine | 327500 | 4 | Randy's nine |   |
| of which lost over data access | 5 | 4 | Randy's nine | Worth \$197,500 a year |
| Lost over data access since January 2025 | 10 | 1, 4 | Enquiry totals, section B |   |
| Fees on those | 371000 | 1, 4 | Enquiry totals, section B |   |
| Lost for want of a SOC 2 report | 4 | 2, 4 | Enquiry totals, section B | Worth \$138,500 a year |
| Open enquiries that want their data | 12 | 1, 4, 5 | Enquiry totals, section D | All twelve open enquiries |
| Average fee on those | 30750 | 5 | Enquiry totals, section D | \$369,000 over 12 |
| Lost over data, where files would have been enough | 6 | 5 | Enquiry totals, section C | The other four wanted to query directly |
| Enquiries asking for their own data, 2023 | 2 | 3, 5 | Enquiry totals, section A | Out of 23 |
| Enquiries asking for their own data, 2026 | 10 | 3, 5 | Enquiry totals, section A | Out of 15 |
| Microsoft licences now, a year | 75336 | 1, 4 | Licences, section B | July's price times twelve |
| S1's share of the past year's bill | 0.7164 | 4 | Licences, section A |   |
| Licences after both steps, a year (Peakline) | 28512 | 1, 4 | Licences, section B | S2 closed, S1 on Standard |
| Licences after both steps, a year (Amazon's licence) | 33638.4 | 1, 4 | Licences, section C |   |
| Closing S2 saves a year | 12493.2 | 2, 4 | Licences, section D | Licence and server |
| Amazon's licence, extra a month now | 204.4 | 2 | Licences, section C |   |
| S1 on Standard saves a month | 3308 | 1, 6 | Licences, section B | Peakline prices |
| Months for that move to pay for itself | 4.1657 | 6 | Licences, section E |   |
| Credits if S1 alone is two months late | 7610 | 2 | Support clock, section C |   |
| Our time to empty S4 | 90528 | 4 | Postgres case, section D | 984 hours at \$92 |
| Members storing vectors anywhere, 2026 | 0.3017 | 5 | Survey, section E | 24% plus 6% |
| Dedicated vector products, share of the market | 0.0032 | 4 | Survey, section G | Halvorsen Pratt table 1 |
| Cost to build the nightly drop, our time | 13800 | 5 | Plan | 150 hours at \$92 |
| Core photos held | 1340900 | 4 | Photo search, section A |   |
| Separate vector database, first year | 40080 | 4 | Photo search, section B | 240 hours at \$92 plus \$18,000 |
| Hours planned | 608 | 1, 6 | Plan | Against 620 |
| Cash planned, with \$12,000 held back | 27100 | 1, 6 | Plan | Against \$45,000 |
| Months of spare time used by October 12 | 6.1935 | 2 | Plan | 240 hours against 39 a month |
| Blue figures are typed in from the folder. Shaded yellow cells are my estimate or my judgment. Everything else is a formula. |   |   |   |   |

**Sheet: Survey**

| IDMF survey: what was published, and the like-for-like answer |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts run off the raw responses on the Survey data sheet. Source: IDMF response file and codebook v3.1. |   |   |   |   |   |
| A. Main production database (Q7), same question in all three surveys |   |   |   |   |   |
|   | 2022 | 2024 | 2026 | Change, points | Note |
| Published: all responses, PostgreSQL | 0.1732 | 0.214 | 0.402 | 22.8749 | Same question as 2022, but 2026 let in the sponsor's contact list and event visitors, and more than one person per organization. |
| Published: all responses, SQL Server | 0.4118 | 0.4078 | 0.2919 | -11.9839 |   |
| Like for like: PostgreSQL | 0.1734 | 0.2143 | 0.2607 | 8.735 | Member list only, first response per organization. The 32 organizations that answered twice gave the same answer both times. |
| Like for like: SQL Server | 0.4124 | 0.4077 | 0.378 | -3.4383 |   |
| Organizations counted, like for like | 548 | 574 | 537 |   |   |
| Margin either way on like-for-like PostgreSQL (95%) | 0.0317 | 0.0336 | 0.0371 |   | PostgreSQL's rise is well outside the margin. SQL Server's slip of about three points is inside it, so it may not be a real change. |
| Margin either way on like-for-like SQL Server (95%) | 0.0412 | 0.0402 | 0.041 |   |   |
| B. Where the published 75% comes from |   |   |   |   |   |
| 2026 only | Responses | Use PostgreSQL anywhere | PostgreSQL is the main database | SQL Server is the main database | Note |
| All responses | 1127 | 0.7533 | 0.402 | 0.2919 | The 17% in 2022 is "main database". The 75% in 2026 is "used anywhere". They are answers to different questions. |
| Member list | 569 | 0.6292 | 0.2566 | 0.3779 |   |
| Open web link | 118 | 0.6949 | 0.2881 | 0.339 |   |
| Event QR code | 97 | 0.8866 | 0.4639 | 0.2371 |   |
| Sponsor's contact list (Pelorus Data) | 343 | 0.9417 | 0.6647 | 0.1487 |   |
| Like for like: members, one per organization | 537 | 0.6257 | 0.2607 | 0.378 | No earlier figure exists for "used anywhere": the question was new in 2026. |
| C. Do SQL Server organizations really leave? |   |   |   |   |   |
|   | Plan to move | All SQL Server | Share |   | Note |
| 2026, published (all responses) | 143 | 329 | 0.4347 |   |   |
| 2026, like for like | 67 | 203 | 0.33 |   |   |
| Said "yes, we plan to move", then answered again two years later | Moved | Said yes | Share |   | Note |
| Asked 2022, checked 2024 | 6 | 46 | 0.1304 |   |   |
| Asked 2024, checked 2026 | 6 | 49 | 0.1224 |   |   |
| Both | 12 | 95 | 0.1263 |   | About one in eight of those who plan to leave has left two years later. |
| SQL Server in 2022 and answered again in 2026 |   | 113 |   |   |   |
| of those, still on SQL Server in 2026 | 99 | 113 | 0.8761 |   |   |
| of those, now on PostgreSQL | 9 | 113 | 0.0796 |   |   |
| D. Mining, energy and geoscience, 2026 |   |   |   |   |   |
|   | Responses | PostgreSQL main | SQL Server main |   | Note |
| All responses (published as 39% and 35%) | 31 | 12 | 11 |   | 31 responses is a very small group. All 12 PostgreSQL answers came from the sponsor's list or an event. |
| Member list | 14 | 0 | 8 |   |   |
| Sponsor's contact list | 13 | 10 | 2 |   |   |
| Event QR code | 4 | 2 | 1 |   |   |
| E. The other trends, like for like |   |   |   |   |   |
|   | 2022 | 2024 | 2026 | Published 2026 | Note |
| New systems that chose PostgreSQL | 0.3127 | 0.3736 | 0.4866 | 0.5942 | Of organizations that started a new system in the past year. |
| New systems that chose SQL Server | 0.3155 | 0.3017 | 0.273 | 0.191 |   |
| Deliver data in an open format |   | 0.1568 | 0.3054 | 0.3931 |   |
| Vectors inside the database they already have |   | 0.0418 | 0.2402 | 0.3168 |   |
| Vectors in a separate vector database |   | 0.0836 | 0.0615 | 0.0745 |   |
| Any vectors in production |   | 0.1254 | 0.3017 | 0.3913 |   |
| Most data in the cloud | 0.2427 | 0.3171 | 0.4097 | 0.4907 |   |
| F. Three reports, one survey |   |   |   |   |   |
| Halvorsen Pratt's 75% cites Pelorus, figure 1 (its source 3). Pelorus cites the IDMF highlights (its source 1). IDMF's 2026 printing, gift cards and outreach were paid for by Pelorus, which sells PostgreSQL hosting and supplied 343 of the 1,127 responses. |   |   |   |   |   |
| G. Halvorsen Pratt revenue table, \$ billion |   |   |   |   |   |
|   | 2023 | 2024 | 2025 | Change 2025 | Share of 2025 total |
| SQL Server, all forms | 19.6 | 21.3 | 23.2 | 0.0892 | 0.1567 |
| Dedicated vector databases | 0.11 | 0.28 | 0.48 | 0.7143 | 0.0032 |
| PostgreSQL specialist vendors | 0.6 | 0.8 | 1.1 | 0.375 | 0.0074 |
| Total | 114.8 | 130.1 | 148.1 | 0.1384 | 1 |

**Sheet: Randy's nine**

| The nine lost enquiries where Postgres came up, January 2025 to July 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Pulled live from the Enquiries sheet by enquiry number. |   |   |   |   |   |
| No. | Prospect | Fee a year | Main reason lost | What they asked for (log) | Why (log) |
| E25-049 | Delle Copper | 42000 | Data access | CoreLedger hosting. Asked if we run Postgres. Their engineers need assays in their own Snowflake every morning | No way to feed Snowflake except CSV by email. Engine didn't come up again after the first call |
| E25-052 | Rowley Magnesium | 27000 | Price | IT form: database engine, version, backup. Wrote Postgres would be preferred | Price, 15% apart |
| E25-055 | Cobre Siding Metals | 54000 | Data access | CoreLedger for 12 users. Parent's data team standardised on Databricks, wants Parquet. Mentioned they like Postgres | Their words: you can host it on anything, we need the files |
| E25-061 | Kinsley Draw Gold | 38500 | Data access | Data scientist on the call, all about Postgres and notebooks. Needs to read the drillhole tables without us in the middle | Went with a host giving read access. That host runs on SQL Server |
| E25-064 | Currie Hills Copper | 47000 | Database policy | Company policy is no Microsoft servers. Must be Linux and Postgres end to end | Policy. Nothing we could offer would have worked |
| E25-067 | Medicine Range Gold | 30500 | Data access | Their IT lead likes Postgres. Wants all tables delivered to S3 nightly | Chose a firm that drops Parquet files nightly |
| E25-070 | Goshute Canyon Gold | 33000 | No SOC 2 report | Bank-backed. Security questionnaire, asked for SOC 2. Also asked about Postgres | Lender insisted on a SOC 2 report |
| E25-074 | Pancake Summit Gold | 23000 | Price | Postgres on their wish list, along with a lot else | Lowest bidder won |
| E26-078 | Quinn Canyon Gold | 32500 | Data access | Asked about Postgres support plans. Main thing is self-service data for five consultants | Couldn't give consultants their own access |
| Total | 9 | 327500 | Matches Randy's \$327,500 |   |   |
| Reason |   | Fee a year | Enquiries |   |   |
| Data access |   | 197500 | 5 |   |   |
| Price |   | 50000 | 2 |   |   |
| No SOC 2 report |   | 33000 | 1 |   |   |
| Database policy |   | 47000 | 1 |   |   |
| Total |   | 327500 | 9 |   |   |
| Randy's list is right and so is his total. The reason is the part that differs: one of the nine (Currie Hills) was lost because of the database. Five wanted their own data out, and one of those five went to a host that runs SQL Server. |   |   |   |   |   |

**Sheet: Enquiries**

| Enquiry log, all 91, with my reading of each |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H and N are from the log. Columns I to M are my coding, shaded. Change a code and the totals on the next sheet move. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Prospect | Date | Year | Est. annual fee | Outcome | What they asked for (log) | Why / where it stands (log) | Asked for their data | Main reason lost (my reading) | Postgres mentioned | SOC 2 mentioned | Files enough, or direct access? | Hosting preference (log) |
| E23-001 | Dugway Geode &amp; Mineral | 2023-01-12 | 2023 | 9600 | Won | Small, portal only | Price and speed |   |   |   |   |   | Cloud |
| E23-002 | Skull Valley Gold | 2023-01-25 | 2023 | 28000 | Lost | Wants it on a server at the mine office | We don't do on-site |   | On-site only |   |   |   | On-prem |
| E23-003 | Sevier Lake Brines | 2023-02-03 | 2023 | 34000 | Lost | CoreLedger hosting, 3 users | Went with a Reno firm, 20% cheaper |   | Price |   |   |   | No preference |
| E23-004 | Onaqui Gold | 2023-02-16 | 2023 | 20400 | Won | Portal and map viewer | Gabriel knew the chief geologist |   |   |   |   |   | Cloud |
| E23-005 | Oak City Silica | 2023-03-07 | 2023 | 15000 | Lost | Own IT insists on their own hardware | On-site only |   | On-site only |   |   |   | On-prem |
| E23-006 | Desert Mountain Silver | 2023-03-15 | 2023 | 31000 | Lost | CoreLedger hosting, historic data clean-up | Project shelved, metal price |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E23-007 | Beaver Lake Copper | 2023-03-30 | 2023 | 22800 | Won | Portal, core photos | Liked the photo viewer |   |   |   |   |   | Cloud |
| E23-008 | Fish Springs Uranium | 2023-04-18 | 2023 | 36500 | Lost | CoreLedger hosting, NI 43-101 audit trail | Stayed with consultant's spreadsheet set-up |   | Other or went quiet |   |   |   | Cloud |
| E23-009 | Levan Gypsum | 2023-05-02 | 2023 | 12000 | Lost | Standard package | No budget |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E23-010 | Crater Bench Geothermal | 2023-05-11 | 2023 | 26000 | No bid | Well logs as well as core | Not our thing |   | We declined |   |   |   | Cloud |
| E23-011 | Little Drum Exploration | 2023-05-23 | 2023 | 24000 | Lost | Laptop copy in the field, server in Elko | Wanted on-site |   | On-site only |   |   |   | On-prem |
| E23-012 | Pahvant Copper | 2023-06-14 | 2023 | 41000 | Lost | CoreLedger hosting, 8 users, wants their analysts to query the tables directly | Price. Data access was a nice-to-have for them | Y | Price |   |   | Direct | Cloud |
| E23-013 | Blue Bell Tungsten | 2023-06-27 | 2023 | 18000 | Lost | Standard package | Merged with another junior |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E23-014 | Burbank Hills Gold | 2023-07-19 | 2023 | 21500 | Lost | IT policy, data on site | Policy wouldn't bend |   | On-site only |   |   |   | On-prem |
| E23-015 | Mona Halloysite | 2023-08-08 | 2023 | 14000 | Lost | Portal only | Cheaper quote |   | Price |   |   |   | Cloud |
| E23-016 | Swasey Peak Lithium | 2023-08-22 | 2023 | 33000 | Lost | CoreLedger hosting, 5 users | Chose CoreLedger's own hosting partner |   | CoreLedger's own host |   |   |   | Cloud |
| E23-017 | Conger Range Zinc | 2023-09-13 | 2023 | 27000 | Lost | Historic data load, 1970s drill logs | Went quiet |   | Other or went quiet |   |   |   | No preference |
| E23-018 | Tule Valley Potash | 2023-09-28 | 2023 | 30500 | Lost | Server room already built | On-site |   | On-site only |   |   |   | On-prem |
| E23-019 | Simpson Mountains Silver | 2023-10-10 | 2023 | 23000 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E23-020 | Cane Springs Gold | 2023-10-26 | 2023 | 19500 | Lost | Portal, 2 users | Board changed, stopped drilling |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E23-021 | Disappointment Hills Moly | 2023-11-09 | 2023 | 37000 | Lost | CoreLedger hosting. Want a nightly extract they can load themselves | Stopped drilling | Y | Their side (shelved, sold, no budget) |   |   | Files | No preference |
| E23-022 | Antelope Springs Lithium | 2023-11-29 | 2023 | 17400 | Won | Portal, core photos | Started Jan 2024 |   |   |   |   |   | Cloud |
| E23-023 | Granite Peak Iron | 2023-12-12 | 2023 | 29000 | Lost | Rail-connected site, own data room | On-site |   | On-site only |   |   |   | On-prem |
| E24-024 | Kings Canyon Gold | 2024-01-17 | 2024 | 26500 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E24-025 | Wheeler Amphitheater Clay | 2024-01-30 | 2024 | 11000 | No bid | Very small, 6 holes | Too small |   | We declined |   |   |   | Cloud |
| E24-026 | Whirlwind Valley Copper | 2024-02-13 | 2024 | 44000 | Lost | CoreLedger hosting, 10 users. Data team would like a feed into Snowflake | Feed wasn't decisive, parent already had a hosting contract | Y | Other or went quiet |   |   | Files | Cloud |
| E24-027 | Notch Peak Tungsten | 2024-02-27 | 2024 | 25000 | Lost | Standard package | Went to the Reno firm on price |   | Price |   |   |   | Cloud |
| E24-028 | Painter Spring Silver | 2024-03-06 | 2024 | 32000 | Lost | CoreLedger hosting, QA/QC reporting | Property sold |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E24-029 | Marjum Pass Lithium | 2024-03-07 | 2024 | 35500 | Lost | Want a read-only login for their own BI tool | We said no to the direct login, they went where they could have one | Y | Data access |   |   | Direct | Cloud |
| E24-030 | Coyote Knolls Gold | 2024-03-20 | 2024 | 21000 | Lost | Government-funded, wants own server | On-site |   | On-site only |   |   |   | On-prem |
| E24-031 | Sand Pass Uranium | 2024-04-16 | 2024 | 39000 | Lost | CoreLedger hosting, radiometrics | Permitting delay, project on hold |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E24-032 | Gandy Marble | 2024-04-30 | 2024 | 9000 | Lost | Standard package | No budget |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E24-033 | Trout Creek Copper | 2024-05-14 | 2024 | 28500 | Lost | Portal. Asked how they get all the data out and how often | Price, narrow | Y | Price |   |   | Files | Cloud |
| E24-034 | Partoun Gold | 2024-05-29 | 2024 | 24500 | Lost | Standard package | Founder left |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E24-035 | Foote Range Silver | 2024-06-11 | 2024 | 22000 | Lost | CoreLedger hosting | Price |   | Price |   |   |   | Cloud |
| E24-036 | Middle Range Zinc | 2024-06-25 | 2024 | 30000 | Lost | Remote site, satellite link | On-site copy needed |   | On-site only |   |   |   | On-prem |
| E24-037 | Honeycomb Hills Beryllium | 2024-07-16 | 2024 | 34000 | Lost | CoreLedger hosting, 4 users | Chose CoreLedger's hosting partner |   | CoreLedger's own host |   |   |   | Cloud |
| E24-038 | Spor Mountain Fluorspar | 2024-07-30 | 2024 | 19000 | Lost | Standard package | Stopped drilling |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E24-039 | Topaz Valley Rare Earths | 2024-08-13 | 2024 | 46000 | Lost | University partner needs to pull assays into Python every week without asking us | Data locked in our portal was their word for it | Y | Data access |   |   | Files | Cloud |
| E24-040 | Desolation Flat Brine | 2024-08-28 | 2024 | 27500 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E24-041 | Grouse Creek Gold | 2024-09-10 | 2024 | 23500 | Lost | Historic data load | Doing it in-house |   | Other or went quiet |   |   |   | Cloud |
| E24-042 | Matlin Mountains Barite | 2024-09-18 | 2024 | 13500 | Lost | Standard package | No budget |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E24-043 | Hogup Mountains Copper | 2024-10-08 | 2024 | 38000 | Lost | Standard IT questionnaire, 60 questions | Went quiet after questionnaire |   | Other or went quiet |   |   |   | Cloud |
| E24-044 | Terrace Mountain Gold | 2024-10-22 | 2024 | 25500 | Lost | Field server | On-site |   | On-site only |   |   |   | On-prem |
| E24-045 | Lemay Island Salt | 2024-11-06 | 2024 | 16000 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E24-046 | Crittenden Creek Silver | 2024-11-19 | 2024 | 29500 | Lost | CoreLedger hosting, wants files their warehouse can read | Budget cut to zero by the board | Y | Their side (shelved, sold, no budget) |   |   | Files | Cloud |
| E24-047 | Newfoundland East JV | 2024-12-04 | 2024 | 31000 | Lost | Standard package | JV dissolved |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E24-048 | Wildcat Hills Gold | 2024-12-17 | 2024 | 20500 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E25-049 | Delle Copper | 2025-01-14 | 2025 | 42000 | Lost | CoreLedger hosting. Asked if we run Postgres. Their engineers need assays in their own Snowflake every morning | No way to feed Snowflake except CSV by email. Engine didn't come up again after the first call | Y | Data access | Y |   | Files | Cloud |
| E25-050 | Timpie Valley Gold | 2025-01-28 | 2025 | 18500 | Lost | Standard package | Price |   | Price |   |   |   | Cloud |
| E25-051 | Low Hills Lithium | 2025-02-11 | 2025 | 33500 | Lost | Power BI straight onto the tables | Picked a host that publishes a read replica to clients | Y | Data access |   |   | Direct | Cloud |
| E25-052 | Rowley Magnesium | 2025-02-25 | 2025 | 27000 | Lost | IT form: database engine, version, backup. Wrote Postgres would be preferred | Price, 15% apart |   | Price | Y |   |   | Cloud |
| E25-053 | Aragonite Stone | 2025-03-04 | 2025 | 10500 | Lost | Standard package | No budget |   | Their side (shelved, sold, no budget) |   |   |   | No preference |
| E25-054 | Knolls Potash | 2025-03-05 | 2025 | 36000 | Open | CoreLedger hosting. API or file feed, whichever | Waiting on their financing. Will need the feed | Y |   |   |   | Files | Cloud |
| E25-055 | Cobre Siding Metals | 2025-03-18 | 2025 | 54000 | Lost | CoreLedger for 12 users. Parent's data team standardised on Databricks, wants Parquet. Mentioned they like Postgres | Their words: you can host it on anything, we need the files | Y | Data access | Y |   | Files | Cloud |
| E25-056 | Shafter Silver | 2025-04-01 | 2025 | 24500 | Lost | Portal, photos | Property optioned to someone else |   | Their side (shelved, sold, no budget) |   |   |   | Cloud |
| E25-057 | Silver Zone Pass Gold | 2025-04-15 | 2025 | 29000 | Lost | Own server room | On-site |   | On-site only |   |   |   | On-prem |

… (34 more rows in the original file)

**Sheet: Enquiry totals**

| What the enquiry log says |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts and sums run off the Enquiries sheet. |   |   |   |   |   |   |
| A. Asked to have their own data, by year |   |   |   |   |   |   |
|   | 2023 | 2024 | 2025 | 2026 (to July) | All |   |
| Enquiries | 23 | 25 | 28 | 15 | 91 |   |
| Asked to get at their own data | 2 | 5 | 13 | 10 | 30 |   |
| Wanted it on their own site | 6 | 3 | 2 | 0 | 11 |   |
| SOC 2 mentioned | 0 | 0 | 2 | 3 | 5 | E24-043 sent a 60-question IT form that did not name SOC 2, so it is not counted. |
| Share asking for their data | 0.087 | 0.2 | 0.4643 | 0.6667 | 0.3297 |   |
| B. Since January 2025: how the enquiries ended |   |   |   |   |   |   |
| Main reason | Enquiries | Fees a year |   |   |   |   |
| Data access | 10 | 371000 |   |   |   | These are fees on enquiries we lost, not money we would certainly have won. Most had other bidders. |
| No SOC 2 report | 4 | 138500 |   |   |   |   |
| Database policy | 1 | 47000 |   |   |   |   |
| Price | 6 | 131000 |   |   |   |   |
| On-site only | 2 | 46000 |   |   |   |   |
| CoreLedger's own host | 1 | 35000 |   |   |   |   |
| Their side (shelved, sold, no budget) | 6 | 116000 |   |   |   |   |
| Other or went quiet | 0 | 0 |   |   |   |   |
| We declined | 1 | 12500 |   |   |   |   |
| Still open | 12 | 369000 |   |   |   |   |
| Won | 0 | 0 |   |   |   |   |
| Total | 43 | 1266000 |   |   |   |   |
| Check: enquiries logged since January 2025 | 43 |   |   |   |   |   |
| C. Would nightly files have been enough? |   |   |   |   |   |   |
|   | Lost over data access | Fees a year | Open now | Fees a year |   |   |
| Nightly files look enough | 6 | 229000 | 10 | 321000 |   | My reading of the log. "Direct" means they asked for a login or live connection; files loaded into their own tool may still do the job. |
| Wanted to query directly | 4 | 142000 | 2 | 48000 |   |   |
| Total | 10 | 371000 | 12 | 369000 |   |   |
| D. Since we last signed a client |   |   |   |   |   |   |
| Last win in the log | 2023-11-29 |   |   |   |   |   |
| Enquiries logged after it | 69 |   |   |   |   |   |
| of those, still open | 12 |   |   |   |   |   |
| Lost to CoreLedger's own hosting partner, since 2023 | 3 | 102000 |   |   |   |   |
| Open enquiries that asked for their data | 12 | 369000 |   |   |   |   |
| Won, all years | 4 |   |   |   |   |   |
| of those, asked for core photos (E23-007, E23-022) | 2 |   |   |   |   |   |
| E. Current clients who have asked for a feed |   |   |   |   |   |   |
| Clients | 6 |   |   |   |   |   |
| Their fees a year | 351400 |   |   |   |   |   |
| Share of all our fees | 0.2893 |   |   |   |   |   |

**Sheet: Support clock**

| SQL Server 2016 and the contract wording: who can claim what, and when |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Client and server facts from the register; contract wording from the MSA extract, section 6. |   |   |   |   |   |   |   |   |   |
| A. The dates |   |   |   |   |   |   |   |   |   |
|   | Event | Date |   | Basis |   |   |   |   |   |
|   | SQL Server 2016 support ended (S1, S2) | 2026-07-14 |   | Outside: Microsoft lifecycle page |   |   |   |   |   |
|   | Notice to 2023-wording clients was due | 2026-08-13 |   | MSA 6.3: within 30 days after |   |   |   |   |   |
|   | Fee credit and right to leave begin | 2026-10-12 |   | MSA 6.4: not back on a supported version within 90 days after |   |   |   |   |   |
|   | PostgreSQL 14 support ends (G1) | 2026-11-12 |   | Outside: PostgreSQL versioning page |   |   |   |   |   |
|   | Notice due, if G1 is still on 14 | 2026-12-12 |   | MSA 6.3 |   |   |   |   |   |
|   | Credit and right to leave, if G1 is still on 14 | 2027-02-10 |   | MSA 6.4 |   |   |   |   |   |
|   | CoreLedger 9.2 planned release | 2026-11-17 |   | CoreLedger bulletin. No SQL Server 2016; adds 2025 |   |   |   |   |   |
|   | CoreLedger 9.1 fixes end | 2027-11-30 |   | CoreLedger bulletin, note 3 |   |   |   |   |   |
| B. Clients with a database on S1 or S2 |   |   |   |   |   |   |   |   |   |
| Client no. | Client | Annual fee | Section 6 in force | Server | 10% credit, each month | Renewal | Notice owed? | Can leave from Oct 12? | Note |
| SD-001 | Tintic Ridge Resources | 118000 | 2023 | S1 | 983.333 | 2027-01-31 | Yes | Yes | Encryption at rest is in the contract |
| SD-004 | Confusion Range Copper | 74000 | 2023 | S1 | 616.667 | 2026-12-31 | Yes | Yes |   |
| SD-009 | Silver Island Mining | 61200 | 2023 | S1 | 510 | 2027-05-31 | Yes | Yes |   |
| SD-011 | Keg Mountain Metals | 58000 | 2023 | S1 | 483.333 | 2026-11-30 | Yes | Yes | 2019 form, but section 6 swapped for 2023 wording, Mar 11, 2024 |
| SD-012 | Drum Mountains Exploration | 52400 | 2023 | S1 | 436.667 | 2027-08-31 | Yes | Yes |   |
| SD-015 | Sheeprock Lithium | 49000 | 2023 | S1 | 408.333 | 2026-12-31 | Yes | Yes | Encryption at rest is in the contract |
| SD-020 | Pilot Range Minerals | 44000 | 2023 | S1 | 366.667 | 2027-03-31 | Yes | Yes |   |
| SD-007 | Deep Creek Gold | 66500 | 2019 | S1 | 0 | 2027-04-30 | No | No |   |
| SD-018 | Black Rock Beryllium | 47500 | 2019 | S1 | 0 | 2027-02-28 | No | No |   |
| SD-023 | Gold Hill Consolidated | 41000 | 2019 | S1 | 0 | 2027-10-31 | No | No |   |
| SD-013 | San Pitch Uranium | 38400 | 2023 | S2 | 320 | 2027-01-31 | Yes | Yes |   |
| SD-008 | Cricket Mountain Lime | 36000 | 2023 | S2 | 300 | 2027-02-28 | Yes | Yes |   |
| SD-022 | House Range Tungsten | 29500 | 2023 | S2 | 245.833 | 2027-05-31 | Yes | Yes |   |
| SD-021 | Mineral Mountains JV | 27600 | 2023 | S2 | 230 | 2027-06-30 | Yes | Yes | Only the old look-up database is on S2; live one is on S3 |
| SD-026 | Lakeside Magnesium | 24000 | 2023 | S2 | 200 | 2027-02-28 | Yes | Yes | Portal client, not CoreLedger |
| SD-005 | Promontory Potash | 39600 | 2019 | S2 | 0 | 2027-06-30 | No | No |   |
| SD-016 | Wah Wah Alunite | 33000 | 2019 | S2 | 0 | 2027-07-31 | No | No | 2023 form never came back signed |
| SD-019 | Thomas Range Fluorspar | 31200 | 2019 | S2 | 0 | 2027-09-30 | No | No |   |
| C. Totals |   |   |   |   |   |   |   |   |   |
|   |   | Clients | Fees a year | Credit each month |   |   |   |   |   |
|   | 2023 wording, S1 | 7 | 456600 | 3805 |   |   |   |   |   |
|   | 2023 wording, S2 | 5 | 155500 | 1295.83 |   |   |   |   |   |
|   | 2023 wording, both | 12 | 612100 | 5100.83 |   |   |   |   |   |
|   | 2019 wording, both | 6 | 258800 | 0 |   |   |   |   |   |
|   | 2023 wording as share of all fees |   | 0.5039 |   |   |   |   |   |   |
|   | If S1 alone is two months late (a part month counts) | 2 |   | 7610 |   |   |   |   |   |
| The 2019 wording promises only "commercially reasonable efforts to keep the Database Platform current and secure" (6.2). No clock and no credit, but I would write to those six too. |   |   |   |   |   |   |   |   |   |
| If Microsoft's paid extended updates were bought for S1 and S2, the 2023 wording would count them as supported (6.2). There is no quote in the folder. Ask Peakline for one as the fallback. |   |   |   |   |   |   |   |   |   |
| I read the 90 days from July 14. A lawyer might start from July 15; that moves each date by one day. |   |   |   |   |   |   |   |   |   |

**Sheet: Licences**

| Microsoft licences: what we pay, and what each step saves |   |   |   |   |   |
|---|---|---|---|---|---|
| From Pedro's SQL licences and AWS sheets. Packs are 2 cores each. |   |   |   |   |   |
| A. What we paid, August 2025 to July 2026 |   |   |   |   |   |
| Server | 2-core packs | Aug-Dec price | Jan-Jul price | 12 months |   |
| S1 Enterprise | 8 | 535 | 562 | 52872 |   |
| S2 Standard | 4 | 141 | 148.5 | 6978 |   |
| S3 Standard | 4 | 141 | 148.5 | 6978 |   |
| S4 Standard | 4 | 141 | 148.5 | 6978 |   |
| Total |   |   |   | 73806 | Ties to Pedro's total for the 48 monthly lines (\$73,806). |
| S1's share |   |   |   | 0.7164 |   |
| January 2026 rise, Enterprise and Standard |   |   | 0.0505 | 0.0532 |   |
| B. Per year at today's prices, and after each step (Peakline prices) |   |   |   |   |   |
|   | Now | S2 folded into S4 | and S1 on Standard |   | How |
| S1 | 53952 | 53952 | 14256 |   | S1 is on Enterprise for encryption, Resource Governor and a 160 GB memory pool. SQL Server 2025 Standard has all three (outside fact, see Assumptions). |
| S2 | 7128 | 0 | 0 |   | S2 closes. Its 8 databases go to S4, which is SQL Server 2019 and averaged 5% processor use in July. |
| S3 | 7128 | 7128 | 7128 |   |   |
| S4 | 7128 | 7128 | 7128 |   |   |
| Total a year | 75336 | 68208 | 28512 |   | Before whatever rise January brings. Last January was about 5%. |
| Saved against now |   | 7128 | 46824 |   |   |
| S1 step alone, a year |   |   | 39696 |   |   |
| S1 step alone, a month |   |   | 3308 |   |   |
| C. The same on Amazon's own SQL Server licence |   |   |   |   |   |
| \$ per month | Now | S2 folded into S4 | and S1 on Standard |   | How |
| Enterprise, per processor-hour | 0.375 |   |   |   | Rates from Luis's February note on the AWS sheet, on top of the Windows server. Any version. |
| Standard, per processor-hour | 0.12 |   |   |   |   |
| Hours in a month | 730 |   |   |   |   |
| S1 (16 processors) | 4380 | 4380 | 1401.6 |   |   |
| S2 (8) | 700.8 | 0 | 0 |   |   |
| S3 (8) | 700.8 | 700.8 | 700.8 |   |   |
| S4 (8) | 700.8 | 700.8 | 700.8 |   |   |
| Total a month | 6482.4 | 5781.6 | 2803.2 |   |   |
| Total a year | 77788.8 | 69379.2 | 33638.4 |   |   |
| Dearer than Peakline now, a month | 204.4 |   |   |   | Agrees with Luis: "a touch dearer". This is the price of switching if our present licence is not allowed on Amazon any more. |
| S1 step alone, a year |   |   | 35740.8 |   |   |
| D. Closing S2: the server as well |   |   |   |   |   |
| S2 server, 12 months (AWS sheet) | 5365.2 |   |   |   | Server part starts when its one-year reservation runs out. The folder does not say when. |
| S2 licence a year | 7128 |   |   |   |   |
| Closing S2 saves a year | 12493.2 |   |   |   |   |
| Both steps, licence and server, a year | 52189.2 |   |   |   |   |
| E. Does the second S1 move pay for itself? |   |   |   |   |   |
| Our hours (my estimate) | 90 |   |   |   |   |
| Our time at \$92, plus cash | 13780 |   |   |   |   |
| Months to pay back | 4.1657 |   |   |   |   |
| Saved in 2027 if done by April 30 (8 months) | 26464 |   |   |   |   |
| F. Ways to deal with S1 that I weighed |   |   |   |   |   |
| Option | In time for Oct 12? |   | Licence a year |   | Why or why not |
| Enterprise 2022 now, then Standard 2025 in spring 2027 (chosen) | Yes |   | 14256 |   | Works with CoreLedger 9.1 and 9.2. Changes as little as possible before the deadline. Costs a second move, which pays back in months. |
| Standard 2022 now, and stop there | Yes |   | 14256 |   | Same saving sooner, but 2022 Standard caps memory at 128 GB and has no Resource Governor. I would not run that trial on our largest clients in the weeks before Tintic Ridge renews. |
| Wait for CoreLedger 9.2 and go straight to 2025 Standard | No |   | 14256 |   | One move, but 9.2 is planned for November 17 at best. Needs paid extended updates to cover the gap, with no price in the folder. |
| Stay on 2016 and buy extended updates | If quoted and bought |   | 53952 |   | CoreLedger 9.2 drops 2016, so it only delays the move. |

**Sheet: Postgres case**

| Every client on PostgreSQL by the end of 2027: does it add up? |   |   |   |   |   |
|---|---|---|---|---|---|
| Pilot hours from the Postgres pilot sheet; front ends from the register; support position from CoreLedger bulletin CL-PB-2026-07. |   |   |   |   |   |
| A. Who could move at all |   |   |   |   |   |
|   | Clients | Fees a year | Share of fees | Databases | Note |
| Use CoreLedger: cannot move | 22 | 1016700 | 0.837 | 24 | CoreLedger supports no version of PostgreSQL and has none planned to the end of 2028. |
| Portal only | 11 | 198000 | 0.163 | 14 | Two clients are already on PostgreSQL. Databases include two of our own (PORTAL\_CORE, MAPTILES). |
| All clients | 33 | 1214700 | 1 | 38 |   |
| B. What the two pilots took |   |   |   |   |   |
|   | Planned hours | Actual hours | Times over |   |   |
| Snowville (SVH\_PROD), first | 60 | 208 | 3.4667 |   |   |
| Utaline (UTZ\_PROD), second | 60 | 164 | 2.7333 |   | The second one reused the shared work from the first and still took nearly three times the plan. |
| Average | 60 | 186 | 3.1 |   |   |
| C. Moving the portal databases still on SQL Server |   |   |   |   |   |
|   | Databases | Hours at Randy's 60 | Hours at the second pilot's rate | Spare hours we have | Note |
| The six on S4 (idea G) | 6 | 360 | 984 | 620 | The S4 licence only stops when all six are off. |
| All eleven portal databases on SQL Server | 11 | 660 | 1804 | 620 |   |
| D. Would emptying S4 pay? |   |   |   |   |   |
| Saved a year: S4 licence and S4 server | 12493.2 |   |   |   | Generous: assumes the G1 server could take all six at no extra cost. |
| Cost of our time at \$92 an hour | 90528 |   |   |   |   |
| Years to pay back | 7.2462 |   |   |   |   |
| Years to pay back if it took half the hours | 3.6231 |   |   |   |   |
| Closing S2 instead saves the same, a year | 12493.2 |   |   |   | Inside the 230 hours already needed, with no code to rewrite. |
| E. Pelorus's 71% saving |   |   |   |   |   |
| It sets PelorusDB against Enterprise list price, for a primary and a standby, at 16 cores and 256 GB. Three of our four servers are on Standard, we rent by the month and we run no standby. Staff time, data migration and application changes are left out. Of its five examples, four are new systems … |   |   |   |   |   |
| F. Pilot time sheet (copied from Pedro's workbook) |   |   |   |   |   |
| Task | Who | Database | Hours | Date |   |
| Schema conversion, first pass | Wei | SVH\_PROD | 14 | 2025-02-10 |   |
| Data types: geometry and datetimeoffset columns | Wei | SVH\_PROD | 11 | 2025-02-18 |   |
| Rewrite stored procedures (hole desurvey, composites) | Tyler | SVH\_PROD | 31 | 2025-02-26 |   |
| Rewrite stored procedures (QA/QC reports) | Tyler | SVH\_PROD | 27 | 2025-03-06 |   |
| Portal data layer changes | Tyler | SVH\_PROD | 24 | 2025-03-19 |   |
| Backups, monitoring, access set-up | Luis | SVH\_PROD | 16 | 2025-03-27 |   |
| Load and reconcile row counts and assay totals | Wei | SVH\_PROD | 22 | 2025-04-08 |   |
| Fix case-sensitivity and collation mismatches in sample IDs | Wei | SVH\_PROD | 13 | 2025-04-17 |   |
| Client testing, two rounds | Alejandra | SVH\_PROD | 19 | 2025-04-29 |   |
| Cut-over weekend | Luis | SVH\_PROD | 14 | 2025-05-10 |   |
| Fixes after go-live | Tyler | SVH\_PROD | 17 | 2025-05-21 |   |
| Schema conversion | Wei | UTZ\_PROD | 9 | 2025-08-04 |   |
| Stored procedures particular to this client | Tyler | UTZ\_PROD | 34 | 2025-08-12 |   |
| Portal data layer, remaining screens | Tyler | UTZ\_PROD | 21 | 2025-08-26 |   |
| Backups, monitoring, access set-up | Luis | UTZ\_PROD | 7 | 2025-09-09 |   |
| Load and reconcile | Wei | UTZ\_PROD | 26 | 2025-09-16 |   |
| Client testing, three rounds | Alejandra | UTZ\_PROD | 27 | 2025-09-30 |   |
| Cut-over weekend | Luis | UTZ\_PROD | 15 | 2025-10-11 |   |
| Fixes after go-live | Tyler | UTZ\_PROD | 25 | 2025-10-22 |   |

**Sheet: Photo search**

| Find ten photos like this one: three ways to do it |   |   |   |   |
|---|---|---|---|---|
| Photo counts from the register. Sizing uses my estimate of one 768-number description per photo. |   |   |   |   |
| A. How big is the job? |   |   |   |   |
| Core photos held, all clients | 1340900 |   |   |   |
| Largest client (Tintic Ridge) | 402000 |   |   |   |
| Trial client (Beaver Lake) | 19700 |   |   |   |
| Numbers per photo description | 768 |   |   |   |
| Bytes per number | 4 |   |   |   |
| All photos, GB | 4.1192 |   |   | Small enough for the PostgreSQL server we already run (G1), using its free pgvector add-on. |
| With index, about twice that, GB | 8.2385 |   |   |   |
| Memory on G1, GB | 32 |   |   |   |
| B. Three ways to get the button |   |   |   |   |
|   | Vendor's separate database (idea D) | Trial on our own PostgreSQL | Do nothing | Note |
| Our hours | 240 | 40 | 0 | The trial is one client's photos and a bare page, so the hours are not like for like. Going from trial to a portal feature would cost more: my guess is 60 to 100 hours. |
| Our time at \$92 | 22080 | 3680 | 0 |   |
| Cash, first year | 18000 | 500 | 0 | \$500 allows for a few days of a rented graphics server to describe the photos. |
| First-year cost | 40080 | 4180 | 0 |   |
| Cash every year after | 18000 | 0 | 0 |   |
| C. Is anyone asking? |   |   |   |   |
| Enquiries that mention photos | 3 |   |   | The viewer sells. Nobody has asked for search by picture yet. |
| of those, won | 2 |   |   |   |
| Enquiries that ask for search by picture | 0 |   |   |   |
| D. The pass mark for the trial |   |   |   |   |
| Gabriel and the client's geologist each pick 25 photos. If at least 6 of the 10 returned are ones they would have wanted, averaged over the 50, it is worth building properly. If not, we have spent 40 hours and no contract. |   |   |   |   |

**Sheet: Plan**

| The plan against the hours and cash on Pedro's sheet |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Shaded cells are my estimates; everything else comes from the folder. September 1, 2026 to December 31, 2027. |   |   |   |   |   |   |   |   |
|   | What | Luis | Wei | Tyler | Hours | Cash to Dec 2027 | When | Where the hours and cash come from |
| 1 | Get S1 and S2 off SQL Server 2016 (idea A): S2 into S4, S1 to 2022 Enterprise | 135 | 85 | 10 | 230 | 6000 | S2 Sep 19-20; S1 Oct 3-4; spare weekend Oct 10-11 | Idea A: 230 h and \$6,000. The split by person is mine. |
| 2 | Move G1 off PostgreSQL 14, on a new server | 16 | 8 | 0 | 24 | 300 | By Nov 12, 2026 | My estimate. Nobody had listed it. Cash is a month of two servers. |
| 3 | Nightly data drop (idea B): build | 0 | 100 | 50 | 150 | 2800 | Sample by Sep 30; Tintic live by Jan 15, 2027 | Idea B: 150 h, \$2,400 a year. Counted from November 2026, 14 months. |
| 3 | Nightly data drop: switch on for the six clients who asked | 0 | 32 | 16 | 48 | 0 | Jan to Apr 2027 | Idea B: 8 h a client, six clients. Each new client adds 8 h. |
| 4 | Photo search trial, one client, on G1 | 0 | 20 | 20 | 40 | 500 | By Mar 31, 2027 | My estimate. |
| 5 | S1 to SQL Server 2025 Standard, with CoreLedger 9.2 | 45 | 35 | 10 | 90 | 5500 | By Apr 30, 2027, if 9.2 ships | My estimate: S1's half of idea A, less what we can reuse. \$3,000 consultant, \$2,500 for a month of two servers. |
| 6 | CoreLedger 9.2 for the other 13 databases | 10 | 4 | 12 | 26 | 0 | By Sep 30, 2027 | My estimate at 2 h a database. 9.1 fixes stop on Nov 30, 2027. |
|   | Held back: outside help for October |   |   |   |   | 12000 |   | About 80 hours at an assumed \$150. Spend it only if October slips or S1 overruns. |
|   | Planned | 206 | 284 | 118 | 608 | 15100 |   |   |
|   | Planned plus money held back |   |   |   |   | 27100 |   |   |
| What we have |   |   |   |   |   |   |   |   |
|   | Hours not already spoken for, by person | 210 | 290 | 120 | 620 | 45000 |   | Spare capacity sheet |
|   | Left over | 4 | 6 | 2 | 12 | 17900 |   | Very little slack in hours. If we overrun, the photo trial slips first, then the last feed switch-ons. |
|   | Total spare hours |   |   |   | 620 |   |   |   |
|   | Average spare hours a month (16 months) |   |   |   | 38.75 |   |   |   |
|   | Months of spare time used by October 12 |   |   |   | 6.1935 |   |   | 230 hours for S1 and S2 plus 10 for the sample files, in six weeks. |
|   | What an hour of our time costs us |   |   |   | 92 |   |   | Spare capacity sheet |
| When the hours fall |   |   |   |   |   |   |   |   |
|   | Period | Item 1 | Item 2 | Item 3 | Hours |   | Work |   |
|   | Sep 1 to Oct 12, 2026 | 230 | 0 | 10 | 240 |   | S1, S2, sample files |   |
|   | Oct 13 to Dec 31, 2026 | 0 | 24 | 118 | 142 |   | G1; build the drop; switch Tintic Ridge on |   |
|   | January to June 2027 | 0 | 0 | 70 | 200 |   | Other drops; photo trial; S1 to Standard |   |
|   | July to December 2027 | 0 | 0 | 0 | 26 |   | CoreLedger 9.2 on S3 and S4 |   |
|   | Total (should equal planned) |   |   |   | 608 |   |   |   |
| What does not fit |   |   |   |   |   |   |   |   |
|   | Idea | Hours |   |   | Total hours if added | Cash | Total cash if added | Verdict |
|   | SOC 2: readiness, controls, Type I (C) | 280 |   |   | 888 | 34000 | 49100 | Four lost enquiries say it is real. It comes after the data drop. Decide in July 2027 for a 2028 start. The quote lapses on December 31, 2026. |
|   | Separate vector database (D) | 240 |   |   | 848 | 18000 | 33100 | Leave. See Photo search. |
|   | Iceberg lakehouse with catalogue (E) | 460 |   |   | 1068 | 26000 | 41100 | Leave. Nobody has asked for more than readable files. One year of running cost shown. |
|   | Single sign-on for the portal (F) | 70 |   |   | 678 | 0 | 15100 | Leave. Nobody in the enquiry log has asked. |
|   | S4 databases to PostgreSQL (G) | 984 |   |   | 1592 | 0 | 15100 | Leave. See Postgres case. |
|   | We have |   |   |   | 620 |   | 45000 |   |

**Sheet: Tyler 2023**

| Tyler's five calls from September 2023, checked |   |   |   |   |
|---|---|---|---|---|
| His words on the left, what happened on the right. |   |   |   |   |
| His call | How he said we could check it | Verdict | What happened | Evidence |
| 1. SQL Server fades fast | Fewer than one in four with SQL Server as main database by the 2026 survey | Not yet | 38% of members, one per organization. Even the published figure is 29%. He was right that PostgreSQL was the one to watch for new systems: 31% to 49%. | Survey, sections A and E |
| 2. Everyone will need a separate vector database | Any serious host runs one by 2026 | Half right | Vectors came: 30% of members store them, up from 13%. The separate product did not: 6%, down from 8%. | Survey, section E |
| 3. Open source means no more licence surprises | Nobody can change the deal on us | No | Redis changed its licence in March 2024 and others have done the same. It holds for PostgreSQL, which no single company owns. Open source also has its own support clock: version 14 ends in November. | Outside the folder; see Assumptions |
| 4. Clients want us to hold the data so they don't have to | A passing thing | No | Asked for their own data: 2 of 23 in 2023, 10 of 15 so far in 2026. | Enquiry totals, section A |
| 5. The server-in-the-mine-office question goes away | Close to none by 2026 | Right | On-site requests: 6, 3, 2, then 0 so far in 2026. | Enquiry totals, section A |
| His advice was better than his forecasts: try one or two portal databases on PostgreSQL (we did, and that is the only reason we know the real cost), hold off on vectors, and leave the CoreLedger databases where they are. |   |   |   |   |

**Sheet: Assumptions**

| What I assumed, and facts that are not in the folder |   |   |   |
|---|---|---|---|
| The dates marked "outside" are published by the makers. They are quoted from memory, so check each one before it goes to a client. |   |   |   |
| Item | Where from | How sure | Detail |
| SQL Server 2016 support ended July 14, 2026 | Outside: Microsoft | Very sure | Microsoft lifecycle page for SQL Server 2016. The July patches Luis applied on the 18th were the last free ones. |
| SQL Server 2019 supported to January 8, 2030; 2022 to January 11, 2033 | Outside: Microsoft | Very sure | Microsoft lifecycle pages. 2017 ends on October 12, 2027, so we should not land there. |
| PostgreSQL 14 support ends November 12, 2026 | Outside: PostgreSQL project | Very sure | postgresql.org versioning policy. Each version gets about five years. |
| Ubuntu 22.04 standard support ends spring 2027 | Outside: Canonical | Very sure | The reason to build G1 again on a new server and not upgrade it in place. |
| SQL Server 2025 Standard: up to 32 cores and 256 GB, includes Resource Governor and encryption | Outside: Microsoft | Sure | 2022 Standard stops at 128 GB and lacks Resource Governor. Encryption has been in Standard since 2019. Confirm on the editions page before ordering. |
| Our type of Microsoft licence (SPLA) may no longer be used on Amazon's servers | Outside: Microsoft | Fairly sure; must be confirmed | Microsoft's hosting terms ended this for Amazon, Google and others after September 30, 2025. The folder shows we still report S1 to S4 through Peakline. Ask Peakline in writing. If confirmed, switch to Amazon's licence and take advice on the months since. |
| Paid extended updates for SQL Server 2016 | Outside: Microsoft | Sure it exists; no price | Whether we can buy it under our present licence is a question for Peakline. |
| Builds in the server register may be out of date | Register, checked against memory | Ask Luis | The register shows S1 and S2 at 13.0.6300.2, the original service pack 3 build from 2021, S3 and S4 at an early-2025 build and G1 at 14.19 from August 2025. Luis says July patches are on. One of the two is wrong. |
| No notice has gone out under clause 6.3 | Assumption | Ask Alejandra | Nothing in the folder says one has. If it has, skip that step. |
| No extended updates have been bought for S1 or S2 | Assumption | Sure | Nothing on Pedro's sheets. |
| Redis and other licence changes | Outside | Very sure | Redis moved off its open licence in March 2024, then added an open one back in 2025. |
| Split of hours by person; hours for items 2, 4, 5 and 6 | My estimate | Plus or minus a third | Our two pilots ran about three times over. Treat these as limits: stop and come back to the partners if one is used up. |
| An outside database administrator costs about \$150 an hour | Assumption | Rough | No quote in the folder. |
| S4 can carry S2's work | Register | Sure | Together: 62 GB of databases, against 58 GB on S3 today. If both peaks fell at the same moment, 43% of the processor. Raise S4's memory setting from 40 to 52 GB, as on S3. |
| Data drop needs no change of database | Ideas list, CoreLedger bulletin note 4 | Very sure | CoreLedger allows scheduled extracts that do not write to its tables. |
| Reading of "main reason lost" | My coding of the log | Fair | Each choice is on the Enquiries sheet, next to the log's own words. |
| Clock and legal reading of section 6 | Plain reading of the extract | Have counsel check | I have seen only section 6, not the full agreements. |

… (3 more sheets in the original file: Client data, Database data, Survey data)
