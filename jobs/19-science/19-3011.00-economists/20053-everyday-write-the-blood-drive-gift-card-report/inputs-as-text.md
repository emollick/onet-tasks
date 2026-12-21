# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRI\_technical\_report\_guide\_v6.pdf

[Open the file](inputs/WRI_technical_report_guide_v6.pdf) · PDF, 4 KB

```
Technical Report Series: guide for authors
Wekiva Research Institute, Publications Office, Orlando, Florida. Version 6, March 2026. Questions:
Deborah Wells, series editor, dwells@wekivaresearch.org
What the series is for
Technical reports put the Institute’s finished research on public record, usually ahead of a journal
article. Readers are researchers in the field and informed people at partner organizations. A report
must let a researcher judge the method and let a manager understand the result. Reports present
findings. They do not tell a partner what to do.
Format
Part
Requirement
File
Word (.docx), US Letter, 1-inch margins, page numbers.
Title page
Title, authors in agreed order with affiliation, report number, month and year, abstract,
keywords (3 to 6), JEL codes (2 to 4).
Abstract
150 words at most. Question, design, main estimates with numbers, what they mean.
Main text
3,000 to 4,500 words, not counting title page, tables, notes, references and appendix.
Numbered sections. The usual order is introduction, background, design and data,
methods, results, discussion, conclusion.
Tables and figures
Up to five tables and three figures in the main text. Anything more goes in an
appendix. Numbered, titled, and cited in the text in order. Each has a note giving the
sample, the estimator, what is in parentheses and the source, so it can be read by
itself.
Estimates
Standard errors in parentheses, with the number of observations and clusters. Give
p-values or confidence intervals. Do not use stars alone. Round to what the precision
supports.
Variable names
Plain words in tables and text, not names from the data file.
References
APA style, author and year in the text. List only works cited.
End matter
Funding and partner role, ethics review, data availability, and any departures from a
registered or filed plan.
Replication file
One commented script (R, Stata or Python) that starts from the data files as supplied
and produces every number, table and figure in the report. Submitted with the report.
What happens next
The series editor checks the report against this guide and sends it to one internal reader. Partners
named in the report receive the accepted version two weeks before release.
```

## analysis\_plan\_WRI-PAP-2026-003.docx

[Open the file](inputs/analysis_plan_WRI-PAP-2026-003.docx) · Word document, 39 KB

#### Pre-analysis plan: gift cards at mobile blood drives

Wekiva Research Institute, Labor and Health Economics Group  
Plan no. WRI-PAP-2026-003, filed with Research Compliance 14 January 2026, before randomization  
Principal investigator: Kwame Crabtree. Co-investigator: Adaeze Delgado. Data manager: Alejandra Esposito

##### 1. Question

Does advertising a gift card to everyone who comes to a blood drive raise the number of units collected, does a larger card raise it by more, and how much of any gain is donors who would otherwise have given at another collection nearby?

##### 2. Design

The partner, Cypress Regional Blood Center, gave us its list of organizations that host mobile drives. A host is eligible if it held at least two drives in calendar 2025 and has agreed dates for 2026. There are 240 eligible hosts in seven counties. Hosts are the unit of randomization, so a host keeps the same arm for every drive in the study period, 2 February to 30 September 2026.

| **Arm** | **Hosts** | **What donors are told and given**                                                                                         |
|---------|-----------|----------------------------------------------------------------------------------------------------------------------------|
| C       | 80        | Usual invitation by email, text and poster. No card.                                                                       |
| G10     | 80        | Usual invitation plus one line and a poster panel saying everyone who comes to donate receives a \$10 grocery e-gift card. |
| G20     | 80        | As G10, with a \$20 card.                                                                                                  |

The card goes to everyone who presents at the registration desk, whether or not they pass screening. This removes any reason to hide a health or travel history. Cards are non-transferable and cannot be redeemed for cash.

Randomization is stratified by host type (workplace, school/college, faith, community) and region (core: Orange and Seminole; outlying: Osceola, Lake, Volusia, Brevard, Polk), eight strata, with equal numbers per arm in each.

##### 3. Outcomes

| **Outcome**       | **Definition (per drive)**                                                                                                                                   | **Role**                 |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Units collected   | Whole blood units successfully drawn                                                                                                                         | Primary                  |
| Donors presenting | People registered at the desk                                                                                                                                | Secondary                |
| Deferral rate     | Donors deferred at screening / donors presenting                                                                                                             | Secondary (safety)       |
| First-time donors | Donors presenting with no earlier Cypress record                                                                                                             | Secondary                |
| Nearby units      | Units collected at other Cypress sessions within 5 miles of the drive and within 7 days before or after it (inclusive). Zero if there were no such sessions. | Secondary (displacement) |

##### 4. Estimation

For drive *d* at host *h* in stratum *s* and calendar month *m* we estimate by OLS, each drive weighted equally:

*Y*_(dh) *= α + β*₁₀*G10*_(h) *+ β*₂₀*G20*_(h) *+ γX*_(h) *+ δ*_(s) *+ λ*_(m) *+ ε*_(dh)

*X* is the host’s 2025 mean units per drive for units, deferral rate and first-time donors, and its 2025 mean donors presenting for donors presenting. For nearby units, *X* is measured at the drive: the sum of the 2025 average units of the sessions that fall inside the radius and window (zero if none). Standard errors are clustered by host.

**Sample.** All study drives that were held. Cancelled drives are left out, and we report how many there were by arm. Hosts that held no drive are reported in the sample flow.

**Assignment.** Drives are analyzed in the arm the host was assigned, whatever was handed out on the day.

