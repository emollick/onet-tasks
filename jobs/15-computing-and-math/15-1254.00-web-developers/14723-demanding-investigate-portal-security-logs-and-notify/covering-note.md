The portal has a real break-in, and it is still open. **Please send the notice to Folake now instead of waiting for 2:00.** It's a Sev 1, which her standard wants within an hour of confirming, and two fraudulent ketamine orders start being picked at 4:00.

**What happened**
- **Break-in:** someone got into the portal at 11:17 PM Saturday, during the pen test. It wasn't SSP. They can run commands on both web servers, and their last activity in the logs is 4:47 AM today.
- **Stolen records:** they took over Terry Salazar's signed-in staff session and exported full records for 71 clinics, including DEA numbers.
- **Ketamine orders:** SO-1183595 and SO-1183599, 105 units in total, leave on today's 5:30 PM courier unless Ingrid stops them.

**What I need from you**
- **Postpone tonight's 10:00 PM pen test.** Write to Alexander Santos at SSP before 8:00. Saturday's scan ran at about twice the agreed rate and overloaded one of the firewalls, and the intruder's file came in through it. The notice asks Folake to write to him herself if she can't reach you by 6:00.
- **Keep this between you, Jessica and Folake.** Her standard sends the notice to her alone. Abebe planned to ask Terry about the exports today, and the notice asks Folake to hold him off.

**The alert queue:** all 67 alerts have a disposition and a reason.

| Disposition | Alerts |
|---|---|
| Part of the break-in | 21 |
| Authorized test | 10 |
| False alarm | 27 |
| Fault | 9 |

I changed 20 earlier closures: 8 of Abebe's and 12 the system closed by itself.

**What I assumed**
- The notice goes out under Jessica's name.
- Today counts as a shipping day, because Columbus Day isn't on the runbook's holiday list.
- The 5:00 PM, 6:00 PM and 7:00 AM Tuesday deadlines are my proposals. The 4:00, 5:30 and 8:00 ones come from the runbook and SSP's letter.

**What the logs can't show:** what was in an 18.7 MB download from one server, or where the orders were being sent. The notice says so and advises treating the whole database as taken.

One separate problem is in the workbook only: clinic 20266's order sync has failed since Tuesday, so its orders may not be reaching us.

I worked only from the copies in the folder and touched nothing in production.

Files are in output/:
- SEC-07_Notice_Portal_2026-10-12.docx
- Portal_Incident_Workbook_2026-10-12.xlsx
