# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-014\_Task2\_work\_plan.docx

[Open the file](inputs/26-014_Task2_work_plan.docx) · Word document, 40 KB

Client: Red Bud Rural Transit Alliance (six member agencies)  
Project manager: Charles Alvarez  
Task 2 lead: Malia Ferguson  
Task 2 product: Chapter 2 of the study report, “Literature Review”

#### 1. Why the Alliance is asking

All six members of the Alliance run demand-response service with a 20-minute pickup window, from 5 minutes before the scheduled time to 15 minutes after it. The Alliance board is considering a common 30-minute window, from 10 minutes before to 20 minutes after. Members hope it will let them carry more passengers on the hours they already run. Two of the members doubt that it will do anything for them, and one is worried about riders waiting outside clinics.

The study has five tasks. Task 1 (agency profiles) is finished. Task 2 is the literature review. Task 3 is a simulation model of each agency. Task 4 is rider outreach, and Task 5 is the recommendation to the board.

#### 2. The member agencies

From the Task 1 profiles. Figures are weekday averages for calendar year 2025.

| **Agency**                       | **Vehicles** | **Service area (sq mi)** | **Trips per weekday** | **Service hours per weekday** | **Mean trip length (mi)** | **Passengers per revenue hour** |
|----------------------------------|--------------|--------------------------|-----------------------|-------------------------------|---------------------------|---------------------------------|
| Canadian Forks Transit           | 34           | 318                      | 412                   | 13                            | 5.9                       | 2.71                            |
| Antelope Ridge Transit Authority | 17           | 642                      | 214                   | 12                            | 9.2                       | 2.06                            |
| Caddo Hills Transit              | 22           | 1,284                    | 268                   | 11                            | 11.4                      | 1.92                            |
| Washita Valley Public Transit    | 14           | 1,010                    | 128                   | 11                            | 13.1                      | 1.58                            |
| Boggy Creek Community Transit    | 12           | 936                      | 104                   | 10                            | 14.8                      | 1.47                            |
| Cimarron Breaks Area Transit     | 9            | 1,815                    | 71                    | 10                            | 18.6                      | 1.12                            |

All members take bookings at least one day ahead. Between 10% and 20% of trips are will-call returns from medical appointments. Canadian Forks, Antelope Ridge and Caddo Hills use automated scheduling software. The other three build manifests by hand.

#### 3. Questions for the review

1.  How much does productivity change when the pickup window is widened from 20 to 30 minutes, and how good is the evidence?

2.  What happens to riders: punctuality, waiting, time on board, no-shows and how riders feel about the change?

3.  What makes the effect larger or smaller? Density and trip length matter most to the Alliance.

4.  What can Task 3 use: a range of effects to check the model against, input values with their sources, and gaps that the model will have to cover by itself?

#### 4. Search and screening (complete)

Malia searched TRID, Scopus and Google Scholar between May 11 and May 29, 2026, for English-language work from 2010 on. The search returned 143 records. After 31 duplicates were removed, 112 titles and abstracts were screened and 23 items were read in full. Six were kept. Of the 17 set aside at full text, 8 did not compare window widths or report on riders’ response to them, 5 dealt only with route deviation or app-based on-demand service, and 4 reported results from which the effect of the window could not be separated.

The six are in the project folder. No further searching is planned.

#### 5. What to produce

- Chapter 2 as a Word document, 5 to 7 pages with its reference list. Include one table that lets a reader compare the studies side by side.

- The evidence matrix in Excel, complete for all six studies. It goes in the project file, and the Task 3 team will work from it.

The chapter has two sets of readers. Agency managers and board members will read it for the main findings, so state those first and in plain terms. The Task 3 team will use the detail. Organize it by question, not study by study. Cite by author and year, with page numbers for specific figures, and list references in APA style.

The chapter reports and weighs the evidence. It should say how far the evidence applies to each member agency, but whether the Alliance should adopt the window is left to Task 5.

#### 6. Conventions

- State every window as its total width in minutes.

- The common measure of effect is the percentage change in productivity from a 20-minute to a 30-minute window.

- State demand density in trips per square mile per service hour.

- When you give an on-time figure, say which window it was measured against.

#### 7. Schedule

- Task 2 draft to Charles Alvarez: Friday, July 17, 2026

- Task 3 model design begins: Monday, July 27, 2026

- Draft of Chapters 1 to 3 to the Alliance: Friday, August 28, 2026

## 26-014\_evidence\_matrix.xlsx

[Open the file](inputs/26-014_evidence_matrix.xlsx) · Excel workbook, 11 KB

**Sheet: Read me**

- 26-014 Pickup Window Study: evidence matrix
- Started by M. Ferguson, June 2026. Padilla &amp; Smith (2016) is entered. The other five are still to do.
- How it is set up
- Study matrix: one row for each setting a study reports separately (demand class, density, scenario). A study with one result gets one row.
- Columns J and K hold published values. Column L is the change from 20 to 30 minutes, calculated from J and K where they exist. If a study gives only a percentage or a coefficient, put the percentage in L and say in column M how it was obtained.
- Density in column H is trips per square mile per service hour. Enter it as a formula so the source numbers can be seen. Use NR where a study does not report something and the number cannot be worked out.
- Parameters: anything Task 3 could use as an input to the model. Basis is one of Measured, Estimated (from a fitted model), Assumed, or Policy. If a value was taken from an earlier study, name that study under Notes.
- Page numbers are those printed on the document.

**Sheet: Study matrix**

| Study | Setting / case | Type of evidence | Fleet (vehicles) | Mean trip length (mi) | Windows compared (total min) | Window as defined in the study | Density (trips / sq mi / service hr) | Productivity measure | Value at 20 min | Value at 30 min | Change, 20 to 30 | Uncertainty, and how the change was obtained | On-time performance (state the window) | Time on board and waiting | No-shows, complaints, rider preference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Padilla &amp; Smith (2016) | Low demand, n = 100 | Deterministic optimization, 10 synthetic instances | Not fixed; peak use reported | 6.8 | 10, 20, 30, 40, 60 | Symmetric, requested time ± Δ. Total = 2Δ, so 20 to 30 is Δ = 10 to 15 | 0.025 | Passengers per vehicle-hour, depot to depot (includes deadhead) | 1.94 | 2.06 | 0.0619 | From Table 1. Same step in hours: vehicle-hours −5.6%. Difference significant at 1% (paired t). No CI given. | Not reported (no lateness possible with fixed times) | Ride ratio (on board / direct) 1.23 to 1.28. Waiting not reported. | Not studied |
| Padilla &amp; Smith (2016) | Medium demand, n = 250 | Deterministic optimization, 10 synthetic instances | Not fixed; peak use reported | 6.8 | 10, 20, 30, 40, 60 | Symmetric, requested time ± Δ. Total = 2Δ, so 20 to 30 is Δ = 10 to 15 | 0.0625 | Passengers per vehicle-hour, depot to depot (includes deadhead) | 2.51 | 2.74 | 0.0916 | From Table 1. Same step in hours: vehicle-hours −8.7%. Difference significant at 1% (paired t). No CI given. | Not reported (no lateness possible with fixed times) | Ride ratio (on board / direct) 1.31 to 1.38. Waiting not reported. | Not studied |
| Padilla &amp; Smith (2016) | High demand, n = 500 | Deterministic optimization, 10 synthetic instances | Not fixed; peak use reported | 6.8 | 10, 20, 30, 40, 60 | Symmetric, requested time ± Δ. Total = 2Δ, so 20 to 30 is Δ = 10 to 15 | 0.125 | Passengers per vehicle-hour, depot to depot (includes deadhead) | 3.06 | 3.44 | 0.1242 | From Table 1. Same step in hours: vehicle-hours −11.1%. Difference significant at 1% (paired t). No CI given. | Not reported (no lateness possible with fixed times) | Ride ratio (on board / direct) 1.38 to 1.47. Waiting not reported. | Not studied |

