# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Out-time checker design note.docx

[Open the file](output/Out-time%20checker%20design%20note.docx) · Word document, 40 KB

**To:** Abigail Ramos, Eric Ferguson, Stephanie Henry. **From:** Technical Training. **Work order:** TT-2026-0163. **Version:** 1.0, for the Sunday 26 April push.

The checker is built. On Material Control’s 20 cards its answers match a separate calculation from the cards and the probe export: 8 YES, 7 NO, 1 NOT YET, 4 HOLD. It should not go on the tablets until the first two items below are done. As it stands, its freezer record ends on 16 April at 06:00, so it will stop giving answers on 30 April.

#### To settle before it goes live

| **Who**                       | **What**                                                                                                                                                         | **What I recommend**                                                                                                                    |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Abigail, with Glenda Morrison | **A fresh freezer export by Friday noon**, and a named person to do it every week. Without it the page stops on 30 April, less than four days after it goes out. | Material Control runs it Friday morning, with a backup. Abigail is shown as page owner (IT-STD-212, 6). Please confirm.                 |
| Stephanie, with Glenda        | **F-3 was warm from Sun 12 April 23:45 to Mon 13 April 04:15.** That counts 5 h. None of the 20 cards mentions it. It turns card 7 from yes to no.               | Confirm there was a notice. Re-check any card stamped since then for a package that was in F-3.                                         |
| Glenda                        | The export starts on 1 January. A package in a freezer since before then, with no later stamp, gets a HOLD because its freezer hours can’t be shown.             | Run one export back to April 2025, so good material is not held for this.                                                               |
| Stephanie                     | A departure that shortens a limit in midweek can’t reach the tablets until Sunday. Until then the page could say yes wrongly.                                    | Start such a departure after the next push, or have Plant Systems walk the USB stick round first.                                       |
| Eric                          | Two things the page has to trust: the last MC-stamped total, and the yellow notice on the door for days after the freezer record ends.                           | Accept both. The stamp is a full re-add (6.6), and all the stamped totals Linh and Glenda re-added were right.                          |
| Abigail, with Tuan Hawkins    | It was tested in a desktop Chromium at tablet page size. It has not been on a tablet or used with gloves.                                                        | Try it on one tablet with five technicians and time them. Check that it picks up a new file by itself: it reloads every hour when idle. |

#### What it does

The technician taps one of the three questions, then copies boxes from the card onto large buttons. A picture of the card shows which box to read. The answer fills the top of the screen, with the day and time it runs out. Below it are the next steps and the hours line by line, each with its PS-4417 paragraph.

**Colors.** Green is YES. Amber is NO or NOT YET, and the material is still good. Red is HOLD, the same as the red tag, and nothing else. It gives the right phone number for the hour. It covers all nine materials, kits, extended labels, missing entries, and parts with several materials, where the first limit to run out governs.

**It leaves out** material not in PS-4417, shorter lives set by a drawing or contract (1.3), and any check of the stamped total itself. It keeps no record of any check. The card stays the record.

**Time.** Using Linh’s timings, a card with one line below the stamp takes about 60 seconds and one with two lines about 85. Pulls after the record ends add a look at the freezer door. A kit that needs its roll card takes close to 2 minutes, and a four-material part close to 4.

#### What people asked for, and what I decided

| **Asked for**                                    | **Decision**                | **Why**                                                                                                                                                                                                                                                |
|--------------------------------------------------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One big screen (Timothy)                         | **Yes**, three colors       | A plain red “no” would send good material to hold. Six NCRs were good material scrapped or held, at \$178,700 of the \$586,000 total.                                                                                                                  |
| Lead override (Timothy)                          | **No**                      | Only Material Review can release (4.4). At 2 a.m. a NO still gives a step that works: back in the freezer if it can go, or Autoclave Scheduling, who cover all shifts. A HOLD gives the inspector, ext. 4475, and the F-4 shelf, where it stops aging. |
| Key the last total (Timothy)                     | **Last stamped total only** | Of 27 cards with unstamped totals, 11 were wrong, most of them low.                                                                                                                                                                                    |
| Every line, every time (Eric)                    | **Lines after the stamp**   | A median card has 8 lines, about 3 minutes of keying. People gave up at about 90 seconds.                                                                                                                                                              |
| Remember the last roll (Timothy)                 | **No**                      | Tablets are shared. Entries clear after 3 minutes untouched, and answers after 5.                                                                                                                                                                      |
| Paragraph and hours shown (Eric)                 | **Yes**                     | Both are on every answer.                                                                                                                                                                                                                              |
| Lesson and quiz first (Carol)                    | **No**                      | It would come before every check, and the tablets can’t keep names or records (IT-STD-212, 5). Carol will need another record for the corrective action.                                                                                               |
| Hold if it can’t tell, not otherwise (Stephanie) | **Yes**                     | A blank box is worked through if the spec allows it. A missing last ply is a HOLD only if the limit has already passed (cards 18 and 19).                                                                                                              |

