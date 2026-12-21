# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Accessibility\_audit\_KAP-25-1187.xlsx

[Open the file](inputs/Accessibility_audit_KAP-25-1187.xlsx) · Excel workbook, 13 KB

**Sheet: Read me**

| Kestrel Access Partners |   |
|---|---|
| Accessibility audit of islaiscreekhealth.org (current site) |   |
| Report KAP-25-1187, issued December 12, 2025 |   |
| Scope | Nine page types and four site-wide components, English and Spanish, plus spot checks in Chinese, Vietnamese, Tagalog and Russian. |
| Method | Manual testing with NVDA 2025.3 and Firefox, VoiceOver and Safari on iOS 18, keyboard only, 400% zoom, then an axe-core pass. |
| Reference | Each finding cites a success criterion number from WCAG 2.2. We test every criterion in the document, whatever its level. BP marks a best-practice note with no criterion behind it. |
| Severity | Our own view of how badly a finding affects people: Blocker, Serious, Moderate, Minor. |
| Hours | Developer hours to repair and self-check on the current site, agreed with A. Griffin on December 4. Hours cover all instances listed. |
| Other ways out | The second sheet prices replacing or withdrawing a component instead of repairing it. It replaces every finding logged against that component. |
| Not covered | PDF and other downloads, vendor-hosted pages (patient portal, DonorHarbor donation page). |

**Sheet: Findings**

| Finding | WCAG ref | Component or page type | Finding detail | Severity | Instances | Repair hours |
|---|---|---|---|---|---|---|
| K-001 | 1.4.3 | Global header/footer | Footer link text #8A9AA0 on #EEF1F2 measures 2.5:1. | Serious | 1 | 3 |
| K-002 | 2.4.1 | Global header/footer | No skip link or landmark structure; 41 tab stops before page content. | Serious | 1 | 5 |
| K-003 | 2.1.1 | Global header/footer | Second-level menu opens on mouse hover only. Keyboard users cannot reach Services or Locations sub-pages. | Blocker | 1 | 14 |
| K-004 | 1.4.13 | Global header/footer | Hover menu cannot be dismissed without moving the pointer and covers the breadcrumb. | Moderate | 1 | 4 |
| K-005 | 2.4.7 | Global header/footer | outline:none on all links and buttons sitewide. | Serious | 1 | 4 |
| K-006 | 2.4.11 | Global header/footer | Sticky header covers the focused link when tabbing backwards. | Moderate | 1 | 6 |
| K-007 | 3.1.1 | Global header/footer | Pages served in Spanish, Chinese, Vietnamese, Tagalog and Russian all declare lang="en". | Serious | 5 | 6 |
| K-008 | 3.1.2 | Global header/footer | Language names in the language menu are not marked with their own language. | Minor | 5 | 2 |
| K-009 | 2.4.8 | Global header/footer | No indication of the user's location within the site on third-level pages. | Minor | 58 | 9 |
| K-010 | 3.2.6 | Global header/footer | Main phone number appears in a different position on Location pages than elsewhere. | Minor | 5 | 5 |
| K-011 | 1.4.10 | Global header/footer | At 320 CSS px the header scrolls in two directions and the menu button is off screen. | Serious | 1 | 16 |
| K-012 | 1.4.4 | Global header/footer | Viewport meta tag sets maximum-scale=1; pinch zoom disabled on some devices. | Serious | 1 | 2 |
| K-013 | 1.4.12 | Global header/footer | Utility bar text clips when user text spacing is applied. | Minor | 1 | 3 |
| K-014 | 4.1.2 | Global header/footer | Menu and search toggles are unlabelled div elements with no role or state. | Blocker | 2 | 6 |
| K-015 | 2.5.5 | Global header/footer | Social icons and language links are 28 x 28 px, below the 44 px target. | Minor | 11 | 7 |
| K-016 | 2.2.2 | Home carousel | Five slides rotate every 4 s with no pause control. | Serious | 1 | 6 |
| K-017 | 2.1.1 | Home carousel | Slide controls are not keyboard operable. | Serious | 1 | 7 |
| K-018 | 1.4.5 | Home carousel | All slide wording is baked into JPGs, in English only. | Serious | 5 | 9 |
| K-019 | 1.1.1 | Home carousel | Slides have alt="slide1" to "slide5". | Serious | 5 | 3 |
| K-020 | 4.1.2 | Home carousel | Slide dots exposed as empty links. | Moderate | 5 | 5 |
| K-021 | 2.3.3 | Home carousel | Slide animation ignores the reduced-motion setting. | Minor | 1 | 3 |
| K-022 | 1.3.1 | Home | Heading levels skip from h1 to h4; clinic cards are not a list. | Moderate | 9 | 5 |
| K-023 | 2.4.4 | Home | Eleven links read "Learn more" with no context. | Moderate | 11 | 4 |
| K-024 | 2.4.9 | Home | Link purpose cannot be determined from link text alone in the news panel. | Minor | 6 | 4 |
| K-025 | 1.4.3 | Home | White text over photographs in the clinic cards, 1.9:1 to 4.1:1 depending on the photo. | Serious | 5 | 6 |
| K-026 | 1.4.6 | Home | Body text at 5.3:1 does not reach 7:1. | Minor | 1 | 8 |
| K-027 | 1.4.1 | Location pages | Open and closed status shown only by a green or red dot. | Serious | 5 | 4 |
| K-028 | 1.3.1 | Location pages | Hours laid out with tabs and spaces in a paragraph. Screen readers run the days together. | Serious | 5 | 8 |
| K-029 | 2.4.2 | Location pages | All five location pages share the title "Our Clinics". | Moderate | 5 | 2 |
| K-030 | 4.1.2 | Location pages | Embedded map frame has no title. | Moderate | 5 | 2 |
| K-031 | 2.5.7 | Location pages | Map can be panned only by dragging. | Minor | 5 | 10 |
| K-032 | 1.4.10 | Location pages | Hours and map sit in a fixed 960 px table. | Serious | 5 | 12 |
| K-033 | 1.1.1 | Location pages | Bus and BART directions supplied as an image without a text equivalent. | Serious | 5 | 6 |
| K-034 | 1.3.1 | Service pages | Fee information is in layout tables without headers. | Serious | 14 | 12 |
| K-035 | 2.4.6 | Service pages | Repeated heading "Information" used for unrelated sections. | Moderate | 23 | 5 |
| K-036 | 1.4.3 | Service pages | Orange call-out text #F08A24 on white, 2.5:1. | Serious | 18 | 4 |
| K-037 | 3.1.5 | Service pages | Text reads at US grade 12 to 14; lower secondary level recommended. | Moderate | 23 | 38 |
| K-038 | 3.1.3 | Service pages | Clinical terms used without definitions. | Minor | 23 | 14 |
| K-039 | 1.3.2 | Service pages | Sidebar call to action is read in the middle of a sentence on 9 pages. | Moderate | 9 | 6 |
| K-040 | 1.4.11 | Service pages | Accordion arrows are 1.6:1 against the background. | Moderate | 23 | 3 |
| K-041 | 4.1.2 | Service pages | Accordions do not expose expanded or collapsed state. | Serious | 23 | 8 |
| K-042 | 2.1.1 | Provider list | Filter drop-downs are scripted divs and cannot be opened from the keyboard. | Blocker | 3 | 14 |
| K-043 | 4.1.3 | Provider list | Result count changes without being announced. | Moderate | 1 | 4 |
| K-044 | 1.1.1 | Provider list | Provider photographs use the file name as alt text. | Moderate | 71 | 5 |
| K-045 | 2.4.3 | Provider list | Focus returns to the top of the page after each filter change. | Serious | 1 | 6 |
| K-046 | 1.3.1 | Request appointment form | Radio groups for clinic and reason for visit have no group label. | Serious | 4 | 5 |
| K-047 | 3.3.2 | Request appointment form | Labels are placeholders that disappear on typing. Date format not stated. | Blocker | 13 | 8 |
| K-048 | 3.3.1 | Request appointment form | Errors shown only by a red border; nothing is identified in text. | Blocker | 13 | 8 |
| K-049 | 3.3.3 | Request appointment form | No suggestion offered when the date of birth or phone format is refused. | Moderate | 3 | 4 |
| K-050 | 1.3.5 | Request appointment form | Name, phone, email and birth date fields lack autocomplete tokens. | Moderate | 6 | 2 |
| K-051 | 2.1.2 | Request appointment form | Focus cannot leave the pop-up date picker by keyboard. | Blocker | 1 | 9 |
| K-052 | 2.2.1 | Request appointment form | Form clears after 5 minutes without warning. | Serious | 1 | 5 |
| K-053 | 3.3.7 | Request appointment form | Phone number has to be entered twice. | Minor | 1 | 2 |
| K-054 | 4.1.3 | Request appointment form | Confirmation text is inserted without an announcement. | Serious | 1 | 3 |
| K-055 | 1.4.11 | Request appointment form | Field borders are 1.4:1 against white. | Moderate | 13 | 2 |
| K-056 | 3.3.5 | Request appointment form | No context-sensitive help for the insurance question. | Minor | 1 | 5 |
| K-057 | 1.3.1 | Patient forms page | Forms table has no header row, and languages are shown by flag icons only. | Serious | 1 | 6 |
| K-058 | 2.4.4 | Patient forms page | Sixty-two links read "PDF". | Serious | 62 | 5 |
| K-059 | 1.3.1 | Events calendar grid | Month grid built from positioned divs; no relationship between date and event. | Serious | 1 | 14 |

… (24 more rows in the original file)

**Sheet: Replace or withdraw**

| Component | Option | Hours | Where | Notes |
|---|---|---|---|---|
| Home carousel | Replace with one static banner in live text | 3 | Home | Five rotating slides. Last changed August 2025. |
| Events calendar grid | Replace with a plain dated list, same entries | 7 | Events | Month view. Every event stays listed. |
| Chat widget | Remove the embed code | 1 | All pages | After-hours bot and message capture. 190 conversations in 2025. |
| "Know Your Risk" quiz | Unpublish the page and redirect to Diabetes Care | 2 | /know-your-risk | 610 starts in 2025. |
| Photo gallery | Unpublish, keep originals on the shared drive | 2 | /about/gallery | 1,140 views in 2025. |
| Request appointment form | Replace with a phone number | 1 | /request-appointment | 9,212 submissions in 2025, 44% outside phone hours. |
| Provider list | Replace with a static A to Z list | 9 | /providers | Filtering by clinic, language and specialty. |

## Digital\_Service\_Standard\_DC-04.docx

[Open the file](inputs/Digital_Service_Standard_DC-04.docx) · Word document, 37 KB

#### Digital Service Standard

Islais Creek Community Health Center. Policy DC-04, version 2.1. Adopted by the Board of Directors September 24, 2025. Owner: Digital and Communications.

##### 1. Who and what this covers

Islais Creek is a nonprofit, federally funded health center with five clinics in San Francisco, 312 employees and about 38,000 patients. This standard covers every public page we publish, whoever builds or hosts it, and the tablets we put in lobbies for patients.

##### 2. Languages

The site is published in English, Spanish, Chinese (Traditional), Vietnamese, Tagalog and Russian. A patient who does not read English should be able to complete the same patient tasks, in the same number of steps, as one who does. News, donor and corporate pages may be English only.

##### 3. Speed

Targets are for phones, at the 75th percentile of real visits, for each language version separately:

- Largest Contentful Paint: 2.5 seconds or less

- Interaction to Next Paint: 200 milliseconds or less

