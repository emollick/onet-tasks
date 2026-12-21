# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FieldLine\_7.4.2\_Accessibility\_Conformance\_Report.docx

[Open the file](output/FieldLine_7.4.2_Accessibility_Conformance_Report.docx) · Word document, 49 KB

**WCAG Edition**

(Based on VPAT® Version 2.5Rev)

**Name of Product/Version:** FieldLine web application, version 7.4.2 (Institution plan)

**Report Date:** May 20, 2026

**Product Description:** Web application for monitoring and controlling center pivot and linear irrigation machines. It is used in a browser on computers and tablets.

**Contact Information:** Perrine Pivot & Irrigation Co., Twin Falls, Idaho. Phone 208-555-0142. Email [*accessibility@perrinepivot.com*](mailto:accessibility@perrinepivot.com)

#### Notes

**Parts covered:** Sign-in and verification; Dashboard; Field Map; Machine Control; Sector and Zone Editor; Schedules (Calendar and List views); Alarms; Water Use Reports, with PDF and CSV exports; Account and Users; Help Center, with articles and videos.

**Parts not covered:** FieldLine Vision (cameras), the FieldLine phone app, and any customer’s own single sign-on page.

**Result:** FieldLine 7.4.2 does not fully conform to WCAG 2.2 Level AA. Of the 55 Level A and AA criteria, it supports 29, partially supports 21 and does not support 3; 2 do not apply.

**The problems most likely to affect safety or keep someone from using the product:**

- The Start button cannot be used with a keyboard, screen reader, voice command or head pointer. Starting a machine through Schedules works for all of them (2.1.1).

- Single-letter shortcuts cannot be turned off. A voice user’s ordinary speech can put a machine on hold, which leaves the water running (2.1.4).

- Saying “Click Stop” does not stop the machine. “Click Halt machine” does (2.5.3).

- The captions on the electrical safety and chemigation videos contain errors that change safety instructions (1.2.2).

- The sign-out warning gives people only 15 seconds to respond (2.2.1).

**How levels were chosen:** “Does Not Support” is used where every instance we tested of what the criterion covers fails. “Partially Supports” is used where some parts meet the criterion and others do not. “What works” or “What helps” in the remarks describes another way to do the task or reduce the problem. It does not mean the criterion is met.

**Earlier report:** this report replaces the FieldLine 7.0 report dated March 14, 2025, which should not be used for version 7.4.2.

#### Evaluation Methods Used

All testing was done by Perrine staff. No outside laboratory took part. The results combine four rounds of work:

- **Full audit of version 7.2.0, October 2025,** against WCAG 2.1 Levels A and AA: automated scan (axe DevTools), then a manual check of each criterion on every screen, with Colour Contrast Analyser, PAC 2024 for PDF, NVDA 2025.3, JAWS 2025 and VoiceOver, in Chrome, Firefox and Safari on iPad.

- **Retest of the audit’s findings in version 7.4.1, April 13 to 17, 2026,** with NVDA in Chrome on Windows 11, some checks with JAWS, and Safari on iPad.

- **Six sessions with people with disabilities on version 7.4.2, May 4 to 7, 2026:** screen reader (NVDA; VoiceOver on iPad), keyboard only, voice (Dragon Professional 16), head pointer, and screen magnification (ZoomText).

- **Measurements of version 7.4.2, May 2026:** the criteria new in WCAG 2.2, contrast calculated from the product’s color values, and a check of every Help Center video.

**Limits:** version 7.4.2 has not had a full audit of its own. Where a result rests on an earlier version, the remarks say so; the release notes for later versions show no change that would alter it. No one who is deaf or hard of hearing, and no one who reported a cognitive or learning disability, took part in the sessions. We have not tested sign-in through single sign-on with assistive technology, or whether screen readers announce the sign-out warning.

#### Applicable Standards/Guidelines

This report covers the degree of conformance for the following accessibility standard/guidelines:

[TABLE]

Standards included in this report

#### Terms

The terms used in the Conformance Level information are defined as follows:

- **Supports:** The functionality of the product has at least one method that meets the criterion without known defects or meets with equivalent facilitation.

- **Partially Supports:** Some functionality of the product does not meet the criterion.

- **Does Not Support:** The majority of product functionality does not meet the criterion.

- **Not Applicable:** The criterion is not relevant to the product.

- **Not Evaluated:** The product has not been evaluated against the criterion. This can only be used in WCAG Level AAA criteria.

#### WCAG 2.x Report

Note: When reporting on conformance with the WCAG 2.x Success Criteria, they are scoped for full pages, complete processes, and accessibility-supported ways of using technology as documented in the WCAG 2.x Conformance Requirements.

##### Table 1: Success Criteria, Level A

Notes: 31 WCAG 2.2 criteria, plus 4.1.1 Parsing, which applies only to WCAG 2.0 and 2.1.

[TABLE]

Table 1: Success Criteria, Level A

##### Table 2: Success Criteria, Level AA

Notes: 24 WCAG 2.2 criteria.

[TABLE]

Table 2: Success Criteria, Level AA

##### Table 3: Success Criteria, Level AAA

Notes: Level AAA is not included in this report.

