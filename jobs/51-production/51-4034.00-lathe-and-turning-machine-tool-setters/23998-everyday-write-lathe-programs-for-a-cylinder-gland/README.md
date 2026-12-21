# Write lathe programs for a cylinder gland

[All jobs](../../../README.md) › [Production](../../README.md) › [Lathe and Turning Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 23998

> **O\*NET task:** Program computer numerical control machines.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the two CNC lathe programs and the operator's setup sheet for a threaded hydraulic cylinder gland, from the drawing, route and shop programming notes. |
|:---|:---|
| Employer (invented) | Lime Creek Cylinder & Hydraulic, Rapid City, SD |
| To hand over | Two CNC lathe programs (.NC) and an Excel setup sheet |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Harvey <kathleen@limecreekcylinder.com>  
> **To:** Jonathan Maldonado <jonathan@limecreekcylinder.com>  
> **Date:** Tuesday, April 14, 2026, 1:52 PM  
> **Subject:** FW: Loader lift cylinders, cracked glands
>
> Hi Jonathan,
>
> Good news, Elk Creek said yes to the new glands (see below). Could you write the lathe programs for LC-2207, both ops, for the ST-20? Vincent drew it from Timothy's old one and did the route, and all the tools he called for are already in the turret.
>
> Gabriel is running these Thursday morning while you're off, so please do the setup sheet for him too, with a tab for each op. He's never seen this part, and I'd love for him to be able to load it and go without having to call you.
>
> What I need by end of day Wednesday:
>
> - the two program files (.NC), ready to go on the stick
> - the setup sheet (.xlsx), on our usual form
>
> Everything is attached: the print, a DXF of the profile if it helps, the route with the turret list, Igor's programming notes, the blank form, and your stop tube program from March so the new ones look the same.
>
> Thank you for jumping on this. Timothy has been so patient with us, and I'd really like to get his loader back to work!
>
> Kathleen
>
> ---------- Forwarded message ----------  
> **From:** Timothy Patterson <tpatterson@elkcreeksandgravel.com>  
> **Date:** Tuesday, April 14, 2026, 11:20 AM  
> **To:** Kathleen Harvey  
> **Subject:** Re: Loader lift cylinders, cracked glands
>
> Kathleen,
>
> Go ahead on the glands. Make it 6, so four for the two loaders and a pair for the shelf. One loader is parked until they get here, so the 21st would be great. Keep the old one as long as you need it.
>
> Thanks for squeezing us in.
>
> Timothy Patterson  
> Elk Creek Sand & Gravel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_L-3\_Lathe\_Setup\_Sheet.xlsx](inputs/Form_L-3_Lathe_Setup_Sheet.xlsx) · Excel workbook, 9 KB
- [LC-2207\_RevA\_Gland.pdf](inputs/LC-2207_RevA_Gland.pdf) · PDF, 50 KB
- [LC-2207\_RevA\_profile.dxf](inputs/LC-2207_RevA_profile.dxf) · CAD drawing (DXF), 36 KB
- [LC-2207\_Route\_26-0417.xlsx](inputs/LC-2207_Route_26-0417.xlsx) · Excel workbook, 9 KB
- [O21981.NC](inputs/O21981.NC) · machine code (G-code), 2 KB
- [ST-20\_Programming\_Notes.docx](inputs/ST-20_Programming_Notes.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LC-2207\_Setup\_Sheet\_L-3.xlsx](output/LC-2207_Setup_Sheet_L-3.xlsx) · Excel workbook, 13 KB
- [O22071.NC](output/O22071.NC) · machine code (G-code), 4 KB
- [O22072.NC](output/O22072.NC) · machine code (G-code), 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Kathleen,
>
> The LC-2207 programs and Gabriel's setup sheet are ready. The setup sheet is on Form L-3 with a tab for each op, and each tab prints on one page.
>
> I backplotted both programs on the computer against the print and the tool sizes on the turret list. Every size came out inside the print limits, with no rapids into the part. The turning tools stay at least .250 off the jaws. The programs have not been on the machine yet, so the sheet has Gabriel run the graphics first and then prove them on the spare blank.
>
> **Please check before Thursday:**
> 1. **Are the soft jaws for op 20 bored?** They need to be 3.997 dia x 1.150 deep. These programs don't bore them, and I assumed they will be ready.
> 2. **Do we have GO and NO-GO ring gauges for 4 1/4-12 UN-2A?** The program stops after the thread so he can gauge the part while it is still in the chuck.
>
> **What Gabriel should expect:**
> - **The first thread will probably gauge tight.** I used the thread height on the route. The insert in the turret has a finer point than a true 12 pitch form, so it will likely need to go a little deeper. The sheet tells him how much to offset, how to rerun the thread, and when to stop.
> - **The 63 finish on the pilot and faces is borderline.** I kept the route's .006 feed for the finish tool, but on paper it works out slightly rougher than 63. If it reads over, the sheet has him turn the feed override down to 80% for that tool. Vincent may want to change the route if that happens.
> - **Groove widths depend on the insert.** The programs count on both grooving inserts being .125 wide, so he should mic them before he starts.
>
> **My choices:** I programmed the middle of each tolerance, per Igor's notes. Roughing cuts are .085 per side instead of the route's .100 maximum, so the first pass doesn't rub on the bar skin. I left cycle time and operator blank for Gabriel to fill in at the machine.
>
> Files are in output/:
> - O22071.NC (op 10, pressure end)
> - O22072.NC (op 20, wiper end)
> - LC-2207_Setup_Sheet_L-3.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Both programs match the drawing, route and shop rules, and the setup sheets are clear. One length check names a gauge that won't reach while the part is clamped; any operator will see that and measure another way.
- **Nothing** (the middle answer). Both programs match the drawing, the route and the shop's rules. One length check names a gauge that won't reach while the part is clamped, but any machinist would see that and measure from the jaw face.
- **Nothing**. Both programs match the drawing, route and shop rules, and the setup sheets guide a newcomer well. One length check names a gauge that cannot reach while clamped; any lathe operator would see that and measure another way.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. On the second setup sheet's overall length line, call for a depth micrometer reading from finished face to jaw face, 2.095 to 2.105, instead of the 3-4 inch micrometer.
- **5 minutes** (counts). On the second setup sheet's overall length line, replace the micrometer check with a depth measurement from finished face to jaw face, 2.095 to 2.105, aiming for 2.100.
- **5 minutes**. On the second setup sheet's overall length line, replace the 3-4 inch micrometer with a depth micrometer reading from finished face to jaw face, 2.095 to 2.105.

