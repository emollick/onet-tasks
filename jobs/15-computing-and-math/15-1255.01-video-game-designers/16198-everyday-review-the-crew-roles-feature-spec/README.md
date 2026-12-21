# Review the Crew Roles feature spec

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › everyday assignment for O\*NET task 16198

> **O\*NET task:** Provide feedback to designers and other colleagues regarding game design features.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a newer designer's draft spec for a co-op arcade game feature, returning margin comments and a two-page feedback note that answers his six questions. |
|:---|:---|
| Employer (invented) | Tidewater Junction Entertainment, Houston, TX |
| To hand over | Commented Word spec and two-page feedback note |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 9) |
| Left for a person after the AI | **43 minutes**, so 91% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 43 minutes, 43 minutes, 43 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beatriz Tran, Design Director <beatriz.tran@tidewaterjunction.com>  
> **To:** Angela Scott, Senior Game Designer <angela.scott@tidewaterjunction.com>  
> **Date:** Thursday, December 10, 2026  
> **Subject:** Could you review Dylan's Crew Roles spec?
>
> Hi Angela,
>
> Dylan has finished a draft of Crew Roles, the big feature for the spring update of Deepwater Salvage, and I'd love for you to do the design review. It's his first full feature spec with us. There's a lot of heart in it, and I think he'll learn more from your notes than from anyone's.
>
> Two things, please, both going to Dylan with me on copy:
>
> 1. His spec in Word, sent back with your comments in the margins, next to the parts they're about. Denise and Patrick have each left one already, so just add yours and leave his text alone.
> 2. A feedback note to him in Word, about two pages. Tell him where you come down (go, go with changes, or rework), what's working, and what has to change before we build it, most important first. Where you want something changed, suggest what you'd do instead. Please also answer the six open questions at the end of his spec.
>
> I've attached the spec, our design guide, Larry's log from the greybox playtests and the fall numbers from the live centers. Dylan hasn't had a chance to work through Larry's log yet, so please bring in whatever matters from it.
>
> If he can have both by end of day Monday, he'll have two days to revise before Lawrence's feature review on Thursday the 17th.
>
> Thank you so much. I'm really glad he has you for this one.
>
> Beatriz
>
> Attached:
> - Crew_Roles_Feature_Spec_v0.3.docx
> - Deepwater_Salvage_Design_Guide_r4.pdf
> - Crew_Roles_Greybox_Playtest_Log.xlsx
> - Deepwater_v1.4_Live_Numbers_Fall_2026.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crew\_Roles\_Feature\_Spec\_v0.3.docx](inputs/Crew_Roles_Feature_Spec_v0.3.docx) · Word document, 308 KB
- [Crew\_Roles\_Greybox\_Playtest\_Log.xlsx](inputs/Crew_Roles_Greybox_Playtest_Log.xlsx) · Excel workbook, 15 KB
- [Deepwater\_Salvage\_Design\_Guide\_r4.pdf](inputs/Deepwater_Salvage_Design_Guide_r4.pdf) · PDF, 6 KB
- [Deepwater\_v1.4\_Live\_Numbers\_Fall\_2026.xlsx](inputs/Deepwater_v1.4_Live_Numbers_Fall_2026.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Crew\_Roles\_Feature\_Spec\_v0.3\_review\_comments.docx](output/Crew_Roles_Feature_Spec_v0.3_review_comments.docx) · Word document, 312 KB
- [Crew\_Roles\_Feedback\_Note\_to\_Dylan.docx](output/Crew_Roles_Feedback_Note_to_Dylan.docx) · Word document, 39 KB

Crew\_Roles\_Feature\_Spec\_v0.3\_review\_comments.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Crew_Roles_Feature_Spec_v0.3_review_comments.docx, page 1" width="300"></a>

