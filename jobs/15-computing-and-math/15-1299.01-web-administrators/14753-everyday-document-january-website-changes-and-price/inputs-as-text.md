# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Site\_Change\_Log.xlsx

[Open the file](inputs/Site_Change_Log.xlsx) · Excel workbook, 13 KB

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
| C25-020 | 2025-12-22 | 16:40 | Pages | Content | Store notice for Christmas and New Year | No notice | "Closed Dec 24 through Jan 1. Orders placed online will ship Friday, Jan 2. Merry Christmas from all of us!" Up 12/22 | Holiday closing | Barbara Stone | WR-0186 | Delia Aguilar | Hector Patterson | Looked at it live | Store notice | Turn the store notice off |

… (more columns in the original file)

**Sheet: 2026**

| Change # | Date live | Time live | Area | Type | What changed | Before | After | Why | Requested by | Request # | Approved by | Made by | Tested | Refs | How to undo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Current versions**

| Component | Kind | Version | Last changed | Change # | Notes |
|---|---|---|---|---|---|
| WordPress | Core | 6.9 | 2025-12-10 | C25-018 |   |
| PHP | Server | 8.1 |   |   | Since before this log |
| turnrow-child | Theme | 2.6.3 | 2025-12-11 | C25-019 | Git repo turnrow-child |
| WooCommerce | Plugin | 10.3.6 | 2025-12-02 | C25-017 |   |
| Gravity Forms | Plugin | 2.9.24 | 2025-12-02 | C25-017 | Licence renews in August |
| Yoast SEO | Plugin | 26.6 | 2025-12-02 | C25-017 |   |
| UpdraftPlus | Plugin | 1.25.9 | 2025-12-02 | C25-017 | Second copy, host does the main backups |
| LiteSpeed Cache | Plugin | 7.6.2 | 2025-11-04 | C25-014 |   |
| Redirection | Plugin | 5.5.2 | 2025-09-02 | C25-007 |   |
| Smart Slider 3 | Plugin | 3.5.1.32 |   |   | Homepage slider |
| WP Activity Log | Plugin | 5.5.3 |   |   |   |

## Web\_Requests.xlsx

[Open the file](inputs/Web_Requests.xlsx) · Excel workbook, 8 KB

**Sheet: Requests**

| Request # | Date in | From | Request | Approved by | Approved on | Status | Done | Notes |
|---|---|---|---|---|---|---|---|---|
| WR-0186 | 2025-12-15 | Barbara Stone | Holiday notice on the site please. Closed Dec 24 - Jan 1. | Delia Aguilar | 2025-12-15 | Done | 2026-01-02 | Up 12/22, has to come down first thing 1/2. |
| WR-0187 | 2025-12-16 | Carl Miller | Gearhead photo is the wrong one (shows the 1:1, should be 5:4) |   |   | Done | 2025-12-17 |   |
| WR-0188 | 2025-12-18 | Ingrid Johnson | The sliding pictures on the front page take forever on a phone in the field. Can we just have one good picture and buttons to what people need this time of year? | Delia Aguilar | 2026-01-05 | Done | 2026-01-28 | Staging 1/22, Ingrid looked at it on her phone. Slow part was the slider plugin. Take the plugin off when the new one is live. |
| WR-0189 | 2025-12-29 | Ingrid Johnson | Pre-book page for poly pipe so growers can reserve rolls before March 13. Needs sizes, prices, a form that comes to me. | Delia Aguilar | 2025-12-30 | Done | 2026-01-08 | Ingrid went through it on staging 1/7 (phone table too wide, fixed). Page, form and top strip all went up together. |
| WR-0190 | 2026-01-05 | Hector Patterson | January plugin updates | Standing |   | Done | 2026-01-06 | Staging 1/5: test order, all forms OK. WooCommerce ran a database update. |
| WR-0191 | 2026-01-05 | Clyde Lynch | People order 18 and 22 inch pipe and gearheads thinking UPS is bringing it. Need it to say truck freight BEFORE they pay. | Delia Aguilar | 2026-01-07 | Done | 2026-01-20 | 1/14 up. 1/15 pulled it first thing, the bar covers Proceed to checkout on phones. I had only looked at it on a desktop. 1/19 fixed, checked on iPhone and Android on staging. 1/20 up again, good. |
| WR-0192 | 2026-01-07 | Barbara Stone | Returns page: restocking fee goes from 15% to 20%. Also add that poly pipe that has been unrolled or punched can't come back at all. Old page didn't say anything about that. | Delia Aguilar | 2026-01-08 | Done | 2026-01-09 | Barbara did this one herself. Second save was a comma. Delia read it on the live page after. |
| WR-0193 | 2026-01-08 | Carl Miller | Nobody calls it lay-flat tubing. Everybody types poly pipe. Can we rename it | Delia Aguilar | 2026-01-12 | Done | 2026-01-13 | Category, its address and the menu. Old address forwards. |
| WR-0194 | 2026-01-09 | Carl Miller | More pictures of the 10 inch surge valve |   |   | Done | 2026-01-12 |   |
| WR-0195 | 2026-01-12 | Clyde Lynch | UPS went up again. Flat rate to 16.95 and free shipping over 350 | Delia Aguilar | 2026-01-15 | Done | 2026-01-16 | Page /shipping/ reworded to match. |
| WR-0196 | 2026-01-13 | Hector Patterson | Move live site off PHP 8.1. It stopped getting security fixes 12/31/25. Go to 8.3. | Delia Aguilar | 2026-01-14 | Done | 2026-01-21 | Staging on 8.3 since 1/19, test order and forms OK, nothing in the error log. |
| WR-0197 | 2026-01-19 | Ingrid Johnson | Row-flow calculator: grower puts in rows, gpm, hole size and it tells him what pipe | Delia Aguilar | 2026-01-20 | In progress |   | First version on staging 1/30. Ingrid to check the numbers before it goes anywhere. |
| WR-0198 | 2026-01-22 | Hector Patterson | Gravity Forms has a security update, not waiting for February | Standing |   | Done | 2026-01-22 | Tried on staging same afternoon. Sent a test quote on live after. |
| WR-0199 | 2026-01-23 | Delia Aguilar | Ice!! Put up that we're closed Sat thru Tues. Orders ship Weds | Delia Aguilar | 2026-01-23 | Done | 2026-01-28 | Up 1/23, down 1/28. |
| WR-0200 | 2026-01-26 | Barbara Stone | 2026 prices on poly pipe and fittings. 38 items, sheet attached to my email. Pipe about 6%, fittings about 4%. Resin went up. | Delia Aguilar | 2026-01-28 | Done | 2026-01-29 | Used the file import instead of by hand. Anybody who pre-booked before the 29th keeps the old price, Ingrid has that list. |
| WR-0201 | 2026-01-28 | Carl Miller | Facebook icon at the bottom goes to the old page |   |   | Open |   |   |
| WR-0202 | 2026-01-29 | Ingrid Johnson | Post about pre-book ending March 13 |   |   | Done | 2026-01-30 | Ingrid posted it. |

