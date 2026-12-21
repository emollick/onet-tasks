# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAPC-2025-0418\_manuscript\_revised.docx

[Open the file](output/JAPC-2025-0418_manuscript_revised.docx) · Word document, 201 KB

Sandra Hunt (corresponding author), Rachel Morrison and Kyle Watson

Conestee Institute of Applied Computing, Greenville, South Carolina, USA. sandra.hunt@conesteeinstitute.edu

#### Abstract

A commission dyehouse must clean a dye jet whenever the next lot is lighter than the last, and cleaning can take up to four hours. We study the weekly problem of assigning lots to parallel jets of different capacity and ordering them so that the last jet finishes as early as possible. We propose IG-SB, an iterated greedy algorithm whose destruction step removes a block of consecutive lots next to an expensive cleaning. We compare IG-SB with two constructive rules, simulated annealing and a version with purely random removal on 60 generated instances with 30 to 120 lots and on 12 weekly order books from a working dyehouse. On both sets, IG-SB has the lowest average deviation from the best makespans found, and its advantage over each method is statistically significant. It is not best on every instance: the gain over random removal is small, and simulated annealing is better on most of the largest instances. Compared with a longest-processing-time rule, which approximates current practice, IG-SB shortens the makespan on the order books by 8.6 hours a week and removes 74% of the cleaning time. It runs in under one second and has few parameters.

**Keywords:** parallel machine scheduling; sequence-dependent setup times; iterated greedy; makespan; textile dyeing

#### 1 Introduction

Dyeing is the slowest step in many textile finishing plants. Fabric arrives in lots, each lot is dyed to one shade in a pressurized jet, and the jet is then emptied, cleaned if necessary, and loaded again. Cleaning is where the order of work matters. A white lot can be followed by a black one after a short rinse, but a black lot followed by a white one needs a full strip of the jet that lasts four hours. The same set of lots can therefore occupy the jets for very different lengths of time, depending on the order in which they are loaded.

Planners know this and try to run from light to dark. Doing so across several jets at once is difficult, because lots differ in weight and not every jet can hold every lot. A jet that is perfectly ordered by shade may still be the last to finish, and moving a lot to balance the load may break a run of similar shades on two jets. The planners we work with build the weekly load by hand on Monday morning and adjust it through the week.

In scheduling terms this is a parallel machine problem with machine eligibility and sequence-dependent setup times, and the goal is to minimize the makespan. The problem is NP-hard even with two identical machines and no setups, so exact methods are of limited use at the sizes that arise in practice, and heuristics are the usual choice (Pinedo, 2016).

Iterated greedy algorithms are attractive here because they are short, have few parameters and perform well on related problems (Ruiz and Stützle, 2007, 2008). They repeatedly remove some jobs from a schedule and insert them again greedily. In the standard form the jobs to be removed are drawn at random. Our starting point is the observation that in a dyehouse schedule most of the avoidable time sits in a few expensive cleanings. It makes sense to aim the removal at those places.

This paper makes two contributions. First, we describe a shade-block destruction step that selects an expensive cleaning at random, with probability proportional to its length, and removes a short run of consecutive lots on one side of it. Second, we evaluate the resulting algorithm, IG-SB, on generated instances and on 12 weeks of real order books from a commission dyehouse in Upstate South Carolina. The evaluation includes a version that differs only in removing all lots at random, so that the effect of the shade-block step can be seen on its own.

#### 2 Related work

Scheduling with setup times has a large literature. Allahverdi et al. (2008) survey about 300 papers and classify them by shop environment and by whether setups depend on the sequence. The next survey in the series, Allahverdi (2015), adds about 500 papers that appeared from mid-2006 to the end of 2014. For parallel machines with sequence-dependent setups, Lee and Pinedo (1997) combine a dispatching rule with simulated annealing to minimize total weighted tardiness. Their three-phase design, in which a constructive rule supplies the starting point for a search, is still common, and our simulated annealing baseline follows the same pattern.

The work of Vallada and Ruiz (2011) is close to ours. They minimize the makespan on unrelated parallel machines with setup times that depend on both the sequence and the machine. Their genetic algorithm combines a crossover that includes a limited local search with a fast local search on the offspring, and it is widely used as a benchmark. Our problem is simpler in one respect and more restricted in another. The dyeing time of a lot is the same on every jet that can hold it, but the capacity limits mean that many lots cannot go on every jet.

Constructive heuristics based on insertion go back to Nawaz et al. (1983), who sort jobs by decreasing processing time and insert each into the best position of a partial sequence. The idea carries over directly to parallel machines: the candidate positions are simply spread over several sequences. Ruiz and Stützle (2007) turned insertion into an iterative method for the permutation flowshop by alternating random destruction with greedy construction, and later extended it to setups that depend on the sequence (Ruiz and Stützle, 2008). They accept worse solutions with a probability set by a constant temperature, an idea taken from simulated annealing (Kirkpatrick et al., 1983).

Work on destruction rules other than uniform random removal is less common. Our rule uses knowledge of where setup time is being lost, which in a dyehouse can be read directly from the schedule.

#### 3 Problem definition

There are *n* lots and *m* jets. Lot *j* has weight *w_(j)*, dyeing time *p_(j)*, a shade class and a fiber type. Jet *i* has capacity *W_(i)* and can process lot *j* only if *w_(j)* ≤ *W_(i)*. The dyeing time does not depend on the jet. All lots are available at the start of the week, and once a lot is started it is not interrupted.

