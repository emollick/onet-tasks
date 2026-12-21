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
| TEST10 | 10% | $250.00 | never |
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
