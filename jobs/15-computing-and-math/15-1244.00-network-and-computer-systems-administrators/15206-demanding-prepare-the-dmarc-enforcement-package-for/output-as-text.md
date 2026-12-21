# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## dmarc\_change\_plan.docx

[Open the file](output/dmarc_change_plan.docx) · Word document, 42 KB

For the Change Advisory Board, Thursday 22 October 2026, and Bruce Gardner. Requested by Delia Begay.

#### 1. What we are asking for

Approve the steps in section 3. By 10 November **sugaritetc.com** and **highmesafuel.com** publish quarantine and **sugariterewards.com** publishes reject. That meets the insurer's condition, which accepts quarantine or reject, 20 days before the 30 November deadline and before the freeze starts on 13 November.

**We should not be at reject on all three domains by the 30th, and the broker should be told so this week.** The reasons are in section 2. Quarantine is enough to keep the \$2,500,000 funds transfer limit.

#### 2. Policy for each domain

| **Domain**              | **Sends mail** | **Policy on 30 November** | **First published** | **Covers**                                                                            |
|-------------------------|----------------|---------------------------|---------------------|---------------------------------------------------------------------------------------|
| **sugaritetc.com**      | Yes            | **Quarantine**            | Tue 10 Nov          | All subdomains. stores.sugaritetc.com has its own record and also goes to quarantine. |
| **highmesafuel.com**    | Yes            | **Quarantine**            | Thu 5 Nov           | All subdomains.                                                                       |
| **sugariterewards.com** | No             | **Reject**                | Tue 27 Oct          | All subdomains. It still receives mail for contact@, so its MX stays.                 |

Quarantine sends failing mail to spam, where it can be found. Reject turns it away and the recipient never sees it. Reject is wrong for the two sending domains this year because:

- **One signing fault would lose mail in bulk.** On 1 October Brightlane changed signing keys and our DNS record for the new key was wrong. About 38,000 messages a day have failed since. Today they are still delivered. Under reject every one would have been refused.

- **27 tank gauge sites cannot pass until SD-WAN reaches them,** January to March 2027. Under reject, our release detection contractor's mail server could refuse a leak alarm.

- **Benefits, payroll, hiring and High Mesa office mail will pass on address alone,** so a copy the recipient auto-forwards will fail. OpenLeaf cannot sign for us until the second half of 2027.

- **The freeze leaves three days to correct anything** after the last switch, then nothing until 4 January.

Decide on reject for sugaritetc.com in February, after the four LTE gauge sites have moved and a clean month of reports. Decide on highmesafuel.com after its last gauge site moves in March.

We are not asking for an extension for High Mesa. Ninety days ends on 28 February, before its last nine gauge sites move, and the name would stay open to fraud until then.

#### 3. Steps

"Mail admin" is whoever holds the Harborgate and Microsoft 365 consoles. Exact DNS records and serial numbers for each load are on the DNS loads tab of the sender workbook. The three finished zone files switch enforcement on, so they are loaded only on the dates marked with a star.

[TABLE]

No step on sugaritetc.com falls in a pay-week block.

**Delia decides at noon on the day whether each switch goes ahead.** The conditions are:

- **5 November, High Mesa:** Pinon confirms the 27 forwards. High Mesa office mail and LedgerLoop invoices pass. The new reports show no sender of ours that we missed.

- **10 November, sugaritetc.com:** the 2 November enrollment send and 6 November pay run passed. Brightlane, Deskline and HireTrail pass in the reports. All 91 gauge sites are on relay1. If any of these is not met, use the 12 November window instead.

Guestpulse is not a condition. If it has not changed, surveys go to spam.

**Last call is noon on Friday 13 November.** If either sending domain cannot stay at quarantine, Sophia Vargas sends Palo Duro an extension request for that domain before 17:00. They will not consider one after that. She has drafts ready by Thursday 12 November.

#### 4. How we put it back

| **Change**                                    | **Back-out**                                                                                                                                                          | **How long**                                                          | **Who notices first**                                |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|------------------------------------------------------|
| DMARC policy                                  | Set p=none under a higher serial. Release held mail from the Harborgate quarantine.                                                                                   | 15 minutes, then up to 1 hour for others to see it                    | Help desk; fuel desk for gauges                      |
| SPF and key records                           | Restore the earlier record under a higher serial. **Never reload an old file as it was:** the secondaries ignore a lower serial. Never put the Pueblo addresses back. | 15 minutes, then up to 1 hour. The 19 Oct repair takes up to 24 hours | Ebony Pena (offers), Latoya Ellis (benefits, hiring) |
| relay1 through Harborgate; Harborgate signing | Remove the relay setting so relay1 sends direct again. Switch signing off.                                                                                            | 15 minutes                                                            | Amanda Stewart (invoices), scanner users             |
| Gauge consoles                                | Push the old server setting from FuelView. If relay1 itself fails, restore it from the copy instead. After 10 Nov the old setting also needs a Harborgate exception.  | 20 sites a day, up to 5 days for all                                  | Fuel desk, by a missing 06:00 report                 |
| Deskline, LedgerLoop                          | Switch custom signing off in their consoles.                                                                                                                          | Within the hour                                                       | Help desk; Amanda Stewart                            |
| Stipendia                                     | Ask for the old From address. It would then fail under quarantine, so only before 10 Nov.                                                                             | Up to 5 business days, not Wed to Fri of a pay week                   | Latoya Ellis                                         |

Times are estimates. After 18:00 on 13 November a back-out needs a live outage, and going back to p=none would break the insurer's condition and the attestation.

#### 5. Mail that will still have trouble

| **Mail**                                                       | **30-day count**               | **What happens**                                                                              | **What we do**                                                                           |
|----------------------------------------------------------------|--------------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| Tank gauges at 4 LTE and 23 High Mesa sites                    | 913, of which 103 alarms       | Reaches our fuel desk by exception. The console's own copy to Pinon fails and may go to spam. | Pinon gets a forwarded copy that passes. Exceptions expire 1 Feb 2027. Renew Tue 19 Jan. |
| Our posts to the NMPCRA mailing list                           | 261                            | Other members may find them in spam.                                                          | Ask the list owner to send under the list's address.                                     |
| Forwarded pay, benefits and hiring notices, and High Mesa mail | Cannot be counted              | Goes to spam if the recipient auto-forwards it.                                               | Latoya tells staff to look in spam during enrollment, 2 to 20 Nov.                       |
| Other forwarded office mail and invoices                       | 4,810, of which 263 pass today | Most will pass once Harborgate signs. Four of the eight forwarders are unproven.              | Check the reports after 27 Oct.                                                          |
| Guest surveys (Guestpulse)                                     | 41,562                         | Spam from 10 Nov if the From is not changed.                                                  | Ebony Pena, by 30 Oct.                                                                   |

**relay1 has no standby.** The register shows relay2 as active, but it went with the Pueblo colo. From 3 November 91 gauge sites depend on relay1, so a missing 06:00 report must be chased the same morning.

#### 6. Insurer and attestation