If lot *k* directly follows lot *j* on a jet, the jet is cleaned for *s_(jk)* minutes between them. The cleaning time is the sum of a shade part, given in Table 1, and 30 minutes for a lint flush if the two lots differ in fiber type. The shade part is strongly asymmetric: it is short when moving toward darker shades and long when moving toward lighter ones.

**Table 1.** Shade part of the cleaning time in minutes, from the shade of the lot just finished (row) to the shade of the next lot (column).

| **From / to** | **White** | **Pastel** | **Medium** | **Dark** | **Black** |
|---------------|-----------|------------|------------|----------|-----------|
| White         | 0         | 15         | 15         | 15       | 15        |
| Pastel        | 45        | 0          | 20         | 20       | 20        |
| Medium        | 90        | 60         | 0          | 30       | 30        |
| Dark          | 150       | 120        | 75         | 0        | 30        |
| Black         | 240       | 180        | 120        | 60       | 0         |

A solution assigns every lot to an eligible jet and orders the lots on each jet. Let *q*(*i*) be the number of lots on jet *i*, and write \[*i*, *k*\] for the lot in position *k* on that jet. The completion time of jet *i* is

*L_(i)* = ∑*_(k = 1)^(q(i))* ( *p_(\[i, k\])* + *s_(\[i, k−1\], \[i, k\])* ) (1)

Position 0 stands for the jet as it is at the start of the week. The jets are stripped over the weekend, so every jet starts clean and the first lot on a jet needs no cleaning: *s_(\[i, 0\], \[i, 1\])* = 0 for every jet *i*. We make the same assumption for the generated instances. The objective is to minimize the makespan

*C_(max)* = max { *L_(i)* : *i* = 1, …, *m* } (2)

In the three-field notation of Graham et al. (1979) the problem is *P* \| *M_(j)*, *s_(jk)* \| *C_(max)*. It contains the two-machine makespan problem without setups as a special case. Because setup times are sequence dependent, even the single-jet version is hard: it is an asymmetric traveling salesman path problem.

#### 4 Shade-block iterated greedy

IG-SB starts from a constructive solution and then repeats three steps until a time limit is reached: destruction, construction and acceptance. Algorithm 1 gives the outline. The parameters are the number of lots removed per iteration, *d*, the maximum block length, *b*, and the acceptance parameter *τ*. We use *d* = 6, *b* = 3 and *τ* = 0.4 throughout.

**Algorithm 1.** IG-SB.

> 1 *S* ← multiple insertion solution; *S_(best)* ← *S*
>
> 2 **while** time limit not reached **do**
>
> 3 *S*′ ← *S*
>
> 4 choose a cleaning in *S*′ with probability proportional to its length
>
> 5 remove from *S*′ up to *b* consecutive lots directly before or after that cleaning
>
> 6 remove further lots from *S*′ at random until *d* lots have been removed
>
> 7 **for each** removed lot, in random order **do**
>
> 8 insert it in the eligible position of *S*′ that gives the smallest makespan
>
> 9 **if** *S*′ is accepted (Section 4.4) **then** *S* ← *S*′
>
> 10 **if** *C_(max)*(*S*) \< *C_(max)*(*S_(best)*) **then** *S_(best)* ← *S*
>
> 11 **return** *S_(best)*

##### 4.1 Initial solution

Lots are sorted by decreasing dyeing time. Each is inserted in turn in the position, over all eligible jets, that gives the smallest makespan of the partial schedule. Ties are broken by the smallest added time on the jet concerned. This is the multiple insertion heuristic (MI), which we also report as a baseline.

##### 4.2 Shade-block destruction

A cleaning between two adjacent lots is selected by roulette wheel, with probability proportional to its length in the current schedule. With equal probability we then remove the run of *b* lots that starts just after the cleaning or the run of *b* lots that ends just before it. A run that would extend past the first lot on the jet is shifted to begin at that lot, and a run that reaches the last lot is cut short. The remaining *d* − *b* lots (or more, if the run was cut short) are removed one at a time, uniformly at random over the lots still in the schedule.

Removing a run rather than a single lot matters because dyehouse schedules contain groups of lots of the same shade. Moving one pale lot out of a group of three saves nothing, since the cleaning before the group is still needed. Moving the whole group removes the cleaning. The random part of the destruction keeps the search from returning to the same few places.

##### 4.3 Construction

The removed lots are put in random order and inserted one by one by the rule of Section 4.1. The added time of inserting lot *j* between lots *a* and *c* is *s_(aj)* + *p_(j)* + *s_(jc)* − *s_(ac)*, which is computed in constant time. A lot has at most *n* + *m* possible positions over all jets. Once the latest completion time among the other jets is known for each jet, which takes *O*(*m*) time, the makespan for each position also follows in constant time. Inserting one lot therefore takes *O*(*n* + *m*) time. Copying the schedule, choosing the cleaning and removing the lots add no higher-order term, so one iteration of IG-SB takes *O*(*d*(*n* + *m*)) time.

Unlike the algorithm of Ruiz and Stützle (2007), IG-SB applies no local search after construction. We did try one. Within the same time limit it was not better on any instance, because each iteration took much longer and far fewer could be completed. Section 5.4 gives the results.

##### 4.4 Acceptance

Let *S* be the current solution and *S*′ the new one. *S*′ replaces *S* if its makespan is smaller, or if the makespans are equal and the sum of the jet completion times is not larger. The second condition lets the search drift across plateaus, which are common because most moves do not touch the jet that finishes last. A worse solution is accepted with probability

exp ( − \[ *C_(max)*(*S*′) − *C_(max)*(*S*) \] / *T* ) (3)

where *T* is a constant temperature controlled by *τ*:

*T* = *τ* · ( ∑*_(j)* *p_(j)* ) / ( 10 *n* ) (4)

This is the form used by Ruiz and Stützle (2007), adapted to a single dyeing time per lot. With *τ* = 0.4, *T* is 4% of the mean dyeing time of the instance, and it stays fixed for the whole run.

#### 5 Computational experiments

##### 5.1 Test instances

The generated set has 60 instances: ten for each combination of *n* = 30, 60, 120 lots and *m* = 4, 8 jets. Every group of four jets has capacities of 300, 600, 600 and 1,200 lb. Lot weights are drawn so that about 36% of lots fit any jet, 46% need at least a 600 lb jet and 18% need a 1,200 lb jet. Shade classes are equally likely. Half of the lots are cotton, and the rest are split evenly between polyester and blends. Dyeing times are uniform over a range that depends on the shade: 150–240 minutes for white, 210–300 for pastel, 270–390 for medium, 360–480 for dark and 420–540 for black.

The mill set consists of 12 consecutive weekly order books, for the weeks of August 4 to October 20, 2025, from a commission dyehouse with six jets (two each of 300, 600 and 1,200 lb). The weeks contain between 55 and 96 lots. Compared with the generated set, the order books contain more white and black lots and fewer pastels. Table 2 summarizes both sets.

**Table 2.** Test instances. Total dyeing time is the mean over the instances in the row and excludes cleaning.

| **Set**   | **Lots n** | **Jets m** | **Instances** | **Total dyeing time (h)** |
|-----------|------------|------------|---------------|---------------------------|
| Generated | 30         | 4          | 10            | 168.4                     |
| Generated | 30         | 8          | 10            | 167.3                     |
| Generated | 60         | 4          | 10            | 339.6                     |
| Generated | 60         | 8          | 10            | 326.6                     |
| Generated | 120        | 4          | 10            | 661.9                     |
| Generated | 120        | 8          | 10            | 676.1                     |
| Mill      | 55–96      | 6          | 12            | 430.1                     |

##### 5.2 Methods compared

We compare IG-SB with five methods. LPT takes the lots in order of decreasing dyeing time and appends each to the eligible jet on which it would finish first, counting cleaning. Of the methods tested it is the closest to how the planners at the dyehouse load the jets today. MI is the insertion heuristic of Section 4.1. SA is simulated annealing that starts from the MI solution. With equal probability it moves a random lot to a random position or swaps two random lots. The temperature falls geometrically from the mean dyeing time to one minute over the run.

The other two methods are variants of IG-SB, each with one change. IG-RD removes all *d* lots uniformly at random, so lines 4 and 5 of Algorithm 1 are dropped. The initial solution, construction, acceptance rule, *d* and *τ* are the same. IG-SB-LS adds a local search after construction: each lot in turn, in random order, is taken out and put back in its best position, and this is repeated until nothing improves.

LPT and MI are deterministic and were run once on each instance. SA, IG-RD, IG-SB and IG-SB-LS were run ten times on each instance with different random seeds, and the same ten seeds were used for all four. All methods were coded in C and compiled with gcc 11.4 at optimization level -O2. The four methods with repeated runs stopped after the same CPU time, *n* × *m* milliseconds. The limit therefore grows with the size of the instance, from 120 ms for 30 lots on 4 jets to 960 ms for 120 lots on 8 jets, and it lies between 330 and 576 ms for the mill weeks. LPT and MI stop by themselves in under 1 ms. All runs were made on a desktop computer with an Intel Core i7-12700 processor and 32 GB of memory under Ubuntu 22.04, using one thread and one run at a time.

##### 5.3 Performance measure and tests

Makespans differ greatly between instances of different size, so we report the relative percentage deviation (RPD) of a method on an instance,

RPD = 100 · ( *C* − *C_(best)* ) / *C_(best)* (5)

where *C* is the makespan of the method, averaged over its ten runs if it has them, and *C_(best)* is the smallest makespan found for that instance in any run of any of the six methods. *C_(best)* is not a proven optimum.

Runs on the same instance are not independent observations, so each instance gives one RPD value per method. We compare IG-SB with each other method across instances by the two-sided Wilcoxon signed-rank test (Wilcoxon, 1945), separately for the 60 generated and the 12 mill instances. Pairs with no difference are dropped. Within each set, the *p*-values are adjusted for five comparisons by the method of Holm (1979), and we use a significance level of 0.05.

##### 5.4 Results

Table 3 gives the average RPD for each combination of *n* and *m* and for the mill set. IG-SB has the lowest average over the generated set and over the mill set, at 0.24% in both, and the lowest in four of the six generated groups. The exceptions are the groups with 8 jets and 30 lots, where IG-RD is slightly lower, and 8 jets and 120 lots, where SA is clearly lower (0.37% against 0.59%). The two constructive methods are far behind, at 15.6% for LPT and 10.0% for MI on the generated set and 12.1% and 7.7% on the mill set.

**Table 3.** Average RPD (%) from the best makespan found for each instance. Each generated group has ten instances and the mill set has twelve. The lowest value in each row is in bold.

