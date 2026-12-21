# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cart-checkout-rules-rev7.docx

[Open the file](inputs/cart-checkout-rules-rev7.docx) · Word document, 40 KB

Nolana Tile Imports. Revision 7, March 3, 2026. Approved by Priya Kelly. Replaces rev. 6 (November 2025).

This is how the web store is meant to behave. If the store does something else, the store is wrong. Quoted messages are written out in both languages in the table at the end. All amounts are rounded to the cent, and half a cent rounds up.

#### Products and quantities

| **Rule** | **What the store does**                                                                                                                                                                                                                                                                                              |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1       | Whole units. Tile and trim sell by the full box. Everything else sells by the piece or bag. Quantities are whole numbers, 1 or more. Anything else gets message M1 and the quantity does not change.                                                                                                                 |
| R2       | Coverage calculator. On tile pages the customer enters square feet and can tick "Add 10% for cuts and breakage". Boxes = square feet (plus 10% if ticked) divided by coverage per box, rounded up to a full box. An exact fit is not rounded up.                                                                     |
| R3       | Stock. Nobody can order more than we have. Asking for more gets M2 and the quantity goes to what is in stock. At zero stock the page says "Sold out" and there is no Add to cart button. Items with Backorders set to "notify" can be ordered at zero stock, in any quantity, and the product page and cart show M3. |
| R4       | Samples. Every tile pattern has a one-piece sample at \$4.00, SKU ending in -S, weight 0.5 lb, no stock limit. Limits are one of each pattern (M4) and six per order (M5), on the product page and in the cart. Samples never get a discount of any kind.                                                            |

#### Prices and discounts

| **Rule** | **What the store does**                                                                                                                                                                                                                                                                                                                         |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R5       | Clearance. An item with a sale price sells at the sale price to everyone. No trade discount and no promo code on top.                                                                                                                                                                                                                           |
| R6       | Trade accounts get 15% off the regular price of items in the Tile and Trim categories, once logged in. Murals, Sinks, Cantera and Setting materials are at regular price. The discount is taken on the unit price, rounded, then multiplied by the quantity. The cart shows the trade price as the unit price.                                  |
| R7       | Promo codes. A code takes its percentage off all items except clearance and samples. If the code has a minimum, those eligible items must come to the minimum or more before the discount (M6 if not). One code per order (M7). Expired codes get M8. Trade accounts cannot use codes (M9). The discount is figured once on the eligible total. |

#### Shipping

| **Rule** | **What the store does**                                                                                                                                                                                                                                  |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R8       | Order weight is the sum of shipping weights, samples included, rounded up to the next whole pound. All limits below use the rounded weight.                                                                                                              |
| R9       | Parcel. Orders of 150 lb or less ship parcel at the rate for the zone and weight in the rate workbook. An order with nothing in it but samples ships for a flat \$9.50 to any zone.                                                                      |
| R10      | Freight. Orders over 150 lb ship freight. So does any order, whatever its weight, that has an item in shipping class "freight".                                                                                                                          |
| R11      | Delivery location. On freight orders the customer picks Home, Business, no dock, or Business with dock. The matching fee is added to the freight rate and changes at once if the choice changes. The field starts on Home. Parcel orders do not show it. |
| R12      | Orders over 4,000 lb cannot be shipped through the site. The customer sees M10, and only will call is offered.                                                                                                                                           |
| R13      | Will call. Pickup at the McAllen warehouse is offered on every order and is free.                                                                                                                                                                        |
| R14      | Free shipping in Texas. Parcel orders to Zone 1 ship free when merchandise after discounts is \$500.00 or more. Samples count toward the \$500.00. Freight is never free.                                                                                |
| R15      | Where we ship. Lower 48 states and DC. Alaska, Hawaii, Puerto Rico and APO/FPO addresses get M11, and only will call is offered.                                                                                                                         |

#### Sales tax

| **Rule** | **What the store does**                                                                                                                                                                                      |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R16      | Texas orders and all will call orders pay 8.25% on merchandise after discounts plus shipping and delivery fees. Orders shipped outside Texas pay no tax. Tax is figured once on the order, not line by line. |
| R17      | Resale certificate. Accounts marked Resale pay no tax on any order, shipped or will call. A trade account without a certificate on file pays tax like anyone else.                                           |

#### Checkout, payment and orders

