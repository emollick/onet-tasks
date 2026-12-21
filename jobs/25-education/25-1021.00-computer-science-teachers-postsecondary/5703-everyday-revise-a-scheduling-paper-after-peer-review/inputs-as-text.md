# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAPC-2025-0418\_decision\_and\_reviews.pdf

[Open the file](inputs/JAPC-2025-0418_decision_and_reviews.pdf) · PDF, 27 KB

```
--- page 1 of 3 ---
JAPC-2025-0418
Page 1
Journal of Applied Production Computing
Editorial Office
April 13, 2026
Dr. Sandra Hunt
Conestee Institute of Applied Computing
Greenville, South Carolina
Manuscript JAPC-2025-0418
Shade-Block Iterated Greedy for Scheduling Dye Jets with Sequence-Dependent Cleaning Times
Hunt, Morrison and Watson
Decision: minor revision
Dear Dr. Hunt,
Two reviewers have now read your manuscript, and their comments follow. Both find the problem well
chosen and the paper clearly written, and both would like to see it published once the evaluation is
stronger. I agree with them. The main points are the way results are reported, the missing statistical
comparison, and evidence that the shade-block step itself is what helps.
I would be glad to receive a revised version by May 8, 2026. I expect to decide on it without another
full round of review, so please make your response complete. The revision should include:
1.
A revised manuscript (Word) with all new or changed text in blue. Text you delete need not be
shown. The main text, from the Introduction through the Conclusion, may be up to 4,000 words,
not counting tables, captions and references. The abstract may be up to 200 words.
2.
A response to reviewers (Word) that quotes each comment in full, answers it, and says where in
the manuscript the change was made. If you decide not to follow a suggestion, please say why.
Thank you for sending this work to the journal.
Sincerely,
Donald Knight
Associate Editor

--- page 2 of 3 ---
JAPC-2025-0418
Page 2
Reviewer 1
This is a readable paper on a real scheduling problem, and the idea of steering the destruction step
toward expensive cleanings is sensible. My concerns are with the evaluation.
R1.1
Table 3 averages makespans over instances that differ a great deal in scale. A mean over 4-jet
and 8-jet instances says little, and the large instances dominate. Please report the average
relative percentage deviation (RPD) from the best makespan found for each instance by any
method in your experiments. Give it separately for each combination of n and m in the
generated set and for the mill set.
R1.2
There is no statistical test. SA and IG-SB differ by a small fraction of a percent in Table 3, and
the reader cannot tell whether that is noise. Note that ten runs on one instance are not ten
independent observations. Average the runs for each instance first, then compare IG-SB with
each other method across instances using the Wilcoxon signed-rank test, with Holm's
correction for the number of comparisons. Please do this for the generated set and the mill set
separately.
R1.3
The central claim is that shade-block destruction is better than random destruction, but this is
never tested. Please include a version of your algorithm that is identical except that all d lots
are removed at random.
R1.4
The abstract, Section 6 and Section 7 state that IG-SB outperforms all other methods "on every
instance." A table of means cannot support that. Please give the number of instances on which
IG-SB is better than, equal to and worse than each other method, and word the claim to match.
R1.5
Two definitions are missing. In Equation (1), the sum starts at k = 1, so the lot in position 0
appears in the setup term but is not defined. Is a jet clean at the start of the week? In Equation
(3), T is said to be "controlled by τ" but the formula is not given.
R1.6
A box plot of the instance-level RPD for each method would show the spread much better than
another column of averages. The two constructive methods may need to be left out or drawn on
their own scale.
R1.7
Minor: "sequence dependant" in Section 3; "the the same time limit" in Section 5.2.
Reviewer 2
I enjoyed this paper. Having 12 weeks of real order books is a strength and I would like to see more
made of them.
R2.1
What does the method mean for the mill? The authors say that LPT is the closest to present
practice. Please report how many hours a week IG-SB would take off the makespan compared
with LPT on the mill instances, and how much of the cleaning time it removes.
R2.2
Most iterated greedy algorithms apply a local search after construction. Section 4.3 says this
one does not, without giving a reason. Did the authors try it? If so, what happened?
R2.3
The stopping rule is described only as "the same time limit." Please state the limit, whether it
depends on instance size, and the computer used.

--- page 3 of 3 ---
JAPC-2025-0418
Page 3
R2.4
The complexity given in Section 4.3 looks wrong. If the added time for each position is
computed in constant time, as the authors say, then inserting one lot does not cost O(n2).
Please correct the expression for one iteration and include the number of jets.
R2.5
The authors should add the genetic algorithm of Vallada and Ruiz (2011) to the comparison. It
was designed for parallel machines with sequence-dependent setups and makespan, and is
widely used as a benchmark.
R2.6
Section 2 stops at 2008 for setup-time scheduling. At the least it should discuss:
Allahverdi, A. (2015). The third comprehensive survey on scheduling problems with setup
times/costs. European Journal of Operational Research, 246(2), 345–378.
Vallada, E., and Ruiz, R. (2011). A genetic algorithm for the unrelated parallel machine
scheduling problem with sequence dependent setup times. European Journal of Operational
Research, 211(3), 612–622.
R2.7
The paper has no statement of its limits. One dyehouse, standard times treated as exact, and a
fixed list of lots at the start of the week are all reasonable choices, but readers should be told
what they mean for use in practice.
```

