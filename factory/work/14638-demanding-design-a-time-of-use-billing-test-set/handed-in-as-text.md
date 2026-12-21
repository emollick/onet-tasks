# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-4417\_Test\_Note.docx

[Open the file](output/CR-4417_Test_Note.docx) · Word document, 39 KB

To: Christine Robinson, for the release meeting on February 3, 2026. WO-26-0137. Written before the rig nights.

**Night 1 covers the charges in the first three billing runs on its own, because Night 2 may be lost. As the design note is written, the first bills will fail: every cycle 2 Customer Charge would be \$4.50 short. A Night 1 fix ready by 5:30 p.m. Thursday can be re-tested then, if Thursday goes ahead. The next open night, March 10, is after production.**

#### How the slots are divided

**Night 1, Tuesday, January 27 (firm), 6 slots.** Three bills use the real dates of cycle 2 (March 2 to 27), cycle 5 (March 2 to April 1) and cycle 9 (March 11 to April 9). They cover the March 8 clock change, winter hours, the April FCA credit, Peak Events and their notice times, and filled gaps. Three more must be held, one for each reason: a gap too long (H1), too many readings missing (H2), and intervals that disagree with the register (H3).

**Night 2, Thursday, January 29 (even odds), 6 slots.** Mostly what first matters from June: summer hours, holidays, the October 1 prices, the November 1 clock change, and the ten-event limit, plus short and long bills. Three first-bill hold checks did not fit on Night 1: a register passing 99999 (N2-05), readings exactly at the limits (N2-02, N2-05), and a register over 2 kWh above the intervals (N2-06). Failing the first two holds a good bill; the third lets a short one out.

**If Night 1 fails and Thursday goes ahead,** each re-test takes a later-season slot (fall, then the event limit, then summer), which moves to March 10. If Thursday is lost, all of Night 2 moves to March 10: after production, but before cycle 2 closes.

#### What we still will not know after both nights

- **Whether a late fix works.** A fix that misses Thursday’s load (Tuesday’s, if Thursday is lost) is untested until March 10.

- **Real meter files.** The rig uses made-up loads. It cannot send a late reading again, as real files routinely do.

- **Anything after December 30, 2026.** That includes January and February bills, New Year’s Day, Martin Luther King Day and Presidents’ Day, the event count restarting, and the \$0.224 summer On-Peak price, first used in June 2027.

- **Bills in sequence or in volume.** Each account is billed once: no second month, no corrected bill, no full cycle.

- **Events entered out of date order.** The rig takes them only in order, and the code counts by entry number.

- **What sits behind a wrong hold.** A held bill hides any other faults. The unfinished report totals are not tested either.

#### To settle or correct

[TABLE]

## CR-4417\_Test\_Set.xlsx

[Open the file](output/CR-4417_Test_Set.xlsx) · Excel workbook, 33 KB

**Sheet: Read me**

- BillRig load template, revision 7
- Fill in Slots, Loads, Events and Expected. One row per slot on Slots and Expected.
- Rules and limits are in the BillRig Operator's Guide, revision 7.
- Do not rename these sheets or move columns. Extra sheets are ignored by the loader.
- The Example sheet shows one slot from CR-4302 (RS flat-rate bill, Bexley EPA, night of November 12, 2025, prices in effect before this booking). It is ignored by the loader.

**Sheet: Slots**

| Slot | Purpose | Requirements | From | To | Base load kWh per interval | From read | To read |
|---|---|---|---|---|---|---|---|
| N1-01 | First bills: cycle 2's own dates, 25 days, with the March 8 clock change inside. Catches: (1) days counted as 24, which cuts the Customer Charge from \$22.50 to \$18.00; (2) On-Peak hours one hour out after March 8; (3) a 2:00 a.m. hour added on March 8 that never happened; (4) interval-end stamps … | FR-01, FR-02, FR-03, FR-06, FR-08, FR-09, FR-16 | 2026-03-02 | 2026-03-27 | 0.3 | 48213 | 48948 |
| N1-02 | Second billing run: cycle 5's own dates, 30 days. Catches: (1) the FCA factor taken from the To date (April, a credit) instead of the last day (March); (2) notice one minute late accepted as on time; (3) notice for an evening event judged by the UTC date; (4) filled readings inside an event charged … | FR-03, FR-07, FR-08, FR-09, FR-11, FR-12 | 2026-03-02 | 2026-04-01 | 0.25 | 20418 | 21170 |
| N1-03 | Third billing run: cycle 9's own dates, 29 days, all after the clock change. Catches: (1) On-Peak hours carried on into April, or one season used for the whole bill; (2) the April FCA credit charged, dropped, or its half cent rounded toward zero; (3) the event price not applied on a weekend in a … | FR-03, FR-04, FR-07, FR-08, FR-16 | 2026-03-11 | 2026-04-09 | 0.4 | 9127 | 10277 |
| N1-04 | Must be held H1. One gap of 9, across midnight, with 49 missing in all and the register 10 kWh off, so all three hold reasons are true and H1 must win. Catches a gap over 8 being filled and billed, a gap counted as two because it crosses midnight, and the hold checks run in the wrong order. | FR-12, FR-15 | 2026-04-09 | 2026-05-08 | 0.35 | 31560 | 32525 |
| N1-05 | Must be held H2. 49 missing in seven gaps of 7, and the register 4 kWh off. Catches the old limit of 96 still in the code (Twentymile changed it to 48 on January 12). H3 here means the limit is not 48 or H3 was checked before H2. POSTED means the old 96 and the old 5 kWh are both still in place. | FR-13, FR-15 | 2026-04-09 | 2026-05-08 | 0.35 | 62075 | 63046 |
| N1-06 | Must be held H3. Nothing missing; the interval total is 2.001 kWh above the register. Catches the old limit of 5 kWh still in the code (changed to 2 on January 12), a difference rounded to whole kWh before it is compared, and a check that only works when the register is the higher figure. | FR-14 | 2026-04-09 | 2026-05-08 | 0.35 | 15832 | 16805 |
| N2-01 | First summer bill, 36 days. Catches: (1) Juneteenth (Fri Jun 19) treated as a holiday; it is a federal holiday but not an RT-1 one; (2) Independence Day taken as Sat Jul 4 instead of the observed day, Fri Jul 3, which is the date this bill expects; (3) summer hours starting by bill, not on June 1; … | FR-03, FR-04, FR-05, FR-06, FR-08, FR-09 | 2026-05-29 | 2026-07-04 | 0.25 | 27340 | 28247 |
| N2-02 | Short bill, 24 days, last day September 30. Catches: (1) the Customer Charge not scaled down under 25 days; (2) the Customer Charge or FCA factor taken from the To date, October 1, instead of the last day; (3) Labor Day treated as On-Peak; (4) a register difference of exactly 2.000 kWh held, when … | FR-05, FR-06, FR-07, FR-08, FR-14 | 2026-09-07 | 2026-10-01 | 0.3 | 71206 | 71908 |
| N2-03 | Fall price change and fall clock change, 35 days. Catches: (1) September use at October prices or the reverse; (2) an event that runs across midnight on September 30 put wholly at one price; (3) On-Peak hours carried on into October; (4) the first 1:00 a.m. hour on November 1 overwritten by the … | FR-02, FR-03, FR-04, FR-06, FR-07, FR-08 | 2026-09-28 | 2026-11-02 | 0.2 | 36911 | 37619 |
| N2-04 | Ten-event limit and winter at October prices, 30 days. Catches: (1) the limit counted by entry number, so a late-notice event uses up one of the ten and the real tenth event (Dec 10) loses the event price; (2) no limit at all, or a count kept per bill, so the eleventh (Dec 17) is charged; (3) … | FR-04, FR-05, FR-08, FR-10 | 2026-11-30 | 2026-12-30 | 0.25 | 54872 | 55633 |
| N2-05 | Must post, not hold. The register passes 99999 and starts again at 00000; exactly 48 readings are missing, in six gaps of exactly 8. Catches: H3 - register rollover not handled, so the advance goes negative; H2 - 48 held when only more than 48 should be; H1 - a gap of 8 held. If it posts with the … | FR-11, FR-12, FR-13, FR-14 | 2026-07-06 | 2026-08-05 | 0.35 | 99488 | 502 |
| N2-06 | Must be held H3. Nothing missing; the register is 2.001 kWh above the interval total. The other direction from N1-06. If N1-06 is held and this one posts, the check only works one way and use the meter recorded would go unbilled. | FR-14 | 2026-07-06 | 2026-08-05 | 0.35 | 43019 | 44029 |

