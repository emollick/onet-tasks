**From:** Terrence Brown, IT Director <tbrown@henryforkinterconnect.com>
**To:** Minh Olson, Database Architect
**Cc:** Earl Ryan
**Date:** Tuesday, July 14, 2026, 8:12 a.m.
**Subject:** FW: LumaTest results into Corvane

Minh,

Jacqueline's request is below. I want two files by noon Friday, July 17.

1. **LumaTest_to_Corvane.sql** One T-SQL script with everything that goes on the Corvane side: new fields, tables, crosswalks, the view for Quality, and the procedure the job calls. Earl runs it in CORVANE_TEST on Monday and in CORVANE after that, without editing it.
2. **LumaTest_to_Corvane_mapping.xlsx** The field mapping, covering every column we fill in Corvane and every LumaTest column we leave behind, and the code crosswalks. Then the result we should get from the July 6 to 10 extract, run as one load: one line per inspection sent (reference, serial, work order, local time, employee, disposition, worst losses, number of readings), every exception with its reason, and counts that account for all the unit results in the extract.

Earl will compare the procedure's output with your workbook line by line, so the two must agree exactly.

Stay inside chapter 7 of the Corvane guide. I will not lose vendor support over this. The July 9 decisions are settled; build to them as written. If you had to make a call they don't cover, say so in the script header, briefly.

The linked server, the Agent job and the certificate form are Earl's.

Terrence

---

**From:** Jacqueline George, Quality Manager
**Sent:** Monday, July 6, 2026, 4:40 p.m.
**To:** Terrence Brown
**Cc:** Jeanette Graham
**Subject:** LumaTest results into Corvane

Terrence,

We still retype final test results from LumaTest into Corvane before Jeanette can print certificates. In June two low-loss cords went out that had passed at the station's 0.30 dB limit. That customer's spec is 0.20. Corvane had the right spec and never saw the readings.

I need every final test in Corvane without retyping, judged against the customer's spec, with anything out of spec stopped before it ships.

Jacqueline George
Henry Fork Interconnect, Inc., Hickory, NC
