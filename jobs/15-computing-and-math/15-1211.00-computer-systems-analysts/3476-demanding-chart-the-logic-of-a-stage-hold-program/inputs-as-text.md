# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_Holds\_what\_changes\_Monday.eml

[Open the file](inputs/RE_Holds_what_changes_Monday.eml) · email, 3 KB

```
From: Judy Reed <judy@saticoyyardstages.com>
To: Guadalupe Burns <guadalupe@saticoyyardstages.com>, Evelyn Ray <evelyn@saticoyyardstages.com>, Linh Martinez <linh@saticoyyardstages.com>
Cc: Linda Stone <linda@saticoyyardstages.com>, Christine Reynolds <christine@saticoyyardstages.com>, Arthur Clark <arthur@saticoyyardstages.com>
Date: Fri, 27 Feb 2026 16:48:12 -0800
Subject: RE: Holds: what changes Monday

Agreed, do it that way. The challenger waits while we wait on the bank. They can walk if they don't like it.

Evelyn, please make sure Linda has this before she covers Thursday.

Judy

On Fri, Feb 27, 2026 at 3:31 PM, Guadalupe Burns <guadalupe@saticoyyardstages.com> wrote:
> Judy,
>
> Fine with all of it. One thing on number 5. "Sent" is OK to stop the clock, but with an ACH I don't have the money, I have a promise. I don't want a stage marked booked on a promise.
>
> What I do now: if nothing has come back by 5:00 pm on the third banking day after it was sent, it's cleared. The day it's sent doesn't count. If it bounces, that hold is done right then. No second try, we've been down that road. The stage goes to whoever is next in line and ready.
>
> Cards and wires I know the same minute, so none of this applies.
>
> Guadalupe
>
> On Fri, Feb 27, 2026 at 1:06 PM, Judy Reed <judy@saticoyyardstages.com> wrote:
> > All,
> >
> > We are going to have a program do this, so the rules have to be rules. These start Monday, March 2 and they replace whatever the 2024 sheet says on the same point. Anything I don't mention stays.
> >
> > 1. Insurance. Not needed to book any more. Signature and deposit, that's booked. The certificate has to be here before anybody gets keys, and Linh's people handle that separately.
> >
> > 2. No more "drop to second". You book it or you let it go. Saying nothing is letting it go.
> >
> > 3. Time to answer. "24 hours" caused nothing but arguments. It's nine desk hours. Desk hours are 9 to 6, Monday to Friday, and days we're closed don't count. If the notice goes out when we're shut, time starts when we open. If the challenger's first day is close, five business days or less, it's four desk hours. The day after the notice is day one, and count the first day itself.
> >
> > 4. Sending the notice. When a client who isn't first has signed and their deposit has cleared, the notices go out that minute. Not cleared, no notice. I'm not going to squeeze a good client for somebody whose money isn't here.
> >
> > 5. What counts as a yes. Signed AND deposit sent, both before time runs out. One without the other is not a yes. Four minutes late is late. The hold's off and if they paid, they get it back.
> >
> > 6. House accounts. Larkmoor, Halcyon Row, Dipper Street. If one of them doesn't answer a challenge, their hold does not come off until I have said so. These people pay for the roof. If I say keep it, it stays, and the challenger gets their deposit back that day and keeps their place in line if they want it.
> >
> > 7. The challenger gets an answer when the time runs out. Not the next morning, not when somebody gets around to it. I have been promising clients this for a year and I'm tired of apologizing. No exceptions.
> >
> > Judy
```

## build\_notes\_arjun.txt

[Open the file](inputs/build_notes_arjun.txt) · text, 2 KB

```
HOLD PROGRAM - BUILD NOTES
Arjun White, March 9, 2026
For whoever is drawing the logic


WHAT I NEED
- I code what is drawn. If a branch isn't on the page it won't be in the program, and I won't
  guess. The 2019 chart has a box that says "handle as usual". Please, no.
- One routine per page. Say at the top what sets it off.
- Number the boxes so we can say "3.4" on the phone.
- Every way out of every decision labelled, and going somewhere.
- Standard flowchart shapes. The 2019 one used diamonds for everything.
- One page showing every status a hold can be in and what moves it from one to the next.
  Same status names on every page.
- 11 x 17 is fine. If I have to zoom in to read it, it's too small.


WHAT IT RUNS ON
- One web app, one Postgres database, hosted. Server clock and everything stored is UTC.
- Four things can change a hold, each running on its own whenever it feels like it:
    a. the desk screen (two people, sometimes three)
    b. the client's link (let it go, sign, pay)
    c. messages coming in from the signing company, the card company and the bank feed
    d. the timer, which wakes up every 15 minutes, on the quarter hour
- I can run anything I like inside a database transaction.


SIGNING COMPANY, CARD COMPANY AND BANK FEED
- They send us a message when something happens. Each has its own event ID, and the time the client
  actually did it, as well as the time it was sent.
- They keep sending until we say we got it, so the same one can turn up more than once.
- No promise about order.
- Usually here in seconds. Worst case on the signing company's own status page last year was 40 minutes.
- Both the signing company and the card company also have a lookup. I can ask "what's the state of this
  agreement / this payment" at any time and get an answer in a second or two.
- ACH: we hear when it's sent, and we hear if it comes back. Nobody sends us a message to say it's good.


EMAIL AND TEXT
- The mail service tells us if a message bounced, normally within a minute or two.
- It doesn't tell us whether anybody read it.
- Texting is set up for staff phones only. Client notices go by email.


NOT IN THIS BUILD
- Invoicing, insurance certificates, the paint crew schedule, changes to a booked stage.
- Moving the old calendar over. I'll load open holds by hand the weekend before.


I'm here from Monday the 16th for six weeks.
AW
```