## Website\_Handbook.docx

[Open the file](inputs/Website_Handbook.docx) · Word document, 40 KB

Turnrow Irrigation & Pipe, Ruleville, Mississippi  
turnrowirrigation.com

##### Revisions

| **Rev** | **Date**   | **By**           | **What changed**                                   |
|---------|------------|------------------|----------------------------------------------------|
| 1       | 07/02/2025 | Hector Patterson | First version                                      |
| 2       | 08/15/2025 | Hector Patterson | Section 5: new shipping amounts                    |
| 3       | 10/17/2025 | Hector Patterson | Section 3: winter hours. Section 8: rollback steps |
| 4       | 12/11/2025 | Hector Patterson | Section 2: WordPress 6.9                           |

#### 1. What this is for

How we run the website, written so somebody else in the office can do it when the web person is out. If you change how something is done, change the page here the same week and add a line to Revisions.

#### 2. Site facts

| **Item**                | **Detail**                                                                                 |
|-------------------------|--------------------------------------------------------------------------------------------|
| Live site               | turnrowirrigation.com                                                                      |
| Staging (practice copy) | staging.turnrowirrigation.com, same logins as live                                         |
| Admin login             | /wp-admin on either one                                                                    |
| Platform                | WordPress 6.9 with WooCommerce for the store                                               |
| PHP                     | 8.1                                                                                        |
| Theme                   | turnrow-child, kept in Git. Exact version is on the Current versions tab of the change log |
| Product categories      | Lay-Flat Tubing; Fittings & Plugs; Surge Valves; Gearheads & Pumps; Meters                 |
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

Barbara sends the new prices after Delia has approved them. Do it after the counter closes.

1.  Log in to the live site and go to Products \> All Products.

2.  Filter by category (Lay-Flat Tubing, Fittings & Plugs and so on).

3.  Open the first product on the sheet. Under Product data \> General, type the new Regular price.

4.  Click Update.

5.  Tick it off on the sheet and go to the next one. Figure about two minutes each.

6.  When the whole sheet is done, open five of them on the live site and check the price.

7.  Save the new price sheet as a PDF named Turnrow-Price-Sheet-YYYY-MM.pdf, upload it under Media \> Add New, and change the link on the Price Sheet page.

8.  Tell the counter the new prices are up.

#### 5. Shipping, freight and returns

Amounts are set in WooCommerce \> Settings \> Shipping, zone MS / AR / LA / TN. The Shipping & Pickup page has the same numbers typed into the text, so change both at the same time.

| **What**        | **Now**                     |
|-----------------|-----------------------------|
| Flat rate (UPS) | \$14.95                     |
| Free shipping   | Orders of \$250 and up      |
| Yard pickup     | Always free, Ruleville      |
| Returns         | 30 days, 15% restocking fee |

##### Items that go by truck

18 in and 22 in pipe and all gearheads are too big for UPS.

1.  On the product, go to Product data \> Shipping and set Shipping class to Freight.

2.  Type "Ships by truck freight or pick up at the yard" as the first line of the Product short description so the customer sees it.

3.  Click Update.

#### 6. Forms

Forms are built in Gravity Forms. To change who gets the email: Forms \> pick the form \> Settings \> Notifications \> Admin Notification \> Send To Email. Put a comma between addresses. Send yourself a test entry after.

