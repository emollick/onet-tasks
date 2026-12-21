# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-2026-1187\_briefing\_note.docx

[Open the file](output/SEC-2026-1187_briefing_note.docx) · Word document, 41 KB

To: Adaeze Carpenter \| From: Logan Hughes \| For Friday, October 16, 2026, 8:00 AM  
Evidence stops Thursday morning, October 15. Times are Eastern. Every number traces to source rows in the workbook.

[TABLE]

#### The short version

- **Accounts:** three, not one, starting September 29, not October 6. The October 9 password reset closed one of them.

- **Social Security numbers:** 1,138 people shown exposed, in 15 states. We can't rule out up to 201 more, plus whatever was in jl6052's mailbox.

- **Bank details:** 7,046 carriers. For 4,619 it was their own account. The other 2,427 are paid through one of 34 factoring companies.

- **Money:** \$277,605.19 sent to them in 81 payments. \$2,961.40 has come back, so \$274,643.79 is still out.

- **Please don't use the ticket's 4,982.** That export was never downloaded, and it counts carriers, not people.

#### How they got in, and what let them keep going

Someone signed in as ad4471 on September 29 with the password and an approved phone push. A "signature needed" email had arrived 12 minutes earlier. That is probably how, but we don't have the message. On October 6 they used ad4471 to send the "remit-to policy" email to 24 colleagues. dr2093 (the mailbox on the ticket) and jl6052 entered their logins on the fake page and approved the push. Ravi's account (rg1178) did the same, but was blocked. These are the weaknesses that mattered:

- **Phone-push approval doesn't stop a fake sign-in page,** and the device rule that would have was only being enforced for a pilot group. It blocked Ravi's account. It would have failed all 46 of their successful sign-ins.

- **The October 6 report was closed as a spoofed sender.** It came from inside, signed in as ad4471. It was reported at 9:26, before dr2093 (9:31) and jl6052 (10:02) were caught.

- **The reset missed the rest.** ad4471 and jl6052 stayed open. So did a year-long CarrierGate token made under dr2093, which needs no sign-in and survives a password reset. Everything the token took came after the ticket said contained. A phone they added to dr2093's profile was seen and left.

- **The two-person rule checks for two accounts, not two people.** They held both. One request (RC-60308) changed the bank account for factoring company F-0118, and that is 81% of the money sent.

#### Accounts

| **Account**                    | **From**        | **Last seen**   | **Out?**                                                            | **Used for**                                                                  |
|--------------------------------|-----------------|-----------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------|
| ad4471                         | Sep 29, 1:18 PM | Oct 15, 7:05 AM | **No.** No reset on record                                          | W-9 mail, export of active carriers, both fake emails, approving bank changes |
| dr2093                         | Oct 6, 9:31 AM  | Oct 9, 8:31 AM  | Yes, at the Oct 9, 1:40 PM reset. No record their phone was removed | Mail, Ohio 1099 export, requesting bank changes                               |
| CarrierGate token under dr2093 | Oct 8, 10:41 PM | Oct 15, 6:39 AM | **No.** Valid to October 8, 2027                                    | Tax and bank data by state, three more bank requests                          |
| jl6052                         | Oct 6, 10:02 AM | Oct 13, 8:58 PM | **No.** No reset on record, and not in the ticket                   | Mailbox and SharePoint. Not known what they saw                               |

kp7719 refused the push, but they have that password, and Ravi's. tb3384's three tries failed on a wrong password.

#### For Steven

**Shown: 1,138 people whose full number was taken,** each counted once. State is the one on the carrier record or application, which may not be where the person lives.

| **OH** | **KY** | **IN** | **IL** | **TN** | **WV** | **MI** | **PA** | **FL** | **MO** | **TX** | **GA** | **VA** | **AL** | **NC** | **Total** |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|-----------|
| 390    | 221    | 187    | 147    | 89     | 50     | 12     | 9      | 8      | 7      | 6      | 5      | 3      | 2      | 2      | **1,138** |

1,030 came from CarrierGate and 131 from W-9s in ad4471's mailbox, with 23 in both. 45 are applicants who never became carriers. Separately, 1,025 other people had only the last four digits exposed.

**Shown: 7,046 carriers with bank details exposed,** 4,619 of them their own account. Most came from one October 1 export of all 6,053 active carriers. The token added 993 more.

**Can't rule out:**

- **15 people** in an encrypted zip of W-9s. They opened the message. We can't tell if they opened the file.

- **Up to 186 people** in a 1099 corrections file in dr2093's mailbox. Mail logging hit its limit and missed about a day. We have no states for them, and some may already be in the 1,138.

- **jl6052's mailbox and SharePoint,** and anything the token took after 6:39 AM Thursday. No number for either.

- **Other mail.** Older W-9s may have aged out of ad4471's mailbox after it was copied. They also opened 144 bank-change messages as dr2093, and nothing we have says what account details were in them.

**Not taken, going by the logs:** the all-states 1099 file, 250 Indiana carriers where the request timed out, and ad4471's 2025 packet archive.

#### For Ravi

| **Pay file**             | **Single carriers**  | **Through F-0118**    | **Total**             | **Came back**      |
|--------------------------|----------------------|-----------------------|-----------------------|--------------------|
| Fri Oct 9                | 3 / \$11,046.19      | \-                    | 3 / \$11,046.19       | \-                 |
| Tue Oct 13               | 6 / \$27,640.07      | 37 / \$126,434.46     | 43 / \$154,074.53     | 1 / \$2,961.40     |
| Wed Oct 14               | 5 / \$12,993.37      | 30 / \$99,491.10      | 35 / \$112,484.47     | none yet           |
| **Sent**                 | **14 / \$51,679.63** | **67 / \$225,925.56** | **81 / \$277,605.19** | **1 / \$2,961.40** |
| **Fri Oct 16, not sent** | **6 / \$16,220.20**  | **31 / \$93,456.36**  | **37 / \$109,676.56** |                    |

- **13 bank changes were theirs:** 11 took effect, cr3867 rejected one, one is pending. The workbook lists each one and its payments. For CR-11778 they emailed dr2093 a forged form, and two real employees put it through.

- **F-0118 isn't on his call list.** Payments for 54 carriers have gone astray through it so far.

- **Three of his four callers are part of this,** and each also lost an October 14 payment. CR-18019 is not: no bank change, and the payment bounced off a closed account.

- **CR-18653 needs a call.** dr2093 really did ask for the change, but the intruder approved it. \$2,036.02 has been paid. I haven't counted it.

- **CR-13519's bank notice isn't a return.** It is a correction code (C01), so that money is still gone. Returns on the October 14 file could still come in.

- **CR-11100's payment today is fine.** It is back on the carrier's own account.

#### What the files can't answer

| **Question**                  | **What would answer it**                                               |
|-------------------------------|------------------------------------------------------------------------|
| What did they see as jl6052?  | Audit search, mailbox inventory and SharePoint activity from October 6 |
| Could they open the zip?      | How its password was sent, and whether that was in a mailbox they had  |
| Who are the 186?              | That file run through the same token process, with states              |
| How did they get ad4471?      | The September 29 email, web gateway logs, and a talk with ad4471       |
| What happened after the pull? | Fresh sign-in and CarrierGate logs, and the bank's next return file    |

## SEC-2026-1187\_workbook.xlsx

[Open the file](output/SEC-2026-1187_workbook.xlsx) · Excel workbook, 571 KB

**Sheet: Summary**

| SEC-2026-1187: key numbers and where each one comes from |   |   |   |
|---|---|---|---|
| Evidence cut-off: the pulls of Thursday 10/15/2026 (08:10 to 08:52 ET). Totals in column B are formulas into the sheet named in column C; the small account and change counts are typed from it. |   |   |   |
| Question | Answer | Trace it in | Reading |
| Time-critical |   |   |   |
| Payments in Friday's file going to intruder accounts | 37 | Money\_by\_batch, Payments | Goes to the bank at 10:00 ET on Friday 10/16 unless pulled. |
| amount (\$) | 109677 | Money\_by\_batch, Payments | \$93,456.36 of it is F-0118. |
| Ways in still open at the pull | 3 | Accounts | ad4471 session and CarrierGate token pat\_7f31c9, both used on 10/15, and the jl6052 session, last used 10/13 with no record of it being ended. The phone they added is also still on dr2093's profile. |
| Accounts |   |   |   |
| Staff accounts they got into | 3 | Accounts | ad4471 from 09/29, dr2093 from 10/06, jl6052 from 10/06. |
| Others they tried | 3 | Accounts | rg1178, kp7719, tb3384. Passwords for the first two are known to them. |
| Data: shown |   |   |   |
| People whose full SSN was exposed | 1138 | SSN\_by\_state, SSN\_people | Each counted once, 15 states. |
| Carriers with bank details exposed | 7046 | Bank\_carriers | All carrier records returned with bank details. |
| of which their own account | 4619 | Bank\_carriers | The rest point to one of 34 factoring companies. |
| Data: cannot rule out |   |   |   |
| Most people the two open files could add | 201 | Not\_ruled\_out | 15 from the encrypted zip plus up to 186 from the 1099 corrections file. jl6052 and anything after the pull have no number. |
| Money |   |   |   |
| Bank changes that were theirs | 13 | Bank\_changes | 11 took effect, 1 was rejected, 1 is waiting for approval. |
| Payments sent to their accounts | 81 | Money\_by\_batch, Payments | Batches of 10/09, 10/13 and 10/14. |
| amount sent (\$) | 277605 | Money\_by\_batch, Payments | \$225,925.56 of it through F-0118. |
| came back (\$) | 2961.4 | Bank\_returns | One payment, CR-15059, R03. |
| not back (\$) | 274644 | Money\_by\_batch | As of the 10/15 morning return file. |
| Sheets |   |   |   |
| Timeline |   |   | What happened, in order |
| Accounts |   |   | Windows, status, blocked tries, addresses |
| Weaknesses |   |   | What let them in and kept them going |
| SSN\_by\_state |   |   | Count for Legal, with the records-to-people bridge |
| SSN\_people / SSN\_rows |   |   | One row per person / every record behind it |
| Not\_ruled\_out |   |   | Open items, what would close them, and what was not taken |
| Data\_pulls |   |   | Each export, API call and mailbox copy, rebuilt and matched to the log |
| Bank\_carriers |   |   | Count and list of carriers with bank details exposed |
| Bank\_changes / Payments |   |   | Each change and each payment on it |
| Money\_by\_batch / Bank\_returns |   |   | Totals, the four callers, the return file |
| Intruder\_signins / \_CarrierGate / \_mail |   |   | The raw intruder records with source rows |
| Method\_checks |   |   | Reconciliations, assumptions, and where this differs from the ticket |

