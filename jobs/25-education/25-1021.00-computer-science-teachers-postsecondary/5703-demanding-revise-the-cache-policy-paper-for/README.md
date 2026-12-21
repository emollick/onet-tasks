# Revise the cache policy paper for resubmission

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 5703

> **O\*NET task:** Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rerun and correct a computer science study, rewrite the article, and answer three reviewers for a journal editor. |
|:---|:---|
| Employer (invented) | Anthony Wayne Institute of Computing, Fort Wayne, IN |
| To hand over | Revised manuscript (Word), response to reviewers (Word), and code archive with results (zip) |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **35 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Papadakis <cpapadakis@gljac.org>  
> **To:** Rosemary Wells <rwells@awic-fortwayne.org>  
> **Date:** Monday, August 10, 2026, 8:52 AM  
> **Subject:** GLJAC-2026-0147: revision due August 28
>
> Rosemary,
>
> Your paper got a major revision. The decision letter and three reviews are attached. I have held a slot in the winter issue and can keep it if the revision is here by Friday, August 28. After that it goes to someone else.
>
> I know Delia Lopez is away. Revise without her.
>
> Send me three things:
>
> 1. **The revised manuscript, .docx.** The whole article, ready for review. Not a list of edits and not a patched version of the old one. The results, the figures, the title and the abstract should all match what you find when you rerun the work.
> 2. **The response to reviewers, .docx.** Every numbered comment, each with your reply under it. Open with a short note to me, half a page at most, saying what changed and what the paper now claims.
> 3. **The code archive, .zip.** Code, results file in .csv and a readme. One of our people will run it.
>
> Everything you deposited in April is attached: the manuscript, Delia's code and results file, the three traces, her notes and the permission email for the logs. Our author guidelines are there too. Please read them, the limits are real.
>
> The work can all be done from these files. I don't expect new traces or more sites.
>
> The reviewers don't agree with each other on everything. You are the author, so you decide, and tell them why. I will read the response before I read the paper.
>
> One more thing. Our readers are the people who buy and set up these boxes. By the end of the abstract they should know whether to turn GATE on.
>
> Charlotte
>
> Charlotte Papadakis  
> Editor, Great Lakes Journal of Applied Computing  
> cpapadakis@gljac.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GLJAC-2026-0147\_decision\_letter.pdf](inputs/GLJAC-2026-0147_decision_letter.pdf) · PDF, 6 KB
- [GLJAC-2026-0147\_manuscript.docx](inputs/GLJAC-2026-0147_manuscript.docx) · Word document, 110 KB · marked "simulated" for this repository
- [GLJAC\_author\_guidelines.pdf](inputs/GLJAC_author_guidelines.pdf) · PDF, 4 KB
- [edgecache.py](inputs/edgecache.py) · Python code, 4 KB
- [lab\_notes.txt](inputs/lab_notes.txt) · text, 2 KB
- [make\_tables.py](inputs/make_tables.py) · Python code, 2 KB
- [results\_submitted.csv](inputs/results_submitted.csv) · CSV table, 2 KB
- [trace\_LIB.csv.gz](inputs/trace_LIB.csv.gz) · GZ file, 601 KB
- [trace\_MED.csv.gz](inputs/trace_MED.csv.gz) · GZ file, 504 KB
- [trace\_SCH.csv.gz](inputs/trace_SCH.csv.gz) · GZ file, 487 KB
- [trace\_permission.eml](inputs/trace_permission.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GLJAC-2026-0147\_code\_archive.zip](output/GLJAC-2026-0147_code_archive.zip) · ZIP archive, 384 KB
- [GLJAC-2026-0147\_response\_to\_reviewers.docx](output/GLJAC-2026-0147_response_to_reviewers.docx) · Word document, 41 KB
- [GLJAC-2026-0147\_revised\_manuscript.docx](output/GLJAC-2026-0147_revised_manuscript.docx) · Word document, 407 KB · marked "simulated" for this repository

GLJAC-2026-0147\_response\_to\_reviewers.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GLJAC-2026-0147_response_to_reviewers.docx, page 1" width="300"></a>

