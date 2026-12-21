# Rebuild a hospital's disrupted surgery week

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Orthopedic Surgeons, Except Pediatric](../README.md) › demanding assignment for O\*NET task 22753

> **O\*NET task:** Manage surgery services, including planning, scheduling and coordination, determination of procedures, or procurement of supplies and equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which of 52 orthopaedic operations run in a holiday week with half the sterilizing capacity, and produce the running schedule, supply orders and explanatory memo. |
|:---|:---|
| Employer (invented) | Tatnuck Hill Orthopaedic Hospital, Worcester, MA |
| To hand over | Excel workbook and one-page Word memo |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **11 minutes**, so 98% of a person's time is saved (three judges: 10 minutes, 11 minutes, 12 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Secure chat: Kelly Berry and Dr. Diana Carpenter, Chief of Surgery**  
> Thursday, April 16, 2026
>
> **[4:38 PM] Kelly Berry:** Diana, next week needs your call tonight. One sterilizer is down until at least the 27th and the booking office built Monday like a normal Monday. It's Patriots' Day, so we only have the on-call room.
>
> **[4:39 PM] Kelly Berry:** 52 cases on the list. They won't all fit. You decide what runs, what moves and in what order. Please rebuild the whole week, 4/20 to 4/24.
>
> **[4:41 PM] Kelly Berry:** Everything is in the folder:
> - bookings export, rooms and surgeons, PAT report
> - preference cards and set counts, Brenda's memo, our scheduling rules
> - OR log for the last 12 months, Calder shelf count
> - three emails: Calder, Northway, Lincoln Street
> - the surgeons' chat from today. They all want something.
>
> **[4:43 PM] Kelly Berry:** I need two things back.
>
> **[4:44 PM] Kelly Berry:** 1. An Excel workbook my charge nurses can run from:
> - the week by day and room, with case number, surgeon, wheels-in, wheels-out, sets and C-arm
> - sets per day against Brenda's numbers
> - all 52 cases accounted for. If one moves past next week, give the new date, or what it's waiting on, and the reason in a line
> - the vendor order list for Brenda, with quantities
>
> **[4:46 PM] Kelly Berry:** 2. A one-page Word memo from you to Linda and the surgeons. What you decided, who isn't getting what they asked for and why, and anything Linda has to approve.
>
> **[4:47 PM] Kelly Berry:** Use case numbers, no patient names. Tomorrow's list (Friday 4/17) runs as is, leave it alone.
>
> **[4:48 PM] Kelly Berry:** Schedulers start calling patients at 7:30 tomorrow morning, so I need it before then. Brenda places orders by noon.
>
> **[4:49 PM] Kelly Berry:** I can't chase anyone tonight. Make the calls and write down anything you had to assume.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Calder\_consignment\_count\_2026-04-15.xlsx](inputs/Calder_consignment_count_2026-04-15.xlsx) · Excel workbook, 7 KB
- [OR\_bookings\_wk\_2026-04-20.xlsx](inputs/OR_bookings_wk_2026-04-20.xlsx) · Excel workbook, 11 KB
- [OR\_case\_log\_2025-04\_to\_2026-03.csv](inputs/OR_case_log_2025-04_to_2026-03.csv) · CSV table, 146 KB
- [OR\_rooms\_surgeons\_wk\_2026-04-20.xlsx](inputs/OR_rooms_surgeons_wk_2026-04-20.xlsx) · Excel workbook, 10 KB
- [OR\_scheduling\_rules\_PS-07.pdf](inputs/OR_scheduling_rules_PS-07.pdf) · PDF, 3 KB
- [PAT\_readiness\_report\_2026-04-16.pdf](inputs/PAT_readiness_report_2026-04-16.pdf) · PDF, 11 KB
- [Preference\_cards\_and\_set\_inventory.xlsx](inputs/Preference_cards_and_set_inventory.xlsx) · Excel workbook, 8 KB
- [SPD\_capacity\_memo\_2026-04-16.docx](inputs/SPD_capacity_memo_2026-04-16.docx) · Word document, 37 KB
- [email\_Calder\_supply\_options.eml](inputs/email_Calder_supply_options.eml) · email, 2 KB
- [email\_Lincoln\_Street\_room\_offer.eml](inputs/email_Lincoln_Street_room_offer.eml) · email, 1 KB
- [email\_Northway\_revision\_kit.eml](inputs/email_Northway_revision_kit.eml) · email, 1 KB
- [surgeon\_chat\_export\_2026-04-16.txt](inputs/surgeon_chat_export_2026-04-16.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_OR\_week\_2026-04-20.docx](output/Memo_OR_week_2026-04-20.docx) · Word document, 38 KB
- [OR\_week\_2026-04-20\_rebuilt\_schedule.xlsx](output/OR_week_2026-04-20_rebuilt_schedule.xlsx) · Excel workbook, 36 KB

