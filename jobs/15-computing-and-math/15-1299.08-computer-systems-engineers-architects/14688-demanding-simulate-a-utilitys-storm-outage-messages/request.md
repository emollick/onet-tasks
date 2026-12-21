# Memo

**To:** Systems Engineering
**From:** Winona Carr, Manager, Operations Systems Engineering, Badger Shore Electric & Gas
**Date:** Monday, August 10, 2026
**Subject:** Simulation of the outage message path for the storm readiness review

Stephanie Kaplan holds the storm readiness review on August 20. I need a simulation of the path that carries outage messages from the meters to the outage management system, and a report on what it predicts.

Build the model from the files in the folder. Show first that it reproduces the storm of July 29, 2025. Then run these five cases against objectives A and B in SR-009:

1. Level 3 storm, all nodes running
2. Level 4 storm, all nodes running
3. Level 4 storm, one application node out from the start
4. Level 3 storm, running from Appleton
5. Level 4 storm, running from Appleton

Run each case with today's settings. For each one tell me whether the objectives are met, how late messages get, when, and which substations are affected.

Then find the settings we should run for the rest of the season, within the ranges in OPS-SD-114. It has to be one set for all five cases, because we can't change settings in a storm. Raul wants more workers and Sean wants a higher forward rate (their emails are in the folder). Show what each of those does on its own, and what each part of your set contributes. I don't want to change anything we don't need to. If a case can't meet the objectives with any settings we're allowed, say so and say by how much it misses.

No hardware or software changes are possible before winter. Paul Jenkins is holding the change window on August 30 for whatever we decide.

Please send me:

- A report in Word, four pages at most, that I can take into the review. Put the answer first. Include how far the predictions can be trusted.
- An Excel workbook with the results of every run you rely on, and the model inputs with where each one came from.
- The model itself, as a Python script or an Excel workbook, with short instructions so my team can run it again with other settings or another storm.

Winona
