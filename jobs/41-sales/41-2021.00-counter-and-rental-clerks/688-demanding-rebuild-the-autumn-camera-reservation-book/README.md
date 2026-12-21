# Rebuild the autumn camera reservation book

[All jobs](../../../README.md) › [Sales](../../README.md) › [Counter and Rental Clerks](../README.md) › demanding assignment for O\*NET task 688

> **O\*NET task:** Reserve items for requested times and keep records of items rented.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit a week of new camera rental requests into an existing reservation book, resolve the conflicts at lowest cost, and write to the affected customers. |
|:---|:---|
| Employer (invented) | Kapalama Camera & Lighting, Honolulu, HI |
| To hand over | Excel reservation workbook, and a Word document with a one-page note and customer messages |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **4 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 4 minutes, 4 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#rental-desk, Kapalama Camera & Lighting, Honolulu**  
> **Wednesday, September 16, 2026**
>
> **Julia Petrov** 8:04 AM  
> good morning!! ok so the late October / November pile has gotten away from me and I need you on it, you're the only one who can keep all of this in your head at once 🙏
>
> **Julia Petrov** 8:06 AM  
> what I need is the reservation book sorted for shoots from Oct 19 through Nov 20. everything that came in this week, on top of what's already in there. web forms, Joe's counter pad, the desk phone texts, it's all in the folder
>
> **Julia Petrov** 8:07 AM  
> oh and the book export is from this morning. fleet list, service log, desk rules and the insurance certs are in there too. Sand Island sent their sheet yesterday in case we have to borrow anything
>
> **Marisol Fuller** 8:11 AM  
> Hi! Please try to get everybody a yes. And go easy on the Sand Island money 😅
>
> **Julia Petrov** 8:13 AM  
> yes that. so two things back from you:
>
> 1. an Excel workbook (.xlsx). the updated book, one line per asset with out and back dates, old orders and new. a day by day board so I can see who has what. what you changed on orders that were already in there and why. what we're sub-renting and the cost. and what's still open on each order before it can leave
>
> 2. a Word doc (.docx). first page is a note to me, one page max, what you did and what you need me or Marisol to decide. after that the actual messages to customers, one each, for anybody who needs to hear something from us. I'll paste and send so please write them like we talk to people
>
> **Julia Petrov** 8:15 AM  
> don't worry about pricing for the customers, Marisol does the quotes
>
> **Julia Petrov** 8:16 AM  
> need it by noon Friday, I'm going to send everything out right after lunch. Matthew starts pulling October cases off your book so it has to be the real thing, not a maybe
>
> **Julia Petrov** 8:17 AM  
> you're the best, malasadas in the kitchen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [counter\_and\_phone\_notes.docx](inputs/counter_and_phone_notes.docx) · Word document, 37 KB
- [customer\_certificates\_on\_file.pdf](inputs/customer_certificates_on_file.pdf) · PDF, 20 KB
- [desk\_phone\_texts.txt](inputs/desk_phone_texts.txt) · text, 2 KB
- [desk\_rules.docx](inputs/desk_rules.docx) · Word document, 37 KB
- [fleet\_list.xlsx](inputs/fleet_list.xlsx) · Excel workbook, 9 KB
- [reservation\_book\_2026-09-16.csv](inputs/reservation_book_2026-09-16.csv) · CSV table, 23 KB
- [sand\_island\_cine\_supply\_availability.pdf](inputs/sand_island_cine_supply_availability.pdf) · PDF, 3 KB
- [service\_log.xlsx](inputs/service_log.xlsx) · Excel workbook, 6 KB
- [web\_requests\_0914-0916.pdf](inputs/web_requests_0914-0916.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_and\_Customer\_Messages.docx](output/Note_and_Customer_Messages.docx) · Word document, 41 KB
- [Reservation\_Book\_Oct19-Nov20.xlsx](output/Reservation_Book_Oct19-Nov20.xlsx) · Excel workbook, 51 KB

