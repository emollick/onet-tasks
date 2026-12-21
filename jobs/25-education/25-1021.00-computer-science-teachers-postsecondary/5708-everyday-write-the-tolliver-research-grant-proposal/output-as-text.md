# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Tolliver\_Proposal\_Alvarez\_2026.docx

[Open the file](output/Tolliver_Proposal_Alvarez_2026.docx) · Word document, 205 KB

The Tolliver Foundation

Small Colleges Computing Research Program 2026

Rerunning on a Budget: Finding Flaky Software Tests in Small Open-Source Python Projects

[TABLE]

#### Project summary

Software projects protect themselves with automated tests that run whenever the code changes. Some tests are “flaky”: they pass and fail on the same code, with nothing changed. Like a smoke alarm that goes off at random, a flaky test teaches people to ignore warnings, and real faults get through. The usual way to find flaky tests is to rerun everything hundreds of times. Large companies can afford that. The volunteers who maintain small, freely shared software cannot.

This two-year project asks how small projects can find their flaky tests at a cost they can bear. We will run the tests of 300 small open-source projects 1,000 times each, to learn how common flaky tests are, what causes them and how much rerunning it takes to see them. We will then build a method that studies one run, estimates which tests are most suspect, and decides after each result what to rerun next and when to stop. We will try it on 100 projects it has never seen. The goal is to find at least 80% of the flaky tests with no more than 20% of the computing time. Finally, we will send maintainers short, practical reports and interview 30 maintainers about what helps them make repairs and what gets in the way.

Two undergraduates will be paid researchers each year, at a college where most students also hold jobs. The software and data will be free for anyone to use.

#### Project narrative

##### 1. Problem and significance

A software project guards itself with a *test suite*: small programs that check whether the code still does what it should. The suite runs each time someone proposes a change, a practice called continuous integration (CI). A *flaky test* breaks this arrangement. It passes and fails on the same code, with nothing changed. Like a smoke alarm that goes off at random, it teaches people to ignore alarms. Maintainers press “retry,” stop trusting failures, and real faults get through \[1, 2\].

The standard way to find a flaky test is to rerun it, and that is expensive. A test that fails once in 100 runs must be run about 300 times for a 95% chance of seeing it fail. Companies that test at the scale of Google or Microsoft can build systems for this \[3, 4\]. A library kept going by one or two volunteers on a free CI allowance cannot. In our pilot, running one project’s suite 1,000 times would take about 100 hours of processor time on average, and the job comes back each time the code changes. These small libraries matter beyond computing: the pilot sample includes a genomics file parser, an astronomy data reader and a music metadata library.

**What is known.** Researchers have described the causes of flaky tests \[2\], how developers see them \[5\] and how to repair one common kind \[6\]. For Python, Gruber and colleagues \[7\] examined 22,352 projects, found 7,571 flaky tests among 876,186, and estimated that a passing test needs about 170 reruns on average before one can be 95% sure it is not flaky. They did not study how to lower that cost. Most published detection methods do one of two things. Some spend a fixed allowance of reruns, as iDFlakies does \[8\]. Others avoid reruns: DeFlaker judges a failure by whether it touched changed code, so it can speak only after a test has failed \[9\], and prediction tools score each test once from its wording \[10\] or its behavior \[11\] and stop there.

**What is missing.** I have not found a study that treats detection as a spending decision for a small project: given one recorded run and a fixed amount of CI time, which test should be rerun next, in what order, and when should you stop? This project will answer that question. It will produce (1) a measured account of how common flaky tests are in small Python projects and what it costs to see them, (2) a tested method, released as a tool, for finding most of them cheaply, and (3) evidence of what volunteer maintainers do when told. Maintainers gain a tool they can afford. Researchers gain an open record of 400 projects run 1,000 times each.

##### 2. Preliminary work

From October to December 2025, Hallidie student Jordan Gray and I ran the suites of 26 public Python projects, each with one to five active maintainers, 300 times each on one fixed version of the code \[12\]. A Hallidie faculty research grant paid for the work. Half the runs used the default test order and half a fresh random order. (A 27th project was dropped because it could not be built the same way twice.) We called a test flaky if it both passed and failed. We also made one *traced* run per project, recording what each test does: whether it writes shared data, waits, opens a network connection, uses random numbers or starts parallel threads. A statistical model (logistic regression) turned 19 such features into a suspicion score. Each project was scored by a model that had never seen it. Finally we ran a *replay*: looking back over the 300 runs, how many flaky tests would we have found had we rerun only the highest-scoring tests?