## challenge\_log\_2025.csv

[Open the file](inputs/challenge_log_2025.csv) · CSV table, 35 KB

| challenge\_no | stage | challenger | first\_day | last\_day | challenger\_rent | holder | notice\_sent\_pt | answer\_due\_pt | answer | answered\_pt | hold\_off\_utc | judy\_asked\_pt | judy\_replied\_pt | judy\_said | challenger\_walked\_pt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C25-001 | 1 | Tall Grass Media | 2025-02-03 | 2025-02-04 | 8400 | Low Tide Docs | 2025-01-06 10:40 | 2025-01-07 10:40 | released | 2025-01-06 15:58 | 2025-01-07T01:03:00Z |   |   |   |   |
| C25-002 | 1 | Fourth Wall Branded | 2025-02-17 | 2025-02-19 | 12600 | Hollow Reed Films | 2025-01-09 11:56 | 2025-01-10 11:56 | released | 2025-01-09 14:51 | 2025-01-09T23:09:00Z |   |   |   |   |
| C25-003 | 1 | Hollow Reed Films | 2025-02-05 | 2025-02-06 | 8400 | Copper Wren Pictures | 2025-01-15 16:42 | 2025-01-16 16:42 | booked | 2025-01-16 16:18 |   |   |   |   |   |
| C25-004 | 5 | Juniper Lot Films | 2025-03-05 | 2025-03-06 | 10400 | Halcyon Row Pictures | 2025-01-20 10:43 | 2025-01-21 10:43 | none |   | 2025-01-24T21:08:00Z | 2025-01-21 11:06 | 2025-01-24 11:32 | let it go |   |
| C25-005 | 6 | Meridian Unscripted | 2025-02-08 | 2025-02-08 | 1450 | Harrow &amp; Pike | 2025-01-20 12:50 | 2025-01-21 12:50 | released | 2025-01-21 09:25 | 2025-01-21T18:38:00Z |   |   |   |   |
| C25-006 | 2 | Yucca Flat Films | 2025-02-12 | 2025-02-15 | 19200 | Cold Spring Music Video | 2025-01-20 13:02 | 2025-01-21 13:02 | none |   |   |   |   |   | 2025-01-22 14:23 |
| C25-007 | 3 | Zephyr Commercial | 2025-02-26 | 2025-02-27 | 7200 | Odd Lantern Pictures | 2025-01-20 14:36 | 2025-01-21 14:36 | booked | 2025-01-20 17:50 |   |   |   |   |   |
| C25-008 | 5 | Bluebird Casting | 2025-03-03 | 2025-03-07 | 26000 | Halcyon Row Pictures | 2025-01-23 14:10 | 2025-01-24 14:10 | none |   |   | 2025-01-24 14:59 | 2025-01-24 15:27 | keep it |   |
| C25-009 | 6 | Two Suitcases | 2025-02-07 | 2025-02-08 | 2900 | Larkmoor Television | 2025-01-24 11:49 | 2025-01-27 11:49 | released | 2025-01-24 16:11 | 2025-01-25T00:35:00Z |   |   |   |   |
| C25-010 | 3 | Pinyon Street Pictures | 2025-02-25 | 2025-02-25 | 3600 | Nine Palms Commercial | 2025-01-24 12:49 | 2025-01-27 12:49 | booked | 2025-01-24 15:42 |   |   |   |   |   |
| C25-011 | 3/4 | Nine Palms Commercial | 2025-03-13 | 2025-03-13 | 6600 | Tall Grass Media | 2025-01-27 15:48 | 2025-01-28 15:48 | released | 2025-01-28 09:05 | 2025-01-28T17:19:00Z |   |   |   |   |
| C25-011 | 3/4 | Nine Palms Commercial | 2025-03-13 | 2025-03-13 | 6600 | Western Slate | 2025-01-27 15:48 | 2025-01-28 15:48 | released | 2025-01-28 12:23 | 2025-01-28T21:31:00Z |   |   |   |   |
| C25-012 | 1 | Sycamore Kids Network | 2025-03-10 | 2025-03-11 | 8400 | Quarterday Films | 2025-01-28 09:09 | 2025-01-29 09:09 | released | 2025-01-28 17:45 | 2025-01-29T17:44:00Z |   |   |   |   |
| C25-012 | 1 | Sycamore Kids Network | 2025-03-10 | 2025-03-11 | 8400 | Tin Roof Agency | 2025-01-28 09:09 | 2025-01-29 09:09 | released | 2025-01-28 14:03 | 2025-01-28T23:07:00Z |   |   |   |   |
| C25-013 | 2 | Harrow &amp; Pike | 2025-02-25 | 2025-02-28 | 19200 | Saltbox Creative | 2025-01-31 10:02 | 2025-02-03 10:02 | released | 2025-01-31 13:32 | 2025-01-31T22:26:00Z |   |   |   |   |
| C25-014 | 1 | Overlook Arts | 2025-03-03 | 2025-03-05 | 12600 | Saltbox Creative | 2025-01-31 13:17 | 2025-02-03 13:17 | none |   | 2025-02-04T17:40:00Z |   |   |   |   |
| C25-015 | 3 | Fennel Street Content | 2025-03-03 | 2025-03-05 | 10800 | Palisade Six | 2025-02-11 10:59 | 2025-02-12 10:59 | released | 2025-02-11 13:46 | 2025-02-11T22:45:00Z |   |   |   |   |
| C25-016 | 3/4 | Palisade Six | 2025-02-27 | 2025-03-01 | 19800 | Pinyon Street Pictures | 2025-02-12 11:05 | 2025-02-13 11:05 | not needed |   |   |   |   |   | 2025-02-12 13:31 |
| C25-017 | 3 | Overlook Arts | 2025-03-05 | 2025-03-08 | 14400 | Ninth Reel | 2025-02-13 16:36 | 2025-02-14 16:36 | released | 2025-02-13 17:38 | 2025-02-14T01:50:00Z |   |   |   |   |
| C25-018 | 3/4 | Tin Roof Agency | 2025-03-11 | 2025-03-15 | 33000 | Zephyr Commercial | 2025-02-13 17:17 | 2025-02-14 17:17 | released | 2025-02-14 09:39 | 2025-02-14T18:20:00Z |   |   |   |   |
| C25-019 | 4 | Brackish Water Films | 2025-03-17 | 2025-03-19 | 10200 | Larkmoor Television | 2025-02-21 10:10 | 2025-02-24 10:10 | none |   |   | 2025-02-24 12:44 | 2025-02-27 14:42 | let it go | 2025-02-25 11:57 |
| C25-020 | 6 | Nine Palms Commercial | 2025-04-09 | 2025-04-09 | 1450 | Western Slate | 2025-02-24 11:32 | 2025-02-25 11:32 | none |   |   |   |   |   | 2025-02-25 17:30 |
| C25-021 | 5 | Odd Lantern Pictures | 2025-03-17 | 2025-03-17 | 5200 | Larkmoor Television | 2025-02-25 15:08 | 2025-02-26 15:08 | booked | 2025-02-26 10:22 |   |   |   |   |   |
| C25-022 | 3/4 | Two Suitcases | 2025-04-17 | 2025-04-17 | 6600 | Halcyon Row Pictures | 2025-03-07 13:50 | 2025-03-10 13:50 | released | 2025-03-07 17:01 | 2025-03-10T16:10:00Z |   |   |   |   |
| C25-023 | 3 | Odd Lantern Pictures | 2025-03-31 | 2025-03-31 | 3600 | Larkmoor Television | 2025-03-07 14:33 | 2025-03-10 14:33 | released | 2025-03-10 09:27 | 2025-03-10T17:20:00Z |   |   |   |   |
| C25-024 | 5 | Fourth Wall Branded | 2025-04-21 | 2025-04-25 | 26000 | Nine Palms Commercial | 2025-03-10 13:29 | 2025-03-11 13:29 | released | 2025-03-10 14:36 | 2025-03-10T22:59:00Z |   |   |   |   |
| C25-024 | 5 | Fourth Wall Branded | 2025-04-21 | 2025-04-25 | 26000 | Western Slate | 2025-03-10 13:29 | 2025-03-11 13:29 | released | 2025-03-10 16:29 | 2025-03-10T23:55:00Z |   |   |   |   |
| C25-025 | 1 | Small Hours Films | 2025-03-28 | 2025-03-28 | 4200 | Fourth Wall Branded | 2025-03-11 14:03 | 2025-03-12 14:03 | booked | 2025-03-11 15:09 |   |   |   |   |   |
| C25-026 | 1 | Fennel Street Content | 2025-03-26 | 2025-03-26 | 4200 | Juniper Lot Films | 2025-03-13 15:54 | 2025-03-14 15:54 | none |   |   |   |   |   | 2025-03-17 12:55 |
| C25-027 | 1 | Velvet Rope Live | 2025-04-22 | 2025-04-26 | 21000 | Overlook Arts | 2025-03-18 12:32 | 2025-03-19 12:32 | none |   | 2025-03-24T18:32:00Z |   |   |   |   |
| C25-028 | 1 | Bright Alley Studio | 2025-04-30 | 2025-04-30 | 4200 | Nine Palms Commercial | 2025-03-19 15:33 | 2025-03-20 15:33 | released | 2025-03-20 09:08 | 2025-03-20T17:25:00Z |   |   |   |   |
| C25-029 | 4 | Small Hours Films | 2025-04-24 | 2025-04-25 | 6800 | Halcyon Row Pictures | 2025-03-20 16:52 | 2025-03-21 16:52 | released | 2025-03-21 09:33 | 2025-03-21T17:08:00Z |   |   |   |   |
| C25-029 | 4 | Small Hours Films | 2025-04-24 | 2025-04-25 | 6800 | Fourth Wall Branded | 2025-03-20 16:52 | 2025-03-21 16:52 | released | 2025-03-21 13:25 | 2025-03-21T21:24:00Z |   |   |   |   |
| C25-030 | 4 | Bluebird Casting | 2025-04-24 | 2025-04-24 | 3400 | Copper Wren Pictures | 2025-03-21 10:28 | 2025-03-24 10:28 | released | 2025-03-21 14:51 | 2025-03-21T22:06:00Z |   |   |   |   |
| C25-031 | 5 | Meridian Unscripted | 2025-04-18 | 2025-04-19 | 10400 | Harrow &amp; Pike | 2025-03-24 12:22 | 2025-03-25 12:22 | booked | 2025-03-25 09:42 |   |   |   |   |   |
| C25-032 | 4 | Brackish Water Films | 2025-04-14 | 2025-04-15 | 6800 | Roadrunner Auto Spots | 2025-03-25 13:00 | 2025-03-26 13:00 | released | 2025-03-25 14:30 | 2025-03-25T21:51:00Z |   |   |   |   |
| C25-033 | 2 | Iron Gate Games | 2025-04-28 | 2025-04-28 | 4800 | Fennel Street Content | 2025-03-31 09:07 | 2025-04-01 09:07 | none |   |   |   |   |   | 2025-04-02 09:21 |
| C25-034 | 5 | Sycamore Kids Network | 2025-04-28 | 2025-04-30 | 15600 | Larkmoor Television | 2025-03-31 11:12 | 2025-04-01 11:12 | none |   |   | 2025-04-01 13:23 | 2025-04-04 17:56 | let it go | 2025-04-02 11:27 |
| C25-035 | 3 | Nine Palms Commercial | 2025-04-14 | 2025-04-14 | 3600 | Dipper Street Productions | 2025-03-31 13:37 | 2025-04-01 13:37 | booked | 2025-04-01 12:15 |   |   |   |   |   |
| C25-036 | 4 | Cold Spring Music Video | 2025-05-14 | 2025-05-16 | 10200 | Loma Verde Spots | 2025-04-04 12:59 | 2025-04-07 12:59 | none |   |   |   |   |   | 2025-04-08 17:18 |
| C25-037 | 4 | Overlook Arts | 2025-05-22 | 2025-05-22 | 3400 | Cold Spring Music Video | 2025-04-09 11:35 | 2025-04-10 11:35 | released | 2025-04-09 16:54 | 2025-04-10T16:12:00Z |   |   |   |   |
| C25-037 | 4 | Overlook Arts | 2025-05-22 | 2025-05-22 | 3400 | Iron Gate Games | 2025-04-09 11:35 | 2025-04-10 11:35 | released | 2025-04-09 15:43 | 2025-04-10T00:03:00Z |   |   |   |   |
| C25-038 | 1 | Quarterday Films | 2025-05-23 | 2025-05-24 | 8400 | Hollow Reed Films | 2025-04-09 15:27 | 2025-04-10 15:27 | released | 2025-04-10 09:58 | 2025-04-10T18:07:00Z |   |   |   |   |
| C25-038 | 1 | Quarterday Films | 2025-05-23 | 2025-05-24 | 8400 | Tall Grass Media | 2025-04-09 15:27 | 2025-04-10 15:27 | released | 2025-04-09 17:15 | 2025-04-10T16:11:00Z |   |   |   |   |
| C25-039 | 3/4 | Copper Wren Pictures | 2025-05-22 | 2025-05-23 | 13200 | Dipper Street Productions | 2025-04-10 12:13 | 2025-04-11 12:13 | released | 2025-04-10 14:06 | 2025-04-10T21:54:00Z |   |   |   |   |
| C25-040 | 4 | Western Slate | 2025-05-01 | 2025-05-03 | 10200 | Copper Wren Pictures | 2025-04-14 13:26 | 2025-04-15 13:26 | not needed |   |   |   |   |   | 2025-04-15 10:38 |
| C25-041 | 1 | Roadrunner Auto Spots | 2025-05-21 | 2025-05-21 | 4200 | Cold Spring Music Video | 2025-04-16 13:24 | 2025-04-17 13:24 | released | 2025-04-16 14:19 | 2025-04-16T21:45:00Z |   |   |   |   |
| C25-042 | 5 | Bluebird Casting | 2025-05-01 | 2025-05-02 | 10400 | Larkmoor Television | 2025-04-17 15:14 | 2025-04-21 15:14 | none |   | 2025-04-24T23:35:00Z | 2025-04-21 17:53 | 2025-04-24 14:47 | let it go |   |
| C25-043 | 5 | Nine Palms Commercial | 2025-05-07 | 2025-05-08 | 10400 | Tin Roof Agency | 2025-04-21 13:17 | 2025-04-22 13:17 | released | 2025-04-21 16:05 | 2025-04-22T00:15:00Z |   |   |   |   |
| C25-044 | 1 | Kestrel &amp; Dunn | 2025-05-13 | 2025-05-17 | 21000 | Palisade Six | 2025-04-22 13:08 | 2025-04-23 13:08 | released | 2025-04-22 15:13 | 2025-04-22T22:45:00Z |   |   |   |   |
| C25-045 | 1 | Hollow Reed Films | 2025-06-02 | 2025-06-04 | 12600 | Marlowe Tabletop | 2025-04-23 10:40 | 2025-04-24 10:40 | booked | 2025-04-23 11:46 |   |   |   |   |   |
| C25-046 | 3 | Tin Roof Agency | 2025-05-08 | 2025-05-09 | 7200 | Copper Wren Pictures | 2025-04-23 12:43 | 2025-04-24 12:43 | none |   | 2025-04-29T18:43:00Z |   |   |   |   |
| C25-047 | 3 | Quarterday Films | 2025-05-27 | 2025-05-27 | 3600 | Overlook Arts | 2025-04-24 10:52 | 2025-04-25 10:52 | booked | 2025-04-24 15:10 |   |   |   |   |   |
| C25-048 | 1 | Tin Roof Agency | 2025-05-08 | 2025-05-10 | 12600 | Dipper Street Productions | 2025-04-25 10:00 | 2025-04-28 10:00 | none |   |   | 2025-04-28 11:19 | 2025-05-01 16:17 | let it go | 2025-04-29 14:09 |
| C25-049 | 3 | Fennel Street Content | 2025-05-20 | 2025-05-20 | 3600 | Plain Jane Beauty | 2025-04-30 17:29 | 2025-05-01 17:29 | released | 2025-05-01 10:23 | 2025-05-01T18:28:00Z |   |   |   |   |
| C25-050 | 3/4 | Brackish Water Films | 2025-05-21 | 2025-05-22 | 13200 | Plain Jane Beauty | 2025-04-30 17:32 | 2025-05-01 17:32 | booked | 2025-05-01 09:09 |   |   |   |   |   |
| C25-051 | 2 | Palisade Six | 2025-05-20 | 2025-05-24 | 24000 | Bright Alley Studio | 2025-05-02 12:26 | 2025-05-05 12:26 | booked | 2025-05-02 14:29 |   |   |   |   |   |
| C25-052 | 1 | Two Suitcases | 2025-06-13 | 2025-06-14 | 8400 | Juniper Lot Films | 2025-05-02 14:10 | 2025-05-05 14:10 | none |   |   |   |   |   | 2025-05-06 11:16 |
| C25-053 | 2 | Dry Dock Digital | 2025-06-02 | 2025-06-03 | 9600 | Small Hours Films | 2025-05-05 11:16 | 2025-05-06 11:16 | released | 2025-05-05 12:57 | 2025-05-05T20:35:00Z |   |   |   |   |

