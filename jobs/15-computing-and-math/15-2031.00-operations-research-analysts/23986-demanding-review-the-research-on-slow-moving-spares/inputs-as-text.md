# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Harlow\_Venkataraman\_2015.pdf

[Open the file](inputs/01_Harlow_Venkataraman_2015.pdf) · PDF, 180 KB

```
--- page 1 of 3 ---
Journal of Applied Inventory Studies 11(2), 2015
Received 3 March 2014; accepted 19 January 2015
141
Forecasting and stock control for slow-moving refinery spares:
an empirical comparison
P. J. Harlowa, S. Venkataramanb
a Department of Industrial Engineering, Sabine Valley University. b School of Business, University of North Caddo.
Abstract. Slow-moving spares account for most of the stock codes, and a good part of the money, in a refinery
storeroom. We compare the exponential smoothing and Normal safety stock found in most maintenance
planning systems with three estimators built for intermittent demand, each paired with a negative binomial
lead-time demand distribution. The test uses 84 months of issues for 4,871 stock codes at a North American
refiner. At the 95% target used by the company, the Syntetos–Boylan approximation with a negative binomial
distribution holds 17.4% less stock than the existing approach, with comparable line fill. The gain is found in
every demand class. The method needs no data beyond that already held and can be run in a spreadsheet.
Keywords: spare parts; intermittent demand; Croston’s method; inventory control; refining
1. Introduction
A refinery keeps spares because equipment fails and
because the cost of waiting for a part is large. Most of
those parts move rarely. A pump seal may be drawn
twice in one year and not again for the next eighteen
months. Planning systems nonetheless treat these items
much like consumables: a smoothed average of past
demand, a Normal distribution around it, and a safety
factor taken from a table.
The weakness of exponential smoothing for this kind
of series has been known since Croston (1972), who
proposed estimating the size of demands and the
interval between them separately. Syntetos and Boylan
(2001, 2005) proposed a modified estimator. Teunter,
Syntetos and Babai (2011) replaced the interval with a
demand probability that is revised in every period.
There is by now a fair body of work on the forecasting
properties of these estimators. Evidence on what they
do for stock in process plants is thinner. This paper adds
one large case.
Earlier studies on other kinds of parts give a mixed
picture. Willemain, Smart and Schwarz (2004) favoured
a bootstrap over both smoothing and Croston’s method
on nine industrial datasets. Teunter and Duncan (2009)
worked with 5,000 items from the Royal Air Force and
found that conclusions drawn from forecast error did
not match those drawn from stock and service. That
result has shaped the design of this study. We report
forecast error for completeness and base our
conclusions on stock.
We ask two questions. How much stock does each
method hold at the service target the company uses?
And does the answer depend on how intermittent the
item is?
2. Data
The data come from a company operating three
refineries on the US Gulf Coast under a common
materials system. We were given monthly issue
quantities for the 84 months from January 2006 to
December 2012 for all 5,214 stock codes in the
slow-moving planning group that were issued at least
once in that time. Codes held as insurance against a
major failure, whose stock level is set by engineering
judgement, are planned outside this group and were not
supplied. Emergency purchases that bypassed the
storeroom were added back by the company before
release.
The first 36 months are used to initialise the
estimators 
and 
the 
remaining 
48 
to 
measure
performance. To give every estimator a workable
starting value we kept codes with at least three demand
months in the initialisation window. This removed 343
codes and left 4,871.
Table 1. The 4,871 stock codes
Mean
Lower
quartile
Median Upper
quartile
Average demand
interval (ADI), months
7.9
4.4
6.8
10.1
Demand size, units
2.5
1.3
1.9
3.1
CV² of demand size
0.46
0.17
0.34
0.61
Replenishment lead
time, months
3.9
2
4
5
Unit cost, $
418
61
176
455
ADI is the number of months divided by the number of months
with demand. CV² is computed on non-zero demand only.

--- page 2 of 3 ---
Journal of Applied Inventory Studies 11(2), 2015
Harlow and Venkataraman
142
All codes have an ADI above the 1.32 cut-off
proposed by Syntetos, Boylan and Croston (2005).
About three in ten also exceed their cut-off of 0.49 on
the squared coefficient of variation and would be called
lumpy.
3. Methods compared
Existing approach. Single exponential smoothing
(SES) updated every month with a smoothing constant
of 0.15. Lead-time demand is taken to be Normal with
variance from the smoothed mean squared error.
Croston. Demand size and demand interval are
smoothed separately, and only when a demand occurs.
The forecast is the ratio of the two.
SBA. Croston’s forecast multiplied by one minus half
the smoothing constant of the interval.
TSB. Demand size is smoothed when demand occurs.
The probability of demand is smoothed in every month.
The forecast is the product.
The last three are paired with a negative binomial
(NB) distribution of demand. Smoothing constants are
0.15 for demand size and interval and 0.10 for demand
probability. They were chosen on the initialisation
window and held fixed.
Stock is controlled by a monthly review with an
order-up-to level, which is how the company’s system
works. The level is the smallest whole number of units
for which the probability of covering demand over the
lead time plus one review month reaches the target.
Unfilled demand is backordered. Each code starts the
test window with its stock at the order-up-to level. We
run the simulation for seven targets between 85% and
99%. Two outcomes are recorded: the average value of
stock on hand, and line fill, the share of requests met in
full from the shelf.
4. Results
4.1 Forecasts
Table 2. One-month-ahead forecast error, test window,
units per month
Mean error Mean absolute
error
Root mean
squared error
SES
+0.004
0.681
1.50
Croston
+0.059
0.718
1.46
SBA
+0.023
0.695
1.46
TSB
+0.006
0.680
1.47
Mean error is forecast minus actual, averaged over all codes and
months. Average demand in the window was 0.43 units per month.
Differences in forecast error are small (Table 2).
Croston has the largest mean error. SBA removes a
little over half of it. On mean absolute error the four are
within six percent of each other, and no estimator is best
on all three measures.
4.2 Stock at the company’s target
The picture changes when the forecasts are used to
set stock. At the 95% target the existing approach holds
$12.46 million on average. Croston with NB holds 9.0%
less, TSB with NB 15.0% less and SBA with NB 17.4%
less, or $10.29 million. Achieved line fill is comparable
across the four, between 94.1% and 95.2%. Table 3
gives the results for all seven targets and Figure 1 plots
them.
Table 3. Average stock on hand, $ million, with achieved
line fill in brackets, %
Target SES /
Normal
Croston /
NB
SBA / NB
TSB / NB
85%
8.46 (88.9)
7.02 (86.4)
6.34 (84.9)
6.55 (85.5)
90%
9.99 (92.0)
8.56 (90.5)
7.75 (89.3)
8.00 (89.8)
92.5%
10.98 (93.5)
9.66 (92.6)
8.77 (91.6)
9.04 (92.0)
95%
12.46 (95.2)
11.34 (94.9)
10.29 (94.1) 10.59 (94.4)
97%
14.03 (96.5)
13.09 (96.5)
11.79 (95.8) 12.09 (96.0)
98%
15.16 (97.2)
14.49 (97.4)
13.16 (96.9) 13.39 (97.0)
99%
17.15 (98.1)
16.83 (98.4)
15.41 (98.1) 15.51 (98.1)
4,871 codes, January 2009 to December 2012. Targets are for the
probability of no stockout in a replenishment cycle.
Figure 1. Stock and achieved line fill as the target is varied

--- page 3 of 3 ---
Journal of Applied Inventory Studies 11(2), 2015
Harlow and Venkataraman
143
4.3 Results by demand class
Table 4 splits the 95% results by ADI. SBA with NB
holds less stock in every class. The saving falls from
20.5% for the most frequently used codes to 7.2%
where demand comes less than once a year. In this last
class the order-up-to levels from the two approaches
were the same whole number for 83% of codes in the
final month of the test.
Table 4. Results by average demand interval at the 95%
target
ADI,
months
Codes
Lines
SES /
Normal
SBA / NB
Saving
Up to 4
1,022
16,310
3.41 (95.5)
2.71 (94.2)
20.5%
4 to 8
1,987
16,180
4.87 (95.3)
3.93 (94.2)
19.3%
8 to 12
1,251
6,190
2.79 (94.7)
2.36 (93.7)
15.4%
Over 12
611
1,950
1.39 (93.9)
1.29 (93.6)
7.2%
All
4,871
40,630
12.46 (95.2) 10.29 (94.1) 17.4%
Stock in $ million, achieved line fill in brackets, %.
4.4 Sensitivity
We repeated the runs with other smoothing constants
and with lead times one month longer. Table 5 shows
the first of these. Both methods hold more stock as the
constant rises, because a forecast that moves about more
needs more protection. SBA with NB holds less than
the existing approach at every value. With longer lead
times the two figures at the 95% target were $14.02
million and $11.66 million.
Table 5. Effect of the smoothing constant, 95% target
Constant
SES / Normal
SBA / NB
Saving
0.05
11.71 (94.6)
9.88 (93.7)
15.6%
0.10
12.08 (94.9)
10.07 (93.9)
16.6%
0.15
12.46 (95.2)
10.29 (94.1)
17.4%
0.20
12.91 (95.4)
10.55 (94.3)
18.3%
0.25
13.40 (95.6)
10.86 (94.4)
19.0%
Stock in $ million, achieved line fill in brackets, %. The constant
applies to demand in SES and to size and interval in SBA.
5. Discussion
The company could hold about one sixth less stock in
its slow-moving group by changing a forecast formula
and a distribution. Neither change needs new data. Both
can be checked by a planner with a spreadsheet, which
matters in a storeroom where an unexplained number is
soon overridden.
SBA holds the least stock of the three alternatives.
TSB holds slightly more. The refiner’s units ran
throughout the study, so we cannot say how the
estimators compare when a unit is being retired. The
order of the methods did not change when the
smoothing constants were varied between 0.05 and
0.25.
Some limits should be stated. This is one company.
The simulation assumes lead times known in advance
and stock that begins at its order-up-to level. In practice
a storeroom will begin above it for many codes, and
stock of an item that moves once a year takes a long
time to fall.
6. Conclusion
On 84 months of refinery data, the Syntetos–Boylan
approximation with a negative binomial distribution
reduced stock by 17.4% at the company’s service target.
We recommend it as the default for slow-moving spares
in process plants.
Acknowledgements
We thank the materials group at the participating
company, which has asked not to be named, and two
referees.
References
Croston, J.D. (1972). Forecasting and stock control for
intermittent demands. Operational Research Quarterly, 23(3),
289–303.
Silver, E.A., Pyke, D.F., Peterson, R. (1998). Inventory
Management and Production Planning and Scheduling, 3rd
ed. Wiley.
Syntetos, A.A., Boylan, J.E. (2001). On the bias of intermittent
demand estimates. International Journal of Production
Economics, 71(1–3), 457–466.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of intermittent
demand estimates. International Journal of Forecasting,
21(2), 303–314.
Syntetos, A.A., Boylan, J.E., Croston, J.D. (2005). On the
categorization of demand patterns. Journal of the Operational
Research Society, 56(5), 495–503.
Teunter, R.H., Duncan, L. (2009). Forecasting intermittent
demand: a comparative study. Journal of the Operational
Research Society, 60(3), 321–329.
Teunter, R.H., Syntetos, A.A., Babai, M.Z. (2011). Intermittent
demand: Linking forecasting to inventory obsolescence.
European Journal of Operational Research, 214(3), 606–615.
Willemain, T.R., Smart, C.N., Schwarz, H.F. (2004). A new
approach to forecasting intermittent demand for service parts
inventories. International Journal of Forecasting, 20(3),
375–387.
```