- **This week:** Sophia Vargas tells the broker which policy each domain will have. She also asks Palo Duro to confirm by 6 November that the Harborgate exceptions are acceptable, because clause 4.2 says the policy applies to all messages. If they say no, we ask for an extension before the 13th. She also decides whether the fraud found on 19 October must be notified under the policy.

- **By 13 November:** mail admin confirms reports are arriving for all three domains. If none has come for sugariterewards.com, send a test message as that domain to Gmail to prompt one. Tuan checks the registrar account for domains not on our list.

- **1 to 4 December:** Tuan checks the published records again from outside, then Bruce signs. The dates in section 2 go on the form.

- **During the freeze:** mail admin checks the Harborgate quarantine every working day, since it holds mail for only 14 days and tells nobody. Check Brightlane on 2 January, after its next key change.

#### 7. After the freeze

- **Mon 11 Jan:** Formwell W-2 run. The records go in now because Formwell's 11 December cut-off falls inside the freeze.

- **Tue 19 Jan:** renew the Harborgate exceptions (CAB 14 January). That covers the last High Mesa move in March.

- **January to March:** Sean moves each gauge site to relay1 as SD-WAN reaches it, and the exceptions end. High Mesa needs Harborgate in its SPF record and Harborgate signing before its first site moves.

## highmesafuel.com.zone

[Open the file](output/highmesafuel.com.zone) · ZONE file, 1 KB

```
; highmesafuel.com - moved from registrar DNS 2026-03-30 (TA)
; 2026-10-20 TA  ll1, ll2 keys for LedgerLoop
; 2026-10-27 TA  two spf records merged into one, mail record TTLs to 3600
; 2026-11-05 TA  dmarc to quarantine. LOAD THIS FILE IN THE THU 5 NOV 20:00 WINDOW, NOT BEFORE.
$ORIGIN highmesafuel.com.
$TTL 86400
@               IN SOA  ns1.plainsdns.net. hostmaster.sugaritetc.com. (
                        2026110501 7200 1800 1209600 3600 )
                IN NS   ns1.plainsdns.net.
                IN NS   ns2.plainsdns.net.
                IN NS   ns3.plainsdns.net.
                IN MX   10 mail.cimarronhost.net.
                IN A    64.119.38.20
        3600    IN TXT  "v=spf1 ip4:162.39.110.14 include:spf.cimarronhost.net ~all"
        3600    IN TXT  "site-verify=b8Qe2LrV6nJ0yTkX4wSdM1zPf7uHcA3g"
_dmarc          3600 IN TXT  "v=DMARC1; p=quarantine; sp=quarantine; rua=mailto:dmarc-rua@sugaritetc.com"
ll1._domainkey  IN CNAME ll1.acct20418.dkim.ledgerloop-mail.com.
ll2._domainkey  IN CNAME ll2.acct20418.dkim.ledgerloop-mail.com.
www             IN CNAME highmesa.sugaritetc.com.
webmail         IN CNAME webmail.cimarronhost.net.
autodiscover    IN CNAME autodiscover.cimarronhost.net.
```

## sender\_inventory.xlsx

[Open the file](output/sender_inventory.xlsx) · Excel workbook, 35 KB

**Sheet: Senders**

