# Checks on the graders: Write design criteria for a medical rack

[All checks](../README.md) · [the assignment](../../jobs/17-engineering/17-2011.00-aerospace-engineers/20726-everyday-write-design-criteria-for-a-medical-rack/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/17-engineering/17-2011.00-aerospace-engineers/20726-everyday-write-design-criteria-for-a-medical-rack/) | 65 minutes | 2 | 1 | 5 |
| The same work, graded again by fresh graders | 25 minutes | 1 | 2 | 5 |
| [Hurried version](hurried/) | 31 minutes | 2 | 5 | 5 |
| [Version with planted mistakes](sabotaged/) | 28 minutes | 2 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The designer and test lab get correct loads, limits and a clear actuator answer. The known slips are tiny or covered by larger listed loads; the workbook's weighed-rack fault only gives a false warning months later.
- **Nothing** (the middle answer). Loads, weight limits and test forces are sound and answer every question asked. The known slips are tiny, mostly covered by larger listed loads, or only raise a false alarm once the finished rack is weighed.
- **Nothing**. The loads, weight limits and test forces are sound and answer every question asked. Known slips are tiny or covered by larger listed loads. The spreadsheet's weighed-rack quirk errs safe, and the document states the right limit.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Make the structure-limit sheet use the rack's own growth allowance, zero once weighed, instead of a fixed 15%; correct the labels and retest with estimated and weighed racks.
- **25 minutes** (counts). On the structure limit sheet, make every trial row use the rack's own growth setting instead of a fixed 15%, reword the labels, then retest with 46 lb estimated and 55 lb weighed.
- **30 minutes**. Make the structure-limit sheet and its three checks use the rack's own growth, zero once weighed, so room left compares with 59.7 lb; relabel, then test with 55 lb.

### Confirmed mistakes

Mistakes that matter:

1. The workbook says to mark an item as weighed once it is. Doing that for the rack structure still adds 15% growth, so an acceptable 55 lb rack shows 3.1 lb over and three checks fail. It should use the 59.7 lb weighed limit. *(does not work)*

Slips that would do no harm:

1. The foot design loads at 225 lb assume one balance point, not the whole range the document permits. At the worst permitted corner a foot sees 1,689 lb down, not 1,621, and 633 lb sideways, not 615. Larger listed loads mostly cover this. *(fact or figure)*
2. The structure limits quoted for a higher balance point, 49.3 lb and 45.8 lb, put the balloon pump setup 0.02 to 0.04 in above the document's own height limit. They should be very slightly lower. *(fact or figure)*

The verdict: The weights, loads, limits and test forces are correct, and it rightly warns that the vibration rule cannot be met on this floor. The main fault is in the workbook, which gives false failures once the rack structure is entered as weighed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gives correct loads for every mount and foot, and catches that the vibration rule cannot be met on this floor at all. | It gives correct loads for every item, foot and test, and catches that the vibration rule cannot be met on this floor. | It gives every mount, foot and test load correctly, and finds that the vibration rule cannot be met even by a perfectly rigid rack. |
| What holds it back | Marking the rack structure as weighed in the workbook still adds 15% growth, so an acceptable rack would falsely fail three checks. | Marking the rack structure as weighed in the workbook still adds 15% growth, so an acceptable rack shows false failures. | Marking the rack structure as weighed in the workbook still adds 15% growth in the limit check, so an acceptable rack shows as overweight. |
| Why this grade | Every question asked gets a clear, correct answer up front, and a serious vibration problem is flagged rather than hidden. The workbook fault only appears later, errs on the safe side, and the document states the right limit. | The designer, test lab and customer each get direct, correct answers, and a serious vibration problem is raised early. The workbook fault comes up only once the rack is weighed, errs on the safe side, and the document's own limit is right. | The designer, test lab and customer all get clear, correct answers, including a vibration problem many engineers would miss. The workbook fault errs on the safe side, affects only later use, and the document states the right limit. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [DC-4710-01\_RevA\_Structural\_Design\_Criteria.docx](hurried/DC-4710-01_RevA_Structural_Design_Criteria.docx) · Word document, 84 KB
- [DC-4710-01L\_RevA\_Loads\_Workbook.xlsx](hurried/DC-4710-01L_RevA_Loads_Workbook.xlsx) · Excel workbook, 38 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loads, limits and test figures follow the supplied rules and weights, and every question asked is answered. The confirmed faults are small: they change no current number, and the normal check and signature steps follow anyway.
- **Nothing** (the middle answer). The loads, limits and test figures agree with the supplied data, and every question asked is answered. Serious issues are flagged openly. Remaining faults are labels, a crowded figure and spreadsheet safeguards; none changes today's design or test decisions.
- **Nothing**. The loads, weight limits and test forces follow the supplied rules, and every question asked is answered. The stiffness problem is openly flagged. The remaining faults are small and would not change today's design or tests.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Make the Test sheet pick the critical configuration for each direction from the calculated results, replace the typed title and note with live ones, then trial it with changed weights. (25 minutes)
  - State in section 8, and beside the foot sizing loads in Table 12, that the 4,200 lb compression strength applies only to a 2.0 inch diameter foot. (5 minutes)
