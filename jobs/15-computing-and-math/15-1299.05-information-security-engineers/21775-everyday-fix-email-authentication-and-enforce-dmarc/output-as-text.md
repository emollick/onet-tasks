# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## change\_request\_DMARC\_2026-05-13.docx

[Open the file](output/change_request_DMARC_2026-05-13.docx) · Word document, 48 KB

[TABLE]

#### 1. Reason for the change

*What is wrong now and what this fixes. Plain language, CAB is not all technical.*

**What is wrong.** Criminals are sending email that looks like it comes from billing@corlearsresidential.com. Five shareholders have been sent a fake "new payment portal" message since April. Mail providers' reports for April 11 to May 10 show about 6,600 messages in our name from servers that are not ours. Our published policy (DMARC) tells other mail systems what to do with fakes. Since September 2024 it has said "do nothing".

**Why we cannot just switch it on.** In the same reports, a quarter of our own mail would fail too: 97,537 of 390,978 messages, including every Domara statement. There are two causes:

> 1\. Our list of approved senders (SPF) is too long. The standard allows 10 lookups and ours needs 15, so receivers give up and treat it as an error. The building staff schedules depend on this list alone, which is why they have gone to junk since January. The Long Island City mail relay was also never added to it.
>
> 2\. Domara, Fixwell and Keylight send mail that does not carry a valid signature (DKIM) in our name. Domara and Fixwell can be fixed now. Keylight cannot until July 14.

**What this fixes.** May 14 shortens the list to the four systems that need it and publishes the missing signatures. Once reports show our mail passing, May 28 and June 18 turn on the protection. It also covers made-up addresses under our name, such as billing.corlearsresidential.com, which one of the fake sources already uses.

**What this does not fix.** (a) Mail from look-alike names. One source already uses corlears-residents-notice.com behind the scenes, and no setting on our domain can block mail sent openly from that name. (b) Fakes of leasing.corlearsresidential.com, which stays on "do nothing" until Keylight is upgraded.

#### 2. Effect on each service

*One line for every service touched or at risk, including those that need no change.*

[TABLE]

#### 3. Exact changes

*Full values, old and new. CAB does not approve "see attached".*

[TABLE]

Names are relative to corlearsresidential.com; @ is the domain itself. TTL is in seconds. Every other record in the zone is unchanged. If the serial has moved on by May 28 or June 18 for another reason, use the next higher number.

**Lines to type on May 28** (leave \_dmarc.leasing alone):

2026052801 ; serial

\_dmarc 300 IN TXT "v=DMARC1; p=quarantine; sp=quarantine; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1"

**Lines to type on June 18** (leave \_dmarc.leasing alone):

2026061801 ; serial

\_dmarc 300 IN TXT "v=DMARC1; p=reject; sp=reject; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1"

#### 4. Implementation steps

[TABLE]

#### 5. Go / no-go checks

*For changes with more than one window: what must be true before each later window goes ahead, and who decides.*

[TABLE]

**If a check fails,** that window does not go ahead and the policy stays where it is. Quarantine would move to Thursday, June 4, after the June 1 statements have gone out under today's policy. June 18 can still hold in that case. If quarantine slips past June 4, reject moves too, to keep at least two weeks between them. D. Schultz is told of any new date.

#### 6. Back-out

*What would trigger it, the exact steps or values to restore, who does it, and how long until service is back.*

CAB is asked to approve these back-outs in advance, so they can be run at any hour and not only in a Thursday window.

[TABLE]

#### 7. Who needs to be told

