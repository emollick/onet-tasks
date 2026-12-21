# Verify network segmentation and script the fixes: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/14669-everyday-verify-network-segmentation-and-script-the/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1299.08-computer-systems-engineers-architects/14669-everyday-verify-network-segmentation-and-script-the/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [DFM-NS-02-F1\_Segmentation\_Verification\_2026.xlsx](output/DFM-NS-02-F1_Segmentation_Verification_2026.xlsx) · Excel workbook, 22 KB
- [DFM-NS-02\_Change\_Script\_2026-03-28.txt](output/DFM-NS-02_Change_Script_2026-03-28.txt) · text, 25 KB

## The covering note the AI wrote with it

Amanda, the verification form and the change script are ready. As of Monday morning's exports, 64 of the 73 rows pass and 9 fail. That comes to nine findings: 3 High, 4 Medium and 2 Low, each with an owner and a date.

**Your decision, by Friday, March 27 (F-01, High)**

Should the ops desk's access to the historian end, or be extended? Their exception, EX-03, expired June 30, 2025, but the access is still in use: 61,934 hits since March 29, 2025, the last on Monday morning, March 16. The exports don't show which of the three PCs, or how often each did. Hassan can pull that from the policy 43 log if you want it first.
- It was meant to last until the same screens were on the new reporting server, MEAS-RPT01. I'd ask Ebony Sullivan whether they are live.
- If they are, end it. Hassan then disables policy 43 as a separate change, because the standard keeps it out of this script. I put Tuesday, March 31 in the form for that. The date is my proposal, so please confirm it with him.
- If not, extend it to a fixed date and enter that date in the exceptions register.
- I expect this to be the only row still failing after the 28th.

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
- **Paths that may be in use:** F-02, F-03 and F-04 all close paths something may rely on. Hassan should do the checks in section 1 of the script by Friday the 27th and tell you what he finds.
  - F-02 and F-03: the firewall log will show any other use.
  - F-04: no log records this traffic, so he needs to ask James Fowler whether any camera, door, UPS or sensor device connects to lab equipment. Anything that does will stop on Saturday.
- **Log space:** F-08 turns back on logging that was switched off last June because it was filling the log disk. If there isn't room, he'll hold that part and tell you, and F-08 stays open.
- **Probes:** The standard asks for probes from every zone, so the script lists them. He'll need a VPN-Staff user and a VPN-Techs user for a few minutes that morning.
- **Testing:** I checked the changes and rollback against a model built from Monday's exports, not on the live equipment. His probes on the 28th are the real test.

**Before it goes to Samuel**
- I entered Minh Taylor as verifier, dated March 17. Please correct the date if needed; the approval date is blank for you.
- After the 28th, and once F-01 is settled, the findings' status column needs updating before the form goes out by March 31.
- Samuel may ask about row D-11. It passes, but something in SCADA tried to reach the internet 93,127 times since last March, about 265 a day, all blocked. The exports don't say what. The script asks Hassan to look up the source and send it to you.
- The customer file-transfer list has four entries. The standard doesn't list customer addresses, so I couldn't confirm them.

Files are in output/:
- DFM-NS-02-F1_Segmentation_Verification_2026.xlsx
- DFM-NS-02_Change_Script_2026-03-28.txt
