# Rebook a psychiatrist's two weeks of visits

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Records Specialists](../README.md) › everyday assignment for O\*NET task 22892

> **O\*NET task:** Schedule medical appointments for patients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Move 44 patients from an absent psychiatrist's clinics into open appointment slots before each one's deadline, and prepare the letters telling them the new times. |
|:---|:---|
| Employer (invented) | Kanawha Crossing Behavioral Health Center, Inc., Charleston, WV |
| To hand over | Completed rebooking list (Excel workbook) and patient letters (Word file) |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **4 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 4 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Medication Clinic scheduling, Health Records  
> **From:** Donna Harris, Manager, Health Records and Scheduling (dharris@kanawhacrossing.org)  
> **Date:** Thursday, September 17, 2026  
> **Re:** Dr. Romero out 9/21 to 10/2. Rebook his clinics today
>
> Dr. Romero is out from Monday, September 21 through Friday, October 2. He is back Monday, October 5. I need all 44 bumped visits rebooked by end of day.
>
> Attached:
>
> - Bump list, with patient contacts on the second tab
> - Brenda Bradley's nurse triage, done this morning
> - Open slots, 9/21 to 10/16, for Dr. Romero and the four prescribers covering. I froze these at noon, so what you see is yours to use
> - Scheduling protocol SCH-03
> - Letter form SCH-12
>
> Send me two files:
>
> 1. **The bump list (.xlsx), filled in.** Use the yellow columns. Add a tab called "By provider" with the new bookings sorted by provider, date and time. The front desks will print it, so give them time, patient, MRN, visit type, site and anything to arrange.
> 2. **The letters (.docx).** One file, one letter to a page, in bump list order, ready to print and mail Friday. Only for patients who get a letter under the protocol.
>
> Brenda and I ran the count and there is room for everyone inside their see-by dates. Place the tight ones first. If you fill slots straight down the list you will run out of the ones that matter.
>
> You don't need to key anything into the system. Nathan Schultz's desk will book from your slot IDs and start the calls at 8:00 Friday, so the list has to be right as it stands.
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SCH-03\_scheduling\_protocol.pdf](inputs/SCH-03_scheduling_protocol.pdf) · PDF, 6 KB
- [SCH-12\_appointment\_change\_letter.docx](inputs/SCH-12_appointment_change_letter.docx) · Word document, 38 KB
- [nurse\_triage\_romero\_bumps.docx](inputs/nurse_triage_romero_bumps.docx) · Word document, 38 KB
- [open\_slots\_0921-1016.csv](inputs/open_slots_0921-1016.csv) · CSV table, 12 KB
- [romero\_bump\_list\_0921-1002.xlsx](inputs/romero_bump_list_0921-1002.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [romero\_bump\_list\_0921-1002\_rebooked.xlsx](output/romero_bump_list_0921-1002_rebooked.xlsx) · Excel workbook, 20 KB
- [SCH-12\_letters\_romero\_2026-09-18.docx](output/SCH-12_letters_romero_2026-09-18.docx) · Word document, 41 KB

SCH-12\_letters\_romero\_2026-09-18.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCH-12_letters_romero_2026-09-18.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SCH-12_letters_romero_2026-09-18.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna,
>
> All 44 bumped visits are rebooked inside their see-by dates, each in its own slot. Nicole Fields (cancelled) and Ralph Chapman (already moved) stay on the list and are not booked. There are 11 calls and 33 letters. The letters are dated Friday, September 18.
>
> **Decision for you before 8:00 Friday**
>
> Five letter patients were due in Monday or Tuesday, and their letters may not arrive first. The protocol says letter only, so that is how I marked them. I recommend Nathan's desk also call them:
> - **Monday 9/21:** Tammy Skaggs, Lorene Burdette, and Kaylee and Mason Pauley (one call to their mother, Crystal)
> - **Tuesday 9/22:** Philip Withrow
>
> **For Nathan's desk on Friday**
> - **Tammy Skaggs:** Change her ride first. Her new visit is Friday 9/25 at 10:00. That is the fifth business day if the ride is changed Friday, and also her last day of medication. No other open slot fits.
> - **Darrell Kinder:** He is booked Monday 9/21 at 11:00. If he can't be reached Friday, S70510 (9/22, 1:30 PM) is open and still inside his 7 days.
> - **Travis Dolin:** His see-by date assumes he was discharged 9/17 as planned. Please confirm that when you call.
>
> **Exceptions**
> - **Earlier than the original date:** Alisha Boggess and Travis Dolin both moved up to 9/22. Nothing later fit within 7 days of discharge.
> - **Cover after Dr. Romero is back:** Jeremy Vance sees Ashley Carpenter on 10/6. His supply ends that day, and Dr. Romero's first Madison slot is 10/8.
>
> The Notes column shows where no other slot fits, or only an earlier one does. Check it before moving anyone who asks for a different time.
>
> Elena Morales uses a Spanish interpreter, but SCH-12 has no Spanish version, so her letter is in English.
>
> In the letters I wrote "Dr. James Romero" in the body and used credentials, such as "Anna Hansen, MD", in the appointment box.
>
> Files are in output/:
> - romero_bump_list_0921-1002_rebooked.xlsx
> - SCH-12_letters_romero_2026-09-18.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 44 visits sit in real, unshared open slots, on time and with a suitable prescriber. The 33 letters match the list. The one slip, a spare slot missing from a side note, changes no booking.
- **Nothing** (counts). All 44 patients have a valid, unshared appointment before their deadline with a suitable prescriber, and the 33 letters match the list. One note overlooks a second backup time, but that patient's booking is right.
- **Nothing**. All 44 visits sit in real, open, suitable slots by their deadlines, and the 33 letters match the list. One note overlooks a second backup time for one patient, but his booking is right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note for Cody Hager says his only spare slot is 9/21 at 9:00 AM. A second one also fits and is unused: 9/21 at 10:00 AM with Dr. Hansen in Charleston (S70426). His actual booking on 9/23 is correct. *(fact or figure)*

The verdict: All 44 visits are rebooked in valid, separate slots by their deadlines, and the 33 letters and the front-desk list match the bookings. The only fault is one patient's note, which overlooks a second backup slot; his booking is right.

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
| What it does best | All 44 patients get a real, unshared slot that fits their deadline, provider limits, site, payer and personal needs. | All 44 visits sit in real, unshared open slots inside their see-by dates, with prescriber limits, rides, injections and patient requests respected. | All 44 visits sit in real, unduplicated slots within their see-by dates, respecting prescriber limits, payers, rides, injections and patient requests. |
| What holds it back | One note wrongly says a patient has only one spare slot, when a second also fits. | The note on Cody Hager's spare slots misses one, and nothing summarizes the few riskiest bookings for Donna in one place. | One spare-slot note is wrong: it says Cody Hager has only one fallback slot when a second one exists. |
| Why this grade | Every booking works, all 33 letters match the list and go to the right person, and notes flag risks such as late mail. Most people doing this puzzle in a day would misplace at least one patient. | This is a tight puzzle where most people would misplace a patient or two. Here every booking holds up, the 33 letters match the list, and the notes warn the callers about tight cases. | This is a tight puzzle where most people would misplace a patient or two. Every booking holds up, the 33 letters go to the right people, and notes flag late mail and fallback slots. The only slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 44 visits sit in valid, separate openings within their deadlines, and the 33 letters are ready to mail. The flaws are only in side notes about backup openings; no booking, call or letter changes.
- **Nothing** (the middle answer). All 44 new appointments follow the clinic's rules and deadlines, and all 33 letters match them. The faults are in side notes about backup times, so no booking, call or letter changes.
- **Nothing**. All 44 new appointments follow the clinic's rules and deadlines, each in its own opening, and all 33 letters match the list. The faults are only in side notes about backup times; no booking, call or letter changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. Check the open-slot list, then reword Cody Hager's note to give both spare appointments on 9/21: 9:00 AM (S70412) and 10:00 AM with Dr. Hansen (S70426).
- **4 minutes** (counts). Check the open appointments again, then reword Cody Hager's note in the bump list to give both spares: 9/21 at 9:00 (S70412) and 10:00 with Dr. Hansen (S70426).
- **4 minutes**. Check the open slots, then reword Cody Hager's note on the Bump list tab to give both spare appointments on 9/21: 9:00 AM (S70412) and 10:00 AM with Dr. Hansen (S70426).

### Confirmed mistakes

Mistakes that matter:

1. Cody Hager's note says his only spare appointment is 9/21 at 9:00 AM. Dr. Hansen's 10:00 AM opening that morning (S70426) also fits. Staff told to rely on the notes would miss it, and his medication runs out 9/24. *(fact or figure)*

Slips that would do no harm:

1. The message says the Notes column flags everyone whose only other openings are earlier. Four such patients have no such flag: Evelyn Samples, Jenna Harless, Leonard Moss and Victoria Eads. Their bookings are still valid. *(missing)*

The verdict: All 44 patients are rebooked in valid, separate slots by their deadlines, and the 33 letters and the provider list match the bookings. The one notable error is a note that hides a second fallback appointment for a patient whose medication runs out soon.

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
| What it does best | All 44 patients get a real, separate, permitted slot by their deadline, with the tightest cases placed correctly and matching letters ready to mail. | All 44 patients are validly rebooked in separate slots by their deadlines, and the 33 letters match the list and are ready to mail. | All 44 visits sit in real, unshared slots within their deadlines, and the 33 letters match the list and are ready to mail. |
| What holds it back | Cody Hager's note wrongly says he has one spare slot, so staff could miss a second option before his medication runs out. | Cody Hager's note names one spare appointment when two fit, and the message overstates how completely the notes flag limited options. | Cody Hager's note names only one spare appointment when a second also fits, which could mislead staff if he needs to move. |
| Why this grade | Every booking holds up against a dense set of rules, where most people would misplace one or two. It also warns that some letters will arrive too late. The wrong backup note affects no actual booking. | Every booking works under a tangle of rules where most people would slip at least once. It also warns that some letters may arrive too late. The errors affect only backup notes, not any appointment. | The hard part, fitting 44 patients into limited openings under many rules, is right throughout. It also warns which letters may arrive too late. The one notable mistake is in an optional backup note, not a booking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 44 bookings by script against the open slots file: every slot ID exists, is used once, and matches on date, time, provider and site. No SDA slot was used.
- Tested each booking against SCH-03 (slot type, age, C-II, buprenorphine, clozapine, payer, site, telehealth, comments, injection window, NEMT and interpreter notice): all pass.
- Worked out the see-by dates myself (HFU 7 days, NEW 10 business days skipping 10/12, refills 30 days, supply and injection dates): all agree.
- Own-provider rule: every follow-up with a see-by date of 10/5 or later is with Dr. Romero, except Vance. No Romero slot in Madison falls by 10/6, so that exception is right.
- Notify: 11 calls (new visit by 9/24, or no mail) and 33 letters. Correct, including Lilly as a call.
- Fields and Chapman are left unbooked, and the original columns and Contacts tab are unchanged from the input.
- Letters: 33 pages, one per page, in bump list order. Addressee, address, old and new date and time, provider, site address and optional paragraphs were checked by script against the list, with no mismatches.
- By provider tab: 44 rows, sorted correctly, matches the bump list, has the requested fields and prints on one page.
- Compared the 'no other slot' and 'only spare' notes with the slots still unused: all hold except the Hager note.

Inspector 2:

- Checked all 44 bookings by code against the open slots and SCH-03 (visit type, slot type, site, age, payer, C-II/buprenorphine/clozapine limits, appointment comments, notice for rides and interpreters, injection windows): all pass, with no slot used twice and no SDA slot used
- Recalculated every see-by date (HFU +7 days, NEW 10 business days skipping 10/12, refills +30 days, supply date, injection day): all correct
- Own provider or cover: follow-ups due on or after 10/5 go to Dr. Romero where a slot fits; Vance is the only follow-up exception and is explained
- Call or Letter: 11 calls and 33 letters, matching the 7-day rule and the no-mail request
- Cancelled (Fields) and Rescheduled (Chapman) rows left unbooked; original columns and Contacts tab unchanged
- By provider tab: 44 rows match the bump list exactly and are sorted by provider, date and time; it prints on one page
- Letters: 33 letters on 33 pages in bump list order; addressee, address, old and new date and time, provider, site, and ride/interpreter/telehealth paragraphs all match the list
- Tested the spare-slot claims in Notes and the message against the unused slots: one is wrong (Hager)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 44 of the 46 rows are rebooked, each in its own slot, none after its see-by date. Nicole Fields (cancelled) and Ralph Chapman (already moved to 10/14) stay on the list unbooked. A solver confirmed that a complete placement exists under every protocol rule.
   - The work **agrees**
2. 15 follow-ups return to Dr. Romero, because their see-by date is 10/5 or later and he has a fitting slot: Burdette, Harless, Meadows, Roger and Peggy Javins, Thaxton, Holstein, Bird, Gunnoe, Selbe, Priddy, Bess, Barker, Bragg, Nelson. The other 29 go to covering prescribers.
   - The work **agrees**
3. Seven patients have only one slot that works under the protocol: Boggess 9/22 10:00 Tesfaye St. Albans (S70531); Dolin 9/22 10:00 Carpenter Madison (S70475); Lovejoy 9/23 10:30 Hart St. Albans (S70580); Tincher 9/30 3:30 Tesfaye Charleston (S70916); Holstein 10/5 3:30 Romero Charleston (S71091); Vance 10/6 11:30 Carpenter Madison (S71126); Bragg 10/8 3:30 Romero Madison (S71371).
   - The work **agrees**
4. Kaylee and Mason Pauley take Dr. Tesfaye's back-to-back 3:30 and 4:00 slots on 9/28 in Charleston, in either order (S70769, S70776). Roger and Peggy Javins get consecutive Dr. Romero slots in Madison, 1:00 and 1:30 on 10/8 or 1:30 and 2:00 on 10/15.
   - The work **agrees**
5. See-by dates that need working out. Hospital follow-ups, discharge plus 7 days: Kinder 9/22, Boggess 9/23, Dolin 9/24. New evaluations, 10 business days skipping the 10/12 closure: Withrow 10/6, Ballard 10/8, Morales 10/13, Haddad 10/14, Hunter 10/16. Refills on file: original date plus 30 days.
   - The work **agrees**
6. Only two patients need to move earlier than their original date: Boggess (9/23 to 9/22) and Dolin (9/24 to 9/22).
   - The work **agrees**
7. Notify is Call for new dates through 9/24 and for Brandi Lilly on any date (no-mail request); all others get a letter dated 9/18/2026. The letter count depends on the slots chosen, from 31 to 37, and must match the Letter rows. Letters for both Pauleys, Cogar, Tincher and Bragg go to the parent or guardian.
   - The work **agrees**
8. Arrange column: NEMT for Skaggs, Ballard, Young and Barker, none booked before 9/24; INTERPRETER for Morales (Spanish) and Bess (ASL). Skaggs can only go on 9/24 10:30 with Hansen or 9/25 10:00 with Hart.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
