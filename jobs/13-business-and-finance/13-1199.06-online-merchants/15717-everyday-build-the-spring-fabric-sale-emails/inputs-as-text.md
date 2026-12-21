# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## email\_house\_guide.pdf

[Open the file](inputs/email_house_guide.pdf) · PDF, 50 KB

```
--- page 1 of 3 ---
Email House Guide
Applies to every promotional and newsletter send. Order and shipping messages have their own templates.
Kept by Olivia Mason; list rules by Cheyenne Edwards.
1. How we sound
One person who sews talking to another. Plain, specific, useful. Say what the project is and what it takes.
Second person, short paragraphs. No exclamation points, no all caps, no emoji, no puns in subject lines.
Give the numbers: yards, widths, prices, dates. Leave out "hurry", "don't miss out" and "best ever".
Greeting is optional. If you use one it is Hi {{first_name|there}},
2. What we can say about fabric
Say
Do not say
Water-repellent
Waterproof
Resists fading; give the warranty in years
Fade-proof, never fades, lifetime
Mildew-resistant (Galloo only)
Mildew-proof
"About 6 yards", with a link to the yardage
calculator
Yardage as a guarantee
Facts come from the "Line facts" tab of the item export. Margin, stock counts and sales history stay in the
building.
3. Subject line and preheader
Subject: 45 characters or fewer. Preheader: 40 to 90 characters, and it adds something the subject did
not say.
Every promotional send carries two subject lines, A and B. The platform tests them on 20% of the list and
sends the winner to the rest. Make them two different approaches, not two wordings of one.
4. Layout
Harbor navy
#1F3A4D
Thread rust
#B5522B
Canvas cream
#F5EFE3
Text
#2B2B2B
Small print
#5E6A70
Start from email_shell.html. Header, footer and phone styles are done; leave them alone.
600 px wide, tables for layout, styles inline. No scripts, web fonts, background images or forms. Outlook
on Windows is still about one open in nine.
Headings Georgia, 26 to 30 px, navy. Body Arial, 16 px on 24 px, text color. Nothing under 12 px.
Order: hero image, headline, short lead, offer and button, fabric tiles, how-to or planning help, closing
button.
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
Henderson Harbor Canvas Supply | Email House Guide, rev. February 2026
1

--- page 2 of 3 ---
One main call to action, repeated at most once. Buttons are a colored table cell with live text, rust with
white bold type, at least 44 px tall. Never an image.
Fabric tiles: swatch, line and color, regular price struck through, sale price, link. Two or three across; they
stack on phones.
Prices, dates and codes are always live text. Every image has alt text that would make sense on its own.
Swatches and heroes are supplied at double size; set the width in the HTML.
HTML file under 100 KB (Gmail clips after that). Images under 800 KB in all.
5. Links
Every link to our site in the body carries these four tags. Header, footer and {{ }} links do not.
Tag
Value
utm_source
newsletter
utm_medium
email
utm_campaign
Send date and campaign name, e.g. 20260310_swatch_offer
utm_content
Version and position, e.g. marine_hero, marine_tile3, home_button2
6. Terms on promotional sends
In the small-print block of the shell: code, start and end with time zone, what is included, what is not,
shipping threshold and where it applies, and the cut-fabric return rule. Plain sentences.
7. Who gets a retail promotional send
Status is Subscribed. Pending people never confirmed, so they are not mailed.
An unsubscribe or complaint covers the address, however many records it sits on.
One email per address. Upper and lower case are the same address. Where an address has more than
one record, use the one with the latest open.
US and Retail only. Trade has its own price list, and Canada gets its own send.
Signed up, opened or ordered in the 12 months before the send date.
Then any hold-outs on the offer sheet.
• 
• 
• 
• 
• 
• 
• 
• 
• 
• 
Henderson Harbor Canvas Supply | Email House Guide, rev. February 2026
2

--- page 3 of 3 ---
8. Handoff
File
Notes
marine.html, home.html
Image paths relative, images/filename.jpg. The platform hosts
them on import.
images/
Only what the two emails use, file names unchanged.
marine.txt, home.txt
First three lines: SUBJECT A: SUBJECT B: PREHEADER:. Then the
plain-text email, same offer and links as the HTML, with terms,
mailing address, {{preferences_url}} and {{unsubscribe_url}}
at the end.
sendlist_YYYYMMDD.csv
Columns email,first_name,version. Version is marine or home.
Leave the name empty if we don't have one; tidy names in all
capitals or all lower case. Customer data, so it travels next to the zip
and not inside it.
Marvin Carpenter imports everything and runs the seed test the day before the send.
Henderson Harbor Canvas Supply | Email House Guide, rev. February 2026
3
```

## email\_results\_apr25-mar26.csv

[Open the file](inputs/email_results_apr25-mar26.csv) · CSV table, 2 KB

