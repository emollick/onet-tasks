**From:** Ruth Bergstrom <ruth@guadalupeyard.com>
**To:** Ravi Vargas <ravi@guadalupeyard.com>
**Cc:** Stephen Nichols
**Date:** Monday, November 16, 2026, 7:12 AM
**Subject:** Replacing the nightly dumps

Ravi,

I signed the Compact's Exhibit C on Friday. It takes effect January 1, and so does endorsement 4 on our cyber policy. Peter's nightly dumps satisfy neither. I want a standby on db2 and proper backup and recovery in their place, decided, written down, and ready for Stephen to type in.

Fixed points. We use what we own: db1, db2, vault1, the bucket. I am buying nothing before April. PostgreSQL stays on 15. The backup tool is pgBackRest. A person decides to fail over, never a script. No changes to application code.

By 9:00 Wednesday I want four things:

1. **recovery_plan.xlsx**. The numbers. Every obligation in Exhibit C and the endorsement, the setting that meets it, our worst case, and the limit. Include disk on vault1 and the time each recovery takes. Live formulas, inputs on their own sheet with the file they came from.

2. **configs.zip**. Finished files for db1, db2, vault1 and the bucket: Postgres settings, pgBackRest, everything that runs on a schedule, anything else that has to be in place. Real values throughout. The only blanks I accept are passwords and keys.

3. **runbook.docx**. First, the dated steps from today to January 1, in order, each with who does it and how we know it worked. Then the recovery procedures: db1 dies; we lose Bering Drive; somebody destroys records and we find out later. Exact commands. Stephen will be reading it alone at three in the morning, so write it for that.

4. **memo.docx**. One page, to me. What you decided, what we give up for it, what we still cannot meet and by how much, and what you need from me or Justin and by what date.

Jonathan Gonzales checks arithmetic and so do I. Plan for the worst case in our own records, not the average. If a requirement cannot be met, say so and give me the figure. I do not want to read "should be fine."

Nothing is to be run on the live boxes before I have read it.

The contract, the endorsement, Stephen's trial notes and everything he pulled off the machines are in the folder.

Ruth