| Everything that sends as our domains |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 September to 13 October 2026. "After" means the policy in force from 10 November 2026. Counts are messages, not addresses. Method and limits are on the Notes tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Group | Sender | From address | Who it is | Is it ours? | Sender register | Messages, outside (DMARC reports) | Messages, to us (Harborgate log) | Messages, total | Passes DMARC today? | Why | What we do about it | Who | When | Passes after the change? |
| 1 | Ours, sending | Office mail (staff, HQ, field) | @sugaritetc.com | Microsoft 365, sent out through Harborgate | Yes | SND-01 | 148210 | 0 | 148210 | Yes | SPF passes (Harborgate addresses). Our DKIM signature is broken on the way out because Harborgate adds the legal footer after Microsoft 365 signs. Any forwarded copy therefore fails. | Publish the hg1 key and switch on Harborgate signing, which signs after the footer. | Tuan Austin (DNS), mail admin (console) | 20 and 27 Oct | Yes |
| 2 | Ours, sending | Automatic replies and calendar responses | @sugaritetc.com | Microsoft 365, direct | Yes | SND-01 (note) | 9436 | 0 | 9436 | Yes | SPF and DKIM (selector1) both pass. No footer is added on this route. | Nothing. Keep the Microsoft include in SPF. | None | None | Yes |
| 3 | Ours, sending | relay1: ERP fleet invoices, statements and HQ scanners | ar@ and scanner@sugaritetc.com | Our Postfix server, Raton, 64.119.38.25 | Yes | SND-02 | 21584 | 1054 | 22638 | Yes | SPF passes. No DKIM, so a forwarded invoice fails. | Send relay1 out through Harborgate so its mail is signed. Keep its address in SPF as the way back. | Tuan Austin, mail admin | 27 Oct | Yes |
| 4 | Ours, sending | Brightlane: loyalty offers and points statements | rewards@sugaritetc.com | Brightlane Engage, account c7714 | Yes, vendor | SND-04 | 1141300 | 118 | 1141418 | No, since 1 Oct | Brightlane moved to its second key (bl2) on 1 Oct. Our bl2 record is missing its final dot and points nowhere, so DKIM fails. SPF passes only for Brightlane's own domain. 647,585 outside messages passed 14 to 30 Sep; 493,715 failed 1 to 13 Oct. | Repair the bl2 record. Remove the Brightlane include from SPF; it does nothing for us. | Tuan Austin; Ebony Pena checks | 19 Oct (key), 27 Oct (SPF) | Yes |
| 5 | Ours, sending | TillPoint: email receipts | receipts@stores.sugaritetc.com | TillPoint Commerce | Yes, vendor | SND-09 | 640480 | 58 | 640538 | Yes | DKIM passes as stores.sugaritetc.com (tp1). SPF is for TillPoint's own domain and does not count. | No sender change. The separate policy record for stores moves from none to quarantine. | Tuan Austin; Amanda Stewart checks | 10 Nov | Yes |
| 6 | Ours, sending | Guestpulse: guest surveys and daily digest | feedback@sugaritetc.com | Guestpulse Inc, paid on a Marketing card since July 2026 | Yes, vendor | Not listed | 41326 | 236 | 41562 | No | Set up without a register entry or DNS records. It signs and bounces as guestpulse-surveys.com, which does not match our domain. | Change the From to an address on Guestpulse's own domain, with replies to feedback@sugaritetc.com. We hold no Guestpulse signing records, so none are in the zone file. Add it to the sender register. | Ebony Pena | Fri 30 Oct | Only if the From is changed |
| 7 | Ours, sending | Stipendia: pay statement notices | payroll@sugaritetc.com | Stipendia Payroll | Yes, vendor | SND-06 | 13862 | 1264 | 15126 | No | Our SPF record needs 23 lookups and the limit is 10, so SPF errors before it reaches Stipendia. Stipendia does not sign. | Their Option B: send as payroll@payroll.sugaritetc.com, a new name with its own SPF and MX. "pay" cannot be used, it is already the portal CNAME. Option A (signing) takes 20 business days and would miss the freeze. Tell staff about the new address. | Latoya Ellis (form, staff notice), Tuan Austin (DNS), mail admin (accept the new name) | Form by Tue 20 Oct. Switch by Tue 3 Nov | Yes |
| 8 | Ours, sending | OpenLeaf: open enrollment notices | benefits@sugaritetc.com | OpenLeaf Benefits | Yes, vendor | SND-07 | 46 | 18 | 64 | No | Same SPF lookup error. OpenLeaf cannot sign for us until the second half of 2027. These were test sends on 6 and 7 Oct. | Keep OpenLeaf in the main SPF record and cut the record to 7 lookups before the first real send on Mon 2 Nov. Their From is locked until 21 Nov, so moving it is not possible. | Tuan Austin; Latoya Ellis asks for a test send | 27 Oct, test 29 Oct | Yes |
| 9 | Ours, sending | HireTrail: applicant and interview notices | jobs@sugaritetc.com | HireTrail, Growth plan | Yes, vendor | SND-08 | 8217 | 874 | 9091 | No | SPF passes for bounce.jobs.sugaritetc.com, but our policy demands an exact name match (aspf=s). Signing as us needs the Enterprise plan. | Change aspf to relaxed so a subdomain counts as a match. No plan upgrade needed. | Tuan Austin; Latoya Ellis checks | 27 Oct | Yes |
| 10 | Ours, sending | Deskline: help desk tickets | helpdesk@sugaritetc.com | Deskline | Yes, vendor | SND-05 | 312 | 2380 | 2692 | No | Signs and bounces as deskline-app.io, which does not match. | Add dl1 and dl2, then press Verify in the Deskline console. | Tuan Austin (DNS), Delia Begay (console) | 20 and 27 Oct | Yes |
| 11 | Ours, sending | Tank gauges, 91 Sugarite sites on SD-WAN | tankalarm-NNN@sugaritetc.com | Consoles at each store, straight to the recipient's mail server | Yes | Not listed (infrastructure register only) | 0 | 3078 | 3078 | No | Store addresses are not in SPF and the consoles cannot sign. | Push the relay1 inside address to the consoles from FuelView, about 20 sites a day with a test alarm each. See the Gauge sites tab. | Sean Nichols; Tuan Austin (relay1) | 28 Oct to 3 Nov | Yes |
| 12 | Ours, sending | Tank gauges, 4 LTE sites (28, 33, 75, 95) | tankalarm-NNN@sugaritetc.com | Consoles on WestCell LTE, changing addresses | Yes | Not listed (infrastructure register only) | 0 | 134 | 134 | No | Changing carrier addresses that cannot go in SPF, no signing, and no path to relay1. | Harborgate exception so the fuel desk still gets them. Forward each one from the tankalarm@ mailbox to Pinon. Move to relay1 when SD-WAN arrives in January. | Mail admin; Sean Nichols (Pinon) | 3 Nov | No |
| 13 | Ours, sending | Tank gauges, 23 High Mesa sites | tankalarm-2NN@highmesafuel.com | Consoles on DSL, changing addresses | Yes | Not listed (infrastructure register only) | 0 | 779 | 779 | No | Same as the LTE sites. In addition highmesafuel.com has two SPF records, which is an error by itself. | Same as the LTE sites. Move to relay1 when SD-WAN arrives in February and March 2027. | Mail admin; Sean Nichols (Pinon) | 3 Nov | No |
| 14 | Ours, sending | High Mesa office mail, 38 mailboxes | @highmesafuel.com | Cimarron Web Hosting, shared plan | Yes | SND-12 | 0 | 1036 | 1036 | No | Two SPF records on highmesafuel.com, so SPF is an error for everyone. | Merge into one SPF record. | Tuan Austin | 27 Oct | Yes |
| 15 | Ours, sending | High Mesa copier, Tucumcari | scan@highmesafuel.com | Our copier, 162.39.110.14 | Yes | Not listed (infrastructure register only) | 0 | 61 | 61 | No | Two SPF records, as above. | Same SPF merge. Its address stays in the record. | Tuan Austin | 27 Oct | Yes |
| 16 | Ours, sending | LedgerLoop: High Mesa fleet invoices | ar@highmesafuel.com | LedgerLoop, account 20418 | Yes, vendor | SND-13 | 0 | 207 | 207 | No | Signs and bounces as ledgerloop-mail.com, which does not match. | Add ll1 and ll2. Custom signing starts as soon as both resolve. Remove the LedgerLoop include from SPF; it does nothing for us. | Tuan Austin (DNS), Amanda Stewart (console check) | 20 Oct | Yes |
| 17 | Ours, not sending now | Formwell: W-2 and 1099 ready notices | w2@sugaritetc.com | Formwell Tax Documents | Yes, vendor | SND-10 | 0 | 0 | 0 | Not sending | January only, 8,912 messages last season. This season our domain must be verified first or we are left out of the January run. | Add fw1 and fw2 now. Formwell's cut-off is 11 Dec, which falls inside our freeze, so this has to be done before 13 Nov. | Tuan Austin (DNS), Amanda Stewart (verify) | 20 Oct, verified by 23 Oct | Yes |
| 18 | Ours, not sending now | relay2: standby for relay1 | ar@sugaritetc.com | Was in the Pueblo colo | No longer exists | SND-03 (wrongly shown Active) | 0 | 0 | 0 | Not sending | Equipment pulled 21 Feb 2025 and the addresses handed back. Other people use them now, see Boxwood below. | Take its addresses and the mail host out of DNS. Mark SND-03 retired. relay1 has no standby. | Tuan Austin, Delia Begay (register) | 19 Oct | Not applicable |
| 19 | Ours, not sending now | Mailburro: old newsletter | news@sugaritetc.com | Account closed June 2024 | No longer ours | SND-11 | 0 | 0 | 0 | Not sending | mb1 key record still points to a name that no longer exists. Whoever registered that name could sign as us. | Remove mb1. | Tuan Austin | 27 Oct | Not applicable |
| 20 | Relays our real mail | Mail forwarding services, 8 of them | @sugaritetc.com (unchanged by the forwarder) | Customers' and contacts' own forwarding. See the Forwarders tab. | No. Our mail, forwarded by the recipient | Not listed | 4810 | 0 | 4810 | Mostly no (263 of 4,810 pass) | The forwarder's address is not in our SPF, and our signature is either broken by the footer (3,906) or missing (641, the relay1 pattern). Only automatic replies survive (263). | Nothing to ask of them. Harborgate signing fixes most of it. | Mail admin | 27 Oct | Mostly |
| 21 | Relays our real mail | NMPCRA members mailing list | d.begay@, s.nichols@, s.vargas@ sugaritetc.com | New Mexico Petroleum &amp; Convenience Retailers Assn, 65.49.201.17 | No. Real posts by our staff | Not listed | 188 | 73 | 261 | No | The list edits each post, which breaks our signature, and resends it from its own domain. | Ask the list owner to show the list's own address in From. Harborgate exception so our own staff still see the posts. | Mail admin | Ask by 30 Oct, exception 3 Nov | No, unless the list changes its setting |
| 22 | Not ours, hostile | Invoice and bank-detail fraud from our old Pueblo addresses | ar@, ap@, a.stewart@ sugaritetc.com | Customers of Boxwood Cloud Hosting, six servers in 207.174.61.96/27 | No, fraud | Not listed | 2314 | 14 | 2328 | YES, it passes | We gave the address block up in Feb 2025 but left it in our SPF record, so this mail is approved as ours. Subjects include "Updated remittance details - ACH". 14 reached our staff. | Remove the block from SPF and block it at Harborgate today. Amanda checks any bank detail change. Tuan reports it to Boxwood. | Tuan Austin, mail admin, Amanda Stewart | Mon 19 Oct | No |
| 23 | Not ours, hostile | Look-alike domain sugarite-tc.com | @sugaritetc.com, sent by sugarite-tc.com | Kestrel Offshore Hosting. Not in our domain list | No, hostile | Not listed | 1452 | 0 | 1452 | No | Passes only for its own look-alike name. | Our policy stops the part that uses our name. Block sugarite-tc.com at Harborgate. Sophia decides on a takedown request. | Mail admin, Sophia Vargas | 27 Oct | No |
| 24 | Not ours, hostile | Scattered spoofing of sugaritetc.com | Staff and role names; also hr., invoices. and payments. subdomains that do not exist | Home broadband, mobile and telecom addresses worldwide | No, hostile | Not listed | 7643 | 384 | 8027 | No | No SPF match and no signature. | Nothing per sender. The quarantine policy handles it, subdomains included (912 messages used one). | None | 10 Nov | No |
| 25 | Not ours, hostile | Spoofing of sugariterewards.com | winner@sugariterewards.com | Home broadband and mobile addresses | No, hostile | Not listed | 0 | 43 | 43 | No policy to fail | The domain has no SPF and no DMARC record. | Publish "sends nothing" SPF and DMARC reject. MX stays, customers still write to contact@. | Tuan Austin | 27 Oct | No |
|   |   | Total |   |   |   |   | 2041180 | 11811 | 2052991 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: DNS loads**

