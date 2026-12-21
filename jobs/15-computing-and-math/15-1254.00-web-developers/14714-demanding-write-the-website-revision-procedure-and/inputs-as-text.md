# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-16\_Terminal\_changes\_CONFIDENTIAL.eml

[Open the file](inputs/2026-04-16_Terminal_changes_CONFIDENTIAL.eml) · email, 1 KB

```
From: Homer Franklin <hfranklin@quindarofreight.com>
To: Katherine Duncan <kduncan@quindarofreight.com>
Cc: Raymond Boyd <rboyd@quindarofreight.com>
Date: Thu, 16 Apr 2026 07:48:00 -0500
Subject: Terminal changes (CONFIDENTIAL in part)

Katherine,

Two terminals.

ST. JOSEPH. Roof replacement. All St. Joe freight runs out of the Kansas City terminal from Wednesday May 13, and we go back to St. Joe on Monday July 20. This one is public, customers have had letters. Send anyone who opens the St. Joseph page to the Kansas City page for the duration.

JOPLIN. This one is not public. Joplin closes for good. Last day of operation is Friday June 5, last pickups 5:00 p.m., and from Monday June 8 Springfield handles the freight. The people who work at Joplin will be told in person on Thursday May 28 at 2:00 p.m. They have not been told and neither has anyone at Springfield. HR, Raymond and I know, and now you. The page notice can go up once that meeting is done, say 2:30. Customers need the Joplin page right through the last day.

I do not want one of my dock people learning this from a website, a list or an email. Put it in the request file the way you have to, but keep it to the web team.

Homer Franklin
Director, Network Operations
```

## 2026-04-17\_RE\_Tariff\_QMF\_100-G\_web\_requirements.eml

[Open the file](inputs/2026-04-17_RE_Tariff_QMF_100-G_web_requirements.eml) · email, 3 KB

```
From: Stephanie Boudreaux <sboudreaux@quindarofreight.com>
To: Helen Carr <hcarr@quindarofreight.com>, Katherine Duncan <kduncan@quindarofreight.com>
Cc: Opal Harris <oharris@quindarofreight.com>
Date: Fri, 17 Apr 2026 11:52:00 -0500
Subject: RE: Tariff QMF 100-G, effective June 1

Helen, Katherine,

Helen's dates are fine with me. What Legal needs from the website:

- Our contracts and the back of the bill of lading say the rules tariff is "published at www.quindarofreight.com/tariffs/qmf-100-rules-tariff.pdf". We have about 400,000 printed bills of lading in the terminals with that address on them. The address stays, and whoever opens it gets the tariff in effect at that moment.

- A shipment is governed by the tariff in effect on the day we picked it up. Claims come in for nine months after delivery and suits can follow two years after we decline one. So 100-F has to stay on the site, complete and dated, after 100-G takes over. Last January 100-E simply vanished and I had to get it from a customer.

- Contract customers are owed notice on the website at least 15 calendar days before a rules change takes effect. The notice has to say what is changing and when.

- Anything that states or limits our liability, promises a service level, or changes tariff or terms wording comes to me as well as to the owner of the page. I need three working days with final text. I do not need to see dock hours.

I am in trial prep and then trial from Monday May 11 through Friday May 22, with no access to speak of and nobody who can sign for me. I'm in through Friday May 8 and back on Tuesday May 26.

The insurance certificate: the broker will send me the new one by May 22 and I'll approve it and pass it on the morning of the 26th. The old one runs out at midnight on May 31.

Stephanie Boudreaux
Associate General Counsel


-----Original Message-----
From: Helen Carr <hcarr@quindarofreight.com>
Sent: Wednesday, April 15, 2026 2:20 PM
To: Stephanie Boudreaux <sboudreaux@quindarofreight.com>; Katherine Duncan <kduncan@quindarofreight.com>
Cc: Opal Harris <oharris@quindarofreight.com>
Subject: Tariff QMF 100-G, effective June 1

Both,

Rules Tariff QMF 100-G replaces 100-F at 12:01 a.m. Central, Monday June 1. Final PDF and the text of the notice reach you by close of business Friday May 1. It must not be in force on the site a minute before that, and it must be there before we start rating the morning's pickups at 5:00.

What changes in 100-G:
  Item 910   Free storage time goes from 48 hours to 24 hours
  Item 560   Limited-access delivery charge, new list of locations
  Item 720   Reweigh and inspection charge
  Item 166   Maximum liability on used machinery

Separately, fuel. The national diesel average comes out Monday afternoon, or Tuesday afternoon when the Monday is a federal holiday. My people load the table first thing Tuesday, or as soon as they have the number in a holiday week. The new percentage applies to pickups from 12:01 a.m. Wednesday either way.

The rating system's fuel feed changes with the June 8 table. From that feed on the percentage arrives in a field called fuel_surcharge_pct. The field the website reads today, fuel_pct, stops coming the same day. I have asked for the website to match.

Helen Carr
Director, Pricing and Tariffs
```

## 2026-04-22\_RE\_web\_revision\_rules\_and\_slots.eml

[Open the file](inputs/2026-04-22_RE_web_revision_rules_and_slots.eml) · email, 2 KB

```
From: Nathan Luna <nluna@quindarofreight.com>
To: Katherine Duncan <kduncan@quindarofreight.com>
Cc: Raymond Boyd <rboyd@quindarofreight.com>
Date: Wed, 22 Apr 2026 16:11:00 -0500
Subject: RE: Web revision rules and slots

Katherine,

Slots are in the calendar file. What you have is Wednesdays and Fridays at 10:00, 90 minutes each, less the freeze days and holidays. I don't limit how many changes go in one. Tell me the number and that is what we run.

Three things for whoever takes over.

1. The Friday slots. If Raymond's rule goes in I give them to the TMS team the same day, and we will not get them back this quarter. I have no view. I just need to know by May 1.

2. I'm out from Thursday May 14 through Friday May 22. The platform duty engineer can run a normal code release without me. Nobody but me applies edge-cache.yaml or the security headers, so nothing of that kind moves while I'm away. Back Tuesday the 26th.

3. The MyQuindaro portal is not on our slots. Their releases are Tuesday May 19 and Tuesday June 16, and they take changes until noon the Tuesday before. The portal pulls our header from /shared/v1/header.js by that exact address. It's written into their page shell, so pointing it anywhere else is a change on their side.

Nathan Luna
Platform Engineering


-----Original Message-----
From: Raymond Boyd <rboyd@quindarofreight.com>
Sent: Monday, April 20, 2026 8:37 AM
To: Katherine Duncan <kduncan@quindarofreight.com>
Cc: Nathan Luna <nluna@quindarofreight.com>; Helen Carr <hcarr@quindarofreight.com>
Subject: Web revision rules and slots

Katherine,

Before the new procedure is written I want two rules in it.

First, no releases on a Friday. November 14 was a Friday, March 6 was a Friday, March 13 was a Friday. I can see the pattern from here.

Second, two approvers on every change, whatever it is. The liability page was wrong twice this winter and nobody caught it.

I'm told you want to see the log before agreeing. Fine. If the log says otherwise, show me on one page, with numbers, and tell me what you would do instead. If it doesn't, they go in on May 4.

I also hear there is more in the queue than will fit before the Memorial Day freeze. I don't want the list. I want to know what slips, whose it is, and why that one.

Raymond Boyd
Vice President, Customer Technology
```

