# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## config.txt

[Open the file](output/config.txt) · text, 9 KB

```
# config.txt for libproxy.dequindresystems.com (EZproxy)
# Dequindre Systems Inc., Technical Library  ext. 4400
#
# 2026-04-20 Complete replacement. Who may open what is taken from the signed
#            agreements, one block per group of people.
#            - On-site and VPN users now come through here like everyone else.
#              Do not put back ExcludeIP (E) lines for our buildings. They leave
#              on the shared gateway address, which no supplier recognizes.
#            - Not here on purpose: Corvane Crash Data (agreement forbids any
#              proxy), TierSight (ended 2026-03-31), Fleetline (starts 2026-05-01).
#            - Due 2026-05-01: add Fleetline for Emp+Halv+Cont, and add Halv to
#              Polymer Review Online.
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
# Busiest two hours in April: 610 on-site machines + 88 proxy sessions = about 700 at once.
# The old limit of 500 would have turned people away. This build runs 4,000 elsewhere.
ML 120
MS 2000
MC 1000
MV 3000

LogFormat %h %l %u %t "%r" %s %b %{ezproxy-session}i
LogFile -strftime ezp%Y%m%d.log
LogSPU -strftime spu%Y%m.log %h %l %u %t "%U" %{ezproxy-spuaccess}i %{ezproxy-groups}i
Option LogSession
Audit Most
AuditPurge 30

# Sign-on is SAML. Rules are in shibuser.txt. Owned by Identity (A. Delgado), do not edit here.
ShibbolethMetadata -EntityID=https://libproxy.dequindresystems.com/sp -File=idp-metadata.xml -Cert=2

# Groups sent by Identity: Emp, Halv, Cont, Jv, and Export on top for cleared people.
# Kiosk is used only in this file. Identity never sends it.

# ---------------------------------------------------------------
# Shop-floor kiosks: no sign-in, for these TWO databases only.
# The A line works on everything below it until the I line turns it off.
# Nothing else may go between A and I: no other agreement allows a
# shared terminal where nobody signs in.
# ---------------------------------------------------------------
Group Kiosk
A 10.40.8.0-10.40.8.255

Group Kiosk+Emp+Halv+Cont+Jv

T HazSheet SDS
U https://www.hazsheet-sds.com/dequindre
HJ https://www.hazsheet-sds.com
DJ hazsheet-sds.com

Group Kiosk+Emp+Halv+Cont

T Northgate Standards
U https://www.northgatestandards.com/
HJ https://www.northgatestandards.com
HJ https://search.northgatestandards.com
HJ https://docs.northgatestandards.com
DJ northgatestandards.com

# Kiosk sign-in exception ends here
I 10.40.8.0-10.40.8.255

# ---------------------------------------------------------------
# Export Compliance cleared list only.
# MUST stay above Tollgate Engineering Library. EZproxy uses the first
# entry that matches, and the DJ line there also matches this host.
# ---------------------------------------------------------------
Group Export

T Tollgate Restricted Reports
U https://restricted.tollgatelibrary.com/
HJ https://restricted.tollgatelibrary.com

# ---------------------------------------------------------------
# Employees, Halvorsen, contractors, Toledo
# ---------------------------------------------------------------
Group Emp+Halv+Cont+Jv

T Tollgate Engineering Library
U https://www.tollgatelibrary.com/
HJ https://www.tollgatelibrary.com
DJ tollgatelibrary.com

T RegsTrack
U https://www.regstrack-global.com/
HJ https://www.regstrack-global.com
HJ https://alerts.regstrack-global.com
DJ regstrack-global.com

T Brightwater Abstracts
U https://www.brightwaterabstracts.com/search
HJ https://www.brightwaterabstracts.com
DJ brightwaterabstracts.com

# Option Cookie after the entry puts normal cookies back. Keep the pair together.
Option DomainCookieOnly
T Ostrander eBooks
U https://books.ostranderpell.com/
HJ https://books.ostranderpell.com
HJ https://reader.ostranderpell.com
DJ ostranderpell.com
Option Cookie

T Great Lakes Business Archive
U https://www.glbusiness-archive.com/
HJ https://www.glbusiness-archive.com
H https://pages.glbusiness-archive.com

# ---------------------------------------------------------------
# Employees, Halvorsen, contractors
# ---------------------------------------------------------------
Group Emp+Halv+Cont

# Read-only site, Codes only. This host and no other: anyone who reaches
# www.veritest-one.com from our address also sees Methods+.
# Do not use DJ veritest-one.com anywhere in this file.
T Veritest Codes (read-only)
U https://read.veritest-one.com/
HJ https://read.veritest-one.com

Option DomainCookieOnly
T Mobility Engineers Digital Library
U https://digital.mobilityengineers.org/
HJ https://digital.mobilityengineers.org
HJ https://papers.mobilityengineers.org
DJ mobilityengineers.org
Option Cookie

# PlastiData support case 88213, 3/30: they need domain cookies only
Option DomainCookieOnly
T PlastiData
U https://www.plastidata-online.net/
HJ https://www.plastidata-online.net
HJ https://sheets.plastidata-online.net
DJ plastidata-online.net
Option Cookie

T CoatFinder
U https://www.coatfinder-db.com/
HJ https://www.coatfinder-db.com
DJ coatfinder-db.com

T Benchwise Video Training
U https://learn.benchwise-video.com/
HJ https://learn.benchwise-video.com
HJ https://stream.benchwise-video.com
DJ benchwise-video.com

# ---------------------------------------------------------------
# Employees, Halvorsen, Toledo
# ---------------------------------------------------------------
Group Emp+Halv+Jv

T ErgoBase
U https://www.ergobase-data.org/
HJ https://www.ergobase-data.org
DJ ergobase-data.org

T TermBridge
U https://www.termbridge-lexicon.com/
HJ https://www.termbridge-lexicon.com
DJ termbridge-lexicon.com

# ---------------------------------------------------------------
# Employees and Halvorsen
# ---------------------------------------------------------------
Group Emp+Halv

T EuroNorm Direct
U https://www.euronorm-direct.eu/
HJ https://www.euronorm-direct.eu
DJ euronorm-direct.eu

T PatentLantern
U https://search.patentlantern.com/
HJ https://search.patentlantern.com
HJ https://images.patentlantern.com
DJ patentlantern.com

# Halvorsen by amendment from 2026-04-15. PDFs moved to mrdn-content.net 2026-04-01.
T Meridian Journals
U https://www.meridianjournals.org/
HJ https://www.meridianjournals.org
HJ https://pdf.mrdn-content.net
HJ https://supp.mrdn-content.net
DJ meridianjournals.org
DJ mrdn-content.net

# Halvorsen by amendment from 2026-04-01. https only since 2026-03-30; the two
# plain H lines keep old http bookmarks working.
T Larkfield Science
U https://www.larkfieldscience.com/
HJ https://www.larkfieldscience.com
HJ https://media.larkfieldscience.com
H www.larkfieldscience.com
H media.larkfieldscience.com
DJ larkfieldscience.com

# Halvorsen by amendment from 2026-04-10
T MarketRidge
U https://www.marketridge-data.com/
HJ https://www.marketridge-data.com
DJ marketridge-data.com

# ---------------------------------------------------------------
# Employees and contractors. Halvorsen not covered.
# ---------------------------------------------------------------
Group Emp+Cont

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

# Codes and Methods+ together. The two veritest-standards.com hosts only
# forward here and are switched off 2026-06-30. Remove them then.
T Veritest One
U https://www.veritest-one.com/
HJ https://www.veritest-one.com
HJ https://static.veritest-one.com
HJ https://id.veritest-one.com
HJ https://codes.veritest-standards.com
HJ https://methods.veritest-standards.com

# Moved 2026-04-06. The old address forwards for 90 days.
T Kestrel Conference Proceedings
U https://www.kestrelconf.org/
HJ https://www.kestrelconf.org
HJ https://papers.kestrelconf.org
DJ kestrelconf.org
HJ https://www.kestrelproceedings.org
H https://papers.kestrelproceedings.org

T AlloyBase
U https://www.alloybase-materials.com/
HJ https://www.alloybase-materials.com
HJ https://curves.alloybase-materials.com
DJ alloybase-materials.com

T TriboDesk
U https://app.tribodesk.com/
HJ https://app.tribodesk.com
H https://cdn.tribodesk.com

T Halden Fatigue Suite (web)
U https://web.haldenfatigue.com/
HJ https://web.haldenfatigue.com

T Teardown Atlas
U https://www.teardown-atlas.com/
HJ https://www.teardown-atlas.com
HJ https://photos.teardown-atlas.com
DJ teardown-atlas.com

T Motorline Forecast
U https://dashboards.motorline-forecast.com/
HJ https://dashboards.motorline-forecast.com
HJ https://api.motorline-forecast.com
DJ motorline-forecast.com

T Docketry
U https://research.docketry-legal.com/home
HJ https://research.docketry-legal.com
DJ docketry-legal.com

# Halvorsen joins 2026-05-01
T Polymer Review Online
U https://www.polymerreview-online.com/
HJ https://www.polymerreview-online.com
DJ polymerreview-online.com

# end
```

