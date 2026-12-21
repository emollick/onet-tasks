# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAR-26-014\_Redbud\_Committee\_memo.docx

[Open the file](output/CAR-26-014_Redbud_Committee_memo.docx) · Word document, 40 KB

**Hickman Creek Packaging Co. \| Memorandum**

**To:** Capital Committee (Steven Alexander, Chair)

**From:** Karen Black, Director, Treasury & Risk

**Date:** 24 February 2026, for the meeting of 26 February

**Subject:** CAR-26-014, Project Redbud (Line 7): environmental impact on the numbers

#### Recommendation

**Supported with conditions.** Approve Redbud with the wastewater pretreatment unit, at **\$15.63 million** of capital instead of the \$14.2 million requested, and release that capital only when the recyclability certificate is in hand, expected about 9 June. If the certificate fails, the project comes back to this Committee.

Release now: \$85,000 for certification, \$60,000 for permit work, and a refundable \$55,000 deposit that holds the pretreatment price.

With pretreatment, NPV after environmental costs is \$2.0 million, against \$7.3 million in the request. Lose the certificate and it is -\$5.6 million. Keep it, and NPV is still \$1.0 million with every other downside item at its high case.

| **Case**                                  | **NPV, \$M** | **IRR**   | **2036 volume, MM cups** | **EBIT margin 2031** | **EBIT margin 2036\*** |
|-------------------------------------------|--------------|-----------|--------------------------|----------------------|------------------------|
| Sponsor, as submitted                     | 7.3          | 16.8%     | 570                      | 11.1%                | 12.1%                  |
| Environmental base, no pretreatment       | -2.4         | 6.5%      | 400                      | 5.2%                 | 3.7%                   |
| **Environmental base, with pretreatment** | **2.0**      | **11.5%** | **570**                  | **8.1%**             | **8.1%**               |
| Environmental downside, with pretreatment | -6.4         | 2.1%      | 480                      | 2.2%                 | 2.5%                   |

\* 2036 carries the closure cost. Without it the margins are 5.5%, 9.3% and 4.0% for the three environmental cases.

#### Conditions

[TABLE]

#### Which way to run the wastewater: pretreatment from day one

The sewer permit caps BOD (the organic load in the wastewater) at 2,850 lb on any day, and the plant already reaches 980 lb. Untreated, Line 7 hits the cap at about 400 MM cups a year. The volume given up costs \$5.1 million of NPV. The pretreatment unit costs \$1.8 million of NPV to buy and run, and it cuts the sewer surcharge as well. Even if every day ran like the cleanest pilot run, going without would be worth \$1.1 million, still less than \$2.0 million. The city is not offering a higher limit, and adding the unit later would mean taking the line down.

#### What it does to growth and profit

With pretreatment the growth plan holds: 570 MM Line 7 cups in 2036, of which about 370 MM are new to the company after the PE cups they replace. Profit does not hold. Total EBIT through 2036 falls from \$34.4 million to \$23.7 million. Without pretreatment, growth stops in 2029 at about 400 MM cups and total EBIT is \$10.5 million.

#### From the request to our base case

| **NPV after tax, with pretreatment**       | **\$000** | **Where it comes from**                                                      |
|--------------------------------------------|-----------|------------------------------------------------------------------------------|
| Sponsor NPV                                | 7,267     | Model v3                                                                     |
| Placeholder EPR savings taken out          | -1,208    | \$300,000 a year, marked in v3 as a guess to be replaced                     |
| Pretreatment capital                       | -1,046    | Barren Fork quote, \$1.10 million, plus \$140,000 for slab, power and tie-in |
| Pretreatment running cost                  | -757      | Barren Fork, \$8.30 per 1,000 gallons; half an operator                      |
| Expected cost of four possible events      | -458      | EHS likelihoods and costs, policy formula. Withdrawal is the largest         |
| EPR fees, net of PE cups replaced          | -451      | Product Stewardship rates, stock cups only, seven states                     |
| Sewer strength surcharge                   | -359      | Pilot runs and city rates                                                    |
| Permits, stack test, sampling, lot testing | -236      | EHS review                                                                   |
| Certification, audit and retest            | -213      | EHS review                                                                   |
| Solid waste                                | -210      | Pilot runs, \$92 a ton                                                       |
| Closure in 2036                            | -163      | EHS review                                                                   |
| Tote farm containment                      | -160      | EHS review                                                                   |
| **Environmental base NPV**                 | **2,006** |                                                                              |

The table ties to the Bridge tab of the workbook, where every input carries its source. Sales volume, price and production costs are as John submitted them. Every environmental item is at its planning or expected figure, not its high case. Gas, power and the water volume charge are already in his production cost, so we did not count them again. EPR turns from a saving into a cost because, although the fee per cup is lower, Line 7 sells 100 cups for every 35 PE cups it replaces.

#### What could turn it negative

The certificate. Tamarack and Nook & Barrel (90 MM cups a year from 2030) will not buy without it, and the distributors would pay \$1.50 less per 1,000 cups. That is worth \$7.6 million of the \$8.4 million between base and downside. Events at high cost take \$0.7 million; high EPR rates and sewer escalation take \$0.2 million together. EHS rates the certificate likely but not certain.

#### Also in front of the Committee

**The cushion is thin.** Even with the certificate, base NPV reaches zero if capital overruns by 15%, or volume runs 8% below plan every year, or price is 88 cents per 1,000 cups lower (1.4%). **Carbon**, at \$45 a ton, has a present value of \$1.3 million with pretreatment. It is not a cash cost and is not in the base; counting it would leave \$0.7 million.

## CAR-26-014\_Redbud\_environmental\_model.xlsx

[Open the file](output/CAR-26-014_Redbud_environmental_model.xlsx) · Excel workbook, 146 KB

**Sheet: Summary**

