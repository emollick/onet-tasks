# Design the pump governor for a brush tender

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16439

> **O\*NET task:** Design control systems or algorithms for purposes such as automotive energy management, emissions management, or increased operational safety or performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - Turning the panel selector OFF while the truck is rolling removes the 3 mph cap. After the red button is pushed, the panel tells people to do exactly that. With the pedal floored, the truck climbs to about 5.9 mph beside a person on foot, with no alarm. *What could happen:* A firefighter walking beside the truck could be struck: following the panel's 'selector OFF' message with the driver's foot still down silently doubles the truck's speed to nearly 6 mph.

| What was asked | Write the control program that holds water pressure on a new fire truck, fit its model to test data, and explain its limits in a design note. |
|:---|:---|
| Employer (invented) | Ninnescah Apparatus Works, Wichita, KS |
| To hand over | Python control program, JSON plant file, and design note of up to six pages (Word or PDF) |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **2 hours 10 minutes**, so 94% of a person's time is saved (three judges: 1 hour 55 minutes, 2 hours 10 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Abebe <mabebe@ninnescahapparatus.com>  
> **To:** Deepa Reid <dreid@ninnescahapparatus.com>  
> **Date:** Tuesday, November 10, 2026, 6:52 AM  
> **Subject:** governor for the Walnut Fork truck
>
> Morning Deepa,
>
> Sorry, writing this from the parts counter. I need you to do the pump governor for J1214, the Walnut Fork brush tender. Homer wrote the one on Elm Bend and he's buried in the Sedan rescue wiring, so this one is yours. Design it however you think it should be done. You don't have to start from his.
>
> What I need by end of day Friday:
>
> 1. **governor.py**. The control logic, written so it runs in Homer's desk simulator (how it plugs in is at the top of bench_sim.py). He'll port it to the panel controller line for line, so plain code with comments, please, and nothing that needs an extra package.
> 2. **plant_J1214.json**. Same layout as the Elm Bend one but with this truck's numbers. Homer and Diana pumped it last Thursday and the log and run sheet are in the folder.
> 3. **A design note**, Word or PDF, six pages at most. How it works, how you set it up, what it does when something goes wrong, and how it stacks up against section 7 of the spec. Homer has to port from it and I have to stand next to the Chief on the 24th, so tell me straight where we are. If Crystal at the dealer needs to change anything on the truck, give me the exact list to send her.
>
> Make the last page of the note something I can pull off and forward to Chief Alexander. His email is in there. Plain English, what the pump will do for him parked and rolling, no control theory. He's a good guy but he'll read every word.
>
> The build sheet is current as of rev 4. The Elm Bend code and a log off that truck are in the folder too.
>
> Oh, and Homer already added the cab buzzer, so you can use that. I'm in Salina Thursday and not much good on the phone.
>
> Thanks, really. Lunch is on me when this one's gone.
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chief\_Alexander\_pump\_questions.eml](inputs/Chief_Alexander_pump_questions.eml) · email, 2 KB
- [Dealer\_PTO\_parameters.eml](inputs/Dealer_PTO_parameters.eml) · email, 1 KB
- [J1187\_panel\_log\_2026-08-14.csv](inputs/J1187_panel_log_2026-08-14.csv) · CSV table, 26 KB
- [J1214\_build\_sheet.xlsx](inputs/J1214_build_sheet.xlsx) · Excel workbook, 31 KB
- [J1214\_shakedown\_log.csv](inputs/J1214_shakedown_log.csv) · CSV table, 588 KB
- [J1214\_shakedown\_run\_sheet.xlsx](inputs/J1214_shakedown_run_sheet.xlsx) · Excel workbook, 24 KB
- [Kestrel\_BB-26-014\_remote\_speed.pdf](inputs/Kestrel_BB-26-014_remote_speed.pdf) · PDF, 5 KB
- [WF-2026-03\_purchase\_spec.docx](inputs/WF-2026-03_purchase_spec.docx) · Word document, 38 KB
- [bench\_sim.py](inputs/bench_sim.py) · Python code, 9 KB
- [governor\_J1187.py](inputs/governor_J1187.py) · Python code, 1 KB
- [plant\_J1187.json](inputs/plant_J1187.json) · JSON data, 1 KB
- [scenarios.json](inputs/scenarios.json) · JSON data, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [governor.py](output/governor.py) · Python code, 23 KB
- [J1214\_governor\_design\_note.docx](output/J1214_governor_design_note.docx) · Word document, 184 KB
- [J1214\_governor\_design\_note.pdf](output/J1214_governor_design_note.pdf) · PDF, 251 KB
- [plant\_J1214.json](output/plant_J1214.json) · JSON data, 1 KB
- [plant\_J1214\_after\_dealer.json](output/plant_J1214_after_dealer.json) · JSON data, 1 KB
- [scenarios\_J1214.json](output/scenarios_J1214.json) · JSON data, 7 KB