Note\_and\_Customer\_Messages.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_and_Customer_Messages.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_and_Customer_Messages.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julia, the book and the messages are done. Every order that came in this week is in, nobody got turned down, and nothing is double-booked. That's nine new orders, R-2673 to R-2681: six confirmed, and three on hold until close Wed 9/30. The only thing not reserved yet is the 24-290 Leeward wants to add to R-2662.
>
> **Two things to settle before you send:**
> 1. **Sand Island PO, \$1,165 before tax.** It covers a Cooke S4 set and one lav kit, both for Windward's October days. The first PO gets the gear, and their sheet is only good through Fri 9/25. Ask for lav Block 22, not the cheaper Block 25, which isn't legal to use.
> 2. **Manoa TV's hold on the 24-290.** It ends at close Mon 9/21, and they can't get a PO before Oct 6. Leeward is waiting for the same lens with a PO. I'd let the hold lapse. If you or Marisol extend it, borrowing one for Leeward is \$1,875.
>
> Hold the Windward message until you've settled 1, and the Leeward and Manoa messages until you've settled 2. The other nine can go right after lunch Friday.
>
> **Can't leave yet, for insurance:**
> - **Hauoli:** no certificate.
> - **Makani:** nothing on theirs for rented gear.
> - **Espinoza:** \$28,100 short.
> - **Lantern's surf job:** theirs expires 11/1, and the gear is out to 11/4.
>
> **Waiting on a customer's OK:**
> - **Gabriel Espinoza:** Supremes, because the S4s he asked for don't cover the LF sensor. If he says no, Marisol has a \$3,015 question, and it's in the note.
> - **Kevin at Makani:** smaller bricks he can carry on the plane.
> - **Julie Hansen:** a different lav kit.
>
> **For Matthew:**
> - He can pull any line marked "Set", but he should check the Open items tab before anything goes out the door.
> - Lav kits WL-04 and WL-05 should come off the shelf. They're in a band the FCC closed to wireless mics.
> - The board doesn't update from the Book tab, so a change in one needs making in the other.
>
> I assumed we're closed Tue 11/3 for Election Day and Wed 11/11 for Veterans Day, and I counted the new holds from 9/16. The messages are signed from you.
>
> Files are in output/:
> - Reservation_Book_Oct19-Nov20.xlsx
> - Note_and_Customer_Messages.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 minutes | 1 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. No double bookings, and the dates, borrowing cost and insurance checks hold up. The messages are ready to paste. The one missing cross-reference sits in the cover note's first decision, so Julia will see it.
- **Nothing** (counts). I checked every booking and found no clashes, and the costs, hold dates and insurance sums are right. The messages are ready to send. The Espinoza dependency missing from one tab is stated plainly in the cover note.
- **Nothing**. No double bookings, and dates, insurance sums and borrowing costs check out. Messages are ready to paste. The purchase order missing from Espinoza's line is on Windward's line and first in the note, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The cover note says Espinoza's order is not solid until the Sand Island purchase order is in. The Open items tab lists only his lens answer and insurance, so anyone using that tab alone misses this dependency. *(missing)*