## JAPC-2025-0418\_manuscript\_as\_submitted.docx

[Open the file](inputs/JAPC-2025-0418_manuscript_as_submitted.docx) · Word document, 103 KB

Sandra Hunt (corresponding author), Rachel Morrison and Kyle Watson

Conestee Institute of Applied Computing, Greenville, South Carolina, USA. sandra.hunt@conesteeinstitute.edu

#### Abstract

A commission dyehouse must clean a dye jet whenever the next lot is lighter than the last, and cleaning can take up to four hours. We study the weekly problem of assigning lots to parallel jets of different capacity and ordering them so that the last jet finishes as early as possible. We propose IG-SB, an iterated greedy algorithm whose destruction step removes a block of consecutive lots next to an expensive cleaning, in place of the purely random removal used in earlier work. We compare IG-SB with a longest-processing-time rule, a multiple insertion heuristic and simulated annealing on 60 generated instances with 30 to 120 lots and on 12 weekly order books from a working dyehouse. IG-SB outperforms all competing methods on every instance. It runs in under one second and has few parameters, which makes it suitable for daily use by production planners.

**Keywords:** parallel machine scheduling; sequence-dependent setup times; iterated greedy; makespan; textile dyeing

#### 1 Introduction

Dyeing is the slowest step in many textile finishing plants. Fabric arrives in lots, each lot is dyed to one shade in a pressurized jet, and the jet is then emptied, cleaned if necessary, and loaded again. Cleaning is where the order of work matters. A white lot can be followed by a black one after a short rinse, but a black lot followed by a white one needs a full strip of the jet that lasts four hours. The same set of lots can therefore occupy the jets for very different lengths of time, depending on the order in which they are loaded.

Planners know this and try to run from light to dark. Doing so across several jets at once is difficult, because lots differ in weight and not every jet can hold every lot. A jet that is perfectly ordered by shade may still be the last to finish, and moving a lot to balance the load may break a run of similar shades on two jets. The planners we work with build the weekly load by hand on Monday morning and adjust it through the week.

In scheduling terms this is a parallel machine problem with machine eligibility and sequence-dependent setup times, and the goal is to minimize the makespan. The problem is NP-hard even with two identical machines and no setups, so exact methods are of limited use at the sizes that arise in practice, and heuristics are the usual choice (Pinedo, 2016).

Iterated greedy algorithms are attractive here because they are short, have few parameters and perform well on related problems (Ruiz and Stützle, 2007, 2008). They repeatedly remove some jobs from a schedule and insert them again greedily. In the standard form the jobs to be removed are drawn at random. Our starting point is the observation that in a dyehouse schedule most of the avoidable time sits in a few expensive cleanings. It makes sense to aim the removal at those places.

This paper makes two contributions. First, we describe a shade-block destruction step that selects an expensive cleaning at random, with probability proportional to its length, and removes a short run of consecutive lots on one side of it. Second, we evaluate the resulting algorithm, IG-SB, on generated instances and on 12 weeks of real order books from a commission dyehouse in Upstate South Carolina.