- Cumulative Layout Shift: 0.1 or less

Before launch we test on a throttled profile that stands in for our patients: Samsung Galaxy A15, 1.6 Mbps download, 150 ms round trip.

##### 4. Availability

99.9 percent a month. Planned vaccine campaigns must not take the site down. We keep a staging copy separate from the live site.

##### 5. Accessibility

We meet or exceed what the law requires of us. New work is tested by people who use assistive technology before it goes live.

##### 6. Privacy

Patients should be able to read about any service, and ask for any appointment, without a third party learning about it. Vendors who handle patient information sign a business associate agreement first. The Chief Compliance and Privacy Officer decides what counts as patient information and handles any suspected disclosure.

##### 7. Devices

The site works on the lobby tablets. A tablet that cannot run the site is taken off the floor. Tablets clear the session after each patient.

##### 8. Design plans

A design plan goes to the Web Steering Committee before any build contract is signed. For each feature it says whether we build it, change it, put it off or drop it, what it costs once and each year, who owns it, and how we will know it is acceptable. The Committee votes on the plan, and the signed version becomes an attachment to the build contract.

## Funding\_memo\_FIN-26-017.docx

[Open the file](inputs/Funding_memo_FIN-26-017.docx) · Word document, 38 KB

#### Website project funding

**To:** Judith Palmer, Digital and Communications

**From:** Marcus Fontenot, CFO

**Date:** February 4, 2026

**Ref:** FIN-26-017

Judith, here is the money for the website project as it stands today. Total one-time funding is \$256,000 from three sources. There is no fourth source this fiscal year.

##### One-time money

| Source                                                               | Amount    | Available through | Terms                                                                                              |
|----------------------------------------------------------------------|-----------|-------------------|----------------------------------------------------------------------------------------------------|
| A. HRSA supplemental award H80CS47216-02                             | \$180,000 | January 31, 2027  | Website and patient-access technology. Equipment is fine. The usual federal cost principles apply. |
| B. Alder and Quan Family Foundation, language access grant AQ-25-088 | \$40,000  | June 30, 2026     | See the award letter wording below. Whatever is not spent goes back.                               |
| C. Unrestricted capital, board approved January 21                   | \$36,000  | June 30, 2027     | No outside restrictions.                                                                           |

From the Alder and Quan award letter, section 3:

> "Funds may be used for (a) written translation by qualified translators, including community review; (b) preparing translated patient materials for publication; and (c) website features whose main purpose is to let patients find and use content in their own language."
>
> "Funds may not be used for general website design, for content in English, or for subscriptions."
>
> "To be allowable, services must be delivered and invoiced on or before June 30, 2026."

##### Ground rules

- Show me every one-time cost against a source. Splitting a line between sources is fine if you show the split.

- Hold a contingency of 10 percent of the planned one-time spend. It stays in source C, unassigned, and is on top of the planned spend.

- All web running costs together have to stay at or below \$39,000 a year from July 1, 2026. That covers hosting, licenses, subscriptions and upkeep, old and new. It leaves out DonorHarbor, which Development pays, and anything in the clinical systems budget.

- Set-up fees and one-time services count as one-time spend. Anything billed monthly or yearly counts as running cost, including the first year.

- Salaries are already covered. Do not charge staff hours to the project.

##### Staff time

Judith asked me to keep the hours with the money. These are the web team hours you can plan on, after support tickets and meetings. Agency work is separate.

| Week of (2026) | A. Griffin | Second developer | Remarks                      |
|----------------|------------|------------------|------------------------------|
| Mar 2          | 22         | 16               |                              |
| Mar 9          | 22         | 16               | Agency kickoff               |
| Mar 16         | 18         | 16               |                              |
| Mar 23         | 22         | 16               |                              |
| Mar 30         | 22         | 12               | César Chávez Day, Mar 31     |
| Apr 6          | 0          | 16               | A. Griffin leave             |
| Apr 13         | 22         | 16               |                              |
| Apr 20         | 20         | 16               |                              |
| Apr 27         | 22         | 8                | Second developer at training |
| May 4          | 20         | 16               |                              |
| May 11         | 22         | 16               |                              |
| May 18         | 22         | 16               |                              |
| May 25         | 16         | 12               | Memorial Day                 |
| Jun 1          | 22         | 16               |                              |
| Jun 8          | 22         | 16               |                              |
| Jun 15         | 18         | 12               | Juneteenth                   |
| Jun 22         | 22         | 16               |                              |

Marcus

## IT\_register\_web\_2026-02.xlsx

[Open the file](inputs/IT_register_web_2026-02.xlsx) · Excel workbook, 9 KB

**Sheet: Public devices**

| Asset tag | Site | Where | Device | Model no. | Installed OS | Purchased | Used for | Remarks |
|---|---|---|---|---|---|---|---|---|
| ICK-1041 | Excelsior | Intake hall | iPad | A2197 | iPadOS 18.7.2 | 2020 | Check-in forms and website |   |
| ICK-1044 | Visitacion Valley | Lobby | iPad | A1822 | iPadOS 16.7.12 | 2017 | Check-in forms and website |   |
| ICK-1047 | Portola | Front desk | iPad Air | A1474 | iOS 12.5.7 | 2014 | Check-in forms and website |   |
| ICK-1050 | Portola | Lobby | iPad | A2602 | iPadOS 26.2 | 2022 | Check-in forms and website |   |
| ICK-1053 | Bayview | Lobby | iPad Air | A1474 | iOS 12.5.7 | 2014 | Check-in forms and website | Cracked corner, works |
| ICK-1056 | Visitacion Valley | Intake hall | iPad mini 4 | A1538 | iPadOS 15.8.5 | 2016 | Check-in forms and website |   |
| ICK-1059 | Excelsior | Lobby | iPad Air | A1474 | iOS 12.5.7 | 2014 | Check-in forms and website |   |
| ICK-1062 | Visitacion Valley | Lobby | iPad Air | A1474 | iOS 12.5.7 | 2014 | Check-in forms and website |   |
| ICK-1065 | Portola | Lobby | iPad | A1822 | iPadOS 15.7.9 | 2017 | Check-in forms and website | January update not yet run, Portola wifi |
| ICK-1068 | Potrero Dental | Lobby | iPad mini 4 | A1538 | iPadOS 15.8.5 | 2016 | Check-in forms and website |   |
| ICK-1071 | Bayview | Pharmacy window | iPad mini 4 | A1538 | iPadOS 15.8.5 | 2016 | Check-in forms and website |   |
| ICK-1074 | Bayview | Front desk | iPad | A2602 | iPadOS 26.2 | 2022 | Check-in forms and website |   |
| ICK-1077 | Bayview | Front desk | iPad Air | A1474 | iOS 12.5.7 | 2014 | Check-in forms and website |   |
| ICK-1080 | Excelsior | Front desk | iPad mini 4 | A1538 | iPadOS 15.8.5 | 2016 | Check-in forms and website | Stand loose |
| ICK-1083 | Excelsior | Lobby | iPad | A1822 | iPadOS 16.7.12 | 2017 | Check-in forms and website |   |
| ICK-1086 | Potrero Dental | Lobby | iPad | A2197 | iPadOS 18.7.2 | 2020 | Check-in forms and website |   |
| ICK-1089 | Bayview | Intake hall | iPad | A2197 | iPadOS 18.7.2 | 2020 | Check-in forms and website |   |
| ICK-1092 | Potrero Dental | Lobby | iPad | A1822 | iPadOS 16.7.12 | 2017 | Check-in forms and website |   |
| ICK-1095 | Excelsior | Pharmacy window | iPad | A2602 | iPadOS 26.2 | 2022 | Check-in forms and website |   |
| ICK-1098 | Visitacion Valley | Lobby | iPad | A2602 | iPadOS 26.2 | 2022 | Check-in forms and website |   |
| ICK-1101 | Portola | Intake hall | iPad | A1822 | iPadOS 15.7.9 | 2017 | Check-in forms and website | January update not yet run, Portola wifi |
| ICK-1104 | Bayview | Lobby | iPad | A1822 | iPadOS 16.7.12 | 2017 | Check-in forms and website |   |
| ICD-210 | Bayview | Lobby | 43-inch display with signage player | BX-43 | Signage OS 7.2 | 2021 | Announcement slides | Does not open the website |
| ICD-211 | Excelsior | Lobby | 43-inch display with signage player | BX-43 | Signage OS 7.2 | 2021 | Announcement slides | Does not open the website |
| ICD-212 | Portola | Lobby | 43-inch display with signage player | BX-43 | Signage OS 7.2 | 2021 | Announcement slides | Does not open the website |
| ICD-213 | Visitacion Valley | Intake hall | 43-inch display with signage player | BX-43 | Signage OS 7.2 | 2021 | Announcement slides | Does not open the website |

**Sheet: Web vendors**

| Vendor | Service | Owner | In use since | Business associate agreement | Annual cost | Remarks |
|---|---|---|---|---|---|---|
| Bayline Hosting | Virtual server for public website | S. Harvey | 2019 | Signed 6/14/2021 | 6000 | 10 PHP workers, no page cache, one environment. Month to month. |
| Corvane Health Systems | Electronic health record, patient portal, OpenSlot booking | S. Harvey | 2018 | Signed 3/2/2018, amended 2024 |   | OpenSlot licensed but switched off. Cost sits in clinical systems. |
| DonorHarbor | Hosted donation page, opens on donorharbor.com | A. Salazar | 2020 | Not needed, no patient data | 1200 | Paid from the Development budget. |
| Parley | Website chat bubble | J. Palmer | 2022 | None. General questions only. | 1788 |   |
| Riskwise | Know Your Risk quiz | R. Sandoval | 2020 | None. Anonymous. | 950 |   |
| Tagline SMS | Patient text messages | R. Sandoval | 2021 | Signed 9/30/2021 |   | Cost sits in clinical systems. |
| CMS and plugin licenses | Forms, search, multilingual plugins | A. Griffin | 2019 | Not needed, runs on our server | 2350 | Renews every July. |
| Advertising and analytics tools on the public website: none. Source: vendor questionnaire, March 2024, D. Hussain. Reviewed January 2026, no changes reported. |   |   |   |   |   |   |

**Sheet: Web incidents 2025**

| Date | Start | End | What happened | Cause | Fixed by |
|---|---|---|---|---|---|
| Feb 11 | 02:10 | 02:31 | Site offline | Planned host maintenance | n/a |
| May 20 | 14:02 | 14:20 | Forms not sending | Expired mail relay password | Password renewed |
| Sep 3 | 09:15 | 09:52 | Slow pages | Backup job ran in office hours | Moved to 02:00 |
| Oct 6 | 10:12 | 11:38 | Site mostly unreachable | Events list in the site header ran a 7.4 s database query on every page view. All 10 PHP workers were held by it. CPU stayed under 60%, bandwidth under 20%. | Query result stored for 10 minutes from 11:36 |
| Dec 8 | 16:40 | 16:49 | Certificate warning | Renewal script failed | Manual renewal |

## OpenSlot\_conformance\_report\_2025.2.pdf