| **Set**       | **Lots *n*** | **Jets *m*** | **LPT** | **MI** | **SA**   | **IG-RD** | **IG-SB** | **IG-SB-LS** |
|---------------|--------------|--------------|---------|--------|----------|-----------|-----------|--------------|
| Generated     | 30           | 4            | 15.18   | 9.18   | 0.48     | 0.11      | **0.07**  | 0.21         |
| Generated     | 30           | 8            | 24.11   | 15.02  | 0.53     | **0.22**  | 0.25      | 0.64         |
| Generated     | 60           | 4            | 14.67   | 9.17   | 0.41     | 0.22      | **0.12**  | 0.27         |
| Generated     | 60           | 8            | 18.56   | 15.44  | 0.54     | 0.32      | **0.31**  | 0.64         |
| Generated     | 120          | 4            | 10.50   | 3.47   | 0.37     | 0.37      | **0.13**  | 0.37         |
| Generated     | 120          | 8            | 10.50   | 8.02   | **0.37** | 0.70      | 0.59      | 0.78         |
| All generated | 30–120       | 4, 8         | 15.59   | 10.05  | 0.45     | 0.32      | **0.24**  | 0.48         |
| Mill          | 55–96        | 6            | 12.10   | 7.72   | 0.44     | 0.36      | **0.24**  | 0.55         |

Table 4 counts the instances on which IG-SB has a smaller, equal or larger mean makespan than each other method. IG-SB is better than LPT on all 72 instances and better than MI on 71, with one tie. Against SA it is better on 54, equal on 5 and worse on 13, and 8 of those 13 are among the ten instances with 120 lots on 8 jets. Against IG-RD it is better on 49, equal on 11 and worse on 12. Ten of those 12 have 30 or 60 lots on 8 jets. In these two groups together IG-SB is better on only 6 of 20 instances.

**Table 4.** Number of instances on which IG-SB is better than / equal to / worse than each other method, by mean makespan.

| **Set**       | **Lots *n*** | **Jets *m*** | **LPT**    | **MI**     | **SA**      | **IG-RD**    | **IG-SB-LS** |
|---------------|--------------|--------------|------------|------------|-------------|--------------|--------------|
| Generated     | 30           | 4            | 10 / 0 / 0 | 9 / 1 / 0  | 8 / 2 / 0   | 5 / 4 / 1    | 6 / 4 / 0    |
| Generated     | 30           | 8            | 10 / 0 / 0 | 10 / 0 / 0 | 8 / 1 / 1   | 3 / 2 / 5    | 9 / 1 / 0    |
| Generated     | 60           | 4            | 10 / 0 / 0 | 10 / 0 / 0 | 8 / 2 / 0   | 7 / 3 / 0    | 8 / 2 / 0    |
| Generated     | 60           | 8            | 10 / 0 / 0 | 10 / 0 / 0 | 8 / 0 / 2   | 3 / 2 / 5    | 9 / 1 / 0    |
| Generated     | 120          | 4            | 10 / 0 / 0 | 10 / 0 / 0 | 10 / 0 / 0  | 10 / 0 / 0   | 10 / 0 / 0   |
| Generated     | 120          | 8            | 10 / 0 / 0 | 10 / 0 / 0 | 2 / 0 / 8   | 10 / 0 / 0   | 10 / 0 / 0   |
| All generated | 30–120       | 4, 8         | 60 / 0 / 0 | 59 / 1 / 0 | 44 / 5 / 11 | 38 / 11 / 11 | 52 / 8 / 0   |
| Mill          | 55–96        | 6            | 12 / 0 / 0 | 12 / 0 / 0 | 10 / 0 / 2  | 11 / 0 / 1   | 12 / 0 / 0   |
| All           | 30–120       | 4, 6, 8      | 72 / 0 / 0 | 71 / 1 / 0 | 54 / 5 / 13 | 49 / 11 / 12 | 64 / 8 / 0   |

Table 5 gives the tests. The advantage of IG-SB over each of the five methods is significant in both sets after Holm’s correction. The differences from SA and IG-RD are small, however: on average 0.21 and 0.08 percentage points on the generated set, and 0.20 and 0.12 on the mill set. The tests describe each set as a whole and do not cancel the exceptions in Tables 3 and 4.

**Table 5.** Wilcoxon signed-rank tests on instance-level RPD. Differences are the RPD of the other method minus that of IG-SB, in percentage points, so a positive value favors IG-SB. The *p*-values are exact for the mill set and use the normal approximation for the generated set.

| **Set**        | **IG-SB compared with** | **Mean difference** | **Median difference** | ***p***  | **Holm-adjusted *p*** |
|----------------|-------------------------|---------------------|-----------------------|----------|-----------------------|
| Generated (60) | LPT                     | 15.34               | 12.47                 | \< 0.001 | \< 0.001              |
|                | MI                      | 9.80                | 8.35                  | \< 0.001 | \< 0.001              |
|                | SA                      | 0.21                | 0.21                  | \< 0.001 | \< 0.001              |
|                | IG-RD                   | 0.08                | 0.09                  | \< 0.001 | \< 0.001              |
|                | IG-SB-LS                | 0.24                | 0.22                  | \< 0.001 | \< 0.001              |
| Mill (12)      | LPT                     | 11.85               | 11.65                 | \< 0.001 | 0.002                 |
|                | MI                      | 7.47                | 7.34                  | \< 0.001 | 0.002                 |
|                | SA                      | 0.20                | 0.21                  | 0.012    | 0.012                 |
|                | IG-RD                   | 0.12                | 0.12                  | 0.001    | 0.003                 |
|                | IG-SB-LS                | 0.31                | 0.33                  | \< 0.001 | 0.002                 |

Figure 1 shows the spread behind the averages. On the generated set the boxes of SA, IG-RD and IG-SB overlap, and half of the IG-SB values are below 0.17%. No method with a time limit averages more than 1.4% above the best makespan on any instance. On the mill set, IG-SB is lower and the boxes are narrower. The spread of LPT and MI is much wider, with some schedules more than 30% above the best.

(picture: Box plots of instance-level RPD for SA, IG-RD, IG-SB and IG-SB-LS (panel a) and LPT and MI (panel b), generated and mill sets)

