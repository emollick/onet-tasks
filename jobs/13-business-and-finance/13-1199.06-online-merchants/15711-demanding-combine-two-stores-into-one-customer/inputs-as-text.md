# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_RM\_customer\_list\_columns.eml

[Open the file](inputs/RE_RM_customer_list_columns.eml) · email, 3 KB

```
From: Ryan Luna <rluna@fourthchairsupply.com>
To: Alejandra OBrien <aobrien@fourthchairsupply.com>
Cc: Peter Ramos <pramos@fourthchairsupply.com>, Mary Khoury <mkhoury@fourthchairsupply.com>
Date: Fri, 13 Feb 2026 16:52:08 -0500
Subject: R&M customer list, what the columns mean

Hi Alejandra,

Peter has the R&M customer and order exports. I ran the Jamestown web store for nine years, so here is what I remember about the columns before I forget it all.

Customer Name: up to the end of 2018 we typed these last name first. After that the website did it first name first. If a school or shop is in Company, the name is whoever we dealt with there. Plenty of people left Company blank.

Class: R retail, S school, W wholesale. The phone crew picked one. I would not lean on it.

Zip: somebody opened the list in Excel years ago and saved it. You will see what that did to New England.

Phone: one box, so it could be a cell, a home phone or the band room.

Exempt: we put Y when someone told us they were exempt. We did not always get the paper. Whatever paper we had went to Deborah in December and she has it on her register.

Newsletter: Y means they were on the list at some point. Unsubscribes happened in the mail tool and never came back to this column. Peter pulled the mail tool history into the permission log. Our codes there are CKO1, the checkout box before June 12, 2023 (it was already ticked when the page opened), CKO2, the checkout box after that (you had to tick it yourself), and FAIR, people who wrote their email on the sign-up sheet at our festival table.

Text OK: that was "text me about my order" next to the phone box. We never ran any text marketing.

Pts: a point was worth 5 cents with us. Credit Bal is in US dollars, for the Canadian customers too.

Terms and Limit: ours were set separately from yours. Some schools have terms at both stores.

Remarks: whatever the phone crew needed to remember. Nobody has read through it in years.

Since you bought the company itself and not only the website, Deborah says our customer agreements and tax paper came across with it.

There was a lot of overlap between the two stores, mostly around Jamestown and Erie. People also opened a second account with us when they lost a password.

Ryan

Ryan Luna
Marketplace Operations, Fourth Chair Band & Orchestra Supply
(formerly Chadakoin Reed & Mallet, Jamestown NY)
```

## customer\_account\_standards\_v3.2.docx

[Open the file](inputs/customer_account_standards_v3.2.docx) · Word document, 38 KB

*Fourth Chair Band & Orchestra Supply. Version 3.2, January 2026. Kept by Mary Khoury, Customer Service.*

##### 1. Who gets an account

One account per customer. A customer is a person, or an organization that buys in its own name. People in the same household are separate customers, even when they share an address, a phone or an email, because rewards belong to the person who earned them.

A school building that orders for itself has its own account, linked to the district account in parent_customer_no when we have one. Account types: IND (person), EDU (school or district), ORG (nonprofit group such as a community band or parent group), RES (studio, shop or repair business that resells).

Test accounts and junk sign-ups are left behind at any clean-up.

##### 2. When one customer has more than one account

- The Fourth Chair number stays. If there are two Fourth Chair numbers, the lower one stays.

- A customer who only had Reed & Mallet accounts gets 700000 plus the R&M number, so RM-02345 becomes 702345. If there were two R&M accounts, use the lower.

- Take name, email, phone and address from the account with the most recent order (cancelled orders do not count). If neither has an order, take the newer account. Fill any gap from the other account. Keep other working emails in prior_emails.

- If you are not sure two accounts are the same customer, leave them apart and put them on the follow-up list.

##### 3. Rewards and store credit

R&M points were worth five times ours, so one R&M point becomes five Fourth Chair points. Add points and store credit across the accounts being combined. Store credit is money we owe, and Deborah Parker has to be able to trace all of it.

Reward tier is for IND accounts only. It is set by completed orders at both stores from 2/14/2025 through 2/13/2026, before tax and after leaving out cancelled and refunded orders:

| Tier          | Twelve-month spend |
|---------------|--------------------|
| Section       | under \$150        |
| Principal     | \$150 to \$399.99  |
| Concertmaster | \$400 and up       |

##### 4. Terms and credit limits

Net 30 is for EDU, RES and approved ORG accounts. New terms, and any increase to a limit, go through Deborah Parker.

##### 5. Sales tax

We keep a current certificate on file for any customer we do not charge sales tax. Accounts Receivable keeps the register.

##### 6. Marketing permission

The customer's latest clear answer is the one we follow, whichever store or address they gave it through. Marketing permission follows the law where the customer lives. When in doubt, do not send. The permission log is the record; the Y/N columns in the customer exports are only a convenience.

Fourth Chair source codes in the log:

| Code            | Where it came from                                                 |
|-----------------|--------------------------------------------------------------------|
| popup           | Customer typed an email into the home page pop-up                  |
| footer          | Customer typed an email into the footer sign-up                    |
| acct_page       | Customer switched news on in account settings                      |
| checkout_dflt   | News box at checkout, ticked when the page loads (ended 3/14/2023) |
| checkout_tick   | News box at checkout, empty when the page loads (from 3/15/2023)   |
| unsub_link      | Unsubscribe link in an email                                       |
| service_request | Asked customer service to stop                                     |
| keyword_REEDS   | Texted REEDS to our short code; reply explains the marketing texts |
| sms_form        | Text club form, with the marketing wording above the button        |
| order_updates   | Ticked "text me when it ships" at checkout                         |
| keyword_STOP    | Texted STOP                                                        |

##### 7. Erasure

Erased means erased. When we have erased someone at their request, we do not put them back on file from another source. They can come back only by opening an account themselves. Open requests are answered within 45 days. Order and tax records that Accounting has to keep stay with Accounting, outside the customer database.

##### 8. Service notes

Carry over notes that help us look after the customer. Keep them short and kind; customers can ask to see them.

## customer\_load\_template.xlsx

[Open the file](inputs/customer_load_template.xlsx) · Excel workbook, 7 KB

**Sheet: Customers**

| customer\_no | account\_type | parent\_customer\_no | first\_name | last\_name | company | email | phone | other\_phone | address1 | address2 | city | state | postal\_code | country | tax\_exempt\_states |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: Crosswalk**

| store | old\_account | outcome | customer\_no | reason |
|---|---|---|---|---|

**Sheet: Follow-up**

| priority | customer\_no | old\_accounts | what\_we\_found | how\_it\_is\_in\_the\_file\_now | who\_decides | needed\_by |
|---|---|---|---|---|---|---|

## fc\_customers\_2026-02-13.csv

[Open the file](inputs/fc_customers_2026-02-13.csv) · CSV table, 307 KB

