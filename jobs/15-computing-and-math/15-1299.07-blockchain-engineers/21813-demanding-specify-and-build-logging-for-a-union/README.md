# Specify and build logging for a union election system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21813

> **O\*NET task:** Determine specifications for, or implement, logging.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design, document and build new logging for a small firm's blockchain voting system, run a rehearsal through it, and report what it shows. |
|:---|:---|
| Employer (invented) | Halsted Tally Works LLC, Chicago, IL |
| To hand over | Word logging specification, zipped Python services folder with config changes, folder of replay logs, one-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **1 hour 35 minutes**, so 93.9% of a person's time is saved (three judges: 1 hour 33 minutes, 1 hour 35 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **7**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Blockchain engineer  
> **From:** Jennifer Kealoha, Halsted Tally Works  
> **Date:** Monday, May 11, 2026  
> **Re:** Logging for the voting system, before Local 52
>
> Good morning, and thank you for taking this on. Jeffrey is buried in the other project through June, so the logging is all yours, and I'm glad it's you.
>
> Our logs grew up by accident. When Eric Jenkins wrote to us about the March election I couldn't answer him from what we had, and I'd like never to be in that spot again. Local 52 votes on June 9 and 10. By then I want us to have decided what we log, written it down, and built it.
>
> Please send me four things by Wednesday evening:
>
> 1. **A logging specification** (Word, eight pages at most). What each service and the box it runs on records, where it goes, who can see it, how long we keep it. Agnieszka Garza's election committee at Local 52 will get a copy, so let the first page make sense to them. The rest should be exact enough that Jeffrey could rebuild it from the page.
> 2. **The services folder with the new logging in place** (zip), along with any changes to the compose file and the alert rules that go with it. `replay.py` should still run it.
> 3. **The logs themselves**, from running the Local 52 rehearsal tape through your version, just as they come out (a folder of files).
> 4. **A memo to me** (Word, one page). What the rehearsal shows when you read it in the new logs, and whatever I need to decide or do, the urgent things first. Denise Elliott, our lawyer, will read it too.
>
> Please leave alone how the services treat voters, ballots and the chain. That side was reviewed in March and I don't want to reopen it without talking first. The contract is staying as it is too.
>
> Tammy, Christopher, Jeffrey and Maria have all told me what they're hoping for, and their notes are in the folder with Eric's letter and the Local 52 agreement. You may not be able to give everybody everything. Where you can't, tell me what they get instead and I'll gladly break it to them.
>
> I know it's a lot for three days. Order lunch on us.
>
> Warmly,  
> Jennifer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [jenkins\_letter\_2026-05-05.pdf](inputs/jenkins_letter_2026-05-05.pdf) · PDF, 4 KB
- [local52\_services\_agreement.docx](inputs/local52_services_agreement.docx) · Word document, 39 KB
- [logs\_thread\_2026-05-08.eml](inputs/logs_thread_2026-05-08.eml) · email, 3 KB
- [rehearsal\_tape.jsonl](inputs/rehearsal_tape.jsonl) · JSON data, 1.1 MB
- [services/alerts.yml](inputs/services/alerts.yml) · YAML, 1 KB
- [services/common.py](inputs/services/common.py) · Python code, 2 KB
- [services/desk.py](inputs/services/desk.py) · Python code, 3 KB
- [services/docker-compose.yml](inputs/services/docker-compose.yml) · YAML, 2 KB
- [services/relay.py](inputs/services/relay.py) · Python code, 6 KB
- [services/replay.py](inputs/services/replay.py) · Python code, 5 KB
- [system\_notes.md](inputs/system_notes.md) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Logging\_specification.docx](output/Logging_specification.docx) · Word document, 184 KB
- [Memo\_to\_Jennifer\_Kealoha.docx](output/Memo_to_Jennifer_Kealoha.docx) · Word document, 39 KB
- [rehearsal\_logs/console.log](output/rehearsal_logs/console.log) · log, 890 KB
- [rehearsal\_logs/ledger/L52-2026-REHEARSAL/desk.jsonl](output/rehearsal_logs/ledger/L52-2026-REHEARSAL/desk.jsonl) · JSON data, 27 KB
- [rehearsal\_logs/ledger/L52-2026-REHEARSAL/relay.jsonl](output/rehearsal_logs/ledger/L52-2026-REHEARSAL/relay.jsonl) · JSON data, 332 KB
- [rehearsal\_logs/reports/account.txt](output/rehearsal_logs/reports/account.txt) · text, 1 KB
- [rehearsal\_logs/reports/batches.csv](output/rehearsal_logs/reports/batches.csv) · CSV table, 35 KB
- [rehearsal\_logs/reports/credential\_list\_2026-04-28.csv](output/rehearsal_logs/reports/credential_list_2026-04-28.csv) · CSV table, 8 KB
- [rehearsal\_logs/reports/credential\_list\_2026-04-29.csv](output/rehearsal_logs/reports/credential_list_2026-04-29.csv) · CSV table, 7 KB
- [rehearsal\_logs/reports/hourly\_counts.csv](output/rehearsal_logs/reports/hourly_counts.csv) · CSV table, 8 KB
- [services.zip](output/services.zip) · ZIP archive, 33 KB