| CAR-26-014, Project Redbud (Line 7): environmental impact on the numbers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Hickman Creek Packaging Co., Treasury &amp; Risk. Built on the v3 model (C. Okafor, 30 Jan 2026) to FIN-POL-112 Rev 2. Ticket RSK-0417. For the Capital Committee, 26 Feb 2026. |   |   |   |   |   |   |   |   |   |   |
| Risk position | Supported with conditions |   | Test in FIN-POL-112, 5: base NPV above zero, downside NPV below zero |   |   |   |   |   |   |   |
| Option the numbers support | B: pretreatment |   |   |   |   |   |   |   |   |   |
| Policy cases | NPV, \$ | IRR | 2036 volume, MM cups | EBIT margin 2031 | EBIT margin 2036 | 2036 margin before closure | Line 7 revenue 2036, \$ | EBIT total 2026-36, \$ | Capital, \$ | Tab |
| Sponsor, as submitted | 7,266,615.88 | 0.1681 | 570 | 0.1109 | 0.121 | 0.121 | 43,218,228.17 | 34,367,669.87 | 14200000 | Pro Forma |
| Environmental base, A: no pretreatment | -2,397,854.24 | 0.0654 | 399.754 | 0.0524 | 0.0369 | 0.0546 | 30,309,909.93 | 10,516,457.89 | 14390000 | A Base |
| Environmental base, B: pretreatment | 2,006,285.47 | 0.1147 | 570 | 0.0815 | 0.081 | 0.0934 | 43,218,228.17 | 23,736,054.10 | 15630000 | B Base |
| Environmental downside, B | -6,433,681.60 | 0.0209 | 480 | 0.0219 | 0.0246 | 0.0397 | 35,516,621.42 | 3,619,165.27 | 15630000 | B Downside |
| Carbon, beside the base case | Base NPV, \$ | PV of carbon, \$ | Base NPV less carbon, \$ | 2036 emissions, t CO2e |   |   |   |   |   |   |
| Option A | -2,397,854.24 | -1,060,888.55 | -3,458,742.80 | 3708.51 |   |   |   |   |   |   |
| Option B | 2,006,285.47 | -1,324,842.46 | 681443 | 5287.89 |   |   |   |   |   |   |
| Reference runs (not policy cases) | NPV, \$ | IRR | 2036 volume, MM cups | EBIT margin 2031 | EBIT margin 2036 | 2036 margin before closure | Line 7 revenue 2036, \$ | EBIT total 2026-36, \$ | Capital, \$ | Tab |
| B, certificate lost, rest as base | -5,560,804.07 | 0.0318 | 480 | 0.0285 | 0.0317 | 0.0468 | 35,516,621.42 | 5,564,831.57 | 15630000 | Ref B cert lost |
| B, certificate held, rest at downside | 991947 | 0.1048 | 570 | 0.0751 | 0.0739 | 0.0863 | 43,218,228.17 | 21,448,402.33 | 15630000 | Ref B cert held |
| A, downside | -7,029,872.20 | 0.0018 | 399.754 | 0.0182 | -0.0024 | 0.0157 | 29,578,963.55 | 266384 | 14390000 | Ref A downside |
| A, as if every day were the cleanest pilot run | 1,078,834.86 | 0.1069 | 496.293 | 0.0772 | 0.0646 | 0.0789 | 37,629,644.49 | 19,529,047.55 | 14390000 | Ref A cleanest |
| Growth | Sponsor | A base | B base | B downside |   | Basis |   |   |   |   |
| Line 7 cups in 2036, MM | 570 | 399.754 | 570 | 480 |   |   |   |   |   |   |
| Less PE cups displaced, MM | -199.5 | -139.914 | -199.5 | -199.5 |   | 35% of Line 7 volume (v3); held at plan in the downside |   |   |   |   |
| New cups for the company, MM | 370.5 | 259.84 | 370.5 | 280.5 |   |   |   |   |   |   |
| As a share of 2025 PE hot cup shipments | 0.2165 | 0.1518 | 0.2165 | 0.1639 |   | 1,711 MM cups shipped in 2025, stock and custom print |   |   |   |   |
| How thin is Base B? What takes its NPV to zero, one at a time | Amount |   | How it is worked out |   |   |   |   |   |   |   |
| Capital overrun, \$ | 2,378,964.57 |   | NPV / after-tax cost of one more dollar of 2026 capital |   |   |   |   |   |   |   |
| as a share of total capital | 0.1522 |   |   |   |   |   |   |   |   |   |
| Price cut, every year, \$ per 1,000 cups (2026 dollars) | 0.8753 |   | NPV / value of one dollar of price. The certificate is worth 1.50 on this scale before the lost chains |   |   |   |   |   |   |   |
| Volume shortfall, every year, % of plan | 0.0835 |   | NPV / value of every line that follows volume |   |   |   |   |   |   |   |
| All checks | All pass |   | See Checks tab |   |   |   |   |   |   |   |
| Tab | What is on it |   |   |   |   |   |   |   |   |   |
| Bridge | Sponsor NPV to base NPV, item by item, after tax. Base to downside |   |   |   |   |   |   |   |   |   |
| A Base, B Base, B Downside | The policy cases, laid out like the v3 Pro Forma. Source for each row in column N |   |   |   |   |   |   |   |   |   |
| Ref tabs | Four tests of the answer. Same layout, different switches |   |   |   |   |   |   |   |   |   |
| Conditions | Conditions, owners, dates |   |   |   |   |   |   |   |   |   |
| Assumptions | Judgments made where the sources left room |   |   |   |   |   |   |   |   |   |
| Limits, EPR, Events, Carbon | Workings |   |   |   |   |   |   |   |   |   |
| Env Inputs, Cert sales | Every environmental number, with document and section. Event likelihoods and costs are on Events |   |   |   |   |   |   |   |   |   |
| Pilot data, Shipments, EPR rates | Source files as received |   |   |   |   |   |   |   |   |   |
| CAR Summary, Inputs, Pro Forma, Capital, Notes | The v3 model, untouched. Change an input there and every case moves |   |   |   |   |   |   |   |   |   |
| Checks | Bridges close, limits hold, v3 unchanged |   |   |   |   |   |   |   |   |   |

**Sheet: Bridge**

| How each environmental item moves NPV, after tax (\$) |   |   |   |   |
|---|---|---|---|---|
| Required by FIN-POL-112, 4 for the recommended option (B). Option A is beside it so the two can be compared. Each figure is the present value of the row on the case tab, less tax. |   |   |   |   |
| Item | Option A | Option B | Why | Source |
| Sponsor NPV, as submitted | 7,266,615.88 | 7,266,615.88 |   | v3 Pro Forma, C29 |
| Placeholder EPR savings taken out | -1,208,054.94 | -1,208,054.94 | \$300,000 a year was a guess. Note 6 in v3 says take it out | v3 Inputs, B17 |
| EPR: fees on Line 7 cups | -1,053,861.79 | -1,339,518.02 | We pay on stock cups in seven states | EPR tab |
| EPR: fees saved on displaced PE cups | 699206 | 888580 | Credit for PE cups we stop selling. 35 for every 100 Line 7 cups | EPR tab |
| Volume held back by the BOD permit | -5,074,409.95 | 0 | A stops at about 400 MM cups from 2029. B runs the full plan | Limits tab |
| Pretreatment capital, after depreciation tax relief | 0 | -1,045,746.55 | \$1.24 million installed | Barren Fork; ER-26-03, 1 |
| Pretreatment running cost | 0 | -756952 | \$8.30 per 1,000 gallons plus half an operator | Barren Fork; ER-26-03, 1 |
| Sewer strength surcharge | -1,571,435.34 | -358789 | B removes most of the strength before the sewer | ER-26-03, 1 |
| Events, expected cost | -515809 | -457896 | Four events. Split on the Events tab | ER-26-03, 7 |
| Certification, audit and retest | -212558 | -212558 | \$85,000 in 2026, then \$28,000 a year | ER-26-03, 5 |
| Permits, stack test, sampling and lot testing | -236300 | -236300 | \$60,000 in 2026, then \$36,000 a year | ER-26-03, 5 |
| Solid waste to landfill | -168196 | -210044 | About 1,900 lb per MM cups at \$92 a ton | Pilot data; ER-26-03, 2 |
| Closure in 2036 | -162816 | -162816 | \$420,000 in 2026 dollars | ER-26-03, 5 |
| Tote farm containment, after depreciation tax relief | -160235 | -160235 | \$190,000 | ER-26-03, 5 |
| Environmental base NPV | -2,397,854.24 | 2,006,285.47 |   |   |
| NPV on the case tab | -2,397,854.24 | 2,006,285.47 |   |   |
| Difference (should be zero) | 0 | 0 |   |   |
| From base to downside, Option B |   |   |   |   |
| Item |   | Option B | Why | Source |
| Environmental base NPV |   | 2,006,285.47 |   |   |
| Certificate lost: two chains and \$1.50 per 1,000 |   | -7,567,089.54 | 90 MM cups a year gone by 2030, price cut on the rest, less avoided cost | Ref B cert lost |
| Events at the high cost |   | -653594 | High cost in place of the mean | Events tab |
| EPR at 1.6x |   | -143726 | Both cup types, so the PE credit rises too | EPR tab |
| Sewer surcharge at 9% a year |   | -75557.2 | Small, because pretreatment removes most of the strength | ER-26-03, 1 |
| Environmental downside NPV |   | -6,433,681.60 |   |   |
| Difference from the case tab (should be zero) |   | 0 |   |   |
| Chart data (Option B, \$ million) |   |   |   |   |
| Item | Hidden base | Total | Adds | Takes away |
| Sponsor NPV, as submitted | 0 | 7.2666 | 0 | 0 |
| Placeholder EPR savings taken out | 6.0586 | 0 | 0 | 1.2081 |
| EPR: fees on Line 7 cups | 4.719 | 0 | 0 | 1.3395 |
| EPR: fees saved on displaced PE cups | 4.719 | 0 | 0.8886 | 0 |
| Volume held back by the BOD permit | 5.6076 | 0 | 0 | 0 |
| Pretreatment capital, after depreciation tax relief | 4.5619 | 0 | 0 | 1.0457 |
| Pretreatment running cost | 3.8049 | 0 | 0 | 0.757 |
| Sewer strength surcharge | 3.4461 | 0 | 0 | 0.3588 |
| Events, expected cost | 2.9882 | 0 | 0 | 0.4579 |
| Certification, audit and retest | 2.7757 | 0 | 0 | 0.2126 |
| Permits, stack test, sampling and lot testing | 2.5394 | 0 | 0 | 0.2363 |
| Solid waste to landfill | 2.3293 | 0 | 0 | 0.21 |
| Closure in 2036 | 2.1665 | 0 | 0 | 0.1628 |
| Tote farm containment, after depreciation tax relief | 2.0063 | 0 | 0 | 0.1602 |
| Environmental base NPV | 0 | 2.0063 | 0 | 0 |