## databases.html

[Open the file](output/databases.html) · web page, 30 KB

```
Find a database | Technical Library 

 Find a database

 Find your question, check that your employer is listed beside it, and press the button. Bookmarks saved before April 20 may ask you to pay or sign up. Open the database from here and save a new one.

  Will I have to sign in?   |   A to Z by name   |   If it does not open 

   What is in this chemical, and what do I do if it spills?
  HazSheet SDS.  Safety data sheets for every chemical on our plant inventories. Open to everyone who works at our sites. Shop-floor kiosks need no sign-in.

 Open safety data sheets 

 Who employs you?

 Go by who pays you, not by your badge or building. Choose one and the page shows what you can open.

  Show everything 
  Dequindre Systems 
  Halvorsen Thermal 
  Dequindre Sakai (Toledo) 
  Agency or contractor 
 
  What do you need?
   Standards, codes and customer specs 
  Regulations and recalls 
  Material, coating and lubricant data 
  Testing, durability, crash and people fit 
  Papers, journals and books 
  Competitors, suppliers and markets 
  Patents and court cases 
  Training and translation 
  
  Standards, codes and customer specs

  What does the standard say? Fasteners, welding, test methods, quality systems
  Northgate Standards.  Full text of national and industry standards.
  Searching works. The copy-protected PDFs do not open yet,  on any computer. Planned fix: Monday, April 27. After that they open on our network or on VPN, so from home turn on VPN before you open one.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open Northgate Standards  Not open to you 

  What does the code require? Pressure, electrical and vehicle components
  Veritest Codes (read-only).  Current and superseded codes, to read on screen. No PDF download. Dequindre employees: use Veritest One, below, for PDFs.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open Veritest Codes  Not open to you 

  The same codes with PDF download, for Dequindre employees
  Veritest One.  Replaces the old Veritest Codes and Methods+ sites.

  Dequindre employees only 

  Open Veritest One  Not open to you 

  What does the customer require? Vehicle makers’ specs and supplier quality manuals
  SpecHarbor.  Engineering specifications and supplier manuals from 14 vehicle makers.

  Dequindre, Agency  Not Halvorsen or Toledo 

  Open SpecHarbor  Not open to you 

  Which European standard applies?
  EuroNorm Direct.  Harmonised European standards, in English and German.

  Dequindre, Halvorsen  Not Toledo or Agency 

  Open EuroNorm Direct  Not open to you 

  Regulations and recalls

  What are the safety or emissions rules in each country?
  RegsTrack.  Vehicle regulations for 62 countries, with comparison tables and change alerts.

  Dequindre, Halvorsen, Toledo, Agency 

  Open RegsTrack 

  What is the exact wording of a U.S. transportation regulation?
  eCFR, Title 49.  Official text, including the federal motor vehicle safety standards.

  Everyone.  Free public site, no sign-in

  Open eCFR, Title 49 

  Has this vehicle or part been recalled?
  NHTSA Recalls.  U.S. government recall lookup.

  Everyone.  Free public site, no sign-in

  Open NHTSA Recalls 

  Material, coating and lubricant data

  How strong is this steel or alloy? What is the equivalent grade?
  AlloyBase.  Properties of 48,000 metals and alloys, with stress-strain curves.
 The AlloyBase panel inside CATIA is still down. Planned fix: Monday, April 27. Use this site until then.

  Dequindre employees only 

  Open AlloyBase  Not open to you 

  Which plastic or foam will do the job?
  PlastiData.  Processing and mechanical data for 31,000 plastics and foams, with supplier contacts.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open PlastiData  Not open to you 

  Which coating, plating or paint will resist corrosion?
  CoatFinder.  Search by base material and salt-spray hours.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open CoatFinder  Not open to you 

  How much friction or wear will these two surfaces have?
  TriboDesk.  Friction, wear and lubricant data, with a pairing calculator.

  Dequindre employees only 

  Open TriboDesk  Not open to you 

  What are the thermal or chemical properties of a pure substance?
  NIST Chemistry WebBook.  U.S. government thermochemical data.

  Everyone.  Free public site, no sign-in

  Open NIST WebBook 

  Testing, durability, crash and people fit

  How do I run this lab test, and what is a pass?
  Veritest Methods+.  Step-by-step methods with worked data and acceptance limits. Now inside Veritest One.

  Dequindre employees only 

  Open Veritest Methods+  Not open to you 

  How many cycles before it cracks?
  Halden Fatigue Suite.  Fatigue-life curves and durability calculations, in the browser.
 The desktop program needs a personal license key. The library is arranging them. Use the web version until yours arrives.

  Dequindre employees only 

  Open Halden web  Not open to you 

  What is making that noise or vibration?
  NVH Archive.  Noise, vibration and harshness test papers and sound files.

  Dequindre, Agency  Not Halvorsen or Toledo 

  Open NVH Archive  Not open to you 

  Will people fit, reach and sit properly?
  ErgoBase.  Body measurements, reach and posture data for seats and workstations.

  Dequindre, Halvorsen, Toledo  Not Agency 

  Open ErgoBase  Not open to you 

  What happened in a crash test like ours?
  Corvane Crash Data.  Sensor traces, film and injury measures for 9,400 tests.
  Closed until Monday, April 27 (planned date).  After that, anyone can open it while inside one of our U.S. buildings, Auburn Hills included. The agreement does not allow home, VPN, Windsor or Toledo.

  Anyone inside our U.S. buildings,  from April 27

  Open Corvane from April 27, in the building  

  How are vehicles really driven and charged?
  Fleetline Telematics Data.  Duty-cycle and charging data from 200,000 vehicles.
  Opens Friday, May 1. 

  Dequindre, Halvorsen, Agency  Not Toledo 

  Opens May 1  Not open to you 

  Papers, journals and books

  I need to read up on an engineering topic. Where do I start?
  Tollgate Engineering Library.  Start here. Journals, handbooks and technical reports: our broadest source.

  Dequindre, Halvorsen, Toledo, Agency 

  Open Tollgate 

  What has anyone published on this?
  Brightwater Abstracts.  Index to 11 million papers, reports and patents. Shows what exists and links to the full text elsewhere.

  Dequindre, Halvorsen, Toledo, Agency 

  Open Brightwater 

  Technical papers on vehicles and powertrains
  Mobility Engineers Digital Library.  Papers, recommended practices and conference papers.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open Mobility Engineers  Not open to you 

  I need a textbook or handbook
  Ostrander eBooks.  6,200 engineering titles to read online.
 Three readers per book at once. If it is in use, try again in 20 minutes. Choose Return when you finish. You can download chapters of up to 40 pages.

  Dequindre, Halvorsen, Toledo, Agency 

  Open Ostrander eBooks 

  Research on mechanical engineering, controls or batteries
  Meridian Journals.  Peer-reviewed journals, full text from 1997.

  Dequindre, Halvorsen  Not Toledo or Agency 

  Open Meridian Journals  Not open to you 

  Research on chemistry, thermal science or electrochemistry
  Larkfield Science.  Journals, full text from 2005.

  Dequindre, Halvorsen  Not Toledo or Agency 

  Open Larkfield Science  Not open to you 

  Papers from engineering conferences
  Kestrel Conference Proceedings.  40 conferences a year, from 1988. Now called Kestrel Conferences.

  Dequindre employees only 

  Open Kestrel  Not open to you 

  Review articles on plastics, foams and elastomers
  Polymer Review Online.  Reviews and trade literature.
 Halvorsen employees: opens to you on Friday, May 1.

  Dequindre employees only 

  Open Polymer Review  Not open to you 

  U.S. Department of Energy research reports
  OSTI.GOV.  Government-funded energy research.

  Everyone.  Free public site, no sign-in

  Open OSTI.GOV 

  TR-E series reports under U.S. export controls
  Tollgate Restricted Reports.  For people Export Compliance has cleared, and nobody else. Never forward or share a report.

  Cleared people only 

  Open Restricted Reports  Not open to you 

  Competitors, suppliers and markets

  How did a competitor build it? What does it weigh and cost?
  Teardown Atlas.  Vehicle teardowns: part photographs, weights, costs, materials.
 Confidential. Do not show the content to agency, Halvorsen or Toledo colleagues.

  Dequindre employees only 

  Open Teardown Atlas  Not open to you 

  How many vehicles will be built, where and when?
  Motorline Forecast.  Monthly production forecasts by plant, platform and region.
 10 people at once.  Sign out when you finish.  Closing the tab holds your seat for 30 minutes.

  Dequindre employees only 

  Open Motorline Forecast  Not open to you 

  Who is this company? How big is this market?
  MarketRidge.  Company profiles, market sizes and industry reports.
  May still refuse you.  The supplier has to update our address first. The library is chasing it.

  Dequindre, Halvorsen  Not Toledo or Agency 

  Open MarketRidge  Not open to you 

  What has been in the Detroit business news?
  Great Lakes Business Archive.  Detroit and regional business news from 1974.

  Dequindre, Halvorsen, Toledo, Agency 

  Open Great Lakes Archive 

  Is this supplier in financial trouble?
  TierSight.  Supplier risk scores and tier-2 mapping.
  Closed.  The subscription ended March 31 and has not been renewed. Mid-May at the earliest. MarketRidge has company profiles.

  Nobody  at present

  Closed 

  Patents and court cases

  Has someone already patented this?
  PatentLantern.  Patents from 105 offices, with families, citations and legal status.

  Dequindre, Halvorsen  Not Toledo or Agency 

  Open PatentLantern  Not open to you 

  U.S. patents only, open to everyone
  USPTO Patent Public Search.  The U.S. patent office’s own search.

  Everyone.  Free public site, no sign-in

  Open USPTO search 

  Has this kind of product been to court?
  Docketry.  U.S. decisions, product-liability dockets and filings.
  May still refuse you.  The supplier has to update our address first. The library is chasing it.

  Dequindre employees only 

  Open Docketry  Not open to you 

  Training and translation

  I need to learn CAD, GD&T, statistics or lab safety
  Benchwise Video Training.  Short video courses.

  Dequindre, Halvorsen, Agency  Not Toledo 

  Open Benchwise  Not open to you 

  What is the technical term in another language?
  TermBridge.  Dictionaries in English, German, Japanese, Spanish and Mandarin.

  Dequindre, Halvorsen, Toledo  Not Agency 

  Open TermBridge  Not open to you 

   Will I have to sign in?

  Company computer, in the building or on VPN  No. It opens. 

  Home computer, phone, or an agency’s own laptop  Yes. Use your work account, then approve the prompt on your phone. You do not need VPN, except to open Northgate PDFs. 

  Shop-floor kiosk  No, but only HazSheet and Northgate open there. 

  If it does not open

  “Not permitted”  That supplier’s agreement does not cover your employer. Ask the library for another source. 

  Asks you to buy, subscribe or log in as a member  You probably came from an old bookmark or a search engine. Use the button on this page. 

  Anything else  Contact the library, below. 

  Know the name? A to Z
   AlloyBase 
  Benchwise Video Training 
  Brightwater Abstracts 
  CoatFinder 
  Corvane Crash Data 
  Docketry 
  eCFR, Title 49 
  ErgoBase 
  EuroNorm Direct 
  Fleetline Telematics Data 
  Great Lakes Business Archive 
  Halden Fatigue Suite 
  HazSheet SDS 
  Kestrel Conference Proceedings 
  Larkfield Science 
  MarketRidge 
  Meridian Journals 
  Mobility Engineers Digital Library 
  Motorline Forecast 
  NHTSA Recalls 
  NIST Chemistry WebBook 
  Northgate Standards 
  NVH Archive 
  OSTI.GOV 
  Ostrander eBooks 
  PatentLantern 
  PlastiData 
  Polymer Review Online 
  RegsTrack 
  SpecHarbor 
  Teardown Atlas 
  TermBridge 
  TierSight 
  Tollgate Engineering Library 
  Tollgate Restricted Reports 
  TriboDesk 
  USPTO Patent Public Search 
  Veritest Codes 
  Veritest Methods+ 
  Veritest One 
   
  Technical Library.  Ext. 4400,  techlibrary@dequindresystems.com . 2nd floor, 4100 Dequindre Tower, Detroit. Monday to Friday, 7:30 to 5:00. Page updated April 20, 2026.
```

