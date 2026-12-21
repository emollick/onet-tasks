# Update a plant's machinery electrical specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21983

> **O\*NET task:** Review existing electrical engineering criteria to identify necessary revisions, deletions, or amendments to outdated material.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a bakery's 2009 electrical specification for purchased machinery against later bulletins, codes and parts data, and return a marked-up revision with a change list. |
|:---|:---|
| Employer (invented) | Tilghman Controls & Electric, Allentown, PA |
| To hand over | Marked-up specification in Word and change list in Excel |
| Time a person needs from scratch | **20 hours** (three estimates: 17, 20, 22) |
| Left for a person after the AI | **5 minutes**, so 99.6% of a person's time is saved (three judges: nothing, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Whitfield <g.whitfield@minsitrailbaking.com>  
> **To:** Emeka Vargas, Tilghman Controls & Electric <e.vargas@tilghmancontrols.com>  
> **Cc:** Jean Kennedy, P.E. <j.kennedy@tilghmancontrols.com>  
> **Date:** Tuesday, July 14, 2026, 8:47 AM  
> **Subject:** ES-100, our machinery electrical spec, needs its update
>
> Hi Emeka,
>
> Hope the new panel shop is treating you well! Jean said you're the person for this and that it can go on our engineering services agreement.
>
> ES-100 is the electrical spec we send to everyone who builds a machine for Fogelsville (you've built to it often enough). It has been Rev D since 2009. Since then we've put out six bulletins, Judith has a log full of deviations, the transformer got changed, and half the parts in it can't be bought. Oh, and Larry is still listed as the contact. He's been fishing since 2017.
>
> Could you go through it clause by clause and work out what has to be revised, what should come out and what needs adding? I need two things back:
>
> 1. ES-100 marked up as draft Rev E, in Word, with the changes showing against Rev D. Tracked changes is best. Please write the actual new wording, tables and Appendix A included, so that once we accept the changes it's ready to issue.
> 2. A change list in Excel, one line for each change: clause, what it says now, what it will say, why, and where the change came from. The standards committee votes from this one, and Judith will send it to the vendors afterwards.
>
> If a clause is still good, leave it alone. I don't want to re-argue the whole thing with the vendors.
>
> Everything should be attached: Rev D, the bulletins, the deviation log, Selam's codes register, the new short-circuit results, the parts check with Ben's picks, and an email with everybody's comments. Read Selam's part of that one first, she has rules about numbering.
>
> Friday the 24th would be great, the committee meets the week after. How was the lake, by the way?
>
> Thanks so much,  
> Graciela
>
> Graciela Whitfield  
> Plant Engineering Manager, Minsi Trail Baking Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Codes\_Standards\_Register\_2026-06.xlsx](inputs/Codes_Standards_Register_2026-06.xlsx) · Excel workbook, 8 KB
- [ES-100\_Deviation\_Log.xlsx](inputs/ES-100_Deviation_Log.xlsx) · Excel workbook, 9 KB
- [ES-100\_Interim\_Bulletins\_IB-01\_to\_IB-06.pdf](inputs/ES-100_Interim_Bulletins_IB-01_to_IB-06.pdf) · PDF, 11 KB
- [ES-100\_RevD.docx](inputs/ES-100_RevD.docx) · Word document, 47 KB
- [Parts\_Lifecycle\_Check\_2026-06-22.xlsx](inputs/Parts_Lifecycle_Check_2026-06-22.xlsx) · Excel workbook, 7 KB
- [RE\_ES-100\_Rev\_E\_comments.eml](inputs/RE_ES-100_Rev_E_comments.eml) · email, 4 KB
- [Short\_Circuit\_Study\_25-0318\_Section3.pdf](inputs/Short_Circuit_Study_25-0318_Section3.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ES-100\_Rev\_E\_Change\_List.xlsx](output/ES-100_Rev_E_Change_List.xlsx) · Excel workbook, 28 KB
- [ES-100\_Rev\_E\_DRAFT\_tracked.docx](output/ES-100_Rev_E_DRAFT_tracked.docx) · Word document, 53 KB