| send\_date | campaign | audience | subject\_line | delivered | unique\_opens | unique\_clicks | orders | revenue | unsubscribes |
|---|---|---|---|---|---|---|---|---|---|
| 2025-04-15 | Spring canvas sale 15% | All US retail | 15% off marine canvas through April 27 | 6019 | 2098 | 245 | 28 | 4314.63 | 13 |
| 2025-04-29 | New Wellesley colors | All US retail | Something new is in bloom | 6048 | 1549 | 91 | 4 | 391.47 | 15 |
| 2025-05-08 | Memorial Day cushions | All US retail | Re-cover four chair cushions by Memorial Day | 6042 | 2207 | 235 | 21 | 2358.18 | 10 |
| 2025-05-20 | Free shipping weekend | All US retail | FREE SHIPPING!!! THIS WEEKEND ONLY | 6136 | 1628 | 136 | 11 | 1122.18 | 37 |
| 2025-06-03 | Bimini how-to | All US retail | How much canvas a 3-bow bimini takes | 6153 | 2233 | 274 | 19 | 3023.16 | 9 |
| 2025-06-17 | Window vinyl | All US retail | Can you see clearly now? | 6161 | 1512 | 82 | 4 | 357.78 | 14 |
| 2025-07-08 | Cushion sale 20% | All US retail | 20% off cushion fabric ends Sunday | 6207 | 2243 | 246 | 30 | 3277.70 | 16 |
| 2025-07-22 | Summer check-in | All US retail | Sew much sunshine | 6307 | 1483 | 71 | 3 | 255.97 | 18 |
| 2025-08-12 | Thread and needles | All US retail | Which thread to use on outdoor fabric | 6317 | 2250 | 214 | 14 | 972.87 | 8 |
| 2025-09-09 | Winter cover | All US retail | Cover yards for a 16, 18 or 20 ft boat | 6317 | 2347 | 275 | 26 | 7504.97 | 9 |
| 2025-09-23 | Fall canvas sale 15% | All US retail | 15% off winter cover canvas, 10 days | 6393 | 2192 | 267 | 32 | 8547.56 | 14 |
| 2025-10-14 | Last call covers | All US retail | Don't get left out in the cold | 6414 | 1615 | 103 | 7 | 1519.10 | 17 |
| 2025-11-11 | Porch pillows | All US retail | Four porch pillows from 2.5 yards | 6434 | 2371 | 230 | 18 | 1552.56 | 10 |
| 2025-11-28 | Black Friday | All US retail | 20% off every fabric by the yard, 4 days | 6526 | 2213 | 308 | 40 | 5564.44 | 25 |
| 2025-12-09 | Gift cards | All US retail | The perfect gift for the maker in your life | 6537 | 1688 | 80 | 5 | 334.82 | 17 |
| 2026-01-13 | New year projects | All US retail | New year, new you, new canvas | 6614 | 1604 | 85 | 4 | 374.09 | 21 |
| 2026-01-27 | Zipper guide | All US retail | How to replace a zipper in a canvas cover | 6609 | 2428 | 254 | 17 | 1074.67 | 8 |
| 2026-02-10 | Pattern your bimini | Marine | Pattern a bimini before launch day | 3178 | 1333 | 181 | 15 | 2431.06 | 3 |
| 2026-02-12 | Cushion yardage | Home | Yards for chairs, chaises and porch swings | 3515 | 1390 | 182 | 15 | 1512.78 | 4 |
| 2026-02-24 | Presidents week | All US retail | Big savings inside | 6759 | 1764 | 130 | 10 | 1195.66 | 24 |
| 2026-03-10 | Swatch offer | Marine | Six canvas swatches for \$6 | 3229 | 1298 | 175 | 24 | 345.81 | 3 |
| 2026-03-12 | Swatch offer | Home | Six cushion swatches for \$6 | 3606 | 1427 | 188 | 26 | 334.83 | 4 |
| 2026-03-24 | Teal and Harbor Red | All US retail | Two new colors: Teal and Harbor Red | 6874 | 2312 | 199 | 12 | 1340.65 | 10 |

## email\_shell.html

[Open the file](inputs/email_shell.html) · web page, 3 KB

```
Henderson Harbor Canvas Supply 

       View in browser 

      Questions about a project?  help@hendersonharborcanvas.com  or 315-555-0142, Mon–Fri 8 to 6 ET

      Henderson Harbor Canvas Supply, 21650 Sailmaker Drive, Watertown, NY 13601

      You are getting this because you signed up or ordered at hendersonharborcanvas.com.

       Email preferences   |   Unsubscribe
```

## item\_export\_2026-04-08.xlsx

[Open the file](inputs/item_export_2026-04-08.xlsx) · Excel workbook, 14 KB

**Sheet: Items**