## WRP-02\_Website\_Revision\_Procedure\_2023.docx

[Open the file](inputs/WRP-02_Website_Revision_Procedure_2023.docx) · Word document, 38 KB

#### WRP-02 Website Revision Procedure

Applies to www.quindarofreight.com. Replaces WRP-01 (2019). Questions to the Webmaster.

##### 1. Requesting a change

Send the request to web-requests@quindarofreight.com. Say what page, what should change and when you need it. Allow ten business days.

The Webmaster logs the request, gives it a number and decides whether it is Content or Development.

##### 2. Approval

Every request needs the approval of the requester's department head by email. Requests touching more than one department need both. Some departments ask for a second approver as a matter of course and that is up to them.

The Webmaster does not start until approval is received.

##### 3. Content changes

> 1\. Open the page in the CMS and make the change.
>
> 2\. Preview.
>
> 3\. Publish. To publish later, put the date in the publishAt field.
>
> 4\. Purge the CDN if the change does not show.
>
> 5\. Reply to the requester that it is done.

##### 4. Development changes

> 1\. Build the change on a branch and show the requester on staging.
>
> 2\. When accepted, merge to main.
>
> 3\. Everything in main goes out in the weekly train, Friday. If the week was busy the train may be split.
>
> 4\. Purge the CDN.
>
> 5\. If the release breaks something, roll it back.

##### 5. Emergencies

If the site is broken or something on it is seriously wrong, call the Webmaster. The fix is made on the production branch and goes out right away. Approval is after the fact.

##### 6. Tariffs and other PDFs

Always overwrite the old file under the same name so that links do not break. Then purge the CDN.

Do not keep old versions on the site. They confuse customers.

##### 7. Images

Save the new image over the old one and purge.

##### 8. Pages that are no longer needed

Delete the page and add a 301 redirect to the nearest page, or to the home page if there is none.

##### 9. Telling people

Each Monday at 8:00 a.m. the coming week's changes are posted on the intranet (Departments \> Customer Technology \> Website) and emailed to ALL-TERMINALS so dispatch and customer service are not surprised.

##### 10. Contacts

| **Role**        | **Name**              | **When**       |
|-----------------|-----------------------|----------------|
| Webmaster       | K. Duncan             | Business hours |
| Backup          | None                  |                |
| CDN and servers | Platform on-call desk | 24 hours       |

##### Revisions

| **No.** | **Date**       | **Change**                                                                                 |
|---------|----------------|--------------------------------------------------------------------------------------------|
| WRP-01  | June 2019      | First issue                                                                                |
| WRP-02  | March 13, 2023 | Weekly train moved from Thursday to Friday. CMS section added.                             |
| Note    | January 2026   | Month-end freeze applies, see release calendar. Wednesday slots added. Not yet written in. |

## Website\_incident\_reviews\_Aug2025-Mar2026.docx

[Open the file](inputs/Website_incident_reviews_Aug2025-Mar2026.docx) · Word document, 39 KB

#### Website incident reviews

Reviews written up for website incidents that reached a customer or an executive. Smaller ones are in the change log only. All times Central.

##### IR-25-07 Last week's fuel percentage on the site

| **Release** | **When**                       | **Written by** |
|-------------|--------------------------------|----------------|
| PUB-25-094  | Tue Aug 12 to Wed Aug 13, 2025 | O. Harris      |

**What happened.** Fuel table due by 8:00 a.m. Tuesday was published at 8:04. A shipper phoned at 7:20 a.m. Wednesday reading us last week's percentage off the page. We opened the editor and the right number was there. By the time we had finished looking, about 8:10, the page was right too.

**Cost.** Two rebilled invoices, \$212.40.

**Cause recorded.** Late publish by Web Content.

**Actions.** Opal to publish by 8:00 without exception. Calendar reminder set for 7:40. (Open the page after publishing as well: done from October on, sometimes still shows the old figure for a while.)

##### IR-25-11 Pickup form would not submit

| **Release** | **When**                                 | **Written by** |
|-------------|------------------------------------------|----------------|
| RC-25-087   | Fri Nov 14, 2025, 3:10 p.m. to 6:34 p.m. | N. Luna        |

**What happened.** Weekly train, nine changes. The pickup form stopped submitting. Around 140 pickups were phoned in instead. Three of the nine changes touched the form or the styles it uses and each had passed on staging by itself. It took two hours to find the one that did it. We rolled back all nine.

**Cause recorded.** Interaction between two changes in the same release.

**Discussion.** R. Boyd asked whether Friday releases should stop. Not decided.

**Actions.** Staging to be refreshed weekly. Friday question left open.

##### IR-26-01 Tariff 100-F: early, then late

| **Release**            | **When**                      | **Written by** |
|------------------------|-------------------------------|----------------|
| PUB-26-002, PUB-26-003 | Sun Jan 4 to Fri Jan 16, 2026 | K. Duncan      |

**What happened.** Two things. The notice page was set to publish on January 5 and was live at 6:00 p.m. on Sunday January 4, with the new charges on it. Then the tariff itself was replaced at 7:30 a.m. Monday, over the old file, and the CDN purged at 7:31. I checked from two networks and had 100-F both times. From that day until January 16 eleven customers sent us pages from 100-E that they said they had just opened from our site. All eleven were regular users of the page.

**Cost.** Pricing honored 100-E charges on 63 shipments, \$9,480.

**Cause recorded.** First part: date entered wrongly. Second part: customers' own computers.

**Actions.** Customer Service has a script asking callers to clear their browser. Set dates more carefully.

##### IR-26-02 Limits of liability page reverted

| **Release**           | **When**                       | **Written by** |
|-----------------------|--------------------------------|----------------|
| EMG-26-002, RC-26-010 | Wed Jan 21 to Wed Feb 11, 2026 | K. Duncan      |

**What happened.** Wrong per-pound wording found January 21 and corrected that afternoon as an emergency fix on production. On February 4 a two-change release went out, one of them a links block on the same page. On February 11 Claims found the wrong wording back. Corrected again.

**Cost.** One claim settled at the higher figure, \$3,150. Legal was not pleased.

**Cause recorded.** Page not checked after release.

**Actions.** Claims to look at the page after every release.

##### IR-26-03 Accessorial charges table blank

| **Release** | **When**                                  | **Written by** |
|-------------|-------------------------------------------|----------------|
| RC-26-021   | Fri Mar 13, 2026, 10:30 a.m. to 3:42 p.m. | N. Luna        |

**What happened.** Six changes. One renamed the charge field in the content model so it matched the rating system, and changed the page to read the new name. A different change in the release broke the home page footer, so we rolled back at 10:52. The footer came back. The accessorial table, which had been fine until then, went blank and stayed blank. Helen's group retyped 118 charges in the afternoon.

**Cause recorded.** Rollback incomplete.

**Actions.** Platform to look at whether rollback can be made more complete. No date.

## change\_log\_Apr2025-Mar2026.csv

[Open the file](inputs/change_log_Apr2025-Mar2026.csv) · CSV table, 99 KB