**Sheet: Timeline**

| Timeline |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Eastern time (UTC-4) first, UTC beside it. Source = evidence file and row number (header is row 1). Red = money, grey = our response. Bank send times are the guide's 10:00 schedule. |   |   |   |   |   |   |
| Time (ET) | Time (UTC) | Account | Type | What happened | Source | Basis |
| 2026-09-29 13:06 | 2026-09-29 17:06 | ad4471 | Way in | Outside email arrives, "Revised rate confirmation ... signature needed". Twelve minutes later someone else signs in as ad4471. Likely the first lure; the message itself is not in the evidence. | Mailbox inventory ad4471 row 1387 | Inferred |
| 2026-09-29 13:18 | 2026-09-29 17:18 | ad4471 | Way in | First intruder sign-in, from a hosting provider in Ashburn. Push approved on the phone. | Entra row 781 | Shown |
| 2026-09-29 13:52 | 2026-09-29 17:52 | ad4471 | Data | Inbox copied, then Carrier Packets at 13:55:48. 14 Sent Items opened up to 14:14. | Purview row 116-119, 121-123 | Shown |
| 2026-10-01 20:03 | 2026-10-02 00:03 | ad4471 | Data | Inbox copied again. | Purview row 171 | Shown |
| 2026-10-01 20:14 | 2026-10-02 00:14 | ad4471 | CarrierGate | First CarrierGate session, from the Florence KY address. | CarrierGate row 2735; Entra row 1033 | Shown |
| 2026-10-01 20:35 | 2026-10-02 00:35 | ad4471 | Data | Downloads all 6,053 active carriers with full bank details (EXP-88397). Taxpayer IDs last 4 only. | CarrierGate row 2743 | Shown |
| 2026-10-05 09:40 | 2026-10-05 13:40 | ad4471 | Data | Inbox and Carrier Packets copied again (Packets 09:43:07). | Purview row 192, 193 | Shown |
| 2026-10-05 09:51 | 2026-10-05 13:51 | ad4471 | Hiding | Inbox rule "." sends replies about the phish to RSS Feeds. It later hides 13 messages. No removal on record. | Purview row 195; inventory ad4471, RSS Feeds | Shown |
| 2026-10-06 09:05 | 2026-10-06 13:05 | ad4471 | Spread | Sends "Updated remit-to policy" phish to 24 colleagues, then deletes the sent copy. | Purview row 213, 214; reported\_phish .eml | Shown |
| 2026-10-06 09:26 | 2026-10-06 13:26 | - | Response | Two staff report the phish. | Ticket 10/06 09:26 | Shown |
| 2026-10-06 09:31 | 2026-10-06 13:31 | dr2093 | Way in | dr2093 signs in on the fake page and approves the push. | Entra row 1326 | Shown |
| 2026-10-06 09:38 | 2026-10-06 13:38 | kp7719 | Blocked | Password worked; push declined, then ignored. | Entra row 1327, 1328 | Shown |
| 2026-10-06 09:47 | 2026-10-06 13:47 | rg1178 | Blocked | Password and push worked; stopped twice by the device-policy pilot. | Entra row 1331, 1332 | Shown |
| 2026-10-06 09:53 | 2026-10-06 13:53 | dr2093 | Data | Starts opening mail one item at a time. | Purview row 217 | Shown |
| 2026-10-06 10:02 | 2026-10-06 14:02 | jl6052 | Way in | jl6052 signs in on the fake page and approves the push. Not noticed until this review. | Entra row 1334 | Shown |
| 2026-10-06 10:12 | 2026-10-06 14:12 | dr2093 | Foothold | Adds their own phone (SM-A155F) to dr2093's sign-in methods. | Purview row 246 | Shown |
| 2026-10-06 10:20 | 2026-10-06 14:20 | dr2093 | Hiding | Inbox rule ".." hides mail about missing payments and bank changes. | Purview row 253 | Shown |
| 2026-10-06 11:20 | 2026-10-06 15:20 | tb3384 | Blocked | Three wrong passwords. | Entra row 1342-1344 | Shown |
| 2026-10-06 11:41 | 2026-10-06 15:41 | - | Response | Report closed as a spoofed sender. Link blocked at the web gateway. | Ticket 10/06 11:41 | Shown |
| 2026-10-06 22:12 | 2026-10-07 02:12 | dr2093 | Data | Opens the message holding the encrypted W-9 zip. | Purview row 1191 | Shown |
| 2026-10-06 22:43 | 2026-10-07 02:43 | dr2093 | Data | Mail log hits its limit. Item opens not recorded for about 24 hours. | Purview row 1226-1229 | Shown |
| 2026-10-07 02:41 | 2026-10-07 06:41 | jl6052 | Data | Opens SharePoint as jl6052. Contents unknown. | Entra row 1396 | Shown |
| 2026-10-07 20:05 | 2026-10-08 00:05 | dr2093 | Data | Downloads the Ohio 1099 file, 1,045 carriers, full taxpayer IDs (EXP-88412). | CarrierGate row 4112 | Shown |
| 2026-10-07 20:09 | 2026-10-08 00:09 | dr2093 | Data | Asks for the all-states 1099 file (EXP-88413). Never downloaded. | CarrierGate row 4114 | Shown |
| 2026-10-07 20:28 | 2026-10-08 00:28 | dr2093, ad4471 | Money | First three bank changes: CR-12730, CR-13519, CR-11100. Requested as dr2093, approved as ad4471 by 20:42. | CarrierGate row 4117-4127; Remit history row 88, 89, 91 | Shown |
| 2026-10-08 09:36 | 2026-10-08 13:36 | ad4471 | Money | Emails dr2093 a forged ACH form for CR-11778, then deletes the sent copy. dr2093 enters it at 10:14, nf4406 approves at 10:41. | Purview row 1254, 1255; inventory dr2093 row 1064; Remit history row 94 | Shown |
| 2026-10-08 12:18 | 2026-10-08 16:18 | dr2093, ad4471 | Money | Changes CR-14856, F-0118 (a factoring company) and CR-12525. Also approves dr2093's own request for CR-18653. | CarrierGate row 4313-4320; Remit history row 96-99 | Shown |
| 2026-10-08 20:57 | 2026-10-09 00:57 | - | Data | All-states 1099 file deleted unread. | CarrierGate row 4462 | Shown |
| 2026-10-08 22:41 | 2026-10-09 02:41 | dr2093 | Foothold | Creates CarrierGate token pat\_7f31c9, valid for a year. | CarrierGate row 4464 | Shown |
| 2026-10-08 22:49 | 2026-10-09 02:49 | dr2093, ad4471 | Money | Changes CR-15059. | CarrierGate row 4465-4467; Remit history row 104 | Shown |
| 2026-10-09 08:24 | 2026-10-09 12:24 | dr2093, ad4471 | Money | Requests CR-11873 (rejected by cr3867 at 09:12) and CR-12616 (approved as ad4471 at 08:46). | CarrierGate row 4473-4489, 4513; Remit history row 105, 106 | Shown |
| 2026-10-09 10:00 | 2026-10-09 14:00 | - | Money | Pay file to bank: 3 payments, \$11,046.19, to intruder accounts. | ACH payments rows 1364, 1425, 1471 | Shown |
| 2026-10-09 13:40 | 2026-10-09 17:40 | dr2093 | Response | Password reset and sessions revoked. Rule ".." removed 13:44. | Purview row 1285-1287; ticket | Shown |
| 2026-10-09 14:05 | 2026-10-09 18:05 | dr2093 | Blocked | Intruder's dr2093 session now fails. Same at 14:05:50, 16:22 and 10/10 12:47. | Entra row 1725, 1726, 1737, 1759 | Shown |
| 2026-10-09 15:02 | 2026-10-09 19:02 | ad4471 | Foothold | ad4471 session renewed, 82 minutes after the dr2093 reset and half an hour before the ticket says contained. | Entra row 1731 | Shown |
| 2026-10-09 15:30 | 2026-10-09 19:30 | - | Response | Ticket marked contained, one account. | Ticket 10/09 15:30 | Shown |
| 2026-10-10 12:50 | 2026-10-10 16:50 | dr2093 | Foothold | Token used for the first time, three minutes after the last dr2093 sign-in failed. | CarrierGate row 4787 | Shown |
| 2026-10-11 02:09 | 2026-10-11 06:09 | dr2093 | Data | Token pulls tax and bank data: all 804 KY carriers, 610 of 860 IN carriers. | CarrierGate row 4791-4802 | Shown |
| 2026-10-12 03:10 | 2026-10-12 07:10 | dr2093, ad4471 | Money | Token requests CR-16907; approved as ad4471 at 03:24. | CarrierGate row 4806-4808; Remit history row 118 | Shown |
| 2026-10-12 03:31 | 2026-10-12 07:31 | dr2093 | Data | Token pulls TN: bank details for all 593, tax data for the first 250. | CarrierGate row 4809-4813 | Shown |
| 2026-10-12 10:10 | 2026-10-12 14:10 | ad4471 | Data | Inbox copied for the last time on record. | Purview row 1298 | Shown |
| 2026-10-13 10:00 | 2026-10-13 14:00 | - | Money | Pay file to bank: 43 payments, \$154,074.53. One (\$2,961.40, CR-15059) comes back next day. | Payments sheet; return file row 13 | Shown |
| 2026-10-13 10:25 | 2026-10-13 14:25 | - | Response | Payables puts CR-11100 back after the carrier calls. | Remit history row 123 | Shown |
| 2026-10-13 20:58 | 2026-10-14 00:58 | jl6052 | Foothold | Last jl6052 use on record. | Entra row 1972 | Shown |
| 2026-10-13 21:12 | 2026-10-14 01:12 | dr2093, ad4471 | Money | Token requests CR-18975; approved as ad4471 at 21:23. | CarrierGate row 5354-5356; Remit history row 128 | Shown |
| 2026-10-13 21:30 | 2026-10-14 01:30 | dr2093 | Data | Token pulls all 176 WV carriers. | CarrierGate row 5357, 5358 | Shown |
| 2026-10-14 10:00 | 2026-10-14 14:00 | - | Money | Pay file to bank: 35 payments, \$112,484.47. | Payments sheet | Shown |
| 2026-10-14 21:20 | 2026-10-15 01:20 | dr2093 | Money | Token requests CR-16731. Still waiting for approval at the pull. | CarrierGate row 5682; Remit history row 133 | Shown |
| 2026-10-15 06:00 | 2026-10-15 10:00 | - | Money | Friday's batch is built with 37 payments, \$109,676.56, to intruder accounts. | Payments sheet, QUEUED | Shown |
| 2026-10-15 06:38 | 2026-10-15 10:38 | dr2093 | Data | Token pulls the first 500 of 778 IL carriers. Last token use on record. | CarrierGate row 5686, 5687 | Shown |
| 2026-10-15 07:05 | 2026-10-15 11:05 | ad4471 | Foothold | ad4471 session renewed. Last intruder record in the evidence. | Entra row 2110 | Shown |

