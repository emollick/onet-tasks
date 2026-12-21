# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Site\_Change\_Log.xlsx

[Open the file](output/Site_Change_Log.xlsx) · Excel workbook, 18 KB

**Sheet: How to use**

| Site change log | turnrowirrigation.com. Started July 2025. One tab per year. |
|---|---|
| What goes in | Anything on the live site that changes how it looks or works for customers, what we charge, what we promise (hours, shipping, returns, notices), where form emails go, or what software it runs on. Both code and settings. |
| What stays out | Orders, stock counts, product photos, adding a single new product, blog posts, spelling fixes, logins and user accounts, and the host's own automatic jobs. Staging-only work stays out until it goes live. |
| One row per change | Not one per commit or per click. If one request took several steps, that is one row and the steps go in Refs. Monthly plugin updates done in one sitting are one row with every version listed. |
| Numbering | C + year + number in the order they went live: C25-001, C25-002. Starts over each January (C26-001). Never reuse a number. |
| If it gets pulled | Keep the row and set Status to "Rolled back" and the date. The second try gets its own number and mentions the first. |
| Temporary notices | One row for the whole thing. Status is Open while it is up. When it comes down, add the down date in After and set Status to "Closed" and the date. |
| Date / Time live | Central time, when the first piece of it went live. 24-hour clock. |
| Before / After | The actual values or versions. For big price changes give the count and range and say where the full list is. |
| Approved by | Whoever said yes, normally Delia. Routine software updates have standing approval, write Standing. |
| Tested | Where and what was checked before (or right after) it went live. If it wasn't, say so. |
| Refs | Enough for somebody to find it: theme tag and commit, backup ID, form ID, page address, file name, activity log event. |
| How to undo | What you would actually do, specific to that change. |
| Current versions tab | What is running now. When a row changes a version, update it here too. If something is removed leave the line and put Removed. |

**Sheet: 2025**