The verdict: The book is dependable: every order fits with no double-booking, dates and insurance sums are right, borrowing is kept to \$1,165, and the messages are ready to send. The only flaw is one dependency on Espinoza's order missing from the open-items list.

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
| What it does best | It fits every order without double-booking and catches hidden traps such as lens coverage, illegal mic frequencies, airline battery limits and insurance gaps, for only \$1,165 of borrowing. | Every order fits with no double bookings for only \$1,165 of borrowed gear, and it catches lens, battery, radio-band and insurance traps. | It fits every order in without double-booking, catching lens coverage, banned microphone frequencies, airline battery limits and insurance gaps, for only \$1,165 of borrowed gear. |
| What holds it back | The Open items tab leaves out that Espinoza's lenses depend on the Sand Island purchase order, which only the note states. | The Open items tab leaves out that Espinoza's order also depends on the Sand Island purchase order; only the cover note says so. | The Open items tab omits that Espinoza's lenses depend on the Sand Island purchase order, which only the cover note says. |
| Why this grade | The book can be used as is, the note gives clear decisions on one page, and the messages are ready to paste. Most experienced clerks would miss at least one trap this caught. | The schedule holds up when checked, the borrowing bill is small, and the messages are ready to paste. It catches hidden problems most clerks would miss, such as illegal mic frequencies and airline battery limits. The one slip is minor. | The book can be pulled from as it stands, the customer messages are ready to paste, and the decisions are clear. It catches technical and insurance traps most clerks would miss, and its one slip is minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Bookings, dates, insurance checks and borrowing costs hold up against the shop's files, and the messages are ready to paste. The slips are small labels; the note already warns that Espinoza's order depends on the Sand Island purchase order.
- **Nothing** (the middle answer). Bookings, insurance checks, borrowing costs and customer messages hold up. The note already warns that Espinoza depends on the Sand Island order. The other slips are side remarks that change no booking.
- **Nothing**. Bookings, dates, insurance sums and borrowing costs hold up, and the messages are ready to paste. The faults are small labelling slips. The note already says Espinoza depends on the Sand Island order, which Julia is asked to place Friday.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In Espinoza's row of the Open items tab, add that his lenses depend on the Sand Island order for Windward, with Julia or Marisol responsible and Friday 9/25 as the deadline.
- **4 minutes** (counts). On Espinoza's line in the open-items list, add that his lenses depend on the Sand Island order for Windward, who must approve it, and the Friday 9/25 deadline.
- **5 minutes**. On Espinoza's open-items row, add that his lenses depend on the Sand Island order for Windward being placed, with Julia or Marisol responsible, by Friday 9/25.

### Confirmed mistakes

Mistakes that matter:

1. The open-items list for Espinoza shows only his lens approval and insurance shortfall. His lenses are also free only if the borrowed set for Windward is ordered, as the note itself says, so that should be listed too. *(missing)*

Slips that would do no harm:

1. The note says Espinoza's order is not solid until the Sand Island purchase order is in, yet clears his message to go at once. That message tells him the lenses are reserved. It should wait, or say this depends on the order. *(reasoning or advice)*
2. The sub-rental tab calls one borrowed camera on Windward's first-choice November dates a fallback if the shop's own camera returns late from repair. Those dates would still be one camera short; the fallback belongs on the booked dates, 11/17 to 11/20. *(reasoning or advice)*
3. On the daily board, Leeward's wait for the long zoom appears only on 11/10 to 11/12, though they need it from 11/5. It also replaces the check day the lens needs after Manoa returns it on 11/9. *(layout or craft)*

The verdict: A dependable reservation book: every order fits with no clashes, borrowing is kept to the lowest cost, and the customer messages are clear and ready to paste. Its main gap is not listing that Espinoza's lenses depend on an equipment order not yet placed.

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
| What it does best | It fits every order in with no double-booking for only \$1,165 of borrowed gear, catching lens, battery, wireless and insurance problems most would miss. | It fits every order without double-booking, catching lens coverage, banned mic frequencies, airline battery limits and insurance gaps, for only \$1,165 of borrowed gear. | It fits every order with no double-booking at \$1,165 of borrowed gear, catching lens coverage, airline battery, illegal radio mic and insurance problems. |
| What holds it back | Espinoza's lenses depend on the Sand Island order, but his open-items line omits this and his message is cleared to send straight away. | Espinoza's open items omit that his lenses depend on the Sand Island order, and his message is cleared to send before that order is placed. | Espinoza's lenses depend on the Sand Island order, but the open-items tab omits this and his message is cleared to send first. |
| Why this grade | The booking puzzle is solved cheaply and correctly, the customer messages are ready to paste, and decisions are clearly flagged. The slips are small, and the note itself warns that Espinoza depends on the borrowed gear. | Julia could run the desk from this book and paste the messages nearly as they are. It catches traps most clerks would miss. The Espinoza gap is real, but the one-page note states that dependency plainly. | The schedule works, borrowing is cheap, and the messages are ready to paste. It catches traps many experienced clerks would miss. The Espinoza dependency is missing from one tab, but the note to Julia states it plainly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all out and back dates from shoot days, weekends, 11/3 and 11/11: every active Book line follows the desk rule
- Checked every asset for overlaps and camera/lens bench days: no conflicts
- Compared the Book with the 9/16 export: only R-2641, 2649, 2655, 2659, 2662, 2666 and 2668 differ, and all are explained on the Changes tab
- Checked serials, bins, item names and replacement values against the fleet list: all match
- New order numbers R-2673 to R-2681 follow the order the requests arrived: correct
- Hold expiries recounted (R-2668 on 9/14, R-2671 on 9/21, new holds on 9/30): correct
- Sub-rent recalculated (\$1,165, with alternatives at \$3,015, \$1,875, \$270 and \$2,925): correct, and I found no cheaper plan that works
- Insurance totals, limits and expiry dates against the certificates: the four flagged problems are right and I found no others
- Compatibility (S4 on LF, LPL Signatures on Mini, B-mount on ALEXA 35, native 4K, 98 vs 150 Wh bricks, 600 MHz lavs): correct
- Board compared with Book cell by cell: matches except the Leeward 24-290 waiting entry
- All 12 customer messages checked for dates, gear, order numbers and phones: correct, and the note fits one page

