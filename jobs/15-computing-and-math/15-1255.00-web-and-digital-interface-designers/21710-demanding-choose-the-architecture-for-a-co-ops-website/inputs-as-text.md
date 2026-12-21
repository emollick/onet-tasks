# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cedarledger\_account\_integration\_guide.pdf

[Open the file](inputs/cedarledger_account_integration_guide.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
CedarLedger Billing   |   Website integration guide   |   Rev. November 2025
Page 1
Linking your website to the member account
CedarLedger website integration guide. Revised November 2025.
Your account address
Each utility has its own address, in the form [utility].cedarledger.app. Yours is
garnetrange.cedarledger.app. Sign-in, bills, usage, autopay and payment all happen there.
Three ways to connect
Embedded Frame
Hosted Page
Hosted Page with your
hostname
How it looks
The account appears inside a
page on your site
A link or button opens the
account as a full page
As Hosted Page, at an address
such as account.yourcoop.coop
Setup
Paste one line
Add a link
One CNAME record and a
certificate that we issue. Allow
10 business days
Branding
Yours, around the frame
Logo and two colors
Logo, two colors, your address
Cost
Included
Included
$350 setup, $1,200 a year
You use Embedded Frame today (set up March 2021). You may change at any time.
Embedded Frame
<iframe src="https://garnetrange.cedarledger.app/embed/home"
        width="100%" height="1400" title="Account"></iframe>
Send us the address of any page that will hold the frame. We add it to the frame-ancestors list. The frame
has a fixed height and does not resize.
Sessions
After sign-in we set one cookie, clsid, on the host that served the account:
Set-Cookie: clsid=...; Path=/; Secure; HttpOnly; SameSite=None; Max-Age=1800
The account cannot be used without it. A request that arrives without the cookie is sent to the sign-in
page. If a member reports being returned to sign-in, ask them to clear cookies and try again.

--- page 2 of 2 ---
CedarLedger Billing   |   Website integration guide   |   Rev. November 2025
Page 2
Links to particular screens
Screen
Path
Pay now, no sign-in
/pay
Sign in
/signin
Autopay
/autopay
Usage
/usage
Paperless billing
/paperless
Add ?from= and a page address to give members a way back to your site.
Card data
CedarLedger is a validated service provider. Card numbers are entered on our pages and are never sent to
your website. With the Hosted Page your site has no part in the payment page. With the Embedded Frame,
the page around the frame is yours, and the requirements that apply to it are for you to confirm with your
bank.
Availability
The account is hosted in two regions and does not depend on any system at your office, other than the
CNAME if you use your own hostname. Nightly posting from your billing system is by file.
```

## comments\_thread\_2026-06-08.eml

[Open the file](inputs/comments_thread_2026-06-08.eml) · email, 5 KB

```
From: Lorraine Pierce <lpierce@garnetrangeelectric.coop>
To: Keoni Nakamura <knakamura@garnetrangeelectric.coop>
Date: Mon, 08 Jun 2026 08:51:07 -0600
Subject: Fwd: Website proposals - last comments please

Keoni, everybody's comments in one place. Oldest at the bottom, sorry.

L.


---------- Forwarded message ----------
From: Samuel Little
Date: Fri, Jun 5, 2026 at 4:32 PM
Subject: Re: Website proposals - last comments please

From the editor side. I had a two week trial of Slatebook and I liked it. I also
know WordPress in my sleep, and so do the other two. The big thing for us is
seeing the page before it goes out. Most weeks we publish six or eight things.

If it's storm night I am not the person. I'm at home with no power like everybody
else.

Samuel


---------- Forwarded message ----------
From: Mark Edwards
Date: Fri, Jun 5, 2026 at 11:15 AM
Subject: Re: Website proposals - last comments please

I'll go where the group goes. I will say I talked to the GM up north and they are
happy with MemberSite. One company, one phone number. It is also the cheapest
first year by some distance, and I will get asked about that on the 23rd. If it
isn't MemberSite I need two sentences I can say out loud.

Mark


---------- Forwarded message ----------
From: Hassan Dunn
Date: Fri, Jun 5, 2026 at 9:47 AM
Subject: Re: Website proposals - last comments please

I'll be honest, I would be glad never to see WordPress again. In 2023 somebody got
in through an upload plugin and we spent nine days on it. If the group wants it
anyway I want to know what is different this time.

IT-07 applies to whatever we pick. Staff single sign-on is our ADFS, in the server
room. It does SAML. I have given two exceptions under 4.4 in three years, so I am
not shy about saying no, but I do read them.

Anything that talks to Gridwarden goes through me. We do have a small Linux
machine in the DMZ beside it (SRV-XFER02) which sends the nightly meter file out
to the lender over HTTPS. It has plenty of room.

Contract review is my ten days. I start the day after the board.

Hassan


---------- Forwarded message ----------
From: Jason Ray
Date: Thu, Jun 4, 2026 at 6:20 PM
Subject: Re: Website proposals - last comments please

Dispatch is six people on rotation, one on overnight, two when it's bad. On Feb 9
once HQ internet dropped we were on phones in the truck bay. OMS itself was fine,
we could see everything on the local network. We just couldn't tell anybody.

What I need is a warning I can put up from a phone in gloves. Two taps. Not a
content system.

I would love to see the trucks on the map. Members ask every storm "is anybody
coming".

Jason


---------- Forwarded message ----------
From: Ravi Banks
Date: Thu, Jun 4, 2026 at 2:05 PM
Subject: Re: Website proposals - last comments please

Storm workbook and the zone file are in the folder. Gridwarden sample is the real
8:06 pm snapshot.

On the HQ circuit. The carrier says the hut gets new batteries "this year". I got a
price for a second path by another route, $2,900 a month with a 36 month term. Not
in anybody's budget that I know of.

Ravi


---------- Forwarded message ----------
From: Josiah Morris
Date: Thu, Jun 4, 2026 at 10:38 AM
Subject: Re: Website proposals - last comments please

Numbers for whoever needs them: 17,412 members and 21,640 active meters, from the
January report to the lender. The gap is irrigation, shops and second homes.

Please don't break the printed things. The QR on every paper bill goes to /pay/
and the door hangers go to /outage/. We have about 40,000 envelopes in the
warehouse with those on.

The website tickets are in Samuel's workbook. Sign-in is the one my people are
tired of.

Text alerts would be a help some day.

Josiah


---------- Forwarded message ----------
From: Sergio Gordon
Date: Wed, Jun 3, 2026 at 3:12 PM
Subject: Re: Website proposals - last comments please

$75,000 the first twelve months, $21,000 a year after that. Those are ceilings.
I'd like to see a little room left under the first one. If we spend less, nobody
will mind.

I want to see the sums, not only the totals.

Sergio


---------- Forwarded message ----------
From: Lorraine Pierce
Date: Tue, Jun 2, 2026 at 9:00 AM
Subject: Website proposals - last comments please

All, the four proposals and version 3 of the requirements are in the shared folder.
Anything you want considered, reply to this by Friday please. Keoni will pull it
together.

Thanks!
Lorraine
```

## garnetrangeelectric.coop.zone.txt

[Open the file](inputs/garnetrangeelectric.coop.zone.txt) · text, 2 KB

```
; garnetrangeelectric.coop   master zone, BIND 9 on NS1
; exported 2026-05-20  rbanks
; registrar: Northgate Registry, acct 30718, renews 2027-03-14
;   plan: registration only. (hosted DNS $180/yr, not taken)
;
$ORIGIN garnetrangeelectric.coop.
$TTL 300
@           IN SOA   ns1 hostmaster (
                     2026052001 ; serial
                     3600       ; refresh
                     600        ; retry
                     604800     ; expire
                     300 )      ; negative ttl
;
@           IN NS    ns1
@           IN NS    ns2
ns1         IN A     198.51.100.10
ns2         IN A     198.51.100.11      ; moved to rack B 2019-08 when Drummond office closed
;
; --- web
@           IN A     198.51.100.20      ; WEB01
www         IN A     198.51.100.20
outage      IN CNAME www                ; printed on 2021 magnets, redirects to /outage/
pay         IN CNAME www                ; redirects to /pay/
vote        IN CNAME www                ; annual meeting only, Feb-Mar
careers     IN A     198.51.100.20
;
; --- staff
adfs        IN A     198.51.100.15      ; staff sign-in, SRV-ID01
vpn         IN A     198.51.100.5
remote      IN CNAME vpn
files       IN A     198.51.100.17
helpdesk    IN A     198.51.100.18
;
; --- operations
oms-api     IN A     198.51.100.24      ; Gridwarden DMZ host, allowlist only
ami-headend IN A     198.51.100.26
scada-hist  IN A     198.51.100.27      ; TODO should this be public? ask HD
;
; --- mail (hosted)
@           IN MX    10 mx1.northmail-filter.net.
@           IN MX    20 mx2.northmail-filter.net.
@           IN TXT   "v=spf1 include:_spf.northmail-filter.net ip4:198.51.100.18 -all"
_dmarc      IN TXT   "v=DMARC1; p=quarantine; rua=mailto:dmarc@garnetrangeelectric.coop"
nm1._domainkey IN CNAME nm1.dkim.northmail-filter.net.
nm2._domainkey IN CNAME nm2.dkim.northmail-filter.net.
autodiscover IN CNAME autodiscover.northmail-filter.net.
;
; --- checks
@           IN TXT   "site-check=8f1c20e7a94b"
_acme-challenge IN TXT "kq0V4mZrT1xwS9-2bR7uYh3n"
status      IN A     198.51.100.20      ; never built
```

## gridwarden\_public\_feed\_guide\_v4.pdf

[Open the file](inputs/gridwarden_public_feed_guide_v4.pdf) · PDF, 62 KB

```
--- page 1 of 2 ---
Gridwarden OMS 11.3   |   Incident feed guide 4.2   |   Document GW-IF-0042
Page 1
Incident feed guide
Gridwarden OMS 11.3. Feed version 4.2. For utility IT staff and their website suppliers.
1. Overview
The incident feed gives other systems a current list of open outage incidents. It is served by the DMZ host
installed with your OMS, at your site. Gridwarden does not host or relay the feed.
Item
Value
Base address
https://oms-api.[your domain]/v4/
Format
JSON, UTF-8
Refresh
A new snapshot every 120 seconds. Calls between snapshots return the same body.
Limit
30 requests a minute for each key, across all callers. Above it, 429 for the rest of the minute.
Compression
gzip if requested
2. Access
Send the key in the header X-GW-Key. One key is issued for each utility. The key reads every endpoint, including
crews and callbacks, and cannot be narrowed.
The DMZ host answers only addresses on its list (up to eight, set in OMS Admin, Network, Feed callers).
Machines on the utility network may be added. Ranges are not accepted.
The feed is meant for server use and does not send cross-origin headers.
3. Endpoints
Path
Returns
GET /v4/incidents
All open incidents with customers and crew
GET /v4/incidents/{id}
One incident
GET /v4/summary
Total meters out and incident count only
GET /v4/crews
Crew positions, refreshed every 15 seconds
GET /v4/health
Status of the feed and the time of the last snapshot
There is no webhook or push interface in version 4.

--- page 2 of 2 ---
Gridwarden OMS 11.3   |   Incident feed guide 4.2   |   Document GW-IF-0042
Page 2
4. Incident object
Field
Type
Description
incident
text
Incident number
area
text
District name from OMS
feeder, device
text
Protective device the model places the fault behind
lat, lon
number
Position of the device
started
time
First call or meter signal
cause
text
May change as the crew reports
status
text
reported, assigned, en route, on site, crew on site
etr
time or null
Estimated restoration, when dispatch has entered one
meters_out
integer
Meters the model predicts are out
customers
list
One entry for each meter: account, service_address, callback, critical_care
crew
object or null
Crew on the incident: crew_id, position, status
The feed always returns the full object. There is no parameter to choose fields in version 4.
5. Example
GET /v4/incidents HTTP/1.1
Host: oms-api.example.coop
X-GW-Key: 4f1e********************c09b
Accept-Encoding: gzip
200 OK
Last-Modified: Mon, 09 Feb 2026 20:06:00 -0700
{"feed":"gridwarden/v4/incidents","utility":"GREC",
 "generated_at":"2026-02-09T20:06:00-07:00","regen_interval_s":120,
 "incident_count":143,"meters_out":9310,"incidents":[ ... ]}
6. Errors
Code
Meaning
What to do
401
Key missing or wrong
Check the header
403
Caller not on the list
Add the address in OMS Admin
429
Over the limit
Wait for the next minute
503
Snapshot being rebuilt or OMS in failover
Try again in 10 seconds
7. Rotation of keys
Changing the key takes effect at once for all callers. Tell every supplier that uses it beforehand.
```

## oms\_feed\_sample\_2026-02-09\_2006.json

[Open the file](inputs/oms_feed_sample_2026-02-09_2006.json) · JSON data, 1.1 MB

```
{"feed":"gridwarden/v4/incidents","utility":"GREC","generated_at":"2026-02-09T20:06:00-07:00","regen_interval_s":120,"incident_count":143,"meters_out":9310,"incidents":[{"incident":"26-4100","area":"Clinton","feeder":"413","device":"BRKR-3001","lat":46.76867,"lon":-113.75435,"started":"2026-02-09T19:11:00-07:00","cause":"wind","status":"reported","etr":"2026-02-10T10:11:00-07:00","meters_out":182,"customers":[{"account":"0100201-01","service_address":"37878 Schwartz Creek Rd, Clinton","callback":"406-555-0112","critical_care":false},{"account":"0100204-01","service_address":"11954 Donovan Creek Rd, Clinton","callback":"406-555-0173","critical_care":false},{"account":"0100205-01","service_address":"25661 Schwartz Creek Rd, Clinton","callback":"406-555-0170","critical_care":false},{"account":"0100211-03","service_address":"34246 Rock Creek Rd, Clinton","callback":"406-555-0132","critical_care":false},{"account":"0100214-01","service_address":"2611 Schwartz Creek Rd, Clinton","callback":"406-555-0126","critical_care":false},{"account":"0100217-01","service_address":"23473 Donovan Creek Rd, Clinton","callback":"406-555-0134","critical_care":false},{"account":"0100220-01","service_address":"14196 Rock Creek Rd, Clinton","callback":"406-555-0152","critical_care":false},{"account":"0100221-01","service_address":"37907 Rock Creek Rd, Clinton","callback":"406-555-0151","critical_care":false},{"account":"0100229-02","service_address":"27553 Rock Creek Rd, Clinton","callback":"406-555-0197","critical_care":false},{"account":"0100234-03","service_address":"22736 Rock Creek Rd, Clinton","callback":"406-555-0186","critical_care":false},{"account":"0100239-02","service_address":"36341 Donovan Creek Rd, Clinton","callback":"406-555-0101","critical_care":false},{"account":"0100243-02","service_address":"37975 Rock Creek Rd, Clinton","callback":"406-555-0186","critical_care":false},{"account":"0100249-03","service_address":"3741 Schwartz Creek Rd, Clinton","callback":"406-555-0102","critical_care":false},{"account":"0100252-02","service_address":"41893 Schwartz Creek Rd, Clinton","callback":"406-555-0111","critical_care":false},{"account":"0100259-02","service_address":"6212 Donovan Creek Rd, Clinton","callback":"406-555-0136","critical_care":false},{"account":"0100264-01","service_address":"2435 Rock Creek Rd, Clinton","callback":"406-555-0184","critical_care":true},{"account":"0100268-02","service_address":"46333 Schwartz Creek Rd, Clinton","callback":"406-555-0133","critical_care":false},{"account":"0100277-01","service_address":"32485 Schwartz Creek Rd, Clinton","callback":"406-555-0176","critical_care":false},{"account":"0100284-01","service_address":"32491 Rock Creek Rd, Clinton","callback":"406-555-0172","critical_care":false},{"account":"0100290-02","service_address":"20851 Schwartz Creek Rd, Clinton","callback":"406-555-0141","critical_care":false},{"account":"0100298-03","service_address":"6548 Donovan Creek Rd, Clinton","callback":"406-555-0110","critical_care":false},{"account":"0100304-01","service_address":"13518 Donovan Creek Rd, Clinton","callback":"406-555-0187","critical_care":false},{"account":"0100311-01","service_address":"1104 Schwartz Creek Rd, Clinton","callback":"406-555-0102","critical_care":false},{"account":"0100314-02","service_address":"7269 Rock Creek Rd, Clinton","callback":"406-555-0196","critical_care":false},{"account":"0100323-01","service_address":"37332 Schwartz Creek Rd, Clinton","callback":"406-555-0159","critical_care":false},{"account":"0100330-03","service_address":"39115 Schwartz Creek Rd, Clinton","callback":"406-555-0121","critical_care":false},{"account":"0100332-03","service_address":"43086 Schwartz Creek Rd, Clinton","callback":"406-555-0153","critical_care":false},{"account":"0100338-03","service_address":"13468 Schwartz Creek Rd, Clinton","callback":"406-555-0179","critical_care":false},{"account":"0100347-01","service_address":"25524 Donovan Creek Rd, Clinton","callback":"406-555-0163","critical_care":false},{"account":"0100354-01","service_address":"45430 Rock Creek Rd, Clinton","callback":"406-555-0157","critical_care":false},{"account":"0100358-03","service_address":"37951 Rock Creek Rd, Clinton","callback":"406-555-0171","critical_care":false},{"account":"0100361-02","service_address":"20753 Schwartz Creek Rd, Clinton","callback":"406-555-0183","critical_care":false},{"account":"0100367-02","service_address":"48540 Schwartz Creek Rd, Clinton","callback":"406-555-0180","critical_care":false},{"account":"0100375-03","service_address":"9766 Rock Creek Rd, Clinton","callback":"406-555-0133","critical_care":false},{"account":"0100381-01","service_address":"25164 Schwartz Creek Rd, Clinton","callback":"406-555-0158","critical_care":false},{"account":"0100384-02","service_address":"24267 Donovan Creek Rd, Clinton","callback":"406-555-0189","critical_care":false},{"account":"0100385-01","service_address":"30186 Schwartz Creek Rd, Clinton","callback":"406-555-0149","critical_care":false},{"account":"0100391-01","service_address":"21309 Schwartz Creek Rd, Clinton","callback":"406-555-0156","critical_care":false},{"account":"0100397-02","service_address":"47130 Schwartz Creek Rd, Clinton","callback":"406-555-0176","critical_care":false},{"account":"0100404-01","service_address":"3308 Rock Creek Rd, Clinton","callback":"406-555-0183","critical_care":false},{"account":"0100408-02","service_address":"9829 Donovan Creek Rd, Clinton","callback":"406-555-0148","critical_care":false},{"account":"0100410-03","service_address":"34219 Schwartz Creek Rd, Clinton","callback":"406-555-0154","critical_care":false},{"account":"0100419-01","service_address":"12643 Donovan Creek Rd, Clinton","callback":"406-555-0117","critical_care":false},{"account":"0100428-02","service_address":"48887 Schwartz Creek Rd, Clinton","callback":"406-555-0104","critical_care":false},{"account":"0100433-02","service_address":"35663 Schwartz Creek Rd, Clinton","callback":"406-555-0119","critical_care":false},{"account":"0100441-02","service_address":"48165 Donovan Creek Rd, Clinton","callback":"406-555-0120","critical_care":false},{"account":"0100446-01","service_address":"38074 Schwartz Creek Rd, Clinton","callback":"406-555-0167","critical_care":false},{"account":"0100451-03","service_address":"24154 Rock Creek Rd, Clinton","callback":"406-555-0183","critical_care":false},{"account":"0100453-03","service_address":"36677 Donovan Creek Rd, Clinton","callback":"406-555-0136","critical_care":false},{"account":"0100461-01","service_address":"2640 Schwartz Creek Rd, Clinton","callback":"406-555-0120","critical_care":false},{"account":"0100464-01","service_address":"33498 Donovan Creek Rd, Clinton","callback":"406-555-0169","critical_care":false},{"account":"0100466-03","service_address":"41378 Rock Creek Rd, Clinton","callback":"406-555-0140","critical_care":false},{"account":"0100467-02","service_address":"39987 Donovan Creek Rd, Clinton","callback":"406-555-0110","critical_care":false},{"account":"0100470-03","service_address":"32925 Rock Creek Rd, Clinton","callback":"406-555-0167","critical_care":false},{"account":"0100474-01","service_address":"40906 Rock Creek Rd, Clinton","callback":"406-555-0114","critical_care":false},{"account":"0100478-02","service_address":"701 Donovan Creek Rd, Clinton","callback":"406-555-0124","critical_care":false},{"account":"0100485-02","service_address":"41610 Donovan Creek Rd, Clinton","callback":"406-555-0172","critical_care":false},{"account":"0100489-01","service_address":"12972 Donovan Creek Rd, Clinton","callback":"406-555-0187","critical_care":false},{"account":"0100492-01","service_address":"17848 Schwartz Creek Rd, Clinton","callback":"406-555-0183","critical_care":false},{"account":"0100495-01","service_address":"183 Rock Creek Rd, Clinton","callback":"406-555-0182","critical_care":false},{"account":"0100501-02","service_address":"12883 Donovan Creek Rd, Clinton","callback":"406-555-0149","critical_care":false},{"account":"0100503-01","service_address":"4473 Rock Creek Rd, Clinton","callback":"406-555-0185","critical_care":false},{"account":"0100510-01","service_address":"43006 Schwartz Creek Rd, Clinton","callback":"406-555-0197","critical_care":false},{"account":"0100512-02","service_address":"24034 Rock Creek Rd, Clinton","callback":"406-555-0106","critical_care":false},{"account":"0100515-03","service_address":"1948 Schwartz Creek Rd, Clinton","callback":"406-555-0111","critical_care":false},{"account":"0100520-03","service_address":"14710 Rock Creek Rd, Clinton","callback":"406-555-0178","critical_care":false},{"account":"0100523-01","service_address":"3398 Donovan Creek Rd, Clinton","callback":"406-555-0162","critical_care":false},{"account":"0100526-02","service_address":"19840 Rock Creek Rd, Clinton","callback":"406-555-0114","critical_care":false},{"account":"0100533-02","service_address":"39703 Rock Creek Rd, Clinton","callback":"406-555-0136","critical_care":false},{"account":"0100538-03","service_address":"8269 Rock Creek Rd, Clinton","callback":"406-555-0156","critical_care":false},{"account":"0100539-03","service_address":"33908 Schwartz Creek Rd, Clinton","callback":"406-555-0158","critical_care":false},{"account":"0100540-03","service_address":"13435 Donovan Creek Rd, Clinton","callback":"406-555-0144","critical_care":false},{"account":"0100542-01","service_address":"47396 Rock Creek Rd, Clinton","callback":"406-555-0115","critical_care":false},{"account":"0100548-02","service_address":"26379 Schwartz Creek Rd, Clinton","callback":"406-555-0108","critical_care":false},{"account":"0100556-01","service_address":"41758 Schwartz Creek Rd, Clinton","callback":"406-555-0112","critical_care":false},{"account":"0100563-01","service_address":"26171 Schwartz Creek Rd, Clinton","callback":"406-555-0170","critical_care":false},{"account":"0100571-01","service_address":"41925 Rock Creek Rd, Clinton","callback":"406-555-0116","critical_care":false},{"account":"0100573-02","service_address":"24604 Donovan Creek Rd, Clinton","callback":"406-555-0186","critical_care":false},{"account":"0100574-02","service_address":"17963 Rock Creek Rd, Clinton","callback":"406-555-0148","critical_care":false},{"account":"0100582-02","service_address":"8273 Donovan Creek Rd, Clinton","callback":"406-555-0115","critical_care":false},{"account":"0100588-02","service_address":"9414 Donovan Creek Rd, Clinton","callback":"406-555-0175","critical_care":false},{"account":"0100592-02","service_address":"21700 Schwartz Creek Rd, Clinton","callback":"406-555-0122","critical_care":false},{"account":"0100599-03","service_address":"31468 Schwartz Creek Rd, Clinton","callback":"406-555-0186","critical_care":false},{"account":"0100607-03","service_address":"1064 Donovan Creek Rd, Clinton","callback":"406-555-0131","critical_care":false},{"account":"0100614-02","service_address":"40192 Rock Creek Rd, Clinton","callback":"406-555-0106","critical_care":false},{"account":"0100621-03","service_address":"32754 Schwartz Creek Rd, Clinton","callback":"406-555-0172","critical_care":false},{"account":"0100625-01","service_address":"22141 Donovan Creek Rd, Clinton","callback":"406-555-0198","critical_care":false},{"account":"0100634-03","service_address":"25334 Rock Creek Rd, Clinton","callback":"406-555-0118","critical_care":false},{"account":"0100641-03","service_address":"42155 Schwartz Creek Rd, Clinton","callback":"406-555-0183","critical_care":false},{"account":"0100646-01","service_address":"25916 Donovan Creek Rd, Clinton","callback":"406-555-0178","critical_care":false},{"account":"0100654-01","service_address":"41011 Schwartz Creek Rd, Clinton","callback":"406-555-0154","critical_care":false},{"account":"0100657-02","service_address":"43990 Schwartz Creek Rd, Clinton","callback":"406-555-0112","critical_care":false},{"account":"0100663-02","service_address":"18224 Donovan Creek Rd, Clinton","callback":"406-555-0134","critical_care":false},{"account":"0100667-02","service_ad

… (the rest is in the original file)
```

## proposal\_A\_larkfield.pdf

[Open the file](inputs/proposal_A_larkfield.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
Larkfield Hosting, Spokane WA   |   Quote LH-26-0418   |   Valid to July 31, 2026
Page 1
Managed WordPress for Garnet Range Electric
Prepared for the website steering group. May 12, 2026. Quote LH-26-0418.
What we heard
Your site runs on one WordPress server in your own building. It is slow on ordinary days, it stopped answering on
February 9, and the machine is due to be retired this fall. Three people keep the content current and they know
WordPress well. You would like to stop looking after servers.
We propose keeping WordPress, rebuilding the theme, and moving the whole site to our managed platform in
Boise and Denver. Your editors keep the tool they know. Nobody at the co-op patches anything again.
What we would build
• A new block theme of 22 patterns: rate tables, outage notice, staff cards, board documents, forms and so on.
Pages load 150 to 220 KB of script, down from about 1.1 MB today.
• Plugins cut from 41 to 11. We removed anything with no release in twelve months, and the two file upload
plugins behind your 2023 incident. The editor file manager is switched off.
• Every page, post, document and address carried across from the current database. Permalinks stay as they are,
so nothing needs forwarding.
• Keyboard, contrast and screen reader checks against WCAG 2.1 AA on every pattern before launch, with the
results given to you. Retest after 90 days.
• Two training sessions, recorded.
How the platform works
Each site runs in two data centers with an automatic switch between them. Public pages are stored at 190 edge
locations after the first visit and served from there. A page leaves the edge when its content changes. Publishing a
change that appears on every page, such as a header, a menu or a notice bar, clears every stored page, and they
are stored again as visitors ask for them.
Pages that cannot be stored, such as the admin screens, searches and any plugin that asks for fresh data on every
view, go to PHP workers on your plan. One worker takes about 0.8 seconds on a typical uncached page.
Standard
Plus
Visits a month
60,000
150,000
PHP workers
6
10
Staff single sign-on (SAML)
No
Yes
Staging site
1
3
Backups
Daily, 30 days
Daily, 90 days
Addresses for outbound calls
Shared pool
2 fixed addresses
Price a year
$3,480
$5,640

--- page 2 of 2 ---
Larkfield Hosting, Spokane WA   |   Quote LH-26-0418   |   Valid to July 31, 2026
Page 2
A visit is one unique address and browser in a 24 hour period, whether a person or an automated client. Visits
above the plan are billed at $9 per 1,000. We sized the quote at Standard from the 31,000 sessions a month in the
analytics you shared.
Outages
We suggest OutageBoard for WordPress. It reads your Gridwarden feed and draws a map and a count on your
outage page. It asks the feed on each page view, so members always see live figures. If the feed does not answer
within ten seconds the page shows an error.
Accessibility toolbar
We include the AccessLayer toolbar. Visitors can change text size, contrast and spacing from a button on every
page. The publisher states that one line of script brings a site into line with WCAG and the ADA.
Price
Item
One time
A year
Theme rebuild, migration, testing, training (fixed price)
$38,500
Standard plan
$3,480
Managed updates. Critical patches within 24 hours, others weekly
$2,400
OutageBoard plugin, setup and license
$1,450
$390
AccessLayer toolbar
$588
As quoted, first year $46,808
$39,950
$6,858
Yearly prices rise 4% on each anniversary. Any line may be added or removed before signing except managed
updates, which come with every plan. The plan can be moved up or down at any month end.
Timing
Eleven weeks from signature to launch. Weeks 1 to 3 theme, 4 to 8 migration and checks, 9 your review, 10 fixes,
11 launch. We hold two start dates a month and both July dates are open.
Leaving
You own the theme and content. A full copy of the database and files can be downloaded at any time. Thirty days
notice, no exit fee.
DNS and addresses
We give you two IPv4 addresses and an IPv6 address. Point A and AAAA records for the bare domain and www at
them. We do not need to run your DNS.
```

## proposal\_B\_tallgrass\_membersite.pdf

[Open the file](inputs/proposal_B_tallgrass_membersite.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Tallgrass Utility Systems, Omaha NE   |   MemberSite 9   |   Proposal TUS-11902
Page 1
MemberSite
One website platform, built for electric cooperatives. Proposal TUS-11902, May 14, 2026.
Built for co-ops
MemberSite is the website behind 212 electric, gas and water utilities in 31 states. Content, outage map, alerts,
rates, capital credits search and the member account sit on one platform with one login and one support number.
Your neighbors to the north have been with us since 2022.
There is no server to buy and no developer to hire. Our team in Omaha handles hosting, updates and security.
What is included
Module
What it does
Pages and news
Drag and drop editor, five fixed layouts, unlimited editors. Staff single sign-on.
Outage Center
Live map from Gridwarden and four other outage systems. Counts by county. Reads your feed
once a minute from two fixed addresses.
Alerts
Banner on every page. Goes out with the next page refresh, within ten minutes. Priority release
by phone to support, 7 am to 7 pm Central.
Seamless Account
Your CedarLedger account and payments, framed inside your own page so members never
leave your site.
Rates
Rate tables with effective dates.
Search
Pages and documents.
Performance
Lighthouse desktop score of 97 across our sample of 40 customer home pages. Largest Contentful Paint 1.1
seconds and First Input Delay 11 milliseconds, measured in our lab on office broadband.
MemberSite is sized for storms. Each customer has a burst allowance of 1,500 page views a minute. Above that,
visitors see a branded waiting page and are admitted in turn. The Storm Tier raises the allowance to 6,000 page
views a minute.
If your outage system stops answering for three minutes, the map is replaced with a notice that outage
information is temporarily unavailable. It returns by itself when the feed does.
Accessibility
MemberSite is ADA ready. A summary of our conformance report follows. The full report is available under a
confidentiality agreement.
Criterion
Level
Conformance
Remarks
1.1.1 Non-text content
A
Supports
Alt text field on every image.
1.3.1 Info and relationships
A
Supports
1.4.3 Contrast (minimum)
AA
Partially supports
Depends on the brand colors chosen.
2.1.1 Keyboard
A
Supports
Outage Center map not evaluated.

--- page 2 of 2 ---
Tallgrass Utility Systems, Omaha NE   |   MemberSite 9   |   Proposal TUS-11902
Page 2
Criterion
Level
Conformance
Remarks
2.4.3 Focus order
A
Supports
Outage Center map not evaluated.
2.4.7 Focus visible
AA
Partially supports
Menu in Safari.
3.3.2 Labels or instructions
A
Supports
4.1.2 Name, role, value
A
Supports
Outage Center map not evaluated.
Report edition: WCAG 2.0 A and AA. Evaluated March 2021, MemberSite 7. A list view for the Outage Center is
on our roadmap for 2027.
Moving your content
We load your pages from a crawl. MemberSite assigns its own address to each page and document, in the form
/page/1234 and /file/1234. Old addresses are forwarded to new ones from a table you supply. The first 250
forwards are included and further forwards are $3.00 each, one time.
Price
Item
One time
A year
Setup, design from our gallery, content load, training
$18,500
MemberSite subscription, $0.085 per active meter per month
$17,760
First year total $36,260
$18,500
$17,760
Optional: Storm Tier
$7,200
Optional: text alerts, up to 250,000 messages
$6,000
The subscription above is worked from the 17,412 on your inquiry form. Billing follows the active meter count in
your January report to the rural utilities lender, adjusted each year. Subscription and options rise 6% on each
anniversary. Five year term.
Timing
Our next open onboarding slot begins August 17, 2026. Sixteen weeks from that date to launch. Slots are
confirmed on signature.
Ending the agreement
Content is returned as a web archive (HTML files) for $4,000. Templates, the outage module and the page
database are the property of Tallgrass. Ending before year five is charged at half of the remaining subscription.
```

## proposal\_C\_rattlesnake\_creek.pdf

[Open the file](inputs/proposal_C_rattlesnake_creek.pdf) · PDF, 40 KB

```
--- page 1 of 2 ---
Rattlesnake Creek Digital, Missoula MT   |   Estimate 2026-037
Page 1
A faster, calmer website
For Garnet Range Electric Cooperative. Estimate 2026-037, May 15, 2026.
1. The idea
Most of your pages change a few times a year. There is no reason to build them again each time somebody
looks. We would write your content in a hosted editor, build the whole site into plain files ahead of time, and
put those files on an edge network close to your members. There is no server to overload and very little to
break into.
2. How it fits together
• Slatebook, a hosted content editor. Samuel and the others write in forms with a live preview beside them.
• The builder. Publishing in Slatebook starts a build. It prepares for about 75 seconds, writes pages at about
0.22 seconds each, and takes about 40 seconds to go live. The whole site is built each time.
• Fernhill Edge, the network that serves the files. No limit on requests for files. 2 TB of transfer a month
included. Functions on Fernhill run close to the visitor and do not have fixed outbound addresses.
• Search, built as an index file with the pages, with nothing to host.
Our two most recent sites, a land trust and a transit agency, load in under two seconds on phones for most of
their visitors.
3. Outage page
In the base price the visitor's browser asks your Gridwarden feed directly, every 60 seconds, and draws the
map. There is nothing in the middle to look after. Section 6 describes something sturdier.
4. Account and payments
We would set the CedarLedger frame into a page that matches the new design, so that signing in feels like
one site.
5. Migration
We carry over 400 pages, chosen with you, and all documents. Pages beyond 400 are $9 each, because we
clean the markup by hand. Old addresses that change are forwarded by pattern rules at no extra cost.
6. Storm lane (optional)
A small, separate outage site on its own hostname, such as outage.garnetrangeelectric.coop. It has its own
Fernhill project and its own release schedule, and it shares nothing with the main site. It can be ordered with
the site in this estimate or by itself, beside any website you run.
• The page. A plain list by area, written into the page before it is sent, with a total, the time of the figures,
and a map that loads when tapped. Under 60 KB on first load. Works with scripts switched off.
• Data. The feed is stored as a file at the edge and the page is made from it. We pass the feed through as
we receive it and can drop fields if you give us a list. If no new file arrives, the last one stays up.
• Alert console. A web form, usable from a phone. An alert goes to its own small file, held for 30 seconds at
the edge. Any website can show it with a 2 KB script that we supply. Sign-in is by named account with a
passkey or an authenticator code, up to 12 people. Connection to your staff sign-in (SAML) is $1,500 a

--- page 2 of 2 ---
Rattlesnake Creek Digital, Missoula MT   |   Estimate 2026-037
Page 2
year extra, and replaces the named accounts.
There are two ways to get the feed:
6a. Pull
6b. Push
How
A scheduled function on Fernhill calls your
feed
A small program on a machine you own reads
the feed and sends the file out
Needs from you
Feed address and key
A Windows or Linux machine that can reach
the feed and make outbound web calls
Price, ordered alone
$10,900
$13,800
Price, ordered with the
site
$9,500
$12,400
Default settings: new file every 120 seconds, held at the edge for 60 seconds, then served stale for up to 300
seconds while a fresh copy is fetched (stale-while-revalidate). An open page asks again every 60 seconds.
Any of these can be changed in an afternoon at no charge, down to 15 seconds.
Hosting, monitoring and round-the-clock support for the storm lane are $1,980 a year, flat for five years. An
add-on that shows crew trucks on the map is $13,900 to build.
7. Price
Item
One time
A year
Design, build, 400 pages migrated, training
$57,200
Slatebook Team. 5 seats, sign-in with second factor
$3,588
Fernhill Edge
$2,880
Care plan. Fixes, updates, 6 hours of design a month
$9,600
As quoted, first year $73,268
$57,200
$16,068
Alternative: Slatebook Business, 20 seats, staff single sign-on, in place of
Team
$11,400
Slatebook rises 5% a year. The other lines are held for five years. The care plan is a condition of our warranty
and runs with the site for at least 24 months.
8. Timing
The site takes 15 weeks from signature, so a signature by July 1 has you live by mid-October. The storm lane
takes 8 weeks from signature and can run alongside.
9. DNS
We ask for www as a CNAME to Fernhill. The bare domain needs an ALIAS record, or whatever your DNS
host calls it. The storm lane needs one CNAME.
10. Ownership
The code is yours and lives in your repository from the first day. Slatebook exports to JSON. Month to month
after the first 24 months.
```

## proposal\_D\_palouse\_pine.pdf

[Open the file](inputs/proposal_D_palouse_pine.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
Palouse & Pine Interactive, Moscow ID   |   SOW draft 2 for GREC   |   May 18, 2026
Page 1
A digital platform for members
Garnet Range Electric Cooperative. Statement of work, draft 2. May 18, 2026.
Approach
We build web applications. For Garnet Range we propose a single application in which the website, the
outage map and, in a later phase, the member account are screens in one product. A member moves
from a rate table to the outage map without a page reload.
Every page is made on the server at the moment it is asked for, then comes to life in the browser. There
is no cache to clear and nothing is ever stale.
Architecture
•
A React application, server-rendered, in containers in one cloud region (Oregon).
•
A self-hosted content system beside it in the same region. Editors work with structured entries. New
page layouts are made by our developers.
•
A gateway that calls Gridwarden. One fixed outbound address. Each container keeps an answer for
five seconds.
•
Containers start and stop with traffic, from two to a limit of four. Each makes about 14 pages a
second. The limit can be raised by change order.
•
If Gridwarden cannot be reached, the outage screen shows a friendly error and a retry button.
Quality
Our ticketing client scores 99 in desktop Lighthouse. First Input Delay is 8 milliseconds. We test in
current Chrome, Edge, Firefox and Safari, and follow WCAG 2.1 AA as a matter of practice.
Phases
Phase
Weeks from signature
What you see
Discovery and prototype
1 to 4
Clickable prototype
Build
5 to 16
Fortnightly demonstrations
Content loading (by co-op staff)
14 to 19
1,200 or so pages entered through the content
system
Test and launch
20 to 22
Live site
Commercials
Item
One time
A year
Discovery, design and build
$69,800
Cloud hosting, monitoring, security updates ($1,150 a month)
$13,800
First year $83,600
$69,800
$13,800
Change order: container limit from four to eight
$1,900
$3,300
Option: content loading by our team, per page
$11.00

--- page 2 of 2 ---
Palouse & Pine Interactive, Moscow ID   |   SOW draft 2 for GREC   |   May 18, 2026
Page 2
Hosting rises 3% a year. The account phase would be estimated after launch. Content entry by co-op
staff is assumed in the price and the timetable. We can meet a first-year figure of $75,000 if design is
reduced by two weeks and the rate calculator is left out.
Addresses
We create a forwarding table from your crawl as part of the build. The bare domain and www are
pointed at a load balancer by CNAME, or ALIAS for the bare domain.
Ownership
Source code is licensed to the co-op for its own use and delivered on final payment. Hosting is on our
account and can be transferred on request.
```

## site\_data\_export\_2026-05.xlsx

[Open the file](inputs/site_data_export_2026-05.xlsx) · Excel workbook, 130 KB

**Sheet: urls**

| Crawl of www.garnetrangeelectric.coop, May 18, 2026. Views are from server logs, June 2025 to May 2026. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| url | status | type | title | section | last\_modified | bytes | views\_12mo | links\_in | printed / notes |
| / | 200 | text/html | Home | home | 2023-01-07 | 105129 | 412880 | 310 |   |
| /outage/ | 200 | text/html | Outages | outage | 2024-07-13 | 69850 | 386410 | 188 | QR on door hanger DH-2, bill insert 2/2026 |
| /outage/report/ | 200 | text/html | Report an outage | outage | 2022-03-27 | 106731 | 88120 | 41 | printed on bill back |
| /pay/ | 200 | text/html | Pay my bill | account | 2024-11-20 | 113951 | 297654 | 96 | QR on every paper bill |
| /my-account/ | 200 | text/html | My account | account | 2022-07-01 | 79692 | 241077 | 73 |   |
| /pay/levelized/ | 200 | text/html | Levelized billing | account | 2026-03-02 | 100891 | 9120 | 7 | bill insert 9/2024 |
| /rates/ | 200 | text/html | Rates | rates | 2024-12-10 | 104108 | 31240 | 52 |   |
| /rates/residential/ | 200 | text/html | Residential rates | rates | 2025-09-21 | 95727 | 22870 | 31 |   |
| /rates/irrigation/ | 200 | text/html | Irrigation rates | rates | 2025-04-03 | 100135 | 3980 | 9 |   |
| /rates/net-metering/ | 200 | text/html | Net metering | rates | 2024-06-19 | 94459 | 12760 | 44 |   |
| /call-before-you-dig/ | 200 | text/html | Call before you dig | safety | 2026-05-18 | 53743 | 5410 | 22 | truck decals |
| /generator-safety/ | 200 | text/html | Generator safety | safety | 2024-01-08 | 50325 | 4875 | 17 | door hanger DH-2 |
| /medical-needs/ | 200 | text/html | Medical needs registry | account | 2022-01-12 | 105101 | 2290 | 12 | printed on bill back |
| /capital-credits/ | 200 | text/html | Capital credits | account | 2022-05-06 | 112499 | 18340 | 27 | annual mailing |
| /capital-credits/search/ | 200 | text/html | Unclaimed capital credits | account | 2025-08-08 | 43614 | 9475 | 14 |   |
| /annual-meeting/ | 200 | text/html | Annual meeting | about | 2024-01-21 | 80198 | 7320 | 19 | postcard 2/2026 |
| /vote/ | 200 | text/html | Trustee election | about | 2023-02-17 | 118570 | 6110 | 8 | ballot envelope |
| /outreach/scholarships/ | 200 | text/html | Scholarships | community | 2026-04-03 | 93194 | 5630 | 38 |   |
| /contact/ | 200 | text/html | Contact us | about | 2026-05-18 | 53842 | 40120 | 66 |   |
| /start-service/ | 200 | text/html | Start service | account | 2023-06-20 | 77118 | 26430 | 20 |   |
| /energy-audit/ | 200 | text/html | Home energy audit | services | 2024-09-13 | 41478 | 3120 | 9 |   |
| /rebates/heat-pump/ | 200 | text/html | Heat pump rebate | services | 2022-01-03 | 104971 | 14210 | 35 | radio spot |
| /rebates/ev-charger/ | 200 | text/html | EV charger rebate | services | 2024-07-27 | 91316 | 6920 | 21 |   |
| /jobs/ | 200 | text/html | Jobs | about | 2022-04-13 | 87633 | 17440 | 25 |   |
| /calendar/item-189/ | 404 | text/html |   |   | 2013-04-19 | 0 | 5 | 0 |   |
| /calendar/item-215/ | 404 | text/html |   |   | 2011-08-26 | 0 | 0 | 0 |   |
| /calendar/item-280/ | 404 | text/html |   |   | 2015-07-24 | 0 | 0 | 0 |   |
| /calendar/item-33/ | 404 | text/html |   |   | 2018-10-23 | 0 | 4 | 0 |   |
| /calendar/item-332/ | 404 | text/html |   |   | 2015-05-25 | 0 | 14 | 1 |   |
| /calendar/item-384/ | 404 | text/html |   |   | 2014-08-17 | 0 | 7 | 0 |   |
| /calendar/item-566/ | 404 | text/html |   |   | 2011-12-08 | 0 | 1 | 0 |   |
| /calendar/item-644/ | 404 | text/html |   |   | 2015-11-05 | 0 | 4 | 0 |   |
| /calendar/item-683/ | 404 | text/html |   |   | 2013-02-02 | 0 | 10 | 0 |   |
| /calendar/item-7/ | 404 | text/html |   |   | 2012-04-03 | 0 | 1 | 0 |   |
| /calendar/item-72/ | 404 | text/html |   |   | 2010-02-01 | 0 | 10 | 0 |   |
| /calendar/item-735/ | 404 | text/html |   |   | 2016-08-23 | 0 | 4 | 0 |   |
| /events/2012/blood-drive-missoula/ | 200 | text/html | Blood drive, Missoula | events | 2012-03-12 | 29587 | 4 | 0 |   |
| /events/2012/board-meeting-ovando/ | 200 | text/html | Board meeting, Ovando | events | 2012-08-17 | 27492 | 1 | 0 |   |
| /events/2012/board-meeting-potomac/ | 200 | text/html | Board meeting, Potomac | events | 2012-09-23 | 39344 | 19 | 0 |   |
| /events/2012/budget-hearing-missoula/ | 200 | text/html | Budget hearing, Missoula | events | 2012-05-14 | 40347 | 5 | 1 |   |
| /events/2012/budget-hearing-ovando/ | 200 | text/html | Budget hearing, Ovando | events | 2012-08-18 | 29265 | 5 | 1 |   |
| /events/2012/budget-hearing-seeley-lake/ | 200 | text/html | Budget hearing, Seeley Lake | events | 2012-05-22 | 30270 | 3 | 1 |   |
| /events/2012/heat-pump-workshop-clinton/ | 200 | text/html | Heat pump workshop, Clinton | events | 2012-10-18 | 42850 | 2 | 0 |   |
| /events/2012/heat-pump-workshop-drummond/ | 200 | text/html | Heat pump workshop, Drummond | events | 2012-06-16 | 46969 | 4 | 1 |   |
| /events/2012/member-supper-seeley-lake/ | 200 | text/html | Member supper, Seeley Lake | events | 2012-06-03 | 20548 | 6 | 1 |   |
| /events/2012/open-house-missoula/ | 200 | text/html | Open house, Missoula | events | 2012-04-20 | 43009 | 4 | 0 |   |
| /events/2012/safety-demo-missoula/ | 200 | text/html | Safety demo, Missoula | events | 2012-04-24 | 44350 | 9 | 0 |   |
| /events/2012/safety-demo-seeley-lake/ | 200 | text/html | Safety demo, Seeley Lake | events | 2012-04-01 | 55549 | 4 | 1 |   |
| /events/2012/tree-giveaway-drummond/ | 200 | text/html | Tree giveaway, Drummond | events | 2012-08-14 | 46824 | 8 | 0 |   |
| /events/2012/tree-giveaway-potomac/ | 200 | text/html | Tree giveaway, Potomac | events | 2012-12-08 | 42956 | 4 | 1 |   |
| /events/2013/blood-drive-missoula/ | 200 | text/html | Blood drive, Missoula | events | 2013-07-26 | 49757 | 3 | 0 |   |
| /events/2013/budget-hearing-clinton/ | 200 | text/html | Budget hearing, Clinton | events | 2013-05-14 | 49505 | 2 | 0 |   |
| /events/2013/budget-hearing-ovando/ | 200 | text/html | Budget hearing, Ovando | events | 2013-02-08 | 28832 | 19 | 0 |   |
| /events/2013/open-house-potomac/ | 200 | text/html | Open house, Potomac | events | 2013-08-27 | 33861 | 20 | 0 |   |
| /events/2013/safety-demo-drummond/ | 200 | text/html | Safety demo, Drummond | events | 2013-06-25 | 20766 | 1 | 0 |   |
| /events/2013/tree-giveaway-clinton/ | 200 | text/html | Tree giveaway, Clinton | events | 2013-04-01 | 23082 | 1 | 0 |   |
| /events/2013/tree-giveaway-ovando/ | 200 | text/html | Tree giveaway, Ovando | events | 2013-01-05 | 39752 | 2 | 0 |   |
| /events/2013/tree-giveaway-seeley-lake/ | 200 | text/html | Tree giveaway, Seeley Lake | events | 2013-12-09 | 35845 | 2 | 1 |   |

… (2,122 more rows in the original file)

**Sheet: traffic\_12mo**

| server\_log\_visits = one address + one browser string in 24 hours |   |   |   |   |
|---|---|---|---|---|
| month | ga4\_sessions | server\_log\_visits | automated\_share | gb\_out |
| 2025-06 | 27910 | 71840 | 0.41 | 170 |
| 2025-07 | 29440 | 74210 | 0.42 | 158 |
| 2025-08 | 28120 | 72950 | 0.43 | 162 |
| 2025-09 | 26870 | 70660 | 0.41 | 159 |
| 2025-10 | 27655 | 75120 | 0.44 | 171 |
| 2025-11 | 31020 | 81330 | 0.42 | 195 |
| 2025-12 | 34410 | 88470 | 0.4 | 196 |
| 2026-01 | 33870 | 86910 | 0.41 | 191 |
| 2026-02 | 47220 | 138640 | 0.29 | 321 |
| 2026-03 | 30190 | 82050 | 0.43 | 189 |
| 2026-04 | 28460 | 77380 | 0.44 | 183 |
| 2026-05 | 27230 | 73990 | 0.45 | 174 |

**Sheet: browsers**

| GA4, Jan 1 to May 17, 2026 |   |   |   |
|---|---|---|---|
| browser | os | device | share\_of\_sessions |
| Safari | iOS | phone | 0.448 |
| Chrome | Android | phone | 0.187 |
| Chrome | Windows | desktop | 0.141 |
| Safari | macOS | desktop | 0.069 |
| Edge | Windows | desktop | 0.061 |
| Safari | iPadOS | tablet | 0.038 |
| Samsung Internet | Android | phone | 0.027 |
| Firefox | Windows | desktop | 0.016 |
| Facebook in-app | iOS | phone | 0.006 |
| Other |   |   | 0.007 |

**Sheet: field\_speed**

| Chrome field data, real visitors, 28 days to May 17, 2026. js\_kb and page\_kb are transfer size, measured by hand. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| vendor | site | device | LCP\_s\_p75 | INP\_ms\_p75 | CLS\_p75 | TTFB\_s\_p75 | js\_kb | page\_kb | notes |
| (ours) | www.garnetrangeelectric.coop | phone | 5.9 | 410 | 0.31 | 2.2 | 1140 | 3920 | WordPress on WEB01 |
| (ours) | www.garnetrangeelectric.coop | desktop | 3.4 | 165 | 0.22 | 1.9 | 1140 | 3920 |   |
| Larkfield | Reference L-1 (water district) | phone | 2.1 | 148 | 0.04 | 0.5 | 165 | 890 |   |
| Larkfield | Reference L-1 (water district) | desktop | 1.3 | 60 | 0.02 | 0.4 | 165 | 890 |   |
| Larkfield | Reference L-2 (county library) | phone | 2.4 | 176 | 0.06 | 0.6 | 210 | 1120 |   |
| Larkfield | Reference L-2 (county library) | desktop | 1.4 | 71 | 0.03 | 0.4 | 210 | 1120 |   |
| Larkfield | Reference L-3 (credit union) | phone | 3.3 | 238 | 0.17 | 0.6 | 690 | 2480 | runs the AccessLayer toolbar and a home page slider |
| Larkfield | Reference L-3 (credit union) | desktop | 1.9 | 104 | 0.09 | 0.4 | 690 | 2480 |   |
| Tallgrass | Reference T-1 (electric co-op, NE) | phone | 4.2 | 342 | 0.21 | 1.1 | 1310 | 3350 |   |
| Tallgrass | Reference T-1 (electric co-op, NE) | desktop | 2.2 | 122 | 0.11 | 0.9 | 1310 | 3350 |   |
| Tallgrass | Reference T-2 (electric co-op, MT) | phone | 3.8 | 295 | 0.12 | 1 | 1270 | 3010 | the one Mark likes |
| Tallgrass | Reference T-2 (electric co-op, MT) | desktop | 2.1 | 118 | 0.08 | 0.9 | 1270 | 3010 |   |
| Tallgrass | Reference T-3 (gas utility, IA) | phone | 4.6 | 361 | 0.09 | 1.2 | 1390 | 3620 |   |
| Tallgrass | Reference T-3 (gas utility, IA) | desktop | 2.4 | 131 | 0.07 | 0.9 | 1390 | 3620 |   |
| Rattlesnake Creek | Reference R-1 (land trust) | phone | 1.4 | 92 | 0.01 | 0.2 | 48 | 520 |   |
| Rattlesnake Creek | Reference R-1 (land trust) | desktop | 0.8 | 41 | 0.01 | 0.2 | 48 | 520 |   |
| Rattlesnake Creek | Reference R-2 (transit agency) | phone | 1.7 | 110 | 0.03 | 0.2 | 71 | 610 |   |
| Rattlesnake Creek | Reference R-2 (transit agency) | desktop | 0.9 | 44 | 0.02 | 0.2 | 71 | 610 |   |
| Palouse &amp; Pine | Reference P-1 (ticketing) | phone | 2.3 | 388 | 0.05 | 0.7 | 960 | 1980 |   |
| Palouse &amp; Pine | Reference P-1 (ticketing) | desktop | 1.1 | 88 | 0.02 | 0.6 | 960 | 1980 |   |
| Palouse &amp; Pine | Reference P-2 (seed catalog) | phone | 2.8 | 274 | 0.08 | 0.9 | 880 | 2240 |   |
| Palouse &amp; Pine | Reference P-2 (seed catalog) | desktop | 1.2 | 79 | 0.03 | 0.6 | 880 | 2240 |   |

**Sheet: web\_tickets**

| Member Services tickets tagged 'website', Jan 1 to May 17, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| ticket | received | channel | category | device | member said |
| MS-26001 | 2026-01-01 07:13 | email | General | Android | Who do I call about a tree on the line? |
| MS-26005 | 2026-01-01 10:00 | phone | Sign-in | iPhone | Tried to pay on my phone four times, it keeps kicking me back to the sign in page. |
| MS-26008 | 2026-01-01 15:29 | phone | Sign-in | Windows, Chrome (incognito) | I sign in and it just shows me sign in again. Password is right, I reset it twice. |
| MS-26011 | 2026-01-02 14:03 | phone | Accessibility | Windows, Chrome | Grey text on the rates page is too light for me to read. |
| MS-26012 | 2026-01-03 17:05 | phone | Sign-in | iPhone | Autopay change never sticks because I get signed out the second I sign in. |
| MS-26017 | 2026-01-04 10:49 | phone | Accessibility | iPhone | Grey text on the rates page is too light for me to read. |
| MS-26018 | 2026-01-04 18:58 | web form | Documents | unknown | Easement form won't open. |
| MS-26021 | 2026-01-07 12:05 | web form | Rates | iPhone | Where is the irrigation rate sheet for 2026? |
| MS-26026 | 2026-01-07 17:12 | phone | Account | unknown | Need to add my wife to the account. |
| MS-26027 | 2026-01-08 08:01 | phone | Sign-in | iPhone | Can't get past login on the bill page. Works on my husband's Android. |
| MS-26030 | 2026-01-09 11:18 | email | Accessibility | iPhone | My screen reader says 'link link link' in the menu. |
| MS-26033 | 2026-01-10 11:08 | phone | General | Android | The slider moves before I can read it. |
| MS-26038 | 2026-01-12 10:17 | phone | Sign-in | iPad | Works at the library computer, not on my phone. |
| MS-26041 | 2026-01-13 18:09 | email | Rates | Windows, Chrome | Where is the irrigation rate sheet for 2026? |
| MS-26044 | 2026-01-13 20:43 | web form | Sign-in | iPhone | Keeps looping to login. Cleared cookies like your girl said, no change. |
| MS-26046 | 2026-01-14 11:29 | phone | Sign-in | iPhone | Tried to pay on my phone four times, it keeps kicking me back to the sign in page. |
| MS-26050 | 2026-01-14 13:57 | phone | Sign-in | iPhone | Can't get past login on the bill page. Works on my husband's Android. |
| MS-26051 | 2026-01-15 13:08 | email | Accessibility | Windows, Edge | Tabbing through the home page I can't see where I am. |
| MS-26056 | 2026-01-16 07:34 | web form | General | Windows, Edge | The slider moves before I can read it. |
| MS-26057 | 2026-01-16 12:01 | phone | Sign-in | iPhone | Works at the library computer, not on my phone. |
| MS-26062 | 2026-01-16 16:27 | email | Documents | Windows, Chrome | Easement form won't open. |
| MS-26064 | 2026-02-01 18:51 | phone | Rates | iPhone | Net metering page and the PDF show different dates. |
| MS-26067 | 2026-02-03 08:01 | web form | General | unknown | The slider moves before I can read it. |
| MS-26070 | 2026-02-05 10:57 | web form | Documents | Android | Looking for the March board minutes. |
| MS-26073 | 2026-02-05 11:05 | web form | Accessibility | unknown | Tabbing through the home page I can't see where I am. |
| MS-26075 | 2026-02-05 16:32 | phone | Rates | iPhone | Net metering page and the PDF show different dates. |
| MS-26079 | 2026-02-06 18:03 | email | Rates | Android | Net metering page and the PDF show different dates. |
| MS-26083 | 2026-02-07 14:18 | web form | Documents | Android | Easement form won't open. |
| MS-26086 | 2026-02-08 10:13 | phone | General | unknown | The slider moves before I can read it. |
| MS-26089 | 2026-02-09 18:06 | phone | Outage | Windows, Chrome | Took six tries to see the map and then it was an hour old. |
| MS-26090 | 2026-02-09 18:18 | phone | Outage | Android | Took six tries to see the map and then it was an hour old. |
| MS-26093 | 2026-02-09 18:21 | phone | Outage | iPhone | Map eats my data. We only have cell when the power is out. |
| MS-26096 | 2026-02-09 18:29 | Facebook | Outage | Windows, Chrome | Took six tries to see the map and then it was an hour old. |
| MS-26099 | 2026-02-09 19:03 | Facebook | Outage | unknown | Can't zoom the map on my phone to find our road. |
| MS-26104 | 2026-02-09 19:09 | phone | Outage | Android | Map eats my data. We only have cell when the power is out. |
| MS-26107 | 2026-02-09 19:11 | phone | Outage | iPhone | 503 service unavailable. Service unavailable is right! |
| MS-26108 | 2026-02-09 19:16 | phone | Outage | Android | I can't use the map with my screen reader. Is there a list anywhere? |
| MS-26111 | 2026-02-09 19:20 | phone | Outage | Android | 503 service unavailable. Service unavailable is right! |
| MS-26116 | 2026-02-09 19:31 | phone | Outage | unknown | I can't use the map with my screen reader. Is there a list anywhere? |
| MS-26119 | 2026-02-09 19:32 | phone | Outage | Android | Can't zoom the map on my phone to find our road. |
| MS-26121 | 2026-02-09 19:33 | phone | Outage | Windows, Chrome | 503 service unavailable. Service unavailable is right! |
| MS-26123 | 2026-02-09 19:35 | phone | Outage | Windows, Chrome | 503 service unavailable. Service unavailable is right! |
| MS-26127 | 2026-02-09 19:42 | phone | Outage | Windows, Chrome | I can't use the map with my screen reader. Is there a list anywhere? |
| MS-26129 | 2026-02-09 19:45 | Facebook | Outage | Android | Took six tries to see the map and then it was an hour old. |
| MS-26132 | 2026-02-09 19:46 | Facebook | Outage | unknown | I can't use the map with my screen reader. Is there a list anywhere? |
| MS-26137 | 2026-02-09 19:49 | phone | Outage | unknown | Can't zoom the map on my phone to find our road. |
| MS-26138 | 2026-02-09 19:50 | phone | Outage | Windows, Chrome | Map eats my data. We only have cell when the power is out. |
| MS-26141 | 2026-02-09 19:50 | phone | Outage | iPhone | Map eats my data. We only have cell when the power is out. |
| MS-26145 | 2026-02-09 19:53 | phone | Outage | Android | Took six tries to see the map and then it was an hour old. |
| MS-26147 | 2026-02-09 19:59 | Facebook | Outage | Android | Outage page never loads, just white. |
| MS-26150 | 2026-02-09 20:17 | phone | Outage | iPhone | Safari cannot find the server. Tried my neighbor's phone too. |
| MS-26155 | 2026-02-09 20:18 | phone | Outage | Android | Phone says it can't find the server for your website. |
| MS-26157 | 2026-02-09 20:18 | phone | Outage | Android | Phone says it can't find the server for your website. |
| MS-26160 | 2026-02-09 20:19 | phone | Outage | iPhone | Safari cannot find the server. Tried my neighbor's phone too. |
| MS-26163 | 2026-02-09 20:19 | phone | Outage | Android | Says this site can't be reached, DNS address could not be found. |
| MS-26167 | 2026-02-09 20:19 | phone | Outage | Android | 'Server can't be found' when I go to the outage page. Is the website gone? |
| MS-26170 | 2026-02-09 20:20 | phone | Outage | iPhone | Phone says it can't find the server for your website. |
| MS-26172 | 2026-02-09 20:24 | phone | Outage | Android | 'Server can't be found' when I go to the outage page. Is the website gone? |

… (91 more rows in the original file)

## storm\_2026-02-09\_traffic.xlsx

[Open the file](inputs/storm_2026-02-09_traffic.xlsx) · Excel workbook, 49 KB

**Sheet: web\_server**

| WEB01 access log, rolled up by minute. Page hits only, images and scripts left out. All times Mountain. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| minute | outage\_page\_hits | outage\_page\_200 | outage\_page\_5xx | other\_page\_hits | avg\_ms\_outage\_page | mb\_out |
| 2026-02-09 16:00 | 24 | 24 | 0 | 7 | 941 | 61.5 |
| 2026-02-09 16:01 | 23 | 23 | 0 | 6 | 1081 | 58.5 |
| 2026-02-09 16:02 | 23 | 23 | 0 | 4 | 949 | 56.8 |
| 2026-02-09 16:03 | 26 | 26 | 0 | 7 | 1000 | 66.5 |
| 2026-02-09 16:04 | 22 | 22 | 0 | 5 | 1132 | 55.7 |
| 2026-02-09 16:05 | 23 | 23 | 0 | 6 | 1176 | 58.2 |
| 2026-02-09 16:06 | 25 | 25 | 0 | 6 | 1196 | 62.7 |
| 2026-02-09 16:07 | 24 | 24 | 0 | 5 | 948 | 59.9 |
| 2026-02-09 16:08 | 23 | 23 | 0 | 4 | 1106 | 56.7 |
| 2026-02-09 16:09 | 23 | 23 | 0 | 4 | 1185 | 57.3 |
| 2026-02-09 16:10 | 25 | 25 | 0 | 4 | 1039 | 61.3 |
| 2026-02-09 16:11 | 24 | 24 | 0 | 6 | 990 | 60.6 |
| 2026-02-09 16:12 | 24 | 24 | 0 | 6 | 1102 | 60.7 |
| 2026-02-09 16:13 | 25 | 25 | 0 | 5 | 1072 | 62.2 |
| 2026-02-09 16:14 | 24 | 24 | 0 | 6 | 1193 | 61 |
| 2026-02-09 16:15 | 26 | 26 | 0 | 7 | 1079 | 66.2 |
| 2026-02-09 16:16 | 25 | 25 | 0 | 7 | 1017 | 63.5 |
| 2026-02-09 16:17 | 28 | 28 | 0 | 5 | 1229 | 69.5 |
| 2026-02-09 16:18 | 26 | 26 | 0 | 4 | 1107 | 63.4 |
| 2026-02-09 16:19 | 28 | 28 | 0 | 6 | 1116 | 70.5 |
| 2026-02-09 16:20 | 27 | 27 | 0 | 5 | 1058 | 67 |
| 2026-02-09 16:21 | 27 | 27 | 0 | 6 | 1013 | 67.4 |
| 2026-02-09 16:22 | 27 | 27 | 0 | 7 | 1027 | 68.2 |
| 2026-02-09 16:23 | 26 | 26 | 0 | 6 | 1041 | 65.2 |
| 2026-02-09 16:24 | 26 | 26 | 0 | 7 | 1112 | 66.4 |
| 2026-02-09 16:25 | 27 | 27 | 0 | 7 | 974 | 68.3 |
| 2026-02-09 16:26 | 29 | 29 | 0 | 6 | 1144 | 72.4 |
| 2026-02-09 16:27 | 28 | 28 | 0 | 6 | 1078 | 70 |
| 2026-02-09 16:28 | 26 | 26 | 0 | 5 | 965 | 64.6 |
| 2026-02-09 16:29 | 28 | 28 | 0 | 7 | 973 | 71 |
| 2026-02-09 16:30 | 26 | 26 | 0 | 6 | 951 | 65.2 |
| 2026-02-09 16:31 | 26 | 26 | 0 | 6 | 1122 | 65 |
| 2026-02-09 16:32 | 30 | 30 | 0 | 6 | 1224 | 74.1 |
| 2026-02-09 16:33 | 29 | 29 | 0 | 5 | 1096 | 71.6 |
| 2026-02-09 16:34 | 32 | 32 | 0 | 8 | 1042 | 80.4 |
| 2026-02-09 16:35 | 27 | 27 | 0 | 5 | 1044 | 67.2 |
| 2026-02-09 16:36 | 29 | 29 | 0 | 6 | 1207 | 72 |
| 2026-02-09 16:37 | 29 | 29 | 0 | 6 | 1005 | 72.1 |
| 2026-02-09 16:38 | 30 | 30 | 0 | 7 | 1036 | 75.4 |
| 2026-02-09 16:39 | 29 | 29 | 0 | 8 | 1244 | 73.6 |
| 2026-02-09 16:40 | 31 | 31 | 0 | 8 | 1119 | 78.3 |
| 2026-02-09 16:41 | 28 | 28 | 0 | 7 | 1112 | 70.8 |
| 2026-02-09 16:42 | 30 | 30 | 0 | 7 | 1005 | 75.6 |
| 2026-02-09 16:43 | 32 | 32 | 0 | 9 | 1077 | 81.8 |
| 2026-02-09 16:44 | 31 | 31 | 0 | 7 | 1107 | 78.2 |
| 2026-02-09 16:45 | 32 | 32 | 0 | 7 | 1235 | 79.6 |
| 2026-02-09 16:46 | 32 | 32 | 0 | 9 | 1012 | 81.7 |
| 2026-02-09 16:47 | 28 | 28 | 0 | 6 | 1016 | 70.3 |
| 2026-02-09 16:48 | 31 | 31 | 0 | 6 | 1180 | 77.1 |
| 2026-02-09 16:49 | 31 | 31 | 0 | 8 | 1058 | 78.7 |
| 2026-02-09 16:50 | 30 | 30 | 0 | 8 | 1076 | 76.6 |
| 2026-02-09 16:51 | 35 | 35 | 0 | 9 | 1274 | 88.3 |
| 2026-02-09 16:52 | 39 | 39 | 0 | 9 | 1119 | 98 |
| 2026-02-09 16:53 | 40 | 40 | 0 | 7 | 1183 | 98.7 |
| 2026-02-09 16:54 | 43 | 43 | 0 | 10 | 1153 | 108 |
| 2026-02-09 16:55 | 42 | 42 | 0 | 7 | 1131 | 103.2 |
| 2026-02-09 16:56 | 52 | 52 | 0 | 15 | 1121 | 132.3 |
| 2026-02-09 16:57 | 52 | 52 | 0 | 10 | 1173 | 128.9 |

… (542 more rows in the original file)

**Sheet: firewall\_443**

| Edge firewall, port 443 to 198.51.100.20 only, outside sources only. uniq\_src = distinct source addresses in the minute. |   |   |   |   |   |
|---|---|---|---|---|---|
| minute | wan | uniq\_src\_attempting | uniq\_src\_established | syn\_dropped | sessions\_open |
| 2026-02-09 16:00 | up | 22 | 22 | 0 | 22 |
| 2026-02-09 16:01 | up | 21 | 21 | 0 | 23 |
| 2026-02-09 16:02 | up | 23 | 23 | 0 | 32 |
| 2026-02-09 16:03 | up | 23 | 23 | 0 | 34 |
| 2026-02-09 16:04 | up | 22 | 22 | 0 | 21 |
| 2026-02-09 16:05 | up | 22 | 22 | 0 | 30 |
| 2026-02-09 16:06 | up | 22 | 22 | 0 | 33 |
| 2026-02-09 16:07 | up | 22 | 22 | 0 | 29 |
| 2026-02-09 16:08 | up | 23 | 23 | 0 | 29 |
| 2026-02-09 16:09 | up | 23 | 23 | 0 | 31 |
| 2026-02-09 16:10 | up | 23 | 23 | 0 | 23 |
| 2026-02-09 16:11 | up | 23 | 23 | 0 | 28 |
| 2026-02-09 16:12 | up | 23 | 23 | 0 | 31 |
| 2026-02-09 16:13 | up | 24 | 24 | 0 | 29 |
| 2026-02-09 16:14 | up | 23 | 23 | 0 | 27 |
| 2026-02-09 16:15 | up | 24 | 24 | 0 | 29 |
| 2026-02-09 16:16 | up | 25 | 25 | 0 | 24 |
| 2026-02-09 16:17 | up | 25 | 25 | 0 | 29 |
| 2026-02-09 16:18 | up | 25 | 25 | 0 | 32 |
| 2026-02-09 16:19 | up | 25 | 25 | 0 | 30 |
| 2026-02-09 16:20 | up | 25 | 25 | 0 | 28 |
| 2026-02-09 16:21 | up | 24 | 24 | 0 | 34 |
| 2026-02-09 16:22 | up | 24 | 24 | 0 | 28 |
| 2026-02-09 16:23 | up | 26 | 26 | 0 | 29 |
| 2026-02-09 16:24 | up | 26 | 26 | 0 | 33 |
| 2026-02-09 16:25 | up | 25 | 25 | 0 | 30 |
| 2026-02-09 16:26 | up | 27 | 27 | 0 | 36 |
| 2026-02-09 16:27 | up | 25 | 25 | 0 | 31 |
| 2026-02-09 16:28 | up | 25 | 25 | 0 | 29 |
| 2026-02-09 16:29 | up | 26 | 26 | 0 | 35 |
| 2026-02-09 16:30 | up | 26 | 26 | 0 | 31 |
| 2026-02-09 16:31 | up | 26 | 26 | 0 | 25 |
| 2026-02-09 16:32 | up | 27 | 27 | 0 | 26 |
| 2026-02-09 16:33 | up | 27 | 27 | 0 | 38 |
| 2026-02-09 16:34 | up | 28 | 28 | 0 | 30 |
| 2026-02-09 16:35 | up | 27 | 27 | 0 | 37 |
| 2026-02-09 16:36 | up | 29 | 29 | 0 | 32 |
| 2026-02-09 16:37 | up | 28 | 28 | 0 | 36 |
| 2026-02-09 16:38 | up | 29 | 29 | 0 | 32 |
| 2026-02-09 16:39 | up | 26 | 26 | 0 | 36 |
| 2026-02-09 16:40 | up | 29 | 29 | 0 | 38 |
| 2026-02-09 16:41 | up | 28 | 28 | 0 | 39 |
| 2026-02-09 16:42 | up | 28 | 28 | 0 | 33 |
| 2026-02-09 16:43 | up | 29 | 29 | 0 | 31 |
| 2026-02-09 16:44 | up | 29 | 29 | 0 | 36 |
| 2026-02-09 16:45 | up | 29 | 29 | 0 | 28 |
| 2026-02-09 16:46 | up | 29 | 29 | 0 | 38 |
| 2026-02-09 16:47 | up | 28 | 28 | 0 | 36 |
| 2026-02-09 16:48 | up | 29 | 29 | 0 | 37 |
| 2026-02-09 16:49 | up | 29 | 29 | 0 | 37 |
| 2026-02-09 16:50 | up | 29 | 29 | 0 | 32 |
| 2026-02-09 16:51 | up | 33 | 33 | 0 | 41 |
| 2026-02-09 16:52 | up | 34 | 34 | 0 | 35 |
| 2026-02-09 16:53 | up | 36 | 36 | 0 | 46 |
| 2026-02-09 16:54 | up | 40 | 40 | 0 | 45 |
| 2026-02-09 16:55 | up | 42 | 42 | 0 | 42 |
| 2026-02-09 16:56 | up | 47 | 47 | 0 | 53 |
| 2026-02-09 16:57 | up | 49 | 49 | 0 | 54 |

… (542 more rows in the original file)

**Sheet: event\_log**

| Storm of Feb 9 to 10, 2026. Merged from dispatch, IT and phones. RB 3/3/26 |   |   |
|---|---|---|
| time | who | entry |
| 16:20 | Dispatch | NWS high wind warning in effect for Missoula, Powell and Granite counties. Second dispatcher called in. |
| 17:05 | Dispatch | Feeder 412 (Nine Mile) locked out. 640 meters. |
| 17:22 | Dispatch | Potomac sub, two feeders out. Running total 1,910 meters. |
| 17:40 | Member Services | Phone queue 34 deep. Overflow to the answering service. |
| 18:05 | Communications | First Facebook post, points people to the outage page. |
| 18:31 | IT | WEB01 CPU pinned at 100%. Outage page taking 5 to 8 seconds. |
| 18:38 | IT | Restarted PHP. Better for about two minutes. |
| 18:44 | IT | Edge firewall at licensed session limit (600). Dropping new sessions to .20. License upgrade needs a purchase order. |
| 18:52 | Communications | Samuel tried to put a banner on the home page. WordPress admin timed out three times. Gave up 19:10. |
| 19:26 | Facilities | HQ lost utility power. Generator picked up in 14 seconds. Server room fine. |
| 19:40 | Dispatch | 5,870 meters out. |
| 20:06 | Dispatch | Peak of the event: 9,310 meters out, 143 incidents. |
| 20:11 | IT | Carrier hut on the east side lost its batteries. HQ internet circuit down, 198.51.100.0/27 dark. Backup circuit is in the same hut. |
| 20:14 | Dispatch | Dispatch working OMS on the local network, everything else on phone hotspots from the truck bay. |
| 20:20 | IT | Remote staff report www, email, VPN and webmail login all unreachable. |
| 20:31 | Dispatch | Crews report they can reach nothing of ours from the field. Jason posting from his own phone. |
| 20:58 | IT | Circuit restored on carrier generator. Traffic back at once. |
| 21:10 | Member Services | Batch of delayed member email arrives, about 60 messages. |
| 21:45 | Dispatch | 6,120 meters out. |
| 22:30 | IT | Site usable again, still slow. |
| 23:15 | Dispatch | 2,480 meters out. Crews on rest rotation from midnight. |
| 01:30 | IT | Web server back to normal load. |
| 06:40 | Dispatch | 211 meters out, all single services. |

**Sheet: ga4\_daily**

| Google Analytics export, property GREC-www |   |   |   |   |
|---|---|---|---|---|
| date | users | sessions | page\_views | engagement\_rate |
| 2026-02-01 | 584 | 689 | 1109 | 0.49 |
| 2026-02-02 | 608 | 717 | 1155 | 0.58 |
| 2026-02-03 | 559 | 659 | 1062 | 0.48 |
| 2026-02-04 | 686 | 809 | 1303 | 0.47 |
| 2026-02-05 | 552 | 651 | 1048 | 0.53 |
| 2026-02-06 | 747 | 881 | 1419 | 0.5 |
| 2026-02-07 | 652 | 769 | 1238 | 0.56 |
| 2026-02-08 | 612 | 722 | 1162 | 0.49 |
| 2026-02-09 | 4118 | 4859 | 7824 | 0.21 |
| 2026-02-10 | 2874 | 3391 | 5460 | 0.21 |
| 2026-02-11 | 1090 | 1286 | 2071 | 0.48 |
| 2026-02-12 | 760 | 896 | 1444 | 0.56 |
| 2026-02-13 | 637 | 751 | 1210 | 0.53 |
| 2026-02-14 | 611 | 720 | 1160 | 0.55 |
| 2026-02-15 | 663 | 782 | 1259 | 0.52 |
| 2026-02-16 | 559 | 659 | 1062 | 0.52 |
| 2026-02-17 | 576 | 679 | 1094 | 0.54 |
| 2026-02-18 | 652 | 769 | 1238 | 0.52 |
| 2026-02-19 | 618 | 729 | 1174 | 0.49 |

## website\_requirements\_v3.docx

[Open the file](inputs/website_requirements_v3.docx) · Word document, 38 KB

Version 3, May 28, 2026. Agreed by the website steering group: Lorraine Pierce (chair), Hassan Dunn, Ravi Banks, Josiah Morris, Jason Ray, Sergio Gordon. Copy to Mark Edwards.

#### 1. Background

The website runs on WEB01, a server in the headquarters building. The warranty ends November 30, 2026 and will not be renewed. The site runs WordPress with 41 plugins on PHP 7.4. We asked four firms for proposals in April and all four replied. We are choosing how the next site is built, hosted and connected. Visual design comes afterwards.

We may order all or part of any proposal, and from more than one firm.

#### 2. Must-haves

| **No.** | **Requirement**                                                                                                                                                                                                         |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1      | The outage page carries three times the busiest minute of the February 9 storm. Members can reach it when headquarters has no power or no internet.                                                                     |
| M2      | While headquarters is online, what a member sees on an open outage page is never more than five minutes behind the outage system. While headquarters is offline, the page shows the last good information and its time. |
| M3      | The dispatcher on shift can put a warning on every page of the website, at any hour and from anywhere, and have it showing within three minutes.                                                                        |
| M4      | On phones, the site passes Google's Core Web Vitals for real visitors.                                                                                                                                                  |
| M5      | Members can sign in and pay on any current phone or computer browser.                                                                                                                                                   |
| M6      | WCAG 2.1 AA throughout. Outage information can be used without the map.                                                                                                                                                 |
| M7      | Three editors publish without help and without code.                                                                                                                                                                    |
| M8      | Every address that works today leads to the right content on the new site. This includes documents.                                                                                                                     |
| M9      | First twelve months no more than \$75,000, one-time and yearly costs together. No more than \$21,000 in any later year.                                                                                                 |
| M10     | In service by October 15, 2026, the start of the winter storm season.                                                                                                                                                   |
| M11     | Meets IT-07 (see section 6).                                                                                                                                                                                            |

#### 3. How we decide

A proposal that misses a must-have as quoted can be repaired with anything one of the firms has priced, anything else priced in the papers, or anything we already have. Cost and schedule the repaired version. If it cannot be repaired inside M9 and M10 it is out. Score it anyway so the board can see where it stood.

Score each option from 0 to 5 on the seven measures below. 5 is as good as we could hope for, 3 is sound, 1 is poor, 0 is not usable.

| **Measure**         | **Weight** | **What we are looking at**                                                 |
|---------------------|------------|----------------------------------------------------------------------------|
| Storm night         | 25         | Load, what it depends on, freshness, warnings                              |
| Everyday use        | 20         | Speed on phones, accessibility, finding things                             |
| Publishing          | 15         | Effort for editors, preview, time to live                                  |
| Account and payment | 10         | Sign-in and payment on the browsers members use                            |
| Security and upkeep | 15         | Exposure, patching, what falls to our IT staff                             |
| Five-year cost      | 10         | 5 times the lowest five-year cost, divided by this option's five-year cost |
| Ease of leaving     | 5          | What we keep and what it costs to go                                       |

#### 4. Cost rules

Count from signature. Five years. Apply each firm's yearly increase. No discounting and no staff time. Montana has no sales tax. Leave the old server out of it.

The caps in M9 come from board resolution 2026-11. Going over either one means going back to the board. The next meeting after June is August 25.

#### 5. Calendar

| **Date**                            | **What**                                                                                                          |
|-------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| June 17                             | Board packet closes                                                                                               |
| June 23                             | Board meeting                                                                                                     |
| Ten business days after the meeting | Contract review, counted from June 24. Contracts are signed on the tenth day. The office is closed Friday July 3. |
| October 15                          | In service                                                                                                        |

#### 6. Extract from IT-07, Publishing and connection standard

4.1 Any system that can publish to the public in the cooperative's name uses staff single sign-on.

4.2 No connection from the internet into the cooperative network, except from fixed addresses on the IT list.

4.3 Keys to cooperative systems stay on cooperative equipment.

4.4 The IT and Security Manager may approve an exception in writing. An exception covers named accounts with a second factor, and is reviewed every 90 days.

#### 7. Would be nice

- Crew trucks on the outage map (Jason)

- Text alerts (Josiah)

- Rate calculator (Josiah)

- Everything from one firm (Mark)