| **Rule** | **What the store does**                                                                                                                                                                                                                                                                          |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R18      | Required fields: first name, last name, street, city, state, ZIP, email. Phone is required on freight orders only (M12). A ZIP that does not belong to the state gets M13. The order cannot be placed until these are right.                                                                     |
| R19      | Cards. The card is charged once, and the order is made only after the card is approved. Place order works once per order, however many times it is clicked. If the card is declined or the bank's check is not completed, the customer sees M14, no order is made, and the cart stays as it was. |
| R20      | Bank transfer is offered as a second way to pay when the order total, tax and shipping included, is \$2,500.00 or more. The order is saved as On hold. Card orders are saved as Processing.                                                                                                      |
| R21      | After the order. The customer sees an order number on the confirmation page. The customer and orders@ each get one email within five minutes. Freight orders also go to warehouse@. Stock drops by the quantity ordered and goes back up if the order is cancelled.                              |
| R22      | English and Spanish. Switching language keeps the cart, the account and the amounts. The cart, checkout, messages and customer email are all in the language the customer is using. Emails to orders@ and warehouse@ are always in English.                                                      |

#### Worked example

Retail customer in McAllen, home address, with a 10% code that has a \$250.00 minimum. Three boxes of TAL-44-01 at \$94.50 and one sample, TAL-44-08-S.

| **Line**    | **Amount** | **How**                                              |
|-------------|------------|------------------------------------------------------|
| Merchandise | \$287.50   | 3 x \$94.50 + \$4.00                                 |
| Discount    | -\$28.35   | 10% of \$283.50. The sample is left out.             |
| Shipping    | \$60.50    | 113 lb (112.5 + 0.5). Parcel, Zone 1, 101 to 125 lb. |
| Tax         | \$26.37    | 8.25% of \$319.65                                    |
| Total       | \$346.02   |                                                      |

#### Messages

| **No.** | **English**                                                                                | **Español**                                                                                                        |
|---------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| M1      | Enter a whole number, 1 or more.                                                           | Escriba un número entero, 1 o más.                                                                                 |
| M2      | Only {n} in stock.                                                                         | Solo hay {n} en existencia.                                                                                        |
| M3      | Backorder: ships in 4 to 6 weeks.                                                          | Pedido pendiente: se envía en 4 a 6 semanas.                                                                       |
| M4      | One sample per pattern.                                                                    | Una muestra por diseño.                                                                                            |
| M5      | Limit 6 samples per order.                                                                 | Límite de 6 muestras por pedido.                                                                                   |
| M6      | This code needs \${min} of eligible items.                                                 | Este código requiere \${min} en artículos participantes.                                                           |
| M7      | Only one promo code per order.                                                             | Solo un código promocional por pedido.                                                                             |
| M8      | This code has expired.                                                                     | Este código ya venció.                                                                                             |
| M9      | Promo codes can't be used with trade pricing.                                              | Los códigos promocionales no se combinan con precios para profesionales.                                           |
| M10     | This order is over 4,000 lb. Call (956) 555-0148 for a freight quote, or choose will call. | Este pedido pesa más de 4,000 lb. Llame al (956) 555-0148 para una cotización de flete, o elija recoger en bodega. |
| M11     | We don't ship to this address. You can choose will call in McAllen.                        | No hacemos envíos a esta dirección. Puede elegir recoger en bodega en McAllen.                                     |
| M12     | Enter a phone number so the carrier can call you.                                          | Escriba un número de teléfono para que el transportista pueda llamarle.                                            |
| M13     | This ZIP code doesn't match the state.                                                     | Este código postal no corresponde al estado.                                                                       |
| M14     | Your card was not approved. Nothing was charged and your cart is saved.                    | Su tarjeta no fue aprobada. No se hizo ningún cargo y su carrito está guardado.                                    |

## checkout-sessions-by-browser.csv

[Open the file](inputs/checkout-sessions-by-browser.csv) · CSV table, 1 KB

| # Checkout page sessions by device and browser |   |   |   |   |
|---|---|---|---|---|
| # 2025-12-16 to 2026-03-15 |   |   |   |   |
| Device category | Operating system | Browser | Checkout sessions | Orders |
| mobile | iOS | Safari | 498 | 61 |
| desktop | Windows | Chrome | 342 | 74 |
| mobile | Android | Chrome | 171 | 17 |
| desktop | macOS | Safari | 84 | 19 |
| desktop | Windows | Edge | 77 | 15 |
| mobile | Android | Samsung Internet | 31 | 3 |
| desktop | macOS | Chrome | 29 | 6 |
| desktop | Windows | Firefox | 22 | 4 |
| tablet | iPadOS | Safari | 19 | 3 |
| mobile | iOS | Chrome | 8 | 1 |
| desktop | ChromeOS | Chrome | 3 | 0 |
| desktop | Linux | Firefox | 2 | 0 |

