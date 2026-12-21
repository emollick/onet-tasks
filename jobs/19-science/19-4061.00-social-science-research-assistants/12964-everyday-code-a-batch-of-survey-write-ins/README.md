# Code a batch of survey write-ins

[All jobs](../../../README.md) › [Science](../../README.md) › [Social Science Research Assistants](../README.md) › everyday assignment for O\*NET task 12964

> **O\*NET task:** Code data in preparation for computer entry.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn the handwritten answers on 132 household survey forms into numeric codes, using the project codebook, so a keyer can enter them. |
|:---|:---|
| Employer (invented) | Upper Licking Community Action Council, Inc., West Liberty, KY |
| To hand over | Excel workbook with coding sheet and decisions log |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#needs-survey** · Friday, December 11, 2026
>
> **Rosa Harrison** 8:41 AM  
> Morning Ama. Batch 4 of the household needs survey is ready to code. It's the last one, 132 forms. Ingrid coded the first three before she moved over to Head Start, so this one is yours.
>
> **Rosa Harrison** 8:43 AM  
> Please code all the write-ins: county, job, heating fuel "other", Q14 and Q19. Kai typed them up with the circled answers you need for the skips. Go by codebook v3. The last section has the layout.
>
> **Ingrid Murray** 8:50 AM  
> My decisions log for batches 1 to 3 is in there too. I left a couple of answers at 95 because I only had one or two of each. If batch 4 brings enough of them to open a code, go ahead and open it. Section 7 says how.
>
> **Delia Myers** 8:56 AM  
> I start keying Wednesday morning. I key straight down the sheet, so one row per form and nothing blank please. If any old forms change, put the form numbers in the log and I'll fix them in the file.
>
> **Rosa Harrison** 9:02 AM  
> So what we need back is one Excel workbook (.xlsx) with two sheets:
> 1. Codes: all 132 forms, ready for Delia to key
> 2. Decisions: your batch 4 entries, same columns as Ingrid's, numbered on from hers
>
> Initials are AW. End of day Tuesday is fine.
>
> **Rosa Harrison** 9:03 AM  
> Files:
> - HNS2026_batch4_writeins.xlsx
> - HNS2026_writein_codebook_v3.docx
> - HNS2026_coding_decisions_b1-3.xlsx
> - HNS2026_questionnaire.pdf (blank form, so you can see the questions)

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HNS2026\_batch4\_writeins.xlsx](inputs/HNS2026_batch4_writeins.xlsx) · Excel workbook, 17 KB
- [HNS2026\_coding\_decisions\_b1-3.xlsx](inputs/HNS2026_coding_decisions_b1-3.xlsx) · Excel workbook, 7 KB
- [HNS2026\_questionnaire.pdf](inputs/HNS2026_questionnaire.pdf) · PDF, 6 KB
- [HNS2026\_writein\_codebook\_v3.docx](inputs/HNS2026_writein_codebook_v3.docx) · Word document, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HNS2026\_batch4\_codes.xlsx](output/HNS2026_batch4_codes.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosa, Batch 4 is coded and ready for Delia. The workbook has two sheets:
> - **Codes:** all 132 forms, one row each in form order, with no blanks.
> - **Decisions:** entries 26 to 53, carrying on from Ingrid's.
>
> **Two new codes**
> - **Q14 code 20, caring for a sick, disabled or elderly adult.** There are five forms in this batch, plus two of Ingrid's 95s.
> - **Q19 code 11, had to apply online.** There are four forms in this batch, plus one of Ingrid's 95s.
>
> Both need adding to the codebook and to Delia's list of valid codes.
>
> **Delia, three old forms change in the file:**
>
> | Form | Column | From | To |
> |---|---|---|---|
> | 2-031 | Q14A | 95 | 20 |
> | 3-077 | Q14B | 95 | 20 (Q14A stays 01) |
> | 3-052 | Q19A | 95 | 11 |
>
> **What stayed at 95:** seven answers in this batch, all in the log. Three kinds now have two forms each, one short of a code:
> - loose dogs (3-019, 4-056)
> - nothing for young people to do (3-090, 4-116)
> - afraid of or stopped by a partner, on Q19 (1-090, 4-080)
>
> Form 4-072 (landlord wouldn't let the crew in) could join that last pair if you count it as "someone else stood in the way". That would make three and open a code. I kept it separate.
>
> **Rosa, please look at these before Wednesday.** I made a call on each, and you may see it differently:
> - **4-100, job "DoorDash":** I coded it 53, delivery driving. Read strictly as only an employer, it would be 98.
> - **4-103, "baseboard heat":** I coded it 1, electric. They didn't name the fuel, so 8 is the cautious choice.
> - **4-089, "No insurance":** I coded it 09, health insurance. They didn't say which kind.
> - **4-106, SSI stopped "and they say I owe them":** I coded it 15 and 16, counting the overpayment as a debt.
>
> I didn't have the SOC manual to hand, so the job codes are from my knowledge of the 2018 groups. The less obvious ones to check are 911 dispatcher (43), school bus monitor (33), library assistant (43) and assistant store manager (41).
>
> FLAG is 1 on 32 forms, each of them in the batch 4 log. All entries are dated today, 12/11.
>
> The workbook is `output/HNS2026_batch4_codes.xlsx`.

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

- **Nothing**. All 132 forms are coded with no blanks and the codes follow the codebook. Both new codes are properly opened, the older forms to change are listed, and judgement calls are explained. Delia can key from it.
- **Nothing** (counts). All 132 forms are coded with no blanks, and the codes follow the codebook and earlier decisions. Both new codes are justified, the older forms to change are listed, and the judgement calls are explained. It can be keyed now.
- **Nothing**. All 132 forms are coded with no blanks and follow the codebook. The two new codes are justified, the old forms to change are listed, and judgement calls are explained. Delia can key from it as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 132 forms are coded by the codebook, with no blanks and leading zeros kept, ready to key. The log opens the two new codes correctly, names the three earlier forms to change, and explains the close calls. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 132 forms are coded correctly against the codebook, including the tricky job codes, skips and both new codes with old forms traced. | All 132 forms are coded by the codebook, including tricky skips, jobs and two properly opened new codes with old forms listed for correction. | All 132 forms are coded correctly to the codebook, including tricky job codes, and both new codes are opened with the earlier forms to change. |
| What holds it back | A few judgment calls, such as baseboard heat and the second code on 4-012, are hedged or debatable, though all are logged. | The two new-code entries pack definitions, form lists and file changes into dense cells, so Delia must hunt for the old-form corrections. | A few judgment calls, such as "baseboard heat" read as electric, are assumptions, and the two new-code log entries are dense to read. |
| Why this grade | The sheet can be keyed as it stands: every box filled, codes stored as text, flags matching the log. It opened two justified new codes and named the old forms to change. Most coders would slip somewhere in 132 forms. | Checked against the typed answers, the codes hold up throughout, nothing is blank, flags match the log, and hard calls are explained. Most experienced coders would slip on several of these 132 forms. | Every form is filled in and ready to key, with no mistake that matters. The hard cases follow the rules and past decisions, and old forms needing changes are listed. Most coders would slip on several of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 132 forms are coded in order with no blanks, and the codes follow the codebook when compared with the written answers. New codes, changes to old forms and judgement calls are clearly logged, so typing can start.
- **Nothing** (counts). All 132 forms are coded by the codebook with no blanks, ready to key. New codes and changes to old forms are logged clearly. The few debatable answers are reasonable calls, openly explained.
- **Nothing**. All 132 forms are coded by the rulebook with no blanks. The log explains the new codes and names the three old forms to change. The few judgement calls are reasonable and clearly pointed out, so data entry can start.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 132 forms are coded by the codebook, with nothing blank and the layout ready to key. Both new codes are opened correctly, the old forms to change are listed, and judgement calls are logged and raised. No mistakes were found.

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
| What it does best | All 132 forms are coded by the codebook's rules, including the skip traps, and both new codes are opened with every affected old form listed. | All 132 forms are coded by the codebook, including tricky skips, job groups and two new codes traced back to earlier batches. | Codes all 132 forms accurately, opens both justified new codes, and tells Delia exactly which three older forms to change. |
| What holds it back | A few judgment calls, such as "baseboard heat" coded as electric, lean on assumption and still need Rosa's ruling before keying. | Job codes were assigned from memory rather than checked against the official manual, leaving Rosa a few to confirm. | A few calls, such as "baseboard heat" as electric, lean on a guess the codebook discourages, though each is openly flagged. |
| Why this grade | I checked the codes against the typed answers and found no real errors. The sheet can be keyed as it stands, flags match the log, and doubtful calls are openly listed. Most experienced coders would slip somewhere across 132 forms. | The sheet can be keyed as it stands, with no coding mistakes that matter. New codes, old-form changes and doubtful calls are all logged and explained; most experienced coders would slip somewhere across 132 forms. | The sheet can be keyed straight away: complete, no blanks, skips and tricky jobs handled correctly. New codes pull in the right older forms, and doubtful calls are explained. Most coders would slip on several of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coded all 132 forms by hand from the codebook and log, then compared with the Codes sheet: no code I could show to be wrong
- Form order, count, column widths, text format, blanks: 4-001 to 4-132 in order, all boxes filled, leading zeros kept as text
- Skips (Q5 to Q6, Q18 to Q19), blanks, and 00 after 94/96/97/98/99: all correct, including 4-015, 4-020, 4-058, 4-062 and 4-094
- SITE and county FIPS, including community names and the Carter and Bath forms (900): all correct
- Q6 against 2018 SOC major groups (911 dispatch 43, bus monitor 33, library assistant 43, assistant store manager 41, phlebotomist 31, conservation tech 19): correct
- Q9 write-ins (gas well 2, K1 6, fuel oil 7, corn 7, wood & electric 4, two circled only 8): follow the codebook; baseboard heat is a judgement call and is disclosed
- New codes: Q14 code 20 has 7 forms and Q19 code 11 has 5, counting earlier 95s; numbers are next in sequence and the three old-form changes are right
- Other 95 groups (loose dogs, nothing for youth, partner): two forms each, correctly left unopened
- FLAG against log: 32 flagged forms match exactly the batch 4 forms in the log
- Decisions entries 26 to 53: columns match Ingrid's, quotations match the write-ins, and codes match the Codes sheet
- Message claims (counts, seven 95s, change table, open calls): all match the workbook; DoorDash as 53 rather than 98 is a disclosed judgement call
- Decisions page images: text readable, nothing cut off

Inspector 2:

- Coded all 132 forms independently from codebook v3 and the batch 1-3 log, then compared every cell. Only two forms differed: 4-034 (a possible extra 01) and 4-106 (the extra 16). Both are defensible readings, and 4-106 is logged and raised in the message.
- Layout: 12 columns in codebook order, 132 forms in form order, no blank cells, every code stored as text with its leading zeros, and 00 in the slots after special codes.
- SITE and CNTY: all 132 match, including communities written instead of counties, and Carter and Bath coded 900.
- Skips follow the circled numbers, including the hard cases: 4-015 and 4-058 (job written but retired), 4-094 (Q5 blank, job filled in), and 4-020 and 4-062 (Q18 and Q19 blank).
- Q6 groups agree with my knowledge of the 2018 SOC, including 911 dispatcher 43, school bus monitor 33, library assistant 43, pharmacy tech 29, phlebotomist 31 and conservation tech 19.
- Q9 write-ins were recoded correctly: LP and bottled gas 3, K1 6, fuel oil and corn 7, two fuels circled 8. Baseboard heat (4-103) as 1 is a judgement call, logged and raised in the message.
- New codes: Q14 20 is on 5 batch 4 forms plus 2-031 and 3-077. Q19 11 is on 4 batch 4 forms plus 3-052. The three-form threshold, the numbering and the old-form changes are all correct.
- The seven answers left at 95 are all in the log. None of their kinds reaches three forms when the old 95s are counted.
- Decisions sheet: entries 26 to 53 carry on from 25 in Ingrid's columns. Every quoted answer matches its source exactly, and every logged code matches the Codes sheet.
- FLAG is 1 on 32 forms, exactly the batch 4 forms entered in the log. The message's counts and its change table agree with the workbook.
- Looked at page images 1, 4 and 5 of the workbook: readable, with no cut-off or overlapping content that loses information.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The Codes sheet has 132 rows (4-001 to 4-132) and 12 columns in section 8 order, text codes with leading zeros, no blank cells, CODER = AW. Counties: 063=16, 153=20, 165=16, 175=40, 205=22, 237=16, 900=2 (community names mapped; Carter and Bath are 900).
   - The work **agrees**
2. Q14 new code 20 (caring for an adult family member) must be opened: batch 4 forms 4-009, 4-048, 4-087, 4-108, 4-125 plus earlier 95s 2-031 and 3-077, seven forms in all. 2-031 becomes 20; 3-077 becomes 01, 20.
   - The work **agrees**
3. Q19 new code 11 (had to apply online, no internet, device or skill) must be opened: 4-024, 4-037, 4-065, 4-082 plus earlier 3-052, five forms in all.
   - The work **agrees**
4. Answers that stay 95 and are logged: Q14 4-056, 4-116, 4-118, 4-128, 4-132; Q19 4-072, 4-080. Loose dogs (3-019, 4-056) and nothing for young people to do (3-090, 4-116) reach only two forms each, so no code opens. All 95 and new-code forms carry FLAG 1 (16 forms at least); log numbering starts at 26.
   - The work **agrees**
5. Q6 counts: 11=2, 19=1, 21=3, 25=4, 29=4, 31=6, 33=4, 35=4, 37=3, 39=3, 41=3, 43=7, 45=2, 47=3, 49=3, 51=3, 53=6, 96=68, 98=2, 99=1. 96 follows Q5 = 4 to 8, including 4-015 and 4-058 which have an old job written in. 4-020 is 99 and 4-094 is coded 49 (Q5 blank). 98 is 4-016 (state worker) and 4-076 (hospital). Less obvious SOC groups: dispatcher and mail carrier 43, bus monitor 33, own-farm farmer 11, paid farm hand 45, retail assistant manager 41, fast-food manager 11, fast-food shift leader 35, phlebotomist, medical and dental assistants 31. 4-117 library assistant is 43; 25 (library technician) is defensible.
   - The work **agrees**
6. Q9 counts: 1=66, 2=11, 3=11, 4=26, 5=7, 6=3, 7=3, 8=2, 9=3. 7 stays only for fuel oil (4-054), no heat (4-096) and corn stove (4-124); 8 is 4-052 and 4-123; geothermal 4-046 is 1 by the log; gas off a well (4-006, 4-090) is 2.
   - The work **agrees**
7. Q14 counts across three slots: 00=223, 01=9, 02=10, 03=11, 04=9, 05=12, 06=9, 07=14, 08=12, 09=16, 10=6, 11=5, 12=6, 13=6, 14=3, 15=4, 16=9, 17=2, 18=5, 19=3, 20=5, 94=6, 95=5, 97=2, 98=1, 99=3. Q19 counts across two slots: 00=126, 01=10, 02=10, 03=8, 04=7, 05=7, 06=4, 07=7, 08=5, 09=3, 10=2, 11=4, 95=2, 96=66, 98=1, 99=2. Small differences on judgement answers are acceptable when logged.
   - The work **differs, and the work is right**: Only Q14 code 16 (10, not 9) and 00 (222, not 223), from the logged call on 4-106.
8. Full key as form:SITE/CNTY/Q6/Q9/Q14A/Q14B/Q14C/Q19A/Q19B. 4-001:1/175/33/1/03/00/00/02/00; 4-002:1/175/96/4/01/08/00/96/00; 4-003:1/175/96/3/08/09/00/01/00; 4-004:1/175/41/1/02/00/00/96/00; 4-005:1/175/31/3/12/00/00/06/04; 4-006:1/175/96/2/06/00/00/03/00; 4-007:1/175/96/1/02/05/00/96/00; 4-008:1/175/53/4/04/07/00/96/00; 4-009:1/175/96/1/20/00/00/10/00; 4-010:1/175/29/1/94/00/00/96/00; 4-011:1/175/45/4/09/00/00/02/00; 4-012:1/175/96/5/15/01/00/04/00; 4-013:1/175/43/1/05/00/00/96/00; 4-014:1/175/96/3/01/00/00/08/00; 4-015:1/175/96/1/09/00/00/96/00; 4-016:1/175/98/1/99/00/00/96/00; 4-017:1/175/35/3/11/14/00/01/00; 4-018:1/175/96/1/10/07/00/05/00; 4-019:1/175/51/1/16/00/00/96/00; 4-020:1/175/99/9/98/00/00/99/00; 4-021:1/175/96/4/15/00/00/07/00; 4-022:1/175/43/1/12/00/00/96/00; 4-023:1/175/96/6/06/00/00/03/00; 4-024:1/175/96/1/18/00/00/11/00; 4-025:2/175/25/1/13/00/00/96/00; 4-026:2/175/47/4/94/00/00/96/00; 4-027:2/175/96/1/05/00/00/03/00; 4-028:2/175/37/1/03/05/00/06/00; 4-029:2/175/53/1/01/10/00/02/00; 4-030:2/175/31/3/13/00/00/96/00; 4-031:2/175/96/1/02/07/00/05/07; 4-032:2/165/39/4/07/00/00/96/00; 4-033:2/175/45/4/04/00/00/01/00; 4-034:2/175/96/1/16/00/00/08/00; 4-035:2/175/31/1/09/00/00/96/00; 4-036:2/175/25/4/02/00/00/96/00; 4-037:2/175/49/1/12/00/00/11/00; 4-038:2/175/96/5/99/00/00/96/00; 4-039:1/063/33/1/07/18/00/96/00; 4-040:1/063/96/3/10/00/00/96/00; 4-041:1/063/96/4/08/09/00/01/00; 4-042:1/063/11/4/01/00/00/96/00; 4-043:1/063/96/1/03/08/15/03/00; 4-044:1/063/31/6/17/00/00/04/00; 4-045:1/063/96/5/01/09/00/08/00; 4-046:1/063/43/1/18/00/00/96/00; 4-047:1/063/96/1/10/08/00/09/00; 4-048:1/063/96/3/20/00/00/96/00; 4-049:1/063/53/4/02/00/00/96/00; 4-050:1/063/25/1/16/00/00/96/00; 4-051:1/063/96/4/97/00/00/96/00; 4-052:1/063/96/8/05/00/00/07/00; 4-053:3/165/96/1/06/00/00/01/00; 4-054:3/165/96/7/09/00/00/96/00; 4-055:3/165/96/3/07/00/00/05/00; 4-056:3/165/96/4/95/00/00/96/00; 4-057:3/165/96/1/08/06/11/96/00; 4-058:3/165/96/1/03/00/00/04/00; 4-059:3/165/96/2/94/00/00/96/00; 4-060:3/165/31/1/01/00/00/96/00; 4-061:3/165/96/4/14/00/00/04/00; 4-062:3/165/96/1/97/00/00/99/00; 4-063:3/165/96/1/06/00/00/03/00; 4-064:3/165/96/5/19/00/00/96/00; 4-065:3/165/96/1/04/03/09/11/05; 4-066:3/165/96/5/08/00/00/96/00; 4-067:2/237/29/1/16/09/00/96/00; 4-068:2/237/96/1/13/00/00/01/00; 4-069:2/237/35/4/02/03/07/02/00; 4-070:2/237/21/1/12/00/00/96/00; 4-071:2/237/96/1/07/02/00/05/00; 4-072:2/237/53/3/06/00/00/95/00; 4-073:2/237/96/1/16/00/00/96/00; 4-074:2/237/37/4/04/00/00/96/00; 4-075:2/237/39/4/05/00/00/96/00; 4-076:2/237/98/1/07/00/00/06/00; 4-077:2/237/96/1/10/09/00/07/00; 4-078:2/237/96/6/13/03/00/08/00; 4-079:2/237/35/1/01/00/00/96/00; 4-080:2/237/96/1/11/19/00/95/00; 4-081:4/153/96/5/04/00/00/96/00; 4-082:4/153/96/5/04/09/00/11/00; 4-083:4/153/96/1/02/00/00/02/00; 4-084:4/153/96/2/14/11/00/01/00; 4-085:4/153/96/4/08/00/00/02/09; 4-086:4/153/47/1/17/00/00/96/00; 4-087:4/153/96/1/20/00/00/10/00; 4-088:4/153/96/2/03/00/00/96/00; 4-089:4/153/41/4/09/00/00/96/00; 4-090:4/153/96/2/16/00/00/09/00; 4-091:4/153/96/3/03/04/00/03/02; 4-092:4/153/96/1/94/00/00/96/00; 4-093:4/153/96/4/16/00/00/96/00; 4-094:4/153/49/4/02/00/00/96/00; 4-095:4/153/96/1/11/00/00/96/00; 4-096:4/153/37/7/06/00/00/02/00; 4-097:4/153/96/1/08/07/00/05/00; 4-098:4/153/96/9/99/00/00/96/00; 4-099:1/205/41/1/05/16/00/02/00; 4-100:1/205/53/1/07/00/00/96/00; 4-101:1/205/31/2/16/05/00/96/00; 4-102:1/205/96/1/05/00/00/03/00; 4-103:1/205/33/1/02/00/00/96/00; 4-104:1/205/96/2/04/00/00/01/00; 4-105:1/205/21/1/05/00/00/96/00; 4-106:1/205/96/1/15/00/00/07/00; 4-107:1/205/47/4/09/08/00/96/00; 4-108:1/205/29/2/20/00/00/96/00; 4-109:1/205/43/1/18/00/00/96/00; 4-110:1/205/11/1/12/00/00/03/00; 4-111:1/900/49/1/94/00/00/96/00; 4-112:2/205/43/1/13/07/00/96/00; 4-113:2/205/96/1/10/04/00/08/01; 4-114:2/205/35/2/12/00/00/06/00; 4-115:2/205/39/1/09/00/00/96/00; 4-116:2/205/51/1/95/00/00/96/00; 4-117:2/205/43/2/01/00/00/96/00; 4-118:2/205/29/1/95/00/00/96/00; 4-119:2/205/96/1/19/00/00/07/00; 4-120:2/205/25/1/07/00/00/96/00; 4-121:5/175/21/4/08/09/00/96/00; 4-122:5/063/96/4/03/00/00/01/00; 4-123:5/237/96/8/05/03/07/05/00; 4-124:5/165/33/7/13/00/00/96/00; 4-125:5/900/96/1/20/00/00/02/00; 4-126:5/153/43/1/94/00/00/96/00; 4-127:5/175/96/3/09/00/00/98/00; 4-128:5/205/96/2/95/00/00/04/00; 4-129:5/153/51/4/18/05/00/96/00; 4-130:5/175/53/1/06/00/00/04/00; 4-131:5/237/96/4/08/06/00/07/00; 4-132:5/063/19/9/95/00/00/96/00
   - The work **differs, and the work is right**: Only 4-106 differs: "they say I owe them" also coded 16, debt; defensible, logged and raised with Rosa.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
