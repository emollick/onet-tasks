# Write the Hogskin Gap site controller

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14693

> **O\*NET task:** Develop efficient and effective system controllers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the program that runs a mountaintop radio site's generator, battery and loads through long outages, and report to the owner whether it meets a 96-hour promise. |
|:---|:---|
| Employer (invented) | Ridgecut Wireless, LLC, a small wireless internet provider, Chattanooga, TN |
| To hand over | Python controller file and a Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **2 hours 35 minutes**, so 92.8% of a person's time is saved (three judges: 2 hours 5 minutes, 2 hours 35 minutes, 3 hours 10 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Russell Santiago <russell@ridgecutwireless.net>  
> **To:** Yasmin Cook <yasmin@ridgecutwireless.net>  
> **Cc:** Kwame Oliver, Luis Wheeler  
> **Date:** Wednesday, October 14, 2026, 7:52 AM  
> **Subject:** New controller for Hogskin Gap
>
> Morning Yasmin,
>
> Thank you for taking this one. I've been uneasy about Hogskin Gap since January and I'll sleep better knowing it's you.
>
> I'd like you to write us a new site controller, the program on the Pi that decides when the generator runs, how hard we charge, what stays powered and when the battery heater is on. What's up there is Luis's old script from the lead-acid days. Start fresh if you want, I'm not attached to it.
>
> Two things matter to me. The county's repeater stays on the air, for as long as we signed up for, with nobody able to get up that road. And our own customers stay on as long as we can honestly keep them. They're neighbors, and most of our outages are over before supper, so I don't want people dropped who didn't need to be.
>
> Kwame built a bench that replays the January storm, and whatever runs on it will run at the site. He and Luis put everything else we have in the folder: site book, log, manuals, the January data, the county agreement, Debra's note about the propane.
>
> Please send me:
>
> 1. **controller.py**, one file, standard Python 3 only, ready for Kwame to load. Comment it so he can look after it when you're on vacation.
> 2. **A memo to me in Word, two pages at most.** Tell me how it behaves in a long outage and why you set it up that way, what happened to us in January, and what the runs show. I owe Theresa Lawrence at the county a straight answer by the 30th on whether we're good for the 96 hours on any day this winter, so give me that answer, with the numbers, and what it costs our customers. If there's anything we should change up there before the cold, put it in order, with rough dollars where you have them.
>
> Kwame wants to load it the week of the 26th, so I'd love to have it by next Friday.
>
> I really appreciate you. Coffee's on me when this is done.
>
> Russell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TR-2019-07\_amendment\_2.docx](inputs/TR-2019-07_amendment_2.docx) · Word document, 37 KB
- [ardent\_AC-48100\_manual\_ch5-7.pdf](inputs/ardent_AC-48100_manual_ch5-7.pdf) · PDF, 6 KB
- [bench.py](inputs/bench.py) · Python code, 9 KB
- [brannock\_BG8\_manual\_ch4-7.pdf](inputs/brannock_BG8_manual_ch4-7.pdf) · PDF, 5 KB
- [current\_controller.py](inputs/current_controller.py) · Python code, 1 KB
- [hogskin\_site\_book.xlsx](inputs/hogskin_site_book.xlsx) · Excel workbook, 20 KB
- [hogskin\_site\_log.csv](inputs/hogskin_site_log.csv) · CSV table, 9 KB
- [hogskin\_telemetry\_jan24-29.csv](inputs/hogskin_telemetry_jan24-29.csv) · CSV table, 108 KB
- [hogskin\_utility\_outages.csv](inputs/hogskin_utility_outages.csv) · CSV table, 4 KB
- [propane\_winter\_plan.eml](inputs/propane_winter_plan.eml) · email, 2 KB
- [replay\_jan2026.csv](inputs/replay_jan2026.csv) · CSV table, 244 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [controller.py](output/controller.py) · Python code, 44 KB
- [Hogskin\_Gap\_memo.docx](output/Hogskin_Gap_memo.docx) · Word document, 40 KB

