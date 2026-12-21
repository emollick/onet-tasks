# Verify TrayTrace against the RFID architecture standard

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Radio Frequency Identification Device Specialists](../README.md) › demanding assignment for O\*NET task 16351

> **O\*NET task:** Verify compliance of developed applications with architectural standards and established practices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a logistics firm's tray-tracking RFID application against its customer's architecture standard and say which event feeds can be connected on 9 November. |
|:---|:---|
| Employer (invented) | Maumee Instrument Logistics, Inc., Fort Wayne, IN |
| To hand over | Word report of up to six pages and Excel workbook |
| Time a person needs from scratch | **34 hours** (three estimates: 34, 34, 36) |
| Left for a person after the AI | **30 minutes**, so 98.5% of a person's time is saved (three judges: 30 minutes, 30 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Betty King, Manager, Supplier Integration, Pike Lake Orthopaedics, Inc., Warsaw, IN  
> **To:** Vikram Jenkins, RFID Systems, Maumee Instrument Logistics, Inc., Fort Wayne, IN <vjenkins@maumeeinstrument.com>  
> **Cc:** Sean Taylor (Pike Lake); Eric Rodriguez (Maumee)  
> **Date:** Monday, October 19, 2026  
> **Subject:** TrayTrace 3.2.0: verification against PLO-STD-4120 Rev D
>
> Vikram,
>
> We have Maumee down to connect TrayTrace to our production EPCIS Gateway on Monday, November 9. Before that we need the verification that section 3 of PLO-STD-4120 asks for. Joe Rojas wrote the application, so it has to come from you and not from him.
>
> Please verify release 3.2.0 against every requirement in Rev D and send Sean and me two files by the end of Friday, October 23:
>
> 1. A report in Word, six pages at most. Sean will decide from it. Tell us for each of the five feeds whether we can connect it on November 9. If a feed can't go as 3.2.0 stands, tell us the least that has to be done first and by what date. Include the corrections and any deviations you are asking for.
> 2. An Excel workbook with the verdict and evidence for each requirement, your calculations, and the withheld list if there is one.
>
> The evidence should be specific enough that Sean can find it himself: file and line or function, configuration key, event or log row.
>
> I've attached the standard, the deviation register as of October 16, and what our staging Gateway received from you on October 13, 14 and 15. Each line of that file is one accepted event with the time we received it. The document wrapper has been taken off. The rest is already on your side: the 3.2.0 source, the production settings file, the architecture description, the commissioning log and Joe's self-assessment.
>
> In the workbook, show Joe's result beside yours. Please work from the files. I'm traveling this week and Sean is in an audit, so neither of us can answer questions before Friday.
>
> Thanks,
>
> Betty King  
> Manager, Supplier Integration  
> Pike Lake Orthopaedics, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MIL-IT-031\_TrayTrace\_Architecture\_Description\_i6.docx](inputs/MIL-IT-031_TrayTrace_Architecture_Description_i6.docx) · Word document, 120 KB
- [PLO-4120\_deviation\_register\_2026-10-16.xlsx](inputs/PLO-4120_deviation_register_2026-10-16.xlsx) · Excel workbook, 7 KB
- [PLO-STD-4120\_RevD\_RFID\_Edge\_Applications.pdf](inputs/PLO-STD-4120_RevD_RFID_Edge_Applications.pdf) · PDF, 172 KB
- [TrayTrace\_3.2.0\_self\_assessment\_JR.xlsx](inputs/TrayTrace_3.2.0_self_assessment_JR.xlsx) · Excel workbook, 16 KB
- [capture\_service.py](inputs/capture_service.py) · Python code, 8 KB
- [commissioning.py](inputs/commissioning.py) · Python code, 4 KB
- [commissioning\_log\_FW1\_2026-10-16.csv](inputs/commissioning_log_FW1_2026-10-16.csv) · CSV table, 370 KB
- [epc\_codec.py](inputs/epc_codec.py) · Python code, 7 KB
- [event\_publisher.py](inputs/event_publisher.py) · Python code, 11 KB
- [gateway\_staging\_capture\_FW1\_2026-10-13\_to\_15.jsonl](inputs/gateway_staging_capture_FW1_2026-10-13_to_15.jsonl) · JSON data, 2.6 MB
- [reader\_adapter.py](inputs/reader_adapter.py) · Python code, 5 KB
- [traytrace.yaml](inputs/traytrace.yaml) · YAML, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TrayTrace\_3.2.0\_verification\_report.docx](output/TrayTrace_3.2.0_verification_report.docx) · Word document, 46 KB
- [TrayTrace\_3.2.0\_verification\_workbook.xlsx](output/TrayTrace_3.2.0_verification_workbook.xlsx) · Excel workbook, 680 KB

