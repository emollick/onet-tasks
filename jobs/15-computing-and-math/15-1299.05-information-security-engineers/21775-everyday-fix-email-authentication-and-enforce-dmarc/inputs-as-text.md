# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## change\_request\_template\_IT-CR-04.docx

[Open the file](inputs/change_request_template_IT-CR-04.docx) · Word document, 39 KB

| **CR number**                          | (change desk fills in)                             |
|----------------------------------------|----------------------------------------------------|
| **Title**                              |                                                    |
| **Change type**                        | Standard / Normal / Emergency                      |
| **Requested by**                       |                                                    |
| **Prepared by**                        |                                                    |
| **Implementer**                        |                                                    |
| **Systems affected**                   |                                                    |
| **Window(s) requested**                | Regular window is Thursday 10:00 PM to midnight ET |
| **Risk (low / medium / high) and why** |                                                    |
| **CAB date**                           |                                                    |

#### 1. Reason for the change

*What is wrong now and what this fixes. Plain language, CAB is not all technical.*

#### 2. Effect on each service

*One line for every service touched or at risk, including those that need no change.*

| **Service** | **Business owner** | **Today** | **What changes** | **After the change** |
|-------------|--------------------|-----------|------------------|----------------------|
|             |                    |           |                  |                      |
|             |                    |           |                  |                      |
|             |                    |           |                  |                      |

#### 3. Exact changes

*Full values, old and new. CAB does not approve "see attached".*

| **Window** | **Add / change / delete** | **Name** | **Type** | **TTL** | **Current value** | **New value** |
|------------|---------------------------|----------|----------|---------|-------------------|---------------|
|            |                           |          |          |         |                   |               |
|            |                           |          |          |         |                   |               |
|            |                           |          |          |         |                   |               |

#### 4. Implementation steps

| **Date and time** | **Step** | **Who** | **How we know it worked** |
|-------------------|----------|---------|---------------------------|
|                   |          |         |                           |
|                   |          |         |                           |
|                   |          |         |                           |

#### 5. Go / no-go checks

*For changes with more than one window: what must be true before each later window goes ahead, and who decides.*

| **Before window** | **Check** | **Pass mark** | **Who decides** |
|-------------------|-----------|---------------|-----------------|
|                   |           |               |                 |
|                   |           |               |                 |
|                   |           |               |                 |

#### 6. Back-out

*What would trigger it, the exact steps or values to restore, who does it, and how long until service is back.*

| **Window** | **Trigger** | **Back-out steps** | **Who** | **Time to recover** |
|------------|-------------|--------------------|---------|---------------------|
|            |             |                    |         |                     |
|            |             |                    |         |                     |
|            |             |                    |         |                     |

#### 7. Who needs to be told

| **Who** | **What** | **When** |
|---------|----------|----------|
|         |          |          |
|         |          |          |
|         |          |          |

#### 8. Approval

| **Role** | **Name** | **Decision** | **Date** |
|----------|----------|--------------|----------|
|          |          |              |          |
|          |          |              |          |

## corlearsresidential.com.zone

[Open the file](inputs/corlearsresidential.com.zone) · ZONE file, 4 KB