## 02\_Oyelaran\_Stroud\_Harlow\_2018.pdf

[Open the file](inputs/02_Oyelaran_Stroud_Harlow_2018.pdf) · PDF, 135 KB

```
--- page 1 of 2 ---
Maintenance Logistics Review, Vol. 24, No. 1 (2018)
Research article
33
Bootstrapping or parametric methods for spare parts?
Evidence from an energy-sector operator
Tunde Oyelaran, Marcus E. Stroud and Peter J. Harlow
Department of Industrial Engineering, Sabine Valley University. Corresponding author: T. Oyelaran.
Abstract. Bootstrapping is sold as the natural answer to spare parts demand that fits no textbook distribution.
We test it against a simple parametric alternative on 5,214 stock codes from an energy-sector operator. Both
reduce stock by about one sixth against the operator’s planning system at a 95% service target (16.8% for
bootstrapping, 16.1% for the Syntetos–Boylan approximation with a negative binomial distribution). The
difference between the two is not significant. The parametric method runs in seconds and can be explained to
a storekeeper. These results confirm earlier findings that substantial stock can be released from maintenance
storerooms by better forecasting.
Keywords: bootstrapping, service parts, negative binomial, intermittent demand
Introduction
Willemain, Smart and Schwarz (2004) reported that
a modified bootstrap gave better lead-time demand
distributions than exponential smoothing or Croston’s
method for nine industrial datasets. The idea is
appealing. Past demand is resampled, with a step that
preserves runs of zeros and another that jitters the
sizes, and no distribution has to be assumed.
Commercial packages followed.
The case against is one of cost and clarity. Syntetos,
Babai and Gardner (2015) compared bootstrapping
with simple parametric methods and asked whether the
added complexity pays. We take up that question for
maintenance spares, where series are longer and
demands fewer than in most service-parts work.
Three 
things 
make 
the 
question 
practical.
Maintenance storerooms run monthly planning cycles
over many thousands of codes, so computing time
matters. Planners must accept the order-up-to level, or
they will change it. And the operator must be able to
say afterwards why a part was or was not on the shelf.
Data
An energy-sector operator with several large sites
supplied monthly issues for its slow-moving planning
group. The file covers 84 months beginning January
2006 and holds 5,214 stock codes, all with at least one
issue. Insurance items are excluded by the operator.
Values are in US dollars at standard cost.
Table 1. Description of the data
All codes
Three or more
demand months in the
first 36
Stock codes
5,214
4,871
Mean ADI, months
9.6
7.9
Mean demand size
2.5
2.5
Mean CV² of size
0.46
0.46
Mean lead time,
months
3.9
3.9
ADI: average demand interval.
We keep all 5,214 codes. A practitioner does not
have the choice of leaving some out. For the 343 codes
with fewer than three demand months in the first 36,
sizes and intervals are initialised from the group
median. These codes contributed little to the
comparison. In 94% of them all three methods arrived
at an order-up-to level of one unit and kept it.
Methods
Operator’s system. Exponential smoothing with a
constant of 0.15 and Normal safety stock, reviewed
monthly.
SBA / NB. The Syntetos–Boylan approximation
with lead-time demand taken as negative binomial.
The variance comes from the smoothed squared error.
Bootstrap. The procedure of Willemain et al.
(2004): a two-state Markov chain for zero and
non-zero months, sizes drawn from those observed,
and jittering. We draw 2,000 replications for each code
each month and read the order-up-to level from the
resulting distribution.

--- page 2 of 2 ---
Maintenance Logistics Review, Vol. 24, No. 1 (2018)
Oyelaran, Stroud and Harlow
34
All three use an order-up-to policy covering lead
time plus one month, with a 95% target for the
probability of not running out in a cycle. Unmet
demand is backordered. The last 48 months are used
for comparison.
Results
Table 2. Stock and service at the 95% target
SES /
Normal
SBA / NB
Bootstrap
Average stock, $
million
12.71
10.66
10.58
Change from
operator’s system
−16.1%
−16.8%
Achieved line fill
95.0%
94.0%
94.1%
Codes with lower
stock
47%
49%
Codes with equal
stock
41%
38%
Computing time for
one month
2 s
3 s
51 min
Line fill is the share of request lines met in full. Times are for a
desktop computer.
Figure 1. Average stock on hand, January 2009 to
December 2012
The two alternatives both hold about $2 million less
than the operator’s system. The gap between them is
$80,000, or 0.8% of stock. A paired test on log stock
by code gives a p-value of 0.31. The order is the same
if the target is set at 90% or 98% (Table 3).
Table 3. Stock, $ million, and achieved line fill at other
targets
Target
SES / Normal
SBA / NB
Bootstrap
90%
10.19 (91.8)
8.03 (89.1)
7.99 (89.2)
95%
12.71 (95.0)
10.66 (94.0)
10.58 (94.1)
98%
15.46 (97.1)
13.30 (96.9)
13.21 (96.9)
Line fill in brackets, %.
Bootstrapping did slightly better where demand
sizes vary a good deal (CV² above 0.49), with stock
2.1% below SBA / NB. It did slightly worse elsewhere.
For codes with few demands there is little to resample,
and the bootstrap gives back the handful of sizes it has
seen.
Discussion
We find no reason to prefer bootstrapping for
maintenance spares. Its advantage is small, limited to a
minority of codes and bought with computing time and
a method few planners can explain. For those items
with enough history to estimate a size distribution the
negative binomial does nearly as well. For those
without it, neither method has much to work with.
Our stock reduction is close to the 17.4% reported
for a refiner by Harlow and Venkataraman (2015). The
consistency of the two results suggests that savings of
this order are general in heavy industry.
The comparison has limits. Lead times are fixed.
The operator’s own system was simulated and not
observed, so planner overrides are absent. We did not
test the Teunter–Syntetos–Babai estimator.
Conclusion
A 
negative 
binomial 
distribution 
with 
the
Syntetos–Boylan approximation performs as well as
bootstrapping on 5,214 spare parts and reduces stock
by about one sixth. We suggest it as the starting point
for operators who plan to replace their present method.
References
Croston, J.D. (1972). Forecasting and stock control for
intermittent demands. Operational Research Quarterly,
23(3), 289–303.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock
control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2),
141–143.
Syntetos, A.A., Babai, M.Z., Gardner, E.S. (2015). Forecasting
intermittent inventory demands: simple parametric methods
vs. bootstrapping. Journal of Business Research, 68(8),
1746–1752.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of
intermittent demand estimates. International Journal of
Forecasting, 21(2), 303–314.
Willemain, T.R., Smart, C.N., Schwarz, H.F. (2004). A new
approach to forecasting intermittent demand for service parts
inventories. International Journal of Forecasting, 20(3),
375–387.
```

## 03\_Lindqvist\_Aboagye\_2019.pdf

[Open the file](inputs/03_Lindqvist_Aboagye_2019.pdf) · PDF, 134 KB

