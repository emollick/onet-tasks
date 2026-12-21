# Set the production control plan for a driveshaft: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-2141.02-automotive-engineers/16422-everyday-set-the-production-control-plan-for-a/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-2141.02-automotive-engineers/16422-everyday-set-the-production-control-plan-for-a/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CP-6225\_control\_plan\_DS-6225\_rev\_C.xlsx](output/CP-6225_control_plan_DS-6225_rev_C.xlsx) · Excel workbook, 27 KB

## The covering note the AI wrote with it

Gregory, the DS-6225 control plan is done on our form, both tabs, in one workbook. It has 66 lines covering all 20 balloons, and the approval box is blank for you. It prints on 11x17, and each station's sheets start on a new page.

**Two characteristics aren't capable yet. Both are in the open items, due September 25.**

| Characteristic | Index | Until it's fixed | Action | Owner |
|---|---|---|---|---|
| Runout, station B (SC) | 1.10 | Check 100% to a .0140 shop limit, plus chart | Straighten until it reads .0075 or less, not just under .015 | Hassan Taylor |
| Paint thickness | 1.07 | Chart 5 in a row every 20 pieces | Re-aim the gun from 2.18 to 2.50 mil before the 31st; Ravi then issues interim chart limits | Ruben Estrada |

I left subgroup 14 out of tube length and subgroup 19 out of paint thickness. Both were outside the first limits, and the run log shows the cause and the fix.

**Where Ruth's terms changed the plan**
- **Balance:** every shaft is checked and recorded by serial number. That triggers our shop limit of .50 oz-in.
- **Phase:** never fewer than 10 shafts per shift.
- **Welds:** our section frequency is already tighter than hers. I added her rules on sending results and keeping sections.

**Before you sign**
1. **The first delivery looks short.** QP-09 holds each shift's shafts at op 50 until the end-of-shift weld section passes. Friday's 40 can't move on until that shift ends, so about 160 of the 200 could ship on September 4. You'd need overtime, an earlier start, or a word with Ruth.
2. **There are gage gaps.**
   - Due August 28: the weld microscope has no R&R study. The weight locating gage, the press force readout and the welder's wire feed and travel settings aren't on the gage list.
   - Due September 11: we have no undercut gage. Until we do, any visible undercut is a reject.
3. **Overspray on the seal hit 2 of 125 trial shafts.** QP-09 only calls for the first piece and 1 in 20, so the plan starts there and goes to every shaft after the first reject. I'd check every shaft from day one until the masks are fixed; that's your call.
4. **Ruth will see the open items,** including the gage gaps.

**Please confirm**
- I don't have the tube PO, so the tube straightness line points to its call-out. Please send me the value so I can put it on the plan.
- QP-09 8.2 says to chase every chart point that's out. At station B, the plan lets low X-bar points run, because lower runout is the goal and every shaft is measured anyway.
- I set the open-item owners and dates, and nobody has agreed to them yet.
- The plan has you making the 24-hour call to Ruth.
- I used the print's general ±.010 tolerance for tube OD and wall.
- I treated the two end welds as one joint design.
- The print gives no tolerance for label location, so the plan lists 6 in as nominal.
- Chidi is shown as preparer, so he should read it before you sign.

I checked the page layout in LibreOffice, not Excel. Look at the print preview before you tape sheets up.

The file is in /work/output:
- CP-6225_control_plan_DS-6225_rev_C.xlsx
