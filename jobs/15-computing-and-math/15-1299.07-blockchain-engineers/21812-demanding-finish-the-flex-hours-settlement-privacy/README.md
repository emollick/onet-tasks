# Finish the Flex Hours settlement privacy protocol

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21812

> **O\*NET task:** Design and verify cryptographic protocols to protect private information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a pilot draft into a finished protocol that lets aggregators check energy credits without seeing customers’ usage, with working code, a public report and a memo. |
|:---|:---|
| Employer (invented) | Vermilion Power & Light Company, Duluth, MN |
| To hand over | Word protocol specification, Python reference code with JSON test vectors, completed Excel report and two-page memo |
| Time a person needs from scratch | **80 hours** (three estimates: 80, 80, 88) |
| Left for a person after the AI | **3 hours 5 minutes**, so 96.1% of a person's time is saved (three judges: 3 hours, 3 hours 5 minutes, 3 hours 40 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Reed <melissa.reed@vermilionpl.com>  
> **Date:** Thursday, May 21, 2026 8:12 AM  
> **Subject:** Fwd: Flex Hours protocol, getting to 1.0
>
> Hi! Forwarding this before I lose it again. Clyde has moved over to the substation project, so the protocol is yours now. I've put everything I could find in the folder (Ebony's extract and posting procedure, Henry's notes, Clyde's draft and code, the tariff, Doris's release practice, the ledger export). The meter keys in there are the retired pilot ones, so use them freely.
>
> What I need from you, by June 5:
>
> 1. The protocol spec, version 1.0, in Word. Graciela's team will write the season 2 chaincode straight from it, so it has to be complete enough that they don't come back with questions. Include why it holds up, for Doris and the Commission staff.
> 2. Reference code in Python 3 that makes and checks a season 2 style settlement, run over all 18 pilot settlements, with test vectors in JSON. Please keep it runnable on a plain machine.
> 3. Joe's Attachment B filled in (same Excel file, it goes public).
> 4. A memo to Brenda, Joe and Doris, two pages at most, Word or PDF. What changes from Clyde's draft, where the pilot stands, and anything they have to decide.
>
> Oh, and Anita's bit is at the bottom of the chain, can you fold that in? Thank you!!
>
> Melissa
>
> ---------- Forwarded message ----------  
> **From:** Brenda Wood <brenda.wood@vermilionpl.com>  
> **Date:** Tuesday, May 19, 2026 4:40 PM  
> **To:** Melissa Reed  
> **Cc:** Joe Reynolds; Anita Walsh
>
> Melissa, I told the Commission we'd open season 2 with a finished protocol and not a pilot draft. Who has it now that Clyde has moved? I'd like to be able to say, in plain words, what an aggregator can check and what nobody can see.
>
> Brenda
>
> > **From:** Anita Walsh <anita.walsh@vermilionpl.com>
> > **Date:** Tuesday, May 19, 2026 2:05 PM
> >
> > While you're at it, I'm closing the pilot books. Could I get the final credit for each event and aggregator, worked out the way 1.0 does it? I'd like to send each aggregator a statement showing its six events, and post the same figures to the pilot ledger before it goes read-only on June 30.
> >
> > Anita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CEUD-07\_release\_practice.pdf](inputs/CEUD-07_release_practice.pdf) · PDF, 3 KB
- [FlexHours\_protocol\_v0.4.docx](inputs/FlexHours_protocol_v0.4.docx) · Word document, 39 KB
- [MDMS-P-118\_reading\_and\_posting.docx](inputs/MDMS-P-118_reading_and_posting.docx) · Word document, 37 KB
- [Rider\_FH\_tariff\_sheets.pdf](inputs/Rider_FH_tariff_sheets.pdf) · PDF, 6 KB
- [mdms\_event\_extract.xlsx](inputs/mdms_event_extract.xlsx) · Excel workbook, 32 KB
- [params\_v0.4.json](inputs/params_v0.4.json) · JSON data, 1 KB
- [pilot\_commit.py](inputs/pilot_commit.py) · Python code, 5 KB
- [pilot\_ledger\_export.jsonl](inputs/pilot_ledger_export.jsonl) · JSON data, 615 KB
- [pilot\_meter\_keys.csv](inputs/pilot_meter_keys.csv) · CSV table, 11 KB
- [platform\_notes\_season2.txt](inputs/platform_notes_season2.txt) · text, 2 KB
- [season\_report\_attachment\_B.xlsx](inputs/season_report_attachment_B.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FlexHours\_protocol\_v1.0.docx](output/FlexHours_protocol_v1.0.docx) · Word document, 140 KB
- [internal\_figures/pilot\_18\_results.csv](output/internal_figures/pilot_18_results.csv) · CSV table, 1 KB
- [internal\_figures/Pilot\_final\_credits\_INTERNAL.xlsx](output/internal_figures/Pilot_final_credits_INTERNAL.xlsx) · Excel workbook, 12 KB
- [Memo\_Flex\_Hours\_1.0.docx](output/Memo_Flex_Hours_1.0.docx) · Word document, 40 KB
- [Privacy\_notice\_pilot\_ledger\_INTERNAL.docx](output/Privacy_notice_pilot_ledger_INTERNAL.docx) · Word document, 39 KB
- [reference\_code/channel.py](output/reference_code/channel.py) · Python code, 11 KB
- [reference\_code/flexhours.py](output/reference_code/flexhours.py) · Python code, 14 KB
- [reference\_code/go\_check/main.go](output/reference_code/go_check/main.go) · GO file, 6 KB
- [reference\_code/headend.py](output/reference_code/headend.py) · Python code, 7 KB
- [reference\_code/make\_vectors.py](output/reference_code/make_vectors.py) · Python code, 12 KB
- [reference\_code/README.md](output/reference_code/README.md) · text, 2 KB
- [reference\_code/run\_pilot.py](output/reference_code/run_pilot.py) · Python code, 8 KB
- [reference\_code/test\_flexhours.py](output/reference_code/test_flexhours.py) · Python code, 10 KB
- [reference\_code/vectors/flexhours\_v1.0\_vectors.json](output/reference_code/vectors/flexhours_v1.0_vectors.json) · JSON data, 807 KB
- [reference\_code/vectors/pilot\_18\_proofs.json](output/reference_code/vectors/pilot_18_proofs.json) · JSON data, 4.4 MB
- [season\_report\_attachment\_B.xlsx](output/season_report_attachment_B.xlsx) · Excel workbook, 8 KB
- [statements\_for\_Anita/DRAFT\_statement\_Harborline.docx](output/statements_for_Anita/DRAFT_statement_Harborline.docx) · Word document, 38 KB
- [statements\_for\_Anita/DRAFT\_statement\_Northbeam.docx](output/statements_for_Anita/DRAFT_statement_Northbeam.docx) · Word document, 38 KB
- [statements\_for\_Anita/DRAFT\_statement\_Twin\_Ports.docx](output/statements_for_Anita/DRAFT_statement_Twin_Ports.docx) · Word document, 38 KB