… (125 more rows and more columns in the original file)

## double\_bookings\_2025.pdf

[Open the file](inputs/double_bookings_2025.pdf) · PDF, 64 KB

```
--- page 1 of 2 ---
SY-11 double booking forms, 2025
page 1
Saticoy Yard Stages: double bookings, 2025
One form for each time two jobs had the same stage, or one could not start because of the other. Printed for
Judy Reed by Christine Reynolds, January 14, 2026. Form SY-11.
INC-25-01
Date: Mon Feb 10, 2025
Stage: 5
By: C. Reynolds
Cause (tick one): ☒ Desk did not check calendar   ☐ Client error   ☐ Other (explain)
Velvet Rope Live wrapped Saturday night, Feb 8. Zephyr Commercial was booked for Monday Feb 10 and
loaded in at 7:00 am onto a floor with tire marks and half a logo on it. Arthur's crew had planned to paint
Monday. Calendar showed Stage 5 open on Monday when Zephyr was booked. Zephyr shot Tuesday
instead. We covered their crew for the day.
Cost to us: $4,900
INC-25-02
Date: Thu Apr 3, 2025
Stage: 3
By: C. Reynolds
Cause (tick one): ☒ Desk did not check calendar   ☐ Client error   ☐ Other (explain)
Iron Gate Games had 3/4 for Apr 3 and 4, booked in February. Linda booked Marlowe Tabletop on Stage 3
for Apr 3, in March. Both turned up. The Stage 3 column was empty. Iron Gate's booking was in the 3/4
column. Marlowe was moved to Stage 1 at our cost, with a pre-light lost.
Cost to us: $11,350
INC-25-03
Date: Wed Jun 11, 2025
Stage: 1
By: E. Ray
Cause (tick one): ☒ Desk did not check calendar   ☐ Client error   ☐ Other (explain)
Challenge C25-066. Western Slate challenged Ninth Reel (first) and Two Suitcases (second) for June 24
and 25. Two Suitcases signed and paid within the hour on June 10 and Christine booked them. Ninth Reel
signed and paid the next morning at 10:40, inside their time. Two clients, both with signed agreements. Judy
settled it by giving Two Suitcases two free days in July.
Cost to us: $6,200
INC-25-04
Date: Tue Jul 15, 2025
Stage: 4
By: C. Reynolds
Cause (tick one): ☒ Desk did not check calendar   ☐ Client error   ☐ Other (explain)
Sycamore Kids Network on Stage 4, booked June 20, for July 15 to 17. Roadrunner Auto Spots had been
booked on 3/4 for July 16 since June 3. Found the day before when Roadrunner called about the wall. Same
as April. Stage 4 column had nothing in it when Sycamore was booked.
Cost to us: $8,800

--- page 2 of 2 ---
SY-11 double booking forms, 2025
page 2
INC-25-05
Date: Wed Sep 17, 2025
Stage: 5
By: E. Ray
Cause (tick one): ☐ Desk did not check calendar   ☐ Client error   ☒ Other (explain)
Challenge C25-105. Cold Spring Music Video's time ran out at 5:05 pm. Nothing from them on the log so the
hold came off at 5:30 and Zephyr Commercial was booked. Cold Spring had signed at 4:58 and paid at 5:02.
The signing company's message got to us at 5:36. Cold Spring had the receipt. Settled with a credit against
their October job.
Cost to us: $5,600
INC-25-06
Date: Fri Nov 14, 2025
Stage: 2
By: C. Reynolds
Cause (tick one): ☒ Desk did not check calendar   ☐ Client error   ☐ Other (explain)
Bright Alley Studio wrapped Thursday Nov 13. Plain Jane Beauty was booked for Friday Nov 14, 8:00 am
call. Nobody had told Arthur. Crew painted from 5:00 am and Plain Jane started at 2:00 pm on a floor that
was not dry at the edges. Overtime for the crew and half a day back to the client. Calendar had Friday open.
Cost to us: $3,750
```

