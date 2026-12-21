# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cart-checkout-release-test.xlsx

[Open the file](output/cart-checkout-release-test.xlsx) · Excel workbook, 53 KB

**Sheet: Start here**

| Cart and checkout release test |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nolana Tile Imports. Version 1, March 2026, for cart and checkout rules rev. 7. First use April 15, 2026. |   |   |   |   |   |   |
| How to run it |   |   |   |   |   |   |
| 1.  Save a copy for each run ("Release test 2026-04-15"). Keep this one blank. |   |   |   |   |   |   |
| 2.  Run S01 to S25 in order. Planned time is 2 h 39 min from 8:30, which leaves 21 minutes before 11:30 for writing up failures. Do S02 first on the showroom iMac: it is only free until 10:00. |   |   |   |   |   |   |
| 3.  Start each case with an empty cart, unless the first step says to keep the last one. The "Cart now" column shows what the cart must hold after the step, so you can rebuild it at any point. |   |   |   |   |   |   |
| 4.  A step passes only if every amount and every message matches. Amounts must match to the cent. Half a cent rounds up. |   |   |   |   |   |   |
| 5.  "–" means the page does not show that amount yet, or it does not matter in that step. Shipping of \$0.00 may read "Free". With no discount, the Discount line is missing or reads \$0.00. |   |   |   |   |   |   |
| 6.  If a step fails, check the cart, account and address, then try it once more. If it fails either time, it is a Fail. Take a screenshot, write it up in Run record, and go on. |   |   |   |   |   |   |
| 7.  If the checkout form comes back empty after you change language, fill it in again. That is not a failure. An empty cart is. |   |   |   |   |   |   |
| 8.  Mark each case Pass, Fail or Not run in Run record. Copy the order number there when you place an order. |   |   |   |   |   |   |
| Browsers, and their share of checkout sessions, December 16, 2025 to March 15, 2026 |   |   |   |   |   |   |
| Browser | Device | Cases | Sessions | Share |   |   |
| Safari on iOS | Office iPhone 13, front desk | S03 | 498 | 0.3872 |   |   |
| Chrome on Windows | Grace's PC | S06 to S24 | 342 | 0.2659 |   |   |
| Chrome on Android | Judy's Samsung phone. Ask her the day before | S04 | 171 | 0.133 |   |   |
| Safari on macOS | Showroom iMac, before 10:00 | S02 | 84 | 0.0653 |   |   |
| Edge on Windows | Grace's PC | S05 | 77 | 0.0599 |   |   |
| Tested |   |   | 1172 | 0.9114 |   |   |
| Not tested | Samsung Internet, Chrome on Mac, Firefox, iPad, Chrome on iPhone, others |   | 114 | 0.0886 |   |   |
| Accounts. Passwords: office password manager, folder "Staging" |   |   |   |   |   |   |
| Account | Login | What it is |   |   |   |   |
| Guest | No login. Email test-guest@example.com | First name Test, last name Guest. Staging sends all email to the test inbox |   |   |   |   |
| Retail | test-retail@nolanatileimports.com | Regular prices, can use codes |   |   |   |   |
| Trade | test-trade@nolanatileimports.com | 15% off Tile and Trim. No certificate, pays tax |   |   |   |   |
| Resale | test-resale@nolanatileimports.com | Trade, marked Resale, no tax |   |   |   |   |
| Store admin | staging-manager | Orders and stock, at /wp-admin. Use Firefox |   |   |   |   |
| Addresses. Phone for any of them: (956) 555-0100 |   |   |   |   |   |   |
| Street | City, state, ZIP | Zone |   |   |   |   |
| 100 Test St | McAllen, TX 78501 | Zone 1 |   |   |   |   |
| 200 Test St | Tulsa, OK 74103 | Zone 2 |   |   |   |   |
| 300 Test St | Denver, CO 80202 | Zone 3 |   |   |   |   |
| 400 Test St | Portland, OR 97204 | Zone 4 |   |   |   |   |
| 500 Test St | Honolulu, HI 96813 | No shipping |   |   |   |   |
| 600 Test St | Anchorage, AK 99501 | No shipping |   |   |   |   |
| 700 Calle Prueba | San Juan, PR 00901 | No shipping |   |   |   |   |
| PSC 800 Box 1 | APO, AP 96350 | No shipping |   |   |   |   |
| 800 Test St | Washington, DC 20001 | Zone 4 |   |   |   |   |
| Cards, staging only. Expiry 12/30, CVC 123 |   |   |   |   |   |   |
| Number | What it does |   |   |   |   |   |
| 4242 4242 4242 4242 | Approved |   |   |   |   |   |
| 4000 0000 0000 0002 | Declined |   |   |   |   |   |
| 4000 0027 6000 3184 | Opens the bank check window: Complete or Fail |   |   |   |   |   |
| Promo codes, staging only |   |   |   |   |   |   |
| Code | What it does |   |   |   |   |   |
| TEST10 | 10% off, \$250.00 minimum |   |   |   |   |   |
| TEST5 | 5% off, no minimum |   |   |   |   |   |
| TESTOLD | Expired 12/31/2024 |   |   |   |   |   |
| Items used. A sample is the SKU with -S on the end, \$4.00, on the same page as the tile |   |   |   |   |   |   |
| SKU | Name | Menu | Price | Weight, lb | Stock | Cases |
| TAL-44-01 | Talavera 4x4 Puebla Azul | Tile | 94.5 | 37.5 | 62 | S06, S09, S10, S12, S23 |
| TAL-44-02 | Talavera 4x4 Puebla Verde | Tile | 94.5 | 37.5 | 48 | S09, S10 |
| TAL-44-03 | Talavera 4x4 Girasol | Tile | 98 | 37.5 | 41 | S09, S10, S21, S22 |
| TAL-44-05 | Talavera 4x4 Azul Cobalto Solid | Tile | 86 | 37.5 | 74 | S07, S19, S20 |
| TAL-44-06 | Talavera 4x4 Blanco Antiguo Solid | Tile | 82 | 37.5 | 88 | S04, S13, S18 |
| TAL-44-08 | Talavera 4x4 Colibrí | Tile | 108.5 | 37.5 | 29 | S05, S12 |
| TAL-44-09 | Talavera 4x4 Flor de Lis | Tile | 98 | 37.5 | 33 | S04 |
| TAL-44-10 | Talavera 4x4 Cenefa Roja | Tile | 79 | 37.5 | 14 | S09, S10, S21, S22 |
| TAL-44-12 | Talavera 4x4 Hojas | Tile | 94.5 | 37.5 | 40 | S05 |
| TAL-44-14 | Talavera 4x4 Nopal | Tile | 104 | 37.5 | 3 | S08 |

… (22 more rows in the original file)

**Sheet: Staging tests**

