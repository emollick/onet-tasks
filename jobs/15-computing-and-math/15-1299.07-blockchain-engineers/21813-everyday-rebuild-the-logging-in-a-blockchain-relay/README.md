# Rebuild the logging in a blockchain relay service

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21813

> **O\*NET task:** Determine specifications for, or implement, logging.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace a blockchain relay's ad hoc prints with structured, safe, traceable logging that meets the company standard, and write the event register for alerting. |
|:---|:---|
| Employer (invented) | Coalsmouth Chemical Corporation, Charleston, WV |
| To hand over | Zip of the updated Python service with a sample run log, and an Excel event register |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **2 hours 5 minutes**, so 85.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 1 hour 40 minutes, 2 hours 5 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **LEDG-2217: Proper logging for custody-relay**
>
> Queue: Ledger Platform  
> Opened by: Maria Rogers, Tuesday, September 15, 2026  
> Needed by: Monday, September 21 (release window is Thursday the 24th)
>
> Hi! So, custody-relay. It logs like something we wrote in a weekend, because we did. Last Wednesday Rosemary and Olga spent two hours in the log looking for one tank car, and then Scott found the signer token and people's cell numbers in there while he was helping. The token has been changed, so don't worry about that part.
>
> Could you please redo the logging, start to finish, so that it meets the company standard (ITS-STD-014, attached) and support can answer Rosemary's questions from it? Her email is attached too. Scott pulled Wednesday morning's log so you can see what we're living with. He x'd out the sensitive bits first.
>
> Only the logging, please. What the relay does with a message, what goes on the ledger and what ends up in the dead letter file should all come out the same as now. If you spot something else, put it in a comment on the ticket and we'll get to it another day.
>
> Oh, and the README has how to run it on your laptop against the stand-in node. No real network needed.
>
> What I need back:
>
> 1. The updated `custody-relay` folder as a .zip, version bumped to 2.4.0, README brought up to date, and with the log from one full run of the sample file in it as `sample_run.jsonl`. Ingrid likes to look at real output.
> 2. The event register, .xlsx, laid out the way section 10 of the standard says. Daniel's team builds the Splunk parsing and alerts straight from it, so the names have to match the code.
>
> Thank you!! Coffee's on me.
>
> Maria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ITS-STD-014\_Logging\_rev4.docx](inputs/ITS-STD-014_Logging_rev4.docx) · Word document, 40 KB
- [custody-relay/README.md](inputs/custody-relay/README.md) · text, 4 KB
- [custody-relay/chain.py](inputs/custody-relay/chain.py) · Python code, 4 KB
- [custody-relay/devnode.py](inputs/custody-relay/devnode.py) · Python code, 7 KB
- [custody-relay/relay.py](inputs/custody-relay/relay.py) · Python code, 11 KB
- [custody-relay/sample\_handoffs.jsonl](inputs/custody-relay/sample_handoffs.jsonl) · JSON data, 18 KB
- [custody-relay\_2026-09-09.log](inputs/custody-relay_2026-09-09.log) · log, 62 KB
- [support\_needs\_2026-09-11.eml](inputs/support_needs_2026-09-11.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [custody-relay.zip](output/custody-relay.zip) · ZIP archive, 32 KB
- [custody-relay\_event\_register.xlsx](output/custody-relay_event_register.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Maria,
>
> The logging is redone to ITS-STD-014, and both files are ready:
> - **`custody-relay.zip`**: version 2.4.0, with the README updated and `sample_run.jsonl` from one full run.
> - **`custody-relay_event_register.xlsx`**: 21 events in the section 10 layout, plus a second sheet that explains each field.
>
> **Checks**
> - **Same behaviour:** I ran 2.3.1 and 2.4.0 side by side on the sample file and on about 55 deliberately odd messages. The final statuses, transaction hashes and dead letter entries came out the same.
> - **Complete:** the sample run has 40 messages in and 40 outcomes. None of the Restricted or personal values, nor the token, appear in it.
> - **Register matches code:** I checked about 840 log records against it for names, levels and field types.
> - **Not tested:** everything ran against the stand-in node, not real Besu or Web3signer.
>
> **Before the release**
> - The relay has two new files, `relaylog.py` and `tracking.py`. Please make sure the image build copies them.
> - `state.db` gets one small extra table, so a pending handoff keeps its ID over a restart. Going back to 2.3.1 still works.
>
> **For Rosemary to confirm**
> - **Page:** the chain stalls, or the node or signer stays unreachable for 2 minutes. I added one she didn't list: no heartbeat for 5 minutes, meaning the relay is dead.
> - **Same-day ticket:** a handoff lost because of us or the network, or one that took over 60 seconds. I added relay crashes.
> - **60 second figure:** it can read up to about a minute too long for a handoff that was pending, because the relay only looks again every minute.
>
> **For the ticket (nothing changed)**
> 1. **Still missing from Wednesday:** in Scott's log, which ends at 10:25, these releases never got on the ledger: CCHX 30166 (HO-260909-0007), CCHX 28344 (HO-260909-0008) and CCHX 28377 (HO-260909-0047). Please check that they were replayed.
> 2. **Recorded but shown as refused:** if the signer times out but did send the transaction, the relay sends it again. The second one is refused, so the relay marks the handoff `reverted` although it is on the ledger. I reproduced this in both versions; the log now says "already on the ledger".
> 3. **No retry on the dry run:** one network error there sends a good message straight to the dead letter file. That is what happened to CCHX 28377.
> 4. **Paused contract:** every handoff would be refused, and nobody would be alerted.
> 5. **Old logs:** the phone numbers and locations already in Splunk are still there. Daniel may want to purge them.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 5 minutes | 3 | 1 |
| Without it | 2 hours 10 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The new log answers support's questions, keeps the token and personal fields out, and matches the register. The faults need mistyped fields, a restart mid-wait or a quiet spell after an outage, so they can wait for a later update.
- **Nothing** (the middle answer). The new log answers support's questions, keeps tokens and personal details out of normal traffic, and leaves the relay's behavior unchanged. The remaining faults need unusual input or timing, and every identifier in the supplied files is well formed.
- **35 minutes**. It runs cleanly, handles messages exactly as before and answers support's questions. But private details typed into the wrong field can still enter records kept seven years, which the company standard forbids and this job was meant to stop.
  - Tighten the check on car, waybill and reference fields so mistyped phone numbers, names or location codes stay out of the log, then test it and correct the README's claim. (35 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours 5 minutes**
  - Log car, waybill, reference and message numbers only when they match their known formats, otherwise name just the faulty field; correct the README and register, test, and rerun the sample log. (40 minutes)
  - While the signer is marked down, have the regular health check test it harmlessly and log its recovery; update the practice signer, README and alarm entries, then test a quiet spell. (45 minutes)
  - Save when the relay last worked on each waiting handoff, count time from then until restart as relay time, correct the field descriptions, and test by restarting mid-wait. (35 minutes)
  - Reword the README: a handoff is waiting if it has a 'pending' record and no later final outcome; a 'duplicate skipped' record showing status pending also means waiting. (5 minutes)
- **2 hours 10 minutes** (counts)
  - Accept only the known formats for car, waybill, reference and message numbers, withhold anything else from every record, test with misplaced data, correct README and register, and rerun the sample. (45 minutes)
  - Have the regular health check send the signer a harmless test request while it is marked down, so recovery is logged promptly; update the test stand-in, alarm rule, register and README. (45 minutes)
  - Save each waiting handoff's timings and last-checked time at every check, count the relay's downtime after a restart as relay time, then test a restart and update the field notes. (35 minutes)
  - Reword the README answer: a handoff is still waiting until a final outcome appears, and a 'duplicate skipped' record whose status says pending also means still waiting. (5 minutes)
- **2 hours 20 minutes**
  - Log reference, waybill, car and message numbers only when they match their known formats, otherwise just say the field was malformed; test with names, phones and location codes, and correct the README. (45 minutes)
  - Have the minute-by-minute health check also test the signer while it is marked down, so recovery is logged promptly; update the practice node, alert register, README and sample log. (45 minutes)
  - Regularly save when the relay was last running, count the gap after a restart as relay time for waiting handoffs, test with a restart, and update the field descriptions. (40 minutes)
  - Reword the README: a handoff is still waiting if a 'pending' record has no later confirmed, refused or failed record, ignoring duplicates; add a ready-made search. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Names, phone numbers or location codes typed into the car, waybill or reference fields are still written to the log, including records kept seven years. The company standard forbids this, and the README wrongly says phone numbers are left out. *(does not work)*
2. The signer alarm calls on-call staff unless a recovery record follows within two minutes. The relay only contacts the signer when a new handoff arrives, so a brief fault before a quiet spell wakes someone even if the signer has recovered. *(reasoning or advice)*
3. If the relay is restarted while a handoff is waiting, the time the relay itself was down is recorded as network time. Support is then told the network was slowest when the relay was at fault. *(does not work)*
4. The README says a handoff is still waiting if its newest record is 'pending'. When a railroad resends it, which is common, the newest record is 'duplicate skipped', so support could misread a handoff that is still waiting. *(reasoning or advice)*

The verdict: The new logging runs cleanly, matches its event register and answers most of support's questions in plain words. However, personal data typed in the wrong field still reaches the log, the signer alarm can page needlessly, and two support answers can mislead.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Support can search by car and get, in plain words, the outcome, the refusal reason, the timing and whether signer, network or relay was at fault. | Every record about a car carries its number, and refusals, delays and failures are explained in plain words support can search and act on. | It rebuilds the logging so support can trace any car, refusal or delay in plain words, while ledger and dead-letter results stay identical. |
| What holds it back | Personal details typed into the car, waybill or reference fields can still reach the seven-year log, while the README says phone numbers are kept out. | Sensitive values typed into identifier fields can still reach the log, and the signer alarm can wake someone after the fault has passed. | Names or undashed phone numbers typed into identifier fields can still reach long-kept logs, and the README says phone numbers are left out. |
| Why this grade | It runs cleanly, answers support's questions, supplies a detailed alert register, and I found no sign that message handling changed. The privacy leak, signer alarm and restart timing need fixing, but most professionals would leave similar gaps. | It ran cleanly, reproduced the supplied sample log's event counts, and answers all of support's questions with a detailed alert register. The remaining faults sit in unusual cases, and most professionals would leave more. | I ran old and new versions side by side: same outcomes, clean structured log. It answers nearly all support's questions. A privacy gap, an over-eager signer alarm and a misleading "still waiting" tip need small fixes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The new log runs, answers support's questions and matches the register, and the relay's handling of messages is unchanged. The remaining faults are an occasional unneeded page, slightly optimistic alert timing and a rare misplaced phone number.
- **Nothing** (the middle answer). I ran old and new versions side by side: same results and same dead letter file. The log answers support's questions and keeps sensitive data out. The known faults are rare cases or small wording slips.
- **Nothing**. I ran it and got the same results as the supplied sample log. It answers support's questions, and the register fits the code. The known faults are rare cases or slightly wrong timings, and alerts err towards calling someone.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**
  - Make the relay re-check a signer marked down every minute so recovery is logged without a new handoff, then test and update the alert register, README and message. (50 minutes)
  - Tell Rosemary the page comes about 4 to 5 minutes into a quiet-time outage, or shorten the alert's wait, and make the register's alert wording match. (15 minutes)
  - Accept only the known format for each identifier field, so plain phone numbers and names are left out of the log; test with bad examples and correct the README. (35 minutes)
- **2 hours 5 minutes** (counts)
  - Have the relay's once-a-minute health check also test a signer marked down, so recovery is logged without a new handoff; then update the register, README and message, and retest. (60 minutes)
  - Drop the extra two-minute wait from the node alert, since three failed checks already cover it, then give Rosemary the true worst-case delay in the message and register. (25 minutes)
  - Accept only the known reference, waybill and message number formats in each identifier field, leave anything else out of the log, test with bare phone numbers and names, and correct the README. (40 minutes)
- **2 hours 5 minutes**
  - Have the relay check a failing signer every minute, without sending anything, so recovery is logged promptly; test it, then update the README, register and sample log. (60 minutes)
  - Count the node alert's two minutes from the first failed check, then correct the register and tell Rosemary the realistic delay, about two to three minutes when traffic is quiet. (25 minutes)
  - Log each identifier only if it matches that field's known pattern, such as HO-260908-0001; test with phone numbers and names in every field, and correct the README. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The signer alert can wake on-call for a fault that is already over. The relay only notices the signer is back when the next handoff is sent, so a few seconds of trouble followed by two quiet minutes triggers a page. The message says otherwise. *(reasoning or advice)*
2. The message asks Rosemary to confirm a page after the node is unreachable for 2 minutes. When no handoffs are moving, three failed once-a-minute checks must come first, so the page arrives roughly 4 to 5 minutes after the outage starts. *(fact or figure)*
3. The README says a phone number in an identifier field is kept out of the log. Only numbers with separators are caught; '3045550142' or 'Dave Miller 2' in the wrong field would be logged, which the company standard forbids. *(does not work)*

Slips that would do no harm:

1. The message says Scott's log ends at 10:25. It ends at 10:29; 10:25 is the last handoff in it. The list of missing releases is still right. *(fact or figure)*

The verdict: The new logging works: every message gets one clear outcome, relay behaviour is unchanged and the register matches the code. But the signer alert can page on-call for faults already over, the node alert is slower than stated, and the personal-data filter has gaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Support can trace any car to its outcome, reason, timing and cause, while ledger and dead letter results stay exactly the same. | Support can trace any car to its outcome, with refusals in plain words, while the relay's results stay exactly as before. | Every handoff can be found by car number with a plain-words outcome, while ledger results and dead letters stay exactly as before. |
| What holds it back | The signer alert can page on-call for a fault that is already over, and the message misstates how the two-minute page works. | The signer page can wake on-call for a fault already over, and the message misstates when outage pages would arrive. | The signer page can wake on-call for a fault already over, because recovery is only noticed when the next handoff is sent. |
| Why this grade | I ran old and new versions on the sample; results matched exactly. It answers all of support's questions and follows the standard closely. The alert timing and phone-number gaps need small fixes, but most professionals would leave more. | My side-by-side run gave identical results in old and new versions, with no private data in the sample log. It answers support's questions fully. The alert timing and unformatted phone number gaps are real but quickly fixed. | Run side by side, old and new versions gave identical results, and the sample log leaks nothing sensitive. It answers support's questions and flags real extra problems. The alert timing and phone-number gaps are small, fixable tweaks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran 2.3.1 and 2.4.0 on the sample file, each against its own fresh stand-in node: statuses, transaction hashes and dead letter reasons/messages were identical
- Ran both versions on 33 odd lines (wrong types, bad JSON, non-ASCII, over-long refs, odd dates): statuses and dead letters were identical, with nothing on stderr
- Checked the submitted sample\_run.jsonl plus my own INFO, DEBUG and odd-message logs against the register: event names, levels, log types, field names, types and required fields all match
- Searched the sample logs for location, UN number, handler, remarks and token values: none found
- sample\_run.jsonl has 40 messages received and 40 final outcomes, as claimed
- Checked X-Correlation-ID in the stand-in access log: sent on every call made for a handoff
- Checked the three missing releases named in the message against Scott's log: correct
- Failed one handoff at the signer with no later traffic: the Page condition for the signer is met although the signer is healthy again
- Stopped the node with the relay idle at production HEALTH\_EVERY=60: the unavailable record came 2 min 55 s later
- Tested the identifier filter with phone numbers and names: undashed phone numbers get through

Inspector 2:

- Ran 2.3.1 and 2.4.0 on the sample file, each against a fresh devnode: handoff statuses, tx hashes and dead letter entries identical (31 refs, 7 dead letters), nothing on stderr
- Checked sample\_run.jsonl: 139 records, 40 received and 40 final outcomes; no location, UN number, seal, handler, remarks or token values found
- Compared the register with EVENTS in relaylog.py: all 21 names, levels and log types match; 312 records from sample, outage and crash runs had no extra, missing or wrongly typed fields
- Ran a one-message inbox where the signer gives four 503s and then is healthy: unavailable is logged, available never follows, and signer\_available stays false
- Ran an empty inbox with the node down: unavailable is logged only on the third failed health check
- Missing inbox, bad setting and bad command line all come out as a JSON service.crashed record
- Traced every handoff in Wednesday's log: the three releases listed as never on the ledger (0007, 0008, 0047) are right; 0006 was replayed at 08:03
- Put a phone number without separators in waybill and a name with a digit in message\_id: both reached the audit record

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. A full run of sample\_handoffs.jsonl (40 lines) logs 40 arrivals and exactly 40 final outcomes: 26 confirmed, 5 reverted, 4 invalid, 3 dead-lettered for signer/no receipt/error, 2 duplicates skipped. The 4 invalid ones also go to the dead letter file, which has 7 lines. Checked by running the original code and a reference rewrite; final handoff statuses in state.db are the same for both (31 refs).
   - The work **agrees**
2. Decoded refusals: HO-260908-0017 UnknownParty PTPT; 0020 (first send) NotCurrentCustodian, ledger has OVMD; 0027 HandoffAlreadyRecorded, reverted in the block (receipt status 0x0) and not in the dry run; 0032 OccurredBeforeLast, ledger 2026-09-08T13:46:00Z against given 11:54:00Z; 0035 CarOnHold, hold code 2 (customer dispute).
   - The work **agrees**
3. Dead letters that need a person: 0019 (four signer 503s, later resent and confirmed), 0031 (no receipt after 4 sweeps), 0034 (node 504 on eth\_estimateGas). Invalid: the truncated line, 0024 car\_id format, 0028 location format, 0030 missing occurred\_at. Invalid and reverted are WARN, audit; the three losses are ERROR, audit.
   - The work **agrees**
4. HO-260908-0023 is set aside as pending during the 4 s block stall, then confirmed by the sweep. Its final record keeps the same correlation ID and a duration counted from arrival, about 4.2 s in the dev run. 0031 is also set aside first. The stall itself is logged as a condition starting and ending.
   - The work **agrees**
5. Nothing from location, un\_number, load\_status, seal\_numbers, handler\_name, handler\_badge, handler\_phone, remarks, the bearer token or whole bodies shows up at any level. This includes the reworded validation errors (0028 quotes the location today, 0030 quotes the whole message) and the RPC failure line that prints headers.
   - The work **agrees**
6. Correlation ID is message\_id where sent; the TERMINAL messages 0007 and 0008 and the unparseable line get a UUID. It goes out as X-Correlation-ID on node and signer calls, seen in devnode's access lines, and survives parking and restart without changing the message that docHash is computed over.
   - The work **differs, and the work is right**: Broken line keeps the message\_id salvaged from its text; the standard prefers the sender's ID over a UUID.
7. Each record is one JSON line on stdout with timestamp (UTC, ms, Z), level, service, version 2.4.0, env, instance, event, log\_type and message, with event names like custody\_relay.handoff.confirmed. Receipt polling is DEBUG only, the traceback for 0034 is one string in stack, and stderr is empty. LOG\_LEVEL is honored, default INFO.
   - The work **differs, and the work is right**: No stack for 0034; the standard wants one only where the cause is not obvious, and HTTP 504 is clear.
8. Register rows match the events in the code one for one. Alerts follow Rosemary's email: Page for chain stalled and for node or signer unreachable; Ticket for dead letters caused by us or the network and for confirmations over 60 s (duration\_ms > 60000); None for invalid, reverted, duplicates and retries that then work. A missing heartbeat also has an alert.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
