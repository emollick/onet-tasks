# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## will-call-data.js

[Open the file](output/will-call-data.js) · JavaScript code, 8 KB

```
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
```

## will-call-problem-log.xlsx

[Open the file](output/will-call-problem-log.xlsx) · Excel workbook, 16 KB

**Sheet: Log**

| Will Call page: problems and feedback |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Page release 4.3.0 (June 30, 2026). Log runs through Friday, August 7, 2026. WCF-129 to WCF-132 are from the counter sessions of July 29-30. "Fixed" means corrected in page release 4.3.1, set for Thursday, August 13, 2026 at 6 AM. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Date | Came in by | Account | Who | Device | What they told us | Status | Severity | Same as | Owner | What was changed, or what the owner needs to do |
| WCF-101 | 2026-06-09 | Web form | 38812 Germantown Heating | Owner | iPhone, Safari | I hit the three lines for the menu and nothing happens. | Closed | 3 |   | Web Design | Already corrected. The menu button not firing on iPhone Safari was fixed in release 4.2.1 on June 23, two weeks after this report (June 9). Checked again at phone width in 4.3.0 and in the new files and the menu opens. No later report on the log. Nothing left to do. |
| WCF-102 | 2026-07-06 | Web form | 41876 Okolona Plumbing &amp; Drain | Owner | Android phone, Chrome | Can't change how many I want on my phone. I get the item number and the description and then it just stops at the edge, and it won't scroll over. | Fixed | 2 |   | Web Design | Cause: the order table was wider than a phone and the page cut off whatever did not fit, with no way to scroll to it. On phones each item is now its own block showing description, item number, unit, branch stock, price, quantity, line total and the remove X. Nothing runs off the edge at 360 pixels … |
| WCF-103 | 2026-07-07 | Email | 40718 Ironwood Mechanical | Purchasing | Windows, Edge | 330127 contactor is \$21.35 on the will call page this morning. Our price is \$17.90, quote Q-26-1184 dated 6/22. Counter charged us the right price last week. | Referred | 1 |   | Pricing | Sandra Gilbert: please correct the will call price of item 330127 (contactor, 2 pole 30A, 24V coil) for account 40718 Ironwood Mechanical.<br>Shown on the page: \$21.35, seen the morning of July 7, 2026.<br>Expected: \$17.90, quote Q-26-1184 dated 6/22. The counter charged the right price the week … |
| WCF-104 | 2026-07-08 | Inside Sales | 43355 Fern Creek Plumbing | Office manager | Windows, Chrome | Their POs have letters in them. PO box won't take FC-2291, so she put 2291 and now the invoice doesn't match her books. | Fixed | 1 |   | Web Design | Cause: the PO box was set up as a number box, so letters could not be typed. It now takes letters, numbers and dashes, up to the 22 characters the order service allows, with a message if it is longer. Tested with FC-2291: the order goes out with PO FC-2291. See WCF-128 for the lost zeros, which had … |
| WCF-105 | 2026-07-09 | Counter, Preston | 39460 Schnitzelburg Drain Service | Owner | iPhone, Safari | Customer at the counter says Place order "does nothing." Stood there with him. He had left his name blank and that box goes red way up the page. No message anywhere. | Fixed | 2 |   | Web Design | Cause: when a required box was blank the page stopped the order but only turned that box red, often out of sight. Now a message next to the Place order button says the order was not placed and names what is missing, the page moves to the first box that needs attention, and each box has its own … |
| WCF-106 | 2026-07-10 | Web form | 42207 Lyndon Air &amp; Heat | Service tech | iPhone, Safari | Says Invalid input when I scroll back up. Took me ten minutes to work out it meant my phone number. I typed 502-555-0147, which is my number. | Fixed | 2 |   | Web Design | Cause: the mobile box took exactly 10 digits and nothing else, and the message did not say which box was wrong. It now takes dashes, dots, spaces, parentheses and a leading 1, and the page still sends the order service 10 digits. Tested with 502-555-0147. If a number really is short or too long, … |
| WCF-107 | 2026-07-13 | Email | 52290 Jefferson Trace School District, Facilities | Accounts payable | Windows, Chrome | We are tax exempt and the certificate has been on file with you since 2019. Will call order WC-618090, placed this morning, shows 6% tax, \$31.14 on \$519.00. We can't pay tax. | Referred | 1 |   | Credit and Tax | Deepa Henry: please check the tax status of account 52290, Jefferson Trace School District, Facilities, and credit the tax.<br>Order: WC-618090, placed the morning of July 13, 2026.<br>Tax charged: \$31.14 (6% on \$519.00).<br>Why exempt: school district. They say their certificate has been on file … |
| WCF-108 | 2026-07-14 | Web form | 44019 Valley Station Plumbing | Owner | Android phone, Chrome | Drove to Dixie Hwy at 4:40 today for WC-618102 and the door was locked. Sign says you close at 4:30 since June 1. Your page says 5. | Referred | 1 |   | Branch Operations | Floyd Watkins: please correct the Dixie Highway (DIX) weekday closing time in the branch master from 5:00 PM to 4:30 PM, if the sign on the door is right.<br>What happened: 44019 Valley Station Plumbing drove there for WC-618102 on Tuesday, July 14, 2026 at 4:40 PM and the door was locked. The sign … |
| WCF-109 | 2026-07-14 | Web form | 40933 Highview Comfort Air | Service tech | iPhone, Safari | No way to take an item off the order from my phone. There's an X on the office computer. Sent a screenshot. | Duplicate | 2 | WCF-102 | Web Design | Same cause as WCF-102. The screenshot shows the order table cut off at the Unit column. The X to remove an item was there but past the edge of the screen. It now shows at the top right of each item on a phone, 44 by 44 pixels. |
| WCF-110 | 2026-07-15 | Counter, New Albany | 46120 Floyds Knobs Mechanical | Service tech | Not known | He picked Saturday 7/18 at 2:00 PM for pickup and the page took it. We close at noon on Saturdays. Called him and moved it to Friday. | Fixed | 1 |   | Web Design | Cause: the page offered every time from 7:00 AM to 5:30 PM on any day at any branch. It now offers only times the chosen branch can serve on the chosen day: from opening to 30 minutes before closing. New Albany on a Saturday now runs 8:00 AM to 11:30 AM. Days the branch is closed are turned down … |
| WCF-111 | 2026-07-16 | Email | 45581 Crescent Hill Property Care | Office manager | Windows, Firefox | I use the keyboard instead of a mouse because of a shoulder injury. When I tab through the will call page I can't tell where I am. Nothing lights up. | Fixed | 2 |   | Web Design | Cause: the style sheet switched off the outline that shows where you are. Every link, box and button now gets a clear ring when reached by keyboard: navy on the page, white on the dark header. Also fixed: changing a quantity with the keyboard used to lose your place in the table. It now stays put. |
| WCF-112 | 2026-07-17 | Web form | 42207 Lyndon Air &amp; Heat | Dispatcher | iPhone, Safari | WC-618204 was ready at 9:10 this morning per the counter. I had the text box checked. The text came at 1:47 PM and my guy had sat there since 11. | Referred | 2 |   | Commerce Applications | Tunde Ray: please find out why this ready text went out more than four and a half hours late.<br>Account: 42207 Lyndon Air &amp; Heat. Order: WC-618204. Device: iPhone, Safari.<br>Friday, July 17, 2026: ready at 9:10 AM per the counter, text arrived at 1:47 PM, and their tech had been waiting at … |
| WCF-113 | 2026-07-20 | Counter, Clarksville | 46377 Sunny Side Heating | Counter sales | Counter PC, Chrome | Put the customer's details in first, then started scanning part tags into the item box with the Bluetooth scanner. On the first scan the order went through with only what was already on it. Scanner sends an Enter after each code. Typing it and hitting Enter does the same. | Fixed | 1 |   | Web Design | Cause: pressing Enter in any box on the form placed the order. Enter in the item box or the quantity box next to it now adds the item and puts the cursor back, ready for the next scan. Enter in a line's quantity sets that quantity. Enter in the other boxes does nothing. Only the Place order button … |
| WCF-114 | 2026-07-21 | Web form | 45902 Iroquois Apartments | Maintenance lead | Android phone, Chrome | 220418 says 16x20x1 filter. The box I picked up is 16x25x1, and it's printed PF8-16251 on the side. Second time this has happened. | Referred | 1 |   | Product Data | Evelyn Ramos: please correct the description of item 220418.<br>Page shows: Pleated filter, 16x20x1 MERV 8, case of 12.<br>Should show: Pleated filter, 16x25x1 MERV 8, case of 12.<br>How we know: 45902 Iroquois Apartments reported on July 21, 2026 that the box is 16x25x1 and printed PF8-16251, the … |
| WCF-115 | 2026-07-21 | Web form | 46120 Floyds Knobs Mechanical | Owner | iPhone, Safari | It won't accept (812) 555-0163. Had to take everything out but the numbers. | Duplicate | 2 | WCF-106 | Web Design | Same cause as WCF-106. The mobile box now takes (812) 555-0163 as typed. Tested with that number. |
| WCF-116 | 2026-07-22 | Inside Sales | 41302 Fairdale Plumbing | Owner | iPhone, Safari | Calling to see if we got his order. All he got was a thank you. No order number, no branch, no time. | Fixed | 2 |   | Web Design | The thank you screen now shows the order number, pickup branch with address and phone, pickup day and time, and the total. If they asked for a text it shows the number we will text. The order service was already sending the order number back and the page was not showing it. P1, P2 and P4 in the … |
| WCF-117 | 2026-07-23 | Email | 47715 Bullitt County Water Heaters | Owner | Windows, Edge | Page showed 4 of the 410062 water heaters at Shepherdsville this morning. Got there and the counter said they had none, and haven't since the 17th. | Referred | 1 |   | Inventory Control | Anthony Friedman: please count and correct item 410062 (water heater, 50 gal natural gas, short) at Shepherdsville.<br>Page showed: 4, on the morning of July 23, 2026.<br>On the shelf: none, and none since July 17, per the Shepherdsville counter.<br>Customer: 47715 Bullitt County Water Heaters, who … |
| WCF-118 | 2026-07-24 | Web form | 41876 Okolona Plumbing &amp; Drain | Owner | Android phone, Chrome | Logs me out if I put the phone down. Happened at 2:20 today after about 10 minutes, and the whole order was gone when I signed back in. | Referred | 2 |   | Commerce Applications | Tunde Ray: please look at the sign-in timeout and what happens to an open order when it runs out.<br>Account: 41876 Okolona Plumbing &amp; Drain. Device: Android phone, Chrome.<br>Friday, July 24, 2026, about 2:20 PM: signed out after about 10 minutes with the phone set down. The whole order was … |
| WCF-119 | 2026-07-27 | Email | 39460 Schnitzelburg Drain Service | Owner | iPhone, Safari | Can't read the gray writing under the branch when I'm outside. Same with the white letters on the orange button. | Fixed | 3 |   | Web Design | The branch address and hours and the note under them are now the darker brand slate (contrast went from 2.5:1 to 7.1:1). The Place order button is now the deeper brand orange under the white letters (from 2.9:1 to 5.6:1). Both pass the WCAG AA minimum of 4.5:1. Box outlines are darker too. All … |
| WCF-120 | 2026-07-28 | Inside Sales | 40127 Buechel Heating &amp; Cooling | Office manager | Windows, Chrome | She hit Place order, nothing happened, so she hit it again. We got WC-618377 and WC-618378 for the same parts. I cancelled 618378 for her. | Fixed | 1 |   | Web Design | Cause: the order service takes about 2.5 seconds to answer. The page showed nothing in that time and the button stayed live, so a second press sent a second order. The button now turns gray and reads "Placing order..." on the first press and takes no more presses until there is an answer. Tested … |
| WCF-121 | 2026-07-29 | Web form | 44871 St. Matthews Plumbing | Dispatcher | Windows, Chrome | At 10:15 this morning it let me pick 7:30 AM today. Didn't notice until my guy called from the counter. | Fixed | 1 |   | Web Design | Cause: the page never compared the pickup time with the clock. For same-day pickup it now offers only times at least 2 hours away, matching the note on the page. At 10:15 AM the first time offered is 12:30 PM. If nothing is left today it says so and asks for another day. It checks again when Place … |
| WCF-122 | 2026-07-30 | Web form | 42960 Shively Comfort Air | Service tech | Android phone, Chrome | The total at the bottom sits on top of the last few boxes, including the one for texting me when it's ready. I can't get to them, even scrolled all the way down. | Fixed | 2 |   | Web Design | Cause: the total bar was fixed on top of the form and the page left no room for it. The bar still stays in view at the bottom of the phone, which customers in the counter sessions said they like, but at the end of the page it now comes to rest below the last box. The text message checkbox and every … |
| WCF-123 | 2026-08-03 | Web form | 43718 Portland Avenue Plumbing | Owner | iPhone, Safari | Let me pinch to make it bigger. I'm 61. Every other site does. | Fixed | 3 |   | Web Design | Cause: a setting in the page blocked zooming. It has been removed, so pinch to zoom works. Text in the boxes went from 14 to 16 pixels, which also keeps iPhones from zooming in on their own when a box is tapped. |
| WCF-124 | 2026-08-03 | Web form | 45902 Iroquois Apartments | Maintenance lead | Android phone, Chrome | I order the same 12 things every month for four buildings and type them all in again each time. Let me save a list. | Referred | 3 |   | Digital Commerce | Andrea Rios: request for saved order lists. The page was never built to do this.<br>Who asked: maintenance lead at 45902 Iroquois Apartments, August 3, 2026, on an Android phone.<br>What they want: save a list of items and reorder from it.<br>What they do now: type in the same 12 items every month, … |
| WCF-125 | 2026-08-04 | Counter, Lexington | 48204 Bluegrass Commercial Refrigeration | Service tech | Android phone, Chrome | Second customer this week who thought the Place order button was broken. He hadn't picked a time. | Duplicate | 2 | WCF-105 | Web Design | Same cause as WCF-105. With no time picked, the page now says "Order not placed. Choose a pickup time." next to the button and moves to the pickup time box. |
| WCF-126 | 2026-08-05 | Web form | 42960 Shively Comfort Air | Owner | iPhone, Safari | Beats standing in line. Good job. | Closed | 3 |   | Web Design | Compliment. No problem reported and nothing to do. Severity is 3 only to keep the column complete. |
| WCF-127 | 2026-08-06 | Email | 40718 Ironwood Mechanical | Foreman | Not known | WC-618733 at Bluegrass Pkwy. Got the ready text, walked in at 7:15 this morning and nobody was at the will call window until 7:40. | Referred | 2 |   | Branch Operations | Floyd Watkins: please look into will call window coverage at Bluegrass Parkway at opening.<br>Account: 40718 Ironwood Mechanical. Order: WC-618733.<br>Thursday, August 6, 2026: their foreman had the ready text and walked in at 7:15 AM. Nobody was at the will call window until 7:40.<br>The branch … |
| WCF-128 | 2026-08-07 | Inside Sales | 44871 St. Matthews Plumbing | Office manager | Windows, Chrome | Typed PO 00418 and it came through on the order as 418. Their system needs the zeros. | Fixed | 1 |   | Web Design | Cause: the page turned the PO into a number just before sending it, which dropped the leading zeros. It is now sent exactly as typed. Tested with 00418: the order goes out with PO 00418. This was a separate fault from WCF-104. The wrong PO on the order already placed is not changed by this. Inside … |
| WCF-129 | 2026-07-29 | Counter session, Preston | Not recorded (preview copy) | P1, P2, P4, P5: owner, HVAC tech, foreman, maint. supervisor | iPhone, Safari; Samsung, Chrome | Counter sessions, July 29-30. Even with the phone sideways, the plus and minus buttons were trouble. P2 and P5 in work gloves kept hitting the wrong one. P5 took the capacitor from 1 to 2 and back down to 1 three times. P1 and P4 missed them with a bare thumb. | Fixed | 2 |   | Web Design | Cause: the buttons were 22 by 22 pixels and 4 pixels from the quantity box. Plus, minus and the remove X are now 44 by 44 pixels, with 8 pixels between plus, minus and the quantity box. The other boxes and buttons on the page are also at least 44 pixels high, up from 40. |
| WCF-130 | 2026-07-29 | Counter session, Preston | Not recorded (preview copy) | P3: purchasing clerk, mechanical contractor | Windows counter laptop, Chrome | Counter sessions, July 29-30. Looked up the contactor by the manufacturer number on an old invoice, C230B-24, and got "Item not found." It is our 330127. CD45-5R for the capacitor came right up. | Referred | 2 |   | Product Data | Evelyn Ramos: please add the manufacturer number to item 330127 (contactor, 2 pole 30A, 24V coil).<br>Page shows: "Item not found" when C230B-24 is entered. The manufacturer number is blank for 330127 in the August 10 export.<br>Should show: item 330127.<br>How we know: the customer read C230B-24 … |
| WCF-131 | 2026-07-29 | Counter session, Preston | Not recorded (preview copy) | P1 to P5, all five | All devices: iPhone, Samsung, Windows laptop | Counter sessions, July 29-30. Everybody's items vanished as soon as they picked Bluegrass Parkway, with no warning. All five had to add everything again. P1 said he would have quit there. All five expected the items to stay and the stock numbers to change. | Fixed | 2 |   | Web Design | Cause: the page emptied the order on purpose whenever the branch changed. Items and quantities now stay. The At branch counts, the tax rate, the hours and the pickup times change to the new branch, and a line above the items says the items are still there and which branch the counts are for. |
| WCF-132 | 2026-07-29 | Counter session, Preston | Not recorded (preview copy) | P5 and P3: maint. supervisor, purchasing clerk | Samsung, Chrome; Windows laptop, Chrome | Counter sessions, July 29-30. The gray words inside the boxes go away once you start typing. P5 put her mobile number in the PO box and, looking back over it, couldn't tell which box was which. P3 had the same trouble checking "Job name" against "Who is picking up." | Fixed | 2 |   | Web Design | Cause: the six boxes under Your details had only gray hint text and no labels. Each one now has a bold label above it that stays put, the same style as the rest of the page: Your name, Mobile, Email, PO number, Job name, Who is picking up. Required boxes are marked with a \* and the page says so at … |