## hold\_desk\_interviews\_2026-03.docx

[Open the file](inputs/hold_desk_interviews_2026-03.docx) · Word document, 39 KB

Notes by Linh Martinez, March 3 to 6, 2026. Mostly their words, tidied up. The 2024 house rules and Judy's February 27 email were on the table for all of these.

#### Evelyn Ray, stage manager, runs the hold desk. Tuesday March 3

- Day to day: a request comes in by phone or email, I look at the calendar, I log the hold, I tell them where they stand. "You're first on everything" or "you're second on the Wednesday." They want it by day, not one number.

- On the calendar each stage is its own column, and 3/4 is another column. Seven columns for six stages. Christine colors them.

- People add days all the time. If a client adds a day, they join the line on that day when they asked for it. The days they already had keep their old place. If they want different days altogether, that is a new hold.

- Telling people: when a hold comes off I tell them. When somebody moves up to first on all their days I tell them that too, because that's when they start calling their insurance people. Moving from third to second I don't bother.

- On notices that don't arrive: "If the email bounces they haven't had notice. I get on the phone, and their clock starts when I've actually got them. The others on the same challenge, their clocks started when theirs went out."

- On pile-ons: "Sometimes a second client challenges the same hold while the first challenge is still running. Nobody gets a fresh day because a second person showed up. Same clock."

