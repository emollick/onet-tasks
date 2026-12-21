# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Alvarez\_CV\_2026.docx

[Open the file](inputs/Alvarez_CV_2026.docx) · Word document, 37 KB

Associate Professor, Computing and Information Science  
Hallidie College, 480 Natoma Street, San Francisco, CA 94103  
gabriel.alvarez@hallidie.edu \| 415-555-0162

#### Positions

2021 to now Associate Professor, Computing and Information Science, Hallidie College (full time, tenured)

2015 to 2021 Assistant Professor, Computing and Information Science, Hallidie College

2007 to 2010 Software engineer, build and release tools, Larkspur Data Systems, Oakland, CA

#### Education

2015 Ph.D., Computer Science, University of California, Davis. Dissertation on regression test selection for dynamically typed languages.

2007 B.S., Computer Science, San Francisco State University

#### Selected publications

Undergraduate co-authors are marked with an asterisk.

1.  Alvarez, G., and Gray, J.\* (2026). Rerunning on a budget: early results from 26 small Python projects. Poster, Bay Area Undergraduate Computing Research Day, San Francisco, February 2026.

2.  Alvarez, G., and Nguyen, V. (2023). How many reruns are enough? Interval estimates for intermittent test failures. Pacific Small College Computing Conference, 41-50.

3.  Alvarez, G., Okafor, T.\*, and Lindqvist, M.\* (2021). What changes when a small project adopts continuous integration: a study of 60 Python repositories. Pacific Small College Computing Conference, 112-121.

4.  Alvarez, G. (2018). Import-level test selection for Python. Workshop on Practical Regression Testing, 9-16.

#### Grants

2025 to 2026 Hallidie Faculty Research Fund, \$6,500. Pilot study of flaky tests in small open-source projects. PI.

2022 to 2023 Larkspur Data Systems Community Fund, \$12,000. Paid summer research for two undergraduates on continuous integration logs. PI. Completed on time, two student co-authored outputs.

#### Software

pickrun Pytest plugin for import-level test selection. Apache-2.0. Maintained since 2018 with student contributors.

#### Teaching and mentoring

Courses Software Engineering, Operating Systems, Data Structures, Senior Project. Standard load is three courses a term.

Research Supervised 11 undergraduate researchers since 2016. Four went on to graduate study in computing, six to software engineering jobs, one is still enrolled (J. Gray).

#### Service

2023 to now Member, Hallidie Faculty Senate

2022 to now Organizer, Hallidie spring campus research night

## Alvarez\_working\_notes\_flaky\_tests.docx

[Open the file](inputs/Alvarez_working_notes_flaky_tests.docx) · Word document, 40 KB

G. Alvarez. Last updated March 5, 2026. For my own use when I write the Tolliver proposal.

#### The idea

A flaky test passes and fails on the same code. You find one by rerunning. Big companies can rerun everything hundreds of times. A library kept going by one or two volunteers on a free CI allowance cannot, so people hit retry and stop trusting red builds, and real bugs go through.

Most published detection work either assumes large rerun budgets or predicts flakiness once from code features and stops there. Nobody I have read treats it as a budget problem: given one traced run and N minutes of CI time, which test should be rerun next, in what order, and when should you stop? That is the gap. Small Python projects are also under-described. Gruber et al. cover PyPI broadly but do not look at detection cost.

#### Research questions

- RQ1. How common are flaky tests in small Python projects, what causes them, and how many reruns does it take to see them?

- RQ2. Can one traced run plus adaptive scheduling find most flaky tests at a small fraction of full rerun cost? Target on held-out projects: at least 80% of the flaky tests found by 1,000 reruns, using no more than 20% of the CPU time.

- RQ3. When maintainers of small projects get a short report with likely cause and a command that reproduces the failure, do they act on it within 90 days? What gets in the way?

#### Pilot (Oct to Dec 2025)

- All results are in flaky_pilot_data.xlsx. The README sheet explains the columns. Take the headline numbers from there: prevalence, cause mix, rater agreement, how many reruns were needed, and the replay at 10% and 20% of tests.

- Replay = pretend we had only rerun the top-ranked tests. It uses the same 300 runs, so it is a ranking test only. No adaptive scheduling has been tried yet.

- Things to be straight about: 26 projects is small. A few projects hold a lot of the flaky tests. New flaky tests were still turning up late in the 300 runs, so prevalence is a floor. That is why the main study uses 1,000.

- Order-dependent tests are the catch. Most never fail in the default order, and rerunning one alone will not expose it. Replay ignores that cost. The scheduler has to handle it (below).

#### Design, main study

- Sample: 300 development projects (Year 1) and 100 held-out projects (Year 2, drawn fresh, not touched until the method is frozen). Same entry rules as the pilot: public, on PyPI, pytest suite with at least 30 tests, 1 to 5 active maintainers, commit in the last 12 months, builds reproducibly in a container. Stratify by suite size and by domain.

- Reference truth: 1,000 full-suite runs per project on one pinned commit, half default order and half random order. Plus one traced run per project, whose cost is small enough to ignore.

- Labels: stratified sample of 500 flaky tests, two raters each, Cohen's kappa, settle by discussion. In the pilot a label took about 25 minutes per rater.

- Model: start from the pilot's logistic regression. Try gradient-boosted trees. Split by project, never by test. Calibrate the scores, because the scheduler needs real probabilities.

- Scheduler: each test gets a Beta prior on its failure rate, centered using the model score. After each batch, update and spend the next batch where the expected chance of a first failure per CPU-second is highest. Two kinds of batch: (a) the test by itself or in a small group, for timing, network, randomness, concurrency; (b) the test in short random orders with tests that write shared state, for order dependency. Stop when the budget is gone or the expected gain drops under a threshold.

- Compare against: uniform reruns, shortest test first, and the static ranking with no updating.

- Measure: share of reference flaky tests found at 5, 10, 20 and 50% of full rerun CPU time, pooled and per project. Bootstrap over projects for 95% intervals. Vikram says to resample projects and not tests, since tests in one project are not independent.

- RQ3: offer reports to held-out projects with confirmed flaky tests, one report per project, through whatever channel the project prefers, stop if they say no. Expect about 40 to accept. Track fixed / acknowledged / no response at 90 days. Interview 30 maintainers for 30 minutes by video, \$75 each. Goes to the Hallidie IRB in fall 2027, before any contact with maintainers.

#### If it goes wrong

- Too many projects will not build: pilot lost 1 of 27. Draw 20% extra.

- Adaptive scheduling does not beat the static ranking: still publishable, and the dataset and the simple ranking tool stand on their own.

- Maintainers do not answer: widen to Year 1 projects.

#### Compute and storage for the budget