**What the pilot shows.** Flaky tests turned up in most of these projects, two people could usually agree on the cause, and one traced run says a good deal about where to look (Table 1, Figure 1). About half of the flaky tests were *order-dependent*: they pass or fail according to which tests ran before them, for example because an earlier test left a file behind. They are the hard case, because the usual remedy, rerunning the suspect test by itself, usually does not expose them.

| **Question**          | **Pilot result**                                                                                                    | **Read with care**                                                                                        |
|-----------------------|---------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **How common?**       | 73 of 7,297 tests (1.0%), in 18 of 26 projects                                                                      | A minimum. Five of the 73 first failed after run 200, and eight failed only once in 300 runs.             |
| **What causes?**      | Order dependency 36, timing 10, network 10, concurrency 5, date or time 4, randomness 4, resource leak 2, unclear 2 | 30 of the 36 order-dependent tests never failed in the default order, so ordinary reruns would miss them. |
| **Do raters agree?**  | Same cause for 62 of 73 tests (85%); Cohen’s kappa 0.79, where 1 is perfect and 0 is chance                         | Both raters worked on the project. Differences were settled by discussion.                                |
| **How many runs?**    | Half had failed by run 16; 61 of 73 (84%) by run 100                                                                | Counts only tests that failed within 300 runs.                                                            |
| **Can we rank them?** | The top-ranked 10% of tests in each project held 46 of the 73 (63%); the top 20% held 61 (84%)                      | Those tests take 15% and 26% of test running time, before counting the setup each run needs.              |

**Table 1.** Pilot results: 26 projects, 300 runs each, October to December 2025.

(picture: Two line charts of pilot data. A: cumulative flaky tests seen rises from 40 by run 20 to 61 by run 100, 68 by run 200 and 73 by run 300, still rising. B: rerunning the top-ranked 10 percent of tests finds 63 percent of flaky tests and the top 20 percent finds 84 percent, well above the diagonal expected if tests were picked at random.)

**Figure 1.** Pilot data. (A) Flaky tests seen as runs accumulate. (B) Flaky tests found if only the top-ranked tests in each project had been rerun. The dashed line is what random picking would give. Setup time is excluded.

**What it does not show.** First, 26 projects is a small sample and the flaky tests are bunched: one project holds 20 of the 73. Resampling whole projects gives a 95% interval of 0.6% to 1.4% for how common they are and 75% to 90% for the 84% figure. Second, the replay tests the ranking only. It reuses the same 300 runs; no adaptive scheduling has been tried. Third, it does not show that our target can be met. Setup (starting a container, which is a sealed copy of the computing environment, then installing and collecting tests) was 34% of all processor time. Rerunning the top 20% of tests would cost about 17% of a full rerun if setup were paid only once, but 51% if it were paid on every run. Fourth, the replay credits us with 32 of the 36 order-dependent tests, although rerunning such a test by itself would usually not expose it. The research plan takes up each of these points.

##### 3. Research plan

The project asks three research questions (RQs).

- **RQ1.** How common are flaky tests in small Python projects, what causes them, and how many reruns does it take to see them?

- **RQ2.** Can one traced run plus adaptive scheduling find at least 80% of the flaky tests that 1,000 reruns find, using no more than 20% of the processor time, on projects the method has never seen?

- **RQ3.** When maintainers get a short report with a likely cause and a command that reproduces the failure, do they act within 90 days, and what gets in the way?

**Projects.** We will study 300 *development* projects in Year 1 and 100 *held-out* projects in Year 2. The held-out projects will be drawn fresh and left untouched until the method is frozen in December 2027. Entry rules match the pilot: public, listed on PyPI (the main Python package index), one to five active maintainers, a commit in the last 12 months, at least 30 tests in the pytest framework, and a build that can be repeated in a container. Sampling is stratified by suite size and subject area.

**Reference data (RQ1).** Each suite will be run 1,000 times on one fixed version, half in default and half in random order, plus one traced run. At the pilot’s rate the 300 projects would yield about 840 flaky tests. Two raters will independently label the cause of a stratified sample of 500, we will report Cohen’s kappa, and disagreements will be settled by discussion. We will report prevalence, cause mix weighted back to the full set, and the share of flaky tests seen after any number of runs, extending our earlier interval methods \[13\].