- On challengers who give up: "They can walk any time before they're booked. Their hold comes off, they get their money back. Anybody who hasn't answered yet goes back to sitting where they were, no clock. If somebody already let go, that's done, I don't put them back. And if somebody already said yes and paid, they said yes."

- The worst one: "Last June, Stage 6. Palisade Six gets challenged. They say yes, they sign, they pay, well inside their time. Except Palisade is only second on their own last day, there's another client ahead of them on that Friday. So they can't be booked yet. They're just another client who's ready and isn't first. So I sent the Friday people a notice for Palisade, full clock, starting from when Palisade paid. And the client who challenged Palisade had to sit there until that got settled. That was the right way to do it. It took me two days to work out it was the right way."

- "I'd like to stop being the only person who knows how this works."

#### Christine Reynolds, desk coordinator. Wednesday March 4

- Works the desk with Evelyn; Linda Stone covers Thursdays and vacations. Christine keeps the challenge log. When the time is up on a challenge nothing tells her. She goes through the open ones "when I get to it, usually a morning, not every morning."

- If a hold belongs to a house account she stops and emails Judy. "I ask her once the time's run out and they haven't answered. No point bugging her before."

- In 2025 if an answer came in late and the hold was still up, they usually let it ride. "Judy has put a stop to that."

- The log is typed by hand in our time. The two columns that end in utc she pastes from the calendar tool's history.

