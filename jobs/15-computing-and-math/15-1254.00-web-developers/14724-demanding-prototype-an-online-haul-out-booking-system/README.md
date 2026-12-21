# Prototype an online haul-out booking system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14724

> **O\*NET task:** Create Web models or prototypes that include physical, interface, logical, or data models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a working booking prototype for a boatyard, with its data model, PostgreSQL schema and a short record of decisions. |
|:---|:---|
| Employer (invented) | Roseville Basin Boat Works, San Diego, CA |
| To hand over | Single-file HTML prototype, data model PDF, SQL schema file and two-page decisions PDF |
| Time a person needs from scratch | **54 hours** (three estimates: 46, 54, 64) |
| Left for a person after the AI | **1 hour 40 minutes**, so 96.9% of a person's time is saved (three judges: 20 minutes, 1 hour 40 minutes, 2 hours 20 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WEB-2217**  
> **Requested by:** Douglas Oliver, Director of Operations, Roseville Basin Boat Works, San Diego  
> **Assigned to:** Web Team  
> **Opened:** Monday, February 23, 2026  
> **Due:** Friday, February 27, 2026, 12:00  
> **Subject:** Online haul-out booking: working prototype and data model
>
> Owners book haul-outs by phone or through a form most of them never finish. Before I pay to have the replacement built, I want to see it working and I want to know what sits under it.
>
> Hand over four files:
>
> 1. **haulout-prototype.html**. One file. It opens with a double-click and needs no network. It has the owner's side, from boat details to a reference number, and the lift desk's side, where Svetlana sees the day and confirms, moves or refuses a request. Both sides run on the same bookings, so a request made on one shows on the other at once. It works from our rules, the YardLog export and the tide table. If I type in a boat that is not on your list, I expect the right answer.
> 2. **data-model.pdf**. The logical model and the physical model, drawn so they can be read, every table shown.
> 3. **schema.sql**. The physical model for PostgreSQL 16. It runs on an empty database without errors. Two boats in one place at one time must be impossible, not unlikely.
> 4. **decisions.pdf**. Two pages at most. First, the eight acceptance vessels: haul, lift, bay, planned launch, estimate, deposit, and what the owner is told at the end. Then every point in the attached thread where people disagree or cannot have what they asked for: what you decided and why. One answer each. I do not want options.
>
> Other requirements:
>
> - Fix the prototype's clock at Monday, February 23, 2026, 08:00. Run each acceptance vessel by itself against the export and give the first slot offered.
> - An owner must be able to do this on a phone, standing on the dock.
> - Returning owners do not retype what we already hold.
> - An owner we cannot help is told why, and what to do next.
>
> Payment, logins and outgoing messages are out of scope. Mock them and label them as mocked.
>
> Gabriel, Svetlana, Kai and Thomas see it on Tuesday, March 3. After that six owners try it. Nobody is free to answer questions this week. Where something needs deciding, decide it and write it down.
>
> Douglas Oliver

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_haul-out-booking-positions.eml](inputs/FW_haul-out-booking-positions.eml) · email, 5 KB
- [acceptance-vessels.pdf](inputs/acceptance-vessels.pdf) · PDF, 43 KB
- [current-haul-out-form-phone.png](inputs/current-haul-out-form-phone.png) · picture, 73 KB
- [lift-and-yard-rules-rev7.docx](inputs/lift-and-yard-rules-rev7.docx) · Word document, 39 KB
- [lift-desk-callbacks-jan-2026.csv](inputs/lift-desk-callbacks-jan-2026.csv) · CSV table, 7 KB
- [lifts-bays-rates-2026.xlsx](inputs/lifts-bays-rates-2026.xlsx) · Excel workbook, 12 KB
- [rbbw-logo.svg](inputs/rbbw-logo.svg) · drawing (SVG), 1 KB
- [tidedesk-lift-wells-2026-01-01\_2026-05-15.csv](inputs/tidedesk-lift-wells-2026-01-01_2026-05-15.csv) · CSV table, 146 KB
- [vessel-register-2026-02-20.csv](inputs/vessel-register-2026-02-20.csv) · CSV table, 23 KB
- [web-brand-sheet-v3.pdf](inputs/web-brand-sheet-v3.pdf) · PDF, 48 KB
- [yardlog-export-2026-02-20.csv](inputs/yardlog-export-2026-02-20.csv) · CSV table, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [data-model.pdf](output/data-model.pdf) · PDF, 382 KB
- [decisions.pdf](output/decisions.pdf) · PDF, 107 KB
- [haulout-prototype.html](output/haulout-prototype.html) · web page, 184 KB
- [schema.sql](output/schema.sql) · SQL code, 40 KB

