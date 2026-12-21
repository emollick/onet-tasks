# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Outlook\_Workbook\_July\_2026.xlsx

[Open the file](output/Outlook_Workbook_July_2026.xlsx) · Excel workbook, 284 KB

**Sheet: Read me**

| Calico Basin Exhibits, Inc. - outlook and report workbook |   |
|---|---|
| Supports the report to the owners for the August 27, 2026 meeting. Data as of July 31, 2026 (July closed). |   |
| How to use it |   |
| Change an assumption | Go to Assumptions and edit a blue cell on yellow. Everything recalculates, including Report numbers. Then look at Checks: every line should still read OK. |
| Follow a number | Start at Report numbers. Each figure in the report is listed with the page that calculates it. From there the formulas lead back to the Src\_ sheets, which are copies of the source files with the same cell addresses. |
| Colors | Blue on yellow: input. Black: formula. Gray column headings on Src\_ sheets: helper formulas added to the export. Nothing else on the Src\_ sheets was changed. |
| Pages |   |
| Report numbers | Every figure in the report with a live link. |
| Assumptions | All inputs, with source or reason. |
| Results to July | Actual, budget and last year. Revenue by show. Reasons for the budget miss. Chart data. |
| Win rates | What last July's CRM list turned into, by stage and job type. |
| Job margins | Actual job cost against the estimate at signing. |
| Sales outlook | Revenue and job cost by show month. Reconciles to the sales figures in Bryan Walsh's email. |
| P&amp;L outlook | Monthly income to March 2027. Full-year comparison with April, budget and 2025. Bridge from April. |
| Cash outlook | Monthly cash to March 2027, with and without each request. Balance sheet proof. |
| Covenants | The June 30 certificate reproduced, then the tests at September 30, December 31 and March 31, with each request. |
| Distribution | The special distribution: failing test, largest amount, later dates, 2023 precedent. |
| Router | Outside fabrication, payback, financing and the equipment debt limit. |
| Range | Low and high cases, and one change at a time. |
| Checks | Ties to the ledger, certificate, aging, debt schedule and April report. |
| Method, in order |   |
| 1. Signed jobs | Contract value from the register, less a 1.9% allowance for cancellations from September on. Cost is the estimate at signing plus the usual overrun for that job type. |
| 2. Open pipeline | Estimated value times the share of dollars that last July's list actually produced, by stage and job type. CRM probabilities are not used. |
| 3. Jobs never logged | Last year's late-signed jobs that were not in the CRM list, same month, without CONEXPO and PACK EXPO Las Vegas. |
| 4. Overhead | April to July 2026 average, adjusted for the planning notes (rent, audit fees). Utilities follow last year's months. |
| 5. Cash and covenants | Timing rules from the planning notes. Covenant definitions from the loan agreement. |
| Judgments and limits to know about |   |
| Corvane Mobility | The \$393,200 balance is written down in full in August, and the \$1,140,000 CES 2027 job is left out until the deposit clears. Both can be reversed on Assumptions. |
| One year of win rates | There is only one closed-out pipeline to learn from. It closed at 24% of estimated dollars for September-December shows and 39% for January-March shows. The outlook uses the combined rate; Range shows each. |
| Spring 2027 shows | No April 2027 or later show is in the register or CRM. The report's cash figures leave out their deposits and costs. The foot of Cash outlook shows what they could add. The June 30, 2027 coverage figure uses a placeholder. |
| Show calendar | That CONEXPO runs every three years, and that PACK EXPO and InfoComm alternate cities, is general industry knowledge. The register agrees: no CONEXPO in 2025, PACK EXPO in Chicago in 2026, InfoComm in Orlando in 2025. |
| Timing rules tested | Applied to actual jobs starting from July 31, 2025 cash, the rules come within \$30,000 of actual month-end cash at January, February and March 2026. The largest miss from August to March was about \$420,000 (August 2025). This test was run outside the workbook. |
| Router savings | The share of outside price that would still be spent in house (50%) is an estimate. The report relies only on the best case, where nothing is spent in house. |

**Sheet: Report numbers**

| Every figure in the report, traced to its calculation |   |   |   |
|---|---|---|---|
| Live links. If an assumption changes, compare this page with the report before it is reused. |   |   |   |
| Section | Figure | Value | Calculated on |
| 1 Results | Revenue, January-July 2026 | 26414250 | Results to July, B5 |
|   | Revenue budget | 25924000 | Results to July, C5 |
|   | Revenue 2025 | 19666800 | Results to July, D5 |
|   | Gross profit 2026 | 8369625 | Results to July, B7 |
|   | Gross profit budget | 8684500 | Results to July, C7 |
|   | Gross profit 2025 | 6284105 | Results to July, D7 |
|   | Gross margin 2026 | 0.3169 | Results to July, B15 |
|   | Gross margin budget | 0.335 | Results to July, C15 |
|   | Gross margin 2025 | 0.3195 | Results to July, D15 |
|   | Overhead 2026 | 4592876 | Results to July, B8 |
|   | Overhead budget | 4488300 | Results to July, C8 |
|   | Overhead 2025 | 4188900 | Results to July, D8 |
|   | Operating income 2026 | 3776749 | Results to July, B10 |
|   | Operating income budget | 4196200 | Results to July, C10 |
|   | Operating income 2025 | 2095205 | Results to July, D10 |
|   | Net income 2026 | 3521820 | Results to July, B14 |
|   | Net income budget | 3651568 | Results to July, C14 |
|   | Net income 2025 | 1539164 | Results to July, D14 |
|   | One-time income in 2026 | 291150 | Results to July, B13 |
|   | Revenue ahead of 2025 | 6747450 | Results to July, F5 |
|   | CONEXPO revenue | 5899950 | Results to July, B20 |
|   | InfoComm 2026 | 1829900 | Results to July, B21 |
|   | InfoComm 2025 | 317200 | Results to July, D21 |
|   | CONEXPO and InfoComm, more than 2025 | 7412650 | Results to July, F20 |
|   | All other work 2026 | 18684400 | Results to July, B36 |
|   | All other work 2025 | 19349600 | Results to July, D36 |
|   | change from 2025 | -0.0344 | Results to July, H36 |
|   | change from budget | -0.0715 | Results to July, G36 |
|   | Custom builds over estimate, January-July | 803805 | Results to July, B43 |
|   | as % of estimate | 0.0757 | Results to July, B44 |
|   | CONEXPO overtime in supervision and payroll taxes | 76385.5 | Results to July, B47 |
|   | Operating income behind budget | -419451 | Results to July, E10 |
|   | Overhead over budget | 104576 | Results to July, E8 |
| 2 Outlook | Revenue 2026 | 41,432,404.43 | P&amp;L outlook, C41 |
|   | April outlook | 46212800 | P&amp;L outlook, D41 |
|   | budget | 45146000 | P&amp;L outlook, E41 |
|   | 2025 | 38150050 | P&amp;L outlook, F41 |
|   | Gross profit 2026 | 13,164,931.34 | P&amp;L outlook, C42 |
|   | April outlook | 15160724 | P&amp;L outlook, D42 |
|   | budget | 15124000 | P&amp;L outlook, E42 |
|   | 2025 | 12184715 | P&amp;L outlook, F42 |
|   | Operating income 2026 | 5,026,484.75 | P&amp;L outlook, C44 |
|   | April outlook | 7392749 | P&amp;L outlook, D44 |
|   | budget | 7445700 | P&amp;L outlook, E44 |
|   | 2025 | 4913469 | P&amp;L outlook, F44 |
|   | Revenue, first quarter 2027 | 9,096,526.02 | P&amp;L outlook, S10 |
|   | Gross profit, first quarter 2027 | 2,917,898.15 | P&amp;L outlook, S12 |
|   | Operating income, first quarter 2027 | 974944 | P&amp;L outlook, S30 |
|   | First quarter 2026 revenue | 15415800 | P&amp;L outlook, C10 |
|   | First quarter 2026 gross profit | 4843524 | P&amp;L outlook, C12 |
|   | First quarter 2026 operating income | 2741549 | P&amp;L outlook, C30 |
|   | First quarter 2025 revenue | 9662400 | Results to July, D52 |
|   | August-December revenue, this outlook | 15,018,154.43 | Sales outlook, L27 |
|   | August-December revenue, budget | 19222000 | Sales outlook, L52 |
|   | PACK EXPO Las Vegas, September 2025 | 2989000 | Src\_Jobs |
|   | PACK EXPO Chicago, signed for October 2026 | 407150 | Src\_Jobs |
|   | April-July against budget (operating income) | -366500 | P&amp;L outlook, C50 |

… (74 more rows in the original file)

**Sheet: Assumptions**

