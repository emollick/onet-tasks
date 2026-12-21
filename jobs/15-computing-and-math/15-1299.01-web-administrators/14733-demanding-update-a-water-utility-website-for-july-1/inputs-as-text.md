# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Customer-email\_2026-07-01\_LOCKED.eml

[Open the file](inputs/Customer-email_2026-07-01_LOCKED.eml) · email, 4 KB

```
From: Falls Basin Water <news@fallsbasinwater.org>
To: Retail customers EN <list-retail-en@fallsbasinwater.org>
Date: Wed, 01 Jul 2026 09:00:00 -0400
Subject: MyAccount is open: set up your new login

MyAccount is open

Our new customer portal has replaced PayStream. Your PayStream login no longer takes payments.

Create your login: https://www.fallsbasinwater.org/billing/new-account.html?utm_source=email&utm_campaign=myaccount0701#register
Pay my bill: https://www.fallsbasinwater.org/pay?utm_source=email&utm_campaign=myaccount0701
Find your new account number: https://www.fallsbasinwater.org/billing/faq.html?utm_source=email&utm_campaign=myaccount0701#find-account-number
If your AutoPay uses a card: https://www.fallsbasinwater.org/billing/new-account.html?utm_source=email&utm_campaign=myaccount0701#autopay-card
If your AutoPay uses a bank account: https://www.fallsbasinwater.org/billing/new-account.html?utm_source=email&utm_campaign=myaccount0701#autopay-bank
Pay in person: https://www.fallsbasinwater.org/billing/ways-to-pay.html?utm_source=email&utm_campaign=myaccount0701#in-person
Get your old bills: https://www.fallsbasinwater.org/billing/new-account.html?utm_source=email&utm_campaign=myaccount0701#old-bills
Leer en español: https://www.fallsbasinwater.org/es/cuenta-nueva.html?utm_source=email&utm_campaign=myaccount0701

Questions? Call 502-555-0140, Monday to Friday, 7:30 a.m. to 6 p.m.
Falls Basin Water Authority, 1420 Lytle Street, Louisville, KY 40203
```

## July-bill-insert\_INS-2026-07\_printed.pdf

[Open the file](inputs/July-bill-insert_INS-2026-07_printed.pdf) · PDF, 16 KB

```
--- page 1 of 2 ---
Falls Basin Water
PayStream is going away
MyAccount, our new customer portal, opens July 1.
You need a new login.
Your PayStream login will not work in MyAccount.
You have a new account number.
Look for 11 digits in the upper right corner of your July bill.
Is your AutoPay on a card?
You must add your card again: fallsbasinwater.org/autopay
Paying by mail?
New address: PO Box 9481, Louisville, KY 40285
Scan to see what to do
fallsbasinwater.org/switch
INS-2026-07 Rev 3 Printed June 12, 2026 Qty 230,000

--- page 2 of 2 ---
Falls Basin Water
PayStream termina
MyAccount, nuestro nuevo portal para clientes, abre el 1 de julio.
Necesita un usuario nuevo.
Su usuario de PayStream no funcionará en MyAccount.
Tiene un número de cuenta nuevo.
Busque 11 dígitos en la esquina superior derecha de su factura de julio.
¿Paga automáticamente con tarjeta?
Debe agregar su tarjeta otra vez: fallsbasinwater.org/cambio
¿Paga por correo?
Nueva dirección: PO Box 9481, Louisville, KY 40285
Escanee para ver qué hacer
fallsbasinwater.org/cambio
INS-2026-07 Rev 3 Impreso el 12 de junio de 2026 Cant. 230,000
```

## Portal-cutover-plan\_v1.4.docx

[Open the file](inputs/Portal-cutover-plan_v1.4.docx) · Word document, 39 KB

**Falls Basin Water Authority \| Project CS-2025-031**

#### Customer portal cutover plan

Version 1.4, June 4, 2026. Dwight Bergstrom, Customer Systems. Prepared with Brandon Kelly, Vendor Integration.

##### 1. Summary

PayStream has been our bill-pay service since 2019. Meterline replaces it under the name MyAccount. The same change brings new 11-digit account numbers, a new pay-by-phone system and a bank lockbox for mailed payments.

##### 2. Timeline

| **When**                   | **What**                                                                                         |
|----------------------------|--------------------------------------------------------------------------------------------------|
| Mon June 22                | July bill inserts start going out with bills                                                     |
| Fri June 26, 5:00 p.m.     | PayStream stops taking payments from retail customers. Old pay-by-phone line closes to them too. |
| Fri June 26 to Mon June 29 | Data load. Customers can pay by mail, in person (cash or check) or at the drop box.              |
| Mon June 29, 8:00 a.m.     | MyAccount, new phone line and lobby kiosks open                                                  |
| Wed July 1                 | First bills with new account numbers. New rates start (Finance, separate item).                  |
| Wed Sept 30                | PayStream view-only access ends for retail customers                                             |

##### 3. What carries over

