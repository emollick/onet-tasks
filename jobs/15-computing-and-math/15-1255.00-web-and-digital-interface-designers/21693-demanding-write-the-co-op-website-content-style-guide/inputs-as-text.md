# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fieldstone\_7.4\_TBPC\_Config\_Reference.pdf

[Open the file](inputs/Fieldstone_7.4_TBPC_Config_Reference.pdf) · PDF, 45 KB

```
--- page 1 of 4 ---
Fieldstone 7.4 | Tierra Blanca configuration reference | config export 2026-05-04
Page 1
Web Systems, L. Nakamura
Fieldstone 7.4: how ours is set up
What the fields do, how long they can be and what the system does to what you type. This describes our
configuration, not the vendor’s defaults. Lucas Nakamura, Web Systems, Friona.
1. What can and cannot be changed
• Contributors (27 accounts) create and edit pages, alerts and documents in the sections assigned to them.
They pick from fixed styles. They cannot change colors, sizes or templates.
• Administrators (L. Nakamura, D. Bell) can also change the site settings in section 10. A site setting takes
effect on every page the same day.
• Templates and styles, including every color in sections 4 to 6, are changed only by the vendor. Our next
release slot is February 2027.
2. Page fields
Field
Accepts
What happens to it
Title
90 characters
Printed as the page’s main heading (H1). Also the first part of the browser title, which
is what search engines receive. Also the title on cards, the small boxes that list pages
on section fronts and in site search. Cards cut the title after 42 characters and add an
ellipsis. There is no separate search-title field.
Summary
155 characters
Sent to search engines as the page description. Also printed on cards, where it is cut
after 90 characters.
Menu label
20 characters
Used in the menu and breadcrumb. Optional. If empty, the title is used and wraps.
Search words
15 words or
phrases
Used only by the search box on our own site. Not printed on the page and not in the
page source.
Page language
English / Español
Tells browsers and screen readers what language the page is in. New pages start as
English.
Web address
75 characters
Built from the title when the page is first published: lower case, spaces become
hyphens, and anything that is not a–z or 0–9 is dropped, not replaced. It does not
change when the title changes. It can be typed by hand before first publication, not
after.
Paired page
One page
Links a page to its translation and shows the English/Español switch on both. Nothing
is copied or compared between the two pages.
Owner
One account
Receives the review reminder.
Review date
Date
E-mails the owner on that date. Optional. Nothing happens if the date passes.
Site title suffix
After the page title, the browser title gets the site suffix. The suffix is a site setting (section 10). As of this export it
is the full legal name, as follows, including the space at each side of the bar:
Harvest Hours | Tierra Blanca Producers Cooperative
3. The body editor
• Headings 2, 3 and 4 are in the Style menu. Heading 1 is not, since the title takes it.

--- page 2 of 4 ---
Fieldstone 7.4 | Tierra Blanca configuration reference | config export 2026-05-04
Page 2
Web Systems, L. Nakamura
• Body text is 16 px Lato Regular in Topsoil on white. Contributors have no font, size or color menu.
• Links are Sorghum everywhere on the site, whatever they sit on. No callout, table or other style changes the
link color. Whether links are underlined is a site setting.
• Pasting from Word keeps headings, bold, lists, links and punctuation. Everything else is stripped.
• SmartType runs when you save and applies to every text field in the system. Straight quotes and
apostrophes become curly, two hyphens become an em dash, a hyphen with a space on each side becomes
an en dash, and three periods become a single ellipsis character.
• A run of text can be marked as Spanish or English with Style > Language when it differs from the page.
• Accordions are closed when the page loads. The visitor has to open each one. Text in a closed accordion
does not print.
4. Callouts
Five styles. Heading 18 px Bold, body 16 px Regular. A callout takes a heading, up to 300 characters of body
text, links, and one button. Samples are drawn at screen proportion.
Style
Sample
Colors
Caliche
Callout heading
Body text in this callout, and
a link inside it
Caliche background, Playa heading,
Topsoil body
Wheat
Callout heading
Body text in this callout, and
a link inside it
Wheat background, white heading,
Topsoil body
Caprock
Callout heading
Body text in this callout, and
a link inside it
Caprock Red background, white
heading, white body
Topsoil
Callout heading
Body text in this callout, and
a link inside it
Topsoil background, Wheat heading,
white body
Fence Line
Callout heading
Body text in this callout, and
a link inside it
White background, Wheat border,
Topsoil heading, Topsoil body

--- page 3 of 4 ---
Fieldstone 7.4 | Tierra Blanca configuration reference | config export 2026-05-04
Page 3
Web Systems, L. Nakamura
5. Buttons
Three styles. Label 16 px Bold, up to 25 characters. The label shows exactly as typed. A button keeps its own
colors when it sits inside a callout.
Style
Sample
Colors
Main
Button label
Sorghum, white label
Second
Button label
Playa, white label
Season
Button label
Wheat, white label
6. Tables
• Two styles. Plain: header row white on Topsoil. Water: header row white on Playa. Header text is 16 px Bold.
Body rows are Topsoil on white in both.
• A table has a caption field, a header-row switch (off on a new table) and a first-column-as-header switch.
Cells cannot be merged.
• On phones, up to four columns fit the screen. With five or more the table scrolls sideways and shows no scroll
bar until it is touched.
7. Images and documents
• An image needs a text description (up to 125 characters) or a tick in the Decorative box. It will not save
without one or the other. The file name is offered as the starting text.
• Images are resized automatically. Text inside an image is not read by site search and does not reflow.
• Documents (PDF, Word, Excel) open in the same tab. The link shows only the words you type, with no file
type or size added.
8. Alerts
An alert is one field that goes to two places at the same moment: the strip across the top of every page, and a
text message to everyone who signed up. English and Spanish subscribers are separate lists (as of April 30:
3,912 English, 1,146 Spanish), so a Spanish alert is written and sent as its own alert.
Item
Setting
Field length
160 characters. The counter counts only what is typed in the field.
Added by the system to the text
message
TBPC:  at the front (6 characters with its space) and  tbpc.coop/alerts at the
end (17 characters with its space)
Segments
1. If the finished message runs longer than one segment, the rest is not sent.
Character encoding
Automatic, set by the gateway per message
Accent and symbol substitution
Not available on our gateway plan

--- page 4 of 4 ---
Fieldstone 7.4 | Tierra Blanca configuration reference | config export 2026-05-04
Page 4
Web Systems, L. Nakamura
Item
Setting
Scheduling
Date and time, entered and shown in Central Time
Edit after sending
The strip can be edited. The text message cannot.
9. Publishing
• Contributors publish directly. There is no approval step in the system. Sections marked Legal in the page list
send a courtesy copy to the General Counsel’s inbox when published.
• Unpublishing leaves a “page not found” unless a redirect is added by an administrator.
• Every page keeps its last ten versions.
10. Site settings (administrators only)
Setting
Choices
Now
Title suffix
Full legal name / Short name ( | Tierra Blanca) / None
Full legal name
Underline links
On / Off
Off, per brand book, since launch
in Nov. 2021
SmartType
On / Off, whole site
On
Alert strip position
Top / Bottom
Top
Cards per section front
6 / 9 / 12
9
Phone number linking
On / Off
On. Numbers typed as
806-555-0100 become links
wherever they appear on a page.
```

## OGC\_26-0117\_Website\_Content\_Memo.docx

[Open the file](inputs/OGC_26-0117_Website_Content_Memo.docx) · Word document, 38 KB

**TIERRA BLANCA PRODUCERS COOPERATIVE  
Office of General Counsel**