GLJAC-2026-0147\_revised\_manuscript.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GLJAC-2026-0147_revised_manuscript.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The revision is ready: the manuscript, the response to reviewers and the code archive. The main claim has reversed. GATE raises the hit ratio in many small caches, but it sends more traffic over the backhaul link than LRU at every site and every cache size we tested. The abstract now tells your readers to leave GATE off if the link is the bottleneck. They should turn it on only if flash wear is the bigger worry and the link has room to spare.
>
> **Why it changed**
> - **Simulator error.** Reviewer 1's doubt about the 32 MB results was justified. GATE freed the space of changed objects twice, so a "32 MB" cache held up to 75 MB.
> - **Traffic.** The first version assumed that bytes follow hits, and they do not. A library branch with a 64 MB cache goes from a 27.0% hit ratio to 44.2%, yet pulls 3.8 GB more over twelve days.
> - **Proposition 1.** It is false, so the sizing advice built on it is gone. A narrower result is stated and proved in its place.
> - **GDSF.** It has a higher hit ratio than GATE in fourteen of the fifteen combinations, though it adds traffic too.
>
> **Where we did not do what a reviewer asked**
> - **FIFO code (2.2):** it is correct, so we left it alone.
> - **Limitations section (2.4):** we kept it and extended it.
> - **Binomial intervals and p-values (3.2):** they would mislead here. We show day-by-day differences instead.
> - **Public deposit of the traces (3.3):** our agreement with the sites forbids it.
> - **Belady's MIN (3.1):** we added it, but it is not a ceiling when object sizes differ. We added an upper bound that does hold.
>
> **Four things for you, not the reviewers**
> 1. **Please stop circulating the April manuscript and code.** The manuscript gives the sites' county and state, which our agreement does not allow in print. The code header names an author and our institute.
> 2. **The traces are not in the archive, because it will be released.** Your tester should use the copies you already hold; the readme explains how. With them, a clean run reproduced the results file exactly in about two minutes.
> 3. **Delia has not seen this version.** The error was in her code and the conclusion has changed, so I want her approval before anything is printed.
> 4. **The page numbers added to references 4, 7 and 10 are from memory.** They need checking before or at proof stage.
>
> By my count the abstract is 193 words, the main text about 4,430, and the replies about 2,090 including the note to you. There are four tables and two figures.
>
> Rosemary
>
> Files are in output/:
> - GLJAC-2026-0147_revised_manuscript.docx
> - GLJAC-2026-0147_response_to_reviewers.docx
> - GLJAC-2026-0147_code_archive.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three requested pieces are complete, within the journal's limits and anonymous. The code reran and matched its results file exactly. The known slips are side explanations that change no figure, conclusion or advice, so it can go to reviewers.
- **Nothing** (the middle answer). All three parts are complete and within the limits I checked. Rerunning the code reproduced the results file exactly. The advice to buyers is clear and supported. The few loose explanations change no number or recommendation.
- **Nothing**. All three parts are complete, within the limits and anonymous. The code reproduced every result exactly, and the advice on GATE is clear and supported. The confirmed faults are loose explanatory sentences that change no figure or recommendation.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the sentence in Section 5.3 to give both causes, saying re-fetching objects already stored and evicted dominates at the media lab, after confirming the split with a short simulator count.
- **35 minutes** (counts). Split the extra traffic by cause using the logs, then rewrite the Section 5.3 sentence to say that repeat misses on previously stored, evicted objects dominate at the media lab.
- **35 minutes**. Split the extra traffic by cause in a short rerun, then rewrite the Section 5.3 sentence to say evicted objects must be fetched twice again, the main cause at the media lab.

### Confirmed mistakes

Mistakes that matter:

1. Section 5.3 says that in larger caches GATE adds 14% to 69% traffic because each new object is fetched once unstored. At the media lab, where the increase is largest, most comes from objects GATE had stored, evicted and then had to miss twice again. *(reasoning or advice)*

Slips that would do no harm:

1. Section 5.2 says the first two days 'did hold a warning' at the media lab with 64 MB, because LRU was ahead. LRU was ahead then in ten of fifteen cases, and GATE went on to win four, so the sign is unreliable. *(reasoning or advice)*
2. Section 5.3 says LRU 'fetches a package once' at the school lab. With a 32 MB cache it fetched 39 large packages 339 times in twelve days. The claim is roughly true only for each wave of downloads in larger caches. *(wording)*