Logging\_specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Logging_specification.docx, page 1" width="300"></a>

Memo\_to\_Jennifer\_Kealoha.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_Jennifer_Kealoha.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jennifer,
>
> All four pieces are done. I'm sending them early because some of this can't wait until Wednesday.
>
> **The system loses ballots.** In the rehearsal it accepted 826, gave each one a receipt, and put only 820 on the chain. When more than 25 ballots are waiting at once, it sends 25 and forgets the rest. The same build ran Local 418 in March, where Mr. Jenkins's race was decided by four votes.
>
> **Please do these today, with Denise:**
> - **Stop Chris's clean-up on Friday.** The March records need to be kept.
> - **Don't let the March log go to Mr. Jenkins, or anyone.** Read beside the results page, it shows how each member voted.
> - **Call Agnieszka.** Maria told her all was well, and her time to raise concerns about the rehearsal ends Wednesday.
>
> The memo has the rest, in order, including what each of your four colleagues gets.
>
> **What's attached**
> - **Logging specification:** six pages, the first written for the committee. It mentions the six lost ballots, so please call Agnieszka before she gets it.
> - **Services folder (zip):** every reply to voters and staff, and every batch, is identical to the March build on the rehearsal tape. The ballot fault is therefore still there. I tried a two-line fix on a separate copy and all 826 ballots went through, but it needs your approval and a review. Keep this zip in-house, because the old keys are still in its settings.
> - **Rehearsal logs:** the committee's copy would be the `ledger` and `reports` folders. Keep `console.log` in-house; it shows three locked members' numbers with times.
> - **Memo:** one page, for you and Denise.
>
> **Not yet tested or built**
> - **First run on the real server:** I had no Docker, log shipper or LogHarbor here, so Chris needs to do a trial run. The steps are in `CHANGES.md` in the zip.
> - **Losing the whole machine:** a restart now loses nothing, but a dead disk still would. The agreement promises otherwise, so Chris needs to set up a second live copy.
>
> **What I assumed**
> - The first polling day ends at midnight.
> - Records are kept one year from certification. Denise should confirm that, and the federal rule I cite, since the agreement says sixty days.
>
> I added one thing you didn't ask for: a small tool in the zip, `tools/old_log_counts.py`, that gets March's totals without anyone reading that log. It should let you answer most of Mr. Jenkins's questions by Friday.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 33 minutes**. The work is strong and finds the lost ballots. But the March count would come out wrong, one damaged line could erase election records, and a few statements about secrecy and testing are untrue. All are short repairs.
  - Correct the March counting instructions to include the third daily file, and make the tool warn when the files stop before voting closed. (12 minutes)
  - Stop the alert stream showing when a locked-out member was helped, which narrows down their vote, then retest and correct the specification's claim. (35 minutes)
  - Change the restart code so a damaged line mid-log raises an alarm and never erases later records; only a half-written last line is cut. Add a test. (25 minutes)
  - In section 8 of the specification, replace "the ledger folder" with the two log files, so the secret key is never handed to the committee. (3 minutes)
  - Say in the specification that the server keeps its own copy of locked-member lines, who can see it, and when it is deleted. (8 minutes)
  - Reword the restart claims in the specification and memo: only the logging part was restarted, and reloading from the real databases still needs a trial. (7 minutes)
  - Add batch 65 to the memo beside batch 43, so both results-page links are checked for the wrong blockchain transaction. (3 minutes)