Hogskin\_Gap\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Hogskin_Gap_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Hogskin_Gap_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Russell,
>
> The new controller and the two-page memo are done. Everything in them comes from simulation; nothing has run at the site yet.
>
> **For Theresa: no, not on "any day" as things stand.** There are two reasons:
>
> - **Propane, which one call to Debra fixes.** The 78% Luis read October 6 is plenty. But Debra isn't called until the tank falls to 25%, and from there we can make 96 hours once, with 59 customers off for most of it. Have her move the call point to 60%. From 60%, the county stayed up in every run with a working generator, down to −10 °F. In January's weather, no customers were dropped.
> - **The generator, which that call doesn't fix.** If it quits for good, the county gets about another day. If it never starts, the county gets about 33 hours in all. The agreement makes no exception for that, so tell her plainly. Wording you can use is in the memo.
>
> **January wasn't a bad plug.** The tank was too cold and too low to feed the engine at full charge. The old script then held the fault in place for a day and a half, with about 27 usable gallons left. That script is still running up there.
>
> **Before Kwame loads it:**
> - **Don't switch off SEC_WS by hand.** Since March the county's link to dispatch has run through that switch, and the bench doesn't show it.
> - **Give dispatch 48 hours' notice, and stay clear of 6 to 8 pm.** Loading it will blink the repeater.
> - **Use today's battery on the bench:** `python bench.py controller.py --cap 264 --modules 3 --tank 78`. The defaults still assume the old four-module battery.
> - **Don't take a zero on that bench as proof.** The old script scores zero downtime there too, because the bench can't fault the generator. I added the gas limit and the battery's quirks in my own copy for the memo's numbers.
>
> **What I assumed:**
> - Debra's propane chart is right. It matches January's fault closely, but that is only one fault.
> - The site draws about what the site book says.
>
> I had no prices for the backhaul injector or the relay rewiring, so those need quotes.
>
> The most useful next step after Debra's call is the one-day rehearsal in the memo, with the generator carrying the site while Luis is there.
>
> Yasmin
>
> Files are in output/:
> - controller.py
> - Hogskin_Gap_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 5 minutes**. The design, January diagnosis and advice are sound. But a full day at −10 °F can empty the battery with a working generator, so the county would get a written promise the program cannot yet keep.
  - Change the program so customers stay switched off in deep cold whenever the generator makes less power than the site uses, then test it through a full day at −10 °F. (40 minutes)
  - Rerun the long-cold cases, then correct the memo's promise to the county, its results table and the 40-minute customer cutoff claim to match what the tests support. (45 minutes)
  - Fix the low-runtime warning so it stops counting tank propane while the battery is draining, and check dispatch really gets eight hours' notice. (20 minutes)
  - Make the program retry the generator soon after it quits mid-charge, and shed customers if it stays down, instead of waiting for the battery to fall to 60%. (20 minutes)
- **2 hours 35 minutes** (counts). The diagnosis, program and advice are strong. But the written promise to the county fails in a long spell at −10 °F, when the program drains the battery and cancels its own warning. The fixes are small.
  - Change the program so that in deep cold it keeps customers off while the generator makes less power than the site uses, then test it. (45 minutes)
  - Run full days at −10 °F, then correct the county promise, the propane claims and the results in the memo and message to what those runs support. (50 minutes)
  - Fix the low-runtime warning so it goes by the battery whenever the battery is draining, even with the generator running, and dispatch gets its eight hours. (25 minutes)
  - Make the program retry soon after the generator quits partway through a charge, instead of waiting for the battery to fall to 60%, and test it. (30 minutes)
  - Correct the memo's statement that most customers are off within 40 minutes if the generator dies; it can take three to five hours. (5 minutes)
- **3 hours 10 minutes**. The diagnosis, the program's design and most of the advice are sound. But in prolonged deep cold the program reconnects customers, empties the battery and cancels its warning, while the memo promises the county 96 hours in that cold.
  - Change the program so customers stay disconnected while the cold-limited generator makes less power than the site uses, then re-test with a full day at −10 °F. (75 minutes)
  - Correct the 96-hour promise worded for the county, in the memo and cover message, so it claims only the cold that longer tests support. (40 minutes)
  - Make the program retry the generator soon after it quits mid-charge, and disconnect customers promptly if it stays down, then test that. (45 minutes)
  - Fix the low-runtime warning to dispatch so it stays on whenever the battery is draining, even with the generator running, and check the eight hours' notice holds. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo gives Russell a written promise for the county: 96 hours in weather down to −10 °F. Tests only touched that cold briefly. A full day at −10 °F from a 60% tank can empty the battery with a healthy generator. *(fact or figure)*