| **Form**        | **ID** | **Where it is** | **Goes to**                                              |
|-----------------|--------|-----------------|----------------------------------------------------------|
| Contact Us      | 1      | /contact/       | office@turnrowirrigation.com                             |
| Request a Quote | 3      | /quote/         | sales@turnrowirrigation.com                              |
| Warranty Claim  | 4      | /warranty/      | office@turnrowirrigation.com, carl@turnrowirrigation.com |

#### 7. Homepage pictures

The rotating pictures at the top of the homepage are a Smart Slider.

1.  Go to Smart Slider in the left menu and open Home Main.

2.  Click Add Slide \> Image and pick the picture. 1600 x 700 works best.

3.  Click the slide to add a heading and a button link.

4.  Drag the slides into order. Keep it to five or fewer.

5.  Click Save, then clear the cache (LiteSpeed icon \> Purge All).

#### 8. Putting theme changes live

Only the web administrator does this, except rolling back, which Barbara can do from the host panel.

1.  Commit the work, then deploy main to staging from the host panel (Deploy \> Staging).

2.  Check it on staging, on a phone as well as a computer. Have whoever asked for it look.

3.  Bump the version in style.css and tag it, for example v2.6.3.

4.  After 5:00, deploy the tag to live (Deploy \> Production).

5.  Clear the cache and check the homepage, one product and the cart.

6.  Put a row in the change log.

##### To roll back

1.  Host panel \> Deploy \> Production \> History.

2.  Pick the tag before the bad one and click Redeploy.

3.  Clear the cache, check the cart, and mark the change log row Rolled back.

#### 9. The change log

Site_Change_Log.xlsx in the Website folder on the office drive. The rules are on its first tab. Anything in sections 3 through 8 gets a row when it goes on the live site.

## activity\_log\_live\_2026-01.csv

[Open the file](inputs/activity_log_live_2026-01.csv) · CSV table, 28 KB