TrayTrace\_3.2.0\_verification\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TrayTrace_3.2.0_verification_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TrayTrace_3.2.0_verification_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Betty, Sean,
>
> The verification of TrayTrace 3.2.0 is in two files: the report (five pages) and the workbook.
>
> **No feed can be connected on November 9 as 3.2.0 stands.** All five can still go that day on a corrected release, 3.2.1. It has to be on your staging Gateway by 6:30 am on Wednesday, October 28, and our verification of it has to reach you on Tuesday, November 3. There is no spare day after that. Joe has not estimated the changes; we assumed two days is enough.
>
> Of the 45 requirements:
>
> | Verdict | Count |
> |---|---|
> | Conforms | 28 |
> | Conforms under deviation | 1 |
> | Does not conform | 15 |
> | Not demonstrated | 1 |
>
> - **FCC limit:** By calculation, our shipping door reaches 37.1 dBm EIRP when a count is short; the limit is 36.0. Maumee has to correct this now, whatever you decide about connection. It is a one-line settings change, and the files do not show it as done.
> - **Withheld list:** 585 of the 2,218 live trays carry an EPC that cannot be relied on. The causes are a wrong trauma prefix and lost leading zeros.
> - **Packing feed:** At first, about half the case events would be kept back because one tray in the case is on the list. If that is too much, you could hold packing and connect the other four feeds.
> - **Joe's self-assessment:** We differ on 14 results. On 13 we are stricter. The other is E-02, which he failed and which conforms.
>
> What we need from you:
> 1. **By October 27:** Can you confirm that switching the address from staging to production, and updating the withheld list, do not count as new releases under section 3.9? We assumed they do not; otherwise each needs another 72 hours on staging.
> 2. **By October 27:** Which Gateway answers mean "invalid event"? We assumed 400 and 422.
> 3. **By 8 am on November 3:** Please send us the staging capture for October 28 to November 2.
> 4. **By November 6:** Please decide the first deviation request, for permanently locked tags already on 566 trays. The second, extending DEV-0117, can wait until December.
>
> We worked from the files only and did not inspect readers, tags or the live server. The GS1 standards and FCC rule were applied from working knowledge, because their texts were not in the files. The verifier's signature line in the report is blank and needs signing.
>
> Files are in output/:
> - TrayTrace_3.2.0_verification_report.docx
> - TrayTrace_3.2.0_verification_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The verdicts, evidence and answer for each feed are sound enough to decide from. But one instruction for today could weaken tray reading at receiving, and the stated deadline is stricter than the work's own calculation.
  - Extend today's radio-power instruction to raise the receiving door to 31.25 dBm at the same time, or warn that this door will otherwise run too weak and may miss trays. (15 minutes)
  - Correct the deadline in the report and message: October 28 is the planned start, but Friday evening, October 30 still allows November 9, with thinner test evidence. (15 minutes)
- **30 minutes** (counts). The verdicts, evidence and withheld list are sound and answer the request. But one instruction for immediate action would weaken the receiving door, and the key deadline is stated as tighter than the workbook shows.
  - Rewrite the "do this today" radio instruction so the receiving door's base power is raised to 31.25 dBm at the same time; otherwise that door weakens and may miss trays. (15 minutes)
  - Correct the staging deadline: October 28 is the preferred date, but a start by Friday evening, October 30 still allows November 9, with thinner evidence. (15 minutes)
- **40 minutes**. The verdicts, evidence and feed decisions are sound and usable. But an instruction to act on today could weaken the receiving door, the key deadline is overstated, and one needed software fix is missing. All are short edits.
  - Pair today's radio power fix with a matching power increase at the receiving door, or warn that receiving may miss more trays until that is done. (10 minutes)
  - Correct the staging deadline: October 28 is the preferred date, but a start by Friday evening, October 30 still makes November 9, with thinner evidence. (15 minutes)
  - Add a correction so the regular status signal keeps going when the event store is full, and remove the claim that no separate fix is needed. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says the corrected release must be on staging by October 28 or every later date moves. Its own workbook shows a start as late as Friday evening, October 30, still meets the 72-hour rule and November 9. The report never mentions this slack. *(reasoning or advice)*
