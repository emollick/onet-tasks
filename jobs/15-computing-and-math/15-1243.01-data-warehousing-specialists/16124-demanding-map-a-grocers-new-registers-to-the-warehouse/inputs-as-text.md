# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Basketline\_Export\_Guide\_5.2.pdf

[Open the file](inputs/Basketline_Export_Guide_5.2.pdf) · PDF, 14 KB

```
--- page 1 of 5 ---
BL-EXP-520  Data Export Guide 5.2
Page 1
Basketline Store Platform
Data Export Guide, release 5.2
Document BL-EXP-520, revised January 2026. For customers and their data partners. Covers the nightly ticket
export and the item file export.
Prepared for site group: Garza's Market (GZLIN, GZNAT)

--- page 2 of 5 ---
BL-EXP-520  Data Export Guide 5.2
Page 2
1. About the export
The export is a set of comma-separated files, UTF-8, one header row. A value that is not present is an empty string.
Files for a site group are combined; site_id says which store a row belongs to. An export is requested for a range
of business dates (biz_dt) and may be limited to chosen registers.
File
One row per
Key
tkt.csv
ticket
site_id, tkt_id
tkt_line.csv
line on a ticket
site_id, tkt_id, ln_no
tkt_adj.csv
adjustment applied by the pricing engine
site_id, tkt_id, adj_no
tkt_tender.csv
tender taken
site_id, tkt_id, tnd_no
item.csv
item in the item file, as it stands on the day of the export
item_id
Code lists (site, class, adjustment, tender, order source) are maintained by the customer and supplied separately.
1.1 Money and dates
Columns ending in _c are whole cents. Timestamps ending in _utc are ISO 8601 in UTC. See section 8 for tickets
brought over from an earlier system.
2. tkt.csv
Column
Type
Null
Description
site_id
char(5)
N
Site code.
tkt_id
integer
N
Ticket identifier given by the site controller. Never reused at a site. Each site has its
own sequence.
reg_no
integer
N
Register number within the site.
tkt_no
integer
N
Number printed on the receipt. Starts again at 1 when End of Day is run on the
register.
tkt_type
char(1)
N
S sale, R return, P post-void, T training, A payment received on a house account, N
no sale. See section 6.
tkt_status
char(1)
N
C closed, V voided before tender, H held (not finished when the export ran).
opened_utc
timestamp
N
First line rung.
closed_utc
timestamp
Y
Final tender accepted. Empty for held tickets.
biz_dt
date
N
Business date of the register session. A session runs from one End of Day to the
next, so a register that is not closed at night carries its date into the following day.
cashier_no
integer
Y
Sign-on number.
loyalty_ref
varchar(20)
Y
Shopper identifier entered or scanned at the register.
order_src
char(3)
N
Where the order was placed. Customer code list.
origin_cd
char(1)
N
N rung on Basketline, C converted from an earlier system (section 8).
orig_tkt_id
integer
Y
On a post-void, the ticket it cancels.
sub_tot_c
integer
N
Sum of ext_c over the lines.
adj_tot_c
integer
N
Sum of adjustments.
tax_tot_c
integer
N
Tax added to the ticket. Tax already inside a shelf price is not counted here.
tot_c
integer
N
Amount due: sub_tot_c less adj_tot_c plus tax_tot_c.
ln_ct
integer
N
Number of line rows.

--- page 3 of 5 ---
BL-EXP-520  Data Export Guide 5.2
Page 3
Column
Type
Null
Description
note_txt
varchar(80)
Y
Free text typed by staff on web and phone orders.
3. tkt_line.csv
Column
Type
Null
Description
site_id, tkt_id
N
Parent ticket.
ln_no
integer
N
Line number within the ticket.
ln_typ
char(1)
N
I item, V line void, R item returned inside a sale.
item_id
integer
N
Item file key.
scan_cd
varchar(14)
Y
Bar code or PLU as read by the scanner or keyed. Held internally as a number, so
leading zeros are not kept. Empty when the cashier picked the item from the
screen.
ln_desc
varchar(40)
N
Receipt description.
class_cd
char(3)
N
Merchandise class from the item file at the time of sale.
qty
integer
N
Count. 1 for anything weighed or sold by the pound.
net_wt
integer
Y
Net weight from the register scale in hundredths of a pound, tare removed. Present
when the register did the weighing.
unit_pr_c
integer
N
Price in effect, per each or per pound according to the item's sell_uom.
reg_pr_c
integer
N
Everyday price on the same basis. Above unit_pr_c while a shelf special is running.
ext_c
integer
N
Extended price before any row in tkt_adj. For labels printed by the store's counter
scales this is the price read from the label.
tax_c
integer
N
Sales tax on the line.
tax_incl_fl
char(1)
N
Y when the shelf price already includes the tax; tax_c is then part of ext_c.
disc_elig_fl
char(1)
N
Y when the line takes part in ticket discounts.
void_ln_no
integer
Y
On a line void, the line it cancels.
mm_grp
integer
Y
Mix and match set the line belongs to on this ticket.
ent_mth
char(1)
N
S scanned, K keyed or picked, W weighed at the register.
A line void is an extra row with negative qty and ext_c. The cancelled row stays. An item returned inside a sale is a
single row with negative qty and ext_c.
4. tkt_adj.csv
Column
Type
Null
Description
site_id, tkt_id
N
Parent ticket.
adj_no
integer
N
Sequence within the ticket.
adj_scope
char(1)
N
L one line, G a mix and match set, T the whole ticket.
ln_no
integer
Y
The line, for scope L.
mm_grp
integer
Y
The set, for scope G.
adj_cd
char(3)
N
Adjustment code. Customer code list.
amt_c
integer
N
Amount off. Positive number.

--- page 4 of 5 ---
BL-EXP-520  Data Export Guide 5.2
Page 4
5. tkt_tender.csv
Column
Type
Null
Description
site_id, tkt_id
N
Parent ticket.
tnd_no
integer
N
Sequence within the ticket.
tnd_cd
char(2)
N
Tender code. Customer code list.
amt_c
integer
N
Amount presented.
chg_c
integer
N
Change given back from this tender.
acct_ref
varchar(20)
Y
Last four of the card, gift card number, house account or partner order number.
6. Ticket types in detail
Return (R). A return has the same layout as a sale. Quantities, weights, prices, tax and tender are written as positive
numbers; tkt_type gives the direction.
Post-void (P). When a closed ticket is cancelled, a new ticket of type P is written. It repeats the lines, adjustments
and tenders of the ticket it cancels, with the same signs, and names it in orig_tkt_id. The cancelled ticket is not
changed and stays at type S, status C.
Training (T). Rung with the register in training mode. Training tickets go through the pricing engine and close like any
other.
House account payment (A). Money received against an earlier charge. Tender row only, no lines.
No sale (N). Drawer opened. No lines, no tender.
7. The pricing engine
Adjustments are worked out in order when the cashier presses Total.
1. Line adjustments (scope L), on the line's ext_c.
2. Mix and match (scope G), a fixed amount for the set. The engine does not divide it among the lines.
3. Ticket discounts (scope T). The base is ext_c of the lines with disc_elig_fl = Y, less what steps 1 and 2 took off
those lines. Codes MCP and DGM are left out of this step and do not lower the base. The engine does not divide the
result among the lines.
Lines of type V and R, and lines that have been voided, take no part in steps 1 to 3.
Sales tax is worked out last. Codes MCP and DGM do not lower the taxable amount.
8. Converted history
On request, Basketline loads recent tickets from the customer's earlier system so that receipts can be looked up after
the change-over. They are exported with origin_cd = C and are numbered from 1 at each site.
The content is what the earlier system supplied. In particular:
• Amounts and signs. ext_c is the line amount after all discounts and coupons and before tax. Returns have tkt_type
R and keep the negative quantities and amounts of the earlier system. unit_pr_c and reg_pr_c are zero.
• Adjustments. None are written.
• Tax. Ticket total only.
• Tender. One row, code CV.
• Codes. scan_cd is the earlier system's item number, unchanged. item_id and class_cd are matched to the current
item file.
• Times. opened_utc and closed_utc carry the earlier system's clock reading with no time zone adjustment.

--- page 5 of 5 ---
BL-EXP-520  Data Export Guide 5.2
Page 5
• Scope. Completed sales and returns only.
9. item.csv
Column
Type
Null
Description
item_id
integer
N
Key.
upc
varchar(14)
Y
Main bar code or PLU for the item, as typed at set-up. Leading zeros kept.
item_desc
varchar(40)
N
Receipt description.
brand
varchar(40)
Y
size_txt
varchar(20)
Y
Free text.
class_cd
char(3)
N
Merchandise class. Follows where the item is stocked in the store.
sell_uom
char(2)
N
EA sold by the each, LB sold by the pound.
taxable_fl
char(1)
N
cur_pr_c
integer
N
Price today.
reg_pr_c
integer
N
Everyday price today.
last_case_cost_c
integer
Y
Invoice cost of the case most recently received.
case_pack
integer
Y
Selling units (each or pounds) in that case.
last_recv_dt
date
Y
Date of that receipt.
item_status
char(1)
N
A active, D discontinued.
The item file holds current values. Earlier prices and costs are kept in the Basketline back office and are available
through the Cost History add-on export.
10. Revision history
5.2 (Jan 2026) void_ln_no added. 5.1 (Aug 2025) tax_incl_fl added. 5.0 (Mar 2025) adjustments moved out of tkt_line
into tkt_adj.
```

## LIGX\_Member\_Data\_Rules.docx

[Open the file](inputs/LIGX_Member_Data_Rules.docx) · Word document, 40 KB

Lakeshore Independent Grocers Exchange (LIGX), Milwaukee, Wisconsin  
Adopted by the members 9 September 2019. Last amended 12 June 2025. Kept by Harold Santiago.

#### 1. What this covers

Members send LIGX their register data. LIGX keeps it in one warehouse, gives each member reports on its own stores, gives the group comparisons by category, and sells item movement to brokers. These rules say what the figures mean, so that a number for one member means the same as that number for any other, whatever register system it came from.

#### 2. What the figures mean

**Net sales.** What the member would carry to its sales account under US GAAP for merchandise it sells on its own account, before sales tax.

**Gross sales.** The same merchandise at the price in effect when it was rung, before anything is taken off at the register, and before sales tax.

**Retail discount.** Gross sales less net sales.

**Manufacturer coupons.** Face value of manufacturer coupons accepted on the item. Shown beside net sales.

**Units.** The count of packages sold. Anything weighed or sold by the pound counts as 1 for each weighing or label. Returns subtract.

**Pounds.** Net weight, for every product sold by the pound. Returns subtract.

**Baskets.** The number of sale tickets that end with at least one unit of the category on them. Return tickets are not baskets. The store total is counted the same way over all merchandise.

**Sale date.** The calendar date at the store when the ticket was closed. A ticket closed at ten past midnight belongs to the new day.

**Week.** The LIGX week, Sunday to Saturday, numbered on the 4-5-4 retail calendar in dim_date.

Only finished sales and returns count. A ticket that was cancelled, or was never a real sale, is not in any figure. A figure the member's system cannot supply is left empty. LIGX does not estimate it or put something similar in its place.

#### 3. Categories

LIGX categories describe what a product is. They do not follow the aisle it sits in. Every product gets one category. Once a product is in the warehouse its category belongs to the category steward, Benjamin Mills, and a member feed does not change it.

| Code | Category                     | What goes in                                                                                                              | What does not                           |
|------|------------------------------|---------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| 1010 | Fresh Fruit                  | Whole fruit, conventional or organic. Avocados and limes are fruit here.                                                  | Cut fruit (1030)                        |
| 1020 | Fresh Vegetables & Herbs     | Whole vegetables, roots, plantains, fresh chiles, cactus paddles, herbs.                                                  | Dried chiles (5035)                     |
| 1030 | Cut & Packaged Produce       | Washed, bagged or clamshell salads; cut fruit; fresh salsa and guacamole made in the store or sold from the produce case. | Jarred salsa (5040)                     |
| 2010 | Beef                         | Unseasoned beef, any cut or grind.                                                                                        | Seasoned or marinated (2050)            |
| 2020 | Pork                         | Unseasoned pork, any cut.                                                                                                 | Bacon, sausage (2040); marinated (2050) |
| 2030 | Poultry                      | Unseasoned chicken and turkey, including ground.                                                                          | Marinated (2050)                        |
| 2040 | Sausage, Bacon & Lunch Meat  | Anything cured, smoked, sliced or stuffed: chorizo, longaniza, brats, wieners, bacon, ham.                                |                                         |
| 2050 | Marinated & Value-Added Meat | Raw meat or poultry seasoned, marinated or kitted by the store or the packer, whatever the animal.                        | Cooked (2510)                           |
| 2060 | Seafood                      | Fresh and frozen fish and shellfish, plain or breaded.                                                                    | Canned or dried (5110)                  |
| 2510 | Deli Prepared                | Food and drinks made or cooked in the store and sold ready to eat, hot or cold.                                           | Bakery (4030)                           |
| 3010 | Milk                         | Fluid dairy milk, plain or flavored, refrigerated.                                                                        | Canned milk (5070); plant milks (3020)  |
| 3020 | Plant-Based Dairy            | Plant milks, yogurts and cheeses, wherever they are shelved, refrigerated or not.                                         | Canned coconut milk for cooking (5070)  |
| 3030 | Cheese                       | All cheese, packaged, cut or from the service counter.                                                                    |                                         |
| 3040 | Yogurt, Crema & Cultured     | Dairy yogurt, drinkable yogurt, crema, sour cream.                                                                        | Plant-based (3020)                      |
| 3050 | Eggs & Butter                | Shell eggs, butter.                                                                                                       |                                         |
| 3060 | Refrigerated Juice & Drinks  | Chilled juice, lemonade, kombucha under 0.5% ABV.                                                                         |                                         |
| 4010 | Tortillas & Tostadas         | Corn and flour tortillas, tostadas, taco shells.                                                                          | Tortilla chips (5090)                   |
| 4020 | Packaged Bread & Buns        | Commercial bread, buns and rolls.                                                                                         |                                         |
| 4030 | In-Store Bakery              | Anything baked or finished in the member's own bakery, in any form.                                                       |                                         |
| 5010 | Cereal & Breakfast           | Cereal, oats, granola, breakfast and granola bars, pancake mix, toaster pastry.                                           |                                         |
| 5020 | Rice, Beans & Grains         | Rice, quinoa, lentils, beans of every kind, dry, canned or refried.                                                       |                                         |
| 5030 | Canned Vegetables & Tomatoes | Vegetables, hominy, chiles and tomatoes in a can or jar, including pickled or in adobo, tomato sauce and paste.           | Beans (5020)                            |
| 5035 | Dried Chiles & Spices        | Whole dried chiles, herbs, spices, seasoning blocks such as achiote.                                                      | Bouillon (5050)                         |
| 5040 | Salsa, Sauces & Condiments   | Jarred salsa, hot sauce, chamoy, mole, ketchup, mustard, mayonnaise, dressings, aminos.                                   | Pasta sauce (5060)                      |
| 5050 | Soup, Broth & Bouillon       | Ready soups, menudo, soup mixes, broth, bouillon powder and cubes.                                                        |                                         |
| 5060 | Pasta & Pasta Sauce          | Dry pasta, boxed macaroni and cheese, pasta sauce.                                                                        | Soup mixes with noodles (5050)          |
| 5070 | Baking & Cooking Ingredients | Flour, masa harina, sugar, piloncillo, oil, lard, canned milks, canned coconut milk, gelatin mixes, corn husks.           |                                         |
| 5080 | Cookies & Crackers           | Cookies, crackers, rice cakes.                                                                                            |                                         |
| 5090 | Salty Snacks & Nuts          | Chips, popcorn, pork rinds and wheat chicharrones, nuts, trail mix.                                                       |                                         |
| 5100 | Candy, Gum & Chocolate       | Candy, tamarind and chile candy, gum, mints, chocolate for eating, seasonal candy.                                        | Drinking chocolate (6040)               |
| 5110 | Canned & Dried Fish and Meat | Tuna, sardines, dried shrimp, canned meat.                                                                                |                                         |
| 5120 | Nut Butter, Honey & Jelly    | Peanut and other nut butters, honey, jelly.                                                                               |                                         |
| 6010 | Soft Drinks                  | Carbonated soft drinks in any size, malta, beer under 0.5% ABV.                                                           |                                         |
| 6020 | Water                        | Still, mineral and sparkling water with no sweetener.                                                                     |                                         |
| 6030 | Shelf Juice, Nectar & Mixes  | Shelf-stable juice, nectar, coconut water, powdered and concentrated drink mixes.                                         |                                         |
| 6040 | Coffee, Tea & Cocoa          | Coffee, tea, hibiscus flower, drinking chocolate, bottled coffee drinks.                                                  | Drinks made in the store (2510)         |
| 6050 | Sports & Energy Drinks       | Sports drinks, energy drinks, energy shots.                                                                               |                                         |
| 6060 | Beer, Cider & Hard Seltzer   | 0.5% ABV and up, packaged or filled in the store.                                                                         |                                         |
| 6070 | Wine & Spirits               | Wine, liquor.                                                                                                             |                                         |
| 7010 | Frozen Meals & Snacks        | Pizza, burritos, taquitos, pierogi, frozen entrees.                                                                       | Frozen fish (2060)                      |
| 7020 | Frozen Vegetables & Fruit    | Plain frozen vegetables and fruit.                                                                                        |                                         |
| 7030 | Ice Cream & Novelties        | Ice cream, paletas.                                                                                                       |                                         |
| 8010 | Paper, Foil & Wraps          | Towels, tissue, foil, bags.                                                                                               |                                         |
| 8020 | Laundry & Cleaning           | Detergent, laundry bar soap, bleach, cleaners, dish liquid.                                                               |                                         |
| 8030 | Health & Beauty              | Body soap, shampoo, oral care, lip care.                                                                                  | Supplements (8070)                      |
| 8040 | Baby                         | Anything sold for infants, food or not.                                                                                   |                                         |
| 8050 | Pet                          | Pet food and supplies.                                                                                                    |                                         |
| 8060 | General Merchandise          | Candles, cookware, batteries, lighters, seasonal goods that are not food.                                                 |                                         |
| 8070 | Vitamins & Supplements       | Vitamins, gummies, protein powder, probiotics.                                                                            |                                         |
| 9999 | Unassigned                   | Merchandise that cannot be identified from what the member sends. Goes to the steward's queue.                            |                                         |