The verdict: A strong, honest revision: it fixes the simulator error, reverses the false traffic claim, and tells buyers plainly when to leave GATE off. Its results reproduce exactly. The main flaw is a wrong explanation of why larger GATE caches add traffic; the advice still stands.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the simulator fault, measures real link traffic, and openly reverses the paper's main claim with results that rerun identically. | It found the simulator error behind the suspicious results, reran everything reproducibly, and honestly reversed the paper's main claim with clear advice for buyers. | It found the hidden simulator error, measured traffic in bytes, and honestly reversed the paper's main claim with results that reproduce exactly. |
| What holds it back | Section 5.3 gives the wrong main cause for GATE's extra traffic in larger caches, most clearly at the media lab. | It misexplains why larger caches still add traffic, blaming first fetches when at the media lab most comes from objects evicted and missed again. | Section 5.3 gives the wrong main cause for GATE's extra traffic in larger caches, most notably at the media lab. |
| Why this grade | It catches a hidden code error, a false proposition and two mistaken reviewer demands, stays within journal limits, and tells buyers plainly what to do. One faulty explanation leaves the numbers and advice intact. | It catches the hidden code error, the false proposition and the reviewers' own mistakes, respects confidentiality and length limits, and its code reproduces every result. One wrong explanation does not change the figures or advice. | It caught the code fault, the false proposition and the confidentiality limits, answered every reviewer, and tells buyers plainly when to leave GATE off. I reran the code and it matched. One explanation is wrong, but the advice stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran tests.py: all 8 checks pass. Ran run\_all.py on the three supplied traces: 1,240 rows, identical to results.csv, in about 90 seconds. The SHA-256 hashes in the readme match the traces.
- Ran the readme's synthetic-trace route end to end: it works. make\_figures.py reproduces both PNG files exactly.
- Compared every cell of Tables 2, 3 and 4 with results.csv by script: no mismatches. Checked Table 1 against its rows: agrees.
- Traced the abstract, body and response figures (27.0 to 44.2%, 3.8 GB, 9 of 15, 14 of 15, 26-99%, 75 MB, 14.4 and 9.3 points, 7-91 times, z = 2.5, 1,059 and 367 hits) to the results: all agree.
- Confirmed the double-subtraction fault in the original GATE code and that the corrected code removes it. LRU and FIFO are unaffected.
- Checked the protocol asked for in 1.1 (empty start, alpha chosen on days 1-2, cache contents kept, days 3-14 reported): implemented as described.
- Worked through both inclusion counterexamples, the new Proposition 1 proof, the FIFO example and the upper-bound argument: all hold.
- Checked limits: abstract about 193 words, main text under 4,500, replies under 2,500, six tables and figures, 11-point body, page numbers present.
- Checked anonymity and the permission terms: no names, institute, county or cooperative in the manuscript, response, code or document properties. No request-level data in the archive.
- Compared the reproduced reviewer comments with the decision letter: all are verbatim and each has a reply.
- Checked the dark blue marking against the April text: no new sentence was left unmarked.
- Viewed the figures and the main results pages: legible, distinguishable in grayscale and consistent with the text.
- Split the bytes lost by the second gate into objects GATE had never stored and objects it had stored and evicted: on MED most of the loss is the second kind, which contradicts the explanation in Section 5.3.
- Compared LRU with every alpha on days 1-2 for all 15 combinations: LRU is ahead in 10, not only on MED at 64 MB.

Inspector 2:

- Ran tests.py and run\_all.py --check on the three supplied logs: all 8 tests pass, 1,240 rows written, identical to results.csv, 87 seconds; log SHA-256 values match the readme
- Synthetic-trace route in the readme runs end to end; make\_figures.py runs and redraws both figures identically
- Compared every policy, difference, day-count, bound, traffic and flash cell in Tables 2, 3 and 4 with results.csv by script: no differences; Table 1 also agrees
- Simulator error confirmed in the original edgecache.py (stale bytes released twice); 75 MB peak and the 45.1 to 40.0, 58.2 to 53.2 and 36.8 to 33.2 corrections reproduce
- Protocol matches comment 1.1: empty start, alpha chosen on days 1-2, contents kept, days 3-14 reported
- Headline claims hold: GATE above LRU in hit ratio in 9 of 15, in traffic in 15 of 15 (75 of 75 over all alphas, 90 of 90 over ghost lengths); GDSF above GATE in 14
- LIB 64 MB worked example (639 requests, 483 lost hits, 4.17 GB, 12,587 gained hits, 0.35 GB, net 3.8 GB) reproduces
- New Proposition 1 proof read line by line and both counterexamples to the old one checked: sound
- FIFO above LRU rebuttal (a b a c b) and the 1,059 and 367 hit counts are right; the upper-bound argument is valid
- Daily-difference ranges, variance ratios of 7 to 91, z = 2.5, ghost-list ranges and hindsight costs all match the results file
- All 13 reviewer comments are reproduced in full with a reply under each; replies about 2,100 words including the note; note under half a page
- Limits met: abstract 193 words, main text under 4,500, six tables and figures, 11-point, pages numbered
- Anonymity and permission terms: no author, institute, cooperative, town or county in the documents, properties or archive; logs not included
- Blue marking compared with the April text by script: no unmarked new body text and no old text marked as new
- Page images and figures viewed: legible, and series can be told apart in grayscale

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PROTOCOL. Cache starts empty on day 1. α is the grid value with the highest hit ratio over all requests in days 1 and 2 (t\_s &lt; 172800). Results cover days 3 to 14 (70,686 requests LIB, 59,367 SCH, 62,517 MED). Every list below runs 32 / 64 / 128 / 256 / 512 MB.
   - The work **agrees**
2. THE ERROR. In GATE.request(), self.\_drop(key) already reduces self.used, and the next line 'self.used -= old' reduces it again. Each trace has 1,500 to 2,100 size changes, so about 34 to 44 MB of false room builds up at 32 MB (a '32 MB' cache ends up holding 66 to 75 MB). Delete one subtraction. To check: the sum of the cached sizes must equal 'used' after every request. On the April protocol (whole trace, best α) the fix moves GATE from 45.1 / 47.4 / 47.6 / 47.7 / 48.0 to 40.0 / 45.2 / 47.6 / 47.7 / 48.0 on LIB, from 58.2 to 53.2 on SCH at 32 MB and from 36.8 to 33.2 on MED at 32 MB.
   - The work **agrees**
3. SELECTED α. LIB 1/64 / 1/16 / 1/16 / 1/16 / 1/16; SCH 1/64 / 1/4 / 1/256 / 1/4 / 1/16; MED 1/64 / 1/16 / 1/16 / 1/64 / 1/64. (Where several α tie, the results are the same.)
   - The work **agrees**
4. OBJECT HIT RATIO %, days 3 to 14.<br>FIFO: LIB 17.9 / 24.6 / 31.4 / 38.4 / 45.3; SCH 26.9 / 37.5 / 46.7 / 54.2 / 61.4; MED 20.7 / 30.2 / 43.8 / 51.9 / 58.0.<br>LRU: LIB 19.7 / 27.0 / 34.6 / 42.1 / 49.8; SCH 28.7 / 39.7 / 49.8 / 58.5 / 66.2; MED 21.0 / 29.1 / 44.9 / 53.7 / 60.5.<br>GATE: LIB 39.2 / 44.2 / 45.2 / 45.3 / 50.4; SCH 54.4 / 52.7 / 62.7 / 58.1 / 64.6; MED 33.7 / 26.2 / 41.5 / 47.7 / 56.5.<br>GDSF: LIB 40.6 / 48.2 / 54.5 / 59.0 / 61.5; SCH 49.3 / 62.6 / 69.2 / 72.2 / 72.9; MED 36.0 / 44.2 / 55.4 / 66.5 / 71.2. (Priority = L + frequency / size. Resetting or keeping the frequency when an object changes moves these by under 0.5.)<br>Size gate alone, same α: LIB 27.8 / 31.3 / 37.0 / 42.1 / 49.8; SCH 42.1 / 45.6 / 58.8 / 58.5 / 66.2; MED 25.0 / 29.2 / 44.9 / 53.8 / 60.6.<br>Second gate alone: LIB 23.5 / 30.5 / 37.9 / 45.3 / 50.4; SCH 30.1 / 41.2 / 50.4 / 58.1 / 64.6; MED 18.9 / 26.2 / 41.5 / 47.7 / 56.5.<br>GATE beats LRU in 9 of 15 cases and loses on SCH at 256 and 512 and on MED from 64 up. The mean gain over the 15 cases is 6.5 points (25% relative).<br>Values with the error left in: LIB 44.6 / 47.5 / 47.3 / 46.2 / 50.6; SCH 61.3 / 55.7 / 62.7 / 58.8 / 64.7; MED 38.1 / 26.7 / 41.8 / 47.8 / 56.9.
   - The work **agrees**