**Figure 1.** Instance-level RPD for each method. (a) Methods with a time limit. (b) Constructive methods, on their own scale. Boxes show the quartiles and the median, whiskers reach the last value within 1.5 times the interquartile range, and circles are values beyond that.

The local search does not pay for itself here. IG-SB-LS has an average RPD of 0.48% on the generated set and 0.55% on the mill set, about twice that of IG-SB, and it is not better on any instance (64 worse, 8 equal). Within the same time limit it completes about 9,200 iterations per run on average, against 142,000 for IG-SB. We have not tested a longer limit.

##### 5.5 Effect at the mill

Table 6 compares IG-SB with LPT on the 12 mill weeks. IG-SB takes 8.6 hours a week off the makespan on average, or 10.4%. The gain ranges from 6.0 to 15.7 hours and its median is 7.3 hours. Cleaning time, added up over the six jets, falls by 31.8 hours a week, from 42.7 to 11.0 hours. This removes 74% of the cleaning, and between 72% and 78% in every week.

**Table 6.** LPT and IG-SB on the 12 mill weeks: mean hours per week, mean reduction, and the smallest and largest reduction in a single week. Reductions are computed before rounding.

| **Hours per week**      | **LPT** | **IG-SB** | **Reduction** | **Smallest** | **Largest** |
|-------------------------|---------|-----------|---------------|--------------|-------------|
| Makespan                | 82.7    | 74.2      | 8.6 (10%)     | 6.0          | 15.7        |
| Cleaning time, all jets | 42.7    | 11.0      | 31.8 (74%)    | 26.3         | 37.7        |

Most of this gain comes from searching at all rather than from the shade-block step. The mean makespan on the mill set is 74.17 hours for IG-SB, 74.25 hours for IG-RD and 74.29 hours for SA, so the choice among these three is worth less than ten minutes a week on average.

Figure 2 shows an IG-SB schedule for one mill week. On each jet the lots form runs of one shade that mostly step from light to dark, and long cleanings are rare. The jets finish within a short time of each other.

(picture)

**Figure 2.** IG-SB schedule for the week of August 18, 2025 (instance W03, 60 lots, run 3). The dashed line marks the makespan of 59.4 hours.

#### 6 Discussion

The results support the idea of aiming the destruction step at expensive cleanings, but the gain is modest and it does not appear everywhere. IG-RD and IG-SB differ in nothing but this step, and the average RPD falls from 0.32% to 0.24% on the generated set and from 0.36% to 0.24% on the mill set. The gain is most consistent with 120 lots and on the mill weeks, and it is absent with 30 or 60 lots on 8 jets. A possible reason is that there is less cleaning to aim at in those two groups. IG-SB schedules there contain 0.7 and 1.4 hours of cleaning per jet, against 1.8 to 3.9 hours in the other groups and the mill set. We have not tested this explanation.

The comparison with MI shows how much is gained by continuing the search after the first solution, since IG-SB starts from the MI schedule. The comparison with simulated annealing is less clear-cut than the averages suggest. IG-SB is better on both sets as a whole, with three parameters that were not tuned for each size, but SA is better on 8 of the 10 instances with 120 lots on 8 jets. For loads of that size we would not recommend IG-SB over SA on this evidence.

From a practical point of view the short running time is as important as the quality of the schedule. Orders change during the week, and a planner who can rebuild the load in under a second could in principle do so each time a rush lot arrives or a shade has to be redone. This would need a version that starts from the lots already on the jets, which we have not built. The method also needs little data: lot weight, dyeing time, shade class and fiber type are all on the dye ticket.

The shade-block step is not specific to dyeing. Any process in which setups are long and asymmetric and in which similar jobs tend to be grouped, such as printing, injection molding or paint lines, could use the same rule with its own setup matrix.

The study has limits that matter for use in practice. First, the order books come from one dyehouse with six jets and cover 12 weeks of one year. Cleaning times, jet sizes and shade mix differ between mills, so the hours saved here are not a forecast for another mill. Second, standard times are treated as exact. They are rounded to the nearest five minutes, and in practice a lot may run over. A delay on one jet moves every later lot on it, so the makespans are planned values and not guaranteed finishing times. The average differences among IG-SB, IG-RD and SA on the mill weeks are a few minutes, which is too small to notice on the floor. The difference from LPT is much larger.

Third, the list of lots is fixed on Monday morning, with no rush lots and no redyes, and every jet starts clean. A schedule would have to be revised as the week changes, and part of the planned saving could be lost. Fourth, LPT is a stand-in for present practice. We did not compare IG-SB with the loads the planners actually ran. Planners also try to run from light to dark, which LPT ignores, so the saving over their real schedules may be smaller than the saving over LPT. Finally, we compared IG-SB only with methods we coded ourselves and not with a published algorithm for a closely related problem.

#### 7 Conclusion

We have presented IG-SB, an iterated greedy algorithm for scheduling dye jets with eligibility limits and sequence-dependent cleaning times. Its destruction step removes short blocks of lots beside expensive cleanings. In tests on 60 generated instances and 12 real order books, IG-SB had a lower average deviation from the best makespan found than a longest-processing-time rule, multiple insertion, simulated annealing and the same algorithm with random destruction. The differences are significant in both sets, but IG-SB is not best on every instance. The gain over random destruction is small, and simulated annealing was better on most instances with 120 lots on 8 jets. On the order books, IG-SB finished the week 8.6 hours earlier on average than the longest-processing-time rule and removed 74% of the cleaning time. The algorithm is simple to implement and fast enough for use at the planner's desk.

