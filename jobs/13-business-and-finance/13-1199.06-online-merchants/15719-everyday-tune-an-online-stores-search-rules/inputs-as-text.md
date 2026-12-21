# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WS-07\_site\_search\_rules\_and\_review.docx

[Open the file](inputs/WS-07_site_search_rules_and_review.docx) · Word document, 39 KB

#### Site Search: Rules and Monthly Review

Mockingbird Door & Hardware, Inc. \| Web store procedure WS-07, rev. 5 \| Layla Schultz \| November 2, 2026

##### 1. How the store search works

Smart Match was turned off on November 1, 2026 because it was swapping digits in part numbers and showing customers the wrong item. The search now matches exact words. It does not guess at spelling or meaning, so anything a customer calls by another name has to be covered by a rule.

- A product is shown only if every word of the search is found in its title, brand, SKU, category or keywords. The words can be in any order and in different fields. The Finish column is not searched.

- Only products with status Active are searched, whether or not they are in stock.

- Capitals do not matter. Plural words ending in s or es are treated as singular. This applies only to words made up entirely of letters.

- These words are ignored: a, an, and, for, in, of, on, the, to, with, commercial.

- Hyphens, slashes and decimal points inside a word are kept, so 4-1/2 is one word and 4.5 is a different word. Other punctuation is dropped.

- A word of four or more characters also finds any SKU that begins with it. HX-1601 finds HX-1601-689.

##### 2. Rule types

| **Type** | **What it does**                                                                                                        | **from_terms**         | **to_terms**          |
|----------|-------------------------------------------------------------------------------------------------------------------------|------------------------|-----------------------|
| SPELLING | Replaces the word or phrase with the correct one before anything else happens. The original word is no longer searched. | Wrong spellings        | One correct term      |
| REDIRECT | Sends the customer straight to a page. Works only when the whole search is the same as the term.                        | Search terms           | One path              |
| SYNONYM  | Two-way. A search containing any term in the group also looks for all the others.                                       | All terms in the group | Leave blank           |
| ONEWAY   | A search containing a from-term also looks for the to-terms. A search for a to-term is not affected.                    | What customers type    | What our listings say |

- Rules run in this order: SPELLING, REDIRECT, then SYNONYM and ONEWAY together.

- SPELLING, SYNONYM and ONEWAY also work on part of a longer search. The rest of the words must still match. "Panic bar with lever" looks for "exit device" plus "lever".

- The result of a SYNONYM or ONEWAY rule is not passed on to another SYNONYM or ONEWAY rule. If one search contains terms from two rules, both are applied. Where terms overlap, the longer one is used.

- Plurals and ignored words are handled in rules as they are in searches, so list only the singular.

##### 3. Import file

One CSV file, UTF-8, named search_rules_import_YYYY-MM.csv for the month it goes live. It contains changes only. Rules that are not in the file stay as they are.

| **Column** | **Contents**                                                                               |
|------------|--------------------------------------------------------------------------------------------|
| action     | ADD, UPDATE or DELETE                                                                      |
| rule_id    | Blank for ADD (the system assigns the next number). The existing ID for UPDATE and DELETE. |
| type       | SPELLING, REDIRECT, SYNONYM or ONEWAY. Blank for DELETE.                                   |
| from_terms | Up to 12 terms, separated by \| with no spaces around it. Blank for DELETE.                |
| to_terms   | As in section 2. More than one ONEWAY to-term is separated by \|. Blank for DELETE.        |
| note       | Up to 60 characters                                                                        |

Three lines from the November 3 import:

| **action** | **rule_id** | **type** | **from_terms**                          | **to_terms**             | **note**   |
|------------|-------------|----------|-----------------------------------------|--------------------------|------------|
| DELETE     | R-024       |          |                                         |                          | Oct review |
| ADD        |             | ONEWAY   | passage set\|hall lock\|hallway lock    | passage lock             | Oct review |
| ADD        |             | REDIRECT | installation instruction\|install guide | /installation-templates/ | Oct review |

The importer rejects the whole file if:

- an UPDATE does not restate the full rule, including the terms that are not changing

- a from-term is already in another SYNONYM or ONEWAY rule, or in another REDIRECT

- a REDIRECT goes to anything other than a Live page on the site pages list or the url of an Active product

##### 4. Monthly review

1.  Add the month to the Summary sheet. Use the whole export. Zero-result rate is zero-result searches divided by all searches. Click rate and add-to-cart rate are divided by searches with results. Redirected searches have no result count and are not in either.

