**Ticket GA-2291**
**Queue:** Geoscience Applications, Development
**Requested by:** Rachel Bailey, Geotechnical Services Manager, Reedy Fork Aggregates, Inc., Greenville
**Opened:** Thursday, December 10, 2026
**Needed by:** Wednesday, December 16, 2026, 4:00 PM
**Priority:** 2
**Subject:** Build BHKIN 1.0 and run it for Plant 31 (Dacus Mountain)

Build the borehole kinematics tool to FS-114 rev C and run it on the Plant 31 data. The specification is attached and it governs. Where it leaves a method to you, choose one you would defend in front of another geologist, and document it in the README.

This replaces Frank Sullivan's 2023 script. The eleven hard-rock plants will run it after this, so I want a program that Virginia Le can configure for the next quarry without calling you. I do not want a notebook.

Hand over:

1. `bhkin_1.0.zip`, containing the Python source, the Plant 31 configuration file, the automated tests, and a README with the exact command to run.
2. `plant31_results.zip`, the complete set of section 4 outputs from your Plant 31 run. It must be what the delivered code produces from the delivered files.
3. `release_note.docx`, two pages at most, addressed to me. Section 7 says what goes in it.

I will rerun the code from a clean folder. If my outputs do not match yours, it comes back.

Jorge Morrison lays out the S1 blast from this and the holes are drilled the week of January 11. He also needs a yes or no on the January rig slot. Put that in the release note with your reason, and if the answer is yes, say exactly what he should drill. Virginia's email has the background.

John Carr's survey control is in the site model. The old script and its memo are in the folder because test T2 needs them. Run all four acceptance tests and report each result as it came out.

I will not be reading the code before I sign. I will be reading the release note, so it has to tell me what I can rely on and what I cannot.

R. Bailey