| change\_no | release\_no | lane | submitted | approved | approvals | released\_date | released\_time\_ct | department | path | description | release\_result | hours\_to\_put\_right | result\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG-0001 | PUB-25-001 | CONTENT | 2025-04-01 | 2025-04-01 | 1 | 2025-04-01 | 07:52 | Pricing | /data/fuel-table.json | Weekly fuel surcharge table | OK |   |   |
| CHG-0002 | PUB-25-002 | CONTENT | 2025-03-30 | 2025-04-01 | 1 | 2025-04-01 | 11:25 | Customer Technology | /faq | FAQ: storage | OK |   |   |
| CHG-0003 | PUB-25-003 | CONTENT | 2025-03-26 | 2025-03-28 | 1 | 2025-04-01 | 13:05 | Marketing | /terminals/des-moines-hours | Terminal details: Des Moines hours | OK |   |   |
| CHG-0004 | EMG-25-001 | EMERGENCY | 2025-04-01 | 2025-04-01 | 1 | 2025-04-01 | 17:40 | Pricing | /login | MyQuindaro link broken | OK |   |   |
| CHG-0005 | RC-25-001 | CODE | 2025-03-28 | 2025-04-01 | 1 | 2025-04-02 | 13:00 | Pricing | / | Home page: service map tile | OK |   |   |
| CHG-0006 | RC-25-001 | CODE | 2025-04-02 | 2025-04-02 | 1 | 2025-04-02 | 13:00 | Customer Technology | /careers/\* | Careers: job list block | OK |   |   |
| CHG-0007 | EMG-25-002 | EMERGENCY | 2025-04-02 | 2025-04-02 | 1 | 2025-04-02 | 13:25 | Claims | /pickup | Pickup form not submitting | OK |   |   |
| CHG-0008 | PUB-25-004 | CONTENT | 2025-04-01 | 2025-04-03 | 1 | 2025-04-03 | 11:45 | Legal | /news/new-doors-at-wichita | News post: new doors at Wichita | OK |   |   |
| CHG-0009 | RC-25-002 | CODE | 2025-03-28 | 2025-04-02 | 1 | 2025-04-03 | 16:12 | Network Operations | /careers/\* | Careers: driver pay block | OK |   |   |
| CHG-0010 | RC-25-002 | CODE | 2025-04-03 | 2025-04-03 | 1 | 2025-04-03 | 16:12 | Customer Technology | /terminals/\* | Terminal page: door count block | OK |   |   |
| CHG-0011 | EMG-25-003 | EMERGENCY | 2025-04-04 | 2025-04-04 | 1 | 2025-04-04 | 07:45 | Claims | /login | MyQuindaro link broken | OK |   |   |
| CHG-0012 | PUB-25-005 | CONTENT | 2025-03-29 | 2025-04-04 | 2 | 2025-04-04 | 14:12 | Customer Technology | /news/new-doors-at-wichita | News post: new doors at Wichita | OK |   |   |
| CHG-0013 | RC-25-003 | CODE | 2025-03-29 | 2025-04-01 | 1 | 2025-04-04 | 15:12 | Human Resources | / | Home page: alert bar position | OK |   |   |
| CHG-0014 | RC-25-003 | CODE | 2025-04-01 | 2025-04-04 | 1 | 2025-04-04 | 15:12 | Legal | /quote | Quote form: pallet count default | OK |   |   |
| CHG-0015 | RC-25-003 | CODE | 2025-03-23 | 2025-04-02 | 2 | 2025-04-04 | 15:12 | Network Operations | /services/\* | Service page: guarantee wording block | OK |   |   |
| CHG-0016 | RC-25-003 | CODE | 2025-04-01 | 2025-04-02 | 1 | 2025-04-04 | 15:12 | Legal | /claims/\* | Claims form: attachment size | OK |   |   |
| CHG-0017 | PUB-25-006 | CONTENT | 2025-04-08 | 2025-04-08 | 1 | 2025-04-08 | 07:53 | Pricing | /data/fuel-table.json | Weekly fuel surcharge table | OK |   |   |
| CHG-0018 | RC-25-004 | CODE | 2025-04-05 | 2025-04-07 | 1 | 2025-04-08 | 12:40 | Pricing | / | Home page: promo tile | OK |   |   |
| CHG-0019 | PUB-25-007 | CONTENT | 2025-04-07 | 2025-04-08 | 1 | 2025-04-09 | 12:30 | Pricing | /news/college-hiring-event | News post: college hiring event | OK |   |   |
| CHG-0020 | RC-25-005 | CODE | 2025-03-30 | 2025-04-07 | 2 | 2025-04-09 | 14:35 | Pricing | /careers/\* | Careers: apply button block | OK |   |   |
| CHG-0021 | EMG-25-004 | EMERGENCY | 2025-04-09 | 2025-04-09 | 1 | 2025-04-09 | 15:45 | Marketing | /claims/filing-steps | Claims: filing steps wording | OK |   | Emergency at requester's insistence. Second approver had it 13 days. |
| CHG-0022 | PUB-25-008 | CONTENT | 2025-03-31 | 2025-04-08 | 2 | 2025-04-10 | 09:35 | Pricing | /alerts | Service alert: road closure, Tulsa | OK |   |   |
| CHG-0023 | EMG-25-005 | EMERGENCY | 2025-04-10 | 2025-04-10 | 1 | 2025-04-10 | 11:35 | Pricing | /terminals/tulsa | Terminal page: map not loading | OK |   |   |
| CHG-0024 | RC-25-006 | CODE | 2025-04-08 | 2025-04-10 | 1 | 2025-04-11 | 09:45 | Claims | redirects.json | Redirects: old service addresses | OK |   |   |
| CHG-0025 | RC-25-006 | CODE | 2025-04-04 | 2025-04-08 | 1 | 2025-04-11 | 09:45 | Claims | /track | Tracking page: status wording | OK |   |   |
| CHG-0026 | RC-25-006 | CODE | 2025-04-08 | 2025-04-10 | 1 | 2025-04-11 | 09:45 | Customer Technology | /careers/\* | Careers: benefits block | OK |   |   |
| CHG-0027 | RC-25-006 | CODE | 2025-04-10 | 2025-04-11 | 1 | 2025-04-11 | 09:45 | Claims | /services/\* | Service page: volume quote link | OK |   |   |
| CHG-0028 | RC-25-006 | CODE | 2025-04-06 | 2025-04-08 | 1 | 2025-04-11 | 09:45 | Network Operations | redirects.json | Redirects: retired promo addresses | OK |   |   |
| CHG-0029 | RC-25-006 | CODE | 2025-03-30 | 2025-04-11 | 2 | 2025-04-11 | 09:45 | Marketing | redirects.json | Redirects: 2019 news addresses | OK |   |   |
| CHG-0030 | RC-25-006 | CODE | 2025-04-09 | 2025-04-10 | 1 | 2025-04-11 | 09:45 | Customer Technology | /claims/\* | Claims form: claim type list | OK |   |   |
| CHG-0031 | RC-25-006 | CODE | 2025-04-11 | 2025-04-11 | 1 | 2025-04-11 | 09:45 | Claims | /claims/\* | Claims form: claim type list | OK |   |   |
| CHG-0032 | PUB-25-009 | CONTENT | 2025-04-07 | 2025-04-09 | 1 | 2025-04-11 | 13:50 | Legal | /terminals/wichita-manager | Terminal details: Wichita manager | OK |   |   |
| CHG-0033 | PUB-25-010 | CONTENT | 2025-04-07 | 2025-04-10 | 1 | 2025-04-11 | 15:05 | Pricing | /about/community-page | About: community page | OK |   |   |
| CHG-0034 | PUB-25-011 | CONTENT | 2025-04-08 | 2025-04-11 | 1 | 2025-04-14 | 08:12 | Marketing | /alerts | Service alert: high water, Quincy | OK |   |   |
| CHG-0035 | RC-25-007 | CODE | 2025-04-09 | 2025-04-11 | 1 | 2025-04-14 | 14:20 | Pricing | /services/\* | Service page: guarantee wording block | OK |   |   |
| CHG-0036 | PUB-25-012 | CONTENT | 2025-04-15 | 2025-04-15 | 1 | 2025-04-15 | 07:53 | Pricing | /data/fuel-table.json | Weekly fuel surcharge table | OK |   |   |
| CHG-0037 | PUB-25-013 | CONTENT | 2025-04-02 | 2025-04-11 | 2 | 2025-04-15 | 10:35 | Legal | /news/college-hiring-event | News post: college hiring event | OK |   |   |
| CHG-0038 | PUB-25-014 | CONTENT | 2025-04-11 | 2025-04-14 | 1 | 2025-04-16 | 14:25 | Customer Technology | /faq | FAQ: reweigh | OK |   |   |
| CHG-0039 | PUB-25-015 | CONTENT | 2025-04-13 | 2025-04-15 | 1 | 2025-04-16 | 15:05 | Claims | /careers/dock-openings | Careers copy: dock openings | OK |   |   |
| CHG-0040 | PUB-25-016 | CONTENT | 2025-04-13 | 2025-04-15 | 2 | 2025-04-16 | 15:10 | Customer Technology | /claims/address-for-inspection | Claims copy: address for inspection | OK |   |   |
| CHG-0041 | RC-25-008 | CODE | 2025-04-12 | 2025-04-15 | 1 | 2025-04-16 | 15:30 | Claims | /careers/\* | Careers: job list block | OK |   |   |
| CHG-0042 | RC-25-008 | CODE | 2025-04-07 | 2025-04-16 | 2 | 2025-04-16 | 15:30 | Pricing | redirects.json | Redirects: 2019 news addresses | OK |   |   |
| CHG-0043 | PUB-25-017 | CONTENT | 2025-04-17 | 2025-04-17 | 1 | 2025-04-17 | 10:40 | Claims | /careers/referral-bonus | Careers copy: referral bonus | OK |   |   |
| CHG-0044 | PUB-25-018 | CONTENT | 2025-04-13 | 2025-04-17 | 1 | 2025-04-17 | 16:45 | Marketing | /faq | FAQ: pallet exchange | OK |   |   |
| CHG-0045 | RC-25-009 | CODE | 2025-04-12 | 2025-04-17 | 1 | 2025-04-18 | 15:50 | Human Resources | /claims/\* | Claims form: claim type list | OK |   |   |
| CHG-0046 | PUB-25-019 | CONTENT | 2025-04-22 | 2025-04-22 | 1 | 2025-04-22 | 07:57 | Pricing | /data/fuel-table.json | Weekly fuel surcharge table | OK |   |   |
| CHG-0047 | RC-25-010 | CODE | 2025-04-13 | 2025-04-24 | 2 | 2025-04-25 | 16:20 | Human Resources | /claims/\* | Claims form: attachment size | ROLLED BACK | 3.0 | Claims attachment fix and date picker clashed. Form cleared itself on submit. |
| CHG-0048 | RC-25-010 | CODE | 2025-04-22 | 2025-04-24 | 1 | 2025-04-25 | 16:20 | Legal | /pickup | Pickup form: cut-off time message | ROLLED BACK | 3.0 |   |
| CHG-0049 | RC-25-010 | CODE | 2025-04-21 | 2025-04-22 | 1 | 2025-04-25 | 16:20 | Pricing | /services/\* | Service page: transit table | ROLLED BACK | 3.0 |   |
| CHG-0050 | RC-25-010 | CODE | 2025-04-21 | 2025-04-25 | 2 | 2025-04-25 | 16:20 | Network Operations | /track | Tracking page: multi-PRO entry | ROLLED BACK | 3.0 |   |
| CHG-0051 | RC-25-010 | CODE | 2025-04-17 | 2025-04-22 | 1 | 2025-04-25 | 16:20 | Legal | redirects.json | Redirects: 2019 news addresses | ROLLED BACK | 3.0 |   |
| CHG-0052 | PUB-25-020 | CONTENT | 2025-04-24 | 2025-04-25 | 1 | 2025-04-28 | 14:12 | Claims | /faq | FAQ: pallet exchange | OK |   |   |
| CHG-0053 | PUB-25-021 | CONTENT | 2025-04-29 | 2025-04-29 | 1 | 2025-04-29 | 07:55 | Pricing | /data/fuel-table.json | Weekly fuel surcharge table | OK |   |   |
| CHG-0054 | PUB-25-022 | CONTENT | 2025-04-25 | 2025-04-28 | 1 | 2025-04-29 | 16:40 | Claims | /about/terminal-count | About: terminal count | OK |   |   |
| CHG-0055 | PUB-25-023 | CONTENT | 2025-04-27 | 2025-05-01 | 2 | 2025-05-01 | 10:25 | Claims | /alerts | Service alert: snow, Denver lanes | OK |   |   |
| CHG-0056 | PUB-25-024 | CONTENT | 2025-04-22 | 2025-04-29 | 2 | 2025-05-01 | 10:50 | Human Resources | /alerts | Service alert: snow, Denver lanes | OK |   |   |
| CHG-0057 | EMG-25-006 | EMERGENCY | 2025-05-02 | 2025-05-02 | 1 | 2025-05-02 | 09:30 | Legal | /careers/pay | Careers: pay table typo | OK |   | Raised as emergency; second approval outstanding 9 days. |
| CHG-0058 | RC-25-011 | CODE | 2025-04-29 | 2025-04-30 | 1 | 2025-05-02 | 11:25 | Customer Technology | redirects.json | Redirects: old service addresses | OK |   |   |
| CHG-0059 | RC-25-011 | CODE | 2025-05-02 | 2025-05-02 | 1 | 2025-05-02 | 11:25 | Customer Technology | /services/\* | Service page: guarantee wording block | OK |   |   |