| SKU | Line | Color | Pattern | Width in | Use | Unit | List \$ | Promo | Promo \$ | On hand | Allocated | Available | Next receipt | Sold Apr 2025 | GM % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GAL60-NVY | Galloo marine canvas | Navy | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 1412 | 186 | 1226 |   | 1184 | 0.41 |
| GAL60-PAC | Galloo marine canvas | Pacific Blue | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 688 | 74 | 614 |   | 742 | 0.41 |
| GAL60-ROY | Galloo marine canvas | Royal Blue | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 214 | 38 | 176 |   | 186 | 0.4 |
| GAL60-FOR | Galloo marine canvas | Forest Green | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 590 | 61 | 529 |   | 618 | 0.41 |
| GAL60-BUR | Galloo marine canvas | Burgundy | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 472 | 40 | 432 |   | 391 | 0.41 |
| GAL60-JRD | Galloo marine canvas | Jockey Red | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 158 | 51 | 107 | 2026-05-06 | 402 | 0.4 |
| GAL60-TST | Galloo marine canvas | Toast | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 704 | 88 | 616 |   | 655 | 0.42 |
| GAL60-LIN | Galloo marine canvas | Linen | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 436 | 57 | 379 |   | 508 | 0.42 |
| GAL60-NAT | Galloo marine canvas | Natural | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 365 | 42 | 323 |   | 337 | 0.42 |
| GAL60-CAD | Galloo marine canvas | Cadet Grey | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 181 | 94 | 87 | 2026-05-06 | 866 | 0.41 |
| GAL60-CHR | Galloo marine canvas | Charcoal | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 933 | 120 | 813 |   | 798 | 0.41 |
| GAL60-BLK | Galloo marine canvas | Black | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 1046 | 133 | 913 |   | 905 | 0.41 |
| GAL60-COC | Galloo marine canvas | Cocoa | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 96 | 12 | 84 |   | 74 | 0.4 |
| GAL60-TEA | Galloo marine canvas | Teal | Solid | 60 | Marine | yd | 31.95 | Y | 25.56 | 318 | 22 | 296 |   |   | 0.41 |
| GAL60-SNW | Galloo marine canvas | Navy/White Block | Stripe | 60 | Marine | yd | 34.95 | Y | 27.96 | 526 | 64 | 462 |   | 447 | 0.43 |
| GAL60-SFN | Galloo marine canvas | Forest/Natural Block | Stripe | 60 | Marine | yd | 34.95 | Y | 27.96 | 287 | 35 | 252 |   | 259 | 0.43 |
| GAL60-SBN | Galloo marine canvas | Black/Natural Block | Stripe | 60 | Marine | yd | 34.95 | Y | 27.96 | 121 | 18 | 103 | 2026-05-20 | 173 | 0.43 |
| GAL60-STL | Galloo marine canvas | Toast/Linen Pencil | Stripe | 60 | Marine | yd | 34.95 | Y | 27.96 | 243 | 20 | 223 |   | 128 | 0.43 |
| WEL54-FLX | Wellesley outdoor cushion | Flax | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 842 | 97 | 745 |   | 716 | 0.46 |
| WEL54-OYS | Wellesley outdoor cushion | Oyster | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 607 | 66 | 541 |   | 549 | 0.46 |
| WEL54-PEB | Wellesley outdoor cushion | Pebble | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 388 | 41 | 347 |   | 322 | 0.46 |
| WEL54-SLT | Wellesley outdoor cushion | Slate | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 655 | 73 | 582 |   | 603 | 0.46 |
| WEL54-SEA | Wellesley outdoor cushion | Sea Glass | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 498 | 58 | 440 |   | 571 | 0.47 |
| WEL54-IND | Wellesley outdoor cushion | Indigo | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 719 | 80 | 639 |   | 688 | 0.46 |
| WEL54-FRN | Wellesley outdoor cushion | Fern | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 266 | 31 | 235 |   | 214 | 0.46 |
| WEL54-TER | Wellesley outdoor cushion | Terracotta | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 441 | 52 | 389 |   | 462 | 0.47 |
| WEL54-MAR | Wellesley outdoor cushion | Marigold | Solid | 54 | Home | yd | 27.95 | Y | 22.36 | 139 | 36 | 103 | 2026-05-12 | 305 | 0.46 |
| WEL54-SCB | Wellesley outdoor cushion | Cabana Blue | Stripe | 54 | Home | yd | 29.95 | Y | 23.96 | 572 | 83 | 489 |   | 634 | 0.48 |
| WEL54-SCG | Wellesley outdoor cushion | Canopy Green | Stripe | 54 | Home | yd | 29.95 | Y | 23.96 | 233 | 79 | 154 | 2026-05-12 | 281 | 0.48 |
| WEL54-SDW | Wellesley outdoor cushion | Driftwood | Stripe | 54 | Home | yd | 29.95 | Y | 23.96 | 404 | 38 | 366 |   | 368 | 0.48 |
| WEL54-SHR | Wellesley outdoor cushion | Harbor Red | Stripe | 54 | Home | yd | 29.95 | Y | 23.96 | 211 | 24 | 187 |   |   | 0.48 |
| SWV54-WHT | Seaway marine vinyl | White | Solid | 54 | Marine | yd | 24.95 | N |   | 612 | 90 | 522 |   | 588 | 0.36 |
| SWV54-OWT | Seaway marine vinyl | Off White | Solid | 54 | Marine | yd | 24.95 | N |   | 540 | 71 | 469 |   | 497 | 0.36 |
| SWV54-NVY | Seaway marine vinyl | Navy | Solid | 54 | Marine | yd | 24.95 | N |   | 288 | 40 | 248 |   | 231 | 0.36 |
| SWV54-GRY | Seaway marine vinyl | Dolphin Grey | Solid | 54 | Marine | yd | 24.95 | N |   | 331 | 28 | 303 |   | 262 | 0.36 |
| SWV54-CML | Seaway marine vinyl | Camel | Solid | 54 | Marine | yd | 24.95 | N |   | 174 | 19 | 155 |   | 140 | 0.36 |
| SWV54-BLK | Seaway marine vinyl | Black | Solid | 54 | Marine | yd | 24.95 | N |   | 205 | 33 | 172 |   | 188 | 0.36 |
| SWV54-AQU | Seaway marine vinyl | Aqua | Solid | 54 | Marine | yd | 24.95 | N |   | 58 | 0 | 58 |   | 41 | 0.36 |
| GRM60-BLK | Grindstone vinyl mesh | Black | Solid | 60 | Both | yd | 16.95 | N |   | 420 | 36 | 384 |   | 377 | 0.39 |
| GRM60-SND | Grindstone vinyl mesh | Sand | Solid | 60 | Both | yd | 16.95 | N |   | 265 | 22 | 243 |   | 208 | 0.39 |
| GRM60-WHT | Grindstone vinyl mesh | White | Solid | 60 | Both | yd | 16.95 | N |   | 190 | 41 | 149 |   | 176 | 0.39 |
| GRM60-GRN | Grindstone vinyl mesh | Hunter Green | Solid | 60 | Both | yd | 16.95 | N |   | 77 | 4 | 73 |   | 39 | 0.39 |
| WIN54-20 | Window vinyl | Clear 20 gauge |   | 54 | Marine | yd | 14.95 | N |   | 310 | 35 | 275 |   | 342 | 0.38 |
| WIN54-30 | Window vinyl | Clear 30 gauge |   | 54 | Marine | yd | 21.95 | N |   | 268 | 51 | 217 |   | 301 | 0.38 |
| WIN54-40 | Window vinyl | Clear 40 gauge |   | 54 | Marine | yd | 33.95 | N |   | 96 | 12 | 84 |   | 88 | 0.38 |
| THV92-BLK | UV polyester thread V-92, 8 oz cone | Black |   |   | Both | ea | 27.95 | N |   | 186 | 21 | 165 |   | 164 | 0.48 |
| THV92-WHT | UV polyester thread V-92, 8 oz cone | White |   |   | Both | ea | 27.95 | N |   | 171 | 18 | 153 |   | 158 | 0.48 |
| THV92-NVY | UV polyester thread V-92, 8 oz cone | Navy |   |   | Both | ea | 27.95 | N |   | 94 | 9 | 85 |   | 77 | 0.48 |
| THV92-TST | UV polyester thread V-92, 8 oz cone | Toast |   |   | Both | ea | 27.95 | N |   | 88 | 6 | 82 |   | 61 | 0.48 |
| THV92-CGR | UV polyester thread V-92, 8 oz cone | Cadet Grey |   |   | Both | ea | 27.95 | N |   | 73 | 5 | 68 |   | 58 | 0.48 |
| ZIP-10B36 | Zipper | #10 jacket, black, 36 in |   |   | Marine | ea | 13.95 | N |   | 240 | 22 | 218 |   | 211 | 0.47 |
| ZIP-10B60 | Zipper | #10 jacket, black, 60 in |   |   | Marine | ea | 17.95 | N |   | 198 | 31 | 167 |   | 187 | 0.47 |
| ZIP-10W60 | Zipper | #10 jacket, white, 60 in |   |   | Marine | ea | 17.95 | N |   | 142 | 12 | 130 |   | 119 | 0.47 |
| ZIP-10W96 | Zipper | #10 jacket, white, 96 in |   |   | Marine | ea | 23.95 | N |   | 85 | 7 | 78 |   | 66 | 0.47 |
| ZIP-45B10 | Zipper | #4.5 coil, black, 10 yd roll |   |   | Home | ea | 16.95 | N |   | 133 | 14 | 119 |   | 128 | 0.47 |
| ZIP-45W10 | Zipper | #4.5 coil, white, 10 yd roll |   |   | Home | ea | 16.95 | N |   | 151 | 11 | 140 |   | 137 | 0.47 |
| SNP-KIT100 | Snap fastener kit | Stainless, 100 sets |   |   | Marine | ea | 34.95 | N |   | 164 | 18 | 146 |   | 171 | 0.42 |
| SNP-TOOL | Snap setting tool | Hand press |   |   | Marine | ea | 79.95 | N |   | 41 | 3 | 38 |   | 37 | 0.42 |
| TRN-25 | Turn-button fasteners | Nickel brass, 25 ct |   |   | Marine | ea | 28.95 | N |   | 92 | 4 | 88 |   | 63 | 0.42 |