**Sheet: Accounts**

| Accounts: who they had, from when to when, and whether they are out |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Times ET. "Last seen" is the last intruder record in the evidence, not the last time they could get in. |   |   |   |   |   |   |   |
| Account | CarrierGate role | How they got it | From (ET) | Last seen (ET) | Are they out? | What they did with it | Evidence |
| ad4471 | CSC | Sign-in with password and an approved phone push. A fake page is inferred. | 2026-09-29 13:18 | 2026-10-15 07:05 | NO. Same session live at the pull. No reset or sign-out on record. | Copied Inbox and Carrier Packets. Exported 6,053 active carriers. Sent the 10/06 phish and the 10/08 forged ACH form. Seven CarrierGate sessions from 10/01 to 10/13; approved bank changes in six of them. Hid replies with inbox rule ".", which has no removal on record. | Entra session 4db6a3fc, 26 sign-ins, rows 781 to 2110. Purview rows 116-123, 171, 192-195, 213, 214, 1254, 1255, 1298. First contact is inferred: see Timeline 09/29. |
| dr2093 | CPS | 10/06 phish, phone push approved | 2026-10-06 09:31 | 2026-10-09 08:31 | Session: YES, ended by the 10/09 13:40 reset. Later tries failed (50173). | Read 834 messages. Exported the Ohio 1099 file. Requested bank changes. Added a phone for approvals. Made the CarrierGate token below. | Entra session 9bde7ca4, rows 1326 to 1660; failures 1725, 1726, 1737, 1759. Purview rows 217-1275. |
| dr2093: token pat\_7f31c9 | CPS | Created in CarrierGate by the intruder | 2026-10-08 22:41 | 2026-10-15 06:39 | NO. Working at the pull, valid to 10/08/2027. The password reset did not touch it. | After the reset: pulled tax and bank data for KY, IN, TN, WV and part of IL, and requested three bank changes. | CarrierGate rows 4464, 4787 to 5687. Address 203.0.113.207. |
| dr2093: second phone | - | Added to the sign-in profile by the intruder | 2026-10-06 10:12 |   | NO record of removal. Ticket 10/09 14:35: both entries left in place. | Model SM-A155F. It can approve a sign-in, but the intruder would still need the new password. | Purview row 246, from 203.0.113.201. The staff phone is an iPhone. |
| jl6052 | none used | 10/06 phish, phone push approved | 2026-10-06 10:02 | 2026-10-13 20:58 | NO. Session working when last seen. No reset on record. | Renewed Exchange access five times over seven days and SharePoint once. What they read is not known: no audit pull for this account. No CarrierGate use. | Entra session b0e4cc6b, rows 1334, 1337, 1395, 1396, 1603, 1761, 1972. |
| Tried on 10/06 but did not get in |   |   |   |   |   |   |   |
| Account | CarrierGate role | What happened | From (ET) | To (ET) | Result | Reading | Evidence |
| rg1178 | CPM | Phone push approved twice | 2026-10-06 09:47 | 2026-10-06 09:48 | Blocked by device policy | Password and phone approval both went through. Only the enforced device-policy pilot stopped it. The password is known to them. | Entra rows 1331, 1332 (error 53000) |
| kp7719 | none used | Push declined, then ignored | 2026-10-06 09:38 | 2026-10-06 09:39 | Stopped by the user | The prompt only appears after a correct password, so the password is known to them. | Entra rows 1327, 1328 (error 500121) |
| tb3384 | none used | Three wrong passwords | 2026-10-06 11:20 | 2026-10-06 11:20 | Failed | No working password was captured in these tries. | Entra rows 1342-1344 (error 50126) |
| Intruder addresses |   |   |   |   |   |   |   |
| IP address |   | Location shown | First (ET) | Last (ET) | Used for | Why it matters |   |
| 198.51.100.87 |   | Ashburn VA, hosting | 2026-09-29 13:18 | 2026-10-06 11:20 | Fake sign-in page | All the first sign-ins and all the failed tries. |   |
| 203.0.113.201 |   | Dallas TX, hosting | 2026-09-29 13:27 | 2026-10-07 02:41 | Mail reading, phone added, rule ".." |   |   |
| 198.51.100.142 |   | Florence KY, home internet | 2026-10-01 19:58 | 2026-10-09 16:22 | CarrierGate, both forged mails | The ticket took this for dr2093 at home. dr2093's home address is 198.51.100.113 on an enrolled laptop. This one has no device ID and carries three accounts. It is also the originating address in the reported phish. |   |
| 203.0.113.58 |   | Hamilton OH, home internet | 2026-10-10 12:44 | 2026-10-15 07:05 | Everything in a browser since 10/10 |   |   |
| 203.0.113.207 |   | Not in Entra log | 2026-10-10 12:50 | 2026-10-15 06:39 | CarrierGate token | Goes straight to the API gateway, so Entra never sees it. |   |
| Checked and cleared: wh2288 (VPN in Dallas) and gw1490 (Phoenix) are on enrolled company laptops. 70 scripted password guesses from overseas against 31 accounts since 09/21 all failed and look unrelated. |   |   |   |   |   |   |   |

**Sheet: Weaknesses**

| Weaknesses that let them in and let them carry on |   |   |   |
|---|---|---|---|
| Findings only. Fixes are with Roger's team. |   |   |   |
| # | Weakness | What it allowed | Evidence |
|   | LET THEM IN |   |   |
| 1 | Phone-push approval works on a fake sign-in page | The page passed the password and the push through to Microsoft and kept the session. Four staff approved the push; three of those accounts were opened and the fourth was stopped by device policy. The stolen session then worked from other addresses with no new prompt, for ad4471 up to the pull, 16 … | Entra rows 781, 1326, 1334. Same session ID from several addresses (Intruder\_signins). |
| 2 | Device policy CA014 was report-only for most staff | Every one of the 46 successful intruder sign-ins is marked as one the policy would have failed. Where it was enforced (pilot group), it stopped them with a correct password and an approved push. | Entra "Conditional access detail": 46 of 46 reportOnlyFailure. Pilot block: rows 1331, 1332. |
|   | LET THEM CARRY ON |   |   |
| 3 | The 10/06 report was closed as a spoofed sender | Staff reported it at 09:26 ET, before dr2093 (09:31) and jl6052 (10:02) gave up their logins. The headers show it was sent from inside, signed in as ad4471. | Ticket 10/06 11:41. Phish header: AuthAs Internal, X-Originating-IP 198.51.100.142. |
| 4 | The 10/09 reset covered one account of three and not the token | ad4471 and jl6052 stayed open. The token kept working. Everything pulled through the API, and the last three bank requests, came after the ticket said contained. | Ticket 10/09 13:40 to 15:30. CarrierGate rows 4787 onward. |
| 5 | A new approval phone can be added from a stolen session | The intruder registered their own phone 41 minutes after getting in. It was seen on 10/09 and left. | Purview row 246. Ticket 10/09 14:35. |
| 6 | CarrierGate tokens sit outside sign-in controls | Any user can make one, for up to a year, with their full role. It works straight from the internet with no MFA or device check, and a password reset does not end it. | Guide 3.3, 9.1. CarrierGate row 4464 onward. |
| 7 | The two-person rule checks for two accounts, not two people | With dr2093 and ad4471 in hand they were both people. The callback note is free text and "verified" was enough. The one request from an intruder session that reached a real second reviewer (RC-60315) was rejected. | Guide 7.1. Bank\_changes. RC-60304 shows the other way round it: a real reviewer approved a change that began with a forged email. |
| 8 | A factoring company's account changes the same way as one carrier's | One request (RC-60308) moved every F-0118 carrier at once: 81 percent of the money sent. | Guide 7.2. RC-60308. Money\_by\_batch. |
| 9 | One role can pull full SSNs and bank details in bulk | The CPS role sees both in full, by export or API, with no second approval in the guide. Nothing in the ticket shows an alert on any pull. | Guide 3.2, 5, 6. |
| 10 | W-9s with SSNs are kept in a staff mailbox | One mailbox copy gave them W-9s for 131 people, 45 of whom never became carriers. | SSN\_by\_state, lower table. |
| 11 | CarrierGate logs the proxy, not the user's address | Intruder sessions look the same as staff sessions unless the token ID is matched to Entra. That is why two sign-offs looked like two people. | Guide 9.1. Method\_checks. |
| 12 | Mail logging stops at volume | After about 1,000 opened items the log went quiet for a day, which is why the 1099 corrections file cannot be ruled out. | Purview rows 1226-1229. |

