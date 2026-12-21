/*
 * settings.js  -  Hueco Cooler Supply web store 4.0.0-rc3
 * The switches and values the shop can change without a code release.
 */
var SETTINGS = {

  env: 'staging',                  // 'staging' or 'production', see release notes section 4
  orderUrl: '/api/orders',

  features: {
    tradePricing:  true,
    caseBreaks:    true,
    heatPromo:     true,
    routeDelivery: true,
    savedCart:     true,
    fitFinder2:    true,
    lineTax:       true
  },

  trade: {
    // categories that get the account's tier discount
    categories: ['pads', 'media', 'pumps', 'motors', 'belts', 'valves', 'controls', 'treatment', 'covers']
  },

  promo: {
    code: 'BEATHEAT',
    percent: 10,
    categories: ['pumps', 'motors'],
    start: '2026-06-26',
    end: '2026-07-05',
    headline: 'Beat the Heat: 10% off every pump and motor with code BEATHEAT',
    showBanner: true
  },

  delivery: {
    cutoffHour: 12,                // Monday to Friday, 24-hour
    cutoffHourSat: 10,
    cutoffText: 'Order by noon Monday to Friday, or 10 am Saturday, for delivery the same day.',
    closedDates: ['2026-01-01', '2026-05-25', '2026-07-03', '2026-09-07', '2026-11-26', '2026-12-25'],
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
    storageKey: 'hueco_cart'
  }
};

if (typeof module === 'object' && module.exports) module.exports = SETTINGS;