… (3 more rows and more columns in the original file)

**Sheet: Line facts**

|   | Galloo marine canvas | Wellesley outdoor cushion |
|---|---|---|
| Fiber | 100% solution-dyed acrylic | 100% solution-dyed acrylic |
| Width / weight | 60 in / 9.25 oz per sq yd | 54 in / 8 oz per sq yd |
| Finish | Water-repellent and mildew-resistant finish; breathes, so a covered boat dries out | Light water-repellent and stain-resistant finish; breathes |
| Feel | Firm hand, holds its shape on a frame | Soft hand, drapes and wraps foam easily |
| Made for | Bimini tops, sail covers, mooring and console covers, awnings | Patio, porch and deck cushions, throw pillows, bench pads. Not for tops or covers |
| Fading | 10-year limited warranty against loss of color or strength | 5-year limited warranty against loss of color or strength |
| Cleaning | Brush off dirt, mild soap and lukewarm water, air dry. Re-treat the finish every few seasons | Mild soap and water; for mildew, dilute bleach solution, rinse well, air dry |
| Sewing | V-92 UV polyester thread, size 18 needle. Home machines that sew denim will sew a single hem | V-92 or V-69 UV polyester thread, size 16 or 18 needle. Sews on an ordinary home machine |
| Stripes | Run along the length of the roll | Run along the length of the roll |
| Sold as | By the yard, half-yard steps, 1-yard minimum, one continuous piece up to 50 yd | By the yard, half-yard steps, 1-yard minimum, one continuous piece up to 50 yd |

