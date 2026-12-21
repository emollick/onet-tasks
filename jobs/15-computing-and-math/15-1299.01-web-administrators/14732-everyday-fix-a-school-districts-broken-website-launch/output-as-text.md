# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## harrowcreek-fixes.zip

[Open the file](output/harrowcreek-fixes.zip) · ZIP archive, 7 KB

```
harrowcreek.conf  (2,451 bytes)
harrowcreek-redirects.conf  (9,748 bytes)
harrowcreek-pool.conf  (1,338 bytes)
hc-calendar.php  (5,834 bytes)
```

## website-fixes-summary.docx

[Open the file](output/website-fixes-summary.docx) · Word document, 38 KB

For Denise Fuller and the building secretaries. **The fixes go live Friday, November 20, at 5:30 am.** Until then you will still see the problems below.

#### Tuesday’s fog delay

**What happened.** The calendar page and the three school pages were still asking our old web server for their events, and that server was shut off for good on Sunday. Each visit to one of those pages waited 20 seconds for an answer that never came. The site could only help five visitors at once, so a few families on those pages held up everyone else, including people just checking for the delay. From about 6:30 to 7:00 almost nobody got through.

**What’s fixed.** Those pages now use the new calendar and keep their own saved copy, so visitors won’t get stuck waiting even if the calendar has a problem. The site can also help 25 visitors at once instead of five. We ran the numbers on Tuesday’s actual visits: with these changes, the same crowd would not have had to wait. The next delay morning will be the first real-life test.

#### Everything else on the list

| **What you saw**                                      | **What was wrong**                                                                                                     | **What’s fixed**                                                                                                                                                                                                |
|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Old links didn’t work**                             | Most old addresses hadn’t been pointed at their new pages yet, and most of those set up before launch weren’t working. | Everything on Malia’s list now goes to its new page, except Gifted Services (number 3 below). **The fridge magnet works as printed.** Seven retired items, such as last year’s handbook, show “page not found.” |
| **Athletics wouldn’t open**                           | Two instructions sent visitors back and forth in a circle.                                                             | Athletics opens normally, and so do schedules, tickets and forms.                                                                                                                                               |
| **Business Office went to the bus page**              | The shortcut for “bus” also grabbed every address starting with “bus,” including “business.”                           | Business Office and all its pages open correctly.                                                                                                                                                               |
| **Residency papers and the newsletter wouldn’t send** | The site turned away anything over about 1 MB.                                                                         | The form takes two files of up to 10 MB each. Staff can add files up to 12 MB.                                                                                                                                  |
| **Calendar and school pages slow or blank**           | Same cause as the fog delay.                                                                                           | They open quickly and show events. Calendar changes appear within about 15 minutes.                                                                                                                             |
| **Old lunch menus kept showing**                      | Phones and computers were told to keep a menu for 30 days without checking for a newer one.                            | They now check every time. One small step is needed first (number 1 below).                                                                                                                                     |

#### What we need from you, after 5:30 am Friday

1.  **Malia, before December menus go up on the 30th:** edit the Lunch Menus page and add **?v=2** to the end of both menu links, so they end in **.pdf?v=2**. Do the same anywhere else the menus are linked. This is a one-time step. Without it, anyone who already opened a November menu could keep seeing it past mid-December. After that, Floyd can swap the files the way he always has.

2.  **Secretaries and enrollment:** ask families who couldn’t send residency papers to try again. At least 23 people tried and failed between Monday and Wednesday noon. The site didn’t keep their names or files.

3.  **Malia:** publish the Gifted Services page, which is still a draft. Until then, the old gifted link goes to the main Academics page. Let Web Services know when it’s up so the link can be changed. The winter newsletter can be added now too.

4.  **Anyone who still lands on the bus page** when they click Business Office: that computer or phone has remembered the wrong turn. Clear the browser’s history and saved files (“cache”) once, or use a private window. The same goes if Athletics still won’t open.
