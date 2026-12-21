# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## beta-questions.csv

[Open the file](inputs/beta-questions.csv) · CSV table, 3 KB

| date | showroom | login | question | what\_we\_told\_them | answered\_by |
|---|---|---|---|---|---|
| 2026-07-28 | Harrow &amp; Vail Fabrics | Manager | Turned it on this morning and nobody got anything. We have about 40 late loans. Is it broken? | Not broken. It doesn't catch up on reminders whose day has passed. Use Send now for the old ones. Anything still ahead will go. | Christine Jimenez |
| 2026-07-28 | Marchetti Weaves | Front desk | Where do I change the email? I don't have Settings. | Only Managers and Owners have Settings. Ask your manager. | Christine Jimenez |
| 2026-07-29 | Lindqvist Wallcoverings | Owner | Client's due date was Sunday + 3 and it went Wednesday, fine, but another one was due Wed and the late one went Monday instead of Saturday? | Saturday is closed in your Hours, so late ones wait for the next open day. | Christine Jimenez |
| 2026-07-30 | Harrow &amp; Vail Fabrics | Front desk | They sent back 2 of 5. Will it still ask for all 5? | No, only what's still out. | Christine Jimenez |
| 2026-07-31 | Marchetti Weaves | Manager | Designer replied to the reminder asking for another week. Where do I see that in Memobook? | You don't, it goes to your reply-to address. Then change the due date on the loan and the reminders start over from the new date. | Christine Jimenez |
| 2026-08-03 | Harrow &amp; Vail Fabrics | Manager | One of our biggest accounts does NOT want these. Can I turn it off just for them? | Yes, pause them: client page, Loans tab, Until someone turns them back on. | Kwame Jackson |
| 2026-08-04 | Lindqvist Wallcoverings | Front desk | Scanner beeps twice on the new labels | Told her how to re-pair it. Not reminders. | Christine Jimenez |
| 2026-08-05 | Marchetti Weaves | Front desk | Send now is gray. | One already went that morning. One per loan per day. | Christine Jimenez |
| 2026-08-06 | Harrow &amp; Vail Fabrics | Manager | Can a client have 30 days before the late one when everybody else has 3? | No, one schedule for everybody. Give that loan a later due date, or pause the client. | Kwame Jackson |
| 2026-08-07 | Lindqvist Wallcoverings | Owner | It says Bounced. What am I supposed to do? | Fix the email on the Contacts tab and save, then Send now. | Christine Jimenez |
| 2026-08-10 | Marchetti Weaves | Manager | It won't let me save my wording, says something about memo\_list | The message needs the {memo\_list} field. Insert field puts it back. | Christine Jimenez |
| 2026-08-11 | Harrow &amp; Vail Fabrics | Front desk | Client says she never got it but it says Sent | Sent means it left us. Asked her to check junk and add reminders@selvagerow.com to her contacts. | Christine Jimenez |
| 2026-08-12 | Lindqvist Wallcoverings | Front desk | Client has three loans and only got one email. Did the other two go? | Yes, it's one email with all three loans in it. Each loan shows Sent. | Christine Jimenez |
| 2026-08-13 | Marchetti Weaves | Manager | Pause ended Monday and the client still got nothing for the loan from July | Its reminder days were during the pause, those don't go later. Send now. | Christine Jimenez |
| 2026-08-14 | Harrow &amp; Vail Fabrics | Manager | can it text them | No, email only. | Kwame Jackson |
| 2026-08-17 | Lindqvist Wallcoverings | Owner | Where did Print late letters go? My bookkeeper liked those | Gone, reminders replace it. Print loan slip if someone needs paper. | Christine Jimenez |

## help-house-rules.txt

[Open the file](inputs/help-house-rules.txt) · text, 2 KB