| What to load in DNS, and when |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The three zone files are the finished state and switch enforcement on. Until their dates, load only the records below. Serials must always go up, back-outs included: on sugaritetc.com 2026120105 to 109 are spare and back-outs start at 2026120111. |   |   |   |   |   |   |   |   |
| Date | Zone | Serial for this load | Change type | Action | Name | Type | Now | After |
| Mon 19 Oct | sugaritetc.com | 2026120102 | Repair | Change | bl2.\_domainkey | CNAME | bl2.c7714.dkim.brightlane-send.net (no final dot) | bl2.c7714.dkim.brightlane-send.net. |
| Mon 19 Oct | sugaritetc.com | 2026120102 | Repair | Change | @ (SPF) | TXT, TTL 3600 | v=spf1 mx a:mail.sugaritetc.com a:smtp2.sugaritetc.com ip4:64.119.38.25 ip4:207.174.61.96/27 include:spf.protection.outlook.com include:\_spf.harborgatemail.net include:spf.brightlane-send.net include:\_spf.deskline-app.io include:spf.stipendia-mail.com include:spf.openleafbenefits.com … | v=spf1 ip4:64.119.38.25 include:spf.protection.outlook.com include:\_spf.harborgatemail.net include:spf.brightlane-send.net include:\_spf.deskline-app.io include:spf.stipendia-mail.com include:spf.openleafbenefits.com include:spf.hiretrail-mail.com \~all |
| Mon 19 Oct | sugaritetc.com | 2026120102 | Repair | Change | @ (MS= and site-verify) | TXT, TTL 3600 | TTL 86400 | Text unchanged. All TXT records at one name must share a TTL. |
| Mon 19 Oct | sugaritetc.com | 2026120102 | Repair | Remove | mail | A | 207.174.61.101 | (none) |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | hg1.\_domainkey | TXT, TTL 3600 |   | Copy the two-part record from the finished sugaritetc.com.zone |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | dl1.\_domainkey | CNAME |   | sugarite1.dkim.deskline-app.io. |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | dl2.\_domainkey | CNAME |   | sugarite2.dkim.deskline-app.io. |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | fw1.\_domainkey | CNAME |   | fw1.sugarite.dkim.formwell-docs.com. |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | fw2.\_domainkey | CNAME |   | fw2.sugarite.dkim.formwell-docs.com. |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | payroll | MX, TTL 3600 |   | 10 mx1.harborgatemail.net.  and  20 mx2.harborgatemail.net. |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | payroll | TXT, TTL 3600 |   | v=spf1 include:spf.stipendia-mail.com \~all |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | highmesafuel.com.\_report.\_dmarc | TXT, TTL 3600 |   | v=DMARC1 |
| Tue 20 Oct | sugaritetc.com | 2026120103 | Standard | Add | sugariterewards.com.\_report.\_dmarc | TXT, TTL 3600 |   | v=DMARC1 |
| Tue 20 Oct | highmesafuel.com | 2026102001 | Standard | Add | ll1.\_domainkey | CNAME |   | ll1.acct20418.dkim.ledgerloop-mail.com. |
| Tue 20 Oct | highmesafuel.com | 2026102001 | Standard | Add | ll2.\_domainkey | CNAME |   | ll2.acct20418.dkim.ledgerloop-mail.com. |
| Tue 27 Oct, 20:00 | sugaritetc.com | 2026120104 | Normal | Change | @ (SPF) | TXT, TTL 3600 | v=spf1 ip4:64.119.38.25 include:spf.protection.outlook.com include:\_spf.harborgatemail.net include:spf.brightlane-send.net include:\_spf.deskline-app.io include:spf.stipendia-mail.com include:spf.openleafbenefits.com include:spf.hiretrail-mail.com \~all | v=spf1 ip4:64.119.38.25 include:spf.protection.outlook.com include:\_spf.harborgatemail.net include:spf.openleafbenefits.com \~all |
| Tue 27 Oct, 20:00 | sugaritetc.com | 2026120104 | Normal | Change | \_dmarc | TXT, TTL 3600 | v=DMARC1; p=none; sp=none; adkim=s; aspf=s; pct=100; fo=1; rua=mailto:dmarc-rua@sugaritetc.com | v=DMARC1; p=none; sp=none; adkim=s; aspf=r; pct=100; fo=1; rua=mailto:dmarc-rua@sugaritetc.com |
| Tue 27 Oct, 20:00 | sugaritetc.com | 2026120104 | Normal | Change | \_dmarc.stores | TXT, TTL 3600 | TTL 86400 | Text unchanged |
| Tue 27 Oct, 20:00 | sugaritetc.com | 2026120104 | Normal | Remove | mb1.\_domainkey | CNAME | k1.mailburro-dkim.net. | (none) |
| Tue 27 Oct, 20:00 | highmesafuel.com | 2026102701 | Normal | Change | @ (SPF) | TXT, TTL 3600 | v=spf1 include:spf.cimarronhost.net \~all<br>and<br>v=spf1 a ip4:162.39.110.14 include:spf.ledgerloop-mail.com \~all | v=spf1 ip4:162.39.110.14 include:spf.cimarronhost.net \~all |
| Tue 27 Oct, 20:00 | highmesafuel.com | 2026102701 | Normal | Change | @ (site-verify) | TXT, TTL 3600 | TTL 86400 | Text unchanged |
| Tue 27 Oct, 20:00 | highmesafuel.com | 2026102701 | Normal | Change | \_dmarc | TXT, TTL 3600 | TTL 86400 | v=DMARC1; p=none; rua=mailto:dmarc-rua@sugaritetc.com  (text unchanged) |
| Tue 27 Oct, 20:00 | sugariterewards.com | 2026102701 | Normal | Add | @ (SPF) | TXT, TTL 3600 |   | v=spf1 -all |
| Tue 27 Oct, 20:00 | sugariterewards.com | 2026102701 | Normal | Add | \_dmarc | TXT, TTL 3600 |   | v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s; rua=mailto:dmarc-rua@sugaritetc.com<br>Load the finished file. |
| Thu 5 Nov, 20:00 | highmesafuel.com | 2026110501 | Normal | Change | \_dmarc | TXT, TTL 3600 | v=DMARC1; p=none; rua=mailto:dmarc-rua@sugaritetc.com | v=DMARC1; p=quarantine; sp=quarantine; rua=mailto:dmarc-rua@sugaritetc.com<br>Load the finished file. |
| Tue 10 Nov, 20:00 | sugaritetc.com | 2026120110 | Normal | Change | \_dmarc | TXT, TTL 3600 | v=DMARC1; p=none; sp=none; adkim=s; aspf=r; pct=100; fo=1; rua=mailto:dmarc-rua@sugaritetc.com | v=DMARC1; p=quarantine; sp=quarantine; adkim=s; aspf=r; pct=100; fo=1; rua=mailto:dmarc-rua@sugaritetc.com<br>Load the finished file. |
| Tue 10 Nov, 20:00 | sugaritetc.com | 2026120110 | Normal | Change | \_dmarc.stores | TXT, TTL 3600 | v=DMARC1; p=none; rua=mailto:dmarc-rua@sugaritetc.com | v=DMARC1; p=quarantine; sp=quarantine; rua=mailto:dmarc-rua@sugaritetc.com |

