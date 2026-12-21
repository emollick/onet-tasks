# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## autoreply\_current.json

[Open the file](inputs/autoreply_current.json) · JSON data, 1 KB

```
{
  "version": "3",
  "settings": {
    "reply_to_source": "from",
    "include_original": true,
    "envelope_sender": "mailbox",
    "max_replies_per_sender_24h": 0,
    "headers": {},
    "notices": []
  },
  "templates": {
    "ack_2025": {
      "subject": "We got your message!",
      "text": "Hi {{customer.first_name}},\n\nThanks for contacting Harwood Band & Orchestra! Your message is important to us. A team member will get back to you within one business day.\n\nNeed help sooner?\nPay a bill: https://www.harwoodbandandorchestra.com/account/login\nReturn an instrument: https://www.harwoodbandandorchestra.com/returns\nStore hours: https://www.harwoodbandandorchestra.com/stores\nForgot password: https://www.harwoodbandandorchestra.com/account/reset\n\nHarwood Band & Orchestra"
    }
  },
  "rules": [
    {
      "id": "everyone",
      "name": "Acknowledge everything",
      "when": {},
      "then": {
        "send": "ack_2025",
        "queue": "care",
        "status": "open",
        "priority": "normal"
      }
    }
  ]
}
```

## harwood-logo.png

[Open the file](inputs/harwood-logo.png) · picture, 7 KB

Picture, 480 x 120 pixels (7 KB).

## harwood\_brand\_card.pdf

[Open the file](inputs/harwood_brand_card.pdf) · PDF, 48 KB

```
Brand card, web and email. October 2025
Harwood green
#1F4D3A
Headings, links
Brass
#C8963E
Buttons, rules
Cream
#FBF7EF
Page background
Ink
#222222
Body text
Type
Headings: Georgia, bold. Everything else: Arial. Body 16 px in email, never under 14.
Button
Brass background, white lettering, 4 px corners. One main button to a page or email.
Pay your bill
Voice
Write the way the counter staff talk. Short sentences. First names. Say what to do first, then why.
We say "instrument", "store", "bill day". We do not say "ticket", "valued customer" or "per our policy".
Email width and images
600 px. Logo at 240 x 60 from www.harwoodbandandorchestra.com/img/email/harwood-logo.png
No stock photos of children.
Sign-off
Customer Care
Harwood Band & Orchestra
2940 Irving Blvd, Dallas, TX 75247   214-555-0140
```

## hours\_and\_routes\_spring\_2026.xlsx