```
MEMOBOOK HELP: HOUSE RULES
Last changed March 2026

Who reads it
  Showroom people with a client standing in front of them. They arrive from
  a ? in the app or from search, usually halfway through something. They
  rarely read a second page unless we send them there.

Pages
  - One HTML file per page. One job per page.
  - Name files in lower case with hyphens: change-due-date.html
  - Copy the head, styles, header, sidebar and footer from any current page.
  - Titles of how-to pages start with a verb. Title tag is the page title,
    then " | Memobook Help".
  - Fill in the description (155 characters at most; search shows it) and
    the keywords. Put the words clients and new hires use in keywords, even
    if we don't use them in the text.
  - After the intro, a "Who can do this" box.
  - "Related" links at the end, then the footer with the version.
  - Add new pages to the sidebar under the right chapter. Brian copies the
    new sidebar onto the rest of the site.

Writing
  - Say "you". Present tense. Short sentences.
  - Numbered steps, one action each. Say what happens when it isn't obvious.
  - Labels from the screen in bold, spelled exactly as on the screen.
    Paths like Settings > Loans. "Choose", not "click" (half of them are on
    iPads).
  - Times like 9:00 AM. Dates like Aug 12.
  - No release news, plans or inside names. The help says how it works now.

Words
  memo        not sample, swatch or cutting
  loan        one check-out, however many memos
  client      not customer, account or designer
  contact     the person at the client
  late        not overdue
  showroom    not store or shop
  Front desk, Manager, Owner   the three kinds of login

Pictures
  - Only where they save words. PNG, in an img folder, 1600 pixels wide at
    most, cropped to the part you're talking about.
  - Demo showroom only. Never a real client.
  - Alt text on every one. Steps must work without the picture.

Links from the app (help-map.csv)
  - Every ? in the app has a help_id. The map says which page and anchor it
    opens. The app reads this file, so keep the columns as they are.
  - A ? has to land on the part that answers it, not just the right page.
  - Anchors are the id on the h2. Never rename one that is live in the map.
    Leave the anchor blank to open the top of the page.
  - status: new = in the app, no page yet
            live = working
            retired = the ? is gone from the app; clear page and anchor,
                      keep the row
```

## help-map.csv

[Open the file](inputs/help-map.csv) · CSV table, 2 KB

| help\_id | screen | where | page | anchor | status | since |
|---|---|---|---|---|---|---|
| GEN-01 | Home | Page heading | get-started.html |   | live | 3.0 |
| CAT-01 | Catalog | Page heading | catalog.html |   | live | 3.0 |
| CAT-02 | Catalog &gt; Add memo | Memo number | catalog.html | memo-numbers | live | 3.0 |
| CAT-03 | Catalog &gt; Add memo | Barcode | catalog.html | barcodes | live | 4.1 |
| LOAN-01 | Loans &gt; Check out | Page heading | check-out-memos.html |   | live | 3.0 |
| LOAN-02 | Loans &gt; Check out | Loan period | check-out-memos.html | loan-period | live | 3.2 |
| LOAN-03 | Loan page | Change due date | change-due-date.html |   | live | 3.0 |
| LOAN-04 | Loan page &gt; Return memos | Page heading | return-memos.html |   | live | 3.0 |
| LOAN-05 | Loan page &gt; Return memos | Kept | return-memos.html | kept-memos | live | 3.6 |
| LOAN-06 | Loan page | Reminders card |   |   | new | 5.2 |
| LATE-01 | Loans &gt; Late | Late heading | late-memos.html | see-late | live | 3.0 |
| LATE-02 | Loans &gt; Late &gt; Print late letters | Dialog heading | late-memos.html | print-letters | live | 3.4 |
| LATE-03 | Loans &gt; Late &gt; Export list | Dialog heading | late-memos.html | export-list | live | 4.0 |
| CLI-01 | Client page &gt; Details | Main email | clients.html | main-email | live | 3.0 |
| CLI-02 | Client page &gt; Contacts | Contacts heading | clients.html | contacts | live | 3.0 |
| CLI-03 | Client page &gt; Loans | Return reminders card |   |   | new | 5.2 |
| REP-01 | Reports | Page heading | reports.html |   | live | 3.0 |
| SET-01 | Settings &gt; Showroom | Hours | settings.html | showroom-hours | live | 3.2 |
| SET-02 | Settings &gt; People | Page heading | settings.html | logins | live | 3.0 |
| SET-03 | Settings &gt; Loans &gt; Loan periods | Page heading | settings.html | loan-periods | live | 3.2 |
| SET-04 | Settings &gt; Documents &gt; Loan slip | Page heading | loan-slip.html | slip-wording | live | 3.4 |
| SET-05 | Settings &gt; Documents &gt; Late letter | Page heading | late-memos.html | letter-wording | live | 3.4 |
| SET-06 | Settings &gt; Labels | Page heading | settings.html | labels | live | 4.1 |
| SET-07 | Settings &gt; Loans &gt; Return reminders | Page heading |   |   | new | 5.2 |
| SET-08 | Settings &gt; Loans &gt; Return reminders | Schedule card |   |   | new | 5.2 |
| SET-09 | Settings &gt; Loans &gt; Return reminders | Email wording card |   |   | new | 5.2 |

