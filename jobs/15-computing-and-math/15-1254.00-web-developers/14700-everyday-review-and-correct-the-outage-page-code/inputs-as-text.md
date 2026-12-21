# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WS-014-B\_Browser\_Support\_Matrix.xlsx

[Open the file](inputs/WS-014-B_Browser_Support_Matrix.xlsx) · Excel workbook, 10 KB

**Sheet: Support matrix**

| WS-014-B  Browser Support Matrix |   |   |   |   |   |
|---|---|---|---|---|---|
| Reviewed January 30, 2026, by Jorge Rivera, Web Platform. Next review: April 2026. |   |   |   |   |   |
| Tier 1: at least 0.5% of sessions in the last three months, or installed on Company equipment used by customers. The version shown is the lowest supported; all later versions are included. |   |   |   |   |   |
| Browser | Platform | Lowest version | Tier | Engine | Basis |
| Chrome | Windows, macOS, ChromeOS | 109 | 1 | Blink | Customer center kiosks (28 units, Windows 8.1 image) are fixed at 109 until replaced in Q4 2026. Also older home PCs. |
| Edge | Windows, macOS | 109 | 1 | Blink | Same Windows versions as Chrome 109. |
| Firefox | Windows, macOS, Linux | 115 ESR | 1 | Gecko | Last version for Windows 7 and 8.1. Two county library systems use it on public PCs. |
| Safari | macOS | 15.6 | 1 | WebKit | macOS Catalina stops at 15.6. |
| Safari | iOS, iPadOS | 15.6 | 1 | WebKit | iPhone 6s, 7 and SE (1st gen.). Storm center iPad Air 2 units (40) run iPadOS 15.8. Every iOS browser uses this engine. |
| Chrome | Android | 109 | 1 | Blink |   |
| Samsung Internet | Android | 21 | 1 | Blink (Chromium 110) |   |
| Firefox | Android | 115 | 2 | Gecko | Below 0.5%. |
| Opera | Windows, macOS | 95 | 2 | Blink (Chromium 109) | Below 0.5%. |
| Internet Explorer | Windows | - | None | Trident | Support ended June 2022. Served a plain page with the outage phone number. |

**Sheet: Sessions Nov-Jan**

| Sessions on catoctinpotomac.com, November 2025 to January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source: web analytics export, January 30, 2026 (January counted to the 29th) |   |   |   |   |   |   |   |
| Browser | Platform | Version | Nov 2025 | Dec 2025 | Jan 2026 | Total | Share |
| Safari | iOS, iPadOS | 18 and later | 283687 | 338701 | 388468 | 1010856 | 0.2695 |
| Safari | iOS, iPadOS | 17 | 42330 | 45677 | 52533 | 140540 | 0.0375 |
| Safari | iOS, iPadOS | 16 | 18464 | 20886 | 23375 | 62725 | 0.0167 |
| Safari | iOS, iPadOS | 15.6 to 15.8 | 10917 | 12141 | 14410 | 37468 | 0.01 |
| Chrome | Android | 120 and later | 208610 | 239439 | 291015 | 739064 | 0.197 |
| Chrome | Android | 109 to 119 | 6823 | 7703 | 9264 | 23790 | 0.0063 |
| Samsung Internet | Android | 21 and later | 34697 | 37977 | 45176 | 117850 | 0.0314 |
| Chrome | Windows, macOS, ChromeOS | 120 and later | 252965 | 276514 | 331150 | 860629 | 0.2294 |
| Chrome | Windows, macOS, ChromeOS | 110 to 119 | 4190 | 4852 | 5473 | 14515 | 0.0039 |
| Chrome | Windows, macOS, ChromeOS | 109 | 8381 | 10141 | 11161 | 29683 | 0.0079 |
| Edge | Windows, macOS | 120 and later | 94029 | 102454 | 119579 | 316062 | 0.0843 |
| Edge | Windows, macOS | 109 to 119 | 6480 | 7268 | 7989 | 21737 | 0.0058 |
| Safari | macOS | 17 and later | 59289 | 67706 | 75172 | 202167 | 0.0539 |
| Safari | macOS | 16 | 6762 | 8191 | 9168 | 24121 | 0.0064 |
| Safari | macOS | 15.6 | 6082 | 7068 | 7985 | 21135 | 0.0056 |
| Firefox | Windows, macOS, Linux | 116 and later | 22209 | 24684 | 27519 | 74412 | 0.0198 |
| Firefox | Windows, macOS, Linux | 115 ESR | 5709 | 6127 | 7167 | 19003 | 0.0051 |
| Firefox | Android | all | 2204 | 2657 | 2909 | 7770 | 0.0021 |
| Opera | Windows, macOS | all | 1772 | 1947 | 2314 | 6033 | 0.0016 |
| Internet Explorer | Windows | 11 | 123 | 138 | 159 | 420 | 0.0001 |
| Other and unknown |   |   | 6169 | 6993 | 8155 | 21317 | 0.0057 |
| All sessions |   |   | 1081892 | 1229264 | 1440141 | 3751297 | 1 |