#### 2 Related work

Scheduling with setup times has a large literature. Allahverdi et al. (2008) survey about 300 papers and classify them by shop environment and by whether setups depend on the sequence. For parallel machines with sequence-dependent setups, Lee and Pinedo (1997) combine a dispatching rule with simulated annealing to minimize total weighted tardiness. Their three-phase design, in which a constructive rule supplies the starting point for a search, is still common, and our simulated annealing baseline follows the same pattern.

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

and the objective is to minimize the makespan

*C_(max)* = max { *L_(i)* : *i* = 1, …, *m* } (2)

In the three-field notation of Graham et al. (1979) the problem is *P* \| *M_(j)*, *s_(jk)* \| *C_(max)*. It contains the two-machine makespan problem without setups as a special case. Because setup times are sequence dependant, even the single-jet version is hard: it is an asymmetric traveling salesman path problem.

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

The removed lots are put in random order and inserted one by one by the rule of Section 4.1. The added time of inserting lot *j* between lots *a* and *c* is *s_(aj)* + *p_(j)* + *s_(jc)* − *s_(ac)*, which is computed in constant time. One iteration of IG-SB therefore takes *O*(*dn*²) time. Unlike the algorithm of Ruiz and Stützle (2007), IG-SB applies no local search after construction.

##### 4.4 Acceptance

Let *S* be the current solution and *S*′ the new one. *S*′ replaces *S* if its makespan is smaller, or if the makespans are equal and the sum of the jet completion times is not larger. The second condition lets the search drift across plateaus, which are common because most moves do not touch the jet that finishes last. A worse solution is accepted with probability

exp ( − \[ *C_(max)*(*S*′) − *C_(max)*(*S*) \] / *T* ) (3)

where *T* is a constant temperature controlled by *τ*.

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

We compare IG-SB with three methods. LPT takes the lots in order of decreasing dyeing time and appends each to the eligible jet on which it would finish first, counting cleaning. Of the methods tested it is the closest to how the planners at the dyehouse load the jets today. MI is the insertion heuristic of Section 4.1. SA is simulated annealing that starts from the MI solution. With equal probability it moves a random lot to a random position or swaps two random lots. The temperature falls geometrically from the mean dyeing time to one minute over the run.

LPT and MI are deterministic and were run once on each instance. SA and IG-SB were run ten times on each instance with different random seeds. All methods were coded in C, and SA and IG-SB were given the the same time limit on each instance.

##### 5.3 Results

Table 3 gives the mean makespan for the instances of each size and for the mill set. IG-SB has the lowest mean in every row. The two constructive methods are far behind: across all 72 instances the mean makespan of MI is 81.53 hours and that of IG-SB is 75.93 hours. Simulated annealing is much closer, at 76.06 hours.

**Table 3.** Mean makespan in hours. SA and IG-SB are averaged over ten runs per instance. The lowest value in each row is in bold.

| **Instances**      | **Number** | **LPT** | **MI** | **SA** | **IG-SB**  |
|--------------------|------------|---------|--------|--------|------------|
| Generated, n = 30  | 20         | 40.86   | 38.45  | 34.93  | **34.81**  |
| Generated, n = 60  | 20         | 75.99   | 72.88  | 65.87  | **65.69**  |
| Generated, n = 120 | 20         | 141.42  | 134.45 | 128.46 | **128.35** |
| Mill               | 12         | 82.74   | 79.58  | 74.29  | **74.17**  |
| All                | 72         | 85.53   | 81.53  | 76.06  | **75.93**  |

Figure 1 shows an IG-SB schedule for one mill week. On each jet the lots form runs of one shade that mostly step from light to dark, and long cleanings are rare. The jets finish within a short time of each other.

(picture)

**Figure 1.** IG-SB schedule for the week of August 18, 2025 (instance W03, 60 lots, run 3). The dashed line marks the makespan of 59.4 hours.

#### 6 Discussion

The results support the idea of aiming the destruction step at expensive cleanings. IG-SB beats every other method on every instance we tested, both generated and real, and it does so with three parameters that were not tuned for each size. The comparison with MI shows how much is gained by continuing the search after the first solution, since IG-SB starts from the MI schedule. The comparison with simulated annealing shows that a few well-chosen removals per iteration are worth more than a large number of small random moves.