| Staging tests |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Wednesday, 8:30 to 11:30. Run in order. Every amount must match to the cent. "–" means not shown at this point. |   |   |   |   |   |   |   |   |   |   |
| Step | Do this | Cart now | Ship to, and choice | Merchandise | Discount | Shipping | Tax | Total | You must also see | Covers |
| S01   Set up |   |   |   |   |   |   |   |   | Start by 8:30   ·   5 min |   |
| Browser: Chrome, Grace's PC     \|     Account: None yet. Passwords are in the office password manager, folder "Staging"<br>Address: None     \|     Card: None |   |   |   |   |   |   |   |   |   |   |
| S01.1 | Save a copy of this workbook as "Release test" plus today's date. Fill in the top of its Run record sheet. Print the first two pages of this sheet (S01 to S04) to carry to the iMac and the phones. | – | – | – | – | – | – | – | The copy is open and the first lines of Run record are filled in. |   |
| S01.2 | In Chrome open https://staging.nolanatileimports.com. If you are logged in, log out. | – | – | – | – | – | – | – | Orange STAGING bar across the top. EN is selected. Cart (0). |   |
| S01.3 | In Firefox open https://staging.nolanatileimports.com/wp-admin and log in as staging-manager. In a second tab open https://mail.staging.nolanatileimports.com. Use Firefox for these two all morning. | – | – | – | – | – | – | – | Orders: none. Stock: TAL-44-14 is 3, TAL-44-01 is 62, TAL-44-17 is 0. If not, staging was not reset overnight. Call Jonathan before you go on. |   |
| S02   Backorder item, bought on the iMac |   |   |   |   |   |   |   |   | Start by 8:35   ·   6 min |   |
| Browser: Safari, showroom iMac     \|     Account: Guest, not logged in. First name Test, last name Guest, email test-guest@example.com<br>Address: 300 Test St, Denver, CO 80202. Phone blank     \|     Card: 4242 4242 4242 4242, exp. 12/30, CVC 123 |   |   |   |   |   |   |   |   |   |   |
| S02.1 | Go to the showroom iMac (free until 10:00). Open the staging store in Safari. Open TAL-66-08, Talavera 6x6 Canasta (Tile menu). Enter 2 boxes, Add to cart. | TAL-66-08 × 2 | – | 257 | 0 | – | – | – | The product page has an Add to cart button, though stock is 0. It shows M3: "Backorder: ships in 4 to 6 weeks." | R3 |
| S02.2 | Open the cart. | TAL-66-08 × 2 | – | 257 | 0 | – | – | – | Unit price \$128.50, order weight 82 lb. The cart also shows M3: "Backorder: ships in 4 to 6 weeks." | R3 R8 |
| S02.3 | Go to checkout. Fill in the guest name, email and address. Leave the phone blank. | TAL-66-08 × 2 | Denver, CO 80202<br>Parcel | 257 | 0 | 81 | 0 | 338 | Parcel is chosen. Will call is listed too, Free. There is no Delivery location list. Bank transfer is not offered. | R9 R11 R13 R16 R20 |
| S02.4 | Enter the card. Click Place order once. | TAL-66-08 × 2 | Denver, CO 80202<br>Parcel | 257 | 0 | 81 | 0 | 338 | "Thank you. Your order is in." with an order number. Same five amounts. Card ending 4242. Cart (0). | R3 R18 R21 |
| S03   Freight order on the iPhone |   |   |   |   |   |   |   |   | Start by 8:41   ·   8 min |   |
| Browser: Safari, office iPhone 13     \|     Account: Guest, not logged in. First name Test, last name Guest, email test-guest@example.com<br>Address: 400 Test St, Portland, OR 97204, phone (956) 555-0100     \|     Card: 4242 4242 4242 4242, exp. 12/30, CVC 123 |   |   |   |   |   |   |   |   |   |   |
| S03.1 | Take the iPhone from the front desk. Open the staging store in Safari. Add 1 CAN-SIL-48, Cantera Window Sill (Cantera menu), to the cart. | CAN-SIL-48 × 1 | – | 128 | 0 | – | – | – | Cart (1). Order weight 74 lb. | R8 |
| S03.2 | Go to checkout. Before you type anything, scroll down to Place order. Tap ES, scroll to the button again. Tap EN. | CAN-SIL-48 × 1 | – | 128 | 0 | – | – | – | In both languages the whole Place order button is in view and the EN \| ES bar does not cover any of it. The cart still holds 1 sill. | R22<br>WEB-065 |
| S03.3 | Fill in the guest name, email, address and phone. | CAN-SIL-48 × 1 | Portland, OR 97204<br>Freight<br>Home | 128 | 0 | 435 | 0 | 563 | The line reads Freight, not Parcel, though the order is under 150 lb. Delivery location is already on Home. | R10 R11 R16 |
| S03.4 | Change Delivery location to Business with dock. | CAN-SIL-48 × 1 | Portland, OR 97204<br>Freight<br>Business with dock | 128 | 0 | 340 | 0 | 468 | Shipping and total change at once. | R11 |
| S03.5 | Change Delivery location back to Home. | CAN-SIL-48 × 1 | Portland, OR 97204<br>Freight<br>Home | 128 | 0 | 435 | 0 | 563 | The \$95.00 comes back at once. | R11<br>WEB-060 |
| S03.6 | Enter the card. Tap Place order twice, fast. | CAN-SIL-48 × 1 | Portland, OR 97204<br>Freight<br>Home | 128 | 0 | 435 | 0 | 563 | One confirmation page, one order number. Same five amounts. | R19 R21<br>WEB-058 |
| S04   Will call and a declined card, on the Android phone |   |   |   |   |   |   |   |   | Start by 8:49   ·   7 min |   |
| Browser: Chrome, Judy's Samsung phone     \|     Account: Guest, not logged in. First name Test, last name Guest, email test-guest@example.com<br>Address: 100 Test St, McAllen, TX 78501. Phone blank     \|     Card: First 4000 0000 0000 0002, then 4242 4242 4242 4242. Both exp. 12/30, CVC 123 |   |   |   |   |   |   |   |   |   |   |
| S04.1 | Borrow Judy's phone. Open the staging store in Chrome. Add 1 TAL-44-06, Talavera 4x4 Blanco Antiguo Solid, and 1 TAL-44-09, Talavera 4x4 Flor de Lis (Tile menu). | TAL-44-06 × 1<br>TAL-44-09 × 1 | – | 180 | 0 | – | – | – | Cart (2). Order weight 75 lb. | R8 |
| S04.2 | Go to checkout. Fill in the guest name, email and address. | TAL-44-06 × 1<br>TAL-44-09 × 1 | McAllen, TX 78501<br>Parcel | 180 | 0 | 38 | 17.99 | 235.99 | Parcel is chosen. Tax is \$17.985 before rounding, so it must read \$17.99. | R9 R16 |
| S04.3 | Choose Will call. | TAL-44-06 × 1<br>TAL-44-09 × 1 | McAllen, TX 78501<br>Will call | 180 | 0 | 0 | 14.85 | 194.85 | Will call reads Free. Tax is \$14.85, not \$14.86: it is figured on the order, not line by line. | R13 R16 |
| S04.4 | Enter the declined card, 4000 0000 0000 0002. Tap Place order. | TAL-44-06 × 1<br>TAL-44-09 × 1 | McAllen, TX 78501<br>Will call | 180 | 0 | 0 | 14.85 | 194.85 | M14: "Your card was not approved. Nothing was charged and your cart is saved." No order number. Cart still (2), same amounts. | R19<br>WEB-044 |
| S04.5 | Enter the good card, 4242 4242 4242 4242. Tap Place order once. | TAL-44-06 × 1<br>TAL-44-09 × 1 | McAllen, TX 78501<br>Will call | 180 | 0 | 0 | 14.85 | 194.85 | Confirmation page with an order number. Same five amounts. | R19 R21 |
| S05   5% code with clearance in the cart, on Edge |   |   |   |   |   |   |   |   | Start by 8:56   ·   6 min |   |
| Browser: Edge, Grace's PC     \|     Account: test-retail@nolanatileimports.com. First name Test, last name Retail<br>Address: 100 Test St, McAllen, TX 78501. Phone blank     \|     Card: 4242 4242 4242 4242, exp. 12/30, CVC 123 |   |   |   |   |   |   |   |   |   |   |
| S05.1 | Back at your PC. Open the staging store in Edge, log in as test-retail. Add 1 TAL-44-12 (Hojas) and 1 TAL-44-08 (Colibrí) from Tile, and 1 TRM-LN-26 (Liner 2x6, Cenefa Roja) from Trim. | TAL-44-12 × 1<br>TAL-44-08 × 1<br>TRM-LN-26 × 1 | – | 232.5 | 0 | – | – | – | TRM-LN-26 is at its sale price, \$29.50. Order weight 87 lb. | R5 R8 |
| S05.2 | Type TEST5 in Promo code. Click Apply. | TAL-44-12 × 1<br>TAL-44-08 × 1<br>TRM-LN-26 × 1 | – | 232.5 | -10.15 | – | – | – | Discount is \$10.15: 5% of \$203.00. The clearance liner is left out. \$10.16 or \$11.63 is wrong. | R5 R7<br>WEB-054 |
| S05.3 | Go to checkout. Fill in the address. | TAL-44-12 × 1<br>TAL-44-08 × 1<br>TRM-LN-26 × 1 | McAllen, TX 78501<br>Parcel | 232.5 | -10.15 | 49 | 22.39 | 293.74 | Tax is on merchandise less discount, plus shipping. | R9 R16<br>WEB-051 |
| S05.4 | Enter the card. Click Place order once. | TAL-44-12 × 1<br>TAL-44-08 × 1<br>TRM-LN-26 × 1 | McAllen, TX 78501<br>Parcel | 232.5 | -10.15 | 49 | 22.39 | 293.74 | Confirmation page with an order number. Same five amounts. | R21 |
| S06   Coverage calculator |   |   |   |   |   |   |   |   | Start by 9:02   ·   3 min |   |
| Browser: Chrome, Grace's PC     \|     Account: Not logged in<br>Address: None     \|     Card: None |   |   |   |   |   |   |   |   |   |   |
| S06.1 | Open TAL-44-01, Talavera 4x4 Puebla Azul (Tile menu). In Square feet enter 85, tick Add 10%, click Calculate. | – | – | – | – | – | – | – | "You need 10 boxes." | R2 |
| S06.2 | Enter 100, 10% ticked, Calculate. | – | – | – | – | – | – | – | "You need 11 boxes." Not 12. | R2<br>WEB-046 |
| S06.3 | Enter 100, 10% not ticked, Calculate. Then 101, not ticked, Calculate. | – | – | – | – | – | – | – | 100: "You need 10 boxes."  101: "You need 11 boxes." | R2 |
| S06.4 | Open SAL-HX-08, Saltillo Hexagon 8 in (Tile menu, 9.6 sq ft a box). Enter 96, 10% ticked, Calculate. | – | – | – | – | – | – | – | "You need 11 boxes." Not 12. It is an exact fit. | R2<br>WEB-046 |
| S06.5 | Open SAL-16-RG, Saltillo 16x16 Regular (Tile menu, 10.67 sq ft a box). Enter 100, 10% ticked, Calculate. | – | – | – | – | – | – | – | "You need 11 boxes." | R2 |
| S07   Whole numbers only |   |   |   |   |   |   |   |   | Start by 9:05   ·   4 min |   |
| Browser: Chrome, Grace's PC     \|     Account: Guest, not logged in<br>Address: None     \|     Card: None |   |   |   |   |   |   |   |   |   |   |
| S07.1 | Open TAL-44-05, Azul Cobalto Solid (Tile menu). In Boxes enter 2.5, click Add to cart. | – | – | – | – | – | – | – | M1: "Enter a whole number, 1 or more." Cart stays (0). | R1<br>WEB-042 |
| S07.2 | Enter 2, click Add to cart. Open the cart. | TAL-44-05 × 2 | – | 172 | 0 | – | – | – | Quantity 2, unit price \$86.00. | R1 |
| S07.3 | In the cart change the quantity to 2.5, click Update cart. Do the same with 0, with -1 and with the box left empty. | TAL-44-05 × 2 | – | 172 | 0 | – | – | – | All four times: M1: "Enter a whole number, 1 or more." The quantity goes back to 2. | R1<br>WEB-042 |
| S07.4 | Click ES. Change the quantity to 2.5 and update the cart. Click EN. Remove the tile. | TAL-44-05 × 2 | – | 172 | 0 | – | – | – | M1: "Escriba un número entero, 1 o más." Quantity stays 2. After EN the cart still holds 2 boxes. | R1 R22<br>WEB-055 |
| S07.5 | Open SET-TRW-04, Notched Trowel (Setting materials menu). Enter 1.5, click Add to cart. | – | – | – | – | – | – | – | M1: "Enter a whole number, 1 or more." Cart stays (0). | R1 |
| S08   Stock limits |   |   |   |   |   |   |   |   | Start by 9:09   ·   4 min |   |
| Browser: Chrome, Grace's PC     \|     Account: Guest, not logged in<br>Address: None     \|     Card: None |   |   |   |   |   |   |   |   |   |   |
| S08.1 | Open TAL-44-14, Nopal (Tile menu). Enter 4 boxes, click Add to cart. If the cart still reads (0), click Add to cart again. | TAL-44-14 × 3 | – | 312 | 0 | – | – | – | M2: "Only 3 in stock." The quantity changes to 3. The cart never holds 4. | R3 |
| S08.2 | In the cart change the quantity to 4, click Update cart. | TAL-44-14 × 3 | – | 312 | 0 | – | – | – | M2: "Only 3 in stock." Quantity is 3. | R3 |
| S08.3 | Add 1 TAL-66-08, Talavera 6x6 Canasta. In the cart click ES. Change TAL-44-14 to 4 and update the cart. Click EN. | TAL-44-14 × 3<br>TAL-66-08 × 1 | – | 440.5 | 0 | – | – | – | M2: "Solo hay 3 en existencia." TAL-66-08 shows M3: "Pedido pendiente: se envía en 4 a 6 semanas." | R3 R22 |
| S08.4 | Open TAL-44-17, Rosa Vieja (Tile menu). | – | – | – | – | – | – | – | "Sold out". No Add to cart button. The sample button is still there. | R3 R4 |
| S09   Sample limits |   |   |   |   |   |   |   |   | Start by 9:13   ·   6 min |   |
| Browser: Chrome, Grace's PC     \|     Account: Guest, not logged in<br>Address: None     \|     Card: None |   |   |   |   |   |   |   |   |   |   |
| S09.1 | Empty the cart. Open TAL-44-01. Click Add one sample. Click it again. | TAL-44-01-S × 1 | – | 4 | 0 | – | – | – | First click: sample added at \$4.00. Second click: M4: "One sample per pattern." Quantity stays 1. | R4 |
| S09.2 | In the cart change the sample quantity to 2, click Update cart. | TAL-44-01-S × 1 | – | 4 | 0 | – | – | – | M4: "One sample per pattern." Quantity stays 1. | R4 |
| S09.3 | Add one sample each of TAL-44-02, TAL-44-03, TAL-44-10 (on clearance), TAL-44-17 (sold out) and SAL-12-RG. | TAL-44-01-S × 1<br>TAL-44-02-S × 1<br>TAL-44-03-S × 1<br>TAL-44-10-S × 1<br>TAL-44-17-S × 1<br>SAL-12-RG-S × 1 | – | 24 | 0 | – | – | – | All are accepted, \$4.00 each. Cart (6). Order weight 3 lb. | R4 R8 |

