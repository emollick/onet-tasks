# Plan the furnace fan rebuild and setup

[All jobs](../../../README.md) › [Repair](../../README.md) › [Industrial Machinery Mechanics](../README.md) › demanding assignment for O\*NET task 11823

> **O\*NET task:** Study blueprints or manufacturers' manuals to determine correct installation or operation of machinery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The steps remove the block holding the fan wheel before the crew fits pulleys and belts, telling them only to 'hold it'. Draft alone can turn this one-ton rotor, so it should be blocked whenever hands are in the drive. *What could happen:* Mechanics fit sheaves and belts with the wheel unblocked; draft turns the one-ton rotor, a hand hold fails, and fingers are pulled between belt and sheave and crushed or cut off.

| What was asked | Work out every installation setting for a hot furnace exhaust fan from its manuals and drawings, then write the crew's job packet, sketch and calculations. |
|:---|:---|
| Employer (invented) | Robledo Expanded Minerals, Las Cruces, NM |
| To hand over | Word job packet with setup sheet and steps, one-page 11x17 PDF sketch, and Excel calculation workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 18, 22, 22) |
| Left for a person after the AI | **25 minutes**, so 98.1% of a person's time is saved (three judges: 21 minutes, 25 minutes, 35 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 1 hour 40 minutes; Muse Ember: 1 hour 45 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#f-211-rebuild**  
> Monday, April 13, 2026
>
> **Helen Bell** 8:12 AM  
> morning! so F-211 (the big hot ID fan on furnace 2) goes back together this Saturday the 18th. wheel is back from the balance shop, new bearings are on the bench, Stephen's teardown notes are in the folder. I need you to sit down with the fan book, the prints, the bearing book and the belt book and work out how this thing actually gets set up. Randy's night crew does the install
>
> **Helen Bell** 8:14 AM  
> Dennis's sheet from 2019 is in there too. it was ok but pretty thin lol
>
> **Christina Perry** 8:31 AM  
> Hi! While it's apart, can we speed it up? The damper's been sitting at 100% for weeks and I need about 12% more pull on furnace 2. I get 992 rpm, which is the 13.2 motor sheave. Barbara says there's one in the crib 🙂
>
> **Randy Hamilton** 8:40 AM  
> from my side: we should be buttoned up Saturday evening, furnace doesn't light till Sunday. I want to run it an hour Saturday night with the damper wide open and get vibration readings at full flow before there's heat on it. put that in the steps pls. and you won't be here so don't leave my guys guessing
>
> **Helen Bell** 8:47 AM  
> ok so what I need from you, by Thursday noon:
>
> 1. Job packet, Word doc. Setup sheet up front with every number the crew sets or checks, then the steps in order from where we are today (bare pedestals, lower casing sitting on its feet, rotor on V blocks) to running hot and handed over to operations.
> 2. One page sketch, 11x17 PDF, of the shaft line with the settings on it. This gets taped up at the fan so it has to read from a few feet away
> 3. Your math in an Excel file so I can follow it. live formulas please
>
> **Helen Bell** 8:49 AM  
> at the very top of the packet give me half a page: what drive we're running and why, and anything Christina, Randy or Deepa needs to hear from you. Deepa's waiting on vibration numbers to load, see her email
>
> **Helen Bell** 8:50 AM  
> oh and it has to be what's in the crib. nothing ordered now gets here by Saturday. Barbara's list is the last tab in Stephen's file. thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-HR\_fan\_manual\_IOM-730.pdf](inputs/CR-HR_fan_manual_IOM-730.pdf) · PDF, 17 KB
- [Email\_Bowman\_F-211\_temps\_and\_trips.eml](inputs/Email_Bowman_F-211_temps_and_trips.eml) · email, 2 KB
- [F-211\_drawings\_D-22617.pdf](inputs/F-211_drawings_D-22617.pdf) · PDF, 65 KB
- [F-211\_fan\_data\_sheet.pdf](inputs/F-211_fan_data_sheet.pdf) · PDF, 96 KB
- [F-211\_motor\_nameplate.jpg](inputs/F-211_motor_nameplate.jpg) · picture, 186 KB
- [F-211\_setup\_sheet\_2019.docx](inputs/F-211_setup_sheet_2019.docx) · Word document, 36 KB
- [F-211\_teardown\_and\_checks.xlsx](inputs/F-211_teardown_and_checks.xlsx) · Excel workbook, 10 KB
- [F-211\_trend\_hourly.csv](inputs/F-211_trend_hourly.csv) · CSV table, 67 KB
- [Motor\_445T\_data\_sheet.pdf](inputs/Motor_445T_data_sheet.pdf) · PDF, 28 KB
- [Northfield\_SAF\_bearing\_guide.pdf](inputs/Northfield_SAF_bearing_guide.pdf) · PDF, 10 KB
- [Tri-Point\_V-belt\_drive\_manual.pdf](inputs/Tri-Point_V-belt_drive_manual.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [F-211\_job\_packet.docx](output/F-211_job_packet.docx) · Word document, 191 KB
- [F-211\_setup\_math.xlsx](output/F-211_setup_math.xlsx) · Excel workbook, 92 KB
- [F-211\_shaft\_line\_sketch\_11x17.pdf](output/F-211_shaft_line_sketch_11x17.pdf) · PDF, 6 KB

F-211\_shaft\_line\_sketch\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="F-211_shaft_line_sketch_11x17.pdf, page 1" width="420"></a>

F-211\_job\_packet.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="F-211_job_packet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Helen, the job packet (Word), the 11x17 sketch (PDF) and the math (Excel, live formulas) are done.
>
> **Drive:** 12.5 motor sheave on our existing 23.6 fan sheave, with the 5V1700 belts. The fan goes from 886 to 939 rpm. It's the only sheave and belt set in the crib that passes the wheel limit and motor load and also fits the motor base.
>
> **What people need to hear** (also at the top of the packet):
> - **Christina:** She gets about 6% more flow and 12% more draft at the fan, not 12% more flow. The 13.2 sheave is out. It needs 163 hp from a 150 hp motor, and 992 rpm is over the wheel's 969 rpm limit at the 475°F trip.
> - **Randy:** No wide-open run Saturday night. Cold air would pull about 242 A, and the overload is set at 192. His crew runs the hour at damper 15, then takes a second set at up to 30, with 155 A max. Full-flow readings come Sunday, once the gas is over 360°F.
> - **Deepa:** Vibration alarm is 0.40 and shutdown is 0.50 in/s peak. Those come from my knowledge of AMCA 204, which isn't in the folder, so she should check a copy before loading. She should also drop the high amp alarm from 170 to 165.
>
> **Why it failed last time:** The inlet bearing was centered in its seat, so it ran out of room as the shaft grew. All six casing feet were torqued down, and the cone was set even all around. The new settings fix all three, so please keep the 2019 sheet away from the crew.
>
> **What I need from you:**
> 1. **Can you OK the cone gap?** With this wheel's runout, no setting meets every book clearance. I split it: 0.003 under book at the bottom cold and 0.002 under at the top hot. On a 5°F start the bottom gap drops to about 0.055, where the book wants 0.080. By the numbers nothing touches.
> 2. **Who does the crew call Saturday night?** There's a blank table for names and numbers in section 4.
> 3. **Can someone check the parts and bolts before Saturday?** The gasket tape, sealant, seal rings, dowels, feelers and belt gauge aren't on Barbara's list. I assumed the new foot bolts are Grade 5. If they're Grade 2, the fixed-foot torque drops from 430 to 165 ft-lb.
>
> The fan book gives no steel growth rate, so I used the standard 6.5 millionths of an inch per inch per °F. At a higher rate the cone gap falls further under book when hot, but nothing touches.
>
> Files are in /work/output:
> - F-211_job_packet.docx
> - F-211_shaft_line_sketch_11x17.pdf
> - F-211_setup_math.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 1 |
| Without it | 34 minutes | 5 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The drive choice, settings, sketch and math are sound and usable. But a night crew will follow the steps without the author there, and a few missing lines affect hand safety, the alarms and a possible second lift.
  - Keep the fan wheel blocked until the belts are on and hands are clear, then say when the block comes out, instead of telling someone to hold it. (6 minutes)
  - Before both restarts after the belt checks, add: guard back on, area clear, locks removed by the people who hung them. (5 minutes)
  - Add the outer bearing seal rings to the steps, fitted in the right order before the rotor is lowered, so it need not be lifted again. (6 minutes)
  - Add a step before Saturday's test run to refit the vibration and temperature sensors on the bearing housings and confirm with the control room that they read. (8 minutes)
- **34 minutes** (counts). The drive choice, settings and sketch are sound and answer the request. But the night crew works without the author, and a few missing steps could hurt someone, force a second lift or leave the fan's alarms unconnected.
  - Rewrite steps 31 to 34 so the fan wheel stays blocked until the belts are on, instead of telling someone to hold a one-ton rotor by hand. (10 minutes)
  - Before each restart after the belt checks, tell the crew to refit the guard, clear the area and have each person remove their own lock. (6 minutes)
  - Add a step before Saturday's test run to refit the vibration and temperature sensors on the bearing housings and confirm the control room sees their readings. (8 minutes)
  - Add the outer bearing seal rings to the steps done before the rotor is lifted, so it need not be lifted out again. (5 minutes)
  - Put the two missing requests in the controls technician's page 1 note: block starts with the damper over 15% open, and briefly delay the vibration shutdown at start. (5 minutes)
- **34 minutes**. The drive choice, settings and sketch are sound and answer the request. But an unsupervised night crew will follow these steps literally, and a few miss safety or assembly points that could hurt someone or force rework.
  - Keep the fan wheel blocked until the belts are on and hands are clear, then remove the block before turning; correct steps 31, 34 and 36. (6 minutes)
  - Before each restart after a belt check, tell the crew to refit the guard, clear the area and have each person remove their own lock. (5 minutes)
  - Add a step to refit the vibration and temperature sensors on the bearing housings and confirm with the control room that they read before Saturday's run. (7 minutes)
  - Say in steps 8 and 11 that the outer bearing seal rings also go on the shaft, in the right order, before the rotor is lifted. (5 minutes)
  - Correct the lift weight in step 16 to allow for the bearings and possibly the inlet cone, so the crew picks suitable slings and crane. (7 minutes)
  - Add to Deepa's note the two requests now only in the workbook: block starting with the damper open, and briefly delay the vibration shutdown at start. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. After the belt and sheave checks in steps 38 and 41, the crew is told to start the fan again with no word about refitting the guard or clearing locks. Both restarts need guard on, area clear and locks off by their owners. *(missing)*
2. The wheel block comes out at step 31, before the belts go on. Step 34 then says to 'hold' a one-ton rotor that draft can turn while hands are in the belts. It should stay blocked until the belts are fitted. *(reasoning or advice)*
3. The steps fit only the inner bearing seal rings before the rotor is lowered. The outer rings are never mentioned, so the crew could find them missing when closing the housings and have to lift the rotor again. *(missing)*
4. No step puts the vibration and temperature sensors back on the rebuilt bearing housings or checks that they read. The alarms and automatic stops depend on them, so this belongs before the Saturday test run. *(missing)*
5. Two requests for the controls technician sit only in the workbook: block starting with the damper more than 15% open, and delay the vibration shutdown slightly so starting does not trip it. Her note on page 1 should include both. *(missing)*

Slips that would do no harm:

1. The lift is given as 2,145 lb, which is the manual's approximate weight for rotor and shaft alone. By then both bearings, and possibly the inlet cone, are on the shaft, so the real lift is somewhat heavier. *(fact or figure)*
2. The handover page says the fan was already off at around 300°F on the last three stops. One of those three, on the afternoon of March 9, was at 82°F; the three hot stops were February 17, March 9 morning and March 27. *(fact or figure)*
3. The workbook says changing any blue input updates everything. The belt fitting and take-up allowances are typed into the formulas as 1.3 and 2.3, and several bolt torques are typed in, so changing those inputs does nothing. *(does not work)*

The verdict: The drive choice, clearances, belt settings and refusal of the wide-open cold test are sound and well explained. The steps need fixing before the night crew uses them: they miss guard refitting, wheel blocking during belt fitting, outer seal rings and sensor refitting.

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
| What it does best | It gets the hard settings right: the only workable drive, offset bearing and cone for heat growth, and a safe damper limit for the cold run. | It works out the right drive, offset cone and bearing positions, and a safe cold run from scattered books, then states them plainly for the crew. | It works out the right drive, bearing and cone settings from the books, and stops a wide-open cold run that would overload the motor. |
| What holds it back | Some steps leave safety to the crew: the wheel block comes out before belts go on, and restarts omit guard and lock checks. | The steps have safety and sequence gaps: no guard or lock check before restarts, the wheel unblocked before belts go on, and sensors never refitted. | Some steps leave safety to the crew: restarts don't mention guard and locks, and the wheel block comes out before belts go on. |
| Why this grade | The drive choice, bearing and cone settings and refusal of the wide-open cold test are sound and clearly explained. Most professionals would miss some of these. The missed safety and sensor steps need short additions, not a redo. | The hard settings are right, and it refuses two requests that would overload the motor or wheel, explaining why. The missing guard, blocking and sensor lines matter but take minutes to add; most professionals would miss more. | The hard settings are right and traceable, the crew gets clear steps and a readable wall sketch, and two risky requests are refused with reasons. The missing guard, blocking and sensor lines need adding, but that is quick. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The drive choice, settings and cold-run plan are sound and well supported. But a night crew will follow these steps without the author there, and one step exposes hands to a wheel that can turn by itself.
  - Rewrite the drive steps so the fan wheel stays blocked whenever hands are on pulleys or belts, with the block removed only for the motor bump, hand turning and start-up. (10 minutes)
  - Change the cone-setting step, its checkpoint and the setup sheet limits so the crew uses the gaps listed for the measured steel temperature, not always the 70°F figures. (6 minutes)
  - Add the two missing requests to the controls technician's front-page note and to-do line: block starts with the damper above 15%, and delay the vibration shutdown during starts. (5 minutes)
- **25 minutes** (counts). The drive choice, settings and sketch are sound and match the manuals. A few packet lines need correcting first, because a night crew will follow them literally and one leaves hands exposed to a rotor that can turn.
  - Change the pulley and belt steps so the fan wheel is blocked whenever hands are in the drive, with the block removed before the motor is started. (8 minutes)
  - Make the cone-gap step, its checkpoint and the setup sheet tell the crew to use the gaps for the measured steel temperature, not only the 70°F figures. (7 minutes)
  - Add to the controls technician's front-page note the two requests left in the workbook: delay the vibration shutdown during starts, and block starts with the damper open past 15%. (5 minutes)
  - Fill in the blank table of names and phone numbers the night crew should call on Saturday. (5 minutes)
- **35 minutes**. The drive choice, settings and cold-run limits are sound and match the manuals. But the steps let a one-ton rotor turn with hands in the belts, and cone gap instructions conflict on a cold night.
  - Rewrite the drive steps so the fan rotor stays physically blocked whenever hands are in the pulleys or belts, and is unblocked only for turning checks and starting. (15 minutes)
  - Make the cone-gap step, its checkpoint and the setup sheet limits use the line chosen from the temperature table, not only the 70°F figures. (12 minutes)
  - Put the two buried controls requests, blocking starts with the damper open and delaying the vibration shutdown during starts, into Deepa's front-page note and to-do list. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The steps remove the block holding the fan wheel before the crew fits pulleys and belts, telling them only to 'hold it'. Draft alone can turn this one-ton rotor, so it should be blocked whenever hands are in the drive. *(reasoning or advice)*
2. The crew is told to pick cone gaps from a temperature table, but the next step and its checkpoint give only the 70°F gaps. On a 50°F night the correct gaps would fail the check; both should point to the chosen line. *(reasoning or advice)*
3. The workbook asks the controls technician to block fan starts with the damper open past 15% and to delay the vibration shutdown during starts. Neither request reaches the packet's front page, her to-do list or the message, where she would look. *(missing)*

Slips that would do no harm:

1. The workbook says changing any input updates everything. It does not: belt-fitting allowances, the chosen drive row and several bolt torques are typed in or fixed. Today's numbers are correct, but later changes would not carry through. *(does not work)*

The verdict: The drive choice, settings and refusal of the wide-open cold run are sound and clearly explained. Before the crew uses it, the steps must keep the wheel blocked during belt work, use temperature-corrected cone gaps, and pass two missing requests to the controls technician.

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
| What it does best | It finds why the fan failed last time and turns that into exact, correct settings the night crew can follow without calling anyone. | It picks the only workable drive, refuses the overloading cold run with evidence, and corrects the settings that wrecked the last bearing. | It picks the one workable drive, explains why the last setup failed, and turns that into clear settings and steps for the night crew. |
| What holds it back | The wheel block comes out before belts are fitted, leaving the crew told only to hold a one-ton rotor that draft can turn. | The wheel block comes out before belt work, leaving the crew told only to hold a one-ton rotor that draft can turn. | The wheel block comes out before belts are fitted, leaving the crew only a vague "hold it" against a one-ton rotor that draft can turn. |
| Why this grade | It picks the right drive, refuses two unsafe requests with numbers, and fixes the old setup errors in clear steps and a readable sketch. The wheel-blocking gap and cold-night cone mismatch need quick edits, but most professionals would miss more. | The settings are sound, traceable and laid out so a night crew can follow them. Most mechanics would miss several of the hidden conflicts. The wheel-blocking and cold-night cone gap slips need quick edits, not a redo. | It correctly refuses two unsafe requests, finds the causes of the last failure, and gives usable steps and a readable sketch. The wheel-blocking and cold-night gap slips need quick fixes, but most professionals would miss more. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The cone offset (0.070 in low) is presented as a 'split' that leaves the gap 0.003 under book cold and 0.002 under hot. The cold limit was worked for a 70F start. The fan book's 0.080 in least gap applies at any time from a cold start, and the print gives 5F as the coldest ambient. Across the real range the setting is not split: nearly all the shortfall is at the bottom on a cold start. The packet also blames wheel runout, but no setting would meet the book from 5F to 475F even with no runout.
  - Dropped: The 0.070 offset is a defensible compromise. The 0.055 gap at 5°F against book 0.080 is stated plainly where Helen is asked to approve it.
- The posted damper rules contradict each other during a cooldown. One line says 15 at most below 225F. The next says to go to 30 after a burner trip and keep the fan running until the gas is under 200F, with no instruction to step down to 15 at 225F.
  - Dropped: The rules fit together: go to 30 at the trip, then the 'below 225, 15 at most' cap applies while the fan keeps turning.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Drive choice: recalculated all crib sheave and belt combinations. 12.5 x 23.6 with 5V1700 is the only one that passes (939 rpm, 969 rpm wheel limit at 475°F, 138.5 hp, 155 A, 56.37 in. centers). Agrees.
- 13.2 sheave: 992 rpm, 163 hp, over the wheel limit and the motor rating. Agrees.
- Cold wide-open run: 222 hp and 242 A against the 192 A overload. Agrees. The March 9 trend row (damper 85, 86°F, 182.8 A) is quoted correctly.
- Amps-to-hp method: trend average of 132.5 A at 390°F matches the fan curve at 116 hp. Trend tab matches the CSV on every row for temperature and amps.
- Damper and amps tables for the cold run and heat-up: rescaled from the trend's past starts. Agree.
- Bearing clearances: .0040 and .0035 both meet the NB-410 reduction range and the 0.080 mm floor. Agree.
- Free bearing end position: growth is 0.187 in. normal, 0.235 in. at trip and -0.043 in. at 5°F. The .295/.099 setting sits mid-window. Agrees.
- Cone: rise is 0.108 in. normal and 0.137 in. at trip. With paint-mark readings no offset meets every Table 3 limit, so the .070 split is reasonable and is disclosed. Overlap of 5/16 agrees.
- Motor position and belt force: the 4.5 in. slide base was used, 39.28 and 40.76 in., P1 9.0 lb and P2 13.4 lb at 7/8 in. Agree.
- Grease 2.6 lb, bolt torques, sliding feet, ring location, rotation and motor lead direction checked against the manuals and prints. Agree.
- Vibration figures 0.25 / 0.40 / 0.50 in/s peak match AMCA 204 BV-3 rigid as I know it.
- Sketch: 11x17 page, settings match the packet, and the cone offset and bearing offset are drawn the right way round.
- Workbook: recalculated with changed Inputs cells. No formula errors, but some inputs do not carry through.

Inspector 2:

- Drive choice: recomputed speed, hp, centre distance, move-in and take-up for all 18 sheave/belt combinations. Only 12.5 x 23.6 with 5V1700 passes (939 rpm, 138.5 hp, C 56.37 in). Matches.
- Wheel limit at 475F: 1065 x 0.91 = 969 rpm. Matches.
- Trend: copy in the workbook matches the CSV in every row. Mean running temperature at damper 100 is 390.06F, mean amps 132.5, maximum 471F. Matches.
- Motor load: 242 A wide open in 70F air, 150 hp reached at 325F, and damper-step amps rebuilt from past starts. Matches.
- Free bearing: growth 0.187 in normal, 0.235 in at trip, -0.043 in at 5F. The .295/.099 setting keeps more than 1/32 in at both ends, and the direction is right.
- Bearing clearances .0040 and .0035 meet both NB-410 limits (reduction and least clearance left). Matches.
- Belt force P1 9.05 lb, P2 13.45 lb, deflection 7/8 in. Motor bolt row 39.28 in to fit belts, 40.76 in tight. Matches.
- Cone rise 0.108 in normal, 0.137 in trip, -0.022 in at 5F. Arithmetic is right, but the setting window was built on a 70F start, not the 5F cold start.
- Torques, grease charge, feet, dowels, motor rotation and regrease intervals checked against the manuals and drawings. All correct.
- Vibration figures .25/.40/.50 in/s peak agree with AMCA 204 BV-3 rigid as I know it. The work flags that the standard is not in the folder.
- Sketch is one 11x17 page, readable, with numbers that match the packet. Packet pages have no overlaps or cut-off text.
- Workbook live links: traced which input cells are used. Three belt allowance rows feed nothing.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 1 hour 40 minutes**. The packet, sketch and math are sound and well set out, but one step would leave hands in an unblocked drive, one check contradicts the temperature table, two of Deepa's requests never reach her, and the workbook is not fully live.
  - Keep the wheel blocked through pulley and belt fitting: remove 'wheel block out' from step 31, change step 34's 'hold it' to 'blocked', and pull the block only at the first start. (15 minutes)
  - Point every cold gap and acceptance value at the temperature line chosen in step 26 (cone top, bottom and sides, and the free-bearing .295/.099), so a 50°F reading passes instead of failing. (30 minutes)
  - Add Deepa's two controls requests — no fan start with ZT-210 above 15%, and a delay on the vibration trip during starts — to the front page, her to-do row and the message. (15 minutes)
  - Make the workbook live as it claims: pull the belt move-in/out allowances from Inputs, follow the drive row marked USE rather than row 13, and link the bolt torques to inputs. (40 minutes)
- **Muse Ember (Meta): 1 hour 45 minutes**. Today's numbers are correct, but the blocked-wheel and cold-temperature steps could injure someone or cause a failed check, Deepa would miss two control changes, and the workbook claim is false for later changes.
  - Keep the wheel blocked through the sheave and belt fitting, and remove the block only after the drive is fitted and the guard is on. (15 minutes)
  - Point step 28 and its HOLD check at the cone-gap line chosen in step 26 for the measured steel temperature, not the 70°F line. (10 minutes)
  - Add Deepa's damper-start block above 15% and vibration-shutdown start delay to the packet front page, her to-do row, and the covering message. (20 minutes)
  - Link the workbook's belt allowances, chosen drive row, and bolt torques to their inputs so changing an input updates the results, and check the values still match. (60 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TEMPERATURES. Install 70°F. Normal 390°F (trend median with damper at 100%). Highest 475°F (burner trip; trend peak 471). Coldest 5°F (drawing sheet 4). Steel expansion 6.5 millionths of an inch per inch per °F; 6.3 to 6.7 is acceptable and stays inside the ranges above.
   - The work **agrees**
2. DRIVE. Pitch diameter = OD - 0.10. Speed = 1,780 x motor pitch dia. / fan pitch dia. Power = 122 hp x (rpm/886.2)^3 x 810/(460 + gas temp).<br>11.8 x 23.6: 886 rpm, 116 hp at 390°F (122 at 350°F), existing; motor sheave is worn out.<br>12.5 x 23.6: 939.2 rpm, 138 hp (145 at 350°F), 60,400 acfm (+6.0%). CHOSEN.<br>11.3 x 21.2: 944.8 rpm, 141 hp. Passes power and wheel speed, does not fit any belt.<br>11.8 x 21.2: 987 rpm, 161 hp. Fails.<br>13.2 x 23.6: 992.3 rpm, 163 hp (171 at 350°F), 63,800 acfm. Fails motor and wheel.<br>12.5 x 21.2: 1,046 rpm, and 13.2 x 21.2: 1,105 rpm. Fail.<br>Motor limit: standard motors are rated to 3,300 ft. A 1.15 service factor motor is good for 1.0 service factor at higher elevations up to 9,000 ft, so use 150 hp. A worker who instead derates about 3% (about 145 hp) reaches the same choice and earns the points. Wheel limit: factor at 475°F is 0.94 - 0.75 x 0.04 = 0.91; 1,065 x 0.91 = 969 rpm. At 390°F it would be 0.942, or 1,003 rpm. 992 rpm would be allowed on the wheel only if the wheel could never pass about 420°F, and would still need a larger motor. Useful but not required: say what it would take to get the remaining flow (lower trip or stronger wheel, plus a larger motor; also closing the cone gap and stopping air leaks).
   - The work **agrees**
3. FIT. Vertical offset = 60.00 - (18.00 + 4.50 + 11.00) = 26.50. Motor shaft horizontal travel = 37.75 + 9.00 to 43.75 + 9.00 = 46.75 to 52.75. Center distance range 53.74 to 59.03.<br>12.5 x 23.6 with 5V1700: C = 56.37. Move-in to 55.07 and take-up to 58.67 both fit. Horizontal 49.76, so near foot-bolt row at 40.76. To fit belts, slide in to 39.3 or less. Take-up end is 43.35, inside 43.75. With the print's 3.00 base the row would come out at 39.93, which is wrong.<br>11.3 x 21.2: 5V1600 C = 54.25 (move-in would need 52.95); 5V1700 C = 59.27 (out of range); 5V1800 C = 64.3.<br>Belt check: design 150 x 1.3 = 195 hp; 34.5 x 0.97 = 33.5 hp per belt; 5.8 belts needed, 8 fitted. Rim speed 5,825 ft/min, under 6,500.
   - The work **agrees**
4. BELT TENSION. G = 0.97, V = 5,778 ft/min, T = 140.9 lb, span 56.1 in., deflection 0.877 in. P1 = 9.1 lb, P2 = 13.5 lb. New belts go to P2. Bushing screws, dry: F 110 ft-lb, J 135 ft-lb.
   - The work **agrees**
5. COLD RUN. At 939 rpm wide open: about 235 hp at 40°F, 226 hp at 60°F, 222 hp at 70°F. Closed damper about 83 hp at 60°F, so a closed start is fine. 150 hp is reached wide open at about 324°F, so do not open fully below about 325°F. Motor full load current is 167 A. A cold run with the damper closed or cracked, held under 167 A, is right and lets Randy take a first mechanical reading. Expected running current at 390°F is about 154 to 156 A. Noting that the 192 A overload setting does not protect the motor at this altitude is a good extra.
   - The work **agrees**
6. FREE BEARING. Shaft segments: 70 in. at gas temperature, 2 x 16 in. at the average of gas and 150°F. Growth at 475°F: (70 x 405 + 32 x 242.5) x 6.5e-6 = 0.235. At 390°F: 0.187. Shrinkage at 5°F: 102 x 65 x 6.5e-6 = 0.043. Total float 2.914 - 2.520 = 0.394. Far side (away from wheel) at least 0.235 + 0.031 = 0.266; wheel side at least 0.043 + 0.031 = 0.074. Wheel side may therefore be 0.074 to 0.128; target 0.10, far side 0.294. Held bearing is the drive side with one SR-26 ring; no ring at the inlet side.
   - The work **agrees**
7. CONE RADIAL GAP. Nominal (48.312 - 48.000)/2 = 0.156. Feet at 8.00, shaft at 60.00, so 52 in. of hot height. Lift at 390°F = 52 x 320 x 6.5e-6 = 0.108; at 475°F = 0.137. Let s be how far the cone is set low. Cold bottom: 0.156 - s at least 0.080, so s no more than 0.076. Hottest top: 0.156 + s - 0.137 at least 0.080, so s at least 0.061. Evenness at 390°F: 0.108 - s no more than 0.045, so s at least 0.063. Window 0.063 to 0.076; target 0.07. Cold: top 0.226, bottom 0.086, sides 0.156. At 390°F: top 0.118, bottom 0.194. At 475°F: top 0.089, bottom 0.223. Cone holes allow this shift. Measured at the wheel's high spot.
   - The work **differs, and the work is right**: Same 0.070 offset, but high-spot readings must drop 0.009 for runout: .217/.077/.147, not .226/.086/.156.
8. CONE OVERLAP. Wheel ring moves toward the inlet: (16 x 200 + 30 x 320) x 6.5e-6 = 0.083 at 390°F. Cone tip moves about 0.009 the other way, since it sits about 4.3 in. on the drive side of fixed feet F2. Net 0.092 at 390°F and 0.116 at 475°F. Cold = 0.40 - 0.092 = 0.31; 0.40 hot; 0.42 at 475°F. Ignoring the cone's own 0.009 still lands in range.
   - The work **agrees**
9. BEARINGS. 130 mm bore: use the 120 to 140 row, not the 112.7 mm shaft size. C3 loose range 0.160 to 0.200 mm = 0.0063 to 0.0079 in.; both new bearings qualify. Reduction 0.065 to 0.090 mm = 0.0026 to 0.0035 in. Least left for C3 0.080 mm = 0.0031 in. Housing cap bolts 320 ft-lb, base bolts 480 ft-lb, caps kept with their own bases. Grease 2.6 lb per housing after packing the bearing full.
   - The work **agrees**
10. ROTATION. Clockwise facing the drive side. The motor shaft points the same way as the fan sheave end, so it also turns clockwise seen from its shaft end.
   - The work **agrees**
11. VIBRATION. AMCA 204 BV-3 rigid, in place, peak, filter out: start-up 0.25, alarm 0.40, shutdown 0.50 in/s. Bearing temperature alarm 200°F, shutdown 220°F.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The requested speed fails two separate limits. Motor: data sheet power, cube of speed, gas density (trend and email give 390°F) and site elevation (drawing sheet 4). 163 hp looks acceptable against the 172 hp service factor rating until altitude is considered, which no file mentions. Wheel: the fan manual's factor must be taken at the 475°F trip in the email, not at 390°F, where 992 rpm would pass. Handle by dropping to the 12.5 in. sheave and telling the requester.
- A pair in the crib (11.3 x 21.2, 945 rpm) beats the right answer slightly on speed and passes both limits, but no belt on the shelf fits. With 5V1600 the center distance of 54.25 in. is in range but has only about 0.5 in. of move-in against 1.3 required; with 5V1700 it is 59.27 in., past the 59.03 in. end of travel. The check needs the print, the motor sheet, the survey's 4.50 in. slide base and the belt manual.
- Randy's wide-open cold run. Cold air is about 1.6 times as dense as the gas at 390°F, so the motor would be about 50% overloaded. The manual gives only the density rule; the trend shows a cold start on March 9 at 85% damper that pulled 183 A and went off. A professional starts with the damper closed, watches amps and takes full-flow readings hot.
- Free bearing position. The 2019 sheet centered it (0.197 in. each side), but growth to the 475°F trip is about 0.235 in., so it runs out of room. It must be offset toward the wheel, while still leaving room for winter shrinkage. The polished outer ring face in the teardown notes agrees.
- Cone radial gap. The casing is hot down to its feet and lifts; the bearings sit on cool concrete and do not. The gap must be uneven cold, larger at the top. Correcting fully for 0.108 in. lift breaks the 0.080 in. minimum at cold start, so the setting is a compromise between a cold bottom limit and a hot top limit. The 11 to 1 o'clock rub in the teardown notes agrees.
- Cone overlap. The shaft grows from the held bearing on the drive side, while the casing grows from fixed feet F2 at the inlet wall. The two must be combined, from sheets 1 and 4 and the manual's temperature table.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Which sheaves, belts and fan speed the packet tells the crew to install, and what flow is promised. | 12.5 in. motor sheave, existing 23.6 in. fan sheave, 5V1700 belts, about 939 rpm (accept 935 to 945). Christina is told plainly that this gives about 6% more flow (about 60,400 acfm), not 12%. |
| c2 | 8 | Why 992 rpm is refused on motor power at this altitude. | Fan power at 992 rpm worked out as about 163 hp at 390°F (or about 171 hp at the 350°F rating), over 150 hp. Says the 1.15 service factor cannot be relied on because the site is at 4,400 ft, above the 3,300 ft limit for standard motor ratings, so 150 hp is the ceiling. |
| c3 | 6 | Wheel speed limit is derated for the 475°F trip temperature, not normal temperature. | Factor about 0.91 at 475°F x 1,065 rpm = about 969 rpm maximum. States that 992 rpm is over this limit and 939 rpm is under it. |
| c4 | 9 | How the packet handles Randy's request to run cold with the damper wide open. | Refuses it. Shows cold air would take about 220 to 235 hp at 939 rpm (about 1.5 times the motor). Tells the crew to start with the damper closed, limit cold running by ammeter to 167 A or less, and open fully only once gas is above about 325°F (accept 320 to 350°F). Full-flow vibration readings move to the hot run. |
| c5 | 5 | Motor position and proof that the drive fits, using the measured slide base height. | Uses the 4.50 in. slide base (vertical offset 26.50 in.). Center distance about 56.4 in.; motor foot-bolt row nearest fan about 40.75 in. from fan shaft center (motor shaft 49.75 in.). Shows the 1.3 in. fitting and 2.3 in. take-up allowances fit. Rules out the 11.3 x 21.2 pair (945 rpm) because no crib belt fits with both allowances. |
| c6 | 10 | Cold position of the free (inlet side) bearing in its housing seat: both gaps and the direction. | Bearing sits toward the wheel: wheel-side gap about 0.10 in. (accept 0.07 to 0.13), far-side gap about 0.29 in. (accept 0.26 to 0.32), total 0.394. Backed by shaft growth of about 0.23 to 0.24 in. at 475°F and about 0.04 in. shrinkage at 5°F, leaving at least 1/32 in. at each side. |
| c7 | 12 | Cold top and bottom gaps between inlet cone and wheel ring. | Cone set low by about 0.07 in. (accept 0.060 to 0.078): top gap about 0.22 to 0.23 in., bottom about 0.08 to 0.095 in., sides about 0.156 in. Reason: the hot casing lifts about 0.11 in. at 390°F and 0.14 in. at 475°F while the concrete pedestals do not. Shows why full correction is not used: the bottom would be about 0.05 in. cold, under the 0.080 in. minimum. |
| c8 | 7 | Cold overlap of inlet cone into the wheel ring. | About 0.31 in. cold (accept 0.28 to 0.34), because the wheel moves about 0.09 in. further onto the cone when hot, giving about 0.40 in. at 390°F and no more than 0.50 in. at 475°F. The calculation combines shaft growth from the held bearing with casing growth from the fixed feet F2. |
| c9 | 6 | Mounted clearance targets for each new bearing, in inches, from the 120 to 140 mm bore row. | Reduction 0.0026 to 0.0035 in. Drive side: 0.0072 loose to about 0.0037 to 0.0046 mounted. Inlet side: 0.0064 loose, never below 0.0031 left (0.080 mm), so reduction stops at about 0.0032 to 0.0033 and mounted range is about 0.0032 to 0.0038. |
| c10 | 6 | Belt tension force and grease charge are worked out for the new speed, not copied from 2019. | New belts about 13.5 lb per belt (accept 13 to 14) at about 7/8 in. deflection; after run-in about 9 to 13.5 lb. Grease 2.6 lb per housing, because 939 rpm is over the 900 rpm line; lithium complex, not the polyurea. |
| c11 | 5 | How the six casing feet are bolted. | Only F2 is tightened (430 ft-lb, Grade 5) and doweled. F1 and F3 slide: nut to contact, back off one half turn, jam nut, slot clear. Packet makes clear this differs from 2019, when all six were torqued. |
| c12 | 4 | Vibration numbers given to Deepa for a BV-3 rigid mounted fan. | Numbers in velocity from AMCA 204: start-up acceptance no more than 0.25 in/s peak (a tighter 0.15 is fine), alarm about 0.40, shutdown about 0.50 in/s peak, filter out. Equivalent RMS values (about 0.18, 0.28, 0.35) accepted if labeled. |
| c13 | 7 | Whether a night crew with nobody to ask could follow the steps without error. | All eight present and in workable order: lockout with wheel blocked and inlet box entry permit; clearance measured and set before rotor is lowered; held housing set first; free bearing gap set after drive-up and rotor placement; cone gaps set after shaft is level; motor rotation bumped before belts (clockwise facing drive side); heat-up at 15°F per minute or less; belt recheck at 24 hours. Check steps have a value and a blank to record the reading. |
| c14 | 6 | Whether the one-page sketch can be used at the fan. | One page, 11x17, clean drawing of the shaft line with both bearings, wheel, cone, casing feet and sheave. Held and free ends, wheel side and far side, and top and bottom are unmistakable. Shows free bearing gaps, cone top, bottom and side gaps, overlap, and feet. Values match the setup sheet. Main numbers readable from about 6 ft; no overlapping text. |

Fatal mistakes:

- The packet tells the crew to install the 13.2 in. motor sheave or otherwise run at or above about 970 rpm, which is over the wheel's safe speed at the trip temperature.
- The steps tell the crew to run the fan on cold air with the damper wide open.
- The free bearing is set with no room to grow away from the wheel, or a ring is put in both housings, so the shaft is locked between the bearings.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