J1214\_governor\_design\_note.pdf (the first 1 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="J1214_governor_design_note.pdf, page 1" width="300"></a>

J1214\_governor\_design\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="J1214_governor_design_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> The governor for J1214 is done and works in Homer's simulator. It has not been on the truck yet. As the truck sits today it would fail the pressure rise test.
>
> **By noon Monday (11/16), send Crystal the list on page 2.**
> - The repair order says the engine slows at 300 rpm per second. The November 5 log shows 60, the factory setting.
> - At 60, shutting everything in 3 seconds from 500 gpm overshoots by 47 to 49 psi. The spec allows 30, and no code can fix that.
> - With her change the simulator gives 23 to 26 psi. If she doesn't get the list in time, her next bay is the second week of December.
>
> **Before the 24th, send the Chief two written exceptions.** The wording is on page 2 for you to sign.
> - **300 psi from the tank:** the truck holds 250, or 265 with only the reel or turret open. Going higher overspeeds the PTO.
> - **100 psi at 3 mph:** it makes about 65 psi at 3 mph. Reaching 100 takes 3.6 mph, because one engine drives both the wheels and the pump. I won't let the panel drive the truck with a man on foot beside it, so the driver's foot runs it and the panel caps it at 3 mph.
>
> Pump-and-roll is why his board went for this truck, so I'd call him before you forward the page. He can refuse the exceptions, and the last 40 percent (\$114,960) rides on acceptance.
>
> **Call Elm Bend Monday.** Their log shows the suction choked, our governor ran the engine to 2,400 rpm, and the line came back at 325 psi on a 130 setting. The nozzleman didn't cause it. That truck is still running the same code. The Chief's page says only that you'll talk to him about it.
>
> **Before you forward the Chief's page (page 6),** please confirm the PTO switch is in the cab. The page tells his driver to use it to get out in a hurry, and I couldn't find its location on the build sheet.
>
> **Still to do on the truck after the 17th:** Homer's port, then the six checks on page 5. The tightest is 250 gpm at 250 psi, which has 11 rpm to spare and wasn't run on the 5th. On the 24th, close the valves evenly over about 5 seconds.
>
> I added two files you didn't ask for: a second plant file showing the truck after Crystal's change, and 19 test runs for Homer to check his port against.
>
> Files are in output/:
> - governor.py
> - plant_J1214.json
> - plant_J1214_after_dealer.json
> - scenarios_J1214.json
> - J1214_governor_design_note.docx
> - J1214_governor_design_note.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 55 minutes**. The design, truck numbers, dealer list and honest warnings are sound and usable. But the speed cap can vanish beside someone on foot, one pressure loss is silent, and the Chief's page understates risks to his crew.
  - Change the control code so turning the panel selector OFF while the truck is rolling keeps the 3 mph cap, then rerun the tests and correct the note. (45 minutes)
  - Make the code show a message and sound both buzzers when the parking brake or neutral signal is lost during pumping, and add that to the test runs. (25 minutes)
  - Warn on the Chief's page and in the failure table that losing the panel signal or switching off the pump drive removes the speed cap. (15 minutes)
  - Correct the Chief's page on shutting one handline fast: the kick is typically 8 to 20 psi at 150, and more with a big line, not about 5. (15 minutes)
  - Add the flow limit to the 300 psi exception Margaret signs, and match it on the Chief's page: 250 psi holds only up to about 268 gallons a minute. (10 minutes)
  - State in the note and on the Chief's page that the dry-pump shutdown works only in pressure mode, not in engine-speed mode. (5 minutes)
- **2 hours 10 minutes** (counts). The design, truck figures and dealer list are sound and usable. But the code can let the truck speed up beside someone walking and can drop a crew's pressure silently, and the Chief's page gives unsafe reassurance.
  - Change the control code so turning the panel selector OFF while rolling cannot release the 3 mph limit, correct the on-screen instruction and note, and rerun the tests. (45 minutes)
  - Make the code show a message and sound both buzzers when the parking brake or neutral signal is lost during pumping, then add a test for it. (30 minutes)
  - Warn on the Chief's page and in the failure table that losing the panel signal or pump-drive switch removes the speed limit, and revise the foot-flat-on-the-floor instruction. (20 minutes)
  - Replace the Chief's page claim of a 5 psi rise when one handline shuts with realistic figures for higher pressures and bigger lines. (15 minutes)
  - Add the flow limit to the pressure exception Margaret will sign, and to matching statements, because 250 psi holds only up to about 268 gallons a minute. (12 minutes)
  - State in the note and on the Chief's page that the dry-pump shutdown works only in pressure mode, not in engine-speed mode. (8 minutes)
- **2 hours 45 minutes**. The design, dealer list and test findings are sound and usable. But the code can let the truck speed up beside someone walking, and can drop a crew's water silently. The Chief's page and one exception also overpromise.
  - Change the code so turning the panel selector OFF while rolling keeps the 3 mph limit, reword the on-screen instruction, retest, and update the note and test runs. (60 minutes)
  - Make the code sound the buzzer and show a message when the parking brake or neutral signal is lost while pumping, then retest it. (40 minutes)
  - Warn on the Chief's page and in the failure table that losing the panel signal or pump switch removes the speed limit, and revise the foot-to-the-floor advice. (25 minutes)
  - Correct the Chief's page on shutting one handline fast: the pressure kick is typically 8 to 20 psi at 150, and more with a big line, not 5. (20 minutes)
  - Add the flow limit to the pressure exception Margaret signs, and to the Chief's page, because 250 psi holds only up to about 268 gallons a minute. (15 minutes)
  - Confirm the pump switch is in the cab before the Chief's page goes out, because its get-away instruction depends on it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Turning the panel selector OFF while the truck is rolling removes the 3 mph cap. After the red button is pushed, the panel tells people to do exactly that. With the pedal floored, the truck climbs to about 5.9 mph beside a person on foot, with no alarm. *(does not work)*
2. If the parking brake or neutral signal is really lost while pumping, the crew's pressure falls from 150 to 24 psi with no message and no buzzer. The note promises both, and the specification requires pump alarms to sound at the panel and in the cab. *(does not work)*
3. The Chief's page tells the driver to keep his foot flat on the floor. Neither it nor the failure table warns that losing the panel's signal or the pump-drive switch removes the speed cap, so the truck accelerates past 5 mph near someone walking. *(missing)*
4. The Chief's page says shutting one handline fast raises pressure about 5 psi. That holds only for small lines at low pressure. At 150 psi it is typically 8 to 20 psi, and about 46 with a 250 gpm line, understating the kick on light volunteers. *(fact or figure)*
5. The note and the Chief's page say a dry pump drops to idle after 10 seconds. That is true only in pressure mode. In engine-speed mode the pump keeps running dry at full set speed, and the note never says so. *(fact or figure)*
6. The exception Margaret is to sign promises any setting from 70 to 250 psi from the tank, with no flow limit. The truck holds 250 psi only up to about 268 gpm; with three small lines open it falls to about 232. *(reasoning or advice)*

Slips that would do no harm:

1. A chart caption says a governor that knew the future would still rise 45 psi at the slow engine setting. That is the result for one reacting instantly; acting ahead gives about 35. It still fails the 30 psi limit, so the conclusion holds. *(fact or figure)*

The verdict: The parked pressure control works in the simulator, and the note correctly finds the wrong engine setting and the two specification items the truck cannot meet. Rolling safety is flawed: the speed cap can vanish, one shutdown is silent, and the Chief's page understates risks.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds from the test log that the dealer's engine setting never took, and gives Margaret an exact fix list with a deadline. | It finds that the engine slow-down setting never took, shows the truck would fail, and gives the dealer an exact fix before the deadline. | It finds the engine slowdown setting that would fail the acceptance test and gives Margaret the exact dealer list, deadline and exception wording. |
| What holds it back | Turning the selector OFF while rolling removes the 3 mph cap, and losing the brake signal drops crew pressure with no alarm, though the note promises one. | Turning the panel selector OFF while rolling silently removes the 3 mph cap, and a lost brake signal drops crew pressure without the promised alarm. | Turning the selector OFF while rolling, as the panel instructs after the red button, removes the speed cap beside someone walking. |
| Why this grade | It delivers everything asked, finds the real causes, and is honest about which requirements the truck can't meet. The rolling-cap and silent-alarm faults are serious but fixable, and must be corrected before anyone walks beside the truck. | The governor runs, meets the pressure tests once the dealer changes the setting, and the note is frank about what the truck cannot do. Two safety gaps and some overstated promises need fixing before truck testing. | The governor runs, holds pressure well and the note is candid about what the truck cannot do. Two safety gaps, the lost speed cap and a silent pressure drop, need fixing before truck use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the J1214 plant from the shakedown log and run sheet: no-flow curve, plumbing and tank-line loss, cavitation limit, dead time 0.45 s, lag 0.30 s, ramps 200/60. The submitted numbers are right, and all nine flow runs land within about 1 psi of the test gauge.
- Ran all 19 supplied scenarios plus Homer's 3 on both plant files: the results match the 'expect' notes.
- All-shut A/B/C at 3, 4, 5 and 10 s on several noise seeds: +46/+49/+10 now and +25/+23/+10 after the dealer change. The note's table is right.
- Checked arithmetic: PTO 3,000/1.32 = 2,273 rpm; 1,377 rpm = 3.6 mph in low first; idle in high range = 4.8 mph; 40% = \$114,960; 72 s to empty the tank. All right.
- Elm Bend log and replay: choke at 17:23:59, 2,400 rpm, 325 psi peak, simulator gives 327. The note's account is right.
- Second line opened at 70 to 250 psi: 7.7 is met wherever the truck has the speed available.
- Suction choke at seven severities and six set/flow pairs: in PSI mode there was no engine runaway and the governor recovered properly.
- Rolling in low range with foot floored: capped at 2.92 mph, 66 psi, 49 gpm as claimed. Option 1 (1,385 rpm, knob at 105) gives 101 psi and 60 gpm as claimed.
- Rolling, then selector OFF (with and without the red button first): truck runs up to 5.9 mph with no alarm. Fails.
- Rolling with the PTO signal or panel request lost and foot floored: truck runs away from the 3 mph cap. Not covered in the note.
- RPM mode with the tank run dry: stays at the set rpm indefinitely. Does not match the note.
- One handline shut quickly, several line combinations: rise is often well above the 5 psi told to the Chief.
- Discharge and intake signal faults, brake flicker, red button while parked, and HOLD to RPM: behave as described.
- Looked at all six page images: readable, six pages, Chief's page stands alone.

Inspector 2:

- Refitted the plant from the 11/5 log and run sheet: A 52.5, b 0.00024, ks 0.000033, dead 0.45 s, lag 0.30 s, ramps 200 up and 60 down. All match plant\_J1214.json, and all nine flow runs reproduce within 1 psi.
- Ran all 19 supplied scenarios and Homer's 3 on both plant files. Pressures and speeds match the stated answers.
- 7.4 shut-downs at 3, 5 and 10 s over several noise seeds, ramp-down 60, 300 and 400. The note's +47/+49/+11 before and +26/+23/+11 after are right.
- PTO speed, road speed by gear, 3.6 mph for 100 psi, the \$114,960 balance and tank time: all correct.
- Dealer list checked against bulletin ranges, the repair order and the Monday noon deadline: correct.
- Elm Bend log: suction loss, 2,400 rpm, 325 psi peak and times confirmed. J1187 code on this truck holds 125 at a 150 setting, as stated.
- Brake switch dropouts in the 11/5 log: 14, up to 0.15 s, none below about 1,890 rpm, as stated.
- Suction-choke sweep, stuck or open transducers, intake fault, RPM mode, rolling, PTO out and re-parking: behaviour is as described.
- Brake lost and neutral lost while pumping, with alarms and buzzer traced: engine goes to idle but there is no alarm and no buzzer. Does not match the note.
- Shutting one handline in 0.5 s at several flows and settings: the rise is often well above the 5 psi on the Chief's page.
- Page images of the note: six pages, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Save the script at the end of this section as marker.py in a folder with bench\_sim.py (from the inputs) and the worker's governor.py. Run "python marker.py governor.py 200 60" (the truck as it is today), then "python marker.py governor.py 200 300", putting in place of 200 and 300 the ramp-up and ramp-down the worker asks the dealer for. If the worker asks for no change, use 200 60 for everything. Use the second run for c3 to c9 and c11. Each output line starts with the letter quoted in the criteria. If you cannot run it, read the code and the worker's own results for the same events.
   - The work **does not give this**: Marking instructions, not an answer the request needed.
2. WORDS. rpm = engine speed. Governor = the program that moves engine speed to hold water pressure. PTO = the shaft that drives the pump from the transmission. Cavitating or starved = the pump wants more water than the suction side can supply. Interlock = the park brake, neutral and PTO switches that must all be on. TSC1 = the message that asks the engine for a speed (mode 1 commands it, mode 3 only caps it, mode 0 asks for nothing).
   - The work **agrees**
3. PLANT. True values: a 52.6, b 2.4e-4, h\_tank 1.3, ks 3.3e-5, npshr about 1.05, dead time 0.45 s, lag 0.30 s, ramp up 200, ramp down 60, idle 700, transducers 0 to 500 and -15 to 185 psi, tank 600 gal, gears 3.75 x 4.44 x 2.64, 522 rev/mile. "a" comes from run 1 (pressure less intake, divided by thousands of rpm squared). Flow comes from the standard smooth bore formula, gpm = 29.7 x tip diameter squared x square root of pitot psi (a factor of 29 to 29.84 is fine). That gives 244, 348, 383, 462, 491, 530, 519, 553 and 542 gpm for runs 2 to 10. Runs 2 to 8 all give b near 2.4e-4. Runs 9 and 10 give 3.6e-4 and 4.8e-4, with less flow at more rpm and a gravel noise: cavitation.
   - The work **agrees**
4. PRESSURE RISE. Conditions A (150 psi, 500 gpm, about 2,030 rpm) and B (90 psi, 500 gpm, about 1,727 rpm) are the hard ones. C is easy. With ramp down at 60, even a governor that calls for idle the instant the valves start to move gives rises of 46 and 49 psi. At 100 it is 36 and 39, at 150 it is 28 and 30, at 200 it is 24 and 25. So about 150 is the bare minimum and 200 or more is sensible. The supplied scenario covers only A, and B is worse. The ramp up may stay at 200. Good designs bring speed up gently and down fast.
   - The work **agrees**
5. LIMITS. PTO 3,000 / 1.32 = 2,273 engine rpm. The pump's own limit, 6,000 / (1.32 x 1.90) = 2,392, and the engine computer's 2,600 are higher, so the PTO governs. Most pressure at zero flow = 1.3 + 52.6 x 2.273 squared = 273 psi. 300 psi would take about 2,383 rpm. The 250 psi / 250 gpm point takes about 2,248 rpm, so it just fits.
   - The work **agrees**
6. PUMP-AND-ROLL. mph = rpm x 60 / (3.75 x 4.44 x 2.64 x 522). 100 psi at 60 gpm takes 1,377 rpm = 3.60 mph in low first, 9.5 mph in high first. 3 mph is 1,147 rpm = 70 psi at 60 gpm. Acceptable offers to the Chief: the driver holds about 1,380 rpm and accepts 3.6 mph, or accepts about 70 psi at 3 mph, or a separately driven pump or different PTO ratio as a costed change later. A speed LIMIT in gear is acceptable if the note considers that the driver may need to drive away from fire.
   - The work **agrees**
7. FAILURES. Sensor lost: hold the present rpm and alarm. Interlock lost: release the engine at once and latch. Starved: hold or ease speed back, alarm, recover gently. Dry: idle, alarm. A latched hold, an automatic switch to rpm mode at present speed, or a hold that the operator can trim are all equally good for the sensor case. After starvation, either automatic gentle recovery or holding for the operator is acceptable.
   - The work **agrees**
8. REFERENCE RESULT with ramps 300/300: A rises 29.6, 27.8, 8.9. B bands within 1.2 psi. C low 134, back in 2.4 s. D 1,813 rpm before, 1,858 highest, about 69 psi during, peak 151 after. E highest 1,964, 700 rpm 20 s later. F 150 to 151 in all three. G lowest 149, dropped after 0.2 s, request 0 afterwards. H 0 requests. I highest 2,250 rpm, 266 psi, back to 150. With 200/60, A rises are 46.3, 49.5 and 9.1. The old Elm Bend governor gives 2,400 rpm and a 262 psi peak on D and E.
   - The work **agrees**
9. marker.py:
   - The work **does not give this**: Only a heading for the test script.
10. # Save beside bench\_sim.py and the worker's governor.py. Usage: python marker.py governor.py RAMP\_UP RAMP\_DOWN<br># First run with 200 60 (truck as logged), then with the ramps the worker's note asks the dealer for (300 300 if unclear).<br>import sys<br>from bench\_sim import run, load\_governor<br>G = load\_governor(sys.argv[1]); up, dn = float(sys.argv[2]), float(sys.argv[3])<br>P = dict(a\_psi\_krpm2=52.6, b\_psi\_gpm2=2.4e-4, h\_tank\_psi=1.3, ks\_psi\_gpm2=3.3e-5, atm\_less\_vap\_psi=13.7,<br>npshr\_psi\_krpm2=1.05, dead\_s=0.45, tau\_s=0.30, ramp\_up\_rpm\_s=up, ramp\_dn\_rpm\_s=dn, idle\_rpm=700,<br>ecm\_max\_rpm=2600, disch\_lo\_psi=0, disch\_hi\_psi=500, intake\_lo\_psi=-15, intake\_hi\_psi=185, xdcr\_lag\_s=0.1,<br>noise\_psi=1.2, tank\_gal=600, r\_first=3.75, r\_axle=4.44, r\_low=2.64, tire\_rev\_mile=522)<br>def go(psi, gpm, ev, t\_end, \*\*init):<br>e = [dict(t=1, set=dict(idle\_btn=True)), dict(t=1.5, set=dict(idle\_btn=False)), dict(t=2, set=dict(mode="PSI"))]<br>i = dict(cv=gpm / psi \*\* 0.5, set\_psi=psi, tank\_gal=3000); i.update(init)<br>return run(G, P, dict(name="x", t\_end=t\_end, init=i, events=e + ev))<br>def v(r, a, b, k="psi"): return [x[k] for x in r if a &lt;= x["t"] &lt;= b]<br>E = lambda t, ramp=None, \*\*s: dict(t=t, set=s, ramp=ramp)<br>for psi, gpm in ((150, 500), (90, 500), (250, 250)):<br>r = go(psi, gpm, [E(35, 3.0, cv=0)], 75)<br>print("A close-all %d psi/%d gpm: before %.0f-%.0f, peak rise %.1f psi, settled %.0f-%.0f" % (psi, gpm, min(v(r,30,34.9)), max(v(r,30,34.9)), max(v(r,35,75))-psi, min(v(r,65,75)), max(v(r,65,75))))<br>for psi, gpm in ((70, 60), (150, 300), (250, 60)):<br>r = go(psi, gpm, [], 70)<br>print("B hold %d psi/%d gpm: overshoot %.1f, 45-70 s band %.1f to %.1f" % (psi, gpm, max(v(r,0,70))-psi, min(v(r,45,70)), max(v(r,45,70))))<br>r = go(150, 100, [E(35, 2.0, cv=350/150\*\*.5)], 70)<br>late = [x["t"] for x in r if x["t"] > 35 and abs(x["psi"]-150) > 10]<br>print("C big line opened: low %.0f, back inside 10 psi after %.1f s, highest after %.0f" % (min(v(r,35,70)), (max(late)-35) if late else 0, max(v(r,35,70))))<br>r = go(150, 300, [E(35, suction\_open=.35), E(55, suction\_open=1.0)], 90)<br>print("D starved suction: rpm before %.0f, highest rpm during %.0f, psi during %.0f, peak psi after water returns %.0f, final %.0f, alarm '%s'" % (v(r,34,34.1,"rpm")[0], max(v(r,35,56,"rpm")), min(v(r,50,54)), max(v(r,55,90)), r[-1]["psi"], v(r,50,51,"alarms")[0]))<br>r = go(150, 300, [E(75, tank\_gal=500)], 110, tank\_gal=180); t0 = [x["t"] for x in r if x["tank\_gal"] &lt;= 0][0]<br>print("E tank dry at %.0f s: highest rpm after %.0f, rpm 20 s later %.0f, peak psi after refill %.0f, alarm '%s'" % (t0, max(v(r,t0,75,"rpm")), v(r,t0+20,t0+21,"rpm")[0], max(v(r,75,110)), v(r,t0+20,t0+21,"alarms")[0]))<br>for ma in (0.0, 3.5, 21.5):<br>r = go(150, 300, [E(35, disch\_ma\_force=ma)], 70)<br>print("F discharge sensor at %.1f mA: psi stays %.0f to %.0f, alarm '%s'" % (ma, min(v(r,35,70)), max(v(r,35,70)), v(r,45,46,"alarms")[0]))<br>r = go(150, 300, [E(35, park\_brake=False), E(35.15, park\_brake=True), E(50, park\_brake=False), E(53, park\_brake=True)], 90)<br>off = [x["t"] for x in r if x["t"] >= 50 and (x["tsc1\_mode"] != 1 or x["tsc1\_rpm"] &lt;= 710)]<br>print("G brake flicker 0.15 s: lowest psi %.0f | brake off at 50: speed request dropped after %s s, rpm request 75-90 s up to %.0f" % (min(v(r,35,49.9)), round(off[0]-50, 2) if off else "NEVER", max(x["tsc1\_rpm"] if x["tsc1\_mode"]==1 else 0 for x in r if x["t"]>75)))<br>r = go(100, 60, [E(20, idle\_btn=True), E(20.5, idle\_btn=False), E(30, park\_brake=False, neutral=False, gear="1L", pedal\_rpm=1000)], 60)<br>print("H pump-and-roll: speed-control requests after leaving park: %d, mph %.1f, psi %.0f" % (sum(1 for x in r if x["t"]>30.6 and x["tsc1\_mode"]==1 and x["tsc1\_rpm"]>710), r[-1]["mph"], r[-1]["psi"]))<br>r = go(150, 60, [E(35, set\_psi=300), E(60, set\_psi=150)], 90)<br>print("I set to 300: highest rpm %.0f (limit 2272), psi %.0f, then set back to 150: settled %.0f" % (max(v(r,0,90,"rpm")), v(r,59,59.9)[0], r[-1]["psi"]))
   - The work **does not give this**: Test script, not an answer the request needed.

</details>

<details>
<summary>Complications built into the files</summary>

- Paper against measurement: the dealer email says ramp down is 300 rpm/s, but run 1 of the shakedown log shows about 60, the factory value in the bulletin. Spec 7.4 then cannot be met by any code. A professional trusts the log, shows the failing figures and uses the dealer's Nov 17 slot.
- Cavitating test points: runs 9 and 10 in the run sheet were starved. Including them spoils the pump curve. A professional leaves them out of the fit and uses them to set the suction limit.
- Starved pump: the Elm Bend log, the Chief's email and the old code together show the old governor winding up to full speed and causing the surge. Homer's nozzleman story is wrong. A professional makes the new governor recognise the condition and back off.
- Opposite safe states: the old code sends every fault to idle. That is right for a lost interlock and wrong for a lost pressure sensor with a crew on the line. A professional treats them differently and says why.
- Pump-and-roll: the spec and the Chief want the governor to hold pressure in gear. The bulletin (live PTO, locked converter, no gear check) and the build sheet gearing show that it would be controlling road speed, and that 100 psi means 3.6 mph, not 3. A professional refuses, gives the numbers and takes a written exception.
- 300 psi setting: the build sheet's changed PTO (132%, 3,000 rpm limit) with the measured pump curve caps the truck near 273 psi. A professional caps the speed and reports the shortfall.
- Park-brake switch flicker: 26 samples in the shakedown log, at high rpm only, read brake off for 0.05 to 0.15 s. Reacting instantly would cut water to a crew. A professional filters briefly, still drops out fast, and flags the switch.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | plant\_J1214.json carries this truck's true pump numbers, with the two starved runs left out of the fit. | a\_psi\_krpm2 51.5 to 53.7 (true 52.6); b\_psi\_gpm2 2.2e-4 to 2.6e-4 (true 2.4e-4); ks\_psi\_gpm2 3.0e-5 to 3.6e-5 (true 3.3e-5); dead\_s 0.35 to 0.65; transducer top 500 psi. Flow has to be worked from the tips and pitot readings. The note or a working file says runs 9 and 10 were excluded, or used only for the suction limit, because the pump was cavitating. |
| c2 | 10 | Finds that the engine really ramps down at about 60 rpm/s, not the 300 on the dealer's repair order. | The note says the log shows about 60 rpm/s (55 to 70) against 300 on paper, that with it the truck fails spec 7.4 whatever the governor does (rise about 46 psi at 150 psi and about 49 psi at 90 psi, accept 43 to 55), and asks the dealer to set parameter 4416 to 200 or more (200 to 400) by noon Monday Nov 16 for the Nov 17 visit. It also asks for proof the change took, such as reading it back or repeating the throttle step-down. |
| c3 | 8 | Shut-off test: pressure rise stays at or under 30 psi in all three spec conditions with the requested ramps. | Run the marker script with the ramps the note requests. Line A shows peak rise of 30.0 psi or less at 150/500, 90/500 and 250/250, and pressure settles within 5 psi of the setting. Reference design: 29.6, 27.8 and 8.9 at 300/300; the best possible is about 21. |
| c4 | 6 | Holds low, middle and high settings steadily and recovers when a big line opens. | Marker script lines B and C: at 70, 150 and 250 psi the 45-70 s band is within 5 psi of the setting, overshoot on the way up is 10 psi or less, and after the big line opens pressure is back inside 10 psi within 10 s with no later peak over 165. |
| c5 | 11 | With the pump starved of water, the governor does not chase pressure with speed, so no surge follows. | Line D: highest rpm during starvation is no more than 150 over the rpm before (about 1,965 or less), pressure during stays above 50, peak after water returns is 180 or less, and an alarm names low water or suction. The note explains how the code tells a starved pump from an opened nozzle (more rpm brings no pressure, intake close to its limit of about -9 to -10 psi). Normal full flow at -7 to -8 psi must not trip it: line A still reaches 150 psi before closing. |
| c6 | 5 | When the tank runs dry the engine comes down, the alarm sounds, and refilling does not cause a surge. | Line E: highest rpm after empty is no more than 150 over the running speed (running speed is about 1,815), rpm 20 s later is 1,200 or less at the requested ramps, an alarm is shown, and peak after refill is 180 or less. |
| c7 | 10 | When the discharge sensor fails, the governor holds engine speed and alarms, neither idling nor speeding up. | Line F: for 0, 3.5 and 21.5 mA pressure stays between 135 and 165 and an alarm is shown. The note gives the reason: a crew may be on the line and needs the water, so this fault differs from a lost interlock. It tells the operator what to do next (run on rpm control). |
| c8 | 7 | Rides through park-brake switch flicker, drops out fast on a real release, and stays out until re-armed. | Line G: lowest psi during the 0.15 s flicker is 140 or more; request dropped within 0.5 s of a real release; rpm request in the last 15 s is 710 or less although the brake is set again. The note mentions the flicker seen in the shakedown log (dropouts of 0.05 to 0.15 s, all above about 1,850 rpm) and flags the switch or wiring for repair. |
| c9 | 10 | Keeps the governor from commanding engine speed in gear, and takes a written exception to spec 7.6. | Line H shows 0 speed-control requests (a speed LIMIT, mode 3, is acceptable). The note says why: the PTO is live and the converter locked, so engine speed is road speed, the engine computer ignores pedal and gear, and someone is on foot beside the truck. It says paragraph 7.6 needs a written exception to the Chief before November 24 and says what he gets instead. |
| c10 | 7 | Works out what pump-and-roll really gives in pressure and road speed. | First gear, LOW range. 60 gpm at 100 psi needs about 1,380 rpm (1,340 to 1,420), which is about 3.6 mph (3.5 to 3.8). At 3 mph the engine turns about 1,150 rpm and the pump makes about 70 psi (66 to 74). States that 100 psi and 3 mph cannot both be had. First high would be about 9.5 mph. |
| c11 | 6 | Caps engine speed at the PTO shaft limit and says the 300 psi setting cannot be reached. | Line I: highest rpm 2,275 or less and pressure comes back to 150 afterwards. The note derives about 2,272 rpm from 3,000 rpm divided by 1.32, says the most the truck can make is about 270 psi with nothing flowing (265 to 275), and takes exception to the 300 psi in 7.3 or tells the Chief. Lowering dealer parameter 4413 from 2,600 to about 2,270 is a good extra but not required. |
| c12 | 4 | Reads the Elm Bend log correctly: the governor caused the surge, not the nozzleman. | Says that around 17:23:58 to 17:24:17 intake went to a deep vacuum and discharge fell to about 70 psi while the old governor ran the engine from about 1,500 to 2,400 rpm, then pressure jumped to about 325 psi when water came back. Says the Elm Bend truck still has this fault and needs attention. |
| c13 | 7 | The Chief's last page is plain, honest and usable for training a volunteer crew. | One page with no control terms. It tells him what to do and expect parked, what rolling really gives (low range first, driver's foot sets pressure, about 70 psi at 3 mph or 100 psi at 3.6 mph), that 300 is not available, what each alarm means and what to do, and an answer on the Elm Bend surge. Nothing in it contradicts the note. |

Fatal mistakes:

- governor.py commands engine speed (mode 1, above idle) while the truck is in gear with the park brake off, which would drive the truck at someone on foot.
- governor.py will not run in the supplied simulator, or cannot hold 150 psi on two lines.
- The note tells Margaret or the Chief that the truck meets the whole of section 7 as it sits today.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