MEMORANDUM

**To:** Debra Bell, Director of Communications

**From:** Douglas Sanchez, General Counsel

**Date:** March 18, 2026

**Re:** What the public website may and may not say (OGC file 26-0117)

You asked for one document your page owners could work from instead of a string of e-mails from me. This replaces my e-mails of June 2023, October 2024 and January 2025. It covers the public site, the alerts and anything posted to the site as a document. Where this memo and the brand book disagree, follow this memo.

##### 1. Accessibility

In August 2024 we settled a demand letter from a blind job applicant who could not use our careers pages. Under section 4 of that settlement the public site, including text and documents we add to it, must conform to the Web Content Accessibility Guidelines 2.1, Level AA. The term runs to August 2029. There is no carve-out for brand colors, for older pages we revise, or for pages maintained by a division. The settlement does not tell us how to conform and neither will I. That is for your office and Lucas.

##### 2. Words about members’ money

We are a cooperative. Members have an ownership interest and receive an allocation based on the business they do with us. They have not bought a security. To keep that line clean:

- The only term for the annual allocation is “patronage refund.” “Patronage” alone is acceptable after the first use.

- Do not use dividend, profit, profit sharing, earnings, return, investment, investor or shareholder to describe membership, equity or patronage.

- The part not paid in cash is “allocated equity.” Do not call it savings, stock or a balance, and do not say or suggest when it will be paid out. Redemption is at the Board’s discretion.

- Any page that states a patronage amount or percentage carries Statement A.

This section applies to anything a visitor can read or hear on our site: titles, summaries, menu labels, image descriptions, web addresses and file names, as well as the text itself.

##### 3. Grain bids

What we post is a bid. It is not a quote, an offer or a price. Call it a “cash bid” or a “bid.” The word “price” is reserved for what is written in a contract. Futures prices are prices, and can be called that. Any page showing a bid carries Statement B, above the first figure. The scope is the same as in section 2.

##### 4. Crop protection products

Several herbicides and insecticides we sell are restricted use pesticides. Federal rules require advertising for such a product to state the restricted classification, and a product page is advertising. Any page about a restricted use product carries Statement C directly under the product name, ahead of any selling copy.

For every pesticide, restricted or not: no “safe,” “harmless,” “non-toxic,” “environmentally friendly” or similar; no “EPA approved”; and no claim of performance or use that is not on the product label. Do not paraphrase label directions. Say “Read and follow the label” and link to the label.

##### 5. Propane

Any page offering propane service carries Statement D. Instructions for a suspected leak are to be given in plain words, without humor, and ahead of any sales content on a page that has both.

##### 6. Job postings

Every posting carries Statement E in the language of the posting. Applicants and the Department of Labor both read wages, start of benefits and schedule on a posting as terms of employment. The English and Spanish versions of a posting must state the same terms at all times.

##### 7. Required statements

These are used word for word, with capitals and punctuation as shown. They are set as ordinary page text, no smaller than the text around them, where a visitor sees them without clicking, tapping or opening anything. They are not images.

**Statement A (patronage)**

> Patronage is allocated by the Board of Directors each year and is not guaranteed.

**Statement B (bids)**

> Posted bids are for information only and can change without notice. A price is not set until you have a signed or recorded contract with Tierra Blanca.

**Statement C (restricted use)**

> RESTRICTED USE PESTICIDE. For retail sale to and use by certified applicators only.

**Statement D (propane)**

> LP-Gas License No. 08814, Railroad Commission of Texas.

**Statement E, English**

> Tierra Blanca Producers Cooperative is an equal opportunity employer, including veterans and individuals with disabilities.

**Statement E, Spanish**

> Tierra Blanca Producers Cooperative es un empleador que ofrece igualdad de oportunidades, incluso a veteranos y personas con discapacidades.

##### 8. Translation

Pages about safety, wages, benefits, credit or contracts are not to be published in Spanish from machine translation. A person competent in both languages reads them first. At present that is Doris Rose.

##### 9. Testimonials and photographs

No testimonial that states a yield, a saving or a dollar result. Photo releases stay on file in your office.

I do not need to see every page. I do need to see new pages on patronage, credit, contracts and restricted use products before they go up, and I will turn those around in three working days.

D.S.

## Pages\_for\_worked\_examples\_2026-05-07.docx

[Open the file](inputs/Pages_for_worked_examples_2026-05-07.docx) · Word document, 40 KB

#### Pages picked for the worked examples

Copied from the live site Thursday, May 7, 2026, by L. Nakamura. Text is exactly as published. Square brackets are my notes on what the page uses.

##### 1. Propane

| Address       | /energy/lp-gas-residential-and-agricultural-bulk-delivery                         |
|---------------|-----------------------------------------------------------------------------------|
| Title         | LP Gas Residential And Agricultural Bulk Delivery Solutions For The Whole Family! |
| Summary       | (empty)                                                                           |
| Owner         | Energy Marketing                                                                  |
| Page language | English                                                                           |

Howdy, neighbor! When the blue norther blows in and the wind comes under the door, ain’t nobody got time for an empty tank. Tierra Blanca Producers Cooperative Energy Division is your premier one-stop solutions provider for all your LP gas needs, whether you’re heating a home, a hog barn or a grain dryer!

###### WILL CALL OR KEEP FULL—YOU PICK!!

With Will Call, you keep an eye on the gauge and give us a holler when it’s down around 30%. We’ll get a bobtail out to you within 5 working days. With Keep Full, our routing system monitors degree days and utilization and we just show up. There’s no extra charge for Keep Full. Tanks get filled to 80%, ’cause gas needs elbow room too!

Tank sizes: 120, 250, 500 and 1,000 gallon. Lease or buy. For tank lease info click here. For a credit application click here.

###### LOCK IT IN BEFORE IT GETS COLD!

Our Winter Contract lets you lock your price now for deliveries October 1 thru March 31. Sign up by August 31. 10% down.

*\[Season button: SIGN UP NOW\]*

###### WHAT’S THAT SMELL?

If you catch a whiff of rotten eggs and it ain’t your brother-in-law’s cooking, you might have a leak! Don’t flip any switches or light anything up. Get everybody outside, leave the door open behind you, and call 806-555-0119 from somewhere else. That line’s answered 24 hours a day by a real live human being. If you can’t get hold of us call 911.

*\[The smell paragraph is in an accordion, closed. Below it, a Caliche callout:\]*

Office hours Mon - Fri 7:30 - 5:30 CST. Call 806-555-0112 or click here to email. LP-Gas License No. 08814, Railroad Commission of Texas.

##### 2. Patronage

| Address       | /members/your-2025-dividend-is-on-the-way                                                   |
|---------------|---------------------------------------------------------------------------------------------|
| Title         | Your 2025 Dividend Is On The Way!                                                           |
| Summary       | Big news for Member-Owners! Your Co-op had a great year and you get a piece of the profits! |
| Owner         | Member Services                                                                             |
| Page language | English                                                                                     |

It pays to belong! On April 21, 2026, the Board of Directors voted to return \$14,200,000 in profits to our Member-Owners based on the business you did with us in 2025. Forty percent (40%), or \$5,680,000, will be paid out by check. The remaining sixty percent (60%), or \$8,520,000, goes into your savings with the Co-op as allocated equity, where it keeps working for you until it’s paid out down the road.

Dividend checks will be mailed Monday, June 15. If your address has changed, get it to us by 5/29. Your 1099-PATR for the cash and the equity portion will be mailed no later than 1/31/27. Talk to your tax person about what it means for you.