**Model and scheduler (RQ2).** We will start from the pilot’s logistic regression and try gradient-boosted trees, always splitting data by project so that no project informs its own score, and will calibrate the scores so that they behave as true probabilities. The scheduler then works like a careful shopper. Each test starts with an estimated failure rate (a Beta prior centered using the model’s score). After each batch of reruns the estimates are updated, and the next batch goes where the chance of a *first* failure per second of processor time is highest. This resembles the “bandit” problem of sharing a budget among uncertain options \[14\], except that only the first failure of each test counts. There are two kinds of batch: a test alone or in a small group, for timing, network, randomness and concurrency; and a test in short random orders with tests that write shared data, for order dependency. Many repeats are packed into one container start to hold down setup. It stops when the budget is gone or the expected gain is too small.

**Evaluation (RQ2).** We will replay the scheduler against the stored 1,000-run logs and compare it with uniform reruns, shortest test first, and the fixed ranking without updating, both as is and weighted by running time. The last is a demanding rival, since it needs no scheduler. We will measure the share of reference flaky tests found at 5, 10, 20 and 50% of full rerun processor time, *setup and the traced run included*, pooled and per project. Intervals (95%) will come from resampling projects, not tests, since tests in one project are not independent; judging from the pilot, 100 projects should give an interval of three to four points either side. Replay has one weak spot. Short random orders were never run as such, so we must infer from the 500 full random-order runs which earlier test triggers each order-dependent failure. We will therefore also report order-dependent tests separately.

**Maintainers (RQ3).** We will offer one report to each held-out project with confirmed flaky tests, through the channel it prefers, and stop if the answer is no. At the pilot’s rate about 70 of the 100 will qualify; we expect about 40 to accept. At 90 days we will record fixed, acknowledged or no response. We will interview 30 maintainers by video for 30 minutes, paid \$75 each, and two people will code the transcripts for themes. This part describes what happens; with no comparison group, it cannot prove that reports cause repairs. The protocol goes to the Hallidie institutional review board (IRB) in fall 2027, and no maintainer will be contacted before approval.

**What would count as success.** RQ1: complete 1,000-run records for 300 projects and a kappa of at least 0.7. RQ2: at least 80% found at no more than 20% of processor time on the held-out projects, and a gain over the best fixed ranking whose interval excludes zero. If we fall short, we will say so and report the curve. RQ3: 90-day outcomes for about 40 projects and 30 interviews.

**Main risks and responses.**

- *Projects will not build.* The pilot lost 1 of 27. We will draw 20% more than we need.

- *Adaptive scheduling does not beat the fixed ranking.* That is a useful, publishable answer. The dataset and a simple ranking tool stand on their own.

- *Order-dependent tests stay costly.* Reporting them separately shows how much of the budget they take, and where the method works without them.

- *A student leaves.* Paired code review means no task rests with one person, and the open call can be repeated each term.

- *Maintainers do not answer.* We will widen the offer, and the interviews, to Year 1 projects.

##### 4. Undergraduate researchers

**Who and how recruited.** Two undergraduates will work in each year. Kai Burton, a sophomore who is helping with the test harness this spring, has agreed to join for Year 1. The second position will be filled by open call through our evening lab sections and the Working Scholars office, as will any Year 2 opening. We will choose on interest and one short exercise, not grade point average.

**Fit with our students.** Of Hallidie’s 1,870 students, 68% work 20 or more hours a week, 47% are the first in their family to attend college and 41% receive Pell grants. Most classes meet in the evening or on Saturday. Unpaid or daytime-only research shuts these students out. Each researcher will be paid for 8 hours a week over 30 weeks of term, with evening hours, and for 35 hours a week over 10 weeks of summer, at \$22.00 an hour in Year 1 and \$22.75 in Year 2. That is 590 hours and about \$13,000 per student per year.

**What they will do.** In Year 1 students will extend the harness (the software that runs and records the tests), draw the sample, build projects, label causes and carry out the RQ1 analysis. The two students will be the two raters, trained first on the pilot’s 73 labeled tests. Labeling took about 25 minutes per test in the pilot, so 500 tests come to about 210 hours each, roughly a third of a student’s year. In Year 2 they will run the scheduler experiments and the held-out evaluation, prepare the reports and, after human-subjects training, take part in the interviews. Each student will own one question, such as how causes differ by subject area, and present it at the spring campus research night. Both will travel to present at a research conference in June 2028. Three earlier student researchers are already co-authors \[12, 15\].