| Assumptions |   |   |
|---|---|---|
| Blue cells on yellow are inputs: change them and everything downstream recalculates. Black cells are calculated from the source data. |   |   |
| Assumption | Value | Where it comes from / why |
| Sales |   |   |
| Which win rates to use (1 to 4) | 1 | 1 = all 389 opportunities closed out from July 2025 (used in the report). 2 = same, without CONEXPO. 3 = only shows Sep to Dec 2025, the weaker half. 4 = only shows Jan to Mar 2026, the stronger half. See Win rates. |
| Signed jobs that cancel before the show | 0.019 | Last year's experience: signed at 07/31/2025 for shows to March, later cancelled. Not applied to August shows, which are days away. Overwrite to change. |
| Jobs that never reach the CRM, as a multiple of last year's | 1 | Planning notes say some smaller jobs are signed without being logged. Last year there were 118 of them. CONEXPO and PACK EXPO Las Vegas are excluded because neither show happens here this fall or winter. |
| Client held out of the outlook until it pays | Corvane Mobility | CES 2027 job 26-1310, \$1,140,000. No deposit received, shop has not started, and the same client owes \$393,200 from CES 2026 (AR collection notes). |
| Include that client's job? (0 = no, 1 = yes) | 0 | Set to 1 only when the 30% deposit (\$342,000) has cleared. |
| Job cost |   |   |
| Cost over signing estimate: Custom build | 0.0763 | Actual cost over estimate at signing, all closed jobs of this type. Applied to signed jobs. Overwrite to test. |
| Cost over signing estimate: Rental | 0.0057 | As above. |
| Cost over signing estimate: I&amp;D / show services | 0.0025 | As above. |
| Cost over signing estimate: Graphics &amp; refurb | -0.0014 | As above. |
| Cost as % of contract, unsigned work: Custom build | 0.7063 | Actual cost as a share of contract value, all closed jobs of this type. |
| Cost as % of contract, unsigned work: Rental | 0.5905 | As above. |
| Cost as % of contract, unsigned work: I&amp;D / show services | 0.7526 | As above. |
| Cost as % of contract, unsigned work: Graphics &amp; refurb | 0.6363 | As above. |
| Sales commission, % of revenue | 0.02 | Planning notes, overhead. |
| Overhead and other |   |   |
| Rent per month to September 2026 | 92400 | Planning notes; GL 6110. |
| Rent per month from October 1, 2026 | 99800 | Planning notes (lease section 3.2). |
| Extra audit and tax fees in each of February and March | 21000 | Planning notes. |
| Depreciation per month | 62500 | Planning notes. |
| Corvane CES 2026 balance outstanding | 393200 | Invoice INV-38465, 200 days old at July 31. Two payment promises missed. |
| Share of that balance written down in August 2026 | 1 | Judgment: full reserve. The client says vendors are paid only when a funding round closes, with no date. Under the loan this write-down is not added back. |
| Capital spending |   |   |
| Ordinary replacements per month | 15000 | Planning notes. |
| Box truck on order, PO 11862, paid November 2026 | 92000 | Planning notes. Not financed. |
| Cash timing |   |   |
| Customer pays at signing | 0.3 | Planning notes, standard terms. |
| Customer pays the month before the show | 0.4 | As above. |
| Customer pays the month after the show | 0.2 | 30% after the show, about two thirds of it the next month. |
| Customer pays two months after the show | 0.1 | The remaining third. |
| Job cost incurred two months before the show | 0.1 | Planning notes. |
| Job cost incurred the month before | 0.3 | As above. |
| Job cost incurred in the show month | 0.6 | As above. |
| Share of a month's job cost unpaid at month end | 0.35 | Planning notes. |
| Spring 2027 shows (April to July), as a multiple of spring 2026 | 0 | 0 = leave out (used in the report), because no April 2027 or later show is in the register or CRM yet. 1 = repeat spring 2026 without InfoComm. Changes cash in late 2026 and early 2027 only. See Cash outlook, memo at the foot. |
| Loan terms |   |   |
| Fixed charge coverage, minimum | 1.2 | Loan agreement 7.1(a). |
| Funded debt to Adjusted EBITDA, maximum | 2.5 | 7.1(b). |
| Month-end cash, minimum | 1500000 | 7.1(c). |
| Limit on all equipment debt outstanding | 600000 | Definition of Permitted Purchase Money Debt; section 7.2. |
| Tax distribution, % of quarterly net income | 0.32 | Definition of Tax Distribution. Nothing for a loss quarter (planning notes). |
| The two requests |   |   |
| Special distribution, September 30, 2026 | 1250000 | Helen Shaw email, August 13, 2026. |
| Router and printer, quoted total | 618400 | Trestle quote TM-26-4471. \$402,900 + \$176,500 + \$39,000. |
| Dust collection and 480V power, not in the quote | 45000 | Electrician's estimate, Raul Simmons email, August 10, 2026. Assumed paid in November. |
| Service plan per year | 19500 | Raul Simmons email. |
| Trestle financing, monthly payment | 12613 | 60 months at 8.25%, first payment December 2026. |
| Trestle financing rate | 0.0825 | As above. |
| Outside fabrication per year claimed | 515000 | \$128,800 first quarter x 4, Raul Simmons email. |
| In-house material, labor and power to do the same work, % of outside price | 0.5 | An estimate, not from the files. Materials still have to be bought and people paid. Raul to replace with shop data. The best case on the Router page uses 0%. |

**Sheet: Results to July**

| Results January to July 2026 against budget and last year |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Whole dollars. Actuals from the GL trend, budget from the approved FY2026 budget. |   |   |   |   |   |   |   |   |
|   | 2026 actual | Budget | 2025 actual | vs budget | vs 2025 | vs budget % | vs 2025 % | Note |
| Revenue | 26414250 | 25924000 | 19666800 | 490250 | 6747450 | 0.0189 | 0.3431 |   |
| Job cost | 18044625 | 17239500 | 13382695 | 805125 | 4661930 | 0.0467 | 0.3484 |   |
| Gross profit | 8369625 | 8684500 | 6284105 | -314875 | 2085520 | -0.0363 | 0.3319 |   |
| Sales commissions | 528285 | 518600 | 393336 | 9685 | 134949 | 0.0187 | 0.3431 |   |
| Other operating overhead | 4064591 | 3969700 | 3795564 | 94891 | 269027 | 0.0239 | 0.0709 |   |
| Operating income before depreciation | 3776749 | 4196200 | 2095205 | -419451 | 1681544 | -0.1 | 0.8026 |   |
| Depreciation | 428447 | 427000 | 407660 | 1447 | 20787 | 0.0034 | 0.051 |   |
| Interest | 117632 | 117632 | 148381 | 0 | -30749 | 0 | -0.2072 |   |
| One-time: insurance recovery and equipment gain | 291150 | 0 | 0 | 291150 | 291150 | n/a | n/a |   |
| Net income | 3521820 | 3651568 | 1539164 | -129748 | 1982656 | -0.0355 | 1.2881 |   |
| Gross margin % | 0.3169 | 0.335 | 0.3195 |   |   |   |   |   |
| Operating income % of revenue | 0.143 | 0.1619 | 0.1065 |   |   |   |   |   |
| Revenue by show: where the growth came from |   |   |   |   |   |   |   |   |
| Show | 2026 actual | Budget | 2025 actual | vs budget | vs 2025 | vs budget % | vs 2025 % | Note |
| CONEXPO-CON/AGG | 5899950 | 4300000 | 0 | 1599950 | 5899950 | 0.3721 | n/a | Every three years. Next in 2029 |
| InfoComm | 1829900 | 1500000 | 317200 | 329900 | 1512700 | 0.2199 | 4.7689 | Las Vegas in even years, Orlando in odd years |
| CES | 4849150 | 4948000 | 4758050 | -98850 | 91100 | -0.02 | 0.0191 |   |
| NAB Show | 2989000 | 3299000 | 3172100 | -310000 | -183100 | -0.094 | -0.0577 |   |
| SHOT Show | 1159100 | 1269000 | 1219950 | -109900 | -60850 | -0.0866 | -0.0499 |   |
| ICSC Las Vegas | 1012600 | 1117000 | 1073600 | -104400 | -61000 | -0.0935 | -0.0568 |   |
| JCK Las Vegas | 975950 | 1079000 | 1037100 | -103050 | -61150 | -0.0955 | -0.059 |   |
| WasteExpo | 805250 | 888000 | 854000 | -82750 | -48750 | -0.0932 | -0.0571 |   |
| Expo West | 744200 | 825000 | 793000 | -80800 | -48800 | -0.0979 | -0.0615 |   |
| Cosmoprof | 646550 | 710000 | 683150 | -63450 | -36600 | -0.0894 | -0.0536 |   |
| Licensing Expo | 549050 | 609000 | 585650 | -59950 | -36600 | -0.0984 | -0.0625 |   |
| World of Concrete | 524550 | 571000 | 549000 | -46450 | -24450 | -0.0813 | -0.0445 |   |
| Pizza Expo | 524600 | 571000 | 549000 | -46400 | -24400 | -0.0813 | -0.0444 |   |
| MAGIC February | 402600 | 444000 | 427050 | -41400 | -24450 | -0.0932 | -0.0573 |   |
| Corporate and private events | 3501800 | 3794000 | 3647950 | -292200 | -146150 | -0.077 | -0.0401 |   |
| Total | 26414250 | 25924000 | 19666800 | 490250 | 6747450 | 0.0189 | 0.3431 |   |
| Everything except CONEXPO and InfoComm | 18684400 | 20124000 | 19349600 | -1439600 | -665200 | -0.0715 | -0.0344 |   |
| CONEXPO share of the growth over 2025 |   |   |   |   | 0.8744 |   |   |   |
| Gross profit against budget |   |   |   |   |   |   |   |   |
| More revenue than budget, at budget margin | 164233 |   |   |   |   |   |   |   |
| Lower margin than budget | -479108 |   |   |   |   |   |   |   |
| Total gross profit variance | -314875 |   |   |   |   |   |   |   |
| Custom builds: cost over the estimate at signing, January-July 2026 | 803805 |   |   |   |   |   |   |   |
| as % of estimate | 0.0757 |   |   |   |   |   |   |   |
| Other job types: cost over estimate | 19529 |   |   |   |   |   |   |   |
| CONEXPO gross profit | 1863989 |   |   |   |   |   |   |   |
| Supervision and payroll taxes: Feb-Mar 2026 above the April-July average (CONEXPO overtime) | 76385.5 |   |   |   |   |   |   |   |
| Revenue by quarter (chart in the report) |   |   |   |   |   |   |   |   |
| Quarter | CONEXPO | Everything else | Total |   |   |   |   |   |
| Q1 2025 | 0 | 9662400 | 9662400 |   |   |   |   |   |
| Q2 2025 | 0 | 8735600 | 8735600 |   |   |   |   |   |
| Q3 2025 | 0 | 9137900 | 9137900 |   |   |   |   |   |
| Q4 2025 | 0 | 10614150 | 10614150 |   |   |   |   |   |
| Q1 2026 | 5899950 | 9515850 | 15415800 |   |   |   |   |   |
| Q2 2026 | 0 | 9789750 | 9789750 |   |   |   |   |   |
| Q3 2026 outlook | 0 | 5,892,884.05 | 5,892,884.05 |   |   |   |   |   |
| Q4 2026 outlook | 0 | 10,333,970.38 | 10,333,970.38 |   |   |   |   |   |
| Q1 2027 outlook | 0 | 9,096,526.02 | 9,096,526.02 |   |   |   |   |   |