```
--- page 1 of 3 ---
Nordic Journal of Supply Chain Analytics 7(3), 2019
Original article
201
Stock control for extremely intermittent demand: a
large-scale study of aftermarket parts
Annika Lindqvist · Kwame Aboagye
Institute for Supply Chain Analytics, Halland Technical University.
Abstract. We study stock control for 18,240 spare parts with extremely intermittent demand.
The mean average demand interval is 8.2 periods, which places the dataset among the most
intermittent yet examined at scale. Methods are compared at equal achieved line fill. At 95%
line fill the Syntetos–Boylan approximation with a negative binomial distribution needs 24.0%
less stock than the limits in use at the company. The gain is stable across warehouses and price
groups. We conclude that large savings are available for the slowest-moving parts.
Keywords: intermittent demand · spare parts · service level · Syntetos–Boylan approximation
1 Introduction
Spare parts are hard to plan because most periods have no demand at all. Research has produced good
estimators for such series (Croston 1972; Syntetos and Boylan 2005; Teunter et al. 2011). Much of the
evidence comes from datasets of moderate size and few planners at the companies concerned have
been asked to act on it.
We use a large dataset and compare stock at a fixed line fill. Our interest is in parts at the far end of
the intermittency scale.
2 Data and setting
The company is a distributor of aftermarket parts for trucks, buses and trailers. It supplies
independent workshops in four countries from a central warehouse and six regional ones. We
obtained three years of order lines for 18,240 parts in the category the company calls slow-moving.
Stock is reviewed every Monday and the order lines were aggregated into 156 weekly buckets to
match. Lead times from suppliers range from two to fourteen weeks.
A part enters the study if it has at least eight periods with demand in the first 104. This leaves out new
parts and parts that are no longer sold.
Table 1 Descriptive statistics, 18,240 parts
Mean
Median
90th percentile
Average demand interval (periods)
8.2
7.4
12.1
Demand size (units)
3.4
2.0
7.3
CV² of demand size
0.71
0.48
1.60
Lead time (periods)
6.1
5
11
Unit value (EUR)
74
29
168
Demand from all seven warehouses was combined.
The mean interval of 8.2 periods exceeds the 7.9 reported for refinery spares by Harlow and
Venkataraman (2015), until now the most intermittent large dataset in the applied literature. Our
parts also show more variable demand sizes.
3 Method
The company’s present limits are minimum and maximum quantities typed in by planners. They are
revised when a planner sees a reason, on average every 14 months. We simulate these limits as they
stood at the start of the test year. They achieve 95.0% line fill.
Against them we test four combinations that update every period: exponential smoothing with a
Normal distribution (SES / Normal), and Croston, SBA and TSB, each with a negative binomial
distribution. Smoothing constants are 0.10 throughout. The order-up-to level covers lead time plus
one period.
For each combination we vary the target until the simulated line fill, over all parts, is 95.0%. The stock
needed to do so is then compared. The final 52 periods are used for evaluation.

--- page 2 of 3 ---
Nordic Journal of Supply Chain Analytics 7(3), 2019
A. Lindqvist, K. Aboagye
202
Demand that cannot be met is backordered. In the regional warehouses a transfer from the central
warehouse is counted as a missed line. The distributor’s own records show that roughly one order line
in nine is for a part a workshop needs the same day, and we make no distinction between these and
other lines.
4 Results
Table 2 Stock needed for 95.0% achieved line fill (planner limits = 100)
Stock index
Target needed
Orders per part per year
Planner min–max
100.0
n/a
3.1
SES / Normal
86.1
94.7%
4.6
Croston / NB
78.9
95.2%
4.4
SBA / NB
76.0
96.1%
4.3
TSB / NB
76.6
95.8%
4.4
Stock is average on-hand value over 52 periods. Bootstrap standard error of each index is below 0.6.
SBA / NB needs the least stock: 24.0% less than planner limits (Table 2). TSB / NB is within one index
point. The target has to be set above 96% for SBA / NB to reach 95%. The ranking holds at other
service levels (Fig. 1).
Fig. 1 Stock index against achieved line fill
We repeated the comparison by warehouse and by unit value. The saving from SBA / NB over planner
limits lies between 21.3% and 26.1% for the seven warehouses and between 22.5% and 25.4% for five
price groups. Table 3 gives the warehouse figures. The saving was 25.2% for parts with a demand
interval above 8 periods and 23.1% for those below.
Table 3 Saving from SBA / NB over planner limits, by warehouse
Warehouse
Parts stocked
Saving
Central
18,240
23.6%
Regional 1
7,912
25.8%
Regional 2
6,405
26.1%
Regional 3
6,118
24.9%
Regional 4
4,377
21.3%
Regional 5
3,960
23.2%
Regional 6
2,846
22.4%
Line fill of 95.0% over all parts at each warehouse.
5 Discussion
The saving has two sources. Limits typed in by hand go out of date, and a method that updates weekly
avoids this. The intermittent demand methods then add to it by describing demand better. We
recommend SBA / NB for any organisation with highly intermittent demand, and expect the saving to
hold or increase as parts become slower, since that is where we see it rise.

--- page 3 of 3 ---
Nordic Journal of Supply Chain Analytics 7(3), 2019
A. Lindqvist, K. Aboagye
203
Three limits apply. The distributor can return unsold parts to some suppliers, which helps stock to
fall. The limits we compare with were set by planners, and another company’s may be better or worse.
The test year had no unusual events.
6 Conclusion
For 18,240 parts with extremely intermittent demand, a simple parametric method reduced the stock
needed for 95% line fill by 24%. Firms with slow-moving parts should expect similar results.
References
Croston, J.D. (1972). Forecasting and stock control for intermittent demands. Operational Research Quarterly, 23(3),
289–303.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2), 141–143.
Silver, E.A., Pyke, D.F., Thomas, D.J. (2017). Inventory and Production Management in Supply Chains, 4th ed. CRC Press.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of intermittent demand estimates. International Journal of Forecasting,
21(2), 303–314.
Teunter, R.H., Syntetos, A.A., Babai, M.Z. (2011). Intermittent demand: Linking forecasting to inventory obsolescence.
European Journal of Operational Research, 214(3), 606–615.
```

## 04\_Castellanos\_Nwosu\_Brandt\_2024.pdf

[Open the file](inputs/04_Castellanos_Nwosu_Brandt_2024.pdf) · PDF, 139 KB

```
--- page 1 of 3 ---
Computational Operations Letters 9 (2024)
Open access
58
Gradient boosting for maintenance spares: one-third lower
forecast error on 22,615 stock codes
R. Castellanos, I. Nwosu, H. Brandt
Centre for Data-Driven Operations, Kestrel Bay University
Abstract. Machine learning has changed retail forecasting but has had little effect on maintenance, repair and
operating (MRO) inventory. We train one global gradient boosting model on 22,615 stock codes from nine
mining and processing sites and compare it with four established methods. The model reduces mean absolute
error by 33% against the Syntetos–Boylan approximation and is the more accurate method for 81% of codes.
Used in a standard stock calculation, its forecasts lower average stock by 31%. The results suggest that
methods in the Croston family should no longer be the default for slow-moving parts.
Keywords: machine learning, gradient boosting, intermittent demand, MRO inventory, LightGBM
1. Introduction
Methods for intermittent demand treat each item
alone. An item with six demands in five years offers
very little to learn from. A global model is trained on
all items at once and can pick up what they share: a
pump type, a site, a shutdown calendar. Forecasting
competitions in retail have been won by such models.
Early work with neural networks on intermittent series
was promising for stock control even where accuracy
gains were unclear (Kourentzes, 2013).
We ask whether a global model improves on
established methods for MRO parts, using a dataset
larger than any we know of in this field.
The comparison matters because MRO planners
have been slow to move beyond formulas from the
1970s. If those formulas leave accuracy on the table,
the cost appears as stock in some places and as
stockouts in others.
2. Data
Nine sites owned by two companies provided 72
months of issues, January 2017 to December 2022. We
kept codes with at least four months of demand in the
first 48, leaving 22,615. Besides demand, the data
include site, material group, equipment class, unit cost,
supplier lead time, criticality and the planned
shutdown calendar.
Table 1. Data summary
Item
Value
Stock codes
22,615
Months: training / validation / test
48 / 6 / 18
Mean average demand interval, months
6.9
Mean demand size when demand occurs
2.6
Share of code-months with no demand, test
84%
Mean demand per code-month, test
0.41
Mean supplier lead time, months
3.2
3. Models
The global model is LightGBM with 41 features:
lags and rolling sums of demand over 3, 6, 12 and 24
months, months since last demand, item attributes and
shutdown flags. Trees are grown to minimise absolute
error (the L1 objective), matching the measure used for
evaluation. Hyperparameters were set by random
search on the validation months. Forecasts are for one
month ahead and are floored at zero.
The benchmarks are SES, Croston, SBA and TSB
with smoothing constants optimised by item on the
training window to minimise absolute error.
4. Forecast accuracy
Table 2. Forecast error in the 18-month test window, units
per month
Method
MAE
RMSE
Mean error
SES
0.661
1.49
+0.005
Croston
0.693
1.47
+0.061
SBA
0.668
1.46
+0.022
TSB
0.654
1.47
+0.004
LightGBM
0.447
1.49
−0.268
Averages over 22,615 codes and 18 months. Mean error is
forecast minus actual. Best MAE in bold.

--- page 2 of 3 ---
Computational Operations Letters 9 (2024)
Castellanos et al.
59
Figure 1. Mean absolute error by method
LightGBM has an MAE of 0.447 against 0.668 for
SBA, a reduction of 33% (Table 2, Figure 1). It beats
SBA on 81% of codes. A Wilcoxon signed-rank test
rejects equal accuracy at any usual level. Gains are
largest for the most intermittent quarter of codes,
where MAE falls by 46% (Table 3). On root mean
squared error, which gives heavy weight to occasional
large demands, the methods are close.
Table 3. MAE by quarter of codes, ranked by average
demand interval
Quarter
Mean
interval,
months
SBA
LightGB
M
Change
1 (least
intermittent)
2.9
1.172
0.874
−25%
2
5.0
0.689
0.447
−35%
3
7.6
0.478
0.287
−40%
4 (most
intermittent)
12.1
0.333
0.180
−46%
Each quarter has 5,653 or 5,654 codes.
The most useful features are months since last
demand, the rolling sum over 24 months and
equipment class. Shutdown flags ranked ninth.
5. Effect on inventory
To show what better accuracy is worth, we put each
forecast through the same stock calculation: monthly
review, order-up-to level equal to forecast demand
over lead time and review month plus a safety stock of
1.64 times the MAE-based standard deviation.
Table 4. Simulated inventory, test window
Method
Stock index
Line fill
SES
101.4
94.9%
Croston
104.8
95.3%
SBA
100.0
94.7%
TSB
98.9
94.6%
LightGBM
69.0
85.2%
Same safety factor for all methods. SBA = 100.
Average stock with LightGBM is 31% below SBA
(Table 4). The lower safety stock comes with some
reduction in line fill. This can be restored by raising
the safety factor, at the user’s discretion. We see the
stock calculation as an illustration, and leave the
choice of service policy to the company.
6. Discussion
A global model learns patterns that no single series
can show. Its accuracy advantage is large, statistically
clear and broad. It grows as demand becomes more
intermittent, which is where planners most need help.
The model takes 11 minutes to train on a workstation
and can be refreshed each month.
Adopting it asks more of a company than changing a
formula. Item attributes must be maintained, and
planners will want to know why a forecast moved.
Feature attributions answer part of that need. We did
not examine items with fewer than four months of
demand in training, for which a global model might
offer even more.
7. Conclusion
On 22,615 MRO codes, gradient boosting cut
absolute forecast error by one third and simulated
stock by 31%. We recommend that users of
Croston-type methods consider global machine
learning models.
Data availability
The companies do not permit release of the data.
Code for the features is available from the authors.
References
Croston, J.D. (1972). Forecasting and stock control for
intermittent demands. Operational Research Quarterly,
23(3), 289–303.
Kourentzes, N. (2013). Intermittent demand forecasts with
neural networks. International Journal of Production
Economics, 143(1), 198–206.

--- page 3 of 3 ---
Computational Operations Letters 9 (2024)
Castellanos et al.
60
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of
intermittent demand estimates. International Journal of
Forecasting, 21(2), 303–314.
Teunter, R.H., Syntetos, A.A., Babai, M.Z. (2011). Intermittent
demand: Linking forecasting to inventory obsolescence.
European Journal of Operational Research, 214(3),
606–615.
```

## 05\_Whitcombe\_Durand\_2022.pdf

[Open the file](inputs/05_Whitcombe_Durand_2022.pdf) · PDF, 180 KB

