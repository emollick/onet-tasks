**From:** Carol Reynolds <creynolds@balsamgapfreight.com>
**To:** Wei Bradley <wbradley@balsamgapfreight.com>
**Cc:** Zachary Payne; Carolyn Robinson
**Date:** Monday, March 9, 2026, 10:06 AM
**Subject:** RSU2602 package for CHG0049317 - need it by noon Wednesday

Wei,

Zach cloned set 1 to set 2 on Friday and ran the first APPLY CHECK against TZNRB2 this morning. No bypass and no exclude, so nearly everything is held. I need you to turn it into the package we run from.

Dates: apply Thursday 3/12, SYST IPL Sunday 3/22, SYSB then SYSA on Sunday 4/12.

Three files, same form as last cycle, per MS-014:

1. **RSU2602.jcl** - the full job stream for set 2, ready to submit. Final excludes and bypasses in place.
2. **RSU2602_holds.xlsx** - the hold worksheet. Check every hold against our config and members. I want to see whether it applies to us, what gets done, when, and who does it. Don't paste in IBM's text. Grace, Luis, Olivia and Tyrone will work straight from it.
3. **RSU2602_members.txt** - the changed members, complete.

Service is frozen as of this morning, so work with what is in the global zone. I am not signing off on any error hold bypass. The CE visit stays on April 19 and I can't move it up.

Attached:
- RSU2602_apply_check.txt - Zach's output
- RSU2602_holddata.txt - holds for the candidate PTFs
- RSU2602_smplist.txt - global zone list of the same PTFs
- current_members.txt - the members as they are today, all three LPARs
- BGF_zOS_config.xlsx
- MS-014_maintenance_standard.docx
- RSU2511.jcl and RSU2511_holds.xlsx - last cycle

Carolyn takes the package to the change board at 1:00 Wednesday, so noon is firm.

Carol