#### 4. Shoppers and staff

LIGX does not hold anything from which a shopper could be identified, by our own people or by anyone who obtained our files. Household counts work from a coded value that is the same each time a shopper comes back to the same member, and means nothing outside LIGX. Card numbers, account numbers and the names or sign-on numbers of a member's staff are not kept.

#### 5. Products

A product is one row in the warehouse however many members sell it, when it carries a number that means the same product everywhere. A number a member gives to its own goods means something only at that member, and the row belongs to that member. Brokers see only products of the first kind.

#### 6. Changes to history

Loaded history is not restated without the member's agreement and a note to everyone who receives the affected report. When the meaning of a figure changes for a member, the report says from what date.

## TillPoint\_to\_LIGX\_mapping\_v3.xlsx

[Open the file](inputs/TillPoint_to_LIGX_mapping_v3.xlsx) · Excel workbook, 20 KB

**Sheet: Read me**

| TillPoint 6 to LIGX warehouse: source-to-target mapping |   |   |   |
|---|---|---|---|
| Member | M07 Garza's Market (0701 Lincoln, 0702 National) |   |   |
| Source | TillPoint 6.4 nightly files TP\_&lt;store&gt;\_R&lt;register&gt;\_&lt;date&gt;.csv: TP\_SALE, TP\_LINE, TP\_TEND, plus TP\_ITEM weekly |   |   |
| Owner | Amber Robinson |   |   |
| Used by | Terrence King (loader), Thuy Henderson (database) |   |   |
| Version | Date | By | Change |
| 1.0 | 2019-08-19 | A. Robinson | First release |
| 2.0 | 2021-04-28 | A. Robinson | National added. Returns confirmed negative in file |
| 2.1 | 2023-06-14 | A. Robinson | mfr\_coupon\_amt added to warehouse. TillPoint cannot supply it, see fact\_sales\_line note |
| 3.0 | 2025-11-20 | A. Robinson | load\_batch\_id on every fact. Product scope column added |
| How the tabs work |   |   |   |
| One tab per target table, one row per target column, in table order. Rule is written so Terrence can code it without asking. |   |   |   |
| Source use lists every column in the source and where it goes, or why it is not used. |   |   |   |
| Code tabs hold the crosswalks. |   |   |   |

**Sheet: dim\_product**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| product\_key | integer | N | (none) | Look up gtin14 + id\_scope. Found: use that key. Not found: insert a row, next key. | Line with no item number: -1 |   |
| gtin14 | char(14) | N | TP\_LINE.UPC | UPC is 11 characters, zero filled, no check digit (12 characters on imports with a 13-digit code). 00000 to 99999: PLU, left pad to 14. Starts with 2: keep first 6, set the other 5 to zero, add check digit, left pad to 14. Else left pad to 13 and add check digit. | -1 row | TillPoint expands short codes itself. Checked against packages 2019-08 |
| id\_scope | char(3) | N | TP\_LINE.ITEM\_SRC | I (store item): 'M07'. P (package) or U (PLU): 'G'. |   | Flag set by TillPoint when the item is created |
| product\_desc | varchar(60) | N | TP\_ITEM.DESC | Trim, upper case. First load only. | TP\_LINE.DESC |   |
| brand | varchar(40) | Y | TP\_ITEM.MFR\_NM | Trim. First load only. | NULL |   |
| size\_qty | numeric(8,2) | Y | TP\_ITEM.SIZE | Number part. | NULL |   |
| size\_uom | varchar(6) | Y | TP\_ITEM.SIZE | Letter part, upper case. | NULL |   |
| sold\_by | char(2) | Y | TP\_ITEM.SCALE\_FL | Y: LB. N: EA. | EA |   |
| category\_cd | char(4) | N | TP\_ITEM.DEPT | Product already in the warehouse: leave it alone. New product: crosswalk tab xw\_category. | 9999 | Steward reviews new products on Fridays |
| created\_dt | date | N | (none) | Load date on insert. |   |   |

**Sheet: fact\_ticket**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | TP\_SALE.STORE, SDATE, REG, TRANS | STORE-YYYYMMDD-REG(2)-TRANS(4), for example 0702-20260215-03-0041 | Reject | TillPoint restarts TRANS at midnight, so this is unique |
| store\_key | integer | N | TP\_SALE.STORE, SDATE | dim\_store where store\_nbr = STORE and SDATE between eff\_from and eff\_to | Reject |   |
| sale\_date\_key | integer | N | TP\_SALE.SDATE | YYYYMMDD | Reject | Clock date on the register |
| sale\_ts\_local | timestamp | N | TP\_SALE.SDATE, STIME | Join. Register clock is local time. | Reject |   |
| register\_nbr | smallint | N | TP\_SALE.REG | As is | Reject |   |
| ticket\_type\_cd | char(4) | N | TP\_SALE.TTYPE | S: SALE. R: RTRN. | Reject | File holds finished sales and returns only. Voids and training stay on the register |
| channel\_cd | char(4) | N | TP\_SALE.CHAN | xw\_channel | UNKN |   |
| loyalty\_hash | char(64) | Y | TP\_SALE.LOY\_CARD | SHA-256 of 'M07' + LOY\_CARD, hex | NULL | Cards are random numbers from the printer. We never receive who holds one |
| line\_ct | smallint | N | TP\_LINE | Count of lines loaded to fact\_sales\_line | 0 |   |
| merch\_net\_amt | numeric(10,2) | N | TP\_LINE.NET\_AMT | Sum over lines loaded to fact\_sales\_line | 0 |   |
| nonmerch\_amt | numeric(10,2) | N | TP\_LINE.NET\_AMT | Sum over lines with DEPT 90 to 98 | 0 | Service desk |
| tax\_amt | numeric(10,2) | N | TP\_SALE.TAX | As is | 0 |   |
| tender\_total\_amt | numeric(10,2) | N | TP\_TEND.AMT | Sum. AMT is already net of change. | 0 |   |
| source\_system\_cd | char(2) | N | (constant) | TP |   |   |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: fact\_sales\_line**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | TP\_SALE | As fact\_ticket | Reject | Lines with DEPT 90 to 98 are not loaded here |
| line\_nbr | smallint | N | TP\_LINE.LINE | As is | Reject |   |
| store\_key | integer | N | TP\_SALE | As fact\_ticket | Reject |   |
| sale\_date\_key | integer | N | TP\_SALE.SDATE | As fact\_ticket | Reject |   |
| product\_key | integer | N | TP\_LINE.UPC, ITEM\_SRC | As dim\_product | -1 |   |
| unit\_qty | numeric(9,2) | N | TP\_LINE.QTY | As is. TillPoint writes 1 for a weighed item or a scale label. Returns are negative. | Reject |   |
| weight\_lb | numeric(9,2) | Y | TP\_LINE.WT | As is, pounds. Filled for register scale and for scale labels. | NULL |   |
| gross\_sales\_amt | numeric(10,2) | N | TP\_LINE.GROSS\_AMT | As is | Reject | TillPoint takes tax out of tax-in-price lines itself |
| retail\_disc\_amt | numeric(10,2) | N | TP\_LINE.GROSS\_AMT, NET\_AMT | GROSS\_AMT - NET\_AMT | 0 | TillPoint shares ticket and set discounts over the lines before export, by line value after earlier discounts, odd cents to the largest line |
| net\_sales\_amt | numeric(10,2) | N | TP\_LINE.NET\_AMT | As is | Reject | NET\_AMT is after every discount and every coupon. TillPoint keeps one figure and cannot split store discounts from manufacturer coupons. Accepted as a known limit, H. Santiago 2023-06-14 |
| mfr\_coupon\_amt | numeric(10,2) | Y | (none) | NULL | NULL | See net\_sales\_amt |
| tax\_amt | numeric(10,2) | Y | TP\_LINE.TAX | As is | NULL |   |
| cost\_amt | numeric(10,2) | Y | TP\_LINE.COST | As is. TillPoint stamps the cost on the line when it is sold. | NULL |   |
| promo\_fl | char(1) | N | TP\_LINE.NET\_AMT, QTY, WT, EVERYDAY\_PR | Y if NET\_AMT is below EVERYDAY\_PR times QTY (or WT), else N | N |   |
| source\_system\_cd | char(2) | N | (constant) | TP |   |   |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: fact\_tender**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| ticket\_nk | varchar(30) | N | TP\_SALE | As fact\_ticket | Reject |   |
| tender\_seq | smallint | N | TP\_TEND.SEQ | As is | Reject |   |
| store\_key | integer | N | TP\_SALE | As fact\_ticket | Reject |   |
| sale\_date\_key | integer | N | TP\_SALE.SDATE | As fact\_ticket | Reject |   |
| tender\_cd | char(4) | N | TP\_TEND.TYPE | xw\_tender | UNKN |   |
| tender\_amt | numeric(10,2) | N | TP\_TEND.AMT | As is, net of change, negative on returns | Reject |   |
| source\_system\_cd | char(2) | N | (constant) | TP |   |   |
| load\_batch\_id | integer | N | (loader) | Batch that read the file |   |   |

**Sheet: category\_week**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| fiscal\_year | smallint | N | dim\_date.fiscal\_year | By sale\_date\_key |   |   |
| fiscal\_week | smallint | N | dim\_date.fiscal\_week | By sale\_date\_key |   |   |
| store\_nbr | char(4) | N | dim\_store.store\_nbr | By store\_key |   |   |
| category\_cd | char(4) | N | dim\_product.category\_cd | By product\_key. One more row per store and week with 'ALL'. |   |   |
| net\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.net\_sales\_amt | Sum |   |   |
| gross\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.gross\_sales\_amt | Sum |   |   |
| retail\_disc\_amt | numeric(12,2) | N | fact\_sales\_line.retail\_disc\_amt | Sum |   |   |
| mfr\_coupon\_amt | numeric(12,2) | Y | fact\_sales\_line.mfr\_coupon\_amt | Sum | NULL | Always NULL from TillPoint |
| unit\_qty | numeric(12,2) | N | fact\_sales\_line.unit\_qty | Sum |   |   |
| weight\_lb | numeric(12,2) | Y | fact\_sales\_line.weight\_lb | Sum | NULL |   |
| basket\_ct | integer | N | fact\_sales\_line.ticket\_nk | Count distinct tickets, see Member Data Rules section 2. Work out the 'ALL' row from the lines. | 0 |   |
| gross\_margin\_amt | numeric(12,2) | Y | fact\_sales\_line.net\_sales\_amt, cost\_amt | Sum of net less sum of cost. NULL if any line in the group has no cost. | NULL |   |

**Sheet: item\_week**

| Target column | Type | Null | Source column(s) | Rule | If missing or bad | Note |
|---|---|---|---|---|---|---|
| fiscal\_year | smallint | N | dim\_date.fiscal\_year | By sale\_date\_key |   |   |
| fiscal\_week | smallint | N | dim\_date.fiscal\_week | By sale\_date\_key |   |   |
| member\_id | char(3) | N | dim\_store.member\_id | By store\_key |   |   |
| gtin14 | char(14) | N | dim\_product.gtin14 | id\_scope = 'G' only |   | Store items never go to brokers |
| product\_desc | varchar(60) | N | dim\_product.product\_desc | As is |   |   |
| brand | varchar(40) | Y | dim\_product.brand | As is | NULL |   |
| category\_cd | char(4) | N | dim\_product.category\_cd | As is |   |   |
| net\_sales\_amt | numeric(12,2) | N | fact\_sales\_line.net\_sales\_amt | Sum |   |   |
| mfr\_coupon\_amt | numeric(12,2) | Y | fact\_sales\_line.mfr\_coupon\_amt | Sum | NULL |   |
| unit\_qty | numeric(12,2) | N | fact\_sales\_line.unit\_qty | Sum |   |   |
| avg\_unit\_price | numeric(9,4) | Y | fact\_sales\_line | Sum of net divided by sum of units | NULL if units are 0 |   |
| store\_ct | smallint | N | fact\_sales\_line.store\_key | Count distinct store\_nbr with units above 0 |   |   |

**Sheet: xw\_category**

| TP\_DEPT | TillPoint department | category\_cd | category\_nm | Note |
|---|---|---|---|---|
| 11 | PRODUCE FRUIT | 1010 | Fresh Fruit |   |
| 12 | PRODUCE VEG | 1020 | Fresh Vegetables &amp; Herbs |   |
| 13 | CUT PRODUCE | 1030 | Cut &amp; Packaged Produce |   |
| 21 | BEEF | 2010 | Beef |   |
| 22 | PORK | 2020 | Pork |   |
| 23 | POULTRY | 2030 | Poultry |   |
| 24 | SAUSAGE | 2040 | Sausage, Bacon &amp; Lunch Meat |   |
| 25 | MARINADOS | 2050 | Marinated &amp; Value-Added Meat |   |
| 26 | SEAFOOD | 2060 | Seafood |   |
| 31 | KITCHEN | 2510 | Deli Prepared |   |
| 35 | BAKERY | 4030 | In-Store Bakery |   |
| 36 | BREAD | 4020 | Packaged Bread &amp; Buns |   |
| 37 | TORTILLA | 4010 | Tortillas &amp; Tostadas |   |
| 41 | MILK | 3010 | Milk |   |
| 42 | CHEESE | 3030 | Cheese |   |
| 43 | CULTURED | 3040 | Yogurt, Crema &amp; Cultured |   |
| 44 | EGG BUTTER | 3050 | Eggs &amp; Butter |   |
| 51 | DRY GROCERY | 9999 | Unassigned | Too broad to place. Steward assigns by product |
| 58 | CANDY | 5100 | Candy, Gum &amp; Chocolate |   |
| 59 | SNACK | 5090 | Salty Snacks &amp; Nuts | Cookies go to 5080, steward fixes |
| 61 | SODA | 6010 | Soft Drinks |   |
| 62 | WATER JUICE | 9999 | Unassigned | Steward assigns by product |
| 65 | BEER | 6060 | Beer, Cider &amp; Hard Seltzer |   |
| 66 | WINE LIQUOR | 6070 | Wine &amp; Spirits |   |
| 71 | FROZEN | 7010 | Frozen Meals &amp; Snacks |   |
| 72 | ICE CREAM | 7030 | Ice Cream &amp; Novelties |   |
| 81 | HOUSEHOLD | 8020 | Laundry &amp; Cleaning |   |
| 83 | HBA | 8030 | Health &amp; Beauty |   |
| 84 | BABY | 8040 | Baby |   |
| 85 | PET | 8050 | Pet |   |
| 86 | GEN MDSE | 8060 | General Merchandise |   |
| 90-98 | SERVICE DESK | (none) | Not merchandise | To fact\_ticket.nonmerch\_amt |
| 99 | OPEN KEY | 9999 | Unassigned | product\_key -1 |

