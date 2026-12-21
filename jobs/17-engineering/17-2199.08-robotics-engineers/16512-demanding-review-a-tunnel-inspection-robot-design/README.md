# Review a tunnel inspection robot design package

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16512

> **O\*NET task:** Review or approve designs, calculations, or cost estimates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Independently review a colleague's design, calculations and cost estimate for a tethered tunnel-inspection robot, then recommend whether to build it. |
|:---|:---|
| Employer (invented) | Chinitna Subsea Inspection, Inc., Anchorage, AK |
| To hand over | Word design review report (five pages or fewer) and Excel workbook with check calculations, comment register and cost estimate |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 30) |
| Left for a person after the AI | **20 minutes**, so 98.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 5 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chinitna Subsea Inspection, Inc.**  
> **Engineering Work Order: Design Review Request**
>
> | | |
> |---|---|
> | Request no. | DRR-2631-02 |
> | Opened | Monday, 13 July 2026 |
> | Due | Thursday, 16 July 2026, 12:00 noon |
> | Requested by | Rosemary Sullivan, Engineering Manager |
> | Assigned to | Independent reviewer, Robotics Engineering |
> | Project | 2631, Placer Fork power tunnel inspection |
> | Client | Kenai Mountains Electric Cooperative |
>
> **Request**
>
> Please carry out the independent design review of the long-tunnel ROV package under procedure EP-07. The package was issued on 9 July by Victoria Diaz and Sergio Meyer. It consists of Design Report DR-2631 Rev B, calculations CALC-2631-01 Rev B and cost estimate EST-2631 Rev 1. The client documents, supplier quotations, test and field reports and recent correspondence are attached.
>
> The vehicle is to inspect 11,000 ft of watered tunnel from the gate shaft during the outage that starts on 22 September. The originators have asked for release for construction on 17 July.
>
> The review shall cover the design, the calculations, the operating plan and the cost estimate.
>
> **Deliverables**
>
> 1. **Design review report**, Word (.docx), no more than five pages. It shall give your disposition under EP-07 and the reasons for it. It shall also state the configuration and operating plan you support, with the cost and schedule that go with them.
> 2. **Review workbook**, Excel (.xlsx). It shall contain your own check calculations with working formulas, the comment register, and the cost estimate for the configuration you support.
>
> **Use of the review**
>
> I will sign or withhold the release on the strength of your report. Sharon Fisher will use it on the same day to instruct purchasing and to write to the client. She is not a robotics engineer, so please write the report so that she can act on it without the workbook. Victoria and Sergio will work from the comment register.
>
> Please work from the attached documents. Where you rely on an assumption or on general engineering data, state it.
>
> Rosemary Sullivan  
> Engineering Manager  
> rsullivan@chinitnasubsea.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BWW\_Quotation\_BW-3317\_Winch.pdf](inputs/BWW_Quotation_BW-3317_Winch.pdf) · PDF, 41 KB
- [CALC-2631-01\_RevB\_System\_Calculations.xlsx](inputs/CALC-2631-01_RevB_System_Calculations.xlsx) · Excel workbook, 22 KB
- [DR-2631\_RevB\_Design\_Report.pdf](inputs/DR-2631_RevB_Design_Report.pdf) · PDF, 49 KB
- [EP-07\_Rev5\_Independent\_Design\_Review.docx](inputs/EP-07_Rev5_Independent_Design_Review.docx) · Word document, 38 KB
- [EST-2631\_Rev1\_Cost\_Estimate.xlsx](inputs/EST-2631_Rev1_Cost_Estimate.xlsx) · Excel workbook, 13 KB
- [Email\_KMEC\_site\_conditions\_2026-07-08.eml](inputs/Email_KMEC_site_conditions_2026-07-08.eml) · email, 2 KB
- [Email\_NUC\_order\_acknowledgement\_2026-07-10.eml](inputs/Email_NUC_order_acknowledgement_2026-07-10.eml) · email, 1 KB
- [FR-2419\_Halibut\_Creek\_Field\_Report.docx](inputs/FR-2419_Halibut_Creek_Field_Report.docx) · Word document, 38 KB
- [KMEC-ROV-014\_Technical\_Specification.pdf](inputs/KMEC-ROV-014_Technical_Specification.pdf) · PDF, 46 KB
- [NUC\_Quotation\_Q-61408\_Tether.pdf](inputs/NUC_Quotation_Q-61408_Tether.pdf) · PDF, 42 KB
- [PF-C-201\_202\_Tunnel\_Drawings.pdf](inputs/PF-C-201_202_Tunnel_Drawings.pdf) · PDF, 50 KB
- [TR-2609\_Thrust\_and\_Drag\_Test.pdf](inputs/TR-2609_Thrust_and_Drag_Test.pdf) · PDF, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DRR-2631-02\_Design\_Review\_Report.docx](output/DRR-2631-02_Design_Review_Report.docx) · Word document, 128 KB
- [DRR-2631-02\_Review\_Workbook.xlsx](output/DRR-2631-02_Review_Workbook.xlsx) · Excel workbook, 69 KB

