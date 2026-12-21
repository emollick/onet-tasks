# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GLJAC-2026-0147\_code\_archive.zip

[Open the file](output/GLJAC-2026-0147_code_archive.zip) · ZIP archive, 384 KB

```
GLJAC-2026-0147_code/README.txt  (3,645 bytes)
GLJAC-2026-0147_code/edgecache.py  (13,002 bytes)
GLJAC-2026-0147_code/run_all.py  (17,720 bytes)
GLJAC-2026-0147_code/make_figures.py  (4,050 bytes)
GLJAC-2026-0147_code/make_synthetic.py  (2,038 bytes)
GLJAC-2026-0147_code/tests.py  (6,028 bytes)
GLJAC-2026-0147_code/results.csv  (112,210 bytes)
GLJAC-2026-0147_code/figure1.png  (310,273 bytes)
GLJAC-2026-0147_code/figure2.png  (106,203 bytes)
```

## GLJAC-2026-0147\_response\_to\_reviewers.docx

[Open the file](output/GLJAC-2026-0147_response_to_reviewers.docx) · Word document, 41 KB

*Manuscript GLJAC-2026-0147, revision. Author names withheld for review. Reviewers’ comments are reproduced in full in shaded boxes.*

#### Note to the editor

Dear Editor,

Rerunning the work reversed our main claim. The first version said that GATE raises the hit ratio and cuts backhaul traffic. The revision says that GATE often raises the hit ratio in small caches and always raises traffic. At all three sites and all five cache sizes it sent more bytes over the link than LRU. The abstract now tells readers to leave GATE off if the link is the bottleneck, and to turn it on only if flash wear is the bigger worry and the link has room to spare.

Three things changed the result. Comment 1.3 led us to an error in our simulator that let GATE use more memory than it was given. The parameter α is now chosen on days 1 and 2 and tested on days 3 to 14. And we now count bytes, where the first version assumed that they follow hits.

GDSF has a higher hit ratio than GATE in fourteen of fifteen combinations. Our Proposition 1 was false, and the sizing advice built on it is withdrawn. The title, abstract, tables and figures are new.

We did not do what was asked in 2.2, 2.4, 3.2 and 3.3, and 2.3 turned out to be impossible. We give our reasons under each.

The authors

#### Reviewer 1

> **1.1** Table 2 reports the best of five values of α for each trace and cache size, chosen with the whole trace in view. LRU and FIFO get no such help, and no operator could do it. Please use days 1 and 2 of each trace as a warm-up and selection period. Start each cache empty at the beginning of day 1. For each trace and cache size pick the α with the highest hit ratio over all requests in days 1 and 2. Then fix it, keep the cache contents, and report every policy on days 3 to 14 only.

Done, exactly as you describe. Section 4.3 gives the protocol, and every figure in Section 5 that compares policies covers days 3 to 14 only. Ties go to the smaller α.

You were right that the old procedure flattered GATE. Against the best α in hindsight, selection on two days costs 14.4 points on MED at 64 MB, 9.3 on SCH at 64 MB and less than 6 elsewhere (Section 5.2). GATE now beats LRU in nine of the fifteen combinations, where we had claimed ten.

> **1.2** Beating LRU and FIFO is a low bar in 2026. The paper cites GDSF \[5\] and then ignores it. GDSF was designed for exactly this problem, objects of mixed size in a small cache. Please implement it with unit cost and include it in every comparison.

Done. GDSF with unit cost is in Tables 2 and 3 and Figure 1 and is described in Section 4.3. It has a higher hit ratio than LRU in all fifteen combinations and than GATE in fourteen. The exception is SCH at 32 MB, where GATE has 54.4% and GDSF 49.1%. A variant of GDSF that can decline to store a new object reaches 57.5% there. Elsewhere its hit ratio is within 2.2 points of the one we print, and it usually sends more traffic. Both are in the results file.

GDSF also sends more over the link than LRU in all fifteen combinations. It is the better choice for hit ratio but does not solve the backhaul problem.

> **1.3** The 32 MB results surprised me. On LIB, GATE reaches 45.1% with 32 MB, and sixteen times as much memory then adds less than three points. On SCH the curve is flatter still. The text says the working set is "compact" and leaves it there. Please explain the mechanism properly. A paragraph should do.

You were right to be surprised. The result was wrong. When a cached object changed at its origin, our GATE code subtracted the size of the old copy twice. The cache then believed it had free space that it did not have, and the error grew with every change. On LIB the “32 MB” cache held up to 75 MB. LRU and FIFO were not affected.

With only this line corrected, and the old α and old fourteen-day window kept, GATE at 32 MB falls from 45.1% to 40.0% on LIB, from 58.2% to 53.2% on SCH and from 36.8% to 33.2% on MED. The effect is at most 2.3 points at 64 MB and 0.4 above that. With the new protocol as well, the 32 MB figures are 39.2%, 54.4% and 33.7%. The archive keeps the faulty version, clearly labeled, so that this can be checked, and a test now verifies the resident bytes of every policy after every request.

The curve is still rather flat, and Section 5.1 now explains why. Objects of up to 128 KB receive 93% of the requests on LIB but hold 17% of the bytes, so a policy that keeps room for them can serve many requests from 32 MB. Beyond that GATE is held back by its own rules. With a strict α too few objects pass to fill the cache. With a loose one the size limit grows with the cache, and large objects take up the added memory. The word “compact” is gone.

> **1.4** Which gate does the work? Please add an ablation with the size gate alone and the second gate alone, using the α you selected for full GATE.

Done, in Table 4 and Section 5.5, with the α selected for full GATE. Neither gate does it alone. On LIB at 32 MB the size gate adds 8.1 points to LRU, the second gate 3.9, and both together 19.5. In small caches most of the extra traffic comes from the size gate. The second gate alone cuts flash writes by 26% to 74%. From 256 MB upward, and on MED from 64 MB, the selected α refuses almost nothing and full GATE is the second gate alone.