## shipping-rates-2026.xlsx

[Open the file](inputs/shipping-rates-2026.xlsx) · Excel workbook, 9 KB

**Sheet: Parcel**

| Parcel rates, per order |   |   |   |   |   |
|---|---|---|---|---|---|
| Effective January 5, 2026. Use the order weight after rounding up (rule R8). |   |   |   |   |   |
| Over (lb) | Up to and including (lb) | Zone 1 | Zone 2 | Zone 3 | Zone 4 |
| 0 | 10 | 12.5 | 14.75 | 17.5 | 21 |
| 10 | 25 | 18 | 22.5 | 28 | 34.5 |
| 25 | 50 | 27.5 | 35 | 44 | 56 |
| 50 | 75 | 38 | 48.5 | 62 | 79 |
| 75 | 100 | 49 | 63 | 81 | 103.5 |
| 100 | 125 | 60.5 | 78 | 100.5 | 128 |
| 125 | 150 | 72 | 93 | 120 | 153 |

**Sheet: Freight**

| Freight rates, per order |   |   |   |   |   |
|---|---|---|---|---|---|
| Effective January 5, 2026. Orders over 150 lb, or any item in shipping class "freight". Under 150 lb pays the first band. |   |   |   |   |   |
| Over (lb) | Up to and including (lb) | Zone 1 | Zone 2 | Zone 3 | Zone 4 |
| 0 | 500 | 165 | 210 | 265 | 340 |
| 500 | 1000 | 225 | 295 | 375 | 480 |
| 1000 | 2000 | 340 | 440 | 565 | 720 |
| 2000 | 3000 | 455 | 590 | 755 | 960 |
| 3000 | 4000 | 560 | 725 | 930 | 1185 |

**Sheet: Delivery fees**

| Freight delivery fees |   |
|---|---|
| Added to the freight rate. Not charged on parcel orders. |   |
| Delivery location | Fee |
| Home | 95 |
| Business, no dock | 60 |
| Business with dock | 0 |

**Sheet: Zones**

| Shipping zones by state |   |   |
|---|---|---|
| Lower 48 states and DC only. No zone for Alaska, Hawaii, Puerto Rico or APO/FPO. |   |   |
| State | Code | Zone |
| Alabama | AL | 3 |
| Arizona | AZ | 3 |
| Arkansas | AR | 2 |
| California | CA | 4 |
| Colorado | CO | 3 |
| Connecticut | CT | 4 |
| Delaware | DE | 4 |
| District of Columbia | DC | 4 |
| Florida | FL | 3 |
| Georgia | GA | 3 |
| Idaho | ID | 4 |
| Illinois | IL | 3 |
| Indiana | IN | 3 |
| Iowa | IA | 3 |
| Kansas | KS | 3 |
| Kentucky | KY | 3 |
| Louisiana | LA | 2 |
| Maine | ME | 4 |
| Maryland | MD | 4 |
| Massachusetts | MA | 4 |
| Michigan | MI | 4 |
| Minnesota | MN | 3 |
| Mississippi | MS | 3 |
| Missouri | MO | 3 |
| Montana | MT | 4 |
| Nebraska | NE | 3 |
| Nevada | NV | 4 |
| New Hampshire | NH | 4 |
| New Jersey | NJ | 4 |
| New Mexico | NM | 2 |
| New York | NY | 4 |
| North Carolina | NC | 3 |
| North Dakota | ND | 4 |
| Ohio | OH | 3 |
| Oklahoma | OK | 2 |
| Oregon | OR | 4 |
| Pennsylvania | PA | 4 |
| Rhode Island | RI | 4 |
| South Carolina | SC | 3 |
| South Dakota | SD | 4 |
| Tennessee | TN | 3 |
| Texas | TX | 1 |
| Utah | UT | 3 |
| Vermont | VT | 4 |
| Virginia | VA | 4 |
| Washington | WA | 4 |
| West Virginia | WV | 4 |
| Wisconsin | WI | 3 |
| Wyoming | WY | 4 |

## staging-products.csv