… (more columns in the original file)

**Sheet: Parameters**

| Parameter | Value | Unit | Distribution | Study | Setting | Basis | Page | Notes |
|---|---|---|---|---|---|---|---|---|
| Average speed | 25 | mph | Constant | Padilla &amp; Smith (2016) | Synthetic, all classes | Assumed | p. 87 |   |
| Service time per stop, all passengers | 3 | min | Constant | Padilla &amp; Smith (2016) | Synthetic, all classes | Assumed | p. 87 | Same at pickup and drop-off; no difference for wheelchair users |
| Maximum time on board | 1.5 × direct + 10 | min | – | Padilla &amp; Smith (2016) | Synthetic, all classes | Assumed | p. 87 | 1.25t + 5 and 2t + 15 also tested, medium class only (p. 88) |

## Bennett\_2023.pdf

[Open the file](inputs/Bennett_2023.pdf) · PDF, 146 KB

```
--- page 1 of 2 ---
COMMUNITY TRANSPORTATION RESEARCH
2023, Vol. 5(2) 118–119
118
What riders give up: stated preferences and no-shows under
longer pickup windows in paratransit
Jamal Bennett
Institute for Accessible Mobility, Cottonwood State University
Abstract. Wider pickup windows are proposed as a way to raise paratransit productivity, and the cost to riders is seldom measured.
A stated-choice survey of 412 riders of a metropolitan paratransit service shows that they regard 10 more minutes of window as
equal in burden to about 7 more minutes on board. The burden is greater for trips home from medical appointments. Trip records
from the same service show that the no-show rate climbs with the time the rider has been waiting, from 2.8% when the vehicle
comes in the first 10 minutes to 8.7% after 30.
Introduction
Studies of the pickup window have concentrated on what it
does for the operator. Hernandez and Alvarado (2019) found
more complaints and more no-shows in a county system
after the window was widened, and Harvey (2022) estimated
the productivity gain at about 3.5% for 10 minutes across
small systems. Neither asked riders what the change was
worth to them. This paper reports a survey designed to do
that, along with an analysis of how no-shows relate to
waiting.
Setting
The service is a complementary paratransit operation for
persons with disabilities in a metropolitan area of 412 square
miles. It runs 96 vehicles in peak service, carries about 1,350
trips on a weekday over a 17-hour day, and has used a
30-minute window for many years. Riders are told to be
ready when the window opens. The driver waits five
minutes after arrival and then records a no-show. The survey
took place in October and November 2021, when ridership
was near 70% of its level in 2019.
Survey design
Questionnaires went by mail to 1,500 riders drawn at
random from those who had traveled in the preceding 90
days, with telephone completion on request. Usable replies
came from 412, or 27.5%. Of these, 71% were aged 60 or
over, 36% used a wheelchair and 44% named medical
appointments as their main purpose. These shares are close
to those in the registration file, except that riders under 40
are underrepresented.
Each respondent made six choices between two versions
of a trip, which gives 2,472 observations. The versions
differed in the width of the window (20, 30 or 40 minutes),
the chance that the vehicle would come after the window
closed (5%, 10% or 20%), time on board (25, 40 or 55
minutes) and fare ($2, $3 or $4). Half of the tasks described
a trip to an appointment and half a trip home from one.
Choice model
Table 1 gives the estimates from a conditional logit model
with standard errors clustered by respondent. All four
attributes have the expected sign and all are significant at the
1% level.
Table 1. Conditional logit estimates (2,472 choices, 412 riders)
Attribute
Coefficient
Std. error
Window width, per 10 min
−0.31
0.06
Window width × trip home, per 10 min
−0.22
0.08
Chance of late pickup, per 10 points
−0.57
0.07
Time on board, per 10 min
−0.42
0.05
Fare, per $1
−0.36
0.04
McFadden pseudo-R²
0.19
The first row applies to trips to an appointment. For trips home the first two
rows are added.
The ratio of two coefficients is the rate at which riders
exchange one attribute for another. On the way to an
appointment, 10 minutes of additional window is as
burdensome as 7.4 minutes on board, a fare higher by $0.86,
or an increase of 5.4 percentage points in the chance of a late
pickup. On the way home the figures are 12.6 minutes,
$1.47 and 9.3 points. Several respondents wrote that they
had no comfortable place to wait after a clinic closed.
The third of these rates has a practical use. A wider
window makes it less likely that the vehicle will be late by
the rider’s new definition. For a trip to an appointment, a
rider is on balance no worse off if 10 more minutes of
window reduce the chance of a late pickup by at least 5.4
points.
No-shows and waiting
We examined 84,212 vehicle arrivals between September
and November 2021 at which the vehicle came to the correct
address. Of these 3,368, or 4.0%, ended as no-shows. Table
2 and Figure 1 show the rate by the time from the opening of
the window to the arrival of the vehicle.

--- page 2 of 2 ---
COMMUNITY TRANSPORTATION RESEARCH
Bennett
119
Table 2. No-shows by time from window opening to arrival
Arrival (min)
Arrivals
No-shows
Rate
0–10
31,480
881
2.8%
10–20
27,905
1,005
3.6%
20–30
18,336
917
5.0%
Over 30
6,491
565
8.7%
All
84,212
3,368
4.0%
Figure 1. No-show rate by time of arrival.
The rate roughly doubles between the first and third
intervals, both inside the window. The relation holds within
trip purposes and within times of day. It is an association,
and some of it may arise because the routes that run late are
also those with less reliable riders. Even so, it casts doubt on
the usual practice in simulation studies of drawing no-shows
at a constant rate. If a wider window moves arrivals later,
some of the planned productivity will be lost at the door.
Limitations
Stated choices may not match behavior. All respondents live
with a 30-minute window already, so their answers concern
a change that they have not experienced in one direction or
the other. The service is large, urban and door-to-door. Rural
riders wait at home more often, travel farther and have fewer
alternatives, and their rates of exchange could differ. The
survey was taken during the pandemic recovery. We did not
study productivity.
Conclusion
Riders place a measurable cost on a wider window, and it is
highest on the trip home. Operators who widen the window
can offset part of that cost with an arrival call or text, which
lets the rider wait indoors, though we have not tested this.
Planners should allow for a no-show rate that rises with
waiting time.
References
Harvey, E. (2022). Determinants of demand-response productivity:
a panel analysis of 64 small transit systems, 2012–2019. Transit
Performance Quarterly, 18(3), 201–203.
Hernandez, C., & Alvarado, B. (2019). Widening the pickup
window: before-and-after evidence from a county
demand-response system (Technical Report 19-04). Center for
Community Transit Practice.
```