| Event ID | Date | Time | User | Role | Object | Event | Message |
|---|---|---|---|---|---|---|---|
| 40817 | 01/02/2026 | 07:37:03 | hpatterson | Administrator | User | Login | User logged in |
| 40818 | 01/02/2026 | 07:43:06 | bstone | Administrator | User | Login | User logged in |
| 40819 | 01/02/2026 | 08:03:04 | clynch | Shop manager | User | Login | User logged in |
| 40820 | 01/02/2026 | 08:11:42 | hpatterson | Administrator | Setting | Modified | Store notice turned off. Text was: "Closed Dec 24 through Jan 1. Orders placed online will ship Friday, Jan 2. Merry Christmas from all of us!" |
| 40821 | 01/02/2026 | 10:21:00 | clynch | Shop manager | Order | Modified | Changed status of order #6120 from Processing to Completed |
| 40822 | 01/02/2026 | 12:30:22 | clynch | Shop manager | Order | Modified | Changed status of order #6123 from Processing to Completed |
| 40823 | 01/02/2026 | 13:02:06 | clynch | Shop manager | Order | Modified | Changed status of order #6118 from Processing to Completed |
| 40824 | 01/02/2026 | 16:02:21 | clynch | Shop manager | Order | Modified | Changed status of order #6121 from Processing to Completed |
| 40825 | 01/05/2026 | 07:40:17 | hpatterson | Administrator | User | Login | User logged in |
| 40826 | 01/05/2026 | 08:22:33 | bstone | Administrator | User | Login | User logged in |
| 40827 | 01/05/2026 | 08:23:43 | clynch | Shop manager | User | Login | User logged in |
| 40828 | 01/05/2026 | 13:01:15 | clynch | Shop manager | Order | Modified | Changed status of order #6131 from Processing to Completed |
| 40829 | 01/05/2026 | 13:30:01 | clynch | Shop manager | Order | Modified | Changed status of order #6127 from Processing to Completed |
| 40830 | 01/05/2026 | 13:48:57 | clynch | Shop manager | Order | Modified | Changed status of order #6126 from Processing to Completed |
| 40831 | 01/05/2026 | 16:02:26 | clynch | Shop manager | Order | Modified | Changed status of order #6128 from Processing to Completed |
| 40832 | 01/06/2026 | 07:37:18 | hpatterson | Administrator | User | Login | User logged in |
| 40833 | 01/06/2026 | 07:38:19 | bstone | Administrator | User | Login | User logged in |
| 40834 | 01/06/2026 | 08:49:56 | cmiller | Shop manager | User | Login | User logged in |
| 40835 | 01/06/2026 | 08:55:09 | clynch | Shop manager | User | Login | User logged in |
| 40836 | 01/06/2026 | 09:56:16 | clynch | Shop manager | Order | Modified | Changed status of order #6133 from Processing to Completed |
| 40837 | 01/06/2026 | 10:04:33 | clynch | Shop manager | Order | Modified | Changed status of order #6132 from Processing to Completed |
| 40838 | 01/06/2026 | 18:17:05 | hpatterson | Administrator | Plugin | Updated | Updated plugin WooCommerce from version 10.3.6 to 10.4.3 |
| 40839 | 01/06/2026 | 18:20:22 | hpatterson | Administrator | Database | Modified | WooCommerce database update completed |
| 40840 | 01/06/2026 | 18:23:48 | hpatterson | Administrator | Plugin | Updated | Updated plugin Yoast SEO from version 26.6 to 26.7 |
| 40841 | 01/06/2026 | 18:26:31 | hpatterson | Administrator | Plugin | Updated | Updated plugin UpdraftPlus from version 1.25.9 to 1.26.1 |
| 40842 | 01/06/2026 | 18:28:10 | hpatterson | Administrator | Plugin | Updated | Updated plugin LiteSpeed Cache from version 7.6.2 to 7.7 |
| 40843 | 01/06/2026 | 18:30:57 | hpatterson | Administrator | Plugin | Updated | Updated plugin WP Activity Log from version 5.5.3 to 5.5.4 |
| 40844 | 01/07/2026 | 07:38:22 | hpatterson | Administrator | User | Login | User logged in |
| 40845 | 01/07/2026 | 08:04:53 | bstone | Administrator | User | Login | User logged in |
| 40846 | 01/07/2026 | 08:54:59 | clynch | Shop manager | User | Login | User logged in |
| 40847 | 01/07/2026 | 11:02:16 | hpatterson | Administrator | Form | Created | Created form "Poly Pipe Pre-Book" (ID 6) |
| 40848 | 01/07/2026 | 11:09:33 | hpatterson | Administrator | Form | Modified | Form "Poly Pipe Pre-Book" (ID 6): notification "Admin Notification" Send To set to ingrid@turnrowirrigation.com, CC sales@turnrowirrigation.com |
| 40849 | 01/07/2026 | 11:59:08 | clynch | Shop manager | Order | Modified | Changed status of order #6137 from Processing to Completed |
| 40850 | 01/07/2026 | 12:42:25 | cmiller | Shop manager | Product | Modified | Changed stock quantity of product Gearhead 60 HP 1:1 (SKU GH-60-11) from 8 to 14 |
| 40851 | 01/07/2026 | 14:00:48 | clynch | Shop manager | Order | Modified | Changed status of order #6134 from Processing to Completed |
| 40852 | 01/07/2026 | 15:47:41 | clynch | Shop manager | Order | Modified | Changed status of order #6138 from Processing to Completed |
| 40853 | 01/08/2026 | 07:41:33 | bstone | Administrator | User | Login | User logged in |
| 40854 | 01/08/2026 | 07:41:45 | hpatterson | Administrator | User | Login | User logged in |
| 40855 | 01/08/2026 | 08:02:11 | daguilar | Administrator | User | Login | User logged in |
| 40856 | 01/08/2026 | 08:40:32 | cmiller | Shop manager | User | Login | User logged in |
| 40857 | 01/08/2026 | 08:44:36 | clynch | Shop manager | User | Login | User logged in |
| 40858 | 01/08/2026 | 10:05:37 | clynch | Shop manager | Order | Modified | Changed status of order #6139 from Processing to Completed |
| 40859 | 01/08/2026 | 11:41:29 | cmiller | Shop manager | Product | Modified | Changed stock quantity of product Gearhead 60 HP 1:1 (SKU GH-60-11) from 6 to 16 |
| 40860 | 01/08/2026 | 13:40:27 | hpatterson | Administrator | Page | Created | Created page "Pre-Book Your Poly Pipe" (draft) |
| 40861 | 01/08/2026 | 18:46:12 | hpatterson | Administrator | Page | Published | Published page "Pre-Book Your Poly Pipe" URL /pre-book/ |
| 40862 | 01/09/2026 | 07:42:11 | hpatterson | Administrator | User | Login | User logged in |
| 40863 | 01/09/2026 | 08:00:27 | clynch | Shop manager | User | Login | User logged in |
| 40864 | 01/09/2026 | 08:20:48 | bstone | Administrator | User | Login | User logged in |
| 40865 | 01/09/2026 | 10:21:50 | clynch | Shop manager | Order | Modified | Changed status of order #6140 from Processing to Completed |
| 40866 | 01/09/2026 | 10:22:35 | bstone | Administrator | Page | Modified | Modified content of published page "Returns" URL /returns/ |
| 40867 | 01/09/2026 | 10:31:02 | bstone | Administrator | Page | Modified | Modified content of published page "Returns" URL /returns/ |
| 40868 | 01/10/2026 | 07:45:44 | bstone | Administrator | User | Login | User logged in |
| 40869 | 01/10/2026 | 08:09:10 | clynch | Shop manager | User | Login | User logged in |
| 40870 | 01/10/2026 | 09:12:27 | cmiller | Shop manager | User | Login | User logged in |
| 40871 | 01/10/2026 | 10:22:12 | clynch | Shop manager | Order | Modified | Changed status of order #6142 from Processing to Completed |
| 40872 | 01/10/2026 | 11:07:46 | cmiller | Shop manager | Product | Modified | Changed stock quantity of product Gearhead 60 HP 1:1 (SKU GH-60-11) from 7 to 6 |
| 40873 | 01/10/2026 | 14:51:47 | clynch | Shop manager | Order | Modified | Changed status of order #6141 from Processing to Completed |
| 40874 | 01/12/2026 | 07:37:03 | bstone | Administrator | User | Login | User logged in |
| 40875 | 01/12/2026 | 07:37:28 | hpatterson | Administrator | User | Login | User logged in |