## WS-014\_Front-End\_Coding\_Standard\_Rev6.docx

[Open the file](inputs/WS-014_Front-End_Coding_Standard_Rev6.docx) · Word document, 41 KB

| Document            | WS-014, Revision 6                                                     |
|---------------------|------------------------------------------------------------------------|
| Owner               | Jorge Rivera, Manager, Web Platform                                    |
| Accessibility owner | Charlotte Rogers, Digital Accessibility Lead                           |
| Approved            | Rosa Hamilton, Director, Digital Customer Services, September 18, 2025 |
| Companion           | WS-014-B, Browser Support Matrix (workbook)                            |

#### 1. Scope

This standard applies to all HTML, CSS and JavaScript served to customers from a catoctinpotomac.com host, whether written by Company staff or by a supplier. Files on the static hosts are published as delivered. There is no build step, so nothing is transpiled, prefixed or bundled after review.

#### 2. Markup

**2.1** Pages conform to the HTML Living Standard and produce no errors in the Nu Html Checker. Obsolete presentational attributes and elements are not used.

**2.2** The html element carries a lang attribute. The character encoding, viewport and title are declared in the head.

**2.3** There is one h1. Heading levels follow the outline of the page and do not skip.

**2.4** The static hosts send the header below. Code must work under it. That rules out inline scripts, event-handler attributes and style attributes in the markup.

> Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data:; connect-src 'self'

**2.5** Anything the customer operates is a native control: a for navigation, button for actions, and the proper input type in forms.

**2.6** Images carry alt text that suits their purpose, and width and height attributes.

#### 3. Styles

**3.1** Classes carry the component prefix (ro- for the outage center). Rules are not written against IDs, and !important is not used.

**3.2** Colors come from the palette in Annex A, as custom properties. Tints for backgrounds may be mixed from palette colors.

**3.3** Stylesheets contain only valid properties and values. A vendor prefix is added where a Tier 1 browser needs one, with the standard property after it.

**3.4** A feature that some Tier 1 browser lacks is not used unless the page looks and works the same without it, or a fallback is given. Features that only refine the appearance, such as balanced headings, may be left to the browsers that have them.

**3.5** Nothing is loaded from third-party hosts. Source Sans 3 is served from /assets/css/brand-fonts.css, which is linked ahead of the page stylesheet. The file is on every Company host and is not part of a delivery.

**3.6** Pages work at 320 CSS pixels wide without sideways scrolling. Animation stops or is reduced when the customer asks for reduced motion.

#### 4. Scripts

**4.1** Scripts are external files, loaded with defer or as modules. They add nothing to the global scope and run in strict mode.

**4.2** const and let are used, not var. Comparisons use === and !==, except that == null may be used to test for null and undefined together.

**4.3** Syntax and built-in functions are limited to those that every Tier 1 browser has. Unsupported ones are rewritten. Polyfill libraries need the approval of Web Platform.

**4.4** Text from a service or from the customer is written to the page with textContent or an equivalent. It is never joined into markup.

**4.5** Services are called by path on the same host. Test and staging addresses do not appear in delivered code.

**4.6** Every request checks the response status, has a time limit, and tells the customer in plain words what to do when it fails. A form cannot be sent twice while a request is in progress, and what the customer typed is kept after a failure.

**4.7** Delivered files contain no console output and no commented-out code. Customer details are never logged.

#### 5. Accessibility

Pages meet WCAG 2.1 Level AA. The points below are those most often missed.

**5.1** Every field has a visible label tied to it. A placeholder is not a label. Related radio buttons sit in a fieldset with a legend. Required fields are marked in code as well as in text.

**5.2** Text has a contrast of at least 4.5:1, or 3:1 for large text. Field borders, icons and focus indicators have at least 3:1.

**5.3** Everything that can be operated works from the keyboard and shows a clear focus indicator.