[Open the file](inputs/staging-products.csv) · CSV table, 5 KB

| SKU | Name | Category | Regular price | Sale price | Sold by | Pieces per box | Coverage sq ft per box | Shipping weight lb | Shipping class | Stock | Backorders |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TAL-44-01 | Talavera 4x4 Puebla Azul | Tile | 94.50 |   | box | 90 | 10 | 37.5 |   | 62 | no |
| TAL-44-02 | Talavera 4x4 Puebla Verde | Tile | 94.50 |   | box | 90 | 10 | 37.5 |   | 48 | no |
| TAL-44-03 | Talavera 4x4 Girasol | Tile | 98.00 |   | box | 90 | 10 | 37.5 |   | 41 | no |
| TAL-44-04 | Talavera 4x4 Margarita Amarilla | Tile | 98.00 |   | box | 90 | 10 | 37.5 |   | 37 | no |
| TAL-44-05 | Talavera 4x4 Azul Cobalto Solid | Tile | 86.00 |   | box | 90 | 10 | 37.5 |   | 74 | no |
| TAL-44-06 | Talavera 4x4 Blanco Antiguo Solid | Tile | 82.00 |   | box | 90 | 10 | 37.5 |   | 88 | no |
| TAL-44-07 | Talavera 4x4 Terracota Solid | Tile | 82.00 |   | box | 90 | 10 | 37.5 |   | 56 | no |
| TAL-44-08 | Talavera 4x4 Colibrí | Tile | 108.50 |   | box | 90 | 10 | 37.5 |   | 29 | no |
| TAL-44-09 | Talavera 4x4 Flor de Lis | Tile | 98.00 |   | box | 90 | 10 | 37.5 |   | 33 | no |
| TAL-44-10 | Talavera 4x4 Cenefa Roja | Tile | 98.00 | 79.00 | box | 90 | 10 | 37.5 |   | 14 | no |
| TAL-44-11 | Talavera 4x4 Paloma | Tile | 108.50 |   | box | 90 | 10 | 37.5 |   | 22 | no |
| TAL-44-12 | Talavera 4x4 Hojas | Tile | 94.50 |   | box | 90 | 10 | 37.5 |   | 40 | no |
| TAL-44-13 | Talavera 4x4 Limones | Tile | 104.00 |   | box | 90 | 10 | 37.5 |   | 35 | no |
| TAL-44-14 | Talavera 4x4 Nopal | Tile | 104.00 |   | box | 90 | 10 | 37.5 |   | 3 | no |
| TAL-44-15 | Talavera 4x4 Estrella Negra | Tile | 98.00 | 74.50 | box | 90 | 10 | 37.5 |   | 9 | no |
| TAL-44-16 | Talavera 4x4 Damasco Gris | Tile | 102.00 |   | box | 90 | 10 | 37.5 |   | 27 | no |
| TAL-44-17 | Talavera 4x4 Rosa Vieja | Tile | 98.00 |   | box | 90 | 10 | 37.5 |   | 0 | no |
| TAL-44-18 | Talavera 4x4 Pescado | Tile | 108.50 |   | box | 90 | 10 | 37.5 |   | 18 | no |
| TAL-66-01 | Talavera 6x6 Puebla Azul | Tile | 118.00 |   | box | 40 | 10 | 41 |   | 31 | no |
| TAL-66-02 | Talavera 6x6 Sevilla | Tile | 124.00 |   | box | 40 | 10 | 41 |   | 26 | no |
| TAL-66-03 | Talavera 6x6 Granada | Tile | 124.00 |   | box | 40 | 10 | 41 |   | 24 | no |
| TAL-66-04 | Talavera 6x6 Mosaico Verde | Tile | 118.00 | 92.00 | box | 40 | 10 | 41 |   | 11 | no |
| TAL-66-05 | Talavera 6x6 Azul Cobalto Solid | Tile | 104.00 |   | box | 40 | 10 | 41 |   | 38 | no |
| TAL-66-06 | Talavera 6x6 Blanco Antiguo Solid | Tile | 99.00 |   | box | 40 | 10 | 41 |   | 45 | no |
| TAL-66-07 | Talavera 6x6 Luna | Tile | 128.50 |   | box | 40 | 10 | 41 |   | 19 | no |
| TAL-66-08 | Talavera 6x6 Canasta | Tile | 128.50 |   | box | 40 | 10 | 41 |   | 0 | notify |
| SAL-12-RG | Saltillo 12x12 Regular, unsealed | Tile | 38.50 |   | box | 10 | 10 | 54 |   | 210 | no |
| SAL-12-MG | Saltillo 12x12 Manganese, unsealed | Tile | 46.00 |   | box | 10 | 10 | 54 |   | 145 | no |
| SAL-12-SE | Saltillo 12x12 Regular, sealed | Tile | 52.00 |   | box | 10 | 10 | 55 |   | 118 | no |
| SAL-16-RG | Saltillo 16x16 Regular, unsealed | Tile | 49.50 |   | box | 6 | 10.67 | 62 |   | 90 | no |
| SAL-HX-08 | Saltillo Hexagon 8 in, unsealed | Tile | 44.00 |   | box | 24 | 9.6 | 51 |   | 76 | no |
| SAL-PK-PT | Saltillo Picket 4x12, unsealed | Tile | 47.00 | 36.00 | box | 30 | 9.2 | 49 |   | 22 | no |
| SAL-SP-12 | Saltillo Super 12x12, sealed | Tile | 68.00 |   | box | 10 | 10 | 58 |   | 0 | notify |
| TRM-QR-AZ | Quarter Round 1x6, Azul Cobalto | Trim | 39.00 |   | box | 24 |   | 11.5 |   | 44 | no |
| TRM-QR-BL | Quarter Round 1x6, Blanco Antiguo | Trim | 36.00 |   | box | 24 |   | 11.5 |   | 52 | no |
| TRM-QR-TC | Quarter Round 1x6, Terracota | Trim | 36.00 |   | box | 24 |   | 11.5 |   | 38 | no |
| TRM-BN-44 | Bullnose 4x4, Blanco Antiguo | Trim | 42.50 |   | box | 24 |   | 11.5 |   | 30 | no |
| TRM-BN-AZ | Bullnose 4x4, Azul Cobalto | Trim | 45.00 |   | box | 24 |   | 11.5 |   | 28 | no |
| TRM-ST-RG | Saltillo Stair Tread 12 in | Trim | 58.00 |   | box | 6 |   | 44 |   | 36 | no |
| TRM-LN-26 | Liner 2x6, Cenefa Roja | Trim | 41.00 | 29.50 | box | 24 |   | 12 |   | 8 | no |
| MUR-SOL-20 | Mural Sun Face, 20 tiles, 16x20 in | Murals | 125.00 |   | each | 20 |   | 24 |   | 34 | no |
| MUR-GDL-20 | Mural Guadalupe, 20 tiles, 16x20 in | Murals | 138.00 |   | each | 20 |   | 24 |   | 17 | no |
| MUR-ARB-30 | Mural Tree of Life, 30 tiles, 20x24 in | Murals | 189.00 |   | each | 30 |   | 36 |   | 12 | no |
| MUR-COC-30 | Mural Kitchen Still Life, 30 tiles, 20x24 in | Murals | 189.00 | 149.00 | each | 30 |   | 36 |   | 5 | no |
| SNK-OV-AZ | Talavera Sink, oval drop-in, Puebla Azul | Sinks | 168.00 |   | each |   |   | 26 |   | 14 | no |
| SNK-OV-GR | Talavera Sink, oval drop-in, Girasol | Sinks | 168.00 |   | each |   |   | 26 |   | 9 | no |
| SNK-RD-BL | Talavera Sink, round vessel, Blanco | Sinks | 192.00 |   | each |   |   | 22 |   | 11 | no |
| SNK-KT-33 | Talavera Kitchen Sink, 33 in apron | Sinks | 645.00 |   | each |   |   | 118 | freight | 4 | no |
| CAN-SL-24 | Cantera Slab 24x24x1.25 in, crated | Cantera | 92.00 |   | each |   | 4 | 62 | freight | 40 | no |
| CAN-COL-8 | Cantera Column, 8 in x 7 ft, crated | Cantera | 540.00 |   | each |   |   | 285 | freight | 6 | no |
| CAN-FTN-36 | Cantera Wall Fountain, 36 in, crated | Cantera | 1180.00 |   | each |   |   | 410 | freight | 2 | no |
| CAN-SIL-48 | Cantera Window Sill, 48 in, crated | Cantera | 128.00 |   | each |   |   | 74 | freight | 16 | no |
| SET-THN-50 | Thinset Mortar, white, 50 lb | Setting materials | 24.50 |   | bag |   |   | 50 |   | 170 | no |
| SET-GRT-WH | Sanded Grout, white, 25 lb | Setting materials | 21.75 |   | bag |   |   | 25 |   | 64 | no |
| SET-GRT-BN | Sanded Grout, sandstone, 25 lb | Setting materials | 21.75 |   | bag |   |   | 25 |   | 58 | no |
| SET-SLR-GL | Saltillo Sealer, gloss, 1 gal | Setting materials | 48.00 |   | each |   |   | 9.5 |   | 46 | no |
| SET-SLR-MT | Saltillo Sealer, matte, 1 gal | Setting materials | 48.00 |   | each |   |   | 9.5 |   | 39 | no |
| SET-TRW-04 | Notched Trowel, 1/4 in | Setting materials | 14.25 |   | each |   |   | 1.5 |   | 25 | no |
| SET-SPG-01 | Grout Sponge, 3-pack | Setting materials | 8.95 |   | each |   |   | 0.5 |   | 60 | no |

