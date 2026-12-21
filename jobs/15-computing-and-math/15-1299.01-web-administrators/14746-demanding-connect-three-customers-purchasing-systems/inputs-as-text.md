# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CarmelRidge\_Supplier\_Enablement\_Pack.pdf

[Open the file](inputs/CarmelRidge_Supplier_Enablement_Pack.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
Carmel Ridge Therapeutics, Inc.  |  Supplier Enablement Pack  |  CRT-PROC-031 rev C
Page 1
Supplier Enablement Pack: PunchOut
Carmel Ridge Therapeutics, Inc., Sorrento Valley, San Diego. CRT-PROC-031 rev C, August 2026. Owner: Tiffany
Singh, Procurement Systems
A. Our setup
We buy through Coupa. Supplier catalogs open in a full browser tab from the Coupa home page and the cart comes
back in the same tab. About 130 people can shop; all have company laptops with Chrome.
Test
Production
Return address host
https://buy-test.carmelridgetx.com
https://buy.carmelridgetx.com
Protocol
cXML 1.2 PunchOut
cXML 1.2 PunchOut
Orders
cXML OrderRequest
cXML OrderRequest
B. Cart return
•
Return a PunchOutOrderMessage in the field cxml-urlencoded, UTF-8.
•
Credentials as in our setup request; our BuyerCookie returned unchanged.
•
Each line needs supplier part number, description, unit, unit price, UNSPSC (eight digits), manufacturer name,
manufacturer part number and lead time in days.
•
Prices may have up to four decimals. The price is for one of the stated unit.
•
We approve and edit inside Coupa. We do not send people back to your site to edit or inspect a cart.
C. Units of measure
Our unit table follows UN/CEFACT. Counting units use Recommendation 20 codes and packages use the
two-character Recommendation 21 code, without the “X” prefix that some e-invoicing formats put in front. We
have each, dozen, thousand, kit, box, case, pack, bag, bottle (the ordinary round kind), roll, vial, litre and kilogram.
Send your own selling unit where we have it. We do not want quantities restated; our scientists compare what they
see in Coupa with what they saw on your site.
D. How lines are read
A line is identified by supplier part number plus supplier auxiliary part number. If two lines in a cart have the same
pair of values, Coupa treats them as one item: quantities are added and the first line’s price is kept. The auxiliary
part number is stored as text up to 255 characters and is printed on our order to you.
E. Charges and tax
Coupa does not import header Shipping or Tax from a cart. Anything you intend to charge has to be a line or it will
not be on the order, and Accounts Payable will short-pay the invoice. Send each charge as its own line: your charge
code as the part number, quantity 1, unit each, UNSPSC 78121603. We self-assess sales and use tax; leave it out.
The message Total has to equal the sum of the lines to the cent.

--- page 2 of 2 ---
Carmel Ridge Therapeutics, Inc.  |  Supplier Enablement Pack  |  CRT-PROC-031 rev C
Page 2
F. Enablement steps
Tell us when the test connection is ready. We test for three business days, beginning the business day after you tell
us, and switch the supplier on in production the following business day. We are closed December 24, 2026 through
January 3, 2027.
```

## CartBridge\_5.2\_Admin\_Notes.pdf

[Open the file](inputs/CartBridge_5.2_Admin_Notes.pdf) · PDF, 61 KB

```
--- page 1 of 2 ---
CartBridge 5.2 administrator notes  |  Web Operations, internal  |  last edited October 22, 2026
Page 1
CartBridge 5.2
Administrator notes for the punchout connector on punchout.soledadsci.com. Kept by Web Operations.
Condensed from the vendor manual, plus what we have learned.
1. What it does
CartBridge takes a login from a buyer’s procurement system (cXML PunchOutSetupRequest or OCI
catalog call), opens a storefront session at that buyer’s contract prices, and builds the page that sends the
cart back. Every buyer has a partner profile: credentials, price file, protocol, return-page template and the
settings below. Profile changes take effect on save and are outside the web change process.
2. Pages
Path
Purpose
/punchout/start/…
Receives the login and redirects to the shop
/shop/…
Storefront pages in punchout mode
/punchout/return
The return page. Built from the partner’s template when the shopper clicks
Transfer Cart
/punchout/assets/…
Static files that ship with the connector
All of these are served through nginx on the punchout host and carry whatever response headers nginx
adds. The return page is an ordinary HTML page in the shopper’s browser; it has a form that posts to the
buyer’s address.
The connector ships /punchout/assets/return.js, which submits the form with id cartReturn as soon as
the page loads. Templates for existing partners load it and also carry a visible Transfer Cart button for
when it does not run.

--- page 2 of 2 ---
CartBridge 5.2 administrator notes  |  Web Operations, internal  |  last edited October 22, 2026
Page 2
3. Profile settings
Setting
Default
Notes
return.fieldset
cart
Values available to the template: cart number, line number,
SKU, quantity, unit, contract price, lot, charges, and every
column of the item master
return.auxId
cart number
What goes in SupplierPartAuxiliaryID. Can be built from cart
number, line number and lot
return.charset
UTF-8
Character set the return page is served in. Can be set to any
ISO-8859 set
price.scale
as stored
Contract prices are stored to four decimals. Nothing is rounded
unless you set this
uom.out
none
Table: our unit to the buyer’s unit code, with optional
conversion by item pack level
uom.in
none
Table: buyer’s unit code to our unit, used on cXML orders
session.transport
cookie
cookie: session id in the SLSESS cookie. url: session id carried
in the page path (/shop/s/…/), and no cookie is set. With url,
saved lists and recently viewed items are switched off
cart.reopen
not available
Returned carts cannot be reopened for edit or inspect in 5.x. On
the vendor’s list for 6.0
session.ttl
90 min
Idle time-out
4. Existing partners
Partner
Protocol
Return host
Ridgeline BioSystems
cXML
https://eproc.ridgelinebio.com
Dos Picos Research Institute
OCI
https://srm.dospicos.org:8443
Both open in their own tab and have run without trouble since 2023. Both order only in each, box and kit,
so neither profile has a unit table.
5. Cookies and headers
Cookie attributes are set in nginx, not in the connector. Response headers come from the shared snippet
that both site hosts include. The snippet was last edited in 2023, when Dos Picos went live.
```

## MGU\_PunchOut\_Supplier\_Guide\_v7.pdf

[Open the file](inputs/MGU_PunchOut_Supplier_Guide_v7.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
MGU Procurement & Contracts  |  PunchOut Supplier Integration Guide v7  |  September 2026
Page 1
PunchOut Supplier Integration Guide
Mesa Grande University, Procurement & Contracts. Version 7, effective September 1, 2026. Questions:
Bonnie Lawson, eProcurement Lead, blawson@mesagrande.edu, (619) 555-0142
1. How shopping works at MGU
Requesters sign in to the MyMesa portal and open the Shop tile. The tile displays MGU Marketplace
inside the portal page, and Marketplace displays your catalog inside its own page, under the MGU banner.
The requester never leaves the portal. Embedded display is how Marketplace works for every supplier;
there is no pop-up or new-window option and we do not grant exceptions.
When the requester finishes, your site returns the cart to Marketplace as a cXML PunchOutOrderMessage
through the browser. The requester then assigns a chart string and submits. Approved requisitions
become cXML OrderRequests sent directly to you.
Central-office desktops are managed and run Chrome. Labs buy their own computers. Over the past year
41% of shopping sessions came from Safari on Macs, 47% from Chrome, the rest from Edge and Firefox.
Please do not ask requesters to change browsers or browser settings; the research office will hear about it
and so will we.
2. Addresses
Page or service
Test
Production
MyMesa portal
https://mymesa-test.mesagrande.edu
https://mymesa.mesagrande.edu
MGU Marketplace
https://marketplace-test.mesagrande.edu
https://marketplace.mesagrande.edu
Cart return (BrowserFormPost)
https://xchange-test.mesagrande.edu
https://xchange.mesagrande.edu
The exact return address for a session is always the one in the PunchOutSetupRequest. The browser
must load it in the same frame that held your catalog. A return that loads in the top window signs the
requester out of the portal.
3. The return message
•
cXML 1.2, UTF-8, sent in the cxml-urlencoded form field.
•
The credentials are those used in our setup request. BuyerCookie comes back exactly as we sent it.
•
Sites that cannot reopen a returned cart must say so in operationAllowed, otherwise requesters are
offered an Edit button that fails.
•
Put your cart or quote number in SupplierPartAuxiliaryID on every line. We return it on the order.
•
Classification is the eight-digit UNSPSC code, domain UNSPSC.
•
Items regulated for transport carry an Extrinsic named HazardClass holding the DOT class. Leave it off
other items.
•
Description is the full catalog description, up to 2,000 characters.

--- page 2 of 2 ---
MGU Procurement & Contracts  |  PunchOut Supplier Integration Guide v7  |  September 2026
Page 2
4. Units, quantities and prices
Units of measure use the ANSI ASC X12 data element 355 code list. The following units are set up at
MGU: each, box, case, pack (X12 “package”), bag, bottle, kit, roll and vial. Metric units, dozen, pair,
hundred and thousand are not set up and the import stops on them. Codes are checked against the list on
import.
Quantities are whole numbers. Whatever unit you return, the line must come to the same number of pieces
the requester put in the cart, and the unit must be one you actually pack and ship.
Unit prices are stored to the cent. A price with more than two decimals is rejected, not rounded. We do not
read PriceBasisQuantity: the price is taken as the price of one of the units on the line.
Invoice matching is strict on one side. A unit price equal to or below your contract price passes. A unit price
above contract by any amount fails, and the order is cancelled. The contract price of a pack is the contract
price of its contents.
5. Charges
Do not add freight, handling, hazardous or cold-chain fees as catalog lines. Requisition lines must be
goods. Return one combined figure in the Shipping element of the message header with a short
description. Do not send tax; the University accrues use tax itself. The header Total is compared with our
own sum of the lines, as cXML defines that element.
6. Testing and release
Submit for user acceptance testing (UAT) by email to eProcurement when your test profile works from end
to end, including display in the portal. UAT takes ten University business days, starting on the first
business day after we receive the submission. Our test script uses the cart you have already been sent.
Suppliers that pass are loaded to production on the next Tuesday after the day UAT finishes, and are open
to requesters that morning. There are no off-cycle loads.
Dates to note
Winter closure
December 21, 2026 through January 1, 2027. No UAT. Submissions
sent during the closure are opened on January 4 and their ten days start
that day.
Martin Luther King Jr. Day
January 18, 2027. University holiday.
Presidents’ Day
February 15, 2027. University holiday.
7. Revision history
Version
Date
Change
7
Sep 1, 2026
Section 1 browser figures updated. Section 5 combined charge figure. New
Marketplace addresses.
6
Jan 12, 2026
Embedded display extended to all suppliers.
5
Mar 3, 2025
HazardClass extrinsic added at the request of Environmental Health & Safety.
```

## SweetwaterCoast\_OCI\_Supplier\_Instructions\_SCS-114.docx

[Open the file](inputs/SweetwaterCoast_OCI_Supplier_Instructions_SCS-114.docx) · Word document, 38 KB

#### External catalog (OCI) instructions for suppliers

Sweetwater Coast Health, Supply Chain Systems. Document SCS-114, issued October 5, 2026. Contact: George Abernathy, Manager, Supply Chain Systems, gabernathy@sweetwatercoast.org

##### 1. Background

Sweetwater Coast Health runs three hospitals and 22 clinics in San Diego County. Requisitioning is in SAP SRM 7.0 with an ECC back end. External catalogs connect by SAP Open Catalog Interface, OCI 4.0. SAP’s published field names and field lengths apply and we have not extended them. Fields that are too long are cut off by SRM without a message. Our SRM is a non-Unicode installation running on code page 1100. It is due to be replaced in 2028.

Your catalog opens in a new browser window. Users have hospital workstations with Edge.

##### 2. Addresses

| System         | Address in HOOK_URL                    |
|----------------|----------------------------------------|
| Quality (test) | https://srmq.sweetwatercoast.org:44310 |
| Production     | https://srm.sweetwatercoast.org:44300  |

##### 3. What each line must contain

- Short description. Approvers work from the SRM inbox, where the short description is all they see. Managers have to be able to tell one line from another.

- Full description in the long text.

- Quantity, unit, price and currency.

- Lead time in days.

- Our vendor number for you: 0000103884.

- Your part number, and the manufacturer’s part number.

- Our material group, from section 5.

- Your cart number and line number in the external quote fields, so that Customer Service at your end can trace an order.

Process everything as a text line. Do not send our material number in the material field; we assign it from your part number after transfer.

##### 4. Units and stock items

SRM accepts the ISO unit code (UN/ECE Recommendations 20 and 21). For your vendor record we have maintained each, box, case, pack, bag, bottle and kit. A line in any other unit cannot be transferred, and the whole cart fails with it.

Part numbers below are items we hold in the Distribution Center. The DC counts, issues and reorders in eaches and the inventory unit cannot be changed on a requisition, so a stock item has to arrive in eaches whatever unit you sell it in. Other items may come in your selling unit if it is one we have; if not, use eaches.

| Your part no. | Our material | Inventory unit |
|---------------|--------------|----------------|
| MCT-150C      | 40011872     | each           |
| GLV-NIT-S     | 40009113     | each           |
| GLV-NIT-M     | 40009114     | each           |
| GLV-NIT-L     | 40009115     | each           |
| GLV-NIT-XL    | 40009116     | each           |
| SYR-FLT22     | 40013350     | each           |
| SWB-FLK       | 40012741     | each           |
| CFT-015C      | 40011880     | each           |
| CFT-050C      | 40011881     | each           |
| SHP-BIO5      | 40007266     | each           |
| SER-010I      | 40013027     | each           |

##### 5. Material groups

Assign the group from the UNSPSC code. Where more than one row fits, the longest match applies.

| UNSPSC begins with | Material group | Name                          |
|--------------------|----------------|-------------------------------|
| 12352104           | 121021         | Alcohols and solvents         |
| 4110               | 411010         | Assay and prep kits, media    |
| 41116              | 411105         | Reagents, controls, test kits |
| 41121              | 411210         | Lab plasticware and glassware |
| 41122              | 411220         | Lab consumables, other        |
| 41104              | 411049         | Filtration                    |
| 42132203           | 421322         | Exam gloves                   |
| 4228               | 422800         | Sterilization and biohazard   |
| 5512               | 551216         | Labels                        |
| 3120               | 312015         | Tapes                         |
| (no match)         | 990000         | Anything not listed           |

##### 6. Prices

The agreement (SCH-26-0718) is for delivered prices. No freight, handling, fuel, hazardous or cold-chain charge can be added to a cart or an order. The line value in SRM must agree to the cent with your contract price for the quantity ordered. Tax is worked out on our side.

##### 7. Orders to you

Purchase orders are sent as X12 850, version 4010, through our VAN. The order carries the quantity, unit, price and price unit that came back in the cart. Where the price unit is not 1, it is sent in a CTP segment under the PO1 line.

##### 8. Testing and go-live

Testing takes five business days, starting the business day after you confirm the test connection is ready. We work through the holidays apart from December 25 and January 1. After testing, the catalog is transported to production on the next Thursday and can be used the following day. There are no transports on December 24 or December 31 because of year-end close.

## crt\_setup\_request\_2026-12-11.xml

[Open the file](inputs/crt_setup_request_2026-12-11.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE cXML SYSTEM "http://xml.cxml.org/schemas/cXML/1.2.040/cXML.dtd">
<cXML payloadID="20261211.145833.77120@buy-test.carmelridgetx.com" timestamp="2026-12-11T14:58:33-08:00" xml:lang="en-US">
  <Header>
    <From>
      <Credential domain="DUNS">
        <Identity>117602985</Identity>
      </Credential>
    </From>
    <To>
      <Credential domain="NetworkId">
        <Identity>SOLEDADSCI-PO</Identity>
      </Credential>
    </To>
    <Sender>
      <Credential domain="DUNS">
        <Identity>117602985</Identity>
        <SharedSecret>Crt!9pelican</SharedSecret>
      </Credential>
      <UserAgent>Coupa Procurement 1.0</UserAgent>
    </Sender>
  </Header>
  <Request deploymentMode="test">
    <PunchOutSetupRequest operation="create">
      <BuyerCookie>6d2b0c==/tsingh+uat/00731</BuyerCookie>
      <Extrinsic name="UniqueName">tsingh</Extrinsic>
      <Extrinsic name="UserEmail">tsingh@carmelridgetx.com</Extrinsic>
      <BrowserFormPost>
        <URL>https://buy-test.carmelridgetx.com/punchout/checkout/1187?cart=00731&amp;src=ext</URL>
      </BrowserFormPost>
      <SupplierSetup>
        <URL>https://punchout.soledadsci.com/punchout/start/crt-test</URL>
      </SupplierSetup>
    </PunchOutSetupRequest>
  </Request>
</cXML>
```

## email\_Reed\_punchout\_readiness.eml

[Open the file](inputs/email_Reed_punchout_readiness.eml) · email, 3 KB

```
From: Samuel Reed <sreed@soledadsci.com>
To: Lori Hart <lhart@soledadsci.com>
Cc: Sophia Murray <smurray@soledadsci.com>, Teresa Gibson <tgibson@soledadsci.com>
Date: Mon, 14 Dec 2026 08:12:40 -0800
Subject: RE: three punchouts in January - what IT can do

Lori,

Answers to your questions, in the order you asked.

Web server changes. Anything in nginx goes through change control. Standard
windows are Tuesday and Thursday nights, 9 to 11 pm. The ticket has to be
complete, with the final text of the change, by noon the business day before.
The holiday freeze starts Friday the 18th and runs through Monday January 4, so
this Thursday is the last window of the year and Tuesday January 5 is the first
one of the new one. No exceptions; finance is closing the year on those boxes.

There is one punchout host. UAT runs on it under the partner's test profile,
same nginx, same headers as production. I'd rather touch that file once.

Developer. Our contractor can start Thursday the 17th. He builds one partner
profile at a time and each takes him two full business days, from whatever
finished return page Sophia gives him; he matches it and doesn't interpret. He
is off December 24 through January 1 and back on Monday the 4th. Profiles are
connector settings, so the freeze doesn't apply to them. He can tell the partner
they're ready at the end of the second day, provided the headers are in. You pick
the order.

Orders coming back. The ERP import matches each line on SKU and unit. The unit has
to be one of the levels on that item's pack table, in our codes. Then it
multiplies quantity by price and compares that with our contract value for the same
number of pieces. More than 2% out either way and the line goes to the Order Desk
hold queue instead of booking; inside 2% it books at the price on the order. cXML
orders go through the CartBridge unit table first. EDI 850s don't touch CartBridge;
they have a unit table of their own in the translator, which I can edit in an
afternoon. The 850 map reads PO1 and nothing under it. Changing the map itself is a
vendor job, and they are quoting five to six weeks at the moment.

Lots. Teresa asked me to add that when a customer has reserved a particular lot,
the Order Desk picks it up from the auxiliary part number on the order. If the lot
isn't there we ship whatever is at the front of the cooler.

Sam

Samuel Reed
Manager, Infrastructure and Business Systems
Soledad Scientific Supply, 9880 Mira Sorrento Ct, San Diego, CA 92121
```

## email\_Singh\_rev\_C\_update.eml

[Open the file](inputs/email_Singh_rev_C_update.eml) · email, 1 KB

```
From: Tiffany Singh <tsingh@carmelridgetx.com>
To: Lori Hart <lhart@soledadsci.com>
Cc: Robert Foster <rfoster@soledadsci.com>
Date: Fri, 11 Dec 2026 15:22:09 -0800
Subject: Soledad test cart + one change to the enablement pack

Hi Lori,

I built our test cart just now, C-2612-04438. It's a fair picture of what the
groups buy from you. The PD-L1 antibody is in there twice on purpose: the tox
group has two vials of lot PDL-26-0917 on reserve, and Robert offered us the
last vial of PDL-26-0331 at $398 because it's short-dated. Both lots need to arrive,
so please keep them straight.

One change since rev C of the pack went out. With our November upgrade we moved
cart returns to the cxml-base64 field. The old field still exists but we've
stopped testing it. I'll fix section B in rev D. Everything else in the pack
stands.

I'm out from the 24th with everybody else, back on the 4th.

Thanks,
Tiffany

Tiffany Singh
Procurement Systems, Carmel Ridge Therapeutics
```

## item\_master\_extract.xlsx

[Open the file](inputs/item_master_extract.xlsx) · Excel workbook, 19 KB

**Sheet: Items**

| SKU | Description | Manufacturer | Mfr part no. | Selling unit | Lead time (days) | DOT hazard class | Storage | UNSPSC | List price |
|---|---|---|---|---|---|---|---|---|---|
| AB-ACTB | Anti-β-Actin Antibody, Mouse Monoclonal, 100 μL | Alder Creek Antibodies | ACA-1005 | VL | 4 |   | -20 C | 12352203 | 398 |
| AB-CD08 | Anti-CD8α Antibody, Mouse Monoclonal, PE, 100 μL | Alder Creek Antibodies | ACA-3108 | VL | 4 |   | -20 C | 12352203 | 435 |
| AB-CD3E | Anti-CD3ε Antibody, Mouse Monoclonal, FITC, 100 μL | Alder Creek Antibodies | ACA-3103 | VL | 4 |   | 2-8 C | 12352203 | 420 |
| AB-GAPD | Anti-GAPDH Antibody, Rabbit Polyclonal, 100 μL | Alder Creek Antibodies | ACA-1012 | VL | 4 |   | -20 C | 12352203 | 352 |
| AB-HH3K | Anti-Histone H3 (K27ac) Antibody, Rabbit Monoclonal, 100 μL | Alder Creek Antibodies | ACA-5027 | VL | 4 |   | -20 C | 12352203 | 489 |
| AB-IGGH | Goat Anti-Mouse IgG (H+L), HRP, 100 μL | Alder Creek Antibodies | ACA-9001 | VL | 4 |   | 2-8 C | 12352203 | 214 |
| AB-IGGR | Goat Anti-Rabbit IgG (H+L), HRP, 100 μL | Alder Creek Antibodies | ACA-9002 | VL | 4 |   | 2-8 C | 12352203 | 214 |
| AB-PDL1 | Anti-PD-L1 Antibody, Rabbit Monoclonal (Clone 73-K), IHC/FC Validated, 100 μL | Alder Creek Antibodies | ACA-2273 | VL | 4 |   | -20 C | 12352203 | 540 |
| AB-TUB1 | Anti-α-Tubulin Antibody, Mouse Monoclonal (Clone DM-4T), Unconjugated, 100 μL | Alder Creek Antibodies | ACA-1140 | VL | 4 |   | -20 C | 12352203 | 465 |
| ACN-HP-4L | Acetonitrile, HPLC Grade, ≥99.9%, 4 L | Halden Chemical | HC-ACN-4L | BT | 3 | 3 | Flammable cabinet | 41116105 | 171 |
| ACT-AC-4L | Acetone, ACS Grade, 4 L | Halden Chemical | HC-ACT-4L | BT | 3 | 3 | Flammable cabinet | 41116105 | 64.5 |
| BHB-2436 | Biohazard Bag, 24 × 36 in, 2 mil, Red, Autoclavable (≤121 °C), 200/Case | Brightwater Plastics | 5510-2436 | CS | 2 |   | Ambient | 42281604 | 92 |
| BKR-0050 | Beaker, 50 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-0050 | PK | 3 |   | Ambient | 41121803 | 31.4 |
| BKR-0100 | Beaker, 100 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-0100 | PK | 3 |   | Ambient | 41121803 | 33.8 |
| BKR-0250 | Beaker, 250 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-0250 | PK | 3 |   | Ambient | 41121803 | 41.6 |
| BKR-0500 | Beaker, 500 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-0500 | PK | 3 |   | Ambient | 41121803 | 58.2 |
| BKR-1000 | Beaker, 1000 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-1000 | PK | 3 |   | Ambient | 41121803 | 77.9 |
| BKR-2000 | Beaker, 2000 mL, Low Form, Borosilicate 3.3, Graduated | Brightwater Plastics | 1000-2000 | PK | 3 |   | Ambient | 41121803 | 112.4 |
| BLC-10-1G | Sodium Hypochlorite, 10% Stabilized, 1 gal | Halden Chemical | HC-BLC-1G | BT | 3 | 8 | Corrosive cabinet | 41116105 | 14.75 |
| BOX-CR81 | Cryo Box, 81-Place, Cardboard, White | Brightwater Plastics | BOXCR81 | CS | 3 |   | Ambient | 41122406 | 128 |
| BTL-GL01 | Media Bottle, 1 L, GL45, Borosilicate | Brightwater Plastics | BTLGL01 | CS | 3 |   | Ambient | 41121803 | 131 |
| BUF-EDT5 | EDTA, 0.5 M, pH 8.0, 500 mL | Tidepool Biochem | TB-EDT5 | BT | 3 |   | 2-8 C | 41106212 | 39 |
| BUF-PBS1 | PBS, 1X, pH 7.4, Sterile, 1 L | Tidepool Biochem | TB-PBS1 | BT | 3 |   | 2-8 C | 41106212 | 18.9 |
| BUF-PBSX | PBS, 10X, 1 L | Tidepool Biochem | TB-PBSX | BT | 3 |   | 2-8 C | 41106212 | 27.4 |
| BUF-TAE5 | TAE Buffer, 50X, 1 L | Tidepool Biochem | TB-TAE5 | BT | 3 |   | 2-8 C | 41106212 | 44 |
| BUF-TRS8 | Tris-HCl, 1 M, pH 8.0, 1 L | Tidepool Biochem | TB-TRS8 | BT | 3 |   | 2-8 C | 41106212 | 51 |
| BUF-WE10 | Wash &amp; Elution Buffer Kit, 10X, for Magnetic Bead Cleanup, 50 Preps | Tidepool Biochem | TB-WE10-50 | KT | 3 |   | 2-8 C | 41105501 | 182 |
| CFT-015C | Conical Centrifuge Tube, 15 mL, Sterile, Printed Graduations, Rack Packed | Corvane Labware | CV-CT15 | EA | 2 |   | Ambient | 41121703 | 0.245 |
| CFT-050C | Conical Centrifuge Tube, 50 mL, Sterile, Printed Graduations, Rack Packed | Corvane Labware | CV-CT50 | EA | 2 |   | Ambient | 41121703 | 0.315 |
| COT-LBL1 | Lab Coat, Knee Length, White, Large | Brightwater Plastics | COTLBL1 | EA | 3 |   | Ambient | 46181532 | 24.9 |
| CRV-020 | Cryogenic Vial, 2.0 mL, Internal Thread, Self-Standing, Sterile, Silicone Gasket | Corvane Labware | CV-CR20I | EA | 2 |   | Ambient | 41121705 | 0.445 |
| CTL-TNFA | TNF-α ELISA Control Serum, Human, Level 2 (High), Lyophilized, 1 mL | Tidepool Biochem | TB-CTA-L2 | VL | 5 |   | 2-8 C | 41116129 | 124 |
| DNA-MX250 | Genomic DNA Miniprep Kit, Spin Column, Blood &amp; Tissue, 250 Preps | Tidepool Biochem | TB-GDMX-250 | KT | 4 |   | Ambient | 41105501 | 668 |
| DRY-TMR3 | Lab Timer, 3-Channel | Brightwater Plastics | DRYTMR3 | EA | 3 |   | Ambient | 41111930 | 28.4 |
| DSH-035 | Culture Dish, 35 mm, TC-Treated, Sterile, Stackable | Corvane Labware | CV-D35TC | CS | 3 |   | Ambient | 41122107 | 114.5 |
| DSH-060 | Culture Dish, 60 mm, TC-Treated, Sterile, Stackable | Corvane Labware | CV-D60TC | CS | 3 |   | Ambient | 41122107 | 122 |
| DSH-100 | Culture Dish, 100 mm, TC-Treated, Sterile, Stackable | Corvane Labware | CV-D100TC | CS | 3 |   | Ambient | 41122107 | 134 |
| DSH-150 | Culture Dish, 150 mm, TC-Treated, Sterile, Stackable | Corvane Labware | CV-D150TC | CS | 3 |   | Ambient | 41122107 | 149 |
| ERL-0125 | Erlenmeyer Flask, 125 mL, Narrow Mouth, Borosilicate 3.3 | Brightwater Plastics | 4980-0125 | PK | 3 |   | Ambient | 41121803 | 44.1 |
| ERL-0250 | Erlenmeyer Flask, 250 mL, Narrow Mouth, Borosilicate 3.3 | Brightwater Plastics | 4980-0250 | PK | 3 |   | Ambient | 41121803 | 46.2 |
| ERL-0500 | Erlenmeyer Flask, 500 mL, Narrow Mouth, Borosilicate 3.3 | Brightwater Plastics | 4980-0500 | PK | 3 |   | Ambient | 41121803 | 55.75 |
| ERL-1000 | Erlenmeyer Flask, 1000 mL, Narrow Mouth, Borosilicate 3.3 | Brightwater Plastics | 4980-1000 | PK | 3 |   | Ambient | 41121803 | 83.1 |
| ETH-070-4L | Ethyl Alcohol, 70% v/v, Denatured, Histology Grade, 4 L | Halden Chemical | HC-E070-4 | BT | 3 | 3 | Flammable cabinet | 12352104 | 61 |
| ETH-200-4L | Ethyl Alcohol, 200 Proof, Anhydrous, USP/ACS, 4 L Amber Glass | Halden Chemical | HC-E200-4 | BT | 3 | 3 | Flammable cabinet | 12352104 | 149 |
| FBS-500P | Fetal Bovine Serum, Premium, Endotoxin ≤10 EU/mL, 0.1 µm Filtered, 500 mL | Tidepool Biochem | TB-FBSP-500 | BT | 5 |   | -20 C | 41106212 | 865 |
| FIL-Q11C | Filter Paper, Qualitative, Grade 1, 110 mm, 100/Pack | Brightwater Plastics | FILQ11C | PK | 3 |   | Ambient | 41104909 | 14.8 |
| FMN-060 | Formalin, 10% Neutral Buffered, Prefilled Specimen Container, 60 mL, 128/Case | Halden Chemical | HC-F10-60P | CS | 3 |   | Ambient | 41116105 | 161 |
| FT-010S | Filter Tip, 10 µL, Aerosol Barrier, Sterile, Racked | Corvane Labware | CV-10FS | EA | 2 |   | Ambient | 41121604 | 0.091 |
| FT-020S | Filter Tip, 20 µL, Aerosol Barrier, Sterile, Racked | Corvane Labware | CV-20FS | EA | 2 |   | Ambient | 41121604 | 0.091 |
| FT-1000S | Filter Tip, 1000 µL, Aerosol Barrier, Sterile, Racked | Corvane Labware | CV-1000FS | EA | 2 |   | Ambient | 41121604 | 0.091 |
| FT-200S | Filter Tip, 200 µL, Aerosol Barrier, Sterile, Racked, 96 Tips/Rack | Corvane Labware | CV-200FS | EA | 2 |   | Ambient | 41121604 | 0.089 |
| GLV-CRY1 | Cryogenic Glove, Mid-Arm, Pair, Large | Brightwater Plastics | GLVCRY1 | PR | 3 |   | Ambient | 46181504 | 168 |
| GLV-HT11 | Autoclave Glove, Terry, 11 in, Pair | Brightwater Plastics | GLVHT11 | PR | 3 |   | Ambient | 46181504 | 31.2 |
| GLV-NIT-L | Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Large | Pacific Barrier | PB-N4B-L | BX | 2 |   | Ambient | 42132203 | 14.1 |
| GLV-NIT-M | Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Medium | Pacific Barrier | PB-N4B-M | BX | 2 |   | Ambient | 42132203 | 14.1 |
| GLV-NIT-S | Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Small | Pacific Barrier | PB-N4B-S | BX | 2 |   | Ambient | 42132203 | 14.1 |
| GLV-NIT-XL | Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, X-Large | Pacific Barrier | PB-N4B-XL | BX | 2 |   | Ambient | 42132203 | 14.1 |
| GOG-SPL1 | Safety Goggles, Splash, Indirect Vent | Brightwater Plastics | GOGSPL1 | EA | 3 |   | Ambient | 46181802 | 7.4 |
| HCL-37-25 | Hydrochloric Acid, 37%, ACS, 2.5 L | Halden Chemical | HC-HCL-25 | BT | 3 | 8 | Corrosive cabinet | 41116105 | 58 |

… (47 more rows in the original file)

**Sheet: Pack levels**

| SKU | Unit | Contains (EA) |
|---|---|---|
| AB-ACTB | EA | 1 |
| AB-ACTB | VL | 1 |
| AB-CD08 | EA | 1 |
| AB-CD08 | VL | 1 |
| AB-CD3E | EA | 1 |
| AB-CD3E | VL | 1 |
| AB-GAPD | EA | 1 |
| AB-GAPD | VL | 1 |
| AB-HH3K | EA | 1 |
| AB-HH3K | VL | 1 |
| AB-IGGH | EA | 1 |
| AB-IGGH | VL | 1 |
| AB-IGGR | EA | 1 |
| AB-IGGR | VL | 1 |
| AB-PDL1 | EA | 1 |
| AB-PDL1 | VL | 1 |
| AB-TUB1 | EA | 1 |
| AB-TUB1 | VL | 1 |
| ACN-HP-4L | EA | 1 |
| ACN-HP-4L | BT | 1 |
| ACN-HP-4L | CS | 4 |
| ACT-AC-4L | EA | 1 |
| ACT-AC-4L | BT | 1 |
| ACT-AC-4L | CS | 4 |
| BHB-2436 | EA | 1 |
| BHB-2436 | CS | 200 |
| BKR-0050 | EA | 1 |
| BKR-0050 | PK | 12 |
| BKR-0100 | EA | 1 |
| BKR-0100 | PK | 12 |
| BKR-0250 | EA | 1 |
| BKR-0250 | PK | 12 |
| BKR-0500 | EA | 1 |
| BKR-0500 | PK | 12 |
| BKR-1000 | EA | 1 |
| BKR-1000 | PK | 6 |
| BKR-2000 | EA | 1 |
| BKR-2000 | PK | 6 |
| BLC-10-1G | EA | 1 |
| BLC-10-1G | BT | 1 |
| BLC-10-1G | CS | 4 |
| BOX-CR81 | EA | 1 |
| BOX-CR81 | CS | 50 |
| BTL-GL01 | EA | 1 |
| BTL-GL01 | CS | 10 |
| BUF-EDT5 | EA | 1 |
| BUF-EDT5 | BT | 1 |
| BUF-EDT5 | CS | 10 |
| BUF-PBS1 | EA | 1 |
| BUF-PBS1 | BT | 1 |
| BUF-PBS1 | CS | 10 |
| BUF-PBSX | EA | 1 |
| BUF-PBSX | BT | 1 |
| BUF-PBSX | CS | 10 |
| BUF-TAE5 | EA | 1 |
| BUF-TAE5 | BT | 1 |
| BUF-TAE5 | CS | 10 |
| BUF-TRS8 | EA | 1 |
| BUF-TRS8 | BT | 1 |

… (212 more rows in the original file)

**Sheet: Unit codes**

| Our code | Meaning |
|---|---|
| EA | Each (the base unit on every item) |
| BG | Bag |
| BT | Bottle |
| BX | Box |
| CS | Case |
| DZ | Dozen |
| KT | Kit |
| PK | Pack |
| PR | Pair |
| RL | Roll |
| TH | Thousand |
| VL | Vial |

## mgu\_setup\_request\_2026-12-10.xml

[Open the file](inputs/mgu_setup_request_2026-12-10.xml) · XML, 1 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE cXML SYSTEM "http://xml.cxml.org/schemas/cXML/1.2.040/cXML.dtd">
<cXML payloadID="1765405260.40817.mkt@marketplace-test.mesagrande.edu" timestamp="2026-12-10T14:01:00-08:00" xml:lang="en-US">
  <Header>
    <From>
      <Credential domain="NetworkId">
        <Identity>MESAGRANDE-T</Identity>
      </Credential>
    </From>
    <To>
      <Credential domain="DUNS">
        <Identity>080417392</Identity>
      </Credential>
    </To>
    <Sender>
      <Credential domain="NetworkId">
        <Identity>MESAGRANDE-T</Identity>
        <SharedSecret>tQ7-heron-4418</SharedSecret>
      </Credential>
      <UserAgent>MGU Marketplace 26.3</UserAgent>
    </Sender>
  </Header>
  <Request deploymentMode="test">
    <PunchOutSetupRequest operation="create">
      <BuyerCookie>MKT|9f41c7e2|req=8841207&amp;u=blawson</BuyerCookie>
      <Extrinsic name="UserEmail">blawson@mesagrande.edu</Extrinsic>
      <Extrinsic name="Department">eProcurement</Extrinsic>
      <BrowserFormPost>
        <URL>https://xchange-test.mesagrande.edu/punchout/receive?tenant=mgu&amp;s=9f41c7e2</URL>
      </BrowserFormPost>
      <SupplierSetup>
        <URL>https://punchout.soledadsci.com/punchout/start/mgu-test</URL>
      </SupplierSetup>
    </PunchOutSetupRequest>
  </Request>
</cXML>
```

## nginx\_site\_config\_current.conf

[Open the file](inputs/nginx_site_config_current.conf) · CONF file, 3 KB

```
# Pulled from web02 2026-12-14 07:55  (two files, pasted one after the other)

# ===================================================================
# /etc/nginx/snippets/site-headers.conf
# included by www and punchout
# ===================================================================
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Content-Security-Policy "default-src 'self'; script-src 'self' https://cdn.soledadsci.com; style-src 'self' https://cdn.soledadsci.com; img-src 'self' data: https://cdn.soledadsci.com; font-src 'self' https://cdn.soledadsci.com; object-src 'none'; base-uri 'self'; form-action 'self' https://eproc.ridgelinebio.com https://srm.dospicos.org:8443; frame-ancestors 'self'" always;


# ===================================================================
# /etc/nginx/sites-enabled/soledadsci.conf
# ===================================================================
upstream storefront { server 10.20.4.11:8080; server 10.20.4.12:8080; keepalive 16; }
upstream cartbridge { server 10.20.4.21:8443; }

server {
    listen 443 ssl;
    http2 on;
    server_name www.soledadsci.com soledadsci.com;

    ssl_certificate     /etc/ssl/soledadsci/fullchain.pem;
    ssl_certificate_key /etc/ssl/soledadsci/privkey.pem;

    include snippets/site-headers.conf;

    location / {
        proxy_pass http://storefront;
        include snippets/proxy-common.conf;
        proxy_cookie_flags ~ secure httponly samesite=lax;
    }

    # account and checkout are never cached
    location ~ ^/(account|checkout)/ {
        include snippets/site-headers.conf;
        add_header Cache-Control "no-store" always;
        proxy_pass http://storefront;
        include snippets/proxy-common.conf;
        proxy_cookie_flags ~ secure httponly samesite=lax;
    }
}

server {
    listen 443 ssl;
    http2 on;
    server_name punchout.soledadsci.com;

    ssl_certificate     /etc/ssl/soledadsci/fullchain.pem;
    ssl_certificate_key /etc/ssl/soledadsci/privkey.pem;

    include snippets/site-headers.conf;

    location / {
        return 302 https://www.soledadsci.com/;
    }

    location /punchout/ {
        include snippets/site-headers.conf;
        add_header Cache-Control "no-store" always;
        proxy_pass https://cartbridge;
        include snippets/proxy-common.conf;
        proxy_cookie_flags ~ secure httponly samesite=lax;
    }

    location /punchout/assets/ {
        proxy_pass https://cartbridge;
        include snippets/proxy-common.conf;
        expires 7d;
    }

    location /shop/ {
        include snippets/site-headers.conf;
        add_header Vary "Cookie" always;
        proxy_pass http://storefront;
        include snippets/proxy-common.conf;
        proxy_cookie_flags ~ secure httponly samesite=lax;
    }
}
```

## swc\_oci\_call\_2026-12-11.txt

[Open the file](inputs/swc_oci_call_2026-12-11.txt) · text, 1 KB

```
# CartBridge request log, profile SWC-TEST
# 2026-12-11 09:41:26 -0800   client 198.51.100.44   TLSv1.2
POST /punchout/start/swc-test HTTP/1.1
Host: punchout.soledadsci.com
Content-Type: application/x-www-form-urlencoded
Referer: https://srmq.sweetwatercoast.org:44310/
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0

USERNAME=SWC_OCI
PASSWORD=[masked by CartBridge]
OCI_VERSION=4.0
OPI_VERSION=1.0
http_content_charset=iso-8859-1
returntarget=_top
~OkCode=ADDI
~TARGET=_top
~CALLER=CTLG
HOOK_URL=https://srmq.sweetwatercoast.org:44310/sap/bc/webdynpro/sapsrm/wda_l_fpm_oif/ext?sap-client=220&sap-language=EN&SAPSRM_MODE=EMPLOYEE&wdsess=A7K20F

# parameters shown decoded, one per line
# session opened SL-58230917, 200 OK
```

## uat\_carts\_export.json

[Open the file](inputs/uat_carts_export.json) · JSON data, 16 KB

```
{
  "source": "CartBridge 5.2 cart export",
  "exportedAt": "2026-12-14T07:48:12-08:00",
  "carts": [
    {
      "cartId": "C-2612-04417",
      "partnerProfile": "MGU-TEST",
      "status": "UAT",
      "createdAt": "2026-12-10T14:22:51-08:00",
      "shopper": "blawson@mesagrande.edu",
      "currency": "USD",
      "lines": [
        {
          "line": 1,
          "sku": "MCT-150C",
          "description": "Microcentrifuge Tube, 1.5 mL, Snap Cap, Graduated, Natural Polypropylene, DNase/RNase-Free",
          "quantity": 7500,
          "unit": "EA",
          "contractPrice": 0.0475,
          "displayPrice": "$0.05",
          "extended": 356.25
        },
        {
          "line": 2,
          "sku": "FT-200S",
          "description": "Filter Tip, 200 µL, Aerosol Barrier, Sterile, Racked, 96 Tips/Rack",
          "quantity": 4800,
          "unit": "EA",
          "contractPrice": 0.0613,
          "displayPrice": "$0.06",
          "extended": 294.24
        },
        {
          "line": 3,
          "sku": "SER-010I",
          "description": "Serological Pipette, 10 mL, Individually Wrapped, Sterile, Orange Band, 200/Case",
          "quantity": 2,
          "unit": "CS",
          "contractPrice": 86.4,
          "displayPrice": "$86.40",
          "extended": 172.8
        },
        {
          "line": 4,
          "sku": "CRV-020",
          "description": "Cryogenic Vial, 2.0 mL, Internal Thread, Self-Standing, Sterile, Silicone Gasket",
          "quantity": 250,
          "unit": "EA",
          "contractPrice": 0.3175,
          "displayPrice": "$0.32",
          "extended": 79.38
        },
        {
          "line": 5,
          "sku": "GLV-NIT-M",
          "description": "Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Medium",
          "quantity": 20,
          "unit": "BX",
          "contractPrice": 9.85,
          "displayPrice": "$9.85",
          "extended": 197.0
        },
        {
          "line": 6,
          "sku": "WB-500",
          "description": "Wash Bottle, 500 mL, Wide Mouth, LDPE, Unitary Spout, Unlabeled",
          "quantity": 4,
          "unit": "DZ",
          "contractPrice": 38.5,
          "displayPrice": "$38.50",
          "extended": 154.0
        },
        {
          "line": 7,
          "sku": "ETH-200-4L",
          "description": "Ethyl Alcohol, 200 Proof, Anhydrous, USP/ACS, 4 L Amber Glass",
          "quantity": 4,
          "unit": "BT",
          "contractPrice": 112.35,
          "displayPrice": "$112.35",
          "extended": 449.4
        },
        {
          "line": 8,
          "sku": "AB-TUB1",
          "description": "Anti-α-Tubulin Antibody, Mouse Monoclonal (Clone DM-4T), Unconjugated, 100 μL",
          "quantity": 1,
          "unit": "VL",
          "contractPrice": 389.0,
          "displayPrice": "$389.00",
          "extended": 389.0
        },
        {
          "line": 9,
          "sku": "LBL-CRYO",
          "description": "Cryo Label, 1.28 × 0.50 in, Thermal Transfer, White, −196 °C to +100 °C, 500/Roll",
          "quantity": 3,
          "unit": "TH",
          "contractPrice": 61.2,
          "displayPrice": "$61.20",
          "extended": 183.6
        },
        {
          "line": 10,
          "sku": "BUF-WE10",
          "description": "Wash & Elution Buffer Kit, 10X, for Magnetic Bead Cleanup, 50 Preps",
          "quantity": 2,
          "unit": "KT",
          "contractPrice": 148.0,
          "displayPrice": "$148.00",
          "extended": 296.0
        },
        {
          "line": 11,
          "sku": "PLT-96F",
          "description": "96-Well Plate, Flat Bottom, TC-Treated, Sterile, with Lid, Individually Wrapped",
          "quantity": 50,
          "unit": "EA",
          "contractPrice": 2.1475,
          "displayPrice": "$2.15",
          "extended": 107.38
        },
        {
          "line": 12,
          "sku": "PF-4IN",
          "description": "Laboratory Sealing Film, 4 in × 125 ft, Self-Sealing, with Cutter Box",
          "quantity": 6,
          "unit": "RL",
          "contractPrice": 27.6,
          "displayPrice": "$27.60",
          "extended": 165.6
        },
        {
          "line": 13,
          "sku": "WIP-48",
          "description": "Delicate Task Wipe, 4.4 × 8.4 in, 1-Ply, Low Lint, 280/Pack",
          "quantity": 30,
          "unit": "PK",
          "contractPrice": 5.42,
          "displayPrice": "$5.42",
          "extended": 162.6
        },
        {
          "line": 14,
          "sku": "MTH-HP-4L",
          "description": "Methanol, HPLC Grade, ≥99.9%, 0.2 µm Filtered, 4 L, 4/Case",
          "quantity": 1,
          "unit": "CS",
          "contractPrice": 198.2,
          "displayPrice": "$198.20",
          "extended": 198.2
        },
        {
          "line": 15,
          "sku": "SYR-FLT22",
          "description": "Syringe Filter, 0.22 µm, 33 mm, PES, Sterile, Luer Lock Inlet, 50/Pack",
          "quantity": 2,
          "unit": "PK",
          "contractPrice": 61.37,
          "displayPrice": "$61.37",
          "extended": 122.74
        },
        {
          "line": 16,
          "sku": "DNA-MX250",
          "description": "Genomic DNA Miniprep Kit, Spin Column, Blood & Tissue, 250 Preps",
          "quantity": 1,
          "unit": "KT",
          "contractPrice": 512.0,
          "displayPrice": "$512.00",
          "extended": 512.0
        }
      ],
      "charges": [
        {
          "code": "FEE-DRYICE",
          "label": "Dry ice / cold chain handling",
          "amount": 42.0
        },
        {
          "code": "FEE-HAZMAT",
          "label": "Hazardous material handling",
          "amount": 28.5
        }
      ],
      "itemSubtotal": 3840.19,
      "estimatedTax": 247.31
    },
    {
      "cartId": "C-2612-04431",
      "partnerProfile": "SWC-TEST",
      "status": "UAT",
      "createdAt": "2026-12-11T09:47:08-08:00",
      "shopper": "OCI_TEST01",
      "currency": "USD",
      "lines": [
        {
          "line": 1,
          "sku": "MCT-150C",
          "description": "Microcentrifuge Tube, 1.5 mL, Snap Cap, Graduated, Natural Polypropylene, DNase/RNase-Free",
          "quantity": 12000,
          "unit": "EA",
          "contractPrice": 0.0482,
          "displayPrice": "$0.05",
          "extended": 578.4
        },
        {
          "line": 2,
          "sku": "GLV-NIT-S",
          "description": "Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Small",
          "quantity": 40,
          "unit": "BX",
          "contractPrice": 8.9,
          "displayPrice": "$8.90",
          "extended": 356.0
        },
        {
          "line": 3,
          "sku": "GLV-NIT-L",
          "description": "Exam Glove, Nitrile, Powder-Free, Chemo-Rated, Textured Fingertip, Blue, 4 mil, Large",
          "quantity": 60,
          "unit": "BX",
          "contractPrice": 8.9,
          "displayPrice": "$8.90",
          "extended": 534.0
        },
        {
          "line": 4,
          "sku": "SYR-FLT22",
          "description": "Syringe Filter, 0.22 µm, 33 mm, PES, Sterile, Luer Lock Inlet, 50/Pack",
          "quantity": 4,
          "unit": "PK",
          "contractPrice": 61.37,
          "displayPrice": "$61.37",
          "extended": 245.48
        },
        {
          "line": 5,
          "sku": "SWB-FLK",
          "description": "Flocked Swab, Nylon Tip, 80 mm Breakpoint, Sterile, Individually Wrapped, 500/Case",
          "quantity": 3,
          "unit": "CS",
          "contractPrice": 129.95,
          "displayPrice": "$129.95",
          "extended": 389.85
        },
        {
          "line": 6,
          "sku": "WB-500",
          "description": "Wash Bottle, 500 mL, Wide Mouth, LDPE, Unitary Spout, Unlabeled",
          "quantity": 3,
          "unit": "DZ",
          "contractPrice": 38.5,
          "displayPrice": "$38.50",
          "extended": 115.5
        },
        {
          "line": 7,
          "sku": "LBL-CRYO",
          "description": "Cryo Label, 1.28 × 0.50 in, Thermal Transfer, White, −196 °C to +100 °C, 500/Roll",
          "quantity": 5,
          "unit": "TH",
          "contractPrice": 61.2,
          "displayPrice": "$61.20",
          "extended": 306.0
        },
        {
          "line": 8,
          "sku": "TAP-AUT",
          "description": "Autoclave Indicator Tape, Steam, 0.75 in × 60 yd, Lead-Free",
          "quantity": 20,
          "unit": "RL",
          "contractPrice": 6.35,
          "displayPrice": "$6.35",
          "extended": 127.0
        },
        {
          "line": 9,
          "sku": "CTL-TNFA",
          "description": "TNF-α ELISA Control Serum, Human, Level 2 (High), Lyophilized, 1 mL",
          "quantity": 2,
          "unit": "VL",
          "contractPrice": 96.0,
          "displayPrice": "$96.00",
          "extended": 192.0
        },
        {
          "line": 10,
          "sku": "KIT-HCG96",
          "description": "β-hCG ELISA Kit, Human, Quantitative, 96 Tests, with Calibrators",
          "quantity": 2,
          "unit": "KT",
          "contractPrice": 342.0,
          "displayPrice": "$342.00",
          "extended": 684.0
        },
        {
          "line": 11,
          "sku": "PT-0200",
          "description": "Pipette Tip, Universal Fit, Low-Retention, Sterile, Racked, 20–200 μL, 960/Case",
          "quantity": 2,
          "unit": "CS",
          "contractPrice": 71.25,
          "displayPrice": "$71.25",
          "extended": 142.5
        },
        {
          "line": 12,
          "sku": "PT-1000",
          "description": "Pipette Tip, Universal Fit, Low-Retention, Sterile, Racked, 100–1000 μL, 960/Case",
          "quantity": 2,
          "unit": "CS",
          "contractPrice": 79.8,
          "displayPrice": "$79.80",
          "extended": 159.6
        },
        {
          "line": 13,
          "sku": "ETH-070-4L",
          "description": "Ethyl Alcohol, 70% v/v, Denatured, Histology Grade, 4 L",
          "quantity": 6,
          "unit": "BT",
          "contractPrice": 44.1,
          "displayPrice": "$44.10",
          "extended": 264.6
        },
        {
          "line": 14,
          "sku": "FMN-060",
          "description": "Formalin, 10% Neutral Buffered, Prefilled Specimen Container, 60 mL, 128/Case",
          "quantity": 3,
          "unit": "CS",
          "contractPrice": 118.4,
          "displayPrice": "$118.40",
          "extended": 355.2
        },
        {
          "line": 15,
          "sku": "BHB-2436",
          "description": "Biohazard Bag, 24 × 36 in, 2 mil, Red, Autoclavable (≤121 °C), 200/Case",
          "quantity": 2,
          "unit": "CS",
          "contractPrice": 66.75,
          "displayPrice": "$66.75",
          "extended": 133.5
        }
      ],
      "charges": [
        {
          "code": "FEE-DRYICE",
          "label": "Dry ice / cold chain handling",
          "amount": 42.0
        },
        {
          "code": "FEE-HAZMAT",
          "label": "Hazardous material handling",
          "amount": 28.5
        }
      ],
      "itemSubtotal": 4583.63,
      "estimatedTax": null
    },
    {
      "cartId": "C-2612-04438",
      "partnerProfile": "CRT-TEST",
      "status": "UAT",
      "createdAt": "2026-12-11T15:05:33-08:00",
      "shopper": "tsingh@carmelridgetx.com",
      "currency": "USD",
      "lines": [
        {
          "line": 1,
          "sku": "AB-PDL1",
          "description": "Anti-PD-L1 Antibody, Rabbit Monoclonal (Clone 73-K), IHC/FC Validated, 100 μL",
          "quantity": 2,
          "unit": "VL",
          "contractPrice": 465.0,
          "displayPrice": "$465.00",
          "extended": 930.0,
          "lot": "PDL-26-0917"
        },
        {
          "line": 2,
          "sku": "AB-PDL1",
          "description": "Anti-PD-L1 Antibody, Rabbit Monoclonal (Clone 73-K), IHC/FC Validated, 100 μL",
          "quantity": 1,

… (the rest is in the original file)
```