```
--- page 1 of 3 ---
International Review of Operations Practice 18(4), 2022
Review article
377
How much stock do better spare parts forecasts save?
A systematic review
Helen Whitcombe1 and Marc Durand2
1 School of Management, Port Ellery University. 2 Department of Logistics, Institut Supérieur de Montclar.
Abstract. Studies of spare parts forecasting report stock savings that range from a few percent to
more than a quarter. We searched four databases and the industry literature and found eleven
comparisons that meet our criteria, covering 70,058 stock codes in ten sectors. All eleven report a
reduction. The mean reduction weighted by number of stock codes is 19.9%. It is larger where demand
is more intermittent. We conclude that a saving of about one fifth is a sound planning figure for
organisations that move from conventional methods to methods designed for intermittent demand.
Keywords: systematic review; meta-analysis; spare parts; inventory savings; forecasting
1. Introduction
Managers who are asked to replace a spare parts planning method want to know what it will save. The
research offers many answers. One study reports 8%, another 28%. The spread is natural given the variety
of industries, but it leaves the manager without a figure to plan on.
Narrative reviews of intermittent demand have concentrated on forecast accuracy and on the choice of
estimator. We know of none that has drawn together the effects on stock. This review does so. It asks how
large the reduction in stock is when an organisation changes to a method designed for intermittent demand,
and whether the size of the reduction depends on the kind of demand.
2. Search and selection
We searched four bibliographic databases in September 2021 for combinations of “spare parts”, “service
parts”, “intermittent demand” or “slow-moving” with “inventory”, “stock” or “safety stock”. We also
searched the websites of eight consulting and software firms, since much applied work is never submitted
to a journal. Reference lists of retained items were checked by hand.
The search returned 1,164 records. After removal of 291 duplicate records we screened 873 titles and
abstracts and read 96 items in full. A study was kept if it (a) used real demand data for spare or service
parts, (b) compared at least one method designed for intermittent demand with an alternative, and (c)
reported the change in stock or gave figures from which we could compute it. Eleven items passed. The main
reasons for exclusion at full text were simulated demand (31), no inventory result (38) and results given
only as a chart (9). Seven were dropped for other reasons.
Two reviewers extracted the data. Where a study reports several methods we took the one with the lowest
stock among those the authors recommend. Where it reports several service levels we took 95% or the
nearest to it. Disagreements were settled by discussion.

--- page 2 of 3 ---
International Review of Operations Practice 18(4), 2022
Whitcombe and Durand
378
3. The eleven comparisons
Table 1. Included comparisons
Study
Sector
Codes
Time
bucket
Compared with
Service level
held equal
Stock
reduction
Bergqvist (2013)
Pulp and paper mill
1,870
Month
SES / Normal
Achieved
8.1%
Achterberg (2014)
Airline line
maintenance
9,650
Week
As-found stock
Target
26.5%
Harlow and Venkataraman
(2015)
Oil refining
4,871
Month
SES / Normal
Target
17.4%
Ito and Salcedo (2016)
Municipal water
2,205
Month
SES / Normal
Achieved
11.3%
Ferreira and Kwan (2017)
Open-pit mining
4,120
Month
SES / Normal
Target
13.9%
Morrow and Achterberg (2017)
Passenger rail
3,310
Month
SBA / NB
Achieved
3.6%
Oyelaran et al. (2018)
Energy operator
5,214
Month
SES / Normal
Target
16.1%
Cordant Parts Analytics (2019)
Oil refining
5,214
Month
As-found stock
Not stated
28.0%
Lindqvist and Aboagye (2019)
Vehicle aftermarket
18,240
Week
Planner min–max
Achieved
24.0%
Dunmore (2020)
Retail service parts
12,400
Week
Planner judgement
Target
19.8%
Pruett et al. (2020)
Power utility
2,964
Month
SES / Normal
Achieved
9.6%
All, weighted by codes
70,058
19.9%
Service level held equal: “Target” means the methods were given the same target. “Achieved” means stock was compared at the
same realised service. NB is negative binomial, SES single exponential smoothing. Seven of the items are journal articles, two are
theses, one is a conference paper and one is an industry report.
The studies cover refining, energy, power, water, paper, mining, rail, airline and retail or aftermarket
service parts (Table 1). All but one hold the service level equal in some way. The number of codes runs from
1,870 to 18,240. The oldest is from 2013.
In eight studies the recommended method is the Syntetos–Boylan approximation. One recommends the
Teunter–Syntetos–Babai method (Morrow and Achterberg), one gives equal weight to two methods
(Dunmore) and one uses the supplier’s own engine (Cordant). Most pair it with a negative binomial
distribution. Ito and Salcedo use a compound Poisson distribution and Ferreira and Kwan a gamma.
4. Findings
Every comparison shows a reduction. The smallest is 3.6% and the largest 28.0%. The unweighted mean is
16.2%. Weighting each study by its number of codes, so that larger studies count for more, gives 19.9%
(Figure 1).
Figure 1. Stock reduction by study. The dashed line is the weighted mean, 19.9%.
We looked at whether the saving depends on intermittency. The study with the highest mean demand
interval among the journal articles (Lindqvist and Aboagye, 8.2 periods) has the highest saving of those
articles, 24.0%. The three with intervals between 6 and 7 periods average about 10%. Although the number

--- page 3 of 3 ---
International Review of Operations Practice 18(4), 2022
Whitcombe and Durand
379
of studies is small, the pattern fits the view that methods built for intermittent demand gain most where
demand is most intermittent.
Four of the comparisons come from oil, energy and power. They cover 18,263 codes and give a weighted
mean of 18.8%, close to the mean for all sectors. Savings in heavy process industry thus appear to be at least
as well supported as elsewhere.
5. Discussion
The evidence is consistent in direction and large in volume. More than 70,000 stock codes have now been
studied. We suggest one fifth as a planning figure. An organisation with slower parts than usual might
reasonably go higher.
We did not attempt a formal test of heterogeneity, since most studies give no standard error. Nor did we
score study quality. Publication bias is possible: an organisation that found no saving would have less to
write about. We found no study reporting an increase in stock.
Few of the studies follow a company through a change of method. Nearly all are simulations on past data.
Field evidence is the most pressing need for further work.
6. Conclusion
Across eleven comparisons, methods designed for intermittent demand reduced spare parts stock by 19.9%
on average. The figure can serve as a starting point for a business case.
References
Achterberg, J. (2014). Line maintenance stock at a regional airline. Proceedings of the Low Countries Logistics Conference, 88–97.
Bergqvist, S. (2013). Demand forecasting for maintenance stores in pulp and paper. MSc thesis, Halland Technical University.
Cordant Parts Analytics (2019). Slow-moving spares benchmark: refining. Industry report.
Dunmore, C. (2020). Service parts planning in consumer electronics retail. PhD thesis, Port Ellery University.
Ferreira, L., Kwan, D. (2017). Gamma lead-time demand for mobile mining equipment spares. Maintenance Logistics Review,
23(4), 301–312.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical comparison.
Journal of Applied Inventory Studies, 11(2), 141–143.
Ito, M., Salcedo, R. (2016). Spare parts for pumping stations: compound Poisson control in a municipal utility. Water Asset
Management Quarterly, 9(1), 12–24.
Lindqvist, A., Aboagye, K. (2019). Stock control for extremely intermittent demand: a large-scale study of aftermarket parts.
Nordic Journal of Supply Chain Analytics, 7(3), 201–203.
Morrow, D., Achterberg, J. (2017). Forecasting spares demand when the fleet is going away. Maintenance Logistics Review,
23(2), 117–118.
Oyelaran, T., Stroud, M.E., Harlow, P.J. (2018). Bootstrapping or parametric methods for spare parts? Evidence from an
energy-sector operator. Maintenance Logistics Review, 24(1), 33–34.
Pruett, G.L., Nakagawa, R., Bell, C.A. (2020). Forecast method, demand distribution and stock performance for power-utility
spares. Journal of Applied Inventory Studies, 16(4), 388–390.
Turrini, L., Meissner, J. (2019). Spare parts inventory management: New evidence from distribution fitting. European Journal of
Operational Research, 273(1), 118–130.
```

## 06\_Pruett\_Nakagawa\_Bell\_2020.pdf

[Open the file](inputs/06_Pruett_Nakagawa_Bell_2020.pdf) · PDF, 108 KB