… (125 more rows in the original file)

**Sheet: Live check**

| Live check |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Gabriel, Thursday, 7:00 to 7:15, right after the release goes live. Chrome on a PC and Safari on the office iPhone. |   |   |   |   |   |   |   |   |   |   |
| Place one order only, in L7. In every other step stop before Place order. Test cards and test logins do not work on live. Never write the company card number in this file. |   |   |   |   |   |   |   |   |   |   |
| If any step fails, call Jonathan at once. He puts the old version back, and he is reachable until 9:00. Then repeat L1 to L6 on the old version. Do not place a second order. |   |   |   |   |   |   |   |   |   |   |
| Step | Time | Min | Do this | Merchandise | Discount | Shipping | Tax | Total | You must also see | Covers |
| L1 | 7:00 | 1 | In Chrome open a private window. Go to https://www.nolanatileimports.com. | – | – | – | – | – | No orange STAGING bar. The store opens in English. Cart (0). |   |
| L2 | 7:01 | 3 | Add 3 SET-THN-50, Thinset Mortar (Setting materials). Go to checkout as a guest: First name Release, last name Test, your own work email, 100 Test St, McAllen, TX 78501. Phone blank. Do not place the order. | – | – | 72 | – | – | Order weight 150 lb. Parcel. The other amounts follow the live price of the day, so check shipping only. | R8 R9 |
| L3 | 7:04 | 2 | Change to 4 bags. At checkout look at Delivery location on Home, change it to Business with dock, then back to Home. Do not place the order. | – | – | 260 | – | – | Order weight 200 lb. Freight. Home \$260.00, Business with dock \$165.00, Home again \$260.00, each at once. | R10 R11<br>WEB-060<br>WEB-062 |
| L4 | 7:06 | 1 | Remove the thinset. Add one sample of TAL-44-01 (Tile). Go to checkout, same address, Parcel. | 4 | 0 | 9.5 | 1.11 | 14.61 | Tax is on the sample and the shipping. | R4 R9 R16<br>WEB-051 |
| L5 | 7:07 | 1 | Change the address to 500 Test St, Honolulu, HI 96813. | – | – | – | – | – | M11: "We don't ship to this address. You can choose will call in McAllen." Only will call is offered. | R15<br>WEB-053 |
| L6 | 7:08 | 1 | Click ES. Open the cart. Click EN. | – | – | – | – | – | The sample is still in the cart at \$4.00. The page is in Spanish, then English again. | R22<br>WEB-055 |
| L7 | 7:09 | 2 | THE ONE LIVE ORDER. Go to checkout. Name, email as in L2, and the billing address of the company card. Choose Will call. Enter the company card. Click Place order once. Write the order number in Run record. | 4 | 0 | 0 | 0.33 | 4.33 | "Thank you. Your order is in." with one order number. Same five amounts. | R13 R16 R19 R21 |
| L8 | 7:11 | 2 | While the emails arrive: on the office iPhone, in Safari, add one sample of TAL-44-01 and go to checkout. Scroll to Place order. Tap ES, look again. Do not tap Place order. Remove the sample. | – | – | – | – | – | In both languages the whole Place order button is in view. Nothing covers it. | R22<br>WEB-065 |
| L9 | 7:13 | 2 | Check your own inbox and the orders@ inbox. Fill in Run record. | – | – | – | – | – | One order email in each, within five minutes, in English, total \$4.33. | R21 |
| L10 | Same day | – | GRACE. In the live store admin open the order from L7. Refund the full amount to the company card. Write the time in Run record. | – | – | – | – | 4.33 | One order and one charge for this test, \$4.33. After the refund the order shows as Refunded, so nobody pulls the sample. | R19 |
| The sample is \$4.00. Will call is taxed, so the card is charged \$4.33 and Grace refunds \$4.33. |   |   |   |   |   |   |   |   |   |   |
| If live has fewer than 4 bags of thinset, use any 4x4 Talavera tile: 4 boxes weigh 150 lb (L2, \$72.00), and 4 boxes plus one sample weigh 151 lb (L3, same freight amounts). |   |   |   |   |   |   |   |   |   |   |
| This check cannot show that warehouse@ gets freight orders on live, because the one order is will call. Staging covers that in S17, S22 and S25. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Run record**

