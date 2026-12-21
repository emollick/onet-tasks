**From:** Deborah Rice, Director, Information Security
**To:** Wei Flores, Senior Security Engineer
**Date:** Thursday, August 13, 2026, 9:26 AM
**Subject:** Ruleset for the new production firewall

Wei,

The ASA in front of production went out of support last September. Scott has built its replacement: two Debian hosts running nftables. They go live Saturday night, August 22. What's missing is the ruleset, and that's yours.

I need three things from you by noon Monday:

1. **nftables.conf**: the complete ruleset, filter and NAT, ready to load. The same file goes on both hosts. Scott will run it through `nft -c` Monday afternoon and I expect no errors.

2. **rule-disposition.xlsx**: one row for every access-list entry and every NAT statement in the old config (leave out the remarks). Say what happened to each one, why, and which new rule replaces it. Add a second sheet for every new rule that doesn't come from an old line, with the reason we need it.

3. **cutover-note.docx**: two pages at most, for me and the change board on Tuesday. Cover what will work differently on Sunday morning, what you need me to decide, what has to be done on the boxes or by other people before we load your file, and what we test on the night before I say keep it.

This is not a straight copy. The ASA has ten years of leftovers in it and the new box has to meet our firewall standard from day one. On the other hand, the plant restarts at 05:00 Sunday, and nothing the business depends on can stop, whether it runs on Sunday or not.

If you can't settle something from the files, choose the safer option, put it in the ruleset that way and tell me in the note. Don't leave blanks for Scott to fill in.

Soo-ah's export, Scott's build files, Aaron's calendar, the registers, the standard and the email thread are all in the folder.

Deborah
