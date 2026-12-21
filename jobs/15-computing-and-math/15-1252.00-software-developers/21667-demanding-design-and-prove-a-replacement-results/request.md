**From:** Victoria Diaz, Manager, Integration Engineering
**To:** Caleb Berry
**Date:** Thursday, May 14, 2026, 11:22 AM
**Subject:** resultpump replacement, need it for Tuesday's board

Caleb,

Between meetings so this is quick. Monday's backlog has gone all the way up to Teresa. I want to replace the resultpump dispatcher, not patch it again, and I want you to design and build it.

George says set workers to 32 and we're done. Maybe he's right. I need numbers on his option and on yours, worked out on paper first and then measured by replaying real traffic. I don't want to learn the answer in production. Please show me where the prediction and the measurement disagreed.

Run both May 4 and May 11, as they happened, and again with the June 1 load on top, when the three groups go live on HCHE. Compare three setups: 16 workers as today, 32 workers, and your design.

What I need by noon Monday:

1. **resultpump4.zip**: the new dispatcher, your replay and model code, and tests. It has to run against the same queue tables as the current one and follow RI-114. Include a short README so Carl can run it and repeat your numbers.
2. **results.csv**: one row per day, load (today or June), setup, endpoint and priority, with message count, percent inside the standard, p95 and longest wait in seconds.
3. **design_note.docx**: four pages at most, for the Change Advisory Board. Teresa chairs and she isn't a programmer. How the new one works, what you predicted, what you measured, what could go wrong, how we back out, and a straight recommendation on what we do on May 30 and June 1. If something needs a decision from her or from Patricia, say so at the top.

Everything I have is in the folder: current code and ini, the two Monday logs, RI-114, the endpoint registry, George's email and test, HCHE's guide, Patricia's cutover plan and this month's tickets.

I'm in budget reviews until Monday, so make your own assumptions where you have to and write them down.

Thanks, sorry for the rush

Victoria