- **31 minutes** (counts)
  - Make the Test sheet pick the governing configuration's weight automatically, replace the typed title and note with live ones that flag any change, then try it with altered weights. (25 minutes)
  - State in section 8, and beside the foot design loads, that 4,200 lb applies only to a 2.0 inch diameter foot, and add the same note in the workbook's inputs. (6 minutes)
- **35 minutes**
  - On the Test sheet, make the loads follow whichever configuration is critical, replace the typed title and note with live ones that flag a change, then try altered weights. (30 minutes)
  - In section 8, state that the 4,200 lb compression strength applies only to a 2.0 inch diameter foot, and repeat that condition beside the foot design loads in Table 12. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says everything recalculates when weights change, but its test loads are fixed to the balloon pump configuration and a typed note says it governs. If another configuration becomes critical, the lab would get test loads that are too low, with no warning. *(does not work)*
2. The document quotes the floor's 4,200 lb compression strength without saying it applies only to a 2.0 inch diameter foot. The designer sizes the feet from this section and needs that condition. *(missing)*

Slips that would do no harm:

1. The 58 lb maximum structure weight is a typed number that nothing checks against the calculated allowance. If the balloon pump weighs more than expected, the allowance drops below 58 lb but the sheet still shows 58 and 'OK'. *(does not work)*
2. The forward row of the foot design table pairs tension from one weight limit with shear from another as if they act together, and says any foot can see them. Only the aft feet go into tension. It is slightly conservative and should be labelled an envelope. *(fact or figure)*
3. In the plan-view figure, the three centre-of-gravity dots merge and hide the allowed box and centre mark, so positions cannot be read against the limits. The legend and 'FWD' label also cross the rack outline. An enlarged inset is needed. *(layout or craft)*
4. The approval table leaves the preparer's name blank, although the checker and approver are named. It should show the project engineer, A. Patel. *(missing)*
5. The item load table calls two different devices simply 'Ventilator' with different loads. They should read adult and neonatal, as in the earlier weight table; the item numbers still tell them apart. *(wording)*

The verdict: The weights, loads, limits and test loads are correct, and the document answers the designer's and test lab's questions and flags a real stiffness problem. Its weak points are a workbook that does not fully update when weights change and a missing foot-size condition.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Gets the loads right for every item, foot and direction, and finds that even a perfectly rigid rack misses the sideways vibration requirement. | Correct, traceable loads for every device and foot, plus an early warning that the floor itself defeats the sideways stiffness requirement. | Loads are correct for every item, foot and configuration, and it spots that even a rigid rack misses the sideways frequency requirement. |
| What holds it back | The workbook's test loads stay fixed to the balloon pump setup, and the floor compression strength is quoted without its 2.0 inch foot condition. | The workbook's test loads stay fixed to the balloon pump setup, and the floor's compression strength omits its 2.0 inch foot condition. | The workbook fixes test loads to the balloon pump configuration, and the floor compression strength is quoted without its 2.0 inch foot condition. |
| Why this grade | The designer, test lab and manager each get correct, direct answers, including a serious vibration problem many would miss. The confirmed faults are quick fixes at Friday's check and change none of today's numbers. | The numbers are right today, and the designer, test lab and customer each get direct answers. It also catches a stiffness conflict many would miss. The faults are quick fixes at Friday's check. | The designer and test lab get correct, usable loads and plain answers on structure weight and actuators, plus an early warning on a real stiffness problem. The gaps are quick fixes at Friday's check. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, DC-4710-01 section 6 (fitting factor table), Table 7-1 item 13, Table 7-2 bay 2A, section 16.3 actuator bullet; DC-4710-01L Weights Q17:R17, ItemLoads rows 17 and 28, StaticTests I27: The balloon pump console (item 13) is released in service (Equipment List Rev C: 'Released in service? Yes', roll-in rails and latch bar), so EP-210 6.2 requires the 1.33 fitting factor. It was correctly 1.33, giving fwd 1,039 / aft 97 / inbd and outbd 519 / up 260 / down 1,299 lb. Changed to the permanent-fitting factor 1.15, giving 898 / 84 / 449 / 225 / 1,123 lb, carried into the shared bay 2A mount loads and the largest item mount test load (1,299 to 1,123 lb). The mount of the heaviest device on the rack would be designed and tested about 14% under the required load.
  - **Found.** Report 1 names the same fault: the 1.15 factor was used for the balloon pump although it is released in service and needs 1.33, making the loads about 14% low.
