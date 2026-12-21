**WORK ORDER WEB-2217**
**Requested by:** Douglas Oliver, Director of Operations, Roseville Basin Boat Works, San Diego
**Assigned to:** Web Team
**Opened:** Monday, February 23, 2026
**Due:** Friday, February 27, 2026, 12:00
**Subject:** Online haul-out booking: working prototype and data model

Owners book haul-outs by phone or through a form most of them never finish. Before I pay to have the replacement built, I want to see it working and I want to know what sits under it.

Hand over four files:

1. **haulout-prototype.html**. One file. It opens with a double-click and needs no network. It has the owner's side, from boat details to a reference number, and the lift desk's side, where Svetlana sees the day and confirms, moves or refuses a request. Both sides run on the same bookings, so a request made on one shows on the other at once. It works from our rules, the YardLog export and the tide table. If I type in a boat that is not on your list, I expect the right answer.
2. **data-model.pdf**. The logical model and the physical model, drawn so they can be read, every table shown.
3. **schema.sql**. The physical model for PostgreSQL 16. It runs on an empty database without errors. Two boats in one place at one time must be impossible, not unlikely.
4. **decisions.pdf**. Two pages at most. First, the eight acceptance vessels: haul, lift, bay, planned launch, estimate, deposit, and what the owner is told at the end. Then every point in the attached thread where people disagree or cannot have what they asked for: what you decided and why. One answer each. I do not want options.

Other requirements:

- Fix the prototype's clock at Monday, February 23, 2026, 08:00. Run each acceptance vessel by itself against the export and give the first slot offered.
- An owner must be able to do this on a phone, standing on the dock.
- Returning owners do not retype what we already hold.
- An owner we cannot help is told why, and what to do next.

Payment, logins and outgoing messages are out of scope. Mock them and label them as mocked.

Gabriel, Svetlana, Kai and Thomas see it on Tuesday, March 3. After that six owners try it. Nobody is free to answer questions this week. Where something needs deciding, decide it and write it down.

Douglas Oliver