Crew\_Roles\_Feedback\_Note\_to\_Dylan.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Crew_Roles_Feedback_Note_to_Dylan.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Beatriz,
>
> Dylan's spec is ready to send back with margin comments, along with a two-page feedback note to him that answers his six open questions. His text and Denise's and Patrick's comments are unchanged.
>
> **Where I come down: go, with changes.** The idea is right. In Larry's greybox log, 53 of 79 guests wanted a different job next time, and 11 of 13 full crews finished.
>
> The four biggest changes, in order:
>
> 1. **Small crews mostly sink.** 52% of fall missions had two or three players. Without an Engineer, the hull runs out by 3:00 even with perfect driving, and all six of Larry's crews without one sank. I suggest simple automatic rules for empty stations.
> 2. **The cycle runs 7:05 against our 6:00.** That takes centers from ten launches an hour to about eight and a half. I suggest making each seat a job, so guests choose as they board.
> 3. **Out of Air locks out the youngest guests.** 26 of the 27 guests aged 10 or under ran out, and those 26 were locked out for 51 seconds on average. Our rule is five seconds.
> 4. **Ranks should wait for a later update.** The first new badge takes three missions in one job, but the goal is a second visit. Cutting ranks and the Badge Screen brings the work from 18 person-weeks to 13.5, against the 14 we have.
>
> The note also covers the Sonar, the Engineer controls and the MVP crown, where I side with Denise.
>
> **Before Thursday the 17th:**
> - **Patrick needs to re-price the plan.** Small crews have no estimate yet. I think the savings from a smaller Role Select and no rescue would cover them, but that's a guess.
> - **Some fixes are untested.** Seat-as-job, the 15-second leak seal and the 4-second Sonar recharge are my proposals. The note asks Dylan to work out with Larry what can be tested and when.
> - **The 40% repeat goal is still unproven.** Larry's guests told us they'd want a different job, not that they'd come back. Lawrence may ask about that.
>
> Both files are dated today, December 11.
>
> Files are in output/:
> - Crew_Roles_Feature_Spec_v0.3_review_comments.docx
> - Crew_Roles_Feedback_Note_to_Dylan.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 43 minutes | 3 | 0 |
| Without it | 77 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both documents can go to Dylan now. The verdict is clear, the figures I checked match the playtest log, all six questions are answered and his text is untouched. The weak spots are in suggestions that still get tested and tuned.
- **Nothing** (the middle answer). Both documents are complete, and the decision, priorities and six answers are clear and backed by the playtest log. The weak spots sit in suggested fixes that Dylan will rework, and the biggest change is already marked for testing.
- **Nothing**. Both documents are complete, accurate against the playtest log and fall numbers, and clear about what to change. The weak spots are in suggested fixes the designer will revise, price and test anyway, so it can go to him now.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **72 minutes**
  - Make every missed leak seal itself after a set time, even with an Engineer aboard, recheck the hull sums so patching always beats an empty seat, and update note and comments. (25 minutes)
  - Reword the 53 of 79 claim as interest in other jobs, not proof of return visits, and add a way to test returns before the plan relies on it. (20 minutes)
  - Give the Engineer a small practice leak within the first ten seconds, check its effect on the hull, and correct the teaching advice in the note and margin comment. (12 minutes)
  - Replace the claim that seat-based jobs end arguments with a warning about the single Claw seat, plus a simple settling rule and a boarding test for Larry. (15 minutes)
- **77 minutes** (counts)
  - Make every leak seal itself after a set time even with an Engineer aboard, recheck the hull sums, and update the note and the margin comments on leaks. (25 minutes)
  - Reword the 53-of-79 claim as interest in other jobs, not proof of return visits, and add a way to test return visits before the plan relies on it. (25 minutes)
  - Give the Engineer a small practice leak within the first ten seconds, and correct the note and margin comments that say waiting until 0:40 is fine. (12 minutes)
  - Say plainly that guests may now argue over the Claw seat while boarding, suggest a simple way to settle it without the attendant, and have Larry test it. (15 minutes)
- **1 hour 30 minutes**
  - Make every missed leak seal itself after a set time, whether or not someone is Engineer, recheck the hull damage sums, and update the note and margin comments. (30 minutes)
  - Reword the 53-of-79 claim as interest in other jobs, not proof of return visits, and add a way to measure returns before relying on it without ranks. (25 minutes)
  - Add a small, harmless practice leak in the first ten seconds so the Engineer has something to do, and correct the note and comment that say 0:40 works. (15 minutes)
  - Say plainly that guests may now argue over the Claw seat while boarding, suggest a simple rule to settle it without the attendant, and have Larry test it. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The proposed small-crew fix seals leaks automatically only when nobody is the Engineer. That costs about 26 of 100 hull, while a struggling child who misses the last four leaks costs 65. Crews would be safer leaving the job empty; missed leaks need a limit too. *(reasoning or advice)*