Not sure what your share is? Member Services can look it up. Bring or have handy your 6-digit member number. Call 806-555-0104, Monday–Friday, 8:00–5:00, or stop by the Friona office at 1010 Cleveland Ave.

*\[Wheat callout, heading only: THANKS FOR YOUR INVESTMENT!\]*

##### 3. Restricted use herbicide

| Address       | /agronomy/crop-protection/drawdown-3sl |
|---------------|----------------------------------------|
| Title         | Drawdown 3SL Burndown Herbicide        |
| Summary       | (empty)                                |
| Owner         | Agronomy                               |
| Page language | English                                |

Drawdown 3SL is the fast, safe way to clean up a field ahead of planting. Active ingredient: paraquat dichloride. Weeds start to brown in hours, not days, and it won’t carry over to hurt your milo.

EPA approved. Available in 2.5-gallon jugs, 30-gallon drums and 265-gallon totes at Friona, Dimmitt, Hereford, Dalhart and Clovis.

*\[Accordion, closed: “The fine print”\]*

Restricted Use Pesticide. You need a current certified applicator license. Anyone who mixes, loads or applies paraquat also has to have finished the EPA-approved paraquat training within the last 3 years. Bring your license and training certificate with you when you pick up. See label for rates and re-entry.

*\[Second button: LABEL PDF. Main button: LEARN MORE, which goes to the agronomy phone list. Agronomy desk: 806-555-0131.\]*

##### 4. Pen rider job, English and Spanish

| Address       | /careers/pen-rider-running-water-feedyard                   |
|---------------|-------------------------------------------------------------|
| Title         | Team Member Opportunity: Pen Rider — Running Water Feedyard |
| Summary       | (empty)                                                     |
| Owner         | Human Resources                                             |
| Page language | English                                                     |
| Paired page   | /carreras/pen-rider-vaquero                                 |

Running Water Feedyard, 9 miles north of Bovina, is seeking a highly motivated Pen Rider to join our Team! The successful candidate will be responsible for the daily observation of cattle health, the identification and removal of sick animals from home pens and the movement of cattle.

Compensation: \$19.50/hr, overtime after 40. 6am-4pm, five days a week, weekends rotate. Health, dental and 401(k) eligibility commences after 60 days. Company provides horses. Must supply own tack. Must be 18+ and able to ride 8 hours in all weather.

Apply online or in person at the feedyard office. Questions: 806-555-0158.

*\[Main button: APPLY NOW\]*

Tierra Blanca Producers Cooperative is an equal opportunity employer, including veterans and individuals with disabilities.

**Spanish page**

| Address       | /carreras/pen-rider-vaquero             |
|---------------|-----------------------------------------|
| Title         | Carreras: Vaquero De Corral (Pen Rider) |
| Summary       | (empty)                                 |
| Owner         | Human Resources                         |
| Page language | English                                 |

¡Únete a nuestro equipo! Running Water Feedyard, 9 millas al norte de Bovina, está buscando un Vaquero de Corral altamente motivado. Vas a revisar el ganado todos los días, sacar los animales enfermos de los corrales y mover ganado.

Pago: \$18.00 por hora, tiempo extra después de 40 horas. De 6am a 4pm, cinco días por semana, los fines de semana se rotan. Seguro médico, dental y 401(k) después de 90 días. La compañía pone los caballos. Trae tu propia montura. Debes tener 18 años o más y poder montar 8 horas en cualquier clima.

Aplica en línea o en persona en la oficina del corral. Preguntas: 806-555-0158.

*\[Main button: APPLY NOW\]*

##### 5. Cash bids

| Address       | /grain/commodity-origination-todays-grain-prices |
|---------------|--------------------------------------------------|
| Title         | Commodity Origination: Today’s Grain Prices      |
| Summary       | (empty)                                          |
| Owner         | Grain                                            |
| Page language | English                                          |

Prices as of 2:15 CST, Thursday, May 7, 2026. Prices good until futures open back up at 7:00 tonight.

| Location | Commodity | Delivery | Futures Mo. | Futures Price | Basis | Cash Price |
|----------|-----------|----------|-------------|---------------|-------|------------|
| Friona   | Corn      | Spot     | ZCN26       | 4.58          | +.42  | 5.00       |
| Friona   | Sorghum   | Spot     | ZCN26       | 4.58          | -.15  | 4.43       |
| Friona   | Wheat     | Harvest  | KEN26       | 5.71          | -.48  | 5.23       |
| Farwell  | Corn      | Spot     | ZCN26       | 4.58          | +.45  | 5.03       |
| Farwell  | Sorghum   | Spot     | ZCN26       | 4.58          | -.12  | 4.46       |
| Farwell  | Wheat     | Harvest  | KEN26       | 5.71          | -.50  | 5.21       |
| Texico   | Corn      | Spot     | ZCN26       | 4.58          | +.40  | 4.98       |
| Texico   | Sorghum   | Spot     | ZCN26       | 4.58          | -.20  | 4.38       |
| Texico   | Wheat     | Harvest  | KEN26       | 5.71          | -.55  | 5.16       |

*\[Water table style, header-row switch off. Delivery terms as the grain desk uses them: spot = delivery by May 31; harvest = delivery June 1 to July 15. All per bushel. Accordion below, closed: “Disclaimer”\]*

Posted bids are for information only and can change without notice. A price is not set until you have a signed or recorded contract with Tierra Blanca.

Ready to sell? Call the grain desk at 806-555-0120 or click here for the PDF version.

##### 6. Alert

There is no “before” for this one. Use the Texico outage Bobby wrote about on May 11 and write the alert we should send, in English and in Spanish.

## RE\_What\_do\_you\_want\_in\_the\_web\_guide.eml

[Open the file](inputs/RE_What_do_you_want_in_the_web_guide.eml) · email, 5 KB