| **Item**                                        | **Carries over?** | **Notes**                                                                                                                                                                                                                                      |
|-------------------------------------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Logins and passwords                            | No                | Everyone registers again with the new account number and service ZIP code.                                                                                                                                                                     |
| Account number                                  | New number        | 11 digits, all bills dated July 1 or later, upper right corner, no dashes. The old nine-digit number does not work in MyAccount quick pay, the phone line or the kiosks. Customers can look up the new number with the old one and a ZIP code. |
| AutoPay                                         | Yes               | Enrollments load June 27.                                                                                                                                                                                                                      |
| Paperless billing choice                        | Yes               | Notices will come from noreply@myaccount.fallsbasinwater.org. The bill notice address for PayStream goes quiet.                                                                                                                                |
| Past bills and payment history                  | No                | View and download in PayStream with the old login until September 30, 2026. Not available after that except on request.                                                                                                                        |
| Daily water use                                 | Yes               | 13 months load on day one.                                                                                                                                                                                                                     |
| Linked accounts (several accounts on one login) | No                | Customers link them again after they register.                                                                                                                                                                                                 |

##### 4. MyAccount web addresses

These are the stable addresses. Addresses you see in the browser after signing in contain a session ID and expire. For Spanish, add ?lang=es to any of them.

| **Purpose**                | **Address**                                        |
|----------------------------|----------------------------------------------------|
| Sign in                    | https://myaccount.fallsbasinwater.org/             |
| Register                   | https://myaccount.fallsbasinwater.org/register     |
| Look up new account number | https://myaccount.fallsbasinwater.org/find-account |
| Pay without signing in     | https://myaccount.fallsbasinwater.org/quickpay     |
| AutoPay                    | https://myaccount.fallsbasinwater.org/autopay      |
| Paperless                  | https://myaccount.fallsbasinwater.org/paperless    |
| Reset password             | https://myaccount.fallsbasinwater.org/reset        |

##### 5. Quick pay form on our own pages

Our site can keep its own quick pay form. It must send:

| **Setting** | **Value**                                      |
|-------------|------------------------------------------------|
| Address     | https://myaccount.fallsbasinwater.org/quickpay |
| Method      | POST                                           |
| account_no  | 11 digits, numbers only                        |
| service_zip | 5 digits                                       |
| lang        | en or es (optional, default en)                |

MyAccount does not accept account numbers in a web address. Any request with an acct value in the query string gets a "400 Bad Request" page. This is a privacy rule on the Meterline side and will not be switched off.

Bills we printed before July 1 have a QR code that opens www.fallsbasinwater.org/pay?acct= followed by the nine-digit account number. The QR code on new bills goes straight to MyAccount.

##### 6. Store locations

Meterline Cash replaces PayStream Cash. The fee stays at \$1.50. Meterline gives us a store finder to place on our page in an iframe: https://locator.meterline.net/embed?org=fbwa (add &lang=es for Spanish). MyAccount itself cannot be shown inside another page.

##### 7. Phone and mail

| **Item**          | **Old**                            | **New**                                          |
|-------------------|------------------------------------|--------------------------------------------------|
| Pay by phone      | 502-555-0119                       | 502-555-0148 (English and Spanish, 24 hours)     |
| Mailed payments   | PO Box 35220, Louisville, KY 40232 | PO Box 9481, Louisville, KY 40285 (bank lockbox) |
| Letters and forms | PO Box 35220, Louisville, KY 40232 | No change                                        |

The lockbox is run by the bank and opened by machine. It takes checks and payment stubs. Anything else in the envelope is shredded after 30 days.

##### 8. Fees

| **Payment**                                       | **Old**     | **New**     |
|---------------------------------------------------|-------------|-------------|
| Bank account, any channel                         | Free        | Free        |
| Residential card, online, phone, kiosk or counter | \$2.25      | \$1.95      |
| Business card                                     | 2.4 percent | 2.4 percent |
| Store cash payment                                | \$1.50      | \$1.50      |

Paper AutoPay forms (CC-112) end with PayStream. The last day we can enter one is June 24.

##### 9. Open items

| **No.** | **Item**                                         | **Owner**   | **Status**              |
|---------|--------------------------------------------------|-------------|-------------------------|
| 14      | Confirm card data transfer with PayStream        | B. Kelly    | Open, reply due June 10 |
| 17      | Wholesale and hydrant accounts: include or hold? | J. Snyder   | Open                    |
| 19      | Contact center wording                           | C. Powell   | In progress             |
| 21      | Late fee holiday dates                           | C. Powell   | July 10 for now         |
| 22      | Website                                          | K. Williams | Not started             |

## RE\_Portal-cutover\_loose-ends.eml

[Open the file](inputs/RE_Portal-cutover_loose-ends.eml) · email, 4 KB