**Sheet: SSN\_by\_state**

| People whose full Social Security number was exposed, by state, each person counted once |   |   |   |   |   |
|---|---|---|---|---|---|
| State = carrier home\_state, or the state on the application. It may not be where the person lives. |   |   |   |   |   |
| State | People shown | CarrierGate only | Mailbox only | Both | Not ruled out: encrypted zip, not already counted |
| OH | 390 | 368 | 20 | 2 | 2 |
| KY | 221 | 208 | 6 | 7 | 0 |
| IN | 187 | 171 | 4 | 12 | 0 |
| IL | 147 | 135 | 12 | 0 | 2 |
| TN | 89 | 77 | 12 | 0 | 0 |
| WV | 50 | 48 | 0 | 2 | 0 |
| MI | 12 | 0 | 12 | 0 | 1 |
| PA | 9 | 0 | 9 | 0 | 2 |
| FL | 8 | 0 | 8 | 0 | 0 |
| MO | 7 | 0 | 7 | 0 | 1 |
| TX | 6 | 0 | 6 | 0 | 3 |
| GA | 5 | 0 | 5 | 0 | 0 |
| VA | 3 | 0 | 3 | 0 | 2 |
| AL | 2 | 0 | 2 | 0 | 0 |
| NC | 2 | 0 | 2 | 0 | 2 |
| Total | 1138 | 1007 | 108 | 23 | 15 |
| State unknown (1099 corrections file) |   |   |   |   | 186 |
| From records to people |   |   |   |   |   |
| Step | Count | How |   |   |   |
| CarrierGate records with a full SSN | 1069 | SSN\_rows, carrier\_master lines |   |   |   |
| People in those records | 1030 | SSN\_people, all but mailbox-only. One person can hold several carrier records. |   |   |   |
| Messages with a W-9 carrying an SSN | 138 | SSN\_rows, mailbox lines (resends and forwards included) |   |   |   |
| People in those messages | 131 | SSN\_people column J |   |   |   |
| Less: in both | -23 | Counted once |   |   |   |
| People shown | 1138 | Ties to the total above |   |   |   |
| 45 of the mailbox people are applicants who never became carriers, so there is no token to match them on. Each application is counted as one person. |   |   |   |   |   |
| A further 1,025 people had only the last four digits of their SSN in the 10/01 export (EXP-88397). ad4471's role sees last 4 only. They are not in this count. |   |   |   |   |   |
| Full SSN means the taxpayer ID type is SSN. Sole proprietors and single-member LLCs using an EIN are left out. |   |   |   |   |   |

**Sheet: SSN\_people**

| One row per person (full SSN shown to have been taken) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Person key = tin\_token, or the application reference where the applicant is not in the carrier master. 1 = exposed through that source. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Person key | Key type | State | OH 1099 file | API KY | API IN | API TN | API WV | API IL | Mailbox | Sources | First taken (ET) | Carrier IDs | Application refs | SSN\_rows lines |
| APP-30156 | application | AL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30156 | 1095 |
| APP-30513 | application | AL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30513 | 1132 |
| t\_1420ab20fcb7 | tin\_token | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-18904 | APP-45145 | 1081 |
| t\_65d578acfcd8 | tin\_token | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-19121 | APP-45692 | 1178 |
| t\_6a6ef0cbe688 | tin\_token | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-18928 | APP-45204 | 1085 |
| t\_848073d4c594 | tin\_token | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-19116 | APP-45680 | 1172 |
| APP-30057 | application | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30057 | 1148 |
| APP-30197 | application | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30197 | 1074 |
| APP-30399 | application | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30399 | 1189 |
| APP-30471 | application | FL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 |   | APP-30471 | 1145 |
| t\_7df0f775a226 | tin\_token | GA |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-18913 | APP-45170 | 1083 |
| t\_9b7d40539b10 | tin\_token | GA |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:52 | CR-19137 | APP-45732 | 1192 |
| t\_ed3393bd002e | tin\_token | GA |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-19162 | APP-45791 | 1195 |
| t\_f656abebdff2 | tin\_token | GA |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-19069 | APP-45569 | 1150 |
| APP-30562 | application | GA |   |   |   |   |   |   | 1 | 1 | 2026-09-29 14:02 |   | APP-30562 | 1137 |
| t\_01c935a13ee0 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12642 |   | 993 |
| t\_01e3a79d12bd | tin\_token | IL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-18896 | APP-45126 | 1077 |
| t\_0238cbd23407 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11820 |   | 972 |
| t\_02d00ff21967 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11283 |   | 958 |
| t\_04d9dd1e6305 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-15379 |   | 1061 |
| t\_075f0bf493f4 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12782 |   | 996 |
| t\_087d5cca9a87 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-15033 |   | 1046 |
| t\_0893814d7362 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11968 |   | 979 |
| t\_0ac301f9c707 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-13712 |   | 1018 |
| t\_0dc1684b3bc5 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-13727 |   | 1020 |
| t\_1244c095128c | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-10621 |   | 944 |
| t\_12613a1104fc | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11931 |   | 975 |
| t\_12cc25186124 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12697 |   | 995 |
| t\_1497898b62f7 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11940 |   | 976 |
| t\_14d25b2aff75 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12052 |   | 984 |
| t\_15269eb3b2ab | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11641 |   | 966 |
| t\_17b097631bb9 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-10693 |   | 945 |
| t\_1b3e484f5905 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12487 |   | 989 |
| t\_1b986c4a1a78 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12077, CR-15272 |   | 985, 1056 |
| t\_1c46a7e4ae41 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11970 |   | 980 |
| t\_1c4be48c7dfd | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-15109 |   | 1050 |
| t\_1da67237c097 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12421 |   | 988 |
| t\_1dca726ae0d0 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12829 |   | 997 |
| t\_1e5b654e4922 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-10044 |   | 931 |
| t\_22560adf0ab4 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-14143 |   | 1027 |
| t\_236b635385a2 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12625 |   | 992 |
| t\_24510d983f45 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-13391, CR-14965 |   | 1006, 1044 |
| t\_25c79888b972 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12689 |   | 994 |
| t\_26a07ae4757e | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12297 |   | 986 |
| t\_26ad09b5f397 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11721 |   | 969 |
| t\_26c0666d68e1 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11819 |   | 971 |
| t\_26dd56466149 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-15445 |   | 1064 |
| t\_276c197b8d2b | tin\_token | IL |   |   |   |   |   |   | 1 | 1 | 2026-09-29 13:55 | CR-19110 | APP-45668 | 1173 |
| t\_2c86f6bc9fd0 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-10537 |   | 940 |
| t\_2d0bfe8db972 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-15461 |   | 1065 |
| t\_2e5f6c40791d | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-11709 |   | 968 |
| t\_2f54ef410799 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-13784 |   | 1021 |
| t\_31c36696e969 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-10541 |   | 941 |
| t\_3632e7700ae8 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12905 |   | 999 |
| t\_38143c61457b | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-14810 |   | 1041 |
| t\_39f90d9e5fd1 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:38 | CR-12864 |   | 998 |
| t\_3f682a467667 | tin\_token | IL |   |   |   |   |   | 1 |   | 1 | 2026-10-15 06:39 | CR-13161 |   | 1002 |

… (1,081 more rows in the original file)

**Sheet: SSN\_rows**

| Every record that carried a full SSN out, before removing duplicates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each line is one carrier record returned by CarrierGate or one message in the synced/opened mail. Filter on Person key to see why someone is counted once. |   |   |   |   |   |   |   |
| Source | Taken at (ET) | Evidence sheet | Source row | Carrier ID | Application | Person key | State |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 44 | CR-10043 |   | t\_54f7a88b8755 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 70 | CR-10069 |   | t\_1504e362e4bc | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 74 | CR-10073 |   | t\_b3437499e7b3 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 75 | CR-10074 |   | t\_90318c01f73c | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 78 | CR-10077 |   | t\_81ffb662042a | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 81 | CR-10080 |   | t\_999cca4e6419 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 91 | CR-10090 |   | t\_7de32f89ef7e | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 93 | CR-10092 |   | t\_3f029f76c849 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 98 | CR-10097 |   | t\_a7b6fefaa75c | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 109 | CR-10108 |   | t\_922529efade5 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 158 | CR-10157 |   | t\_51df0af25721 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 167 | CR-10166 |   | t\_e4b4be889379 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 168 | CR-10167 |   | t\_a8d6fe922a9c | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 172 | CR-10171 |   | t\_c87569bf61f6 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 175 | CR-10174 |   | t\_1da30647ae80 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 192 | CR-10191 |   | t\_7615dcacdaaf | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 196 | CR-10195 |   | t\_151ccbfd9dba | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 227 | CR-10226 |   | t\_2861b995a674 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 244 | CR-10243 |   | t\_1c71ffe111a7 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 270 | CR-10269 |   | t\_a304d9e6a52b | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 311 | CR-10310 |   | t\_5ba5fd872e16 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 360 | CR-10359 |   | t\_cd034c716502 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 395 | CR-10394 |   | t\_206618d9f8f7 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 399 | CR-10398 |   | t\_5f3e330f66b9 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 451 | CR-10450 |   | t\_3b2f23084108 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 489 | CR-10488 |   | t\_6a61996d3c9b | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 540 | CR-10539 |   | t\_c77ee76b1197 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 545 | CR-10544 |   | t\_63f6c70f5676 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 619 | CR-10618 |   | t\_6e25cd5bf0db | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 637 | CR-10636 |   | t\_f6de60b1edb1 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 649 | CR-10648 |   | t\_9cf440890790 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 650 | CR-10649 |   | t\_36c1bf189890 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 693 | CR-10692 |   | t\_a40b9c3e420f | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 711 | CR-10710 |   | t\_251b1ff296d6 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 734 | CR-10733 |   | t\_d9bb2970f499 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 745 | CR-10744 |   | t\_b4051040758c | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 770 | CR-10769 |   | t\_87181862cd58 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 785 | CR-10784 |   | t\_8b9c989e5ac6 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 848 | CR-10847 |   | t\_8c89948d171a | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 868 | CR-10867 |   | t\_c356305eee0b | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 872 | CR-10871 |   | t\_9807083dd2df | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 873 | CR-10872 |   | t\_9de7468e4143 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 891 | CR-10890 |   | t\_a7b654bdf819 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 934 | CR-10933 |   | t\_e3089e7f9ced | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 975 | CR-10974 |   | t\_ad0c367d1fa2 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1008 | CR-11007 |   | t\_a378b634b474 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1061 | CR-11060 |   | t\_2d5f9f195edb | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1063 | CR-11062 |   | t\_515ceac6bb07 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1068 | CR-11067 |   | t\_444136dc533e | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1077 | CR-11076 |   | t\_cfc46642ca9f | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1081 | CR-11080 |   | t\_46398b871c9d | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1082 | CR-11081 |   | t\_b89cd82c074a | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1174 | CR-11173 |   | t\_5a6634baabfa | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1198 | CR-11197 |   | t\_54fea3e2d457 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1208 | CR-11207 |   | t\_75112bb92cd7 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1226 | CR-11225 |   | t\_fcc218d05ae9 | OH |
| EXP-88412 (OH 1099 file) | 2026-10-07 20:05 | carrier\_master, carriers | 1230 | CR-11229 |   | t\_869f1ebb336b | OH |