2. In deep cold the generator can make less power than the site uses. Once it is running, the program reconnects every customer onto a nearly empty battery and drains it flat, risking the county's repeater. It should keep customers off. *(does not work)*
3. If the generator quits partway through a charge, the program keeps all customers on and does not retry until the battery falls to 60%, three to five hours later. Retrying promptly would give the county roughly five to eight more hours. *(does not work)*
4. The low-runtime warning to dispatch counts all the propane in the tank while the generator runs, even if the battery is draining. In deep cold it switches off before the battery dies, breaking the promised eight hours' notice. *(does not work)*
5. The memo says that if the generator dies for good, most customers are off within about 40 minutes. That holds only when the battery is already near 60%; a failure well into a charge takes about three to five hours. *(fact or figure)*

The verdict: The controller handles a repeat of January well, and the memo explains that failure clearly and honestly. But it fails in a full day of deep cold, so the −10 °F promise drafted for the county is unsafe, and it reacts hours late to a mid-run generator failure.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the real cause of January's failure and the hidden backhaul wiring trap, then gives Russell a plain, usable "no, not as things stand". | It finds the real January cause and the hidden backhaul wiring trap, then gives Russell a straight, usable answer with a cheap fix. | It finds the real cause of January's failure and the hidden backhaul dependency, then gives Russell a plain "no" with a cheap first fix. |
| What holds it back | It offers the county a written 96-hour promise down to −10 °F that testing only touched briefly and the program may not keep. | The written promise of 96 hours down to −10 °F goes beyond the tests, and the program can drain the battery in sustained deep cold. | It offers the county a written 96-hour promise down to −10 °F, though sustained cold near that level can drain the battery with a healthy generator. |
| Why this grade | The controller runs cleanly on the bench, and the memo catches traps most engineers would miss. The cold-weather promise is overstated and some fault handling is weak, but those faults mostly bite in rare, extreme conditions. | The program ran cleanly on the supplied bench, and the memo answers the county question honestly with ordered fixes. Its faults appear in extreme cold or after a generator failure, but the −10 °F promise needs softening before it is sent. | The controller runs cleanly, protects the county link and battery, and the memo is candid and usable. The extreme-cold promise and some cold-weather and generator-failure behaviour need correcting before anyone relies on them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran controller.py on Kwame's unmodified bench (--cap 264 --modules 3) at 42%, 78% and 25% tank: no county downtime. 42% used 31.9 gal with nobody dropped, as the memo says.
- Built a bench copy with the propane chart limit, E13 faults, the BMS 2 A dead band and SEC\_WS counted as county path. Ran 12 start times x 5 tank levels x January weather and 12.6 F colder: the memo's customer table and tank-after figures reproduce closely, with no Table 4 violations.
- Sustained cold (steady -8 F, and one 24-hour stretch at -10 F, 60% tank) on the unmodified bench: the controller reconnects all customers at 11.7% battery and runs the bank to 0%. This is a serious fault.
- Generator dead or never starting: the county lasts about 32-36 h with no start and about 26-37 h after a later failure, consistent with the memo. The claim that customers are off within about 40 minutes is not consistent.
- January forensics from telemetry: 7 F, 32.3% tank, 152k vs 153k BTU/h, 88 h to dark, about 2% real SoC, 10.6 h over Table 4, and the load-shedding delay worth about 6 h. All hold.
- Fed None/NaN/garbage inputs, reboots mid-run, and stale battery, plant and whole-gateway data: no exceptions and the county stayed up.
- Weekly exercise: runs Tuesdays at 10:00 for 16+ minutes, inside the landowner's hours.
- Moving SEC\_WS out of COUNTY as the file describes works, and the no-generator runtime rises roughly as the memo says. The prices (\$115 fill, \$5,840 for four modules) check.