| Run record |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One copy of this workbook for each run. Fill in the yellow cells. |   |   |   |   |   |   |   |   |
| Release or version |   |   |   | Pass |   | 0 |   |   |
| On staging since (Tuesday) |   |   |   | Fail |   | 0 |   |   |
| Test date (Wednesday) |   |   |   | Not run |   | 0 |   |   |
| Tested by |   |   |   | Still to mark |   | 25 |   |   |
| Started |   |   |   |   |   |   |   |   |
| Finished |   |   |   |   |   |   |   |   |
| Outcome |   | Not finished: 25 cases still to mark |   |   |   |   |   |   |
| Cases |   |   |   |   |   |   |   |   |
| Case | Browser | What it tests | Start by | Result | Order number | Failed steps | Note |   |
| S01 | Chrome, Grace's PC | Set up | 8:30 |   | no order |   |   |   |
| S02 | Safari, showroom iMac | Backorder item, bought on the iMac | 8:35 |   |   |   |   |   |
| S03 | Safari, office iPhone 13 | Freight order on the iPhone | 8:41 |   |   |   |   |   |
| S04 | Chrome, Judy's Samsung phone | Will call and a declined card, on the Android phone | 8:49 |   |   |   |   |   |
| S05 | Edge, Grace's PC | 5% code with clearance in the cart, on Edge | 8:56 |   |   |   |   |   |
| S06 | Chrome, Grace's PC | Coverage calculator | 9:02 |   | no order |   |   |   |
| S07 | Chrome, Grace's PC | Whole numbers only | 9:05 |   | no order |   |   |   |
| S08 | Chrome, Grace's PC | Stock limits | 9:09 |   | no order |   |   |   |
| S09 | Chrome, Grace's PC | Sample limits | 9:13 |   | no order |   |   |   |
| S10 | Chrome, Grace's PC | Samples-only order, Place order clicked twice | 9:19 |   |   |   |   |   |
| S11 | Chrome, Grace's PC | Required fields and ZIP | 9:24 |   |   |   |   |   |
| S12 | Chrome, Grace's PC | The worked example in rev. 7, order to cancellation | 9:29 |   |   |   |   |   |
| S13 | Chrome, Grace's PC | Promo code rules | 9:37 |   | no order |   |   |   |
| S14 | Chrome, Grace's PC | Free shipping in Texas at \$500.00 | 9:45 |   | no order |   |   |   |
| S15 | Chrome, Grace's PC | Parcel rates and the 150 lb limit | 9:52 |   | no order |   |   |   |
| S16 | Chrome, Grace's PC | Freight rates and the 4,000 lb limit | 10:02 |   | no order |   |   |   |
| S17 | Chrome, Grace's PC | Freight order: delivery fees, phone, warehouse email | 10:11 |   |   |   |   |   |
| S18 | Chrome, Grace's PC | Where we do not ship | 10:18 |   |   |   |   |   |
| S19 | Chrome, Grace's PC | Declined card and bank check | 10:24 |   |   |   |   |   |
| S20 | Chrome, Grace's PC | Bank transfer at \$2,500.00 | 10:31 |   |   |   |   |   |
| S21 | Chrome, Grace's PC | Trade prices | 10:37 |   | no order |   |   |   |
| S22 | Chrome, Grace's PC | Order in Spanish, trade account | 10:44 |   |   |   |   |   |
| S23 | Chrome, Grace's PC | Trade rounding and free shipping | 10:54 |   | no order |   |   |   |
| S24 | Chrome, Grace's PC | Resale certificate | 10:58 |   |   |   |   |   |
| S25 | Firefox, Grace's PC | Close out | 11:03 |   | no order |   |   |   |
| Failures. One line each. Save the screenshot the same day: staging is wiped at 2:00 a.m. |   |   |   |   |   |   |   |   |
| No. | Step and browser | Expected, from the test sheet | Order number | Wrong amount? | Order can't be completed? | Stops the release? | What you saw, exactly, and how to get there again | Screenshot file |
| 1 |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |
| Decision, noon |   |   |   |   |   |   |   |   |
| Go or no-go |   |   |   |   |   |   |   |   |
| Decided by |   |   |   |   |   |   |   |   |
| Time |   |   |   |   |   |   |   |   |
| Reason, if a failure is let through |   |   |   |   |   |   |   |   |
| Live check, Thursday |   |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |
| Checked by |   |   |   |   |   |   |   |   |
| Live at |   |   |   |   |   |   |   |   |
| Check finished |   |   |   |   |   |   |   |   |
| Step | What it checks |   | Time | Result | Order number | What you saw, if it failed |   |   |
| L1 | Store opens, not staging |   | 7:00 |   | – |   |   |   |

