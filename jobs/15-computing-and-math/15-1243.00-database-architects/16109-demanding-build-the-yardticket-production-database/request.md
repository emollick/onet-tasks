**WORK ORDER WO-26-0388**
**Queue:** IS / Database
**Opened:** Mon 14 Sept 2026, 4:38 pm
**Requested by:** Rachel Martin, Information Systems Manager, Sunkhaze Wood Marketing Cooperative, Bangor
**Needed by:** Tue 22 Sept
**Subject:** Build the YardTicket production database

Between meetings so this is quick. All four yards go live on YardTicket October 5 and we still don't have a real database under it. Marvin started one, then got pulled onto the infrastructure team. His draft is in the folder. Use what you like, bin the rest.

I need the production database designed and built, ready for Tunde to point the app at. Tunde wrote up what the departments need and the calls the app already makes, so keep those names. The departments don't all agree with each other. Read the email thread, decide, and tell me what you decided. I'm not holding another meeting.

Load the pilot data into it too. Then run the close for week ending August 29. Winona did that week by hand and will hold your figures against hers before she signs off.

Please attach to this ticket:

1. **build.sql**: one script, runs start to finish with psql on an empty PostgreSQL 16 database.
2. **load.sql**, plus any data files it reads: loads the pilot tickets and office records into the built database.
3. **exceptions.csv**: every pilot ticket that didn't go in as a normal payable ticket, or that went in but won't be paid on the August 29 close when it otherwise should have been. One line each, with the reason and who has to sort it out.
4. **first_close.csv**: the August 29 statements. Statement number, party number, name, amount.
5. **design_memo.docx**, four pages at most, to me with a copy to Tunde. What you decided and why, especially where you've said no to somebody. Anything Tunde has to change on his side. How it holds up at seven years of loads, with numbers you measured and not guesses.

Assume I'll read the first page and Tunde will read the rest. No passwords in the scripts, infrastructure sets those.

Rachel