| customer\_no | created | type | first\_name | last\_name | company | email | mobile | phone2 | address1 | address2 | city | state | zip | country | reward\_points |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 100214 | 2016-03-01 | IND | Helen | Harrison |   | helenharrison1963@hotmail.example | 814-555-9216 |   | 1616 Barrett St |   | Titusville | PA | 16354 | US | 65 |
| 100215 | 2016-03-01 | IND | Patricia | Hunt |   | hunt.patricia1983@hotmail.example | 814-555-1755 |   | 4471 Baker Ave | Apt 3 | Titusville | PA | 16354 | US | 0 |
| 100218 | 2016-03-01 | IND | Olivia | Gilbert |   | gilbert.olivia1972@hotmail.example | 716-555-5108 |   | 2223 Zimmerly Blvd |   | Jamestown | NY | 14701 | US | 710 |
| 100219 | 2016-03-03 | IND | Frank | Ray |   | frankray1970@gmail.example | 716-555-6348 |   | 1012 Pleasant Ave |   | Buffalo | NY | 14216 | US | 255 |
| 100220 | 2016-03-06 | IND | Brittany | Foster |   | brittany\_foster1999@gmail.example |   |   | 916 Ridge Rd | Apt 2 | Edinboro | PA | 16412 | US | 685 |
| 100223 | 2016-03-11 | IND | Charles | Marshall |   | charles.marshall19@gmail.example | 973-555-8102 |   | 3046 Hemlock Pl |   | Montclair | NJ | 07042 | US | 115 |
| 100224 | 2016-03-14 | IND | Noah | Vasquez |   | noah.vasquez@icloud.example | 716-555-8228 |   | 1076 W 43rd St |   | Lakewood | NY | 14750 | US | 635 |
| 100225 | 2016-03-14 | IND | Benjamin | Watkins |   | watkins.benjamin@gmail.example |   |   | 2323 Franklin St |   | Erie | PA | 16509 | US | 0 |
| 100234 | 2016-03-14 | IND | Ralph | Howell |   | howellr51@yahoo.example | 814-555-6817 |   | 554 Sherman Pl |   | Warren | PA | 16365 | US | 70 |
| 100235 | 2016-03-14 | EDU | Henry | Lombardo | Grand River Bend Local Schools | hlombardo@grandriverbend.org | 440-555-5750 | 440-555-3203 | 2083 Greengarden St |   | Painesville | OH | 44077 | US | 0 |
| 100240 | 2016-03-16 | IND | Bruce | Andrews |   | bruce.andrews1997@hotmail.example | 401-555-8868 |   | 2839 Falconer Rd |   | Cranston | RI | 02920 | US | 0 |
| 100245 | 2016-03-17 | IND | Agnieszka | Owens |   | agnieszkaowens@gmail.example | 716-555-7550 |   | 3749 W 39th St |   | Bemus Point | NY | 14712 | US | 105 |
| 100254 | 2016-03-17 | IND | Gloria | Uht |   | guht@hotmail.example | 804-555-8871 |   | 1912 Park Ln |   | Richmond | VA | 23220 | US | 850 |
| 100257 | 2016-03-19 | IND | Michelle | Bailey |   | mbailey16@gmail.example | 716-555-2650 |   | 2368 School Dr |   | Jamestown | NY | 14701 | US | 0 |
| 100266 | 2016-03-19 | IND | Stanley | Dziedzic |   | dziedzics1981@aol.example | 716-555-2155 |   | 4385 Jefferson Rd |   | Jamestown | NY | 14701 | US | 0 |
| 100268 | 2016-03-20 | ORG | Mark | Campbell | Walnut Creek Band Boosters | walnutcreek.boosters@gmail.example | 814-555-7596 |   | 1806 Raspberry Drive |   | Girard | PA | 16417 | US | 0 |
| 100277 | 2016-03-21 | IND | Kathleen | Wood |   | wood.kathleen51@verizon.example | 814-555-8697 |   | 967 Cascade Rd | Apt 12 | Fairview | PA | 16415 | US | 0 |
| 100286 | 2016-03-21 | IND | Kathleen | Swanson |   | swansonk1968@gmail.example |   |   | 2151 Barrett Rd |   | Lakewood | NY | 14750 | US | 705 |
| 100288 | 2016-03-22 | IND | Larry | Freeman |   | larry.freeman35@verizon.example | 814-555-8304 |   | 248 Chestnut Pl | Apt 2B | Erie | PA | 16505 | US | 0 |
| 100289 | 2016-03-24 | IND | Michelle | Fields |   | m.fields@outlook.example | 716-555-9688 |   | 1271 W 16th St |   | Salamanca | NY | 14779 | US | 280 |
| 100298 | 2016-03-24 | IND | Gary | Campbell |   | garycampbell1985@gmail.example |   |   | 2477 Foote Pl |   | Harrisburg | PA | 17110 | US | 0 |
| 100303 | 2016-03-25 | IND | Nathan | Webb |   | webb.nathan@gmail.example | 716-555-9361 |   | 2321 Church Pl |   | Orchard Park | NY | 14127 | US | 15 |
| 100312 | 2016-03-27 | IND | Stephanie | Jankowski |   | s.jankowski9@gmail.example | 440-555-8077 |   | 2815 Cascade Blvd | Unit 2 | Ashtabula | OH | 44004 | US | 0 |
| 100321 | 2016-03-29 | IND | Bobby | Montgomery |   | bobby.montgomery1981@hotmail.example |   |   | 3658 Hemlock Pl |   | Buffalo | NY | 14216 | US | 195 |
| 100324 | 2016-04-01 | IND | Christine | White |   | c.white77@gmail.example | 814-555-2207 |   | 3223 Sunset Ave |   | Erie | PA | 16509 | US | 0 |
| 100327 | 2016-04-05 | IND | Luis | Sinclair |   | luis\_sinclair1989@gmail.example | 440-555-2615 |   | 4376 Highland Ct |   | Conneaut | OH | 44030 | US | 0 |
| 100328 | 2016-04-08 | IND | Theresa | Lane |   | t.lane1986@gmail.example | 814-555-7152 |   | 4699 E 42nd St |   | Erie | PA | 16506 | US | 825 |
| 100333 | 2016-04-15 | IND | Douglas | Zielinski |   | douglaszielinski@aol.example | 716-555-6287 |   | 2556 Chestnut Dr | Unit 204 | Fredonia | NY | 14063 | US | 100 |
| 100334 | 2016-04-15 | IND | Scott | Perez |   | scottperez@gmail.example | 814-555-5155 |   | 1856 Washington Blvd |   | Girard | PA | 16417 | US | 720 |
| 100336 | 2016-04-16 | IND | Luis | Grant |   | grant.luis1961@outlook.example | 814-555-7176 |   | 211 Pleasant Pl |   | Erie | PA | 16506 | US | 540 |
| 100337 | 2016-04-21 | IND | Ingrid | Hunter |   | i.hunter@gmail.example |   |   | 3430 E 23rd St |   | Hartford | CT | 06105 | US | 0 |
| 100338 | 2016-04-30 | IND | Christina | Barnes |   | cbarnes1983@gmail.example | 814-555-3230 |   | 2937 Oakhill Pl |   | Warren | PA | 16365 | US | 25 |
| 100339 | 2016-05-07 | IND | Lawrence | Martin |   | lmartin1974@icloud.example | 813-555-4488 |   | 3296 Wattsburg Blvd |   | Tampa | FL | 33629 | US | 90 |
| 100340 | 2016-05-08 | IND | Beverly | Coleman |   | bcoleman@gmail.example | 585-555-7260 |   | 4831 Donation Rd |   | Rochester | NY | 14618 | US | 520 |
| 100349 | 2016-05-09 | IND | Jack | Taylor |   | jtaylor1983@icloud.example | 716-555-2369 |   | 1277 Marvin Pl | Unit 4 | Hamburg | NY | 14075 | US | 0 |
| 100354 | 2016-05-12 | IND | Carl | Peterson |   | carlpeterson1989@icloud.example | 814-555-2624 |   | 2712 Spring Ct |   | Erie | PA | 16509 | US | 810 |
| 100356 | 2016-05-16 | IND | Terry | Amann |   | t.amann60@gmail.example | 814-555-4068 |   | 664 Falconer St |   | Erie | PA | 16506 | US | 0 |
| 100359 | 2016-05-16 | IND | Mary | Lawson |   | m.lawson1974@gmail.example | 412-555-3765 |   | 3421 W 15th St | Apt 2 | Pittsburgh | PA | 15237 | US | 0 |
| 100361 | 2016-05-17 | IND | Gabriel | Skelton |   | gabriel\_skelton1997@gmail.example |   |   | 917 Glenwood Rd |   | Lakewood | NY | 14750 | US | 0 |
| 100362 | 2016-05-17 | IND | Jacqueline | Matthews |   | jacqueline\_matthews34@yahoo.example | 814-555-3285 |   | 2540 Winsor Dr |   | Union City | PA | 16438 | US | 725 |
| 100367 | 2016-05-18 | IND | Paul | Richardson |   | prichardson8@icloud.example | 716-555-3231 |   | 769 Maple St | Apt 3A | Jamestown | NY | 14701 | US | 410 |
| 100376 | 2016-05-25 | IND | Bruce | Turner |   | bruceturner@gmail.example | 717-555-3672 |   | 2338 W 38th St | Apt 3A | Lancaster | PA | 17603 | US | 785 |
| 100379 | 2016-05-27 | IND | Gabriel | Miller |   | gabriel\_miller1967@gmail.example | 814-555-3475 |   | 2840 E 34th St |   | North East | PA | 16428 | US | 145 |
| 100384 | 2016-05-29 | IND | Theresa | King |   | theresa.king@icloud.example | 717-555-6184 |   | 3494 Cherry Blvd |   | Harrisburg | PA | 17110 | US | 595 |
| 100385 | 2016-05-30 | IND | Ronald | Lee |   | ronald.lee@aol.example | 716-555-1493 |   | 917 Spruce Pl |   | Orchard Park | NY | 14127 | US | 280 |
| 100394 | 2016-06-02 | IND | Susan | Sims |   | susan.sims40@gmail.example | 814-555-7525 |   | 522 Baker Dr |   | Erie | PA | 16508 | US | 655 |
| 100395 | 2016-06-03 | IND | Betty | Hill |   | hill.betty@gmail.example | 856-555-7367 |   | 2440 Franklin Blvd |   | Cherry Hill | NJ | 08003 | US | 70 |
| 100398 | 2016-06-05 | IND | Amber | Lewandowski |   | lewandowskia42@yahoo.example | 512-555-1154 |   | 2540 Sterrettania Dr | Apt 1 | Austin | TX | 78704 | US | 0 |
| 100400 | 2016-06-06 | IND | Bryan | Edwards |   | bryanedwards@hotmail.example | 716-555-5031 |   | 4376 Winsor Dr |   | Orchard Park | NY | 14127 | US | 0 |
| 100402 | 2016-06-09 | IND | Elena | Watson |   | elenawatson66@gmail.example | 717-555-5279 |   | 2203 Glenwood Rd |   | Lancaster | PA | 17603 | US | 460 |
| 100404 | 2016-06-10 | IND | Cynthia | Freeman |   | freeman.cynthia1966@gmail.example | 814-555-9547 |   | 4101 School Pl | Unit 3A | Clarion | PA | 16214 | US | 0 |
| 100413 | 2016-06-12 | IND | Larry | Seifert |   | lseifert15@yahoo.example | 503-555-4646 |   | 4144 Raspberry Blvd |   | Portland | OR | 97212 | US | 410 |
| 100416 | 2016-06-12 | IND | Julie | White |   | j.white69@hotmail.example | 905-555-1609 |   | 155 Harbor St |   | Niagara Falls | ON | L2E 7V9 | CA | 0 |
| 100421 | 2016-06-14 | IND | Robert | Hart |   | roberthart1993@gmail.example | 613-555-8449 |   | 3540 Greengarden Dr |   | Ottawa | ON | K1S 3L2 | CA | 0 |
| 100426 | 2016-06-19 | IND | Anthony | Rivera |   | anthony\_rivera@verizon.example | 814-555-2132 |   | 4820 Harbor Ct |   | Franklin | PA | 16323 | US | 350 |
| 100427 | 2016-06-20 | IND | Priya | Matthews |   | matthewsp96@gmail.example | 814-555-2080 |   | 642 Meadow Ln |   | Erie | PA | 16506 | US | 185 |
| 100429 | 2016-06-21 | IND | Mason | Amann |   | mamann@comcast.example | 814-555-4439 |   | 4540 Sunset Dr |   | Erie | PA | 16506 | US | 125 |
| 100438 | 2016-06-25 | IND | Sean | Kennedy |   | seankennedy99@gmail.example | 814-555-3069 |   | 4576 Chestnut Ln |   | Erie | PA | 16505 | US | 0 |
| 100439 | 2016-06-26 | IND | Jennifer | Bouchard |   | bouchardj1964@yahoo.example | 614-555-1867 |   | 645 Washington Ct |   | Columbus | OH | 43214 | US | 385 |

… (2,177 more rows and more columns in the original file)

## fc\_orders\_2022-2026.csv

[Open the file](inputs/fc_orders_2022-2026.csv) · CSV table, 715 KB

