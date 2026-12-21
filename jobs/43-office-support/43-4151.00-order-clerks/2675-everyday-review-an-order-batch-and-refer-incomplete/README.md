# Review an order batch and refer incomplete orders

[All jobs](../../../README.md) › [Office support](../../README.md) › [Order Clerks](../README.md) › everyday assignment for O\*NET task 2675

> **O\*NET task:** Review orders for completeness according to reporting procedures and forward incomplete orders for further processing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 38 incoming farm-supply order documents against the company's completeness procedure, log each one, and write a referral form for every incomplete order. |
|:---|:---|
| Employer (invented) | Llano Basin Growers Supply, Lubbock, TX |
| To hand over | Excel review log and Word file of 17 referral forms |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TICKET OS-48213**  
> **Queue:** Order Services, Central Order Desk  
> **Opened by:** Charlotte Lawson, Supervisor, Order Services  
> **Assigned to:** Deepa Lee  
> **Opened:** Tuesday, March 10, 2026, 9:10 a.m.  
> **Due:** today, 4:30 p.m.  
> **Subject:** Completeness review and referrals, batch 0310A
>
> Deepa,
>
> Review batch 0310A for completeness under OS-114 rev. 7. The batch is 38 control numbers: 36 order documents and 2 loose documents that came in separately this morning. Everything is in the three order PDFs, and the register tells you where each one starts.
>
> I need two files back:
>
> 1. **OS-114A_0310A.xlsx**: the review log, completed on the attached form, one row for every control number.
> 2. **OS-114B_0310A.docx**: the referrals in one Word file, one form to a page, in referral number order. Use the attached form. Leave the owner's response section blank.
>
> Requirements:
>
> - Cite every deficiency on an order. An owner who clears one item and gets the order back for a second will send it to me.
> - Word each deficiency so that David, Ama, Yasmin, Austin or the rep can act on it without pulling the order.
> - Completeness only. Do not check prices, stock or credit, and do not contact customers.
> - Use the March 10 Documents on File extract. Do not rely on older copies.
> - Date the review March 10 and count reply times from that date.
>
> I forward the referrals to the owners as soon as I have your file, and order entry works from your log tomorrow at 7:00 a.m. Both have to agree with each other, line for line.
>
> Charlotte Lawson  
> Order Services, Llano Basin Growers Supply  
> clawson@llanobasingrowers.com
>
> **Attachments (8):** OS-114 procedure, batch register, order PDFs (rep; phone and fax; email and web), Documents on File extract, OS-114A log form, OS-114B referral form

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Batch\_0310A\_orders\_1\_rep.pdf](inputs/Batch_0310A_orders_1_rep.pdf) · PDF, 153 KB
- [Batch\_0310A\_orders\_2\_phone\_fax.pdf](inputs/Batch_0310A_orders_2_phone_fax.pdf) · PDF, 436 KB
- [Batch\_0310A\_orders\_3\_email\_web.pdf](inputs/Batch_0310A_orders_3_email_web.pdf) · PDF, 120 KB · marked "simulated" for this repository
- [Batch\_0310A\_register.xlsx](inputs/Batch_0310A_register.xlsx) · Excel workbook, 8 KB
- [Documents\_on\_file\_2026-03-10.csv](inputs/Documents_on_file_2026-03-10.csv) · CSV table, 8 KB
- [OS-114A\_Review\_Log.xlsx](inputs/OS-114A_Review_Log.xlsx) · Excel workbook, 9 KB
- [OS-114B\_Referral\_Form.docx](inputs/OS-114B_Referral_Form.docx) · Word document, 37 KB
- [OS-114\_Order\_Completeness\_Review.pdf](inputs/OS-114_Order_Completeness_Review.pdf) · PDF, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OS-114A\_0310A.xlsx](output/OS-114A_0310A.xlsx) · Excel workbook, 13 KB
- [OS-114B\_0310A.docx](output/OS-114B_0310A.docx) · Word document, 44 KB