**Sheet: Yardage chart**

| Project | Fabric | Typical yards | Notes |
|---|---|---|---|
| 3-bow bimini, 6 ft long, boat up to 7 ft wide | Galloo 60 in | 6 | Includes pockets and hems |
| 4-bow bimini, 8 ft long, boat up to 8 ft wide | Galloo 60 in | 8 | Includes pockets and hems |
| Mooring cover, 16 ft runabout | Galloo 60 in | 13 | Two lengths, center seam |
| Mooring cover, 18 ft runabout | Galloo 60 in | 14.5 | Two lengths, center seam |
| Center console cover | Galloo 60 in | 4 |   |
| Sail cover, 12 ft boom | Galloo 60 in | 5 |   |
| Chair seat cushion, 20 x 20 x 3 in, boxed (1) | Wellesley 54 in | 1 | Solid, no pattern match |
| Chair seat cushions, 20 x 20 x 3 in, boxed (4) | Wellesley 54 in | 3.5 | Add 1 yd to match stripes |
| Chaise cushion, 22 x 72 x 3 in, boxed (1) | Wellesley 54 in | 3 | Add 1/2 yd to match stripes |
| Porch swing or bench pad, 18 x 48 x 2 in (1) | Wellesley 54 in | 2 |   |
| Throw pillows, 18 x 18 in, knife edge (4) | Wellesley 54 in | 2.5 | Includes zipper allowance |

## offer\_sheet\_spring\_recover.docx

[Open the file](inputs/offer_sheet_spring_recover.docx) · Word document, 38 KB

Merchandising \| Nancy Simmons \| April 7, 2026 \| Promo no. MP-2026-09

#### The offer

| **Discount**     | 20% off Galloo marine canvas and Wellesley outdoor cushion fabric, all colors, cut by the yard                                                                                          |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Code**         | RECOVER20, entered at checkout. Product pages keep showing the regular price, so the emails have to give the code and the sale price.                                                   |
| **Starts**       | Tuesday, April 14, 2026, 12:01 a.m. ET. Email goes out at 10:00 a.m. that day.                                                                                                          |
| **Ends**         | Sunday, April 26, 2026, 11:59 p.m. ET                                                                                                                                                   |
| **Prices**       | Promo \$ column in the item export. Galloo solids \$31.95 to \$25.56, stripes \$34.95 to \$27.96. Wellesley solids \$27.95 to \$22.36, stripes \$29.95 to \$23.96.                      |
| **Not included** | Full rolls, remnants, swatches, vinyl, mesh, window vinyl, thread, zippers, hardware, foam. One code per order. No adjustments on earlier orders. Trade accounts stay on trade pricing. |
| **Shipping**     | Free ground shipping on orders of \$99 or more after the discount, lower 48 states. This is our regular offer, not a sale extra.                                                        |
| **Cut fabric**   | Cut to order, so it can't be returned. Orders leave Watertown within two business days.                                                                                                 |
| **Swatches**     | \$1 each, mailed the next business day. Worth pushing early in the sale: there is time to see a color before the 26th.                                                                  |

#### Two versions