**5.4** Errors are described in text next to the field, tied to the field in code, and never shown by color alone. After a failed attempt, focus goes to the first field in error.

**5.5** Messages that appear without a page load are announced to screen readers.

**5.6** Zoom is not limited.

**5.7** Data tables have a caption and header cells. Sortable columns use buttons and report the sort order with aria-sort.

**5.8** Fields about the customer carry the matching autocomplete value and bring up a suitable on-screen keyboard.

#### 6. Browser support

WS-014-B sets the lowest supported version of each browser. Tier 1 browsers get every function and the approved appearance. In Tier 2 browsers the content must be readable and forms must send; appearance may differ.

#### 7. Review before release

**7.1** A Web Platform developer reviews each delivery against this standard, corrects the files and completes a Code Review Record. Approved layout and wording are left alone except where a rule calls for a change. Text that a rule requires, such as a caption or an error message, is written by the reviewer.

**7.2** The record is a workbook with one row for each finding: number, file, line in the delivered file, rule, severity, finding, correction. The same fault in several places is one row listing all the lines. The record is headed with the delivery reviewed, the reviewer's role, the date and the disposition. It goes to the supplier, who brings the changes into their own source.

**7.3** Severities:

| **Severity** | **Meaning**                                                                                                                                                         |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Blocker      | On a Tier 1 browser, or under the security header, a function fails or safety information is lost; or the code exposes customer details or lets text run as markup. |
| Major        | The page works, but breaks a rule in section 5, is invalid, or departs from the approved appearance on a Tier 1 browser.                                            |
| Minor        | Any other departure from this standard.                                                                                                                             |

**7.4** Dispositions: Accepted (no Blocker or Major findings); Accepted as corrected (every Blocker and Major finding has been corrected in the reviewed files); Returned (a Blocker or Major finding needs work or a decision by the supplier).

#### Annex A. Palette

| **Name** | **Value** | **Use**                                                                                                                      |
|----------|-----------|------------------------------------------------------------------------------------------------------------------------------|
| Navy     | \#12355B  | Text, header and footer, text on Amber                                                                                       |
| Blue     | \#1F6FB2  | Links, secondary buttons, focus indicator on light backgrounds                                                               |
| Amber    | \#F2A33A  | Primary buttons and accents; focus indicator on Navy. Not used for text on light backgrounds, and not used under white text. |
| Slate    | \#4A5560  | Secondary text, field borders                                                                                                |
| Mist     | \#EEF2F6  | Page background, quiet fills                                                                                                 |
| Red      | \#B3261E  | Errors and danger panels                                                                                                     |
| Green    | \#27734A  | Success and crew-on-site status                                                                                              |
| White    | \#FFFFFF  | Panels, text on Navy and Red                                                                                                 |
| Rule     | \#D5DCE4  | Table rules                                                                                                                  |

#### Revision history

| **Rev.** | **Date**     | **Change**                                             |
|----------|--------------|--------------------------------------------------------|
| 6        | Oct 1, 2025  | Rule 3.5 added. Browser floors moved to WS-014-B.      |
| 5        | Feb 12, 2025 | WCAG 2.1 AA adopted for all customer pages.            |
| 4        | May 20, 2024 | Security header introduced on static hosts (rule 2.4). |

## areas-sample.json

[Open the file](inputs/areas-sample.json) · JSON data, 5 KB