2. The review treats 53 of 79 guests wanting a different job as proof that roles bring people back. The question assumed they were already playing again, and many were leaving a leftover job. The effect on return visits is untested, yet the plan relies on it. *(reasoning or advice)*
3. The review says guests can practise their job before the first leak at 0:40, meeting the "useful in ten seconds" rule. The Engineer can only patch leaks, so that player has nothing to do for 40 seconds. An earlier or practice leak is needed. *(reasoning or advice)*
4. The review says tying each job to a seat ends arguments the attendant must settle. There is still only one Claw seat, the job nearly everyone wants, so the contest moves to boarding. This should be flagged as a risk with a way to settle it. *(reasoning or advice)*

The verdict: A clear, kind and well-ordered review: its figures match the playtest log, it answers all six questions and it leaves the author's text untouched. Some of its own fixes are oversold, notably the leak rule, the Engineer's idle opening and the claim about return visits.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It turns the playtest log, live numbers and design guide into ranked, well-evidenced problems, each with a concrete alternative Dylan can act on in two days. | It turns the playtest log and live numbers into a ranked list of problems, each with a concrete fix Dylan can act on in two days. | It turns the playtest log and house rules into a ranked list of real problems, each with a concrete, kindly worded alternative. |
| What holds it back | Some proposed fixes were not thought through, notably self-sealing leaks that make an empty Engineer seat safer than a struggling child. | Some proposed fixes are not fully thought through, notably leaks that seal themselves only when no Engineer is aboard, which punishes a struggling child in that job. | Some proposed fixes are not thought through, notably leaks that seal themselves only when nobody is Engineer, which makes a struggling child worse than an empty seat. |
| Why this grade | Both documents are ready to send: a clear verdict, the right priorities, accurate figures, all six questions answered and a kind tone. A few suggested fixes have holes, but they are marked for testing and can be tuned. | Both documents are ready to send: a clear verdict, the right problems in order, sound numbers, all six questions answered and a kind tone. A few suggested fixes have holes, but most are marked for testing first. | Both documents are ready to send. The review finds the serious problems, backs them with correct figures, answers all six questions and fits two pages. A few suggested fixes need more thought, but most are offered for testing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The verdict is clear, the figures match the playtest log and design guide, and all six questions are answered with workable alternatives. The gaps concern proposals that still need tuning and testing, so both files can go to Dylan now.
- **Nothing** (the middle answer). Both files are complete, the playtest figures I rechecked are right, and Dylan's text is untouched. The advice is clear and ranked. The weak spots are details in suggestions that Dylan and the playtest lead will work out.
- **Nothing**. Both documents are complete, the figures I checked match the playtest log, and Dylan gets a clear verdict, ordered fixes and all six answers. The gaps are finer design points that revision and the planned testing can settle.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **43 minutes**
  - Make leaks seal themselves after a set time even with an Engineer aboard, reward faster patching, recheck the hull sums, and explain why in the note, margin comments and cover message. (25 minutes)
  - In the note and the How-To comment, say the Engineer has nothing to do before 0:40, and suggest a harmless practice leak in the first few seconds. (10 minutes)
  - Reword the note and margin comment to say guests were asked which job they'd pick if they replayed, not whether they'd return, so the 40% goal remains unproven. (8 minutes)
- **43 minutes** (counts)
  - Make leaks seal themselves after a set time even with an Engineer aboard, recheck the hull sums, and explain why in the note, margin comments and cover message. (25 minutes)
  - Say in the note and margin comment that the Engineer has nothing to do for 40 seconds, and suggest a small practice leak within the first ten. (10 minutes)
  - Reword the note and margin comment: guests would try another job if they replayed, but nothing yet shows they would return, so the 40% goal is unproven. (8 minutes)
- **43 minutes**
  - Warn that a struggling Engineer can cost more hull than an empty seat, and make leaks seal themselves in every crew, with patching quicker; recheck the sums in note and comments. (25 minutes)
  - Say in the note and margin comment that the Engineer has nothing to do before 0:40, and suggest a small, harmless practice leak in the first few seconds. (10 minutes)
  - Reword the note and margin comment: 53 of 79 shows interest in switching jobs if replaying, not that guests will return, so the 40% goal is still unproven. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The top fix makes leaks seal themselves only when nobody is the Engineer. An empty seat then costs about 26 hull, while a struggling child in it can lose 65 to 100. The review neither warns of this nor gives occupied seats a backstop. *(reasoning or advice)*
