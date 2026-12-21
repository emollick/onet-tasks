# Review SoilDock release against RFID application standard

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › everyday assignment for O\*NET task 16351

> **O\*NET task:** Verify compliance of developed applications with architectural standards and established practices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a new cart-tracking application's code, settings and test records against the company's RFID standard, then complete the review form with findings and a release decision. |
|:---|:---|
| Employer (invented) | Alapaha Linen Service, Valdosta, GA |
| To hand over | Completed conformance review workbook (Excel) |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **25 minutes**, so 94.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Josiah Fernandez  
> **From:** Latoya Martin, Auto-ID Architecture  
> **Date:** Tuesday, March 17, 2026  
> **Re:** Conformance review for SoilDock 2.4.0-rc2 (ACR-2026-07)
>
> Hey Josiah,
>
> Austin sent over the release package for SoilDock at Tifton on Friday, so it's your turn with it. Could you do the conformance review against our RFID application standard (AID-STD-010 Rev 5)?
>
> Please fill in the whole review form: cover, checklist, reader power, findings and decision. I've started the cover for you. The exceptions on file for SoilDock are on the last sheet.
>
> Here's what's in the folder:
>
> - AID-STD-010 Rev 5 (PDF)
> - the blank review form, ACR-2026-07 (Excel)
> - Austin's release notes, with the site acceptance results
> - the code: soildock_edge.py and soildock_publish.py
> - the Tifton production config, soildock.prod.yaml
> - reader settings Joshua pulled on March 12
> - what came across the broker during the March 10 afternoon session
>
> This is a read-through of what Austin submitted. You don't need to run anything, and please don't fix the code yourself. Austin will work straight from your findings sheet, so tell him where each thing is and what it should be instead.
>
> The form goes to me and Alexander for Friday morning's change meeting, and Luz is hoping to go live March 30. If it's not ready, that's fine, just say so on the decision sheet. Leave the Auto-ID Architecture sign-off line blank for me.
>
> Send me back the one completed workbook by end of day Thursday. Call it ACR-2026-07_SoilDock_Review.xlsx.
>
> Thanks much,  
> Latoya  
> latoya.martin@alapahalinen.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACR-2026-07\_SoilDock\_Review\_Form.xlsx](inputs/ACR-2026-07_SoilDock_Review_Form.xlsx) · Excel workbook, 13 KB
- [AID-STD-010\_Rev5\_RFID\_Application\_Standard.pdf](inputs/AID-STD-010_Rev5_RFID_Application_Standard.pdf) · PDF, 225 KB
- [SoilDock\_2.4.0-rc2\_Release\_Notes.docx](inputs/SoilDock_2.4.0-rc2_Release_Notes.docx) · Word document, 39 KB
- [TIF\_reader\_settings\_2026-03-12.json](inputs/TIF_reader_settings_2026-03-12.json) · JSON data, 6 KB
- [soildock.prod.yaml](inputs/soildock.prod.yaml) · YAML, 2 KB
- [soildock\_edge.py](inputs/soildock_edge.py) · Python code, 11 KB
- [soildock\_publish.py](inputs/soildock_publish.py) · Python code, 7 KB
- [uat\_broker\_capture\_2026-03-10pm.jsonl](inputs/uat_broker_capture_2026-03-10pm.jsonl) · JSON data, 142 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ACR-2026-07\_SoilDock\_Review.xlsx](output/ACR-2026-07_SoilDock_Review.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Latoya,
>
> The completed review is ready: **SoilDock 2.4.0-rc2 is not approved.** Three Class A requirements and four Class B requirements are not met, and either count is enough under section 4.4. Two Class C items are also open.
>
> | Finding | Class | What is wrong |
> |---|---|---|
> | F-03 | A | Door 4, antenna ports 1 and 2, radiate 37.5 dBm EIRP. The limit is 36.0. |
> | F-06 | A | Every resend gets a new eventID. This is why cart 31140 showed up three times in test LinenTrak. |
> | F-08 | A | The broker password is in the configuration file. Austin cites EX-2025-014, but it expired February 28. |
> | F-01 | B | The dock light is switched over HTTP straight to the reader, not through alu_device. |
> | F-02 | B | The RSSI floor is fixed in code. |
> | F-05 | B | The time offset is fixed at -05:00. Tifton has been on -04:00 since March 8. |
> | F-07 | B | Events that fail the schema check are dropped instead of going to a dead-letter topic. |
> | F-04, F-09 | C | The tunnel reader's name has a one-digit number, and the log level is DEBUG. |
>
> Read accuracy and the outage tests met the standard. The direct LinenTrak lookup is covered by EX-2025-019 until June 30.
>
> **Two things shouldn't wait for the next build:**
> - **Door 4 power:** turn ports 1 and 2 down to 28.5 dBm or lower. Door 4 was tested at the higher power, so its cart reads need checking again afterward.
> - **Broker password:** change it, because it went out in the release package. The 2.3.1 rollback has to work with the new one.
>
> **For March 30:** Austin needs to correct all seven Class A and B findings, recheck door 4 and repeat the broker outage test before he resubmits.
>
> **Judgment calls for you to check (none changes the decision):**
> - **ARC-02:** I accepted the exception's 2-second timeout condition as met. The code limits the connection to 2 seconds, but not the query itself.
> - **ARC-03:** I passed this one. Individual reads do reach the central log, but I recorded that under LOG-02 (F-09).
> - **LOG-03:** I passed this too, although the queue depth reported during an outage can be up to 5 minutes old.
>
> Valdosta's 2.3.1 wasn't in the package. It's worth asking Austin whether it has the same resend and time offset problems, since it's in production.
>
> I dated the review March 17, so change that if you want another date. Your sign-off line is blank.
>
> Josiah
>
> The workbook is `output/ACR-2026-07_SoilDock_Review.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The "not approved" decision is right and well supported, and the developer gets precise fixes. The misjudged rule on raw reads changes neither: the problem is disclosed, its one-line fix is given, and including it now is suggested.
- **Nothing** (the middle answer). The "not approved" decision is right and well supported, and the developer can work from the findings. One rule is marked too leniently, but the review openly reports that problem and gives its one-word fix.
- **12 minutes**. The \"not approved\" decision is right and the developer's instructions are accurate and specific. One rule is passed despite evidence that it fails, so a required fix is wrongly shown as able to wait.
  - Mark the rule keeping raw tag reads on the local computer as failed, add its finding due before resubmission, and update the decision sheet to five Class B failures. (12 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Mark the raw-reads rule (ARC-03) as failed, add its own finding due before resubmission, and update the decision sheet's Class B count, finding lists and log-level deadline.
- **15 minutes** (counts). Mark the raw-reads rule (ARC-03) as failed, add a finding with the logging fix due before resubmission, and update the decision sheet to five Class B failures.
- **15 minutes**. Mark the raw-reads rule (ARC-03) as failed, add its own finding due before resubmission, and update the linked logging finding and the decision sheet to five Class B failures.

**Confirmed mistakes**

Mistakes that matter:

1. The review passes the rule that raw tag reads stay on the local computer, while noting they reach the central log. It should fail, making five Class B failures, not four, with the fix due before resubmission rather than at the next planned release. *(reasoning or advice)*

The verdict: A thorough, accurate review that rightly refuses the release, with correct power figures and fixes the developer can work from. Its one error is passing the rule on keeping raw tag reads local, so that fix is given too late a deadline.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every serious fault, reaches the right "Not approved" decision, and gives the developer exact line numbers with fixes he can work from directly. | Findings give the developer exact lines, the cause and numbered fixes, including retests and a password change, so he can work straight from the sheet. | Each finding gives the exact line or antenna port, the evidence, and numbered fixes the developer can work from directly. |
| What holds it back | It passes the rule keeping raw tag reads on the local computer while noting they reach the central log, so one Class B failure is missed. | It passes the rule that raw tag reads stay on the local computer, while noting they reach the central log, so one Class B failure is missed. | It passes the rule keeping raw tag reads on the local computer while noting they reach the central log, so that fix is scheduled too late. |
| Why this grade | The decision is right, the power figures check out, and the fixes are specific and workable. One rule is wrongly passed, but the underlying fault is still reported with its one-line fix, and the outcome is unchanged. | The "not approved" decision is right and well proven, catching the over-power antennas, expired exception and duplicate event IDs. One rule is wrongly passed, but the same one-line fix is already listed and the decision is unchanged. | It correctly refuses the release, catching illegal radio power, duplicate event IDs and an expired password exception, with precise fixes. One rule is wrongly passed, but the problem is still reported and the decision does not change. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The "not approved" decision is right and well supported, and the developer gets exact places and fixes. The missed retry-delay fault is subtle and wouldn't change the decision; the Dothan remark is a harmless aside.
- **Nothing** (the middle answer). The "not approved" decision is right and well supported, and the developer gets clear, located fixes. The missed retry flaw only delays some messages, is easy to overlook and leaves the decision unchanged. The Dothan remark affects nothing.
- **Nothing**. The form is complete, the "not approved" decision is right, and each listed problem has a location and workable fix. The missed retry flaw is a narrow case that delays messages, and the Dothan remark changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Mark the retry rule as failed, add a finding telling Austin to reset the wait after each successful send, and update the Class B count and lists in decision and message.
- **25 minutes** (counts). Fail the retry rule on the checklist, add a finding telling Austin to reset the wait after each successful send, and update the decision text and cover message to five Class B failures.
- **25 minutes**. Mark the retry rule as failed, add a finding telling Austin to reset the wait after every successful send, and update the decision sheet and message to five Class B failures.

### Confirmed mistakes

Mistakes that matter:

1. The review passes the retry rule (MSG-04). The code resets its wait only once the whole queue is empty, so a newly failed event can wait up to 300 seconds for its first retry. The standard requires 1 to 5 seconds, and no correction is listed. *(reasoning or advice)*

Slips that would do no harm:

1. Finding F-05 says the fixed -05:00 time offset would also be wrong at the Dothan plant. Dothan is at -05:00 during daylight time, including on the review date, so it would be wrong there only in winter. *(fact or figure)*

The verdict: A thorough, well-evidenced review that correctly refuses the release and gives the developer precise fixes for all nine recorded failures. It misses one flaw in how failed messages are retried, and makes a small time-zone slip about another plant; neither changes the decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Catches the serious failures, including the expired password exception and the over-limit door 4 antennas, with line-level corrections the developer can work from directly. | Reaches the right "not approved" decision, with line-by-line evidence and numbered corrections the developer can work from directly. | Findings give exact line numbers and numbered corrections the developer can work from, and they support a correct "Not approved" decision. |
| What holds it back | It passes the retry rule although the code can make a newly failed event wait up to 300 seconds, so Austin gets no correction for it. | It passes the retry rule although the code can leave a newly failed event waiting up to 300 seconds, so that fix is never requested. | It passes the retry rule although the code can leave a newly failed event waiting up to 300 seconds, so that fault goes unreported. |
| Why this grade | The decision is right and well supported, all 42 requirements carry traceable evidence, and the fixes are specific. One subtle retry fault was missed; most reviewers would miss it too, and it does not change the outcome. | All 42 checks are evidenced, and the excess power, duplicate event IDs and expired password exception are caught with workable fixes. The one missed fault is subtle, many reviewers would miss it, and the decision stands. | It reaches the right decision, catches the expired exception, the excess radio power and the duplicate-event fault, and gives workable fixes. The one missed fault is subtle and would not change the decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- ARC-03 is marked C, although the evidence cell itself says "Single reads do reach the central log because of the DEBUG level." The standard requires raw tag reads to stay on the edge host, so the result should be N with its own Class B finding. Recording it only under LOG-02 (F-09, Class C) gives the fix a due date of "Next planned release" instead of before resubmission. It also understates the Class B count as 4 instead of 5. The overall decision does not change.
  - Dropped: Defensible choice: only Appendix C events are published, LOG-02 specifically covers logged reads, the fault is recorded as F-09, and the message flags the call.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked through all 42 requirements from the standard, code, config, reader export and broker capture before comparing. The same 9 N results (3 Class A, 4 Class B, 2 Class C), 1 X and 2 NA hold up.
- Recalculated all 12 antenna ports: at-antenna power, EIRP and highest allowed setting all match. Only PTL-04 ports 1 and 2 are over, at 37.5 dBm EIRP, and 28.5 dBm is the right ceiling.
- Parsed the 26 broker messages: 3,103 unique items, 10 carts and 7 legacy tags. Cart 31140 was sent three times with three eventIDs, offsets are all -05:00, and 8 events were held in the outage. All as stated.
- Rechecked acceptance totals: 36 of 36 carts, and 11,068 of 11,114 items = 99.59%. Outage was 36 min 22 s. Outbox need is 7,920 events, or 10,368 in the worst case. All correct.
- Checked cited file and line numbers against the code and yaml: they point to the right places.
- Checked exception dates, sites and conditions: EX-2025-014 is expired and EX-2025-019 is open for TIF. The query timeout gap is disclosed as a judgment call.
- Checked the Decision count formulas and the section 4.4 rule: 'Not approved' is correct.
- Compared the form with the blank: no original text was changed, the Architecture sign-off is blank, and the broker password was not copied in.
- Viewed the page images for the Cover, Checklist, Findings and Decision sheets: text is readable and nothing is cut off.
- Ran the publisher's retry loop with a stub broker: the wait is not reset after a successful send unless the whole queue empties.

Inspector 2:

- Reader power: recalculated all 12 ports from the settings export. All values match; only PTL-04 ports 1 and 2 fail, at 37.5 dBm EIRP, and the 28.5 dBm ceiling is right.
- Broker capture: parsed all 26 messages. The 10 carts, 3,103 items with no duplicates, 7 legacy tags and foreign counts on messages 8, 17 and 26 all match the form. Cart 31140 has three eventIDs, and 8 events were raised in the outage.
- Read accuracy: 11,068 of 11,114 is 99.59%, and 36 of 36 carts were read. REL-03 as C is right.
- Outbox capacity: 110 x 72 = 7,920 events, and the worst case of 144 x 72 = 10,368. Both figures are right.
- Line references to the yaml and both Python files: those checked point to the right lines.
- Exceptions: EX-2025-014 is expired, EX-2025-019 is open and covers TIF, and EX-2025-006 covers VLD only. All are handled correctly.
- Decision sheet: the formulas are unchanged. The counts (3 Class A N, 4 Class B N, 42 in total) match the checklist, and Not approved follows from section 4.4.
- Corrections F-01 to F-09: traced against the code. They are workable, and the due dates follow section 4.4.
- Form: no prefilled cell was altered, the architecture sign-off is blank, the password was not copied in, and the file name is right.
- Checklist results: compared all 42 with my own reading of the standard. Only ARC-03 differs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision: Not approved. Three Class A results of N (RDR-01, EVT-04, SEC-01) and four Class B (ARC-01, ARC-04, EVT-02, MSG-05). Section 4.4 calls for Not approved on any Class A N, or on more than three Class B. Class A and B corrections are due before resubmittal, Class C at the next planned release.
   - The work **agrees**
2. Checklist counts over 42 requirements: 30 C, 9 N, 1 X, 2 NA. Class A: 9 C, 3 N, 1 X. Class B: 21 C, 4 N, 2 NA. Class C: 2 N (RDR-06, LOG-02). NA: TAG-04 (not an encoding application) and RDR-08 (no handheld).
   - The work **agrees**
3. RDR-01 N: TIF-SOIL-PTL-04 ports 1 and 2 are at 30.0 - 1.0 + 8.5 = 37.5 dBm EIRP, 1.5 dB over the 36.0 limit; highest allowed setting is 28.5 dBm. Other ports pass: PTL-04 ports 3-4 35.5; PTL-03 ports 1-2 34.8, ports 3-4 34.2; TUN-1 ports 1-3 31.7, port 4 33.2 dBm. All are at or under 30.0 dBm at the antenna. Highest settings allowed: PTL-03 31.2 and 31.8; PTL-04 ports 3-4 29.5; TUN-1 30.8 (all ports; the 30.0 dBm conducted limit governs there).
   - The work **agrees**
4. EVT-04 N: soildock\_publish.py \_send (line 182) makes a new uuid4 on every send attempt and the outbox row has no eventID. The capture shows the 31140 arrival (eventTime 2026-03-10T18:04:49.748Z) three times with three eventIDs. Correction: assign eventID once at creation, store it in the outbox and reuse it on resend.
   - The work **agrees**
5. SEC-01 N: broker password is in soildock.prod.yaml line 61 (broker.password). EX-2025-014 expired February 28, 2026, so it does not cover the release. Correction: read it with vault.get\_secret and change the exposed password. ARC-02 is X: EX-2025-019 is open to June 30, 2026 and its conditions are met (read-only account, v\_cart\_customer only, encrypted, 2 s timeout, dock carries on if the lookup fails).
   - The work **agrees**
6. EVT-02 N: UTC\_OFFSET is fixed at -05:00 (soildock\_publish.py line 26). Daylight time began March 8, 2026, so all March 10 events should show -04:00. UTC eventTime itself is right. Correction: work out the offset from the site time zone for the event time.
   - The work **agrees**
7. Other Class B: ARC-01 N, stack\_light sends HTTPS requests straight to the reader (soildock\_edge.py, requests.put at line 214) instead of alu\_device set\_gpo; ARC-04 N, RSSI\_FLOOR\_DBM = -62 is in code (line 35) though it differs by site; MSG-05 N, submit logs and drops events that fail the schema check (line 135) and no dead-letter topic is configured. Class C advisories: RDR-06 reader name TIF-SOIL-TUN-1 should be TIF-SOIL-TUN-01; LOG-02 production log level is DEBUG (yaml line 89), which logs every read.
   - The work **agrees**
8. Calculated items that conform: REL-03, 36 of 36 carts and 11,068 of 11,114 items = 99.59% (limit 99.5%); MSG-03, 72 h x 110 events/h = 7,920, under the 10,000-event outbox; REL-05, broker outage of 36 min 22 s, and every cart event from it is in the capture.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