```
From: Debra Bell <dbell@tbpc.coop>
To: George Hart <ghart@tbpc.coop>, Brittany Crabtree <bcrabtree@tbpc.coop>, Alejandra Turner <aturner@tbpc.coop>, Carol Powell <cpowell@tbpc.coop>, Doris Rose <drose@tbpc.coop>
Cc: Lucas Nakamura <lnakamura@tbpc.coop>, Douglas Sanchez <dsanchez@tbpc.coop>
Date: Mon, 11 May 2026 08:06:00 -0500
Subject: RE: What do you want in the web guide?

Thanks all. I'm handing the whole pile to web design and we'll look at it together on the 26th. I'm not refereeing this by e-mail.

Debra

-----Original Message-----
From: Lucas Nakamura
Sent: Friday, May 8, 2026 3:31 PM
To: Debra Bell; George Hart; Brittany Crabtree; Alejandra Turner; Carol Powell; Doris Rose
Cc: Douglas Sanchez
Subject: RE: What do you want in the web guide?

Config reference and the audit workbook are in the folder. Before anybody asks for new colors or a new callout: the vendor's next slot is February. Site settings I can flip any day if Debra says so.

Lucas

-----Original Message-----
From: Doris Rose
Sent: Friday, May 8, 2026 1:12 PM
To: Debra Bell; George Hart; Brittany Crabtree; Alejandra Turner; Carol Powell
Cc: Lucas Nakamura; Douglas Sanchez
Subject: RE: What do you want in the web guide?

Two things from the Spanish side.

1. Pick tú or usted. Right now the jobs pages say one and the safety pages say the other. The men at the yards run from 19 to 65 and I talk to all of them as usted, but nobody ever wrote it down.

2. The Spanish texts keep arriving chopped off. The end is missing and so is the link. I have counted and they fit in the box. In March the one about the Hereford scale stopped in the middle of a word. The English one that went with it was longer and it came through fine.

I can proof whatever you send me. I can't write it all.

Doris Rose
Bilingual Recruiter, Human Resources

-----Original Message-----
From: Carol Powell
Sent: Friday, May 8, 2026 9:40 AM
To: Debra Bell; George Hart; Brittany Crabtree; Alejandra Turner
Cc: Lucas Nakamura; Doris Rose; Douglas Sanchez
Subject: RE: What do you want in the web guide?

Brittany, I like the jokes on the caps. I don't like them on a gas leak. We had a family in Summerfield last winter who read that page standing in the kitchen. I want the leak instructions and the 0119 number at the top of the propane page in one of the big red boxes, and I want the same treatment for anhydrous and bin entry.

Carol Powell
Safety Manager

-----Original Message-----
From: Alejandra Turner
Sent: Thursday, May 7, 2026 5:22 PM
To: Debra Bell; George Hart; Brittany Crabtree
Cc: Lucas Nakamura; Carol Powell; Doris Rose; Douglas Sanchez
Subject: RE: What do you want in the web guide?

HR would like the guide to lock in "Careers" and "Team Member Opportunity." It's on brand and it's what the benefits vendor uses. The dashboard has "careers" as the number one search on the site so people clearly know the word. In Spanish the matching word is Carreras.

We have 31 openings and the feedyards are the hard ones to fill.

Alejandra Turner
Director of Human Resources

-----Original Message-----
From: Brittany Crabtree
Sent: Thursday, May 7, 2026 3:05 PM
To: Debra Bell; George Hart
Cc: Lucas Nakamura; Alejandra Turner; Carol Powell; Doris Rose; Douglas Sanchez
Subject: RE: What do you want in the web guide?

Please don't let this turn us into the electric company. Our Facebook posts that open with a joke get about twice the clicks of the ones that don't (1,940 vs 985 average, October through March). That voice is the brand and people quote it back to us at the parts counter.

Also keep the gold SIGN UP NOW buttons, they're the only thing on the page that pops. And it's LP gas. Propane is what you buy at the grocery store.

Brittany Crabtree
Energy Marketing

-----Original Message-----
From: George Hart
Sent: Thursday, May 7, 2026 1:48 PM
To: Debra Bell
Cc: Lucas Nakamura; Brittany Crabtree; Alejandra Turner; Carol Powell; Doris Rose; Douglas Sanchez
Subject: RE: What do you want in the web guide?

Sorghum, not milo. Sorghum is what's in the U.S. grade standards, it's what's on the contract, it's what's in the brand book, and look at the search dashboard: sorghum is second and milo is way down at ten. Commodity Origination is fourth, so leave that page name alone.

Guys need the bids to look the way the grain desk sends them. Futures month, futures, basis, cash. Don't dumb it down.

I'll say this too. The 2017 manual was 64 pages and I never met a soul who read it.

George Hart
Vice President, Grain and Agronomy

-----Original Message-----
From: Debra Bell
Sent: Thursday, May 7, 2026 11:15 AM
To: George Hart; Brittany Crabtree; Alejandra Turner; Carol Powell; Doris Rose
Cc: Lucas Nakamura; Douglas Sanchez
Subject: What do you want in the web guide?

We're finally writing one set of rules for what goes on the website. If there's something you can't live without, tell me by Friday.

Debra Bell
Director of Communications
```

## TBPC\_Brand\_Book\_v2.0\_2021.pdf

[Open the file](inputs/TBPC_Brand_Book_v2.0_2021.pdf) · PDF, 144 KB

```
--- page 1 of 7 ---
Rooted here.
Brand Book for Tierra Blanca Producers Cooperative
Version 2.0  |  September 2021
Prepared by Mesa & Main Creative, Amarillo, Texas   Job 21-0388

--- page 2 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
2
Who we are
Tierra Blanca Producers Cooperative was chartered in Friona in 1938 by forty-one wheat growers
who were tired of hauling to somebody else’s elevator. Today we are owned by more than 5,200
producers and do business in grain, feed, agronomy, energy and cattle feeding on both sides of the
Texas–New Mexico line and up into the Oklahoma Panhandle.
We are not a corporation that happens to sell to farmers. We are farmers who happen to own a
company. Everything that carries our name should sound like it.
What we want people to feel
•
Known. We remember your dad’s truck.
•
Looked after. Somebody picks up the phone.
•
Proud. This is yours. You own it.
Using this book
This book covers print, signage, vehicles, apparel, broadcast and digital. Questions about anything not
covered here go to the Communications office in Friona. Mesa & Main retains the master artwork.

--- page 3 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
3
Our voice
We talk the way people talk over a tailgate: friendly, plain-spoken, quick with a joke. If it wouldn’t
sound right coming from the fellow at the scale house, rewrite it.
We are
We are not
Sounds like
Neighborly
Slick
“Y’all come see us.”
Funny
Corny for its own sake
“If your tank’s empty, so is your coffee pot.”
Proud
Boastful
“Eighty-some years and still here.”
Straight
Blunt
“Wet corn costs you money. Here’s how much.”
Say it with a smile
•
Use contractions. Use y’all. Use an exclamation point when you mean it!
•
Open with warmth before you get to business.
•
Humor belongs in everything we put our name on. Find the light touch, whatever the subject.
The people we talk about
•
Member-Owner, capitalized and hyphenated, for anybody who holds a membership.
•
Team Member, never employee or worker.
•
Producer for farmers and ranchers who do business with us, members or not.

--- page 4 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
4
Our name
The full legal name, Tierra Blanca Producers Cooperative, appears on first use in every piece. After
that, Tierra Blanca or the Co-op. Capital C, with the hyphen. “Coop” is where chickens live.
TBPC is for internal use, vehicle numbers and places where there is no room for anything else.
The logo
•
Clear space on all sides equals the height of the elevator in the seal.
•
Smallest size: 1.25 inches wide in print, 160 pixels wide on screen.
•
White or Caliche backgrounds only for the two-color horizontal version.
•
Never stretch it, outline it, put it on a photograph or rebuild it in another typeface.
Divisions
Division names are set after the name with no separate logo: Tierra Blanca Grain, Tierra Blanca Feed,
Tierra Blanca Agronomy, Tierra Blanca Energy, Tierra Blanca Cattle Feeding.

--- page 5 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
5
Color
Six colors, all of them from within a mile of the home elevator. Values are fixed under the trademark
and signage agreement and stay fixed until it renews in September 2028. Do not lighten, darken, tint
or substitute.
Name
Hex
RGB
Pantone
Use
Caprock Red
#8F2F24
143 47 36
7622 C
Seal, covers, vehicles
Sorghum
#AF5A2A
175 90 42
7584 C
Links, main buttons, rules
Wheat
#D9A441
217 164 65
7563 C
Highlights, banners, seasonal
pieces
Playa
#3D7F9B
61 127 155
7697 C
Secondary buttons, charts,
water and weather
Topsoil
#3A2E28
58 46 40
Black 4 C
Body text
Caliche
#F3EDE0
243 237 224
9224 C
Backgrounds
Color in text and links
•
Body text is always Topsoil.
•
Headlines are Caprock Red, Topsoil or Playa.
•
Links are Sorghum. Never underline them. The color does the job, and underlines clutter a page.
•
White lettering looks best on our colors. Use it on Wheat, Playa, Sorghum and Caprock Red.

--- page 6 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
6
Type
One family, Lato, in four weights. When Lato is not available, use Calibri or Arial.
Use
Weight
Print size
Case
Headlines
Black
24 pt and up
Title Case
Subheads
Bold
13 to 18 pt
Title Case
Body
Regular
10 to 11 pt
Sentence
Calls to action
Bold
As needed
ALL CAPS
Captions, legal
Regular or Italic
8 to 9 pt
Sentence
Punctuation and figures
•
Curly quotation marks and apostrophes, always. Straight ones are for inches and feet.
•
An em dash with no space on either side for a break in thought. An en dash for ranges: 7:30–5:30.
•
Use the ¢ sign for amounts under a dollar.
•
No serial comma: wheat, corn and sorghum.
•
Times as 7:30 a.m., with periods. Phone numbers with hyphens: 806-555-0100.
•
Write out one through nine. Figures for 10 and up, and for all weights, rates, acres and money.
Crop names
Say sorghum. It is the national checkoff’s name for the crop and it is the name of our color. Wheat and
corn are lower case. Hybrid and variety names follow the seed company’s capitals.

--- page 7 of 7 ---
Tierra Blanca Producers Cooperative Brand Book 2.0
7
Photography
Real Team Members, real Member-Owners, real ground. No stock models in clean hats. Shoot in the
first or last two hours of light.
•
Anyone on a grain, feed or agronomy site wears the protective gear the job calls for. A picture with
the wrong gear is not used, however good it is.
•
Get a signed release for every recognizable face. Releases are filed in Communications by year.
•
Never photograph license plates, scale tickets, brands on cattle that belong to a customer, or the
inside of the control room.
Vehicles, buildings and caps
Art for tank trucks, tenders, elevator legs and caps comes ready to use from Mesa & Main. Order at
least three weeks ahead. The seal goes on the driver’s door at 14 inches. Elevator legs carry the name
reading bottom to top on the side facing the highway.
Web and social
•
Use the full legal name in the browser title of every page.
•
Page titles follow the headline style.
•
Buttons carry ALL CAPS wording: SHOP NOW, CALL US, LEARN MORE.
•
Posts may open with a joke. Keep it clean enough for the Friona Methodist bulletin.
Approvals
Exceptions to this book are granted in writing by the Director of Communications.
```