**Sheet: Loads**

| Slot | First interval end UTC | Last interval end UTC | kWh each, or MISSING | Note |
|---|---|---|---|---|
| N1-01 | 2026-03-01T18:15Z | 2026-03-02T06:00Z | 0.21 | Outside the bill: the 12 hours before the From date. Must not be billed. |
| N1-01 | 2026-03-04T14:00Z | 2026-03-04T14:00Z | 0.45 | Wed Mar 4, 7:45-8:00 a.m. CST. Last interval before event N1-E1. On-Peak. |
| N1-01 | 2026-03-04T14:15Z | 2026-03-04T15:00Z | 1 | Wed Mar 4, 8:00-9:00 a.m. CST. Event N1-E1, inside On-Peak hours. |
| N1-01 | 2026-03-04T15:15Z | 2026-03-04T17:00Z | 0.7 | Wed Mar 4, 9:00-11:00 a.m. CST. Event N1-E1, outside On-Peak hours. |
| N1-01 | 2026-03-04T17:15Z | 2026-03-04T17:15Z | 0.55 | Wed Mar 4, 11:00-11:15 a.m. CST. First interval after event N1-E1. Off-Peak. |
| N1-01 | 2026-03-06T11:00Z | 2026-03-06T11:00Z | 0.35 | Fri Mar 6, 4:45 a.m. to 5:00 a.m. CST. Off-Peak, last interval before On-Peak starts. |
| N1-01 | 2026-03-06T11:15Z | 2026-03-06T11:15Z | 0.5 | Fri Mar 6, 5:00 a.m. to 5:15 a.m. CST. On-Peak, first interval. |
| N1-01 | 2026-03-06T11:45Z | 2026-03-06T11:45Z | 0.75 | Fri Mar 6, 5:30 a.m. to 5:45 a.m. CST. On-Peak, inside the first hour. |
| N1-01 | 2026-03-06T15:00Z | 2026-03-06T15:00Z | 0.95 | Fri Mar 6, 8:45 a.m. to 9:00 a.m. CST. On-Peak, last interval. |
| N1-01 | 2026-03-06T15:15Z | 2026-03-06T15:15Z | 1.35 | Fri Mar 6, 9:00 a.m. to 9:15 a.m. CST. Off-Peak, first interval after On-Peak ends. |
| N1-01 | 2026-03-06T15:45Z | 2026-03-06T15:45Z | 0.6 | Fri Mar 6, 9:30 a.m. to 9:45 a.m. CST. Off-Peak, inside the hour after On-Peak. |
| N1-01 | 2026-03-09T10:00Z | 2026-03-09T10:00Z | 0.4 | Mon Mar 9, 4:45 a.m. to 5:00 a.m. CDT. Off-Peak, last interval before On-Peak starts. |
| N1-01 | 2026-03-09T10:15Z | 2026-03-09T10:15Z | 0.7 | Mon Mar 9, 5:00 a.m. to 5:15 a.m. CDT. On-Peak, first interval. |
| N1-01 | 2026-03-09T10:45Z | 2026-03-09T10:45Z | 1.9 | Mon Mar 9, 5:30 a.m. to 5:45 a.m. CDT. On-Peak, inside the first hour. |
| N1-01 | 2026-03-09T14:00Z | 2026-03-09T14:00Z | 1.1 | Mon Mar 9, 8:45 a.m. to 9:00 a.m. CDT. On-Peak, last interval. |
| N1-01 | 2026-03-09T14:15Z | 2026-03-09T14:15Z | 0.5 | Mon Mar 9, 9:00 a.m. to 9:15 a.m. CDT. Off-Peak, first interval after On-Peak ends. |
| N1-01 | 2026-03-09T14:45Z | 2026-03-09T14:45Z | 3.5 | Mon Mar 9, 9:30 a.m. to 9:45 a.m. CDT. Off-Peak, inside the hour after On-Peak. |
| N1-01 | 2026-03-14T17:15Z | 2026-03-14T17:15Z | 0.4 | Sat Mar 14, noon CDT. Sets the Off-Peak line to land on an exact half cent. |
| N1-01 | 2026-03-27T05:00Z | 2026-03-27T05:00Z | 0.65 | Thu Mar 26, 11:45 p.m. to midnight CDT. Last interval of the bill. |
| N1-01 | 2026-03-27T05:15Z | 2026-03-27T17:00Z | 0.23 | Outside the bill: the 12 hours from the To date on. Must not be billed. |
| N1-02 | 2026-03-01T18:15Z | 2026-03-02T06:00Z | 0.19 | Outside the bill: the 12 hours before the From date. Must not be billed. |
| N1-02 | 2026-03-12T09:15Z | 2026-03-12T11:00Z | MISSING | Thu Mar 12, 4:00-6:00 a.m. CDT. Gap of 8: 4 Off-Peak, 4 On-Peak. Fill, do not hold. |
| N1-02 | 2026-03-12T11:15Z | 2026-03-12T11:15Z | 1.151 | Thu Mar 12, 6:00-6:15 a.m. CDT. First reading after the gap, so the fill line climbs from 0.250 to 1.151. |
| N1-02 | 2026-03-14T17:15Z | 2026-03-14T17:15Z | 0.045 | Sat Mar 14, noon CDT. Brings total kWh to a whole number to match the register. |
| N1-02 | 2026-03-29T00:15Z | 2026-03-29T02:00Z | 0.8 | Sat Mar 28, 7:00-9:00 p.m. CDT. Event N1-E2, late notice. Off-Peak. |
| N1-02 | 2026-03-30T10:15Z | 2026-03-30T13:00Z | 1.25 | Mon Mar 30, 5:00-8:00 a.m. CDT. Event N1-E3, notice one minute late. On-Peak. |
| N1-02 | 2026-03-31T12:00Z | 2026-03-31T12:00Z | 0.45 | Tue Mar 31, 6:45-7:00 a.m. CDT. Last interval before event N1-E4. On-Peak. |
| N1-02 | 2026-03-31T12:15Z | 2026-03-31T13:30Z | 1.2 | Tue Mar 31, 7:00-8:30 a.m. CDT. Event N1-E4, readings received. |
| N1-02 | 2026-03-31T13:45Z | 2026-03-31T14:30Z | MISSING | Tue Mar 31, 8:30-9:30 a.m. CDT. Missing inside event N1-E4: 2 On-Peak, 2 Off-Peak. Fill, but not at the event price. |
| N1-02 | 2026-03-31T14:45Z | 2026-03-31T16:00Z | 0.7 | Tue Mar 31, 9:30-11:00 a.m. CDT. Event N1-E4, readings received. |
| N1-02 | 2026-03-31T16:15Z | 2026-03-31T16:15Z | 0.55 | Tue Mar 31, 11:00-11:15 a.m. CDT. First interval after event N1-E4. Off-Peak. |
| N1-02 | 2026-04-01T05:00Z | 2026-04-01T05:00Z | 0.85 | Tue Mar 31, 11:45 p.m. to midnight CDT. Last interval of the bill. Its stamp is dated April 1. |
| N1-02 | 2026-04-01T05:15Z | 2026-04-01T17:00Z | 0.17 | Outside the bill: the 12 hours from the To date on. Must not be billed. |
| N1-03 | 2026-03-10T17:15Z | 2026-03-11T05:00Z | 0.28 | Outside the bill: the 12 hours before the From date. Must not be billed. |
| N1-03 | 2026-03-11T10:45Z | 2026-03-11T10:45Z | 2 | Wed Mar 11, 5:30-5:45 a.m. CDT. On-Peak, inside the first hour. |
| N1-03 | 2026-03-11T14:45Z | 2026-03-11T14:45Z | 1.2 | Wed Mar 11, 9:30-9:45 a.m. CDT. Off-Peak, inside the hour after On-Peak. |
| N1-03 | 2026-03-14T17:15Z | 2026-03-14T19:00Z | 2.95 | Sat Mar 14, noon-2:00 p.m. CDT. Sets total kWh so the April FCA credit lands on an exact half cent. |
| N1-03 | 2026-03-29T00:15Z | 2026-03-29T02:00Z | 0 | Event N1-E2 window set to zero. That event is tested on N1-02. |
| N1-03 | 2026-03-30T10:15Z | 2026-03-30T13:00Z | 0 | Event N1-E3 window set to zero. That event is tested on N1-02. |
| N1-03 | 2026-03-31T10:15Z | 2026-03-31T12:00Z | 1.5 | Tue Mar 31, 5:00-7:00 a.m. CDT. Last winter day. On-Peak. |
| N1-03 | 2026-03-31T12:15Z | 2026-03-31T16:00Z | 0 | Event N1-E4 window set to zero. That event is tested on N1-02. |
| N1-03 | 2026-04-01T10:15Z | 2026-04-01T14:00Z | 0.9 | Wed Apr 1, 5:00-9:00 a.m. CDT. First transition day. Off-Peak. |
| N1-03 | 2026-04-04T21:15Z | 2026-04-05T01:00Z | 1.1 | Sat Apr 4, 4:00-8:00 p.m. CDT. Event N1-E5: a weekend in a month with no On-Peak hours. |
| N1-03 | 2026-04-09T05:15Z | 2026-04-09T17:00Z | 0.31 | Outside the bill: the 12 hours from the To date on. Must not be billed. |
| N1-04 | 2026-04-08T17:15Z | 2026-04-09T05:00Z | 0.35 | Outside the bill: the 12 hours before the From date. Must not be billed. |
| N1-04 | 2026-04-13T17:15Z | 2026-04-13T19:00Z | MISSING | Mon Apr 13, noon-2:00 p.m. CDT. Gap of 8. With the gap of 9 these five make 49 missing. |
| N1-04 | 2026-04-16T04:00Z | 2026-04-16T06:00Z | MISSING | Wed Apr 15, 10:45 p.m. to Thu Apr 16, 1:00 a.m. CDT. Gap of 9 across midnight. |
| N1-04 | 2026-04-18T17:15Z | 2026-04-18T19:00Z | MISSING | Sat Apr 18, noon-2:00 p.m. CDT. Gap of 8. With the gap of 9 these five make 49 missing. |
| N1-04 | 2026-04-21T17:15Z | 2026-04-21T19:00Z | MISSING | Tue Apr 21, noon-2:00 p.m. CDT. Gap of 8. With the gap of 9 these five make 49 missing. |
| N1-04 | 2026-04-25T17:15Z | 2026-04-25T19:00Z | MISSING | Sat Apr 25, noon-2:00 p.m. CDT. Gap of 8. With the gap of 9 these five make 49 missing. |
| N1-04 | 2026-04-29T17:15Z | 2026-04-29T19:00Z | MISSING | Wed Apr 29, noon-2:00 p.m. CDT. Gap of 8. With the gap of 9 these five make 49 missing. |
| N1-04 | 2026-05-02T17:15Z | 2026-05-02T17:15Z | 0.95 | Sat May 2, noon CDT. Brings total kWh to a whole number. |
| N1-04 | 2026-05-08T05:15Z | 2026-05-08T17:00Z | 0.35 | Outside the bill: the 12 hours from the To date on. Must not be billed. |
| N1-05 | 2026-04-08T17:15Z | 2026-04-09T05:00Z | 0.35 | Outside the bill: the 12 hours before the From date. Must not be billed. |
| N1-05 | 2026-04-10T17:15Z | 2026-04-10T18:45Z | MISSING | Fri Apr 10, noon-1:45 p.m. CDT. Gap of 7. Seven of these make 49 missing. |
| N1-05 | 2026-04-13T17:15Z | 2026-04-13T18:45Z | MISSING | Mon Apr 13, noon-1:45 p.m. CDT. Gap of 7. Seven of these make 49 missing. |
| N1-05 | 2026-04-16T17:15Z | 2026-04-16T18:45Z | MISSING | Thu Apr 16, noon-1:45 p.m. CDT. Gap of 7. Seven of these make 49 missing. |
| N1-05 | 2026-04-18T17:15Z | 2026-04-18T18:45Z | MISSING | Sat Apr 18, noon-1:45 p.m. CDT. Gap of 7. Seven of these make 49 missing. |
| N1-05 | 2026-04-21T17:15Z | 2026-04-21T18:45Z | MISSING | Tue Apr 21, noon-1:45 p.m. CDT. Gap of 7. Seven of these make 49 missing. |

