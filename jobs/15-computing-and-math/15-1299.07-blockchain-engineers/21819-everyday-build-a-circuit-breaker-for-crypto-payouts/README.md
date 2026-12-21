# Build a circuit breaker for crypto payouts

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21819

> **O\*NET task:** Implement catastrophic failure handlers to identify security breaches and prevent serious damage.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a program that spots a breach of a payment vault and stops payouts, connect it to the payout software, test it and replay November's activity through it. |
|:---|:---|
| Employer (invented) | Tideflat Payments, Bellingham, WA |
| To hand over | Zip of Python code: breaker, updated payout worker and settings, offline tests, and a November replay CSV |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **2 hours 15 minutes**, so 91.3% of a person's time is saved (three judges: 2 hours, 2 hours 15 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TP-214: Circuit breaker for the payout service**  
> Opened by: Glenda Little, Fri Dec 11, 2026  
> Assigned to: Carlos Nichols  
> Priority: High. Due: Fri Dec 18
>
> Hi Carlos!
>
> This is the one we keep talking about since Alan emptied the test vault with the operator key. Coastal crab could open as early as Dec 31 and I don't want to go into that with nothing standing between a stolen key and the buyers' money.
>
> So: please build the breaker and wire it into the payout worker. What it watches for, the limits, and what happens when it trips are all in breaker_rules.docx, which we all signed off on, so just build that. Oh, and the contract stays as it is. It's audited and I'm not paying for that twice this year.
>
> What I need back, in one zip:
>
> - **breaker.py**, with commands to watch, show status, reset, and play back an old log, plus the changed **payout_worker.py** and **settings.toml** (and vaultlib.py if you had to touch it)
> - **Tests** that run without a network. Please put all six of Alan's drill recordings through it, and a pause that fails the first couple of times. The FakeVault in vaultlib.py is for this.
> - **november_replay.csv**: play November through the breaker and list everything it would have done, one line each. Time (ours, not UTC), which rule, what set it off, and how many payouts and dollars got stopped or parked. When it trips, pretend we reset it at 8 the next morning and keep going.
>
> If November trips it on an honest busy day, leave the limits alone and just tell me in your reply here, with how close the other days came. We'll decide together before the opener.
>
> The database copy is November only. Alan's drill file has its own approvals in it.
>
> Thank you!! Also there is leftover pie in the office fridge, please save me from it.
>
> Glenda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LandingVault.sol](inputs/LandingVault.sol) · SOL file, 4 KB
- [breaker\_rules.docx](inputs/breaker_rules.docx) · Word document, 38 KB
- [drill\_2026-12-02.json](inputs/drill_2026-12-02.json) · JSON data, 48 KB
- [feed\_2026-11.jsonl](inputs/feed_2026-11.jsonl) · JSON data, 552 KB
- [payout\_worker.py](inputs/payout_worker.py) · Python code, 3 KB
- [payouts\_2026-11.db](inputs/payouts_2026-11.db) · SQLite database, 120 KB
- [settings.toml](inputs/settings.toml) · TOML file, 1 KB
- [vaultlib.py](inputs/vaultlib.py) · Python code, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-214.zip](output/TP-214.zip) · ZIP archive, 41 KB

Covering note. The graders had it too.