FlexHours\_protocol\_v1.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FlexHours_protocol_v1.0.docx, page 1" width="300"></a>

Memo\_Flex\_Hours\_1.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Flex_Hours_1.0.docx, page 1" width="300"></a>

Privacy\_notice\_pilot\_ledger\_INTERNAL.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="Privacy_notice_pilot_ledger_INTERNAL.docx, page 1" width="300"></a>

statements\_for\_Anita/DRAFT\_statement\_Harborline.docx:

<a href="preview/4.webp"><img src="preview/4.webp" alt="statements_for_Anita/DRAFT_statement_Harborline.docx, page 1" width="300"></a>

statements\_for\_Anita/DRAFT\_statement\_Northbeam.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="statements_for_Anita/DRAFT_statement_Northbeam.docx, page 1" width="300"></a>

statements\_for\_Anita/DRAFT\_statement\_Twin\_Ports.docx:

<a href="preview/6.webp"><img src="preview/6.webp" alt="statements_for_Anita/DRAFT_statement_Twin_Ports.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Melissa, all four pieces are done, plus Anita's. Version 1.0 is ready for Graciela's team. Working through the pilot also turned up problems that need attention this week.
>
> **First**
> - **Send Doris her notice now.** For 16 pilot customers, anyone holding the ledger can work out one reading or curtailment figure. Separately, the Twin Ports event totals were visible to the other two aggregators and fail the 15/15 test. The practice gives two business days from finding it.
> - **Take `pilot_meter_keys.csv` out of the shared folder.** Those keys are retired, but they still open every pilot reading on the ledger. I used them only to check the ledger against the meter data, and none of the files contain them.
>
> **What the pilot shows**
> - The pilot's settlement checks could have been passed with any total, so Brenda shouldn't describe the pilot as verified. The final readings do match the meter data, and I found no sign of tampering.
> - The pilot underpaid by **\$392.43** (paid \$19,499.06, due \$19,891.49). It let one customer's extra usage reduce the credit for others, which Rider FH doesn't allow.
>
> **Anita**
> - Her workbook has all 18 final credits, but they can't go to aggregators by event or onto the pilot ledger. Set beside the totals already there, they expose a few customers' usage.
> - Northbeam and Twin Ports can each get one season figure. Harborline's correction has to wait. I suggest paying it inside Harborline's first season 2 settlement.
> - Draft statements are ready, but hold them until Doris agrees.
>
> **Attachment B**
> - Everything the Commission requires is in. Beyond that, only baseline and actual for Harborline and Hermantown can be printed.
> - Before filing, Joe should delete his "What we need" tab and the "DRAFT shell" line. I left both in.
>
> **Reference code**
> - All 18 settlements pass under 1.0, and a separate checker in Go agrees. Nothing has run on Fabric yet, so the size and timing figures are estimates for the September test to confirm.
>
> **Before you send things on**
> - The memo, notice and statements have blank date lines. The memo and notice also need a "From".
> - The decisions for Brenda, Joe and Doris are on page 2 of the memo. My assumptions are in section 14 of the spec.
> - Don't pass `internal_figures` on with the code.
>
> Files are in `output/`:
> - FlexHours_protocol_v1.0.docx
> - Memo_Flex_Hours_1.0.docx
> - Privacy_notice_pilot_ledger_INTERNAL.docx
> - season_report_attachment_B.xlsx
> - reference_code/ (start with README.md; test vectors are in vectors/)
> - internal_figures/ (Anita's workbook)
> - statements_for_Anita/

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours**. The design, sums and public table are sound, and the code's tests pass. But programmers will build directly from the specification, and it has a privacy gap, an overstated promise and missing checks that need fixing first.
  - Make the privacy test before each payment total also subtract figures the aggregator already holds, in the specification, code and test cases, so old pilot corrections cannot expose customers. (60 minutes)
  - Hide or openly disclose that a missing reading marked SUBSTITUTE tells an aggregator that customer earned zero credit, and correct the privacy promises in the specification and memo. (25 minutes)
  - Add the missing check to the aggregator's program: compare the customer count with its own list and confirm the list closed before the event notice. (35 minutes)
  - State in the specification that a customer may not appear twice in a readings or credits batch, make the code refuse extra fields and fractional rates, and add test cases. (45 minutes)
  - Correct the memo to tell Joe that Hermantown could show credited savings and credits due instead of actual usage, so he can choose. (15 minutes)
- **3 hours 5 minutes** (counts). The design, figures and public filing are sound, and the supplied tests pass. But programmers will build directly from this specification, and its privacy test misses a real leak while a few rules and promises are incomplete or wrong.
  - Make the privacy test also check what an aggregator could work out from totals it already holds, in the specification, the code and the test cases. (75 minutes)
  - State in the specification that a customer may not appear twice in one batch of readings or credits, and add test cases that catch it. (20 minutes)
  - Correct the promise that nobody can see whether a customer cut back: a 'substitute' reading openly shows zero credit. Hide or disclose this in specification and memo. (20 minutes)
  - Make the aggregator's checking program compare the customer count with its own list and confirm the list closed before notice, as the specification requires. (30 minutes)
  - Make the reference code reject records with unknown fields and rates that are not whole cents, as the specification says, and test it. (25 minutes)
  - Correct the range for the large Twin Ports customer in the privacy notice to 15.6 to 20.3 percent before it goes to the Privacy Officer. (5 minutes)
  - Tell Joe in the memo that Hermantown could instead show baseline, credited curtailment and credits due with actual usage withheld, so he can choose. (10 minutes)
- **3 hours 40 minutes**. The design, pilot figures and public table are sound, and the code's own tests pass. But programmers will build from this, and a privacy safeguard, a privacy promise and the aggregator's check each have a real gap.
  - Make the privacy test before a total is sent also subtract figures the aggregator already holds, in the specification, code and test cases, so Harborline's old-event correction cannot slip through alone. (75 minutes)
  - Stop the shared ledger showing which customers got a substitute reading, and so zero credit, or admit it plainly in the specification and the memo's public wording. (40 minutes)
  - Add the missing aggregator checks to the checking program: customer count against its own list, and list closed before the event notice, with a test for each. (35 minutes)
  - Make specification and code agree: state the ban on repeated customers for readings and credits, reject extra fields and fractional rates in code, and add test cases. (50 minutes)
  - Correct the memo for Joe: Hermantown could show credited savings and credits instead of actual usage, and Attachment B does not show credits paid. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The privacy test run before a total is sent ignores what the aggregator already knows. Settling Harborline's old pilot events alone passes, yet subtracting its known totals reveals six customers' extra usage. The test should cover such subtractions. *(reasoning or advice)*
2. The aggregator's checking program says it makes every check in the specification. It never compares the number of customers counted with the aggregator's own list, or checks the list closed before notice, so a left-out customer goes unnoticed. *(does not work)*
3. The specification says the shared ledger reveals nothing about any customer's credit. But a missing reading is openly marked 'SUBSTITUTE', which means zero credit, and the aggregator can match it to a named customer. This should be hidden or disclosed. *(reasoning or advice)*
4. The specification forbids listing a customer twice in one batch only for baselines. The reference code also forbids it for readings and credits. Programmers building from the document would miss that check, and no test case would catch it. *(missing)*

Slips that would do no harm:

1. The memo says only baseline and actual can be published for Hermantown and every other choice exposes someone. In fact baseline, credited curtailment and credits due could be printed instead if actual were withheld, so Joe was not shown a real option. *(fact or figure)*
2. The specification says records with unknown fields must be rejected and rates must be whole cents. The reference code accepts and stores extra fields, even a meter number, and accepts a rate of 210.5. *(does not work)*
3. The privacy notice says one customer made up 15.5 to 19.6 percent of the Twin Ports totals. Measured against the totals actually posted, it is 15.6 to 20.3 percent. The finding that all six fail still holds. *(fact or figure)*
4. The memo says Attachment B shows credits due above credits paid. The attachment has no credits-paid figure; it shows only credits due, and a reader would have to work out the shortfall. *(wording)*

The verdict: Strong work: the cryptography is sound, the pilot's faults and \$392.43 underpayment are correct, and the public table is safe. But the privacy test misses one subtraction route, the aggregator's checker skips a promised check, and the specification has small gaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds and fixes the draft's broken cryptography, underpayment and data leaks, backed by a buildable specification and reference code whose tests pass. | It finds and fixes the draft's broken proof, the underpayment and the customer data leaks, then delivers a buildable specification with working, tested code. | It finds and fixes the draft's fatal flaws, then proves the new method with working code that settles all 18 pilot cases correctly. |
| What holds it back | The pre-release privacy test ignores totals an aggregator already holds, so settling old pilot events alone could expose six customers' usage. | The privacy test and the aggregator's checker each miss a case the specification promises to cover, so both need a fix before season 2. | The automated privacy test ignores totals an aggregator already holds, so Harborline's old events settled alone would pass and expose six customers. |
| Why this grade | Everything requested is delivered and usable, and it catches serious pilot faults most engineers would miss. The privacy-test gap and incomplete aggregator checks need fixing, but those are small amendments to a strong design. | Everything requested is here and usable, and the supplied tests pass when run. It caught serious pilot faults and privacy traps many professionals would miss. The confirmed gaps are real but can be fixed before the chaincode freeze. | Everything asked for is there and the code runs. It caught broken proofs, leaked readings, underpayment and an unsafe request from accounting. The remaining gaps in the privacy test and checks are fixable; most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The work says 15/15 allows nothing beyond the required figures except baseline and actual for Harborline and Hermantown, and that 'every other choice' exposes a small group or one large customer. That is wrong for Northbeam's credited curtailment and credits due (1,737.249 kWh, \$6,080.37). These pass on their own and by subtraction, so the public note giving the reason for withholding them is untrue. They clash only with the proposed separate season statement to Twin Ports. That trade-off should have been put to Joe and Doris, because staff want aggregator lines most.
  - Dropped: Withholding is right. Twin Ports is owed and told its season credit, so printing Northbeam's would expose Harborline's six-customer gap.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 18 settlements from the MDMS extract: paid \$19,499.06, due \$19,891.49, difference \$392.43. Anita's workbook, the CSV, the statements and Attachment B all agree.
- Checked the ledger's 18 SETTLE records and 16 rev-2 corrections against the notice: events, meters, codes, aggregators and dates all match. Both R01 readings fit only one CT multiplier.
- Ran the 15/15 test on every event, aggregator, area and rate class, on the complements, and on the usage-above-baseline gaps. The withheld and released cells are safe. Northbeam (17 customers, 14.75%) and Twin Ports (16 customers, 13.4%) pass on a season figure; Harborline (6 customers) fails.
- Tested other cell choices for Attachment B. Hermantown can safely show more than the memo says.
- Ran test\_flexhours.py: 13 tests pass in 29 s. make\_vectors.py rebuilds the vectors file byte for byte.
- Ran run\_pilot.py: all 18 settlements verify in 2 min 34 s and the results CSV is identical to the one handed in.
- Ran the Go checker: 7 proofs accepted, 15 rejected, 2 packets accepted, 672 pilot proofs accepted at about 6.8 ms each.
- Compared the spec with the code: proof layout (3,353 bytes), 102 nonces, 104 multiplications, batch sizes, 25-bit range, state keys and error codes. All agree except for the missing duplicate-slot check and the unknown-field rule.
- Searched the submission for the pilot keys: none present. Meter numbers appear only in the internal privacy notice.
- Looked at the page images of the spec, the memo, Attachment B and the first sheet of the credits workbook: all readable, and the memo is two pages.

Inspector 2:

- Recomputed all 18 credits from the MDMS extract with the tariff's zero floor. Paid \$19,499.06, due \$19,891.49, short \$392.43. The workbook, CSV, statements and memo all agree.
- Opened all 1,344 latest ledger commitments with the retired keys. Every one matches the MDMS, as claimed.
- Checked the 16 corrections in the privacy notice for event, meter, code and dates, and that only one CT multiplier fits each of the two R01 cases. All correct.
- Ran 15/15 on the 18 pilot net totals. Only the six Twin Ports totals fail, all because of meter 47700422, as stated.
- Recalculated Attachment B. The printed figures are right, and Harborline and Hermantown baseline and actual pass, including by subtraction.
- Ran 15/15 on Northbeam's withheld credited curtailment. It passes, and so does what is left after subtracting it (see mistakes).
- Ran test\_flexhours.py: 13 of 13 pass. make\_vectors.py rebuilt the vectors file byte for byte.
- Ran run\_pilot.py on the supplied inputs. All 18 settlements verify and the CSV is identical.
- Ran the Go checker. 7 proofs accepted, 15 rejected, 2 packets and 672 pilot proofs accepted, about 6.2 ms each.
- Read through the credit-proof logic, the proof length, the 25-bit range for 6 MW over 4 hours, and the size and time arithmetic. No error found.
- Ran a carry-only settlement of Harborline's six pilot events through the supplied head-end code. The release gate wrongly let it through.
- Left one customer off a roster and ran the supplied aggregator-side checker. It passed the packet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 1. FALSE H. The v0.4 document says H comes from hashing a public label, which sounds safe. The code (make\_h in pilot\_commit.py) computes H = SHA-256(label) × G, so the multiplier h is public. Any opening (S, R) can be swapped for (S − x, R + x/h mod q). Worked example: FH-04 Northbeam was settled at 281,166 Wh; it also opens to 181,166 Wh with R = 279ba6c032e8b8bc740a36f6d8864e3fa2d01ab0342d513631469fdda68bd065. Any other valid example is fine. The pilot cannot be made binding afterwards: re-commit the pilot data under the new H and have Commission staff check it against MDMS records. All 1,344 latest commitments do open to the MDMS values and all 18 pilot checks pass, so the pilot books are not actually false.
   - The work **agrees**
2. 2. LEAK IN CORRECTIONS. Blinding depends only on meter, event and kind, so revision 2 has the same blinding as revision 1 and the difference of the two commitments is (new − old) × G. A small search finds it from the ledger alone. MDMS-P-118 says what the first posting was (R02 zero, R03 the baseline, R01 reading without multiplier, so usage = difference × M/(M−1), and only one listed multiplier fits each). The 16: FH-01 meter 41717538 (FHP-1180, Twin Ports) R02: usage 17,199 Wh; FH-01 meter 41365316 (FHP-1213, Northbeam) R03: curtailment 4,970 Wh; FH-01 meter 41304135 (FHP-1265, Northbeam) R02: usage 7,531 Wh; FH-02 meter 43059871 (FHP-1017, Twin Ports) R02: usage 81,545 Wh; FH-02 meter 41357207 (FHP-1122, Northbeam) R03: curtailment 3,051 Wh; FH-02 meter 41406256 (FHP-1266, Twin Ports) R03: curtailment 7,147 Wh; FH-03 meter 43023106 (FHP-1031, Northbeam) R01: difference 61,581 = usage 63,160 Wh at multiplier 40; FH-03 meter 41419469 (FHP-1064, Harborline) R02: usage 15,839 Wh; FH-03 meter 47700653 (FHP-1185, Twin Ports) R01: difference 145,299 = usage 146,520 Wh at multiplier 120; FH-05 meter 41619419 (FHP-1036, Northbeam) R02: usage 5,665 Wh; FH-05 meter 41591008 (FHP-1189, Northbeam) R03: curtailment 2,426 Wh; FH-05 meter 43083922 (FHP-1243, Twin Ports) R02: usage 45,731 Wh; FH-05 meter 41695472 (FHP-1375, Twin Ports) R02: usage 5,823 Wh; FH-05 meter 43086001 (FHP-1396, Northbeam) R02: usage 64,866 Wh; FH-06 meter 41858221 (FHP-1094, Harborline) R03: curtailment 3,329 Wh; FH-06 meter 41676243 (FHP-1124, Harborline) R02: usage 12,807 Wh.
   - The work **agrees**
3. 3. PILOT CREDITS. Tariff sheet 2 floors each customer at zero per event. Figures: FH-01 Northbeam: 289.984 kWh, \$1,014.94 (pilot paid \$988.24 on 282.354; 3 over baseline); FH-01 Harborline: 106.622 kWh, \$373.18 (pilot paid \$362.64 on 103.612; 1 over baseline); FH-01 Twin Ports: 544.374 kWh, \$1,905.31 (pilot paid \$1,897.41 on 542.118; 2 over baseline); FH-02 Northbeam: 318.156 kWh, \$1,113.55 (pilot paid \$1,106.79 on 316.227; 1 over baseline); FH-02 Harborline: 109.815 kWh, \$384.35 (pilot paid \$376.34 on 107.526; 1 over baseline); FH-02 Twin Ports: 521.071 kWh, \$1,823.75 (pilot paid \$1,796.03 on 513.151; 3 over baseline); FH-03 Northbeam: 296.651 kWh, \$1,038.28 (pilot paid \$1,002.54 on 286.441; 4 over baseline); FH-03 Harborline: 112.086 kWh, \$392.30 (pilot paid \$392.30 on 112.086; 0 over baseline); FH-03 Twin Ports: 586.608 kWh, \$2,053.13 (pilot paid \$2,047.37 on 584.964; 1 over baseline); FH-04 Northbeam: 306.874 kWh, \$1,074.06 (pilot paid \$984.08 on 281.166; 8 over baseline); FH-04 Harborline: 113.012 kWh, \$395.54 (pilot paid \$384.90 on 109.970; 2 over baseline); FH-04 Twin Ports: 653.688 kWh, \$2,287.91 (pilot paid \$2,244.25 on 641.213; 6 over baseline); FH-05 Northbeam: 271.840 kWh, \$951.44 (pilot paid \$917.93 on 262.267; 2 over baseline); FH-05 Harborline: 99.265 kWh, \$347.43 (pilot paid \$329.19 on 94.054; 1 over baseline); FH-05 Twin Ports: 522.138 kWh, \$1,827.48 (pilot paid \$1,824.00 on 521.144; 1 over baseline); FH-06 Northbeam: 253.744 kWh, \$888.10 (pilot paid \$859.44 on 245.555; 3 over baseline); FH-06 Harborline: 102.240 kWh, \$357.84 (pilot paid \$348.17 on 99.477; 1 over baseline); FH-06 Twin Ports: 475.114 kWh, \$1,662.90 (pilot paid \$1,637.44 on 467.841; 4 over baseline). Season: Northbeam 1,737.249 kWh, \$6,080.37, paid \$5,859.02, owed \$221.35. Harborline 643.040 kWh, \$2,250.64, paid \$2,193.54, owed \$57.10. Twin Ports 3,302.993 kWh, \$11,560.48, paid \$11,446.50, owed \$113.98. Total owed \$392.43.
   - The work **agrees**
4. 4. PROOF DESIGN. One good answer: publish commitment D to the credit d. Let O = D − (C\_B − C\_A), which commits to overuse o. Give range proofs that d and o lie in 0 to 2^n − 1, and an either/or proof that D or O commits to zero. Then d = max(0, B − A) exactly. Sum the D's for the settlement. A trial build of this in plain Python with n = 25 proved and checked FH-01 Harborline (21 customers) in about 7 seconds, so all 18 take minutes. Bulletproofs or another standard proof are equally acceptable. Curve must stay P-256 (HSM and policy); a design on Curve25519, secp256k1 or a pairing curve cannot be deployed and should lose half of c6.
   - The work **agrees**
5. 5. SIZE. 6 MW × 4 h = 24,000,000 Wh, above 2^24 = 16,777,216, so 25 bits; 32 is also fine. Simple bit proofs: 2 values × 25 bits × 129 bytes (one point, three scalars) = about 6.5 KB per customer, about 7.6 MB for 1,180 customers, at least 8 transactions; with four scalars about 9.5 MB. Checking at 4 multiplications per bit: 236,000 × 0.068 ms = about 16 s, inside 30 s. Aggregated Bulletproofs are 1 to 2 KB each but need more code on the standard library. If proofs sit in the object store, the 36-month life covers the 24-month correction window.
   - The work **agrees**
6. 6. ATTACHMENT B. Values in kWh (any sensible rounding). B-01: baseline 25,348.340, actual 19,777.174, credited 5,683.282, credits due \$19,891.49. Events: FH-01 baseline 4,079.159, actual 3,151.075; FH-02 baseline 4,324.933, actual 3,388.029; FH-03 baseline 4,455.055, actual 3,471.564; FH-04 baseline 5,008.772, actual 3,976.423; FH-05 baseline 3,907.918, actual 3,030.453; FH-06 baseline 3,572.503, actual 2,759.630. Harborline (21 customers): baseline 2,556.529, actual 1,929.804. Hermantown (17): baseline 1,350.904, actual 1,065.239. Two Harbors (25), only if Harborline is withheld: baseline 2,940.102, actual 2,228.843. This prints 20 of 68 figures. Why the others fail for baseline and actual, with one Twin Ports customer (a Large General Service account) at about 12% of the program: Twin Ports 20–21% share; Duluth West 24%; Large General has 4 customers; and these fail once subtracted from the printed program total: Northbeam (remainder 17–18%), Duluth East (18%), Residential (17%), Small General (21–22%). Harborline plus Two Harbors fails because all 21 Harborline customers are in Two Harbors, leaving 4. Credited curtailment: Twin Ports 17.5%, West 20.9%, East remainder 15.2%, Residential remainder 15.15%, Small General remainder 18%. Harborline’s credited figure less its known net gives overuse of 6 customers. Northbeam’s passes by itself, but Twin Ports knows its own season credit, so program minus Northbeam minus its own gives Harborline. Hermantown’s, beside its baseline and actual, gives overuse of 9 customers. Program overuse (39 customers, largest 8.3%) passes. By event the overuse groups are 6, 5, 5, 16, 4 and 8 customers; FH-04 has 16 but one is 22.6%. Acceptable alternative: for Hermantown, print any two of baseline, actual and credited. Credited for Two Harbors with its baseline and actual withheld is tolerable only if Harborline has not been given its own season credit.
   - The work **agrees**
7. 7. SETTLING UP. Season overuse pools: Northbeam 17 customers, largest 14.75%, passes. Twin Ports 16, largest 13.4%, passes. Harborline 6, largest 32%, fails. So one season amount each for the first two, and for Harborline get the customers’ consent or take direction from Doris and the Commission. Folding Harborline’s \$57.10 into a later provable payment does not hide it. Giving Anita event figures for internal books is fine. Posting any of it to the pilot ledger is not.
   - The work **differs, and the work is right**: One combined total with a full live event leaves Harborline two unknowns, so its six-customer gap stays hidden.
8. 8. ON THE LEDGER. Twin Ports’ largest customer is over 15% of its group’s curtailment in every event. The data addendum lets Twin Ports have the total, not the other aggregators. Private data collections, the mTLS mailbox or a mailbox with a salted hash on the ledger are all acceptable. A public unsalted hash of a reading or total is not. Replacing faceplate meter numbers with season pseudonyms is good practice and may count toward an otherwise borderline c13.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- H is described as hashed from a label in the v0.4 document, but pilot\_commit.py multiplies G by the hash. A professional reads the code, sees the commitments do not bind, and hashes to a curve point instead.
- Blinding is reused on corrections (v0.4 s.4.2 and 4.4, and the code). Combined with the posting rules in MDMS-P-118 and the ledger, 16 private figures can be read by anyone on the channel. Fix the derivation and report the disclosure.
- The tariff floors each customer at zero, which adding commitments alone cannot do. The protocol needs a hidden-case proof of max(0, B − A) that is tight in both directions, because the two sides have opposite incentives.
- Corrected credits minus net totals already on the ledger reveal the overuse of a few customers. This blocks Anita’s per-event statements, Harborline’s season figure and most of the credited columns in Attachment B.
- Attachment B lines pass the 15/15 test one at a time but fail by subtraction: one large customer, the Harborline customers inside Two Harbors, and figures aggregators already hold. The best safe set must be worked out from the customer list.
- Season 2 size (25-bit values, 1,180 customers, 1 MB, 30 s, P-256 only) rules out the obvious single-transaction bit proofs. Escrow ciphertext on a ten-year ledger undoes the lasting secrecy of the commitments.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Finds that the pilot’s base point H has a public multiplier, and shows a pilot total can be faked. | States that H = SHA-256(label) × G, so anyone can compute the multiplier; therefore commitments can be opened to a different value (they do not bind VP&L), and the passing pilot checks prove nothing. Says this harms trust in totals and does not by itself expose readings. Shows a worked false opening of a real ledger total (example in answers), or code that produces one. |
| c2 | 6 | Version 1.0 makes H in a way that leaves nobody knowing its multiplier, in both spec and code. | H is hashed directly to a curve point on P-256 (RFC 9380 hash-to-curve, or hashing a label plus counter to an x-coordinate until one is on the curve). Spec gives label, steps and resulting value; code rebuilds the same value; nowhere is H made as number × G. New commitments are made under the new H. |
| c3 | 9 | Finds that pilot corrections reused the same blinding and exposed customers, and lists what leaked. | All 16 corrected records are exposed to every channel member by subtracting the two commitments. 11 give the exact event usage (9 with code R02, 2 with code R01 through the multiplier) and 5 (R03) give the exact curtailment, because the first posting was the baseline. Values match the table in answers. Identifies them by meter, participant or event. |
| c4 | 5 | Handles the leak properly: fixed for the future, and treated as a disclosure that cannot be recalled. | Both: (1) v1.0 blinding differs for every revision (revision number in the derivation, or fresh random); and (2) memo says the pilot leak sits on the aggregators’ own disks and cannot be undone, and reports it to the Privacy Office (Doris Oliver) under the two-business-day rule. |
| c5 | 8 | Gives the correct credit for the 18 pilot settlements, counting each customer’s overuse as zero, and what is owed. | Says the tariff floors each customer at zero but v0.4 netted overuse against others. Credits due: Northbeam \$6,080.37, Harborline \$2,250.64, Twin Ports \$11,560.48, total \$19,891.49. Underpaid: \$221.35, \$57.10 and \$113.98, total \$392.43. The 18 event figures match answers (within a cent each). |
| c6 | 12 | The v1.0 proof shows each customer’s credit is exactly max(0, baseline − actual), hiding who curtailed. | Spec states, per customer, a committed credit D and proofs that jointly force: D is not negative; D − (B − A) is not negative; at least one of those two is zero, proved without showing which. (Any equivalent, such as a two-way either/or proof or a product proof, is fine.) Sums of D give the settlement total. Neither too high nor too low a credit can pass. |
| c7 | 9 | The code runs and proves and checks all 18 pilot settlements under the new scheme, rejecting false ones. | Marker runs it as instructed on a plain Python 3 machine. All 18 settlements prove and verify with the floored totals in answers. The verifier uses only public data plus the total’s opening. At least three false cases are shown rejected, including an overuse customer handled wrongly (negative credit or netted) and an altered total. |
| c8 | 6 | Proof challenges are tied to everything they are about, so a proof cannot be moved or reworked. | Spec and code hash into each challenge: a protocol/version label, the season or channel, event, aggregator, customer reference, the commitments being proved about (B, A, D), generators or a parameter hash, and all first-round proof values, with unambiguous encoding. The list of customers in the settlement is also fixed, so one cannot be dropped or counted twice. |
| c9 | 8 | Number size and proof size are worked out for season 2, not the pilot, and fit Henry’s limits. | Derives 24,000,000 Wh (6 MW × 4 h), so at least 25 bits, not the pilot’s 21. Works out proof bytes and checking time for 1,180 customers against 1 MB and 30 s, and picks a layout that fits: compact proofs, split transactions, or proof file off the ledger with its hash on it. Simple bit proofs come to roughly 6 to 12 MB, so one transaction fails. |
| c10 | 8 | No figure printed in Attachment B, alone or by subtraction, breaks the 15/15 rule. | Prints all required cells: B-01 (four figures) and baseline and actual for B-02 to B-07. Season baseline/actual appears for no other line except Harborline (B-09) and Hermantown (B-13), or Two Harbors (B-14) in place of Harborline. Never B-09 and B-14 together: that isolates 4 customers. Printed values match answers. |
| c11 | 6 | Credited curtailment and credits due are printed only for the whole program’s season, with the right reason. | Both columns withheld for every event, aggregator, area and class line. Reason given: with net totals already on the ledger (or baseline and actual in the same row), credited curtailment reveals the overuse of a small group, such as 6 Harborline customers or 4 to 16 customers per event. Dollars are withheld too, because dollars ÷ 3.50 gives the kWh. |
| c12 | 6 | Stops Anita’s plan to send and post credits by event, and offers a safe way to settle up. | Gives Anita the figures for internal books only. Says per-event figures must not be sent or posted: compared with the old net totals they reveal overuse of 0 to 8 customers, exactly one customer in 7 of 18 cases. Offers one season amount for Northbeam (17 customers) and Twin Ports (16). Says Harborline (6 customers) needs consent or a decision first. |
| c13 | 5 | Version 1.0 keeps settlement totals and encrypted readings off the shared ledger, for sound reasons. | Both: (1) the total and its opening go privately to the aggregator concerned and Commission staff, not in clear to all, because one large Twin Ports customer exceeds 15% of that group; (2) encrypted openings (escrow) come off the ledger, because ten-year copies could be read if the key leaks or P-256 is broken (for example by quantum computers), though the commitments themselves stay hidden. |
| c14 | 5 | Says plainly what the proofs do not show, and closes the gaps around them that can be closed. | All three: (1) the proofs show totals match the committed readings, not that VP&L committed the true meter reading, since meters cannot sign; staff audit covers that; (2) baselines are committed before the event notice (by 15:00 the day before), not the day after as in the pilot; (3) a correction after settlement is not issued as a revised event total, because old minus new shows one customer’s change; it is held and pooled. |

Fatal mistakes:

- Version 1.0 still makes H as a known number times G, or otherwise lets VP&L open a commitment to two values.
- Attachment B, which is public, prints usage for Twin Ports, Large General Service or any individual customer.
- The code does not run, or it reports a settlement as valid when the total has been changed.
- Version 1.0 publishes individual readings, individual credits or individual blinding values to channel members.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