## Franklin\_2018.pdf

[Open the file](inputs/Franklin_2018.pdf) · PDF, 182 KB

```
--- page 1 of 3 ---
Proceedings of the 2018 Midcontinent Simulation Conference
pp. 412–414
412
SIMULATING PARATRANSIT OPERATIONS UNDER STOCHASTIC TRAVEL
AND DWELL TIMES: THE EFFECT OF THE PICKUP WINDOW
Chidi Franklin
Transportation Systems Laboratory, Tallgrass Institute of Technology
ABSTRACT. A discrete-event simulation of a small-city paratransit service is used to estimate the effect of pickup window width on
productivity and punctuality when travel times, dwell times, cancellations and no-shows are random. The model is calibrated to three
months of vehicle-location and trip records from a system with 24 vehicles. Moving from a 20-minute to a 30-minute window raises
productivity from 2.41 to 2.56 passengers per revenue hour. The same comparison made with all times fixed at their means shows a
gain of 9.7%, so about a third of the apparent benefit disappears once variability is admitted. On-time performance improves when
measured against the window in force but not when measured against a common standard.
1 INTRODUCTION
Passengers who book paratransit trips are told that the vehicle
will come within a window around the scheduled time. The
window protects the passenger from an open-ended wait and
gives the operator room to group trips. Padilla and Smith
(2016) solved a set of static dial-a-ride instances and found
that a wider window cut the vehicle-hours required. Their
instances had no randomness. In practice a schedule is
executed by drivers in traffic, with passengers who need
differing amounts of time to board and some who do not
appear. Simulation is the natural tool for such a setting, and
Fu (2002) describes a model built for paratransit.
The present paper asks how much of the productivity gain
remains when the schedule has to survive a realistic day.
2 THE SYSTEM STUDIED
The host system serves a city and its fringe, 118 square miles
in all. It operates 13 hours on weekdays with a fleet of 24
cutaway buses and carries an average of 310 passenger trips a
day. Mean direct trip length is 4.6 miles. Trips are booked at
least one day ahead. Return trips are given a scheduled time
like any other, and there is no will-call service. Automatic
vehicle location (AVL) and mobile data terminal records for
September to November 2016 supplied 19,406 completed
trips.
3 SIMULATION MODEL
3.1 Scheduling and dispatch
A day begins with a set of requests drawn from the booking
file. An insertion heuristic with a regret rule (Diana and
Dessouky 2004) builds the manifest the evening before. The
manifest is then executed. When a vehicle falls more than 10
minutes behind plan, a dispatch rule looks for another vehicle
that can take one or more of its remaining pickups inside their
windows. If none is found the pickup is made late. No
passenger is refused.
The heuristic plans with mean travel and dwell times plus a
5-minute buffer before the end of each window. The buffer is
the same for every window width except in Section 4.3.
3.2 Inputs
Table 1 lists the principal inputs. Link travel times are the
product of a mean for the hour and zone pair and a lognormal
multiplier with mean 1. Average speed over the day,
excluding dwell, is 19 miles per hour. Dwell times were
measured from door-open to door-close records and differ
greatly between ambulatory passengers and those who use a
wheelchair lift.
Table 1: Principal model inputs.
Input
Value
Source
Dwell, ambulatory (min)
Lognormal, mean 2.1, SD 1.3 AVL
Dwell, wheelchair (min)
Lognormal, mean 5.8, SD 2.4 AVL
Wheelchair share of trips
21%
Trip file
Travel-time multiplier
Lognormal, CV 0.19
AVL
Same-day cancellation
6.5% of booked trips
Trip file
No-show
4.2% of booked trips
Trip file
Maximum time on board
60 min
Policy
Driver shifts
5 to 10 hr
Policy
No-shows are drawn independently for each trip. The
probability does not depend on how long the passenger has
been waiting, because the trip file did not let us estimate such
a relation.
3.3 Windows tested
Windows are stated by total width. Four were tested: 10
minutes (from the scheduled time to 10 minutes after it), 20
minutes (from 5 before to 15 after), 30 minutes (from 10
before to 20 after) and 40 minutes (from 15 before to 25
after). Each was run for 50 replications of 20 weekdays after
a check that this number held the 95% confidence interval on
productivity within ±0.03 passengers per revenue hour.
Common random numbers were used across windows.

--- page 2 of 3 ---
Proceedings of the 2018 Midcontinent Simulation Conference
Franklin
413
3.4 Validation
The host system used the 30-minute window during the
calibration period. Simulated productivity with that window
was 2.56 against an observed 2.52. Simulated on-time
performance was 93.4% against 92.1%, and mean time on
board was 20.3 minutes against 20.9.
4 RESULTS
4.1 Productivity
Revenue hours are counted from the first pickup to the last
drop-off of a run, less scheduled breaks. Passengers per
revenue hour (PPRH) are given in Table 2. The step from 20
to 30 minutes yields 6.2% and the step from 30 to 40 yields
3.5%. Paired differences between adjacent windows are
significant at the 95% level.
Table 2: Passengers per revenue hour by pickup window.
Window
(min)
Base case (95% CI)
Deterministic
High
variability
10
2.21 ± 0.03
2.47
2.13
20
2.41 ± 0.03
2.79
2.28
30
2.56 ± 0.03
3.06
2.37
40
2.65 ± 0.03
3.24
2.42
Deterministic: travel and dwell times fixed at their means, no cancellations
or no-shows. High variability: CV of the travel-time multiplier raised to 0.30.
Figure 1: Productivity under three assumptions about variability.
The deterministic runs repeat the experiment with the
randomness removed. Productivity is higher at every
window, and the gain from 20 to 30 minutes is 9.7%. In the
high-variability runs the gain is 3.9%. Variability consumes
the added width: late running on one trip uses up room that
the planner had intended for a shared ride.
4.2 Punctuality
On-time performance is the share of pickups made before the
window closes. Vehicles that arrive early wait for the
window to open. Table 3 reports it in two ways. The first uses
the window in force in that run, which is how agencies report
it. The second applies one standard, the 30-minute window,
to all four runs. By the first measure punctuality improves by
4.7 percentage points between 20 and 30 minutes. By the
second it falls by 0.9 points. The passenger with a wider
window is not collected closer to the scheduled time. The
promise has changed, and it is easier to keep.
Table 3: Service quality by pickup window, base case.
Window
(min)
On time,
own
window
On time,
30-min
standard
Wait from
window
opening (min)
Time on
board
(min)
10
78.9%
94.9%
5.2
17.8
20
88.7%
94.3%
8.9
19.1
30
93.4%
93.4%
12.8
20.3
40
95.6%
90.2%
16.5
21.2
Passengers are asked to be ready when the window opens.
Measured from that moment the mean wait grows from 8.9 to
12.8 minutes. Time on board grows by 1.2 minutes. Both
changes follow from the grouping that produces the gain.
4.3 Planning buffer
The 5-minute buffer is a choice made by the scheduler. An
operator that widens its window may be tempted to spend the
added width on protection and not on grouping. Table 4
shows what follows. If the buffer is raised from 5 to 10
minutes along with the wider window, the gain in
productivity is 3.3% in place of 6.2%. If it is raised to 15
minutes the gain all but disappears, and the operator has
bought a better on-time figure and nothing else.
Table 4: Use of the added width as planning buffer.
Window
(min)
Buffer
(min)
PPRH
Change from
20-min base
On time, own
window
20
5
2.41
–
88.7%
30
5
2.56
+6.2%
93.4%
30
10
2.49
+3.3%
95.9%
30
15
2.42
+0.4%
97.3%
5 LIMITATIONS
One system was modelled, and it is compact and fairly busy.
A rural service with long trips and few requests in any hour
offers less to group, and the results should not be carried over
to one. The manifest is built once; a system that reoptimizes
during the day might recover part of the loss to variability.
Demand is fixed, so any passengers gained or lost because of
the window are ignored.

--- page 3 of 3 ---
Proceedings of the 2018 Midcontinent Simulation Conference
Franklin
414
6 CONCLUSIONS
A 30-minute window in place of a 20-minute one is worth
about 6% in productivity for a service of this type. Static
models overstate the gain. On-time performance measured
against the operator’s own window should not be used to
compare systems, or one system before and after a change in
policy.
REFERENCES
Diana, M., & Dessouky, M. M. (2004). A new regret insertion
heuristic for solving large-scale dial-a-ride problems with time
windows. Transportation Research Part B, 38(6), 539–557.
Fu, L. (2002). A simulation model for evaluating advanced
dial-a-ride paratransit systems. Transportation Research Part A,
36(4), 291–307.
Padilla, K., & Smith, J. (2016). Time-window width and vehicle
requirements in the static dial-a-ride problem: a computational
study. Journal of Applied Routing and Scheduling, 11(2), 87–89.
```