**Mentoring.** We will hold a 45-minute evening group meeting every week, a one-to-one meeting every other week, and paired code review, in term and through all ten summer weeks. Jordan Gray, who built the pilot harness and did first-pass labeling, worked this way and is the model. I have supervised 11 undergraduate researchers since 2016: four went on to graduate study in computing, six to software engineering jobs, and one is still enrolled.

##### 5. Timeline

| **Term**         | **Work**                                                                                                  | **Milestone**                                                |
|------------------|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| **Sep–Dec 2026** | Hire second student. Draw sample, build containers, write harness. Grantee meeting (October).             | Harness v1 public; project builds under way                  |
| **Jan–May 2027** | 1,000 runs and one traced run on each of 300 projects. Labeling begins. (Course release)                  | Development runs complete                                    |
| **Jun–Aug 2027** | Finish 500 labels. RQ1 analysis. Fit models. (Full-time student summer)                                   | Dataset v1 released, projects coded                          |
| **Sep–Dec 2027** | Write RQ1 paper. Build and tune scheduler on development projects. IRB review. Grantee meeting (October). | RQ1 paper submitted; method frozen in December               |
| **Jan–May 2028** | Runs and evaluation on 100 held-out projects. Reports sent by April 30. (Course release)                  | RQ2 result; 90-day clocks started                            |
| **Jun–Aug 2028** | 90-day outcomes complete by July 29. Interviews. RQ1 paper presented (June). (Full-time student summer)   | RQ2/RQ3 paper submitted; tool v1.0 and full dataset released |

##### 6. Personnel and institutional setting

**Gabriel Alvarez (PI)**, Associate Professor, will lead the design, model, scheduler and writing. My doctoral research concerned choosing which tests to run in languages like Python, and before graduate school I spent three years building release tools in industry. Since then I have published on test selection \[16\], on how 60 small Python projects adopted CI \[15\] and on how many reruns are enough \[13\]. I have maintained pickrun, an open-source pytest plugin, with student contributors since 2018. My normal load is three courses a term. The award provides one course release each spring, when the two large campaigns run, and one month of summer salary each year. Falls carry a full load, so fall work is kept to building, writing up finished analysis and tuning on stored data.

**Vikram Nguyen** (Statistics), my co-author on rerun intervals, will review the analysis plan. **Willie Huang** (Research Computing) manages the cloud account, which allows 1,500 processors at once. The Year 1 campaign needs about 35,000 processor-hours, roughly a day at that limit, so computing will not hold us up. Hallidie offers bachelor’s degrees and one professional master’s degree, with 265 computing majors and no doctoral programs. Undergraduates are the research team here.

##### 7. Dissemination and sharing

- **Software.** A pytest plugin and a GitHub Action (which runs it automatically), under the OSI-approved Apache-2.0 license, in a public repository from the first month. Each release will be archived on Zenodo with a DOI.

- **Data.** Run logs, traced features and cause labels on Zenodo, with a DOI, under CC BY 4.0: version 1 by August 2027 and the full set by August 2028, ahead of the Foundation’s deadline. Version 1 will use codes and omit anything that identifies a project. Names will be added only after IRB approval and after the maintainers have been told.

- **Interviews.** Recordings and transcripts stay private. We will publish only de-identified themes.

- **Papers.** One on RQ1 and one on RQ2 and RQ3, submitted to testing and software engineering venues such as ICST, ISSTA or MSR, with preprints on arXiv. If the first paper is not accepted for a June 2028 meeting, we will resubmit and present within the award period.

#### References

\[1\] O. Parry, G. M. Kapfhammer, M. Hilton, and P. McMinn. 2022. A survey of flaky tests. *ACM Transactions on Software Engineering and Methodology* 31(1), 17:1–17:74.

\[2\] Q. Luo, F. Hariri, L. Eloussi, and D. Marinov. 2014. An empirical analysis of flaky tests. In *Proc. 22nd ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE)*, 643–653.