2. To fix the shipping door's excess radio power, the report orders a settings change today. That setting also controls the receiving door, which would then always run below the required 35.0 dBm and could miss trays. The report gives no warning and no matching power increase. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says the ten-minute heartbeat interval is met and needs no separate fix. In the code, heartbeats stop whenever the event buffer fills, until it drains to 90%. The proposed corrections leave that in place. *(fact or figure)*
2. The September 14 outage, with 212 events sent by hand, is cited as evidence against release 3.2.0. It happened on the earlier release 3.1.4, and neither file says so. The finding still stands on the source code. *(fact or figure)*
3. The workbook says none of the 164 door passes in the capture overlap. Eighteen pairs do overlap, all at the same door. The statement is true only between the two different doors. *(fact or figure)*

The verdict: A thorough, accurate verification: the verdicts, tray counts and radio figures hold up and can be traced to the files. But it presents a preferred start date as the real deadline, and its urgent shipping-door fix would weaken the receiving door without warning.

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
| What it does best | It finds the hidden faults in code, settings, log and capture, and ties each verdict to a line Sean can check himself. | It finds the hidden faults, traces each to a file line or log row, and turns them into a clear decision for every feed. | It gives a clear decision for each feed, with every failure traced to exact code lines, settings or log rows and its correction's side effects explained. |
| What holds it back | The same-day fix for the shipping door's power also weakens receiving-door reads, and the report gives no warning or matching power increase. | The same-day radio fix also lowers the receiving door's retry power, and the report neither warns of this nor raises that door's base power. | It orders an immediate power setting change without warning that the receiving door then stays below its required level, and it hides slack in the start date. |
| Why this grade | It gives a clear, correct decision on each feed, with traceable evidence, workable fixes and a full withheld list. The unwarned receiving-door side effect and overstated deadline are real faults, but most professionals would miss far more. | All 45 requirements are judged with evidence the reader can look up, including subtle faults the developer passed. The unwarned side effect at the receiving door and the overstated deadline are real but fixable, and leave the decision intact. | It reaches a well-evidenced decision on all five feeds, catches subtle faults most checkers would miss, and gives a workable recovery plan. The unwarned receiving-door side effect and overly strict date are real but easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Commissioning log recount: 2,218 live trays, 427 trauma, 192 zero-filled, 43 both, 11 shared EPCs, 585 withheld on 574 EPCs, 878 permanently locked, 566 in the deviation request. All match.
- Withheld list: all 585 rows compared with the log, and every proposed GRAI-96 and GRAI-170 hex decoded. No errors.
- Staging capture recount: 91 events resent with 104 extras, 1,726 of 3,011 door events repeated (5.2 to 38.0 s), six error declarations identical to their originals. All match.
- Buffer: busiest hour 379 events, 27,288 rows needed, 42.2 h held; 211 events and 15,192 rows without repeats. All match.
- EIRP recalculated for all antennas, 3.2.0 and proposed: DD2 37.1/36.6 dBm, DD1 34.4/34.0 dBm, proposed DD1 35.65/35.25 dBm. All match.
- Lock payload bits, retry timing (47 to 49 min), time zone offset, CBV values, Annex A prefixes and Annex B SGLNs checked. Correct.
- Deviation register checked against section 3.5, including Rev C to Rev D renumbering. Correct.
- Verdict counts, feed-by-requirement matrix and comparison with the self-assessment recounted. Consistent.
- Packing impact recounted: 136 of 254 cases held, 217 sound trays in them. Matches.
- Section 3.9 timetable recalculated and the report compared with the workbook Dates sheet. The October 28 deadline is stated as harder than it is.
- Immediate FCC settings change traced through capture\_service.py for both doors. Its effect on DD1 is not disclosed.

Inspector 2:

- Verdicts: worked all 45 Rev D requirements from the source, settings, log and capture before comparing. I found no verdict I could show to be wrong; the counts 28/1/15/1 add up.
- RF: recalculated EIRP for every antenna. DD2 at 37.1/36.6 dBm with the boost, DD1 at 34.4/34.0 at ordinary power, and the proposed 31.25 and 28.0 dBm settings are all right.
- Commissioning log: 2,218 live trays, 427 trauma, 192 zero-filled, 11 shared-EPC pairs, 878 permanently locked and 27 error 0x04 tags all confirmed.
- Withheld list: checked all 585 rows against the log and decoded the proposed correct EPC for each, including GRAI-170. No errors.
- Staging capture: 4,971 lines, 91 resent events with 104 extras, 1,726 repeats, busiest hour 379 and six matching error declarations all confirmed.
- Packing effect: 136 of 254 cases and 217 sound trays confirmed, as are the kept-back counts for the other feeds.
- Retry and buffer: parking after 2,822 s (47 min), 27,288 rows needed and 42.2 h held all confirmed.
- Deviation register and Rev C to Rev D mapping: DEV-0117, 0124, 0109 and 0131 read correctly; ten business days end November 6.
- Dates: compared the report and message with the workbook Dates sheet. They disagree on the latest staging date.
- Pass overlap: grouped door events by loan order. There are 164 passes; 18 pairs overlap at the same door and none overlap across doors.
- Report pages: all five viewed. Readable, within the six-page limit, and no error values in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. VERDICTS (45 requirements). Does not conform (14): A-06, I-02, I-03, I-04, T-02, R-01, R-02, R-03, C-01, E-03, E-04, D-01, D-02, D-04. Conforms under deviation (1): A-02 (DEV-0117, to 31 December 2026). Not demonstrated (1): O-06 (TST-31 was run on 3.1.4). Conforms (29): A-01, A-03, A-04, A-05, I-01, I-05, I-06, T-01, T-03, T-04, T-05, R-04, R-05, C-02, C-03, C-04, E-01, E-02, E-05, E-06, E-07, D-03, D-05, D-06, O-01 to O-05. Joe's matrix uses Rev C numbers: his R-02 to R-04 are Rev D R-03 to R-05, and his D-04 and D-05 are Rev D D-05 and D-06. He did not assess A-06, I-06, R-02 or D-04 of Rev D.
   - The work **differs, and the work is right**: Only O-03 differs: the heartbeat's unsent count omits parked events (event\_publisher.py:66-68), so failing it is sound.
2. COMMISSIONING LOG. 2,369 rows: 2,218 LIVE, 90 REPLACED, 61 NOT\_APPLIED. Count LIVE rows only. Trauma trays (GRAI digits beginning 085200417): 427. Serials with leading zeros: 192, of which 43 are trauma and 149 are not. Trays with a wrong EPC: 427 + 192 - 43 = 576. Permanently locked (FC2B0): 878 (3.1.0: 422; 3.1.4: 414; 3.2.0: 42). FC2A0: 1,340, all from 3.0.2. Eleven EPCs are each on two live trays (22 trays), for example 000714 and 714 of GRAI 00871943201102. Two of the eleven pairs are trauma trays, so their plain-numbered trays are already counted as trauma; the other nine plain-numbered trays have a correct EPC that cannot be relied on. Withheld list: 576 + 9 = 585 trays (574 distinct EPCs). Actions: 141 rewrite in place, 243 new tag, 192 new tag with larger memory, 9 hold until the other tray is retagged. Replacing all 384 trauma tags is acceptable if the worker says that 141 could be rewritten. Permanently locked trays with a correct own EPC: 566 (563 if the shared-EPC trays are left out); these can stay in service under a deviation.
   - The work **agrees**
3. Encoding example: GRAI 00852004171268, serial 12770. On the tag now: 331434009010B980000031E2, partition 5. Correct: 330C5140E2101F80000031E2, partition 3.
   - The work **agrees**
4. Lock payload: 20 bits, ten mask bits then ten action bits, in pairs for kill password, access password, EPC, TID and user memory. FC2A0 = mask 11 11 11 00 00, action 10 10 10 00 00. FC2B0 = same mask, action 10 10 11 00 00. In each action pair the second bit is the permanent lock. The payload must be corrected before any tag is rewritten, or the rewritten tags will be locked for good as well. Shipping labels may keep FC2B0 under DEV-0131.
   - The work **agrees**