In future work we plan to add due dates and to treat the arrival of lots during the week. We also plan a comparison with the genetic algorithm of Vallada and Ruiz (2011). It was designed for unrelated machines without capacity limits, so it would first have to be adapted to eligible jets and tuned for this problem.

#### Acknowledgments

We thank the planning staff of the partner dyehouse for the order books and for many hours of patient explanation.

#### Data availability

The generated instances and all run results are available from the corresponding author. The mill order books are covered by an agreement with the dyehouse and cannot be shared.

#### References

Allahverdi, A. (2015). The third comprehensive survey on scheduling problems with setup times/costs. *European Journal of Operational Research*, 246(2), 345–378.

Allahverdi, A., Ng, C. T., Cheng, T. C. E., and Kovalyov, M. Y. (2008). A survey of scheduling problems with setup times or costs. *European Journal of Operational Research*, 187(3), 985–1032.

Graham, R. L., Lawler, E. L., Lenstra, J. K., and Rinnooy Kan, A. H. G. (1979). Optimization and approximation in deterministic sequencing and scheduling: a survey. *Annals of Discrete Mathematics*, 5, 287–326.

Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.

Kirkpatrick, S., Gelatt, C. D., and Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220(4598), 671–680.

Lee, Y. H., and Pinedo, M. (1997). Scheduling jobs on parallel machines with sequence-dependent setup times. *European Journal of Operational Research*, 100(3), 464–474.

Nawaz, M., Enscore, E. E., and Ham, I. (1983). A heuristic algorithm for the m-machine, n-job flow-shop sequencing problem. *Omega*, 11(1), 91–95.

Pinedo, M. L. (2016). *Scheduling: Theory, Algorithms, and Systems* (5th ed.). Springer.

Ruiz, R., and Stützle, T. (2007). A simple and effective iterated greedy algorithm for the permutation flowshop scheduling problem. *European Journal of Operational Research*, 177(3), 2033–2049.

Ruiz, R., and Stützle, T. (2008). An iterated greedy heuristic for the sequence dependent setup times flowshop problem with makespan and weighted tardiness objectives. *European Journal of Operational Research*, 187(3), 1143–1159.

Vallada, E., and Ruiz, R. (2011). A genetic algorithm for the unrelated parallel machine scheduling problem with sequence dependent setup times. *European Journal of Operational Research*, 211(3), 612–622.

Wilcoxon, F. (1945). Individual comparisons by ranking methods. *Biometrics Bulletin*, 1(6), 80–83.

## JAPC-2025-0418\_response\_to\_reviewers.docx

[Open the file](output/JAPC-2025-0418_response_to_reviewers.docx) · Word document, 44 KB

**Manuscript:** JAPC-2025-0418  
**Title:** Shade-Block Iterated Greedy for Scheduling Dye Jets with Sequence-Dependent Cleaning Times  
**Authors:** Sandra Hunt, Rachel Morrison and Kyle Watson  
**Journal:** Journal of Applied Production Computing

Dear Dr. Knight,

Thank you for the decision of April 13, 2026, and please pass on our thanks to both reviewers. Their comments have made the evaluation stronger and the paper more careful. We have followed every suggestion except one, the added genetic algorithm (R2.5), and we give our reasons there.

The new analysis changes what we claim. The main points are these:

- IG-SB is no longer said to be best “on every instance.” It is better than simulated annealing (SA) on 54 of 72 instances, equal on 5 and worse on 13. SA is better on 8 of the 10 largest instances (120 lots, 8 jets).

- The shade-block step does help, but by a small amount. Compared with the same algorithm with random destruction, the average deviation from the best makespan falls from 0.32% to 0.24% on the generated set and from 0.36% to 0.24% on the mill set. With 30 or 60 lots on 8 jets there is no gain.

- The advantage of IG-SB over every other method is statistically significant in both sets.

- On the mill instances IG-SB takes 8.6 hours a week off the makespan of the longest-processing-time rule (LPT) and removes 74% of the cleaning time.

All new and changed text in the revised manuscript is in blue. The main text is about 3,900 words and the abstract 195 words, within the limits you set. Each comment is quoted in full below, in gray, followed by our response. Section, table and figure numbers refer to the revised manuscript. Two subsections are new, so the former Section 5.3 (Results) is now Section 5.4, and the former Figure 1 is now Figure 2.

Sincerely,  
Sandra Hunt, Rachel Morrison and Kyle Watson

#### Reviewer 1

> This is a readable paper on a real scheduling problem, and the idea of steering the destruction step toward expensive cleanings is sensible. My concerns are with the evaluation.

**Response.** Thank you. We have rebuilt the evaluation along the lines you propose.

##### R1.1

> Table 3 averages makespans over instances that differ a great deal in scale. A mean over 4-jet and 8-jet instances says little, and the large instances dominate. Please report the average relative percentage deviation (RPD) from the best makespan found for each instance by any method in your experiments. Give it separately for each combination of n and m in the generated set and for the mill set.

**Response.** We agree, and the old table did hide something. Table 3 now gives the average RPD for each of the six combinations of *n* and *m* and for the mill set. The reference for each instance is the smallest makespan found in any run of any of the six methods, including the two variants added in this revision.

IG-SB has the lowest average on the generated set as a whole, on the mill set (0.24% in both) and in four of the six generated groups. With 30 lots on 8 jets, the version with random destruction is slightly lower (0.22% against 0.25%). With 120 lots on 8 jets, SA is lower (0.37% against 0.59%). The old table pooled 4 and 8 jets and did not show this.