| Change # | Date live | Time live | Area | Type | What changed | Before | After | Why | Requested by | Request # | Approved by | Made by | Tested | Refs | How to undo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C25-001 | 2025-07-08 | 18:20 | Plugins | Update | July plugin updates, one sitting | WooCommerce 9.9.5<br>Yoast SEO 25.4<br>UpdraftPlus 1.25.6 | WooCommerce 10.0.2<br>Yoast SEO 25.5<br>UpdraftPlus 1.25.7 | Monthly updates | Hector Patterson | WR-0131 | Standing | Hector Patterson | Staging 7/7: test order, quote form | Backup bk-20250708-M1 | Put the old plugin version back (zip from WordPress.org, or pull that plugin's folder from the backup). Do not restore the whole backup, it loses orders since. |
| C25-002 | 2025-07-15 | 17:50 | Storefront | Code | Phone number in header is tap-to-call on phones | Plain text | tel: link to 662 number | Customers on phones were copying it by hand | Carl Miller | WR-0134 | Delia Aguilar | Hector Patterson | Staging 7/14, iPhone and Android | Theme v2.4.1 (16d4afa) | Redeploy v2.4.0 |
| C25-003 | 2025-07-23 | 11:05 | Pages | Content | Yard hours on Contact page and footer | Mon-Fri 7-5, Sat 7-12 | Mon-Fri 7-5, Sat closed after July | End of irrigation season | Delia Aguilar | WR-0137 | Delia Aguilar | Barbara Stone | Read over by Delia | Page: Contact; footer widget | Put the old hours back in both places |
| C25-004 | 2025-08-05 | 18:12 | Plugins | Update | August plugin updates, one sitting | WooCommerce 10.0.2<br>Gravity Forms 2.9.12<br>Yoast SEO 25.5 | WooCommerce 10.0.4<br>Gravity Forms 2.9.14<br>Yoast SEO 25.6 | Monthly updates | Hector Patterson | WR-0141 | Standing | Hector Patterson | Staging 8/4: test order, all forms | Backup bk-20250805-M1 | Put the old plugin versions back |
| C25-005 | 2025-08-14 | 11:40 | Shipping | Setting | Free shipping minimum and flat rate went up; Shipping &amp; Pickup page reworded same day | Free over \$200<br>Flat rate \$12.95 | Free over \$250<br>Flat rate \$14.95 | UPS increase | Clyde Lynch | WR-0143 | Delia Aguilar | Hector Patterson | Test carts at \$245 and \$255 on live | Zone MS / AR / LA / TN; page /shipping/ | Set both amounts back in the zone and fix the page wording |
| C25-006 | 2025-08-27 | 18:35 | Storefront | Code | Stock status shows on category pages | Only on product page | "In stock at the yard" / "Call for lead time" under each product | Calls asking if it's in stock | Ingrid Johnson | WR-0146 | Delia Aguilar | Hector Patterson | Staging 8/26 | Theme v2.5.0 (d43134c) | Redeploy v2.4.1 |
| C25-007 | 2025-09-02 | 18:15 | Plugins | Update | September plugin updates, one sitting | WooCommerce 10.0.4<br>UpdraftPlus 1.25.7<br>Redirection 5.5.1 | WooCommerce 10.1.2<br>UpdraftPlus 1.25.8<br>Redirection 5.5.2 | Monthly updates | Hector Patterson | WR-0150 | Standing | Hector Patterson | Staging 9/1: test order, quote form | Backup bk-20250902-M1 | Put the old plugin versions back |
| C25-008 | 2025-09-11 | 14:20 | Forms | Setting | Request a Quote form: added required field County | No county asked | Required drop-down, 14 counties + Other | Ingrid sorts quotes by territory | Ingrid Johnson | WR-0153 | Delia Aguilar | Hector Patterson | Test entry on live | Form ID 3 | Delete the County field |
| C25-009 | 2025-09-24 | 18:40 | Storefront | Code | Product pages show spec sheet link above Add to cart | Link at the bottom under Description | Link under the price | Nobody found it at the bottom | Carl Miller | WR-0157 | Delia Aguilar | Hector Patterson | Staging 9/23 | Theme v2.6.0 (15da3da) | Redeploy v2.5.0 |
| C25-010 | 2025-09-29 | 18:10 | Storefront | Code | Spec sheet link, second try (first was C25-009) | Link at the bottom under Description | Link under the price, only when a sheet is attached | C25-009 showed an empty button on products with no sheet | Carl Miller | WR-0157 | Delia Aguilar | Hector Patterson | Staging 9/26, products with and without a sheet | Theme v2.6.1 (2bfbe0b) | Redeploy v2.5.0 |
| C25-011 | 2025-10-07 | 18:22 | Plugins | Update | October plugin updates, one sitting | WooCommerce 10.1.2<br>Gravity Forms 2.9.14<br>LiteSpeed Cache 7.4 | WooCommerce 10.2.2<br>Gravity Forms 2.9.19<br>LiteSpeed Cache 7.5 | Monthly updates | Hector Patterson | WR-0161 | Standing | Hector Patterson | Staging 10/6: test order, all forms | Backup bk-20251007-M1 | Put the old plugin versions back |
| C25-012 | 2025-10-16 | 09:30 | Pages | Content | Yard hours to winter hours, Contact page and footer | Mon-Fri 7-5 | Mon-Fri 7:30-4:30 | Winter hours | Delia Aguilar | WR-0164 | Delia Aguilar | Barbara Stone | Read over by Delia | Page: Contact; footer widget | Put the old hours back in both places |
| C25-013 | 2025-10-22 | 17:45 | Prices | Price | Gearheads, 11 items, changed by hand | See price sheet 2025-03 | Up about 5%. See price sheet 2025-10 | Manufacturer increase | Barbara Stone | WR-0166 | Delia Aguilar | Barbara Stone | Hector checked 3 on live | Turnrow-Price-Sheet-2025-10.pdf | Type the old prices back in from price sheet 2025-03 |
| C25-014 | 2025-11-04 | 18:18 | Plugins | Update | November plugin updates, one sitting | WooCommerce 10.2.2<br>Yoast SEO 25.6<br>LiteSpeed Cache 7.5 | WooCommerce 10.3.4<br>Yoast SEO 26.3<br>LiteSpeed Cache 7.6.2 | Monthly updates | Hector Patterson | WR-0171 | Standing | Hector Patterson | Staging 11/3: test order, quote form | Backup bk-20251104-M1 | Put the old plugin versions back |
| C25-015 | 2025-11-18 | 18:30 | Storefront | Code | Bigger Add to cart button on phones | 36 px tall | 48 px tall, full width | Hard to hit with gloves on | Clyde Lynch | WR-0175 | Delia Aguilar | Hector Patterson | Staging 11/17, iPhone and Android | Theme v2.6.2 (4037cb5) | Redeploy v2.6.1 |
| C25-016 | 2025-11-25 | 16:05 | Pages | Content | Store notice for Thanksgiving | No notice | "Closed Thu Nov 27 and Fri Nov 28. Online orders ship Monday." Up 11/25, down 12/1 | Holiday closing | Barbara Stone | WR-0177 | Delia Aguilar | Hector Patterson | Looked at it live | Store notice | Turn the store notice off |
| C25-017 | 2025-12-02 | 18:20 | Plugins | Update | December plugin updates, one sitting | WooCommerce 10.3.4<br>Yoast SEO 26.3<br>Gravity Forms 2.9.19<br>UpdraftPlus 1.25.8 | WooCommerce 10.3.6<br>Yoast SEO 26.6<br>Gravity Forms 2.9.24<br>UpdraftPlus 1.25.9 | Monthly updates | Hector Patterson | WR-0180 | Standing | Hector Patterson | Staging 12/1: test order, all forms | Backup bk-20251202-M1 | Put the old plugin versions back |
| C25-018 | 2025-12-10 | 18:45 | Server | Update | WordPress core update | WordPress 6.8.3 | WordPress 6.9 | Current release | Hector Patterson | WR-0182 | Standing | Hector Patterson | Staging 12/4 to 12/10, test order, all forms | Backup bk-20251210-M1 | Reinstall 6.8.3 from the host panel |
| C25-019 | 2025-12-11 | 18:05 | Storefront | Code | Footer: payment logos and current year fixed | Old card logos, 2024 | New logos, year updates itself | Looked out of date | Barbara Stone | WR-0184 | Delia Aguilar | Hector Patterson | Staging 12/10 | Theme v2.6.3 (e8ee413) | Redeploy v2.6.2 |
| C25-020 | 2025-12-22 | 16:40 | Pages | Content | Store notice for Christmas and New Year | No notice | "Closed Dec 24 through Jan 1. Orders placed online will ship Friday, Jan 2. Merry Christmas from all of us!" Up 12/22, down 1/2 | Holiday closing | Barbara Stone | WR-0186 | Delia Aguilar | Hector Patterson | Looked at it live | Store notice | Turn the store notice off |