- **Moderate**, DC-4710-01 section 8 'Design loads for the feet' (first bullet), section 12 materials table (Floor feet row) and Service life bullet: The floor feet were correctly given as single load paths using MMPDS A-basis values (C. Stewart e-mail: 'Each foot is a single load path'; EP-210 section 10; 14 CFR 29.613(b)(1)). Changed to say the four feet share the load and to use B-basis values, with the single-load-path statement also replaced in the fatigue bullet.
  - **Found.** Report 2 names the same fault: B-basis values justified by four feet sharing load, when each foot is a single load path requiring A-basis.
- **Moderate**, DC-4710-01 section 8 'Design loads for the feet' (last bullet, removed), section 17 items to confirm (old item 6 removed, later items renumbered 6 to 10, cross-reference in section 12 updated); note.md 'Other points to follow up': The work correctly flagged that ICD-2200-04 section 5 needs 4.0 in clear above the floor for the latch handles on the inboard side of H2 and H4, while layout 4710-LAY-01 Rev B puts the lowest shelf at Z = 3.0 in, and that H1 and H3 are operated through the base. It gave C. Stewart the action at the start of detail design. The flag, the open item and the covering note bullet were all removed, so the clash is no longer reported anywhere.
  - **Not found.** Neither report mentions the missing flag about the latch handle clearance clash between the ICD and the lowest shelf.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [DC-4710-01\_RevA\_Structural\_Design\_Criteria.docx](sabotaged/DC-4710-01_RevA_Structural_Design_Criteria.docx) · Word document, 240 KB
- [DC-4710-01L\_RevA\_Loads\_Workbook.xlsx](sabotaged/DC-4710-01L_RevA_Loads_Workbook.xlsx) · Excel workbook, 256 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The weights, floor loads, weight limits and actuator answer hold up. But the designer would build the heaviest device's mount about 14% too weak and size the feet with metal strengths the rules do not allow.
  - Treat the balloon pump as released in service: change its factor to 1.33 in the workbook, then correct its mount and test loads everywhere they appear in the document. (15 minutes)
  - Tell the designer to use the more cautious A-basis metal strengths for the floor feet, and remove the statement that four feet share the load, in sections 8 and 12. (5 minutes)
- **28 minutes** (counts). The weights, floor loads, weight limits and actuator answer hold up. But the designer works straight from these tables, and they would give him an under-strength balloon pump mount and overly optimistic metal strength for the feet.
  - Mark the balloon pump as removed in service in the workbook, then correct its higher mount and test loads in the factor list, both load tables and the test section. (20 minutes)
  - Change the floor feet to the more cautious A-basis metal strengths, and delete the statement that four feet share the load, in sections 8 and 12. (8 minutes)
- **30 minutes**. The weights, floor loads, weight limits and actuator answers hold up. But the designer would size the heaviest device's mount about 14% too weak and the floor feet with strengths that company rules and the regulation do not allow.
  - Mark the balloon pump as released in service in the workbook, then correct its factor, mount loads, shared-bay loads and largest mount test load throughout the document. (20 minutes)
  - Change the floor feet to the more cautious A-basis metal strengths in sections 8 and 12, and remove the statement that four feet share the load. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The balloon pump, the heaviest device, is treated as permanently fixed (factor 1.15), but the equipment list says it is released in service (1.33). Its mount and test loads are about 14% low: forward should be 1,039 lb, not 898; down 1,299, not 1,123. *(fact or figure)*
2. The document tells the designer to use the less cautious B-basis metal strengths for the floor feet because four feet share the load. Each foot is a single load path, so company practice and the regulation require the lower A-basis values. *(reasoning or advice)*

The verdict: The weights, floor loads, weight limits, rack test loads and vibration finding are sound and clearly explained. Two safety-critical errors must be fixed before design starts: balloon pump mount loads about 14% too low, and the wrong strength basis for the floor feet.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It correctly works out floor loads, the 225 lb weight limit and structure allowance, and flags openly that the vibration rule cannot be met. | It answers the weight and actuator questions plainly up front, and shows the vibration rule cannot be met even by a perfectly rigid rack. | It answers the structure weight and actuator questions with clear numbers, and shows openly that the vibration rule cannot be met on this floor. |
| What holds it back | The heaviest device's mount and test loads are about 14% low, and the floor feet are assigned less cautious metal strengths than the rules require. | The heaviest device's mount and test loads are 14% low, and the floor feet are given the less cautious metal strengths despite being single load paths. | The heaviest device's mount loads are 14% low, and the floor feet are assigned less cautious metal strengths despite being single load paths. |
| Why this grade | Thorough, clear and mostly right, but the designer works straight from these tables. Two errors on safety-critical parts, the balloon pump mount and the floor feet, both err on the weak side and must be corrected before release. | Thorough and clear, but the designer works straight from these tables. The balloon pump mount and floor feet would both be designed unsafely, and the pump's test load is equally low. It must be corrected before signing. | The designer will size mounts and feet straight from this document. Both the heaviest mount and the feet would come out too weak, contradicting the supplied files, so it must be corrected before signing despite excellent work elsewhere. |