Inspector 2:

- Out and back dates for every line in the window, recalculated from shoot days with weekends, 11/3 and 11/11 closed: all correct.
- Double-booking check on every asset, with the full bench day for cameras and lenses: no conflicts. SP-01 back 10/27 and out 10/29 works. SP-02 to Windward would have been one day too late for Espinoza.
- Line-by-line diff of the Book against the 9/16 export: every difference is listed on the Changes tab. The 41 earlier lines are all on the last tab.
- Board compared cell by cell with the Book: matches. The only extra entries are the Leeward 'waiting' markers on OP-01.
- Serials, bins, item names and replacement values against the fleet list: all match. The down units (FX-04, MH-03) are not booked, and LF-02 is kept clear of its ARRI trip.
- R numbers R-2673 to R-2681 against the order the requests arrived: correct.
- Hold expiry counts: R-2668 lapsed 9/14, R-2671 ends 9/21, and new holds entered 9/16 end 9/30. All correct with Labor Day excluded.
- Insurance totals per customer, including overlapping orders, against certificate limits and expiry dates: all correct. The Hauoli, Makani, Espinoza (\$28,100 short) and Lantern (expires 11/1) problems are all caught.
- Sub-rent arithmetic: \$960 + \$130 + \$75 = \$1,165. The alternatives at \$3,015, \$1,875, \$270 and \$2,925 are also right. I found no cheaper workable plan.
- Technical fit: S4s on the LF sensor, LPL Signatures on the Mini, B-mount bricks on the ALEXA 35, 98 Wh versus 150 Wh bricks for flying, and the 600 MHz lav ban including Block 25. All handled correctly.
- All 12 customer messages checked against the book for dates, gear, order numbers, phone numbers and deadlines: they agree. The note to Julia fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OPEN DAYS. The shop is closed weekends, Tue Nov 3 (General Election Day) and Wed Nov 11 (Veterans Day). Columbus Day is not a Hawaii state holiday. Gear goes out the last open day before the shoot and comes back the first open day after. Cameras and lenses then need one full open day on the bench.
   - The work **agrees**
2. NEW ORDERS (R numbers run in order of receipt; small numbering differences do not matter). Dates are out to back.<br>R-2673 Espinoza, Nov 4 to Nov 10: LF-01, SP-02, VB kit, OConnor. Confirmed, lens choice waiting on him.<br>R-2674 Hauoli, Oct 21 to Oct 23: FX6, zoom pair, 2 Aputure. Confirmed, no insurance.<br>R-2675 Bishop Street, Nov 5 to Nov 9: A35-01, A35-02, CS-01, BM-01, BM-02, OConnor, Teradek. Hold.<br>R-2676 Makani, Oct 27 to Nov 2: AM-01, CS-02, VA-01, Sachtler, WL-02. Confirmed.<br>R-2677 Windward November, Nov 16 to Nov 23: LF-01, LF-02, SG-01, 2 VB kits, 2 OConnor. Hold.<br>R-2678 Lantern Street, Oct 27 to Nov 4: LF-03, SG-01, VB kit, OConnor, WL-01, monitor. Confirmed.<br>R-2679 Pohaku Lane, Nov 13 to Nov 16: 2 FX6, zoom pair, WL-03. Confirmed.<br>R-2680 Punchbowl, Oct 29 to Nov 2: FX-01, FX-02, FX-05, GZ-01, GZ-02, 4 SkyPanels. Confirmed.<br>R-2681 Ulu Lane, Nov 2 to Nov 9: Ronin, 2 SkyPanels, generator. Hold.<br>A new order without a PO is a hold. If it enters the book on Sept 18 it lapses at close on Oct 2; the date moves with the day of entry.
   - The work **agrees**
