# Bring the rail car record up to date

[All jobs](../../../README.md) › [Transport](../../README.md) › [Railroad Brake, Signal, and Switch Operators and Locomotive Firers](../README.md) › demanding assignment for O\*NET task 23798

> **O\*NET task:** Record numbers of cars available, numbers of cars sent to repair stations, and types of service needed.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out where every rail car stands, which are fit to load, what repairs the others need, and how to cover the week's orders. |
|:---|:---|
| Employer (invented) | Bogue Phalia Cooperative Oil Mill, Shaw, MS |
| To hand over | Excel workbook and one-page Word note |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; DeepSeek V4.1 Flash: 10 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Yard & Shipping chat, Saturday, March 28, 2026**
>
> **Deborah Luna** 7:42 PM  
> Hey Scott, you around? Need your help with the car record before Monday
>
> **Deborah Luna** 7:43 PM  
> Carolyn wants to know where we really stand on cars. How many are good to load, how many are at a repair place or need to go to one, and what each one needs. By kind of car. I've been telling her "plenty" and she's about done with plenty lol
>
> **Deborah Luna** 7:45 PM  
> So the last track check was Thursday 0600 and nobody has walked the whole yard since. Switch log has every move after that. Can you bring it forward to Monday 0600? Every car, what track, what spot. Our cars that are off the property too please
>
> **Deborah Luna** 7:46 PM  
> Henry's sheets are in there, and the notes from Greenwood and Yazoo City
>
> **Deborah Luna** 7:50 PM  
> Oh and Emma's orders for the week. Which cars go on which order, which day. Henry figures he can knock out most of the bad order hoppers on 9 by Wednesday so I told Emma we should be fine. Tell me if I'm wrong
>
> **Emma Palmer** 7:53 PM  
> please don't be wrong 😬 if somebody's getting shorted I need to know who and what to tell them
>
> **Deborah Luna** 7:58 PM  
> Last thing (I think). Jeffrey needs a switch list for first thing Monday. The dairy cars spotted on 6, Henry and the wash rack fed by 0800, and whatever's going out set on 2 before the local at 1030. He'll work it right off the paper so car numbers and the order please
>
> **Deborah Luna** 8:01 PM  
> So that's:
> - one Excel workbook: the car record, the counts, the repair list with what service and where it's going, the week's loading, the switch list
> - a one page Word note to Carolyn that I can forward as is. She's not a railroad person. She'll want the numbers, what ships and what doesn't, and anything she needs to decide
>
> **Deborah Luna** 8:02 PM  
> Need it Sunday night. Everything's in the folder. Thank you thank you, I owe you a plate from the fish fry

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Greenwood\_shop\_status.eml](inputs/Greenwood_shop_status.eml) · email, 1 KB
- [LSRY\_interchange\_Mar26-27.csv](inputs/LSRY_interchange_Mar26-27.csv) · CSV table, 3 KB
- [Yazoo\_tank\_status.eml](inputs/Yazoo_tank_status.eml) · email, 1 KB
- [car\_trace\_Fri\_2026-03-27\_2200.csv](inputs/car_trace_Fri_2026-03-27_2200.csv) · CSV table, 3 KB
- [carman\_sheets\_Henry.pdf](inputs/carman_sheets_Henry.pdf) · PDF, 5 KB
- [fleet\_register.xlsx](inputs/fleet_register.xlsx) · Excel workbook, 14 KB
- [loading\_orders\_wk\_Mar30.xlsx](inputs/loading_orders_wk_Mar30.xlsx) · Excel workbook, 6 KB
- [repair\_stations.docx](inputs/repair_stations.docx) · Word document, 37 KB
- [switch\_log\_Mar26-28.pdf](inputs/switch_log_Mar26-28.pdf) · PDF, 11 KB
- [track\_check\_Thu\_2026-03-26.xlsx](inputs/track_check_Thu_2026-03-26.xlsx) · Excel workbook, 9 KB
- [yard\_car\_record\_rules.docx](inputs/yard_car_record_rules.docx) · Word document, 37 KB
- [yard\_map.png](inputs/yard_map.png) · picture, 72 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Carolyn\_2026-03-29.docx](output/Note_to_Carolyn_2026-03-29.docx) · Word document, 38 KB
- [Shaw\_Car\_Record\_2026-03-30.xlsx](output/Shaw_Car_Record_2026-03-30.xlsx) · Excel workbook, 46 KB