2.  Zero results. Put searches that ask for the same thing in one group: plurals, misspellings, other names and longer versions. Decide every group that adds up to 10 or more searches. Smaller groups can be left.

3.  Low clicks. Look at every single term with 25 or more searches, at least one result and a click rate under 15%. Find out what the search is showing and why customers pass over it.

4.  Existing rules. Check that every redirect still goes to a live page. Check whether a live rule is the cause of any low-click term.

5.  Test each new or changed rule against the catalog export before it goes in the file. Enter the number of products the main term of the group will return under Results after, or Redirect. Under Rule enter the existing ID, or New. New rules get their numbers at import.

6.  Save the workbook as search_review_YYYY-MM.xlsx for the month reviewed, with the same sheets as the month before.

##### 5. House practice

- A rule takes customers to what they asked for. If we do not carry it, write no rule and put the group on the Not carried sheet for Purchasing.

- Brands we do not stock are treated the same way. We do not send a search for another maker's name to our own brands. List each brand as its own group, and name the nearest item we carry so Purchasing has it.

- If a product has been discontinued and the catalog names a replacement, redirect the old number to the replacement.

- If the results are right but the item is out of stock, write no rule. Tell Purchasing on the Not carried sheet.

- If an existing rule covers part of a group, update that rule. Do not add a second one beside it.

- Questions about orders, accounts and policies go to the page that answers them.

## catalog\_export\_2026-12-01.csv

[Open the file](inputs/catalog_export_2026-12-01.csv) · CSV table, 66 KB