[Open the file](inputs/hours_and_routes_spring_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Stores**

| Store | Address | Phone | Monday | Tue-Fri | Saturday | Sunday |
|---|---|---|---|---|---|---|
| Dallas (main store and repair shop) | 2940 Irving Blvd, Dallas, TX 75247 | 214-555-0140 | 9:00-6:00 | 9:00-6:00 | 10:00-4:00 | Closed |
| Garland | 1175 W Walnut St, Garland, TX 75040 | 972-555-0162 | 10:00-6:30 | 10:00-6:30 | 10:00-4:00 | Closed |
| Plano | 2205 K Ave, Plano, TX 75074 | 972-555-0175 | 10:00-6:30 | 10:00-6:30 | 10:00-5:00 | Closed |
| Arlington | 1420 S Cooper St, Arlington, TX 76013 | 817-555-0128 | 10:00-6:30 | 10:00-6:30 | 10:00-4:00 | Closed |
| Mesquite | 1910 N Galloway Ave, Mesquite, TX 75149 | 972-555-0119 | Closed | 10:00-6:30 | 10:00-4:00 | Closed |

**Sheet: Closures and changes**

| Date | Where | What | Note |
|---|---|---|---|
| Mon Jan 19 | Dallas, Plano | Open 12:00-4:00 | Martin Luther King Jr. Day |
| Mon Jan 19 | Garland, Arlington, Mesquite | Closed | Martin Luther King Jr. Day |
| Mon Jan 19 | Office, phones, email, repair shop | Closed | Nobody working the queues |
| Mon Jan 19 | School routes | No pick-up | Monday schools are collected Wed Jan 21 instead |
| Sat Jan 24 | Garland | Closed | Inventory count |
| Mon Feb 16 | All stores | Normal hours | Presidents' Day. Several districts are out, so check with the school before leaving anything for pick-up |
| Mon Mar 16 - Fri Mar 20 | School routes | No pick-up | Spring break |

**Sheet: School routes**

| School | District | Pick-up day from Jan 5 | Leave by | Note |
|---|---|---|---|---|
| Alvarado Street MS | Mountain Creek ISD | Thursday | 8:30 a.m. | Was Wednesday until January 5 |
| Bent Oak MS | Duck Creek ISD | Wednesday | 8:30 a.m. | Deliver to orchestra hall, not office |
| Boone Elementary | Caddo Ridge ISD | Monday | 8:30 a.m. | Strings only |
| Caddo Ridge HS | Caddo Ridge ISD | Monday | 8:30 a.m. |   |
| Caddo Ridge MS | Caddo Ridge ISD | Monday | 8:30 a.m. |   |
| Cedar Bluff MS | Mountain Creek ISD | Thursday | 8:30 a.m. |   |
| Duck Creek HS | Duck Creek ISD | Wednesday | 8:30 a.m. |   |
| Duck Creek MS | Duck Creek ISD | Wednesday | 8:30 a.m. |   |
| Elm Prairie HS | Elm Prairie ISD | Tuesday | 8:30 a.m. |   |
| Elm Prairie MS | Elm Prairie ISD | Tuesday | 8:30 a.m. |   |
| Esperanza Elementary | Trinity Bend ISD | None |   | Pick-up ended December 12. Families use the Mesquite store. |
| Fairmeadow MS | Trinity Bend ISD | Friday | 8:30 a.m. |   |
| Harmon Creek MS | Elm Prairie ISD | None |   | Pick-up ended December 12. Families use the Arlington or Dallas store. |
| Hollis Woods MS | Trinity Bend ISD | Friday | 8:30 a.m. |   |
| Joe Pool Academy | Mountain Creek ISD | Thursday | 8:30 a.m. |   |
| Lake Highlands Christian | Private | Friday | 8:30 a.m. | Every second Friday: January 16, 30; February 13, 27 |
| Lakeview Sixth Grade Center | Caddo Ridge ISD | Monday | 8:30 a.m. |   |
| Larkspur Elementary | Duck Creek ISD | None |   | Pick-up ended December 12. Families use the Garland store. |
| Mountain Creek HS | Mountain Creek ISD | Thursday | 8:30 a.m. |   |
| Mountain Creek MS | Mountain Creek ISD | Thursday | 8:30 a.m. |   |
| Northline Elementary | Elm Prairie ISD | Tuesday | 8:30 a.m. | Strings only |
| Pecan Grove MS | Caddo Ridge ISD | Monday | 8:30 a.m. | Was Tuesday until January 5 |
| Rowlett Park MS | Duck Creek ISD | Wednesday | 8:30 a.m. | Was Monday until January 5 |
| Saint Brendan School | Private | Thursday | 8:30 a.m. | Ring at side gate |
| Sanger Avenue MS | Trinity Bend ISD | Friday | 8:30 a.m. | Was Tuesday until January 5 |
| Spring Branch Road MS | Duck Creek ISD | Wednesday | 8:30 a.m. |   |
| Stillwell MS | Elm Prairie ISD | Tuesday | 8:30 a.m. | Was Thursday until January 5 |
| Tarver MS | Caddo Ridge ISD | Monday | 8:30 a.m. |   |
| Trinity Bend HS | Trinity Bend ISD | Friday | 8:30 a.m. |   |
| Trinity Bend MS | Trinity Bend ISD | Friday | 8:30 a.m. |   |
| Whitaker MS | Elm Prairie ISD | Tuesday | 8:30 a.m. |   |
| White Rock Conservatory Charter | Charter | Friday | 8:30 a.m. |   |

## inbox\_jan12-14.mbox

[Open the file](inputs/inbox_jan12-14.mbox) · MBOX file, 142 KB

```
From noreply@harwoodbandandorchestra.com Mon Jan 12 08:41:36 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.57.248.245]) by mx1.harwoodbandandorchestra.com with ESMTPS id 623D70E61A; Mon, 12 Jan 2026 02:41:36 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
Reply-To: Alexa Grant <outreach@rankliftmedia.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website contact form: Something else
Date: Mon, 12 Jan 2026 02:41:36 -0600
Message-ID: <438b84858e14e7b7.707593@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-Harwood-Form: contact
X-Form-Page: /help
X-ReplyDesk-Ticket: 48208
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Name: Alexa Grant
Email: outreach@rankliftmedia.net
Topic: Something else
Account number:=20
Message:
Hi, I was looking at your website and noticed you are missing out on first pa=
ge rankings. We offer guaranteed SEO and 200 quality backlinks for $149. Repl=
y for a free audit!

From noreply@harwoodbandandorchestra.com Mon Jan 12 10:00:21 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.35.197.105]) by mx1.harwoodbandandorchestra.com with ESMTPS id 8692919B56; Mon, 12 Jan 2026 04:00:21 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Autopay exceptions for Jan 12
Date: Mon, 12 Jan 2026 04:00:21 -0600
Message-ID: <fb605f586a527eeb.62daf4@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-ReplyDesk-Ticket: 48210
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

9 autopay attempts did not go through ($331.42). Reason: no card on file.

Open the list: https://my.harwoodbandandorchestra.com/admin/autopay/exceptions

This message was sent automatically by the portal.

From it-support@harwoodbandandorchestra-mail.net Mon Jan 12 10:22:17 2026
Return-Path: <it-support@harwoodbandandorchestra-mail.net>
Received: from mail.harwoodbandandorchestra-mail.net (mail.harwoodbandandorchestra-mail.net [10.43.238.213]) by mx1.harwoodbandandorchestra.com with ESMTPS id 392CBF5D2A; Mon, 12 Jan 2026 04:22:17 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=softfail smtp.mailfrom=harwoodbandandorchestra-mail.net; dkim=none; dmarc=fail header.from=harwoodbandandorchestra-mail.net
From: IT Help Desk <it-support@harwoodbandandorchestra-mail.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Password expires today
Date: Mon, 12 Jan 2026 04:22:17 -0600
Message-ID: <d8cf5da311161892.97c641@harwoodbandandorchestra-mail.net>
X-ReplyDesk-Ticket: 48211
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Your mailbox password expires today. Sign in here to keep your current passwo=
rd: http://harwoodbandandorchestra-mail.net/login

From noreply-dmarc@reports.mailbrook.net Mon Jan 12 11:12:07 2026
Return-Path: <noreply-dmarc@reports.mailbrook.net>
Received: from mail.reports.mailbrook.net (mail.reports.mailbrook.net [10.12.234.229]) by mx1.harwoodbandandorchestra.com with ESMTPS id 5947517DEE; Mon, 12 Jan 2026 05:12:07 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=reports.mailbrook.net; dkim=pass header.d=reports.mailbrook.net; dmarc=pass header.from=reports.mailbrook.net
From: DMARC Reports <noreply-dmarc@reports.mailbrook.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Report Domain: harwoodbandandorchestra.com Submitter: mailbrook.net
Date: Mon, 12 Jan 2026 05:12:07 -0600
Message-ID: <33e8b3ca99f0d549.a5f144@reports.mailbrook.net>
X-ReplyDesk-Ticket: 48212
MIME-Version: 1.0
Content-Type: multipart/mixed; boundary="===============0652451388818292215=="

--===============0652451388818292215==
Content-Type: multipart/alternative; boundary="===============4715958751430783499=="

--===============4715958751430783499==
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit

Aggregate report attached.

--===============4715958751430783499==
Content-Type: text/html; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

<html><body><div dir="ltr">Aggregate report attached.<br>
</div></body></html>

--===============4715958751430783499==--

--===============0652451388818292215==
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
Content-Disposition: attachment; filename="mailbrook.net!harwoodbandandorchestra.com!1768003200!1768089599.xml"
MIME-Version: 1.0

<feedback><report_metadata><org_name>mailbrook.net</org_name></report_metadat=
a><policy_published><domain>harwoodbandandorchestra.com</domain><p>quarantine=
</p></policy_published></feedback>

--===============0652451388818292215==--

From news@borweekly.net Mon Jan 12 12:30:32 2026
Return-Path: <news@borweekly.net>
Received: from mail.borweekly.net (mail.borweekly.net [10.26.102.241]) by mx1.harwoodbandandorchestra.com with ESMTPS id 65C74D882E; Mon, 12 Jan 2026 06:30:32 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=borweekly.net; dkim=pass header.d=borweekly.net; dmarc=pass header.from=borweekly.net
From: Band & Orchestra Retailer <news@borweekly.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: This week: spring rental returns, what to expect
Date: Mon, 12 Jan 2026 06:30:32 -0600
Message-ID: <afa8e71b2f86714b.e3a79c@borweekly.net>
List-Unsubscribe: <https://borweekly.net/u/8841>
List-Id: <weekly.borweekly.net>
Precedence: bulk
X-ReplyDesk-Ticket: 48213
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

SPRING RENTAL RETURNS: WHAT TO EXPECT
How three dealers staff the January return wave. Also: cork prices, again.

Unsubscribe | Update preferences

From preinhardt@caddoridgeisd.org Mon Jan 12 12:49:55 2026
Return-Path: <preinhardt@caddoridgeisd.org>
Received: from mail.caddoridgeisd.org (mail.caddoridgeisd.org [10.11.87.104]) by mx1.harwoodbandandorchestra.com with ESMTPS id 2B74E18FEA; Mon, 12 Jan 2026 06:49:55 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=caddoridgeisd.org; dkim=pass header.d=caddoridgeisd.org; dmarc=pass header.from=caddoridgeisd.org
From: Paul Reinhardt <preinhardt@caddoridgeisd.org>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Can't log in to order
Date: Mon, 12 Jan 2026 06:49:55 -0600
Message-ID: <47c6f5215ed9458b.3a24fd@caddoridgeisd.org>
X-ReplyDesk-Ticket: 48215
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Good morning,

The new site won't take my login and I have reeds, valve oil and two reed cas=
es to order before we start contest music on the 26th. Password reset page sa=
ys first time here but I've had this account since 2017. Help?

Paul Reinhardt
Director of Bands, Caddo Ridge High School

From mteague@duckcreekisd.org Mon Jan 12 13:03:25 2026
Return-Path: <mteague@duckcreekisd.org>
Received: from mail.duckcreekisd.org (mail.duckcreekisd.org [10.41.211.182]) by mx1.harwoodbandandorchestra.com with ESMTPS id 80DD9040EE; Mon, 12 Jan 2026 07:03:25 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=duckcreekisd.org; dkim=pass header.d=duckcreekisd.org; dmarc=pass header.from=duckcreekisd.org
From: Marcus Teague <mteague@duckcreekisd.org>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Automatic reply: January statement available
Date: Mon, 12 Jan 2026 07:03:25 -0600
Message-ID: <e93d9c2d4872ac39.df0b4d@duckcreekisd.org>
X-Auto-Response-Suppress: All
Auto-Submitted: auto-replied
X-ReplyDesk-Ticket: 48217
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

I am out of the office through January 16 for TMEA planning. For band hall ac=
cess call the front office.

M. Teague

From MAILER-DAEMON Mon Jan 12 13:05:25 2026
Return-Path: <>
Received: from mail.mx2.dfwinbox.net (mail.mx2.dfwinbox.net [10.14.156.8]) by mx1.harwoodbandandorchestra.com with ESMTPS id 04046563D4; Mon, 12 Jan 2026 07:05:25 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=mx2.dfwinbox.net; dkim=pass header.d=mx2.dfwinbox.net; dmarc=pass header.from=mx2.dfwinbox.net
From: Mail Delivery Subsystem <mailer-daemon@mx2.dfwinbox.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Undelivered Mail Returned to Sender
Date: Mon, 12 Jan 2026 07:05:25 -0600
Message-ID: <130d8d8c0ee597e9.208af1@mx2.dfwinbox.net>
Auto-Submitted: auto-replied
X-ReplyDesk-Ticket: 48218
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

This is the mail system at host mx2.dfwinbox.net.

I'm sorry to have to inform you that your message could not be delivered to o=
ne or more recipients.

<tgarrity@dfwinbox.net>: host mx2.dfwinbox.net said: 550 5.1.1 User unknown

Subject: Your Harwood portal has moved

From noreply@harwoodbandandorchestra.com Mon Jan 12 13:42:26 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.41.9.66]) by mx1.harwoodbandandorchestra.com with ESMTPS id 77677428D2; Mon, 12 Jan 2026 07:42:26 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
Reply-To: Kristen Boyle <kboyle@pecanmail.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website contact form: Portal login
Date: Mon, 12 Jan 2026 07:42:26 -0600
Message-ID: <36761161b7683023.c1246b@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-Harwood-Form: contact
X-Form-Page: /contact
X-ReplyDesk-Ticket: 48219
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Name: Kristen Boyle
Email: kboyle@pecanmail.net
Topic: Portal login
Account number: 
Message:
My old password isn't working on the new site. How do I get in?

From devon.ashcraft@dfwinbox.net Mon Jan 12 14:15:06 2026
Return-Path: <devon.ashcraft@dfwinbox.net>
Received: from mail.dfwinbox.net (mail.dfwinbox.net [10.54.62.112]) by mx1.harwoodbandandorchestra.com with ESMTPS id 2AAC2796BD; Mon, 12 Jan 2026 08:15:06 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=dfwinbox.net; dkim=pass header.d=dfwinbox.net; dmarc=pass header.from=dfwinbox.net
From: Devon Ashcraft <devon.ashcraft@dfwinbox.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: can't log in
Date: Mon, 12 Jan 2026 08:15:06 -0600
Message-ID: <91067a6c7a055b34.727f60@dfwinbox.net>
X-ReplyDesk-Ticket: 48220
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Hello,

I have been a customer since 2021 and the site says it doesn't recognize my p=
assword. I've tried it three times and now I'm nervous about getting locked o=
ut. What am I supposed to do?

Devon Ashcraft

From wendy.strand@dfwinbox.net Mon Jan 12 14:52:07 2026
Return-Path: <wendy.strand@dfwinbox.net>
Received: from mail.dfwinbox.net (mail.dfwinbox.net [10.41.245.197]) by mx1.harwoodbandandorchestra.com with ESMTPS id 2651B1E346; Mon, 12 Jan 2026 08:52:07 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=dfwinbox.net; dkim=pass header.d=dfwinbox.net; dmarc=pass header.from=dfwinbox.net
From: Wendy Strand <wendy.strand@dfwinbox.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: oboe in the shop
Date: Mon, 12 Jan 2026 08:52:07 -0600
Message-ID: <77f13204fe5939d8.df8aa7@dfwinbox.net>
X-ReplyDesk-Ticket: 48221
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

My daughter's oboe has been in your repair shop since December 9. The ticket =
is R-5582. Nobody has called. When will it be done?

Wendy Strand

From melissa.trent@trinitypost.net Mon Jan 12 15:12:07 2026
Return-Path: <melissa.trent@trinitypost.net>
Received: from mail.trinitypost.net (mail.trinitypost.net [10.26.159.90]) by mx1.harwoodbandandorchestra.com with ESMTPS id CCD9EAF2D2; Mon, 12 Jan 2026 09:12:07 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=trinitypost.net; dkim=pass header.d=trinitypost.net; dmarc=pass header.from=trinitypost.net
From: Melissa Trent <melissa.trent@trinitypost.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Password
Date: Mon, 12 Jan 2026 09:12:07 -0600
Message-ID: <9b50e93ae4c4d08a.f09545@trinitypost.net>
X-ReplyDesk-Ticket: 48222
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

My password isn't working on the new portal. How do I reset it?

Melissa Trent

From noreply@harwoodbandandorchestra.com Mon Jan 12 15:37:26 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.14.235.201]) by mx1.harwoodbandandorchestra.com with ESMTPS id E8AFD73CD7; Mon, 12 Jan 2026 09:37:26 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
Reply-To: Evan Moss <evan.moss@mailbrook.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website contact form: Billing
Date: Mon, 12 Jan 2026 09:37:26 -0600
Message-ID: <f27c017a3a3aedd9.91f880@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-Harwood-Form: contact
X-Form-Page: /help
X-ReplyDesk-Ticket: 48224
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Name: Evan Moss
Email: evan.moss@mailbrook.net
Topic: Billing
Account number:=20
Message:
Need a statement for calendar year 2023 for an amended return. The portal onl=
y goes back to last January.

From chad.wernicke@dfwinbox.net Mon Jan 12 15:55:46 2026
Return-Path: <chad.wernicke@dfwinbox.net>
Received: from mail.dfwinbox.net (mail.dfwinbox.net [10.10.186.121]) by mx1.harwoodbandandorchestra.com with ESMTPS id 117EC588F6; Mon, 12 Jan 2026 09:55:46 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=dfwinbox.net; dkim=pass header.d=dfwinbox.net; dmarc=pass header.from=dfwinbox.net
From: Chad Wernicke <chad.wernicke@dfwinbox.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Re: [HB #47866] Loaner saxophone
Date: Mon, 12 Jan 2026 09:55:46 -0600
Message-ID: <02dbe39ab26e47c8.b5b677@dfwinbox.net>
In-Reply-To: <9d1a672debd194f0.ab8be9@harwoodbandandorchestra.com>
X-ReplyDesk-Ticket: 48225
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

Yes that works, see you Thursday at 4. Should I bring the one that's being re=
paired too?

Chad

On Fri, Jan 9, 2026 at 3:41 PM Harwood Customer Care <help@harwoodbandandorch=
estra.com> wrote:
> Hi Chad, the loaner alto is ready at the Dallas store. Would Thursday suit =
you?
>
> Arthur Little, Customer Care
> Harwood Band & Orchestra
> Pay a bill | Return an instrument | Store hours | Forgot password

From noreply@harwoodbandandorchestra.com Mon Jan 12 16:25:05 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.40.55.108]) by mx1.harwoodbandandorchestra.com with ESMTPS id C57D0A9BAF; Mon, 12 Jan 2026 10:25:05 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
Reply-To: Jo Ann Tibbs <joanntibbs@dfwinbox.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website contact form: Store info
Date: Mon, 12 Jan 2026 10:25:05 -0600
Message-ID: <3824d982ad24238c.353200@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-Harwood-Form: contact
X-Form-Page: /help
X-ReplyDesk-Ticket: 48228
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Name: Jo Ann Tibbs
Email: joanntibbs@dfwinbox.net
Topic: Store info
Account number: 
Message:
What's the address in Arlington and how late are you open on weekdays?

From becca@lindholmfamily.net Mon Jan 12 16:50:10 2026
Return-Path: <becca@lindholmfamily.net>
Received: from mail.lindholmfamily.net (mail.lindholmfamily.net [10.45.160.103]) by mx1.harwoodbandandorchestra.com with ESMTPS id 12583EE62D; Mon, 12 Jan 2026 10:50:10 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=lindholmfamily.net; dkim=pass header.d=lindholmfamily.net; dmarc=pass header.from=lindholmfamily.net
From: Becca Lindholm <becca@lindholmfamily.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website
Date: Mon, 12 Jan 2026 10:50:10 -0600
Message-ID: <3bb2e5ce6bc7b7cc.1220ed@lindholmfamily.net>
X-ReplyDesk-Ticket: 48229
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="===============5332251511033941227=="

--===============5332251511033941227==
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: quoted-printable

It won't accept my login since New Year's. My username is my email, same one =
I'm writing from. Is the site down?

Becca Lindholm

--===============5332251511033941227==
Content-Type: text/html; charset="utf-8"
Content-Transfer-Encoding: quoted-printable
MIME-Version: 1.0

<html><body><div dir=3D"ltr">It won&#x27;t accept my login since New Year&#x2=
7;s. My username is my email, same one I&#x27;m writing from. Is the site dow=
n?<br>
<br>
Becca Lindholm<br>
</div></body></html>

--===============5332251511033941227==--

From noreply@harwoodbandandorchestra.com Mon Jan 12 17:20:58 2026
Return-Path: <noreply@harwoodbandandorchestra.com>
Received: from mail.harwoodbandandorchestra.com (mail.harwoodbandandorchestra.com [10.11.68.213]) by mx1.harwoodbandandorchestra.com with ESMTPS id 0B17B6E198; Mon, 12 Jan 2026 11:20:58 -0600
Authentication-Results: mx1.harwoodbandandorchestra.com; spf=pass smtp.mailfrom=harwoodbandandorchestra.com; dkim=pass header.d=harwoodbandandorchestra.com; dmarc=pass header.from=harwoodbandandorchestra.com
From: Harwood Website <noreply@harwoodbandandorchestra.com>
Reply-To: Scott Mahaffey <scott.mahaffey@trinitypost.net>
To: Harwood Help <help@harwoodbandandorchestra.com>
Subject: Website contact form: Billing
Date: Mon, 12 Jan 2026 11:20:58 -0600
Message-ID: <eebfb591ef85f23b.613dcd@harwoodbandandorchestra.com>
Auto-Submitted: auto-generated
X-Harwood-Form: contact
X-Form-Page: /help
X-ReplyDesk-Ticket: 48230
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit
MIME-Version: 1.0

Name: Scott Mahaffey
Email: scott.mahaffey@trinitypost.net
Topic: Billing
Account number: 
Message:
You charged me twice on January 6. Both cleared. $41.10 each.

From cfitch@mailbrook.net Mon Jan 12 17:56:33 2026
Return-Path: <cfitch@mailbrook.net>

… (the rest is in the original file)
```

## inbox\_queues.xlsx

[Open the file](inputs/inbox_queues.xlsx) · Excel workbook, 6 KB

**Sheet: Queues**

| Queue | Who answers | What goes there | Written replies a day | Days worked | Waiting from before Jan 12 | Note |
|---|---|---|---|---|---|---|
| care | Dakota Mejia, Arthur Little | Returns, sizes, theft and loss, changes to an account, bereavement, general questions, anything that fits nowhere else | 24 (12 each) | Mon-Fri | 38 | Dakota is out Jan 20 and 21. Dakota answers Spanish for every queue. |
| billing | Lisa Sullivan | Charges, refunds, late fees, payment arrangements, card problems, buy-out figures worked by hand, older statements, disputes | 6 | Tue-Fri | 19 | Mondays are bank reconciliation. Refunds have to be checked one at a time. |
| repair | Omar Fox | Shop status, estimates, repairs that came back, rush jobs, condition of an instrument | 8 | Mon-Fri | 3 | Rush bench is possible if Omar hears by noon the day before. |
| school | Ngozi Hansen | Directors, district offices, purchase orders, school logins, booster clubs | 8 | Mon-Fri | 2 |   |
| portal | Walter Matthews | Portal faults, accessibility, privacy and data requests, anything showing the wrong account | 4 | Mon-Fri | 1 | Wrong-account reports: call ext. 118, do not leave in the queue. |
| Updated Wed Jan 14, 5:30 p.m. The count in column F leaves out everything that came in Jan 12 to 14. |   |   |   |   |   |   |
| Thursday and Friday this week go to the older mail first. Everyone works oldest to newest. Answers by email only; phones are on top of this and already allowed for. |   |   |   |   |   |   |
| Care phones: 214-555-0140, Mon-Fri 9:00-5:30. |   |   |   |   |   |   |

## portal\_switchover\_notes.docx

[Open the file](inputs/portal_switchover_notes.docx) · Word document, 38 KB

#### Portal switchover: notes for staff

Walter Matthews. Last changed Wednesday, January 14, 2026, 4:40 p.m. I keep this up to date as things get fixed. Ext. 118.

##### What changed

Family accounts moved to the new portal on Monday, January 5. Rentals, credit history and bill days came across. Passwords did not, so every family has to activate once.

##### Signing in the first time

1.  Go to my.harwoodbandandorchestra.com and choose First time here. There is no new account to create and old passwords will not work.

2.  Enter the email address on the rental account.

3.  Open the email from noreply@harwoodbandandorchestra.com, subject "Activate your Harwood account". It usually comes inside 10 minutes. Check spam.

4.  Press Activate, type the six-digit code from the same email on the next page, and choose a password.

The link is good for 48 hours. After that choose First time here again and a new one is sent. The link and code only ever go to the email address on the account, and the page does not say whether an address is on file. If someone no longer has that address, or it was never theirs, Customer Care has to change it: by phone with the account holder after the usual questions, or in a store with photo ID. We do not change it on the strength of an email.

##### Known problems

| No.  | What                                           | Who it touches                                                                                                     | Where it stands                                                                                                         |
|------|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| P-01 | January charged twice                          | Bill days 3, 4, 5 and 6. About 410 accounts.                                                                       | Lisa checks each one and refunds by hand. No dates to customers until she has confirmed theirs.                         |
| P-02 | Saved card missing                             | Cards keyed in at a store counter before August 2024                                                               | Customer adds the card again under Payments. Lisa decides on late fees one at a time.                                   |
| P-03 | Buy my instrument page shows too high a figure | Contracts opened before July 1, 2023. Their older rent credit did not load. From that date on the figure is right. | Fix due February 2. Until then Billing works these out by hand.                                                         |
| P-04 | Code boxes on the activation page              | Anyone using a keyboard only or a screen reader cannot get past them                                               | With the vendor, no date. I can activate an account by hand over the phone, weekdays 9 to 4.                            |
| P-05 | Activate button does nothing                   | iPhones and iPads on iOS 16 or older                                                                               | Opening the same email on a computer or a newer phone works. No fix planned.                                            |
| P-06 | Schools and directors trying the new portal    | All school accounts                                                                                                | They stay on orders.harwoodbandandorchestra.com until March 30, with the password they already had. Ngozi resets those. |
| P-07 | Statements                                     | Everyone                                                                                                           | Portal holds January 2025 onward. Anything older comes from Billing.                                                    |

##### What ReplyDesk can see

ReplyDesk used to pick up the account file every night from the old system. The last load was Sunday, January 4. The new portal is not feeding it yet and I do not have a date. The export in the shared folder is that January 4 file, the same one ReplyDesk is using.

##### Addresses that work

| Page                                 | Address                                           |
|--------------------------------------|---------------------------------------------------|
| Sign in, First time here             | https://my.harwoodbandandorchestra.com/           |
| Start a return, print a return tag   | https://my.harwoodbandandorchestra.com/returns    |
| Send in a repair, print a repair tag | https://my.harwoodbandandorchestra.com/repairs    |
| Buy my instrument                    | https://my.harwoodbandandorchestra.com/buy        |
| Payments, change a card              | https://my.harwoodbandandorchestra.com/payments   |
| Statements and receipts              | https://my.harwoodbandandorchestra.com/statements |
| Stores and hours                     | https://www.harwoodbandandorchestra.com/stores    |
| School pick-up days                  | https://www.harwoodbandandorchestra.com/routes    |
| School ordering                      | https://orders.harwoodbandandorchestra.com/       |

Everything under www.harwoodbandandorchestra.com/account and /returns was switched off with the old portal and gives a page-not-found.

## rental\_terms\_RA-25.pdf

[Open the file](inputs/rental_terms_RA-25.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
Harwood Band & Orchestra  |  2940 Irving Blvd, Dallas, TX 75247  |  214-555-0140  |  Form RA-25
Page 1
Harwood Band & Orchestra
Rental Agreement: Terms, 2025-26 school year
Form RA-25, revised July 2025. Applies to every rental open on or after August 1, 2025, whatever year it began.
1. Month to month
Your rental runs one month at a time. There is no minimum after the first month. The monthly charge is taken on
your bill day, which is printed on your agreement and shown in your account.
2. What the monthly charge is made of
The charge is rent, the Care Plan if you chose it, and sales tax. Only the rent part builds credit toward buying the
instrument (section 8).
3. Ending your rental
Your rental ends on the day we check the instrument in. That is the day you hand it over at one of our stores, or
the day our driver collects it from your school. Leaving it in a band hall, with a teacher or at a school office does
not end the rental until our driver has it. To avoid the next charge, the instrument must be checked in no later
than the day before your bill day. We do not refund part of a month already charged.
4. How to return
At a store. Any of our five stores can check in any rental, wherever it began. No appointment. Bring the
instrument, its case and everything that came in it: mouthpiece, ligature, neck strap, bow, shoulder rest. Give the
account holder's name. You will be handed a numbered return slip; keep it.
By school pick-up. Where your school is on our route, start the return in your account, print the return tag, tie it
to the case and leave it in the band or orchestra hall by 8:30 a.m. on your school's pick-up day. The driver cannot
take a case with no tag. A return slip is emailed when the driver scans it. Not every school has pick-up, so check
the route page before you leave anything there.
By mail. Please do not ship an instrument on your own. If you have moved out of reach of a store, Customer
Care can arrange a prepaid label.
5. Missing or damaged parts
Anything missing at check-in is billed at the current shop price. Ordinary wear is not billed.
6. Care Plan
If your account has the Care Plan, we repair damage from normal use and from accidents at no charge. The
Care Plan does not cover loss, theft, fire or flood, and it does not cover things that wear out: reeds, strings, valve
oil, rosin, drum heads. Without the Care Plan the shop gives you a written estimate and does nothing until you
approve it.
7. Repairs
Bring the instrument to any store. On school routes you may send it in with a repair tag, printed from your
account, tied to the case. Most repairs take 5 to 7 working days from the day the shop has it. If yours will take
longer than 5 working days, ask for a loaner of the same kind. Loaners are free while stock lasts. Please do not
try a repair at home.

--- page 2 of 2 ---
Harwood Band & Orchestra  |  2940 Irving Blvd, Dallas, TX 75247  |  214-555-0140  |  Form RA-25
Page 2
8. Buying the instrument
All rent paid on an account counts toward the purchase price, up to the full price. Care Plan charges and tax do
not count. If you buy before your credit reaches the full price, we take 20 percent off what is left. Sales tax is
added to what you pay. The account holder can buy at any time, online or at a store. We mail a letter of
ownership within 10 working days of payment.
9. Changing size
Violins, violas and cellos can be changed for a larger or smaller size at any store as often as your player needs,
with no exchange fee and no appointment. Bring the player so we can measure. Your rent credit moves with you.
The monthly charge may change with the size; the store will tell you before you agree.
10. Payment
Autopay takes the monthly charge from the card in your account. A charge more than 10 days late carries a $10
late fee. Cards are added or changed in your account or in person at a store. Please never send a card number
by email.
11. Theft and loss
You are responsible for the instrument until it is checked in. Tell us as soon as you know it is gone. If it was
stolen, send us a police report within 10 days of finding out; with a report your cost is limited to the remaining
balance less 20 percent. Monthly charges continue until Customer Care has recorded the loss.
12. Trouble paying
Call or write to Billing before your bill day. We can usually move a bill day once in a school year and can
sometimes arrange more.
13. School instruments
Instruments supplied to a school or district on a purchase order are covered by that order, not by these terms.
14. Your information
We use your information to run your rental. We do not sell it. Our privacy notice is at
www.harwoodbandandorchestra.com/privacy.
```

## replay.py

[Open the file](inputs/replay.py) · Python code, 13 KB

```
#!/usr/bin/env python3
"""ReplyDesk dry run, version 3.2

Runs a ReplyDesk autoreply file against an exported mailbox and shows what
would be sent. Nothing leaves your machine.

  python3 replay.py autoreply.json inbox.mbox accounts.csv -o results.csv
  python3 replay.py autoreply.json inbox.mbox accounts.csv -o results.csv --render out/
  python3 replay.py autoreply.json inbox.mbox accounts.csv --at 2026-01-20T09:00

--render writes every reply, filled in, as HTML and text.
--at     is the moment the replies go out (default 2026-01-16T17:00).

Needs Python 3.8 or later and nothing else. See the Admin Guide for the file format.
"""
import argparse, csv, html, json, mailbox, os, re, sys, unicodedata
from datetime import datetime
from email.header import decode_header, make_header
from email.utils import getaddresses, parsedate_to_datetime

OUR_DOMAIN = "harwoodbandandorchestra.com"
QUEUES = {"care", "billing", "repair", "school", "portal", "none"}
STATUSES = {"open", "solved", "closed"}
OPS = {"has", "has_all", "is", "starts", "ends", "exists", "before", "after", "pattern"}
DEFAULTS = {
    "reply_to_source": "from",
    "include_original": True,
    "envelope_sender": "mailbox",
    "max_replies_per_sender_24h": 0,
    "headers": {},
    "notices": [],
}
FORM_FIELDS = ("name", "email", "topic", "account", "message")


# ---------- text ----------
def norm(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub("['‘’]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def phrase_re(p):
    parts = []
    for w in norm(p).split(" "):
        star = w.endswith("*")
        w = w.rstrip("*")
        parts.append(re.escape(w) + (r"\w*" if star else ""))
    return re.compile(r"(?<!\w)" + r"\s".join(parts) + r"(?!\w)")


def has(text, p):
    return bool(phrase_re(p).search(norm(text)))


def card_number(text):
    for m in re.finditer(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)", text or ""):
        d = [int(c) for c in re.sub(r"\D", "", m.group())][::-1]
        if 13 <= len(d) <= 19 and (sum(d[0::2]) + sum(sum(divmod(2 * x, 10)) for x in d[1::2])) % 10 == 0:
            return True
    return False


def unquoted(body):
    out = []
    for line in body.splitlines():
        if line.startswith(">"):
            continue
        if re.match(r"^(On .+ wrote:|El .+ escribi\S+:|-{3,} ?Original Message ?-{3,})\s*$", line.strip()):
            break
        out.append(line)
    return "\n".join(out).strip()


# ---------- messages ----------
def hdr(msg, name):
    v = msg.get(name)
    return "" if v is None else re.sub(r"\s+", " ", str(make_header(decode_header(str(v))))).strip()


def addr(v):
    got = getaddresses([v]) if v else []
    return (got[0][0], got[0][1].lower()) if got else ("", "")


def body_of(msg):
    plain, rich, files = "", "", 0
    for part in msg.walk():
        if part.is_multipart():
            continue
        if part.get_filename():
            files += 1
            continue
        raw = part.get_payload(decode=True) or b""
        txt = raw.decode(part.get_content_charset() or "utf-8", "replace")
        if part.get_content_type() == "text/plain" and not plain:
            plain = txt
        elif part.get_content_type() == "text/html" and not rich:
            rich = txt
    if not plain and rich:
        plain = html.unescape(re.sub(r"<[^>]+>", " ", rich))
    return plain.replace("\r\n", "\n").strip(), files


def read_form(body):
    out = {k: "" for k in FORM_FIELDS}
    m = re.search(r"^Message:\s*(.*)\Z", body, re.S | re.M)
    if m:
        out["message"] = m.group(1).strip()
        body = body[: m.start()]
    for label, key in (("Name", "name"), ("Email", "email"), ("Topic", "topic"), ("Account number", "account")):
        m = re.search(r"^%s:[ \t]*(.*)$" % label, body, re.M)
        if m:
            out[key] = m.group(1).strip()
    return out


def load(mbox_path, acct_path):
    by_mail, by_no = {}, {}
    with open(acct_path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            by_no[r["account_no"]] = r
            by_mail.setdefault(r["email"].lower(), r)
    msgs = []
    for m in mailbox.mbox(mbox_path, create=False):
        d = {"_msg": m, "ticket": hdr(m, "X-ReplyDesk-Ticket"), "date": parsedate_to_datetime(hdr(m, "Date"))}
        d["from_name"], d["from"] = addr(hdr(m, "From"))
        d["reply_to_name"], d["reply_to"] = addr(hdr(m, "Reply-To"))
        d["from_domain"] = d["from"].split("@")[-1]
        d["to"], d["subject"] = hdr(m, "To"), hdr(m, "Subject")
        d["body"], d["attachments"] = body_of(m)
        d["body_new"] = unquoted(d["body"])
        d["form"] = read_form(d["body"]) if hdr(m, "X-Harwood-Form") else {k: "" for k in FORM_FIELDS}
        d["text"] = d["form"]["message"] if hdr(m, "X-Harwood-Form") else d["subject"] + "\n" + d["body_new"]
        acct, how = {}, "none"
        if d["from"] in by_mail:
            acct, how = by_mail[d["from"]], "from"
        elif d["reply_to"] in by_mail:
            acct, how = by_mail[d["reply_to"]], "reply_to"
        else:
            m2 = re.search(r"\bHB[- ]?(\d{6})\b", d["body_new"] + " " + d["subject"], re.I)
            if m2 and "HB-" + m2.group(1) in by_no:
                acct, how = by_no["HB-" + m2.group(1)], "account_number"
        d["account"] = dict(acct, match=how)
        msgs.append(d)
    return sorted(msgs, key=lambda x: x["date"])


# ---------- rules ----------
def value(d, field):
    if field.startswith("header:"):
        return hdr(d["_msg"], field[7:])
    if field.startswith("account."):
        return d["account"].get(field[8:], "")
    if field.startswith("form."):
        return d["form"].get(field[5:], "")
    if field == "attachments":
        return str(d["attachments"])
    return d[field]


def test(d, c):
    for g in ("all", "any", "none"):
        if g in c:
            res = [test(d, x) for x in c[g]]
            ok = all(res) if g == "all" else any(res) if g == "any" else not any(res)
            if not ok:
                return False
    if "field" not in c:
        return True
    v = value(d, c["field"])
    for op in OPS & set(c):
        want = c[op]
        many = want if isinstance(want, list) else [want]
        if op == "has":
            ok = any(has(v, w) for w in many)
        elif op == "has_all":
            ok = all(has(v, w) for w in many)
        elif op == "is":
            ok = norm(v) in [norm(w) for w in many]
        elif op == "starts":
            ok = any(norm(v).startswith(norm(w)) for w in many)
        elif op == "ends":
            ok = any(norm(v).endswith(norm(w)) for w in many)
        elif op == "exists":
            ok = bool(v) == bool(want)
        elif op == "before":
            ok = bool(v) and v < want
        elif op == "after":
            ok = bool(v) and v > want
        else:
            ok = card_number(v) if want == "card_number" else False
        if not ok:
            return False
    return True


def check(cfg, base):
    errs = []
    fields = {"from", "from_name", "from_domain", "reply_to", "to", "subject", "body", "body_new", "text", "attachments"}

    def cond(c, where):
        extra = set(c) - OPS - {"field", "all", "any", "none"}
        if extra:
            errs.append("%s: unknown condition key %s" % (where, ", ".join(sorted(extra))))
        for g in ("all", "any", "none"):
            for x in c.get(g, []):
                cond(x, where)
        f = c.get("field")
        if f and f not in fields and not f.startswith(("header:", "account.", "form.")):
            errs.append("%s: unknown field %s" % (where, f))
        if f and not OPS & set(c):
            errs.append("%s: condition on %s has no test" % (where, f))

    for k in cfg.get("settings", {}):
        if k not in DEFAULTS:
            errs.append("settings: unknown setting %s" % k)
    for tid, t in cfg.get("templates", {}).items():
        for k in ("html_file", "text_file"):
            if t.get(k) and not os.path.isfile(os.path.join(base, t[k])):
                errs.append("template %s: %s not found" % (tid, t[k]))
        if not t.get("subject"):
            errs.append("template %s: no subject" % tid)
    seen = set()
    for i, r in enumerate(cfg.get("rules", []), 1):
        rid = r.get("id") or "rule %d" % i
        if rid in seen:
            errs.append("%s: id used twice" % rid)
        seen.add(rid)
        cond(r.get("when", {}), rid)
        th = r.get("then", {})
        if th.get("send") and th["send"] not in cfg.get("templates", {}):
            errs.append("%s: no template called %s" % (rid, th["send"]))
        if th.get("queue", "care") not in QUEUES:
            errs.append("%s: unknown queue %s" % (rid, th["queue"]))
        if th.get("status", "open") not in STATUSES:
            errs.append("%s: unknown status %s" % (rid, th["status"]))
    return errs


# ---------- sending ----------
def fields_for(d, name, cfg, at):
    acct = d["account"]
    first = acct.get("first") or d["form"]["name"].split(" ")[0] or name.split(" ")[0]
    vals = {"customer.first_name": first, "customer.email": d["form"]["email"] or d["from"],
            "ticket.id": d["ticket"], "ticket.subject": d["subject"]}
    vals.update({"account." + k: v for k, v in acct.items()})
    live = [n for n in cfg["settings"]["notices"] if n["from"] <= at.strftime("%Y-%m-%d") <= n["until"]]
    vals["notice.en"] = " ".join(n.get("en", "") for n in live).strip()
    vals["notice.es"] = " ".join(n.get("es", "") for n in live).strip()
    return vals


def fill(s, vals, esc=False):
    def sub(m):
        key, _, alt = m.group(1).partition("|")
        v = vals.get(key.strip(), "") or alt.strip()
        return html.escape(v) if esc else v
    return re.sub(r"\{\{\s*(.*?)\s*\}\}", sub, s)


def part(t, kind, base):
    if t.get(kind + "_file"):
        with open(os.path.join(base, t[kind + "_file"]), encoding="utf-8") as f:
            return f.read()
    return t.get(kind, "")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config"), ap.add_argument("mailbox"), ap.add_argument("accounts")
    ap.add_argument("-o", "--out", default="results.csv")
    ap.add_argument("--render", metavar="DIR")
    ap.add_argument("--at", default="2026-01-16T17:00")
    a = ap.parse_args()
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    base = os.path.dirname(os.path.abspath(a.config))
    errs = check(cfg, base)
    if errs:
        sys.exit("This file will not import:\n  " + "\n  ".join(errs))
    cfg["settings"] = dict(DEFAULTS, **cfg.get("settings", {}))
    at, st = datetime.fromisoformat(a.at), cfg["settings"]
    if a.render:
        os.makedirs(a.render, exist_ok=True)
    sent, rows, tally = {}, [], {}
    for d in load(a.mailbox, a.accounts):
        rule = next((r for r in cfg["rules"] if test(d, r.get("when", {}))), None)
        then = rule.get("then", {}) if rule else {}
        tid, note, name, to = then.get("send") or "", "", "", ""
        if tid:
            use_rt = st["reply_to_source"] == "reply_to" and d["reply_to"]
            name, to = (d["reply_to_name"], d["reply_to"]) if use_rt else (d["from_name"], d["from"])
            cap = st["max_replies_per_sender_24h"]
            if not to:
                tid, note = "", "no address to reply to"
            elif cap and sent.get(to, 0) >= cap:
                tid, note = "", "held: sender limit reached"
            else:
                sent[to] = sent.get(to, 0) + 1
                if to.endswith("@" + OUR_DOMAIN):
                    note = "goes to our own domain"
        if tid and a.render:
            t, vals = cfg["templates"][tid], fields_for(d, name, cfg, at)
            stem = os.path.join(a.render, "%s_%s" % (d["ticket"], tid))
            txt = fill(part(t, "text", base), vals)
            rich = fill(part(t, "html", base), vals, True)
            if st["include_original"]:
                txt += "\n\n--- Your message ---\n" + d["body"]
                rich += "<hr><pre>" + html.escape(d["body"]) + "</pre>" if rich else ""
            head = "To: %s\nSubject: %s\n" % (to, fill(t["subject"], vals))
            head += "".join("%s: %s\n" % kv for kv in st["headers"].items())
            with open(stem + ".txt", "w", encoding="utf-8") as f:
                f.write(head + "\n" + txt)
            if rich:
                with open(stem + ".html", "w", encoding="utf-8") as f:
                    f.write(rich)
        row = {"ticket": d["ticket"], "received": d["date"].strftime("%Y-%m-%d %H:%M"), "from": d["from"],
               "subject": d["subject"], "rule": rule["id"] if rule else "(no rule matched)", "template_sent": tid,
               "sent_to": to if tid else "", "queue": then.get("queue", "care"), "status": then.get("status", "open"),
               "priority": then.get("priority", "normal"), "account_match": d["account"]["match"], "note": note}
        rows.append(row)
        k = (row["rule"], tid or "-", row["queue"], row["status"])
        tally[k] = tally.get(k, 0) + 1
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader(), w.writerows(rows)
    print("%d messages, %d replies would be sent\n" % (len(rows), sum(1 for r in rows if r["template_sent"])))
    print("%-30s %-22s %-8s %-7s %s" % ("rule", "template sent", "queue", "status", "count"))
    for k, n in sorted(tally.items(), key=lambda x: -x[1]):
        print("%-30s %-22s %-8s %-7s %d" % (k + (n,)))


if __name__ == "__main__":
    main()
```

## replydesk\_accounts\_2026-01-04.csv

[Open the file](inputs/replydesk_accounts_2026-01-04.csv) · CSV table, 70 KB

| account\_no | type | first | last | email | phone | school | route\_day | instrument | contract\_opened | bill\_day | monthly\_total | care\_plan | autopay | card\_last4 | balance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HB-102872 | family | Alonzo | Gaines | againes@northtexmail.net | 469-555-0173 | Duck Creek MS | Wednesday | Alto saxophone | 2021-08-04 | 4 | 88.37 | Y | Y | 3680 | 0.00 |
| HB-102934 | family | Mabel | Brandt | mabelbrandt26@northtexmail.net | 214-555-0181 | Duck Creek MS | Wednesday | Cello 3/4 | 2021-08-07 | 23 | 78.97 | N | Y | 2353 | 0.00 |
| HB-102967 | family | Cheryl | Pacheco | cheryl.pacheco@pecanmail.net | 817-555-0147 | Alvarado Street MS | Wednesday | Clarinet | 2021-08-14 | 16 | 35.98 | Y | Y | 8621 | 0.00 |
| HB-103044 | family | Nadia | Nance | nadianance12@northtexmail.net | 469-555-0142 | Boone Elementary | Monday | Cello 4/4 | 2021-08-19 | 16 | 93.22 | Y | Y | 3437 | 0.00 |
| HB-103092 | family | Delia | Nava | delia.nava@dfwinbox.net | 972-555-0139 | Stillwell MS | Thursday | Trombone | 2021-08-22 | 28 | 44.76 | Y | N |   | 0.00 |
| HB-103109 | family | Megan | Fenner | megan.fenner@pecanmail.net | 972-555-0105 | Sanger Avenue MS | Tuesday | Clarinet | 2021-08-17 | 10 | 34.24 | Y | Y | 5679 | 44.24 |
| HB-103171 | family | Damon | Truitt | damon.truitt@pecanmail.net | 214-555-0149 | Boone Elementary | Monday | Viola 13 in | 2021-08-26 | 10 | 31.90 | Y | Y | 1991 | 0.00 |
| HB-103196 | family | Hector | Hinojosa | hector.hinojosa@northtexmail.net | 469-555-0155 | Pecan Grove MS | Tuesday | Cello 3/4 | 2021-08-26 | 2 | 64.53 | Y | N |   | 0.00 |
| HB-103214 | family | Anita | Harbison | anitaharbison44@bluebonnetmail.net | 817-555-0170 | Caddo Ridge MS | Monday | Trumpet | 2021-09-02 | 14 | 47.58 | Y | Y | 7668 | 0.00 |
| HB-103233 | family | Micah | Cobb | mcobb@pecanmail.net | 214-555-0172 | Alvarado Street MS | Wednesday | Cello 4/4 | 2021-08-28 | 20 | 91.79 | Y | Y | 7647 | 0.00 |
| HB-103246 | family | Rosalind | Stamps | rosalind.stamps@pecanmail.net | 214-555-0143 | Tarver MS | Monday | Flute | 2021-09-04 | 1 | 37.33 | Y | Y | 3503 | 0.00 |
| HB-103256 | family | Devon | Ashcraft | devon.ashcraft@dfwinbox.net | 214-555-0121 | Lake Highlands Christian | Friday | Cello 1/2 | 2021-08-30 | 24 | 59.16 | Y | Y | 3402 | 0.00 |
| HB-103282 | family | Blanca | Jarvis | blancajarvis38@mailbrook.net | 469-555-0130 | Elm Prairie HS | Tuesday | Trombone | 2021-09-04 | 15 | 38.93 | Y | Y | 1811 | 38.93 |
| HB-103285 | family | Hank | Goforth | hgoforth@dfwinbox.net | 214-555-0156 | Caddo Ridge MS | Monday | Violin 3/4 | 2021-09-01 | 12 | 33.27 | Y | Y | 0589 | 0.00 |
| HB-103296 | family | Nadia | Banks | nadia.banks@bluebonnetmail.net | 817-555-0191 | Duck Creek MS | Wednesday | Clarinet | 2021-09-02 | 14 | 46.40 | Y | Y | 2564 | 56.40 |
| HB-103302 | family | Nadia | Dobbs | nadia.dobbs@trinitypost.net | 817-555-0176 | Joe Pool Academy | Thursday | Clarinet | 2021-09-06 | 13 | 39.76 | Y | N |   | 0.00 |
| HB-103339 | family | Anita | Barrera | anita.barrera@bluebonnetmail.net | 817-555-0100 | Mountain Creek MS | Thursday | Violin 4/4 | 2021-09-08 | 3 | 32.06 | Y | Y | 4997 | 32.06 |
| HB-103351 | family | Denise | Yarbrough | denise.yarbrough@dfwinbox.net | 817-555-0127 | Mountain Creek HS | Thursday | Cello 4/4 | 2021-09-09 | 26 | 77.60 | Y | Y | 1839 | 0.00 |
| HB-103352 | family | Leo | Webb | lwebb@northtexmail.net | 214-555-0129 | Lake Highlands Christian | Friday | Viola 14 in | 2021-09-06 | 12 | 32.71 | Y | N |   | 42.71 |
| HB-103361 | family | Imani | Tran | imanitran80@dfwinbox.net | 469-555-0155 | Whitaker MS | Tuesday | Viola 14 in | 2021-09-07 | 28 | 30.56 | N | N |   | 0.00 |
| HB-103422 | family | Rita | Brandt | rbrandt@trinitypost.net | 469-555-0144 | Duck Creek HS | Wednesday | Clarinet | 2021-09-14 | 12 | 38.68 | Y | Y | 2090 | 97.36 |
| HB-103460 | family | Vicente | Macias | vicentemacias64@bluebonnetmail.net | 972-555-0115 | Joe Pool Academy | Thursday | Violin 1/2 | 2021-09-12 | 28 | 19.37 | N | Y | 6748 | 0.00 |
| HB-103466 | family | Terrence | Dang | tdang@trinitypost.net | 972-555-0192 | White Rock Conservatory Charter | Friday | Cello 4/4 | 2021-09-20 | 9 | 73.59 | Y | Y | 5614 | 0.00 |
| HB-103478 | family | Theo | Sykes | tsykes@northtexmail.net | 469-555-0183 | Saint Brendan School | Thursday | Cello 1/2 | 2021-09-15 | 27 | 67.79 | Y | Y | 9546 | 0.00 |
| HB-103517 | family | Ramona | Shah | ramona.shah@dfwinbox.net | 214-555-0189 | Trinity Bend HS | Friday | Trombone | 2021-09-20 | 17 | 39.49 | N | Y | 4660 | 0.00 |
| HB-103536 | family | Wade | Banks | wade.banks@pecanmail.net | 817-555-0139 | Northline Elementary | Tuesday | Alto saxophone | 2021-09-19 | 22 | 70.06 | Y | Y | 1149 | 70.06 |
| HB-103552 | family | Glenn | Tatum | glenn.tatum@trinitypost.net | 469-555-0107 | Duck Creek HS | Wednesday | Trombone | 2021-09-19 | 27 | 44.70 | Y | Y | 0822 | 0.00 |
| HB-103579 | family | Theo | Fenner | theofenner83@dfwinbox.net | 469-555-0113 | Fairmeadow MS | Friday | Viola 14 in | 2021-09-22 | 1 | 35.06 | Y | Y | 9114 | 0.00 |
| HB-103677 | family | Ruben | Guerra | rguerra@dfwinbox.net | 972-555-0110 | Mountain Creek MS | Thursday | Trombone | 2021-10-03 | 19 | 47.48 | Y | Y | 4373 | 0.00 |
| HB-103711 | family | Megan | Abbott | megan.abbott@pecanmail.net | 817-555-0173 | Lakeview Sixth Grade Center | Monday | Clarinet | 2021-10-06 | 26 | 37.51 | Y | Y | 8694 | 0.00 |
| HB-103731 | family | Hank | Bledsoe | hbledsoe@trinitypost.net | 817-555-0105 | Whitaker MS | Tuesday | Cello 1/2 | 2021-10-07 | 7 | 57.22 | N | Y | 6014 | 0.00 |
| HB-103775 | family | Ashlee | Eads | ashleeeads14@bluebonnetmail.net | 972-555-0174 | Alvarado Street MS | Wednesday | Cello 3/4 | 2021-10-06 | 28 | 75.02 | Y | Y | 5657 | 0.00 |
| HB-103858 | family | Megan | Nance | megan.nance@pecanmail.net | 214-555-0139 | Spring Branch Road MS | Wednesday | Viola 14 in | 2021-10-14 | 22 | 32.71 | Y | Y | 7950 | 0.00 |
| HB-103884 | family | Ruben | Rangel | ruben.rangel@trinitypost.net | 972-555-0167 | Fairmeadow MS | Friday | Violin 3/4 | 2021-10-22 | 26 | 32.34 | Y | Y | 9816 | 0.00 |
| HB-103889 | family | Hector | Sharpe | hsharpe@dfwinbox.net | 817-555-0121 | Trinity Bend HS | Friday | Cello 4/4 | 2021-10-14 | 23 | 82.40 | Y | Y | 2317 | 0.00 |
| HB-103915 | family | Ramona | Acosta | racosta@northtexmail.net | 214-555-0161 | Tarver MS | Monday | Violin 4/4 | 2021-10-22 | 3 | 40.05 | Y | Y | 5472 | 0.00 |
| HB-104022 | family | Lucas | Webb | lucaswebb12@mailbrook.net | 469-555-0179 | Tarver MS | Monday | Violin 1/2 | 2021-10-26 | 11 | 25.31 | Y | Y | 0800 | 0.00 |
| HB-104037 | family | Kirk | Sykes | ksykes@mailbrook.net | 214-555-0154 | Stillwell MS | Thursday | Clarinet | 2021-11-02 | 25 | 41.54 | Y | Y | 9502 | 0.00 |
| HB-104191 | family | Dalia | Valdez | dvaldez@mailbrook.net | 214-555-0198 | Duck Creek MS | Wednesday | Alto saxophone | 2021-11-08 | 3 | 75.38 | Y | Y | 8019 | 0.00 |
| HB-104248 | family | Alma | Bowen | abowen@northtexmail.net | 972-555-0142 | Boone Elementary | Monday | Cello 3/4 | 2021-11-13 | 20 | 73.86 | N | Y | 2504 | 0.00 |
| HB-104250 | family | Glenn | Dorsey | glenndorsey20@trinitypost.net | 469-555-0130 | Stillwell MS | Thursday | Violin 4/4 | 2021-11-11 | 13 | 30.23 | N | Y | 0579 | 0.00 |
| HB-104394 | family | Rita | Brandt | ritabrandt44@dfwinbox.net | 469-555-0195 | Mountain Creek HS | Thursday | Viola 13 in | 2021-11-24 | 27 | 32.09 | Y | Y | 6325 | 0.00 |
| HB-104456 | family | Raul | Zamora | raul.zamora@bluebonnetmail.net | 972-555-0189 | Lake Highlands Christian | Friday | Clarinet | 2021-12-04 | 27 | 30.69 | Y | N |   | 40.69 |
| HB-104591 | family | Valerie | Rutledge | vrutledge@pecanmail.net | 817-555-0125 | Rowlett Park MS | Monday | Cello 1/2 | 2021-12-09 | 1 | 62.52 | Y | Y | 1936 | 0.00 |
| HB-104611 | family | Lamar | McAdoo | lamar.mcadoo@dfwinbox.net | 817-555-0179 | Stillwell MS | Thursday | Violin 1/2 | 2021-12-07 | 23 | 25.70 | Y | Y | 1896 | 0.00 |
| HB-104799 | family | Salma | Sykes | ssykes@mailbrook.net | 817-555-0118 | Elm Prairie HS | Tuesday | Violin 4/4 | 2021-12-26 | 1 | 36.56 | Y | Y | 7078 | 0.00 |
| HB-107782 | family | Stefan | Carver | stefan.carver@pecanmail.net | 214-555-0141 | Joe Pool Academy | Thursday | Clarinet | 2022-08-09 | 23 | 42.78 | Y | Y | 3067 | 0.00 |
| HB-107880 | family | Blanca | Valdez | blancavaldez33@pecanmail.net | 214-555-0109 | Caddo Ridge MS | Monday | Violin 3/4 | 2022-08-14 | 24 | 32.53 | N | Y | 0184 | 0.00 |
| HB-107915 | family | Alicia | Renner | alicia.renner@mailbrook.net | 469-555-0146 | Mountain Creek HS | Thursday | Cello 1/2 | 2022-08-18 | 21 | 66.49 | N | Y | 0155 | 0.00 |
| HB-107920 | family | Dalia | Espinoza | daliaespinoza18@northtexmail.net | 214-555-0155 | Caddo Ridge MS | Monday | Violin 4/4 | 2022-08-19 | 12 | 36.88 | Y | N |   | 36.88 |
| HB-108000 | family | Clint | Cantu | ccantu@bluebonnetmail.net | 972-555-0119 | White Rock Conservatory Charter | Friday | Viola 13 in | 2022-08-24 | 21 | 25.15 | Y | Y | 3217 | 0.00 |
| HB-108001 | family | Evan | Moss | evan.moss@mailbrook.net | 469-555-0111 | Hollis Woods MS | Friday | Alto saxophone | 2022-08-20 | 9 | 77.13 | Y | Y | 0154 | 0.00 |
| HB-108059 | family | Rosalind | Le | rle@northtexmail.net | 469-555-0122 | Larkspur Elementary | Wednesday | Viola 13 in | 2022-08-23 | 1 | 34.31 | Y | Y | 8934 | 34.31 |
| HB-108067 | family | Rosalind | Dobbs | rosalind.dobbs@dfwinbox.net | 817-555-0111 | Lake Highlands Christian | Friday | Viola 13 in | 2022-08-23 | 16 | 31.00 | Y | Y | 3753 | 0.00 |
| HB-108068 | family | Reggie | Coles | reggie.coles@mailbrook.net | 817-555-0195 | Boone Elementary | Monday | Trumpet | 2022-08-23 | 13 | 45.80 | Y | Y | 6789 | 55.80 |
| HB-108074 | family | Kevin | Straub | kevin.straub@northtexmail.net | 214-555-0190 | Harmon Creek MS | Tuesday | Alto saxophone | 2022-08-27 | 12 | 73.58 | N | Y | 0469 | 0.00 |
| HB-108113 | family | Ruth | Pruitt | rpruitt@bluebonnetmail.net | 817-555-0170 | Saint Brendan School | Thursday | Clarinet | 2022-08-27 | 19 | 41.12 | N | N |   | 41.12 |
| HB-108120 | family | Ursula | Valdez | ursula.valdez@mailbrook.net | 469-555-0155 | Spring Branch Road MS | Wednesday | Violin 3/4 | 2022-08-30 | 28 | 32.07 | Y | N |   | 0.00 |
| HB-108135 | family | Micah | Davila | mdavila@northtexmail.net | 817-555-0124 | Hollis Woods MS | Friday | Cello 3/4 | 2022-09-02 | 24 | 65.96 | Y | Y | 1025 | 0.00 |

… (382 more rows and more columns in the original file)

## replydesk\_admin\_guide.pdf

[Open the file](inputs/replydesk_admin_guide.pdf) · PDF, 64 KB

```
--- page 1 of 3 ---
ReplyDesk 3.2 Admin Guide  |  Automatic replies
Page 1
ReplyDesk
Admin Guide: automatic replies
Version 3.2. Covers the autoreply file you import under Settings, Mail, Automatic replies.
1. What happens to a message
ReplyDesk gives each incoming message a ticket number and tests it against your rules from top to bottom. The
first rule whose conditions are all met is used and the rest are skipped. That rule decides whether a reply goes
out, which queue gets the ticket, and whether it stays open. A message that meets no rule goes to the care
queue, open, with no reply.
A solved ticket leaves the queue and nobody is asked to look at it. It opens again if the customer answers. A
closed ticket does not open again; an answer starts a new ticket.
2. The file
One JSON file. File paths are relative to it.
{
  "version": "3",
  "settings": { "reply_to_source": "from", "notices": [] },
  "templates": {
    "parking": {
      "subject": "Parking at the Dallas store",
      "html_file": "templates/parking.html",
      "text_file": "templates/parking.txt"
    }
  },
  "rules": [
    {
      "id": "parking",
      "name": "Parking questions",
      "when": {
        "any":  [ { "field": "text", "has": ["parking", "where * park"] } ],
        "none": [ { "field": "text", "has": ["ticket*", "towed"] } ]
      },
      "then": { "send": "parking", "queue": "care", "status": "solved", "priority": "normal" }
    }
  ]
}
A condition is one field and one or more tests. Conditions are grouped with all, any and none, and groups can sit
inside groups. A when with more than one group needs every group to hold. Leave send out, or set it to null, to
send nothing. Queues: care, billing, repair, school, portal, none. Status: open, solved, closed. Priority: low,
normal, high, urgent.

--- page 2 of 3 ---
ReplyDesk 3.2 Admin Guide  |  Automatic replies
Page 2
3. Settings
Setting
Values
Default
What it does
reply_to_source
from, reply_to
from
Which address is answered. from uses the From address.
reply_to uses the Reply-To address when the message has
one and the From address when it does not.
include_original
true, false
true
Puts the customer's whole message under the reply.
envelope_sender
mailbox, empty
mailbox
mailbox sends with help@ as the return path, so bounces
arrive as new mail. empty sends with a null return path.
max_replies_per_sender_2
4h
whole number
0
The most automatic replies one address can be sent in 24
hours. 0 is no limit. Messages over the limit still go to their
queue, with the status the rule gives them.
headers
name and value
pairs
none
Added to every automatic reply. ReplyDesk adds none of its
own.
notices
list
none
Short dated lines for templates. Each has from, until (dates,
inclusive), en and es. Use {{notice.en}} or {{notice.es}} in a
template; it is blank outside the dates.
4. Fields
Field
What it holds
from, from_name, from_domain, reply_to, to,
subject
From the message headers.
body
Everything in the message, quoted text and signature included.
body_new
The body without quoted lines from earlier messages.
text
For ordinary mail, subject and body_new together. For the website form,
what the customer typed in the Message box.
form.topic, form.name, form.email,
form.account, form.message
The website form's boxes. Blank for ordinary mail. Form mail carries the
header X-Harwood-Form.
header:Name
Any header, for example header:List-Id. Blank when absent.
account.match
How the account was found: from, reply_to, account_number or none. See
section 6.
account.(column)
Any column of the account file, for example account.type or
account.contract_opened.
attachments
The number of attached files.

--- page 3 of 3 ---
ReplyDesk 3.2 Admin Guide  |  Automatic replies
Page 3
5. Tests
Test
True when
has
The field contains any one of the words or phrases listed.
has_all
The field contains every one of them.
is, starts, ends
The whole field, its start or its end equals any one of them.
exists
true: the field is not blank. false: it is.
before, after
For dates written 2026-01-31. Neither is true when the field is blank.
pattern: card_number
The field contains a valid 13 to 19 digit payment card number, with or without spaces.
Upper and lower case, accents and apostrophes make no difference: contrasena finds contraseña and cant
finds can't. Words are matched whole. A star at the end of a word takes any ending: return* finds return,
returned and returning. A star on its own stands for one word. In phrases the words must be next to each other.
6. Account matching
ReplyDesk looks for the customer's account in this order: the From address, the Reply-To address, then an
account number (HB- and six digits) anywhere in the message. The first one found is used for all account fields.
When nothing is found every account field is blank and account.match is none.
7. Templates
Each template has a subject and an HTML file, a text file, or both. When both are given the reply goes out as
multipart/alternative. Short templates can hold the content in the file itself, as "html" and "text". ReplyDesk does
not add a layout, a footer or a signature.
Merge fields go in double braces. Put a fallback after a bar: {{customer.first_name|there}}. With no fallback a
blank field prints nothing.
Merge field
Prints
customer.first_name
The first name on the account when one was matched. Otherwise the first word of
the sender's name.
customer.email
The address the customer gave or wrote from.
ticket.id, ticket.subject
The ticket number and the customer's subject line.
account.(column)
Any column of the account file.
notice.en, notice.es
The notices in date.
8. Trying it out
replay.py runs a file against an exported mailbox without sending anything. It uses the same rule engine as the
live service. Run python3 replay.py --help for the options. The whole mailbox is treated as one batch sent at
one moment, which is also how "Apply to existing tickets" works in the admin screen.
9. Limits
60 rules. 40 templates. 100 KB of HTML in a template. Images must be on a public https address; attachments
cannot be sent.
```