… (175 more rows in the original file)

## git\_log\_turnrow-child\_2026-01.txt

[Open the file](inputs/git_log_turnrow-child_2026-01.txt) · text, 6 KB

```
$ git log --all --stat --decorate --date=iso --since=2026-01-01 --until=2026-02-01
# repo: turnrow-child (live theme)   run 2026-01-30 by hpatterson

commit 0954ad72ecc5cd8a7db4b44c768cf906f8aad0b7 (origin/feature/rowflow, tag: v2.9.0-rc1)
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-30 10:50:44 -0600

    Release 2.9.0-rc1 for staging (WR-0197)

    Ingrid still has to check the gpm numbers.

 assets/js/rowflow.js | 30 +++++++++++++++++++-----------
 style.css            |  2 +-
 2 files changed, 20 insertions(+), 12 deletions(-)

commit dd8cbdf84ea4292904ca391ba859dbeeefeeef77
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-29 11:34:19 -0600

    Row-flow calculator, first pass (WR-0197)

 assets/js/rowflow.js      | 142 ++++++++++++++++++++++++++++++++++++++++++++++++
 inc/rowflow-shortcode.php |  38 ++++++++++++
 2 files changed, 180 insertions(+)

commit b4673b6481d2f3ddd32e47562f74a235fd6e32c3 (HEAD -> main, tag: v2.8.0, origin/main)
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-28 14:12:55 -0600

    Release 2.8.0

    Last Smart Slider shortcode is gone, plugin can come off once this is live.

 CHANGELOG.md   | 6 ++++++
 front-page.php | 2 --
 style.css      | 2 +-
 3 files changed, 7 insertions(+), 3 deletions(-)

commit 7bf8c7813c5018dec1ba98df8ac62c8aad559e9a
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-22 13:26:02 -0600

    Home: four season tiles under the hero (WR-0188)

    Tiles come from the menu called Season Tiles (Appearance > Menus). Shows the
    first four items, picture is the category thumbnail.

 assets/css/home.css  | 28 +++++++++++++++++++++++++
 front-page.php       |  3 ++
 functions.php        |  2 +
 inc/season-tiles.php | 52 ++++++++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 85 insertions(+)

commit fc9544cbb8ec1f86d4c642334dbc78384d792602
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-22 09:41:30 -0600

    Home: still photo in place of slider (WR-0188)

    Appearance > Customize > Homepage Hero: Photo, Headline, Button text,
    Button link. Photo should be 1600 x 700 JPG, under 300 KB.

 assets/css/home.css     | 53 ++++++++++++++++++++++++++-------
 front-page.php          | 36 ++++++++++++++---------
 functions.php           |  1 +
 inc/customizer-hero.php | 73 ++++++++++++++++++++++++++++++++++++++++++++++++
 4 files changed, 137 insertions(+), 26 deletions(-)

commit db134ef1c861043782aaa77eaa2b6a41bb803ae0 (tag: v2.7.2)
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-20 15:55:27 -0600

    Release 2.7.2

 CHANGELOG.md | 5 +++++
 style.css    | 2 +-
 2 files changed, 6 insertions(+), 1 deletion(-)

commit c742e7f84c6c380f2c4dcb147cf7bd403eaf1548
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-19 10:08:46 -0600

    Freight notice: take it off the fixed bar, put it above cart totals (WR-0191)

    On phones the bar sat on top of the Proceed to checkout button. Now it is a
    plain box in the page. Product page part is unchanged.

 assets/css/freight.css | 27 +++++++++------------------
 inc/freight-notice.php | 21 ++++++++++++---------
 2 files changed, 21 insertions(+), 27 deletions(-)

commit 9c36344f48782ecd64df982d635e92f732447b62
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-15 09:20:12 -0600

    README: how to redeploy an old tag from the host panel

 README.md | 13 +++++++++++--
 1 file changed, 11 insertions(+), 2 deletions(-)

commit c9775aeb15552035ba3efd64f8943af8a02b580c (tag: v2.7.1)
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-14 16:40:05 -0600

    Release 2.7.1

 CHANGELOG.md | 4 ++++
 style.css    | 2 +-
 2 files changed, 5 insertions(+), 1 deletion(-)

commit f8fbc2aaa077628424e58c9c67028ded1dd0fe88
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-13 11:15:33 -0600

    Freight notice on product page and cart (WR-0191)

    Anything in the Freight shipping class shows "Ships by truck freight or
    pick up at the yard - we will call you with a freight quote." On the cart it
    sits in a bar fixed to the bottom of the screen.

 assets/css/freight.css | 26 ++++++++++++++++++++++++++
 functions.php          |  2 ++
 inc/freight-notice.php | 47 +++++++++++++++++++++++++++++++++++++++++++++++
 3 files changed, 75 insertions(+)

commit 4624a258b485ad54e0b6bc6e454156b384fd02b1 (tag: v2.7.0)
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-08 16:02:18 -0600

    Release 2.7.0

 CHANGELOG.md | 6 ++++++
 style.css    | 2 +-
 2 files changed, 7 insertions(+), 1 deletion(-)

commit fa8720be0ce778ca27b287578e39b9159d357692
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-07 15:30:40 -0600

    Pre-book: table scrolls sideways on phones (WR-0189)

    Ingrid's notes from staging.

 assets/css/prebook.css | 22 +++++++++++++++++-----
 1 file changed, 17 insertions(+), 5 deletions(-)

commit 71e17447bda2348f370bd295e85e884e8319d89c
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-06 10:47:09 -0600

    Pre-book: strip across top of pipe category + header link (WR-0189)

    Strip and header link switch themselves off after 2026-03-13.

 assets/css/prebook.css | 34 ++++++++++++++++++++++++++++++++++
 header.php             |  7 ++++++-
 inc/prebook-strip.php  | 29 +++++++++++++++++++++++++++++
 3 files changed, 69 insertions(+), 1 deletion(-)

commit f2c93f40918510b2b1e4e600cf2443656438b528
Author: Hector Patterson <hector@turnrowirrigation.com>
Date:   2026-01-05 14:22:51 -0600

    Pre-book: page template and price table (WR-0189)

    New template page-prebook.php. The table lists poly pipe by SKU and reads
    the price straight off the WooCommerce product, so there are no prices
    typed into the page.

 functions.php         |  3 +
 inc/prebook-table.php | 88 ++++++++++++++++++++++++++++++++++++++++++++++++
 page-prebook.php      | 61 +++++++++++++++++++++++++++++++++
 3 files changed, 152 insertions(+)
```