> **1.5** Minor. Section 5.3 could say more. It is one paragraph on what the introduction presents as the reason for doing this at all.

It should have said something different. The old section took the fall in the miss ratio for a fall in traffic. That holds only if all objects have the same size. We now measure the bytes of every miss. Section 5.3 is rewritten around Table 3 and the lower half of Figure 1, and works through one case in detail. GATE’s traffic is above LRU’s in all fifteen combinations, and for every α we tried. The claims of 28% and 32% less traffic, and the comparison with a tier upgrade, are withdrawn.

#### Reviewer 2

> **2.1** Give readers the number they will remember. How much backhaul traffic, in gigabytes, does a library branch with a 64 MB cache save by switching from LRU to GATE? Put it in the abstract.

The number is in the abstract, but it is not a saving. With a 64 MB cache the library branch pulls 7.8 GB over the link in twelve days with GATE and 4.0 GB with LRU. Switching costs it 3.8 GB.

The reason is in Section 5.3. GATE refuses objects over 4 MB at this setting. They are fewer than one request in a hundred, but LRU was serving most of them from the cache. GATE’s 12,587 additional hits on small objects give back 0.35 GB, and the hits it loses on large ones cost 4.17 GB. If you have handed the first version to a technician, please pass this on. For a clinic on a slow link our advice is now to leave GATE off.

> **2.2** There is an error in Table 2. On MED at 64 MB, FIFO (29.9%) is above LRU (28.8%). FIFO ignores hits and so can never do better than LRU. Please fix the FIFO code and rerun it.

We made no change, because the FIFO code is correct. We checked it and LRU against a second, independently written version of each, and they agree request by request. FIFO can do better than LRU. Take a cache that holds two objects of equal size and the requests a b a c b. Under FIFO, c pushes out a, and the last request hits, for two hits in all. Under LRU the hit on a moves it ahead of b, so c pushes out b, and the last request misses, for one hit.

Something similar happens on MED, where small groups replay the same segments at different times. LRU renews a segment each time it is played and holds it long after the last viewer has gone. FIFO lets it go sooner. On days 3 to 14 at 64 MB, FIFO scores 30.2% and LRU 29.1%. FIFO gains 1,059 hits on objects over 1 MB and loses 367 on smaller ones. We should have explained this the first time, and Section 5.1 now does.

> **2.3** Proposition 1 is stated without proof. The sizing advice in Section 6, which is the part I would use first, rests on it. Please print the proof. It need not be long.

We cannot print the proof, because the proposition is false. We found this when we tried to write it out. A larger GATE cache can miss where a smaller one hits, for two separate reasons, and Section 3.3 gives a short example of each. It also happens on real traffic. With α = 1/4 on SCH, the hit ratio falls from 53.6% at 32 MB to 50.4% at 128 MB.

The sizing advice you would have used first is therefore wrong for GATE, and we have withdrawn it. Section 6 now says to simulate each size you might buy and not to interpolate. What can be proved is inclusion for the size gate alone with a limit fixed in bytes. This is the new Proposition 1, with its proof, and it covers plain LRU. So for LRU you can still take one run at the largest size as a ceiling for the smaller ones.

> **2.4** Section 7 undersells the work. I would cut it and use the space for the proof.

We kept Section 7 and extended it. Reviewer 3 asks in 3.4 how far the findings carry, and with three sites the paper owes its readers an answer. The results are also less favorable than they were, so the limits matter more to someone deciding whether to switch GATE on. The proof fits without the cut.

#### Reviewer 3

> **3.1** Readers cannot judge these hit ratios without knowing what is achievable. Please add Belady's MIN, which evicts the object whose next request is furthest in the future. It is the optimal offline policy, so its hit ratio is the ceiling for every other policy. Report the gap between GATE and this optimum.

We added MIN (Table 2 and Figure 1), but it is not a ceiling here. MIN is optimal when all objects have the same size. With mixed sizes it can keep one large object that is needed soon and lose many small ones needed a little later. The data show it: GATE beats MIN at 32 MB on all three traces, and GDSF beats MIN in ten of the fifteen combinations.

To answer your real question we added an upper bound that does hold for mixed sizes. A hit requires an object to stay resident between two requests, and this takes up space for a time. The bound fills the space available with the cheapest possible hits (Section 4.3). GATE is 8 to 43 points below it. An offline heuristic that weighs size as well as distance comes within 5 points of the bound in twelve combinations and within 12 in the rest, so the bound is a fair guide to what is achievable. The gap between MIN and GATE runs from −15.1 to +15.4 points and follows from Table 2.

> **3.2** There is no statistical treatment. Each request is a trial that hits or misses. With more than 70,000 trials per trace there is ample power. Please give a 95% binomial confidence interval for every hit ratio and a p-value for each of the fifteen comparisons between GATE and LRU.

We have not added these, because they would mislead. A binomial interval assumes that requests are independent trials. In a cache they are not, since whether one request hits depends on what earlier requests left there. The day-to-day variance of LRU’s hit ratio is 7 to 91 times the binomial variance, so the intervals would be far too narrow. LIB at 512 MB shows the danger. GATE leads by 0.7 points. A test on independent requests gives z = 2.5 and p = 0.01, yet GATE is behind on four of the twelve days. Nor are three sites chosen for convenience a random sample from which a p-value could speak about others.

You are right that readers need some measure of how firm the differences are. We now show the difference between GATE and LRU on each of the twelve days (Figure 2), and Table 2 counts the days on which GATE is ahead. Section 5.6 says which leads are steady and which are not. All daily differences are in the results file.

> **3.3** The three traces should be deposited in a public repository at request level, so that others can reproduce the tables.

We cannot do this. The organization that runs the sites let us log on the condition that request-level records are not published or passed on, even with object names replaced by random numbers. The agreement allows totals, averages and charts, and it allows the editor and reviewers to examine the logs in confidence. The editor holds the files, and you are welcome to ask for them on those terms.

