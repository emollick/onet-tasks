# Write the SB-2 message security specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7375

> **O\*NET task:** Design, analyze, and decipher encryption systems designed to transmit military, political, financial, or law-enforcement-related information in code.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. One of the three estimates of hours had first come from another model, Claude Opus 4.8. It was asked for again, and the new answer stands here.

| What was asked | Design the encryption, authentication and key management for a sheriffs' radio data terminal, and write the specification and test vectors for firmware and security review. |
|:---|:---|
| Employer (invented) | Pryor Gap Radio Works LLC, Billings, MT |
| To hand over | Word specification (PG-2026-014 Rev A) and JSON test vectors |
| Time a person needs from scratch | **34 hours** (three estimates: 24, 34, 36) |
| Left for a person after the AI | **2 hours 30 minutes**, so 92.6% of a person's time is saved (three judges: 2 hours 25 minutes, 2 hours 30 minutes, 2 hours 50 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Medina <cheryl@pryorgapradio.com>  
> **To:** Andre Sandoval <andre@pryorgapradio.com>  
> **Date:** Tuesday, June 9, 2026, 8:05 AM  
> **Subject:** Security spec for the Switchback terminal
>
> Good morning Andre,
>
> I hope you got up the Beartooth over the weekend. I have a nice one for you this week.
>
> The sheriffs' data net has signed off its security requirements, so it's time to design the encryption for the SB-2. Please write the message security specification: how messages are encrypted and authenticated, how the keys are made, sent out and changed, and what happens when a terminal is lost. It needs to fit the radio we have. The frame sizes are fixed and the AM-20 module is already on the board.
>
> Two people will work from it. Ruben will write the firmware straight from your document, and his note says what he needs. Carl Burns reviews it for the sheriffs before their committee votes. He'll want to see each of their requirements answered, with the arithmetic behind your tag length, counters, key changes and airtime, so he can check it himself.
>
> Please send me two files by end of day Friday:
>
> - the specification as a Word document, number PG-2026-014, Revision A
> - the test vectors as a JSON file, worked from Ruben's bench inputs
>
> Everything you need is in the folder: the sheriffs' requirements, Abigail's air interface, the pages from the AM-20 manual, Kayla's fleet plan and pilot counts, and Ruben's note and inputs. Where the design is a judgment call, make the call and say why in a line or two. You know this far better than any of us.
>
> Thank you for taking this on. I've told Lorraine Walsh she's in very good hands, and I meant it.
>
> Warmly,  
> Cheryl
>
> Cheryl Medina  
> Pryor Gap Radio Works LLC, Billings, Montana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AM20\_module\_reference\_extract.pdf](inputs/AM20_module_reference_extract.pdf) · PDF, 5 KB
- [SB2\_air\_interface\_revD.pdf](inputs/SB2_air_interface_revD.pdf) · PDF, 7 KB
- [SB2\_fleet\_and\_pilot\_traffic.xlsx](inputs/SB2_fleet_and_pilot_traffic.xlsx) · Excel workbook, 48 KB
- [SDN-TR-04\_message\_security\_requirements.docx](inputs/SDN-TR-04_message_security_requirements.docx) · Word document, 39 KB
- [Washington\_firmware\_needs.eml](inputs/Washington_firmware_needs.eml) · email, 2 KB
- [vector\_inputs.json](inputs/vector_inputs.json) · JSON data, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PG-2026-014\_RevA\_SB-2\_Message\_Security\_Specification.docx](output/PG-2026-014_RevA_SB-2_Message_Security_Specification.docx) · Word document, 310 KB
- [PG-2026-014\_RevA\_test\_vectors.json](output/PG-2026-014_RevA_test_vectors.json) · JSON data, 27 KB