(1 chart on this sheet)

**Sheet: A Base**

| Environmental base, Option A: no pretreatment |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIN-POL-112, 3. Washdown to sewer as is; volume held to what the BOD permit allows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | A |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | Planning |   | 0.05 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | Planning |   | 1 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | Mean |   | 97083.3 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Held |   | 0 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 399.754 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 722.296 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 | 1.3401 | 1.4071 | 1.4775 | 1.5513 | 1.6289 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 305 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11419920 | 19,737,428.40 | 26,386,600.60 | 26,914,332.61 | 27,452,619.27 | 28,001,671.65 | 28,561,705.08 | 29,132,939.19 | 29,715,597.97 | 30,309,909.93 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -15,041,062.80 | -20,108,116.86 | -20,510,279.19 | -20,920,484.78 | -21,338,894.47 | -21,765,672.36 | -22,200,985.81 | -22,645,005.53 | -23,097,905.64 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,321,451.14 | -1,347,880.16 | -1,374,837.77 | -1,402,334.52 | -1,430,381.21 | -1,458,988.84 | -1,488,168.61 | -1,517,931.98 | v3 |
| Commercial EBITDA | \$ |   | 666366 | 2,199,327.57 | 3,418,281.01 | 3,486,646.63 | 3,556,379.56 | 3,627,507.15 | 3,700,057.29 | 3,774,058.44 | 3,849,539.61 | 3,926,530.40 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -136514 | -242881 | -334253 | -350966 | -368514 | -386940 | -406287 | -426601 | -447931 | -470328 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -28259.4 | -37964.7 | -38913.8 | -39886.7 | -40883.8 | -41905.9 | -42953.6 | -44027.4 | -45128.1 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -69380.1 | -132596 | -209928 | -252349 | -263772 | -275040 | -287263 | -300298 | -313220 | -326780 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 46410.9 | 88365.4 | 139134 | 167289 | 174837 | 182418 | 190491 | 198825 | 207687 | 216774 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -99510.4 | -101998 | -104548 | -107162 | -109841 | -112587 | -115402 | -118287 | -121244 | -124275 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -340864 | -484609 | -616481 | -652746 | -679586 | -707254 | -736443 | -767293 | -798663 | -1,369,297.61 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | 325502 | 1,714,718.68 | 2,801,799.92 | 2,833,900.98 | 2,876,793.07 | 2,920,253.58 | 2,963,614.35 | 3,006,765.92 | 3,050,876.99 | 2,557,232.79 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,113,498.40 | 275719 | 1,362,799.92 | 1,394,900.98 | 1,437,793.07 | 1,481,253.58 | 1,524,614.35 | 1,567,765.92 | 1,611,876.99 | 1,118,232.79 |   |
| EBIT margin | % |   | -0.0975 | 0.014 | 0.0516 | 0.0518 | 0.0524 | 0.0529 | 0.0534 | 0.0538 | 0.0542 | 0.0369 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 277818 | -68791.8 | -340019 | -348028 | -358729 | -369573 | -380391 | -391158 | -402163 | -278999 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -835681 | 206927 | 1,022,781.34 | 1,046,873.19 | 1,079,063.70 | 1,111,680.81 | 1,144,223.07 | 1,176,608.33 | 1,209,713.68 | 839234 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 |   |
| Change in working capital | \$ |   | -1141992 | -831751 | -664917 | -52773.2 | -53828.7 | -54905.2 | -56003.3 | -57123.4 | -58265.9 | -59431.2 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3,030,990.99 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | 0 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -14,498,822.50 | -538673 | 814176 | 1,796,864.12 | 2,433,099.99 | 2,464,235.04 | 2,495,775.57 | 2,527,219.73 | 2,558,484.92 | 2,590,447.80 | 5,249,793.50 |   |
| Present value | \$ | -14,498,822.50 | -491938 | 679032 | 1,368,588.48 | 1,692,401.80 | 1,565,350.27 | 1,447,840.81 | 1,338,887.75 | 1,237,855.38 | 1,144,584.27 | 2,118,366.16 |   |
| Cumulative cash flow | \$ | -14,498,822.50 | -15,037,495.05 | -14,223,319.02 | -12,426,454.90 | -9,993,354.91 | -7,529,119.87 | -5,033,344.30 | -2,506,124.57 | 52360.3 | 2,642,808.14 | 7,892,601.65 |   |
| NPV | \$ | -2,397,854.24 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: B Base**

| Environmental base, Option B: pretreatment from day one (recommended option) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIN-POL-112, 3. Equalization and dissolved air flotation ahead of the sewer. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | B |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | Planning |   | 0.05 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | Planning |   | 1 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | Mean |   | 86183.3 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Held |   | 0 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 600 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 131.052 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 | 1.3401 | 1.4071 | 1.4775 | 1.5513 | 1.6289 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 150.5 | 169.75 | 180.25 | 187.25 | 192.5 | 196 | 197.75 | 199.5 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11419920 | 19,737,428.40 | 28,383,069.17 | 32,653,730.97 | 35,367,020.37 | 37,475,306.83 | 39,296,536.69 | 40,811,239.56 | 41,999,138.14 | 43,218,228.17 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -15,041,062.80 | -21,629,541.46 | -24,884,032.93 | -26,951,716.49 | -28,558,352.79 | -29,946,235.36 | -31,100,526.61 | -32,005,774.08 | -32,934,791.24 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,421,435.06 | -1,635,311.45 | -1,771,194.03 | -1,876,777.83 | -1,967,985.72 | -2,043,842.62 | -2,103,333.04 | -2,164,385.54 | v3 |
| Commercial EBITDA | \$ |   | 666366 | 2,199,327.57 | 3,793,341.06 | 4,564,859.97 | 5,043,192.69 | 5,407,240.70 | 5,716,721.40 | 5,967,964.22 | 6,157,146.79 | 6,351,509.48 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -24768.8 | -44067.8 | -65234.8 | -77257.7 | -86138.4 | -93957.7 | -101422 | -108429 | -114867 | -121678 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -28259.4 | -40837.2 | -47212.1 | -51385.7 | -54715.8 | -57656.2 | -60172.1 | -62227 | -64347.2 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | -39704.4 | -68958.8 | -99651.2 | -115207 | -125392 | -133518 | -140693 | -146832 | -151847 | -157020 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | -47150 | -48328.8 | -49537 | -50775.4 | -52044.8 | -53345.9 | -54679.5 | -56046.5 | -57447.7 | -58883.9 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -69380.1 | -132596 | -225812 | -306161 | -339815 | -368093 | -395230 | -420676 | -442696 | -465949 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 46410.9 | 88365.4 | 149661 | 202963 | 225242 | 244134 | 262086 | 278526 | 293538 | 309094 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -88337.9 | -90546.4 | -92810 | -95130.3 | -97508.5 | -99946.2 | -102445 | -105006 | -107631 | -110322 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -304801 | -391631 | -493142 | -559426 | -599453 | -633663 | -666115 | -696614 | -723104 | -1,288,666.82 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | 361565 | 1,807,696.13 | 3,300,199.44 | 4,005,434.41 | 4,443,739.54 | 4,773,577.78 | 5,050,605.98 | 5,271,350.49 | 5,434,042.85 | 5,062,842.65 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,201,435.17 | 244696 | 1,737,199.44 | 2,442,434.41 | 2,880,739.54 | 3,210,577.78 | 3,487,605.98 | 3,708,350.49 | 3,871,042.85 | 3,499,842.65 |   |
| EBIT margin | % |   | -0.1052 | 0.0124 | 0.0612 | 0.0748 | 0.0815 | 0.0857 | 0.0888 | 0.0909 | 0.0922 | 0.081 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 299758 | -61051.7 | -433431 | -609387 | -718745 | -801039 | -870158 | -925233 | -965825 | -873211 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -901677 | 183644 | 1,303,768.18 | 1,833,047.03 | 2,161,995.03 | 2,409,538.62 | 2,617,448.29 | 2,783,117.04 | 2,905,217.66 | 2,626,631.91 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 |   |
| Change in working capital | \$ |   | -1141992 | -831751 | -864564 | -427066 | -271329 | -210829 | -182123 | -151470 | -118790 | -121909 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,321,822.82 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | -1240000 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -15,738,822.50 | -480669 | 914894 | 2,002,204.10 | 2,968,980.85 | 3,453,666.09 | 3,761,709.98 | 3,998,325.30 | 4,194,646.76 | 4,349,427.80 | 8,389,545.72 |   |
| Present value | \$ | -15,738,822.50 | -438967 | 763031 | 1,524,986.46 | 2,065,146.75 | 2,193,864.24 | 2,182,230.36 | 2,118,260.12 | 2,029,469.08 | 1,921,786.13 | 3,385,300.72 |   |
| Cumulative cash flow | \$ | -15,738,822.50 | -16,219,491.59 | -15,304,597.99 | -13,302,393.89 | -10,333,413.04 | -6,879,746.96 | -3,118,036.98 | 880288 | 5,074,935.08 | 9,424,362.88 | 17,813,908.60 |   |
| NPV | \$ | 2,006,285.47 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: B Downside**

