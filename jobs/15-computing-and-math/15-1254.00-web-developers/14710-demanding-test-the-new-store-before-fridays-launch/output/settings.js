/*
 * settings.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * The switches and values the shop can change without a code release.
 */
var SETTINGS = {

  env: 'production',               // was 'staging'. Live from Friday June 26, 2026
  orderUrl: '/api/orders',

  features: {
    tradePricing:  true,
    caseBreaks:    true,
    heatPromo:     true,
    routeDelivery: true,
    savedCart:     true,
    fitFinder2:    false,          // OFF: shows side draft parts for down draft coolers. Customers pick from the list
    lineTax:       false           // OFF: it leaves the sales tax off Texas delivery and UPS charges
  },

  trade: {
    // categories that get the account's tier discount
    // 'pads' and 'treatment' are out until cart.js stops taking the tier off the case price.
    // Put them back when Dylan has fixed that.
    categories: ['media', 'pumps', 'motors', 'belts', 'valves', 'controls', 'covers']
  },

  promo: {
    code: 'BEATHEAT',
    percent: 10,
    categories: ['pumps', 'motors'],
    start: '2026-06-26T00:00:00-06:00',
    end: '2026-07-05T23:59:59-06:00',   // needs the time. The date alone stops the code at 6 pm on July 4
    headline: 'Beat the Heat: 10% off every pump and motor with code BEATHEAT',
    showBanner: false              // OFF: on phones it sits on top of the Place order button. The code still works
  },

  delivery: {
    // The site's clock is an hour behind El Paso until November 1, so 11 here is noon and 9 is 10 am.
    // Put back 12 and 10 when Dylan fixes the clock, or on November 1, whichever is first.
    cutoffHour: 11,                // Monday to Friday, 24-hour
    cutoffHourSat: 9,
    cutoffText: 'Order by noon Monday to Friday, or 10 am Saturday, for delivery the same day.',
    closedDates: ['2026-01-01', '2026-05-25', '2026-07-04', '2026-09-07', '2026-11-26', '2026-12-25'],
    freeOver: 250,
    flatRate: 15,                  // used when routeDelivery is off
    zones: [
      { name: 'Zone 1', fee: 12, zips: ['79901', '79902', '79903', '79904', '79905', '79912', '79915', '79922', '79924', '79925', '79930', '79932', '79934', '79935'] },
      { name: 'Zone 2', fee: 18, zips: ['79907', '79927', '79928', '79936', '79938', '79835'] },
      { name: 'Zone 3', fee: 28, zips: ['79821', '79836', '79838', '79849'] }
    ]
  },

  ups: {
    brackets: [
      { upTo: 2,  rate: 10.95 },
      { upTo: 5,  rate: 13.60 },
      { upTo: 10, rate: 17.25 },
      { upTo: 20, rate: 23.90 },
      { upTo: 40, rate: 34.75 },
      { upTo: 70, rate: 49.50 }
    ],
    perLbOver: 0.82
  },

  tax: { TX: 0.0825 },

  cart: {
    storageKey: 'hueco_cart_v4'    // new name on purpose. Carts under the old name bring their old prices along
  }
};

if (typeof module === 'object' && module.exports) module.exports = SETTINGS;