## hector\_notes\_0130.txt

[Open the file](inputs/hector_notes_0130.txt) · text, 4 KB

```
Notes for whoever has the website next
Hector, Fri Jan 30 2026

I got behind on the change log. Everything you need for January ought to be
in the exports: git log, host events, the activity log off the live site, and
the request list. Activity log is Central time. The host's is UTC, that's
just how they export it. Price import on the 29th was the last thing I put on
the live site. The row-flow calculator is on staging only.

PRICES BY FILE (handbook still has the old way, one at a time)

Did it this way for the first time on the 29th. 38 items. The import itself
took about a minute, by hand it would have been over an hour.

Getting the file:
- Products > All Products > Export. Columns: SKU, Name, Regular price. Product
  types: Simple. Category: do one export with everything or pick one, either
  works. You get wc-product-export-(date and a long number).csv
- SAVE THAT FILE AND DON'T TOUCH IT. That is your undo. I put it in
  Website\Price updates\ on the office drive, in a folder with the date. The
  one from the 29th is in there.
- Work on a copy. Name it price_update_YYYY-MM-DD.csv. Take out the rows that
  aren't changing, put the new prices in. Numbers only in the price column, no
  dollar signs or commas. Never leave a price blank, a blank wipes the price
  and then nobody can buy it.

What bit me: the two bags of hole plugs, 004410 and 004412. I double-clicked
the csv and Excel ate the zeros, so they went in as 4410 and 4412, and
WooCommerce said 2 skipped. 36 updated, 2 skipped. I fixed those two by hand
a few minutes later. What you want to do is open a blank workbook, Data >
From Text/CSV, and Transform Data and make SKU a Text column. Then save as
CSV UTF-8. Don't open it again by double-clicking after that.

Import:
- Products > All Products > Import. Choose file. TICK "Update existing
  products that match by ID or SKU will be updated". If you don't tick it, it
  thinks they're new products.
- Next screen is column mapping. SKU to SKU, Regular price to Regular price.
  Name set to Do not import, it's only in there so a person can read it.
- Run the importer. Updated should be the number of rows on your sheet and
  skipped should be 0. There's a View import log link for what got skipped.
- Then LiteSpeed > Purge All or people see old prices.

I did not run it on staging first and should have, it would have caught the
plugs. Host panel > Staging > Copy from live > DATABASE ONLY (about 10 min),
then import there. Don't pick "files and database", that would wipe out the
calculator.

Before the live one, start a backup in the host panel (Backups > Back up now).
That's for if everything goes wrong. If it is only bad prices, import the
saved export file back in with the same settings. Don't restore the backup for
prices, you'd lose any orders that came in since.

After 5 when the counter's closed. Delia has to have said yes to the actual
sheet, in writing, an email is fine.

Check: five items on the live site in a private window, some pipe and some
fittings, put one in the cart. Look at /pre-book/ too, the table there gets
its prices from the products so it should have moved on its own. I checked
five this time plus the pre-book page, all fine.

It only touches Regular price. If something is on sale the sale price stays
put, so look for that first. None of this batch was on sale.

PDF price sheet is same as before, new file, change the link on the page. I
leave the old PDFs in Media. Purge again after. Tell the counter.

For just a few items, say five or less, I'd still do it by hand.

OTHER JANUARY THINGS THAT AREN'T WRITTEN DOWN ANYWHERE

- 1/12 quote form. Carl asked me at the counter so there's no request number.
  Quotes were sitting in the sales inbox while Ingrid was on the road. Delia
  said OK the same day. Sent a test, sales@ and Carl both got it.
- 1/13 category rename was done straight on live. Clicked the old address and
  it forwards.
- 1/16 shipping, tried a cart at $340 (charged 16.95) and one at $360 (free).
- Freight notice goes by the Freight shipping class. Nobody has to type the
  truck line into the product anymore, and I took the old typed lines out.
- 1/28 homepage. Photo and words are in the Customizer now, tiles are a menu.
  Sizes are in the commit message. Looked at it on my phone after.
- Smart Slider is gone for good. If you ever had to go back to 2.7.2 you'd
  need to put the plugin back too or there's a hole at the top of the page.
```

