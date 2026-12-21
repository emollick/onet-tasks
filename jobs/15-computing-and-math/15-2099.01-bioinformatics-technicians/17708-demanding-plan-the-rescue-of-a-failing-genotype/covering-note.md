Tamika,

The runbook, James's commands and your one-page letter are ready. The repair starts tonight, Friday 13 November, at 19:00. It cannot wait for 21 November.

**What is wrong.** A plate load from 17 April was left half finished inside the database. Since then the database has not been able to clear out old data, which is why the report crawls. The same fault will make it refuse new plates from about Wednesday 18 November. Reindexing does not fix either problem.

**What happens when**
- **Tonight, 19:00 to about 22:00:** we repair it. Your app stays up. The report should be back to 3 to 5 seconds by Saturday morning.
- **Saturday 21 November, 18:00:** we use the outage for a different job. The numbers we give your genotype calls run out about 10 December, so we switch to longer ones. Your app is off for about 3 minutes.
- **Saturday 19 December:** you get PostgreSQL 17. This is what gives. Our contract requires a rehearsal and your results 10 business days ahead, so 21 November was never possible.

**What you may not expect**
- The April load is 921,600 of your calls that we reported complete and never delivered. They appear in the app tonight, and the file reaches Ames early Sunday.
- Since 7 November our backups have not met the 24-hour promise. That should be put right this afternoon.
- Monday's 64 plates need about 24 hours of loading, and our loading day is 13. The repair does not change that. The letter promises you an answer by 17:00 today.

**What I need from you**
1. By 17:00 today: do you agree to family-selection plates first, with the 3,072-marker plates overnight?
2. By Thursday 19 November, 17:00: Omar's written confirmation that your Ames import accepts call numbers above 2,147,483,647. Without it we do not switch on the 21st.
3. By Friday 20 November: which ten reports should we compare for PostgreSQL 17?
4. By Friday 11 December: your written acceptance of the PostgreSQL 17 date.

**For Omar**
- Nothing has run on our live servers. I tested most of the commands on a small PostgreSQL 16 copy, with stand-ins for the backup tool and the application servers.
- The staging restore (step 03), the 14.19 update (21) and the PostgreSQL 17 rehearsal (28) were only checked for syntax.
- Times are estimates from past work here. This weekend's rehearsal replaces those for the 21 November work.

Nothing starts until Stephanie has signed the approvals page and Omar has had his chance to read the runbook. If he has not replied by 17:00, Stephanie decides. She also needs to fill in the phone numbers.

Files are in /work/output:
- PFG_database_runbook.docx
- PFG_one_page_for_Tamika_Weber.pdf
- commands/
