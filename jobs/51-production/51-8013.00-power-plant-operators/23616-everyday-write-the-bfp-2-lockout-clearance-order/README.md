# Write the BFP-2 lockout clearance order

[All jobs](../../../README.md) › [Production](../../README.md) › [Power Plant Operators](../README.md) › everyday assignment for O\*NET task 23616

> **O\*NET task:** Prepare and submit compliance, operational, and safety forms or reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the lockout and tagging order for four jobs on a boiler feed pump, and mark its boundary on the piping drawing. |
|:---|:---|
| Employer (invented) | Rio Hondo Paperboard Company powerhouse, Los Angeles, CA |
| To hand over | Completed clearance order (Excel form) and marked-up two-sheet P&ID (PDF) |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **15 minutes**, so 96.4% of a person's time is saved (three judges: nothing, 15 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#powerhouse-ops, Thursday, November 12, 2026**
>
> **Carmen Abebe** 1:14 PM  
> Peter, I need you to write the clearance for BFP-2. Seals, suction strainer, FCV-222 and the motor PM all go Tuesday 11/17, 0600 to 1800. One clearance for all four work orders.
>
> **Wayne Khoury** 1:17 PM  
> Pedro will have the pump open at both ends, both seal coolers off and the strainer basket out. Ingrid Moretti from the seal vendor is here all day, so she needs to be on it.
>
> **Leilani Palmer** 1:19 PM  
> On FCV-222 I'm pulling the actuator and the trim. The body stays in the line.
>
> **Carmen Abebe** 1:24 PM  
> HRSG-1 stays on line the whole time on BFP-1. Monday night shift will swap to BFP-1 at 2200 and leave BFP-2 in normal standby. They start hanging at 2300 so it has time to cool. Write it from that lineup. When the work is done, BFP-2 goes back to standby.
>
> What I need from you:
> 1. PHF-014 filled out, sections A through F, in Excel. Leave the field columns and the sign-off page blank.
> 2. M-203 marked up, both sheets, one PDF.
>
> Get them to me by noon tomorrow. I'm walking it down with them in the afternoon, then Beverly has to sign anything on E2. Night shift will hang from your list as written, so put the steps in the order you want them done.
>
> Files are in the folder:
> - PHF-014_Clearance_Order_blank.xlsx
> - PHP-014_Clearance_and_Tagging.docx
> - BFP-2_work_orders.pdf
> - M-203_Feedwater_PID.pdf
> - Feedwater_valve_list.xlsx
> - MCC-2_and_LP-3_schedules.xlsx
> - Clearance_log_2026.xlsx
>
> **Peter Owens** 1:26 PM  
> Got it.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BFP-2\_work\_orders.pdf](inputs/BFP-2_work_orders.pdf) · PDF, 9 KB
- [Clearance\_log\_2026.xlsx](inputs/Clearance_log_2026.xlsx) · Excel workbook, 7 KB
- [Feedwater\_valve\_list.xlsx](inputs/Feedwater_valve_list.xlsx) · Excel workbook, 10 KB
- [M-203\_Feedwater\_PID.pdf](inputs/M-203_Feedwater_PID.pdf) · PDF, 15 KB
- [MCC-2\_and\_LP-3\_schedules.xlsx](inputs/MCC-2_and_LP-3_schedules.xlsx) · Excel workbook, 8 KB
- [PHF-014\_Clearance\_Order\_blank.xlsx](inputs/PHF-014_Clearance_Order_blank.xlsx) · Excel workbook, 14 KB
- [PHP-014\_Clearance\_and\_Tagging.docx](inputs/PHP-014_Clearance_and_Tagging.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [M-203\_markup\_26-147\_BFP-2.pdf](output/M-203_markup_26-147_BFP-2.pdf) · PDF, 39 KB
- [PHF-014\_Clearance\_26-147\_BFP-2.xlsx](output/PHF-014_Clearance_26-147_BFP-2.xlsx) · Excel workbook, 23 KB

M-203\_markup\_26-147\_BFP-2.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="M-203_markup_26-147_BFP-2.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="M-203_markup_26-147_BFP-2.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Carmen, the BFP-2 clearance is ready for your walkdown: PHF-014 sections A through F, and M-203 marked up on both sheets. It is clearance 26-147 on lock box LB-3, with 23 tags and 21 locks. HS-202 and petcock IA-232 get a tag only. The field columns and sign-off page are blank.
>
> **For Beverly, two single valve isolations on E2**
> - **FW-201, pump suction:** the only other valve is FW-011, which also feeds BFP-1.
> - **FW-224, min flow return:** the only other valve is FW-018, which BFP-1 needs for its own min flow.
> - The 15 minute leak checks can't be done until the points are hung and the pump has drained. She or someone she names has to be reachable before the 0600 sign-on.
>
> **Look at these on the walkdown**
> - **FW-213 leaks by** (WO 26-1127 is still open). I used it as the header-side valve, with MOV-211 as the second valve and FW-212 open between them. Expect a small flow of hot water at the FW-212 hub all day. Check E-7 proves MOV-211 is holding. If you or Beverly won't accept FW-213, the job can't go with the header in service.
> - **Start and control locations:** M-203 shows only HS-202 for the pump. Check for a DCS start, and find where MOV-211 is operated from.
>
> **How the order runs**
> - The discharge and warm-up valves close before the suction, so 850 psig can't reach the 150# suction side.
> - FW-221 stays open with no tag, because both sides of it are inside the boundary.
> - There is no standby feed pump from 2300 Monday until HS-202 is back in AUTO. That will be after 1800 Tuesday, because the pump has to fill and warm up first.
> - Leilani's stroke test is in restoration, after everyone is signed off and before the pump is filled.
>
> **Questions for you**
> 1. Will the casing be below 120 °F by 0600? I can't tell from the files. The order holds bolt work on the temperature reading, not the clock.
> 2. Who does the electrical checks before 0600? They need a qualified electrician. If that is Anita at the start of shift, the other crews sign on after her.
> 3. Who is the second millwright? WO 26-2318 is planned for two but names only Pedro. I left it as "name at sign-on".
> 4. Do you want a test run before AUTO? The motor leads come off and both seals are new, but no work order asks for a run, so I didn't write one. It would go between restoration steps 29 and 30.
>
> The number and lock box come from the log printed at 1300 on 11/12. Check that both are still free before you issue it.
>
> Files are in output/:
> - PHF-014_Clearance_26-147_BFP-2.xlsx
> - M-203_markup_26-147_BFP-2.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every energy source is isolated in a safe order, and the drawings match the list. One check overstates what it proves about a valve, but the order keeps that bleed open throughout, so nobody would act differently.
- **Nothing** (counts). Every energy source is isolated, tagged and checked in a safe order, and the drawings match. One check overstates what it proves about a valve, but the order already keeps the protecting bleed open all day.
- **Nothing**. Every energy source is isolated, in a safe order, with sound checks and restoration. One check overstates what it proves about a valve, but the order already keeps the relief opening open all job, so crews stay protected.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The order says a dry drain at FW-219 proves valve MOV-211 is tight. The bleed ahead of it is open, so the valve is barely under pressure. The check shows only that nothing passes while that bleed stays open. *(reasoning or advice)*

The verdict: The clearance isolates every energy source, puts hanging and restoration in a safe order, and matches the marked-up drawings. Its one flaw is overstating what a leak check proves about one discharge valve; the isolation itself is still sound.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | better |
| What it does best | Every energy source is isolated in a safe hanging order, with the two single-valve cases and the known leaking valve openly handled. | Every isolation point is caught, tagged and sequenced safely, including the space heater, motor capacitor, trapped 850 psig sections and the leaking header valve. | It isolates every energy source in a safe hanging order, including the easily missed space heater, capacitor, warm-up line and shared return line. |
| What holds it back | The FW-219 check is said to prove MOV-211 tight, though the open bleed ahead leaves it barely pressurized; some form cells are also wordy. | It claims the drain check proves MOV-211 is tight, though the open bleed ahead of it means the valve is barely under pressure. | It claims the FW-219 drain check proves MOV-211 is tight, though the open bleed upstream means the valve is barely under pressure. |
| Why this grade | The lockout list, checks, restart order and marked drawings agree with each other and the plant rules. It catches traps many would miss, such as the space heater, capacitor and leaking valve. The one slip is harmless. | Night shift could hang this as written. It finds the hidden energy sources, protects the running pump, follows the plant procedure and restores in a safe order. The one overclaimed check leaves nobody exposed. | Night shift could hang this list as written. All 23 points, both single-valve exceptions, the known leaking valve and a careful restart order are right, and the drawings match. The one overstated check does no harm. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every energy source is isolated, in a safe order that follows the plant procedure, and the drawings match. The valve-test wording claims too much, but two closed valves with an open bleed still protect the crews.
- **15 minutes** (counts). The isolation list, order of steps and marked drawings are sound and follow the plant's procedure. But approvers are asked to accept a known leaking valve on a test that does not prove its backup holds.
  - Correct the claim that the drain check proves discharge valve MOV-211 holds: either test it before the upstream bleed opens, or remove the claim everywhere and tell the approvers. (15 minutes)
- **20 minutes**. The isolation list, drawings and restart order are sound and follow the plant's procedure. But the order promises proof that a key valve holds back 850 psi hot water, and the check as written cannot show that.
  - Correct the leak check on discharge valve MOV-211: watch its drain before the upstream bleed is opened, or stop claiming the check proves the valve holds full pressure. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The order and message say a 15-minute dry drain proves valve MOV-211 holds back the 850 psig header. The bleed ahead of it is already open, so it is barely under pressure. It must be watched before that bleed opens, or the claim dropped. *(reasoning or advice)*

Slips that would do no harm:

1. A restoration remark says the discharge side stays double blocked until step 26. It ends at step 25, when MOV-211 is opened and only the leaking valve FW-213 remains shut. Crews are already signed off, so the sequence still works. *(fact or figure)*

The verdict: The clearance is complete and well ordered: the right valves, breakers, drains and restoration steps, with clear drawings. Its one serious fault is claiming a check proves the second discharge valve is tight, when that check never puts header pressure on it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every energy source is isolated, bled and restored in a safe, workable order that matches the plant's procedure, valve list and marked-up drawings. | All 23 isolation points are right, in a safe hanging order, with matching restoration steps and clean mark-ups on both drawing sheets. | Every energy source is isolated in a safe hanging order, with matching tags, drawing mark-ups, checks and a full restoration sequence. |
| What holds it back | It claims a 15-minute dry drain proves MOV-211 holds header pressure, though the open bleed ahead of it leaves the valve almost unpressurised. | It claims a dry drain proves MOV-211 holds header pressure, but the bleed ahead is already open, so the valve is barely tested. | It claims a 15-minute drain watch proves MOV-211 holds header pressure, though the open bleed means the valve is barely loaded. |
| Why this grade | The isolation list, order and drawings are complete and usable as written, and it catches traps many would miss. One leak test is oversold, but the required two closed valves and open bleed still protect the crew. | The lockout boundary, order and drawings are correct and ready for the walkdown, and the known leaking valve is flagged. One leak test proves less than claimed, but the protection itself still meets the plant's rule. | The isolation boundary, step order and drawings are correct and ready for the walkdown, with the known leaking valve and single-valve risks flagged. One leak check is oversold, but the isolation itself still follows the plant's rules. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Clearance number and lock box against the log: 26-147 is next. LB-3 is free and holds 24 keys, so 21 fit.
- Dates, times, work orders, crew leads and the seal vendor against the brief and work orders: all match.
- Worked out the boundary from M-203, the valve list, MCC-2 and LP-3: all required points are there (23 tags, 21 locks), including the space heater, MOV-211 breaker, air bleed and chemical feed.
- Component locations, lock devices, sizes and standby positions against the valve list: no mismatches found.
- Hanging order against PHP-014 section 6: electrical first, high pressure closures before suction, then bleeds and drains. It complies.
- E2 single valve isolations: FW-201 and FW-224 are the right two, with correct reasons and leak check points.
- Pressure and temperature figures: about 22 psig at the pump, 680 V peak and 189 °F warm-up limit all check.
- Zero energy checks against valve positions at the time of each check: E-7 does not prove what it claims.
- Restoration: all 23 tags come off, and fill, vent, warm-up and breaker-last order are right. One remark about the double block is wrong.
- Mark-up, both sheets: highlighting, circles, tag numbers, electrical list, clearance number and preparer name are all present and match Section D.
- Printed form: no cut-off text. Field columns and sign-off page are blank as asked.

Inspector 2:

- Built my own isolation list from M-203, the valve list, MCC-2/LP-3 and PHP-014, then compared: all 23 points match, none missing
- Checked clearance number and lock box against the log: 26-147 is next, LB-3 is free, and 21 keys fit in its 24
- Checked every valve location, size, lock device and standby position in Sections D and F against the valve list: all match
- Checked hanging order against PHP-014 5.4, 6.1 and 6.2: electrical first, MOV closed under power, high pressure side before suction. OK
- Reconciled tags: all 23 tags in D come off once in F; 21 locks, with HS-202 and IA-232 tag only. OK
- Recalculated figures: about 22 psig at the pump from 28 ft of head, about 680 V capacitor peak, 189 °F warm-up limit. OK
- Checked restoration order against PHP-014 section 8 and the standby column: fill from suction, warm up, MOV, FW-213, breaker, then AUTO. OK
- Checked both M-203 mark-up sheets for highlighting, circles, point numbers, electrical list, clearance number and preparer: right and readable
- Checked that field columns, E2 initials and the sign-off page are blank: they are
- Traced what each zero energy check proves with the valves as tagged: E-7 does not prove what it claims

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Header: clearance 26-147 (log ends at 26-146), tags 26-147-01 onward in hanging order. Work orders 26-2318, 26-2321, 26-2330 and 26-2334. Lock box LB-1, LB-3 or LB-6, since LB-2, LB-4 and LB-5 are held by active clearances. Hanging starts Mon 11/16/2026 2300, work starts Tue 11/17 0600, planned release 1800.
   - The work **agrees**
2. Electrical and control points: HS-202 in OFF with a caution tag (not isolation); MCC-2 cubicle 4B (M-202, 480 V) open and locked; LP-3 circuit 14 (M-202 space heater, energized whenever the motor is off, and the terminal box is being opened) open and locked; MCC-2 cubicle 6F (MOV-211) open and locked after the MOV has been closed under power, then the handwheel chained.
   - The work **agrees**
3. Closed and locked valves, from tracing M-203: MOV-211, FW-213, FW-214, FW-216, FW-224, FW-201, CF-251, CW-241, CW-242 and IA-231. Leaving any one out either opens a path from a live header or loses the required second valve. CV-210, FCV-222 (fails open) and PSV-208 cannot be counted as isolation. FW-011 and FW-018 are common to BFP-1 and must stay open.
   - The work **agrees**
4. Open and tagged bleeds, vents and drains: FW-212 and FW-215 (bleeds between the two pairs), FW-219 (water otherwise trapped between CV-210 and closed MOV-211), FW-205, FW-204, FW-202, FW-223, CW-243 and IA-232 (petcock, tag only). With the closures, electrical points and HS-202 this makes about 23 tagged points. FW-221 stays open inside the boundary; tagging it is optional.
   - The work **agrees**
5. Two valves with an open bleed are needed at 850 psig: MOV-211/FW-213 with FW-212, and FW-214/FW-216 with FW-215. Exactly two single valve isolations go in E2, both against 239 °F deaerator water: FW-201 (only other valve is common FW-011; 15 minute leak check at FW-202) and FW-224 (only other valve is common FW-018; leak check at FW-223). Cooling water, air and chemical feed are below the 500 psig and 200 °F limits.
   - The work **agrees**
6. Hanging order: HS-202 to OFF and motor breaker open first; MOV-211 closed before its breaker is opened; FW-213, FW-214 and FW-216 closed before FW-201, because the suction piping is 150# with a 125 psig relief valve; bleeds, vents and drains opened after the closures. BFP-1 must be steady and chemical feed lined up through CF-151 first. There is no standby feed pump during the job.
   - The work **agrees**
7. Zero energy checks: try-start at HS-202 and from any other start location, then back to OFF; 5 minute wait for capacitor PFC-202, then absence of voltage check at the terminal box, heater leads included; no flow at open vents and drains; PI-207, PI-218 and PI-234 at zero; metal below 120 °F before bolts are broken.
   - The work **agrees**
8. Restoration to standby: drains and bleeds closed, cooling water and air back, FCV-222 stroked from the DCS, fill and vent slowly through FW-201, then warm to within 50 °F of 239 °F (189 °F or hotter) before line-up. Left positions: FW-201, FW-213 and FW-224 locked open; FW-214 open; FW-216 at 1-1/2 turns; MOV-211 open with its breaker on; CW-241 open; CW-242 at 3 turns; IA-231 open; CF-251 closed. Breaker 4B goes back last with HS-202 in OFF, then HS-202 to AUTO with the Control Operator's agreement.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
