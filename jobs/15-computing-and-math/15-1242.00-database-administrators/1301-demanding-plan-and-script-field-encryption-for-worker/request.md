**From:** Alejandra Valdez, Director of Information Security, Big Bend Growers Cooperative
**To:** Database Services, Latah Ridge Workforce Services <dbservices@latahridge.com>
**Cc:** Keith Holmes, Michelle Murphy
**Date:** Monday, January 12, 2026, 9:05 AM
**Subject:** Addendum 3: I need your encryption plan and scripts by January 23

Addendum 3 is signed. Now I need the work planned and ready to run.

Every Schedule A field in BBG_HR has to be encrypted so that your own administrators can't read it, and the Schedule B functions have to keep working. I have told our board it will be deterministic encryption on all Schedule A fields, so lookups carry on as they do today, and that it will be live by February 28.

Send me three things by Friday, January 23:

1. **The implementation plan (Word, 8 pages at most).** What gets encrypted and how, what changes for the people who use the system, who holds the keys, the dated schedule with window timings, what happens to older copies, and anything you need me to approve or accept. The first page goes to our audit committee on January 27. They are growers, not database people, so write that page for them.

2. **The field register (Excel).** Every place a Schedule A field sits, what you will do with it, the encryption type and key, and why. On a second sheet, every procedure, view, trigger, job and application that is affected, and the change each one needs.

3. **The scripts (one zip of .sql and .ps1 files, numbered in run order).** Preparation, key setup, the encryption itself, the rewritten database code, checks, backout and clean-up of old copies. Your on-call DBA and Michelle's team should be able to run them without you in the room. Where logic has to move out of the database, give the new procedure and a short note of what the calling program must do.

Keith has had your environment files put in the folder with the addendum: schema, code, jobs, column profile, capacity, inventory, change calendar, pilot timings and your colleagues' replies. Nothing more is coming, so work from that and write down anything you had to assume.

Don't send me options to choose from. Send me the plan you would stand behind.

Alejandra