… (more columns in the original file)

**Sheet: 2026**

| Change # | Date live | Time live | Area | Type | What changed | Before | After | Why | Requested by | Request # | Approved by | Made by | Tested | Refs | How to undo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C26-001 | 2026-01-06 | 18:17 | Plugins | Update | January plugin updates, one sitting. WooCommerce also updated its database | WooCommerce 10.3.6<br>Yoast SEO 26.6<br>UpdraftPlus 1.25.9<br>LiteSpeed Cache 7.6.2<br>WP Activity Log 5.5.3 | WooCommerce 10.4.3<br>Yoast SEO 26.7<br>UpdraftPlus 1.26.1<br>LiteSpeed Cache 7.7<br>WP Activity Log 5.5.4 | Monthly updates | Hector Patterson | WR-0190 | Standing | Hector Patterson | Staging 1/5: test order, all forms | Backup bk-20260106-M1<br>Activity log 40838-40843 | Put the old plugin version back (zip from WordPress.org, or that plugin's folder from the backup). For WooCommerce try 10.3.6 on staging first, its database has been updated. Do not restore the whole backup, it loses orders since. |
| C26-002 | 2026-01-08 | 18:41 | Pages | Code | Pre-book page for poly pipe: page with price table and form, strip across the top of the pipe category, link in the header | No pre-book page, form or strip | Page /pre-book/. Table reads prices straight off the products, none typed in. New form goes to ingrid@, CC sales@. Strip and header link switch themselves off after 3/13/26; the page and form stay until taken down | So growers can reserve rolls before March 13 | Ingrid Johnson | WR-0189 | Delia Aguilar | Hector Patterson | Staging 1/7, Ingrid went through it. Table too wide on phones, fixed on staging same day. No test entry for the form in the log | Theme v2.7.0 (4624a25)<br>Page /pre-book/<br>Form ID 6, Poly Pipe Pre-Book<br>Activity log 40847, 40848, 40861 | Unpublish /pre-book/ and turn off form 6. Take the strip and header link (71e1744) out in a new tag. Do not redeploy v2.6.3, it also drops C26-008 and C26-012 |
| C26-003 | 2026-01-09 | 10:22 | Pages | Content | Returns page: restocking fee went up, and unrolled or punched poly pipe can't come back | 15% restocking fee<br>Nothing said about unrolled or punched pipe | 20% restocking fee<br>Poly pipe that has been unrolled or punched can't be returned | No reason written down for the fee. Old page said nothing about used pipe | Barbara Stone | WR-0192 | Delia Aguilar | Barbara Stone | Not on staging. Delia read it on the live page after | Page /returns/<br>Activity log 40866, 40867 (second save was a comma) | Put 15% back and take out the poly pipe sentence, or restore the version before 1/9 from the page's Revisions |
| C26-004 | 2026-01-12 | 13:48 | Forms | Setting | Request a Quote form: emails go to Carl too | sales@turnrowirrigation.com | sales@turnrowirrigation.com, carl@turnrowirrigation.com | Quotes sat in the sales inbox while Ingrid was on the road | Carl Miller | None, asked at the counter | Delia Aguilar | Hector Patterson | Test entry #1187 on live, sales@ and Carl both got it | Form ID 3, Admin Notification<br>Activity log 40882, 40883 | Take carl@ out of Send To Email |
| C26-005 | 2026-01-13 | 10:06 | Storefront | Setting | Category Lay-Flat Tubing renamed Poly Pipe: the category, its address and the menu item | Lay-Flat Tubing<br>/product-category/lay-flat-tubing/ | Poly Pipe<br>/product-category/poly-pipe/<br>Old address forwards (301) | Customers type poly pipe, nobody says lay-flat | Carl Miller | WR-0193 | Delia Aguilar | Hector Patterson | Not on staging, done straight on live. Clicked the old address after, it forwards | Product category; Redirection; menu Main<br>Activity log 40890-40893 | Delete the redirect first, then put back the name, slug (lay-flat-tubing) and menu item. Add a redirect from /poly-pipe/ to the old address |
| C26-006 | 2026-01-14 | 18:14 | Storefront | Code | Freight notice on product page and cart. Pulled next morning, the cart bar covered Proceed to checkout on phones | Truck freight line typed by hand in the short description | Anything in the Freight shipping class shows "Ships by truck freight or pick up at the yard - we will call you with a freight quote." on the product page, and in a bar fixed to the bottom of the cart | People order 18 and 22 in pipe and gearheads thinking UPS is bringing it | Clyde Lynch | WR-0191 | Delia Aguilar | Hector Patterson | Staging, desktop only. Not looked at on a phone | Theme v2.7.1 (c9775ae)<br>Rolled back 1/15 07:42 to v2.7.0 (4624a25) | Redeploy v2.7.0 (done 1/15). Do not put v2.7.1 back up |
| C26-007 | 2026-01-16 | 11:14 | Shipping | Setting | Free shipping minimum and flat rate went up; Shipping &amp; Pickup page reworded same day | Free over \$250<br>Flat rate \$14.95 | Free over \$350<br>Flat rate \$16.95 | UPS increase | Clyde Lynch | WR-0195 | Delia Aguilar | Hector Patterson | Test carts after the change: \$340 (charged \$16.95) and \$360 (free) | Zone MS / AR / LA / TN; page /shipping/<br>Activity log 40915-40917 | Set both amounts back in the zone and fix the page wording |
| C26-008 | 2026-01-20 | 18:20 | Storefront | Code | Freight notice, second try (first was C26-006). Typed truck lines taken out of 16 products | Truck freight line typed by hand in the short description | Same notice on the product page. On the cart it is a plain box above the totals, not a bar. Typed line gone from 5 pipe and 11 gearheads | C26-006 covered the checkout button on phones | Clyde Lynch | WR-0191 | Delia Aguilar | Hector Patterson | Staging 1/19, iPhone and Android | Theme v2.7.2 (db134ef)<br>Activity log 40938-40953 (lists the 16 products) | Take the notice (f8fbc2a, c742e7f) out in a new tag and type the truck line back into the 16 products. Do not redeploy v2.7.1 (C26-006) or v2.7.0 (also drops C26-012) |
| C26-009 | 2026-01-21 | 19:27 | Server | Update | PHP update | PHP 8.1 | PHP 8.3 | 8.1 stopped getting security fixes 12/31/25 | Hector Patterson | WR-0196 | Delia Aguilar | Hector Patterson | Staging on 8.3 from 1/19: test order, forms, nothing in the error log. No check on live written down | Backup bk-20260121-M1<br>Host event php.version, 01:27 UTC on 1/22 | Set PHP back to 8.1 in the host panel. No restore needed. 8.1 gets no security fixes, so only for as long as it takes |
| C26-010 | 2026-01-22 | 17:31 | Plugins | Update | Gravity Forms security update | Gravity Forms 2.9.24 | Gravity Forms 2.9.26 | Security update, not waiting for February | Hector Patterson | WR-0198 | Standing | Hector Patterson | Staging same afternoon. Test quote on live after, entry #1204 | Backup bk-20260122-M1<br>Activity log 40970, 40971 | Put 2.9.24 back from the Gravity Forms folder in the backup (2.9.24 has the security hole). Do not restore the whole backup, it loses orders since |
| C26-011 | 2026-01-23 | 14:10 | Pages | Content | Store notice for the ice | No notice | "Yard and counter closed Sat Jan 24 through Tue Jan 27 for ice. Orders placed online will ship Wednesday, Jan 28. Stay off the roads." Up 1/23, down 1/28 | Weather closing | Delia Aguilar | WR-0199 | Delia Aguilar | Hector Patterson | No check written down | Store notice<br>Activity log 40980 (up), 40984 (down) | Turn the store notice off |
| C26-012 | 2026-01-28 | 18:22 | Storefront | Code | Homepage: one photo and four season tiles in place of the slider. Smart Slider 3 plugin deleted | Sliding pictures, Smart Slider 3 version 3.5.1.32 | One photo with headline and button, set in the Customizer. Tiles from the Season Tiles menu: Poly Pipe, Fittings &amp; Plugs, Surge Valves, Gearheads &amp; Pumps. Smart Slider 3 removed | Slider took forever to load on phones | Ingrid Johnson | WR-0188 | Delia Aguilar | Hector Patterson | Staging 1/22, Ingrid on her phone. Live after, Hector on his phone | Theme v2.8.0 (b4673b6)<br>Customizer: Homepage Hero<br>Menu: Season Tiles<br>Activity log 40986-40989 | Put Smart Slider 3 back first (3.5.1.32, folder is in backup bk-20260122-M1), check the Home Main slides are there, then redeploy v2.7.2. Without the plugin there is a hole at the top of the page |
| C26-013 | 2026-01-29 | 18:34 | Prices | Price | 2026 prices on poly pipe and fittings, 38 items, by file import. Price sheet PDF changed same night | 14 pipe: \$141.00 to \$462.00<br>24 fittings: \$9.75 to \$209.00<br>Old prices in the export file (see Refs) | 14 pipe: \$149.00 to \$490.00, up about 6%<br>24 fittings: \$10.15 to \$217.35, up about 4%<br>Full list in the price\_update file. Pre-booked before 1/29 keeps the old price, Ingrid has the list | Resin went up | Barbara Stone | WR-0200 | Delia Aguilar | Hector Patterson | Not on staging. Live after: five items and /pre-book/. Import did 36; hole plugs 004410 and 004412 skipped, fixed by hand 18:49 and 18:50 | price\_update\_2026-01-29.csv (the two plugs are missing their zeros in it)<br>wc-product-export-29-1-2026-1769731929114.csv<br>Both in Website\\Price updates<br>Turnrow-Price-Sheet-2026-01.pdf, page /price-sheet/<br>Backup bk-20260129-M1<br>Activity log 40997-41037 | Import the wc-product-export file with the same settings, Purge All, and link the Price Sheet page back to the 2025-10 PDF. Do not restore the backup, it loses orders since |

