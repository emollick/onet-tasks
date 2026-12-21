/* Beargrass Supply Company | Will Call data and order service, preview copy

   GENERATED FILE. The nightly ERP export rewrites this file at 2:15 AM.
   Anything typed in here by hand is gone the next morning.

   WC_DATA   account, branches, items, stock  (export of Mon 2026-08-10)
   WC_API.placeOrder(order) returns a Promise

   order      account      string
              branchId     string, 3 letters
              pickupDate   string, YYYY-MM-DD
              pickupTime   string, HH:MM, 24 hour
              lines        [{ item: string, qty: number }]
              contactName  string
              mobile       string, 10 digits
              email        string, may be empty
              poNumber     string, up to 22 characters, may be empty
              jobName      string, may be empty
              pickupBy     string, may be empty
              textReady    true or false

   result     orderNumber  string, such as WC-618801
              branchId, pickupDate, pickupTime   same as sent

   The preview service below takes about 2.5 seconds to answer, as the live
   one does, and writes each order it receives to the browser console. */

window.WC_DATA = {
  account: { number: "99001", name: "Web Preview Account", homeBranch: "PRE", taxExempt: false },

  openOrder: [
    { item: "101204", qty: 10 },
    { item: "104475", qty: 2 },
    { item: "330210", qty: 1 }
  ],

  branches: [
    {"id": "PRE", "name": "Preston Highway", "address": "4820 Preston Hwy, Louisville, KY 40213", "phone": "502-555-0110", "hours": {"weekday": ["06:30", "17:00"], "saturday": ["07:30", "12:00"]}, "taxRate": 0.06},
    {"id": "BLU", "name": "Bluegrass Parkway", "address": "11405 Bluegrass Pkwy, Louisville, KY 40299", "phone": "502-555-0112", "hours": {"weekday": ["06:30", "17:00"], "saturday": ["07:30", "12:00"]}, "taxRate": 0.06},
    {"id": "DIX", "name": "Dixie Highway", "address": "7714 Dixie Hwy, Louisville, KY 40258", "phone": "502-555-0114", "hours": {"weekday": ["07:00", "17:00"], "saturday": null}, "taxRate": 0.06},
    {"id": "LOG", "name": "Logan Street", "address": "1146 Logan St, Louisville, KY 40204", "phone": "502-555-0116", "hours": {"weekday": ["07:00", "16:30"], "saturday": null}, "taxRate": 0.06},
    {"id": "SHP", "name": "Shepherdsville", "address": "395 Adam Shepherd Pkwy, Shepherdsville, KY 40165", "phone": "502-555-0118", "hours": {"weekday": ["07:00", "16:30"], "saturday": null}, "taxRate": 0.06},
    {"id": "ETN", "name": "Elizabethtown", "address": "2210 N Dixie Hwy, Elizabethtown, KY 42701", "phone": "270-555-0120", "hours": {"weekday": ["07:00", "17:00"], "saturday": ["08:00", "12:00"]}, "taxRate": 0.06},
    {"id": "FKT", "name": "Frankfort", "address": "88 Industry Rd, Frankfort, KY 40601", "phone": "502-555-0122", "hours": {"weekday": ["07:00", "16:30"], "saturday": null}, "taxRate": 0.06},
    {"id": "LEX", "name": "Lexington", "address": "1931 Old Frankfort Cir, Lexington, KY 40510", "phone": "859-555-0124", "hours": {"weekday": ["06:30", "17:00"], "saturday": ["07:30", "12:00"]}, "taxRate": 0.06},
    {"id": "CLK", "name": "Clarksville", "address": "610 Eastern Blvd, Clarksville, IN 47129", "phone": "812-555-0126", "hours": {"weekday": ["07:00", "17:00"], "saturday": null}, "taxRate": 0.07},
    {"id": "NAL", "name": "New Albany", "address": "3527 Grant Line Rd, New Albany, IN 47150", "phone": "812-555-0128", "hours": {"weekday": ["07:00", "17:00"], "saturday": ["08:00", "12:00"]}, "taxRate": 0.07}
  ],

  items: {
    "101204": {"desc": "Copper 90 elbow, 3/4 in. CxC", "unit": "EA", "price": 2.86, "mfr": "W-02036"},
    "101198": {"desc": "Copper 90 elbow, 1/2 in. CxC", "unit": "EA", "price": 1.34, "mfr": "W-02028"},
    "101310": {"desc": "Copper tee, 3/4 in. CxCxC", "unit": "EA", "price": 5.12, "mfr": "W-04040"},
    "104475": {"desc": "Ball valve, 3/4 in. sweat, full port, lead free", "unit": "EA", "price": 18.95, "mfr": "BV-34S-LF"},
    "118830": {"desc": "PVC trap, 1-1/2 in. P-trap with union, Sch 40", "unit": "EA", "price": 6.48, "mfr": "P706-15"},
    "118902": {"desc": "PVC pipe, 2 in. x 10 ft, Sch 40 DWV", "unit": "EA", "price": 17.20, "mfr": "DWV-0210"},
    "142016": {"desc": "Wax ring with flange, 3 in. / 4 in.", "unit": "EA", "price": 4.35, "mfr": "WR-31194"},
    "220415": {"desc": "Pleated filter, 16x20x1 MERV 8, case of 12", "unit": "CS", "price": 58.80, "mfr": "PF8-16201"},
    "220418": {"desc": "Pleated filter, 16x20x1 MERV 8, case of 12", "unit": "CS", "price": 62.40, "mfr": "PF8-16251"},
    "220431": {"desc": "Pleated filter, 20x25x1 MERV 8, case of 12", "unit": "CS", "price": 69.60, "mfr": "PF8-20251"},
    "330127": {"desc": "Contactor, 2 pole 30A, 24V coil", "unit": "EA", "price": 21.35, "mfr": ""},
    "330210": {"desc": "Run capacitor, dual, 45/5 MFD 440V round", "unit": "EA", "price": 14.20, "mfr": "CD45-5R"},
    "330455": {"desc": "Condensate pump, 115V, 15 ft lift", "unit": "EA", "price": 64.75, "mfr": "CP-15UL"},
    "410062": {"desc": "Water heater, 50 gal natural gas, 40K BTU, short", "unit": "EA", "price": 689.00, "mfr": "NG50-40S"},
    "410088": {"desc": "Thermal expansion tank, 2 gal, 3/4 in. MIP", "unit": "EA", "price": 46.10, "mfr": "XT-2G"},
    "455120": {"desc": "Refrigerant line set, 3/8 x 3/4 x 1/2 in. insul., 50 ft", "unit": "EA", "price": 198.50, "mfr": "LS3834-50"}
  },

  stock: {
    PRE: {"101204": 86, "101198": 36, "101310": 87, "104475": 31, "118830": 40, "118902": 0, "142016": 33, "220415": 10, "220418": 11, "220431": 0, "330127": 30, "330210": 22, "330455": 8, "410062": 2, "410088": 13, "455120": 1},
    BLU: {"101204": 80, "101198": 48, "101310": 22, "104475": 20, "118830": 0, "118902": 0, "142016": 0, "220415": 5, "220418": 21, "220431": 0, "330127": 18, "330210": 19, "330455": 17, "410062": 1, "410088": 22, "455120": 6},
    DIX: {"101204": 88, "101198": 37, "101310": 66, "104475": 35, "118830": 36, "118902": 31, "142016": 0, "220415": 7, "220418": 0, "220431": 9, "330127": 0, "330210": 13, "330455": 13, "410062": 6, "410088": 17, "455120": 5},
    LOG: {"101204": 66, "101198": 0, "101310": 0, "104475": 17, "118830": 54, "118902": 7, "142016": 69, "220415": 0, "220418": 16, "220431": 12, "330127": 10, "330210": 0, "330455": 6, "410062": 9, "410088": 6, "455120": 5},
    SHP: {"101204": 99, "101198": 99, "101310": 24, "104475": 30, "118830": 48, "118902": 11, "142016": 106, "220415": 6, "220418": 0, "220431": 12, "330127": 6, "330210": 39, "330455": 24, "410062": 4, "410088": 0, "455120": 0},
    ETN: {"101204": 110, "101198": 115, "101310": 49, "104475": 0, "118830": 60, "118902": 17, "142016": 77, "220415": 13, "220418": 9, "220431": 13, "330127": 27, "330210": 12, "330455": 10, "410062": 4, "410088": 16, "455120": 0},
    FKT: {"101204": 61, "101198": 50, "101310": 42, "104475": 37, "118830": 46, "118902": 0, "142016": 110, "220415": 21, "220418": 10, "220431": 21, "330127": 0, "330210": 0, "330455": 23, "410062": 5, "410088": 12, "455120": 0},
    LEX: {"101204": 50, "101198": 0, "101310": 96, "104475": 6, "118830": 116, "118902": 8, "142016": 24, "220415": 0, "220418": 5, "220431": 16, "330127": 23, "330210": 22, "330455": 0, "410062": 7, "410088": 20, "455120": 5},
    CLK: {"101204": 105, "101198": 0, "101310": 103, "104475": 0, "118830": 107, "118902": 22, "142016": 61, "220415": 22, "220418": 10, "220431": 17, "330127": 14, "330210": 21, "330455": 5, "410062": 0, "410088": 14, "455120": 2},
    NAL: {"101204": 91, "101198": 55, "101310": 89, "104475": 22, "118830": 67, "118902": 6, "142016": 116, "220415": 9, "220418": 6, "220431": 24, "330127": 17, "330210": 0, "330455": 24, "410062": 3, "410088": 0, "455120": 7}
  }
};

window.WC_API = (function () {
  var next = 618801;
  return {
    placeOrder: function (order) {
      var no = 'WC-' + next++;
      console.log('Order received', no, JSON.stringify(order));
      return new Promise(function (resolve) {
        setTimeout(function () {
          resolve({ orderNumber: no, branchId: order.branchId, pickupDate: order.pickupDate, pickupTime: order.pickupTime });
        }, 2500);
      });
    }
  };
})();