… (697 more rows in the original file)

## edge-cache.yaml

[Open the file](inputs/edge-cache.yaml) · YAML, 2 KB

```
# edge-cache.yaml   www.quindarofreight.com
# Response headers and edge (CDN) lifetimes.  Owner: N. Luna, Platform
# Rules are read top to bottom. Where more than one rule matches, the LAST match wins.
# browser = Cache-Control max-age sent to the visitor, seconds
# edge    = s-maxage held at the CDN, seconds
# Changes here go out with a release slot and need Platform on the desk to apply them.

version: 41
updated: 2026-02-11

defaults:
  browser: 0
  edge: 600
  extra: must-revalidate

rules:
  - match: "/assets/*"            # build output, content hash in every file name
    browser: 31536000
    edge: 31536000
    extra: immutable

  - match: "/shared/*"            # header/footer bundle; MyQuindaro portal loads it from here too
    browser: 31536000
    edge: 31536000
    extra: immutable

  - match: "/tariffs/*"
    browser: 3600
    edge: 86400

  - match: "/downloads/*"
    browser: 3600
    edge: 86400

  - match: "/data/*"              # tables the pages read: fuel, transit, terminals
    browser: 0
    edge: 86400

  - match: "/img/*"
    browser: 604800
    edge: 2592000

  - match: "/track*"
    browser: 0
    edge: 0
    extra: no-store

  - match: "*.pdf"                # added 2025-02, print shop traffic
    browser: 1209600
    edge: 86400

# Redirects are sent as listed in the repo's redirects.json, status code as given there
# (301 if none given). No Cache-Control is added to them.

purge:
  on_content_publish:             # called by the CMS after every publish
    - "{page_path}"
    - "/sitemap.xml"
    - "/tariffs/*"
    - "/downloads/*"
    - "/img/*"
  on_release:
    - "/*.html"
    - "/"
    - "{changed_templates}"
  manual:
    tool: "Platform console > Edge > Purge by path"
    allowed: [nluna, oharris, web-team]
    typical_seconds: 20
```