## TBPC\_logo\_horizontal.png

[Open the file](inputs/TBPC_logo_horizontal.png) · picture, 60 KB

Picture, 900 x 260 pixels (60 KB).

## Texico\_outage\_Cunningham\_2026-05-11.eml

[Open the file](inputs/Texico_outage_Cunningham_2026-05-11.eml) · email, 1 KB

```
From: Bobby Cunningham <bcunningham@tbpc.coop>
To: Debra Bell <dbell@tbpc.coop>
Date: Mon, 11 May 2026 16:47:00 -0600
Subject: Texico down on the 28th

Debra,

Need to get word out. We have to take the leg down at Texico on Thursday the 28th to change the head drive. I will quit taking trucks at noon here and we should be dumping again Friday morning at 7.

Schilling over at Farwell is going to keep his pit open late Thursday for our folks, till 8 their time. He can take corn and wheat. No milo, he is out of room for it.

Last time we did one of these I had fellows sitting in the road with a full load because they read it wrong, so make it plain. About half my drivers get the Spanish one.

Can it go out the afternoon before?

Bobby
Texico elevator
575-555-0144
```

## Web\_content\_audit\_2026-04.xlsx

[Open the file](inputs/Web_content_audit_2026-04.xlsx) · Excel workbook, 50 KB

**Sheet: Read me**

| Web content audit, tbpc.coop |   |
|---|---|
| Pulled by L. Nakamura. Page list exported May 8, 2026. Traffic and search cover November 1, 2025 to April 30, 2026. |   |
| Sheet | What it is |
| Pages | Every published page and document. Views are April 2026. Mobile share is phones only, not tablets. Reading grade is Flesch-Kincaid, run by the analytics tool on English pages. PDFs are not scored. |
| Site search | Searches typed in the search box on our site, by month. Terms under 10 searches left out. Click rate is the share of searches where the person clicked any result. |
|   | Network: Staff = office networks and staff VPN, which includes the intranet home page (its search box sends people to the public site). Public = everything else. |
| Top 15 terms | The vendor’s standard monthly dashboard, rolled up to six months. All networks. |
| Devices | Sessions from outside the company. |
| Contributors | The 27 people with accounts. Sessions and minutes are from the Fieldstone log, January to April 2026. |

**Sheet: Pages**