```
--- page 1 of 3 ---
Journal of Applied Inventory Studies 16(4), 2020
Received 11 June 2019; accepted 2 July 2020
388
Forecast method, demand distribution and stock
performance for power-utility spares
Gwen L. Pruett, Ryo Nakagawa, Charles A. Bell
Center for Utility Operations, Tennessee Highlands University (Pruett, Bell); Nakagawa Consulting, Chattanooga.
Abstract. We test twelve combinations of forecast method and demand distribution on nine
years of spare parts demand from an electric generating company. Stock is compared at 95.0%
achieved line fill. The lowest stock is obtained with the Syntetos–Boylan approximation (SBA)
and a negative binomial distribution, 9.6% below the exponential smoothing and Normal
distribution used by the company (95% interval 8.1% to 11.0%). The results support the
adoption of SBA by power utilities.
Keywords: electric utilities; spare parts; intermittent demand; negative binomial; inventory
simulation
1. Introduction
Generating companies hold spares for plants that run for forty years or more. The stock turns slowly,
the items are costly and auditors ask about them. Most companies plan these parts with functions
supplied in their maintenance management system. Those functions were written for general stock.
Harlow and Venkataraman (2015) showed a sizeable stock reduction for an oil refiner when a method
made for intermittent demand was used. We repeat the exercise for an electric utility with a broader
set of combinations. In each case we adjust the service target until the achieved line fill is the same.
2. Data
The company runs eleven generating stations, four of them hydroelectric. We obtained monthly
demand for January 2010 to December 2018, 108 months. The slow-moving group holds 7,730 stock
codes once engineering insurance items are set aside.
To estimate a demand distribution we need some demand. We require at least five months with
demand in the first 60. This leaves 2,964 codes. The 4,766 that were left out held 54% of the stock
value of the group at the end of 2014. The mean ADI of codes in the study is 6.8 months and the
mean CV² of demand size is 0.52. Lead times average 4.4 months. The last 48 months are the test
period.
Table 1. Codes in the study by station type
Station type
Codes
Share of stock value
Mean ADI, months
Coal and gas steam
1,702
61%
6.5
Combined cycle
811
28%
7.0
Hydroelectric
451
11%
7.7
Value at standard cost, December 2014.
3. Method
Four forecast methods are combined with three distributions of lead-time demand. The forecast
methods are single exponential smoothing (SES), Croston’s method, SBA, and the
Teunter–Syntetos–Babai method (TSB). The distributions are Normal, Poisson and negative
binomial. The company now uses SES with Normal.
Smoothing constants are 0.10 for all methods and both components. Stock is reviewed monthly and
ordered up to a level that covers lead time and the review month. Variance, where the distribution
needs one, is the smoothed mean squared error of the forecast.
For each of the twelve combinations we run the 48-month simulation repeatedly and move the target
until achieved line fill over all codes is 95.0%. The stock at that point is reported as an index.
Intervals come from 1,000 bootstrap samples of codes.

--- page 2 of 3 ---
Journal of Applied Inventory Studies 16(4), 2020
Pruett, Nakagawa and Bell
389
The simulation uses actual lead times where a purchase order could be matched to the code and the
contract lead time elsewhere. Matched orders covered 71% of replenishments.
4. Results
Table 2. Stock needed for 95.0% achieved line fill (SES with Normal = 100)
Forecast
Normal
Poisson
Neg. binomial
SES
100.0
97.2
92.9
Croston
99.6
97.0
93.1
SBA
97.1
94.5
90.4
TSB
97.4
94.7
90.7
Average stock value over 48 months. 95% interval for SBA with negative binomial: 89.0 to 91.9. Interval for the
difference between SBA and TSB with negative binomial: −0.9 to +0.4.
SBA with negative binomial has the lowest stock at 90.4 (Table 2). This is 9.6% below present
practice. TSB is close behind at 90.7. Croston’s method is nearly level with SES in all three columns.
The Poisson distribution needs a target above 98% to reach 95.0% line fill, which a planner would
find hard to accept.
The order of the methods is the same for each type of station. The saving from SBA with negative
binomial is 10.1% for steam stations, 9.2% for combined cycle and 7.8% for hydroelectric.
Table 3. Stock index at other levels of achieved line fill
Achieved line fill
SES / Normal
SBA / NB
TSB / NB
90.0%
70.9
64.9
65.0
92.5%
82.8
75.2
75.4
95.0%
100.0
90.4
90.7
97.5%
131.4
117.6
118.2
SES with Normal at 95.0% = 100.
Table 3 shows that the saving varies little with the service level, from 8.5% at 90.0% line fill to
10.5% at 97.5%.
5. Discussion
Our saving is smaller than that of Harlow and Venkataraman (2015). Differences of industry and
demand are the likely cause, since the methods are close to identical. It remains worthwhile. For the
codes in this study it is equal to $1.9 million.
We recommend that utilities adopt SBA. It is simple, has been in the literature since 2001 and gives
the lowest stock in each of the three columns of Table 2. Most current maintenance systems offer a
negative binomial option, which should be selected with it.
Stations were neither opened nor closed in the test period. Demand was steady overall. We make no
claim for items in decline. Nor do our results speak for items with too little demand to enter the study,
which in this company are the majority.
6. Conclusion
SBA with a negative binomial distribution reduced stock by 9.6% at unchanged line fill for 2,964
spare parts at an electric utility. Adoption of SBA can be recommended to the industry.
References
Croston, J.D. (1972). Forecasting and stock control for intermittent demands. Operational Research Quarterly, 23(3),
289–303.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2), 141–143.
Syntetos, A.A., Boylan, J.E. (2001). On the bias of intermittent demand estimates. International Journal of Production
Economics, 71(1–3), 457–466.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of intermittent demand estimates. International Journal of
Forecasting, 21(2), 303–314.

--- page 3 of 3 ---
Journal of Applied Inventory Studies 16(4), 2020
Pruett, Nakagawa and Bell
390
Teunter, R.H., Syntetos, A.A., Babai, M.Z. (2011). Intermittent demand: Linking forecasting to inventory
obsolescence. European Journal of Operational Research, 214(3), 606–615.
Turrini, L., Meissner, J. (2019). Spare parts inventory management: New evidence from distribution fitting. European
Journal of Operational Research, 273(1), 118–130.
```

## 07\_Rasmussen\_Idowu\_2022.pdf

[Open the file](inputs/07_Rasmussen_Idowu_2022.pdf) · PDF, 160 KB

```
--- page 1 of 3 ---
Practice of Operations 13(1), 2022
Case report
19
From simulation to storeroom: two years with intermittent
demand methods at a chemicals producer
Ellen Rasmussen and Femi Idowu
Rasmussen: Department of Production, Aarsholm University. Idowu: materials manager at the company described.
Abstract. Many papers simulate the benefit of intermittent demand methods. Few report what
happens when a company uses them. We describe their introduction at three plants of a
chemicals producer. Exponential smoothing and Normal safety stocks were replaced by the
Syntetos–Boylan approximation and a negative binomial distribution for 6,120 stock codes.
In-scope stock fell by 9.2% in twelve months and by 16.9% in two years, more than the
11.8% the simulation had promised. Line fill did not change. The study shows that the
savings reported in the literature can be achieved, and exceeded, in practice.
Keywords: implementation; case study; chemical industry; spare parts; inventory reduction
1. Background
The company makes coatings intermediates and solvents at five plants in northern Europe. Each
plant has its own storeroom. All use one maintenance system, in which slow-moving parts were
planned by exponential smoothing with a Normal safety stock and a monthly review. In 2017 the
first author and the materials department carried out a simulation on four years of data. It showed
11.8% less stock at the same achieved line fill, 95%, if the Syntetos–Boylan approximation (SBA)
and a negative binomial distribution were used.
Management agreed to a trial at three plants. The new settings went live there on 1 January 2018.
They were extended to the remaining two plants in 2020, after the period described here.
Reports of this kind are scarce. Simulations assume that each part starts at its calculated level and
that calculated orders are placed. Neither is true of a storeroom. We wanted to see how much this
matters.
2. What was done
Codes were in scope if they had demand in at least four of the previous 48 months and were not
insurance spares. There were 6,120 at the three plants, with a value of $18.42 million at the start,
and 3,480 at the other two plants, with a value of $11.06 million. (Values have been converted at a
fixed rate.) The same rule was used for both groups. The list of codes was frozen at the start.
Planners at the three plants had two half-day sessions. They could override a calculated level if they
gave a reason. In the first six months they overrode 22% of reductions and 6% of increases. By the
end of the second year the figures were 9% and 5%. The most common reason was that the part had
been needed urgently at some time in the past.
Stock above the new level was not sold or scrapped as part of the trial. It was left to be used up. At
the start of the trial 58% of in-scope codes were above their new order-up-to level.
The trial was one of several changes in these years. A group-wide working-capital programme
began in late 2017 and applied to all five plants. It brought shorter supplier lead times on some
frame contracts, monthly stock targets for plant managers and a tighter rule on free-text purchases.
It ended in December 2019.

--- page 2 of 3 ---
Practice of Operations 13(1), 2022
Rasmussen and Idowu
20
3. Results
Table 1. In-scope stock value and line fill
Months after the
change
Three plants, $
million
Index
Line fill
Other two plants, $
million
Index
Line fill
0
18.42
100.0
94.8%
11.06
100.0
94.6%
6
17.66
95.9
94.7%
10.84
98.0
94.7%
12
16.73
90.8
94.9%
10.54
95.3
94.5%
18
15.95
86.6
94.8%
10.25
92.7
94.6%
24
15.31
83.1
94.9%
10.02
90.6
94.6%
Month-end values at constant standard cost. Line fill is for the preceding six months; the first row is for the six months
before the change.
Figure 1. In-scope stock value at the five plants
Stock at the three plants fell from $18.42 million to $16.73 million after twelve months and $15.31
million after twenty-four, a reduction of 9.2% and 16.9% (Table 1, Figure 1). Line fill stayed
between 94.7% and 94.9%. Emergency purchases did not rise. The reduction at two years is well
above the 11.8% in the simulation.
The reduction was slow at first. Orders stopped at once for parts above their new level, but stock
falls only when someone draws a part. Many of these parts are drawn once a year or less. Codes
with six or more demand months in four years gave 71% of the reduction in the first year.
All three plants contributed. The reduction at two years was 15.2% at the smallest and 18.0% at the
largest. It was also visible in inbound goods: the number of replenishment orders for in-scope codes
was 31% lower in the first year than in the year before.
3.1 What the planners said
We interviewed seven planners and two storeroom supervisors after eighteen months. They found
the new levels reasonable for most parts. Their complaints concerned parts for equipment about to
be replaced, where the system went on suggesting orders after the last job had been done. At one
plant a solvent unit had closed in month seven. Planners there blocked its 140 codes by hand.
They also said that they trusted the calculation more once they had seen it raise some levels. A
method that only ever lowers stock looks like a budget cut.
4. Discussion
The results answer a doubt often heard from materials managers, that savings on paper never reach
the storeroom. Here they did. Two years after the change the company held $3.1 million less stock
in the codes concerned, with service unchanged.
The stock at the two other plants also fell in the period, as Table 1 shows. They carried on with the
earlier method until 2020. The working-capital programme and the plant managers’ targets are

--- page 3 of 3 ---
Practice of Operations 13(1), 2022
Rasmussen and Idowu
21
likely to have played a part there.
We draw three lessons. Begin with codes that have enough demand to calculate with. Let planners
override, and count the overrides. Tell finance that the reduction takes years.
5. Conclusion
Intermittent demand methods reduced in-scope stock by 16.9% in two years at three chemical
plants. We encourage other companies to publish their results, whatever they show.
References
Croston, J.D. (1972). Forecasting and stock control for intermittent demands. Operational Research Quarterly,
23(3), 289–303.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2), 141–143.
Lindqvist, A., Aboagye, K. (2019). Stock control for extremely intermittent demand: a large-scale study of
aftermarket parts. Nordic Journal of Supply Chain Analytics, 7(3), 201–203.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of intermittent demand estimates. International Journal of
Forecasting, 21(2), 303–314.
Teunter, R.H., Duncan, L. (2009). Forecasting intermittent demand: a comparative study. Journal of the
Operational Research Society, 60(3), 321–329.
```

## 08\_Morrow\_Achterberg\_2017.pdf

[Open the file](inputs/08_Morrow_Achterberg_2017.pdf) · PDF, 92 KB