**Sheet: Lists**

| Status | Severity | Owner |
|---|---|---|
| Fixed | 1 | Web Design |
| Referred | 2 | Pricing |
| Duplicate | 3 | Branch Operations |
| Closed |   | Credit and Tax |
|   |   | Commerce Applications |
|   |   | Product Data |
|   |   | Inventory Control |
|   |   | Digital Commerce |

## will-call.css

[Open the file](output/will-call.css) · style sheet, 9 KB

```
/* Beargrass Supply Company | Will Call order page  v4.3.1  2026-08-13 */

:root {
  /* brand palette (Marketing, rev. 2025) */
  --navy:        #17324D;
  --steel:       #2F5D86;
  --orange:      #E8772E;
  --orange-deep: #AD4A0C;
  --slate:       #4A5A67;
  --mist:        #9AA5AD;
  --line:        #D5DCE1;
  --fog:         #F3F5F7;
  --white:       #FFFFFF;
  --ink:         #1C2730;
  --red:         #B3261E;
  --green:       #1F6B3A;
}

* { box-sizing: border-box; }

/* keyboard focus: navy ring on light backgrounds, white ring on the navy header */
:focus-visible, .field input:focus-within { outline: 3px solid var(--navy); outline-offset: 2px; }
.site-head :focus-visible { outline-color: var(--white); }

body {
  margin: 0;
  font-family: Arial, Helvetica, sans-serif;
  font-size: 16px;
  line-height: 1.45;
  color: var(--ink);
  background: var(--fog);
}

.wrap { max-width: 1180px; margin: 0 auto; padding: 0 16px; }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }

h1 { font-size: 28px; line-height: 1.2; color: var(--navy); margin: 24px 0 4px; }
h2 { font-size: 18px; color: var(--navy); margin: 0 0 14px; }
a  { color: var(--steel); }

/* header ------------------------------------------------ */
.site-head { background: var(--navy); color: var(--white); }
.head-row { display: flex; align-items: center; justify-content: space-between; min-height: 64px; }
.logo { min-height: 44px; display: flex; align-items: center; gap: 10px; color: var(--white); text-decoration: none; font-weight: bold; font-size: 19px; }
.main-nav a { color: var(--white); text-decoration: none; display: inline-block; padding: 12px 14px; }
.main-nav a:hover { text-decoration: underline; }
.main-nav a[aria-current] { border-bottom: 3px solid var(--orange); }
.menu-btn { display: none; align-items: center; gap: 8px; background: none; border: 1px solid var(--mist); border-radius: 4px; color: var(--white); font: inherit; min-height: 44px; padding: 0 12px; }
.bars { width: 18px; height: 12px; border-top: 2px solid; border-bottom: 2px solid; position: relative; }
.bars::after { content: ""; position: absolute; left: 0; right: 0; top: 3px; border-top: 2px solid; }

/* layout ------------------------------------------------ */
.acct { margin: 0 0 12px; color: var(--slate); }
.card { background: var(--white); border: 1px solid var(--line); border-radius: 6px; padding: 18px; margin-bottom: 16px; }
.grid.three { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
.summary { background: var(--white); border: 1px solid var(--line); border-radius: 6px; padding: 18px; margin-bottom: 24px; }
.summary dl { margin: 0 0 12px; }
.summary dl div { display: flex; justify-content: space-between; padding: 3px 0; }
.summary dt, .summary dd { margin: 0; }
.summary .grand { font-weight: bold; font-size: 20px; border-top: 1px solid var(--line); margin-top: 6px; padding-top: 8px; }
.summary .btn { width: 100%; }

/* fields ------------------------------------------------ */
.field label { display: block; font-weight: bold; font-size: 14px; margin-bottom: 4px; }
.field input, .field select {
  width: 100%;
  height: 44px;
  font-family: inherit;
  font-size: 16px;            /* under 16px, iPhones zoom the page when a box is tapped */
  color: var(--ink);
  background: var(--white);
  border: 1px solid var(--slate);
  border-radius: 4px;
  padding: 0 10px;
}
.field input.bad, .field select.bad { border: 2px solid var(--red); }
.err { color: var(--red); font-size: 14px; margin: 0; }
.err:not(:empty) { margin-top: 4px; }
.form-msg { color: var(--red); font-size: 14px; font-weight: bold; margin: 0; }
.form-msg:not(:empty) { margin-bottom: 10px; }
.help { color: var(--slate); font-size: 14px; margin: 10px 0 0; }
.help.required-note { margin: 0 0 12px; }
.check { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; margin-top: 10px; }
.check input { width: 20px; height: 20px; }

.branch-info { margin-top: 14px; font-size: 14px; color: var(--slate); }
.branch-info strong { color: var(--ink); }
.branch-info p { margin: 0 0 2px; }

.btn {
  height: 48px;
  padding: 0 22px;
  font: bold 16px Arial, Helvetica, sans-serif;
  color: var(--white);
  background: var(--orange-deep);
  border: 0;
  border-radius: 4px;
  cursor: pointer;
}
.btn.secondary { background: var(--steel); height: 44px; }
.btn:disabled { background: var(--slate); cursor: default; }

/* items ------------------------------------------------- */
.add-row { display: flex; gap: 10px; align-items: flex-end; }
.grow { flex: 1; }
.add-qty { width: 72px; }
.add-msg { min-height: 20px; margin: 6px 0 8px; font-size: 14px; color: var(--slate); }
.add-msg.bad { color: var(--red); }

.items-wrap { position: relative; }
.items { width: 100%; border-collapse: collapse; font-size: 14px; }
.items th { text-align: left; background: var(--fog); color: var(--slate); font-size: 13px; padding: 8px; border-bottom: 1px solid var(--line); }
.items td { padding: 10px 8px; border-bottom: 1px solid var(--line); vertical-align: middle; }
.items .num { text-align: right; white-space: nowrap; }
.items .empty { color: var(--slate); text-align: center; padding: 24px 8px; }

.qty { display: inline-flex; align-items: center; gap: 8px; }
.qty button { width: 44px; height: 44px; padding: 0; font-size: 20px; line-height: 1; color: var(--ink); background: var(--fog); border: 1px solid var(--slate); border-radius: 4px; cursor: pointer; touch-action: manipulation; }
.qty input { width: 48px; height: 44px; padding: 0 2px; text-align: center; font: inherit; font-size: 16px; color: var(--ink); background: var(--white); border: 1px solid var(--slate); border-radius: 4px; }
.remove { width: 44px; height: 44px; padding: 0; font-size: 22px; line-height: 1; color: var(--slate); background: none; border: 0; border-radius: 4px; cursor: pointer; touch-action: manipulation; }

/* thank you --------------------------------------------- */
.thanks { max-width: 620px; margin-top: 12px; }
.thanks p { margin: 0; }
.thanks .order-no { font-size: 28px; font-weight: bold; color: var(--navy); margin: 0 0 12px; }
.thanks dl { margin: 0; }
.thanks dl div { display: flex; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line); }
.thanks dt { flex: 0 0 120px; color: var(--slate); }
.thanks dd { margin: 0; }
.thanks #thanksText { border-top: 1px solid var(--line); padding-top: 10px; }
.again { display: inline-flex; align-items: center; min-height: 44px; }

/* footer ------------------------------------------------ */
.site-foot { color: var(--slate); font-size: 13px; padding: 8px 0 24px; }

/* wide: total sits beside the form ---------------------- */
@media (min-width: 1100px) {
  .cols { display: grid; grid-template-columns: 1fr 280px; gap: 20px; align-items: start; }
  .summary { position: sticky; top: 16px; }
}

/* phones ------------------------------------------------ */
@media (max-width: 767px) {
  h1 { font-size: 24px; margin-top: 16px; }
  .card { padding: 14px; }
  .grid.three { grid-template-columns: 1fr; }
  .menu-btn { display: inline-flex; }
  .head-row { flex-wrap: wrap; }
  .main-nav { display: none; width: 100%; padding-bottom: 8px; }
  .main-nav.open { display: block; }
  .main-nav a { display: block; padding: 12px 4px; border-top: 1px solid var(--steel); }
  .main-nav a[aria-current] { border-bottom: 0; font-weight: bold; }
  .site-foot { display: none; }

  /* each order line becomes a block: description, facts, then quantity and total */
  .items, .items tbody, .items tr, .items td { display: block; }
  .items thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
  .items tbody { border-top: 1px solid var(--line); }
  .items tr {
    display: grid; gap: 8px; align-items: center; padding: 10px 0; border-bottom: 1px solid var(--line);
    grid-template-columns: repeat(4, 1fr);
    grid-template-areas: "desc desc desc remove" "item unit stock price" "qty qty total total";
  }
  .items td { padding: 0; border: 0; }
  .items td[data-label]::before { content: attr(data-label); display: block; font-size: 12px; color: var(--slate); }
  .items .c-desc { grid-area: desc; font-size: 16px; font-weight: bold; }
  .items .c-remove { grid-area: remove; text-align: right; }
  .items .c-item { grid-area: item; }
  .items .c-unit { grid-area: unit; }
  .items .c-stock { grid-area: stock; }
  .items .c-price { grid-area: price; }
  .items .c-qty { grid-area: qty; }
  .items .c-total { grid-area: total; font-size: 16px; font-weight: bold; }
  .items .c-total::before { font-weight: normal; }
  .items .empty { grid-column: 1 / -1; padding: 14px 0; }

  /* total bar: rides at the bottom of the screen but keeps its own place at the
     end of the form, so it comes to rest below the last box and never covers it */
  .summary {
    position: sticky; bottom: 0; z-index: 10;
    margin: 0 -16px; border-radius: 0; border-width: 1px 0 0; padding: 8px 16px 12px;
    box-shadow: 0 -2px 8px rgba(0,0,0,.15);
  }
  .summary dl { margin-bottom: 8px; }
  .summary dl div { padding: 1px 0; font-size: 14px; }
  .summary .grand { font-size: 20px; margin-top: 4px; padding-top: 4px; }
}

/* short screens (phone turned sideways, page zoomed in): bar stays at the end of the form */
@media (max-width: 767px) and (max-height: 479px) {
  .summary { position: static; }
}

/* keep the box being typed in clear of the total bar */
@media (max-width: 767px) and (min-height: 480px) {
  html { scroll-padding-bottom: 210px; }
}
```