| order\_no | customer\_no | order\_date | status | ship\_name | ship\_address1 | ship\_address2 | ship\_city | ship\_state | ship\_zip | ship\_country | department | total\_usd | paid\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W048211 | 102817 | 2022-01-01 | completed | Grace Hunt | 1643 Hillcrest Ave | Unit 3 | Warren | PA | 16365 | US | strings | 15.42 | card |
| W048214 | 103785 | 2022-01-01 | completed | Jane Esposito | 4043 Hillcrest Ave |   | Fredonia | NY | 14063 | US | method books | 68.03 | card |
| W048219 | 104068 | 2022-01-01 | completed | Stephen Fields | 3388 Maple Pl |   | North East | PA | 16428 | US | strings | 11.32 | card |
| W048220 | 100671 | 2022-01-02 | completed | Eric Kelly | 2539 Winsor Dr |   | North East | PA | 16428 | US | sticks &amp; mallets | 107.56 | wallet |
| W048224 | 104066 | 2022-01-02 | completed | William Hanson | 3952 Baker Pl |   | Windsor | ON | N8Y 2X3 | CA | clarinet parts | 29.09 | card |
| W048225 | 101674 | 2022-01-03 | completed | Jane Kaczmarek | 2956 Colonial Pl |   | Olean | NY | 14760 | US | mouthpieces | 279.79 | wallet |
| W048230 | 101875 | 2022-01-03 | completed | Nicholas Gray | 2382 Washington Ct |   | London | ON | N6A 3S7 | CA | violin outfits | 305.23 | card |
| W048234 | 102401 | 2022-01-03 | completed | Nicholas Richards | 3859 Mill Rd |   | Youngstown | OH | 44512 | US | trombone parts | 53.95 | card |
| W048241 | 102803 | 2022-01-03 | completed | Ines Quintero | 4784 E 26th St |   | Buffalo | NY | 14216 | US | method books | 9.95 | card |
| W048244 | 105094 | 2022-01-03 | completed | Lauren Lopez | 3551 Park Ct |   | Jamestown | NY | 14701 | US | clarinet parts | 40.16 | card |
| W048246 | 104458 | 2022-01-04 | completed | Gabriel Burton | 3390 W 17th St |   | Corry | PA | 16407 | US | drumheads | 18.96 | card |
| W048255 | 101790 | 2022-01-05 | completed | Brittany Knight | 622 Sassafras Ln |   | Conneaut | OH | 44030 | US | brass care | 169.47 | wallet |
| W048264 | 102444 | 2022-01-05 | completed | Sarah Alexander | 3343 Ridge Rd | Apt 204 | Hamburg | NY | 14075 | US | method books | 66.41 | card |
| W048270 | 103558 | 2022-01-05 | completed | Arthur Simmons | 283 Park Blvd |   | Fredonia | NY | 14063 | US | stands | 135.66 | wallet |
| W048273 | 105079 | 2022-01-05 | completed | Stephanie Nordin | 3963 Sterrettania Pl |   | North East | PA | 16428 | US | flute parts | 40.38 | card |
| W048282 | 105135 | 2022-01-05 | completed | Gloria Simmons | 1247 W 15th St |   | Westfield | NY | 14787 | US | bows &amp; rosin | 56.52 | wallet |
| W048287 | 100413 | 2022-01-06 | completed | Larry Seifert | 4144 Raspberry Blvd |   | Portland | OR | 97212 | US | method books | 51.89 | paypal |
| W048293 | 100732 | 2022-01-06 | completed | Ashley Martinez | 1915 Ridge Ave | Unit 2 | Erie | PA | 16506 | US | bows &amp; rosin | 39.82 | card |
| W048302 | 101005 | 2022-01-06 | completed | Wei Porter | 880 Sassafras Rd |   | Westfield | NY | 14787 | US | bows &amp; rosin | 25.28 | wallet |
| W048303 | 104327 | 2022-01-06 | cancelled | Mary Swanson | 4602 Marvin Dr |   | Fairview | PA | 16415 | US | violin outfits | 225.74 | card |
| W048311 | 104764 | 2022-01-06 | completed | Jonathan Amann | 1552 W 42nd St |   | Portland | ME | 04103 | US | mouthpieces | 29.59 | wallet |
| W048319 | 104771 | 2022-01-06 | completed | Brenda Tucker | 243 Harbor St |   | Denver | CO | 80211 | US | brass care | 40.46 | card |
| W048323 | 101740 | 2022-01-07 | completed | Russell Bradley | 3931 DONATION BLVD |   | JAMESTOWN | NY | 14701 | US | clarinet parts | 138.55 | PO |
| W048324 | 105126 | 2022-01-07 | completed | Danielle Anderson | 269 E 40th St |   | North East | PA | 16428 | US | strings | 130.70 | card |
| W048327 | 100395 | 2022-01-08 | completed | Betty Hill | 2440 Franklin Blvd |   | Cherry Hill | NJ | 08003 | US | violin outfits | 51.95 | card |
| W048332 | 102189 | 2022-01-08 | completed | Dennis Griffin | 672 Donation Ave |   | Erie | PA | 16505 | US | violin outfits | 100.83 | wallet |
| W048335 | 103267 | 2022-01-08 | completed | Paul Austin | 296 Pleasant Pl |   | Erie | PA | 16508 | US | marching gear | 37.54 | wallet |
| W048336 | 103634 | 2022-01-08 | completed | Christina Palmer | 3553 Elm Blvd | Apt 2 | Erie | PA | 16506 | US | clarinet parts | 139.12 | wallet |
| W048340 | 101174 | 2022-01-09 | completed | Joyce Ekstrom | 1969 Shoreline Rd |   | Fredonia | NY | 14063 | US | straps &amp; stands | 63.06 | wallet |
| W048342 | 102071 | 2022-01-09 | completed | Maria Berry | 3264 Falconer St |   | Lakewood | NY | 14750 | US | flute parts | 60.96 | wallet |
| W048343 | 100321 | 2022-01-10 | refunded | Bobby Montgomery | 3658 Hemlock Pl |   | Buffalo | NY | 14216 | US | brass care | 43.88 | card |
| W048348 | 101265 | 2022-01-10 | completed | Christine Woods | 4841 E 27th St |   | Ann Arbor | MI | 48104 | US | flute parts | 29.85 | card |
| W048357 | 100362 | 2022-01-11 | completed | Jacqueline Matthews | 2540 Winsor Dr |   | Union City | PA | 16438 | US | sticks &amp; mallets | 45.62 | wallet |
| W048358 | 100576 | 2022-01-11 | completed | Olivia Kelly | 1219 Colonial Blvd |   | Pittsburgh | PA | 15217 | US | flute parts | 20.68 | card |
| W048360 | 101875 | 2022-01-11 | completed | Nicholas Gray | 2382 Washington Ct |   | London | ON | N6A 3S7 | CA | sticks &amp; mallets | 27.52 | card |
| W048365 | 101552 | 2022-01-12 | completed | Kayla Ward | 3737 Center Ct |   | Erie | PA | 16509 | US | cases | 5.32 | paypal |
| W048367 | 102351 | 2022-01-12 | completed | Mateo Daniels | 508 Chestnut Rd |   | Burlington | VT | 05401 | US | sticks &amp; mallets | 62.63 | wallet |
| W048376 | 104769 | 2022-01-12 | completed | Danielle Peterman | 511 Oakhill Dr |   | Erie | PA | 16509 | US | bows &amp; rosin | 45.52 | card |
| W048384 | 100797 | 2022-01-13 | completed | Ashley Gomez | 531 Colonial Dr |   | Erie | PA | 16511 | US | valve oil | 19.77 | wallet |
| W048392 | 102421 | 2022-01-13 | completed | Jonathan Payne | 1555 E 39th St |   | Orchard Park | NY | 14127 | US | flute parts | 34.40 | card |
| W048395 | 101315 | 2022-01-14 | completed | Tyler Oliver | 498 Spring Ct |   | Ashtabula | OH | 44004 | US | brass care | 52.10 | card |
| W048402 | 100497 | 2022-01-15 | completed | Kathleen Mcdonald | 1692 Willow Ct |   | Edinboro | PA | 16412 | US | method books | 15.64 | card |
| W048403 | 100610 | 2022-01-15 | completed | Dennis Nelson | 2852 E 15th St |   | Dunkirk | NY | 14048 | US | straps &amp; stands | 67.15 | card |
| W048407 | 100854 | 2022-01-16 | completed | Roger Sanchez | 752 Mill Ct |   | Union City | PA | 16438 | US | sticks &amp; mallets | 40.80 | card |
| W048409 | 102045 | 2022-01-16 | completed | Judy Ford | 863 Colonial St |   | St. Catharines | ON | L2R 6R8 | CA | violin outfits | 39.22 | card |
| W048410 | 100556 | 2022-01-17 | completed | Frank Williams | 3323 Poplar Blvd | Apt 12 | Meadville | PA | 16335 | US | flute parts | 102.21 | card |
| W048416 | 101019 | 2022-01-17 | completed | Christine Riley | 4452 Foote Ln |   | Erie | PA | 16509 | US | clarinet parts | 21.86 | paypal |
| W048422 | 104815 | 2022-01-17 | completed | Jordan Yaple | 1775 Sherman Ave. #4 |   | Erie | PA | 16508 | US | clarinet parts | 64.61 | card |
| W048428 | 104897 | 2022-01-17 | completed | Wei Kelley | 2741 Norwood Ct |   | Corry | PA | 16407 | US | valve oil | 89.37 | paypal |
| W048433 | 101909 | 2022-01-18 | completed | Glenn Abernathy | 499 W 7th St |   | Erie | PA | 16506 | US | drumheads | 25.91 | paypal |
| W048434 | 103911 | 2022-01-18 | completed | Arthur Wilson | 3508 W 19th St |   | Erie | PA | 16508 | US | sticks &amp; mallets | 107.64 | card |
| W048438 | 104663 | 2022-01-18 | completed | Zachary Pacinelli | 563 Pennbriar Blvd |   | North East | PA | 16428 | US | sticks &amp; mallets | 148.18 | paypal |
| W048444 | 101028 | 2022-01-19 | completed | Olivia Bailey | 4175 Summit Ct |   | Pittsburgh | PA | 15217 | US | brass care | 58.98 | card |
| W048453 | 102004 | 2022-01-19 | completed | Judy Patterson | 2771 Brookside Blvd |   | Concord | NH | 03301 | US | clarinet parts | 57.37 | card |
| W048461 | 102209 | 2022-01-19 | completed | Marcus Ellery | 3861 Franklin Ave |   | Jamestown | NY | 14701 | US | violin outfits | 64.81 | wallet |
| W048464 | 102498 | 2022-01-19 | completed | Judith Richards | 4617 Highland Ct |   | Port Colborne | ON | L3K 6M1 | CA | mouthpieces | 35.67 | card |
| W048473 | 101925 | 2022-01-20 | completed | Brenda Kaczmarek | 3642 Lincoln Blvd |   | Buffalo | NY | 14216 | US | method books | 34.50 | paypal |
| W048475 | 102139 | 2022-01-21 | completed | Donna Martinez | 4661 Highland Ln |   | Erie | PA | 16509 | US | cases | 178.23 | card |
| W048484 | 102481 | 2022-01-21 | completed | Donald White | 3682 Orchard Blvd |   | Fredonia | NY | 14063 | US | violin outfits | 48.47 | card |

… (6,399 more rows in the original file)

## harborline\_customer\_load\_guide.pdf