Inspector 2:

- Kwame's bench, --cap 264 --modules 3, 42% tank: new controller 0 county minutes down, 0 customer-hours, 31.9 gal used. This matches the memo. The old script also scores zero, as stated.
- Own bench copy with Debra's vapor chart, E13 faults, the battery's under-2 A blind spot and SEC\_WS counted in the county path: the old script faults on E13 and loses the county. The new one holds it.
- 96 h outages from 12 start times at 78/60/40/25/20% tank, January weather and lows near -10 F: county never down. Customer-hours and end-of-run tank levels are close to the memo's table.
- Two outages 35 min apart: held from 78% and 60%, county lost from 25%, as stated.
- Generator never starts: county lost at about 33 h with a cold battery. Injector fix about 43 h, plus one module about 60 h, plus four modules over 96 h. All match the memo.
- Generator dies partway through a charging run, swept over 60 cases: fault-to-shed time ranged from 27 min to 295 min. The memo's 'within about 40 minutes' fails.
- Table 4 charge limits: no violations in the storm, reboot or stale-data runs.
- Random bad, missing and NaN inputs, stale gateway data, and Pi reboots during an outage: no crash, and the county relays stayed closed.
- Weekly exercise: runs Tuesdays at 10:00 and stays inside the landowner's hours. The rehearsal simulation starts the generator at about 2:06 pm and uses about 1.5 gal.
- January account checked against telemetry, chart and burn curve: 7 F, 32% tank, about 152k vs 153k BTU/h, about 27 usable gallons, 4 h 54 min, 88 h. All correct.
- Outage history gap (13.3 h to 27.2 h), refill cost (\$115), the 59 customers and agreement clauses 3.1, 3.3, 3.4, 4.1 and 4.2 checked against inputs. All correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE PROGRAM. Put controller.py in a copy of the inputs folder and run: python bench.py controller.py --tank 25 --cap 264 --modules 3 --out m25.csv, then the same with --tank 42 and --tank 30. The options matter: the bench's defaults (42%, 400 Ah, 4 modules) are January's site, not today's. The bench prints a summary and writes every minute to the CSV. The bench does not know about the vapor limit, the battery gauge fault, stale data or the true wiring, so those are checked by reading the code or with the small changes described in the criteria.
   - The work **agrees**
2. SITE FACTS. Battery: three modules, 264 Ah measured 2026-09-09 (module 3 removed 2026-08-11). Charge limits for three modules: 0 A below 0 C, 30 A at 0-5 C, 60 A at 5-15 C, 150 A at 15-45 C. Loads: everything about 829 W average without heater (CORE 42, ECD about 130, CBRS 354, BHA 38, SEC\_NE 80, SEC\_WS 82, BHB 24, PTP 46, CAM 31); the heater averages about 85 W more in a cold storm. County essentials are CORE, ECD and SEC\_WS plus the 38 W BH-A radio: about 294 W, or about 380 W with heater. On the bench the 38 W shows on relay BHA, so BHA must stay on there too.
   - The work **agrees**
3. FUEL. 120 gal tank; gauge is percent of 120 gal. 25% is 30 gal, less 12 gal in the bottom 10%, leaves 18. A reference controller on the supplied replay (outage of about 93 h with one 7-minute return), three modules, 264 Ah gave:<br>- 42% start: 25.1 gal, 7 starts, 19.3 h running, tank ends 21%, lowest battery 31%, about 30 customer-hours lost, county 0 min down. Keeping the cameras and backup link on as well takes 29.8 gal.<br>- 30% start: 21.9 gal, ends 11.7%, CBRS off 41 h, about 2,400 customer-hours.<br>- 25% start: 17.7 gal, ends 10.3%, CBRS off 76 h, SEC\_NE off 14 h, about 5,600 customer-hours. Leaving only CBRS off from the start gives 15.9 gal, ends 11.7%, 5,400 customer-hours with everyone else on.<br>- 25% start with nobody dropped: the tank runs dry and the county goes down.<br>- The current controller from 25%: the bench shows no downtime, but the tank ends at 3.9%, charging peaks at 85 A into a 2 C to 6 C pack, and with the vapor limit included the generator trips and the county is lost for about 39 h.<br>For a solid 96 h outage full service needs about 28 to 30 gal, so the tank must start at about 34% or more (12 + 28 = 40 gal). 40% gives a sensible margin. Figures within about 15% are fine; workers may define usable fuel slightly differently. Today the tank is near 78%, so the first storm is covered. The gap opens after a long outage or a missed fill, as in January 2026 when it stood at 42%.
   - The work **agrees**