## late-memos.html

[Open the file](inputs/late-memos.html) · web page, 5 KB

```
Follow up on late memos | Memobook Help 

  Memobook Help  

    Get started 

    Catalog 

    Loans 
     
        Check out memos 

        Return memos 

        Change a due date 

        Follow up on late memos 

        Print a loan slip 

    Clients and contacts 

    Reports 

    Settings 

 Follow up on late memos

 A loan is late the day after its due date if any memo on it is still out. Memobook lists every late loan in one place, so you can print letters to the clients or export the list and make calls.

  Who can do this:  Everyone can see and export the list and print letters. Managers and Owners can change the letter wording.

 See which memos are late

   Go to  Loans  and choose the  Late  tab.

   To see the memos on a loan, choose its loan number.

 The loans that are the most days late are at the top. A loan leaves the list when every memo on it is marked Returned or Kept, or when you  change its due date  to a later day.

 Print late letters

   On the  Late  tab, choose  Print late letters .

   Check the box next to each client you want a letter for.

   Choose  Print .

 Memobook makes one letter for each client, listing all of that client’s late memos. Letters print on plain paper and fit a No. 10 window envelope.

  Note:  Memobook doesn’t keep a record of letters you print. If you need one, add a line on the client’s  Notes  tab.

 Change the letter wording

   Go to  Settings > Documents > Late letter .

   Edit the text.

   Choose  Save changes .

 Export the late list

   On the  Late  tab, choose  Export list .

   In the box that opens, choose  Download .

   Open the CSV file in Excel or Google Sheets.

 The file has one row for each loan, with the client, contact, phone number, memos out, due date and days late.

 Related

    Return memos 

    Change a due date 

    Print a loan slip 

 Updated for Memobook 4.8. Still stuck? Email  help@selvagerow.com .
```

## return-reminders-notes.docx

[Open the file](inputs/return-reminders-notes.docx) · Word document, 142 KB

Dennis Nguyen, updated August 18, 2026. Matches the 5.2 release candidate. Ships Tuesday, August 25.

#### What it is

Memobook emails the client when memos are coming due and again when they’re late. Up to three emails per loan: Before due, Late, Final. It replaces printing late letters. It’s off for every showroom until someone turns it on.

#### What goes away in 5.2

- Print late letters button on Loans \> Late. Gone, along with its dialog.

- Settings \> Documents \> Late letter (the letter wording). Gone. Old wording isn’t carried over into the emails. Loan slip stays in Documents.

- If a client really needs paper, Print loan slip on the loan page shows the memos and the due date.

#### Who can do what