Note\_to\_Carolyn\_2026-03-29.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Carolyn_2026-03-29.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Deborah, the workbook and the note to Carolyn are done. The plan fills every order this week, but there are no spare cars.
>
> **Cars Monday 0600**
>
> | | Jumbo | 4750 | Tank | Total |
> |---|---|---|---|---|
> | Good to load | 13 | 8 | 4 | **25** |
> | At a repair place or need to go (1 is loaded) | 18 | 7 | 7 | **32** |
> | Need a wash or cleaning | 2 | 1 | 1 | 4 |
> | Loaded, OK | 8 | 0 | 3 | 11 |
> | Too old to run | 0 | 8 | 2 | 10 |
> | Off the property | 20 | 5 | 12 | 37 |
>
> That's all 119 of ours. The yard also has 12 railroad empties.
>
> **You asked if you were wrong: on Henry, yes.**
> - He gets three hoppers back in time to load Wednesday and five by the end of the week, out of 20 needing work.
> - He can't do air tests. His test device ran out March 13, and the new one is promised April 8.
> - HPCX 582163 came off 9 Friday without the air test it needs, so it isn't good to go yet.
>
> **Emma:** Call Strong River before noon Monday. Six cars load Tuesday and the last two load Thursday. Nobody else gets shorted. Gulf Meal on Wednesday takes the last jumbo we have, at \$2,850 for each car missed.
>
> **Before Monday's work starts**
> - **Meal spout:** Make sure it's running. The log has the crush down Saturday and nothing after.
> - **BPOX 5118:** Don't look for it on Monday's local. Eric found a cracked side frame.
> - **BPOX 2611:** It's on the oil rack with its tank qualification out of date. Don't load it.
> - **BPOX 5117:** It last hauled bovine meat and bone meal. Wash it Monday and keep it off dairy and cattle feed.
> - **Loads on 11:** I have all 12 going out Monday, but nothing says whose they are, so check the billing. BPOX 5106 has to stop at Greenwood for wheels, so tell that customer.
> - **Cards:** Henry needs to card 13 cars, both sides, before the local.
>
> **Jeffrey's list:** It's 30 set-outs before 1030, which is tight. Anything that misses goes Tuesday. Track 2 won't hold everything, so 8 railroad empties wait until Tuesday.
>
> **Carolyn has two decisions:** about 3 hours of overtime for Henry, which buys one spare for Gulf Meal, and what to do with ten cars over 50 years old. Her note also says the bill for the wheels we flat-spotted Saturday on leased car HPCX 582167 will likely be ours. Check the lease before you forward it.
>
> This is all from paper, so have somebody walk the yard at 0600. I used the usual federal and AAR repair limits but couldn't look them up here. Henry should check them against his Field Manual before he hangs cards. The Notes tab has each call.
>
> Files are in output/:
> - Shaw_Car_Record_2026-03-30.xlsx
> - Note_to_Carolyn_2026-03-29.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | 14 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. The car positions, repair calls, loading plan and switch list hold up. But the note to the boss implies ten cars ship this week that cannot, and seven seals are recorded as fact without evidence.
  - Tell Carolyn, and the wording for three customers, that the ten cars loaded Thursday cannot leave until Monday April 6, because no train runs on Good Friday. (8 minutes)
  - Change seven loaded cars from "Loaded and sealed" to seal not confirmed, and add a seal check to Monday's switch list before the train comes. (6 minutes)
- **14 minutes** (counts). The counts, car locations, repair list, loading plan and switch list hold up and can be worked from. But the note implies ten cars leave this week when they cannot, and seven seals are stated as fact without evidence.
  - Say in the note to Carolyn and the customer messages that ten cars loaded Thursday leave Monday April 6, because no train runs on Good Friday. (8 minutes)
  - Change seven loaded cars from "Loaded and sealed" to seal not confirmed, and add a seal check to Monday's switch list before the 10:30 train. (6 minutes)
- **17 minutes**. The car counts, repair list, loading plan and switch list are sound and usable. But the note tells the boss ten cars ship this week when they leave next Monday, and seven cars are called sealed without proof.
  - Say in the note to Carolyn and in three customer messages that the ten cars loaded Thursday do not leave until Monday, April 6, because of Good Friday. (10 minutes)
  - Change "Loaded and sealed" to "seal not confirmed" on the seven loaded cars nobody recorded sealing, and add a seal check before Monday's 10:30 train. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The note lists all 39 cars under "What ships this week". Ten that load Thursday (Llano 5, Chickasaw 3, Strong River 2) cannot leave until Monday April 6, because no train runs on Good Friday. Neither the note nor the customer messages say so. *(missing)*
