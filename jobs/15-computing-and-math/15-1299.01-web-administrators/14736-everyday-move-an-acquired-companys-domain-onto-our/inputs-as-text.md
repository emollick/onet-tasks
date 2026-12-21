# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACQ-2026-02\_Integration\_Worksheet\_rev4.xlsx

[Open the file](inputs/ACQ-2026-02_Integration_Worksheet_rev4.xlsx) · Excel workbook, 14 KB

**Sheet: Services**

| Services and host names |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Project ACQ-2026-02, Maumee Bend Towel &amp; Linen Co., Toledo.  Revision 4, 8 May 2026.  Office of Acquisition Integration. |   |   |   |   |   |   |
| Covers every name in the zone as exported from Buckeye Web Host on 6 May, apart from the zone's own SOA, NS, CAA, SPF and DMARC records (IS-214). |   |   |   |   |   |   |
| Ref | Service | Names in DNS | Owner | Decision | Needed until | Remarks |
| S-01 | Public web site | @, www | Gerald Cooper | Move |   | Site closes. Both names answer from our web server and send visitors on as listed on the Web tab. |
| S-02 | Staff and company mail | @ (MX) | Anita Mendez | Move |   | Inbound mail comes to our gateways. Staff send as springwellslinen.com from cutover morning and will not send as the old domain. |
| S-03 | Job postings (HirePost) | careers | Gerald Cooper | Move |   | HirePost contract ended 30 April. The name is on the trucks, so keep it: every page under careers.maumeebendlinen.com goes to https://www.springwellslinen.com/careers/toledo. |
| S-04 | Customer order portal (LinenTrack) | orders | Leilani Smith | Keep as is | 30 Sep 2026 | Hosted by LinenTrack. They renew the certificate for this name themselves through Let's Encrypt, every 60 days. Order confirmations go out under LinenTrack's own domain. |
| S-05 | Customer statements (RouteTally) | rt1.\_domainkey, rt2.\_domainkey, em412 | Kelly Mensah | Keep as is | 30 Jun 2026 | Goes on e-mailing statements as billing@maumeebendlinen.com until the June cycle has closed. Needs the two DKIM names, the bounce name em412 and its SPF include. |
| S-06 | Plant VPN | plantvpn | Jorge Rojas | Keep as is | 31 Dec 2026 | Toledo firewall, fixed address. |
| S-07 | Wash chemical dosing controller | dosing | Jorge Rojas | Keep as is | 31 Dec 2026 | Polled by the chemical supplier over the fixed address. |
| S-08 | Google Search Console | @ (TXT, google-site-verification) | Gerald Cooper | Keep as is | 31 May 2027 | Needed for the change-of-address request. |
| S-09 | Phone system | phones | Jorge Rojas | Retire |   | Old PBX, removed in November. |
| S-10 | Old host's mail and control panel names | mail, webmail, cpanel, ftp, autodiscover, autoconfig, \_autodiscover.\_tcp, default.\_domainkey | Anita Mendez | Retire |   | Buckeye Web Host account closes 30 May. |
| S-11 | Quote form | quotes | Gerald Cooper | Retire |   | Form has not worked since 2023. |
| S-12 | Developer copy of the site | dev | Gerald Cooper | Retire |   |   |
| S-13 | Microsoft and Facebook verification | @ (TXT, MS= and facebook-domain-verification) | Gerald Cooper | Retire |   | Left over from trials. |

**Sheet: Mail**