## memo.docx

[Open the file](output/memo.docx) · Word document, 41 KB

**MEMO**

**To:** Lauren Richards, Manager, Technical Library **From:** Library systems and web **Date:** Friday, April 17, 2026  
**Re:** Database access: what changes Monday, and what I need from you

From 6:00 a.m. Monday, people in our buildings and on VPN get back in, provided they start from the new page. Of the 49 tickets, 25 are fixed then and 3 partly. Three things wait for Network on April 26: protected Northgate PDFs, the AlloyBase panel in CATIA, and Corvane.

##### Act on this first: export-controlled reports were open

A March 31 tidy-up of the Tollgate entry opened the TR-E reports to everyone who can sign in. From April 1 to 16, **11 people not on the cleared list opened the site 25 times, and shop-floor kiosks did twice**. The log shows visits, not which reports. I have not seen the March log. Monday’s file closes it, but **it stays open until that file loads. If you can reach Systems this weekend, ask them to load it at once; the page can follow on Monday.** The agreement gives us 2 business days from knowing. Counted from today, that is Tuesday, April 21. But ticket INC0472085 mentioned it on Wednesday, so Tollgate could say it is today. Send it as early as you can.

##### For Roger Cook, 8:30 Monday

**“You won’t have to sign in.”** On a company computer in the building or on VPN, sign-on happens silently. He clicks and he is in. Motorline works at his desk from 6:00 Monday, using the button on the new page. His old bookmark will still ask him to subscribe. Only personal devices and agencies’ own laptops get a sign-in page.

**Why there is a sign-on at all.** Suppliers used to recognize our buildings. Since March 28 we share an internet address with other companies, so they cannot. And the building never told them who was asking: Motorline covers Dequindre employees only, not the agency, Halvorsen or Toledo people who work alongside his.

**Say no to the fixed route his office asked for.** It would open Motorline to anyone in the building and could not start before April 26. We have three routes, and all three are needed for things the proxy cannot carry. **Warn him** that Motorline has 10 seats and a closed tab holds one for 30 minutes, so his people must sign out. **Ask him** for the names and company emails of the 23 Halden desktop users, and, if the agency benchmarking team is his, to tell them Teardown Atlas is closed to them.

##### What went wrong, and what I changed

- **Buildings and VPN.** The proxy file still sent on-site people straight to suppliers, who no longer know our address. Everyone now goes through the proxy. I raised its limit from 500 to 2,000 sessions, because about 700 people may use it at once. **Please do not give suppliers 203.0.113.0/24, as Network suggests.** Other companies use that address and could get in on our agreements.

- **Supplier moves we missed.** Veritest, Kestrel, Larkfield and Meridian’s PDFs have new addresses, now in. Veritest’s suggested entry would show Methods+ to everyone, so Halvorsen and agency staff get its read-only Codes site.

- **Who gets what.** Groups did not match the agreements. I reset every one. Kiosks had opened employees-only databases without sign-in; they now get only HazSheet and Northgate.

- **One setting left on** after PlastiData caused the cookie loops in CoatFinder, PatentLantern and TriboDesk. **Eight links** on the old page were wrong.

##### What you send or chase

