Linh,

The standard, the register and the one-page Council memo are done. Every live column in both catalogs has a v3.0 name: 488 in EDW and 211 in SSI. I checked the register against the catalogs and ran both rename weekends on a test copy of the EDW table structures. No name collides and every name is within its limit.

**What the rules produced**
- **Columns:** 79 EDW columns change name. October takes 37 of Justin's 38, and February takes 42 of his 45.
- **Tables:** 17 EDW tables change name, 13 in October and 4 in February.
- **CO now means change order.** It is on 18 live columns, against 14 for company. Company becomes COMP and workers' compensation becomes WC. People will notice this more than anything else.
- **Names stay at 30 characters.** Wanda's test passed because DWDEV has a newer compatibility setting than DWPRD. LoadGen adds characters to table names, so the limit is 22 for dimensions and 18 for facts. Columns in type 2 dimensions stop at 28.
- **Justin's six failing facts** are all over 18, which is why they fail every month. All six get shorter names in October.

**What I decided**
- D_CO, COMP_CD, CO_NO in F_AP_INV and CO_KEY in F_SUB_PMT come back with new meanings. Each gives up its old meaning in October and takes the new one only in February, so old code fails instead of returning wrong rows.
- Norbank and CertWage stay on views until 31 March 2027, past the end of their notices, so they change their code once.
- SSI overtime and double time hours are already multiplied for payroll, so they do not share a name with ours.
- D_SITE.OWNR_KEY becomes OWNR_CUST_KEY, which keeps the plant owner distinct from the customer billed.
- I granted two of the 11 requests: required column comments, and the year-end freeze on F_PAYROLL.

**What needs watching**
- **Comp Fund:** no view can protect it, because the two tables it reads keep their names. Julie needs its written agreement by 9 October.
- **Notices:** for October to hold, First Comite's must go out by 9 September and the Comp Fund's by 24 September.
- **SSI:** subcontractor payments point to a subcontractor table that does not exist in SSI_DW. Also, 139 SSI columns have no description, and the new comment rule requires one. Christian has to settle both before the first load.

I put "Data Architecture" as owner of the standard and sender of the memo. Add a name if Sharon wants one.

Files are in output/:
- DW-STD-001_v3.0.docx
- DW-STD-001_v3.0_register.xlsx
- Council_memo_2026-08-27.docx