From a practical point of view the short running time is as important as the quality of the schedule. Orders change during the week, and a planner who can rebuild the load in under a second can do so each time a rush lot arrives or a shade has to be redone. The method also needs little data: lot weight, dyeing time, shade class and fiber type are all on the dye ticket.

The shade-block step is not specific to dyeing. Any process in which setups are long and asymmetric and in which similar jobs tend to be grouped, such as printing, injection molding or paint lines, could use the same rule with its own setup matrix.

#### 7 Conclusion

We have presented IG-SB, an iterated greedy algorithm for scheduling dye jets with eligibility limits and sequence-dependent cleaning times. Its destruction step removes short blocks of lots beside expensive cleanings. In tests on 60 generated instances and 12 real order books, IG-SB outperformed a longest-processing-time rule, multiple insertion and simulated annealing on every instance. The algorithm is simple to implement and fast enough for use at the planner's desk. In future work we plan to add due dates and to treat the arrival of lots during the week.

#### Acknowledgments

We thank the planning staff of the partner dyehouse for the order books and for many hours of patient explanation.

#### Data availability

The generated instances and all run results are available from the corresponding author. The mill order books are covered by an agreement with the dyehouse and cannot be shared.

#### References

Allahverdi, A., Ng, C. T., Cheng, T. C. E., and Kovalyov, M. Y. (2008). A survey of scheduling problems with setup times or costs. *European Journal of Operational Research*, 187(3), 985–1032.

Graham, R. L., Lawler, E. L., Lenstra, J. K., and Rinnooy Kan, A. H. G. (1979). Optimization and approximation in deterministic sequencing and scheduling: a survey. *Annals of Discrete Mathematics*, 5, 287–326.

Kirkpatrick, S., Gelatt, C. D., and Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220(4598), 671–680.

Lee, Y. H., and Pinedo, M. (1997). Scheduling jobs on parallel machines with sequence-dependent setup times. *European Journal of Operational Research*, 100(3), 464–474.

Nawaz, M., Enscore, E. E., and Ham, I. (1983). A heuristic algorithm for the m-machine, n-job flow-shop sequencing problem. *Omega*, 11(1), 91–95.

Pinedo, M. L. (2016). *Scheduling: Theory, Algorithms, and Systems* (5th ed.). Springer.

Ruiz, R., and Stützle, T. (2007). A simple and effective iterated greedy algorithm for the permutation flowshop scheduling problem. *European Journal of Operational Research*, 177(3), 2033–2049.

Ruiz, R., and Stützle, T. (2008). An iterated greedy heuristic for the sequence dependent setup times flowshop problem with makespan and weighted tardiness objectives. *European Journal of Operational Research*, 187(3), 1143–1159.

## README\_runs.txt

[Open the file](inputs/README_runs.txt) · text, 3 KB