## header\_capture\_2026-04-21.txt

[Open the file](inputs/header_capture_2026-04-21.txt) · text, 3 KB

```
Headers as served, Tue Apr 21 2026, taken from the office network
(curl -sI, trimmed to the lines that matter)

https://www.quindarofreight.com/
HTTP/2 200
date: Tue, 21 Apr 2026 19:02:11 GMT
content-type: text/html; charset=utf-8
cache-control: public, max-age=0, s-maxage=600, must-revalidate
etag: W/"9b1e-64a2f0"
age: 212
x-cache: HIT

https://www.quindarofreight.com/fuel-surcharge
HTTP/2 200
date: Tue, 21 Apr 2026 19:02:40 GMT
content-type: text/html; charset=utf-8
cache-control: public, max-age=0, s-maxage=600, must-revalidate
etag: W/"41c7-64a2ee"
age: 388
x-cache: HIT

https://www.quindarofreight.com/data/fuel-table.json
HTTP/2 200
date: Tue, 21 Apr 2026 19:02:58 GMT
content-type: application/json
last-modified: Tue, 14 Apr 2026 12:51:06 GMT
cache-control: public, max-age=0, s-maxage=86400
age: 71204
x-cache: HIT

https://www.quindarofreight.com/tariffs/qmf-100-rules-tariff.pdf
HTTP/2 200
date: Tue, 21 Apr 2026 19:03:31 GMT
content-type: application/pdf
content-length: 1846022
last-modified: Mon, 05 Jan 2026 13:30:44 GMT
etag: "1c2b06-6479f1d4"
cache-control: public, max-age=1209600, s-maxage=86400
age: 5127
x-cache: HIT

https://www.quindarofreight.com/downloads/qmf-certificate-of-insurance.pdf
HTTP/2 200
date: Tue, 21 Apr 2026 19:03:49 GMT
content-type: application/pdf
last-modified: Thu, 29 May 2025 20:11:17 GMT
cache-control: public, max-age=1209600, s-maxage=86400
age: 30962
x-cache: HIT

https://www.quindarofreight.com/shared/v1/header.js
HTTP/2 200
date: Tue, 21 Apr 2026 19:04:20 GMT
content-type: text/javascript
last-modified: Mon, 13 Oct 2025 21:26:09 GMT
cache-control: public, max-age=31536000, s-maxage=31536000, immutable
age: 1604330
x-cache: HIT

https://www.quindarofreight.com/assets/site.3f9c1b7e.css
HTTP/2 200
date: Tue, 21 Apr 2026 19:04:33 GMT
content-type: text/css
cache-control: public, max-age=31536000, s-maxage=31536000, immutable
age: 1549007
x-cache: HIT

https://www.quindarofreight.com/img/home/dock-crew.jpg
HTTP/2 200
date: Tue, 21 Apr 2026 19:04:51 GMT
content-type: image/jpeg
last-modified: Wed, 10 Sep 2025 14:08:52 GMT
cache-control: public, max-age=604800, s-maxage=2592000
age: 418833
x-cache: HIT

https://www.quindarofreight.com/terminals/topeka
HTTP/2 301
date: Tue, 21 Apr 2026 19:05:14 GMT
location: https://www.quindarofreight.com/terminals/kansas-city
age: 77
x-cache: HIT

https://www.quindarofreight.com/lp/2019-denver-ltl-rates
HTTP/2 200
date: Tue, 21 Apr 2026 19:05:40 GMT
content-type: text/html; charset=utf-8
cache-control: public, max-age=0, s-maxage=600, must-revalidate
x-cache: MISS
```

## open\_requests\_2026-04-24.xlsx

[Open the file](inputs/open_requests_2026-04-24.xlsx) · Excel workbook, 14 KB

**Sheet: Open requests**