… (more columns in the original file)

**Sheet: Current versions**

| Component | Kind | Version | Last changed | Change # | Notes |
|---|---|---|---|---|---|
| WordPress | Core | 6.9 | 2025-12-10 | C25-018 |   |
| PHP | Server | 8.3 | 2026-01-21 | C26-009 | Was 8.1 |
| turnrow-child | Theme | 2.8.0 | 2026-01-28 | C26-012 | Git repo turnrow-child |
| WooCommerce | Plugin | 10.4.3 | 2026-01-06 | C26-001 |   |
| Gravity Forms | Plugin | 2.9.26 | 2026-01-22 | C26-010 | Licence renews in August |
| Yoast SEO | Plugin | 26.7 | 2026-01-06 | C26-001 |   |
| UpdraftPlus | Plugin | 1.26.1 | 2026-01-06 | C26-001 | Second copy, host does the main backups |
| LiteSpeed Cache | Plugin | 7.7 | 2026-01-06 | C26-001 |   |
| Redirection | Plugin | 5.5.2 | 2025-09-02 | C25-007 |   |
| Smart Slider 3 | Plugin | Removed | 2026-01-28 | C26-012 | Was 3.5.1.32. Ran the old homepage slider |
| WP Activity Log | Plugin | 5.5.4 | 2026-01-06 | C26-001 |   |

