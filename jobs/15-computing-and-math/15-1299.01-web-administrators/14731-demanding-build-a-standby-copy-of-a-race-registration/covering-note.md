Hi Judith,

The zip is ready: `output/cheyenne-standby.zip`. The site fits your $11.95 plan, including this season's photos at web size. The 2025 photos stay home, because they would push us over the account's limit of 50,000 files.

**It isn't running yet.** Friday depends on someone who can log in to our own server as root. Without that person, Cheyenne has the database and the pages, but no waivers, medical notes, photos or nightly copy.

**Please do these today:**
1. **Get `medical.key` off our server and into your password manager.** It isn't in any backup. If the server dies first, the medical notes for 147 Dome runners can never be read again.
2. **Make the four DNS changes** in `SETUP.md`, part 1. They take up to a day to spread.

**What I found:**
- **Tablet waivers were never backed up.** That's 37 for the Dome and 176 in all. I changed the nightly backup script to include them.
- **Relay balances could be charged twice.** 36 teams ($9,180) were due at 6 this morning, and last night's copy still shows them unpaid. Cheyenne won't charge any team until someone compares the list with Stripe.
- **Some pages may be missing.** The backup has no page for signing waivers or giving out bibs. If those live elsewhere on our server, they aren't in this copy.

**What I couldn't try:**
- Nothing has run on either real server, and the database file hasn't been loaded into the kind of database Cheyenne uses.
- The nightly copy script, the changed backup script and the first-time script for our server have only had a syntax check.
- I ran the changed site code here against stand-ins for the database, Stripe and the mail server. Entry, payment, pickup, the medical sheet, reminders and results all worked. That was on PHP 8.3; Cheyenne has 8.1.

**Questions for you:**
1. Shall we make hourly copies from June 15 to 20? I'd say yes. With nightly copies, a crash after supper on the 17th leaves that whole day's entries out of Cheyenne.
2. Are you OK with the medical key and the live Stripe keys sitting on a shared server? I'd say yes, because without them there is no medical sheet and no payment.

Start with `Note_to_Judith.docx`, then `SETUP.md` for this week. `SWITCH-ON.md` is the one for 5 am. All passwords are blank. The zip does hold every runner's name, email and phone number, so please don't forward it.

Vikram