| **Who**                                          | **What**                                                                                                                                                                                          | **When**                                                   |
|--------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| Domara (case 00718834), from T. Jordan           | Live: dmr1.\_domainkey, dmr2.\_domainkey and ledger-bounce. Please switch our account after today's arrears run and confirm on the case. Confirm that statements and arrears notices are covered. | Fri May 15, 9:00 AM. The 2-business-day clock starts here. |
| Fixwell (ticket FW-20931), from T. Jordan        | Live: fw2.\_domainkey. fw1 removed. Please confirm it checks out.                                                                                                                                 | Fri May 15, morning                                        |
| PorterShift, from T. Jordan                      | Live: ps2026.\_domainkey. Please confirm signing has started.                                                                                                                                     | Fri May 15, morning                                        |
| Keylight, from T. Jordan                         | No action now. Send the new DNS records as soon as they are ready, for a separate change request.                                                                                                 | Fri May 15; reminder Mon July 6                            |
| F. Stone (building staff, work orders)           | Schedules should stop going to junk once May 14 is done. That morning's schedule goes out before the fix; May 21 is the first weekly one to check.                                                | Wed May 13, after CAB                                      |
| A. Simmons (Resident Accounts)                   | Domara timeline, the test receipt, and the checks on June 1, June 15 and July 1.                                                                                                                  | Wed May 13, after CAB                                      |
| S. Lee (Leasing & Marketing)                     | Newsletter unaffected. Leasing mail unaffected but not protected from fakes until after July 14.                                                                                                  | Wed May 13, after CAB                                      |
| Block associations list owner and staff who post | Ask the owner to turn on "From" rewriting for our domain. Tell posters what happens if it is not done.                                                                                            | Fri May 15; outcome by Wed May 27                          |
| Help desk                                        | What changes on each date, and to pass any "our mail went to junk" or "bounced" report to M. Espinoza the same day.                                                                               | The morning of each window                                 |
| G. Myers (to update Scott) and D. Schultz        | Result of each window, and each go/no-go result.                                                                                                                                                  | Morning after each window; May 27 and June 17              |

#### 8. Approval

| **Role**                                             | **Name**      | **Decision** | **Date** |
|------------------------------------------------------|---------------|--------------|----------|
| CAB chair                                            | Diane Schultz |              |          |
| Requester; go/no-go decisions for May 28 and June 18 | Grace Myers   |              |          |

## corlearsresidential.com.zone

[Open the file](output/corlearsresidential.com.zone) · ZONE file, 5 KB