```
; Zone export  corlearsresidential.com  (primary: ns1)
; exported 05/11/2026 16:42 ET  ZG
$ORIGIN corlearsresidential.com.
$TTL 3600
@                         IN  SOA   ns1.corlearsresidential.com. hostmaster.corlearsresidential.com. (
                                  2026042301  ; serial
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
board                             IN  CNAME corlears.minutebookportal.com.   ; board portal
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
@                                 IN  TXT   "v=spf1 a mx ip4:203.0.113.25 include:spf.protection.outlook.com include:sendgrid.net include:servers.mcsv.net include:_spf.domara-mail.net include:_spf.minutebookportal.com include:spf.fixwelldesk.com include:spf.portershift.io ~all"
_dmarc                            IN  TXT   "v=DMARC1; p=none; rua=mailto:dmarc-rua@corlearsresidential.com; fo=1"   ; monitor only, 09/2024

; --- domain verification
@                                 IN  TXT   "MS=ms48120937"
@                                 IN  TXT   "google-site-verification=Zq0xV4kT1mB7yHc2nUe9RwLs5dJp8aGf3oXi6tKbMvE"
@                                 IN  TXT   "minutebook-verify=c41f7be0"   ; board portal

; --- SendGrid (resident portal notifications)
em7714                            IN  CNAME u28417705.wl118.sendgrid.net.
s1._domainkey                     IN  CNAME s1.domainkey.u28417705.wl118.sendgrid.net.
s2._domainkey                     IN  CNAME s2.domainkey.u28417705.wl118.sendgrid.net.

; --- Mailchimp (resident newsletter)
k2._domainkey                     IN  CNAME dkim2.mcsv.net.
k3._domainkey                     IN  CNAME dkim3.mcsv.net.

; --- Minutebook (board portal)
mb1._domainkey                    IN  CNAME mb1.dkim.minutebookportal.com.

; --- Fixwell Desk (work orders)
fw1._domainkey                    IN  CNAME fw1.dkim.fixwelldesk.com.

; --- leasing subdomain (Keylight CRM)
leasing                           IN  MX    10 inbound.keylightcrm.com.
leasing                           IN  TXT   "v=spf1 include:spf.keylightcrm.com ~all"
apply.leasing                     IN  CNAME corlears.keylightcrm.com.
```

## dmarc\_aggregate\_2026-04-11\_to\_2026-05-10.csv

[Open the file](inputs/dmarc_aggregate_2026-04-11_to_2026-05-10.csv) · CSV table, 1.2 MB

| org\_name | org\_email | report\_id | begin\_date | end\_date | domain | adkim | aspf | p | sp | pct | fo | source\_ip\_address | source\_country | source\_reverse\_dns | source\_base\_domain |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.7 | US | out7.fixwelldesk.com | fixwelldesk.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.214.35 | US | mx-relay.lawmailhost.com | lawmailhost.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.22.31 | US | out31.domara-mail.net | domara-mail.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.20 | US | mta0.portershift.io | portershift.io |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.21 | US | mta1.portershift.io | portershift.io |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 167.89.42.117 | US | o2.em7714.corlearsresidential.com | sendgrid.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.220.118 | US | mail-eastus2607.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.212.59 | US | mail-centralus692.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.11 | US | out11.domara-mail.net | domara-mail.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.12 | US | out12.domara-mail.net | domara-mail.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.131.40 | US | mx-out-40.keylightcrm.com | keylightcrm.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 2a01:111:f403:2009::71d | US | mail-centralus808.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.140 | US | relay02.corlearsresidential.com | corlearsresidential.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 104.47.55.168 | US | mail-eastus205.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.25 | US | relay01.corlearsresidential.com | corlearsresidential.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 149.72.184.61 | US | o1.em7714.corlearsresidential.com | sendgrid.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.244.102 | US | mail-eastus2523.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.93.74 | US | mail-dm6nam12845.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.28.8 | US | out8.domara-mail.net | domara-mail.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.201.9 | US | fwd2.alumni-forwarding.net | alumni-forwarding.net |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.6 | US | out6.fixwelldesk.com | fixwelldesk.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 104.47.66.41 | US | mail-dm6nam12292.outbound.protection.outlook.com | outlook.com |
| google.com | noreply-dmarc-support@google.com | 8228977446139481963 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.101.133 | US | mail-centralus337.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.220.118 | US | mail-eastus2607.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 149.72.184.61 | US | o1.em7714.corlearsresidential.com | sendgrid.net |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.214.35 | US | mx-relay.lawmailhost.com | lawmailhost.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.20 | US | mta0.portershift.io | portershift.io |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.101.133 | US | mail-centralus337.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 104.47.66.41 | US | mail-dm6nam12292.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.7 | US | out7.fixwelldesk.com | fixwelldesk.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 167.89.42.117 | US | o2.em7714.corlearsresidential.com | sendgrid.net |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.22.31 | US | out31.domara-mail.net | domara-mail.net |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.140 | US | relay02.corlearsresidential.com | corlearsresidential.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.25 | US | relay01.corlearsresidential.com | corlearsresidential.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.21 | US | mta1.portershift.io | portershift.io |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.28.8 | US | out8.domara-mail.net | domara-mail.net |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.236.91 | US | mail-dm6nam12398.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.131.40 | US | mx-out-40.keylightcrm.com | keylightcrm.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 2a01:111:f403:c112::5 | US | mail-eastus173.outbound.protection.outlook.com | outlook.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.12 | US | out12.domara-mail.net | domara-mail.net |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.6 | US | out6.fixwelldesk.com | fixwelldesk.com |
| Outlook.com | dmarcreport@microsoft.com | bae3865399aeb6d70e96fd28eee12f0c | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.11 | US | out11.domara-mail.net | domara-mail.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.7 | US | out7.fixwelldesk.com | fixwelldesk.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.11 | US | out11.domara-mail.net | domara-mail.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.20.12 | US | out12.domara-mail.net | domara-mail.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.20 | US | mta0.portershift.io | portershift.io |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.77.21 | US | mta1.portershift.io | portershift.io |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.19.40.6 | US | out6.fixwelldesk.com | fixwelldesk.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.244.102 | US | mail-eastus2523.outbound.protection.outlook.com | outlook.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.25 | US | relay01.corlearsresidential.com | corlearsresidential.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 149.72.184.61 | US | o1.em7714.corlearsresidential.com | sendgrid.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.28.8 | US | out8.domara-mail.net | domara-mail.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.93.74 | US | mail-dm6nam12845.outbound.protection.outlook.com | outlook.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.220.118 | US | mail-eastus2607.outbound.protection.outlook.com | outlook.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 167.89.42.117 | US | o2.em7714.corlearsresidential.com | sendgrid.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.22.31 | US | out31.domara-mail.net | domara-mail.net |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 40.107.101.133 | US | mail-centralus337.outbound.protection.outlook.com | outlook.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 203.0.113.140 | US | relay02.corlearsresidential.com | corlearsresidential.com |
| Enterprise Outlook | dmarcreport@microsoft.com | 83d6dec9f2583b539f3bb339ced35154 | 2026-04-11 00:00:00 | 2026-04-11 23:59:59 | corlearsresidential.com | r | r | none | none | 100 | 1 | 198.18.131.40 | US | mx-out-40.keylightcrm.com | keylightcrm.com |