```
From: Dwight Bergstrom <dwight.bergstrom@fallsbasinwater.org>
To: Karen Williams <karen.williams@fallsbasinwater.org>
Cc: Sophia Cox <sophia.cox@fallsbasinwater.org>, Carmen Powell <carmen.powell@fallsbasinwater.org>, Jesse Snyder <jesse.snyder@fallsbasinwater.org>, Sean Olson <sean.olson@fallsbasinwater.org>
Date: Tue, 16 Jun 2026 09:12:44 -0400
Subject: RE: RE: Portal cutover - loose ends

Karen,

This is where we landed. I haven't had time to put it in the plan, so the thread wins over v1.4 where they differ.

The bill insert is printed and the first boxes go out with Monday's bills. The July 1 customer email is loaded and locked for 9 a.m. I can't change a word or a link in either one. Copies are with the rest of the files.

Dwight

-----Original Message-----
From: Sean Olson
Sent: Tuesday, June 16, 2026 8:31 AM
To: Dwight Bergstrom; Sophia Cox
Subject: RE: Portal cutover - loose ends

I'll do the web push at 7 a.m. on Wednesday, July 1. I clear the document root and unzip whatever Karen's team gives me, .htaccess included. There's no staging step, so what's in the zip is what's live. I won't be editing anything by hand that morning.

Sean

-----Original Message-----
From: Sophia Cox
Sent: Monday, June 15, 2026 4:47 PM
To: Dwight Bergstrom; Carmen Powell; Sean Olson
Subject: RE: Portal cutover - loose ends

One small thing. Meterline's brand orange is #F28C28. Could the MyAccount buttons on our site be that orange with white lettering, so people recognize it when they land over there?

Sophia

-----Original Message-----
From: Jesse Snyder
Sent: Friday, June 12, 2026 2:20 PM
To: Dwight Bergstrom; Brandon Kelly
Cc: Carmen Powell
Subject: RE: Portal cutover - loose ends

Dwight, on item 17 the answer is hold. The seven wholesale customers and all the hydrant meters stay on PayStream through June 30, 2027. The contracts name PayStream and PO Box 35220, and I'm not reopening seven contracts over this. Same logins, same nine-digit numbers, same 0119 phone line, same PO box. Their accounts won't exist in MyAccount, so if one of them gets sent there it just says "account not found."

Their clerks turn over a lot and they do use the how-to info on the site.

Jesse

-----Original Message-----
From: Carmen Powell
Sent: Thursday, June 11, 2026 10:05 AM
To: Dwight Bergstrom; Brandon Kelly
Subject: RE: Portal cutover - loose ends

OK, that changes the script. Here's what my people will say from now on, English and Spanish. The Spanish has been through our translator.

"If you pay by AutoPay from a bank account, it moved to MyAccount and you don't need to do anything. If you pay by AutoPay from a card, it did not move. Your last card payment was June 24. To keep AutoPay, create a MyAccount login and add your card again. Until you do, you need to pay each bill yourself."

"Si usa el pago automático desde una cuenta bancaria, ya pasó a MyAccount y no tiene que hacer nada. Si usa el pago automático con tarjeta, no pasó. Su último pago con tarjeta fue el 24 de junio. Para seguir con el pago automático, cree un usuario de MyAccount y agregue su tarjeta otra vez. Mientras tanto, debe pagar cada factura usted mismo."

Because of this we're stretching the late fee holiday. No late fees and no shutoffs for nonpayment on retail bills due June 26 through July 31. Legal signed off this morning.

Carmen

-----Original Message-----
From: Brandon Kelly <brandon.kelly@fallsbasinwater.org>
Sent: Wednesday, June 10, 2026 5:38 PM
To: Dwight Bergstrom; Carmen Powell
Subject: Portal cutover - loose ends

Hi both,

Two items after today's call with PayStream and Meterline.

1. Cards. PayStream won't release stored card numbers, and Meterline can't load them without that. Bank account AutoPay comes across fine. Card AutoPay does not, so about 11,400 customers will have to add their card again. PayStream runs its last card AutoPay batch on Wednesday, June 24.

2. Dates. Meterline needs two more days to check the account number load. MyAccount and the new phone line now open Wednesday, July 1 at 8 a.m., not June 29. PayStream still stops taking retail payments on Friday, June 26 at 5 p.m. View-only access to old bills through September 30 hasn't changed.

Brandon Kelly
Vendor Integration, Customer Systems
```

## Resolution-2026-14\_rates-FY27.pdf

[Open the file](inputs/Resolution-2026-14_rates-FY27.pdf) · PDF, 23 KB

```
--- page 1 of 2 ---
FALLS BASIN WATER AUTHORITY
LOUISVILLE, KENTUCKY
RESOLUTION 2026-14
A resolution setting water, wastewater and stormwater rates and charges for the year beginning July 1, 2026
WHEREAS, the Board reviewed the cost of service study presented by Curtis Huang, Director of Rates and
Finance, on May 12, 2026; and WHEREAS, a public hearing was held on May 26, 2026, after notice;
NOW, THEREFORE, the Board resolves:
Section 1. Effective date
The rates in Schedules A, B and D apply to service on and after July 1, 2026. Where a billing period
includes days before and after that date, each bill shall be prorated by the number of days at the prior rates
and at the new rates. Charges in Schedule C apply to requests received on and after July 1, 2026.
Section 2. Water tiers
The first water tier is reduced from 3,000 to 2,000 gallons a month, to reflect average indoor use by a small
household. The upper limit of the second tier stays at 15,000 gallons.
Section 3. Hydrant and bulk water
Water drawn through a hydrant meter is billed at the third-tier rate in Schedule B for all use.
Section 4. Wholesale
This resolution does not change any wholesale contract.
Section 5. CareRate
The CareRate discount stays at 20 percent of the monthly water and wastewater service charges.
Section 6. Leak adjustments
The leak adjustment policy adopted in Resolution 2021-09 stays in effect. Credits are figured at the rates in
force when the water was used.
Section 7. School tax
The 3 percent utility gross receipts license tax for schools is passed through on water charges only.
Schedule A. Monthly service charges
Meter size
Water, prior
Water, new
Wastewater, prior
Wastewater, new
5/8 inch
$12.40
$13.05
$14.10
$14.95
3/4 inch
$15.50
$16.30
$17.60
$18.65
Resolution 2026-14, page 1 of 2

--- page 2 of 2 ---
1 inch
$24.80
$26.10
$28.20
$29.90
1 1/2 inch
$46.50
$48.95
$52.90
$56.10
2 inch
$74.40
$78.30
$84.60
$89.70
3 inch
$142.60
$150.10
$162.15
$171.90
4 inch
$235.60
$247.95
$267.90
$284.05
6 inch
$465.00
$489.40
$528.75
$560.65
Schedule B. Charges for use, per 1,000 gallons
Class of use
Prior
New
Water, first tier
$3.92 (first 3,000 gal.)
$4.02 (first 2,000 gal.)
Water, second tier
$5.36 (3,001 to 15,000 gal.)
$5.68 (2,001 to 15,000 gal.)
Water, third tier
$7.14 (over 15,000 gal.)
$7.71 (over 15,000 gal.)
Wastewater, all use
$6.48
$6.87
Schedule C. Other charges
Charge
Prior
New
Account activation
$15.00
$18.00
Returned payment
$25.00
$25.00
Reconnection after shutoff
$45.00
$45.00
Late payment
5 percent
5 percent
Backflow test filing, per device
$12.00
$14.00
Hydrant meter rental, per month
$95.00
$95.00
Hydrant meter deposit
$1,500.00
$1,500.00
Schedule D. Stormwater, per month
Property
Prior
New
Home
$9.20
$9.85
Other property, per 2,500 sq. ft. of hard surface
$9.20
$9.85
Adopted June 9, 2026, by a vote of 6 to 1.
Attest: Board Clerk
Resolution 2026-14, page 2 of 2
```

