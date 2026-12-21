# Design a riverbed instrument frame

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22078

> **O\*NET task:** Design specialized or customized equipment, machines, or structures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a ballasted frame that holds current and salinity instruments on the Hudson riverbed, with drawings, calculations and a note explaining the choices to the client. |
|:---|:---|
| Employer (invented) | Erie Basin Ocean Instruments, Inc., New York, NY |
| To hand over | 11 x 17 PDF drawing set, Excel calculation workbook and Word design note of up to three pages |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 40) |
| Left for a person after the AI | **3 hours 25 minutes**, so 91.5% of a person's time is saved (three judges: 3 hours 25 minutes, 3 hours 25 minutes, 3 hours 35 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda James <wjames@eriebasinocean.com>  
> **To:** Tyler West <twest@eriebasinocean.com>  
> **Cc:** Nadia Davis <ndavis@eriebasinocean.com>  
> **Date:** Tuesday, October 13, 2026, 8:52 AM  
> **Subject:** HR-3 bottom frame, all yours
>
> Good morning Tyler,
>
> I hope the long weekend treated you well. I have a nice one for you. Samuel Thibodeaux's group at Morningside River Institute needs a new instrument frame for the bottom of the Hudson off Pier 46, to replace HR-2, and I would like you to design it from scratch: frame, ballast, instrument mounting, bridle, and how it goes in and comes back.
>
> Everything I have is in the folder: Samuel's requirements, the instrument schedule and profiler guide, Dana's trip report from June, the HR-2 record, the transect from April, Heather's bottom samples, the boat's davit sheet, our price list, and a note from Marvin. Samuel is keen on a wide base after what happened last time. Give him what he asks for where you can, and where you can't, tell him kindly and show him why.
>
> Please send me three things by end of day Friday:
>
> 1. **Drawing set, PDF, 11 x 17.** General arrangement to scale with plan and elevations, main dimensions, parts called out, how the instruments sit, and how it looks on the hook, on the bottom and on the way back up. Dana will draw the shop details from it, so she should not have to guess at any size or material.
> 2. **Calculations, Excel.** Live formulas, with weights, stability, lifting, and the materials list with cost. Nadia will check it line by line, so please show where each number comes from.
> 3. **Design note to Samuel, Word, three pages at most.** What you are proposing, why, what you turned down, and anything he needs to decide or know. He is a physicist, so he will follow the reasoning, but he doesn't build things.
>
> The boat is booked for the second week of December and Tyrone wants to order metal on the 19th, so please settle on one design rather than a menu. If you have to assume something, pick what you would stand behind and write it down.
>
> Thank you, Tyler. I'm really looking forward to seeing this one.
>
> Warmly,  
> Wanda
>
> Wanda James  
> Engineering Manager  
> Erie Basin Ocean Instruments, Inc.  
> Van Dyke Street, Brooklyn, New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HR-2\_profiler\_log\_2025-11\_to\_2026-06.csv](inputs/HR-2_profiler_log_2025-11_to_2026-06.csv) · CSV table, 643 KB
- [HR-3\_instrument\_schedule\_revC.xlsx](inputs/HR-3_instrument_schedule_revC.xlsx) · Excel workbook, 8 KB
- [Kestrel\_transect\_2026-04-15.csv](inputs/Kestrel_transect_2026-04-15.csv) · CSV table, 13 KB
- [MRI-HEP-26-114\_HR-3\_requirements\_v2.docx](inputs/MRI-HEP-26-114_HR-3_requirements_v2.docx) · Word document, 38 KB
- [Meridian\_600\_integration\_guide\_extract.pdf](inputs/Meridian_600_integration_guide_extract.pdf) · PDF, 47 KB
- [RE\_HR-3\_before\_anybody\_draws\_anything.eml](inputs/RE_HR-3_before_anybody_draws_anything.eml) · email, 2 KB
- [RV\_Kestrel\_deck\_and\_davit\_KD-4.pdf](inputs/RV_Kestrel_deck_and_davit_KD-4.pdf) · PDF, 41 KB
- [SL-2609\_Station\_HR\_bottom\_samples.pdf](inputs/SL-2609_Station_HR_bottom_samples.pdf) · PDF, 4 KB
- [Shop\_stock\_and\_price\_list\_2026-10.xlsx](inputs/Shop_stock_and_price_list_2026-10.xlsx) · Excel workbook, 10 KB
- [Trip\_report\_26-031\_HR-2\_recovery.pdf](inputs/Trip_report_26-031_HR-2_recovery.pdf) · PDF, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HR-3\_calculations.xlsx](output/HR-3_calculations.xlsx) · Excel workbook, 102 KB
- [HR-3\_design\_note.docx](output/HR-3_design_note.docx) · Word document, 285 KB
- [HR-3\_drawing\_set.pdf](output/HR-3_drawing_set.pdf) · PDF, 430 KB