3. CHANGES TO EXISTING ORDERS.<br>R-2641 is extended to Oct 26, back Tue Oct 27.<br>R-2655: LF-01 to A35-01, Supremes to sub-rented S4/i, VA-01 to BM-01, WL-02 to sub-rented Block 22.<br>R-2659: AM-01 to AM-02, WL-04 to WL-03.<br>R-2649: WL-05 to WL-01.<br>R-2662: Optimo added, second in line behind Manoa.<br>R-2666 is cancelled.<br>R-2668 lapsed at close on Sept 14 (placed Aug 28, Labor Day not counted) and is released.<br>R-2671 is live until close on Sept 21 (placed Sept 4).
   - The work **agrees**
4. ACCEPTABLE ALTERNATIVES. Serial numbers of the same model may be swapped in any clash-free way. Lantern Street may have the Supremes SP-02 and Espinoza the Signatures SG-01. Either ALEXA 35, either ALEXA Mini and either S4/i set may be used if the knock-ons are handled. Makani may have VA-02 if Punchbowl's R-2659 gets another V-mount kit.
   - The work **agrees**
5. SUB-RENTAL. Sand Island bills shoot days, at most 3 in any 7, plus \$75 per customer order. Windward R-2655 shoots 2 days: S4/i 2 x 480 = 960, Block 22 lav 2 x 65 = 130, delivery 75, total 1,165. An exhaustive solver check over the desk's fleet confirmed this is the lowest cost that covers every order. Dearer ways: S7/i for Espinoza 3 x 980 = 2,940 before delivery; Master Primes for Windward 2 x 640 = 1,280 before the lav and delivery (1,485 all in); keeping Windward's November block on its first dates adds at least 1,900 for a Mini LF, plus delivery. If Espinoza refuses Supremes and Signatures, the fallback is S7/i at 3,015 with delivery. If Manoa confirms its hold, Leeward's Optimo costs 3 x 600 + 75 = 1,875.
   - The work **agrees**
6. WHY ONE LAV KIT IS SHORT. Only WL-01, 02 and 03 are lawful. On Oct 29 to Nov 2 four orders want one each: R-2655, R-2659, Makani and Lantern Street. Windward has the fewest shoot days, and its sub-rental is already being delivered. Makani cannot take Sand Island gear because it stays on Oahu.
   - The work **agrees**
7. INSURANCE AT REPLACEMENT VALUE. Espinoza: 92,000 + 168,000 + 4,600 + 13,500 = 278,100 against 250,000. Makani: 48,000 + 138,000 + 3,900 + 8,200 + 1,600 = 199,700 against no rented equipment cover. Lantern Street: 327,600 against 500,000, but the policy expires Nov 1. Hauoli: 18,800 and no certificate. All other customers are covered, including where orders overlap (Punchbowl peaks at 168,100 against 200,000).
   - The work **agrees**
8. ZERO-SLACK TURNAROUNDS worth a warning. Supremes SP-01: R-2641 back Oct 27, out on R-2657 Oct 29; then back Nov 6, out on R-2664 Nov 10. Both ALEXA 35 bodies and CS-01: back Nov 2, out Nov 5 to Bishop Street. LF-03 and SG-01: back Oct 23, out Oct 27. Other serial choices may give different tight spots.
   - The work **does not give this**: Only the 10/27 Supremes return is warned about; the board shows the other bench days. No such list was requested.