## Web-copy\_MyAccount-launch\_approved-June-9.docx

[Open the file](inputs/Web-copy_MyAccount-launch_approved-June-9.docx) · Word document, 39 KB

#### Web copy for the MyAccount launch

Sophia Cox, Communications. Cleared by Legal June 9, 2026. Please keep the wording as close to this as you can.

##### A. New page, English

Address: something like /billing/new-portal.html

**Meet MyAccount, our new customer portal**

On Monday, June 29, MyAccount will replace PayStream. You will be able to pay your bill, see your daily water use and set leak alerts in one place.

**What you need to do**

> 1\. Find your new account number. It has 11 digits and will be in the upper right corner of every bill dated July 1 or later. No new bill yet? Look it up with your old number and ZIP code.
>
> 2\. Create your login. PayStream logins will not work in MyAccount.
>
> 3\. Link your accounts if you have more than one.

**If you are on AutoPay**

You do not have to do anything. Your bank account or card will move to MyAccount for you.

**Your old bills**

Past bills will stay in PayStream. Download any you want to keep by September 30, 2026. Use your old PayStream login.

**Important dates**

- Friday, June 26, 5 p.m.: PayStream will stop taking payments.

- Monday, June 29, 8 a.m.: MyAccount will open.

- June 26 to July 10: we will not charge late fees on bills that come due.

**Other things that are changing**

- Pay by phone: call 502-555-0148. The old number will stop working.

- Pay by mail: send checks to PO Box 9481, Louisville, KY 40285.

- Card fee: \$1.95 per payment, down from \$2.25. Paying from a bank account is still free.

**Need a hand?**

Call Customer Care at 502-555-0140, Monday to Friday, 7:30 a.m. to 6 p.m.

##### B. New page, Spanish

Address: something like /es/portal-nuevo.html. Translated by Lingua Kentuckiana, June 8.

**Conozca MyAccount, nuestro nuevo portal para clientes**

El lunes 29 de junio, MyAccount reemplazará a PayStream. Usted podrá pagar su factura, ver su consumo diario de agua y configurar alertas de fugas en un solo lugar.

**Lo que debe hacer**

> 1\. Busque su nuevo número de cuenta. Tiene 11 dígitos y estará en la esquina superior derecha de toda factura con fecha del 1 de julio o posterior. ¿Aún no tiene una factura nueva? Búsquelo con su número anterior y su código postal.
>
> 2\. Cree su usuario. Los usuarios de PayStream no funcionarán en MyAccount.
>
> 3\. Vincule sus cuentas si tiene más de una.

**Si usa el pago automático**

No tiene que hacer nada. Su cuenta bancaria o tarjeta pasará a MyAccount automáticamente.

**Sus facturas anteriores**

Las facturas anteriores seguirán en PayStream. Descargue las que quiera guardar antes del 30 de septiembre de 2026. Use su usuario anterior de PayStream.

**Fechas importantes**

- Viernes 26 de junio, 5 p.m.: PayStream dejará de aceptar pagos.

- Lunes 29 de junio, 8 a.m.: MyAccount abrirá.

- Del 26 de junio al 10 de julio: no cobraremos recargos por las facturas que venzan.

**Otros cambios**

- Pago por teléfono: llame al 502-555-0148. El número anterior dejará de funcionar.

- Pago por correo: envíe sus cheques a PO Box 9481, Louisville, KY 40285.

- Cargo por tarjeta: \$1.95 por pago, antes \$2.25. Pagar desde una cuenta bancaria sigue siendo gratis.

**¿Necesita ayuda?**

Llame a Atención al Cliente al 502-555-0140 y oprima 2, de lunes a viernes, de 7:30 a.m. a 6 p.m.

##### C. Strip at the top of every page

Run July 1 to July 31.