\[3\] A. Memon, Z. Gao, B. Nguyen, S. Dhanda, E. Nickell, R. Siemborski, and J. Micco. 2017. Taming Google-scale continuous testing. In *Proc. 39th International Conference on Software Engineering: Software Engineering in Practice Track (ICSE-SEIP)*, 233–242.

\[4\] W. Lam, P. Godefroid, S. Nath, A. Santhiar, and S. Thummalapenta. 2019. Root causing flaky tests in a large-scale industrial setting. In *Proc. 28th ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA)*, 101–111.

\[5\] M. Eck, F. Palomba, M. Castelluccio, and A. Bacchelli. 2019. Understanding flaky tests: The developer’s perspective. In *Proc. 27th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE)*, 830–840.

\[6\] A. Shi, W. Lam, R. Oei, T. Xie, and D. Marinov. 2019. iFixFlakies: A framework for automatically fixing order-dependent flaky tests. In *Proc. 27th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE)*, 545–555.

\[7\] M. Gruber, S. Lukasczyk, F. Kroiß, and G. Fraser. 2021. An empirical study of flaky tests in Python. In *Proc. 14th IEEE Conference on Software Testing, Verification and Validation (ICST)*, 148–158.

\[8\] W. Lam, R. Oei, A. Shi, D. Marinov, and T. Xie. 2019. iDFlakies: A framework for detecting and partially classifying flaky tests. In *Proc. 12th IEEE Conference on Software Testing, Validation and Verification (ICST)*, 312–322.

\[9\] J. Bell, O. Legunsen, M. Hilton, L. Eloussi, T. Yung, and D. Marinov. 2018. DeFlaker: Automatically detecting flaky tests. In *Proc. 40th International Conference on Software Engineering (ICSE)*, 433–444.

\[10\] G. Pinto, B. Miranda, S. Dissanayake, M. d’Amorim, C. Treude, and A. Bertolino. 2020. What is the vocabulary of flaky tests? In *Proc. 17th International Conference on Mining Software Repositories (MSR)*, 492–502.

\[11\] A. Alshammari, C. Morris, M. Hilton, and J. Bell. 2021. FlakeFlagger: Predicting flakiness without rerunning tests. In *Proc. 43rd International Conference on Software Engineering (ICSE)*, 1572–1584.

\[12\] G. Alvarez and J. Gray. 2026. Rerunning on a budget: Early results from 26 small Python projects. Poster, Bay Area Undergraduate Computing Research Day, San Francisco, February 2026.

\[13\] G. Alvarez and V. Nguyen. 2023. How many reruns are enough? Interval estimates for intermittent test failures. *Pacific Small College Computing Conference*, 41–50.

\[14\] P. Auer, N. Cesa-Bianchi, and P. Fischer. 2002. Finite-time analysis of the multiarmed bandit problem. *Machine Learning* 47(2–3), 235–256.

\[15\] G. Alvarez, T. Okafor, and M. Lindqvist. 2021. What changes when a small project adopts continuous integration: A study of 60 Python repositories. *Pacific Small College Computing Conference*, 112–121.

\[16\] G. Alvarez. 2018. Import-level test selection for Python. *Workshop on Practical Regression Testing*, 9–16.

#### Budget justification

Hallidie College requests **\$137,131** over 24 months: \$62,684 in Year 1 (September 1, 2026 to August 31, 2027) and \$74,447 in Year 2 (September 1, 2027 to August 31, 2028). Lines follow the budget form. Each entry is rounded to the nearest dollar.