**The NCRs are not mostly arithmetic.** Reading the 31 coded that way, 9 are adding mistakes, 9 are kits without the roll’s hours, 9 are jobs that could not finish in time, 3 are missing freezer hours, and 1 is good material scrapped. That is why the page asks for the planned last ply and cure, and why it will not start a kit at zero.

**How it could still say yes wrongly (Eric).** A box is copied wrong from the card. A freezer goes warm after the record ends and no notice is on the door. A midweek departure has not reached the tablets. A stamped total is wrong. Every answer shows what was entered, and any line can be tapped and fixed.

**What I assumed.** A package whose last removal is not written can’t be shown to be thawed, so it is a HOLD for layup. If the freezer on a line can’t be read, the longest warm time of any freezer is counted. The missing hour on 8 March is the clock change, not a recording gap.

#### How it is kept current

**Every Friday, before noon.** On a PC, open the file and add **\#update** to the end of the address. Choose the freezer export. The page lists every warm period and recording gap, and saves a new copy to send to Plant Systems. If a Sunday is missed, the page warns from day 10 and stops on day 14, because that is when door notices start coming down.

**When Rev K or a departure changes.** M&P gives the change to the page owner, who edits the table at the top of the file, then runs the 20 cards again. K-03 ends by itself on 30 April. K-04 asks for the batch number.

#### Setting the clock for a check

On a PC, open the file, add **\#setclock** to the end of the address and press Enter. Pick the date and time. A striped bar on every screen says it is not for use on material. A technician can’t get there, because the kiosk has no address bar and no button leads to it. Closing the page ends it.

## out-time-checker.html

[Open the file](output/out-time-checker.html) · web page, 66 KB

```
Out-time checker
```

## release\_check\_cards.xlsx

[Open the file](output/release_check_cards.xlsx) · Excel workbook, 21 KB

**Sheet: Checks**