```
{
  "updatedAt": "2026-02-03 17:40",
  "areas": [
    {
      "areaId": "DC-04",
      "areaName": "Brightwood and Takoma",
      "jurisdiction": "District of Columbia",
      "zips": ["20011", "20012"],
      "customersServed": 38214,
      "customersOut": 1260,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-03 21:00",
      "cause": "Tree on line"
    },
    {
      "areaId": "DC-05",
      "areaName": "Brookland",
      "jurisdiction": "District of Columbia",
      "zips": ["20017", "20018"],
      "customersServed": 21406,
      "customersOut": 312,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-03 23:30",
      "cause": "Equipment failure"
    },
    {
      "areaId": "DC-07",
      "areaName": "Deanwood and Benning",
      "jurisdiction": "District of Columbia",
      "zips": ["20019"],
      "customersServed": 24877,
      "customersOut": 2045,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-04 02:00",
      "cause": "Pole damaged"
    },
    {
      "areaId": "DC-08",
      "areaName": "Anacostia and Congress Heights",
      "jurisdiction": "District of Columbia",
      "zips": ["20020", "20032"],
      "customersServed": 39150,
      "customersOut": 884,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-04 06:00",
      "cause": "Ice on lines"
    },
    {
      "areaId": "DC-03",
      "areaName": "Palisades and Tenleytown",
      "jurisdiction": "District of Columbia",
      "zips": ["20016"],
      "customersServed": 18233,
      "customersOut": 97,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-03 19:45",
      "cause": "Tree on line"
    },
    {
      "areaId": "DC-02",
      "areaName": "Shaw and Adams Morgan",
      "jurisdiction": "District of Columbia",
      "zips": ["20001", "20009"],
      "customersServed": 47562,
      "customersOut": 18,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-03 20:15",
      "cause": "Underground cable"
    },
    {
      "areaId": "DC-06",
      "areaName": "Capitol Hill",
      "jurisdiction": "District of Columbia",
      "zips": ["20003"],
      "customersServed": 19845,
      "customersOut": 6,
      "crewStatus": "assessing",
      "estimatedRestoration": null,
      "cause": "Under investigation"
    },
    {
      "areaId": "MC-11",
      "areaName": "Silver Spring",
      "jurisdiction": "Montgomery County",
      "zips": ["20901", "20910"],
      "customersServed": 41377,
      "customersOut": 1733,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-04 00:30",
      "cause": "Ice on lines"
    },
    {
      "areaId": "MC-14",
      "areaName": "Colesville and White Oak",
      "jurisdiction": "Montgomery County",
      "zips": ["20904", "20905"],
      "customersServed": 32019,
      "customersOut": 2960,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-04 12:00",
      "cause": "Ice on lines"
    },
    {
      "areaId": "MC-15",
      "areaName": "Aspen Hill",
      "jurisdiction": "Montgomery County",
      "zips": ["20906"],
      "customersServed": 28564,
      "customersOut": 1418,
      "crewStatus": "assessing",
      "estimatedRestoration": null,
      "cause": "Ice on lines"
    },
    {
      "areaId": "MC-09",
      "areaName": "Bethesda",
      "jurisdiction": "Montgomery County",
      "zips": ["20814", "20817"],
      "customersServed": 36902,
      "customersOut": 205,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-03 20:00",
      "cause": "Tree on line"
    },
    {
      "areaId": "MC-07",
      "areaName": "Potomac Village",
      "jurisdiction": "Montgomery County",
      "zips": ["20854"],
      "customersServed": 19711,
      "customersOut": 3318,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-04 18:00",
      "cause": "Pole damaged"
    },
    {
      "areaId": "PG-21",
      "areaName": "College Park",
      "jurisdiction": "Prince George's County",
      "zips": ["20740"],
      "customersServed": 17280,
      "customersOut": 143,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-03 19:30",
      "cause": "Tree on line"
    },
    {
      "areaId": "PG-22",
      "areaName": "Adelphi and Langley Park",
      "jurisdiction": "Prince George's County",
      "zips": ["20783"],
      "customersServed": 20956,
      "customersOut": 67,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-03 22:00",
      "cause": "Equipment failure"
    },
    {
      "areaId": "PG-26",
      "areaName": "Suitland and District Heights",
      "jurisdiction": "Prince George's County",
      "zips": ["20746", "20747"],
      "customersServed": 30641,
      "customersOut": 951,
      "crewStatus": "onsite",
      "estimatedRestoration": "2026-02-04 01:15",
      "cause": "Ice on lines"
    },
    {
      "areaId": "PG-28",
      "areaName": "Largo and Upper Marlboro",
      "jurisdiction": "Prince George's County",
      "zips": ["20772", "20774"],
      "customersServed": 44908,
      "customersOut": 1576,
      "crewStatus": "assessing",
      "estimatedRestoration": null,
      "cause": "Ice on lines"
    },
    {
      "areaId": "PG-31",
      "areaName": "Fort Washington",
      "jurisdiction": "Prince George's County",
      "zips": ["20744"],
      "customersServed": 22395,
      "customersOut": 2214,
      "crewStatus": "assigned",
      "estimatedRestoration": "2026-02-04 15:30",
      "cause": "Tree on line"
    }
  ]
}
```

## cpe-logo.svg

[Open the file](inputs/cpe-logo.svg) · drawing (SVG), 1 KB

```
Catoctin Potomac 
   ENERGY
```

## handover-note.md

[Open the file](inputs/handover-note.md) · text, 3 KB

# Outage center page: handover note