**Sheet: Gauge sites**

| Tank gauge consoles: what happens at each site |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 118 sites. 91 move to relay1 by FuelView push. 27 cannot reach relay1 and need the exception and the forward. The exception must match From, envelope sender, HELO name and the tankalarm@ recipient together. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Town | State | Brand | WAN | On SD-WAN | SD-WAN planned | Console From | HELO name | Messages, 30 days | of which alarms | What we do | When |
| 1 | Raton | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-001@sugaritetc.com | ATG-001 | 34 | 4 | SMTP server to relay1 inside address | Wed 28 Oct |
| 2 | Guymon | OK | Sugarite | Fiber/Cable | Yes |   | tankalarm-002@sugaritetc.com | ATG-002 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 3 | Brush | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-003@sugaritetc.com | ATG-003 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 4 | Fort Stockton | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-004@sugaritetc.com | ATG-004 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 5 | Clovis | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-005@sugaritetc.com | ATG-005 | 35 | 5 | SMTP server to relay1 inside address | Wed 28 Oct |
| 6 | Casper | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-006@sugaritetc.com | ATG-006 | 32 | 2 | SMTP server to relay1 inside address | Wed 28 Oct |
| 7 | Gallup | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-007@sugaritetc.com | ATG-007 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 8 | Cheyenne | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-008@sugaritetc.com | ATG-008 | 32 | 2 | SMTP server to relay1 inside address | Wed 28 Oct |
| 9 | Winslow | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-009@sugaritetc.com | ATG-009 | 37 | 7 | SMTP server to relay1 inside address | Wed 28 Oct |
| 10 | Oakley | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-010@sugaritetc.com | ATG-010 | 32 | 2 | SMTP server to relay1 inside address | Wed 28 Oct |
| 11 | Colby | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-011@sugaritetc.com | ATG-011 | 34 | 4 | SMTP server to relay1 inside address | Wed 28 Oct |
| 12 | Strasburg | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-012@sugaritetc.com | ATG-012 | 35 | 5 | SMTP server to relay1 inside address | Wed 28 Oct |
| 13 | Rock Springs | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-013@sugaritetc.com | ATG-013 | 34 | 4 | SMTP server to relay1 inside address | Wed 28 Oct |
| 14 | Truth or Consequences | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-014@sugaritetc.com | ATG-014 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 15 | Julesburg | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-015@sugaritetc.com | ATG-015 | 34 | 4 | SMTP server to relay1 inside address | Wed 28 Oct |
| 16 | El Reno | OK | Sugarite | Fiber/Cable | Yes |   | tankalarm-016@sugaritetc.com | ATG-016 | 32 | 2 | SMTP server to relay1 inside address | Wed 28 Oct |
| 17 | Douglas | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-017@sugaritetc.com | ATG-017 | 33 | 3 | SMTP server to relay1 inside address | Wed 28 Oct |
| 18 | Ozona | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-018@sugaritetc.com | ATG-018 | 34 | 4 | SMTP server to relay1 inside address | Wed 28 Oct |
| 19 | Pueblo West | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-019@sugaritetc.com | ATG-019 | 35 | 5 | SMTP server to relay1 inside address | Wed 28 Oct |
| 20 | Liberal | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-020@sugaritetc.com | ATG-020 | 35 | 5 | SMTP server to relay1 inside address | Wed 28 Oct |
| 21 | Odessa | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-021@sugaritetc.com | ATG-021 | 32 | 2 | SMTP server to relay1 inside address | Thu 29 Oct |
| 22 | Clayton | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-022@sugaritetc.com | ATG-022 | 32 | 2 | SMTP server to relay1 inside address | Thu 29 Oct |
| 23 | Las Vegas | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-023@sugaritetc.com | ATG-023 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 24 | Ash Fork | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-024@sugaritetc.com | ATG-024 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 25 | Edgewood | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-025@sugaritetc.com | ATG-025 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 26 | Salina | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-026@sugaritetc.com | ATG-026 | 37 | 7 | SMTP server to relay1 inside address | Thu 29 Oct |
| 27 | Shamrock | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-027@sugaritetc.com | ATG-027 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 28 | Wagon Mound | NM | Sugarite | LTE | No | Jan 2027 | tankalarm-028@sugaritetc.com | ATG-028 | 32 | 2 | No console change. Harborgate exception, and forward to Pinon from tankalarm@ | Tue 3 Nov |
| 29 | Burlington | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-029@sugaritetc.com | ATG-029 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 30 | Ogallala | NE | Sugarite | Fiber/Cable | Yes |   | tankalarm-030@sugaritetc.com | ATG-030 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 31 | Lamar | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-031@sugaritetc.com | ATG-031 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 32 | Holbrook | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-032@sugaritetc.com | ATG-032 | 34 | 4 | SMTP server to relay1 inside address | Thu 29 Oct |
| 33 | Cuba | NM | Sugarite | LTE | No | Jan 2027 | tankalarm-033@sugaritetc.com | ATG-033 | 35 | 5 | No console change. Harborgate exception, and forward to Pinon from tankalarm@ | Tue 3 Nov |
| 34 | Grants | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-034@sugaritetc.com | ATG-034 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 35 | Alamosa | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-035@sugaritetc.com | ATG-035 | 36 | 6 | SMTP server to relay1 inside address | Thu 29 Oct |
| 36 | Dodge City | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-036@sugaritetc.com | ATG-036 | 35 | 5 | SMTP server to relay1 inside address | Thu 29 Oct |
| 37 | Sweetwater | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-037@sugaritetc.com | ATG-037 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 38 | Hays | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-038@sugaritetc.com | ATG-038 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 39 | Fort Morgan | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-039@sugaritetc.com | ATG-039 | 35 | 5 | SMTP server to relay1 inside address | Thu 29 Oct |
| 40 | Benson | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-040@sugaritetc.com | ATG-040 | 30 | 0 | SMTP server to relay1 inside address | Thu 29 Oct |
| 41 | North Platte | NE | Sugarite | Fiber/Cable | Yes |   | tankalarm-041@sugaritetc.com | ATG-041 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 42 | Childress | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-042@sugaritetc.com | ATG-042 | 33 | 3 | SMTP server to relay1 inside address | Thu 29 Oct |
| 43 | Garden City | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-043@sugaritetc.com | ATG-043 | 32 | 2 | SMTP server to relay1 inside address | Fri 30 Oct |
| 44 | Wheatland | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-044@sugaritetc.com | ATG-044 | 32 | 2 | SMTP server to relay1 inside address | Fri 30 Oct |
| 45 | Kingman | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-045@sugaritetc.com | ATG-045 | 32 | 2 | SMTP server to relay1 inside address | Fri 30 Oct |
| 46 | Weatherford | OK | Sugarite | Fiber/Cable | Yes |   | tankalarm-046@sugaritetc.com | ATG-046 | 35 | 5 | SMTP server to relay1 inside address | Fri 30 Oct |
| 47 | Carlsbad | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-047@sugaritetc.com | ATG-047 | 33 | 3 | SMTP server to relay1 inside address | Fri 30 Oct |
| 48 | Trinidad | CO | Sugarite | Fiber/Cable | Yes |   | tankalarm-048@sugaritetc.com | ATG-048 | 33 | 3 | SMTP server to relay1 inside address | Fri 30 Oct |
| 49 | WaKeeney | KS | Sugarite | Fiber/Cable | Yes |   | tankalarm-049@sugaritetc.com | ATG-049 | 35 | 5 | SMTP server to relay1 inside address | Fri 30 Oct |
| 50 | Van Horn | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-050@sugaritetc.com | ATG-050 | 38 | 8 | SMTP server to relay1 inside address | Fri 30 Oct |
| 51 | Dalhart | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-051@sugaritetc.com | ATG-051 | 34 | 4 | SMTP server to relay1 inside address | Fri 30 Oct |
| 52 | Laramie | WY | Sugarite | Fiber/Cable | Yes |   | tankalarm-052@sugaritetc.com | ATG-052 | 37 | 7 | SMTP server to relay1 inside address | Fri 30 Oct |
| 53 | Dumas | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-053@sugaritetc.com | ATG-053 | 36 | 6 | SMTP server to relay1 inside address | Fri 30 Oct |
| 54 | Flagstaff | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-054@sugaritetc.com | ATG-054 | 35 | 5 | SMTP server to relay1 inside address | Fri 30 Oct |
| 55 | Willcox | AZ | Sugarite | Fiber/Cable | Yes |   | tankalarm-055@sugaritetc.com | ATG-055 | 37 | 7 | SMTP server to relay1 inside address | Fri 30 Oct |
| 56 | Bernalillo | NM | Sugarite | Fiber/Cable | Yes |   | tankalarm-056@sugaritetc.com | ATG-056 | 36 | 6 | SMTP server to relay1 inside address | Fri 30 Oct |
| 57 | Big Spring | TX | Sugarite | Fiber/Cable | Yes |   | tankalarm-057@sugaritetc.com | ATG-057 | 31 | 1 | SMTP server to relay1 inside address | Fri 30 Oct |