| No. | Question | Check as of | Job or part | Card(s) | Planned last ply | Planned start of cure | Tool answer | Last ply by | Cure started by | What the technician is told to do next |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Can I lay this up now? | 2026-04-14 07:30 | Ply package, inboard flap skin 4471-21 LH | R-10418 | 2026-04-16 13:00 | 2026-04-17 04:00 | YES | 2026-04-20 16:00 | 2026-05-10 16:00 | You can lay this up now.<br>1. Last ply down by Mon Apr 20, 16:00. Write the time of the last ply on the traveler.<br>2. Cure has to start by Sun May 10, 16:00. Tell your cell lead that date.<br>3. This answer covers this card only. Check every other material in the part. |
| 2 | Can I lay this up now? | 2026-04-14 09:00 | Access door 4480-07, 2 of 3 | K-5530 | 2026-04-15 11:00 | 2026-04-16 02:00 | NO | 2026-04-15 04:00 | 2026-04-26 04:00 | Not for this job. The material is still good.<br>1. Do not start this layup with it.<br>2. Offer it to Material Control, ext. 4410, for a shorter job: last ply by Wed Apr 15, 04:00, cure by Sun Apr 26, 04:00.<br>3. Keep it out of the freezer. It is too late to go back in. Tell them 19 h are left to … |
| 3 | Can I lay this up now? | 2026-04-14 07:00 | Fairing 4466-03 | R-10502 | 2026-04-14 22:00 | 2026-04-15 18:00 | NOT YET | 2026-04-21 13:30 | 2026-05-01 13:30 | Still thawing. Keep the bag sealed.<br>1. Keep the bag sealed until Tue Apr 14, 12:30, and until the outside is dry. Both.<br>2. No heat, fans or hot tools.<br>3. Then lay up. Last ply down by Tue Apr 21, 13:30, cure started by Fri May 1, 13:30.<br>4. This answer covers this card only. Check every … |
| 4 | Can I lay this up now? | 2026-04-14 12:30 | Spar web doubler 4471-58 | R-10296 | 2026-04-15 13:30 | 2026-04-15 23:00 | NO | 2026-04-15 08:00 | 2026-04-26 08:00 | Not for this job. The material is still good.<br>1. Do not start this layup with it.<br>2. Offer it to Material Control, ext. 4410, for a shorter job: last ply by Wed Apr 15, 08:00, cure by Sun Apr 26, 08:00.<br>3. Keep it out of the freezer. It is too late to go back in. Tell them 19 h are left to … |
| 5 | Is the laid-up part good for its slot? | 2026-04-14 10:00 | Rib 4471-33 RH, bagged on tool T-118 | R-10440 |   | 2026-04-16 06:00 | YES | 2026-04-09 15:00 | 2026-04-29 15:00 | Still good for its slot.<br>1. Keep it on the tool, ready for Thu Apr 16, 06:00.<br>2. If the slot moves, cure still has to start by Wed Apr 29, 15:00. If the new slot is later than that, call Autoclave Scheduling, ext. 4432. |
| 6 | Is the laid-up part good for its slot? | 2026-04-14 14:45 | Outboard flap panel 4472-01 LH, honeycomb core, bagged on tool T-204 | R-10521, R-10488, R-10509, P-2207 |   | 2026-04-15 18:00 | NO | All met:<br>25-02: Fri 4/10 05:00<br>21-10: Thu 4/16 18:30<br>23-05: Sat 4/18 15:00<br>23-20: Sun 4/12 08:00 | 2026-04-15 05:00 | Still good, but this slot is too late.<br>1. Call Autoclave Scheduling, ext. 4432 (all shifts). Ask for an earlier load that starts cure by Wed Apr 15, 05:00.<br>2. Leave the part on its tool. It is not on hold. Do not strip it.<br>3. Check again with the new slot. If Wed Apr 15, 05:00 passes … |
| 7 | Can I lay this up now? | 2026-04-14 09:00 | Nacelle chine bond 4490-12 | R-10455 | 2026-04-15 21:00 | 2026-04-16 09:00 | NO | 2026-04-15 20:00 | 2026-04-20 20:00 | Not for this job. The material is still good.<br>1. Do not start this layup with it.<br>2. Offer it to Material Control, ext. 4410, for a shorter job: last ply by Wed Apr 15, 20:00, cure by Mon Apr 20, 20:00.<br>3. Or put it back in a freezer by Tue Apr 14, 16:00. Write the return on the … |
| 8 | Can I lay this up now? | 2026-04-14 12:30 | Radome blank 4466-11 | R-10431 | 2026-04-16 09:00 | 2026-04-17 02:00 | YES | 2026-04-18 16:00 | 2026-04-28 16:00 | You can lay this up now.<br>1. Last ply down by Sat Apr 18, 16:00. Write the time of the last ply on the traveler.<br>2. Cure has to start by Tue Apr 28, 16:00. Tell your cell lead that date.<br>3. This answer covers this card only. Check every other material in the part. |
| 9 | Can this go back in the freezer? | 2026-04-14 15:20 | Left over after 4471-21 RH | R-10361 |   |   | NO | 2026-04-16 04:00 | 2026-05-06 04:00 | Keep it out. The material is still good.<br>1. Keep it out of the freezer. Tell Material Control, ext. 4410, when they open Wed Apr 15, 06:00: 36 h are left to last ply. Do not scrap it.<br>2. Use it on a job with the last ply by Thu Apr 16, 04:00 and cure by Wed May 6, 04:00. |
| 10 | Can I lay this up now? | 2026-04-14 09:10 | Stringer run-out 4471-72 | K-5541 | 2026-04-14 21:00 | 2026-04-15 19:00 | HOLD | 2026-04-14 08:30 | On hold | Too late to lay this up.<br>1. Fill in a red hold tag (WA-1199) and put it on the package.<br>2. Call Material Control, ext. 4410. No answer: shift quality inspector, ext. 4475.<br>3. Bag it and put it on the hold shelf in freezer F-4, so it stops aging. Write the return on the card.<br>4. Do not … |
| 11 | Can I lay this up now? | 2026-04-14 10:15 | Bonded bracket set 4490-31 | R-10244 | 2026-04-14 23:00 | 2026-04-15 20:00 | YES | 2026-04-15 10:00 | 2026-04-22 22:00 | You can lay this up now.<br>1. Last ply down by Wed Apr 15, 10:00. Write the time of the last ply on the traveler.<br>2. Cure has to start by Wed Apr 22, 22:00. Tell your cell lead that date.<br>3. This answer covers this card only. Check every other material in the part. |
| 12 | Can I lay this up now? | 2026-04-15 16:30 | Exhaust shroud 4495-02 | R-10533 | 2026-04-17 22:00 | 2026-04-30 15:00 | YES | 2026-04-19 04:00 | 2026-04-30 23:59 | You can lay this up now.<br>1. Last ply down by Sun Apr 19, 04:00. Write the time of the last ply on the traveler.<br>2. Cure has to start by Thu Apr 30, 23:59. Tell your cell lead that date.<br>3. WMS 21-55: the 408 h limit needs cure to start by Thu Apr 30, 23:59. If the slot slips past that, the … |
| 13 | Is the laid-up part good for its slot? | 2026-04-14 13:40 | Interior close-out 4455-19, bagged on tool T-087 | R-10310 |   | 2026-04-18 02:00 | NO | 2026-04-15 14:00 | 2026-04-17 23:59 | Still good, but this slot is too late.<br>1. Call Autoclave Scheduling, ext. 4432 (all shifts). Ask for an earlier load that starts cure by Fri Apr 17, 23:59.<br>2. Leave the part on its tool. It is not on hold. Do not strip it.<br>3. Check again with the new slot. If Fri Apr 17, 23:59 passes … |
| 14 | Can I lay this up now? | 2026-04-14 07:15 | Access door 4480-07, 3 of 3 | K-5602 | 2026-04-17 15:00 | 2026-04-18 10:00 | YES | 2026-04-20 01:30 | 2026-05-01 01:30 | You can lay this up now.<br>1. Last ply down by Mon Apr 20, 01:30. Write the time of the last ply on the traveler.<br>2. Cure has to start by Fri May 1, 01:30. Tell your cell lead that date.<br>3. This answer covers this card only. Check every other material in the part. |
| 15 | Can this go back in the freezer? | 2026-04-14 11:05 | Left over after 4472-01 RH | P-2211 |   |   | NO | 2026-04-16 23:00 | 2026-04-19 23:00 | Keep it out. The material is still good.<br>1. Keep it out of the freezer. Tell Material Control, ext. 4410: 59 h are left to last ply. Do not scrap it.<br>2. Use it on a job with the last ply by Thu Apr 16, 23:00 and cure by Sun Apr 19, 23:00. |
| 16 | Is the laid-up part good for its slot? | 2026-04-14 08:45 | Lower fairing 4466-08, bagged on tool T-131 | R-10515, R-10493 |   | 2026-04-15 06:00 | HOLD | 2026-04-12 11:00 | On hold | The last ply went down too late.<br>1. Fill in a red hold tag (WA-1199) and put it on the part.<br>2. Call Material Control, ext. 4410. No answer: shift quality inspector, ext. 4475.<br>3. Leave the part on its tool, under vacuum.<br>4. Do not cut it up, strip it or throw it away. Hold is not scrap. |
| 17 | Can I lay this up now? | 2026-04-14 10:00 | Rib cap 4471-35 | K-5588 | 2026-04-15 15:00 | 2026-04-16 11:00 | HOLD | On hold | On hold | The bag was opened before thaw was done.<br>1. Fill in a red hold tag (WA-1199) and put it on the package.<br>2. Call Material Control, ext. 4410. No answer: shift quality inspector, ext. 4475.<br>3. Bag it and put it on the hold shelf in freezer F-4, so it stops aging. Write the return on the … |
| 18 | Is the laid-up part good for its slot? | 2026-04-14 16:20 | Interior panel 4455-26, bagged on tool T-092 | R-10526 |   | 2026-04-16 14:00 | HOLD | 2026-04-13 15:00 | On hold | Can't show the last ply was in time.<br>1. Fill in a red hold tag (WA-1199) and put it on the part.<br>2. Call the shift quality inspector, ext. 4475. Tell them the last ply time is not on the traveler.<br>3. Leave the part on its tool, under vacuum.<br>4. Do not cut it up, strip it or throw it … |
| 19 | Is the laid-up part good for its slot? | 2026-04-14 16:25 | Interior panel 4455-27, bagged on tool T-093 | R-10527 |   | 2026-04-16 14:00 | YES | 2026-04-15 10:00 | 2026-04-20 10:00 | Still good for its slot.<br>1. Keep it on the tool, ready for Thu Apr 16, 14:00.<br>2. If the slot moves, cure still has to start by Mon Apr 20, 10:00. If the new slot is later than that, call Autoclave Scheduling, ext. 4432.<br>3. The last ply time of WMS 21-30 is missing. Write on the traveler … |
| 20 | Can this go back in the freezer? | 2026-04-14 13:50 | Left over after 4490-28 | R-10498 |   |   | YES | Not needed: hours stop when it goes back in | Not needed: hours stop when it goes back in | It can go back in the freezer.<br>1. Put it in a freezer by Wed Apr 15, 14:30.<br>2. Write the date, time and freezer on the card when it goes in. Have Material Control stamp it.<br>3. Next time it comes out it needs the full 4 h thaw again. |