## host\_events\_2026-01.csv

[Open the file](inputs/host_events_2026-01.csv) · CSV table, 5 KB

| timestamp\_utc | environment | event | detail | actor | result |
|---|---|---|---|---|---|
| 2026-01-01T08:13:45Z | production | backup.nightly | bk-20260101-N | system | ok |
| 2026-01-02T08:04:27Z | production | backup.nightly | bk-20260102-N | system | ok |
| 2026-01-02T14:16:20Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-03T08:12:15Z | production | backup.nightly | bk-20260103-N | system | ok |
| 2026-01-04T08:04:30Z | production | backup.nightly | bk-20260104-N | system | ok |
| 2026-01-05T08:08:22Z | production | backup.nightly | bk-20260105-N | system | ok |
| 2026-01-05T15:05:12Z | staging | sync.from\_production | database only | hpatterson | ok |
| 2026-01-05T20:31:02Z | staging | deploy | theme turnrow-child main (f2c93f4) | hpatterson | ok |
| 2026-01-06T08:11:15Z | production | backup.nightly | bk-20260106-N | system | ok |
| 2026-01-06T16:52:44Z | staging | deploy | theme turnrow-child main (71e1744) | hpatterson | ok |
| 2026-01-07T00:09:37Z | production | backup.manual | bk-20260106-M1 (before plugin updates) | hpatterson | ok |
| 2026-01-07T00:36:15Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-07T08:10:17Z | production | backup.nightly | bk-20260107-N | system | ok |
| 2026-01-07T21:36:21Z | staging | deploy | theme turnrow-child main (fa8720b) | hpatterson | ok |
| 2026-01-08T08:01:58Z | production | backup.nightly | bk-20260108-N | system | ok |
| 2026-01-09T00:41:08Z | production | deploy | theme turnrow-child v2.7.0 (4624a25) | hpatterson | ok |
| 2026-01-09T00:49:52Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-09T08:03:10Z | production | backup.nightly | bk-20260109-N | system | ok |
| 2026-01-10T08:14:14Z | production | backup.nightly | bk-20260110-N | system | ok |
| 2026-01-11T08:14:02Z | production | backup.nightly | bk-20260111-N | system | ok |
| 2026-01-12T08:09:08Z | production | backup.nightly | bk-20260112-N | system | ok |
| 2026-01-13T08:01:42Z | production | backup.nightly | bk-20260113-N | system | ok |
| 2026-01-13T16:19:30Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-13T17:22:17Z | staging | deploy | theme turnrow-child main (f8fbc2a) | hpatterson | ok |
| 2026-01-14T08:13:27Z | production | backup.nightly | bk-20260114-N | system | ok |
| 2026-01-15T00:14:26Z | production | deploy | theme turnrow-child v2.7.1 (c9775ae) | hpatterson | ok |
| 2026-01-15T00:16:03Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-15T08:12:39Z | production | backup.nightly | bk-20260115-N | system | ok |
| 2026-01-15T13:42:39Z | production | deploy.rollback | theme turnrow-child v2.7.0 (4624a25) | hpatterson | ok |
| 2026-01-15T13:44:10Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-16T08:11:38Z | production | backup.nightly | bk-20260116-N | system | ok |
| 2026-01-16T17:32:48Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-17T08:09:34Z | production | backup.nightly | bk-20260117-N | system | ok |
| 2026-01-18T04:40:11Z | production | ssl.renew | turnrowirrigation.com, www (auto) | system | ok |
| 2026-01-18T08:03:55Z | production | backup.nightly | bk-20260118-N | system | ok |
| 2026-01-19T08:11:50Z | production | backup.nightly | bk-20260119-N | system | ok |
| 2026-01-19T16:15:22Z | staging | deploy | theme turnrow-child main (c742e7f) | hpatterson | ok |
| 2026-01-19T19:02:55Z | staging | php.version | 8.1 -&gt; 8.3 | hpatterson | ok |
| 2026-01-20T08:08:19Z | production | backup.nightly | bk-20260120-N | system | ok |
| 2026-01-21T00:20:31Z | production | deploy | theme turnrow-child v2.7.2 (db134ef) | hpatterson | ok |
| 2026-01-21T00:22:00Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-21T08:05:08Z | production | backup.nightly | bk-20260121-N | system | ok |
| 2026-01-22T01:18:06Z | production | backup.manual | bk-20260121-M1 (before PHP) | hpatterson | ok |
| 2026-01-22T01:27:43Z | production | php.version | 8.1 -&gt; 8.3 | hpatterson | ok |
| 2026-01-22T01:29:15Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-22T08:13:45Z | production | backup.nightly | bk-20260122-N | system | ok |
| 2026-01-22T19:33:40Z | staging | deploy | theme turnrow-child main (7bf8c78) | hpatterson | ok |
| 2026-01-22T23:26:12Z | production | backup.manual | bk-20260122-M1 (before Gravity Forms) | hpatterson | ok |
| 2026-01-23T08:07:58Z | production | backup.nightly | bk-20260123-N | system | ok |
| 2026-01-23T20:12:20Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-24T08:13:14Z | production | backup.nightly | bk-20260124-N | system | ok |
| 2026-01-25T08:04:26Z | production | backup.nightly | bk-20260125-N | system | ok |
| 2026-01-26T08:14:25Z | production | backup.nightly | bk-20260126-N | system | ok |
| 2026-01-26T09:14:02Z | production | monitor.slow | response over 5 s for 2 min (cleared) | system | ok |
| 2026-01-27T08:12:49Z | production | backup.nightly | bk-20260127-N | system | ok |
| 2026-01-28T08:01:29Z | production | backup.nightly | bk-20260128-N | system | ok |
| 2026-01-28T13:56:31Z | production | cache.purge | all | hpatterson | ok |
| 2026-01-28T20:20:08Z | staging | deploy | theme turnrow-child v2.8.0 (b4673b6) | hpatterson | ok |
| 2026-01-29T00:22:47Z | production | deploy | theme turnrow-child v2.8.0 (b4673b6) | hpatterson | ok |