| **By**                     | **To**                                                                             | **What to say**                                                                                                                                                                                                                                                                             |
|----------------------------|------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon a.m.                   | Export Compliance                                                                  | “Between April 1 and 16 these accounts, not on your list, opened Tollgate’s TR-E site: e110388, e117940, e126013, c22870, c23391, c24418, h7205, j3309, j3387, j3412, j3466. Kiosks did so on April 4 and 7. Access is closed. What do you need from us, and may we contact them?”          |
| **Tue, Apr 21** at latest  | Tollgate (TL-0131)                                                                 | “A setup error let people who were not cleared reach Restricted Reports from March 31. We have found 27 visits so far. It was corrected on \[date loaded\]. Please send your record of reports opened from 198.51.100.40 since March 28.”                                                   |
| Mon; limit **Fri, Apr 24** | Corvane (TL-0166)                                                                  | “Access through our proxy, including from home, was switched on in error on March 29. We count 44 visits from April 1 to 16. It has stopped. Please remove 198.51.100.40 from our account.” The notice period is 5 business days, and our own notes record this on April 2, so do not wait. |
| **Wed, Apr 22, noon**      | Michael Bradley, Network                                                           | “Please route these three around the gateway on April 26, for these ranges only. Motorline does not need one.” Form entries are below.                                                                                                                                                      |
| Mon; chase Wed             | MarketRidge (support@marketridge-data.com), Docketry (accounts@docketry-legal.com) | “Our proxy address changed on March 28. Please replace 198.51.100.12 with 198.51.100.40 and confirm by reply.” Both databases refuse everyone until they do.                                                                                                                                |
| Mon                        | Northgate                                                                          | “Our network change stops LockLeaf from opening your PDFs until April 26. Can you give us a stopgap that does not depend on our network address?”                                                                                                                                           |
| When Roger replies         | Halden                                                                             | “Please issue named-user keys for these 23 employees.” Free, one business day.                                                                                                                                                                                                              |
| **Fri, May 1**             | Teardown Atlas, SpecHarbor, Motorline, PlastiData, NVH, Polymer Review, TermBridge | “A setup error let people outside the agreement open \[name\] \[n\] times from April 1 to 16. It stopped April 20.” Counts, in that order: 16, 11, 4, 4, 1, 1, 1. The limit is 10 business days. SpecHarbor’s vehicle makers audit.                                                         |
| Mon                        | Christine Day                                                                      | “Please agree the notice wording. Before March 28 our buildings opened everything to Halvorsen, Toledo and agency staff. Do we report that too? Please also chase Veritest Methods+, unanswered since March 20. Must each employee sign Teardown Atlas’s Schedule 2?”                       |
| Mon                        | Toledo plant manager                                                               | “Your employees have eight: Tollgate, RegsTrack, Brightwater, Ostrander, HazSheet, Great Lakes, ErgoBase and TermBridge. The other agreements do not cover a 50/50 company. PlastiData and EuroNorm close to you on Monday.”                                                                |
| Mon                        | Austin Delgado                                                                     | “Cont does not show whose contractor someone is. How many work for Toledo or Halvorsen? Some agreements cover only Dequindre’s.” I cannot separate them in the file.                                                                                                                        |
| Mon, after checks          | Kayla Singh                                                                        | Send tickets.xlsx. “Start the replies now. Hold INC0472085 until I release it, and INC0471951 until I have seen Roger.”                                                                                                                                                                     |

| **Route form: host**        | **Port** | **Inside ranges (all /16)**                     | **Why**                                                |
|-----------------------------|----------|-------------------------------------------------|--------------------------------------------------------|
| drm.northgatestandards.com  | 443      | 10.10, 10.20, 10.30, 10.40, 10.60, 10.70, 10.90 | Protected PDFs: 620 people and the kiosks. Not Toledo. |
| api.alloybase-materials.com | 443      | 10.10, 10.20, 10.30, 10.40, 10.70, 10.90        | 164 CATIA seats. Not Halvorsen or Toledo.              |
| data.corvanesafety.org      | 443      | 10.10, 10.20, 10.30, 10.40, 10.60               | U.S. buildings only. Not Windsor, Toledo or VPN.       |

##### What you decide

- **The three routes, by noon Wednesday.** I recommend the three above. Miss the form and they wait for a later window.

- **AlloyBase for Halvorsen, \$21,400 a year.** I would not approve it yet. 21 Auburn Hills computers tried it from April 1 to 16, so there is demand. Ask Halvorsen to make the case and find the money.

- **More Motorline seats, \$9,200 each a year.** Wait. Two-thirds of April’s attempts came from on site or VPN, where it was failing, so expect more “seats in use” from Monday. Let Kayla count them to mid-May, then decide.

- **Renewals coming up:** Kestrel ends May 31, PlastiData June 14, Larkfield June 30. I saw nothing in the folder about renewing them.

##### Who will notice on Monday

- **Everyone on site:** bookmarks that go straight to a supplier still ask for money. They need the new page. This will be the most common call.

- **Lose access:** Halvorsen (SpecHarbor, NVH, and Polymer Review until May 1); Toledo (PlastiData, EuroNorm); agency (Teardown Atlas, TermBridge); anyone using Corvane at home; uncleared TR-E users; kiosks (all but HazSheet and Northgate).

- **Gain access:** Halvorsen (Meridian; MarketRidge once it updates); Toledo (RegsTrack, ErgoBase); agency (Mobility Engineers, Benchwise).

- **Still waiting:** Northgate PDFs, the CATIA panel and Corvane (April 26); Halden desktop; MarketRidge; Docketry; TierSight (mid-May at best).

##### Before you rely on it

I checked every group, location and database against the rules with a script, but I could not run EZproxy or open supplier sites. **At 6:05 Monday have someone check four things:** Motorline opens on a company computer at HQ with no sign-in page (on-site people have not used the proxy before); an uncleared person is refused Tollgate Restricted; a cleared person gets in; a kiosk opens HazSheet. If the uncleared person gets in, have Systems delete the line “DJ tollgatelibrary.com” and restart. Some Tollgate pages may then break. **On May 1** Fleetline opens and Halvorsen joins Polymer Review. That needs a new file and page, so please book Systems for 6:00 that morning.

## tickets.xlsx

[Open the file](output/tickets.xlsx) · Excel workbook, 21 KB

**Sheet: Tickets**