… (139 more rows in the original file)

**Sheet: Events**

| Night | Event ID | Start UTC | End UTC | Notice UTC | Note |
|---|---|---|---|---|---|
| 1 | N1-E1 | 2026-03-04T14:00Z | 2026-03-04T17:00Z | 2026-03-03T22:00:00Z | On time: notice at 4:00:00 p.m. CST exactly. Wed Mar 4, 8:00-11:00 a.m. CST, runs past the end of On-Peak. |
| 1 | N1-E2 | 2026-03-29T00:00Z | 2026-03-29T02:00Z | 2026-03-27T23:00:00Z | LATE: notice 6:00 p.m. CDT the day before. Sat Mar 28, 7:00-9:00 p.m. CDT. Falls on Mar 29 in UTC. |
| 1 | N1-E3 | 2026-03-30T10:00Z | 2026-03-30T13:00Z | 2026-03-29T21:01:00Z | LATE by one minute: notice 4:01:00 p.m. CDT. Mon Mar 30, 5:00-8:00 a.m. CDT. |
| 1 | N1-E4 | 2026-03-31T12:00Z | 2026-03-31T16:00Z | 2026-03-30T21:00:00Z | On time: notice at 4:00:00 p.m. CDT exactly. Tue Mar 31, 7:00-11:00 a.m. CDT. N1-02 has missing readings inside it. |
| 1 | N1-E5 | 2026-04-04T21:00Z | 2026-04-05T01:00Z | 2026-04-03T15:00:00Z | On time. Sat Apr 4, 4:00-8:00 p.m. CDT. Weekend, and April has no On-Peak hours. |
| 2 | N2-E01 | 2026-06-10T23:00Z | 2026-06-11T02:00Z | 2026-06-09T19:00:00Z | On time. Wed Jun 10, 6:00-9:00 p.m. CDT, runs past the end of On-Peak. Seen by N2-01. 1st on-time event. |
| 2 | N2-E02 | 2026-06-24T20:00Z | 2026-06-24T23:00Z | 2026-06-24T01:00:00Z | LATE: notice 8:00 p.m. CDT the day before. Wed Jun 24, 3:00-6:00 p.m. CDT. Seen by N2-01. Does not use one of the ten. |
| 2 | N2-E03 | 2026-08-11T20:00Z | 2026-08-12T00:00Z | 2026-08-10T19:00:00Z | On time. Tue Aug 11, 3:00-7:00 p.m. CDT. Only builds the count for the year; no bill covers it. 2nd on-time event. |
| 2 | N2-E04 | 2026-08-13T20:00Z | 2026-08-14T00:00Z | 2026-08-12T19:00:00Z | On time. Thu Aug 13, 3:00-7:00 p.m. CDT. Only builds the count for the year; no bill covers it. 3rd on-time event. |
| 2 | N2-E05 | 2026-08-18T20:00Z | 2026-08-19T00:00Z | 2026-08-17T19:00:00Z | On time. Tue Aug 18, 3:00-7:00 p.m. CDT. Only builds the count for the year; no bill covers it. 4th on-time event. |
| 2 | N2-E06 | 2026-08-20T20:00Z | 2026-08-21T00:00Z | 2026-08-19T19:00:00Z | On time. Thu Aug 20, 3:00-7:00 p.m. CDT. Only builds the count for the year; no bill covers it. 5th on-time event. |
| 2 | N2-E07 | 2026-08-25T20:00Z | 2026-08-26T00:00Z | 2026-08-24T19:00:00Z | On time. Tue Aug 25, 3:00-7:00 p.m. CDT. Only builds the count for the year; no bill covers it. 6th on-time event. |
| 2 | N2-E08 | 2026-10-01T03:00Z | 2026-10-01T07:00Z | 2026-09-29T19:00:00Z | On time. Wed Sep 30, 10:00 p.m. to Thu Oct 1, 2:00 a.m. CDT, across the price change. Seen by N2-02 and N2-03. 7th on-time event. |
| 2 | N2-E09 | 2026-10-20T20:00Z | 2026-10-20T23:00Z | 2026-10-19T19:00:00Z | On time. Tue Oct 20, 3:00-6:00 p.m. CDT. Seen by N2-03. 8th on-time event. |
| 2 | N2-E10 | 2026-12-03T11:00Z | 2026-12-03T14:00Z | 2026-12-02T20:00:00Z | On time. Thu Dec 3, 5:00-8:00 a.m. CST. Seen by N2-04. 9th on-time event. |
| 2 | N2-E11 | 2026-12-10T12:00Z | 2026-12-10T16:00Z | 2026-12-09T20:00:00Z | On time. Thu Dec 10, 6:00-10:00 a.m. CST. Seen by N2-04. 10th on-time event but 11th entered: Peak Event price applies. |
| 2 | N2-E12 | 2026-12-17T12:00Z | 2026-12-17T16:00Z | 2026-12-16T20:00:00Z | On time. Thu Dec 17, 6:00-10:00 a.m. CST. Seen by N2-04. 11th on-time event: over the limit, ordinary prices apply. |