… (61 more rows in the original file)

**Sheet: Forwarders**

| Forwarding services that pass on our mail |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All counts come from the DMARC reports. They include customer and contact addresses that forward to Gmail, Yahoo and similar. |   |   |   |   |   |   |
| Service | Server names | Messages | Our signature intact (passes) | Our signature broken (office mail, footer) | No signature (relay1 pattern) | Does it leave signatures intact? |
| Colfax Telephone Cooperative | relay.colfaxcoop.net | 558 | 0 | 484 | 74 | Not proven. Check the reports after 27 Oct |
| Domainpark registrar mail forwarding | fwd.domainpark-mail.net, fwd3.domainpark-mail.net | 912 | 80 | 719 | 113 | Yes, shown by the passing copies |
| High Plains Internet | fwd1.highplainsisp.net, fwd2.highplainsisp.net | 830 | 111 | 630 | 89 | Yes, shown by the passing copies |
| Llano Estacado University alumni mail | mx-fwd.alumni.llanoestacado-u.org | 658 | 44 | 546 | 68 | Yes, shown by the passing copies |
| Mailhopper forwarding | srs.mailhopper.net, srs2.mailhopper.net | 519 | 0 | 396 | 123 | Not proven. Check the reports after 27 Oct |
| Prairie Hosting | smtp-fwd.prairiehost.net | 545 | 0 | 451 | 94 | Not proven. Check the reports after 27 Oct |
| Truckers United member mail | mailfwd.truckersunited-mail.org | 494 | 28 | 426 | 40 | Yes, shown by the passing copies |
| Wind River Freight Lines | mx2.windriverfreight-mail.com | 294 | 0 | 254 | 40 | Not proven. Check the reports after 27 Oct |
| Total |   | 4810 | 263 | 3906 | 641 |   |

**Sheet: Notes**