The Data Availability statement now says what is withheld, why, and how a reader can ask for access. In place of the logs we release the code, a results file with the totals behind every table, and a generator of synthetic traces on which the code runs from end to end. The synthetic traces do not reproduce our tables, and we say so.

> **3.4** Three sites in one fortnight is a narrow base. How far do the authors think the findings carry?

We answer this in Section 7. We expect the direction of the traffic result to carry to other sites, though not its size. It follows from two conditions that anyone can check in a log: large objects hold most of the bytes, and they are requested again soon enough for LRU to catch them. Where large objects are rarely repeated, the result could go the other way. The hit ratio results are less secure, since they already differ in sign between our three sites. We ask readers not to use our figures as forecasts and to test on their own traffic, and Section 6 says how.

#### Other changes

- GATE was said to have one parameter. The length of its ghost list is a second one. We had settled on 4,096 keys in trials on LIB, and we now say so and report its effect (Sections 4.3 and 5.2).

- We now report flash writes, which the first version logged but did not analyze. They are GATE’s one consistent advantage (Section 5.4).

- The average gain of 35%, the claim that 32 MB of GATE matches 256 MB of LRU, and the advice to change policy before buying memory are gone. So is the remark about forty lines of proxy code, which nothing in our archive supports.

- Object sizes span five orders of magnitude, not six. Site descriptions are less specific, as our agreement requires. References 4, 7 and 10 now have page numbers.

## GLJAC-2026-0147\_revised\_manuscript.docx

[Open the file](output/GLJAC-2026-0147_revised_manuscript.docx) · Word document, 407 KB

*Manuscript GLJAC-2026-0147, revision. Author names withheld for review. New and changed text is in dark blue.*

#### Abstract

Libraries, schools and community learning centers often sit behind slow backhaul links and can cache only a few hundred megabytes of web objects. GATE is a rule that lets a least-recently-used (LRU) cache store an object only if it is small and only on its second miss. We replay two-week logs from three sites with caches of 32 to 512 MB, tune GATE on days 1 and 2, and report days 3 to 14. GATE has a higher hit ratio (share of requests served from the cache) than LRU in nine of fifteen combinations of site and size, but sends more bytes over the link in all fifteen. A library branch with a 64 MB cache saves no traffic by switching: its hit ratio rises from 27.0% to 44.2%, yet it pulls 3.8 GB more in twelve days. GreedyDual-Size-Frequency beats GATE's hit ratio in fourteen combinations but also adds traffic. GATE's one consistent benefit is 26% to 99% fewer bytes written to flash. If your link is the bottleneck, leave GATE off and run LRU. Turn it on only if flash wear is the bigger worry and the link has room to spare.

#### 1 Introduction

A public library branch with twenty public computers and a busy wireless network generates tens of thousands of web requests in a fortnight. Much of that traffic repeats. The same catalog pages, news sites, course pages and software packages are fetched again and again across a backhaul link that the site shares with everything else it does. A cache at the edge of the site is the standard remedy, and it has been studied for three decades.

What has changed is where the cache runs. Sites of this kind no longer keep a server in a closet. They run a router-class appliance with a low-power processor and a small eMMC flash module, and the operator can set aside somewhere between 32 and 512 MB for cached objects. Published cache policies are mostly evaluated at content-delivery scale, with caches of tens of gigabytes to terabytes and request rates that no library will ever see. Whether their lessons carry over to a 64 MB cache behind a branch router is not obvious.

At this scale LRU behaves badly for two reasons. First, web objects vary in size over five orders of magnitude. One 12 MB download pushes several hundred catalog thumbnails out of a 32 MB cache. Second, many objects are requested once and never again. LRU stores every one of them, and each must drift the whole length of the recency list before it leaves.

We leave LRU eviction alone and put two gates in front of it. The *size gate* refuses any object larger than a fixed fraction of the cache. The *second gate* refuses any object on its first miss and remembers its key, so that the object is stored only if it is missed again. We call the combination GATE.

A cache behind a slow link can be asked to do three different things: answer many requests locally, keep bytes off the link, and spare the flash it is stored on. We measure all three. At our sites GATE often improves the first, always the third, and never the second.

This paper makes four contributions:

- We describe GATE, an admission rule for small caches with constant amortized time per request and a bounded amount of extra state (Section 3).

- We show by example that GATE does not have the inclusion property of LRU, so that a larger cache can hit less often, and we prove that a size gate fixed in bytes does have it (Section 3.3).

- We evaluate GATE on request logs from three small public sites against three online policies and an upper bound on what any policy could reach (Section 5).

- We turn these results into advice on when to switch GATE on and when to leave it off (Section 6).

#### 2 Related Work

*Replacement.* The study of replacement begins with paging. Belady \[1\] compared replacement algorithms for virtual storage, and Mattson et al. \[2\] identified the class of stack algorithms, those for which the contents of a smaller memory are always contained in the contents of a larger one. Belady's MIN rule evicts the page whose next request is furthest in the future, and it is optimal when all pages have the same size. LRU is a stack algorithm and first-in first-out (FIFO) is not. Belady, Nelson and Shedler \[3\] showed that under FIFO a larger memory can fault more often. Web caching departs from paging because objects differ in size. Cao and Irani \[4\] introduced GreedyDual-Size, which weighs the cost of fetching an object against its size, and Cherkasova \[5\] added request frequency to obtain GreedyDual-Size-Frequency (GDSF). These policies keep a priority queue and update it on every request.

*Scan resistance.* The 2Q algorithm of Johnson and Shasha \[6\] keeps newly seen pages in a probationary queue and promotes them on a later reference. ARC \[7\] balances recency and frequency adaptively and uses ghost lists of recently evicted keys. Our second gate borrows the idea of a ghost list but stores no object on its first miss.

