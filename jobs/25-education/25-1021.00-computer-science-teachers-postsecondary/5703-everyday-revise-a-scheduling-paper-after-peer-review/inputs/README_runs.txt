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