- Compute = projects x 1,000 runs x mean suite_vcpu_min from the pilot (the mean across the 26 projects, setup included), times the overhead factor in Willie's email. 300 projects in Year 1, 100 in Year 2. Scheduler replay runs on the logs and costs next to nothing.

- Storage: average 3 TB through Year 1, 4 TB through Year 2, twelve months each.

#### People

- Me: one month of summer in each year and one course release each spring (2027, 2028). Normal load is three courses a term. I lead design, the model, the scheduler and the writing.

- Two undergraduate researchers both years. Term: 8 hours a week each for 30 weeks. Summer: 35 hours a week each for 10 weeks. Kai Burton (sophomore now, helping with the harness this spring) has said yes for Year 1. Recruit the other through the CIS evening lab sections and the Working Scholars office, open call, pick on interest and one short exercise, not GPA.

- Year 1 students: harness, sampling, builds, labeling, RQ1 analysis. Year 2: scheduler experiments, held-out evaluation, reports to maintainers, interviews (after human-subjects training).

- Mentoring: 45-minute evening group meeting every week, one-to-one every other week, paired code review, each student owns one question and presents it at the spring campus research night. Jordan Gray did the pilot this way and is the model to copy. He graduates in May.

- Vikram Nguyen (Statistics) will look over the analysis plan. Willie Huang (Research Computing) looks after the cloud account. Neither is paid by the grant.

#### College facts (Institutional Research fact sheet, fall 2025)

- 1,870 students, 265 in CIS majors. Classes mostly evenings and Saturdays. 68% work 20 or more hours a week, 47% first generation, 41% Pell. Bachelor's degrees and one professional master's, no doctoral programs. 212 employees.

- Unpaid or daytime-only research does not work for our students. That is the case for paid hours in the evening and full-time paid summers.

#### Timeline, rough

| When            | What                                                                                                                                |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Sep to Dec 2026 | Hire second student. Sampling frame, container builds, harness v1. Grantee meeting in October.                                      |
| Jan to May 2027 | 1,000-run campaign on 300 projects. Traced runs. Labeling starts. (Course release)                                                  |
| Jun to Aug 2027 | Finish labels. RQ1 analysis. Model fitting. Dataset v1 released.                                                                    |
| Sep to Dec 2027 | RQ1 paper submitted. Scheduler built and tuned on development projects. IRB. Method frozen in December. Grantee meeting in October. |
| Jan to May 2028 | Held-out campaign on 100 projects and evaluation. Reports to maintainers go out, 90-day clock starts. (Course release)              |
| Jun to Aug 2028 | Interviews. RQ1 paper presented (June). RQ2/RQ3 paper submitted. Tool v1.0 and full dataset released.                               |

#### Outputs

- Tool: pytest plugin plus a GitHub Action, Apache-2.0, public repository from month one, archived on Zenodo at each release.

- Data: run logs, traced features, labels, under CC BY 4.0 on Zenodo. Project names included only after maintainers have been told. Interview recordings and transcripts stay private, and only de-identified themes are published.

- Papers: one on RQ1, one on RQ2/RQ3, at software testing or software engineering venues such as ICST, ISSTA or MSR. Preprints on arXiv.

- Travel for the June 2028 conference: me and both students, US location assumed, 3 nights and 4 days each. \$1,000 for publication charges in Year 2.

## HC\_Budget\_Rates\_SP-26-031.pdf