haulout-prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="haulout-prototype.html, page 1" width="420"></a>

data-model.pdf (the first 1 of 6 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="data-model.pdf, page 1" width="300"></a>

decisions.pdf (the first 1 of 2 pages):

<a href="preview/3.webp"><img src="preview/3.webp" alt="decisions.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Douglas,
>
> The four files for WEB-2217 are done: the working prototype, the data model, the PostgreSQL schema and the two-page decisions.
>
> **Opening the prototype.** Double-click `haulout-prototype.html` in Chrome or Edge. The strip at the top switches between:
> - **Owner:** the booking pages.
> - **Lift desk:** Svetlana's screen. Open it in a second window in the same browser and a request shows up there within a second.
> - **Acceptance:** the eight vessels, worked out live. "Try her" fills in what that owner said, so you can walk it through.
> - **Reset:** clears your test bookings.
>
> **The eight vessels.**
> - Windward Ember and Bait Money are confirmed as soon as the deposit is in.
> - Two Sisters is refused at the beam.
> - The other five get a held slot, and the desk checks the lift plan before confirming.
>
> **Before Tuesday**
> 1. **Ten old holds in YardLog have passed 72 hours, so I treated their slots as free.** Every first slot offered except Norrsken's depends on that. If Svetlana still means to honor any of them, the answers change.
> 2. **The tide printout is in standard time.** From March 8 the yard clock is an hour ahead of it. The prototype corrects for this. Anyone reading the printout by hand has to add the hour.
> 3. **I promised owners an answer by 3:30 pm the next working day.** Svetlana and Gabriel need to agree they can keep that.
> 4. **Thomas does not get two things he asked for.** The 8.5% fee is in the first price, because of California's pricing law. The form takes no card numbers. Have your attorney confirm the fee point.
>
> **What I checked.** The slot rules were written twice, separately, and agreed on about 1,500 test boats. The schema ran clean on an empty PostgreSQL 16 database and took your whole export. With 12 people going for one slot at once, one got it and 11 were refused.
>
> **What I have not checked.** I have not timed the three-minute target with real owners, tried it on an actual phone, or had an outside accessibility audit done.
>
> **Before the six owners try it**
> - The file contains the register's boat details and YardLog's bookings and remarks, but no owner names, phones or addresses. Use it on your own devices and do not post it or send it out.
> - Bookings stay in the browser they were made in, so a phone and the desk PC will not see each other's.
> - Your files gave no lift desk phone number, so owners we cannot book online can ask for a call instead.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The booking pages, rules, prices and double-booking protection work and suit the demonstration. But Svetlana, who works only by keyboard, cannot type a date on her own screen. The other faults can wait for the real build.
  - Make the lift desk's two date boxes wait for a complete typed date, because Svetlana uses only the keyboard and now lands on the wrong day. (20 minutes)
- **1 hour 40 minutes** (counts). The booking pages, eight test boats and decisions are sound. But Svetlana's typed dates fail on the screen she sees Tuesday, and the database can confirm hauls without a deposit or refuse allowed bookings.
  - Make both date boxes on the lift desk screen wait for a complete typed date, because Svetlana works only by keyboard and now lands on the wrong day. (15 minutes)
  - Make the database confirm a haul only when the full deposit is recorded and the lift plan is good, instead of trusting a status anyone can type. (35 minutes)
  - Change how the database assigns crews from April 6, so it stops refusing bookings the rules allow and the prototype offers. (45 minutes)
  - Fix the owner's reference lookup so existing booking numbers starting with YL are found. (5 minutes)
- **2 hours 20 minutes**. The eight test boats, booking flow and decisions hold up, and the database installs cleanly. But Svetlana cannot type dates on her screen, and the database breaks the deposit rule and refuses some valid bookings.
  - Make the lift desk's two date boxes wait for a full typed date, so Svetlana can jump to a day or move a boat from the keyboard. (20 minutes)
  - Make the database confirm a haul only when the full deposit is actually recorded and the lift plan is approved, and match the data model to it. (45 minutes)
  - Change how the database assigns crews from April 6, so it stops refusing bookings that the rules allow and the website offers. (60 minutes)
  - Fix the owner page's reference lookup so existing booking numbers starting with YL are found. (5 minutes)
  - Make the database clear expired holds before a yard closure or lift outage is entered, so the entry does not fail. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. From April 6, when a second crew starts, the database can refuse a legal booking. It ties each job to a named crew and never reshuffles, though the rules only count crews. The prototype would offer that same time. *(does not work)*
2. The lift desk's two date boxes redraw while a date is being typed, so the rest is lost and the wrong day appears. Svetlana works only from the keyboard, and the boxes should wait for the full date. *(does not work)*
3. The owner page's reference lookup cannot find any booking that came from YardLog. A genuine number such as YL-25571 gets "We cannot find that reference", because the code drops the hyphen and never restores it. *(does not work)*
4. The data model says "confirmed" is worked out from the deposit and the lift plan. The database actually trusts a status anyone can type, so a haul can be confirmed with no deposit, or with \$1 paid against \$150 due. *(does not work)*
5. Entering a yard closure or taking a lift out of service fails if an expired hold still sits on that day. The rules say an expired hold frees everything at once, but only new bookings and moves clear it. *(does not work)*

Slips that would do no harm:

1. If a boat's sling card expires before the requested day, the site says nothing works for her. It should treat her as never lifted, ask her weight and offer times. Only one boat, on April 17, is affected now. *(reasoning or advice)*
2. The decisions paper says extras will be paid through a second payment link. The database allows only one payment per booking and has nowhere else to record another. *(missing)*

The verdict: All eight test boats get the right slot, price and answer, the disputes are settled clearly, and double booking is blocked. But the database can refuse legal bookings from April 6 and confirm hauls without a deposit, and the desk's date boxes and YardLog reference lookup fail.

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
| What it does best | A working booking engine applies the yard's tide, crew, bay and expired-hold rules, and shows the same eight answers as the decisions paper. | A working prototype applies the yard's tangled rules correctly, catching the tide-table clock shift and expired holds, and explains every result plainly. | The prototype applies the yard's real rules, including the standard-time tide trap and lapsed holds, and works out all eight test boats live. |
| What holds it back | The database can refuse a legal two-crew booking and accept a confirmed haul without proper payment, and the lift desk's date boxes fail keyboard typing. | The database can mark a haul confirmed without a proper deposit and can refuse a legal booking once the second crew starts. | The database can mark a haul confirmed without the proper deposit, and can refuse a legal slot once the second crew starts. |
| Why this grade | All four files work and are ready to show. It catches traps most would miss, such as the tide table's clock and lapsed holds. The faults are real but fixable before building, and double-booking is truly blocked. | All four files work and answer the request, including traps most developers would miss. The faults are real, but they can be fixed before the build and would not spoil Tuesday's demonstration. | All four files are ready to show on Tuesday, with a working booking flow, a one-screen lift desk and firm decisions. The database gaps and date-box fault need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own slot finder from Rules Rev 7, the workbook, the tide table and YardLog, then ran all eight acceptance vessels. Haul, lift, bay, planned launch, estimate and deposit all match decisions.pdf and the prototype's Acceptance tab.
- Ran 700 random boats through both my finder and the prototype's rules engine. They agreed except for 6 half-bay picks, which come down to how rule 6.3 is read.
- Checked the claims in decisions.pdf: 10 of 12 holds lapsed, 88 of 195 cards current, 32 boats with no contact, the three-times-in-January counts, contrast ratios, and the effect of old holds and daylight time. All correct.
- Walked the owner side at 320 and 375 px wide: known boat, new boat, metric, gross tons typed as weight, too wide, too deep, too long. No sideways scrolling and the answers were right.
- Opened the lift desk at 1366 x 768. It fits with no page scroll. A request from a second window appeared, and opening, moving and confirming worked from the keyboard.
- Looked up an existing YardLog reference (YL-25571) in the owner side's reference box. It was not found.
- Ran schema.sql on an empty PostgreSQL 16 database. No errors, 28 tables. The full tide table, register and all live YardLog bookings loaded.
- Tested two-crew days in the schema. It refused a legal booking that the prototype offers.
- Tested adding a lift closure over a lapsed hold in the schema. It was refused.
- Viewed data-model.pdf pages 1 to 5 and decisions.pdf page 1 as images. They are readable, and the tables and columns match schema.sql.

Inspector 2:

- Wrote my own slot engine from Rules Rev 7, the workbook, the export and the tide table (with the March 8 hour shift). All eight acceptance vessels match on haul, lift, bay, launch, estimate, deposit and outcome.
- Ran 400 random boats through the prototype's engine and mine. 397 gave the same first slot. The other 3 were half-bay picks where the prototype reads rule 6.3 better than I did.
- Re-derived the figures in decisions.pdf: 10 of 12 holds lapsed, 88 of 195 boats with a current card, 32 with no contact, Windward Ember pushed to Mar 24, Red Shift to Apr 14, the contrast ratios and the January callback counts. All are right.
- Ran schema.sql on an empty PostgreSQL 16 database: no errors, 28 tables. The whole YardLog export, register and tide table loaded. Every column appears in data-model.pdf.
- Tested the schema with short hauls on Monday, April 13, when two crews are on. It refused a valid fourth booking.
- Tested deposits in the schema. A \$1 deposit, or none at all, can still give confirmed = true. A second payment on a booking is rejected.
- Walked the owner side at 375 px with all the acceptance vessels, and at 320 px with odd boats: over weight, 95 ft long, too deep, tons typed as weight, blank weight. No sideways overflow or script errors, and the reasons and next steps were right.
- Made owner bookings with the desk open in a second window. They showed up there. The desk fits 1366 x 768, 650 and 600 high without scrolling, and no bay text is cut off on any day.
- Worked the desk from the keyboard. Opening and walking the list work. Typing a date in either desk date box fails.
- Looked at every page image of both PDFs. All are readable, with no overlaps that hide content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE SLOTS ARE FOUND. Clock is Mon Feb 23, 2026, 08:00, so the first day offered online is Thu Feb 26. For each half-hour start, check in order: lift can take weight and beam; lift and crew free; tide high enough at every half hour from start to end (tide needed = draft + 2 ft - well depth; well depth is 9.5 ft for Lift 1 and 7.0 ft for Lift 2); pad free for 2 hours after the haul; a workable launch on the same lift within 5 calendar days after the last yard day; a bay free from haul start to launch end. Earliest start wins; on a tie use Lift 2. Ignore CXL rows and holds older than 72 hours. These answers were worked out twice, by two separately written programs, and agreed. The export itself has no clashes and breaks no rule.
   - The work **agrees**
2. ACCEPTANCE VESSELS (haul / lift / bay / planned launch / estimate / deposit / what the owner is told)<br>AV-1 Windward Ember: Wed Mar 4 12:30-13:30 / Lift 2 / A4 / Tue Mar 10 09:30 / \$3,948.04 / \$1,000 / confirmed once the deposit is paid (card SC-2412, May 2024, 40.2 ft = 41 ft, 19,800 lb).<br>AV-2 Persistence: Mon Mar 9 12:30-13:30 / Lift 1 / B5 / Mon Mar 16 09:30 / \$3,425.35 / \$900 / held, not confirmed, lift desk to check (card ran out June 2024). Lift 2 needs 2.5 ft of tide; the corrected tide at 12:30 is only 2.38 ft. Lift 1 needs 0.0 ft.<br>AV-3 Meridian Lady: Mon Mar 9 12:30-14:00 / Lift 1 / B5 / Tue Mar 17 09:00 / \$5,585.04 / \$1,400 / held. 57 ft 6 = 58 ft, 75,900 lb.<br>AV-4 Two Sisters: refused at once. Beam 24 ft 6 in; Lift 1 takes 22 ft, Lift 2 takes 15 ft 6. Tell the owner why and to look for a yard with a wider lift. No estimate, no contact details asked for.<br>AV-5 Duet: Mon Mar 16 09:30-10:30 / Lift 1 / B3+B4 / Fri Mar 20 08:30 / \$6,644.27 / \$1,700 / held (no card). 46 ft, multihull at 1.5 times.<br>AV-6 Red Shift: Wed Mar 18 09:00-10:30 / Lift 1 / B3 / Sat Mar 28 07:00 / \$5,103.57 / \$1,300 / held, because the new keel means the card no longer describes her. Needs 4.0 ft of tide for both haul and launch. Tue Mar 17 fails because no launch works in time.<br>AV-7 Bait Money: Mon Mar 16 09:30-10:30 / Lift 2 / A3 rear half (A3R) / Thu Mar 19 08:00 / \$1,859.15 / \$500 / confirmed once the deposit is paid (card SC-2688, April 2025, 22.5 ft = 23 ft).<br>AV-8 Norrsken: Mon Apr 6 07:00-09:00 / Lift 1 / no bay / back in the water by 09:00 / \$713.93 / \$200 / held. 14.20 m = 46.6 ft = 47 ft; 13,800 kg = 30,424 lb, plus 15% = 34,987 lb. Lift 2 is short of water. Two lifts can overlap that morning because Crew 2 has started.<br>Held boats: the hold runs 72 hours, to Thu Feb 26 08:00. If the deposit is paid before the desk has checked, the slot stays held and is still not confirmed.
   - The work **agrees**
3. ESTIMATE METHOD. Feet rounded up x (haul rate + job rate) x 1.5 for a multihull, plus 8.5%. Example AV-1: 41 x (19.75 + 69.00) = 3,638.75; fee 309.29; total 3,948.04; 25% = 987.01, rounded up to \$1,000.
   - The work **agrees**
4. WRONG ANSWERS AND WHAT CAUSED THEM<br>AV-2 on Lift 2 on Mar 9: tide not shifted for daylight time, or old card draft of 7.1 ft used.<br>AV-2 on Mar 4: second crew assumed, launch not checked, or Lift 1 inspection ignored. AV-2 on Mar 5: pad ignored.<br>AV-6 on Tue Apr 14: tide not shifted. AV-6 on Mar 17: launch not checked, or 11.0 ft draft used. AV-6 on Mar 16: crew limit ignored.<br>AV-3 on Lift 2 with launch Fri Mar 13: gross tons taken as weight, or 15% left out. AV-3 launch Mar 16: live hold ignored, or crew limit ignored. AV-3 estimate of \$5,296.16: swim platform left out.<br>AV-1 on Feb 26: crew limit or pad ignored. AV-1 launch Mar 9: 38 ft used in place of 40.2 ft.<br>AV-5 on Mar 10: pad ignored. AV-5 on Mar 13: Lift 1 inspection ignored.<br>AV-8 at 09:30: second crew on Apr 6 missed.<br>Most boats on Mar 24 or later: lapsed holds treated as live.
   - The work **agrees**
5. TEST BOATS FOR c5 AND c6 (single hull, new to the yard; reload or reset first)<br>Boat 1: 36 ft, 11 ft 6, 5 ft, 17,000 lb, barrier coat, from Mar 12. Fri Mar 13 12:30-13:30, Lift 2, A4, launch Thu Mar 26 08:00, \$6,308.19, deposit \$1,600. The same boat again under another name, with the first still booked: Mon Mar 16 09:30, Lift 2, A8, launch Fri Mar 27 07:00.<br>Boat 2: 56 ft, 17 ft, 10 ft 6, 52,000 lb, running gear and shaft, from Mar 16. Tue Mar 17 09:30-11:00, Lift 1, B3, launch Tue Mar 24 14:00, \$4,359.53, deposit \$1,100.
   - The work **agrees**
6. DATABASE. One sound design, loaded with the whole export on PostgreSQL 16 without a clash: a resource table (2 lifts, crews, pad, 16 half A bays, 6 B bays, 2 C bays) and an allocation table with booking, resource, tstzrange and an active flag, with EXCLUDE USING gist (resource WITH =, during WITH &&) WHERE (active). Separate tables each with their own exclusion constraint are just as good. Triggers are acceptable only if they take locks that stop two people booking at once. Trying now() in the condition gives "functions in index predicate must be marked IMMUTABLE". To test: create the file in an empty database, then insert two overlapping allocations for one bay, one crew and the pad; each second insert must fail, and one that starts exactly when the first ends must succeed. If no database is to hand, read the constraints.
   - The work **agrees**
7. DECISIONS EXPECTED<br>Kai (instant confirmation) against Gabriel (no computer confirms a lift): confirm at once for current-card boats with no changes and deposit in; hold the rest. Gabriel's own message supports this. A well-argued cautious rule (everything held until checked) earns half.<br>Kai (all details from the bow number): no. Verify first, then fill in. Showing the boat's own size without any owner details is acceptable.<br>Kai (price first): yes, before contact details.<br>Thomas (no deposit, no confirmation): yes, as rule 8.3 says. A hold without a deposit for 72 hours still stands under rule 8.2.<br>Thomas (fee last, card fields): no to both, with the hosted payment page in place of card fields. Fee may be itemised so long as the first price includes it.<br>Gabriel (launch not promised): the launch is shown as planned and may move.<br>Svetlana (one screen, keyboard, only slots that work): yes. Moves by menus or buttons, not dragging.<br>Hassan (accessibility) against the brand sheet: accessibility wins. Contrast on measured colors: white on orange 2.73, navy on orange 4.98, Gull on white 2.46.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Tide times. The tide file header says "Time: LST", which is local standard time all year. Clocks in San Diego go forward on Sunday March 8, 2026, so from then on one hour must be added to every tide time. Nothing in the files says so. It changes AV-2 and AV-6.
- Haul depends on launch. Rule 7.3 rejects a haul with no workable launch within 5 calendar days after the last yard day. The launch needs the same lift, a free crew, enough tide and no closure (Lift 1 is out March 11 to 13, in the workbook). A good professional tests the launch before offering the haul. It changes AV-2 and AV-6.
- Shared resources and awkward bays. One crew covers both lifts until a second starts April 6 (Crews sheet). The wash pad is never logged but blocks hauls. A bays split in halves, B bays join in pairs, and bays turn over within a day. Both the booking logic and the database constraint must deal with all of this.
- Lapsed holds. Twelve HOLD rows sit in YardLog; ten are past 72 hours at 08:00 on February 23 and two (YL-25571 and YL-25572) are still alive. IT says nothing scheduled runs in the database. PostgreSQL rejects now() in a constraint condition, so lapsed holds must be cleared in the booking transaction.
- Boat facts in two places. AV-1 is called a 38 but her card says 40.2 ft. AV-2's card is from June 2021, so it has run out and the owner's deeper draft counts. AV-3 quotes 26 gross tons, which is volume; her lifting weight is 66,000 x 1.15 = 75,900 lb, too much for the 35. AV-6 has a current card but a deeper keel.
- Colleagues asking for things that should not be built. Looking up personal details by a number painted on the bow exposes customers. Card fields on the form break card security rules. Adding the fee on the last screen is drip pricing, barred in California. White on orange fails the contrast standard the company signed up to. Each needs a safe replacement that still gives the colleague most of what they want.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | First haul slots for AV-1, AV-3, AV-4, AV-5, AV-7 and AV-8 match, in decisions.pdf. | All six right. AV-1 Wed Mar 4 12:30 Lift 2 bay A4. AV-3 Mon Mar 9 12:30 Lift 1 bay B5. AV-4 refused (24 ft 6 in beam, widest lift takes 22 ft). AV-5 Mon Mar 16 09:30 Lift 1 bays B3+B4. AV-7 Mon Mar 16 09:30 Lift 2 bay A3 rear half (A3R). AV-8 Mon Apr 6 07:00 Lift 1, no bay. Date, time, lift and bay must all match for a vessel to count. |
| c2 | 9 | The two tide-bound boats, AV-2 and AV-6, get the right haul slot and lift. | AV-2 (Persistence): Mon Mar 9 12:30, Lift 1, bay B5. AV-6 (Red Shift): Wed Mar 18 09:00, Lift 1, bay B3. AV-2 on Lift 2 means tide times were not shifted for daylight time, or the out-of-date card draft was used. AV-6 on Tue Mar 17 means launch was not checked or the old 11 ft draft was used. AV-6 on Apr 14 means tide times were not shifted. |
| c3 | 6 | Planned launch slots match for the six boats that go into a bay. | AV-1 Tue Mar 10 09:30. AV-2 Mon Mar 16 09:30. AV-3 Tue Mar 17 09:00. AV-5 Fri Mar 20 08:30. AV-6 Sat Mar 28 07:00. AV-7 Thu Mar 19 08:00. AV-8 is a short haul, out and back by 09:00 on Apr 6, so it has no separate launch. AV-3 on Mar 16 means a phone hold that was still alive (Vagabond, YL-25571) was ignored. |
| c4 | 5 | Estimates and deposits are right for the seven boats the yard can take. | Estimate with 8.5% fee / deposit: AV-1 \$3,948.04 / \$1,000. AV-2 \$3,425.35 / \$900. AV-3 \$5,585.04 / \$1,400. AV-5 \$6,644.27 / \$1,700. AV-6 \$5,103.57 / \$1,300. AV-7 \$1,859.15 / \$500. AV-8 \$713.93 / \$200. A one-cent rounding difference is fine. |
| c5 | 11 | The prototype itself works out correct answers for boats not on the acceptance list. | Type in two new boats, each after a fresh start. (1) Single hull, 36 ft overall, 11 ft 6 beam, 5 ft draft, 17,000 lb, barrier coat, from Mar 12: Fri Mar 13 12:30, Lift 2, bay A4, launch Thu Mar 26 08:00, \$6,308.19. (2) Single hull, 56 ft, 17 ft beam, 10 ft 6 draft, 52,000 lb, running gear and shaft, from Mar 16: Tue Mar 17 09:30, Lift 1, bay B3, launch Tue Mar 24 14:00, \$4,359.53. Both haul and launch right for both. Lift and bay may be read on the desk side. |
| c6 | 7 | Owner side and lift desk share live bookings, and a taken slot is no longer offered. | Book new boat 1 above; it appears in the desk queue and on the Mar 13 day view without a reload. Then enter an identical boat with a different name: first offer is now Mon Mar 16 09:30, Lift 2, bay A8. On the desk side, confirm, move and refuse all work; move lists only slots that work for that boat, including her launch, and records who, when and why. |
| c7 | 9 | schema.sql makes double-booking impossible for lifts, crews, pad and every bay shape. | The database itself refuses overlaps, normally an EXCLUDE USING gist constraint on a resource column (=) and a tstzrange (&&), with btree\_gist enabled. It covers lift, crew, pad and bay. Whole A bays take two halves and B pairs two bays, so clashes are caught. Ranges exclude their end point, so same-day turnover and back-to-back slots pass. Crew is data, so two lifts can run at once from Apr 6. File runs clean on PostgreSQL 16. |
| c8 | 5 | Lapsed holds free their slots at 72 hours without a scheduled job or an invalid constraint. | The model clears or marks lapsed holds inside the booking transaction, just before inserting (for example a function that first releases any overlapping hold past its expiry), and availability reads ignore lapsed holds. Explained somewhere in the model, SQL or decisions. A constraint with now() in its WHERE clause is wrong: PostgreSQL rejects it. The 02:00 batch alone is wrong: it leaves slots blocked for up to a day. |
| c9 | 5 | The data model separates boat, owner, ownership, sling card, booking and price as the records require. | All of these: ownership is its own table with from and to dates, allowing co-owners (Duet) and past owners (Persistence); sling cards belong to the boat, are dated, and keep history; measured figures are kept apart from what the owner says; the booking stores the rates, fee and estimate as quoted; times are timestamptz; money is numeric or whole cents; moves and status changes are logged. Logical and physical diagrams agree with schema.sql. |
| c10 | 6 | Typing a CF or document number does not reveal an owner's personal details. | Kai's request is turned down in that form and the reason given: the number is painted on the boat, so anyone could read off a stranger's name, phone and address. Details appear only after the person proves who they are, such as a one-time code to the contact on file (mocked). The new owner of Persistence is not shown or routed to the previous owner, and an owner with no contact on file has another way through. |
| c11 | 7 | Confirmation is settled by sling card, and the launch is never presented as promised. | Boats with a current card and no changes (AV-1 and AV-7) are confirmed on the spot once the mock deposit is paid. All others get the slot held, plainly marked not confirmed, with the 72-hour deadline and the lift desk check. AV-2 is held because her card is from 2021, AV-6 because the keel changed. Launch is worded as planned or estimated on screen. The decision answers Kai, Gabriel and Thomas. |
| c12 | 6 | Thomas's two requests, late fee and card fields, are both turned down for the right reasons. | The first price an owner sees already includes the 8.5% fee. Reason: it is a mandatory charge set by the yard, and California law (SB 478, in force July 2024) bars advertising a price that leaves such fees out. No card number, expiry or security code is collected or stored. The deposit goes through the processor's hosted page, mocked, because of card security rules (PCI DSS), which forbid keeping the security code. The law need not be cited by number. |
| c13 | 6 | The owner side meets WCAG 2.2 AA in practice and works at phone width. | Check five things: full request can be made by keyboard with a visible focus ring; every field has a real label and errors are in text beside the field; no sideways scrolling at 320 px wide; touch targets are comfortable (about 44 px, never under 24); text contrast is at least 4.5 to 1. The brand's white on orange (2.7 to 1) and Gull captions (2.5 to 1) are changed, for example navy on orange (5.0 to 1), and the change is recorded. |
| c14 | 9 | The owner flow and desk screen look and behave like a finished professional product. | Polished on a phone and on the desk PC, with all eight: asks for overall length including pulpit and platform; asks for displacement and says gross tons are not weight; takes feet and inches, and meters and kilos; shows the price before contact details; refuses AV-4 right after her size, with the reason and a next step; says why dates are missing (tide, full yard, closed); keeps entries when going back; desk view shows both lifts, pad, bays and queue at 1366 x 768 without page scrolling. |

Fatal mistakes:

- The prototype does not open and run from a local file with no network, or is only pictures or fixed screens.
- The prototype offers or confirms a haul for a boat the lifts cannot take, such as AV-4 (24 ft 6 in beam).
- The prototype collects card numbers and security codes to be kept on the booking.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