ES-100\_Rev\_E\_DRAFT\_tracked.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ES-100_Rev_E_DRAFT_tracked.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ES-100_Rev_E_DRAFT_tracked.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Graciela,
>
> ES-100 draft Rev E is ready for the committee as a tracked-changes Word file, along with the Excel change list. Rejecting all the changes gives back Rev D's text exactly. I checked the layout in LibreOffice rather than Word, so page through it once in Word before you send it on.
>
> The change list has 114 lines: 91 revised, 17 added and 6 deleted. It has a vote column, which Judith should delete before it goes to the vendors. Two extra sheets show what I left alone and where each bulletin and standing deviation went. Selam's numbering rules are followed throughout.
>
> **Please look into this one first; it goes beyond ES-100.** The new transformer raised the fault current above the old Rev D minimum ratings at all five connection points it feeds. Panels bought to those minimums may now be underrated:
>
> | Connection point | Rev D minimum (kA) | Available now (kA) | Rev E minimum (kA) |
> |---|---|---|---|
> | DP-1 | 25 | 31.1 | 35 |
> | DP-2 | 30 | 42.7 | 50 |
> | BW-1 | 22 | 28.1 | 30 |
> | BW-2 | 25 | 35.8 | 42 |
> | MCC-3 | 30 | 43.7 | 50 |
>
> Rev E only fixes new orders. Someone should check the nameplates on installed machines, including anything ordered before IB-06 took effect on October 6, 2025. I kept this out of both files because they go to vendors.
>
> **Changes the committee may want to discuss**
> - **4.6 Surge protection:** this is now required on every machine with safety interlock circuits, because the 2023 NEC requires it. It was optional before.
> - **7.7 Motor starters:** Ben's parts pick calls for electronic overloads on the NEMA starters too, so the bimetallic type is gone. NEMA starters stay above 25 hp.
> - **6.5 Drive cable:** IB-04 replaced the whole clause, so the old "run separately from all other circuits" wording is gone.
> - **3.9 Supplier portal:** this is a new clause I wrote from Ben's comment, so one rule covers every submittal.
>
> **For you to fill in or confirm**
> - **At issue:** replace "DRAFT" with the date in three places (cover, revision history, footer). Enter the preparer's name and initials where it says "[enter at issue]".
> - **Selam:** IEC 60617 symbols are allowed in 3.2 but aren't in her register, so I cited them without an edition.
> - **Code references:** I worked from the register, not the code books. Someone should check NEC 110.16, 409.110, 670.3(A), Table 310.16 and NFPA 79 Chapter 18 against the adopted editions.
> - **Ben:** Table 4 has no approved part for heater controllers, surge protectors or drive cable, so vendors can choose their own.
> - **Appendix A, item 12:** it says test results are due at or after startup, but 11.2 wants them before the acceptance test. Rev D has the same mismatch, and I left it alone.
>
> The lake question I'll leave for Emeka to answer himself.
>
> Files are in output/:
> - ES-100_Rev_E_DRAFT_tracked.docx
> - ES-100_Rev_E_Change_List.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every bulletin, standing deviation, code edition, fault current and parts pick is correctly written in. Numbering rules are followed, rejecting the tracked changes restores the old text exactly, and the change list is ready for the vote.
- **Nothing** (counts). The marked-up specification carries in every bulletin, standing approval, code edition, fault current and parts pick correctly, keeps the numbering rules, and shows clean tracked changes. The change list matches it line by line and is ready for the vote.
- **Nothing**. The marked-up specification carries every bulletin, standing exception, code update, fault figure and parts choice correctly, keeps the numbering rules, and rejects cleanly to the old version. The change list matches it and is ready for the vote.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The marked-up specification and change list bring in every bulletin, standing exception, code edition, fault current and parts pick correctly. Rejecting the tracked changes restores the old text exactly, and the two files match. No mistakes were found.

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
| What it does best | Every bulletin, standing deviation, code edition, fault current and parts pick lands in the right clause as real tracked wording, with numbering preserved. | Every bulletin, standing deviation, code edition and parts pick is written into real tracked changes, with numbering rules followed and each change traced to its source. | Every bulletin, standing deviation, code edition, fault current and parts pick lands correctly in real tracked changes, each matched by a sourced line in the change list. |
| What holds it back | There is no short cover note telling Graciela which wording choices need her or the committee's attention among 114 lines. | It has no short cover note pointing the committee to the few judgment calls and the names still to be filled in. | It sends no cover note pointing the committee to the few changes that deserve debate among 114 equally weighted lines. |
| Why this grade | The tracked specification is ready to accept and issue, and the change list matches it line by line with reasons and sources. It avoids the traps in the source files, where most professionals would miss a few. | Both files can be used as they stand. The fault ratings, code editions and superseded rules are handled correctly, good clauses are left alone, and extra sheets show what was kept and where each bulletin went. | The marked-up specification can be accepted and issued almost as it stands. It handles the traps correctly, such as cancelled bulletins, one-order approvals and ratings just over a step, and shows what was deliberately left alone. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The marked-up specification and change list are complete, match the source papers and follow the numbering rules. The covering message's side warning omits Line 5, but both files show Line 5 correctly, so the committee can vote.
- **5 minutes** (counts). The marked-up specification and change list are complete, agree with the source files and can go to the committee. Only the covering message needs correcting, because its safety warning leaves out one production line.
  - Correct the safety warning in the message: add Line 5 (DP-5, 36.5 kA available, 42 kA now required) so its installed panels are checked too. (5 minutes)