… (1,150 more rows in the original file)

**Sheet: Not\_ruled\_out**

| What we cannot rule out, and what the log shows they did not get |   |   |   |   |
|---|---|---|---|---|
| Kept apart from the shown count. Nothing on this sheet is included in SSN\_by\_state column B. |   |   |   |   |
| Cannot rule out | People (max) | Why it is open | What would answer it |   |
| 1. Encrypted zip of W-9s, carriers CR-18367 to CR-18430, in dr2093's mailbox | 15 | They opened the message on 10/06 at 22:12:27 ET (purview row 1191; dr2093 inventory row 471). The attachment is encrypted, so DLP could not scan it and nothing shows whether they could open it. 64 carriers, 20 people with SSNs, listed below. Column B is the part not already in the shown count. | Where and how the zip password was sent, and whether that message was in a mailbox they had. |   |
| 2. TY2025 1099 corrections spreadsheet in dr2093's mailbox | 186 | 186 distinct SSNs per DLP (dr2093 inventory row 635). No record of it being opened, but mail logging hit its limit on 10/06 at 22:43:46 ET (purview rows 1226-1229 are flagged throttled) and item opens were not logged for about 24 hours. They renewed mailbox access twice in that gap (sign-in rows … | Run the attachment through the same token function with state added, then compare with SSN\_people. Ask Microsoft support whether any server-side record of the gap exists. |   |
| 3. jl6052 mailbox and SharePoint | not known | Account held from 10/06. Seven sign-ins, including SharePoint on 10/07 at 02:41 ET. No audit search, mailbox inventory or session status was pulled for jl6052. | Purview audit search, mailbox inventory with DLP scan, and SharePoint file activity for jl6052 from 10/06. |   |
| 4. Anything taken after the evidence pull | not known | The CarrierGate token was still working at 06:39 ET on 10/15. They were part-way through Illinois: 278 carriers, 64 people not yet in the count, had not been returned. Tennessee stopped after page 1 with tax data (86 more people). | CarrierGate log for pat\_7f31c9 and src 203.0.113.207 after 10/15 06:39 ET. |   |
| 5. Mail that has since aged out or been deleted | not known | They copied ad4471's Inbox and Carrier Packets on 09/29. The inventory was taken 10/14 and items before 07/01 had already aged out by then, so older packets present on 09/29 would not show. | Exchange retention settings and run dates, plus Recoverable Items or a backup of ad4471 from 09/29. |   |
| 6. SSNs typed in message text, and bank details in mail | not known | DLP scanned attachments for SSN and EIN only. They opened 834 messages in dr2093's mailbox, 144 of them in Remit Changes, 31 of those with a scan.pdf. | DLP content scan of message bodies, and a bank-account scan of the opened messages. |   |
| Most people items 1 and 2 could add | 201 | Items 3 to 6 have no number. |   |   |
| Not taken, according to the logs |   |   |   |   |
| Item | Size | Evidence | Note |   |
| EXP-88413, 1099 file for all states | 4982 | Ready 10/07 20:57 ET, purged 10/08 20:57 ET "not retrieved within 24h" (CarrierGate rows 4128, 4462). Their API attempt on 10/11 at 02:04 ET returned 410 and 0 rows (row 4791). | This is the "worst case" figure in the ticket. It counts carriers, not people, and the file never left. |   |
| Indiana page 3 | 250 | 504 error, 0 rows (row 4800). They moved on and did not retry. | Carriers CR-15427 to CR-17990 in state order. 65 people with SSNs; 7 of them are counted through other sources. |   |
| Tennessee tax data after page 1 | 343 | 429 error on page 2, 0 rows (row 4813). | Bank details for all 593 TN carriers did go (rows 4809-4811). |   |
| Archive\\2025 Packets, ad4471 | 373 | No audit record of that folder by the intruder. Logging for ad4471 was never throttled. | 128 people with SSNs. 23 packets that reached Carrier Packets after the last copy on 10/05 are also outside the count. |   |
| People in the encrypted zip (item 1) |   |   |   |   |
| Person key | State | Carrier ID / carrier\_master row | Comparison | Already in shown count? |
| t\_189d8ae61f68 | IL | CR-18372 / row 8373 | COUNTIF on SSN\_people column A | No |
| t\_1abfb3cec8bb | IL | CR-18420 / row 8421 | COUNTIF on SSN\_people column A | No |
| t\_cea4f8f6f6c8 | IN | CR-18397 / row 8398 | COUNTIF on SSN\_people column A | Yes |
| t\_ecdb55a13553 | IN | CR-18411 / row 8412 | COUNTIF on SSN\_people column A | Yes |
| t\_802ee5481537 | KY | CR-18367 / row 8368 | COUNTIF on SSN\_people column A | Yes |
| t\_a6a1f6660d90 | KY | CR-18382 / row 8383 | COUNTIF on SSN\_people column A | Yes |
| t\_f36ee3b8768c | KY | CR-18428 / row 8429 | COUNTIF on SSN\_people column A | Yes |
| t\_46d6ee31ad0d | MI | CR-18425 / row 8426 | COUNTIF on SSN\_people column A | No |
| t\_125f3dfdd71b | MO | CR-18407 / row 8408 | COUNTIF on SSN\_people column A | No |
| t\_39fa457eb60f | NC | CR-18368 / row 8369 | COUNTIF on SSN\_people column A | No |
| t\_5a420da4d119 | NC | CR-18419 / row 8420 | COUNTIF on SSN\_people column A | No |
| t\_b1614bc7b18f | OH | CR-18385 / row 8386 | COUNTIF on SSN\_people column A | No |
| t\_b4a21af9b96f | OH | CR-18402 / row 8403 | COUNTIF on SSN\_people column A | No |
| t\_c627c26166db | PA | CR-18398 / row 8399 | COUNTIF on SSN\_people column A | No |
| t\_3122cf711f39 | PA | CR-18430 / row 8431 | COUNTIF on SSN\_people column A | No |
| t\_af58a7bd2fd6 | TX | CR-18396 / row 8397 | COUNTIF on SSN\_people column A | No |
| t\_fbd1424dc582 | TX | CR-18416 / row 8417 | COUNTIF on SSN\_people column A | No |
| t\_629f6c640c32 | TX | CR-18427 / row 8428 | COUNTIF on SSN\_people column A | No |
| t\_bedb5eaed63e | VA | CR-18379 / row 8380 | COUNTIF on SSN\_people column A | No |
| t\_071f1d76ab3d | VA | CR-18400 / row 8401 | COUNTIF on SSN\_people column A | No |

**Sheet: Data\_pulls**