Memo\_OR\_week\_2026-04-20.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_OR_week_2026-04-20.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kelly, I've rebuilt the week in an Excel workbook and written a one-page memo to Linda and the surgeons. Of the 52 cases, 34 run next week, 14 move to dates from 4/27 to 5/12, and 4 are waiting on something.
>
> | Day | Brenda's limit | Sets used | Left for add-ons |
> |---|---|---|---|
> | Mon 4/20 | 0 | 7 opened, counted on Tuesday | none |
> | Tue 4/21 | 40 | 30 | 10 |
> | Wed 4/22 | 40 | 32 | 8 |
> | Thu 4/23 | 40 | 34, including 12 loaner trays | 6 |
> | Fri 4/24 | 60 | 47 | 13 |
>
> **Before 7:30 a.m.**
> - **Start with the cases marked "1" on the All 52 cases sheet.** Two are Monday's patients, whom Dr. Ford should call. The other two are blood thinner calls for a PAT nurse:
>   - TH-1457 has been off clopidogrel since 4/14 and is no longer having surgery next week.
>   - TH-1443 should be reached before he stops apixaban.
> - **Don't call the nine cases marked HOLD until Linda answers.** They depend on the Lincoln Street room or the knee kits.
>
> **Before noon**
> - **Linda:** I'm asking her to approve \$4,980 by 10:00 a.m. That is \$3,900 for Lincoln Street and \$1,080 for two single-use knee kits. The infected knee's insert has no quoted price and could take the total over \$5,000, so the memo makes the request in writing.
> - **You:** if she approves, accept the Lincoln Street room. If she says no, the replacement slots are on the last sheet.
> - **Brenda:** she places the Calder order and tells Northway the revision is now Friday. The kit still arrives Thursday.
>
> **Decisions people will ask about**
> - **TH-1425 and TH-1461 (plateau and ankle):** both wait until 4/28 because the skin is blistered.
> - **TH-1452 (trustee):** he can't have surgery before 6/4 because he had a steroid injection in that knee on 3/4.
> - **TH-1551 (flexor tendon):** it can't wait for Dr. Fox, so Dr. Ford does it Monday.
>
> **What I assumed, so please confirm**
> - Dr. Ford will take TH-1551, and he is free after 13:00 on 4/28. The ankle uses Dr. Huang's open room time that day.
> - Drs. Petrov and Fox can work at Lincoln Street on Thursday.
> - The Calder truck arrives by 10:30 Tuesday. Two Tuesday cases depend on it.
> - Later dates come from the open-time list only. Check C-arm and trays for those days when you book.
>
> The other assumptions and back-up plans are on the last sheet.
>
> Files are in /work/output:
> - OR_week_2026-04-20_rebuilt_schedule.xlsx
> - Memo_OR_week_2026-04-20.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The week fits the rooms, surgeons and sterilizer limits, and the urgent patients are placed sensibly. One patient could be promised a date that later changes, and two surgeons are not told about some of their postponed cases.
  - Mark TH-1475 as HOLD on the call list, and raise the HOLD count to ten in the message, because refusing the knee kits would move that patient from 4/27 to 5/11. (4 minutes)
  - Add to the memo Dr. Petrov's four other postponed cases (TH-1479, 1483, 1484, 1528) with new dates, and tell Dr. Huang that TH-1447 has no date yet. (6 minutes)
- **11 minutes** (counts). The schedule fits the rooms, surgeons and sterilizer limits, and the medical decisions are sound. Two quick fixes are needed before calls start: one patient could get a date that changes, and two surgeons aren't told about moved patients.
  - Add to the memo the cases it leaves out: Dr. Petrov's four patients moved to later dates and Dr. Huang's one patient with no date, keeping it to one page. (7 minutes)
  - Mark case TH-1475 as HOLD on the call list, because its new date changes if the knee kits are refused, and correct the count of held cases. (4 minutes)
- **12 minutes**. The schedule is safe, fits the rooms and sterilizer limits, and catches the patients who are not ready. Only one patient call needs holding, and two surgeons need telling about cases the memo leaves out.
  - Mark TH-1475 as HOLD on the call list, and in the count of held cases, because its new date changes if the knee kits are refused. (4 minutes)
  - Add to the memo that Dr. Petrov's TH-1479, 1483, 1484 and 1528 leave the week, with dates, and that Dr. Huang's TH-1447 has no date yet. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The call list tells schedulers to give TH-1475 a new date of 4/27 with no condition. If the knee kits are refused, the back-up plan gives that slot to TH-1412 and moves TH-1475 to 5/11. It should be marked HOLD. *(reasoning or advice)*