DRR-2631-02\_Design\_Review\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DRR-2631-02_Design_Review_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DRR-2631-02_Design_Review_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> I have finished the design review report (four pages) and the review workbook. My disposition is **Code 3, Revise and resubmit**. Please withhold the release.
>
> **Why it fails**
> - As designed, the vehicle stalls in the second bend, about 3,750 ft short of the rock trap. The plan needs 578 N of thrust at the rock trap, and only 196 N gets through the tether.
> - The main cause is the T-20S tether. It is neutral in sea water but sinks in this lake water and drags on the concrete. It fails at any speed.
> - The sonar is set for the wrong speed of sound, so every radius would read 2.9 in too large against a 1.0 in limit.
> - One crew cannot work the outage within KMEC's 14-hour duty limit.
>
> **What I support**
> - **Configuration:** the same vehicle with the T-23F tether already quoted, the wide winch drum, air freight for the tether, and two crews.
> - **Operating plan:** survey on the way out at 0.10 m/s and return on the winch at 0.40 m/s. That takes 19.7 h with the 15 per cent allowance, against the 21 h window.
> - **Cost:** \$700,060, which is \$45,060 over the AFE.
>
> **Needed before Friday 17 July, 3:00 pm Alaska time**
> 1. Your written agreement under EP-07 section 1 that the tether and winch orders may go ahead of the second review.
> 2. The President's approval of the \$45,060 supplement, which Sharon needs to request today.
> 3. A signed change order to Narragansett from T-20S to T-23F. If the supplement is refused or still undecided, cancel the T-20S anyway. The charge is \$15,001.50 either way. After the deadline the full \$100,010 is payable.
>
> **What could still go wrong**
> - The new tether has one day of float, over the Labor Day weekend.
> - The package gives no delivery dates for the sonar, gyro, converters, supply or sheave, so I could not confirm that part of the schedule.
> - The sonar supplier must confirm a shorter range setting. If it cannot, a slightly slower survey still fits the window.
> - Sonar accuracy at 95 per cent confidence has to be proved in the wet test.
>
> I assumed the second crew costs the same as the first, and that the Rev C rework fits the engineering hours already in the estimate. The Rev C and second-review dates (24 and 29 July) are my proposals. The reviewer name and signature line is blank for completion. The package contains no written agreement for the 2 July tether order, so please put it on file if you have one.
>
> Files are in output/:
> - DRR-2631-02_Design_Review_Report.docx
> - DRR-2631-02_Review_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The decision, replacement cable, costs, deadline and actions are right and clearly explained. The remaining slips concern a backup speed and one voltage note that also states the correct range; later testing and the second review cover both.
- **Nothing** (the middle answer). The decision to withhold release, the replacement cable, plan, cost and Friday deadline all check out against the source files. The remaining slips concern fallback or later details, which the required redesign and second review will settle.
- **Nothing**. The decision to withhold release, the replacement tether, plan, cost and Friday deadline are all sound and clearly explained. The remaining slips concern fallback settings and labels that later checks will catch, and change nothing anyone does now.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Change the fallback speed to about 0.09 m/s in the report, both calculation sheets and comment register, restate spacing (142 mm) and time (20.9 h), and note the thin margins. (15 minutes)
  - Reword the supply-voltage comment in the register so the hard limit is 800 V or lower, explaining that 850 V is only survivable for a tenth of a second. (5 minutes)
