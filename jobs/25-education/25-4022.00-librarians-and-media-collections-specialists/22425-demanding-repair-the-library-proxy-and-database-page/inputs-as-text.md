# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## config.txt

[Open the file](inputs/config.txt) · text, 7 KB

```
# config.txt for libproxy.dequindresystems.com (EZproxy)
# Dequindre Systems Inc., Technical Library
# J. Harper  ext. 4417
#
# 2026-03-28 moved from tic-proxy (port 2048) to libproxy, single sign-on turned on
# 2026-03-29 Corvane added
# 2026-03-30 PlastiData cookie fix, Tollgate Restricted added
# 2026-03-31 Tollgate tidied up
#
# Restart EZproxy after any change here.

Name libproxy.dequindresystems.com
LoginPort 80
LoginPortSSL 443
Option ProxyByHostname
Option HttpsHyphens
Option ForceHTTPSLogin
Option SafariCookiePatch

# ML = minutes a session lives after last use, MS = sessions, MC = transfers, MV = virtual hosts
ML 120
MS 500
MC 300
MV 1500

LogFormat %h %l %u %t "%r" %s %b %{ezproxy-session}i
LogFile -strftime ezp%Y%m%d.log
LogSPU -strftime spu%Y%m.log %h %l %u %t "%U" %{ezproxy-spuaccess}i %{ezproxy-groups}i
Option LogSession
Audit Most
AuditPurge 30

# Sign-on is SAML. Rules are in shibuser.txt. Owned by Identity (A. Delgado), do not edit here.
ShibbolethMetadata -EntityID=https://libproxy.dequindresystems.com/sp -File=idp-metadata.xml -Cert=2

# ---------------------------------------------------------------
# People in our buildings go straight to the supplier
# ---------------------------------------------------------------
E 10.0.0.0-10.255.255.255
E 198.51.100.16-198.51.100.31

# ---------------------------------------------------------------
# Employees, Halvorsen, contractors
# ---------------------------------------------------------------
Group Emp+Halv+Cont

# shop floor kiosks, no sign-in, for standards
A 10.40.8.0-10.40.8.255

T Northgate Standards
U https://www.northgatestandards.com/
HJ https://www.northgatestandards.com
HJ https://search.northgatestandards.com
HJ https://docs.northgatestandards.com
DJ northgatestandards.com

T Veritest Codes
U https://codes.veritest-standards.com/
HJ https://codes.veritest-standards.com
H https://static.veritest-standards.com

T RegsTrack
U https://www.regstrack-global.com/
HJ https://www.regstrack-global.com
HJ https://alerts.regstrack-global.com
DJ regstrack-global.com

T SpecHarbor
U https://portal.specharbor.com/
HJ https://portal.specharbor.com
HJ https://files.specharbor.com
DJ specharbor.com

T NVH Archive
U https://www.nvh-archive.org/
HJ https://www.nvh-archive.org
H https://audio.nvh-archive.org

# ---------------------------------------------------------------
# Employees only
# ---------------------------------------------------------------
Group Emp

T Veritest Methods+
U https://methods.veritest-standards.com/
HJ https://methods.veritest-standards.com
H https://static.veritest-standards.com

T Kestrel Conference Proceedings
U https://www.kestrelproceedings.org/
HJ https://www.kestrelproceedings.org
H https://papers.kestrelproceedings.org

T Docketry
U https://research.docketry-legal.com/home
HJ https://research.docketry-legal.com
DJ docketry-legal.com

T AlloyBase
U https://www.alloybase-materials.com/
HJ https://www.alloybase-materials.com
HJ https://curves.alloybase-materials.com
DJ alloybase-materials.com

T Meridian Journals
U https://www.meridianjournals.org/
HJ https://www.meridianjournals.org
HJ https://pdf.meridianjournals.org
DJ meridianjournals.org

T MarketRidge
U https://www.marketridge-data.com/
HJ https://www.marketridge-data.com
DJ marketridge-data.com

T Motorline Forecast
U https://dashboards.motorline-forecast.com/
HJ https://dashboards.motorline-forecast.com
HJ https://api.motorline-forecast.com
DJ motorline-forecast.com

T Halden Fatigue Suite (web)
U https://web.haldenfatigue.com/
HJ https://web.haldenfatigue.com

# ---------------------------------------------------------------
# Everybody
# ---------------------------------------------------------------
Group Emp+Halv+Cont+Jv

# 3/31 one DJ in place of fourteen H lines
T Tollgate Engineering Library
U https://www.tollgatelibrary.com/
HJ https://www.tollgatelibrary.com
DJ tollgatelibrary.com

T Brightwater Abstracts
U https://www.brightwaterabstracts.com/search
HJ https://www.brightwaterabstracts.com
DJ brightwaterabstracts.com

Option DomainCookieOnly
T Ostrander eBooks
U https://books.ostranderpell.com/
HJ https://books.ostranderpell.com
HJ https://reader.ostranderpell.com
DJ ostranderpell.com
Option Cookie

T HazSheet SDS
U https://www.hazsheet-sds.com/dequindre
HJ https://www.hazsheet-sds.com
DJ hazsheet-sds.com

T Great Lakes Business Archive
U https://www.glbusiness-archive.com/
HJ https://www.glbusiness-archive.com
H https://pages.glbusiness-archive.com

T TermBridge
U https://www.termbridge-lexicon.com/
HJ https://www.termbridge-lexicon.com
DJ termbridge-lexicon.com

# PlastiData support case 88213, 3/30: they need domain cookies only
Option DomainCookieOnly
T PlastiData
U https://www.plastidata-online.net/
HJ https://www.plastidata-online.net
HJ https://sheets.plastidata-online.net
DJ plastidata-online.net

# ---------------------------------------------------------------
# More materials and patents
# ---------------------------------------------------------------
Group Emp+Halv+Cont

T CoatFinder
U https://www.coatfinder-db.com/
HJ https://www.coatfinder-db.com
DJ coatfinder-db.com

Group Emp+Halv

T PatentLantern
U https://search.patentlantern.com/
HJ https://search.patentlantern.com
HJ https://images.patentlantern.com
DJ patentlantern.com

Group Emp+Halv+Jv

T EuroNorm Direct
U https://www.euronorm-direct.eu/
HJ https://www.euronorm-direct.eu
DJ euronorm-direct.eu

Group Emp

T TriboDesk
U https://app.tribodesk.com/
HJ https://app.tribodesk.com
H https://cdn.tribodesk.com

T TierSight
U https://app.tiersight-risk.com/
HJ https://app.tiersight-risk.com
DJ tiersight-risk.com

# ---------------------------------------------------------------
# Employees and Halvorsen. Auburn Hills range added 1/12
# ---------------------------------------------------------------
Group Emp+Halv
E 10.60.0.0-10.60.255.255

T Larkfield Science
U http://www.larkfieldscience.com/
H www.larkfieldscience.com
H media.larkfieldscience.com

Option DomainCookieOnly
T Mobility Engineers Digital Library
U https://digital.mobilityengineers.org/
HJ https://digital.mobilityengineers.org
HJ https://papers.mobilityengineers.org
DJ mobilityengineers.org
Option Cookie

T Polymer Review Online
U https://www.polymerreview-online.com/
HJ https://www.polymerreview-online.com
DJ polymerreview-online.com

T ErgoBase
U https://www.ergobase-data.org/
HJ https://www.ergobase-data.org
DJ ergobase-data.org

T Benchwise Video Training
U https://learn.benchwise-video.com/
HJ https://learn.benchwise-video.com
HJ https://stream.benchwise-video.com
DJ benchwise-video.com

# ---------------------------------------------------------------
# Odds and ends
# ---------------------------------------------------------------
# benchmarking agency team asked for this, Sterling Hts 3/27
Group Emp+Cont

T Teardown Atlas
U https://www.teardown-atlas.com/
HJ https://www.teardown-atlas.com
HJ https://photos.teardown-atlas.com
DJ teardown-atlas.com

# on site was failing after the cutover, so through here for now
Group Emp+Halv+Cont

T Corvane Crash Data
U https://data.corvanesafety.org/
HJ https://data.corvanesafety.org
DJ corvanesafety.org

# Export Compliance cleared list only
Group Export

T Tollgate Restricted Reports
U https://restricted.tollgatelibrary.com/
HJ https://restricted.tollgatelibrary.com

# end
```

## database\_agreements.xlsx

