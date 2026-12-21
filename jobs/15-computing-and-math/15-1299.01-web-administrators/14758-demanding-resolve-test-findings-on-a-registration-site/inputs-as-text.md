# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brand-color-sheet\_v4.pdf

[Open the file](inputs/Brand-color-sheet_v4.pdf) · PDF, 3 KB

```
Stone Arch School of Craft
Color sheet for screen, version 4. Folake Rice, Marketing. March 2026
Teal
300  #7FD1D6
500  #1A9BA6
600  #117E88
700  #0D646D
800  #0A4A51
Slate
300  #CBD2D8
400  #8C959D
500  #69727A
600  #515960
Ink  #2B2F33
Green
500  #4CA66B
600  #34804F
700  #256340
Amber
500  #E0A030
600  #A66E0A
700  #7D5200
Red
500  #E05252
600  #C93A36
700  #A3231F
Backgrounds
White  #FFFFFF
Sand  #F4EDE1
Mist  #DFF1F2
Blush  #FBEAE8
Navy  #12222F
How we use them
•
Every color on the site comes from this sheet. Please do not mix new ones.
•
Teal 500 is our teal. It stays in the logo, in illustrations and in bands and rules. Darker teals are there for when it
is needed for type or buttons.
•
One teal for links on light backgrounds. A link should be the same color on white, on sand and on mist.
•
Navy is for the notice bar and the footer. Links there can be a different teal from the rest of the site.
•
No underlines in the main menu, on buttons or on class titles in the class list. Anywhere else is up to the web team.
•
Green, amber and red are only for class status and for errors.
•
Type is never set over a photograph or illustration.
```

## F-01\_spoon-carving\_laptop.png

[Open the file](inputs/F-01_spoon-carving_laptop.png) · picture, 107 KB

Picture, 1280 x 760 pixels (107 KB).

## F-13\_after-error-link\_laptop.png

[Open the file](inputs/F-13_after-error-link_laptop.png) · picture, 71 KB

Picture, 1280 x 760 pixels (71 KB).

## NA-26-071\_accessibility-review\_RC2.pdf