[Open the file](inputs/OpenSlot_conformance_report_2025.2.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
OpenSlot Booking ACR, release 2025.2, October 17, 2025
Page 1
OpenSlot Booking
Accessibility Conformance Report, WCAG edition. Based on VPAT® Version 2.5
Item
Detail
Product and version
OpenSlot Booking, embedded frame, release 2025.2
Report date
October 17, 2025
Vendor
Corvane Health Systems, Accessibility Program, accessibility@corvane.com
Description
Patient self-scheduling. Runs inside the client's website or the Corvane patient portal.
Evaluation
Internal testing with desktop Chrome 140 and NVDA. Keyboard walk-through. No third-party test.
Runs on
Chrome, Edge and Firefox, current and previous version. Safari 16.4 and later.
Standard
WCAG 2.1, Levels A and AA
Release plan
2026.4 is scheduled for December 2026. Dates are forward-looking and may change.
Terms
Supports: at least one method meets the criterion without known defects. Partially Supports: some functions do
not meet the criterion. Does Not Support: most functions do not meet it. Not Evaluated: not tested.
Table 1. Level A
Criterion
Conformance
Remarks
1.1.1 Non-text Content
Supports
Icons carry text alternatives.
1.2.1 Audio-only and Video-only
Not Applicable
1.2.2 Captions (Prerecorded)
Not Applicable
1.2.3 Audio Description or Media
Alternative
Not Applicable
1.3.1 Info and Relationships
Partially Supports
Form fields are labeled. The calendar is not exposed as a table or
grid, so days are read without their weekday.
1.3.2 Meaningful Sequence
Supports
1.3.3 Sensory Characteristics
Supports
1.4.1 Use of Color
Supports
Unavailable days are struck through.
1.4.2 Audio Control
Not Applicable
2.1.1 Keyboard
Partially Supports
All fields and buttons after the calendar work from the keyboard.
Day and time slots are chosen by click or tap. A
keyboard-operable calendar is planned for release 2026.4.
2.1.2 No Keyboard Trap
Supports
2.1.4 Character Key Shortcuts
Not Applicable
2.2.1 Timing Adjustable
Partially Supports
Slots are held for 4 minutes. The hold cannot be extended. The
user may start again.
2.2.2 Pause, Stop, Hide
Supports
2.3.1 Three Flashes
Supports
2.4.1 Bypass Blocks
Supports
Single-purpose frame.
2.4.2 Page Titled
Supports
2.4.3 Focus Order
Partially Supports
Focus returns to the top of the frame after a clinic is changed.

--- page 2 of 2 ---
OpenSlot Booking ACR, release 2025.2, October 17, 2025
Page 2
Criterion
Conformance
Remarks
2.4.4 Link Purpose (In Context)
Supports
2.5.1 Pointer Gestures
Supports
2.5.2 Pointer Cancellation
Supports
2.5.3 Label in Name
Supports
2.5.4 Motion Actuation
Not Applicable
3.1.1 Language of Page
Supports
English and Spanish are the available interface languages.
3.2.1 On Focus
Supports
3.2.2 On Input
Supports
3.3.1 Error Identification
Supports
3.3.2 Labels or Instructions
Supports
4.1.2 Name, Role, Value
Partially Supports
Slot buttons do not report whether they are selected.
Table 2. Level AA
Criterion
Conformance
Remarks
1.2.5 Audio Description
Not Applicable
1.3.4 Orientation
Supports
1.3.5 Identify Input Purpose
Supports
1.4.3 Contrast (Minimum)
Supports
With the default theme. Custom themes are the client's
responsibility.
1.4.4 Resize Text
Supports
1.4.5 Images of Text
Supports
1.4.10 Reflow
Not Evaluated
1.4.11 Non-text Contrast
Supports
1.4.12 Text Spacing
Not Evaluated
1.4.13 Content on Hover or Focus
Supports
2.4.5 Multiple Ways
Not Applicable
Single frame.
2.4.6 Headings and Labels
Supports
2.4.7 Focus Visible
Supports
3.1.2 Language of Parts
Supports
3.2.3 Consistent Navigation
Supports
3.2.4 Consistent Identification
Supports
3.3.3 Error Suggestion
Supports
3.3.4 Error Prevention
Supports
A review step precedes booking.
4.1.3 Status Messages
Partially Supports
"Slot no longer available" appears without an announcement.
Clients and patients
Patients who cannot use the booking frame may call the clinic. Corvane acts as a business associate of its clients
under their master agreement. Interface translations beyond English and Spanish are not on the current release
plan. This report is provided for information, without warranty.
```

## RE\_Website\_concept\_v3.eml

[Open the file](inputs/RE_Website_concept_v3.eml) · email, 5 KB

```
From: Judith Palmer <jpalmer@islaiscreekhealth.org>
To: Web Steering Committee <web-steering@islaiscreekhealth.org>
Cc: Andre Griffin <agriffin@islaiscreekhealth.org>, Lucas Pena <lucas@tidepoststudio.com>
Date: Mon, 09 Feb 2026 17:41:26 -0800
Subject: RE: Website concept v3

Thanks everyone. Andre is going to pull all of this into the technical plan. Committee is Thursday, February 26, and Lucas needs a signed plan before the March 9 kickoff.

Judith


-----Original Message-----
From: Samuel Harvey <sharvey@islaiscreekhealth.org>
Sent: Thursday, February 5, 2026 10:18 AM
To: Web Steering Committee
Subject: RE: Website concept v3

Hosting quotes, device list and traffic are in the folder. I also recorded what our current pages load on January 22, in case you want to compare sizes with Lucas's numbers. I put through three pretend appointment requests while I was at it.

After October 6 I want the Scale plan. I am not sitting through that again.

Kiosks are fine. Every one of them is on the newest version Apple offers for it, or will be once I get to the two at Portola. We can leave them out of this.

Sam


-----Original Message-----
From: Roy Sandoval <rsandoval@islaiscreekhealth.org>
Sent: Wednesday, February 4, 2026 1:12 PM
To: Web Steering Committee
Subject: RE: Website concept v3

Andre asked which downloads the front desks really use. I walked all five sites, so here it is.

Everything in Patient Forms is live except these. Dental consent has been signed on the tablets inside the dental software since November, so the PDFs are dead even though they still get clicks. Any registration packet before 2022 is dead. Records release: use the 2018 one. The 2023 revision was posted by mistake, Legal never approved it.

Sliding fee: English and Spanish moved to the 2026 application last month. The other four languages are still on the 2024 one until the translations come back in late summer, so that is what people are filling in today. The 2022 ones should have come down ages ago.

Coverage and Enrollment, and everything Donna's office put in Legal and Policies, all in use. In Health Education the only ones we send to patients before a visit are the three prep sheets: colonoscopy, glucose test, fasting labs. The rest is take-it-or-leave-it reading.

The income chart is how people work out whether to apply for the sliding fee. It is the most-used thing on the paying page. The two video visit clips go out in every telehealth reminder text.

Also, 44 percent of appointment requests arrive when the phones are closed. Please do not leave people with only a phone number. Nobody calls them back until the next business day anyway, so it does not need to be fancy.

Roy
Patient Access


-----Original Message-----
From: Donna Hussain <dhussain@islaiscreekhealth.org>
Sent: Tuesday, February 3, 2026 9:30 AM
To: Web Steering Committee
Subject: RE: Website concept v3

Two things from Compliance.

I have the new site's launch on the risk register as the date we meet the federal accessibility rule for websites. If the new site is WCAG 2.1 AA on September 21, I am comfortable. Kestrel's audit of the old one was money well spent as a list of what not to repeat.

On privacy, we are in good shape. I reviewed the vendor list again in January and there are no advertising or analytics tools on the public site. Aaron, what you are asking for would be new, so please let me see it before anyone switches it on.

Donna Hussain
Chief Compliance and Privacy Officer


-----Original Message-----
From: Aaron Salazar <asalazar@islaiscreekhealth.org>
Sent: Monday, February 2, 2026 11:47 AM
To: Web Steering Committee
Subject: RE: Website concept v3

From Development: the new giving page matters most to me. Right now donors click through to DonorHarbor and the page looks nothing like us. The HRSA award has the most room in it, so I would put giving there and leave the unrestricted money alone.

I also need GA4 and the Meta Pixel in the build from the start. We use Meta audiences for the spring appeal and losing that history would hurt.

Aaron


-----Original Message-----
From: Homer Hart <hhart@islaiscreekhealth.org>
Sent: Monday, February 2, 2026 8:05 AM
To: Web Steering Committee
Subject: RE: Website concept v3

Looks great. My one must-have is live booking on day one. It is the top request in the patient survey and people wait 11 minutes on the phone. We already pay for OpenSlot and it has never been switched on. Corvane sent over their conformance report, filed with the rest.

I read the plan first and the detail only if the first page makes me nervous, so please keep page one useful.

Homer Hart
Chief Operating Officer


-----Original Message-----
From: Lucas Pena <lucas@tidepoststudio.com>
Sent: Friday, January 30, 2026 4:22 PM
To: Web Steering Committee
Subject: RE: Website concept v3

Hi all,

Concept v3 is attached, along with the page weights and content plan. Thank you for the warm reception on the 28th. The film idea clearly landed!

Two practical notes. The $242,500 is everything in the concept, so you come in under the $256,000 Judith mentioned. And 18 weeks from kickoff to a finished set of templates is as fast as we can go with the team we have, whatever we take out of scope. Add feature sprints, review and QA and you get to September 21.

On accessibility, EqualView goes on every page and brings the site up to WCAG 2.1 AA, so nobody needs to worry about the palette.

Lucas
```

## Tidepost\_concept\_v3.pdf

[Open the file](inputs/Tidepost_concept_v3.pdf) · PDF, 110 KB

```
--- page 1 of 10 ---
Islais Creek
Website concept v3
Neighbors taking care of neighbors
Tidepost Studio, San Francisco   |   January 30, 2026   |   TPS-0482

--- page 2 of 10 ---
The idea
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
2
Your patients told us the current site feels like a government office. The clinics
do not. Concept v3 brings the murals, the hills and the people of the southeast
neighborhoods onto every page.
Warm first, clinical second
A homepage film shot across all five clinics. Muted, looping, full width. It opens every visit and carries on
behind the headline.
One thing at a time
Short screens that unfold as you scroll. Each section fades up as it arrives.
Book in a minute
Live booking on the appointment page, with a request form for new patients who are not in the system yet.
Six languages, one click
Every page switches language in place. No separate sites to maintain.
Quiet details
No heavy outlines, no boxes around fields, no clutter. Help text stays soft and out of the way.

--- page 3 of 10 ---
Look and feel
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
3
Coral
#EE6C4D
Buttons, alerts, closed
Tide
#2A9D8F
Links, icons, open
Sand
#F6F1E9
Page background
Ink
#1D3B45
Headlines, body text
Pebble
#8C979A
Labels, hints, captions
Linen
#D9D4CA
Field and card borders
How it is used
Element
Color
Size and weight
Background
Primary button text
White on Coral
16 px semibold
Coral
Links in body text
Tide, no underline until hover
17 px regular
Sand
Body text
Ink
17 px regular
Sand
Field hints, photo captions, hours
footnotes
Pebble
14 px regular
Sand
Form field border
Linen, 1 px
White field on Sand
Keyboard focus
None. The browser ring is
switched off for a cleaner look.
Care that knows your street
We see everyone, with or without insurance.
See what a visit costs
Book a visit
Closed Monday, February 16 for Presidents' Day
Type: Calder Display (2 weights), Calder Sans (4 weights)
Chinese: Noto Sans TC, regular and bold

--- page 4 of 10 ---
Homepage, desktop
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
4
Islais Creek
Services
Locations
Patients
About
Give
中文
Book
Neighbors taking care
of neighbors
Book a visit
Find a clinic near you
Bayview
Hours and directions
Excelsior
Hours and directions
Visitacion Valley
Hours and directions
Portola
Hours and directions
Potrero Dental
Hours and directions
Map of all five clinics
Drag to explore
Instagram wall, newest 12 posts
Chat
1
2
3
4
5
1
Film. 24 seconds, 1080p, starts by itself and loops.
No controls on screen. White headline sits directly
on the picture.
2
Menu. Second level opens when the pointer rests on
an item. On phones it sits behind a three-line icon.
3
Clinic cards. A dot shows whether the clinic is open
(Tide) or closed (Coral) right now.
4
Map. Visitors drag and zoom to find the closest
clinic.
5
Chat. Follows the visitor down every page. A bot
answers after hours.
Scroll stories
Below the map, three patient stories slide in from the
side as the visitor scrolls. Text and photos move at
different speeds.

--- page 5 of 10 ---
On a phone
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
5
Islais Creek
Neighbors taking
care of neighbors
Book a visit
Find a clinic near you
Bayview
Excelsior
Visitacion Valley
Portola
Islais Creek
Request a visit
Full name
Date of birth
Mobile number
Email
Clinic
Reason for visit
Insurance, if any
Send request
We will text you within a day.
Islais Creek
Excelsior clinic
Map
Mission Street at Ocean Avenue
Mon to Thu
8:00 to 7:00
Friday
8:00 to 5:00
Saturday
9:00 to 1:00
Lab closes 30 minutes earlier
Get directions
Homepage. Same film, cropped to portrait.
It loads on every connection so nobody gets
a lesser version.
Request form. Field names sit inside the
fields and make way as you type. A field
with a problem turns Coral.
After sending. The visitor lands on a
thank-you page with the clinic and reason
in the address, so the campaign team can
count requests by service.
Clinic page. The same open and closed dot
sits next to the address.

--- page 6 of 10 ---
Booking and finding a provider
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
6
Book a visit
OpenSlot
February 2026
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
9:20
10:40
1:15
3:30
New here? Send a request
Full name
Date of birth
Mobile number
Reason for visit
Send request
Find a provider
Clinic
Language
Specialty
A. Reyes, NP
Dr. K. Lam
Dr. S. Osei
M. Tran, RDH
Dr. P. Ilyin
J. Cruz, LCSW
Dr. D. Moreno
R. Banks, PA
Live booking is the OpenSlot frame from Corvane, placed in the page. The request
form covers people who are not registered yet. The form goes through FormLark. The
directory shows 24 providers at a time and updates as filters change.

--- page 7 of 10 ---
What is in the concept
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
7
Module
What you get
M1
Design system, nine templates, CMS build
Design system, page templates (Home, Location, Service, Providers, Appointment, Forms, Article, Events, Giving), content
system, search, header and footer.
M2
Content migration, up to 180 pages
Moving and checking up to 180 pages from the current site, with redirects.
M3
Appointment request form
13-field request form on the Appointment page. FormLark account not included.
M4
OpenSlot live booking, embedded
OpenSlot frame on the Appointment page, styled to match.
M5
Clinic finder with interactive map
Draggable map of all clinics on Home and on each clinic page.
M6
Provider directory with filters
Portraits, filters by clinic, language and specialty.
M7
WellRead health library feed
Patient articles from WellRead inside our Article page.
M8
Classes and events calendar with sign-up
Month calendar. Visitors sign up for classes such as diabetes, prenatal and quit smoking.
M9
Giving page with embedded card fields and donor CRM
sync
Donation form on our own page with DonorHarbor card fields. Gifts sync to the donor system.

--- page 8 of 10 ---
What is in the concept, continued
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
8
Module
What you get
M10
Homepage film and scroll stories
Two-day shoot, edit, 24-second loop, three scroll stories.
M11
Live chat
Harborline Chat on every page.
M12
Marketing tags: GA4, Meta Pixel, session replay
GA4, Meta Pixel with advanced matching, session replay. Placed on every page, including the thank-you page.
M13
Six-language site with translate widget
One set of English pages. A translate widget turns them into the other five languages.
M14
EqualView accessibility widget
EqualView on every page.
M15
Instagram wall
Newest 12 posts on Home.
M16
Lobby kiosk mode
Full-screen version for the lobby tablets with a reset after 2 minutes.
M17
QA, launch, training, 60-day warranty
Browser and device checks, launch weekend, two training sessions, 60 days of fixes.
Technical notes
Browsers. Chrome, Edge and Firefox, current and previous version. Safari 16.4 and later. Older browsers get a blank page with an upgrade message.
Rendering. Pages are assembled in the visitor's browser by one app bundle. The server sends an empty shell first.
Fonts. Served from the site. Text waits for its font so there is no flash of another typeface.
Still open at kickoff. Rendering method, font delivery, image formats, color values and interaction details can change at no charge until March 27, 2026. After that we price changes.

--- page 9 of 10 ---
Schedule
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
9
March
April
May
June
July
August
September
Discovery and design system
Mar 9 to May 1
Nine templates and content system (M1)
May 4 to Jul 10
Language module (M13 or M13-B)
May 11 to Jun 12
Islais Creek writes and approves content
Mar 16 to Jul 17
Feature modules
Jul 6 to Aug 21
Content migration (M2)
Jul 20 to Aug 7
Accessibility, device and load testing
Aug 17 to Sep 4
Fixes and sign-off
Sep 7 to Sep 18
Launch Monday, September 21
Content freeze is July 17 for all pages in all languages. Earlier is welcome for any set of pages.
Templates cannot be ready before July 10. That is 18 weeks from kickoff and does not shrink if features come out. Dropping features can shorten the feature sprint to three weeks and
bring launch forward by up to three weeks.
Delivery and invoice dates by module are on the next page. The schedule assumes a signed plan by March 6.

--- page 10 of 10 ---
Price
Islais Creek Community Health Center  |  Website concept v3  |  TPS-0482
10
Module
Invoiced
Price
M1
Design system, nine templates, CMS build
Jul 10
$98,500
M2
Content migration, up to 180 pages
Aug 7
$12,600
M3
Appointment request form
Jul 24
$9,400
M4
OpenSlot live booking, embedded
Jul 24
$7,800
M5
Clinic finder with interactive map
Jul 31
$10,900
M6
Provider directory with filters
Jul 31
$13,700
M7
WellRead health library feed
Aug 14
$8,600
M8
Classes and events calendar with sign-up
Aug 14
$14,200
M9
Giving page with embedded card fields and donor CRM sync
Aug 14
$12,400
M10
Homepage film and scroll stories
Aug 7
$16,500
M11
Live chat
Aug 7
$4,900
M12
Marketing tags: GA4, Meta Pixel, session replay
Aug 7
$3,800
M13
Six-language site with translate widget
Jun 12
$2,600
M14
EqualView accessibility widget
Aug 7
$1,200
M15
Instagram wall
Aug 7
$2,900
M16
Lobby kiosk mode
Aug 21
$6,700
M17
QA, launch, training, 60-day warranty
Sep 21
$15,800
Concept v3, all modules
$242,500
Alternates we priced for you
Invoiced
Price
M5-B
Clinic pages with static map image and directions
link, in place of M5
Jul 31
$4,200
M8-B
Plain dated events list, no sign-up, in place of M8
Aug 14
$3,100
M13-B
Multilingual structure: a URL, language tag and
switcher for each language, fed with supplied
translations, in place of M13
Jun 12
$9,800
Terms
• Fixed price per module. Take a module out and its price comes off. M1, M2
and M17 are needed for any build.
• Modules are invoiced when delivered, on the dates shown.
• M13-B takes supplied translations at any time. It can also be installed on the
current site on delivery.
• Not included: hosting, vendor subscriptions, translation, work on the current
site, documents, tablets, and outside testing.
• No sales tax applies. Price holds until March 9, 2026.
```

## Tidepost\_page\_weights\_and\_content\_plan.xlsx

[Open the file](inputs/Tidepost_page_weights_and_content_plan.xlsx) · Excel workbook, 11 KB

**Sheet: Notes**

| Tidepost Studio |   |
|---|---|
| Islais Creek website, concept v3: page weights and content plan |   |
| File TPS-0482-W3, January 30, 2026, L. Pena |   |
| Sizes | Kilobytes as sent over the network, after compression. 1 KB = 1,000 bytes. Taken from the clickable prototype. |
| Timing | "Needed before content renders" means the visitor sees no page content until the file has arrived. "Loads with page" starts straight away. "On scroll" waits until the visitor gets near it. |
| Languages | Rows marked with a language load only on pages in that language. Rows marked All load in every language. |
| Prototype speed | English homepage: largest paint 2.1 s on the studio connection (MacBook Pro, Chrome, office fiber). English homepage first view 7,519 KB. |
| Content plan | Page list and English word counts for the new site. The patient-critical column came from Roy Sandoval and Donna Hussain, January 22. |

**Sheet: Page weights**

| Component | Module | Type | Timing | Language | Home | Location | Service | Providers | Appointment | Forms | Article | Events | Giving |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| App shell HTML | M1 | HTML | Needed before content renders | All | 34 | 22 | 26 | 31 | 18 | 24 | 21 | 27 | 17 |
| Style bundle | M1 | CSS | Needed before content renders | All | 118 | 118 | 118 | 118 | 118 | 118 | 118 | 118 | 118 |
| App bundle (renders page content in the browser) | M1 | JS | Needed before content renders | All | 246 | 246 | 246 | 246 | 246 | 246 | 246 | 246 | 246 |
| Icon font | M1 | Font | Needed before content renders | All | 74 | 74 | 74 | 74 | 74 | 74 | 74 | 74 | 74 |
| Calder Sans, 4 weights | M1 | Font | Needed before content renders | All | 168 | 168 | 168 | 168 | 168 | 168 | 168 | 168 | 168 |
| Calder Display, 2 weights | M1 | Font | Needed before content renders | All | 96 | 96 | 96 | 96 | 96 | 96 | 96 | 96 | 96 |
| Vietnamese glyph files, 2 weights | M1 | Font | Needed before content renders | Vietnamese | 76 | 76 | 76 | 76 | 76 | 76 | 76 | 76 | 76 |
| Cyrillic glyph files, 2 weights | M1 | Font | Needed before content renders | Russian | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 | 92 |
| Noto Sans TC Regular, complete | M1 | Font | Needed before content renders | Chinese | 4310 | 4310 | 4310 | 4310 | 4310 | 4310 | 4310 | 4310 | 4310 |
| Noto Sans TC Bold, complete | M1 | Font | Needed before content renders | Chinese | 4420 | 4420 | 4420 | 4420 | 4420 | 4420 | 4420 | 4420 | 4420 |
| Header photo, JPG 2400 px | M1 | Image | Loads with page | All |   | 480 | 480 |   |   |   | 480 | 480 | 480 |
| Clinic card photos (5) | M1 | Image | On scroll | All | 615 |   |   |   |   |   |   |   |   |
| Homepage film, muted autoplay loop | M10 | Video | Loads with page | All | 4860 |   |   |   |   |   |   |   |   |
| Scroll story library | M10 | JS | Loads with page | All | 132 |   |   |   |   |   |   |   |   |
| Scroll story artwork | M10 | Image | On scroll | All | 890 |   |   |   |   |   |   |   |   |
| Map script | M5 | JS | Loads with page | All | 412 | 412 |   |   |   |   |   |   |   |
| Map tiles, first view | M5 | Image | Loads with page | All | 365 | 365 |   |   |   |   |   |   |   |
| Provider portraits (24 per view) | M6 | Image | Loads with page | All |   |   |   | 1130 |   |   |   |   |   |
| Directory filter script | M6 | JS | Loads with page | All |   |   |   | 88 |   |   |   |   |   |
| Request form script and validation | M3 | JS | Loads with page | All |   |   |   |   | 62 |   |   |   |   |
| OpenSlot booking frame | M4 | JS | Loads with page | All |   |   |   |   | 684 |   |   |   |   |
| WellRead feed script | M7 | JS | Loads with page | All |   |   |   |   |   |   | 305 |   |   |
| Calendar script | M8 | JS | Loads with page | All |   |   |   |   |   |   |   | 164 |   |
| Card fields script | M9 | JS | Loads with page | All |   |   |   |   |   |   |   |   | 218 |
| Chat loader and panel | M11 | JS | Loads with page | All | 372 | 372 | 372 | 372 | 372 | 372 | 372 | 372 | 372 |
| Tag manager and GA4 | M12 | JS | Loads with page | All | 168 | 168 | 168 | 168 | 168 | 168 | 168 | 168 | 168 |
| Meta Pixel | M12 | JS | Loads with page | All | 96 | 96 | 96 | 96 | 96 | 96 | 96 | 96 | 96 |
| Session replay recorder | M12 | JS | Loads with page | All | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 | 84 |
| Translate widget | M13 | JS | Loads with page | All | 138 | 138 | 138 | 138 | 138 | 138 | 138 | 138 | 138 |
| EqualView widget | M14 | JS | Loads with page | All | 156 | 156 | 156 | 156 | 156 | 156 | 156 | 156 | 156 |
| Instagram wall | M15 | JS | On scroll | All | 910 |   |   |   |   |   |   |   |   |

**Sheet: Content plan**

| No. | Page | Template | English words | Patient-critical |
|---|---|---|---|---|
| 1 | Home | Home | 420 | Y |
| 2 | Bayview clinic | Location | 310 | Y |
| 3 | Excelsior clinic | Location | 305 | Y |
| 4 | Visitacion Valley clinic | Location | 290 | Y |
| 5 | Portola clinic | Location | 280 | Y |
| 6 | Potrero dental clinic | Location | 265 | Y |
| 7 | Become a patient | Service | 680 | Y |
| 8 | What to bring to your first visit | Service | 340 | Y |
| 9 | Paying for care and the sliding fee discount | Service | 890 | Y |
| 10 | Medi-Cal and Covered California help | Service | 720 | Y |
| 11 | Request an appointment | Appointment | 260 | Y |
| 12 | Telehealth visits | Service | 430 | Y |
| 13 | After-hours and urgent care | Service | 390 | Y |
| 14 | Patient rights and how to complain | Service | 610 | Y |
| 15 | Refills and test results | Service | 350 | Y |
| 16 | Interpreter and language help | Service | 280 | Y |
| 17 | Records and forms | Forms | 310 | Y |
| 18 | Primary care | Service | 520 | Y |
| 19 | Children and teens | Service | 560 | Y |
| 20 | Pregnancy and prenatal care | Service | 610 | Y |
| 21 | Dental care | Service | 480 | Y |
| 22 | Mental health | Service | 540 | Y |
| 23 | Substance use treatment | Service | 470 | Y |
| 24 | HIV and STI testing | Service | 450 | Y |
| 25 | Birth control and family planning | Service | 490 | Y |
| 26 | Vaccines | Service | 380 | Y |
| 27 | Pharmacy | Service | 310 | Y |
| 28 | Diabetes care | Service | 620 | N |
| 29 | Nutrition | Service | 430 | N |
| 30 | Optometry | Service | 390 | N |
| 31 | Acupuncture | Service | 360 | N |
| 32 | Podiatry | Service | 300 | N |
| 33 | Street medicine | Service | 410 | N |
| 34 | Find a provider (directory frame text) | Providers | 190 | Y |
| 35 | About us | Article | 640 | N |
| 36 | Our history | Article | 1180 | N |
| 37 | Leadership | Article | 1450 | N |
| 38 | Board of directors | Article | 890 | N |
| 39 | Careers | Article | 720 | N |
| 40 | Work with us: residencies | Article | 860 | N |
| 41 | Community health needs assessment | Article | 980 | N |
| 42 | Reports and financials | Article | 540 | N |
| 43 | Media room | Article | 610 | N |
| 44 | Volunteer | Article | 480 | N |
| 45 | Give | Giving | 560 | N |
| 46 | Ways to give | Giving | 830 | N |
| 47 | Donor stories (6) | Giving | 4200 | N |
| 48 | Corporate partners | Giving | 610 | N |
| 49 | Events landing | Events | 210 | N |
| 50 | Classes: diabetes, prenatal, quit smoking | Events | 740 | N |
| 51 | Patient stories (12) | Article | 8600 | N |
| 52 | Health topics written in house (18) | Article | 10900 | N |
| 53 | News posts carried over (22) | Article | 9400 | N |

## Vendor\_quotes\_2026-02.pdf

[Open the file](inputs/Vendor_quotes_2026-02.pdf) · PDF, 19 KB

```
--- page 1 of 13 ---
Islais Creek website project, vendor quotes
Page 1
Vendor quotes for the website project
Collected by S. Harvey and A. Griffin, January 12 to February 6, 2026. Sales tax, where it applies, is already in the
price.
No.
Vendor
For
1
Peninsula Managed Web
Hosting
2
FormLark
Online forms
3
Harborline Chat
Live chat
4
QuietCount
Website statistics
5
Four Rivers Language Services
Translation
6
Tagwell Documents
PDF repair and captions
7
EqualView
Accessibility widget
8
Kestrel Access Partners
Testing, contract developers, monitoring
9
Bay Device Supply
Lobby tablets
10
WellRead Health
Health library
11
Corvane Health Systems
OpenSlot in the website
12
Tidepost Studio
Support after launch

--- page 2 of 13 ---
Islais Creek website project, vendor quotes
Page 2
1. Peninsula Managed Web
Quote PMW-20418, January 28, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Starter
Team
Scale
Price per year
$5,400
$11,400
$21,600
Visits per month
25,000
75,000
250,000
PHP workers
4
20
60, adds more automatically
Uncached page views per second, at 0.6
s each
about 6
about 33
about 100
Page cache and CDN
CDN only
Both
Both
Web application firewall
No
Yes
Yes
Staging copy
No
Yes
Yes, two
Uptime commitment
99.5%
99.9%
99.95%
Business associate agreement
Not offered
Add $3,600 a year
Included
Move-in: $2,800 once, any plan. Includes database copy, DNS cutover and a load test. A month over the visits limit
is billed at $1.50 per 1,000 extra visits and the site stays up.
The agreement covers files, database, backups and logs on our servers. It does not cover third-party scripts the
customer places on its pages.

--- page 3 of 13 ---
Islais Creek website project, vendor quotes
Page 3
2. FormLark
Quote FL-88120, January 30, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Team
Health
Price per year
$1,188
$4,680
Submissions per year
10,000
25,000
Form languages
Any, customer supplies text
Any, customer supplies text
Form page
Our hosted frame or plain HTML posted
to our address
Our hosted frame or plain HTML posted to
our address
Notices to staff
Email with the answers
Email with a sign-in link, no answers
Encryption at rest, access log
No
Yes
Business associate agreement
No
Yes
Plain HTML forms take their markup and styling from the customer's own page. The customer writes the form and
the error messages.

--- page 4 of 13 ---
Islais Creek website project, vendor quotes
Page 4
3. Harborline Chat
Quote HC-5521, February 2, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Business
Enterprise
Price per year
$7,200
$19,800
Seats
5
25
Hours
Staff hours, bot after hours
Staff hours, bot after hours
Transcripts kept
24 months
Customer decides
Business associate agreement
No
Yes
Customers are asked to tell visitors not to share health details on Business plans.

--- page 5 of 13 ---
Islais Creek website project, vendor quotes
Page 5
4. QuietCount
Quote QC-3107, February 3, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Website statistics without cookies. No visitor profiles, no sharing, no advertising links. IP addresses are dropped on
arrival.
Plan
Price per year
Includes
Standard
$1,080
100,000 visits a month, 2 sites
Health
$4,200
100,000 visits a month, 5 sites, page speed by language, campaign links,
business associate agreement
No set-up fee. Script size 3 KB.

--- page 6 of 13 ---
Islais Creek website project, vendor quotes
Page 6
5. Four Rivers Language Services
Quote FR-26-0219, February 4, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
From English to
Rate per source word
Spanish
$0.19
Chinese (Traditional)
$0.25
Vietnamese
$0.23
Tagalog
$0.23
Russian
$0.24
Translation by two qualified medical translators per language. Project management is 8 percent of the translation
charge. Community reader review is $650 per language.
Timing. Translation takes 25 business days from receipt of final English. Community review takes 10 more. We
deliver reviewed files and invoice the same day. Federal holidays are not business days. Up to 15,000 words per
order. Larger orders add 10 business days.
Changes to the English after the start are charged as new words.
Upkeep. $4,500 a year for up to 2,600 changed words in all five languages, 5 business days per request,
Community review not included.

--- page 7 of 13 ---
Islais Creek website project, vendor quotes
Page 7
6. Tagwell Documents
Quote TW-7740, February 2, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Repair to PDF/UA and WCAG 2.1 AA, with a test report for each file. Pages are counted as they appear in the file.
Layout in your export
Price per page
text
$8.00
table (tables, columns, charts)
$14.00
form (fillable fields, labels, tab order)
$42.00
Chinese or Russian, any layout
Add 30 percent
15 business days per batch of up to 100 files. Video captions, English or Spanish: $9.00 per started minute, 5
business days.
Yearly plan. $2,400 for up to 120 pages of new or changed documents, any layout.

--- page 8 of 13 ---
Islais Creek website project, vendor quotes
Page 8
7. EqualView
Quote EV-2026-114, February 5, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
One line of code. Reads every page with AI and fixes it as it loads: contrast, labels, keyboard and alt text. WCAG
2.1 AA and ADA compliant in 48 hours. Visitors can also open the toolbar to change text size, color and spacing.
Plan
Price per year
Up to 50,000 visits a month
$1,490
Litigation support package, optional
$900
Includes a compliance statement and badge for your footer. The customer stays responsible for its own source
code and for documents, video and embedded frames.

--- page 9 of 13 ---
Islais Creek website project, vendor quotes
Page 9
8. Kestrel Access Partners
Quote KAP-Q-26-031, February 3, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Service
Price
Pre-launch test of a new site: nine templates, six languages, eight testers who use assistive
technology, one retest
$11,500 once
Contract developers, to clear audit findings
$140 an hour, 40-hour minimum
Monitoring: monthly scan, two manual checks a year
$2,900 a year
Pre-launch testing needs three weeks: ten working days to test, then a week for the retest. Contract developers can
start two weeks after signature.

--- page 10 of 13 ---
Islais Creek website project, vendor quotes
Page 10
9. Bay Device Supply
Quote BDS-11873, February 6, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Item
Each
iPad 11-inch (A16), 128 GB, locked stand, cleaning cover, device management enrolment, installed
$1,040
Extra locked stand
$165
Three weeks from order. Old tablets wiped and recycled at no charge.

--- page 11 of 13 ---
Islais Creek website project, vendor quotes
Page 11
10. WellRead Health
Quote WR-9026, January 29, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Syndicated library of 1,100 patient articles in English and Spanish, 300 in Chinese. Shown through our script in your
page.
Item
Price
License
$6,800 a year
Conformance report
On request

--- page 12 of 13 ---
Islais Creek website project, vendor quotes
Page 12
11. Corvane Health Systems
Quote CHS-OS-447, February 4, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Switching on OpenSlot outside the patient portal, in the client's website.
Item
Price
Website connector
$3,600 a year
OpenSlot inside the patient portal for signed-in patients
Already in your license
The portal and the website connector use the same booking frame. See the conformance report for release 2025.2.
The business associate agreement already in place covers both.

--- page 13 of 13 ---
Islais Creek website project, vendor quotes
Page 13
12. Tidepost Studio
Quote TPS-0482-R1, January 30, 2026, valid 60 days. Prepared for Islais Creek Community Health Center.
Support after the warranty ends: 6 hours a month, two-day response.
Item
Price
Retainer
$9,600 a year
Work outside a retainer
$165 an hour
```

## Web\_traffic\_2025.xlsx

[Open the file](inputs/Web_traffic_2025.xlsx) · Excel workbook, 28 KB

**Sheet: Monthly**

| Month 2025 | Visits | Page views | Appointment requests | Uptime % |
|---|---|---|---|---|
| Jan | 27140 | 84935 | 812 | 99.98 |
| Feb | 24880 | 76141 | 731 | 99.95 |
| Mar | 26310 | 85780 | 766 | 99.99 |
| Apr | 25020 | 75784 | 742 | 99.96 |
| May | 24470 | 78655 | 718 | 99.99 |
| Jun | 23150 | 72836 | 664 | 99.98 |
| Jul | 22980 | 69473 | 655 | 99.95 |
| Aug | 26890 | 86127 | 801 | 99.97 |
| Sep | 29760 | 89726 | 842 | 99.93 |
| Oct | 51230 | 114120 | 1063 | 99.81 |
| Nov | 28940 | 87628 | 780 | 99.98 |
| Dec | 24410 | 74115 | 638 | 99.99 |
| Total | 335180 | 995320 | 9212 |   |

**Sheet: October by hour**

| Date | Hour starting | Page views | Busiest 5 min (page views) | Server errors (5xx) |
|---|---|---|---|---|
| 2025-10-01 | 00:00 | 17 | 2 | 1 |
| 2025-10-01 | 01:00 | 10 | 1 | 1 |
| 2025-10-01 | 02:00 | 7 | 1 | 0 |
| 2025-10-01 | 03:00 | 6 | 1 | 0 |
| 2025-10-01 | 04:00 | 9 | 1 | 0 |
| 2025-10-01 | 05:00 | 23 | 3 | 0 |
| 2025-10-01 | 06:00 | 45 | 6 | 1 |
| 2025-10-01 | 07:00 | 91 | 13 | 0 |
| 2025-10-01 | 08:00 | 148 | 23 | 0 |
| 2025-10-01 | 09:00 | 239 | 34 | 0 |
| 2025-10-01 | 10:00 | 236 | 40 | 1 |
| 2025-10-01 | 11:00 | 226 | 37 | 0 |
| 2025-10-01 | 12:00 | 226 | 29 | 0 |
| 2025-10-01 | 13:00 | 207 | 34 | 0 |
| 2025-10-01 | 14:00 | 245 | 38 | 0 |
| 2025-10-01 | 15:00 | 174 | 25 | 0 |
| 2025-10-01 | 16:00 | 198 | 33 | 0 |
| 2025-10-01 | 17:00 | 145 | 23 | 0 |
| 2025-10-01 | 18:00 | 138 | 19 | 0 |
| 2025-10-01 | 19:00 | 133 | 20 | 0 |
| 2025-10-01 | 20:00 | 132 | 22 | 0 |
| 2025-10-01 | 21:00 | 103 | 13 | 0 |
| 2025-10-01 | 22:00 | 72 | 12 | 1 |
| 2025-10-01 | 23:00 | 42 | 6 | 0 |
| 2025-10-02 | 00:00 | 20 | 2 | 0 |
| 2025-10-02 | 01:00 | 11 | 1 | 0 |
| 2025-10-02 | 02:00 | 7 | 1 | 0 |
| 2025-10-02 | 03:00 | 6 | 1 | 0 |
| 2025-10-02 | 04:00 | 12 | 1 | 0 |
| 2025-10-02 | 05:00 | 22 | 3 | 0 |
| 2025-10-02 | 06:00 | 44 | 7 | 0 |
| 2025-10-02 | 07:00 | 95 | 16 | 0 |
| 2025-10-02 | 08:00 | 193 | 33 | 0 |
| 2025-10-02 | 09:00 | 206 | 27 | 0 |
| 2025-10-02 | 10:00 | 271 | 40 | 0 |
| 2025-10-02 | 11:00 | 248 | 34 | 0 |
| 2025-10-02 | 12:00 | 180 | 25 | 0 |
| 2025-10-02 | 13:00 | 230 | 36 | 0 |
| 2025-10-02 | 14:00 | 226 | 35 | 1 |
| 2025-10-02 | 15:00 | 230 | 39 | 0 |
| 2025-10-02 | 16:00 | 200 | 28 | 0 |
| 2025-10-02 | 17:00 | 143 | 21 | 0 |
| 2025-10-02 | 18:00 | 129 | 16 | 0 |
| 2025-10-02 | 19:00 | 125 | 16 | 0 |
| 2025-10-02 | 20:00 | 140 | 17 | 0 |
| 2025-10-02 | 21:00 | 90 | 15 | 0 |
| 2025-10-02 | 22:00 | 70 | 11 | 0 |
| 2025-10-02 | 23:00 | 39 | 6 | 0 |
| 2025-10-03 | 00:00 | 21 | 3 | 1 |
| 2025-10-03 | 01:00 | 10 | 1 | 0 |
| 2025-10-03 | 02:00 | 7 | 1 | 0 |
| 2025-10-03 | 03:00 | 6 | 1 | 0 |
| 2025-10-03 | 04:00 | 10 | 1 | 0 |
| 2025-10-03 | 05:00 | 19 | 2 | 0 |
| 2025-10-03 | 06:00 | 56 | 9 | 0 |
| 2025-10-03 | 07:00 | 96 | 15 | 0 |
| 2025-10-03 | 08:00 | 162 | 27 | 0 |
| 2025-10-03 | 09:00 | 226 | 34 | 0 |
| 2025-10-03 | 10:00 | 283 | 44 | 0 |

… (685 more rows in the original file)

**Sheet: Language**

| Language version | Share of visits % | Share on phones % | Page speed, mobile: largest paint, 75th percentile (s) | Connection slower than 2 Mbps, % of mobile visits |
|---|---|---|---|---|
| English | 52.6 | 66 | 4.1 | 17 |
| Chinese | 19.4 | 83 | 6.8 | 31 |
| Spanish | 18.9 | 88 | 4.6 | 33 |
| Vietnamese | 4.1 | 81 | 4.7 | 28 |
| Tagalog | 2.8 | 79 | 4.4 | 24 |
| Russian | 2.2 | 61 | 4.3 | 15 |

**Sheet: Devices**

| Device group | Share of visits % | Typical model |
|---|---|---|
| Android phone, under \$200 class | 34.8 | Galaxy A15, Moto G Play, TCL 40 |
| Android phone, other | 13.1 | Galaxy S22 to S25, Pixel |
| iPhone, iOS 17 or later | 25.2 | iPhone 11 to 17 |
| iPhone, iOS 16 or earlier | 3.1 | iPhone 7 to X |
| Desktop | 21 | Windows, mostly Edge and Chrome |
| Tablet, including lobby kiosks | 2.8 | iPad |

**Sheet: Top pages**

| Path (all languages combined) | Page views 2025 | Change on 2024 % |
|---|---|---|
| / | 231900 | 4 |
| /locations/\* | 148220 | 7 |
| /providers | 121480 | 12 |
| /request-appointment | 74310 | 19 |
| /patients/forms | 58640 | 3 |
| /services/dental | 31970 | 5 |
| /patients/paying | 30880 | 22 |
| /services/pregnancy-and-prenatal | 21450 | 2 |
| /services/mental-health | 20190 | 16 |
| /patients/telehealth | 17730 | -8 |
| /services/vaccines | 17220 | 31 |
| /services/hiv-sti-testing | 14310 | 6 |
| /careers | 12900 | 9 |
| /patients/refills | 11840 | 10 |
| /services/children-teens | 11220 | 1 |
| /news/events | 8460 | -11 |
| /health-library/downloads | 7930 | -4 |
| /services/birth-control | 7110 | 8 |
| /about | 6950 | 0 |
| /donate | 5210 | -3 |
| /about/board | 1880 | 2 |
| /about/gallery | 1140 | -22 |
| /know-your-risk | 1290 | -30 |

**Sheet: Notes**

- Prepared by S. Harvey, February 5, 2026, from web server logs and the uptime monitor. Crawlers removed.
- Page speed comes from the public Chrome field data for July to December 2025.
- October 6, 2025: flu and COVID vaccine text message to 31,400 patients at 10:05. The same message goes out on the first Monday of October every year.
- Visits are counted per 30 minutes of inactivity. Kiosk visits are included.

## document\_library\_export\_2026-02-03.csv

[Open the file](inputs/document_library_export_2026-02-03.csv) · CSV table, 45 KB

| media\_id | file\_name | title | section | format | layout | language | pages | date\_posted | last\_modified | downloads\_2025 | uploaded\_by | linked\_from | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6618 | Annual\_Report\_2022\_web.pdf | Annual report 2022 | About | PDF | table | English | 20 | 2023-05-04 | 2023-05-04 | 28 | comms | /about/reports |   |
| 4658 | ceo\_welcome\_2017.mp4 | Welcome from our CEO | About | MP4 | video | English |   | 2017-09-25 | 2017-09-25 | 31 | comms | /about | 2:15, no captions |
| 9537 | CHNA\_2022\_final.pdf | Community health needs assessment 2022 | About | PDF | table | English | 78 | 2022-11-04 | 2022-11-04 | 67 | comms | /about/reports |   |
| 6405 | Annual\_Report\_2021\_web.pdf | Annual report 2021 | About | PDF | table | English | 24 | 2022-05-27 | 2022-05-27 | 65 | comms | /about/reports |   |
| 3588 | Annual\_Report\_2018\_web.pdf | Annual report 2018 | About | PDF | table | English | 28 | 2019-05-07 | 2019-05-07 | 89 | comms | /about/reports |   |
| 5175 | Annual\_Report\_2013\_web.pdf | Annual report 2013 | About | PDF | table | English | 24 | 2014-05-23 | 2014-05-23 | 81 | comms | /about/reports |   |
| 3988 | Annual\_Report\_2016\_web.pdf | Annual report 2016 | About | PDF | table | English | 32 | 2017-05-03 | 2017-05-03 | 73 | comms | /about/reports |   |
| 8200 | Annual\_Report\_2017\_web.pdf | Annual report 2017 | About | PDF | table | English | 32 | 2018-05-27 | 2018-05-27 | 57 | comms | /about/reports |   |
| 4453 | Annual\_Report\_2020\_web.pdf | Annual report 2020 | About | PDF | table | English | 32 | 2021-05-26 | 2021-05-26 | 18 | comms | /about/reports |   |
| 6036 | Annual\_Report\_2024\_web.pdf | Annual report 2024 | About | PDF | table | English | 20 | 2025-05-23 | 2025-05-23 | 49 | comms | /about/reports |   |
| 9486 | Annual\_Report\_2015\_web.pdf | Annual report 2015 | About | PDF | table | English | 32 | 2016-05-24 | 2016-05-24 | 11 | comms | /about/reports |   |
| 6055 | CHNA\_2013\_final.pdf | Community health needs assessment 2013 | About | PDF | table | English | 64 | 2013-11-21 | 2013-11-21 | 31 | comms | /about/reports |   |
| 4420 | CHNA\_2016\_final\_v2.pdf | Community health needs assessment 2016 | About | PDF | table | English | 112 | 2016-11-12 | 2016-11-12 | 60 | comms | /about/reports |   |
| 5194 | CHNA\_2019\_final.pdf | Community health needs assessment 2019 | About | PDF | table | English | 96 | 2019-11-12 | 2019-11-12 | 31 | comms | /about/reports |   |
| 5106 | Annual\_Report\_2023\_web.pdf | Annual report 2023 | About | PDF | table | English | 24 | 2024-05-11 | 2024-05-11 | 10 | comms | /about/reports |   |
| 4154 | Annual\_Report\_2014\_web.pdf | Annual report 2014 | About | PDF | table | English | 24 | 2015-05-03 | 2015-05-03 | 45 | comms | /about/reports |   |
| 7432 | Annual\_Report\_2019\_web.pdf | Annual report 2019 | About | PDF | table | English | 32 | 2020-05-06 | 2020-05-06 | 61 | comms | /about/reports |   |
| 9663 | Annual\_Report\_2012\_web.pdf | Annual report 2012 | About | PDF | table | English | 28 | 2013-05-08 | 2013-05-08 | 48 | comms | /about/reports |   |
| 4460 | Board\_minutes\_2025-11.pdf | Board of directors minutes, November 2025 | Board &amp; Governance | PDF | text | English | 4 | 2025-11-27 | 2025-11-27 | 13 | exec\_asst | /about/board |   |
| 9830 | Board\_minutes\_2024-09.pdf | Board of directors minutes, September 2024 | Board &amp; Governance | PDF | text | English | 4 | 2024-09-27 | 2024-09-27 | 14 | exec\_asst | /about/board |   |
| 8396 | Board\_minutes\_2023-10.pdf | Board of directors minutes, October 2023 | Board &amp; Governance | PDF | text | English | 4 | 2023-10-27 | 2023-10-27 | 4 | exec\_asst | /about/board |   |
| 3819 | Board\_minutes\_2021-01.pdf | Board of directors minutes, January 2021 | Board &amp; Governance | PDF | text | English | 4 | 2021-01-27 | 2021-01-27 | 0 | exec\_asst | /about/board |   |
| 7606 | Board\_minutes\_2022-11.pdf | Board of directors minutes, November 2022 | Board &amp; Governance | PDF | text | English | 6 | 2022-11-27 | 2022-11-27 | 5 | exec\_asst | /about/board |   |
| 5180 | Board\_minutes\_2024-10.pdf | Board of directors minutes, October 2024 | Board &amp; Governance | PDF | text | English | 5 | 2024-10-27 | 2024-10-27 | 12 | exec\_asst | /about/board |   |
| 8471 | Board\_minutes\_2023-08.pdf | Board of directors minutes, August 2023 | Board &amp; Governance | PDF | text | English | 6 | 2023-08-27 | 2023-08-27 | 14 | exec\_asst | /about/board |   |
| 7990 | Board\_minutes\_2025-03.pdf | Board of directors minutes, March 2025 | Board &amp; Governance | PDF | text | English | 4 | 2025-03-27 | 2025-03-27 | 7 | exec\_asst | /about/board |   |
| 7055 | Board\_minutes\_2021-06.pdf | Board of directors minutes, June 2021 | Board &amp; Governance | PDF | text | English | 3 | 2021-06-27 | 2021-06-27 | 8 | exec\_asst | /about/board |   |
| 4998 | Board\_minutes\_2024-03.pdf | Board of directors minutes, March 2024 | Board &amp; Governance | PDF | text | English | 6 | 2024-03-27 | 2024-03-27 | 5 | exec\_asst | /about/board |   |
| 7377 | Board\_minutes\_2023-02.pdf | Board of directors minutes, February 2023 | Board &amp; Governance | PDF | text | English | 5 | 2023-02-27 | 2023-02-27 | 14 | exec\_asst | /about/board |   |
| 5718 | Board\_minutes\_2024-01.pdf | Board of directors minutes, January 2024 | Board &amp; Governance | PDF | text | English | 3 | 2024-01-27 | 2024-01-27 | 0 | exec\_asst | /about/board |   |
| 6141 | Board\_minutes\_2022-02.pdf | Board of directors minutes, February 2022 | Board &amp; Governance | PDF | text | English | 4 | 2022-02-27 | 2022-02-27 | 10 | exec\_asst | /about/board |   |
| 6722 | Board\_minutes\_2024-05.pdf | Board of directors minutes, May 2024 | Board &amp; Governance | PDF | text | English | 3 | 2024-05-27 | 2024-05-27 | 10 | exec\_asst | /about/board |   |
| 8037 | Board\_minutes\_2022-05.pdf | Board of directors minutes, May 2022 | Board &amp; Governance | PDF | text | English | 4 | 2022-05-27 | 2022-05-27 | 2 | exec\_asst | /about/board |   |
| 4316 | Board\_minutes\_2025-02.pdf | Board of directors minutes, February 2025 | Board &amp; Governance | PDF | text | English | 4 | 2025-02-27 | 2025-02-27 | 8 | exec\_asst | /about/board |   |
| 2750 | Bylaws\_amended\_2019.pdf | Bylaws amended 2019 | Board &amp; Governance | PDF | text | English | 12 | 2019-04-03 | 2019-04-03 | 15 | exec\_asst | /about/board |   |
| 5274 | Conflict\_of\_interest\_policy.pdf | Conflict of interest policy | Board &amp; Governance | PDF | text | English | 2 | 2017-04-26 | 2017-04-26 | 11 | exec\_asst | /about/board |   |
| 2276 | Board\_minutes\_2025-09.pdf | Board of directors minutes, September 2025 | Board &amp; Governance | PDF | text | English | 3 | 2025-09-27 | 2025-09-27 | 10 | exec\_asst | /about/board |   |
| 7985 | Board\_minutes\_2023-05.pdf | Board of directors minutes, May 2023 | Board &amp; Governance | PDF | text | English | 5 | 2023-05-27 | 2023-05-27 | 13 | exec\_asst | /about/board |   |
| 5917 | Board\_minutes\_2021-08.pdf | Board of directors minutes, August 2021 | Board &amp; Governance | PDF | text | English | 4 | 2021-08-27 | 2021-08-27 | 7 | exec\_asst | /about/board |   |
| 9794 | Board\_minutes\_2025-01.pdf | Board of directors minutes, January 2025 | Board &amp; Governance | PDF | text | English | 6 | 2025-01-27 | 2025-01-27 | 10 | exec\_asst | /about/board |   |
| 7766 | Board\_minutes\_2021-05.pdf | Board of directors minutes, May 2021 | Board &amp; Governance | PDF | text | English | 6 | 2021-05-27 | 2021-05-27 | 2 | exec\_asst | /about/board |   |
| 2631 | Board\_minutes\_2021-11.pdf | Board of directors minutes, November 2021 | Board &amp; Governance | PDF | text | English | 4 | 2021-11-27 | 2021-11-27 | 7 | exec\_asst | /about/board |   |
| 8620 | Board\_minutes\_2023-06.pdf | Board of directors minutes, June 2023 | Board &amp; Governance | PDF | text | English | 6 | 2023-06-27 | 2023-06-27 | 1 | exec\_asst | /about/board |   |
| 9277 | Board\_minutes\_2024-04.pdf | Board of directors minutes, April 2024 | Board &amp; Governance | PDF | text | English | 4 | 2024-04-27 | 2024-04-27 | 4 | exec\_asst | /about/board |   |
| 4200 | Board\_roster\_2024.docx | Board roster 2024 | Board &amp; Governance | DOCX | text | English | 2 | 2024-04-22 | 2024-04-22 | 6 | exec\_asst | /about/board |   |
| 2814 | Board\_minutes\_2021-10.pdf | Board of directors minutes, October 2021 | Board &amp; Governance | PDF | text | English | 3 | 2021-10-27 | 2021-10-27 | 1 | exec\_asst | /about/board |   |
| 2249 | Board\_minutes\_2021-02.pdf | Board of directors minutes, February 2021 | Board &amp; Governance | PDF | text | English | 3 | 2021-02-27 | 2021-02-27 | 6 | exec\_asst | /about/board |   |
| 7492 | Board\_minutes\_2022-10.pdf | Board of directors minutes, October 2022 | Board &amp; Governance | PDF | text | English | 3 | 2022-10-27 | 2022-10-27 | 1 | exec\_asst | /about/board |   |
| 2114 | Board\_minutes\_2023-03.pdf | Board of directors minutes, March 2023 | Board &amp; Governance | PDF | text | English | 5 | 2023-03-27 | 2023-03-27 | 0 | exec\_asst | /about/board |   |
| 2531 | Board\_minutes\_2024-06.pdf | Board of directors minutes, June 2024 | Board &amp; Governance | PDF | text | English | 5 | 2024-06-27 | 2024-06-27 | 0 | exec\_asst | /about/board |   |
| 7586 | Board\_minutes\_2021-04.pdf | Board of directors minutes, April 2021 | Board &amp; Governance | PDF | text | English | 3 | 2021-04-27 | 2021-04-27 | 11 | exec\_asst | /about/board |   |
| 6567 | Board\_minutes\_2023-01.pdf | Board of directors minutes, January 2023 | Board &amp; Governance | PDF | text | English | 3 | 2023-01-27 | 2023-01-27 | 8 | exec\_asst | /about/board |   |
| 2521 | Board\_minutes\_2023-11.pdf | Board of directors minutes, November 2023 | Board &amp; Governance | PDF | text | English | 6 | 2023-11-27 | 2023-11-27 | 0 | exec\_asst | /about/board |   |
| 3974 | Board\_minutes\_2022-04.pdf | Board of directors minutes, April 2022 | Board &amp; Governance | PDF | text | English | 6 | 2022-04-27 | 2022-04-27 | 12 | exec\_asst | /about/board |   |
| 3128 | Board\_minutes\_2021-03.pdf | Board of directors minutes, March 2021 | Board &amp; Governance | PDF | text | English | 6 | 2021-03-27 | 2021-03-27 | 0 | exec\_asst | /about/board |   |
| 8726 | Board\_minutes\_2023-04.pdf | Board of directors minutes, April 2023 | Board &amp; Governance | PDF | text | English | 4 | 2023-04-27 | 2023-04-27 | 5 | exec\_asst | /about/board |   |
| 2269 | Board\_minutes\_2024-11.pdf | Board of directors minutes, November 2024 | Board &amp; Governance | PDF | text | English | 4 | 2024-11-27 | 2024-11-27 | 3 | exec\_asst | /about/board |   |
| 4133 | Board\_minutes\_2022-01.pdf | Board of directors minutes, January 2022 | Board &amp; Governance | PDF | text | English | 4 | 2022-01-27 | 2022-01-27 | 9 | exec\_asst | /about/board |   |
| 6296 | Board\_minutes\_2025-08.pdf | Board of directors minutes, August 2025 | Board &amp; Governance | PDF | text | English | 4 | 2025-08-27 | 2025-08-27 | 7 | exec\_asst | /about/board |   |

… (230 more rows in the original file)

## page\_load\_capture\_2026-01-22.csv

[Open the file](inputs/page_load_capture_2026-01-22.csv) · CSV table, 100 KB

| time | page | method | request\_url | type | status | transfer\_kb | initiator |
|---|---|---|---|---|---|---|---|
| 2026-01-22T13:04:18.284 | / | GET | https://www.islaiscreekhealth.org/ | document | 200 | 34 | page |
| 2026-01-22T13:04:18.568 | / | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/style.css?ver=4.8 | stylesheet | 200 | 96 | page |
| 2026-01-22T13:04:18.960 | / | GET | https://www.islaiscreekhealth.org/wp-includes/js/jquery/jquery.min.js?ver=3.5.1 | script | 200 | 31 | page |
| 2026-01-22T13:04:19.330 | / | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/js/site.js?ver=4.8 | script | 200 | 58 | page |
| 2026-01-22T13:04:19.570 | / | GET | https://fonts.googleapis.com/css?family=Open+Sans:400,700 | stylesheet | 200 | 2 | page |
| 2026-01-22T13:04:19.789 | / | GET | https://fonts.gstatic.com/s/opensans/v40/mem8YaGs126MiZpBA-U1UpcaXcl0Aw.woff2 | font | 200 | 18 | stylesheet |
| 2026-01-22T13:04:19.814 | / | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2023/09/clinic-front-6.jpg | image | 200 | 551 | page |
| 2026-01-22T13:04:20.043 | / | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2019/06/exam-room-4.jpg | image | 200 | 189 | page |
| 2026-01-22T13:04:20.159 | / | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2023/09/exam-room-7.jpg | image | 200 | 245 | page |
| 2026-01-22T13:04:20.394 | / | GET | https://www.googletagmanager.com/gtm.js?id=GTM-5TRW9KD | script | 200 | 92 | inline script |
| 2026-01-22T13:04:20.663 | / | GET | https://static.parley-chat.com/embed/v3/bubble.js | script | 200 | 118 | page |
| 2026-01-22T13:04:20.888 | / | GET | https://www.googletagmanager.com/gtag/js?id=G-7QK2ML84XD&amp;l=dataLayer | script | 200 | 103 | gtm.js |
| 2026-01-22T13:04:21.133 | / | POST | https://www.google-analytics.com/g/collect?v=2&amp;tid=G-7QK2ML84XD&amp;cid=1184402716.1769115849&amp;sid=1769115849&amp;ul=en-us&amp;sr=390x844&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2F&amp;en=page\_view | fetch | 204 | 0 | gtag.js |
| 2026-01-22T13:04:21.545 | / | GET | https://connect.facebook.net/en\_US/fbevents.js | script | 200 | 64 | gtm.js |
| 2026-01-22T13:04:21.884 | / | GET | https://connect.facebook.net/signals/config/604418270935512?v=2.9.181&amp;r=stable | script | 200 | 41 | fbevents.js |
| 2026-01-22T13:04:22.204 | / | GET | https://www.facebook.com/tr/?id=604418270935512&amp;ev=PageView&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2F&amp;rl=&amp;if=false&amp;ts=1769115861884&amp;sw=390&amp;sh=844&amp;v=2.9.181&amp;r=stable&amp;fbp=fb.1.1769115850412.678209551 | image | 200 | 0 | fbevents.js |
| 2026-01-22T13:04:28.606 | /locations/bayview | GET | https://www.islaiscreekhealth.org/locations/bayview | document | 200 | 37 | page |
| 2026-01-22T13:04:28.673 | /locations/bayview | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/style.css?ver=4.8 | stylesheet | 200 | 96 | page |
| 2026-01-22T13:04:28.780 | /locations/bayview | GET | https://www.islaiscreekhealth.org/wp-includes/js/jquery/jquery.min.js?ver=3.5.1 | script | 200 | 31 | page |
| 2026-01-22T13:04:28.985 | /locations/bayview | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/js/site.js?ver=4.8 | script | 200 | 58 | page |
| 2026-01-22T13:04:29.167 | /locations/bayview | GET | https://fonts.googleapis.com/css?family=Open+Sans:400,700 | stylesheet | 200 | 2 | page |
| 2026-01-22T13:04:29.374 | /locations/bayview | GET | https://fonts.gstatic.com/s/opensans/v40/mem8YaGs126MiZpBA-U1UpcaXcl0Aw.woff2 | font | 200 | 18 | stylesheet |
| 2026-01-22T13:04:29.729 | /locations/bayview | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2023/09/exam-room-3.jpg | image | 200 | 201 | page |
| 2026-01-22T13:04:29.964 | /locations/bayview | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2023/09/mural-6.jpg | image | 200 | 609 | page |
| 2026-01-22T13:04:30.307 | /locations/bayview | GET | https://www.googletagmanager.com/gtm.js?id=GTM-5TRW9KD | script | 200 | 92 | inline script |
| 2026-01-22T13:04:30.407 | /locations/bayview | GET | https://static.parley-chat.com/embed/v3/bubble.js | script | 200 | 118 | page |
| 2026-01-22T13:04:30.695 | /locations/bayview | GET | https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3156.2 | subdocument | 200 | 214 | page |
| 2026-01-22T13:04:30.863 | /locations/bayview | GET | https://www.googletagmanager.com/gtag/js?id=G-7QK2ML84XD&amp;l=dataLayer | script | 200 | 103 | gtm.js |
| 2026-01-22T13:04:31.144 | /locations/bayview | POST | https://www.google-analytics.com/g/collect?v=2&amp;tid=G-7QK2ML84XD&amp;cid=1184402716.1769115849&amp;sid=1769115849&amp;ul=en-us&amp;sr=390x844&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2Flocations%2Fbayview&amp;en=page\_view | fetch | 204 | 0 | gtag.js |
| 2026-01-22T13:04:31.270 | /locations/bayview | GET | https://connect.facebook.net/en\_US/fbevents.js | script | 200 | 64 | gtm.js |
| 2026-01-22T13:04:31.548 | /locations/bayview | GET | https://connect.facebook.net/signals/config/604418270935512?v=2.9.181&amp;r=stable | script | 200 | 41 | fbevents.js |
| 2026-01-22T13:04:31.664 | /locations/bayview | GET | https://www.facebook.com/tr/?id=604418270935512&amp;ev=PageView&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2Flocations%2Fbayview&amp;rl=&amp;if=false&amp;ts=1769115871548&amp;sw=390&amp;sh=844&amp;v=2.9.181&amp;r=stable&amp;fbp=fb.1.1769115850412.678209551 | image | 200 | 0 | fbevents.js |
| 2026-01-22T13:04:38.714 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/locations/excelsior | document | 200 | 26 | page |
| 2026-01-22T13:04:39.056 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/style.css?ver=4.8 | stylesheet | 200 | 96 | page |
| 2026-01-22T13:04:39.365 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-includes/js/jquery/jquery.min.js?ver=3.5.1 | script | 200 | 31 | page |
| 2026-01-22T13:04:39.693 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/js/site.js?ver=4.8 | script | 200 | 58 | page |
| 2026-01-22T13:04:39.767 | /locations/excelsior | GET | https://fonts.googleapis.com/css?family=Open+Sans:400,700 | stylesheet | 200 | 2 | page |
| 2026-01-22T13:04:39.967 | /locations/excelsior | GET | https://fonts.gstatic.com/s/opensans/v40/mem8YaGs126MiZpBA-U1UpcaXcl0Aw.woff2 | font | 200 | 18 | stylesheet |
| 2026-01-22T13:04:39.988 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2019/06/mural-7.jpg | image | 200 | 98 | page |
| 2026-01-22T13:04:40.163 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2023/09/mural-9.jpg | image | 200 | 92 | page |
| 2026-01-22T13:04:40.283 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2025/08/clinic-front-1.jpg | image | 200 | 118 | page |
| 2026-01-22T13:04:40.634 | /locations/excelsior | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2021/03/banner-9.jpg | image | 200 | 360 | page |
| 2026-01-22T13:04:40.926 | /locations/excelsior | GET | https://www.googletagmanager.com/gtm.js?id=GTM-5TRW9KD | script | 200 | 92 | inline script |
| 2026-01-22T13:04:41.209 | /locations/excelsior | GET | https://static.parley-chat.com/embed/v3/bubble.js | script | 200 | 118 | page |
| 2026-01-22T13:04:41.302 | /locations/excelsior | GET | https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3156.2 | subdocument | 200 | 214 | page |
| 2026-01-22T13:04:41.616 | /locations/excelsior | GET | https://www.googletagmanager.com/gtag/js?id=G-7QK2ML84XD&amp;l=dataLayer | script | 200 | 103 | gtm.js |
| 2026-01-22T13:04:41.737 | /locations/excelsior | POST | https://www.google-analytics.com/g/collect?v=2&amp;tid=G-7QK2ML84XD&amp;cid=1184402716.1769115849&amp;sid=1769115849&amp;ul=en-us&amp;sr=390x844&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2Flocations%2Fexcelsior&amp;en=page\_view | fetch | 204 | 0 | gtag.js |
| 2026-01-22T13:04:41.967 | /locations/excelsior | GET | https://connect.facebook.net/en\_US/fbevents.js | script | 200 | 64 | gtm.js |
| 2026-01-22T13:04:42.295 | /locations/excelsior | GET | https://connect.facebook.net/signals/config/604418270935512?v=2.9.181&amp;r=stable | script | 200 | 41 | fbevents.js |
| 2026-01-22T13:04:42.377 | /locations/excelsior | GET | https://www.facebook.com/tr/?id=604418270935512&amp;ev=PageView&amp;dl=https%3A%2F%2Fwww.islaiscreekhealth.org%2Flocations%2Fexcelsior&amp;rl=&amp;if=false&amp;ts=1769115882295&amp;sw=390&amp;sh=844&amp;v=2.9.181&amp;r=stable&amp;fbp=fb.1.1769115850412.678209551 | image | 200 | 0 | fbevents.js |
| 2026-01-22T13:04:47.662 | /locations/portola | GET | https://www.islaiscreekhealth.org/locations/portola | document | 200 | 26 | page |
| 2026-01-22T13:04:48.070 | /locations/portola | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/style.css?ver=4.8 | stylesheet | 200 | 96 | page |
| 2026-01-22T13:04:48.350 | /locations/portola | GET | https://www.islaiscreekhealth.org/wp-includes/js/jquery/jquery.min.js?ver=3.5.1 | script | 200 | 31 | page |
| 2026-01-22T13:04:48.424 | /locations/portola | GET | https://www.islaiscreekhealth.org/wp-content/themes/islais2019/js/site.js?ver=4.8 | script | 200 | 58 | page |
| 2026-01-22T13:04:48.458 | /locations/portola | GET | https://fonts.googleapis.com/css?family=Open+Sans:400,700 | stylesheet | 200 | 2 | page |
| 2026-01-22T13:04:48.529 | /locations/portola | GET | https://fonts.gstatic.com/s/opensans/v40/mem8YaGs126MiZpBA-U1UpcaXcl0Aw.woff2 | font | 200 | 18 | stylesheet |
| 2026-01-22T13:04:48.862 | /locations/portola | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2021/03/exam-room-8.jpg | image | 200 | 566 | page |
| 2026-01-22T13:04:48.955 | /locations/portola | GET | https://www.islaiscreekhealth.org/wp-content/uploads/2025/08/clinic-front-1.jpg | image | 200 | 418 | page |
| 2026-01-22T13:04:49.341 | /locations/portola | GET | https://www.googletagmanager.com/gtm.js?id=GTM-5TRW9KD | script | 200 | 92 | inline script |

… (564 more rows in the original file)
