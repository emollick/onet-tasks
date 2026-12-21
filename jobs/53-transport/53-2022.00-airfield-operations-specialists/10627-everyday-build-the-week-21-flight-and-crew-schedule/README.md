# Build the week 21 flight and crew schedule

[All jobs](../../../README.md) › [Transport](../../README.md) › [Airfield Operations Specialists](../README.md) › everyday assignment for O\*NET task 10627

> **O\*NET task:** Collaborate with others to plan flight schedules and air crew assignments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of approved trip requests into a flight schedule, with aircraft, crews and reserve pilots assigned, for a Memphis health system's own flight department. |
|:---|:---|
| Employer (invented) | Chickasaw Valley Health System, Flight Operations, Memphis, TN |
| To hand over | Excel workbook (Schedule, Crew, Aircraft tabs) and one-page PDF of the schedule |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **25 minutes**, so 93.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order FO-26-0388**  
> **Queue:** Flight Operations, scheduling  
> **Opened by:** Joyce Tesfaye, Flight Operations Manager, Chickasaw Valley Health System (MEM)  
> **Opened:** Wed 13 May 2026, 10:05  
> **Due:** Thu 14 May 2026, 14:00  
> **Subject:** Week 21 flight schedule and crew assignments (18–24 May)
>
> Hi! It's that time again. Could you build next week's flight schedule and crew roster for me? Monday the 18th through Sunday the 24th, though we're dark from Saturday for Memorial Day weekend, so really it's Monday to Friday.
>
> Everything should be attached: the trip requests, Homer's aircraft forecast, the pilot currency sheet (the calendar is on the second tab), airports and block times, and Section 4 of the manual. Oh, and Robert sent me some crew notes yesterday, I've put that email in too. Please work his asks in if you can.
>
> All of the approved trips need to go. We're down an airplane for part of the week so you'll be doubling teams up, which is fine, they're used to it.
>
> What I need back:
>
> 1. An Excel workbook set up like last week's (attached), same three tabs: Schedule, Crew, Aircraft. Crews need leg times, tail, PIC and SIC, and report and release times. And a reserve pilot every weekday please.
> 2. A one-page PDF of the Schedule tab. That goes on the hangar board and out to the clinic coordinators.
>
> If there's anything Robert should know before he signs, just put a line or two under the Crew table.
>
> I publish at 4 on Thursday, so 2:00 gives him time to look it over. Thank you!! You're a lifesaver.
>
> Joyce  
> ext. 4471

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Edwards\_crew\_notes\_wk21.eml](inputs/Edwards_crew_notes_wk21.eml) · email, 1 KB
- [FOM\_Section\_4\_Scheduling.pdf](inputs/FOM_Section_4_Scheduling.pdf) · PDF, 43 KB
- [Maintenance\_forecast\_wk21.pdf](inputs/Maintenance_forecast_wk21.pdf) · PDF, 41 KB
- [airports\_and\_block\_times.xlsx](inputs/airports_and_block_times.xlsx) · Excel workbook, 11 KB
- [pilot\_currency\_and\_calendar.xlsx](inputs/pilot_currency_and_calendar.xlsx) · Excel workbook, 8 KB
- [trip\_requests\_wk21.xlsx](inputs/trip_requests_wk21.xlsx) · Excel workbook, 8 KB
- [week20\_schedule\_published.xlsx](inputs/week20_schedule_published.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [week21\_schedule\_18-24\_May\_2026.pdf](output/week21_schedule_18-24_May_2026.pdf) · PDF, 35 KB
- [week21\_schedule\_18-24\_May\_2026.xlsx](output/week21_schedule_18-24_May_2026.xlsx) · Excel workbook, 12 KB

week21\_schedule\_18-24\_May\_2026.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="week21_schedule_18-24_May_2026.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Joyce,
>
> The Week 21 workbook and the one-page board PDF are ready. All 21 approved trips fly, every weekday has a reserve pilot, and everything is inside the Section 4 limits.
>
> **Robert's asks, all worked in**
> - **Soo-ah:** she is PIC on the PC-12 Wednesday, Thursday and Friday. Robert is in her right seat Thursday on line B (Tupelo and Columbus).
> - **Robert:** he is on reserve Friday, and also Tuesday and Wednesday. His Tuesday safety meeting falls inside that reserve, which the calendar allows.
> - **Austin and Sanjay:** neither flies Monday after the Sunday night Jackson pickup. Sanjay is off. Austin starts reserve at 0730 and is off Friday, after five duty days in a row.
> - **Natalie:** her first duty after Wichita is the Wednesday evening Little Rock trip.
>
> **What Robert should know before he signs** (also under the Crew table)
> - **Thin reserve Monday and Thursday:** Austin was the only PIC left for reserve, and he is PIC on the PC-12 only. Monday the PC-12 is in maintenance, so nobody could replace a King Air PIC. Thursday Robert would have to move over.
> - **Little Rock depends on Natalie:** all seven pilots are on duty Wednesday, and she is the only free PIC with PC-12 night currency. She needs to be back in Memphis by 0620 Wednesday; her airline flight is due Tuesday at 2130.
>
> **Tight spots for you**
> - **Monday, Tupelo:** the Hematology/Oncology team is ready at 1530 but leaves at 1655, because the plane collects Orthopedics in Columbus first. That 85-minute wait is close to the 90-minute limit, so please let their coordinator know.
> - **Wednesday, PC-12:** it has 50 minutes in Memphis between the day trip and Little Rock; the minimum is 45.
> - **Thursday, Chattanooga:** this is N214CV's first trip after its inspection. Homer has it back Wednesday at 2000, and it leaves at 0720.
> - **N219CV:** it ends the week with 2.8 hours to its inspection, against the 2.0 minimum. It can't take an extra trip.
>
> **Before you post it**
> - The header says "Published Thu 14 May 2026", like last week's, so hold the PDF until Robert signs. If he changes anything on the Schedule tab, the PDF needs to be exported again.
> - I assumed the Orthopedics instrument case and the Rheumatology drug cooler fly both ways. The requests don't say.
>
> Files are in output/:
> - week21_schedule_18-24_May_2026.xlsx
> - week21_schedule_18-24_May_2026.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every approved trip is covered, and the crews, rest, aircraft hours and times hold up. The one gap is in a fallback note for an unlikely delay, which the chief pilot would sort out himself if it happened.
- **Nothing** (counts). Every approved trip is covered, and crews, rest, aircraft hours and loads meet the rules. The one gap is in a fallback note for an unlikely delay, when crews would be reworked anyway. The schedule itself is sound.
- **Nothing**. Every approved trip is flown on time, and crews, rest, aircraft hours and reserves all meet the manual. The only gap is in a note about an unlikely backup, and any replanning then would recheck the crews anyway.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The backup plan for Wednesday's evening flight is incomplete. Moving Soo-ah in for Natalie would pair her with Sanjay, which the manual forbids because both have under 100 hours on the PC-12. The note should say Wednesday's co-pilots must also change. *(reasoning or advice)*

The verdict: The schedule can be used as it stands: every approved trip flies on time, within aircraft, crew and rest limits, and all of Robert's requests are met. The only flaw is a backup-plan note that leaves out one further crew change.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every approved trip is flown within all aircraft, crew, rest and pairing limits, and each of the chief pilot's requests is met. | Every approved trip is flown with legal crews, rest, loads and aircraft hours, and all of Robert's requests are met. | Every approved trip is flown within all aircraft, pairing, rest, duty-day and currency limits, and all of Robert's requests are met. |
| What holds it back | The Wednesday evening backup note omits that swapping in Soo-ah also means changing co-pilots, because she and Sanjay cannot fly together. | The fallback for Wednesday's evening flight would pair two pilots the manual forbids together, and the note does not say so. | The fallback note for Wednesday evening omits that the co-pilots must also change, and the notes to Robert are dense. |
| Why this grade | The schedule can be signed and published as it stands. It avoids the many hidden conflicts in rest, currency and maintenance hours that often catch schedulers, and the only slip is in a contingency note. | The week is a tight puzzle of pilot limits, a grounded aircraft and inspection hours, and this solves it without a rule broken. It matches last week's format and can be signed. Only a backup note is incomplete. | The schedule can be signed and published as it stands. It avoids the traps in the files, such as lapsed night currency, low-hour pairings and inspection hours, where many schedulers would slip. Its one flaw is in a contingency note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every approved trip is covered within aircraft, crew and rest limits, with a daily reserve. The only gap is in a backup note for an unlikely delay, which already warns crews would change; the chief pilot would sort that out.
- **Nothing** (the middle answer). Every approved trip is flown on time, within crew, aircraft and rest limits, with daily reserves and Robert's requests met. The only gap is a missing detail in a backup note, which the Chief Pilot would handle himself if needed.
- **Nothing**. Every approved trip flies on time within the aircraft, crew, rest and reserve rules, and the board PDF matches. The Wednesday backup note is incomplete, but it covers only an unlikely event, and the chief pilot knows the pairing rule.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Work out a legal backup crew, such as Austin beside Soo-ah and Sanjay taking Austin's morning seat, then rewrite the roster note and message with all swaps, the 0630 deadline and Thursday effects.
- **25 minutes** (counts). Rewrite the backup note under the Crew table and in the message, naming a permitted co-pilot for Soo-ah, the reshuffled Wednesday morning crews, Thursday's knock-on changes and the decision deadline.
- **25 minutes**. Work out a legal backup crew for Wednesday and Thursday, pairing Soo-ah with an experienced co-pilot, then rewrite the note under the Crew table and the cover message.

### Confirmed mistakes

Mistakes that matter:

1. The backup plan for Wednesday's Little Rock flight moves Soo-ah in as captain but doesn't say her co-pilot must change too. She and Sanjay each have under 100 PC-12 hours, a banned pairing, so another morning crew must also be rearranged before 0630. *(reasoning or advice)*

The verdict: The schedule is sound: all 21 approved trips fly, within the aircraft, crew and rest limits, and the chief pilot's requests are met. The one flaw is the Wednesday night backup plan, which overlooks that it would create a banned pilot pairing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 21 approved trips fly within every aircraft, rest, pairing and currency limit, with all of Robert's crew requests met. | All 21 approved trips fly within every aircraft, crew, rest and pairing limit, and all of Robert's crew requests are met. | Every approved trip flies within aircraft, crew, rest and inspection limits, and all of the chief pilot's requests are met. |
| What holds it back | The Wednesday Little Rock backup names Soo-ah as captain without saying she cannot legally be paired with the scheduled co-pilot, Sanjay. | The Wednesday Little Rock fallback names Soo-ah but omits that her co-pilot must change too, because she and Sanjay cannot be paired. | The fallback for Wednesday's Little Rock flight omits that the co-pilot must also change, because the substitute pairing would break the experience rule. |
| Why this grade | The schedule can be signed and published as it stands: I found no broken rules or wrong times, and it matches last week's format. The one flaw is an incomplete backup plan, needed only if Natalie is delayed. | The schedule can be signed and posted as it stands; my checks of times, loads, rest and crew qualifications found no breach. The one real flaw sits in a backup plan, needed only if a pilot returns late. | The schedule can be published as it stands: I found no broken limits, it matches last week's format, and it flags the real weak spots. The one flaw sits in a backup plan, not the schedule itself. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 21 approved requests (0629 at rev 1; 0621 cancelled and left out) matched to legs: date, destination, pax out and back, and equipment weight all agree.
- All 42 legs recomputed against the BE20 and PC12 block tables: every block time is right and every departure is on a 5-minute mark.
- Arrive-by and ready times, with Eastern time converted for CHA: earliest arrival is 10 min early, longest wait is 85 min (Mon TUP), so all are within 4.2.2.
- Outstation stops are at least 15 min. The N47CV turn at MEM on Wed is 50 min against the 45 min minimum.
- Seats, payload and runway: 1,690 lb on Thu goes on the PC-12, CKM at 3,600 ft goes on the PC-12, and all other legs are within limits.
- Aircraft availability and hours to phase: N214CV 2.4 h before phase then 195.7 h, N219CV 2.8 h, N47CV 77.2 h, all correct.
- Crew qualifications, landing and night currency, medicals, and the under-100-hour pairing rule: the published crews all comply.
- Report and release times, rest, 13 h duty, five consecutive duty days including Sun 17 May carry-over, and the Chief Pilot's 3-day limit: all comply.
- Crew tab block and flight-duty totals recomputed for all seven pilots: all match.
- Robert's four requests, Bailey's 1900 release, Papadakis's leave and the Tuesday safety meeting: all honoured.
- Reserve pilot on every weekday, each a current PIC on at least one type and not on a line: correct.
- PDF is one landscape page, legible, and matches the Schedule tab. The workbook keeps last week's three tabs and layout.
- Fallback plan in the Crew tab note for Wed line C, tested against 4.4.2 and the currency sheet: it does not work as written.

Inspector 2:

- Approved requests: all 21 are flown on the right day. The cancelled 0621 and the superseded 0629 rev 0 are left out, and 0629 rev 1 is flown with 3 pax.
- Block times: all 42 legs match the planning table for the aircraft type.
- Arrive-by and ready times: every team arrives 0–10 min early. The longest wait is 85 min (Mon TUP), and the Chattanooga Eastern time conversion is right.
- Pax, loads, seats and runway: all recalculated and correct. The 1,690 lb Thursday load is on the PC-12, and Clarksdale is flown by the PC-12 only.
- Crew rules: the rostered crews pass on seat qualification, currency, night landing, under-100-hour pairing, rest, five duty days, leave, training and Bailey's 1900 release.
- Reserve: there is a current PIC on reserve every weekday, and none of them is on a line that day.
- Crew block and flight duty totals: all seven rows recalculated and correct.
- Aircraft hours: N214CV 195.7, N219CV 2.8 and N47CV 77.2 are all correct. Maintenance windows and the 45 min turn are respected.
- Robert's four requests: all met as the message says.
- PDF: one page, readable, and matches the Schedule tab.
- Fallback in the note to Robert for Wednesday line C: checked against 4.4.2. It fails with the rostered SIC.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 21 approved requests are flown (4 Mon, 4 Tue, 5 Wed, 4 Thu, 4 Fri) on 12 lines: Mon 2, Tue 2, Wed 3, Thu 3, Fri 2. Cancelled TR-26-0621 is not flown, and TR-26-0629 is flown at rev 1 with 3 passengers.
   - The work **agrees**
2. Tuesday has one workable plan: N219CV flies JBR+HRO and N47CV flies CKM+GLH. N214CV is in phase, and CKM has 3,600 ft open, below the 4,000 ft BE20 minimum.
   - The work **agrees**
3. Wednesday: N219CV flies PAH+CGI and N47CV flies GWO+GTR, back about 1630, then N47CV flies the evening LIT trip (out 1730, in 1815, back 2100-2145, release 2215). The reverse puts N219CV at 10.0 hours or more for the week, over its 9.5 usable.
   - The work **agrees**
4. Thursday needs all three aircraft. TUP+GTR goes on N47CV, because 7 passengers plus 290 lb is 1,690 lb, over the BE20 limit of 1,650. CHA and BNA go on the two King Airs. CHA times are Eastern: arrive by 0830 Central, ready 1430 Central.
   - The work **agrees**
5. N219CV flies 8.7 hours Mon-Thu if it takes a 2.0-hour Monday line and BNA, or 9.2 with CHA, leaving 2.8 or 2.3 of its 11.5 hours. The limit is 9.5 usable after the 2.0-hour margin, so it does not fly Friday; N214CV and N47CV do.
   - The work **agrees**
6. Monday crews: Edwards and Papadakis are the PICs, Barnes and Bailey the SICs, Haddad is on reserve. Coleman is in training, and Haddad and Chavez are in rest until 0705 after the Sunday release at 2105.
   - The work **agrees**
7. The Wednesday LIT PIC must be night-current on the PC-12, which leaves Coleman or Barnes (landing about 2145, sunset 2000). Wednesday and Thursday each need all seven pilots. The LIT crew is in rest until 0815 Thursday, so the same two pilots fly the late-morning BNA trip.
   - The work **agrees**
8. Crew rules that bind: Papadakis is BE20 only and on leave Friday; Haddad starts with Sunday as a duty day and needs a day off by Friday; Bailey is released by 1900 Wednesday; Barnes and Chavez are not paired on the PC-12 (both under 100 hours). Barnes can get two PC-12 PIC days, one with Edwards as SIC, and Edwards can hold Friday reserve. Several rosters satisfy all of this.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