```
; Zone export  corlearsresidential.com  (primary: ns1)
; exported 05/11/2026 16:42 ET  ZG
; updated from that export for the Thu 05/14/2026 change window (10 PM ET)
$ORIGIN corlearsresidential.com.
$TTL 3600
@                         IN  SOA   ns1.corlearsresidential.com. hostmaster.corlearsresidential.com. (
                                  2026051401  ; serial
                                  7200        ; refresh
                                  900         ; retry
                                  1209600     ; expire
                                  3600 )      ; negative cache

; --- name servers
@                                 IN  NS    ns1.corlearsresidential.com.
                                  IN  NS    ns2.corlearsresidential.com.
                                  IN  NS    ns3.hudsonsecondary.net.
ns1                               IN  A     203.0.113.53
ns2                               IN  A     203.0.113.181

; --- web
@                                 IN  A     198.18.64.10   ; marketing site, hosted
www                               IN  CNAME @
portal                            IN  CNAME residents-prod.azurefd.net.   ; resident portal
pay                               IN  CNAME corlears.domara-mail.net.   ; Domara payment pages
@                                 IN  CAA   0 issue "digicert.com"
                                  IN  CAA   0 issue "letsencrypt.org"
                                  IN  CAA   0 iodef "mailto:security@corlearsresidential.com"

; --- remote access / infrastructure
vpn                               IN  A     203.0.113.10
vpn2                              IN  A     203.0.113.138   ; LIC
relay01                           IN  A     203.0.113.25   ; smtp relay, 3rd Ave
relay02                           IN  A     203.0.113.140   ; smtp relay, LIC - added 02/09/26 ZG
bms                               IN  A     203.0.113.61   ; boiler/BMS gateway
guestwifi                         IN  A     203.0.113.77

; --- mail (Microsoft 365)
@                                 IN  MX    0 corlearsresidential-com.mail.protection.outlook.com.
autodiscover                      IN  CNAME autodiscover.outlook.com.
selector1._domainkey              IN  CNAME selector1-corlearsresidential-com._domainkey.corlearsres.onmicrosoft.com.
selector2._domainkey              IN  CNAME selector2-corlearsresidential-com._domainkey.corlearsres.onmicrosoft.com.
enterpriseregistration            IN  CNAME enterpriseregistration.windows.net.
enterpriseenrollment              IN  CNAME enterpriseenrollment-s.manage.microsoft.com.

; --- SPF / DMARC
; SPF lists only systems that bounce to @corlearsresidential.com: both relays, Microsoft 365, PorterShift.
; It uses 3 DNS lookups (limit is 10). SendGrid, Mailchimp, Domara and Fixwell pass on DKIM and do not belong here.
@                                 IN  TXT   "v=spf1 ip4:203.0.113.25 ip4:203.0.113.140 include:spf.protection.outlook.com include:spf.portershift.io ~all"
_dmarc                      300   IN  TXT   "v=DMARC1; p=none; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1"   ; monitor only, 09/2024

; --- domain verification
@                                 IN  TXT   "MS=ms48120937"
@                                 IN  TXT   "google-site-verification=Zq0xV4kT1mB7yHc2nUe9RwLs5dJp8aGf3oXi6tKbMvE"

; --- SendGrid (resident portal notifications)
em7714                            IN  CNAME u28417705.wl118.sendgrid.net.
s1._domainkey                     IN  CNAME s1.domainkey.u28417705.wl118.sendgrid.net.
s2._domainkey                     IN  CNAME s2.domainkey.u28417705.wl118.sendgrid.net.

; --- Mailchimp (resident newsletter)
k2._domainkey                     IN  CNAME dkim2.mcsv.net.
k3._domainkey                     IN  CNAME dkim3.mcsv.net.

; --- Fixwell Desk (work orders)
fw2._domainkey                    IN  CNAME fw2.dkim.fixwelldesk.com.

; --- Domara Ledger (statements, notices, receipts) - case 00718834
dmr1._domainkey                   IN  CNAME dmr1.corlearsresidential-com.dkim.domara-mail.net.
dmr2._domainkey                   IN  CNAME dmr2.corlearsresidential-com.dkim.domara-mail.net.
ledger-bounce                     IN  CNAME rp.domara-mail.net.

; --- PorterShift (building staff schedules) - one 2048-bit key, split in two strings
ps2026._domainkey                 IN  TXT   ( "v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAj5nOogC05wjRS2s3v7LLo8W5/mrgwbBNYChCSvy4XoHyual4Lr4NsP9NUn0+JFsJRzwIl2DkbDWsNAnXuT05Ir4GambXhur0EZ4JsbSKfrtT+MEKHdK85ScJ601ovjD3MNj6lR42S5"
                                              "wCTqnslqd7Sj+I1cTb4fHTpEvmOgeFNZ0mg+mOIuxHuUvgVZI5lPv7PtRKUuvjSqUP6gWPwL2Os+L435gB/gGyw0wInEvkTWfaiKZyQU6xWYv0e4v4DVmBvrgpTv0FOGXNyFKGAP9zmlCUKPySaJY+5DvTqCnl+RGqtom519Th+vf5r1StW924zcqJxInd8+ChxkVWMbK4WwIDAQAB" )

; --- leasing subdomain (Keylight CRM)
leasing                           IN  MX    10 inbound.keylightcrm.com.
leasing                           IN  TXT   "v=spf1 include:spf.keylightcrm.com ~all"
; leasing keeps its own monitor-only policy until Keylight can sign as us (their release 8.4, 07/14/2026)
_dmarc.leasing                    IN  TXT   "v=DMARC1; p=none; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1"
apply.leasing                     IN  CNAME corlears.keylightcrm.com.
```