English: MyAccount is here! Our new customer portal has replaced PayStream. Every customer needs to create a new login to pay online, manage AutoPay or see water use. Get started today at fallsbasinwater.org/switch.

Spanish: ¡Ya llegó MyAccount! Nuestro nuevo portal para clientes reemplazó a PayStream. Todos los clientes deben crear un usuario nuevo para pagar en línea, administrar el pago automático o ver su consumo. Empiece hoy en fallsbasinwater.org/cambio.

##### D. Home page box

Heading: MyAccount is open. Text: PayStream has been replaced. Create your new login, check your AutoPay and find your new account number. Link to the new page.

The "three easy ways to pay" picture needs the new details.

##### E. Billing questions and answers

Swap these in for the matching questions. Leave the others, but update the facts.

| **Question**                    | **Answer**                                                                                                                                                             |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Where is my new account number? | It is the 11-digit number in the upper right corner of any bill dated July 1, 2026 or later. If you do not have one yet, look it up with your old number and ZIP code. |
| Is there a fee to pay by card?  | Yes. Each residential card payment costs \$1.95. Bank account payments are free.                                                                                       |
| What happened to my AutoPay?    | It moved to MyAccount with your bank account or card. You do not have to do anything.                                                                                  |
| I forgot my MyAccount password. | Reset it from the MyAccount sign-in page. Your PayStream password will not work in MyAccount.                                                                          |
| Can I still see my old bills?   | Yes, in PayStream with your old login, until September 30, 2026. MyAccount shows bills from July 2026 on.                                                              |
| Where do I mail a payment?      | Send your check and payment stub to PO Box 9481, Louisville, KY 40285.                                                                                                 |

##### F. Rates page

Opening line: "These rates took effect July 1, 2026. A typical home with a 5/8-inch meter that uses 4,000 gallons pays \$XX.XX a month." The figure comes from the new tables. Same for the Spanish page.

##### G. Ways to pay

Put the new store finder map on the page, in English and Spanish, in place of the PayStream Cash link.

##### H. Pages to take down

- /billing/pay-online.html

- /billing/register-paystream.html

- /billing/paystream-help.html

- /es/pagar-en-linea.html

## Website-style-guide\_2025-09.docx

[Open the file](inputs/Website-style-guide_2025-09.docx) · Word document, 37 KB

#### Website style guide

Digital Services, September 2025. Ask Karen Williams if something is missing.

##### Writing

- Write for a customer on a phone who wants one answer. Aim for an eighth-grade reading level or lower.

- Put the action first. Say "you" and "we."

- Use sentence case for headings and buttons.

- Dates: "Friday, July 3, 2026" in text. Drop the year when it is obvious.

- Phone numbers: 502-555-0100, with a tel: link where a reader may want to tap it.

- Money: \$5.60. Use two decimals for rates and fees.

- Use "account number," not "customer number" or "CAN."

##### Links and buttons

- The link text says where the link goes. No "click here" and no bare web addresses.

- Open links in the same tab.

- One main button per page section.

- Link to the page about a PDF when there is one. When you link straight to a PDF, put (PDF) in the link text.

##### Alert strip

- The strip shows one message at a time.

- 140 characters at most, spaces included, in each language. Longer text is cut off.

- Always set a start and an end. The strip turns itself on and off.

- English and Spanish go up together.

##### Pages

- Every page has one h1, a title and a description of its own.

- Change the "Last reviewed" date when you review or edit a page.

- A page that exists in both languages links to its partner from the header and in the page head.

- New pages go in sitemap.xml. Pages we remove come out of it.

- Use the styles in site.css. Add to it if you need something new.

- Pictures need alt text. If a picture has words in it, the alt text has the same words.

##### Colors

| **Name**     | **Value** | **Use**                          |
|--------------|-----------|----------------------------------|
| Navy         | \#0B2A3C  | Headings, top bar, table headers |
| Basin blue   | \#00558C  | Links and buttons                |
| Sky          | \#E6F1F7  | Panels and footer                |
| Alert yellow | \#FFF3CD  | Alert strip only                 |

## inbound-urls\_2026-03-13\_to\_06-11.csv

[Open the file](inputs/inbound-urls_2026-03-13_to_06-11.csv) · CSV table, 2 KB

