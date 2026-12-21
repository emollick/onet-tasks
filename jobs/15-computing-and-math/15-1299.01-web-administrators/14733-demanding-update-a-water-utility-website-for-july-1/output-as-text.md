# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cover-note.docx

[Open the file](output/cover-note.docx) · Word document, 39 KB

Karen, site-july1.zip is ready for Sean to put live as it is. It covers the move to MyAccount, the new rates and the broken links, in English and Spanish. **The most urgent item is the first one below, because it affects the site that is live now.**

#### To decide or do before July 1

| **Sean, now**                  | **The bill insert sends people to a dead page until the push.** Inserts start going out June 22 with fallsbasinwater.org/switch and /cambio, which are not on the live site. Its card AutoPay address, /autopay, still opens PayStream. For now, I suggest pointing /switch and /autopay to the May 20 news item and /cambio to /es/contacto.html, as temporary (302) redirects. That news item also needs fixing on the live site: it says cards will move, and gives June 29 and July 10. |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sophia, Dwight, by June 26** | **PayStream stops taking retail payments June 26 at 5 p.m., but the live site will still send people there until July 1.** I suggest a short notice on the live home and billing pages: pay by mail, in person (cash or check) or at the drop box until July 1 at 8 a.m.                                                                                                                                                                                                                    |
| **Sean**                       | **The push is at 7 a.m. and MyAccount opens at 8.** I suggest pushing at 8, still an hour before the customer email. At 7, the Pay buttons lead nowhere for an hour.                                                                                                                                                                                                                                                                                                                        |
| **Sophia, Legal**              | **Some wording changed after Legal cleared it June 9:** card AutoPay, the dates, the late fee holiday and business card fees. Please have Legal look at /billing/new-account.html and /billing/autopay.html.                                                                                                                                                                                                                                                                                |
| **Sophia**                     | **Translator check.** The AutoPay wording is Carmen’s translated script. I wrote the other new Spanish lines on the seven /es/ pages and in the strip.                                                                                                                                                                                                                                                                                                                                      |
| **Curtis**                     | **Confirm \$85.70 for the typical bill (up from \$79.63, or 7.6 percent).** I worked it out from Resolution 2026-14. I also made the new rate schedule PDF from it, since none was supplied.                                                                                                                                                                                                                                                                                                |
| **Dwight**                     | **Confirm:** the kiosks also open July 1; only hydrant accounts start with 88; AutoPay changes still need three business days; and wholesale and hydrant bills will not carry the MyAccount insert or QR code. Also ask PayStream to put a MyAccount notice on its sign-in page, for customers who bookmarked it.                                                                                                                                                                           |
| **Sean, after the push**       | **Try /switch, /pay?acct=123456789, the quick pay form and the store map.** I tested on a local copy that imitates our redirect rules. I could not test on the real server, MyAccount or Meterline. Keep a copy of the old site in case you need to go back.                                                                                                                                                                                                                                |

#### What I did differently, and why

- **The strip.** It shows one message at a time, and the free chlorine notice runs through July 6. Home dialysis patients need that one, so I kept it. MyAccount runs July 7 to 31, and the home page box covers July 1 to 6. I also cut the text to fit the 140-character limit. If Sophia wants July 1, the chlorine notice has to come down.

- **New page addresses.** They are /billing/new-account.html and /es/cuenta-nueva.html, not the ones Sophia suggested. The locked customer email already links to these.

- **AutoPay, dates and late fees.** The approved copy says cards move and MyAccount opens June 29. Dwight’s thread says cards do not move, it opens July 1, and there are no late fees or shutoffs on bills due June 26 through July 31. I followed the thread.

- **PayStream help stays up.** It was on the take-down list, but wholesale and hydrant customers stay on PayStream until June 30, 2027 and use it. It is now written for them, with a pointer to MyAccount for everyone else. The other three pages are down and redirect.

- **Buttons stay blue.** White on Meterline’s orange has a contrast of 2.5 to 1. The accessibility standard we promise on the site needs 4.5 to 1.

- **The QR code on old bills.** MyAccount rejects any address with an account number in it, and the old number does not work there. So /pay opens our own quick pay form, with a link to look up the new number. Hydrant accounts still go to PayStream.

- **The paper AutoPay form is gone.** The last day to enter one is June 24. Its address now opens the AutoPay page.

- **Rates reach past the rates pages.** I also updated the calculator, sample bill, CareRate savings, leak example, and the activation, backflow and hydrant charges.

- **Two links the crawl marked OK were bad.** The Plumbers Guild address now opens a casino site, and the regional watershed map is gone. I removed both and do not have replacements.

- **Water quality report.** “Latest report” now opens the 2025 report, which was on the server but not linked. Emeka should confirm it is ready to share.

#### What I left alone on purpose