**Sheet: xw\_tender**

| TP\_TEND.TYPE | TillPoint tender | tender\_cd |
|---|---|---|
| 01 | CASH | CASH |
| 02 | CHECK | CHCK |
| 03 | CREDIT | CRED |
| 04 | DEBIT | DEBT |
| 05 | EBT FS | SNAP |
| 06 | EBT CASH | TANF |
| 07 | WIC | WIC |
| 08 | GIFT CARD | GIFT |
| 09 | CHARGE | HOUS |
| 10 | 3RD PARTY | DLVP |

**Sheet: xw\_channel**

| TP\_SALE.CHAN | channel\_cd |
|---|---|
| R | INST |
| P | PICK |
| D | DLV3 |
| C | CATR |

**Sheet: Source use**

| Source column | Goes to | If not used, why |
|---|---|---|
| TP\_SALE.STORE | fact\_ticket.ticket\_nk, store\_key |   |
| TP\_SALE.REG | fact\_ticket.ticket\_nk, register\_nbr |   |
| TP\_SALE.TRANS | fact\_ticket.ticket\_nk |   |
| TP\_SALE.SDATE | sale\_date\_key, sale\_ts\_local |   |
| TP\_SALE.STIME | fact\_ticket.sale\_ts\_local |   |
| TP\_SALE.TTYPE | fact\_ticket.ticket\_type\_cd |   |
| TP\_SALE.CHAN | fact\_ticket.channel\_cd |   |
| TP\_SALE.LOY\_CARD | fact\_ticket.loyalty\_hash |   |
| TP\_SALE.CASHIER |   | Staff data, not kept |
| TP\_SALE.TAX | fact\_ticket.tax\_amt |   |
| TP\_LINE.LINE | fact\_sales\_line.line\_nbr |   |
| TP\_LINE.UPC | dim\_product.gtin14 |   |
| TP\_LINE.ITEM\_SRC | dim\_product.id\_scope |   |
| TP\_LINE.DESC | dim\_product.product\_desc, when TP\_ITEM has none |   |
| TP\_LINE.DEPT | Splits merchandise from service desk |   |
| TP\_LINE.QTY | fact\_sales\_line.unit\_qty |   |
| TP\_LINE.WT | fact\_sales\_line.weight\_lb |   |
| TP\_LINE.GROSS\_AMT | fact\_sales\_line.gross\_sales\_amt |   |
| TP\_LINE.NET\_AMT | fact\_sales\_line.net\_sales\_amt |   |
| TP\_LINE.TAX | fact\_sales\_line.tax\_amt |   |
| TP\_LINE.COST | fact\_sales\_line.cost\_amt |   |
| TP\_LINE.EVERYDAY\_PR | fact\_sales\_line.promo\_fl |   |
| TP\_TEND.SEQ | fact\_tender.tender\_seq |   |
| TP\_TEND.TYPE | fact\_tender.tender\_cd |   |
| TP\_TEND.AMT | fact\_tender.tender\_amt |   |
| TP\_TEND.AUTH |   | Card data, not kept |
| TP\_ITEM.DESC | dim\_product.product\_desc |   |
| TP\_ITEM.MFR\_NM | dim\_product.brand |   |
| TP\_ITEM.SIZE | dim\_product.size\_qty, size\_uom |   |
| TP\_ITEM.SCALE\_FL | dim\_product.sold\_by |   |
| TP\_ITEM.DEPT | dim\_product.category\_cd |   |
| TP\_ITEM.PRICE |   | Price is taken from the sale |
| TP\_ITEM.VENDOR |   | No home in the warehouse |

## basketline\_code\_tables.xlsx

[Open the file](inputs/basketline_code_tables.xlsx) · Excel workbook, 10 KB

**Sheet: site**

| site\_id | site\_nm | street | city | register\_ct | time\_zone |
|---|---|---|---|---|---|
| GZLIN | GARZA LINCOLN | W Lincoln Ave | Milwaukee | 3 | US/Central |
| GZNAT | GARZA NATIONAL | W National Ave | West Allis | 3 | US/Central |

**Sheet: class**

| class\_cd | class\_nm | dept\_nm |
|---|---|---|
| 110 | Fruta / Fruit | 10 Produce |
| 120 | Verdura / Vegetables | 10 Produce |
| 130 | Organic Produce | 10 Produce |
| 140 | Chiles y Hierbas | 10 Produce |
| 150 | Cut Fruit &amp; Fresh Salsas | 10 Produce |
| 210 | Carniceria Service Case | 20 Meat |
| 220 | Packaged Meat | 20 Meat |
| 230 | Chorizo y Embutidos | 20 Meat |
| 240 | Brats, Franks &amp; Lunch Meat | 20 Meat |
| 250 | Pescaderia | 20 Meat |
| 310 | Cocina - Hot | 30 Cocina &amp; Bakery |
| 320 | Cocina - Cold | 30 Cocina &amp; Bakery |
| 330 | Quesos Counter | 30 Cocina &amp; Bakery |
| 340 | Cafe Bar | 30 Cocina &amp; Bakery |
| 350 | Panaderia | 30 Cocina &amp; Bakery |
| 360 | Packaged Bread | 30 Cocina &amp; Bakery |
| 370 | Tortillas | 30 Cocina &amp; Bakery |
| 410 | Milk Cooler | 40 Dairy |
| 420 | Packaged Cheese | 40 Dairy |
| 430 | Crema &amp; Yogurt | 40 Dairy |
| 440 | Eggs &amp; Butter | 40 Dairy |
| 450 | Cold Juice | 40 Dairy |
| 510 | Abarrotes / Mexican Grocery | 50 Grocery |
| 520 | Natural Set | 50 Grocery |
| 530 | Canned Goods | 50 Grocery |
| 540 | Cereal &amp; Breakfast | 50 Grocery |
| 550 | Baking &amp; Oil | 50 Grocery |
| 560 | Pasta | 50 Grocery |
| 570 | Snacks &amp; Cookies | 50 Grocery |
| 580 | Candy Aisle | 50 Grocery |
| 590 | Condiments | 50 Grocery |
| 595 | Rice &amp; Dry Beans | 50 Grocery |
| 610 | Soda | 60 Beverage |
| 620 | Water &amp; Juice Aisle | 60 Beverage |
| 630 | Coffee &amp; Tea | 60 Beverage |
| 640 | Cold Door Singles | 60 Beverage |
| 650 | Beer Cave | 60 Beverage |
| 655 | Growler Bar | 60 Beverage |
| 660 | Wine &amp; Liquor | 60 Beverage |
| 710 | Frozen Food | 70 Frozen |
| 720 | Ice Cream &amp; Paletas | 70 Frozen |
| 730 | Frozen Fish | 70 Frozen |
| 810 | Paper &amp; Wraps | 80 Non-Food |
| 820 | Cleaning | 80 Non-Food |
| 830 | Health &amp; Beauty | 80 Non-Food |
| 840 | Baby | 80 Non-Food |
| 850 | Pet | 80 Non-Food |
| 860 | Candles &amp; Novelty | 80 Non-Food |
| 870 | Cuaresma / Spring Display | 80 Non-Food |
| 880 | Front End Racks | 80 Non-Food |
| 905 | Gift Cards | 90 Service Desk |
| 910 | Envios | 90 Service Desk |
| 915 | Recargas | 90 Service Desk |
| 920 | Lottery | 90 Service Desk |
| 925 | Transit | 90 Service Desk |
| 930 | Round Up | 90 Service Desk |
| 990 | Open Keys | 99 Open |

**Sheet: adj**

| adj\_cd | adj\_nm | scope | description | bill\_to |
|---|---|---|---|---|
| ECP | E-coupon | L | Digital offer clipped in the Garza's app | STORE |
| EMP | Employee discount | T | 15% off eligible lines | STORE |
| FIV | \$5 off \$50 | T | Flyer offer, \$5.00 off when eligible lines reach \$50.00 | STORE |
| DGM | Digital mfr coupon | L | Manufacturer offer loaded to the shopper's account, cleared through the coupon network | CLEARINGHOUSE |
| MCP | Paper mfr coupon | L | Manufacturer coupon handed over at the register, sent in for redemption | CLEARINGHOUSE |
| MCX | Coupon match | L | Equal amount added to a manufacturer coupon on match days |   |
| MKD | Markdown sticker | L | Short-dated markdown | STORE |
| MMX | Mix and match | G | Fixed amount off when the set is bought together | STORE |
| PRV | Price override | L | Register override by a supervisor | STORE |
| SNR | Senior day | T | 10% off eligible lines, Tuesdays | STORE |
| VSD | Scan-down | L | Reduced price agreed with the supplier for the deal period; supplier credited per unit scanned | SUPPLIER |

**Sheet: tender**

| tnd\_cd | tnd\_nm |
|---|---|
| CA | Cash |
| CK | Check |
| CR | Credit |
| DB | Debit |
| QF | Quest - FoodShare |
| QC | Quest - Cash |
| WI | WIC eCard |
| GC | Gift card |
| HC | House charge |
| IC | Delivery partner |
| CV | Converted |

**Sheet: order\_src**

| order\_src | src\_nm |
|---|---|
| POS | Register |
| WEB | Web order, customer pickup |
| PHN | Phone order, customer pickup |
| DLV | Delivery partner app |

## garza\_changeover\_thread.txt

[Open the file](inputs/garza_changeover_thread.txt) · text, 4 KB

```
Exported from shared mailbox: projects@ligx.coop
Thread: Garza's changeover to Basketline
Messages: 8


From: Svetlana Rogers <svetlana@garzasmarketmke.com>
To: Amber Robinson <amber@ligx.coop>
Cc: Gary Garza <gary@garzasmarketmke.com>
Date: Wed, 11 Feb 2026 10:22 -0600
Subject: Garza's changeover to Basketline

Hi Amber,

We have dates. Lincoln opens on Basketline on Sunday March 1. National follows on Tuesday March 10, in the early afternoon when it is quiet. TillPoint is gone after that.

We are taking the chance to tidy up. The new counter scales come with it, and I am giving everything at the meat counter, the cheese counter and the cold kitchen case fresh label numbers, 25001 and up. The old numbers will not be used again. We also moved most of the Mexican grocery aisle to a different distributor this month, so expect a lot of new packages there, and there is a new natural set going in at both stores.

Svetlana Rogers
Store systems, Garza's Market


From: Amber Robinson
To: Svetlana Rogers
Cc: Terrence King
Date: Wed, 11 Feb 2026 11:05 -0600
Subject: Re: Garza's changeover to Basketline

Thank you, this is really helpful. Once you have two weeks in the new system, could you send an export and the code lists? One register from each store is plenty for the mapping. Register 3 is usually a good mix.

Amber


From: Homer Garcia <hgarcia@basketline-pos.com>
To: Amber Robinson
Cc: Svetlana Rogers
Date: Mon, 16 Mar 2026 14:40 -0500
Subject: Re: Garza's changeover to Basketline

Hi Amber,

I did the installation at both Garza's stores. Good news on history: for National we converted March 1 up to the changeover, so receipts can be looked up. That means the export has both stores complete from March 1 and you can load it as it is. No need to go back to TillPoint for anything in March.

Homer Garcia
Implementation, Basketline


From: Svetlana Rogers
To: Amber Robinson
Date: Thu, 2 Apr 2026 09:51 -0500
Subject: Re: Garza's changeover to Basketline

Hi Amber,

Files attached: ticket, line, adjustment and tender files for register 3 at each store, business dates March 1 to 14, plus the item file and code tables as of today.

Things people have asked me about:
- Double coupons. We match manufacturer paper coupons up to $1.50 on Wednesdays and Saturdays.
- Scan-downs. Suppliers pick a few products each period. We ring the lower price and they credit us for each one sold.
- Growlers and the coffee bar have the tax in the price, so the board shows round numbers.
- The service desk sells what it always did. We earn a commission on the money transfers, phone top-ups, lottery and bus passes.

Let me know what else you need.
Svetlana


From: Gary Garza <gary@garzasmarketmke.com>
To: Diana Dean <diana@ligx.coop>
Cc: Amber Robinson
Date: Fri, 3 Apr 2026 07:15 -0500
Subject: Re: Garza's changeover to Basketline

Diana,

I have the bank in on April 30 and I want to show them March this year against March last year, by category, from your report. Please keep the sales figure worked out exactly the way it has been, after all the coupons are off. I don't want to explain a jump that isn't real.

Gary


From: Diana Dean
To: Amber Robinson
Date: Fri, 3 Apr 2026 09:02 -0500
Subject: Fwd: Re: Garza's changeover to Basketline

See Gary below. Can he have that? I would like to answer him properly and know what I am putting in front of a bank. The other members see his numbers in the group comparison too.

Diana


From: Terrence King
To: Amber Robinson
Date: Mon, 6 Apr 2026 13:37 -0500
Subject: Re: Garza's changeover to Basketline

I can start on the loader next week. Same layout as the TillPoint mapping suits me. If a rule is written down I will code it as written, so please be exact about order and about which rows are in and out. Having the category rows for the test export would let me check my work.

Terrence


From: Amber Robinson
To: Terrence King, Diana Dean
Date: Tue, 7 Apr 2026 08:20 -0500
Subject: Re: Garza's changeover to Basketline

Both noted. I will not get to it before my leave starts, so I am handing it over with everything in one folder.

Amber
```

## item.csv

[Open the file](inputs/item.csv) · CSV table, 34 KB

