# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_C\_Acceptance\_Standards.pdf

[Open the file](inputs/Exhibit_C_Acceptance_Standards.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CREC-2025-117  Exhibit C, rev. Amendment 2
C-1
EXHIBIT C
DELIVERABLE AND ACCEPTANCE STANDARDS
Agreement CREC-2025-117, Customer Information System and Member Portal
Caney Ridge Electric Cooperative, Dewey, Oklahoma ("Cooperative")
Three Forks Utility Data Cooperative, Tulsa, Oklahoma ("Supplier")
Executed November 18, 2025. Amended by Amendment 2, May 12, 2026.
C.1 Definitions
Release Baseline. The one numbered release that the Supplier offers for acceptance.
STG and ACPT. The staging and acceptance environments described in Exhibit B.
Governing result. For a test case, the most recent Pass or Fail that counts toward the Release Baseline
under C.3. Blocked runs are not results.
Verified. A requirement is verified when the governing result of every test case mapped to it is Pass.
Severity. Severity follows the effect on the member or the Cooperative. It does not depend on how often the
defect occurs or on whether a workaround exists.
Severity
Effect
1
System or a core function is down, or data is lost.
2
A wrong amount is billed, charged, paid or posted; a service action such as a connect,
disconnect or hold is wrongly taken or missed; or protected data is exposed.
3
The function works and the result is right, with extra effort or inconvenience.
4
Cosmetic.
C.2 Contents of the acceptance submittal
The submittal (deliverable D-07) is addressed to the Cooperative's Project Manager and contains: (a) the
Release Baseline; (b) the result against each criterion in C.4, with the measured value; (c) the governing
evidence for each requirement, by test run number; (d) defects present in the Release Baseline; (e) an
exceptions register; and (f) Form C-1, completed. Member names, addresses and account numbers are not to
appear in it. The Release Baseline must be the release installed in ACPT when the submittal is delivered,
because the Cooperative does its own review there.
C.3 Evidence
C.3.1 Evidence is taken in STG or ACPT. Results from other environments are for the Supplier's own use.
C.3.2 Evidence taken on a release other than the Release Baseline counts toward the Release Baseline only
where nothing the test exercises differs between the two releases. The Supplier makes that showing.
C.3.3 Conversion evidence and conversion errors belong to the conversion set and are dealt with under
AC-4. They do not depend on the release and are not counted as defects under AC-2.

--- page 2 of 2 ---
CREC-2025-117  Exhibit C, rev. Amendment 2
C-2
C.4 Acceptance criteria
No.
Criterion
AC-1
Requirements. Every Class A requirement is verified. At least 95 percent of Class B
requirements are verified. Class C results are reported for information.
AC-2
Defects. No Severity 1 or Severity 2 defect is present in the Release Baseline. No more than ten
Severity 3 defects are present.
AC-3
Response time. With 250 concurrent users held for at least 60 minutes, the 95th percentile
response time of each of the six listed transactions is 3.0 seconds or less, and no more than 0.5
percent of requests for that transaction fail.
AC-4
Converted data. The Supplier shows, with 95 percent confidence, from a random sample of the
converted accounts, that no more than 1.0 percent of converted accounts carry an error in a
critical field. Control totals agree.
AC-5
Accessibility. The member portal conforms to WCAG 2.1 Level AA. Any success criterion not
met is listed.
The six transactions are: sign in and account summary; open bill PDF; submit card payment; CSR account
lookup; outage map load; usage chart.
C.5 Submittal with exceptions
C.5.1 A criterion that is not met, or not shown to be met, is entered in the exceptions register. Each entry
states the shortfall, its effect on members or staff, any interim measure, the cure, the evidence that will close
it, and a cure date no later than 30 calendar days after the submittal date.
C.5.2 The Cooperative will take up a submittal with exceptions only if every Class A requirement is verified
and no Severity 1 or Severity 2 defect is present in the Release Baseline. Any other submittal is returned
unreviewed.
C.5.3 Any release that is issued to cure an exception becomes the Release Baseline on acceptance of the
cure, and C.3 applies to it.
C.6 Review
The Cooperative has ten business days from delivery to accept, accept with exceptions, or return the
submittal. The Supplier has two review cycles. A return uses one. A submittal whose Form C-1 states
something the evidence does not support is returned.
C.7 Milestone 6 payment
Milestone 6 is $214,500.00. The submittal is due at 5:00 p.m. Central on July 31, 2026. On acceptance
without exceptions the full amount is payable. On acceptance with exceptions, 60 percent is payable then
and 40 percent when the last exception is closed. For each business day after the due date that no submittal
has been delivered that the Cooperative will take up, the milestone is reduced by 1 percent.
```

## Form\_C-1.docx

[Open the file](inputs/Form_C-1.docx) · Word document, 37 KB

#### FORM C-1 SUPPLIER'S STATEMENT OF ACCEPTANCE RESULTS

Agreement CREC-2025-117 Deliverable D-07 Milestone 6

Release Baseline: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Submittal date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Review cycle: ☐ 1 ☐ 2

| **Criterion**         | **Met** | **Not met** | **Not shown** | **Measured value** | **Exception no.** |
|-----------------------|---------|-------------|---------------|--------------------|-------------------|
| AC-1 Class A          | ☐       | ☐           | ☐             |                    |                   |
| AC-1 Class B          | ☐       | ☐           | ☐             |                    |                   |
| AC-2 Severity 1 and 2 | ☐       | ☐           | ☐             |                    |                   |
| AC-2 Severity 3       | ☐       | ☐           | ☐             |                    |                   |
| AC-3 Response time    | ☐       | ☐           | ☐             |                    |                   |
| AC-4 Converted data   | ☐       | ☐           | ☐             |                    |                   |
| AC-5 Accessibility    | ☐       | ☐           | ☐             |                    |                   |

Check one:

☐ The Release Baseline meets every criterion in C.4.

☐ The Release Baseline is submitted with exceptions. Every Class A requirement is verified and no Severity 1 or 2 defect is present. All exceptions are in the attached register.

The results above are for the Release Baseline named on this form. The evidence is held by the Supplier and is available on request.

Supplier Project Manager: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_

Supplier Test Lead: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_

## accessibility\_findings.xlsx

[Open the file](inputs/accessibility_findings.xlsx) · Excel workbook, 9 KB

**Sheet: Findings**

| ID | Page | Component | WCAG | Finding | Text color | Background | Size px | Weight | Contrast as measured | Status | Fixed in | Disposition |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AX-01 | Sign in | portal-shell | 1.3.1 | Field labels not tied to inputs |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-02 | Sign in | portal-shell | 2.4.7 | No visible focus on the sign-in button |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-03 | All pages | portal-shell | 2.4.1 | No skip link |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-04 | All pages | portal-shell | 3.1.1 | Page language not set |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-05 | Home | portal-shell | 1.1.1 | Account icon has no text alternative |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-06 | Home, all pages | portal-shell | 1.4.3 | Helper text and field hints, light gray | #777777 | #FFFFFF | 14 | 400 | 4.5:1 | Closed |   | Meets 4.5:1, no change |
| AX-07 | Home | portal-shell | 1.4.3 | Balance heading | #949494 | #FFFFFF | 24 | 400 | 3.0:1 | Closed |   | Large text, 3:1 applies |
| AX-08 | Home | portal-shell | 1.4.3 | Disabled Continue button label | #B0B0B0 | #F0F0F0 | 16 | 400 | 1.9:1 | Closed |   | Inactive control, exempt |
| AX-09 | Home | portal-shell | 1.4.6 | Body text below 7:1 | #2E7D8C | #FFFFFF | 16 | 400 | 4.7:1 | Open |   | Not planned |
| AX-10 | Pay | portal-pay | 3.3.2 | Expiry date format not explained |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-11 | Pay | portal-pay | 1.4.3 | "Amount due" caption above the pay box | #8C8C8C | #FFFFFF | 18 | 700 | 3.4:1 | Closed |   | Large bold text, 3:1 applies |
| AX-12 | Pay | portal-pay | 3.3.1 | Card errors shown by red border only |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-13 | Pay | portal-pay | 1.4.3 | "Total" figure | #8C8C8C | #FFFFFF | 19 | 700 | 3.4:1 | Closed |   | Large bold text, 3:1 applies |
| AX-14 | Pay | portal-pay | 1.4.10 | At 320 CSS px wide the payment form scrolls sideways, Continue is off screen |   |   |   |   |   | Open |   | Mobile item, later release |
| AX-15 | Pay | portal-pay | 2.1.1 | Saved card menu cannot be opened by keyboard |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-16 | Pay | portal-pay | 2.5.5 | Card type buttons 36 by 36 px |   |   |   |   |   | Open |   | Not planned |
| AX-17 | Pay | portal-pay | 1.4.11 | Outline of text inputs | #949494 | #FFFFFF |   |   | 3.0:1 | Closed |   | Meets 3:1 |
| AX-18 | Pay | portal-pay | 3.3.8 | Sign-in again before payment, no paste in code field |   |   |   |   |   | Open |   | Later release |
| AX-19 | Pay | portal-pay | 4.1.3 | "Payment declined" and "Payment received" banners are not announced by a screen reader |   |   |   |   |   | Open |   | Enhancement, later release |
| AX-20 | Usage | portal-usage | 1.1.1 | Usage chart has no text alternative |   |   |   |   |   | Closed | 5.3.2 | Data table added, retested 7/16 |
| AX-21 | Usage | portal-usage | 2.4.11 | Sticky header covers part of the focused day link |   |   |   |   |   | Open |   | Later release |
| AX-22 | Usage | portal-usage | 1.4.1 | Peak days shown by color only |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-23 | Bills | portal-bill | 1.3.1 | Bill list is a table with no header cells, dates and amounts read without context |   |   |   |   |   | Closed | 5.3.4 | Retested 7/27 |
| AX-24 | Bills | portal-bill | 2.4.4 | Every link reads "View" |   |   |   |   |   | Closed | 5.3.2 | Retested 7/16 |
| AX-25 | Bills | portal-bill | 1.4.3 | Bill date text | #767676 | #FFFFFF | 14 | 400 | 4.5:1 | Closed |   | Meets 4.5:1, no change |
| AX-26 | Bills | portal-bill | 2.5.8 | Page number links 20 by 20 px |   |   |   |   |   | Open |   | Later release |
| AX-27 | Outage map | portal-outage | 2.1.1 | Map markers not reachable by keyboard |   |   |   |   |   | Closed | 5.3.3 | List view added, retested 7/22 |
| AX-28 | Outage map | portal-outage | 1.1.1 | Marker icons have no names |   |   |   |   |   | Closed | 5.3.3 | Retested 7/22 |
| AX-29 | Outage map | portal-outage | 2.4.6 | Two headings both read "Map" |   |   |   |   |   | Closed | 5.3.3 | Retested 7/22 |
| AX-30 | Outage map | portal-outage | 1.4.13 | Marker pop-up cannot be dismissed with Esc |   |   |   |   |   | Closed | 5.3.3 | Retested 7/22 |

**Sheet: Method**

| Item | Note |
|---|---|
| Auditor | Heartland Access Review, Broken Arrow OK. J. Tate, report HAR-26-0188 |
| Audited | Release 5.3.1 in STG, July 6 to 8, 2026. NVDA, VoiceOver, keyboard only, 320 px and 400 percent zoom |
| Pages | Sign in, Home, Pay, Usage, Bills, Outage map |
| Colors | Hex values read from the live style sheet. Contrast column is from the browser color picker, one decimal |
| Status, Fixed in, Disposition | Kept by Emma Zhou after the audit |

## conversion\_sample.xlsx

[Open the file](inputs/conversion_sample.xlsx) · Excel workbook, 33 KB

**Sheet: Sample 300**

| No. | Account | Name | Rate old | Rate new | Meter old | Meter new | Multiplier old | Multiplier new (as converted) | Old multiplier kept on | Balance old | Balance new | Deposit old | Deposit new | Budget old | Budget new |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 001147 | Rader, Patsy | R10 | RS-1 | AM594847 | AM594847 | 1 | 1 |   | 89.15 | 89.15 | 200 | 200 | N | N |
| 2 | 001309 | Goforth, Vernon | R10 | RS-1 | AM522569 | AM522569 | 1 | 1 |   | 188.57 | 188.57 | 100 | 100 | N | N |
| 3 | 001524 | Rader, Steve | R10 | RS-1 | AM643257 | AM643257 | 1 | 1 |   | 162 | 162 | 0 | 0 | Y | Y |
| 4 | 001826 | Pettit, Jolene | R10 | RS-1 | AM470590 | AM470590 | 1 | 1 |   | 215.44 | 215.44 | 200 | 200 | N | N |
| 5 | 001907 | Sturgeon, Wanda | R10 | RS-1 | AM531009 | AM531009 | 1 | 1 |   | 182.86 | 182.86 | 150 | 150 | N | N |
| 6 | 001956 | Yandell, Floyd | R10 | RS-1 | AM486543 | AM486543 | 1 | 1 |   | 168.09 | 168.09 | 200 | 200 | N | N |
| 7 | 001992 | Sixkiller, Travis | R10 | RS-1 | AM573607 | AM573607 | 1 | 1 |   | 186.89 | 186.89 | 100 | 100 | N | N |
| 8 | 002022 | Wofford, Lupe | R10 | RS-1 | AM602465 | AM602465 | 1 | 1 |   | 152.02 | 152.02 | 100 | 100 | N | N |
| 9 | 002121 | Tiger, Norman | R10 | RS-1 | AM487205 | AM487205 | 1 | 1 |   | 143.24 | 143.24 | 0 | 0 | N | N |
| 10 | 002132 | Daugherty, Irene | R10 | RS-1 | AM621272 | AM621272 | 1 | 1 |   | 208.91 | 208.91 | 150 | 150 | N | N |
| 11 | 002135 | Sixkiller, Jimmy | R10 | RS-1 | AM424158 | AM424158 | 1 | 1 |   | 133.91 | 133.91 | 100 | 100 | Y | Y |
| 12 | 002368 | Vann, Marla | R10 | RS-1 | AM605832 | AM605832 | 1 | 1 |   | 175.93 | 175.93 | 0 | 0 | N | N |
| 13 | 002412 | Wofford, Jimmy | C20 | GS-2 | AM689833 | AM689833 | 1 | 1 |   | 180 | 180 | 0 | 0 | N | N |
| 14 | 002544 | Osborn, Floyd | R10 | RS-1 | AM502160 | AM502160 | 1 | 1 |   | 158.8 | 158.8 | 200 | 200 | N | N |
| 15 | 002556 | Kirk, Jimmy | R10 | RS-1 | AM589584 | AM589584 | 1 | 1 |   | 147.35 | 147.35 | 100 | 100 | Y | Y |
| 16 | 002627 | Yandell, Roy | R10 | RS-1 | AM497131 | AM497131 | 1 | 1 |   | 162.18 | 162.18 | 150 | 150 | N | N |
| 17 | 002652 | Eubanks, Dale | R10 | RS-1 | AM404898 | AM404898 | 1 | 1 |   | 95.66 | 95.66 | 0 | 0 | N | N |
| 18 | 003087 | Pettit, Edith | R10 | RS-1 | AM432281 | AM432281 | 1 | 1 |   | 135.14 | 135.14 | 100 | 100 | N | N |
| 19 | 003207 | Barnhart, Dustin | R10 | RS-1 | AM438042 | AM438042 | 1 | 1 |   | 54.43 | 54.43 | 150 | 150 | Y | Y |
| 20 | 003270 | Littlejohn, Rhonda | R10 | RS-1 | AM492500 | AM492500 | 1 | 1 |   | 198.02 | 198.02 | 100 | 100 | Y | Y |
| 21 | 003319 | Copan Grain &amp; Feed | C20 | GS-2 | CT20241 | CT20241 | 40 | 40 | meter | 2481.24 | 2481.24 | 1000 | 1000 | N | N |
| 22 | 003807 | Daugherty, Otis | C20 | GS-2 | AM642935 | AM642935 | 1 | 1 |   | 68.55 | 68.55 | 0 | 0 | N | N |
| 23 | 003854 | Upton, Tina | R10 | RS-1 | AM449160 | AM449160 | 1 | 1 |   | 250 | 250 | 0 | 0 | N | N |
| 24 | 003924 | Barnhart, Marcus | R10 | RS-1 | AM579586 | AM579586 | 1 | 1 |   | 235.48 | 235.48 | 150 | 150 | N | N |
| 25 | 004013 | Daugherty, Carla | R10 | RS-1 | AM615187 | AM615187 | 1 | 1 |   | 314.94 | 314.94 | 100 | 100 | N | N |
| 26 | 004125 | Fields, Roy | R10 | RS-1 | AM457719 | AM457719 | 1 | 1 |   | 111.61 | 111.61 | 200 | 200 | N | N |
| 27 | 004351 | Ragsdale, Roy | R10 | RS-1 | AM620227 | AM620227 | 1 | 1 |   | 142.89 | 142.89 | 0 | 0 | N | N |
| 28 | 004420 | Daugherty, Vernon | C20 | GS-2 | AM689816 | AM689816 | 1 | 1 |   | 126.28 | 126.28 | 0 | 0 | N | N |
| 29 | 004471 | Tiger, Harold | R10 | RS-1 | AM679828 | AM679828 | 1 | 1 |   | 214.42 | 214.42 | 150 | 150 | N | N |
| 30 | 004495 | Sixkiller, Edith | R10 | RS-1 | AM400849 | AM400849 | 1 | 1 |   | 175.72 | 175.72 | 0 | 0 | N | N |
| 31 | 004965 | Tiger, Leon | R10 | RS-1 | AM677433 | AM677433 | 1 | 1 |   | 214.07 | 214.07 | 0 | 0 | N | N |
| 32 | 005253 | Rader, Kelsi | R10 | RS-1 | AM502273 | AM502273 | 1 | 1 |   | 203.02 | 203.02 | 0 | 0 | N | N |
| 33 | 005444 | Yandell, Jolene | R10 | RS-1 | AM443463 | AM443463 | 1 | 1 |   | 176.95 | 176.95 | 100 | 100 | N | N |
| 34 | 005743 | Eubanks, Irene | R10 | RS-1 | AM478316 | AM478316 | 1 | 1 |   | 51.71 | 51.71 | 100 | 100 | N | N |
| 35 | 005896 | Keener, Tina | R10 | RS-1 | AM579186 | AM579186 | 1 | 1 |   | 128.83 | 128.83 | 200 | 200 | N | N |
| 36 | 006314 | Ballard, Marcus | R10 | RS-1 | AM554323 | AM554323 | 1 | 1 |   | 132.14 | 132.14 | 0 | 0 | N | N |
| 37 | 006470 | Kirk, Leon | R10 | RS-1 | AM616439 | AM616439 | 1 | 1 |   | 71.86 | 71.86 | 0 | 0 | N | N |
| 38 | 006600 | Beason, Jimmy | R10 | RS-1 | AM407223 | AM407223 | 1 | 1 |   | 142.49 | 142.49 | 100 | 100 | N | N |
| 39 | 006604 | Dunning, Glenda | R10 | RS-1 | AM593868 | AM593868 | 1 | 1 |   | 204.4 | 204.4 | 150 | 150 | N | N |
| 40 | 006906 | Sturgeon, Dena | R10 | RS-1 | AM620176 | AM620176 | 1 | 1 |   | 121.05 | 121.05 | 100 | 100 | N | N |
| 41 | 007231 | Tiger, Irene | R10 | RS-1 | AM534986 | AM534986 | 1 | 1 |   | 121.54 | 121.54 | 100 | 100 | N | N |
| 42 | 007817 | Ballard, Tina | R10 | RS-1 | AM618263 | AM618263 | 1 | 1 |   | 22.75 | 22.75 | 100 | 100 | N | N |
| 43 | 007824 | Sixkiller, Travis | R10 | RS-1 | AM631938 | AM631938 | 1 | 1 |   | 76.15 | 76.15 | 0 | 0 | Y | Y |
| 44 | 008293 | Nofire, Vernon | R10 | RS-1 | AM582153 | AM582153 | 1 | 1 |   | 86.2 | 86.2 | 0 | 0 | N | N |
| 45 | 008442 | Wann Community Center | C20 | GS-2 | CT25809 | CT25809 | 40 | 40 | meter | 2382.26 | 2382.26 | 1000 | 1000 | N | N |
| 46 | 008672 | Tiger, Marcus | R10 | RS-1 | AM663039 | AM663039 | 1 | 1 |   | 51.85 | 51.85 | 0 | 0 | N | N |
| 47 | 008867 | Keener, Jolene | C20 | GS-2 | AM669606 | AM669606 | 1 | 1 |   | 131.94 | 131.94 | 0 | 0 | N | N |
| 48 | 008869 | Choteau, Quentin | R10 | RS-1 | AM421404 | AM421404 | 1 | 1 |   | 176.65 | 176.65 | 0 | 0 | N | N |
| 49 | 008947 | Keener, Leon | R10 | RS-1 | AM592711 | AM592711 | 1 | 1 |   | 124.86 | 124.86 | 200 | 200 | N | N |
| 50 | 009031 | Osborn, Marla | R10 | RS-1 | AM464067 | AM464067 | 1 | 1 |   | 106.35 | 106.35 | 0 | 0 | N | N |
| 51 | 009286 | Yandell, Lupe | R10 | RS-1 | AM696941 | AM696941 | 1 | 1 |   | 169.56 | 169.56 | 150 | 150 | N | N |
| 52 | 009382 | Hogshooter Gravel | P60 | LP-3 | CT26938 | CT26938 | 40 | 40 | meter | 1861.81 | 1861.81 | 2500 | 2500 | N | N |
| 53 | 009408 | Nofire, Floyd | C20 | GS-2 | AM479908 | AM479908 | 1 | 1 |   | 83.13 | 83.13 | 100 | 100 | N | N |
| 54 | 009710 | Osborn, Roy | R10 | RS-1 | AM580222 | AM580222 | 1 | 1 |   | 153.74 | 153.74 | 0 | 0 | Y | Y |
| 55 | 009719 | Tolliver, Glenda | R10 | RS-1 | AM684841 | AM684841 | 1 | 1 |   | 214.95 | 214.95 | 150 | 150 | Y | Y |
| 56 | 009733 | Eubanks, Floyd | R10 | RS-1 | AM442421 | AM442421 | 1 | 1 |   | 82.8 | 82.8 | 0 | 0 | N | N |
| 57 | 009866 | Tiger, Jolene | R10 | RS-1 | AM601308 | AM601308 | 1 | 1 |   | 91.14 | 91.14 | 200 | 200 | N | N |
| 58 | 009889 | Osborn, Dustin | R10 | RS-1 | AM530371 | AM530371 | 1 | 1 |   | 212.8 | 212.8 | 150 | 150 | N | N |
| 59 | 009892 | Barnhart, Norman | R10 | RS-1 | AM694353 | AM694353 | 1 | 1 |   | 186.15 | 186.15 | 0 | 0 | N | N |

… (241 more rows and more columns in the original file)

**Sheet: Population**

| Group | Accounts converted |
|---|---|
| Residential, self-contained meter | 15866 |
| General service, self-contained meter | 1571 |
| Irrigation, self-contained meter | 233 |
| Instrument-rated (CT or CT/PT), multiplier on meter record | 624 |
| Instrument-rated (CT or CT/PT), multiplier on transformer record | 118 |
| Total | 18412 |

**Sheet: Summary**

| Item | Value |
|---|---|
| Conversion set | CV-12, loaded to ACPT 7/6/2026 |
| Sample | 300 accounts, simple random, drawn 7/7 from all 18,412 |
| Checked by | Frank Wallace and Opal Rice's billing clerks, 7/7 to 7/9 |
| Critical fields | Rate, meter number, multiplier, account balance, deposit, budget plan |
| Rate code map | R10 = RS-1, C20 = GS-2, I40 = IR-1, P60 = LP-3 |
| Needed correction | 2, both fixed 7/9 |
| Correct at close of check | 300 of 300 |
| Control totals | Accounts 18,412 = 18,412. Receivables \$2,914,406.18 = \$2,914,406.18. Deposits \$611,250.00 = \$611,250.00 |
| Since 7/9 | No new conversion run |

## defect\_log.xlsx

[Open the file](inputs/defect_log.xlsx) · Excel workbook, 8 KB

**Sheet: Defects**

| ID | Logged | Found in | Component | Summary | Severity | Status | Fixed in | Test case | Notes |
|---|---|---|---|---|---|---|---|---|---|
| DR-071 | 6/29/2026 | 5.3.0 | svc-readings | Multiplier change mid-cycle uses the new multiplier for the whole cycle | 2 | Closed | 5.3.1 | TC-019 |   |
| DR-072 | 6/29/2026 | 5.3.0 | svc-rate-engine | PCA change mid-cycle not prorated | 2 | Closed | 5.3.1 | TC-032 |   |
| DR-073 | 6/29/2026 | 5.3.0 | csr-desktop | Tab order jumps on the new account screen | 4 | Closed | 5.3.1 |   |   |
| DR-074 | 6/29/2026 | 5.3.0 | svc-billing | Bill total off when a canceled bill sits in the same cycle | 2 | Closed | 5.3.2 | TC-041 | Part fix in 5.3.1 did not hold. Done in 5.3.2 |
| DR-076 | 6/30/2026 | 5.3.0 | svc-payments | Returned check fee added twice | 2 | Closed | 5.3.1 | TC-069 |   |
| DR-078 | 6/30/2026 | 5.3.0 | svc-gl-export | Two RUS accounts swapped for irrigation | 2 | Closed | 5.3.1 | TC-121 |   |
| DR-079 | 6/30/2026 | 5.3.0 | csr-desktop | Search by phone fails with dashes | 3 | Closed | 5.3.1 | TC-006 |   |
| DR-080 | 6/30/2026 | 5.3.0 | portal-shell | Registration rejects a last payment with cents | 3 | Closed | 5.3.1 | TC-135 |   |
| DR-083 | 6/30/2026 | 5.3.0 | svc-rate-engine | GS-2 demand reads the prior month | 2 | Closed | 5.3.1 | TC-030 |   |
| DR-085 | 6/30/2026 | 5.3.0 | svc-collections | Notice date counts the holiday as a business day | 2 | Closed | 5.3.2 | TC-084 |   |
| DR-088 | 7/1/2026 | 5.3.0 | csr-desktop | "Recieved" on payment screen | 4 | Closed | 5.3.1 |   |   |
| DR-091 | 7/1/2026 | 5.3.0 | svc-reports | Form 7 page footer shows last year | 4 | Open |   |   | Text only |
| DR-097 | 7/1/2026 | 5.3.0 | svc-reports | Aged receivables export over 10,000 rows loses its column headings | 3 | Open |   | TC-124 | Figures are right. Workaround: export by office |
| DR-101 | 7/7/2026 | 5.3.1 | svc-billing | Release of held bills leaves them marked Held | 3 | Closed | 5.3.2 | TC-046 |   |
| DR-102 | 7/7/2026 | 5.3.1 | svc-identity | Cashier role can see full bank numbers | 2 | Closed | 5.3.2 | TC-129 |   |
| DR-104 | 7/7/2026 | 5.3.1 | csr-desktop | Name search on very common names takes 8 to 10 seconds | 3 | Open |   |   | Workaround: add street. Not one of the load test transactions |
| DR-105 | 7/8/2026 | 5.3.1 | portal-pay | Confirmation number missing on card payments | 2 | Closed | 5.3.2 | TC-137 |   |
| DR-107 | 7/8/2026 | 5.3.1 | svc-bill-print | Left margin 2 mm narrow on duplex | 4 | Closed | 5.3.2 |   |   |
| DR-109 | 7/9/2026 | 5.3.1 | svc-notify | Long outage texts arrive as two messages, sometimes out of order | 3 | Deferred |   |   | Agreed with Opal 7/10, later release |
| DR-112 | 7/13/2026 | 5.3.2 | csr-desktop | Pinned note color hard to see | 4 | Open |   |   |   |
| DR-114 | 7/14/2026 | 5.3.2 | svc-reports | Schedule list shows time in UTC | 4 | Open |   |   |   |
| DR-116 | 7/15/2026 | 5.3.2 | svc-payments | Kiosk payment missing from account | 2 | Closed - not a defect |   | TC-072 | Kiosk simulator was off |
| DR-118 | 7/17/2026 | 5.3.2 | svc-holds | Medical hold does not follow the member on a transfer of service. The new account goes on the cut list | 3 | Closed | 5.3.3 | TC-005 | Rare, about 3 a month. Workaround: CSR keys the hold again after a transfer. AA |
| DR-119 | 7/17/2026 | 5.3.2 | portal-outage | Outage map stops refreshing after sign-out in another tab | 3 | Closed | 5.3.3 |   |   |
| DR-120 | 7/17/2026 | 5.3.2 | gis-tiles | Blank tiles west of Copan at street zoom | 4 | Closed | 5.3.3 |   |   |
| DR-122 | 7/17/2026 | 5.3.2 | cfg-print | Bill message over three lines prints across the logo | 3 | Closed | 5.3.4 |   | Amount and due date still readable |
| DR-125 | 7/17/2026 | 5.3.2 | portal-bill | Bill list goes to oldest first after paging | 3 | Closed | 5.3.3 |   |   |
| DR-127 | 7/17/2026 | 5.3.2 | svc-bill-print | Mail file count line includes paperless members, so it does not match the stack | 3 | Closed | 5.3.4 |   | Mailed set is right, only the count line is off |
| DR-128 | 7/22/2026 | 5.3.3 | portal-outage | Outage map legend disappears on phones in landscape | 3 | Open |   |   | Workaround: turn phone |
| DR-130 | 7/28/2026 | 5.3.4 | host | Cashier receipt printers do not print in ACPT | 2 | Closed - not a defect |   |   | Host print driver. AA |
| DR-131 | 7/27/2026 | 5.3.4 | svc-collections | Late charge one cent high on some odd-cent balances | 3 | Closed - cannot reproduce |   | TC-082 | 4 of 40 on 7/27. Ran again 7/28 and all 40 were right. Pennies anyway. MJ |
| DR-132 | 7/27/2026 | 5.3.4 | cfg-print | New logo slightly stretched on window envelopes stock | 3 | Open |   |   |   |
| DR-133 | 7/30/2026 | 5.3.4 | portal-usage | 13-month usage export has a blank row for 2 am on March 8 (clock change) | 3 | Open |   | TC-140 | Opens fine in Excel, total is right |

## environment\_log.csv

[Open the file](inputs/environment_log.csv) · CSV table, 1 KB

| time\_central | environment | action | release | by | note |
|---|---|---|---|---|---|
| 2026-06-25 21:40 | DEV | deploy | 5.3.0 | A. Adams |   |
| 2026-06-26 09:05 | STG | deploy | 5.3.0 | A. Adams |   |
| 2026-06-26 16:30 | ACPT | deploy | 5.3.0 | A. Adams | start of acceptance cycle |
| 2026-07-01 21:10 | DEV | deploy | 5.3.1 | A. Adams |   |
| 2026-07-02 08:45 | STG | deploy | 5.3.1 | A. Adams |   |
| 2026-07-02 17:20 | ACPT | deploy | 5.3.1 | A. Adams | members of Opal's team off after 5 |
| 2026-07-06 07:10 | ACPT | data load | 5.3.1 | F. Wallace | conversion set CV-12, 18,412 accounts. App not touched |
| 2026-07-09 22:20 | DEV | deploy | 5.3.2 | A. Adams |   |
| 2026-07-10 09:30 | STG | deploy | 5.3.2 | A. Adams |   |
| 2026-07-10 17:30 | ACPT | deploy | 5.3.2 | A. Adams |   |
| 2026-07-15 17:50 | STG | config | 5.3.2 | E. Zhou | load agents on, email/SMS stubs |
| 2026-07-16 07:30 | STG | config | 5.3.2 | E. Zhou | load agents off, stubs removed |
| 2026-07-19 19:55 | DEV | deploy | 5.3.3 | A. Adams |   |
| 2026-07-20 10:30 | STG | deploy | 5.3.3 | A. Adams |   |
| 2026-07-20 18:10 | ACPT | deploy | 5.3.3 | A. Adams | was set for noon, waited on Caney Ridge month-to-date extract |
| 2026-07-22 06:15 | ACPT | restart | 5.3.3 | A. Adams | OS patches |
| 2026-07-23 21:35 | DEV | deploy | 5.3.4 | A. Adams |   |
| 2026-07-24 09:15 | STG | deploy | 5.3.4 | A. Adams |   |
| 2026-07-27 07:40 | ACPT | deploy | 5.3.4 | A. Adams |   |
| 2026-07-28 06:50 | ACPT | restore | 5.3.3 | A. Adams | cashier printers dead after 5.3.4, put Friday's image back. 40 min |
| 2026-07-29 17:20 | ACPT | deploy | 5.3.4 | A. Adams | print driver fixed on host |
| 2026-07-30 06:30 | STG | restart | 5.3.4 | A. Adams | cert renewal |

## load\_test\_2026-07-15.csv

[Open the file](inputs/load_test_2026-07-15.csv) · CSV table, 1.9 MB

| timeStamp | elapsed | label | responseCode | success | allThreads |
|---|---|---|---|---|---|
| 1784160000407 | 586 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160003378 | 695 | 06 Usage chart | 200 | true | 25 |
| 1784160003776 | 527 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160007206 | 581 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160007474 | 632 | 05 Outage map load | 200 | true | 25 |
| 1784160007717 | 716 | 02 Open bill PDF | 200 | true | 25 |
| 1784160009625 | 539 | 04 CSR account lookup | 200 | true | 25 |
| 1784160010422 | 739 | 06 Usage chart | 200 | true | 25 |
| 1784160010506 | 1170 | 03 Submit card payment | 200 | true | 25 |
| 1784160017346 | 359 | 04 CSR account lookup | 200 | true | 25 |
| 1784160017849 | 530 | 06 Usage chart | 200 | true | 25 |
| 1784160024036 | 806 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160024247 | 812 | 02 Open bill PDF | 200 | true | 25 |
| 1784160025613 | 348 | 04 CSR account lookup | 200 | true | 25 |
| 1784160026614 | 843 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160026920 | 307 | 04 CSR account lookup | 200 | true | 25 |
| 1784160033622 | 641 | 05 Outage map load | 200 | true | 25 |
| 1784160037954 | 543 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160038692 | 839 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160040512 | 504 | 04 CSR account lookup | 200 | true | 25 |
| 1784160045138 | 1177 | 06 Usage chart | 200 | true | 25 |
| 1784160046195 | 1311 | 06 Usage chart | 200 | true | 25 |
| 1784160047032 | 494 | 04 CSR account lookup | 200 | true | 25 |
| 1784160053511 | 1236 | 03 Submit card payment | 200 | true | 25 |
| 1784160055383 | 811 | 02 Open bill PDF | 200 | true | 25 |
| 1784160062237 | 513 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160063518 | 485 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160064425 | 858 | 03 Submit card payment | 200 | true | 25 |
| 1784160065147 | 590 | 03 Submit card payment | 200 | true | 25 |
| 1784160065399 | 778 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160068184 | 428 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160068924 | 362 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160072214 | 520 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160073852 | 1367 | 02 Open bill PDF | 200 | true | 25 |
| 1784160074232 | 528 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160074484 | 471 | 02 Open bill PDF | 200 | true | 25 |
| 1784160075914 | 653 | 02 Open bill PDF | 200 | true | 25 |
| 1784160079543 | 632 | 04 CSR account lookup | 200 | true | 25 |
| 1784160080669 | 928 | 02 Open bill PDF | 200 | true | 25 |
| 1784160083011 | 353 | 04 CSR account lookup | 200 | true | 25 |
| 1784160085867 | 765 | 05 Outage map load | 200 | true | 25 |
| 1784160086209 | 602 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160086402 | 209 | 05 Outage map load | 200 | true | 25 |
| 1784160087175 | 2004 | 03 Submit card payment | 200 | true | 25 |
| 1784160087741 | 703 | 06 Usage chart | 200 | true | 25 |
| 1784160089136 | 562 | 06 Usage chart | 200 | true | 25 |
| 1784160089429 | 1206 | 03 Submit card payment | 200 | true | 25 |
| 1784160090571 | 495 | 02 Open bill PDF | 200 | true | 25 |
| 1784160098095 | 1387 | 06 Usage chart | 200 | true | 25 |
| 1784160100286 | 672 | 02 Open bill PDF | 200 | true | 25 |
| 1784160103950 | 1209 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160105218 | 1128 | 05 Outage map load | 200 | true | 25 |
| 1784160106991 | 679 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160107722 | 667 | 02 Open bill PDF | 200 | true | 25 |
| 1784160109901 | 689 | 04 CSR account lookup | 200 | true | 25 |
| 1784160110825 | 554 | 06 Usage chart | 200 | true | 25 |
| 1784160113791 | 869 | 02 Open bill PDF | 200 | true | 25 |
| 1784160116576 | 716 | 01 Sign in and account summary | 200 | true | 25 |
| 1784160117721 | 818 | 02 Open bill PDF | 200 | true | 25 |

… (36,517 more rows in the original file)

## release\_manifest.xlsx

[Open the file](inputs/release_manifest.xlsx) · Excel workbook, 17 KB

**Sheet: 5.3.0**

| Component | Version | Content SHA-256 (first 12) | Built |
|---|---|---|---|
| cfg-holidays | 2026.1 | b01eda22e7bd | 2026-06-14 18:39 |
| cfg-print | 12 | 13c5643e1a7d | 2026-06-18 20:12 |
| cfg-tariff | 2026.05 | dc709d9a70f7 | 2026-05-30 18:53 |
| csr-desktop | 5.3.0 | 715775a0ba6b | 2026-04-30 19:54 |
| db-core | 7.10.0 | 6a43fb37a10b | 2026-06-16 20:39 |
| gis-tiles | 9.2 | 5f4999e0a318 | 2026-06-11 20:05 |
| gw-ach | 2.0.6 | dd08ee2ddd87 | 2026-05-28 18:49 |
| gw-card | 4.4.1 | b605db63f85d | 2026-06-07 20:30 |
| lib-audit | 1.3.1 | 74ca7de81a16 | 2026-05-04 20:27 |
| lib-auth-token | 2.2.0 | e0d060901332 | 2026-06-24 19:20 |
| lib-dates | 1.4.2 | ef9e4ce95ae6 | 2026-05-10 20:33 |
| lib-money | 3.0.4 | 32b4cc01b1af | 2026-06-16 20:10 |
| lib-notify-tpl | 1.1.0 | 3e6ef247caaa | 2026-06-02 18:58 |
| portal-bill | 2.5.0 | 17da37364f77 | 2026-05-13 20:07 |
| portal-outage | 2.5.0 | 360c3eb7b3a0 | 2026-05-27 19:52 |
| portal-pay | 2.5.0 | eb9f7edca386 | 2026-06-11 18:05 |
| portal-shell | 2.5.0 | 47ec52200226 | 2026-05-16 18:10 |
| portal-usage | 2.5.0 | 5236feb621cb | 2026-05-19 18:13 |
| svc-account | 5.2.0 | 0c4bff3f13a5 | 2026-05-09 20:03 |
| svc-autopay | 2.3.0 | 281cf46fe1ca | 2026-06-16 19:41 |
| svc-bill-print | 3.7.0 | 2a9832960d63 | 2026-06-06 19:02 |
| svc-billing | 8.2.0 | f4a17b09404c | 2026-05-21 20:15 |
| svc-budget-billing | 1.8.0 | 414ef681d12e | 2026-05-01 19:28 |
| svc-calendar | 2.1.0 | ff380f72b35b | 2026-06-21 18:46 |
| svc-capital-credits | 2.0.1 | 1ac08f23f01c | 2026-05-09 21:07 |
| svc-collections | 4.1.0 | af66e8ced8a0 | 2026-06-24 19:51 |
| svc-disconnect | 2.7.0 | c2d5ebc0f5aa | 2026-06-21 18:17 |
| svc-gl-export | 1.5.2 | 278395547c98 | 2026-05-08 20:33 |
| svc-holds | 1.6.0 | b07d170c1d19 | 2026-06-09 20:03 |
| svc-identity | 3.1.0 | 3a2f71e77353 | 2026-05-04 17:58 |
| svc-member | 5.1.4 | 2b5841505b60 | 2026-05-06 18:29 |
| svc-meter | 4.0.3 | 3f3b152f7961 | 2026-06-06 20:00 |
| svc-netmeter | 2.4.0 | 4771bfc373ce | 2026-05-10 18:04 |
| svc-notify | 1.9.2 | f66e77fc008c | 2026-06-02 17:56 |
| svc-outage | 3.2.0 | 56b81f53b709 | 2026-06-22 18:16 |
| svc-payments | 5.5.0 | 045e23d83731 | 2026-04-27 17:51 |
| svc-rate-engine | 6.3.0 | 099495908247 | 2026-05-15 21:11 |
| svc-readings | 4.6.0 | a485410f1fd0 | 2026-06-02 18:27 |
| svc-reports | 2.8.0 | 79f423b7e581 | 2026-06-04 19:29 |
| svc-serviceorder | 3.3.0 | 7d67e2752f90 | 2026-05-05 18:01 |

**Sheet: 5.3.1**

| Component | Version | Content SHA-256 (first 12) | Built |
|---|---|---|---|
| cfg-holidays | 2026.1 | b01eda22e7bd | 2026-06-14 18:39 |
| cfg-print | 12 | 13c5643e1a7d | 2026-06-18 20:12 |
| cfg-tariff | 2026.06 | 79cc2a581fc4 | 2026-07-01 20:07 |
| csr-desktop | 5.3.1 | 4f160e1315a4 | 2026-07-01 20:45 |
| db-core | 7.10.0 | 6a43fb37a10b | 2026-06-16 20:39 |
| gis-tiles | 9.2 | 5f4999e0a318 | 2026-06-11 20:05 |
| gw-ach | 2.0.6 | dd08ee2ddd87 | 2026-05-28 18:49 |
| gw-card | 4.4.1 | b605db63f85d | 2026-06-07 20:30 |
| lib-audit | 1.3.1 | 74ca7de81a16 | 2026-05-04 20:27 |
| lib-auth-token | 2.2.0 | e0d060901332 | 2026-06-24 19:20 |
| lib-dates | 1.4.2 | ef9e4ce95ae6 | 2026-05-10 20:33 |
| lib-money | 3.0.4 | 32b4cc01b1af | 2026-06-16 20:10 |
| lib-notify-tpl | 1.1.0 | 3e6ef247caaa | 2026-06-02 18:58 |
| portal-bill | 2.5.0 | 17da37364f77 | 2026-05-13 20:07 |
| portal-outage | 2.5.0 | 360c3eb7b3a0 | 2026-05-27 19:52 |
| portal-pay | 2.5.0 | eb9f7edca386 | 2026-06-11 18:05 |
| portal-shell | 2.5.1 | 33a05fc84a89 | 2026-07-01 20:35 |
| portal-usage | 2.5.0 | 5236feb621cb | 2026-05-19 18:13 |
| svc-account | 5.2.0 | 0c4bff3f13a5 | 2026-05-09 20:03 |
| svc-autopay | 2.3.0 | 281cf46fe1ca | 2026-06-16 19:41 |
| svc-bill-print | 3.7.0 | 2a9832960d63 | 2026-06-06 19:02 |
| svc-billing | 8.2.0 | f4a17b09404c | 2026-05-21 20:15 |
| svc-budget-billing | 1.8.0 | 414ef681d12e | 2026-05-01 19:28 |
| svc-calendar | 2.1.0 | ff380f72b35b | 2026-06-21 18:46 |
| svc-capital-credits | 2.0.1 | 1ac08f23f01c | 2026-05-09 21:07 |
| svc-collections | 4.1.0 | af66e8ced8a0 | 2026-06-24 19:51 |
| svc-disconnect | 2.7.0 | c2d5ebc0f5aa | 2026-06-21 18:17 |
| svc-gl-export | 1.5.3 | da81548980e9 | 2026-07-01 20:14 |
| svc-holds | 1.6.0 | b07d170c1d19 | 2026-06-09 20:03 |
| svc-identity | 3.1.0 | 3a2f71e77353 | 2026-05-04 17:58 |
| svc-member | 5.1.4 | 2b5841505b60 | 2026-05-06 18:29 |
| svc-meter | 4.0.3 | 3f3b152f7961 | 2026-06-06 20:00 |
| svc-netmeter | 2.4.0 | 4771bfc373ce | 2026-05-10 18:04 |
| svc-notify | 1.9.2 | f66e77fc008c | 2026-06-02 17:56 |
| svc-outage | 3.2.0 | 56b81f53b709 | 2026-06-22 18:16 |
| svc-payments | 5.5.1 | 334e604d8309 | 2026-07-01 20:16 |
| svc-rate-engine | 6.3.1 | 64e874e50a61 | 2026-07-01 20:29 |
| svc-readings | 4.6.1 | b5f8b3ffa57b | 2026-07-01 20:52 |
| svc-reports | 2.8.0 | 79f423b7e581 | 2026-06-04 19:29 |
| svc-serviceorder | 3.3.0 | 7d67e2752f90 | 2026-05-05 18:01 |

**Sheet: 5.3.2**

| Component | Version | Content SHA-256 (first 12) | Built |
|---|---|---|---|
| cfg-holidays | 2026.1 | b01eda22e7bd | 2026-06-14 18:39 |
| cfg-print | 12 | 13c5643e1a7d | 2026-06-18 20:12 |
| cfg-tariff | 2026.06 | 79cc2a581fc4 | 2026-07-01 20:07 |
| csr-desktop | 5.3.1 | 4f160e1315a4 | 2026-07-01 20:45 |
| db-core | 7.11.0 | f1202c87baed | 2026-07-09 21:55 |
| gis-tiles | 9.2 | 5f4999e0a318 | 2026-06-11 20:05 |
| gw-ach | 2.0.6 | dd08ee2ddd87 | 2026-05-28 18:49 |
| gw-card | 4.4.1 | b605db63f85d | 2026-06-07 20:30 |
| lib-audit | 1.3.1 | 74ca7de81a16 | 2026-05-04 20:27 |
| lib-auth-token | 2.2.0 | e0d060901332 | 2026-06-24 19:20 |
| lib-dates | 1.4.2 | ef9e4ce95ae6 | 2026-05-10 20:33 |
| lib-money | 3.0.4 | 32b4cc01b1af | 2026-06-16 20:10 |
| lib-notify-tpl | 1.1.0 | 3e6ef247caaa | 2026-06-02 18:58 |
| portal-bill | 2.5.1 | 1afc7dc420db | 2026-07-09 21:24 |
| portal-outage | 2.5.0 | 360c3eb7b3a0 | 2026-05-27 19:52 |
| portal-pay | 2.5.1 | 59b3cddfbe3d | 2026-07-09 21:19 |
| portal-shell | 2.5.2 | 4076b439a57a | 2026-07-09 21:48 |
| portal-usage | 2.5.1 | 30b801aa3f4c | 2026-07-09 21:51 |
| svc-account | 5.2.0 | 0c4bff3f13a5 | 2026-05-09 20:03 |
| svc-autopay | 2.3.0 | 281cf46fe1ca | 2026-06-16 19:41 |
| svc-bill-print | 3.7.1 | fc08b20ddfc9 | 2026-07-09 21:30 |
| svc-billing | 8.2.1 | ee91b9bb86ec | 2026-07-09 21:32 |
| svc-budget-billing | 1.8.0 | 414ef681d12e | 2026-05-01 19:28 |
| svc-calendar | 2.1.0 | ff380f72b35b | 2026-06-21 18:46 |
| svc-capital-credits | 2.0.1 | 1ac08f23f01c | 2026-05-09 21:07 |
| svc-collections | 4.1.1 | 7fe496df9f02 | 2026-07-09 21:56 |
| svc-disconnect | 2.7.0 | c2d5ebc0f5aa | 2026-06-21 18:17 |
| svc-gl-export | 1.5.3 | da81548980e9 | 2026-07-01 20:14 |
| svc-holds | 1.6.0 | b07d170c1d19 | 2026-06-09 20:03 |
| svc-identity | 3.1.1 | 5d7667c22664 | 2026-07-09 21:36 |
| svc-member | 5.1.4 | 2b5841505b60 | 2026-05-06 18:29 |
| svc-meter | 4.0.3 | 3f3b152f7961 | 2026-06-06 20:00 |
| svc-netmeter | 2.4.0 | 4771bfc373ce | 2026-05-10 18:04 |
| svc-notify | 1.9.2 | f66e77fc008c | 2026-06-02 17:56 |
| svc-outage | 3.2.0 | 56b81f53b709 | 2026-06-22 18:16 |
| svc-payments | 5.5.1 | 334e604d8309 | 2026-07-01 20:16 |
| svc-rate-engine | 6.3.1 | 64e874e50a61 | 2026-07-01 20:29 |
| svc-readings | 4.6.1 | b5f8b3ffa57b | 2026-07-01 20:52 |
| svc-reports | 2.8.0 | 79f423b7e581 | 2026-06-04 19:29 |
| svc-serviceorder | 3.3.0 | 7d67e2752f90 | 2026-05-05 18:01 |

**Sheet: 5.3.3**

| Component | Version | Content SHA-256 (first 12) | Built |
|---|---|---|---|
| cfg-holidays | 2026.1 | b01eda22e7bd | 2026-06-14 18:39 |
| cfg-print | 12 | 13c5643e1a7d | 2026-06-18 20:12 |
| cfg-tariff | 2026.06 | 79cc2a581fc4 | 2026-07-01 20:07 |
| csr-desktop | 5.3.1 | 4f160e1315a4 | 2026-07-01 20:45 |
| db-core | 7.11.0 | f1202c87baed | 2026-07-09 21:55 |
| gis-tiles | 9.3 | 7ff4f94510ef | 2026-07-19 19:17 |
| gw-ach | 2.0.6 | dd08ee2ddd87 | 2026-05-28 18:49 |
| gw-card | 4.4.1 | b605db63f85d | 2026-06-07 20:30 |
| lib-audit | 1.3.1 | 74ca7de81a16 | 2026-05-04 20:27 |
| lib-auth-token | 2.2.0 | e0d060901332 | 2026-06-24 19:20 |
| lib-dates | 1.4.2 | ef9e4ce95ae6 | 2026-05-10 20:33 |
| lib-money | 3.0.4 | 32b4cc01b1af | 2026-06-16 20:10 |
| lib-notify-tpl | 1.1.0 | 3e6ef247caaa | 2026-06-02 18:58 |
| portal-bill | 2.5.1 | 1afc7dc420db | 2026-07-09 21:24 |
| portal-outage | 2.5.1 | ccaa02adc188 | 2026-07-19 19:05 |
| portal-pay | 2.5.1 | 59b3cddfbe3d | 2026-07-09 21:19 |
| portal-shell | 2.5.2 | 4076b439a57a | 2026-07-09 21:48 |
| portal-usage | 2.5.1 | 30b801aa3f4c | 2026-07-09 21:51 |
| svc-account | 5.2.0 | 0c4bff3f13a5 | 2026-05-09 20:03 |
| svc-autopay | 2.3.0 | 281cf46fe1ca | 2026-06-16 19:41 |
| svc-bill-print | 3.7.1 | fc08b20ddfc9 | 2026-07-09 21:30 |
| svc-billing | 8.2.1 | ee91b9bb86ec | 2026-07-09 21:32 |
| svc-budget-billing | 1.8.0 | 414ef681d12e | 2026-05-01 19:28 |
| svc-calendar | 2.1.0 | e223ee8dd8e5 | 2026-07-19 19:09 |
| svc-capital-credits | 2.0.1 | 1ac08f23f01c | 2026-05-09 21:07 |
| svc-collections | 4.1.1 | 7fe496df9f02 | 2026-07-09 21:56 |
| svc-disconnect | 2.7.0 | c2d5ebc0f5aa | 2026-06-21 18:17 |
| svc-gl-export | 1.5.3 | da81548980e9 | 2026-07-01 20:14 |
| svc-holds | 1.6.1 | 0e8b08fa20b7 | 2026-07-19 19:15 |
| svc-identity | 3.1.1 | 5d7667c22664 | 2026-07-09 21:36 |
| svc-member | 5.1.4 | 2b5841505b60 | 2026-05-06 18:29 |
| svc-meter | 4.0.3 | 3f3b152f7961 | 2026-06-06 20:00 |
| svc-netmeter | 2.4.0 | 4771bfc373ce | 2026-05-10 18:04 |
| svc-notify | 1.9.3 | f66e77fc008c | 2026-07-19 19:29 |
| svc-outage | 3.2.0 | 56b81f53b709 | 2026-06-22 18:16 |
| svc-payments | 5.5.1 | 334e604d8309 | 2026-07-01 20:16 |
| svc-rate-engine | 6.3.1 | 64e874e50a61 | 2026-07-01 20:29 |
| svc-readings | 4.6.1 | b5f8b3ffa57b | 2026-07-01 20:52 |
| svc-reports | 2.8.0 | 79f423b7e581 | 2026-06-04 19:29 |
| svc-serviceorder | 3.3.0 | 7d67e2752f90 | 2026-05-05 18:01 |

**Sheet: 5.3.4**

| Component | Version | Content SHA-256 (first 12) | Built |
|---|---|---|---|
| cfg-holidays | 2026.1 | b01eda22e7bd | 2026-06-14 18:39 |
| cfg-print | 13 | 562ba14c8031 | 2026-07-23 21:07 |
| cfg-tariff | 2026.06 | 79cc2a581fc4 | 2026-07-01 20:07 |
| csr-desktop | 5.3.1 | 4f160e1315a4 | 2026-07-01 20:45 |
| db-core | 7.11.0 | f1202c87baed | 2026-07-09 21:55 |
| gis-tiles | 9.3 | 7ff4f94510ef | 2026-07-19 19:17 |
| gw-ach | 2.0.6 | dd08ee2ddd87 | 2026-05-28 18:49 |
| gw-card | 4.4.1 | b605db63f85d | 2026-06-07 20:30 |
| lib-audit | 1.3.1 | 74ca7de81a16 | 2026-05-04 20:27 |
| lib-auth-token | 2.2.0 | e0d060901332 | 2026-06-24 19:20 |
| lib-dates | 1.4.2 | ef9e4ce95ae6 | 2026-05-10 20:33 |
| lib-money | 3.0.5 | 34f1a8c5e182 | 2026-07-23 21:05 |
| lib-notify-tpl | 1.1.0 | 3e6ef247caaa | 2026-06-02 18:58 |
| portal-bill | 2.5.2 | 758d92a98d6d | 2026-07-23 20:39 |
| portal-outage | 2.5.1 | ccaa02adc188 | 2026-07-19 19:05 |
| portal-pay | 2.5.1 | 59b3cddfbe3d | 2026-07-09 21:19 |
| portal-shell | 2.5.2 | 4076b439a57a | 2026-07-09 21:48 |
| portal-usage | 2.5.1 | 30b801aa3f4c | 2026-07-09 21:51 |
| svc-account | 5.2.0 | 0c4bff3f13a5 | 2026-05-09 20:03 |
| svc-autopay | 2.3.0 | 281cf46fe1ca | 2026-06-16 19:41 |
| svc-bill-print | 3.7.2 | 7da12f947b70 | 2026-07-23 20:45 |
| svc-billing | 8.2.1 | ee91b9bb86ec | 2026-07-09 21:32 |
| svc-budget-billing | 1.8.0 | 414ef681d12e | 2026-05-01 19:28 |
| svc-calendar | 2.1.0 | e223ee8dd8e5 | 2026-07-19 19:09 |
| svc-capital-credits | 2.0.1 | 1ac08f23f01c | 2026-05-09 21:07 |
| svc-collections | 4.1.1 | 7fe496df9f02 | 2026-07-09 21:56 |
| svc-disconnect | 2.7.0 | c2d5ebc0f5aa | 2026-06-21 18:17 |
| svc-gl-export | 1.5.3 | da81548980e9 | 2026-07-01 20:14 |
| svc-holds | 1.6.1 | 0e8b08fa20b7 | 2026-07-19 19:15 |
| svc-identity | 3.1.1 | 5d7667c22664 | 2026-07-09 21:36 |
| svc-member | 5.1.4 | 2b5841505b60 | 2026-05-06 18:29 |
| svc-meter | 4.0.3 | 3f3b152f7961 | 2026-06-06 20:00 |
| svc-netmeter | 2.4.0 | 4771bfc373ce | 2026-05-10 18:04 |
| svc-notify | 1.9.3 | f66e77fc008c | 2026-07-19 19:29 |
| svc-outage | 3.2.0 | 56b81f53b709 | 2026-06-22 18:16 |
| svc-payments | 5.5.1 | 334e604d8309 | 2026-07-01 20:16 |
| svc-rate-engine | 6.3.1 | 64e874e50a61 | 2026-07-01 20:29 |
| svc-readings | 4.6.1 | b5f8b3ffa57b | 2026-07-01 20:52 |
| svc-reports | 2.8.0 | 79f423b7e581 | 2026-06-04 19:29 |
| svc-serviceorder | 3.3.0 | 7d67e2752f90 | 2026-05-05 18:01 |

**Sheet: Dependencies**

| Component | Calls / reads |
|---|---|
| csr-desktop | svc-account |
| csr-desktop | svc-member |
| csr-desktop | svc-identity |
| lib-audit | db-core |
| portal-bill | portal-shell |
| portal-bill | svc-bill-print |
| portal-outage | portal-shell |
| portal-outage | svc-outage |
| portal-pay | portal-shell |
| portal-pay | svc-payments |
| portal-shell | svc-identity |
| portal-shell | svc-account |
| portal-usage | portal-shell |
| portal-usage | svc-readings |
| svc-account | db-core |
| svc-account | lib-audit |
| svc-autopay | svc-payments |
| svc-autopay | gw-ach |
| svc-autopay | svc-calendar |
| svc-bill-print | svc-billing |
| svc-bill-print | cfg-print |
| svc-billing | svc-rate-engine |
| svc-billing | svc-readings |
| svc-billing | svc-account |
| svc-budget-billing | svc-billing |
| svc-calendar | lib-dates |
| svc-calendar | cfg-holidays |
| svc-capital-credits | svc-member |
| svc-capital-credits | lib-money |
| svc-collections | svc-account |
| svc-collections | svc-payments |
| svc-collections | svc-calendar |
| svc-disconnect | svc-collections |
| svc-disconnect | svc-holds |
| svc-disconnect | svc-serviceorder |
| svc-gl-export | svc-billing |
| svc-gl-export | svc-payments |
| svc-holds | svc-member |
| svc-holds | svc-calendar |
| svc-identity | lib-auth-token |
| svc-identity | db-core |
| svc-member | db-core |
| svc-member | lib-audit |
| svc-meter | db-core |
| svc-meter | lib-dates |
| svc-netmeter | svc-rate-engine |
| svc-netmeter | svc-readings |
| svc-notify | lib-notify-tpl |
| svc-notify | svc-member |
| svc-outage | svc-meter |
| svc-outage | gis-tiles |
| svc-payments | svc-account |
| svc-payments | lib-money |
| svc-payments | gw-card |
| svc-rate-engine | cfg-tariff |
| svc-rate-engine | lib-money |
| svc-rate-engine | lib-dates |
| svc-readings | svc-meter |
| svc-readings | lib-dates |

… (3 more rows in the original file)

## release\_notes.txt

[Open the file](inputs/release_notes.txt) · text, 1 KB

```
CANEY RIDGE CIS  -  RELEASE NOTES, 5.3 LINE
kept by Andre Adams, Release Manager

5.3.4   built 7/23/2026
  - new bill header: Caney Ridge logo and color band (cfg-print, svc-bill-print)
  - DR-122 bill message no longer prints over the logo
  - DR-127 mail file count line
  - portal bill list and table clean-up (portal-bill)
  - lib-money 3.0.5, housekeeping, vendor's supported version

5.3.3   built 7/19/2026
  - DR-118 medical hold now follows the member on a transfer of service (svc-holds)
  - DR-119 outage map stops refreshing after sign-out, DR-120 missing tiles west of Copan (portal-outage, gis-tiles)
  - DR-125 portal bill list order
  - outage map keyboard and label fixes from the accessibility audit
  - svc-notify repackaged as 1.9.3, nothing inside changed

5.3.2   built 7/9/2026
  - db-core 7.11 (new indexes, hold table widened). Touches everything, full regression needed
  - DR-085, DR-101, DR-102, DR-105
  - portal accessibility fixes, first batch (portal-shell, portal-pay, portal-usage, portal-bill)
  - DR-107 bill print margin

5.3.1   built 7/1/2026
  - June tariff tables
  - DR-071, 072, 074 (part), 076, 078, 079, 080, 083
  - interval loader speed

5.3.0   built 6/25/2026
  - start of acceptance
```

## requirements\_and\_tests.xlsx

[Open the file](inputs/requirements_and_tests.xlsx) · Excel workbook, 20 KB

**Sheet: Requirements**

| Req ID | Class | Requirement | Test cases |
|---|---|---|---|
| ACC-01 | A | Create a service account with member, premise, meter and rate linked in a single transaction | TC-001, TC-002 |
| ACC-02 | A | Account numbers are unique and carry a valid check digit | TC-003 |
| ACC-03 | B | Transfer of service carries deposit, budget plan and all account flags to the new account | TC-004, TC-005 |
| ACC-04 | B | Search by name, service address, phone, meter or account returns the right account | TC-006, TC-007 |
| ACC-05 | B | Joint memberships hold two member records with one vote | TC-008 |
| ACC-06 | A | Every change to an account is written to the audit log with user, time, old and new value | TC-009 |
| ACC-07 | B | Final bill account moves to Inactive and stays searchable for seven years | TC-010 |
| ACC-08 | B | Deposits are tracked with interest accrual date and refund eligibility | TC-011 |
| ACC-09 | B | Tax-exempt certificates attach to the account with an expiry date | TC-012 |
| ACC-10 | B | Notes can be pinned and display on the first account screen | TC-013 |
| ACC-11 | C | User can choose the columns shown on the account list | TC-014 |
| ACC-12 | B | Landlord agreement reverts service to the landlord on tenant move-out | TC-015 |
| MTR-01 | A | Meter reads from the AMI head-end import load with no lost or duplicated intervals | TC-016, TC-017 |
| MTR-02 | A | CT and PT multipliers are applied to registers before billing determinants are formed | TC-018, TC-019 |
| MTR-03 | A | Meter exchange closes the old register and opens the new one with no gap in usage | TC-020 |
| MTR-04 | B | Reads outside high/low limits go to an exception queue | TC-021 |
| MTR-05 | B | Estimated reads are flagged and trued up on the next actual read | TC-022 |
| MTR-06 | B | Meter test results are stored against the meter serial number | TC-023 |
| MTR-07 | B | Rollover of five-dial and six-dial registers is detected | TC-024 |
| MTR-08 | B | Demand reads are reset and stored by billing month | TC-025 |
| MTR-09 | C | Meter inventory can be filtered by purchase year | TC-026 |
| MTR-10 | B | Unassigned meters with usage appear on a daily exception list | TC-027 |
| RAT-01 | A | Residential schedule RS-1 bills facility charge, seasonal energy blocks and PCA as published | TC-028, TC-029 |
| RAT-02 | A | General service GS-2 bills demand at the greater of measured or 75 percent ratchet | TC-030, TC-031 |
| RAT-03 | A | Power cost adjustment is applied by effective date, prorated across the cycle | TC-032 |
| RAT-04 | A | State, county and city sales taxes follow the premise tax district | TC-033 |
| RAT-05 | B | Irrigation schedule IR-1 applies the seasonal minimum | TC-034 |
| RAT-06 | B | Security lights bill by fixture count and wattage | TC-035 |
| RAT-07 | B | New rate versions can be entered ahead and take effect on their date | TC-036 |
| RAT-08 | A | Rounding is to the cent, half up, at the line level | TC-037 |
| RAT-09 | B | Large power LP-3 applies the power factor penalty below 0.95 | TC-038 |
| BIL-01 | A | Billing cycle runs to completion and every active account is billed once | TC-039, TC-040 |
| BIL-02 | A | Bill total equals the sum of its lines plus the previous balance | TC-041 |
| BIL-03 | A | Cancel and rebill reverses the original bill in full | TC-042, TC-043 |
| BIL-04 | A | Proration of facility charge on move-in and move-out | TC-044 |
| BIL-05 | A | Final bill applies the deposit and interest | TC-045 |
| BIL-06 | B | Bills held for review do not print or post until released | TC-046 |
| BIL-07 | B | Miscellaneous charges post to the next bill | TC-047 |
| BIL-08 | B | Operation Round Up rounds the bill up and posts the difference to the fund | TC-048 |
| BIL-09 | B | Summary billing groups many accounts under one payer | TC-049 |
| BIL-10 | A | Pre-bill edit report lists bills changed more than 40 percent from the prior year | TC-050 |
| BIL-11 | B | Billing cycle calendar can be changed for one cycle without touching others | TC-051 |
| BIL-12 | C | Operator sees a progress bar during the billing run | TC-052 |
| NET-01 | A | Net metering credits surplus kWh at the avoided cost rate | TC-053 |
| NET-02 | B | Net metering bill shows delivered, received and net kWh | TC-054 |
| NET-03 | B | Annual true-up clears remaining credits in the anniversary month | TC-055 |
| NET-04 | C | System size in kW is stored with the interconnection record | TC-056 |
| PRT-01 | A | Printed bill shows amount due, due date, usage and account number as billed | TC-057 |
| PRT-02 | B | OCR scan line passes the lockbox check digit | TC-058 |
| PRT-03 | B | Bill messages can be targeted by rate class | TC-059 |
| PRT-04 | B | Mail file is presorted and households paperless members out | TC-060 |
| PRT-05 | C | Bill carries the cooperative logo and color band | TC-061 |
| BUD-01 | A | Budget billing amount is the 12-month average, reset yearly | TC-062 |
| BUD-02 | B | Budget accounts settle up in the anniversary month | TC-063 |
| BUD-03 | B | A missed budget payment drops the plan after two cycles | TC-064 |
| PAY-01 | A | Payments post to the oldest balance first, same day | TC-065 |
| PAY-02 | A | Card payments never store the card number; token only | TC-066 |
| PAY-03 | A | Cashier batch balances to cash, check and card totals | TC-067, TC-068 |
| PAY-04 | A | Returned checks reverse the payment and add the fee once | TC-069 |

… (71 more rows in the original file)

**Sheet: Test cases**

| Test case | Title | Req ID | Starts in (component) | Planned min |
|---|---|---|---|---|
| TC-001 | New residential account end to end | ACC-01 | csr-desktop, svc-account | 18 |
| TC-002 | New commercial account, three-phase premise | ACC-01 | csr-desktop, svc-account | 30 |
| TC-003 | Check digit on new and converted accounts | ACC-02 | svc-account | 12 |
| TC-004 | Transfer with deposit and budget plan | ACC-03 | svc-account, csr-desktop | 30 |
| TC-005 | Transfer of a member with an active medical hold, then run the cut list | ACC-03 | svc-holds, svc-disconnect | 15 |
| TC-006 | Search on each of five keys | ACC-04 | csr-desktop | 25 |
| TC-007 | Partial and misspelled name search | ACC-04 | csr-desktop | 18 |
| TC-008 | Joint membership add and split | ACC-05 | svc-member | 35 |
| TC-009 | Audit entries for 12 field changes | ACC-06 | svc-account, svc-member | 35 |
| TC-010 | Close account and search it | ACC-07 | svc-account | 25 |
| TC-011 | Deposit refund eligibility at 12 months | ACC-08 | svc-account | 20 |
| TC-012 | Tax-exempt certificate expiry warning | ACC-09 | svc-account | 30 |
| TC-013 | Pinned note shows on open | ACC-10 | csr-desktop | 18 |
| TC-014 | Column chooser saves per user | ACC-11 | csr-desktop | 30 |
| TC-015 | Tenant move-out with landlord agreement | ACC-12 | svc-account | 20 |
| TC-016 | Load 24 h interval file, 18,400 meters | MTR-01 | svc-readings | 30 |
| TC-017 | Reload same file, no duplicates | MTR-01 | svc-readings | 30 |
| TC-018 | Multiplier 40 and 80 registers | MTR-02 | svc-readings | 25 |
| TC-019 | Multiplier change mid-cycle | MTR-02 | svc-readings, svc-meter | 35 |
| TC-020 | Mid-cycle meter exchange | MTR-03 | svc-meter, svc-readings | 25 |
| TC-021 | High, low and zero read exceptions | MTR-04 | svc-readings | 30 |
| TC-022 | Estimate, then true-up | MTR-05 | svc-readings | 35 |
| TC-023 | Record bench test result | MTR-06 | svc-meter | 25 |
| TC-024 | Five-dial rollover | MTR-07 | svc-readings | 30 |
| TC-025 | Demand reset at cycle close | MTR-08 | svc-readings | 18 |
| TC-026 | Inventory filter | MTR-09 | svc-meter | 25 |
| TC-027 | Usage on an unassigned meter | MTR-10 | svc-readings | 20 |
| TC-028 | RS-1 summer, three usage levels | RAT-01 | svc-rate-engine | 18 |
| TC-029 | RS-1 winter, three usage levels | RAT-01 | svc-rate-engine | 15 |
| TC-030 | GS-2 measured demand | RAT-02 | svc-rate-engine | 15 |
| TC-031 | GS-2 ratchet demand | RAT-02 | svc-rate-engine | 25 |
| TC-032 | PCA change mid-cycle | RAT-03 | svc-rate-engine | 12 |
| TC-033 | Tax in four districts | RAT-04 | svc-rate-engine | 18 |
| TC-034 | IR-1 seasonal minimum | RAT-05 | svc-rate-engine | 18 |
| TC-035 | Four fixtures on one account | RAT-06 | svc-rate-engine | 15 |
| TC-036 | Future-dated rate version | RAT-07 | svc-rate-engine | 20 |
| TC-037 | Line rounding, 40 odd-cent cases | RAT-08 | svc-rate-engine | 15 |
| TC-038 | LP-3 at 0.91 power factor | RAT-09 | svc-rate-engine | 20 |
| TC-039 | Cycle 07 full run | BIL-01 | svc-billing | 70 |
| TC-040 | Restart after forced stop, no double bills | BIL-01 | svc-billing | 85 |
| TC-041 | Footing on 500 bills | BIL-02 | svc-billing | 70 |
| TC-042 | Cancel and rebill one month | BIL-03 | svc-billing | 20 |
| TC-043 | Cancel and rebill three months | BIL-03 | svc-billing | 25 |
| TC-044 | Move-in day 11, move-out day 23 | BIL-04 | svc-billing | 35 |
| TC-045 | Final bill with deposit | BIL-05 | svc-billing | 18 |
| TC-046 | Hold and release ten bills | BIL-06 | svc-billing | 18 |
| TC-047 | Trip charge on next bill | BIL-07 | svc-billing | 15 |
| TC-048 | Round Up opt-in, opt-out | BIL-08 | svc-billing | 30 |
| TC-049 | School district, 31 accounts | BIL-09 | svc-billing | 35 |
| TC-050 | Pre-bill edit thresholds | BIL-10 | svc-billing | 12 |
| TC-051 | Move cycle 12 by one day | BIL-11 | svc-billing | 30 |
| TC-052 | Progress display | BIL-12 | svc-billing | 30 |
| TC-053 | Surplus month and deficit month | NET-01 | svc-netmeter | 20 |
| TC-054 | Three register display | NET-02 | svc-netmeter | 30 |
| TC-055 | Anniversary true-up | NET-03 | svc-netmeter | 15 |
| TC-056 | Store system size | NET-04 | svc-meter | 35 |
| TC-057 | Print compare, 50 bills | PRT-01 | svc-bill-print | 70 |
| TC-058 | Scan line on 50 stubs | PRT-02 | svc-bill-print | 25 |
| TC-059 | Message to irrigation accounts only | PRT-03 | svc-bill-print | 15 |

… (85 more rows in the original file)

**Sheet: About**

| Item | Note |
|---|---|
| Source | Test tracker, project CRE-CIS. Requirements rev 6, agreed with Caney Ridge 5/12/2026 |
| Class | A = money, safety or legal duty. B = daily work. C = convenience |
| Starts in | The component the tester is driving. What sits underneath it is on the Dependencies sheet of release\_manifest.xlsx |
| Run export | test\_runs.csv holds every run since 6/29. Cycle and build are filled in from the cycle the tester opens. Times are Central |
| Owner | Michael Jacobs, Test Lead |

## results\_summary\_draft.docx

[Open the file](inputs/results_summary_draft.docx) · Word document, 37 KB

#### Acceptance results, Caney Ridge CIS

DRAFT for the D-07 package. Put together by Michael Jacobs from the dashboard and what the leads sent me, July 30, 2026. Release 5.3.4, in ACPT since Wednesday evening.

| **Criterion**         | **Result**                                         | **From**       |
|-----------------------|----------------------------------------------------|----------------|
| AC-1 Class A          | 46 of 46 verified (100%)                           | dashboard, MJ  |
| AC-1 Class B          | 72 of 74 verified (97.3%). Misses: RPT-02, PTL-06  | dashboard, MJ  |
| AC-2 Severity 1 and 2 | None open                                          | defect log, MJ |
| AC-2 Severity 3       | 6 open or deferred, limit is 10                    | defect log, MJ |
| AC-3 Response time    | All six under 3.0 s                                | load test, EZ  |
| AC-4 Converted data   | 300 of 300 correct, 0 errors                       | FW             |
| AC-5 Accessibility    | Meets WCAG 2.1 AA. 7 items left for later releases | EZ             |

##### Testing

Full regression on 5.3.2, July 13 to 17. Targeted runs on 5.3.3 for the medical hold and outage map work. Regression on 5.3.4 July 24 to 30: 89 runs, 2 fails. One of those (TC-082) passed when we ran it again. The dashboard shows the latest result for each test case.

##### Load test (Emma)

Run the evening of July 15 in STG, release 5.3.2. Two hours twenty in all: ramp to 250 users, hold, ramp down. 95th percentile over the full run:

| **Transaction**             | **Average, s** | **95th percentile, s** | **Failed** |
|-----------------------------|----------------|------------------------|------------|
| Sign in and account summary | 1.17           | 1.99                   | 0.10%      |
| Open bill PDF               | 1.63           | 2.65                   | 0.06%      |
| Submit card payment         | 1.72           | 2.97                   | 0.23%      |
| CSR account lookup          | 0.82           | 1.38                   | 0.05%      |
| Outage map load             | 1.27           | 2.31                   | 0.30%      |
| Usage chart                 | 1.49           | 2.48                   | 0.06%      |

##### Converted data (Frank)

300 random accounts from the 18,412. Two needed a multiplier set by hand, done July 9. All 300 correct, which is the sample size we worked out for 1 percent at 95 percent confidence. Control totals agree to the penny.

##### Accessibility (Emma)

Outside audit found 30 items. 23 are closed. The other 7 are AAA or later-release items. Nothing open at AA.

## test\_runs.csv

[Open the file](inputs/test_runs.csv) · CSV table, 45 KB

| run\_id | test\_case | cycle | build | environment | started | finished | tester | result | defect | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| TR-4101 | TC-001 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:10 | 2026-06-29 08:31 | Stephen Pruitt | Pass |   |   |
| TR-4102 | TC-002 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:17 | 2026-06-29 08:46 | Gary Carroll | Pass |   |   |
| TR-4103 | TC-003 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:19 | 2026-06-29 08:29 | Michael Jacobs | Pass |   |   |
| TR-4104 | TC-004 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:31 | 2026-06-29 09:05 | Michael Jacobs | Pass |   |   |
| TR-4105 | TC-005 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:32 | 2026-06-29 08:50 | Stephen Pruitt | Pass |   |   |
| TR-4106 | TC-006 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:52 | 2026-06-29 09:14 | Stephen Pruitt | Fail | DR-079 |   |
| TR-4107 | TC-007 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 08:52 | 2026-06-29 09:13 | Gary Carroll | Pass |   |   |
| TR-4108 | TC-008 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:09 | 2026-06-29 09:47 | Michael Jacobs | Pass |   |   |
| TR-4109 | TC-009 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:17 | 2026-06-29 09:56 | Gary Carroll | Pass |   |   |
| TR-4110 | TC-010 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:19 | 2026-06-29 09:45 | Stephen Pruitt | Pass |   |   |
| TR-4111 | TC-011 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:48 | 2026-06-29 10:07 | Michael Jacobs | Pass |   |   |
| TR-4112 | TC-012 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:50 | 2026-06-29 10:20 | Stephen Pruitt | Pass |   |   |
| TR-4113 | TC-013 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 09:59 | 2026-06-29 10:22 | Gary Carroll | Pass |   |   |
| TR-4114 | TC-014 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 10:13 | 2026-06-29 10:42 | Michael Jacobs | Pass |   |   |
| TR-4115 | TC-015 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 10:25 | 2026-06-29 10:44 | Gary Carroll | Pass |   |   |
| TR-4116 | TC-016 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 10:26 | 2026-06-29 10:55 | Stephen Pruitt | Pass |   |   |
| TR-4117 | TC-017 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 10:43 | 2026-06-29 11:17 | Michael Jacobs | Pass |   |   |
| TR-4118 | TC-018 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 10:45 | 2026-06-29 11:09 | Gary Carroll | Pass |   |   |
| TR-4119 | TC-019 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 11:00 | 2026-06-29 11:34 | Stephen Pruitt | Fail | DR-071 |   |
| TR-4120 | TC-020 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 11:11 | 2026-06-29 11:39 | Gary Carroll | Pass |   |   |
| TR-4121 | TC-021 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 11:22 | 2026-06-29 11:57 | Michael Jacobs | Pass |   |   |
| TR-4122 | TC-022 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 11:36 | 2026-06-29 12:10 | Stephen Pruitt | Pass |   |   |
| TR-4123 | TC-023 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 11:43 | 2026-06-29 12:10 | Gary Carroll | Pass |   |   |
| TR-4124 | TC-024 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:01 | 2026-06-29 12:31 | Michael Jacobs | Pass |   |   |
| TR-4125 | TC-025 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:15 | 2026-06-29 12:36 | Gary Carroll | Pass |   |   |
| TR-4126 | TC-026 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:16 | 2026-06-29 12:41 | Stephen Pruitt | Pass |   |   |
| TR-4127 | TC-027 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:37 | 2026-06-29 12:54 | Michael Jacobs | Pass |   |   |
| TR-4128 | TC-028 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:41 | 2026-06-29 12:59 | Gary Carroll | Pass |   |   |
| TR-4129 | TC-029 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:44 | 2026-06-29 13:03 | Stephen Pruitt | Pass |   |   |
| TR-4130 | TC-030 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 12:59 | 2026-06-29 13:16 | Michael Jacobs | Fail | DR-083 |   |
| TR-4131 | TC-031 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:04 | 2026-06-29 13:29 | Stephen Pruitt | Pass |   |   |
| TR-4132 | TC-032 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:04 | 2026-06-29 13:16 | Gary Carroll | Fail | DR-072 |   |
| TR-4133 | TC-033 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:20 | 2026-06-29 13:43 | Gary Carroll | Pass |   |   |
| TR-4134 | TC-034 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:20 | 2026-06-29 13:41 | Michael Jacobs | Pass |   |   |
| TR-4135 | TC-035 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:35 | 2026-06-29 13:49 | Stephen Pruitt | Pass |   |   |
| TR-4136 | TC-036 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:45 | 2026-06-29 14:07 | Gary Carroll | Pass |   |   |
| TR-4137 | TC-037 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:47 | 2026-06-29 14:06 | Michael Jacobs | Pass |   |   |
| TR-4138 | TC-038 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 13:55 | 2026-06-29 14:13 | Stephen Pruitt | Pass |   |   |
| TR-4139 | TC-039 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 14:08 | 2026-06-29 15:21 | Michael Jacobs | Pass |   |   |
| TR-4140 | TC-040 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 14:12 | 2026-06-29 15:37 | Gary Carroll | Pass |   |   |
| TR-4141 | TC-041 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 14:18 | 2026-06-29 15:27 | Stephen Pruitt | Fail | DR-074 |   |
| TR-4142 | TC-042 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 15:24 | 2026-06-29 15:41 | Michael Jacobs | Pass |   |   |
| TR-4143 | TC-043 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 15:28 | 2026-06-29 15:53 | Stephen Pruitt | Pass |   |   |
| TR-4144 | TC-044 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 15:39 | 2026-06-29 16:17 | Gary Carroll | Pass |   |   |
| TR-4145 | TC-045 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 15:46 | 2026-06-29 16:05 | Michael Jacobs | Pass |   |   |
| TR-4146 | TC-046 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 15:57 | 2026-06-29 16:12 | Stephen Pruitt | Pass |   |   |
| TR-4147 | TC-047 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 16:09 | 2026-06-29 16:25 | Michael Jacobs | Pass |   |   |
| TR-4148 | TC-048 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 16:15 | 2026-06-29 16:42 | Stephen Pruitt | Pass |   |   |
| TR-4149 | TC-050 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-29 16:31 | 2026-06-29 16:42 | Michael Jacobs | Pass |   |   |
| TR-4150 | TC-049 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:11 | 2026-06-30 08:46 | Gary Carroll | Pass |   |   |
| TR-4151 | TC-051 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:21 | 2026-06-30 08:51 | Stephen Pruitt | Pass |   |   |
| TR-4152 | TC-052 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:21 | 2026-06-30 08:51 | Michael Jacobs | Pass |   |   |
| TR-4153 | TC-053 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:50 | 2026-06-30 09:14 | Gary Carroll | Pass |   |   |
| TR-4154 | TC-054 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:56 | 2026-06-30 09:31 | Stephen Pruitt | Pass |   |   |
| TR-4155 | TC-055 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 08:57 | 2026-06-30 09:10 | Michael Jacobs | Pass |   |   |
| TR-4156 | TC-056 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 09:15 | 2026-06-30 09:48 | Gary Carroll | Pass |   |   |
| TR-4157 | TC-057 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 09:15 | 2026-06-30 10:26 | Michael Jacobs | Pass |   |   |
| TR-4158 | TC-058 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 09:32 | 2026-06-30 09:55 | Stephen Pruitt | Pass |   |   |
| TR-4159 | TC-059 | R5.3.0 Cycle 1 | 5.3.0 | ACPT | 2026-06-30 09:54 | 2026-06-30 10:14 | Gary Carroll | Pass |   |   |

… (397 more rows in the original file)