- **Wholesale and hydrant payment details:** PayStream, 502-555-0119 and PO Box 35220.

- **PO Box 35220 for letters and forms.** The new payment box is opened by machine, and anything that is not a check or stub gets shredded.

- **Old news and board minutes.** They are records. I added a dated update to two PayStream news items.

- **Links the crawl flagged that are not broken:** LinkedIn and X block crawlers, and Careers redirects normally. KY Prepares was down that night, so it is worth another look.

- **Dead addresses that only bots or browsers ask for,** such as /wp-login.php and /favicon.ico.

## site-july1.zip

[Open the file](output/site-july1.zip) · ZIP archive, 150 KB

```
www/.htaccess  (3,570 bytes)
www/404.html  (2,973 bytes)
www/about/accessibility.html  (3,134 bytes)
www/about/board-minutes-2025-06-10.html  (2,988 bytes)
www/about/board.html  (3,202 bytes)
www/about/careers.html  (2,505 bytes)
www/about/index.html  (3,146 bytes)
www/assets/css/site.css  (2,991 bytes)
www/assets/img/logo.png  (7,672 bytes)
www/assets/img/ways-to-pay.png  (46,988 bytes)
www/assets/js/bill-calc.js  (1,246 bytes)
www/assets/js/site.js  (1,081 bytes)
www/billing/assistance.html  (4,031 bytes)
www/billing/autopay.html  (4,530 bytes)
www/billing/bill-calculator.html  (3,439 bytes)
www/billing/faq.html  (5,617 bytes)
www/billing/index.html  (5,134 bytes)
www/billing/late-and-shutoff.html  (4,074 bytes)
www/billing/leak-adjustment.html  (4,180 bytes)
www/billing/new-account.html  (6,154 bytes)
www/billing/paperless.html  (3,535 bytes)
www/billing/paystream-help.html  (4,556 bytes)
www/billing/rates-history.html  (3,752 bytes)
www/billing/rates.html  (5,235 bytes)
www/billing/understand-your-bill.html  (4,471 bytes)
www/billing/ways-to-pay.html  (5,198 bytes)
www/business/backflow.html  (2,768 bytes)
www/business/builders.html  (3,434 bytes)
www/business/hydrant-meters.html  (4,402 bytes)
www/business/index.html  (3,573 bytes)
www/business/wholesale.html  (4,203 bytes)
www/contact.html  (4,999 bytes)
www/data/alert.json  (1,512 bytes)
www/docs/2025-water-quality-report.pdf  (2,320 bytes)
www/docs/archive/2024-water-quality-report.pdf  (2,322 bytes)
www/docs/carerate-application.pdf  (2,142 bytes)
www/docs/leak-adjustment-form.pdf  (2,164 bytes)
www/docs/rates-fy2026.pdf  (2,469 bytes)
www/docs/rates-fy2027.pdf  (2,484 bytes)
www/es/ayuda-para-pagar.html  (3,399 bytes)
www/es/contacto.html  (3,217 bytes)
www/es/cuenta-nueva.html  (6,193 bytes)
www/es/formas-de-pago.html  (3,881 bytes)
www/es/index.html  (4,429 bytes)
www/es/pago-automatico.html  (4,104 bytes)
www/es/tarifas.html  (4,096 bytes)
www/index.html  (5,702 bytes)
www/news/2023-09-14-open-house.html  (2,492 bytes)
www/news/2024-02-06-paystream-text-reminders.html  (2,838 bytes)
www/news/2024-06-18-fy25-rates-approved.html  (2,512 bytes)
www/news/2024-10-03-service-line-inventory.html  (2,543 bytes)
www/news/2025-03-11-shelby-main.html  (2,549 bytes)
www/news/2025-06-12-fy26-rates-approved.html  (2,547 bytes)
www/news/2025-06-27-water-quality-report.html  (2,581 bytes)
www/news/2025-12-02-winterize.html  (2,992 bytes)
www/news/2026-02-19-derby-neighbor-fund.html  (3,119 bytes)
www/news/2026-05-20-new-customer-portal.html  (3,884 bytes)
www/news/2026-06-02-chlorine-maintenance.html  (3,123 bytes)
www/news/2026-06-09-fy27-rates-approved.html  (3,174 bytes)
www/news/index.html  (4,609 bytes)
www/robots.txt  (84 bytes)
www/service/customer-center.html  (3,730 bytes)
www/service/outages.html  (3,410 bytes)
www/service/report-a-leak.html  (3,481 bytes)
www/service/start-stop.html  (3,639 bytes)
www/sitemap.xml  (5,973 bytes)
www/water-quality/chlorine-maintenance.html  (3,694 bytes)
www/water-quality/index.html  (3,406 bytes)
www/water-quality/lead.html  (3,318 bytes)
```