| Notes |   |
|---|---|
| Where the counts come from |   |
| DMARC reports | 360 reports from six mail providers (Google, Yahoo, Outlook.com, Microsoft 365, Comcast, PrairieLink), 2,041,180 messages. The zip held 363 files; three were exact repeats and were counted once. |
| Harborgate log | 11,811 messages sent to our own mailboxes with one of our domains in the From. Harborgate is not one of the six reporters, so the two counts do not overlap and can be added. |
| What is not counted | Providers that do not send reports, so outside totals are a minimum. Mail between our own Microsoft 365 mailboxes. |
| High Mesa | The mailbox holds no report for highmesafuel.com. Our zone lacks the record that lets other domains report to a sugaritetc.com address. So High Mesa counts are only mail sent to us. The records go in on 20 Oct, which gives two weeks of outside reports before the 5 Nov switch. |
| Tank gauges | Each console also sends to alarms@pinontank.com. We cannot see those copies in either source, so the real total is about double. |
| How pass or fail was worked out |   |
| Today | As recorded by the receiving servers. |
| After | SPF, DKIM and DMARC were worked through for every source address in the data against the three finished zone files and Friday's outside lookups. The same method run on today's files gives the results the logs show. |
| SPF lookups | Limit is 10. sugaritetc.com goes from 23 to 7. payroll.sugaritetc.com is 6 (Stipendia alone). highmesafuel.com is 1, sugariterewards.com is 0. |
| Why some senders pass today with a broken SPF record | Receivers read SPF left to right. relay1, the old Pueblo block, Microsoft 365 and Harborgate come before the tenth lookup. Stipendia and OpenLeaf come after it. |
| Mail admin | Whoever holds the Harborgate and Microsoft 365 consoles for this change. |
| Assumptions to confirm |   |
| relay1 inside address | The infrastructure register gives only the public address. Tuan gives Sean the 10.x address the consoles should use. |
| Harborgate signing | Harborgate signs after it adds the footer. Its guide implies this; the 27 Oct test proves it. |
| Harborgate block by source | Assumed to be available. The setup notes do not mention it. |
| Guestpulse | We have no setup notes for this vendor. Ebony confirms the From can be moved to their domain. |
| Pinon | We do not know how Pinon's mail server treats our policy, or whether their dispatch software reads the subject or From. Sean asks and tests. |
| Other domains | The domain list shows the three domains and stores.sugaritetc.com. Tuan checks the registrar account for any others before the attestation is signed. |

## sugariterewards.com.zone

[Open the file](output/sugariterewards.com.zone) · ZONE file, 1 KB

```
; sugariterewards.com
; 2026-10-27 TA  sends no mail: spf -all, dmarc reject. MX stays, customers still write to contact@.
$ORIGIN sugariterewards.com.
$TTL 86400
@               IN SOA  ns1.plainsdns.net. hostmaster.sugaritetc.com. (
                        2026102701 7200 1800 1209600 3600 )
                IN NS   ns1.plainsdns.net.
                IN NS   ns2.plainsdns.net.
                IN NS   ns3.plainsdns.net.
                IN MX   10 mx1.harborgatemail.net.
                IN MX   20 mx2.harborgatemail.net.
                IN A    64.119.38.20
        3600    IN TXT  "v=spf1 -all"
_dmarc          3600 IN TXT  "v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s; rua=mailto:dmarc-rua@sugaritetc.com"
www             IN CNAME rewards.sugaritetc.com.
```

## sugaritetc.com.zone

[Open the file](output/sugaritetc.com.zone) · ZONE file, 8 KB