|                                                      | **Front desk** | **Manager** | **Owner** |
|------------------------------------------------------|----------------|-------------|-----------|
| See a loan’s reminders and their status              | Yes            | Yes         | Yes       |
| Send now                                             | Yes            | Yes         | Yes       |
| Skip reminders for one loan                          | Yes            | Yes         | Yes       |
| Pause reminders for a client                         | No             | Yes         | Yes       |
| Turn reminders on or off, change schedule or wording | No             | Yes         | Yes       |

Front desk logins don’t have a Settings menu. On the client page they see the pause card but it’s grayed out, with “Ask a Manager or Owner to pause reminders.”

#### Turning it on

Settings \> Loans \> Return reminders. Flip “Send return reminders automatically”, then Save changes. You get a box: “Turn on return reminders? 37 open loans will be scheduled.” (whatever their number is) with Cancel and Turn on.

Turning it off: same switch, Save changes. Nothing more goes out by itself. History stays on the loans and Send now still works.

#### Schedule

| **Setting**                            | **Default**                          | **Allowed**                                           |
|----------------------------------------|--------------------------------------|-------------------------------------------------------|
| Before due                             | On, 2 days before the due date       | 1 to 7                                                |
| Late                                   | On, 3 days after the due date        | 1 to 14                                               |
| Final                                  | On, 10 days after the due date       | 2 to 30, and more than Late                           |
| Send time                              | 9:00 AM                              | On the hour, 7:00 AM to 5:00 PM, showroom’s time zone |
| Reply-to address                       | Main email from Settings \> Showroom | Any one address                                       |
| Only send on days the showroom is open | On                                   | On or off                                             |

- Each of the three has its own switch.

- Days are calendar days.

- Everything goes out once a day, at the send time.

- A schedule change applies to all open loans, for whatever hasn’t been sent yet. Nothing already sent goes again.

#### Which day it actually goes

The rule that explains most of it: if a reminder’s day and time have already passed, it is never sent. No catching up. So:

- First time you turn it on, loans that are already late don’t all get emailed. A loan 5 days late still gets Final on day 10. A loan 20 days late gets nothing unless you use Send now.

- Same when a client’s pause ends, when you stop skipping a loan, and when a loan is so short that the Before due day is already behind it.

With “Only send on days the showroom is open” checked, we use the open days and holiday closings in Settings \> Showroom \> Hours. If the day lands on a closed day:

- Before due moves earlier, to the last open day before it.

- Late and Final move later, to the next open day.

- If Late and Final end up on the same day, only Final goes. Late shows as Skipped.

Loan 4817 in the screenshot: due Wed Aug 12, default schedule, showroom open Monday to Friday. Before due was Mon Aug 10. Late would be Sat Aug 15, so it went Mon Aug 17. Final would be Sat Aug 22, so it’s set for Mon Aug 24.

Changing the due date on a loan starts over. All three get scheduled from the new date, even if some went out for the old one. The old ones stay in the list.

#### Who gets it and what’s in it

- Goes to the loan’s contact. No email on the contact: goes to the client’s main email. Neither one: not sent, status is No address.

- Only memos still out are listed. Once every memo on the loan is marked Returned or Kept, reminders stop.

- One contact with several loans due for a reminder the same day gets one email that lists them all. If the loans are at different stages it uses the wording of the furthest along (Final over Late over Before due).

- Comes from the showroom’s name at reminders@selvagerow.com. Replies go to the Reply-to address. Replies don’t show up in Memobook.

#### Email wording

Same settings page, lower card. One tab per reminder, each with a Subject and a Message. Plain text, no logos or attachments. Insert field drops one of these in where the cursor is:

| **Field**            | **What prints**                                                                                    |
|----------------------|----------------------------------------------------------------------------------------------------|
| {contact_first_name} | Contact’s first name. Prints “there” if the email goes to the client’s main address (“Hi there,”). |
| {client_name}        | The client                                                                                         |
| {memo_list}          | Each loan number with its due date, then the memos still out: number, pattern, color               |
| {showroom_name}      | Your showroom                                                                                      |
| {return_address}     | The address in Settings \> Showroom                                                                |