| Every intruder data pull, what it returned, and how the rows were identified |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The logs give row counts, not row contents. Rows were rebuilt from carrier\_master using the filter, the time and the paging rules in the admin guide (6.1, 5.2). Rebuilt count must equal logged count. |   |   |   |   |   |   |   |   |   |   |   |
| Time (ET) | Account | Through | What | HTTP | Rows logged | Rows rebuilt | Match | Carrier ID range | Full SSN rows | Bank details | Outcome / note |
| 2026-09-29 13:52 | ad4471 | Mailbox sync | Folder copied: Inbox |   |   |   |   |   |   | No | 42 carrier packets in the folder by then, 8 with an SSN. Purview row 116. |
| 2026-09-29 13:55 | ad4471 | Mailbox sync | Folder copied: Inbox\\Carrier Packets |   |   |   |   |   |   | No | 351 carrier packets in the folder by then, 115 with an SSN. Purview row 117. |
| 2026-09-29 14:02 | ad4471 | Mailbox, items opened | 14 Sent Items messages opened, up to 14:14 ET |   |   |   |   |   |   | No | 4 were forwarded packets, 3 with an SSN. Purview rows 118, 119, 121, 122, 123. |
| 2026-10-01 20:03 | ad4471 | Mailbox sync | Folder copied: Inbox |   |   |   |   |   |   | No | 44 carrier packets in the folder by then, 9 with an SSN. Purview row 171. |
| 2026-10-01 20:35 | ad4471 | Export download | EXP-88397, CARRIER\_PROFILE, all active carriers | 200 | 6053 | 6053 | OK | CR-10001 to CR-19168 | 0 | Yes | Last 4 of taxpayer ID only (CSC role). Full bank details. CarrierGate row 2743. |
| 2026-10-05 09:40 | ad4471 | Mailbox sync | Folder copied: Inbox |   |   |   |   |   |   | No | 46 carrier packets in the folder by then, 9 with an SSN. Purview row 192. |
| 2026-10-05 09:43 | ad4471 | Mailbox sync | Folder copied: Inbox\\Carrier Packets |   |   |   |   |   |   | No | 376 carrier packets in the folder by then, 124 with an SSN. Purview row 193. |
| 2026-10-06 09:53 | dr2093 | Mailbox, items opened | 834 different messages opened up to 10/09 08:21 ET |   |   |   |   |   |   | Not known | No SSN in scanned attachments. One encrypted zip (Not\_ruled\_out item 1). Logging gap from 10/06 22:43 ET. |
| 2026-10-07 20:05 | dr2093 | Export download | EXP-88412, 1099\_PREP, home\_state OH | 200 | 1045 | 1045 | OK | CR-10005 to CR-18313 | 384 | No | Full taxpayer ID, name, address, 2025 pay. CarrierGate row 4112. |
| 2026-10-11 02:04 | dr2093 | Token (API) | EXP-88413 file, all states | 410 | 0 | 0 | OK |   | 0 | No | Not obtained: file had been purged. CarrierGate row 4791. |
| 2026-10-11 02:09 | dr2093 | Token (API) | KY page 1, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-10011 to CR-12730 | 78 | Yes | CarrierGate row 4792. |
| 2026-10-11 02:09 | dr2093 | Token (API) | KY page 2, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-12742 to CR-15640 | 64 | Yes | CarrierGate row 4793. |
| 2026-10-11 02:09 | dr2093 | Token (API) | KY page 3, taxpayer ID and bank details | 429 | 0 | 0 | OK |   | 0 | No | CarrierGate row 4794. Rate limit, nothing returned. |
| 2026-10-11 02:10 | dr2093 | Token (API) | KY page 3, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-15641 to CR-18521 | 67 | Yes | CarrierGate row 4795. |
| 2026-10-11 02:11 | dr2093 | Token (API) | KY page 4, taxpayer ID and bank details | 200 | 54 | 54 | OK | CR-18547 to CR-19183 | 15 | Yes | CarrierGate row 4796. |
| 2026-10-11 02:11 | dr2093 | Token (API) | KY page 5, taxpayer ID and bank details | 200 | 0 | 0 | OK |   | 0 | No | CarrierGate row 4797. Past the end. |
| 2026-10-11 02:15 | dr2093 | Token (API) | IN page 1, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-10002 to CR-12712 | 75 | Yes | CarrierGate row 4798. |
| 2026-10-11 02:16 | dr2093 | Token (API) | IN page 2, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-12718 to CR-15406 | 80 | Yes | CarrierGate row 4799. |
| 2026-10-11 02:16 | dr2093 | Token (API) | IN page 3, taxpayer ID and bank details | 504 | 0 | 0 | OK |   | 0 | No | CarrierGate row 4800. Timed out, nothing returned, never retried. |
| 2026-10-11 02:17 | dr2093 | Token (API) | IN page 4, taxpayer ID and bank details | 200 | 110 | 110 | OK | CR-17997 to CR-19175 | 34 | Yes | CarrierGate row 4801. |
| 2026-10-11 02:17 | dr2093 | Token (API) | IN page 5, taxpayer ID and bank details | 200 | 0 | 0 | OK |   | 0 | No | CarrierGate row 4802. Past the end. |
| 2026-10-12 03:31 | dr2093 | Token (API) | TN page 1, bank details only | 200 | 250 | 250 | OK | CR-10034 to CR-14110 | 0 | Yes | CarrierGate row 4809. |
| 2026-10-12 03:31 | dr2093 | Token (API) | TN page 2, bank details only | 200 | 250 | 250 | OK | CR-14120 to CR-17918 | 0 | Yes | CarrierGate row 4810. |
| 2026-10-12 03:32 | dr2093 | Token (API) | TN page 3, bank details only | 200 | 93 | 93 | OK | CR-17927 to CR-19188 | 0 | Yes | CarrierGate row 4811. |
| 2026-10-12 03:34 | dr2093 | Token (API) | TN page 1, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-10034 to CR-14110 | 77 | Yes | CarrierGate row 4812. |
| 2026-10-12 03:34 | dr2093 | Token (API) | TN page 2, taxpayer ID and bank details | 429 | 0 | 0 | OK |   | 0 | No | CarrierGate row 4813. Rate limit, nothing returned. |
| 2026-10-12 10:10 | ad4471 | Mailbox sync | Folder copied: Inbox |   |   |   |   |   |   | No | 51 carrier packets in the folder by then, 11 with an SSN. Purview row 1298. |
| 2026-10-13 21:30 | dr2093 | Token (API) | WV page 1, taxpayer ID and bank details | 200 | 176 | 176 | OK | CR-10048 to CR-19182 | 52 | Yes | CarrierGate row 5357. |
| 2026-10-13 21:30 | dr2093 | Token (API) | WV page 2, taxpayer ID and bank details | 200 | 0 | 0 | OK |   | 0 | No | CarrierGate row 5358. Past the end. |
| 2026-10-15 06:38 | dr2093 | Token (API) | IL page 1, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-10019 to CR-13029 | 69 | Yes | CarrierGate row 5686. |
| 2026-10-15 06:39 | dr2093 | Token (API) | IL page 2, taxpayer ID and bank details | 200 | 250 | 250 | OK | CR-13033 to CR-15801 | 74 | Yes | CarrierGate row 5687. |
| Total |   |   | Rows returned by CarrierGate with a full taxpayer ID / full SSN rows |   | 3385 |   |   |   | 1069 |   | Full SSN rows tie to SSN\_by\_state, "CarrierGate records with a full SSN". |

**Sheet: Bank\_carriers**

| Carriers whose bank details were exposed (one row per carrier) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Own = the carrier's own account. Factor = the record points to a factoring company's account. 1 = returned by that pull. |   |   |   |   |   |   |   |   |   |
| Counts |   |   |   |   |   |   |   |   |   |
| Carriers with bank details exposed |   |   |   |   |   | 7046 |   |   |   |
| of which their own account |   |   |   |   |   | 4619 |   |   |   |
| of which a factoring company's account |   |   |   |   |   | 2427 |   |   |   |
| factoring companies those point to |   |   |   |   |   | 34 |   |   |   |
| Added by the token after the 10/09 reset (not in the 10/01 export) |   |   |   |   |   | 993 |   |   |   |
| F-0118: pulls after 10/08 return the intruder's own account, so its genuine account was exposed only if the 10/01 export fills in factor details. The guide does not say. |   |   |   |   |   |   |   |   |   |
| factor\_id is as of 10/15. The evidence does not say whether any factor assignment changed since 10/01. Pay batches from 10/02 on agree with it for every line. |   |   |   |   |   |   |   |   |   |
| Carrier ID | Master row | Factor ID | Account type | Export 10/01 | API KY | API IN | API TN | API WV | API IL |
| CR-10001 | 2 |   | Own | 1 |   |   |   |   |   |
| CR-10002 | 3 |   | Own |   |   | 1 |   |   |   |
| CR-10003 | 4 |   | Own | 1 |   |   |   |   |   |
| CR-10006 | 7 | F-0128 | Factor | 1 |   | 1 |   |   |   |
| CR-10007 | 8 | F-0123 | Factor | 1 |   |   |   |   |   |
| CR-10009 | 10 |   | Own | 1 |   |   |   |   |   |
| CR-10010 | 11 | F-0134 | Factor | 1 |   |   |   |   |   |
| CR-10011 | 12 | F-0119 | Factor | 1 | 1 |   |   |   |   |
| CR-10012 | 13 | F-0111 | Factor | 1 |   |   |   |   |   |
| CR-10013 | 14 |   | Own | 1 |   |   |   |   |   |
| CR-10014 | 15 |   | Own | 1 |   |   |   |   |   |
| CR-10015 | 16 |   | Own |   |   | 1 |   |   |   |
| CR-10017 | 18 |   | Own | 1 |   |   |   |   |   |
| CR-10019 | 20 |   | Own |   |   |   |   |   | 1 |
| CR-10022 | 23 |   | Own | 1 |   |   |   |   |   |
| CR-10023 | 24 | F-0122 | Factor | 1 |   |   |   |   |   |
| CR-10026 | 27 | F-0127 | Factor | 1 |   |   |   |   | 1 |
| CR-10031 | 32 |   | Own |   |   |   |   |   | 1 |
| CR-10032 | 33 | F-0107 | Factor | 1 | 1 |   |   |   |   |
| CR-10033 | 34 |   | Own | 1 |   |   |   |   |   |
| CR-10034 | 35 | F-0114 | Factor | 1 |   |   | 1 |   |   |
| CR-10035 | 36 | F-0120 | Factor |   |   |   | 1 |   |   |
| CR-10036 | 37 |   | Own |   |   |   |   |   | 1 |
| CR-10037 | 38 |   | Own | 1 |   |   |   |   |   |
| CR-10038 | 39 | F-0118 | Factor | 1 | 1 |   |   |   |   |
| CR-10039 | 40 | F-0112 | Factor |   |   |   |   |   | 1 |
| CR-10040 | 41 | F-0122 | Factor | 1 |   |   |   |   |   |
| CR-10041 | 42 |   | Own |   |   |   | 1 |   |   |
| CR-10044 | 45 | F-0126 | Factor | 1 |   |   |   |   | 1 |
| CR-10045 | 46 |   | Own | 1 |   | 1 |   |   |   |
| CR-10046 | 47 |   | Own |   | 1 |   |   |   |   |
| CR-10047 | 48 | F-0121 | Factor | 1 |   |   |   |   |   |
| CR-10048 | 49 |   | Own | 1 |   |   |   | 1 |   |
| CR-10049 | 50 |   | Own | 1 |   |   |   | 1 |   |
| CR-10050 | 51 | F-0118 | Factor |   |   |   |   | 1 |   |
| CR-10051 | 52 | F-0116 | Factor |   | 1 |   |   |   |   |
| CR-10054 | 55 |   | Own | 1 |   |   |   |   | 1 |
| CR-10055 | 56 |   | Own | 1 |   |   |   |   |   |
| CR-10056 | 57 |   | Own | 1 | 1 |   |   |   |   |
| CR-10057 | 58 |   | Own |   |   |   |   | 1 |   |
| CR-10058 | 59 | F-0128 | Factor | 1 | 1 |   |   |   |   |
| CR-10059 | 60 |   | Own | 1 |   |   |   |   |   |
| CR-10060 | 61 | F-0118 | Factor | 1 |   |   |   |   |   |
| CR-10061 | 62 | F-0117 | Factor |   |   |   | 1 |   |   |
| CR-10062 | 63 |   | Own |   |   |   |   |   | 1 |
| CR-10063 | 64 |   | Own | 1 |   |   |   |   |   |
| CR-10064 | 65 |   | Own | 1 |   |   |   |   |   |
| CR-10065 | 66 |   | Own | 1 |   |   |   |   |   |
| CR-10067 | 68 |   | Own | 1 |   |   |   |   |   |