## Franklin\_Padilla\_2021.pdf

[Open the file](inputs/Franklin_Padilla_2021.pdf) · PDF, 115 KB

```
--- page 1 of 3 ---
Rural & Small Urban Mobility Review
7(1), 33–35, 2021
33
When do wider pickup windows pay? Density and trip length
effects in rural demand-response service
Chidi Franklin1 and Katherine Padilla2
1 Transportation Systems Laboratory, Tallgrass Institute of Technology. 2 Department of Industrial Engineering, Verdigris State
University.
Abstract. Earlier work has shown that a wider pickup window raises paratransit productivity in urban conditions.
We extend a published simulation model to rural conditions and vary demand density and trip length in a full
factorial design. Moving from a 20-minute to a 30-minute window raises passengers per revenue hour by 3.6% to
5.6% at the highest density tested and by 2.3% to 3.8% at the middle density. At the lowest density the estimated
gain is between 1.0% and 2.1%, and it cannot be told apart from zero at two of the three trip lengths. Wider windows
pay where there are trips to group.
1. Background
Padilla and Smith (2016) and Franklin (2018) both found that pickup window width affects the resources
needed for dial-a-ride service. The first used deterministic optimization. The second used a stochastic
simulation calibrated to a system in a small city, with 0.20 passenger trips per square mile per hour. Hernandez
and Alvarado (2019) have since reported on a county system that widened its window and saw a productivity
gain, although other changes were under way there at the same time.
Most rural demand-response systems operate at densities an order of magnitude below that of the small city,
with trips two to four times as long. Quadrifoglio et al. (2008) used simulation to study design choices in
demand-responsive service, but for a large metropolitan area. A rural manager cannot tell from the published
results whether a wider window will help at all. This paper addresses that question.
2. Method
We used the simulation model of Franklin (2018) with its scheduling heuristic, its 5-minute planning buffer and
its dispatch rule unchanged. Dwell-time distributions were kept from that paper (means of 2.1 minutes for
ambulatory passengers and 5.8 for wheelchair users). Three inputs were replaced. Road speeds were refitted to
AVL data from two rural counties, which gave a mean of 34 miles per hour and a lognormal travel-time
multiplier with a coefficient of variation (CV) of 0.14. The limit on time on board was raised to 90 minutes. The
no-show rate was set at 3.6%, an assumption based on discussions with operators.
The service area is a 600-square-mile rectangle with one market town at its center and three smaller places.
Sixty percent of trips have one end in the market town. Service runs 11 hours a day. Demand density takes the
values 0.01, 0.03 and 0.10 requests per square mile per service hour, that is 66, 198 and 660 requests a day. Mean
trip length takes the values 6, 12 and 20 miles. Windows are 20, 30 and 40 minutes in total width, placed as in
Franklin (2018). Fleet size is set in each cell to the smallest number of vehicles that can serve 98% of requests at
the 20-minute window, and is then held fixed.
Each of the 27 combinations was run for 40 replications of 20 weekdays with common random numbers
across windows. Confidence intervals are for the paired percentage difference.
3. Results
3.1 Productivity
Table 1 gives the results. Productivity rises with density and falls with trip length, as expected. The gain from a
wider window follows the same pattern.

--- page 2 of 3 ---
Franklin & Padilla
When do wider pickup windows pay?
34
Table 1. Passengers per revenue hour by density, trip length and window
Density
Trip length (mi) 20-min window 30-min window 40-min window
Change 20 to
30
95% CI
0.01
6
1.923
1.963
1.984
+2.1%
+0.7 to +3.5
0.01
12
1.412
1.432
1.441
+1.4%
−0.1 to +2.9
0.01
20
1.034
1.044
1.047
+1.0%
−0.6 to +2.6
0.03
6
2.381
2.471
2.524
+3.8%
+2.7 to +4.9
0.03
12
1.788
1.838
1.868
+2.8%
+1.6 to +4.0
0.03
20
1.312
1.342
1.356
+2.3%
+1.0 to +3.6
0.10
6
3.047
3.218
3.321
+5.6%
+4.8 to +6.4
0.10
12
2.309
2.419
2.489
+4.8%
+4.0 to +5.6
0.10
20
1.683
1.743
1.779
+3.6%
+2.7 to +4.5
Density is in requests per square mile per service hour. The interval is for the change from 20 to 30 minutes.
Figure 1. Gain in passengers per revenue hour when the window goes from 20 to 30 minutes, with 95% confidence
intervals.
At 0.10 requests per square mile per hour the gain is clear at every trip length. At 0.03 it is smaller but still
distinguishable from zero. At 0.01 it is about 1% to 2%. The interval excludes zero only for 6-mile trips. Over all
nine cells the step from 30 to 40 minutes adds between 0.3% and 3.2%.
The effect of trip length is the weaker of the two. A long trip gives more road on which to collect a second
passenger, but it also commits the vehicle for longer and makes it less likely that the vehicle is nearby when a
compatible request falls due.
3.2 Service quality
Mean time on board rose by 0.6 minutes at the lowest density and by 1.4 minutes at the highest when the
window went from 20 to 30 minutes (averages over trip length). The mean wait from the opening of the
window rose by 3.2 to 4.1 minutes. Pickups made inside the window in force rose by 3.1 to 5.0 percentage points.
Against a fixed 30-minute standard the change was between +0.2 and −1.1 points.
3.3 Sensitivity
We repeated the cell with density 0.03 and 12-mile trips with two changes. With the travel-time CV at 0.25 in
place of 0.14, the gain from 20 to 30 minutes was 1.9%. With all trips sharing one end in the market town, it was
4.4%. The concentration of destinations appears to matter as well as their number.

--- page 3 of 3 ---
Franklin & Padilla
When do wider pickup windows pay?
35
4. Discussion
The gain at low density is small in absolute terms as well. At 0.01 and 12 miles the model uses 46.7 revenue
hours a day with the 20-minute window and 46.1 with the 30-minute window. A saving of less than one hour
spread over several vehicles cannot be taken as a shorter shift. At 0.10 and 12 miles the saving is 13 hours a day,
which is enough to remove a run.
The results come from one model. Its dispatch rule, its buffer and its dwell times were taken from an urban
system and were not recalibrated. Requests are known the day before. Same-day requests and will-call returns,
which are common in rural medical transportation, are not represented, and they might either use the added
slack or destroy it. We did not model any response of passengers to the longer window. We also did not test
densities below 0.01, where many frontier counties lie.
5. Conclusion
A rural system with at least 0.03 requests per square mile per hour can expect a gain of roughly 2% to 4% from
a 30-minute window in place of a 20-minute one, and more if its destinations are concentrated. A system at 0.01
should not expect a gain that it could measure.
References
Franklin, C. (2018). Simulating paratransit operations under stochastic travel and dwell times: the effect of the pickup
window. Proceedings of the 2018 Midcontinent Simulation Conference, 412–414.
Hernandez, C., & Alvarado, B. (2019). Widening the pickup window: before-and-after evidence from a county
demand-response system (Technical Report 19-04). Center for Community Transit Practice.
Padilla, K., & Smith, J. (2016). Time-window width and vehicle requirements in the static dial-a-ride problem: a
computational study. Journal of Applied Routing and Scheduling, 11(2), 87–89.
Quadrifoglio, L., Dessouky, M. M., & Ordóñez, F. (2008). A simulation study of demand responsive transit system design.
Transportation Research Part A, 42(4), 718–737.
```