```
JAPC-2025-0418  run log and settings
Kyle Watson, last updated Nov 25 2025
=====================================

FILES
all_runs.csv     one row per run
instances.csv    one row per instance (60 generated, 12 mill weeks)

all_runs.csv COLUMNS
instance        matches instances.csv. Gnnn-m-kk = generated, nnn lots, m jets. Wkk = mill week
method          LPT, MI, SA, IG-RD, IG-SB, IG-SB-LS
run, seed       ten runs for the random methods, run 1 only for LPT and MI (no seed)
makespan_min    makespan in minutes
cleaning_min    cleaning time in minutes, added up over all jets
iterations      iterations (IG) or moves tried (SA) in the time limit
t_best_ms       CPU time when the best solution was found
cpu_ms          CPU time used
status          OK = final runs, what the paper uses
                PILOT = settings check from early Nov at one fifth of the time limit
                (G060-4-01, W01 and W02 only). Not part of the results, leave out.

OK rows: 72 x 2 (LPT, MI) + 72 x 4 x 10 = 3,024.

METHODS
LPT, MI, SA, IG-SB   as in the paper
IG-RD      same as IG-SB but all d = 6 lots are removed at random. No shade block.
           Everything else is the same code (start, construction, acceptance, d, tau).
IG-SB-LS   IG-SB plus a local search after construction: take each lot out in random
           order, put it back in its best position, repeat until nothing improves.
Neither IG-RD nor IG-SB-LS made it into the submission. Sandra wanted it short.

SETTINGS
IG (all)   d = 6, b = 3 (b not used in IG-RD), tau = 0.4
           T = tau * (sum of dyeing times p_j) / (10 * n), fixed for the whole run.
           Works out to 4% of the mean dyeing time. Same form as Ruiz & Stutzle 2007.
SA         start = MI. Start temp = mean dyeing time, end temp = 1 min, geometric.
Time limit n x m milliseconds of CPU time, same for SA, IG-RD, IG-SB, IG-SB-LS.
           Shortest 120 ms (30 lots, 4 jets), longest 960 ms (120 lots, 8 jets).
           LPT and MI just run to the end, under 1 ms.
Seeds      1000 x row number in instances.csv + run. Same seeds for all four methods.

First lot on a jet: no cleaning charged. Jets are stripped over the weekend, so every
jet starts the week clean. Same assumption for the generated set.

MACHINE
Dell OptiPlex in the 2nd floor lab, Intel Core i7-12700, 32 GB RAM, Ubuntu 22.04,
gcc 11.4 with -O2. One thread per run, one run at a time.

MILL DATA
Order books came from Earl Perez as weekly planning sheets. Dyeing times are the mill's
standard times, to the nearest 5 min. Lots are as booked on Monday morning, no rush lots
or redyes. Cleaning times (Table 1) are the mill's standard times too, from the same sheet.
Earl says LPT is close to what the planners do: biggest job first, onto whichever jet
frees up soonest.
```

## all\_runs.csv

[Open the file](inputs/all_runs.csv) · CSV table, 162 KB