## Website\_Handbook.docx

[Open the file](output/Website_Handbook.docx) · Word document, 44 KB

Turnrow Irrigation & Pipe, Ruleville, Mississippi  
turnrowirrigation.com

##### Revisions

| **Rev** | **Date**   | **By**           | **What changed**                                                                                                                                                                                                                              |
|---------|------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1       | 07/02/2025 | Hector Patterson | First version                                                                                                                                                                                                                                 |
| 2       | 08/15/2025 | Hector Patterson | Section 5: new shipping amounts                                                                                                                                                                                                               |
| 3       | 10/17/2025 | Hector Patterson | Section 3: winter hours. Section 8: rollback steps                                                                                                                                                                                            |
| 4       | 12/11/2025 | Hector Patterson | Section 2: WordPress 6.9                                                                                                                                                                                                                      |
| 5       | 02/03/2026 | Kai Castro       | Section 2: PHP 8.3, Poly Pipe category. Section 4: prices by file. Section 5: new shipping amounts, returns and freight notice. Section 6: quote form, pre-book form. Section 7: new homepage. Section 8: which tags are safe to roll back to |

#### 1. What this is for

How we run the website, written so somebody else in the office can do it when the web person is out. If you change how something is done, change the page here the same week and add a line to Revisions.

#### 2. Site facts