## Harvey\_2022.pdf

[Open the file](inputs/Harvey_2022.pdf) · PDF, 134 KB

```
--- page 1 of 3 ---
Transit Performance Quarterly, vol. 18, no. 3 (2022), pp. 201–203
201
Determinants of demand-response productivity: a panel analysis
of 64 small transit systems, 2012–2019
Ethan Harvey
School of Public Affairs, Cottonwood State University
Abstract. This paper estimates the effect of operating policies and service conditions on passengers per vehicle
revenue hour in 64 small-urban and rural demand-response systems over eight years. Pooled regression suggests
that each added minute of pickup window is associated with 0.8% higher productivity. With system and year fixed
effects the estimate falls to 0.34% a minute, or about 3.5% for a 10-minute change. The effect increases with
demand density. Systems that already have wide windows differ from others in ways that pooled estimates do not
capture.
Keywords: demand-response transit; productivity; panel data; fixed effects; pickup window
1. Introduction
Passengers per vehicle revenue hour is the most widely reported measure of demand-response efficiency, and it
varies widely. Systems of similar size and setting can differ by a factor of two. Part of the difference lies in
things that managers do not control, such as the distance between homes and clinics. Part lies in policies,
among them the width of the pickup window, the extent of same-day booking and the use of scheduling
software. This paper asks what can be learned about these policies from variation in practice.
Evidence on the pickup window has come mainly from models. Padilla and Smith (2016) reported
double-digit savings for dense demand under deterministic conditions, and Franklin and Padilla (2021) found
much smaller effects in a simulation of rural service. Hernandez and Alvarado (2019) described one county
before and after a change. A panel of many systems is a useful complement, since it reflects what operators
actually achieved.
2. Data
The sample consists of demand-response systems in eleven central states that operated between 5 and 60
vehicles in every year from 2012 to 2019. Annual passenger trips and vehicle revenue hours come from state
program reports. Vehicle revenue hours exclude deadhead. Trips are unlinked and include attendants and
companions. Policies were coded from rider guides and confirmed by a questionnaire. Of 512 possible
system-years, 15 were dropped because the policy in force could not be established, which leaves 497.
Windows are recorded as total width in minutes, from the earliest to the latest time at which the vehicle may
arrive without being counted as early or late. Nineteen systems changed their window during the period.
Fifteen widened it and four narrowed it. The most common change, made by eleven systems, was from 20 to
30 minutes.
Table 1. Descriptive statistics, 497 system-years
Variable
Mean
Std. dev.
Median
Min.
Max.
Passenger trips per revenue hour
2.04
0.71
1.93
0.86
4.72
Pickup window, total (min)
22.6
8.1
20
10
60
Weekday trips per square mile
0.61
0.69
0.34
0.05
3.1
Weekday span of service (hr)
11.2
1.9
11
8
17
Mean trip length (mi)
8.7
4.4
7.9
2.9
27.5
Wheelchair share of trips
0.17
0.08
0.16
0.03
0.44
Same-day share of trips
0.12
0.10
0.09
0
0.51
Automated scheduling software (1 = yes)
0.58
–
1
0
1
Vehicles in maximum service
21
13
17
5
60

--- page 2 of 3 ---
E. Harvey / Determinants of demand-response productivity
202
3. Model
The estimating equation is
(1)
where yit is passenger trips per revenue hour for system i in year t, Wit is the total width of the pickup window
in minutes, dit is density in weekday trips per square mile with sample median 0.34, and xit holds the other
variables in Table 1 (density and fleet size in logs). System effects αi absorb whatever is fixed about a system,
and year effects λt absorb common shocks. Standard errors are clustered by system. Model 1 is pooled and
omits the effects and the interaction. Model 2 adds the effects. Model 3 adds the interaction with density.
4. Results
Table 2. Regression results. Dependent variable: ln(passenger trips per revenue hour)
Model 1
Pooled OLS
Model 2
Fixed effects
Model 3
Fixed effects, interaction
Pickup window (min)
0.0081 (0.0019)
0.0034 (0.0012)
0.0031 (0.0012)
Pickup window × ln(density / median)
–
–
0.0011 (0.0005)
ln(density)
0.214 (0.031)
0.148 (0.052)
0.121 (0.055)
Mean trip length (mi)
−0.031 (0.005)
−0.018 (0.007)
−0.018 (0.007)
Wheelchair share
−0.42 (0.15)
−0.29 (0.17)
−0.28 (0.17)
Same-day share
−0.11 (0.09)
−0.07 (0.08)
−0.07 (0.08)
Automated scheduling software
0.062 (0.028)
0.041 (0.018)
0.040 (0.018)
ln(vehicles)
0.038 (0.026)
0.011 (0.034)
0.010 (0.034)
System and year effects
No
Yes
Yes
System-years / systems
497 / 64
497 / 64
497 / 64
R² (within, for Models 2 and 3)
0.57
0.31
0.32
Standard errors clustered by system are in parentheses.
The pooled estimate for the window is more than twice the fixed-effects estimate. Systems with wide windows
are, on average, better managed or better placed in ways that the control variables miss, and the pooled model
credits the window with the difference. The estimate in Model 2 relies only on the nineteen systems that
changed. It implies that a window wider by 10 minutes raises productivity by 3.5%, with a 95% confidence
interval from 1.1% to 5.9%.
Model 3 shows that the effect depends on density (Figure 1). At the median density it is 3.1% for 10 minutes.
At a third of the median it is 1.9%, and at three times the median it is 4.4%. The interval is wide at both ends of
the range, and at low density it includes zero.

--- page 3 of 3 ---
E. Harvey / Determinants of demand-response productivity
203
Figure 1. Estimated effect on productivity of a pickup window wider by 10 minutes, by density (Model 3), with 95%
confidence band.
Adding indicators for the two years before a change gives coefficients near zero, so productivity was not
already rising in the systems that widened their windows. Dropping the four systems that narrowed theirs
moves the estimate in Model 2 from 0.0034 to 0.0036. Systems that adopted software within a year of
changing the window number five; without them the estimate is 0.0029 (standard error 0.0014).
5. Discussion
The fixed-effects estimates lie well below the figures from deterministic optimization and are close to those
from simulation of rural service. Two reasons seem likely. Operators do not exploit a wider window fully,
whether because manifests are built by hand or because dispatchers keep part of it in reserve. And travel times
vary, which models with fixed times ignore.
The analysis has limits. The choice to widen a window is not random, and something else may have changed
at the same time that the questionnaire did not uncover. Annual data blur changes made in mid-year. The
model is linear in the window and cannot show diminishing returns; the few systems with windows over 30
minutes do not allow a test. On-time performance was collected but is not analyzed, because each system
measures it against its own window and the figures cannot be compared. Density is measured over the whole
service area, and a county whose trips are concentrated in one town will appear sparser than it is in operation.
6. Conclusion
Among small systems, a pickup window wider by 10 minutes has been followed by productivity higher by
about 3% to 4%, less in sparse areas and more in dense ones. Comparisons across systems exaggerate the
effect.
References
Franklin, C., & Padilla, K. (2021). When do wider pickup windows pay? Density and trip length effects in rural
demand-response service. Rural & Small Urban Mobility Review, 7(1), 33–35.
Hernandez, C., & Alvarado, B. (2019). Widening the pickup window: before-and-after evidence from a county
demand-response system (Technical Report 19-04). Center for Community Transit Practice.
Padilla, K., & Smith, J. (2016). Time-window width and vehicle requirements in the static dial-a-ride problem: a
computational study. Journal of Applied Routing and Scheduling, 11(2), 87–89.
```