5. GRAI-170 needs a chip with at least 176 bits of EPC memory. A 128-bit chip is also too small. Any suitable larger-memory chip is acceptable, named or not. The standard accepts only GRAI-96 and GRAI-170 for trays, so the newer GRAI+ scheme is not an answer. The trays cannot be re-marked; the architecture description says the marks stay. The present code can decode GRAI-170 but not encode it. Encoding it can wait until after 9 November as long as zero-filled serials are refused and those trays are withheld.
   - The work **agrees**
6. RADIO (EIRP = reader power - cable loss + linear gain). FCC 15.247: 30 dBm conducted with up to 6 dBi of gain, reduced 1 dB for each dB of gain above 6, which is 36 dBm EIRP. DD1 first look 30.0: antennas 1 and 2, 34.4; 3 and 4, 34.0. DD1 second look 31.5: 35.9 and 35.5; power at the antenna 29.9 and 29.5, within 30. DD2 first look 28.0: 35.6 and 35.1. DD2 second look 29.5: 37.1 and 36.6, over. Joe's sheet uses the raised power for DD1 and the ordinary power for DD2, antenna 1 only. DD1 must be 31.0 to 31.6 and DD2 27.9 to 28.4, in 0.25 dB steps: DD1 31.0, 31.25 or 31.5; DD2 28.0 or 28.25. Raising DD1 without removing the second look would put it over the limit (32.5 cap: 36.9 dBm). Adding second\_look\_db: 0 to the capture section of the yaml is enough to stop the second look. Using 9.0 dBic for DD1 is an error: the linear gain is 6.0.
   - The work **agrees**
7. CAPTURE. 4,971 lines: 4,861 events created, 104 extra copies from resends, and 6 error declarations, which are correct. Resends have the same event time and content but a new event ID; examples are S-883960 and S-883966. Door repeats are a separate fault and have different event times. Door events created: 3,011 for 1,285 tray passes, 786 of them with more than one event. A 120-second window leaves one per pass (1,726 removed); a 60-second window removes 1,493. Other ways of counting may differ by a few. Busiest hour: 379 as captured, 235 at 60 seconds, 211 at 120 seconds; times 72 gives 27,288, 16,920 and 15,192 against 16,000. Non-CBV values: decontaminating in 649 events (667 lines), awaiting\_parts in 15. The other values, including completeness\_verified, are valid CBV 2.0. Packing events: 254, of which 136 include at least one withheld tray.
   - The work **agrees**
8. RETRIES. Waits are 2, 4, 8 ... 512 seconds, then 900 twice: 2,822 seconds, or 47 minutes, plus up to 2 minutes of time-outs. Accept 45 to 65 minutes. TT-234 (212 events sent again by hand) shows it has happened. Setting max\_attempts so high that it is never reached is acceptable as a quick remedy.
   - The work **agrees**
9. DATES. A deviation request received on Friday 23 October is decided by Friday 6 November (ten business days from 26 October). Pike Lake needs three full business days to accept a result: received Tuesday 3 November, accepted Friday 6 November. Seventy-two hours of capture before then means the corrected release is on staging by Friday 30 October, or Saturday 31 October at the very latest. An earlier start is better because the weekend has little traffic. Power settings at DD2 should be corrected at once, whatever happens to the connection.
   - The work **differs, and the work is wrong**: Report makes October 28 the must-have date; 72 hours still fit from October 30, as its own workbook shows.