| Mail addresses |   |   |   |   |   |
|---|---|---|---|---|---|
| Project ACQ-2026-02, Maumee Bend Towel &amp; Linen Co., Toledo.  Revision 4, 8 May 2026.  Office of Acquisition Integration. |   |   |   |   |   |
| Move = own mailbox with us.  Merge = goes into a mailbox shared with others.  Forward = owner is leaving.  Members = deliver to the members' new mailboxes.  Close = refused from cutover. |   |   |   |   |   |
| Aliases are not listed here. They are in the mail account export. |   |   |   |   |   |
| Old address | Type | Who or what | Action | New mailbox | Remarks |
| rgriffin@maumeebendlinen.com | Mailbox | Robert Griffin, President | Forward | jorge.rojas@springwellslinen.com | Mr. Griffin leaves at closing. All of his mail goes to Mr. Rojas. |
| jrojas@maumeebendlinen.com | Mailbox | Jorge Rojas, Plant Manager | Move | jorge.rojas@springwellslinen.com |   |
| kmensah@maumeebendlinen.com | Mailbox | Kelly Mensah, Office Manager | Move | kelly.mensah@springwellslinen.com |   |
| myang@maumeebendlinen.com | Mailbox | Marcus Yang, Route Supervisor | Move | marcus.yang@springwellslinen.com |   |
| lsmith@maumeebendlinen.com | Mailbox | Leilani Smith, Customer Service Lead | Move | leilani.smith@springwellslinen.com |   |
| info@maumeebendlinen.com | Mailbox | General Inquiries | Move | tol-office@springwellslinen.com |   |
| billing@maumeebendlinen.com | Mailbox | Billing | Move | tol-billing@springwellslinen.com | Customers reply to their statements at this address. |
| ar@maumeebendlinen.com | Mailbox | Accounts Receivable | Merge | tol-billing@springwellslinen.com |   |
| ap@maumeebendlinen.com | Mailbox | Accounts Payable | Merge | ap-invoices@springwellslinen.com | Payables move to Detroit. |
| orders@maumeebendlinen.com | Mailbox | Linen Orders | Move | tol-orders@springwellslinen.com |   |
| service@maumeebendlinen.com | Mailbox | Customer Service | Move | tol-service@springwellslinen.com |   |
| dispatch@maumeebendlinen.com | Mailbox | Dispatch | Move | tol-dispatch@springwellslinen.com | emergency@ goes to tol-dispatch and to Mr. Yang, both. afterhours@ goes to tol-dispatch only. |
| sales@maumeebendlinen.com | Mailbox | Sales | Move | tol-sales@springwellslinen.com |   |
| sales2@maumeebendlinen.com | Mailbox | Sales (second desk) | Merge | tol-sales@springwellslinen.com | Desk vacant since 2024; the address is still on printed cards. |
| payroll@maumeebendlinen.com | Mailbox | Payroll | Merge | payroll@springwellslinen.com | Detroit payroll. |
| hr@maumeebendlinen.com | Mailbox | Human Resources | Merge | hr@springwellslinen.com | jobs@ and careers@ go to recruiting@springwellslinen.com instead. |
| purchasing@maumeebendlinen.com | Mailbox | Purchasing | Merge | procurement@springwellslinen.com |   |
| receiving@maumeebendlinen.com | Mailbox | Receiving Dock | Move | tol-receiving@springwellslinen.com |   |
| shipping@maumeebendlinen.com | Mailbox | Shipping / Cart Room | Merge | tol-receiving@springwellslinen.com | One dock mailbox from now on. |
| maintenance@maumeebendlinen.com | Mailbox | Maintenance | Move | tol-maintenance@springwellslinen.com |   |
| washfloor@maumeebendlinen.com | Mailbox | Wash Floor Lead | Move | tol-production@springwellslinen.com |   |
| finishing@maumeebendlinen.com | Mailbox | Finishing Lead | Merge | tol-production@springwellslinen.com |   |
| mending@maumeebendlinen.com | Mailbox | Mending Room | Merge | tol-production@springwellslinen.com |   |
| soilroom@maumeebendlinen.com | Mailbox | Soil Room | Close |   | Never used. |
| inventory@maumeebendlinen.com | Mailbox | Inventory Control | Move | tol-inventory@springwellslinen.com |   |
| safety@maumeebendlinen.com | Mailbox | Safety | Merge | safety@springwellslinen.com, jorge.rojas@springwellslinen.com | Detroit safety office and Mr. Rojas, both. |
| nightshift@maumeebendlinen.com | Mailbox | Second Shift Lead | Merge | tol-production@springwellslinen.com |   |
| scanner@maumeebendlinen.com | Mailbox | Office Copiers | Close |   | Copiers will send as tol-scanner@springwellslinen.com from cutover morning. |
| voicemail@maumeebendlinen.com | Mailbox | Voicemail to Email | Close |   | Phone system replaced in November. |
| webmaster@maumeebendlinen.com | Mailbox | Web Site | Standard |   | Role addresses. Treat all three as IS-214 section 5.4 provides. |
| noreply@maumeebendlinen.com | Mailbox | No Reply | Close |   |   |
| training@maumeebendlinen.com | Mailbox | Training Room | Close |   |   |
| test@maumeebendlinen.com | Mailbox | test | Close |   |   |
| quickbooks@maumeebendlinen.com | Mailbox | QuickBooks | Close |   | Books moved to Detroit at year end. |
| route01@maumeebendlinen.com | Mailbox | Route 1 Driver | Move | tol-route601@springwellslinen.com |   |
| route02@maumeebendlinen.com | Mailbox | Route 2 Driver | Move | tol-route602@springwellslinen.com |   |
| route03@maumeebendlinen.com | Mailbox | Route 3 Driver | Move | tol-route603@springwellslinen.com |   |
| route04@maumeebendlinen.com | Mailbox | Route 4 Driver | Move | tol-route604@springwellslinen.com |   |
| route05@maumeebendlinen.com | Mailbox | Route 5 Driver | Move | tol-route605@springwellslinen.com |   |
| route06@maumeebendlinen.com | Mailbox | Route 6 Driver | Move | tol-route606@springwellslinen.com |   |
| route07@maumeebendlinen.com | Mailbox | Route 7 Driver | Move | tol-route607@springwellslinen.com |   |
| route08@maumeebendlinen.com | Mailbox | Route 8 Driver | Move | tol-route608@springwellslinen.com |   |
| route09@maumeebendlinen.com | Mailbox | Route 9 Driver | Move | tol-route609@springwellslinen.com |   |
| route10@maumeebendlinen.com | Mailbox | Route 10 Driver | Merge | tol-route609@springwellslinen.com | Combined with route 9 in April. |
| route11@maumeebendlinen.com | Mailbox | Route 11 Driver | Move | tol-route610@springwellslinen.com |   |
| route12@maumeebendlinen.com | Mailbox | Route 12 Driver | Move | tol-route611@springwellslinen.com |   |
| route14@maumeebendlinen.com | Mailbox | Route 14 Driver | Move | tol-route612@springwellslinen.com |   |
| route15@maumeebendlinen.com | Mailbox | Route 15 Driver | Move | tol-route613@springwellslinen.com |   |
| route16@maumeebendlinen.com | Mailbox | Route 16 Driver | Merge | tol-route612@springwellslinen.com | Stops folded into old route 14. |
| routespare@maumeebendlinen.com | Mailbox | Spare / Swing Driver | Merge | tol-dispatch@springwellslinen.com |   |
| drivers@maumeebendlinen.com | Group | All Drivers | Members |   |   |
| managers@maumeebendlinen.com | Group | Managers | Members |   |   |
| healthcare@maumeebendlinen.com | Group | Healthcare Accounts | Members |   |   |
| plantfloor@maumeebendlinen.com | Group | Plant Floor Leads | Members |   |   |
| oncall@maumeebendlinen.com | Group | On-Call | Members |   |   |

