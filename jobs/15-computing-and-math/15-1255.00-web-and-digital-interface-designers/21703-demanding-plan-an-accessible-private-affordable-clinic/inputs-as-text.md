# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## brand\_quick\_reference.pdf

[Open the file](inputs/brand_quick_reference.pdf) · PDF, 3 KB

```
Brand quick reference
One-page version, March 2022
Saw Mill Run
Community Health Centers
Saw Mill Run
Community Health Centers
Color
Creek Teal
#2B9C9A
Buttons, links, icons
Slate
#22333B
Text, footer
Brick
#B5452C
Accents, alerts
Signal Gold
#F2B134
Highlights
Porch Cream
#F7F3EA
Backgrounds
Type
Bitter for headings
Source Sans 3 for everything else
Samples on this sheet are set in stand-in fonts.
Buttons
Find a location
White on Creek Teal. Sentence case.
Voice
Plain words, sixth-grade reading level.
Say "you" and "we". Say what to do first, then why.
Photos of our own patients and staff, with a signed release on file. No stock photos of stethoscopes.
```

## clinicslot\_accessibility\_report.pdf

[Open the file](inputs/clinicslot_accessibility_report.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
ClinicSlot Patient Booking 4.6  |  Accessibility Conformance Report  |  August 2025
1
ClinicSlot Accessibility Conformance Report
WCAG Edition, based on VPAT Version 2.5
Item
Detail
Product
ClinicSlot Patient Booking widget 4.6 (embedded and hosted page versions, same code)
Report date
August 18, 2025
Description
Lets patients choose a location, visit type, date and time, and sends the booking to the practice calendar
Contact
accessibility@clinicslot.com
Evaluation methods
Automated scan of three screens, manual keyboard review by the product team, VoiceOver on macOS
Standard
Web Content Accessibility Guidelines 2.1, Level A and Level AA
Languages
English, Spanish
Data agreement
Business associate agreement available to all practice customers
Summary statement. ClinicSlot is WCAG 2.1 AA compliant and is used by more than 900 practices. Items marked
Partially Supports are scheduled in our accessibility roadmap, with the rebuilt calendar planned for the third quarter
of 2026.
Table 1: Success Criteria, Level A
Criteria
Conformance level
Remarks and explanations
1.1.1 Non-text Content
Supports
Clinic logo has a text alternative.
1.2.1 Audio-only and Video-only (Prerecorded)
Not Applicable
1.2.2 Captions (Prerecorded)
Not Applicable
1.2.3 Audio Description or Media Alternative
(Prerecorded)
Not Applicable
1.3.1 Info and Relationships
Partially Supports
Calendar is built from generic containers. Day names
are not associated with dates.
1.3.2 Meaningful Sequence
Supports
1.3.3 Sensory Characteristics
Supports
1.4.1 Use of Color
Partially Supports
Open and full days differ by color only.
1.4.2 Audio Control
Not Applicable
2.1.1 Keyboard
Partially Supports
Form fields work from a keyboard. Dates and time slots
can be chosen by mouse or touch only.
2.1.2 No Keyboard Trap
Supports
2.1.4 Character Key Shortcuts
Not Applicable
2.2.1 Timing Adjustable
Does Not Support
A held slot is released after five minutes. No notice is
given.
2.2.2 Pause, Stop, Hide
Supports
2.3.1 Three Flashes or Below Threshold
Supports
2.4.1 Bypass Blocks
Not Applicable
Applies to the host page.
2.4.2 Page Titled
Supports
Frame title is "ClinicSlot".
2.4.3 Focus Order
Partially Supports
Focus returns to the top of the frame after a date is
chosen.
2.4.4 Link Purpose (In Context)
Supports
2.5.1 Pointer Gestures
Supports

--- page 2 of 2 ---
ClinicSlot Patient Booking 4.6  |  Accessibility Conformance Report  |  August 2025
2
Criteria
Conformance level
Remarks and explanations
2.5.2 Pointer Cancellation
Supports
2.5.3 Label in Name
Supports
2.5.4 Motion Actuation
Not Applicable
3.1.1 Language of Page
Supports
English and Spanish.
3.2.1 On Focus
Supports
3.2.2 On Input
Supports
3.3.1 Error Identification
Partially Supports
Missing fields are outlined in red. Text messages are
planned.
3.3.2 Labels or Instructions
Supports
4.1.1 Parsing
Supports
4.1.2 Name, Role, Value
Partially Supports
Time slots are not exposed as buttons to screen
readers.
Table 2: Success Criteria, Level AA
Criteria
Conformance level
Remarks and explanations
1.2.4 Captions (Live)
Not Applicable
1.2.5 Audio Description (Prerecorded)
Not Applicable
1.3.4 Orientation
Supports
1.3.5 Identify Input Purpose
Does Not Support
1.4.3 Contrast (Minimum)
Partially Supports
Placeholder text and disabled-looking open slots
measure 2.9:1.
1.4.4 Resize Text
Supports
1.4.5 Images of Text
Supports
1.4.10 Reflow
Does Not Support
Calendar needs 560 px of width. Scrolls sideways on
phones.
1.4.11 Non-text Contrast
Partially Supports
Field borders 1.8:1.
1.4.12 Text Spacing
Supports
1.4.13 Content on Hover or Focus
Supports
2.4.5 Multiple Ways
Not Applicable
2.4.6 Headings and Labels
Supports
2.4.7 Focus Visible
Partially Supports
Visible on fields, not on calendar.
3.1.2 Language of Parts
Supports
3.2.3 Consistent Navigation
Not Applicable
3.2.4 Consistent Identification
Supports
3.3.3 Error Suggestion
Partially Supports
See 3.3.1.
3.3.4 Error Prevention (Legal, Financial, Data)
Supports
Review step before submit.
4.1.3 Status Messages
Does Not Support
"Slot held" message is not announced.
Legal disclaimer. This document is provided for information only and describes the product on the report date. ClinicSlot makes no
warranty about its contents.
```

## component\_weights.json

[Open the file](inputs/component_weights.json) · JSON data, 6 KB

```
{
 "prepared_by": "Smallman Street Interactive",
 "project": "SMR-2026-01",
 "date": "2026-02-05",
 "method": "Compressed transfer size, first visit, 390 px wide phone profile. Main-thread time on a Moto G class phone.",
 "components": [
  {
   "id": "base",
   "name": "HTML and CSS",
   "transfer_kb": 34,
   "loads": "before main content",
   "main_thread_ms": 90,
   "hosts": [
    "self"
   ],
   "note": "Compiled utility CSS, all templates"
  },
  {
   "id": "js-core",
   "name": "Menu, language switcher and form helpers",
   "transfer_kb": 41,
   "loads": "before main content",
   "main_thread_ms": 120,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "logo",
   "name": "Logo, SVG",
   "transfer_kb": 4,
   "loads": "before main content",
   "main_thread_ms": 0,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "font-text",
   "name": "Source Sans 3, regular and semibold, Latin subset",
   "transfer_kb": 44,
   "loads": "before main content",
   "main_thread_ms": 10,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "font-full",
   "name": "Full brand set: Source Sans 3 x4, Bitter x2, Latin",
   "transfer_kb": 148,
   "loads": "before main content",
   "main_thread_ms": 25,
   "hosts": [
    "fonts.googleapis.com",
    "fonts.gstatic.com"
   ],
   "note": ""
  },
  {
   "id": "font-deva",
   "name": "Devanagari web font, 2 weights",
   "transfer_kb": 212,
   "loads": "before main content",
   "main_thread_ms": 35,
   "hosts": [
    "fonts.gstatic.com"
   ],
   "note": "Breaks conjuncts if cut down further"
  },
  {
   "id": "font-arab",
   "name": "Arabic web font, 2 weights",
   "transfer_kb": 164,
   "loads": "before main content",
   "main_thread_ms": 30,
   "hosts": [
    "fonts.gstatic.com"
   ],
   "note": ""
  },
  {
   "id": "photo",
   "name": "Top photo at phone width",
   "transfer_kb": 58,
   "loads": "before main content",
   "main_thread_ms": 15,
   "hosts": [
    "self"
   ],
   "note": "AVIF only in our standard pipeline"
  },
  {
   "id": "hero-video",
   "name": "Home background video, 40 s loop",
   "transfer_kb": 4180,
   "loads": "before main content",
   "main_thread_ms": 210,
   "hosts": [
    "player.vimeo.com"
   ],
   "note": ""
  },
  {
   "id": "carousel",
   "name": "Story carousel, 6 slides",
   "transfer_kb": 266,
   "loads": "before main content",
   "main_thread_ms": 240,
   "hosts": [
    "cdn.jsdelivr.net"
   ],
   "note": ""
  },
  {
   "id": "clinicslot",
   "name": "ClinicSlot booking widget",
   "transfer_kb": 1340,
   "loads": "before main content",
   "main_thread_ms": 890,
   "hosts": [
    "cdn.clinicslot.com",
    "www.google-analytics.com"
   ],
   "note": "iframe plus loader script. ClinicSlot controls the contents"
  },
  {
   "id": "map-live",
   "name": "Interactive map",
   "transfer_kb": 790,
   "loads": "after main content",
   "main_thread_ms": 520,
   "hosts": [
    "maps.googleapis.com"
   ],
   "note": ""
  },
  {
   "id": "map-static",
   "name": "Static map picture, one location",
   "transfer_kb": 31,
   "loads": "after main content",
   "main_thread_ms": 2,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "gtranslate",
   "name": "Google Translate drop-down",
   "transfer_kb": 236,
   "loads": "before main content",
   "main_thread_ms": 310,
   "hosts": [
    "translate.google.com",
    "translate.googleapis.com"
   ],
   "note": ""
  },
  {
   "id": "gtm-ga4",
   "name": "Tag manager and GA4",
   "transfer_kb": 200,
   "loads": "after main content",
   "main_thread_ms": 260,
   "hosts": [
    "www.googletagmanager.com",
    "www.google-analytics.com"
   ],
   "note": ""
  },
  {
   "id": "meta",
   "name": "Meta Pixel",
   "transfer_kb": 82,
   "loads": "after main content",
   "main_thread_ms": 140,
   "hosts": [
    "connect.facebook.net"
   ],
   "note": ""
  },
  {
   "id": "recording",
   "name": "PathReplay session recording",
   "transfer_kb": 143,
   "loads": "after main content",
   "main_thread_ms": 330,
   "hosts": [
    "rec.pathreplay.io"
   ],
   "note": ""
  },
  {
   "id": "consent",
   "name": "Cookie consent banner",
   "transfer_kb": 118,
   "loads": "before main content",
   "main_thread_ms": 150,
   "hosts": [
    "cdn.consentdeck.com"
   ],
   "note": ""
  },
  {
   "id": "analytics-s4",
   "name": "Privacy-configured analytics (S4)",
   "transfer_kb": 6,
   "loads": "after main content",
   "main_thread_ms": 10,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "form",
   "name": "Form script: validation and error summary",
   "transfer_kb": 22,
   "loads": "after main content",
   "main_thread_ms": 40,
   "hosts": [
    "self",
    "forms endpoint (S3)"
   ],
   "note": ""
  },
  {
   "id": "captcha",
   "name": "reCAPTCHA",
   "transfer_kb": 340,
   "loads": "after main content",
   "main_thread_ms": 420,
   "hosts": [
    "www.google.com",
    "www.gstatic.com"
   ],
   "note": ""
  },
  {
   "id": "honeypot",
   "name": "Hidden-field and timing spam filter",
   "transfer_kb": 1,
   "loads": "after main content",
   "main_thread_ms": 2,
   "hosts": [
    "self"
   ],
   "note": "Included in N1"
  },
  {
   "id": "chat",
   "name": "Live chat",
   "transfer_kb": 512,
   "loads": "after main content",
   "main_thread_ms": 380,
   "hosts": [
    "widget.careline-chat.com"
   ],
   "note": ""
  },
  {
   "id": "accesspal",
   "name": "AccessPal toolbar",
   "transfer_kb": 228,
   "loads": "before main content",
   "main_thread_ms": 290,
   "hosts": [
    "cdn.accesspal.io"
   ],
   "note": ""
  },
  {
   "id": "video-embed",
   "name": "YouTube embed, each",
   "transfer_kb": 640,
   "loads": "after main content",
   "main_thread_ms": 410,
   "hosts": [
    "www.youtube.com",
    "googleads.g.doubleclick.net"
   ],
   "note": ""
  },
  {
   "id": "social",
   "name": "Social feed",
   "transfer_kb": 910,
   "loads": "after main content",
   "main_thread_ms": 470,
   "hosts": [
    "cdn.feedwall.app",
    "connect.facebook.net"
   ],
   "note": ""
  },
  {
   "id": "directory",
   "name": "Provider directory, first 12 cards",
   "transfer_kb": 172,
   "loads": "after main content",
   "main_thread_ms": 110,
   "hosts": [
    "self"
   ],
   "note": ""
  },
  {
   "id": "search",
   "name": "Site search",
   "transfer_kb": 18,
   "loads": "after main content",
   "main_thread_ms": 30,
   "hosts": [
    "self"
   ],
   "note": ""
  }
 ]
}
```

## content\_inventory.xlsx

[Open the file](inputs/content_inventory.xlsx) · Excel workbook, 20 KB

**Sheet: Documents**

| ID | File | Title | Linked from | Lang | Posted | Pages | Page type | Original | Words | Downloads, last 12 mo |
|---|---|---|---|---|---|---|---|---|---|---|
| D-001 | wic\_referral\_FINAL2.pdf | WIC Referral Form | /patients/forms | en | 2017-02-09 | 1 | form fields | scanned image | 190 | 412 |
| D-002 | b2s-fair-23.pdf | Back to School Fair 2023 | /events | en | 2023-07-18 | 1 | text | digital, untagged | 300 | 38 |
| D-003 | audit-fs-2019.pdf | Audited Financial Statements 2019 | /about/reports | en | 2020-10-19 | 33 | text | digital, untagged | 7006 | 1 |
| D-004 | SFDP-application\_NEP\_2023.pdf | Sliding Fee Discount Application (Nepali) | /patients/forms | ne | 2023-05-12 | 3 | form fields | scanned image | 540 | 178 |
| D-005 | board-min-2022-06.pdf | Board Minutes, June 2022 | /about/board | en | 2022-07-25 | 13 | text | digital, untagged | 3162 | 7 |
| D-006 | dental-hx\_SPA\_2024.pdf | Dental Consent and Health History (Spanish) | /patients/forms | es | 2024-03-25 | 3 | form fields | scanned image | 610 | 52 |
| D-007 | board-min-2023-12.pdf | Board Minutes, December 2023 | /about/board | en | 2024-01-17 | 6 | text | digital, untagged | 3885 | 0 |
| D-008 | neighbors\_winter2020.pdf | Neighbors newsletter, Winter 2020 | /news/newsletter | en | 2020-12-11 | 4 | text | digital, untagged | 2091 | 6 |
| D-009 | ROI-form-v2.pdf | Authorization to Release Medical Records | /patients/forms | en | 2017-10-12 | 2 | form fields | scanned image | 560 | 204 |
| D-010 | audit-fs-2023.pdf | Audited Financial Statements 2023 | /about/reports | en | 2024-10-17 | 34 | text | digital, untagged | 9418 | 4 |
| D-011 | SFDP-application\_SPA\_2022.pdf | Sliding Fee Discount Application (Spanish) | /patients/forms | es | 2022-01-17 | 3 | form fields | digital, untagged | 540 | 116 |
| D-012 | wic\_referral\_NEP\_2021.pdf | WIC Referral Form (Nepali) | /patients/forms | ne | 2021-09-09 | 1 | form fields | scanned image | 190 | 41 |
| D-013 | board-min-2022-01.pdf | Board Minutes, January 2022 | /about/board | en | 2022-02-08 | 11 | text | digital, untagged | 3777 | 5 |
| D-014 | board-min-2025-01.pdf | Board Minutes, January 2025 | /about/board | en | 2025-02-14 | 12 | text | digital, untagged | 4393 | 8 |
| D-015 | neighbors\_fall2019.pdf | Neighbors newsletter, Fall 2019 | /news/newsletter | en | 2019-10-15 | 4 | text | digital, untagged | 3265 | 34 |
| D-016 | 990\_2020.pdf | IRS Form 990, 2020 | /about/reports | en | 2021-11-07 | 39 | text | digital, untagged | 9733 | 2 |
| D-017 | volunteer-app.pdf | Volunteer Application | /patients/forms | en | 2019-03-13 | 2 | form fields | digital, untagged | 330 | 121 |
| D-018 | AnnualReport2018.pdf | Annual Report 2018 | /about/reports | en | 2019-04-25 | 18 | text | digital, untagged | 5610 | 73 |
| D-019 | board-min-2024-12.pdf | Board Minutes, December 2024 | /about/board | en | 2025-01-15 | 7 | text | digital, untagged | 4391 | 9 |
| D-020 | board-min-2023-01.pdf | Board Minutes, January 2023 | /about/board | en | 2023-02-14 | 10 | text | digital, untagged | 4019 | 5 |
| D-021 | board-min-2019-06.pdf | Board Minutes, June 2019 | /about/board | en | 2019-07-26 | 14 | text | scanned image | 4760 | 5 |
| D-022 | b2s-fair-25.pdf | Back to School Fair 2025 | /events | en | 2025-07-21 | 2 | text | digital, untagged | 476 | 21 |
| D-023 | board-min-2017-06.pdf | Board Minutes, June 2017 | /about/board | en | 2017-07-12 | 12 | text | scanned image | 4250 | 13 |
| D-024 | board-min-2017-12.pdf | Board Minutes, December 2017 | /about/board | en | 2018-01-22 | 7 | text | scanned image | 2243 | 13 |
| D-025 | board-min-2017-01.pdf | Board Minutes, January 2017 | /about/board | en | 2017-02-09 | 8 | text | scanned image | 2888 | 11 |
| D-026 | board-min-2019-03.pdf | Board Minutes, March 2019 | /about/board | en | 2019-04-08 | 10 | text | scanned image | 2114 | 0 |
| D-027 | telehealth-consent\_SPA\_2022.pdf | Telehealth Consent (Spanish) | /patients/forms | es | 2022-06-12 | 2 | form fields | scanned image | 520 | 117 |
| D-028 | board-min-2020-01.pdf | Board Minutes, January 2020 | /about/board | en | 2020-02-24 | 5 | text | digital, untagged | 3563 | 5 |
| D-029 | neighbors\_fall2021.pdf | Neighbors newsletter, Fall 2021 | /news/newsletter | en | 2021-10-22 | 4 | text | digital, untagged | 1560 | 4 |
| D-030 | neighbors\_summer2019.pdf | Neighbors newsletter, Summer 2019 | /news/newsletter | en | 2019-07-11 | 4 | text | digital, untagged | 1958 | 24 |
| D-031 | consent\_2019.pdf | Consent to Treatment | /patients/forms | en | 2019-11-04 | 2 | form fields | scanned image | 540 | 66 |
| D-032 | audit-fs-2020.pdf | Audited Financial Statements 2020 | /about/reports | en | 2021-10-23 | 31 | text | digital, untagged | 7863 | 4 |
| D-033 | telehealth-consent.pdf | Telehealth Consent | /patients/forms | en | 2021-01-15 | 2 | form fields | digital, untagged | 520 | 374 |
| D-034 | board-min-2025-09.pdf | Board Minutes, September 2025 | /about/board | en | 2025-10-20 | 11 | text | digital, untagged | 1908 | 4 |
| D-035 | minor\_auth\_scan.pdf | Caregiver Authorization for a Minor | /patients/forms | en | 2016-08-30 | 2 | form fields | scanned image | 360 | 355 |
| D-036 | CHNA-2022.pdf | Community Health Needs Assessment 2022 | /about/reports | en | 2022-06-30 | 70 | text | digital, untagged | 16310 | 54 |
| D-037 | board-min-2021-12.pdf | Board Minutes, December 2021 | /about/board | en | 2022-01-06 | 5 | text | digital, untagged | 2055 | 1 |
| D-038 | 990\_2017.pdf | IRS Form 990, 2017 | /about/reports | en | 2018-11-07 | 44 | text | scanned image | 13395 | 17 |
| D-039 | neighbors\_winter2019.pdf | Neighbors newsletter, Winter 2019 | /news/newsletter | en | 2019-12-17 | 6 | text | digital, untagged | 2091 | 46 |
| D-040 | ribbon.pdf | Beechview Ribbon Cutting programme | /events | en | 2018-10-05 | 1 | text | digital, untagged | 254 | 45 |
| D-041 | NPP\_2013.pdf | Notice of Privacy Practices | /wp-content/uploads | en | 2013-09-20 | 6 | text | digital, untagged | 2310 | 19 |
| D-042 | neighbors\_fall2024.pdf | Neighbors newsletter, Fall 2024 | /news/newsletter | en | 2024-10-23 | 8 | text | digital, untagged | 2346 | 29 |
| D-043 | RFP-2024-01.pdf | RFP 2024-01 Phone System | /about/reports | en | 2024-03-11 | 10 | text | digital, untagged | 2990 | 59 |
| D-044 | board-min-2024-01.pdf | Board Minutes, January 2024 | /about/board | en | 2024-02-19 | 9 | text | digital, untagged | 2150 | 13 |
| D-045 | board-min-2021-03.pdf | Board Minutes, March 2021 | /about/board | en | 2021-04-16 | 11 | text | digital, untagged | 3212 | 11 |
| D-046 | neighbors\_fall2025.pdf | Neighbors newsletter, Fall 2025 | /news/newsletter | en | 2025-10-22 | 6 | text | digital, untagged | 3224 | 24 |
| D-047 | neighbors\_winter2022.pdf | Neighbors newsletter, Winter 2022 | /news/newsletter | en | 2022-12-09 | 4 | text | digital, untagged | 1801 | 34 |
| D-048 | scan0047\_NEP\_2024.pdf | School and Sports Physical Form (Nepali) | /patients/forms | ne | 2024-05-25 | 2 | form fields | scanned image | 380 | 389 |
| D-049 | board-min-2025-06.pdf | Board Minutes, June 2025 | /about/board | en | 2025-07-05 | 9 | text | digital, untagged | 4718 | 6 |
| D-050 | board-min-2020-12.pdf | Board Minutes, December 2020 | /about/board | en | 2021-01-10 | 11 | text | digital, untagged | 3633 | 1 |
| D-051 | after-hours.pdf | After-Hours and Emergency Guide | /patients/forms | en | 2022-12-07 | 1 | text | digital, untagged | 280 | 176 |
| D-052 | 990\_2021.pdf | IRS Form 990, 2021 | /about/reports | en | 2022-11-23 | 50 | text | digital, untagged | 12927 | 11 |
| D-053 | board-min-2021-01.pdf | Board Minutes, January 2021 | /about/board | en | 2021-02-19 | 10 | text | digital, untagged | 3914 | 14 |
| D-054 | new-patient-packet\_2026-01.pdf | New Patient Registration Packet | /patients/forms | en | 2026-01-12 | 6 | form fields | digital, untagged | 1150 | 1904 |
| D-055 | neighbors\_spring2023.pdf | Neighbors newsletter, Spring 2023 | /news/newsletter | en | 2023-04-17 | 4 | text | digital, untagged | 1305 | 28 |
| D-056 | audit-fs-2024.pdf | Audited Financial Statements 2024 | /about/reports | en | 2025-10-07 | 34 | text | digital, untagged | 7616 | 6 |
| D-057 | neighbors\_summer2024.pdf | Neighbors newsletter, Summer 2024 | /news/newsletter | en | 2024-07-09 | 8 | text | digital, untagged | 3129 | 30 |
| D-058 | AnnualReport2020.pdf | Annual Report 2020 | /about/reports | en | 2021-04-08 | 30 | text | digital, untagged | 3756 | 83 |
| D-059 | BH-intake-2023.pdf | Behavioral Health Intake | /patients/forms | en | 2023-11-02 | 4 | form fields | digital, untagged | 760 | 643 |

… (114 more rows in the original file)

**Sheet: Site sections**

| Section | Path | Items | Type | Last change | Notes |
|---|---|---|---|---|---|
| Home | / | 1 | Page | 2026-01 | Rotating banner, 5 slides |
| Locations | /locations/ | 7 | Page | 2025-11 | Hours are typed in three places |
| Services | /services/ | 16 | Page | 2025-09 |   |
| Patient information | /patients/ | 11 | Page | 2026-01 |   |
| Organization | /about/ | 9 | Page | 2025-08 |   |
| Provider profiles | /providers/ | 38 | Page | 2025-12 | 6 have left |
| News posts | /news/ | 612 | Page (HTML) | 2026-01 | 2011 to now. Nobody edits old ones. 571 are older than two years |
| Event listings | /events/ | 143 | Page (HTML) | 2025-12 | All past except two |
| Health tips blog | /tips/ | 74 | Page (HTML) | 2022-04 | Never reviewed by a clinician since posting |
| COVID-19 pages | /covid/ | 22 | Page (HTML) | 2022-11 |   |
| Patient videos | /videos/ | 31 | YouTube embeds | 2023-06 | YouTube automatic captions only |
| Documents | various | 173 | PDF | 2026-01 | See Documents tab |

**Sheet: Core pages**

| Pages we are carrying over for certain. Copy edit finished 4 Feb. Word counts are the new copy. |   |   |
|---|---|---|
| Group | Page | Words after edit (English) |
| Home | Home | 310 |
| Location | Carrick | 265 |
| Location | Brentwood | 240 |
| Location | Overbrook | 235 |
| Location | Beechview | 290 |
| Location | Knoxville | 245 |
| Location | Mt. Oliver Dental | 255 |
| Location | Homestead | 250 |
| Service | Adult primary care | 420 |
| Service | Children's health | 465 |
| Service | Prenatal and women's health | 510 |
| Service | Dental | 450 |
| Service | Behavioral health | 520 |
| Service | Addiction treatment (MOUD) | 495 |
| Service | HIV and STI testing | 430 |
| Service | Pharmacy | 380 |
| Service | Lab and vaccines | 340 |
| Service | Family planning | 445 |
| Service | Diabetes care | 410 |
| Service | Refugee health | 480 |
| Service | Eye screening | 290 |
| Service | Podiatry | 270 |
| Service | Telehealth | 365 |
| Service | School-based care | 350 |
| Patient information | New patients start here | 540 |
| Patient information | Sliding fee and paying for care | 690 |
| Patient information | Insurance and Medical Assistance help | 610 |
| Patient information | Billing and good faith estimates | 560 |
| Patient information | Getting your records | 380 |
| Patient information | Language help and interpreters | 330 |
| Patient information | Getting here and rides | 350 |
| Patient information | After hours | 260 |
| Patient information | Patient portal | 310 |
| Patient information | Your rights, complaints and nondiscrimination | 820 |
| Patient information | Forms | 230 |
| Organization | About us | 440 |
| Organization | Leadership | 620 |
| Organization | Board of directors | 390 |
| Organization | History | 710 |
| Organization | Careers | 480 |
| Organization | Volunteer | 360 |
| Organization | Reports and financials | 190 |
| Organization | Press contact | 110 |
| Organization | Community partners | 540 |

## feature\_requests.xlsx

[Open the file](inputs/feature_requests.xlsx) · Excel workbook, 7 KB

**Sheet: Requests**

| Website requests as received, closed Friday February 6, 2026 |   |   |   |   |
|---|---|---|---|---|
| No. | From | Request | Reason given | Priority (theirs) |
| R-01 | Randy Dean | Put the ClinicSlot "Book now" widget on every page, live by April 1 | 24-month contract signed January 9. Phones are swamped, 31% of calls abandoned in December | High |
| R-02 | Randy Dean | Appointment request form with the fields in my email of Feb 3 | Front desk wants everything up front so they make one call, not two | High |
| R-03 | Randy Dean | Let patients fill in forms online before the visit | Registration takes 25 minutes at the desk | High |
| R-04 | Randy Dean | Start page for the lobby tablets: forms, portal, language choice | Tablets open on the home page now | Medium |
| R-05 | Noah Sims | Replace the older lobby tablets, \$449 each | They are slow | Medium |
| R-06 | Noah Sims | All forms on lobby tablets wipe after 60 seconds idle, no exceptions | Device policy IT-14. A patient found someone else's form half filled in | High |
| R-07 | Noah Sims | reCAPTCHA on every form | Current contact form gets about 300 spam messages a week | Medium |
| R-08 | Lauren Fontenot | Full-screen background video at the top of home, starts by itself | We own 40 seconds of good footage from the Beechview opening | High |
| R-09 | Lauren Fontenot | GA4 and Meta Pixel on all pages, with a cookie banner | Spring ads for prenatal care and dental. See my email of Feb 4 | High |
| R-10 | Lauren Fontenot | Session recording on the appointment and forms pages | To see where people give up | Medium |
| R-11 | Lauren Fontenot | Donate / campaign landing page, charged to the federal grant | Donations pay for patient care, and that pot has the most room | High |
| R-12 | Lauren Fontenot | Patient story carousel on home, at least six slides | Funders like it | Medium |
| R-13 | Lauren Fontenot | Live Instagram and Facebook feed on home | Keeps the page fresh | Low |
| R-14 | Lauren Fontenot | Newsletter sign-up in the footer | 2,140 subscribers today | Low |
| R-15 | Miguel Adams | Main pages and forms in other languages | See my memo | High |
| R-16 | Miguel Adams | Google Translate drop-down for everything we do not translate | Free, and covers 100+ languages | Medium |
| R-17 | Miguel Adams | Nepali pages in a proper matching web font | Current Nepali text looks like an afterthought | Medium |
| R-18 | Abigail Castillo | For each kind of page, show what patient information it collects and where it goes | I cannot sign off without it | High |
| R-19 | Abigail Castillo | Required notices reachable from every page | They are three clicks down now | High |
| R-20 | Carolyn Ramirez | Provider directory with filters for location, language and specialty | Second most common search term is a provider name | Medium |
| R-21 | Carolyn Ramirez | Site search |   | Medium |
| R-22 | Carolyn Ramirez | News and events section in the new design |   | Medium |
| R-23 | Carolyn Ramirez | Bring all 612 news posts across | I hate losing history | Low |
| R-24 | Carolyn Ramirez | Make every PDF on the site accessible | Seems the safe thing to do | High |
| R-25 | Matthew Lawson, MD | Symptom checker | Could cut nurse line calls | Medium |
| R-26 | Matthew Lawson, MD | Library page for the 31 patient education videos | Providers text the links to patients | Medium |
| R-27 | Matthew Lawson, MD | Live chat with a nurse during clinic hours | Two nurses are willing | Low |
| R-28 | Randy Dean | Interactive map of all locations with live traffic | People turn up at the wrong building | Medium |
| R-29 | Joseph Hicks (Smallman Street) | AccessPal accessibility toolbar, first year free | Makes the site ADA compliant from day one | Medium |
| R-30 | Russell Tucker | Bill pay and portal links at the top of every page | Online payments cost us less to process | Medium |

## funding\_memo.docx

[Open the file](inputs/funding_memo.docx) · Word document, 37 KB

#### Memo: money for the website

To: Carolyn Ramirez  
From: Russell Tucker, CFO  
Date: February 6, 2026

You have three pots. I do not move money between them, and I will not bring the committee a request for more.

| Pot                                                        | Amount   | Pays for                                                                                                                                      | Until                                                                                         |
|------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Federal health center supplement, award 6 H80CS29417-12-03 | \$98,000 | From the award: "to improve access to primary care services for health center patients through digital tools." Usual federal cost rules apply | Work performed and goods received by May 31, 2026. No extension. What we do not use goes back |
| South Hills Neighbors Fund gift                            | \$15,000 | Translation of patient information. Translators' fees only                                                                                    | December 31, 2026                                                                             |
| Unrestricted                                               | \$26,000 | Anything on the site                                                                                                                          | December 31, 2026                                                                             |

Hold a 10% contingency on all vendor hours, in the same pot as the hours it covers. Fixed-price items do not need it.

##### Running costs

From July 1 the website has \$27,000 a year for everything that recurs, including translation upkeep. Until then this year's hosting budget covers it. ClinicSlot is \$8,400 a year and sits in Randy's operations budget, not yours.

##### For context

We had 236 employees and 17,640 patients at year end. Federal awards were 24% of revenue. The auditors sampled two technology charges last year and asked what each one had to do with the award, so I need the pot shown against every line.

The committee approves one document. Whatever it signs on the 19th is what we spend, so I want to see the total for each pot and what is left in it.

## fwd\_website\_replies.eml

[Open the file](inputs/fwd_website_replies.eml) · email, 4 KB

```
From: Carolyn Ramirez <cramirez@sawmillrunhealth.org>
To: Web Design <webdesign@sawmillrunhealth.org>
Date: Fri, 06 Feb 2026 16:22:08 -0500
Subject: Fwd: Website: last call for what you need

Three replies worth keeping, oldest first. Use them with the request list.

Carolyn


---------- Forwarded message ----------
From: Randy Dean <rdean@sawmillrunhealth.org>
Date: Tue, Feb 3, 2026 at 7:48 AM
Subject: Re: Website: last call for what you need
To: Carolyn Ramirez <cramirez@sawmillrunhealth.org>

Carolyn,

ClinicSlot is signed and I told the site managers April 1. They say the
widget is two lines of code. If it can't go on every page it has to be on
home, locations and services at least. If someone can't use it they can call
us like they do today.

For the appointment request form, the front desk wants these:

  1. First and last name            12. Current medications
  2. Date of birth                  13. Any diagnosis we should know about
  3. Social Security number         14. Household size and income
  4. Sex                            15. Country of birth
  5. Home address                   16. Employer
  6. Cell phone                     17. Emergency contact
  7. Email                          18. Preferred location
  8. Insurance company              19. Preferred days and times
  9. Member ID                      20. Language, interpreter yes/no
 10. Photo of insurance card        21. New or existing patient
 11. Reason for visit (free text)   22. How did you hear about us

Have it email the whole thing to appointments@sawmillrunhealth.org. All
seven sites watch that inbox. They call back within one business day and
book the visit in ClinicSlot on their side.

Randy Dean
Chief Operating Officer


---------- Forwarded message ----------
From: Lauren Fontenot <lfontenot@sawmillrunhealth.org>
Date: Wed, Feb 4, 2026 at 11:15 AM
Subject: Re: Website: last call for what you need
To: Carolyn Ramirez <cramirez@sawmillrunhealth.org>
Cc: Abigail Castillo <acastillo@sawmillrunhealth.org>

I know Abigail is nervous about the pixel. A federal court in Texas threw
out the HHS guidance on tracking in 2024, the hospitals won, and everyone I
know in health care marketing turned theirs back on. Put up a cookie banner
so people agree to it and we are covered both ways.

I have $6,500 in ads booked from April 13 for prenatal care and dental. If
I can't see which ad led to an appointment request I am flying blind. The
gala campaign runs on the donate page from September.

I'd also like to keep PathReplay. It is the only way we learned that people
quit the appointment form at the insurance question.

Lauren Fontenot
Director of Development and Marketing


---------- Forwarded message ----------
From: Abigail Castillo <acastillo@sawmillrunhealth.org>
Date: Thu, Feb 5, 2026 at 5:37 PM
Subject: Re: Website: last call for what you need
To: Carolyn Ramirez <cramirez@sawmillrunhealth.org>
Cc: Lauren Fontenot <lfontenot@sawmillrunhealth.org>

I had IT pull a list of what runs on the site now. It is attached to the
folder as tag_audit_2026-01-29.csv. I am not going to design this for you,
but I have to sign the plan as compliance officer before the committee sees
it. I need to be able to follow it without a developer in the room.

We have business associate agreements with the portal company and ClinicSlot.
We have none with any of the marketing tools.

Abigail Castillo
Compliance and Privacy Officer
```

## language\_memo.docx

[Open the file](inputs/language_memo.docx) · Word document, 37 KB

#### Languages on the new website

To: Carolyn Ramirez  
From: Miguel Adams, Language Access Coordinator  
Date: February 5, 2026

These are the patients we saw in 2025 by the language they prefer for care. The total is 17,640.

| Language            | Patients |
|---------------------|----------|
| English             | 11,118   |
| Nepali              | 2,684    |
| Spanish             | 1,873    |
| Arabic              | 918      |
| Swahili             | 436      |
| Uzbek               | 211      |
| Russian             | 97       |
| Vietnamese          | 88       |
| Other, 31 languages | 215      |

We have always translated once a language reaches 1,000 patients, so I have been planning on Nepali and Spanish. The waiting room staff ask me about Arabic most weeks.

##### Prices

Quote TB-2231 from Three Bridges Language Services, January 30, per English source word. They work to medical standards and all their translators hold a healthcare certification.

| Into    | Translated by a person and edited | Machine draft, then corrected in full by a qualified translator |
|---------|-----------------------------------|-----------------------------------------------------------------|
| Spanish | \$0.17                            | \$0.10                                                          |
| Nepali  | \$0.24                            | \$0.15                                                          |
| Arabic  | \$0.23                            | \$0.14                                                          |
| Swahili | \$0.26                            | \$0.17                                                          |

Turnaround is four weeks for up to 30,000 source words, all languages at once. They deliver page text in a spreadsheet and forms in Word. The Word files still need to be made into finished PDFs or web forms by somebody else.

##### What is on the site today

Please take down every Spanish and Nepali form that is there. Bilingual staff did them at their desks and nobody checked them. Two have the wrong income limits. Budget for new ones.

##### Upkeep

Allow \$2,400 a year for changes to translated text.

The Google drop-down is on the site now and it is better than nothing. A mother showed me last month that it told her in Nepali to give the medicine "once" where our page said "once daily".

## lobby\_tablets\_and\_networks.xlsx

[Open the file](inputs/lobby_tablets_and_networks.xlsx) · Excel workbook, 8 KB

**Sheet: Lobby tablets**

| Lobby tablets, checked February 2, 2026. Every unit is on the newest iPadOS it will take. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Asset | Site | Model | iPadOS installed | Browser | Bought | Mount | Notes |
| SMR-T01 | Carrick | iPad mini 4 | 15.8.5 | Safari | 2017 | Counter stand | Home button sticks |
| SMR-T02 | Brentwood | iPad (9th generation) | 26.2 | Safari | 2022 | Wall bracket | Battery swapped 2024 |
| SMR-T03 | Overbrook | iPad (9th generation) | 26.2 | Safari | 2022 | Handed out on clipboard |   |
| SMR-T04 | Beechview | iPad (6th generation) | 17.7.10 | Safari | 2018 | Counter stand |   |
| SMR-T05 | Knoxville | iPad mini 4 | 15.8.5 | Safari | 2017 | Counter stand |   |
| SMR-T06 | Mt. Oliver Dental | iPad (6th generation) | 17.7.10 | Safari | 2018 | Handed out on clipboard |   |
| SMR-T07 | Homestead | iPad (9th generation) | 26.2 | Safari | 2022 | Wall bracket | Battery swapped 2024 |
| SMR-T08 | Carrick | iPad (9th generation) | 26.2 | Safari | 2022 | Counter stand | Battery swapped 2024 |
| SMR-T09 | Brentwood | iPad mini 4 | 15.8.5 | Safari | 2017 | Counter stand |   |
| SMR-T10 | Overbrook | iPad (9th generation) | 26.2 | Safari | 2022 | Counter stand |   |
| SMR-T11 | Beechview | iPad (6th generation) | 17.7.10 | Safari | 2018 | Wall bracket | Battery swapped 2024 |
| SMR-T12 | Knoxville | iPad (9th generation) | 26.2 | Safari | 2022 | Wall bracket | Battery swapped 2024 |
| SMR-T13 | Mt. Oliver Dental | iPad mini 4 | 15.8.5 | Safari | 2017 | Wall bracket | Battery swapped 2024 |
| SMR-T14 | Homestead | iPad Air 2 | 15.8.5 | Safari | 2016 | Counter stand | Cracked bezel |
| SMR-T15 | Carrick | iPad (5th generation) | 16.7.12 | Safari | 2017 | Handed out on clipboard |   |
| SMR-T16 | Brentwood | iPad (5th generation) | 16.7.12 | Safari | 2017 | Counter stand | Cracked bezel |
| SMR-T17 | Overbrook | iPad Air 2 | 15.8.5 | Safari | 2016 | Handed out on clipboard |   |
| SMR-T18 | Beechview | iPad (9th generation) | 26.2 | Safari | 2022 | Counter stand |   |
| SMR-T19 | Knoxville | iPad Air 2 | 15.8.5 | Safari | 2016 | Counter stand | Home button sticks |
| SMR-T20 | Mt. Oliver Dental | iPad Air 2 | 15.8.5 | Safari | 2016 | Counter stand |   |
| SMR-T21 | Homestead | iPad (9th generation) | 26.2 | Safari | 2022 | Counter stand | Battery swapped 2024 |
| SMR-T22 | Carrick | iPad (6th generation) | 17.7.10 | Safari | 2018 | Handed out on clipboard |   |
| SMR-T23 | Brentwood | iPad Air 2 | 15.8.5 | Safari | 2016 | Handed out on clipboard |   |
| SMR-T24 | Overbrook | iPad (5th generation) | 16.7.12 | Safari | 2017 | Wall bracket |   |

**Sheet: Networks**

| Label | What it is |
|---|---|
| SMR-WAN | Staff computers at all seven sites and the admin office, about 230 PCs. The website is the browser home page on every one by group policy |
| SMR-KIOSK | Lobby tablets only |
| SMR-GUEST | Free wifi in the waiting rooms, patients' and visitors' own phones |
| external | Everything else |

**Sheet: Tablet policy IT-14**

| Clause | Text |
|---|---|
| 1 | Tablets open in single-app mode on the website. No other app is reachable. |
| 2 | Any screen that can hold patient information clears after 60 seconds without a touch. |
| 3 | Nothing a patient types may remain on the device, including browser autofill and saved drafts. |
| 4 | Tablets stay in service until they fail. Next planned replacement is FY2028. |
| 5 | Tablets are cleaned between patients. Volume buttons are disabled. |

## smallman\_street\_proposal\_revB.pdf

[Open the file](inputs/smallman_street_proposal_revB.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Smallman Street Interactive  |  Proposal SSI-2026-014 rev B  |  February 5, 2026
Page 1
Website rebuild for Saw Mill Run Community Health
Centers
Proposal SSI-2026-014, revision B. Prepared for Carolyn Ramirez by Joseph Hicks, Account Director. February 5,
2026. Prices hold until March 13, 2026.
1. What we propose
A full rebuild of sawmillrunhealth.org covering every item on the request list that needs our time, launched in one
release. Our standard process takes the project through four stages and puts nothing in front of the public until all of
it is ready.
Stage
Dates
Share of fee invoiced at
end
Discovery and design direction
March 2 to April 17
10%
Design of all templates
April 20 to May 29
15%
Build, content and integrations
June 1 to August 28
55%
Release QA and launch
August 31 to September 14
20%
Fee for the full scope: 1,066 hours at $145, $154,628. PDF work, captions, testing sessions, subscriptions and
translation are extra. Invoices follow work performed in the stage.
2. Other ways to buy it
Some clients prefer to pick lines from the rate card in section 6 and release in parts. We are happy to work that way.
Each release needs its own Release QA and launch line (Q1), and the two foundation lines F1 and F2 come first.
Lines are priced to stand alone, so a template or form can move between releases without a price change.
3. Our technical baseline
We build on a managed CMS with server-rendered pages. Front-end styling is Tailwind CSS 4, and all photos are
delivered as AVIF. Our test set is the current and previous versions of Chrome, Edge, Firefox and Safari, which
covers the great majority of visitors to a typical site. Clients who need to reach below that baseline add line F3,
which swaps in Tailwind CSS 3.4, adds JPEG and WebP copies of every image and adds older devices to the test
set.
We target a Lighthouse performance score of 90 or better on desktop for the home page at launch. Component
sizes are in the separate file component_weights.json.
4. Team and calendar
Two people are assigned, a designer/front-end developer and a CMS developer, for a combined 56 billable hours a
week. We cannot add people before the fall. If the agreement is signed by Friday, February 20, work starts Monday,
March 2.
Every release is frozen for its last two weeks. Line Q1 (40 hours) is done in that window and no build work goes into
that release during it. If another release follows, build for it starts the Monday after launch. Releases go out on
Fridays.
5. Accessibility and compliance
We build to WCAG 2.1 Level AA. The federal web accessibility deadline of April 24, 2026 that clients have been
asking us about applies to state and local governments under Title II of the ADA. Saw Mill Run is a private nonprofit

--- page 2 of 4 ---
Smallman Street Interactive  |  Proposal SSI-2026-014 rev B  |  February 5, 2026
Page 2
and is outside it, so accessibility work can run at its normal place in the build stage. We also include the first year of
the AccessPal toolbar, which adjusts text size and contrast for visitors and covers the period before launch on your
current site.
If you would rather bring the present site up to standard first, line Z1 prices that. The present theme is ten years old
and we would be rewriting most of it.
6. Rate card
Blended rate $145 an hour. Hours are fixed per line.
Foundation
Line
Item
Hours
Notes
F1
Discovery, design system and accessible component library
92
Once. Needed before any template
F2
CMS set-up, hosting configuration, editor roles and training
40
Once. Needed before any template
F3
Extended browser support: build and test below our standard baseline
(section 3)
40
Once. Cheaper at the start than as a
retrofit
F4
Multilingual framework: language URLs, switcher, language tagging
44
Once, any number of left-to-right
languages
F5
Right-to-left layout support
26
Needs F4
F6
Redirect map from current URLs
8
Once, with the first release
F7
Archive area: separate labelled section, bulk move of old posts and
files as they stand
12
Once
Templates
Line
Item
Hours
Notes
T1
Home
36
T2
Location (includes static map image and directions link)
28
T3
Service (with related providers and locations)
24
T4
Standard page (headings, text, lists, contact block)
16
Can carry any text page
T5
Provider directory with filters
64
Includes 38 profiles
T6
News and events listing and article
30
T7
Donate / campaign landing page
34
Links to your existing donation processor
T8
Site search and results
22
T9
Video library
28
Captioning extra, see X3
T10
Lobby tablet start page
24
Forms and features
Line
Item
Hours
Notes
N1
Secure form platform: set-up and encrypted delivery queue
10
Once. Needed for N2 and N3.
Subscription S3
N2
Appointment request form
30
Needs N1. Any language once F4 is in
N3
Other web form, each, up to 60 fields
14
Needs N1. Replaces a PDF form
N4
ClinicSlot booking widget embed
16
N5
Analytics set-up, privacy-configured platform (S4)
12
N6
GA4 and Meta Pixel through tag manager
6

--- page 3 of 4 ---
Smallman Street Interactive  |  Proposal SSI-2026-014 rev B  |  February 5, 2026
Page 3
Line
Item
Hours
Notes
N7
Cookie consent banner
14
Subscription S7
N8
Session recording
4
Subscription S8
N9
Home page background video
18
N10
Story carousel
16
N11
Social media feed
12
N12
Newsletter sign-up
6
N13
Live chat
20
Subscription S9
N14
Symptom checker integration
60
Subscription S10
N15
Interactive map, all locations
30
N16
Google Translate drop-down
3
N17
Accessibility toolbar (AccessPal)
4
Subscription S11
Content and release
Line
Item
Hours
Notes
C1
Page loading, per page per language
0.25
Not billed for pages your own trained
editors load
C2
News post migration into new template, per post
0.2
Q1
Release QA and launch, per release
40
Two-week freeze, see section 4
Z1
Retrofit of the current site's theme to WCAG 2.1 AA
240
Alternative offered at Carolyn's request.
English only. Own Q1 applies. Nothing
carries over to the new site
Fixed-price items
Line
Item
Price
X1
PDF remediation, text page
$14 per page
PDF remediation, page with form fields
$38 per page
Add for scanned originals
$12 per page
Add for non-Latin scripts
$10 per page
X2
Assistive technology sessions with five disabled participants, one round
$3,200
X3
Captions and audio description, per video
$95
X4
Independent accessibility audit and letter
$5,500
X1 is carried out by our PDF partner and does not use the weekly hours in section 4. It takes ten working days for
any batch up to 400 pages. Translated versions are charged as separate pages. Add-ons stack.
Recurring services, per year
Line
Service
Yearly
S1
Hosting, US data centre, BAA signed
$6,600
S2
CMS security updates and support
$7,200
S3
Secure form platform, BAA signed
$4,200
S4
Analytics, first-party, BAA signed, no data sharing
$3,480
S5
Accessibility monitoring and yearly manual check
$2,900

--- page 4 of 4 ---
Smallman Street Interactive  |  Proposal SSI-2026-014 rev B  |  February 5, 2026
Page 4
Line
Service
Yearly
S7
Cookie consent banner
$1,140
S8
Session recording (PathReplay), no BAA
$1,260
S9
Live chat, BAA available
$4,800
S10
Symptom checker
$9,600
S11
Accessibility toolbar (AccessPal)
$1,490 after free first year
7. Terms
Net 30. Work is invoiced for the period in which it is done. Changes to scope are quoted from the rate card.
Third-party services are contracted by Saw Mill Run directly and their compliance with any law is between Saw Mill
Run and the provider.
Joseph Hicks
jhicks@smallmanstreet.com
```

## tag\_audit\_2026-01-29.csv

[Open the file](inputs/tag_audit_2026-01-29.csv) · CSV table, 1 KB

| tag | host | fires\_on | captured\_example | BAA\_signed | added\_by | since |
|---|---|---|---|---|---|---|
| Google Tag Manager | www.googletagmanager.com | all pages | container GTM-PW4K7XD | No | Development | 2019-05 |
| GA4 | www.google-analytics.com | all pages | dl=https://sawmillrunhealth.org/services/hiv-sti-testing&amp;dt=HIV and STI testing&amp;cid=1184027753.1764 | No | Development | 2022-11 |
| Meta Pixel | connect.facebook.net | all pages | ev=PageView&amp;dl=/appointments/request?reason=prenatal&amp;fbp=fb.1.1765.88120345 | No | Development | 2021-08 |
| Meta Pixel (button event) | connect.facebook.net | /appointments/request | ev=SubmitApplication&amp;cd\[button\]=Request my appointment&amp;udff\[ph\]=&lt;hashed phone&gt; | No | Development | 2023-02 |
| PathReplay | rec.pathreplay.io | /appointments/\*, /patients/forms | DOM recording, keystroke masking: off | No | Development | 2024-03 |
| Google Fonts | fonts.gstatic.com | all pages | IP address, referring page | No | Old agency | 2019-05 |
| Google Translate | translate.googleapis.com | all pages | Full page text, IP address | No | Language access | 2020-04 |
| YouTube embed | www.youtube.com | /videos/\*, 9 service pages | Viewing page, IP address, ad cookie | No | Clinical | 2020-04 |
| Google Maps embed | maps.googleapis.com | /locations/\* | IP address, location page | No | Old agency | 2019-05 |
| reCAPTCHA | www.google.com | /contact | IP address, device signals | No | IT | 2023-09 |
| ShareBar | s7.sharebar.net | /news/\*, /tips/\* | Page address, browser ID | No | unknown | 2016-10 |
| Portal link | portal.sawmillrunhealth.org | all pages | Plain link, no script | Yes | IT | 2022-09 |

## visitor\_sessions\_nov-jan.csv

[Open the file](inputs/visitor_sessions_nov-jan.csv) · CSV table, 107 KB

| month | network | device | os | os\_version | browser | browser\_version | browser\_language | throughput\_mbps | round\_trip\_ms | sessions | lcp\_under\_2\_5s | lcp\_2\_5\_to\_4s | lcp\_over\_4s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | sw | 1.6 | 210 | 8 | 1 | 2 | 5 |
| 2025-11 | external | phone | iOS | 16.1 | Safari | 16.1 | ne | 9 | 80 | 6 | 2 | 3 | 1 |
| 2025-11 | external | phone | iOS | 17.6 | Safari | 17.6 | en | 9 | 80 | 65 | 38 | 17 | 10 |
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | es | 1.6 | 210 | 31 | 4 | 9 | 18 |
| 2025-11 | SMR-WAN | desktop | Windows | 10 | Edge | 142 | en | 180 | 12 | 1989 | 1870 | 99 | 20 |
| 2025-11 | external | phone | Android | 15 | Chrome | 142 | es | 1.6 | 210 | 38 | 5 | 10 | 23 |
| 2025-11 | external | phone | iOS | 16.7 | Safari | 16.6 | en | 9 | 80 | 52 | 24 | 19 | 9 |
| 2025-11 | external | desktop | Windows | 11 | Chrome | 142 | es | 9 | 80 | 22 | 14 | 5 | 3 |
| 2025-11 | external | phone | iOS | 17.6 | Safari | 17.6 | ar | 28 | 45 | 4 | 3 | 1 | 0 |
| 2025-11 | external | tablet | iPadOS | 18.7 | Safari | 18.7 | ne | 0.8 | 310 | 3 | 0 | 1 | 2 |
| 2025-11 | external | phone | iOS | 16.1 | Safari | 16.1 | ne | 1.6 | 210 | 5 | 0 | 1 | 4 |
| 2025-11 | external | desktop | macOS | 15 | Safari | 18.6 | ar | 1.6 | 210 | 3 | 0 | 1 | 2 |
| 2025-11 | external | desktop | macOS | 15 | Safari | 18.6 | es | 1.6 | 210 | 5 | 1 | 1 | 3 |
| 2025-11 | external | desktop | Windows | 7 | Chrome | 109 | en | 9 | 80 | 17 | 8 | 6 | 3 |
| 2025-11 | external | phone | iOS | 17.6 | Safari | 17.6 | ne | 9 | 80 | 12 | 7 | 3 | 2 |
| 2025-11 | external | desktop | Windows | 10 | Edge | 142 | ne | 0.8 | 310 | 12 | 1 | 1 | 10 |
| 2025-11 | external | desktop | Windows | 11 | Chrome | 142 | en | 28 | 45 | 158 | 137 | 10 | 11 |
| 2025-11 | external | phone | Android | 14 | Samsung Internet | 29.0 | sw | 3.5 | 140 | 6 | 2 | 2 | 2 |
| 2025-11 | SMR-GUEST | phone | Android | 11 | Chrome | 142 | ar | 9 | 80 | 3 | 1 | 2 | 0 |
| 2025-11 | external | phone | Android | 7.0 | Chrome | 119 | es | 9 | 80 | 10 | 3 | 5 | 2 |
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | sw | 9 | 80 | 11 | 7 | 2 | 2 |
| 2025-11 | external | phone | Android | 11 | Chrome | 142 | ar | 28 | 45 | 9 | 6 | 2 | 1 |
| 2025-11 | external | phone | Android | 8.1 | Chrome | 103 | es | 1.6 | 210 | 7 | 0 | 2 | 5 |
| 2025-11 | external | phone | Android | 6.0 | Chrome | 106 | ar | 3.5 | 140 | 6 | 1 | 3 | 2 |
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | ar | 9 | 80 | 18 | 10 | 5 | 3 |
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | en | 3.5 | 140 | 343 | 106 | 123 | 114 |
| 2025-11 | external | phone | iOS | 26.1 | Safari | 26.1 | ne | 28 | 45 | 46 | 36 | 7 | 3 |
| 2025-11 | external | phone | Android | 10 | Samsung Internet | 19.0 | en | 28 | 45 | 18 | 8 | 9 | 1 |
| 2025-11 | external | tablet | iPadOS | 18.7 | Safari | 18.7 | en | 0.8 | 310 | 27 | 1 | 4 | 22 |
| 2025-11 | external | phone | iOS | 16.1 | Safari | 16.1 | ar | 9 | 80 | 3 | 1 | 1 | 1 |
| 2025-11 | external | phone | Android | 11 | Chrome | 142 | en | 9 | 80 | 169 | 75 | 67 | 27 |
| 2025-11 | external | phone | iOS | 17.6 | Safari | 17.6 | ne | 1.6 | 210 | 7 | 1 | 2 | 4 |
| 2025-11 | SMR-GUEST | phone | Android | 7.0 | Chrome | 119 | en | 9 | 80 | 6 | 2 | 3 | 1 |
| 2025-11 | external | phone | iOS | 18.7 | Safari | 18.7 | ar | 28 | 45 | 15 | 12 | 2 | 1 |
| 2025-11 | SMR-GUEST | phone | Android | 11 | Chrome | 142 | es | 9 | 80 | 9 | 4 | 4 | 1 |
| 2025-11 | SMR-GUEST | phone | Android | 14 | Samsung Internet | 29.0 | es | 9 | 80 | 8 | 5 | 2 | 1 |
| 2025-11 | external | phone | Android | 14 | Chrome | 142 | sw | 28 | 45 | 12 | 10 | 1 | 1 |
| 2025-11 | external | tablet | iPadOS | 18.7 | Safari | 18.7 | es | 1.6 | 210 | 4 | 0 | 2 | 2 |
| 2025-11 | external | phone | Android | 10 | Samsung Internet | 19.0 | en | 1.6 | 210 | 16 | 1 | 4 | 11 |
| 2025-11 | external | desktop | Windows | 11 | Chrome | 142 | sw | 1.6 | 210 | 5 | 1 | 1 | 3 |
| 2025-11 | external | phone | iOS | 16.1 | Safari | 16.1 | es | 1.6 | 210 | 4 | 0 | 1 | 3 |
| 2025-11 | external | phone | iOS | 15.8 | Safari | 15.6 | es | 28 | 45 | 16 | 7 | 8 | 1 |
| 2025-11 | external | phone | Android | 14 | Chrome | 142 | es | 3.5 | 140 | 49 | 15 | 18 | 16 |
| 2025-11 | SMR-KIOSK | tablet | iPadOS | 17.7 | Safari | 17.6 | es | 22 | 38 | 19 | 10 | 5 | 4 |
| 2025-11 | external | phone | Android | 15 | Chrome | 142 | ne | 9 | 80 | 82 | 50 | 19 | 13 |
| 2025-11 | external | phone | Android | 10 | Samsung Internet | 19.0 | en | 0.8 | 310 | 10 | 0 | 1 | 9 |
| 2025-11 | external | phone | Android | 13 | Chrome | 142 | es | 28 | 45 | 25 | 20 | 3 | 2 |
| 2025-11 | external | phone | Android | 7.0 | Chrome | 119 | ar | 3.5 | 140 | 3 | 1 | 1 | 1 |
| 2025-11 | external | phone | Android | 8.1 | Chrome | 103 | ar | 0.8 | 310 | 3 | 0 | 0 | 3 |
| 2025-11 | external | desktop | macOS | 15 | Safari | 18.6 | en | 0.8 | 310 | 28 | 1 | 5 | 22 |
| 2025-11 | external | phone | iOS | 16.7 | Safari | 16.6 | en | 1.6 | 210 | 27 | 3 | 8 | 16 |
| 2025-11 | external | desktop | macOS | 15 | Safari | 18.6 | es | 3.5 | 140 | 8 | 3 | 2 | 3 |
| 2025-11 | external | phone | Android | 7.0 | Chrome | 119 | es | 3.5 | 140 | 8 | 1 | 4 | 3 |
| 2025-11 | external | phone | Android | 8.1 | Chrome | 103 | es | 0.8 | 310 | 6 | 0 | 1 | 5 |
| 2025-11 | SMR-KIOSK | tablet | iPadOS | 16.7 | Safari | 16.6 | ne | 22 | 38 | 17 | 8 | 6 | 3 |
| 2025-11 | external | phone | iOS | 16.7 | Safari | 16.6 | ne | 28 | 45 | 6 | 4 | 2 | 0 |
| 2025-11 | external | phone | iOS | 15.8 | Safari | 15.6 | ar | 1.6 | 210 | 7 | 0 | 2 | 5 |
| 2025-11 | external | phone | Android | 7.0 | Chrome | 119 | en | 28 | 45 | 14 | 6 | 7 | 1 |
| 2025-11 | external | phone | Android | 15 | Chrome | 142 | sw | 3.5 | 140 | 19 | 6 | 7 | 6 |

… (1,564 more rows in the original file)