| Requested URL | Hits (90 days) | Status | Sent to | Top referrer |
|---|---|---|---|---|
| / | 412380 | 200 |   | google.com |
| /billing/ | 96214 | 200 |   | google.com |
| /pay?acct=######### | 61402 | 301 | https://fallsbasin.paystream-ebill.com/login?acct=######### | (none) - QR code on bill |
| /pay | 48877 | 301 | https://fallsbasin.paystream-ebill.com/login | (none) |
| /billing/pay-online.html | 31950 | 200 |   | google.com |
| /service/outages.html | 30418 | 200 |   | google.com |
| /billing/faq.html | 18233 | 200 |   | google.com |
| /billing/register-paystream.html | 14807 | 200 |   | google.com |
| /billing/rates.html | 12655 | 200 |   | google.com |
| /es/ | 11904 | 200 |   | google.com |
| /billing/autopay.html | 9120 | 200 |   | google.com |
| /autopay | 8846 | 301 | https://fallsbasin.paystream-ebill.com/autopay | (none) |
| /billing/paystream-help.html | 7702 | 200 |   | fallsbasin.paystream-ebill.com/login |
| /customer-service/bill-pay.aspx | 6390 | 301 | /billing/pay-online.html | nextdoor.com |
| /es/pagar-en-linea.html | 5288 | 200 |   | google.com |
| /pay/ | 3941 | 301 | https://fallsbasin.paystream-ebill.com/login/ | (none) |
| /Pay | 3610 | 404 |   | (none) |
| /water-quality/ | 3502 | 200 |   | google.com |
| /PAY | 2877 | 404 |   | (none) |
| /docs/autopay-authorization-form.pdf | 2214 | 200 |   | google.com |
| /leak | 1912 | 301 | /service/report-a-leak.html | (none) |
| /espanol | 1730 | 301 | /es/index.html | (none) |
| /paperless | 1522 | 301 | https://fallsbasin.paystream-ebill.com/paperless | (none) |
| /docs/2024-water-quality-report.pdf | 1488 | 404 |   | google.com |
| /customer-service/epay-signup.aspx | 1274 | 301 | /billing/register-paystream.html | (none) |
| /espanol/pagar | 1204 | 301 | /es/index.html/pagar (404) | (none) - 2023 Spanish radio spot |
| /billing/paystream-help.html | 1096 | 200 |   | oldhamcreekwater.org |
| /wp-login.php | 988 | 404 |   | (none) |
| /customer-service/autopay.aspx | 861 | 301 | /billing/autopay.html | (none) |
| /rates | 803 | 301 | /billing/rates.html | (none) |
| /xmlrpc.php | 790 | 404 |   | (none) |
| /wpay | 612 | 301 | https://fallsbasin.paystream-ebill.com/login?group=WHSL | (none) |
| /Docs/Leak-Adjustment-Form.pdf | 571 | 404 |   | www.fallsbasinwater.org |
| /customer-service/rates.aspx | 402 | 301 | /billing/rates.html | kentuckyrentersguide.net |
| /service/outage-map.html | 377 | 404 |   | www.fallsbasinwater.org |
| /billing/assistence.html | 355 | 404 |   | www.fallsbasinwater.org |
| /.env | 341 | 404 |   | (none) |
| /business/hydrant-meters.html | 318 | 200 |   | google.com |
| /billing/register-paystream | 290 | 404 |   | facebook.com |
| /business/wholesale.html | 266 | 200 |   | google.com |
| /es/pago-automatico.html | 254 | 200 |   | (none) |
| /favicon.ico | 240 | 404 |   | (none) |
| /wp-content/plugins/ | 177 | 404 |   | (none) |
| /customer-service/paybyphone.aspx | 163 | 404 |   | louisvilleutilitieslist.net |
| /docs/rates-fy2026.pdf | 151 | 200 |   | google.com |
| /events/open-house-2023.html | 22 | 404 |   | www.fallsbasinwater.org |

## link-crawl\_2026-06-11.csv

[Open the file](inputs/link-crawl_2026-06-11.csv) · CSV table, 233 KB

