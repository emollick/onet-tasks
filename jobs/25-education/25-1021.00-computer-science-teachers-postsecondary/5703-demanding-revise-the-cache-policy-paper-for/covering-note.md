Charlotte,

The revision is ready: the manuscript, the response to reviewers and the code archive. The main claim has reversed. GATE raises the hit ratio in many small caches, but it sends more traffic over the backhaul link than LRU at every site and every cache size we tested. The abstract now tells your readers to leave GATE off if the link is the bottleneck. They should turn it on only if flash wear is the bigger worry and the link has room to spare.

**Why it changed**
- **Simulator error.** Reviewer 1's doubt about the 32 MB results was justified. GATE freed the space of changed objects twice, so a "32 MB" cache held up to 75 MB.
- **Traffic.** The first version assumed that bytes follow hits, and they do not. A library branch with a 64 MB cache goes from a 27.0% hit ratio to 44.2%, yet pulls 3.8 GB more over twelve days.
- **Proposition 1.** It is false, so the sizing advice built on it is gone. A narrower result is stated and proved in its place.
- **GDSF.** It has a higher hit ratio than GATE in fourteen of the fifteen combinations, though it adds traffic too.

**Where we did not do what a reviewer asked**
- **FIFO code (2.2):** it is correct, so we left it alone.
- **Limitations section (2.4):** we kept it and extended it.
- **Binomial intervals and p-values (3.2):** they would mislead here. We show day-by-day differences instead.
- **Public deposit of the traces (3.3):** our agreement with the sites forbids it.
- **Belady's MIN (3.1):** we added it, but it is not a ceiling when object sizes differ. We added an upper bound that does hold.

**Four things for you, not the reviewers**
1. **Please stop circulating the April manuscript and code.** The manuscript gives the sites' county and state, which our agreement does not allow in print. The code header names an author and our institute.
2. **The traces are not in the archive, because it will be released.** Your tester should use the copies you already hold; the readme explains how. With them, a clean run reproduced the results file exactly in about two minutes.
3. **Delia has not seen this version.** The error was in her code and the conclusion has changed, so I want her approval before anything is printed.
4. **The page numbers added to references 4, 7 and 10 are from memory.** They need checking before or at proof stage.

By my count the abstract is 193 words, the main text about 4,430, and the replies about 2,090 including the note to you. There are four tables and two figures.

Rosemary

Files are in output/:
- GLJAC-2026-0147_revised_manuscript.docx
- GLJAC-2026-0147_response_to_reviewers.docx
- GLJAC-2026-0147_code_archive.zip