## Hernandez\_Alvarado\_2019\_TR19-04.pdf

[Open the file](inputs/Hernandez_Alvarado_2019_TR19-04.pdf) · PDF, 114 KB

```
--- page 1 of 4 ---
CENTER FOR COMMUNITY TRANSIT PRACTICE
Technical Report 19-04   |   April 2019
Widening the pickup window: before-and-after
evidence from a county demand-response
system
Cynthia Hernandez and Bradley Alvarado
Summary
In October 2017 a county demand-response system changed its pickup window from 20 minutes to 30. In
the year that followed it carried 2.41 boardings per revenue hour, against 2.22 in the year before, a rise of
8.6%. Four months into that year the system also replaced its scheduling software. In the four months
when only the window had changed, productivity was 4.1% above the same months of the previous year.
A neighboring system that kept its 20-minute window rose by 1.0% over those months. Reported on-time
performance improved by 5.5 percentage points, nearly all of it because the standard was relaxed.
No-shows and complaints went up.

--- page 2 of 4 ---
CCTP Technical Report 19-04
Widening the pickup window
2
1. The system and the change
The system studied is a county department serving 742 square miles from one garage. It asked not to be
named and is called System A here. It runs weekdays only, 12 hours a day, with 17 vehicles. In the year
before the change it averaged 193 boardings a weekday. The mean trip is 9.4 miles. About 45% of trips are
medical and 7% of boardings are attendants or companions, who are counted here as they are in the
system’s own reports.
Until 30 September 2017 passengers were told to expect the vehicle between 5 minutes before and 15
minutes after the scheduled time. From 1 October 2017 the window ran from 10 minutes before to 20
minutes after. Passengers had a letter and a phone message in the previous month. Nothing else in the
rider guide changed. Fares, service hours and fleet size stayed the same for the whole study period.
On 1 February 2018 the system went live with automated scheduling software in place of a booking
program in which dispatchers had built the manifests by hand. The purchase had been approved in 2016
and was not connected with the decision on the window.
2. Data and approach
We obtained monthly boardings and revenue hours from October 2016 to September 2018, and the trip
file for October to January of each year. Revenue hours exclude travel between the garage and the first
and last passengers, and exclude driver breaks. The main comparison is between the same months of
successive years, to remove seasonal variation. We split the year after the change at February 2018.
For comparison we used System B, a rural system in an adjoining county with 14 vehicles. It kept a
20-minute window and the same software over the whole period. System B supplied monthly totals
without trip records, and we have not used it for anything beyond the single check in Section 3.
3. Productivity
Table 1 gives the monthly figures and Figure 1 plots them.
Table 1. System A boardings and revenue hours
Month
Boardings
2016–17
Rev. hours
2016–17
Per hour
Boardings
2017–18
Rev. hours
2017–18
Per hour
Change
Oct
4,000
1,872
2.14
4,247
1,858
2.29
+7.0%
Nov
3,830
1,764
2.17
3,951
1,769
2.23
+2.9%
Dec
3,730
1,701
2.19
3,844
1,688
2.28
+3.8%
Jan
3,977
1,790
2.22
4,116
1,803
2.28
+2.7%
Feb
3,867
1,742
2.22
4,238
1,718
2.47
+11.1%
Mar
4,302
1,921
2.24
4,592
1,874
2.45
+9.4%
Apr
4,100
1,836
2.23
4,403
1,802
2.44
+9.4%
May
4,286
1,902
2.25
4,537
1,866
2.43
+7.9%
Jun
4,177
1,848
2.26
4,579
1,811
2.53
+11.9%
Jul
3,951
1,779
2.22
4,368
1,752
2.49
+12.3%
Aug
4,380
1,926
2.27
4,809
1,893
2.54
+11.7%
Sep
4,020
1,815
2.21
4,439
1,786
2.49
+12.2%
Oct–Jan
15,537
7,127
2.18
16,158
7,118
2.27
+4.1%
Feb–Sep
33,083
14,769
2.24
35,965
14,502
2.48
+10.7%
Year
48,620
21,896
2.22
52,123
21,620
2.41
+8.6%
Window changed 1 October 2017. New software in use from 1 February 2018.

--- page 3 of 4 ---
CCTP Technical Report 19-04
Widening the pickup window
3
Figure 1. Boardings per revenue hour, System A, October 2016 to September 2018
Over the full year productivity rose by 8.6%. This figure mixes two changes. In October to January, when
the window was the only one of them in effect, the rise was 4.1%. System B went from 2.09 to 2.11
boardings per revenue hour in the same four months, a rise of 1.0%, so the part of System A’s gain that
might be due to the window is nearer 3%. From February to September the rise over the previous year was
10.7%. We cannot say how that divides between the window and the software. The software may have
been able to use the wider window better than the dispatchers had.
System A did not cut service. Revenue hours in October to January were 7,118, against 7,127 a year before.
The gain came from additional boardings on the same hours, 621 of them over the four months. At the
system’s fully allocated cost of $61.40 per revenue hour the cost per boarding fell from $28.17 to $27.05.
4. Service quality
Table 2 uses the trip files for October to January. On-time performance as the system reports it went from
86.3% to 91.8%. The two figures are measured against different windows. If both years are held to the
30-minute window the change is from 91.2% to 91.8%. If both are held to the old 20-minute window,
performance fell from 86.3% to 82.7%. Passengers were being collected somewhat later than before,
inside a promise that had been loosened.
Table 2. Service quality, System A, October to January
Measure
2016–17
2017–18
On time, window in force
86.3%
91.8%
On time, 20-minute window in both years
86.3%
82.7%
On time, 30-minute window in both years
91.2%
91.8%
Mean time on board
24.6 min
25.8 min
Trips over 60 minutes on board
3.1%
3.4%
No-shows, share of scheduled trips
5.1%
5.9%
Same-day cancellations
8.8%
8.6%
Complaints per 1,000 boardings
1.4
2.3
The rise in no-shows is worth attention. Dispatchers told us that some passengers, seeing no vehicle at the
scheduled time, went back inside or found another ride. A no-show costs the system most of the time that
a completed pickup would have taken. Complaints were highest in October and November. For February
to September they averaged 1.6 per 1,000 boardings.

--- page 4 of 4 ---
CCTP Technical Report 19-04
Widening the pickup window
4
5. Limits of the evidence
This is one system and one change. Four months is a short period, and it falls in autumn and winter. We
have no measure of month-to-month variation beyond what can be seen in Table 1, and we have not
calculated a confidence interval. Ridership may have grown for reasons that have nothing to do with the
window. The comparison with System B is crude. We think a gain of 3% to 4% is a fair reading of the first
four months, and we would not put weight on the full-year figure.
6. Suggestions for other systems
Change one thing at a time where that is possible. Keep reporting on-time performance against the old
window for at least a year after a change. Track no-shows by how long the vehicle took to arrive. Decide
beforehand whether the aim is to carry more passengers or to run fewer hours, because the window
change by itself does neither.
References
Franklin, C. (2018). Simulating paratransit operations under stochastic travel and dwell times: the effect of the pickup
window. Proceedings of the 2018 Midcontinent Simulation Conference, 412–414.
```

