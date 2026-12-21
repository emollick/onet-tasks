Nancy,

I've put together the change files for Jeremy, the rule review, and the memo to you and Nicole. The memo is three pages, with the letter to Martha Edwards and some spare paragraphs attached after it.

**If Nicole signed the form today, all five answers would be No.** The July 26 work can turn 1, 3 and 5 into Yes, once the checks in the memo are done. Statement 2 also needs an answer from Martha about the cameras and door badges. Statement 4 stays No, so that letter should go by Thursday July 23.

**Please look at these first, ideally Monday July 20:**
- **There's a way round the firewall.** The core switch connects the office straight to the plant floor, so the 2023 rule against that has never stopped anything.
- **Triad's access isn't limited.** One of their technicians' PCs opened SCADA1 in June. Another Triad address, not on Ben's list, took 2.8 GB from our file server. Juan should phone Ben about it.
- **The EDI server's remote desktop is open to the internet.** It had over 17,000 connections in 45 days. I'd close it now rather than wait for the 26th, and Jeremy's firewall file has that as its own step.
- **There's an unlisted box on the plant floor with its own VPN to the internet.** It's probably Halvorsen's, but nobody has confirmed that.
- **Duo may not be working on the staff VPN.** The logs show no contact between our Duo server and Duo. Refusing one sign-in prompt will settle it.

**For Kwame:** our own vulnerability scanner almost certainly stopped line 3 on May 12. It reached that PLC at 10:39 pm. Please have Jeremy make sure the plant floor is off its list before the August 11 scan.

**What to know before relying on this:**
- I checked the new rules against the recorded traffic, not on live equipment. Jeremy should rehearse the workaround for the oven PLCs on the 19th; there's a Plan B if it fails.
- Tuan says the nightly EDI archive moved to SharePoint, but it was still going to the file server on July 8. I kept that rule until he shows the new copy is complete.
- I had nothing on Mebane's own firewall, and four of the five answers depend on it. Jeremy needs about a day for that.
- I assigned the rule owners from the emails and the inventory, so each person still has to agree.
- Dates in [brackets] in the letter are my suggestions.

Please hold Old Salem's copy of the rule review until July 30, when the dates and initials are filled in. It says plainly what Triad reached, so you and Nicole should read it first.

Files are in /work/output:
- Memo_firewall_and_insurance_form.docx
- GSO-FW1_rule_review.xlsx
- changes/0_START_HERE_run-sheet.txt
- changes/1_GSO-DC1.txt
- changes/2_GSO-DUO.txt
- changes/3_PLANT-FLOOR_Kwame.txt
- changes/4_GSO-CORE1.txt
- changes/5_GSO-FW1.txt