… (3,757 more rows and more columns in the original file)

## dns\_lookups\_2026-05-11.txt

[Open the file](inputs/dns_lookups_2026-05-11.txt) · text, 5 KB

```
;; resolver 203.0.113.54, run from noc-jump01, Mon May 11 2026 17:05 ET  ZG
;; SPF chain for corlearsresidential.com + vendor mail hosts

$ dig corlearsresidential.com A +noall +answer
corlearsresidential.com.                   3600   IN  A      198.18.64.10

$ dig corlearsresidential.com MX +noall +answer
corlearsresidential.com.                   3600   IN  MX     0 corlearsresidential-com.mail.protection.outlook.com.

$ dig corlearsresidential.com TXT +noall +answer
corlearsresidential.com.                   3600   IN  TXT    "v=spf1 a mx ip4:203.0.113.25 include:spf.protection.outlook.com include:sendgrid.net include:servers.mcsv.net include:_spf.domara-mail.net include:_spf.minutebookportal.com include:spf.fixwelldesk.com include:spf.portershift.io ~all"
corlearsresidential.com.                   3600   IN  TXT    "MS=ms48120937"
corlearsresidential.com.                   3600   IN  TXT    "google-site-verification=Zq0xV4kT1mB7yHc2nUe9RwLs5dJp8aGf3oXi6tKbMvE"
corlearsresidential.com.                   3600   IN  TXT    "minutebook-verify=c41f7be0"

$ dig spf.protection.outlook.com TXT +noall +answer
spf.protection.outlook.com.                600    IN  TXT    "v=spf1 ip4:40.92.0.0/15 ip4:40.107.0.0/16 ip4:52.100.0.0/15 ip4:52.102.0.0/16 ip4:52.103.0.0/17 ip4:104.47.0.0/17 ip6:2a01:111:f400::/48 ip6:2a01:111:f403::/49 ip6:2a01:111:f403:8000::/51 ip6:2a01:111:f403:c000::/51 ip6:2a01:111:f403:f000::/52 -all"

$ dig sendgrid.net TXT +noall +answer
sendgrid.net.                              600    IN  TXT    "v=spf1 ip4:167.89.0.0/17 ip4:208.117.48.0/20 ip4:50.31.32.0/19 ip4:198.37.144.0/20 ip4:198.21.0.0/21 ip4:192.254.112.0/20 ip4:168.245.0.0/17 ip4:149.72.0.0/16 ip4:159.183.0.0/16 include:ab.sendgrid.net ~all"

$ dig ab.sendgrid.net TXT +noall +answer
ab.sendgrid.net.                           3600   IN  TXT    "v=spf1 ip4:223.165.113.0/24 ip4:223.165.115.0/24 ip4:223.165.118.0/23 ip4:223.165.120.0/23 ~all"

$ dig servers.mcsv.net TXT +noall +answer
servers.mcsv.net.                          3600   IN  TXT    "v=spf1 ip4:205.201.128.0/20 ip4:198.2.128.0/18 ip4:148.105.8.0/21 -all"

$ dig _spf.domara-mail.net TXT +noall +answer
_spf.domara-mail.net.                      3600   IN  TXT    "v=spf1 ip4:198.18.20.0/26 include:_spf-east.domara-mail.net include:_spf-west.domara-mail.net ~all"

$ dig _spf-east.domara-mail.net TXT +noall +answer
_spf-east.domara-mail.net.                 3600   IN  TXT    "v=spf1 ip4:198.18.22.0/24 ip4:198.18.23.0/25 ~all"

$ dig _spf-west.domara-mail.net TXT +noall +answer
_spf-west.domara-mail.net.                 3600   IN  TXT    "v=spf1 ip4:198.18.28.0/24 ~all"

$ dig _spf.minutebookportal.com TXT +noall +answer
_spf.minutebookportal.com.                 3600   IN  TXT    "v=spf1 include:_spf1.minutebookportal.com include:_spf2.minutebookportal.com ~all"

$ dig _spf1.minutebookportal.com TXT +noall +answer
_spf1.minutebookportal.com.                3600   IN  TXT    "v=spf1 ip4:198.19.96.0/24 ip4:198.19.97.0/24 ~all"

$ dig _spf2.minutebookportal.com TXT +noall +answer
_spf2.minutebookportal.com.                3600   IN  TXT    "v=spf1 ip4:198.19.112.64/26 ~all"

$ dig spf.portershift.io TXT +noall +answer
spf.portershift.io.                        3600   IN  TXT    "v=spf1 include:mta.portershift.io ~all"

$ dig mta.portershift.io TXT +noall +answer
mta.portershift.io.                        3600   IN  TXT    "v=spf1 ip4:198.18.77.0/25 ~all"

$ dig spf.fixwelldesk.com TXT +noall +answer
spf.fixwelldesk.com.                       3600   IN  TXT    "v=spf1 ip4:198.19.40.0/28 ~all"

$ dig leasing.corlearsresidential.com TXT +noall +answer
leasing.corlearsresidential.com.           3600   IN  TXT    "v=spf1 include:spf.keylightcrm.com ~all"

$ dig spf.keylightcrm.com TXT +noall +answer
spf.keylightcrm.com.                       3600   IN  TXT    "v=spf1 ip4:198.18.131.32/27 ~all"

;; vendor hosts

$ dig fw1.dkim.fixwelldesk.com TXT +noall +answer
(no answer - status: NXDOMAIN)

$ dig mb1.dkim.minutebookportal.com TXT +noall +answer
(no answer - status: NXDOMAIN)

$ dig corlears.minutebookportal.com A +noall +answer
(no answer - status: NXDOMAIN)

$ dig k2._domainkey.corlearsresidential.com CNAME +noall +answer
k2._domainkey.corlearsresidential.com.     3600   IN  CNAME  dkim2.mcsv.net.

$ dig k3._domainkey.corlearsresidential.com CNAME +noall +answer
k3._domainkey.corlearsresidential.com.     3600   IN  CNAME  dkim3.mcsv.net.

$ dig em7714.corlearsresidential.com CNAME +noall +answer
em7714.corlearsresidential.com.            3600   IN  CNAME  u28417705.wl118.sendgrid.net.

$ dig s1._domainkey.corlearsresidential.com CNAME +noall +answer
s1._domainkey.corlearsresidential.com.     3600   IN  CNAME  s1.domainkey.u28417705.wl118.sendgrid.net.
```

