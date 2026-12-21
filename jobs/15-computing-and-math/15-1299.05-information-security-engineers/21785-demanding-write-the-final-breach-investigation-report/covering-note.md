Vincent,

The final report and the supporting workbook are done. **Don't wait until Wednesday to act, because the intrusion isn't over.**

**Do today**
- **Take TM-PRN01 off the network, but leave it switched on.** The intruder put their own remote access on it April 15. It was still contacting them at 3:22 PM on May 6, about two hours before our firewall export ends. Copy its memory and disk before anyone cleans it.
- **Block 203.0.113.145.** It wasn't among the addresses blocked April 22.
- **Then reset every domain password.** The intruder used directory replication, so treat all of them as stolen. Only two accounts have been reset.
- **Ask for the Microsoft 365 sign-in logs.** Nobody has requested them. They are often kept only 30 days, which would lose April 14 on about May 14.

**What changes from Dylan's notes**
- **How they got in:** the phishing email wasn't the way in. The VPN clock ran 37 minutes fast. The intruder signed in at 9:40 AM, before the email arrived, and we don't know how they got the password.
- **What was taken:** 4,538 people's data is confirmed taken, not "about 1,500". That includes the 2025 1099s, which I inferred left through the VPN. About 38 percent of the division orders also left. If all of them did, that adds up to 993 people.
- **First warning:** Harrier flagged AnyDesk on April 15, before any owner data left. Dylan closed that alert as benign, and his notes don't mention it. The carrier's reviewer will see it in the export.

All five statements in the April 24 first notice need correcting.

**Before it goes out**
- **Have Amy read it before Clyde sends it.** Section 8 sets contract notice terms beside what was sent. Cypress Mill and Logansport have had no notice. Counting from today, their dates are May 13 and May 14. If discovery was April 22, the Sabine Fork and Keachi notices went out after their contract dates.
- **Ask HR to hold Heather's warning.** Her account matches the logs, and her click didn't cause the first sign-in. The report refers to her by account and role, not name.
- **Ask Keachi** what is in a locked file taken from the 1099 folder.
- **Ask whoever prepares the 1099s** whether original Red Chute upload files existed on April 18. If they did, 324 more people had full Social Security numbers taken.

I dated the report May 11 and left out who prepared it. A "person" in the counts is anyone whose tax number is a Social Security number, including 122 trusts and estates. State notification deadlines aren't covered. That is for Amy.

Files are in /work/output:
- INC-2026-0422_Final_Investigation_Report.docx
- INC-2026-0422_Supporting_Workbook.xlsx