*Admission.* Content-delivery networks have long declined to store objects on first request. Maggs and Sitaraman \[8\] report that a large share of objects in a production network are requested only once and describe the use of a Bloom filter to keep them off disk. TinyLFU \[9\] admits an object only if its estimated frequency exceeds that of the object it would displace. AdaptSize \[10\] admits objects with a probability that falls with their size and tunes the size parameter online with a Markov model. GATE is simpler than either. It has no frequency sketch and no model, which matters on an appliance whose proxy has to share a low-power processor with routing and filtering.

#### 3 The GATE Policy

##### 3.1 Design

GATE keeps two structures. The *cache* is an LRU list of objects with a total size of at most *C* bytes. The *ghost list* holds the keys of objects that have been missed once and not stored. It is bounded at 4,096 keys and drops its oldest key when full. With 8-byte keys and list overhead it occupies well under 200 KB.

The size gate admits an object only if its size is at most α*C*, where α is between 0 and 1. With α = 1 every object that fits is eligible. Tying the threshold to *C*, as opposed to fixing it in bytes, means that the same configuration file can be shipped to appliances with different amounts of flash. Section 3.3 shows what this convenience costs.

The second gate admits an object only if its key is in the ghost list. An object that is already cached but has changed at its origin has shown that it is in demand, so its new version skips the second gate. It must still pass the size gate.

GATE thus has two settings, α and the length of the ghost list. We tune only α.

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

Under LRU a larger cache always holds everything that a smaller one holds, provided every object fits in the smaller one. This is the inclusion property \[2\]. GATE does not have it, and each gate breaks it separately.

*The size gate.* Because the limit α*C* grows with the cache, a larger cache lets in larger objects, and these can push out small ones. Let α = 1/2 and compare caches of 2 and 4 units. Object *a* has size 1, and *X* and *Y* have size 2. On the sequence *a a X X Y Y a* the small cache refuses *X* and *Y*, keeps *a*, and hits on the last request. The large cache stores *X* and *Y*, loses *a*, and misses.

*The second gate.* Objects of equal size are enough here. Compare caches of 1 and 2 units on the sequence *a a b b a c c d d a a*. The small cache hits on the last request and the large one misses. The small cache lost *a* early, so its ghost list knows *a* by then. The large cache lost *a* later and has to miss it twice more.

It happens on real traffic too. With α fixed at 1/4, the hit ratio on our SCH trace falls from 53.6% with a 32 MB cache to 50.4% with a 128 MB cache. What does hold is the following.

*Proposition 1 (Inclusion for a fixed limit).* Take the size gate alone, with its limit fixed at *T* bytes, and let *T* ≤ *C*₁ ≤ *C*₂. On any request sequence, every request that hits in the cache of size *C*₁ also hits in the cache of size *C*₂.

*Proof.* List the contents of each cache from most to least recently used. We show by induction that the list of cache 1 is always a front part of the list of cache 2. Both lists start empty. Consider a request for object *k* of size *s*. If *k* hits in cache 1 it also hits in cache 2, since cache 2 holds the same copy, and both caches move it to the front. Otherwise cache 1 misses. Remove *k* from both lists, whether its copy is stale or, in cache 2, valid. The first list is still a front part of the second. If *s* \> *T*, neither cache holds a valid copy or stores one, and we are done. If *s* ≤ *T*, *k* goes to the front of both lists. Cache 1 then keeps the longest front part of its old list that fits in *C*₁ − *s* bytes. If cache 2 hit, it evicts nothing, and the claim holds. If it missed, it keeps the longest front part that fits in *C*₂ − *s* bytes, and since *C*₂ ≥ *C*₁ this is at least as long as what cache 1 keeps. ∎

With *T* at least as large as the largest object, this is plain LRU. The largest object in our traces is 27 MB, so inclusion holds for LRU at every size we test.

*Proposition 2 (Cost).* GATE processes a sequence of *n* requests in O(*n*) time. Lines 1 to 9 and 11 are constant-time operations on a hash table and a doubly linked list. Each execution of line 10 evicts an object that was stored once by line 11, so the loop runs at most *n* times in total.

#### 4 Method

##### 4.1 Traces

We logged all cacheable GET requests at three small public sites for fourteen days, from Monday, February 2 to Sunday, February 15, 2026. The sites belong to one organization. LIB is a library branch with public computers and patron wireless access. SCH is a school computer lab, nearly idle at weekends, in which software packages are pulled by two dozen machines at about the same time. MED is an adult-education media lab in which small groups work through the same recorded lessons, delivered as segments of one to three megabytes. Object URLs were replaced by random integers before the logs left the sites. Table 1 summarizes the traces. Objects over 1 MB hold most of the bytes on all three.

**Table 1.** The three traces. Footprint is the total size of all distinct objects. GB is 2³⁰ bytes. The last two columns give the share of requests and of requested bytes that belong to objects over 1 MB.

| **Trace** | **Site**            | **Requests** | **Distinct objects** | **GB requested** | **Footprint (GB)** | **\>1 MB, requests** | **\>1 MB, bytes** |
|-----------|---------------------|--------------|----------------------|------------------|--------------------|----------------------|-------------------|
| LIB       | Library branch      | 83,850       | 32,202               | 10.6             | 3.2                | 1.4%                 | 69.9%             |
| SCH       | School computer lab | 73,180       | 20,779               | 30.4             | 1.7                | 2.4%                 | 93.8%             |
| MED       | Adult media lab     | 76,800       | 19,602               | 44.9             | 3.0                | 28.3%                | 95.4%             |

##### 4.2 Simulator

We wrote a trace-driven simulator in Python. It replays each trace in order against an initially empty cache and records whether each request hits. As is usual in web-cache simulation, a request whose size differs from that of the cached copy is taken to mean that the object changed at its origin. It counts as a miss and the stale copy is removed. An object larger than the whole cache is passed through without being stored. Cache size means object bytes only, and the bytes resident in any cache never exceed its size. One MB is 2²⁰ bytes.