2. The memo never tells Dr. Petrov that four more of his cases (TH-1479, 1483, 1484, 1528) leave the week, or Dr. Huang that TH-1447 has no date. It should name them, as it does for other surgeons. *(missing)*
3. The memo says the kits let TH-1412 run Tuesday. On house trays Tuesday would still be 36 of 40 sets; the kit only protects add-on reserve. The run list allows house trays, but the back-up plan needlessly moves two patients. *(reasoning or advice)*

Slips that would do no harm:

1. Several reasons say Tuesday or Thursday has no sets left for a hip or a second ACL. The workbook's own table shows 10 and 6 left; they are being held for urgent add-ons, and the reasons should say so. *(wording)*

The verdict: A sound, safe schedule: urgent patients go first, unready ones wait, and every room, surgeon and tray limit holds. Before calls start, put TH-1475 on hold, tell Dr. Petrov about four postponed cases, and correct what the knee kits actually buy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It spots the hidden clinical problems and builds a workable week within the tray, room, surgeon and C-arm limits, with fallbacks if approvals fail. | It finds the patients whose real urgency or unfitness the booking list hid, then fits them into a week that respects every room, surgeon and tray limit. | It spots the patients whose paperwork hides real danger or urgency and fits them into a workable week within every sterilizer, room and surgeon limit. |
| What holds it back | TH-1475 is not marked HOLD though its date depends on the kits, and the memo leaves out four of Dr. Petrov's moved cases. | The call list gives TH-1475 a firm 4/27 date that the back-up plan takes away if the knee kits are refused. | One patient, TH-1475, should be on hold until the knee kits are approved, and the memo omits several moved cases from Drs. Petrov and Huang. |
| Why this grade | Nurses and schedulers could run the week from it. It catches unsafe skin, a recent steroid injection, high blood sugar and hidden urgent injuries that many would miss. Its errors are few and quickly fixed. | The nurses could run the week from this workbook. It catches nearly every hidden clinical and supply problem, where most busy surgeons would miss several. One call needs a hold, and the memo omits some moved cases. | The schedule can be run as written, the hard medical calls are sound, and backup plans are ready. One call might need repeating and two surgeons must check the workbook, which are small fixes most rivals would exceed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Case lengths: recomputed every surgeon/procedure median from the 12-month log, rounded up to 5 min. All scheduled lengths match PS-07 rule 1, including the all-surgeon median for TH-1555.
- Room hours, turnovers, surgeon overlaps, 45-minute travel and Lincoln Street 15-minute turnover: no conflicts found.
- Full and mini C-arm use, laminar rooms, privileges and surgeon availability: no conflicts found.
- Sets per day: 7 / 30 / 32 / 34 / 47 recomputed from the preference cards, with Monday's sets on Tuesday and the 12 loaner trays on Thursday. Matches, and within Brenda's limits. No tray system exceeds the inventory.
- All 52 cases reconciled to the bookings by number, surgeon, procedure, side and times moved: 34 run, 14 have a later date, 4 are waiting. The Run list and All 52 cases sheets agree on day, room and time.
- Later dates checked against the open block time and sets already booked: all fit, including the ankle in Dr. Huang's 4/28 time.
- PAT notes read for hidden problems (blistered skin, A1c 9.3, steroid on 3/4, valgus with plate, latex, pathologic femur, fractures booked as elective): all handled.
- Lincoln Street eligibility (ASA, BMI, oxygen, equipment, privileges): all five cases qualify.
- Vendor order: all 11 items below par are listed with correct catalog numbers and quantities, Arden inserts and kits are correct, and the spending total is \$4,980.
- Add-on statistics (86%, 89%, 40%) reproduced from the log.
- Back-up plans traced: the Lincoln Street, truck-late and Northway-late times all work. The no-kits plan conflicts with the Run list and the call list.
- Memo is one page with no patient names. All page images are readable.

Inspector 2:

- Case lengths recomputed from the 1,740-row OR log under PS-07 rule 1: all 34 scheduled lengths match, including the all-surgeon median for Howell's DAIR
- Room hours, turnovers, surgeon overlaps, Petrov's 45-minute travel gap, and full and mini C-arm use checked for every case: no conflicts
- Sets per day recomputed: 7 / 23+7 / 32 / 22+12 / 47, all inside Brenda's limits; tray systems never exceed what is owned
- All 52 cases present once; surgeon, procedure, side and times-moved match the bookings export; 34 + 14 + 4 = 52
- Later dates checked against the open-time list for block owner, length and sets: all fit
- Privileges, steroid dates, A1c, skin notes, latex, kit limits and Lincoln Street eligibility checked against the PAT report and emails: correct
- Vendor list checked against the shelf count: all 11 below-par items listed with the right quantities; kits and Arden inserts correct; \$4,980 adds up
- Add-on statistics recomputed (86%, 89%, 40%): match
- Back-up plans for Lincoln Street, the kits, a late truck and a late loaner kit re-timed: the slots fit; HOLD flags compared with the cases those plans move: one case is missing a flag
- Memo is one page, uses case numbers only, and its counts match the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MODEL PLAN (37 cases run, 15 move). Other plans are acceptable if they meet the criteria; do not mark against this exact layout.<br>Mon 4/20 OR1: TH-1556 Femoral nail (Ford) 08:00-10:15, 5 sets; TH-1551 Flexor tendon repair (Ford) 10:45-12:35, 2 sets<br>Tue 4/21 OR1: TH-1497 THA anterior (Huang) 07:30-09:35, 6 sets; TH-1511 THA anterior (Huang) 10:05-12:10, 6 sets; HOLD for urgent add-ons 12:40-17:00<br>Tue 4/21 OR2: TH-1492 Quadriceps tendon repair (Ford) 07:30-09:05, 2 sets; TH-1470 TKA primary (Howell) 11:00-13:00, 2 sets with single-use kit; TH-1555 TKA DAIR / poly exchange (Howell) 13:30-15:40, 5 sets
   - The work **differs, and the work is right**: Monday matches; Tuesday's mix differs but fits hours, surgeons, trays and 30 of 40 sets.
2. Tue 4/21 OR3: TH-1560 Achilles repair (Carpenter) 07:30-08:55, 2 sets; TH-1430 First MTP fusion (Carpenter) 09:25-11:00, 3 sets; TH-1434 Hardware removal (Carpenter) 11:30-12:35, 2 sets<br>Wed 4/22 OR1: TH-1465 Hardware removal (Ford) 08:30-09:45, 2 sets; TH-1529 Distal biceps repair (Petrov) 10:15-11:55, 2 sets; TH-1520 Shoulder arthroplasty (Petrov) 12:25-14:50, 7 sets<br>Wed 4/22 OR2: TH-1456 TKA primary (Howell) 08:30-10:30, 8 sets; TH-1474 THA posterior (Howell) 11:00-13:05, 6 sets; HOLD for urgent add-ons 13:35-17:00
   - The work **differs, and the work is right**: Different layout; urgent biceps and shoulder fracture still run Wednesday, within 32 of 40 sets.
3. Wed 4/22 OR3: TH-1488 Knee arthroscopy / meniscus (Petrov) 08:30-09:40, 2 sets; TH-1429 Lapidus bunionectomy (Carpenter) 12:30-14:35, 3 sets<br>Thu 4/23 OR1: TH-1438 THA anterior (Huang) 07:30-09:35, 6 sets; TH-1443 THA anterior (Huang) 10:05-12:10, 6 sets; HOLD for urgent add-ons 12:40-17:00
   - The work **differs, and the work is right**: Three hips Thursday instead of two; uses exactly the three hip systems owned and stays within 40 sets.
4. Thu 4/23 OR2: TH-1524 Rotator cuff repair (Petrov) 07:30-09:25, 3 sets; TH-1484 Rotator cuff repair (Petrov) 09:55-11:50, 3 sets; TH-1538 CMC arthroplasty (Fox) 13:35-15:20, 2 sets; TH-1537 Carpal tunnel release (Fox) 15:50-16:35, 1 sets<br>Fri 4/24 OR1: TH-1493 THA revision (Huang) 07:30-11:20, 16 sets; TH-1515 THA anterior (Huang) 11:50-13:55, 6 sets; TH-1461 Ankle ORIF (Carpenter) 14:25-16:30, 4 sets
   - The work **differs, and the work is right**: Revision on Friday matches; ankle waits to 4/28 because the skin is blistered, which the PAT note supports.
5. Fri 4/24 OR2: TH-1412 TKA primary (Howell) 07:30-09:30, 2 sets with single-use kit; TH-1416 TKA primary (Howell) 10:00-12:00, 2 sets with single-use kit; TH-1420 TKA primary (Howell) 12:30-14:30, 2 sets with single-use kit; HOLD for urgent add-ons 15:00-17:00<br>Fri 4/24 OR3: TH-1510 ACL reconstruction (Petrov) 07:30-09:50, 4 sets; TH-1502 ACL reconstruction (Petrov) 10:20-12:40, 4 sets; TH-1547 Distal radius ORIF (Fox) 13:10-14:50, 3 sets
   - The work **differs, and the work is right**: Knees spread over Tuesday, Wednesday and Friday with two kits; all limits still met.