## staging-screens.pdf

[Open the file](inputs/staging-screens.pdf) · PDF, 141 KB

```
--- page 1 of 4 ---
1. Product page. Tile pages have the calculator and the sample button. Captured March 13, 2026.
S TAG I N G
Nolana Tile Imports
Tile
Trim
Murals
Sinks
Cantera
Setting materials
My account
Cart (0)
EN | ES
Talavera 4x4 Puebla Azul
SKU TAL-44-01
$94.50 per box
Box of 90 pieces. Covers 10 sq ft. Shipping weight 37.5 lb.
62 in stock
How many boxes do I need?
Square feet 85
   
Add 10% for cuts and breakage   
Calculate
You need 10 boxes.
Boxes 3
   
Add to cart
Add one sample, $4.00
   TAL-44-01-S, one piece

--- page 2 of 4 ---
2. Cart. Captured March 13, 2026.
S TAG I N G
Nolana Tile Imports
Tile
Trim
Murals
Sinks
Cantera
Setting materials
My account
Cart (2)
EN | ES
Your cart
Item
Unit price Quantity
Line total
Talavera 4x4 Puebla Azul
TAL-44-01, box of 90
$94.50
3
$283.50
Remove
Sample: Talavera 4x4 Colibrí
TAL-44-08-S, one piece
$4.00
1
$4.00
Remove
Promo code TEST10
   
Apply
   
Update cart
Order weight: 113 lb
Merchandise
$287.50
Discount (TEST10)
Remove
-$28.35
Shipping
Shown at
checkout
Tax
Shown at
checkout
Go to checkout

--- page 3 of 4 ---
3. Checkout. Captured March 13, 2026.
S TAG I N G
Nolana Tile Imports
Tile
Trim
Murals
Sinks
Cantera
Setting materials
My account
Cart (2)
EN | ES
Checkout
$60.50
Free
First name *
Test
Last name *
Retail
Email *
test-retail@nolanatileimports.com
Phone
 
Street *
100 Test St
City *
McAllen
State *
Texas
ZIP *
78501
Shipping
Parcel
Will call, McAllen warehouse
On freight orders, the line reads Freight and a Delivery location list appears here: Home /
Business, no dock / Business with dock.
Your order
TAL-44-01 × 3
$283.50
TAL-44-08-S × 1
$4.00
Merchandise
$287.50
Discount (TEST10)
-$28.35
Shipping
$60.50
Tax
$26.37
Total
$346.02
Payment
Card
Card number     MM / YY    CVC
"Bank transfer" appears here as a second choice when it is
offered.
Place order

--- page 4 of 4 ---
4. Order confirmation. Captured March 13, 2026.
S TAG I N G
Nolana Tile Imports
Tile
Trim
Murals
Sinks
Cantera
Setting materials
My account
Cart (0)
EN | ES
Thank you. Your order is in.
Order number 90001
Merchandise
$287.50
Discount (TEST10)
-$28.35
Shipping (Parcel)
$60.50
Tax
$26.37
Total
$346.02
Paid by
Card ending 4242
We sent a confirmation to test-retail@nolanatileimports.com.
```