##### 4.3 Policies and Parameters

We compare GATE with LRU and FIFO, the two policies that ship with the proxies most often found on this class of appliance. We add GDSF \[5\] with unit cost. It gives each object a priority equal to a running clock plus the object's request count divided by its size, evicts the lowest priority first, and advances the clock to the priority of each object it evicts. LRU, FIFO and GDSF store every object that fits. We test caches of 32, 64, 128, 256 and 512 MB.

*Selecting α.* Every run starts with an empty cache at the beginning of day 1. Days 1 and 2 are a warm-up and selection period. For each trace and cache size we try α in {1/256, 1/64, 1/16, 1/4, 1} and pick the value with the highest hit ratio over all requests in those two days, taking the smaller α in a tie. We then fix α, keep the cache contents, and report every policy on days 3 to 14 only. That leaves 70,686 requests on LIB, 59,367 on SCH and 62,517 on MED. LRU, FIFO and GDSF have no parameters. The ghost list length of 4,096 keys was not chosen this way. We settled on it in early trials on LIB that included the test days, which may favor GATE there.

*Offline references.* We run MIN, which evicts the object whose next request is furthest in the future. With mixed sizes MIN is not optimal, because it will keep one large object that is needed soon in place of many small ones needed a little later. We therefore also compute an upper bound that does hold. To score a hit, an object must have stayed in the cache since its previous request, and this uses up its size times the number of requests in between. A cache of *C* bytes has *C* times the number of requests to spend. We price every possible hit in days 3 to 14 in this way, counting only requests in those days, and take the cheapest first until the budget is gone. No policy, online or offline, can score more hits than this.

##### 4.4 Metrics

We report three metrics, all over days 3 to 14. The *hit ratio* is the number of hits divided by the number of requests. *Backhaul traffic* is the total size of all requests that miss, stored or not, since each is fetched in full over the link. *Flash writes* are the total size of all objects stored in the cache. Differences between hit ratios are given in percentage points.

#### 5 Results

##### 5.1 Hit Ratio

Table 2 and the top row of Figure 1 give the hit ratio of each policy. GATE beats LRU in nine of the fifteen combinations: at every size on LIB, up to 128 MB on SCH, and at 32 MB on MED. The gain is largest where memory is scarcest. At 32 MB, GATE raises the hit ratio from 19.7% to 39.2% on LIB, from 28.7% to 54.4% on SCH and from 21.0% to 33.7% on MED. From 256 MB upward it is worth 3.3 points or less on LIB and nothing on SCH. On MED GATE trails LRU from 64 MB upward, by 2.9 to 6.1 points.

**Table 2.** Hit ratio (%) on days 3 to 14. α is the value selected on days 1 and 2. Diff. is GATE minus LRU in percentage points, and Days is the number of the twelve days on which GATE was ahead of LRU. MIN and the upper bound (Bound) use knowledge of the future.

| **Trace** | **Cache (MB)** | **FIFO** | **LRU** | **GDSF** | **GATE** | **α** | **Diff.** | **Days** | **MIN** | **Bound** |
|-----------|----------------|----------|---------|----------|----------|-------|-----------|----------|---------|-----------|
| LIB       | 32             | 17.9     | 19.7    | 40.5     | 39.2     | 1/64  | +19.5     | 12       | 34.6    | 56.3      |
|           | 64             | 24.6     | 27.0    | 48.2     | 44.2     | 1/16  | +17.1     | 12       | 48.1    | 60.3      |
|           | 128            | 31.4     | 34.6    | 54.6     | 45.2     | 1/16  | +10.6     | 12       | 56.1    | 62.2      |
|           | 256            | 38.4     | 42.1    | 59.0     | 45.3     | 1/16  | +3.3      | 12       | 60.7    | 62.2      |
|           | 512            | 45.3     | 49.8    | 61.5     | 50.4     | 1/16  | +0.7      | 8        | 62.2    | 62.2      |
| SCH       | 32             | 26.9     | 28.7    | 49.1     | 54.4     | 1/64  | +25.7     | 12       | 39.3    | 69.6      |
|           | 64             | 37.5     | 39.7    | 62.6     | 52.7     | 1/4   | +13.0     | 12       | 53.8    | 72.6      |
|           | 128            | 46.7     | 49.8    | 69.2     | 62.7     | 1/256 | +12.8     | 12       | 65.2    | 72.9      |
|           | 256            | 54.2     | 58.5    | 72.2     | 58.1     | 1/4   | −0.4      | 2        | 72.1    | 73.0      |
|           | 512            | 61.4     | 66.2    | 72.9     | 64.6     | 1/16  | −1.6      | 4        | 73.0    | 73.0      |
| MED       | 32             | 20.7     | 21.0    | 35.9     | 33.7     | 1/64  | +12.7     | 11       | 32.8    | 60.5      |
|           | 64             | 30.2     | 29.1    | 44.2     | 26.2     | 1/16  | −2.9      | 3        | 39.8    | 69.2      |
|           | 128            | 43.8     | 44.9    | 55.4     | 41.5     | 1/16  | −3.3      | 2        | 56.2    | 73.1      |
|           | 256            | 51.9     | 53.7    | 66.5     | 47.7     | 1/64  | −6.1      | 0        | 62.9    | 73.9      |
|           | 512            | 58.0     | 60.5    | 71.2     | 56.5     | 1/64  | −4.0      | 0        | 70.8    | 74.6      |

GDSF has a higher hit ratio than GATE in fourteen of the fifteen combinations and a higher one than LRU in all fifteen. The exception is SCH at 32 MB, where GATE leads by 5.3 points. A variant of GDSF that declines to store a new object whose own priority is too low leads GATE there as well, by 3.1 points.

(picture: Hit ratio (top) and backhaul traffic (bottom, logarithmic scale) against cache size on days 3 to 14.)