**Sheet: Expected**

| Slot | Status | P1 On-Peak kWh | P1 On-Peak \$ | P1 Off-Peak kWh | P1 Off-Peak \$ | P1 Peak Event kWh | P1 Peak Event \$ | P2 On-Peak kWh | P2 On-Peak \$ | P2 Off-Peak kWh | P2 Off-Peak \$ | P2 Peak Event kWh | P2 Peak Event \$ | FCA \$ | Customer Charge \$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N1-01 | POSTED | 94.25 | 17.44 | 630.8 | 39.43 | 9.6 | 4.61 | 0 | 0 | 0 | 0 | 0 | 0 | 15.46 | 22.5 |
| N1-02 | POSTED | 102.805 | 19.02 | 634.795 | 39.67 | 14.4 | 6.91 | 0 | 0 | 0 | 0 | 0 | 0 | 15.82 | 22.5 |
| N1-03 | POSTED | 98.4 | 18.2 | 1034 | 64.63 | 17.6 | 8.45 | 0 | 0 | 0 | 0 | 0 | 0 | -1.73 | 22.5 |
| N1-04 | H1 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| N1-05 | H2 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| N1-06 | H3 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| N2-01 | POSTED | 159.95 | 34.39 | 736.25 | 46.02 | 10.8 | 5.18 | 0 | 0 | 0 | 0 | 0 | 0 | 22.84 | 27 |
| N2-02 | POSTED | 122.4 | 26.32 | 575.2 | 35.95 | 6.4 | 3.07 | 0 | 0 | 0 | 0 | 0 | 0 | 16.21 | 18 |
| N2-03 | POSTED | 21.6 | 4.64 | 41.6 | 2.6 | 6.4 | 3.07 | 0 | 0 | 622 | 40.74 | 16.4 | 8.2 | 13.75 | 24 |
| N2-04 | POSTED | 0 | 0 | 0 | 0 | 0 | 0 | 87.2 | 16.83 | 651.2 | 42.65 | 22.6 | 11.3 | 16.46 | 24 |
| N2-05 | POSTED | 188.905 | 40.61 | 825.095 | 51.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25.26 | 22.5 |
| N2-06 | H3 | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |

… (more columns in the original file)

**Sheet: Example**

| Slots |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Slot | Purpose | Requirements | From | To | Base load kWh per interval | From read | To read |   |   |   |   |   |   |   |   |
| N1-04 | Flat-rate bill with one reading changed from the base load | FR-03 | 2025-10-01 | 2025-10-31 | 0.4 | 21877 | 23032 |   |   |   |   |   |   |   |   |
| Loads |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | First interval end UTC | Last interval end UTC | kWh each, or MISSING | Note |   |   |   |   |   |   |   |   |   |   |   |
| N1-04 | 2025-10-14T18:15Z | 2025-10-14T18:15Z | 3.4 | One interval at 3.400 in place of 0.400 |   |   |   |   |   |   |   |   |   |   |   |
| Expected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Status | P1 On-Peak kWh | P1 On-Peak \$ | P1 Off-Peak kWh | P1 Off-Peak \$ | P1 Peak Event kWh | P1 Peak Event \$ | P2 On-Peak kWh | P2 On-Peak \$ | P2 Off-Peak kWh | P2 Off-Peak \$ | P2 Peak Event kWh | P2 Peak Event \$ | FCA \$ | Customer Charge \$ |
| N1-04 | POSTED | 0 | 0 | 1155 | 100.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22.52 | 19 |
| Bexley RS prices: \$0.0871 per kWh, FCA \$0.0195 per kWh, Customer Charge \$19.00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: If it fails**