[Open the file](inputs/database_agreements.xlsx) · Excel workbook, 13 KB

**Sheet: Agreements**

| Technical Library, database agreements |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Licensee: Dequindre Systems Inc. Wording in columns H and I is copied from the signed agreements. Last updated 10 April 2026, L. Richards. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agreement | Database | Supplier | What it is | Address | Start | End | Who may use it (Authorized Users) | Where and how | At one time | Our addresses on file with supplier | Notice of use outside the agreement | Annual fee (USD) | Contact here | Notes | Sessions Jan-Mar 2026 |
| TL-0104 | Northgate Standards | Northgate Standards Corp. | Full text of national and industry standards: fasteners, welding, test methods, quality systems. PDFs are copy-protected. | https://www.northgatestandards.com/ | 2025-07-01 | 2027-06-30 | Employees and contract personnel of Licensee and of any entity in which Licensee holds more than fifty percent (50%) of the voting interest, from time to time. | On site, and remotely through Licensee's authenticated proxy or VPN. Walk-up use at shared terminals inside Licensee's plants is permitted without individual sign-in. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 148200 | L. Richards | Protected PDFs open in Acrobat with the LockLeaf plug-in. See J. Harper's handover. | 9412 |
| TL-0111 | Veritest Codes | Veritest Publishing | Pressure, electrical and vehicle component codes, current and superseded editions. | https://codes.veritest-standards.com/ | 2026-01-01 | 2026-12-31 | Personnel of Licensee and its majority-owned subsidiaries (over 50%), including those joining the group during the term. 'Personnel' includes temporary and agency workers. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 61350 | L. Richards | Platform move April 2026, see supplier's email. | 3120 |
| TL-0112 | Veritest Methods+ | Veritest Publishing | Step-by-step laboratory test methods with worked data sets and acceptance limits. | https://methods.veritest-standards.com/ | 2026-01-01 | 2026-12-31 | Regular employees of Licensee only. Subsidiaries may be added by written amendment. Agency, temporary and contract workers are excluded. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 44800 | L. Richards | Platform move April 2026, see supplier's email. | 1044 |
| TL-0117 | RegsTrack | RegsTrack Global Ltd. | Vehicle safety and emissions regulations for 62 countries, with change alerts and comparison tables. | https://www.regstrack-global.com/ | 2025-10-01 | 2026-09-30 | Employees and contract personnel of Licensee and its Affiliates. 'Affiliate' means any entity in which Licensee holds fifty percent (50%) or more of the equity. | On site, and remotely through Licensee's authenticated proxy or VPN. Every user must be individually signed in. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 38900 | L. Richards |   | 2871 |
| TL-0119 | EuroNorm Direct | Nordhaus Verlag | European harmonised standards in English and German. | https://www.euronorm-direct.eu/ | 2025-05-01 | 2026-10-31 | Employees of Licensee and of companies it controls. A company is controlled where Licensee owns a majority of its shares. Contractors are not Authorised Users. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 27400 | L. Richards |   | 688 |
| TL-0123 | SpecHarbor | SpecHarbor LLC | Customer engineering specifications and supplier quality manuals from 14 vehicle makers. | https://portal.specharbor.com/ | 2025-09-01 | 2026-08-31 | Licensee's employees, and contract staff working under Licensee's direction. No subsidiary or affiliate is included until added by signed amendment. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 52600 | L. Richards | Vehicle makers audit this one. | 4406 |
| TL-0130 | Tollgate Engineering Library | Tollgate Information Services | Engineering journals, handbooks and technical reports. The broadest general engineering source we have. | https://www.tollgatelibrary.com/ | 2025-01-01 | 2027-12-31 | All employees and contingent workers of Licensee and Affiliates, an Affiliate being any entity at least half owned by Licensee. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 211700 | L. Richards |   | 11236 |
| TL-0131 | Tollgate Restricted Reports | Tollgate Information Services | TR-E series technical reports subject to U.S. export controls (EAR). | https://restricted.tollgatelibrary.com/ | 2025-01-01 | 2027-12-31 | Only individuals cleared by Licensee's Export Compliance office and recorded on its access list. | On site, and remotely through Licensee's authenticated proxy or VPN. Licensee must restrict access to cleared individuals. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 2 business days of becoming aware | 18500 | L. Richards | Export Compliance keeps the cleared list. Clearance arrives in the sign-in as Export. | 212 |
| TL-0134 | Meridian Journals | Meridian Scholarly Society | Peer-reviewed journals in mechanical engineering, controls and batteries. Full text 1997 to date. | https://www.meridianjournals.org/ | 2026-01-01 | 2026-12-31 | Employees of Licensee. Subsidiaries join on signed amendment. Agency and contract workers excluded. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 97300 | L. Richards |   | 5093 |
| TL-0135 | Larkfield Science | Larkfield Press | Journals in chemistry, thermal science and electrochemistry. Full text 2005 to date. | http://www.larkfieldscience.com/ | 2025-07-01 | 2026-06-30 | Employees of Licensee, and employees of those subsidiaries named in an executed amendment. No contractors. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 118450 | L. Richards |   | 4120 |
| TL-0138 | Mobility Engineers Digital Library | Association of Mobility Engineers | Technical papers, recommended practices and conference papers on vehicles and powertrains. | https://digital.mobilityengineers.org/ | 2026-01-01 | 2026-12-31 | Employees, temporary staff and contract engineers of Licensee and any company more than 50% owned by it. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 89900 | L. Richards |   | 10188 |
| TL-0140 | Kestrel Conference Proceedings | Kestrel Institute | Proceedings of 40 engineering conferences a year, 1988 to date. | https://www.kestrelproceedings.org/ | 2025-06-01 | 2026-05-31 | Employees of the Licensee company. This license does not extend to parents, subsidiaries, joint ventures or contractors. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 33100 | L. Richards |   | 1460 |
| TL-0142 | Brightwater Abstracts | Brightwater Indexing | Index to 11 million engineering papers, reports and patents. Finds what exists; links to full text elsewhere. | https://www.brightwaterabstracts.com/search | 2025-11-01 | 2026-10-31 | Employees and contract workers of Licensee and any company in which its ownership interest is 50% or greater. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 41200 | L. Richards |   | 3977 |
| TL-0145 | Ostrander eBooks | Ostrander &amp; Pell | Engineering textbooks and handbooks, 6,200 titles, readable online. | https://books.ostranderpell.com/ | 2026-02-01 | 2027-01-31 | Staff (employed or contracted) of Licensee and of any company of which it owns not less than 50%. | On site, and remotely through Licensee's authenticated proxy or VPN. | 3 readers per title | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 29750 | L. Richards |   | 2235 |
| TL-0147 | Polymer Review Online | Harcastle Technical | Review articles and trade literature on plastics, foams and elastomers. | https://www.polymerreview-online.com/ | 2025-08-01 | 2026-07-31 | Licensee's own employees. Additional group companies by amendment. Contractors excluded. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 14300 | L. Richards |   | 907 |
| TL-0149 | NVH Archive | Acoustic Data Cooperative | Noise, vibration and harshness test papers and sound files. | https://www.nvh-archive.org/ | 2025-12-01 | 2026-11-30 | Member company's employees and the contractors it engages. Member company means the signing entity only. Subsidiaries and affiliates hold their own membership. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 12800 | L. Richards |   | 1312 |
| TL-0152 | AlloyBase | AlloyBase Inc. | Properties of 48,000 metals and alloys, with stress-strain curves and cross-reference by grade. | https://www.alloybase-materials.com/ | 2025-10-15 | 2026-10-14 | Employees of Licensee at any location. Employees of subsidiaries may be added by amendment and additional fee. Contractors may not use the Service. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 73600 | L. Richards | Includes the CAD connector. See J. Harper's handover. | 5561 |
| TL-0153 | PlastiData | PlastiData BV | Processing and mechanical data for 31,000 plastics and foams, with supplier contacts. | https://www.plastidata-online.net/ | 2025-06-15 | 2026-06-14 | Employees and contract personnel of Licensee and of entities of which it owns more than half. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 36400 | L. Richards |   | 2904 |
| TL-0155 | TriboDesk | Lubricity Partners | Friction, wear and lubricant data with a pairing calculator. | https://app.tribodesk.com/ | 2026-03-01 | 2027-02-28 | Direct employees of Licensee. No affiliates. No contractors. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 16900 | L. Richards |   | 733 |
| TL-0156 | CoatFinder | Surface Data Group | Coatings, platings and paint systems, searchable by substrate and salt-spray hours. | https://www.coatfinder-db.com/ | 2025-09-15 | 2026-09-14 | Licensee and majority-owned companies (more than 50%): employees, temporaries and contractors. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 19900 | L. Richards |   | 1688 |
| TL-0158 | Halden Fatigue Suite | Halden Durability AS | Fatigue-life curves and durability calculations. Web version and desktop program. | https://web.haldenfatigue.com/ | 2025-11-15 | 2026-11-14 | Employees of Licensee only. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 31000 | L. Richards | Desktop program checks its license at lic.haldenfatigue.com, either by network address or by named-user key. Keys are free to us and issued in 1 business day on a list of names. | 410 |
| TL-0161 | PatentLantern | Lantern IP Analytics | Patents and applications from 105 offices, with families, citations and legal status. | https://search.patentlantern.com/ | 2026-01-15 | 2027-01-14 | Employees of Licensee and its wholly owned subsidiaries, present and future. Contractors are excluded. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 66700 | L. Richards |   | 2090 |
| TL-0163 | Docketry | Docketry Legal Research | U.S. court decisions, product-liability dockets and filings. | https://research.docketry-legal.com/home | 2025-07-15 | 2026-07-14 | Employees of Licensee only. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.12 | Within 10 business days of becoming aware | 24100 | L. Richards |   | 377 |
| TL-0166 | Corvane Crash Data | Corvane Safety Institute | Instrumented crash-test results: sensor traces, film and injury measures for 9,400 tests. | https://data.corvanesafety.org/ | 2025-12-15 | 2026-12-14 | Any individual while physically present at a facility in the United States owned or leased by Licensee or by a wholly owned subsidiary of Licensee. | On premises only, from Licensee's registered building addresses. Access through a proxy server, VPN or any other remote means is not permitted. | Unlimited | 198.51.100.16-31; 198.51.100.40 (added online 3/29, JH) | Within 5 business days of becoming aware | 84000 | L. Richards |   | 1276 |
| TL-0168 | Teardown Atlas | Atlas Benchmark GmbH | Competitor vehicle teardowns: part photographs, weights, costs and materials. | https://www.teardown-atlas.com/ | 2026-01-01 | 2026-12-31 | Licensee's employees bound by the confidentiality terms in Schedule 2. Joint ventures, subsidiaries and third parties, including contract and agency workers, may not view the Content. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 129500 | L. Richards |   | 3349 |
| TL-0171 | HazSheet SDS | HazSheet Safety Data | Safety data sheets for every chemical on our plant inventories. | https://www.hazsheet-sds.com/dequindre | 2025-04-01 | 2028-03-31 | Any person working at a site of Licensee or of any entity it owns 50% or more of, whatever their employer. | On site and remote. Shared, unattended terminals without individual sign-in are permitted. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 22300 | Plant EHS / L. Richards |   | 8140 |
| TL-0174 | ErgoBase | Human Factors Data Trust | Body measurements, reach and posture data for seat and workstation design. | https://www.ergobase-data.org/ | 2025-10-01 | 2026-09-30 | Regular employees of Licensee and of any Affiliate, meaning an entity in which Licensee has a 50% or larger stake. Agency and contract workers are not included. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 17600 | L. Richards |   | 1501 |
| TL-0177 | Motorline Forecast | Motorline Research | Vehicle production forecasts by plant, platform and region, monthly. | https://dashboards.motorline-forecast.com/ | 2026-01-01 | 2026-12-31 | Employees of Licensee only. | On site, and remotely through Licensee's authenticated proxy or VPN. | 10 at once | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 156000 | R. Cook's office / L. Richards |   | 2688 |
| TL-0178 | MarketRidge | MarketRidge Data | Company profiles, market sizes and industry reports. | https://www.marketridge-data.com/ | 2025-08-15 | 2026-08-14 | Employees of Licensee. Subsidiaries on signed amendment. No contractors. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.12 | Within 10 business days of becoming aware | 47500 | L. Richards |   | 1190 |
| TL-0179 | TierSight | TierSight Analytics | Supplier financial-risk scores and tier-2 mapping. | https://app.tiersight-risk.com/ | 2025-04-01 | 2026-03-31 | Employees of Licensee only. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 58000 | L. Richards | Renewal not signed. With Purchasing. No grace period; access ends at expiry. | 655 |
| TL-0182 | Great Lakes Business Archive | Straits Media Archives | Detroit and regional business news, 1974 to date. | https://www.glbusiness-archive.com/ | 2026-02-15 | 2027-02-14 | Enterprise-wide: Licensee, its subsidiaries and its joint ventures, including contract workers at each. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 9800 | L. Richards |   | 540 |
| TL-0185 | Benchwise Video Training | Benchwise Learning | Short video courses on CAD, GD&amp;T, statistics and lab safety. | https://learn.benchwise-video.com/ | 2025-09-01 | 2026-08-31 | Employees, temporary workers and contractors of Licensee and of its subsidiaries owned above 50%. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 35200 | L. Richards |   | 6230 |
| TL-0187 | TermBridge | TermBridge Lexicography | Technical dictionaries in English, German, Japanese, Spanish and Mandarin. | https://www.termbridge-lexicon.com/ | 2025-11-01 | 2026-10-31 | Regular employees of the companies in Schedule B: Dequindre Systems Inc.; Halvorsen Thermal Inc.; Dequindre Sakai Seating LLC. Agency and contract workers are not covered. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 8700 | L. Richards |   | 1022 |
| TL-0190 | Fleetline Telematics Data | Fleetline Data Co. | Anonymised duty-cycle and charging data from 200,000 vehicles. | https://data.fleetline-telematics.com/ | 2026-05-01 | 2027-04-30 | Employees and contractors of Licensee and any company more than 50% owned by it. | On site, and remotely through Licensee's authenticated proxy or VPN. | Unlimited | 198.51.100.16-31; 198.51.100.40 | Within 10 business days of becoming aware | 64000 | L. Richards | New agreement. First day of access is the start date. | 0 |

