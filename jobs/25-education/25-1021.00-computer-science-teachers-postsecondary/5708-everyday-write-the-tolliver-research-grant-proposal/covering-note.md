Victoria,

The full Tolliver proposal and the completed budget form are ready for you to read. The request is **$137,131**, which is what the plan costs and is under the $140,000 cap.

| | Amount | Foundation rule |
|---|---|---|
| Year 1 / Year 2 | $62,684 / $74,447 | – |
| PI pay, share of direct costs | 40.1% | 45% at most |
| Undergraduates, share of direct costs | 49.1% | 40% at least |
| Indirect costs | 12%, rounded down each year | 12% at most |

The narrative is five pages, the budget justification two, and the summary 241 words. I checked page counts in LibreOffice, so Monique should confirm them in Word.

**The pilot is weaker than its headline number.** Rerunning the top-ranked 20% of tests finds 84% of the flaky ones. But those tests take 26% of test running time, before setup is counted. The proposal says plainly that the pilot does not show we can meet the 80%-for-20% target.

**Please check these before March 26:**
1. **A possible missing citation.** I recall a 2023 paper by Parry, Kapfhammer, Hilton and McMinn in *Empirical Software Engineering*, describing a method called CANNIER. It combines prediction with reruns to cut cost on Python projects. It isn't on the reading list and I couldn't look it up offline, so it isn't cited. A testing specialist would expect to see it. If it checks out, add it to "What is known" and say how our work differs: we update after each result and decide when to stop.
2. **The CV's margins.** Its top and bottom margins are 0.9 inch and the foundation requires one inch. It still fits two pages when corrected. Please tell Monique.

**I added these details beyond the working notes:**
- Success thresholds: rater agreement (kappa) of at least 0.7, and a clear gain over the best fixed ranking.
- A tougher comparison ranking, weighted by running time.
- The two students as the labelers, at about 210 hours each in Year 1.
- Maintainer reports sent by April 30, 2028, so the 90 days end before the award does.
- The first data release leaves out anything that identifies a project, because maintainers can't be contacted until the IRB approves.
- Mentoring meetings through all ten summer weeks.

**One question for you:** should we add a live test of the scheduler on the 100 held-out projects? The plan only replays stored logs, which is weakest for tests that fail because of the order they run in. The proposal admits this. A live test would add roughly $140 at most, including indirect costs. I left it out to keep to the agreed scope, but I'd recommend it.

Files are in output/:
- Tolliver_Proposal_Alvarez_2026.docx
- Tolliver_SCCR_2026_Budget_Form_Hallidie.xlsx