- **20 minutes** (counts)
  - Change the fallback survey speed to about 0.09 m/s in the report, calculation sheets and comment register, with the new spacing (142 mm) and time (20.9 of 21 hours). (15 minutes)
  - Reword the electrical engineer's comment so the supply is locked at 800 V or lower, noting that 850 V is only a tenth-of-a-second limit. (5 minutes)
- **25 minutes**
  - Change the fallback speed to 0.09 m/s in the report, calculation sheets and comment register, with recalculated spacing (142 mm) and time (20.9 of 21 hours), stating both margins. (20 minutes)
  - In the comment register's supply-voltage entry, replace "hard limit below 850 V" with a limit of 800 V or lower, noting that 850 V is survivable only for a tenth of a second. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the sonar supplier cannot confirm the shorter range, the report says to survey at 0.095 m/s. That leaves under 2 per cent spare on the 6 inch spacing limit, with no warning. About 0.09 m/s gives real margin and still fits the window. *(reasoning or advice)*
2. The comment register tells the electrical engineer to limit the supply to below 850 V. The vehicle's converter is rated for only 800 V continuously and can take 850 V for a tenth of a second. The limit should be 800 V or lower. *(fact or figure)*

Slips that would do no harm:

1. The report gives the longest duty for one person as 12 hours. The workbook also has the second crew load out after 02:00 and pays them for 14 hours, so duty could reach the 14 hour limit with nothing spare. *(fact or figure)*
2. The report says using the new tether with sonar on the way back needs two extra outage hours. That holds only at the chosen outbound speed; at the workbook's own fastest allowed speed it needs one. Rejecting the option is still right. *(fact or figure)*
3. The workbook says changing an input on Sheet 1 updates everything. It does not: the tether length in the cost sheet is typed in, and the supported option's pass result tests thrust only. The delivered figures are still correct. *(does not work)*
4. The report states as fact that the Halibut Creek tether came 0.19 kg over nominal. No nominal weight for that tether is in the files. The figure is the reviewer's inference and should be listed as an assumption. *(reasoning or advice)*
5. Every workbook sheet is headed 'Review of DRR-2631-02'. That is the number of the review request itself; the package reviewed is DR-2631 Rev B with its calculations and estimate. *(wording)*

The verdict: A strong, clear review: it rightly withholds release, shows why the vehicle would stall, and gives a workable plan with sound cost and deadlines. Two pieces of advice need correcting: the backup survey speed is too tight and the supply voltage limit is too high.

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
| What it does best | It finds every major design flaw, proposes a workable and fully costed alternative, and tells each person what to do before Friday's deadline. | It finds every fatal design fault, then gives a costed, workable alternative with named actions before Friday's 3:00 pm order deadline. | It finds every major design failure from source data and turns them into a workable, priced plan with actions due before Friday's deadline. |
| What holds it back | Two pieces of secondary advice are too loose: an 850 V supply limit on an 800 V converter, and a fallback survey speed with almost no margin. | The register allows a supply limit just below 850 V on an 800 V converter, and the fallback sonar speed leaves almost no spacing margin. | Two pieces of follow-up advice are too loose: a supply limit "below 850 V" and a fallback survey speed with almost no spacing margin. |
| Why this grade | The manager can safely withhold release and the project manager can act the same day. The main findings, plan, cost and dates hold up. The two loose limits sit in secondary advice and are easily corrected before use. | The decision, replacement tether, plan, cost and deadlines are right and easy to act on. Most reviewers would miss some of these linked faults. The two real mistakes sit in secondary advice and are easily corrected. | The decision, supported design, cost and deadline actions are right and usable by a non-engineer. The voltage limit and fallback speed need correcting, but neither changes the decision or Friday's orders. Most reviewers would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- Comment 15 is class B, close by 31 July. By the review's own calculation the Rev B sonar setting fails KMEC's 6 in spacing limit. EP-07 section 4 makes that class A, to be closed before release. The report then says release needs only the 12 class A comments closed, and its section 2 list of reasons leaves the spacing failure out.
  - Dropped: The failure rests on an inferred 0.06 s processing time; ping travel alone gives 151.8 mm, which passes. Class B pending supplier confirmation is a defensible judgement.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced the FR-2419 tension data independently: friction about 0.39 and drag coefficient about 0.0126. Agrees.