## databases.html

[Open the file](inputs/databases.html) · web page, 8 KB

```
TIC Databases A-Z 
   
 TIC Databases A-Z

 Last updated 3/31/2026 JH. On site? You are recognised automatically. At home, log in with your network ID. Problems?  click here 

   Database    Info    

  AlloyBase  AlloyBase Inc.   click here  

  Benchwise Video Training  Benchwise Learning   click here  

  Brightwater Abstracts  World-class A&I.   click here  

  CoatFinder  Surface Data Group   click here  

  Corvane Crash Data  Crash data. Now works from home!   click here  

  Docketry  Docketry Legal Research   click here  

  eCFR, Title 49  U.S. transportation regulations.   click here  

  ErgoBase  Human Factors Data Trust   click here  

  EuroNorm Direct  Nordhaus Verlag   click here  

  Great Lakes Business Archive  Straits Media Archives   click here  

  Halden Fatigue Suite  Halden Durability AS   click here  

  HazSheet SDS  SDS.   click here  

  Kestrel Conference Proceedings  Kestrel Institute   click here  

  Larkfield Science  Larkfield Press   click here  

  MarketRidge  MarketRidge Data   click here  

  Meridian Journals  Meridian Scholarly Society   click here  

  Mobility Engineers Digital Library  Association of Mobility Engineers   click here  

  Motorline Forecast  Forecasts. 10 seats.   click here  

  NHTSA Recalls  Recall lookup.   click here  

  NIST Chemistry WebBook  Thermochemical data.   click here  

  Northgate Standards  Standards platform.   click here  

  NVH Archive  Acoustic Data Cooperative   click here  

  OSTI.GOV  DOE reports.   click here  

  Ostrander eBooks  Ostrander & Pell   click here  

  PatentLantern  Lantern IP Analytics   click here  

  PlastiData  PlastiData BV   click here  

  Polymer Review Online  Harcastle Technical   click here  

  RegsTrack  RegsTrack Global Ltd.   click here  

  SpecHarbor  SpecHarbor LLC   click here  

  Teardown Atlas  Atlas Benchmark GmbH   click here  

  TermBridge  TermBridge Lexicography   click here  

  TierSight  TierSight Analytics   click here  

  Tollgate Engineering Library  Premier engineering content solution.   click here  

  Tollgate Restricted Reports  TR-E series. Cleared users.   click here  

  TriboDesk  Lubricity Partners   click here  

  USPTO Patent Public Search  U.S. patents.   click here  

  Veritest Codes  Veritest Publishing   click here  

  Veritest Methods+  Veritest Publishing   click here  

 Technical Library, 2nd floor, 4100 Dequindre Tower, Detroit. Ext. 4400. techlibrary@dequindresystems.com. Mon-Fri 7:30-5:00.
```