## staging-setup.md

[Open the file](inputs/staging-setup.md) · text, 3 KB

# Staging setup for testing

Jonathan Watson, March 13, 2026. For Gabriel.

## Where things are

| What | Address |
|---|---|
| Staging store | https://staging.nolanatileimports.com |
| Spanish | https://staging.nolanatileimports.com/es/ (or EN / ES at the top right) |
| Store admin (orders, stock) | https://staging.nolanatileimports.com/wp-admin |
| Test inbox | https://mail.staging.nolanatileimports.com |
| Live store | https://www.nolanatileimports.com |

Staging shows an orange STAGING bar across the top. Live does not.

Every email staging sends lands in the test inbox, whoever it is addressed to. Nothing reaches a real customer, orders@ or warehouse@.

## Data

- The staging catalog is a fixed copy: `staging-products.csv`. Prices, weights and stock in that file are what the staging store has. Live price changes do not touch it. Rates are the ones in `shipping-rates-2026.xlsx`.
- Samples are not separate rows in the file. The sample for TAL-44-01 is TAL-44-01-S, and so on for every SKU in the Tile category.
- Staging resets every night at 2:00 a.m. Orders are wiped, carts are emptied, and stock and codes go back to the starting point. Order numbers start again at 90001.
- During the day orders use up stock the same as on live.