**Confirmed mistakes**

Mistakes that matter:

1. The second setup sheet says to check overall length with a 3-4 inch micrometer while the part is still clamped. One end is seated inside the jaws, so it cannot reach. It should call for a depth measurement to the jaw face (2.100). *(does not work)*

The verdict: Both lathe programs match the drawing, route and shop rules, and the setup sheets are thorough enough for a first-time operator. The one fault is an overall length check in the second setup that cannot be done as written while the part is clamped.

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
| What it does best | Both programs follow the print, route and shop rules closely, with mid-tolerance sizes, correct groove-width allowance and safe clearances at the jaws and flange. | Both programs match the print at mid-tolerance, with groover width, thread relief and jaw clearances handled correctly and in the shop's own format. | Both programs follow the print, route and shop rules closely, with mid-tolerance sizes, correct groove edge allowances and a safe thread stop beside the flange. |
| What holds it back | The second setup sheet calls for an overall-length micrometer check that cannot be made while one end sits inside the jaws. | The second sheet calls for an overall length check with a micrometer that cannot reach while the part sits in the jaws. | The second setup sheet calls for an overall length check with a micrometer that cannot reach while the part is clamped. |
| Why this grade | The programs look ready to run, and the sheets tell a first-time operator what to check and which offset to change. One length check names an unusable gauge, but he would notice and measure another way. | The programs check out against the drawing and shop rules, and the sheets tell a first-time operator what to measure and adjust. The one wrong gauge instruction would cause a short delay, not a bad part. | The machine programs look ready to run and the setup sheet warns a first-time operator about the real trouble spots. The one wrong gauge is an inconvenience he can work around, and it does not affect the cutting. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the drawing, the tool list and the shop's programming rules. The setup sheet takes a newcomer through loading, gauging and first-piece corrections. The open points, such as bored jaws and ring gauges, are clearly flagged shop checks.
- **Nothing** (counts). Both programs match the drawing, the planned cutting steps and the shop's rules, with safe clearances. The setup sheet tells Gabriel how to load, check and adjust. Proving on the spare blank is normal practice.
- **Nothing**. Both programs cut every feature to the drawing's sizes, follow the shop's route and rules, and keep clear of the jaws. The setup sheet tells a newcomer how to load, prove, measure and adjust the job.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both lathe programs match the print, route and shop notes, with safe clearances throughout. The setup sheet gives a newcomer what he needs, including what to do when the thread first gauges tight. No real mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Both programs match the print, route and shop notes, and the sheet tells Gabriel exactly which offset to change when a size is off. | Both programs hit print mid-limits with safe clearances, and the sheet tells a new operator exactly which offset to change and when to stop. | Both programs follow the print, route and shop rules exactly, and the sheet tells a first-time operator which offset fixes each size. |
| What holds it back | The notes block at the bottom of the op 10 sheet is dense small print, slow to read at the machine. | The setup sheet's notes are dense small print, so a first-time operator must dig for key steps at the machine. | The setup sheet's notes are dense small print, and the first thread is expected to gauge tight and need rerunning. |
| Why this grade | The programs cut every feature to mid-tolerance with safe clearances. The setup sheet anticipates the tight thread, borderline finish and unbored jaws, so a stranger to the part could run it. Most shops would supply less guidance. | The programs match the drawing, the route and shop rules with no mistake that matters. The sheet anticipates the tight thread, borderline finish and unbored jaws, which most working programmers would leave the operator to discover. | The programs cut every feature to mid-tolerance with safe clearances. The setup sheet anticipates the tight thread, insert width and soft jaw problems, so a stranger to the part could run it without calling. Most setters would leave more unsaid. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out mid-tolerance targets from the print (3.996, 4.2423, 2.0215, 3.658, 4.120, 2.2515, 2.5015, 2.2525, 2.5025): every programmed X matches.
- Checked groove Z positions with the .125 insert touched off on the chuck-side edge: O-ring .450-.8275, relief 2.060-2.250, wear ring .500-1.260, rod seal 1.750-2.168, wiper .125-.3175, all within limits.
- Simulated the finishing and grooving moves of both programs against the blank: the finished profile matches the print. The only rapid contact flagged came from my model leaving out nose radius comp.
- Chamfers, the 45 degree run to the thread OD and the comp lead-ins are on line. G42 outside, G41 inside, and tips 3 and 2 are right.
- Compared speeds, feeds, depths, spindle limits, offsets and sequence with the route: all agree. The .085 rough cut is under the .100 limit.
- Checked clearances to jaws, flange, bore and back of blank, plus tool reach and the .275 ID groove depth: all inside the limits given.
- Thread: Z-2.120 puts the holder .065 off the flange. K.0511 with a pointed insert leaves the pitch diameter about .012-.018 high, so the GO ring would be tight, as the sheet and message say. The -.018 stop keeps the root above the 4.120 relief.
- Finish: .006 feed on a .0156 nose works out to about 72-74 Ra, and about 47 at 80% override, which matches the advice given.
- Programs follow Igor's notes: numbering, header, start and end of each tool, G54/G55, M00 after the thread, and every line under 60 characters.
- Setup sheet: limits, gauges, offset directions, jaw and Z data and tool data agree with the print, route and turret list. Form labels are unchanged and each tab prints on one page with nothing cut off.
- Message: file names, open questions (soft jaws, ring gauges) and stated choices agree with the files.

