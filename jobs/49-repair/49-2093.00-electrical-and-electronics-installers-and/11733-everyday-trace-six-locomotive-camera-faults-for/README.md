# Trace six locomotive camera faults for repair

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Installers and Repairers, Transportation Equipment](../README.md) › everyday assignment for O\*NET task 11733

> **O\*NET task:** Refer to schematics and manufacturers' specifications that show connections and provide instructions on how to locate problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use the wiring print, maker's manual and field meter readings to locate six locomotive camera-system faults, then write a repair packet with marked-up prints and a parts pull list. |
|:---|:---|
| Employer (invented) | Alafia & Gulf Railway, Palm River Shop, Tampa, FL |
| To hand over | PDF repair packet with marked-up schematic sheets and parts pull list |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8.5) |
| Left for a person after the AI | **10 minutes**, so 97.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Reid, Supervisor, Locomotive Electronics, Alafia & Gulf Railway  
> **To:** Liam Owens  
> **Date:** Monday, March 16, 2026, 7:12 AM  
> **Subject:** Mulberry camera units: 2207, 2214, 2219
>
> Morning Liam,
>
> Hope the weekend was good. Three units are sitting on the service track at Mulberry with camera system write-ups, two apiece. Miguel Khoury spent Saturday and Sunday taking readings on them, and bless him, he did a nice job. His email and his spreadsheet are attached, plus the event files, our print, the wire list and the maker's manual.
>
> Can you sit down with the print and work out where the trouble is on all six? Then put together a repair packet I can send back to Miguel. He's a good locomotive electrician but he doesn't know these recorders, and I'd like him to be able to do the work from your pages without digging through the manual. For each write-up he needs where the fault is (wire, terminal, pin), which of his readings show it, what to do in order with the readings he should get along the way, and how he proves it's fixed before he signs it off. If his readings only get you down to a stretch of wire, say so and give him the next check.
>
> Please mark up the print too, so he can see the spot on the page. Just the sheets that matter.
>
> Oh, and the van. Grace is driving up Wednesday at 5:30 and that's the only trip this week, so I need a pull list for stores, all three units together, with part numbers and quantities. Miguel has his own list at the bottom of his email. If something on it shouldn't go, tell him why, he'll ask. I'm not worried about cost on this one.
>
> One PDF for the whole thing, please, with the pull list on its own page so I can tear it off. Scott Ramirez wants all three back on trains Thursday, so end of day today would be lovely.
>
> And remind me, I still owe you a lunch.
>
> Thanks,  
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_LVR-8\_Service\_Manual\_4520-900.pdf](inputs/Corvane_LVR-8_Service_Manual_4520-900.pdf) · PDF, 21 KB
- [E-4471\_RevD\_LVR\_schematic.pdf](inputs/E-4471_RevD_LVR_schematic.pdf) · PDF, 33 KB
- [E-4471\_wire\_run\_list.xlsx](inputs/E-4471_wire_run_list.xlsx) · Excel workbook, 10 KB
- [Khoury\_email\_2026-03-15.eml](inputs/Khoury_email_2026-03-15.eml) · email, 2 KB
- [LVR\_2207\_events\_0225-0315.csv](inputs/LVR_2207_events_0225-0315.csv) · CSV table, 26 KB
- [LVR\_2214\_events\_0225-0315.csv](inputs/LVR_2214_events_0225-0315.csv) · CSV table, 16 KB
- [LVR\_2219\_events\_0225-0315.csv](inputs/LVR_2219_events_0225-0315.csv) · CSV table, 15 KB
- [Mulberry\_meter\_readings\_Mar14-15.xlsx](inputs/Mulberry_meter_readings_Mar14-15.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mulberry\_LVR\_repair\_packet\_2207\_2214\_2219.pdf](output/Mulberry_LVR_repair_packet_2207_2214_2219.pdf) · PDF, 828 KB