| Slot | The report would show (change from expected) | What it points to | Look also at |
|---|---|---|---|
| N2-04 | Open question for Pamela Elliott, to settle before Night 2 is loaded: does an event with late notice use up one of the ten for the year? | The expected bill assumes it does not (FR-10 limits events charged at the Peak Event price). If she says it does, type these in N2-04 on the Expected sheet before loading: P2 On-Peak 97.400 kWh, \$18.80; P2 Off-Peak 654.600 kWh, \$42.88; P2 Peak Event 9.000 kWh, \$4.50; Total \$106.64. No other … |   |
| All | How to use this sheet | Each row assumes that one fault and nothing else. Faults add up, so when a line does not match any row, compare the change in kWh, which is what the test loads were sized to keep apart. Read Status first, then Customer Charge and FCA, then kWh. Dollar lines that only follow from a kWh change are … |   |
| Thursday only | If a Night 1 slot fails and its fix is in the code before the load on Thursday, January 29: how to re-test it that night. Example: N1-01 in place of N2-03. | Finish before the 5:30 p.m. load, and keep a copy of the workbook as it was.<br>1. Slots: copy columns B to H of N1-01 over those of N2-03.<br>2. Loads: delete all 11 rows of N2-03. Copy the 20 rows of N1-01 to the foot of the list and type N2-03 in column A of the copies.<br>3. Expected: copy … | Next two rows |
| Thursday only | Which slot to give up, and what to change on the Events sheet for each Night 1 slot | Give up N2-03 first, then N2-04, then N2-01. Keep N2-02, N2-05 and N2-06: they check holds that matter from the first bills. One slot per fault is enough: N1-01 re-tests the day count, and the one-hour clock fault for N1-02 as well.<br>N1-01: copy N1-E1; delete N2-E03.<br>N1-02: copy N1-E1, N1-E2, … |   |
| Thursday only | How to read the report after a swap | The slot number now belongs to the Night 1 bill. With N1-01 in N2-03, use the N1-01 rows for N2-03 and ignore the N2-03 rows. If N1-E2 and N1-E3 were copied, a limit that goes by entry number shows the larger N2-04 figures in the March 10 row below. The slot given up runs on March 10, from the copy … |   |
| March 10 only | If both nights' slots are loaded on one night: what to change on the Events sheet. | As they stand the two lists cannot be joined: they make 17 events and the rig takes 15, and Night 1's three on-time events would use up part of the ten. Delete N2-E03, N2-E04 and N2-E05. That leaves 14 events and all 12 expected bills stand. If late events count, delete N2-E03 to N2-E07 instead: 12 … |   |
| N1-01 | Customer Charge \$ 18.00 (-4.50) | Days of service worked out from elapsed seconds. The bill has a 23-hour day in it, so 25 days becomes 24 and the Customer Charge is scaled down. Design note step 1. |   |
| N1-01 | P1 On-Peak kWh 95.650 (+1.400); P1 Off-Peak kWh 630.320 (-0.480) | Local time is one hour out after March 8: one UTC offset used for the whole bill. Design note steps 1 and 2. | N1-02, N1-03 |
| N1-01 | P1 Off-Peak kWh 632.000 (+1.200) | Four readings invented for 2:00-3:00 a.m. on March 8, an hour that did not exist, because the code expects 96 intervals every day. Design note step 4. | N1-02 (Off-Peak +1.000) |
| N1-01 | P1 On-Peak kWh 92.800 (-1.450); P1 Off-Peak kWh 632.060 (+1.260); P1 Peak Event kWh 9.350 (-0.250) | The interval-end stamp is being used as the start, so everything is 15 minutes late. | Every posted slot |
| N1-01 | P1 On-Peak kWh 90.840 (-3.410); P1 Off-Peak kWh 632.900 (+2.100) | Stamps not converted from UTC at all. | Most posted slots, several as H3 |
| N1-01 | P1 On-Peak kWh 98.250 (+4.000); P1 Off-Peak kWh 636.400 (+5.600); P1 Peak Event kWh 0.000 (-9.600) | Event N1-E1 lost its price: notice at exactly 4:00 p.m. treated as late. If N1-02 kept event N1-E4, the cutoff is being worked out in daylight time all year instead. | N1-02 |
| N1-01 | P1 Off-Peak kWh 636.400 (+5.600); P1 Peak Event kWh 4.000 (-5.600) | Event price only applied inside On-Peak hours. | N1-02, N1-03 |
| N1-01 | P1 Off-Peak kWh 630.250 (-0.550); P1 Peak Event kWh 10.150 (+0.550) | Event runs one interval too long at the end. | N1-02, N1-03 |
| N1-01 | Customer Charge \$ 18.75 (-3.75) | Customer Charge scaled at exactly 25 days, or on every bill. If N1-03 shows \$21.75, it is every bill. | N1-03, N2-03 |
| N1-01 | P1 Off-Peak \$ 39.42 (-0.01) | An exact half cent rounded down. \$39.425 must become \$39.43. | N1-03 |
| N1-01 | Total \$ 99.43 (-0.01) | Total is rounded once at the end instead of adding the rounded lines. | N1-02, N2-02 |
| N1-01 | P1 On-Peak kWh 123.050 (+28.800); P1 Off-Peak kWh 602.000 (-28.800) | Weekend mornings charged as On-Peak. | All posted slots but N2-03 |
| N1-01 | P1 On-Peak kWh 136.800 (+42.550); P1 Off-Peak kWh 588.250 (-42.550) | Summer hours (2:00-8:00 p.m.) used in winter. | N1-02, N1-03, N2-04 |
| N1-01 | Status H3 instead of POSTED | Readings outside the From and To dates are being billed. All eight posted slots would come back H3. | Every posted slot |
| N1-02 | FCA \$ -1.13 (-16.95) | FCA factor taken from the month of the To date (April) instead of the last day (March 31). | N2-02 |
| N1-02 | P1 On-Peak kWh 96.901 (-5.904); P1 Off-Peak kWh 641.379 (+6.584) | Same one-hour clock fault as N1-01. | N1-01, N1-03 |
| N1-02 | P1 On-Peak kWh 87.805 (-15.000); P1 Peak Event kWh 29.400 (+15.000) | Event N1-E3, one minute late, charged at the event price. The 4:00 p.m. cutoff is being worked out in standard time all year, or late notice is not caught to the minute. | Events sheet, N1-E3 |
| N1-02 | P1 Off-Peak kWh 628.395 (-6.400); P1 Peak Event kWh 20.800 (+6.400) | Event N1-E2 charged at the event price. "The day before" is being taken from the UTC date of the event, which is one day on. | Events sheet, N1-E2 |
| N1-02 | P1 On-Peak kWh 87.805 (-15.000); P1 Off-Peak kWh 628.395 (-6.400); P1 Peak Event kWh 35.800 (+21.400) | Both late events charged: notice time is not checked at all. | N2-01, N2-04 |
| N1-02 | P1 On-Peak kWh 100.705 (-2.100); P1 Off-Peak kWh 633.095 (-1.700); P1 Peak Event kWh 18.200 (+3.800) | The four filled readings in event N1-E4 were charged at the event price. Twentymile ruled that out on January 12. |   |
| N1-02 | P1 On-Peak kWh 101.805 (-1.000); P1 Off-Peak kWh 635.799 (+1.004) | Gaps filled with one average value, not a straight line. Total kWh is right but the On-Peak and Off-Peak split is not. | N2-05 |
| N1-02 | P1 On-Peak kWh 102.804 (-0.001); P1 Off-Peak kWh 634.796 (+0.001) | Filled values not rounded to three decimals before they are added. |   |
| N1-02 | Status H3 instead of POSTED | If only this slot and N2-05 are H3: gaps filled with the last reading or with zero, so the total no longer agrees with the register. If N1-01 and N1-03 are H3 too, see N1-01, readings outside the dates. | N2-05 |
| N1-02 | Status H1 instead of POSTED | A gap of exactly 8 held. The limit should be more than 8. | N2-05 |
| N1-03 | P1 On-Peak kWh 93.200 (-5.200); P1 Off-Peak kWh 1038.840 (+4.840) | Standard time used all year. If N1-01 is an hour out and this slot is right, it is the From date's offset that is used throughout. | N1-01, N2-01 |
| N1-03 | P1 On-Peak kWh 144.800 (+46.400); P1 Off-Peak kWh 987.600 (-46.400) | April mornings charged as On-Peak: season taken from the From date, or no end to winter on March 31. | N2-03, N2-04 |
| N1-03 | P1 On-Peak kWh 0.000 (-98.400); P1 Off-Peak kWh 1132.400 (+98.400) | No On-Peak at all: season taken from the end of the bill. | N2-01, N2-03 |
| N1-03 | FCA \$ 24.20 (+25.93) | FCA factor taken from the From date (March). April is a credit and that is correct. | N2-01, N2-03 |
| N1-03 | FCA \$ -1.72 (+0.01) | Half cent on a credit rounded toward zero. -\$1.725 must become -\$1.73. | N1-01: if its Off-Peak is \$39.43, only credits are wrong |
| N1-03 | P1 Off-Peak kWh 1051.600 (+17.600); P1 Peak Event kWh 0.000 (-17.600) | Event N1-E5 not charged: events ignored on weekends or in months with no On-Peak. | N1-01 |
| N1-04 | Status H2 instead of H1 | A gap of 9 was not seen as over the limit, or was counted as 5 and 4 because it crosses midnight, or H2 is checked before H1. | N1-05 |
| N1-04 | Status H3 instead of H1 | The register check is run first. | N1-05 (also H3) |
| N1-05 | Status H3 instead of H2 | The missing limit is not 48, or H3 is checked before H2. If N1-04 came back H1, the limit is the likelier one. | N1-04 |
| N1-05 | Status POSTED instead of H2 | The old limits, 96 missing and 5 kWh, are both still in the code. | N1-06 (also POSTED) |
| N1-06 | Status POSTED instead of H3 | The limit is still 5 kWh, or the difference is rounded before it is compared, or only a register above the intervals is caught. If N2-06 is H3, it is the last of these. | N1-05, N2-06 |
| N2-01 | P1 On-Peak kWh 147.950 (-12.000); P1 Off-Peak kWh 748.250 (+12.000) | Juneteenth treated as a holiday: the day table is the full federal calendar. Martin Luther King Day and Presidents' Day are in it too and would lose On-Peak from 2027, after the rig's last date, so correct all three together. Design note step 7. |   |
| N2-01 | P1 On-Peak kWh 176.750 (+16.800); P1 Off-Peak kWh 719.450 (-16.800) | Friday July 3 charged as On-Peak: the holiday is set to July 4, as in Appendix B, not the observed day. If N2-02 and N2-04 are also high on On-Peak, no holidays are being applied. | N2-02, N2-04 |
| N2-01 | P1 On-Peak kWh 158.550 (-1.400); P1 Off-Peak kWh 737.290 (+1.040) | Summer hours one hour out: standard time used all year. | N1-01, N1-03 |
| N2-01 | Customer Charge \$ 22.50 (-4.50) | Customer Charge not scaled for 36 days. | N2-02 |
| N2-01 | P1 On-Peak kWh 0.000 (-159.950); P1 Off-Peak kWh 896.200 (+159.950) | No On-Peak: season taken from the From date, May 29. | N1-03 |
| N2-01 | P1 On-Peak kWh 152.750 (-7.200); P1 Peak Event kWh 18.000 (+7.200) | Late-notice event N2-E02 charged at the event price. | N1-02, N2-04 |
| N2-02 | Customer Charge \$ 19.20 (+1.20) | Customer Charge taken at the October amount because the To date is October 1. |   |
| N2-02 | FCA \$ 14.62 (-1.59) | October FCA factor used because the To date is October 1. | N1-02 |
| N2-02 | Customer Charge \$ 22.50 (+4.50) | Customer Charge not scaled for 24 days. | N2-01 |
| N2-02 | P1 On-Peak kWh 138.000 (+15.600); P1 Off-Peak kWh 559.600 (-15.600) | Labor Day charged as On-Peak. | N2-01, N2-04 |
| N2-02 | Status H3 instead of POSTED | A difference of exactly 2.000 kWh held. | N1-06 |
| N2-03 | P2 Off-Peak kWh 620.400 (-1.600) | The two 1:00 a.m. hours on November 1 are stored under the same local time, so the second replaces the first. Design note step 3. |   |
| N2-03 | P2 Off-Peak kWh 621.000 (-1.000) | The last hour of November 1 is lost: the From date's UTC offset is used after the clocks go back. | N1-01 |
| N2-03 | P1 On-Peak kWh 0.000 (-21.600); P1 Off-Peak kWh 0.000 (-41.600); P1 Peak Event kWh 0.000 (-6.400); P2 On-Peak kWh 21.600 (+21.600); P2 Off-Peak kWh 663.600 (+41.600); P2 Peak Event kWh 22.800 (+6.400) | Whole bill at October prices. |   |
| N2-03 | P1 Off-Peak kWh 663.600 (+622.000); P1 Peak Event kWh 22.800 (+16.400); P2 Off-Peak kWh 0.000 (-622.000); P2 Peak Event kWh 0.000 (-16.400) | Whole bill at September prices. |   |
| N2-03 | P1 Peak Event kWh 14.400 (+8.000); P2 Peak Event kWh 8.400 (-8.000) | Event N2-E08 priced wholly by the day it started. |   |
| N2-03 | P2 On-Peak kWh 112.800 (+112.800); P2 Off-Peak kWh 509.200 (-112.800) | Summer On-Peak hours carried on into October. | N1-03 |
| N2-03 | Customer Charge \$ 22.50 (-1.50) | Customer Charge taken at the From date's amount. |   |