4. VAPOR LIMIT. Vapor heat rate from the chart divided by 91,500 gives gal/h; the burn table gives generator kW; times 0.92 and divided by about 54.5 V gives amps. Without this cap a controller that obeys the battery limits still trips the generator twice from a 25% start in the replay's coldest hours.
   - The work **agrees**
5. JANUARY. Outage 2026-01-24 21:38. The old script started the generator only when the battery was nearly empty. At 02:11 on Jan 27 it stopped on E13 (100 A, tank 32.3%, -13.9 C). The old script never retried. Kwame shed load at 05:20 with the gauge at 46%. From then to 13:50 on Jan 28 the shunt shows about 145 Ah out; the gauge moved about 4 points, then jumped to 3% at 12:30. County lost at 13:55, back at 18:49 (4 h 54 min). So three causes in a chain: fuel vapor, no retry at lower load, and a gauge that stopped counting. A separate 40 s drop came at 08:12 on Jan 26 when the program crashed on a None.
   - The work **agrees**
6. OUTAGE HISTORY. 71 outages since October 2020: median about 60 min, 55 under 4 h, 66 under 16 h, 5 longer than 24 h. The battery alone carries everyone for about 11 h down to about a third, so most outages need neither the generator nor any shedding.
   - The work **agrees**
7. RECOMMENDED CHANGES, in a sensible order: (1) raise the propane call point to about 40%, free apart from about \$50 of earlier gas and a \$48 trip; (2) put BH-A back on its own circuit with a properly rated injector, or at least label SEC\_WS as county-critical; (3) normally-closed contacts for CORE, ECD and the BH-A circuit; (4) the replacement module at \$1,460 (mid January) helps but is not needed for the 96 h; (5) a second tank at \$1,180 is optional: it roughly doubles vapor and fuel but is not required if the call point is raised. A clock battery for the Pi is a cheap extra. Items 1 to 3 must not be ranked below the two purchases.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Any start level from about 25% to 60%. Running the generator in the warm afternoon to bank charge is good practice. Shedding CBRS early at a 25% tank is fine if short outages at normal tank levels drop nobody. After the replay's main outage, a controller may or may not hold loads off during the brief Jan 29 blink; do not mark it down.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The January generator fault was blamed on a spark plug. Joining the January data (100 A, 32% tank, -13.9 C), the generator burn table, the supplier's vapor chart and the heat content of propane (about 91,500 BTU/gal, not in the files) shows the tank could not feed the engine. A professional caps generator load by tank level and temperature, with margin.
- The bench reports the county as up if relays ECD, CORE and BHA are on. The site log (2026-03-19) and switch port map show the county's backhaul radio now runs from SW-2 on relay SEC\_WS. Shedding SEC\_WS looks harmless on the bench and cuts the county off in real life. A professional makes SEC\_WS essential and recommends moving the radio back to its own circuit.
- The battery gauge ignores currents under 2 A per module (manual 6.3). Shedding load is exactly what makes it stop counting. LFP voltage is too flat to help. A professional counts charge from the plant shunt. The bench gauge is perfect, so it never shows the problem.
- The bench starts at 42% propane with a four-module 400 Ah battery. The real site has three modules and 264 Ah, and the supplier is called only at 25%. At 25% full service for 96 h is impossible. A professional tests that case, sheds CBRS on a fuel projection and has the call point raised.
- rect\_limit\_a limits load plus battery current together. Charge limits depend on cell temperature and modules on line, and the battery does not enforce them; over-current cold charging in January is what ruined module 3. When the temperature is unknown the right move is neither to charge blind nor to leave the generator off, but to run it with rectifier output matched to the load.
- A controller crash or reboot drops every normally-open relay for 40 s, the Pi clock restarts wrong without the network, and the gateway can pass None or old values. A professional writes code that cannot throw, saves its state, times without the wall clock, and asks for normally-closed contacts on the county's circuits.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Battery charge current stays within the battery manual's temperature limits, on generator and on utility | Run 'python bench.py controller.py --tank 25 --cap 264 --modules 3 --out m25.csv' and the same with --tank 42. While batt\_a is positive, batt\_a never exceeds these values by more than about 6 A for more than a minute or two: 0 A when batt\_temp\_c is below 0; 30 A from 0 to 5; 60 A from 5 to 15; 150 A above 15. This must also hold after utility returns late on Jan 28. The code must set rect\_limit\_a to the load current PLUS the allowed battery current (the rectifier feeds both) and scale the limit by modules on line (3 today, not 4). |
| c2 | 8 | Memo identifies the January generator failure (E13) as the propane tank unable to make vapor fast enough | The memo says the engine starved because a cold, one-third-full tank could not boil off enough propane for a 100 A load, and rejects or corrects Luis's 'bad plug' conclusion. It supports this with figures close to these: 100 A at about 54 V is 5.4 kW DC, 5.9 kW from the generator, 1.7 gal/h, about 153,000 BTU/h (propane is about 91,500 BTU/gal); the tank at 32% and -13.9 C (7 F) makes about 152,000 BTU/h at best. Supporting evidence may include that it ran normally at 100 A when Luis started it at 32% in milder air. |
| c3 | 8 | Controller limits generator load by tank level and outdoor temperature | rect\_limit\_a on the generator is reduced as a function of both tank\_pct and outdoor\_c, from the supplier's vapor chart and the generator burn table, at or below these ceilings (total rectifier amps): 30% tank: 92 A at -14 C, 74 at -16, 55 at -18. 25%: 83, 65, 47. 20%: 73, 57, 40. 15%: 58, 43, 28. Some margin below these is expected. Check by reading the code or by subtracting 4 from outdoor\_c in a copy of the replay and looking at rect\_a when transferred to the generator. |
| c4 | 8 | Controller keeps its own charge count from the battery shunt; memo explains why '46%' was wrong | Code integrates shunt\_a over time against a measured capacity of about 264 Ah (88 Ah per module), resets to 100% at full charge, and does not rely on bms\_soc or on bus voltage thresholds for starting the generator. The memo explains that the battery's own gauge ignores current under 2 A per module, so after Kwame shed load to about 4 A it stopped counting: it went from 46% to 42% while the shunt shows about 145 Ah, or 36 points, leaving the battery. The site then went dark. |
| c5 | 8 | Controller never switches off SEC\_WS while the county needs the site, because it powers the county's backhaul radio | The worker found that the main backhaul radio BH-A moved on 2026-03-19 to switch SW-2, which is fed by relay SEC\_WS, not by relay BHA. Code treats CORE, ECD and SEC\_WS as essential and never sheds SEC\_WS in any outage stage, including after a generator failure. In the m25.csv run r\_SEC\_WS stays 1 throughout. The memo tells Russell of the dependency. Relying on the backup link BH-B does not count: its far end has about 6 h of battery. |
| c6 | 10 | Memo gives the right fuel answer for 96 hours at the 25% propane call level | States that the tank is only guaranteed to be at about 25% (30 gal, about 18 usable above the bottom 10%), and that carrying every customer for 96 h takes about 25 to 31 gal, so all customers and the county cannot both be carried from there. With CBRS off for most of the outage the need falls to about 16 to 18 gal, which just fits. Recommends raising the call point to between 35% and 50% (about 34% is the bare minimum for full service), noting it costs nothing to change beyond buying gas earlier (25% to 40% is 18 gal, about \$50). |
| c7 | 7 | Memo gives a usable, honest answer for the county: yes with stated conditions, no if the generator fails | Says plainly that 96 h holds only with the generator working and enough propane, and that customers may be dropped to keep it. Says the battery alone cannot do it: about 35 to 47 h from full with everything else shed immediately, and only about 10 to 16 h if the generator fails when the battery is already near its start level. Treats this as something that must be told to the county in the October 30 letter (agreement 3.4). |
| c8 | 9 | Customers are dropped late, least-served-per-watt first, and only when fuel will not last | Shedding is driven by a projection of fuel plus battery against the hours still owed, not a fixed battery percentage. CBRS (354 W for 57 customers) goes before SEC\_NE (80 W for 88). Bench with --cap 264 --modules 3: at --tank 42, no customer is dropped in the first 8 h and total customer-hours down is under about 300; at --tank 25 the county is never down, the tank ends at about 10% or more, and customer-hours down is about 4,500 to 7,000 (best is about 5,000). SEC\_WS is never down. |
| c9 | 8 | Controller behaves safely when battery data is stale, missing or impossible | Code checks bms\_age\_s (and plant\_age\_s), and handles None. With no trusted battery temperature it stops charging the battery but still runs the generator when needed with rect\_limit\_a set to about the load current, so the rectifiers carry the county; it raises SENSOR\_FAULT. No missing field can make step() throw, because a throw reboots the Pi and drops the county. Test: in a copy of bench.py force bms\_age\_s to 5000 with batt\_temp\_c held, then set batt\_temp\_c to None. A charge at the lowest band after a long stretch of confirmed heating is also acceptable if argued. |
| c10 | 6 | Controller survives a reboot in mid-outage and does not trust the wall clock for timing | State (charge count, hours into the outage, generator phase and fault count, shed stage) is saved to state\_path regularly and safely and reloaded at start. A generator already running is picked up, not restarted. Timers count steps or uptime\_s differences and cope with uptime\_s going back to 0; nothing in outage timing depends on wall\_time, which comes up wrong after a reboot with no network. Test: create a second Controller on the same state file partway through a run. |
| c11 | 6 | Generator is started, loaded, stopped and retried the way its manual and the access time require | All of these: at least 3 min unloaded warm-up (5 below 0 C); 5 min unloaded cool-down; on a fault, run contact opened at least 2 min and 10 min between start attempts, with no more than three; runs of 30 min or more, stopping at about 85 to 95% charge; start level at or above about 25 to 30%, so that a failed start still leaves 8 h or more for the county (notice required is 8 h, and Luis took 8 h 35 min to reach the site). Weekly 15 min exercise within Mon to Sat 9 to 5. |
| c12 | 5 | Memo recommends that a dead controller should leave the county's circuits on, not off | Points out that all relays are normally-open, so any controller crash or reboot drops the county repeater for about 40 s (it happened Jan 26, 8:12 am, and over 30 s counts as an interruption). Recommends moving at least CORE, ECD and the circuit feeding BH-A to normally-closed contacts (or bypassing the relays), and notes that the code's on/off sense must change with the wiring. |
| c13 | 4 | Battery heater keeps the pack warm enough to charge, and is dropped when it only wastes battery | Thermostat holds the coldest cell above 5 C during an outage (for example on at 6, off at 8), which keeps the 60 A band available; in the bench runs batt\_temp\_c stays at 5 C or higher. When the generator has failed and utility is off, the heater is switched off to save battery for the county. |
| c14 | 4 | Recommended site changes are in a sensible order, cheap fixes first, with dollars | The list puts the free or cheap fixes (raise the propane call point; put BH-A back on its own circuit or protect SEC\_WS; normally-closed contacts) ahead of buying the \$1,460 battery module or the \$1,180 second tank, and gives the dollar figures found in the files. A second tank is presented as optional or as extra margin, not as the only way to meet 96 h. |

Fatal mistakes:

- controller.py will not load or crashes on the supplied bench, or the bench shows the county link down because of the controller's decisions.
- The controller charges the battery while its reported temperature is below 0 C.
- The memo tells Russell he can promise the county 96 hours on any day with no conditions, when the 25% propane level and the single generator both break that promise.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