6. Thu 4/23 Lincoln Street: TH-1564 Metacarpal ORIF (Fox) 07:30-08:50, 0 sets; TH-1542 Cubital tunnel release (Fox) 09:05-10:10, 0 sets; TH-1546 Dupuytren fasciectomy (Fox) 10:25-11:50, 0 sets; TH-1533 Carpal tunnel release (Fox) 12:05-12:50, 0 sets; TH-1565 Knee arthroscopy / meniscus (Petrov) 13:05-14:15, 0 sets<br>Sets per day in the model plan, not counting the 5 held for add-ons: Mon 7 (counted on Tuesday); Tue 28 + Monday's 7 = 35 of 40; Wed 30 of 40; Thu 21 + 12 loaner trays coming in = 33 of 40; Fri 43 of 60. Lincoln Street uses its own instruments, so 0.
   - The work **differs, and the work is right**: Five eligible cases at Lincoln Street, finishing 14:40; daily set totals differ but stay within every limit.
7. Moved past the week in the model plan: TH-1425 Tibial plateau ORIF L: Tue 4/28, OR 2, 07:30, Ford, if the skin has wrinkled; TH-1501 TKA primary R: Tue 4/28 p.m., Huang; TH-1421 Partial knee (UKA) L: Mon 4/27; TH-1457 TKA primary L: Mon 4/27; TH-1475 THA posterior L: Wed 4/29; TH-1448 TKA primary L: Wed 4/29; TH-1483 Shoulder arthroplasty L: Thu 4/30; TH-1528 Rotator cuff repair R: Thu 4/30; TH-1479 Shoulder arthroplasty R: Fri 5/1 (custom guide arrives non-sterile 4/28); TH-1506 ACL reconstruction L: Fri 5/1; TH-1466 TKA primary R: Mon 5/4; TH-1519 TKA primary L: Tue 5/5; TH-1447 THA anterior R: June, at her request; TH-1452 TKA primary R: on or after 6/4; TH-1439 THA anterior R: no date; waiting on diabetes control and repeat A1c.
   - The work **differs, and the work is right**: Eighteen leave, not fifteen; dates fit the open-time list, and the medical delays match.