- **5 minutes**. The marked-up specification and change list are accurate, complete and ready for the committee. Only the covering message's safety warning is wrong: it leaves out Line 5, so underrated equipment there could go unchecked.
  - Add Line 5 (connection point DP-5, 36.5 kA available, 42 kA now required) to the message's safety warning, so its installed panels are checked too. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message's safety warning says the new transformer feeds five connection points. It feeds six: Line 5 (DP-5, 36.5 kA available, 42 kA now required) is left out, so its older panels could be missed when installed machines are checked. *(fact or figure)*

The verdict: The marked-up specification and change list are complete, accurate and follow the numbering rules, so the committee can vote from them. The one fault is in the covering message, whose warning about possibly underrated installed panels leaves out Line 5.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every bulletin, standing deviation, code edition and parts pick is written into real tracked changes, with a matching, sourced change list the committee can vote from. | Real tracked changes with issue-ready wording that correctly settle conflicts between bulletins, deviations, codes register and parts picks, matched line by line in the change list. | Every bulletin, standing deviation, code edition and parts pick is correctly written into real tracked changes, with a matching, fully sourced change list. |
| What holds it back | The message's warning about existing panels leaves out Line 5 (DP-5), which the new transformer also feeds, so its installed machines could be overlooked. | The message's warning about under-rated installed panels leaves out Line 5 (DP-5), so those machines could be missed in a nameplate check. | The message's warning about underrated installed panels says five connection points and omits Line 5's DP-5, so those machines could be missed. |
| Why this grade | Both files do what was asked, follow the numbering rules and resolve the conflicting sources correctly. The one real slip is in the cover message, not the specification, where Line 5's figures are right. | Both files are complete, follow the numbering rules and could go to the committee nearly as they stand. The one real slip is in the covering message; the specification itself has Line 5 right. | Both requested files are complete, correct and nearly ready to issue, and they follow the numbering rules. The slip is in an extra safety warning most people would not have given; the specification itself rates Line 5 correctly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Derived the Rev E answers from Rev D, the bulletins, deviation log, register, fault study, parts sheet and emails, then compared them clause by clause: spec content agrees
- Table 2: all seven fault currents match the 'with motor contribution' column of Table 3-1, and every minimum SCCR is the correct next step (35, 50, 30, 42, 50, 22, 42)
- Table 1 editions checked against the June 18 register: all match, and withdrawn or superseded standards were removed or replaced
- Table 4 checked against B. Green's picks: all match, items 3 and 20 keep their numbers as 'Deleted', new items are 21 to 25
- Bulletins IB-01 and IB-03 to IB-06 are all written in, and IB-02 is correctly treated as cancelled
- All nine standing deviations are written in with their limits, and no one-PO deviation leaked into the spec
- Numbering rules: no clause renumbered, 9.7 marked Deleted, new clauses placed at section ends, issue date left as DRAFT
- Word file: rejecting all tracked changes reproduces Rev D text exactly in body, header and footer, and added or deleted rows are tracked as whole rows
- Change list: 114 lines counted as 91 revised, 17 added and 6 deleted, and the clause wording matches the accepted Word text
- Viewed six of the nine Word page images and four of the nine change-list page images: no clipped or overlapping text
- Checked the message's fault-current warning against the one-line diagram and Table 3-1: the count of connection points is wrong and DP-5 is missing

Inspector 2:

- Table 2 worked out from Report 25-0318 Table 3-1 (with motor contribution) and the 4.3 steps: all seven connection points correct, MCC-2 removed, DP-5 added
- Table 1 checked row by row against the June 18 codes register: editions, replacements and withdrawals all correct
- IB-01 to IB-06 traced item by item into the clauses: all written in, with IB-02 correctly treated as cancelled
- Deviation log filtered for Standing: the nine listed are the right nine, the DEV-021 25 hp limit overrides DEV-007, and no one-PO deviation was carried in
- Table 4 checked against B. Green's picks: all correct, items 3 and 20 kept as Deleted, new items numbered 21 to 25
- Comments from Selam, Ben, Yasmin and Oscar checked against the draft: all addressed, and the numbering rules are followed
- Tracked changes: rejecting all gives Rev D text; accepting all gives clean Rev E text; row insertions, row deletions, header and footer are properly tracked
- Change list: 114 lines counted (91 revised, 17 added, 6 deleted); every clause-level old and new wording matches Rev D and the accepted draft
- Sampled page images of the Word file and workbook (5 of 18): readable, nothing cut off
- Message claims checked against the study: the installed-machine warning leaves out DP-5

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Table 2 (available fault current with motor contribution -> minimum SCCR by the 4.3 step rule): DP-1 31.1 -> 35 kA; DP-2 42.7 -> 50; BW-1 28.1 -> 30; BW-2 35.8 -> 42; DP-5 36.5 -> 42 (new point); MCC-3 43.7 -> 50; DP-4 18.9 -> 22 (minimum unchanged). MCC-2 comes out. From study 25-0318 Table 3-1 and IB-06. 4.2 cites the new study; Appendix A item 4 drops MCC-2 and adds DP-5.
   - The work **agrees**