| item\_id | upc | item\_desc | brand | size\_txt | class\_cd | sell\_uom | taxable\_fl | cur\_pr\_c | reg\_pr\_c | last\_case\_cost\_c | case\_pack | last\_recv\_dt | item\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 4011 | BANANAS |   |   | 110 | LB | N | 69 | 69 | 1811 | 40 | 2026-02-01 | A |
| 1004 | 4046 | AVOCADO HASS SM |   |   | 110 | LB | N | 299 | 299 | 4147 | 20 | 2026-02-18 | A |
| 1006 | 4048 | LIMES |   |   | 110 | LB | N | 149 | 149 | 4216 | 40 | 2026-02-01 | A |
| 1009 | 4959 | MANGO RED LG |   |   | 110 | LB | N | 199 | 199 | 5213 | 40 | 2026-03-18 | A |
| 1011 | 4023 | GRAPES RED SDLS |   |   | 110 | LB | N | 299 | 299 | 4325 | 20 | 2026-02-22 | A |
| 1014 | 4022 | GRAPES GRN SDLS |   |   | 110 | LB | N | 299 | 299 | 3907 | 20 | 2026-02-24 | A |
| 1015 | 4135 | APPLE GALA |   |   | 110 | LB | N | 189 | 189 | 5213 | 40 | 2026-02-14 | A |
| 1016 | 4017 | APPLE GRANNY SMITH |   |   | 110 | LB | N | 189 | 189 | 2426 | 20 | 2026-03-04 | A |
| 1017 | 4012 | ORANGE NAVEL LG |   |   | 110 | LB | N | 159 | 159 | 4589 | 40 | 2026-01-30 | A |
| 1018 | 4053 | LEMON |   |   | 110 | LB | N | 229 | 229 | 2891 | 20 | 2026-02-01 | A |
| 1021 | 4087 | TOMATO ROMA |   |   | 120 | LB | N | 149 | 149 | 3972 | 40 | 2026-02-09 | A |
| 1022 | 4093 | ONION YELLOW LG |   |   | 120 | LB | N | 99 | 99 | 1305 | 20 | 2026-02-20 | A |
| 1023 | 4082 | ONION RED |   |   | 120 | LB | N | 139 | 139 | 1825 | 20 | 2026-03-04 | A |
| 1025 | 4072 | POTATO RUSSET |   |   | 120 | LB | N | 99 | 99 | 2841 | 40 | 2026-03-28 | A |
| 1026 | 4062 | CUCUMBER |   |   | 120 | LB | N | 119 | 119 | 3518 | 40 | 2026-02-25 | A |
| 1028 | 4065 | PEPPER BELL GRN |   |   | 120 | LB | N | 199 | 199 | 5714 | 40 | 2026-03-18 | A |
| 1031 | 4688 | PEPPER BELL RED |   |   | 120 | LB | N | 329 | 329 | 4125 | 20 | 2026-03-02 | A |
| 1034 | 4761 | CHAYOTE |   |   | 120 | LB | N | 199 | 199 | 2836 | 20 | 2026-03-16 | A |
| 1035 | 4819 | YUCA ROOT |   |   | 120 | LB | N | 179 | 179 | 2316 | 20 | 2026-03-27 | A |
| 1038 | 4626 | JICAMA |   |   | 120 | LB | N | 149 | 149 | 2022 | 20 | 2026-03-05 | A |
| 1039 | 4235 | PLANTAIN |   |   | 120 | LB | N | 99 | 99 | 2461 | 40 | 2026-02-13 | A |
| 1040 | 4693 | JALAPENO |   |   | 140 | LB | N | 179 | 179 | 5170 | 40 | 2026-03-18 | A |
| 1043 | 4705 | POBLANO |   |   | 140 | LB | N | 249 | 249 | 6764 | 40 | 2026-03-24 | A |
| 1045 | 4801 | TOMATILLO HUSK |   |   | 140 | LB | N | 199 | 199 | 2847 | 20 | 2026-03-13 | A |
| 1047 | 4558 | NOPALES |   |   | 140 | LB | N | 249 | 249 | 3542 | 20 | 2026-03-21 | A |
| 1048 | 4608 | GARLIC |   |   | 140 | LB | N | 349 | 349 | 4834 | 20 | 2026-03-10 | A |
| 1049 | 4889 | CILANTRO BCH |   |   | 140 | EA | N | 79 | 79 | 633 | 12 | 2026-02-27 | A |
| 1052 | 4068 | ONION GRN BCH |   |   | 140 | EA | N | 89 | 89 | 668 | 12 | 2026-03-09 | A |
| 1053 | 94011 | ORG BANANAS |   |   | 130 | LB | N | 99 | 99 | 2924 | 40 | 2026-03-02 | A |
| 1055 | 94046 | ORG AVOCADO HASS SM |   |   | 130 | LB | N | 399 | 399 | 5481 | 20 | 2026-02-26 | A |
| 1058 | 94135 | ORG APPLE GALA |   |   | 130 | LB | N | 279 | 279 | 4080 | 20 | 2026-02-20 | A |
| 1059 | 94053 | ORG LEMON |   |   | 130 | LB | N | 349 | 349 | 9943 | 40 | 2026-03-28 | A |
| 1062 | 94087 | ORG TOMATO ROMA |   |   | 130 | LB | N | 299 | 299 | 4372 | 20 | 2026-03-13 | A |
| 1063 | 94093 | ORG ONION YELLOW LG |   |   | 130 | LB | N | 179 | 179 | 5292 | 40 | 2026-02-25 | A |
| 1065 | 94062 | ORG CUCUMBER |   |   | 130 | LB | N | 249 | 249 | 7081 | 40 | 2026-02-05 | A |
| 1068 | 043613006007 | ORG SPRING MIX CLMSHL | Driftless Greens | 5 OZ | 130 | EA | N | 449 | 449 | 3589 | 12 | 2026-02-15 | A |
| 1069 | 043613006014 | ORG BABY SPIN CLMSHL | Driftless Greens | 5 OZ | 130 | EA | N | 449 | 449 | 7877 | 24 | 2026-02-14 | A |
| 1072 | 400000000107 | FRUIT CUP CHILE LIMON 16Z |   |   | 150 | EA | N | 499 | 499 | 2868 | 8 | 2026-03-28 | A |
| 1073 | 400000000114 | PICO DE GALLO FRESH 12Z |   |   | 150 | EA | N | 449 | 449 | 7907 | 24 | 2026-01-30 | A |
| 1076 | 400000000138 | GUACAMOLE CASA 12Z |   |   | 150 | EA | N | 699 | 699 | 6072 | 12 | 2026-02-02 | A |
| 1079 | 400000000152 | PINEAPPLE SPEARS 24Z |   |   | 150 | EA | N | 599 | 599 | 9774 | 24 | 2026-03-22 | A |
| 1080 | 225001000006 | ARRACHERA SIN MARINAR |   |   | 210 | LB | N | 1199 | 1199 | 32333 | 40 | 2026-02-20 | A |
| 1082 | 225002000005 | BISTEC DE RES DIEZMILLO |   |   | 210 | LB | N | 899 | 899 | 26370 | 40 | 2026-02-02 | A |
| 1085 | 225003000004 | CARNE MOLIDA 80/20 |   |   | 210 | LB | N | 599 | 599 | 7727 | 20 | 2026-03-25 | A |
| 1086 | 225004000003 | COSTILLA DE RES FLANKEN |   |   | 210 | LB | N | 999 | 999 | 25708 | 40 | 2026-02-16 | A |
| 1087 | 225005000002 | LENGUA DE RES |   |   | 210 | LB | N | 1099 | 1099 | 14383 | 20 | 2026-02-08 | A |
| 1088 | 225006000001 | CHAMBARETE C/HUESO |   |   | 210 | LB | N | 699 | 699 | 8947 | 20 | 2026-03-21 | A |
| 1089 | 225007000000 | MACIZA DE PUERCO |   |   | 210 | LB | N | 499 | 499 | 14475 | 40 | 2026-01-31 | A |
| 1090 | 225008000009 | CHULETA DE PUERCO |   |   | 210 | LB | N | 449 | 449 | 5848 | 20 | 2026-03-14 | A |
| 1092 | 225009000008 | ESPINAZO DE PUERCO |   |   | 210 | LB | N | 349 | 349 | 10215 | 40 | 2026-01-30 | A |
| 1094 | 225010000004 | PIERNA PUERCO S/HUESO |   |   | 210 | LB | N | 399 | 399 | 5507 | 20 | 2026-03-11 | A |
| 1095 | 225011000003 | PANCITA DE PUERCO |   |   | 210 | LB | N | 549 | 549 | 15069 | 40 | 2026-03-16 | A |
| 1097 | 225012000002 | PECHUGA DE POLLO S/H |   |   | 210 | LB | N | 499 | 499 | 6343 | 20 | 2026-03-08 | A |
| 1098 | 225013000001 | PIERNA Y MUSLO POLLO |   |   | 210 | LB | N | 249 | 249 | 6819 | 40 | 2026-03-21 | A |
| 1099 | 225014000000 | ALITAS DE POLLO |   |   | 210 | LB | N | 399 | 399 | 11201 | 40 | 2026-03-14 | A |
| 1101 | 225015000009 | ARRACHERA MARINADA CASA |   |   | 210 | LB | N | 1299 | 1299 | 17734 | 20 | 2026-03-01 | A |
| 1102 | 225016000008 | PASTOR ADOBADO |   |   | 210 | LB | N | 599 | 599 | 15215 | 40 | 2026-03-08 | A |
| 1103 | 225017000007 | POLLO ASADO MARINADO |   |   | 210 | LB | N | 549 | 549 | 13894 | 40 | 2026-03-17 | A |
| 1104 | 225018000006 | FAJITA MIX RES/POLLO SEASONED |   |   | 210 | LB | N | 999 | 999 | 25091 | 40 | 2026-03-06 | A |

… (328 more rows in the original file)

## ligx\_reference\_tables.xlsx

[Open the file](inputs/ligx_reference_tables.xlsx) · Excel workbook, 70 KB

**Sheet: dim\_store**

| store\_key | store\_nbr | member\_id | store\_nm | street | city | county | tz\_name | sales\_sqft | eff\_from | eff\_to | is\_current |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 0101 | M01 | Lisbon Avenue Foods | W Lisbon Ave | Milwaukee | Milwaukee | America/Chicago | 8200 | 2019-01-07 | 9999-12-31 | Y |
| 103 | 0301 | M03 | Port Road Market | N Port Washington Rd | Glendale | Milwaukee | America/Chicago | 14500 | 2019-01-07 | 9999-12-31 | Y |
| 104 | 0501 | M05 | Tosa Corner Grocery | W North Ave | Wauwatosa | Milwaukee | America/Chicago | 9800 | 2020-03-02 | 9999-12-31 | Y |
| 107 | 0701 | M07 | Garza's Market - Lincoln | W Lincoln Ave | Milwaukee | Milwaukee | America/Chicago | 11200 | 2019-09-01 | 9999-12-31 | Y |
| 108 | 0702 | M07 | Garza's Market - National | W National Ave | West Allis | Milwaukee | America/Chicago | 7600 | 2021-05-03 | 2026-03-11 | N |
| 126 | 0702 | M07 | Garza's Market - National | W National Ave | West Allis | Milwaukee | America/Chicago | 9100 | 2026-03-12 | 9999-12-31 | Y |
| 110 | 0801 | M08 | Bay Street Provisions | E Russell Ave | Milwaukee | Milwaukee | America/Chicago | 5400 | 2019-01-07 | 9999-12-31 | Y |
| 112 | 0901 | M09 | Root River Fine Foods | Douglas Ave | Racine | Racine | America/Chicago | 12800 | 2022-08-01 | 9999-12-31 | Y |
| 115 | 1101 | M11 | Cudahy Pantry | S Packard Ave | Cudahy | Milwaukee | America/Chicago | 6900 | 2023-01-30 | 9999-12-31 | Y |

**Sheet: dim\_date**

| date\_key | cal\_date | dow | fiscal\_year | fiscal\_period | fiscal\_week |
|---|---|---|---|---|---|
| 20260201 | 2026-02-01 | Sun | 2026 | 1 | 1 |
| 20260202 | 2026-02-02 | Mon | 2026 | 1 | 1 |
| 20260203 | 2026-02-03 | Tue | 2026 | 1 | 1 |
| 20260204 | 2026-02-04 | Wed | 2026 | 1 | 1 |
| 20260205 | 2026-02-05 | Thu | 2026 | 1 | 1 |
| 20260206 | 2026-02-06 | Fri | 2026 | 1 | 1 |
| 20260207 | 2026-02-07 | Sat | 2026 | 1 | 1 |
| 20260208 | 2026-02-08 | Sun | 2026 | 1 | 2 |
| 20260209 | 2026-02-09 | Mon | 2026 | 1 | 2 |
| 20260210 | 2026-02-10 | Tue | 2026 | 1 | 2 |
| 20260211 | 2026-02-11 | Wed | 2026 | 1 | 2 |
| 20260212 | 2026-02-12 | Thu | 2026 | 1 | 2 |
| 20260213 | 2026-02-13 | Fri | 2026 | 1 | 2 |
| 20260214 | 2026-02-14 | Sat | 2026 | 1 | 2 |
| 20260215 | 2026-02-15 | Sun | 2026 | 1 | 3 |
| 20260216 | 2026-02-16 | Mon | 2026 | 1 | 3 |
| 20260217 | 2026-02-17 | Tue | 2026 | 1 | 3 |
| 20260218 | 2026-02-18 | Wed | 2026 | 1 | 3 |
| 20260219 | 2026-02-19 | Thu | 2026 | 1 | 3 |
| 20260220 | 2026-02-20 | Fri | 2026 | 1 | 3 |
| 20260221 | 2026-02-21 | Sat | 2026 | 1 | 3 |
| 20260222 | 2026-02-22 | Sun | 2026 | 1 | 4 |
| 20260223 | 2026-02-23 | Mon | 2026 | 1 | 4 |
| 20260224 | 2026-02-24 | Tue | 2026 | 1 | 4 |
| 20260225 | 2026-02-25 | Wed | 2026 | 1 | 4 |
| 20260226 | 2026-02-26 | Thu | 2026 | 1 | 4 |
| 20260227 | 2026-02-27 | Fri | 2026 | 1 | 4 |
| 20260228 | 2026-02-28 | Sat | 2026 | 1 | 4 |
| 20260301 | 2026-03-01 | Sun | 2026 | 2 | 5 |
| 20260302 | 2026-03-02 | Mon | 2026 | 2 | 5 |
| 20260303 | 2026-03-03 | Tue | 2026 | 2 | 5 |
| 20260304 | 2026-03-04 | Wed | 2026 | 2 | 5 |
| 20260305 | 2026-03-05 | Thu | 2026 | 2 | 5 |
| 20260306 | 2026-03-06 | Fri | 2026 | 2 | 5 |
| 20260307 | 2026-03-07 | Sat | 2026 | 2 | 5 |
| 20260308 | 2026-03-08 | Sun | 2026 | 2 | 6 |
| 20260309 | 2026-03-09 | Mon | 2026 | 2 | 6 |
| 20260310 | 2026-03-10 | Tue | 2026 | 2 | 6 |
| 20260311 | 2026-03-11 | Wed | 2026 | 2 | 6 |
| 20260312 | 2026-03-12 | Thu | 2026 | 2 | 6 |
| 20260313 | 2026-03-13 | Fri | 2026 | 2 | 6 |
| 20260314 | 2026-03-14 | Sat | 2026 | 2 | 6 |
| 20260315 | 2026-03-15 | Sun | 2026 | 2 | 7 |
| 20260316 | 2026-03-16 | Mon | 2026 | 2 | 7 |
| 20260317 | 2026-03-17 | Tue | 2026 | 2 | 7 |
| 20260318 | 2026-03-18 | Wed | 2026 | 2 | 7 |
| 20260319 | 2026-03-19 | Thu | 2026 | 2 | 7 |
| 20260320 | 2026-03-20 | Fri | 2026 | 2 | 7 |
| 20260321 | 2026-03-21 | Sat | 2026 | 2 | 7 |
| 20260322 | 2026-03-22 | Sun | 2026 | 2 | 8 |
| 20260323 | 2026-03-23 | Mon | 2026 | 2 | 8 |
| 20260324 | 2026-03-24 | Tue | 2026 | 2 | 8 |
| 20260325 | 2026-03-25 | Wed | 2026 | 2 | 8 |
| 20260326 | 2026-03-26 | Thu | 2026 | 2 | 8 |
| 20260327 | 2026-03-27 | Fri | 2026 | 2 | 8 |
| 20260328 | 2026-03-28 | Sat | 2026 | 2 | 8 |
| 20260329 | 2026-03-29 | Sun | 2026 | 2 | 9 |
| 20260330 | 2026-03-30 | Mon | 2026 | 2 | 9 |
| 20260331 | 2026-03-31 | Tue | 2026 | 2 | 9 |

… (30 more rows in the original file)

**Sheet: dim\_category**