… (1 more rows in the original file)

**Sheet: Web**

| Web pages |   |   |   |   |
|---|---|---|---|---|
| Project ACQ-2026-02, Maumee Bend Towel &amp; Linen Co., Toledo.  Revision 4, 8 May 2026.  Office of Acquisition Integration. |   |   |   |   |
| Old addresses are on www.maumeebendlinen.com and maumeebendlinen.com. All destinations checked live on 7 May (G. Cooper).  GONE = answer 410, no redirect. |   |   |   |   |
| Where a page and the folder it sits in are both listed, the page's own line governs. |   |   |   |   |
| Old address | Applies to | Old page | Send visitor to | Remarks |
| / | This page | Home | https://www.springwellslinen.com/locations/toledo |   |
| /index.php | This page | Home | https://www.springwellslinen.com/locations/toledo |   |
| /index.html | This page | Home (old link) | https://www.springwellslinen.com/locations/toledo |   |
| /about.php | This page | About Us | https://www.springwellslinen.com/about |   |
| /about/history.html | This page | Our History | https://www.springwellslinen.com/about/history#toledo |   |
| /about/team.html | This page | Our Team | https://www.springwellslinen.com/about |   |
| /about/plant-tour.html | This page | Plant Tour | https://www.springwellslinen.com/locations/toledo/plant |   |
| /products.php?cat=1 | This page | Table Linen | https://www.springwellslinen.com/rental/table-linen | Long categories also appear with &amp;page=2, &amp;page=3. Same destination. |
| /products.php?cat=2 | This page | Napkins | https://www.springwellslinen.com/rental/table-linen/napkins |   |
| /products.php?cat=3 | This page | Aprons | https://www.springwellslinen.com/rental/aprons |   |
| /products.php?cat=4 | This page | Bar &amp; Kitchen Towels | https://www.springwellslinen.com/rental/kitchen-towels |   |
| /products.php?cat=5 | This page | Chef Wear | https://www.springwellslinen.com/rental/chef-wear |   |
| /products.php?cat=6 | This page | Bed Linen | https://www.springwellslinen.com/rental/hospitality/bed-linen |   |
| /products.php?cat=7 | This page | Bath Linen | https://www.springwellslinen.com/rental/hospitality/bath-linen |   |
| /products.php?cat=8 | This page | Patient Gowns | https://www.springwellslinen.com/rental/healthcare/patient-gowns |   |
| /products.php?cat=9 | This page | Scrubs | https://www.springwellslinen.com/rental/healthcare/scrubs | Long categories also appear with &amp;page=2, &amp;page=3. Same destination. |
| /products.php?cat=10 | This page | Floor Mats | https://www.springwellslinen.com/rental/floor-mats |   |
| /products.php?cat=11 | This page | Work Uniforms | https://www.springwellslinen.com/rental/uniforms | Long categories also appear with &amp;page=2, &amp;page=3. Same destination. |
| /products.php?cat=12 | This page | Restroom Supplies | https://www.springwellslinen.com/rental/restroom |   |
| /products.php | Page, any query string | Products (no category, or a category not listed above) | https://www.springwellslinen.com/rental |   |
| /item.php | Page, any query string | Item detail (?sku=) | https://www.springwellslinen.com/rental | About 340 items; no page-by-page match. |
| /services.php?id=restaurants | This page | Restaurants | https://www.springwellslinen.com/industries/restaurants |   |
| /services.php?id=hotels | This page | Hotels | https://www.springwellslinen.com/industries/hospitality |   |
| /services.php?id=clinics | This page | Clinics &amp; Surgery Centers | https://www.springwellslinen.com/industries/healthcare |   |
| /services.php?id=industrial | This page | Industrial | https://www.springwellslinen.com/industries/manufacturing |   |
| /services.php | Page, any query string | Services (all other) | https://www.springwellslinen.com/industries |   |
| /service-area.php | This page | Service Area | https://www.springwellslinen.com/locations/toledo#service-area |   |
| /contact.php | This page | Contact | https://www.springwellslinen.com/contact/toledo |   |
| /Contact.php | This page | Contact | https://www.springwellslinen.com/contact/toledo | The site footer used the capital C. |
| /careers.php | This page | Careers | https://www.springwellslinen.com/careers/toledo |   |
| /clean | This page | Truck panel short link | https://www.springwellslinen.com/contact/toledo?src=truck | Painted on the trucks. Works today with and without a closing slash; must continue to. |
| /linencare | This page | Short link on delivery slips | https://www.springwellslinen.com/resources/linen-care-guide.pdf |   |
| /pay.php | This page | Pay My Bill | https://orders.maumeebendlinen.com/pay | Order portal, not our site. |
| /account/ | Everything under it | Customer log-in | https://orders.maumeebendlinen.com/ | Order portal, front page. |
| /docs/Linen Care Guide.pdf | This page | PDF | https://www.springwellslinen.com/resources/linen-care-guide.pdf |   |
| /docs/Credit Application.pdf | This page | PDF | https://www.springwellslinen.com/forms/credit-application |   |
| /docs/Textile Loss Policy.pdf | This page | PDF | https://www.springwellslinen.com/resources/loss-and-damage |   |
| /docs/sds/ | Everything under it | Safety data sheets | https://www.springwellslinen.com/resources/safety-data-sheets | 61 PDFs. |
| /docs/W-9.pdf | This page | PDF | GONE | The old company's tax form must not stay in circulation. |
| /docs/Price List 2019.pdf | This page | PDF | GONE |   |
| /docs/Price List 2023.pdf | This page | PDF | GONE |   |
| /docs/ | Everything under it | All other documents | https://www.springwellslinen.com/resources |   |
| /news/2024/new-tunnel-washer.html | This page | News: new tunnel washer | https://www.springwellslinen.com/locations/toledo/plant |   |
| /news/2025/hospital-week.html | This page | News: Hospital Week | https://www.springwellslinen.com/industries/healthcare |   |
| /news/ | Everything under it | All other news | https://www.springwellslinen.com/news |   |
| /gallery/ | Everything under it | Photo gallery | https://www.springwellslinen.com/locations/toledo/plant |   |
| (anything else) |   |   | https://www.springwellslinen.com/locations/toledo | Including addresses that were already dead on the old site. |