| **What each line pays for and how it was calculated**                                                                                                                                                                                                                                                                                                                                                                                   | **Year 1**   | **Year 2**   | **Total**     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------|---------------|
| **A. PI compensation**                                                                                                                                                                                                                                                                                                                                                                                                                  | **\$24,165** | **\$24,888** | **\$49,053**  |
| **A1.** Summer salary. One month for G. Alvarez each summer, at one-ninth of that year’s nine-month base. The 2025–26 base of \$118,800 rises 3% each September 1, to \$122,364 in Year 1 and \$126,034.92 in Year 2.                                                                                                                                                                                                                   | \$13,596     | \$14,004     | \$27,600      |
| **A2.** Course release. One course each spring (2027 and 2028), at the cost of a replacement instructor. The rate includes the instructor’s fringe benefits.                                                                                                                                                                                                                                                                            | \$9,400      | \$9,680      | \$19,080      |
| **A3.** Fringe benefits. 8.6% of PI summer salary only.                                                                                                                                                                                                                                                                                                                                                                                 | \$1,169      | \$1,204      | \$2,373       |
| **B. Undergraduate researchers**                                                                                                                                                                                                                                                                                                                                                                                                        | **\$27,582** | **\$28,523** | **\$56,105**  |
| **B1.** Term wages. 2 students × 8 hours × 30 weeks = 480 hours a year, at \$22.00 an hour in Year 1 and \$22.75 in Year 2.                                                                                                                                                                                                                                                                                                             | \$10,560     | \$10,920     | \$21,480      |
| **B2.** Summer wages. 2 students × 35 hours × 10 weeks = 700 hours a year, at the same hourly rates.                                                                                                                                                                                                                                                                                                                                    | \$15,400     | \$15,925     | \$31,325      |
| **B3.** Fringe benefits. 1.8% of term wages and 9.3% of summer wages, when students are not enrolled and payroll tax applies. Year 1: \$190.08 + \$1,432.20. Year 2: \$196.56 + \$1,481.03.                                                                                                                                                                                                                                             | \$1,622      | \$1,678      | \$3,300       |
| **C. Travel**                                                                                                                                                                                                                                                                                                                                                                                                                           | **\$1,500**  | **\$8,003**  | **\$9,503**   |
| **C1.** PI travel. Grantee meeting in Chicago, \$1,500 flat each year. Year 2 adds one U.S. conference in June 2028 to present project results: air fare \$480, three nights at \$245 (\$735), four days of meals at \$74 (\$296), ground transport \$90 and faculty registration \$850, or \$2,451.                                                                                                                                    | \$1,500      | \$3,951      | \$5,451       |
| **C2.** Undergraduate travel. Both students present at the same conference. Each: \$480 + \$735 + \$296 + \$90 + student registration \$425 = \$2,026. Two students: \$4,052.                                                                                                                                                                                                                                                           | \$0          | \$4,052      | \$4,052       |
| **D. Research computing**                                                                                                                                                                                                                                                                                                                                                                                                               | **\$2,721**  | **\$1,807**  | **\$4,528**   |
| **D1.** Metered computing. Projects × 1,000 runs × 6.09 vCPU-minutes a run ÷ 60 × 1.15 × \$0.052 per vCPU-hour. (A vCPU-hour is one processor for one hour.) The 6.09 is the mean of the 26 pilot suites, setup included. The 1.15 covers retries and interruptions: the pilot was billed 911 vCPU-hours against 792 calculated. Year 1, 300 projects: 30,454 × 1.15 = 35,022 vCPU-hours. Year 2, 100 projects: 10,151 × 1.15 = 11,674. | \$1,821      | \$607        | \$2,428       |
| **D2.** Storage. Run logs, traces and labels at \$25 per terabyte per month for 12 months each year: an average of 3 TB in Year 1 and 4 TB in Year 2, as the held-out data are added.                                                                                                                                                                                                                                                   | \$900        | \$1,200      | \$2,100       |
| **E. Participant payments**                                                                                                                                                                                                                                                                                                                                                                                                             | **\$0**      | **\$2,250**  | **\$2,250**   |
| **E1.** Participant payments. 30 software maintainers × \$75 for one 30-minute video interview. Thirty allows for projects that repaired, acknowledged or did not act on their report. The flat \$75 pays skilled volunteers for the call and for time spent preparing and scheduling.                                                                                                                                                  | \$0          | \$2,250      | \$2,250       |
| **F. Publication and other**                                                                                                                                                                                                                                                                                                                                                                                                            | **\$0**      | **\$1,000**  | **\$1,000**   |
| **F1.** Publication charges. Open-access or page charges for project papers.                                                                                                                                                                                                                                                                                                                                                            | \$0          | \$1,000      | \$1,000       |
| **F2.** Other. None.                                                                                                                                                                                                                                                                                                                                                                                                                    | \$0          | \$0          | \$0           |
| **G. Total direct costs**                                                                                                                                                                                                                                                                                                                                                                                                               | **\$55,968** | **\$66,471** | **\$122,439** |
| **H.** Indirect costs. 12% of total direct costs, rounded down in each year: \$6,716.16 and \$7,976.52.                                                                                                                                                                                                                                                                                                                                 | \$6,716      | \$7,976      | \$14,692      |
| **I. Total requested**                                                                                                                                                                                                                                                                                                                                                                                                                  | **\$62,684** | **\$74,447** | **\$137,131** |