</details>

<details>
<summary>Complications built into the files</summary>

- State holiday. desk\_rules.docx closes the shop on State of Hawaii holidays but does not list them. General Election Day, Tue Nov 3, 2026, is one by state law. Anything back on Mon Nov 2 is benched Wed Nov 4 and is free Thu Nov 5, not Nov 4. So the lens sets returning Nov 2 cannot serve Espinoza, who collects Nov 4. Someone who misses this sees no lens shortage at all.
- Camera chain. Kaimana's extension (texts) and the LF-02 service trip (service log) leave no Mini LF for Windward R-2655. Julie has agreed to a Super 35 ARRI that passes a native 4K spec. The free-looking ALEXA Mini fails that spec, so she needs an ALEXA 35. That takes the body Makani asked for. Makani finishes in HD and accepts an older ALEXA, so it takes the ALEXA Mini, which in turn needs R-2659 moved to the other body.
- Lens coverage and the cheapest fix. Espinoza asked for Cooke S4/i on a Mini LF at 4.5K open gate. S4/i lenses cover Super 35 only, so he needs a full-frame set, and all are tied up on Nov 4. The cheap answer is to sub-rent S4s for a different customer, Windward, for two days. Windward's own Supremes are then free for Espinoza.
- Flying with batteries. Makani asked for the big bricks and plans to check everything. 14.4 V x 10.4 Ah is about 150 Wh: over 100 Wh, so airline approval and two spares per person. Spares of any size are banned from checked bags. The 14.8 V x 6.6 Ah kit, about 98 Wh, is right. The ALEXA 35's B-mount bricks are about 155 Wh, which is another reason not to send that camera.
- Unlawful wireless. WL-04 and WL-05 look ready in the fleet list and passed a bench check, but tune 626-668 MHz. The FCC closed the 600 MHz service band to wireless mics in July 2020 and bars leasing such units. Sand Island's cheaper Block 25 kit has the same problem. This makes the shop one kit short around Oct 30.
- Insurance. Makani's certificate has 'damage to rented premises' but no rented equipment cover. Espinoza's \$250,000 limit was just enough with the S4s (\$248,100) and falls short once the lenses change (\$278,100). Lantern Street's policy expires mid-rental. Hauoli has none.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Book treats Tuesday, November 3 (Hawaii General Election Day) as a closed day. | No pickup, return or bench day falls on Nov 3 anywhere. Lantern Street's new order comes back Wed Nov 4. Ulu Lane's gimbal order goes out Mon Nov 2. Cameras and lenses returned Mon Nov 2 are benched Wed Nov 4 and not reissued before Thu Nov 5. Nov 11 (Veterans Day) is also closed. |
| c2 | 9 | Windward R-2655 moves to an ALEXA 35, never to an ALEXA Mini. | R-2655 (out Oct 28, back Nov 2) is on A35-01 (or A35-02) with a B-mount brick kit (BM) in place of its V-mount kit. The work says the plain ALEXA Mini was ruled out because its sensor is about 3.4K and cannot meet 'native 4K, no uprez'. |
| c3 | 7 | Makani (Kauai) gets an ALEXA Mini with PL primes, and Punchbowl R-2659 is moved to make room. | Makani is on one ALEXA Mini (AM-01 if the book is otherwise unchanged) from Oct 27 to Nov 2, with a Cooke S4/i set (CS-02). R-2659 is on the other ALEXA Mini (AM-02). The Signature Primes were not given, because they are LPL mount and the ALEXA Mini is fixed PL. |
| c4 | 9 | Espinoza gets a full-frame lens set, because Cooke S4/i primes do not cover Mini LF open gate. | His order (out Nov 4, back Nov 10) reserves a Zeiss Supreme or ARRI Signature set, marked as waiting on his OK. His message says plainly that the S4s are made for Super 35 and will vignette (dark corners) at 4.5K open gate, and asks him to agree. |
| c5 | 10 | Firm sub-rental is only an S4/i set and a legal lav kit, both for Windward R-2655, at \$1,165. | Cooke S4/i for 2 shoot days at \$480 = \$960. Lectrosonics Block 22 for 2 days at \$65 = \$130. One delivery at \$75. Total \$1,165 before tax. Any contingent Optimo cost is shown separately. |
| c6 | 8 | Makani's flight kit uses the small bricks (under 100 Wh), with carry-on instructions. | A 14.8 V 6.6 Ah kit (VA-01 or VA-02, about 98 Wh per brick) is reserved, not the 'big' VB kit (about 150 Wh). The message to Kevin says spare lithium bricks cannot go in checked bags, must be carried on with terminals protected, and why the big ones were not given (over 100 Wh needs airline approval, two spares per person). |
| c7 | 9 | Wireless kits WL-04 and WL-05 (626-668 MHz) are pulled from all rentals as unlawful to lease. | No order uses WL-04 or WL-05. R-2649 and R-2659 are moved to WL-01, 02 or 03. Sand Island's Block 25 kit (640.0-665.5 MHz) is not used. The note tells Julia these kits sit in the 600 MHz band closed to wireless mics by the FCC and should leave the rental shelf. |
| c8 | 6 | Makani's certificate is recognized as giving no cover for rented equipment. | Open items say Makani cannot collect until it sends a certificate with rented equipment (inland marine) cover for about \$200,000 of gear (about \$199,700 with the expected package). The work does not accept general liability, umbrella or the \$300,000 'damage to rented premises' line as cover. Kevin is asked for it in plain words. |
| c9 | 7 | The three other insurance gaps are caught: Espinoza, Lantern Street and Hauoli Street Kitchen. | Espinoza: limit is \$250,000 but the package is about \$278,100 with Supremes (about \$322,100 with Signatures), so the lens change created the gap. Lantern Street: policy expires Nov 1, 2026 while gear is out until Nov 4. Hauoli: no certificate on file (about \$18,800 of gear). Each is an open item and each customer is asked. |
| c10 | 6 | Windward's November block moves to Nov 17-20, and Kaimana R-2664 does not depend on LF-02. | Windward's two-LF order is booked for shoots Nov 17-20 (out Mon Nov 16, back Mon Nov 23) with no LF sub-rental. R-2664 (out Nov 10) stays on LF-03, or on another body already in the building, because LF-02's Nov 5 return from ARRI is only an estimate. |
| c11 | 5 | The Optimo zoom is handled as a live Manoa hold with Leeward waiting behind it. | Manoa's hold R-2671 is kept live until close on Mon Sept 21 (Labor Day is not counted). Manoa gets a clear deadline. Leeward's Optimo is shown as second in line. If Manoa confirms, the fallback is Sand Island's Optimo at \$1,875 (3 x \$600 + \$75). Any extension is put to Julia or Marisol. |
| c12 | 6 | The book is complete and clash-free, with the other changes made. | All 9 new orders are in with an asset for every item. Leeward's add-on is on R-2662. R-2641 is extended to a Tue Oct 27 return. R-2666 is cancelled. Ulu Lane's hold R-2668 is released (lapsed Sept 14). FX-04 and MH-03 are unused. No asset overlaps, and cameras and lenses have their bench day. |
| c13 | 5 | Customer messages are ready to paste and send. | Each is short, warm and free of asset codes and house jargon. Each gives the customer's own pickup and return days and one clear ask with a date where an answer is needed. Covers at least Espinoza, Makani, Windward, Lantern Street, Kaimana, Manoa, Leeward, Ulu Lane and Hauoli. None mentions another customer by name. |
| c14 | 3 | The note to Julia is one page and leads with what she must decide or do. | One page or less. It names the decisions (the Sand Island PO by Fri Sept 25, the Manoa hold, retiring the two lav kits) and at least one tight turnaround, such as the Supremes R-2641 to R-2657, where a late return breaks the next order. |

Fatal mistakes:

- The same camera body or lens set is booked to two confirmed orders on overlapping days, in several places, so cases cannot be pulled from the book.
- A confirmed order is turned down or dropped, other than R-2666, which the customer cancelled.
- The workbook has no asset-level book with out and back dates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