[Open the file](inputs/harborline_customer_load_guide.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Harborline Commerce Customer Load Guide 26.1
Page 1
Harborline Commerce
Customer Load Guide, release 26.1
Prepared for Fourth Chair Band & Orchestra Supply, store ID 40-1187. Load window opens Monday, March 2, 2026,
6:00 a.m. Eastern.
1. What happens when you load
The load reads the sheet named Customers in the template. Each row makes one customer record. Other sheets
are ignored by the load, so you may keep working papers there.
Within an hour of the load, Harborline emails an activation link to every address in the email column. The person who
opens the link sets a password and can see the order history, saved addresses, store credit and payment terms on
that record, including orders from every old account you have combined into it.
A load cannot be reversed. Two records can be combined later from the service desk in about a minute. A combined
record cannot be separated again.
2. Rules the loader checks
• Column names and order must match the template.
• customer_no is required and unique.
• email must be unique across the file. Capital letters and outside spaces are ignored. A second row with the same
email is rejected. A row with no email is accepted; that customer cannot sign in and gets no activation email until an
address is added.
• phone must be unique across the file, because customers can sign in by text code. A row with no phone is
accepted. other_phone is not checked.
• parent_customer_no must be another customer_no in the file.
• Codes and dates must be in the formats below. Cells must hold values, not formulas.
3. Columns
Column
What to put in it
customer_no
Six digits
account_type
IND, EDU, ORG or RES
parent_customer_no
For a building, the district. Otherwise blank
first_name, last_name
For an organization, the current contact. May be blank for an organization
company
Organization name. Blank for IND
email
Sign-in and marketing address
phone
+ and country code, digits only, such as +18145550100. Order and marketing texts go to
this number
other_phone
Same format. For calls only
address1, address2, city
Text, normal capital letters
state
Two-letter state or province code
postal_code
Text. Five digits for US, A1A 1A1 for Canada
country
US or CA

--- page 2 of 2 ---
Harborline Commerce Customer Load Guide 26.1
Page 2
Column
What to put in it
tax_exempt_states
Two-letter codes of the delivery states where this customer is not charged sales tax,
separated by semicolons. Blank means taxed everywhere
tax_cert_ref
Your own register reference, separated by semicolons
email_marketing
subscribed, unsubscribed or not_subscribed
email_basis
For customers outside the US who are subscribed: express or implied. Optional for US
customers
email_basis_ends
YYYY-MM-DD, the date the permission runs out, if it does. Harborline stops marketing email
on that date
sms_marketing
subscribed, unsubscribed or not_subscribed
reward_points
Whole number
reward_tier
Your own tier name
store_credit
US dollars, two decimals
terms, credit_limit
Net 30 or blank. Whole dollars
prior_emails
Separated by semicolons. Used by the service desk to find a customer. Nothing is sent to
them
service_note
Up to 300 characters. Shown to all service staff and printed on the warehouse pick screen
4. Crosswalk
We do not read old account numbers. Most merchants keep a crosswalk with one line for each old account, and we
strongly advise it, because it is the only way to trace a record back once the old store is switched off. The template
has a sheet for it. Suggested outcomes: kept, combined, new number, held back, left behind.
5. Size
One load may hold up to 25,000 rows. A file of 3,000 rows takes about four minutes.
```

## marketing\_permission\_log.csv

[Open the file](inputs/marketing_permission_log.csv) · CSV table, 243 KB

| event\_id | store | timestamp | channel | address | action | source |
|---|---|---|---|---|---|---|
| MP20417 | FC | 2019-01-06 13:15:27 | email | bruce\_swanson@outlook.example | opt\_in | popup |
| MP20418 | FC | 2019-01-10 16:41:32 | email | frank.webb76@gmail.example | opt\_in | popup |
| MP20419 | RM | 2019-01-11 12:32:10 | email | russellwatkins94@comcast.example | opt\_in | CKO1 |
| MP20420 | RM | 2019-01-13 17:08:29 | email | karenhall@comcast.example | opt\_in | CKO1 |
| MP20421 | FC | 2019-01-13 21:31:19 | email | gabriel\_miller1967@gmail.example | opt\_in | checkout\_dflt |
| MP20422 | FC | 2019-01-14 09:17:25 | email | i.spencer1962@outlook.example | opt\_in | acct\_page |
| MP20423 | FC | 2019-01-19 07:17:25 | email | mbailey16@gmail.example | opt\_in | popup |
| MP20424 | FC | 2019-01-19 08:31:33 | email | dpiotrowski1977@yahoo.example | opt\_in | popup |
| MP20425 | RM | 2019-01-19 15:35:01 | email | raya1963@outlook.example | opt\_in | CKO1 |
| MP20426 | FC | 2019-01-21 18:43:04 | email | susan.sims40@gmail.example | opt\_in | popup |
| MP20427 | RM | 2019-01-22 15:07:48 | email | tomaszhowell2000@yahoo.example | opt\_in | CKO1 |
| MP20428 | FC | 2019-01-22 21:01:44 | email | bcoleman@gmail.example | opt\_in | checkout\_dflt |
| MP20429 | FC | 2019-01-23 17:19:35 | email | boydt1986@icloud.example | opt\_in | popup |
| MP20430 | RM | 2019-01-27 07:30:49 | email | jessica.dudenhoeffer49@verizon.example | opt\_in | CKO1 |
| MP20431 | RM | 2019-01-27 20:17:25 | email | vrindfuss30@icloud.example | opt\_in | CKO1 |
| MP20432 | FC | 2019-01-28 13:37:40 | email | douglaszielinski@aol.example | opt\_in | popup |
| MP20433 | RM | 2019-01-28 17:24:36 | email | carr.rachel1980@gmail.example | opt\_in | CKO1 |
| MP20434 | FC | 2019-01-29 22:21:10 | email | janevasquez@outlook.example | opt\_in | acct\_page |
| MP20435 | RM | 2019-01-31 14:59:15 | email | vasquezv1975@gmail.example | opt\_in | CKO1 |
| MP20436 | FC | 2019-02-02 07:32:13 | email | sszymanski1964@comcast.example | opt\_in | acct\_page |
| MP20437 | RM | 2019-02-03 22:34:11 | email | m.stroh21@outlook.example | opt\_in | CKO1 |
| MP20438 | RM | 2019-02-05 08:00:58 | email | amybell22@gmail.example | opt\_in | CKO1 |
| MP20439 | FC | 2019-02-06 07:11:38 | email | rwells@gmail.example | opt\_in | checkout\_dflt |
| MP20440 | RM | 2019-02-07 17:25:45 | email | cferguson1984@icloud.example | opt\_in | CKO1 |
| MP20441 | FC | 2019-02-09 12:34:38 | email | amanda.gray32@icloud.example | opt\_in | popup |
| MP20442 | RM | 2019-02-09 17:13:55 | email | elena.heidler61@gmail.example | opt\_in | CKO1 |
| MP20443 | FC | 2019-02-09 21:05:07 | email | clark.paul2001@gmail.example | opt\_in | popup |
| MP20444 | FC | 2019-02-12 12:08:22 | email | brooksw1963@yahoo.example | opt\_in | popup |
| MP20445 | RM | 2019-02-12 16:16:20 | email | florest@yahoo.example | opt\_in | CKO1 |
| MP20446 | RM | 2019-02-13 06:38:21 | email | sarah\_gray22@gmail.example | opt\_in | CKO1 |
| MP20447 | RM | 2019-02-13 07:48:20 | email | igray84@icloud.example | opt\_in | CKO1 |
| MP20448 | FC | 2019-02-13 10:10:27 | email | j.carter1990@gmail.example | opt\_in | footer |
| MP20449 | RM | 2019-02-13 19:05:56 | email | g.stone46@gmail.example | opt\_in | FAIR |
| MP20450 | FC | 2019-02-14 06:36:06 | email | tremblayj1972@hotmail.example | opt\_in | popup |
| MP20451 | RM | 2019-02-14 16:53:20 | email | pgonzalez32@hotmail.example | opt\_in | CKO1 |
| MP20452 | RM | 2019-02-16 15:54:49 | email | carterj@gmail.example | opt\_in | CKO1 |
| MP20453 | RM | 2019-02-16 19:05:46 | email | mcdonalds95@gmail.example | opt\_in | CKO1 |
| MP20454 | RM | 2019-02-19 08:25:27 | email | lfreeman93@icloud.example | opt\_in | CKO1 |
| MP20455 | FC | 2019-02-21 15:03:37 | email | linda\_graham1966@outlook.example | opt\_in | checkout\_dflt |
| MP20456 | RM | 2019-02-22 13:57:05 | email | mheidler2005@gmail.example | opt\_in | CKO1 |
| MP20457 | FC | 2019-02-23 07:39:04 | email | julia\_dinicola44@gmail.example | opt\_in | popup |
| MP20458 | FC | 2019-02-24 13:33:31 | email | e.day1976@gmail.example | opt\_in | popup |
| MP20459 | FC | 2019-02-25 20:34:27 | email | burton.kayla2000@aol.example | opt\_in | popup |
| MP20460 | RM | 2019-02-25 21:12:07 | email | ryana1968@outlook.example | opt\_in | CKO1 |
| MP20461 | FC | 2019-02-27 20:50:17 | email | d.griffin7@gmail.example | opt\_in | checkout\_dflt |
| MP20462 | RM | 2019-02-28 12:12:18 | email | j.ross37@gmail.example | opt\_in | CKO1 |
| MP20463 | FC | 2019-03-02 09:53:37 | email | m.gordon1960@gmail.example | opt\_in | popup |
| MP20464 | FC | 2019-03-04 06:05:26 | email | jane.woods@gmail.example | opt\_in | checkout\_dflt |
| MP20465 | FC | 2019-03-05 08:38:44 | email | ddiaz@outlook.example | opt\_in | popup |
| MP20466 | FC | 2019-03-07 22:15:06 | email | amannj@hotmail.example | opt\_in | checkout\_dflt |
| MP20467 | FC | 2019-03-08 16:39:38 | email | l.dudenhoeffer@gmail.example | opt\_in | footer |
| MP20468 | FC | 2019-03-09 21:31:52 | email | n.wright1993@gmail.example | opt\_in | checkout\_dflt |
| MP20469 | FC | 2019-03-10 20:04:58 | email | agnieszkacooper2002@gmail.example | opt\_in | popup |
| MP20470 | FC | 2019-03-12 17:03:22 | email | danielle\_phillips2@gmail.example | opt\_in | popup |
| MP20471 | FC | 2019-03-13 08:31:33 | email | sophia.campbell@icloud.example | opt\_in | popup |
| MP20472 | FC | 2019-03-13 15:03:45 | email | sophia.warren@gmail.example | opt\_in | footer |
| MP20473 | RM | 2019-03-14 14:18:35 | email | bgibson57@gmail.example | opt\_in | CKO1 |
| MP20474 | FC | 2019-03-15 11:00:25 | email | simmonsr2005@gmail.example | opt\_in | popup |
| MP20475 | RM | 2019-03-15 19:41:27 | email | justin.lombardo1991@yahoo.example | opt\_in | CKO1 |

… (3,079 more rows in the original file)

## privacy\_request\_log.xlsx

[Open the file](inputs/privacy_request_log.xlsx) · Excel workbook, 9 KB

**Sheet: Completed erasures**

| Once an erasure is done we keep only a fingerprint of the email: SHA-256 of the address in lower case with no spaces. No names. |   |   |   |   |   |
|---|---|---|---|---|---|
| Ref | Received | Completed | State/Prov | Email fingerprint (SHA-256) | Done by |
| ER-2021-011 | 2021-09-01 | 2021-09-04 | OH | 1ad17d4e047c2bee6dba2483f854b0f4ea47adeb3633426edf9a0494c8e5822c | M. Khoury |
| ER-2021-012 | 2021-11-02 | 2021-12-01 | ON | c360febd9b7a9393351865497f3f4014370f47f02c0b2a60293128c7247118f1 | M. Khoury |
| ER-2021-013 | 2021-12-14 | 2022-01-12 | CA | b560777e642f012827c17c7761f203730c0575df222cfc6589b3e7dcafd98d54 | M. Khoury |
| ER-2022-014 | 2022-01-10 | 2022-02-04 | CA | 7f524b8a352c534f4db5b5c40acfc9814ba4f3c7cf00d094cd7ab38c8df8b465 | M. Khoury |
| ER-2022-015 | 2022-01-22 | 2022-02-12 | OH | f1261da7e955c7659919f1b21474d4861e8a6d8f2d89e18e7ea5f7d75c5b91d7 | M. Khoury |
| ER-2022-016 | 2022-03-23 | 2022-04-29 | ON | 915ba1ca6fd652cce4aa2242e38eab83f33ecdb900882400159b6e3893e52d12 | A. Jackson |
| ER-2022-017 | 2022-10-17 | 2022-11-12 | CA | fd5bf338bd499cb610d831ac55adf17bf60b5a660296634e2758e84575af0bdc | M. Khoury |
| ER-2023-018 | 2023-02-06 | 2023-02-22 | CA | 71ea5812ed27905b83eb4b859711751cc064f3b1ed320f7d4dc723d24caed1c1 | M. Khoury |
| ER-2023-019 | 2023-08-19 | 2023-09-26 | PA | 3d451c1384a589aae9753bc08a349e989513c6b41d0a334e906e4dbc64cb503d | M. Khoury |
| ER-2023-020 | 2023-09-27 | 2023-10-13 | OH | 182e65e2a78aab7fe26fbd5d11f9d93c8527b747fc8485d93abcf053dac1ea20 | A. Jackson |
| ER-2024-021 | 2024-01-04 | 2024-02-03 | OH | 702c07deeee965708c93cde1d3628924f61a64392496e35409cbe8c5f8dda895 | A. Jackson |
| ER-2024-022 | 2024-05-01 | 2024-05-13 | NY | eadeb1276381d463cb0b7626d698c83f6fd57d16288331a6c352b23e4a55557e | M. Khoury |
| ER-2024-023 | 2024-05-17 | 2024-06-01 | PA | b8e54424bc739d76baf94112cea901c4fb3f6f137bab7c9a18d65d621f2a0595 | M. Khoury |
| ER-2024-024 | 2024-06-18 | 2024-07-09 | PA | 8cf08d89a98f01570bf7645eb7f15815aee0096e3f8e668d06567d9f7d2812e3 | M. Khoury |
| ER-2024-025 | 2024-08-10 | 2024-09-08 | NY | c4660be2d337acfd320cd3899d149320ed888f72c5cb7cdc33a3ac2baa0bba9c | A. Jackson |
| ER-2024-026 | 2024-08-11 | 2024-09-04 | PA | de7eb2b7d6499498e4b81d6fb648b01ba6f7f70104a4dfa2803c24a4b07341ba | M. Khoury |
| ER-2024-027 | 2024-10-11 | 2024-11-07 | CA | f275433aed245189726c014897f8ba3c5a1482d2901e86ebd6e79f3109e84064 | M. Khoury |
| ER-2024-028 | 2024-10-16 | 2024-11-13 | PA | 3f6c9c904fb0ad61817baf69b7ad17a9a4cc5091faa988caf63e239e560cf866 | M. Khoury |
| ER-2024-029 | 2024-11-30 | 2024-12-18 | CA | 4a8f0845bea8acdbe4a8d4a85d87ad4a6712bec96ed0767e2dd4e83bfa1befaf | A. Jackson |
| ER-2025-030 | 2025-02-13 | 2025-02-22 | NY | 6f07377d338542cb80103ee3f9375340c3b0552319750bb2df72ea45234c3f6b | M. Khoury |
| ER-2025-031 | 2025-03-27 | 2025-04-28 | NY | 33f4e8efdd379b08c293af6f423ce87cd83246292ad098074ccab4201262cb04 | M. Khoury |
| ER-2025-032 | 2025-04-02 | 2025-04-22 | NY | c5d6e1105883f699715751ffe29f9031fd60b2d634bef945edc9070fc7bb0b27 | M. Khoury |
| ER-2025-033 | 2025-09-14 | 2025-10-21 | PA | dd7ee91090c7fcaed0547f85f95f42dbe5753e36f6a66bc520f7fbeedb3e4da6 | A. Jackson |
| ER-2025-034 | 2025-10-17 | 2025-11-12 | NY | c9616755c97213489a14ee921462145c357dddcb1d0b7779746718bb7205a740 | M. Khoury |

**Sheet: Open requests**

| Ref | Received | Came in through | Sent from | Logged as | What they wrote | Status |
|---|---|---|---|---|---|---|
| PR-2026-04 | 2026-01-22 | R&amp;M privacy inbox | renata.holub@yahoo.example | Deletion | Hello, I bought viola strings from you a few years ago. Please delete everything you have on me. Renata Holub, Erie PA | Not started, waiting on cutover |
| PR-2026-05 | 2026-01-27 | FC web form | yolandakrist@hotmail.example | Deletion | I would like my account and personal data removed. Yolanda Krist | Not started, waiting on cutover |
| PR-2026-07 | 2026-02-02 | FC web form | shelbycrandall.perc@gmail.example | Deletion | I was band director at Oil Run and left over the summer for a job outside teaching. I still get your account emails on my personal gmail. Please delete my account and take my personal information out. Thanks, Shelby Crandall | Not started, waiting on cutover |
| PR-2026-08 | 2026-02-04 | R&amp;M privacy inbox | pgallagher.sax@gmail.example | Deletion | Please close and erase my account. I have moved on from playing. P. Gallagher | Not started, waiting on cutover |
| PR-2026-10 | 2026-02-09 | FC service inbox | tmarchetti.piano@comcast.example | Deletion | Way too many emails!! Delete me from your list please. I will order when I need something. Tina M. | Not started, waiting on cutover |
| PR-2026-11 | 2026-02-11 | FC service inbox | a.dembski.mail@mail-nook.example | Deletion | This is Alicia Dembski in Columbus. Delete my account right away and reply with the addresses and card details you have on it so I can check them. | Not started, waiting on cutover |

## rm\_customers\_export.csv

[Open the file](inputs/rm_customers_export.csv) · CSV table, 163 KB

| Acct | Cust Since | Customer Name | Company | Class | Email | Phone | Street | City | St | Zip | Country | Pts | Credit Bal | Terms | Limit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RM-01034 | 02/14/2014 | Loesel, Theresa |   | R | theresa.loesel17@gmail.example | 716-555-1352 | 1521 W 11th St | Buffalo | NY | 14216 |   | 56 |   |   |   |
| RM-01035 | 02/16/2014 | Young, Sophia |   | R | s.young68@comcast.example |   | 4199 Lakeview Ln | Erie | PA | 16506 | US | 94 |   |   |   |
| RM-01037 | 02/17/2014 | Cole, Gloria |   | R | gloria.cole1996@comcast.example | 8135551327 | 1820 Pleasant Dr | Tampa | FL | 33629 |   | 0 |   |   |   |
| RM-01041 | 02/17/2014 | Owens, Bobby |   | R | owens.bobby77@comcast.example | 1-716-555-4940 | 3142 Lakeview Rd | Jamestown | NY | 14701 |   | 0 |   |   |   |
| RM-01042 | 02/17/2014 | Watson, Cynthia |   | R | cwatson@yahoo.example | 716-555-9214 | 1890 Newland Avenue | Jamestown | NY | 14701 |   | 0 |   |   |   |
| RM-01044 | 02/22/2014 | Barnes, Ralph |   | R | r.barnes1977@gmail.example | 1-814-555-3219 | 175 Cedar Ct | Erie | PA | 16509 | USA | 134 |   |   |   |
| RM-01046 | 02/22/2014 | Burns, Joyce |   | R | jburns1967@icloud.example | 6145556078 | 1833 Cranberry Dr | Columbus | OH | 43214 |   | 0 |   |   |   |
| RM-01049 | 02/24/2014 | MONTGOMERY, JORDAN |   | R | montgomeryj1991@outlook.example | 8145553734 | 1797 Willow Blvd | Erie | PA | 16505 | USA | 17 |   |   |   |
| RM-01051 | 02/25/2014 | Nelson, Henry |   | R | hnelson2005@gmail.example | 8145551697 | 4778 Summit Pl | Meadville | PA | 16335 | USA | 0 |   |   |   |
| RM-01053 | 02/26/2014 | Williamson, Arthur |   | R | arthur.williamson@yahoo.example | 814.555.9969 | 2661 Hillcrest Dr, Unit 3 | Erie | PA | 16506 |   | 0 |   |   |   |
| RM-01056 | 03/02/2014 | Coleman, Helen |   | R | helencoleman2003@yahoo.example | 814.555.2159 | 4083 Raspberry Blvd | Erie | PA | 16506 |   | 182 |   |   |   |
| RM-01057 | 03/12/2014 | GARRETT, MELISSA |   | R | m.garrett@gmail.example |   | 4443 Chestnut Ave | Edinboro | PA | 16412 |   | 66 |   |   |   |
| RM-01058 | 03/12/2014 | MITCHELL, OLIVIA |   | R | o.mitchell@gmail.example | 716-555-5700 | 4311 Maple St | Hamburg | NY | 14075 |   | 0 |   |   |   |
| RM-01060 | 03/22/2014 | Stanley, Scott |   | R | sstanley@gmail.example | 412.555.5756 | 1198 Sassafras Blvd, Unit 3 | Pittsburgh | PA | 15237 | USA | 134 |   |   |   |
| RM-01061 | 03/27/2014 | Skelton, Denise |   | R | denise.skelton1991@gmail.example | 814.555.7214 | 2090 Cranberry Drive | Erie | PA | 16508 | USA | 188 |   |   |   |
| RM-01062 | 04/02/2014 | Moreno, Jacob |   | R | moreno.jacob11@gmail.example | 9055554408 | 1011 Newland Pl | Welland | Ont | L3B8P6 | CANADA | 20 |   |   |   |
| RM-01063 | 04/07/2014 | Austin, Beverly |   | R | baustin2000@gmail.example | 5195558726 | 15 Franklin St | Brantford | ONT. | N3T 8Y5 | CANADA | 0 |   |   |   |
| RM-01065 | 04/14/2014 | KING, ALEXIS |   | R | kinga@gmail.example | 973-555-7465 | 3906 Liberty Rd | Montclair | NJ | 7042 | US | 0 |   |   |   |
| RM-01068 | 04/15/2014 | Ellis, Paul |   | R | paul\_ellis46@gmail.example | (519) 555-9364 | 3722 Highland Blvd | London | ON | n6a8l3 | CANADA | 79 |   |   |   |
| RM-01072 | 04/17/2014 | Hicks, Christine |   | R | christinehicks@gmail.example | (613) 555-5526 | 3856 Oak Ave | Ottawa | ON | K1S 6H4 |   | 0 |   |   |   |
| RM-01073 | 05/01/2014 | Ross, Carl |   | R | rossc@hotmail.example | 1-814-555-7975 | 1811 Summit Rd. | Erie | PA | 16508 | US | 66 |   |   |   |
| RM-01075 | 05/04/2014 | Johnston, Julie |   | R | juliejohnston1987@icloud.example | 8145558311 | 1151 Fairmount Rd., Unit 204 | Waterford | PA | 16441 | US | 0 |   |   |   |
| RM-01076 | 05/07/2014 | Flores, Tyler |   | R | florest@yahoo.example | 7165558860 | 78 Pine Ave | Hamburg | NY | 14075 |   | 0 |   |   |   |
| RM-01078 | 05/14/2014 | Hesch, Joan |   | R | joan.hesch98@hotmail.example | 8145551592 | 4709 Donation Ln, Apt 2 | Erie | PA | 16505 | USA | 128 |   |   |   |
| RM-01079 | 05/15/2014 | Dudenhoeffer, Elijah |   | R | dudenhoeffere@yahoo.example | 814.555.7890 | 567 E 23rd St | Waterford | PA | 16441 | USA | 127 |   |   |   |
| RM-01083 | 05/15/2014 | Hall, Joshua |   | R | jhall39@gmail.example | 1-716-555-7398 | 4436 Mill Ct | Lakewood | NY | 14750 | USA | 0 |   |   |   |
| RM-01087 | 05/17/2014 | Wright, Liam |   | R | l.wright@hotmail.example | 919.555.7400 | 3909 W 6TH ST | RALEIGH | NC | 27607 | USA | 47 |   |   |   |
| RM-01091 | 05/21/2014 | Ramirez, Thomas |   | R | thomasramirez1991@gmail.example | 8145554886 | 1290 E 15th St | Erie | PA | 16505 | USA | 0 |   |   |   |
| RM-01094 | 05/26/2014 | Bennett, Grace |   | R | grace.bennett30@comcast.example | 716.555.7444 | 1398 Bayview Ave | Jamestown | NY | 14701 | USA | 81 |   |   |   |
| RM-01098 | 05/28/2014 | Nichols, Christina |   | R | nicholsc43@gmail.example | 4125555042 | 417 W 12th St | Pittsburgh | PA | 15217 |   | 0 |   |   |   |
| RM-01101 | 05/30/2014 | Grant, Pamela |   | R | pamelagrant40@gmail.example | 1-814-555-8847 | 3460 Spring Pl | Waterford | PA | 16441 | US | 0 |   |   |   |
| RM-01103 | 06/07/2014 | Dudenhoeffer, Jonathan |   | R | jonathan\_dudenhoeffer@yahoo.example |   | 554 Pleasant Rd | Olean | NY | 14760 | US | 150 |   |   |   |
| RM-01105 | 06/10/2014 | Flores, Dylan |   | R | dylanflores@gmail.example | 814-555-3942 | 2599 Donation Pl | Erie | PA | 16511 |   | 130 |   |   |   |
| RM-01108 | 06/12/2014 | Ward, Kenneth |   | R | wardk1966@outlook.example | 716.555.2712 | 3349 Summit Blvd | Jamestown | NY | 14701 |   | 0 | 32.10 |   |   |
| RM-01112 | 06/17/2014 | Patterson, Roy |   | R | roy.patterson1962@yahoo.example | 440-555-8162 | 1095 Pennbriar Street | Painesville | OH | 44077 |   | 5 |   |   |   |
| RM-01115 | 06/29/2014 | Wheeler, Wei |   | R | weiwheeler12@hotmail.example | 1-814-555-6254 | 2922 E 8th St | Erie | PA | 16508 | USA | 0 | 15.00 |   |   |
| RM-01117 | 06/30/2014 | BUTLER, CATHERINE |   | R | butlerc@gmail.example | 8145558489 | 1761 Wattsburg Blvd. | Erie | PA | 16505 | USA | 0 | 50.00 |   |   |
| RM-01119 | 07/04/2014 | Weschler, Sean |   | R | weschlers65@hotmail.example | (973) 555-2321 | 54 Willow Street | Montclair | NJ | 7042 |   | 0 |   |   |   |
| RM-01122 | 07/07/2014 | King, Kathleen |   | R | king.kathleen@gmail.example | 6145551388 | 3848 LINDEN CT | COLUMBUS | OH | 43214 | USA | 0 |   |   |   |
| RM-01126 | 07/13/2014 | Moreno, Amina |   | R | amina.moreno96@aol.example | 440-555-6751 | 3023 Cherry Dr | Ashtabula | OH | 44004 | USA | 0 |   |   |   |
| RM-01127 | 07/16/2014 | Nguyen, Keith |   | R | nguyenk@gmail.example | 1-814-555-8512 | 2731 W 20th St, Unit 4 | Meadville | PA | 16335 |   | 0 |   |   |   |
| RM-01128 | 07/18/2014 | Kaczmarek, Joan |   | R | kaczmarekj60@yahoo.example | 7165556822 | 4074 Colonial Blvd | Orchard Park | NY | 14127 | US | 168 |   |   |   |
| RM-01132 | 07/20/2014 | Zielinski, Harold | Titus Street Music Shop | W | harold@titusstreetmusic.com | 814.555.5621 | 3546 Linden Dr | Titusville | PA | 16354 | US | 0 |   | Net 30 | 5000 |
| RM-01133 | 07/25/2014 | Bryant, Stephen |   | R | bryant.stephen1989@yahoo.example | 614-555-8409 | 2562 W 10th St | Columbus | OH | 43214 | US | 0 |   |   |   |
| RM-01135 | 08/01/2014 | Garza, Sandra |   | R | sandragarza@yahoo.example | 440.555.1518 | 1554 W 22nd St | Conneaut | OH | 44030 | US | 0 |   |   |   |
| RM-01136 | 08/01/2014 | FROESS, AGNIESZKA |   | R | froessa1960@icloud.example | 203.555.8992 | 4572 Lakeview Ave | New Haven | CT | 6511 | USA | 61 |   |   |   |
| RM-01138 | 08/02/2014 | WILLIAMSON, GERALD |   | R | williamson.gerald@hotmail.example | (814) 555-6760 | 2825 Vineyard Ave | Erie | PA | 16506 |   | 187 |   |   |   |
| RM-01139 | 08/17/2014 | Burns, Bruce |   | R | bruce.burns1986@gmail.example | 585.555.5765 | 743 Donation St, Unit 4 | Rochester | NY | 14618 | USA | 0 |   |   |   |
| RM-01141 | 08/21/2014 | Froess, Anthony |   | R | a.froess43@gmail.example | 8565553652 | 4780 Winsor Blvd | Cherry Hill | NJ | 8003 |   | 0 |   |   |   |
| RM-01142 | 08/21/2014 | Wisniewski, Diane |   | R | diane.wisniewski1991@gmail.example | 717-555-5758 | 1586 Donation Road | Lancaster | PA | 17603 |   | 0 |   |   |   |
| RM-01143 | 08/26/2014 | Kelley, Dennis |   | R | dkelley1973@yahoo.example | 412.555.4146 | 1481 Sterrettania Ct | Pittsburgh | PA | 15237 | USA | 55 |   |   |   |
| RM-01145 | 08/28/2014 | Ramirez, Edward |   | R | edward.ramirez73@aol.example | (203) 555-7132 | 3435 W 30th St | New Haven | CT | 6511 |   | 63 |   |   |   |
| RM-01147 | 08/28/2014 | Burns, Zachary |   | R | burns.zachary2001@outlook.example | 814.555.1744 | 2123 Parkview Ct | Franklin | PA | 16323 |   | 37 |   |   |   |
| RM-01149 | 09/03/2014 | George, Albert |   | R | george.albert@yahoo.example | 716.555.9510 | 2766 Maple Rd | Salamanca | NY | 14779 | US | 0 |   |   |   |
| RM-01153 | 09/03/2014 | Davis, Denise |   | R | davisd25@outlook.example | (503) 555-2818 | 3500 Parkview Ln | Portland | OR | 97212 | USA | 144 |   |   |   |
| RM-01155 | 09/05/2014 | Bouchard, Julie |   | R | BOUCHARD.JULIE55@YAHOO.example | 814.555.1302 | 2756 Marvin Ln, Apt 3 | Erie | PA | 16509 | US | 118 |   |   |   |
| RM-01159 | 09/07/2014 | George, Larry |   | R | larry.george@aol.example | 1-412-555-6793 | 2389 Poplar Blvd | Pittsburgh | PA | 15237 | US | 0 |   |   |   |
| RM-01162 | 09/10/2014 | Price, Joan |   | R | price.joan@icloud.example | 8145556074 | 4661 NORWOOD LN | ERIE | PA | 16505 |   | 121 |   |   |   |
| RM-01166 | 09/10/2014 | Duncan, Beverly |   | R | b.duncan26@gmail.example | 614.555.8757 | 3108 Cascade Pl | Columbus | OH | 43214 |   | 0 |   |   |   |

… (1,172 more rows and more columns in the original file)

## rm\_orders\_2022-2026.csv

[Open the file](inputs/rm_orders_2022-2026.csv) · CSV table, 350 KB

| Order No | Acct | Date | Status | Ship To | Ship Street | Ship City | Ship St | Ship Zip | Ship Country | Dept | Total | Payment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40-20134 | RM-02135 | 01/02/2022 | completed | Scott Seifert | 2838 Sterrettania Lane | Denver | CO | 80211 | US | strings | 45.18 | card |
| 40-20141 | RM-01132 | 01/03/2022 | completed | Harold Zielinski | 3546 Linden Dr | Titusville | PA | 16354 | US | strings | 425.02 | PO |
| 40-20148 | RM-01525 | 01/03/2022 | completed | Linda Mills | 4012 Sherman St | Port Colborne | ON | L3K 1T4 | CA | sticks &amp; mallets | 62.43 | card |
| 40-20149 | RM-01712 | 01/03/2022 | completed | Albert Ostrowski | 1239 E 10th St, Apt 2B | North East | PA | 16428 | US | reeds | 15.40 | card |
| 40-20157 | RM-02075 | 01/03/2022 | completed | Andrew Adams | 837 Jefferson Ln, Apt 2 | Butler | PA | 16001 | US | flute parts | 13.20 | paypal |
| 40-20161 | RM-01995 | 01/06/2022 | completed | Walter Osterberg | 4564 OAKHILL AVE | WARREN | PA | 16365 | US | mouthpieces | 37.48 | paypal |
| 40-20165 | RM-01889 | 01/07/2022 | completed | Betty Pierce | 4309 CEDAR PL | SPRINGFIELD | MA | 1108 | US | violin outfits | 21.50 | wallet |
| 40-20174 | RM-01956 | 01/08/2022 | completed | Linda Ferguson | 1821 Church Dr | Erie | PA | 16505 | US | drumheads | 58.04 | card |
| 40-20181 | RM-02516 | 01/08/2022 | completed | David Ekstrom | 4538 Donation Rd | Waterford | PA | 16441 | US | violin outfits | 44.68 | paypal |
| 40-20190 | RM-01430 | 01/09/2022 | completed | Gary Mccoy | 3967 Vineyard Boulevard | Erie | PA | 16506 | US | violin outfits | 54.05 | wallet |
| 40-20198 | RM-02622 | 01/09/2022 | completed | Grace Morgan | 4626 E 28th Street | Butler | PA | 16001 | US | method books | 9.73 | card |
| 40-20201 | RM-01117 | 01/11/2022 | completed | Catherine Butler | 1761 Wattsburg Blvd. | Erie | PA | 16505 | US | cases | 62.88 | card |
| 40-20204 | RM-01851 | 01/11/2022 | completed | Jacqueline Ross | 3649 W 42nd St | Buffalo | NY | 14216 | US | method books | 89.15 | card |
| 40-20210 | RM-01359 | 01/12/2022 | completed | Danielle Marshall | 435 W 43rd St | Oil City | PA | 16301 | US | stands | 34.22 | wallet |
| 40-20218 | RM-01044 | 01/13/2022 | completed | Ralph Barnes | 175 Cedar Ct | Erie | PA | 16509 | US | stands | 10.26 | card |
| 40-20222 | RM-01115 | 01/13/2022 | completed | Wei Wheeler | 2922 E 8th St | Erie | PA | 16508 | US | mouthpieces | 101.73 | card |
| 40-20227 | RM-02244 | 01/13/2022 | cancelled | Kenneth Ross | 2487 W 13th St | Erie | PA | 16508 | US | brass care | 52.34 | paypal |
| 40-20233 | RM-02504 | 01/16/2022 | completed | Tomasz Webb | 1196 Plum St | Cleveland | OH | 44111 | US | cases | 105.32 | wallet |
| 40-20238 | RM-01634 | 01/17/2022 | completed | Kyle Hicks | 1610 Peach St | Edinboro | PA | 16412 | US | marching gear | 38.79 | wallet |
| 40-20242 | RM-02665 | 01/17/2022 | completed | Mateo Hunt | 1496 Falconer Rd | New Haven | CT | 6511 | US | drumheads | 41.30 | paypal |
| 40-20245 | RM-01065 | 01/18/2022 | completed | Alexis King | 3906 Liberty Rd | Montclair | NJ | 7042 | US | brass care | 55.01 | card |
| 40-20250 | RM-01487 | 01/18/2022 | completed | Kenneth Leblanc | 128 Maple Blvd, Apt 2 | Conneaut | OH | 44030 | US | method books | 616.24 | PO |
| 40-20253 | RM-01277 | 01/19/2022 | completed | Mason Kuhn | 4218 Baker Pl | Warren | PA | 16365 | US | brass care | 75.42 | card |
| 40-20255 | RM-02243 | 01/20/2022 | completed | Martin Skarupa Jr. | 2843 Cedar St. | Oil City | PA | 16301 | US | violin outfits | 8.83 | wallet |
| 40-20262 | RM-02583 | 01/20/2022 | completed | Bruce Ruiz | 2937 Pine Road, Apt 2B | Buffalo | NY | 14216 | US | brass care | 14.08 | card |
| 40-20267 | RM-01366 | 01/21/2022 | cancelled | Vincent Nordin | 2269 Cascade Ct | Erie | PA | 16511 | US | clarinet parts | 46.34 | wallet |
| 40-20276 | RM-02312 | 01/21/2022 | completed | David Banks | 3125 Falconer Blvd | Port Colborne | ON | L3K 1N4 | CA | straps &amp; stands | 13.46 | card |
| 40-20282 | RM-01356 | 01/22/2022 | completed | David Simmons | 4649 E 26th St, Apt 3 | Erie | PA | 16509 | US | stands | 207.90 | card |
| 40-20284 | RM-02070 | 01/22/2022 | completed | Patrick Gonzalez | 321 Park Dr | Painesville | OH | 44077 | US | violin outfits | 42.22 | card |
| 40-20286 | RM-02347 | 01/22/2022 | refunded | Jason Peterson | 2162 Jefferson Dr | Burlington | VT | 5401 | US | brass care | 55.12 | paypal |
| 40-20295 | RM-02669 | 01/22/2022 | completed | Paul Morrison | 1108 Fairmount Blvd | Erie | PA | 16508 | US | mouthpieces | 100.45 | card |
| 40-20303 | RM-02855 | 01/22/2022 | completed | Rachel Wells | 3007 LINDEN LN | JAMESTOWN | NY | 14701 | US | flute parts | 19.31 | card |
| 40-20311 | RM-01820 | 01/23/2022 | completed | Jordan Garza | 4722 Sycamore Pl, Unit 204 | Erie | PA | 16511 | US | trombone parts | 983.55 | PO |
| 40-20320 | RM-02286 | 01/23/2022 | completed | Stephen Ferguson | 2493 Meadow Ct | Westfield | NY | 14787 | US | bows &amp; rosin | 112.84 | card |
| 40-20322 | RM-01639 | 01/24/2022 | completed | Gary Berry | 2558 Elm Ln | Cleveland | OH | 44111 | US | strings | 38.74 | paypal |
| 40-20327 | RM-02439 | 01/24/2022 | refunded | Terry Robinson | 4722 Harbor St | Jamestown | NY | 14701 | US | strings | 89.48 | card |
| 40-20329 | RM-01256 | 01/25/2022 | completed | Larry Garcia | 1184 Glenwood Pl | Erie | PA | 16505 | US | marching gear | 76.91 | paypal |
| 40-20338 | RM-02473 | 01/26/2022 | completed | Brittany Youngberg | 2768 W 23rd St | Olean | NY | 14760 | US | clarinet parts | 40.08 | paypal |
| 40-20340 | RM-01327 | 01/27/2022 | completed | Gregory Osterberg | 1133 Bayview Rd | Jamestown | NY | 14701 | US | drumheads | 135.67 | card |
| 40-20341 | RM-01977 | 01/28/2022 | completed | Donald Berry | 3356 Meadow St | Cleveland | OH | 44111 | US | brass care | 64.66 | paypal |
| 40-20345 | RM-02022 | 01/29/2022 | completed | Ingrid Gray | 2624 Hemlock Pl | Morgantown | WV | 26505 | US | sticks &amp; mallets | 20.09 | card |
| 40-20350 | RM-02239 | 01/30/2022 | completed | Gloria Weaver | 4878 W 40th St | Morgantown | WV | 26505 | US | drumheads | 73.05 | card |
| 40-20358 | RM-01672 | 01/31/2022 | completed | Deanna Colbert | 2363 Mill Pl | Erie | PA | 16505 | US | brass care | 22.02 | wallet |
| 40-20360 | RM-01571 | 02/01/2022 | completed | Henry Carnevale | 1111 Willow Court | Union City | PA | 16438 | US | valve oil | 31.08 | card |
| 40-20362 | RM-02533 | 02/01/2022 | completed | Christian Bouchard | 52 Jefferson St | Rochester | NY | 14618 | US | mouthpieces | 73.20 | paypal |
| 40-20366 | RM-01429 | 02/02/2022 | completed | Jacqueline Seifert | 1438 Hemlock St | Albany | NY | 12203 | US | straps &amp; stands | 108.94 | card |
| 40-20369 | RM-02441 | 02/02/2022 | completed | Gregory Grant | 3644 Mill Ln, Apt 3 | Tampa | FL | 33629 | US | reeds | 74.18 | card |
| 40-20371 | RM-02561 | 02/02/2022 | completed | Judy Vasquez | 1654 Meadow Ln | Jamestown | NY | 14701 | US | brass care | 76.20 | card |
| 40-20380 | RM-01819 | 02/03/2022 | completed | Paul Payne | 1854 E 10th St | Portland | OR | 97212 | US | flute parts | 27.61 | paypal |
| 40-20381 | RM-01211 | 02/04/2022 | completed | Victoria Coleman | 2273 OAKHILL LN | ASHTABULA | OH | 44004 | US | trombone parts | 78.70 | card |
| 40-20388 | RM-02115 | 02/04/2022 | completed | Rose Wallace | 259 E 13th St | Fairview | PA | 16415 | US | valve oil | 754.81 | card |
| 40-20395 | RM-01780 | 02/05/2022 | completed | Brandon Hart | 82 Walnut Ln, Unit 2B | London | ON | N6A 3Y3 | CA | straps &amp; stands | 139.35 | card |
| 40-20398 | RM-01990 | 02/05/2022 | completed | Wei Miller | 1806 Raspberry Dr | Girard | PA | 16417 | US | marching gear | 72.46 | card |
| 40-20401 | RM-01930 | 02/06/2022 | completed | Megan Harvey | 646 Hershey Pl, Apt 3 | Erie | PA | 16508 | US | method books | 75.76 | paypal |
| 40-20403 | RM-01321 | 02/07/2022 | completed | Pam Cruz | 3385 Oakhill Ln, Apt 2 | Pittsburgh | PA | 15237 | US | strings | 27.47 | wallet |
| 40-20411 | RM-01794 | 02/07/2022 | completed | Carol Anderson | 1118 E 11th St, Apt 4 | Painesville | OH | 44077 | US | stands | 16.10 | card |
| 40-20420 | RM-02474 | 02/08/2022 | completed | Luis Frazier | 2420 Poplar Rd | Ashtabula | OH | 44004 | US | reeds | 770.04 | paypal |
| 40-20421 | RM-01424 | 02/09/2022 | completed | Patricia White | 4744 Franklin Pl. | State College | PA | 16801 | US | sticks &amp; mallets | 63.29 | card |
| 40-20427 | RM-01496 | 02/09/2022 | completed | Harold Youngberg | 130 W 6th St | Jefferson | OH | 44047 | US | drumheads | 11.78 | card |

… (3,024 more rows in the original file)

## school\_call\_notes\_jan-feb\_2026.docx

[Open the file](inputs/school_call_notes_jan-feb_2026.docx) · Word document, 38 KB

*Lisa Gutierrez, school and studio accounts. January and February 2026. Rough notes from my winter call round.*

| Date | Account                      | Notes                                                                                                                                                                                                                   |
|------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1/6  | Blessed Trinity Academy      | Roy Lawson. Happy with service. Wants a quote on 12 music stands in March.                                                                                                                                              |
| 1/6  | Elk Ridge HS                 | Teresa Howard says the Feb concert order arrived with two wrong bow sizes. Mary is sorting it.                                                                                                                          |
| 1/7  | Sugar Hollow HS              | Rebecca Hughes. New uniform budget, nothing for us till fall.                                                                                                                                                           |
| 1/7  | Grand River Bend HS          | Adele Fontaine's last day was before winter break. Took a job with a touring company. New director is Marcus Bell-Ortega, mbellortega@grandriverbend.org. Very nice, wants a reed sampler.                              |
| 1/8  | Tionesta Bend HS             | Left message for Emma Welch. Called back 1/12, all fine.                                                                                                                                                                |
| 1/9  | Harbor Flats district        | Winter guard is back at the Erie fieldhouse through March, so some boxes go to Erie again.                                                                                                                              |
| 1/12 | Sinclair Falls HS            | Bev Lindgren retired at the end of last school year. Sam Itoh runs the whole music office now, sitoh@sinclairfallscsd.org. Bev ordered from R&M right up to her last week, Sam never used it.                           |
| 1/13 | Brightwork Brass             | Slow month. Still owes me a photo of that sousaphone.                                                                                                                                                                   |
| 1/13 | Ellery Point HS              | Nancy Howard on leave until April 6, a sub is covering. Orders still go through Nancy's email, leave it as is.                                                                                                          |
| 1/14 | Conneaut Shore HS            | Tom Reinholt moved to Cussewago Valley HS over the summer. Priya Nair has his old job at Conneaut Shore, pnair@conneautshore.org. She could not get into the school's account because it was set up on Tom's own email. |
| 1/14 | Cussewago Valley HS          | Tom is settled in and ordering. Says the band room is twice the size.                                                                                                                                                   |
| 1/20 | Cassadaga Hills MS           | Jerry Pratt retired in June. Job is still posted, nobody in it. The front office will tell me when someone starts. Sharing the HS band room phone for now.                                                              |
| 1/21 | North Quay HS                | Jason Stewart. Asked again about a volume break on strings. Told Jason I would ask.                                                                                                                                     |
| 1/21 | North Quay orchestra parents | They have their own checkbook and their own fundraiser, asked that their invoices never go to the school office.                                                                                                        |
| 1/22 | Kinzua Christian             | Says they are tax exempt. Asked them to send the form. Nothing yet.                                                                                                                                                     |
| 1/27 | Titus Street Music           | Says R&M never charged them tax. Asked for a resale form. He will look.                                                                                                                                                 |
| 1/28 | Covered Bridge HS            | Harold Youngberg. Two clarinets out for repair, needs pads.                                                                                                                                                             |
| 2/3  | Oil Run HS                   | Phone just rings in the band room. Main office says the band job is filled but could not find me a name. Try again after Presidents Day.                                                                                |
| 2/4  | Walnut Creek HS              | Wei Miller. Spring musical is The Music Man. Will need 20 pairs of white gloves.                                                                                                                                        |
| 2/5  | Chautauqua Ridge Youth Orch. | New season brochure, asked if we would take an ad. Sent to Aaron.                                                                                                                                                       |
| 2/10 | State Line Strings           | Opening a second bench in Westfield this spring, has been shipping some things there already.                                                                                                                           |
| 2/11 | Lake Breeze district         | Business office is short staffed. Asked them for a fresh exemption letter, the one we have is old. They said March.                                                                                                     |

## tax\_certificate\_register.xlsx

[Open the file](inputs/tax_certificate_register.xlsx) · Excel workbook, 8 KB

**Sheet: Certificates**

| Fourth Chair accounts receivable: sales tax certificates on file, both stores. Updated 2/12/2026 DP |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cert ref | Customer account | Name on certificate | State | Form | Signed | Good through | Scan on file | Remarks |
| TX-0108 | RM-01483 | Corner Post Drum Shop | PA | REV-1220 | 2019-04-11 | open | Y |   |
| TX-0109 | RM-01487 | Western Reserve Day School | OH | STEC B | 2019-04-16 | open | Y |   |
| TX-0112 | 100546 | Conneaut Shore School District | PA | REV-1220 | 2019-10-15 | open | Y |   |
| TX-0113 | 101308 | Brightwork Brass Repair LLC | PA | REV-1220 | 2019-10-24 | open | Y |   |
| TX-0115 | RM-01334 | Elk Ridge School District | PA | REV-1220 | 2020-01-25 | open | Y | came over from R&amp;M file |
| TX-0118 | 101542 | Blessed Trinity Academy | PA | REV-1220 | 2020-02-16 | open | Y |   |
| TX-0119 | 101014 | Walnut Creek Area School District | PA | REV-1220 | 2020-04-01 | open | Y |   |
| TX-0122 | RM-02399 | State Line Strings &amp; Repair | PA | REV-1220 | 2020-05-20 | open | Y |   |
| TX-0123 | RM-02503 | Vineyard Lake Central School District | NY | Gov't exemption letter | 2020-06-05 | open | Y | faxed by treasurer |
| TX-0125 | 104110 | Lake Breeze Central School District | NY | Gov't exemption letter | 2020-08-30 | 2023-08-30 | Y |   |
| TX-0128 | 100235 | Grand River Bend Local Schools | OH | STEC B | 2020-09-29 | open | Y |   |
| TX-0129 | 100741 | St. Casimir Parish Music Ministry | PA | REV-1220 | 2020-10-01 | 2025-09-30 | Y |   |
| TX-0131 | 102813 | Ellery Point Central School District | NY | Gov't exemption letter | 2020-10-17 | open | Y |   |
| TX-0134 | RM-01674 | Elk Ridge School District | PA | REV-1220 | 2020-12-04 | open | Y | came over from R&amp;M file |
| TX-0136 | 101195 | Sinclair Falls Central School District | NY | Gov't exemption letter | 2021-01-15 | open | Y |   |
| TX-0138 | RM-01710 | Laurel Gap School District | PA | REV-1220 | 2021-02-05 | open | Y | came over from R&amp;M file |
| TX-0140 | 104102 | French Street Fife &amp; Drum Corps | PA | REV-1220 | 2021-02-06 | open | Y |   |
| TX-0142 | 100268 | Walnut Creek Area School District | PA | REV-1220 | 2021-04-30 | open | Y | faxed by treasurer |
| TX-0143 | 104553 | Tionesta Bend School District | PA | REV-1220 | 2021-05-04 | open | Y |   |
| TX-0146 | 104316 | Cussewago Valley School District | PA | REV-1220 | 2021-05-28 | open | Y |   |
| TX-0148 | 100510 | Otto Valley Central School District | PA | REV-1220 | 2021-09-14 | open | Y |   |
| TX-0150 | 102617 | Elk Ridge School District | PA | REV-1220 | 2021-10-08 | open | Y |   |
| TX-0152 | 100490 | Sugar Hollow Area School District | PA | REV-1220 | 2022-03-23 | open | Y |   |
| TX-0154 | 104052 | Oil Run Area School District | PA | REV-1220 | 2022-07-13 | open | Y |   |
| TX-0155 | 101442 | Laurel Gap School District | PA | REV-1220 | 2022-08-22 | open | Y |   |
| TX-0157 | 101252 | Cassadaga Hills Central School District | NY | Gov't exemption letter | 2023-02-07 | open | Y |   |
| TX-0160 | 103410 | Ashtabula Harbor Strings | OH | STEC B | 2023-02-12 | open | Y |   |
| TX-0162 | RM-01990 | Walnut Creek Area School District | PA | REV-1220 | 2023-02-17 | open | Y | came over from R&amp;M file |
| TX-0164 | RM-02368 | Chautauqua Ridge Youth Orchestra | NY | ST-119.1 | 2023-03-17 | open | Y |   |
| TX-0165 | RM-02471 | Laurel Gap Band Boosters Inc | PA | REV-1220 | 2023-03-18 | open | Y | own exempt no. on form |
| TX-0168 | 100989 | Harbor Flats City Schools | OH | STEC B | 2023-06-29 | open | Y |   |
| TX-0170 | 105051 | Covered Bridge Local School District | OH | STEC B | 2023-08-13 | open | Y |   |
| TX-0172 | 100989 | Harbor Flats City Schools | PA | REV-1220 | 2024-02-06 | open | Y | Marching band winters at the Erie fieldhouse, ships there too |
| TX-0173 | RM-01820 | Bayfront Arts Charter School | PA | REV-1220 | 2024-02-21 | open | Y |   |
| TX-0176 | RM-01173 | Hollow Reed Music | NY | ST-120 | 2024-04-17 | open | Y |   |
| TX-0178 | 104292 | Canadaway Guitar &amp; Band | NY | ST-120 | 2024-07-09 | open | Y |   |
| TX-0180 | 104704 | North Quay Orchestra Parents Assoc. | PA | REV-1220 | 2024-09-03 | open | Y | own exempt no. on form |
| TX-0181 | 100791 | Bemus Bay Violin Studio | NY | ST-120 | 2024-11-08 | open | Y |   |
| TX-0183 | 104456 | Vineyard Lake Central School District | NY | Gov't exemption letter | 2024-11-09 | open | Y |   |
| TX-0186 | 101771 | North Quay School District | PA | REV-1220 | 2024-12-03 | open | Y |   |
| TX-0188 | 101674 | Allegany Heights Academy | NY | ST-119.1 | 2025-06-08 | open | Y |   |
| TX-0189 | 100446 | Gem City Community Concert Band | PA | REV-1220 | 2025-09-03 | open | Y |   |