| category\_cd | category\_nm |
|---|---|
| 1010 | Fresh Fruit |
| 1020 | Fresh Vegetables &amp; Herbs |
| 1030 | Cut &amp; Packaged Produce |
| 2010 | Beef |
| 2020 | Pork |
| 2030 | Poultry |
| 2040 | Sausage, Bacon &amp; Lunch Meat |
| 2050 | Marinated &amp; Value-Added Meat |
| 2060 | Seafood |
| 2510 | Deli Prepared |
| 3010 | Milk |
| 3020 | Plant-Based Dairy |
| 3030 | Cheese |
| 3040 | Yogurt, Crema &amp; Cultured |
| 3050 | Eggs &amp; Butter |
| 3060 | Refrigerated Juice &amp; Drinks |
| 4010 | Tortillas &amp; Tostadas |
| 4020 | Packaged Bread &amp; Buns |
| 4030 | In-Store Bakery |
| 5010 | Cereal &amp; Breakfast |
| 5020 | Rice, Beans &amp; Grains |
| 5030 | Canned Vegetables &amp; Tomatoes |
| 5035 | Dried Chiles &amp; Spices |
| 5040 | Salsa, Sauces &amp; Condiments |
| 5050 | Soup, Broth &amp; Bouillon |
| 5060 | Pasta &amp; Pasta Sauce |
| 5070 | Baking &amp; Cooking Ingredients |
| 5080 | Cookies &amp; Crackers |
| 5090 | Salty Snacks &amp; Nuts |
| 5100 | Candy, Gum &amp; Chocolate |
| 5110 | Canned &amp; Dried Fish and Meat |
| 5120 | Nut Butter, Honey &amp; Jelly |
| 6010 | Soft Drinks |
| 6020 | Water |
| 6030 | Shelf Juice, Nectar &amp; Mixes |
| 6040 | Coffee, Tea &amp; Cocoa |
| 6050 | Sports &amp; Energy Drinks |
| 6060 | Beer, Cider &amp; Hard Seltzer |
| 6070 | Wine &amp; Spirits |
| 7010 | Frozen Meals &amp; Snacks |
| 7020 | Frozen Vegetables &amp; Fruit |
| 7030 | Ice Cream &amp; Novelties |
| 8010 | Paper, Foil &amp; Wraps |
| 8020 | Laundry &amp; Cleaning |
| 8030 | Health &amp; Beauty |
| 8040 | Baby |
| 8050 | Pet |
| 8060 | General Merchandise |
| 8070 | Vitamins &amp; Supplements |
| 9999 | Unassigned |

**Sheet: dim\_product**

| product\_key | gtin14 | id\_scope | product\_desc | brand | size\_qty | size\_uom | sold\_by | category\_cd | created\_dt |
|---|---|---|---|---|---|---|---|---|---|
| -1 |   | G | UNKNOWN PRODUCT |   |   |   |   | 9999 | 2019-01-07 |
| 10004 | 00047392027215 | G | GRND COFFEE MED 24Z | Walker's Point Roasting | 24 | OZ | EA | 6040 | 2019-01-07 |
| 10005 | 00739834022093 | G | GRND TURKEY 1# | Kewaskum Hill Farms | 16 | OZ | EA | 2030 | 2019-01-07 |
| 10006 | 00400000000374 | M05 | HOT HAM ROLL 6PK 2PK |   |   |   | EA | 2510 | 2019-01-10 |
| 10007 | 00225015000009 | M09 | AGED CHED 5YR |   |   |   | LB | 3030 | 2019-01-10 |
| 10009 | 00679858900697 | G | IPA 6PK | Sheboygan Bay Trading | 24 | OZ | EA | 6060 | 2019-01-13 |
| 10011 | 00752876013645 | G | TILAPIA FLT FRZ 2# | Harbor Point | 32 | OZ | EA | 2060 | 2019-01-14 |
| 10012 | 00714897913137 | G | BRANDY 1L | Menomonee Select | 16 | OZ | EA | 6070 | 2019-01-20 |
| 10013 | 00225047000008 | M03 | RIBEYE BNLS THIN |   |   |   | LB | 2010 | 2019-01-30 |
| 10015 | 00000000004061 | G | LETTUCE ICEBERG |   |   |   | EA | 1020 | 2019-01-30 |
| 10016 | 00016730002030 | G | QUESO P/CAPIROTADA 12Z | Rancho Las Palomas | 12 | OZ | EA | 3030 | 2019-02-03 |
| 10017 | 00746289023902 | G | VELADORA GUADALUPE 8IN | Luz Divina | 1 | CT | EA | 8060 | 2019-02-05 |
| 10019 | 00809624657634 | G | EGG NOODLES | Cedarburg Ridge | 32 | OZ | EA | 5060 | 2019-02-08 |
| 10024 | 00821800420085 | G | LF CHOC MLK HG | Fox Valley Pantry | 12 | OZ | EA | 3010 | 2019-02-10 |
| 10025 | 00000000004072 | G | POTATO RUSSET |   |   |   | LB | 1020 | 2019-02-11 |
| 10026 | 00220479000008 | M07 | FRIJOLES CHARROS CALIENTES |   |   |   | LB | 2510 | 2019-02-16 |
| 10027 | 00821800195198 | G | TONIC 1L | Fox Valley Pantry | 8 | OZ | EA | 6010 | 2019-02-17 |
| 10028 | 00400000000220 | M07 | CAFE LATTE 16Z |   |   |   | EA | 2510 | 2019-02-21 |
| 10029 | 00007153019460 | G | SUGAR GRAN 4# | Hoyt Park | 64 | OZ | EA | 5070 | 2019-02-24 |
| 10031 | 00703743605760 | G | OAT RINGS | Blue Heron | 32 | OZ | EA | 5010 | 2019-03-05 |
| 10032 | 00007153019880 | G | BLK TEA 100CT | Hoyt Park | 100 | CT | EA | 6040 | 2019-03-06 |
| 10033 | 00082666021452 | G | COCONUT WTR PULP 17Z | Casa Morelos | 17 | OZ | EA | 6030 | 2019-03-06 |
| 10034 | 00631109006732 | G | NA LAGER 6PK &lt;0.5 | Kinnick Brewing | 72 | OZ | EA | 6010 | 2019-03-08 |
| 10039 | 00740249695192 | G | HARD SELTZR LIME 12PK | Root River | 16 | OZ | EA | 6060 | 2019-03-16 |
| 10040 | 00821800938061 | G | ROOT BEER 12PK | Fox Valley Pantry | 12 | OZ | EA | 6010 | 2019-03-17 |
| 10041 | 00225036000002 | M03 | SWISS DOMESTIC SLCD FAM PK |   |   |   | LB | 3030 | 2019-03-25 |
| 10043 | 00400000000152 | M05 | SOUP QT |   |   |   | EA | 2510 | 2019-04-04 |
| 10048 | 00730723261548 | G | CORN SQUARES | Schoolhouse Foods | 24 | OZ | EA | 5010 | 2019-04-05 |
| 10049 | 00730723211260 | G | KETTLE CHIP SEA SALT | Schoolhouse Foods | 16 | OZ | EA | 5090 | 2019-04-09 |
| 10054 | 00086223003103 | G | OATMLK ORIG 64Z | Prairie Oat Co | 64 | OZ | EA | 3020 | 2019-04-10 |
| 10055 | 00220406000002 | M05 | MACARONI SALAD |   |   |   | LB | 2510 | 2019-04-20 |
| 10057 | 00679858714171 | G | CAT LITTER 20# | Sheboygan Bay Trading | 24 | OZ | EA | 8050 | 2019-04-22 |
| 10058 | 00400000000138 | M05 | HOT HAM ROLL 6PK |   |   |   | EA | 2510 | 2019-04-26 |
| 10059 | 00740249496805 | G | LASAGNA NOODLE | Root River | 32 | OZ | EA | 5060 | 2019-04-28 |
| 10064 | 00004127005924 | G | CHEESE CURDS WHT 12Z | Cedar Fork Dairy | 12 | OZ | EA | 3030 | 2019-04-29 |
| 10065 | 00400000000435 | M05 | KRINGLE PECAN DAY OLD |   |   |   | EA | 4030 | 2019-05-10 |
| 10070 | 00740249941664 | G | SOFTENER 64Z | Root River | 24 | OZ | EA | 8020 | 2019-05-18 |
| 10071 | 00703743282985 | G | BBQ SAUCE | Blue Heron | 12 | OZ | EA | 5040 | 2019-05-24 |
| 10072 | 00740249502834 | G | MINESTRONE | Root River | 16 | OZ | EA | 5050 | 2019-05-27 |
| 10074 | 00752876013607 | G | TUNA CHNK LT WTR 5Z | Harbor Point | 5 | OZ | EA | 5110 | 2019-05-28 |
| 10075 | 00000000094093 | G | ORG ONION YELLOW LG |   |   |   | LB | 1020 | 2019-06-03 |
| 10076 | 00714897299569 | G | BEETS SLCD 15Z | Menomonee Select | 24 | OZ | EA | 5030 | 2019-06-06 |
| 10077 | 00703743793047 | G | GOUDA WDG | Blue Heron | 32 | OZ | EA | 3030 | 2019-06-11 |
| 10079 | 00703743428819 | G | COLBY JACK 8Z | Blue Heron | 16 | OZ | EA | 3030 | 2019-06-12 |
| 10080 | 00044020000084 | G | LIP BALM CHERRY | Verdant Daily | 0.15 | OZ | EA | 8030 | 2019-06-13 |
| 10081 | 00000000004046 | G | AVOCADO HASS SM |   |   |   | LB | 1010 | 2019-06-18 |
| 10086 | 00000000004087 | G | TOMATO ROMA |   |   |   | LB | 1020 | 2019-06-22 |
| 10091 | 00220408000000 | M07 | LENGUA DE RES |   |   |   | LB | 2010 | 2019-06-23 |
| 10092 | 00679858004845 | G | EGG NOODLES | Sheboygan Bay Trading | 8 | OZ | EA | 5060 | 2019-06-24 |
| 10093 | 07503178063332 | G | AGUA MINERAL 1.5L | Manantial | 50.7 | OZ | EA | 6020 | 2019-06-25 |
| 10095 | 00740249580719 | G | STEAK SAUCE | Root River | 16 | OZ | EA | 5040 | 2019-06-29 |
| 10096 | 00220410000005 | M05 | BROCCOLI SALAD |   |   |   | LB | 2510 | 2019-07-15 |
| 10097 | 00714897574352 | G | MINESTRONE | Menomonee Select | 8 | OZ | EA | 5050 | 2019-07-20 |
| 10099 | 00220400000008 | M05 | COLESLAW CRMY |   |   |   | LB | 2510 | 2019-07-22 |
| 10104 | 00000000004065 | G | PEPPER BELL GRN |   |   |   | LB | 1020 | 2019-07-23 |
| 10109 | 00740249537522 | G | BTRMLK QT | Root River | 12 | OZ | EA | 3010 | 2019-07-25 |
| 10110 | 00000075711238 | G | REFRESCO MANZANA VIDRIO 355ML | Manantial | 12 | OZ | EA | 6010 | 2019-07-28 |
| 10111 | 00670869029100 | G | SPRING WTR 24PK | Northpoint Springs | 405 | OZ | EA | 6020 | 2019-07-31 |
| 10112 | 00000000004082 | G | ONION RED |   |   |   | LB | 1020 | 2019-08-06 |

… (621 more rows in the original file)

**Sheet: dim\_channel**

| channel\_cd | channel\_nm |
|---|---|
| INST | In store |
| PICK | Ordered ahead, collected by shopper |
| DLV3 | Delivered by a third-party service |
| CATR | Catering invoice |
| UNKN | Not known |

**Sheet: dim\_tender**

| tender\_cd | tender\_nm |
|---|---|
| CASH | Cash |
| CHCK | Check |
| CRED | Credit card |
| DEBT | Debit card |
| SNAP | SNAP benefits |
| TANF | EBT cash benefits |
| WIC | WIC benefits |
| GIFT | Gift card redeemed |
| HOUS | Member house account |
| DLVP | Delivery service settlement |
| UNKN | Not known |

**Sheet: load\_log**