**Where changed.** Section 5.3, Equation (5); Section 5.4, first paragraph and Table 3, which replaces the former table of mean makespans.

##### R1.2

> There is no statistical test. SA and IG-SB differ by a small fraction of a percent in Table 3, and the reader cannot tell whether that is noise. Note that ten runs on one instance are not ten independent observations. Average the runs for each instance first, then compare IG-SB with each other method across instances using the Wilcoxon signed-rank test, with Holm's correction for the number of comparisons. Please do this for the generated set and the mill set separately.

**Response.** Done as you describe. We averaged the ten runs first, so each instance gives one RPD value per method. We then ran two-sided Wilcoxon signed-rank tests across instances, with Holm’s correction for five comparisons within each set.

IG-SB is significantly better than each of the five other methods in both sets. Against SA the adjusted *p*-value is below 0.001 on the generated set and 0.012 on the mill set. Against random destruction it is below 0.001 and 0.003. The same tests on mean makespan in minutes instead of RPD lead to the same conclusions (largest adjusted *p* = 0.021, for SA on the mill set).

We also say that the differences from SA and random destruction are small, and that a test over a whole set does not cancel the exceptions in particular groups.

**Where changed.** Section 5.3, last paragraph; Section 5.4, Table 5 and the paragraph before it. Wilcoxon (1945) and Holm (1979) are added to the references.

##### R1.3

> The central claim is that shade-block destruction is better than random destruction, but this is never tested. Please include a version of your algorithm that is identical except that all d lots are removed at random.

**Response.** We have added this version as IG-RD. It uses the same code, initial solution, construction, acceptance rule, *d*, *τ*, time limit and seeds as IG-SB. Only the destruction step differs.

The shade-block step helps overall, but modestly. The average RPD falls from 0.32% to 0.24% on the generated set and from 0.36% to 0.24% on the mill set, and both differences are significant. IG-SB is better on 49 instances, equal on 11 and worse on 12.

The gain is not uniform. With 120 lots IG-SB is better on all 20 instances, and on the mill set on 11 of 12. With 30 or 60 lots on 8 jets it is better on only 6 of 20 and worse on 10. We now say this plainly. We offer one possible reason, that these schedules contain the least cleaning per jet, and state that we have not tested it.

**Where changed.** Section 1, last paragraph; Section 5.2, second paragraph; Section 5.4, Tables 3 to 5 and Figure 1; Section 5.5, paragraph after Table 6; Section 6, first paragraph; Section 7; Abstract.

##### R1.4

> The abstract, Section 6 and Section 7 state that IG-SB outperforms all other methods "on every instance." A table of means cannot support that. Please give the number of instances on which IG-SB is better than, equal to and worse than each other method, and word the claim to match.

**Response.** You are right, and the claim was wrong. We have removed it in all three places. Comparing the mean makespan for each instance, the counts over all 72 instances are as follows. Table 4 in the manuscript breaks them down by size and set.

| **IG-SB compared with**      | **Better** | **Equal** | **Worse** |
|------------------------------|------------|-----------|-----------|
| LPT                          | 72         | 0         | 0         |
| MI                           | 71         | 1         | 0         |
| SA                           | 54         | 5         | 13        |
| IG-RD (random destruction)   | 49         | 11        | 12        |
| IG-SB-LS (with local search) | 64         | 8         | 0         |

The abstract, discussion and conclusion now say that IG-SB has the lowest average deviation on both sets and is not best on every instance. They also say that SA is better on most of the largest instances.

**Where changed.** Abstract; Section 5.4, Table 4 and the paragraph before it; Section 6, first and second paragraphs; Section 7, first paragraph.

##### R1.5

> Two definitions are missing. In Equation (1), the sum starts at k = 1, so the lot in position 0 appears in the setup term but is not defined. Is a jet clean at the start of the week? In Equation (3), T is said to be "controlled by τ" but the formula is not given.

**Response.** Both are now defined. Yes, every jet is clean at the start of the week, because the jets are stripped over the weekend. The first lot on a jet therefore needs no cleaning, and the setup term for position 0 is zero. The generated instances use the same assumption.

The temperature is *T* = *τ* · (∑*_(j)* *p_(j)*) / (10*n*), the form used by Ruiz and Stützle (2007). With *τ* = 0.4 this is 4% of the mean dyeing time of the instance, and it stays fixed during a run.

**Where changed.** Section 3, text between Equations (1) and (2); Section 4.4, new Equation (4) and the paragraph after it.

##### R1.6

> A box plot of the instance-level RPD for each method would show the spread much better than another column of averages. The two constructive methods may need to be left out or drawn on their own scale.

**Response.** Added. Panel (a) shows the four methods with a time limit and panel (b) shows LPT and MI on their own scale. The generated and mill sets are drawn separately in both.

**Where changed.** Section 5.4, new Figure 1 and the paragraph before it.

##### R1.7

> Minor: "sequence dependant" in Section 3; "the the same time limit" in Section 5.2.

**Response.** Both are corrected, with thanks. The second sentence was also rewritten in answer to R2.3.

**Where changed.** Section 3, last paragraph; Section 5.2, last paragraph.

#### Reviewer 2

> I enjoyed this paper. Having 12 weeks of real order books is a strength and I would like to see more made of them.

**Response.** Thank you. The mill results now have their own subsection, Section 5.5.

##### R2.1

> What does the method mean for the mill? The authors say that LPT is the closest to present practice. Please report how many hours a week IG-SB would take off the makespan compared with LPT on the mill instances, and how much of the cleaning time it removes.