[Open the file](inputs/HC_Budget_Rates_SP-26-031.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
Hallidie College | Office of Sponsored Programs | SP-26-031
Page 1
Hallidie College
Office of Sponsored Programs
Proposal budget rates: Tolliver Foundation SCCR 2026
Prepared for
Gabriel Alvarez, Computing and Information Science (proposal SP-26-031)
Prepared by
Monique Ellis, Director of Sponsored Programs, March 6, 2026
Applicant legal name
Hallidie College (California nonprofit public benefit corporation)
Address
480 Natoma Street, San Francisco, CA 94103
Authorized official
Jerry Hansen, Vice President for Finance and Administration,
jerry.hansen@hallidie.edu
A. Faculty compensation
Item
Year 1
Sep 2026 - Aug 2027
Year 2
Sep 2027 - Aug 2028
Notes
Salary increase
3.0%
3.0%
Applied each September 1 to the
academic-year base
Summer salary
1/9 of that year's
academic-year base
per month
Same
G. Alvarez 2025-26 academic-year
base: $118,800 (nine months)
Fringe, faculty summer
salary
8.6%
8.6%
Course release, per
course
$9,400
$9,680
Replacement instructor cost.
Includes fringe. Do not add faculty
fringe.
B. Undergraduate research assistants
Item
Year 1
Year 2
Notes
Hourly rate
$22.00
$22.75
Same rate for term and summer within each
year
Term appointment
30 weeks
30 weeks
Maximum 20 hours a week
Summer appointment
10 weeks
10 weeks
Maximum 40 hours a week
Fringe, term wages
1.8%
1.8%
Enrolled students are FICA-exempt
Fringe, summer wages
9.3%
9.3%
Not enrolled in summer, FICA applies

--- page 2 of 2 ---
Hallidie College | Office of Sponsored Programs | SP-26-031
Page 2
C. Travel planning rates (domestic conference, per traveler)
Item
Rate
Round-trip air fare
$480
Lodging
$245 per night
Meals and incidentals
$74 per day, travel days included
Ground transport
$90 per trip
Registration, faculty
$850
Registration, student
$425
Use the same planning rates in both years. Where a sponsor sets its own amount for a trip, use the
sponsor's amount.
D. Indirect costs
The College's negotiated federal rate is 41% of salaries and wages. For private foundations with a
published cap, the College accepts the sponsor's cap and applies it in full. No waiver form is needed.
E. Routing
Complete proposal and budget to Sponsored Programs five business days before the sponsor deadline.
For the April 2 deadline that is Thursday, March 26. We check the budget, obtain the authorized
official's sign-off, append the PI's CV, convert to PDF and submit through the portal.
```

## RE\_cloud\_rates\_Tolliver\_budget.eml

[Open the file](inputs/RE_cloud_rates_Tolliver_budget.eml) · email, 2 KB

```
From: Willie Huang <willie.huang@hallidie.edu>
To: Gabriel Alvarez <gabriel.alvarez@hallidie.edu>
Cc: Monique Ellis <monique.ellis@hallidie.edu>
Date: Tue, 03 Mar 2026 15:42:18 -0800
Subject: RE: cloud rates for your Tolliver budget

Gabriel,

Numbers for the proposal. These are our contract rates and they hold through August 2028, so use the same ones for both years.

  Batch compute (CPU, memory included)    $0.052 per vCPU-hour
  Object storage                          $25 per TB per month
  Data transfer out                       no charge under our agreement

Overhead: your pilot should have been 792 vCPU-hours on paper (26 suites x 300 runs) and we were billed for 911. The difference is retries and spot interruptions. So multiply your paper estimate by 1.15.

The research account gives you up to 1,500 vCPUs at once. The pilot never used more than 64, so the bigger campaign will not be held up by capacity. Budget alerts go to both of us at 50, 80 and 100 percent.

No new hardware is needed for any of this. Students can use the lab machines or their own laptops to get in, everything runs in the cloud.

Willie

Willie Huang
Research Computing Lead, Information Technology
Hallidie College | 415-555-0117

> On Mon, Mar 2, 2026 at 6:20 PM Gabriel Alvarez wrote:
> Willie, I need per-unit compute and storage rates for the Tolliver budget,
> Sept 2026 to Aug 2028. CPU only, no GPUs. Also, what did the pilot really
> use compared with what I calculated?
> Thanks, G.
```

## Tolliver\_SCCR\_2026\_Budget\_Form.xlsx

[Open the file](inputs/Tolliver_SCCR_2026_Budget_Form.xlsx) · Excel workbook, 8 KB

**Sheet: Budget**

| The Tolliver Foundation |   |   |   |   |
|---|---|---|---|---|
| Small Colleges Computing Research Program 2026: Budget Form |   |   |   |   |
| Complete the yellow cells in whole dollars. Totals calculate. Leave unused lines at 0. |   |   |   |   |
| Applicant institution |   |   |   |   |
| Project title |   |   |   |   |
| Principal investigator |   |   |   |   |
| Budget line | Year 1<br>9/1/26 - 8/31/27 | Year 2<br>9/1/27 - 8/31/28 | Total | Basis of calculation (brief) |
| A. PI compensation | 0 | 0 | 0 |   |
| A1. Summer salary | 0 | 0 | 0 |   |
| A2. Course release | 0 | 0 | 0 |   |
| A3. Fringe benefits | 0 | 0 | 0 |   |
| B. Undergraduate researchers | 0 | 0 | 0 |   |
| B1. Term wages | 0 | 0 | 0 |   |
| B2. Summer wages | 0 | 0 | 0 |   |
| B3. Fringe benefits | 0 | 0 | 0 |   |
| C. Travel | 0 | 0 | 0 |   |
| C1. PI travel (include grantee meeting) | 0 | 0 | 0 |   |
| C2. Undergraduate travel | 0 | 0 | 0 |   |
| D. Research computing | 0 | 0 | 0 |   |
| D1. Metered computing | 0 | 0 | 0 |   |
| D2. Storage | 0 | 0 | 0 |   |
| E. Participant payments | 0 | 0 | 0 |   |
| E1. Participant payments | 0 | 0 | 0 |   |
| F. Publication and other | 0 | 0 | 0 |   |
| F1. Publication charges | 0 | 0 | 0 |   |
| F2. Other (explain) | 0 | 0 | 0 |   |
| G. Total direct costs | 0 | 0 | 0 |   |
| H. Indirect costs (maximum 12% of G, rounded down) | 0 | 0 | 0 |   |
| I. TOTAL REQUESTED | 0 | 0 | 0 |   |
| Program limits |   |   |   |   |
| Check | This budget | Limit | Result |   |
| Total requested | 0 | 140000 |   |   |
| PI compensation, share of direct | 0 | 0.45 |   |   |
| Undergraduate share of direct (B + C2) | 0 | 0.4 |   |   |
| Indirect, share of direct | 0 | 0.12 |   |   |
| Publication charges | 0 | 1500 |   |   |

## Tolliver\_SCCR\_2026\_Guidelines.pdf

[Open the file](inputs/Tolliver_SCCR_2026_Guidelines.pdf) · PDF, 43 KB

```
--- page 1 of 3 ---
Tolliver Foundation | Small Colleges Computing Research Program | 2026 Guidelines
Page 1
The Tolliver Foundation
Small Colleges Computing Research Program
2026 Guidelines for Applicants
The Small Colleges Computing Research Program funds original computing research led by faculty at
colleges where teaching comes first. We support projects that ask a real research question, that a small
team can finish in two years, and in which undergraduates do substantive research work. We expect to
make eight to ten awards in 2026.
1. Key dates
Guidelines released
January 12, 2026
Proposals due
Thursday, April 2, 2026, 5:00 p.m. Pacific
Decisions announced
July 15, 2026
Award period
September 1, 2026 to August 31, 2028 (24 months)
Grantee meetings
Chicago, mid-October 2026 and mid-October 2027
2. Eligibility
•
The applicant is a nonprofit or public college in the United States enrolling fewer than 5,000
students and offering no doctoral degree in computing.
•
The principal investigator (PI) holds a full-time faculty appointment at the applicant institution.
•
One proposal per PI. Two or more proposals from one institution are welcome if the projects are
independent.
3. What we fund
Research in any area of computer science, including systems, software engineering, security, theory,
human-computer interaction and machine learning. The work must aim at findings that other
researchers or practitioners can use. Proposals whose main product is a course, a curriculum or a
campus facility are outside this program.
4. Award size and budget rules
The maximum award is $140,000 in total for the full 24 months, including indirect costs. Year 1 runs
September 1, 2026 to August 31, 2027. Year 2 runs September 1, 2027 to August 31, 2028. The
following rules apply.
Category
Rule
PI compensation
Summer salary, course release and the related fringe benefits together may not exceed
45% of total direct costs. No more than one month of summer salary and one course
release in each year.
Student researchers
At least 40% of total direct costs must support undergraduate researchers. Wages,
fringe benefits and student travel all count toward this share.

--- page 2 of 3 ---
Tolliver Foundation | Small Colleges Computing Research Program | 2026 Guidelines
Page 2
Category
Rule
Grantee meeting
Budget a flat $1,500 in each year for the PI to attend the grantee meeting. This covers
air fare, two nights and meals. Enter it under PI travel.
Other travel
Allowed for presenting project results, at the applicant institution's own planning rates.
Research computing
Metered computing and storage used by the project are allowed. Show how the
quantity was estimated.
Participant payments
Allowed for people who take part in studies. Explain the number and the rate.
Publication charges
Allowed up to $1,500 in total.
Indirect costs
May not exceed 12% of total direct costs. Round down to the whole dollar in each year.
Not allowed
Graduate student support, tuition, general-purpose computers and phones, food and
entertainment outside of travel, administrative salaries, and institutional memberships.
Cost share
Neither required nor considered. Do not show it in the budget or the justification.
Round each entry on the budget form to the nearest whole dollar. The figures in the justification must
match the form.
5. What to submit
Submit two files through the applicant portal: the proposal document, as a single PDF, and the
completed budget form, in Excel. The proposal document contains the items below in this order.
Item
Limit
Contents
Cover page
1 page
Project title (15 words or fewer). Applicant's legal name and address. PI's
name, title and email. Authorized official's name, title and email. Award
period. Total amount requested.
Project summary
250 words
The problem, what the project will do, and why it matters, for a reader
outside the field. No citations. We publish the summaries of funded
projects as written.
Project narrative
5 pages
The seven headed sections listed in part 6. Figures and tables count
toward the limit.
References
No limit
Full citations for works cited in the narrative. Any standard style.
Budget justification
2 pages
What each budget line pays for and how it was calculated, in the order of
the form.
PI curriculum vitae
2 pages
Current positions, education, selected publications, and grants.
Use letter-size pages, one-inch margins on all sides, single spacing, and a standard typeface of 11 points
or larger. Text inside figures and tables may be 9 points. Number the pages. Reviewers do not receive
material over the limits, appendices or links to supplementary files.
6. Project narrative
Use these headings, in this order.

--- page 3 of 3 ---
Tolliver Foundation | Small Colleges Computing Research Program | 2026 Guidelines
Page 3
1
Problem and significance. What is not known or cannot be done now, who is affected, and how the
project goes beyond existing work.
2
Preliminary work. What you have done so far and what it shows. Give actual results, and say what
they do not show. A figure or table is helpful here.
3
Research plan. Research questions, methods, data, how results will be evaluated, and what would
count as success. Address the main risks and what you will do if they arise.
4
Undergraduate researchers. How many, how they will be recruited, what research work they will do
in each year, and how they will be mentored.
5
Timeline. Milestones by quarter or by term across the 24 months.
6
Personnel and institutional setting. Why this team and this college can do the work, including the
PI's available time.
7
Dissemination and sharing. Where results will appear, and what software and data will be released,
under what license, where and when. See part 7.
7. Open results
Software produced under the award must be released under a license approved by the Open Source
Initiative. Data must be placed in a public repository that issues a DOI, no later than six months after the
award ends, except where this would harm or identify a research participant. Studies involving people
require review by the applicant's institutional review board (IRB) before recruitment starts. Approval is
not needed at the time of application, but the narrative should say how review will be handled.
8. How proposals are reviewed
Each proposal is read by three reviewers. Two are computer scientists, though not always from the
proposal's own subfield. One is a faculty member or administrator from a small college in another
discipline. Scores are weighted as follows.
Criterion
Weight
Reviewers ask
Research contribution
35%
Is the question important and clearly stated? Would the answer be new
and useful to others?
Soundness and feasibility
25%
Do the methods answer the question? Can this team do this much work
with this time, data and budget?
Undergraduate research
25%
Will students do real research, with adequate time, pay and mentoring?
Does the plan fit the students this college enrolls?
Openness and reach
15%
Will the software, data and findings be usable by others after the award
ends?
9. Questions
Christina Lee, Program Officer, Small Colleges Computing Research Program
c.lee@tolliverfoundation.org | 312-555-0148
The Tolliver Foundation, 40 East Huron Street, Suite 900, Chicago, IL 60611
```

## flaky\_pilot\_data.xlsx

[Open the file](inputs/flaky_pilot_data.xlsx) · Excel workbook, 429 KB

**Sheet: README**

| Flaky-test pilot, October to December 2025 |   |
|---|---|
| Contact | Gabriel Alvarez, Hallidie College. Harness and first-pass labeling by Jordan Gray. |
| Status | Frozen January 30, 2026 |
| Design | 27 public Python projects with 1 to 5 active maintainers and a pytest suite. Each suite was run 300 times on one pinned commit. Odd-numbered runs use the default test order, even-numbered runs use a fresh random order (150 of each). Project names are withheld until maintainers have been told. |
| Flaky test | Failed at least once and passed at least once in the 300 runs at the same commit. Tests that failed in every run were excluded beforehand. |
| Sheet: projects | One row per project. P14 was dropped because its build was not reproducible, so 26 projects were analyzed. |
| setup\_vcpu\_min | vCPU-minutes per run for container start, install and test collection |
| suite\_vcpu\_min | vCPU-minutes for one complete run of the suite, setup included |
| Sheet: tests | One row per test in the 26 analyzed projects. |
| cpu\_sec | Median vCPU-seconds for the test itself, setup excluded |
| shared\_state ... threads | 1 if one traced run of the test showed that behavior (writes module-level or file state, sleeps or waits, opens a socket, draws from an unseeded random source, starts threads) |
| lines\_covered | Distinct source lines executed in the traced run |
| lopo\_score | Predicted chance that the test is flaky. Logistic regression on 19 trace and static features, of which six are shown here. Leave-one-project-out: the model that scores a project was never fitted on it. Not calibrated. |
| rank\_in\_project | Rank of lopo\_score within the project, 1 = most suspect |
| fails\_default, fails\_shuffled | Failures out of 150 runs in each order |
| first\_fail\_run | Run number (1 to 300) of the first failure, blank if the test never failed |
| Sheet: flaky\_labels | Root cause for every flaky test. GA and JG labeled independently, then settled disagreements by discussion (agreed\_cause). |
| Replay | To replay a budget from this file, take the top-ranked share of tests in each project (round up), count the flaky tests among them, and divide their cpu\_sec total by the cpu\_sec total for all tests. |

**Sheet: projects**

| project\_id | domain | active\_maintainers | kloc | python | commit | tests | setup\_vcpu\_min | suite\_vcpu\_min | runs\_completed | status |
|---|---|---|---|---|---|---|---|---|---|---|
| P01 | CLI utility | 1 | 3.4 | 3.12 | 1b5d5a2 | 238 | 1.89 | 5.35 | 300 | Complete |
| P02 | HTTP client wrapper | 1 | 14.4 | 3.12 | 0d0d77d | 214 | 1.04 | 4.44 | 300 | Complete |
| P03 | static site generator | 2 | 4 | 3.10 | 5526497 | 157 | 2.29 | 4.46 | 300 | Complete |
| P04 | data validation | 2 | 6.9 | 3.11 | b8776de | 681 | 0.99 | 5.08 | 300 | Complete |
| P05 | astronomy I/O | 1 | 6.3 | 3.11 | 7df28cf | 106 | 3.18 | 6.37 | 300 | Complete |
| P06 | CSV/Excel tooling | 2 | 4.7 | 3.12 | 1671deb | 289 | 2.53 | 5.42 | 300 | Complete |
| P07 | task queue | 3 | 8.5 | 3.10 | 837de1d | 148 | 1.37 | 6.43 | 300 | Complete |
| P08 | web framework plugin | 2 | 9.9 | 3.10 | d96b0a8 | 98 | 1.26 | 1.73 | 300 | Complete |
| P09 | geospatial | 2 | 9.1 | 3.11 | fc31ad5 | 111 | 4.89 | 8.14 | 300 | Complete |
| P10 | config parser | 1 | 8.2 | 3.11 | 45e620d | 177 | 1.55 | 2.48 | 300 | Complete |
| P11 | image processing | 2 | 8.2 | 3.12 | 6ce3627 | 495 | 2.02 | 13.84 | 300 | Complete |
| P12 | message-bus client | 1 | 7.8 | 3.11 | 2b00851 | 185 | 1.62 | 10.42 | 300 | Complete |
| P13 | music metadata | 2 | 5.4 | 3.12 | a9b5403 | 300 | 4.78 | 8.02 | 300 | Complete |
| P14 | plotting add-on | 1 | 5.9 | 3.10 | 2ab81ce |   |   |   |   | Dropped: build not reproducible (unpinned C dependency) |
| P15 | build tool | 2 | 2 | 3.11 | c1f2597 | 92 | 1.9 | 2.51 | 300 | Complete |
| P16 | genomics file parser | 1 | 5.2 | 3.11 | a1b1dfc | 621 | 1.65 | 7.89 | 300 | Complete |
| P17 | home automation | 5 | 5.1 | 3.12 | 80f9f0c | 307 | 1.58 | 3.94 | 300 | Complete |
| P18 | date/time handling | 1 | 9.3 | 3.12 | ce63d0b | 249 | 2.79 | 4.42 | 300 | Complete |
| P19 | text processing | 5 | 8.5 | 3.12 | d283cfd | 114 | 1.29 | 1.59 | 300 | Complete |
| P20 | caching library | 2 | 6.3 | 3.12 | dd6c1cb | 117 | 4.87 | 5.37 | 300 | Complete |
| P21 | test fixture library | 5 | 6 | 3.11 | 0d10d9d | 158 | 2.82 | 3.81 | 300 | Complete |
| P22 | API mock server | 4 | 5.8 | 3.12 | b3fff28 | 170 | 1.43 | 5.25 | 300 | Complete |
| P23 | scheduling | 3 | 4.9 | 3.12 | 6a3d3de | 500 | 1.38 | 3.82 | 300 | Complete |
| P24 | ORM extension | 5 | 2.1 | 3.11 | da07cbf | 83 | 1.08 | 3.85 | 300 | Complete |
| P25 | serial/hardware I/O | 1 | 4.8 | 3.10 | e5528e5 | 860 | 1.1 | 7.61 | 300 | Complete |
| P26 | feed reader | 2 | 2.6 | 3.12 | dcf7bab | 620 | 2.25 | 21.62 | 300 | Complete |
| P27 | simulation | 2 | 4.2 | 3.12 | 7bae27f | 207 | 1.02 | 4.5 | 300 | Complete |

**Sheet: tests**

| project\_id | test\_id | cpu\_sec | shared\_state | sleep\_or\_wait | network | random\_source | threads | lines\_covered | lopo\_score | rank\_in\_project | fails\_default | fails\_shuffled | first\_fail\_run |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | tests/test\_lock.py::test\_refresh\_empty | 0.061 | 0 | 0 | 0 | 0 | 0 | 43 | 0.0077 | 105 | 0 | 0 |   |
| P01 | tests/test\_chunk.py::test\_load\_save | 1.206 | 0 | 0 | 0 | 0 | 0 | 30 | 0.0137 | 58 | 0 | 0 |   |
| P01 | tests/test\_merge.py::test\_nested\_default | 0.789 | 0 | 0 | 0 | 0 | 0 | 21 | 0.0029 | 195 | 0 | 0 |   |
| P01 | tests/test\_path.py::test\_large\_lock\_40 | 0.661 | 0 | 0 | 0 | 1 | 0 | 147 | 0.0117 | 69 | 0 | 0 |   |
| P01 | tests/test\_session.py::test\_schema\_default | 0.864 | 0 | 0 | 0 | 0 | 0 | 48 | 0.0146 | 56 | 0 | 0 |   |
| P01 | tests/test\_save.py::test\_export\_header | 1.192 | 0 | 0 | 0 | 0 | 0 | 48 | 0.0205 | 38 | 0 | 0 |   |
| P01 | tests/test\_session.py::test\_decode\_session\_36 | 0.143 | 0 | 0 | 0 | 0 | 0 | 66 | 0.0098 | 85 | 0 | 0 |   |
| P01 | tests/test\_header.py::test\_worker\_schema | 0.334 | 0 | 0 | 0 | 0 | 0 | 39 | 0.0188 | 44 | 0 | 0 |   |
| P01 | tests/test\_load.py::test\_missing\_encode | 0.734 | 0 | 0 | 0 | 0 | 0 | 512 | 0.0028 | 197 | 0 | 0 |   |
| P01 | tests/test\_parse.py::test\_export\_session | 0.106 | 0 | 0 | 0 | 0 | 0 | 172 | 0.0192 | 40 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_header\_roundtrip\_47 | 0.457 | 0 | 0 | 0 | 0 | 1 | 98 | 0.1948 | 3 | 0 | 0 |   |
| P01 | tests/test\_decode.py::test\_missing\_nested\_33 | 0.194 | 0 | 0 | 0 | 0 | 0 | 42 | 0.009 | 94 | 0 | 0 |   |
| P01 | tests/test\_schema.py::test\_lock\_load | 5.459 | 0 | 0 | 0 | 0 | 0 | 32 | 0.0063 | 122 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_session\_export | 1.372 | 0 | 0 | 0 | 0 | 0 | 85 | 0.0052 | 141 | 0 | 0 |   |
| P01 | tests/test\_decode.py::test\_parse\_encode\_43 | 1.558 | 0 | 0 | 0 | 0 | 0 | 51 | 0.0094 | 91 | 0 | 0 |   |
| P01 | tests/test\_header.py::test\_refresh\_worker | 0.754 | 0 | 0 | 0 | 0 | 0 | 93 | 0.0032 | 186 | 0 | 0 |   |
| P01 | tests/test\_encode.py::test\_merge\_retry | 0.499 | 0 | 0 | 0 | 0 | 0 | 19 | 0.0081 | 99 | 0 | 0 |   |
| P01 | tests/test\_timeout.py::test\_refresh\_filter\_41 | 0.185 | 0 | 0 | 0 | 0 | 0 | 26 | 0.0016 | 227 | 0 | 0 |   |
| P01 | tests/test\_lock.py::test\_cache\_callback | 0.84 | 0 | 0 | 0 | 0 | 0 | 84 | 0.0109 | 74 | 0 | 0 |   |
| P01 | tests/test\_save.py::test\_retry\_nested | 0.306 | 0 | 0 | 0 | 0 | 0 | 53 | 0.0291 | 26 | 0 | 0 |   |
| P01 | tests/test\_path.py::test\_save\_refresh | 0.559 | 0 | 0 | 0 | 0 | 0 | 23 | 0.0043 | 160 | 0 | 0 |   |
| P01 | tests/test\_cli.py::test\_worker\_unicode\_55 | 0.347 | 0 | 0 | 0 | 0 | 0 | 96 | 0.007 | 110 | 0 | 0 |   |
| P01 | tests/test\_path.py::test\_merge\_default\_30 | 0.996 | 0 | 0 | 0 | 0 | 0 | 321 | 0.0057 | 126 | 0 | 0 |   |
| P01 | tests/test\_lock.py::test\_worker\_expire | 0.536 | 0 | 0 | 0 | 0 | 0 | 15 | 0.0049 | 146 | 0 | 0 |   |
| P01 | tests/test\_header.py::test\_session\_retry\_3 | 1.807 | 0 | 0 | 0 | 0 | 0 | 130 | 0.0031 | 190 | 0 | 0 |   |
| P01 | tests/test\_load.py::test\_default\_worker | 0.75 | 0 | 0 | 0 | 0 | 0 | 28 | 0.0008 | 236 | 0 | 0 |   |
| P01 | tests/test\_stream.py::test\_encode\_session | 5.222 | 0 | 0 | 0 | 0 | 0 | 41 | 0.0111 | 72 | 0 | 0 |   |
| P01 | tests/test\_merge.py::test\_default\_decode | 1.582 | 0 | 0 | 0 | 0 | 0 | 60 | 0.0021 | 218 | 0 | 0 |   |
| P01 | tests/test\_encode.py::test\_index\_nested | 0.043 | 0 | 0 | 0 | 0 | 0 | 15 | 0.005 | 143 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_parse\_invalid | 1.582 | 0 | 0 | 0 | 0 | 0 | 141 | 0.0026 | 201 | 0 | 0 |   |
| P01 | tests/test\_stream.py::test\_refresh\_schema | 0.243 | 0 | 0 | 0 | 0 | 0 | 30 | 0.0111 | 73 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_override\_encode | 0.227 | 0 | 0 | 0 | 0 | 0 | 22 | 0.0009 | 235 | 0 | 0 |   |
| P01 | tests/test\_parse.py::test\_load\_cache\_40 | 0.132 | 0 | 0 | 0 | 0 | 0 | 105 | 0.0037 | 172 | 0 | 0 |   |
| P01 | tests/test\_retry.py::test\_export\_missing | 0.592 | 0 | 0 | 0 | 0 | 0 | 54 | 0.0123 | 66 | 0 | 0 |   |
| P01 | tests/test\_chunk.py::test\_callback\_stream | 0.237 | 0 | 0 | 0 | 0 | 0 | 121 | 0.0075 | 106 | 0 | 0 |   |
| P01 | tests/test\_cache.py::test\_lock\_parse | 0.507 | 0 | 0 | 0 | 0 | 0 | 33 | 0.0081 | 101 | 0 | 0 |   |
| P01 | tests/test\_stream.py::test\_stream\_override | 0.249 | 0 | 0 | 0 | 0 | 0 | 112 | 0.0147 | 53 | 0 | 0 |   |
| P01 | tests/test\_retry.py::test\_queue\_import | 0.147 | 0 | 0 | 0 | 0 | 0 | 60 | 0.0024 | 209 | 0 | 0 |   |
| P01 | tests/test\_cache.py::test\_config\_export | 0.448 | 0 | 0 | 0 | 0 | 0 | 87 | 0.0243 | 34 | 0 | 0 |   |
| P01 | tests/test\_load.py::test\_merge\_retry | 1.396 | 0 | 0 | 0 | 0 | 0 | 37 | 0.0006 | 238 | 0 | 0 |   |
| P01 | tests/test\_parse.py::test\_schema\_index | 0.322 | 0 | 0 | 0 | 0 | 0 | 49 | 0.0036 | 174 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_export\_path | 0.116 | 0 | 0 | 0 | 0 | 0 | 59 | 0.003 | 192 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_merge\_stream | 1.081 | 0 | 0 | 0 | 0 | 0 | 22 | 0.0041 | 163 | 0 | 0 |   |
| P01 | tests/test\_cli.py::test\_refresh\_import | 0.125 | 0 | 0 | 0 | 0 | 0 | 96 | 0.0043 | 158 | 0 | 0 |   |
| P01 | tests/test\_load.py::test\_export\_parse\_57 | 0.102 | 0 | 0 | 0 | 0 | 0 | 34 | 0.0159 | 50 | 0 | 0 |   |
| P01 | tests/test\_roundtrip.py::test\_callback\_queue | 1.086 | 1 | 0 | 0 | 0 | 0 | 51 | 0.1085 | 9 | 0 | 0 |   |
| P01 | tests/test\_cli.py::test\_export\_lock | 0.685 | 0 | 0 | 0 | 0 | 0 | 58 | 0.0099 | 82 | 0 | 0 |   |
| P01 | tests/test\_config.py::test\_decode\_merge\_3 | 0.445 | 0 | 0 | 0 | 0 | 0 | 30 | 0.0056 | 129 | 0 | 0 |   |
| P01 | tests/test\_refresh.py::test\_filter\_default\_38 | 0.773 | 0 | 0 | 0 | 0 | 0 | 87 | 0.01 | 81 | 0 | 0 |   |
| P01 | tests/test\_roundtrip.py::test\_header\_session | 0.518 | 0 | 0 | 0 | 0 | 0 | 17 | 0.0213 | 37 | 0 | 0 |   |
| P01 | tests/test\_schema.py::test\_timeout\_merge\_40 | 0.48 | 1 | 0 | 0 | 0 | 0 | 44 | 0.025 | 33 | 0 | 0 |   |
| P01 | tests/test\_cache.py::test\_empty\_import | 0.144 | 0 | 0 | 0 | 0 | 0 | 82 | 0.0057 | 128 | 0 | 0 |   |
| P01 | tests/test\_retry.py::test\_encode\_roundtrip | 0.855 | 1 | 0 | 0 | 0 | 0 | 26 | 0.0133 | 61 | 0 | 0 |   |
| P01 | tests/test\_roundtrip.py::test\_load\_callback | 0.229 | 0 | 0 | 0 | 0 | 0 | 113 | 0.0036 | 176 | 0 | 0 |   |
| P01 | tests/test\_load.py::test\_queue\_large | 0.321 | 0 | 0 | 0 | 0 | 0 | 82 | 0.0066 | 118 | 0 | 0 |   |
| P01 | tests/test\_stream.py::test\_callback\_save\_25 | 0.722 | 0 | 0 | 0 | 0 | 0 | 43 | 0.0046 | 152 | 0 | 0 |   |
| P01 | tests/test\_roundtrip.py::test\_lock\_cache | 0.396 | 0 | 0 | 0 | 0 | 0 | 53 | 0.0039 | 168 | 0 | 0 |   |
| P01 | tests/test\_header.py::test\_nested\_cli | 0.857 | 0 | 0 | 0 | 0 | 0 | 85 | 0.0056 | 131 | 0 | 0 |   |
| P01 | tests/test\_parse.py::test\_retry\_stream | 0.338 | 0 | 0 | 0 | 0 | 0 | 86 | 0.0155 | 51 | 0 | 0 |   |

… (7,238 more rows in the original file)

**Sheet: flaky\_labels**

| project\_id | test\_id | rater\_GA | rater\_JG | agreed\_cause |
|---|---|---|---|---|
| P01 | tests/test\_merge.py::test\_chunk\_cache | Order dependency | Order dependency | Order dependency |
| P01 | tests/test\_chunk.py::test\_header\_load | Date / time | Date / time | Date / time |
| P01 | tests/test\_merge.py::test\_callback\_cli | Unclear | Order dependency | Unclear |
| P01 | tests/test\_timeout.py::test\_callback\_nested | Order dependency | Order dependency | Order dependency |
| P02 | tests/test\_merge.py::test\_large\_invalid\_12 | Order dependency | Order dependency | Order dependency |
| P02 | tests/test\_encode.py::test\_stream\_filter | Order dependency | Resource leak | Order dependency |
| P02 | tests/test\_merge.py::test\_render\_queue | Order dependency | Order dependency | Order dependency |
| P02 | tests/test\_merge.py::test\_queue\_invalid | Randomness | Randomness | Randomness |
| P02 | tests/test\_timeout.py::test\_unicode\_session | Async / timing | Async / timing | Async / timing |
| P02 | tests/test\_retry.py::test\_worker\_render | Network or external service | Network or external service | Network or external service |
| P03 | tests/test\_schema.py::test\_filter\_stream\_20 | Async / timing | Async / timing | Async / timing |
| P05 | tests/test\_encode.py::test\_queue\_retry\_23 | Date / time | Date / time | Date / time |
| P06 | tests/test\_lock.py::test\_parse\_lock | Async / timing | Async / timing | Async / timing |
| P06 | tests/test\_chunk.py::test\_missing\_merge\_22 | Randomness | Randomness | Randomness |
| P06 | tests/test\_save.py::test\_cli\_worker | Order dependency | Order dependency | Order dependency |
| P07 | tests/test\_encode.py::test\_cache\_roundtrip | Resource leak | Order dependency | Resource leak |
| P10 | tests/test\_refresh.py::test\_decode\_export | Order dependency | Order dependency | Order dependency |
| P11 | tests/test\_retry.py::test\_load\_override | Order dependency | Unclear | Order dependency |
| P11 | tests/test\_load.py::test\_export\_default | Concurrency | Concurrency | Concurrency |
| P12 | tests/test\_decode.py::test\_default\_decode | Order dependency | Order dependency | Order dependency |
| P12 | tests/test\_parse.py::test\_invalid\_decode\_44 | Order dependency | Order dependency | Order dependency |
| P12 | tests/test\_save.py::test\_empty\_save | Order dependency | Order dependency | Order dependency |
| P15 | tests/test\_roundtrip.py::test\_filter\_unicode\_40 | Async / timing | Async / timing | Async / timing |
| P15 | tests/test\_refresh.py::test\_retry\_render | Order dependency | Order dependency | Order dependency |
| P16 | tests/test\_encode.py::test\_unicode\_large | Async / timing | Async / timing | Async / timing |
| P16 | tests/test\_roundtrip.py::test\_session\_path\_28 | Order dependency | Order dependency | Order dependency |
| P16 | tests/test\_session.py::test\_override\_worker\_20 | Order dependency | Order dependency | Order dependency |
| P16 | tests/test\_decode.py::test\_retry\_chunk | Order dependency | Order dependency | Order dependency |
| P16 | tests/test\_parse.py::test\_index\_filter | Order dependency | Order dependency | Order dependency |
| P17 | tests/test\_chunk.py::test\_path\_default | Network or external service | Network or external service | Network or external service |
| P17 | tests/test\_parse.py::test\_callback\_header\_22 | Network or external service | Network or external service | Network or external service |
| P17 | tests/test\_path.py::test\_invalid\_default | Network or external service | Network or external service | Network or external service |
| P17 | tests/test\_merge.py::test\_merge\_callback | Concurrency | Concurrency | Concurrency |
| P17 | tests/test\_header.py::test\_default\_timeout\_37 | Order dependency | Order dependency | Order dependency |
| P21 | tests/test\_decode.py::test\_callback\_save | Network or external service | Order dependency | Network or external service |
| P21 | tests/test\_schema.py::test\_export\_decode | Order dependency | Order dependency | Order dependency |
| P21 | tests/test\_refresh.py::test\_cache\_expire\_53 | Order dependency | Order dependency | Order dependency |
| P22 | tests/test\_save.py::test\_refresh\_session | Unclear | Order dependency | Order dependency |
| P22 | tests/test\_path.py::test\_parse\_timeout | Order dependency | Order dependency | Order dependency |
| P22 | tests/test\_timeout.py::test\_stream\_retry | Order dependency | Order dependency | Order dependency |
| P22 | tests/test\_refresh.py::test\_lock\_cli | Order dependency | Order dependency | Order dependency |
| P22 | tests/test\_cache.py::test\_timeout\_decode | Network or external service | Network or external service | Network or external service |
| P22 | tests/test\_refresh.py::test\_save\_path | Order dependency | Date / time | Order dependency |
| P23 | tests/test\_path.py::test\_override\_decode | Async / timing | Async / timing | Async / timing |
| P23 | tests/test\_cli.py::test\_schema\_missing | Date / time | Date / time | Date / time |
| P25 | tests/test\_retry.py::test\_parse\_invalid | Order dependency | Order dependency | Order dependency |
| P25 | tests/test\_stream.py::test\_retry\_encode\_32 | Network or external service | Network or external service | Network or external service |
| P25 | tests/test\_config.py::test\_nested\_filter\_52 | Unclear | Unclear | Unclear |
| P25 | tests/test\_path.py::test\_merge\_cli | Unclear | Order dependency | Order dependency |
| P25 | tests/test\_schema.py::test\_render\_filter | Async / timing | Async / timing | Async / timing |
| P25 | tests/test\_header.py::test\_merge\_worker | Order dependency | Order dependency | Order dependency |
| P25 | tests/test\_chunk.py::test\_merge\_export | Order dependency | Order dependency | Order dependency |
| P25 | tests/test\_path.py::test\_empty\_encode | Order dependency | Order dependency | Order dependency |
| P25 | tests/test\_header.py::test\_cli\_import | Order dependency | Order dependency | Order dependency |
| P25 | tests/test\_lock.py::test\_decode\_empty | Randomness | Randomness | Randomness |
| P25 | tests/test\_chunk.py::test\_import\_header\_1 | Async / timing | Randomness | Async / timing |
| P25 | tests/test\_path.py::test\_parse\_decode | Resource leak | Resource leak | Resource leak |
| P25 | tests/test\_retry.py::test\_missing\_decode | Unclear | Date / time | Date / time |
| P25 | tests/test\_schema.py::test\_stream\_timeout | Order dependency | Order dependency | Order dependency |

… (14 more rows in the original file)

## flaky\_tests.bib

[Open the file](inputs/flaky_tests.bib) · BIB file, 6 KB

```
% Reading list for the flaky-test project. G. Alvarez. My comments are in the note fields.

@inproceedings{luo2014,
  author = {Luo, Qingzhou and Hariri, Farah and Eloussi, Lamyaa and Marinov, Darko},
  title = {An Empirical Analysis of Flaky Tests},
  booktitle = {Proceedings of the 22nd ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE)},
  pages = {643--653},
  year = {2014},
  note = {First big cause study. 201 fixing commits in 51 Apache projects. Async wait, concurrency and order dependency are the top three. Our cause labels start from theirs.}
}