- {memo_list} has to be in the Message of every tab or it won’t save.

- Preview shows it with a made-up loan. Send test to me sends that to the email you log in with. Both use what’s on the screen, saved or not.

- Restore default puts back our wording for the tab you’re on. It isn’t final until you Save changes.

Default wording, Before due. Subject: “Memos due back soon: {showroom_name}”. Message opens “A quick note that these memos are due back soon:”. Late is in the screenshot. Final: Subject “Please return these memos: {showroom_name}”, opens “We still need these memos back. Other clients are waiting for some of them:”. The rest is the same in all three.

#### On the loan: the Reminders card

Newest at the top. Each row has the reminder, when, who to, and a status:

| **Status** | **Means**                                                                 |
|------------|---------------------------------------------------------------------------|
| Scheduled  | Will go at that day and time                                              |
| Sent       | Left Memobook. Doesn’t mean opened.                                       |
| Bounced    | Their mail server sent it back. Can take up to an hour to flip from Sent. |
| Skipped    | Someone skipped this loan, or another reminder took its place that day    |
| Paused     | Client is paused                                                          |
| No address | No usable email on the contact or the client                              |

- Skip reminders for this loan: stops all the automatic ones for this loan. Saves as soon as you flip it. Flip it back and whatever is still ahead gets scheduled.

- Send now: opens a box with To, Wording and Preview, then Send. Wording is preset to Before due up to and including the due date and Late after that, but you can pick any of the three. The row shows “by” and the person’s name.

- Send now works when the loan is skipped, the client is paused, or reminders are off altogether.

- One reminder per loan per day. If one has gone today, Send now is grayed out until tomorrow. If you Send now in the morning before the send time, that day’s automatic one for the loan is Skipped.

- Bounced: we treat that address as missing from then on. The next one goes to the client’s main email if there is one, otherwise it’s No address. To clear it, go to the client’s Contacts tab, correct the email and save. A bounce doesn’t count as today’s reminder, so you can Send now right after.

#### On the client: the pause card

Clients \> the client \> Loans tab. Pause reminders for this client, then pick Until and a date, or Until someone turns them back on. Reason is optional. Save. Covers all their loans, including new ones. The date is the first day reminders can go again. To end it early, flip the switch off and Save.

#### Loans \> Late

Same list as before, plus a Reminder column and a Needs attention checkbox. The column shows the last reminder and its date (or Bounced and the date), or Paused, Skipped or No address. Needs attention cuts the list down to Bounced and No address. Export list now includes the Reminder column.

(picture)

Late tab, August 18. Sorted most days late first, as always.

#### Messages people will see

| **Message**                                                           | **When**                            |
|-----------------------------------------------------------------------|-------------------------------------|
| “Final has to be more days after the due date than Late.”             | Saving the schedule                 |
| “Add {memo_list} to the message. Clients need to see what to return.” | Saving the wording                  |
| “A reminder already went out for this loan today.”                    | Pointing at the grayed-out Send now |
| “There’s no email address for this contact or client.”                | Clicking Send now                   |

#### Not in 5.2

Text messages. A different schedule for one client. Copying a second person. Nobody has promised these, so please don’t say “coming soon”.

#### Under the hood (not for the help)

Job is reminder_dispatch, runs on the hour, flag rmd_v1. Bounces come in on the mail webhook. If a showroom says nothing went out at all, Christine should ping me.

## screen-client-pause.png

[Open the file](inputs/screen-client-pause.png) · picture, 127 KB

Picture, 1770 x 1185 pixels (127 KB).

## screen-loan-4817.png

[Open the file](inputs/screen-loan-4817.png) · picture, 163 KB

Picture, 1770 x 1290 pixels (163 KB).

## screen-settings-reminders.png

[Open the file](inputs/screen-settings-reminders.png) · picture, 181 KB

Picture, 1770 x 1830 pixels (181 KB).