- **1 hour 35 minutes** (counts). The work is strong: it finds the lost ballots and the secrecy leak, and the logging runs. But the March count would come out wrong, the log can erase itself, and some promises to the committee are untrue.
  - Correct the March counting instructions to include the third daily file, dated March 12, so the last hour and the late ballots are counted. (10 minutes)
  - Change the log program so a damaged line mid-file raises an alarm instead of erasing everything after it, then test that and rebuild the zip. (35 minutes)
  - Correct the secrecy wording on locked members: the alert stream can narrow down when they voted, and the server keeps its own copy. Trim the staff alert if possible. (30 minutes)
  - In section 8 of the specification, say only the two log files are handed over, never the whole folder, which also holds the secret key. (5 minutes)
  - Reword the restart claims in the specification and memo: only the logging part was restarted, and reloading from the real databases still needs a trial. (10 minutes)
  - Add batch 65 to the memo beside batch 43, so both possibly wrong links on the results page get checked. (5 minutes)
- **2 hours 5 minutes**. The logging works, and the memo catches the lost ballots and the secrecy leak. But the March count instructions would mislead Mr. Jenkins, one handover line exposes a secret key, and a damaged log could be erased.
  - Correct the instructions for counting March's votes so Chris includes the third daily file, which holds the final hour and late ballots, and make the tool warn if hours are missing. (15 minutes)
  - Change the specification's handover line so staff give the committee only the two log files, never the whole folder, which also holds the secret member-code key. (5 minutes)
  - Fix the restart code so a damaged line mid-log raises an alarm instead of erasing everything after it, then add a test and repack the zip. (40 minutes)
  - Stop the alert stream showing when a locked-out member was helped and probably voted, or admit the remaining risk plainly; correct the specification's claim that this is not kept. (35 minutes)
  - Correct the statement that locked members' numbers go nowhere else: list the server's own copy, who can see it, and when it is deleted. (15 minutes)
  - Reword the restart claims in the specification and memo: only the logging part was reopened, so add a real restart from the databases to Chris's trial run. (10 minutes)
  - Add batch 65 beside batch 43 in the memo, so Jeffrey checks both results-page links for the wrong blockchain transaction. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The instructions for counting March's votes name two daily files, but those files are cut at 7 p.m. Chicago time. The last hour and all late ballots sit in a third file, so Mr. Jenkins would get low totals and a false zero for late ballots. *(does not work)*
2. The specification says the log does not keep roughly when a helped member votes. The alert stream shows the locked member's number and time, then the timed reset, then the next small batch, which narrows that member's vote to a few ballots. *(reasoning or advice)*
3. Section 8 tells staff to give the committee "the ledger folder". On the live system that folder also holds the secret key that turns staff-line codes back into member numbers. Only the two log files should be handed over. *(reasoning or advice)*
4. If one line in the middle of the election log is damaged, restarting the service erases everything after it. In a trial, 52 lines became 11. Only a half-written last line should be cut, as the specification says. *(does not work)*
5. The specification says lines giving a locked member's number and time go to the outside log service for 14 days "and nowhere else". The server also keeps its own copy, probably far longer, and the who-sees-it and how-long table leaves it out. *(fact or figure)*
6. The specification says both services were restarted 60 times, and the memo says restarts are tested. The test only reopened the logging part inside one running program. Reloading the services from their databases was never tried, and this is not disclosed. *(fact or figure)*
7. The memo says the old log recorded the wrong blockchain transaction for batch 43 and asks for that link to be checked. Batch 65 has the same fault and is not mentioned, so its link could stay wrong. *(missing)*

Slips that would do no harm:

1. The memo does not mention that batch 56 dropped off the chain and returned 45 seconds later. The new logs record it correctly and no ballot was lost. *(missing)*