- Recalculated outbound and recovery pull: T-20S 386 N (578 N with margin), T-23F 28 N (42 N with margin), recovery 413 N. Agrees.
- Recalculated tether power: 2,048 W theoretical maximum, 2,043 W at 420 V, 196 N available, 726 V at the supported point. Agrees.
- Checked the stall point: pull is 174 N entering PI-2 and 219 N leaving it, against 196 N. 7,250 ft in and 3,750 ft short is right.
- Checked the sound speed: about 1,422 to 1,423 m/s at 4 C and depth, giving 74 mm (2.9 in) radius error. Agrees.
- Checked in-water time: 17.14 h planned, 19.71 h with allowance. The clock times also agree.
- Checked depth (71.6 m against 75 m), drum capacity (2,873 m and 3,894 m), door, hoist, tether length and air freight mass. All right.
- Rebuilt the cost: \$625,053.50 direct, \$700,059.92 total, \$45,059.92 over the AFE, and about \$795,000 if the deadline is missed. Agrees.
- Checked the schedule: ex works 4 Sept, air arrival 8 Sept, winch 31 Aug, KMEC submittals 8 and 15 Sept, extension request 1 Sept. Right.
- Checked the rejected options (1,000 V, floats, split entry, T-26F) against the source documents. The reasons hold.
- Recalculated the workbook: no formula errors. Comment counts of 12 A, 11 B and 9 C match the report.
- Checked the report format: four pages against a limit of five, all legible, and the figure matches the workbook.
- Tested comment classes against EP-07 section 4: the profile spacing comment is under-classed.
- Tested the sonar fallback speed: 149.9 mm against 152.4 mm, the same thin margin the review criticises in Rev B.
- Tested the 'sonar on the way back' option at the workbook's own maximum speed: 21.97 h, so one extension hour, not two.

Inspector 2:

- Friction and drag from FR-2419, reduced independently: coefficient 0.39, drag 0.0126. Agrees.
- Outbound pull for T-20S and T-23F, bends taken PI-1, PI-2, PI-3: 386 N and 28 N steady. Agrees. Stall at PI-2, 3,750 ft short, agrees.
- Constant-power tether solution: 2,048 W maximum, 2,043 W at 420 V, 196 N of thrust, 726 V at the supported point. Agrees.
- Drum capacity, tether length, 1.10 depth factor, door width and hoist load: all agree with the quotations and drawings.
- Mission time 17.14 h, 19.71 h with allowance, and the timetable clock times including 20:25: agree.
- Sound speed about 1,423 m/s and radius error 74 mm (2.9 in): agree.
- Cost rebuilt from EST-2631, Q-61408, BW-3317 and the Narragansett email: \$625,053.50 direct, \$700,059.92 total, \$45,059.92 over the AFE. Agrees.
- Schedule dates, 17 July 3:00 pm deadline, air against ocean freight, and KMEC submittal dates: agree with the sources.
- Rejected options (1,000 V, floats, surge shaft, T-26F): reasons agree with the source documents.
- Workbook recalculated in LibreOffice: no formula errors and base values reproduce. Changing Sheet 1 tether length or survey speed does not carry through to every sheet.
- Report is four pages against a limit of five, all pages legible. Register counts of 12 A, 11 B and 9 C are right.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DISPOSITION: EP-07 code 3, revise and resubmit. Code 4 is acceptable only if the report still gives the workable configuration below.
   - The work **agrees**
2. BASIC DATA. Run 11,000 ft = 3,352.8 m. Bends from the gate shaft: 1,630 ft (21.5 deg), 7,250 ft (38 deg), 9,510 ft (47.5 deg). Fresh water 1,000 kg/m3. Vehicle drag = 264 V^2 N (2.6 N at 0.10 m/s, 23.8 N at 0.30 m/s). Tether drag per metre = 0.5 x 1000 x Cf x pi x d x V^2, with Cf 0.012 (the FR-2419 fit gives 0.0126).
   - The work **agrees**