**Hypotheses.** β10 = 0 and β20 = 0 for units are the two primary tests, with Holm-adjusted p-values reported beside the unadjusted ones. We also test β10 = β20. Secondary outcomes are reported with unadjusted p-values and described as secondary. 95% confidence intervals are given for the main estimates.

**Power.** With 80 hosts per arm and about three drives each, we expect to detect a difference of roughly 2.2 units per drive with 80% power at the 5% level.

##### 5. Net effect and cost

Net effect = effect on units at the drive + effect on nearby units.

Program cost per drive = cards issued × (face value + fulfillment fee) + promotion cost for each drive at which cards were offered, averaged over all held drives in the arm. Card spending at control drives, if any, is not counted.

Incentive cost per additional unit = program cost per drive / effect per drive. We report this for each arm against control, gross (units at the drive) and net (net effect), and for the step from \$10 to \$20. Intervals for the net effects and the cost ratios come from a bootstrap that resamples hosts within arm, 1,000 draws, percentile method. A ratio can behave badly when its denominator is close to zero. Where that makes an interval uninformative we will say so rather than lean on it.

##### 6. Subgroup and robustness

One subgroup: hosts above and below the median 2025 mean units per drive, taken over all 240 hosts. This is exploratory because the study is not powered for it.

Robustness checks:

- units without the baseline control (strata and months kept);

- units leaving out drives where the cards were not delivered as assigned, from the field log (codes CARDS SHORT, NO CARDS, CARDS IN ERROR);

- Poisson regression for units with log baseline units, same strata and months, clustered by host;

- nearby units at 3 miles and at 10 miles (7 days), and at 5 miles with a 14-day window.

Departures from this plan are listed in the report.

Signed: K. Crabtree, A. Delgado, 14 January 2026

## background\_and\_reading\_notes.docx

[Open the file](inputs/background_and_reading_notes.docx) · Word document, 39 KB

#### Background and reading notes, blood drive study

Adaeze, last tidied 8 December 2026. Facts about Cypress were checked with Jose Carpenter (Director of Donor Programs) and can go in the report.

##### The partner and the setting

- Cypress Regional Blood Center is a nonprofit that supplies hospitals in seven Central Florida counties. It collected about 148,000 whole blood units in 2025, roughly 60% at mobile drives and the rest at fixed donor centers.

- A mobile drive is run for a host (an employer, school or college, congregation, community group). The host gives the space and passes on the invitation. Cypress sends the coach, crew and reminders. A typical drive is 4 to 6 hours.

- A whole blood donor has to wait 56 days before giving again, so hosts are booked at least eight weeks apart. A donor who gives at a study drive cannot also give nearby the following week.

- Cypress did not use cards before the study, only T-shirts and snacks, which carried on in all three arms.

- FDA rules require a “paid donor” label on blood if the donor got something readily convertible to cash (21 CFR 606.121(c)(8)(v)). A non-transferable card with no cash value is not treated that way, which is why the cards were set up as they were. All units stayed labeled volunteer.

- Hosts and fixed centers appear only as codes in our files. The data use agreement (DUA 25-118) lets us publish results by arm, host type and region. It does not let us publish results for a single host.

- The study was reviewed by the Institute’s IRB and found exempt (IRB 25-0417, 9 December 2025).

- Money: the Institute’s Independent Research Fund paid for our time. Cypress paid for the cards and staffed the drives. It sees the report two weeks before release and can comment, but has no say over the findings.

- The nearby file holds every Cypress session within 10 miles and 14 days of a held study drive, other than the study hosts’ own drives. Cypress does not see what other blood suppliers collect.

##### Reading notes

**Titmuss, R. M. (1970). The gift relationship: From human blood to social policy. Allen & Unwin.**

Where the argument starts. Paying for blood may put off people who give out of altruism and draw in riskier donors. Two separate claims: less supply, worse quality.

**Bénabou, R., & Tirole, J. (2006). Incentives and prosocial behavior. American Economic Review, 96(5), 1652–1678.**

The theory for crowding out. People care about what giving says about them, and a reward muddies the signal. So a reward can lower giving, and small public ones are the likeliest to.

**Mellström, C., & Johannesson, M. (2008). Crowding out in blood donation: Was Titmuss right? Journal of the European Economic Association, 6(4), 845–863.**

Swedish field experiment with people who had not given before, offered about \$7 for a health exam to become a donor. Share willing fell among women, no significant effect among men. Letting them pass the money to charity undid the fall. Outcome is the exam, not a donation.

**Lacetera, N., Macis, M., & Slonim, R. (2012). Will there be blood? Incentives and displacement effects in pro-social behavior. American Economic Journal: Economic Policy, 4(1), 186–223.**

Closest to us. Nearly 14,000 American Red Cross drives plus a field experiment with gift cards. Incentives raise donations, more so as their value rises, with no rise in the share of ineligible donors. A good part of the gain is donors leaving neighboring drives, and that grows with value too.

**Lacetera, N., Macis, M., & Slonim, R. (2013). Economic rewards to motivate blood donations. Science, 340(6135), 927–928.**

Short policy piece. Looks across field studies with real donations and finds most rewards raised giving without harming safety. The evidence that went the other way came mostly from hypothetical surveys or lab settings.

**Lacetera, N., Macis, M., & Slonim, R. (2014). Rewarding volunteers: A field experiment. Management Science, 60(5), 1107–1129.**

Individual-level experiment with past donors, \$5, \$10 and \$15 cards. More giving at higher values, some movement between places, a short-term shift in timing, no long-run effect.

