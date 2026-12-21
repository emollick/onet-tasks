**QA chat, Monday 12 January 2026**

**Priya Richardson** 1:14 PM
Hey you! Hope the weekend was kind. I have a big one, and you're the person I trust with it.

**Priya Richardson** 1:15 PM
We need the test program for GinLedger 7.4. Sandy Bayou takes it first, on Saturday the 24th, with real growers waiting on real money. The build doesn't reach us until the 20th, so write it from the rules and the files, ready to run the day it lands.

**Priya Richardson** 1:17 PM
Everything I've got is in the folder: Jean's settlement rules, Wei's release notes, Elijah's upgrade script, the schema, a copy of Sandy Bayou's file, the bug tracker, Hassan's regression library, Kavita's sheet on the test machines, and a sweet note from Charlotte at the gin.

**Priya Richardson** 1:21 PM
Three things back by Friday, please:

1. **GL74_test_program.xlsx**. Every case we'll run, with the data to use and the exact result to expect, in running order, with where, when and how many minutes. It should take in the upgrade, the new calculations, the fixes, regression and bad input. Give all 26 open settlements their 7.4 figures to the cent: each charge, the seed credit, the net and each payee. Pull what you want from Hassan's library, and list every library case whose expected result changes in 7.4, with the new result, so he can update it.
2. **gl74_checks.sql**. Runs in sqlite3 on an upgraded gin file, with the 7.3 copy attached as `old`, and prints only what's wrong.
3. **GL74_note.docx**. One page to Heather Warren, who makes the go or no-go call. What the program covers, what it leaves out and why, and anything you need from somebody before the 20th.

**Priya Richardson** 1:23 PM
It all has to fit the two VM afternoons and the Saturday morning on Kavita's sheet. I asked for more time and got a very nice no. 😊

**Heather Warren** 1:26 PM
Guilty! Thank you for doing this. I'll read every word of that note.

**Priya Richardson** 1:27 PM
You're the best. Holler if you want coffee.