| Open web requests as of Friday April 24, 2026, 4:00 p.m.   WEB TEAM FILE |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Request | Raised | Requester | Department | Title | What is wanted | Where | Needed by | Why that date | Requester says | Ready from |
| REQ-2601 | 2026-02-09 | Helen Carr | Pricing | Rules Tariff QMF 100-G | New rules tariff. Overwrite qmf-100-rules-tariff.pdf with the new file and clear the CDN, same as January. | /tariffs/qmf-100-rules-tariff.pdf | 2026-06-01 | In effect 12:01 a.m. June 1. See my email of 4/15. | Must | 2026-05-04 |
| REQ-2602 | 2026-02-10 | Opal Harris | Customer Technology | Careers: filter jobs by terminal | HR wants applicants to be able to pick a terminal from a list on the openings page. | /careers/openings | 2026-05-06 | HR asked for it in Q1. Built April 6. | High | 2026-04-06 |
| REQ-2603 | 2026-02-12 | Tiffany Cole | Claims | Claims phone hours | Claims phones are 7:00 to 5:00 Central from May 4, not 7:00 to 6:00. Contact page and claims page. | /contact; /claims | 2026-05-04 | New hours start that day | High | 2026-04-24 |
| REQ-2604 | 2026-02-17 | Tiffany Cole | Claims | Header menu: take out "Fax a claim", add "File a claim online" and "Find a terminal" | Edit the header file. MyQuindaro uses the same file so their menu changes with it. Customers mostly start from the MyQuindaro menu, so that is the one I care about. | /shared/v1/header.js | 2026-05-29 | Claims fax line is disconnected Friday May 29, 5:00 p.m. | Must | 2026-04-29 |
| REQ-2605 | 2026-02-17 | Nathan Luna | Platform | Clean up old header file | Delete /shared/v1 once the new header is up. Same release is fine. | /shared/v1/\* | 2026-05-06 | Housekeeping | Normal | 2026-04-29 |
| REQ-2606 | 2026-02-18 | Opal Harris | Customer Technology | "Page not found" page: add search and tracking box | About 1,900 hits a month land on the 404 page and leave. | 404 template | 2026-05-13 | None, sooner is better | Normal | 2026-05-04 |
| REQ-2607 | 2026-02-20 | Helen Carr | Pricing | Notice of tariff change | Notice page and a line in the alert bar: 100-G replaces 100-F, items changing, date. Wording supplied with the PDF. | /tariffs/notice-100-g; /alerts | 2026-05-18 | Two weeks ahead, like we did for 100-F | Must | 2026-05-04 |
| REQ-2608 | 2026-02-23 | Opal Harris | Customer Technology | Spanish driver pages: language tags | Pair /careers/drivers with /es/careers/drivers so search engines show the right one. | /careers/drivers; /es/careers/drivers | 2026-05-13 | HR spring hiring | High | 2026-05-04 |
| REQ-2609 | 2026-03-02 | Emily Burton | Marketing | Wichita same-day: allow the map image host | The lane map draws from our image service, which the site's security header blocks today. Nathan says it is one line. | security headers (edge) | 2026-05-20 | The lane map (2611) shows a blank box without it | Must | 2026-05-01 |
| REQ-2610 | 2026-03-02 | Emily Burton | Marketing | Wichita same-day: landing page template | New page layout for the Kansas City-Wichita same-day service. | /wichita-same-day | 2026-05-28 | Launch. 38,000 mailers carry this address. | Must | 2026-05-11 |
| REQ-2611 | 2026-03-02 | Emily Burton | Marketing | Wichita same-day: lane map | Interactive map block on the landing page. | /wichita-same-day | 2026-05-28 | Launch | Must | 2026-05-11 |
| REQ-2612 | 2026-03-02 | Emily Burton | Marketing | Wichita same-day: quote box filled in from the mailer code | Mailer has a code. Typing it fills in origin, destination and the 15% offer. | /wichita-same-day; /quote | 2026-05-28 | Launch. The code is printed on the mailer. | Must | 2026-05-14 |
| REQ-2613 | 2026-03-02 | Emily Burton | Marketing | Home page takeover for Wichita same-day | Full-width panel at the top of the home page linking to the landing page. Has to appear on the day. | / | 2026-05-28 | HARD DATE. Launch day is Thursday May 28 | Must | 2026-05-11 |
| REQ-2614 | 2026-03-04 | Helen Carr | Pricing | Fuel page: rename the fuel field | Rename fuel\_pct to fuel\_surcharge\_pct in the content model and the fuel page so it matches the new feed. One job, one release. | content-model/fuel.json; /fuel-surcharge | 2026-06-05 | New feed starts with the June 8 table | Must | 2026-05-18 |
| REQ-2615 | 2026-03-06 | Opal Harris | Customer Technology | Memorial Day hours | Terminals closed Monday May 25, no linehaul Sunday night. Alert bar and /holidays. | /holidays; /alerts | 2026-05-18 | A week ahead | High | 2026-05-01 |
| REQ-2616 | 2026-03-09 | Raymond Boyd | Customer Technology | Footer: suite number and switchboard | Suite 400, not 410. New switchboard number. | footer, every page | 2026-05-06 | It is wrong now. Built April 10. | Normal | 2026-04-10 |
| REQ-2617 | 2026-03-11 | Homer Franklin | Network Operations | St. Joseph page: send to Kansas City | 301 redirect from the St. Joseph page to the Kansas City page. See my email of 4/16. | /terminals/st-joseph; redirects.json | 2026-05-13 | Freight moves to Kansas City that morning | Must | 2026-05-01 |
| REQ-2618 | 2026-03-12 | Homer Franklin | Network Operations | Joplin page: redirect to Springfield | WEB TEAM ONLY. Number reserved 3/12, filled in 4/16. See H. Franklin email 4/16 before touching. 301 to Springfield when Joplin closes. | /terminals/joplin; redirects.json | 2026-06-05 | Last day of operation | Must | 2026-04-17 |
| REQ-2619 | 2026-03-12 | Helen Carr | Pricing | Credit application: new form address | The form vendor has moved us to their new service. Point the form at it. Both work now. | /credit-application | 2026-05-15 | Vendor turns the old one off Friday May 15, 5:00 p.m. | Must | 2026-05-05 |
| REQ-2620 | 2026-03-13 | Tiffany Cole | Claims | Tracking page: print layout | Customers print tracking for their files and lose the right-hand column. | /track | 2026-05-06 | Customers keep asking. Built April 22. | Normal | 2026-04-22 |
| REQ-2621 | 2026-03-16 | Homer Franklin | Network Operations | Terminal finder: nearest first | Sort results by distance, not by name. Uses the new map key (2622). | /terminals | 2026-05-20 | Before summer vacation relief drivers start | Normal | 2026-05-08 |
| REQ-2622 | 2026-03-16 | Nathan Luna | Platform | Map provider key | New key and script version for every map on the site. Both keys work until the old one is revoked. | map component; /terminals; /pickup | 2026-05-15 | Old key is revoked Monday May 18, 8:00 a.m. Maps go gray after that. | Must | 2026-05-07 |
| REQ-2623 | 2026-03-18 | Helen Carr | Pricing | "Pay an invoice" link: new bank | Bank is moving our lockbox page. New page opens Monday May 11, not before. Old page shuts at midnight on Sunday May 17. | /pay; invoice block in templates | 2026-05-15 | Customers cannot pay online if it is missed | Must | 2026-04-30 |
| REQ-2624 | 2026-03-20 | Stephanie Boudreaux | Legal | Certificate of insurance, renewal | Replace the certificate PDF. Customers' compliance people download it from this link and file it. | /downloads/qmf-certificate-of-insurance.pdf; /about/insurance | 2026-06-01 | Current one expires May 31, midnight | Must | 2026-05-26 |
| REQ-2625 | 2026-03-23 | Tiffany Cole | Claims | Past tariffs page | One page listing every version of the rules tariff with the dates each was in effect, so an adjuster can find the one that applies. I have 100-C, D and E as PDFs. | /tariffs/past; tariffs template | 2026-05-29 | Legal wants it there when 100-G takes over | Must | 2026-05-12 |
| REQ-2626 | 2026-03-24 | Tiffany Cole | Claims | FAQ: make answers fold | Page is eleven screens long on a phone. | /faq | 2026-05-20 | None | Normal | 2026-05-08 |
| REQ-2627 | 2026-03-25 | Emily Burton | Marketing | Wichita same-day: page text and offer | Copy, photos and terms for the landing page. "Picked up by 10, delivered by 6, guaranteed or it's free." Publish on launch day. | /wichita-same-day | 2026-05-28 | Launch is Thursday May 28. Mailers go to the post office Tuesday May 26, first trucks run Monday June 1. | Must | 2026-05-01 |
| REQ-2628 | 2026-03-26 | Emily Burton | Marketing | Newsletter sign-up: new version of the mail service | Mail service is dropping the version our sign-up box uses. | sign-up block, every page | 2026-05-20 | Old version stops Thursday May 21 | Must | 2026-05-07 |
| REQ-2629 | 2026-03-27 | Emily Burton | Marketing | Service pages: video block | So we can stop pasting embed code into page text. | /services/\* | 2026-05-20 | Summer campaign | High | 2026-05-11 |
| REQ-2630 | 2026-03-30 | Homer Franklin | Network Operations | Pickup form: hazmat emergency contact | Add a required emergency contact name and phone when hazmat is ticked. Dispatch already accepts the new fields. | /pickup | 2026-05-15 | From Monday May 18 dispatch rejects hazmat pickups without it | Must | 2026-05-07 |
| REQ-2631 | 2026-04-01 | Homer Franklin | Network Operations | Joplin page: closing notice | WEB TEAM ONLY. Number reserved 4/1, filled in 4/16. See H. Franklin email 4/16 before touching. Notice on the Joplin page, text from HR. | /terminals/joplin | 2026-05-28 | After the 2:00 p.m. meeting, 2:30 p.m. | Must | 2026-05-22 |
| REQ-2632 | 2026-04-01 | Emily Burton | Marketing | News post: the people behind Wichita same-day | Feature on the dock crew. | /news/wichita-crew | 2026-05-28 | Launch day | Normal | 2026-05-20 |
| REQ-2633 | 2026-04-01 | Tiffany Cole | Claims | Claims: file online with photos | Upload step on the online claim form so nobody needs the fax. The page carries the nine-month filing paragraph. Page text is final now. | /claims/file | 2026-05-20 | Has to be working before the fax line goes off May 29 | Must | 2026-05-13 |
| REQ-2634 | 2026-04-01 | Tiffany Cole | Claims | Retire the "Fax a claim" page | Take it down and send people to the online claim page. | /claims/fax; redirects.json | 2026-05-29 | Fax line off 5:00 p.m. that day | Normal | 2026-05-13 |
| REQ-2635 | 2026-04-02 | Opal Harris | Customer Technology | Juneteenth hours | Offices closed Friday June 19, terminals open, pickups as normal. | /holidays; /alerts | 2026-06-12 | A week ahead | High | 2026-05-15 |
| REQ-2636 | 2026-04-02 | Tiffany Cole | Claims | Banner on claims pages: fax line ending | "Our claims fax line closes May 29. File online." | /claims; /claims/fax | 2026-05-11 | Give people some warning | Normal | 2026-04-24 |
| REQ-2637 | 2026-04-06 | Emily Burton | Marketing | Old promotion pages: get them out of Google | 214 old pages under /lp/ with 2018-2022 rates still come up in searches and customers quote them at us. Add a noindex tag to all of them. Pages have to stay for old sales decks. | /lp/\* | 2026-05-06 | Sales complains weekly | High | 2026-04-22 |
| REQ-2638 | 2026-04-07 | Nathan Luna | Platform | robots.txt: block /lp/ | Crawlers hit /lp/ about 9,000 times a day. Add Disallow: /lp/. Can go with 2637. | robots.txt | 2026-05-06 | Load on the origin | Normal | 2026-04-22 |
| REQ-2639 | 2026-04-07 | Emily Burton | Marketing | Press release: safety award | Embargoed by the association until Thursday June 4, 10:00 a.m. Central. | /news/safety-award-2026 | 2026-06-04 | Embargo lifts 10:00 a.m. | High | 2026-05-20 |
| REQ-2640 | 2026-04-08 | Stephanie Boudreaux | Legal | Cookie notice: wording and a "decline" button | New wording from Legal and an equal-size button to decline. | cookie notice, every page | 2026-06-10 | Agreed with outside counsel for mid-June | High | 2026-05-26 |
| REQ-2641 | 2026-04-08 | Emily Burton | Marketing | Web analytics: replace the old tag | Contract with the old analytics vendor ends. Take theirs out, put ours in. | every page | 2026-06-30 | Contract ends June 30. They bill another year if we are still sending data July 1. | Must | 2026-05-28 |
| REQ-2642 | 2026-04-09 | Opal Harris | Customer Technology | Breadcrumbs on service and terminal pages | With the markup search engines read. | /services/\*; /terminals/\* | 2026-06-12 | None | Normal | 2026-05-20 |
| REQ-2643 | 2026-04-09 | Emily Burton | Marketing | Newsletter archive layout | List and single-issue pages. | /newsletter | 2026-06-15 | June issue would be the first | Normal | 2026-05-29 |
| REQ-2644 | 2026-04-10 | Raymond Boyd | Customer Technology | Leadership page | New photo and two paragraphs. | /about/leadership | 2026-05-15 | None | Low | 2026-04-24 |
| REQ-2645 | 2026-04-10 | Nathan Luna | Platform | Load pictures only when scrolled to | Long pages pull 4 to 6 MB up front on a phone. | image component | 2026-06-17 | None | Normal | 2026-05-29 |
| REQ-2646 | 2026-04-13 | Opal Harris | Customer Technology | Driver stories block | Quote, photo, years with us. | /careers/\* | 2026-06-24 | HR fall campaign | Low | 2026-06-08 |
| REQ-2647 | 2026-04-16 | Tiffany Cole | Claims | FAQ: storage answer is changing | FAQ says the first 48 hours of storage are free. Helen tells me it is going to 24. Please fix as soon as you can. | /faq | 2026-05-04 | ASAP | High | 2026-04-24 |
| REQ-2648 | 2026-04-17 | Helen Carr | Pricing | Weekly fuel table | Standing request, every week. Tuesday before 8:00 a.m.; later in the week of a Monday holiday. Eight in this period, May 5 to June 23. | /data/fuel-table.json; /fuel-surcharge | Weekly | Percentage applies from 12:01 a.m. Wednesday | Must | Weekly |
| REQ-2649 | 2026-04-17 | Opal Harris | Customer Technology | Driver resources: dead links | Eleven links on the page go nowhere. Replacements listed. | /careers/driver-resources | 2026-05-08 | None | Normal | 2026-04-24 |
| REQ-2650 | 2026-04-20 | Emily Burton | Marketing | Home page picture | New dock crew photo. Save it over /img/home/dock-crew.jpg so nothing else has to change. | /img/home/dock-crew.jpg; / | 2026-06-08 | Old photo shows a terminal we have left | Normal | 2026-05-22 |
| REQ-2652 | 2026-04-21 | Opal Harris | Customer Technology | Contact page: claims hours | Customer says contact page claims hours are wrong from next month. | /contact | 2026-05-04 | Customer called | Normal | 2026-04-24 |
| "Ready from" is the first day the code is built and passed on staging, or the final copy is in hand. |   |   |   |   |   |   |   |   |   |   |
| REQ-2651 withdrawn by requester 4/22. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Page owners**