- Phone lines drop when the Stage 1 air handler kicks in. Wants a headset.

#### Arthur Clark, stages and paint. Thursday March 5

- Stages 2 and 5 are the cycs. Floor and walls get repainted after every job, no exceptions, it's in the agreement that they hand it over scuffed and the next client gets it clean.

- "It takes the day. The paint day is the day after they wrap. I've got a crew Monday to Saturday, never Sunday, and not when the yard's closed. If they wrap on a Saturday, nobody is on that floor until I've painted it Monday, so it's Tuesday before you can have it."

- "The paint day belongs to the job that made the mess. Whoever's holding the stage is holding my day too, same place in line. I've said this."

- He does not use the calendar. He walks over and asks.

- Opening up 3/4 is a two-hour job with the forklift, done before call. Not a scheduling problem.

- Wants the new program to print his week. Told him that's later.

#### Guadalupe Burns, accounting. Friday March 6

- Card: approved is paid. Wire: paid when the bank shows it in. ACH: see her reply on Judy's email. "A screenshot of a bank app is not a deposit."

- She gets told about refunds by someone leaning into her office. She would like a list. She sends every refund herself and wants to keep it that way: "The program can tell me who and how much. It does not get to move money."

- About a third of deposits come by ACH, more from the bigger clients.

- Insurance certificates: Janet Moretti at the broker sends them direct. They arrive when they arrive.

## hold\_process\_2019.png

[Open the file](inputs/hold_process_2019.png) · picture, 135 KB

Picture, 1430 x 1105 pixels (135 KB).

## house\_rules\_SY-04\_2024-09.docx

[Open the file](inputs/house_rules_SY-04_2024-09.docx) · Word document, 38 KB

**Stage Holds and Challenges: House Rules**

SY-04, revised September 12, 2024. Sent to every client with their first hold. Six stages, North Hollywood, Los Angeles.

##### 1. What a hold is

A hold is a place in line for a stage on certain days. It costs nothing and it is not a booking. We log every hold with the date and time it was made.

##### 2. Place in line

Place in line is kept stage by stage and day by day, in the order the holds were logged. The same client can be first on Monday and second on Tuesday.

We keep no more than three holds on any stage on any day. If a request would be fourth on any of its days we do not log it, and the desk offers other dates or another stage.

##### 3. Stages 3 and 4 together

Stages 3 and 4 can be opened up and taken as one stage, sold as "3/4". A hold on 3/4 takes a place in line on both.

##### 4. Full run only