… (16 more rows in the original file)

**Sheet: Workings**

| Slot | Days | Intervals in the bill | Missing | Longest gap | Interval total kWh after filling | Register advance kWh | Total less advance | FCA month | FCA \$ per kWh | Customer Charge before scaling | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N1-01 | 25 | 2396 | 0 | 0 | 734.65 | 735 | -0.35 | March | 0.021 | 22.5 | 23-hour day March 8: 4 fewer intervals than 25 x 96. Off-Peak 630.800 x 0.0625 = 39.4250, rounds to 39.43. |
| N1-02 | 30 | 2876 | 12 | 8 | 752 | 752 | 0 | March | 0.021 | 22.5 | 23-hour day March 8. Filled readings in event N1-E4: 1.100 and 1.000 On-Peak, 0.900 and 0.800 Off-Peak. |
| N1-03 | 29 | 2784 | 0 | 0 | 1150 | 1150 | 0 | April | -0.0015 | 22.5 | FCA 1,150.000 x -0.00150 = -1.7250, rounds to -1.73. |
| N1-04 | 29 | 2784 | 49 | 9 | 975 | 965 | 10 | May | 0.0221 | 22.5 | Held. Would fail all three checks; H1 comes first. |
| N1-05 | 29 | 2784 | 49 | 7 | 975 | 971 | 4 | May | 0.0221 | 22.5 | Held. Would fail H2 and H3; H2 comes first. |
| N1-06 | 29 | 2784 | 0 | 0 | 975.001 | 973 | 2.001 | May | 0.0221 | 22.5 | Held. |
| N2-01 | 36 | 3456 | 0 | 0 | 907 | 907 | 0 | July | 0.0252 | 22.5 | Customer Charge 22.50 x 36 / 30 = 27.00. |
| N2-02 | 24 | 2304 | 0 | 0 | 704 | 702 | 2 | September | 0.023 | 22.5 | Customer Charge 22.50 x 24 / 30 = 18.00. September 30 is the last day. |
| N2-03 | 35 | 3364 | 0 | 0 | 708 | 708 | 0 | November | 0.0194 | 24 | 25-hour day November 1: 4 more intervals than 35 x 96. Not scaled at 35 days. |
| N2-04 | 30 | 2880 | 0 | 0 | 761 | 761 | 0 | December | 0.0216 | 24 | Events: Dec 3 and Dec 10 at the event price, Dec 17 not. |
| N2-05 | 30 | 2880 | 48 | 8 | 1014 | 1014 | 0 | August | 0.0249 | 22.5 | From read 99488, To read 00502. Advance = 100000 + 502 - 99488. |
| N2-06 | 30 | 2880 | 0 | 0 | 1008 | 1010 | -2.001 | August | 0.0249 | 22.5 | Held. |