Fenwick Row Digital for Catoctin Potomac Energy (CPE)
Build 0.9.3, delivered Friday, February 6, 2026
Contact: Josiah Vargas, josiah.vargas@fenwickrow.com

## Files

| File | Purpose |
| --- | --- |
| `report-outage.html` | The page |
| `report-outage.css` | Styles |
| `report-outage.js` | Outage list and report form |
| `cpe-logo.svg` | Reversed logo, supplied by CPE, 220 x 40 |
| `areas-sample.json` | One response from the areas feed, saved during the February 3 ice storm |

The page does not use the CMS. It is served from its own static host so that it
stays up in a storm, and the files go out exactly as they are in the folder.
Page address: `https://outages.catoctinpotomac.com/`. All five files sit in the
same directory.

## Services

Both services come from CPE's Outage Management System (OMS). In production they
are on the same host as the page, under `/api/outage/v2`. Build 0.9.3 still points
to our staging server, which is shut off outside our network.

### GET /api/outage/v2/areas

Rebuilt every five minutes. See `areas-sample.json`.

- Only areas with at least one customer out are listed.
- `updatedAt` and `estimatedRestoration` are Eastern time, `YYYY-MM-DD HH:MM`.
  Customers see the same clock time, with no time zone conversion.
- `estimatedRestoration` is `null` until a crew has assessed the damage.
- `crewStatus` is `assessing`, `assigned` or `onsite`.
- `areaName` and `cause` are typed in by dispatchers. `cause` is internal and is not
  shown to customers.

### POST /api/outage/v2/reports

JSON body. The names are fixed by OMS.

| Field | Type | Notes |
| --- | --- | --- |
| `problemType` | string | `out`, `partial`, `flicker`, `wire`, `pole` |
| `streetAddress` | string | Required |
| `zip` | string | Required, 5 digits |
| `phone` | string | Required, 10 digits, no punctuation |
| `accountNumber` | string | 10 digits, or an empty string |
| `noticedAt` | string or null | `YYYY-MM-DDTHH:MM` |
| `notes` | string | Up to 500 characters, may be empty |
| `smsOptIn` | boolean | |

Replies:

- `201` `{"reportId": "OR-26-0048213", "areaName": "Brookland", "estimatedRestoration": "2026-02-03 23:30"}`
  (`estimatedRestoration` may be `null`)
- `422` `{"errors": [{"field": "zip", "message": "We do not serve this ZIP code."}]}`
  The messages are written for customers and can be shown as they are.
- `503` during OMS maintenance, with an HTML body. Customers should be told to call
  1-888-555-0142.

## Status

- Layout and wording were approved by CPE Storm Communications on February 3.
- Checked by us in Chrome 144 and Safari 26 on macOS.
- The outage map was dropped from this release.

## report-outage.css

[Open the file](inputs/report-outage.css) · style sheet, 7 KB

