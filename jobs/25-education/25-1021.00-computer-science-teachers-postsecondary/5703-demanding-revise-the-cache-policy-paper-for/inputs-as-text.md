# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GLJAC-2026-0147\_decision\_letter.pdf

[Open the file](inputs/GLJAC-2026-0147_decision_letter.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
GLJAC-2026-0147 - decision and reviews
1
Great Lakes Journal of Applied Computing
Editorial Office, gljac.org
August 6, 2026
Prof. Rosemary Wells
Anthony Wayne Institute of Computing
Fort Wayne, IN 46802
Manuscript GLJAC-2026-0147. GATE: A Two-Gate Admission Rule That Lets Small Edge Caches Hit
More and Haul Less
Decision: major revision
Dear Prof. Wells,
Three reviewers have now read your paper. All three think the setting matters and is neglected. Reviewer 2
would take the paper nearly as it stands. Reviewers 1 and 3 want more evidence, and Reviewer 1's points
weigh most with me.
A revision will go back to all three. The journal serves people who run small systems, and they act on what
we print. I want the paper to leave them in no doubt about when to use GATE and when not to.
Our length limits hold for revisions. I do not grant extra pages.
Charlotte Papadakis
Editor
Reviewer 1
The paper asks whether a very simple admission rule is enough for caches of a few hundred megabytes. That
is a good question. I have not seen these sizes studied with recent traces. My concerns are about the
evaluation.
1.1 Table 2 reports the best of five values of α for each trace and cache size, chosen with the whole trace in
view. LRU and FIFO get no such help, and no operator could do it. Please use days 1 and 2 of each trace as a
warm-up and selection period. Start each cache empty at the beginning of day 1. For each trace and cache
size pick the α with the highest hit ratio over all requests in days 1 and 2. Then fix it, keep the cache
contents, and report every policy on days 3 to 14 only.
1.2 Beating LRU and FIFO is a low bar in 2026. The paper cites GDSF [5] and then ignores it. GDSF was
designed for exactly this problem, objects of mixed size in a small cache. Please implement it with unit cost
and include it in every comparison.
1.3 The 32 MB results surprised me. On LIB, GATE reaches 45.1% with 32 MB, and sixteen times as much
memory then adds less than three points. On SCH the curve is flatter still. The text says the working set is
"compact" and leaves it there. Please explain the mechanism properly. A paragraph should do.
1.4 Which gate does the work? Please add an ablation with the size gate alone and the second gate alone,
using the α you selected for full GATE.
1.5 Minor. Section 5.3 could say more. It is one paragraph on what the introduction presents as the reason
for doing this at all.

--- page 2 of 2 ---
GLJAC-2026-0147 - decision and reviews
2
Reviewer 2
I manage networks for a group of rural clinics and I enjoyed this. It is short, it is practical and I could hand it
to a technician. I recommend acceptance after small changes.
2.1 Give readers the number they will remember. How much backhaul traffic, in gigabytes, does a library
branch with a 64 MB cache save by switching from LRU to GATE? Put it in the abstract.
2.2 There is an error in Table 2. On MED at 64 MB, FIFO (29.9%) is above LRU (28.8%). FIFO ignores hits
and so can never do better than LRU. Please fix the FIFO code and rerun it.
2.3 Proposition 1 is stated without proof. The sizing advice in Section 6, which is the part I would use first,
rests on it. Please print the proof. It need not be long.
2.4 Section 7 undersells the work. I would cut it and use the space for the proof.
Reviewer 3
My background is in empirical methods. The study is clearly described, and the authors deserve credit for
logging real sites. I have four requests.
3.1 Readers cannot judge these hit ratios without knowing what is achievable. Please add Belady's MIN,
which evicts the object whose next request is furthest in the future. It is the optimal offline policy, so its hit
ratio is the ceiling for every other policy. Report the gap between GATE and this optimum.
3.2 There is no statistical treatment. Each request is a trial that hits or misses. With more than 70,000 trials
per trace there is ample power. Please give a 95% binomial confidence interval for every hit ratio and a
p-value for each of the fifteen comparisons between GATE and LRU.
3.3 The three traces should be deposited in a public repository at request level, so that others can reproduce
the tables.
3.4 Three sites in one fortnight is a narrow base. How far do the authors think the findings carry?
```

## GLJAC-2026-0147\_manuscript.docx

[Open the file](inputs/GLJAC-2026-0147_manuscript.docx) · Word document, 110 KB

*Manuscript GLJAC-2026-0147, submitted April 2, 2026. Author names withheld for review.*

#### Abstract

Libraries, schools and community learning centers often sit behind slow backhaul links and can afford only router-class appliances with a few hundred megabytes set aside for caching web objects. At that size, least-recently-used (LRU) replacement wastes most of its space on large objects and on objects that are never requested again. We present GATE, an admission rule placed in front of an ordinary LRU cache. An object is stored only if it is small relative to the cache and only on its second miss. GATE needs one parameter, constant time per request and a small, fixed amount of extra state. In trace-driven simulation on two-week request logs from three sites, with caches from 32 to 512 MB, GATE raises hit ratio over LRU by 35% on average and by up to 130%, and cuts backhaul traffic accordingly. A 32 MB GATE cache matches or beats a 256 MB LRU cache at two of the three sites. We also show that GATE keeps the inclusion property of LRU, so a site can be sized from a single simulation pass. GATE can be added to an existing proxy in about forty lines of code.

#### 1 Introduction

A public library branch with twenty public computers and a busy wireless network generates tens of thousands of web requests in a fortnight. Much of that traffic repeats. The same catalog pages, news sites, course pages and software packages are fetched again and again across a backhaul link that the site shares with everything else it does. A cache at the edge of the site is the standard remedy, and it has been studied for three decades.

What has changed is where the cache runs. Sites of this kind no longer keep a server in a closet. They run a router-class appliance with a low-power processor and a small eMMC flash module, and the operator can set aside somewhere between 32 and 512 MB for cached objects. Published cache policies are mostly evaluated at content-delivery scale, with caches of tens of gigabytes to terabytes and request rates that no library will ever see. Whether their lessons carry over to a 64 MB cache behind a branch router is not obvious.

At this scale LRU behaves badly for two reasons. First, web objects vary in size over six orders of magnitude. One 12 MB download pushes several hundred catalog thumbnails out of a 32 MB cache. Second, many objects are requested once and never again. LRU stores every one of them, and each must drift the whole length of the recency list before it leaves.

Both problems are problems of admission, not of eviction. We therefore leave LRU eviction alone and put two gates in front of it. The *size gate* refuses any object larger than a fixed fraction of the cache. The *second gate* refuses any object on its first miss and remembers its key, so that the object is stored only if it is missed again. We call the combination GATE.

This paper makes four contributions:

- We describe GATE, an admission rule for small caches with one parameter, constant amortized time per request and a bounded amount of extra state (Section 3).

- We show that GATE retains the inclusion property of LRU, so that its hit ratio never falls as the cache grows (Proposition 1).

- We evaluate GATE on request logs from three small public sites. It raises hit ratio over LRU by 35% on average across fifteen combinations of site and cache size, and reduces backhaul traffic with it (Section 5).

- We turn these results into sizing advice for operators (Section 6).

#### 2 Related Work

*Replacement.* The study of replacement begins with paging. Belady \[1\] compared replacement algorithms for virtual storage, and Mattson et al. \[2\] identified the class of stack algorithms, those for which the contents of a smaller memory are always contained in the contents of a larger one. LRU is a stack algorithm and first-in first-out (FIFO) is not. Belady, Nelson and Shedler \[3\] showed that under FIFO a larger memory can fault more often. Web caching departs from paging because objects differ in size. Cao and Irani \[4\] introduced GreedyDual-Size, which weighs the cost of fetching an object against its size, and Cherkasova \[5\] added request frequency to obtain GreedyDual-Size-Frequency (GDSF). These policies keep a priority queue and update it on every request.

*Scan resistance.* The 2Q algorithm of Johnson and Shasha \[6\] keeps newly seen pages in a probationary queue and promotes them on a later reference. ARC \[7\] balances recency and frequency adaptively and uses ghost lists of recently evicted keys. Our second gate borrows the idea of a ghost list but stores no object on its first miss.

*Admission.* Content-delivery networks have long declined to store objects on first request. Maggs and Sitaraman \[8\] report that a large share of objects in a production network are requested only once and describe the use of a Bloom filter to keep them off disk. TinyLFU \[9\] admits an object only if its estimated frequency exceeds that of the object it would displace. AdaptSize \[10\] admits objects with a probability that falls with their size and tunes the size parameter online with a Markov model. GATE is simpler than either. It has no frequency sketch and no model, which matters on an appliance whose proxy has to share a low-power processor with routing and filtering.

#### 3 The GATE Policy

##### 3.1 Design

GATE keeps two structures. The *cache* is an LRU list of objects with a total size of at most *C* bytes. The *ghost list* holds the keys of objects that have been missed once and not stored. It is bounded at 4,096 keys and drops its oldest key when full. With 8-byte keys and list overhead it occupies well under 200 KB.

The size gate admits an object only if its size is at most α*C*, where α is between 0 and 1. With α = 1 every object that fits is eligible. Tying the threshold to *C*, as opposed to fixing it in bytes, means that the same configuration file can be shipped to appliances with different amounts of flash.

The second gate admits an object only if its key is in the ghost list. An object that is already cached but has changed at its origin has shown that it is in demand, so its new version skips the second gate. It must still pass the size gate.

##### 3.2 Algorithm

Algorithm 1 gives the full request path. An object is identified by its key, and a cached copy is valid only if its size equals the size in the request (Section 4.2).

> Algorithm 1. GATE, on a request for object k of size s  
> 1 if k is cached with size s: move k to the front; return HIT  
> 2 seen \<- (k is in the ghost list)  
> 3 if k is cached with another size: // changed at the origin  
> 4 remove the stale copy and release its bytes; seen \<- true  
> 5 if s \> alpha \* C: return MISS // size gate  
> 6 if not seen: // second gate  
> 7 append k to the ghost list, trimming it to 4,096 keys  
> 8 return MISS  
> 9 remove k from the ghost list  
> 10 while resident bytes + s \> C: evict the object at the back  
> 11 store k at the front; return MISS

##### 3.3 Properties

*Proposition 1 (Inclusion).* Fix α and let *C*₁ ≤ *C*₂. On any request sequence, every request that hits in a GATE cache of size *C*₁ also hits in a GATE cache of size *C*₂. Consequently the hit ratio of GATE never decreases with cache size.

The result is inherited from LRU, which is a stack algorithm \[2\]. The gates only remove objects from the stream that LRU sees, and a larger cache removes no object that a smaller one admits. The proof is omitted for space.

*Proposition 2 (Cost).* GATE processes a sequence of *n* requests in O(*n*) time. Lines 1 to 9 and 11 are constant-time operations on a hash table and a doubly linked list. Each execution of line 10 evicts an object that was stored once by line 11, so the loop runs at most *n* times in total.

#### 4 Method

##### 4.1 Traces

We logged all cacheable GET requests at three small public sites for fourteen days, from Monday, February 2 to Sunday, February 15, 2026. The sites belong to a library and learning cooperative in Allen County, Indiana. LIB is a library branch with public computers and patron wireless access. SCH is a school computer lab, nearly idle at weekends, in which software packages are pulled by two dozen machines at about the same time. MED is an adult-education media lab in which small groups work through the same recorded lessons, delivered as segments of one to three megabytes. Object URLs were replaced by random integers before the logs left the sites. Table 1 summarizes the traces.

**Table 1.** The three traces. Footprint is the total size of all distinct objects. GB is 2³⁰ bytes.

| **Trace** | **Site**            | **Requests** | **Distinct objects** | **GB requested** | **Footprint (GB)** |
|-----------|---------------------|--------------|----------------------|------------------|--------------------|
| LIB       | Library branch      | 83,850       | 32,202               | 10.6             | 3.2                |
| SCH       | School computer lab | 73,180       | 20,779               | 30.4             | 1.7                |
| MED       | Adult media lab     | 76,800       | 19,602               | 44.9             | 3.0                |

##### 4.2 Simulator

We wrote a trace-driven simulator in Python. It replays each trace in order against an initially empty cache and records whether each request hits. As is usual in web-cache simulation, a request whose size differs from that of the cached copy is taken to mean that the object changed at its origin. It counts as a miss and the stale copy is removed. An object larger than the whole cache is passed through without being stored. Cache size means object bytes only, and the bytes resident in any cache never exceed its size. One MB is 2²⁰ bytes.

##### 4.3 Policies and Parameters

We compare GATE with LRU and FIFO, the two policies that ship with the proxies most often found on this class of appliance. We test caches of 32, 64, 128, 256 and 512 MB. For GATE we try α in {1/256, 1/64, 1/16, 1/4, 1} for every trace and cache size and report the best. LRU and FIFO have no parameters.

##### 4.4 Metric

We report the hit ratio, which is the number of hits divided by the number of requests over the full fourteen days.

#### 5 Results

##### 5.1 Hit Ratio

Table 2 and Figure 1 give the hit ratio of each policy. GATE beats LRU in ten of the fifteen combinations. The gain is largest where memory is scarcest. At 32 MB, GATE raises the hit ratio from 19.6% to 45.1% on LIB, from 28.2% to 58.2% on SCH and from 20.5% to 36.8% on MED. Averaged over all fifteen combinations the gain over LRU is 35%, with a maximum of 130% on LIB at 32 MB.

**Table 2.** Hit ratio (%) over the full trace. Gain is the relative improvement of GATE over LRU.

| **Trace** | **Cache (MB)** | **FIFO** | **LRU** | **GATE** | **Best α** | **Gain (%)** |
|-----------|----------------|----------|---------|----------|------------|--------------|
| LIB       | 32             | 17.8     | 19.6    | 45.1     | 1/256      | +130         |
|           | 64             | 24.5     | 26.8    | 47.4     | 1/256      | +77          |
|           | 128            | 31.2     | 34.3    | 47.6     | 1/256      | +39          |
|           | 256            | 38.0     | 41.4    | 47.7     | 1/64       | +15          |
|           | 512            | 44.5     | 48.6    | 48.0     | 1/64       | −1           |
| SCH       | 32             | 26.5     | 28.2    | 58.2     | 1/256      | +106         |
|           | 64             | 37.2     | 39.1    | 58.7     | 1/64       | +50          |
|           | 128            | 45.9     | 49.0    | 58.8     | 1/16       | +20          |
|           | 256            | 53.3     | 57.2    | 59.6     | 1/16       | +4           |
|           | 512            | 60.1     | 63.9    | 60.8     | 1/16       | −5           |
| MED       | 32             | 20.5     | 20.5    | 36.8     | 1/256      | +79          |
|           | 64             | 29.9     | 28.8    | 39.1     | 1/256      | +35          |
|           | 128            | 43.7     | 44.8    | 41.1     | 1/16       | −8           |
|           | 256            | 51.9     | 53.6    | 47.5     | 1/64       | −11          |
|           | 512            | 57.8     | 60.2    | 55.9     | 1/64       | −7           |

(picture)

**Figure 1.** Hit ratio against cache size for the three traces.

The size of the gain at 32 MB deserves emphasis. A 32 MB GATE cache reaches a higher hit ratio than a 256 MB LRU cache on LIB and on SCH. On these two traces the working set of small, repeatedly requested objects is compact, and once the gates keep everything else out, it fits in very little memory.

At 512 MB the advantage is gone on all three traces, and on MED it is gone from 128 MB upward. With that much space LRU can hold the recorded lessons in full, and the second gate costs GATE one additional miss for every object it goes on to store.

##### 5.2 Choice of α

The best α varies with the trace and the size of the cache. At 32 MB a strict gate is always best: α = 1/256 admits only objects of up to 128 KB. As the cache grows the best α rises to between 1/64 and 1/16 on most combinations. The exception is LIB, whose popular objects are small enough for a strict gate to remain competitive up to 128 MB. We recommend that operators try the five values in Section 4.3 on a sample of their own traffic.

##### 5.3 Backhaul Traffic

Every hit is a request that does not cross the backhaul link, so backhaul traffic falls in step with the miss ratio. On LIB with a 64 MB cache, GATE lowers the miss ratio from 73.2% to 52.6%. The branch therefore sends 28% less traffic over its link than it would with LRU. On SCH at the same size the reduction is 32%. For a site whose link is saturated every afternoon, savings of this size are comparable to a tier upgrade from the service provider and cost nothing.

#### 6 Advice for Operators

*Sizing.* Because of Proposition 1, the hit ratio of GATE is a non-decreasing function of cache size. An operator can therefore simulate the largest size under consideration and treat the result as a ceiling for every smaller size, and can interpolate between two simulated sizes without risk of a surprise in between. If the largest size does not meet the target, no smaller one will.

*Buying.* On two of our three traces, 32 MB of cache with GATE does more than 256 MB with LRU. An operator who is choosing between a larger flash module and a change of policy should change the policy first.

*Deployment.* GATE sits in front of an unmodified LRU store. In our prototype the change to the proxy is about forty lines. The only setting is α, and α = 1/64 is a reasonable place to start for caches of 64 MB or less.

#### 7 Limitations

The three sites are small, belong to one cooperative and were logged in the same fortnight. Sites with different users, or the same sites in exam season or summer, may behave differently. Our simulator does not model object expiry, so content that changes without changing size is counted as a hit. We do not measure response time. We ran no policy more recent than LRU, although several are discussed in Section 2. The simulator also logs the number of bytes each policy writes to flash, which bears on the life of an eMMC module, but we do not analyze it here.

#### 8 Conclusion

Small caches at the edge of small sites fail under LRU because they store objects that are too large or that will not be asked for again. Two simple admission gates correct both faults. On logs from three public sites GATE improves hit ratio by 35% on average, lowers backhaul traffic in proportion, and allows a 32 MB cache to do the work of a 256 MB one at two of the three. It runs in constant time, has one parameter, and behaves predictably as the cache grows. We believe it is a good default for router-class appliances.

#### Data Availability

The traces and the simulator were supplied to the editor with this submission.

#### References

\[1\] L. A. Belady. A study of replacement algorithms for a virtual-storage computer. *IBM Systems Journal*, 5(2):78–101, 1966.

\[2\] R. L. Mattson, J. Gecsei, D. R. Slutz and I. L. Traiger. Evaluation techniques for storage hierarchies. *IBM Systems Journal*, 9(2):78–117, 1970.

\[3\] L. A. Belady, R. A. Nelson and G. S. Shedler. An anomaly in space-time characteristics of certain programs running in a paging machine. *Communications of the ACM*, 12(6):349–353, 1969.

\[4\] P. Cao and S. Irani. Cost-aware WWW proxy caching algorithms. In *Proc. USENIX Symposium on Internet Technologies and Systems*, 1997.

\[5\] L. Cherkasova. Improving WWW proxies performance with Greedy-Dual-Size-Frequency caching policy. Technical Report HPL-98-69R1, Hewlett-Packard Laboratories, 1998.

\[6\] T. Johnson and D. Shasha. 2Q: A low overhead high performance buffer management replacement algorithm. In *Proc. VLDB*, pages 439–450, 1994.

\[7\] N. Megiddo and D. S. Modha. ARC: A self-tuning, low overhead replacement cache. In *Proc. USENIX FAST*, 2003.

\[8\] B. M. Maggs and R. K. Sitaraman. Algorithmic nuggets in content delivery. *ACM SIGCOMM Computer Communication Review*, 45(3):52–66, 2015.

\[9\] G. Einziger, R. Friedman and B. Manes. TinyLFU: A highly efficient cache admission policy. *ACM Transactions on Storage*, 13(4), article 35, 2017.

\[10\] D. S. Berger, R. K. Sitaraman and M. Harchol-Balter. AdaptSize: Orchestrating the hot object memory cache in a content delivery network. In *Proc. USENIX NSDI*, 2017.

## GLJAC\_author\_guidelines.pdf

[Open the file](inputs/GLJAC_author_guidelines.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
GLJAC Guidelines for Authors, January 2026
1
Guidelines for Authors
Great Lakes Journal of Applied Computing. Revised January 2026.
1. Scope and readers
GLJAC publishes applied computing research of use to people who teach computing or who build and run
systems in small and mid-sized organizations. Articles should be readable by a practitioner with a computing
degree who is not a specialist in the topic.
2. Length
The main text of a research article may not exceed 4,500 words. The main text runs from the Introduction to
the Conclusion and excludes the abstract, algorithm listings, tables, captions, the data statement and the
references. The abstract may not exceed 200 words. An article may contain at most six tables and figures in
total. A figure with several panels counts as one. There are no online appendices. The same limits apply to
revisions.
3. Anonymous review
Review is double-anonymous, in every round. The manuscript, the response to reviewers and the code
archive must not name the authors or their institution, and must not give details from which either can
readily be worked out. Check file headers and document properties. Acknowledgments are added after
acceptance.
4. Manuscript format
Submit one .docx file, single column, 11-point type, pages numbered. Number sections. Tables must be
editable tables and not pictures. Place tables and figures near their first mention. Figures must be legible
when printed in grayscale at a width of 6.5 inches, and line styles or markers must distinguish the series
without color. Define every metric on first use.
5. References
Number references in order of first citation. Cite only work you have consulted. Give authors, title, venue
and year, with pages or article number where these exist.
6. Revisions
A revision has three parts.
Revised manuscript. A complete, clean article. Set new and changed text in dark blue so that reviewers can
find it. Do not leave tracked changes or struck-out text in the file.
Response to reviewers. One .docx file. Reproduce each numbered comment in full and reply directly
beneath it. Say what was changed and where, or why no change was made. Replies may not exceed 2,500
words in total, not counting the reproduced comments. Reviewers see each other's comments and your
replies to them.
Code archive. One .zip file with the code that produces every number in the article, a results file in .csv
format and a short readme that says how to run it. Each number in a table should be traceable to a row in the
results file. The archive is released with the article if it is accepted.

--- page 2 of 2 ---
GLJAC Guidelines for Authors, January 2026
2
7. Data and code
Every article carries a Data Availability statement. Authors are expected to make public the data behind
their results. Where they cannot, the statement must say what is withheld and why, and what a reader can use
in its place.
8. After acceptance
The production editor, Sandra Franklin, sends proofs within three weeks. Authors have five working days to
return them.
```

## edgecache.py

[Open the file](inputs/edgecache.py) · Python code, 4 KB

```
#!/usr/bin/env python3
"""edgecache.py - trace-driven simulator for small object caches

D. Lopez, Anthony Wayne Institute of Computing      v0.9  2026-03-19
Used for Table 2 and Figure 1 of the GATE paper.

Trace rows are  t_s,obj,bytes  (see lab_notes.txt).
Every policy answers one call:

    policy.request(key, size) -> True on a hit, False on a miss

Convention (same as the paper, Section 4.2): if an object is cached but the
request carries a different size, the object has changed upstream.  That is a
miss, and the stale copy goes.
"""
import csv
import gzip
from collections import OrderedDict

MB = 1024 * 1024
GHOST_ENTRIES = 4096


class LRU:
    name = "LRU"

    def __init__(self, capacity):
        self.capacity = capacity
        self.items = OrderedDict()      # key -> size, oldest first
        self.used = 0
        self.written = 0                # bytes written to flash

    def request(self, key, size):
        old = self.items.get(key)
        if old == size:
            self.items.move_to_end(key)
            return True
        if old is not None:             # changed upstream
            self.used -= self.items.pop(key)
        self._insert(key, size)
        return False

    def _insert(self, key, size):
        if size > self.capacity:        # can never fit, pass it through
            return
        while self.used + size > self.capacity:
            _, gone = self.items.popitem(last=False)
            self.used -= gone
        self.items[key] = size
        self.used += size
        self.written += size


class FIFO(LRU):
    name = "FIFO"

    def request(self, key, size):
        if self.items.get(key) == size:
            return True                 # no reordering on a hit
        return super().request(key, size)


class GATE:
    """LRU behind two gates.

    size gate     only objects of at most alpha * capacity are admitted
    second gate   an object is admitted on its second miss; first misses are
                  remembered (key only) in a ghost list of GHOST_ENTRIES keys
    """
    name = "GATE"

    def __init__(self, capacity, alpha, ghost_entries=GHOST_ENTRIES):
        self.capacity = capacity
        self.limit = alpha * capacity
        self.items = OrderedDict()
        self.ghost = OrderedDict()
        self.ghost_entries = ghost_entries
        self.used = 0
        self.written = 0

    def request(self, key, size):
        old = self.items.get(key)
        if old == size:
            self.items.move_to_end(key)
            return True
        seen = key in self.ghost
        if old is not None:             # changed upstream
            self._drop(key)
            self.used -= old
            seen = True                 # known object, skip the second gate
        if size > self.limit:
            return False
        if not seen:
            self._remember(key)
            return False
        self.ghost.pop(key, None)
        while self.used + size > self.capacity:
            self._drop(next(iter(self.items)))
        self.items[key] = size
        self.used += size
        self.written += size
        return False

    def _drop(self, key):
        self.used -= self.items.pop(key)

    def _remember(self, key):
        self.ghost[key] = None
        if len(self.ghost) > self.ghost_entries:
            self.ghost.popitem(last=False)


def load(path):
    """Return the trace as a list of (t_s, obj, bytes), in file order."""
    with gzip.open(path, "rt", newline="") as fh:
        rows = csv.reader(fh)
        next(rows)
        return [(int(t), int(k), int(b)) for t, k, b in rows]


def simulate(policy, trace):
    hits = 0
    for _, key, size in trace:
        if policy.request(key, size):
            hits += 1
    return {
        "requests": len(trace),
        "hits": hits,
        "hit_ratio": hits / len(trace),
        "mb_requested": sum(b for _, _, b in trace) / MB,
        "mb_written": policy.written / MB,
    }
```

## lab\_notes.txt

[Open the file](inputs/lab_notes.txt) · text, 2 KB

```
GATE / small caches - notes for Rosemary                D.L.  last edit 6/12/26

FILES
  trace_LIB.csv.gz  trace_SCH.csv.gz  trace_MED.csv.gz
     t_s     seconds since 00:00 on Mon Feb 2 (so day 1 = 0..86399,
             day 3 starts at 172800, last day is day 14 = Sun Feb 15)
     obj     random integer per URL. Not comparable between traces.
     bytes   response body size
     Rows are in arrival order. Several rows can share a second, keep the order.
  edgecache.py        policies + simulate()
  make_tables.py      writes results_submitted.csv. That file is Table 2 / Fig 1
                      as sent on April 2. Standard library only.
  trace_permission.eml   Kathryn's terms

THINGS I KEEP FORGETTING
  - LIB closes at 8 pm, MED at 9. SCH has a handful of requests on Sat/Sun
    (somebody's always in there) so don't panic at the tiny weekend counts.
  - Size change = new version = miss. 1,500-2,100 of these per trace, nearly all
    of them on a hundred or so busy objects (front pages, feeds, manifests).
  - mb_written is everything put INTO the cache, i.e. what the eMMC has to
    absorb. Put it in because Julie asked about flash wear. The modules in
    the appliances are the cheap ones. Never did anything with it.
  - ghost list is 4,096 keys everywhere. Tried others on LIB back in Feb.
    1,024 cost 4 to 6 points. 16,384 gained about 3 from 128 MB up, nothing
    much below that. Kept 4,096 for all three sites. Not in the paper.
  - LIB has no software updates worth mentioning. SCH is the one with the
    24-machines-at-once package pulls. MED: 8 people, same lesson, different
    start times.

NOT DONE
  - GDSF. Know the reviewers will ask.
  - hit ratio per day
  - the proof for Prop 1. Ran out of pages and, honestly, time.

I'm out of reach from July 6 until the fall term starts.
```

## make\_tables.py

[Open the file](inputs/make_tables.py) · Python code, 2 KB

```
#!/usr/bin/env python3
"""make_tables.py - writes results_submitted.csv (Table 2, Figure 1)

usage:  python3 make_tables.py
"""
import csv

from edgecache import FIFO, GATE, LRU, MB, load, simulate

TRACES = ["LIB", "SCH", "MED"]
SIZES_MB = [32, 64, 128, 256, 512]
ALPHAS = [1 / 256, 1 / 64, 1 / 16, 1 / 4, 1]
OUT = "results_submitted.csv"

fields = ["trace", "cache_mb", "policy", "alpha", "requests", "hits",
          "hit_ratio", "mb_requested", "mb_written"]

with open(OUT, "w", newline="") as fh:
    out = csv.DictWriter(fh, fieldnames=fields)
    out.writeheader()
    for name in TRACES:
        trace = load(f"trace_{name}.csv.gz")
        for mb in SIZES_MB:
            runs = [("LRU", "", simulate(LRU(mb * MB), trace)),
                    ("FIFO", "", simulate(FIFO(mb * MB), trace))]
            # GATE: run the grid, keep the best
            best = None
            for a in ALPHAS:
                r = simulate(GATE(mb * MB, a), trace)
                if best is None or r["hits"] > best[2]["hits"]:
                    best = ("GATE", f"1/{round(1 / a)}", r)
            runs.append(best)
            for policy, alpha, r in runs:
                out.writerow({
                    "trace": name, "cache_mb": mb, "policy": policy,
                    "alpha": alpha, "requests": r["requests"],
                    "hits": r["hits"],
                    "hit_ratio": f"{r['hit_ratio']:.4f}",
                    "mb_requested": f"{r['mb_requested']:.1f}",
                    "mb_written": f"{r['mb_written']:.1f}"})
            print(name, mb, "done")
```

## results\_submitted.csv

[Open the file](inputs/results_submitted.csv) · CSV table, 2 KB

| trace | cache\_mb | policy | alpha | requests | hits | hit\_ratio | mb\_requested | mb\_written |
|---|---|---|---|---|---|---|---|---|
| LIB | 32 | LRU |   | 83850 | 16423 | 0.1959 | 10897.0 | 5875.8 |
| LIB | 32 | FIFO |   | 83850 | 14938 | 0.1782 | 10897.0 | 6269.6 |
| LIB | 32 | GATE | 1/256 | 83850 | 37827 | 0.4511 | 10897.0 | 146.8 |
| LIB | 64 | LRU |   | 83850 | 22506 | 0.2684 | 10897.0 | 4885.0 |
| LIB | 64 | FIFO |   | 83850 | 20535 | 0.2449 | 10897.0 | 5127.3 |
| LIB | 64 | GATE | 1/256 | 83850 | 39764 | 0.4742 | 10897.0 | 156.8 |
| LIB | 128 | LRU |   | 83850 | 28767 | 0.3431 | 10897.0 | 4548.8 |
| LIB | 128 | FIFO |   | 83850 | 26166 | 0.3121 | 10897.0 | 4643.4 |
| LIB | 128 | GATE | 1/256 | 83850 | 39910 | 0.4760 | 10897.0 | 172.9 |
| LIB | 256 | LRU |   | 83850 | 34749 | 0.4144 | 10897.0 | 4291.8 |
| LIB | 256 | FIFO |   | 83850 | 31819 | 0.3795 | 10897.0 | 4382.7 |
| LIB | 256 | GATE | 1/64 | 83850 | 40006 | 0.4771 | 10897.0 | 220.9 |
| LIB | 512 | LRU |   | 83850 | 40715 | 0.4856 | 10897.0 | 4019.4 |
| LIB | 512 | FIFO |   | 83850 | 37337 | 0.4453 | 10897.0 | 4137.7 |
| LIB | 512 | GATE | 1/64 | 83850 | 40230 | 0.4798 | 10897.0 | 415.1 |
| SCH | 32 | LRU |   | 73180 | 20643 | 0.2821 | 31172.1 | 9340.9 |
| SCH | 32 | FIFO |   | 73180 | 19396 | 0.2650 | 31172.1 | 10216.7 |
| SCH | 32 | GATE | 1/256 | 73180 | 42609 | 0.5822 | 31172.1 | 107.8 |
| SCH | 64 | LRU |   | 73180 | 28619 | 0.3911 | 31172.1 | 3238.4 |
| SCH | 64 | FIFO |   | 73180 | 27237 | 0.3722 | 31172.1 | 3920.7 |
| SCH | 64 | GATE | 1/64 | 73180 | 42983 | 0.5874 | 31172.1 | 120.7 |
| SCH | 128 | LRU |   | 73180 | 35833 | 0.4897 | 31172.1 | 2611.8 |
| SCH | 128 | FIFO |   | 73180 | 33598 | 0.4591 | 31172.1 | 2667.9 |
| SCH | 128 | GATE | 1/16 | 73180 | 42998 | 0.5876 | 31172.1 | 126.5 |
| SCH | 256 | LRU |   | 73180 | 41864 | 0.5721 | 31172.1 | 2421.5 |
| SCH | 256 | FIFO |   | 73180 | 38975 | 0.5326 | 31172.1 | 2479.8 |
| SCH | 256 | GATE | 1/16 | 73180 | 43614 | 0.5960 | 31172.1 | 314.2 |
| SCH | 512 | LRU |   | 73180 | 46793 | 0.6394 | 31172.1 | 2075.4 |
| SCH | 512 | FIFO |   | 73180 | 43949 | 0.6006 | 31172.1 | 2195.8 |
| SCH | 512 | GATE | 1/16 | 73180 | 44458 | 0.6075 | 31172.1 | 783.1 |
| MED | 32 | LRU |   | 76800 | 15783 | 0.2055 | 45938.8 | 34711.7 |
| MED | 32 | FIFO |   | 76800 | 15722 | 0.2047 | 45938.8 | 33386.8 |
| MED | 32 | GATE | 1/256 | 76800 | 28293 | 0.3684 | 45938.8 | 122.4 |
| MED | 64 | LRU |   | 76800 | 22154 | 0.2885 | 45938.8 | 25516.6 |
| MED | 64 | FIFO |   | 76800 | 22969 | 0.2991 | 45938.8 | 23062.2 |
| MED | 64 | GATE | 1/256 | 76800 | 29997 | 0.3906 | 45938.8 | 132.4 |
| MED | 128 | LRU |   | 76800 | 34367 | 0.4475 | 45938.8 | 10418.1 |
| MED | 128 | FIFO |   | 76800 | 33573 | 0.4371 | 45938.8 | 10263.1 |
| MED | 128 | GATE | 1/16 | 76800 | 31549 | 0.4108 | 45938.8 | 6166.8 |
| MED | 256 | LRU |   | 76800 | 41157 | 0.5359 | 45938.8 | 6390.2 |
| MED | 256 | FIFO |   | 76800 | 39827 | 0.5186 | 45938.8 | 6591.1 |
| MED | 256 | GATE | 1/64 | 76800 | 36480 | 0.4750 | 45938.8 | 4658.3 |
| MED | 512 | LRU |   | 76800 | 46264 | 0.6024 | 45938.8 | 5497.4 |
| MED | 512 | FIFO |   | 76800 | 44398 | 0.5781 | 45938.8 | 5685.4 |
| MED | 512 | GATE | 1/64 | 76800 | 42918 | 0.5588 | 45938.8 | 3732.3 |

## trace\_LIB.csv.gz

[Open the file](inputs/trace_LIB.csv.gz) · GZ file, 601 KB

GZ file (601 KB).

## trace\_MED.csv.gz

[Open the file](inputs/trace_MED.csv.gz) · GZ file, 504 KB

GZ file (504 KB).

## trace\_SCH.csv.gz

[Open the file](inputs/trace_SCH.csv.gz) · GZ file, 487 KB

GZ file (487 KB).

## trace\_permission.eml

[Open the file](inputs/trace_permission.eml) · email, 2 KB

```
From: Kathryn Hollis <khollis@stjosephlearningcoop.org>
To: Delia Lopez <dlopez@awic-fortwayne.org>
Cc: Rosemary Wells <rwells@awic-fortwayne.org>, <>
Date: Thu, 22 Jan 2026 15:41:07 -0500
Subject: RE: Logging at the three sites - what we can agree to

Delia,

The directors met Tuesday and said yes. Lori will put the loggers in on
Friday the 30th so you get clean days from Monday Feb 2. These are the terms.
They apply to all three sites.

1. URLs get swapped for random numbers on our side before anything leaves.
   No client addresses, no user names. We keep the lookup table and will
   delete it once Lori has checked your files.

2. You can publish totals, averages, charts, anything that is added up.
   You can't post or pass on the request-by-request files. A journal's editor
   and reviewers may have them in confidence to check your work.

3. Don't name the cooperative or the sites in print, and leave out the town
   and county. There is only one cooperative like us around here. "A library
   branch in the Midwest" is fine.

4. Delete the request files by December 31, 2027.

If somebody else wants the files they can write to us and the directors will
look at it.

Kathryn Hollis
Operations Manager
St. Joseph Learning Cooperative


> On Jan 14, 2026, at 10:20 AM, Delia Lopez wrote:
>
> Hi Kathryn, thanks for the call. To put it in writing: two weeks of web
> request logs from the branch, the school lab and the media lab, time,
> object and size only. We are testing which files a small cache should keep.
> Rosemary and I would write it up for a journal this spring.
```