… (10 more rows in the original file)

**Sheet: Coverage**

| Coverage |   |   |   |   |
|---|---|---|---|---|
| Which step tests which rule, issue and message. Step numbers are on the Staging tests and Live check sheets. |   |   |   |   |
| Issue log: 16 cart and checkout problems, each with a case |   |   |   |   |
| Issue | Where | What happened | Staging steps | Live steps |
| WEB-042 | Cart | Customer typed 2.5 boxes and the cart took it. Order came through for 2.5 boxes of TAL-44-05. | S07.1, S07.3 | – |
| WEB-044 | Checkout | Customer's card was declined and the cart came back empty. She had to start over and called us. | S04.4, S19.2, S19.3, S22.6 | – |
| WEB-046 | Product page | Coverage calculator: 100 sq ft with the 10% box ticked said 12 boxes of 4x4. Should be 11. | S06.2, S06.4 | – |
| WEB-047 | Cart | Order came in with 8 samples. Limit is 6. | S09.5 | – |
| WEB-048 | Cart | Trade customer used a promo code and got it on top of the 15%. | S21.3, S22.2 | – |
| WEB-050 | Email | Customer ordered on the Spanish site and the confirmation email came in English. | S22.8 | – |
| WEB-051 | Checkout | Texas orders: no sales tax on the shipping charge. Tax was figured on merchandise only. | S05.3, S10.1, S12.3, S17.1 | L4 |
| WEB-053 | Checkout | Honolulu order went through at the Zone 4 parcel rate. We refunded it. | S18.1, S18.2, S18.3, S18.4, S22.3 | L5 |
| WEB-054 | Cart | Promo code took 10% off clearance liner TRM-LN-26. | S05.2, S13.2, S13.5 | – |
| WEB-055 | Cart | Switching to Español with items in the cart empties the cart. | S07.4, S09.6, S13.4, S16.10, S22.1 | L6 |
| WEB-057 | Checkout | Customer with a resale certificate on file was charged tax when he picked will call. No tax when shipped. | S24.2, S24.3 | – |
| WEB-058 | Checkout | Customer clicked Place order twice. Two orders, two charges. | S03.6, S10.3, S10.4, S25.1 | – |
| WEB-060 | Checkout | Freight order: customer changed Business with dock to Home and the \$95 was not added. | S03.5, S17.4 | L3 |
| WEB-062 | Checkout | Orders over 150 lb charged the top parcel rate instead of freight. Five orders, Feb 12 to 18. | S15.12, S16.1, S16.2, S16.3, S16.4 | L3 |
| WEB-063 | Email | Warehouse did not get the copy of a freight order. Found it in the order list two days later. | S17.7, S22.8, S25.2 | – |
| WEB-065 | Checkout | iPhone: the language bar sits on top of the Place order button in Safari. Customer could not tap it. | S03.2 | L8 |
| Issue log: 9 left out, not cart or checkout |   |   |   |   |
| Issue | Where | What happened |   |   |
| WEB-041 | Gallery | Photos on the Saltillo gallery page load sideways on phones. |   |   |
| WEB-043 | Footer | Saturday showroom hours wrong in the footer. |   |   |
| WEB-045 | Newsletter | Newsletter sign-up sends the welcome email twice. |   |   |
| WEB-049 | Blog | Blog post on sealing Saltillo shows the draft banner to everyone. |   |   |
| WEB-052 | Downloads | Tile care guide PDF link gives page not found. |   |   |
| WEB-056 | Contact form | Forty junk messages overnight through the contact form. |   |   |
| WEB-059 | Home page | Holiday closing banner covers the menu on tablets. |   |   |
| WEB-061 | Search | Searching "cobalto" finds nothing. |   |   |
| WEB-064 | Gallery | Gallery slow to open on phones. |   |   |
| Rules, rev. 7: all 22 |   |   |   |   |
| Rule | Part of the rule |   | Staging steps | Live steps |
| R1 | Tile, by the box: whole numbers only, product page and cart |   | S07.1, S07.2, S07.3 | – |
| R1 | Other goods, by the piece: whole numbers only |   | S07.5 |   |
| R2 | 10% added, rounded up to a full box |   | S06.1, S06.5 | – |
| R2 | Exact fit is not rounded up |   | S06.2, S06.3, S06.4 |   |
| R3 | Cannot order more than stock, product page and cart |   | S08.1, S08.2 | – |
| R3 | Zero stock: Sold out, no Add to cart button |   | S08.4 |   |
| R3 | Backorder items sell at zero stock, with the notice |   | S02.1, S02.2, S02.4 |   |
| R4 | Sample: \$4.00, 0.5 lb, no stock limit |   | S09.3, S12.1 | L4 |
| R4 | One per pattern, product page and cart |   | S09.1, S09.2 |   |
| R4 | Six per order, product page and cart |   | S09.4, S09.5 |   |
| R4 | No discount on samples: code or trade |   | S12.2, S13.5, S21.2 |   |
| R5 | Clearance at the sale price, no code, no trade discount |   | S05.1, S05.2, S13.5, S21.2 | – |
| R6 | 15% off Tile and Trim only, after login, shown as unit price |   | S21.1, S21.2 | – |
| R6 | Rounded on the unit price, then multiplied |   | S23.1 |   |
| R7 | Percentage of eligible items, figured once |   | S05.2, S12.2, S13.5 | – |
| R7 | Minimum: just under, exactly at, and lost again |   | S13.1, S13.2, S13.7, S13.8 |   |
| R7 | One code per order |   | S13.6 |   |
| R7 | Expired code |   | S13.3 |   |
| R7 | No codes on trade accounts |   | S21.3, S22.2 |   |
| R8 | Weight adds up with samples and rounds up |   | S09.3, S12.1, S15.12, S16.9 | L2 |
| R9 | Parcel: all seven weight bands, all four zones |   | S15.1, S15.2, S15.3, S15.4, S15.5, S15.6, S15.7, S15.8, S15.9, S15.10 | L2, L4 |
| R9 | Samples only: flat \$9.50 in any zone |   | S10.1, S10.2 |   |
| R10 | 150 lb is parcel, 151 lb is freight |   | S15.7, S15.12 | L3 |
| R10 | Freight: all five weight bands, all four zones |   | S16.1, S16.2, S16.3, S16.4, S16.5, S16.6, S16.7, S16.8 |   |
| R10 | Freight class ships freight at any weight |   | S03.3, S17.1 |   |
| R11 | Three fees, starts on Home, changes at once |   | S17.1, S17.2, S17.3, S17.4 | L3 |
| R11 | Parcel orders do not show the list |   | S02.3 |   |