|                                | **Marine**                                                                                                                                                                      | **Home**                                                                                                                                 |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Who                            | Interest is Marine or Marine+Home                                                                                                                                               | Everyone else, including blanks                                                                                                          |
| Feature                        | Six colors of Galloo                                                                                                                                                            | Six colors of Wellesley                                                                                                                  |
| On their minds                 | Boats go in the water from late April to Memorial Day up here, a bit earlier downstate. Re-covering a bimini, replacing a mooring cover that didn't make it through the winter. | Getting the porch and patio furniture out. Flattened, faded seat cushions. Memorial Day, May 25, is the date people have in their heads. |
| What they ask customer service | How many yards? Will it keep the rain out? Can my machine sew it?                                                                                                               | How many yards for four chairs? Will it fade? Can I wash it?                                                                             |
| Hero                           | hero-marine-canvas-rolls.jpg                                                                                                                                                    | hero-home-folded-cushion-fabric.jpg                                                                                                      |

#### Picking the six

- At least 150 yards available in the April 8 export. Anything under that will sell out mid-sale.

- At least one stripe in each version.

- Beyond that it's your call. Go by what sold last April, and make the six look good together. One of the new colors is fine if you want it.

- Olivia shot every color in the sale, including the ones too short to feature.

#### Hold-outs

Leave out anyone who ordered on or after April 1. Last spring customer service spent two days on people asking for the sale price on an order from the week before.

#### Pages to link to

| **Page**                   | **Address**                                                  |
|----------------------------|--------------------------------------------------------------|
| Sale, marine canvas        | https://www.hendersonharborcanvas.com/sale/marine-canvas     |
| Sale, cushion fabric       | https://www.hendersonharborcanvas.com/sale/cushion-fabric    |
| Single colors              | Page URL column in the item export                           |
| Yardage calculator         | https://www.hendersonharborcanvas.com/yardage-calculator     |
| Swatches                   | https://www.hendersonharborcanvas.com/swatches               |
| How to pattern a bimini    | https://www.hendersonharborcanvas.com/learn/pattern-a-bimini |
| How to sew a boxed cushion | https://www.hendersonharborcanvas.com/learn/boxed-cushion    |
| Thread                     | https://www.hendersonharborcanvas.com/thread                 |
| Zippers                    | https://www.hendersonharborcanvas.com/zippers                |

Thread and zippers are worth one line in each version, since most people forget them. Make it clear they're at regular price.

## spring\_recover\_images.zip

[Open the file](inputs/spring_recover_images.zip) · ZIP archive, 1.2 MB

```
images/galloo-black-natural-block.jpg  (35,844 bytes)
images/galloo-black.jpg  (15,152 bytes)
images/galloo-burgundy.jpg  (23,725 bytes)
images/galloo-cadet-grey.jpg  (38,074 bytes)
images/galloo-charcoal.jpg  (27,695 bytes)
images/galloo-cocoa.jpg  (26,235 bytes)
images/galloo-forest-green.jpg  (24,081 bytes)
images/galloo-forest-natural-block.jpg  (39,977 bytes)
images/galloo-jockey-red.jpg  (30,793 bytes)
images/galloo-linen.jpg  (45,381 bytes)
images/galloo-natural.jpg  (47,721 bytes)
images/galloo-navy-white-block.jpg  (39,425 bytes)
images/galloo-navy.jpg  (22,192 bytes)
images/galloo-pacific-blue.jpg  (30,048 bytes)
images/galloo-royal-blue.jpg  (27,235 bytes)
images/galloo-teal.jpg  (29,194 bytes)
images/galloo-toast-linen-pencil.jpg  (45,938 bytes)
images/galloo-toast.jpg  (37,539 bytes)
images/hero-home-folded-cushion-fabric.jpg  (102,428 bytes)
images/hero-marine-canvas-rolls.jpg  (108,338 bytes)
images/hhcs-logo.png  (21,183 bytes)
images/wellesley-cabana-blue.jpg  (47,858 bytes)
images/wellesley-canopy-green.jpg  (46,838 bytes)
images/wellesley-driftwood.jpg  (46,554 bytes)
images/wellesley-fern.jpg  (37,794 bytes)
images/wellesley-flax.jpg  (47,269 bytes)
images/wellesley-harbor-red.jpg  (48,214 bytes)
images/wellesley-indigo.jpg  (30,343 bytes)
images/wellesley-marigold.jpg  (43,534 bytes)
images/wellesley-oyster.jpg  (47,821 bytes)
images/wellesley-pebble.jpg  (43,799 bytes)
images/wellesley-sea-glass.jpg  (43,794 bytes)
images/wellesley-slate.jpg  (35,973 bytes)
images/wellesley-terracotta.jpg  (38,341 bytes)
```

## subscribers\_2026-04-08.csv

[Open the file](inputs/subscribers_2026-04-08.csv) · CSV table, 1.2 MB