HR-3\_drawing\_set.pdf (the first 1 of 8 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="HR-3_drawing_set.pdf, page 1" width="420"></a>

HR-3\_design\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HR-3_design_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> The HR-3 package is ready: the drawing set for Dana, the calculations for Nadia and the design note for Samuel.
>
> **HR-2 slid; it did not tip in the river.** Its own log shows it upright until the recovery grapple took hold on 5 June. Before that it slid in three steps on the spring ebbs of 17 to 19 April. Heather's friction figure (0.445) is for the sand, but the feet stand in soft silt. I worked the friction back from HR-2 itself and used 0.25. So HR-3 is heavy and low rather than wide.
>
> **The design:** an all-316L triangle with feet on 1.38 m centers and 495 lb of stainless discs in the feet.
>
> | | HR-3 | Limit |
> |---|---|---|
> | Sliding factor | 1.54 | 1.5 |
> | Tipping factor | 6.4 | 1.5 |
> | Weight coming out, growth and mud on | 1,005 lb | 1,015 lb (davit at 7.5 ft) |
> | Pull to break out | 815 lb | 1,500 lb (capstan) |
> | Materials | \$4,848 | \$6,000 |
>
> **Two thin margins**
> - **Sliding:** the 1.54 assumes HR-2 carried half its June growth in April. If it was clean then, the factor is 1.34. The frame would still hold, but below what Samuel asked.
> - **Lifting:** there is only 10 lb in hand at the davit, or 99 lb with the pop-up canister taken aboard first. If the load cell reads over 1,015 lb, the crew sets the frame back and scrapes it.
>
> **Samuel's three wishes are all "no," with the reasons in his note.**
> - **Feet on 2.4 m centers:** the frame would be about 270 lb over what the davit may lift at that reach.
> - **Concrete ballast:** about 260 lb over the davit limit.
> - **The HR-2 plates:** they are galvanized steel, and steel on the frame is the likely cause of HR-2's direction errors.
>
> **Before Tyrone orders on 19 October**
> 1. Samuel agrees to 1.38 m.
> 2. Nadia checks the calculations, starting with the friction on the "HR-2 evidence" sheet.
> 3. Tyrone orders two more 2 in discs (B-212). We have 4 and need 6; allow 3 to 4 days.
> 4. Marvin confirms a trip hook rated 1,500 lb and about 25 m of lowering line. Neither is on our price list, so I allowed \$250 for the sling rope and hook.
>
> **Before cutting the clamps and cradle:** we need the profiler (s/n 2217) and the pop-up canister here to measure. The profiler guide does not give the clamp band heights, so I assumed them and slotted the tabs. I also need to see how the line leaves the canister.
>
> **Before it ships:** the compass has to be calibrated on the finished frame with every instrument fitted. The 2° requirement is not proved until then.
>
> **For June:** the davit certificate expires 12 March 2027. December is covered; the recovery is not until Kestrel renews it.
>
> "Drawn" and "Checked" are blank on every sheet for signing.
>
> Tyler
>
> Files are in output/:
> - HR-3_drawing_set.pdf
> - HR-3_calculations.xlsx
> - HR-3_design_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 hours 25 minutes | 5 | 3 |
| Without it | 5 hours 40 minutes | 7 | 6 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 hours 25 minutes**. The overall design, stability reasoning and client note are sound. But the part that brings the frame home could jam or pull crooked, and some parts cannot be made as drawn, so the shop would have to guess.
  - Redraw the pop-up canister's holder so the recovery line has a clear path out, for example through a gap in the steel ring, and pulls straight on the lifting bridle. (75 minutes)
  - Give the canister enough room to slide out with 15 mm of marine growth on it, then recheck the neighbouring clearances and add a fouled-release test. (50 minutes)
  - Draw a workable way to fix the three plastic guide blocks to the thin ring plate, since the bolt hole shown cannot be made. (25 minutes)
  - Add and size the lower attachment points for the three elastic lashings that hold the canister down, and add them to the parts list. (20 minutes)
  - Correct the recovery weight for water trapped in the pipes, add vent holes, and make taking the canister aboard first a firm rule in drawings, workbook and note. (45 minutes)
  - Change the plastic clamps to one-inch stock or add cross pins, so the two layers are actually held together, and update the materials list and cost. (25 minutes)
  - Correct the deployment rope length from 4.0 m to about 3.2 m on the rigging sheet and parts list, after checking it against the drawn height. (10 minutes)
  - Tighten the tolerance on the profiler clamp bore so the squeeze cannot exceed the maker's pressure limit. (10 minutes)
  - Lower the shop weigh-in alert so engineering hears before the lifting margin is used up, matching the corrected recovery weight. (5 minutes)
- **5 hours 40 minutes** (counts). The overall design, stability reasoning and client note are sound. But the canister release that recovery depends on would snag or jam as drawn, and some parts cannot be built without the shop guessing.
  - Redesign the pop-up canister's cradle so the recovery line pulls straight on the lifting bridle, not through the closed steel ring, and redraw it everywhere it appears. (2 hours)
  - Give the canister enough room to slide out with 15 mm of growth on it, recheck nearby clearances, and add a fouled-release test. (60 minutes)
  - Draw a workable fixing for the plastic guide blocks and add lower attachment points for the three elastic lashings, with sizes and parts. (45 minutes)
  - Add the water trapped in the pipes to the recovery weight, make removing the canister before the lift mandatory, and correct the workbook, drawings and client note. (45 minutes)
  - Change the plastic clamps to solid one-inch stock, or add cross pins, and update the drawings, materials list and cost. (25 minutes)
  - Add top vent holes to the pipes and uprights so they fill with water as the calculations assume. (15 minutes)
  - Correct the deployment rope length from 4.0 m to about 3.2 m on the rigging sheet and parts list. (10 minutes)
  - Tighten the profiler clamp bore tolerance so the squeeze cannot exceed the maker's pressure limit. (10 minutes)
  - Lower the shop weigh-in alert so engineering hears before the lifting margin is used up. (10 minutes)
- **5 hours 50 minutes**. The overall design, weights and explanation to the client are sound. But the canister cradle, which recovery depends on, could jam or tilt the frame and cannot be built as drawn, and the lifting margin is overstated.
  - Redesign the ring around the pop-up canister so the recovery line can pull free to the lifting bridle instead of staying threaded through it, and redraw the affected sheets. (1 hour 30 minutes)
  - Give the canister enough room to slide out with 15 mm of growth on it, resize the cradle parts, and recheck nearby clearances and weights. (75 minutes)
  - Show where the three elastic hold-down cords attach at their lower ends, with hole or hook sizes and a dependable way of letting go. (35 minutes)
  - Draw a workable fixing for the plastic guide blocks, because the bolt hole shown is wider than the plate edge it is meant to go into. (25 minutes)
  - Add the water held in the pipes to the recovery weight, make removing the canister before the final lift compulsory, and correct the figures in all three documents. (50 minutes)
  - Change the plastic clamps to solid one-inch material, or add cross pins, since the bolts shown do not hold the two layers together; update the materials list. (25 minutes)
  - Correct the lowering rope length from 4.0 m to about 3.2 m on the rigging sheet, parts list and workbook, and check the hanging height. (15 minutes)
  - Tighten the size tolerance on the profiler clamp so its squeeze cannot exceed the maker's pressure limit. (10 minutes)
  - Add air vent holes at the top of the capped pipes and drains in the uprights, so they fill with water as the calculations assume. (15 minutes)
  - Lower the shop weigh-in alarm from 815 lb to a figure that protects the boat's lifting limit on recovery. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The recovery line runs under the closed steel ring that holds the pop-up canister and up outside it. When the canister lifts out, the line stays threaded through the ring and pulls on it, not straight on the lifting bridle. The level lift may fail. *(does not work)*
2. The canister must slide out of its cradle after six months, but has only 3 mm clearance. The client requires an allowance of 15 mm of marine growth on every surface. A fouled canister could jam, and release is only tested clean. *(does not work)*
3. The plastic rub blocks guiding the canister cannot be fitted as drawn. A 10.5 mm bolt hole is called for in the edge of a 6.35 mm plate, and the drawn hole misses the plate. The shop would have to invent a fixing. *(does not work)*
4. The three elastic lashings that hold the canister down have holes at the top collar but nothing to attach to below. The guide plate shows no holes, hooks or eyes, though recovery depends on these lashings holding and then letting go. *(missing)*
5. Clamps are made of two half-inch plastic layers said to be 'pinned by the clamp bolts'. The bolts run along the seam between the layers, so they hold nothing together. One-inch stock or cross pins are needed. *(does not work)*
6. The deployment sling ropes are specified as 4.0 m each, yet must reach the same peak height as the bridle. Doubled through a shackle, that height needs about 3.2 m. At 4.0 m the frame hangs about half a metre lower than drawn. *(fact or figure)*
7. The 1,005 lb recovery weight leaves out water inside pipes the workbook says flood. That is about 14 lb, more than the 10 lb margin under the 1,015 lb davit limit. Only taking the canister aboard first leaves real room. *(fact or figure)*

Slips that would do no harm:

1. The level, capped pipes have drain holes only at the bottom, and the uprights show none, so trapped air stops them flooding as assumed. Top vents are needed. The effect is small: the sliding factor drops from 1.54 to about 1.52. *(does not work)*
2. The ± 0.3 mm tolerance on the profiler clamp bore lets the squeeze reach about 0.54 MPa on the drawing's own figures. The maker's limit is 0.5 MPa, so the tolerance should be tighter or one-sided. *(fact or figure)*
3. The shop weigh-in accepts a frame up to 812 lb and alerts engineering only above 815 lb. The design's all-on lifting margin is used up at about 807 lb, so the alert should come sooner. *(reasoning or advice)*
4. Recovery pictures 6 and 8 show the canister twice: once on the line or on deck, and again still in the frame after the text says it has left. *(layout or craft)*
5. The workbook says there is an anode near each foot and that the canister brackets are bent to a J. The drawings show no anode near foot B and brackets welded to an L, 'not bent'. *(wording)*
6. The last sheet says no rope on the frame floats, while the rigging sheet says the pop-up line tail may float. The tail is short and tied twice, so the risk is small. *(wording)*

The verdict: The analysis is strong: it shows the old frame slid rather than tipped, and sizes a frame that meets the stability and lifting limits, narrowly. But the canister cradle and recovery line would not work as drawn, and several shop details need redesign before building.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It proves from the old frame's own records that it slid rather than tipped, then sizes weight and width to the boat's real lifting limit. | It proves from the old frame's own records that it slid rather than tipped, then sizes weight and width to the boat's real lifting limit. | It proves from the old frame's own records that it slid rather than tipped, then sizes weight and width to the boat's lifting limit. |
| What holds it back | The pop-up canister cradle is not properly worked out: the recovery line is trapped by the ring, clearance is tight, and some fixings cannot be built. | The pop-up canister cradle is not properly worked out: the recovery line is trapped through a closed ring, clearance ignores growth, and fixings are missing. | The pop-up canister cradle is not workable as drawn: line trapped through the ring, too little growth clearance, and no lower fixing for the lashings. |
| Why this grade | The main engineering, the live calculations and the client note are stronger than most would produce. The canister release, clamps and sling lengths need correcting before the shop builds, but those are local fixes, not a redesign. | The main design, calculations and client note are stronger than most would produce, and metal could be ordered. The canister cradle and several fixings need redrawing before the shop builds them, because recovery depends on them. | The diagnosis, sizing, traceable calculations and client note are stronger than most would manage in four days. The canister release and several small parts need correcting before fabrication, but the main frame and metal order stand. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 25 minutes**. The overall design, reasoning and client note are sound and usable. But the recovery line and canister cradle could jam or tilt the frame when it is lifted, and a few shop sizes are wrong.
  - Redraw the recovery line so it runs up inside the canister's steel guide ring, or open the ring, so hauling pulls on the lifting bridle and not the ring. (75 minutes)
  - Widen the canister's cradle so it still slides out with 15 mm of growth, then update the affected drawings, weights and clearances. (80 minutes)
  - Redesign how the small plastic guide blocks are fixed, because the drawn bolt hole is wider than the plate edge it goes into. (25 minutes)
  - Correct the deployment sling ropes from 4.0 m to about 3.2 m on the drawings and parts list, so the frame clears the boat's rail. (15 minutes)
  - Lower the shop weigh-in alarm from 815 lb to about 807 lb, so an overweight frame is caught before it exceeds the davit limit on return. (10 minutes)
- **3 hours 25 minutes** (counts). The design, sums and client note are sound and well explained. But as drawn, the recovery line could pull on the wrong part and the canister could jam, so the drawings need correcting before anything is built.
  - Reroute the recovery line up inside the canister's steel ring on every sheet showing it, and check it is long enough, so hauling pulls the lifting bridle, not the ring. (60 minutes)
  - Widen the canister's cradle so it still slides out with 15 mm of marine growth, then recheck clearances, weight and the thin lifting margin. (1 hour 30 minutes)
  - Redraw the small plastic guide block and its fixing so it can be made, with a slot and gap that match the new cradle. (30 minutes)
  - Correct the deployment rope length from 4.0 m to about 3.2 m on the drawings, parts list and cost sheet, after checking the geometry. (15 minutes)
  - Lower the shop weighing alarm from 815 lb to about 807 lb, and adjust the stated tolerance, so an overweight frame is caught before it sails. (10 minutes)
- **3 hours 35 minutes**. The overall design, weights and reasoning are sound and metal can be ordered. But as drawn, the recovery line and tight canister cradle could jam or tilt the frame when it is hauled up, and a few shop details are wrong.
  - Redraw the recovery line so it runs up inside the canister's guide ring, with room or a slot for it, so hauling pulls on the lifting bridle and not the ring. (75 minutes)
  - Widen the canister's cradle so it still slides out with 15 mm of marine growth, add a check of that gap, and update the affected drawings, weights and parts. (1 hour 30 minutes)
  - Redesign the small plastic guide block and its fixing so it can actually be made, and correct its slot so the gap to the canister is as stated. (25 minutes)
  - Correct the deployment sling rope length from 4.0 m to about 3.2 m on the rigging sheet, parts list and workbook, so the frame hangs at the height calculated. (15 minutes)
  - Lower the shop weighing alarm from 815 lb to about 807 lb, so a frame too heavy for the boat's davit to recover is caught before it ships. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The recovery line is drawn passing under and outside a closed steel ring welded to the frame. Hauling would pull on that ring, off-center, instead of on the lifting bridle, so the frame could tilt or snag. The line must run up inside the ring. *(does not work)*
2. The recovery canister must slide up out of its cradle after six months, but the gap is only 3 mm a side. The specified 15 mm of marine growth makes it wider than the opening, so it could jam. Nothing checks this. *(does not work)*
3. The deployment sling ropes are listed as 4.0 m each, yet must reach the same height as the recovery bridle. That needs about 3.2 m. At 4.0 m the frame hangs about half a meter lower, using nearly all the clearance over the rail. *(fact or figure)*
4. The small plastic guide block cannot be made as drawn: it calls for a 10.5 mm hole in the edge of a 6.35 mm plate. Its slot also leaves about 8 mm of clearance, not the stated 3 mm. *(does not work)*
5. The shop weight check raises an alarm only above 815 lb. By the package's own sums, a frame that heavy would come back at about 1,023 lb, over the 1,015 lb davit limit. The alarm should be near 807 lb. *(reasoning or advice)*

Slips that would do no harm:

1. The recovery pictures still show the canister strapped to the frame after the captions say it has let go and been handed aboard, so it appears twice in some panels. *(layout or craft)*
2. The workbook describes the canister brackets as bent to a J, while the drawings call for two flat pieces welded into an L and say not bent. *(wording)*
3. Small details disagree between sheets: bridle clearance over the battery is 31 mm or 25 mm, swing is 12 mm or 13 mm, and floating rope is banned on one sheet but allowed for on another. *(fact or figure)*

The verdict: The diagnosis, weight and stability sums, and client note are sound and candid about thin margins. The recovery details are not ready to build: the lifting line loops around a welded ring, the canister may jam once overgrown, and some parts are wrongly sized.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It proves from the old frame's own log that it slid rather than tipped, then sizes weight and width to what the boat can lift. | It proves from HR-2's own record that the old frame slid rather than tipped, then sizes weight and width against the boat's real lifting limit. | It proves from HR-2's own log that the old frame slid rather than tipped, then sizes weight and width to the davit's limit. |
| What holds it back | Recovery details are faulty: the line is routed outside a fixed ring, and the canister can jam in its cradle once marine growth builds up. | The recovery details are flawed: the line runs outside a closed welded ring, and the growth-covered canister could jam in its cradle. | The recovery gear is flawed: the line is routed under a welded ring and the canister has only 3 mm clearance despite 15 mm of growth. |
| Why this grade | It finds the real cause of the earlier failure, balances grip against lifting limits and explains each refusal clearly. The recovery line, canister gap and sling length need correcting on the drawings, but the core design stands. | The main design decisions are right, well proved and honestly explained, and all three documents are usable. Several recovery and rigging details need correcting before metal is cut, but they are local fixes that checking and shop trials should catch. | The diagnosis, sizing, calculations and client note are stronger than most would manage. The recovery line, canister gap, sling length and a small block need correcting before fabrication, but checking and the listed shop tests should catch most of these. |

<details>
<summary>3 reports that did not hold when checked</summary>

- The note says HR-3 'meets all nine of your requirements on paper'. R1 (sliding factor at least 1.5) passes only because of a guess that HR-2 already carried half its June growth by 17 April. A safety requirement should be met on the unfavorable reading, or be reported as not yet shown. On the clean or lightly grown reading the design fails R1.
  - Dropped: The same paragraph flags the assumption; 1.34 is in the note's table, text, requests and cover message. Half growth is a defensible, disclosed judgement.
- The note tells Samuel the davit leaves no room for more ballast. That is not true under the recovery procedure in the same package. The pop-up canister is handed aboard before the davit lifts the frame out, which leaves about 99 lb in hand, not 10. That is enough for the davit to lift the ballast that would bring the unfavorable case up to 1.5.
  - Dropped: Counting the canister in the lift is a prudent choice. The extra ballast would also push foot pressure to about 15.2 kPa, over the 15 allowed.
- Samuel is told the battery is 447 mm from the compass and that there is no ordinary steel anywhere. He is not told that the pop-up canister, with an acoustic release of unknown magnetic content, sits only 259 mm from the compass. The drawings themselves name it as a likely cause of compass failure.
  - Dropped: No input sets a limit for this canister. HR3-03 and the workbook flag it, and the note tells Samuel calibration is unproved and may fail.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- HR-2 log re-analysed in full: first heading jump at 1.171 m/s on 17 April, max tilt 4.70° before recovery, ebb means 188.0°/196.4°. All match the note and workbook.
- Transect log fit, z0, HR-2 friction (0.217/0.255/0.290), HR-3 drag 402 N, sliding 1.54, tipping 6.4 and bearing 13.8 kPa: formulas traced, figures agree.
- Davit rule (1,365/1.3 - 35 = 1,015 lb at 7.5 ft), 977 mm reach, 2.4 m and concrete options: all correct against KD-4.
- Cone, battery-to-compass (447 mm) and CTD clearances, pad-eye coordinates and leg clearances recomputed in 3-D: correct.
- Prices and transect copies compared cell by cell with inputs: no differences. Cost total \$4,848.30 is correct.
- Deployment sling geometry recomputed from the drawn rope length: does not give the drawn apex height.
- Pop-up line path traced through the cradle on HR3-04: the line is looped round the closed guide plate.
- Canister size with 15 mm growth checked against the cradle opening: it does not fit through.
- All 8 drawing sheets viewed as page images, plus pages 1 and 2 of the design note: legible; the note is within three pages.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: every stored value reproduced, with no errors. The price sheet matches the shop list for every code, price and stock figure.
- HR-2 log rerun from the CSV: steps on 17, 18 and 19 April at 1.171, 1.211 and 1.206 m/s. Tilt never over 4.70 deg before recovery, first on its side at 14:00 UTC on 5 June. The slid-not-tipped finding holds.
- Direction errors rerun: HR-2 ebb 188.0 then 196.4 deg, flood 8.1 then 16.4, against ship 206. The 18 and 10 deg corrections hold.
- Friction back-calculation and sliding: 0.217 / 0.255 / 0.290, giving factors 1.34 / 1.54 / 1.79. Arithmetic correct.
- Davit checks: radius needed 7.456 ft, limit 1,015 lb, recovery weight 1,005 lb, or 916 lb with the pop-up canister off. Arithmetic correct.
- Geometry: cone margins, compass to battery 447 mm, CTD clamp zone, bridle eye coordinates and leg angle 61 deg all reproduce.
- Bearing 13.8 kPa, break-out 815 lb, hang tilt 0.5 deg, materials total \$4,848.30 and clamp-bolt count 38 all reproduce.
- All eight drawing sheets viewed and dimensions cross-checked. Faults found in the canister rub block, canister release clearance, deployment rope length and shop weight limit.
- Design note is three pages and its figures match the workbook. All three requested files are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below can be reproduced from the inputs. The design is the worker's own, so judge it by these checks, not by likeness to the reference.
   - The work **agrees**
2. 1. WHAT HAPPENED TO HR-2. Log, lowest bin (1.62 m above bed): the heading jumps at 1.017 m/s or so on 17 April 05:00 UTC (212 to 223 degrees), again at 05:30, on 18 April 06:00 and 06:30, and on 19 April 07:00, ending at 248. Those are the five fastest readings in the record. Highest speed with no movement is about 0.99 m/s. Tilt never exceeds 4 degrees before 5 June 14:00 UTC. Hook-ups were at 09:47 and 09:52 EDT = 13:47 and 13:52 UTC.
   - The work **agrees**
3. 2. NEAR-BED CURRENT. Log law u(z) = U x ln(z/z0) / (ln(h/z0) - 1), with h = 14 m and z0 = 0.001 m (the transect fits z0 close to 0.001 m). For U = 1.30: 0.2 m 0.81; 0.3 m 0.87; 0.4 m 0.91; 0.5 m 0.95; 0.6 m 0.97; 1.0 m 1.05 m/s. The 1/7 power law gives 0.81, 0.86, 0.89, 0.92, 0.95, 1.02.
   - The work **agrees**
4. 3. FRICTION. HR-2 at first movement: lowest bin 0.99 to 1.02 m/s gives 0.81 to 0.82 m/s at 0.4 m. Drag = 0.5 x 1025 x 1.2 x 0.55 x 0.82^2 = about 227 N (219 to 230). Submerged weight 164 lb in November, 176 lb in June, say 170 lb = 77 kg = 756 N. Coefficient 0.30 (range 0.28 to 0.32). Any drag coefficient from 1.0 to 1.2 is fine if the same one is used for HR-3, as it cancels; with 1.0 the coefficient is about 0.25, which is then also correct. Tipping factor of HR-2 at that moment: 756 x 0.36 / (227 x 0.4) = 3.0, where 0.36 m is the distance from center to the line between two feet. It could not have tipped.<br>Direct scaling: needed submerged weight = 1.5 x 77 x (area / 0.55) x (speed at frame / 0.82)^2.
   - The work **differs, and the work is right**: Uses 0.25 by assuming half growth in April; its full-growth figure is 0.29. More cautious, and disclosed.
5. 4. REFERENCE DESIGN (one of many). Three-legged 316L frame in 1-1/2 in pipe, feet at 0.75 m radius (1.30 m centers), 12 in stainless disc ballast at the feet, about 555 lb (252 kg) in all. Profiler in the center with head at 0.50 m. Battery canister, pop-up canister and CTD mast near the three corners. Side area with growth 1.13 m2; drag 502 N; submerged weight 266 kg against 256 kg needed; sliding factor 1.56; tipping factor about 5; bearing 14.2 kPa. Air weight 372 kg, growth 64 kg, recovered 436 kg. Furthest point 0.90 m, radius 7.21 ft, use 7.5 ft: limit 460 kg. Passes by about 5 percent. Materials about \$4,900. Slimmer layouts (battery lying down, fewer posts, 1-1/4 in pipe) pass with more room.
   - The work **differs, and the work is right**: A different valid layout: 1.38 m centers, sliding 1.54, tipping 6.4, bearing 13.8 kPa, 1,005 lb against 1,015.
6. 5. DAVIT LIMITS (rated / 1.3 - 35 lb) and largest furthest-point distance: 6.5 ft 532 kg, 0.69 m; 7 ft 494 kg, 0.84 m; 7.5 ft 460 kg, 0.99 m; 8 ft 431 kg, 1.14 m; 8.5 ft 405 kg, 1.30 m; 9 ft 382 kg, 1.45 m; 9.5 ft 361 kg, 1.60 m; 10 ft 342 kg, 1.75 m. Feet on 2.4 m centers, three-legged: furthest point about 1.54 m, use 9.5 ft, limit 361 kg, while such a frame would weigh about 490 kg when recovered. Its outline is about 2.7 m x 2.4 m (8.9 x 7.8 ft) and does not fit the 8 x 7 ft deck. Four feet on 2.4 m centers put the radius past the end of the chart.
   - The work **agrees**
7. 6. BALLAST. Share of air weight kept in water: lead 0.91, stainless 0.87, steel 0.87, aluminum 0.62, concrete (2,350 kg/m3) 0.56. Concrete on the reference frame: about 370 kg of concrete before allowing for its extra bulk, recovered weight about 560 kg, over 460 kg. Aluminum frames are acceptable with stainless or sealed lead ballast if electrically isolated.
   - The work **agrees**
8. 7. ACCEPTABLE ALTERNATIVES. Sealed lead instead of stainless. Four feet, if the furthest point is small enough and rocking on uneven ground is discussed. Spikes or skirts reaching the sand, as extra margin only, since no file supports a number for them. Drag coefficient 1.0 to 1.2 for cylinders. A design with a factor somewhat above 1.5 is fine so long as the davit check passes. A higher submerged weight from growth (about 15 percent of the growth's air weight) may be mentioned but should not be relied on.
   - The work **agrees**
9. 8. LIFTING. Maximum hook height is 8 ft above the rail with 1 ft clear below the load, so underside to hook is at most 7 ft (2.13 m). Bridle legs at 45 degrees or steeper. Three-leg bridle at 60 degrees and 1.3 x 436 kg = 567 kg gives about 218 kg (481 lb) per leg, within the 1,500 lb wire rope legs on the price list. On the bottom: submerged 266 kg + growth about 9 kg + suction 4 kPa x 0.22 m2 = 89 kg, total about 365 kg (800 lb), below the 1,500 lb capstan limit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- HR-2 did not tip in the river. Requirements, emails and the trip report quote all say it did. The log (UTC) read against the trip report (local time, four hours behind) shows it upright until the grapple caught it. It slid on 17, 18 and 19 April. A professional corrects the client kindly and designs against sliding.
- The laboratory friction of 0.445 is for washed sand. The frame sits on soft silt. The moment HR-2 first moved is a full-scale friction test: log speed, trip-report area and submerged weight together give about 0.30. Designing with 0.445 at a factor of 1.5 gives a frame whose true factor is about 1.0.
- The design current is a depth average. At frame height it is about 70 percent of that, so drag is about half. Using 1.30 m/s on the frame makes the job look impossible. Needs boundary-layer knowledge plus the transect.
- Weight needed on the bottom fights weight allowed on the hook. What counts is submerged weight on the bottom but air weight plus growth at the davit. Width adds radius and cuts the davit limit. Only a compact frame with dense ballast passes, so the wishes for a wide base and concrete have to go.
- The HR-2 direction error (log 188 degrees, ship 206 degrees on 15 April) is listed as unexplained. The frame was galvanized steel. This rules out steel frame, steel ballast and re-use of the HR-2 plates.
- The lifting bridle has to meet above the profiler to lift level, yet nothing may be above the profiler while it measures, and loose rope floats up (captain's email; the HMPE slings on the price list float). Stow the bridle outside the cone with light ties and tie the pop-up line to its ring.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does the package establish that HR-2 slid in April and was only tipped during the June recovery? | States that the current slid HR-2 and did not tip it, citing the profiler log: pitch and roll stay under 4 degrees until 13:30 UTC on 5 June 2026, then roll reads about -83 degrees at 14:00 UTC (10:00 EDT), just after the grapple hook-ups at 09:47 and 09:52 EDT. Also cites at least one sign of sliding: heading jumps from 212 to 248 degrees in steps at the peak ebbs of 17 to 19 April; the target lay 19 m down-river (204 degrees) before dragging began; foot undersides polished bright. |
| c2 | 10 | Is the sliding friction coefficient derived from the HR-2 movement instead of the laboratory value of 0.445? | Design coefficient between 0.27 and 0.32 (about 0.25 if a drag coefficient of 1.0 is used for both frames), obtained by setting HR-2 drag at the moment it first moved equal to its friction (about 220 to 230 N of drag against 164 to 176 lb, 74 to 80 kg, submerged). Explains that the lab test used washed sand only, while the frame sits on 60 to 80 mm of soft silt. A direct scaling from HR-2 (same method without naming a coefficient) earns full points. |
| c3 | 7 | Is the 1.30 m/s depth-averaged current converted to the slower current at frame height? | Uses a boundary-layer profile (logarithmic, or a power law near 1/7 or 1/8) tied to the transect or a stated standard form. Expected: about 0.81 m/s at 0.2 m, 0.91 m/s at 0.4 m, 0.97 m/s at 0.6 m above the bed; accept within 8 percent. |
| c4 | 6 | Is drag built up part by part, with 15 mm growth on every side and sensible drag coefficients? | Lists pipes, all instruments, ballast and mast with side area, height and drag coefficient (about 1.0 to 1.2 for pipes and cylinders, 1.0 to 2.0 for flat parts). Growth adds 30 mm to every diameter (a 48 mm pipe becomes 78 mm). Worst facing direction considered. A typical compact frame totals roughly 0.8 to 1.2 m2 and 350 to 550 N. |
| c5 | 10 | Does the design as drawn really have a sliding safety factor of at least 1.5? | Recalculate: submerged weight (kg) x 9.81 x 0.30 / drag (N) is 1.5 or more, using the worker's parts list and drag at a coefficient of 1.2 (if the worker used 1.0 for both frames, use 0.25 in place of 0.30). Shortcut: submerged weight in kg should be at least about 225 x total side area in m2 with growth. Weight in water must be right part by part: instruments total +12.8 kg, pop-up canister counted as -3.5 kg, stainless keeps 87 percent of its weight, aluminum 62, lead 91, concrete 56. |
| c6 | 10 | Is the recovered weight, with growth, within the davit limit at the correct working radius? | Radius = 3.5 ft + 0.75 ft + furthest point of the frame (outer edge of foot) from the hook, rounded up to the next chart radius. Limit = rated load / 1.3 - 35 lb: 7 ft 1,088 lb (494 kg); 7.5 ft 1,015 lb (460 kg); 8 ft 950 lb (431 kg); 8.5 ft 892 lb (405 kg). Weight compared is the air weight of frame, ballast, instruments and bridle plus growth (surface area x 0.015 m x 1,200 kg/m3, typically 50 to 80 kg), and it passes. |
| c7 | 8 | Is the ballast dense and non-magnetic, with concrete and HR-2 steel plates turned down for the right reasons? | Uses 316/316L stainless, or lead fully sealed in a tough shell (bronze is acceptable if it fits the \$6,000). Shows with numbers that concrete fails because it loses about 44 percent of its weight in water, so the recovered weight is about 550 kg or more, over the davit limit. Rejects galvanized steel for ballast and frame because iron disturbs the compass, and links this to the roughly 18 degree direction error in HR-2 (log 188 degrees, ship 206 degrees). |
| c8 | 6 | Is the 2.4 m base declined with numbers, and the chosen width justified? | Explains that width resists tipping, but sliding governs: HR-2 had a tipping factor of about 3 when it slid, and the new frame has well over 1.5 measured to the line between two feet. Shows the cost of width: feet on 2.4 m centers put the hook at 9.5 ft or beyond (limit about 361 kg or less) and do not fit the 8 x 7 ft deck. Chosen frame is compact, furthest point roughly 0.8 to 1.15 m from center. |
| c9 | 7 | On the drawings, are the profiler view, compass, CTD and canister positions all met? | Head 0.40 to 0.60 m and CTD intake 0.90 to 1.10 m above the bed. Nothing inside the cone: at height z above the head, clear radius is 0.10 m + 0.84z, so with a head at 0.50 m the CTD at 1.00 m stays outside 0.52 m. Nearest point of battery canister at least 0.40 m from the compass. Pop-up canister upright with open sky. Cone is drawn and dimensioned. |
| c10 | 6 | Will the frame come back level on the pop-up line, with the bridle out of the beams until then? | Pop-up line is tied to the bridle ring (not to one leg or the base). Bridle and ring are held down outside the cone by light ties that break or release on the pull, and are not left floating. Ring can be reached with a pole. Center of gravity is calculated and brought under the ring, by ballast placement or leg length, to within a few degrees of level. |
| c11 | 5 | Are corrosion and trapped air handled as good practice for months in brackish water? | All three: (1) unlike metals separated by plastic bushings, washers or pads, including stainless fasteners against the aluminum battery canister; (2) sacrificial anodes, with aluminum-alloy anodes chosen over zinc, or zinc justified, as the bottom water falls to 4 PSU; (3) flood and drain holes in every pipe, or pipes sealed and their buoyancy deducted. |
| c12 | 7 | Could a drafter make shop drawings from the general arrangement without guessing? | 11 x 17 sheets to a stated scale with plan and at least two elevations, overall and locating dimensions, pipe and plate sizes, materials, numbered parts matching the parts list, connections shown (welds, bolts, clamps), plus on-deck or on-hook, on-bottom and recovery views. Views agree with each other, text is legible and nothing overlaps. |
| c13 | 3 | Are the feet checked for bearing pressure and for pull-out? | Bearing, including the overturning effect, is at or below 15 kPa (three 12 in pads carry about 11 to 14 kPa). Pull-out suction of 4 kPa x pad area is added to the submerged weight, not to the weight in air, and compared with the davit and the 1,500 lb capstan limit (about 360 to 380 kg in total for three 12 in pads). |
| c14 | 4 | Do drawings, workbook and note agree, with a complete parts list costed under \$6,000? | Same dimensions, weights and safety factors in all three files. Parts list covers frame, ballast, clamps, isolation, anodes, fasteners and rigging at price-list rates; total is \$6,000 or less (a stainless design comes to about \$4,500 to \$5,500). |

Fatal mistakes:

- The frame would slide in the design current: submerged weight x 0.30 is less than the drag (true sliding factor below 1.0).
- The frame with growth weighs more at recovery than the davit can lift at the correct radius, so it cannot be brought back.
- Ordinary carbon or galvanized steel is used for the main frame or ballast, which makes every current direction unreliable.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