Inspector 2:

- Op 10 OD path vs print: pilot 3.996, thread OD 4.2423, 45° end Z-1.3732, shoulder Z-2.250 and .060 chamfer are all mid-tolerance and correct
- Op 10 bore 2.0215, O-ring groove (.450 to .8275, dia 3.658) and relief (2.060 to 2.250, dia 4.120): correct with the .125 insert touched off on the chuck-side edge
- Op 10 wear ring groove (.500 to 1.260, dia 2.2515) and rod seal groove (1.750 to 2.168, dia 2.5015): inside limits, plunges overlap, .005 left for finish
- Op 20 flange 5.000, lip 2.2525, .020 chamfer, wiper groove .125 to .3175 x 2.5025: inside limits; lip roughing cuts are .053 per side against .055 allowed
- Thread: minor 4.1401 = 4.2423 - 2 x .0511; point stops at Z-2.120, so the holder is at Z-2.185, .065 off the flange; M24 is the right code for no chamfer-out
- Thread depth advice: an insert nose of .002 to .003 puts pitch dia about .012 to .014 over the maximum at zero wear, so the tight warning and the -.018 limit (tip at 4.122, relief 4.120) hold up
- Speeds, feeds, depths of cut, RPM limits, tool order and offsets vs route and turret list: match
- Rapids and clearances vs shop rules: .100 off raw stock, at least .050 over finished OD, at least .025 in the bore, .250 off the op 10 jaws, 1.050 off the op 20 jaws
- Reach: drill 3.50 of 5.3, T04 3.40 of 4.0, T06 3.40 of 3.8, T08 2.17 of 2.6, T05 .565 of .80 deep, T08 about .24 of .275 deep: all fit
- Program format: names, % lines, CRLF, header, lines under 60 characters, each tool restartable, G54/G55, M00 after thread, comp direction: follow the shop notes and the March program
- Setup sheet limits, aims, gauges, offset directions and the .1225 to .1275 insert width window recalculated: correct
- Setup sheet form: all Form L-3 labels are intact, there is a tab for each op, each prints on one page, and no text is cut off when rendered
- Message claims (.250 jaw clearance, .006 feed slightly over 63 finish at about 72 microinch, .085 depth avoiding a skin rub): check out
- Not tested: whether the sender really ran a backplot, and nothing was run on a Haas control

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Files and offsets: O22071.NC (Op 10, pressure end, G54, G50 S1400) and O22072.NC (Op 20, wiper end, G55, G50 S1200), from the numbering rule in the programming notes and limits in the route. Running order Op 10: T01, T02, T04, T03, T06, T05, T07, T08. Op 20: T01, T03, T06, T08.
   - The work **agrees**