## Accounts

Passwords are in the office password manager, folder "Staging". Grace and Judy both have it.

| Login | Type |
|---|---|
| test-retail@nolanatileimports.com | Retail |
| test-trade@nolanatileimports.com | Trade, no resale certificate on file |
| test-resale@nolanatileimports.com | Trade, marked Resale |
| staging-manager | Store admin: see orders and stock, cancel orders |

Retail customers can also check out as a guest.

## Promo codes on staging

| Code | Discount | Minimum | Expires |
|---|---|---|---|
| TEST10 | 10% | \$250.00 | never |
| TEST5 | 5% | none | never |
| TESTOLD | 10% | none | 12/31/2024 |

Use these, not the live codes. Live codes come and go (SPRING10 ends April 30).

## Addresses

| Tag | Street | City, state, ZIP |
|---|---|---|
| A | 100 Test St | McAllen, TX 78501 |
| B | 200 Test St | Tulsa, OK 74103 |
| C | 300 Test St | Denver, CO 80202 |
| D | 400 Test St | Portland, OR 97204 |
| E | 500 Test St | Honolulu, HI 96813 |
| F | 600 Test St | Anchorage, AK 99501 |
| G | 700 Calle Prueba | San Juan, PR 00901 |
| H | PSC 800 Box 1 | APO, AP 96350 |

Phone for any of them: (956) 555-0100.

## Cards

Staging is in Stripe test mode. Any future expiry date, any 3-digit CVC. No money moves.

| Card number | What it does |
|---|---|
| 4242 4242 4242 4242 | Approved |
| 4000 0000 0000 0002 | Declined |
| 4000 0027 6000 3184 | Opens the bank check window. Choose Complete or Fail. |

Test cards do not work on live, and real cards do not work on staging.

## Devices in the office

| Device | Browsers | Notes |
|---|---|---|
| Grace's PC, Windows 11 | Chrome, Edge, Firefox | |
| Office iPhone 13 | Safari, Chrome | At the front desk |
| Judy's Samsung phone | Chrome, Samsung Internet | Ask Judy |
| Showroom iMac | Safari, Chrome | Free until the showroom opens at 10:00 |

## website-check-2024.docx

[Open the file](inputs/website-check-2024.docx) · Word document, 36 KB

Grace, August 2024. Takes about 10 minutes.

☐ Open the home page. Make sure it looks right.

☐ Click around the tile pages and a couple of others.

☐ Put something in the cart.

☐ Change the quantity and see that the total changes.

☐ Try the current promo code.

☐ Go to checkout and see that shipping shows up.

☐ Look at it in Spanish.

☐ Look at it on your phone.

☐ If anything looks off, text Jonathan.

Done by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

## website-issue-log.csv

[Open the file](inputs/website-issue-log.csv) · CSV table, 4 KB