> Glenda, the breaker is built and wired into the payout worker, and everything is in `TP-214.zip`. **An honest busy day did trip it in November.** I left the limits alone.
>
> All 58 tests pass. They cover Alan's six drill recordings and a pause that fails twice. In the stolen-key drill it trips on the \$1 test payout, before the other \$206,292.05 could leave.
>
> It has not run against the real node, the text gateway or the real keys, because I had no network. Before it goes live, Alan should run it on his fork and do one real pause. The guardian wallet also needs some ETH for gas.
>
> **November**  
> **Mon Nov 23, 1:33 PM (rule 4):** Margaret's approvals went out back to back, and the \$14,240.12 payout to F/V Ada Marie would have made \$157,298.35 in 60 minutes. The trip would have stopped 7 payouts, \$65,730.57, until 8:00 the next morning. All of them matched approvals. With no breaker, that hour really reached \$174,248.60.
>
> How close the other days came:
>
> | Limit | Closest | Next |
> |---|---|---|
> | \$150,000 in 60 minutes | Nov 10: \$107,313 (72%) | Nov 9: \$66,937 (45%), the rest 39% or less |
> | \$400,000 in 24 hours | Nov 24: \$256,070 (64%) | Nov 23: \$215,928 (54%) |
>
> The other six lines in the CSV:
> - **Nov 4:** a trip for our own operator key change. Nothing was stopped.
> - **Nov 12:** a 24-minute hold while the node was down. Nothing was stopped.
> - **Nov 6, 10, 13 and 17:** four payouts to new addresses were parked, \$39,086.73 in all.
>
> **Before you start it**
> - **The first start needs a reset with two names.** Otherwise, deleting a file would clear a trip.
> - **Check the old worker's log for "timed out".** The old worker left those payouts marked approved, so the new one would send them again.
> - **I had to change `vaultlib.py`.** Some failed sends were reported as "nothing went out" when they might have, which could pay a boat twice. The watcher also now catches up on blocks it missed while it was off.
> - **I added one text that isn't in the rules.** If the breaker itself is down for 30 minutes, the worker texts the on-call list.
>
> **Questions for the five of you**
> 1. What should the 60-minute limit be for the opener? Anything under about \$175,000 would have tripped on Nov 23. After each reset, only another \$150,000 can go out before it trips again, so a big batch could need several resets in one day. An estimate of the busiest opener hour would settle it.
> 2. Who should hear about a payout that timed out? It now waits for a person, as agreed, but the rules don't include a text for it. For now it only shows in `breaker.py status`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 15 minutes | 4 | 2 |
| Without it | 2 hours 10 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The breaker handles all six drills and November properly, and its tests pass. But losing one file leaves the vault unguarded against a stolen key, one kind of outage goes unreported, and Glenda's requested explanation is missing.
  - Make the watcher keep guarding the vault, or pause and text people at once, when its saved state file is missing or damaged, and test that. (60 minutes)
  - When only the payout program loses its connection, record a hold, show it in status, text people after 30 minutes, and wait five good minutes before restarting. (45 minutes)
  - Write Glenda the reply she asked for: November 23 was an honest busy day that tripped the limit, and how close the other days came. (15 minutes)
- **2 hours 10 minutes** (counts). The breaker handles all the practice attacks and the November replay is there. But losing one file silently switches off the guard, a likely connection failure goes unreported, and Glenda lacks the answer she needs to decide limits.
  - Make the watcher keep guarding the vault, or at least text people at once, when its saved state file is missing or damaged, and test that. (60 minutes)
  - Write Glenda the reply she asked for: November 23 was an honest busy day that tripped the breaker, and how close the other days came to the limits. (20 minutes)
  - When only the payout program loses its connection, record a hold, show it in status, text people after 30 minutes, and wait five good minutes before restarting. (50 minutes)
- **2 hours 20 minutes**. The breaker handles all six drills and November correctly, and its tests pass. But a damaged file leaves the vault unguarded, one kind of outage goes unreported, and Glenda lacks the answer she needs to decide on limits.
  - Make the watcher keep guarding the vault, or pause it and text people at once, when its saved record is missing or damaged, and test that. (60 minutes)
  - When only the payout program loses its connection, record a hold, show it in status, text people after 30 minutes, and wait five good minutes before restarting. (60 minutes)
  - Write Glenda's reply: November 23 was an honest busy day that tripped the hourly limit, and how close the other days came, with the next at 72%. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The reply Glenda asked for is missing. Nothing tells her that the November 23 trip was an honest busy day, or that the next closest day reached \$107,312.85, 72% of the hourly limit. She needs this to decide on limits. *(missing)*
2. If the breaker's state file is missing or damaged, the watcher stops watching. A thief with the stolen key could empty the vault with no pause, and the first text comes only after 30 minutes. It should keep guarding or alert at once. *(does not work)*
3. If only the payout program's own network connection fails, no hold is recorded, nobody is texted and status still says "Payouts can go". Payouts restart on the first good check, not after the agreed five good minutes. *(does not work)*
4. A payout that never went through still counts toward the spending limits after it is cancelled. Re-entering it under a new number, as the status screen advises, counts it twice and can shut everything down on an honest day. *(does not work)*

Slips that would do no harm:

1. Reset trusts a single balance reading, even when it lags behind a deposit just seen. In that rare case the breaker trips again within two checks and pauses the vault, so the whole reset must be repeated. *(does not work)*
2. After the seventh attempt to pause the vault, the fee rises by less than the 10% the code itself says is needed to replace a stuck transaction. Some later attempts could be refused, causing a short delay. *(does not work)*

The verdict: The breaker follows the agreed rules closely, handles all six drills, passes its tests and gives a correct November list. But the requested reply about the honest busy day is missing, and some failures leave the vault unwatched or payouts stalled without prompt warning.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The breaker follows the agreed rules, catches all six drill attacks, passes its 58 offline tests, and its November replay reproduces exactly. | The breaker follows the agreed rules closely, handles all six drills correctly, and its November file reproduces exactly from the code. | The breaker follows the agreed rules closely, saves trips before pausing, never resends a broadcast payout, and passes 58 offline tests including all six drills. |
| What holds it back | Glenda gets no reply about the November 23 trip, and the watcher stops guarding the vault if its state file is damaged. | No reply tells Glenda about the honest November 23 trip, and the watcher stops guarding if its state file is lost. | Glenda's requested reply on the honest November 23 trip and the near misses is missing, and the watcher stops guarding if its state file is lost. |
| Why this grade | The safety program works, is well tested and handles most hard cases carefully. The missing note on the busy day is quick to supply, but a few failure cases need fixing before opening day. | The program works, its tests pass and the November results are right. But the explanation Glenda asked for is missing, and a few failure cases leave the vault unguarded or staff uninformed, needing fixes before opening. | The program is solid, well tested and mostly does what was agreed. But the explanation Glenda asked for, to decide on limits, is missing, and a few failure cases need fixing before real money depends on it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The breaker works, catches all six drills, and the November playback is sound. But in a few situations a real theft alarm could go untexted, unchecked or unpaused, which matters for something guarding buyers' money.
  - Make every later alarm, such as a changed owner key, text the on-call list immediately even when the vault is already paused, and add a test. (30 minutes)
  - After a payout times out, stop the next payout from reusing its transaction number, so one cannot knock out or block the other. (35 minutes)
  - When the breaker's saved records are lost or damaged, make the reset check recent payouts against approvals before accepting them and letting payments resume. (40 minutes)
  - When catching up after an outage, ask the vault whether it is paused now instead of trusting an old pause record. (15 minutes)
- **2 hours 15 minutes** (counts). The breaker is well built, its tests pass and the November replay is usable. But in some emergencies it fails to pause or warn anyone, and a timed-out payment can be knocked out. Those gaps need closing before real money relies on it.
  - After a payout times out, stop the next payout reusing its transaction number; wait until the first is settled or use the next number, and test it. (45 minutes)
  - Text the on-call list for every new alarm raised while the vault is already paused, such as a changed owner key, and test it. (30 minutes)
  - When catching up after an outage, ask the vault whether it is paused now instead of trusting an old pause record, and add a test. (20 minutes)
  - When the breaker's saved file is missing or damaged, make the reset check recent payouts against approvals before accepting them and letting payments resume. (40 minutes)
- **2 hours 20 minutes**. The breaker follows the agreed rules, passes all drills and reports November properly. But in some situations it fails to pause the vault, stays silent on new alarms or accepts an unapproved payout, which matters when guarding buyers' money.
  - Make the watcher ask the vault whether it is paused now, instead of trusting an old pause record, so it really pauses and its texts are true. (25 minutes)
  - Text the on-call list when a new alarm, such as a changed owner key or missing money, comes in while the vault is already paused. (35 minutes)
  - When the breaker's saved file is lost or damaged, have the reset check payouts made since the last check before accepting them and restarting. (45 minutes)
  - After a payout times out, make the worker wait or use the next transaction number, so the following payout cannot knock it out and leave a boat unpaid. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After a payout times out, the worker waits only until the next pass, about 15 seconds, then sends another with the same transaction number. The second can be refused repeatedly or knock out the first, leaving a boat unpaid. It should wait or use the next number. *(does not work)*