## email\_contracts\_day.eml

[Open the file](inputs/email_contracts_day.eml) · email, 2 KB

```
From: Christine Day <cday@dequindresystems.com>
To: Lauren Richards <lrichards@dequindresystems.com>
Date: Thu, 16 Apr 2026 09:14:00 -0400
Subject: Halvorsen and Toledo, where we are

Lauren,

Status as of this morning. Sorry it is not prettier.

HALVORSEN THERMAL INC.
We bought 100 percent on January 5, 2026. It stays its own legal company for now, so where an agreement names only Dequindre Systems Inc. it needs an amendment. Those are:

  Larkfield Science      signed, effective April 1
  Meridian Journals      signed, effective April 15
  MarketRidge            signed April 10, effective on signature
  Polymer Review Online  signed, effective May 1
  SpecHarbor             with their lawyers, not signed
  AlloyBase              quote only. $21,400 a year more and nobody has approved it
  Veritest Methods+      sent March 20, no answer
  Teardown Atlas         they said no

I haven't asked for any others. Nobody has told me they want them.

DEQUINDRE SAKAI SEATING LLC (Toledo)
Still 50/50. We hold 50.0 percent, Sakai holds 50.0, and that isn't changing this year. Their plant manager has asked me for "the same library as everyone else". I said it depends on each agreement and you'd tell him.

AGENCY PEOPLE
About 2,150 at last count. They work for the agencies, not for us, whatever their badge looks like.

TIERSIGHT
Expired March 31. Purchasing is arguing about price. Mid May at the earliest. They've said no extension.

FLEETLINE
Signed. Starts May 1, not a day sooner.

I'm out Friday afternoon, back Monday. Cell is on for anything urgent.

Christine Day
Contracts
```

## email\_identity\_delgado.eml

[Open the file](inputs/email_identity_delgado.eml) · email, 2 KB

```
From: Austin Delgado <adelgado@dequindresystems.com>
To: Lauren Richards <lrichards@dequindresystems.com>
Date: Tue, 14 Apr 2026 11:37:00 -0400
Subject: RE: how sign-in works on the library proxy

Hi Lauren,

Since March 28 the proxy signs people in with the company sign-on. It passes a group to EZproxy with each person. The names are spelled exactly like this:

  Emp      Dequindre Systems employees
  Halv     Halvorsen Thermal employees
  Cont     agency and contract workers, any site
  Jv       Dequindre Sakai Seating employees
  Export   extra group, on top of one of the four above, for people Export Compliance has cleared. 46 people today. All 46 are Dequindre Systems employees.

Everybody has exactly one of the first four.

What people see: on a company-managed computer that's on our network or VPN, nothing. Sign-on happens silently in the background, they click and they're in. On a home computer, or an agency's own laptop, they get the normal sign-in page and a phone prompt. This is live, nothing to turn on.

Shop-floor kiosks are the exception. There are 62 of them at Highland Park and Hamtramck, all in 10.40.8.0/24. They run under one generic account that can't use single sign-on, so the proxy never learns who is standing there. Anyone who can walk up to one can use it. That includes agency staff, drivers and visitors on a tour. The EHS binders came off the floor at both plants in January, when the kiosks went in.

Group assignment is on my side. You don't need to touch shibuser.txt.

Austin Delgado
Identity and Access
```

## email\_network\_bradley.eml

[Open the file](inputs/email_network_bradley.eml) · email, 2 KB

```
From: Michael Bradley <mbradley@dequindresystems.com>
To: Lauren Richards <lrichards@dequindresystems.com>
Date: Wed, 15 Apr 2026 16:52:00 -0400
Subject: RE: library sites since the cutover

Lauren,

Answers to your questions, in one go.

What changed on March 28: all web traffic from our sites, and from VPN, now leaves through the cloud gateway. Before that each site went out on our own addresses, 198.51.100.16 to 198.51.100.31. Now the outside world sees 203.0.113.0/24. That block is the gateway provider's, everybody they host in the Midwest comes out of it, and they move us around inside it.

Easiest fix from where I sit: give your suppliers 203.0.113.0/24 and they can add it to their lists. One email each and you're done.

Your proxy box is not behind the gateway. It sits in our DMZ and still goes out on its own address, 198.51.100.40. People inside reach it on the internal network, so it sees them as 10.x.

Inside ranges:

  10.10.0.0/16   Detroit HQ
  10.20.0.0/16   Sterling Heights Technical Center
  10.30.0.0/16   Warren and Livonia plants
  10.40.0.0/16   Highland Park and Hamtramck plants
  10.60.0.0/16   Auburn Hills (Halvorsen Thermal)
  10.70.0.0/16   Windsor, Ontario
  10.80.0.0/16   Toledo (Dequindre Sakai Seating plant)
  10.90.0.0/16   VPN, everyone, full tunnel

If something really can't live with the gateway I can route it around. Traffic to that one destination then leaves on 198.51.100.20 as it used to. Conditions:

  - I have three route slots left for you. The firewall table is full after that until the summer refresh.
  - One slot is one exact host name. No wildcards.
  - I need the host, the port and which inside ranges should use it. If you don't say, it applies to every range above, VPN included.
  - Next change window is Sunday, April 26, 6:00 a.m. to 10:00 a.m. The form has to be in by noon Wednesday, April 22. No exceptions, I've tried.

Roger Cook's office has already asked me for a slot for dashboards.motorline-forecast.com. I said it's your call.

On load: your suppliers are busier than I'd have guessed. Our busiest two hours this month were Tuesday the 14th, 9 to 11. In that stretch 610 different machines inside went to a library supplier's site, mostly from bookmarks. The proxy had 88 sessions open at the same time. The box itself is loafing, the same build runs about 4,000 sessions elsewhere.

Michael Bradley
Network Engineering
```

## email\_veritest\_diaz.eml

[Open the file](inputs/email_veritest_diaz.eml) · email, 2 KB

```
From: Kai Diaz <kai.diaz@veritest-standards.com>
To: Lauren Richards <lrichards@dequindresystems.com>
Date: Wed, 01 Apr 2026 08:05:00 -0400
Subject: Veritest One: your new platform is live

Dear Lauren,

Veritest Codes and Veritest Methods+ have moved to one platform, Veritest One. The old sites, codes.veritest-standards.com and methods.veritest-standards.com, now forward to it and will be switched off on June 30.

FOR YOUR PROXY ADMINISTRATOR
Most EZproxy customers use this entry. It covers the whole platform:

  T Veritest One
  U https://www.veritest-one.com/
  HJ https://www.veritest-one.com
  DJ veritest-one.com

QUESTIONS WE ARE GETTING

Which hosts does the main site use?
www.veritest-one.com, with static.veritest-one.com for images and scripts and id.veritest-one.com for personal accounts.

We have both products. Can we show Methods+ to some people and not others?
Not on the main site. We recognize you by network address, so anyone who reaches www.veritest-one.com from your address sees everything your organization subscribes to.

Is there a simpler site for people who only need to look something up?
Yes. read.veritest-one.com is a read-only site with the full text of Codes. It needs no personal account and uses no other host. It does not carry Methods+ or offer PDF download.

Do our addresses carry over?
Yes. We have 198.51.100.16-31 and 198.51.100.40 on file for you for both products.

Do the agreements change?
No. Each product keeps its own agreement and its own Authorized Users.

With kind regards,
Kai Diaz
Customer Success, Veritest Publishing
```

## proxy\_handover\_harper.docx

[Open the file](inputs/proxy_handover_harper.docx) · Word document, 38 KB

#### Library proxy, handover notes

Jeanette Harper, April 2, 2026. Written the afternoon before my leave, so in no special order. I won't be checking mail.

##### The move

We went from tic-proxy (port 2048) to libproxy on Saturday, March 28, same night as the network change. tic-proxy is switched off and its name is gone, so old bookmarks fail outright. The old box went out on 198.51.100.12. The new one goes out on 198.51.100.40.