| load\_batch\_id | member\_id | store\_nbr | sale\_date | file\_nm | tickets | lines | status | loaded\_at |
|---|---|---|---|---|---|---|---|---|
| 48101 | M01 | 0101 | 2026-02-21 | CS\_0101\_R1\_20260221.csv | 85 | 567 | LOADED | 2026-02-22 04:02 |
| 48102 | M03 | 0301 | 2026-02-21 | RP\_0301\_R1\_20260221.csv | 76 | 487 | LOADED | 2026-02-22 04:12 |
| 48103 | M03 | 0301 | 2026-02-21 | RP\_0301\_R2\_20260221.csv | 72 | 465 | LOADED | 2026-02-22 04:21 |
| 48104 | M03 | 0301 | 2026-02-21 | RP\_0301\_R3\_20260221.csv | 45 | 257 | LOADED | 2026-02-22 04:34 |
| 48105 | M03 | 0301 | 2026-02-21 | RP\_0301\_R4\_20260221.csv | 73 | 501 | LOADED | 2026-02-22 04:08 |
| 48106 | M05 | 0501 | 2026-02-21 | CS\_0501\_R1\_20260221.csv | 61 | 396 | LOADED | 2026-02-22 04:20 |
| 48107 | M05 | 0501 | 2026-02-21 | CS\_0501\_R2\_20260221.csv | 53 | 318 | LOADED | 2026-02-22 04:03 |
| 48108 | M07 | 0701 | 2026-02-21 | TP\_0701\_R1\_20260221.csv | 78 | 523 | LOADED | 2026-02-22 04:26 |
| 48109 | M07 | 0701 | 2026-02-21 | TP\_0701\_R2\_20260221.csv | 54 | 356 | LOADED | 2026-02-22 04:46 |
| 48110 | M07 | 0701 | 2026-02-21 | TP\_0701\_R3\_20260221.csv | 86 | 569 | LOADED | 2026-02-22 04:38 |
| 48111 | M07 | 0702 | 2026-02-21 | TP\_0702\_R1\_20260221.csv | 46 | 319 | LOADED | 2026-02-22 04:47 |
| 48112 | M07 | 0702 | 2026-02-21 | TP\_0702\_R2\_20260221.csv | 62 | 404 | LOADED | 2026-02-22 04:14 |
| 48113 | M07 | 0702 | 2026-02-21 | TP\_0702\_R3\_20260221.csv | 49 | 282 | LOADED | 2026-02-22 04:22 |
| 48114 | M08 | 0801 | 2026-02-21 | CS\_0801\_R1\_20260221.csv | 51 | 290 | LOADED | 2026-02-22 04:06 |
| 48115 | M09 | 0901 | 2026-02-21 | RP\_0901\_R1\_20260221.csv | 83 | 539 | LOADED | 2026-02-22 04:34 |
| 48116 | M09 | 0901 | 2026-02-21 | RP\_0901\_R2\_20260221.csv | 76 | 442 | LOADED | 2026-02-22 04:13 |
| 48117 | M09 | 0901 | 2026-02-21 | RP\_0901\_R3\_20260221.csv | 54 | 348 | LOADED | 2026-02-22 04:39 |
| 48118 | M11 | 1101 | 2026-02-21 | CS\_1101\_R1\_20260221.csv | 74 | 442 | LOADED | 2026-02-22 04:08 |
| 48119 | M01 | 0101 | 2026-02-22 | CS\_0101\_R1\_20260222.csv | 79 | 485 | LOADED | 2026-02-23 04:40 |
| 48120 | M03 | 0301 | 2026-02-22 | RP\_0301\_R1\_20260222.csv | 66 | 413 | LOADED | 2026-02-23 04:12 |
| 48121 | M03 | 0301 | 2026-02-22 | RP\_0301\_R2\_20260222.csv | 81 | 526 | LOADED | 2026-02-23 04:26 |
| 48122 | M03 | 0301 | 2026-02-22 | RP\_0301\_R3\_20260222.csv | 80 | 458 | LOADED | 2026-02-23 04:23 |
| 48123 | M03 | 0301 | 2026-02-22 | RP\_0301\_R4\_20260222.csv | 69 | 427 | LOADED | 2026-02-23 04:43 |
| 48124 | M05 | 0501 | 2026-02-22 | CS\_0501\_R1\_20260222.csv | 90 | 503 | LOADED | 2026-02-23 04:45 |
| 48125 | M05 | 0501 | 2026-02-22 | CS\_0501\_R2\_20260222.csv | 48 | 318 | LOADED | 2026-02-23 04:38 |
| 48126 | M07 | 0701 | 2026-02-22 | TP\_0701\_R1\_20260222.csv | 67 | 391 | LOADED | 2026-02-23 04:07 |
| 48127 | M07 | 0701 | 2026-02-22 | TP\_0701\_R2\_20260222.csv | 46 | 244 | LOADED | 2026-02-23 04:48 |
| 48128 | M07 | 0701 | 2026-02-22 | TP\_0701\_R3\_20260222.csv | 76 | 417 | LOADED | 2026-02-23 04:04 |
| 48129 | M07 | 0702 | 2026-02-22 | TP\_0702\_R1\_20260222.csv | 64 | 353 | LOADED | 2026-02-23 04:19 |
| 48130 | M07 | 0702 | 2026-02-22 | TP\_0702\_R2\_20260222.csv | 46 | 297 | LOADED | 2026-02-23 04:28 |
| 48131 | M07 | 0702 | 2026-02-22 | TP\_0702\_R3\_20260222.csv | 77 | 513 | LOADED | 2026-02-23 04:30 |
| 48132 | M08 | 0801 | 2026-02-22 | CS\_0801\_R1\_20260222.csv | 44 | 257 | LOADED | 2026-02-23 04:23 |
| 48133 | M09 | 0901 | 2026-02-22 | RP\_0901\_R1\_20260222.csv | 70 | 466 | LOADED | 2026-02-23 04:42 |
| 48134 | M09 | 0901 | 2026-02-22 | RP\_0901\_R2\_20260222.csv | 90 | 614 | LOADED | 2026-02-23 04:30 |
| 48135 | M09 | 0901 | 2026-02-22 | RP\_0901\_R3\_20260222.csv | 77 | 537 | LOADED | 2026-02-23 04:22 |
| 48136 | M11 | 1101 | 2026-02-22 | CS\_1101\_R1\_20260222.csv | 70 | 476 | LOADED | 2026-02-23 04:43 |
| 48137 | M01 | 0101 | 2026-02-23 | CS\_0101\_R1\_20260223.csv | 72 | 389 | LOADED | 2026-02-24 04:40 |
| 48138 | M03 | 0301 | 2026-02-23 | RP\_0301\_R1\_20260223.csv | 47 | 247 | LOADED | 2026-02-24 04:30 |
| 48139 | M03 | 0301 | 2026-02-23 | RP\_0301\_R2\_20260223.csv | 72 | 393 | LOADED | 2026-02-24 04:47 |
| 48140 | M03 | 0301 | 2026-02-23 | RP\_0301\_R3\_20260223.csv | 89 | 554 | LOADED | 2026-02-24 04:45 |
| 48141 | M03 | 0301 | 2026-02-23 | RP\_0301\_R4\_20260223.csv | 47 | 250 | LOADED | 2026-02-24 04:47 |
| 48142 | M05 | 0501 | 2026-02-23 | CS\_0501\_R1\_20260223.csv | 59 | 331 | LOADED | 2026-02-24 04:38 |
| 48143 | M05 | 0501 | 2026-02-23 | CS\_0501\_R2\_20260223.csv | 76 | 505 | LOADED | 2026-02-24 04:25 |
| 48144 | M07 | 0701 | 2026-02-23 | TP\_0701\_R1\_20260223.csv | 72 | 421 | LOADED | 2026-02-24 04:49 |
| 48145 | M07 | 0701 | 2026-02-23 | TP\_0701\_R2\_20260223.csv | 57 | 328 | LOADED | 2026-02-24 04:38 |
| 48146 | M07 | 0701 | 2026-02-23 | TP\_0701\_R3\_20260223.csv | 70 | 458 | LOADED | 2026-02-24 04:24 |
| 48147 | M07 | 0702 | 2026-02-23 | TP\_0702\_R1\_20260223.csv | 74 | 496 | LOADED | 2026-02-24 04:16 |
| 48148 | M07 | 0702 | 2026-02-23 | TP\_0702\_R2\_20260223.csv | 78 | 543 | LOADED | 2026-02-24 04:27 |
| 48149 | M07 | 0702 | 2026-02-23 | TP\_0702\_R3\_20260223.csv | 58 | 356 | LOADED | 2026-02-24 04:08 |
| 48150 | M08 | 0801 | 2026-02-23 | CS\_0801\_R1\_20260223.csv | 54 | 345 | LOADED | 2026-02-24 04:29 |
| 48151 | M09 | 0901 | 2026-02-23 | RP\_0901\_R1\_20260223.csv | 66 | 350 | LOADED | 2026-02-24 04:15 |
| 48152 | M09 | 0901 | 2026-02-23 | RP\_0901\_R2\_20260223.csv | 85 | 488 | LOADED | 2026-02-24 04:32 |
| 48153 | M09 | 0901 | 2026-02-23 | RP\_0901\_R3\_20260223.csv | 58 | 390 | LOADED | 2026-02-24 04:36 |
| 48154 | M11 | 1101 | 2026-02-23 | CS\_1101\_R1\_20260223.csv | 70 | 455 | LOADED | 2026-02-24 04:15 |
| 48155 | M01 | 0101 | 2026-02-24 | CS\_0101\_R1\_20260224.csv | 70 | 368 | LOADED | 2026-02-25 04:09 |
| 48156 | M03 | 0301 | 2026-02-24 | RP\_0301\_R1\_20260224.csv | 56 | 355 | LOADED | 2026-02-25 04:29 |
| 48157 | M03 | 0301 | 2026-02-24 | RP\_0301\_R2\_20260224.csv | 68 | 417 | LOADED | 2026-02-25 04:46 |
| 48158 | M03 | 0301 | 2026-02-24 | RP\_0301\_R3\_20260224.csv | 71 | 427 | LOADED | 2026-02-25 04:23 |
| 48159 | M03 | 0301 | 2026-02-24 | RP\_0301\_R4\_20260224.csv | 60 | 365 | LOADED | 2026-02-25 04:27 |

… (283 more rows in the original file)

## ligx\_warehouse.sql

[Open the file](inputs/ligx_warehouse.sql) · SQL code, 7 KB

```
-- ligx_warehouse.sql
-- Lakeshore Independent Grocers Exchange: warehouse (dw) and mart tables fed by member registers
-- PostgreSQL 15.  Last change 2025-11-18 THenderson (load_batch_id on every fact)

CREATE SCHEMA IF NOT EXISTS dw;
CREATE SCHEMA IF NOT EXISTS mart;

-- ---------------------------------------------------------------- reference tables kept by LIGX, not by member feeds
CREATE TABLE dw.dim_store (            -- one row per version of a store
    store_key      integer      PRIMARY KEY,
    store_nbr      char(4)      NOT NULL,
    member_id      char(3)      NOT NULL,
    store_nm       varchar(60)  NOT NULL,
    street         varchar(60),
    city           varchar(40),
    county         varchar(40),
    tz_name        varchar(40)  NOT NULL,
    sales_sqft     integer,
    eff_from       date         NOT NULL,
    eff_to         date         NOT NULL,   -- last day the version applies
    is_current     char(1)      NOT NULL
);
CREATE TABLE dw.dim_date (             -- 4-5-4 retail calendar, weeks run Sunday to Saturday
    date_key       integer      PRIMARY KEY,
    cal_date       date         NOT NULL,
    dow            char(3)      NOT NULL,
    fiscal_year    smallint     NOT NULL,
    fiscal_period  smallint     NOT NULL,
    fiscal_week    smallint     NOT NULL
);
CREATE TABLE dw.dim_category (category_cd char(4) PRIMARY KEY, category_nm varchar(40) NOT NULL);
CREATE TABLE dw.dim_channel  (channel_cd  char(4) PRIMARY KEY, channel_nm  varchar(50) NOT NULL);
CREATE TABLE dw.dim_tender   (tender_cd   char(4) PRIMARY KEY, tender_nm   varchar(40) NOT NULL);

-- ---------------------------------------------------------------- fed by member registers
CREATE TABLE dw.dim_product (          -- shared by all members
    product_key    integer      PRIMARY KEY,          -- assigned by the loader
    gtin14         char(14),                          -- NULL only on product_key -1
    id_scope       char(3)      NOT NULL,             -- 'G', or the member_id for a number the member assigned itself
    product_desc   varchar(60)  NOT NULL,
    brand          varchar(40),
    size_qty       numeric(8,2),
    size_uom       varchar(6),
    sold_by        char(2),                           -- EA or LB
    category_cd    char(4)      NOT NULL REFERENCES dw.dim_category,   -- a feed proposes it on first load; the steward owns it afterwards
    created_dt     date         NOT NULL,
    UNIQUE (gtin14, id_scope)
);

CREATE TABLE dw.fact_ticket (          -- one row per completed sale or return
    ticket_nk         varchar(30)   PRIMARY KEY,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    sale_ts_local     timestamp     NOT NULL,
    register_nbr      smallint      NOT NULL,
    ticket_type_cd    char(4)       NOT NULL,         -- SALE or RTRN
    channel_cd        char(4)       NOT NULL REFERENCES dw.dim_channel,
    loyalty_hash      char(64),                       -- coded shopper value, see Member Data Rules section 4
    line_ct           smallint      NOT NULL,
    merch_net_amt     numeric(10,2) NOT NULL,         -- equals the sum of net_sales_amt on the ticket's lines
    nonmerch_amt      numeric(10,2) NOT NULL,         -- everything else the register collected or paid out on the ticket, before tax
    tax_amt           numeric(10,2) NOT NULL,         -- all sales tax on the ticket
    tender_total_amt  numeric(10,2) NOT NULL,
    source_system_cd  char(2)       NOT NULL,         -- TP, CS, RP, BL
    load_batch_id     integer       NOT NULL
);

CREATE TABLE dw.fact_sales_line (      -- one row per merchandise line
    ticket_nk         varchar(30)   NOT NULL REFERENCES dw.fact_ticket,
    line_nbr          smallint      NOT NULL,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    product_key       integer       NOT NULL REFERENCES dw.dim_product,
    unit_qty          numeric(9,2)  NOT NULL,
    weight_lb         numeric(9,2),                   -- required when the product is sold by LB
    gross_sales_amt   numeric(10,2) NOT NULL,
    retail_disc_amt   numeric(10,2) NOT NULL,         -- gross_sales_amt - retail_disc_amt = net_sales_amt
    net_sales_amt     numeric(10,2) NOT NULL,         -- Member Data Rules section 2
    mfr_coupon_amt    numeric(10,2),                  -- NULL when the feed cannot tell
    tax_amt           numeric(10,2),
    cost_amt          numeric(10,2),                  -- cost in effect on the sale date, extended
    promo_fl          char(1)       NOT NULL,         -- Y when sold for less than the everyday price
    source_system_cd  char(2)       NOT NULL,
    load_batch_id     integer       NOT NULL,
    PRIMARY KEY (ticket_nk, line_nbr)
);

CREATE TABLE dw.fact_tender (          -- one row per tender kept
    ticket_nk         varchar(30)   NOT NULL REFERENCES dw.fact_ticket,
    tender_seq        smallint      NOT NULL,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    tender_cd         char(4)       NOT NULL REFERENCES dw.dim_tender,
    tender_amt        numeric(10,2) NOT NULL,         -- what the store kept
    source_system_cd  char(2)       NOT NULL,
    load_batch_id     integer       NOT NULL,
    PRIMARY KEY (ticket_nk, tender_seq)
);

-- ---------------------------------------------------------------- marts, rebuilt weekly from dw
CREATE TABLE mart.category_week (      -- member reports
    fiscal_year       smallint      NOT NULL,
    fiscal_week       smallint      NOT NULL,
    store_nbr         char(4)       NOT NULL,
    category_cd       char(4)       NOT NULL,         -- 'ALL' = store total
    net_sales_amt     numeric(12,2) NOT NULL,
    gross_sales_amt   numeric(12,2) NOT NULL,
    retail_disc_amt   numeric(12,2) NOT NULL,
    mfr_coupon_amt    numeric(12,2),
    unit_qty          numeric(12,2) NOT NULL,
    weight_lb         numeric(12,2),
    basket_ct         integer       NOT NULL,         -- Member Data Rules section 2
    gross_margin_amt  numeric(12,2),                  -- net sales less cost
    PRIMARY KEY (fiscal_year, fiscal_week, store_nbr, category_cd)
);

CREATE TABLE mart.item_week (          -- shared with brokers: products under a common number only
    fiscal_year       smallint      NOT NULL,
    fiscal_week       smallint      NOT NULL,
    member_id         char(3)       NOT NULL,
    gtin14            char(14)      NOT NULL,
    product_desc      varchar(60)   NOT NULL,
    brand             varchar(40),
    category_cd       char(4)       NOT NULL,
    net_sales_amt     numeric(12,2) NOT NULL,
    mfr_coupon_amt    numeric(12,2),
    unit_qty          numeric(12,2) NOT NULL,
    avg_unit_price    numeric(9,4),                   -- net sales per unit for the week
    store_ct          smallint      NOT NULL,         -- stores selling
    PRIMARY KEY (fiscal_year, fiscal_week, member_id, gtin14)
);
```

## tkt.csv

[Open the file](inputs/tkt.csv) · CSV table, 208 KB