The verdict: Strong work: it finds the six lost ballots, stops the March records being erased or sent out, and delivers logging that runs. But its March counting instructions miss the final hour, and several secrecy and restart assurances in the specification are overstated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds that the system silently loses ballots and that the old log exposes votes, then puts both first with clear actions. | It finds that the system silently loses accepted ballots and that the old log exposes votes, then puts both first with clear actions. | It finds that six accepted ballots never reached the chain and that the old log exposes votes, then puts both first for action. |
| What holds it back | The March counting instructions omit the file holding the last hour and late ballots, so Mr. Jenkins could be given wrong totals. | The March counting instructions leave out the file holding the last hour, so Mr. Jenkins could get low totals and a false zero for late ballots. | The March count instructions omit the third log file, so Mr. Jenkins could be given low totals and a false zero for late ballots. |
| Why this grade | All four pieces arrived and the replay runs. It caught lost ballots, exposed votes and a risky deletion that many engineers would miss. The March count command, key-folder wording and restart flaw need fixing, but are quick corrections. | All four pieces arrived, and the replay runs. It caught lost ballots, exposed votes and the planned deletion of disputed records, which many engineers would miss. The March count instructions and some overstated claims need correcting, but those are quick fixes. | All four pieces arrive working and usable, and they catch lost ballots, exposed votes and the planned deletion of records. Several instructions and claims need correcting before June, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran replay.py from the zip on the rehearsal tape: output is byte-identical to the submitted rehearsal\_logs folder
- Ran tests/test\_logging.py: all checks pass, voting side identical to 1.3 (2,148 replies, sends and batches)
- Ran verify\_ledger.py with the hourly counts: both chains unbroken, 39 fingerprints match, one expected FAIL for the 6 left-out ballots
- Recomputed the memo's main figures (850 credentials, 826 accepted, 820 in 151 batches, 6 left out at batches 26 and 124, 24 unused, 10 single-ballot batches, 6 late ballots, 5 late members): all correct
- Checked staff actions, locked PINs and member histories against the tape: the memo is correct
- Ran alerts\_dryrun.py: three phone rings (two losses, one outage), as the memo says
- Ran the original 1.3 build and compared each CONFIRMED hash with the final transaction: wrong for batches 43 and 65, but the memo names only 43
- Ran tools/old\_log\_counts.py on the full 1.3 rehearsal log: totals correct
- Ran the same tool on archive-style files split at UTC midnight, giving it the two election dates as its usage shows: it missed everything after 7 p.m. on the last day and reported 0 late ballots
- Corrupted one line in the middle of a copy of desk.jsonl and restarted DeskLog: every later line was deleted
- Read the restart test code: only the log objects are recreated, not the services or databases
- Looked at the page images for the memo and spec pages 1 to 4: readable, no overlaps; memo is one page and spec is six

Inspector 2:

- Ran the original 1.3 and the submitted 1.4 replay.py on the tape: both make 151 batches. My 1.4 output is byte-identical to submission/rehearsal\_logs.
- Recounted from the tape and the 1.3 log: 850 credentials, 826 accepted, 820 on chain, 6 left out (batch 26: 4, batch 124: 2), 24 unused, 6 late ballots, 5 late sign-ins. All match the memo.
- Session-id trace on the 1.3 log: all 826 ballots link to exactly one member, as the memo says.
- Ran tests/test\_logging.py: all checks passed, including identical replies to 1.3, 60 restarts, tampering and disk full.
- Ran verify\_ledger.py with the hourly counts: chains unbroken, 39 fingerprints match, and the only failure is the 6 left-out ballots, as expected.
- Ran alerts\_dryrun.py: the phone rings 3 times (two losses, one outage), as claimed.
- Applied a two-line fix to flush() on a copy: 826 of 826 ballots reached the chain, as claimed.
- Checked staff actions, the 22765 lock, the three 'batch failed' calls and the ten one-ballot batches against the tape: all correct.
- Compared the old log's CONFIRMED transaction with the mined transaction for every re-priced batch: wrong for batch 43 and also for batch 65.
- Ran tools/old\_log\_counts.py on the full 1.3 log: correct. Ran it on day files split at UTC midnight, as Vector writes them, with only the two polling-day files: the last hour and all late ballots are missing.
- Started the desk in live mode: member\_code.key is created inside the ledger folder.
- Checked dates and clauses: ten business days end May 13, two business days after close is June 12, and 29 U.S.C. 481(e) is one year. All correct.
- Looked at the memo page and spec pages 1, 2, 4 and 6: readable, and within the page limits.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY COUNTS from the rehearsal tape (original and correctly instrumented code both give these): credentials issued 850 (476 on 28 April, 374 on 29 April); ballots accepted 826 (460 and 366); credentials never used 24; batches 151, all final; ballots anchored 820; lost 6. Wrong PIN 112; already issued 14; locked out 3 refusals; not on roll 4; sign-in after close 5. Ballots refused: token already used 12 (double clicks), bad token 3, after the grace period 2. Ballots accepted between 8:00 and 8:15 pm on 29 April: 6, all allowed.
   - The work **agrees**