Systems restarts EZproxy when the file changes. It takes about a minute.

##### How config.txt is laid out

I keep databases in blocks by who gets them, with the Group line at the top of each block. When I add something I put it in the block that looks closest. The blocks themselves go back to last fall.

People in our buildings are excluded at the top of the file. They've always gone straight to the supplier on the building's address and never seen the proxy. When Halvorsen came on the network in January I gave Auburn Hills its own line too.

The starting address for every link on the page is https://libproxy.dequindresystems.com/login?url= followed by the database address.

##### Changes in the last week

Corvane (3/29). It stopped working on site after the cutover. I put it through the proxy and added 198.51.100.40 on their self-service page. It works again for people who go through the proxy, and now from home too, which people like.

PlastiData (3/30). People were losing their session. Their support had me add the domain-cookie option and it has been fine since.

Tollgate (3/31). It had fourteen H lines. I swapped them for one DJ line. Much tidier, same result.

Tollgate Restricted (3/30). Roger's group needed it, so I added it at the bottom under its own Export group.

Kiosks. The plants wanted standards on the floor without a sign-in, so the kiosk range logs itself in.

Teardown Atlas (3/27). The agency benchmarking people at Sterling Heights asked, so I opened it to them.

##### Supplier address changes

Everyone needs to swap 198.51.100.12 for 198.51.100.40. I wrote to all of them on March 27.

| Supplier                    | Status, April 2                            |
|-----------------------------|--------------------------------------------|
| All others on Lauren's list | Confirmed                                  |
| MarketRidge                 | No reply yet. support@marketridge-data.com |
| Docketry                    | No reply yet. accounts@docketry-legal.com  |

##### Programs that aren't a web browser

These call the supplier directly from the person's computer. They don't know about the proxy and can't be pointed at it, I've asked all three. They go by the network address they come from.

| Program                                                                                      | Calls                                 | Used by                                             |
|----------------------------------------------------------------------------------------------|---------------------------------------|-----------------------------------------------------|
| LockLeaf plug-in in Acrobat. Every protected Northgate PDF checks in each time it is opened. | drm.northgatestandards.com, port 443  | About 620 people and the kiosks, 1,900 PDFs a month |
| AlloyBase panel inside CATIA                                                                 | api.alloybase-materials.com, port 443 | 164 CATIA seats, employees                          |
| Halden Fatigue desktop program                                                               | lic.haldenfatigue.com, port 8443      | 23 people in durability                             |

##### The page

databases.html is hand-made. I paste it into the intranet. I copy addresses from the browser when I add something.

## spu202604.log

[Open the file](inputs/spu202604.log) · log, 618 KB