| ID | Reported | Reported by | Where | What happened | Cause | Fixed on live |
|---|---|---|---|---|---|---|
| WEB-041 | 2025-03-11 | Lisa Lawrence | Gallery | Photos on the Saltillo gallery page load sideways on phones. | Photo rotation data ignored | 2025-03-14 |
| WEB-042 | 2025-03-27 | Grace Pruitt | Cart | Customer typed 2.5 boxes and the cart took it. Order came through for 2.5 boxes of TAL-44-05. | Quantity field accepted decimals | 2025-04-01 |
| WEB-043 | 2025-04-08 | Lisa Lawrence | Footer | Saturday showroom hours wrong in the footer. | Old text | 2025-04-08 |
| WEB-044 | 2025-04-22 | Grace Pruitt | Checkout | Customer's card was declined and the cart came back empty. She had to start over and called us. | Cart cleared before payment result | 2025-04-25 |
| WEB-045 | 2025-05-06 | Priya Kelly | Newsletter | Newsletter sign-up sends the welcome email twice. | Two sign-up forms active | 2025-05-09 |
| WEB-046 | 2025-05-19 | Judy Ray | Product page | Coverage calculator: 100 sq ft with the 10% box ticked said 12 boxes of 4x4. Should be 11. | Rounding error in the script (110.00000000000001) | 2025-05-23 |
| WEB-047 | 2025-06-10 | Judy Ray | Cart | Order came in with 8 samples. Limit is 6. | Limit checked on product page only, not when quantity changed in cart | 2025-06-13 |
| WEB-048 | 2025-06-24 | Grace Pruitt | Cart | Trade customer used a promo code and got it on top of the 15%. | Promo plugin did not look at account type | 2025-06-27 |
| WEB-049 | 2025-07-15 | Priya Kelly | Blog | Blog post on sealing Saltillo shows the draft banner to everyone. | Wrong template | 2025-07-15 |
| WEB-050 | 2025-07-29 | Grace Pruitt | Email | Customer ordered on the Spanish site and the confirmation email came in English. | Email template not tied to order language | 2025-08-05 |
| WEB-051 | 2025-08-12 | Priya Kelly | Checkout | Texas orders: no sales tax on the shipping charge. Tax was figured on merchandise only. | Shipping tax class set to none after plugin update | 2025-08-13 |
| WEB-052 | 2025-08-26 | Lisa Lawrence | Downloads | Tile care guide PDF link gives page not found. | File renamed | 2025-08-26 |
| WEB-053 | 2025-09-09 | Judy Ray | Checkout | Honolulu order went through at the Zone 4 parcel rate. We refunded it. | States with no zone fell through to Zone 4 | 2025-09-12 |
| WEB-054 | 2025-09-30 | Grace Pruitt | Cart | Promo code took 10% off clearance liner TRM-LN-26. | Sale items not excluded on the code | 2025-10-02 |
| WEB-055 | 2025-10-14 | Sara Singh | Cart | Switching to Español with items in the cart empties the cart. | Separate cart session per language | 2025-10-21 |
| WEB-056 | 2025-10-28 | Grace Pruitt | Contact form | Forty junk messages overnight through the contact form. | No spam filter on the form | 2025-10-29 |
| WEB-057 | 2025-11-11 | Grace Pruitt | Checkout | Customer with a resale certificate on file was charged tax when he picked will call. No tax when shipped. | Will call forced the store tax rate | 2025-11-14 |
| WEB-058 | 2025-12-02 | Grace Pruitt | Checkout | Customer clicked Place order twice. Two orders, two charges. | Button stayed active while the card was processing | 2025-12-04 |
| WEB-059 | 2025-12-16 | Priya Kelly | Home page | Holiday closing banner covers the menu on tablets. | Banner height | 2025-12-17 |
| WEB-060 | 2026-01-13 | Judy Ray | Checkout | Freight order: customer changed Business with dock to Home and the \$95 was not added. | Shipping not recalculated when the delivery location changes | 2026-01-16 |
| WEB-061 | 2026-01-20 | Sara Singh | Search | Searching "cobalto" finds nothing. | Search index out of date | 2026-01-21 |
| WEB-062 | 2026-02-18 | Judy Ray | Checkout | Orders over 150 lb charged the top parcel rate instead of freight. Five orders, Feb 12 to 18. | Feb 12 release dropped the 150 lb limit | 2026-02-18 |
| WEB-063 | 2026-02-24 | Judy Ray | Email | Warehouse did not get the copy of a freight order. Found it in the order list two days later. | warehouse@ address lost in the Feb 12 release | 2026-02-25 |
| WEB-064 | 2026-03-05 | Lisa Lawrence | Gallery | Gallery slow to open on phones. | Full-size photos | 2026-03-09 |
| WEB-065 | 2026-03-12 | Sara Singh | Checkout | iPhone: the language bar sits on top of the Place order button in Safari. Customer could not tap it. | Bar pinned to the bottom of the screen | 2026-03-13 |