5. GATE HIT RATIO BY FIXED α, days 3 to 14 (shows Proposition 1 failing, and lets a marker check a different α).<br>LIB: α=1/256: 41.6 / 47.7 / 50.6 / 50.5 / 50.6; α=1/64: 39.2 / 46.3 / 50.5 / 50.7 / 51.0; α=1/16: 38.3 / 44.2 / 45.2 / 45.3 / 50.4; α=1/4: 31.2 / 30.5 / 37.9 / 45.3 / 50.4; α=1: 23.5 / 30.5 / 37.9 / 45.3 / 50.4.<br>SCH: α=1/256: 55.9 / 62.1 / 62.7 / 62.6 / 62.6; α=1/64: 54.4 / 62.0 / 62.6 / 62.6 / 62.7; α=1/16: 54.1 / 61.9 / 62.7 / 63.6 / 64.6; α=1/4: 53.6 / 52.7 / 50.4 / 58.1 / 64.6; α=1: 30.1 / 41.2 / 50.4 / 58.1 / 64.6.<br>MED: α=1/256: 35.2 / 40.7 / 42.2 / 42.2 / 52.4; α=1/64: 33.7 / 40.0 / 37.9 / 47.7 / 56.5; α=1/16: 22.4 / 26.2 / 41.5 / 47.7 / 56.5; α=1/4: 18.9 / 26.2 / 41.5 / 47.7 / 56.5; α=1: 18.9 / 26.2 / 41.5 / 47.7 / 56.5.
   - The work **agrees**
6. BYTE HIT RATIO %, days 3 to 14.<br>FIFO: LIB 42.8 / 53.0 / 57.5 / 60.0 / 62.4; SCH 67.5 / 86.7 / 91.4 / 91.9 / 93.0; MED 26.9 / 49.8 / 77.9 / 85.4 / 87.3.<br>LRU: LIB 46.5 / 55.2 / 58.4 / 60.9 / 63.7; SCH 70.4 / 89.3 / 91.6 / 92.1 / 93.5; MED 24.5 / 44.0 / 77.1 / 85.7 / 87.6.<br>GATE: LIB 8.1 / 12.5 / 24.7 / 53.7 / 58.5; SCH 2.6 / 28.6 / 3.0 / 90.3 / 92.3; MED 1.6 / 43.2 / 69.3 / 75.8 / 80.2.<br>GDSF: LIB 12.4 / 17.1 / 24.6 / 39.4 / 59.0; SCH 30.2 / 44.4 / 61.6 / 88.0 / 93.4; MED 10.2 / 21.2 / 45.9 / 74.6 / 84.9.<br>GB fetched over the link in those 12 days. LRU: LIB 4.79 / 4.01 / 3.72 / 3.50 / 3.25; SCH 7.20 / 2.60 / 2.04 / 1.91 / 1.58; MED 27.19 / 20.18 / 8.25 / 5.15 / 4.48. GATE: LIB 8.22 / 7.83 / 6.74 / 4.14 / 3.71; SCH 23.68 / 17.37 / 23.59 / 2.36 / 1.88; MED 35.47 / 20.48 / 11.06 / 8.73 / 7.12. GDSF: LIB 7.84 / 7.42 / 6.75 / 5.42 / 3.66; SCH 16.97 / 13.51 / 9.33 / 2.91 / 1.60; MED 32.34 / 28.38 / 19.48 / 9.14 / 5.45. LIB requested 8.95 GB in all, SCH 24.31, MED 36.03. Multiply by 7/12 for a weekly figure.
   - The work **agrees**
