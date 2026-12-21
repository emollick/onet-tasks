# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## branch-locator.js

[Open the file](output/branch-locator.js) · JavaScript code, 26 KB

```
/*
 * branch-locator.js
 * Southeast branch finder, hollinsreade.com/locations
 *
 * Reads two JSON blocks in locations.html:
 *   #branch-data   the branch feed, written by the CMS at publish
 *   #holiday-data  holiday hours, edited by Web Content (how-to is above the block)
 *
 * No holiday dates or hours belong in this file.
 *
 * How time works here: a day is a whole number (days since January 1, 1970), and a
 * time is minutes after midnight, 0 to 1440. Both are always on the branch's own
 * clock. A day's hours are a list of { start, end } ranges; an empty list is closed.
 */
(function () {
  'use strict';

  var SOON_MINUTES = 60;      // "Closing soon" starts this long before closing
  var HOLIDAY_DAYS = 7;       // the Holiday hours box looks this many days past today
  var OPEN_LOOKAHEAD = 7;     // open with no closing in this many days: "Open 24 hours"
  var CLOSED_LOOKAHEAD = 60;  // closed with no opening in this many days: "Closed"
  var URL_RETRY_MS = 1000;

  var MINUTE_MS = 60000;
  var DAY_MS = 86400000;
  var DAY_MINUTES = 1440;

  var FILTER_PARAMS = ['q', 'state', 'services', 'open'];
  var ZONE_LABELS = { 'America/New_York': 'ET', 'America/Chicago': 'CT' };
  var OLD_SERVICE_CODES = { PU: 'WC' };

  var DAY_NAMES = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var FEED_DAYS = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'];
  var WEEK_ORDER = [1, 2, 3, 4, 5, 6, 0]; // Monday first
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  var STATE_NAMES = {
    AL: 'Alabama', AK: 'Alaska', AZ: 'Arizona', AR: 'Arkansas', CA: 'California',
    CO: 'Colorado', CT: 'Connecticut', DE: 'Delaware', DC: 'District of Columbia',
    FL: 'Florida', GA: 'Georgia', HI: 'Hawaii', ID: 'Idaho', IL: 'Illinois',
    IN: 'Indiana', IA: 'Iowa', KS: 'Kansas', KY: 'Kentucky', LA: 'Louisiana',
    ME: 'Maine', MD: 'Maryland', MA: 'Massachusetts', MI: 'Michigan', MN: 'Minnesota',
    MS: 'Mississippi', MO: 'Missouri', MT: 'Montana', NE: 'Nebraska', NV: 'Nevada',
    NH: 'New Hampshire', NJ: 'New Jersey', NM: 'New Mexico', NY: 'New York',
    NC: 'North Carolina', ND: 'North Dakota', OH: 'Ohio', OK: 'Oklahoma', OR: 'Oregon',
    PA: 'Pennsylvania', RI: 'Rhode Island', SC: 'South Carolina', SD: 'South Dakota',
    TN: 'Tennessee', TX: 'Texas', UT: 'Utah', VT: 'Vermont', VA: 'Virginia',
    WA: 'Washington', WV: 'West Virginia', WI: 'Wisconsin', WY: 'Wyoming'
  };

  var form = document.getElementById('finder-form');
  var searchBox = document.getElementById('finder-q');
  var stateSelect = document.getElementById('finder-state');
  var openBox = document.getElementById('finder-open');
  var serviceBoxes = Array.from(document.querySelectorAll('#finder-services input[name="services"]'));
  var countLine = document.getElementById('finder-count');
  var list = document.getElementById('branch-list');
  var emptyBlock = document.getElementById('finder-empty');
  var cardTemplate = document.getElementById('branch-card');

  // Service code -> label, in filter panel order.
  var serviceLabels = new Map(serviceBoxes.map(function (box) {
    return [box.value, box.closest('label').textContent.trim()];
  }));

  var branches = [];
  var holidays = new Map(); // day -> { all: rule or null, branches: Map(branch number -> rule) }
  var filters = { q: '', state: '', services: [], open: false };
  var previewTime = null;   // ms, when the URL has a usable at= value
  var urlRetry = null;

  function report(message, detail) {
    console.error('Branch finder: ' + message, detail === undefined ? '' : detail);
  }


  /* ---------- Dates and clocks ---------- */

  // Returns null for dates that do not exist, such as February 30.
  function dayNumber(year, month, date) {
    var utc = new Date(Date.UTC(year, month - 1, date));
    if (utc.getUTCMonth() !== month - 1 || utc.getUTCDate() !== date) { return null; }
    return utc.getTime() / DAY_MS;
  }

  function weekday(day) {
    return new Date(day * DAY_MS).getUTCDay();
  }

  // "Wed, Nov 25"
  function shortDate(day) {
    var utc = new Date(day * DAY_MS);
    return DAY_NAMES[utc.getUTCDay()].slice(0, 3) + ', ' + MONTHS[utc.getUTCMonth()] + ' ' + utc.getUTCDate();
  }

  var zoneFormats = {};

  // The date and time on the wall in a time zone.
  function clockIn(zone, ms) {
    var format = zoneFormats[zone] || (zoneFormats[zone] = new Intl.DateTimeFormat('en-US', {
      timeZone: zone, hourCycle: 'h23',
      year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric'
    }));
    var part = {};
    format.formatToParts(new Date(ms)).forEach(function (p) { part[p.type] = Number(p.value); });
    return {
      day: dayNumber(part.year, part.month, part.day),
      minute: (part.hour % 24) * 60 + part.minute
    };
  }

  function readPreviewTime() {
    var value = rawParams().filter(function (p) { return p.name === 'at'; }).map(function (p) {
      return decode(p.value, false); // a + here is part of the offset, not a space
    })[0];
    var m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d)(?:\.\d+)?)?(?:Z|([+-])(\d\d):?(\d\d))$/.exec(value || '');
    if (!m) { return null; }
    var day = dayNumber(Number(m[1]), Number(m[2]), Number(m[3]));
    var hour = Number(m[4]), minute = Number(m[5]), second = Number(m[6] || 0);
    var offsetHour = Number(m[8] || 0), offsetMinute = Number(m[9] || 0);
    if (day === null || hour > 23 || minute > 59 || second > 59 || offsetHour > 14 || offsetMinute > 59) {
      return null;
    }
    var offset = (offsetHour * 60 + offsetMinute) * (m[7] === '-' ? -1 : 1);
    return day * DAY_MS + (hour * 60 + minute - offset) * MINUTE_MS + second * 1000;
  }


  /* ---------- Hours ---------- */

  // Ranges must run forward and not overlap. Ranges that touch become one.
  function tidyRanges(ranges) {
    var tidy = [];
    ranges.forEach(function (range) {
      var last = tidy[tidy.length - 1];
      if (!(range.start < range.end) || range.end > DAY_MINUTES || (last && range.start < last.end)) {
        throw new Error('hours out of order');
      }
      if (last && range.start === last.end) { last.end = range.end; } else { tidy.push(range); }
    });
    return tidy;
  }

  // Feed format: "0700-1200,1300-1630", or blank for closed.
  function readFeedHours(text) {
    var value = String(text == null ? '' : text).trim();
    if (!value) { return []; }
    return tidyRanges(value.split(',').map(function (piece) {
      var m = /^(\d\d)([0-5]\d)-(\d\d)([0-5]\d)$/.exec(piece.trim());
      if (!m) { throw new Error('unreadable hours "' + value + '"'); }
      return { start: Number(m[1]) * 60 + Number(m[2]), end: Number(m[3]) * 60 + Number(m[4]) };
    }));
  }

  // "7:00 AM", "7 am", "noon" or "midnight". Returns null if it is none of those.
  function readClockTime(text) {
    var value = text.trim().toLowerCase();
    if (value === 'midnight') { return 0; }
    if (value === 'noon') { return 720; }
    var m = /^(\d{1,2})(?::([0-5]\d))?\s*([ap])\.?m\.?$/.exec(value);
    if (!m || Number(m[1]) < 1 || Number(m[1]) > 12) { return null; }
    return (Number(m[1]) % 12 + (m[3] === 'p' ? 12 : 0)) * 60 + Number(m[2] || 0);
  }

  // Turns one line of the holiday block into a function: regular ranges in, holiday ranges out.
  function readHolidayRule(text) {
    var value = String(text).trim();
    if (/^closed$/i.test(value)) { return function () { return []; }; }
    if (/^regular(\s+hours)?$/i.test(value)) { return function (regular) { return regular; }; }

    var early = /^(?:early\s+)?close(?:\s+at)?\s+(.+)$/i.exec(value);
    if (early) {
      var close = readClockTime(early[1]);
      if (close === null) { throw new Error('unreadable time'); }
      close = close || DAY_MINUTES;
      return function (regular) {
        return regular.filter(function (r) { return r.start < close; }).map(function (r) {
          return { start: r.start, end: Math.min(r.end, close) };
        });
      };
    }

    var ranges = tidyRanges(value.split(',').map(function (piece) {
      var ends = piece.split(/\s*[-–—]\s*|\s+to\s+/i);
      var start = ends.length === 2 ? readClockTime(ends[0]) : null;
      var end = ends.length === 2 ? readClockTime(ends[1]) : null;
      if (start === null || end === null) { throw new Error('unreadable hours'); }
      return { start: start, end: end || DAY_MINUTES }; // midnight at the end is the end of the day
    }));
    return function () { return ranges; };
  }

  function regularHours(branch, day) {
    return branch.hours[weekday(day)];
  }

  // Hours for one date, with holiday hours applied. A branch's own line beats "All branches".
  function hoursOn(branch, day) {
    var regular = regularHours(branch, day);
    var holiday = holidays.get(day);
    var rule = holiday && (holiday.branches.get(branch.no) || holiday.all);
    return rule ? rule(regular) : regular;
  }

  function sameHours(a, b) {
    return a.length === b.length && a.every(function (range, i) {
      return range.start === b[i].start && range.end === b[i].end;
    });
  }


  /* ---------- Wording ---------- */

  function timeText(minute) {
    if (minute % DAY_MINUTES === 0) { return 'midnight'; }
    var hour = Math.floor(minute / 60);
    return (hour % 12 || 12) + ':' + String(minute % 60).padStart(2, '0') + (hour < 12 ? ' AM' : ' PM');
  }

  function hoursText(ranges) {
    if (!ranges.length) { return 'Closed'; }
    if (ranges[0].start === 0 && ranges[0].end === DAY_MINUTES) { return 'Open 24 hours'; }
    return ranges.map(function (r) { return timeText(r.start) + ' – ' + timeText(r.end); }).join(', ');
  }

  // "5:00 PM ET", "tomorrow at 7:00 AM ET", "Monday at 7:00 AM ET".
  // A week or more out the weekday alone would mislead, so the date is used.
  function whenText(branch, today, day, minute) {
    var time = timeText(minute) + ' ' + ZONE_LABELS[branch.tz];
    var away = day - today;
    if (away === 0) { return time; }
    if (away === 1) { return 'tomorrow at ' + time; }
    return (away < 7 ? DAY_NAMES[weekday(day)] : shortDate(day)) + ' at ' + time;
  }

  function phoneText(digits) {
    return '(' + digits.slice(0, 3) + ') ' + digits.slice(3, 6) + '-' + digits.slice(6);
  }


  /* ---------- Open or closed ---------- */

  function findStatus(branch, now) {
    if (branch.temp) { return { kind: 'temp', text: 'Temporarily closed' }; }

    var current = hoursOn(branch, now.day).find(function (r) {
      return r.start <= now.minute && now.minute < r.end;
    });
    return current ? openStatus(branch, now, current.end) : closedStatus(branch, now);
  }

  function openStatus(branch, now, end) {
    var day = now.day;
    // Open through midnight? Follow it into the next day.
    while (end === DAY_MINUTES) {
      var next = hoursOn(branch, day + 1)[0];
      if (!next || next.start !== 0) { break; }
      day += 1;
      end = next.end;
      if (day - now.day > OPEN_LOOKAHEAD) { return { kind: 'open', text: 'Open 24 hours' }; }
    }
    var left = (day - now.day) * DAY_MINUTES + end - now.minute;
    var when = whenText(branch, now.day, day, end);
    return left > SOON_MINUTES
      ? { kind: 'open', text: 'Open until ' + when }
      : { kind: 'soon', text: 'Closing soon: open until ' + when };
  }

  function closedStatus(branch, now) {
    for (var day = now.day; day <= now.day + CLOSED_LOOKAHEAD; day += 1) {
      var next = hoursOn(branch, day).find(function (r) {
        return day > now.day || r.start > now.minute;
      });
      if (next) { return { kind: 'closed', text: 'Closed until ' + whenText(branch, now.day, day, next.start) }; }
    }
    return { kind: 'closed', text: 'Closed' };
  }

  // Lines for the Holiday hours box.
  function holidayLines(branch, today) {
    var lines = [];
    for (var day = today; day <= today + HOLIDAY_DAYS; day += 1) {
      var hours = hoursOn(branch, day);
      if (!sameHours(hours, regularHours(branch, day))) {
        lines.push(shortDate(day) + ': ' + hoursText(hours));
      }
    }
    return lines;
  }


  /* ---------- Reading the data blocks ---------- */

  function blockText(id) {
    var block = document.getElementById(id);
    return block ? block.textContent : '';
  }

  // The holiday block is typed by hand, so mend the usual slips before giving up:
  // curly quotes, an extra comma after the last line, a missing comma between lines.
  function parseHandTyped(text) {
    try {
      return JSON.parse(text);
    } catch (error) {
      var mended = JSON.parse(text
        .replace(/[“”]/g, '"')
        .replace(/(["}])(\s*\n\s*)(?=")/g, '$1,$2')
        .replace(/,(\s*})/g, '$1'));
      report('the holiday-data block has a punctuation mistake. It was read anyway; please fix it.', error.message);
      return mended;
    }
  }

  function loadHolidays() {
    var data;
    try {
      data = parseHandTyped(blockText('holiday-data'));
    } catch (error) {
      report('the holiday-data block cannot be read, so NO holiday hours are showing.', error.message);
      return;
    }

    var known = new Set(branches.map(function (b) { return b.no; }));

    Object.keys(data).forEach(function (dateText) {
      var m = /^\s*(\d{1,2})\/(\d{1,2})\/(\d{4})\s*$/.exec(dateText);
      var day = m && dayNumber(Number(m[3]), Number(m[1]), Number(m[2]));
      if (!day) {
        report('holiday date "' + dateText + '" is not a date like 11/26/2026. Skipped.');
        return;
      }
      var entry = { all: null, branches: new Map() };
      Object.keys(data[dateText]).forEach(function (key) {
        if (/^\s*holiday\s*$/i.test(key)) { return; } // the name is there for whoever edits the block
        var everyone = /^\s*all\s+branches\s*$/i.test(key);
        var number = /^\s*(\d+)\b/.exec(key);
        var where = 'holiday hours for ' + dateText + ', "' + key + '": ';
        if (!everyone && !number) {
          report(where + 'start the line with "All branches" or a branch number. Skipped.');
          return;
        }
        if (number && !known.has(Number(number[1]))) {
          report(where + 'no branch with that number is showing on the page.');
        }
        try {
          var rule = readHolidayRule(data[dateText][key]);
          if (everyone) { entry.all = rule; } else { entry.branches.set(Number(number[1]), rule); }
        } catch (error) {
          report(where + '"' + data[dateText][key] + '" was skipped, ' + error.message + '.');
        }
      });
      holidays.set(day, entry);
    });
  }

  function readBranch(record) {
    var codes = (record.services || []).map(function (code) { return OLD_SERVICE_CODES[code] || code; });
    var branch = {
      no: Number(record.no),
      name: String(record.name),
      street: record.street || '',
      city: String(record.city),
      state: String(record.state),
      stateName: STATE_NAMES[record.state] || String(record.state),
      zip: String(record.zip),
      phone: String(record.phone || ''),
      url: record.url || '',
      tz: record.tz,
      temp: record.status === 'TEMP',
      note: record.note || '',
      services: Array.from(serviceLabels.keys()).filter(function (code) { return codes.includes(code); }),
      hours: null,
      status: null,
      card: null
    };
    if (!branch.temp) {
      try {
        if (!ZONE_LABELS[branch.tz]) { throw new Error('time zone "' + branch.tz + '" is not Eastern or Central'); }
        branch.hours = FEED_DAYS.map(function (key) { return readFeedHours((record.hours || {})[key]); });
      } catch (error) {
        // Better no hours than wrong ones. The address and phone still show.
        report('branch ' + branch.no + ' is showing without hours: ' + error.message + '.');
      }
    }
    return branch;
  }

  function loadBranches() {
    JSON.parse(blockText('branch-data')).branches.forEach(function (record) {
      if (record.status !== 'ACTIVE' && record.status !== 'TEMP') { return; }
      branches.push(readBranch(record));
    });
    branches.sort(function (a, b) {
      return a.stateName.localeCompare(b.stateName, 'en') ||
        a.city.localeCompare(b.city, 'en') ||
        a.name.localeCompare(b.name, 'en') ||
        a.no - b.no;
    });
  }


  /* ---------- Cards ---------- */

  function field(card, name) {
    return card.querySelector('[data-field="' + name + '"]');
  }

  function textElement(tag, text) {
    var element = document.createElement(tag);
    element.textContent = text;
    return element;
  }

  // Everything on a card that does not depend on the time.
  function buildCard(branch) {
    var card = cardTemplate.content.querySelector('.branch-card').cloneNode(true);

    field(card, 'name').textContent = branch.name;
    field(card, 'name').href = branch.url;
    field(card, 'no').textContent = branch.no;
    field(card, 'street').textContent = branch.street;
    field(card, 'citystate').textContent = branch.city + ', ' + branch.state + ' ' + branch.zip;

    var phone = field(card, 'phone');
    if (/^\d{10}$/.test(branch.phone)) {
      phone.textContent = phoneText(branch.phone);
      phone.href = 'tel:+1' + branch.phone;
    } else {
      phone.textContent = branch.phone;
      phone.removeAttribute('href');
    }

    branch.services.forEach(function (code) {
      field(card, 'services').append(textElement('li', serviceLabels.get(code)));
    });
    if (!branch.services.length) { field(card, 'services').remove(); }

    if (branch.temp && branch.note) {
      field(card, 'note').textContent = branch.note;
      field(card, 'note').hidden = false;
    }

    if (branch.hours) {
      WEEK_ORDER.forEach(function (dayIndex) {
        var row = document.createElement('tr');
        var heading = textElement('th', DAY_NAMES[dayIndex]);
        heading.scope = 'row';
        row.dataset.day = dayIndex;
        row.append(heading, textElement('td', hoursText(branch.hours[dayIndex])));
        field(card, 'hours').append(row);
      });
    } else {
      card.querySelector('.branch-hours').remove();
    }
    return card;
  }

  // Everything that does. Touches the page only where something changed.
  function updateCard(branch, now) {
    var line = field(branch.card, 'status');
    if (!branch.temp && !branch.hours) {
      line.hidden = true;
      return;
    }

    var status = findStatus(branch, now);
    if (!branch.status || branch.status.text !== status.text || branch.status.kind !== status.kind) {
      line.textContent = status.text;
      line.className = 'branch-status branch-status--' + status.kind;
      branch.status = status;
    }

    if (branch.temp || branch.shownDay === now.day) { return; }
    branch.shownDay = now.day;

    field(branch.card, 'hours').querySelectorAll('tr').forEach(function (row) {
      var isToday = Number(row.dataset.day) === weekday(now.day);
      row.classList.toggle('is-today', isToday);
      if (isToday) { row.setAttribute('aria-current', 'date'); } else { row.removeAttribute('aria-current'); }
    });

    var lines = holidayLines(branch, now.day);
    var box = field(branch.card, 'holiday');
    box.querySelector('ul').replaceChildren.apply(box.querySelector('ul'), lines.map(function (text) {
      return textElement('li', text);
    }));
    box.hidden = !lines.length;
  }

  function updateClock() {
    var ms = previewTime === null ? Date.now() : previewTime;
    var clocks = {};
    branches.forEach(function (branch) {
      var now = null;
      if (branch.hours) {
        now = clocks[branch.tz] || (clocks[branch.tz] = clockIn(branch.tz, ms));
      }
      updateCard(branch, now);
    });
    showMatches(); // a branch that just opened or closed may enter or leave "Open now"
  }

  function scheduleNextMinute() {
    // Just past the minute, so an early timer cannot land on the wrong side of it.
    setTimeout(function () {
      updateClock();
      scheduleNextMinute();
    }, MINUTE_MS - Date.now() % MINUTE_MS + 50);
  }


  /* ---------- Filters ---------- */

  // Ignores case, and treats the long dash in "Atlanta – Chamblee" as a typed hyphen.
  function searchable(text) {
    return text.toLowerCase().replace(/[‐-―]/g, '-').replace(/\s+/g, ' ').trim();
  }

  function matches(branch) {
    var q = searchable(filters.q);
    if (q && !searchable(branch.name).includes(q) && !searchable(branch.city).includes(q) &&
        !branch.zip.startsWith(q) && !String(branch.no).startsWith(q)) {
      return false;
    }
    if (filters.state && branch.state !== filters.state) { return false; }
    if (!filters.services.every(function (code) { return branch.services.includes(code); })) { return false; }
    return !filters.open || Boolean(branch.status && (branch.status.kind === 'open' || branch.status.kind === 'soon'));
  }

  // Adds and removes cards in place, so focus and expanded hours survive.
  function showMatches() {
    var shown = 0;
    var changed = !countLine.firstChild;
    var place = list.firstElementChild;

    branches.forEach(function (branch) {
      var card = branch.card;
      var listed = card === place;
      if (listed) { place = place.nextElementSibling; }
      if (matches(branch)) {
        shown += 1;
        if (!listed) { list.insertBefore(card, place); changed = true; }
      } else if (listed) {
        card.remove();
        changed = true;
      }
    });

    list.hidden = shown === 0;
    emptyBlock.hidden = shown !== 0;
    if (changed) {
      // A new text node each time, so the count is announced even when the number is the same.
      countLine.replaceChildren('Showing ' + shown + ' of ' + branches.length + ' branches');
    }
  }

  function fillStateList() {
    var seen = new Set();
    branches.forEach(function (branch) { // already in state name order
      if (seen.has(branch.state)) { return; }
      seen.add(branch.state);
      stateSelect.add(new Option(branch.stateName, branch.state));
    });
  }

  function readControls() {
    filters = {
      q: searchBox.value.trim(),
      state: stateSelect.value,
      services: serviceBoxes.filter(function (box) { return box.checked; }).map(function (box) { return box.value; }),
      open: openBox.checked
    };
  }

  function fillControls() {
    // Leave the box alone if only its outer spaces differ; someone may be typing in it.
    if (searchBox.value.trim() !== filters.q) { searchBox.value = filters.q; }
    stateSelect.value = filters.state;
    serviceBoxes.forEach(function (box) { box.checked = filters.services.includes(box.value); });
    openBox.checked = filters.open;
  }


  /* ---------- The address bar ---------- */

  // The query string is handled as text, not with URLSearchParams, which would
  // re-encode campaign tags and the preview time when a filter changes.
  function rawParams() {
    return location.search.slice(1).split('&').filter(Boolean).map(function (text) {
      var equals = text.indexOf('=');
      return {
        text: text,
        name: equals < 0 ? text : text.slice(0, equals),
        value: equals < 0 ? '' : text.slice(equals + 1)
      };
    });
  }

  function decode(value, plusIsSpace) {
    try {
      return decodeURIComponent(plusIsSpace ? value.replace(/\+/g, ' ') : value);
    } catch (error) {
      return ''; // a broken % code
    }
  }

  function readUrl() {
    var found = {};
    rawParams().forEach(function (p) {
      if (!(p.name in found)) { found[p.name] = decode(p.value, true); }
    });
    var state = found.state || '';
    var codes = (found.services || '').split(',').map(function (code) { return OLD_SERVICE_CODES[code] || code; });
    filters = {
      q: (found.q || '').trim(),
      state: branches.some(function (b) { return b.state === state; }) ? state : '',
      services: Array.from(serviceLabels.keys()).filter(function (code) { return codes.includes(code); }),
      open: found.open === '1'
    };
  }

  function writeUrl() {
    clearTimeout(urlRetry);
    urlRetry = null;

    var params = rawParams().filter(function (p) { return !FILTER_PARAMS.includes(p.name); })
      .map(function (p) { return p.text; });
    if (filters.q) { params.push('q=' + encodeURIComponent(filters.q)); }
    if (filters.state) { params.push('state=' + encodeURIComponent(filters.state)); }
    if (filters.services.length) { params.push('services=' + filters.services.map(encodeURIComponent).join(',')); }
    if (filters.open) { params.push('open=1'); }

    var search = params.length ? '?' + params.join('&') : '';
    if (search === location.search) { return; }
    try {
      history.replaceState(history.state, '', location.href.split(/[?#]/)[0] + search + location.hash);
    } catch (error) {
      // Safari limits how often a page may do this. Fast typing can reach the limit.
      urlRetry = setTimeout(writeUrl, URL_RETRY_MS);
    }
  }


  /* ---------- Start ---------- */

  function controlsChanged() {
    readControls();
    writeUrl();
    showMatches();
  }

  function clearFilters() {
    filters = { q: '', state: '', services: [], open: false };
    searchBox.value = '';
    fillControls();
    writeUrl();
    showMatches();
    searchBox.focus();
  }

  function applyUrl() {
    if (urlRetry !== null) { return; } // the page is ahead of the address bar
    readUrl();
    fillControls();
    writeUrl();      // drops filter values that were not valid
    showMatches();
  }

  function start() {
    try {
      loadBranches();
    } catch (error) {
      report('the branch feed cannot be read.', error.message);
      countLine.textContent = 'The branch list is not available right now. ' +
        'Call customer service at (800) 555-0142 and we will find the nearest branch for you.';
      return;
    }
    loadHolidays();
    fillStateList();
    branches.forEach(function (branch) { branch.card = buildCard(branch); });

    previewTime = readPreviewTime();
    readUrl();
    fillControls();
    writeUrl();
    updateClock();

    form.addEventListener('input', controlsChanged);
    form.addEventListener('change', controlsChanged);
    form.addEventListener('submit', function (event) { event.preventDefault(); }); // Enter in the search box
    document.querySelectorAll('[data-action="clear"]').forEach(function (button) {
      button.addEventListener('click', clearFilters);
    });

    // Back and Forward, including browsers that refill the form from memory.
    window.addEventListener('popstate', applyUrl);
    window.addEventListener('pageshow', applyUrl);

    if (previewTime === null) {
      scheduleNextMinute();
      // Timers stall in background tabs and on sleeping phones; catch up on return.
      document.addEventListener('visibilitychange', function () {
        if (!document.hidden) { updateClock(); }
      });
    }
  }

  start();
}());
```