| instance | method | run | seed | makespan\_min | cleaning\_min | iterations | t\_best\_ms | cpu\_ms | status |
|---|---|---|---|---|---|---|---|---|---|
| G060-4-01 | SA | 1 | 21001 | 5404 | 700 | 354880 | 45.1 | 48.0 | PILOT |
| G060-4-01 | SA | 2 | 21002 | 5399 | 725 | 384192 | 47.0 | 48.0 | PILOT |
| G060-4-01 | SA | 3 | 21003 | 5394 | 680 | 494592 | 47.6 | 48.0 | PILOT |
| G060-4-01 | SA | 4 | 21004 | 5419 | 735 | 388224 | 47.5 | 48.0 | PILOT |
| G060-4-01 | SA | 5 | 21005 | 5450 | 910 | 391808 | 42.8 | 48.0 | PILOT |
| G060-4-01 | SA | 6 | 21006 | 5434 | 825 | 385280 | 47.1 | 48.0 | PILOT |
| G060-4-01 | SA | 7 | 21007 | 5403 | 735 | 362240 | 46.1 | 48.0 | PILOT |
| G060-4-01 | SA | 8 | 21008 | 5407 | 750 | 458880 | 46.8 | 48.0 | PILOT |
| G060-4-01 | SA | 9 | 21009 | 5392 | 690 | 460096 | 44.3 | 48.0 | PILOT |
| G060-4-01 | SA | 10 | 21010 | 5434 | 840 | 339840 | 47.8 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 1 | 21001 | 5378 | 610 | 16396 | 5.9 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 2 | 21002 | 5395 | 600 | 13751 | 1.6 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 3 | 21003 | 5378 | 580 | 16090 | 41.6 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 4 | 21004 | 5385 | 605 | 16537 | 2.2 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 5 | 21005 | 5386 | 655 | 15989 | 17.7 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 6 | 21006 | 5381 | 620 | 16169 | 24.6 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 7 | 21007 | 5387 | 570 | 16068 | 16.2 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 8 | 21008 | 5375 | 600 | 20071 | 3.8 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 9 | 21009 | 5367 | 550 | 16573 | 24.2 | 48.0 | PILOT |
| G060-4-01 | IG-SB | 10 | 21010 | 5379 | 600 | 20304 | 46.2 | 48.0 | PILOT |
| W01 | SA | 1 | 61001 | 4135 | 640 | 641216 | 82.7 | 82.8 | PILOT |
| W01 | SA | 2 | 61002 | 4165 | 855 | 673152 | 78.2 | 82.8 | PILOT |
| W01 | SA | 3 | 61003 | 4125 | 600 | 753600 | 81.5 | 82.8 | PILOT |
| W01 | SA | 4 | 61004 | 4145 | 750 | 822272 | 77.5 | 82.8 | PILOT |
| W01 | SA | 5 | 61005 | 4145 | 695 | 832000 | 76.9 | 82.8 | PILOT |
| W01 | SA | 6 | 61006 | 4130 | 645 | 880448 | 77.6 | 82.8 | PILOT |
| W01 | SA | 7 | 61007 | 4120 | 570 | 884224 | 80.6 | 82.8 | PILOT |
| W01 | SA | 8 | 61008 | 4160 | 840 | 702080 | 82.2 | 82.8 | PILOT |
| W01 | SA | 9 | 61009 | 4150 | 785 | 640256 | 74.7 | 82.8 | PILOT |
| W01 | SA | 10 | 61010 | 4150 | 745 | 639296 | 81.4 | 82.8 | PILOT |
| W01 | IG-SB | 1 | 61001 | 4130 | 605 | 24859 | 11.6 | 82.8 | PILOT |
| W01 | IG-SB | 2 | 61002 | 4125 | 530 | 25250 | 62.5 | 82.8 | PILOT |
| W01 | IG-SB | 3 | 61003 | 4120 | 535 | 25205 | 6.4 | 82.8 | PILOT |
| W01 | IG-SB | 4 | 61004 | 4130 | 585 | 25243 | 32.7 | 82.8 | PILOT |
| W01 | IG-SB | 5 | 61005 | 4120 | 575 | 25852 | 66.1 | 82.9 | PILOT |
| W01 | IG-SB | 6 | 61006 | 4120 | 530 | 24864 | 9.6 | 82.8 | PILOT |
| W01 | IG-SB | 7 | 61007 | 4120 | 540 | 31689 | 81.7 | 82.8 | PILOT |
| W01 | IG-SB | 8 | 61008 | 4120 | 515 | 32262 | 23.1 | 82.8 | PILOT |
| W01 | IG-SB | 9 | 61009 | 4130 | 600 | 27722 | 68.1 | 82.8 | PILOT |
| W01 | IG-SB | 10 | 61010 | 4115 | 520 | 24564 | 46.8 | 82.8 | PILOT |
| W02 | SA | 1 | 62001 | 3360 | 710 | 515008 | 65.2 | 70.8 | PILOT |
| W02 | SA | 2 | 62002 | 3360 | 670 | 547584 | 69.4 | 70.8 | PILOT |
| W02 | SA | 3 | 62003 | 3380 | 890 | 554944 | 70.1 | 70.8 | PILOT |
| W02 | SA | 4 | 62004 | 3370 | 785 | 555200 | 68.5 | 70.8 | PILOT |
| W02 | SA | 5 | 62005 | 3380 | 905 | 546624 | 70.4 | 70.8 | PILOT |
| W02 | SA | 6 | 62006 | 3365 | 800 | 754560 | 69.3 | 70.8 | PILOT |
| W02 | SA | 7 | 62007 | 3385 | 925 | 565632 | 65.5 | 70.8 | PILOT |
| W02 | SA | 8 | 62008 | 3370 | 815 | 546304 | 70.6 | 70.8 | PILOT |
| W02 | SA | 9 | 62009 | 3370 | 765 | 563712 | 68.7 | 70.8 | PILOT |
| W02 | SA | 10 | 62010 | 3380 | 860 | 528000 | 64.1 | 70.8 | PILOT |
| W02 | IG-SB | 1 | 62001 | 3350 | 620 | 24198 | 31.6 | 70.8 | PILOT |
| W02 | IG-SB | 2 | 62002 | 3350 | 705 | 23443 | 53.5 | 70.8 | PILOT |
| W02 | IG-SB | 3 | 62003 | 3355 | 720 | 23245 | 30.2 | 70.8 | PILOT |
| W02 | IG-SB | 4 | 62004 | 3345 | 610 | 23370 | 33.7 | 70.8 | PILOT |
| W02 | IG-SB | 5 | 62005 | 3335 | 595 | 33958 | 29.4 | 70.8 | PILOT |
| W02 | IG-SB | 6 | 62006 | 3345 | 655 | 26553 | 51.0 | 70.8 | PILOT |
| W02 | IG-SB | 7 | 62007 | 3355 | 725 | 22801 | 16.1 | 70.8 | PILOT |
| W02 | IG-SB | 8 | 62008 | 3345 | 635 | 23678 | 48.3 | 70.8 | PILOT |
| W02 | IG-SB | 9 | 62009 | 3345 | 665 | 22035 | 46.0 | 70.8 | PILOT |