| **Item**                | **Detail**                                                                                 |
|-------------------------|--------------------------------------------------------------------------------------------|
| Live site               | turnrowirrigation.com                                                                      |
| Staging (practice copy) | staging.turnrowirrigation.com, same logins as live                                         |
| Admin login             | /wp-admin on either one                                                                    |
| Platform                | WordPress 6.9 with WooCommerce for the store                                               |
| PHP                     | 8.3                                                                                        |
| Theme                   | turnrow-child, kept in Git. Exact version is on the Current versions tab of the change log |
| Product categories      | Poly Pipe; Fittings & Plugs; Surge Valves; Gearheads & Pumps; Meters                       |
| Backups                 | Host runs one every night, kept 14 days. Backups you start yourself are kept 60 days       |
| Who has Administrator   | Delia, Barbara, web administrator                                                          |
| Host panel login        | Delia, Barbara and the web administrator each have their own                               |

#### 3. Hours and closing notices

Normal hours are typed in two places: the Contact page and the footer (Appearance \> Widgets \> Footer 2). Change both.

For a holiday or weather closing use the store notice, the strip across the bottom of every page:

1.  Go to Appearance \> Customize \> WooCommerce \> Store Notice.

2.  Type the notice. Say which days we are closed and what day online orders will ship.

3.  Tick Enable store notice and click Publish.

4.  Clear the cache: LiteSpeed icon in the top bar \> Purge All.

5.  Look at the site in a private window.

6.  Put a row in the change log. Take the notice down the morning we open and close out the row.

#### 4. Changing prices

We change prices with a file. You export the prices from the site, put the new ones in with Excel, try the file on staging, then import it on the live site. For five items or fewer, do it by hand (end of this section).

The practice run on staging can be any time before. The live part goes **after 5:00, when the counter is closed**. Allow about an hour for it. The step numbers run straight through so the steps can point to each other.

##### Before you start

1.  Get Delia's yes on the actual price sheet, in writing. An email is fine.

2.  See if anything on the sheet is on sale. In Products \> All Products a sale item shows two prices, the old one crossed out. The file only changes the Regular price, so the customer keeps paying the sale price. If you find one, ask Delia what she wants done with it.

3.  If the pre-book page (/pre-book/) is still up and pipe is on the sheet, tell Ingrid the day. The table on that page changes when the products do. In January, growers who had already pre-booked kept the old price, from Ingrid's list.

##### Get the file from the live site

4.  Log in to the live site. Go to Products \> All Products and click Export at the top.

5.  Columns: SKU, Name, Regular price. Product types: Simple. Category: leave it on all of them, or pick one if the whole sheet is in it. Click Generate CSV. You get a file named wc-product-export-(date and a long number).csv.

6.  On the office drive, make a folder with the date in Website\Price updates and move the file there. **Don't open it or change it. That file is your undo.**

##### Make your price file in Excel

**Never open one of these files by double-clicking it.** Excel takes the zeros off the front of the SKU, 004410 turns into 4410, and the site can't find the product. That happened in January to both bags of hole plugs.

7.  Open a blank workbook. Go to Data \> From Text/CSV, pick the export file, and click Transform Data (not Load).

8.  Click the SKU heading, then Home \> Data Type \> Text. If Excel asks, choose **Replace current**. If hole plugs are in your file, check that they say 004410 and 004412.

9.  Click Close & Load. Delete the rows that aren't changing. Leave the three headings and the SKUs alone.

10. Put the new prices in Regular price. Numbers only, like 210 or 15.55: no dollar signs, no commas, rounded to the cent. If Excel shows a dollar sign, set that column's format to General. **Never leave a price blank.** A blank wipes out the price and nobody can buy the item.

11. Count the rows, not counting the headings. It should match the number of items on the approved sheet. Write the number down, you need it in step 20.

