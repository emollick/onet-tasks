Beverly, the change package and the memorandum are ready. Before either, please send the Security Desk report today: the records show a possible exposure of customer data, and WEB-SEC-014 does not let that wait for Thursday.

**Urgent**
- **Bank details page:** since November 9, our tag manager container has loaded an unregistered script on `/account/bank`, and the script sends data out. Policy reports name 61 dealer accounts. The container also runs on the payment pages, which send no reports, so we cannot tell whether the script ran there.
- **Sign-in testing:** an automated tool opened 23 accounts between November 8 and 14.
- **Decision before Thursday:** the zip includes an optional emergency file that stops both. It needs approval from the Board chair and Information Security.

**Result against the November 2–15 records**

| | Refused |
|---|---|
| Hostile requests | 778 of 778 |
| Legitimate requests, as proposed | 5 of 11,482, never more than one a day |
| Legitimate requests, if today's files were simply switched on | 9,500, including the load balancer health checks |

No recorded legitimate sign-in would be refused. Plainfield's projected Closeout peak also passed on a single node in a test.

**Points people may question**
- **Payment and partner-framed pages** start in report-only on November 22 and are enforced on December 6. The standard requires five business days of reports, and these pages have none.
- **Marketing's request is declined in part.** The container comes off payment, bank detail, title and profile pages, and version 88 waits for review. The agency's suggested policy would have allowed the script we found.

**Still to be done**
- **Staging tests:** I tested on the production nginx version, but with an older ModSecurity and rule set and stand-in suppliers. Network Operations' syntax check and a real bank payment on staging are still essential.
- **Owners:** those named for exceptions and risks are my proposals, so please confirm them.
- **Daily payment page check:** Tyrone needs to supply a test dealer account.
- **Fort Wayne:** its new address, effective November 18, is already in the files. Confirm the move happened.

During testing, my browser briefly loaded about a dozen pages from the public website at dealerlane.com. Nothing was submitted, and I then isolated the tests from the network.

Files are in output/:
- SEND_FIRST_Report_to_Security_Desk.txt
- Security_Desk_Evidence_2026-11-16.xlsx
- WO-2026-11873_Change_Memorandum.docx
- WO-2026-11873_DealerLane_Edge_Package.zip (start with `00_INSTALL.txt`)