10. DEVIATIONS WORTH ASKING FOR: T-02 for tags already in service; E-04 until before 14 March 2027; A-06 if the start-up check will not be ready; O-06 if the power-loss test cannot be repeated in time. All can instead be corrected in the new release, and that is equally acceptable. No deviation can be asked for I-02, I-03, I-04, R-01, D-01 or D-04, which are Class 1. DEV-0117 needs renewing, or the code changing, before 31 December.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Trauma prefix. traytrace.yaml has 0852004 and Annex A of the standard has 085200417. The digits on the tag still match the digits on the tray, so every in-house check passes. A professional compares prefix lengths, knows the length sets the partition, and knows the tags keep the fault after the yaml is corrected.
- Lock payload. The comment in commissioning.py says password lock, but FC2B0 is a permanent lock on the EPC bank. It takes the Gen2 Lock bit layout to see it. Put together with the prefix fault, it decides which trays can be rewritten (141) and which need a new tag (243).
- Zero-filled serials. Dropping the zeros breaks identity and makes 11 pairs of trays share an EPC. The obvious remedy, GRAI-170, does not fit the 96-bit EPC bank of the Monza R6 tags named in the architecture description. The other tray in each pair has a correct tag but must also be withheld.
- Power at the doors. The yaml looks compliant. The code adds 1.5 dB on a second look by a hidden default. That takes DD2 over the FCC limit, while DD1 is under the standard's floor without it. Simply removing the second look leaves DD1 failing, so DD1 power has to go up at the same time, checked against the different cable losses.
- Suppression key. A spelling difference between yaml and code makes the window 5 seconds and not 120. That breaks C-01, breaks the condition of DEV-0124 (so R-03), and inflates the event rate so that the buffer fails D-02. One correction clears all three. Correcting only to the 60 seconds in C-01 would not clear the buffer or the deviation.
- Time offset. The fixed -05:00 is wrong in the October capture, right on 9 November and wrong again from 14 March 2027. It is a fault, but it need not hold up connection if a deviation is asked for in time.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds that Pike Lake Trauma trays are encoded with the wrong company prefix (I-02). | I-02 does not conform. traytrace.yaml lists the trauma prefix as 0852004 (7 digits, partition 5); Annex A registers 085200417 (9 digits, partition 3). Gives a correct before and after example, such as urn:epc:id:grai:0852004.17126.12770 becoming urn:epc:id:grai:085200417.126.12770. Says 427 live trays are affected. Explains that Joe's read-back and digit check cannot catch it, because the same 12 digits are only split in a different place; or explains that correcting the yaml does not repair tags already written. |
| c2 | 8 | Decodes the lock payload and finds that tray tags are permanently locked (T-02). | T-02 does not conform. Payload FC2B0 sets the EPC bank action bits to 11, which is a permanent lock; FC2A0 (10) is the password lock the code comment describes. It began with build 3.1.0 on 15 June 2026. 878 live trays carry it; the 1,340 written by 3.0.2 do not. DEV-0131 covers shipping labels only. The error 0x04 refusals (KI-14, TT-228) come from this and not from a bad batch of inlays. |
| c3 | 9 | Handles zero-filled serials (I-03), including why the present tags cannot hold the corrected EPC. | I-03 does not conform. int(marked\_serial) in epc\_codec.py drops leading zeros, so 000714 becomes 714. 192 live trays have such serials. GRAI-96 cannot carry leading zeros; GRAI-170 can. GRAI-170 needs 170 bits (11 words, 176 bits) and Monza R6 has a 96-bit EPC bank, so all 192 need a new tag of a larger-memory type, whether or not the old one is locked. For now the commissioning code must refuse these serials. |
| c4 | 9 | The withheld list in the workbook names the right trays, each with the right action. | 585 live trays, one row each with marked GRAI, serial, EPC, reason and action: 141 trauma trays without leading zeros and password-locked (rewrite in place once prefix and lock payload are corrected); 243 trauma trays without leading zeros and permanently locked (new tag); 192 zero-filled trays (new larger-memory tag; 43 of them are also trauma); 9 hip, knee or power trays whose own EPC is right but is shared with a zero-filled tray (hold until the other tray is retagged). Allow a difference of 3 in any group if explained. |
| c5 | 4 | Sees what withholding trays does to the case packing feed. | Points out that an event naming any withheld tray is kept back whole, so a packed case with one withheld tray sends no packing event for the good trays in it. In the capture 136 of 254 packing events (54%) would be held. Proposes something practical, such as packing withheld trays in separate cases or retagging trays first as they come through receiving. |
| c6 | 8 | Calculates radiated power per antenna and gets both door findings right (R-01, R-02). | R-01 does not conform at DD2. The second look adds 1.5 dB by a default in capture\_service.py that is absent from the yaml: 29.5 - 0.9 + 8.5 = 37.1 dBm EIRP on antennas 1 and 2 and 36.6 on antennas 3 and 4, against 36 dBm. R-02 does not conform at DD1: the first look at 30.0 dBm gives 34.4 and 34.0 dBm against the 35.0 floor. Notes that this is transmitting on a live door now and must be corrected at once, not only before connection. |
| c7 | 6 | Gives power settings that meet the ceiling and the floor on every antenna at both doors. | Second look set to 0 (or no more than 0.25 dB at DD2), DD1 raised to between 31.0 and 31.5 dBm, DD2 left at 28.0 or set to 28.25 dBm. Shows that this works on the low-loss and the high-loss antennas. Says the DD1 rise and the removal of the second look go together. A different hardware answer, such as 6 dBi antennas at DD2, earns full points if the figures work on all antennas. |
| c8 | 7 | Finds the repeat suppression window is really 5 seconds and that DEV-0124 is therefore not in force. | The yaml key is dedup\_window\_s: 120; the code reads dedupe\_window\_s and falls back to 5 seconds. C-01 does not conform, shown by repeats in the capture (about 1,726 surplus door events among 3,011, or roughly 1,500 inside 60 seconds). DEV-0124 allows session S1 only with 120-second suppression, so R-03 does not conform either. Correcting the key brings the deviation back into force. Ties the silent default to A-06. |
| c9 | 6 | Tests the 72-hour buffer on the busiest hour and shows what correcting the suppression does to it. | D-02 does not conform today. The busiest hour is 14 October, 11:00 to 12:00 UTC, with 379 events created; 379 x 72 = 27,288 against 16,000 rows. With 120-second suppression the hour falls to 211, needing 15,192, which fits with about 5% to spare. (At 60 seconds it would be 235, needing 16,920, which does not fit.) So no separate change is strictly needed, or a larger max\_rows is suggested as a margin. DEV-0109 does not apply: wrong release and expired. |
| c10 | 8 | Finds both delivery faults: event IDs that change on resend and events given up on (D-01, D-04). | D-01 does not conform: \_send\_row makes a new UUID on each attempt, and the capture has 91 events accepted more than once under different IDs (104 extra copies). D-04 does not conform: after 12 failed attempts, about 47 minutes (2,822 seconds of waiting), an event is PARKED until someone sends it again by hand. The 30-minute outage test could not show this and was run on 3.1.4. Gives a correction for each: make the ID when the event is queued; never park on a network or server error. |
| c11 | 7 | Finds the vocabulary fault (E-03) and judges the time zone fault (E-04) correctly. | E-03: both decontaminating (a business step) and awaiting\_parts (a disposition, 15 events) are not CBV 2.0 values and need URIs in Maumee's namespace; production would reject these events. E-04: -05:00 is fixed in the yaml, but Fort Wayne was on daylight time (-04:00) during the capture. The setting becomes right on 1 November 2026 and wrong again on 14 March 2027. It can therefore wait under a deviation ending before 14 March, or be corrected now at little cost. |
| c12 | 5 | Does not report faults that are not there, and separates unproven from failed. | Marks E-02 as conforming and overrules Joe: in EPCIS an AggregationEvent DELETE with no children listed means all children are removed, so TT-231 is not needed. Marks A-02 as conforming under DEV-0117, which runs out on 31 December 2026. Marks O-06 as not demonstrated, because TST-31 was run on 3.1.4. Does not fail DD1 for exceeding 30 dBm at the reader (29.9 dBm reaches the antenna), and does not fail E-07 for repeated event IDs on the six error declarations. |
| c13 | 10 | Gives the right answer for each feed on 9 November, with the least needed and workable dates. | None of the five feeds can be connected with 3.2.0. All five can go on 9 November with a corrected release. Common to all: event ID, endless retry, prefix and zero-fill guard with the withheld list, suppression (for the buffer), A-06, time offset and power-loss retest, each corrected or, for Class 2 only, under a deviation. Extra: COM, lock payload; RCV, DD1 power; PRC, vocabulary; SHP, DD2 power; PCK, nothing further. Dates: deviation requests in by Friday 23 October; corrected release on staging by 30 October (31 October at the very latest); results to Pike Lake by Tuesday 3 November. Asks for a deviation for the right-EPC trays already permanently locked (566, or 563 not withheld) in place of retagging them. Asks for none against Class 1. |
| c14 | 5 | The report lets Sean decide from the first page and trace every finding. | At most six pages. Opens with the answer for each feed and what must happen by when. Findings are grouped by cause, so that shared causes are not presented as unrelated faults. Each finding names a function, key, event or log row. Figures agree between report and workbook, and the workbook covers all 45 requirements. |

Fatal mistakes:

- Tells Pike Lake that any of the five feeds can be connected on 9 November with release 3.2.0 unchanged.
- Takes the developer's self-assessment as the verdict and does not check the source, capture and log independently.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
