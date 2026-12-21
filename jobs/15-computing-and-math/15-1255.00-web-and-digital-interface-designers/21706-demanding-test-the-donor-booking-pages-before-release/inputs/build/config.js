/* ODBS booking pages - release settings. Loaded before app.js.
   A switch can be overridden for one browser session from the address bar:
   index.html?doubleRed=0&quickRebook=1   (1 = on, 0 = off)
   Staging clock: ?asOf=YYYY-MM-DD sets "today" for the session.            */
window.ODBS_CONFIG = {
  "version": "4.8.0-rc.3+41fa7c2",
  "switches": {
    "doubleRed": true,
    "quickRebook": true,
    "compactSummary": true,
    "calendarFile": true
  },
  "bookingWindowDays": 60,
  "holdMinutes": 5,
  "slotMinutes": 15,
  "donorLine": "804-555-0100"
};