## will-call.html

[Open the file](output/will-call.html) · web page, 9 KB

```
Will Call Order | Beargrass Supply Company 

       Beargrass Supply 

         Menu 

       Products 
       Branches 
       Will Call 
       Orders 
       My Account 

     Will Call Order

     Ordering on account      

     Boxes marked * are required.

             1. Where and when

                 Pickup branch 

                 Pickup date * 

                 Pickup time * 
                 
                   Choose a time 
                   7:00 AM 
                   7:30 AM 
                   8:00 AM 
                   8:30 AM 
                   9:00 AM 
                   9:30 AM 
                   10:00 AM 
                   10:30 AM 
                   11:00 AM 
                   11:30 AM 
                   12:00 PM 
                   12:30 PM 
                   1:00 PM 
                   1:30 PM 
                   2:00 PM 
                   2:30 PM 
                   3:00 PM 
                   3:30 PM 
                   4:00 PM 
                   4:30 PM 
                   5:00 PM 
                   5:30 PM 

             Allow 2 hours for us to pull your order. Last pickup is 30 minutes before the branch closes.

             2. Items

                 Item number or manufacturer number 

                 Qty 

               Add 

                     Item 
                     Description 
                     Unit 
                     At branch 
                     Price 
                     Qty 
                     Total 
                      Remove  

             3. Your details

                 Your name * 

                 Mobile * 

                 Email 

                 PO number 

                 Job name 

                 Who is picking up 

               Text me when the order is ready 

              Subtotal   

              Tax   

              Total   

           Place order 

     Thank you for your order.

       We have your order. Your order number is

          Pickup branch   

          Pickup time   

          Total   

      Start another order 

     Beargrass Supply Company, 4820 Preston Highway, Louisville, KY 40213  |  Inside Sales 502-555-0100
```