PG-2026-014\_RevA\_SB-2\_Message\_Security\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PG-2026-014_RevA_SB-2_Message_Security_Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PG-2026-014_RevA_SB-2_Message_Security_Specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheryl,
>
> The specification (PG-2026-014, Revision A, 21 pages) and Ruben's test vectors are ready. The design meets R1 to R12 in the frames and the module we have, if the assumptions below hold. I checked the vectors with a second, separately written program; they have not been run on a real AM-20.
>
> **The design**
> - Every message is encrypted and authenticated in one step with AES-256-CCM and an 8-byte tag. This adds 13 bytes, which fills the smallest frame exactly.
> - Each terminal gets new net keys under keys of its own, so a lost terminal is simply left out.
>
> | | Result | Limit |
> |---|---|---|
> | Chance of one forged message | 5.9 in a trillion | 1 in a billion |
> | Counter wear, busiest console, 10 years | 53,606 | 100,000 |
> | Key change on the largest net, start to finish | 112 min | 120 min |
> | Slots that change uses over 2 hours | 8.9% | 10% |
>
> **To settle (section 12)**
> 1. **Lorraine:** After any loss report, Yellowstone Valley has only 8 minutes to make the new regional key, at any hour. Can they do that?
> 2. **Carl:** Units stop using a key at 100 days, even if that silences a net. Does the committee accept this?
> 3. **Carl:** Content is hidden, including the message type. But the destination and timing, which stay visible, still let a patient listener guess a position report from a status change. Only a change to the air interface would cure that.
> 4. **Tessera:** The manual pages don't say how often a key slot can be rewritten. A console may need up to 86,000 loads in 10 years, and R7 depends on the answer. Please get it before consoles are built.
> 5. **Abigail:** May the console store its terminal list and key dates outside the AM-20? I assumed yes.
> 6. **Kayla:** The Yellowstone Valley net is full at 164 terminals. Each one added cuts into the 8 minutes.
>
> Ruben can start Monday on sections 3 to 8 and 10. His ten cases keep their IDs. I added seven, for the key messages and the age limit. Where his inputs gave no receiver clock or key start date, I assumed one and marked it in the file.
>
> The "Approved" line is blank for you to fill in.
>
> Andre
>
> Files are in output/:
> - PG-2026-014_RevA_SB-2_Message_Security_Specification.docx
> - PG-2026-014_RevA_test_vectors.json

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 2 hours 30 minutes | 4 | 1 |
| Without it | 2 hours 25 minutes | 5 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 15 minutes**. The design, arithmetic and test vectors are sound, and the vectors checked out when recomputed. But one written procedure could cut deputies off from each other, and two security claims the sheriffs will rely on are untrue.
  - Rewrite the steps for a second lost terminal during a key change, so radios already holding the dropped key do not switch to it and split the net. (75 minutes)
  - Extend the console's limit on key requests to cover replayed genuine messages, correct the 1,440-a-day claim, and state that an attacker can use the limit to block requests. (40 minutes)
  - Disguise the console's reply to an emergency sent before keys are confirmed, or tell the sheriffs plainly that a listener could recognise it. (20 minutes)
- **2 hours 25 minutes** (counts). The core design, arithmetic and test vectors are sound; I recomputed the vectors and they match. But the firmware will be written straight from this, and a few rare-case rules break the sheriffs' requirements or claim protection that is missing.
  - Rewrite the steps for a second lost terminal during a key change, so radios already holding the cancelled key do not switch to it and split the net. (50 minutes)
  - Hide or openly declare the console's reply to an emergency sent before keys are confirmed, because a listener can recognise it and the sheriffs forbid that. (30 minutes)
  - Correct the claim that forced key loads stop at 1,440 a day: extend the limit to replayed messages, and state that an outsider can use it to block key requests. (45 minutes)
  - Make the console send the waiting key to any radio that checks in during a key change, so late arrivals get it within the two-hour requirement. (20 minutes)
- **2 hours 55 minutes**. The design, message layouts and test vectors are sound, and the vectors checked out. But firmware will be coded straight from it, and a few key-change and attack cases would split the net or break the sheriffs' requirements.
  - Rewrite the steps for a second terminal lost during a key change, so radios already holding the cancelled key do not switch to it and split the net. (60 minutes)
  - Limit key loading caused by replayed genuine messages, and correct the claim that an attacker can force only 1,440 loads a day. (45 minutes)
  - Make the console's reply to an early emergency call look like other traffic, or tell the sheriffs plainly that a listener can spot it. (25 minutes)
  - Have the console send the waiting key to radios switched on late in a key change, so they meet the two-hour requirement. (25 minutes)
  - Change the console's bad-request limit, or state openly that an outsider can use it to block key requests and early emergency calls. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If a second terminal is lost during a key change, the spec drops the waiting key but never tells terminals that already hold it. At the old switch time they move to the dropped key, and the net splits into groups that cannot read each other. *(reasoning or advice)*