```
10.40.8.47 - auto [01/Apr/2026:01:20:19 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
10.40.8.51 - auto [01/Apr/2026:01:29:51 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
10.40.8.47 - auto [01/Apr/2026:02:57:35 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
10.40.8.32 - auto [01/Apr/2026:03:52:49 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
10.40.8.65 - auto [01/Apr/2026:05:20:59 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
68.142.18.87 - h7507 [01/Apr/2026:06:02:39 -0400] "https://search.patentlantern.com/" proxy Halv
71.136.196.198 - e121708 [01/Apr/2026:06:06:57 -0400] "https://www.northgatestandards.com/" proxy Emp
68.202.39.83 - e128610 [01/Apr/2026:06:10:51 -0400] "https://www.alloybase-materials.com/" proxy Emp
71.56.156.4 - e131094 [01/Apr/2026:06:19:31 -0400] "https://www.northgatestandards.com/" proxy Emp
73.112.242.177 - e112932 [01/Apr/2026:06:21:03 -0400] "https://www.coatfinder-db.com/" proxy Emp
68.182.211.202 - e125223 [01/Apr/2026:06:24:35 -0400] "https://www.northgatestandards.com/" proxy Emp
73.20.155.144 - e118798 [01/Apr/2026:06:33:23 -0400] "https://www.plastidata-online.net/" proxy Emp
24.202.193.234 - e128929 [01/Apr/2026:06:38:53 -0400] "https://books.ostranderpell.com/" proxy Emp
71.93.196.217 - e129577 [01/Apr/2026:06:53:38 -0400] "https://www.northgatestandards.com/" proxy Emp
10.80.3.200 - - [01/Apr/2026:07:01:17 -0400] "https://www.meridianjournals.org/" local -
10.20.3.90 - - [01/Apr/2026:07:02:13 -0400] "https://www.alloybase-materials.com/" local -
10.70.2.178 - - [01/Apr/2026:07:02:28 -0400] "https://www.nvh-archive.org/" local -
10.10.21.227 - - [01/Apr/2026:07:02:32 -0400] "https://www.teardown-atlas.com/" local -
10.40.21.9 - - [01/Apr/2026:07:04:54 -0400] "https://www.kestrelproceedings.org/" local -
10.60.1.248 - - [01/Apr/2026:07:05:16 -0400] "https://portal.specharbor.com/" local -
10.30.2.196 - - [01/Apr/2026:07:05:26 -0400] "https://www.northgatestandards.com/" local -
24.119.20.104 - e112161 [01/Apr/2026:07:06:23 -0400] "https://www.northgatestandards.com/" proxy Emp
10.30.1.90 - - [01/Apr/2026:07:07:18 -0400] "https://digital.mobilityengineers.org/" local -
10.30.16.9 - - [01/Apr/2026:07:09:54 -0400] "https://www.meridianjournals.org/" local -
71.108.142.142 - e124613 [01/Apr/2026:07:11:14 -0400] "https://digital.mobilityengineers.org/" proxy Emp
10.60.1.16 - - [01/Apr/2026:07:11:25 -0400] "http://www.larkfieldscience.com/" local -
71.174.177.203 - e110960 [01/Apr/2026:07:11:38 -0400] "https://www.alloybase-materials.com/" proxy Emp
10.10.2.147 - - [01/Apr/2026:07:13:37 -0400] "http://www.larkfieldscience.com/" local -
10.30.1.129 - - [01/Apr/2026:07:15:04 -0400] "https://www.northgatestandards.com/" local -
73.78.67.149 - e128413 [01/Apr/2026:07:16:23 -0400] "https://www.northgatestandards.com/" proxy Emp
10.20.12.72 - - [01/Apr/2026:07:16:35 -0400] "https://books.ostranderpell.com/" local -
98.174.58.42 - j3516 [01/Apr/2026:07:16:43 -0400] "https://books.ostranderpell.com/" proxy Jv
10.20.12.164 - - [01/Apr/2026:07:18:05 -0400] "https://codes.veritest-standards.com/" local -
10.20.21.148 - - [01/Apr/2026:07:19:00 -0400] "https://portal.specharbor.com/" local -
10.60.3.23 - - [01/Apr/2026:07:20:44 -0400] "https://digital.mobilityengineers.org/" local -
10.60.12.180 - - [01/Apr/2026:07:21:36 -0400] "https://www.northgatestandards.com/" local -
10.40.8.33 - auto [01/Apr/2026:07:24:44 -0400] "https://www.northgatestandards.com/" proxy -
10.20.16.53 - - [01/Apr/2026:07:27:42 -0400] "https://digital.mobilityengineers.org/" local -
10.40.12.107 - - [01/Apr/2026:07:34:02 -0400] "https://www.northgatestandards.com/" local -
10.70.4.84 - - [01/Apr/2026:07:34:47 -0400] "https://www.alloybase-materials.com/" local -
10.20.12.68 - - [01/Apr/2026:07:37:52 -0400] "https://digital.mobilityengineers.org/" local -
98.239.91.50 - h7143 [01/Apr/2026:07:39:16 -0400] "https://www.tollgatelibrary.com/" proxy Halv
10.40.4.40 - - [01/Apr/2026:07:39:29 -0400] "https://www.tollgatelibrary.com/" local -
10.60.21.87 - - [01/Apr/2026:07:42:41 -0400] "https://codes.veritest-standards.com/" local -
98.195.86.32 - e114569 [01/Apr/2026:07:42:48 -0400] "https://www.plastidata-online.net/" proxy Emp
10.20.1.132 - - [01/Apr/2026:07:43:53 -0400] "https://digital.mobilityengineers.org/" local -
10.30.16.42 - - [01/Apr/2026:07:44:47 -0400] "https://www.coatfinder-db.com/" local -
71.179.16.152 - e110869 [01/Apr/2026:07:47:10 -0400] "https://digital.mobilityengineers.org/" proxy Emp
10.90.2.108 - - [01/Apr/2026:07:47:14 -0400] "https://www.northgatestandards.com/" local -
24.159.209.81 - e110375 [01/Apr/2026:07:47:32 -0400] "https://portal.specharbor.com/" proxy Emp
10.40.21.191 - - [01/Apr/2026:07:48:25 -0400] "https://digital.mobilityengineers.org/" local -
10.70.16.88 - - [01/Apr/2026:07:51:19 -0400] "https://www.tollgatelibrary.com/" local -
10.40.3.215 - - [01/Apr/2026:07:52:24 -0400] "https://books.ostranderpell.com/" local -
71.148.204.152 - e122736 [01/Apr/2026:07:52:47 -0400] "https://www.alloybase-materials.com/" proxy Emp
24.35.199.88 - e114358 [01/Apr/2026:07:53:41 -0400] "https://www.tollgatelibrary.com/" proxy Emp
10.10.2.249 - - [01/Apr/2026:07:55:07 -0400] "https://www.northgatestandards.com/" local -
24.182.78.115 - h7271 [01/Apr/2026:07:56:02 -0400] "https://books.ostranderpell.com/" proxy Halv
10.40.1.34 - - [01/Apr/2026:07:57:04 -0400] "https://search.patentlantern.com/" local -
24.42.210.109 - e121446 [01/Apr/2026:07:57:14 -0400] "https%3A%2F%2Fwww.brightwaterabstracts.com%2Fsearch" unknown Emp
10.80.3.190 - - [01/Apr/2026:07:59:18 -0400] "https://digital.mobilityengineers.org/" local -
10.30.3.213 - - [01/Apr/2026:07:59:57 -0400] "http://www.larkfieldscience.com/" local -
10.20.16.6 - - [01/Apr/2026:08:00:51 -0400] "https://www.tollgatelibrary.com/" local -
71.36.68.182 - e116008 [01/Apr/2026:08:03:43 -0400] "https://www.meridianjournals.org/" proxy Emp
10.70.4.185 - - [01/Apr/2026:08:04:12 -0400] "https://www.kestrelproceedings.org/" local -
10.20.3.156 - - [01/Apr/2026:08:04:25 -0400] "https://digital.mobilityengineers.org/" local -
73.59.78.143 - e122547 [01/Apr/2026:08:06:19 -0400] "https://www.tollgatelibrary.com/" proxy Emp
10.30.4.63 - - [01/Apr/2026:08:06:48 -0400] "https://www.meridianjournals.org/" local -
10.70.12.127 - - [01/Apr/2026:08:11:14 -0400] "https://www.tollgatelibrary.com/" local -
10.10.1.86 - - [01/Apr/2026:08:11:40 -0400] "https://www.tollgatelibrary.com/" local -
73.30.112.211 - e125454 [01/Apr/2026:08:12:19 -0400] "https://www.plastidata-online.net/" proxy Emp+Export
71.52.113.86 - e118628 [01/Apr/2026:08:13:25 -0400] "https://search.patentlantern.com/" proxy Emp
10.40.4.202 - - [01/Apr/2026:08:14:01 -0400] "https://www.tollgatelibrary.com/" local -
10.30.2.29 - - [01/Apr/2026:08:14:11 -0400] "https://www.plastidata-online.net/" local -
10.20.16.63 - - [01/Apr/2026:08:14:35 -0400] "https://www.northgatestandards.com/" local -
10.20.1.241 - - [01/Apr/2026:08:15:33 -0400] "https://www.meridianjournals.org/" local -
24.100.207.172 - e126726 [01/Apr/2026:08:17:06 -0400] "https://www.meridianjournals.org/" proxy Emp
10.20.12.198 - - [01/Apr/2026:08:17:09 -0400] "https://dashboards.motorline-forecast.com/" local -
10.70.21.11 - - [01/Apr/2026:08:19:33 -0400] "https://www.kestrelproceedings.org/" local -
10.10.3.42 - - [01/Apr/2026:08:20:09 -0400] "https://www.teardown-atlas.com/" local -
73.45.162.18 - e112009 [01/Apr/2026:08:20:14 -0400] "https://www.meridianjournals.org/" proxy Emp
10.20.2.118 - - [01/Apr/2026:08:23:25 -0400] "http://tic-proxy.dequindresystems.com:2048/login?url=https://www.glbusiness-archive.com/" unknown -
24.94.118.81 - e114935 [01/Apr/2026:08:24:35 -0400] "https://methods.veritest-standards.com/" proxy Emp
98.27.37.227 - e123649 [01/Apr/2026:08:25:42 -0400] "https://dashboards.motorline-forecast.com/" proxy Emp
10.20.16.77 - - [01/Apr/2026:08:26:28 -0400] "https://dashboards.motorline-forecast.com/" local -
10.40.21.92 - - [01/Apr/2026:08:27:39 -0400] "https://digital.mobilityengineers.org/" local -
10.40.16.129 - - [01/Apr/2026:08:27:49 -0400] "https://www.tollgatelibrary.com/" local -
10.40.8.50 - auto [01/Apr/2026:08:28:02 -0400] "https://www.northgatestandards.com/" proxy -
10.20.12.51 - - [01/Apr/2026:08:28:39 -0400] "https://www.hazsheet-sds.com/dequindre" local -
10.40.1.155 - - [01/Apr/2026:08:29:10 -0400] "https://digital.mobilityengineers.org/" local -
10.20.4.13 - - [01/Apr/2026:08:31:19 -0400] "https://books.ostranderpell.com/" local -
10.30.21.130 - - [01/Apr/2026:08:31:49 -0400] "https://www.nvh-archive.org/" local -
10.20.16.12 - - [01/Apr/2026:08:33:26 -0400] "https://www.northgatestandards.com/" local -
10.20.21.7 - - [01/Apr/2026:08:33:47 -0400] "https://www.alloybase-materials.com/" local -
10.90.21.52 - - [01/Apr/2026:08:36:02 -0400] "https://search.patentlantern.com/" local -
10.70.21.165 - - [01/Apr/2026:08:38:53 -0400] "https://www.alloybase-materials.com/" local -
10.30.1.52 - - [01/Apr/2026:08:40:56 -0400] "https://www.meridianjournals.org/" local -
68.205.209.141 - e110504 [01/Apr/2026:08:42:09 -0400] "https://www.plastidata-online.net/" proxy Emp
10.10.4.235 - - [01/Apr/2026:08:43:21 -0400] "https://www.meridianjournals.org/" local -
10.40.8.35 - auto [01/Apr/2026:08:45:23 -0400] "https://www.hazsheet-sds.com/dequindre" proxy -
10.30.2.128 - - [01/Apr/2026:08:46:26 -0400] "https://app.tribodesk.com/" local -
71.210.20.16 - e112379 [01/Apr/2026:08:46:40 -0400] "https://www.northgatestandards.com/" proxy Emp
10.70.2.159 - - [01/Apr/2026:08:46:47 -0400] "https://www.tollgatelibrary.com/" local -
10.20.21.119 - - [01/Apr/2026:08:46:53 -0400] "https://www.plastidata-online.net/" local -
10.20.2.139 - - [01/Apr/2026:08:48:35 -0400] "https://www.nvh-archive.org/" local -
10.30.4.208 - - [01/Apr/2026:08:48:47 -0400] "https://www.hazsheet-sds.com/dequindre" local -
24.178.180.132 - e124045 [01/Apr/2026:08:49:07 -0400] "https://www.northgatestandards.com/" proxy Emp
10.40.12.224 - - [01/Apr/2026:08:51:08 -0400] "https://www.meridianjournals.org/" local -
73.14.96.239 - e113474 [01/Apr/2026:08:51:19 -0400] "https://www.coatfinder-db.com/" proxy Emp
10.80.16.77 - - [01/Apr/2026:08:51:26 -0400] "https://www.hazsheet-sds.com/dequindre" local -
10.20.2.157 - - [01/Apr/2026:08:55:00 -0400] "https://codes.veritest-standards.com/" local -
10.30.21.178 - - [01/Apr/2026:08:56:01 -0400] "https://dashboards.motorline-forecast.com/" local -
24.177.156.118 - e115548 [01/Apr/2026:08:59:01 -0400] "https://www.marketridge-data.com/" proxy Emp
10.10.4.128 - - [01/Apr/2026:09:02:31 -0400] "https://www.teardown-atlas.com/" local -
10.20.21.36 - - [01/Apr/2026:09:03:40 -0400] "https://digital.mobilityengineers.org/" local -
10.30.12.62 - - [01/Apr/2026:09:08:59 -0400] "https://dashboards.motorline-forecast.com/" local -
98.12.186.115 - j3855 [01/Apr/2026:09:11:45 -0400] "http://tic-proxy.dequindresystems.com:2048/login?url=https://www.glbusiness-archive.com/" unknown Jv
10.20.3.29 - - [01/Apr/2026:09:15:14 -0400] "https://www.nvh-archive.org/" local -
10.40.2.124 - - [01/Apr/2026:09:15:23 -0400] "https://www.northgatestandards.com/" local -
10.90.1.119 - - [01/Apr/2026:09:15:57 -0400] "https://www.meridianjournals.org/" local -
10.40.2.123 - - [01/Apr/2026:09:17:22 -0400] "https://www.ergobase-data.org/" local -
10.20.16.240 - - [01/Apr/2026:09:19:22 -0400] "https://www.northgatestandards.com/" local -
10.40.16.238 - - [01/Apr/2026:09:21:06 -0400] "https://www.northgatestandards.com/" local -
10.80.3.124 - - [01/Apr/2026:09:21:52 -0400] "https://codes.veritest-standards.com/" local -
10.60.16.68 - - [01/Apr/2026:09:22:03 -0400] "https://codes.veritest-standards.com/" local -
10.20.4.170 - - [01/Apr/2026:09:23:40 -0400] "https://www.alloybase-materials.com/" local -
10.90.2.228 - - [01/Apr/2026:09:26:17 -0400] "https://www.coatfinder-db.com/" local -
10.10.2.116 - - [01/Apr/2026:09:29:57 -0400] "https://data.corvanesafety.org/" local -

… (the rest is in the original file)
```