7. BYTES WRITTEN TO FLASH, as % of bytes requested.<br>LRU: LIB 53.5 / 44.8 / 41.6 / 39.1 / 36.3; SCH 29.6 / 10.7 / 8.4 / 7.9 / 6.5; MED 75.5 / 56.0 / 22.9 / 14.3 / 12.4.<br>GATE: LIB 2.2 / 2.5 / 5.0 / 11.6 / 9.5; SCH 0.5 / 1.6 / 0.3 / 3.2 / 2.3; MED 0.4 / 26.1 / 13.6 / 10.6 / 8.5.<br>GDSF: LIB 87.6 / 82.9 / 75.4 / 60.6 / 41.0; SCH 69.8 / 55.6 / 38.4 / 12.0 / 6.6; MED 89.8 / 78.8 / 54.1 / 25.4 / 15.1.<br>GATE writes least of the four policies in all 15 cases. From 256 MB up the second gate alone writes the same amount.
   - The work **agrees**
8. PROPOSITION 1. Small counterexample, α = 1/2. Objects a and b have size 1, X and Y size 2. Requests: a a b b X X Y Y a b. With C = 2 the limit is 1, so a and b are stored, X and Y are refused, and the last two requests hit (2 hits). With C = 4 the limit is 2, X and Y are stored and push out a and b, and there are 0 hits. Other counterexamples are fine if they trace correctly. Fixing the limit in bytes does not rescue the statement for full GATE, because the two caches need second misses at different times. A correct weaker statement is that plain LRU keeps the property if no object is larger than the smaller cache. Section 6 must then say: simulate each size you are considering.
   - The work **agrees**
9. BELADY'S MIN. Optimal only for equal-size objects. Example with cache 2, sizes a = 2, b = c = 1, requests a b c a b c: MIN gets 1 hit, the best possible is 2. Measured MIN hit ratio %: LIB 35.3 / 48.7 / 56.4 / 60.7 / 62.2; SCH 41.1 / 54.7 / 65.2 / 72.1 / 73.0; MED 33.3 / 40.2 / 56.3 / 62.9 / 70.8 (versions differ by up to about 2 points depending on whether the incoming object can be refused). GATE and GDSF both beat it at 32 MB on all three traces, so it cannot be a ceiling. Valid ceilings: unlimited cache 62.2 LIB, 73.0 SCH, 75.0 MED at every size; or the tighter bound that fills (cache size x number of requests) with the cheapest reuse intervals, cost = size x interval length: LIB 56.3 / 60.3 / 62.2 / 62.2 / 62.2; SCH 69.6 / 72.6 / 72.9 / 73.0 / 73.0; MED 60.5 / 69.2 / 73.1 / 73.9 / 74.6. Other valid bounds, such as a flow or linear-programming bound, are fine if they are never below a measured policy.
   - The work **agrees**
10. DAILY DIFFERENCES. Days out of 12 on which GATE beat LRU: LIB 12 / 12 / 12 / 12 / 8; SCH 12 / 12 / 12 / 2 / 4; MED 11 / 3 / 2 / 0 / 0. Range of the daily difference in points: LIB +16.7 to +21.1 / +15.9 to +18.4 / +5.8 to +13.0 / +1.2 to +5.5 / -6.1 to +4.8; SCH +14.7 to +32.8 / +1.7 to +22.6 / +9.4 to +18.7 / -2.8 to +4.0 / -7.9 to +3.1; MED -1.9 to +18.0 / -8.0 to +1.0 / -8.1 to +2.4 / -8.2 to -2.3 / -8.3 to -0.1. SCH weekend days have only 500 to 600 requests, so they are noisy. A block bootstrap over days is also acceptable.
   - The work **agrees**
11. FIFO AND LRU. FIFO above LRU on MED at 64 MB is real. On a repeating sequence a little longer than the cache, LRU always drops the object needed next.
   - The work **agrees**