… (6,997 more rows in the original file)

**Sheet: Bank\_changes**

| Bank changes: theirs, and the ones that only look like theirs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amounts are live SUMIFS on the Payments sheet. Carriers' own old accounts are left out on purpose; use the source row to find them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change | Carrier / factor | Requested (ET) | By account | Channel | Decided (ET) | By account | Status | Intruder account | Account last 4 | Why we call it this | Sent | Sent (\$) | Returned | Returned (\$) | Still out (\$) |
| RC-60298 | CR-12730 | 2026-10-07 20:28 | dr2093 | WEB | 2026-10-07 20:41 | ad4471 | APPLIED | A | 0378 | Requested and approved in intruder sessions. | 3 | 12186.2 | 0 | 0 | 12186.2 |
| RC-60299 | CR-13519 | 2026-10-07 20:31 | dr2093 | WEB | 2026-10-07 20:41 | ad4471 | APPLIED | A | 0378 | Requested and approved in intruder sessions. | 2 | 7926.32 | 0 | 0 | 7926.32 |
| RC-60301 | CR-11100 | 2026-10-07 20:36 | dr2093 | WEB | 2026-10-07 20:42 | ad4471 | APPLIED | B | 5177 | Requested and approved in intruder sessions. | 2 | 3509.17 | 0 | 0 | 3509.17 |
| RC-60304 | CR-11778 | 2026-10-08 10:14 | dr2093 | WEB | 2026-10-08 10:41 | nf4406 | APPLIED | B | 5177 | Staff were tricked. The intruder sent dr2093 a forged ACH form from ad4471 on 10/08 at 09:36 ET; dr2093 (own laptop) entered it and nf4406 approved it. Same account as B. | 2 | 6654.76 | 0 | 0 | 6654.76 |
| RC-60307 | CR-14856 | 2026-10-08 12:18 | dr2093 | WEB | 2026-10-08 12:39 | ad4471 | APPLIED | B | 5177 | Requested and approved in intruder sessions. | 1 | 2061.95 | 0 | 0 | 2061.95 |
| RC-60308 | F-0118 | 2026-10-08 12:26 | dr2093 | WEB | 2026-10-08 12:39 | ad4471 | APPLIED | C | 0905 | Requested and approved in intruder sessions. This is a factoring company: every carrier it funds (71 carriers in these batches) pays into it. | 67 | 225926 | 0 | 0 | 225926 |
| RC-60309 | CR-12525 | 2026-10-08 12:33 | dr2093 | WEB | 2026-10-08 12:40 | ad4471 | APPLIED | A | 0378 | Requested and approved in intruder sessions. | 1 | 8878.11 | 0 | 0 | 8878.11 |
| RC-60314 | CR-15059 | 2026-10-08 22:49 | dr2093 | WEB | 2026-10-08 22:55 | ad4471 | APPLIED | D | 7379 | Requested and approved in intruder sessions. | 1 | 2961.4 | 1 | 2961.4 | 0 |
| RC-60315 | CR-11873 | 2026-10-09 08:24 | dr2093 | WEB | 2026-10-09 09:12 | cr3867 | REJECTED | D | 7379 | Requested in an intruder session. cr3867 rejected it on 10/09. No money moved. | 0 | 0 | 0 | 0 | 0 |
| RC-60316 | CR-12616 | 2026-10-09 08:31 | dr2093 | WEB | 2026-10-09 08:46 | ad4471 | APPLIED | B | 5177 | Requested and approved in intruder sessions. | 1 | 3273.86 | 0 | 0 | 3273.86 |
| RC-60328 | CR-16907 | 2026-10-12 03:10 | dr2093 | API | 2026-10-12 03:24 | ad4471 | APPLIED | E | 5956 | Requested with token pat\_7f31c9 after the 10/09 reset, approved in an intruder session. | 1 | 4227.81 | 0 | 0 | 4227.81 |
| RC-60338 | CR-18975 | 2026-10-13 21:12 | dr2093 | API | 2026-10-13 21:23 | ad4471 | APPLIED | E | 5956 | Requested with token pat\_7f31c9 after the 10/09 reset, approved in an intruder session. | 0 | 0 | 0 | 0 | 0 |
| RC-60343 | CR-16731 | 2026-10-14 21:20 | dr2093 | API |   |   | PENDING APPROVAL | D | 7379 | Requested with the token. Waiting for a second approval at the pull, so no money has moved. ad4471 could still approve it. | 0 | 0 | 0 | 0 | 0 |
| Total | 13 changes |   |   |   |   |   | 11 applied, 1 rejected, 1 pending |   |   |   | 81 | 277605 | 1 | 2961.4 | 274644 |
| Needs a call to the carrier: not counted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RC-60306 | CR-18653 | 2026-10-08 11:02 | dr2093 | WEB | 2026-10-08 12:41 | ad4471 | APPLIED | - | 5256 | dr2093 asked for this on their own laptop at HQ, but the intruder approved it. The account matches none of theirs. Probably genuine; nobody real gave the second approval. | 1 | 2036.02 | 0 | 0 | 2036.02 |
| Looked at and cleared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RC-60300 | CR-14323 | 2026-10-07 20:33 | dr2093 | WEB | 2026-10-08 09:06 | oc6640 | APPLIED | - | - | Entered by dr2093 from home (own laptop) in the middle of the intruder's 10/07 run. Approved by oc6640 at HQ. Account used once. |   |   |   |   |   |
| RC-60303 | CR-11337 | 2026-10-08 09:35 | dr2093 | WEB | 2026-10-08 11:50 | ad4471 | APPLIED | - | - | dr2093 and ad4471, both on their own laptops at HQ. |   |   |   |   |   |
| RC-60310 | CR-13887 | 2026-10-08 13:15 | sp9024 | WEB | 2026-10-08 14:54 | nf4406 | APPLIED | - | - | Last 4 is the same as account A (0378) but a different bank (routing 7945, not 7908), different staff, HQ. |   |   |   |   |   |
| RC-60324 | CR-18051 | 2026-10-09 14:49 | dr2093 | WEB | 2026-10-09 15:54 | ad4471 | APPLIED | - | - | dr2093 and ad4471 after the reset, both on their own laptops. |   |   |   |   |   |
| RC-60333 | CR-11100 | 2026-10-13 10:14 | oc6640 | WEB | 2026-10-13 10:25 | rg1178 | APPLIED | - | - | Payables putting CR-11100 back on its own account after the carrier called. |   |   |   |   |   |
| Intruder accounts (routing last 4 / account last 4): A 7908/0378, B 8319/5177, C 7792/0905, D 5370/7379, E 6922/5956. A, B, D and E each turn up on more than one change. No other new account in the history does. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every one of the 132 changes in the history was checked against the session that made it. Only the changes above came from an intruder session or pay an intruder account. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Payments**