| Page owners, confirmed with each of them in April 2026 |   |   |   |
|---|---|---|---|
| Pages | Owner | Department | Stands in when owner is away |
| /  /news  /services  /lp  /newsletter  campaign pages | Emily Burton | Marketing | Opal Harris |
| /tariffs  /fuel-surcharge  /data/fuel-table.json  /credit-application  /pay | Helen Carr | Pricing | none named |
| /claims  /contact  /faq | Tiffany Cole | Claims and Customer Service | none named |
| /terminals  /pickup  /alerts  /holidays | Homer Franklin | Network Operations | none named |
| /terms  /privacy  cookie notice  /about/insurance | Stephanie Boudreaux | Legal | none |
| /careers  /es/careers | Opal Harris, for Human Resources | Customer Technology | none named |
| /about (except insurance)  footer | Raymond Boyd | Customer Technology | Opal Harris |
| /track  /quote  404 page  templates, scripts, redirects.json, robots.txt | Web developer (K. Duncan to Apr 24, then you) | Customer Technology | Nathan Luna |
| edge-cache.yaml, security headers, origin | Nathan Luna | Platform | none |

## release-pipeline.yml

[Open the file](inputs/release-pipeline.yml) · YAML, 2 KB

```
# release-pipeline.yml   www-site
# What happens when a release or a content publish runs.  Last edited 2026-03-18 K. Duncan

code_release:
  source_branch: main             # builds everything that is in main at the moment it starts
  steps:
    - build                       # ~9 min
    - migrate_content_model       # applies content-model/*.json to the CMS: add, rename, drop fields
    - deploy                      # swaps the running version
    - reset_branch:
        branch: production
        to: main
        force: true               # production always equals what was just deployed
    - purge: on_release
  needs_a_code_release:
    - templates, components, scripts, styles
    - "/shared/*"
    - redirects.json
    - robots.txt
    - content-model/*.json
  edge_config: edge-cache.yaml and security headers are applied by Platform in the same slot

rollback:
  command: "make rollback"        # puts the previous build back, ~7 min
  restores: [build]
  # not touched: CMS content, content model, edge config

hotfix:
  branch_from: production
  deploy_from: production
  # goes out on its own, any time

content_publish:
  in_cms:
    - page text and images on existing templates
    - alerts and notices
    - PDFs under /tariffs and /downloads (same name overwrites; new name adds)
    - tables under /data
  then: purge on_content_publish
  visible_at_edge: about 1 min after publish for purged paths

scheduler:
  cron: "*/15 * * * *"            # picks up anything whose publishAt has passed
  timezone: UTC
  field: publishAt                # ISO 8601. An offset is honored. No offset = UTC. Date only = 00:00
  server_log_timezone: UTC
  # entries already queued still fire during the month-end freeze

staging:
  url: https://staging.quindarofreight.com
  access: web team and Platform sign-in only
```

