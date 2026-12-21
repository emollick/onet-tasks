**From:** Shirley Schultz <sschultz@harpethmotorfreight.com>
**To:** Systems Architect, Enterprise Architecture
**Cc:** Kai Vargas <kvargas@harpethmotorfreight.com>
**Date:** Friday, December 11, 2026, 8:12 AM
**Subject:** SVE target architecture for the Board

I need the target architecture for Shipment Visibility Events, finished, for the Architecture Review Board on Thursday the 17th. Gary chairs, and he reads every page. I want it by noon Tuesday the 15th so it can go out with the Board pack.

Two files:

1. `EA-AD-2026-14_SVE_Architecture.docx`: the architecture description, with all eleven sections in section 2 of EA-STD-07, in that order, and the diagrams in the document.
2. `EA-AD-2026-14_SVE_Workbook.xlsx`: interface disposition, stream catalog and sizing. Live formulas in the sizing, not pasted results.

The requirements are signed and the platform is decided. Reopen neither. I expect this:

- Every one of the 38 interfaces gets a disposition. Every requirement traces to a part of the design.
- It fits on the twelve hosts Lawrence has reserved. He has no more. Show me what runs on each.
- Sizes come from Kai's October counts and the rules in the standard. If a number turns out small, say so and leave it small. I will not defend an oversized cluster.
- Show the day-end hold, a terminal going dark, and the loss of a site step by step. "The platform handles it" is not an answer.
- Where you chose between two ways of doing something, name the one you turned down and why.

Leave out migration and cutover. Kai is writing that separately. No costs either.

Attached: the requirements, Kai's workshop notes, the standard, the interface inventory, sites and hosts, the counts, message samples, and the current-state diagram.

Write it so Raymond can follow sections A and B without help. The rest is for engineers.

Shirley