12. With the price tab showing, go to File \> Save As and save it in the same folder. Type: CSV UTF-8 (Comma delimited). Name: price_update_YYYY-MM-DD.csv, with the day it goes live. If Excel warns you it can only save one sheet, click OK.

13. Close Excel. To check the file, right-click it and choose Open with \> Notepad. Small fixes can be made right there. It should look like this:

> SKU,Name,Regular price
>
> 004410,Hole plugs 3/8 to 1/2 in - bag of 100,11.95
>
> PP18-10-1320,Poly Pipe 18 in x 10 mil x 1320 ft roll,401

##### Try it on staging

14. Ask the web administrator, and any developer working on the site, if staging is free. The next step writes over the pages, products and settings on staging.

15. In the host panel go to Staging \> Copy from live and pick **Database only**. It takes about 10 minutes. Don't pick Files and database. That wipes out theme work that is only on staging, like the row-flow calculator.

16. Log in at staging.turnrowirrigation.com/wp-admin.

17. Go to Products \> All Products, click Import at the top, and choose your price_update file. **Tick "Update existing products that match by ID or SKU will be updated."** Without it, the site thinks they are new products. Click Continue.

18. On the column mapping screen: SKU goes to SKU, Regular price goes to Regular price, and Name is set to **Do not import**.

19. Click Run the importer and leave the page open until it finishes. 38 items took about a minute.

20. **Updated should be your row count from step 11, and skipped should be 0.** If anything was skipped, click View import log to see which ones. Fix the file and do steps 17 to 20 again until it comes out right.

21. Open a few of the items on staging and check the prices against the sheet. If any are wrong, fix the file and import it again here before you go near the live site.

##### Put it on the live site, after 5:00

22. If your export is from an earlier day, do steps 4 to 6 again and keep the new file too. The newest export is your undo.

23. In the host panel go to Backups \> Back up now. Wait for it to finish and write down the backup name.

24. Log in to the live site. Make sure the address does not say staging. Do steps 17 to 20 there with the same price_update file.

25. Clear the cache: LiteSpeed icon in the top bar \> Purge All. Otherwise people see the old prices.

26. In a private window, check five items against the sheet, some from each kind. Put one in the cart and check the price there. Look at /pre-book/ too if it's up.

##### Finish up

27. Save the new price sheet as a PDF named Turnrow-Price-Sheet-YYYY-MM.pdf. Upload it under Media \> Add New and copy its URL. Then open the Price Sheet page under Pages, change the link to the new URL and click Update. Leave the old PDFs in Media. Purge All again, then click the link in a private window.

28. Tell the counter the new prices are up.

29. Put a row in the change log. Use C26-013 as the pattern: how many items, the old and new price range, the two file names and the backup name.

##### If something goes wrong

| **What you see**                                   | **What to do**                                                                                                                                                                                                                                                                                                                    |
|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A few items were skipped on the live site          | View import log says which ones. Change those by hand (below). Usually the SKU in the file doesn't match the site.                                                                                                                                                                                                                |
| Nothing updated, or it says products were imported | The box in step 17 wasn't ticked. Move any new products it made to Trash, then run it again with the box ticked.                                                                                                                                                                                                                  |
| An item has no price                               | It was blank in the file. Open the product and type the price in.                                                                                                                                                                                                                                                                 |
| The new prices are wrong                           | Do steps 17 to 20 on the live site with the wc-product-export file. That puts the old prices back. Updated will be every item in that file, not just yours. Then Purge All. If the Price Sheet page is already changed, link it back to the old PDF. Don't restore the backup for prices, you lose any orders that came in since. |
| Still the old prices after the import              | Purge All, then look in a new private window.                                                                                                                                                                                                                                                                                     |
| The whole site is broken, not just prices          | That is what the backup from step 23 is for. Restoring it loses any orders since it was made, so call Delia and the web administrator first.                                                                                                                                                                                      |

##### Five items or fewer, by hand

Delia's yes in writing and after 5:00, same as above.

1.  On the live site go to Products \> All Products. Filter by category (Poly Pipe, Fittings & Plugs and so on) and open the product.

2.  Write down the old price. Under Product data \> General, type the new Regular price and click Update.

3.  When they are all done, Purge All and check each one in a private window.

4.  Do steps 27 to 29. In the change log row, list the old and new prices.

#### 5. Shipping, freight and returns

Amounts are set in WooCommerce \> Settings \> Shipping, zone MS / AR / LA / TN. The Shipping & Pickup page has the same numbers typed into the text, so change both at the same time.