```
/* ==========================================================
   Catoctin Potomac Energy - outage center
   Fenwick Row Digital, build 0.9.3
   ========================================================== */

@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap');

:root {
  --ro-navy: #12355b;
  --ro-blue: #1f6fb2;
  --ro-amber: #f2a33a;
  --ro-slate: #4a5560;
  --ro-mist: #eef2f6;
  --ro-red: #b3261e;
  --ro-green: #27734a;
  --ro-white: #ffffff;
  --ro-radius: 6px;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-padding-top: 5rem;
}

body {
  margin: 0;
  min-height: 100vh;
  min-height: 100dvh;
  background: var(--ro-mist);
  color: var(--ro-navy);
  font-family: 'Source Sans 3', 'Segoe UI', Arial, sans-serif;
  font-size: 1.0625rem;
  line-height: 1.5;
}

a {
  color: var(--ro-blue);
}

*:focus {
  outline: none;
}

.ro-skip {
  position: absolute;
  left: -999px;
  top: 0;
  z-index: 20;
  padding: 0.75rem 1rem;
  background: var(--ro-white);
}

.ro-skip:focus {
  left: 0;
}

/* ---------- Header ---------- */

.ro-header {
  position: sticky;
  top: 0;
  z-index: 10;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.5rem 2rem;
  padding: 0.75rem 1.5rem;
  background: rgba(18, 53, 91, 0.9);
  backdrop-filter: blur(8px);

  & a {
    color: var(--ro-white);
    text-decoration: none;
  }

  & img {
    display: block;
    height: 40px;
  }
}

.ro-header__nav {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 1.5rem;

  & a {
    padding: 0.5rem 0;
    font-weight: 600;

    &:hover {
      text-decoration: underline;
    }
  }
}

/* ---------- Page ---------- */

.ro-page {
  max-width: 1080px;
  margin: 0 auto;
  padding: 1.5rem;
}

h1 {
  margin: 0 0 1rem;
  font-size: 2.25rem;
  line-height: 1.15;
  text-wrap: balance;
}

.ro-notice {
  margin-bottom: 1.5rem;
  padding: 1rem 1.25rem;
  border-left: 6px solid var(--ro-amber);
  background: color-mix(in srgb, var(--ro-amber) 16%, white);
  font-color: var(--ro-navy);

  & ul {
    margin: 0.25rem 0 1rem;
    padding-left: 1.25rem;
  }
}

.ro-notice__lead {
  margin: 0;
  font-weight: 600;
}

.ro-panel {
  margin-bottom: 1.5rem;
  padding: 1.5rem;
  border-radius: var(--ro-radius);
  background: var(--ro-white);
  box-shadow: 0 1px 3px rgba(18, 53, 91, 0.18);
}

.ro-panel__title {
  margin: 0 0 1rem;
  font-size: 1.5rem;
  line-height: 1.25;
}

.ro-hint {
  color: #8e99a5;
  font-size: 0.9375rem;
}

/* ---------- Buttons ---------- */

.ro-btn {
  display: inline-block;
  padding: 0.625rem 1.25rem;
  border: 2px solid transparent;
  border-radius: var(--ro-radius);
  font: inherit;
  font-weight: 600;
  cursor: pointer;
  user-select: none;
}

.ro-btn--primary {
  background: var(--ro-amber);
  color: var(--ro-white);

  &:hover {
    background: color-mix(in srgb, var(--ro-amber) 85%, black);
  }
}

.ro-btn--quiet {
  border-color: var(--ro-blue);
  background: var(--ro-white);
  color: var(--ro-blue);

  &:hover {
    background: var(--ro-mist);
  }
}

/* ---------- Current outages ---------- */

.ro-toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.ro-tiles {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.ro-tile {
  padding: 0.875rem 1rem;
  border-radius: var(--ro-radius);
  background: var(--ro-mist);

  & .ro-tile__count {
    display: block;
    font-size: 1.75rem;
    font-weight: 700;
    line-height: 1.2;
  }

  & .ro-tile__name {
    color: var(--ro-slate);
  }
}

.ro-tablebox {
  container-type: inline-size;
}

#outageTable {
  width: 100% !important;
  border-collapse: collapse;

  & td {
    padding: 0.625rem 0.75rem;
    border-bottom: 1px solid #d5dce4;
    text-align: left;
    vertical-align: top;
  }

  & thead td {
    background: var(--ro-navy);
    color: var(--ro-white);
    font-weight: 600;
  }

  & .ro-num {
    text-align: right;
    font-variant-numeric: tabular-nums;
  }
}

.ro-sort {
  cursor: pointer;
  text-decoration: underline;
}

.ro-status {
  display: inline-block;
  padding: 0.125rem 0.625rem;
  border-radius: 999px;
  background: var(--ro-mist);
  font-size: 0.9375rem;
  font-weight: 600;
  white-space: nowrap;

  &.ro-status--onsite {
    background: color-mix(in srgb, var(--ro-green) 14%, white);
    color: var(--ro-green);
  }

  &.ro-status--assigned {
    background: color-mix(in srgb, var(--ro-blue) 12%, white);
    color: var(--ro-navy);
  }
}

/* Stack the table into cards when its box is narrow */
@container (max-width: 560px) {
  #outageTable thead {
    display: none;
  }

  #outageTable tr {
    display: block;
    padding: 0.5rem 0;
    border-bottom: 2px solid var(--ro-navy);
  }

  #outageTable td {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.25rem 0;
    border: 0;
    text-align: right;
  }

  #outageTable td::before {
    content: attr(data-label);
    color: var(--ro-slate);
    font-weight: 600;
    text-align: left;
  }
}

/* ---------- Report form ---------- */

.ro-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem 1.5rem;
  margin: 1.25rem 0;
}

.ro-field {
  & label {
    display: block;
    margin-bottom: 0.25rem;
    font-weight: 600;
  }

  & input,
  & textarea {
    width: 100%;
    padding: 0.625rem 0.75rem;
    border: 1px solid var(--ro-slate);
    border-radius: var(--ro-radius);
    background: var(--ro-white);
    color: var(--ro-navy);
    font: inherit;
  }

  & .ro-hint {
    display: block;
    margin-top: 0.25rem;
  }

  &.is-bad input {
    border-color: var(--ro-red);
  }
}

.ro-field--inline input {
  width: 14rem;
}

.ro-choice {
  display: block;
  padding: 0.375rem 0;

  & input {
    width: 1.125rem;
    height: 1.125rem;
    margin-right: 0.5rem;
    accent-color: var(--ro-blue);
    vertical-align: -0.125rem;
  }
}

.ro-danger {
  display: none;
  margin-top: 0.75rem;
  padding: 1rem 1.25rem;
  border-radius: var(--ro-radius);
  background: var(--ro-red);
  color: var(--ro-white);
}

.ro-problem:has(input[value='wire']:checked) .ro-danger {
  display: block;
}

#sendBtn {
  margin-top: 1rem;
}

.ro-spinner {
  width: 28px;
  height: 28px;
  margin-top: 1rem;
  border: 4px solid var(--ro-mist);
  border-top-color: var(--ro-blue);
  border-radius: 50%;
  animation: ro-spin 0.9s linear infinite;
}

@keyframes ro-spin {
  to {
    transform: rotate(360deg);
  }
}

.ro-confirm {
  margin-top: 1.25rem;
  padding: 1rem 1.25rem;
  border-left: 6px solid var(--ro-green);
  background: color-mix(in srgb, var(--ro-green) 10%, white);
}

/* ---------- Footer ---------- */

.ro-footer {
  padding: 1.5rem;
  background: var(--ro-navy);
  color: var(--ro-white);
  text-align: center;

  & p {
    margin: 0.25rem 0;
  }

  & a {
    margin: 0 0.5rem;
    color: var(--ro-white);
  }
}

/* ---------- Small screens ---------- */

@media (width <= 640px) {
  .ro-page {
    padding: 1rem;
  }

  h1 {
    font-size: 1.75rem;
  }

  .ro-panel {
    padding: 1rem;
  }

  .ro-tiles,
  .ro-grid {
    grid-template-columns: 1fr;
  }

  .ro-field--inline,
  .ro-field--inline input {
    width: 100%;
  }
}
```