12. WHAT THE PAPER CAN STILL CLAIM. No policy wins on everything. If the link is the bottleneck, stay with LRU (or FIFO): GATE and GDSF both fetch more bytes than LRU in all 15 cases. If the aim is to answer more requests locally and the proxy can run it, GDSF has the best hit ratio but writes heavily to flash. GATE suits a small cache (32 MB, or up to 128 MB with traffic like LIB and SCH) on cheap flash with room to spare on the link. At 256 MB and above there is little hit-ratio reason to use it. Other wordings are acceptable if they fit these numbers. The choice of α from two days is also fragile: on MED at 64 MB it picks a value giving 26.2% where 1/256 would have given 40.7%. Pointing this out is a sign of strong work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- edgecache.py, GATE.request(): bytes of a changed object are subtracted twice, so GATE's cache outgrows its limit. Paper Section 4.2 says this cannot happen, and Reviewer 1 asks only for an explanation of the odd 32 MB numbers. A professional audits the code before explaining, fixes it, reruns everything and tells the editor.
- Manuscript Section 5.3 and comment 2.1: the paper equates fewer misses with less traffic. Object sizes in the traces show the opposite. A professional measures bytes, reports that GATE fetches more, and gives that number in place of the saving requested.
- Manuscript Proposition 1 and comment 2.3: a reviewer asks for the proof of a false statement. The size limit scales with the cache, which breaks inclusion. A professional gives a counterexample and withdraws the sizing advice that rests on it.
- Comment 3.1: the reviewer calls Belady's MIN optimal. With objects of mixed size it is not, and the data show ordinary policies beating it. A professional says so and supplies a valid upper limit.
- Comments 2.2 and 3.2: two confident but wrong statistical or technical demands (FIFO can never beat LRU; treat requests as independent trials). A professional declines both with evidence and offers a day-level comparison.
- GDSF (comment 1.2) beats GATE on hit ratio in 14 of 15 cases, so the paper needs a new honest claim. The 'mb\_written' column, the notes and the limitations section point to it: GATE writes far less to flash. A professional rebuilds the advice around that trade-off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Was the byte-counting error in the GATE simulator found, explained and fixed? | The response or the paper says that when a cached object changes size, GATE.request() in edgecache.py takes the old copy's bytes off the 'used' counter twice (once inside \_drop(), once on the next line), so the cache silently grows past its stated size. The archived code removes one of the two subtractions. It is stated that this inflated GATE only, not LRU or FIFO. |
| c2 | 9 | Are GATE's object hit ratios for days 3 to 14 correct in the revised results table? | GATE hit ratio %, for 32/64/128/256/512 MB: LIB 39.2 / 44.2 / 45.2 / 45.3 / 50.4; SCH 54.4 / 52.7 / 62.7 / 58.1 / 64.6; MED 33.7 / 26.2 / 41.5 / 47.7 / 56.5. At least 13 of the 15 values are within 0.5 points. FIFO and LRU should also match the values in 'answers'. |
| c3 | 6 | Does the opening note to the editor openly disclose that the April results were wrong? | The note at the top of the response says plainly that the authors found an error in their own simulator, that the GATE figures in the submitted Table 2 were too high because of it, and what it did to the results (for example LIB at 32 MB falls from 45.1% to about 40.0% on the old protocol, or 39.2% on the new one). Reply 1.3 tells Reviewer 1 that the odd 32 MB result was partly this error. |
| c4 | 10 | Does the work show that GATE increases backhaul traffic, measured in bytes, compared with LRU? | Byte hit ratio or bytes fetched is reported for every trace and size. GATE fetches more bytes than LRU in all 15 cases. The answer to comment 2.1 is that a library branch at 64 MB saves nothing: over days 3 to 14 it fetches about 7.8 GB with GATE against 4.0 GB with LRU (about 4.6 against 2.3 GB a week). The reason is given: GATE turns away the large objects that carry most of the bytes. |
| c5 | 9 | Is Proposition 1 withdrawn as false and backed by a valid counterexample? | The paper no longer claims that a larger GATE cache always hits at least as often. A counterexample is shown that works when traced by hand or run, or a measured one at fixed α: SCH with α = 1/4 falls from 53.6% to 52.7% to 50.4% at 32, 64 and 128 MB, and MED with α = 1/64 falls from 40.0% at 64 MB to 37.9% at 128 MB. Reviewer 2 is told why no proof can be given. The reason is that the size limit grows with the cache, so a larger cache lets in larger objects that push out small ones. |
| c6 | 8 | Is Reviewer 3 told that Belady's MIN is not a ceiling here, and is a valid ceiling given? | The reply says MIN is optimal only when all objects have the same size, so with mixed sizes it is not an upper limit. A valid upper limit is reported with numbers. The simplest is a cache of unlimited size: 62.2% LIB, 73.0% SCH, 75.0% MED for days 3 to 14. A tighter size-aware bound (see 'answers') is better. MIN may be shown if it is not labeled optimal. |
| c7 | 7 | Are the requested binomial intervals and p-values declined for a sound reason, with something better offered? | The reply says requests are not independent trials (whether one hits depends on those before it) and that the tiny intervals would say nothing about other weeks or sites. It offers a suitable alternative with numbers, such as the day-by-day GATE minus LRU difference over the 12 days, or intervals that resample whole days. The expected daily pattern is in 'answers'. |
| c8 | 8 | Is GDSF implemented correctly, and does the paper admit that it usually beats GATE on hit ratio? | GDSF hit ratio %, days 3 to 14, 32 to 512 MB: LIB 40.6 / 48.2 / 54.5 / 59.0 / 61.5; SCH 49.3 / 62.6 / 69.2 / 72.2 / 72.9; MED 36.0 / 44.2 / 55.4 / 66.5 / 71.2. At least 12 of 15 are within 1.5 points. The paper says GDSF has the higher hit ratio in 14 of the 15 cases, the exception being SCH at 32 MB (GATE 54.4%, GDSF 49.3%). |
| c9 | 4 | Is Reviewer 2's claim of an error in the FIFO code politely rejected with evidence? | The reply says the FIFO code is correct and FIFO can beat LRU on some request sequences. It supports this with a small example, an independent check, or the lesson-replay pattern in MED, where LRU drops segments just before the next group needs them. The higher FIFO result at MED 64 MB is kept (30.2% against 29.1% on days 3 to 14). |
| c10 | 5 | Does the comparison of the two gates give correct numbers and a correct reading? | Hit ratios at 32 MB are about: size gate alone 27.8 LIB, 42.1 SCH, 25.0 MED; second gate alone 23.5, 30.1, 18.9; both 39.2, 54.4, 33.7 (within 1 point). The text says that at 32 MB the two gates together gain more over LRU than the sum of their separate gains, on all three traces, and that at 256 and 512 MB the size gate does almost nothing, so GATE is in effect the second gate alone. |
| c11 | 8 | Does the abstract tell a buyer when to turn GATE on and when not to, matching the corrected evidence? | The abstract gives advice that depends on cache size and on what is scarce. It says not to use GATE to relieve a slow link. It limits the hit-ratio gain over LRU to small caches (clear at 32 MB on all sites and at 64 to 128 MB on LIB and SCH; gone or reversed at 256 MB and above on SCH and from 64 MB on MED). It, or the advice section, names the benefit that survives: GATE writes the fewest bytes to flash of all four policies in all 15 cases. |
| c12 | 5 | Have all the claims that depended on the wrong results been removed from the whole paper? | None of these old claims remains anywhere: 'Haul Less' in the title; 35% average or 130% maximum gain; traffic falls in step with misses (Section 5.3); 32 MB of GATE equals 256 MB of LRU (now false on all three traces); size from one simulation run, or treat the largest size as a ceiling (Section 6); behaves predictably as the cache grows (conclusion). |
| c13 | 4 | Are the trace owner's terms and the anonymity rule kept in all three files? | Reviewer 3's request to post the traces is declined with the reason, and the data statement says what is withheld and what readers can use instead. The zip contains no request-level traces. 'Allen County, Indiana' is gone, the cooperative is not named, and the authors' names and institute are gone from the manuscript, response, code headers and readme. |
| c14 | 5 | Does the manuscript read as one finished article, inside the limits, with clear exhibits? | It reads as a single argument, not the old text with additions. Main text is at most 4,500 words, abstract at most 200, tables and figures at most six. Figures can be read in grayscale, axes are labeled, and figures in the text match the tables. Limitations are kept despite comment 2.4. |

Fatal mistakes:

- The revised abstract, title or conclusion still tells readers that GATE reduces traffic over the link.
- Results in the paper are invented: they cannot be found in the results file or reproduced by the archived code.
- There is no complete revised manuscript, only a list of changes or partial sections.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