| sku | title | brand | category | finish | keywords | price | stock\_status | status | replaced\_by | url |
|---|---|---|---|---|---|---|---|---|---|---|
| RA-DC1 | Door Position Switch, Recessed, 3/4 in. | Ridgeway Access | Access Accessories |   |   | 13.50 | In stock | Active |   | /p/ra-dc1 |
| RA-ES1 | Emergency Break Glass Station, Blue | Ridgeway Access | Access Accessories |   |   | 56.50 | In stock | Active |   | /p/ra-es1 |
| RA-KP1 | Access Control Keypad, Outdoor, Surface Mount | Ridgeway Access | Access Accessories |   |   | 137.50 | In stock | Active |   | /p/ra-kp1 |
| RA-KP2 | Access Control Keypad, Prox Reader, Outdoor | Ridgeway Access | Access Accessories |   |   | 195.99 | In stock | Active |   | /p/ra-kp2 |
| RA-PC1 | Prox Card, Clamshell, Pack of 25 | Ridgeway Access | Access Accessories |   |   | 83.95 | In stock | Active |   | /p/ra-pc1 |
| RA-PK1 | Prox Key Fob, Pack of 10 | Ridgeway Access | Access Accessories |   |   | 45.50 | In stock | Active |   | /p/ra-pk1 |
| RA-PS12 | Power Supply, 12/24V DC, 1 Amp | Ridgeway Access | Access Accessories |   |   | 68.25 | In stock | Active |   | /p/ra-ps12 |
| RA-PS24 | Power Supply, 12/24V DC, 4 Amp, Battery Backup | Ridgeway Access | Access Accessories |   |   | 189.25 | Low stock | Active |   | /p/ra-ps24 |
| RA-PT1 | Door Loop, Armored, 18 in. | Ridgeway Access | Access Accessories |   |   | 21.95 | In stock | Active |   | /p/ra-pt1 |
| RA-PT2 | Concealed Power Transfer, 10-Wire | Ridgeway Access | Access Accessories |   |   | 238.25 | In stock | Active |   | /p/ra-pt2 |
| RA-REX1 | Request to Exit Button, Green, Illuminated, 12/24V | Ridgeway Access | Access Accessories |   |   | 63.99 | In stock | Active |   | /p/ra-rex1 |
| RA-REX2 | Request to Exit Button, Pneumatic Timer | Ridgeway Access | Access Accessories |   |   | 97.50 | In stock | Active |   | /p/ra-rex2 |
| RA-REXM | Request to Exit Motion Sensor | Ridgeway Access | Access Accessories |   |   | 91.50 | Low stock | Active |   | /p/ra-rexm |
| RA-TR1 | Plug-In Transformer, 24V AC, 40VA | Ridgeway Access | Access Accessories |   |   | 20.95 | In stock | Active |   | /p/ra-tr1 |
| NW-BB35-652 | Door Hinge, Full Mortise, Ball Bearing, 3-1/2 in. x 3-1/2 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 14.25 | None | Discontinued |   | /p/nw-bb35-652 |
| NW-BB44-640 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4 in., Standard Weight, 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 18.25 | In stock | Active |   | /p/nw-bb44-640 |
| NW-BB44-652 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4 in., Standard Weight, 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 17.50 | In stock | Active |   | /p/nw-bb44-652 |
| NW-BB45-630 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Standard Weight, 630 Satin Stainless Steel | Norwell | Butt Hinges | US32D (630) | stainless | 18.50 | In stock | Active |   | /p/nw-bb45-630 |
| NW-BB45-632 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Standard Weight, 632 Bright Brass | Norwell | Butt Hinges | US3 (632) |   | 18.95 | In stock | Active |   | /p/nw-bb45-632 |
| NW-BB45-640 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Standard Weight, 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 18.99 | Low stock | Active |   | /p/nw-bb45-640 |
| NW-BB45-652 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Standard Weight, 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 18.99 | In stock | Active |   | /p/nw-bb45-652 |
| NW-BB45N-630 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., NRP, 630 Satin Stainless Steel | Norwell | Butt Hinges | US32D (630) | stainless | 22.99 | In stock | Active |   | /p/nw-bb45n-630 |
| NW-BB45N-640 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., NRP, 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 22.95 | In stock | Active |   | /p/nw-bb45n-640 |
| NW-BB45N-652 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., NRP, 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 22.50 | In stock | Active |   | /p/nw-bb45n-652 |
| NW-ELT-652 | Electrified Hinge, 8-Wire, 4-1/2 in. x 4-1/2 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) | power transfer | 187.95 | In stock | Active |   | /p/nw-elt-652 |
| NW-HW45-630 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Heavy Weight, 630 Satin Stainless Steel | Norwell | Butt Hinges | US32D (630) | stainless | 41.25 | Low stock | Active |   | /p/nw-hw45-630 |
| NW-HW45-640 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Heavy Weight, 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 40.99 | In stock | Active |   | /p/nw-hw45-640 |
| NW-HW45-652 | Door Hinge, Full Mortise, Ball Bearing, 4-1/2 in. x 4-1/2 in., Heavy Weight, 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 40.99 | Low stock | Active |   | /p/nw-hw45-652 |
| NW-HW55-630 | Door Hinge, Full Mortise, Ball Bearing, 5 in. x 4-1/2 in., Heavy Weight, 630 Satin Stainless Steel | Norwell | Butt Hinges | US32D (630) | stainless | 52.25 | In stock | Active |   | /p/nw-hw55-630 |
| NW-HW55-652 | Door Hinge, Full Mortise, Ball Bearing, 5 in. x 4-1/2 in., Heavy Weight, 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 51.95 | In stock | Active |   | /p/nw-hw55-652 |
| NW-PB40-640 | Door Hinge, Full Mortise, Plain Bearing, 4 in. x 4 in., 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 7.99 | In stock | Active |   | /p/nw-pb40-640 |
| NW-PB40-652 | Door Hinge, Full Mortise, Plain Bearing, 4 in. x 4 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 7.99 | In stock | Active |   | /p/nw-pb40-652 |
| NW-PB45-632 | Door Hinge, Full Mortise, Plain Bearing, 4-1/2 in. x 4-1/2 in., 632 Bright Brass | Norwell | Butt Hinges | US3 (632) |   | 9.25 | In stock | Active |   | /p/nw-pb45-632 |
| NW-PB45-640 | Door Hinge, Full Mortise, Plain Bearing, 4-1/2 in. x 4-1/2 in., 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 8.50 | In stock | Active |   | /p/nw-pb45-640 |
| NW-PB45-652 | Door Hinge, Full Mortise, Plain Bearing, 4-1/2 in. x 4-1/2 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 9.25 | In stock | Active |   | /p/nw-pb45-652 |
| NW-SC45-630 | Swing Clear Door Hinge, Ball Bearing, 4-1/2 in., 630 Satin Stainless Steel | Norwell | Butt Hinges | US32D (630) | stainless | 57.95 | In stock | Active |   | /p/nw-sc45-630 |
| NW-SC45-652 | Swing Clear Door Hinge, Ball Bearing, 4-1/2 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) | wheelchair clearance | 57.50 | In stock | Active |   | /p/nw-sc45-652 |
| NW-SHIM | Hinge Shim, 4-1/2 in., Pack of 20 | Norwell | Butt Hinges |   |   | 11.50 | In stock | Active |   | /p/nw-shim |
| NW-SP40-640 | Spring Hinge, Self Closing, 4 in. x 4 in., 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 27.99 | In stock | Active |   | /p/nw-sp40-640 |
| NW-SP40-652 | Spring Hinge, Self Closing, 4 in. x 4 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 27.99 | Low stock | Active |   | /p/nw-sp40-652 |
| NW-SP45-640 | Spring Hinge, Self Closing, 4-1/2 in. x 4-1/2 in., 640 Dark Bronze | Norwell | Butt Hinges | US10B (640) |   | 31.25 | In stock | Active |   | /p/nw-sp45-640 |
| NW-SP45-652 | Spring Hinge, Self Closing, 4-1/2 in. x 4-1/2 in., 652 Satin Chrome | Norwell | Butt Hinges | US26D (652) |   | 30.99 | In stock | Active |   | /p/nw-sp45-652 |
| HX-A1-689 | Door Closer Arm, Regular, Non Hold Open, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) | replacement | 34.25 | Low stock | Active |   | /p/hx-a1-689 |
| HX-A1-690 | Door Closer Arm, Regular, Non Hold Open, 690 Dark Bronze | Halstrom | Closer Arms &amp; Parts | Painted (690) | replacement | 33.99 | In stock | Active |   | /p/hx-a1-690 |
| HX-A2-689 | Door Closer Arm, Friction Hold Open, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) | replacement | 45.99 | In stock | Active |   | /p/hx-a2-689 |
| HX-A2-690 | Door Closer Arm, Friction Hold Open, 690 Dark Bronze | Halstrom | Closer Arms &amp; Parts | Painted (690) | replacement | 45.95 | In stock | Active |   | /p/hx-a2-690 |
| HX-A3-689 | Door Closer Arm, Heavy Duty Parallel, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) | replacement | 57.50 | In stock | Active |   | /p/hx-a3-689 |
| HX-A3-690 | Door Closer Arm, Heavy Duty Parallel, 690 Dark Bronze | Halstrom | Closer Arms &amp; Parts | Painted (690) | replacement | 57.99 | In stock | Active |   | /p/hx-a3-690 |
| HX-A4-689 | Door Closer Arm, Spring Stop, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) | replacement | 92.25 | In stock | Active |   | /p/hx-a4-689 |
| HX-A4-690 | Door Closer Arm, Spring Stop, 690 Dark Bronze | Halstrom | Closer Arms &amp; Parts | Painted (690) | replacement | 91.99 | In stock | Active |   | /p/hx-a4-690 |
| HX-BL1-689 | Blade Stop Spacer, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 12.50 | In stock | Active |   | /p/hx-bl1-689 |
| HX-CV16-689 | Closer Cover, Plastic, HX-1601 Series, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 21.25 | In stock | Active |   | /p/hx-cv16-689 |
| HX-CV17-689 | Closer Cover, Metal, HX-1750 Series, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 43.50 | In stock | Active |   | /p/hx-cv17-689 |
| HX-DP16-689 | Drop Plate for HX-1601 Series, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 28.50 | In stock | Active |   | /p/hx-dp16-689 |
| HX-DP17-689 | Drop Plate for HX-1750 Series, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 35.99 | In stock | Active |   | /p/hx-dp17-689 |
| HX-PB16-689 | Parallel Arm Bracket, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 17.99 | In stock | Active |   | /p/hx-pb16-689 |
| HX-SH1-689 | Arm Shoe, Long Rod, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 15.50 | In stock | Active |   | /p/hx-sh1-689 |
| HX-SP1-689 | Closer Screw Pack, Wood and Machine Screws, 689 Aluminum | Halstrom | Closer Arms &amp; Parts | Painted (689) |   | 11.25 | In stock | Active |   | /p/hx-sp1-689 |
| NW-780-83-628 | Continuous Hinge, Geared Aluminum, Full Mortise, 83 in., 628 Clear Aluminum | Norwell | Continuous Hinges | US28 (628) | door | 127.95 | In stock | Active |   | /p/nw-780-83-628 |