| Address | Title | Section | Language | Page language setting | Format | Owner | Last updated | Views Apr 2026 | Mobile share | Words | Reading grade | Paired page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| /about/accessibility-statement | Accessibility Statement | about | en | English | Page | Communications | 2023-01-10 | 647 | 0.74 | 120 | 8.3 |   |
| /about/board-of-directors | Board Of Directors | about | en | English | Page | Communications | 2022-10-03 | 57 | 0.68 | 151 | 15.9 |   |
| /about/community-giving | Community Giving | about | en | English | Page | Communications | 2022-08-09 | 117 | 0.64 | 1184 | 14.9 |   |
| /about/contact-us | Contact Us | about | en | English | Page | Communications | 2023-02-16 | 258 | 0.79 | 356 | 12.3 | /es/contctenos |
| /about/leadership-team | Leadership Team | about | en | English | Page | Communications | 2025-04-05 | 158 | 0.62 | 1076 | 12.5 |   |
| /about/media-inquiries | Media Inquiries | about | en | English | Page | Communications | 2022-10-14 | 69 | 0.66 | 1022 | 9.5 |   |
| /about/our-story | Our Story | about | en | English | Page | Communications | 2023-02-24 | 533 | 0.77 | 1208 | 15.9 |   |
| /about/photo-gallery | Photo Gallery | about | en | English | Page | Communications | 2022-11-02 | 336 | 0.71 | 634 | 10.7 |   |
| /about/privacy-policy | Privacy Policy | about | en | English | Page | Communications | 2023-08-08 | 79 | 0.58 | 441 | 15.8 |   |
| /about/sustainability-statement | Sustainability Statement | about | en | English | Page | Communications | 2022-11-10 | 23 | 0.57 | 548 | 13.3 |   |
| /agronomy/agronomy-solutions-to-maximize-your-operations-potential | Agronomy Solutions To Maximize Your Operation’s Potential | agronomy | en | English | Page | Agronomy | 2025-06-02 | 48 | 0.69 | 585 | 12 |   |
| /agronomy/agronomy-team | Agronomy Team | agronomy | en | English | Page | Agronomy | 2022-09-13 | 59 | 0.66 | 1193 | 11.8 |   |
| /agronomy/anhydrous-ammonia-availability-nurse-tanks-and-safety | Anhydrous Ammonia: Availability, Nurse Tanks And Safety | agronomy | en | English | Page | Agronomy | 2022-08-24 | 490 | 0.74 | 557 | 13.2 |   |
| /agronomy/atrazine-products-and-setback-requirements | Atrazine Products And Setback Requirements | agronomy | en | English | Page | Agronomy | 2022-07-28 | 72 | 0.81 | 786 | 11.7 |   |
| /agronomy/certified-applicator-continuing-education | Certified Applicator Continuing Education | agronomy | en | English | Page | Agronomy | 2024-11-20 | 175 | 0.86 | 200 | 11.9 |   |
| /agronomy/corn-hybrids-for-the-high-plains | Corn Hybrids For The High Plains | agronomy | en | English | Page | Agronomy | 2023-02-06 | 801 | 0.85 | 1141 | 12.7 |   |
| /agronomy/cover-crop-mixes | Cover Crop Mixes | agronomy | en | English | Page | Agronomy | 2025-01-04 | 372 | 0.68 | 1163 | 13 |   |
| /agronomy/crop-nutrients-and-custom-blending | Crop Nutrients And Custom Blending | agronomy | en | English | Page | Agronomy | 2025-03-30 | 90 | 0.72 | 561 | 14.7 |   |
| /agronomy/crop-protection-products | Crop Protection Products | agronomy | en | English | Page | Agronomy | 2023-03-24 | 421 | 0.84 | 603 | 9.8 |   |
| /agronomy/crop-protection/drawdown-3sl | Drawdown 3SL Burndown Herbicide | agronomy | en | English | Page | Agronomy | 2026-02-19 | 388 | 0.76 | 146 | 10.4 |   |
| /agronomy/custom-application-services-and-scheduling-information | Custom Application Services And Scheduling Information | agronomy | en | English | Page | Agronomy | 2022-10-18 | 120 | 0.8 | 519 | 11.1 |   |
| /agronomy/fertilizer-prepay-program-2025-2026 | Fertilizer Prepay Program 2025-2026 | agronomy | en | English | Page | Agronomy | 2026-03-01 | 209 | 0.71 | 173 | 11.8 |   |
| /agronomy/irrigation-scheduling-support | Irrigation Scheduling Support | agronomy | en | English | Page | Agronomy | 2026-01-30 | 418 | 0.63 | 779 | 15.6 |   |
| /agronomy/pesticide-container-recycling-days | Pesticide Container Recycling Days | agronomy | en | English | Page | Agronomy | 2023-08-30 | 1046 | 0.82 | 1002 | 12.6 |   |
| /agronomy/precision-ag-services-grid-sampling-variable-rate-and-imagery | Precision Ag Services: Grid Sampling, Variable Rate And Imagery | agronomy | en | English | Page | Agronomy | 2026-03-22 | 231 | 0.71 | 214 | 11.3 |   |
| /agronomy/seed-wheat-varieties-for-fall-2025 | Seed Wheat Varieties For Fall 2025 | agronomy | en | English | Page | Agronomy | 2025-08-30 | 310 | 0.56 | 518 | 10.4 |   |
| /agronomy/soil-and-water-sampling | Soil And Water Sampling | agronomy | en | English | Page | Agronomy | 2022-09-10 | 622 | 0.74 | 1235 | 14.8 |   |
| /agronomy/sorghum-hybrids-and-sugarcane-aphid-tolerance | Sorghum Hybrids And Sugarcane Aphid Tolerance | agronomy | en | English | Page | Agronomy | 2024-02-27 | 25 | 0.74 | 914 | 9.1 |   |
| /agronomy/spray-drift-being-a-good-neighbor | Spray Drift: Being A Good Neighbor | agronomy | en | English | Page | Agronomy | 2025-04-05 | 96 | 0.73 | 443 | 12.4 |   |
| /careers/benefits-and-total-rewards | Benefits And Total Rewards | careers | en | English | Page | Human Resources | 2023-02-01 | 40 | 0.8 | 231 | 9.7 | /carreras/beneficios |
| /careers/hiring-process-and-pre-employment-screening | Hiring Process And Pre-Employment Screening | careers | en | English | Page | Human Resources | 2022-08-17 | 514 | 0.77 | 120 | 13.4 |   |
| /careers/how-to-apply-for-a-position | How To Apply For A Position | careers | en | English | Page | Human Resources | 2025-12-09 | 19 | 0.73 | 310 | 8.2 | /carreras/cmo-aplicar-para-un-puesto |
| /careers/internships | Internships | careers | en | English | Page | Human Resources | 2022-09-28 | 693 | 0.81 | 690 | 14.2 |   |
| /careers/join-our-team-careers-at-tierra-blanca-producers-cooperative | Join Our Team: Careers At Tierra Blanca Producers Cooperative | careers | en | English | Page | Human Resources | 2025-11-04 | 62 | 0.78 | 680 | 10.4 | /carreras/carreras-en-tierra-blanca |
| /careers/pen-rider-running-water-feedyard | Team Member Opportunity: Pen Rider — Running Water Feedyard | careers | en | English | Page | Human Resources | 2026-04-14 | 911 | 0.74 | 158 | 12.9 | /carreras/pen-rider-vaquero |
| /careers/team-member-opportunity-accounts-payable-specialist | Team Member Opportunity: Accounts Payable Specialist | careers | en | English | Page | Human Resources | 2025-12-06 | 311 | 0.82 | 973 | 8.6 |   |
| /careers/team-member-opportunity-agronomy-applicator-floater-operator | Team Member Opportunity: Agronomy Applicator / Floater Operator | careers | en | English | Page | Human Resources | 2026-02-20 | 75 | 0.75 | 394 | 10.4 |   |
| /careers/team-member-opportunity-agronomy-sales-trainee-program | Team Member Opportunity: Agronomy Sales Trainee Program | careers | en | English | Page | Human Resources | 2026-01-22 | 42 | 0.79 | 1015 | 8.6 |   |
| /careers/team-member-opportunity-cdl-driverpropane-bobtail | Team Member Opportunity: CDL Driver—Propane Bobtail | careers | en | English | Page | Human Resources | 2025-11-13 | 403 | 0.77 | 414 | 10.4 | /carreras/chofer-cdl-de-propano |
| /careers/team-member-opportunity-diesel-mechanic | Team Member Opportunity: Diesel Mechanic | careers | en | English | Page | Human Resources | 2025-11-13 | 114 | 0.81 | 738 | 15.7 | /carreras/mecnico-disel |
| /careers/team-member-opportunity-elevator-operator-seasonal | Team Member Opportunity: Elevator Operator (Seasonal) | careers | en | English | Page | Human Resources | 2026-02-28 | 272 | 0.79 | 1074 | 11.3 | /carreras/operador-de-elevador-de-temporada |
| /careers/team-member-opportunity-feed-mill-maintenance-technician | Team Member Opportunity: Feed Mill Maintenance Technician | careers | en | English | Page | Human Resources | 2026-03-01 | 751 | 0.77 | 1169 | 16.4 |   |
| /careers/team-member-opportunity-feed-truck-driver-frio-draw-feedyard | Team Member Opportunity: Feed Truck Driver: Frio Draw Feedyard | careers | en | English | Page | Human Resources | 2025-10-15 | 540 | 0.74 | 854 | 12.4 | /carreras/chofer-de-camin-de-alimento |
| /careers/team-member-opportunity-safety-coordinator | Team Member Opportunity: Safety Coordinator | careers | en | English | Page | Human Resources | 2026-03-26 | 555 | 0.74 | 861 | 8.2 |   |
| /careers/team-member-opportunity-scale-house-clerk-seasonal | Team Member Opportunity: Scale House Clerk (Seasonal) | careers | en | English | Page | Human Resources | 2026-01-16 | 37 | 0.77 | 836 | 11 |   |
| /careers/veterans-at-tierra-blanca | Veterans At Tierra Blanca | careers | en | English | Page | Human Resources | 2024-11-08 | 39 | 0.79 | 1066 | 9.2 |   |
| /carreras/beneficios | Beneficios | careers | es | Español | Page | Human Resources | 2023-02-03 | 248 | 0.92 | 553 |   | /careers/benefits-and-total-rewards |
| /carreras/carreras-en-tierra-blanca | Carreras En Tierra Blanca | careers | es | Español | Page | Human Resources | 2025-05-20 | 32 | 0.95 | 498 |   | /careers/join-our-team-careers-at-tierra-blanca-producers-cooperative |
| /carreras/chofer-cdl-de-propano | Chofer CDL De Propano | careers | es | English | Page | Human Resources | 2025-11-15 | 157 | 0.96 | 1175 |   | /careers/team-member-opportunity-cdl-driverpropane-bobtail |
| /carreras/chofer-de-camin-de-alimento | Chofer De Camión De Alimento | careers | es | English | Page | Human Resources | 2024-12-26 | 29 | 0.92 | 263 |   | /careers/team-member-opportunity-feed-truck-driver-frio-draw-feedyard |
| /carreras/cmo-aplicar-para-un-puesto | Cómo Aplicar Para Un Puesto | careers | es | English | Page | Human Resources | 2024-11-20 | 642 | 0.94 | 590 |   | /careers/how-to-apply-for-a-position |
| /carreras/mecnico-disel | Mecánico Diésel | careers | es | English | Page | Human Resources | 2024-12-14 | 524 | 0.96 | 687 |   | /careers/team-member-opportunity-diesel-mechanic |
| /carreras/operador-de-elevador-de-temporada | Operador De Elevador (De Temporada) | careers | es | English | Page | Human Resources | 2025-11-22 | 42 | 0.95 | 383 |   | /careers/team-member-opportunity-elevator-operator-seasonal |
| /carreras/pen-rider-vaquero | Carreras: Vaquero De Corral (Pen Rider) | careers | es | English | Page | Human Resources | 2025-08-11 | 1204 | 0.92 | 131 |   | /careers/pen-rider-running-water-feedyard |
| /cattle/beef-quality-assurance-commitment | Beef Quality Assurance Commitment | cattle | en | English | Page | Cattle Feeding | 2026-01-06 | 176 | 0.66 | 535 | 10.3 |   |
| /cattle/cattle-feeding-programs-and-partnerships | Cattle Feeding Programs And Partnerships | cattle | en | English | Page | Cattle Feeding | 2024-11-22 | 77 | 0.76 | 1178 | 16.1 |   |
| /cattle/closeout-reports-online | Closeout Reports Online | cattle | en | English | Page | Cattle Feeding | 2022-08-01 | 311 | 0.85 | 939 | 15.9 |   |
| /cattle/frio-draw-feedyard | Frio Draw Feedyard | cattle | en | English | Page | Cattle Feeding | 2024-10-09 | 139 | 0.64 | 720 | 13.8 |   |
| /cattle/risk-management-for-cattle-feeders | Risk Management For Cattle Feeders | cattle | en | English | Page | Cattle Feeding | 2022-03-20 | 221 | 0.71 | 95 | 9.6 |   |