[Open the file](inputs/NA-26-071_accessibility-review_RC2.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
Northlight Accessibility  |  NA-26-071  |  Stone Arch School of Craft
Page 1
Accessibility review: fall registration site, RC2
Prepared for Stone Arch School of Craft by Hiroshi Weber, Northlight Accessibility, Saint Paul. Report NA-26-071, July
17, 2026.
What was reviewed
Four of the nine pages were reviewed against WCAG 2.2, levels A and AA: index, classes, register and tuition. I
tested by hand with a keyboard, with NVDA and Chrome on Windows, and with VoiceOver and Safari on an iPhone. An
automated scan of the same four pages is in the appendix.
The other five pages (class, confirmation, calendar, policies, visit) were outside the agreed scope. I have not opened
them. Each finding says where I saw the problem.
Summary
ID
Severity
Where seen
WCAG 2.2
A-01
Serious
All four pages
1.4.4 Resize Text (AA)
A-02
Serious
All four pages
1.4.3 Contrast (AA)
A-03
Critical
All four pages
2.4.7 Focus Visible (AA)
A-04
Critical
All four pages at phone width and at high
zoom
2.1.1 Keyboard (A), 4.1.2 Name, Role, Value (A)
A-05
Critical
register
1.4.1 Use of Color (A), 3.3.1 Error Identification (A), 4.1.3
Status Messages (AA)
A-06
Serious
register ("What is this?")
2.1.1 Keyboard (A), 2.4.3 Focus Order (A), 4.1.2 Name, Role,
Value (A)
A-07
Moderate
classes
4.1.3 Status Messages (AA)
A-08
Critical
register (card frame)
2.1.2 No Keyboard Trap (A)
A-09
Serious
All four pages
2.4.11 Focus Not Obscured (AA), 1.4.10 Reflow (AA)
A-10
Moderate
register
1.3.5 Identify Input Purpose (AA)
A-11
Moderate
tuition
3.1.2 Language of Parts (AA)

--- page 2 of 4 ---
Northlight Accessibility  |  NA-26-071  |  Stone Arch School of Craft
Page 2
Findings
A-01 1.4.4 Resize Text (AA)
Severity: Serious. Seen on: All four pages.
What happens. Pinch zoom is turned off. On an Android phone the page cannot be enlarged at all.
Suggested fix. Remove user-scalable=no from the viewport tag.
A-02 1.4.3 Contrast (AA)
Severity: Serious. Seen on: All four pages.
What happens. Teal 500 (#1A9BA6) is too light for text. I measured links on white at 3.3:1 and white button labels on
teal at 3.3:1. Both need 4.5:1. The gray hint text (#8C959D) is 3.0:1 on white. Input borders (#CBD2D8) are 1.5:1
against white, and 1.4.11 asks for 3:1. These colors come from shared tokens. I did not measure every place each one
is used.
Suggested fix. Teal 600 (#117E88) gives 4.8:1 on white and is on your brand sheet. Change --teal to that value and the
links and buttons both pass. Slate 500 (#69727A) does the same job for hint text.
A-03 2.4.7 Focus Visible (AA)
Severity: Critical. Seen on: All four pages.
What happens. There is no visible sign of where the keyboard is. The stylesheet removes the outline from everything.
Suggested fix. Put a visible focus style back, with at least 3:1 contrast against what is behind it.
A-04 2.1.1 Keyboard (A), 4.1.2 Name, Role, Value (A)
Severity: Critical. Seen on: All four pages at phone width and at high zoom.
What happens. The Menu control is a div. It can't be reached with the keyboard, and a screen reader doesn't announce
it as a button or say whether the menu is open.
Suggested fix. Add role="button" and tabindex="0" to the div, and aria-expanded.
A-05 1.4.1 Use of Color (A), 3.3.1 Error Identification (A), 4.1.3 Status Messages (AA)
Severity: Critical. Seen on: register.
What happens. After a failed submit, the only sign of which fields are wrong is that they turn red. The message at the
top isn't announced, and nothing says what is wrong with each field. With NVDA I heard nothing at all and thought the
form had gone through.
Suggested fix. Give each field its own error text, tie it to the field, and make sure the message at the top is announced.

--- page 3 of 4 ---
Northlight Accessibility  |  NA-26-071  |  Stone Arch School of Craft
Page 3
A-06 2.1.1 Keyboard (A), 2.4.3 Focus Order (A), 4.1.2 Name, Role, Value (A)
Severity: Serious. Seen on: register ("What is this?").
What happens. The tuition assistance pop-up opens but focus stays on the page behind it. Esc does nothing. The close
control is a span that can't be reached by keyboard. NVDA keeps reading the form underneath.
Suggested fix. Rebuild as a proper modal dialog: focus moves in, stays in, Esc closes it, and focus goes back to the
link that opened it.
A-07 4.1.3 Status Messages (AA)
Severity: Moderate. Seen on: classes.
What happens. Changing a filter updates the list silently. A screen reader user isn't told that anything has changed or
how many classes are left.
Suggested fix. Add role="alert" to the results container so that the update is announced.
A-08 2.1.2 No Keyboard Trap (A)
Severity: Critical. Seen on: register (card frame).
What happens. Once focus enters the card box, Tab and Shift+Tab go round the three card fields and never leave. A
keyboard user cannot get to the Submit button and has to close the tab. The box belongs to Turnstone and I have
passed the steps to Lorraine.
Suggested fix. Needs a fix from Turnstone.
A-09 2.4.11 Focus Not Obscured (AA), 1.4.10 Reflow (AA)
Severity: Serious. Seen on: All four pages.
What happens. The header stays fixed to the top. Tabbing backwards up the page, focused items slide underneath it.
At 400% zoom on a 1280 by 1024 screen (320 by 256 CSS pixels) the header is 169 pixels tall and takes up two thirds
of the window.
Suggested fix. Add scroll-padding-top equal to the height of the header.
A-10 1.3.5 Identify Input Purpose (AA)
Severity: Moderate. Seen on: register.
What happens. None of the personal fields say what they are for, so browsers and assistive tools can't fill them in.
Suggested fix. Add autocomplete="name" to the name fields, "bday" to date of birth, "email" and "tel".
A-11 3.1.2 Language of Parts (AA)
Severity: Moderate. Seen on: tuition.
What happens. The paragraph in Spanish about help with tuition isn't marked as Spanish. VoiceOver reads it with an
English voice and it can't be understood.
Suggested fix. Add lang="es" to the paragraph.

--- page 4 of 4 ---
Northlight Accessibility  |  NA-26-071  |  Stone Arch School of Craft
Page 4
Appendix: automated scan
Output from a scanning tool on the same four pages, July 16, 2026. I have included it as it came. These rows have not
been checked by hand, and some overlap with my own findings.
ID
Rule
Page
Elements
Tool message
S-01
color-contrast
register
1
Element has insufficient color contrast of 1.8:1 (foreground #A5ADB4,
background #E4E7EA). button#submit[disabled]
S-02
image-alt-empty
index
4
Image has empty alternative text. img[src$="hero.svg"],
img[src$="tile-clay.svg"], img[src$="tile-fiber.svg"],
img[src$="tile-wood.svg"]
S-03
link-name
all four
4
Link does not have discernible text. a.logo
S-04
duplicate-id
register, after
"Add another
student"
8
WCAG 4.1.1 Parsing. Document has elements with the same id
attribute: student_name, student_dob, award_none, award_a,
award_b, award_c, class_1, class_2
S-05
target-size
all four
13
Target is less than 24px tall. main p a
S-06
target-size,
button-name
register
1
Target is 18px by 18px. Button name is "×". button.remove
S-07
heading-order
tuition
1
Heading levels should only increase by one. h4 "Example" follows h2
S-08
table-headers
tuition
1
Data table has no header cells. thead td
```

## RC2\_test-log.xlsx

[Open the file](inputs/RC2_test-log.xlsx) · Excel workbook, 12 KB

**Sheet: Findings**

| Stone Arch School of Craft: fall registration RC2 test log |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tester: Tariq Freeman. Build: RC2 on staging, July 13 to 16, 2026. Clock override used where fall prices mattered. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Found | Page | Steps | Expected | What happened | Severity | Device | Tester note | Outcome | What was done or is recommended | Owner | Files changed | How to retest |
| F-01 | 2026-07-13 | class | Open Spoon Carving (WOD-120) | Tuesdays from Sep 15 | All six dates are Mondays, from Sep 14. The other classes I opened are a day early too. Screenshot attached. | High | Laptop: Windows 11, Chrome 150, Central time | Hiroshi looked on his test machine and his dates are right. It is a cloud machine, I don't know what it is set to. Intermittent? |   |   |   |   |   |
| F-02 | 2026-07-13 | class | Open Glaze Chemistry (CER-210), which is full | Join the waitlist | "0 of 8 seats left" and a Register button | High | Laptop: Windows 11, Chrome 150, Central time | Young Woodworkers does the same. |   |   |   |   |   |
| F-03 | 2026-07-13 | classes | Set Age of student to 13 to 17 | Every class a 13 to 17 year old could take | No classes at all. "6 to 8" gives one class and "9 to 12" gives one. | High | Laptop: Windows 11, Chrome 150, Central time |   |   |   |   |   |   |
| F-04 | 2026-07-14 | register | Price cases P1 to P6, see the Price cases sheet | Totals as listed | One pass, five fails | High | Laptop: Windows 11, Chrome 150, Central time | I worked out the expected totals by hand from REG-04. Happy for the code to be matched to those. |   |   |   |   |   |
| F-05 | 2026-07-14 | register | Add a second student. Give student 1 Award B. Then pick an award for student 2 | Each student keeps their own award | Student 1 loses theirs as soon as I choose one for student 2 | High | Laptop: Windows 11, Chrome 150, Central time |   |   |   |   |   |   |
| F-06 | 2026-07-14 | register | Fill in the form and double-click Submit registration | One registration | Two. The console shows both being created, with different keys. The same thing happens with ?mock=timeout if I press Submit again after the error. | Critical | Laptop: Windows 11, Chrome 150, Central time | Disable the button after the first click? |   |   |   |   |   |
| F-07 | 2026-07-14 | register | Tap into any field | Page stays put | The page zooms in and stays zoomed, so the right side is cut off | Medium | iPhone 14, iOS 26, Safari | We already have user-scalable=no. Adding maximum-scale=1 as well is supposed to stop it. |   |   |   |   |   |
| F-08 | 2026-07-14 | register | Enter the name Pat O'Neil | Accepted | Name box goes red and I can't submit | High | Laptop: Windows 11, Chrome 150, Central time | Allow apostrophes and hyphens in the pattern? |   |   |   |   |   |
| F-09 | 2026-07-15 | classes | Compare seats left with Turnstone Admin, the morning after a change | Same number | FIB-140 still showed yesterday's 5. Admin said 3. A private window showed 3. | High | Laptop: Windows 11, Chrome 150, Central time | Fine on my phone. Still 5 on this laptop the day after. |   |   |   |   |   |
| F-10 | 2026-07-15 | register | Look at the registration fee | \$18.00 | \$15.00 on my laptop. \$18.00 on the Pixel. | High | Laptop: Windows 11, Chrome 150, Central time | I use this laptop for the live spring site as well. The price cases the day before had \$18, but I ran those in a private window. |   |   |   |   |   |
| F-11 | 2026-07-15 | class | Open Wheel Throwing for Teens (CER-118) | Ages 13 to 17 | "3 to 17". The form let me register a 5 year old. | High | Pixel 8, Chrome 150 | Looks like a typo in assets/data/classes.js. Change "3" to "13"? |   |   |   |   |   |
| F-12 | 2026-07-15 | (email) | Read the confirmation email from the Turnstone sandbox | Fall 2026 | The subject line says "Your Spring 2026 registration" | Medium | Pixel 8, Chrome 150 |   |   |   |   |   |   |
| F-13 | 2026-07-15 | register | Submit with a bad name, then click the name in the red box | Goes to the field | The field ends up under the header. Screenshot attached. With two students, the links for student 2 go to student 1. | Medium | Laptop: Windows 11, Chrome 150, Central time |   |   |   |   |   |   |
| F-14 | 2026-07-16 | class | Open "What to bring" and press Esc | Closes | Nothing. I have to click the x. | Low | Laptop: Windows 11, Chrome 150, Central time |   |   |   |   |   |   |

**Sheet: Price cases**

| Price cases for the registration form. Clock: July 14, 2026, so the early discount applies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case | Student 1 | Class | List tuition | Studio fee | Award | Student 2 | Class | List tuition | Studio fee | Award | How I got the expected total | Expected | RC2 shows | Result |
| P1 | Adult | FIB-140 | 285 | 30 |   |   |   |   |   |   | 285 less 10% | 304.5 | 304.5 | Pass |
| P2 | Adult | CER-101 | 310 | 45 |   | Age 14 | CER-118 | 240 | 35 |   | 310 less 10%; 240 less 15% less 10% | 560.6 | 557 | Fail |
| P3 | Age 7 | FIB-105 | 165 | 18 |   | Age 14 | CER-118 | 240 | 35 |   | 165 less 10%; 240 less 15% less 10% | 403.1 | 399.5 | Fail |
| P4 | Age 14 | CER-118 | 240 | 35 | B | Age 7 | FIB-105 | 165 | 18 |   | 240 less 50% less 10%; 165 less 15% less 10% | 305.23 | 410.75 | Fail |
| P5 | Adult | CER-101 | 310 | 45 |   | Adult | CER-125 | 265 | 40 |   | 310 less 10%; 265 less 15% less 10% | 584.73 | 580.75 | Fail |
| P6 | Adult | CER-101 | 310 | 45 |   | Age 14 | CER-118 | 240 | 35 | A | 310 less 10%; 240 less 25% less 10% | 539 | 497 | Fail |

**Sheet: Run sheet**

| No. | Date | Page | Check | Device | Result | Finding |
|---|---|---|---|---|---|---|
| 1 | 2026-07-13 | index | Page loads, no console errors | Laptop | Pass |   |
| 2 | 2026-07-13 | classes | Page loads, no console errors | Laptop | Pass |   |
| 3 | 2026-07-13 | class | Page loads, no console errors | Laptop | Pass |   |
| 4 | 2026-07-13 | register | Page loads, no console errors | Laptop | Pass |   |
| 5 | 2026-07-13 | confirmation | Page loads, no console errors | Laptop | Pass |   |
| 6 | 2026-07-13 | tuition | Page loads, no console errors | Laptop | Pass |   |
| 7 | 2026-07-13 | calendar | Page loads, no console errors | Laptop | Pass |   |
| 8 | 2026-07-13 | policies | Page loads, no console errors | Laptop | Pass |   |
| 9 | 2026-07-13 | visit | Page loads, no console errors | Laptop | Pass |   |
| 10 | 2026-07-13 | index | All links go to the right page | Laptop | Pass |   |
| 11 | 2026-07-13 | classes | All links go to the right page | Laptop | Pass |   |
| 12 | 2026-07-13 | class | All links go to the right page | Laptop | Pass |   |
| 13 | 2026-07-13 | register | All links go to the right page | Laptop | Pass |   |
| 14 | 2026-07-13 | confirmation | All links go to the right page | Laptop | Pass |   |
| 15 | 2026-07-13 | tuition | All links go to the right page | Laptop | Pass |   |
| 16 | 2026-07-13 | calendar | All links go to the right page | Laptop | Pass |   |
| 17 | 2026-07-13 | policies | All links go to the right page | Laptop | Pass |   |
| 18 | 2026-07-13 | visit | All links go to the right page | Laptop | Pass |   |
| 19 | 2026-07-13 | index | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 20 | 2026-07-13 | classes | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 21 | 2026-07-13 | class | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 22 | 2026-07-13 | register | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 23 | 2026-07-13 | confirmation | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 24 | 2026-07-13 | tuition | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 25 | 2026-07-13 | calendar | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 26 | 2026-07-13 | policies | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 27 | 2026-07-13 | visit | Page loads, layout holds at 390 px wide | Pixel 8 | Pass |   |
| 28 | 2026-07-13 | class | Dates match Turnstone Admin | Laptop | Fail | F-01 |
| 29 | 2026-07-13 | class | Full class offers the waitlist | Laptop | Fail | F-02 |
| 30 | 2026-07-13 | class | Price and studio fee match Admin (24 classes) | Laptop | Pass |   |
| 31 | 2026-07-13 | classes | Filter by craft | Laptop | Pass |   |
| 32 | 2026-07-13 | classes | Filter by day | Laptop | Pass |   |
| 33 | 2026-07-13 | classes | Filter by age | Laptop | Fail | F-03 |
| 34 | 2026-07-14 | register | Price cases P1 to P6 | Laptop | Fail | F-04 |
| 35 | 2026-07-14 | register | Add and remove students | Laptop | Pass |   |
| 36 | 2026-07-14 | register | Award per student | Laptop | Fail | F-05 |
| 37 | 2026-07-14 | register | Single click on Submit | Laptop | Pass |   |
| 38 | 2026-07-14 | register | Double click, and retry after timeout | Laptop | Fail | F-06 |
| 39 | 2026-07-14 | register | Tap into fields | iPhone 14 | Fail | F-07 |
| 40 | 2026-07-14 | register | Tap into fields | Pixel 8 | Pass |   |
| 41 | 2026-07-14 | register | Names: plain, apostrophe | Laptop | Fail | F-08 |
| 42 | 2026-07-14 | register | Age check on start date | Laptop | Pass |   |
| 43 | 2026-07-15 | classes | Seats match Admin after an overnight change | Laptop | Fail | F-09 |
| 44 | 2026-07-15 | register | Registration fee | Laptop | Fail | F-10 |
| 45 | 2026-07-15 | register | Registration fee | Pixel 8 | Pass |   |
| 46 | 2026-07-15 | class | Ages match description (24 classes) | Pixel 8 | Fail | F-11 |
| 47 | 2026-07-15 | (email) | Confirmation email | Pixel 8 | Fail | F-12 |
| 48 | 2026-07-15 | register | Links in the error box | Laptop | Fail | F-13 |
| 49 | 2026-07-16 | class | Pop-up opens and closes | Laptop | Fail | F-14 |
| 50 | 2026-07-16 | policies | Text matches the copy deck | Laptop | Not run | No copy deck supplied |
| 51 | 2026-07-16 | tuition | Text matches the copy deck | Laptop | Not run | No copy deck supplied |
| 52 | 2026-07-16 | register | Early discount after the deadline | Laptop | Not run | Ran out of time |

## REG-04\_Tuition-and-Fees-Policy\_2026-27.docx

[Open the file](inputs/REG-04_Tuition-and-Fees-Policy_2026-27.docx) · Word document, 38 KB

Policy REG-04, revision 7. Owner: Sandra OBrien, Registrar. In force from June 1, 2026 and replaces revision 6.

#### 1. Terms used here

1.1 An enrollment is one student in one class. A student in two classes has two enrollments.

1.2 A household is everyone entered on one registration form.

1.3 List tuition is the tuition shown in the class catalog before anything is taken off.

#### 2. What a household pays

2.1 For each enrollment: tuition and a studio fee.

2.2 For each household, once a term: a registration fee of \$18.00. It was \$15.00 under revision 6.

2.3 The registration fee is waived when any student on the form holds Award B or Award C.

2.4 Nothing in this policy reduces a studio fee.

#### 3. Early registration

3.1 Tuition is reduced by 10% on registrations received by 11:59 p.m. Central on the early registration date. For fall 2026 that is Friday, August 14.

3.2 The date we receive the registration decides this, not the date it is paid.

#### 4. Household discount

4.1 Tuition is reduced by 15% on every enrollment in a household after the first.

4.2 The first enrollment is the one with the highest list tuition, whatever order the classes were entered in. If two are equal, either may be treated as the first.

4.3 Enrollments with an award are counted when deciding which is first.

#### 5. Tuition assistance

5.1 Awards belong to a student, not a household, and apply to all of that student's enrollments in the term.

| Award | Off tuition | Typical household income                    |
|-------|-------------|---------------------------------------------|
| A     | 25%         | Up to 300% of the federal poverty guideline |
| B     | 50%         | Up to 200%                                  |
| C     | 75%         | Up to 130%                                  |

5.2 An award and the household discount are not used on the same enrollment. The student gets whichever takes more off.

#### 6. Order and rounding

6.1 Take off the household discount or the award first. Take the early registration discount off what is left.

6.2 Round the tuition for each enrollment once, at the end, to the nearest cent. Half a cent goes up.

#### 7. Payment

7.1 Payment by card is due when the household registers.

7.2 A household may be invoiced instead. It does not have to give a reason. The invoice is due in 10 days and the seats are held until then.

7.3 The Registrar decides how the invoice option is offered.

7.4 Unpaid invoices are followed up by the Registrar's office. Seats are released on the 15th day.

#### 8. Withdrawals and refunds

8.1 Seven days or more before the first meeting: tuition and studio fees are refunded in full.

8.2 After that and before the second meeting: half of tuition.

8.3 After the second meeting there is no refund, except that the Registrar may make an exception for illness or a move.

8.4 The registration fee is not refunded unless the school cancels the class.

#### 9. Ages

9.1 A student must be within the stated ages on the first day of class. The school's insurer does not allow exceptions in the Clay Studio, Bench Room, Forge or Jewelry Studio.

#### 10. Changes in revision 7

Registration fee raised from \$15.00 to \$18.00 (2.2). Highest-tuition rule added (4.2). Awards and household discount no longer added together (5.2). Order and rounding written down (6).

## card-frame\_Turnstone-reply.eml

[Open the file](inputs/card-frame_Turnstone-reply.eml) · email, 1 KB

```
From: Nathan Shaw <nshaw@turnstone.example>
To: Lorraine Chapman <lchapman@stonearchcraft.org>
Date: Fri, 17 Jul 2026 15:42:10 -0500
Subject: RE: Case 58813 - keyboard users stuck in card frame

Hi Lorraine,

Thanks for sending over Hiroshi's write-up. We can reproduce it. In frame 5.1.3 the Tab key cycles through the three card fields and never hands focus back to your page. It affects every school using the hosted frame.

It is fixed in 5.2, which is in our release for Thursday, August 20. I asked about bringing it forward and the answer is no: the frame is in a card-security review until then, and we can't ship to one tenant early. You won't need to change anything on your side, the /frame/5 address picks it up.

In the meantime a couple of schools have put tabindex="-1" on the iframe. That stops people tabbing into it, so nobody gets stuck. Anyone who needs to can phone your office with their card.

Sorry I don't have a better date for you.

Nathan Shaw
Support lead, Turnstone Registration

> From: Lorraine Chapman
> Sent: Friday, July 17, 2026 11:05 AM
> Nathan, our accessibility reviewer got stuck in the card box using only
> a keyboard. Can you take a look? We open on August 3.
> Lorraine
```

## fall-registration-rc2.zip

[Open the file](inputs/fall-registration-rc2.zip) · ZIP archive, 31 KB

```
fall-registration-rc2/.htaccess  (359 bytes)
fall-registration-rc2/README.txt  (1,716 bytes)
fall-registration-rc2/calendar.html  (2,802 bytes)
fall-registration-rc2/class.html  (3,322 bytes)
fall-registration-rc2/classes.html  (3,197 bytes)
fall-registration-rc2/confirmation.html  (2,397 bytes)
fall-registration-rc2/index.html  (3,389 bytes)
fall-registration-rc2/policies.html  (3,339 bytes)
fall-registration-rc2/register.html  (5,593 bytes)
fall-registration-rc2/tuition.html  (4,098 bytes)
fall-registration-rc2/visit.html  (3,030 bytes)
fall-registration-rc2/assets/img/hero.svg  (512 bytes)
fall-registration-rc2/assets/img/logo.svg  (467 bytes)
fall-registration-rc2/assets/img/tile-clay.svg  (430 bytes)
fall-registration-rc2/assets/img/tile-fiber.svg  (2,440 bytes)
fall-registration-rc2/assets/img/tile-wood.svg  (358 bytes)
fall-registration-rc2/assets/data/classes.js  (9,600 bytes)
fall-registration-rc2/assets/css/site.css  (6,565 bytes)
fall-registration-rc2/assets/css/tokens.css  (547 bytes)
fall-registration-rc2/assets/js/api.js  (1,698 bytes)
fall-registration-rc2/assets/js/calendar.js  (261 bytes)
fall-registration-rc2/assets/js/catalog.js  (1,574 bytes)
fall-registration-rc2/assets/js/class.js  (1,290 bytes)
fall-registration-rc2/assets/js/config.js  (893 bytes)
fall-registration-rc2/assets/js/confirmation.js  (963 bytes)
fall-registration-rc2/assets/js/dates.js  (1,207 bytes)
fall-registration-rc2/assets/js/pricing.js  (1,025 bytes)
fall-registration-rc2/assets/js/register.js  (6,577 bytes)
fall-registration-rc2/assets/js/site.js  (300 bytes)
fall-registration-rc2/vendor/payframe.html  (1,251 bytes)
```

## opening-week\_Sandra.eml

[Open the file](inputs/opening-week_Sandra.eml) · email, 1 KB

```
From: Sandra OBrien <sobrien@stonearchcraft.org>
To: Lorraine Chapman <lchapman@stonearchcraft.org>
Cc: Madison Aguilar <maguilar@stonearchcraft.org>, Terry Rojas <trojas@stonearchcraft.org>
Date: Mon, 20 Jul 2026 08:51:33 -0500
Subject: Opening week for fall

Morning Lorraine,

Where we are for opening week, since you asked.

August 3 at 10 is in the newsletter that went to 3,100 homes and in both neighborhood papers. I would not want to move it. Last fall 212 households registered on the first day and about 640 by the end of the early discount.

Phones: Madison and Terry are on, two lines. Last fall we had 240 calls on day one and people waited 25 minutes at the worst of it. Please nothing that sends more people to the phone. We also can't take card numbers over the phone any more, the auditors stopped that in April. People can still pay at the front desk.

Invoices: we did 22 last fall, all for households that asked. Turnstone sends them, but nobody chases them except us, and five went past due. If those numbers went up a lot Madison would feel it. It is my call under the policy and I'm happy to talk about it, I just don't want to be surprised.

I'm in every day until Thursday the 30th, then back Monday the 3rd. I can get into Turnstone Admin any time before that if something needs changing.

Sandra
```

## turnstone-api-v3.8-integration-notes.md

[Open the file](inputs/turnstone-api-v3.8-integration-notes.md) · text, 3 KB

# Turnstone Registration API v3.8: integration notes

Tenant: `stonearch`. Issued by Turnstone Registration, Inc., 2 June 2026. Account owner on file: Sandra OBrien, Registrar.

## 1. Create a registration

`POST /v3/tenants/stonearch/registrations`

| Header | Required | Notes |
|---|---|---|
| `Content-Type` | yes | `application/json; charset=utf-8` |
| `Idempotency-Key` | yes | 8 to 64 characters, chosen by the caller. See section 3. |

### Body

| Field | Type | Notes |
|---|---|---|
| `term` | string | `2026-FA` |
| `contact.legal_name` | string | 1 to 100 characters, any Unicode. Stored and printed as sent. |
| `contact.email` | string | Confirmation goes here. |
| `contact.phone` | string | 10 digits or more; punctuation ignored. |
| `students[].legal_name` | string | 1 to 100 characters, any Unicode. Stored and printed as sent. |
| `students[].date_of_birth` | date | `YYYY-MM-DD` |
| `students[].award` | string or null | `A`, `B`, `C` or null. Checked against the award on file. |
| `students[].classes[]` | array | One or two class codes. |
| `quoted_total_cents` | integer | What the page showed the household. See section 2. |
| `payment.method` | string | `card` or `invoice` |
| `payment.card_token` | string | Required for `card`. Leave out for `invoice`. |

Seats are taken when the registration is created, whichever payment method is used. For `invoice`, Turnstone emails the invoice to the contact within a few minutes. Your tenant's due date is 10 days from receipt.

## 2. Price check

Turnstone works out the total from your school's published policy and compares it with `quoted_total_cents`. If they differ by even one cent, the call fails with `409 price_mismatch` and nothing is created.

- Arithmetic is in whole cents, rounded once for each enrollment, half a cent up.
- The early registration discount depends on the time Turnstone receives the call. For 2026-FA the last qualifying second is `2026-08-14T23:59:59-05:00`.

## 3. Repeats

A key identifies one registration for 24 hours.

- Same key, same body: you get the original reply and nothing new is created.
- Same key, different body: `422 idempotency_key_reused`.
- New key: always treated as a new registration, even if the body is identical.

If a call times out, the registration may or may not exist.

## 4. Errors

| Status | Code | Meaning |
|---|---|---|
| 409 | `price_mismatch` | See section 2. The correct total is in `expected_total_cents`. |
| 409 | `class_full` | No seats left. `class` gives the code. |
| 422 | `age_out_of_range` | Age on the first class day is outside `age_min` to `age_max` in the class record. |
| 422 | `card_token_missing` | `card` sent without a token. |
| 422 | `idempotency_key_reused` | See section 3. |
| 503 | `unavailable` | Try again. |

## 5. Catalog export

Runs nightly at 2:15 a.m. Central and replaces `assets/data/classes.js` on your web server. All values are strings. Class records are kept under **Admin > Classes**. The account owner can also press **Export now**.

## 6. Hosted card frame

Loaded from `https://pay.turnstone.example/frame/5`. Current version 5.1.3. The frame posts `{type: "turnstone.token", token}` to the parent page once the card details are complete. The contents of the frame cannot be styled or scripted by the parent page.

## 7. Messages

Confirmation, invoice and waitlist emails are sent by Turnstone. Wording is under **Admin > Messages**, which the account owner can edit.