**Sheet: Coverage**

| No. | Slots | Basis for the expected bill, where it is not simply version 1.3 |
|---|---|---|
| FR-01 | N1-01 | All slots use the head-end stamp layout. Late and re-sent readings cannot be loaded on the rig. |
| FR-02 | N1-01, N2-03 |   |
| FR-03 | N1-01, N1-02, N1-03, N2-01, N2-03 |   |
| FR-04 | N1-03, N2-01, N2-03, N2-04 |   |
| FR-05 | N2-01, N2-02, N2-04 | Independence Day is Friday July 3, 2026, the observed day (rate schedule section 4). Appendix B has July 4. |
| FR-06 | N1-01, N2-01, N2-02, N2-03 |   |
| FR-07 | N1-02, N1-03, N2-02, N2-03 |   |
| FR-08 | N1-01, N1-02, N1-03, N2-01, N2-02, N2-03, N2-04 |   |
| FR-09 | N1-01, N1-02, N2-01 | Notice at 4:00:00 p.m. is on time, one minute after is late (P. Elliott, January 12). Notice in between, such as 4:00:30, is not tested. |
| FR-10 | N2-04 | Assumes a late-notice event does not use one of the ten. To be confirmed by P. Elliott. |
| FR-11 | N1-02, N2-05 | Filled readings inside an event are billed at the On-Peak or Off-Peak price (P. Elliott, January 12). |
| FR-12 | N1-02, N1-04, N2-05 |   |
| FR-13 | N1-05, N2-05 | More than 48 missing, not 96 (P. Elliott, January 12). |
| FR-14 | N1-06, N2-02, N2-05, N2-06 | More than 2 kWh, not 5. Exactly 2 is accepted (P. Elliott, January 12). |
| FR-15 | N1-04, N1-05 |   |
| FR-16 | N1-01, N1-03 |   |
| FR-17 | All posted slots |   |