**Figure 1.** Hit ratio (top) and backhaul traffic (bottom, logarithmic scale) against cache size on days 3 to 14.

*Why a little memory goes far.* Requests and bytes sit in different objects. Objects of up to 128 KB receive 93% of the requests on LIB, 94% on SCH and 67% on MED, but account for only 17%, 4% and 3% of the bytes. A policy that keeps room for small objects, as GATE and GDSF do, can therefore answer many requests from 32 MB. What GATE does with more memory is limited by its own rules. At a strict setting too few objects pass: with α = 1/256, a 512 MB cache on LIB holds only 137 MB at the end of the fortnight and the rest stays empty. At a loose setting the limit grows with the cache, and large objects move in and take up the added memory. From 64 to 256 MB on LIB, GATE gains one point and LRU fifteen.

*Distance from the optimum.* GATE is 8 to 43 points below the upper bound. The bound is close to what can be done. An offline heuristic that evicts the object with the largest product of size and distance to its next request comes within 5 points of it in twelve combinations and within 12 in the other three. MIN itself is no ceiling. GATE beats it at 32 MB on all three traces, and GDSF beats it in ten of the fifteen combinations.

*FIFO above LRU.* On MED at 64 MB, FIFO (30.2%) is ahead of LRU (29.1%). When small groups replay the same segments at different times, LRU moves a segment to the front each time it is played and so holds it long after its last viewer has gone. FIFO lets it go sooner. FIFO gains 1,059 hits on objects over 1 MB and loses 367 on smaller ones.

##### 5.2 Choice of α and of the Ghost List

The selected α varies with the trace and the size of the cache (Table 2), and two days of traffic are a weak guide to it. Against the best α in hindsight, selection costs 14.4 points on MED at 64 MB, 9.3 on SCH at 64 MB and less than 6 elsewhere. On MED at 64 MB those two days did hold a warning: LRU scored more hits in them than GATE did with any α.

The length of the ghost list is a second setting, and it matters. With the selected α, cutting the list to 1,024 keys changes the hit ratio by between −6.8 and +1.0 points. Extending it to 16,384 keys changes it by between −1.8 and +2.8 points. Larger caches want longer lists.

##### 5.3 Backhaul Traffic

A saved request is not a saved byte. Table 3 and the bottom row of Figure 1 give the traffic that each policy sends over the link. GATE sends more than LRU in all fifteen combinations. The excess runs from 1% on MED at 64 MB to 1,056% on SCH at 128 MB, where GATE sends 23.6 GB and LRU 2.0 GB. No choice of α rescues it. Across the three traces, five sizes and five values of α, GATE's traffic is above LRU's in all 75 cases, and at the selected α the same holds for every ghost list length from 1,024 to 65,536 keys.

**Table 3.** Backhaul traffic and flash writes (GB) on days 3 to 14. Extra is GATE's traffic beyond that of LRU. For FIFO, LRU and GDSF flash writes equal backhaul traffic. Change compares GATE's flash writes with those of LRU.

|           |                | **Backhaul traffic (GB)** |         |          |          |                |               | **GATE flash writes** |            |
|-----------|----------------|---------------------------|---------|----------|----------|----------------|---------------|-----------------------|------------|
| **Trace** | **Cache (MB)** | **FIFO**                  | **LRU** | **GDSF** | **GATE** | **Extra (GB)** | **Extra (%)** | **GB**                | **Change** |
| LIB       | 32             | 5.12                      | 4.79    | 7.83     | 8.22     | +3.43          | +72%          | 0.19                  | −96%       |
|           | 64             | 4.20                      | 4.01    | 7.44     | 7.83     | +3.82          | +95%          | 0.22                  | −94%       |
|           | 128            | 3.80                      | 3.72    | 6.79     | 6.74     | +3.02          | +81%          | 0.45                  | −88%       |
|           | 256            | 3.58                      | 3.50    | 5.43     | 4.14     | +0.64          | +18%          | 1.04                  | −70%       |
|           | 512            | 3.36                      | 3.25    | 3.66     | 3.71     | +0.46          | +14%          | 0.85                  | −74%       |
| SCH       | 32             | 7.90                      | 7.20    | 17.29    | 23.68    | +16.48         | +229%         | 0.11                  | −98%       |
|           | 64             | 3.24                      | 2.60    | 13.62    | 17.37    | +14.77         | +567%         | 0.38                  | −85%       |
|           | 128            | 2.09                      | 2.04    | 9.30     | 23.59    | +21.55         | +1,056%       | 0.08                  | −96%       |
|           | 256            | 1.96                      | 1.91    | 2.91     | 2.36     | +0.45          | +24%          | 0.78                  | −59%       |
|           | 512            | 1.70                      | 1.58    | 1.60     | 1.88     | +0.30          | +19%          | 0.56                  | −65%       |
| MED       | 32             | 26.33                     | 27.19   | 32.27    | 35.47    | +8.28          | +30%          | 0.15                  | −99%       |
|           | 64             | 18.09                     | 20.18   | 28.33    | 20.48    | +0.30          | +1%           | 9.40                  | −53%       |
|           | 128            | 7.97                      | 8.25    | 19.43    | 11.06    | +2.81          | +34%          | 4.89                  | −41%       |
|           | 256            | 5.27                      | 5.15    | 9.18     | 8.73     | +3.58          | +69%          | 3.83                  | −26%       |
|           | 512            | 4.57                      | 4.48    | 5.45     | 7.12     | +2.64          | +59%          | 3.05                  | −32%       |

LIB at 64 MB shows how this happens. The size gate, at α = 1/16, refuses objects over 4 MB. Only 639 of the 70,686 requests are for such objects, but LRU answers 483 of them from the cache and GATE none. Those lost hits cost 4.17 GB. In return GATE gains 12,587 hits on smaller objects, which are worth 0.35 GB. The balance is 3.8 GB of extra traffic in twelve days, for a hit ratio that is seventeen points higher. LRU keeps 55% of the requested bytes off the link and GATE 12%.