… (53 more rows in the original file)

**Sheet: Amounts**

| How each amount was worked out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| For whoever keeps the test up to date. Prices from staging-products.csv, rates from shipping-rates-2026.xlsx. Discount, shipping, tax and total are formulas. If a rate changes, correct it here, then correct any step marked CHANGE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Cart | Account | Code | Merchandise | Eligible for code | Code % | Discount | Weight, lb | Order weight | Ships as | Zone | Rate | Delivery fee | Shipping | Tax rate |
| S02.3 | TAL-66-08 × 2 | Guest |   | 257 | 0 | 0 | 0 | 82 | 82 | Parcel | 3 | 81 | 0 | 81 | 0 |
| S03.3 | CAN-SIL-48 × 1 | Guest |   | 128 | 0 | 0 | 0 | 74 | 74 | Freight | 4 | 340 | 95 | 435 | 0 |
| S03.4 | CAN-SIL-48 × 1 | Guest |   | 128 | 0 | 0 | 0 | 74 | 74 | Freight | 4 | 340 | 0 | 340 | 0 |
| S04.2 | TAL-44-06 × 1<br>TAL-44-09 × 1 | Guest |   | 180 | 0 | 0 | 0 | 75 | 75 | Parcel | 1 | 38 | 0 | 38 | 0.0825 |
| S04.3 | TAL-44-06 × 1<br>TAL-44-09 × 1 | Guest |   | 180 | 0 | 0 | 0 | 75 | 75 | Will call | 1 | 0 | 0 | 0 | 0.0825 |
| S05.3 | TAL-44-12 × 1<br>TAL-44-08 × 1<br>TRM-LN-26 × 1 | Retail | TEST5 | 232.5 | 203 | 0.05 | -10.15 | 87 | 87 | Parcel | 1 | 49 | 0 | 49 | 0.0825 |
| S10.1 | TAL-44-01-S × 1<br>TAL-44-02-S × 1<br>TAL-44-03-S × 1<br>TAL-44-10-S × 1<br>TAL-44-17-S × 1<br>SAL-12-RG-S × 1 | Guest |   | 24 | 0 | 0 | 0 | 3 | 3 | Parcel, samples only | 1 | 9.5 | 0 | 9.5 | 0.0825 |
| S10.2 | TAL-44-01-S × 1<br>TAL-44-02-S × 1<br>TAL-44-03-S × 1<br>TAL-44-10-S × 1<br>TAL-44-17-S × 1<br>SAL-12-RG-S × 1 | Guest |   | 24 | 0 | 0 | 0 | 3 | 3 | Parcel, samples only | 4 | 9.5 | 0 | 9.5 | 0 |
| S11.2 | SET-TRW-04 × 1 | Guest |   | 14.25 | 0 | 0 | 0 | 1.5 | 2 | Parcel | 2 | 14.75 | 0 | 14.75 | 0 |
| S12.3 | TAL-44-01 × 3<br>TAL-44-08-S × 1 | Retail | TEST10 | 287.5 | 283.5 | 0.1 | -28.35 | 113 | 113 | Parcel | 1 | 60.5 | 0 | 60.5 | 0.0825 |
| S14.1 | MUR-SOL-20 × 4 | Retail |   | 500 | 0 | 0 | 0 | 96 | 96 | Parcel, free | 1 | 0 | 0 | 0 | 0.0825 |
| S14.2 | MUR-SOL-20 × 4 | Retail | TEST10 | 500 | 500 | 0.1 | -50 | 96 | 96 | Parcel | 1 | 49 | 0 | 49 | 0.0825 |
| S14.3 | MUR-SOL-20 × 4 | Retail |   | 500 | 0 | 0 | 0 | 96 | 96 | Parcel | 2 | 63 | 0 | 63 | 0 |
| S14.4 | MUR-ARB-30 × 2<br>TAL-66-01 × 1 | Retail |   | 496 | 0 | 0 | 0 | 113 | 113 | Parcel | 1 | 60.5 | 0 | 60.5 | 0.0825 |
| S14.5 | MUR-ARB-30 × 2<br>TAL-66-01 × 1<br>TAL-66-01-S × 1 | Retail |   | 500 | 0 | 0 | 0 | 113.5 | 114 | Parcel, free | 1 | 0 | 0 | 0 | 0.0825 |
| S15.1 | SET-SLR-GL × 1<br>SET-SPG-01 × 1 | Retail |   | 56.95 | 0 | 0 | 0 | 10 | 10 | Parcel | 1 | 12.5 | 0 | 12.5 | 0.0825 |
| S15.2 | SET-GRT-WH × 1 | Retail |   | 21.75 | 0 | 0 | 0 | 25 | 25 | Parcel | 2 | 22.5 | 0 | 22.5 | 0 |
| S15.3 | SET-THN-50 × 1 | Retail |   | 24.5 | 0 | 0 | 0 | 50 | 50 | Parcel | 3 | 44 | 0 | 44 | 0 |
| S15.4 | SET-THN-50 × 1<br>SET-GRT-WH × 1 | Retail |   | 46.25 | 0 | 0 | 0 | 75 | 75 | Parcel | 4 | 79 | 0 | 79 | 0 |
| S15.5 | SET-THN-50 × 2 | Retail |   | 49 | 0 | 0 | 0 | 100 | 100 | Parcel | 1 | 49 | 0 | 49 | 0.0825 |
| S15.6 | SET-THN-50 × 2<br>SET-GRT-WH × 1 | Retail |   | 70.75 | 0 | 0 | 0 | 125 | 125 | Parcel | 3 | 100.5 | 0 | 100.5 | 0 |
| S15.7 | SET-THN-50 × 3 | Retail |   | 73.5 | 0 | 0 | 0 | 150 | 150 | Parcel | 1 | 72 | 0 | 72 | 0.0825 |
| S15.8 | SET-THN-50 × 3 | Retail |   | 73.5 | 0 | 0 | 0 | 150 | 150 | Parcel | 2 | 93 | 0 | 93 | 0 |
| S15.9 | SET-THN-50 × 3 | Retail |   | 73.5 | 0 | 0 | 0 | 150 | 150 | Parcel | 3 | 120 | 0 | 120 | 0 |
| S15.10 | SET-THN-50 × 3 | Retail |   | 73.5 | 0 | 0 | 0 | 150 | 150 | Parcel | 4 | 153 | 0 | 153 | 0 |
| S15.11 | SET-THN-50 × 3 | Retail |   | 73.5 | 0 | 0 | 0 | 150 | 150 | Parcel | 4 | 153 | 0 | 153 | 0 |
| S15.12 | SET-THN-50 × 3<br>SET-SPG-01 × 1 | Retail |   | 82.45 | 0 | 0 | 0 | 150.5 | 151 | Freight | 1 | 165 | 95 | 260 | 0.0825 |
| S16.1 | SET-THN-50 × 10 | Retail |   | 245 | 0 | 0 | 0 | 500 | 500 | Freight | 1 | 165 | 0 | 165 | 0.0825 |
| S16.2 | SET-THN-50 × 10 | Retail |   | 245 | 0 | 0 | 0 | 500 | 500 | Freight | 2 | 210 | 0 | 210 | 0 |
| S16.3 | SET-THN-50 × 10 | Retail |   | 245 | 0 | 0 | 0 | 500 | 500 | Freight | 3 | 265 | 0 | 265 | 0 |
| S16.4 | SET-THN-50 × 10 | Retail |   | 245 | 0 | 0 | 0 | 500 | 500 | Freight | 4 | 340 | 0 | 340 | 0 |
| S16.5 | SET-THN-50 × 20 | Retail |   | 490 | 0 | 0 | 0 | 1000 | 1000 | Freight | 3 | 375 | 0 | 375 | 0 |
| S16.6 | SET-THN-50 × 40 | Retail |   | 980 | 0 | 0 | 0 | 2000 | 2000 | Freight | 1 | 340 | 0 | 340 | 0.0825 |
| S16.7 | SET-THN-50 × 60 | Retail |   | 1470 | 0 | 0 | 0 | 3000 | 3000 | Freight | 4 | 960 | 0 | 960 | 0 |
| S16.8 | SET-THN-50 × 80 | Retail |   | 1960 | 0 | 0 | 0 | 4000 | 4000 | Freight | 2 | 725 | 0 | 725 | 0 |
| S16.9 | SET-THN-50 × 80<br>SET-SPG-01 × 1 | Retail |   | 1968.95 | 0 | 0 | 0 | 4000.5 | 4001 | Will call | 2 | 0 | 0 | 0 | 0.0825 |
| S17.1 | CAN-SL-24 × 1 | Retail |   | 92 | 0 | 0 | 0 | 62 | 62 | Freight | 1 | 165 | 95 | 260 | 0.0825 |
| S17.2 | CAN-SL-24 × 1 | Retail |   | 92 | 0 | 0 | 0 | 62 | 62 | Freight | 1 | 165 | 60 | 225 | 0.0825 |
| S17.3 | CAN-SL-24 × 1 | Retail |   | 92 | 0 | 0 | 0 | 62 | 62 | Freight | 1 | 165 | 0 | 165 | 0.0825 |
| S18.5 | TAL-44-06 × 1 | Retail |   | 82 | 0 | 0 | 0 | 37.5 | 38 | Will call | none | 0 | 0 | 0 | 0.0825 |
| S19.1 | TAL-44-05 × 2 | Retail |   | 172 | 0 | 0 | 0 | 75 | 75 | Parcel | 3 | 62 | 0 | 62 | 0 |
| S20.1 | TAL-44-05 × 10<br>TAL-66-07 × 10 | Retail |   | 2145 | 0 | 0 | 0 | 785 | 785 | Freight | 1 | 225 | 0 | 225 | 0.0825 |
| S20.2 | TAL-44-05 × 10<br>TAL-66-07 × 10 | Retail |   | 2145 | 0 | 0 | 0 | 785 | 785 | Freight | 2 | 295 | 0 | 295 | 0 |
| S20.3 | TAL-44-05 × 10<br>TAL-66-07 × 10 | Retail |   | 2145 | 0 | 0 | 0 | 785 | 785 | Freight | 2 | 295 | 60 | 355 | 0 |
| S22.5 | TAL-44-03 × 2<br>TRM-QR-BL × 1<br>TAL-44-10 × 1<br>TAL-44-03-S × 1<br>MUR-GDL-20 × 1<br>SNK-OV-AZ × 1<br>CAN-SL-24 × 1<br>SET-GRT-WH × 1 | Trade |   | 699.95 | 0 | 0 | 0 | 261.5 | 262 | Freight | 1 | 165 | 95 | 260 | 0.0825 |
| S23.1 | TAL-44-01 × 4 | Trade |   | 321.32 | 0 | 0 | 0 | 150 | 150 | Parcel | 1 | 72 | 0 | 72 | 0.0825 |
| S23.2 | TRM-BN-AZ × 12 | Trade |   | 459 | 0 | 0 | 0 | 138 | 138 | Parcel | 1 | 72 | 0 | 72 | 0.0825 |
| S24.1 | TAL-66-06 × 2 | Resale |   | 168.3 | 0 | 0 | 0 | 82 | 82 | Parcel | 1 | 49 | 0 | 49 | 0 |
| S24.2 | TAL-66-06 × 2 | Resale |   | 168.3 | 0 | 0 | 0 | 82 | 82 | Will call | 1 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