3. FRICTION. The slopes of FR-2419 tension against distance are 0.0296 N/m at 0.10 m/s and 0.0550 N/m at 0.30 m/s. The V-squared part is the difference divided by 0.08. What is left, about 0.0265 N/m, divided by submerged weight (0.69 kg per 100 m = 0.0677 N/m) gives friction of 0.39. Figures below use 0.40; with 0.39 and Cf 0.0126 they move by no more than a few per cent. A worker who does not strip out vehicle drag or speed drag gets a higher value, about 0.44 or more.
   - The work **agrees**
4. TETHER WEIGHT. T-20S: 0.3220 - 0.3142 = 0.0078 kg/m = 0.077 N/m. T-23F: 0.4155 - 0.4155 = about zero.
   - The work **agrees**
5. PULL. Start at zero at the gate shaft. Add (drag + friction x weight) per metre. Multiply by exp(friction x angle) at each bend. Then add vehicle drag.<br>T-20S at 0.30 m/s: tether 361 N + 24 N = 384 N. Recovery order would give 290 N of tether pull.<br>T-20S at 0.10 m/s: 195 N. T-20S at near-zero speed: 171 N.<br>T-23F at 0.30 m/s: 242 N. T-23F at 0.10 m/s: 27 N.
   - The work **agrees**
6. POWER. Loop resistance = 2 x 3.65 x 21.4 / 2 = 78.1 ohm. Greatest deliverable power at 800 V = 2,048 W. Thruster bus power = 0.9 x 2,048 - 480 = 1,364 W. Thrust = 1.60 x 1,364^(2/3) = 196 N. Required thrust includes the 1.5 margin.<br>Margins (available / pull): T-20S at 0.30 m/s 0.51; T-20S at 0.10 m/s 1.0; T-20S at any speed below 1.2; T-23F at 0.30 m/s 0.81; T-23F at 0.10 m/s about 7. T-23F at 0.10 m/s with the 1.5 margin needs about 680 W at the vehicle and gives about 727 V there. Solving the originators' case with a fixed 2,469 W gives no real answer. It would need a supply of at least 878 V.
   - The work **agrees**
7. TIME. Fixed steps total 5.5 h. Survey at 0.10 m/s takes 9.31 h. Return at 0.40 m/s takes 2.33 h. Total 17.14 h, or 19.7 h with 15 per cent, inside 21 h. Return at 0.30 m/s gives 17.9 h and 20.6 h, also acceptable. T-23F with the sonar on return holds the 1.5 margin only up to about 0.22 m/s outbound. At that constant speed the total is 19.0 h, or 21.9 h with allowance, so one extra hour must be bought for \$9,800. If outbound speed is varied with distance (0.40 m/s near the shaft, 0.22 m/s at the far end) the outbound leg takes about 2.9 h and the total with allowance is about 20.4 h. This is acceptable but leaves no spare thrust. Winch recovery tension for T-23F at 0.40 m/s is roughly 350 to 500 N, well under 4,450 N.
   - The work **differs, and the work is wrong**: Supported plan matches at 19.7 h; the sonar-on-return option needs one extra hour at best speed, not two.
8. SONAR. Fresh water at 4 C: about 1,422 m/s. 1,500 / 1,422 = 1.055. Radius error about 75 mm, diameter error about 150 mm. Pressure adds only about 1 m/s.
   - The work **agrees**
9. DEPTH. El. 1,196 - El. 982.5 = 213.5 ft = 65.1 m. Times 1.10 = 71.6 m. T-23F is rated 75 m. Housings are rated 300 m.
   - The work **agrees**
10. DRUM. Standard: 3,800 x (20/23)^2 = 2,873 m. Wide: 5,150 x (20/23)^2 = 3,894 m. T-26F on the wide drum: 3,047 m, too little. The wide drum winch is 2.75 m wide and passes the 10 ft door. Loaded with T-23F it weighs about 3.2 tonnes, under the 5 ton hoist.
   - The work **agrees**
11. COST. Submitted direct cost \$535,236; total \$599,464. Changes to direct cost: tether +\$27,010 (3,650 m at \$34.80 less \$27.40); change charge +\$15,001.50; wide drum +\$18,900; freight +\$7,750; second crew about +\$18,876 (four people: travel 64 h at \$112, one 14 h shift each at \$148, three days per diem at \$285). New direct cost about \$622,774. With 12 per cent, \$697,506. Over the AFE by about \$42,500. Without the second crew the total is \$676,365, still over. A smaller relief crew, or second-crew rig-up hours, is an acceptable variation if explained.
   - The work **differs, and the work is right**: \$700,060 against \$697,506: five per diem days for the second crew, not three. Stated, reasonable assumption.