```
--- page 1 of 2 ---
Maintenance Logistics Review, Vol. 23, No. 2 (2017)
Research article
117
Forecasting spares demand when the fleet is going
away
Declan Morrow and Joost Achterberg
Morrow: Rail Asset Research Unit, University of West Pennmoor. Achterberg: Transport Logistics Group, Maasveld.
Abstract. Croston’s method and its variants revise a forecast only when a part is demanded.
Teunter, Syntetos and Babai proposed a method (TSB) that revises it every period. We compare TSB
with the Syntetos–Boylan approximation (SBA) on 3,310 spare parts of a passenger rail operator that
withdrew one of its five fleets. At equal achieved line fill TSB needs 3.6% less stock overall. Savings
for parts of the withdrawn fleet are much larger. SBA remains marginally better for parts in steady
use.
Keywords: obsolescence, spare parts, TSB, rolling stock, intermittent demand
Introduction
Rolling stock is kept for decades and then withdrawn in a few months. The parts store is the last to hear.
Stock bought for a fleet in service stays on the shelf after the last unit has gone to the breaker, and is then
written off.
Forecasting methods used for such parts differ in how they react. SBA holds its forecast constant between
demands (Syntetos and Boylan 2005). TSB smooths the probability of a demand in each period, so the
forecast falls a little in every month without one (Teunter et al. 2011). The authors of TSB put it forward
with obsolescence in mind. Tests on real data are few.
An operator’s decision to withdraw a fleet gave us such a test. We ask what each method would have held
before, during and after the withdrawal, and what it costs to use TSB for parts that are not affected.
Data
The operator runs commuter and regional services with five fleets. It withdrew the oldest, 42 four-car
units, between March 2012 and February 2013. We have monthly demand from January 2006 to December
2014 for 3,310 spare parts with three or more demand months in the first 36. Of these, 626 fit only the
withdrawn fleet. The other 2,684 fit one or more of the remaining four.
Table 1. The parts
Withdrawn fleet
Other fleets
Parts
626
2,684
Mean demand interval, months, 2006–2011
7.3
7.1
Mean demand size
2.2
2.4
Mean lead time, months
5.2
4.6
Average stock with SBA, 2009–2014, $ million
1.86
7.92
Converted from local currency at the 2014 average rate.
Method
Both methods use a negative binomial distribution, a monthly review and an order-up-to level over lead
time plus review month. The smoothing constant is 0.10 for demand size, for the interval in SBA and for
the probability in TSB. The years 2006 to 2008 are used to start the methods and 2009 to 2014 to compare
them.
The target was adjusted for each method and each of the two groups of parts, so that achieved line fill is
95.0% in all four cases. Neither method was told of the withdrawal. The operator in fact reviewed the
parts by hand in 2012 and stopped buying about half of them. We leave this out of the simulation.

--- page 2 of 2 ---
Maintenance Logistics Review, Vol. 23, No. 2 (2017)
Morrow and Achterberg
118
Results
Table 2. Average stock at 95.0% achieved line fill, 2009–2014, $ million
SBA
TSB
Change
Withdrawn fleet (626 parts)
1.86
1.47
−21.0%
Other fleets (2,684 parts)
7.92
7.96
+0.5%
All (3,310 parts)
9.78
9.43
−3.6%
TSB holds about 21% less stock for parts of the withdrawn fleet over the six years (Table 2). The two
methods are alike until mid-2012. They part as demand thins out. By December 2014, almost two years
after the last unit left, SBA still had stock worth $0.71 million for a fleet that no longer existed, and TSB
$0.47 million. Both had stock left because parts had been bought before the withdrawal.
For other fleets TSB needs 0.5% more stock than SBA. Its forecast moves in every period, which adds a
little noise and so a little safety stock.
Table 3. Stock still held for the withdrawn fleet, $ million
At year end
SBA
TSB
2011
1.94
1.96
2012
1.83
1.42
2013
1.02
0.66
2014
0.71
0.47
The last unit was withdrawn in February 2013.
SBA continued to place orders for 88 of the 626 parts after the final withdrawal. In each case a late
demand, often a single unit for a retained spare vehicle, had brought the stock below its level. TSB did so
for 19.
Discussion
Which method to use depends on what the store holds. SBA is enough where equipment is stable. TSB is
worth having where it is not. The gain we find for declining parts depends on the speed of the withdrawal
and on the smoothing constant. A higher constant reacts sooner and costs more on steady parts.
Neither replaces a phone call. A planner who knows the date of a withdrawal can set a final order and do
better than any method that has to infer it from silence. In a store with several thousand parts this is
seldom done for all of them.
Conclusion
TSB reduced average stock by 21% for parts of a fleet being withdrawn and increased it by 0.5% for other
parts, at equal line fill. Operators should take the age of their equipment into account when they choose a
method.
References
Croston, J.D. (1972). Forecasting and stock control for intermittent demands. Operational Research Quarterly, 23(3), 289–303.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2), 141–143.
Syntetos, A.A., Boylan, J.E. (2005). The accuracy of intermittent demand estimates. International Journal of Forecasting,
21(2), 303–314.
Teunter, R.H., Duncan, L. (2009). Forecasting intermittent demand: a comparative study. Journal of the Operational
Research Society, 60(3), 321–329.
Teunter, R.H., Syntetos, A.A., Babai, M.Z. (2011). Intermittent demand: Linking forecasting to inventory obsolescence.
European Journal of Operational Research, 214(3), 606–615.
```

## 09\_Cordant\_white\_paper\_2026.pdf