| Ticket | Short description | Result | Reply to paste | When | Cause | What happens | For the desk | Requester ID | Company | Location | Connection | Opened | Description | Desk notes | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INC0471806 | Northgate PDFs won't open | Fixed April 26 | Your plug-in is fine, and there is nothing to reinstall. Northgate stopped recognizing our network after the March 28 move. Searching works from Monday, but protected PDFs will not open until a network change planned for Sunday, April 26. Please try again on Monday, April 27. | Planned Sun, Apr 26 (Network change window). Tell people Mon, Apr 27. | Each time a protected PDF opens, the LockLeaf plug-in contacts Northgate directly from the computer, so it shows the gateway address. It cannot use the proxy. | Network routes the LockLeaf check around the gateway. | Keep open to Apr 27. Stop reinstalling LockLeaf for this fault. | E104882 | Dequindre Systems | Sterling Heights | Office network | 2026-03-30 09:12 | Search is OK but when I open the PDF Acrobat says LockLeaf cannot verify your organization. Was fine Friday. | Reinstalled plug-in. Same. | Open |
| INC0471813 | Tollgate wants a credit card | Fixed Monday | You are right, we do subscribe. Tollgate stopped recognizing our building after the network move. That is fixed. Please open Tollgate from the library's new Find a database page on the intranet, not from an old bookmark. You should go straight in. | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. | On-site users go through the proxy, which Tollgate recognizes. | Send Monday after the all-clear. Close when the person confirms. | E118207 | Dequindre Systems | Detroit HQ | Office network | 2026-03-30 10:41 | Clicking any article gives Buy this article \$45. I thought we subscribed. |   | Open |
| INC0471824 | AlloyBase not working at Halvorsen | Not covered | AlloyBase is not open to Halvorsen employees. Our agreement covers Dequindre Systems employees only, and Halvorsen has not been added. For metals data, try the handbooks in Tollgate Engineering Library, which is open to you. The library (ext. 4400) can suggest other sources. | No date | Not the building fault. The AlloyBase agreement covers Dequindre Systems employees only. Adding Halvorsen costs extra and has not been approved. | Stays closed to Halvorsen. | Send, then close. Not the same as the building tickets. | H7041 | Halvorsen Thermal | Auburn Hills | Office network | 2026-03-31 13:27 | We were told we'd get the parent company databases. AlloyBase shows only the free preview. | Same as the others? | Open |
| INC0471826 | Larkfield says I have no access | Fixed Monday | Larkfield changed its web address and our link was out of date. It is corrected. Please open Larkfield Science from the library's new Find a database page on the intranet and sign in with your work account. The PDFs should open without a charge. | Mon, Apr 20, 6:00 a.m. | Larkfield moved to https on March 30. Our link and proxy entry still had the old http address, so people dropped off the proxy on arrival. | New address in the proxy file and on the page. | Send Monday after the all-clear. Close when the person confirms. | E121964 | Dequindre Systems | Home | Home, no VPN | 2026-03-31 20:05 | Link on the library page opens Larkfield but our company name is gone from the top and PDFs are \$39.95. At home. | Cleared cache | Open |
| INC0471831 | RegsTrack subscriber login | Fixed Monday | RegsTrack is open to Toledo employees, at the plant and at home. We had left Toledo out by mistake. Please open it from the library's new Find a database page on the intranet. That includes the comparison tables for FMVSS 207. We are sorry you had to wait. | Mon, Apr 20, 6:00 a.m. | Two causes. The building fault, and Toledo was missing from the RegsTrack group although the agreement covers it (companies we own 50% or more of). | Toledo added. On-site users go through the proxy. | Send Monday after the all-clear. Close when the person confirms. Send early: the person needed it the week of Apr 1. | J3318 | Dequindre Sakai Seating | Toledo | Office network | 2026-04-01 08:52 | RegsTrack asks for a subscriber login at the plant. We need the FMVSS 207 comparison this week. |   | Open |
| INC0471840 | Not permitted, Mobility Engineers | Fixed Monday | Your manager is right. Agency staff are covered for the Mobility Engineers Digital Library, and your account now has access. Please open it from the library's new Find a database page on the intranet and sign in as before. | Mon, Apr 20, 6:00 a.m. | The proxy entry left out agency staff. The agreement covers temporary staff and contract engineers. | Agency staff added. | Send Monday after the all-clear. Close when the person confirms. | C20917 | Agency / contract | Home | Home, no VPN | 2026-04-01 19:48 | I sign in and get a page saying my account is not permitted to use this database. My manager says agency staff on our program are covered. |   | Open |
| INC0471843 | Veritest codes asks me to buy | Fixed Monday | Veritest has moved to a new site called Veritest One, and our link was out of date. Please open Veritest One from the library's new Find a database page on the intranet and sign in with your work account. You do not need to buy anything. | Mon, Apr 20, 6:00 a.m. | Veritest moved to a new platform, Veritest One, on April 1. Our proxy and page still had the old addresses. | New platform added for Dequindre employees. | Send Monday after the all-clear. Close when the person confirms. | E109335 | Dequindre Systems | Home | Home, no VPN | 2026-04-01 21:10 | Goes to a page headed Veritest One and wants me to log in or buy. |   | Open |
| INC0471850 | Teardown Atlas stopped | Not covered | Teardown Atlas is not open to agency staff. The supplier's agreement limits it to Dequindre Systems employees, so it should not have been available to you before, and from Monday it is closed at home as well. Please do not share anything you saved from it. If your work depends on it, speak to your … | Mon, Apr 20, 6:00 a.m. | The Teardown Atlas agreement bars agency and contract workers. It was opened to them by mistake on March 27; before that it opened on site because the supplier recognized the building. | Closed to agency staff everywhere, home included. | Send Monday, then close. Opening at home was our mistake, not a workaround to suggest. | C22451 | Agency / contract | Sterling Heights | Office network | 2026-04-02 10:08 | I had this at my desk all winter. Now it asks me to subscribe. I'm with the agency benchmarking group. | User says works from home | Open |
| INC0471861 | Meridian locked on VPN | Fixed Monday | You described it exactly: on VPN, Meridian could not tell you were with us. That is fixed, so VPN on or off should both work. Please open Meridian Journals from the library's new Find a database page on the intranet. | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. | VPN users go through the proxy. | Send Monday after the all-clear. Close when the person confirms. Stop telling people to stay off VPN. | E113470 | Dequindre Systems | Remote | VPN | 2026-04-02 11:16 | On VPN I get Purchase access. If I drop VPN and use the library page it works. Is that backwards? | Told user to stay off VPN | Open |
| INC0471863 | TierSight expired? | Opens later | The banner is correct. Our TierSight subscription ended on March 31 and has not been renewed. It will be the middle of May at the earliest, and we have no firm date. MarketRidge has company profiles; it is waiting for an update from the supplier, so please check its entry on the library's Find a … | Mid-May at the earliest. Renewal is with Purchasing. | Not a fault. Our TierSight subscription ended March 31 and has not been renewed. | Closed, and taken out of the proxy. | Send, then close. | E130116 | Dequindre Systems | Detroit HQ | Office network | 2026-04-02 14:20 | Banner reads Your organization's subscription has ended. |   | Open |
| INC0471868 | Corvane works at home, not at work | Fixed April 26 | It was the wrong way round. The Corvane agreement allows use only inside our U.S. buildings, so home access was a mistake and stops on Monday, April 20. Access from your desk at HQ needs a network change planned for Sunday, April 26. Please try it there on Monday, April 27. We are sorry about the … | Home closes Mon, Apr 20. At the desk: planned Sun, Apr 26; tell people Mon, Apr 27. | Corvane allows use only inside our U.S. buildings and forbids proxy, VPN and home use. At HQ the gateway address is refused. Home use was switched on by mistake March 29. | Home access ends Monday. Network routes Corvane around the gateway for U.S. buildings. | Keep open to Apr 27. | E107714 | Dequindre Systems | Detroit HQ | Office network | 2026-04-02 15:36 | Corvane opens fine from my kitchen. From my desk at HQ, access denied. Surely that's the wrong way round. |   | Open |
| INC0471877 | Meridian PDF charge | Fixed Monday | Meridian moved its PDFs to a new address that our system did not know. It does now. Please open Meridian Journals from the library's new Find a database page on the intranet and try the PDF again. There should be no charge. | Mon, Apr 20, 6:00 a.m. | Meridian moved its PDFs to a new address, pdf.mrdn-content.net, on April 1. The proxy did not know it. | New PDF address added. | Send Monday after the all-clear. Close when the person confirms. | E127751 | Dequindre Systems | Home | Home, no VPN | 2026-04-02 20:33 | Article page opens and says Access provided by Dequindre. Press PDF, new page, \$42. |   | Open |
| INC0471880 | CoatFinder loop | Fixed Monday | Your browser was fine. A setting on our side was blocking CoatFinder's cookies, and it is corrected. Please close your browser, then open CoatFinder from the library's new Find a database page on the intranet. | Mon, Apr 20, 6:00 a.m. | A cookie setting added for PlastiData on March 30 was not switched off after it, so it broke the databases listed below it in the file. | Setting now applies only where it is needed. | Send Monday after the all-clear. Close when the person confirms. | E116028 | Dequindre Systems | Home | Home, no VPN | 2026-04-02 21:02 | Keeps saying cookies must be enabled and sends me back to the start. They are enabled. Tried Edge and Chrome. | Cookies confirmed on | Open |
| INC0471887 | eCFR link error | Fixed Monday | eCFR is a free government site and our link to it was wrong. Please use the link on the library's new Find a database page on the intranet. It opens directly, with no sign-in. | Mon, Apr 20, 6:00 a.m. | Our page sent a free public site through the proxy, which does not carry it. | Page links straight to eCFR. | Send Monday after the all-clear. Close when the person confirms. | E122693 | Dequindre Systems | Home | Home, no VPN | 2026-04-03 19:27 | The eCFR link on your page gives an error about the host needing to be authorized by the administrator. It's a government website? |   | Open |
| INC0471898 | Whole building can't get in (Homer Mason) | Fixed Monday | It was not just your group: suppliers stopped recognizing all our buildings after the network move. From 6:00 a.m. Monday, Tollgate, Mobility Engineers and RegsTrack open in the building without a sign-in page on company computers. Please ask your team to open them from the library's new Find a … | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. Covers Tollgate, Mobility Engineers and RegsTrack for about 90 people. | On-site users go through the proxy. We cannot whitelist the building: the gateway address is shared with other companies. | HIGH. Send first on Monday. Tell the 6 linked walk-ups too. | E102256 | Dequindre Systems | Sterling Heights | Office network | 2026-04-06 08:31 | Homer Mason here for seat structures, about 90 people. Tollgate, Mobility Engineers, RegsTrack all ask for money in the building. All fine from home. Can somebody just whitelist our building? | HIGH. Linked 6 walk-ups. | Open |
| INC0471900 | MarketRidge for Halvorsen | Waiting on supplier | Halvorsen was added to our MarketRidge agreement on April 10, so you are covered. One step is left: MarketRidge has to register our new address, and the library is chasing them. Until then you may see the public page or a refusal. We will tell you when it works. | No date. The library is chasing MarketRidge from Mon, Apr 20. | Three causes. Halvorsen was not yet in the proxy group (amendment signed April 10), the building fault, and MarketRidge has not registered our new proxy address. | First two fixed Monday. Still refused until MarketRidge updates our address. | Keep open. Not only the building problem. | H7126 | Halvorsen Thermal | Auburn Hills | Office network | 2026-04-06 13:44 | Was told we were being added to MarketRidge. Still get the public page. | Same as building problem? | Open |
| INC0471905 | MarketRidge address not recognized | Waiting on supplier | You did nothing wrong. MarketRidge has not yet registered our new address, and the library is chasing them. We will tell you as soon as it works. | No date. The library is chasing MarketRidge from Mon, Apr 20. | The proxy address changed on March 28. MarketRidge still has the old one and has not answered our March 27 request. | Refused until MarketRidge registers 198.51.100.40. | Keep open. | E125530 | Dequindre Systems | Home | Home, no VPN | 2026-04-06 19:15 | MarketRidge says 198.51.100.40 is not a recognized address. I'm at home and signed in. |   | Open |
| INC0471914 | Brightwater link broken | Fixed Monday | The link on our page was faulty. Please use the Brightwater Abstracts button on the library's new Find a database page on the intranet, which is corrected. | Mon, Apr 20, 6:00 a.m. | The Brightwater link on our page was written in a form the proxy cannot read. | Link corrected. | Send Monday after the all-clear. Close when the person confirms. | E119083 | Dequindre Systems | Home | Home, no VPN | 2026-04-06 20:22 | Clicking Brightwater on the library page gives an error about the link, not the Brightwater page. A friend's bookmark works. |   | Open |
| INC0471917 | AlloyBase inside CATIA | Fixed April 26 | AlloyBase stopped recognizing our network after the March 28 move. The panel inside CATIA needs a network change planned for Sunday, April 26, so please try it again on Monday, April 27. Until then you can use the AlloyBase website instead, from the library's new Find a database page on the … | Planned Sun, Apr 26 (Network change window). Tell people Mon, Apr 27. | The AlloyBase panel contacts the supplier directly from the computer, so it shows the gateway address. It cannot use the proxy. | Network routes the panel around the gateway. The AlloyBase website works from Monday. | Keep open to Apr 27. | E114902 | Dequindre Systems | Detroit HQ | Office network | 2026-04-07 09:55 | The AlloyBase panel in CATIA says License server refused this address. Four of us in body structures. |   | Open |
| INC0471924 | PlastiData at Toledo | Not covered | PlastiData is not open to Toledo employees. The agreement covers companies Dequindre owns more than half of, and the Toledo company is owned 50/50. It opened in February only because the supplier recognized our building address. Tollgate Engineering Library is open to you and is the best place to … | Mon, Apr 20, 6:00 a.m. | The PlastiData agreement covers companies we own more than half of. We own exactly 50% of Toledo. It worked in February only because the supplier recognized our building address. | Closed to Toledo, at home as well. | Send, then close. | J3302 | Dequindre Sakai Seating | Toledo | Office network | 2026-04-07 10:12 | PlastiData asks us to subscribe. It worked here in February. |   | Open |
| INC0471935 | TermBridge for a colleague | Not covered | We cannot set your colleague up, and we have to correct your own access. TermBridge is limited to regular employees of the Dequindre companies. Agency staff were let in by mistake, and that stops on Monday, April 20. We are sorry for the inconvenience. The library (ext. 4400) can suggest another … | Mon, Apr 20, 6:00 a.m. | The TermBridge agreement covers regular employees only, not agency staff. The proxy let agency staff in by mistake. | The colleague cannot be added, and this person loses access too. | Send Monday, then close. | C21188 | Agency / contract | Home | Home, no VPN | 2026-04-07 18:30 | TermBridge is working for me. Another agency engineer starts Monday, can he be set up the same way? |   | Open |
| INC0471937 | PatentLantern won't let me in | Fixed Monday | Your browser was fine. A setting on our side was blocking PatentLantern's cookies, and it is corrected. Please close your browser, then open PatentLantern from the library's new Find a database page on the intranet. | Mon, Apr 20, 6:00 a.m. | Same cookie setting as CoatFinder (INC0471880). | Setting now applies only where it is needed. | Send Monday after the all-clear. Close when the person confirms. | E111846 | Dequindre Systems | Home | Home, no VPN | 2026-04-07 20:49 | Accept cookies, page reloads, accept cookies, page reloads. | Cleared cookies, same | Open |
| INC0471942 | Motorline all seats in use | No fault | This one is a real limit. Our Motorline subscription allows 10 people at once. Closing the tab keeps a seat busy for 30 minutes, so please use Sign out when you finish. If it is full, try again in half an hour. The library is watching how often this happens. | Now | Not a fault. Motorline allows 10 people at once. A closed tab holds its seat for 30 minutes. | The limit stays. The page now asks people to sign out. | Send, then close. Log repeats: the library needs the count. | E128845 | Dequindre Systems | Home | Home, no VPN | 2026-04-07 21:36 | All 10 seats are in use, try later. Third time this week. |   | Open |
| INC0471951 | Motorline - R. Cook | Fixed Monday | Motorline now opens at your desk. Please use the Motorline button on the library's new Find a database page on the intranet. On your company computer you will not see a sign-in page. Please save a new bookmark, because the old one will still ask you to subscribe. | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. He asks for a fixed route, which would open an employees-only database to anyone in the building. | Opens on his company computer with no sign-in page. No fixed route. | VIP. Do not send until Lauren Richards has seen him, 8:30 Monday. | E100014 | Dequindre Systems | Detroit HQ | Office network | 2026-04-08 07:58 | Roger Cook. Motorline dashboard asks me to subscribe from my own office. I should not have to sign in to anything in this building. Michael's group say they can hard-wire an address, please have them do mine. | VIP | Open |
| INC0471954 | Polymer Review | Opens later | Halvorsen joins our Polymer Review agreement on May 1. Until then it is open to Dequindre Systems employees only. Please try again on Friday, May 1, from the library's Find a database page. | Fri, May 1 | The Halvorsen amendment for Polymer Review starts May 1. The building fault is not the reason. | Halvorsen added on May 1. | Keep open to May 1. Not the building problem. | H7158 | Halvorsen Thermal | Auburn Hills | Office network | 2026-04-08 11:03 | Polymer Review wants payment per article here. | Same as building problem? | Open |
| INC0471961 | Business Archive link | Fixed Monday | Yes, tic-proxy is the old system and our link still pointed to it. It is corrected. Please open Great Lakes Business Archive from the library's new Find a database page on the intranet. | Mon, Apr 20, 6:00 a.m. | Our link still contained the old proxy name, tic-proxy, which no longer exists. | Link corrected. | Send Monday after the all-clear. Close when the person confirms. | E124417 | Dequindre Systems | Home | Home, no VPN | 2026-04-08 18:54 | Great Lakes Business Archive gives an error naming tic-proxy. Isn't that the old one? |   | Open |
| INC0471972 | Meridian not permitted | Fixed Monday | Contracts was right. Halvorsen joined our Meridian agreement on April 15, and your account now has access. Please open Meridian Journals from the library's new Find a database page on the intranet and sign in as before. | Mon, Apr 20, 6:00 a.m. | The Halvorsen amendment took effect April 15. The proxy group had not been updated. | Halvorsen added. | Send Monday after the all-clear. Close when the person confirms. | H7093 | Halvorsen Thermal | Home | Home, no VPN | 2026-04-08 19:20 | Signed in, then account not permitted. Contracts told us Halvorsen would be in by mid April. |   | Open |
| INC0471974 | Kestrel papers | Fixed Monday | Kestrel has moved to a new web address and our link was out of date. Please open Kestrel from the library's new Find a database page on the intranet and sign in with your work account. You do not need a member login. | Mon, Apr 20, 6:00 a.m. | Kestrel moved to kestrelconf.org on April 6. Our proxy and page had the old address. | New address added for Dequindre employees. | Send Monday after the all-clear. Close when the person confirms. | E117369 | Dequindre Systems | Home | Home, no VPN | 2026-04-08 20:17 | Kestrel link ends up at kestrelconf.org and wants member login. |   | Open |
| INC0471979 | Halden desktop | Partly fixed Monday | The web version works from Monday: please open Halden Fatigue Suite from the library's new Find a database page on the intranet. For the desktop program you will get a personal license key, which works on any network. Please email your name and company email address to … | Web: Mon, Apr 20, 6:00 a.m. Desktop: one business day after the library sends Halden the names. | Two causes. The web version has the building fault. The desktop program checks its license directly from the computer and cannot use the proxy. | Web version opens Monday. Desktop program gets a personal license key instead. | Keep open until the key works. | E115561 | Dequindre Systems | Sterling Heights | Office network | 2026-04-09 08:47 | Halden desktop program says no license for this network. The web version asks to buy. |   | Open |
| INC0471988 | ErgoBase 503 | No fault | ErgoBase was down for everyone on the evening of April 9, from 6:10 to 11:45 p.m. The supplier fixed it that night. Please try again, and tell us if you still have trouble. | Restored Thu, Apr 9, 11:45 p.m. | Not ours. ErgoBase was down worldwide on April 9, from 6:10 to 11:45 p.m. The supplier has fixed it. | Nothing to change. | Send, then close. | E112075 | Dequindre Systems | Home | Home, no VPN | 2026-04-09 19:40 | Service unavailable all evening. |   | Open |
| INC0471991 | ErgoBase account | Fixed Monday | ErgoBase is open to Toledo employees. We had left Toledo out by mistake, and your account now has access. Please open it from the library's new Find a database page on the intranet and sign in as before. | Mon, Apr 20, 6:00 a.m. | Toledo was missing from the ErgoBase group although the agreement covers it (50% or larger stake). Not the April 9 outage: the account was refused after sign-in. | Toledo added. | Send Monday after the all-clear. Close when the person confirms. | J3327 | Dequindre Sakai Seating | Home | Home, no VPN | 2026-04-09 20:11 | Signs me in and then account not permitted. I set H-points for the Toledo line. |   | Open |
| INC0471998 | Veritest, need both | Partly fixed Monday | You can read the codes from Monday: please open Veritest Codes (read-only) from the library's new Find a database page on the intranet. It has the full text but no PDF download. The Methods+ procedures are limited to Dequindre Systems employees, so we cannot give you access. If your lab work … | Mon, Apr 20, 6:00 a.m. Methods+: no date | Veritest moved to a new platform (as INC0471843). Agency staff are covered for Codes but not for Methods+, and the main site shows both, so they use the read-only Codes site. | Codes open Monday, to read on screen. Methods+ stays closed. | Send Monday. Close when codes open. | C22016 | Agency / contract | Home | Home, no VPN | 2026-04-09 20:38 | Agency lab tech. Need the codes and the Methods+ procedures. Both go to the Veritest One sign-in now. |   | Open |
| INC0472009 | Benchwise link dead | Fixed Monday | That link pointed to a system we have switched off. It is corrected. Please open Benchwise from the library's new Find a database page on the intranet and sign in with your work account. | Mon, Apr 20, 6:00 a.m. | Our link still pointed to the old proxy, tic-proxy. | Link corrected. | Send Monday after the all-clear. Close when the person confirms. | E126694 | Dequindre Systems | Home | Home, no VPN | 2026-04-10 18:22 | Page can't be reached, tic-proxy.dequindresystems.com. |   | Open |
| INC0472011 | Docketry session expired | Waiting on supplier | You found both problems. The expired session came from a faulty link on our page, now corrected. The other message means Docketry has not yet registered our new address, and the library is chasing them. We will tell you when it works. | No date. The library is chasing Docketry from Mon, Apr 20. | Two causes. Our link contained an expired session. Docketry also has not registered our new proxy address. | Link fixed Monday. Still refused until Docketry updates our address. | Keep open. | E120718 | Dequindre Systems | Home | Home, no VPN | 2026-04-10 19:06 | From your page I always get Your session has expired. If I take the end off the address I get address not recognized. |   | Open |
| INC0472016 | Benchwise not permitted | Fixed Monday | Agency staff are covered for Benchwise, and your account now has access. Please open it from the library's new Find a database page on the intranet and sign in as before. Your GD&amp;T course should be there. | Mon, Apr 20, 6:00 a.m. | The proxy entry left out agency staff. The agreement covers temporary workers and contractors. | Agency staff added. | Send Monday after the all-clear. Close when the person confirms. | C21530 | Agency / contract | Home | Home, no VPN | 2026-04-10 20:45 | Got the new address from a coworker, signed in, account not permitted. My GD&amp;T course is assigned by Dequindre. |   | Open |
| INC0472025 | Kiosk 14 standards PDFs | Fixed April 26 | The kiosk is fine. Data sheets and standards searches keep working, with no sign-in. Protected standards PDFs, including the weld standard, will not open until a network change planned for Sunday, April 26. Please try again on Monday, April 27. If the floor needs a weld standard before then, the … | Planned Sun, Apr 26 (Network change window). Tell people Mon, Apr 27. | Same LockLeaf fault as INC0471806. Safety data sheets are not affected. | Network routes the LockLeaf check around the gateway, kiosks included. | Keep open to Apr 27. Tell the third-shift supervisor: nobody can reply from a kiosk account. | KIOSK-14 | Plant floor | Highland Park | Kiosk | 2026-04-10 23:18 | Third shift. Kiosk 14 by the chemical cage. Data sheets come up fine, weld standard opens the list but the PDF says cannot verify organization. |   | Open |
| INC0472028 | Corvane from Windsor | Not covered | Corvane cannot be opened from Windsor. The agreement covers only our buildings in the United States, so the fix for HQ will not include your office. You may use it while you are at one of our U.S. sites, from Monday, April 27 (planned date). | No date | Corvane allows use only inside our buildings in the United States. Windsor is in Canada. | Stays closed in Windsor. | Send, then close. Not the same as INC0471868. | E131902 | Dequindre Systems | Windsor, Ont. | Office network | 2026-04-13 10:29 | Access denied to Corvane from the Windsor office. HQ people say theirs is being fixed, please include us. | Same as INC0471868 | Open |
| INC0472035 | SpecHarbor new hire | Not covered | SpecHarbor is not open to Halvorsen employees yet, so we cannot set up your new colleague. Your own access was given by mistake and stops on Monday, April 20. Adding Halvorsen is being discussed with the supplier, but there is no date. We are sorry, as we know you use it. Please contact the library … | Mon, Apr 20, 6:00 a.m. No date for Halvorsen to be added. | The SpecHarbor agreement covers Dequindre Systems only until an amendment adds Halvorsen. It is not signed. The proxy let Halvorsen in by mistake. | The new hire cannot be added, and this person loses access too. | Send Monday, then close. | H7110 | Halvorsen Thermal | Home | Home, no VPN | 2026-04-13 19:13 | SpecHarbor works for me. New hire at Halvorsen needs the customer specs as well, what does he do? |   | Open |
| INC0472046 | Ostrander book in use | No fault | This is not the same fault. Each Ostrander book can be open to three readers at once. It frees up when someone chooses Return, or after 20 minutes without activity, so please try again shortly. You can also download a chapter of up to 40 pages to keep. | Now | Not a fault. Each book can be open to 3 readers at once. | The limit stays. The page now explains it. | Send, then close. | E118990 | Dequindre Systems | Home | Home, no VPN | 2026-04-13 20:26 | This title is in use by 3 readers. Is that the same fault as the rest? |   | Open |
| INC0472048 | NIST chemistry link error | Fixed Monday | NIST WebBook is a free government site and our link to it was wrong. Please use the link on the library's new Find a database page on the intranet. It opens directly, with no sign-in. | Mon, Apr 20, 6:00 a.m. | Our page sent a free public site through the proxy, which does not carry it. | Page links straight to NIST. | Send Monday after the all-clear. Close when the person confirms. | E123358 | Dequindre Systems | Home | Home, no VPN | 2026-04-13 21:07 | NIST WebBook link says administrator must authorize the host. |   | Open |
| INC0472053 | NVH Archive at desk | Fixed Monday | You are covered for NVH Archive, at your desk as well as at home. Please open it from the library's new Find a database page on the intranet. On a company computer you go straight in. On your agency's own laptop you sign in as you do at home. | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. | On-site users go through the proxy. Agency staff are covered. | Send Monday after the all-clear. Close when the person confirms. | C20744 | Agency / contract | Sterling Heights | Office network | 2026-04-14 09:33 | Asks for member sign-in at my desk. Works at home. Agency, acoustics lab. |   | Open |
| INC0472062 | TriboDesk both ways | Fixed Monday | Please do not give up. You had two separate faults, one on VPN and one off it, and both are fixed. Please close your browser, then open TriboDesk from the library's new Find a database page on the intranet. It should work with VPN on or off. | Mon, Apr 20, 6:00 a.m. | Two causes. On VPN, the building fault. Off VPN, the PlastiData cookie setting (as INC0471880). | Both fixed. | Send Monday after the all-clear. Close when the person confirms. | E110627 | Dequindre Systems | Remote | VPN | 2026-04-14 12:40 | On VPN it asks me to buy. Off VPN it goes round and round asking for cookies. I give up. |   | Open |
| INC0472065 | TermBridge link dead | Fixed Monday | That link pointed to a system we have switched off. It is corrected, and Toledo employees are covered. Please open TermBridge from the library's new Find a database page on the intranet and sign in with your work account. Japanese is included. | Mon, Apr 20, 6:00 a.m. | Our link still pointed to the old proxy, tic-proxy. | Link corrected. Toledo employees are covered. | Send Monday after the all-clear. Close when the person confirms. | J3341 | Dequindre Sakai Seating | Home | Home, no VPN | 2026-04-14 18:35 | TermBridge on your page goes to tic-proxy, not found. Need Japanese terms for Sakai drawings. |   | Open |
| INC0472072 | Fleetline | Opens later | You heard right. Fleetline is signed, and access starts on Friday, May 1. You will find it on the library's Find a database page that day. | Fri, May 1 | Not a fault. The Fleetline agreement starts May 1. | Opens May 1. Listed on the page now. | Send, then close. | E129463 | Dequindre Systems | Home | Home, no VPN | 2026-04-14 19:22 | Heard we bought Fleetline. Not on the page. |   | Open |
| INC0472083 | Northgate at Auburn Hills | Partly fixed Monday | Halvorsen is covered for Northgate, and you can search from Monday: please open it from the library's new Find a database page on the intranet. Protected PDFs will not open until a network change planned for Sunday, April 26. Please try those on Monday, April 27, when the plug-in should work at … | Search: Mon, Apr 20, 6:00 a.m. PDFs: planned Sun, Apr 26 (Network change window). Tell people Mon, Apr 27. | Two causes. The building fault stops search. The LockLeaf fault (as INC0471806) stops the PDFs. | Search works Monday. Network then routes the LockLeaf check around the gateway, Auburn Hills included. | Keep open to Apr 27. | H7077 | Halvorsen Thermal | Auburn Hills | Office network | 2026-04-15 08:19 | Can't even search Northgate here, asks for an account. And does the PDF plug-in work? |   | Open |
| INC0472085 | Tollgate TR-E reports from the plant | Not covered | We cannot open the TR-E reports at the plant. They are limited to people cleared by Export Compliance, and your account is not on that list. From Monday, April 20, they will not open from home either. Please do not use, forward or delete any you have saved. Lauren Richards in the Technical Library … | Mon, Apr 20, 6:00 a.m. | Not the building fault. TR-E reports are only for people cleared by Export Compliance. All cleared people today are Dequindre Systems employees. | Closed at home as well as at the plant. | HOLD. Do not send or discuss until Lauren Richards says so. | J3309 | Dequindre Sakai Seating | Toledo | Office network | 2026-04-15 10:50 | The Tollgate TR-E reports I open from home don't open at the Toledo plant, just an order form. Can you make the plant work too? | Same as building problem? | Open |
| INC0472090 | EuroNorm on VPN | Fixed Monday | EuroNorm stopped recognizing people on VPN after the network move. That is fixed. Please open EuroNorm Direct from the library's new Find a database page on the intranet, with VPN on or off. You should not be asked to pay. | Mon, Apr 20, 6:00 a.m. | On-site and VPN traffic now leaves on a shared gateway address the supplier does not recognize. The proxy was still sending people on our network straight to the supplier. | VPN users go through the proxy. | Send Monday after the all-clear. Close when the person confirms. | E106148 | Dequindre Systems | Remote | VPN | 2026-04-15 11:27 | Asks for payment per standard on VPN. |   | Open |
| INC0472099 | Kestrel papers | Not covered | Kestrel is not open to agency staff. The supplier's agreement covers Dequindre Systems employees only. For powertrain papers, please try the Mobility Engineers Digital Library, which is open to you from Monday, or Tollgate Engineering Library. Both are on the library's Find a database page. | No date | The Kestrel agreement excludes contractors. The address change (INC0471974) is a separate matter. | Stays closed to agency staff. | Send, then close. Not the same as INC0471974. | C22263 | Agency / contract | Home | Home, no VPN | 2026-04-16 19:58 | Kestrel wants a member login. Agency, powertrain. | Same as the other Kestrel one | Open |
| INC0472102 | RegsTrack from home | Fixed Monday | Our link skipped the sign-in step, so RegsTrack did not know you were with us. It is corrected. Please open RegsTrack from the library's new Find a database page on the intranet and sign in with your work account when asked. | Mon, Apr 20, 6:00 a.m. | Our page linked straight to RegsTrack and skipped the proxy, so there was no work sign-in. | Link corrected. | Send Monday after the all-clear. Close when the person confirms. | E127030 | Dequindre Systems | Home | Home, no VPN | 2026-04-16 20:14 | From the library page at home RegsTrack wants a subscriber login. Never asked me to sign in with my work account first. |   | Open |

