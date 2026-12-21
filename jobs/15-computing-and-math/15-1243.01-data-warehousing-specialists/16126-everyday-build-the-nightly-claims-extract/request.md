**Claims into the warehouse: notes from Thursday, June 11, 2026**

Marilyn King, Samir Williamson, Arjun Friedman and me. Typed up by Janet Carter, Loup & Platte Farmers Mutual, jcarter@loupplattemutual.com

- Monday night's hail has Marilyn's team taking 30 to 40 new claims a day. She would love to stop building her reports by hand.
- The nightly ClaimTrail copies are arriving safely. We kept June 9 and June 10 for you.
- Samir's load jobs for claims are built and waiting for files. His landing layout is final.
- Arjun will add the job to the scheduler, right after billing.

**Action item (yours, and thank you for taking it on!): build the nightly claims extract.**

Please write `extract_claims.py`, which reads the ClaimTrail copy and writes the claims landing files in Samir's layout. Make it a sister to `extract_billing.py`: same command line, config, logging and control file habits, so that Arjun can run it the same way. Then run it for real, June 9 as the FULL and June 10 as the first INCR.

Marilyn ran her Claims Position report from each copy. June 9 should agree with your full files, and June 10 should agree once the second night is applied on top of the first. Please check both before you send anything.

What we need back, in one zip:

- `extract_claims.py`
- `etl_config.ini` with the claims section added
- the landing files from both runs, control files included
- the state file as it stands after June 10, so the next night can carry on from there

A line or two in your reply saying how the figures tied out is plenty. Samir would like to load on Monday the 15th, so Friday end of day would be wonderful.

Everything is in the inputs folder. Thanks so much, all. This one will make a real difference to the claims folks.

Janet
