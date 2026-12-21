# Write the Fogelsville network outage report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 18993

> **O\*NET task:** Document network support activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the formal incident report for a bakery distribution center's network outage, using a colleague's notes, router logs, alerts, carrier emails and dispatch records. |
|:---|:---|
| Employer (invented) | Little Lehigh Baking Company, Allentown, PA |
| To hand over | Completed network incident report (Word document) |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 5.5) |
| Left for a person after the AI | **5 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Hussain, IT Manager <chussain@littlelehighbaking.com>  
> **To:** Kyle Banks <kbanks@littlelehighbaking.com>  
> **Date:** Thursday, April 16, 2026, 8:42 AM  
> **Subject:** Incident report for Tuesday's Fogelsville outage
>
> Kyle,
>
> I need the network incident report written up for Tuesday's outage at the Fogelsville DC. Jacob worked it overnight and is off until Monday the 27th, so please write it from what he left. Use our form, NET-F-07, fill in every section except the signatures, and number it NIR-2026-07. Send it back to me as a Word document by noon tomorrow. I'll sign it and send it to Alexander Vandenberg and Alejandra Weber.
>
> What I want in it:
>
> - One timeline in Eastern time, from the first failure to when Jacob closed it. The routers log in UTC.
> - Why the circuit went down and, separately, why the site didn't move to the LTE backup by itself. Jacob saved the router output but never got to work through it.
> - Every temporary change he made that morning and whether it was put back.
> - What it did to the DC, from Alejandra's dispatch log and the channel messages. Only count late trucks that the outage caused.
> - The credit Kittatinny owes us under the service order, with the times and the math. Gloria Montgomery in AP will file the claim from that section.
> - Follow-up actions, each with an owner and a date. The owners can be you, Jacob or me. Our next change window is Sunday, April 19, 10 PM to 2 AM. Nobody has touched the routers since Tuesday.
>
> Alexander runs operations and isn't a network person, so the summary has to make sense to him on its own. Keep the router detail in the cause section.
>
> Attached:
>
> - NET-F-07_Network_Incident_Report.docx (blank form)
> - jharper_notes_fogelsville.txt
> - router_captures_2026-04-14.txt
> - monitoring_alerts_2026-04-14.csv
> - Kittatinny_TT-884213_thread.eml
> - KFN-SO-20418_service_order.pdf
> - FOG_channel_messages.pdf
> - dispatch_log_FOG_2026-04-14.xlsx
>
> Thanks,  
> Christina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FOG\_channel\_messages.pdf](inputs/FOG_channel_messages.pdf) · PDF, 3 KB
- [KFN-SO-20418\_service\_order.pdf](inputs/KFN-SO-20418_service_order.pdf) · PDF, 5 KB
- [Kittatinny\_TT-884213\_thread.eml](inputs/Kittatinny_TT-884213_thread.eml) · email, 4 KB
- [NET-F-07\_Network\_Incident\_Report.docx](inputs/NET-F-07_Network_Incident_Report.docx) · Word document, 39 KB
- [dispatch\_log\_FOG\_2026-04-14.xlsx](inputs/dispatch_log_FOG_2026-04-14.xlsx) · Excel workbook, 9 KB
- [jharper\_notes\_fogelsville.txt](inputs/jharper_notes_fogelsville.txt) · text, 3 KB
- [monitoring\_alerts\_2026-04-14.csv](inputs/monitoring_alerts_2026-04-14.csv) · CSV table, 6 KB
- [router\_captures\_2026-04-14.txt](inputs/router_captures_2026-04-14.txt) · text, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NIR-2026-07\_Network\_Incident\_Report.docx](output/NIR-2026-07_Network_Incident_Report.docx) · Word document, 47 KB