**Sheet: How to use**

| Library database tickets: how to use this list |   |   |
|---|---|---|
| •  Send nothing before 6:00 a.m. on Monday, April 20. Wait for the library to say the new file is loaded and checked. |   |   |
| •  Two replies wait for Lauren Richards: INC0472085 (hold until she releases it) and INC0471951 (after 8:30 Monday). |   |   |
| •  On new calls, ask first: did you open it from the new page? A bookmark straight to the supplier will still ask for money in our buildings and on VPN. |   |   |
| •  Then check the page for who the database covers. Go by employer, not badge or building. |   |   |
| •  Never give a supplier our gateway address (203.0.113.x), and do not promise anyone a fixed network route. |   |   |
| Result | Tickets | What it means |
| Fixed Monday | 25 | Works from 6:00 a.m., April 20, from the new page. |
| Partly fixed Monday | 3 | One part works Monday. The reply says what does not. |
| Fixed April 26 | 4 | Needs the Network change window on Sunday, April 26. The date is planned until Network confirms it. |
| Waiting on supplier | 3 | Our side is fixed. The supplier still has to register our new address. |
| Opens later | 3 | Starts May 1, or waiting for a renewal (TierSight). |
| Not covered | 8 | The supplier's agreement does not cover this person or place. |
| No fault | 3 | A seat or reader limit, or a supplier outage that is over. |
| Total | 49 |   |
