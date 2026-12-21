Carol,

The RSU2602 package is ready for Carolyn: the job stream, the hold worksheet and the changed members. Of the 60 PTFs, 53 go on and 7 are excluded. No error hold is bypassed. I have not run any of the jobs. RSU2602C is the proof, and it must end RC 4 or lower before RSU2602A is released.

**Excluded**

| Root cause | Why | Also held back |
|---|---|---|
| UJ97381 | Needs z15 bundle S97. We are at S83, and the April 19 CE visit is after all three IPLs. | UJ97448 |
| UJ97415 | PTF in error; the HOLDDATA names no fix. | UJ97502, UJ97529 |
| UO05207 | PTF in error; fix UO05611 was not received before the freeze. | UO05344 |

- **HIPER left off:** UJ97415 is a GRS fix that came in as HIPER, so the board should know we go without it this cycle.
- **Error holds cleared:** UJ97188 and UJ97551 also have error holds, but their fixes are in the global zone and go on in the same APPLY.

**Holds:** there are 51 system holds on the PTFs we apply. 32 apply to us, and 21 of those are covered by the scheduled IPLs. The ones that can hurt us if missed:
- **JES2 exits (me):** exits 5 and 6 must be reassembled for set 2 before the March 22 IPL, or JES2 may not start.
- **RACF (Olivia):** two new CSFSERV profiles are needed in both databases before March 22, or TLS 1.3 connections fail.
- **Spool move (Grace):** the ZBSPL3 move must either finish before 02:00 on April 12 or wait until SYSB and SYSA are both on set 2.
- **RMF Monitor III (me, then Tyrone):** Tyrone must not start it after an IPL until I have redefined that LPAR's data sets. Our config does not list their volumes, so I will take them from LISTCAT.

**Members changed**
- **IEASYS00:** SQA goes from (16,1600) to (16,1814).
- **ARCCMD00:** the +3D7 patch is removed.
- **PROFTCP:** NOZERT is added to keep today's behavior.
- **BGFAUT01:** the OSA-down tests now look at token 7.

Tyrone copies these to each LPAR just before its IPL, not earlier.

**Running the jobs:** submit them one at a time, in order B, D, C, A. If the whole file is submitted at once, B, D and C could run together. Job D is new this cycle; it allocates two RMF libraries.

**My assumptions**
- I load the members into SYSP.CHANGE.PEND, because MS-014 does not say who does.
- The change marks in the members carry today's date, 03/09/26.

Wei

Files are in output/:
- RSU2602.jcl
- RSU2602_holds.xlsx
- RSU2602_members.txt