## release-test-procedure.docx

[Open the file](output/release-test-procedure.docx) · Word document, 39 KB

Nolana Tile Imports. Version 1, March 2026. First use April 15, 2026. Replaces the August 2024 website check. The test steps and the record sheet are in the workbook cart-checkout-release-test.xlsx. The measure is the cart and checkout rules, rev. 7.

#### Who does what, and when

| **When**                    | **Who**                     | **What**                                                                                                                                                                                       |
|-----------------------------|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Second Tuesday of the month | Jonathan                    | Puts the release on staging by the end of the day, so the 2:00 a.m. reset gives a clean start. Tells Grace, Gabriel and Priya.                                                                 |
| Tuesday                     | Grace                       | Asks Judy for her Samsung phone for about 10 minutes on Wednesday morning.                                                                                                                     |
| Wednesday, 8:30 to 11:30    | Grace. Judy if Grace is out | Saves a copy of the workbook, runs S01 to S25 in order, fills in Run record, and sends it to Priya, Gabriel and Jonathan by 11:30. The showroom iMac comes first: it is only free until 10:00. |
| Wednesday, noon             | Priya                       | Decides go or no-go, records it in Run record and tells everyone.                                                                                                                              |
| Thursday, 7:00 a.m.         | Jonathan                    | On a go, puts the release live. Stays reachable until 9:00.                                                                                                                                    |
| Thursday, 7:00 to 7:15      | Gabriel                     | Runs the live check, L1 to L9, and tells Priya and Grace the result. One order only: a \$4.00 sample, will call, company card, \$4.33 with tax.                                                |
| Thursday, same day          | Grace                       | Refunds the \$4.33 and records it (L10).                                                                                                                                                       |