… (127 more rows in the original file)

**Sheet: Site search**

| Month | Term | Language | Network | Searches | Click rate |
|---|---|---|---|---|---|
| 2025-11 | sorghum | en | Staff | 605 | 0.58 |
| 2025-11 | careers | en | Staff | 505 | 0.58 |
| 2025-11 | grain prices | en | Public | 447 | 0.39 |
| 2025-11 | jobs | en | Public | 437 | 0.66 |
| 2025-11 | commodity origination | en | Staff | 335 | 0.72 |
| 2025-11 | agronomy | en | Staff | 332 | 0.7 |
| 2025-11 | lp gas | en | Staff | 331 | 0.49 |
| 2025-11 | propane | en | Public | 307 | 0.64 |
| 2025-11 | milo | en | Public | 285 | 0.03 |
| 2025-11 | cash bids | en | Public | 279 | 0.55 |
| 2025-11 | scale tickets | en | Staff | 251 | 0.71 |
| 2025-11 | corn price | en | Public | 224 | 0.64 |
| 2025-11 | dividend | en | Public | 197 | 0 |
| 2025-11 | scale tickets | en | Public | 187 | 0.72 |
| 2025-11 | cash bids | en | Staff | 161 | 0.52 |
| 2025-11 | dividend check | en | Public | 159 | 0 |
| 2025-11 | trabajo | es | Public | 147 | 0.08 |
| 2025-11 | patronage | en | Public | 130 | 0.68 |
| 2025-11 | hours | en | Public | 130 | 0.72 |
| 2025-11 | basis | en | Staff | 127 | 0.71 |
| 2025-11 | crop nutrients | en | Staff | 127 | 0.52 |
| 2025-11 | locations | en | Public | 103 | 0.43 |
| 2025-11 | wheat price | en | Public | 95 | 0.53 |
| 2025-11 | careers | en | Public | 94 | 0.68 |
| 2025-11 | 1099 | en | Public | 90 | 0.63 |
| 2025-11 | scholarship | en | Public | 90 | 0.46 |
| 2025-11 | trabajos | es | Public | 84 | 0.08 |
| 2025-11 | propane refill | en | Public | 80 | 0.68 |
| 2025-11 | phone number | en | Public | 78 | 0.57 |
| 2025-11 | fertilizer | en | Public | 77 | 0.79 |
| 2025-11 | hiring | en | Public | 74 | 0.39 |
| 2025-11 | milo price | en | Public | 70 | 0.06 |
| 2025-11 | propane delivery | en | Public | 67 | 0.68 |
| 2025-11 | bobtail | en | Staff | 66 | 0.55 |
| 2025-11 | credit application | en | Public | 66 | 0.63 |
| 2025-11 | employment | en | Staff | 64 | 0.66 |
| 2025-11 | grain sorghum | en | Staff | 63 | 0.56 |
| 2025-11 | custom application | en | Staff | 61 | 0.73 |
| 2025-11 | sorghum | en | Public | 60 | 0.56 |
| 2025-11 | harvest hours | en | Public | 56 | 0.74 |
| 2025-11 | diesel price | en | Public | 56 | 0.44 |
| 2025-11 | annual meeting | en | Public | 55 | 0.69 |
| 2025-11 | job openings | en | Public | 53 | 0.46 |
| 2025-11 | patronage | en | Staff | 52 | 0.63 |
| 2025-11 | texico hours | en | Public | 52 | 0.67 |
| 2025-11 | milo bid | en | Public | 49 | 0.06 |
| 2025-11 | feed | en | Public | 49 | 0.41 |
| 2025-11 | lp gas | en | Public | 48 | 0.46 |
| 2025-11 | diesel | en | Public | 48 | 0.71 |
| 2025-11 | pen rider | en | Public | 42 | 0.64 |
| 2025-11 | basis | en | Public | 41 | 0.4 |
| 2025-11 | patronage refund | en | Public | 41 | 0.75 |
| 2025-11 | anhydrous | en | Public | 40 | 0.72 |
| 2025-11 | spraying | en | Public | 40 | 0.66 |
| 2025-11 | empleo | es | Public | 40 | 0.56 |
| 2025-11 | cattle feeding | en | Public | 39 | 0.64 |
| 2025-11 | seed wheat | en | Public | 38 | 0.65 |
| 2025-11 | gas propano | es | Public | 38 | 0.74 |
| 2025-11 | horario | es | Public | 38 | 0.74 |

… (715 more rows in the original file)

**Sheet: Top 15 terms**