2. The review says guests can practise for real in the 40 seconds before the first leak, meeting the "useful in ten seconds" rule. The Engineer only patches leaks, so that guest sits idle. It should have flagged this and suggested an early leak. *(reasoning or advice)*
3. Dylan is told that 53 of 79 guests wanting a different job shows roles bring people back. The question assumed they were already replaying. Only the message to Beatriz admits the 40% repeat goal is unproven; Dylan should have been told too. *(reasoning or advice)*

The verdict: A clear, kind and accurate review that finds the spec's big problems, answers all six questions and offers practical fixes. Its main small-crew fix penalises weak Engineers, it misses that seat's idle opening, and it oversells to Dylan the evidence that guests will return.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It turns the playtest log and live numbers into a ranked list of problems, each with a concrete fix, tied to precisely placed margin comments. | It turns the playtest log and design guide into ranked, specific fixes, each backed by a correct number and placed beside the right passage. | It ties playtest results, fall numbers and house rules to specific lines of the spec, and gives a concrete alternative for nearly every problem. |
| What holds it back | The self-sealing leak fix covers only empty Engineer seats, so a struggling child in that seat can cost the crew more than nobody would. | Its top fix makes an empty Engineer seat safer than one held by a struggling child, and it never warns Dylan of this. | Its top fix protects an empty Engineer seat better than one held by a struggling child, and the note never warns Dylan about that. |
| Why this grade | Both documents are ready to send, the figures I checked hold up, and all six questions get clear answers. The gaps are in untested proposals that playtesting would likely expose, and most reviewers would leave more. | Both documents are ready to send: a clear verdict, the right priorities, accurate evidence, concrete alternatives, all six questions answered, and a kind tone. A few proposed fixes have unflagged side effects, but most are marked for testing. | Both documents are ready to send, the problems are ranked sensibly, and all six questions get clear answers backed by evidence. The flaws sit in untested suggestions that Dylan can adjust, and few reviewers would be this thorough. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recounted the playtest figures from the log: 53 of 79 want a different job; completion by crew size is 11/13, 3/5 and 1/6; all 6 crews without an Engineer sank (2:25 to 2:54); 26 of 27 guests aged 10 or under ran out of air, averaging 51 sec; full crews averaged 20 callouts and 48 sec on role select. All correct.
- Recounted role figures: Sonar fun 3.0, Engineer fun 3.7, 10 of 15 Sonars were leftovers, Claw top scorer in all 24 crews, best other seat 600, Engineers under 10 patched 2 and 3 leaks, seven Deep Haul comments. All correct.
- Recalculated the live numbers: 52% of missions had 2 or 3 players, 29% of cards repeat (8,294 of 28,600), 11% played 3+, 1% played 8+. All correct.
- Recalculated cycle time: 7:05, or 8.5 launches an hour. Correct.
- Simulated the hull: with no Engineer it reaches 0 at 3:00; the 15 sec self-seal costs 26.25 hull and leaves room for nine rock hits. Correct as stated.
- Simulated the proposed self-seal against a staffed Engineer station that misses leaks: the staffed station comes out worse.
- Checked the estimate: the lines add to 18.0, less 4.5 gives 13.5, against 14 available. Correct.
- Compared the spec text before and after: identical. Denise's and Patrick's comments are intact, and all 28 new comments are anchored to the right passages.
- Checked quotations and guide rules against the log and design guide: accurate.
- Checked the brief: verdict, what is working, ranked changes with alternatives, and all six questions are present, and the note runs two pages.
- Looked at both pages of the note and the spec pages for layout faults: none found.

Inspector 2:

- Compared Dylan's spec text and images before and after: identical. Denise's and Patrick's comments are intact, and 28 new comments are anchored at the right passages.
- Recounted Larry's log: 53 of 79 want a different job, 11/13, 3/5 and 1/6 completion by crew size, all 6 crews without an Engineer sank, 26 of 27 guests aged 10 or under ran out of air (51 sec average), Sonar fun 3.0, Engineer fun 3.7, Claw top in all 24 crews, 7 Deep Haul mentions. All match the note.
- Recalculated the live numbers: 52% two- or three-player missions, 29% repeat, 11% at three or more missions, 1% at eight or more. All correct.
- Ran the hull math: zero at 3:00 with no patching and no strikes, and about 26 hull lost with a 15-second self-seal. Both correct.
- Checked cycle time (7:05, about 8.5 launches an hour), the estimate (18.0 to 13.5 against 14), dates, and the word count on the role cards (over 100). All correct.
- Ran the proposed self-seal rule against a staffed Engineer seat at the patch counts in Larry's log: an empty seat beats a struggling child.
- Checked the proposed in-mission teaching against the spec's leak timing: the Engineer has no leak to work on until 0:40.
- Checked all six open questions, the verdict, what is working and the suggested alternatives: all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Small crews are the biggest problem: empty stations are off and only the Engineer can patch. With no patching, leaks at 0:40, 1:10, 1:40, 2:10 and 2:40 drain 0.25 x (140+110+80+50+20) = 100 hull by 3:00, so the crew always loses before 4:00 even with no rock strikes. In the log all 6 crews without an Engineer sank (2:25 to 2:54); two-player crews finished 1 of 6, three-player 3 of 5, four-player 11 of 13. Live, 51.7% of missions (16,398 of 31,698) launch with two or three. Breaks the 'Two is a crew' rule; needs the computer to cover empty jobs, shared jobs, or similar.
   - The work **agrees**
2. Cycle time: the flow adds 0:30 + 0:20 + 0:15 = 1:05 to a 6:00 cycle, giving 7:05, or about 8.5 launches an hour instead of 10 (about 15% fewer). Greybox crews with no timer took a median 38.5 sec to pick; 18 of 24 took over 30 sec, including all 13 four-player crews. Selection and teaching must overlap boarding or the mission, and the badge must overlap unload.
   - The work **agrees**
3. Scoring: Claw earned about 81% of station points in four-player crews (about 81% overall) and was top scorer in all 24 crews, so the MVP crown goes to whoever got the Claw. Conflicts with the 'One crew, one score' pillar. Denise is right: drop ranking and crown, show one crew score with each role's contribution.
   - The work **agrees**
4. Out of Air: 44 of 79 guests were knocked out at least once. All 21 guests under 10 were, for about 58 sec each on average, against about 4 sec averaged over all guests 14 and up. The guide allows 5 sec at most, with or without help. Keep the stakes but make recovery automatic within 5 sec, with teammates speeding it up.
   - The work **agrees**
5. Sonar: 8 sec active and 14 sec recharge means the ping is live only 36% of the time. It has the lowest fun score (3.0, against Claw 4.4, Pilot 3.9, Engineer 3.7) and only 4 of 15 players chose it. But Sonar with Claw is the best source of crew talk, so fixing it (constant activity, no long recharge) is well supported; cutting to three roles is defensible if argued.
   - The work **agrees**
6. Controls and screens: Sonar (hold trigger, turn stick, press button) and Engineer (hold button, move stick) both break 'one action at a time', and young players failed at them in GB7-04 and GB7-07. The Engineer gauge relies on red and green (GB7-14 colorblind guest). Role Select has about 80 words of description alone, against a limit of eight per screen. The attendant settling role disputes conflicts with G4 and the one-attendant rule.
   - The work **agrees**
7. Ranks will not deliver G1: the first reward takes 3 completed missions in one role and the upgrade takes 8. Only 11% of cards played 3 or more missions in 13 weeks and 1% played 8 or more, while 71% played once; about 44% of plays had a card tap at all. 53 of 79 guests wanted a different job next time, so reward trying new roles from the first or second mission, not repeating one. Power upgrades also favor regulars over first-timers.
   - The work **agrees**
8. Scope: 18.0 person-weeks against 14.0. Deferring ranks and card sync (3.5) and the Badge Screen (1.0) brings it to 13.5; dropping individual ranking (up to 0.5) gives about 13.0, leaving about 1 week for small-crew support, which is not yet estimated. Card sync is also Patrick's riskiest line. Deep Haul (1.5) should stay: it is the moment guests praised most, and callouts averaged about 20 per four-player mission against 9 on v1.4. Sensible overall call: go with changes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