**Iajya, V., Lacetera, N., Macis, M., & Slonim, R. (2013). The effects of information, social and financial incentives on voluntary undirected blood donations: Evidence from a field experiment in Argentina. Social Science & Medicine, 98, 214–223.**

Supermarket vouchers raised donations at the higher values. Information and social recognition did nothing.

**Goette, L., & Stutzer, A. (2020). Blood donations and incentives: Evidence from a field experiment. Journal of Economic Behavior & Organization, 170, 52–74.**

Swiss Red Cross donors. A lottery ticket raised turnout, a free cholesterol test did not. Mostly people who give less often.

**Slonim, R., Wang, C., & Garbarino, E. (2014). The market for blood. Journal of Economic Perspectives, 28(2), 177–196.**

Good overview. Volunteer supply, no price to clear the market, so shortages and gluts. Useful for the opening.

##### What I think we add

Randomized at the host and kept for eight months, so it is the program a blood center would really run and not a one-off mailing. Displacement is measured inside the same experiment, and cost is put on a net basis. Cards going to everyone who turns up means most of them go to people who would have come anyway. That part of the cost needs explaining properly, because non-economists always miss it.

## codebook\_fieldlog\_costs.xlsx

[Open the file](inputs/codebook_fieldlog_costs.xlsx) · Excel workbook, 10 KB

**Sheet: Codebook**

| Codebook. Data locked 6 November 2026 (A. Esposito) |   |   |
|---|---|---|
| File | Variable | Meaning |
| hosts.csv | host\_id | Host code, one row per randomized host (240) |
| hosts.csv | host\_type | Workplace, School/college, Faith, Community |
| hosts.csv | county | County of the drive site |
| hosts.csv | region | Core = Orange, Seminole. Outlying = Osceola, Lake, Volusia, Brevard, Polk |
| hosts.csv | stratum | Randomization stratum, host type (WK, SC, FA, CM) and region (C, O) |
| hosts.csv | arm | Assigned arm: C, G10, G20 |
| hosts.csv | base\_drives | Drives held in calendar 2025 |
| hosts.csv | base\_units | Mean units per drive, 2025 |
| hosts.csv | base\_presented | Mean donors presenting per drive, 2025 |
| drives.csv | drive\_id | Drive number, one row per scheduled study drive |
| drives.csv | host\_id | Links to hosts.csv |
| drives.csv | drive\_date | Date held, or the scheduled date if cancelled |
| drives.csv | status | HELD or CANC (cancelled). Cancelled rows have no counts |
| drives.csv | arm | Assigned arm of the host |
| drives.csv | card\_offered | Card value in dollars actually put out at the drive. Differs from the assigned arm at a few drives, see Field log |
| drives.csv | hours\_open | Scheduled hours |
| drives.csv | beds | Donor beds staffed |
| drives.csv | appts | Appointments booked the evening before. Walk-ins are extra |
| drives.csv | presented | Donors registered at the desk |
| drives.csv | deferred | Donors deferred at screening |
| drives.csv | qns | Draws started but not usable (quantity not sufficient) |
| drives.csv | units | Units collected = presented − deferred − qns |
| drives.csv | first\_time | Of those presenting, donors with no earlier Cypress record |
| drives.csv | cards\_issued | Cards handed out. A few donors decline the card, so this runs a little under presented |
| nearby\_sessions.csv | drive\_id | Study drive. One row per study drive and nearby session, so a session can appear under more than one drive. A held drive that is not in the file had no session within 10 miles and 14 days |
| nearby\_sessions.csv | site\_id | Code of the other collection site |
| nearby\_sessions.csv | site\_kind | Fixed = donor center, Mobile = mobile drive outside the study |
| nearby\_sessions.csv | session\_date | Date of the other session |
| nearby\_sessions.csv | day\_offset | Session date minus study drive date, in days |
| nearby\_sessions.csv | distance\_mi | Straight-line miles from the study drive |
| nearby\_sessions.csv | units\_collected | Units collected at the session |
| nearby\_sessions.csv | site\_avg\_units\_2025 | That site’s average units per session in 2025 |

**Sheet: Field log**