**Sheet: Win rates**

| What the CRM pipeline turned into last year |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every opportunity open at 07/31/2025 for shows through 03/31/2026, with its outcome. Rate = final contract \$ won / estimated \$ in the pipeline. |   |   |   |   |   |   |   |   |   |   |   |
| Stage | Type | Number | Pipeline est. \$ | CRM-weighted \$ | Number won | Final \$ won | 1 All | 2 No CONEXPO | 3 Sep-Dec shows | 4 Jan-Mar shows | Rate used |
| Verbal commit | Custom build | 25 | 5517500 | 4965750 | 18 | 3745700 | 0.6789 | 0.6313 | 0.2427 | 0.7968 | 0.6789 |
| Verbal commit | Rental | 31 | 2464000 | 2217600 | 27 | 2209550 | 0.8967 | 0.9148 | 0.8507 | 0.9469 | 0.8967 |
| Verbal commit | I&amp;D / show services | 19 | 806000 | 725400 | 17 | 733650 | 0.9102 | 0.9048 | 0.8733 | 0.9381 | 0.9102 |
| Verbal commit | Graphics &amp; refurb | 5 | 114500 | 103050 | 5 | 114600 | 1.0009 | 1.0009 | 0.985 | 1.0164 | 1.0009 |
| Proposal | Custom build | 77 | 18203000 | 10921800 | 22 | 5424300 | 0.298 | 0.256 | 0.1815 | 0.3709 | 0.298 |
| Proposal | Rental | 43 | 3290500 | 1974300 | 22 | 1721850 | 0.5233 | 0.4966 | 0.3688 | 0.6819 | 0.5233 |
| Proposal | I&amp;D / show services | 29 | 1356500 | 813900 | 19 | 913650 | 0.6735 | 0.6268 | 0.6906 | 0.6641 | 0.6735 |
| Proposal | Graphics &amp; refurb | 8 | 127000 | 76200 | 7 | 109300 | 0.8606 | 0.9748 | 0.9713 | 0.7691 | 0.8606 |
| Qualified | Custom build | 75 | 16524500 | 4131125 | 2 | 150150 | 0.0091 | 0.0118 | 0.0099 | 0.0083 | 0.0091 |
| Qualified | Rental | 38 | 2646000 | 661500 | 15 | 897500 | 0.3392 | 0.4136 | 0.4387 | 0.2743 | 0.3392 |
| Qualified | I&amp;D / show services | 27 | 1098500 | 274625 | 18 | 797250 | 0.7258 | 0.7276 | 0.8528 | 0.4459 | 0.7258 |
| Qualified | Graphics &amp; refurb | 12 | 239000 | 59750 | 8 | 198150 | 0.8291 | 0.9436 | 0.839 | 0.8244 | 0.8291 |
| Total |   | 389 | 52387000 | 26925000 | 180 | 17015650 | 0.3248 | 0.314 | 0.2388 | 0.3872 |   |
| By stage: what the CRM says and what happened |   |   |   |   |   |   |   |   |   |   |   |
| Stage | CRM probability | Pipeline est. \$ | Final \$ won | Actual rate | Open now, est. \$ |   |   |   |   |   |   |
| Verbal commit | 0.9 | 8902000 | 6803500 | 0.7643 | 6280000 |   |   |   |   |   |   |
| Proposal | 0.6 | 22977000 | 8169100 | 0.3555 | 16330000 |   |   |   |   |   |   |
| Qualified | 0.25 | 20508000 | 2043050 | 0.0996 | 14665000 |   |   |   |   |   |   |
| Final \$ won as a share of CRM-weighted \$ |   |   |   | 0.632 |   |   |   |   |   |   |   |
| Custom builds: share of estimated \$ won |   |   |   | 0.2316 |   |   |   |   |   |   |   |
| Signed jobs that cancelled, and jobs that were never logged |   |   |   |   |   |   |   |   |   |   |   |
| Signed by 07/31/2025, shows August 2025 to March 2026 |   | 14877400 |   |   |   |   |   |   |   |   |   |
| of which cancelled later |   | 282700 |   |   |   |   |   |   |   |   |   |
| Signed after 07/31/2025, never in the CRM list, shows to March 2026 |   | 2288700 |   |   |   |   |   |   |   |   |   |
| number of those jobs |   | 118 |   |   |   |   |   |   |   |   |   |
| of which CONEXPO and PACK EXPO Las Vegas (not repeated) |   | 387700 |   |   |   |   |   |   |   |   |   |
| carried into the outlook, before the multiple |   | 1901000 |   |   |   |   |   |   |   |   |   |
| Cancellation rate |   | 0.019 |   |   |   |   |   |   |   |   |   |

**Sheet: Job margins**

| What jobs cost against the estimate at signing |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All 847 closed jobs, January 2025 to July 2026. |   |   |   |   |   |   |   |   |
| All closed jobs, January 2025 to July 2026 |   |   |   |   |   |   |   |   |
| Type | Contract \$ | Estimate at signing | Actual cost | Cost over estimate \$ | Cost over estimate % | Actual cost % of contract | Margin estimated | Margin actual |
| Custom build | 37660050 | 24712359 | 26598747 | 1886388 | 0.0763 | 0.7063 | 0.3438 | 0.2937 |
| Rental | 15306150 | 8987819 | 9038970 | 51151 | 0.0057 | 0.5905 | 0.4128 | 0.4095 |
| I&amp;D / show services | 8534700 | 6407114 | 6422890 | 15776 | 0.0025 | 0.7526 | 0.2493 | 0.2474 |
| Graphics &amp; refurb | 3063400 | 1952144 | 1949353 | -2791 | -0.0014 | 0.6363 | 0.3628 | 0.3637 |
| All jobs | 64564300 | 42059436 | 44009960 | 1950524 | 0.0464 | 0.6816 | 0.3486 | 0.3184 |
| January to July 2026 only |   |   |   |   |   |   |   |   |
| Type | Contract \$ | Estimate at signing | Actual cost | Cost over estimate \$ | Cost over estimate % | Actual cost % of contract | Margin estimated | Margin actual |
| Custom build | 16170600 | 10617514 | 11421319 | 803805 | 0.0757 | 0.7063 | 0.3434 | 0.2937 |
| Rental | 5831500 | 3403590 | 3419703 | 16113 | 0.0047 | 0.5864 | 0.4163 | 0.4136 |
| I&amp;D / show services | 3294900 | 2485043 | 2491182 | 6139 | 0.0025 | 0.7561 | 0.2458 | 0.2439 |
| Graphics &amp; refurb | 1117250 | 715144 | 712421 | -2723 | -0.0038 | 0.6377 | 0.3599 | 0.3623 |
| All jobs | 26414250 | 17221291 | 18044625 | 823334 | 0.0478 | 0.6831 | 0.348 | 0.3169 |
| Calendar 2025 only |   |   |   |   |   |   |   |   |
| Type | Contract \$ | Estimate at signing | Actual cost | Cost over estimate \$ | Cost over estimate % | Actual cost % of contract | Margin estimated | Margin actual |
| Custom build | 21489450 | 14094845 | 15177428 | 1082583 | 0.0768 | 0.7063 | 0.3441 | 0.2937 |
| Rental | 9474650 | 5584229 | 5619267 | 35038 | 0.0063 | 0.5931 | 0.4106 | 0.4069 |
| I&amp;D / show services | 5239800 | 3922071 | 3931708 | 9637 | 0.0025 | 0.7504 | 0.2515 | 0.2496 |
| Graphics &amp; refurb | 1946150 | 1237000 | 1236932 | -68 | -0.0001 | 0.6356 | 0.3644 | 0.3644 |
| All jobs | 38150050 | 24838145 | 25965335 | 1127190 | 0.0454 | 0.6806 | 0.3489 | 0.3194 |
| Custom builds by account team: the overrun is in every team |   |   |   |   |   |   |   |   |
| Team | Contract \$ | Estimate at signing | Actual cost | Cost over estimate \$ | Cost over estimate % |   |   |   |
| A | 10438000 | 6874898 | 7369506 | 494608 | 0.0719 |   |   |   |
| B | 7765300 | 5102995 | 5534115 | 431120 | 0.0845 |   |   |   |
| C | 9773700 | 6356062 | 6802447 | 446385 | 0.0702 |   |   |   |
| D | 9683050 | 6378404 | 6892679 | 514275 | 0.0806 |   |   |   |

**Sheet: Sales outlook**