@inproceedings{memon2017,
  author = {Memon, Atif and Gao, Zebao and Nguyen, Bao and Dhanda, Sanjeev and Nickell, Eric and Siemborski, Rob and Micco, John},
  title = {Taming {Google}-Scale Continuous Testing},
  booktitle = {Proceedings of the 39th International Conference on Software Engineering: Software Engineering in Practice Track (ICSE-SEIP)},
  pages = {233--242},
  year = {2017},
  note = {What testing at very large scale looks like. Contrast with one-maintainer projects.}
}

@inproceedings{bell2018,
  author = {Bell, Jonathan and Legunsen, Owolabi and Hilton, Michael and Eloussi, Lamyaa and Yung, Tifany and Marinov, Darko},
  title = {{DeFlaker}: Automatically Detecting Flaky Tests},
  booktitle = {Proceedings of the 40th International Conference on Software Engineering (ICSE)},
  pages = {433--444},
  year = {2018},
  note = {No reruns: flags a new failure as flaky if it covers no changed code. Only works once a test has failed.}
}

@inproceedings{lam2019idflakies,
  author = {Lam, Wing and Oei, Reed and Shi, August and Marinov, Darko and Xie, Tao},
  title = {{iDFlakies}: A Framework for Detecting and Partially Classifying Flaky Tests},
  booktitle = {Proceedings of the 12th IEEE Conference on Software Testing, Validation and Verification (ICST)},
  pages = {312--322},
  year = {2019},
  note = {Reruns in random orders, separates order-dependent from the rest. Java. Fixed rerun budget.}
}