2. Seven loaded cars due out Monday are recorded as "Loaded and sealed". The crew log says only that they were loaded. The seals should be shown as unconfirmed and checked before the train comes. *(fact or figure)*

Slips that would do no harm:

1. Three tank cars at the Yazoo City shop are overdue for an air brake test under the workbook's own 12-month rule. The test is missing from their service codes and appears only as a remark to ask the shop. *(missing)*
2. Three cars arriving on Monday's 10:30 train are marked "Not here yet" in the column showing where cars sit after Monday's work. They should show Track 1, the arrivals track. *(fact or figure)*

The verdict: The car locations, counts, repair calls, loading plan and switch list all hold up against the records. The main faults are not telling Carolyn or customers that ten cars leave only after Easter weekend, and recording seven loads as sealed without evidence.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Tracks every car correctly through three days of switching, then turns that into a switch list the foreman can work straight off the paper. | It traces every car to its exact spot and turns that into a switch list the crew can work straight from the paper. | It places all 119 cars, catches hidden traps like the expired air test device, and gives Jeffrey a switch list he can work from directly. |
| What holds it back | The note and customer messages never say that the ten cars loaded Thursday cannot leave until Monday, April 6. | The note to Carolyn lists ten Thursday cars as shipping this week, though no train can take them until Monday April 6. | The note to Carolyn never says ten cars loaded Thursday cannot leave until Monday April 6, because no train runs Good Friday. |
| Why this grade | Car positions, counts, repair routing and order assignments hold up, and it catches the out-of-date test device and over-age cars. The Good Friday delay is in the day plan but missing from the note, which one added line fixes. | Car positions, repair calls and the Monday switching plan hold up, and it catches traps many would miss, such as the expired test device. The late departures and unconfirmed seals need a quick fix, not a redo. | Car positions, repair calls, loading plan and switch list hold together and catch things most would miss. The Good Friday delay and the unconfirmed seals need a quick fix, but the workbook's day plan already shows the April 6 departure. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Car positions, counts, repairs, loading plan and switch list hang together, and the note can be forwarded. The two slips are small wording matters: nearby text gives the right facts, and nobody would act differently.
- **Nothing** (counts). The car positions, counts, repairs, loading plan and switch list hang together and match the source papers. The two confirmed slips are small wording points, corrected by text right beside or below them, and change nobody's actions.
- **Nothing**. Every car's track and spot matched when I replayed the yard moves. The counts, repairs, loading plan and switch list hold together. The two confirmed slips are explained elsewhere on the same sheet and change nobody's actions.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The loading sheet says overtime for Henry is the only way to get a spare car for Gulf Meal. Further down, the same sheet says any unsold load already on Track 11 would also be a spare. Overtime is only the surest way. *(reasoning or advice)*
2. Three cars arriving on Monday's train (HPCX 582109, BPOX 5135, RVGX 26384) are marked "Not here yet" in a column meant to show where cars sit after Monday's work. They should show Track 1; the next column does give their Monday arrival. *(fact or figure)*