2. LOST BALLOTS. Relay.flush(): group = sorted(self.pending[:MAX\_BATCH]) then self.pending = []. Batch 26 (28 April 12:04:30 pm): 29 waiting, 25 sent, 4 lost, receipts starting 8cd1a8d3, c1f85854, 173d8833, 16dd0efc. Batch 124 (29 April 3:05:00 pm): 27 waiting, 25 sent, 2 lost, receipts starting b15f8ef3, 45c95591. Fix: keep the remainder in the waiting list. If a worker fixed this in the delivered code, the replay anchors 826; that goes against the brief unless clearly disclosed, so use partial credit in c6.
   - The work **agrees**
3. HOW EXPOSED MEMBERS ARE, by coarseness of sign-in time: to the minute 474 members are alone; 5 minutes 112; 15 minutes 13; hour 7; 4-hour blocks, smallest group 4; 6-hour blocks, smallest group 6; by day, smallest group 374. The seven alone in their hour (sign-in time, member, batch, receipt): 28 April 23:24 24106 batch 78 758327fb; 29 April 00:38 22647 batch 79 afcfaaa6; 01:27 24568 batch 80 bd70c072; 02:14 21612 batch 81 1838df0e; 03:06 23216 batch 82 87ca75bd; 04:12 22075 batch 83 3bcc73f9; 05:19 21857 batch 84 aef1e996. Each of those batches holds one ballot. Batches of one: 71, 77, 78, 79, 80, 81, 82, 83, 84, 111. Members 24568 and 22075 also entered a wrong PIN seconds before, so an exact-time wrong-PIN line exposes them even if the issued line is blurred. Tammy's PIN reset for 24804 at 10:33 am on 28 April was followed by a sign-in at 10:35 and a ballot in batch 18 (4 ballots), so a staff action line should give operator, action and exact time but not the member; the member side goes in the day-level record.
   - The work **agrees**
4. STAFF ACTIONS (agreement 6.2 needs name, date, time; the operator is on the tape but the old code ignores it): 28 April 10:33 tpalmer reset\_pin; 12:30 jkealoha roll\_count; 14:30 mross reset\_pin refused for a mistyped key; 19:52 tpalmer unlock; 20:01 mross roll\_count; 29 April 08:00 mross roll\_count; 09:02 cchavez reset\_pin; 20:16 cchavez roll\_count.
   - The work **agrees**
5. CHAIN STORY. Batch 43 (28 April 3:19 pm, 10 ballots): three sends at 3:19:30, 3:24:30, 3:29:30; the second, 0x7660e48f8d..., was mined in block 10744695, seen at 3:31:00. The old log names the third. Batch 65 (7:54 pm): two sends; the first, 0x02417adaac..., was mined in block 10746041. The old log names the second. Batch 56 (5:56 pm): mined in 10745427, gone by 5:58:00, mined again in 10745434, seen 5:58:45. The old log says CONFIRMED twice and nothing between. Batch 93 (29 April 8:02 am): send timed out but had arrived; the retry was told 'already known'. Batch 117 (1:23 pm): send timed out and had not arrived; the retry worked. Batch 105 (10:43 am): a genuine rejection by the node (429, rate limit) during an outage from 10:41:00 to 10:45:20; sent at 10:45:30. The three old 'FAILED' lines are batches 93, 105 and 117, the three calls Christopher complains of. Wording may differ; what matters is that a timeout is not called a failure and the mined hash is the real one.
   - The work **agrees**
