Douglas,

The four files for WEB-2217 are done: the working prototype, the data model, the PostgreSQL schema and the two-page decisions.

**Opening the prototype.** Double-click `haulout-prototype.html` in Chrome or Edge. The strip at the top switches between:
- **Owner:** the booking pages.
- **Lift desk:** Svetlana's screen. Open it in a second window in the same browser and a request shows up there within a second.
- **Acceptance:** the eight vessels, worked out live. "Try her" fills in what that owner said, so you can walk it through.
- **Reset:** clears your test bookings.

**The eight vessels.**
- Windward Ember and Bait Money are confirmed as soon as the deposit is in.
- Two Sisters is refused at the beam.
- The other five get a held slot, and the desk checks the lift plan before confirming.

**Before Tuesday**
1. **Ten old holds in YardLog have passed 72 hours, so I treated their slots as free.** Every first slot offered except Norrsken's depends on that. If Svetlana still means to honor any of them, the answers change.
2. **The tide printout is in standard time.** From March 8 the yard clock is an hour ahead of it. The prototype corrects for this. Anyone reading the printout by hand has to add the hour.
3. **I promised owners an answer by 3:30 pm the next working day.** Svetlana and Gabriel need to agree they can keep that.
4. **Thomas does not get two things he asked for.** The 8.5% fee is in the first price, because of California's pricing law. The form takes no card numbers. Have your attorney confirm the fee point.

**What I checked.** The slot rules were written twice, separately, and agreed on about 1,500 test boats. The schema ran clean on an empty PostgreSQL 16 database and took your whole export. With 12 people going for one slot at once, one got it and 11 were refused.

**What I have not checked.** I have not timed the three-minute target with real owners, tried it on an actual phone, or had an outside accessibility audit done.

**Before the six owners try it**
- The file contains the register's boat details and YardLog's bookings and remarks, but no owner names, phones or addresses. Use it on your own devices and do not post it or send it out.
- Bookings stay in the browser they were made in, so a phone and the desk PC will not see each other's.
- Your files gave no lift desk phone number, so owners we cannot book online can ask for a call instead.