**Response.** IG-SB takes 8.6 hours a week off the LPT makespan on average, from 82.7 to 74.2 hours, or 10.4%. The weekly gain ranges from 6.0 to 15.7 hours, with a median of 7.3. Cleaning time, added up over the six jets, falls from 42.7 to 11.0 hours a week. This is a reduction of 31.8 hours, or 74%. (Reductions are computed before rounding.)

We add two cautions in the paper. First, most of this gain would also be obtained with random destruction or SA, whose mean makespans are within ten minutes of that of IG-SB. Second, LPT is a stand-in for present practice. Planners also try to run from light to dark, which LPT ignores, so the saving over the loads they actually run may be smaller.

**Where changed.** New Section 5.5 and Table 6; Section 6, last paragraph; Section 7, first paragraph; Abstract.

##### R2.2

> Most iterated greedy algorithms apply a local search after construction. Section 4.3 says this one does not, without giving a reason. Did the authors try it? If so, what happened?

**Response.** We did try it, and we should have said so. The version with local search, IG-SB-LS, takes out each lot in random order, puts it back in its best position, and repeats until nothing improves. It is now part of the comparison.

Within the same time limit it is not better than IG-SB on any instance: 64 are worse and 8 equal. Its average RPD is 0.48% on the generated set and 0.55% on the mill set, about twice that of IG-SB. The reason is the cost of the local search. IG-SB-LS completes about 9,200 iterations per run on average, against 142,000 for IG-SB. We have not tested a longer limit, and the paper says so.

**Where changed.** Section 4.3, last paragraph; Section 5.2, second paragraph; Section 5.4, Tables 3 to 5, Figure 1 and last paragraph.

##### R2.3

> The stopping rule is described only as "the same time limit." Please state the limit, whether it depends on instance size, and the computer used.

**Response.** The limit is *n* × *m* milliseconds of CPU time, so it does depend on size. It runs from 120 ms (30 lots, 4 jets) to 960 ms (120 lots, 8 jets), and from 330 to 576 ms for the mill weeks. It is the same for SA and all three iterated greedy versions. LPT and MI stop by themselves in under 1 ms.

All runs used one thread of a desktop computer with an Intel Core i7-12700 processor and 32 GB of memory, under Ubuntu 22.04, one run at a time. The code was compiled with gcc 11.4 at level -O2.

**Where changed.** Section 5.2, last paragraph.

##### R2.4

> The complexity given in Section 4.3 looks wrong. If the added time for each position is computed in constant time, as the authors say, then inserting one lot does not cost O(n²). Please correct the expression for one iteration and include the number of jets.

**Response.** You are right. A lot has at most *n* + *m* possible positions over all jets, and each is evaluated in constant time, so inserting one lot takes *O*(*n* + *m*) time. One iteration inserts *d* lots and takes *O*(*d*(*n* + *m*)) time. This replaces *O*(*dn*²).

**Where changed.** Section 4.3, first paragraph.

##### R2.5

> The authors should add the genetic algorithm of Vallada and Ruiz (2011) to the comparison. It was designed for parallel machines with sequence-dependent setups and makespan, and is widely used as a benchmark.

**Response.** We thank the reviewer for this suggestion. We agree that this is an important algorithm for a closely related problem, and the paper now discusses it. After careful thought, we have decided not to add it to the experiments in this revision.

The algorithm was designed for unrelated machines without capacity limits. In our problem many lots fit only some of the jets, so we would have to adapt the algorithm to eligible jets and then tune it for these instances. We would be comparing IG-SB with our own adaptation, and a weak adaptation would be unfair to the original method. To do this well is a study of its own, and we would rather do it properly than quickly.

We have therefore listed the comparison as future work. We also state as a limit of the study that IG-SB has been compared only with methods we coded ourselves, and not with a published algorithm for a closely related problem. Our claims are worded to cover only the methods we tested.

**Where changed.** Section 2, second paragraph (discussion); Section 6, last paragraph (limit); Section 7, last paragraph (future work). No experiment was added.

##### R2.6

> Section 2 stops at 2008 for setup-time scheduling. At the least it should discuss:
>
> Allahverdi, A. (2015). The third comprehensive survey on scheduling problems with setup times/costs. European Journal of Operational Research, 246(2), 345–378.
>
> Vallada, E., and Ruiz, R. (2011). A genetic algorithm for the unrelated parallel machine scheduling problem with sequence dependent setup times. European Journal of Operational Research, 211(3), 612–622.

**Response.** Both are now discussed and cited. The survey is introduced as the successor to Allahverdi et al. (2008). For Vallada and Ruiz (2011) we describe the problem and the method, and explain how our problem differs: the dyeing time is the same on every jet that can hold a lot, but not every jet can hold every lot.

**Where changed.** Section 2, first and second paragraphs; References.

##### R2.7

> The paper has no statement of its limits. One dyehouse, standard times treated as exact, and a fixed list of lots at the start of the week are all reasonable choices, but readers should be told what they mean for use in practice.

**Response.** We have added two paragraphs on limits, which cover your three points and what each means in practice:

- **One dyehouse.** The hours saved are not a forecast for another mill.

- **Standard times.** The makespans are planned values and not guaranteed finishing times. The few minutes between the best methods would not be noticed on the floor. The difference from LPT is much larger.

- **Fixed list of lots.** Rush lots and redyes would force revisions during the week, and part of the planned saving could be lost.

We added two further limits: LPT is only a stand-in for present practice, and we did not compare with a published algorithm. We also qualified the remark in Section 6 about rebuilding the load during the week. This would need a version that starts from the lots already on the jets, which we have not built.

**Where changed.** Section 6, third paragraph (rebuilding the load) and last two paragraphs (limits).