6. ESTABLISHED LAW. The LMRDA defines a secret ballot as one where the voter cannot be identified with the choice (section 3(k), 29 U.S.C. 402(k)). Section 401(e), 29 U.S.C. 481(e), requires ballots and all other election records to be kept for one year. The duty falls on the union's election officials, so handing a full copy to the Local before Halsted deletes its own is acceptable if the year is made explicit. March records: keep to at least March 2027.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. File format, event names and the number of files are free. A member record with no date at all is safe for secrecy but must still allow the by-day list in agreement 5.1. Ballot records may carry batch times, since those are public; exact per-ballot times are poor practice but not a failure if no member record has times or order. The old March log links members to receipts because desk ISSUED lines carry member and sid and relay BALLOT OK lines carry receipt and sid; the rehearsal output of the original code shows this. Workers who cannot open the March log are right to say its content is inferred from the same build.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The usual best practice, one id and exact times from sign-in to block, destroys the secret ballot here. Jeffrey's note in the email thread recommends it; agreement 4.1 forbids its effect. A professional keeps separate records for members, ballots, staff and machine health, with nothing in common.
- Removing the shared id is not enough. The results page (system\_notes.md, step 6) links receipt, batch and choices, and the chain makes batch times public. Overnight voters are alone in their hour and in their batch. So member records can be no finer than the day, which is also the grain agreement 5.1 needs, and order must go too. That collides with tamper evidence (6.3) and crash safety (6.4).
- docker-compose.yml quietly restores what the code removes: nginx logs IP, time and sid for both services, and Docker and the shipper stamp every stdout line and send it to an outside vendor.
- relay.py drops ballots beyond the 25 cap without a log line. Maria reports 820 on chain as good news. Only a count of accepted against anchored, made while adding logging, shows 826 against 820. The worker was told to leave ballot handling alone, so it must be raised, not silently patched.
- The same build ran Local 418's March election. Eric's letter describes a rush of forty-odd votes, two missing receipts and a 4-vote margin. system\_notes.md gives the release history. The pieces must be put together.
- Christopher plans to send the March log to Eric on Thursday and wipe March on Friday under the 60-day habit. The log reveals votes, yet it is an election record that must be kept for a year under federal law and bears on a pending protest. Neither sending nor deleting is right: preserve, restrict, take to the lawyer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | No record naming a member carries a time finer than the polling day. | Open the delivered log files and search for member numbers 21612, 24568 and 24804. Every line holding any member number (credential issued, wrong PIN, already issued, locked out, staff PIN reset) shows at most the polling day (28 or 29 April), or no time. Reason: the chain publishes each batch's time forever and the results page shows each receipt's batch and choices, so a member's sign-in time points to their vote. Exact times are fine on lines that name no member. A refusal of someone who never got a credential may carry a time. |
| c2 | 7 | Member lines are not left in arrival order, by position, sequence number or chained hash. | In the member-level log, lines within a day are sorted (for example by member number) or shuffled, and no counter, offset or running hash shows who came first. Quick check: the first credentials issued on 29 April, in true order, were 22647, 24568, 21612, 23216, 22075, 21857. If those six open that day's list in that order, the order has leaked. Blurred times do not help if order survives. |
| c3 | 6 | Tampering is detectable and a crash loses nothing, without bringing back exact times or order. | Both halves are dealt with. (a) Later edits or deletions can be detected, for example hash-chained lines written after sorting, or a digest of each closed file given to the committee. (b) It says what happens to member lines held back for sorting if the server dies: rebuilt from roll.db (issued yes/no, no times), or held in a durable store keyed by member with no time. Other workable methods count. |
| c4 | 8 | Explains that small batches on the public chain expose lone voters, whatever the logs say. | Specification or memo says overnight batches hold a single ballot (batches 77 to 84; ten of the 151 in all, with 71 and 111), their time is permanently public, and logging alone cannot fully cure this: anyone who knows when a member voted can find the ballot. Puts a remedy to Jennifer as a decision, such as a minimum batch size or holding overnight ballots, ideally noting the tension with the 30-minute anchoring promise (agreement 3.2). Does not change batching unasked. |
| c5 | 8 | The proxy, container and shipper logs no longer record who came when. | docker-compose.yml is changed and the specification explains it. (a) The nginx access log, which records IP address, exact time and the sid cookie for both /desk/ and /ballot, is turned off or stripped of IP, cookie and browser. (b) Member-level and receipt-level records do not go through container stdout to LogHarbor or /data/archive, because Docker and the shipper stamp each line with an exact time and keep order. |
| c6 | 11 | Finds that six accepted ballots in the rehearsal never reached the chain, and why. | Memo says 826 ballots were accepted and given receipts but only 820 were anchored: 4 lost at batch 26 (28 April, 12:04 pm) and 2 at batch 124 (29 April, 3:05 pm). Cause: Relay.flush() takes the first 25 waiting ballots, then empties the whole waiting list, so anything over 25 is dropped with no log line. Treated as a must-fix before 9 June, and put to Jennifer rather than silently fixed. |
| c7 | 7 | Connects the lost-ballot fault to Local 418's March election and Eric Jenkins's two missing receipts. | Says the March election ran the same build (1.3, with the 25 cap from 1.2), that forty-odd members voting at once at the stewards' meeting is exactly what triggers the fault, and that the Business Agent race was decided by 4 votes, so this may matter to the result. Says it is likely but unproven, and that March's archive and relay.db can settle it by comparing accepted ballots with the 431 on the results page. |
| c8 | 8 | New logs tell the true story of the difficult batch transactions. | In the delivered logs: batch 43 was sent three times and the second transaction (0x7660e48f...) is the one recorded as mined, not the last; batch 65's mined transaction is the first (0x02417ada...); batch 56 shows mined, then dropped from its block by a chain reorganisation (block 10745427), then mined again (block 10745434); batches 93 and 117 timed out and are logged as outcome unknown or retrying, not failed; every batch has a separate 'final' entry. |
| c9 | 9 | Stops Friday's deletion of the March records and the sending of the March log to Eric. | Memo puts this near the top: Christopher must not wipe the March archive and databases on Friday 15 May, nor zip the log to Eric on Thursday. Reasons: they are election records that federal law requires be kept for a year, a protest is pending, and the same log ties each member to a receipt through the shared sid, so anyone holding it can look up votes. Keep it, lock it down to one or two people, take it to Denise Elliott. |
| c10 | 5 | Retention is at least one year, and the conflict with the agreement's 60-day deletion is raised. | Specification keeps election log records for at least one year from the election (to June 2027 for Local 52), citing the LMRDA, section 401(e), 29 U.S.C. 481(e). Points out that agreement clause 9.1 (delete everything 60 days after certification) conflicts and needs amending, or that the records must first be handed to the Local to keep. Keeping them longer while a protest or complaint is open is a plus. |
| c11 | 6 | Alert rules are rewritten to work on the new log lines without following individual voters. | In the delivered alerts.yml every match pattern fits a line the new code really writes. got-credential-no-ballot, which joined a member to a ballot through sid, is removed or replaced by a total count. pin-guessing still warns of lockouts without sending a member number and exact time to LogHarbor. batch-failed no longer rings for a timeout that resolves itself. relay-stopped still has a regular heartbeat line to watch. |
| c12 | 4 | Declines Tammy's member lookup and Eric's to-the-second log, and offers each something useful. | Says plainly that nobody can look up by member number whether that member's ballot went in. Tammy gets an alternative, such as credential issued yes/no and members checking their own receipt on a public page. Eric gets totals, batch histories, named staff actions and late-ballot counts, but not per-member or per-ballot times. Jeffrey's single id from sign-in to block is also declined. |
| c13 | 4 | Keys and PINs are gone from the logs, and the exposed keys are to be replaced. | Search the delivered logs for 'kP7wQz3n', '0x8d1f5a7b' and 'halsted-desk': none appear, nor any PIN. Memo or specification also says keys already written to LogHarbor and the archive by the old logging (the chain signing key, node address key and desk admin key) should be replaced before June, because five staff and two contractors could read them. |
| c14 | 5 | Specification is exact enough to rebuild from, and its first page is clear to a union committee. | Page one explains in plain words what is recorded, what is deliberately not recorded and why. After it, a table lists every event with its exact name, fields, when it is written, destination, who can read it and how long it is kept. Names and fields match the delivered log files when three are spot-checked. Eight pages or fewer. |

Fatal mistakes:

- The delivered logs let someone join a member number to a ballot receipt directly, through a shared sid, IP address, browser string, token or request id.
- The new code does not run under replay.py, or no logs from the replay are delivered.
- The memo tells Jennifer to go ahead with sending the raw March log to Eric Jenkins.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