OS-114B\_0310A.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OS-114B_0310A.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OS-114B_0310A.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> Batch 0310A is reviewed. The log (OS-114A_0310A.xlsx) has all 38 control numbers, and the referral file (OS-114B_0310A.docx) has 17 forms, one to a page. I checked the two files against each other and every referral matches its log row.
>
> | Disposition | Count |
> |---|---|
> | Released (REL) | 17 |
> | Partial (PRT) | 5 |
> | Held (HLD) | 12 |
> | Duplicate (DUP) | 1 |
> | Order change (MNT) | 1 |
> | Loose documents (MAT) | 2 |
>
> That releases 54 order lines and holds 35.
>
> **Send these three first. Replies are due Wednesday 3/11 at 10:00 a.m.:**
> - **R-0310A-02, Arroyo Seco Farms (Austin):** no receiving tank is given for 5,000 gal of 32-0-0, wanted 3/13.
> - **R-0310A-04, Playa County Precinct 3 (Nicholas Burton):** the county PO number is "to follow", wanted 3/13.
> - **R-0310A-08, Lorenzo Farm Services (Nicholas Burton):** no package is given for the glyphosate, wanted 3/12. The other two lines are released.
>
> **For order entry:**
> - **Partial orders:** Remarks on each PRT row says which lines to release and which to hold.
> - **0310A-34:** this is Hockley's PO HFR-20558 again. Enter it once, from 0310A-15.
> - **0310A-33:** this is a change to order 26-11874 and goes to Order Maintenance.
>
> **Loose documents:** Both cleared the orders they belong to.
> - The new E. Pruitt license released Sand Hollow (0310A-16). The copy on file expired 2/28/2026.
> - The ag exemption certificate released Punkin Center (0310A-27).
>
> **Judgment calls:**
> - **Running Water Draw (0310A-21):** only page 1 of 2 arrived, so I cited the missing page alone, as OS-114 says. I counted the 4 lines on page 1. Page 2 still needs review when it comes in.
> - **Playa County (0310A-11):** I accepted the foreman's signature as the buyer's signature.
> - **Customer contact:** the referral form has no space for one, so I put the name and phone in the Customer box. County Line Farms gave no phone, which is cited, so that form shows the email address.
> - **Orders with two owners (R-0310A-09, -12 and -17):** each deficiency names the owner who has to clear it.
>
> Deepa

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 38 items are logged correctly, every missing detail is caught and sent to the right person with the right deadline, and the log and the 17 one-page forms agree. Both can go out as they are.
- **Nothing** (counts). All 38 items are logged correctly against the orders and rules. The 17 referral forms match the log, sit one to a page, and tell each owner exactly what is missing. Both files can go out today.
- **Nothing**. All 38 items are logged. Checked against the orders and the rules, the missing items, owners and reply times are right. The 17 referrals match the log and say clearly what is needed, so both files can go out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The log and the 17 referral forms catch every gap in the 38 documents, name the right owner and deadline for each, and agree with each other line for line. No mistakes were found; both files can be used as they stand.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every deficiency is caught, coded and routed correctly, and each referral says exactly what will clear it without pulling the order. | Every deficiency on all 17 held or partly held orders is caught, correctly routed, and worded so the owner can act without opening the order. | Every order is sorted correctly, and each referral says exactly what is missing and what will clear it, matching the log line for line. |
| What holds it back | The log prints very small across its many columns, and a few remarks say more than order entry needs. | The log prints very small, and a few remarks on clean orders add detail nobody needs. | The log prints very small across its many columns, and a few remarks are longer than order entry needs. |
| Why this grade | All 38 items are handled correctly, including expired licences, a duplicate, loose documents and a missing fax page. The log and 17 referrals agree. Most experienced clerks would slip on at least one of these under a same-day deadline. | I checked all 38 entries against the orders, rules and file extract and found no errors. It avoids the traps, such as expired certificates, loose documents and a duplicate, and both files agree. Most clerks would miss something. | All 38 documents are handled correctly, including the expired licenses, the duplicate and the loose certificates. The 17 referrals can be forwarded as they stand. Most clerks would miss or misroute at least one item. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 38 documents are logged correctly. The 17 referrals match the log, name the right owners and deadlines, and say plainly what is missing. They can be forwarded, and order entry can work from the log.
- **Nothing** (counts). I checked all 38 items against the orders, rules and documents list. Every gap is caught, sent to the right person with the right deadline, and the log and 17 referral forms agree. Both can go out today.
- **Nothing**. All 38 items are logged. The missing details, owners and reply deadlines follow the company's procedure and match the original orders. The 17 referral forms agree with the log and tell each owner exactly what to get.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The log and the 17 referral forms agree with each other and with the orders. Every gap is cited, sent to the right person with the right deadline, and worded so it can be acted on. Nothing was found wrong; it is ready to use.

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
| What it does best | It catches every missing item across 38 orders and words each referral so the owner can act without opening the order. | Every deficiency is cited, correctly routed and dated, and worded so the owner can act without pulling the order. | Every deficiency across 38 control numbers is caught, coded and worded so the owner can act without pulling the order. |
| What holds it back | The log prints very small across its many columns, so it is hard to read on paper. | The log prints very small, and some remarks on released orders are more than order entry needs. | The log prints very small, and some released-order remarks add detail order entry does not need. |
| Why this grade | The orders I checked against the rules were handled correctly, including expired licences, duplicates and loose documents. The log and the 17 referrals agree, and the cover note flags what is urgent. Most clerks would miss something. | All 38 items are handled under the procedure, including the expired licence, duplicate order and missing page. The log and 17 referral forms agree, and the message flags urgent items. Most clerks would miss something in a batch this size. | All the traps in the batch, such as expired licenses, late certificates, a duplicate and a missing page, were handled correctly. The log and 17 referrals agree, and the cover note flags the urgent ones. Most clerks would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reviewed all 38 documents independently against OS-114 rev. 7, reading tick boxes and signatures from the page images: every disposition and deficiency code matches the log
- Checked tax, applicator, dealer and trait documents against the March 10 extract, including expiry on the requested date: all conclusions hold
- Recounted business days, priorities and reply-due dates for all 17 referrals: all correct
- Checked primary owner, copied owner and rep or inside sales routing against the section 6.2 ranking: all correct
- Compared the 17 referral forms with their log rows field by field: no disagreement
- Compared control numbers, channels and customers in the log with the register: all 38 match
- Recounted lines: 54 released, 35 held; dispositions 17/5/12/1/1/2; Batch totals formulas intact and correct
- Rendered the referral file: 17 pages, one form each, in number order, owner's response blank, nothing cut off
- Rendered the log and viewed most of it at reading size: text readable in the parts viewed; form layout and drop-downs kept
- Checked the cover message's counts, urgent list, loose-document and judgment notes against the files: all true