| **What**        | **Now**                                                                                  |
|-----------------|------------------------------------------------------------------------------------------|
| Flat rate (UPS) | \$16.95                                                                                  |
| Free shipping   | Orders of \$350 and up                                                                   |
| Yard pickup     | Always free, Ruleville                                                                   |
| Returns         | 30 days, 20% restocking fee. Poly pipe that has been unrolled or punched can't come back |

##### Items that go by truck

18 in and 22 in pipe and all gearheads are too big for UPS. Anything in the Freight shipping class shows this on its own, on the product page and above the cart totals: "Ships by truck freight or pick up at the yard - we will call you with a freight quote." Don't type it into the product.

1.  On the product, go to Product data \> Shipping and set Shipping class to Freight.

2.  Click Update.

3.  Open the product on the live site and make sure the freight notice shows.

#### 6. Forms

Forms are built in Gravity Forms. To change who gets the email: Forms \> pick the form \> Settings \> Notifications \> Admin Notification \> Send To Email. Put a comma between addresses. Send yourself a test entry after.

| **Form**           | **ID** | **Where it is** | **Goes to**                                                  |
|--------------------|--------|-----------------|--------------------------------------------------------------|
| Contact Us         | 1      | /contact/       | office@turnrowirrigation.com                                 |
| Request a Quote    | 3      | /quote/         | sales@turnrowirrigation.com, carl@turnrowirrigation.com      |
| Warranty Claim     | 4      | /warranty/      | office@turnrowirrigation.com, carl@turnrowirrigation.com     |
| Poly Pipe Pre-Book | 6      | /pre-book/      | ingrid@turnrowirrigation.com, CC sales@turnrowirrigation.com |

The pre-book strip on the pipe category and the link in the header turn themselves off after March 13, 2026. The page and the form stay up until somebody takes them down.

#### 7. Homepage photo and tiles

One photo at the top with a headline and a button, and four season tiles under it. Smart Slider is gone as of January 28, 2026.

##### To change the photo or the words

1.  Get the photo ready: JPG, 1600 x 700, under 300 KB. A bigger file makes the page slow on a phone.

2.  Go to Appearance \> Customize \> Homepage Hero. Change the Photo, Headline, Button text and Button link.

3.  Click Publish, then clear the cache (LiteSpeed icon \> Purge All).

4.  Look at it in a private window and on a phone. Put a row in the change log.

##### To change the tiles

The tiles come from a menu called Season Tiles. Right now it has Poly Pipe, Fittings & Plugs, Surge Valves, and Gearheads & Pumps.

1.  Go to Appearance \> Menus and pick Season Tiles.

2.  Add, remove or drag the categories into order. Only the first four show. Click Save Menu.

3.  The picture on a tile is the category's own thumbnail. To change it, go to Products \> Categories, open the category, and change Thumbnail.

4.  Clear the cache, look on a phone, and put a row in the change log.

#### 8. Putting theme changes live

Only the web administrator does this, except rolling back, which Barbara can do from the host panel.

1.  Commit the work, then deploy main to staging from the host panel (Deploy \> Staging).

2.  Check it on staging, on a phone as well as a computer. Have whoever asked for it look.

3.  Bump the version in style.css and tag it, for example v2.8.0.

4.  After 5:00, deploy the tag to live (Deploy \> Production).

5.  Clear the cache and check the homepage, one product and the cart.

6.  Put a row in the change log.

##### To roll back

1.  Host panel \> Deploy \> Production \> History.

2.  Pick the tag before the bad one, check it against the table below, and click Redeploy.

3.  Clear the cache, check the cart, and mark the change log row Rolled back.

Some of the older tags will cause trouble now because of what changed in January:

| **Going back to** | **Know this first**                                                                                                                                                                                                                           |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| v2.8.0            | Fine. This is what was live on February 3, 2026.                                                                                                                                                                                              |
| v2.7.2            | Put the Smart Slider 3 plugin back first (it was 3.5.1.32) or there is a hole at the top of the homepage. The plugin is in backup bk-20260122-M1, which the host keeps until about March 23. Nobody has tried this since the slider came off. |
| v2.7.1            | Don't. On phones its freight bar covers Proceed to checkout.                                                                                                                                                                                  |
| v2.7.0 or older   | Same slider problem as v2.7.2, and the freight notice is gone. The typed truck lines were taken out of the products, so nothing would tell the customer it goes by truck. Anything before v2.7.0 also breaks the pre-book page.               |

#### 9. The change log

Site_Change_Log.xlsx in the Website folder on the office drive. The rules are on its first tab. Anything in sections 3 through 8 gets a row when it goes on the live site.