| Environmental downside, Option B |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIN-POL-112, 3. All together: 9% sewer escalation, 1.6x EPR, events at high cost, and the sales and price tied to the certificate lost. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | B |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | High |   | 0.09 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | High |   | 1.6 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | High |   | 209200 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Lost |   | 1 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 600 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 131.052 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.09 | 1.1881 | 1.295 | 1.4116 | 1.5386 | 1.6771 | 1.828 | 1.9926 | 2.1719 | 2.3674 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | -35 | -70 | -90 | -90 | -90 | -90 | -90 | -90 | -90 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 270 | 360 | 395 | 425 | 445 | 460 | 470 | 475 | 480 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 150.5 | 169.75 | 180.25 | 187.25 | 192.5 | 196 | 197.75 | 199.5 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11144520 | 17,051,115.60 | 23,189,517.22 | 25,952,934.68 | 28,482,524.52 | 30,419,336.19 | 32,073,601.21 | 33,426,270.48 | 34,457,506.48 | 35,516,621.42 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -13,315,039.20 | -18,108,453.31 | -20,266,377.33 | -22,241,707.78 | -23,754,143.91 | -25,045,942.30 | -26,102,227.69 | -26,907,509.18 | -27,734,561.04 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,421,435.06 | -1,635,311.45 | -1,771,194.03 | -1,876,777.83 | -1,967,985.72 | -2,043,842.62 | -2,103,333.04 | -2,164,385.54 | v3 |
| Commercial EBITDA | \$ |   | 390966 | 1,239,038.37 | 2,120,877.25 | 2,481,719.27 | 2,868,705.55 | 3,155,478.94 | 3,394,078.98 | 3,581,294.06 | 3,713,780.03 | 3,850,132.93 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -25712.4 | -42039.7 | -61097.7 | -73071.2 | -85696.8 | -97805.2 | -110201 | -122731 | -135200 | -148919 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -25016.6 | -34189.3 | -38451.1 | -42405.7 | -45511.3 | -48221.5 | -50501.6 | -52314.8 | -54187.1 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | -39704.4 | -61045.5 | -83428.9 | -93828.5 | -103479 | -111057 | -117670 | -123234 | -127659 | -132228 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | -47150 | -48328.8 | -49537 | -50775.4 | -52044.8 | -53345.9 | -54679.5 | -56046.5 | -57447.7 | -58883.9 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -111008 | -187808 | -302482 | -398957 | -448688 | -489873 | -528890 | -564908 | -595484 | -627805 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 74257.5 | 141385 | 239458 | 324740 | 360387 | 390614 | 419338 | 445642 | 469662 | 494550 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -214430 | -219791 | -225286 | -230918 | -236691 | -242608 | -248673 | -254890 | -261262 | -267794 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -445618 | -509884 | -585484 | -631904 | -681028 | -723806 | -765074 | -804647 | -839633 | -1,414,826.39 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | -54652.3 | 729154 | 1,535,393.20 | 1,849,814.80 | 2,187,677.15 | 2,431,672.47 | 2,629,004.88 | 2,776,647.18 | 2,874,147.24 | 2,435,306.54 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,617,652.30 | -833846 | -27606.8 | 286815 | 624677 | 868672 | 1,066,004.88 | 1,213,647.18 | 1,311,147.24 | 872307 |   |
| EBIT margin | % |   | -0.1452 | -0.0489 | -0.0012 | 0.0111 | 0.0219 | 0.0286 | 0.0332 | 0.0363 | 0.0381 | 0.0246 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 403604 | 208045 | 6887.9 | -71560.3 | -155857 | -216734 | -265968 | -302805 | -327131 | -217640 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -1,214,048.05 | -625801 | -20718.9 | 215255 | 468820 | 651939 | 800037 | 910842 | 984016 | 654666 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 |   |
| Change in working capital | \$ |   | -1114452 | -590660 | -613840 | -276342 | -252959 | -193681 | -165427 | -135267 | -103124 | -105911 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3,551,662.14 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | -1240000 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -15,738,822.50 | -765500 | 346539 | 928441 | 1,501,912.76 | 1,778,861.22 | 2,021,257.52 | 2,197,610.16 | 2,338,575.28 | 2,443,892.40 | 5,663,416.71 |   |
| Present value | \$ | -15,738,822.50 | -699087 | 289017 | 707151 | 1,044,691.91 | 1,129,981.86 | 1,172,565.02 | 1,164,264.94 | 1,131,457.91 | 1,079,829.05 | 2,285,268.99 |   |
| Cumulative cash flow | \$ | -15,738,822.50 | -16,504,322.55 | -16,157,783.44 | -15,229,342.51 | -13,727,429.75 | -11,948,568.53 | -9,927,311.01 | -7,729,700.85 | -5,391,125.57 | -2,947,233.17 | 2,716,183.54 |   |
| NPV | \$ | -6,433,681.60 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Conditions**

