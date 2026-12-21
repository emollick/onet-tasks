# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BLR\_excerpts\_rev\_2025-12.pdf

[Open the file](inputs/BLR_excerpts_rev_2025-12.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
BLR excerpts, rev. 12/2025
Page 1
UNITED STATES BANKRUPTCY COURT
PIEDMONT DISTRICT OF GEORGIA
Local Rules of Bankruptcy Procedure
Excerpts used by chambers and case administration. Effective December 1, 2025.
BLR 1001-1. Scope.
These rules are cited as "BLR". They supplement the Federal Rules of Bankruptcy Procedure and
are to be read consistently with them. Where a national rule requires more notice or more time than
a local rule, the national rule controls.
BLR 1015-1. Joint Administration.
A motion for joint administration is filed in the lowest-numbered case. Calendar entries are made
only in the lead case once the order is entered.
BLR 2002-1. Notices.
(a) Notices of hearings set by the Court are prepared by the Clerk from the Court's calendar and
transmitted to the Bankruptcy Noticing Center ("BNC").
(b) The moving party serves the motion itself and files a certificate of service within three days.
BLR 3003-1. Claims in Chapter 11.
(a) Unless the Court orders otherwise, a proof of claim in a chapter 11 case, including a case under
Subchapter V, must be filed not later than 90 days after the order for relief.
(b) A governmental unit may file a proof of claim within the time allowed by 11 U.S.C. 502(b)(9).
BLR 3007-1. Objections to Claims.
An objection to claim is set on not less than 30 days' notice. Responses are due seven days before
the first date set for hearing.
BLR 4001-1. Relief from Stay.
(a) A motion for relief from stay must state whether the movant waives the time limits of 11 U.S.C.
362(e). A waiver must be express and in a filed paper or other writing delivered to chambers with a
copy to opposing counsel.
(b) A motion that is silent is treated as not waiving those limits. Asking for or accepting a hearing
date is not a waiver.
BLR 4001-2. Motions to Extend the Stay.
A motion under 11 U.S.C. 362(c)(3)(B) may be heard on not less than seven days' notice.
Responses may be made at the hearing.
BLR 4001-3. Cash Collateral.
(a) A motion for use of cash collateral must state the name of each entity with an interest in the cash
collateral, the purposes for its use, and the duration of the proposed use.
(b) An interim order must state the date on which the authority it grants ends and the date of the
final hearing.

--- page 2 of 2 ---
BLR excerpts, rev. 12/2025
Page 2
BLR 6004-1. Sales.
(a) A motion to sell substantially all assets must attach the purchase agreement and highlight any
break-up fee, any release, and any date by which closing must occur.
(b) Objections are due seven days before the hearing.
BLR 7016-1. Adversary Proceedings: Initial Scheduling Conference.
(a) When a summons is issued the Clerk gives notice of an initial scheduling conference to be held
after the answer is due.
(b) The conference is not held until every defendant has been served and has answered, or is in
default. If that has not happened the conference comes off the calendar and is re-noticed later.
BLR 9006-1. Computing Notice.
(a) Fed. R. Bankr. P. 9006 governs the computation of time.
(b) The period of a notice given through the BNC runs from the date of mailing. The day of mailing
is not counted; the day of the hearing or deadline is. Nothing is added to a notice period because the
notice was mailed.
BLR 9013-1. Motions: Setting and Notice.
(a) The Court sets hearings. A motion that requires a hearing is set on not less than 14 days' notice
unless the Code, a national rule or another local rule requires a different period.
(b) If a time limit fixed by the Code would run before the motion could be heard on 14 days' notice,
chambers may set the motion on shortened notice of not less than seven days. An order shortening
time must be entered. Chambers prepares the order and presents it with the setting.
(c) Subdivision (b) does not shorten any notice required by Fed. R. Bankr. P. 2002.
BLR 9013-2. Responses.
(a) Unless another rule provides otherwise, a response is due seven days before the hearing.
(b) If a motion is set on shortened notice, responses may be made at the hearing.
(c) Continuing or resetting a hearing after notice has been given does not reopen or extend the time
to respond.
BLR 9018-1. Sealed Papers.
(a) A paper may be filed under seal only by order.
(b) The public docket and the public calendar show only that a sealed matter is pending. They do
not name the movant or describe the subject.
BLR 9019-1. Settlements.
A settlement announced in open court does not take a matter off the calendar. The matter stays set
until a stipulation, withdrawal or order is docketed.
BLR 9037-1. Privacy.
The filing party is responsible for redaction under Fed. R. Bankr. P. 9037. Court staff do not repeat
medical, family or financial-account information in notices or calendar text.
```

## CalDesk\_load\_guide\_v4.2.docx

[Open the file](inputs/CalDesk_load_guide_v4.2.docx) · Word document, 38 KB

#### CalDesk batch load guide (chambers calendar)

Operations, v4.2. Questions: Agnieszka Estrada, aestrada@piedmontbankruptcy.org

One row in the Load sheet is one transaction. The loader reads the sheet top to bottom. It does not check dates. It does generate notices, so a wrong row goes out in the mail.

##### Columns

| **Column**    | **What goes in it**                                                                                    |
|---------------|--------------------------------------------------------------------------------------------------------|
| Action        | ADD, MODIFY or CANCEL                                                                                  |
| EntryID       | From the export. Required for MODIFY and CANCEL, blank for ADD                                         |
| CaseNo        | As in the export, e.g. 26-20014. Adversaries carry their own number                                    |
| Code          | From the list below                                                                                    |
| Date          | mm/dd/yyyy. Blank only when Status is HOLD or Action is CANCEL                                         |
| Time, Minutes | Hearings only. Time is the start of the sitting                                                        |
| AppliesTo     | Who the deadline binds, if not everyone. Use separate rows when different parties have different dates |
| PublicText    | 60 characters or fewer. Posts to the public web calendar and the lobby screen                          |
| LinkedDoc     | Docket number of the paper that sets or triggers the entry                                             |
| TriggerDate   | The date the period was counted from. For a hearing, leave blank                                       |
| Authority     | Statute, rule or order that fixes the date                                                             |
| Status        | ACTIVE, HOLD or PASSED                                                                                 |
| ChambersNote  | Internal, not posted. Free text                                                                        |

##### Rules the loader enforces or relies on

- A hearing (any H code) cannot have its date changed with MODIFY. CANCEL the old entry and ADD the new one, otherwise no notice goes out.

- Deadlines can be changed with MODIFY, including entries showing PASSED or HOLD. Send the full row as it should read afterwards.

- CANCEL is for an entry that should not exist or a hearing that is moving.

- Do not send rows for entries that are staying as they are. The loader treats every row as a change and re-notices it.

- Deadlines go on the date they legally expire after any adjustment for weekends and holidays. CalDesk does not adjust.

- Entries made by user SYS are created automatically at case opening from the petition data and the chapter table. Nobody reviews them at that stage.

##### Codes

| **Code**    | **Meaning**                                                           |
|-------------|-----------------------------------------------------------------------|
| HSTAY       | Hearing, relief from stay                                             |
| HSTX        | Hearing, extend stay                                                  |
| HLSE        | Hearing, extend time on leases                                        |
| HCVD        | Hearing, dismiss or convert                                           |
| HSAL        | Hearing, sale                                                         |
| HDIS        | Hearing, disclosure statement                                         |
| HCNF        | Confirmation hearing                                                  |
| HSTS        | Status conference                                                     |
| HCLM        | Hearing, claims objection                                             |
| HFEE        | Hearing, compensation                                                 |
| HPTC        | Adversary scheduling or pretrial conference                           |
| HTRL        | Trial                                                                 |
| HMOT        | Hearing, any other motion                                             |
| RSP         | Response or objection to a motion due                                 |
| M341        | Meeting of creditors (information only; set by the U.S. Trustee)      |
| CLM / CLMG  | Proofs of claim, non-governmental / governmental                      |
| D727        | Complaint objecting to discharge                                      |
| D523        | Complaint on dischargeability under 523(c)                            |
| REAF        | Reaffirmation agreement                                               |
| EXMP        | Objection to exemptions                                               |
| EXEC        | Assume or reject, chapter 7 personal property and executory contracts |
| LEAS        | Assume or reject, nonresidential real property leases                 |
| EXCP / EXCS | Exclusive period to file a plan / to obtain acceptances               |
| SVPL / SVRP | Subchapter V plan / debtor's pre-conference report                    |
| SBOB        | Objection to small business or Subchapter V designation               |
| CNFO        | Objection to confirmation                                             |
| STXP        | Stay ends as to the debtor, 362(c)(3)                                 |
| STLF        | Stay ends on a relief motion, 362(e)                                  |
| ANS         | Answer in adversary                                                   |
| SVC         | Time to serve summons and complaint                                   |
| APPL        | Notice of appeal                                                      |
| DISC / DISP | Discovery closes / dispositive motions due                            |
| CMOR        | Date fixed by court order, other                                      |
| BLK         | Reserved time                                                         |

##### What each kind of case should carry

Carry the ones that apply to the case. Adopted by the judges in 2025.

| **Case**                 | **Codes**                                                                                                                                                                                                                                                                                  |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Chapter 7                | M341, CLM if claims have been called for, D727, D523, REAF, EXMP, EXEC, LEAS                                                                                                                                                                                                               |
| Chapter 11               | CLM, CLMG, LEAS, EXCP, EXCS                                                                                                                                                                                                                                                                |
| Chapter 11, Subchapter V | CLM, CLMG, LEAS, HSTS, SVRP, SVPL, SBOB                                                                                                                                                                                                                                                    |
| Chapter 13               | M341, CLM, CLMG, D523, HCNF, CNFO; STXP where 362(c)(3) applies                                                                                                                                                                                                                            |
| Adversary                | ANS, SVC until every defendant is served, then HPTC, DISC, DISP, HTRL as ordered                                                                                                                                                                                                           |
| Any case                 | A hearing for each pending motion, and RSP for each hearing in the load if the response time is still to run; STLF for each stay motion unless waived; APPL for an order deciding a contested motion or claim, while a timely notice of appeal can still be filed or the time is suspended |

## CalDesk\_load\_template.xlsx

[Open the file](inputs/CalDesk_load_template.xlsx) · Excel workbook, 8 KB

**Sheet: Load**

| Action | EntryID | CaseNo | Code | Date | Time | Minutes | AppliesTo | PublicText | LinkedDoc | TriggerDate | Authority | Status | ChambersNote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (221 more rows in the original file)

## Papadakis\_sittings\_Mar-Jun\_2026.xlsx

[Open the file](inputs/Papadakis_sittings_Mar-Jun_2026.xlsx) · Excel workbook, 6 KB

**Sheet: Sittings**

| Judge Papadakis: sittings, March to June 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Courtroom 1402. Updated 2/18/2026 (T. Murray) |   |   |   |   |   |
| Date | Day | Calendar | Start | Minutes available | Notes |
| 2026-03-03 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-03-05 | Thu | Business | 10:00 AM | 150 |   |
| 2026-03-06 | Fri | None |   |   | Judge in chambers until noon, then travelling |
| 2026-03-09 | Mon | None |   |   | Judge out 3/9 to 3/13, circuit workshop |
| 2026-03-10 | Tue | None |   |   | Sitting cancelled 2/18, judge out |
| 2026-03-12 | Thu | None |   |   | Sitting cancelled 2/18, judge out |
| 2026-03-13 | Fri | None |   |   | Judge out. March confirmation calendar moved up to 2/27 (full) |
| 2026-03-17 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-03-19 | Thu | Business | 10:00 AM | 150 |   |
| 2026-03-24 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-03-26 | Thu | Business | 10:00 AM | 150 |   |
| 2026-03-31 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-04-02 | Thu | Business | 10:00 AM | 150 |   |
| 2026-04-07 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-04-09 | Thu | Business | 10:00 AM | 150 |   |
| 2026-04-10 | Fri | Ch. 13 confirmation | 9:00 AM | 30 cases | 19 cases set |
| 2026-04-14 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-04-16 | Thu | Business | 10:00 AM | 150 |   |
| 2026-04-21 | Tue | Consumer | 9:30 AM | 150 |   |
| 2026-04-23 | Thu | Business | 10:00 AM | 150 |   |
| 2026-05-08 | Fri | Ch. 13 confirmation | 9:00 AM | 30 cases | 6 cases set |
| 2026-06-16 | Tue | Trial | 10:00 AM | Full day | 6/16 to 6/18 held for trials |
| 2026-06-17 | Wed | Trial | 10:00 AM | Full day |   |
| 2026-06-18 | Thu | Trial | 10:00 AM | Full day |   |

## bench\_notes\_2026-02-19.docx

[Open the file](inputs/bench_notes_2026-02-19.docx) · Word document, 37 KB

#### Bench notes, Thurs 2/19/26, business calendar (FG)

Courtroom 1402, on at 10:04, off at 12:20. Typed up from my pad.

**Halcyon Tile v. Quarry Bend, 25-02071.** Joint motion to amend scheduling order. Granted from the bench. Discovery to 4/3, dispositive motions 4/10, trial 6/16, two days. Pruitt Vance to upload the order.

**Halcyon Tile, 25-21045.** Nothing set today, but Pruitt Vance and First Piedmont both stood up to say they have a deal in principle on the saws. Consent order "next week". Both asked if 3/5 could come off. JP: not until there is paper.

**Patterson, 25-21560.** (Tuesday person but trustee was here on something else.) Trustee's motion for more time on 727. No opposition, granted, order signed at the bench.

**Marlowe Street Fitness, 25-21322.** Not on calendar. Whitlock Dane mentioned the lease motion filed yesterday. Parkmoor's lawyer says they will oppose as to two clubs. JP: 20 minutes.

**Vining Ridge, 26-20077.** Two things. (1) Debtor says the sale to Lumen is the whole case, motion going on file this afternoon. (2) Sealed motion, Dkt 7. This is the former billing employee who reported the Medicare coding, wants her identity kept out of the sale papers. JP will take it 4/2, ten minutes, courtroom closed. No response date.

**Carrollgate, 25-20964.** Brantley Oakes asked when the disclosure statement will be heard. JP: chambers will set it. Old Fort reminded everybody about the 3/31 date in the cash collateral order.

**Brown, 26-20132.** Consumer Law Group called chambers after. Debtor having bypass surgery 2/24, which is why the 341 moved. They will be ready for confirmation whenever it is set. Wesley Chapel Auto not in a hurry on the truck.

**Spencer v. Dunmore, 26-02003.** Ms. Spencer asked me in the hall when her default would be entered. Told her we would look at it.

**Sandtown, 25-21190.** Committee counsel says the 2004 is friendly, just needs an order. The witness works for a competitor now and is not going anywhere.

## caldesk\_export\_2026-02-20.csv

[Open the file](inputs/caldesk_export_2026-02-20.csv) · CSV table, 13 KB

| EntryID | CaseNo | ShortTitle | Code | Date | Time | Minutes | AppliesTo | PublicText | LinkedDoc | Status | EnteredBy | EnteredOn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40218 | 25-20733 | Harbin Mill Lofts | CLM | 10/06/2025 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 07/09/2025 |
| E40221 | 25-20964 | Carrollgate Hospitality | CLM | 11/17/2025 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 08/19/2025 |
| E40227 | 25-21045 | Halcyon Tile &amp; Stone | CLM | 12/08/2025 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 09/10/2025 |
| E40219 | 25-20733 | Harbin Mill Lofts | CLMG | 01/05/2026 |   |   | Governmental | Governmental proofs of claim due | 1 | PASSED | SYS | 07/09/2025 |
| E40237 | 25-21190 | Sandtown Auto Salvage | CLM | 01/12/2026 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 10/15/2025 |
| E40241 | 25-21288 | Ormewood Linen | CLM | 02/02/2026 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 11/05/2025 |
| E40249 | 25-21322 | Marlowe Street Fitness | CLM | 02/09/2026 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 11/12/2025 |
| E40274 | 25-21519 | Chosewood Print | EXEC | 02/09/2026 |   |   | Trustee | Time to assume/reject personal property leases | 1 | PASSED | SYS | 12/12/2025 |
| E40226 | 25-20964 | Carrollgate Hospitality | CLMG | 02/17/2026 |   |   | Governmental | Governmental proofs of claim due | 1 | PASSED | SYS | 08/19/2025 |
| E40359 | 26-02003 | Spencer v. Dunmore | ANS | 02/17/2026 |   |   | Dunmore Equipment Finance | Answer due | 2 | PASSED | TM | 01/27/2026 |
| E40265 | 25-21519 | Chosewood Print | CLM | 02/19/2026 |   |   | Non-governmental | Proofs of claim due | 1 | PASSED | SYS | 12/12/2025 |
| E40346 | 25-21560 | Patterson | M341 | 02/19/2026 |   |   | All | Meeting of creditors (continued) | 5 | ACTIVE | TM | 01/22/2026 |
| E40435 | 25-20733 | Harbin Mill Lofts | APPL | 02/20/2026 |   |   | All | Notice of appeal due - order on Claim 14 | 67 | ACTIVE | TM | 02/09/2026 |
| E40318 | 25-21322 | Marlowe Street Fitness | RSP | 02/26/2026 |   |   | All | Objections due - interim fee application | 54 | ACTIVE | TM | 01/15/2026 |
| E40329 | 25-20733 | Harbin Mill Lofts | RSP | 02/26/2026 |   |   | All | Responses due - motion to approve compromise | 65 | ACTIVE | TM | 01/20/2026 |
| E40341 | 25-20964 | Carrollgate Hospitality | RSP | 02/26/2026 |   |   | All | Responses due - second omnibus claims objection | 79 | ACTIVE | TM | 01/22/2026 |
| E40411 | 25-21190 | Sandtown Auto Salvage | RSP | 02/26/2026 |   |   | All | Responses due - Rule 2004 motion | 52 | ACTIVE | TM | 02/05/2026 |
| E40401 | 26-02006 | Carrollgate v. USA (IRS) | ANS | 03/02/2026 |   |   | United States | Answer due | 2 | ACTIVE | TM | 02/03/2026 |
| E40370 | CH13-BLOCK | Ch. 13 trustee calendar | BLK | 03/03/2026 | 9:30 AM | 90 |   | Ch. 13 trustee motions to dismiss - block A |   | ACTIVE | TM | 02/02/2026 |
| E40371 | CH13-BLOCK | Ch. 13 trustee calendar | BLK | 03/03/2026 | 9:30 AM | 40 |   | Orders to show cause - filing fee installments |   | ACTIVE | TM | 02/02/2026 |
| E40400 | 25-21560 | Patterson | RSP | 03/03/2026 |   |   | All | Responses due - motion for turnover | 6 | ACTIVE | TM | 02/03/2026 |
| E40475 | 26-20132 | Brown | RSP | 03/03/2026 |   |   | All | Responses due - motion for relief from stay | 6 | ACTIVE | TM | 02/13/2026 |
| E40245 | 25-21288 | Ormewood Linen | EXCP | 03/04/2026 |   |   | Debtor | Exclusive plan filing period ends | 1 | ACTIVE | SYS | 11/05/2025 |
| E40252 | 25-02071 | Halcyon v. Quarry Bend | DISC | 03/04/2026 |   |   | All | Fact discovery closes | 5 | ACTIVE | TM | 11/20/2025 |
| E40317 | 25-21322 | Marlowe Street Fitness | HFEE | 03/05/2026 | 10:00 AM | 10 |   | First interim fee application (Whitlock Dane) | 54 | ACTIVE | TM | 01/15/2026 |
| E40324 | 26-20077 | Vining Ridge Medical | HMOT | 03/05/2026 | 10:00 AM | 40 |   | Final hearing - use of cash collateral | 2 | ACTIVE | TM | 01/16/2026 |
| E40328 | 25-20733 | Harbin Mill Lofts | HMOT | 03/05/2026 | 10:00 AM | 20 |   | Motion to approve compromise (Cascade Elevator) | 65 | ACTIVE | TM | 01/20/2026 |
| E40332 | 25-20964 | Carrollgate Hospitality | HCLM | 03/05/2026 | 10:00 AM | 30 |   | Second omnibus objection to claims | 79 | ACTIVE | TM | 01/22/2026 |
| E40365 | 25-02071 | Halcyon v. Quarry Bend | RSP | 03/05/2026 |   |   | All | Responses due - motion to compel | 6 | ACTIVE | TM | 01/30/2026 |
| E40409 | 25-21045 | Halcyon Tile &amp; Stone | HSTAY | 03/05/2026 | 10:00 AM | 20 |   | Final hearing - motion for relief from stay | 61 | ACTIVE | TM | 02/05/2026 |
| E40410 | 25-21190 | Sandtown Auto Salvage | HMOT | 03/05/2026 | 10:00 AM | 20 |   | Motion for Rule 2004 examination | 52 | ACTIVE | TM | 02/05/2026 |
| E40465 | 25-21519 | Chosewood Print | RSP | 03/05/2026 |   |   | All | Responses due - trustee motion to extend | 8 | ACTIVE | TM | 02/12/2026 |
| E40321 | 26-20077 | Vining Ridge Medical | CMOR | 03/06/2026 |   |   | Debtor | Interim cash collateral authority ends | 4 | ACTIVE | TM | 01/16/2026 |
| E40408 | 25-21045 | Halcyon Tile &amp; Stone | STLF | 03/07/2026 |   |   | First Piedmont | 362(e) final hearing period ends | 61 | ACTIVE | TM | 02/05/2026 |
| E40228 | 25-21045 | Halcyon Tile &amp; Stone | CLMG | 03/09/2026 |   |   | Governmental | Governmental proofs of claim due | 1 | ACTIVE | SYS | 09/10/2025 |
| E40257 | 25-21507 | Tidewell Produce | CLM | 03/09/2026 |   |   | Non-governmental | Proofs of claim due | 1 | ACTIVE | SYS | 12/10/2025 |
| E40437 | 26-02009 | Tidewell v. Brightleaf | ANS | 03/09/2026 |   |   | Brightleaf Cold Storage | Answer due | 3 | ACTIVE | TM | 02/09/2026 |
| E40447 | 26-20211 | West | M341 | 03/09/2026 |   |   | All | Meeting of creditors | 3 | ACTIVE | TM | 02/10/2026 |
| E40391 | 25-21560 | Patterson | HMOT | 03/10/2026 | 9:30 AM | 20 |   | Trustee motion for turnover | 6 | ACTIVE | TM | 02/03/2026 |
| E40466 | 26-20132 | Brown | HSTAY | 03/10/2026 | 9:30 AM | 20 |   | Motion for relief from stay (Wesley Chapel) | 6 | ACTIVE | TM | 02/13/2026 |
| E40436 | 25-21519 | Chosewood Print | M341 | 03/11/2026 |   |   | All | Meeting of creditors | 6 | ACTIVE | TM | 02/09/2026 |
| E40362 | 25-02071 | Halcyon v. Quarry Bend | HMOT | 03/12/2026 | 10:00 AM | 20 |   | Motion to compel production | 6 | ACTIVE | TM | 01/30/2026 |
| E40441 | 25-21045 | Halcyon Tile &amp; Stone | RSP | 03/12/2026 |   |   | All | Objections due - equipment sale | 64 | ACTIVE | TM | 02/10/2026 |
| E40458 | 25-21045 | Halcyon Tile &amp; Stone | HSTS | 03/12/2026 | 10:00 AM | 15 |   | Chapter 11 status conference | 66 | ACTIVE | TM | 02/12/2026 |
| E40460 | 25-21507 | Tidewell Produce | RSP | 03/12/2026 |   |   | All | Responses due - motion for relief from stay | 9 | ACTIVE | TM | 02/12/2026 |
| E40463 | 25-21519 | Chosewood Print | HMOT | 03/12/2026 | 10:00 AM | 20 |   | Trustee motion to extend - equipment leases | 8 | ACTIVE | TM | 02/12/2026 |
| E40482 | 26-20132 | Brown | M341 | 03/12/2026 |   |   | All | Meeting of creditors | 8 | ACTIVE | TM | 02/18/2026 |
| E40374 | CH13-BLOCK | Ch. 13 trustee calendar | BLK | 03/17/2026 | 9:30 AM | 90 |   | Ch. 13 trustee motions to dismiss - block B |   | ACTIVE | TM | 02/02/2026 |
| E40320 | 25-21507 | Tidewell Produce | HMOT | 03/19/2026 | 10:00 AM | 30 |   | Final hearing - use of cash collateral | 2 | ACTIVE | TM | 01/15/2026 |
| E40325 | 26-02003 | Spencer v. Dunmore | HPTC | 03/19/2026 | 10:00 AM | 15 |   | Initial scheduling conference | 3 | ACTIVE | TM | 01/16/2026 |
| E40403 | 25-21322 | Marlowe Street Fitness | HMOT | 03/19/2026 | 10:00 AM | 20 |   | Landlord motion to compel lease performance | 53 | ACTIVE | TM | 02/04/2026 |
| E40440 | 25-21045 | Halcyon Tile &amp; Stone | HSAL | 03/19/2026 | 10:00 AM | 25 |   | Motion to sell surplus equipment | 64 | ACTIVE | TM | 02/10/2026 |
| E40459 | 25-21507 | Tidewell Produce | HSTAY | 03/19/2026 | 10:00 AM | 20 |   | Motion for relief from stay (Peachline) | 9 | ACTIVE | TM | 02/12/2026 |
| E40348 | 25-21560 | Patterson | EXMP | 03/23/2026 |   |   | All | Objections to exemptions due | 5 | ACTIVE | TM | 01/22/2026 |
| E40375 | CH13-BLOCK | Ch. 13 trustee calendar | BLK | 03/24/2026 | 9:30 AM | 100 |   | Ch. 13 trustee motions to dismiss - block C |   | ACTIVE | TM | 02/02/2026 |
| E40254 | 25-02071 | Halcyon v. Quarry Bend | DISP | 03/25/2026 |   |   | All | Dispositive motions due | 5 | ACTIVE | TM | 11/20/2025 |
| E40379 | CH11-RESERVE | Reserved time | BLK | 03/26/2026 | 10:00 AM | 40 |   | Reserved - first-day motions |   | ACTIVE | TM | 02/02/2026 |
| E40477 | 26-20014 | Kettle &amp; Loom | SVRP | 03/26/2026 |   |   | Debtor | Debtor status report due | 9 | ACTIVE | TM | 02/17/2026 |
| E40278 | 25-20964 | Carrollgate Hospitality | CMOR | 03/31/2026 |   |   | Debtor | Cash collateral authority ends (4th order) | 75 | ACTIVE | TM | 12/18/2025 |

… (50 more rows in the original file)

## chambers\_calendar\_procedures.docx

[Open the file](inputs/chambers_calendar_procedures.docx) · Word document, 37 KB

#### Judge Papadakis: how I run the calendar

For chambers staff. Revised January 2026. J.P.

##### Sittings

- Consumer matters (chapters 7 and 13, individuals) on Tuesdays. Business matters, including corporate chapter 7s and all adversary proceedings, on Thursdays. I do not mix them.

- Chapter 13 confirmations go on the joint confirmation calendar, which sits one Friday a month. They go nowhere else.

- The sittings sheet shows the minutes I have for each date. Add up what is set and do not go over. I have lawyers billing by the hour in the gallery and I will not run a calendar I know is overbooked.

- If something has to be heard and the date is full, something else moves. Move what can wait without hurting anyone. Moved matters go to the next date with room once the matters that have to be on a date are placed.

- When I am out I am out. I do not sign orders from the road, and nobody covers for me.

##### Minutes

| **Matter**                                         | **Minutes**           |
|----------------------------------------------------|-----------------------|
| Motion for relief from stay (preliminary or final) | 20                    |
| Motion to extend stay, 362(c)(3)                   | 15                    |
| Motion to extend time on leases, if opposed        | 20                    |
| Motion to dismiss or convert, chapter 11           | 30                    |
| Sale of substantially all assets                   | 45                    |
| Disclosure statement                               | 45                    |
| Subchapter V status conference                     | 20                    |
| Motion to reconsider, alter or amend               | 20                    |
| Initial scheduling conference                      | 15                    |
| Sealed matter                                      | 10                    |
| Anything else                                      | As already set, or 20 |

##### Particular matters

- Subchapter V status conferences are held within the time the Code gives. I do not extend it on my own motion, and a late start by the debtor is not a reason to ask me to.

- If a movant has agreed in writing to a later date where the Code lets it agree, use the agreement.

- Where a signed order and my bench remarks differ, the order controls.

- A deadline that cannot be fixed yet goes on as a HOLD, with a note saying what will start it. No guessing, and no placeholder dates.

- Requests for default come to me only when the file shows that the answer date has actually passed. If it does not, tell me why.

- I read one page. If you need me to sign or decide something, put it on that page with the date I need to do it by.

## docket\_reports\_adversaries\_2026-02-20.pdf

[Open the file](inputs/docket_reports_adversaries_2026-02-20.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
Docket reports - adversary proceedings - run 02/20/2026 5:14 PM
Page 1
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Adversary Proceeding #: 25-02071-jp
Halcyon Tile & Stone Co. v. Quarry Bend Supply, LLC
Assigned to
Judge Janet Papadakis
Date filed
09/30/2025
Lead case
25-21045-jp (Ch. 11)
Plaintiff
Halcyon Tile & Stone Co. (Pruitt Vance LLP)
Defendant
Quarry Bend Supply, LLC (Greer Holloway LLP)
Nature of suit
12 (Recovery of money/property - 547 preference)
Filing Date
#
Docket Text
09/30/2025
1
Complaint by Halcyon Tile & Stone Co. against Quarry Bend Supply, LLC. Amount demanded
$187,344.18.
10/01/2025
2
Summons Issued on Quarry Bend Supply, LLC. Date issued 10/1/2025.
10/06/2025
3
Summons Service Executed on Quarry Bend Supply, LLC, 10/3/2025.
10/31/2025
4
Answer to Complaint. Filed by Defendant.
11/20/2025
5
Scheduling Order. Fact discovery closes 3/4/2026; dispositive motions due 3/25/2026; trial 4/14/2026 at
10:00 AM (2 days). Signed on 11/20/2025.
01/30/2026
6
Motion to Compel Production of Documents (shipping ledgers). Hearing to be held on 3/12/2026 at
10:00 AM, Courtroom 1402. Responses due by 3/5/2026. Filed by Plaintiff.
02/06/2026
7
Joint Motion to Amend [5] Scheduling Order. Filed by Plaintiff and Defendant.
02/19/2026
Hearing Held re [7] Joint Motion to Amend. Granted; order to be entered.
02/20/2026
8
Amended Scheduling Order. Fact discovery shall close on April 3, 2026. Dispositive motions shall be
filed on or before April 17, 2026. Trial shall commence June 16, 2026 at 10:00 AM (2 days). All dates in
the 11/20/2025 Scheduling Order are superseded. Signed and entered on 2/20/2026.

--- page 2 of 4 ---
Docket reports - adversary proceedings - run 02/20/2026 5:14 PM
Page 2
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Adversary Proceeding #: 26-02003-jp
Spencer, Chapter 7 Trustee v. Dunmore Equipment Finance, Inc.
Assigned to
Judge Janet Papadakis
Date filed
01/14/2026
Lead case
24-21830-jp (Ch. 7), In re Bell Foundry Interiors, LLC
Plaintiff
Graciela Spencer, Chapter 7 Trustee
Defendant
Dunmore Equipment Finance, Inc.
Nature of suit
12 (Recovery of money/property - 547 preference)
Filing Date
#
Docket Text
01/14/2026
1
Complaint by Graciela Spencer, Chapter 7 Trustee, against Dunmore Equipment Finance, Inc. Amount
demanded $96,018.77. Fee deferred.
01/15/2026
2
Summons Issued on Dunmore Equipment Finance, Inc. Date issued 1/15/2026. (Related Doc [1])
01/16/2026
3
Notice of Initial Scheduling Conference. Conference to be held on 3/19/2026 at 10:00 AM, Courtroom
1402. (tm)
01/27/2026
4
Certificate of Service of Summons and Complaint. Served by first-class mail, addressed to an officer of
Dunmore Equipment Finance, Inc., on 1/26/2026. Filed by Plaintiff. (Related Doc [2])
02/18/2026
5
Request for Clerk's Entry of Default against Dunmore Equipment Finance, Inc. for failure to answer.
Filed by Plaintiff.
02/18/2026
6
Declaration in Support of [5] Request for Entry of Default. Filed by Plaintiff.

--- page 3 of 4 ---
Docket reports - adversary proceedings - run 02/20/2026 5:14 PM
Page 3
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Adversary Proceeding #: 26-02006-jp
Carrollgate Hospitality Partners, LP v. United States of America (IRS)
Assigned to
Judge Janet Papadakis
Date filed
01/28/2026
Lead case
25-20964-jp (Ch. 11)
Plaintiff
Carrollgate Hospitality Partners, LP (Brantley Oakes & Finch LLP)
Defendant
United States of America, Department of the Treasury, Internal Revenue Service
Nature of suit
14 (Recovery of money/property - other)
Filing Date
#
Docket Text
01/28/2026
1
Complaint by Carrollgate Hospitality Partners, LP against United States of America (Internal Revenue
Service). Amount demanded $71,605.12.
01/29/2026
2
Summons Issued on United States of America. Date issued 1/29/2026.
02/03/2026
3
Certificate of Service of Summons and Complaint. Served 2/2/2026 by first-class mail on the United
States Attorney (civil process clerk), the Attorney General, and the Internal Revenue Service. (Related
Doc [2])
02/04/2026
4
Notice of Initial Scheduling Conference. Conference to be held on 4/16/2026 at 10:00 AM, Courtroom
1402. (tm)

--- page 4 of 4 ---
Docket reports - adversary proceedings - run 02/20/2026 5:14 PM
Page 4
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Adversary Proceeding #: 26-02009-jp
Tidewell Produce Distributors, Inc. v. Brightleaf Cold Storage, LLC
Assigned to
Judge Janet Papadakis
Date filed
02/02/2026
Lead case
25-21507-jp (Ch. 11)
Plaintiff
Tidewell Produce Distributors, Inc. (Brantley Oakes & Finch LLP)
Defendant
Brightleaf Cold Storage, LLC
Nature of suit
11 (Recovery of money/property - 542 turnover)
Filing Date
#
Docket Text
02/02/2026
1
Complaint by Tidewell Produce Distributors, Inc. against Brightleaf Cold Storage, LLC for turnover of
stored produce and proceeds.
02/03/2026
2
Summons Issued on Brightleaf Cold Storage, LLC. Date issued 2/3/2026.
02/09/2026
3
Certificate of Service of Summons and Complaint. Served by first-class mail on 2/6/2026, addressed to
the registered agent and to a managing member. (Related Doc [2])
02/10/2026
4
Notice of Initial Scheduling Conference. Conference to be held on 4/16/2026 at 10:00 AM, Courtroom
1402. (tm)
```

## docket\_reports\_main\_cases\_2026-02-20.pdf

[Open the file](inputs/docket_reports_main_cases_2026-02-20.pdf) · PDF, 34 KB

```
--- page 1 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 1
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-20733-jp
Harbin Mill Lofts, LLC
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
07/08/2025
Debtor
Harbin Mill Lofts, LLC, 418 Harbin Mill Rd SW, Atlanta, GA 30310
Debtor's counsel
Whitlock Dane LLP
Asset / type
Voluntary; asset; small business: No
341 meeting
08/07/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/02/2025
61
Order Confirming Debtor's Second Amended Plan of Reorganization. Signed on 12/2/2025.
12/04/2025
62
BNC Certificate of Mailing - PDF Document. Notice Date 12/04/2025.
12/18/2025
63
Objection to Claim 14 of Claimant Stonebridge Roofing & Sheet Metal Co. in the amount of
$218,460.00. Filed by Debtor Harbin Mill Lofts, LLC.
01/16/2026
64
Response to [63] Objection to Claim 14. Filed by Creditor Stonebridge Roofing & Sheet Metal Co.
01/20/2026
65
Motion to Approve Compromise under Rule 9019 with Cascade Elevator Services, Inc. Hearing to be
held on 3/5/2026 at 10:00 AM, Courtroom 1402. Settlement Agreement attached as Exhibit A (by its
terms void if not approved by order entered on or before 3/10/2026). Filed by Debtor.
01/22/2026
66
Certificate of Service re [65] Motion to Approve Compromise; notice mailed to all creditors 1/22/2026.
02/05/2026
Hearing Held re [63] Objection to Claim 14. Objection sustained; order to follow.
02/06/2026
67
Order Sustaining Objection to Claim 14 and Disallowing Claim. Signed and entered on 2/6/2026.
(Related Doc [63])
02/08/2026
68
BNC Certificate of Mailing - PDF Document. (Related Doc [67]) Notice Date 02/08/2026.
02/11/2026
69
Post-Confirmation Quarterly Report for quarter ending 12/31/2025. Filed by Debtor.
02/19/2026
70
Motion to Alter or Amend [67] Order Sustaining Objection to Claim 14, pursuant to Fed. R. Bankr. P.
9023. No hearing date set. Filed by Creditor Stonebridge Roofing & Sheet Metal Co.
02/19/2026
71
Certificate of Service re [70]. Filed by Creditor Stonebridge Roofing & Sheet Metal Co.

--- page 2 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 2
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-20964-jp
Carrollgate Hospitality Partners, LP
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
08/18/2025
Debtor
Carrollgate Hospitality Partners, LP, 2200 Carrollgate Pkwy, Atlanta, GA 30339
Debtor's counsel
Brantley Oakes & Finch LLP
Secured lender
Old Fort National Bank (counsel: Sayre Lindqvist PC)
Asset / type
Voluntary; asset; small business: No; owns all real property in fee
341 meeting
09/18/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/11/2025
74
Monthly Operating Report for period ending 11/30/2025. Filed by Debtor.
12/18/2025
75
Fourth Order Authorizing Use of Cash Collateral and Granting Adequate Protection. Debtor's authority
to use cash collateral terminates automatically on 3/31/2026 unless an order approving a disclosure
statement has been entered on or before that date. Signed on 12/18/2025.
12/19/2025
76
Order Extending Exclusive Periods under 11 U.S.C. 1121(d). Exclusive filing period extended through
and including 4/20/2026; exclusive solicitation period extended through and including 6/22/2026. Signed
on 12/19/2025.
01/08/2026
77
Order Sustaining First Omnibus Objection to Claims (duplicate and amended claims); no responses filed.
Signed on 1/8/2026.
01/21/2026
78
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
01/22/2026
79
Second Omnibus Objection to Claims (books-and-records claims; 31 claims). Hearing to be held on
3/5/2026 at 10:00 AM, Courtroom 1402. Responses due by 2/26/2026. Filed by Debtor.
01/23/2026
80
Certificate of Service re [79] Second Omnibus Objection to Claims.
01/28/2026
Adversary case 26-02006. Complaint by Carrollgate Hospitality Partners, LP against United States of
America (Internal Revenue Service). Nature of suit: 14 (Recovery of money/property - other).
02/10/2026
81
Response to [79] Second Omnibus Objection to Claims. Filed by Creditor Delmar Linen & Uniform, Inc.
(Claim 22).
02/13/2026
82
Chapter 11 Plan of Reorganization. Filed by Debtor.
02/13/2026
83
Disclosure Statement with respect to [82] Chapter 11 Plan. Filed by Debtor.
02/13/2026
84
Motion to Approve [83] Disclosure Statement, Solicitation Procedures and Form of Ballots. No hearing
date set. Filed by Debtor.
02/17/2026
85
Notice of Appearance and Request for Notice. Filed by Sayre Lindqvist PC on behalf of Old Fort
National Bank.
02/20/2026
86
Monthly Operating Report for period ending 1/31/2026. Filed by Debtor.

--- page 3 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 3
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21045-jp
Halcyon Tile & Stone Co.
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
09/09/2025
Debtor
Halcyon Tile & Stone Co., 77 Murphy Ave SW, Atlanta, GA 30310
Debtor's counsel
Pruitt Vance LLP
Asset / type
Voluntary; asset; small business: No
341 meeting
10/09/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/15/2025
58
Motion to Extend Time to Assume or Reject Unexpired Leases of Nonresidential Real Property. Filed by
Debtor.
12/22/2025
59
Monthly Operating Report for period ending 11/30/2025. Filed by Debtor.
01/05/2026
60
Order Granting [58] Motion. Time to assume or reject extended through and including 4/7/2026. Signed
and entered on 1/5/2026.
01/12/2026
61
Motion for Relief from Stay re: two CNC bridge saws and dust-collection system. Movant does not
waive 11 U.S.C. 362(e). Filed by Creditor First Piedmont Equipment Credit, Inc.
01/21/2026
62
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
02/05/2026
Preliminary Hearing Held and Concluded re [61] Motion for Relief from Stay. Stay continued in effect
pending final hearing. Final hearing to be held on 3/5/2026 at 10:00 AM, Courtroom 1402.
02/06/2026
63
Order Continuing Automatic Stay Pending Final Hearing. (Related Doc [61]) Signed on 2/6/2026.
02/10/2026
64
Motion to Sell Surplus Equipment Free and Clear under 363(f) by Hutchins Auction Co. Hearing to be
held on 3/19/2026 at 10:00 AM, Courtroom 1402. Auction scheduled 4/8/2026; auctioneer's agreement
requires order by 3/25/2026. Objections due by 3/12/2026. Filed by Debtor.
02/10/2026
65
Certificate of Service re [64] Motion to Sell; notice mailed to all creditors 2/10/2026.
02/12/2026
66
Notice of Chapter 11 Status Conference. Status conference to be held on 3/12/2026 at 10:00 AM,
Courtroom 1402.
02/19/2026
67
Monthly Operating Report for period ending 1/31/2026. Filed by Debtor.

--- page 4 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 4
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21190-jp
Sandtown Auto Salvage, Inc.
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
10/14/2025
Debtor
Sandtown Auto Salvage, Inc., 3905 Campbellton Rd SW, Atlanta, GA 30331
Debtor's counsel
Law Office of Keel & Marsh
Asset / type
Voluntary; asset; small business: No; debtor owns its yard in fee
341 meeting
11/13/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/19/2025
47
Monthly Operating Report for period ending 11/30/2025. Filed by Debtor.
01/07/2026
48
Motion to Compel Payment of Administrative Expense (towing and storage) under 503(b). Filed by
Creditor Interstate Recovery Towing, LLC.
01/20/2026
49
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
01/28/2026
50
Order Extending Exclusive Periods. Exclusive filing period extended through and including 4/13/2026;
exclusive solicitation period extended through and including 6/12/2026. Signed on 1/28/2026.
01/29/2026
Hearing Held re [48] Motion to Compel Payment. Motion denied; order to follow.
02/03/2026
51
Order Denying [48] Motion to Compel Payment of Administrative Expense. Signed and entered on
2/3/2026.
02/05/2026
52
Motion for Order Directing Rule 2004 Examination of the Debtor's former yard manager. Hearing to be
held on 3/5/2026 at 10:00 AM, Courtroom 1402. Responses due by 2/26/2026. Filed by Official
Committee of Unsecured Creditors.
02/05/2026
53
BNC Certificate of Mailing - PDF Document. (Related Doc [51]) Notice Date 02/05/2026.
02/18/2026
54
Motion for Reconsideration of [51] Order Denying Motion to Compel Payment, pursuant to Fed. R.
Bankr. P. 9023 and 9024. No hearing date set. Filed by Creditor Interstate Recovery Towing, LLC.
02/20/2026
55
Monthly Operating Report for period ending 1/31/2026. Filed by Debtor.

--- page 5 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 5
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21288-jp
Ormewood Linen Service, LLC
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
11/04/2025
Debtor
Ormewood Linen Service, LLC, 990 Boulevard SE, Atlanta, GA 30312
Debtor's counsel
Tarrant & Loomis, P.C.
Asset / type
Voluntary; asset; small business: No; owns plant in fee, no real property leases
341 meeting
12/04/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/22/2025
39
Monthly Operating Report for period ending 11/30/2025. Filed by Debtor.
01/06/2026
40
Order Approving Employment of Tarrant & Loomis, P.C. as Debtor's counsel. Signed on 1/6/2026.
01/23/2026
41
Certificate of Service re Order Approving Employment.
02/11/2026
42
Motion to Dismiss Case or, in the alternative, Convert to Chapter 7 under 11 U.S.C. 1112(b) (failure to
file operating reports for December; lapse of general liability insurance). No hearing date set. Filed by the
United States Trustee.
02/11/2026
43
Certificate of Service re [42] (debtor, debtor's counsel, parties requesting notice). Filed by the United
States Trustee.
02/17/2026
44
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
02/18/2026
45
Notice of Appearance and Request for Notice. Filed by Greer Holloway LLP on behalf of Creditor
Southland Boiler & Steam, Inc.

--- page 6 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 6
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21322-jp
Marlowe Street Fitness Holdings, LLC
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
11/10/2025
Debtor
Marlowe Street Fitness Holdings, LLC, 655 Marlowe St NW, Suite 300, Atlanta, GA 30318
Debtor's counsel
Whitlock Dane LLP
Asset / type
Voluntary; asset; small business: No; 11 leased club locations
341 meeting
12/11/2025 (concluded)
Docket range selected: filed 12/01/2025 to 02/20/2026 (earlier entries not printed)
Filing Date
#
Docket Text
12/22/2025
52
Monthly Operating Report for period ending 11/30/2025. Filed by Debtor.
01/09/2026
53
Motion to Compel Performance of Lease Obligations under 11 U.S.C. 365(d)(3) (Westview and Howell
Yards clubs). Filed by Landlord Parkmoor Retail Trust.
01/15/2026
54
First Interim Application for Compensation of Whitlock Dane LLP, $64,212.50 fees, $1,108.33
expenses. Hearing to be held on 3/5/2026 at 10:00 AM, Courtroom 1402. Filed by Debtor's counsel.
01/21/2026
55
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
02/04/2026
56
Agreed Order specially setting [53] Motion to Compel for hearing on 3/19/2026 at 10:00 AM. Debtor to
pay January rent into registry by 2/13/2026. Hearing not to be continued without written consent of both
parties. Signed on 2/4/2026.
02/10/2026
57
Order Extending Exclusive Periods. Exclusive filing period extended through and including 5/11/2026;
exclusive solicitation period extended through and including 7/10/2026. Signed on 2/10/2026.
02/12/2026
Receipt of Funds into Court Registry, $41,900.00.
02/18/2026
58
Motion to Extend Time to Assume or Reject Unexpired Leases of Nonresidential Real Property (11
locations) under 11 U.S.C. 365(d)(4)(B). Debtor requests an additional 90 days. No hearing date set.
Filed by Debtor.
02/18/2026
59
Certificate of Service re [58] (all landlords, U.S. Trustee, Rule 2002 list).
02/19/2026
60
Preliminary Objection to [58] Motion to Extend Time. Filed by Landlord Parkmoor Retail Trust.
02/20/2026
61
Monthly Operating Report for period ending 1/31/2026. Filed by Debtor.

--- page 7 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 7
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21507-jp
Tidewell Produce Distributors, Inc.
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
12/09/2025
Debtor
Tidewell Produce Distributors, Inc., State Farmers Market Annex, Bldg. K, Forest Park, GA 30297
Debtor's counsel
Brantley Oakes & Finch LLP
Asset / type
Voluntary; asset; small business: No; leases warehouse (Bldg. K) and Atlanta office
341 meeting
01/08/2026 (concluded)
Filing Date
#
Docket Text
12/09/2025
1
Chapter 11 Voluntary Petition for Non-Individual. Filed by Tidewell Produce Distributors, Inc.
12/09/2025
2
Motion for Interim and Final Orders Authorizing Use of Cash Collateral. Filed by Debtor.
12/11/2025
3
First Interim Order Authorizing Use of Cash Collateral. Signed on 12/11/2025.
12/12/2025
4
Notice of Chapter 11 Bankruptcy Case. 341 meeting to be held on 1/8/2026 at 10:00 AM. (Form 309F1)
12/23/2025
5
Schedules A/B, D, E/F, G and H; Statement of Financial Affairs. Filed by Debtor.
01/08/2026
6
Meeting of Creditors Held and Concluded on 1/8/2026. Filed by the United States Trustee.
01/15/2026
7
Second Interim Order Authorizing Use of Cash Collateral, expiring 3/20/2026 at 5:00 PM. Final hearing
on [2] to be held on 3/19/2026 at 10:00 AM, Courtroom 1402. Signed on 1/15/2026.
01/21/2026
8
Monthly Operating Report for period ending 12/31/2025. Filed by Debtor.
02/02/2026
Adversary case 26-02009. Complaint by Tidewell Produce Distributors, Inc. against Brightleaf Cold
Storage, LLC. Nature of suit: 11 (Recovery of money/property - 542 turnover of property).
02/10/2026
9
Motion for Relief from Stay or, in the alternative, for Adequate Protection re: nine refrigerated trailers.
Filed by Creditor Peachline Equipment Finance, Inc. Fee amount $199.
02/10/2026
10
Certificate of Service re [9] Motion for Relief from Stay, served 2/10/2026.
02/12/2026
11
Notice of Hearing re [9] Motion for Relief from Stay. Hearing to be held on 3/19/2026 at 10:00 AM,
Courtroom 1402. Responses due by 3/12/2026. (tm)
02/19/2026
12
Monthly Operating Report for period ending 1/31/2026. Filed by Debtor.

--- page 8 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 8
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21519-jp
Chosewood Print & Finishing, Inc.
Assigned to
Judge Janet Papadakis
Chapter
7
Petition date
12/11/2025 (involuntary)
Debtor
Chosewood Print & Finishing, Inc., 1280 Chosewood Park Dr SE, Atlanta, GA 30315
Trustee
Graciela Spencer, Chapter 7 Trustee
Petitioning creditors
Delta Paper Supply Corp.; Inkworks South, LLC; Corporate Plate & Die Co.
Asset / type
Involuntary; asset; corporation; leases press building and three presses
Filing Date
#
Docket Text
12/11/2025
1
Chapter 7 Involuntary Petition Against a Non-Individual. Filed by Delta Paper Supply Corp., Inkworks
South, LLC, and Corporate Plate & Die Co.
12/12/2025
2
Summons to Debtor in Involuntary Case Issued on 12/12/2025. Date answer due 1/2/2026.
12/31/2025
3
Answer to [1] Involuntary Petition; Request for Trial on Contested Petition. Filed by Alleged Debtor.
01/29/2026
Trial on Contested Involuntary Petition Held. Alleged Debtor announced withdrawal of opposition.
02/05/2026
4
Order for Relief under Chapter 7. Debtor to file schedules and statements within 14 days. Signed and
entered on 2/5/2026.
02/05/2026
5
Notice of Appointment of Chapter 7 Trustee. Graciela Spencer appointed.
02/09/2026
6
Notice of Chapter 7 Bankruptcy Case - Proof of Claim Deadline Set (Form 309D). 341 meeting to be
held on 3/11/2026 at 11:00 AM.
02/11/2026
7
BNC Certificate of Mailing - Meeting of Creditors. Notice Date 02/11/2026. (Related Doc [6])
02/12/2026
8
Trustee's Motion under 11 U.S.C. 365(d)(1) to Extend Time to Assume or Reject Equipment Leases
(Heidelberg press, two finishing lines). Hearing to be held on 3/12/2026 at 10:00 AM, Courtroom 1402.
Responses due by 3/5/2026. Filed by Trustee.
02/19/2026
9
Schedules A/B, D, E/F, G and H; Statement of Financial Affairs. Schedule G lists lease of 1280
Chosewood Park Dr SE (landlord: Grantfield Industrial, LLC). Filed by Debtor.

--- page 9 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 9
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 25-21560-jp
Rosa Patterson
Assigned to
Judge Janet Papadakis
Chapter
7
Date filed
12/19/2025
Debtor
Rosa Patterson, Decatur, GA 30032; SSN xxx-xx-4471
Debtor's counsel
Law Office of Keel & Marsh
Trustee
Graciela Spencer, Chapter 7 Trustee
Asset / type
Voluntary; individual; no-asset at filing
Filing Date
#
Docket Text
12/19/2025
1
Chapter 7 Voluntary Petition for Individual. Filed by Rosa Patterson.
12/22/2025
2
Notice of Chapter 7 Bankruptcy Case - No Proof of Claim Deadline (Form 309A). 341 meeting to be
held on 1/22/2026 at 9:00 AM.
12/24/2025
3
BNC Certificate of Mailing - Meeting of Creditors. Notice Date 12/24/2025.
01/02/2026
4
Schedules A/B, C, D, E/F, G, H, I and J; Statement of Financial Affairs; Form 122A-1. Filed by Debtor.
01/22/2026
5
Meeting of Creditors Not Concluded. Continued to 2/19/2026 at 9:00 AM; debtor to produce tax returns
and closing statement. Filed by Trustee.
02/03/2026
6
Trustee's Motion for Turnover of Books, Records and Proceeds of Sale of Lot 9, Gresham Rd. Hearing to
be held on 3/10/2026 at 9:30 AM, Courtroom 1402. Responses due by 3/3/2026. Filed by Trustee.
02/10/2026
7
Trustee's Notice of Assets and Request for Notice to Creditors. Filed by Trustee.
02/10/2026
8
Notice to Creditors of Need to File Proof of Claim Due to Recovery of Assets (Form 2040).
02/12/2026
9
Motion to Extend Time to File a Complaint Objecting to Discharge under 11 U.S.C. 727. Filed by
Trustee; joined by the United States Trustee.
02/12/2026
10
BNC Certificate of Mailing. Notice Date 02/12/2026. (Related Doc [8]) Notice mailed 02/12/2026 to 41
recipients.
02/19/2026
11
Meeting of Creditors Not Concluded. Continued to 3/12/2026 at 9:00 AM. Debtor's sister's records still
outstanding. Filed by Trustee.
02/19/2026
12
Order Granting [9] Motion. The time within which the Chapter 7 Trustee and the United States Trustee
may file a complaint objecting to the Debtor's discharge under 11 U.S.C. 727 is extended through and
including 5/22/2026. Signed and entered on 2/19/2026.

--- page 10 of 13 ---
Docket reports - main cases - run 02/20/2026 5:12 PM
Page 10
United States Bankruptcy Court
Piedmont District of Georgia (Atlanta)
Bankruptcy Petition #: 26-20014-jp
Kettle & Loom Bakehouse, LLC
Assigned to
Judge Janet Papadakis
Chapter
11
Date filed
01/06/2026
Debtor
Kettle & Loom Bakehouse, LLC, 1141 Memorial Dr SE, Atlanta, GA 30316
Debtor's counsel
Corley Nance LLC
Subchapter V trustee
appointed 02/13/2026
Asset / type
Voluntary; asset; small business: Yes; Subchapter V: Yes (elected 02/12/2026); leases bakery
premises
341 meeting
02/05/2026 (concluded)
Filing Date
#
Docket Text
01/06/2026
1
Chapter 11 Voluntary Petition for Non-Individual. Debtor does not elect to proceed under Subchapter V.
Filed by Kettle & Loom Bakehouse, LLC.
01/08/2026
2
Notice of Chapter 11 Bankruptcy Case. 341 meeting to be held on 2/5/2026 at 2:00 PM. (Form 309F1)
01/10/2026
3

… (the rest is in the original file)
```

## email\_clerk\_load\_and\_closures\_2026-02-20.eml

[Open the file](inputs/email_clerk_load_and_closures_2026-02-20.eml) · email, 1 KB

```
From: Agnieszka Estrada <aestrada@piedmontbankruptcy.org>
To: All Chambers <allchambers@piedmontbankruptcy.org>
Date: Fri, 20 Feb 2026 09:15:40 -0500
Subject: Monday load, mailing, and spring schedule

Good morning all,

1. The next CalDesk load runs Monday, February 23 at 4:00 PM. Anything in it goes to the BNC overnight and is mailed Tuesday, February 24. After that the next load is Monday, March 2, mailed March 3.

2. Thank you to everyone who worked the phones over Presidents' Day week.

3. The Governor has proclaimed Friday, April 3 a State Holiday, and state offices and the state courts will be closed. We are open. The intake counter keeps normal hours that day, CM/ECF is up as always, and staff who want the day off should put in for leave as usual. Our next closure is Memorial Day, May 25.

4. Parking deck, levels 2 and 3, resurfacing the week of March 16.

Agnieszka Estrada
Operations Manager, Office of the Clerk
United States Bankruptcy Court, Piedmont District of Georgia
```

## email\_peachline\_tidewell\_2026-02-19.eml

[Open the file](inputs/email_peachline_tidewell_2026-02-19.eml) · email, 1 KB

```
From: "Hollister Quaid LLP", Creditors' Rights <creditors@hollisterquaid.com>
To: Chambers Papadakis <chambers_papadakis@piedmontbankruptcy.org>
Cc: Brantley Oakes & Finch LLP <tidewell@brantleyoakes.com>
Date: Thu, 19 Feb 2026 11:41:05 -0500
Subject: Tidewell Produce, 25-21507: Peachline stay relief, 3/19 hearing

Chambers,

We represent Peachline Equipment Finance on Dkt 9 (the nine reefer trailers). We received the notice for March 19.

To save everyone some trouble: Peachline would be content with March 19 provided the Debtor brings the January and February adequate protection payments current, in cleared funds, by close of business on March 2. Debtor's counsel tells us they are "working on it". If that happens we will file something confirming it.

Thank you for your help.

Hollister Quaid LLP
Counsel for Peachline Equipment Finance, Inc.
```

## email\_ust\_ormewood\_2026-02-18.eml

[Open the file](inputs/email_ust_ormewood_2026-02-18.eml) · email, 1 KB

```
From: Douglas Espinoza <despinoza@ustp-piedmont.org>
To: Chambers Papadakis <chambers_papadakis@piedmontbankruptcy.org>
Cc: "Tarrant & Loomis", "P.C." <ormewood@tarrantloomis.com>
Date: Wed, 18 Feb 2026 16:07:22 -0500
Subject: Ormewood Linen Service, 25-21288: motion to dismiss or convert (Dkt 42)

Good afternoon,

Following up on our motion filed February 11. I gather the judge is out the week of March 9.

The United States Trustee consents to a continuance of the hearing under section 1112(b)(3), for the specific period through and including March 20, 2026. We do not consent to anything later. The debtor still has no general liability coverage.

We served the motion on the debtor, its counsel and the parties who asked for notice. We have not given notice of a hearing to the full creditor matrix because there is no date yet. We understand the clerk will do that once you set it.

Debtor's counsel is copied.

Douglas Espinoza
Trial Attorney, Office of the United States Trustee
```