| subscriber\_id | email | first\_name | status | country | account\_type | interest | signup\_date | last\_open | last\_order |
|---|---|---|---|---|---|---|---|---|---|
| 20117 | amanda.cook1999@mailharborbox.com | A. | Subscribed | US | Retail | Home | 2017-03-01 | 2026-02-07 | 2025-07-15 |
| 20119 | jason.cruz1992@quickwebmail.com | jason | Unsubscribed | US | Retail | Marine | 2017-03-01 | 2025-04-27 | 2018-11-17 |
| 20123 | marymarshall@mailharborbox.com | Mary | Unsubscribed | US | Retail | Marine+Home | 2017-03-01 | 2026-02-12 | 2026-02-15 |
| 20124 | aallen@quickwebmail.com | Andre | Subscribed | US | Retail | Home | 2017-03-02 | 2026-03-06 |   |
| 20129 | carolford1958@bluelinecable.net | Carol | Subscribed | US | Trade | Home | 2017-03-02 | 2026-02-24 | 2026-01-02 |
| 20131 | debra.foster63@quickwebmail.com | Debra | Unsubscribed | US | Retail |   | 2017-03-02 | 2026-02-28 |   |
| 20132 | jessica.patterson72@inboxlane.net | jessica | Subscribed | US | Retail |   | 2017-03-02 | 2026-03-11 |   |
| 20133 | lwells1987@lakeshorepost.net | Linda | Subscribed | US | Retail | Home | 2017-03-02 | 2021-03-27 |   |
| 20136 | matthew.kennedy@mailharborbox.com | Matthew | Subscribed | US | Retail | Home | 2017-03-02 | 2019-08-30 | 2025-01-26 |
| 20139 | julie.peterson98@quickwebmail.com | J. | Subscribed | US | Retail | Marine | 2017-03-03 | 2026-03-29 | 2026-02-15 |
| 20141 | melissa.roberts@northcountryinbox.com | Melissa | Unsubscribed | US | Retail | Marine | 2017-03-03 | 2020-07-14 |   |
| 20143 | rosej@northcountryinbox.com | jonathan | Subscribed | US | Retail | Home | 2017-03-03 | 2025-06-19 |   |
| 20144 | ahmedlane@mailharborbox.com | Ahmed | Subscribed | US | Retail | Home | 2017-03-04 | 2026-01-10 | 2018-05-13 |
| 20145 | carol.robinson55@lakeshorepost.net | Carol | Subscribed | US | Retail | Home | 2017-03-04 | 2026-02-19 |   |
| 20147 | eanderson@homeportmail.net | Elizabeth | Subscribed | US | Retail | Marine | 2017-03-04 |   | 2025-07-20 |
| 20150 | gwilson1960@mailharborbox.com | Glenn | Subscribed | US | Retail | Marine | 2017-03-04 | 2026-03-17 | 2018-11-24 |
| 20155 | jeffrey.jordan@quickwebmail.com | Jeffrey | Subscribed | US | Retail | Marine | 2017-03-04 | 2026-01-30 |   |
| 20157 | tdaniels88@lakeshorepost.net | Theresa | Subscribed | US | Retail | Marine | 2017-03-04 | 2022-03-24 | 2026-03-21 |
| 20159 | wparker1977@bluelinecable.net | Wendy | Subscribed | US | Retail | Marine | 2017-03-04 | 2025-09-03 | 2018-01-25 |
| 20162 | anna\_ferguson55@inboxlane.net | Anna | Bounced | US | Retail |   | 2017-03-05 |   |   |
| 20167 | coopern1975@bluelinecable.net | Nancy | Complaint | US | Trade | Marine | 2017-03-05 | 2026-01-29 | 2025-05-12 |
| 20172 | frank.mitchell@northcountryinbox.com | Frank | Bounced | US | Retail |   | 2017-03-05 | 2017-06-21 |   |
| 20174 | perkinst1966@tidewaterisp.com | Theresa | Subscribed | US | Retail | Home | 2017-03-05 | 2025-09-02 |   |
| 20176 | pwalker63@mailharborbox.com | Peter | Subscribed | US | Retail | Marine | 2017-03-05 | 2019-06-29 | 2025-05-13 |
| 20181 | raymondkennedy1980@mailharborbox.com | Raymond | Subscribed | US | Retail | Home | 2017-03-05 | 2025-10-02 | 2022-08-14 |
| 20185 | stephaniehunt@lakeshorepost.net | Stephanie | Unsubscribed | US | Retail |   | 2017-03-05 | 2025-07-25 |   |
| 20190 | theresalong1951@lakeshorepost.net | theresa | Subscribed | US | Retail |   | 2017-03-05 | 2026-02-27 |   |
| 20192 | anthonyhudson@mailharborbox.com | Anthony | Subscribed | US | Retail | Marine | 2017-03-06 | 2025-07-29 | 2020-10-04 |
| 20193 | christine.stone1972@lakeshorepost.net | Christine | Subscribed | US | Retail |   | 2017-03-06 | 2026-03-09 |   |
| 20198 | elizabethtran@mailharborbox.com | Elizabeth | Subscribed | US | Retail | Home | 2017-03-06 | 2025-10-13 |   |
| 20203 | john\_okafor@inboxlane.net | John | Unsubscribed | US | Retail |   | 2017-03-06 | 2017-06-30 |   |
| 20204 | smithg1956@inboxlane.net | George | Subscribed | US | Retail | Marine | 2017-03-06 | 2025-10-09 |   |
| 20208 | susan\_owens1955@northcountryinbox.com | Susan | Subscribed | US | Retail |   | 2017-03-06 | 2021-04-21 | 2019-10-15 |
| 20211 | betty.henderson26@mailharborbox.com | Betty | Unsubscribed | US | Retail | Home | 2017-03-07 | 2024-12-24 | 2025-12-15 |
| 20216 | david.barnes1971@northcountryinbox.com | David | Subscribed | US | Retail | Marine | 2017-03-07 | 2026-01-16 | 2021-10-07 |
| 20220 | katherine\_myers1976@mailharborbox.com | Katherine | Unsubscribed | US | Retail | Home | 2017-03-07 | 2026-01-06 | 2020-02-29 |
| 20221 | richardowens@maplepostmail.ca | Richard | Subscribed | CA | Retail | Marine | 2017-03-07 | 2026-04-05 |   |
| 20225 | rogerlewis1989@northcountryinbox.com | ROGER | Subscribed | US | Retail |   | 2017-03-07 | 2026-01-17 | 2025-04-23 |
| 20229 | sharon\_hunter1990@inboxlane.net | Sharon | Subscribed | US | Retail |   | 2017-03-07 | 2026-03-31 |   |
| 20233 | diane.sanders82@homeportmail.net | Diane | Subscribed | US | Retail | Marine | 2017-03-08 | 2026-03-18 | 2026-01-04 |
| 20237 | donald.gokey@quickwebmail.com |   | Subscribed | US | Retail | Marine+Home | 2017-03-08 | 2026-02-15 | 2025-06-09 |
| 20242 | patriciaevans1984@quickwebmail.com | Patricia | Subscribed | US | Retail | Marine | 2017-03-08 | 2024-03-13 | 2025-05-31 |
| 20243 | progers1954@mailharborbox.com | Pamela | Subscribed | US | Retail |   | 2017-03-08 | 2026-02-26 |   |
| 20245 | ronald\_okafor@mailharborbox.com | ronald | Unsubscribed | US | Retail | Marine | 2017-03-08 | 2022-07-08 |   |
| 20247 | amystone@bluelinecable.net | Amy | Bounced | US | Retail | Home | 2017-03-09 | 2025-07-18 | 2026-04-08 |
| 20252 | donaldbell@mailharborbox.com | Donald | Subscribed | US | Trade | Home | 2017-03-09 | 2026-02-20 | 2025-08-26 |
| 20253 | jgardner1962@mailharborbox.com | Joseph | Subscribed | US | Retail | Marine | 2017-03-09 | 2026-03-23 | 2020-05-07 |
| 20257 | kenneth.novak1987@northcountryinbox.com | Kenneth | Subscribed | US | Retail | Marine | 2017-03-09 | 2026-01-30 | 2024-02-16 |
| 20261 | mbell@quickwebmail.com | Mike | Subscribed | US | Retail | Home | 2017-03-09 | 2023-01-06 | 2020-07-13 |
| 20262 | roger\_shaw88@mailharborbox.com | Roger | Subscribed | US | Retail | Marine+Home | 2017-03-09 | 2020-12-24 | 2026-01-20 |
| 20267 | susanbryant@mailharborbox.com | Susan | Subscribed | US | Retail |   | 2017-03-09 | 2026-03-28 |   |
| 20268 | gking1959@mailharborbox.com | George | Subscribed | US | Retail | Marine+Home | 2017-03-10 | 2026-04-07 |   |
| 20269 | Joyce.Rose1989@homeportmail.net | Joyce | Subscribed | US | Retail | Marine | 2017-03-10 | 2017-04-02 | 2019-04-06 |
| 20270 | katherine.bell67@mailharborbox.com | Katherine | Subscribed | US | Retail |   | 2017-03-10 | 2025-06-28 |   |
| 20271 | timothypatel46@mailharborbox.com | Timothy | Subscribed | US | Retail | Marine+Home | 2017-03-10 | 2026-01-20 | 2026-02-14 |
| 20274 | tom.richardson1952@bluelinecable.net | Tom | Unsubscribed | US | Retail |   | 2017-03-10 | 2026-02-26 | 2024-10-11 |
| 20279 | dennis.marshall14@mailharborbox.com | Dennis | Subscribed | US | Retail | Home | 2017-03-11 | 2025-06-28 | 2024-08-23 |
| 20280 | keithspencer1990@northcountryinbox.com | Keith | Subscribed | US | Retail |   | 2017-03-11 | 2026-01-28 | 2021-08-19 |
| 20281 | larrystewart6@quickwebmail.com | Larry | Subscribed | US | Trade | Marine+Home | 2017-03-11 | 2026-03-20 | 2025-08-20 |

… (12,589 more rows in the original file)
