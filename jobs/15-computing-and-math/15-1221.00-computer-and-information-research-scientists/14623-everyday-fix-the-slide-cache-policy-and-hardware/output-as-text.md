# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## caseq\_policy.py

[Open the file](output/caseq_policy.py) · Python code, 6 KB

```
"""
caseq - cache policy plugin for slidecached (class CaseQueuePolicy).

Install beside policy_base.py and load as  caseq_policy.py:CaseQueuePolicy
Standard library only, Python 3.11. See the accompanying technical report for
the measurements behind the design and the settings.

THE IDEA
A slide is filed by how it first reached the cache, because that is the one
dependable sign of who will want it next.

  scans    Arrived as a PUT: today's work. Kept in order of the case's most
           recent scan. When space is needed, the case that has gone longest
           without a new slide gives up its slides first. Any new slide for a
           case (a late block, a rescan, an IHC stain) moves the whole case to
           the back of the queue, because the pathologist is about to reopen it.
           Reading a slide does not change the order, so batch reads of new
           scans cannot disturb it.

  guests   Arrived as a GET that missed: nearly always an archived slide being
           read by the batch runner. Held in a short first-in, first-out queue,
           just long enough for the runner's second pass over the same chunk.

  readers  A guest that reaches the front of its queue without a second read
           was not part of a batch chunk; a person opened it. It moves here so
           that it is still resident the next day (tumor board preparation,
           comparison with an earlier case). Least recently used goes first.

Guests and readers have fixed size limits. Scans have all the remaining space.
The limits are enforced only once the volume is full, so that after a rebuild or
a restart everything read is kept while there is room for it.

COST PER CALL
Every step is a constant-time dictionary operation. A call that must free space
repeats it once per slide dropped, or moved from guests to readers, and a slide
is moved at most once in its stay. The cache is never scanned. Nothing is
remembered about a slide once it has left the cache.

Like the production policy, the plugin starts from an empty cache volume.
"""
from collections import OrderedDict

from policy_base import CachePolicy

# ---------------------------------------------------------------- settings ---
# Both are in MB and do NOT scale with the cache volume.

# Must exceed the data the batch runner reads between its first and second read
# of a slide. With 64-slide chunks the largest in the trace of 21 Sep to
# 11 Oct 2026 was 90,310 MB, so this leaves room for chunks of 128 slides.
# For larger chunks allow about 1,500 MB per slide in the chunk.
GUEST_MB = 200_000

# Archived slides opened by people. About three days' worth.
READER_MB = 200_000
# -----------------------------------------------------------------------------


def case_of(slide_id):
    """S26-067832-B2 -> S26-067832. An ID without a dash is its own case."""
    return slide_id.rpartition("-")[0] or slide_id


class CaseQueuePolicy(CachePolicy):
    name = "caseq"

    def __init__(self, capacity_mb, guest_mb=GUEST_MB, reader_mb=READER_MB):
        super().__init__(capacity_mb)
        # On a very small volume the two side queues never take over half of it.
        self.guest_limit = min(guest_mb, self.capacity_mb // 4)
        self.reader_limit = min(reader_mb, self.capacity_mb // 4)

        self.scans = OrderedDict()     # case -> {slide id: size_mb}, next to go first
        self.guests = OrderedDict()    # slide id -> size_mb, oldest first
        self.reread = set()            # guests that have been read a second time
        self.readers = OrderedDict()   # slide id -> size_mb, least recent first
        self.scans_mb = self.guests_mb = self.readers_mb = 0

    # ------------------------------------------------ calls from slidecached
    def on_hit(self, key, size_mb, op, ts):
        if key in self.guests:
            self.reread.add(key)
        elif key in self.readers:
            self.readers.move_to_end(key)
        # A read of a scan deliberately changes nothing.

    def on_miss(self, key, size_mb, op, ts):
        if size_mb > self.capacity_mb:
            return False, []
        evict = []
        if op == "PUT":
            case = case_of(key)
            if case in self.scans:
                self.scans.move_to_end(case)
            self._make_room(size_mb, 0, evict)
            self.scans.setdefault(case, {})[key] = size_mb
            self.scans_mb += size_mb
        else:
            self._make_room(size_mb, size_mb, evict)
            self.guests[key] = size_mb
            self.guests_mb += size_mb
        return True, evict

    def on_remove(self, key):
        self._forget(key)

    # ------------------------------------------------------------- internals
    def _make_room(self, incoming_mb, incoming_guest_mb, evict):
        """Free space for one slide. Does nothing while the volume has room."""
        while (self.scans_mb + self.guests_mb + self.readers_mb + incoming_mb
               > self.capacity_mb):
            if self.guests and self.guests_mb + incoming_guest_mb > self.guest_limit:
                key = next(iter(self.guests))
                if key in self.reread:            # batch has finished with it
                    self._drop(key, evict)
                else:                             # a person opened it: keep it on
                    self._guest_to_readers(key)
            elif self.readers and self.readers_mb > self.reader_limit:
                self._drop(next(iter(self.readers)), evict)
            elif self.scans:                      # case longest without a new scan
                oldest_case = next(iter(self.scans.values()))
                self._drop(next(iter(oldest_case)), evict)
            else:                                 # only on a very small volume
                self._drop(next(iter(self.guests or self.readers)), evict)

    def _guest_to_readers(self, key):
        size_mb = self.guests.pop(key)
        self.guests_mb -= size_mb
        self.readers[key] = size_mb
        self.readers_mb += size_mb

    def _drop(self, key, evict):
        self._forget(key)
        evict.append(key)

    def _forget(self, key):
        """Remove a resident slide from whichever queue holds it."""
        if key in self.guests:
            self.guests_mb -= self.guests.pop(key)
            self.reread.discard(key)
        elif key in self.readers:
            self.readers_mb -= self.readers.pop(key)
        else:
            case = case_of(key)
            slides = self.scans[case]
            self.scans_mb -= slides.pop(key)
            if not slides:
                del self.scans[case]
```