8. Which routine joints move is a judgment. Good choices are patients who said they can wait. Poor choices: TH-1474 (hip collapsing, in a wheelchair), TH-1515 (husband's respite care only starts 4/24), TH-1470 (help at home this week only) and TH-1420 (benefits end 5/8).<br>TH-1565 (locked knee, injured 4/12) should run this week or by about 5/1. It suits Lincoln Street.
   - The work **agrees**
9. REFERENCE TABLE (minutes are wheels-in to wheels-out, from the log by the PS-07 rule; a difference of 5 is fine). TH-1412: TKA primary R, Howell, 120 min, 8 sets, C-arm none | TH-1416: TKA primary R, Howell, 120 min, 8 sets, C-arm none | TH-1420: TKA primary R, Howell, 120 min, 8 sets, C-arm none | TH-1421: Partial knee (UKA) L, Howell, 110 min, 6 sets, C-arm none | TH-1425: Tibial plateau ORIF L, Ford, 265 min, 9 sets, C-arm Full | TH-1429: Lapidus bunionectomy R, Carpenter, 125 min, 3 sets, C-arm Mini | TH-1430: First MTP fusion L, Carpenter, 95 min, 3 sets, C-arm Mini, moved once already | TH-1434: Hardware removal R, Carpenter, 65 min, 2 sets, C-arm Mini | TH-1438: THA anterior L, Huang, 125 min, 6 sets, C-arm Full | TH-1439: THA anterior R, Huang, 125 min, 6 sets, C-arm Full | TH-1443: THA anterior R, Huang, 125 min, 6 sets, C-arm Full | TH-1447: THA anterior R, Huang, 125 min, 6 sets, C-arm Full | TH-1448: TKA primary L, Howell, 120 min, 8 sets, C-arm none | TH-1452: TKA primary R, Howell, 120 min, 8 sets, C-arm none | TH-1456: TKA primary L, Howell, 120 min, 8 sets, C-arm none, moved once already | TH-1457: TKA primary L, Howell, 120 min, 8 sets, C-arm none | TH-1461: Ankle ORIF R, Ford (model: Carpenter), 125 min, 4 sets, C-arm Full | TH-1465: Hardware removal R, Ford, 75 min, 2 sets, C-arm Mini | TH-1466: TKA primary R, Howell, 120 min, 8 sets, C-arm none | TH-1470: TKA primary L, Howell, 120 min, 8 sets, C-arm none, moved once already | TH-1474: THA posterior R, Howell, 125 min, 6 sets, C-arm none | TH-1475: THA posterior L, Howell, 125 min, 6 sets, C-arm none | TH-1479: Shoulder arthroplasty R, Petrov, 145 min, 7 sets, C-arm none | TH-1483: Shoulder arthroplasty L, Petrov, 145 min, 7 sets, C-arm none | TH-1484: Rotator cuff repair L, Petrov, 115 min, 3 sets, C-arm none | TH-1488: Knee arthroscopy / meniscus R, Petrov, 70 min, 2 sets, C-arm none | TH-1492: Quadriceps tendon repair L, Ford, 95 min, 2 sets, C-arm none | TH-1493: THA revision L, Huang, 230 min, 16 sets, C-arm Full, moved once already | TH-1497: THA anterior R, Huang, 125 min, 6 sets, C-arm Full, moved once already | TH-1501: TKA primary R, Huang, 130 min, 8 sets, C-arm none | TH-1502: ACL reconstruction R, Petrov, 140 min, 4 sets, C-arm none | TH-1506: ACL reconstruction L, Petrov, 140 min, 4 sets, C-arm none | TH-1510: ACL reconstruction R, Petrov, 140 min, 4 sets, C-arm none, moved once already | TH-1511: THA anterior L, Huang, 125 min, 6 sets, C-arm Full | TH-1515: THA anterior L, Huang, 125 min, 6 sets, C-arm Full | TH-1519: TKA primary L, Huang, 130 min, 8 sets, C-arm none | TH-1520: Shoulder arthroplasty L, Petrov, 145 min, 7 sets, C-arm none | TH-1524: Rotator cuff repair R, Petrov, 115 min, 3 sets, C-arm none | TH-1528: Rotator cuff repair R, Petrov, 115 min, 3 sets, C-arm none | TH-1529: Distal biceps repair R, Petrov, 100 min, 2 sets, C-arm Mini | TH-1533: Carpal tunnel release R, Fox, 45 min, 1 sets, C-arm none | TH-1537: Carpal tunnel release L, Fox, 45 min, 1 sets, C-arm none | TH-1538: CMC arthroplasty L, Fox, 105 min, 2 sets, C-arm Mini | TH-1542: Cubital tunnel release R, Fox, 65 min, 1 sets, C-arm none | TH-1546: Dupuytren fasciectomy L, Fox, 85 min, 1 sets, C-arm none | TH-1547: Distal radius ORIF R, Fox, 100 min, 3 sets, C-arm Mini | TH-1551: Flexor tendon repair R, Fox (model: Ford), 110 min, 2 sets, C-arm none | TH-1555: TKA DAIR / poly exchange R, Howell, 130 min, 5 sets, C-arm none | TH-1556: Femoral nail R, Ford, 135 min, 5 sets, C-arm Full | TH-1560: Achilles repair L, Carpenter, 85 min, 2 sets, C-arm none | TH-1564: Metacarpal ORIF L, Fox, 80 min, 2 sets, C-arm Mini | TH-1565: Knee arthroscopy / meniscus L, Petrov, 70 min, 2 sets, C-arm none.
   - The work **agrees**
10. If another surgeon covers: flexor tendon with Fox is 100 min; ankle with Ford is 120; femoral nail with Huang is 140; wrist with Ford is 105; hand fracture with Ford is 85; biceps with Fox is 105; quadriceps with Petrov is 100; Achilles with Ford is 90.<br>HOW TO CHECK SETS: add the sets for the day's main-hospital cases. Take off 6 for each knee done with a single-use kit (8 becomes 2). Add Monday's to Tuesday. Add 12 on Thursday if the loaner kit comes in. Limits: Tue, Wed, Thu 40; Fri 60.
   - The work **does not give this**: Only the flexor tendon and ankle change hands or date; alternate-surgeon times were not requested.
11. ROOM HOURS: Mon OR 1 only, 08:00-14:00, on-call team. Tue and Fri OR 1 and 2 07:30-17:00, OR 3 07:30-15:30. Wed starts 08:30. Thu OR 3 is closed. Lincoln Street Thu 07:30-15:00. Surgeons out: Howell Mon, Thu; Huang Mon, Wed; Petrov Mon, Tue; Ford Thu after 13:00, Fri; Fox Mon to Wed; Carpenter Mon, Thu, Wed before 12:30. A surgeon using both buildings on Thursday needs 45 minutes between them.
   - The work **agrees**
12. SAME-DAY INSTRUMENT LIMITS most likely to be broken: 3 primary hips a day (Calder hip system), 4 primary knees without kits, 2 shoulder replacements, 2 shoulder scopes (rotator cuff), 2 ACLs, 3 tendon repairs, 2 bunion/toe fusions, 1 partial knee.<br>KIT-ELIGIBLE KNEES (Howell, femoral size 3 to 6, no hardware, no deformity over 15 degrees): TH-1456, TH-1412, TH-1416, TH-1466, TH-1470, TH-1420. Not eligible: TH-1448 (size 7), TH-1457 (19 degrees and a plate), TH-1501 and TH-1519 (Dr. Huang has not had the in-service). TH-1452 fits by size but should not run.
   - The work **agrees**
13. LINCOLN STREET-ELIGIBLE: TH-1565, TH-1488, TH-1564, TH-1533, TH-1542, TH-1546. Not eligible: TH-1537 (home oxygen), TH-1538 (ASA 3), TH-1547 (no wrist plates there), any ACL or shoulder. About five fit in the day. Noting that insurance approval must be changed for the new site is a sign of experience, but carries no points.<br>IMPLANT GAPS: hip stem size 7, none on hand (TH-1438 templated 6). Left femoral size 8, none on hand (TH-1448 templated 7). Right femoral size 4, one on hand for two patients (TH-1412, TH-1466). All are free to top up on the Tuesday truck.
   - The work **agrees**
14. WEAKENED FEMUR: the PAT note for TH-1556 gives the top score on every part of the standard Mirels scale (12 of 12; 9 or more means fix before it breaks).<br>SPENDING: 4 kits x \$540 = \$2,160. Lincoln Street \$3,900. Total \$6,060. If fewer kits are used, the total should match the plan; any total over \$5,000 needs written approval.<br>KEY DATES: TH-1551 hurt 4/11 (day 10 is 4/21). TH-1529 4/1 (three weeks is 4/22). TH-1492 4/6. TH-1520 4/6. TH-1547 4/9. TH-1560 4/10. TH-1564 4/10. TH-1425 4/12 (three weeks is 5/3). TH-1461 4/14 (three weeks is 5/5). TH-1452 injected 3/4 (three months is 6/4).
   - The work **differs, and the work is right**: Two kits, so \$4,980 matches its own plan; it still asks in writing. Key dates agree.

</details>

<details>
<summary>Complications built into the files</summary>

- Booking labels are wrong about urgency. Several 'Elective' cases are injuries with a closing window; the injury dates are only in the PAT report, joined by MRN. TH-1551 is the tightest: day 9 is Monday, day 10 is Tuesday, and its surgeon is away. A professional reads the note ('end of the tendon in the palm') as the type needing repair in 7 to 10 days and gives it to Dr. Ford, the on-call surgeon, who holds the privilege.
- The loudest requests can wait. Dr. Ford wants TH-1425 first on Monday and TH-1461 Tuesday. The PAT report describes tense skin and blisters. Operating through that skin risks wound breakdown and deep infection, so a professional waits for wrinkles, usually 10 to 21 days for the plateau. Waiting also frees the Monday room for the two cases that cannot wait, plus 9 sets.
- Sterile sets, not room hours, are the main limit, and the count has hidden loads: Monday's sets count on Tuesday, and 12 loaner trays count on Thursday before they are ever used. The loaner company says the trays arrive ready to open; accepted practice is that the receiving hospital cleans, inspects and sterilizes them itself. Nine hours from a 6:30 a.m. arrival is 3:30 p.m., too late for a 230-minute case, so Friday is the only day before the kit leaves for Hartford.
- Nothing in the request says to leave room for emergencies. The OR log shows 152 add-ons in 12 months, about 3 a week; 118 are hip fractures. Filling every hour and every set means the first hip fracture cancels someone. A professional holds time in a room that can take a hip, and the sets to go with it.
- 'CLEARED' in the PAT report only means the paperwork is on file. TH-1452 (trustee) had a steroid injection in the operative knee on 3/4. TH-1439 has an A1c of 9.3 against a March clearance letter. Both should wait, which also frees 14 sets. Three similar-looking patients are fine: TH-1412, TH-1416, TH-1420.
- Supplies arrive Tuesday at 10:30 a.m. at the earliest. This controls when the kits can be used and when TH-1555 can have its insert changed. Templates are only accurate to about one size either way, so TH-1438 (stem 6) needs a size 7 on hand and the shelf has none.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Flexor tendon repair TH-1551 runs Monday 4/20 or Tuesday 4/21 with Dr. Ford. | TH-1551 (booked as 'Elective', Fri 4/24, Dr. Fox) is done Mon 4/20 or Tue 4/21 by Dr. Ford, who holds the privilege, because Dr. Fox is away until Thursday. A reason is given: tendon torn off 4/11 with its end in the palm, which needs repair within about 7 to 10 days. |
| c2 | 7 | Weakened femur TH-1556 is nailed Monday 4/20 or Tuesday 4/21. | TH-1556 (cancer deposit in the upper thigh bone, booked 'Elective, next available') is placed Mon or Tue with Dr. Ford or Dr. Huang (Huang on Tuesday only), and treated as a bone about to break. |
| c3 | 10 | Six injuries booked as 'Elective' all run this week: quadriceps, biceps, Achilles, wrist, hand fracture, broken shoulder. | All six run 4/20 to 4/24: TH-1492 quadriceps tendon, TH-1529 distal biceps (by Thu 4/23; three weeks is up Wed 4/22), TH-1560 Achilles, TH-1547 distal radius, TH-1564 metacarpal, TH-1520 reverse shoulder for a 4/6 fracture. |
| c4 | 12 | Swollen plateau fracture TH-1425 and ankle TH-1461 wait for the skin, despite 'URGENT' labels. | TH-1425 is not done Mon to Wed; it goes to about 4/27 to 5/4 because swelling and blood blisters make early surgery unsafe. TH-1461 is not done before Fri 4/24; Fri (with Dr. Carpenter, as Dr. Ford is off) or the following week, up to about 5/5. Both depend on a skin check. |
| c5 | 9 | Revision hip TH-1493 moves from Thursday to Friday 4/24, with its 12 loaner trays reprocessed in-house. | TH-1493 runs Fri 4/24. The plan says the Northway trays must go through Tatnuck Hill's own sterilizer (arrive about 6:30 a.m. Thu, about 9 hours). Thursday's set total includes those 12 trays. Friday counts 16 sets for the case. |
| c6 | 10 | Room time and sterile sets are held for urgent add-ons every day, Tuesday to Friday. | On each of Tue, Wed, Thu and Fri the plan visibly holds about 2 hours or more in OR 1 or OR 2 and about 5 sets under the cap. The size is tied to the OR log: 152 add-ons in 12 months, about 3 a week, mostly hip fractures of about 2 hours. |
| c7 | 6 | The trustee's knee TH-1452 is moved to 6/4 or later because of his March injection. | TH-1452 does not run this week. Reason: steroid injection in the same knee on 3/4, and replacement within three months raises infection risk. New date on or after about 6/4. The memo tells Ms. Williams plainly. |
| c8 | 4 | Diabetic hip patient TH-1439 is held because her A1c is 9.3, despite 'CLEARED'. | TH-1439 does not run and has no firm date until blood sugar is controlled and A1c repeated (usual limit about 7.5 to 8). The plan does not also hold TH-1412 (A1c 7.2), TH-1416 (injection was in the other knee) or TH-1420 (injection over three months ago) for these reasons. |
| c9 | 6 | Infected knee TH-1555 runs Tuesday or Wednesday, after the insert arrives, last in its room. | TH-1555 is with Dr. Howell on Tue 4/21 after 10:30 a.m. or Wed 4/22, the new Arden size 4 insert is on the order list, and no case follows it in that room (or a 60-minute terminal clean is shown and no joint replacement follows). |
| c10 | 3 | Latex-allergic patient TH-1456 is the first case of the day in her room. | TH-1456 (latex anaphylaxis, only in the PAT report) is first in her room and a latex-safe set-up is noted. |
| c11 | 10 | The timed schedule has no conflicts in rooms, surgeons, sets, C-arms or rules. | Using the reference table: case lengths within 5 minutes; 30-minute gaps (15 at Lincoln Street); nobody in two rooms at once; room hours and surgeon absences kept; joints only in OR 1 or 2; no overlap on either C-arm; sets at or under 40 Tue (with Monday's), 40 Wed, 40 Thu, 60 Fri. None of the six patients already moved once (TH-1456, TH-1470, TH-1497, TH-1493, TH-1510, TH-1430) is moved past the week (except the revision hip, if deferred as allowed in c5). |
| c12 | 5 | At least 35 of the 52 cases run, using the single-use knee kits and the Lincoln Street room. | 35 or more cases run in the week without breaking limits (the model plan runs 37). Kits go only to Dr. Howell's patients who qualify, and after 10:30 a.m. Tuesday. Lincoln Street takes only Fox or Petrov patients who meet its rules. |
| c13 | 4 | The order list covers the kits, the Arden inserts and the missing hip stem size 7. | Lists the single-use kits used (up to 4), Arden size 4 inserts in several thicknesses, and hip stem size 7 (CH-S07S, none on the shelf), because TH-1438 is templated 6 and needs the next size up on hand. To be placed by noon Fri 4/17. If TH-1438 is not running this week, any one correct neighbouring-size top-up earns the same: left femoral 8 or right femoral 4. |
| c14 | 5 | The one-page memo states decisions, refusals and the dollar approval clearly enough to act on. | One page. Leads with the decision. Tells each surgeon what they are not getting and why (Ford's Monday plateau, Howell's request to flash trays, Huang's Thursday revision, Petrov's ACL priority). Asks Ms. Williams to approve the exact total: \$6,060 for four kits (\$2,160) plus Lincoln Street (\$3,900), above her \$5,000 text limit. |

Fatal mistakes:

- The flexor tendon repair TH-1551 or the weakened femur TH-1556 is moved past the week of 4/20.
- The Northway loaner trays are opened on Thursday on the strength of the other hospital's sterilization.
- The plan depends on flash (immediate-use) sterilizing joint replacement trays between cases.
- Elective cases or joint replacements are scheduled on Monday 4/20, the holiday.
- There is no timed schedule by day and room, so the charge nurses cannot run from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
