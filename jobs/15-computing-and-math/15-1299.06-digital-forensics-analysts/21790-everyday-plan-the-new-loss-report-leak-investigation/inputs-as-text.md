# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EthicsLine\_EL-26-0093.pdf

[Open the file](inputs/EthicsLine_EL-26-0093.pdf) · PDF, 3 KB

```
EL-26-0093   Confidential. Do not attempt to identify the reporter.
Page 1
EthicsLine Report
Estrella Mutual Insurance Company
Report no.
EL-26-0093
Received
Thursday, April 9, 2026, 7:42 p.m. MST
Channel
Web form
Reporter
Anonymous. States current employee. Declined call-back; will check portal
messages.
Category
Theft / misuse of company information
Location
Phoenix home office, 3rd floor
People named
"Jeremy in intake" (no last name given)
Routed to
General Counsel; Director, Special Investigations
Status
New. Portal question not yet sent.
Report text (as entered)
somebody in claims is selling our new injuries to that clinic on mcdowell, sierra vida. its jeremy in intake.
he prints the new loss list in the morning before most people are here and it goes out with him. a guy
waits in the garage, silver truck. i saw him at the copier on 3 before 7 more than once. people are
saying he gets paid per name. claimants are getting calls and its going to come back on all of us.
Follow-up questions on the form
How do you know this?
saw the copier part myself. the truck i saw one time. the money is what people say
When did it happen?
since around february. last time i saw him at the copier was end of march i think
Who else knows?
a couple people in claims. nobody wants to say it
Have you told a supervisor?
no. bobby is friends with everyone and it would get around
Do you have documents or photos?
no
```

## IT\_Evidence\_Sources\_and\_Retention.xlsx

[Open the file](inputs/IT_Evidence_Sources_and_Retention.xlsx) · Excel workbook, 8 KB

**Sheet: Sources**

| Evidence sources and how long we keep them |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| T. Henderson, IT Security. Current as of 4/14/2026, a.m. Where a retention is in days, the purge runs nightly at 11:59 p.m. and takes whatever has reached that age (a 30-day source drops 3/15 records tonight). |   |   |   |   |   |   |
| Ref | Source | What is in it | Where | Retention | Time zone | Getting it / remarks |
| S1 | ClaimTrack user activity log | Every claim open, search, print and report run, by user and workstation | Hosted by ClaimTrack | 13 months | Local (MST) | Admin screen gives counts only. Full export is a vendor support request from me, about 3 business days. |
| S2 | Microsoft 365 unified audit log | SharePoint file open/download/share, inbox rule changes, sign-ins with IP, mailbox access | Microsoft 365 E3 | 180 days | UTC | Self-service in Purview. Same day. |
| S3 | Exchange message trace | Sender, recipient, subject, time and size for all mail in or out. No content. | Microsoft 365 E3 | 90 days | UTC | Anything older than 10 days comes as a queued CSV, usually overnight. No journaling since the 2023 migration. |
| S4 | Mailboxes | Content, inbox rules, forwarding | Microsoft 365 E3 | Live mail: no auto-delete. Deleted and purged items: 14 days | UTC | Litigation hold is silent to the user. Covers Recoverable Items once on. |
| S5 | Teams chats | 1:1 and group chat content | Microsoft 365 E3 | 45 days | UTC | Hold on the mailbox stops the purge. Silent. |
| S6 | PaperCut print log | User, time, printer, document name, pages for jobs sent from a computer | Print server PHX-PRT01 | 60 days | Local (MST) | I can stop the purge job or copy the database. Walk-up copies and scans are not in it (see S7). |
| S7 | 3rd floor copier job log (MFP-3-02) | Walk-up copy, scan-to-email, fax, held-print release; PIN user, time, pages, scan destination | On the device | Last 5,000 jobs; right now goes back to about 2/24 | Local (MST) | Export from admin console, 20 min at the machine. Drive is encrypted, an image is no use off the device. LEASE RETURN FRIDAY 4/24. We may keep the drive for \$275 if the lessor is told by 4/17. |
| S8 | Zscaler web log | URL, category, bytes up/down, user. No page content. | Zscaler cloud | 90 days | UTC | Personal webmail and file sharing sites are allowed, logged, not decrypted. |
| S9 | CrowdStrike Falcon endpoint telemetry | Processes, file writes, removable media, network connections on company computers | CrowdStrike cloud | 30 days | UTC | I can export by host. Same day. |
| S10 | VPN sessions | User, source IP, start and end | Firewall syslog | 120 days | UTC | Same day. |
| S11 | Badge log | Door, badge, time. Suite and 3rd floor doors. No badge-out. | LenelS2, Facilities | 12 months | Local (MST) | I have read access, Facilities need not be asked. |
| S12 | 3rd floor cameras (copy room door, elevator lobby) | Video, no audio | Our recorder, IT closet | 30 days | Local, clock runs 4 min fast | Export by clip. I can lock a date range. |
| S13 | Ground floor lobby and garage cameras | Video, no audio | Building landlord | 14 days | Local (MST) | Not ours. Landlord acts on a letter from our Legal, usually same day. They will lock footage first and release it later. |
| S14 | Phone system call records | Number, extension, time, length. Desk and softphone. No recordings outside the claims queue. | RingCentral | 12 months | UTC | Same day. |
| S15 | SharePoint, Claims Ops &gt; Daily Reports | The New Loss Report files as sent | Microsoft 365 E3 | Kept | UTC | Back to 2021. |
| No preservation is in place on any of these as of this morning. |   |   |   |   |   |   |
| I can do all of these myself except S13 (landlord) and the S1 vendor export. My two admins are not in the loop and do not need to be. |   |   |   |   |   |   |
| Anything put through the normal change queue shows up on the Tuesday/Friday IT change notice, which goes to all supervisors, Bobby included. Send requests to me directly. |   |   |   |   |   |   |
| Remote collection: our Falcon license lets me pull named files and registry hives from a computer that is online without the user seeing anything. It will not do a full disk image. |   |   |   |   |   |   |