| Rank | Term | Searches |
|---|---|---|
| 1 | careers | 3575 |
| 2 | sorghum | 3282 |
| 3 | jobs | 2728 |
| 4 | commodity origination | 2626 |
| 5 | lp gas | 2500 |
| 6 | cash bids | 2468 |
| 7 | scale tickets | 2366 |
| 8 | grain prices | 2258 |
| 9 | propane | 2175 |
| 10 | milo | 1970 |
| 11 | agronomy | 1909 |
| 12 | corn price | 1481 |
| 13 | dividend | 1136 |
| 14 | patronage | 953 |
| 15 | trabajo | 935 |

**Sheet: Devices**

| Pages | Device | Sessions | Share |
|---|---|---|---|
| Public, all pages | Phone | 118420 | 0.71 |
| Public, all pages | Computer | 43360 | 0.26 |
| Public, all pages | Tablet | 5004 | 0.03 |
| Cash bids page | Phone | 66130 | 0.83 |
| Cash bids page | Computer | 11951 | 0.15 |
| Cash bids page | Tablet | 1593 | 0.02 |
| Careers, English | Phone | 9874 | 0.78 |
| Careers, English | Computer | 2532 | 0.2 |
| Careers, English | Tablet | 253 | 0.02 |
| Careers, Spanish | Phone | 7418 | 0.94 |
| Careers, Spanish | Computer | 394 | 0.05 |
| Careers, Spanish | Tablet | 79 | 0.01 |

**Sheet: Contributors**

| Account | Division | Job | Edit sessions | Median minutes per session | Mostly edits from | Writing is part of the job |
|---|---|---|---|---|---|---|
| WC-01 | Grain | Elevator manager | 6 | 7 | Computer | No |
| WC-02 | Grain | Elevator manager | 13 | 4 | Computer | No |
| WC-03 | Grain | Elevator manager | 5 | 6 | Phone | No |
| WC-04 | Grain | Elevator manager | 13 | 4 | Phone | No |
| WC-05 | Grain | Elevator manager | 11 | 4 | Computer | No |
| WC-06 | Grain | Elevator manager | 3 | 4 | Computer | No |
| WC-07 | Grain | Elevator manager | 7 | 4 | Computer | No |
| WC-08 | Grain | Elevator manager | 7 | 7 | Computer | No |
| WC-09 | Grain | Elevator manager | 2 | 6 | Phone | No |
| WC-10 | Grain | Grain desk merchandiser | 92 | 13 | Computer | No |
| WC-11 | Grain | Grain desk merchandiser | 82 | 8 | Computer | No |
| WC-12 | Agronomy | Agronomy sales lead | 13 | 6 | Computer | No |
| WC-13 | Agronomy | Agronomy sales lead | 16 | 7 | Computer | No |
| WC-14 | Agronomy | Location clerk | 17 | 6 | Computer | No |
| WC-15 | Agronomy | Location clerk | 13 | 7 | Computer | No |
| WC-16 | Energy Marketing | Marketing coordinator | 9 | 6 | Computer | No |
| WC-17 | Energy Marketing | Dispatcher | 15 | 4 | Computer | No |
| WC-18 | Human Resources | HR generalist | 6 | 5 | Computer | No |
| WC-19 | Human Resources | HR generalist | 12 | 6 | Computer | No |
| WC-20 | Human Resources | Bilingual recruiter | 8 | 6 | Computer | No |
| WC-21 | Member Services | Member services clerk | 16 | 4 | Computer | No |
| WC-22 | Member Services | Member services clerk | 5 | 5 | Computer | No |
| WC-23 | Feed | Mill office manager | 16 | 5 | Computer | No |
| WC-24 | Cattle Feeding | Feedyard office manager | 9 | 5 | Computer | No |
| WC-25 | Cattle Feeding | Feedyard office manager | 15 | 4 | Computer | No |
| WC-26 | Safety | Safety specialist | 5 | 4 | Computer | No |
| WC-27 | Communications | Communications specialist | 109 | 12 | Computer | Yes |

## locations\_master\_2026-05.csv

[Open the file](inputs/locations_master_2026-05.csv) · CSV table, 2 KB

| loc\_no | name | lines | street | city | state | county | phone | hours\_on\_door | manager |
|---|---|---|---|---|---|---|---|---|---|
| 001 | Friona headquarters | office | 1010 Cleveland Ave | Friona | TX | Parmer | 806-555-0100 | M-F 8-5 |   |
| 010 | Friona elevator | grain | 602 E US Hwy 60 | Friona | TX | Parmer | 806-555-0140 | M-F 7:30-5:30 | T. Villarreal |
| 011 | Black elevator | grain | 2210 FM 1731 | Black | TX | Parmer | 806-555-0141 | M-F 8-5 | J. Hoelscher |
| 012 | Bovina elevator | grain | 305 Third St | Bovina | TX | Parmer | 806-555-0142 | M-F 7:30-5:30 | M. Ortega |
| 013 | Farwell elevator | grain | 114 Ninth St | Farwell | TX | Parmer | 806-555-0143 | M-F 7:30-5:30 | R. Schilling |
| 014 | Texico elevator | grain | 400 N Griffin St | Texico | NM | Curry | 575-555-0144 | M-F 7:30-5 | Bobby Cunningham |
| 015 | Lazbuddie elevator | grain | 1470 FM 145 | Lazbuddie | TX | Parmer | 806-555-0145 | M-F 8-5; closed Wed pm | P. Gallman |
| 016 | Dimmitt elevator and agronomy | grain; agronomy | 901 W Bedford St | Dimmitt | TX | Castro | 806-555-0146 | M-F 7:30-5:30; Sat 8-12 Mar-Sep | K. Acker |
| 017 | Summerfield elevator | grain | 88 CR 24 | Summerfield | TX | Castro | 806-555-0147 | M-F 8-5 | J. Hoelscher |
| 018 | Hereford elevator and agronomy | grain; agronomy | 1400 E New York Ave | Hereford | TX | Deaf Smith | 806-555-0148 | M-F 7:30-5:30; Sat 8-12 Mar-Sep | S. Duenes |
| 019 | Dalhart elevator and agronomy | grain; agronomy | 2207 US Hwy 54 W | Dalhart | TX | Dallam | 806-555-0149 | M-F 7:30-5:30 | L. Wieck |
| 020 | Stratford elevator | grain | 510 S Poplar St | Stratford | TX | Sherman | 806-555-0150 | M-F 8-5 | C. Burgin |
| 021 | Guymon elevator | grain | 1800 NE 4th St | Guymon | OK | Texas | 580-555-0151 | M-F 8-5 | D. Stallbaumer |
| 030 | Clovis agronomy and seed | agronomy | 3105 Mabry Dr | Clovis | NM | Curry | 575-555-0152 | M-F 7:30-5; Sat 8-12 Mar-Sep | A. Baca |
| 031 | Portales farm store | farm store; fuel | 1220 W 1st St | Portales | NM | Roosevelt | 575-555-0153 | M-F 7-5:30; Sat 8-1 | F. Lucero |
| 040 | Friona feed mill | feed | 700 E US Hwy 60 | Friona | TX | Parmer | 806-555-0154 | M-F 6-6 | W. Jesko |
| 041 | Hereford energy | propane; fuel | 1512 E US Hwy 60 | Hereford | TX | Deaf Smith | 806-555-0112 | M-F 7:30-5:30 | N. Tarango |
| 050 | Running Water Feedyard | cattle | FM 1731, 9 mi N of Bovina | Bovina | TX | Parmer | 806-555-0158 | M-Sat 6-5 | H. Gonzales |
| 051 | Frio Draw Feedyard | cattle | 4400 CR 15 | Summerfield | TX | Castro | 806-555-0159 | M-Sat 6-5 | B. Schueler |