## release\_calendar\_May-Jun\_2026.xlsx

[Open the file](inputs/release_calendar_May-Jun_2026.xlsx) · Excel workbook, 9 KB

**Sheet: Release slots**

| Code release slots with Platform, May 4 to June 26, 2026 |   |   |   |
|---|---|---|---|
| Date | Time | Status | Note |
| 2026-05-06 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-05-08 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-05-13 | 10:00-11:30 a.m. CT | Booked | Platform: N. Luna in |
| 2026-05-15 | 10:00-11:30 a.m. CT | Booked | Platform: duty engineer |
| 2026-05-20 | 10:00-11:30 a.m. CT | Booked | Platform: duty engineer |
| 2026-05-22 |   | None | Holiday weekend, duty desk closes at noon |
| 2026-05-27 |   | None | Month-end freeze |
| 2026-05-29 |   | None | Month-end freeze |
| 2026-06-03 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-05 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-10 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-12 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-17 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-19 |   | None | Juneteenth, offices closed |
| 2026-06-24 | 10:00-11:30 a.m. CT | Booked |   |
| 2026-06-26 |   | None | Month-end freeze |

**Sheet: Freeze and holidays**

| Freeze and holidays |   |
|---|---|
| Dates | What |
| Wed May 27 through Tue June 2 | Month-end freeze (May) |
| Fri June 26 through Thu July 2 | Month-end freeze (June) |
| Mon May 25 | Memorial Day, offices and terminals closed |
| Fri June 19 | Juneteenth, offices closed, terminals open |
| Month-end freeze, in force since January 2026 at the request of Billing: last three business days of the month and first two of the next. |   |
| No code releases and no edge changes. Emergencies excepted. |   |
| Content: only items whose content takes effect on a date inside the freeze. Tariff, fuel, hours, terminal and service notices, insurance. Not news, campaigns or launches. |   |
| Those items must be approved and queued in the scheduler before the freeze begins. The weekly fuel table is exempt from this line because the number is not known ahead. |   |

**Sheet: People away**

| People away |   |   |   |
|---|---|---|---|
| Who | From | Through | Note |
| Stephanie Boudreaux | Mon May 11 | Fri May 22 | Trial. Last day in is Fri May 8, back Tue May 26. |
| Nathan Luna | Thu May 14 | Fri May 22 | Back Tue May 26. Duty engineer covers code releases only. |
| Opal Harris | Mon June 1 | Fri June 5 | Vacation |
| Homer Franklin | Tue June 9 | Thu June 11 | Terminal managers' meeting, Wichita |
| Tiffany Cole | Mon June 15 | Fri June 19 | Vacation |

**Sheet: Portal (MyQuindaro)**

| MyQuindaro portal releases. Not our slots. Contact: portal team desk, portal-team@quindarofreight.com |   |
|---|---|
| Portal release | Changes due to portal team by |
| Tue May 19, 2026, 9:00 p.m. CT | Tue May 12, noon |
| Tue June 16, 2026, 9:00 p.m. CT | Tue June 9, noon |

## repo\_status\_2026-04-24.txt

[Open the file](inputs/repo_status_2026-04-24.txt) · text, 2 KB

```
www-site repository, Fri Apr 24 2026, 3:40 p.m. CT
Last code release: RC-26-026, Fri Apr 3. Hotfixes only since then.

$ git fetch --all --prune
Fetching origin

$ git log --abbrev=7 --date=short --format="%h %ad %an  %s" main..production
00ed7b4 2026-04-21 Katherine Duncan  hotfix: quote form - reject Canadian postal codes with a message, not a blank page
7a17246 2026-04-16 Katherine Duncan  hotfix: pickup form - accept phone extensions
0b9ef00 2026-04-14 Nathan Luna  hotfix: alert bar covers pickup button on phones
cbb4d4f 2026-04-09 Katherine Duncan  hotfix: limits of liability - per-pound wording wrong again, restore counsel's text
06cf4be 2026-04-07 Katherine Duncan  hotfix: tracking - 'out for delivery' shown twice on multi-PRO results

$ git cherry -v --abbrev=7 main production
- 06cf4be hotfix: tracking - 'out for delivery' shown twice on multi-PRO results
+ cbb4d4f hotfix: limits of liability - per-pound wording wrong again, restore counsel's text
- 0b9ef00 hotfix: alert bar covers pickup button on phones
- 7a17246 hotfix: pickup form - accept phone extensions
+ 00ed7b4 hotfix: quote form - reject Canadian postal codes with a message, not a blank page

$ git log --abbrev=7 --date=short --format="%h %ad %an  %s" production..main
9a0f213 2026-04-22 Katherine Duncan  REQ-2620 tracking: print stylesheet
ed33c45 2026-04-16 Katherine Duncan  hotfix: pickup form - accept phone extensions
6690cca 2026-04-17 Katherine Duncan  REQ-2618 redirects: /terminals/joplin -> /terminals/springfield-mo (301)
cf55df2 2026-04-14 Nathan Luna  hotfix: alert bar covers pickup button on phones
5e477e2 2026-04-10 Katherine Duncan  REQ-2616 footer: suite number and switchboard
98fb514 2026-04-07 Katherine Duncan  hotfix: tracking - 'out for delivery' shown twice on multi-PRO results
745bceb 2026-04-06 Katherine Duncan  REQ-2602 careers: filter jobs by terminal

$ git branch -r --no-merged main
  origin/req/2604-shared-header
  origin/req/2605-remove-v1-header
  origin/req/2609-image-host-csp
  origin/req/2610-wichita-template
  origin/req/2619-credit-app-endpoint
  origin/req/2622-map-key
  origin/req/2623-invoice-pay-link
  origin/req/2625-tariff-archive
  origin/req/2628-signup-api
  origin/req/2630-pickup-emergency-contact
  origin/req/2637-lp-noindex
  origin/req/2638-robots-lp
  origin/production
```