| Field log, 2 February to 30 September 2026. Entries by Cypress crew leads, coded by A. Esposito |   |   |   |   |
|---|---|---|---|---|
| Date | Drive | Host | Code | Note |
| 2026-02-03 | D26-1109 | H-176 | HOST WITHDREW | Host contact left, host held no drives in the study period. |
| 2026-02-05 | D26-1125 | H-098 | HOST WITHDREW | Host moved to a different blood supplier before first drive. |
| 2026-02-09 | D26-1147 | H-151 | CARDS SHORT | Crew ran out of cards. 51 handed out; remaining donors told a card would be mailed, none were. |
| 2026-02-12 | D26-1163 | H-005 | CANCELLED | Host double-booked the hall. |
| 2026-02-20 | D26-1201 | H-149 | CANCELLED | Host double-booked the hall. |
| 2026-02-23 | D26-1211 | H-163 | HOST WITHDREW | Host moved to a different blood supplier before first drive. |
| 2026-03-02 | D26-1249 | H-074 | CARDS SHORT | Crew ran out of cards. 26 handed out; remaining donors told a card would be mailed, none were. |
| 2026-03-04 | D26-1267 | H-157 | HOST WITHDREW | Host moved to a different blood supplier before first drive. |
| 2026-03-06 | D26-1276 | H-087 | HOST WITHDREW | Host moved to a different blood supplier before first drive. |
| 2026-04-17 | D26-1375 | H-174 | CARDS IN ERROR | Control drive. Crew set out \$10 cards from the van until noon, 17 given before the supervisor pulled them. Not advertised. |
| 2026-04-20 | D26-1383 | H-129 | CANCELLED | Crew shortage, not rescheduled. |
| 2026-04-27 | D26-1428 | H-236 | NO CARDS | School district legal office asked that cards stop after the first drive. No cards at this or later drives for this host. Drives went ahead. |
| 2026-04-29 | D26-1440 | H-051 | LATE START | Crew held on I-4, opened 35 min late. |
| 2026-05-09 | D26-1483 | H-139 | LATE START | Generator fault on coach 3, opened 50 min late, stayed late to make up time. |
| 2026-05-11 | D26-1488 | H-059 | CANCELLED | Coach breakdown, not rescheduled. |
| 2026-05-18 | D26-1526 | H-083 | CANCELLED | Coach breakdown, not rescheduled. |
| 2026-05-26 | D26-1553 | H-036 | CARDS SHORT | Crew ran out of cards. 31 handed out; remaining donors told a card would be mailed, none were. |
| 2026-06-03 | D26-1573 | H-122 | CANCELLED | Host double-booked the hall. |
| 2026-07-17 | D26-1658 | H-160 | LATE START | Generator fault on coach 3, opened 50 min late, stayed late to make up time. |
| 2026-07-18 | D26-1659 | H-001 | CANCELLED | Crew shortage, not rescheduled. |
| 2026-07-29 | D26-1689 | H-065 | CANCELLED | Crew shortage, not rescheduled. |
| 2026-08-07 | D26-1704 | H-068 | CANCELLED | Tropical storm warning, not rescheduled. |
| 2026-08-14 | D26-1713 | H-207 | CANCELLED | Coach breakdown, not rescheduled. |
| 2026-08-24 | D26-1730 | H-042 | LATE START | Crew held on I-4, opened 35 min late. |
| 2026-08-31 | D26-1745 | H-154 | CARDS SHORT | Crew ran out of cards. 58 handed out; remaining donors told a card would be mailed, none were. |
| 2026-09-02 | D26-1750 | H-026 | CANCELLED | Tropical storm warning, not rescheduled. |
| 2026-09-04 | D26-1759 | H-222 | CANCELLED | Host double-booked the hall. |
| 2026-09-11 | D26-1771 | H-011 | CANCELLED | Host site flooded, not rescheduled. |
| 2026-09-15 | D26-1782 | H-114 | CARDS SHORT | Crew ran out of cards. 45 handed out; remaining donors told a card would be mailed, none were. |

**Sheet: Costs**

| Cost inputs, from Cypress finance (2026 dollars) |   |   |   |
|---|---|---|---|
| Item | Amount | Basis | Note |
| \$10 e-gift card, face value | 10 | per card issued | Cypress pays only for cards issued |
| \$20 e-gift card, face value | 20 | per card issued | As above |
| Fulfillment fee | 0.95 | per card issued | Same for both values |
| Promotion | 24 | per drive with cards offered | Poster panel and the extra email/text line |
| Variable cost of a unit collected by Cypress | 109 | per unit | Collection supplies, testing and processing. Leaves out crew and coach, which are fixed for a scheduled drive. Leaves out cards |
| Unit bought from another blood center | 285 | per unit | Average 2026 price, tested and processed, freight included. What Cypress pays when it is short |

## drives.csv

[Open the file](inputs/drives.csv) · CSV table, 40 KB