… (3,025 more rows in the original file)

## instances.csv

[Open the file](inputs/instances.csv) · CSV table, 5 KB

| instance | set | week\_of | n\_lots | m\_jets | jet\_capacities\_lb | total\_dye\_min | n\_white | n\_pastel | n\_medium | n\_dark | n\_black |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G030-4-01 | generated |   | 30 | 4 | 300/600/600/1200 | 9964 | 4 | 8 | 4 | 11 | 3 |
| G030-4-02 | generated |   | 30 | 4 | 300/600/600/1200 | 10334 | 6 | 5 | 10 | 4 | 5 |
| G030-4-03 | generated |   | 30 | 4 | 300/600/600/1200 | 9324 | 6 | 10 | 6 | 4 | 4 |
| G030-4-04 | generated |   | 30 | 4 | 300/600/600/1200 | 9386 | 9 | 7 | 4 | 5 | 5 |
| G030-4-05 | generated |   | 30 | 4 | 300/600/600/1200 | 10310 | 8 | 3 | 4 | 10 | 5 |
| G030-4-06 | generated |   | 30 | 4 | 300/600/600/1200 | 9764 | 7 | 7 | 6 | 4 | 6 |
| G030-4-07 | generated |   | 30 | 4 | 300/600/600/1200 | 10456 | 9 | 2 | 4 | 7 | 8 |
| G030-4-08 | generated |   | 30 | 4 | 300/600/600/1200 | 10556 | 6 | 3 | 10 | 4 | 7 |
| G030-4-09 | generated |   | 30 | 4 | 300/600/600/1200 | 10291 | 4 | 7 | 8 | 8 | 3 |
| G030-4-10 | generated |   | 30 | 4 | 300/600/600/1200 | 10665 | 5 | 3 | 9 | 6 | 7 |
| G030-8-01 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10543 | 3 | 7 | 6 | 8 | 6 |
| G030-8-02 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 11017 | 4 | 3 | 8 | 8 | 7 |
| G030-8-03 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 8687 | 10 | 7 | 7 | 2 | 4 |
| G030-8-04 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10063 | 5 | 8 | 3 | 8 | 6 |
| G030-8-05 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10620 | 6 | 5 | 6 | 6 | 7 |
| G030-8-06 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 9436 | 5 | 9 | 9 | 3 | 4 |
| G030-8-07 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 9477 | 5 | 10 | 6 | 4 | 5 |
| G030-8-08 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10000 | 8 | 5 | 5 | 8 | 4 |
| G030-8-09 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10520 | 3 | 3 | 13 | 8 | 3 |
| G030-8-10 | generated |   | 30 | 8 | 300/600/600/1200/300/600/600/1200 | 10022 | 8 | 4 | 7 | 5 | 6 |
| G060-4-01 | generated |   | 60 | 4 | 300/600/600/1200 | 20851 | 9 | 10 | 16 | 17 | 8 |
| G060-4-02 | generated |   | 60 | 4 | 300/600/600/1200 | 18240 | 17 | 19 | 5 | 10 | 9 |
| G060-4-03 | generated |   | 60 | 4 | 300/600/600/1200 | 20476 | 9 | 17 | 6 | 20 | 8 |
| G060-4-04 | generated |   | 60 | 4 | 300/600/600/1200 | 21154 | 14 | 6 | 12 | 9 | 19 |
| G060-4-05 | generated |   | 60 | 4 | 300/600/600/1200 | 20870 | 12 | 8 | 15 | 11 | 14 |
| G060-4-06 | generated |   | 60 | 4 | 300/600/600/1200 | 19971 | 13 | 13 | 11 | 10 | 13 |
| G060-4-07 | generated |   | 60 | 4 | 300/600/600/1200 | 21826 | 9 | 8 | 10 | 17 | 16 |
| G060-4-08 | generated |   | 60 | 4 | 300/600/600/1200 | 21360 | 11 | 10 | 8 | 12 | 19 |
| G060-4-09 | generated |   | 60 | 4 | 300/600/600/1200 | 19004 | 16 | 15 | 8 | 11 | 10 |
| G060-4-10 | generated |   | 60 | 4 | 300/600/600/1200 | 19980 | 10 | 13 | 18 | 9 | 10 |
| G060-8-01 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 19217 | 11 | 17 | 10 | 9 | 13 |
| G060-8-02 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 18892 | 17 | 11 | 12 | 11 | 9 |
| G060-8-03 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 19479 | 15 | 14 | 10 | 12 | 9 |
| G060-8-04 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 19859 | 7 | 18 | 15 | 11 | 9 |
| G060-8-05 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 20126 | 14 | 9 | 12 | 10 | 15 |
| G060-8-06 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 19881 | 14 | 13 | 9 | 15 | 9 |
| G060-8-07 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 18955 | 16 | 14 | 9 | 15 | 6 |
| G060-8-08 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 20961 | 7 | 13 | 16 | 13 | 11 |
| G060-8-09 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 19775 | 10 | 13 | 16 | 12 | 9 |
| G060-8-10 | generated |   | 60 | 8 | 300/600/600/1200/300/600/600/1200 | 18802 | 15 | 13 | 13 | 10 | 9 |
| G120-4-01 | generated |   | 120 | 4 | 300/600/600/1200 | 40166 | 20 | 34 | 18 | 26 | 22 |
| G120-4-02 | generated |   | 120 | 4 | 300/600/600/1200 | 38264 | 28 | 30 | 17 | 21 | 24 |
| G120-4-03 | generated |   | 120 | 4 | 300/600/600/1200 | 36640 | 31 | 33 | 22 | 20 | 14 |
| G120-4-04 | generated |   | 120 | 4 | 300/600/600/1200 | 40716 | 22 | 22 | 29 | 23 | 24 |
| G120-4-05 | generated |   | 120 | 4 | 300/600/600/1200 | 40524 | 25 | 23 | 24 | 28 | 20 |
| G120-4-06 | generated |   | 120 | 4 | 300/600/600/1200 | 39384 | 22 | 25 | 31 | 21 | 21 |
| G120-4-07 | generated |   | 120 | 4 | 300/600/600/1200 | 42144 | 19 | 22 | 23 | 27 | 29 |
| G120-4-08 | generated |   | 120 | 4 | 300/600/600/1200 | 39827 | 27 | 19 | 24 | 24 | 26 |
| G120-4-09 | generated |   | 120 | 4 | 300/600/600/1200 | 39223 | 25 | 29 | 22 | 21 | 23 |
| G120-4-10 | generated |   | 120 | 4 | 300/600/600/1200 | 40276 | 24 | 26 | 19 | 28 | 23 |
| G120-8-01 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 40553 | 25 | 25 | 16 | 30 | 24 |
| G120-8-02 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 39973 | 27 | 18 | 28 | 22 | 25 |
| G120-8-03 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 41247 | 21 | 24 | 20 | 26 | 29 |
| G120-8-04 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 39595 | 25 | 22 | 31 | 22 | 20 |
| G120-8-05 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 41067 | 18 | 26 | 26 | 33 | 17 |
| G120-8-06 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 42106 | 23 | 17 | 27 | 24 | 29 |
| G120-8-07 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 40311 | 27 | 22 | 21 | 25 | 25 |
| G120-8-08 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 41165 | 20 | 23 | 28 | 21 | 28 |
| G120-8-09 | generated |   | 120 | 8 | 300/600/600/1200/300/600/600/1200 | 40348 | 24 | 22 | 25 | 27 | 22 |

… (13 more rows in the original file)