On SCH the large objects are software packages that two dozen machines want at about the same time. LRU fetches a package once. A size gate that refuses it sends every copy over the link. From 256 MB upward the selected α refuses almost nothing at any site, but the second gate still adds 14% to 69%, because an object new to GATE is fetched once without being stored.

GDSF has the same weakness, since it favors small objects. Its traffic is also above LRU's in all fifteen combinations, though on SCH at 512 MB only by 1%. The lowest traffic of any online policy comes from LRU in twelve combinations and from FIFO in the other three, on MED at 32 to 128 MB. Memory does more for the link than policy does. Going from 32 to 128 MB under LRU cuts traffic by 22% on LIB, 72% on SCH and 70% on MED.

##### 5.4 Flash Writes

LRU, FIFO and GDSF store every miss, so their flash writes equal their backhaul traffic. GATE is the only policy here that separates the two, and this is its one consistent advantage. It writes less than LRU in all fifteen combinations, by 26% to 99% (Table 3). At 32 MB the reduction is 96% to 99%. GDSF writes more than LRU. We did not measure wear itself, which also depends on the module's controller.

##### 5.5 Which Gate Does the Work

Table 4 runs each gate alone, at the α selected for full GATE. Up to 128 MB on LIB and SCH, and at 32 MB on MED, the two gates do more together than the sum of their separate gains. On LIB at 32 MB they add 8.1 and 3.9 points alone and 19.5 together. Each removes clutter that the other lets through.

**Table 4.** Each gate alone and both together, on days 3 to 14, at the α selected for full GATE (Table 2). The second gate alone has no α.

|           |                |       | **Hit ratio (%)** |            |          | **Backhaul traffic (GB)** |            |          | **Flash writes (GB)** |            |          |
|-----------|----------------|-------|-------------------|------------|----------|---------------------------|------------|----------|-----------------------|------------|----------|
| **Trace** | **Cache (MB)** | **α** | **Size**          | **Second** | **Both** | **Size**                  | **Second** | **Both** | **Size**              | **Second** | **Both** |
| LIB       | 32             | 1/64  | 27.8              | 23.5       | 39.2     | 8.44                      | 5.26       | 8.22     | 1.86                  | 1.49       | 0.19     |
|           | 64             | 1/16  | 31.3              | 30.5       | 44.2     | 8.07                      | 4.86       | 7.83     | 2.61                  | 1.34       | 0.22     |
|           | 128            | 1/16  | 37.0              | 37.9       | 45.2     | 6.71                      | 4.56       | 6.74     | 2.88                  | 1.21       | 0.45     |
|           | 256            | 1/16  | 42.1              | 45.3       | 45.3     | 3.50                      | 4.14       | 4.14     | 3.50                  | 1.04       | 1.04     |
|           | 512            | 1/16  | 49.8              | 50.4       | 50.4     | 3.25                      | 3.71       | 3.71     | 3.25                  | 0.85       | 0.85     |
| SCH       | 32             | 1/64  | 42.0              | 30.1       | 54.4     | 23.83                     | 7.40       | 23.68    | 0.94                  | 3.17       | 0.11     |
|           | 64             | 1/4   | 45.6              | 41.2       | 52.7     | 17.23                     | 3.20       | 17.37    | 1.44                  | 1.15       | 0.38     |
|           | 128            | 1/256 | 58.8              | 50.4       | 62.7     | 23.63                     | 2.89       | 23.59    | 0.74                  | 1.04       | 0.08     |
|           | 256            | 1/4   | 58.5              | 58.1       | 58.1     | 1.91                      | 2.36       | 2.36     | 1.91                  | 0.78       | 0.78     |
|           | 512            | 1/16  | 66.2              | 64.6       | 64.6     | 1.58                      | 1.88       | 1.88     | 1.58                  | 0.56       | 0.56     |
| MED       | 32             | 1/64  | 25.0              | 18.9       | 33.7     | 35.62                     | 28.29      | 35.47    | 1.10                  | 13.10      | 0.15     |
|           | 64             | 1/16  | 29.2              | 26.2       | 26.2     | 20.17                     | 20.48      | 20.48    | 20.12                 | 9.40       | 9.40     |
|           | 128            | 1/16  | 44.9              | 41.5       | 41.5     | 8.25                      | 11.06      | 11.06    | 8.23                  | 4.89       | 4.89     |
|           | 256            | 1/64  | 53.8              | 47.7       | 47.7     | 5.15                      | 8.73       | 8.73     | 5.10                  | 3.83       | 3.83     |
|           | 512            | 1/64  | 60.6              | 56.5       | 56.5     | 4.48                      | 7.12       | 7.12     | 4.46                  | 3.05       | 3.05     |

In these small caches most of the extra traffic comes from the size gate. On LIB at 64 MB the size gate alone sends 8.1 GB over the link and the second gate alone 4.9 GB, against 4.0 GB for LRU. The second gate alone also writes 67% less to flash than LRU there. Across all fifteen combinations it cuts flash writes by 26% to 74% and adds 1% to 69% to traffic. From 256 MB upward, and on MED from 64 MB, the selected α refuses almost nothing, and GATE is the second gate alone.

##### 5.6 Variation from Day to Day

We give no binomial confidence intervals or p-values. They assume that requests are independent trials, and in a cache they are not: whether a request hits depends on the requests before it. The day-to-day variance of LRU's hit ratio is 7 to 91 times what independent requests would produce, depending on trace and size. We report the daily differences instead (Figure 2 and Table 2).

(picture: Difference in hit ratio between GATE and LRU on each of days 3 to 14, in percentage points. Within each cache size the days run from left to right.)

**Figure 2.** Difference in hit ratio between GATE and LRU on each of days 3 to 14, in percentage points. Within each cache size the days run from left to right.