| Payment list: every payment built to an intruder account |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: carrier\_ach\_oct2026.xlsx. INTRUDER lines are counted. VERIFY lines are not counted until the carrier confirms the account. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Bank change | Carrier ID | Paid to | Batch | Effective | Trace no. | Amount (\$) | Intruder account | Account last 4 | State of payment | Return code | Returned (\$) | Return file row | Source row |
| INTRUDER | RC-60298 | CR-12730 | CR-12730 | CP-20261009 | 2026-10-09 | 7103305 | 5144.04 | A | 0378 | SENT |   |   |   | 1425 |
| INTRUDER | RC-60299 | CR-13519 | CR-13519 | CP-20261009 | 2026-10-09 | 7103389 | 3627.65 | A | 0378 | SENT |   |   |   | 1471 |
| INTRUDER | RC-60301 | CR-11100 | CR-11100 | CP-20261009 | 2026-10-09 | 7103189 | 2274.5 | B | 5177 | SENT |   |   |   | 1364 |
| INTRUDER | RC-60298 | CR-12730 | CR-12730 | CP-20261013 | 2026-10-13 | 7104175 | 5191.75 | A | 0378 | SENT |   |   |   | 1867 |
| INTRUDER | RC-60304 | CR-11778 | CR-11778 | CP-20261013 | 2026-10-13 | 7104106 | 4319.05 | B | 5177 | SENT |   |   |   | 1830 |
| INTRUDER | RC-60307 | CR-14856 | CR-14856 | CP-20261013 | 2026-10-13 | 7104369 | 2061.95 | B | 5177 | SENT |   |   |   | 1961 |
| INTRUDER | RC-60308 | CR-10073 | F-0118 | CP-20261013 | 2026-10-13 | 7103958 | 2257.22 | C | 0905 | SENT |   |   |   | 1754 |
| INTRUDER | RC-60308 | CR-10079 | F-0118 | CP-20261013 | 2026-10-13 | 7103960 | 6522.13 | C | 0905 | SENT |   |   |   | 1755 |
| INTRUDER | RC-60308 | CR-10246 | F-0118 | CP-20261013 | 2026-10-13 | 7103970 | 4664.98 | C | 0905 | SENT |   |   |   | 1761 |
| INTRUDER | RC-60308 | CR-10452 | F-0118 | CP-20261013 | 2026-10-13 | 7103981 | 3750.76 | C | 0905 | SENT |   |   |   | 1768 |
| INTRUDER | RC-60308 | CR-11340 | F-0118 | CP-20261013 | 2026-10-13 | 7104075 | 2663.62 | C | 0905 | SENT |   |   |   | 1814 |
| INTRUDER | RC-60308 | CR-11371 | F-0118 | CP-20261013 | 2026-10-13 | 7104079 | 1720.38 | C | 0905 | SENT |   |   |   | 1816 |
| INTRUDER | RC-60308 | CR-11557 | F-0118 | CP-20261013 | 2026-10-13 | 7104094 | 3503.33 | C | 0905 | SENT |   |   |   | 1823 |
| INTRUDER | RC-60308 | CR-12534 | F-0118 | CP-20261013 | 2026-10-13 | 7104161 | 3590.39 | C | 0905 | SENT |   |   |   | 1859 |
| INTRUDER | RC-60308 | CR-12991 | F-0118 | CP-20261013 | 2026-10-13 | 7104192 | 3634.31 | C | 0905 | SENT |   |   |   | 1877 |
| INTRUDER | RC-60308 | CR-13080 | F-0118 | CP-20261013 | 2026-10-13 | 7104202 | 2133.12 | C | 0905 | SENT |   |   |   | 1883 |
| INTRUDER | RC-60308 | CR-13115 | F-0118 | CP-20261013 | 2026-10-13 | 7104208 | 2121.46 | C | 0905 | SENT |   |   |   | 1885 |
| INTRUDER | RC-60308 | CR-13663 | F-0118 | CP-20261013 | 2026-10-13 | 7104264 | 2812.06 | C | 0905 | SENT |   |   |   | 1910 |
| INTRUDER | RC-60308 | CR-13862 | F-0118 | CP-20261013 | 2026-10-13 | 7104284 | 2160.26 | C | 0905 | SENT |   |   |   | 1922 |
| INTRUDER | RC-60308 | CR-13938 | F-0118 | CP-20261013 | 2026-10-13 | 7104288 | 4625.84 | C | 0905 | SENT |   |   |   | 1924 |
| INTRUDER | RC-60308 | CR-14050 | F-0118 | CP-20261013 | 2026-10-13 | 7104297 | 2513.4 | C | 0905 | SENT |   |   |   | 1929 |
| INTRUDER | RC-60308 | CR-14233 | F-0118 | CP-20261013 | 2026-10-13 | 7104309 | 951.13 | C | 0905 | SENT |   |   |   | 1935 |
| INTRUDER | RC-60308 | CR-14242 | F-0118 | CP-20261013 | 2026-10-13 | 7104313 | 1985.35 | C | 0905 | SENT |   |   |   | 1937 |
| INTRUDER | RC-60308 | CR-14444 | F-0118 | CP-20261013 | 2026-10-13 | 7104317 | 3274.82 | C | 0905 | SENT |   |   |   | 1939 |
| INTRUDER | RC-60308 | CR-14504 | F-0118 | CP-20261013 | 2026-10-13 | 7104328 | 1644.07 | C | 0905 | SENT |   |   |   | 1943 |
| INTRUDER | RC-60308 | CR-15117 | F-0118 | CP-20261013 | 2026-10-13 | 7104419 | 2836.46 | C | 0905 | SENT |   |   |   | 1981 |
| INTRUDER | RC-60308 | CR-15375 | F-0118 | CP-20261013 | 2026-10-13 | 7104442 | 5405.34 | C | 0905 | SENT |   |   |   | 1991 |
| INTRUDER | RC-60308 | CR-15563 | F-0118 | CP-20261013 | 2026-10-13 | 7104473 | 1969.98 | C | 0905 | SENT |   |   |   | 2006 |
| INTRUDER | RC-60308 | CR-15688 | F-0118 | CP-20261013 | 2026-10-13 | 7104488 | 5053.44 | C | 0905 | SENT |   |   |   | 2013 |
| INTRUDER | RC-60308 | CR-16243 | F-0118 | CP-20261013 | 2026-10-13 | 7104521 | 1680.56 | C | 0905 | SENT |   |   |   | 2028 |
| INTRUDER | RC-60308 | CR-16423 | F-0118 | CP-20261013 | 2026-10-13 | 7104532 | 8233.88 | C | 0905 | SENT |   |   |   | 2033 |
| INTRUDER | RC-60308 | CR-17002 | F-0118 | CP-20261013 | 2026-10-13 | 7104585 | 4343.57 | C | 0905 | SENT |   |   |   | 2060 |
| INTRUDER | RC-60308 | CR-17050 | F-0118 | CP-20261013 | 2026-10-13 | 7104595 | 3827.82 | C | 0905 | SENT |   |   |   | 2064 |
| INTRUDER | RC-60308 | CR-17247 | F-0118 | CP-20261013 | 2026-10-13 | 7104612 | 3574.01 | C | 0905 | SENT |   |   |   | 2074 |
| INTRUDER | RC-60308 | CR-17441 | F-0118 | CP-20261013 | 2026-10-13 | 7104627 | 1604.36 | C | 0905 | SENT |   |   |   | 2081 |
| INTRUDER | RC-60308 | CR-17580 | F-0118 | CP-20261013 | 2026-10-13 | 7104638 | 5248.9 | C | 0905 | SENT |   |   |   | 2087 |
| INTRUDER | RC-60308 | CR-17782 | F-0118 | CP-20261013 | 2026-10-13 | 7104656 | 2021.14 | C | 0905 | SENT |   |   |   | 2098 |
| INTRUDER | RC-60308 | CR-18071 | F-0118 | CP-20261013 | 2026-10-13 | 7104690 | 2990.02 | C | 0905 | SENT |   |   |   | 2117 |
| INTRUDER | RC-60308 | CR-18160 | F-0118 | CP-20261013 | 2026-10-13 | 7104702 | 2985.74 | C | 0905 | SENT |   |   |   | 2123 |
| INTRUDER | RC-60308 | CR-18379 | F-0118 | CP-20261013 | 2026-10-13 | 7104736 | 4775.43 | C | 0905 | SENT |   |   |   | 2141 |
| INTRUDER | RC-60308 | CR-18588 | F-0118 | CP-20261013 | 2026-10-13 | 7104765 | 3779.31 | C | 0905 | SENT |   |   |   | 2155 |
| INTRUDER | RC-60308 | CR-19036 | F-0118 | CP-20261013 | 2026-10-13 | 7104820 | 7635.46 | C | 0905 | SENT |   |   |   | 2183 |
| INTRUDER | RC-60308 | CR-19123 | F-0118 | CP-20261013 | 2026-10-13 | 7104826 | 1940.41 | C | 0905 | SENT |   |   |   | 2187 |
| INTRUDER | RC-60309 | CR-12525 | CR-12525 | CP-20261013 | 2026-10-13 | 7104160 | 8878.11 | A | 0378 | SENT |   |   |   | 1858 |
| INTRUDER | RC-60314 | CR-15059 | CR-15059 | CP-20261013 | 2026-10-13 | 7104405 | 2961.4 | D | 7379 | RETURNED | R03 | 2961.4 | 13 | 1976 |
| INTRUDER | RC-60328 | CR-16907 | CR-16907 | CP-20261013 | 2026-10-13 | 7104575 | 4227.81 | E | 5956 | SENT |   |   |   | 2056 |
| INTRUDER | RC-60298 | CR-12730 | CR-12730 | CP-20261014 | 2026-10-14 | 7105072 | 1850.46 | A | 0378 | SENT |   |   |   | 2310 |
| INTRUDER | RC-60299 | CR-13519 | CR-13519 | CP-20261014 | 2026-10-14 | 7105151 | 4298.67 | A | 0378 | SENT |   |   |   | 2351 |
| INTRUDER | RC-60301 | CR-11100 | CR-11100 | CP-20261014 | 2026-10-14 | 7104913 | 1234.67 | B | 5177 | SENT |   |   |   | 2232 |
| INTRUDER | RC-60304 | CR-11778 | CR-11778 | CP-20261014 | 2026-10-14 | 7104977 | 2335.71 | B | 5177 | SENT |   |   |   | 2262 |
| INTRUDER | RC-60308 | CR-10073 | F-0118 | CP-20261014 | 2026-10-14 | 7104832 | 3522.65 | C | 0905 | SENT |   |   |   | 2189 |
| INTRUDER | RC-60308 | CR-10079 | F-0118 | CP-20261014 | 2026-10-14 | 7104833 | 3330.53 | C | 0905 | SENT |   |   |   | 2190 |
| INTRUDER | RC-60308 | CR-10246 | F-0118 | CP-20261014 | 2026-10-14 | 7104848 | 2044.8 | C | 0905 | SENT |   |   |   | 2197 |
| INTRUDER | RC-60308 | CR-10452 | F-0118 | CP-20261014 | 2026-10-14 | 7104867 | 5393.06 | C | 0905 | SENT |   |   |   | 2206 |
| INTRUDER | RC-60308 | CR-12876 | F-0118 | CP-20261014 | 2026-10-14 | 7105085 | 2687.57 | C | 0905 | SENT |   |   |   | 2316 |
| INTRUDER | RC-60308 | CR-13720 | F-0118 | CP-20261014 | 2026-10-14 | 7105171 | 2073.09 | C | 0905 | SENT |   |   |   | 2361 |
| INTRUDER | RC-60308 | CR-13938 | F-0118 | CP-20261014 | 2026-10-14 | 7105185 | 6315.33 | C | 0905 | SENT |   |   |   | 2367 |

… (63 more rows in the original file)

… (6 more sheets in the original file: Money\_by\_batch, Bank\_returns, Intruder\_signins, Intruder\_CarrierGate, Intruder\_mail, Method\_checks)
