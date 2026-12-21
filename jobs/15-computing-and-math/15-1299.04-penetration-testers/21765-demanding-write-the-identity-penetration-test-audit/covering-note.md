Janet,

The IA-26-14 report (13 pages) and your one-page cover note are done. **Please don't release the report until you have made three calls today.** The first matter is in the note only, because the report goes to Larkspur and the IT teams.

1. **Graciela (4410): we may have had a real intruder on October 14, before our testing began.**
   - The admin account of a Shafter systems administrator dismissed in September was never disabled. Its last recorded sign-in was 02:31 that morning.
   - Sixteen minutes later a Shafter print server obtained a certificate in the name of a domain administrator account. That account then reached the file server holding the passport and I-9 scans.
   - None of this is in our log. I can't tell who it was or what was read.
   - The domain controller logs for that night roll over about now, so they need saving today.
2. **Gerald (6215): our own scan probably knocked out his ammonia control screen on October 27.** The engine room was off limits, but the exclusion was mistyped. There was no release. He doesn't know, and he is about to spend $6,400 on a switch. The report says this openly.
3. **Liam: we do not agree with his plan.** His first step, Thursday night, would stop handheld scanners renewing their certificates; 319 of them expire during the freeze. Our plan uses 15.5 of his 16 hours and cuts all three routes to domain control by November 24. We can't say every Critical item closes by then. The January work runs to about mid-March.

**Overall opinion:** Unsatisfactory, with four Critical findings open.

**Larkspur:** 7 of 12 scenarios detected and 2 of 12 answered within the hour, not the 9 of 12 they claim. Three of the seven alerts were silenced at our own team's request.

**Also before release:**
- One of our test certificates still works as a domain administrator and needs revoking.
- Donald's log has working passwords in clear text and is attached to this ticket. Please have it pulled.
- I suggest sending the report to the plant IT list and Larkspur only after the November 24 window.

**What I assumed:**
- Silenced alerts count as detected, because the engagement plan's definition only needs an alert to be raised.
- The due dates and our retests on November 20 and 23 are my proposals. No owner has agreed them.
- Donald's interview notes were never confirmed with the people he spoke to.

The rest of my assumptions are in the note.

Files are in /work/output:
- IA-26-14_Audit_Report.docx
- IA-26-14_Cover_Note.docx