```
; sugaritetc.com   primary: ns0 (hidden, Raton)   secondaries: Plains DNS, pull by AXFR on NOTIFY
; 2025-11-04 TA  Guest wifi portal, Formwell portal link
; 2026-03-30 TA  High Mesa redirect page
; 2026-06-17 TA  sdwan-hub2, remove old citrix names
; 2026-09-21 TA  openleaf added to spf for enrollment, wan-088 new address
; 2026-10-19 TA  bl2 key target fixed, old Pueblo colo addresses out of spf, mail host removed, apex TXT TTL 3600 (repair)
; 2026-10-20 TA  new names: hg1, dl1, dl2, fw1, fw2 keys; payroll; dmarc report permission for highmesafuel and sugariterewards
; 2026-10-27 TA  spf cut to 7 lookups, aspf relaxed, _dmarc TTLs to 3600, mb1 removed
; 2026-11-10 TA  dmarc to quarantine, stores included. LOAD THIS FILE IN THE TUE 10 NOV 20:00 WINDOW, NOT BEFORE.
; Serial runs ahead of the calendar (2026120101 was already live). Always count up from the last one used.
$ORIGIN sugaritetc.com.
$TTL 86400
@               IN SOA  ns1.plainsdns.net. hostmaster.sugaritetc.com. (
                        2026120110 ; serial
                        7200       ; refresh
                        1800       ; retry
                        1209600    ; expire
                        3600 )     ; negative ttl
                IN NS   ns1.plainsdns.net.
                IN NS   ns2.plainsdns.net.
                IN NS   ns3.plainsdns.net.
                IN MX   10 mx1.harborgatemail.net.
                IN MX   20 mx2.harborgatemail.net.
                IN A    64.119.38.20
        3600    IN TXT  "v=spf1 ip4:64.119.38.25 include:spf.protection.outlook.com include:_spf.harborgatemail.net include:spf.openleafbenefits.com ~all"
        3600    IN TXT  "MS=ms48201937"
        3600    IN TXT  "site-verify=Zk3v0pQ7xW1rT9cLb2uYhN5dE8sA4mGf"
                IN CAA  0 issue "letsencrypt.org"

; --- mail authentication
_dmarc          3600 IN TXT  "v=DMARC1; p=quarantine; sp=quarantine; adkim=s; aspf=r; pct=100; fo=1; rua=mailto:dmarc-rua@sugaritetc.com"
_dmarc.stores   3600 IN TXT  "v=DMARC1; p=quarantine; sp=quarantine; rua=mailto:dmarc-rua@sugaritetc.com"
selector1._domainkey  IN CNAME selector1-sugaritetc-com._domainkey.sugaritetc.onmicrosoft.com.
selector2._domainkey  IN CNAME selector2-sugaritetc-com._domainkey.sugaritetc.onmicrosoft.com.
bl1._domainkey  IN CNAME bl1.c7714.dkim.brightlane-send.net.
bl2._domainkey  IN CNAME bl2.c7714.dkim.brightlane-send.net.
hg1._domainkey  3600 IN TXT ( "v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEArVW7rK+cWEnDOPYx2ISPhVByOQZnYrq6I4hiXwTjh3YonwRnhUq2d2RzVKVukW9EH/xSAtAwk8PsA8P2VY8g/IPBe5byS+5q8wbhKu8s5Dsb+xAT8ko74FJ3tSxpCDWPpnQO32kRYcdMrb5h7sIox9D8AZv8SZQtF/ekTdGwqJhAx+bN4fZT36kuC+K1"
                        "2bjGvCSg4j8yqiiSeJZV6TV0cELtCXSgCl2sW7D6MkY1hNWhpSjQvmKBOb+HrrYhSU6Md/EWc7DnnbBz+Z+WNFkIUcgU6XsWo43O8xD86TYEktWJ+vCCvSTOdqkqCKPggKRPd55v9wCkKV7xi/fTtWnxNwIDAQAB" )
dl1._domainkey  IN CNAME sugarite1.dkim.deskline-app.io.
dl2._domainkey  IN CNAME sugarite2.dkim.deskline-app.io.
fw1._domainkey  IN CNAME fw1.sugarite.dkim.formwell-docs.com.
fw2._domainkey  IN CNAME fw2.sugarite.dkim.formwell-docs.com.
tp1._domainkey.stores IN TXT ( "v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAmQLJ7MCa0KF4jvjK3DF/rDsqst2plX3cRsJgw2mHr2SF/iP7sLWep5dovvMV3HrwYmcU7cn10/1nIpU1pXC5fESvoDXnsuqbA9K/VU6GFURRZq8hpWbj11puiVfuakSovv4FWG9/9VjxXUUi6N1HPJgieVBAWBX7Y4G4/Mj4"
                        "+Dy7PDpsvsOfagsYYlSEfUBv9B/PJZ0+iO3/LHHAMUH1d66F1S2IpCvlKqPZ/n5pN+j6u+bEeRW+RR17hdPxjyuNOB2ka92slUbhKJtiAYwaxCDy+VlY2MsxeApAyxEMYUPYIr1Xdhrsd7X3lR7GcFhtqEprLrVMwNxU2oKwEE/OHQIDAQAB" )
bounce.jobs     IN CNAME sugarite.bounce.hiretrail-mail.com.
; pay statement notices (Stipendia) send as payroll@payroll.sugaritetc.com; "pay" is the portal CNAME and cannot carry MX or TXT
payroll         3600 IN MX   10 mx1.harborgatemail.net.
payroll         3600 IN MX   20 mx2.harborgatemail.net.
payroll         3600 IN TXT  "v=spf1 include:spf.stipendia-mail.com ~all"
; permission for our other domains to send their DMARC reports to dmarc-rua@sugaritetc.com
highmesafuel.com._report._dmarc     3600 IN TXT  "v=DMARC1"
sugariterewards.com._report._dmarc  3600 IN TXT  "v=DMARC1"

; --- hosts and services
www             IN CNAME sugarite-web.cdn.mesastatic.net.
autodiscover    IN CNAME autodiscover.outlook.com.
relay1          IN A    64.119.38.25
vpn             IN A    64.119.38.18
vpn2            IN A    64.119.38.19
sdwan-hub1      IN A    64.119.38.21
sdwan-hub2      IN A    64.119.38.22
erp             IN A    64.119.38.23
help            IN CNAME sugarite.deskline-app.io.
jobs            IN CNAME sugarite.hiretrail-mail.com.
pay             IN CNAME sugarite.portal.stipendia-mail.com.
benefits        IN CNAME sugarite.enroll.openleafbenefits.com.
forms           IN CNAME sugarite.portal.formwell-docs.com.
rewards         IN CNAME c7714.pages.brightlane-send.net.
receipt.stores  IN CNAME sugarite.view.tillpoint-receipts.com.
wifi            IN A    64.119.38.24
highmesa        IN CNAME sugarite-web.cdn.mesastatic.net.
fleet           IN A    64.119.38.23
_sip._tls       IN SRV  100 1 443 sipdir.online.lync.com.

; --- store WAN addresses (static sites only)
wan-001         IN A    72.11.71.236
wan-002         IN A    216.31.53.253
wan-003         IN A    72.11.84.254
wan-004         IN A    72.11.82.135
wan-005         IN A    69.4.117.246
wan-006         IN A    216.31.59.146
wan-007         IN A    216.31.58.222
wan-008         IN A    69.4.119.141
wan-009         IN A    69.4.166.207
wan-010         IN A    216.31.50.57
wan-011         IN A    69.4.119.70
wan-012         IN A    69.4.118.51
wan-013         IN A    69.4.118.113
wan-014         IN A    72.11.64.200
wan-015         IN A    216.31.54.252
wan-016         IN A    72.11.69.173
wan-017         IN A    72.11.77.11
wan-018         IN A    72.11.91.201
wan-019         IN A    216.31.49.13
wan-020         IN A    69.4.114.94
wan-021         IN A    216.31.59.197
wan-022         IN A    216.31.62.178
wan-023         IN A    72.11.91.165
wan-024         IN A    216.31.55.197
wan-025         IN A    69.4.117.195
wan-026         IN A    72.11.90.248
wan-027         IN A    69.4.163.65
wan-029         IN A    216.31.55.233
wan-030         IN A    72.11.91.40
wan-031         IN A    72.11.70.201
wan-032         IN A    72.11.72.105
wan-034         IN A    69.4.163.238
wan-035         IN A    216.31.49.102
wan-036         IN A    72.11.71.148
wan-037         IN A    69.4.165.155
wan-038         IN A    72.11.70.165
wan-039         IN A    69.4.161.71
wan-040         IN A    72.11.81.221
wan-041         IN A    216.31.53.85
wan-042         IN A    216.31.49.195
wan-043         IN A    72.11.79.78
wan-044         IN A    72.11.74.76
wan-045         IN A    216.31.53.192
wan-046         IN A    69.4.163.109
wan-047         IN A    216.31.62.155
wan-048         IN A    72.11.68.100
wan-049         IN A    69.4.164.192
wan-050         IN A    69.4.114.254
wan-051         IN A    216.31.49.14
wan-052         IN A    216.31.58.63
wan-053         IN A    69.4.161.229
wan-054         IN A    69.4.163.228
wan-055         IN A    216.31.48.239
wan-056         IN A    216.31.48.132
wan-057         IN A    69.4.162.129
wan-058         IN A    216.31.62.48
wan-059         IN A    72.11.77.114
wan-060         IN A    216.31.52.74
wan-061         IN A    69.4.115.48
wan-062         IN A    72.11.82.140
wan-063         IN A    69.4.161.213
wan-064         IN A    72.11.84.40
wan-065         IN A    69.4.165.15
wan-066         IN A    72.11.82.138
wan-067         IN A    69.4.165.200
wan-068         IN A    69.4.113.11
wan-069         IN A    69.4.167.215
wan-070         IN A    216.31.63.141
wan-071         IN A    72.11.73.18
wan-072         IN A    216.31.56.129
wan-073         IN A    216.31.62.91
wan-074         IN A    72.11.67.122
wan-076         IN A    69.4.160.77
wan-077         IN A    69.4.114.204
wan-078         IN A    216.31.61.238
wan-079         IN A    216.31.48.254
wan-080         IN A    69.4.116.44
wan-081         IN A    72.11.90.185
wan-082         IN A    69.4.113.175
wan-083         IN A    69.4.112.169
wan-084         IN A    216.31.49.153
wan-085         IN A    216.31.50.26
wan-086         IN A    216.31.63.71
wan-087         IN A    216.31.52.70
wan-088         IN A    69.4.118.219
wan-089         IN A    69.4.164.194
wan-090         IN A    69.4.164.158
wan-091         IN A    216.31.57.58
wan-092         IN A    216.31.60.79
wan-093         IN A    69.4.118.11
wan-094         IN A    216.31.60.242
```