**Program limits.** PI compensation is \$49,053, or 40.1% of direct costs (limit 45%). Undergraduate wages, fringe benefits and travel (lines B and C2) are \$60,157, or 49.1% of direct costs (minimum 40%). Publication charges are \$1,000 (limit \$1,500). No equipment is requested.

## Tolliver\_SCCR\_2026\_Budget\_Form\_Hallidie.xlsx

[Open the file](output/Tolliver_SCCR_2026_Budget_Form_Hallidie.xlsx) · Excel workbook, 8 KB

**Sheet: Budget**

| The Tolliver Foundation |   |   |   |   |
|---|---|---|---|---|
| Small Colleges Computing Research Program 2026: Budget Form |   |   |   |   |
| Complete the yellow cells in whole dollars. Totals calculate. Leave unused lines at 0. |   |   |   |   |
| Applicant institution | Hallidie College |   |   |   |
| Project title | Rerunning on a Budget: Finding Flaky Software Tests in Small Open-Source Python Projects |   |   |   |
| Principal investigator | Gabriel Alvarez, Associate Professor, Computing and Information Science |   |   |   |
| Budget line | Year 1<br>9/1/26 - 8/31/27 | Year 2<br>9/1/27 - 8/31/28 | Total | Basis of calculation (brief) |
| A. PI compensation | 24165 | 24888 | 49053 |   |
| A1. Summer salary | 13596 | 14004 | 27600 | 1 month a year at 1/9 of base: \$122,364 (Y1), \$126,034.92 (Y2) |
| A2. Course release | 9400 | 9680 | 19080 | 1 course each spring at replacement cost, fringe included |
| A3. Fringe benefits | 1169 | 1204 | 2373 | 8.6% of summer salary only |
| B. Undergraduate researchers | 27582 | 28523 | 56105 |   |
| B1. Term wages | 10560 | 10920 | 21480 | 2 students x 8 hr x 30 wk = 480 hr a year, \$22.00 then \$22.75 |
| B2. Summer wages | 15400 | 15925 | 31325 | 2 students x 35 hr x 10 wk = 700 hr a year, \$22.00 then \$22.75 |
| B3. Fringe benefits | 1622 | 1678 | 3300 | 1.8% of term wages plus 9.3% of summer wages |
| C. Travel | 1500 | 8003 | 9503 |   |
| C1. PI travel (include grantee meeting) | 1500 | 3951 | 5451 | Grantee meeting \$1,500 a year; Y2 adds conference, \$2,451 |
| C2. Undergraduate travel | 0 | 4052 | 4052 | Y2 conference: 2 students x \$2,026 |
| D. Research computing | 2721 | 1807 | 4528 |   |
| D1. Metered computing | 1821 | 607 | 2428 | 300, then 100 projects x 1,000 x 6.09/60 hr x 1.15 x \$0.052 |
| D2. Storage | 900 | 1200 | 2100 | \$25 per TB-month x 12 months: 3 TB (Y1), 4 TB (Y2) |
| E. Participant payments | 0 | 2250 | 2250 |   |
| E1. Participant payments | 0 | 2250 | 2250 | 30 maintainers x \$75 for a 30-minute interview |
| F. Publication and other | 0 | 1000 | 1000 |   |
| F1. Publication charges | 0 | 1000 | 1000 | Open-access or page charges for project papers |
| F2. Other (explain) | 0 | 0 | 0 | None |
| G. Total direct costs | 55968 | 66471 | 122439 |   |
| H. Indirect costs (maximum 12% of G, rounded down) | 6716 | 7976 | 14692 | 12% of G, rounded down in each year |
| I. TOTAL REQUESTED | 62684 | 74447 | 137131 |   |
| Program limits |   |   |   |   |
| Check | This budget | Limit | Result |   |
| Total requested | 137131 | 140000 | OK |   |
| PI compensation, share of direct | 0.4006 | 0.45 | OK |   |
| Undergraduate share of direct (B + C2) | 0.4913 | 0.4 | OK |   |
| Indirect, share of direct | 0.12 | 0.12 | OK |   |
| Publication charges | 1000 | 1500 | OK |   |