**Sheet: Cards**

| No. | Card | Role | Material | Batch | Package | Net weight, lb | Label expiry | Extension label | Received into freezer | First freezer | Cut from roll | Cut at | Bag opened | Outside of bag | Last ply placed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R-10418 | On the bench | WMS 21-10 | 7F2231 | Roll, prepreg | 64.5 | 2026-09-22 |   | 2026-01-06 11:20 | F-1 |   |   | Still sealed | Dry |   |
| 2 | R-10377 | Parent roll card | WMS 21-14 | FB60812 | Roll, prepreg | 22 | 2026-10-30 |   | 2026-01-08 13:10 | F-3 |   |   |   |   |   |
| 2 | K-5530 | On the bench | WMS 21-14 | FB60812 / R-10377 | Kit | 9.2 | 2026-10-30 |   |   |   | R-10377 | 2026-03-26 02:40 | Still sealed | Dry |   |
| 3 | R-10502 | On the bench | WMS 21-40 | GE118-904 | Roll, prepreg | 62 | 2027-01-18 |   | 2026-02-02 13:40 | F-4 |   |   | Still sealed | Dry |   |
| 4 | R-10296 | On the bench | WMS 21-14 | FB60655 | Roll, prepreg | 18.4 | 2026-07-11 |   | 2026-01-05 10:15 | F-4 |   |   | Still sealed | Dry |   |
| 5 | R-10440 | On the bench | WMS 21-10 | 7F2233 | Roll, prepreg | 41 | 2026-11-04 |   | 2026-01-20 12:40 | F-2 |   |   | Laid |   | 2026-04-09 14:20 |
| 6 | R-10521 | On the bench | WMS 25-02 | SF-0331 | Film roll | 12 | 2026-08-30 |   | 2026-03-02 13:30 | F-4 |   |   | Laid |   | 2026-04-09 10:00 |
| 6 | R-10488 | On the bench | WMS 21-10 | 7F2240 | Roll, prepreg | 66 | 2026-12-12 |   | 2026-01-27 12:00 | F-1 |   |   | Laid |   | 2026-04-12 09:30 |
| 6 | R-10509 | On the bench | WMS 23-05 | FA5-2217 | Film roll | 8 | 2026-08-15 |   | 2026-02-10 11:40 | F-2 |   |   | Laid |   | 2026-04-12 15:45 |
| 6 | P-2207 | On the bench | WMS 23-20 | CS20-0118 | Sheet pack | 2.4 | 2026-07-09 |   | 2026-03-09 10:30 | F-4 |   |   | Laid |   | 2026-04-10 18:10 |
| 7 | R-10455 | On the bench | WMS 23-05 | FA5-2209 | Film roll | 6.5 | 2026-06-30 |   | 2026-01-22 12:30 | F-3 |   |   | Still sealed | Dry |   |
| 8 | R-10431 | On the bench | WMS 21-40 | GE118-877 | Roll, prepreg | 38.5 | 2026-12-02 |   | 2026-01-14 13:00 | F-2 |   |   | Still sealed | Dry |   |
| 9 | R-10361 | On the bench | WMS 21-10 | 7F2228 | Roll, prepreg | 71 | 2026-08-19 |   | 2026-01-05 13:30 | F-1 |   |   | 2026-04-13 20:15 |   |   |
| 10 | R-10402 | Parent roll card | WMS 21-10 | 7F2216 | Roll, prepreg | 12 | 2026-09-03 |   | 2026-01-08 10:10 | F-1 |   |   |   |   |   |
| 10 | K-5541 | On the bench | WMS 21-10 | 7F2216 / R-10402 | Kit | 14 | 2026-09-03 |   |   |   | R-10402 | 2026-03-25 19:45 | Still sealed | Dry |   |
| 11 | R-10244 | On the bench | WMS 23-07 | FA7-1180 | Film roll | 5.1 | 2026-03-31 | 2026-07-31 | 2026-01-05 11:00 | F-2 |   |   | Still sealed | Dry |   |
| 12 | R-10533 | On the bench | WMS 21-55 | BT-4410 | Roll, prepreg | 31 | 2026-09-10 |   | 2026-03-24 09:40 | F-1 |   |   | Still sealed | Dry |   |
| 13 | R-10310 | On the bench | WMS 21-30 | PH-7702 | Roll, prepreg | 29 | 2026-04-17 |   | 2026-01-05 14:30 | F-4 |   |   | Laid |   | 2026-04-14 11:10 |
| 14 | R-10470 | Parent roll card | WMS 21-14 | FB60840 | Roll, prepreg | 47 | 2026-12-20 |   | 2026-01-27 12:45 | F-2 |   |   |   |   |   |
| 14 | K-5602 | On the bench | WMS 21-14 | FB60840 / R-10470 | Kit | 6.3 | 2026-12-20 |   |   |   | R-10470 | 2026-04-14 06:30 | Still sealed | Dry |   |
| 15 | P-2211 | On the bench | WMS 23-20 | CS20-0122 | Sheet pack | 3.1 | 2026-07-30 |   | 2026-03-23 10:30 | F-3 |   |   | 2026-04-14 08:15 |   |   |
| 16 | R-10515 | On the bench | WMS 25-02 | SF-0327 | Film roll | 9 | 2026-08-09 |   | 2026-02-24 13:30 | F-1 |   |   | Laid |   | 2026-04-12 13:25 |
| 16 | R-10493 | On the bench | WMS 21-40 | GE118-899 | Roll, prepreg | 44 | 2026-12-28 |   | 2026-02-02 14:00 | F-4 |   |   | Laid |   | 2026-04-13 21:20 |
| 17 | R-10428 | Parent roll card | WMS 21-14 | FB60829 | Roll, prepreg | 35 | 2026-11-18 |   | 2026-01-13 10:10 | F-3 |   |   |   |   |   |
| 17 | K-5588 | On the bench | WMS 21-14 | FB60829 / R-10428 | Kit | 12.6 | 2026-11-18 |   |   |   | R-10428 | 2026-04-07 14:50 | 2026-04-14 08:10 |   |   |
| 18 | R-10526 | On the bench | WMS 21-30 | PH-7719 | Roll, prepreg | 26 | 2026-08-28 |   | 2026-03-03 12:50 | F-4 |   |   | Laid |   | Not written on traveler |
| 19 | R-10527 | On the bench | WMS 21-30 | PH-7719 | Roll, prepreg | 27.5 | 2026-08-28 |   | 2026-03-03 12:50 | F-1 |   |   | Laid |   | Not written on traveler |
| 20 | R-10498 | On the bench | WMS 23-07 | FA7-1204 | Film roll | 7 | 2026-07-22 |   | 2026-02-03 12:00 | F-4 |   |   | 2026-04-14 09:05 |   |   |