Where GATE leads by more than a point, the lead is steady. It is ahead on all twelve days at every size up to 256 MB on LIB and up to 128 MB on SCH, and on eleven days on MED at 32 MB. At 512 MB on LIB the average lead of 0.7 points hides daily differences from −6.1 to +4.8. At that size the difference drifts upward through the fortnight on LIB and SCH and downward on MED, so a longer log might change those three results. GATE sends more bytes than LRU on at least eight of the twelve days in every combination.

#### 6 Advice for Operators

*If the link is the bottleneck, leave GATE off.* This holds at every cache size we tested. Run LRU, which is probably what the appliance already does. If there is money to spend, spend it on cache memory. Judge a policy by the bytes it keeps off the link, not by its hit ratio.

*If flash wear is the problem, and the link has room to spare, GATE can help.* Estimate a year of LRU writes from your own log and compare it with the write rating on the module's data sheet. If wear is a real risk, start with α = 1, which switches the size gate off. This needs no tuning. It cut flash writes by a quarter to three quarters at our sites, and in small caches it usually added much less traffic than full GATE. On MED it also cost hit ratio, by 2 to 6 points. Add the size gate only if that is not enough and no one at the site downloads large files that others will want.

*If the aim is to answer as many requests as possible locally,* GDSF is the better choice in fourteen of our fifteen combinations. It sends more over the link than LRU and writes more to flash. From 256 MB upward it raises the hit ratio by 7 to 17 points over LRU. The extra traffic there ranges from 1% to 78%.

*Sizing.* For LRU, one simulation at the largest size under consideration gives a ceiling for every smaller size, as long as every object fits in the smallest cache (Proposition 1). This does not work for GATE. Its hit ratio can fall as the cache grows, so simulate each size you might buy and do not interpolate between sizes.

*Trying it.* The simulator needs only a log of times, object identifiers and sizes. Log at least a week and include the present policy in the comparison.

#### 7 Limitations

The three sites are small, belong to one organization and were logged in the same fortnight. Sites with different users, or the same sites in exam season or summer, may behave differently. The figures in our tables should not be used as forecasts for other sites.

We expect the direction of the traffic result, though not its size, to hold elsewhere. It follows from two conditions that can be checked in any log: large objects hold most of the bytes, and they are requested again soon enough for LRU to catch them. Where both hold, a rule that refuses large objects will cost traffic. Where large objects are rarely repeated, the size gate costs little and the result could go the other way. The hit ratio results are less secure, since they already differ in sign between our sites.

Our simulator does not model object expiry, so content that changes without changing size is counted as a hit. We do not measure response time, so we cannot say what a higher hit ratio is worth to a user. We count traffic over days and not in the busiest hour. We ran GDSF but not TinyLFU or AdaptSize, which are discussed in Section 2.

#### 8 Conclusion

Small caches at the edge of small sites waste space under LRU because they store objects that are too large or that will not be asked for again. Two simple admission gates correct both faults and, in caches of up to 128 MB at two of our three sites, raise the hit ratio by 11 to 26 points. But the objects they turn away carry most of the bytes. On logs from three public sites GATE sent more traffic over the backhaul link than LRU at every site and every cache size. GDSF had a higher hit ratio in all but one combination. GATE's remaining merit is that it writes much less to flash. We do not recommend it as a default for router-class appliances. Where the link is slow, leave it off. Where the flash is wearing out and the link is not full, it is worth a trial.

#### Data Availability

The request logs are withheld. The organization that runs the sites allowed us to publish totals, averages and charts but not request-level records, even with object names replaced by random numbers. The editor and reviewers may examine the logs in confidence. The logs must be deleted by December 31, 2027. A reader who wants access before then may ask through the corresponding author, and the organization will decide. In place of the logs, the code archive released with this article contains the simulator, the scripts that produce every number and figure, a results file with the totals behind each table, including daily differences, and a generator of synthetic traces in the same format on which the code can be run. The synthetic traces do not reproduce our results.

#### References

\[1\] L. A. Belady. A study of replacement algorithms for a virtual-storage computer. *IBM Systems Journal*, 5(2):78–101, 1966.

\[2\] R. L. Mattson, J. Gecsei, D. R. Slutz and I. L. Traiger. Evaluation techniques for storage hierarchies. *IBM Systems Journal*, 9(2):78–117, 1970.

\[3\] L. A. Belady, R. A. Nelson and G. S. Shedler. An anomaly in space-time characteristics of certain programs running in a paging machine. *Communications of the ACM*, 12(6):349–353, 1969.

\[4\] P. Cao and S. Irani. Cost-aware WWW proxy caching algorithms. In *Proc. USENIX Symposium on Internet Technologies and Systems*, pages 193–206, 1997.

\[5\] L. Cherkasova. Improving WWW proxies performance with Greedy-Dual-Size-Frequency caching policy. Technical Report HPL-98-69R1, Hewlett-Packard Laboratories, 1998.

\[6\] T. Johnson and D. Shasha. 2Q: A low overhead high performance buffer management replacement algorithm. In *Proc. VLDB*, pages 439–450, 1994.

\[7\] N. Megiddo and D. S. Modha. ARC: A self-tuning, low overhead replacement cache. In *Proc. USENIX FAST*, pages 115–130, 2003.

\[8\] B. M. Maggs and R. K. Sitaraman. Algorithmic nuggets in content delivery. *ACM SIGCOMM Computer Communication Review*, 45(3):52–66, 2015.

\[9\] G. Einziger, R. Friedman and B. Manes. TinyLFU: A highly efficient cache admission policy. *ACM Transactions on Storage*, 13(4), article 35, 2017.

\[10\] D. S. Berger, R. K. Sitaraman and M. Harchol-Balter. AdaptSize: Orchestrating the hot object memory cache in a content delivery network. In *Proc. USENIX NSDI*, pages 483–498, 2017.