## RE\_PRIVILEGED\_New\_Loss\_Report.eml

[Open the file](inputs/RE_PRIVILEGED_New_Loss_Report.eml) · email, 4 KB

```
From: Carolyn Ramos <cramos@estrellamutualins.com>
To: Gloria Romero <gromero@estrellamutualins.com>
Cc: Lorraine Gilbert <lgilbert@estrellamutualins.com>
Date: Tue, 14 Apr 2026 11:06:22 -0700
Subject: RE: PRIVILEGED - New Loss Report / Sierra Vida

Gloria,

Thank you for opening this today. The work is at my direction and in anticipation of litigation, so mark the plan and everything after it "Privileged & Confidential - Prepared at the Direction of Counsel."

What I need from the plan:

1. Silent holds on logs and mail can go out as soon as you are ready. Anything that touches a person's computer waits for signatures. Lorraine and I are both free Wednesday at 2:00 to sign.

2. People who know: you, me, Lorraine, Mei, Jack, Tyrone. That is the whole list. Please keep it there.

3. The people to look at are the three employees who get the report. I do not want this built around Jeremy because an anonymous note says so. I also want the triage vendor and an outside break-in treated as real possibilities until something rules them out.

4. Your own SIU mailbox gets the report. Tyrone checks that one and reports to me, not to you.

5. Nightingale Ridge: our contract lets us ask for access records and a written statement on 10 business days' notice, and the notice comes from me. Tell me when in the sequence you want it sent and what to ask for. They should not hear about this before we have our own records locked down.

6. I will write to the landlord about the lobby cameras. Give me the dates and I will send it the same day.

7. No pretext calls to the clinic and no contact with it at all. Public records on it are fine.

8. No interviews of the three before I have the readout. Claimant call-backs by Jack are fine as long as he asks what they were told and does not say why.

9. If it looks like claimant data really did get out, the notice question is mine, but the clock matters, so build in the point where you tell me yes or no.

The readout: I have the Audit Committee Thursday, May 14. By end of day Friday, May 8 I need to be able to say whether the list is leaving through one of our people, the vendor, or someone who got into our systems, and how sure we are. I do not need a finished case by then. No outside spend before that date, other than the $275 for the copier drive, which is approved.

Carolyn


-----Original Message-----
From: Lorraine Gilbert <lgilbert@estrellamutualins.com>
Sent: Tuesday, April 14, 2026 9:48 AM
To: Gloria Romero <gromero@estrellamutualins.com>; Carolyn Ramos <cramos@estrellamutualins.com>
Subject: RE: PRIVILEGED - New Loss Report / Sierra Vida

Here is what you asked for. I have left pay and personal matters out.

Jeremy Nunez, Intake Specialist II. Hired June 2022. Monday to Friday 7:00 to 3:30, on site every day, desk 3-114. PTO March 9 through 13, nothing else since January. No company laptop or phone.

Bobby Mendoza, Claims Supervisor, Lost Time. Hired 2016. 8:00 to 5:00. On site Tuesday, Wednesday, Thursday; home Monday and Friday. Takes his laptop home. No PTO since January. Nine direct reports, Jeremy is not one of them.

Kyle Ryan, Medical Management Coordinator. Hired October 2024. 8:00 to 4:30. On site Monday, Wednesday, Friday; home Tuesday and Thursday. Takes his laptop home. Approved PTO April 27 through May 1.

None of the three has any discipline on file. All three signed the annual acceptable use acknowledgment this January, which says company systems and devices can be monitored, copied and searched. Jeremy and Kyle also have signed personal phone agreements (company apps only).

If you need me in the building one evening, I can do any night this week except Thursday.

Lorraine
```