| Sales and job cost outlook by show month, August 2026 to March 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Built from the job register and CRM export at 07/31/2026. Revenue and job cost are booked in the month the show opens. |   |   |   |   |   |   |   |   |   |   |   |
| Month key (yyyymm) | 202608 | 202609 | 202610 | 202611 | 202612 | 202701 | 202702 | 202703 |   |   |   |
| Line | Aug-26 | Sep-26 | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Feb-27 | Mar-27 | Aug-Dec 2026 | Jan-Mar 2027 | Total |
| A. Signed jobs (register contract \$, after expected cancellations) |   |   |   |   |   |   |   |   |   |   |   |
| Custom build | 1743600 | 822959 | 1,498,278.28 | 2,092,517.83 | 128511 | 957945 | 0 | 0 | 6,285,866.10 | 957945 | 7,243,810.67 |
| Rental | 730550 | 183643 | 92557.2 | 554166 | 0 | 123459 | 0 | 26830.3 | 1,560,915.78 | 150289 | 1,711,204.67 |
| I&amp;D / show services | 407100 | 42035.8 | 0 | 0 | 0 | 0 | 0 | 0 | 449136 | 0 | 449136 |
| Graphics &amp; refurb | 136700 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 136700 | 0 | 136700 |
| Signed jobs | 3017950 | 1,048,637.84 | 1,590,835.45 | 2,646,683.62 | 128511 | 1,081,403.17 | 0 | 26830.3 | 8,432,617.64 | 1,108,233.47 | 9,540,851.11 |
| B. Open pipeline (estimated \$ x last year's win rate for that stage and type) |   |   |   |   |   |   |   |   |   |   |   |
| Custom build | 0 | 5647.26 | 705610 | 722864 | 877115 | 1,862,198.91 | 1,191,675.35 | 982841 | 2,311,236.67 | 4,036,715.67 | 6,347,952.33 |
| Rental | 0 | 261320 | 856038 | 487672 | 472740 | 1,091,975.67 | 352860 | 584886 | 2,077,769.80 | 2,029,721.22 | 4,107,491.02 |
| I&amp;D / show services | 0 | 150353 | 267521 | 427773 | 164771 | 586025 | 85221.1 | 200078 | 1,010,418.24 | 871324 | 1,881,742.39 |
| Graphics &amp; refurb | 0 | 36175.4 | 21388 | 99739.2 | 12909.4 | 113317 | 12021.7 | 40092.4 | 170212 | 165432 | 335644 |
| Pipeline expected to be won | 0 | 453496 | 1,850,557.00 | 1,738,048.77 | 1,527,534.80 | 3,653,516.76 | 1,641,777.83 | 1,807,897.96 | 5,569,636.79 | 7,103,192.55 | 12,672,829.34 |
| C. Jobs that will be signed without ever being in the CRM (last year, same month) |   |   |   |   |   |   |   |   |   |   |   |
| Custom build | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Rental | 0 | 0 | 0 | 0 | 55550 | 129550 | 31450 | 33900 | 55550 | 194900 | 250450 |
| I&amp;D / show services | 0 | 84750 | 142150 | 180200 | 63250 | 333650 | 89050 | 51750 | 470350 | 474450 | 944800 |
| Graphics &amp; refurb | 0 | 79350 | 92900 | 203100 | 114650 | 124100 | 37650 | 54000 | 490000 | 215750 | 705750 |
| Unlogged jobs | 0 | 164100 | 235050 | 383300 | 233450 | 587300 | 158150 | 139650 | 1015900 | 885100 | 1901000 |
| REVENUE OUTLOOK | 3017950 | 1,666,234.05 | 3,676,442.45 | 4,768,032.39 | 1,889,495.54 | 5,322,219.93 | 1,799,927.83 | 1,974,378.25 | 15,018,154.43 | 9,096,526.02 | 24,114,680.45 |
| Custom build | 1743600 | 828607 | 2,203,888.75 | 2,815,382.12 | 1,005,625.39 | 2,820,143.48 | 1,191,675.35 | 982841 | 8,597,102.77 | 4,994,660.24 | 13,591,763.00 |
| Rental | 730550 | 444963 | 948595 | 1,041,837.62 | 528290 | 1,344,984.28 | 384310 | 645616 | 3,694,235.57 | 2,374,910.12 | 6,069,145.69 |
| I&amp;D / show services | 407100 | 277139 | 409671 | 607973 | 228021 | 919675 | 174271 | 251828 | 1,929,904.00 | 1,345,774.15 | 3,275,678.15 |
| Graphics &amp; refurb | 136700 | 115525 | 114288 | 302839 | 127559 | 237417 | 49671.7 | 94092.4 | 796912 | 381182 | 1,178,093.60 |
| D. Job cost |   |   |   |   |   |   |   |   |   |   |   |
| Signed jobs: estimate x (1 + overrun) | 2,032,125.71 | 735555 | 1,120,876.77 | 1,826,149.13 | 81440.1 | 743067 | 0 | 15410.4 | 5,796,147.12 | 758477 | 6,554,624.36 |
| Pipeline and unlogged: revenue x actual cost % | 0 | 408753 | 1,384,919.48 | 1,448,785.97 | 1,184,242.78 | 2,879,799.45 | 1,231,372.87 | 1,308,978.30 | 4,426,700.97 | 5,420,150.63 | 9,846,851.60 |
| JOB COST OUTLOOK | 2,032,125.71 | 1,144,308.12 | 2,505,796.24 | 3,274,935.10 | 1,265,682.91 | 3,622,866.30 | 1,231,372.87 | 1,324,388.70 | 10,222,848.09 | 6,178,627.87 | 16,401,475.95 |
| GROSS PROFIT OUTLOOK | 985824 | 521926 | 1,170,646.21 | 1,493,097.29 | 623813 | 1,699,353.63 | 568555 | 649990 | 4,795,306.34 | 2,917,898.15 | 7,713,204.49 |
| Gross margin % | 0.3267 | 0.3132 | 0.3184 | 0.3131 | 0.3301 | 0.3193 | 0.3159 | 0.3292 | 0.3193 | 0.3208 | 0.3199 |
| E. Why this is lower than the CRM view (Bryan Walsh email, August 14, 2026) |   |   |   |   |   |   |   |   |   |   |   |
| Signed, as reported | 3017950 | 1068950 | 1621650 | 2697950 | 131000 | 2242350 | 0 | 27350 | 8537500 | 2269700 | 10807200 |
| Pipeline at CRM probabilities, as reported | 0 | 550950 | 2465125 | 2571475 | 2254425 | 5307625 | 2846625 | 3120025 | 7841975 | 11274275 | 19116250 |
| CRM view | 3017950 | 1619900 | 4086775 | 5269425 | 2385425 | 7549975 | 2846625 | 3147375 | 16379475 | 13543975 | 29923450 |
| less Corvane CES 2027 (no deposit) | 0 | 0 | 0 | 0 | 0 | -1140000 | 0 | 0 | 0 | -1140000 | -1140000 |
| less expected cancellations | 0 | -20312.2 | -30814.6 | -51266.4 | -2489.26 | -20946.8 | 0 | -519.704 | -104882 | -21466.5 | -126349 |
| less pipeline marked down to last year's win rates | 0 | -97453.8 | -614568 | -833426 | -726890 | -1,654,108.24 | -1,204,847.17 | -1,312,127.04 | -2,272,338.21 | -4,171,082.45 | -6,443,420.66 |
| plus jobs the CRM does not catch | 0 | 164100 | 235050 | 383300 | 233450 | 587300 | 158150 | 139650 | 1015900 | 885100 | 1901000 |
| This outlook | 3017950 | 1,666,234.05 | 3,676,442.45 | 4,768,032.39 | 1,889,495.54 | 5,322,219.93 | 1,799,927.83 | 1,974,378.25 | 15,018,154.43 | 9,096,526.02 | 24,114,680.45 |
| F. Same months a year earlier (actual) and budget |   |   |   |   |   |   |   |   |   |   |   |
| Actual revenue, same month last year | 3172050 | 4697050 | 3172050 | 5856150 | 1585950 | 6708450 | 1011550 | 7695800 | 18483250 | 15415800 | 33899050 |
| Budget revenue 2026 | 3299000 | 4885000 | 3299000 | 6090000 | 1649000 |   |   |   | 19222000 |   |   |
| The budget for August to December was last year plus 4%, so it includes PACK EXPO Las Vegas (2025: \$2,989,000 in September). In 2026 PACK EXPO is in Chicago, where the register shows four jobs. |   |   |   |   |   |   |   |   |   |   |   |
| Signed at the same date last year (07/31/2025) for the same months | 3172050 | 3965600 | 1419100 | 3441100 | 113300 | 1471900 | 0 | 1294350 | 12111150 | 2766250 | 14877400 |

**Sheet: P&amp;L outlook**

| Income outlook, 2026 and first quarter 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| January to July 2026 actual; August 2026 on is outlook. Whole dollars. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Outlook | Outlook | Outlook | Outlook | Outlook |   | Outlook | Outlook |
| Line | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | Jun-26 | Jul-26 | Aug-26 | Sep-26 | Oct-26 | Nov-26 | Dec-26 | FY2026 | Jan-27 | Feb-27 |
| Custom exhibits | 4304400 | 485150 | 5220000 | 2018200 | 2207150 | 1322850 | 612850 | 1743600 | 828607 | 2,203,888.75 | 2,815,382.12 | 1,005,625.39 | 24,767,702.77 | 2,820,143.48 | 1,191,675.35 |
| Rental exhibits | 1379650 | 293550 | 1409700 | 873000 | 935050 | 606350 | 334200 | 730550 | 444963 | 948595 | 1,041,837.62 | 528290 | 9,525,735.57 | 1,344,984.28 | 384310 |
| I&amp;D and show services | 776900 | 155850 | 844600 | 484200 | 520250 | 333450 | 179650 | 407100 | 277139 | 409671 | 607973 | 228021 | 5,224,804.00 | 919675 | 174271 |
| Graphics and refurbishment | 247500 | 77000 | 221500 | 175800 | 184050 | 129400 | 82000 | 136700 | 115525 | 114288 | 302839 | 127559 | 1,914,162.08 | 237417 | 49671.7 |
| Revenue | 6708450 | 1011550 | 7695800 | 3551200 | 3846500 | 2392050 | 1208700 | 3017950 | 1,666,234.05 | 3,676,442.45 | 4,768,032.39 | 1,889,495.54 | 41,432,404.43 | 5,322,219.93 | 1,799,927.83 |
| Job cost | 4612711 | 684487 | 5275078 | 2388592 | 2619076 | 1660070 | 804611 | 2,032,125.71 | 1,144,308.12 | 2,505,796.24 | 3,274,935.10 | 1,265,682.91 | 28,267,473.09 | 3,622,866.30 | 1,231,372.87 |
| Gross profit | 2095739 | 327063 | 2420722 | 1162608 | 1227424 | 731980 | 404089 | 985824 | 521926 | 1,170,646.21 | 1,493,097.29 | 623813 | 13,164,931.34 | 1,699,353.63 | 568555 |
| Shop and warehouse supervision | 67037 | 87647 | 90151 | 67852 | 69861 | 69878 | 69668 | 69314.8 | 69314.8 | 69314.8 | 69314.8 | 69314.8 | 868668 | 69314.8 | 69314.8 |
| Sales salaries | 77690 | 78589 | 75668 | 82632 | 78440 | 80489 | 79151 | 80178 | 80178 | 80178 | 80178 | 80178 | 953549 | 80178 | 80178 |
| Sales commissions | 134169 | 20231 | 153916 | 71024 | 76930 | 47841 | 24174 | 60359 | 33324.7 | 73528.8 | 95360.6 | 37789.9 | 828648 | 106444 | 35998.6 |
| Administrative salaries | 129157 | 143645 | 142527 | 143174 | 151677 | 137000 | 139769 | 142905 | 142905 | 142905 | 142905 | 142905 | 1701474 | 142905 | 142905 |
| Payroll taxes and benefits | 57897 | 77501 | 78039 | 58306 | 61465 | 58322 | 58553 | 59161.5 | 59161.5 | 59161.5 | 59161.5 | 59161.5 | 745890 | 59161.5 | 59161.5 |
| Rent | 92400 | 92400 | 92400 | 92400 | 92400 | 92400 | 92400 | 92400 | 92400 | 99800 | 99800 | 99800 | 1131000 | 99800 | 99800 |
| Utilities | 12910 | 12081 | 12564 | 12851 | 12931 | 16968 | 15824 | 13827 | 14257 | 12216 | 13526 | 10534 | 160489 | 12910 | 12081 |
| Insurance | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 16100 | 193200 | 16100 | 16100 |
| Repairs and vehicles | 16537 | 16631 | 16996 | 16987 | 16799 | 16044 | 16477 | 16576.8 | 16576.8 | 16576.8 | 16576.8 | 16576.8 | 199355 | 16576.8 | 16576.8 |
| Software and IT | 23894 | 24146 | 24474 | 24381 | 23909 | 24216 | 23685 | 24047.8 | 24047.8 | 24047.8 | 24047.8 | 24047.8 | 288944 | 24047.8 | 24047.8 |
| Professional fees | 12791 | 33574 | 33626 | 12622 | 12545 | 12260 | 12380 | 12451.8 | 12451.8 | 12451.8 | 12451.8 | 12451.8 | 192057 | 12451.8 | 33451.8 |
| Marketing | 15890 | 16227 | 15990 | 15723 | 15808 | 15475 | 15881 | 15721.8 | 15721.8 | 15721.8 | 15721.8 | 15721.8 | 189603 | 15721.8 | 15721.8 |
| Bad debt: normal monthly charge | 3000 | 3000 | 3000 | 3000 | 3500 | 3000 | 3000 | 3125 | 3125 | 3125 | 3125 | 3125 | 37125 | 3125 | 3125 |
| Other general and administrative | 21474 | 21811 | 21995 | 21177 | 21229 | 21966 | 20057 | 21107.2 | 21107.2 | 21107.2 | 21107.2 | 21107.2 | 255245 | 21107.2 | 21107.2 |
| Bad debt: Corvane CES 2026 balance | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 393200 | 0 | 0 | 0 | 0 | 393200 | 0 | 0 |
| Operating overhead | 680946 | 643583 | 777446 | 638229 | 653594 | 611959 | 587119 | 1,020,475.50 | 600671 | 646234 | 669376 | 608813 | 8,138,446.59 | 679844 | 629569 |
| Operating income before depreciation | 1414793 | -316520 | 1643276 | 524379 | 573830 | 120021 | -183030 | -34651.2 | -78745.3 | 524412 | 823721 | 14999.2 | 5,026,484.75 | 1,019,509.73 | -61014.1 |
| Depreciation | 60279 | 60709 | 61072 | 61236 | 61366 | 61771 | 62014 | 62500 | 62500 | 62500 | 62500 | 62500 | 740947 | 62500 | 62500 |
| Interest | 17903 | 17536 | 17170 | 16805 | 16439 | 16073 | 15706 | 15340 | 14975 | 14608 | 14242 | 13876 | 190673 | 13510 | 13144 |
| Insurance recovery (income) | 0 | 0 | 0 | 0 | 268400 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 268400 | 0 | 0 |
| Gain on sale of equipment (income) | 0 | 0 | 22750 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22750 | 0 | 0 |
| Net income | 1336611 | -394765 | 1587784 | 446338 | 764425 | 42177 | -260750 | -112491 | -156220 | 447304 | 746979 | -61376.8 | 4,386,014.75 | 943500 | -136658 |
| Full year 2026: this outlook against April, the budget and last year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | This outlook | April outlook | Budget | FY2025 | vs April | vs budget | vs FY2025 |   |   |   |   |   |   |   |   |
| Revenue | 41,432,404.43 | 46212800 | 45146000 | 38150050 | -4,780,395.57 | -3,713,595.57 | 3,282,354.43 |   |   |   |   |   |   |   |   |
| Gross profit | 13,164,931.34 | 15160724 | 15124000 | 12184715 | -1,995,792.66 | -1,959,068.66 | 980216 |   |   |   |   |   |   |   |   |
| Operating overhead | 8,138,446.59 | 7767975 | 7678300 | 7271246 | 370472 | 460147 | 867201 |   |   |   |   |   |   |   |   |
| Operating income before depreciation | 5,026,484.75 | 7392749 | 7445700 | 4913469 | -2,366,264.25 | -2,419,215.25 | 113016 |   |   |   |   |   |   |   |   |
| Net income | 4,386,014.75 |   | 6523027 | 3977741 |   | -2,137,012.25 | 408274 |   |   |   |   |   |   |   |   |
| April outlook rebuilt as first-quarter actual plus April-December budget, which is how the April 30 report describes it (\$46.2 million and \$7.4 million). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What moved operating income since April |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| April outlook | 7392749 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| April to July: actual against budget | -366500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August to December: less revenue than budget (at budget margin after commission) | -1,324,219.74 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August to December: lower margin than budget on that revenue | -235805 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corvane write-down | -393200 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| August to December: other overhead against budget | -46507.5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This outlook | 5,026,516.43 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cash outlook**

| Cash outlook by month, before either request |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Timing rules from the planning schedules. Receipts follow each job: 30% at signing, 40% the month before the show, 20% the month after, 10% the month after that. |   |   |   |   |   |   |   |   |   |   |   |
| Month key (yyyymm) |   |   | 202608 | 202609 | 202610 | 202611 | 202612 | 202701 | 202702 | 202703 |   |
| Line |   | Jul-26 actual | Aug-26 | Sep-26 | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Feb-27 | Mar-27 | Note |
| Work by show month |   |   |   |   |   |   |   |   |   |   |   |
| Signed jobs, revenue |   |   | 3017950 | 1,048,637.84 | 1,590,835.45 | 2,646,683.62 | 128511 | 1,081,403.17 | 0 | 26830.3 |   |
| Not yet signed, revenue |   |   | 0 | 617596 | 2,085,607.00 | 2,121,348.77 | 1,760,984.80 | 4,240,816.76 | 1,799,927.83 | 1,947,547.96 |   |
| Already received on signed jobs |   |   | 2059085 | 302235 | 486495 | 809385 | 39300 | 330705 | 0 | 0 |   |
| Job cost, total |   |   | 2,032,125.71 | 1,144,308.12 | 2,505,796.24 | 3,274,935.10 | 1,265,682.91 | 3,622,866.30 | 1,231,372.87 | 1,324,388.70 |   |
| Job cost already spent |   |   | 820072 | 75152 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| When unsigned work gets signed: share of each show month by signing month (last year, same months, without the one-off shows) |   |   |   |   |   |   |   |   |   |   |   |
| Show month | Revenue | Check = 100% | signed Aug-26 | signed Sep-26 | signed Oct-26 | signed Nov-26 | signed Dec-26 | signed Jan-27 | signed Feb-27 | signed Mar-27 |   |
| Sep-26 | 617596 | 1 | 0.752 | 0.248 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Oct-26 | 2,085,607.00 | 1 | 0.6871 | 0.3129 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| Nov-26 | 2,121,348.77 | 1 | 0.3751 | 0.4394 | 0.1658 | 0.0197 | 0 | 0 | 0 | 0 |   |
| Dec-26 | 1,760,984.80 | 1 | 0.0948 | 0.3794 | 0.3084 | 0.2175 | 0 | 0 | 0 | 0 |   |
| Jan-27 | 4,240,816.76 | 1 | 0.3149 | 0.2388 | 0.224 | 0.1525 | 0.0698 | 0 | 0 | 0 |   |
| Feb-27 | 1,799,927.83 | 1 | 0 | 0 | 0.529 | 0.2408 | 0 | 0.2302 | 0 | 0 |   |
| Mar-27 | 1,947,547.96 | 1 | 0.045 | 0 | 0.1178 | 0.0859 | 0.2278 | 0.4194 | 0.0927 | 0.0114 |   |
| Cash in |   |   |   |   |   |   |   |   |   |   |   |
| Receivables at July 31 (without Corvane) |   |   | 1117580 | 120870 | 0 | 0 | 0 | 0 | 0 | 0 | Ties to the July 31 aging. Old April balances have remittances dated August 12-14 |
| Signed jobs: rest of the deposits due |   |   | 42230.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Net of refunds on expected cancellations |
| Signed jobs: payment the month before the show |   |   | 419455 | 636334 | 1,058,673.45 | 51404.3 | 432561 | 0 | 10732.1 | 0 |   |
| Unsigned jobs: deposit at signing |   |   | 1,285,014.00 | 1,025,539.95 | 907924 | 501641 | 221862 | 369345 | 54169.3 | 6653.23 |   |
| Unsigned jobs: payment the month before the show |   |   | 185762 | 895520 | 831864 | 721069 | 1,696,326.70 | 719971 | 770148 | 8870.98 | Jobs signed in the show month pay in that month |
| After the show: next month |   |   | 0 | 603590 | 333247 | 735288 | 953606 | 377899 | 1,064,443.99 | 359986 |   |
| After the show: second month |   |   | 0 | 0 | 301795 | 166623 | 367644 | 476803 | 188950 | 532222 |   |
| Spring 2027 shows: customer money (if switched on) |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Off in the report. See memo below |
| Total cash in |   |   | 3,050,040.97 | 3,281,853.90 | 3,433,503.80 | 2,176,026.19 | 3,672,000.39 | 1,944,018.95 | 2,088,443.21 | 907732 |   |
| Cash out |   |   |   |   |   |   |   |   |   |   |   |
| Memo: job cost incurred in the month |   | 1203752 | 1,845,204.59 | 1,765,817.25 | 2,612,526.57 | 2,706,952.56 | 1,969,406.92 | 2,675,570.51 | 1,136,140.33 | 794633 | 10% / 30% / 60% timing |
| Job cost paid |   |   | 1,620,696.18 | 1,793,602.82 | 2,316,178.31 | 2,673,903.46 | 2,227,547.90 | 2,428,413.25 | 1,674,940.89 | 914161 |   |
| Overhead and commissions (without bad debt) |   |   | 624150 | 597546 | 643109 | 666251 | 605688 | 676719 | 626444 | 630416 |   |
| Interest |   |   | 15340 | 14975 | 14608 | 14242 | 13876 | 13510 | 13144 | 12778 |   |
| Loan principal |   |   | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 |   |
| Equipment, ordinary |   |   | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 |   |
| Box truck |   |   | 0 | 0 | 0 | 92000 | 0 | 0 | 0 | 0 |   |
| Tax distributions |   |   | 0 | 0 | 0 | 0 | 0 | 362530 | 0 | 0 | 32% of the quarter before; none after a loss quarter |
| Total cash out |   |   | 2,335,586.68 | 2,481,524.00 | 3,049,295.66 | 3,521,796.61 | 2,922,512.31 | 3,556,572.14 | 2,389,928.95 | 1,632,754.77 |   |
| CASH AT MONTH END, before either request |   | 4988469 | 5,702,923.29 | 6,503,253.19 | 6,887,461.33 | 5,541,690.91 | 6,291,179.00 | 4,678,625.80 | 4,377,140.07 | 3,652,117.06 |   |
| Customer deposits held for shows not yet open |   | 4027205 | 3,847,100.97 | 5,238,131.04 | 5,463,083.32 | 3,399,574.94 | 4,427,677.73 | 1,791,440.38 | 1,366,540.57 | 0 |   |
| Cash less customer deposits |   | 961264 | 1,855,822.32 | 1,265,122.15 | 1,424,378.02 | 2,142,115.97 | 1,863,501.27 | 2,887,185.42 | 3,010,599.49 | 3,652,117.06 |   |
| With the requests |   |   |   |   |   |   |   |   |   |   |   |
| Cash with the \$1,250,000 distribution |   |   | 5,702,923.29 | 5,253,253.19 | 5,637,461.33 | 4,291,690.91 | 5,041,179.00 | 3,428,625.80 | 3,127,140.07 | 2,402,117.06 |   |
| Cash with the router paid in cash |   |   | 5,702,923.29 | 6,194,053.19 | 6,578,261.33 | 4,878,290.91 | 5,627,779.00 | 4,015,225.80 | 3,713,740.07 | 2,988,717.06 | Half with the order in September; half and site work in November |
| Cash with both |   |   | 5,702,923.29 | 4,944,053.19 | 5,328,261.33 | 3,628,290.91 | 4,377,779.00 | 2,765,225.80 | 2,463,740.07 | 1,738,717.06 |   |
| Bank minimum |   |   | 1500000 | 1500000 | 1500000 | 1500000 | 1500000 | 1500000 | 1500000 | 1500000 |   |
| Room above the minimum, with both |   |   | 4,202,923.29 | 3,444,053.19 | 3,828,261.33 | 2,128,290.91 | 2,877,779.00 | 1,265,225.80 | 963740 | 238717 |   |
| Balance sheet proof (no decision case) |   |   |   |   |   |   |   |   |   |   |   |
| Cash |   | 4988469 | 5,702,923.29 | 6,503,253.19 | 6,887,461.33 | 5,541,690.91 | 6,291,179.00 | 4,678,625.80 | 4,377,140.07 | 3,652,117.06 |   |
| Receivables, gross |   | 1631650 | 1419455 | 1,194,865.21 | 1,662,756.14 | 2,191,253.96 | 1,436,851.90 | 2,178,815.53 | 1,465,400.34 | 1,165,506.26 |   |
| Allowance |   | -65850 | -462175 | -465300 | -468425 | -471550 | -474675 | -477800 | -480925 | -484050 |   |
| Job costs in progress |   | 895224 | 708303 | 1,329,812.01 | 1,436,542.33 | 868560 | 1,572,283.81 | 624988 | 529755 | 0 |   |
| Prepaid expenses |   | 204410 | 204410 | 204410 | 204410 | 204410 | 204410 | 204410 | 204410 | 204410 | Held flat |
| Property and equipment |   | 3523533 | 3476033 | 3428533 | 3381033 | 3425533 | 3378033 | 3330533 | 3283033 | 3235533 |   |
| Total assets |   | 11177436 | 11,048,949.16 | 12,195,573.41 | 13,103,777.80 | 11,759,897.67 | 12,408,082.70 | 10,539,572.36 | 9,378,813.89 | 7,773,516.32 |   |
| Payables |   | 456541 | 681049 | 653264 | 949612 | 982661 | 724520 | 971677 | 432877 | 313349 | 35% of the month's job cost plus a constant |
| Accrued payroll and other |   | 237951 | 237951 | 237951 | 237951 | 237951 | 237951 | 237951 | 237951 | 237951 | Held flat |
| Customer deposits |   | 4027205 | 3,847,100.97 | 5,238,131.04 | 5,463,083.32 | 3,399,574.94 | 4,427,677.73 | 1,791,440.38 | 1,366,540.57 | 0 |   |
| Term loan and equipment notes |   | 2524400 | 2464000 | 2403600 | 2343200 | 2282800 | 2222400 | 2162000 | 2101600 | 2041200 |   |

… (14 more rows in the original file)

**Sheet: Covenants**

| Loan covenants: past, forecast, and with each request |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Definitions from the Loan and Security Agreement, articles 1 and 7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Actual | Outlook |
| Monthly figures |   | Jul-25 | Aug-25 | Sep-25 | Oct-25 | Nov-25 | Dec-25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | Jun-26 | Jul-26 | Aug-26 |
| Net income |   | -238834 | 327154 | 772423 | 306225 | 1168631 | -135856 | 1336611 | -394765 | 1587784 | 446338 | 764425 | 42177 | -260750 | -112491 |
| Plus interest |   | 20099 | 19733 | 19367 | 19001 | 18635 | 18269 | 17903 | 17536 | 17170 | 16805 | 16439 | 16073 | 15706 | 15340 |
| Plus depreciation |   | 58971 | 59342 | 59708 | 59313 | 60048 | 60471 | 60279 | 60709 | 61072 | 61236 | 61366 | 61771 | 62014 | 62500 |
| Less gains on equipment |   | 0 | 0 | 0 | -14200 | 0 | 0 | 0 | 0 | -22750 | 0 | 0 | 0 | 0 | 0 |
| Less insurance proceeds |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -268400 | 0 | 0 | 0 |
| Adjusted EBITDA |   | -159764 | 406229 | 851498 | 370339 | 1247314 | -57116 | 1414793 | -316520 | 1643276 | 524379 | 573830 | 120021 | -183030 | -34651.2 |
| Capital spending paid in cash |   | 21794 | 18408 | 16770 | 105113 | 11830 | 28891 | 51816 | 12864 | 13609 | 13823 | 13183 | 17394 | 11400 | 15000 |
| Tax distributions paid |   | 254500 | 0 | 0 | 275400 | 0 | 0 | 428500 | 0 | 0 | 809500 | 0 | 0 | 400900 | 0 |
| Other distributions paid |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Scheduled principal |   | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 | 60400 |
| Coverage test, no decision made |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Twelve months ending | Certificate 8/11/26 | Jun 30, 2026 | Sep 30, 2026 | Dec 31, 2026 | Mar 31, 2027 | Jun 30, 2027\* |   |   |   |   |   |   |   |   |   |
| Adjusted EBITDA | 6618279 | 6618279 | 5,223,889.53 | 5,026,484.75 | 3,259,879.88 | 2,839,666.88 |   |   |   |   |   |   |   |   |   |
| Less capital spending | -325495 | -325495 | -309923 | -301089 | -267800 | -268400 |   |   |   |   |   |   |   |   |   |
| Less tax distributions | -1767900 | -1767900 | -1914300 | -1638900 | -1,572,929.99 | -1,002,793.87 |   |   |   |   |   |   |   |   |   |
| Less other distributions | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Available for fixed charges | 4524884 | 4524884 | 2,999,666.53 | 3,086,495.75 | 1,419,149.89 | 1,568,473.01 |   |   |   |   |   |   |   |   |   |
| Principal | 724800 | 724800 | 724800 | 724800 | 724800 | 724800 |   |   |   |   |   |   |   |   |   |
| Interest | 217030 | 217030 | 203852 | 190673 | 177496 | 164316 |   |   |   |   |   |   |   |   |   |
| Fixed charges | 941830 | 941830 | 928652 | 915473 | 902296 | 889116 |   |   |   |   |   |   |   |   |   |
| Fixed charge coverage ratio | 4.8 | 4.8044 | 3.2301 | 3.3715 | 1.5728 | 1.7641 |   |   |   |   |   |   |   |   |   |
| Minimum |   | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 |   |   |   |   |   |   |   |   |   |
| Room: cash that could leave before the test fails |   | 3394688 | 1,885,284.13 | 1,987,928.15 | 336395 | 501534 |   |   |   |   |   |   |   |   |   |
| \* June 30, 2027 uses a placeholder for April-June 2027 (Distribution page), because no shows after March 2027 are in the files. It is also the day the bank loan falls due. Read it as an indication only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Coverage ratio with each request |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Capital or distribution in the test | Sep 30, 2026 | Dec 31, 2026 | Mar 31, 2027 | Meets 1.20 at all three? | Short or over at Mar 31 |   |   |   |   |   |   |   |   |   |
| Neither request | 0 | 3.2301 | 3.3715 | 1.5728 | Yes | 336395 |   |   |   |   |   |   |   |   |   |
| Special distribution, \$1,250,000 on September 30 | 1250000 | 1.8841 | 2.0061 | 0.1875 | No | -913605 |   |   |   |   |   |   |   |   |   |
| Router and printer, paid in cash | 663400 | 2.8972 | 2.6468 | 0.8376 | No | -327005 |   |   |   |   |   |   |   |   |   |
| Both | 1913400 | 1.5511 | 1.2814 | -0.5478 | No | -1,577,005.31 |   |   |   |   |   |   |   |   |   |
| Router financed by Trestle in full (breaks the \$600,000 debt limit) | 45000 | 3.2301 | 3.2772 | 1.4423 | Yes | 230852 |   |   |   |   |   |   |   |   |   |
| Router part-financed up to the debt limit, rest in cash | 346200 | 3.2301 | 2.9723 | 1.156 | No | -40859.7 |   |   |   |   |   |   |   |   |   |
| Savings from the router before March 31, 2027 are left out. Even at the best case (Router page) four and a half months would add about \$58,000, not enough to change any result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other two covenants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Jun 30, 2026 | Sep 30, 2026 | Dec 31, 2026 | Mar 31, 2027 |   |   |   |   |   |   |   |   |   |   |
| Funded debt |   | 2584800 | 2403600 | 2222400 | 2041200 |   |   |   |   |   |   |   |   |   |   |
| Funded debt / Adjusted EBITDA (maximum 2.50) |   | 0.3906 | 0.4601 | 0.4421 | 0.6262 |   |   |   |   |   |   |   |   |   |   |
| Lowest month-end cash, Aug 2026 to Mar 2027, neither request |   | 3,652,117.06 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same, with both requests |   | 1,738,717.06 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum month-end cash |   | 1500000 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Distribution**

| Special distribution: how much, when, and what else |   |   |
|---|---|---|
| 1. The test in section 7.4(b)(ii) looks backward, and it passes |   |   |
|   | Amount |   |
| Available for fixed charges, twelve months to June 30, 2026 | 4524884 |   |
| Less special distribution | -1250000 |   |
| Coverage as if it had been paid in that period | 3.4771 | Above 1.20. But 7.4(b)(i) also requires that no Default would result, and the March 31, 2027 test is forecast to fail if it is paid. |
| 2. The test that fails: March 31, 2027 |   |   |
| Adjusted EBITDA, April 2026 to March 2027 | 3,259,879.88 |   |
| Less capital spending and tax distributions | -1,840,729.99 |   |
| Less special distribution | -1250000 |   |
| Available for fixed charges | 169150 |   |
| Fixed charges | 902296 |   |
| Coverage | 0.1875 |   |
| Short of the minimum by | 913605 |   |
| Bank debt that could be called at March 31, 2027 (term loan) | 1800000 | Section 8.2. The revolver would also close. |
| Extra interest per year at the default rate (3 points) | 54000 |   |
| 3. Is a smaller one possible now? |   |   |
| Largest distribution that keeps March 31, 2027 at exactly 1.20 | 336395 | With no margin for error at all. |
| Gross profit after commission per dollar of unsigned sales (September on) | 0.3043 |   |
| Unsigned sales in the outlook, September to March | 14,573,829.34 |   |
| Shortfall in unsigned sales that uses up all the room | 1,105,299.86 | Simplified: ignores the smaller January tax distribution that would follow. |
| as a share of unsigned sales | 0.0758 |   |
| Room if Corvane pays its old balance by March 31 | 729595 | The August write-down would reverse. Simplified: before any tax distribution effect. |
| Extra room if unsigned custom builds were priced to cover the usual overrun | 317968 | September to March. The overrun expected on custom work not yet signed. |
| 4. When does room open up? Indication for June 30, 2027 |   |   |
| Operating income before depreciation, April-June 2026 actual | 1218230 |   |
| InfoComm 2026 in Las Vegas: gross profit | 533520 |   |
| InfoComm 2025 in Orlando: gross profit | 105253 |   |
| Change in commission | 30254 |   |
| Higher rent | -22200 |   |
| Adjustment for anything else | 0 |   |
| Placeholder: operating income before depreciation, April-June 2027 | 798017 | Spring 2026 repeated, with InfoComm back in Orlando. Not a forecast: no spring 2027 shows are in the files. |
| Coverage at June 30, 2027 on that placeholder | 1.7641 |   |
| Room at June 30, 2027 on that placeholder | 501534 | Rises because the CONEXPO-quarter tax distributions paid in April and July 2026 drop out of the twelve months. |
| Limit on a distribution paid between April 1 and June 29, 2027 | 336395 | Until the June 30, 2027 test, section 7.4(b)(ii) looks back to March 31, 2027. |
| 5. The precedent: October 2023 |   |   |
|   | Amount |   |
| Special distribution paid October 13, 2023 | 900000 | First Amendment, recital B. |
| Coverage at March 31, 2024 | 0.83 | First Amendment, recital A. |
| Waiver fee | 25000 | Section 3(b). Plus the bank's legal costs. |
| Rate increase on the term loan (6.60% to 7.35%) | 0.0075 | Section 3(a), from June 1, 2024. |
| Term loan balance, June 1, 2024 | 3500000 | December 31, 2024 balance plus seven installments. |
| Extra interest June 2024 to June 2027 | 60125 | 37 months, balance falling \$50,000 a month. |
| Cost of that default, before legal fees | 85125 |   |
| 6. The split |   |   |
| Helen Shaw, 60% | 750000 |   |
| Vernon Rojas, 40% | 500000 | Distributions from an S corporation have to follow ownership, so Vernon cannot be paid alone. |

**Sheet: Router**

| CNC router and flatbed printer: what it saves and what it does to the loan |   |   |   |   |
|---|---|---|---|---|
| 1. What was actually spent on outside fabrication |   |   |   |   |
|   | All jobs | CONEXPO | Everything else |   |
| First quarter 2026 | 128800 | 97401 | 31399 | Raul's \$128,800 is right, but most of it was CONEXPO, which runs every three years. Next: March 2029. |
| Full year 2025 | 155999 | 0 | 155999 |   |
| Twelve months to July 2026 | 250200 | 97401 | 152799 |   |
| 2. Payback |   |   |   |   |
|   | Raul's figures | Best case | With in-house costs |   |
| Outside fabrication per year, normal | 515000 | 155999 | 155999 | Uses 2025. The twelve months to July 2026 without CONEXPO are about the same. |
| CONEXPO, one year in three | 0 | 32467 | 32467 |   |
| Material, labor and power to do it in house | 0 | 0 | -94233 | Best case assumes every dollar is saved, which cannot happen. |
| Service plan | 0 | -19500 | -19500 |   |
| Saving per year | 515000 | 168966 | 74733 |   |
| Cost, with site work | 618400 | 663400 | 663400 |   |
| Payback in years | 1.2008 | 3.9262 | 8.8769 |   |
| Payback in months | 14.4093 | 47.1148 | 106.523 |   |
| Payback in years, normal years only (no CONEXPO) | 1.2008 | 4.8601 | 11.3403 | The report says four to five years: the best case here and two rows up. |
| 3. Trestle financing |   |   |   |   |
| Payments per year | 151356 |   |   |   |
| Payments plus service plan per year | 170856 |   |   |   |
| Normal outside fabrication per year | 155999 |   |   |   |
| Payments exceed everything spent outside by | 14857 |   |   |   |
| Total interest over 60 months | 138380 |   |   |   |
| 4. Equipment debt limit (Permitted Purchase Money Debt) |   |   |   |   |
| Limit | 600000 |   |   |   |
| Equipment notes outstanding, November 30, 2026 | 282800 |   |   |   |
| Trestle note | 618400 |   |   |   |
| Over the limit by | 301200 |   |   | The Trestle note alone is over the limit. Section 8.1(b): no grace or cure period. |
| Most that could be financed | 317200 |   |   |   |
| Rest of the quote, in cash | 301200 |   |   |   |
| Monthly payment on the financed part | 6469.67 |   |   |   |
| Coverage at March 31, 2027 on that basis | 1.156 |   |   |   |
| 5. For comparison: custom builds running over their estimates |   |   |   |   |
| January to July 2026 | 803805 |   |   |   |
| Last twelve months | 1324798 |   |   |   |
| times the normal outside fabrication bill | 8.4923 |   |   |   |

… (14 more sheets in the original file: Range, Checks, Src\_GL\_PL, Src\_GL\_BS, Src\_Dist\_Capex, Src\_Budget, Src\_Budget\_Prog, Src\_Jobs, Src\_CRM\_Open, Src\_CRM\_2025, Src\_AR, Src\_AR\_Notes, Src\_Debt, Src\_Plan\_Notes)

## Owners\_Report\_July\_2026.docx

[Open the file](output/Owners_Report_July_2026.docx) · Word document, 88 KB

**Report to the owners: results through July 2026**

For Helen Shaw and Vernon Rojas. From Bonnie Morgan, CFO. For the meeting on Thursday, August 27, 2026.

#### In brief

- **The year so far is good, mostly because of CONEXPO.** Revenue through July was \$26.4 million, \$6.7 million ahead of last year. CONEXPO brought in \$5.9 million of that, and it does not come back until 2029.

- **The full year will fall short of what we told you in April.** I now expect revenue of \$41.4 million and operating income of \$5.0 million. The April report said \$46.2 million and \$7.4 million.

- **Special distribution: I recommend no.** We have the cash, but on my forecast paying it would put us in default on the bank loan on March 31, 2027. What we can do instead is in section 4.

- **Router and printer: I recommend no at this time.** Paying cash would cause the same default, and the saving is much smaller than Raul's estimate. Section 5 has the alternatives.

#### 1. How we have done through July

| **January to July, \$000**                       | **2026**  | **Budget** | **2025**  | **Against budget** |
|--------------------------------------------------|-----------|------------|-----------|--------------------|
| Revenue                                          | 26,414    | 25,924     | 19,667    | 490                |
| Gross profit (revenue less the cost of the jobs) | 8,370     | 8,684      | 6,284     | \(315\)            |
| Gross profit as a share of revenue               | 31.7%     | 33.5%      | 32.0%     |                    |
| Overhead                                         | 4,593     | 4,488      | 4,189     | 105                |
| **Operating income**                             | **3,777** | **4,196**  | **2,095** | **(419)**          |
| Net income                                       | 3,522     | 3,652      | 1,539     | \(130\)            |

Operating income here is profit before depreciation, interest and one-time items, the same measure as in April. Net income for 2026 includes \$291,150 of one-time income, mostly the insurance payment for the May water damage.

**Two shows account for all of the growth over last year.** CONEXPO runs every three years. InfoComm was in Las Vegas this year and Orlando last year. Together they added \$7.4 million. All our other work came to \$18.7 million, 3% below last year and 7% below budget. Almost every repeat show was a little smaller. CES was the exception.

**Custom builds cost more than we estimate.** From January to July they ran \$803,805, or 7.6%, over the cost estimates made at signing. Last year was the same, and so is every account team. Rentals, show services and graphics come in on estimate. So this is not bad luck on a few jobs. Our custom estimates are too low. It is also more than the whole \$419,451 by which operating income is behind budget.

**Overhead was \$104,576 over budget,** mostly supervisors' overtime and payroll taxes around CONEXPO (about \$76,000).

#### 2. Where the year is heading

| **\$000**            | **2026 outlook** | **April outlook** | **Budget** | **2025 actual** | **Q1 2027 outlook** | **Q1 2026 actual** |
|----------------------|------------------|-------------------|------------|-----------------|---------------------|--------------------|
| Revenue              | 41,432           | 46,213            | 45,146     | 38,150          | 9,097               | 15,416             |
| Gross profit         | 13,165           | 15,161            | 15,124     | 12,185          | 2,918               | 4,844              |
| **Operating income** | **5,026**        | **7,393**         | **7,446**  | **4,913**       | **975**             | **2,742**          |

**What to expect.** Revenue for 2026 should be \$41.4 million, with \$5.0 million of operating income. That is slightly better than 2025 and well short of April. The first quarter of 2027 (Q1) should bring \$9.1 million, close to the \$9.7 million of two years earlier but far below this year's \$15.4 million.

(picture: Bar chart of revenue by quarter from Q1 2025 to Q1 2027. CONEXPO adds \$5.9 million in Q1 2026 only.)

*Revenue by quarter, \$ million. Q3 2026 is low because PACK EXPO moved to Chicago.*

**How I built it.** I took the jobs already signed, added open proposals at the rate they actually closed last year, and allowed for the small jobs that never reach our sales system. Costs are what jobs really cost us, not what we estimated.

**Why it is lower than April.** The April outlook left April to December at budget, and the budget for August to December was last year plus 4%. But last September included \$3.0 million from PACK EXPO in Las Vegas. This year that show is in Chicago, and we have \$0.4 million signed for it. I expect \$15.0 million of revenue from August to December, against \$19.2 million in the budget. That lowers operating income by \$1.3 million. Being behind budget from April to July takes \$0.4 million, the Corvane write-down below \$0.4 million, and lower margins and other costs \$0.3 million.

**Why it is lower than Bryan's figure.** Bryan's note to Helen and me puts the year at about \$43 million. His \$10.8 million of signed work is right. For open proposals he uses the odds in our sales system, which give \$19.1 million. A year ago those odds gave \$26.9 million, and \$17.0 million came in. At last year's rate, today's list is worth \$12.7 million.

**Corvane Mobility** owes us \$393,200 from CES in January. It has missed two promised payment dates and says it will pay when its funding closes, with no date. I have assumed we write the balance off. I have also left out its new \$1,140,000 order for CES 2027, because the deposit has not come and the shop has not started.

**How far off could this be?** If proposals close as slowly as they did for last fall's shows, 2026 comes to \$40.2 million of revenue and \$4.7 million of operating income. If they close as well as they did for last winter's shows, and Corvane pays, it is \$42.0 million and \$5.6 million. The range for Q1 2027 revenue is \$7.1 million to \$11.2 million.

#### 3. Cash and the bank

We had \$5.0 million in the bank on July 31. Of that, \$4.0 million is customer deposits for shows that have not opened, and we still have to do most of that work. I expect cash to peak near \$6.9 million in October and be lowest at \$3.7 million in March, against a bank minimum of \$1.5 million. The March figure leaves out deposits for shows after March, because none are in our systems yet. Last March we held \$4.2 million of deposits.

We owe Mojave Meridian \$2.2 million on the term loan, plus \$0.3 million on equipment notes. Nothing is drawn on the revolver. **The loan and the revolver both come due on June 30, 2027,** with \$1,650,000 still to pay, so we need to start on a renewal next month.

We passed every bank test on June 30. The one that matters now is called coverage. It takes the last twelve months of profit, subtracts equipment bought with cash and everything paid out to you, and compares what is left with our loan principal and interest. It must be at least 1.20 at the end of every quarter. The other two tests, on total debt and minimum cash, are not at risk.

| **Coverage forecast (minimum 1.20)**      | **Sep 30, 2026** | **Dec 31, 2026** | **Mar 31, 2027** |
|-------------------------------------------|------------------|------------------|------------------|
| Neither request                           | 3.23             | 3.37             | 1.57             |
| With the special distribution             | 1.88             | 2.01             | **0.19**         |
| With the router and printer, paid in cash | 2.90             | 2.65             | **0.84**         |
| With both                                 | 1.55             | 1.28             | **below zero**   |

June 30 was 4.80, with CONEXPO in the twelve months. By March 31, 2027 CONEXPO has dropped out, but \$1.6 million of tax distributions is still in, including \$809,500 for the CONEXPO quarter. **Even if you approve nothing, the margin is thin.** We would have \$336,000 to spare. If new sales from September to March come in about 8% below my outlook, it is gone. In the slow case above, coverage is 0.67 and we would need the bank's help without spending anything. That is why I want to talk to the bank now, while our results are strong.

#### 4. Special distribution of \$1,250,000: I recommend no

Paying it would leave us about \$914,000 short on March 31. Missing the test is an immediate default, with no period to fix it. The bank could demand the \$1.8 million we would still owe, close the revolver and add 3 points to the rate, three months before the loan has to be renewed. Helen gave five reasons, and each deserves an answer.

| **Helen's reason**                    | **What I see**                                                                                                                                                                                                                                              |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| We are \$6.7 million ahead in revenue | \$5.9 million of it is CONEXPO. The quarter it made will not be in the March test.                                                                                                                                                                          |
| \$5.0 million in the bank             | Cash is not the obstacle. Even after the distribution we would stay above the bank's minimum, with \$2.4 million in March. Coverage is what fails.                                                                                                          |
| The revolver is untouched             | True, but the test counts a distribution in full wherever the money comes from.                                                                                                                                                                             |
| Coverage is 4.80 against 1.20         | That is right for June 30. The loan's look-back rule would pass too, at 3.48. But the loan also bars a distribution that would lead to a default, and I forecast 0.19 in March.                                                                             |
| We took \$900,000 in October 2023     | That was also the fall after a CONEXPO. By the next March coverage was 0.83 and we were in default. The bank charged \$25,000, raised our rate and barred special distributions until 2025. It will have cost about \$85,000 by next June, plus legal fees. |

**What we could do instead**

1.  **Ask the bank first.** When I open the renewal in September, I will ask for written agreement to leave a special distribution out of the coverage test. If the bank signs, I will bring an amount back to you. Nothing should be paid before that.

2.  **Look again in late April.** A payment after March 31 stays out of the March test. On this outlook the loan would allow about \$336,000 then, and perhaps \$500,000 in total after June 30, if the loan is renewed. Those are ceilings, and I would stay below them. A smaller payment this September would use up the only margin we have.

3.  **Make room for more.** If Corvane pays by March, that adds about \$390,000. Pricing new custom builds at what they really cost adds up to \$320,000 by March.

4.  **Vernon's closing on October 9.** Please do not count on the \$500,000. A personal bridge loan is worth arranging now. The company cannot pay Vernon alone, because distributions have to follow ownership.

Tax distributions continue under the loan's formula. **There will be none in October,** because I expect a loss for July to September. The next is in January, about \$360,000.

#### 5. Router and printer, \$618,400: I recommend no at this time

**The saving is smaller than it looks.** Raul is right that we spent \$128,800 on outside fabrication in the first quarter. But \$97,401 of it was CONEXPO. In a normal year we spend about \$156,000, not \$515,000. With dust collection and power the machine costs \$663,400. If it replaced every outside dollar, it would pay back in four to five years, not 14 months. In practice it would take longer, because we would still buy the material and pay the labor.

**Neither way of paying works.** Cash takes March coverage to 0.84. Trestle's financing is not allowed: our loan caps all equipment debt at \$600,000, and we will still owe \$282,800 on existing notes when the machine arrives. Signing it would be a default. Its payments and service plan, \$171,000 a year, are also more than we spend on outside fabrication. Financing up to the cap and paying the rest in cash gives 1.16, which fails too.

**What we could do instead**

- Let the quote lapse on September 18, and keep buying outside help for the peaks.

- Have Raul log every outside job through March: why it went out, and what it would have cost in our shop. That gives us a real savings figure.

- Ask the bank for a higher equipment limit in the renewal, and look at the purchase again after June 2027. That is well ahead of the next CONEXPO, in March 2029.

- Fix custom estimating first. Those jobs ran \$1.3 million over estimate in the last twelve months, more than eight times our normal outside fabrication bill.

#### 6. What I am asking you to decide on Thursday

- Decline the September 30 special distribution, and take it up again in late April or sooner if the bank agrees in writing.

- Decline the router and printer at this quote, and take it up again after June 2027.

- Authorize me to open renewal talks with Mojave Meridian in September, including both points above.

- Agree that no work starts on Corvane's CES 2027 job until the deposit and the old balance are paid.

**Main assumptions.** Proposals close at last year's overall rate, and we have only one year to judge by. Custom builds keep running over estimate as they have. Overhead stays at its April to July level, plus the October rent increase and audit fees. Nothing is included for shows after March. The figure for after June 30 assumes next spring looks like this one without InfoComm. The workbook behind this report shows each assumption and lets Nicholas change it.