## supplier\_notices.pdf

[Open the file](inputs/supplier_notices.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Supplier notices, January to April 2026
Printed from the techlibrary mailbox, newest filed where it fell. Dequindre Systems Inc., Technical Library.
Meridian Journals: Change to PDF delivery
Received March 25, 2026
On April 1 all article PDFs move to our new content network. PDF links will open at pdf.mrdn-content.net,
and supplementary files at supp.mrdn-content.net. pdf.meridianjournals.org will be retired the same day.
Article pages, search and alerts stay at www.meridianjournals.org. Libraries that use a proxy should allow
the new domain. Your registered addresses have been copied across.
Larkfield Press: Larkfield Science goes fully secure
Received March 23, 2026
From March 30, www.larkfieldscience.com and media.larkfieldscience.com will answer on https only.
Requests to http addresses will be forwarded. Please check saved links and any software settings that give
our address.
Kestrel Institute: We are now Kestrel Conferences
Received March 18, 2026
Our website moves from kestrelproceedings.org to www.kestrelconf.org on April 6, with papers at
papers.kestrelconf.org. The old address will forward for 90 days. Subscriptions, registered addresses
and agreement terms carry over unchanged.
Motorline Research: Seats on your subscription
Received February 27, 2026
Your subscription allows 10 people at once. A seat is released when the user signs out, or after 30 minutes
without activity. Closing the browser tab does not release the seat. Additional seats are $9,200 each per
year.
Ostrander & Pell: Reader limits
Received February 2, 2026
Each title may be open to 3 readers at the same time. A title is released when the reader chooses Return,
or after 20 minutes without activity. Chapters of up to 40 pages can be downloaded to keep.
Human Factors Data Trust: ErgoBase service incident, closed
Received April 10, 2026
ErgoBase was unavailable worldwide on April 9 from 6:10 p.m. to 11:45 p.m. Eastern because of a storage
fault. Service is fully restored. No customer action is needed.

--- page 2 of 2 ---
TierSight Analytics: Your subscription has ended
Received April 1, 2026
Agreement TL-0179 ended on March 31, 2026. Access from your registered addresses has been switched
off. We would be glad to have you back.
Halden Durability AS: Desktop license keys
Received January 12, 2026
Customers who would rather not rely on network address can ask for named-user keys for the desktop
program. Send us a list of names and company email addresses. Keys are free under your agreement, and
we issue them within one business day. The program then works on any network.
Fleetline Data Co.: Welcome to Fleetline
Received April 3, 2026
Your access to data.fleetline-telematics.com begins on May 1, 2026. We have 198.51.100.40 on file as
your address. The service is web-only and works through EZproxy.
```

## tickets\_export.csv

[Open the file](inputs/tickets_export.csv) · CSV table, 10 KB

| Ticket | Opened | Requester ID | Company | Location | Connection | Short description | Description | Desk notes | Status |
|---|---|---|---|---|---|---|---|---|---|
| INC0471806 | 2026-03-30 09:12 | E104882 | Dequindre Systems | Sterling Heights | Office network | Northgate PDFs won't open | Search is OK but when I open the PDF Acrobat says LockLeaf cannot verify your organization. Was fine Friday. | Reinstalled plug-in. Same. | Open |
| INC0471813 | 2026-03-30 10:41 | E118207 | Dequindre Systems | Detroit HQ | Office network | Tollgate wants a credit card | Clicking any article gives Buy this article \$45. I thought we subscribed. |   | Open |
| INC0471824 | 2026-03-31 13:27 | H7041 | Halvorsen Thermal | Auburn Hills | Office network | AlloyBase not working at Halvorsen | We were told we'd get the parent company databases. AlloyBase shows only the free preview. | Same as the others? | Open |
| INC0471826 | 2026-03-31 20:05 | E121964 | Dequindre Systems | Home | Home, no VPN | Larkfield says I have no access | Link on the library page opens Larkfield but our company name is gone from the top and PDFs are \$39.95. At home. | Cleared cache | Open |
| INC0471831 | 2026-04-01 08:52 | J3318 | Dequindre Sakai Seating | Toledo | Office network | RegsTrack subscriber login | RegsTrack asks for a subscriber login at the plant. We need the FMVSS 207 comparison this week. |   | Open |
| INC0471840 | 2026-04-01 19:48 | C20917 | Agency / contract | Home | Home, no VPN | Not permitted, Mobility Engineers | I sign in and get a page saying my account is not permitted to use this database. My manager says agency staff on our program are covered. |   | Open |
| INC0471843 | 2026-04-01 21:10 | E109335 | Dequindre Systems | Home | Home, no VPN | Veritest codes asks me to buy | Goes to a page headed Veritest One and wants me to log in or buy. |   | Open |
| INC0471850 | 2026-04-02 10:08 | C22451 | Agency / contract | Sterling Heights | Office network | Teardown Atlas stopped | I had this at my desk all winter. Now it asks me to subscribe. I'm with the agency benchmarking group. | User says works from home | Open |
| INC0471861 | 2026-04-02 11:16 | E113470 | Dequindre Systems | Remote | VPN | Meridian locked on VPN | On VPN I get Purchase access. If I drop VPN and use the library page it works. Is that backwards? | Told user to stay off VPN | Open |
| INC0471863 | 2026-04-02 14:20 | E130116 | Dequindre Systems | Detroit HQ | Office network | TierSight expired? | Banner reads Your organization's subscription has ended. |   | Open |
| INC0471868 | 2026-04-02 15:36 | E107714 | Dequindre Systems | Detroit HQ | Office network | Corvane works at home, not at work | Corvane opens fine from my kitchen. From my desk at HQ, access denied. Surely that's the wrong way round. |   | Open |
| INC0471877 | 2026-04-02 20:33 | E127751 | Dequindre Systems | Home | Home, no VPN | Meridian PDF charge | Article page opens and says Access provided by Dequindre. Press PDF, new page, \$42. |   | Open |
| INC0471880 | 2026-04-02 21:02 | E116028 | Dequindre Systems | Home | Home, no VPN | CoatFinder loop | Keeps saying cookies must be enabled and sends me back to the start. They are enabled. Tried Edge and Chrome. | Cookies confirmed on | Open |
| INC0471887 | 2026-04-03 19:27 | E122693 | Dequindre Systems | Home | Home, no VPN | eCFR link error | The eCFR link on your page gives an error about the host needing to be authorized by the administrator. It's a government website? |   | Open |
| INC0471898 | 2026-04-06 08:31 | E102256 | Dequindre Systems | Sterling Heights | Office network | Whole building can't get in (Homer Mason) | Homer Mason here for seat structures, about 90 people. Tollgate, Mobility Engineers, RegsTrack all ask for money in the building. All fine from home. Can somebody just whitelist our building? | HIGH. Linked 6 walk-ups. | Open |
| INC0471900 | 2026-04-06 13:44 | H7126 | Halvorsen Thermal | Auburn Hills | Office network | MarketRidge for Halvorsen | Was told we were being added to MarketRidge. Still get the public page. | Same as building problem? | Open |
| INC0471905 | 2026-04-06 19:15 | E125530 | Dequindre Systems | Home | Home, no VPN | MarketRidge address not recognized | MarketRidge says 198.51.100.40 is not a recognized address. I'm at home and signed in. |   | Open |
| INC0471914 | 2026-04-06 20:22 | E119083 | Dequindre Systems | Home | Home, no VPN | Brightwater link broken | Clicking Brightwater on the library page gives an error about the link, not the Brightwater page. A friend's bookmark works. |   | Open |
| INC0471917 | 2026-04-07 09:55 | E114902 | Dequindre Systems | Detroit HQ | Office network | AlloyBase inside CATIA | The AlloyBase panel in CATIA says License server refused this address. Four of us in body structures. |   | Open |
| INC0471924 | 2026-04-07 10:12 | J3302 | Dequindre Sakai Seating | Toledo | Office network | PlastiData at Toledo | PlastiData asks us to subscribe. It worked here in February. |   | Open |
| INC0471935 | 2026-04-07 18:30 | C21188 | Agency / contract | Home | Home, no VPN | TermBridge for a colleague | TermBridge is working for me. Another agency engineer starts Monday, can he be set up the same way? |   | Open |
| INC0471937 | 2026-04-07 20:49 | E111846 | Dequindre Systems | Home | Home, no VPN | PatentLantern won't let me in | Accept cookies, page reloads, accept cookies, page reloads. | Cleared cookies, same | Open |
| INC0471942 | 2026-04-07 21:36 | E128845 | Dequindre Systems | Home | Home, no VPN | Motorline all seats in use | All 10 seats are in use, try later. Third time this week. |   | Open |
| INC0471951 | 2026-04-08 07:58 | E100014 | Dequindre Systems | Detroit HQ | Office network | Motorline - R. Cook | Roger Cook. Motorline dashboard asks me to subscribe from my own office. I should not have to sign in to anything in this building. Michael's group say they can hard-wire an address, please have them do mine. | VIP | Open |
| INC0471954 | 2026-04-08 11:03 | H7158 | Halvorsen Thermal | Auburn Hills | Office network | Polymer Review | Polymer Review wants payment per article here. | Same as building problem? | Open |
| INC0471961 | 2026-04-08 18:54 | E124417 | Dequindre Systems | Home | Home, no VPN | Business Archive link | Great Lakes Business Archive gives an error naming tic-proxy. Isn't that the old one? |   | Open |
| INC0471972 | 2026-04-08 19:20 | H7093 | Halvorsen Thermal | Home | Home, no VPN | Meridian not permitted | Signed in, then account not permitted. Contracts told us Halvorsen would be in by mid April. |   | Open |
| INC0471974 | 2026-04-08 20:17 | E117369 | Dequindre Systems | Home | Home, no VPN | Kestrel papers | Kestrel link ends up at kestrelconf.org and wants member login. |   | Open |
| INC0471979 | 2026-04-09 08:47 | E115561 | Dequindre Systems | Sterling Heights | Office network | Halden desktop | Halden desktop program says no license for this network. The web version asks to buy. |   | Open |
| INC0471988 | 2026-04-09 19:40 | E112075 | Dequindre Systems | Home | Home, no VPN | ErgoBase 503 | Service unavailable all evening. |   | Open |
| INC0471991 | 2026-04-09 20:11 | J3327 | Dequindre Sakai Seating | Home | Home, no VPN | ErgoBase account | Signs me in and then account not permitted. I set H-points for the Toledo line. |   | Open |
| INC0471998 | 2026-04-09 20:38 | C22016 | Agency / contract | Home | Home, no VPN | Veritest, need both | Agency lab tech. Need the codes and the Methods+ procedures. Both go to the Veritest One sign-in now. |   | Open |
| INC0472009 | 2026-04-10 18:22 | E126694 | Dequindre Systems | Home | Home, no VPN | Benchwise link dead | Page can't be reached, tic-proxy.dequindresystems.com. |   | Open |
| INC0472011 | 2026-04-10 19:06 | E120718 | Dequindre Systems | Home | Home, no VPN | Docketry session expired | From your page I always get Your session has expired. If I take the end off the address I get address not recognized. |   | Open |
| INC0472016 | 2026-04-10 20:45 | C21530 | Agency / contract | Home | Home, no VPN | Benchwise not permitted | Got the new address from a coworker, signed in, account not permitted. My GD&amp;T course is assigned by Dequindre. |   | Open |
| INC0472025 | 2026-04-10 23:18 | KIOSK-14 | Plant floor | Highland Park | Kiosk | Kiosk 14 standards PDFs | Third shift. Kiosk 14 by the chemical cage. Data sheets come up fine, weld standard opens the list but the PDF says cannot verify organization. |   | Open |
| INC0472028 | 2026-04-13 10:29 | E131902 | Dequindre Systems | Windsor, Ont. | Office network | Corvane from Windsor | Access denied to Corvane from the Windsor office. HQ people say theirs is being fixed, please include us. | Same as INC0471868 | Open |
| INC0472035 | 2026-04-13 19:13 | H7110 | Halvorsen Thermal | Home | Home, no VPN | SpecHarbor new hire | SpecHarbor works for me. New hire at Halvorsen needs the customer specs as well, what does he do? |   | Open |
| INC0472046 | 2026-04-13 20:26 | E118990 | Dequindre Systems | Home | Home, no VPN | Ostrander book in use | This title is in use by 3 readers. Is that the same fault as the rest? |   | Open |
| INC0472048 | 2026-04-13 21:07 | E123358 | Dequindre Systems | Home | Home, no VPN | NIST chemistry link error | NIST WebBook link says administrator must authorize the host. |   | Open |
| INC0472053 | 2026-04-14 09:33 | C20744 | Agency / contract | Sterling Heights | Office network | NVH Archive at desk | Asks for member sign-in at my desk. Works at home. Agency, acoustics lab. |   | Open |
| INC0472062 | 2026-04-14 12:40 | E110627 | Dequindre Systems | Remote | VPN | TriboDesk both ways | On VPN it asks me to buy. Off VPN it goes round and round asking for cookies. I give up. |   | Open |
| INC0472065 | 2026-04-14 18:35 | J3341 | Dequindre Sakai Seating | Home | Home, no VPN | TermBridge link dead | TermBridge on your page goes to tic-proxy, not found. Need Japanese terms for Sakai drawings. |   | Open |
| INC0472072 | 2026-04-14 19:22 | E129463 | Dequindre Systems | Home | Home, no VPN | Fleetline | Heard we bought Fleetline. Not on the page. |   | Open |
| INC0472083 | 2026-04-15 08:19 | H7077 | Halvorsen Thermal | Auburn Hills | Office network | Northgate at Auburn Hills | Can't even search Northgate here, asks for an account. And does the PDF plug-in work? |   | Open |
| INC0472085 | 2026-04-15 10:50 | J3309 | Dequindre Sakai Seating | Toledo | Office network | Tollgate TR-E reports from the plant | The Tollgate TR-E reports I open from home don't open at the Toledo plant, just an order form. Can you make the plant work too? | Same as building problem? | Open |
| INC0472090 | 2026-04-15 11:27 | E106148 | Dequindre Systems | Remote | VPN | EuroNorm on VPN | Asks for payment per standard on VPN. |   | Open |
| INC0472099 | 2026-04-16 19:58 | C22263 | Agency / contract | Home | Home, no VPN | Kestrel papers | Kestrel wants a member login. Agency, powertrain. | Same as the other Kestrel one | Open |
| INC0472102 | 2026-04-16 20:14 | E127030 | Dequindre Systems | Home | Home, no VPN | RegsTrack from home | From the library page at home RegsTrack wants a subscriber login. Never asked me to sign in with my work account first. |   | Open |