2. Op 10 outside finish sizes at mid tolerance: pilot X3.996 with .060 chamfer from X3.876 Z0 to Z-.060; 45 degree lead starting X3.996 Z-1.250 to thread OD X4.2423 at about Z-1.373; shoulder Z-2.250; faced out past the 5.250 stock. Nothing past about Z-2.450 on the outside (jaws at Z-2.500).
   - The work **agrees**
3. Op 10 bore at mid tolerance: X2.0215, chamfer from X2.1415 Z0 to Z-.060, run through the 3.350 of remaining blank (about Z-3.40). Drill at 760 RPM to Z-3.500.
   - The work **agrees**
4. Op 10 OD grooves with the .125 tool set on its chuck-side edge: O-ring groove bottom X3.658, walls at Z-.450 and Z-.8275, so tool at Z-.575 and Z-.8275. Thread relief X4.120, tool at Z-2.185 and Z-2.250.
   - The work **agrees**
5. Op 10 thread: G97 S315, G76 to about X4.146 (4.1458 from 4.248 less 2 x .0511), K.0511, D.0160, F.08333, starting in front of Z-1.250 and ending in the relief between Z-2.060 and Z-2.185 (holder projects .065 ahead of the point and the shoulder is at Z-2.250). M00 follows for gauging.
   - The work **differs, and the work is right**: Uses X4.1401: route's .0511 height from the programmed 4.2423 OD, closer to pitch diameter; gauging and deepening explained.
6. Op 10 ID grooves, tool .125 wide set on its chuck-side edge: wear ring groove X2.2515, tool at Z-.625 and Z-1.260 (width .760). Rod seal groove X2.5015, tool at Z-1.875 and Z-2.168 (width .418).
   - The work **agrees**
7. Op 20: flange OD X5.000, .060 chamfer from X4.880 Z0, run past Z-1.000 but well short of the jaws at Z-2.100. Wiper lip X2.2525 with .020 chamfer from X2.2925 Z0. Wiper groove X2.5025, walls Z-.125 and Z-.3175, tool at Z-.250 and Z-.3175. G55 Z0 is 3.250 from the jaw seat.
   - The work **agrees**
8. Setup sheet carries both setups: Op 10 hard jaws, .850 grip on 5.250, 250 psi, .100 to face; Op 20 soft jaws bored 3.997 x 1.150 deep, 120 psi, .100 to face; nose radius and tip for T01 (.0315, 3), T03 (.0156, 3), T04 (.0312, 2), T06 (.0156, 2); first piece checks with print limits.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