| Conditions, owners and dates |   |   |   |   |   |
|---|---|---|---|---|---|
| FIN-POL-112, 5: "Supported with conditions" must state the conditions, who owns each one and by when. Owners and dates are proposed by Treasury &amp; Risk for the Committee to confirm. |   |   |   |   |   |
| No. | Condition | Owner | By | What it protects | NPV at stake, Option B (\$) |
| 1 | No Line 7 orders before the certificate. Send the R7-16 cups to the lab now. If the certificate fails, the project comes back to the Committee. | Sara King (lab); John Ward (orders) | Samples at the lab 3 Mar 2026, 24 Mar at the latest. Result about 9 Jun | The two chains and the \$1.50 price | -7,567,089.54 |
| 2 | Once certified, both chains turn their letters of intent into purchase commitments. | Latoya Sullivan | Tamarack by 30 Jun 2026 | The chains' 90 MM cups a year. Part of the figure above |   |
| 3 | Pretreatment goes in from day one, with the bay 4 floor work. Letter of intent and 5% refundable deposit to Barren Fork now; firm order on the certificate. | Kai Harper (Barren Fork); John Ward (bay 4) | Letter by 31 Mar 2026. Order by 30 Jun | The 170 MM cups a year the permit would otherwise hold back. Figure is A Base less B Base | -4,404,139.71 |
| 4 | Confirm that equipment lead times and the permit revisions still allow a January 2027 start if orders wait for the certificate. If they do not, the start moves and the gate stays. | John Ward (equipment); Kai Harper (permits) | 13 Mar 2026 | Start-up date. Figure is the rough cost of every cash flow moving one year | -174061 |
| 5 | Supplier gives a clean-tote record with every dispersion lot, and we test each lot for fluorine before it runs. Pilot run R7-10 read 71 ppm against a 100 ppm customer limit. | Sara King | Before the first production lot, Dec 2026 | Product withdrawal. Figure is the expected cost already in the base | -286905 |
| Dates and money behind the conditions |   |   |   |   |   |
|   | Step | Date or \$ | Basis |   |   |
|   | Committee meets | 2026-02-26 | Ticket RSK-0417 |   |   |
|   | Samples reach the lab (assumed) | 2026-03-03 | Three working days after the meeting. Cups are in the warehouse (ER-26-03, 6) |   |   |
|   | Certificate result | 2026-06-09 | About 14 weeks from receipt (ER-26-03, 6) |   |   |
|   | Tamarack wants an answer | 2026-06-30 | End of June (L. Sullivan, 12 Feb) |   |   |
|   | Latest the lab can have samples and still meet it | 2026-03-24 | 14 weeks before |   |   |
|   | Barren Fork price lapses without a letter of intent | 2026-03-31 | BF-25-1187, terms |   |   |
|   | Barren Fork price lapses with one | 2026-06-30 | BF-25-1187, terms |   |   |
|   | Pretreatment installed if ordered the day after the certificate | 2026-12-09 | 26 weeks from order (BF-25-1187) |   |   |
|   | Pretreatment installed if ordered on the last day | 2026-12-29 | 26 weeks from order. No slack before January start-up |   |   |
|   | Refundable deposit, 5% of the Barren Fork price | 55000 | BF-25-1187, terms |   |   |
|   | Released before the certificate: certification and permit work | 145000 | ER-26-03, 5. Permit work starts now so it does not hold up January. Already in the numbers |   |   |

**Sheet: Assumptions**

| Judgments we made where the sources left room |   |   |   |
|---|---|---|---|
| Everything else follows the policy or the source as written. Commercial assumptions in v3 (volume, price, cost, 35% displacement, tax, discount rate) are unchanged. |   |   |   |
| No. | Judgment | Why | Which way it leans |
| 1 | Pilot rates are total pounds over total cups for the 14 valid runs. R7-01 and R7-08 are out. | EHS says to use valid runs. Weighting by run size is the closest to a steady line. | Neutral. A plain average of the 14 runs gives BOD within 0.5% |
| 2 | R7-10 (71 ppm TOF) stays in. | It is marked valid and is under the 100 ppm limit. | Slightly favorable: it is one of the two cleanest runs on BOD |
| 3 | The surcharge is worked on the Line 7 washdown as its own stream, above 300 mg/L. | We have no strength figure for the rest of the plant. The line is the change. | Conservative if the rest of the plant discharges below normal strength |
| 4 | The permit test uses the 2025 highest day plus a Line 7 peak day. | EHS gives both figures and the cap applies to any day. | As the permit reads |
| 5 | In Option A the cap is spread over all customers and displaced PE stays at 35% of actual volume. | v3 note 3. | Neutral |
| 6 | EPR counts stock cups as a share of all 2025 shipments, applied to Line 7 and to the PE cups it replaces. | Leticia Hayes: we pay on stock only, use the 2025 mix for both. The two new chains may be custom print, which would lower our fee. | Slightly conservative |
| 7 | The only environmental credit for displaced PE cups is the EPR fee. | v3 note 4: PE board is bought in coated, so there is no washdown to save. Trim is unchanged (ER-26-03, 2). | As sourced |
| 8 | Events run from 2027 and are independent of each other and of volume. | Likelihoods are per year of operation. | Neutral |
| 9 | In the downside the \$1.50 is in 2026 dollars and moves with price. The audit cost and fixed cost stay. Costs that follow volume fall with it. | L. Sullivan: from the first year, and it moves with the price. | Audit cost kept in is slightly conservative |
| 10 | No sales tax on the pretreatment unit and no contingency on its price. | The quote assumes the exemption certificate, and the price is firm. The v3 contingency of \$730,000 is untouched and sized without this unit. | Favorable |
| 11 | Adding pretreatment later is not modeled. | ER-26-03: it means taking the line down and has not been priced. | Not scored |
| 12 | Carbon leaves out power for the pretreatment unit. | The quote gives no kWh. | Favorable, small |

**Sheet: Ref B cert lost**

| Reference: Option B, certificate lost, everything else as base |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not a policy case. Isolates the certificate. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | B |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | Planning |   | 0.05 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | Planning |   | 1 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | Mean |   | 86183.3 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Lost |   | 1 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 600 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 131.052 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 | 1.3401 | 1.4071 | 1.4775 | 1.5513 | 1.6289 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | -35 | -70 | -90 | -90 | -90 | -90 | -90 | -90 | -90 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 270 | 360 | 395 | 425 | 445 | 460 | 470 | 475 | 480 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 150.5 | 169.75 | 180.25 | 187.25 | 192.5 | 196 | 197.75 | 199.5 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11144520 | 17,051,115.60 | 23,189,517.22 | 25,952,934.68 | 28,482,524.52 | 30,419,336.19 | 32,073,601.21 | 33,426,270.48 | 34,457,506.48 | 35,516,621.42 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -13,315,039.20 | -18,108,453.31 | -20,266,377.33 | -22,241,707.78 | -23,754,143.91 | -25,045,942.30 | -26,102,227.69 | -26,907,509.18 | -27,734,561.04 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,421,435.06 | -1,635,311.45 | -1,771,194.03 | -1,876,777.83 | -1,967,985.72 | -2,043,842.62 | -2,103,333.04 | -2,164,385.54 | v3 |
| Commercial EBITDA | \$ |   | 390966 | 1,239,038.37 | 2,120,877.25 | 2,481,719.27 | 2,868,705.55 | 3,155,478.94 | 3,394,078.98 | 3,581,294.06 | 3,713,780.03 | 3,850,132.93 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -24768.8 | -39010.8 | -54615.2 | -62921.2 | -71085.1 | -78151.8 | -84825.4 | -91002.9 | -96569.6 | -102465 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -25016.6 | -34189.3 | -38451.1 | -42405.7 | -45511.3 | -48221.5 | -50501.6 | -52314.8 | -54187.1 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | -39704.4 | -61045.5 | -83428.9 | -93828.5 | -103479 | -111057 | -117670 | -123234 | -127659 | -132228 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | -47150 | -48328.8 | -49537 | -50775.4 | -52044.8 | -53345.9 | -54679.5 | -56046.5 | -57447.7 | -58883.9 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -69380.1 | -117380 | -189052 | -249348 | -280430 | -306171 | -330556 | -353067 | -372178 | -392378 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 46410.9 | 88365.4 | 149661 | 202963 | 225242 | 244134 | 262086 | 278526 | 293538 | 309094 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -88337.9 | -90546.4 | -92810 | -95130.3 | -97508.5 | -99946.2 | -102445 | -105006 | -107631 | -110322 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -304801 | -360202 | -422892 | -458136 | -494121 | -524269 | -552388 | -578310 | -600188 | -1,160,930.94 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | 86164.8 | 878836 | 1,697,985.48 | 2,023,583.34 | 2,374,584.08 | 2,631,209.63 | 2,841,691.01 | 3,002,983.62 | 3,113,591.62 | 2,689,201.99 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,476,835.17 | -684164 | 134985 | 460583 | 811584 | 1,068,209.63 | 1,278,691.01 | 1,439,983.62 | 1,550,591.62 | 1,126,201.99 |   |
| EBIT margin | % |   | -0.1325 | -0.0401 | 0.0058 | 0.0177 | 0.0285 | 0.0351 | 0.0399 | 0.0431 | 0.045 | 0.0317 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 368470 | 170699 | -33678.9 | -114916 | -202490 | -266518 | -319033 | -359276 | -386873 | -280987 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -1,108,364.79 | -513465 | 101307 | 345668 | 609094 | 801691 | 959658 | 1,080,707.70 | 1,163,719.01 | 845215 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 |   |
| Change in working capital | \$ |   | -1114452 | -590660 | -613840 | -276342 | -252959 | -193681 | -165427 | -135267 | -103124 | -105911 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3,551,662.14 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | -1240000 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -15,738,822.50 | -659817 | 458875 | 1,050,466.44 | 1,632,326.05 | 1,919,134.87 | 2,171,010.16 | 2,357,231.10 | 2,508,440.78 | 2,623,595.41 | 5,853,965.24 |   |
| Present value | \$ | -15,738,822.50 | -602572 | 382707 | 800092 | 1,135,404.04 | 1,219,087.56 | 1,259,439.01 | 1,248,830.02 | 1,213,642.84 | 1,159,230.48 | 2,362,158.02 |   |
| Cumulative cash flow | \$ | -15,738,822.50 | -16,398,639.29 | -15,939,763.95 | -14,889,297.51 | -13,256,971.46 | -11,337,836.60 | -9,166,826.44 | -6,809,595.33 | -4,301,154.56 | -1,677,559.15 | 4,176,406.09 |   |
| NPV | \$ | -5,560,804.07 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Ref B cert held**