## report-outage.html

[Open the file](inputs/report-outage.html) · web page, 6 KB

```
Report an outage | Catoctin Potomac Energy 

   Skip to main content 

       Current outages 
       Report an outage 
       Storm safety 

     Power outages

       If you see a downed wire, stay at least 30 feet away and call 911. Then call us.
         
           Do not touch anything the wire is touching.

           Keep children and pets indoors.

        Call 1-888-555-0142  

       Current outages

           Find my area by ZIP code 

         Refresh

         Loading outage information… 

                Area  
               County or district 
                Customers out  
               Status 
                Estimated restoration  

       No outages are recorded for that ZIP code. If your power is out, please report it below.

       Report an outage

       Fields marked * are required.

           What is the problem? * 
             My power is completely out 
             Part of my power is out 
             My lights are flickering or dim 
             A wire is down or sparking 
             A pole or transformer is damaged 

             Stay at least 30 feet away and call 911 now. 
            Treat every wire as live. After you have called 911, call us at 1-888-555-0142. You may also send this report.

             Street address * 

             ZIP code * 

             Phone number * 
             
             We call only if the crew needs to reach you. 

             Account number 
             
             10 digits, at the top right of your bill. 

             When did you notice it? 

           Text me updates about this outage 

         Send report 

     Catoctin Potomac Energy, Washington, DC. Emergencies and outages:  1-888-555-0142 , 24 hours a day.

      Privacy   Accessibility   Contact us
```

## report-outage.js

[Open the file](inputs/report-outage.js) · JavaScript code, 5 KB