… (367 more rows in the original file)

## search\_review\_2026-10.xlsx

[Open the file](inputs/search_review_2026-10.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| Site search review: October 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Month | Total searches | Zero-result searches | Zero-result rate | Redirected searches | Searches with results | Searches with a click | Click rate | Searches with add to cart | Add-to-cart rate |
| Jun 2026 | 11418 | 914 | 0.08 | 2261 | 8243 | 4190 | 0.5083 | 988 | 0.1199 |
| Jul 2026 | 11902 | 976 | 0.082 | 2304 | 8622 | 4398 | 0.5101 | 1041 | 0.1207 |
| Aug 2026 | 12577 | 969 | 0.077 | 2482 | 9126 | 4702 | 0.5152 | 1127 | 0.1235 |
| Sep 2026 | 12248 | 992 | 0.081 | 2377 | 8879 | 4529 | 0.5101 | 1063 | 0.1197 |
| Oct 2026 | 12861 | 1016 | 0.079 | 2489 | 9356 | 4743 | 0.5069 | 1120 | 0.1197 |
| Prepared by L. Schultz, November 2, 2026. Rules imported by G. Hart, November 3, 2026. |   |   |   |   |   |   |   |   |   |

**Sheet: Zero results**

| Searches that returned nothing: groups with 10 or more searches |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Group | Search terms in group | Searches | What the customer wants | Decision | Rule | Results after | Notes |
| Barn door hardware | barn door hardware; barn door track; barn door kit | 61 | Sliding barn door track and hangers | Not carried |   |   |   |
| Schlage | schlage; schlage nd80; schlage keypad | 58 | Schlage brand locks | Not carried |   |   |   |
| Von Duprin | von duprin; von duprin 99; von duprin 98 | 52 | Von Duprin brand exit devices | Not carried |   |   |   |
| Hollow metal doors | hollow metal door; hollow metal door frame; metal door frame | 43 | Doors and frames | Not carried |   |   |   |
| LCN | lcn 4040xp; lcn; lcn 4040 | 41 | LCN brand closers | Not carried |   |   |   |
| Padlocks | padlock; padlocks | 38 | Padlocks | Not carried |   |   |   |
| Smart locks | smart lock; wifi door lock; bluetooth lock | 33 | App-controlled locks | Not carried |   |   | Our electronic pushbutton locks have no app |
| Passage set | passage set; hall lock; hallway lock | 32 | Passage function lever locks | New rule | R-032 | 12 |   |
| Cabinet hinges | cabinet hinges; cabinet hinge | 31 | Kitchen cabinet hinges | Not carried |   |   |   |
| Exit button | exit button; push to exit; rex button | 30 | Request to exit buttons | New rule | R-030 | 2 |   |
| Garage door | garage door opener; garage door springs | 29 | Residential garage door parts | Not carried |   |   |   |
| Patio door lock | sliding glass door lock; patio door lock | 24 | Patio door locks and handles | Not carried |   |   |   |
| Matte black | matte black; matte black door handle | 23 | 622 Flat Black finish | New rule | R-031 | 13 |   |
| Installation instructions | installation instructions; install guide | 19 | Instruction sheets and templates | New rule | R-033 | Redirect |   |
| Threshold misspelled | threshhold; thresh hold; door threshhold | 17 | Thresholds | New rule | R-034 | 16 |   |

**Sheet: Low clicks**

| Searches with results but few clicks: 25 or more searches, click rate under 15% |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Search term | Searches | Results | Click rate | What is wrong | Decision | Rule | Results after |
| deadbolt | 109 | 127 | 0.1284 | Results are mostly lever locks and latches | Watch, look again in November |   |   |
| access control | 28 | 2 | 0.1071 | Customers want full systems. We carry one keypad and one keypad with reader. | No action |   |   |

**Sheet: Existing rules**

| Changes to rules already live |   |   |   |
|---|---|---|---|
| Rule | What is wrong | Change | Evidence |
| R-024 | Sends "memorial day" and "holiday sale" to a page taken down in June | DELETE | 6 searches in October, 5 left the site |

**Sheet: Not carried**

| Goods customers searched for that we do not carry: for T. Warren, Purchasing |   |   |   |   |
|---|---|---|---|---|
| Item | Search terms | Searches | Nearest item we carry | Purchasing reply |
| Barn door hardware | barn door hardware; barn door track; barn door kit | 61 | None | Not planned |
| Schlage | schlage; schlage nd80; schlage keypad | 58 | Kingsport Lock KP-80 lever locks | Not opening a Schlage account this year |
| Von Duprin | von duprin; von duprin 99; von duprin 98 | 52 | Brantley BR-9500 exit devices | Asked distributor for terms |
| Hollow metal doors | hollow metal door; hollow metal door frame; metal door frame | 43 | None | Freight too high for us |
| LCN | lcn 4040xp; lcn; lcn 4040 | 41 | Halstrom HX-1601 closers | See Von Duprin, same distributor |
| Padlocks | padlock; padlocks | 38 | None | Getting a quote |
| Smart locks | smart lock; wifi door lock; bluetooth lock | 33 | Tekkey TK-500 electronic pushbutton lock | Will review in Q1 |
| Cabinet hinges | cabinet hinges; cabinet hinge | 31 | None | Not our trade |
| Garage door | garage door opener; garage door springs | 29 | None | Not our trade |
| Patio door lock | sliding glass door lock; patio door lock | 24 | None | Not planned |

## search\_rules\_live\_2026-12-01.csv

[Open the file](inputs/search_rules_live_2026-12-01.csv) · CSV table, 2 KB

| rule\_id | type | from\_terms | to\_terms | created | updated\_by | note |
|---|---|---|---|---|---|---|
| R-001 | SYNONYM | exit device\|panic bar |   | 2023-02-14 | L. Schultz | Customers say panic bar |
| R-002 | SYNONYM | lever\|handle |   | 2023-02-14 | L. Schultz |   |
| R-003 | SYNONYM | lock\|latch\|deadbolt |   | 2023-03-06 | T. Stewart | So lock searches show everything |
| R-005 | REDIRECT | hinge\|door hinge\|butt hinge | /butt-hinges/ | 2023-03-06 | L. Schultz |   |
| R-006 | REDIRECT | door closer\|closer | /door-closers/ | 2023-03-06 | L. Schultz |   |
| R-008 | REDIRECT | return | /returns/ | 2023-05-22 | L. Schultz |   |
| R-009 | REDIRECT | shipping\|shipping cost\|freight | /shipping/ | 2023-05-22 | L. Schultz |   |
| R-010 | REDIRECT | contact\|contact us | /contact/ | 2023-05-22 | L. Schultz |   |
| R-011 | SPELLING | hindge\|hinje\|henge | hinge | 2023-08-15 | L. Schultz |   |
| R-012 | SPELLING | astrigal\|astragle | astragal | 2023-08-15 | L. Schultz |   |
| R-014 | SYNONYM | satin chrome\|brushed chrome |   | 2024-01-09 | L. Schultz |   |
| R-015 | ONEWAY | closet lock\|supply room lock | storeroom lock | 2024-01-09 | L. Schultz |   |
| R-016 | ONEWAY | bathroom lock\|restroom lock | privacy lock | 2024-01-09 | L. Schultz |   |
| R-017 | SYNONYM | stainless\|satin stainless |   | 2024-04-18 | T. Stewart |   |
| R-018 | REDIRECT | exit alarm\|door alarm | /p/ra-ea100 | 2024-04-18 | L. Schultz |   |
| R-020 | REDIRECT | automatic door bottom\|auto door bottom | /automatic-door-bottoms/ | 2024-09-11 | L. Schultz |   |
| R-021 | ONEWAY | foot pull\|toe pull | hands free foot pull | 2024-09-11 | L. Schultz |   |
| R-022 | ONEWAY | door release\|electric latch release | electric strike | 2025-02-05 | L. Schultz |   |
| R-023 | SYNONYM | armor plate\|armour plate |   | 2025-02-05 | L. Schultz |   |
| R-025 | REDIRECT | track order\|order status | /account/orders/ | 2025-06-10 | L. Schultz |   |
| R-026 | ONEWAY | self closing hinge\|spring loaded hinge | spring hinge | 2025-06-10 | L. Schultz |   |
| R-027 | ONEWAY | handicap threshold\|wheelchair ramp | threshold ramp | 2025-10-07 | L. Schultz |   |
| R-028 | REDIRECT | clearance\|sale\|closeout | /fall-sale/ | 2026-09-21 | T. Stewart | Fall promotion |
| R-029 | ONEWAY | door sweep brush\|brush sweep | nylon brush door sweep | 2026-10-06 | L. Schultz | Sep review |
| R-030 | ONEWAY | exit button\|rex button\|push to exit | request to exit button | 2026-11-03 | L. Schultz | Oct review |
| R-031 | SYNONYM | matte black\|flat black |   | 2026-11-03 | L. Schultz | Oct review |
| R-032 | ONEWAY | passage set\|hall lock\|hallway lock | passage lock | 2026-11-03 | L. Schultz | Oct review |
| R-033 | REDIRECT | installation instruction\|install guide | /installation-templates/ | 2026-11-03 | L. Schultz | Oct review |
| R-034 | SPELLING | thresh hold\|threshhold | threshold | 2026-11-03 | L. Schultz | Oct review |

## site\_pages\_2026-12-01.csv

[Open the file](inputs/site_pages_2026-12-01.csv) · CSV table, 3 KB

| path | page\_type | title | status | last\_edited |
|---|---|---|---|---|
| / | Home | Mockingbird Door &amp; Hardware: Commercial Door Hardware Online | Live | 2026-12-01 |
| /exit-devices/ | Category | Exit Devices | Live | 2026-06-15 |
| /exit-device-trim-parts/ | Category | Exit Device Trim &amp; Parts | Live | 2026-06-15 |
| /door-closers/ | Category | Door Closers | Live | 2026-06-15 |
| /closer-arms-parts/ | Category | Closer Arms &amp; Parts | Live | 2026-06-15 |
| /cylindrical-locks/ | Category | Cylindrical Locks | Live | 2026-06-15 |
| /mortise-locks/ | Category | Mortise Locks | Live | 2026-06-15 |
| /deadbolts/ | Category | Deadbolts | Live | 2026-06-15 |
| /pushbutton-locks/ | Category | Pushbutton Locks | Live | 2026-06-15 |
| /cylinders-cores/ | Category | Cylinders &amp; Cores | Live | 2026-06-15 |
| /butt-hinges/ | Category | Butt Hinges | Live | 2026-06-15 |
| /continuous-hinges/ | Category | Continuous Hinges | Live | 2026-06-15 |
| /electric-strikes/ | Category | Electric Strikes | Live | 2026-06-15 |
| /electromagnetic-locks/ | Category | Electromagnetic Locks | Live | 2026-06-15 |
| /access-accessories/ | Category | Access Accessories | Live | 2026-06-15 |
| /low-energy-operators/ | Category | Low Energy Operators | Live | 2026-06-15 |
| /door-stops-holders/ | Category | Door Stops &amp; Holders | Live | 2026-06-15 |
| /protection-plates/ | Category | Protection Plates | Live | 2026-06-15 |
| /push-pull-hardware/ | Category | Push &amp; Pull Hardware | Live | 2026-06-15 |
| /thresholds/ | Category | Thresholds | Live | 2026-06-15 |
| /gasketing/ | Category | Gasketing | Live | 2026-06-15 |
| /door-bottoms-sweeps/ | Category | Door Bottoms &amp; Sweeps | Live | 2026-06-15 |
| /flush-bolts-coordinators/ | Category | Flush Bolts &amp; Coordinators | Live | 2026-06-15 |
| /strikes-latch-guards/ | Category | Strikes &amp; Latch Guards | Live | 2026-06-15 |
| /door-accessories/ | Category | Door Accessories | Live | 2026-06-15 |
| /storefront-hardware/ | Category | Storefront Door Hardware | Live | 2026-06-15 |
| /automatic-door-bottoms/ | Category | Automatic Door Bottoms (merged into Door Bottoms &amp; Sweeps) | Unpublished | 2026-11-06 |
| /locks/ | Hub | Commercial Door Locks: Choose by Type | Live | 2026-09-22 |
| /hinges/ | Hub | Door Hinges: Choose by Type | Live | 2026-09-22 |
| /clearance/ | Promotion | Clearance and Open Box | Live | 2026-12-01 |
| /fall-sale/ | Promotion | Fall Sale 2026 | Unpublished | 2026-11-04 |
| /black-friday/ | Promotion | Black Friday Week 2026 | Unpublished | 2026-12-01 |
| /returns/ | Information | Returns and Exchanges | Live | 2026-03-11 |
| /shipping/ | Information | Shipping and Freight | Live | 2026-08-04 |
| /contact/ | Information | Contact Us | Live | 2026-03-11 |
| /tax-exempt/ | Information | Tax Exempt and Resale Purchases | Live | 2026-01-20 |
| /net-terms/ | Information | Net 30 Terms and Credit Application | Live | 2026-01-20 |
| /w9-company-documents/ | Information | W-9 and Company Documents | Live | 2026-01-20 |
| /installation-templates/ | Information | Installation Instructions and Door Templates | Live | 2026-10-28 |
| /warranty/ | Information | Warranty Claims | Live | 2025-11-13 |
| /about/ | Information | About Mockingbird | Live | 2025-11-13 |
| /privacy/ | Information | Privacy Policy | Live | 2025-11-13 |
| /terms/ | Information | Terms of Sale | Live | 2025-11-13 |
| /account/orders/ | Account | My Orders and Tracking | Live | 2026-06-15 |
| /account/quotes/ | Account | My Quotes | Live | 2026-06-15 |
| /guides/door-handing/ | Guide | How to Tell the Handing of a Door | Live | 2025-09-30 |
| /guides/finish-codes/ | Guide | Hardware Finish Codes: US and BHMA Numbers | Live | 2025-09-30 |
| /guides/measure-hinges/ | Guide | How to Measure a Door Hinge | Live | 2026-02-17 |
| /guides/closer-sizing/ | Guide | Choosing a Door Closer Size | Live | 2026-02-17 |

## site\_search\_terms\_2026-11.csv

[Open the file](inputs/site_search_terms_2026-11.csv) · CSV table, 20 KB

| search\_term | searches | results\_returned | searches\_with\_click | searches\_with\_add\_to\_cart | exits\_after\_search | redirected\_to |
|---|---|---|---|---|---|---|
| door closer | 409 |   |   |   | 75 | /door-closers/ |
| panic bar | 328 | 49 | 180 | 47 | 83 |   |
| hinges | 235 |   |   |   | 56 | /butt-hinges/ |
| exit device | 187 | 49 | 126 | 29 | 29 |   |
| door lock | 163 | 83 | 16 | 4 | 79 |   |
| door hinges | 160 |   |   |   | 40 | /butt-hinges/ |
| mortise lock | 145 | 23 | 95 | 26 | 24 |   |
| door closers | 130 |   |   |   | 29 | /door-closers/ |
| electric strike | 130 | 11 | 70 | 12 | 35 |   |
| door handle | 119 | 56 | 63 | 19 | 30 |   |
| deadbolt | 118 | 127 | 9 | 1 | 49 |   |
| door sweep | 117 | 14 | 67 | 17 | 25 |   |
| threshold | 113 | 16 | 50 | 12 | 28 |   |
| kick plate | 107 | 15 | 63 | 15 | 26 |   |
| commercial door closer | 104 |   |   |   | 21 | /door-closers/ |
| door stop | 104 | 39 | 11 | 3 | 45 |   |
| hinge | 102 |   |   |   | 16 | /butt-hinges/ |
| push bar | 96 | 4 | 5 | 1 | 42 |   |
| door hinge | 95 |   |   |   | 19 | /butt-hinges/ |
| continuous hinge | 92 | 10 | 48 | 10 | 26 |   |
| mortise cylinder | 87 | 8 | 46 | 6 | 28 |   |
| door threshold | 79 | 15 | 34 | 11 | 29 |   |
| door knob | 76 | 5 | 41 | 8 | 18 |   |
| storeroom lock | 75 | 11 | 39 | 9 | 14 |   |
| strike plate | 75 | 7 | 32 | 14 | 18 |   |
| door closure | 72 | 0 | 0 | 0 | 34 |   |
| rim cylinder | 71 | 4 | 31 | 7 | 20 |   |
| rim exit device | 71 | 20 | 44 | 13 | 10 |   |
| door handles | 69 | 56 | 26 | 5 | 23 |   |
| push plate | 67 | 11 | 34 | 10 | 14 |   |
| spring hinge | 66 | 4 | 35 | 9 | 13 |   |
| mag lock | 64 | 0 | 0 | 0 | 38 |   |
| lever lock | 63 | 52 | 36 | 9 | 14 |   |
| door holder | 62 | 28 | 34 | 5 | 15 |   |
| exit devices | 62 | 49 | 33 | 5 | 17 |   |
| ball bearing hinge | 59 | 16 | 27 | 8 | 17 |   |
| magnetic door holder | 59 | 3 | 24 | 5 | 15 |   |
| panic bars | 59 | 49 | 39 | 8 | 9 |   |
| crash bar | 58 | 0 | 0 | 0 | 32 |   |
| door pull | 58 | 13 | 37 | 6 | 14 |   |
| door locks | 57 | 83 | 7 | 0 | 24 |   |
| flush bolt | 57 | 9 | 24 | 8 | 22 |   |
| keypad door lock | 57 | 0 | 0 | 0 | 30 |   |
| closer | 53 |   |   |   | 9 | /door-closers/ |
| astragal | 52 | 3 | 35 | 10 | 6 |   |
| weather stripping | 52 | 0 | 0 | 0 | 28 |   |
| commercial door handle | 51 | 56 | 21 | 3 | 14 |   |
| hx-1601 | 51 | 14 | 26 | 8 | 13 |   |
| self closing hinge | 51 | 4 | 30 | 9 | 8 |   |
| classroom lock | 50 | 14 | 31 | 7 | 10 |   |
| kick plates | 50 | 15 | 34 | 10 | 7 |   |
| latch guard | 50 | 14 | 33 | 8 | 9 |   |
| keypad lock | 49 | 0 | 0 | 0 | 29 |   |
| door stops | 48 | 39 | 5 | 1 | 20 |   |
| panic hardware | 47 | 0 | 0 | 0 | 22 |   |
| door sweeps | 46 | 14 | 14 | 5 | 14 |   |
| keypad | 46 | 2 | 26 | 9 | 11 |   |
| magnetic door lock | 46 | 0 | 0 | 0 | 26 |   |
| overhead stop | 45 | 5 | 19 | 7 | 10 |   |

… (719 more rows in the original file)