| Reference: Option B, certificate held, everything else at the downside |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not a policy case. What is left of the downside once the certificate is in hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | B |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | High |   | 0.09 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | High |   | 1.6 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | High |   | 209200 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Held |   | 0 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 600 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 131.052 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.09 | 1.1881 | 1.295 | 1.4116 | 1.5386 | 1.6771 | 1.828 | 1.9926 | 2.1719 | 2.3674 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 150.5 | 169.75 | 180.25 | 187.25 | 192.5 | 196 | 197.75 | 199.5 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11419920 | 19,737,428.40 | 28,383,069.17 | 32,653,730.97 | 35,367,020.37 | 37,475,306.83 | 39,296,536.69 | 40,811,239.56 | 41,999,138.14 | 43,218,228.17 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -15,041,062.80 | -21,629,541.46 | -24,884,032.93 | -26,951,716.49 | -28,558,352.79 | -29,946,235.36 | -31,100,526.61 | -32,005,774.08 | -32,934,791.24 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,421,435.06 | -1,635,311.45 | -1,771,194.03 | -1,876,777.83 | -1,967,985.72 | -2,043,842.62 | -2,103,333.04 | -2,164,385.54 | v3 |
| Commercial EBITDA | \$ |   | 666366 | 2,199,327.57 | 3,793,341.06 | 4,564,859.97 | 5,043,192.69 | 5,407,240.70 | 5,716,721.40 | 5,967,964.22 | 6,157,146.79 | 6,351,509.48 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -25712.4 | -47489.3 | -72977.8 | -89720.3 | -103844 | -117586 | -131762 | -146232 | -160816 | -176841 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -28259.4 | -40837.2 | -47212.1 | -51385.7 | -54715.8 | -57656.2 | -60172.1 | -62227 | -64347.2 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | -39704.4 | -68958.8 | -99651.2 | -115207 | -125392 | -133518 | -140693 | -146832 | -151847 | -157020 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | -47150 | -48328.8 | -49537 | -50775.4 | -52044.8 | -53345.9 | -54679.5 | -56046.5 | -57447.7 | -58883.9 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -111008 | -212153 | -361299 | -489858 | -543705 | -588948 | -632369 | -673082 | -708313 | -745518 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 74257.5 | 141385 | 239458 | 324740 | 360387 | 390614 | 419338 | 445642 | 469662 | 494550 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -214430 | -219791 | -225286 | -230918 | -236691 | -242608 | -248673 | -254890 | -261262 | -267794 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -445618 | -550835 | -679050 | -769595 | -825085 | -874328 | -922571 | -969591 | -1,012,178.40 | -1,595,414.78 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | 220748 | 1,648,492.10 | 3,114,290.65 | 3,795,265.14 | 4,218,107.23 | 4,532,912.48 | 4,794,150.58 | 4,998,373.35 | 5,144,968.39 | 4,756,094.70 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | -143000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,342,252.30 | 85492.1 | 1,551,290.65 | 2,232,265.14 | 2,655,107.23 | 2,969,912.48 | 3,231,150.58 | 3,435,373.35 | 3,581,968.39 | 3,193,094.70 |   |
| EBIT margin | % |   | -0.1175 | 0.0043 | 0.0547 | 0.0684 | 0.0751 | 0.0792 | 0.0822 | 0.0842 | 0.0853 | 0.0739 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 334892 | -21330.3 | -387047 | -556950 | -662449 | -740993 | -806172 | -857126 | -893701 | -796677 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -1,007,360.35 | 64161.8 | 1,164,243.63 | 1,675,314.99 | 1,992,657.98 | 2,228,919.32 | 2,424,978.51 | 2,578,247.70 | 2,688,267.28 | 2,396,417.57 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 | 1563000 |   |
| Change in working capital | \$ |   | -1141992 | -831751 | -864564 | -427066 | -271329 | -210829 | -182123 | -151470 | -118790 | -121909 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4,321,822.82 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | -1240000 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -15,738,822.50 | -586352 | 795411 | 1,862,679.56 | 2,811,248.81 | 3,284,329.04 | 3,581,090.67 | 3,805,855.52 | 3,989,777.41 | 4,132,477.42 | 8,159,331.38 |   |
| Present value | \$ | -15,738,822.50 | -535482 | 663381 | 1,418,717.06 | 1,955,432.41 | 2,086,296.67 | 2,077,450.11 | 2,016,292.17 | 1,930,348.46 | 1,825,927.03 | 3,292,405.97 |   |
| Cumulative cash flow | \$ | -15,738,822.50 | -16,325,174.85 | -15,529,763.87 | -13,667,084.31 | -10,855,835.50 | -7,571,506.46 | -3,990,415.79 | -184560 | 3,805,217.14 | 7,937,694.56 | 16,097,025.95 |   |
| NPV | \$ | 991947 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Ref A downside**