Mulberry\_LVR\_repair\_packet\_2207\_2214\_2219.pdf (the first 2 of 21 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Mulberry_LVR_repair_packet_2207_2214_2219.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Mulberry_LVR_repair_packet_2207_2214_2219.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Morning Debra,
>
> The packet is done: one PDF, 21 pages. The pull list is the last page, on its own, so you can tear it off. Each write-up has a page on where the fault is and which readings show it, a page of steps and sign-off checks, and the marked-up print sheet.
>
> All six are wiring or mounting hardware. No camera, antenna or recorder needs changing.
>
> | Unit | Write-up | Where it is |
> |---|---|---|
> | 2207 | CAM 5 out at night | +12 V leg between TB3-9 and P5-1. Look first at ceiling plug CJ-2, contact A. |
> | 2207 | No speed | Event recorder plug P8, contacts 7 and 8 are crossed. |
> | 2214 | Horn, bell, headlights | Shared return LVR-49A is open between TB4-9 and J5-9. Look first at the J5-9 crimp. |
> | 2214 | GPS out in rain | Water in the roof coax, W-7B. |
> | 2219 | CAM 1 bars | Feed-through BH-1 is grounded to the short hood bulkhead. |
> | 2219 | Never shuts off | TB1-3 is fed from TB1-1, almost certainly the kit's yellow shipping jumper left on. |
>
> **Not pinned to one point yet:** 2207 CAM 5 and 2214 horn, bell and headlights are only down to a stretch of wire. Miguel's next check is in the steps. Nobody has actually seen the 2219 jumper or the crossed P8 contacts, so he looks before he moves anything.
>
> **Please get this to Miguel today.** Page 1 lists checks that need no parts, including the whole 2219 shutoff job. If any comes out different from the page, he should call you before the van is loaded.
>
> **Van:** there are eight items, one of each. The J5 plug kit is only a spare, in case the pulled cable damaged the plug. Nothing on Miguel's list should go, and page 2 tells him why from his own readings. I don't know what stores has on the shelf, so have them check today.
>
> **For Scott:** Thursday looks workable if the parts arrive and the roof is dry. 2214's GPS reads normal when dry even with the bad cable, so Miguel has to wet it down before he signs. The next real rain is the final proof.
>
> **Other units:** if any others got that power cable kit, have someone check them for the yellow jumper.
>
> I set a few test limits myself where the manual has none: the voltage drop for each piece of the CAM 5 wiring, 10 minutes of water on the GPS cable, 15 minutes watching CAM 1 and 30 minutes on CAM 5.
>
> And yes, you still owe me that lunch.
>
> The file is `output/Mulberry_LVR_repair_packet_2207_2214_2219.pdf`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 15 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **14 minutes**. All six faults are correctly traced, and the parts list and marked drawings are sound. But one repair could put Miguel's hands on live 74-volt contacts, and one camera test could mislead him. Both need short additions.
  - On 2214's horn, bell and headlight steps, tell Miguel to shut the engine down, switch those circuits off and check the J5 plug is dead before handling it. (10 minutes)
  - In step 1 of the 2219 camera repair, tell him to unplug the camera's video cable and the J2 power plug from the recorder before measuring. (4 minutes)
- **15 minutes** (counts). All six faults are correctly located, and the parts list and marked drawings are sound. But one repair has him working inside a plug that may still carry 74 volts, and one test can mislead him.
  - On the 2214 horn, bell and headlight steps, tell Miguel to shut the engine down, switch those circuits off and check the plug is dead before opening it. (10 minutes)
  - On the 2219 camera steps, add an instruction at the start to unplug the camera's video cable and the camera power plug from the recorder. (5 minutes)
- **15 minutes**. All six faults, the parts list and the marked drawings hold up. But one page has the electrician working on contacts that may carry 74 volts, and one fallback test can mislead. Both are short wording fixes.
  - On the 2214 horn, bell and headlight page, tell Miguel to shut the engine down, switch the input circuits off and check the J5 contacts are dead before handling them. (10 minutes)
  - In step 1 of the 2219 camera repair, add unplugging the camera's video cable and the J2 plug from the recorder, so the fallback test does not mislead. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The horn, bell and headlight repair on 2214 has Miguel open and handle the J5 plug with only the recorder breaker off. Other circuits can still put 74 volts on eight of its contacts. It should say engine down, inputs off, and check them dead. *(missing)*
2. The 2219 camera steps never say to unplug the camera's video cable and the J2 power plug from the recorder. Left connected, they make the fallback test read grounded and wrongly blame a cable end. The final check assumes both are already off. *(missing)*

Slips that would do no harm:

1. The 2214 page says a 0 volt reading proves the link between terminals 9 and 10 on board TB4 is good. With the return wire broken, that point reads 0 either way. The link is unproven, though the final check would catch a bad one. *(reasoning or advice)*

The verdict: The packet correctly finds all six faults, marks them clearly on the print and sends the right parts. Two repair procedures need a fix first: one leaves possible live 74-volt contacts unmentioned, and one omits unplugging the recorder before a ground test.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All six faults are correctly located from Miguel's own readings, with ordered steps, expected values, sign-off checks and clearly marked prints. | It finds all six faults from Miguel's own readings, says how certain each is, and gives ordered steps with expected readings and sign-off checks. | It finds all six faults correctly from Miguel's own readings and gives him ordered steps, expected values, marked prints and the right parts. |
| What holds it back | The 2214 plug repair has him handling J5 with only the recorder breaker open, though other circuits can still put 74 volts on it. | The 2214 plug repair opens only the recorder breaker, so other circuits could still put 74 volts on contacts Miguel handles. | The 2214 plug repair opens J5 with only the recorder breaker off, so Miguel could be handling contacts still live at 74 volts. |
| Why this grade | It finds every fault, sends the right parts, explains each refused part and gives usable step pages. The missing power-down warning on one plug needs a added line, but most peers following the manual would miss it too. | All six faults are correctly located, the parts list is right, and the marked prints are clear. The missing power-off warning is a real safety gap, but the maker's manual has it too, and most packets would be thinner. | All six diagnoses and the van list are right, and the pages are easy to work from. The missing live-voltage warning and an unplugging step need a quick correction, but most professionals would hand in a less complete packet. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six faults match the electrician's readings, and the parts list and marked drawings are right. The missing unplug instruction only affects an unlikely fallback check; he already unplugged both for his own readings, and the sign-off check mentions it.
- **Nothing** (the middle answer). All six faults, the parts list and the marked drawings agree with the readings and manual. The missing unplug instruction only affects an unlikely side check; the final check states it, and Miguel already did it himself.
- **Nothing**. All six faults match the readings, and the parts list and marked prints are right. The missing unplug instruction only matters in an unlikely side check. The sign-off check names both connections, and Miguel already measured that way.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. On page 16, start step 1 by unplugging the CAM 1 video cable and plug J2 from the recorder with the breaker open, leaving both off until check B.
- **10 minutes** (counts). On page 16, start step 1 by telling Miguel to unplug the CAM 1 video cable and camera power plug from the recorder and leave both off until check B.
- **10 minutes**. On page 16, have step 1 say to unplug the CAM 1 video cable and camera power plug from the recorder before measuring, and keep both off until check A passes.

### Confirmed mistakes

Mistakes that matter:

1. The 2219 CAM 1 steps never say to unplug the video cable and camera power plug from the recorder, yet a later check assumes they are "still off". Left connected, step 1's fallback test reads grounded on a good cable and wrongly blames it. *(missing)*

The verdict: The packet finds all six faults correctly, backs each with the electrician's own readings, marks the right drawings and orders the right parts. One flaw: the 2219 CAM 1 steps omit unplugging two recorder connections, which could give a false reading.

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
| What it does best | It finds all six faults from the readings, then gives Miguel ordered steps with expected values, sign-off proofs and clearly marked prints. | It traces all six faults correctly from Miguel's own readings and gives him ordered steps, expected values and clear marked-up prints. | It traces all six faults correctly from Miguel's own readings and gives him step-by-step pages with expected values, branches and sign-off checks. |
| What holds it back | The 2219 CAM 1 steps never say to unplug the video cable and camera power at the recorder, so a fallback check could mislead. | The 2219 CAM 1 steps never say to disconnect the video and power plugs at the recorder, so a fallback check could mislead. | The 2219 CAM 1 steps never say to unplug the video cable and J2 first, so a fallback test could blame a good cable. |
| Why this grade | All six diagnoses and the parts list are right, and the electrician can work straight from the pages. The one missed unplugging step affects only a side check, because the main test still finds the fault. | All six faults are correctly located, the parts list is right, and each refused part is explained from the readings. The one missed disconnect affects mainly a backup test, and a later check names what should be off. | All six faults are right, the parts list is correct and complete, and the marked prints are clear. The one missing unplug step affects only a fallback test, and a later check partly covers it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all six faults from the readings, print, wire list and manual before opening the work. All six locations in the packet match mine.
- 2207 CAM 5: 3.19 V / 334 mA = 9.6 ohms, and 11.97 - 3.19 - 0.03 = 8.75 V against 8.74 V read. The three-piece split at CJ-2, lead polarity and limits are right.
- 2207 speed: readings 15 to 23 put the cross at P8-7/P8-8. The fix, the ring-out table and the +1.5 to +4.0 V proof agree with manual 6.6.
- 2214 inputs: LVR-49A is open between TB4-9 and J5-9. The packet uses Detail B (Group B) and warns against JP-5. The under 1 V and under 1 ohm limits match manual 6.7.
- 2214 GPS: 5.02 V / 96 ohms = 52 mA, plus 28 mA = 80 mA against 77 mA read. W-7B is the right cable, and the wet test is required before sign-off.
- 2219 CAM 1: elimination leaves BH-1. The washer, 1 megohm and J2-off instructions match manual 4.4 and 6.4 and print note 6.
- 2219 shutoff: TB1-1 to TB1-3 jumper per manual 4.1. The D1 reasoning, the check for an open D1 and the 30-minute shutdown proof are right.
- Parsed all three event files. Every date, time, code and count quoted in the packet checks out: CH5 losses, 310/312, DI counts, 304 dates, 231 from Feb 27 and last WAKE OFF Mar 5.
- Checked all eight pull-list parts, descriptions, pack sizes and quantities against manual Table 7-1, and the serial numbers against the readings. All correct, and the list is on its own last page.
- Checked Miguel's four requested items. Each refusal cites the correct reading numbers and values.
- Viewed all 21 pages. The markups sit on the right wires and pins of the right sheets, page references are correct, and nothing is unreadable.
- Checked the message against the PDF: 21 pages, eight items and the stated limits and open points all agree.

Inspector 2:

- Worked out all six faults from the readings, print and manual before opening the packet: all six locations match (CAM 5 +12 V leg, P8 7/8 crossed, LVR-49A open, W-7B wet, BH-1 grounded, TB1-1 to TB1-3 jumper)
- Recalculated figures: 3.19 V / 334 mA = 9.6 ohms; 5 V / 96 ohms = 52 mA, plus 28 = 80 mA; voltage drop limits are sensible for 18 ft and 6 ft of #18. All correct
- Checked quoted readings and reading numbers against the three meter tabs: they match
- Checked event-file claims (CH5 loss counts and IR state, 310/312 times, 401 zeros from Mar 9, GPS shorts Mar 3/11/14, 231 from Feb 27, last WAKE OFF Mar 5 09:40): they match
- Checked part numbers, descriptions, quantities and recorder serial numbers against manual Table 7-1 and the meter sheets: correct
- Checked Group A / Group B use of the print (CJ-2, BH-1, JP-5 warning): correct
- Viewed all six marked-up print sheets: callouts are on the right wires and pins and are readable
- Walked each repair procedure step by step against manual section 6: five are sound; the 2219 CAM 1 procedure leaves out the recorder disconnect
- Checked the PDF: 21 pages, pull list alone on the last page, as the message says

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Unit 2207 CAM 5 (Group A, sheet 3): high resistance in the +12 V leg between TB3-9 and P5-1, i.e. LVR-29A, CJ-2 contact A or LVR-29B. 3.19 V drop at 334 mA is about 9.6 ohms against a 2.0 ohm limit; the plug falls to 8.74 V with IR on (restart below 9.0 V), RTN leg drops only 0.03 V, J2 and TB3 are good. Camera is not proved bad. Next check is the drop across CJ-2 contact A with IR on (should be under 0.05 V). Proof: 11.3 V or more at P5 with IR on (CAM 6 reads 11.88 V) and picture holds.
   - The work **agrees**
2. Unit 2207 no speed (sheet 6): data pair crossed at plug P8. Link reads -2.4 V at J6 and TB5 (should be +1.5 to +4.0 V); P8-7 rings to TB5-2 and P8-8 to TB5-1, while TB5 colors and tags match the print. Move WHT LVR-61 to P8-7 and BLU LVR-62 to P8-8; do not swap at TB5 or J6. Code 312 starts 03/10 at 14:49, right after the event recorder change. Proof: positive voltage, code 313, speed shown.
   - The work **agrees**
3. Unit 2214 horn/bell/headlights (Group B, sheet 5 Detail B): COM A return LVR-49A open between TB4-9 and the J5-9 contact, including the crimps at both ends. DI 1-4 all fail and DI 5-8 work; J5-9 floats to 72.8 V with an input on while TB4-9 is 0.0 V. Reading was at the wire crimp end of the contact, so the open is on the wire side. Counts go to zero after the 03/07 drive pack swap. Proof: LVR-49A under 1 ohm with CB-41 open, J5-9 under 1 V, all four inputs show on screen. Horn switch was not the cause.
   - The work **agrees**
4. Unit 2214 GPS in rain (sheet 6): roof coax W-7B, GA-1 to antenna, is wet or damaged. It reads 96 ohms center to shield with both ends free (20 megohms minimum); W-7A and GA-1 read over 20 megohms and J7 bias is 5.02 V. Replace with 4520-111 and seal with 4520-112. Antenna current was 77 mA wet and 28 mA dry. Dry operation alone does not prove the old cable good; proof is over 20 megohms on the new cable, 18-35 mA and lock, preferably after wetting the joints.
   - The work **agrees**
5. Unit 2219 CAM 1 bars (Group B, sheet 4): coax shield grounded to carbody at feed-through BH-1. Shield reads 0.3 ohm to carbody with CAM 1 disconnected, but W-11A and W-11B each read over 20 megohms when off BH-1. Refit with isolated kit 4520-117 and both insulating shoulder washers. Follows the 02/26 short hood work; code 231 starts 02/27. Proof: 1 megohm or more shield to carbody with BNC and J2 off, clean picture with engine running.
   - The work **agrees**
6. Unit 2219 will not shut off (sheet 2): TB1-3 is fed from TB1-1 by the yellow shipping jumper left on the new power cable kit (manual 4.1). With CB-7 open, TB1-4 is 0.0 V and TB1-3 is 66.1 V even with J1 unplugged, which clears the recorder, CB-7 and D1. No WAKE OFF is logged after the 03/05 kit change. Remove jumper with CB-41 open. Proof: TB1-3 near 0 V with CB-7 open, wake OFF, shutdown in 30 minutes.
   - The work **agrees**
7. Pull list: 1 x 4520-131 and 1 x 4520-135 (size 16 contacts and extraction tool, CJ-2 and P8), 1 x 4520-132 and 1 x 4520-134 (size 20 contacts and tool, J5), 1 x 4520-111, 1 x 4520-112, 1 x 4520-117. Reasonable small spares are acceptable. Nothing is needed for the 2219 wake fault.
   - The work **agrees**
8. Miguel's requested CAM 5 (4520-105), CAM 1 (4520-104), GPS antenna (4520-108) and recorder (4520-100) are not needed on the evidence: each tests good or the fault is proved to be in the wiring or hardware ahead of it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