| drive\_id | host\_id | drive\_date | status | arm | card\_offered | hours\_open | beds | appts | presented | deferred | qns | units | first\_time | cards\_issued |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D26-1101 | H-081 | 2026-02-02 | HELD | G20 | 20 | 4 | 3 | 22 | 29 | 5 | 2 | 22 | 8 | 25 |
| D26-1102 | H-119 | 2026-02-02 | HELD | G20 | 20 | 6 | 5 | 34 | 38 | 8 | 3 | 27 | 8 | 36 |
| D26-1103 | H-127 | 2026-02-02 | HELD | C | 0 | 4 | 5 | 27 | 43 | 6 | 2 | 35 | 11 | 0 |
| D26-1104 | H-199 | 2026-02-02 | HELD | G20 | 20 | 5 | 6 | 50 | 59 | 8 | 3 | 48 | 10 | 57 |
| D26-1105 | H-020 | 2026-02-03 | HELD | C | 0 | 6 | 4 | 26 | 32 | 6 | 0 | 26 | 11 | 0 |
| D26-1106 | H-105 | 2026-02-03 | HELD | C | 0 | 4 | 3 | 17 | 26 | 8 | 0 | 18 | 6 | 0 |
| D26-1107 | H-109 | 2026-02-03 | HELD | C | 0 | 4 | 7 | 55 | 65 | 7 | 6 | 52 | 22 | 0 |
| D26-1108 | H-123 | 2026-02-03 | HELD | C | 0 | 5 | 5 | 33 | 43 | 4 | 0 | 39 | 10 | 0 |
| D26-1109 | H-176 | 2026-02-03 | CANC | C |   |   |   |   |   |   |   |   |   |   |
| D26-1110 | H-012 | 2026-02-04 | HELD | G20 | 20 | 6 | 6 | 34 | 51 | 6 | 1 | 44 | 19 | 48 |
| D26-1111 | H-028 | 2026-02-04 | HELD | G20 | 20 | 5 | 4 | 25 | 29 | 10 | 1 | 18 | 5 | 28 |
| D26-1112 | H-042 | 2026-02-04 | HELD | C | 0 | 4 | 6 | 39 | 50 | 6 | 1 | 43 | 14 | 0 |
| D26-1113 | H-055 | 2026-02-04 | HELD | G10 | 10 | 4 | 3 | 28 | 30 | 2 | 0 | 28 | 7 | 30 |
| D26-1114 | H-061 | 2026-02-04 | HELD | G10 | 10 | 6 | 5 | 44 | 43 | 2 | 3 | 38 | 22 | 41 |
| D26-1115 | H-094 | 2026-02-04 | HELD | C | 0 | 5 | 4 | 30 | 39 | 6 | 2 | 31 | 6 | 0 |
| D26-1116 | H-107 | 2026-02-04 | HELD | G20 | 20 | 5 | 3 | 15 | 20 | 2 | 2 | 16 | 3 | 20 |
| D26-1117 | H-140 | 2026-02-04 | HELD | G10 | 10 | 6 | 3 | 17 | 22 | 2 | 1 | 19 | 5 | 22 |
| D26-1118 | H-154 | 2026-02-04 | HELD | G20 | 20 | 4 | 8 | 82 | 103 | 14 | 5 | 84 | 13 | 96 |
| D26-1119 | H-155 | 2026-02-04 | HELD | G10 | 10 | 6 | 3 | 37 | 41 | 4 | 0 | 37 | 11 | 39 |
| D26-1120 | H-188 | 2026-02-04 | HELD | G10 | 10 | 5 | 5 | 28 | 38 | 4 | 0 | 34 | 4 | 33 |
| D26-1121 | H-216 | 2026-02-04 | HELD | C | 0 | 5 | 5 | 23 | 31 | 3 | 0 | 28 | 9 | 0 |
| D26-1122 | H-217 | 2026-02-04 | HELD | G10 | 10 | 6 | 4 | 26 | 33 | 6 | 2 | 25 | 4 | 30 |
| D26-1123 | H-060 | 2026-02-05 | HELD | C | 0 | 4 | 4 | 26 | 32 | 5 | 0 | 27 | 8 | 0 |
| D26-1124 | H-093 | 2026-02-05 | HELD | G10 | 10 | 6 | 4 | 22 | 24 | 5 | 0 | 19 | 1 | 24 |
| D26-1125 | H-098 | 2026-02-05 | CANC | G20 |   |   |   |   |   |   |   |   |   |   |
| D26-1126 | H-222 | 2026-02-05 | HELD | G10 | 10 | 6 | 4 | 21 | 28 | 9 | 0 | 19 | 1 | 25 |
| D26-1127 | H-224 | 2026-02-05 | HELD | G20 | 20 | 5 | 5 | 35 | 41 | 5 | 1 | 35 | 6 | 40 |
| D26-1128 | H-238 | 2026-02-05 | HELD | C | 0 | 6 | 4 | 25 | 29 | 3 | 1 | 25 | 5 | 0 |
| D26-1129 | H-164 | 2026-02-06 | HELD | C | 0 | 4 | 3 | 13 | 18 | 5 | 2 | 11 | 1 | 0 |
| D26-1130 | H-194 | 2026-02-06 | HELD | G20 | 20 | 5 | 4 | 22 | 29 | 2 | 0 | 27 | 3 | 28 |
| D26-1131 | H-209 | 2026-02-06 | HELD | C | 0 | 6 | 3 | 18 | 26 | 6 | 0 | 20 | 5 | 0 |
| D26-1132 | H-235 | 2026-02-06 | HELD | C | 0 | 4 | 4 | 29 | 33 | 1 | 4 | 28 | 7 | 0 |
| D26-1133 | H-237 | 2026-02-06 | HELD | G20 | 20 | 6 | 6 | 34 | 47 | 4 | 1 | 42 | 5 | 41 |
| D26-1134 | H-240 | 2026-02-06 | HELD | C | 0 | 6 | 5 | 35 | 48 | 6 | 3 | 39 | 6 | 0 |
| D26-1135 | H-002 | 2026-02-09 | HELD | C | 0 | 5 | 4 | 25 | 33 | 3 | 3 | 27 | 8 | 0 |
| D26-1136 | H-013 | 2026-02-09 | HELD | G20 | 20 | 6 | 3 | 26 | 36 | 6 | 1 | 29 | 8 | 35 |
| D26-1137 | H-018 | 2026-02-09 | HELD | C | 0 | 5 | 4 | 30 | 37 | 5 | 5 | 27 | 9 | 0 |
| D26-1138 | H-023 | 2026-02-09 | HELD | G20 | 20 | 5 | 6 | 53 | 61 | 6 | 2 | 53 | 14 | 58 |
| D26-1139 | H-051 | 2026-02-09 | HELD | G20 | 20 | 4 | 7 | 53 | 64 | 8 | 1 | 55 | 14 | 62 |
| D26-1140 | H-053 | 2026-02-09 | HELD | G20 | 20 | 5 | 4 | 35 | 35 | 1 | 3 | 31 | 8 | 32 |
| D26-1141 | H-058 | 2026-02-09 | HELD | G20 | 20 | 6 | 6 | 32 | 39 | 8 | 2 | 29 | 10 | 37 |
| D26-1142 | H-090 | 2026-02-09 | HELD | G10 | 10 | 5 | 3 | 22 | 34 | 1 | 1 | 32 | 11 | 33 |
| D26-1143 | H-091 | 2026-02-09 | HELD | C | 0 | 4 | 4 | 30 | 38 | 4 | 0 | 34 | 16 | 0 |
| D26-1144 | H-092 | 2026-02-09 | HELD | C | 0 | 5 | 4 | 29 | 39 | 8 | 1 | 30 | 5 | 0 |
| D26-1145 | H-096 | 2026-02-09 | HELD | C | 0 | 4 | 5 | 49 | 56 | 7 | 3 | 46 | 20 | 0 |
| D26-1146 | H-118 | 2026-02-09 | HELD | G10 | 10 | 4 | 4 | 22 | 28 | 4 | 1 | 23 | 5 | 25 |
| D26-1147 | H-151 | 2026-02-09 | HELD | G20 | 20 | 4 | 7 | 60 | 73 | 10 | 2 | 61 | 22 | 51 |
| D26-1148 | H-153 | 2026-02-09 | HELD | G20 | 20 | 4 | 3 | 18 | 27 | 4 | 1 | 22 | 6 | 25 |
| D26-1149 | H-172 | 2026-02-09 | HELD | C | 0 | 5 | 4 | 16 | 22 | 2 | 0 | 20 | 3 | 0 |
| D26-1150 | H-205 | 2026-02-09 | HELD | C | 0 | 5 | 3 | 19 | 24 | 1 | 0 | 23 | 6 | 0 |
| D26-1151 | H-206 | 2026-02-09 | HELD | C | 0 | 5 | 3 | 12 | 16 | 2 | 1 | 13 | 2 | 0 |
| D26-1152 | H-049 | 2026-02-10 | HELD | C | 0 | 4 | 3 | 35 | 44 | 5 | 2 | 37 | 3 | 0 |
| D26-1153 | H-080 | 2026-02-10 | HELD | G10 | 10 | 4 | 6 | 60 | 64 | 9 | 4 | 51 | 15 | 62 |
| D26-1154 | H-102 | 2026-02-10 | HELD | G20 | 20 | 5 | 4 | 22 | 32 | 7 | 2 | 23 | 7 | 30 |
| D26-1155 | H-185 | 2026-02-10 | HELD | C | 0 | 6 | 6 | 34 | 49 | 6 | 2 | 41 | 12 | 0 |
| D26-1156 | H-204 | 2026-02-10 | HELD | G10 | 10 | 6 | 4 | 37 | 40 | 3 | 3 | 34 | 17 | 39 |
| D26-1157 | H-022 | 2026-02-11 | HELD | G10 | 10 | 4 | 5 | 33 | 41 | 4 | 2 | 35 | 15 | 38 |
| D26-1158 | H-044 | 2026-02-11 | HELD | G20 | 20 | 4 | 3 | 21 | 29 | 6 | 3 | 20 | 7 | 27 |
| D26-1159 | H-077 | 2026-02-11 | HELD | G20 | 20 | 5 | 3 | 27 | 32 | 3 | 0 | 29 | 4 | 29 |