[Open the file](inputs/09_Cordant_white_paper_2026.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
CORDANT PARTS ANALYTICS
White paper
© 2026 Cordant Parts Analytics. Cordant Optimize is a trademark of Cordant Parts Analytics.
1
28% less slow-moving inventory.
The research is in.
A Cordant Parts Analytics white paper
Prepared for Tunica Bend Chemical Company, May 2026. Ref. CPA-WP-26-017
Abstract. Slow-moving spares tie up cash for years. Independent research now agrees that
most of it does not need to be there. This paper brings the evidence together and shows what
it means for an operator with four sites and about $80 million in slow-moving stock: $22
million in cash, released in the first year.
Keywords: Cordant Optimize · slow movers · working capital
The problem every storeroom has
Walk down any aisle of a plant storeroom and look at the dust. Seven out of ten items have not
moved this year. They were bought for good reasons, at levels set by software written for toilet
paper and light bulbs. Nobody has gone back to check.
That is no one’s fault. Standard planning tools use averages and bell curves. Demand for a
mechanical seal is neither. The result is stock you pay for, insure, count and eventually scrap.
What the research says
Five strands of evidence point the same way.
Evidence at a glance
Source
Parts studied
Stock reduction
Cordant refining benchmark, 2019
5,214
28%
Castellanos et al., 2024 (machine learning)
22,615
31%
Lindqvist and Aboagye, 2019 (“extremely intermittent” parts)
18,240
24%
Whitcombe and Durand, 2022 (review of eleven studies)
70,058
20%
Harlow and Venkataraman, 2015 (refinery)
4,871
17%
More than 120,000 parts in total.
These are independent teams in different countries and industries. Not one found an increase.
Our refining benchmark
In 2019 we worked with a three-site Gulf Coast refiner on its slow-moving planning group: 5,214
stock codes and 84 months of issue history. We compared the stock on the shelf on the day of the
study with the level calculated by Cordant Optimize at a 95% service setting. Calculated stock was
28% lower. The refiner gave permission to share the result without its name.
Why Cordant Optimize gets more
• Better forecasts. Our engine starts from Croston’s method, the standard for intermittent
demand, and adds a machine learning layer tuned to the lowest mean absolute error. In our tests
it cuts forecast error by a third.
• The right service setting for each part. Planners choose a setting from 80% to 99.9%. Cordant
does the rest.
• Always on. Levels are recalculated every night and passed to your planning system.

--- page 2 of 2 ---
CORDANT PARTS ANALYTICS
28% less slow-moving inventory
© 2026 Cordant Parts Analytics. Cordant Optimize is a trademark of Cordant Parts Analytics.
2
What it means for you
At the end of March 2026 you reported about $80 million in slow-moving stock across Baton Rouge,
Plaquemine, Geismar and Lake Charles. Applying our benchmark:
Your opportunity
Slow-moving stock
$80 million
Benchmark reduction
28%
Cash released in year one
$22 million
Carrying cost avoided each year at 20%
$4.5 million
Cordant Optimize, annual subscription
$640,000
Estimate based on information supplied by the client. Actual results may vary.
In their words
“We took 19% out of slow movers in the first year and the planners got their Fridays back.”
Materials director, specialty chemicals company, 2024 customer
Next steps
A 12-week onboarding gets all four sites live before your system upgrade. Pricing in this paper is
held until August 31, 2026.
Sources
Castellanos, R., Nwosu, I., Brandt, H. (2024). Computational Operations Letters, 9, 58–60.
Harlow, P.J., Venkataraman, S. (2015). Forecasting and stock control for slow-moving refinery spares: an empirical
comparison. Journal of Applied Inventory Studies, 11(2), 141–143.
Lindqvist, A., Aboagye, K. (2019). Stock control for extremely intermittent demand: a large-scale study of
aftermarket parts. Nordic Journal of Supply Chain Analytics, 7(3), 201–203.
Whitcombe, H., Durand, M. (2022). International Review of Operations Practice, 18(4), 377–379.
Cordant Parts Analytics (2019). Slow-moving spares benchmark: refining. Industry report.
```

## MM-PR-214\_Slow\_Mover\_Planning\_Rev6.docx

[Open the file](inputs/MM-PR-214_Slow_Mover_Planning_Rev6.docx) · Word document, 39 KB

#### Planning of slow-moving MRO materials

| **Document**    | **Owner**                       | **Approved by**                | **Effective** |
|-----------------|---------------------------------|--------------------------------|---------------|
| MM-PR-214 Rev 6 | Crystal Fernandez, MRO Planning | Terrence Rios, VP Supply Chain | March 3, 2025 |

##### 1. Purpose and scope

This procedure sets out how slow-moving maintenance, repair and operating (MRO) materials are planned at the Baton Rouge, Plaquemine, Geismar and Lake Charles sites. It applies to stocked materials in planning profile SM01. Fast movers (profile FM01), catalysts, and project materials held for a capital job are covered by other procedures.

##### 2. What counts as a slow mover

A material is planned in SM01 if it had an issue in no more than 30 of the last 60 months. Profile assignment is refreshed each January and July. New materials stay in their assigned profile for 24 months whatever their usage.

##### 3. Planning classes

Every SM01 material has one of two classes.

| **Class**         | **Used for**                                                                                                          | **How the stock level is set**                                                                                                                                                  |
|-------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| I, insurance      | Parts held against a failure that would stop or curtail a unit, with long replacement time. Usually no regular usage. | Quantity set by Reliability Engineering from a criticality review and entered by hand. Reviewed every three years or on change of service. The planning run does not change it. |
| D, demand planned | All other SM01 materials.                                                                                             | Order-up-to level calculated by the monthly planning run from usage history (section 4).                                                                                        |

##### 4. Calculation for class D

The planning run takes place on the first working day of each month.

| **Setting**         | **Value**                                                    |
|---------------------|--------------------------------------------------------------|
| Forecast            | Single exponential smoothing, constant 0.15, updated monthly |
| Demand distribution | Normal, variance from smoothed squared forecast error        |
| Period covered      | Replenishment lead time plus one month                       |
| Target              | 95% probability of no stockout in a replenishment cycle      |
| Rounding            | Up to whole units. Minimum level 1 for criticality A and B   |
| Override            | MRO planner, with reason code                                |

Forecast, distribution and target are settings of the planning profile. They apply to every class D material in the profile. Only the override is set by material.

##### 5. Service measure

Service is measured as line fill: the share of reservation lines issued in full from the shelf on the date required. It is reported monthly for class D in total and by site. The goal is 95%. For the twelve months ended December 2024 the result was 95.1%.

##### 6. Surplus and disposal

Stock above the order-up-to level is left to be consumed. It is not returned or sold unless a disposal request (form MM-F-031) is approved by the owning unit and Finance. Write-offs are charged to the owning unit. When a unit is to be retired, the unit manager and MRO Planning agree a list of materials for transfer, last purchase or disposal no later than 90 days after the final shutdown.

##### 7. Responsibilities

| **Role**                 | **Does what**                                                      |
|--------------------------|--------------------------------------------------------------------|
| MRO Planning             | Runs the monthly calculation, reviews exceptions, keeps settings   |
| Reliability Engineering  | Sets class I quantities and equipment criticality                  |
| Storeroom Operations     | Reports line fill, counts stock, processes disposal                |
| Finance, Working Capital | Reports total SM01 balance, classes I and D together, at month end |

##### Revision history

| **Rev** | **Date**   | **Change**                                                             |
|---------|------------|------------------------------------------------------------------------|
| 6       | 03/03/2025 | Section 6 reworded. Line fill definition aligned with site dashboards. |
| 5       | 08/15/2022 | Lake Charles added.                                                    |
| 4       | 02/10/2020 | Minimum level of 1 limited to criticality A and B.                     |

## RE\_Cordant\_and\_the\_slow\_movers.eml

[Open the file](inputs/RE_Cordant_and_the_slow_movers.eml) · email, 4 KB

```
From: Debra Nichols <debra.nichols@tunicabendchem.com>
To: Kai Rice <kai.rice@tunicabendchem.com>
Cc: Randy Medina <randy.medina@tunicabendchem.com>, <>
Date: Mon, 13 Jul 2026 16:42:10 -0500
Subject: RE: RE: Cordant and the slow movers

Thanks all, that helps. Kai, I'll put a ticket in so this gets a proper read. Steering committee is Thursday the 30th and I want the number in my slide to be one I can still defend next year.

Debra


-----Original Message-----
From: Kai Rice
Sent: Monday, July 13, 2026 2:05 PM
To: Debra Nichols
Cc: Randy Medina; Omar Rojas; Deepa Price
Subject: RE: RE: Cordant and the slow movers

Happy to have someone on my team take it.

One thing on the system side. The maintenance system upgrade already comes with the methods these papers talk about, so we don't have to buy anything to use them. The forecast menu is exponential smoothing, Croston, SBA or TSB. The distribution menu is Normal, Poisson or negative binomial. It works the way it does today: you pick one of each for the whole SM01 profile and every class D part gets it. We asked about splitting the profile and the integrator said not in this release.

Settings freeze on August 14. Go-live is January 4, 2027.

Kai


-----Original Message-----
From: Randy Medina
Sent: Monday, July 13, 2026 11:31 AM
To: Debra Nichols; Kai Rice
Cc: Omar Rojas; Deepa Price
Subject: RE: Cordant and the slow movers

Debra,

From my side, I book what comes off the balance sheet. I track one line for this, total slow-moving inventory, all four sites, everything in SM01. It was $80.1 million at the end of June. Whatever you commit to gets taken out of the 2027 year-end target for that line, so please give me the number as of December 31, 2027. If there is more to come after that I'd like to know, but I can't count it.

Cordant has $22 million in the first year. That would be the biggest working capital item in the company.

Randy


-----Original Message-----
From: Deepa Price
Sent: Monday, July 13, 2026 10:12 AM
To: Debra Nichols
Cc: Kai Rice; Randy Medina; Omar Rojas
Subject: RE: Cordant and the slow movers

No objection from Reliability as long as nobody touches the insurance spares. We finished the criticality review in April and those quantities stand.

Also, so it's on everyone's radar, the EDC unit at Plaquemine shuts down for good at the end of June 2027. VCM will run on purchased EDC after that. We're already deferring work there, so parts usage is going to tail off from about now. The other units have no closures planned through 2030.

Deepa


-----Original Message-----
From: Omar Rojas
Sent: Monday, July 13, 2026 9:20 AM
To: Debra Nichols; Kai Rice
Cc: Randy Medina; Deepa Price
Subject: RE: Cordant and the slow movers

I sent Kai the June extract. Every part in the profile with the issue counts.

Line fill is running 95.0 for the last twelve months. Maintenance got used to that and I'm not going back to them with less. If the stock goes down, fill has to stay put.

Omar


-----Original Message-----
From: Debra Nichols
Sent: Monday, July 13, 2026 8:37 AM
To: Kai Rice; Randy Medina; Omar Rojas; Deepa Price
Subject: Cordant and the slow movers

Morning,

Cordant were in on Thursday. They say the research shows 28% off slow-moving stock and they've put that in writing, see attached. They want an answer by the end of August.

Before I take anything to the steering committee, what do I need to know from each of you?

Debra
```

## slow\_mover\_extract\_2026-06.xlsx

[Open the file](inputs/slow_mover_extract_2026-06.xlsx) · Excel workbook, 863 KB

**Sheet: About**

| Slow-mover extract, all plants |   |
|---|---|
| Run by | O. Rojas, MRO Materials |
| Stock as of | 06/30/2026 |
| Issue history | July 2021 to June 2026, 60 months |
| Selection | Planning profile SM01, valuated stock and zero stock, excl. deletion-flagged |
| Lines | 9486 |
| Total value USD | 80,100,645.36 |
| Field | Meaning |
| Plant | 1100 Baton Rouge, 1200 Plaquemine, 1300 Geismar, 1400 Lake Charles |
| Unit | Process unit the part is tied to in the equipment BOM. SHARED = more than one unit |
| Plan class | I = insurance spare, D = demand planned. See MM-PR-214 |
| Crit | Equipment criticality, A high to C low |
| MAP USD | Moving average price |
| Repl LT days | Contract lead time, or average of last three POs |
| Issue months L12 / L36 / L60 | Number of calendar months with at least one issue in the last 12, 36 and 60 months, net of returns |
| Avg qty per issue month L60 | Average quantity in months with an issue |
| CV2 qty L60 | Squared coefficient of variation of the quantity in months with an issue. Blank if fewer than two |
| Last issue | Date of most recent issue in the 60 months. Blank if none |

**Sheet: MB52\_SLOW**

| Material | Description | Plant | Storeroom | Unit | Plan class | Crit | UoM | MAP USD | On hand | Value USD | Repl LT days | Issue months L12 | Issue months L36 | Issue months L60 | Avg qty per issue month L60 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4100206 | GEARBOX,COOLING TWR,8.6:1 | 1100 | BR02 | BTR-PE1 | I | A | EA | 24178.6 | 1 | 24178.6 | 158 | 0 | 0 | 0 |   |
| 4100305 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1400 | LC01 | LKC-CHL | D | B | EA | 2985.56 | 2 | 5971.12 | 86 | 0 | 0 | 0 |   |
| 4100388 | ELEMENT,FILTER,5MIC,SS | 1300 | GE01 | GEI-GLY | D | A | EA | 146.63 | 1 | 146.63 | 66 | 1 | 4 | 5 | 1.8 |
| 4100421 | VALVE,GATE,1-1/2IN,600#,CS,RF | 1300 | GE01 | GEI-GLY | D | B | EA | 1218.82 | 4 | 4875.28 | 119 | 1 | 3 | 3 | 2.33 |
| 4100617 | POSITIONER,VALVE,DIGITAL,HART,ORION | 1300 | GE01 | GEI-UTL | D | B | EA | 1634.74 | 2 | 3269.48 | 52 | 1 | 7 | 12 | 1.5 |
| 4100638 | GASKET,SPIRAL WND,3IN,600#,316SS/FG | 1400 | LC01 | LKC-UTL | D | C | EA | 44.87 | 6 | 269.22 | 96 | 2 | 4 | 14 | 1.93 |
| 4100694 | POSITIONER,VALVE,DIGITAL,HART,FLOWMARK | 1400 | LC01 | LKC-UTL | D | C | EA | 2751.62 | 3 | 8254.86 | 80 | 0 | 2 | 4 | 1.5 |
| 4100763 | ROTOR ASSY,COMPRESSOR,STG 3 | 1200 | PQ01 | PLQ-EDC | I | A | EA | 127721 | 1 | 127721 | 321 | 0 | 0 | 0 |   |
| 4100979 | RUPTURE DISC,12IN,400PSIG,316SS | 1400 | LC01 | LKC-UTL | D | A | EA | 1787.36 | 10 | 17873.6 | 89 | 6 | 15 | 23 | 1.83 |
| 4101008 | SLEEVE,SHAFT,PUMP,HAST C,FLOWMARK | 1300 | GE01 | GEI-AMN | D | C | EA | 2186.53 | 3 | 6559.59 | 85 | 3 | 6 | 11 | 1.82 |
| 4101020 | TRANSMITTER,PRESS,0-100PSI,HART | 1300 | GE01 | GEI-GLY | D | B | EA | 1256.34 | 3 | 3769.02 | 32 | 0 | 0 | 0 |   |
| 4101105 | SLEEVE,SHAFT,PUMP,316SS,ORION | 1200 | PQ01 | PLQ-EDC | D | A | EA | 1409.54 | 3 | 4228.62 | 50 | 0 | 3 | 5 | 1.8 |
| 4101111 | TRANSMITTER,PRESS,0-100PSI,HART | 1200 | PQ01 | PLQ-UTL | D | C | EA | 3051.01 | 2 | 6102.02 | 55 | 1 | 1 | 1 | 1 |
| 4101167 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1100 | BR01 | BTR-PE1 | D | C | EA | 2337.12 | 2 | 4674.24 | 45 | 1 | 1 | 1 | 2 |
| 4102074 | VALVE,CONTROL,1-1/2IN,150#,W/ACTR | 1100 | BR02 | SHARED | I | A | EA | 7893.96 | 1 | 7893.96 | 116 | 0 | 0 | 0 |   |
| 4102309 | COUPLING,DISC PACK,SIZE 225 | 1200 | PQ01 | SHARED | D | C | EA | 853.29 | 3 | 2559.87 | 90 | 0 | 0 | 2 | 1 |
| 4102318 | ROTOR ASSY,COMPRESSOR,STG 1 | 1200 | PQ01 | PLQ-EDC | I | A | EA | 68222.7 | 1 | 68222.7 | 315 | 0 | 0 | 0 |   |
| 4102319 | CONTACTOR,SIZE 5,120V | 1300 | GE01 | GEI-UTL | D | C | EA | 417.23 | 10 | 4172.3 | 30 | 1 | 5 | 7 | 7.14 |
| 4102406 | CARD,DCS,CONTROLLER,RED,DELTEC | 1100 | BR01 | BTR-UTL | I | A | EA | 7315.21 | 1 | 7315.21 | 282 | 0 | 0 | 1 | 1 |
| 4102565 | VALVE,GATE,12IN,150#,CS,RF | 1400 | LC01 | LKC-CHL | D | C | EA | 1931.27 | 2 | 3862.54 | 138 | 1 | 3 | 3 | 1.67 |
| 4102752 | SLEEVE,SHAFT,PUMP,HAST C,ORION | 1300 | GE01 | GEI-GLY | D | C | EA | 1103.7 | 5 | 5518.5 | 49 | 0 | 1 | 2 | 1.5 |
| 4103024 | SLEEVE,SHAFT,PUMP,316SS,ORION | 1200 | PQ01 | SHARED | D | C | EA | 1053.45 | 2 | 2106.9 | 120 | 0 | 0 | 2 | 1 |
| 4103059 | O-RING KIT,EPDM,PUMP,PRECISE | 1400 | LC01 | SHARED | D | C | KT | 302.46 | 3 | 907.38 | 82 | 0 | 2 | 6 | 1.33 |
| 4103227 | TRANSMITTER,PRESS,0-3000PSI,HART | 1100 | BR01 | BTR-PE1 | D | B | EA | 1195.55 | 8 | 9564.4 | 95 | 1 | 2 | 7 | 1.71 |
| 4103262 | VALVE,BALL,4IN,600#,316SS,FP | 1300 | GE01 | GEI-GLY | D | C | EA | 410.34 | 2 | 820.68 | 53 | 0 | 0 | 0 |   |
| 4103276 | RUPTURE DISC,4IN,250PSIG,TANTALUM | 1300 | GE01 | GEI-AMN | D | C | EA | 1813.04 | 4 | 7252.16 | 42 | 1 | 2 | 4 | 2.75 |
| 4103442 | GASKET,SPIRAL WND,8IN,600#,316SS/FG | 1100 | BR02 | BTR-UTL | D | C | EA | 20.87 | 2 | 41.74 | 79 | 0 | 0 | 0 |   |
| 4103448 | O-RING KIT,EPDM,PUMP,DELTEC | 1100 | BR02 | SHARED | D | C | KT | 282.83 | 5 | 1414.15 | 102 | 0 | 2 | 2 | 3 |
| 4103556 | O-RING KIT,KALREZ,PUMP,HYDRAMAX | 1100 | BR02 | BTR-PE1 | D | B | KT | 148.9 | 3 | 446.7 | 130 | 0 | 0 | 0 |   |
| 4103581 | O-RING KIT,KALREZ,PUMP,VERSA | 1100 | BR01 | BTR-CRK | D | C | KT | 492.22 | 4 | 1968.88 | 124 | 1 | 1 | 1 | 1 |
| 4103648 | BEARING,ROLLER,NU320 | 1300 | GE01 | GEI-AMN | D | C | EA | 2321.61 | 3 | 6964.83 | 86 | 3 | 10 | 14 | 1.5 |
| 4103684 | VALVE,BALL,1IN,300#,316SS,FP | 1100 | BR02 | BTR-CRK | D | B | EA | 1780.45 | 2 | 3560.9 | 83 | 3 | 7 | 8 | 1.38 |
| 4103798 | CONTACTOR,SIZE 2,120V | 1100 | BR01 | BTR-PE1 | D | B | EA | 1807 | 3 | 5421 | 107 | 0 | 0 | 0 |   |
| 4103819 | ELEMENT,FILTER,25MIC,GF | 1100 | BR01 | BTR-CRK | D | C | EA | 34.36 | 2 | 68.72 | 95 | 0 | 0 | 0 |   |
| 4103861 | SHAFT,PUMP,17-4PH,ORION | 1100 | BR01 | BTR-UTL | I | A | EA | 3037.86 | 2 | 6075.72 | 45 | 0 | 0 | 1 | 1 |
| 4103884 | IMPELLER,PUMP,15.5IN,CD4MCU | 1100 | BR01 | BTR-CRK | I | A | EA | 7130.09 | 3 | 21390.3 | 155 | 0 | 0 | 1 | 1 |
| 4104066 | VALVE,GATE,1IN,600#,CS,RF | 1400 | LC01 | LKC-CHL | D | B | EA | 737.15 | 3 | 2211.45 | 106 | 1 | 4 | 4 | 1.5 |
| 4104306 | RUPTURE DISC,2IN,150PSIG,TANTALUM | 1400 | LC01 | LKC-SOL | D | C | EA | 1625.09 | 3 | 4875.27 | 82 | 7 | 18 | 26 | 2.12 |
| 4104340 | GASKET,SPIRAL WND,3IN,150#,316SS/FG | 1100 | BR01 | BTR-CRK | D | C | EA | 45.12 | 4 | 180.48 | 122 | 0 | 0 | 0 |   |
| 4104523 | O-RING KIT,VITON,PUMP,FLOWMARK | 1100 | BR01 | BTR-UTL | D | C | KT | 68.31 | 3 | 204.93 | 244 | 0 | 3 | 7 | 1.29 |
| 4104561 | CONTACTOR,SIZE 4,480V | 1100 | BR02 | BTR-PE1 | D | B | EA | 3751.02 | 5 | 18755.1 | 44 | 0 | 0 | 0 |   |
| 4104586 | GASKET,SPIRAL WND,1-1/2IN,300#,316SS/FG | 1200 | PQ01 | PLQ-EDC | D | C | EA | 32.7 | 3 | 98.1 | 77 | 1 | 7 | 9 | 1.33 |
| 4104678 | RUPTURE DISC,12IN,150PSIG,INCONEL | 1300 | GE01 | GEI-AMN | D | C | EA | 609.76 | 2 | 1219.52 | 83 | 2 | 2 | 5 | 2.4 |
| 4104790 | CARD,DCS,CONTROLLER,RED,FLOWMARK | 1400 | LC01 | LKC-UTL | I | A | EA | 2881.26 | 2 | 5762.52 | 251 | 0 | 0 | 1 | 1 |
| 4104801 | VALVE,BALL,12IN,300#,316SS,FP | 1100 | BR02 | BTR-CRK | D | B | EA | 1833.16 | 9 | 16498.4 | 79 | 1 | 2 | 4 | 2.75 |
| 4104847 | BEARING,BALL,7311-2RS | 1100 | BR02 | BTR-PE1 | D | B | EA | 194.35 | 5 | 971.75 | 41 | 0 | 0 | 1 | 2 |
| 4104899 | SLEEVE,SHAFT,PUMP,CD4MCU,HYDRAMAX | 1100 | BR01 | BTR-UTL | D | A | EA | 1320.91 | 5 | 6604.55 | 88 | 2 | 4 | 6 | 3.67 |
| 4105028 | RUPTURE DISC,1IN,75PSIG,316SS | 1100 | BR01 | BTR-UTL | D | C | EA | 631.65 | 1 | 631.65 | 140 | 0 | 0 | 0 |   |
| 4105152 | CONTACTOR,SIZE 2,120V | 1200 | PQ01 | PLQ-EDC | D | C | EA | 1025.31 | 3 | 3075.93 | 294 | 1 | 3 | 4 | 1.5 |
| 4105203 | BEARING,BALL,7311-BECBM | 1100 | BR01 | BTR-PE1 | D | B | EA | 134.48 | 4 | 537.92 | 133 | 0 | 1 | 1 | 1 |
| 4105266 | O-RING KIT,EPDM,PUMP,PRECISE | 1100 | BR01 | BTR-PE1 | D | C | KT | 477.04 | 3 | 1431.12 | 130 | 2 | 5 | 8 | 1.5 |
| 4105286 | COUPLING,DISC PACK,SIZE 225 | 1300 | GE01 | GEI-AMN | D | B | EA | 1114.45 | 5 | 5572.25 | 106 | 0 | 0 | 0 |   |
| 4105294 | ELEMENT,FILTER,10MIC,SS | 1400 | LC01 | LKC-CHL | D | B | EA | 319.27 | 2 | 638.54 | 88 | 2 | 8 | 12 | 1.83 |
| 4105352 | BEARING,BALL,6205-C3 | 1100 | BR01 | BTR-CRK | D | C | EA | 118.23 | 2 | 236.46 | 95 | 0 | 0 | 2 | 3 |
| 4105680 | COUPLING,DISC PACK,SIZE 225 | 1300 | GE01 | GEI-GLY | D | B | EA | 2132.17 | 1 | 2132.17 | 94 | 1 | 4 | 7 | 1.14 |
| 4105893 | COUPLING,DISC PACK,SIZE 225 | 1200 | PQ01 | PLQ-VCM | D | B | EA | 2157.95 | 3 | 6473.85 | 129 | 0 | 1 | 1 | 1 |
| 4105940 | SEAL,MECH,CARTRIDGE,2.125IN,HYDRAMAX | 1300 | GE01 | GEI-UTL | D | C | EA | 5974.46 | 2 | 11948.9 | 183 | 0 | 1 | 1 | 2 |
| 4106133 | TRANSMITTER,PRESS,0-3000PSI,HART | 1100 | BR01 | SHARED | D | B | EA | 1888.39 | 4 | 7553.56 | 127 | 0 | 0 | 1 | 2 |
| 4106134 | POSITIONER,VALVE,DIGITAL,HART,DELTEC | 1200 | PQ01 | PLQ-EDC | D | C | EA | 2619.29 | 3 | 7857.87 | 42 | 0 | 0 | 0 |   |

… (9,427 more rows and more columns in the original file)