… (more columns in the original file)

**Sheet: Card lines**

| No. | Card | Line | Out | In | Into freezer | Total written, h | MC stamp | Where used, remarks |
|---|---|---|---|---|---|---|---|---|
| 1 | R-10418 | 1 | 2026-01-05 23:30 | 2026-01-06 11:20 | F-1 | 12 | MC 1/6 11:32 GM | Receiving insp. |
| 1 | R-10418 | 2 | 2026-02-03 06:05 | 2026-02-03 13:45 | F-1 | 20 | MC 2/3 13:57 GM | Cell 2 |
| 1 | R-10418 | 3 | 2026-03-05 05:50 | 2026-03-06 07:35 | F-1 | 46 | MC 3/6 07:47 GM | Cell 2 |
| 1 | R-10418 | 4 | 2026-03-23 10:15 | 2026-03-24 06:10 | F-1 | 71 | MC 3/24 06:22 GM | Cell 4, incl. 5 h F-1 notice 3/17 |
| 1 | R-10418 | 5 | 2026-04-13 15:00 |   |   |   |   | Cell 2 |
| 2 | R-10377 | 1 | 2026-01-08 01:30 | 2026-01-08 13:10 | F-3 | 12 | MC 1/8 13:22 GM | Receiving insp. |
| 2 | R-10377 | 2 | 2026-01-20 05:55 | 2026-01-21 13:45 | F-3 | 44 | MC 1/21 13:57 GM | Cell 1 |
| 2 | R-10377 | 3 | 2026-02-10 05:00 | 2026-02-12 12:45 | F-3 | 100 | MC 2/12 12:57 GM | Cell 3 |
| 2 | R-10377 | 4 | 2026-03-10 22:30 | 2026-03-12 13:25 | F-3 | 151 | MC 3/12 13:37 GM | Cell 1, incl. 12 h F-3 notice 2/28 |
| 2 | R-10377 | 5 | 2026-03-24 14:00 |   |   |   |   | Cutting, all remaining cut to kits |
| 2 | K-5530 | 1 | 2026-03-26 02:40 | 2026-03-27 00:25 | F-2 | 22 |   | Cut, staged, frozen |
| 2 | K-5530 | 2 | 2026-04-14 05:00 |   |   |   |   | Cell 3 |
| 3 | R-10502 | 1 | 2026-02-02 03:00 | 2026-02-02 13:40 | F-4 | 11 | MC 2/2 13:52 GM | Receiving insp. |
| 3 | R-10502 | 2 | 2026-02-26 06:10 | 2026-02-27 12:55 | F-4 | 42 | MC 2/27 13:07 GM | Cell 5 |
| 3 | R-10502 | 3 | 2026-04-13 22:30 |   |   |   |   | Cell 5 |
| 4 | R-10296 | 1 | 2026-01-04 23:00 | 2026-01-05 10:15 | F-4 | 12 | MC 1/5 10:27 GM | Receiving insp. |
| 4 | R-10296 | 2 | 2026-01-13 06:00 | 2026-01-15 13:40 | F-4 | 68 | MC 1/15 13:52 GM | Cell 2 |
| 4 | R-10296 | 3 | 2026-02-03 05:45 | 2026-02-06 13:35 | F-4 | 148 | MC 2/6 13:47 GM | Cell 2, tool repair |
| 4 | R-10296 | 4 | 2026-03-10 22:00 | 2026-03-12 12:30 | F-4 | 187 | MC 3/12 12:42 GM | Cell 6 |
| 4 | R-10296 | 5 | 2026-03-31 15:20 | 2026-04-01 02:55 | F-4 | 197 |   | Cell 6 |
| 4 | R-10296 | 6 | 2026-04-14 06:00 |   |   |   |   | Cell 2 |
| 5 | R-10440 | 1 | 2026-01-20 01:50 | 2026-01-20 12:40 | F-2 | 11 | MC 1/20 12:52 GM | Receiving insp. |
| 5 | R-10440 | 2 | 2026-02-17 06:00 | 2026-02-18 11:40 | F-2 | 41 | MC 2/18 11:52 GM | Cell 1 |
| 5 | R-10440 | 3 | 2026-03-11 04:30 | 2026-03-11 23:20 | F-1 | 60 |   | Cell 1 |
| 5 | R-10440 | 4 | 2026-04-02 08:00 |   |   |   |   | Cell 1 |
| 6 | R-10521 | 1 | 2026-03-02 09:00 | 2026-03-02 13:30 | F-4 | 5 | MC 3/2 13:42 GM | Receiving insp. |
| 6 | R-10521 | 2 | 2026-03-17 06:00 | 2026-03-19 13:50 | F-4 | 61 | MC 3/19 14:02 GM | Cell 4 |
| 6 | R-10521 | 3 | 2026-03-31 07:50 | 2026-03-31 12:35 | F-4 | 66 | MC 3/31 12:47 GM | Cell 4 |
| 6 | R-10521 | 4 | 2026-04-08 14:00 |   |   |   |   | Cell 4 |
| 6 | R-10488 | 1 | 2026-01-27 01:10 | 2026-01-27 12:00 | F-1 | 11 | MC 1/27 12:12 GM | Receiving insp. |
| 6 | R-10488 | 2 | 2026-03-18 06:00 | 2026-03-19 13:40 | F-1 | 48 | MC 3/19 13:52 GM | Cell 4, incl. 5 h F-1 notice 3/17 |
| 6 | R-10488 | 3 | 2026-04-08 18:30 |   |   |   |   | Cell 4 |
| 6 | R-10509 | 1 | 2026-02-10 06:00 | 2026-02-10 11:40 | F-2 | 6 | MC 2/10 11:52 GM | Receiving insp. |
| 6 | R-10509 | 2 | 2026-03-31 06:05 | 2026-03-31 13:50 | F-2 | 21 | MC 3/31 14:02 GM | Cell 4, incl. 7 h F-2 notice 3/28 |
| 6 | R-10509 | 3 | 2026-04-09 12:00 |   |   |   |   | Cell 4 |
| 6 | P-2207 | 1 | 2026-03-09 07:00 | 2026-03-09 10:30 | F-4 | 4 | MC 3/9 10:42 GM | Receiving insp. |
| 6 | P-2207 | 2 | 2026-04-07 06:00 | 2026-04-07 08:40 | F-4 | 22 | MC 4/7 08:52 GM | Cell 4, not opened, incl. 15 h F-4 notice 4/4 |
| 6 | P-2207 | 3 | 2026-04-10 06:00 |   |   |   |   | Cell 4 |
| 7 | R-10455 | 1 | 2026-01-22 08:45 | 2026-01-22 12:30 | F-3 | 4 | MC 1/22 12:42 GM | Receiving insp. |
| 7 | R-10455 | 2 | 2026-02-09 06:00 | 2026-02-12 13:35 | F-3 | 84 | MC 2/12 13:47 GM | Cell 6 |
| 7 | R-10455 | 3 | 2026-03-09 05:45 | 2026-03-11 06:25 | F-3 | 145 | MC 3/11 06:37 GM | Cell 6, incl. 12 h F-3 notice 2/28 |
| 7 | R-10455 | 4 | 2026-03-24 22:05 | 2026-03-26 00:55 | F-3 | 172 |   | Cell 4 |
| 7 | R-10455 | 5 | 2026-04-08 06:00 | 2026-04-09 05:00 | F-3 | 195 |   | Cell 6 |
| 7 | R-10455 | 6 | 2026-04-14 04:00 |   |   |   |   | Cell 6 |
| 8 | R-10431 | 1 | 2026-01-13 23:15 | 2026-01-14 13:00 | F-2 | 14 | MC 1/14 13:12 GM | Receiving insp. |
| 8 | R-10431 | 2 | 2026-02-11 06:00 | 2026-02-11 13:50 | F-2 | 22 | MC 2/11 14:02 GM | Cell 5 |
| 8 | R-10431 | 3 | 2026-03-24 06:00 | 2026-03-26 13:45 | F-2 | 78 | MC 3/26 13:57 GM | Cell 5 |
| 8 | R-10431 | 4 | 2026-03-29 22:00 | 2026-03-30 00:40 | F-2 | 81 |   | Cell 5, not used |
| 8 | R-10431 | 5 | 2026-04-01 22:00 |   | F-2 | 90 |   | Cell 5, return not written |
| 8 | R-10431 | 6 | 2026-04-03 06:00 | 2026-04-03 15:10 | F-2 | 100 |   | Cell 5 |
| 8 | R-10431 | 7 | 2026-04-14 02:00 |   |   |   |   | Cell 5 |
| 9 | R-10361 | 1 | 2026-01-05 02:00 | 2026-01-05 13:30 | F-1 | 12 | MC 1/5 13:42 GM | Receiving insp. |
| 9 | R-10361 | 2 | 2026-01-27 06:00 | 2026-01-29 13:50 | F-1 | 68 | MC 1/29 14:02 GM | Cell 2 |
| 9 | R-10361 | 3 | 2026-02-17 05:30 | 2026-02-19 14:15 | F-1 | 125 | MC 2/19 14:27 GM | Cell 2 |
| 9 | R-10361 | 4 | 2026-03-26 06:00 | 2026-03-27 13:40 | F-1 | 162 | MC 3/27 13:52 GM | Cell 2, incl. 5 h F-1 notice 3/17 |
| 9 | R-10361 | 5 | 2026-04-07 21:30 | 2026-04-08 05:15 | F-1 | 160 |   | Cell 2 |
| 9 | R-10361 | 6 | 2026-04-13 06:00 |   |   |   |   | Cell 2 |
| 10 | R-10402 | 1 | 2026-01-07 22:00 | 2026-01-08 10:10 | F-1 | 13 | MC 1/8 10:22 GM | Receiving insp. |
| 10 | R-10402 | 2 | 2026-02-04 06:00 | 2026-02-06 13:30 | F-1 | 69 | MC 2/6 13:42 GM | Cell 3 |