… (8 more rows in the original file)

## price\_update\_2026-01-29.csv

[Open the file](inputs/price_update_2026-01-29.csv) · CSV table, 2 KB

| SKU | Name | Regular price |
|---|---|---|
| PP10-9-1320 | Poly Pipe 10 in x 9 mil x 1320 ft roll | 210 |
| PP12-9-1320 | Poly Pipe 12 in x 9 mil x 1320 ft roll | 246 |
| PP12-10-1320 | Poly Pipe 12 in x 10 mil x 1320 ft roll | 271 |
| PP12-10-660 | Poly Pipe 12 in x 10 mil x 660 ft roll | 149 |
| PP15-9-1320 | Poly Pipe 15 in x 9 mil x 1320 ft roll | 304 |
| PP15-10-1320 | Poly Pipe 15 in x 10 mil x 1320 ft roll | 335 |
| PP15-10-660 | Poly Pipe 15 in x 10 mil x 660 ft roll | 182 |
| PP16-9-1320 | Poly Pipe 16 in x 9 mil x 1320 ft roll | 322 |
| PP16-10-1320 | Poly Pipe 16 in x 10 mil x 1320 ft roll | 355 |
| PP18-9-1320 | Poly Pipe 18 in x 9 mil x 1320 ft roll | 363 |
| PP18-10-1320 | Poly Pipe 18 in x 10 mil x 1320 ft roll | 401 |
| PP18-10-660 | Poly Pipe 18 in x 10 mil x 660 ft roll | 217 |
| PP22-9-1320 | Poly Pipe 22 in x 9 mil x 1320 ft roll | 444 |
| PP22-10-1320 | Poly Pipe 22 in x 10 mil x 1320 ft roll | 490 |
| 4410 | Hole plugs 3/8 to 1/2 in - bag of 100 | 11.95 |
| 4412 | Hole plugs 5/8 to 3/4 in - bag of 100 | 13.8 |
| FT-PUN-38 | Hole punch 3/8 in | 15.55 |
| FT-PUN-12 | Hole punch 1/2 in | 15.55 |
| FT-PUN-58 | Hole punch 5/8 in | 16.6 |
| FT-PUN-34 | Hole punch 3/4 in | 16.6 |
| FT-CPL-10 | Pipe coupler 10 in | 28.6 |
| FT-CPL-12 | Pipe coupler 12 in | 32.25 |
| FT-CPL-15 | Pipe coupler 15 in | 40.05 |
| FT-CPL-18 | Pipe coupler 18 in | 48.9 |
| FT-TEE-12 | PVC tee 12 in | 122.7 |
| FT-TEE-15 | PVC tee 15 in | 170.55 |
| FT-TEE-18 | PVC tee 18 in | 217.35 |
| FT-ELL-12 | PVC 90 elbow 12 in | 99.85 |
| FT-ELL-15 | PVC 90 elbow 15 in | 136.25 |
| FT-ELL-18 | PVC 90 elbow 18 in | 179.4 |
| FT-ADP-8X12 | Hydrant adapter 8 x 12 in | 77.5 |
| FT-ADP-10X12 | Hydrant adapter 10 x 12 in | 82.15 |
| FT-ADP-10X15 | Hydrant adapter 10 x 15 in | 91.5 |
| FT-CLP-12 | Stainless band clamp 12 in | 10.15 |
| FT-CLP-15 | Stainless band clamp 15 in | 11.4 |
| FT-CLP-18 | Stainless band clamp 18 in | 12.75 |
| FT-TIE-50 | Pipe tie-off straps - pack of 50 | 19.25 |
| FT-TAPE-4 | Poly repair tape 4 in x 180 ft | 22.85 |