| Source page | Link URL | Anchor or alt text | Type | Status code | Status | Redirects to | Final status code | Page title at destination | Response ms | Checked |
|---|---|---|---|---|---|---|---|---|---|---|
| https://www.fallsbasinwater.org/ | tel:+15025550100 | 502-555-0100 | Hyperlink |   | Not checked |   |   |   |   |   |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/contact.html | Contact | Hyperlink | 200 | OK |   |   | Contact us \| Falls Basin Water | 596 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/es/ | Español | Hyperlink | 200 | OK |   |   | Agua segura, todos los días \| Falls Basin Water | 398 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://fallsbasin.paystream-ebill.com/login | Pay my bill | Hyperlink | 200 | OK |   |   | Sign in \| PayStream | 684 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/ | Falls Basin Water Authority home | Hyperlink | 200 | OK |   |   | Safe water, every day \| Falls Basin Water | 178 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/ | Billing | Hyperlink | 200 | OK |   |   | Billing and payments \| Falls Basin Water | 681 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/service/start-stop.html | Start or stop service | Hyperlink | 200 | OK |   |   | Start or stop service \| Falls Basin Water | 387 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/service/outages.html | Outages | Hyperlink | 200 | OK |   |   | Outages and planned work \| Falls Basin Water | 610 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/water-quality/ | Water quality | Hyperlink | 200 | OK |   |   | Water quality \| Falls Basin Water | 80 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/business/ | Business | Hyperlink | 200 | OK |   |   | Business customers \| Falls Basin Water | 673 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/about/ | About | Hyperlink | 200 | OK |   |   | About us \| Falls Basin Water | 512 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/news/ | News | Hyperlink | 200 | OK |   |   | News \| Falls Basin Water | 233 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://fallsbasin.paystream-ebill.com/login | Pay in PayStream | Hyperlink | 200 | OK |   |   | Sign in \| PayStream | 540 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/service/report-a-leak.html | Report a leak | Hyperlink | 200 | OK |   |   | Report a leak \| Falls Basin Water | 613 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/service/outages.html | Check an outage | Hyperlink | 200 | OK |   |   | Outages and planned work \| Falls Basin Water | 605 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/news/2026-05-20-new-customer-portal.html | Read the announcement | Hyperlink | 200 | OK |   |   | New customer portal coming this summer \| Falls Basin Water | 683 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/ways-to-pay.html | See all the ways to pay | Hyperlink | 200 | OK |   |   | Ways to pay \| Falls Basin Water | 665 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/understand-your-bill.html | How to read your bill | Hyperlink | 200 | OK |   |   | How to read your bill \| Falls Basin Water | 208 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/bill-calculator.html | Bill calculator | Hyperlink | 200 | OK |   |   | Bill calculator \| Falls Basin Water | 267 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/faq.html#account-number | Find my account number | Hyperlink | 200 | OK |   |   | Billing questions and answers \| Falls Basin Water | 872 | 2026-06-11 21:00 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/autopay.html | Set up AutoPay | Hyperlink | 200 | OK |   |   | AutoPay \| Falls Basin Water | 636 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/service/start-stop.html | Moving? Start or stop service | Hyperlink | 200 | OK |   |   | Start or stop service \| Falls Basin Water | 177 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/docs/2024-water-quality-report.pdf | Water quality report (PDF) | Hyperlink | 404 | Not Found |   |   | Page not found \| Falls Basin Water | 130 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/news/2026-06-09-fy27-rates-approved.html | Board approves rates for the year starting July 1 | Hyperlink | 200 | OK |   |   | Board approves rates for the year starting July 1 \| Falls Basin Water | 294 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/news/2026-06-02-chlorine-maintenance.html | Annual switch to free chlorine starts June 8 | Hyperlink | 200 | OK |   |   | Annual switch to free chlorine starts June 8 \| Falls Basin Water | 761 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/news/2026-05-20-new-customer-portal.html | New customer portal coming this summer | Hyperlink | 200 | OK |   |   | New customer portal coming this summer \| Falls Basin Water | 106 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | tel:+15025550140 | 502-555-0140 | Hyperlink |   | Not checked |   |   |   |   |   |
| https://www.fallsbasinwater.org/ | tel:+15025550119 | 502-555-0119 | Hyperlink |   | Not checked |   |   |   |   |   |
| https://www.fallsbasinwater.org/ | https://fallsbasin.paystream-ebill.com/login | Sign in to PayStream | Hyperlink | 200 | OK |   |   | Sign in \| PayStream | 672 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/pay-online.html | How to pay online | Hyperlink | 200 | OK |   |   | Pay online with PayStream \| Falls Basin Water | 95 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/rates.html | Rates | Hyperlink | 200 | OK |   |   | Water, wastewater and stormwater rates \| Falls Basin Water | 43 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/billing/assistance.html | Help paying your bill | Hyperlink | 200 | OK |   |   | Help paying your bill \| Falls Basin Water | 854 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://jobs.fallsbasinwater.org/ | Careers | Hyperlink | 302 | Found | https://jobs.fallsbasinwater.org/search;jsessionid=9F2C41D7A0E84B7C?loc=lou | 200 | Open jobs \| Falls Basin Water Authority | 802 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/about/accessibility.html | Accessibility | Hyperlink | 200 | OK |   |   | Accessibility \| Falls Basin Water | 717 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.linkedin.com/company/falls-basin-water-authority | LinkedIn | Hyperlink | 999 | Request denied |   |   |   | 426 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://x.com/FallsBasinWater | X | Hyperlink | 403 | Forbidden |   |   |   | 545 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/assets/img/logo.png | Falls Basin Water Authority home | Image | 200 | OK |   |   |   | 397 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/ | https://www.fallsbasinwater.org/assets/img/ways-to-pay.png | Pay online at fallsbasin.paystream-ebill.com, by phone at 502-555-0119, or by mail to PO Box 35220, Louisville, KY 40232 | Image | 200 | OK |   |   |   | 737 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/billing/ | tel:+15025550100 | 502-555-0100 | Hyperlink |   | Not checked |   |   |   |   |   |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/contact.html | Contact | Hyperlink | 200 | OK |   |   | Contact us \| Falls Basin Water | 681 | 2026-06-11 21:01 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/es/ | Español | Hyperlink | 200 | OK |   |   | Agua segura, todos los días \| Falls Basin Water | 836 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://fallsbasin.paystream-ebill.com/login | Pay my bill | Hyperlink | 200 | OK |   |   | Sign in \| PayStream | 207 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/ | Falls Basin Water Authority home | Hyperlink | 200 | OK |   |   | Safe water, every day \| Falls Basin Water | 68 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/ | Billing | Hyperlink | 200 | OK |   |   | Billing and payments \| Falls Basin Water | 267 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/service/start-stop.html | Start or stop service | Hyperlink | 200 | OK |   |   | Start or stop service \| Falls Basin Water | 794 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/service/outages.html | Outages | Hyperlink | 200 | OK |   |   | Outages and planned work \| Falls Basin Water | 740 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/water-quality/ | Water quality | Hyperlink | 200 | OK |   |   | Water quality \| Falls Basin Water | 820 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/business/ | Business | Hyperlink | 200 | OK |   |   | Business customers \| Falls Basin Water | 249 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/about/ | About | Hyperlink | 200 | OK |   |   | About us \| Falls Basin Water | 66 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/news/ | News | Hyperlink | 200 | OK |   |   | News \| Falls Basin Water | 289 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://fallsbasin.paystream-ebill.com/login | Sign in to PayStream | Hyperlink | 200 | OK |   |   | Sign in \| PayStream | 320 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/register-paystream.html | Register for PayStream | Hyperlink | 200 | OK |   |   | Register for PayStream \| Falls Basin Water | 885 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/pay-online.html | Paying online, step by step | Hyperlink | 200 | OK |   |   | Pay online with PayStream \| Falls Basin Water | 785 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/paystream-help.html | PayStream help | Hyperlink | 200 | OK |   |   | PayStream help \| Falls Basin Water | 748 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/autopay.html | AutoPay | Hyperlink | 200 | OK |   |   | AutoPay \| Falls Basin Water | 119 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/paperless.html | Paperless billing | Hyperlink | 200 | OK |   |   | Paperless billing \| Falls Basin Water | 208 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://fallsbasin.paystream-ebill.com/statements | Past statements and payment history | Hyperlink | 200 | OK |   |   | Statements \| PayStream | 417 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/understand-your-bill.html | How to read your bill | Hyperlink | 200 | OK |   |   | How to read your bill \| Falls Basin Water | 393 | 2026-06-11 21:02 |
| https://www.fallsbasinwater.org/billing/ | https://www.fallsbasinwater.org/billing/rates.html | Current rates | Hyperlink | 200 | OK |   |   | Water, wastewater and stormwater rates \| Falls Basin Water | 647 | 2026-06-11 21:02 |