#### Legal Disclaimer (Perrine Pivot & Irrigation Co.)

This document describes FieldLine 7.4.2 on the report date. It is provided for information and is not a contract term.

“Voluntary Product Accessibility Template” and “VPAT” are registered service marks of the Information Technology Industry Council (ITI).

## FieldLine\_7.4.2\_Interim\_Access\_Guide.docx

[Open the file](output/FieldLine_7.4.2_Interim_Access_Guide.docx) · Word document, 42 KB

For the Coordinator of Disability Services and farm lab instructors, Thousand Springs State College. May 20, 2026. Covers the web version the College will use through December 18, 2026.

People who use a screen reader, a keyboard only, voice control or a head pointer **can start and stop a machine** in this version. They cannot use the Start button; they start it from Schedules, using the steps below. Where this guide says **Needs a person**, the product offers no way around the problem, and someone must help or prepare material in advance.

#### Three safety points for every instructor

- **Hold is not Stop.** Hold stops the machine but leaves the water running on one spot. Stop shuts the water off.

- **A single letter can hold a machine.** Outside a text field, H holds the machine last opened and A acknowledges the newest alarm. This cannot be turned off. With voice control, ordinary talk can set it off. If the Dashboard shows “Holding, wet” unexpectedly, open that machine and choose Stop.

- **Do not rely on captions for the panel safety and chemigation videos.** One caption says “do open the panel while it is energized”. The narrator says “do not”.

#### Start and stop a machine without the Start button

1.  Open **Schedules**, choose **List view**, then **New run**.

2.  Choose the machine, direction and speed. Check **Start immediately**. (To schedule a later run, leave it unchecked and set the start time.)

3.  Choose **Review**. Make sure the field is clear, check **Area is clear**, then choose **Submit run**. A page headed “Run submitted” opens.

4.  Open the **Dashboard** and read the **State** column. It should say “Running, wet” in about a minute.

5.  **To stop:** open the machine’s page and choose **Stop**. By voice, say **“Click Halt machine”**; “Click Stop” does not work. Then check that State says “Stopped”. This took about 40 seconds in our test.

People using each of the four methods above completed the start steps in our tests, on Windows computers. We have not tested the steps on iPad. The blind tester took 3 minutes 10 seconds, so allow extra time in graded work, and accept this route in place of the Start button.

#### Before classes begin on August 24

- **Disability Services:** arrange an interpreter, or have someone who can hear the narration write a correct transcript, for “Electrical safety at the pivot panel” (V-02) and “Chemigation and backflow checks” (V-06). Both are assigned viewing. Have “Tower alignment” (V-09) described in writing for blind students.

- **The College’s FieldLine administrator:** ask Perrine Support (208-555-0137) to set the idle limit to 60 minutes, the longest allowed. It is 20 now. People will still get only 15 seconds’ warning. With a longer limit, sign out of shared computers after each lab.

- **Instructors:** agree how everyone will confirm that the field is clear. Try the steps above with a student’s Operator sign-in, and try College single sign-on with NVDA and Dragon. We tested only with FieldLine accounts and did not record which role was used.

#### What will be difficult, and what to do instead

##### Blind people and others who use a screen reader (NVDA)

| **Difficult or impossible**                                                      | **What to do**                                                                                                                                                                                                        |
|----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Start button** does nothing.                                                   | Use the start steps above. The Dashboard and Field Map read well with NVDA.                                                                                                                                           |
| **Stop and Hold** give no spoken confirmation.                                   | Check State on the Dashboard. NVDA calls Stop “Halt machine” and the machine number.                                                                                                                                  |
| **Schedules, Calendar view** reads only as “clickable”.                          | Choose List view. Each run is read with its machine and start time.                                                                                                                                                   |
| **Zone Editor:** Edit zone opens a dialog, but NVDA stays on the page behind.    | After choosing Edit zone, press Ctrl+End, then Shift+Tab. You land in the dialog.                                                                                                                                     |
| **PDF water report:** charts have no description; the table has no column names. | Use the table on the Water Reports screen, or export the CSV. **Needs a person:** someone must describe the system pressure chart. Send the CSV with the PDF to any reader who uses a screen reader.                  |
| **Videos:** some show things that are not spoken.                                | “Reading the panel display” and “Setting up zones” have full transcripts under the player. The articles for “Replacing a nozzle” and “Cleaning the sand trap” give every step. **Needs a person:** “Tower alignment”. |
| **In Spanish,** text is read with an English voice.                              | Choose a Spanish voice in NVDA menu, Settings, Speech. Switch back for Help articles, which are in English. On iPad we have no tested solution; use a lab computer.                                                   |

Blind people and others who use a screen reader (NVDA)

##### People who work by voice (Dragon)

| **Difficult or impossible**                                     | **What to do**                                                                                                                                                                                                                                                                                                                |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Ordinary speech** can hold a machine or acknowledge an alarm. | Put Dragon in **Command Mode** before opening FieldLine. This stopped the problem when we tried it; normal dictation mode did not. Switch to dictation only while the cursor is in a text field (not tested). Turn the microphone off before talking to anyone. The instructor should watch the Dashboard for “Holding, wet”. |
| **“Click Start” and “Click Stop”** do nothing.                  | Use the start steps above. Say “Click Halt machine” to stop. **Never say “press H” to stop;** that is Hold.                                                                                                                                                                                                                   |