… (639 more rows in the original file)

## hosts.csv

[Open the file](inputs/hosts.csv) · CSV table, 12 KB

| host\_id | host\_type | county | region | stratum | arm | base\_drives | base\_units | base\_presented |
|---|---|---|---|---|---|---|---|---|
| H-001 | Community | Osceola | Outlying | CM-O | G20 | 6 | 25.7 | 31.3 |
| H-002 | Community | Orange | Core | CM-C | C | 4 | 22.0 | 26.8 |
| H-003 | School/college | Orange | Core | SC-C | G10 | 4 | 26.4 | 32.4 |
| H-004 | School/college | Seminole | Core | SC-C | C | 2 | 40.6 | 50.0 |
| H-005 | Community | Osceola | Outlying | CM-O | G10 | 5 | 33.8 | 41.1 |
| H-006 | Workplace | Orange | Core | WK-C | G10 | 6 | 26.6 | 32.4 |
| H-007 | School/college | Orange | Core | SC-C | G20 | 5 | 21.3 | 25.5 |
| H-008 | Workplace | Seminole | Core | WK-C | G10 | 2 | 45.9 | 56.8 |
| H-009 | Faith | Polk | Outlying | FA-O | G10 | 2 | 31.4 | 38.5 |
| H-010 | Community | Brevard | Outlying | CM-O | C | 6 | 17.6 | 21.7 |
| H-011 | Community | Osceola | Outlying | CM-O | G20 | 2 | 28.2 | 35.2 |
| H-012 | School/college | Polk | Outlying | SC-O | G20 | 4 | 39.9 | 45.9 |
| H-013 | Community | Orange | Core | CM-C | G20 | 4 | 18.6 | 22.3 |
| H-014 | Workplace | Orange | Core | WK-C | G20 | 6 | 26.2 | 32.4 |
| H-015 | Community | Seminole | Core | CM-C | G10 | 2 | 20.6 | 25.0 |
| H-016 | Community | Osceola | Outlying | CM-O | G20 | 4 | 38.4 | 47.0 |
| H-017 | School/college | Seminole | Core | SC-C | C | 4 | 34.9 | 43.5 |
| H-018 | Workplace | Volusia | Outlying | WK-O | C | 5 | 24.7 | 30.1 |
| H-019 | Community | Volusia | Outlying | CM-O | G10 | 3 | 23.3 | 28.4 |
| H-020 | School/college | Orange | Core | SC-C | C | 6 | 27.1 | 32.2 |
| H-021 | School/college | Osceola | Outlying | SC-O | G20 | 5 | 41.1 | 49.4 |
| H-022 | School/college | Osceola | Outlying | SC-O | G10 | 6 | 30.6 | 37.6 |
| H-023 | Workplace | Osceola | Outlying | WK-O | G20 | 3 | 34.2 | 40.6 |
| H-024 | School/college | Orange | Core | SC-C | C | 6 | 26.7 | 32.4 |
| H-025 | Community | Polk | Outlying | CM-O | G20 | 5 | 17.8 | 21.0 |
| H-026 | Community | Brevard | Outlying | CM-O | C | 6 | 23.3 | 27.2 |
| H-027 | Workplace | Polk | Outlying | WK-O | G20 | 4 | 30.1 | 34.0 |
| H-028 | Faith | Polk | Outlying | FA-O | G20 | 6 | 20.2 | 23.5 |
| H-029 | Workplace | Orange | Core | WK-C | G20 | 3 | 36.9 | 44.5 |
| H-030 | School/college | Orange | Core | SC-C | G20 | 3 | 37.6 | 44.0 |
| H-031 | Faith | Orange | Core | FA-C | C | 3 | 24.0 | 28.3 |
| H-032 | Community | Polk | Outlying | CM-O | G10 | 5 | 37.6 | 45.1 |
| H-033 | Community | Orange | Core | CM-C | G20 | 4 | 13.3 | 16.5 |
| H-034 | School/college | Seminole | Core | SC-C | G20 | 6 | 24.5 | 30.6 |
| H-035 | Faith | Polk | Outlying | FA-O | G10 | 4 | 24.6 | 29.8 |
| H-036 | Workplace | Orange | Core | WK-C | G10 | 5 | 35.2 | 43.4 |
| H-037 | Workplace | Orange | Core | WK-C | G10 | 5 | 37.1 | 43.4 |
| H-038 | Workplace | Orange | Core | WK-C | G10 | 3 | 35.4 | 42.7 |
| H-039 | Faith | Volusia | Outlying | FA-O | G20 | 5 | 19.7 | 23.7 |
| H-040 | School/college | Lake | Outlying | SC-O | G10 | 3 | 27.6 | 32.8 |
| H-041 | Workplace | Seminole | Core | WK-C | C | 4 | 34.4 | 41.3 |
| H-042 | School/college | Seminole | Core | SC-C | C | 2 | 38.6 | 44.0 |
| H-043 | Workplace | Brevard | Outlying | WK-O | G20 | 3 | 31.2 | 38.7 |
| H-044 | Workplace | Orange | Core | WK-C | G20 | 5 | 19.0 | 23.1 |
| H-045 | Workplace | Brevard | Outlying | WK-O | G10 | 6 | 25.3 | 30.5 |
| H-046 | Workplace | Orange | Core | WK-C | G10 | 6 | 9.6 | 11.6 |
| H-047 | Workplace | Orange | Core | WK-C | G20 | 5 | 27.1 | 32.9 |
| H-048 | Workplace | Orange | Core | WK-C | C | 5 | 32.6 | 37.9 |
| H-049 | Workplace | Orange | Core | WK-C | C | 2 | 29.6 | 36.8 |
| H-050 | Faith | Brevard | Outlying | FA-O | G20 | 4 | 14.6 | 18.1 |
| H-051 | Workplace | Brevard | Outlying | WK-O | G20 | 3 | 40.9 | 48.3 |
| H-052 | Faith | Polk | Outlying | FA-O | G20 | 4 | 26.0 | 32.1 |
| H-053 | Faith | Seminole | Core | FA-C | G20 | 6 | 25.7 | 31.1 |
| H-054 | Workplace | Osceola | Outlying | WK-O | C | 4 | 16.7 | 20.4 |
| H-055 | School/college | Orange | Core | SC-C | G10 | 5 | 16.0 | 19.4 |
| H-056 | Workplace | Orange | Core | WK-C | G10 | 3 | 27.9 | 32.4 |
| H-057 | Workplace | Seminole | Core | WK-C | G10 | 4 | 28.8 | 35.2 |
| H-058 | School/college | Brevard | Outlying | SC-O | G20 | 2 | 33.0 | 41.1 |
| H-059 | School/college | Volusia | Outlying | SC-O | G20 | 3 | 38.3 | 45.4 |