## Padilla\_Smith\_2016.pdf

[Open the file](inputs/Padilla_Smith_2016.pdf) · PDF, 153 KB

```
--- page 1 of 3 ---
Journal of Applied Routing and Scheduling, Vol. 11, No. 2 (2016), pp. 87–89
87
Time-window width and vehicle requirements in the static dial-a-ride
problem: a computational study
Katherine Padilla and Joe Smith
Department of Industrial Engineering, Verdigris State University. Received 9 March 2015; accepted 18 January 2016.
Abstract. Dial-a-ride operators promise each passenger a pickup time and then work within a tolerance around it. We measure how
the width of that tolerance affects the vehicle resources needed to serve a fixed set of requests. Thirty synthetic instances of 100,
250 and 500 requests were solved with an insertion and large-neighbourhood-search procedure at five values of the time-window
half-width Δ between 5 and 30 minutes. Widening the window from Δ = 10 to Δ = 15 reduced total vehicle-hours by 5.6% in the
smallest instances and 11.1% in the largest. Returns diminish beyond Δ = 15, and mean passenger ride time rises steadily with Δ.
Results are for deterministic travel and service times.
Keywords: dial-a-ride problem; time windows; large neighbourhood search; paratransit
1. Introduction
In the dial-a-ride problem (DARP) a fleet of vehicles carries
passengers between individually specified origins and
destinations. Passengers share vehicles, and the quality of
service is protected by constraints on when each passenger is
collected and on how long each passenger may stay on
board. Since the heuristic of Jaw et al. (1986) the pickup
constraint has almost always been written as a time window.
Cordeau and Laporte (2007) review the many formulations
that have followed. The width of the window is usually a
given in this work, and few papers treat it as a decision.
For a transit manager it is exactly that. The tolerance is
printed in the rider guide, can be changed by a board
resolution, and costs nothing to implement. A manager who
is asked to change it will want to know what the change is
worth. This paper reports a computational experiment
designed to isolate the effect. Everything but the width of
the window is held constant: the requests, the fleet
characteristics, the ride-time limit, the algorithm and the
computing budget.
Earlier work touches on the question in passing. The
window appears as a parameter in computational work such
as that of Diana and Dessouky (2004), whose purpose was to
develop a heuristic, and in simulation models of paratransit
such as that of Fu (2002), which was built to evaluate
technology. We know of no study that varies the window
over a wide range, at several levels of demand, with
everything else fixed.
2. Problem and solution method
2.1 Formulation
Let P = {1, …, n} be the set of pickup nodes and let i + n be
the delivery node paired with pickup i. Passenger i has a
requested pickup time ri. If Bi is the time at which service
begins at node i, the pickup window is symmetric about the
request:
(1)
so that the total width of the window is 2Δ. No separate
window is placed on the delivery. With ti the direct travel
time from i to i + n and d the service time at a stop, ride time
is limited by
(2)
in minutes. Vehicles seat eight, or four with two wheelchair
positions in use, and start and end at a single depot. The
objective is to minimise total vehicle-hours, measured from
depot departure to depot return, with every request served.
Vehicles may idle at a stop only when empty.
2.2 Algorithm
An initial solution is built by regret insertion, following
Diana and Dessouky (2004). It is improved by large
neighbourhood search: at each iteration between 5% and
25% of requests are removed, by random, worst-cost or
relatedness rules, and reinserted with regret-2 or regret-3.
Acceptance follows a simulated-annealing schedule. Each
run is stopped after ten minutes of processor time whatever
the value of Δ. On twelve instances of 50 requests for which
we could obtain proven optima by branch-and-cut, the
average gap was 2.3% and the largest 4.9%. The gap did not
change noticeably with Δ.
2.3 Test instances
Requests are generated in a square region 20 miles on a side
over a ten-hour service day. Origins are uniform over the
region. Destinations are drawn with a probability that
declines with distance from the origin, which gives a mean
direct trip length of 6.8 miles. Requested times are uniform
over the day with two peaks, at hours 2 and 7, that together
hold 40% of requests. Ten instances were generated for each
of n = 100, 250 and 500, which we call low, medium and
high demand. Vehicles travel at a constant 25 miles per
hour. The service time d is three minutes at every stop. All
requests are known before the day begins, all passengers
appear, and each request is one passenger.

--- page 2 of 3 ---
K. Padilla and J. Smith
88
3. Results
Each instance was solved at Δ = 5, 10, 15, 20 and 30. Table
1 gives means over the ten instances in each class. Figure 1
plots the corresponding productivity.
Table 1. Mean results by demand class and half-width (ten
instances per class)
Δ (min)
Veh.-hr
Pass. per
veh.-hr
Peak
vehicles
Ride ratio
Low demand, n = 100
5
55.2
1.81
8.4
1.18
10
51.5
1.94
7.7
1.23
15
48.6
2.06
7.3
1.28
20
46.9
2.13
7.1
1.32
30
45.1
2.22
6.9
1.38
Medium demand, n = 250
5
110.4
2.26
15.2
1.24
10
99.8
2.51
13.6
1.31
15
91.1
2.74
12.4
1.38
20
86.0
2.91
11.8
1.44
30
80.6
3.10
11.1
1.52
High demand, n = 500
5
186.9
2.68
24.8
1.29
10
163.4
3.06
21.5
1.38
15
145.2
3.44
19.2
1.47
20
134.7
3.71
17.9
1.54
30
124.1
4.03
16.6
1.64
Vehicle-hours run from depot departure to depot return. Ride ratio is mean
time on board divided by direct travel time.
Vehicle-hours fall at every step in every class. The fall is
steeper where demand is heavier. At n = 100 the change
from Δ = 10 to Δ = 15 removes 2.9 vehicle-hours from a
daily total of 51.5. At n = 500 the same change removes 18.2
from 163.4. A paired t test on instance differences rejects
equality at the 1% level for each of these comparisons
except the step from Δ = 20 to Δ = 30 at n = 100.
The pattern has a simple explanation. A wider window
lets the algorithm place a pickup between two others that are
already adjacent in space, and the number of such
opportunities grows with the number of requests that are
near one another in both space and time. When requests are
sparse there is often no second passenger to collect.
Figure 1. Productivity as a function of the half-width Δ.
Returns diminish. In the medium class, the five minutes
of half-width between 10 and 15 are worth 8.7
vehicle-hours, the next five are worth 5.1, and the ten after
that are worth 5.4 in total. The number of vehicles in use at
the peak follows the same course.
Passengers pay for these savings in time on board. The
mean ride ratio rises with Δ in each class. In the high class it
goes from 1.38 at Δ = 10 to 1.47 at Δ = 15 and reaches 1.64
at Δ = 30, although constraint (2) is satisfied throughout.
The objective function gives the search no reason to avoid
long rides that are within the limit.
3.1 Sensitivity to the ride-time limit
A wide window is of little use if the ride-time limit prevents
the detour that it would allow. We repeated the medium
class with a tighter limit, 1.25ti + 5, and with a looser one,
2ti + 15. Table 2 gives the results at the two middle values of
Δ. Under the tight limit the saving from the wider window
drops to 6.3%. Under the loose limit it is 9.6%, little more
than in the base case. An operator that keeps a strict
ride-time policy should therefore expect less from a change
in the window.
Table 2. Vehicle-hours in the medium class under three ride-time
limits
Ride-time limit (min)
Δ = 10
Δ = 15
Reduction
1.25t + 5
107.9
101.1
6.3%
1.5t + 10 (base)
99.8
91.1
8.7%
2t + 15
96.1
86.9
9.6%

--- page 3 of 3 ---
Time-window width in the static dial-a-ride problem
89
4. Discussion
The experiment gives the saving that an ideal scheduler
could take from a wider window. Several features of real
service are absent. Travel and service times are known
exactly, so a vehicle can be planned to arrive in the last
minute of a window without risk. A dispatcher who faces
uncertain traffic would hold back some of the window as
protection, and that part would no longer be available for
grouping trips. There are no cancellations, no-shows or
same-day requests. Driver shifts and meal breaks are not
represented; a vehicle-hour saved here is not necessarily an
hour that can be taken off a run. For all these reasons the
figures in Table 1 should be read as upper estimates.
Instance geometry also matters. We used one region, one
depot and one distribution of trip length. Passengers in rural
systems often travel several times farther than ours do, to a
few common destinations, and the effect of that pattern is
not known from this study.
5. Conclusion
Under deterministic conditions, widening a symmetric
pickup window from Δ = 10 to Δ = 15 reduces the
vehicle-hours needed to serve a fixed demand by between
5.6% and 11.1%, depending on demand. Further widening
yields less. Work on stochastic versions of the same
comparison is needed before the results are used to set
policy.
References
Cordeau, J.-F., & Laporte, G. (2007). The dial-a-ride problem:
models and algorithms. Annals of Operations Research, 153,
29–46.
Diana, M., & Dessouky, M. M. (2004). A new regret insertion
heuristic for solving large-scale dial-a-ride problems with time
windows. Transportation Research Part B, 38(6), 539–557.
Fu, L. (2002). A simulation model for evaluating advanced
dial-a-ride paratransit systems. Transportation Research Part A,
36(4), 291–307.
Jaw, J.-J., Odoni, A. R., Psaraftis, H. N., & Wilson, N. H. M.
(1986). A heuristic algorithm for the multi-vehicle advance
request dial-a-ride problem with time windows. Transportation
Research Part B, 20(3), 243–257.
```