2. Table 1 editions from the register: NFPA 70-2023, NFPA 79-2024, NFPA 70E-2024, NFPA 499-2024, UL 508A 3rd ed. 2018, UL 1449 5th ed. 2021 (SPD, not TVSS), UL 50 13th ed. 2015 plus UL 50E 3rd ed. 2020, NEMA 250-2020, MG 1-2021, IEEE 519-2022, EN 60204-1:2018, ANSI/A3 R15.06-2025, B11.19-2019, Z535.4-2023. Deleted: NFPA 61 (to NFPA 660-2025), UL 508C (to UL 61800-5-1), NEMA TP 1 (to 10 CFR 431), EN 954-1 (to ISO 13849-1:2023), JIC EMP-1 and IEEE 315. Added: ANSI B11.0-2023. Matching text changes in 3.2, 4.6, 4.7, 4.8, 5.1, 5.2, 6.6, 7.5, 8.3, 8.4, 8.7 and Appendix A.
   - The work **agrees**
3. Safety (IB-01 with the register's edition): 8.3 and 8.4 become PL d, Category 3, per ISO 13849-1:2023, not the 2006 edition the bulletin quotes; 'hardwired' comes out; Stop Category 0 or 1; 8.6 allows safety-rated controllers but not a standard PLC; PL calculation goes with the approval drawings. New Section 8 clause (8.9) requires an ANSI B11.0 risk assessment for every machine.
   - The work **agrees**
4. Standing deviations to write in, nine entries covering eight clauses: DEV-005 24 V DC control (6.9); DEV-007 as raised by DEV-021, IEC contactors with electronic overloads to 25 hp (7.7); DEV-008 LED pilot lights, green running and red fault (8.2); DEV-010 orange (Table 3); DEV-012 spring-clamp terminals with ferrules (6.10); DEV-014 TC-ER in stainless basket tray, washdown and packaging only (6.7); DEV-017 LED panel light (5.5); DEV-019 RJ45 door port (5.7, also 5.6). One-PO and denied entries stay out.
   - The work **agrees**
5. Networks and remote access: IB-05 governs because it cancels IB-02. 9.5 and 7.6 become EtherNet/IP only; 9.7 is marked 'Deleted' with its number kept; new clauses at the end of Section 9 cover the managed switch, plant-assigned IP addresses and the company access gateway. No cellular router option is carried in from IB-02.
   - The work **agrees**
6. Other bulletins: 7.8 no mercury, SCR or solid-state contactors with an upstream magnetic contactor (IB-03). 6.5 shielded XLPE VFD cable, RHW-2 or XHHW-2, 360-degree shield termination, dV/dt filter above 150 ft, with 6.1 limited to match (IB-04).
   - The work **agrees**
7. Table 4 from B. Green's picks: 1756-L8x, 5069-L3xxER, 5094, 1732E, PanelView Plus 7 Performance, PowerFlex 525, PowerFlex 755, Guardmaster SI and CI, 1606-XLE or XLS; items 3 (SLC 5/05) and 20 (modem) marked Deleted with numbers kept; makers updated to Eaton Bussmann and nVent HOFFMAN; added at the end: GuardLogix 1756-L8xES and Compact GuardLogix 5069-L3xxERS2, 100-C, 193-1E, 1492-P, 1783-CMS. 9.1 and 9.3 drop SLC 500 and RSLogix 5000/500; Studio 5000 v36.
   - The work **agrees**
8. Other updates: 4.6 surge protection required on machines with safety interlock circuits (NEC 670.6); 5.8 drops HRC and prohibited boundary in favor of a general NEC 110.16 label, plant applies the incident energy label; 7.1 moves to Table 12-12 premium efficiency; 5.4 drops vortex coolers; 1.4, 1.6 and Section 3 get the new contact and portal submittals. Clauses still good stay as written, such as 6.2 (NEC Table 310.16 is still the right table in 2023), 4.4, 4.5, 4.9, 5.3, 6.4, 6.8, 7.2 to 7.4, 7.9, 8.1, 8.8, 9.2, 11.1 to 11.4.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