## email\_sender\_inventory.xlsx

[Open the file](inputs/email_sender_inventory.xlsx) · Excel workbook, 7 KB

**Sheet: Senders**

| Corlears Residential - systems that send email as us |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Owner: IT Vendor Management (T. Jordan). Last full review 05/08/2026. |   |   |   |   |   |   |   |   |   |   |
| # | System | Vendor / host | What it sends | From address | Business owner | Status | Approx. msgs / month | Send pattern | Setup notes | Last touched |
| 1 | Microsoft 365 | Microsoft | All staff mail | @corlearsresidential.com | IT (Z. Green) | Live | 160000 | Daily | DKIM on, selector1/selector2 | 03/2024 |
| 2 | SMTP relay01 | On-prem, 3rd Ave | Scan-to-email, boiler/BMS alarms, backup job notices | noreply@corlearsresidential.com | IT (Z. Green) | Live | 11000 | Daily | Postfix, no DKIM signing. 203.0.113.25 | 2021 |
| 3 | SMTP relay02 | On-prem, Long Island City | Same as relay01, load shared | noreply@corlearsresidential.com | IT (Z. Green) | Live | 10000 | Daily | Postfix, no DKIM signing. 203.0.113.140. Went live 02/09/2026 with the LIC move | 02/2026 |
| 4 | Resident portal notifications | SendGrid | Password resets, package alerts, amenity bookings, website contact form | alerts@corlearsresidential.com | Resident Accounts (A. Simmons) | Live | 110000 | Daily | Domain authentication done 2023, em7714 / s1 / s2 | 06/2023 |
| 5 | Domara Ledger | Domara Systems | Maintenance &amp; rent statements, arrears notices, payment receipts | billing@corlearsresidential.com | Resident Accounts (A. Simmons) | Live | 60000 | Receipts daily. Statements on the 1st, arrears notices on the 15th | SPF include added at go-live 2022. See vendor reply re: own-domain signing | 11/2022 |
| 6 | Resident newsletter | Mailchimp | "At Home with Corlears" newsletter, 2x month | news@corlearsresidential.com | Leasing &amp; Marketing (S. Lee) | Live | 52000 | Every other Thursday | k2 / k3 published. Include also in SPF | 01/2025 |
| 7 | PorterShift | PorterShift Inc. | Building staff schedules, shift swaps, call-outs (doormen, porters, supers) | scheduling@corlearsresidential.com | Building Staffing (F. Stone) | Live | 17000 | Weekly schedule Thurs AM, changes daily | SPF include only. Junk folder complaints since PorterShift go-live in Jan, see HD-41877, HD-42019, HD-42230 | 01/2026 |
| 8 | Fixwell Desk | Fixwell Software | Work order confirmations and updates to residents | service@corlearsresidential.com | Building Operations (F. Stone) | Live | 20000 | Daily | DKIM fw1, SPF include | 05/2024 |
| 9 | Keylight CRM | Keylight | Leasing inquiries, tour reminders, application status | agents@leasing.corlearsresidential.com | Leasing &amp; Marketing (S. Lee) | Live | 5000 | Daily | Uses leasing subdomain, not the main one. See vendor reply | 08/2024 |
| 10 | Minutebook | Minutebook Portal LLC | Board packets and meeting notices | boards@corlearsresidential.com | Board Services (T. Jordan) | RETIRED | 0 | - | Contract ended 01/31/2026, portal switched off 02/28. Boards now use SharePoint. DNS cleanup still to do (board host, mb1, SPF, verify TXT) | 03/2026 |
| 11 | Payroll &amp; W-2 notices | Tallis Payroll | Pay statements | no-reply@tallis-payroll.net | HR | Live | 4000 | Biweekly | Sends from its own domain, not ours | 2020 |
| 12 | E-signature | SignHarbor | Lease and alteration agreements | envelopes@signharborhq.com | Legal | Live | 2500 | Daily | Sends from its own domain, not ours | 2022 |