People who work by voice (Dragon)

##### People who use a keyboard without a mouse

| **Difficult or impossible**                                                   | **What to do**                                                                                   |
|-------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| **Start button** does nothing.                                                | Use the start steps above. Stop and Hold work with Enter.                                        |
| **The outline showing your place** is very pale.                              | Turn on a Windows contrast theme: Left Alt+Left Shift+Print Screen.                              |
| **End gun angle fields** hide behind the bar with the Start and Stop buttons. | Press Page Down before typing.                                                                   |
| **Alarms:** going back up the list, your place can slip under the red banner. | Move down the list with Tab, or scroll up to bring it into view (not tested).                    |
| **Zone Editor:** Edit zone opens a dialog, but Tab stays on the page behind.  | Keep pressing Tab to the end of the page; the dialog comes next. It took 31 presses in one test. |

People who use a keyboard without a mouse

##### People who use a head pointer, or cannot hold, drag or aim easily

| **Difficult or impossible**                                                                           | **What to do**                                                                                                               |
|-------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Start button** needs a three-second hold.                                                           | Use the start steps above. Stop and Hold are large and take one click.                                                       |
| **Alarm buttons and map zoom buttons** are tiny and close together.                                   | Click the alarm’s name; its own page has a wide Acknowledge button. On the map, type the machine number in Search.           |
| **Changing zone order** needs dragging.                                                               | Click the grip beside the zone, then press Alt and Up or Down on the on-screen keyboard. Type sector angles in their fields. |
| **The sign-out warning** lasts 15 seconds, too short for our head pointer tester to reach its button. | Click an empty part of the page at once instead of aiming for the button (not tested). Save after each change.               |

People who use a head pointer, or cannot hold, drag or aim easily

##### People with low vision or color blindness

| **Difficult or impossible**                                      | **What to do**                                                                                                                                                                               |
|------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Map rings** show running or stopped by color alone.            | Read State on the Dashboard.                                                                                                                                                                 |
| **Gray text, field edges and some labels** are too pale.         | Turn on a Windows contrast theme: Left Alt+Left Shift+Print Screen, or Settings, Accessibility, Contrast themes. It does not change the map rings. We have not tested an equivalent on iPad. |
| **The pop-up card on the map** vanishes when you move toward it. | Open the machine’s own page for its pressure, last report and end gun settings.                                                                                                              |

People with low vision or color blindness

##### People who are deaf or hard of hearing

| **Difficult or impossible**                                                                                           | **What to do**                                                                                                                                                             |
|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Panel safety and chemigation videos** have wrong captions and no transcript; the articles are only short summaries. | **Needs a person:** an interpreter, or a correct transcript made by the College in advance. The other narrated videos have corrected captions. Three videos have no sound. |

People who are deaf or hard of hearing

##### People who need more time, or are affected by flashing, memory or reading difficulties

| **Difficult or impossible**                                                                                       | **What to do**                                                                                                                                                                                                                         |
|-------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sign-out** comes after 20 minutes idle, with 15 seconds’ warning. Unsaved work is lost.                         | Save after each change. Any key or click during the warning keeps you signed in. Press Tab or click an empty part of the page, not a letter. Ask for the 60-minute limit. We have not tested whether screen readers speak the warning. |
| **A red banner on the Alarms list** flashes twice a second during a critical alarm. Acknowledge does not stop it. | Stay off the Alarms list while it flashes. **Needs a person:** someone else opens the alarm’s own page, which has no banner. The Dashboard does not have it either. Warn anyone sensitive to flashing.                                 |
| **Service request form** asks twice for the serial and phone numbers.                                             | Write both down before starting.                                                                                                                                                                                                       |

People who need more time, or are affected by flashing, memory or reading difficulties

##### Visitors using FieldLine accounts

| **Difficult or impossible**                                                                    | **What to do**                                                                                                                                                                                       |
|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **A six-digit code** is needed at every sign-in, typed one digit per box. It cannot be pasted. | **Needs a person** for anyone who cannot copy the code: a helper reads it out or types it, or staff show FieldLine from their own sign-in. People using College single sign-on do not see this step. |

Visitors using FieldLine accounts

#### Older advice that does not work, and where to get help

You may hear advice written for earlier versions, including from our Support desk. In 7.4.2, Support **cannot** start or stop a machine for you, shortcuts **cannot** be turned off in Preferences, and the PDF does **not** give a blind person the chart. The phone app is not part of your order.

**Help with using FieldLine or the idle limit:** Perrine Support, 208-555-0137, 5 a.m. to 10 p.m. **Accessibility questions:** 208-555-0142 or [*accessibility@perrinepivot.com*](mailto:accessibility@perrinepivot.com)

**What this rests on:** tests of version 7.4.2 in May 2026 with six people who are blind, have low vision, or use a keyboard only, voice or a head pointer. No one who is deaf or has a cognitive disability took part, so ask those students early what works for them.