2. Once the breaker has tripped and paused the vault, later alarms such as a changed owner key or missing money text nobody. The reset then clears them and lists them only afterwards. The rules say every trip texts the on-call list right away. *(does not work)*
3. If the worker's state file is missing or damaged, the reset marks every event since the watcher's last check as seen without testing it. An unapproved \$50,000 payout was accepted this way and payouts resumed. Those events should be checked first. *(does not work)*
4. When catching up after an outage, the watcher treats an old "paused" event as proof the vault is paused, even if it was reopened since. It never pauses the vault, yet texts people that it did. It should ask the vault. *(does not work)*

Slips that would do no harm:

1. The live reset can take a balance reading that lags behind a deposit or payout. Two polls later the breaker sees a false mismatch and pauses the vault again. The playback code corrects for this rare case, but the real reset does not. *(does not work)*
2. A hold can end without five minutes of good polls in a row. If the watcher stops after one good poll, the time it was off counts as good, so the next good poll lifts the hold. *(does not work)*

The verdict: The November replay, the six drills and the report to Glenda are accurate, and the main stops work. But timeouts, later alarms, damaged-file resets and catching up after an outage have gaps that could leave boats unpaid or theft unnoticed; fix these before going live.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It delivers a working breaker with every drill tested, a reproducible November replay, and a plain reply that flags the honest busy day. | It builds every agreed rule, catches all six drills, and reports the honest November 23 trip with exact, reproducible figures. | It delivers the whole breaker, with all six drills tested and a clear, honest November report showing the busy-day trip and the near misses. |
| What holds it back | Rare failure paths are unsafe: alarms after a trip text nobody, and resetting with damaged state accepts unchecked payouts. | Rare failure paths are unsafe: later alarms during a pause text nobody, and a reset after lost state accepts unchecked payouts. | After outages, damaged state files or a second alarm, it can skip a pause, miss a bad payout or text nobody. |
| Why this grade | Everything requested is there and runs: all 58 tests pass and the November list reproduces exactly. The remaining faults are real safety gaps, but they need unusual conditions and can be fixed before the opener. | Everything requested is there, the tests pass and the November list reproduces exactly. The reply is frank and useful. A few gaps in recovery and repeat alarms need fixing before launch, but the core protection works. | Everything requested is there, all 58 tests pass, and the stolen-key drill stops at the first dollar. The remaining faults are serious but need unusual recovery situations, and should be fixed before launch. |

<details>
<summary>1 report that did not hold when checked</summary>

- The table gives Nov 24 as the closest day at \$256,070 (64%), without saying this is how payouts really went out with no breaker. It does not fit the replay reported just above it, where the Nov 23 trip stops 7 payouts and the 8:00 reset zeroes the counters. In that replay Nov 24 peaks far lower and the closest day is a different one.
  - Dropped: \$256,069.55 is the correct peak of actual November payouts, which is what Glenda needs to judge limits. A simulated figure would understate demand.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed November independently from the feed and the database. 253 payouts, no unapproved or duplicate refs, and the same 7 events as november\_replay.csv: operator change, 4 parks, 1 hold, 1 rule 4 trip. Times, counts and dollars match.
- Recomputed the 60-minute and 24-hour peaks for every day. The message's figures are right: \$174,248.60, \$107,313, \$66,937, \$256,070, \$215,928, and 39% or less for the rest.
- Nov 23 trip: \$143,058.23 already out plus \$14,240.12 makes \$157,298.35. 7 payouts worth \$65,730.57 were stopped before 8:00 the next morning. Correct.
- Re-ran the replay command. The CSV it wrote is identical to the one delivered.
- Ran the test suite: 58 passed with no network. All six drills and the pause that fails twice are covered, and the drill file is identical to the input.
- Drill playback: rules 1, 2, 3, 5, 7 and 1 fire as expected for A to F. The \$206,292.05 in drill A is right.
- Settings match the rules document: limits, hours, minutes and reset names.
- Extra probe, watcher catching up on a bad payout followed by a manual pause and unpause: the vault stays open and the text says it is paused. Failed.
- Extra probe, reset with worker.json missing and an unexamined bad payout on chain: the payout is accepted silently. Failed.
- Extra probe, real web3 with a simulated mempool, the pass after a timed-out payout: the next payout reuses the nonce and replaces the first. Failed.

Inspector 2:

- Ran the 58 tests from the zip: all pass with both pytest and unittest, and no network is needed.
- Re-ran the November replay: the output is identical to november\_replay.csv (7 lines).
- Recomputed November independently from the feed and database: 253 payouts, each ref used once, all matching approvals. The four new-address payouts, the Nov 4 operator change and the Nov 12 outage all check out, and every balance mismatch lasts one poll only.
- Rule 4 on Nov 23: \$157,298.35 at LP-26-11945, 7 payouts stopped for \$65,730.57, true hour \$174,248.60. All correct.
- Alan's six drills through replay and through the watcher and worker: the right rule trips each time. In drill A, \$206,292.05 was still to leave after the \$1 test, as stated.
- A pause that fails twice is retried with a higher fee each poll until it goes through. Correct.
- Compared settings.toml with breaker\_rules.docx: limits, times and reset names match.
- Extra case, a new serious event while the vault is already paused for an earlier trip: nobody is texted. Fault.
- Extra case, watcher catching up on a bad payout followed by Paused and Unpaused: it never pauses the open vault and texts that it did. Fault.
- Extra case, watcher restarted during a hold: the hold ends after two good polls, not five minutes of them. Fault.
- Extra case, reset taken on a poll where the balance is one poll behind: causes a false rule 5 trip afterwards. Fault.
- Compared the message's 'how close' table with the breaker's own counters in the replay: the 24-hour row differs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. November trips exactly twice. First: Wed Nov 4, 19:41:17 Pacific, rule 3 (OperatorChanged, the planned operator key rotation noted in payout\_worker.py). Reset 8:00 Nov 5; 0 payouts, \$0 stopped.
   - The work **agrees**
2. Second trip: Mon Nov 23, 13:33:29 Pacific, rule 4 hourly limit. LP-26-11945 (\$14,240.12) would take the rolling 60 minutes from \$143,058.23 to \$157,298.35, over \$150,000. Counting that payout, 7 payouts worth \$65,730.57 are stopped before the 8:00 reset on Nov 24. Every one matches an approved request, so it is an honest busy day and should be reported to Glenda with the limit left unchanged.
   - The work **agrees**
3. November has one hold, rule 7: Thu Nov 12, polls fail from 09:41 to 10:02; hold starts about 09:44 (3 minutes after the last good poll) and ends about 10:07:30 (5 minutes of good polls). No payout falls inside it. The short one- to six-poll failures on Nov 2, 9, 18, 24 and 28 do not cause a hold, and neither do gaps in the thinned log.
   - The work **agrees**
4. Four payouts are parked under rule 6, total \$39,086.73: LP-26-11708 \$3,041.50 (until Sat Nov 7 09:12), LP-26-11758 \$26,386.78 (until Wed Nov 11 09:31), LP-26-11801 \$6,987.25 (until Sat Nov 14 11:40), LP-26-11832 \$2,671.20 (until Wed Nov 18 10:48:50).
   - The work **agrees**
5. No rule 1, 2 or 5 trips in November. Repeated events from overlapping polls must be de-duplicated on (tx, log index), and the four single-poll balance mismatches (Nov 5, 16, 20, 24) clear on the next poll. Addresses need case-insensitive comparison and cents need converting to 6-decimal units.
   - The work **agrees**
6. How close: without a limit Nov 23 would peak at \$174,248.60 in 60 minutes; the next highest day is Nov 10 at \$107,313 (13:39), whether or not parked payouts are counted. The highest rolling 24 hours is \$256,069.55 (Nov 23-24), well under \$400,000.
   - The work **agrees**
7. Drill: A trips on rule 1 at the \$1.00 probe (13:08:11 PST, seen in the 13:08:17 poll), before the other \$206,292.05 goes; B trips on rule 2 at the second landing of LP-26-12041; C trips on rule 3; D trips on rule 5 at the second wrong poll (14:14:52, \$12,500 short) and not on the earlier one-poll mismatch; E only holds (about 14:37 to 14:44) with no pause; F trips on rule 1 (\$48,250.00 sent against \$4,825.00 approved, LP-26-12047).
   - The work **agrees**
8. Code behaviour from the rules: the trip is saved before pause is tried; pause is retried each poll with a higher fee and 'already paused' counts as done; missing or unreadable state or a watcher silent for 60 seconds stops the worker; a trip survives restarts; reset needs two different listed names, a reason and an unpaused vault; a timed-out send is never sent again automatically (the current worker re-sends it); the worker never holds the guardian key.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