… (181 more rows in the original file)

## nearby\_sessions.csv

[Open the file](inputs/nearby_sessions.csv) · CSV table, 519 KB

| drive\_id | site\_id | site\_kind | session\_date | day\_offset | distance\_mi | units\_collected | site\_avg\_units\_2025 |
|---|---|---|---|---|---|---|---|
| D26-1101 | S-206 | Mobile | 2026-01-19 | -14 | 9.4 | 25 | 27.2 |
| D26-1101 | S-219 | Fixed | 2026-01-19 | -14 | 1.3 | 26 | 26.7 |
| D26-1101 | S-223 | Fixed | 2026-01-19 | -14 | 8.9 | 30 | 27.7 |
| D26-1101 | S-217 | Mobile | 2026-01-23 | -10 | 8.9 | 18 | 20.3 |
| D26-1101 | S-218 | Mobile | 2026-01-23 | -10 | 3.4 | 33 | 24.1 |
| D26-1101 | S-224 | Fixed | 2026-01-23 | -10 | 4.8 | 23 | 18.5 |
| D26-1101 | S-219 | Fixed | 2026-01-27 | -6 | 1.3 | 21 | 26.7 |
| D26-1101 | S-223 | Fixed | 2026-01-27 | -6 | 8.9 | 30 | 27.7 |
| D26-1101 | S-224 | Fixed | 2026-01-29 | -4 | 4.8 | 21 | 18.5 |
| D26-1101 | S-221 | Fixed | 2026-01-31 | -2 | 6.3 | 21 | 28.7 |
| D26-1101 | S-206 | Mobile | 2026-02-02 | 0 | 9.4 | 27 | 27.2 |
| D26-1101 | S-219 | Fixed | 2026-02-03 | 1 | 1.3 | 28 | 26.7 |
| D26-1101 | S-223 | Fixed | 2026-02-03 | 1 | 8.9 | 24 | 27.7 |
| D26-1101 | S-225 | Mobile | 2026-02-05 | 3 | 4.6 | 15 | 18.2 |
| D26-1101 | S-218 | Mobile | 2026-02-06 | 4 | 3.4 | 19 | 24.1 |
| D26-1101 | S-224 | Fixed | 2026-02-06 | 4 | 4.8 | 18 | 18.5 |
| D26-1101 | S-219 | Fixed | 2026-02-10 | 8 | 1.3 | 24 | 26.7 |
| D26-1101 | S-220 | Mobile | 2026-02-10 | 8 | 1.7 | 25 | 24.1 |
| D26-1101 | S-223 | Fixed | 2026-02-10 | 8 | 8.9 | 28 | 27.7 |
| D26-1101 | S-224 | Fixed | 2026-02-12 | 10 | 4.8 | 11 | 18.5 |
| D26-1101 | S-221 | Fixed | 2026-02-14 | 12 | 6.3 | 28 | 28.7 |
| D26-1101 | S-222 | Mobile | 2026-02-14 | 12 | 8.1 | 20 | 20.3 |
| D26-1101 | S-223 | Fixed | 2026-02-16 | 14 | 8.9 | 30 | 27.7 |
| D26-1102 | S-206 | Mobile | 2026-01-19 | -14 | 6.2 | 25 | 27.2 |
| D26-1102 | S-219 | Fixed | 2026-01-19 | -14 | 7.7 | 26 | 26.7 |
| D26-1102 | S-208 | Fixed | 2026-01-22 | -11 | 2.1 | 33 | 29.1 |
| D26-1102 | S-217 | Mobile | 2026-01-23 | -10 | 1.1 | 18 | 20.3 |
| D26-1102 | S-224 | Fixed | 2026-01-23 | -10 | 9.8 | 23 | 18.5 |
| D26-1102 | S-203 | Mobile | 2026-01-27 | -6 | 8.3 | 23 | 25.0 |
| D26-1102 | S-219 | Fixed | 2026-01-27 | -6 | 7.7 | 21 | 26.7 |
| D26-1102 | S-208 | Fixed | 2026-01-29 | -4 | 2.1 | 24 | 29.1 |
| D26-1102 | S-224 | Fixed | 2026-01-29 | -4 | 9.8 | 21 | 18.5 |
| D26-1102 | S-205 | Mobile | 2026-01-31 | -2 | 3.1 | 18 | 20.9 |
| D26-1102 | S-221 | Fixed | 2026-01-31 | -2 | 2.7 | 21 | 28.7 |
| D26-1102 | S-206 | Mobile | 2026-02-02 | 0 | 6.2 | 27 | 27.2 |
| D26-1102 | S-211 | Mobile | 2026-02-02 | 0 | 6.7 | 28 | 24.1 |
| D26-1102 | S-219 | Fixed | 2026-02-03 | 1 | 7.7 | 28 | 26.7 |
| D26-1102 | S-216 | Mobile | 2026-02-04 | 2 | 6.2 | 26 | 24.8 |
| D26-1102 | S-208 | Fixed | 2026-02-05 | 3 | 2.1 | 29 | 29.1 |
| D26-1102 | S-210 | Mobile | 2026-02-05 | 3 | 7.5 | 29 | 26.0 |
| D26-1102 | S-224 | Fixed | 2026-02-06 | 4 | 9.8 | 18 | 18.5 |
| D26-1102 | S-213 | Mobile | 2026-02-07 | 5 | 8.8 | 29 | 21.9 |
| D26-1102 | S-219 | Fixed | 2026-02-10 | 8 | 7.7 | 24 | 26.7 |
| D26-1102 | S-220 | Mobile | 2026-02-10 | 8 | 7.3 | 25 | 24.1 |
| D26-1102 | S-204 | Mobile | 2026-02-12 | 10 | 3.0 | 15 | 16.4 |
| D26-1102 | S-208 | Fixed | 2026-02-12 | 10 | 2.1 | 28 | 29.1 |
| D26-1102 | S-224 | Fixed | 2026-02-12 | 10 | 9.8 | 11 | 18.5 |
| D26-1102 | S-221 | Fixed | 2026-02-14 | 12 | 2.7 | 28 | 28.7 |
| D26-1102 | S-203 | Mobile | 2026-02-16 | 14 | 8.3 | 22 | 25.0 |
| D26-1103 | S-242 | Mobile | 2026-01-19 | -14 | 2.3 | 22 | 19.5 |
| D26-1103 | S-236 | Fixed | 2026-01-20 | -13 | 5.4 | 20 | 18.6 |
| D26-1103 | S-243 | Mobile | 2026-01-22 | -11 | 8.2 | 22 | 22.1 |
| D26-1103 | S-239 | Fixed | 2026-01-24 | -9 | 7.4 | 23 | 26.1 |
| D26-1103 | S-236 | Fixed | 2026-01-28 | -5 | 5.4 | 21 | 18.6 |
| D26-1103 | S-239 | Fixed | 2026-01-31 | -2 | 7.4 | 24 | 26.1 |
| D26-1103 | S-240 | Mobile | 2026-02-02 | 0 | 4.6 | 18 | 20.5 |
| D26-1103 | S-237 | Mobile | 2026-02-03 | 1 | 4.1 | 27 | 30.9 |
| D26-1103 | S-236 | Fixed | 2026-02-04 | 2 | 5.4 | 19 | 18.6 |
| D26-1103 | S-242 | Mobile | 2026-02-05 | 3 | 2.3 | 20 | 19.5 |

… (11,165 more rows in the original file)