Inspector 2:

- Reviewed all 38 documents against OS-114 rev. 7 from the PDFs and page images before comparing: every disposition, deficiency code and line citation in the log matches my own result (17 REL, 5 PRT, 12 HLD, 1 DUP, 1 MNT, 2 MAT).
- Checked licenses, resale, exemption and trait documents against the March 10 extract and the attached or loose copies, with expiry tested on the requested date: all correct, including the expired Terry County dealer license, the expired Bledsoe certificate, the missing Bailey County resale certificate and the renewed Pruitt card.
- Recounted lines: 54 released and 35 held, matching the log, the Batch totals sheet and the message.
- Recounted business days from 3/10/2026 for all 17 referrals: priorities (3 at P1, 7 at P2, 7 at P3) and reply-due dates and times are all correct.
- Checked owner ranking, copied owners and reps on the OS-10s: all correct, including R-0310A-09, -12 and -17.
- Compared each OS-114B form with its log row and source order (control no., account, PO, received time, contact, phone, quantities, packages, quoted wording): no mismatches found.
- Rendered the Word file: 17 pages, one form to a page in referral number order, owner's response left blank, reviewer and date filled in.
- Checked the Batch totals formulas and cached values, and the form's columns and dropdowns: intact and correct.
- Checked the message's claims (urgent three, loose documents, duplicate, order change, judgment calls): all supported by the files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The log covers all 38 control numbers and the 17 referrals match it line for line; dispositions, cited codes, document expiry checks and reply dates all re-check before OS-114 rev. 7. Remaining points are disclosed judgment calls that change nothing.
- **GPT-6.1 Terra (OpenAI): nothing**. The log and referrals are complete, consistent and ready for the order desk and referral owners to use.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions for the 38 control numbers: 17 REL, 5 PRT, 12 HLD, 1 DUP, 1 MNT, 2 MAT. REL = 0310A-01, 03, 04, 05, 06, 09, 10, 14, 15, 16, 19, 24, 25, 27, 31, 35, 37. Order lines: 54 released, 35 held.
   - The work **agrees**