NIR-2026-07\_Network\_Incident\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NIR-2026-07_Network_Incident_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NIR-2026-07_Network_Incident_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christina,
>
> The Fogelsville incident report, NIR-2026-07, is ready on form NET-F-07, with only the signatures and their dates left blank. It is a Severity 1, so under the form's 3-business-day rule it has to reach Alexander by tomorrow, Friday, April 17.
>
> **Two things can't wait for Sunday**
> - **The LTE backup still won't take over by itself.** The setting that triggers the switch is missing from the main route on both routers. It was there in the January 11 backups. It most likely dropped out at the February 22 cutover, when the circuit addresses changed. The fix and a failover test are set for Sunday's window.
> - **Alarms page only Jacob's phone, and he is off until April 27.** Action 1 changes that tomorrow.
>
> **Main findings**
> - **Outage:** The DC was without service for 1 h 50 min, from 04:17 to 06:07. It ran on LTE until 10:48, and Jacob closed the incident at 11:30.
> - **Late trucks:** Nine were late because of the outage. I counted Route 18, which waited at the dock behind two trucks the outage had delayed. I left out Route 8 (driver late, gone before the failure) and Route 21 (liftgate).
> - **Credit:** Kittatinny owes \$296.25, which is 25% of \$1,185.00. The service order counts from when the ticket was opened, so the claim runs 05:16 to 10:26, not from 04:17. Gloria must file by May 14.
> - **Temporary changes:** All were put back. Jacob's files don't show whether the routers' saved startup settings match what is running now, so that check is part of Sunday's work.
>
> **Please check before you sign**
> - **Follow-up owners and dates are my proposals.** Sunday's work is all Kyle's because Jacob is away. You have two actions due April 24: asking Kittatinny for link loss forwarding (free) and getting the claim to Gloria. Action 1 also makes you the second person paged if nobody acknowledges within 5 minutes.
> - **Jacob's name on the February change:** The router records show he made the last change that night. The report cites only the change number, CHG-0219, so you can decide whether to raise it.
> - **Jacob has not reviewed the report.** Where his notes differed from the logs by a few minutes, I used the logs.
>
> The report is at `output/NIR-2026-07_Network_Incident_Report.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 2 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Times, causes, late trucks and the \$296.25 credit all match the source records, and the form is complete. The missing login detail belongs in the separate on-call instructions Kyle still has to write, so the report can be signed.
- **Nothing** (the middle answer). Times, causes, late trucks and the \$296.25 credit match the records. The manual switching line is only a summary of steps Kyle will write out himself, so its missing login detail does not hold up signing.
- **Nothing**. Times, causes, late trucks and the \$296.25 credit all match the source files, and every section is filled in. The missing login detail sits in a to-do item whose owner, Kyle, still has to write out the full steps.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In follow-up action 2, tell on-call staff to log in to the Allentown router first, then connect from there to the Fogelsville router at 10.250.99.2.
- **5 minutes** (counts). In follow-up action 2, tell on-call staff to log in to the Allentown router first, then connect from there to the Fogelsville router at 10.250.99.2 and continue the steps.
- **6 minutes**. In follow-up action 2, tell on-call staff to log in to the Allentown router first, then connect from it to the Fogelsville router at 10.250.99.2.

**Confirmed mistakes**

Mistakes that matter:

1. The interim steps for switching to the backup by hand say to reach the Fogelsville router at 10.250.99.2, but not that you must log in to the Allentown router first and connect from there. A direct connection from a PC would fail during an outage. *(missing)*

The verdict: A clear, accurate report: the timeline, both causes, late trucks, temporary changes and \$296.25 credit all match the records. Its one real gap is in the interim manual-switch steps, which leave out a login step the on-call person would need during another outage.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves from the router output why the backup never took over, and gives the exact corrected line for each router. | It proves why the backup never took over, comparing January and April router settings and giving the exact corrected lines for both ends. | It proves from the router records why the backup never took over, and gives the exact corrected lines for both routers. |
| What holds it back | The stopgap steps for switching by hand omit that you must log in to the Allentown router first to reach Fogelsville. | The interim manual switchover steps omit that you must log in to the Allentown router first to reach Fogelsville during an outage. | The interim manual switch steps omit logging in to the Allentown router first, so an on-call person following them could get stuck. |
| Why this grade | Times, late trucks, the \$296.25 credit and the cause all match the source files, and the summary suits a non-technical reader. The one real gap is a missing login step in a short-lived stopgap, easily added. | Times, late trucks and the \$296.25 credit all match the source files, and the backup failure is correctly explained. One interim instruction lacks a login step, but the report can be signed and sent nearly as is. | Times, late trucks, the \$296.25 credit and both causes match the source files, and the summary is plain. The fix and test are sound. One missing login step in a stopgap instruction is easily added. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The times, cause, late trucks, temporary changes and \$296.25 credit all match the records, and every section is filled in. The slips are small: Kyle still has to write out the manual-switch steps himself, and nobody's decision changes.
- **Nothing** (the middle answer). Every section is filled in, and the times, causes, late trucks and \$296.25 credit match the records. The small slips change no decision, and the engineer still has to write out the manual-switch steps as his own task.
- **Nothing**. The times, causes, late trucks, credit claim and repairs all match the records, and the form is complete. The small slips change no decision, and the on-call instructions still have to be written out separately anyway.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In follow-up action 2, tell on-call staff to log in to the Allentown plant router first and connect from there to the warehouse router's backup address, 10.250.99.2.
- **5 minutes** (counts). In follow-up action 2, tell on-call staff to log in to the Allentown plant router first, then connect from it to the warehouse router at 10.250.99.2.
- **5 minutes**. In follow-up action 2, tell on-call staff to log in to the plant router (ALN-RTR01) first, then connect from it to the warehouse router at 10.250.99.2.

### Confirmed mistakes

Mistakes that matter:

1. The interim steps for switching to the cellular backup by hand give the warehouse router's backup address but not that it must be reached from the plant router. Connecting directly during a line failure would not work, so on-call staff could get stuck. *(missing)*

Slips that would do no harm:

1. The cover message says the missing backup setting "can't wait for Sunday", then says the fix is set for Sunday. It never mentions the stopgap manual-switch steps due April 17, so the manager may wonder what is needed sooner. *(wording)*
2. The timeline says Jacob found the cause of the slow scanning at 06:41. That is when the complaint came in; he wrote "Looking" at 06:43, so he found it between then and 07:04. *(fact or figure)*

The verdict: A complete, accurate report: the causes, the nine late trucks, the temporary changes and the \$296.25 credit all match the records. The main flaw is that the stopgap instructions for switching to the backup by hand leave out a step on-call staff would need.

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
| What it does best | It proves why the backup failed on both routers, showing the old, current and corrected settings side by side with log evidence. | It proves from the router records exactly why the backup never took over, and gives the corrected lines to enter on both routers. | It proves from the router records why the backup never took over and gives the exact corrected lines for both ends. |
| What holds it back | The interim manual-switch steps do not say the warehouse router must be reached through the plant router, which could delay on-call staff. | The interim manual-switch steps omit that the warehouse router must be reached from the plant router, which could stall on-call staff. | The stopgap manual-switch steps omit that the warehouse router must be reached from the plant router, which could stall on-call staff. |
| Why this grade | The times, nine late trucks, \$296.25 credit and both causes are right and sourced, and the summary suits a non-technical reader. One interim instruction lacks a detail, but the manager could sign and send this. | The times, late-truck count, credit and cause all match the source files, and the summary suits a non-technical executive. One stopgap step needs an added sentence, but the manager could sign and send this almost unchanged. | The times, late-truck count, \$296.25 credit and cause all match the records, and every form section is filled. One stopgap instruction needs a clarifying line, but the manager could sign and send this report. |

<details>
<summary>1 report that did not hold when checked</summary>

- Action 3 has Kyle check that startup matches running 'first', then add track 10. It never says to save the configuration after the change. Section 6 says this check means a reboot cannot bring back a bad configuration, but a check alone does not do that. Once track 10 is added, running and startup differ again until saved, and a reboot would drop the fix.
  - Dropped: Saving after a change is routine for Kyle, who does the work. The action is a summary line, not a procedure, and it states nothing false.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted the router logs from UTC to Eastern (-4 h in April, -5 h in February) and checked every timeline row against logs, alerts, emails, channel and notes: all match except the 06:41 row
- Recomputed durations: 1 h 50 min, 4 h 41 min and 6 h 9 min are correct
- Recounted the alarms: 22 FOG devices plus the circuit sensor, correct
- Recalculated the dispatch log: nine outage-related late trucks, 584 min, 170 racks, 65 min average; leaving out Routes 8 and 21 and counting Route 18 is correct
- Compared the January 11 and April 14 route lines: track 10 is missing on both routers, and the 'Needed' lines use the right new addresses
- Recalculated the credit: 05:16 to 10:26 = 310 min, 25% band, \$296.25, claim by Thursday May 14; account, circuit, ticket and email address are correct
- Checked the temporary changes: all five listed, with correct made and put-back times
- Checked the failover test method: shutting one end leaves the far port up, so it does test the tracking
- Walked through the interim manual-switch steps in action 2 against the captured routing: the access step is incomplete
- Checked the form: all sections filled, help text removed, signatures left blank, weekdays correct; page images are readable with no overlaps

Inspector 2:

- UTC to Eastern conversion of every router log line cited (UTC-4 in April, UTC-5 for the Feb 22/23 changes): all correct
- Durations: 1 h 50 min, 4 h 41 min, 6 h 9 min and 310 min all recalculate correctly
- Dispatch log recalculated: 11 trucks over 15 min late; Routes 8 and 21 correctly excluded; 9 trucks, 584 min, 65 min average and 170 racks all correct
- Credit checked against Schedule B: 05:16 to 10:26 is 5 h 10 min, 25% of \$1,185.00 = \$296.25, claim by Thursday May 14, 2026: all correct, with the right account, circuit, ticket and billing address
- Failover cause checked against the captures and Jan 11 backups: 'track 10' is missing from the main route on both routers, and the quoted config lines and 'Needed' lines are correct with the new addresses
- Temporary changes: all five found in the notes, logs and alerts, with correct made and put-back times; the unsaved startup configuration caveat is sound
- Alert IDs, device count (22 plus the circuit) and page/acknowledge times match the CSV
- Timeline rows checked against the notes, channel, emails and logs: all match except the 06:41 Jacob Harper row
- Follow-up actions: each has one permitted owner and a date; router work falls in the April 19 window; the failover test method suits a circuit without link loss forwarding
- Form completeness: every section filled, help text removed, signatures and dates left blank
- All seven page images viewed: no clipped, overlapping or unreadable content
- Weekdays and the 3-business-day deadline (April 17) in the report and message are correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Users without service: 04:17 to 06:03 Eastern, 1 h 46 min. Router track-down at 08:17:56 UTC and carrier fault time 04:17; service returned when ALN-RTR01 Gi0/0/2 was shut at 10:03:12 UTC. WMS transactions and the DC confirm at 06:07. Severity 1 under the form.
   - The work **differs, and the work is right**: Uses 06:07, when users and WMS confirmed service; it also states the network path returned at 06:03.
2. On LTE backup: 06:03 to 10:48, 4 h 45 min, including about 28 min of slow service (06:39 to 07:07) caused by the hourly camera replication job. Moving back caused a drop of about 43 s (14:47:29 to 14:48:12 UTC). Incident closed 11:30.
   - The work **differs, and the work is right**: 4 h 41 min follows from the 06:07 user-restoration time; slow period, brief drop and closing time all match.
3. Cause of the circuit failure: a contractor on a water main repair cut Kittatinny's 144-count cable on Schantz Road between the Trexlertown and Kuhnsville hubs. Circuit down 04:17 to 10:26, 6 h 9 min.
   - The work **agrees**
4. Why LTE did not take over: the primary static routes on BOTH routers have no 'track 10'. The 11 Jan backups have it; it is missing since the 22 Feb 100M cutover (CHG-0219, last config change 03:33 and 03:41 UTC Feb 23). Track 10 went down correctly, but the handoff ports stayed up/up, so the static routes stayed in the table and the AD 250 backup routes were never used. No failover test since Dec 7.
   - The work **agrees**
5. Fix for the Apr 19 window: put 'track 10' back on FOG-RTR01 'ip route 0.0.0.0 0.0.0.0 10.250.10.1 name KFN-EPL-PRIMARY' and ALN-RTR01 'ip route 10.20.0.0 255.255.0.0 10.250.10.2 name FOG-VIA-KFN-EPL', remove any untracked copies, then test failover. Jacob is away until Apr 27, so he cannot own work in that window.
   - The work **agrees**
6. Temporary changes, all put back: FOG-RTR01 Gi0/0/0 shut 05:52, restored 10:47; ALN-RTR01 Gi0/0/2 shut 06:03, restored 10:48; KFN-EPL sensor paused 06:12, resumed 10:44 (notes say about 10:47); FOG-NVR01 replication paused 07:04, resumed 11:25.
   - The work **agrees**
7. DC effect: 9 trucks late because of the outage (routes 4, 7, 11, 12, 15, 16, 17, 18, 22), by 41 to 95 min, worst route 22. 11 were over 15 min late, but route 8 (driver late) and route 21 (liftgate) are not outage related. 212 lines keyed from paper, 3 mispicks, 14.5 overtime hours, one refused stop (5 racks) redelivered Apr 15.
   - The work **agrees**
8. Service credit: \$296.25. Under B.2 the outage runs from ticket opening 05:16 to restoration 10:26 = 5 h 10 min, in the 4 to 8 hour band, 25% of \$1,185.00 MRC. Written claim to billing@kittatinnyfiber.net, account 330-7718, by May 14, 2026.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