## slide\_cache\_report.pdf

[Open the file](output/slide_cache_report.pdf) · PDF, 467 KB

```
--- page 1 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 1
Slide cache: cause of the slow opens, and what to buy
Technical report, 22 October 2026. From Dr. Romero to Beverly Kelly, Miguel Olson and Gloria Salazar. Copy to Computational
Pathology.
1. Recommendation
Install the new cache policy, caseq, and buy option B: four more 1.92 TB drives for each
node. The cost is $8,680 for both nodes. This meets all four service targets. It costs $22,360
less than option C ($31,040), which Infrastructure proposed.
Target
Required
Today
Recommended
Met
T1. Sign-out opens served from cache
at least 95%
55.2%
98.0%
Yes
T2. Same, on the worst weekday
at least 90%
17.1%
97.1%
Yes
T3. Batch reads from the archive, two weeks
at most 20.60 TB
19.62 TB
19.63 TB
Yes
T4. Most worn drive at 31 December 2030, share of
rated endurance
at most 100%
129%
88%
Yes
T1 to T3 are measured with replay.py on the request trace, 28 September to 11 October 2026.
The cause. The batch runner fills the cache with archived slides, and the production policy makes room by
dropping new scans that nobody has opened yet. At 07:00 on Monday 5 October, 98% of the replayed cache
held slides brought in by batch reads. Only 18% of sign-out opens that day were served from cache.
The policy matters more than the drives. Option B with the production policy still fails T1 and T2 (76% overall,
36% on the worst Monday). The new policy on the installed drives reaches 87% but fails T1, T2 and T4. Both
changes are needed.
Option C would also work. With the production policy it meets all four targets, but T1 by only 0.7 points, and
it falls below T1 if new-scan volume grows by about 22%. The recommended pair holds to about 42%.
Decisions requested
1. Approve $8,680 for option B on quote ADS-26-4417, which expires on 13 November 2026.
2. Agree to install caseq on both nodes now, on the present drives, at no cost. It should raise cache-served
opens from 55% to about 87% while the drives are on order.
3. Tell me if you expect new-scan volume to grow by more than about 8% a year to 2030. That would favor
option C over option B (section 6).
2. Why slides open slowly
A slide opens in about 1 second from the cache and 11 seconds from the archive (service note, medians). The
complaint is therefore about how often the archive has to serve the slide. In the two measured weeks that
was 8,706 of 19,448 sign-out opens, or about 870 each weekday. With the recommendation it would be 394,
or about 40 each weekday; 294 of those are slides that no policy could have held, because the trace shows no
earlier scan or read of them.

--- page 2 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 2
Figure 1. Sign-out opens served from the cache, by weekday
Two things happen together:
• New scans wait before they are opened. The median wait from scan to first sign-out open is 19 hours. For
slides first opened on a Monday it is 61 hours.
• The present cache remembers for about 21 hours. The production policy, LRU, drops whichever slide was
used least recently. Everything written pushes something out, and batch reads are the largest share of
what is written. The weekend cohort alone reads about 5 TB of archived slides through a 3.5 TB cache, so
by Monday almost every Friday and Saturday scan has gone.
Figure 2. What the cache holds, 28 September to 11 October

--- page 3 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 3
Replaying the trace with the batch requests removed separates the two causes:
Table 1. Sign-out opens served from cache
Production policy (LRU)
With batch: all / worst day
Without batch: all / worst day
Installed drives, 3.456 TB
55.2% / 17.1%
77.1% / 71.9%
Option B, 6.912 TB
76.2% / 36.1%
97.0% / 95.6%
The installed drives are too small even without batch work. At option B size the space is sufficient, and the
remaining shortfall is entirely the policy's handling of batch reads. Computational Pathology is not doing
anything wrong: the cache should not be treating those reads as a reason to discard new work.
3. Policies and drive options compared
I replayed the production policy, eleven established policies and caseq at all four capacities. Six of the
established policies have tuning settings, and I tried between 5 and 15 further settings of each. Table 2 shows
the best result I found for each policy. Appendix A gives the untuned results.
Table 2. Sign-out opens served from cache, %: two weeks / worst weekday
Policy
A: 3.456 TB
$0
B: 6.912 TB
$8,680
C: 13.824 TB
$31,040
D: 27.648 TB
$46,000
caseq (recommended)
87.4 / 83.6
98.0 / 97.1
98.3 / 97.5
98.4 / 97.6
LRU (production)
55.2 / 17.1
76.2 / 36.1
95.7 / 93.1
98.3 / 97.4
FIFO
58.3 / 17.1
74.3 / 36.9
93.7 / 90.8
98.3 / 97.4
SIEVE
11.0 / 0.4
10.4 / 1.8
33.0 / 2.7
71.2 / 17.1
LFU-DA
48.6 / 17.1
71.6 / 26.7
87.7 / 59.9
98.2 / 97.3
GDSF
46.0 / 19.3
68.6 / 32.1
85.8 / 57.3
96.7 / 92.0
SLRU
53.4 / 17.1
75.6 / 31.8
95.7 / 93.1
98.3 / 97.4
2Q
58.7 / 17.3
73.9 / 36.9
94.4 / 91.3
98.3 / 97.4
LRU-2
55.2 / 17.1
68.3 / 23.7
84.9 / 54.6
98.4 / 97.6
ARC
67.1 / 51.5
80.0 / 56.7
87.0 / 41.3
91.8 / 53.4
LIRS
52.7 / 17.1
74.3 / 30.2
95.6 / 93.1
98.3 / 97.4
S3-FIFO
58.5 / 18.2
74.0 / 39.5
94.9 / 93.2
98.4 / 97.5
W-TinyLFU
54.3 / 18.0
76.3 / 36.1
95.6 / 92.1
98.4 / 97.6
Green: all four targets met. Costs are for both nodes. Option D does not fill until about 1 October, so its figures are slightly
flattering for every policy.
No established policy meets the targets on A or B. Most of them rank slides by how often or how recently
they are read. The runner reads each archived slide twice within about 15 minutes, so those slides look
popular, while a new scan waiting for its pathologist has not been read at all and is dropped first. Tuning
improves them mainly by making them behave like LRU. ARC is the best of them at 80% on option B.
Option A cannot be rescued by policy. caseq is the best policy I found there, and it misses T1 and T2.
Endurance also rules the option out. The most worn drives have 1,443 TB of rated life left, which allows 1.87
TB of cache writes per node per day to the end of 2030. A policy with perfect knowledge of future requests
would still need about 2.06 TB a day to meet T1 to T3 (Appendix B). caseq writes 2.67.

--- page 4 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 4
Options C and D work, but buy little. With caseq, C adds 0.3 points to T1 for a further $22,360. Its real benefit
is room for growth. D adds nothing the targets require.
4. The recommended policy
caseq files each slide by how it first reached the cache, because that is the one dependable sign of who will
want it next. slidecached is not told which client is asking, but it does know whether a slide arrived from the
scanners (PUT) or because someone read it (GET).
Figure 3. How caseq works
• Scans are kept by case. A late block, a rescan or an IHC stain moves the whole case to the back of the
queue. The trace shows why: in cases with stains, the H&E slides are typically reopened within a day of the
stains being scanned.
• Batch slides get a short stay. They remain until the second pass, then leave. Their volume cannot affect the
scans.
• Older slides opened by people are recognized because they are read once and not again a few minutes
later. This keeps tumor board slides available from the afternoon review to the next morning.
The limits apply only when the volume is full, so after a rebuild everything is kept while there is room. The
plugin uses only the standard library, keeps no history of departed slides, and takes about 1 microsecond a call
against 0.6 for LRU. A randomized test of 300,000 calls found no capacity or bookkeeping error.
What each part contributes
Table 3. Adding one part at a time (sign-out %: two weeks / worst weekday)
Step, at option B
Today
If scans grow 20%
Conference opens from
cache, today
Production policy
76.2 / 36.1
72.5 / 32.7
58%
Batch slides confined to a guest queue
97.3 / 95.7
93.9 / 90.4
31%
Scans ordered by arrival, not by last read
97.3 / 95.4
95.4 / 92.4
31%
Whole case kept when a new slide arrives
98.0 / 97.2
97.5 / 96.3
36%
Readers queue added (caseq)
98.0 / 97.1
97.4 / 96.1
63%
The guest queue alone meets the targets today. The ordering by case is what provides room for growth, and the readers queue
protects conference users, who have no target of their own.

--- page 5 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 5
Settings, and how I arrived at them
There are two settings, at the top of the plugin file. Both are fixed sizes and do not change with the drive
option.
Setting
Value
Reason
GUEST_MB
200,000
(200 GB)
Must hold everything batch reads between its two passes over a slide. The largest
amount in the trace was 90.3 GB, for a 64-slide chunk. 200 GB covers twice that, so
chunks of 128 slides also fit.
READER_MB
200,000
(200 GB)
Older slides opened by people arrive at 28 to 83 GB a weekday, so 200 GB holds
about three days: enough for the afternoon-to-morning conference pattern with
margin.
Table 4. Effect of each setting at option B (sign-out two weeks / worst weekday / conference, %)
Size (GB)
GUEST_MB: today
GUEST_MB: scans +25%
READER_MB: today
READER_MB: scans
+25%
0
–
–
98.0 / 97.2 / 36
97.3 / 95.8 / 21
50 or 60*
98.0 / 97.2 / 48
97.2 / 95.7 / 30
98.0 / 97.2 / 63
97.2 / 95.8 / 56
100
98.0 / 97.2 / 63
97.2 / 95.7 / 58
98.0 / 97.2 / 63
97.1 / 95.5 / 58
200
98.0 / 97.1 / 63
97.1 / 95.6 / 58
98.0 / 97.1 / 63
97.1 / 95.6 / 58
300
97.9 / 97.1 / 62
96.9 / 94.4 / 57
97.9 / 97.1 / 63
96.9 / 94.4 / 57
400
97.9 / 97.0 / 62
96.7 / 93.9 / 57
97.9 / 97.0 / 64
96.7 / 93.9 / 58
600
97.8 / 96.8 / 62
96.4 / 93.9 / 57
97.8 / 96.8 / 64
96.4 / 93.9 / 58
One setting is varied while the other stays at 200 GB. *GUEST_MB tried at 60, READER_MB at 50. T3 was met at every point
shown.
Results are flat between about 100 and 200 GB and decline slowly above that, because the space is taken from
scans. I sized both settings from the workload and used the sweep to confirm them. The two measured weeks
taken separately give 98.1% and 97.9% for T1. With no readers queue, batch reads from the archive rise
sharply once the guest queue is below 90 GB (39 TB at 60 GB); the readers queue happens to catch them, but
should not be relied on for that.
5. Drive endurance
The installed drives have used up to 59% of their rated writes. RAID 10 writes each slide to both drives of a
pair, so each drive takes half the node's writes with four drives and a quarter with eight. The standby receives
the same writes, so the result applies to both nodes. The SMART readings average 1.62 TB per drive per day
since installation, and the replay of the production policy gives 1.59, which supports the method.
On the installed drives, the rating would be passed in about April 2029 with the production policy and
September 2029 with caseq. In option B the installed drives reach 88% and the new ones 26%. Average writes
could be 47% higher than projected before the installed drives reached their rating.
Warranty. T4 covers endurance only. The installed drives' five-year warranty ends in April 2028, 32 months
before retirement, and option B keeps them in use. A spare costs $1,085 at the quoted price and is not
included in the $8,680. Option C avoids this exposure.

--- page 6 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 6
Table 5. Projected endurance
Option and policy
Cache writes per node
(TB/day)
Writes per drive
(TB/day)
Used at 31 Dec 2030, most
worn drive
T4
A, production
3.18
1.59
129%
Not met
A, caseq
2.67
1.33
117%
Not met
B, production
2.85
0.71
91%
Met
B, caseq
2.49
0.62
88%
Met
C, production
2.52
0.63
13%
Met
C, caseq
2.47
0.62
13%
Met
D, production
2.32
0.58
15%
Met
D, caseq
2.39
0.60
16%
Met
Projection from 2,061 TB on the most worn drive at 12 October 2026. New drives are assumed in service on 30 November 2026,
with the present policy and drives until then. For C and D all drives are new. Filling the empty cache after the rebuild, and
synchronizing the array, add at most a few TB per drive and do not affect any result.
6. How much room the recommendation leaves
Figure 4. Effect of growth in new scans
Every 2026 slide in the trace enlarged by the stated percentage; archived batch work unchanged.
• Growth in new scans. The recommended pair meets T1 and T2 to about 42% growth, equal to roughly 8%
a year compounded to the end of 2030. T4 is still met at that level. I was given no forecast. If you expect
more than that, option C with caseq still meets both at double today's volume. I suggest a review if volume
passes 30% above today's.
• Growth in batch work. With twice the archived batch slides, caseq on option B stays at 98.0%. The
production policy on option C falls to 84.5%. Doubling batch work would still break T3 on any option, and
would take the installed drives in option B to about 102% of their rating.
7. Effect on batch jobs and conferences
• Batch jobs see no practical change. Archive reads over two weeks go from 19.62 to 19.63 TB. No single
night changes by more than 0.01 TB. The second pass over each chunk is served from cache as now, and so
is the nightly portion of new scans.

--- page 7 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 7
• Chunk size is now a shared setting. Computational Pathology should tell Digital Pathology Systems before
raising chunks above 128 slides, and GUEST_MB should go up first (about 1,500 MB per slide in the chunk).
A doubled chunk was tested and needs no change.
• Single-pass jobs are safe for sign-out, but those slides would be mistaken for slides opened by people and
would reduce conference opens from cache to about 35%.
• Conference opens from cache rise from 54% to 63%. QC reads stay at 100%.
8. Changeover
I have assumed that a policy change, like a volume rebuild, starts with an empty cache. The first days are
therefore slower than the final result, and the timing matters. The figures below replay each change as if made
just before the week of 5 October.
Table 6. Sign-out opens served from cache in the first week, %
Change made
Mon
Tue
Wed
Thu
Fri
No change (production policy, present drives)
17.6
60.4
66.4
63.1
71.3
caseq on the present drives, Friday 19:00
52.1
80.2
86.1
86.5
87.0
caseq with option B, Friday 19:00
52.5
83.1
92.7
97.4
98.3
caseq with option B, Sunday 20:00
15.5
75.3
90.4
96.5
98.0
1. As soon as convenient: install caseq_policy.py beside policy_base.py on both nodes on a Friday evening,
after sign-out ends and before batch starts at 21:00.
2. By 13 November: place the option B order.
3. When the drives arrive: rebuild both nodes on a Friday evening, and warn pathologists that the next
Monday and Tuesday will be slower than usual. If jvcache02 can be rebuilt and left to fill from the
replicated writes for a week before it takes over, the dip should be much smaller. Miguel and Gloria would
need to confirm that the standby can run that way.
4. Two full weeks later: export a new trace, replay it, and check T1 to T4 again, including a fresh SMART
reading.
For the maintainers
• The policy assumes that a PUT is a new scan. A bulk import of old slides sent as PUTs would displace
current work; load it directly to the archive.
• A case is everything before the last dash in the slide ID. If the ID format changed so that this no longer
grouped slides, the policy would keep working slide by slide and would still meet the targets at today's
volume (97.1% / 95.5% at option B).
• Both nodes must run the same file and settings.
9. Limits of this work
• The evidence is one three-week trace with no holiday. I designed the policy while looking at that same
trace, so a check on new data after installation is worthwhile.
• The replay treats a missed slide as resident at once, and does not model fill time or simultaneous requests.
It measures how often the cache serves a slide, not the seconds a pathologist waits.
• The growth and batch tests are scaled copies of this trace, not forecasts.

--- page 8 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 8
Appendix A. Full replay results
Each cell is sign-out two weeks / worst weekday (%), then batch archive reads over two weeks (TB; the T3 limit is 20.60), then
cache writes (TB per node per day). Established policies are at their usual published settings.
Policy
A: 3.456 TB
B: 6.912 TB
C: 13.824 TB
D: 27.648 TB
caseq
87.4 / 83.6
19.63 TB, 2.67/day
98.0 / 97.1
19.63 TB, 2.49/day
98.3 / 97.5
19.63 TB, 2.47/day
98.4 / 97.6
18.46 TB, 2.39/day
LRU
55.2 / 17.1
19.62 TB, 3.18/day
76.2 / 36.1
19.60 TB, 2.85/day
95.7 / 93.1
19.50 TB, 2.52/day
98.3 / 97.4
17.45 TB, 2.32/day
FIFO
58.3 / 17.1
19.62 TB, 3.14/day
74.3 / 36.9
19.58 TB, 2.88/day
93.7 / 90.8
19.49 TB, 2.55/day
98.3 / 97.4
17.45 TB, 2.32/day
SIEVE
11.0 / 0.4
38.80 TB, 5.34/day
10.4 / 1.8
28.81 TB, 4.64/day
33.0 / 2.7
26.61 TB, 4.10/day
71.2 / 17.1
26.39 TB, 3.42/day
LFU-DA
48.6 / 17.1
19.70 TB, 3.29/day
71.6 / 26.7
19.60 TB, 2.92/day
87.7 / 59.9
19.50 TB, 2.64/day
98.2 / 97.3
17.47 TB, 2.32/day
GDSF
46.0 / 19.3
19.83 TB, 3.48/day
68.6 / 32.1
19.58 TB, 3.09/day
85.8 / 57.3
19.14 TB, 2.73/day
96.7 / 92.0
17.74 TB, 2.39/day
SLRU
22.7 / 7.8
20.47 TB, 3.79/day
37.4 / 20.2
19.72 TB, 3.48/day
67.9 / 42.8
19.48 TB, 2.95/day
92.3 / 58.8
17.45 TB, 2.42/day
2Q
30.9 / 19.4
20.23 TB, 3.63/day
59.7 / 20.9
19.64 TB, 3.11/day
93.2 / 89.8
19.48 TB, 2.56/day
98.3 / 97.4
17.45 TB, 2.32/day
LRU-2
33.5 / 30.9
20.92 TB, 3.65/day
43.4 / 39.2
20.90 TB, 3.47/day
60.2 / 41.9
20.30 TB, 3.14/day
98.4 / 97.6
18.41 TB, 2.38/day
ARC
67.1 / 51.5
19.63 TB, 3.00/day
80.0 / 56.7
19.60 TB, 2.78/day
87.0 / 41.3
19.50 TB, 2.66/day
91.8 / 53.4
17.56 TB, 2.43/day
LIRS
25.9 / 1.7
40.14 TB, 5.24/day
38.5 / 18.8
38.30 TB, 4.89/day
54.7 / 50.6
20.60 TB, 3.33/day
71.9 / 53.4
18.05 TB, 2.81/day
S3-FIFO
30.9 / 21.1
20.58 TB, 3.65/day
45.6 / 30.6
20.15 TB, 3.36/day
81.6 / 41.0
19.55 TB, 2.74/day
98.3 / 97.5
17.47 TB, 2.32/day
W-TinyLFU
13.2 / 8.9
42.31 TB, 5.59/day
22.0 / 15.9
40.19 TB, 5.28/day
40.5 / 20.8
21.03 TB, 3.59/day
92.6 / 56.6
18.56 TB, 2.50/day
Green: all four targets met.

--- page 9 of 9 ---
Slide cache: cause of the slow opens, and what to buy
Page 9
How the established policies were set up
All were adapted to slides of unequal size by accounting in MB. The further settings tried are in the last column.
Policy
What it favors
Usual setting
Also tried
FIFO
Newest arrivals
none
SIEVE (2024)
Slides read since the last sweep
none
LFU-DA; GDSF (1998)
Frequently read slides, with aging; GDSF
also favors small ones
none
SLRU (1994)
Slides read at least twice
80% protected
5 to 90%
2Q (1994)
Slides read again after leaving a first
queue
Kin 25%, Kout 50%
Kin 10 to 97%, Kout 10 to
100%
LRU-2 (1993)
Most recent second-to-last read
1 h correlated period
20 min to 24 h
ARC (2003)
Self-adjusting mix of recent and frequent
none
LIRS (2002)
Short gap between reads
1% for new slides
5 to 90%
S3-FIFO (2023)
Slides read again in a small first queue
10% small queue,
threshold 2
5 to 90%, threshold 1 to 3
W-TinyLFU (2017)
Admits only slides read more often than
the one displaced
1% window, 80%
protected
10 to 97% window, 20 or
80%
Appendix B. Least possible cache writes on option A
T3 requires about 22.5 TB of the 43.1 TB that batch reads in two weeks to come from cache, and T1 and T2
require most new scans to be there. A slide must be written once before it can be served. I used a linear
program to choose the set of slides, with full knowledge of the future and no capacity limit, that meets T1 to
T3 with the fewest writes. The answer is 2.06 TB per node per day. The limit for T4 on option A is 2 x (3,504 -
2,061) / 1,541 days = 1.87.
If the cache's contents on 28 September are treated as free, the figure for these two weeks alone is 1.82, just
inside the limit. That is not sustainable, because those slides also had to be written in an earlier week. A real
policy cannot know which new scans will be opened, and caseq, at 2.67, is well above either figure.
Appendix C. Reproducing the figures
From the folder that holds replay.py, policy_base.py and caseq_policy.py (change the capacity for other
options):
python3 replay.py slidecache_trace_20260921_20261011.csv.gz \
  --policy caseq_policy.py:CaseQueuePolicy --capacity-tb 6.912 --out run.csv
replay.py prints T1, the batch archive reads for T3 and the daily writes for T4. For T2, the hit rate on each
weekday:
python3 -c "
import csv, collections
n, h = collections.Counter(), collections.Counter()
for r in csv.DictReader(open('run.csv')):
    if r['client'] == 'signout' and r['ts'] >= '2026-09-28':
        n[r['ts'][:10]] += 1; h[r['ts'][:10]] += r['outcome'] == 'hit'
for d in sorted(n): print(d, round(100 * h[d] / n[d], 2))"
```
