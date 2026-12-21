# Hueco Cooler Supply web store 4.0.0-rc3

Dylan Garza, June 19, 2026. Replaces 3.9.1, which is what customers are using now.

Open `site/index.html` in a browser. It runs from the folder, nothing to install. `cart.js` also loads in Node if you want to push a lot of orders through it. The order service uses the same `cart.js`, so the price in the cart is the price that gets charged.

## 1. What's new

| Switch in settings.js | On | Off |
|---|---|---|
| `tradePricing` | Account number in the cart gives tier A, B or C pricing on the departments in `trade.categories` | Everyone pays list, as today |
| `caseBreaks` | Case price once a line hits the case quantity. 3.9.1 already does this, it is only a switch now | Single price at any quantity |
| `heatPromo` | BEATHEAT code and banner between `promo.start` and `promo.end` | No code, no banner |
| `routeDelivery` | Zone fees, free delivery, and a delivery day shown in the cart | Flat $15 and "we'll call you", as today |
| `savedCart` | Carts stay put between visits, and carts left on the 3.9.1 site carry over | Cart starts empty each visit |
| `fitFinder2` | Type any version of the model number, with or without dashes and letters | Pick the model from a list, as today |
| `lineTax` | Sales tax worked out line by line, which Dana's register import wants | Sales tax on the whole order, as today |

Also in this release:

- New prices for June 26 in `catalog.js`. 3.9.1 can't take them. Its price file is built into the old program.
- `lineTax` also fixes the tax on freight. The old site has been adding sales tax to delivery and UPS charges. With the switch on, tax is on the parts only.
- New layout for phones. The banner sits at the bottom of the screen there so it doesn't push the parts down.

## 2. Carts from the old site

3.9.1 keeps the cart in the browser's local storage under `hueco_cart`. They never expire. One looks like this:

```
{"items":[{"sku":"MO-34S2","n":1,"price":154.95},{"sku":"AP-3440","n":4,"price":8.69}],"saved":"2026-06-14T19:22:08Z"}
```

4.0 uses the name in `cart.storageKey` and saves in its own format.

## 3. Trying it out

- In staging you can set the site's clock: `index.html?asof=2026-06-29T09:15:00-06:00`.
- Trade accounts in `catalog.js` are the real ones. Orders go to a test queue (`TEST_QUEUE` in the browser console) and nobody is charged.

What I ran:

| Piece | Date | Result |
|---|---|---|
| Delivery day | Feb 12 | 11:55 am says today, 12:05 pm says tomorrow. Saturday 9:55 and 10:05 the same way |
| Case price | Apr 8 | 24 pads at case price, 11 at list |
| Trade pricing | May 20 | TR-104 with one motor, TR-118 with two pumps |
| Saved carts | May 27 | 3.9.1 cart comes back with the same parts and the same total |
| BEATHEAT | Jun 3 | Accepted June 28, refused July 10, refused with a trade account |
| Fit finder | Jun 10 | MB-4000S, av55s and LL 6000 S all found |
| Phone layout | Jun 12 | Shop and finder on my phone, before the banner went in |

## 4. Going live

Everything except `settings.js` and `catalog.js` is already on the server. At 6 am Friday, Curtis copies those two files up and the new site takes over. Set `env` to `'production'` first. While it says staging, the site tells search engines to stay away and orders go to the test queue.

The server only accepts the other files from my deploy, so a changed `cart.js`, `app.js`, `index.html` or `styles.css` won't load. I'm back July 1 and can ship fixes from then.