2. PRT (partial allowed, only line-level gaps): 12 holds ln 1 atrazine, 401 and 402 (no license no., no copy); 18 holds ln 1 glyphosate, 203 (no package); 28 holds ln 3 'surfactant - the usual', 201; 29 holds ln 1 sorghum 'enough for 240 ac', 202; 30 holds ln 2 and 3 (bifenthrin, atrazine), 403 (dealer license on file expired 1/31/2026).
   - The work **agrees**
3. HLD, single code: 02 = 301 (ln 1 no seed treatment); 07 = 501 (ln 1 32-0-0, no tank); 08 = 107 (ASAP); 11 = 105 (PO to follow); 13 = 109 (no resale certificate); 17 = 602 (no field map; paraquat is applied by the company so 401/402 do not apply); 21 = 100 (page 2 of 2 not received); 26 = 104 (no customer signature).
   - The work **agrees**
4. HLD, several codes: 20 = 103 (no callback phone) and 501 (ln 1 10-34-0); 22 = 108 (CF approval no. blank) and 109 (ag certificate expired 12/31/2023); 23 = 101, 109, 401 and 402 (ln 1 paraquat); 32 = 106 (PO box only) and 302 (ln 1, no trait license on order or on file).
   - The work **agrees**
5. Loose documents: 36 (renewed applicator license, expires 2/28/2031) matches 16; 38 (Form 01-924) matches 27. Both orders are therefore complete. 34 is a duplicate of 15 (PO HFR-20558). 33 is a change to existing order 26-11874 and gets no referral.
   - The work **agrees**
6. 17 referrals, R-0310A-01 to -17, for controls 02, 07, 08, 11, 12, 13, 17, 18, 20, 21, 22, 23, 26, 28, 29, 30, 32 in that order. Primary queue: REG (David Hicks) 12, 23, 30; CRT (Ama Meyer) 13, 22; SED (Yasmin Huang) 02, 32; DSP (Austin Rodriguez) 07, 08, 20; SLS the other seven: Charles Young 17, 29; Daniel Bradley 26; Nicholas Burton 11, 18, 21, 28.
   - The work **agrees**
7. Copies: 20 to SLS (Nicholas Burton), 23 to CRT (Ama Meyer), 32 to DSP (Austin Rodriguez). No other referral has a second owner.
   - The work **agrees**
8. Priority from March 10: P1, reply Wed March 11 10:00 a.m. = 07, 11, 18. P2, reply Thu March 12 5:00 p.m. = 08 (no date), 17, 20, 22 (day 10), 23, 30, 32. P3, reply Tue March 17 5:00 p.m. = 02, 12, 13, 21, 26, 28, 29.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