## vendor\_replies\_2026-05-08.eml

[Open the file](inputs/vendor_replies_2026-05-08.eml) · email, 4 KB

```
From: Tyrone Jordan <tjordan@corlearsresidential.com>
To: Grace Myers <gmyers@corlearsresidential.com>, Madison Espinoza <mespinoza@corlearsresidential.com>
Cc: Zachary Green <zgreen@corlearsresidential.com>
Date: Fri, 08 May 2026 16:21:07 -0400
Subject: vendor replies - sending email as corlearsresidential.com

Grace, Madison,

Heard back from all of them. Pasting what they sent so it's in one place. I told each of them to expect DNS changes from us this month. I'll pass anything on to them the morning after, just tell me what's live.

Microsoft, SendGrid and Mailchimp I didn't chase, nothing changed there. Minutebook is gone, no reply needed.

Tyrone


===== DOMARA (case 00718834) =====

Hi Tyrone,

Yes, Corlears can send with its own domain for both signing and bounces. We have provisioned it on our side. Please publish these three CNAMEs:

  dmr1._domainkey.corlearsresidential.com   ->  dmr1.corlearsresidential-com.dkim.domara-mail.net
  dmr2._domainkey.corlearsresidential.com   ->  dmr2.corlearsresidential-com.dkim.domara-mail.net
  ledger-bounce.corlearsresidential.com     ->  rp.domara-mail.net

Both dmr1 and dmr2 are needed, we alternate between them when we rotate keys. Reply on the case once they are published. We check the records and switch your account over within 2 business days. The switch covers every message type (statements, notices, receipts) at once. From then on mail is signed d=corlearsresidential.com and the return-path is ledger-bounce.corlearsresidential.com. Until we switch you, mail goes out exactly as it does today. We can switch you back the same day if you ask on the case.

Domara Client Support


===== PORTERSHIFT =====

Hey Tyrone! We always use your domain in the return-path, so you do need include:spf.portershift.io in your SPF. That hasn't changed.

New since April: we can DKIM-sign too. Add this TXT record and we pick it up by ourselves (we check every hour, signing starts as soon as we see it):

Name:  ps2026._domainkey.corlearsresidential.com
Type:  TXT
Value (one line, no breaks):
v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAj5nOogC05wjRS2s3v7LLo8W5/mrgwbBNYChCSvy4XoHyual4Lr4NsP9NUn0+JFsJRzwIl2DkbDWsNAnXuT05Ir4GambXhur0EZ4JsbSKfrtT+MEKHdK85ScJ601ovjD3MNj6lR42S5wCTqnslqd7Sj+I1cTb4fHTpEvmOgeFNZ0mg+mOIuxHuUvgVZI5lPv7PtRKUuvjSqUP6gWPwL2Os+L435gB/gGyw0wInEvkTWfaiKZyQU6xWYv0e4v4DVmBvrgpTv0FOGXNyFKGAP9zmlCUKPySaJY+5DvTqCnl+RGqtom519Th+vf5r1StW924zcqJxInd8+ChxkVWMbK4WwIDAQAB

It's a 2048-bit key so your DNS tool may need it split up.

PorterShift Support


===== FIXWELL DESK (ticket FW-20931) =====

Hello,

As announced in February, we moved all customers to new DKIM keys on March 2, 2026. The old fw1 key has been withdrawn. Your account is already signing with the new selector, but we can see the record is not published on your side. Please add:

  fw2._domainkey.corlearsresidential.com   CNAME   fw2.dkim.fixwelldesk.com

The fw1 record can be removed. Return-path for all customers is bounce.fixwelldesk.com and can't be customized.

Fixwell Support


===== KEYLIGHT CRM =====

Hi Tyrone, custom sending domains (DKIM + return-path) arrive in release 8.4. Your account is scheduled for Tuesday, July 14, 2026. I checked and we can't move you up. Until then all mail from agents@leasing.corlearsresidential.com is signed as keylightcrm.com with a bounces.keylightcrm.com return-path, and there is no setting to change that. We'll send you the new DNS records the week before the upgrade.

Keylight Customer Success
```