| site\_id | tkt\_id | reg\_no | tkt\_no | tkt\_type | tkt\_status | opened\_utc | closed\_utc | biz\_dt | cashier\_no | loyalty\_ref | order\_src | origin\_cd | orig\_tkt\_id | sub\_tot\_c | adj\_tot\_c |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GZLIN | 100001 | 3 | 1 | S | C | 2026-03-01T12:23:55Z | 2026-03-01T12:27:11Z | 2026-03-01 | 17 | 4145550100 | POS | N |   | 7041 | 995 |
| GZLIN | 100002 | 3 | 2 | S | C | 2026-03-01T12:53:14Z | 2026-03-01T12:55:07Z | 2026-03-01 | 23 | 9205550114 | POS | N |   | 5504 | 50 |
| GZLIN | 100003 | 3 | 3 | S | C | 2026-03-01T13:07:55Z | 2026-03-01T13:10:13Z | 2026-03-01 | 22 | 9205550183 | POS | N |   | 7784 | 1596 |
| GZLIN | 100004 | 3 | 4 | S | C | 2026-03-01T13:16:06Z | 2026-03-01T13:17:43Z | 2026-03-01 | 11 |   | POS | N |   | 6405 | 0 |
| GZLIN | 100005 | 3 | 5 | S | C | 2026-03-01T13:47:46Z | 2026-03-01T13:48:46Z | 2026-03-01 | 23 |   | POS | N |   | 2008 | 0 |
| GZLIN | 100006 | 3 | 6 | S | C | 2026-03-01T13:49:06Z | 2026-03-01T13:50:01Z | 2026-03-01 | 23 | GM004285 | POS | N |   | 23047 | 100 |
| GZLIN | 100007 | 3 | 7 | S | C | 2026-03-01T13:56:58Z | 2026-03-01T13:58:10Z | 2026-03-01 | 31 | 4145550155 | POS | N |   | 3869 | 150 |
| GZLIN | 100009 | 3 | 8 | S | C | 2026-03-01T14:01:15Z | 2026-03-01T14:03:19Z | 2026-03-01 | 11 |   | POS | N |   | 3151 | 150 |
| GZLIN | 100010 | 3 | 9 | S | C | 2026-03-01T14:11:40Z | 2026-03-01T14:13:28Z | 2026-03-01 | 22 |   | POS | N |   | 3395 | 80 |
| GZLIN | 100011 | 3 | 10 | S | C | 2026-03-01T14:13:56Z | 2026-03-01T14:14:57Z | 2026-03-01 | 31 | 4145550102 | POS | N |   | 3844 | 200 |
| GZLIN | 100013 | 3 | 11 | R | C | 2026-03-01T14:15:50Z | 2026-03-01T14:16:27Z | 2026-03-01 | 11 | 4145550142 | POS | N |   | 1048 | 0 |
| GZLIN | 100014 | 3 | 12 | S | C | 2026-03-01T14:30:36Z | 2026-03-01T14:32:19Z | 2026-03-01 | 14 |   | POS | N |   | 7488 | 200 |
| GZLIN | 100016 | 3 | 13 | S | C | 2026-03-01T15:02:16Z | 2026-03-01T15:03:53Z | 2026-03-01 | 23 |   | POS | N |   | 4956 | 0 |
| GZLIN | 100017 | 3 | 14 | S | C | 2026-03-01T15:23:17Z | 2026-03-01T15:24:10Z | 2026-03-01 | 17 | 9205550113 | POS | N |   | 549 | 0 |
| GZLIN | 100018 | 3 | 15 | S | C | 2026-03-01T15:30:19Z | 2026-03-01T15:32:00Z | 2026-03-01 | 23 | 4145550158 | POS | N |   | 4242 | 100 |
| GZLIN | 100020 | 3 | 16 | S | C | 2026-03-01T15:39:10Z | 2026-03-01T15:40:55Z | 2026-03-01 | 31 |   | POS | N |   | 5548 | 705 |
| GZLIN | 100021 | 3 | 17 | S | C | 2026-03-01T15:49:22Z | 2026-03-01T15:50:16Z | 2026-03-01 | 22 |   | POS | N |   | 2085 | 40 |
| GZLIN | 100022 | 3 | 18 | S | C | 2026-03-01T16:37:42Z | 2026-03-01T16:38:32Z | 2026-03-01 | 11 | GM002650 | POS | N |   | 428 | 0 |
| GZLIN | 100024 | 3 | 19 | S | C | 2026-03-01T16:49:44Z | 2026-03-01T16:50:29Z | 2026-03-01 | 14 |   | WEB | N |   | 2865 | 50 |
| GZLIN | 100025 | 3 | 20 | S | C | 2026-03-01T17:04:02Z | 2026-03-01T17:05:50Z | 2026-03-01 | 11 |   | POS | N |   | 2790 | 75 |
| GZLIN | 100027 | 3 | 21 | S | C | 2026-03-01T17:11:37Z | 2026-03-01T17:13:24Z | 2026-03-01 | 11 | 2625550172 | POS | N |   | 4372 | 240 |
| GZLIN | 100028 | 3 | 22 | S | C | 2026-03-01T17:13:14Z | 2026-03-01T17:15:35Z | 2026-03-01 | 14 | 2625550111 | POS | N |   | 10145 | 240 |
| GZLIN | 100029 | 3 | 23 | S | C | 2026-03-01T17:18:46Z | 2026-03-01T17:19:42Z | 2026-03-01 | 11 | 2625550132 | POS | N |   | 975 | 0 |
| GZLIN | 100030 | 3 | 24 | S | C | 2026-03-01T17:31:18Z | 2026-03-01T17:32:11Z | 2026-03-01 | 17 | 9205550157 | POS | N |   | 649 | 45 |
| GZLIN | 100032 | 3 | 25 | S | C | 2026-03-01T17:34:57Z | 2026-03-01T17:36:08Z | 2026-03-01 | 14 |   | POS | N |   | 957 | 160 |
| GZLIN | 100033 | 3 | 26 | S | C | 2026-03-01T17:41:16Z | 2026-03-01T17:41:50Z | 2026-03-01 | 17 | 9205550157 | POS | N |   | 139 | 0 |
| GZLIN | 100035 | 3 | 27 | S | C | 2026-03-01T17:56:40Z | 2026-03-01T17:58:11Z | 2026-03-01 | 22 | 9205550180 | POS | N |   | 4462 | 115 |
| GZLIN | 100037 | 3 | 28 | S | C | 2026-03-01T17:59:00Z | 2026-03-01T18:01:39Z | 2026-03-01 | 11 |   | POS | N |   | 9392 | 0 |
| GZLIN | 100038 | 3 | 29 | S | C | 2026-03-01T18:06:23Z | 2026-03-01T18:07:23Z | 2026-03-01 | 23 |   | POS | N |   | 4542 | 100 |
| GZLIN | 100040 | 3 | 30 | S | C | 2026-03-01T18:13:43Z | 2026-03-01T18:15:17Z | 2026-03-01 | 22 |   | POS | N |   | 5541 | 0 |
| GZLIN | 100041 | 3 | 31 | S | C | 2026-03-01T18:23:16Z | 2026-03-01T18:25:30Z | 2026-03-01 | 11 | GM006389 | POS | N |   | 3131 | 26 |
| GZLIN | 100042 | 3 | 32 | S | C | 2026-03-01T18:29:28Z | 2026-03-01T18:30:29Z | 2026-03-01 | 14 | 9205550125 | POS | N |   | 1401 | 278 |
| GZLIN | 100043 | 3 | 33 | S | C | 2026-03-01T18:32:12Z | 2026-03-01T18:33:13Z | 2026-03-01 | 22 |   | POS | N |   | 670 | 0 |
| GZLIN | 100045 | 3 | 34 | S | C | 2026-03-01T18:40:04Z | 2026-03-01T18:41:19Z | 2026-03-01 | 31 | 9205550113 | POS | N |   | 5551 | 585 |
| GZLIN | 100046 | 3 | 35 | S | C | 2026-03-01T18:39:46Z | 2026-03-01T18:41:44Z | 2026-03-01 | 23 |   | POS | N |   | 2520 | 448 |
| GZLIN | 100047 | 3 | 36 | S | C | 2026-03-01T18:40:22Z | 2026-03-01T18:41:58Z | 2026-03-01 | 22 |   | POS | N |   | 2946 | 0 |
| GZLIN | 100048 | 3 | 37 | S | C | 2026-03-01T18:51:36Z | 2026-03-01T18:52:37Z | 2026-03-01 | 22 |   | POS | N |   | 2615 | 100 |
| GZLIN | 100049 | 3 | 38 | S | C | 2026-03-01T19:05:04Z | 2026-03-01T19:06:52Z | 2026-03-01 | 11 | 4145550106 | POS | N |   | 8958 | 275 |
| GZLIN | 100050 | 3 | 39 | S | C | 2026-03-01T19:08:29Z | 2026-03-01T19:09:38Z | 2026-03-01 | 14 | 4145550160 | POS | N |   | 1452 | 0 |
| GZLIN | 100051 | 3 | 40 | S | C | 2026-03-01T19:18:31Z | 2026-03-01T19:20:40Z | 2026-03-01 | 17 | 9205550126 | POS | N |   | 6489 | 540 |
| GZLIN | 100052 | 3 | 41 | S | C | 2026-03-01T19:20:03Z | 2026-03-01T19:20:54Z | 2026-03-01 | 22 |   | POS | N |   | 1196 | 120 |
| GZLIN | 100054 | 3 | 42 | S | C | 2026-03-01T19:22:13Z | 2026-03-01T19:23:28Z | 2026-03-01 | 23 |   | POS | N |   | 4264 | 0 |
| GZLIN | 100055 | 3 | 43 | S | C | 2026-03-01T19:23:47Z | 2026-03-01T19:25:06Z | 2026-03-01 | 11 |   | POS | N |   | 4466 | 0 |
| GZLIN | 100056 | 3 | 44 | P | C | 2026-03-01T19:32:06Z | 2026-03-01T19:32:06Z | 2026-03-01 | 11 |   | POS | N | 100055 | 4466 | 0 |
| GZLIN | 100057 | 3 | 45 | S | C | 2026-03-01T19:37:43Z | 2026-03-01T19:39:02Z | 2026-03-01 | 23 | 2625550154 | POS | N |   | 1204 | 0 |
| GZLIN | 100058 | 3 | 46 | S | C | 2026-03-01T20:09:51Z | 2026-03-01T20:10:43Z | 2026-03-01 | 23 |   | POS | N |   | 139 | 0 |
| GZLIN | 100059 | 3 | 47 | S | C | 2026-03-01T20:09:57Z | 2026-03-01T20:11:06Z | 2026-03-01 | 14 |   | POS | N |   | 510 | 0 |
| GZLIN | 100060 | 3 | 48 | S | C | 2026-03-01T20:12:45Z | 2026-03-01T20:13:42Z | 2026-03-01 | 23 |   | POS | N |   | 3431 | 150 |
| GZLIN | 100061 | 3 | 49 | P | C | 2026-03-01T20:21:42Z | 2026-03-01T20:21:42Z | 2026-03-01 | 23 |   | POS | N | 100060 | 3431 | 150 |
| GZLIN | 100062 | 3 | 50 | R | C | 2026-03-01T20:18:13Z | 2026-03-01T20:18:56Z | 2026-03-01 | 31 | 2625550162 | POS | N |   | 1799 | 0 |
| GZLIN | 100063 | 3 | 51 | S | C | 2026-03-01T20:20:50Z | 2026-03-01T20:22:11Z | 2026-03-01 | 23 | 9205550192 | POS | N |   | 11342 | 1359 |
| GZLIN | 100064 | 3 | 52 | S | C | 2026-03-01T20:23:08Z | 2026-03-01T20:24:24Z | 2026-03-01 | 31 |   | POS | N |   | 3408 | 365 |
| GZLIN | 100065 | 3 | 53 | S | C | 2026-03-01T20:24:59Z | 2026-03-01T20:25:48Z | 2026-03-01 | 23 |   | POS | N |   | 322 | 0 |
| GZLIN | 100067 | 3 | 54 | S | C | 2026-03-01T20:42:57Z | 2026-03-01T20:44:53Z | 2026-03-01 | 11 | GM009162 | POS | N |   | 4627 | 100 |
| GZLIN | 100068 | 3 | 55 | S | H | 2026-03-01T20:50:59Z |   | 2026-03-01 | 31 | 9205550183 | POS | N |   | 5269 | 150 |
| GZLIN | 100069 | 3 | 56 | S | C | 2026-03-01T20:56:24Z | 2026-03-01T20:57:28Z | 2026-03-01 | 23 |   | POS | N |   | 1485 | 0 |
| GZLIN | 100070 | 3 | 57 | S | C | 2026-03-01T21:08:24Z | 2026-03-01T21:09:26Z | 2026-03-01 | 23 | 4145550190 | POS | N |   | 2924 | 0 |
| GZLIN | 100071 | 3 | 58 | S | C | 2026-03-01T21:13:07Z | 2026-03-01T21:14:52Z | 2026-03-01 | 17 | 4145550124 | POS | N |   | 10918 | 250 |
| GZLIN | 100072 | 3 | 59 | S | C | 2026-03-01T21:24:05Z | 2026-03-01T21:26:16Z | 2026-03-01 | 23 |   | POS | N |   | 5980 | 840 |

… (1,889 more rows and more columns in the original file)

## tkt\_adj.csv

[Open the file](inputs/tkt_adj.csv) · CSV table, 39 KB

| site\_id | tkt\_id | adj\_no | adj\_scope | ln\_no | mm\_grp | adj\_cd | amt\_c |
|---|---|---|---|---|---|---|---|
| GZLIN | 100001 | 1 | L | 3 |   | DGM | 270 |
| GZLIN | 100001 | 2 | L | 6 |   | VSD | 75 |
| GZLIN | 100001 | 3 | L | 10 |   | MCP | 150 |
| GZLIN | 100001 | 4 | T |   |   | FIV | 500 |
| GZLIN | 100002 | 1 | L | 3 |   | MCP | 50 |
| GZLIN | 100003 | 1 | L | 4 |   | VSD | 40 |
| GZLIN | 100003 | 2 | L | 10 |   | MKD | 207 |
| GZLIN | 100003 | 3 | L | 11 |   | MCP | 100 |
| GZLIN | 100003 | 4 | L | 12 |   | DGM | 75 |
| GZLIN | 100003 | 5 | L | 16 |   | MKD | 51 |
| GZLIN | 100003 | 6 | T |   |   | EMP | 1123 |
| GZLIN | 100006 | 1 | L | 3 |   | MCP | 100 |
| GZLIN | 100007 | 1 | G |   | 1 | MMX | 150 |
| GZLIN | 100009 | 1 | G |   | 1 | MMX | 150 |
| GZLIN | 100010 | 1 | L | 3 |   | VSD | 40 |
| GZLIN | 100010 | 2 | L | 6 |   | VSD | 40 |
| GZLIN | 100011 | 1 | L | 1 |   | DGM | 200 |
| GZLIN | 100014 | 1 | L | 9 |   | DGM | 200 |
| GZLIN | 100018 | 1 | L | 1 |   | ECP | 100 |
| GZLIN | 100020 | 1 | L | 1 |   | PRV | 55 |
| GZLIN | 100020 | 2 | L | 4 |   | VSD | 150 |
| GZLIN | 100020 | 3 | T |   |   | FIV | 500 |
| GZLIN | 100021 | 1 | L | 3 |   | VSD | 40 |
| GZLIN | 100024 | 1 | L | 1 |   | DGM | 50 |
| GZLIN | 100025 | 1 | L | 4 |   | VSD | 75 |
| GZLIN | 100027 | 1 | L | 1 |   | DGM | 200 |
| GZLIN | 100027 | 2 | L | 4 |   | VSD | 40 |
| GZLIN | 100028 | 1 | L | 4 |   | ECP | 100 |
| GZLIN | 100028 | 2 | L | 14 |   | VSD | 40 |
| GZLIN | 100028 | 3 | L | 19 |   | DGM | 100 |
| GZLIN | 100030 | 1 | L | 1 |   | PRV | 45 |
| GZLIN | 100032 | 1 | L | 3 |   | MCP | 160 |
| GZLIN | 100035 | 1 | L | 3 |   | VSD | 75 |
| GZLIN | 100035 | 2 | L | 5 |   | VSD | 40 |
| GZLIN | 100038 | 1 | L | 5 |   | DGM | 100 |
| GZLIN | 100041 | 1 | L | 1 |   | PRV | 26 |
| GZLIN | 100042 | 1 | L | 1 |   | VSD | 40 |
| GZLIN | 100042 | 2 | L | 2 |   | VSD | 40 |
| GZLIN | 100042 | 3 | T |   |   | EMP | 198 |
| GZLIN | 100045 | 1 | L | 1 |   | DGM | 150 |
| GZLIN | 100045 | 2 | L | 2 |   | ECP | 75 |
| GZLIN | 100045 | 3 | L | 3 |   | VSD | 160 |
| GZLIN | 100045 | 4 | G |   | 1 | MMX | 200 |
| GZLIN | 100046 | 1 | L | 1 |   | MKD | 448 |
| GZLIN | 100048 | 1 | L | 3 |   | ECP | 100 |
| GZLIN | 100049 | 1 | L | 7 |   | VSD | 75 |
| GZLIN | 100049 | 2 | G |   | 1 | MMX | 200 |
| GZLIN | 100051 | 1 | L | 2 |   | VSD | 40 |
| GZLIN | 100051 | 2 | T |   |   | FIV | 500 |
| GZLIN | 100052 | 1 | L | 1 |   | VSD | 120 |
| GZLIN | 100060 | 1 | L | 2 |   | VSD | 150 |
| GZLIN | 100061 | 1 | L | 2 |   | VSD | 150 |
| GZLIN | 100063 | 1 | L | 3 |   | MKD | 689 |
| GZLIN | 100063 | 2 | L | 5 |   | VSD | 75 |
| GZLIN | 100063 | 3 | L | 13 |   | DGM | 95 |
| GZLIN | 100063 | 4 | T |   |   | FIV | 500 |
| GZLIN | 100064 | 1 | L | 3 |   | VSD | 150 |
| GZLIN | 100064 | 2 | L | 3 |   | PRV | 75 |
| GZLIN | 100064 | 3 | L | 4 |   | VSD | 40 |

… (1,348 more rows in the original file)

## tkt\_line.csv

[Open the file](inputs/tkt_line.csv) · CSV table, 872 KB