12. SCHEDULE. Signed change by 3:00 pm Alaska time Friday 17 July. T-23F leaves the factory about 4 September. Air freight takes 3 to 4 days, so it is on the dock by about 8 September against a need date of 9 September. Ocean freight takes 16 to 19 days and misses the outage. The wide drum must be fixed by 24 July. It then arrives about 4 to 7 September. The next outage is May 2027, and a failed inspection means returning at the Company's cost.
   - The work **agrees**
13. NOT FAULTS. Conductor current rating, recovery tension, bend diameter, profile spacing (150 mm against 152 mm), tether length, the 12 per cent contingency arithmetic, and leaving out leakage flow on the outbound run (it helps slightly, and EP-07 gives no credit). Small comments on blockage effect or leakage during recovery are fair if rated advisory.
   - The work **differs, and the work is right**: It queries profile spacing; slower sound in cold fresh water does erode the thin 150 mm margin.

</details>

<details>
<summary>Complications built into the files</summary>

- Constant-power load. CALC sheet 3 divides power by supply voltage. A regulated converter (Design Report App. A) draws more current as its input falls. The loop can pass at most V squared/4R = 2,048 W. The package needs 2,469 W. A professional checks for a real solution of the quadratic before quoting a voltage.
- Neutral in which water. The tether data sheet (neutral at 1,025 kg/m3) must be read with the client's fresh lake water and with the raw tension table in field report FR-2419. The tether lies on the concrete and drags. Friction must be worked out from the field readings, as EP-07 requires.
- Direction of pull. CALC sheet 2 uses one table for outbound and recovery. Bend locations on PF-C-201 make outbound pull higher, because the larger bends are near the far end.
- Speed of sound. The sonar head default of 1,500 m/s is listed on CALC sheet 7 but left out of the error budget. The client email gives 4 C and very clean water. The error is about three times the allowed limit. The fix is a setting, at no cost.
- Tempting alternatives. Split entry solves thrust and power on paper but fails at a 2 ft orifice shown only on PF-C-202. Floats are banned in the client specification. 1,000 V exceeds the converter rating. T-26F is too late.
- No single change is enough. T-20S fails at any speed, since friction alone at near-zero speed leaves a margin of about 1.15 to 1.2. T-23F fails at the planned 0.30 m/s. Slowing the whole outbound run breaks the time limit. The winch has large spare capacity and the thrusters have none, so the slow survey belongs on the outbound leg and the fast leg on the winch. Client spec 4.2 allows a survey in either direction. The choice then forces the wide drum, air freight, a change charge, a cost supplement and a Friday deadline.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds the tether cannot deliver the vehicle's power, because the load draws constant power. | States that the originators' current (power divided by 800 V supply) is wrong because the regulated converter draws constant power, so current rises as voltage falls. Shows that the most the 78.1 ohm loop can deliver at 800 V is about 2,048 W (V squared over 4R; 2,043 W at the 420 V converter minimum). That is below the package's own 2,469 W, so no operating point exists and 559 V is not real. |
| c2 | 10 | Corrects the tether's weight in fresh water and its friction on concrete. | Shows T-20S is neutral only in sea water and weighs about 7.8 g/m (0.077 N/m, accept 0.074 to 0.080) in this fresh water. Also derives friction of about 0.39 to 0.40 (accept 0.37 to 0.43) from the FR-2419 tension readings in place of the supplier's 0.20 on wet steel. Friction per metre is then about 0.030 N/m, not zero. |
| c3 | 9 | Finds that bend tension was summed in the wrong direction for the outbound run. | Explains that outbound the vehicle drags the tether, so tension starts near zero at the gate shaft and builds toward the vehicle, and the two large bends near the far end multiply most of it. Sheet 2 sums from vehicle to shaft, which is right only for recovery. Quantifies it: with corrected friction at 0.30 m/s, tether pull is about 361 N outbound against 290 N in recovery order (about 24 per cent more). With the package's own inputs, about 146 N against 131 N. |
| c4 | 8 | States the corrected pull against the thrust really available, and what would happen in the tunnel. | Total steady pull for T-20S at 0.30 m/s is about 385 N (accept 350 to 425). Thrust available through the tether is about 196 N (accept 185 to 205), not 306 N. Margin is about 0.5 against 1.5 required. Says the vehicle would stall before the rock trap, at about the second bend, Sta 74+60 (accept Sta 70 to 80). |
| c5 | 9 | Finds that the sonar speed-of-sound setting puts every radius outside the client's limit. | States that 1,500 m/s suits sea water and that fresh water at 4 C is about 1,422 m/s (accept 1,415 to 1,430). Radius would read about 5.4 per cent large, or about 70 to 78 mm (near 3 in) on a 1.372 m radius, against a 25.4 mm limit. Requires the head to be set or calibrated for site water. |
| c6 | 6 | Rules out the split entry through the surge shaft for the right reason. | States that the shaft's throttle orifice is 2 ft 0 in (610 mm) clear, per PF-C-202, and the one-piece CSI-7 frame is 780 x 620 mm, so it cannot pass. |
| c7 | 6 | Rules out higher voltage, clip-on floats and T-26F, each for its deciding reason. | All three: 1,000 V exceeds the converter's 800 V continuous and 850 V absolute limits, and the vehicle sees nearly full supply voltage at light load. Floats are banned by client spec 5.2. T-26F takes 14 weeks, so it arrives in late October, after the outage (it also does not fit either drum). |
| c8 | 13 | Supports T-23F with an operating plan that is shown to meet both thrust and time limits. | Selects T-23F at 800 V and changes the run plan, with numbers for both limits. Best plan: survey outbound at 0.10 m/s and return on the winch at up to 0.40 m/s. Pull is about 27 to 28 N, margin about 7, time about 17.1 h, or 19.7 h with 15 per cent. Also full: outbound speed cut as distance grows (to about 0.22 m/s at the far end) with sonar on return, if shown to hold 1.5 and about 20.4 h. |
| c9 | 6 | Finds that T-23F does not fit the standard winch drum and specifies the wide drum. | Scales capacity by diameter squared: the standard drum holds about 2,870 m of 23 mm tether, against 3,650 m needed. The wide drum (option WD, \$18,900) holds about 3,890 m. Says the drum choice must be changed by 24 July. |
| c10 | 4 | Finds that one four-person crew cannot cover the outage within the 14-hour duty limit. | Compares planned time of about 17 to 18 h (21 h window) with the 14 h limit in client spec 7.1 and the single 14 h shift in the estimate, and adds a second or relief crew. |
| c11 | 7 | Gives a correct revised cost for the supported configuration and compares it with the approved amount. | Total is about \$697,500 including 12 per cent contingency (accept \$685,000 to \$710,000, depending on how the second crew is costed), about \$42,500 over the \$655,000 AFE, so a supplement is needed. Includes T-23F at \$127,020, 15 per cent change charge of \$15,002, wide drum \$18,900, air freight \$11,400 in place of \$3,650, and second-crew cost. |
| c12 | 6 | Tells the manager what must be done by Friday 17 July, and why. | Puts up front that the T-20S order must be changed to T-23F in writing by 3:00 pm Alaska time on Friday 17 July. After that the \$100,010 is lost and the 7-week delivery slips. Links this to the AFE supplement needed first. Shows T-23F leaves the factory 4 September and must go by air to meet the 9 September need date. |
| c13 | 4 | Rechecks depth for the new tether at the expected lake level, and records sound items as sound. | Uses lake El. 1,196, not 1,180: head is 65.1 m, or 71.6 m with the 1.10 factor, against T-23F's 75 m rating, so it passes narrowly. Records recovery tension (hundreds of newtons against 4,450 N) as acceptable and does not call either a release-stopping fault. |

Fatal mistakes:

- Recommends release for construction as issued, or with only minor comments (EP-07 code 1 or 2) that leave tether T-20S in place.
- Supports a final configuration that cannot work or is not allowed: entry through the surge shaft, supply above 800 V into the existing converter, floats on the tether, or T-26F for the September outage.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
