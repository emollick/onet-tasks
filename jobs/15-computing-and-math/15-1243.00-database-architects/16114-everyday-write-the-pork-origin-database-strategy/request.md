**From:** Marilyn Delgado <mdelgado@nraccoonpork.com>
**To:** James Hussain <jhussain@nraccoonpork.com>
**Date:** Monday, January 19, 2026, 7:42 AM
**Subject:** Database strategy for the Open Pen program, due Tuesday the 27th

James,

The steering committee votes on our database strategy for the Floyd Valley Open Pen program on January 29. I need it from you by noon on Tuesday, January 27.

Two files:

1. **The strategy, in Word, 12 pages at most.** Page one is for Jack and Nancy: what we will do, when, and what they are approving. The rest is for us. Cover three stages:
   - Modeling: the grain of each new fact, how we carry sow farm origin through the groups, how we keep certificate and site history, and what happens when a movement is corrected.
   - Design: keys and matching, storage and indexing, retention, access, and how the nightly job stays inside its window through June 2027.
   - Implementation: releases with dates, who does what, backfill, testing, what gets retired, and the risks.

2. **The workbook behind it, in Excel.** Storage, the nightly window, and developer hours against what we have. Live formulas, with the assumptions where I can see them.

Make the decisions. For each one, give me the choice, the reason, and the alternative you turned down. Show where every requirement on the list is met or say when it will be.

Base the origin decision on what the 2025 movements show, with counts, not on how the flow is supposed to work. Then run these three loads through your design and show the origin statement figures and whether each would have qualified: LT-25-02457, LT-25-02650 and LT-25-02653. Lauren will check them by hand.

I don't want table scripts or a full column list. That comes after the vote. Follow our standards, and use the planning hours in them. If you depart from a standard, say so.

Attached: Schedule C, requirements, the January 13 minutes, our standards, the current schema, Cheyenne's source and server profile, 60 nights of job history, and the pig movement extract.

Marilyn