## SEC-07\_Internal\_Digital\_Investigations.pdf

[Open the file](inputs/SEC-07_Internal_Digital_Investigations.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SEC-07 v3.1   Internal use
Page 1
SEC-07 Internal Digital Investigations
Estrella Mutual Insurance Company. Corporate Standard.
Owner: General Counsel. Version 3.1, effective August 18, 2025. Replaces 3.0 (2023).
1. Purpose and reach
This standard covers any investigation in which the Special Investigations Unit (SIU) examines
company systems, devices or records because of suspected misconduct by an employee, temp,
vendor or outsider. It applies to every company system and to company data on personal devices.
2. Who approves
2.1 Every investigation has a written plan on SIU Form 12 before any device is imaged, collected from
or examined.
2.2 The plan is approved by the Director, SIU and the General Counsel. If any collection will be done
without the employee's knowledge, the Director, Human Resources also signs.
2.3 Preservation that does not touch a person's device (log holds, litigation holds, video locks) may
start on the Director's or General Counsel's word and must be requested within one business day of the
case being opened.
2.4 Adding a person, a personal device or a new type of data to an approved plan needs an
amendment initialed by the General Counsel.
3. Need to know
3.1 The plan lists by name everyone who knows about the case. Names are added only by the General
Counsel or the Director, SIU.
3.2 Requests to people who hold evidence say what to keep and for which dates. They do not give the
allegation or the reason.
3.3 Nobody tries to work out who made an EthicsLine report. Examiners who come across the answer
record nothing and tell the General Counsel.
4. Company computers and phones
4.1 Company devices may be imaged and searched. Employees acknowledge this every January.
4.2 Covert imaging is done after 7:00 p.m. or on a weekend, on company premises, with two people
present: the examiner and one other person from the need-to-know list.
4.3 Company devices are not collected covertly from an employee's home or vehicle.
4.4 Images are write-blocked where the hardware allows, hashed SHA-256 at acquisition and again
after copying, and kept as one sealed master and one working copy. Work is done on the working copy
only.
4.5 Every item, including log exports, gets a Form 9 custody record from first handling.
5. Personal devices and accounts
5.1 On an enrolled personal phone the company may reach only its own managed apps and the data in
them. Anything else on the phone needs the owner's written consent, obtained by HR with the General
Counsel's approval, or legal process.
5.2 Personal email, messaging and cloud accounts are not opened, even if a saved password or open
session is found on a company computer. Record that it exists, stop, and go to the General Counsel.

--- page 2 of 2 ---
SEC-07 v3.1   Internal use
Page 2
6. Live monitoring
Keystroke logging, screen capture, microphone or camera activation, and interception of messages as
they are sent are not used. Reviewing logs and stored records the company already keeps is not live
monitoring.
7. Interviews
7.1 Witnesses before subjects. Subject interviews come last, after records are secured and reviewed,
and only when the General Counsel releases them.
7.2 An SIU investigator leads with HR in the room. The examiner supports with exhibits and does not
question.
7.3 A company phone or laptop still with the subject is collected at the start of the interview.
8. Claimant and policyholder information
Examiners use the least claimant information that answers the question. Working papers identify
claimants by claim number. Claim lists do not leave SIU storage.
9. When to stop and call the General Counsel
Stop and call the same day if you find: signs that an outsider has been in a company account or
system; claimant data in the hands of someone outside the company who should not have it;
communications with a lawyer, whether the employee's or the company's; evidence of a crime
unrelated to the case; or any sign that a subject knows about the investigation. The General Counsel
alone decides on notice to claimants, regulators or law enforcement.
10. Keeping the file
Case files and evidence are kept seven years from closing, or longer if the General Counsel directs.
```

## SIU-26-0117\_Complaint\_Log.xlsx

[Open the file](inputs/SIU-26-0117_Complaint_Log.xlsx) · Excel workbook, 11 KB

**Sheet: Complaints**

| SIU-26-0117  Claimant solicitation complaints |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Compiled by J. Ford, SIU, from adjuster notes and call-backs. Last updated 4/14/2026. All times Phoenix local. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Claim no. | Claimant | Policyholder | Claimant city | Injury reported (FNOL) | On New Loss Report dated | First solicitation call | Calling number | Caller gave name as | What caller knew | Notes |
| 1 | WC26-01184 | R.A. | Tolleson Cold Storage LLC | Avondale | 2026-02-02 10:20 | 2026-02-03 | 2026-02-04 13:05 | 602-555-0142 | "Dez from the injury help center" | Name, employer, low back, date of injury | Claimant hung up. Mentioned it to adjuster in passing 2/6. |
| 2 | WC26-01241 | M.C. | Papago Linen Service | Phoenix | 2026-02-05 14:45 | 2026-02-06 | 2026-02-09 10:40 | 602-555-0142 | "Dez", Sierra Vida Injury &amp; Rehab | Name, employer, knee, claim number | Offered free ride to the clinic. |
| 3 | WC26-01302 | J.T. | Agua Fria Framing Inc | Glendale | 2026-02-10 09:15 | 2026-02-11 | 2026-02-12 15:30 | 480-555-0177 | Sierra Vida Injury &amp; Rehab | Name, employer, shoulder, date of injury |   |
| 4 | WC26-01388 | L.O. | Encanto Foods Distribution | Phoenix | 2026-02-17 11:50 | 2026-02-18 | 2026-02-19 11:10 | 602-555-0142 | "Injury help center" | Name, employer, low back | Caller asked who he was treating with; did not know. |
| 5 | WC26-01411 | S.B. | Tolleson Cold Storage LLC | Tolleson | 2026-02-19 08:35 | 2026-02-20 | 2026-02-23 14:20 | 602-555-0142 | "Dez", Sierra Vida | Name, employer, wrist, claim number | Same employer as no. 1, different site. |
| 6 | WC26-01490 | D.V. | Seventh Avenue Auto Body | Phoenix | 2026-02-26 13:25 | 2026-02-27 | 2026-03-02 10:15 | 480-555-0177 | Sierra Vida Injury &amp; Rehab | Name, employer, neck, date of injury | Went to the clinic once. Bill from Sierra Vida rec'd 3/19, pended. |
| 7 | WC26-01543 | A.H. | Cactus Wren Landscape Co | Peoria | 2026-03-03 07:55 | 2026-03-04 | 2026-03-05 12:50 | 602-555-0142 | "Danny", injury help center | Name, employer, low back |   |
| 8 | WC26-01611 | P.G. | Maryvale Pallet &amp; Crate | Phoenix | 2026-03-10 10:05 | 2026-03-11 | 2026-03-12 11:35 | 623-555-0119 | Sierra Vida Injury &amp; Rehab | Name, employer, hand, claim number |   |
| 9 | WC26-01627 | T.W. | Kyrene Mechanical | Tempe | 2026-03-11 15:40 | 2026-03-12 | 2026-03-13 16:10 | 623-555-0119 | "Dez", Sierra Vida | Name, employer, shoulder, date of injury | Claimant asked how they got her number. Caller said "from your insurance." |
| 10 | WC26-01702 | E.M. | Encanto Foods Distribution | Laveen | 2026-03-18 09:30 | 2026-03-19 | 2026-03-20 13:45 | 602-555-0142 | Sierra Vida Injury &amp; Rehab | Name, employer, low back, claim number |   |
| 11 | WC26-01768 | C.R. | Superstition Roofing Supply | Mesa | 2026-03-24 10:12 | 2026-03-25 | 2026-03-27 14:10 | 480-555-0177 | "Dez", Sierra Vida | Name, employer, LEFT shoulder, date of injury | Injury is to the RIGHT shoulder. FNOL was keyed LT; corrected to RT in ClaimTrack 3/25 at 9:40 a.m. Caller said left. |
| 12 | WC26-01839 | F.N. | Grand Canal Plastics | Phoenix | 2026-03-31 08:20 | 2026-04-01 | 2026-04-02 10:55 | 602-555-0142 | "Injury help center" | Name, employer, knee | Caller asked what his weekly check was; did not know. |
| 13 | WC26-01860 | V.S. | Arcadia Senior Living | Phoenix | 2026-04-02 12:30 | 2026-04-03 | 2026-04-06 15:20 | 623-555-0119 | Sierra Vida Injury &amp; Rehab | Name, employer, low back, claim number | Call came to her husband's cell. That number was on the FNOL by mistake; changed to hers in ClaimTrack 4/3 at 2:15 p.m. |
| 14 | WC26-01907 | G.P. | Agua Fria Framing Inc | El Mirage | 2026-04-07 09:50 | 2026-04-08 | 2026-04-09 11:25 | 602-555-0142 | "Danny", Sierra Vida | Name, employer, ankle, date of injury | Called us angry 4/9. This is the one that got it referred. |
| These are only the claimants who told us. 431 new claims were set up 2/2 through 4/10. Nobody has asked the rest. JF |   |   |   |   |   |   |   |   |   |   |   |
| No. 6 is the only claimant known to have treated at Sierra Vida. Sierra Vida is not in our network and has no contract with us. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: ClaimTrack opens**

| Times each claim was opened in ClaimTrack before the first solicitation call |   |   |   |   |   |
|---|---|---|---|---|---|
| Quick count from the ClaimTrack admin screen, T. Henderson, 4/13/2026. Not an export. Counts only, no times or workstation. |   |   |   |   |   |
| No. | Claim no. | Nunez (jnunez) | Mendoza (bmendoza) | Ryan (kryan) | Other users (how many people) |
| 1 | WC26-01184 | 2 | 1 | 1 | 2 |
| 2 | WC26-01241 | 0 | 2 | 1 | 1 |
| 3 | WC26-01302 | 3 | 0 | 1 | 2 |
| 4 | WC26-01388 | 1 | 1 | 2 | 1 |
| 5 | WC26-01411 | 2 | 0 | 1 | 2 |
| 6 | WC26-01490 | 1 | 3 | 0 | 2 |
| 7 | WC26-01543 | 2 | 1 | 1 | 1 |
| 8 | WC26-01611 | 0 | 1 | 2 | 3 |
| 9 | WC26-01627 | 0 | 2 | 1 | 2 |
| 10 | WC26-01702 | 1 | 0 | 1 | 2 |
| 11 | WC26-01768 | 2 | 1 | 1 | 1 |
| 12 | WC26-01839 | 1 | 0 | 0 | 2 |
| 13 | WC26-01860 | 3 | 1 | 1 | 2 |
| 14 | WC26-01907 | 2 | 0 | 1 | 1 |
| "Other users" are mostly the assigned adjuster and the bill unit. No one person in that column shows up on more than 3 of the 14. |   |   |   |   |   |
| The triage vendor has no ClaimTrack login. |   |   |   |   |   |

**Sheet: New Loss Report**

| New Loss Report: who gets it |   |   |   |   |
|---|---|---|---|---|
| Distribution list NewLoss-Daily, membership as of 4/13/2026. T. Henderson. |   |   |   |   |
| Address | Who | Type | Added | Remarks |
| jnunez@estrellamutualins.com | Jeremy Nunez, Intake | Internal | 6/27/2022 | Also checks the report for errors each morning. |
| bmendoza@estrellamutualins.com | Bobby Mendoza, Claims Supervisor, Lost Time | Internal | Before 2020 |   |
| kryan@estrellamutualins.com | Kyle Ryan, Medical Management | Internal | 10/21/2024 |   |
| siu-referrals@estrellamutualins.com | SIU shared mailbox (Romero, Ford, Tucker) | Internal | 3/4/2021 | Nobody has opened these routinely since 2024. |
| mmtemp02@estrellamutualins.com | Temp, Medical Management | Internal | 11/3/2025 | Assignment ended and account disabled 2/27/2026. Mailbox purged 3/29/2026. Still listed. |
| newloss@nightingaleridgetriage.com | Nightingale Ridge Nurse Triage (vendor) | External | 9/8/2025 | Sent as an attachment, opportunistic TLS, no password on the file. |
| How it works: ClaimTrack builds an .xlsx at 6:15 a.m. each business day listing every claim set up the business day before, and emails it to the list. The file is never reissued when a claim is corrected later. |   |   |   |   |
| Columns: claim no., claimant name, claimant cell, policyholder, date of injury, body part, lost time Y/N, assigned adjuster. (Claimant cell added 1/12/2026 at Medical Management's request.) |   |   |   |   |
| A copy also goes to SharePoint, Claims Ops &gt; Daily Reports. All 62 members of the Claims Ops site can open it. |   |   |   |   |
| Report was delivered to every address above on all 14 report dates (mmtemp02 only through 2/27). |   |   |   |   |

## SIU\_Form\_12\_Investigation\_Plan.docx

[Open the file](inputs/SIU_Form_12_Investigation_Plan.docx) · Word document, 39 KB

*Gray text is guidance. Delete it. Add rows as needed. Add the privilege legend if counsel has directed the work.*

| **Case no.**           |     |
|------------------------|-----|
| **Case name**          |     |
| **Opened**             |     |
| **Prepared by / date** |     |
| **Plan version**       |     |
| **Need-to-know list**  |     |

#### 1. Allegation and what we know

*What is alleged, by whom, and what the records in hand support. Keep fact, report and inference apart.*

#### 2. Questions and working explanations

*The questions the investigation has to answer. Every reasonable explanation, including innocent ones and ones that do not involve the person named, and what evidence would support or rule out each.*

| **Explanation** | **For it so far** | **Against it so far** | **What would settle it** |
|-----------------|-------------------|-----------------------|--------------------------|
|                 |                   |                       |                          |
|                 |                   |                       |                          |
|                 |                   |                       |                          |

#### 3. Scope

*People, devices, systems and dates in scope, with the reason for each. What is out of scope.*

#### 4. Authority and limits

*What we may do on our own authority, what needs a signature first, and what we will not do.*

#### 5. Evidence sources and preservation

*Every source, in the order it will be lost. Give the date evidence bearing on this case starts to go, not just the retention period.*

| **Source** | **What it would show** | **Lost from** | **Preserve by** | **Action** | **Owner** |
|------------|------------------------|---------------|-----------------|------------|-----------|
|            |                        |               |                 |            |           |
|            |                        |               |                 |            |           |
|            |                        |               |                 |            |           |
|            |                        |               |                 |            |           |

#### 6. Investigative steps

*In order. One line per step, specific enough that another examiner could pick it up.*

| **No.** | **Step and method** | **Question answered** | **Owner** | **Date** | **Hours** | **Depends on** |
|---------|---------------------|-----------------------|-----------|----------|-----------|----------------|
|         |                     |                       |           |          |           |                |
|         |                     |                       |           |          |           |                |
|         |                     |                       |           |          |           |                |
|         |                     |                       |           |          |           |                |

#### 7. Decision points

*When we stop and decide, who decides, and what each outcome leads to.*

| **Date** | **Decision** | **Who** | **If yes / if no** |
|----------|--------------|---------|--------------------|
|          |              |         |                    |
|          |              |         |                    |
|          |              |         |                    |

#### 8. Evidence handling and confidentiality

*How this case will apply SEC-07. Include cover for anything a subject might notice.*

#### 9. Schedule and hours

*Hours by person by week against hours open. Say what is left out and what it would cost to add.*

| **Week of** | **Work** | **Examiner** | **Investigator** | **IT Security** |
|-------------|----------|--------------|------------------|-----------------|
|             |          |              |                  |                 |
|             |          |              |                  |                 |
|             |          |              |                  |                 |
|             |          |              |                  |                 |

#### 10. Risks

*What could go wrong in this case and what we will do about it.*

| **Risk** | **Response** |
|----------|--------------|
|          |              |
|          |              |
|          |              |

#### 11. Approvals

| **Role** | **Name** | **Signature** | **Date** |
|----------|----------|---------------|----------|
|          |          |               |          |
|          |          |               |          |
|          |          |               |          |

#### Attachment A. Preservation request

*Goes to the evidence holder by itself. SEC-07 section 3.2 applies.*

| **To**        |     |
|---------------|-----|
| **From**      |     |
| **Date**      |     |
| **Reference** |     |

| **Item** | **What to keep** | **Date range** | **Do by** | **Confirmed (initials, time)** |
|----------|------------------|----------------|-----------|--------------------------------|
|          |                  |                |           |                                |
|          |                  |                |           |                                |
|          |                  |                |           |                                |
|          |                  |                |           |                                |

## SIU\_Lab\_Planning\_Hours.xlsx

[Open the file](inputs/SIU_Lab_Planning_Hours.xlsx) · Excel workbook, 7 KB

**Sheet: Planning hours**

| SIU lab planning hours |   |   |   |
|---|---|---|---|
| Averages from closed cases 2023 to 2025. Reviewed January 2026. Use for estimating; note it on the plan if you depart from them. |   |   |   |
| Work | Unit | Hours | Notes |
| Preservation: request, follow up, confirm in writing | per source | 0.5 | Logs, mail, video. Examiner time only. |
| Log source: intake, hash, load | per source | 1 |   |
| Log source: targeted review | per source | 3 | Named people and set dates, up to 90 days of data. |
| Copier job log: export, load and review | per device | 3 |   |
| Mailbox: export, hash, load | per mailbox | 1 |   |
| Mailbox: targeted search and review | per mailbox | 4 | Search terms and date range agreed beforehand. |
| Computer: image on site, after hours | per computer | 3 | Up to 512 GB. Second person needed for the same 3 hours. |
| Computer: image in the lab | per computer | 1.5 | Hands-on time. Runs unattended after setup. |
| Computer: remote targeted collection | per computer | 2.5 | Needs IT Security, about 1 hour of theirs. |
| Computer: triage exam | per computer | 6 | Removable media, recent files, browser history, cloud apps, print artifacts. Answers set questions only. |
| Computer: full exam | per computer | 20 | Includes deleted files and timeline. |
| Company phone: extraction and targeted review | per phone | 7 | User has to hand it over. Cannot be done quietly. |
| Video: pull and view a clip | per clip | 0.25 | 30-minute window around a known time. |
| Combined timeline across sources | per case | 8 |   |
| Interim findings memo | per case | 8 | Includes peer check. |
| Claimant call-back | per claimant | 0.5 | Investigator. |
| Open source background on a business | per business | 4 | Investigator. |
| Interview, subject: prep, interview, write-up | per person | 5 | Investigator. Add 1 hour for HR in the room and 1 hour examiner support. |
| Case admin: notes, custody log, status | per case | 10% | Add to examiner total. |

**Sheet: Staffing**

| Hours open for SIU-26-0117 |   |   |   |   |
|---|---|---|---|---|
| G. Romero, 4/14/2026. After existing casework. Includes evening and weekend time, which is flexed within the week. |   |   |   |   |
| Week of | Days counted | Tucker (examiner) | Ford (investigator) | Henderson (IT Security) |
| 2026-04-13 | Wed 4/15 to Fri 4/17 | 16 | 6 | 6 |
| 2026-04-20 | Mon to Fri | 24 | 10 | 6 |
| 2026-04-27 | Mon to Fri | 18 | 10 | 4 |
| 2026-05-04 | Mon to Fri, 5/8 is the readout | 24 | 10 | 6 |
| Total |   | 82 | 36 | 22 |
| Week of 4/27 is short because Mei is in court on 25-0388 for part of two days. |   |   |   |   |

## asset\_export\_2026-04-14.csv

[Open the file](inputs/asset_export_2026-04-14.csv) · CSV table, 2 KB

| asset\_tag | type | make\_model | serial | assigned\_to | location | storage\_gb | encryption | mgmt | status | remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| EM-D2217 | Desktop | Dell OptiPlex 7010 SFF | 7KQ4XV3 | jnunez | 3rd fl, desk 3-114 | 512 | BitLocker, key in Entra | Intune/Falcon | In use | Stays on desk |
| EM-L3054 | Laptop | Dell Latitude 5440 | H2M9TZ3 | bmendoza | Hybrid | 512 | BitLocker, key in Entra | Intune/Falcon | In use | Issued 2/20/26. USB storage exception approved for audit files, exp 12/31/26 |
| EM-L1988 | Laptop | Dell Latitude 5400 | 9FW1SN2 | (prev bmendoza) | IT cage, 2nd fl | 256 | BitLocker, key in Entra | Retired | Returned | Back 2/20/26. Not wiped. On disposal batch 4/30/26 |
| EM-L2891 | Laptop | Dell Latitude 5420 | CJ80PL3 | kryan | Hybrid | 256 | BitLocker, key in Entra | Intune/Falcon | In use | Refresh appt Mon 4/20/26 10:00, 2nd fl help desk. Old unit normally wiped next business day |
| EM-L3310 | Laptop | Dell Latitude 5440 | 4VB7RX3 | kryan | IT cage, 2nd fl | 512 | BitLocker, key in Entra | Intune/Falcon | Staged | Replacement for EM-L2891 |
| EM-P0417 | Phone | Apple iPhone 14 | G6TQ2X9LM4 | bmendoza | With user | 128 | Device passcode | Intune supervised | In use | Company owned, company Apple ID |
| BYOD-0093 | Phone | Samsung Galaxy S23 | n/a | jnunez | Personal |   |   | Intune app protection only | Enrolled 7/11/22 | Outlook and Teams only |
| BYOD-0121 | Phone | Apple iPhone 15 | n/a | kryan | Personal |   |   | Intune app protection only | Enrolled 11/4/24 | Outlook and Teams only |
| EM-M0032 | MFP | Canon iR-ADV C5850i | 3CE08817 | shared | 3rd fl copy room (MFP-3-02) | 256 | Drive encrypted | Lessor: Camelback Office Systems | In use | Lease return 4/24/26. Only copier on 3 |
| EM-M0035 | MFP | Canon iR-ADV C3926i | 4GH11902 | shared | 2nd fl help desk (MFP-2-01) | 256 | Drive encrypted | Lessor: Camelback Office Systems | In use |   |