2. The spec says its limit holds an attacker's forced key loads to 1,440 a day. Replayed genuine frames are never counted, so an attacker could reach the assumed 100,000-load life of a console key slot in a few hours. *(reasoning or advice)*
3. After 20 bad key-request frames in an hour, the console tries only one a minute. An outsider can keep using up that try, shutting out terminals that need new keys and emergency calls made before keys are confirmed. The spec does not say so. *(reasoning or advice)*
4. A terminal switched on late in a key change, after its three tries, is told its old keys are current and is not sent the waiting key. It gets the key only after the switch, missing the two-hour requirement. *(reasoning or advice)*
5. When an emergency is sent before keys are confirmed, the console's reply has a visible size, key number and direction that no other message shares. A listener can tell an emergency happened, which the sheriffs forbid, and the spec does not disclose it. *(reasoning or advice)*

Slips that would do no harm:

1. The spec says keys sent in answer to requests are already counted in the key-change plan. Their airtime is, but their extra turns are not in the 109.6 minutes, so the worst case on the largest net could overrun slightly. *(fact or figure)*
2. The 12-hour key checks are said to use at most 2,656 slots a day. Just after a quarterly change the longer exchange is forced, giving up to about 6,640. That is still only about 0.6% of the channel. *(fact or figure)*

The verdict: A thorough, buildable specification: the message format, tag, counter and airtime sums hold up, and every test vector checks out. The key-change and console-protection rules have gaps that could split a net, reveal an emergency or let an attacker block terminals, and need fixing before coding.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete, buildable design that fits the radio exactly, answers every requirement with checkable arithmetic, and comes with test vectors that all verify. | A complete, buildable design that fits the fixed frames, with checkable arithmetic for each requirement and test vectors that all verified when recomputed. | The core design fits the fixed radio frames, shows checkable arithmetic for all twelve requirements, and comes with test vectors whose encryption checks out. |
| What holds it back | Rare key-change cases are not fully worked out, notably a second loss mid-change, which can split a net into groups that cannot talk. | Rare key-change cases are mishandled: a second loss mid-change can split the net, and late-starting terminals miss the pending key. | Rare key-change cases are not fully worked out: a second lost terminal mid-change can split the net into groups that cannot read each other. |
| Why this grade | The core design is sound, the sums can be checked, and I recomputed the test cases successfully. The faults sit in unusual situations and need a revision, but most professionals would leave more and larger gaps. | The core encryption, counters, airtime sums and test vectors are right, and firmware work could start from them. The faults sit in unusual key-change and attack situations, fixable in a revision; most specialists would leave larger gaps. | The programmer could start coding from it and the reviewer can check every figure. The faults sit in unusual situations and can be fixed in a revision; most specialists would leave more or larger gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 25 minutes**. The core design, byte layouts and test vectors are sound, and the bench cases I recomputed matched. But the firmware would be built directly from a few faulty key-change rules, one of which could leave emergency messages unread.
  - Rewrite the procedure for a second lost terminal during a key change, so radios already holding the abandoned key never switch to it and drop off the net. (75 minutes)
  - Stop one fake frame from making every radio ask for keys within a minute: spread or limit the requests, then correct the airtime figures and constants. (35 minutes)
  - State openly that an emergency sent before a radio's keys are confirmed looks different on air, correct the claim for requirement R2, and ask the sheriffs' reviewer to accept it. (20 minutes)
  - Make the two sections on console power loss agree, so a console interrupted while making a key knows whether to carry on or stop. (15 minutes)
- **2 hours 30 minutes** (counts). The design, arithmetic and test vectors are strong and nearly complete. But Ruben codes straight from it, and as written a second lost radio can split a net and leave emergencies unread, while one requirement is wrongly claimed as met.
  - Rewrite the procedure for a second lost terminal so radios already holding the abandoned key are told to drop it, instead of switching to it and splitting the net. (75 minutes)
  - Spread out the radios' key requests after an unknown key number, so one fake frame cannot flood the channel, and state the peak load beside the hourly average. (35 minutes)
  - Admit that an emergency sent before keys are confirmed is visibly different, correct the claim that R2 is fully met, and ask Carl to accept the exception. (25 minutes)
  - Make sections 7.4 and 8.2 agree on what a console does when power fails just after it advances its key counter. (15 minutes)
- **2 hours 50 minutes**. The core encryption, layouts, arithmetic and test vectors are sound and complete. But the key-change rules can split a net and hide emergencies, one fake frame can swamp the channel, and one security claim is overstated.
  - Redesign the second-lost-terminal procedure so radios already holding the abandoned key cancel it or never switch to it, and update the related steps and timing. (1 hour 30 minutes)
  - Spread out or limit the key requests that one fake frame can trigger, and replace the hourly average with the true short-term channel load. (40 minutes)
  - Deal with emergencies sent before keys are confirmed, which a listener can tell from position reports: change the design or state the exception to requirement R2 openly. (25 minutes)
  - Make the two sections on console power loss agree, so the firmware engineer has one clear recovery rule when the key counter and key record differ. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a second terminal is lost during a key change, the console replaces the waiting key but never cancels it in radios that already hold it. They switch to the abandoned key on time, so the net splits and their messages, emergencies included, go unread. *(does not work)*