A hold is for the whole run of days asked for. We do not split a run or keep the leftovers. If a hold comes off for any reason, it comes off in full.

##### 5. Ready to book

A client is ready to book when we have all three: the signed Stage Agreement, the deposit (50% of stage rent), and a certificate of insurance naming Saticoy Yard Stages.

##### 6. Booking

A client who is ready and is first on every day of their run is booked. Nobody is booked while another hold is ahead of them on any day of the run.

When a stage is booked, every other hold that touches any of those days on that stage comes off, and we tell those clients the same day.

##### 7. Challenges

A client who is ready but is not first on every day may challenge. Every hold ahead of them, on any day of their run, gets notice at the same time.

Each of those clients has 24 hours from the notice to answer. Each one's time runs separately.

##### 8. Answers

- Book it: get ready to book under rule 5 within the time.

- Drop to second: let the challenger go ahead of you and keep the hold behind them.

- Let it go: the hold comes off.

- If we hear nothing in the time allowed, the hold comes off.

##### 9. A quick answer does not change the line

Place in line is what counts. If the second hold says yes while the first hold still has time to answer, the second hold waits for the first.

##### 10. Deposits

Deposits can be paid by card, wire or ACH. No checks. If a client has paid a deposit and the stage goes to somebody else, the deposit goes back in full by the way it came.

##### 11. After a stage is booked

Cancellations and date changes on a booked stage are covered by the Stage Agreement, not by these rules.

## seven\_cases\_ER.docx

[Open the file](inputs/seven_cases_ER.docx) · Word document, 39 KB

Evelyn Ray, March 9, 2026. These are things that have really happened, moved to this spring with the names shuffled. Nobody else has holds on these days. All times are ours. New rules apply throughout.

#### Case 1

| **Client**            | **Stage** | **Days held**           | **Hold logged**  |
|-----------------------|-----------|-------------------------|------------------|
| Brackish Water Films  | 1         | Mon Apr 6 to Wed Apr 8  | Mar 3, 10:12 am  |
| Nine Palms Commercial | 1         | Mon Apr 6 to Tue Apr 7  | Mar 9, 3:40 pm   |
| Kestrel & Dunn        | 1         | Wed Apr 8 to Fri Apr 10 | Mar 12, 11:05 am |

- Thu Mar 26, 4:20 pm: Nine Palms has signed and their card deposit goes through. The notice to Brackish is delivered right away.

- Mon Mar 30, 1:55 pm: Brackish signs. 2:05 pm: Brackish pays the deposit by card.

#### Case 2

| **Client**           | **Stage** | **Days held**            | **Hold logged** |
|----------------------|-----------|--------------------------|-----------------|
| Odd Lantern Pictures | 3         | Mon Apr 20 to Wed Apr 22 | Mar 30, 9:48 am |
| Tall Grass Media     | 4         | Tue Apr 21 to Thu Apr 23 | Apr 1, 2:20 pm  |
| Meridian Unscripted  | 3/4       | Tue Apr 21 to Wed Apr 22 | Apr 2, 10:30 am |
| Bluebird Casting     | 4         | Thu Apr 23 to Fri Apr 24 | Apr 6, 4:15 pm  |

- Wed Apr 8, 2:15 pm: Meridian has signed and their wire shows in the bank. Notices go out and are delivered.

- Wed Apr 8, 3:30 pm: Odd Lantern lets it go.

- Thu Apr 9, 2:06 pm: Tall Grass signs. 2:11 pm: they pay the deposit by card.

- The card company's message reaches us at 2:12 pm and again at 2:13 pm. The signing company's message reaches us at 2:41 pm.

#### Case 3

| **Client**       | **Stage** | **Days held**            | **Hold logged**      |
|------------------|-----------|--------------------------|----------------------|
| Saltbox Creative | 2         | Mon Apr 13 to Wed Apr 15 | Mar 24, 1:25 pm      |
| Loma Verde Spots | 2         | Thu Apr 9 to Sat Apr 11  | Tue Mar 31, 11:00 am |

- Tue Mar 31, 11:30 am: Loma Verde has signed and their card deposit goes through. They want to be booked.

- Wed Apr 1, 10:50 am: Saltbox signs. 11:05 am: Saltbox sends the deposit by ACH. The bank never sends it back.

#### Case 4

| **Client**           | **Stage** | **Days held**            | **Hold logged** |
|----------------------|-----------|--------------------------|-----------------|
| Copper Wren Pictures | 1         | Mon Apr 27 to Tue Apr 28 | Apr 1, 9:30 am  |
| Dry Dock Digital     | 1         | Tue Apr 28 to Wed Apr 29 | Apr 2, 12:10 pm |
| Juniper Lot Films    | 1         | Mon Apr 27 to Wed Apr 29 | Apr 7, 10:45 am |
| Small Hours Films    | 1         | Wed Apr 29               | Apr 8, 5:05 pm  |

- Thu Apr 9, 10:00 am: Juniper Lot has signed and their card deposit goes through. Notice to Dry Dock is delivered. Notice to Copper Wren bounces. Evelyn gets Copper Wren on the phone at 1:30 pm.

- Thu Apr 9, 11:20 am: Dry Dock has signed and their card deposit goes through.

- Fri Apr 10, 12:45 pm: Copper Wren signs. 1:10 pm: Copper Wren sends the deposit by ACH.

- Tue Apr 14, 11:40 am: the bank sends Copper Wren's ACH back, insufficient funds.

#### Case 5