| site\_id | tkt\_id | ln\_no | ln\_typ | item\_id | scan\_cd | ln\_desc | class\_cd | qty | net\_wt | unit\_pr\_c | reg\_pr\_c | ext\_c | tax\_c | tax\_incl\_fl | disc\_elig\_fl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GZLIN | 100001 | 1 | I | 1555 | 752876013676 | COD BRDED FRZ 24Z | 730 | 1 |   | 999 | 999 | 999 | 0 | N | Y |
| GZLIN | 100001 | 2 | I | 1251 | 884243021462 | TOMATE MOLIDO CONDIM 8Z | 510 | 1 |   | 89 | 89 | 89 | 0 | N | Y |
| GZLIN | 100001 | 3 | I | 1237 | 12502006763 | SLCD TURKEY 9Z | 240 | 1 |   | 549 | 549 | 549 | 0 | N | Y |
| GZLIN | 100001 | 4 | I | 1562 | 658919009807 | ALLPURP CLNR LAV 56Z | 820 | 1 |   | 449 | 449 | 449 | 33 | N | Y |
| GZLIN | 100001 | 5 | I | 1281 | 884243022131 | MOLE ROJO VASO 8Z | 510 | 1 |   | 449 | 449 | 449 | 0 | N | Y |
| GZLIN | 100001 | 6 | I | 1453 | 718273025759 | TORT CHIP REST 13Z | 570 | 1 |   | 349 | 349 | 349 | 0 | N | Y |
| GZLIN | 100001 | 7 | I | 1587 | 400000000381 | BOLILLO REBANADO P/CAPIROTADA | 870 | 1 |   | 349 | 349 | 349 | 0 | N | Y |
| GZLIN | 100001 | 8 | I | 1185 | 16730001903 | QUESO FRESCO RND 10Z | 420 | 1 |   | 449 | 479 | 449 | 0 | N | Y |
| GZLIN | 100001 | 9 | I | 1364 | 780638029337 | DICED TOM FIRE RST ORG 14Z | 520 | 2 |   | 279 | 279 | 558 | 0 | N | Y |
| GZLIN | 100001 | 10 | I | 1209 | 4127006068 | BUTTER UNSLT 1# | 440 | 4 |   | 499 | 499 | 1996 | 0 | N | Y |
| GZLIN | 100001 | 11 | I | 1508 | 6583630 | DIET COLA CAN 12Z | 640 | 1 |   | 129 | 129 | 129 | 9 | N | Y |
| GZLIN | 100001 | 12 | I | 1484 | 7503174617034 | REFRESCO TAMARINDO 1.5L | 610 | 1 |   | 249 | 249 | 249 | 18 | N | Y |
| GZLIN | 100001 | 13 | I | 1424 | 7153019132 | CHILI BEANS 15Z | 530 | 1 |   | 129 | 129 | 129 | 0 | N | Y |
| GZLIN | 100001 | 14 | I | 1196 | 4127006037 | YOG PEACH 5.3Z | 430 | 1 |   | 119 | 119 | 119 | 0 | N | Y |
| GZLIN | 100001 | 15 | I | 1511 | 75711238 | REFRESCO MANZANA VIDRIO 355ML | 640 | 1 |   | 179 | 179 | 179 | 13 | N | Y |
| GZLIN | 100002 | 1 | I | 1043 | 4705 | POBLANO | 140 | 1 | 283 | 249 | 249 | 705 | 0 | N | Y |
| GZLIN | 100002 | 2 | I | 1297 | 884243022636 | LECHE EVAPORADA LATA 12Z | 510 | 1 |   | 189 | 189 | 189 | 0 | N | Y |
| GZLIN | 100002 | 3 | I | 1410 | 45850023816 | TOOTHPASTE NO FLUOR 4Z | 520 | 1 |   | 599 | 649 | 599 | 47 | N | Y |
| GZLIN | 100002 | 4 | I | 1115 | 225024209622 | CHORIZO VERDE CASA | 230 | 1 |   | 649 | 649 | 962 | 0 | N | Y |
| GZLIN | 100002 | 5 | I | 1473 | 7153019736 | LG GRN RICE 10# | 595 | 2 |   | 899 | 899 | 1798 | 0 | N | Y |
| GZLIN | 100002 | 6 | I | 1102 | 225016204154 | PASTOR ADOBADO | 210 | 1 |   | 599 | 599 | 415 | 0 | N | Y |
| GZLIN | 100002 | 7 | I | 1250 | 884243021448 | MAIZ POZOLERO 110Z | 510 | 1 |   | 799 | 799 | 799 | 0 | N | Y |
| GZLIN | 100002 | 8 | I | 1619 | 400000000503 | ROUND UP FOOD PANTRY | 930 | 1 |   | 37 | 50 | 37 | 0 | N | N |
| GZLIN | 100003 | 1 | I | 1561 | 658919009753 | BLEACH 81Z | 820 | 2 |   | 499 | 499 | 998 | 67 | N | Y |
| GZLIN | 100003 | 2 | I | 1511 | 75711238 | REFRESCO MANZANA VIDRIO 355ML | 640 | 1 |   | 179 | 179 | 179 | 12 | N | Y |
| GZLIN | 100003 | 3 | I | 1119 | 225027609016 | MOJARRA ENTERA | 250 | 1 |   | 499 | 499 | 901 | 0 | N | Y |
| GZLIN | 100003 | 4 | I | 1240 |   | CHIPOTLE ADOBO 7Z | 510 | 1 |   | 189 | 189 | 189 | 0 | N | Y |
| GZLIN | 100003 | 5 | I | 1142 | 400000000251 | CONCHA SURTIDA C/U | 350 | 6 |   | 125 | 125 | 750 | 0 | N | Y |
| GZLIN | 100003 | 6 | I | 1168 | 4127005603 | WHOLE MLK GAL | 410 | 1 |   | 399 | 399 | 399 | 0 | N | Y |
| GZLIN | 100003 | 7 | I | 1510 | 75143596 | REFRESCO LIMON VIDRIO 355ML | 640 | 1 |   | 179 | 179 | 179 | 12 | N | Y |
| GZLIN | 100003 | 8 | I | 1097 | 225012609380 | PECHUGA DE POLLO S/H | 210 | 1 |   | 499 | 499 | 938 | 0 | N | Y |
| GZLIN | 100003 | 9 | I | 1447 | 788256021900 | SPAGHETTI 16Z | 560 | 1 |   | 159 | 159 | 159 | 0 | N | Y |
| GZLIN | 100003 | 10 | I | 1099 | 225014806893 | ALITAS DE POLLO | 210 | 1 |   | 399 | 399 | 689 | 0 | N | Y |
| GZLIN | 100003 | 11 | I | 1233 | 12502006626 | BRATWURST FRSH 5CT | 240 | 2 |   | 649 | 649 | 1298 | 0 | N | Y |
| GZLIN | 100003 | 12 | I | 1172 | 4127005856 | CHOC MLK QT | 410 | 1 |   | 229 | 229 | 229 | 0 | N | Y |
| GZLIN | 100003 | 13 | I | 1480 | 77795030123 | GINGER ALE 2L | 610 | 1 |   | 229 | 259 | 229 | 15 | N | Y |
| GZLIN | 100003 | 14 | I | 1465 | 646096015407 | GUMMY BEARS 5Z | 580 | 1 |   | 199 | 199 | 199 | 13 | N | Y |
| GZLIN | 100003 | 15 | I | 1508 | 6583630 | DIET COLA CAN 12Z | 640 | 1 |   | 129 | 129 | 129 | 9 | N | Y |
| GZLIN | 100003 | 16 | I | 1119 | 225027901707 | MOJARRA ENTERA | 250 | 1 |   | 499 | 499 | 170 | 0 | N | Y |
| GZLIN | 100003 | 17 | I | 1430 | 7153019231 | CHKN NOODLE SOUP 10Z | 530 | 1 |   | 149 | 199 | 149 | 0 | N | Y |
| GZLIN | 100004 | 1 | I | 1282 | 884243022155 | SALSA TAQUERA BOT 7Z | 510 | 2 |   | 229 | 299 | 458 | 0 | N | Y |
| GZLIN | 100004 | 2 | V | 1282 | 884243022155 | SALSA TAQUERA BOT 7Z | 510 | -2 |   | 229 | 299 | -458 | 0 | N | Y |
| GZLIN | 100004 | 3 | I | 1103 | 225017407011 | POLLO ASADO MARINADO | 210 | 1 |   | 549 | 549 | 701 | 0 | N | Y |
| GZLIN | 100004 | 4 | I | 1497 | 12576026001 | CRAN JCE CKTL 64Z | 620 | 1 |   | 379 | 379 | 379 | 0 | N | Y |
| GZLIN | 100004 | 5 | I | 1022 | 4093 | ONION YELLOW LG | 120 | 1 | 74 | 99 | 99 | 73 | 0 | N | Y |
| GZLIN | 100004 | 6 | I | 1368 | 780638029450 | TAHINI DRSG 8Z | 520 | 1 |   | 599 | 599 | 599 | 0 | N | Y |
| GZLIN | 100004 | 7 | I | 1220 | 12502006510 | GRND BEEF 90/10 1# BRK | 220 | 3 |   | 799 | 869 | 2397 | 0 | N | Y |
| GZLIN | 100004 | 8 | I | 1562 | 658919009807 | ALLPURP CLNR LAV 56Z | 820 | 1 |   | 449 | 449 | 449 | 35 | N | Y |
| GZLIN | 100004 | 9 | I | 1088 | 225006906792 | CHAMBARETE C/HUESO | 210 | 1 |   | 699 | 699 | 679 | 0 | N | Y |
| GZLIN | 100004 | 10 | I | 1150 | 11258002500 | WHT SANDWICH BRD 20Z | 360 | 1 |   | 329 | 329 | 329 | 0 | N | Y |
| GZLIN | 100004 | 11 | I | 1250 | 884243021448 | MAIZ POZOLERO 110Z | 510 | 1 |   | 799 | 799 | 799 | 0 | N | Y |
| GZLIN | 100005 | 1 | I | 1122 | 225030418094 | QUESO FRESCO RUEDA | 330 | 1 |   | 749 | 749 | 1809 | 0 | N | Y |
| GZLIN | 100005 | 2 | I | 1149 | 400000000329 | TRES LECHES SLICE | 350 | 1 |   | 449 | 449 | 449 | 0 | N | Y |
| GZLIN | 100005 | 3 | I | 1179 | 400000000350 | GLASS BTL DEP RTN | 410 | 1 |   | -250 | -250 | -250 | 0 | N | N |
| GZLIN | 100006 | 1 | I | 1147 | 400000000299 | OREJA C/U | 350 | 1 |   | 145 | 145 | 145 | 0 | N | Y |
| GZLIN | 100006 | 2 | I | 1043 | 4705 | POBLANO | 140 | 1 | 271 | 249 | 249 | 675 | 0 | N | Y |
| GZLIN | 100006 | 3 | I | 1603 | 8805635 | ENRGY SHOT BERRY 2Z | 880 | 1 |   | 329 | 329 | 329 | 26 | N | Y |
| GZLIN | 100006 | 4 | I | 1612 | 400000000404 | ENVIO DE DINERO | 910 | 1 |   | 20000 | 20000 | 20000 | 0 | N | N |
| GZLIN | 100006 | 5 | I | 1623 |   | OPEN MEAT | 990 | 1 |   | 1898 | 1898 | 1898 | 0 | N | Y |

… (10,984 more rows and more columns in the original file)

## tkt\_tender.csv

[Open the file](inputs/tkt_tender.csv) · CSV table, 59 KB

| site\_id | tkt\_id | tnd\_no | tnd\_cd | amt\_c | chg\_c | acct\_ref |
|---|---|---|---|---|---|---|
| GZLIN | 100001 | 1 | QC | 6119 | 0 |   |
| GZLIN | 100002 | 1 | CR | 5501 | 0 | xxxx3738 |
| GZLIN | 100003 | 1 | DB | 6316 | 0 | xxxx4001 |
| GZLIN | 100004 | 1 | CR | 2100 | 0 | xxxx2305 |
| GZLIN | 100004 | 2 | DB | 4340 | 0 | xxxx5291 |
| GZLIN | 100005 | 1 | QC | 2008 | 0 |   |
| GZLIN | 100006 | 1 | CR | 22973 | 0 | xxxx3158 |
| GZLIN | 100007 | 1 | CR | 3739 | 0 | xxxx9298 |
| GZLIN | 100009 | 1 | CA | 3014 | 0 |   |
| GZLIN | 100010 | 1 | DB | 1100 | 0 | xxxx5283 |
| GZLIN | 100010 | 2 | CR | 2263 | 0 | xxxx7507 |
| GZLIN | 100011 | 1 | CR | 3656 | 0 | xxxx5204 |
| GZLIN | 100013 | 1 | CR | 1048 | 0 | xxxx5302 |
| GZLIN | 100014 | 1 | DB | 7379 | 0 | xxxx1650 |
| GZLIN | 100016 | 1 | CA | 6000 | 903 |   |
| GZLIN | 100017 | 1 | CR | 549 | 0 | xxxx6936 |
| GZLIN | 100018 | 1 | DB | 4264 | 0 | xxxx6307 |
| GZLIN | 100020 | 1 | QC | 5122 | 0 |   |
| GZLIN | 100021 | 1 | QF | 2045 | 0 | xxxx7632 |
| GZLIN | 100022 | 1 | DB | 428 | 0 | xxxx5736 |
| GZLIN | 100024 | 1 | WI | 2815 | 0 |   |
| GZLIN | 100025 | 1 | CA | 4000 | 1261 |   |
| GZLIN | 100027 | 1 | DB | 4210 | 0 | xxxx0704 |
| GZLIN | 100028 | 1 | CR | 9960 | 0 | xxxx3429 |
| GZLIN | 100029 | 1 | CR | 1023 | 0 | xxxx5335 |
| GZLIN | 100030 | 1 | CR | 604 | 0 | xxxx0266 |
| GZLIN | 100032 | 1 | CA | 797 | 0 |   |
| GZLIN | 100033 | 1 | DB | 139 | 0 | xxxx0136 |
| GZLIN | 100035 | 1 | CR | 4528 | 0 | xxxx4705 |
| GZLIN | 100037 | 1 | DB | 9471 | 0 | xxxx4220 |
| GZLIN | 100038 | 1 | DB | 4742 | 0 | xxxx0985 |
| GZLIN | 100040 | 1 | DB | 5773 | 0 | xxxx4601 |
| GZLIN | 100041 | 1 | DB | 3219 | 0 | xxxx5144 |
| GZLIN | 100042 | 1 | CA | 2000 | 877 |   |
| GZLIN | 100043 | 1 | QF | 670 | 0 | xxxx0589 |
| GZLIN | 100045 | 1 | HC | 5249 | 0 | HC-038 |
| GZLIN | 100046 | 1 | CR | 2110 | 0 | xxxx6168 |
| GZLIN | 100047 | 1 | GC | 2965 | 0 | GC0915370 |
| GZLIN | 100048 | 1 | CR | 2531 | 0 | xxxx3187 |
| GZLIN | 100049 | 1 | DB | 8983 | 0 | xxxx1561 |
| GZLIN | 100050 | 1 | DB | 1472 | 0 | xxxx8967 |
| GZLIN | 100051 | 1 | DB | 6037 | 0 | xxxx0314 |
| GZLIN | 100052 | 1 | DB | 1126 | 0 | xxxx7323 |
| GZLIN | 100054 | 1 | DB | 4461 | 0 | xxxx0349 |
| GZLIN | 100055 | 1 | HC | 4498 | 0 | HC-022 |
| GZLIN | 100056 | 1 | HC | 4498 | 0 | HC-022 |
| GZLIN | 100057 | 1 | CA | 1228 | 0 |   |
| GZLIN | 100058 | 1 | QC | 139 | 0 |   |
| GZLIN | 100059 | 1 | CR | 510 | 0 | xxxx8579 |
| GZLIN | 100060 | 1 | DB | 3358 | 0 | xxxx1635 |
| GZLIN | 100061 | 1 | DB | 3358 | 0 | xxxx1635 |
| GZLIN | 100062 | 1 | CA | 1941 | 0 |   |
| GZLIN | 100063 | 1 | DB | 10464 | 0 | xxxx7353 |
| GZLIN | 100064 | 1 | CR | 1000 | 0 | xxxx1857 |
| GZLIN | 100064 | 2 | CA | 2122 | 0 |   |
| GZLIN | 100065 | 1 | CA | 500 | 178 |   |
| GZLIN | 100067 | 1 | CR | 4527 | 0 | xxxx4323 |
| GZLIN | 100069 | 1 | DB | 1485 | 0 | xxxx5045 |
| GZLIN | 100070 | 1 | CR | 2924 | 0 | xxxx4711 |

… (1,925 more rows in the original file)