… (1,213 more rows in the original file)

## site-export\_2026-06-12.zip

[Open the file](inputs/site-export_2026-06-12.zip) · ZIP archive, 146 KB

```
www/.htaccess  (1,478 bytes)
www/404.html  (2,959 bytes)
www/about/accessibility.html  (3,137 bytes)
www/about/board-minutes-2025-06-10.html  (3,006 bytes)
www/about/board.html  (3,205 bytes)
www/about/careers.html  (2,523 bytes)
www/about/index.html  (3,149 bytes)
www/assets/css/site.css  (2,991 bytes)
www/assets/img/logo.png  (7,672 bytes)
www/assets/img/ways-to-pay.png  (46,488 bytes)
www/assets/js/bill-calc.js  (1,246 bytes)
www/assets/js/site.js  (1,081 bytes)
www/billing/assistance.html  (4,029 bytes)
www/billing/autopay.html  (3,858 bytes)
www/billing/bill-calculator.html  (3,395 bytes)
www/billing/faq.html  (4,867 bytes)
www/billing/index.html  (4,732 bytes)
www/billing/late-and-shutoff.html  (3,755 bytes)
www/billing/leak-adjustment.html  (4,045 bytes)
www/billing/paperless.html  (3,320 bytes)
www/billing/pay-online.html  (3,833 bytes)
www/billing/paystream-help.html  (3,908 bytes)
www/billing/rates-history.html  (3,566 bytes)
www/billing/rates.html  (5,108 bytes)
www/billing/register-paystream.html  (3,361 bytes)
www/billing/understand-your-bill.html  (4,301 bytes)
www/billing/ways-to-pay.html  (4,808 bytes)
www/business/backflow.html  (2,786 bytes)
www/business/builders.html  (3,475 bytes)
www/business/hydrant-meters.html  (4,069 bytes)
www/business/index.html  (3,503 bytes)
www/business/wholesale.html  (3,854 bytes)
www/contact.html  (4,659 bytes)
www/data/alert.json  (939 bytes)
www/docs/2025-water-quality-report.pdf  (2,320 bytes)
www/docs/archive/2024-water-quality-report.pdf  (2,322 bytes)
www/docs/autopay-authorization-form.pdf  (2,239 bytes)
www/docs/carerate-application.pdf  (2,142 bytes)
www/docs/leak-adjustment-form.pdf  (2,164 bytes)
www/docs/rates-fy2026.pdf  (2,469 bytes)
www/es/ayuda-para-pagar.html  (3,427 bytes)
www/es/contacto.html  (3,032 bytes)
www/es/formas-de-pago.html  (3,471 bytes)
www/es/index.html  (3,913 bytes)
www/es/pagar-en-linea.html  (3,170 bytes)
www/es/pago-automatico.html  (3,315 bytes)
www/es/tarifas.html  (3,975 bytes)
www/index.html  (5,754 bytes)
www/news/2023-09-14-open-house.html  (2,576 bytes)
www/news/2024-02-06-paystream-text-reminders.html  (2,648 bytes)
www/news/2024-06-18-fy25-rates-approved.html  (2,530 bytes)
www/news/2024-10-03-service-line-inventory.html  (2,561 bytes)
www/news/2025-03-11-shelby-main.html  (2,567 bytes)
www/news/2025-06-12-fy26-rates-approved.html  (2,565 bytes)
www/news/2025-06-27-water-quality-report.html  (2,591 bytes)
www/news/2025-12-02-winterize.html  (2,995 bytes)
www/news/2026-02-19-derby-neighbor-fund.html  (3,122 bytes)
www/news/2026-05-20-new-customer-portal.html  (3,369 bytes)
www/news/2026-06-02-chlorine-maintenance.html  (3,126 bytes)
www/news/2026-06-09-fy27-rates-approved.html  (3,177 bytes)
www/news/index.html  (4,612 bytes)
www/robots.txt  (84 bytes)
www/service/customer-center.html  (3,590 bytes)
www/service/outages.html  (3,413 bytes)
www/service/report-a-leak.html  (3,625 bytes)
www/service/start-stop.html  (3,638 bytes)
www/sitemap.xml  (6,091 bytes)
www/water-quality/chlorine-maintenance.html  (3,697 bytes)
www/water-quality/index.html  (3,408 bytes)
www/water-quality/lead.html  (3,438 bytes)
```
