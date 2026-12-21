Amanda, the verification form and the change script are ready. As of Monday morning's exports, 64 of the 73 rows pass and 9 fail. That comes to nine findings: 3 High, 4 Medium and 2 Low, each with an owner and a date.

**Your decision, by Friday, March 27 (F-01, High)**

Should the ops desk's access to the historian end, or be extended? Their exception, EX-03, expired June 30, 2025, but the three PCs still use the access daily.
- It was meant to last until the same screens were on the new reporting server, MEAS-RPT01. I'd ask Ebony Sullivan whether they are live.
- If they are, end it. If not, extend it to a fixed date.
- The standard keeps this out of Hassan's script, so ending it would be a separate change. I expect this to be the only row still failing after the 28th.

**What Hassan will fix on March 28**

| Finding | Severity | Problem |
|---|---|---|
| F-02 | High | The customer portal server can reach the reporting server on every service, not just the approved one |
| F-03 | High | Any lab or facilities device can reach the measurement application; only the lab information system should |
| F-04 | Medium | Facilities devices can reach the lab freely because a switch filter was never applied |
| F-05 | Medium | The gas chromatographs still have open internet access under an exception that expired in November |
| F-06 | Medium | Lab and facilities logs are blocked from the log server |
| F-07 | Medium | Backups of the reporting server are blocked |
| F-08 | Low | Three firewall policies don't log every session |
| F-09 | Low | Two policies disabled last year are due for deletion |

**Before the window**
- **Log check:** Hassan should do the checks in section 1 of the script by Friday the 27th. F-02 and F-03 close paths something may be using, and the exports can't show that. He'll tell you if he finds anything.
- **Testing:** I checked the changes and rollback against a model built from Monday's exports, not on the live equipment. His probes on the 28th are the real test.

**Before it goes to Samuel**
- I entered Minh Taylor as verifier, dated March 17. Please correct the date if needed; the approval date is blank for you.
- After the 28th, the findings' status column needs updating before the form goes out by March 31.
- The customer file-transfer list has four entries. The standard doesn't list customer addresses, so I couldn't confirm them.

Files are in output/:
- DFM-NS-02-F1_Segmentation_Verification_2026.xlsx
- DFM-NS-02_Change_Script_2026-03-28.txt