## will-call.js

[Open the file](output/will-call.js) · JavaScript code, 16 KB

```
/* Beargrass Supply Company | Will Call order page  v4.3.1  2026-08-13
   Reads WC_DATA and calls WC_API.placeOrder(), both from will-call-data.js */

(function () {
  'use strict';

  var D = window.WC_DATA;
  var LEAD_MINUTES = 120;         // time we need to pull an order
  var LAST_PICKUP_MINUTES = 30;   // last pickup is this long before closing
  var BRANCH_ZONE = 'America/New_York';   // all ten branches are on Eastern time
  var PO_MAX = 22;                // longest PO the order service takes
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];

  var lines = [];                 // [{ item: '101204', qty: 10 }, ...]
  var sending = false;            // true from Place order until the service answers

  function $(id) { return document.getElementById(id); }
  function money(n) { return '$' + n.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }
  function clock(hhmm) {
    var h = +hhmm.slice(0, 2), m = hhmm.slice(3);
    return ((h + 11) % 12 + 1) + ':' + m + (h < 12 ? ' AM' : ' PM');
  }
  function minutes(hhmm) { return +hhmm.slice(0, 2) * 60 + +hhmm.slice(3); }
  function toQty(text) { return Math.max(1, parseInt(text, 10) || 1); }
  function branch(id) {
    id = id || $('branch').value;
    return D.branches.filter(function (b) { return b.id === id; })[0];
  }

  /* today's date and the time of day at the branch, whatever the device clock is set to */
  function branchNow() {
    var p = {};
    new Intl.DateTimeFormat('en-US', {
      timeZone: BRANCH_ZONE, hourCycle: 'h23',
      year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit'
    }).formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    return { date: p.year + '-' + p.month + '-' + p.day, minutes: p.hour * 60 + +p.minute };
  }
  function localDate(iso) {
    var a = iso.split('-');
    return new Date(+a[0], a[1] - 1, +a[2]);
  }

  /* menu ------------------------------------------------- */
  $('menuBtn').addEventListener('click', function () {
    var open = $('mainNav').classList.toggle('open');
    this.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* messages --------------------------------------------- */
  // What the line by the Place order button calls each box, in page order.
  var NAMES = {
    pickupDate: 'pickup date', pickupTime: 'pickup time', addItem: 'items',
    contactName: 'your name', mobile: 'mobile', poNumber: 'PO number'
  };
  var errors = {};                // { mobile: 'Enter a 10-digit ...' }
  var tried = false;              // true once Place order has been turned down

  function setError(id, text) {
    if (text) { errors[id] = text; } else { delete errors[id]; }
    $(id).classList.toggle('bad', !!text);
    if (text) { $(id).setAttribute('aria-invalid', 'true'); } else { $(id).removeAttribute('aria-invalid'); }
    if (id === 'addItem') {
      $('addMsg').textContent = text;
      $('addMsg').classList.toggle('bad', !!text);
    } else {
      $(id + 'Err').textContent = text;
    }
    if (tried) drawFormMsg();
  }

  function drawFormMsg() {
    var bad = Object.keys(NAMES).filter(function (id) { return errors[id]; });
    var text = '';
    if (bad.length === 1) text = 'Order not placed. ' + errors[bad[0]];
    if (bad.length > 1) {
      text = 'Order not placed. Please fix: ' + bad.map(function (id) { return NAMES[id]; }).join(', ') + '.';
    }
    if ($('formMsg').textContent !== text) $('formMsg').textContent = text;
  }

  /* branch ----------------------------------------------- */
  function drawBranch() {
    var b = branch();
    $('branchInfo').innerHTML =
      '<p><strong>' + esc(b.name) + '</strong></p>' +
      '<p>' + esc(b.address) + ' &nbsp;|&nbsp; ' + esc(b.phone) + '</p>' +
      '<p>Mon-Fri ' + clock(b.hours.weekday[0]) + ' - ' + clock(b.hours.weekday[1]) +
      ' &nbsp;|&nbsp; Sat ' + (b.hours.saturday ? clock(b.hours.saturday[0]) + ' - ' + clock(b.hours.saturday[1]) : 'closed') +
      ' &nbsp;|&nbsp; Sun closed</p>';
  }

  $('branch').addEventListener('change', function () {
    drawBranch();
    drawTimes();
    drawLines();             // items stay, stock and tax are for the new branch
    if (lines.length) {
      setError('addItem', '');
      $('addMsg').textContent = 'Your items are still here. At branch now shows ' + branch().name + '.';
    }
  });

  /* pickup date and time --------------------------------- */
  var SLOTS = [].slice.call($('pickupTime').options).map(function (o) { return o.value; }).filter(Boolean);

  // What the chosen branch can do on the chosen date: { times: [...], error: '' }
  function pickupOptions() {
    var b = branch(), date = $('pickupDate').value, now = branchNow();
    var hours = b.hours.weekday, day, times;
    // No usable date yet: show a normal weekday. Years before 2000 are a date half typed.
    if (date >= '2000' && date < now.date) {
      return { times: inHours(hours), error: 'That date has passed. Choose another day.' };
    }
    if (date >= '2000') {
      day = localDate(date).getDay();
      hours = day === 0 ? null : day === 6 ? b.hours.saturday : b.hours.weekday;
      if (!hours) return { times: [], error: b.name + ' is closed on ' + DAYS[day] + 's. Choose another day.' };
    }
    times = inHours(hours);
    if (date === now.date) {
      times = times.filter(function (t) { return minutes(t) >= now.minutes + LEAD_MINUTES; });
      if (!times.length) return { times: [], error: 'It is too late to pick up today at ' + b.name + '. Choose another day.' };
    }
    return { times: times, error: '' };
  }
  function inHours(hours) {
    return SLOTS.filter(function (t) {
      return minutes(t) >= minutes(hours[0]) && minutes(t) <= minutes(hours[1]) - LAST_PICKUP_MINUTES;
    });
  }

  function drawTimes() {
    var can = pickupOptions(), sel = $('pickupTime'), had = sel.value;
    var keep = can.times.indexOf(had) > -1;
    sel.innerHTML = '<option value="">' + (can.times.length ? 'Choose a time' : 'No times this day') + '</option>' +
      can.times.map(function (t) { return '<option value="' + t + '">' + clock(t) + '</option>'; }).join('');
    sel.value = keep ? had : '';
    setError('pickupDate', can.error);
    if (keep || can.error) {
      setError('pickupTime', '');
    } else if (had) {
      setError('pickupTime', clock(had) + ' is not available at ' + branch().name + ' that day. Choose another time.');
    }
  }

  $('pickupDate').addEventListener('change', drawTimes);
  $('pickupTime').addEventListener('change', function () { setError('pickupTime', ''); });

  /* items ------------------------------------------------ */
  function findItem(text) {
    var key = text.trim().toUpperCase();
    if (!key) return null;
    if (D.items[key]) return key;
    for (var no in D.items) {
      if (D.items[no].mfr && D.items[no].mfr.toUpperCase() === key) return no;
    }
    return null;
  }

  function addLine() {
    var typed = $('addItem').value.trim();
    var no = findItem(typed);
    var qty = toQty($('addQty').value);
    $('addItem').focus();
    if (!no) {
      setError('addItem', typed ?
        'We can\'t find "' + typed + '". Check the number, or try our item number.' :
        'Type or scan an item number first.');
      $('addItem').select();   // so the next scan replaces this one
      return;
    }
    var have = lines.filter(function (l) { return l.item === no; })[0];
    if (have) { have.qty += qty; } else { lines.push({ item: no, qty: qty }); }
    setError('addItem', '');
    $('addMsg').textContent = 'Added ' + D.items[no].desc + '.';
    $('addItem').value = '';
    $('addQty').value = '1';
    drawLines();
  }
  $('addBtn').addEventListener('click', addLine);

  function drawLines() {
    var stock = D.stock[$('branch').value] || {};
    var html = '';
    lines.forEach(function (l, i) {
      var it = D.items[l.item];
      html +=
        '<tr role="row" data-i="' + i + '">' +
        '<td role="cell" class="c-item" data-label="Item">' + l.item + '</td>' +
        '<td role="cell" class="c-desc">' + esc(it.desc) + '</td>' +
        '<td role="cell" class="c-unit" data-label="Unit">' + it.unit + '</td>' +
        '<td role="cell" class="c-stock num" data-label="At branch">' + (stock[l.item] || 0) + '</td>' +
        '<td role="cell" class="c-price num" data-label="Price">' + money(it.price) + '</td>' +
        '<td role="cell" class="c-qty"><span class="qty">' +
          '<button type="button" data-act="less" aria-label="One less ' + esc(it.desc) + '">&minus;</button>' +
          '<input type="text" inputmode="numeric" data-act="set" value="' + l.qty + '" aria-label="Quantity, ' + esc(it.desc) + '">' +
          '<button type="button" data-act="more" aria-label="One more ' + esc(it.desc) + '">+</button>' +
        '</span></td>' +
        '<td role="cell" class="c-total num" data-label="Total">' + money(it.price * l.qty) + '</td>' +
        '<td role="cell" class="c-remove"><button type="button" class="remove" data-act="remove" aria-label="Remove ' + esc(it.desc) + '">&times;</button></td>' +
        '</tr>';
    });
    $('itemsBody').innerHTML = html || '<tr role="row"><td role="cell" colspan="8" class="empty">No items yet.</td></tr>';
    drawTotals();
  }

  // Changes one line in place, so the keyboard stays on the button or box being used.
  function setQty(row, qty) {
    var l = lines[+row.getAttribute('data-i')];
    l.qty = qty;
    row.querySelector('.qty input').value = qty;
    row.querySelector('.c-total').textContent = money(D.items[l.item].price * qty);
    drawTotals();
  }

  $('itemsBody').addEventListener('click', function (e) {
    var act = e.target.getAttribute('data-act');
    var row = e.target.closest('tr');
    if (!act || act === 'set') return;
    var i = +row.getAttribute('data-i');
    if (act === 'more') setQty(row, lines[i].qty + 1);
    if (act === 'less') setQty(row, Math.max(1, lines[i].qty - 1));
    if (act === 'remove') {
      var gone = lines.splice(i, 1)[0];
      setError('addItem', '');
      $('addMsg').textContent = 'Removed ' + D.items[gone.item].desc + '.';
      drawLines();
      var left = $('itemsBody').querySelectorAll('.remove');
      (left[Math.min(i, left.length - 1)] || $('addItem')).focus();
    }
  });
  $('itemsBody').addEventListener('change', function (e) {
    if (e.target.getAttribute('data-act') !== 'set') return;
    setQty(e.target.closest('tr'), toQty(e.target.value));
  });

  function drawTotals() {
    var sub = lines.reduce(function (t, l) { return t + D.items[l.item].price * l.qty; }, 0);
    var rate = D.account.taxExempt ? 0 : branch().taxRate;
    var tax = Math.round(sub * rate * 100) / 100;
    $('sumSub').textContent = money(sub);
    $('sumTaxLabel').textContent = D.account.taxExempt ? 'Tax (exempt)' : 'Tax (' + +(rate * 100).toFixed(3) + '%)';
    $('sumTax').textContent = money(tax);
    $('sumTotal').textContent = money(sub + tax);
  }

  /* Enter key -------------------------------------------- */
  // Scanners send Enter after every code. Only the Place order button places the order:
  // Enter adds the item in the add boxes, sets the quantity on a line, and does nothing elsewhere.
  $('wcForm').addEventListener('keydown', function (e) {
    if ((e.key !== 'Enter' && e.keyCode !== 13) || e.target.tagName !== 'INPUT') return;
    e.preventDefault();
    if (e.target.id === 'addItem' || e.target.id === 'addQty') addLine();
    if (e.target.getAttribute('data-act') === 'set') setQty(e.target.closest('tr'), toQty(e.target.value));
  });

  /* place order ------------------------------------------ */
  // Takes 502-555-0147, (812) 555-0163, +1 502 555 0147. Returns 10 digits, or '' if it is not a number we can use.
  function mobileDigits() {
    var d = $('mobile').value.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
    return d.length === 10 ? d : '';
  }
  function checkMobile() {
    var typed = $('mobile').value.trim();
    setError('mobile', !typed ? 'Enter a mobile number.' :
      !mobileDigits() ? 'Enter a 10-digit mobile number with area code, such as 502-555-0123.' : '');
  }
  function checkPo() {
    var over = $('poNumber').value.trim().length > PO_MAX;
    setError('poNumber', over ? 'PO number can be up to ' + PO_MAX + ' characters.' : '');
  }

  $('contactName').addEventListener('input', function () { setError('contactName', ''); });
  $('mobile').addEventListener('input', function () { setError('mobile', ''); });
  $('mobile').addEventListener('change', function () { if (this.value.trim()) checkMobile(); });
  $('poNumber').addEventListener('input', function () { setError('poNumber', ''); });
  $('poNumber').addEventListener('change', checkPo);

  function validate() {
    tried = false;
    drawTimes();             // the page may have been open a while, check the clock again
    if (!errors.pickupDate && !$('pickupDate').value) setError('pickupDate', 'Choose a pickup date.');
    if (!errors.pickupDate && $('pickupDate').value < '2000') setError('pickupDate', 'Check the year in the pickup date.');
    if (!errors.pickupTime && !errors.pickupDate && !$('pickupTime').value) setError('pickupTime', 'Choose a pickup time.');
    if (!$('pickupDate').value && !$('pickupTime').value) setError('pickupTime', 'Choose a pickup time.');
    if (lines.length) { if (errors.addItem) setError('addItem', ''); } else { setError('addItem', 'Add at least one item.'); }
    setError('contactName', $('contactName').value.trim() ? '' : 'Enter your name.');
    checkMobile();
    checkPo();
    tried = true;
    drawFormMsg();

    var first = Object.keys(NAMES).filter(function (id) { return errors[id]; })[0];
    if (!first) return true;
    $(first).focus();
    $(first).scrollIntoView({ block: 'center' });
    return false;
  }

  function payload() {
    return {
      account: D.account.number,
      branchId: $('branch').value,
      pickupDate: $('pickupDate').value,
      pickupTime: $('pickupTime').value,
      lines: lines.map(function (l) { return { item: l.item, qty: l.qty }; }),
      contactName: $('contactName').value.trim(),
      mobile: mobileDigits(),
      email: $('email').value.trim(),
      poNumber: $('poNumber').value.trim(),     // text, keeps letters and leading zeros
      jobName: $('jobName').value.trim(),
      pickupBy: $('pickupBy').value.trim(),
      textReady: $('textReady').checked
    };
  }

  function setSending(on) {
    sending = on;
    $('placeBtn').disabled = on;
    $('placeBtn').textContent = on ? 'Placing order...' : 'Place order';
    $('sendMsg').textContent = on ? 'Placing your order. This takes a few seconds.' : '';
  }

  function drawThanks(res, order, total) {
    var b = branch(res.branchId), d = localDate(res.pickupDate);
    $('thanksNo').textContent = res.orderNumber;
    $('thanksBranch').innerHTML = '<strong>' + esc(b.name) + '</strong><br>' + esc(b.address) + '<br>' + esc(b.phone);
    $('thanksWhen').textContent = d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' }) +
      ' at ' + clock(res.pickupTime);
    $('thanksTotal').textContent = total;
    $('thanksText').hidden = !order.textReady;
    $('thanksText').textContent = 'We will text ' + order.mobile.replace(/(\d{3})(\d{3})(\d{4})/, '$1-$2-$3') + ' when it is ready.';
  }

  $('wcForm').addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending || !validate()) return;
    var order = payload(), total = $('sumTotal').textContent;
    setSending(true);
    window.WC_API.placeOrder(order).then(function (res) {
      drawThanks(res, order, total);
      $('orderView').hidden = true;
      $('thanksView').hidden = false;
      window.scrollTo(0, 0);
      $('thanksTitle').focus();
    }).catch(function () {
      setSending(false);
      $('formMsg').textContent = 'We did not get an answer, so we can\'t tell whether your order went through. ' +
        'Call ' + branch(order.branchId).name + ' at ' + branch(order.branchId).phone + ' before you try again.';
    });
  });

  /* start ------------------------------------------------ */
  $('acctNo').textContent = D.account.number;
  $('acctName').textContent = D.account.name;
  $('branch').innerHTML = D.branches.map(function (b) {
    return '<option value="' + b.id + '">' + esc(b.name) + '</option>';
  }).join('');
  $('branch').value = D.account.homeBranch;
  $('pickupDate').min = branchNow().date;
  setSending(false);
  lines = D.openOrder.map(function (l) { return { item: l.item, qty: l.qty }; });
  drawBranch();
  drawTimes();
  drawLines();
})();
```