… (44 more rows in the original file)

**Sheet: How it was run**

| Out-time checker version 1.0, PS-4417 Rev K, departure list of 13 April 2026, freezer record to 16 April 2026 06:00. |   |   |   |   |   |
|---|---|---|---|---|---|
| Each card was keyed through the tablet screens with the clock set to its "Check as of" time. Open the file on a PC with #setclock at the end of the address. |   |   |   |   |   |
| The same 20 cards were worked out separately from the typed cards and the probe export. Hours and dates agreed on all 20. |   |   |   |   |   |
| On HOLD rows, "Last ply by" is the limit that had already passed; row 17 is on hold because the bag was opened early. Row 6: the part follows the first of its four materials to run out. |   |   |   |   |   |
| No. | Card | Last total written on the card, h | Hours the tool counts before the package last came out | Difference | Where the difference comes from |
| 1 | R-10418 | 71 | 71 | 0 |   |
| 2 | K-5530 | 22 | 217 | 195 | 188 h from roll R-10377 at the cut never carried to the kit; F-2 no record 3/28, 7 h |
| 3 | R-10502 | 42 | 57 | 15 | F-4 warm 4/4, 15 h |
| 4 | R-10296 | 197 | 214 | 17 | Line 5 added 2 h low; F-4 warm 4/4, 15 h |
| 5 | R-10440 | 60 | 65 | 5 | F-1 warm 3/17, 5 h |
| 6 | R-10521 | 66 | 81 | 15 | F-4 warm 4/4, 15 h |
| 6 | R-10488 | 48 | 48 | 0 |   |
| 6 | R-10509 | 21 | 21 | 0 |   |
| 6 | P-2207 | 22 | 22 | 0 |   |
| 7 | R-10455 | 195 | 200 | 5 | F-3 warm 4/12 to 4/13, 5 h. This turns the answer from yes to no |
| 8 | R-10431 | 100 | 130 | 30 | F-2 no record 3/28, 7 h; line 5 return not written, 4/1 22:00 to 4/3 06:00 counts 32 h (6.3), written as 9 |
| 9 | R-10361 | 160 | 170 | 10 | Line 5 adds to 170, written as 160 |
| 10 | K-5541 | 152 | 152 | 0 |   |
| 11 | R-10244 | 31 | 31 | 0 |   |
| 12 | R-10533 | 2 | 2 | 0 |   |
| 13 | R-10310 | 41 | 56 | 15 | F-4 warm 4/4, 15 h |
| 14 | K-5602 | none | 101 |   | Kit card has no total. Roll R-10470: 77 h written, F-2 no record 3/28 7 h, last period to the cut 17 h |
| 15 | P-2211 | 2 | 7 | 5 | F-3 warm 4/12 to 4/13, 5 h |
| 16 | R-10515 | 42 | 42 | 0 |   |
| 16 | R-10493 | 34 | not keyed |   | The first material put the part on hold, so the tool stopped there |
| 17 | K-5588 | 5 | 54 | 49 | 49 h from roll R-10428 at the cut never carried to the kit |
| 18 | R-10526 | 42 | 55 | 13 | Line 2 is 33 h, card has 2 h too many; F-4 warm 4/4, 15 h |
| 19 | R-10527 | 20 | 20 | 0 |   |
| 20 | R-10498 | 43 | 58 | 15 | F-4 warm 4/4, 15 h |