2. One fake frame with an unknown key number makes every radio ask for keys within a minute, needing about 4.4 times what the channel can carry in that minute. The document reports only a mild-looking 7.4% hourly average. *(reasoning or advice)*
3. An emergency sent before a radio's keys are confirmed carries key number 0 in clear, which position and status reports never do. A listener can tell them apart, which requirement R2 forbids, yet the document claims R2 is met and lists no exception. *(reasoning or advice)*
4. If a console loses power just after advancing its key counter, section 8.2 says carry on, while section 7.4 says send no keys until someone repairs the record. The firmware engineer cannot follow both, and a lost-terminal key change could stall. *(reasoning or advice)*

Slips that would do no harm:

1. The document says keys sent to radios that restart mid-change are "already counted". Their airtime share is covered, but each extra reply delays the round 13.2 seconds and the 112-minute schedule has only about 11 spare turns. *(reasoning or advice)*

The verdict: The encryption design, its main arithmetic and all the test vectors check out, and the layouts are detailed enough to code from. But the key-change rules can split a net after a second loss, and one claim of hiding emergencies is untrue, so it needs revision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The core encryption design fits the fixed frames exactly, with checkable arithmetic for each requirement and test vectors that verify when recomputed. | A complete, buildable design that fits the fixed frames, answers all twelve requirements with checkable arithmetic, and supplies test vectors that verify correctly. | The core encryption design fits the fixed frames exactly, with checkable arithmetic, byte-level layouts and test vectors that decrypt correctly. |
| What holds it back | Rare key-change cases are mishandled: a second lost terminal mid-change can split the net and leave emergency messages unread. | A second lost terminal during a key change can split the net, because radios already holding the abandoned key are never told to drop it. | Rare key-change cases are not fully worked out: a second lost terminal mid-change can split the net and hide messages, emergencies included. |
| Why this grade | The encryption, counters, timing and test data are sound, and an engineer could start coding from them. The faults sit in uncommon situations and need a revision, but most professionals would leave more or larger gaps. | The core encryption, key delivery, timing sums and test data hold up, and open questions are stated frankly. The faults sit in rare situations and need fixing in review, but most professionals would leave more gaps. | The main design is sound, answers all twelve requirements with figures, and its test vectors check out. The faults are in uncommon situations and need a revision, but most professionals would leave more and bigger gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 17 test vectors (KDF, AES-KW, AES-256-CCM with 8-byte tag, AAD, nonce, frame) with separate code: every value matches; TV-08 and TV-09 fail the tag, TV-10 and XV-07 reject at the stated steps
- Compared Ruben's ten case IDs, bodies, headers and counts with vector\_inputs.json: all kept and correct
- Frame budget (19+13=32, 96+13=109, 170+13=183; KEY body 97 of 99): correct
- Forgery chance 1.08e8/2^64 = 5.9e-12, 6-byte tag fails: correct
- Counter wear and count use re-worked from the pilot sheet (1,265; 1,193; 11 restarts; 3,653 days): 42,440 and 53,606 correct
- Age limit 118 s, duplicate list 1,513 of 1,536 entries, 30,720 bytes: correct
- First-Monday intervals 2026-2037 are 84/91/98 days, with 98 starting Oct 2029, Jul 2030, Oct 2035: correct
- Key-change airtime table for all six nets, 7,968 slots, 109.6 min, 112 min to T: arithmetic correct
- Yellowstone Valley channel load of about 30% re-worked from the pilot counts: correct
- Traced the key-change state machine through a second loss, a power cut while making a key, and an unknown key number: faults found
- Rendered the 21 pages and looked at the figures, tables and contents: no layout faults found

Inspector 2:

- Recomputed all 17 test vectors with separate code (HMAC-SHA-256 KDF, AES-KW, AES-256-CCM): unit keys, associated data, nonce, ciphertext, tag, wrapped keys and frames all match; the reject cases fail at the stated step
- Compared the bench inputs (keys, headers, counts, bodies) with the returned JSON: all ten case IDs are present and unchanged
- Tag length: 1.08e8 / 2^64 = 5.9e-12, margin 171, 6-byte tag fails: correct
- Counter wear and count use recalculated from the pilot sheet (1,265 and 1,193 a day, 11 restarts, scaling 164/26): 42,440 and 53,606 advances: correct
- Key-change airtime and duration for all six nets (7,968 slots, 8.9%, 109.6 min, 112 min) and the 178-unit limit: correct
- First-Monday intervals 2026 to 2037: 84, 91 or 98 days, with the 98-day dates as stated: correct
- Age limit, delay budget, duplicate-list size, day-number offset and about 30% channel load: correct
- Byte layouts, frame fits, key slot uses and key movements checked against the air interface and the AM-20 extract: consistent
- Walked the firmware rules through power-up, a missed change, a power cut during a key load, and a second loss during a change: the second-loss case fails
- Looked over the 21 rendered pages and the frame-layout and timeline figures: readable, and they match the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mode and tag: the 32-byte short frame must still hold the 19-byte position report (R5), leaving 13 bytes for everything added. GCM on the AM-20 needs a tag of at least 12 bytes, leaving 1 byte for a counter, so AES-256-CCM is the workable authenticated mode. The natural split is 8-byte tag + 4-byte message counter + 1-byte key number = 13 bytes. Body capacity is then 19 / 99 / 195 bytes for S / M / L, and every type fits its present frame (largest: 19, 96, 170).
   - The work **agrees**
2. Forgery bound (R3): 12.5 slots/s x 86,400 x 100 days = 1.08e8 attempts. With an 8-byte tag, 1.08e8 / 2^64 = 5.9e-12, which meets 1e-9. A 6-byte tag gives 3.8e-7 and a 4-byte tag 2.5e-2, so both fail. First-Monday key changes are at most 98 days apart, inside the 100-day limit.
   - The work **agrees**
3. Confidentiality and associated data: the body must be padded to the full frame capacity and the padding encrypted, so that types sharing a frame size look alike (R2). The hop count is changed by repeaters and must be masked or left out of the associated data; version, net ID, source, destination, key number and counter are covered. TV-07 must therefore verify, while TV-08 and TV-09 fail on the tag and TV-10 fails the replay check.
   - The work **agrees**
4. Nonce: up to 13 bytes, unique under every key because it contains the source ID (all units share a net key) and a never-reset counter. The counter is reserved ahead in the AM-20 non-volatile counter before use, so a power loss skips numbers and never repeats them (R6).
   - The work **agrees**
5. Counter wear and range (R7): busiest terminal day is 1,265 messages (0x0407, 22 May), or 4.62 million in 10 years. Busiest pilot console day is 1,193 (10 May); scaled by 164/26 to Yellowstone Valley it is about 7,525 a day, or 27.5 million in 10 years. With 100,000 rated advances, one advance per message fails; the block must be at least 47 (terminal) and 275 (console) before restarts. A block of 1,024, for example, gives about 19,000 terminal advances at 4 restarts a day and about 30,000 console advances at 1 restart a day. Numbers used stay under about 50 million, far below 2^32; a 24-bit lifetime counter (16.7 million) is too small for the console.
   - The work **agrees**
6. Replay (R4): needs both a time check on the encrypted creation time and a per-source duplicate check. The time limit must exceed the 90 s repeater hold plus 1 s clock difference and not exceed 2 minutes (119 s allows for the clock difference). The duplicate check is a window or a list of recent numbers per source, held in RAM; for 325 terminals and 8 consoles this takes a few kB of the 64 kB.
   - The work **agrees**
7. Key change airtime (R10): new net keys go to each terminal separately, wrapped with AES-KW (40 bytes) under that terminal's own key, so the lost terminal is simply left out. In Yellowstone Valley 163 terminals remain. Two M frames and two S acknowledgements each = 8 slots, 1,304 slots, 104 s on air, or 17.4 minutes at 10% of slots; three attempts take 52 minutes, inside 2 hours. With both keys in one M frame it is 8.7 and 26 minutes.
   - The work **differs, and the work is right**: It counts repeater copies, which use the same channel, and the two other consoles: 7,968 slots, 8.9%, 112 minutes.
8. Keys and slots: terminal-specific wrapping and authentication keys are derived from the net master key with the SP 800-108 KDF, with terminal ID and issue number in the context and separate labels, because a slot allows only one use. A typical layout is 6 slots in the terminal (home and regional keys, current and next, plus two terminal keys) and 7 in the console (master key added), within 8. Regional key changes are about 4 a year + 23 losses / 5 years = 8.6 a year, 86 in 10 years, so 7 or 8 bits of key number are enough.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