```
/* Catoctin Potomac Energy - outage center
 * Fenwick Row Digital, build 0.9.3
 */

var API = 'https://outage-stg.fenwickrow.com/api/outage/v2';

var areas = [];
var sortKey = 'customersOut';
var sortDir = -1;

var STATUS_TEXT = {
  assessing: 'Assessing damage',
  assigned: 'Crew assigned',
  onsite: 'Crew on site'
};

function initPage() {
  loadAreas();
  // the feed is rebuilt every five minutes
  setInterval(loadAreas, 300000);
}

/* ---------- formatting ---------- */

// 12345 -> 12,345
function fmtNumber(n) {
  return String(n).replace(/(?<=\d)(?=(?:\d{3})+$)/g, ',');
}

// feed times arrive as "2026-02-03 18:30", Eastern
function fmtTime(value) {
  if (value == null) {
    return 'Not yet known';
  }
  return new Date(value).toLocaleString('en-US', {
    weekday: 'short',
    month: 'short',
    day: 'numeric',
    hour: 'numeric',
    minute: '2-digit'
  });
}

/* ---------- current outages ---------- */

async function loadAreas() {
  try {
    const res = await fetch(API + '/areas', { signal: AbortSignal.timeout(8000) });
    const data = await res.json();
    console.log('areas loaded', data);
    areas = data.areas;
    document.getElementById('updated').innerHTML = 'Updated ' + fmtTime(data.updatedAt);
    renderTiles();
    renderTable();
  } catch (err) {
    console.log(err);
  }
}

function renderTiles() {
  const groups = Object.groupBy(areas, a => a.jurisdiction);
  let html = '';
  for (const name in groups) {
    const out = groups[name].reduce((sum, a) => sum + a.customersOut, 0);
    html += `<div class="ro-tile"><span class="ro-tile__count">${fmtNumber(out)}</span><span class="ro-tile__name">${name}</span></div>`;
  }
  document.getElementById('tiles').innerHTML = html;
}

function sortBy(key) {
  if (key == sortKey) {
    sortDir = -sortDir;
  } else {
    sortKey = key;
    sortDir = key == 'customersOut' ? -1 : 1;
  }
  renderTable();
}

function compareAreas(a, b) {
  const x = a[sortKey];
  const y = b[sortKey];
  // areas with no estimate go last either way
  if (x == null || y == null) {
    return (x == null) - (y == null);
  }
  if (x == y) {
    return 0;
  }
  return (x > y ? 1 : -1) * sortDir;
}

function renderTable() {
  const zip = document.getElementById('zip').value.trim();
  const rows = areas
    .filter(a => zip.length < 5 || a.zips.includes(zip))
    .toSorted(compareAreas);

  let html = '';
  rows.forEach(a => {
    html += `<tr>
      <td data-label="Area">${a.areaName}</td>
      <td data-label="County or district">${a.jurisdiction}</td>
      <td data-label="Customers out" class="ro-num">${fmtNumber(a.customersOut)} of ${fmtNumber(a.customersServed)}</td>
      <td data-label="Status"><span class="ro-status ro-status--${a.crewStatus}">${STATUS_TEXT[a.crewStatus]}</span></td>
      <td data-label="Estimated restoration">${fmtTime(a.estimatedRestoration)}</td>
    </tr>`;
  });
  document.getElementById('outageRows').innerHTML = html;
  document.getElementById('noMatch').style.display = rows.length == 0 ? 'block' : 'none';
}

// function renderMap() {
//   var map = L.map('map').setView([38.95, -76.98], 10);
//   areas.forEach(function (a) {
//     L.circle([a.lat, a.lng], { radius: a.customersOut * 2 }).addTo(map);
//   });
// }

/* ---------- report form ---------- */

function checkForm(form) {
  var ok = true;
  var rules = {
    streetAddress: /\S{1,}/,
    zip: /^\d{5}$/,
    phone: /^\D*(\d\D*){10}$/,
    accountNumber: /^(\d{10})?$/
  };
  for (const name in rules) {
    const field = form.elements[name];
    const good = rules[name].test(field.value);
    field.parentNode.classList.toggle('is-bad', !good);
    if (!good) {
      ok = false;
    }
  }
  return ok;
}

async function sendReport(event) {
  event.preventDefault();
  const form = event.target;
  if (!checkForm(form)) {
    return;
  }

  const payload = Object.fromEntries(new FormData(form));
  payload.smsOptIn = form.elements.smsOptIn.checked;
  payload.phone = payload.phone.replace(/\D/g, '');
  payload.noticedAt = payload.noticedAt || null;
  console.log('sending report', payload);

  document.getElementById('spinner').style.display = 'block';

  const res = await fetch(API + '/reports', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  const reply = await res.json();

  document.getElementById('spinner').style.display = 'none';
  form.style.display = 'none';
  const box = document.getElementById('confirm');
  box.style.display = 'block';
  box.innerHTML = `<h3>Thank you. We have your report.</h3>
    <p>Report number <strong>${reply.reportId}</strong> for ${payload.streetAddress}.</p>
    <p>Area: ${reply.areaName}. Estimated restoration: ${fmtTime(reply.estimatedRestoration)}.</p>`;
}
```