| **2026**     | **Apr** | **May** | **Jun** | **Jul** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** |
|--------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Staging, Tue | 14      | 12      | 9       | 14      | 11      | 8       | 13      | 10      | 8       |
| Test, Wed    | 15      | 13      | 10      | 15      | 12      | 9       | 14      | 11      | 9       |
| Live, Thu    | 16      | 14      | 11      | 16      | 13      | 10      | 15      | 12      | 10      |

#### What stops a release

**A release stops if the test shows either of these:**

- **Any wrong amount**, even by a cent: merchandise, discount, shipping, tax or total.

- **Any order that cannot be completed.**

An order the store should not have taken, such as a second order from a double click or a parcel to Hawaii, counts as a wrong amount: the customer is charged money they do not owe.

Nobody can let these two through. Everything else is Priya's call at noon: a wrong message, English text on a Spanish page, a late email, a case that was not run. Grace does not have to judge. She answers two questions for each failure in Run record, and the sheet shows "STOPS" or "Priya decides".

**After a no-go,** the release waits a week. Jonathan puts the corrected version on staging the next Tuesday, Grace runs the whole test again on Wednesday in a new copy of the workbook, and Priya decides again at noon.

#### How a failure gets written up

1.  Check the cart, account, address and card against the step. Then do the step once more. If it failed either time, it is a failure. If it passed the second time, say so.

2.  Take a screenshot that shows the whole page. Name it with the date and step, for example 2026-04-15 S17.4. Do it then: staging wipes its orders at 2:00 a.m.

3.  Fill in one line under Failures in Run record: step and browser, what the test sheet expects, what you saw word for word, the order number, and the two questions.

4.  Go on with the next case. Do not stop the run, and do not wait for a fix. If staging will not open at all, or was not reset, call Jonathan.

5.  After the run, Gabriel adds each failure to the website issue log under the next WEB number and sends it to Jonathan with the screenshot.

Example: **S17.4, Chrome.** Expected shipping \$260.00, total \$381.04. Saw shipping \$165.00, total \$278.20, after changing Business with dock to Home. Same result twice. No order placed. Wrong amount: Yes. Order can't be completed: No. **STOPS.**

#### If the live check fails

Any failed step counts. Gabriel calls Jonathan at once and does not wait for the end of the check. Jonathan puts the old version back before 9:00. Gabriel repeats L1 to L6 on the old version, without a second order, and tells Priya and Grace. Grace still refunds the \$4.33 if the order went through. The release then goes the same way as a no-go.

#### Keeping the test up to date

Gabriel keeps the blank workbook and changes it before the next release when:

- a cart or checkout problem goes into the issue log. It gets a step, and a line on the Coverage sheet;

- the rules get a new revision, or rates, the staging catalog, test codes or test cards change. The Amounts sheet shows how each amount was worked out;

- browser use shifts. The five browsers in the test made 91.1% of checkout sessions from December 16, 2025 to March 15, 2026. Check once a year that they still make 90%.

Keep every filled-in copy, with its screenshots, in one folder.