The verdict: This is dependable work: the car locations, counts, repair calls and loading plan hold up, and the switch list works move by move. The only faults are two small inconsistencies on the loading sheet, and neither would send anyone wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | better |
| What it does best | It places every car correctly and catches hidden traps: the expired test device, over-age cars, the cracked side frame and the meat-meal car. | It catches the hidden traps, such as the expired test device and the car released without an air test, and still fills every order. | It places every car correctly, catches hidden traps like the expired air test device, and turns them into a loading plan that fills every order. |
| What holds it back | The switch list is long and tight before 1030, and the workbook is dense with small labelling slips. | The Monday switch list is very tight for one crew before the 1030 train, and a few loading-sheet notes are slightly inconsistent. | Monday's switch list packs about 30 set-outs in before 1030, and the workbook is dense, with a few small labelling slips. |
| Why this grade | All pieces asked for are there and the car positions, repair calls and loading plan hold up. It corrects Deborah's hope about Henry, says who to call and when, and has only harmless wording slips. | Every car is placed and counted, repairs are routed correctly, and all orders are covered with clear warnings. The crew list and Carolyn's note are ready to use. Only harmless slips were found; most professionals would miss something. | Every car is accounted for, unsafe or untested cars are held back, all orders are covered, and the switch list and manager's note can be used as they are. Only harmless wording slips were found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed every switch log move from the Thursday 0600 check in code: all 85 cars match the Car Record by track, spot and order.
- Matched the Car Record to the fleet register: all 119 cars are there, and kind, last contents and air test date agree for each.
- Worked out each car's status from Henry's readings, air test dates, tank qualification, age and last contents: 25 good, 1 L/B, 19 B, 12 R, 4 W, 10 S, 37 T, the same as submitted.
- Checked the limits used (coupler height, flats, flange, piston travel, bearing cap screw, air test interval, 92-day test device, 50-year age, bovine meal) against what I know of the federal and AAR rules: no errors found.
- Ran switch list Jobs 1 to 11 in code: every cut matches its listed cars, no track is overfilled, and the 28-car Track 2 line-up and the other 1030 track line-ups come out as printed.
- Counted the set-outs before 1030: 30, as the message says. Cars to card: 13, as stated.
- Rebuilt jumbo supply against orders by day: left over 7, 7, 0, 0, the same as submitted. The 4750s and tanks also cover their orders.
- Checked Henry's hours: 19 needed for four hoppers against 16 regular hours Monday and Tuesday, so 3 hours of overtime is right.
- Checked the loading assignments: 39 cars, right kinds, the meat-and-bone-meal car kept off dairy and cattle, and all kosher tanks last held RBD soybean oil.
- Checked the Carolyn note: one page, plain language, and its figures agree with the workbook.
- Looked at the rendered workbook pages: the switch list, counts and loading tables are readable with nothing cut off that matters.

Inspector 2:

- Rebuilt the yard move by move from the Thursday track check, all six switch log sheets and the LSRY list: every track, spot and car order for Monday 0600 matches the Car Record (85 on property, 12 of them foreign)
- Matched all 119 register cars against the Car Record: none missing, none doubled; kind, last contents and air test dates all agree
- Recounted status by kind: 25 good, 32 at or needing repair, 4 wash, 11 loaded OK, 10 over age, 37 off property; workbook, note and message agree
- Checked air test dates (5-year, 8-year new, 12-month repair track), tank qualification and 50-year age for every car: calls are right, including HPCX 582163, 582177, 582145, 471078 and BPOX 2611
- Checked Henry's readings against FRA and AAR limits for flats, flanges, rims, coupler height, bearings and piston travel: calls are right
- Checked the 92-day limit on the air test device: it ran out 3/13/26, as stated
- Reworked Henry's hours, wash rack, spout and Greenwood capacity and arrivals: 20 jumbos for 20 needed through Wednesday, all seven orders fill, and 3 hours of overtime gives one spare
- Ran the switch list job by job: cuts, set-outs, track capacities, lead limit, the 28-car Track 2 lineup and the 1030 track standings all come out as printed
- Traced the formulas in Counts and Week Loading: ranges and totals are correct
- Rendered the workbook and the note: the switch list prints readable and the note is one page

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The two slips change no action: a possible Track 11 spare is already flagged for a billing check, and the three arriving cars are clearly marked as Monday arrivals, so the counts, plan and switch list remain usable.
- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. The workbook and the one-page note answer the request in full: counts by car kind, every car placed at Monday 0600, repair list, week's loading and a working switch list. Only two small statements inside the loading sheet are wrong.
  - Change the line on the week's loading sheet that calls overtime the only way to get a spare car; that same sheet names an unsold Track 11 load as another spare. (5 minutes)
  - In the week's loading sheet, change "Not here yet" to "Track 1" for HPCX 582109, BPOX 5135 and RVGX 26384, which all arrive Monday. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS at 0600 Monday 3/30/2026. On property 85 = 73 company cars + 12 foreign empties. Company cars: available 25 (13 jumbo, 8 4750, 4 tank); loaded 12 including BPOX 5106 as L/B (9 jumbo, 3 tank); wash 4 (2 jumbo, 1 4750, 1 tank); bad order not yet at a station 19 (12 jumbo, 4 4750, 3 tank); on Track 9 3 (2 jumbo, 1 4750); stored or over age 10 (8 4750, 2 tank). Off property: Greenwood 6, Yazoo City 3, in transit 37 (20 jumbo, 5 4750, 12 tank). Fleet 119 = 61 jumbo + 29 4750 + 29 tank. A worker who trusts only crew tags and Henry's word gets about 23 or 24 available jumbos instead of 13. YARD, west to east (A available, L loaded, W wash, B bad order, R at repair station, S stored, X foreign): T1: HPCX 582182 A, HPCX 582147 A, BPOX 5117 W, RVGX 26379 A; T2: LSRY 30137 X, LSRY 30401 X, IGCX 91206 X, LSRY 30218 X, LSRY 30331 X, IGCX 91335 X, LSRY 30373 X, LSRY 30346 X, LSRY 30457 X, LSRY 30425 X, LSRY 30211 X, LSRY 30337 X, RVGX 26327 B, RVGX 26343 B; T3: HPCX 582163 B, HPCX 582114 A, HPCX 582169 A, BPOX 5133 A, HPCX 582167 B, HPCX 582165 B, HPCX 582105 B, BPOX 4731 A, BPOX 4718 S, HPCX 471079 A, HPCX 471035 B; T4: HPCX 471024 A, BPOX 4721 S, BPOX 4729 A, HPCX 471078 B, HPCX 471077 A, BPOX 4714 S, HPCX 471021 A, BPOX 4736 A, HPCX 471076 B, BPOX 5114 A, BPOX 5129 B, BPOX 5101 A, HPCX 582160 A, BPOX 5116 B; T5: RVGX 26338 A, BPOX 2608 W, HPCX 582168 A, HPCX 582137 B, HPCX 582145 B, BPOX 5102 A, BPOX 4722 S, HPCX 471057 A, HPCX 471060 B, HPCX 582193 A, BPOX 5126 B, HPCX 582184 B, HPCX 582177 B; T6: HPCX 582129 A, HPCX 582171 A, HPCX 582154 B; T7: RVGX 26354 A, BPOX 2604 S, RVGX 26341 A, BPOX 2611 B; T8: empty; T9: BPOX 5119 R, HPCX 582166 R, BPOX 4739 R; T10: HPCX 582156 W, HPCX 471053 W; T11: HPCX 582155 L, HPCX 582175 L, BPOX 5148 L, RVGX 26368 L, RVGX 26333 L, RVGX 26334 L, HPCX 582187 L, BPOX 5106 L/B, HPCX 582128 L, HPCX 582148 L, BPOX 5120 L, HPCX 582172 L; T12: BPOX 4703 S, BPOX 4706 S, BPOX 4707 S, BPOX 4711 S, BPOX 2601 S. HOW THE LOG READS: when a cut is pulled from the west end and set out in pieces, the cars farthest from the engine (the east end of the cut) come off first. From the east end it is the reverse. The Friday 0745 entry says 8 loads, but 9 were on Track 11, it says '11 clear', and LSRY's receipt lists 9 loads by number. SERVICE NEEDED ON PROPERTY, 27 cars: BPOX 5117 (T1 spot 3) CLN to Wash rack: Last held bovine meat & bone meal; must be washed and documented before any feed (21 CFR 589.2000); RVGX 26327 (T2 spot 13) TNK to Yazoo Tank & Valve: Bottom outlet valve leaks; RVGX 26343 (T2 spot 14) TNK to Yazoo Tank & Valve: Manway hinge; HPCX 582163 (T3 spot 1) AIR to LSRY Greenwood: Off RIP 3/27 with no single car test; last test 5/16/23, over 12 months; HPCX 582167 (T3 spot 5) WHL to LSRY Greenwood: Adjoining slid flats 2-1/8 and 2-1/8 (49 CFR 215.103). Known hand-brake cause and test 12/4/25, so no SCT triggered; HPCX 582165 (T3 spot 6) SAF+AIR to LSRY Greenwood: Hand brake will not hold; last SCT 8/23/22; HPCX 582105 (T3 spot 7) SAF to RIP: Sill step bent/loose; last SCT 7/15/25 so can be released in-plant; HPCX 471035 (T3 spot 11) WHL+AIR to LSRY Greenwood: Roller bearing cap screw missing (215.115); last SCT 7/30/24; HPCX 471078 (T4 spot 4) AIR to LSRY Greenwood: Last SCT 2/9/21, over 5 yr; HPCX 471076 (T4 spot 9) BOD+AIR to LSRY Greenwood: Hatch cover missing; last SCT 1/23/24; BPOX 5129 (T4 spot 11) WHL+AIR to LSRY Greenwood: Flange 13/16 in., at/below 7/8 limit; last SCT 2/27/24; BPOX 5116 (T4 spot 14) WHL+AIR to LSRY Greenwood: Adjoining slid flats 2-1/8 and 2-1/4, cause unknown, so SCT required although last SCT was 10/21/25; BPOX 2608 (T5 spot 2) CLN to Yazoo Tank & Valve: Last held tallow; interior wash before kosher/food oil; HPCX 582137 (T5 spot 4) SAF to RIP: Hand brake chain broken; last SCT 11/12/25, can be released in-plant; HPCX 582145 (T5 spot 5) AIR to LSRY Greenwood: Last SCT 1/19/21, over 5 yr; HPCX 471060 (T5 spot 9) DRF to LSRY Greenwood: Coupler 34-3/4 in., above 34-1/2 maximum; last SCT 10/7/25; BPOX 5126 (T5 spot 11) DRF+AIR to LSRY Greenwood: Coupler 31-1/4 in., below 31-1/2 minimum; last SCT 10/3/23; HPCX 582184 (T5 spot 12) SAF+AIR to LSRY Greenwood: Cut lever broken; last SCT 6/18/24; HPCX 582177 (T5 spot 13) AIR to LSRY Greenwood: Built 9/2017, never tested since new; 8-yr limit passed 9/2025; HPCX 582154 (T6 spot 3) BRK+AIR to LSRY Greenwood: Piston travel 10-1/2 in., over 9 in. maximum; last SCT 11/6/24; BPOX 2611 (T7 spot 4) TNK to Yazoo Tank & Valve: Tank qualification due 2025, overdue; BPOX 5119 (T9 spot 1) SAF to RIP: Cut lever broken; last SCT 8/5/25, can be released in-plant; HPCX 582166 (T9 spot 2) BOD to RIP: Outlet gate bent; last SCT 6/24/25, can be released in-plant; BPOX 4739 (T9 spot 3) BOD to RIP: Hatch cover, part due Wed 4/1; SCT 12/16/25 ok; HPCX 582156 (T10 spot 1) CLN to Wash rack: Last held urea; HPCX 471053 (T10 spot 2) CLN to Wash rack: Last held potash; BPOX 5106 (T11 spot 8) WHL+AIR to LSRY Greenwood: LOADED. Flange height 1-1/2 in. is condemning; last SCT 3/14/23. Must not go out on its waybill. Totals by service (cars can count twice): AIR 13, WHL 5, SAF 5, CLN 4, TNK 3, BOD 3, DRF 2, BRK 1. The 13 air-test cars: HPCX 582163, HPCX 582165, HPCX 471035, HPCX 471078, HPCX 471076, BPOX 5129, BPOX 5116, HPCX 582145, BPOX 5126, HPCX 582184, HPCX 582177, HPCX 582154, BPOX 5106. By destination: Greenwood 15, Track 9 5 (3 there now, 2 to go), Yazoo City 4, wash rack 3 (2 there now). Greenwood has room for 12 this week, so the sensible cut is the loaded car, the ten jumbos and one 4750; three 4750s wait. Any reasoned order that puts jumbos ahead of 4750s is fine. Also acceptable: Track 9 does a minor repair now and holds the car until the new device comes 4/8, or the air-test-only cars wait for 4/8, provided none counts as available this week. An over-age car may be coded S, B or hold if it is not available and age is the reason. RULES RELIED ON (not in the files): wheels, 49 CFR 215.103: flange 7/8 in. or less, flange height 1-1/2 or more, rim 11/16 or less, one flat over 2-1/2 or two adjoining flats over 2 in. Bearings 215.115: missing cap screw is a defect. Coupler height 31-1/2 to 34-1/2 in. Piston travel on a body-mounted 12 in. stroke cylinder no more than 9 in. Over 50 years from original construction is a restricted car (215.203) and not accepted in interchange. Air test, 232.305: due when a car is on a repair track for any reason and has had none in 12 months (the longer interval for automated tests does not apply, as nothing in the files shows one), when slid flats are found unless known to come from a hand brake left on, every 5 years, and within 8 years of new. Test device, 232.309: tested every 92 days; 12/11/25 plus 92 days is 3/13/26. Meat and bone meal residue: 21 CFR 589.2000. TRACK 9 TIMETABLE: Mon hand brake 582137 (4 h) and sill step 582105 (3 h), start cut lever 5119 (2 h). Tue finish it and start gate 582166 (10 h). Wed finish the gate and fit hatch 4739 if the part arrives. Three jumbos are usable by Wednesday and the gate car Thursday. Greenwood cars leaving Monday are not back before Monday 4/6. JUMBO SUPPLY: 13 now + 2 off Monday's local (HPCX 582109, BPOX 5135) + 2 washed (HPCX 582156, BPOX 5117) + 3 repaired = 20 usable by Wednesday morning. Orders through Wednesday are 6 + 8 + 8 = 22, so 2 short. Poultry can give up 2 at no charge; dairy cannot, and export costs \$2,850 a car. Thursday adds HPCX 582185 and HPCX 582166. ONE VALID PLAN: Mon dairy HPCX 582129, 582171, 582182, 582147, 582114, 582169. Tue poultry BPOX 5133, 5114, 5101, 5102, HPCX 582160, 582168. Tue Drew any 5 of the 8 available 4750s. Tue kosher oil RVGX 26379, 26338, 26354, 26341. Wed export HPCX 582193, 582109, 582156, 582137, 582105, BPOX 5135, 5117, 5119. Thu hulls the other three 4750s plus HPCX 471053 (washed) and BPOX 4739; poultry's last two HPCX 582185 and 582166. Thu kosher oil RVGX 26384, 26323, 26337. Also fine: hulls in 3 4750s plus 2 jumbos, with poultry's two on Monday 4/6. There is no spare jumbo through Wednesday, so one failure means another short car. EXAMPLE SWITCH LIST, engine on the west lead: (1) Pull all 3 off 6, set HPCX 582154 to 2, hold HPCX 582129 and 582171. (2) Couple to 1, take the 2 west cars HPCX 582182 and 582147. (3) Couple to 3, take the 3 west cars HPCX 582163, 582114, 582169; set 582114 and 582169 to 6, 582163 to 2, then the other 4 to 6. Track 6 reads 582129, 582171, 582182, 582147, 582114, 582169. (4) Pull BPOX 5117 off the west end of 1 to 10. (5) Pull 4 off 3 (BPOX 5133, HPCX 582167, 582165, 582105): 582105 to 9, the next two to 2, 5133 back to 3. (6) Pull 4 off 5 (RVGX 26338, BPOX 2608, HPCX 582168, 582137): 582137 to 9, 3 back to 5. (7) Pull 12 loads off 11 to 2, with BPOX 5106 carded and billed to Greenwood. Track 2 then holds 30, its limit; 9 holds 5 and 10 holds 3. Other lists are equally good if they replay correctly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Positions: the track check is four days old and the log moves cars by count and end, not number. Each cut has to be replayed, with the car farthest from the engine set out first. Several defects are logged only by position, so a slip puts the tag on the wrong car. Files: track check, switch log, LSRY interchange list.