@inproceedings{lam2019root,
  author = {Lam, Wing and Godefroid, Patrice and Nath, Suman and Santhiar, Anirudh and Thummalapenta, Suresh},
  title = {Root Causing Flaky Tests in a Large-Scale Industrial Setting},
  booktitle = {Proceedings of the 28th ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA)},
  pages = {101--111},
  year = {2019},
  note = {Microsoft. Compares traces of passing and failing runs to find the cause.}
}

@inproceedings{eck2019,
  author = {Eck, Moritz and Palomba, Fabio and Castelluccio, Marco and Bacchelli, Alberto},
  title = {Understanding Flaky Tests: The Developer's Perspective},
  booktitle = {Proceedings of the 27th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE)},
  pages = {830--840},
  year = {2019},
  note = {Asks developers. Useful for RQ3 interview design. Mozilla, so not small projects.}
}

@inproceedings{shi2019,
  author = {Shi, August and Lam, Wing and Oei, Reed and Xie, Tao and Marinov, Darko},
  title = {{iFixFlakies}: A Framework for Automatically Fixing Order-Dependent Flaky Tests},
  booktitle = {Proceedings of the 27th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE)},
  pages = {545--555},
  year = {2019},
  note = {Victim / polluter vocabulary comes from here. Fixing, not finding.}
}