## IS-214\_Hosting\_of\_Acquired\_Domains\_rev5.pdf

[Open the file](inputs/IS-214_Hosting_of_Acquired_Domains_rev5.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
IS-214 Rev. 5   Internal use
Page 1
IS-214  Hosting of Acquired Domains
Springwells Linen & Uniform Service, Information Services, Infrastructure Section, Detroit
Revision 5, effective 12 January 2026. Owner: Manager, Infrastructure Services.
1. Purpose
When Springwells acquires a company, that company's internet domain is brought onto our own name, mail and
web servers so that its old addresses go on working. This standard sets out how the files are written. The
integration worksheet for the project says which services, mail addresses and pages are kept and where each
goes.
2. Servers
Server
Role
Public address
Software
ns1.springwellslinen.com
Primary name server
203.0.113.10
BIND 9.18
ns2.springwellslinen.com
Secondary name server
198.51.100.10
BIND 9.18
mx1.springwellslinen.com
Mail gateway, preference 10
203.0.113.25
Postfix 3.6
mx2.springwellslinen.com
Mail gateway, preference 20
198.51.100.25
Postfix 3.6
web02.springwellslinen.com
Web server for acquired domains
203.0.113.40
nginx 1.24
3. Files for each domain
File
Goes to
Remarks
db.<domain>
ns1:/etc/bind/zones/
Complete zone file.
<domain>.conf
web02:/etc/nginx/conf.d/acquired/
Read inside the http block, so maps
may be placed at the top of the file.
Map variable names must be unique to
the domain.
virtual.d/<domain>
mx1, mx2:/etc/postfix/virtual.d/
One map per domain.
main.cf
mx1, mx2:/etc/postfix/
Current file with the domain added.
Nothing else in it is changed.
The loader (acqload) declares the zone on both name servers, builds the Postfix map, checks all four files and
reloads the services. No zone declaration or postmap output need be supplied. Acquired zones are not
DNSSEC-signed.
4. Zone file
4.1  SOA values, name servers and layout are as in the zones already hosted. The serial is the date of loading
followed by 01.
4.2  The apex has an A record for web02. www, and any other web name we answer for, is a CNAME to the
apex.
4.3  TTL is 300 for the first week on every A, CNAME and MX record that points to our own servers. It is 86400 on
NS records and 3600 on everything else.
4.4  SPF lists only those outside services that the worksheet shows as still sending mail as the domain, and ends
in -all. Our own gateways are not listed, because staff do not send as an acquired domain.
4.5  DMARC is p=reject where nothing sends as the domain, and p=quarantine while an outside service still
does. Reports go to dmarc@springwellslinen.com. (The authorising record for outside reports is already
in our own zone.)

--- page 2 of 2 ---
IS-214 Rev. 5   Internal use
Page 2
4.6  CAA allows digicert.com, our own issuer, and the issuer of any outside service that obtains its own certificate
for a name in the domain.
4.7  Records kept for an outside service are carried over with their present values. Each is marked in a comment
with its worksheet reference and the date it is needed until. Names marked Retire are left out.
5. Mail
5.1  The domain is added to virtual_alias_domains and its map to virtual_alias_maps. It is never listed in
mydestination or relay_domains.
5.2  Every address is written in full and in lower case. Where mail goes to more than one mailbox, the mailboxes
are separated by commas. All mailboxes are in springwellslinen.com. There is no catch-all entry.
5.3  An alias on the old system follows its mailbox or group, unless the worksheet says otherwise. A group
marked Members is written out as the members' new mailboxes, each once. Members whose address is
closed drop out.
5.4  Every acquired domain has these role addresses, whatever the old system had: postmaster, abuse and
hostmaster to hostmaster@springwellslinen.com, and webmaster to
webmaster@springwellslinen.com.
5.5  Closed addresses and their aliases are left out of the map. The gateway then refuses them with 550 5.1.1.
6. Web
6.1  Both the bare domain and www answer on port 80 and port 443.
6.2  Redirects are permanent (301) and take a single hop: whatever combination of host name and http or https
the visitor used, the first answer gives the final destination.
6.3  The query string of the old address is not carried over to the new one.
6.4  The certificate is /etc/nginx/tls/<domain>.fullchain.pem and its key
/etc/nginx/tls/<domain>.key. Infrastructure obtains and installs them before loading.
Strict-Transport-Security is not sent for acquired domains.
6.5  Logs are /var/log/nginx/acquired/<domain>.access.log and <domain>.error.log.
7. Revisions
Rev.
Date
Change
5
12 Jan 2026
CAA for outside services (4.6). Comments on kept records (4.7).
4
8 Sep 2025
web02 moved from Apache to nginx.
3
3 Mar 2025
DMARC reports to our own address.
```

## db.lapeertowel.com

[Open the file](inputs/db.lapeertowel.com) · COM file, 1 KB

```
;
; lapeertowel.com              Lapeer Towel Supply, project ACQ-2025-03
; Acquired domain, hosted per IS-214.  Primary: ns1.springwellslinen.com
;
$ORIGIN lapeertowel.com.
$TTL 3600
@               IN SOA  ns1.springwellslinen.com. hostmaster.springwellslinen.com. (
                        2025112401      ; serial
                        7200            ; refresh
                        1800            ; retry
                        1209600         ; expire
                        900 )           ; negative cache
; --- name servers
@       86400   IN NS   ns1.springwellslinen.com.
@       86400   IN NS   ns2.springwellslinen.com.
; --- web                                       first-week TTL 300 raised 24 Nov 2025
@               IN A    203.0.113.40
www             IN CNAME lapeertowel.com.
; --- mail
@               IN MX   10 mx1.springwellslinen.com.
@               IN MX   20 mx2.springwellslinen.com.
@               IN TXT  "v=spf1 -all"
_dmarc          IN TXT  "v=DMARC1; p=reject; rua=mailto:dmarc@springwellslinen.com"
; --- certificate authority
@               IN CAA  0 issue "digicert.com"
; --- outside services kept: none
```

## lapeertowel.com.conf

[Open the file](inputs/lapeertowel.com.conf) · CONF file, 1 KB

```
# /etc/nginx/conf.d/acquired/lapeertowel.com.conf
# Lapeer Towel Supply, project ACQ-2025-03.  Hosted per IS-214.  web02
# Read inside the http { } block of nginx.conf; TLS protocol and cipher
# settings, and the default server, are set there.

server {
    listen 80;
    listen 443 ssl http2;
    server_name lapeertowel.com www.lapeertowel.com;

    ssl_certificate     /etc/nginx/tls/lapeertowel.com.fullchain.pem;
    ssl_certificate_key /etc/nginx/tls/lapeertowel.com.key;

    access_log /var/log/nginx/acquired/lapeertowel.com.access.log combined;
    error_log  /var/log/nginx/acquired/lapeertowel.com.error.log warn;

    # old pages
    location = /              { return 301 https://www.springwellslinen.com/locations/flint; }
    location = /services.html { return 301 https://www.springwellslinen.com/rental; }
    location = /towels.html   { return 301 https://www.springwellslinen.com/rental/kitchen-towels; }
    location = /contact.html  { return 301 https://www.springwellslinen.com/contact/flint; }

    # withdrawn
    location = /prices.html   { return 410; }

    # everything else
    location /                { return 301 https://www.springwellslinen.com/locations/flint; }
}
```

## main.cf

[Open the file](inputs/main.cf) · CF file, 2 KB

```
# /etc/postfix/main.cf                    mx1 and mx2 (same file on both)
# Springwells Linen & Uniform Service, inbound and outbound mail gateways
# Last change: 2025-11-15  lapeertowel.com added (ACQ-2025-03)

compatibility_level = 3.6
queue_directory = /var/spool/postfix
command_directory = /usr/sbin
daemon_directory = /usr/lib/postfix/sbin
data_directory = /var/lib/postfix
mail_owner = postfix
setgid_group = postdrop

# --- identity
# myhostname is set per machine in master.cf
mydomain = springwellslinen.com
myorigin = $mydomain
mydestination = localhost.$mydomain, localhost
inet_interfaces = all
inet_protocols = ipv4
smtpd_banner = $myhostname ESMTP
biff = no
append_dot_mydomain = no

# --- who may relay
mynetworks = 127.0.0.0/8, 10.20.0.0/16
# our own domain is passed inward to the mailbox servers
relay_domains = springwellslinen.com
relay_recipient_maps = hash:/etc/postfix/relay_recipients
transport_maps = hash:/etc/postfix/transport
alias_maps = hash:/etc/aliases
alias_database = hash:/etc/aliases
local_recipient_maps = $alias_maps

# --- acquired domains (IS-214).  One map file for each domain.
virtual_alias_domains =
    bluewatercoverall.com,
    lapeertowel.com
virtual_alias_maps =
    hash:/etc/postfix/virtual.d/bluewatercoverall.com,
    hash:/etc/postfix/virtual.d/lapeertowel.com

# --- TLS
smtpd_tls_cert_file = /etc/postfix/tls/mx.springwellslinen.com.fullchain.pem
smtpd_tls_key_file = /etc/postfix/tls/mx.springwellslinen.com.key
smtpd_tls_security_level = may
smtp_tls_security_level = may
smtp_tls_CAfile = /etc/ssl/certs/ca-certificates.crt
smtpd_tls_session_cache_database = btree:${data_directory}/smtpd_scache
smtp_tls_session_cache_database = btree:${data_directory}/smtp_scache

# --- acceptance
smtpd_helo_required = yes
disable_vrfy_command = yes
smtpd_relay_restrictions =
    permit_mynetworks,
    reject_unauth_destination
smtpd_recipient_restrictions =
    permit_mynetworks,
    reject_non_fqdn_recipient,
    reject_unknown_sender_domain,
    reject_unlisted_recipient
unknown_virtual_alias_reject_code = 550
unknown_relay_recipient_reject_code = 550

# --- filtering
milter_default_action = accept
smtpd_milters = inet:127.0.0.1:8891, inet:127.0.0.1:11332
non_smtpd_milters = $smtpd_milters

# --- limits
message_size_limit = 36700160
mailbox_size_limit = 0
maximal_queue_lifetime = 4d
bounce_queue_lifetime = 1d
recipient_delimiter =
```

## maumeebendlinen.com\_dns\_export.csv

[Open the file](inputs/maumeebendlinen.com_dns_export.csv) · CSV table, 2 KB

| Host | Type | TTL | Priority | Value |
|---|---|---|---|---|
| @ | SOA | 86400 |   | ns1.buckeyewebhost.net. support.buckeyewebhost.net. 2026021904 10800 3600 604800 3600 |
| @ | NS | 86400 |   | ns1.buckeyewebhost.net |
| @ | NS | 86400 |   | ns2.buckeyewebhost.net |
| @ | A | 14400 |   | 192.0.2.144 |
| @ | MX | 14400 | 0 | mail.maumeebendlinen.com |
| @ | TXT | 14400 |   | v=spf1 a mx ip4:192.0.2.77 include:\_spf.buckeyewebhost.net include:\_spf.routetally.net \~all |
| @ | TXT | 14400 |   | google-site-verification=q7Xw2LrT9bKfE0uNmZc5HsVdJ4yPaG1oRi8tQeUx3Mk |
| @ | TXT | 14400 |   | MS=ms44820917 |
| @ | TXT | 14400 |   | facebook-domain-verification=h3k9zv0p2m7xq4rt8wnb1cy6dj5s |
| @ | CAA | 14400 |   | 0 issue "letsencrypt.org" |
| \_dmarc | TXT | 14400 |   | v=DMARC1; p=none; rua=mailto:webmaster@maumeebendlinen.com |
| default.\_domainkey | TXT | 14400 |   | v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC7v0m5kQe1yTq9sZf3LhXo2WbUuR8dNcJ4gPpVtKaE6iYxHwMzDl0rSnFjB+TQyGkC5eIuXo9vAqZs3mRbWfLh8pJdN2cKtVg7yUxE1iOaMzPwSrHnQjDkFlB4T6eYvCuIqXo9AZsW3mRfbLhGpJdN0QIDAQAB |
| rt1.\_domainkey | CNAME | 14400 |   | rt1.dkim.u4120.routetally.net |
| rt2.\_domainkey | CNAME | 14400 |   | rt2.dkim.u4120.routetally.net |
| em412 | CNAME | 14400 |   | u4120.bounce.routetally.net |
| www | CNAME | 14400 |   | maumeebendlinen.com |
| careers | CNAME | 14400 |   | maumeebend.hirepost.net |
| orders | CNAME | 3600 |   | maumeebend.portal.linentrack.net |
| mail | A | 14400 |   | 192.0.2.144 |
| webmail | A | 14400 |   | 192.0.2.144 |
| cpanel | A | 14400 |   | 192.0.2.144 |
| ftp | CNAME | 14400 |   | maumeebendlinen.com |
| autodiscover | CNAME | 14400 |   | autodiscover.buckeyewebhost.net |
| autoconfig | CNAME | 14400 |   | autoconfig.buckeyewebhost.net |
| \_autodiscover.\_tcp | SRV | 14400 | 0 | 0 443 autodiscover.buckeyewebhost.net |
| plantvpn | A | 14400 |   | 192.0.2.77 |
| dosing | A | 14400 |   | 192.0.2.78 |
| phones | A | 14400 |   | 192.0.2.79 |
| quotes | A | 14400 |   | 192.0.2.144 |
| dev | A | 14400 |   | 192.0.2.145 |

## maumeebendlinen.com\_mail\_accounts.csv

[Open the file](inputs/maumeebendlinen.com_mail_accounts.csv) · CSV table, 5 KB

| Address | Type | Display name | Aliases | Members | Size MB | Last login |
|---|---|---|---|---|---|---|
| ap@maumeebendlinen.com | Mailbox | Accounts Payable | payables; vendors |   | 2950 | 2026-05-07 |
| ar@maumeebendlinen.com | Mailbox | Accounts Receivable | receivables; collections |   | 2094 | 2026-05-06 |
| Billing@maumeebendlinen.com | Mailbox | Billing | statements; invoices |   | 4461 | 2026-05-08 |
| dispatch@maumeebendlinen.com | Mailbox | Dispatch | emergency; afterhours |   | 1940 | 2026-05-08 |
| finishing@maumeebendlinen.com | Mailbox | Finishing Lead | ironers |   | 476 | 2026-05-07 |
| hr@maumeebendlinen.com | Mailbox | Human Resources | jobs; careers |   | 987 | 2026-05-05 |
| info@maumeebendlinen.com | Mailbox | General Inquiries | contact; hello |   | 1288 | 2026-05-08 |
| inventory@maumeebendlinen.com | Mailbox | Inventory Control | parlevels; par |   | 820 | 2026-05-08 |
| jrojas@maumeebendlinen.com | Mailbox | Jorge Rojas, Plant Manager | jorge; plantmanager |   | 6904 | 2026-05-08 |
| kmensah@maumeebendlinen.com | Mailbox | Kelly Mensah, Office Manager | kelly; officemanager |   | 7415 | 2026-05-08 |
| lsmith@maumeebendlinen.com | Mailbox | Leilani Smith, Customer Service Lead | leilani |   | 5230 | 2026-05-08 |
| maintenance@maumeebendlinen.com | Mailbox | Maintenance | boiler; facilities |   | 1745 | 2026-05-08 |
| mending@maumeebendlinen.com | Mailbox | Mending Room |   |   | 91 | 2026-04-22 |
| myang@maumeebendlinen.com | Mailbox | Marcus Yang, Route Supervisor | marcus; routesupervisor |   | 3377 | 2026-05-08 |
| nightshift@maumeebendlinen.com | Mailbox | Second Shift Lead | 2ndshift |   | 348 | 2026-05-08 |
| noreply@maumeebendlinen.com | Mailbox | No Reply | donotreply |   | 0 | never |
| orders@maumeebendlinen.com | Mailbox | Linen Orders | order; linenorders |   | 3816 | 2026-05-08 |
| payroll@maumeebendlinen.com | Mailbox | Payroll |   |   | 1102 | 2026-05-08 |
| purchasing@maumeebendlinen.com | Mailbox | Purchasing | buyer |   | 1530 | 2026-05-07 |
| quickbooks@maumeebendlinen.com | Mailbox | QuickBooks | qb |   | 58 | 2025-12-31 |
| receiving@maumeebendlinen.com | Mailbox | Receiving Dock |   |   | 412 | 2026-05-07 |
| rgriffin@maumeebendlinen.com | Mailbox | Robert Griffin, President | robert; owner; president |   | 8120 | 2026-05-07 |
| route01@maumeebendlinen.com | Mailbox | Route 1 Driver |   |   | 211 | 2026-05-08 |
| route02@maumeebendlinen.com | Mailbox | Route 2 Driver |   |   | 198 | 2026-05-08 |
| route03@maumeebendlinen.com | Mailbox | Route 3 Driver |   |   | 240 | 2026-05-08 |
| route04@maumeebendlinen.com | Mailbox | Route 4 Driver | perrysburg |   | 305 | 2026-05-08 |
| route05@maumeebendlinen.com | Mailbox | Route 5 Driver |   |   | 176 | 2026-05-08 |
| route06@maumeebendlinen.com | Mailbox | Route 6 Driver |   |   | 188 | 2026-05-08 |
| route07@maumeebendlinen.com | Mailbox | Route 7 Driver | bowlinggreen |   | 290 | 2026-05-08 |
| route08@maumeebendlinen.com | Mailbox | Route 8 Driver |   |   | 164 | 2026-05-08 |
| route09@maumeebendlinen.com | Mailbox | Route 9 Driver |   |   | 203 | 2026-05-08 |
| route10@maumeebendlinen.com | Mailbox | Route 10 Driver |   |   | 97 | 2026-04-17 |
| route11@maumeebendlinen.com | Mailbox | Route 11 Driver |   |   | 181 | 2026-05-08 |
| route12@maumeebendlinen.com | Mailbox | Route 12 Driver | monroe |   | 266 | 2026-05-08 |
| route14@maumeebendlinen.com | Mailbox | Route 14 Driver |   |   | 223 | 2026-05-08 |
| route15@maumeebendlinen.com | Mailbox | Route 15 Driver |   |   | 159 | 2026-05-08 |
| route16@maumeebendlinen.com | Mailbox | Route 16 Driver |   |   | 88 | 2026-04-17 |
| routespare@maumeebendlinen.com | Mailbox | Spare / Swing Driver | swing |   | 64 | 2026-05-01 |
| safety@maumeebendlinen.com | Mailbox | Safety | osha |   | 266 | 2026-04-30 |
| Sales@maumeebendlinen.com | Mailbox | Sales | quotes; newaccounts |   | 2211 | 2026-05-08 |
| sales2@maumeebendlinen.com | Mailbox | Sales (second desk) |   |   | 640 | 2024-08-30 |
| scanner@maumeebendlinen.com | Mailbox | Office Copiers | copier |   | 2 | 2026-05-08 |
| service@maumeebendlinen.com | Mailbox | Customer Service | customerservice; cs; shortages |   | 4120 | 2026-05-08 |
| shipping@maumeebendlinen.com | Mailbox | Shipping / Cart Room | cartroom |   | 388 | 2026-05-08 |
| soilroom@maumeebendlinen.com | Mailbox | Soil Room |   |   | 3 | never |
| test@maumeebendlinen.com | Mailbox | test | test1 |   | 1 | 2022-06-02 |
| training@maumeebendlinen.com | Mailbox | Training Room |   |   | 37 | 2023-03-14 |
| voicemail@maumeebendlinen.com | Mailbox | Voicemail to Email |   |   | 15 | 2025-11-19 |
| washfloor@maumeebendlinen.com | Mailbox | Wash Floor Lead | tunnelwasher |   | 530 | 2026-05-08 |
| webmaster@maumeebendlinen.com | Mailbox | Web Site | postmaster; abuse |   | 204 | 2026-02-11 |
| allstaff@maumeebendlinen.com | Group | Everyone | everyone | (dynamic: all mailboxes) |   |   |
| drivers@maumeebendlinen.com | Group | All Drivers |   | route01; route02; route03; route04; route05; route06; route07; route08; route09; route10; route11; route12; route14; route15; route16; routespare; myang |   |   |
| healthcare@maumeebendlinen.com | Group | Healthcare Accounts | hospitals | service; lsmith; route04; route07 |   |   |
| managers@maumeebendlinen.com | Group | Managers |   | rgriffin; jrojas; kmensah; myang; lsmith |   |   |
| oncall@maumeebendlinen.com | Group | On-Call |   | maintenance; dispatch; jrojas |   |   |
| plantfloor@maumeebendlinen.com | Group | Plant Floor Leads |   | washfloor; finishing; mending; soilroom; maintenance; nightshift |   |   |

## virtual\_lapeertowel.com

[Open the file](inputs/virtual_lapeertowel.com) · COM file, 1 KB

```
# /etc/postfix/virtual.d/lapeertowel.com
# Lapeer Towel Supply, project ACQ-2025-03.  Hosted per IS-214.
# Addresses not listed are refused (550 5.1.1).  No catch-all.

# --- role addresses (IS-214 section 5.4)
postmaster@lapeertowel.com      hostmaster@springwellslinen.com
abuse@lapeertowel.com           hostmaster@springwellslinen.com
hostmaster@lapeertowel.com      hostmaster@springwellslinen.com
webmaster@lapeertowel.com       webmaster@springwellslinen.com

# --- company mailboxes
info@lapeertowel.com            flt-office@springwellslinen.com
office@lapeertowel.com          flt-office@springwellslinen.com
orders@lapeertowel.com          flt-orders@springwellslinen.com
accounting@lapeertowel.com      ap-invoices@springwellslinen.com, flt-billing@springwellslinen.com
route1@lapeertowel.com          flt-route411@springwellslinen.com
route2@lapeertowel.com          flt-route412@springwellslinen.com
route3@lapeertowel.com          flt-route412@springwellslinen.com

# --- groups
drivers@lapeertowel.com         flt-route411@springwellslinen.com, flt-route412@springwellslinen.com
```