| Reference: downside on Option A |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not a policy case: the policy runs the downside on the recommended option only. Shows the choice of option holds in the downside. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | A |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | High |   | 0.09 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | High |   | 1.6 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | High |   | 238000 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Lost |   | 1 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Average |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 399.754 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 722.296 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.09 | 1.1881 | 1.295 | 1.4116 | 1.5386 | 1.6771 | 1.828 | 1.9926 | 2.1719 | 2.3674 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | -35 | -70 | -90 | -90 | -90 | -90 | -90 | -90 | -90 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 270 | 360 | 395 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | 399.754 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 139.914 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11144520 | 17,051,115.60 | 23,189,517.22 | 25,952,934.68 | 26,790,578.61 | 27,326,390.18 | 27,872,917.98 | 28,430,376.34 | 28,998,983.87 | 29,578,963.55 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -13,315,039.20 | -18,108,453.31 | -20,266,377.33 | -20,920,484.78 | -21,338,894.47 | -21,765,672.36 | -22,200,985.81 | -22,645,005.53 | -23,097,905.64 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,321,451.14 | -1,347,880.16 | -1,374,837.77 | -1,402,334.52 | -1,430,381.21 | -1,458,988.84 | -1,488,168.61 | -1,517,931.98 | v3 |
| Commercial EBITDA | \$ |   | 390966 | 1,239,038.37 | 2,220,861.16 | 2,769,150.56 | 2,894,338.90 | 2,952,225.68 | 3,011,270.19 | 3,071,495.60 | 3,132,925.51 | 3,195,584.02 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -141714 | -231703 | -336742 | -402734 | -444263 | -484247 | -527829 | -575334 | -627114 | -683554 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -25016.6 | -34189.3 | -38451.1 | -39886.7 | -40883.8 | -41905.9 | -42953.6 | -44027.4 | -45128.1 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -111008 | -187808 | -302482 | -398957 | -422035 | -440064 | -459621 | -480477 | -501152 | -522848 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 74257.5 | 141385 | 222614 | 267662 | 279740 | 291868 | 304785 | 318119 | 332299 | 346839 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -243950 | -250049 | -256300 | -262707 | -269275 | -276007 | -282907 | -289980 | -297229 | -304660 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -504286 | -620431 | -776020 | -905831 | -968130 | -1,023,554.07 | -1,083,554.22 | -1,148,602.08 | -1,217,150.23 | -1,828,912.29 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | -113320 | 618607 | 1,444,840.85 | 1,863,319.29 | 1,926,208.50 | 1,928,671.61 | 1,927,715.97 | 1,922,893.52 | 1,915,775.28 | 1,366,671.73 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,552,319.99 | -820393 | 5840.85 | 424319 | 487208 | 489672 | 488716 | 483894 | 476775 | -72328.3 |   |
| EBIT margin | % |   | -0.1393 | -0.0481 | 0.0003 | 0.0163 | 0.0182 | 0.0179 | 0.0175 | 0.017 | 0.0164 | -0.0024 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 387304 | 204688 | -1457.29 | -105868 | -121559 | -122173 | -121935 | -120731 | -118955 | 18045.9 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -1,165,016.15 | -615705 | 4383.56 | 318452 | 365650 | 367499 | 366781 | 363162 | 357820 | -54282.4 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 |   |
| Change in working capital | \$ |   | -1114452 | -590660 | -613840 | -276342 | -83764.4 | -53581.2 | -54652.8 | -55745.8 | -56860.8 | -57998 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2,957,896.35 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | 0 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -14,498,822.50 | -840468 | 232635 | 829543 | 1,481,109.88 | 1,720,885.59 | 1,752,917.39 | 1,751,128.56 | 1,746,416.25 | 1,739,959.09 | 4,284,616.02 |   |
| Present value | \$ | -14,498,822.50 | -767551 | 194021 | 631825 | 1,030,221.96 | 1,093,154.13 | 1,016,896.46 | 927725 | 844957 | 768798 | 1,728,903.35 |   |
| Cumulative cash flow | \$ | -14,498,822.50 | -15,339,290.65 | -15,106,655.18 | -14,277,111.78 | -12,796,001.90 | -11,075,116.31 | -9,322,198.93 | -7,571,070.37 | -5,824,654.12 | -4,084,695.02 | 199921 |   |
| NPV | \$ | -7,029,872.20 |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Ref A cleanest**