@inproceedings{pinto2020,
  author = {Pinto, Gustavo and Miranda, Breno and Dissanayake, Supun and d'Amorim, Marcelo and Treude, Christoph and Bertolino, Antonia},
  title = {What is the Vocabulary of Flaky Tests?},
  booktitle = {Proceedings of the 17th International Conference on Mining Software Repositories (MSR)},
  pages = {492--502},
  year = {2020},
  note = {Predicts from words in the test code. Cheap, but one-shot.}
}

@inproceedings{alshammari2021,
  author = {Alshammari, Abdulrahman and Morris, Christopher and Hilton, Michael and Bell, Jonathan},
  title = {{FlakeFlagger}: Predicting Flakiness Without Rerunning Tests},
  booktitle = {Proceedings of the 43rd International Conference on Software Engineering (ICSE)},
  pages = {1572--1584},
  year = {2021},
  note = {Closest to our model. Built truth with 10,000 reruns on 24 Java projects and kept finding more. Predicts once, never spends reruns to check.}
}

@inproceedings{gruber2021,
  author = {Gruber, Martin and Lukasczyk, Stephan and Kroi{\ss}, Florian and Fraser, Gordon},
  title = {An Empirical Study of Flaky Tests in {Python}},
  booktitle = {Proceedings of the 14th IEEE Conference on Software Testing, Verification and Validation (ICST)},
  pages = {148--158},
  year = {2021},
  note = {22,352 PyPI projects, 876,186 tests, 7,571 flaky. 59% order dependent, 28% test infrastructure. About 170 reruns on average to be 95% sure a passing test is not flaky. Nothing on lowering the cost.}
}

@article{parry2022,
  author = {Parry, Owain and Kapfhammer, Gregory M. and Hilton, Michael and McMinn, Phil},
  title = {A Survey of Flaky Tests},
  journal = {ACM Transactions on Software Engineering and Methodology},
  volume = {31},
  number = {1},
  pages = {17:1--17:74},
  year = {2022},
  note = {Survey. Cite for general background.}
}

@article{auer2002,
  author = {Auer, Peter and Cesa-Bianchi, Nicol{\`o} and Fischer, Paul},
  title = {Finite-time Analysis of the Multiarmed Bandit Problem},
  journal = {Machine Learning},
  volume = {47},
  number = {2--3},
  pages = {235--256},
  year = {2002},
  note = {Background for spending a limited budget adaptively. Our case differs: we only care about the first failure of each test.}
}
```