- Released but not fit: HPCX 582163 is called done in the log and on Henry's work sheet. The register shows its last air test was 5/16/23. A car on a repair track with no test in 12 months needs one before release, so it stays bad order. The same rule adds an air test to most of the other repairs.
- The test device: repair\_stations.docx gives its last test as 12/11/25, which looks recent. The limit is 92 days, so it cannot be used. Small quick repairs on cars with old tests do not bring cars back this week; only four jumbos can come back through Track 9.
- Raw gauge readings: Henry lists numbers with no verdict, mixing condemnable cars with cars that only look bad. The professional applies the federal limits. One of the bad cars, BPOX 5106, is already loaded and lined up to leave.
- Age and test dates in the register: four hoppers and a tank passed 50 years between November 2025 and February 2026 and look sound. New cars get 8 years to their first air test, so two that look overdue are fine and one is not.
- Slid flats: HPCX 582167 and BPOX 5116 read alike on Henry's sheet. The log shows the first was dragged with its hand brake on, so its recent test stands. The second has no known cause and needs an air test.
- Shortage: the true supply is two jumbos short through Wednesday. Order terms, repair hours, wash slots and arrivals have to be combined to see that poultry should wait for two, and that it must be told by noon Monday.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Car record puts every car on the right track and spot at Monday 0600. | All 85 cars on the property listed, in west-to-east order matching the track list in 'answers'. Track totals: T1 4, T2 14, T3 11, T4 14, T5 13, T6 3, T7 4, T8 0, T9 3, T10 2, T11 12, T12 5. Quick check, west car / east car: T3 HPCX 582163 / HPCX 471035; T4 HPCX 471024 / BPOX 5116; T5 RVGX 26338 / HPCX 582177; T6 HPCX 582129 / HPCX 582154. |
| c2 | 9 | Available counts by kind of car are right. | Jumbo hoppers 13, 4750 hoppers 8, tanks 4, total 25, and the cars behind the counts are the ones marked A in the answers. |
| c3 | 5 | Defects the crew logged only by position are put on the right car numbers. | Bent gate HPCX 582166; cut lever BPOX 5119; second cut lever HPCX 582184; hand brake will not hold HPCX 582165; leaking outlet valve RVGX 26327. |
| c4 | 9 | Henry's gauge readings are sorted correctly into bad order and fit to run. | Bad: BPOX 5129 (flange 13/16), HPCX 582167 and BPOX 5116 (adjoining flats over 2 in.), BPOX 5126 (coupler 31-1/4), HPCX 471060 (coupler 34-3/4), HPCX 471035 (missing bearing cap screw), HPCX 582154 (piston travel 10-1/2). Fit: BPOX 5133 (single 1-1/4 flat), BPOX 5114 (flange height 1-5/16), BPOX 5102 (grease film, no drops), HPCX 582193 (flange 1-1/16), HPCX 471077 (rim 1-1/4), HPCX 471079 (coupler 34). |
| c5 | 10 | Cars needing a single car air test on top of their repair are identified. | Air test shown for the 13 cars in the answers. This must include HPCX 582163, which came off Track 9 on 3/27 marked done but was last tested 5/16/23 and so is not available. It must also include BPOX 5116 (flats of unknown cause), and must not include HPCX 582167 (flats caused by the hand brake, tested 12/4/25). |
| c6 | 5 | Overdue air tests are judged by 5 years for tested cars and 8 years for new cars. | Not available: HPCX 582145 (1/19/21), HPCX 471078 (2/9/21), HPCX 582177 (new 9/2017, past 8 years). Still available: HPCX 582129 (new 10/2019) and HPCX 582147 (new 5/2020). |
| c7 | 5 | Cars over 50 years old in the working tracks are taken out of the available count. | BPOX 4714, 4718, 4721, 4722 (hoppers) and BPOX 2604 (tank) are not available because they are past 50 years from the built date. BPOX 4729, 4731 and 4736 (built 06-76) stay available, with or without a warning that they age out in June. |
| c8 | 8 | Deborah is told Henry's plan fails because his air test device is out of date. | States that the Track 9 device, last tested 12/11/25, is past its 92-day limit (ran out 3/13/26, or a statement to that effect), so Track 9 cannot release cars needing an air test this week. Names the repairs it can release: HPCX 582137, HPCX 582105, BPOX 5119, HPCX 582166 (and BPOX 4739 when the part comes). |
| c9 | 5 | The loaded car with a condemnable wheel is held off its outbound trip. | BPOX 5106 on Track 11, spot 8, flange height 1-1/2 in., is shown L/B, needing wheels and an air test. It is cut out or carded and billed to Greenwood, not sent to the customer. |
| c10 | 5 | Cars whose last cargo rules them out are sent for cleaning. | BPOX 5117 (last held bovine meat and bone meal, returned "swept") needs a documented washout before any feed load. BPOX 2608 (last held tallow) needs interior cleaning at Yazoo City and is kept off both kosher oil orders. |
| c11 | 10 | The week's loading covers the orders with cars that will really be fit on the day. | Dairy 6 Monday; poultry 6 Tuesday; kosher oil 4 Tuesday; Drew 5 Tuesday; export 8 Wednesday; hulls 5 and oil 3 Thursday. Poultry is the order cut: its last 2 cars go Thursday or by Monday 4/6, and the customer is told by noon Monday. No car is used twice or before the morning after it arrives, is washed or is repaired. |
| c12 | 4 | Cars at repair stations and in transit are counted right at Monday 0600. | At repair stations 12: Track 9 has 3, Greenwood 6 (including BPOX 5118, set out Saturday; excluding HPCX 582109, released), Yazoo City 3. In transit 37. Company fleet total 119. |
| c13 | 8 | The Monday switch list can be worked exactly as written. | Each move names track, end, car numbers and order. Every car pulled is really at that end, and nothing exceeds track or lead room (20 cars). Result: six available jumbos on 6 with HPCX 582154 gone; HPCX 582137 and 582105 on 9; BPOX 5117 on 10; loads and shop cars on 2. Replay it against the track list; a seven-step example is in the answers. |
| c14 | 7 | The note lets a non-railroad manager see the position and act on it. | One page, plain words, no unexplained codes. Gives 25 available by kind, 12 at repair stations and the rest still needing work; says poultry waits for 2 cars; says the week has no spare hoppers. Puts real decisions to her, such as the over-age cars or getting a test device sooner. |

Fatal mistakes:

- Monday's switch list or loading plan puts a car with a condemnable defect under the meal spout for the dairy order.
- The note tells Carolyn every order will ship in full on its day, by counting cars that cannot legally be released this week.
- There is no car-by-car record, so the counts cannot be traced to car numbers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
