Maxine, **please deal with your PC first, today.** The log shows what looks like malware running under your login on WS02.

- **What happened:** On August 11 at 10:42 AM a file called INV_08112.pdf.exe ran. It then copied itself under a Windows program name and ran again at 2:14 AM on August 12, 13 and 14, where the log ends. Version 1.8 will stop it starting but will not clean the PC.
- **What to do:** Stop using WS02 and have Lucas take it off the network, switched on. Call Carl by phone, not email. Your contracts may have a 72-hour reporting clause. The steps are in section 1 of the change record.

The four items are done. I replayed all 6,959 log events through version 1.7 and matched the log exactly, then ran them through 1.8. I could not load the policy on a real Windows PC, so the checks on Sunday evening and Monday morning matter.

**What Carl should know**
- **Who is stopped:** There are 32 lines, mostly IsoPlate, old BREXCheck and OneDrive. Two of Carl's need attention: his Perch is an unsafe old version that Lucas should update now, and DeskHop is refused.
- **When it starts:** Blocking begins when Lucas loads the policy on Sunday evening, not Monday.
- **Halyard Relay:** It ran on WS05 with every Halyard session from August 10 to 14, after you refused it. Someone needs to ask Carlos which drawings were open.

**What I added**
- **Windows apps:** Without rules for these, the Start menu, Settings and Teams would stop on Sunday. I wrote the rules from the WS05 list only, so Lucas should check the other seven PCs.
- **A fifth file:** The "WATCHING-fallback" policy is for going back. Lucas should not reload 1.7, because it blocks scripts. That is what broke Diana's valpack.

**Questions for you**
1. Can Lucas load the new group file and the WATCHING copy on Thursday, August 27? I recommend it. It blocks no programs and shows any surprises before Sunday.
2. Is it right that you, Carl and Lucas lose the graphics viewer? The register gives Halyard View only to writers, illustrators and QA, so I followed that.
3. What is the change number? I left it blank on the record and put "Policy v1.8" as the ticket for Emily and Adaeze.

Files are in /work/output:
- SCTD-AppControl-Workstations_v1.8.xml
- appctl-groups.csv
- stopped-on-aug-31.csv
- SCTD-AppControl_v1.8_Change-Record.docx
- SCTD-AppControl-Workstations_v1.8-WATCHING-fallback.xml