| Reference: Option A if every day ran like the cleanest pilot run |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Not a policy case. Tests whether a kinder reading of the pilot data would make Option A the better choice. It does not. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Switches (change one and the sheet recalculates) |   | Setting |   | Value used |   |   |   |   |   |   |   |   |   |
| Operating option |   | A |   |   | A = washdown to sewer as is. B = equalization and DAF from day one |   |   |   |   |   |   |   |   |
| Sewer surcharge escalation |   | Planning |   | 0.05 | 5% planning, 9% high (ER-26-03, 1) |   |   |   |   |   |   |   |   |
| EPR rates |   | Planning |   | 1 | Multiple of planning rates (EPR rates rev 6) |   |   |   |   |   |   |   |   |
| Event cost |   | Mean |   | 97083.3 | Expected \$ a year, 2026 dollars (Events tab) |   |   |   |   |   |   |   |   |
| Recyclability certificate |   | Held |   | 0 | 1 = the two chains and \$1.50 per 1,000 are lost (L. Sullivan, 12 Feb) |   |   |   |   |   |   |   |   |
| Pilot BOD used (Option A only) |   | Cleanest |   |   | Average of valid runs in every policy case. Cleanest run is a test only |   |   |   |   |   |   |   |   |
| Volume ceiling, MM cups |   |   |   | 496.293 | Lower of the permit (Limits tab) and 600 rated |   |   |   |   |   |   |   |   |
| Surcharge, \$/MM cups, 2026 |   |   |   | 612.823 | Limits tab |   |   |   |   |   |   |   |   |
| Year | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | Source and treatment |
| Escalation, prices and commercial costs | x | 1 | 1.02 | 1.0404 | 1.0612 | 1.0824 | 1.1041 | 1.1262 | 1.1487 | 1.1717 | 1.1951 | 1.219 | v3, 2% a year |
| Escalation, environmental costs | x | 1 | 1.025 | 1.0506 | 1.0769 | 1.1038 | 1.1314 | 1.1597 | 1.1887 | 1.2184 | 1.2489 | 1.2801 | FIN-POL-112, 2.3 |
| Escalation, sewer surcharge | x | 1 | 1.05 | 1.1025 | 1.1576 | 1.2155 | 1.2763 | 1.3401 | 1.4071 | 1.4775 | 1.5513 | 1.6289 | ER-26-03, 1 |
| Discount factor | x | 1 | 0.9132 | 0.834 | 0.7617 | 0.6956 | 0.6352 | 0.5801 | 0.5298 | 0.4838 | 0.4418 | 0.4035 | v3, 9.5% |
| Volume |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sponsor volume plan | MM cups |   | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 | v3, unchanged |
| Less: chains lost without the certificate | MM cups |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Tamarack and Nook &amp; Barrel |
| Line 7 volume | MM cups |   | 180 | 305 | 430 | 485 | 496.293 | 496.293 | 496.293 | 496.293 | 496.293 | 496.293 | Held to the ceiling in E11 (FIN-POL-112, 2.5) |
| Displaced PE volume | MM cups |   | 63 | 106.75 | 150.5 | 169.75 | 173.702 | 173.702 | 173.702 | 173.702 | 173.702 | 173.702 | 35% held when volume is capped (v3 note 3). Not reduced when the chains walk (L. Sullivan) |
| Commercial lines, v3 method |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Revenue | \$ |   | 11419920 | 19,737,428.40 | 28,383,069.17 | 32,653,730.97 | 34,082,328.38 | 34,763,974.95 | 35,459,254.44 | 36,168,439.53 | 36,891,808.32 | 37,629,644.49 | 62.20, less 1.50 if the certificate is lost |
| Variable cost | \$ |   | -8702640 | -15,041,062.80 | -21,629,541.46 | -24,884,032.93 | -25,972,706.83 | -26,492,160.97 | -27,022,004.19 | -27,562,444.27 | -28,113,693.16 | -28,675,967.02 | v3 |
| Fixed cash cost | \$ |   | -1479000 | -1508580 | -1,538,751.60 | -1,569,526.63 | -1,600,917.16 | -1,632,935.51 | -1,665,594.22 | -1,698,906.10 | -1,732,884.22 | -1,767,541.91 | v3. Not cut when volume is capped |
| Contribution lost on PE cups | \$ |   | -571914 | -988458 | -1,421,435.06 | -1,635,311.45 | -1,706,856.16 | -1,740,993.28 | -1,775,813.14 | -1,811,329.41 | -1,847,556.00 | -1,884,507.12 | v3 |
| Commercial EBITDA | \$ |   | 666366 | 2,199,327.57 | 3,793,341.06 | 4,564,859.97 | 4,801,848.22 | 4,897,885.19 | 4,995,842.89 | 5,095,759.75 | 5,197,674.94 | 5,301,628.44 | v3 EPR placeholder (\$300,000 a year) is out; real EPR is below |
| Environmental lines |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sewer strength surcharge | \$ |   | -115824 | -206069 | -305050 | -361272 | -388168 | -407576 | -427955 | -449353 | -471820 | -495411 | Limits tab. Volume charge is already in v3 converting cost |
| Solid waste to landfill | \$ |   | -16270.9 | -28259.4 | -40837.2 | -47212.1 | -49519.2 | -50757.1 | -52026.1 | -53326.7 | -54659.9 | -56026.4 | Pilot lb per MM cups x \$92 a ton |
| Pretreatment chemicals, power, sludge | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Barren Fork, \$8.30 per 1,000 gal |
| Pretreatment half operator | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 1 |
| EPR fees on Line 7 cups | \$ |   | -69380.1 | -132596 | -225812 | -306161 | -327472 | -341461 | -356636 | -372819 | -388861 | -405697 | EPR tab. Rates already nominal, not escalated |
| EPR fees saved on displaced PE cups | \$ |   | 46410.9 | 88365.4 | 149661 | 202963 | 217060 | 226471 | 236493 | 246840 | 257843 | 269125 | EPR tab. The credit for PE cups we stop making (FIN-POL-112, 2.2) |
| Events, expected cost | \$ |   | -99510.4 | -101998 | -104548 | -107162 | -109841 | -112587 | -115402 | -118287 | -121244 | -124275 | Events tab |
| Permit revisions and stack test | \$ | -60000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Recyclability certification | \$ | -85000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | ER-26-03, 5. Expensed 2026 |
| Certification audit and retest | \$ |   | -28700 | -29417.5 | -30152.9 | -30906.8 | -31679.4 | -32471.4 | -33283.2 | -34115.3 | -34968.2 | -35842.4 | ER-26-03, 5. Kept in if the certificate is lost |
| Sampling, TOF lot tests, air records | \$ |   | -36900 | -37822.5 | -38768.1 | -39737.3 | -40730.7 | -41749 | -42792.7 | -43862.5 | -44959.1 | -46083 | ER-26-03, 5 |
| Closure | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -537636 | ER-26-03, 5. Last year (FIN-POL-112, 2.7) |
| Total environmental lines | \$ | -145000 | -320174 | -447797 | -595507 | -689488 | -730350 | -760131 | -791601 | -824922 | -858670 | -1,431,845.33 |   |
| Profit |   |   |   |   |   |   |   |   |   |   |   |   |   |
| EBITDA | \$ | -145000 | 346192 | 1,751,530.40 | 3,197,834.13 | 3,875,371.56 | 4,071,498.34 | 4,137,754.11 | 4,204,241.56 | 4,270,837.25 | 4,339,005.07 | 3,869,783.11 |   |
| Depreciation, v3 capital | \$ |   | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | -1420000 | v3 |
| Depreciation, environmental capital | \$ |   | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | -19000 | 10 years straight line |
| EBIT | \$ | -145000 | -1,092,807.97 | 312530 | 1,758,834.13 | 2,436,371.56 | 2,632,498.34 | 2,698,754.11 | 2,765,241.56 | 2,831,837.25 | 2,900,005.07 | 2,430,783.11 |   |
| EBIT margin | % |   | -0.0957 | 0.0158 | 0.062 | 0.0746 | 0.0772 | 0.0776 | 0.078 | 0.0783 | 0.0786 | 0.0646 | 2036 carries the closure cost |
| Income tax | \$ | 36177.5 | 272656 | -77976.3 | -438829 | -607875 | -656808 | -673339 | -689928 | -706543 | -723551 | -606480 | 24.95%. Losses used against group income (v3 note 7) |
| Net operating profit after tax | \$ | -108822 | -820152 | 234554 | 1,320,005.01 | 1,828,496.86 | 1,975,690.00 | 2,025,414.96 | 2,075,313.79 | 2,125,293.86 | 2,176,453.80 | 1,824,302.73 |   |
| Cash flow |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Add back depreciation | \$ |   | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 | 1439000 |   |
| Change in working capital | \$ |   | -1141992 | -831751 | -864564 | -427066 | -142860 | -68164.7 | -69527.9 | -70918.5 | -72336.9 | -73783.6 | v3, 10% of change in revenue |
| Working capital recovered | \$ |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3,762,964.45 | v3 |
| Capital, v3 | \$ | -14200000 |   |   |   |   |   |   |   |   |   |   | v3, \$14.2 million |
| Capital, tote farm containment | \$ | -190000 |   |   |   |   |   |   |   |   |   |   | ER-26-03, 5 |
| Capital, pretreatment | \$ | 0 |   |   |   |   |   |   |   |   |   |   | Barren Fork \$1,100,000 + our slab, power, tie-in \$140,000 |
| Free cash flow | \$ | -14,498,822.50 | -523144 | 841803 | 1,894,440.94 | 2,840,430.68 | 3,271,830.26 | 3,396,250.30 | 3,444,785.84 | 3,493,375.35 | 3,543,116.92 | 6,952,483.56 |   |
| Present value | \$ | -14,498,822.50 | -477757 | 702073 | 1,442,908.24 | 1,975,730.56 | 2,078,357.10 | 1,970,221.14 | 1,825,002.20 | 1,690,177.43 | 1,565,519.25 | 2,805,425.75 |   |
| Cumulative cash flow | \$ | -14,498,822.50 | -15,021,966.88 | -14,180,163.66 | -12,285,722.72 | -9,445,292.05 | -6,173,461.78 | -2,777,211.48 | 667574 | 4,160,949.71 | 7,704,066.63 | 14,656,550.19 |   |
| NPV | \$ | 1,078,834.86 |   |   |   |   |   |   |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Limits**

| Wastewater load, permit limit and the volume it allows |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Where the BOD permit limit runs out (FIN-POL-112, 2.5). EHS expected the full plan not to fit untreated but did not size it. This sizes it from the pilot data. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | Option A: no pretreatment | Option B: pretreatment | Reference: Option A on the cleanest pilot run | How |   |   |   |   |   |   |   |
| Washdown | gal/MM cups | 25927.7 | 25927.7 | 25927.7 | Pilot data, valid runs |   |   |   |   |   |   |   |
| BOD to sewer | lb/MM cups | 1223.45 | 342.565 | 985.46 | B: after 72% guaranteed removal |   |   |   |   |   |   |   |
| TSS to sewer | lb/MM cups | 621.788 | 74.6146 | 621.788 | B: after 88% guaranteed removal. No mass limit on TSS |   |   |   |   |   |   |   |
| BOD strength | mg/L | 5657.89 | 1584.21 | 4557.31 | Pounds / gallons |   |   |   |   |   |   |   |
| TSS strength | mg/L | 2875.49 | 345.059 | 2875.49 |   |   |   |   |   |   |   |   |
| Peak-day BOD room left for Line 7 | lb/day | 1870 | 1870 | 1870 | 2,850 limit less 980 highest day |   |   |   |   |   |   |   |
| Average-day room | lb/day | 1438.46 | 1438.46 | 1438.46 | Divide by the 1.3 peak factor |   |   |   |   |   |   |   |
| Volume the permit allows | MM cups/yr | 399.754 | 1427.69 | 496.293 | Average-day room x 340 days / BOD per MM cups |   |   |   |   |   |   |   |
| BOD above normal strength | lb/MM cups | 1158.57 | 277.694 | 920.589 | Surcharge applies only above 300 mg/L |   |   |   |   |   |   |   |
| TSS above normal strength | lb/MM cups | 556.917 | 9.7434 | 556.917 |   |   |   |   |   |   |   |   |
| Surcharge, 2026 rates | \$/MM cups | 722.296 | 131.052 | 612.823 | Feeds the surcharge row in each case |   |   |   |   |   |   |   |
| BOD removal needed to carry the full plan | % | 0.2987 |   |   | The unit is guaranteed at 72%, so there is room if it underperforms |   |   |   |   |   |   |   |
| Option A cap on the dirtiest valid run | MM cups/yr | 328.409 |   |   | Same formula, highest BOD per MM cups. Shows the spread, not used in any case |   |   |   |   |   |   |   |
| Site BOD on a peak day against the 2,850 lb limit, at the sponsor volume plan |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 |
| Plan volume | MM cups | 0 | 180 | 305 | 430 | 485 | 515 | 535 | 550 | 560 | 565 | 570 |

… (the rest is in the original file)