## locations.html

[Open the file](output/locations.html) · web page, 35 KB

```
Branch Locations | Hollins-Reade Supply Company 

 Skip to main content 

     Hollins-Reade Supply 

          Products 

          Services 

          Locations 

          Open an Account 

          My Account 

    Home  / Locations 
   
     Branch locations

     Counter hours, holiday hours and services for our branches in Alabama, Florida, Georgia, South Carolina and Tennessee. All times are local to the branch.

     The branch finder needs JavaScript. Call customer service at  (800) 555-0142  and we will find the nearest branch for you.

         City, ZIP or branch number 

         State 
         
           All states 

         Services 
             Will call pickup 
             Jobsite delivery 
             HVAC parts counter 
             Water heaters 
             Pipe cutting and threading 
             Fixture showroom 
             Waterworks 
             After-hours lockers 

           Open now 

       Clear filters 

       Branches

         No branches match those filters.

         Clear filters 

   © 2026 Hollins-Reade Supply Company, Atlanta, Georgia

     Branch   

       Holiday hours

       Regular hours
```

## site.css

[Open the file](output/site.css) · style sheet, 6 KB

```
/* ==========================================================================
   hollinsreade.com  |  site.css  |  build 2026.10.2
   Components used on /locations are at the bottom of the file.
   ========================================================================== */
:root {
  --navy: #14304d;
  --navy-dark: #0c2036;
  --rust: #a8431a;
  --ink: #22282e;
  --muted: #55606b;
  --line: #cfd6dd;
  --wash: #f3f5f7;
  --green: #17633a;
  --amber: #7a4b00;
  --red: #98211d;
  --radius: 4px;
  --font: "Open Sans", "Segoe UI", Arial, sans-serif;
}

*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }

body { margin: 0; font: 400 1rem/1.5 var(--font); color: var(--ink); background: #fff; }
a { color: var(--navy); }
a:hover { color: var(--rust); }
:focus-visible { outline: 3px solid var(--rust); outline-offset: 2px; }
h1, h2, h3 { line-height: 1.2; color: var(--navy-dark); margin: 0 0 .5rem; }
h1 { font-size: 2rem; }
h2 { font-size: 1.375rem; }

.wrap { max-width: 1180px; margin: 0 auto; padding: 0 1.25rem; }
.visually-hidden { position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0; }
.skip-link { position: absolute; left: -999px; top: 0; background: #fff; padding: .5rem 1rem; z-index: 10; }
.skip-link:focus { left: 0; }

/* Masthead ---------------------------------------------------------------- */
.masthead { background: var(--navy); color: #fff; }
.masthead .wrap { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 2rem; padding-top: .875rem; padding-bottom: .875rem; }
.masthead a { color: #fff; text-decoration: none; }
.masthead a:hover { text-decoration: underline; }
.masthead :focus-visible { outline-color: #fff; }
.masthead__logo { font-weight: 700; font-size: 1.25rem; }
.masthead nav ul { display: flex; flex-wrap: wrap; gap: .25rem 1.5rem; list-style: none; margin: 0; padding: 0; }
.masthead nav a[aria-current] { border-bottom: 3px solid #f0a27f; padding-bottom: 2px; }

.breadcrumb { font-size: .875rem; padding: .75rem 0; color: var(--muted); }
.page-intro { max-width: 46rem; margin-bottom: 1.5rem; }

/* Buttons and fields ------------------------------------------------------ */
.btn { font: 600 1rem/1 var(--font); padding: .75rem 1.125rem; border-radius: var(--radius); border: 1px solid var(--navy); background: var(--navy); color: #fff; cursor: pointer; }
.btn:hover { background: var(--navy-dark); }
.btn--quiet { background: #fff; color: var(--navy); }
.btn--quiet:hover { background: var(--wash); }
.field label, .field legend { display: block; font-weight: 600; margin-bottom: .25rem; padding: 0; }
.field input[type="search"], .field select { width: 100%; font: inherit; padding: .5rem .625rem; min-height: 44px; border: 1px solid #7b8794; border-radius: var(--radius); background: #fff; color: inherit; }
.field__hint { font-size: .875rem; color: var(--muted); margin: .25rem 0 0; }
.check { display: flex; align-items: center; gap: .5rem; min-height: 32px; }
.field .check { display: flex; font-weight: 400; margin: 0; }
.check input { width: 1.25rem; height: 1.25rem; margin: 0; accent-color: var(--navy); }

/* Branch finder: filter panel --------------------------------------------- */
.finder { display: grid; gap: 1.5rem; padding-bottom: 3rem; }
.finder__filters { background: var(--wash); border: 1px solid var(--line); border-radius: var(--radius); padding: 1.25rem; display: grid; gap: 1.25rem; align-content: start; }
.finder__filters fieldset { border: 0; margin: 0; padding: 0; min-width: 0; }
.finder__bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: .5rem; margin-bottom: 1rem; }
.finder__count { margin: 0; font-weight: 600; }
@media (min-width: 860px) {
  .finder { grid-template-columns: 290px 1fr; }
}

/* Branch finder: cards ----------------------------------------------------- */
.branch-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); align-items: start; }
.branch-card { border: 1px solid var(--line); border-radius: var(--radius); padding: 1.125rem; background: #fff; }
.branch-card__name { font-size: 1.125rem; margin: 0; }
.branch-card__number { margin: 0 0 .625rem; font-size: .875rem; color: var(--muted); }
.branch-card__address { font-style: normal; margin: .75rem 0 .25rem; }
.branch-card__address span { display: block; }
.branch-card__phone { display: inline-block; font-weight: 600; padding: .25rem 0; }
.branch-card__note { margin: .5rem 0 0; font-size: .9375rem; }

.branch-status { margin: 0; font-weight: 600; padding-left: .625rem; border-left: 5px solid var(--muted); }
.branch-status--open   { color: var(--green); border-color: var(--green); }
.branch-status--soon   { color: var(--amber); border-color: #d18a1b; }
.branch-status--closed { color: var(--red);   border-color: var(--red); }
.branch-status--temp   { color: var(--ink);   border-color: var(--ink); }

.branch-holiday { margin-top: .75rem; background: #fdf3ea; border: 1px solid #ecc9ae; border-radius: var(--radius); padding: .625rem .75rem; font-size: .9375rem; }
.branch-holiday__title { font-weight: 700; margin: 0; }
.branch-holiday ul { list-style: none; margin: .25rem 0 0; padding: 0; }

.branch-services { list-style: none; display: flex; flex-wrap: wrap; gap: .375rem; margin: .75rem 0; padding: 0; font-size: .8125rem; }
.branch-services li { border: 1px solid var(--line); border-radius: 999px; padding: .125rem .625rem; background: var(--wash); }

.branch-hours summary { cursor: pointer; font-weight: 600; color: var(--navy); padding: .25rem 0; }
.branch-hours table { border-collapse: collapse; width: 100%; font-size: .875rem; margin-top: .375rem; }
.branch-hours th, .branch-hours td { text-align: left; vertical-align: top; padding: .25rem .375rem; border-top: 1px solid var(--line); }
.branch-hours th { font-weight: 400; width: 6.5rem; }
.branch-hours .is-today th, .branch-hours .is-today td { font-weight: 700; background: var(--wash); }

.finder__empty { border: 1px dashed #7b8794; border-radius: var(--radius); padding: 1.5rem; text-align: center; }
.finder__empty p { margin: 0 0 1rem; }

/* Footer ------------------------------------------------------------------- */
.site-footer { background: var(--wash); border-top: 1px solid var(--line); padding: 1.5rem 0; font-size: .875rem; color: var(--muted); }
```