| **Client**            | **Stage** | **Days held**            | **Hold logged**  |
|-----------------------|-----------|--------------------------|------------------|
| Harrow & Pike         | 6         | Wed Apr 15 to Thu Apr 16 | Mar 20, 10:00 am |
| Fennel Street Content | 6         | Mon Apr 13 to Wed Apr 15 | Mar 23, 3:15 pm  |
| Quarterday Films      | 6         | Mon Apr 13 to Tue Apr 14 | Mar 25, 9:20 am  |

- Mon Mar 30, 3:00 pm: Quarterday has signed and their card deposit goes through. Any notice is delivered right away.

- Tue Mar 31, 10:00 am: Fennel Street has signed and their card deposit goes through.

- Wed Apr 1, 9:40 am: Harrow & Pike has signed and their card deposit goes through.

#### Case 6

| **Client**                        | **Stage** | **Days held**            | **Hold logged**  |
|-----------------------------------|-----------|--------------------------|------------------|
| Pinyon Street Pictures            | 1         | Mon Apr 20 to Tue Apr 21 | Mar 16, 11:00 am |
| Overlook Arts                     | 1         | Tue Apr 21 to Thu Apr 23 | Mar 18, 2:35 pm  |
| Pinyon Street Pictures, added day | 1         | Wed Apr 22               | Mar 24, 4:10 pm  |

- Tue Apr 7, 11:00 am: Pinyon Street has signed and their card deposit goes through for all three days. Any notice is delivered right away.

- Wed Apr 8, 9:30 am: Overlook Arts has signed and their card deposit goes through.

#### Case 7

| **Client**          | **Stage** | **Days held**          | **Hold logged**  |
|---------------------|-----------|------------------------|------------------|
| Larkmoor Television | 5         | Mon May 4 to Fri May 8 | Apr 6, 9:15 am   |
| Tin Roof Agency     | 5         | Thu May 7 to Fri May 8 | Apr 14, 1:00 pm  |
| Gable & Moss        | 5         | Sat May 9              | Apr 16, 10:20 am |

- Thu Apr 23, 6:40 pm: Tin Roof has signed online and their card deposit goes through. The notice to Larkmoor is delivered right away.

- Larkmoor never answers.

- Judy is traveling from Thursday evening and picks up nothing until Mon Apr 27, 10:00 am. Then she says let it go.

## stage\_sheet\_2026.xlsx

[Open the file](inputs/stage_sheet_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Stages**

| Saticoy Yard Stages: stage sheet 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Stage | Type | Size (ft) | Sq ft | Grid height (ft) | Day rate 2026 | Between jobs | Remarks |
| 1 | Black box | 80 x 100 | 8000 | 24 | 4400 | Sweep, same evening | Quietest floor. Air handler off for sound takes. |
| 2 | White cyc, 3 walls | 70 x 80 | 5600 | 20 | 5000 | Repaint, 1 day | Drive-in door, 14 ft |
| 3 | Sound stage | 60 x 80 | 4800 | 20 | 3750 | Sweep, same evening | Shares moving wall with 4 |
| 4 | Sound stage | 60 x 75 | 4500 | 20 | 3550 | Sweep, same evening | Shares moving wall with 3 |
| 3/4 | 3 and 4 opened up | 120 x 80 (approx.) | 9300 | 20 | 6900 | Sweep, same evening | Same floor as 3 and 4, wall open |
| 5 | Green cyc, 2 walls | 75 x 85 | 6375 | 22 | 5400 | Repaint, 1 day | Can be painted blue on request, two paint days, quoted separately |
| 6 | Insert stage | 30 x 40 | 1200 | 14 | 1500 | Sweep, same evening | Tabletop and product |
| Deposit is 50% of stage rent. Paint days are not charged. |   |   |   |   |   |   |   |
| Rates from January 1, 2026. 2025 rates are in the archive folder. |   |   |   |   |   |   |   |

**Sheet: Closed days 2026**

| Days the yard is closed, 2026 |   |   |
|---|---|---|
| Date | Day | Reason |
| 2026-01-01 | Thursday | New Year's Day |
| 2026-02-16 | Monday | Presidents' Day |
| 2026-03-27 | Friday | LADWP service upgrade, power off all day |
| 2026-04-03 | Friday | Good Friday |
| 2026-05-25 | Monday | Memorial Day |
| 2026-07-03 | Friday | Independence Day (observed) |
| 2026-09-07 | Monday | Labor Day |
| 2026-11-26 | Thursday | Thanksgiving |
| 2026-11-27 | Friday | Day after Thanksgiving |
| 2026-12-24 | Thursday | Christmas Eve |
| 2026-12-25 | Friday | Christmas Day |
| Closed means no desk, no accounting and no paint crew. A job already booked can still shoot, except March 27. |   |   |
| Desk hours on all other weekdays: 9:00 am to 6:00 pm. No desk on Saturday or Sunday. |   |   |

**Sheet: House accounts**

| House accounts |   |   |   |   |
|---|---|---|---|---|
| Client | Since | Usual stage | Our contact | 2025 stage rent |
| Larkmoor Television | 2016 | 5, 2 | Linda Stone | 318400 |
| Halcyon Row Pictures | 2018 | 1, 3/4 | Judy Reed | 241950 |
| Dipper Street Productions | 2021 | 2, 6 | Linda Stone | 126300 |
| Added or removed by Judy only. |   |   |   |   |
