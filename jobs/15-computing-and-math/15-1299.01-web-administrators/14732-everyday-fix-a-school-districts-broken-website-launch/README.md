# Fix a school district's broken website launch

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14732

> **O\*NET task:** Determine sources of Web page or server problems, and take action to correct such problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find the causes of seven problems on a school district's newly launched website, correct the four server files, and explain the fixes in plain language. |
|:---|:---|
| Employer (invented) | Southwest Hills Educational Service Center, Cincinnati, OH |
| To hand over | Zip of four corrected server and plugin files, plus a one-page Word letter |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **7 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 7 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Malia Mendez, Harrow Creek Local Schools  
> **To:** Carl Stewart, Web Services, Southwest Hills Educational Service Center  
> **Cc:** Gary Chavez  
> **Date:** Wed, Nov 18, 2026, 4:12 PM  
> **Subject:** new website, my running list (sorry!!)
>
> Hi Carl!
>
> First, everybody loves the new site. Second, here's what's gone wrong since we went live Saturday:
>
> - Old links are dead. Google results, the handbook, the delay magnet on every fridge in the district. Gary put some redirects in but most don't seem to do anything? My move tracker says where everything went.
> - Athletics won't open for anyone, "redirected you too many times." Bradley is being very patient.
> - Russell says his Business Office link goes to the bus page. ???
> - Parents can't send residency papers. The form says two files, up to 10 MB each, and it just errors. (Same when I tried to add the winter newsletter, about 6 MB.)
> - The calendar and all three school pages take forever, and then the calendar part is blank.
> - Tuesday's fog delay! The site was crawling before 6 and then nothing but gateway errors until after 7. This is the one Denise keeps asking about. Snow is coming and it can't happen again.
> - Oh, and lunch menus. Floyd put up the corrected November ones Monday at noon and some parents still get the old ones. December goes up on the 30th, same way.
>
> Gary put his files, the logs and a note in the folder with my tracker. He can load your fixes Friday at 5:30 am. Could you send back corrected versions of his four files (the three .conf files and hc-calendar.php), same names, in one zip?
>
> And could I get a Word doc, a page or so, in normal-person language: what was wrong, what you fixed, and anything we have to do on our end? It's going to Denise Fuller, our superintendent, and the building secretaries, so please no server-speak.
>
> Thank you thank you. If the athletics page works by Friday night's game I will bring donuts.
>
> Malia
>
> Malia Mendez  
> Communications Coordinator, Harrow Creek Local Schools  
> Cincinnati, OH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [gary-notes.txt](inputs/gary-notes.txt) · text, 8 KB
- [harrowcreek-access.log](inputs/harrowcreek-access.log) · log, 2.1 MB
- [harrowcreek-error.log](inputs/harrowcreek-error.log) · log, 643 KB
- [harrowcreek-pool.conf](inputs/harrowcreek-pool.conf) · CONF file, 1 KB
- [harrowcreek-redirects.conf](inputs/harrowcreek-redirects.conf) · CONF file, 2 KB
- [harrowcreek.conf](inputs/harrowcreek.conf) · CONF file, 2 KB
- [hc-calendar.php](inputs/hc-calendar.php) · PHP file, 3 KB
- [website-move-tracker.xlsx](inputs/website-move-tracker.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [harrowcreek-fixes.zip](output/harrowcreek-fixes.zip) · ZIP archive, 7 KB
- [website-fixes-summary.docx](output/website-fixes-summary.docx) · Word document, 38 KB

website-fixes-summary.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="website-fixes-summary.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Malia (and Gary),
>
> I've fixed everything on your list. The zip has Gary's four corrected files under the same names, and the one-page Word doc is ready for Denise and the secretaries. Nothing changes on the live site until Gary loads the files Friday at 5:30 am.
>
> **For Denise, about Tuesday:** The calendar page and the three school pages were still asking the old, shut-off server for events. Each visit waited 20 seconds, and the site could only help five visitors at once, so a few families held up everyone. I fixed both problems. By my calculation from Tuesday's visits, the same crowd wouldn't have had to wait. The next delay morning will be the first real test.
>
> **Malia, after Gary loads the files:**
> - **Lunch menus:** Before November 30, add `?v=2` to the end of both menu links. Without that, some parents could see November's menus past mid-December.
> - **Gifted Services:** This page is still a draft, so its old link goes to Academics for now. Tell me when you publish it and I'll switch the link.
> - **Residency papers:** At least 23 people tried to send them and couldn't. Please have the offices ask families to try again.
> - **Business Office:** Russell may still land on the bus page, because his browser remembers the old wrong turn. Clearing its history and cache once fixes that.
> - **Athletics:** Please try it on an iPhone before the game. I could only test Chrome, where it worked.
>
> **Gary:**
> - **Before you reload:** Keep copies of the current four files. Run `php-fpm8.3 -t` as well as `nginx -t`, because a mistake in the pool file could take down all three districts.
> - **What I tested:** I ran the web server files on a test copy. Every address in the tracker and the logs went where it should. I had no PHP-FPM, WordPress or live calendar here, so please open the calendar and the three school pages right after loading.
> - **Memory:** The site now gets 25 workers. That leaves about 1.4 GB free with all three districts full.
>
> **Two things I noticed but left alone:**
> - A multi-day event, like Thanksgiving break, drops off the calendar after its first day.
> - A photo replaced under the same file name can show the old version for up to 30 days, so upload new photos under a new name.
>
> Fingers crossed for donuts.
>
> Files are in output/:
> - harrowcreek-fixes.zip
> - website-fixes-summary.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 7 minutes | 1 | 1 |
| Without it | 10 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All seven problems are properly fixed in files Gary can load, and the letter is clear and plain. The lunch menu gaps affect few parents for a few school days, and Malia's step is already listed first.
- **10 minutes** (counts). The fixes for the delay-morning crash, old links, athletics, Business Office, uploads and calendar look sound. Only the lunch menu fix falls short: the summary lets wrong menus linger, and two old links can still show them.
  - In the summary, tell Malia to change the lunch menu links this Friday, right after the fixes load, instead of any time before November 30. (4 minutes)
  - Add the "?v=2" ending to the two old lunch menu links in the forwarding file, then re-check and re-zip, so saved November menus stop appearing. (6 minutes)
- **10 minutes**. The fixes for the fog-day crash, athletics, old links, forms and calendar are sound. Only the lunch menu fix falls short: some parents would keep seeing the wrong November menu until two quick corrections are made.
  - In the summary, tell Malia to change the lunch menu links this Friday, right after the fixes load, instead of any time before November 30. (4 minutes)
  - Make the two old lunch menu links forward to the new "?v=2" menu addresses, check they work, and repack the zip. (6 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The summary gives Malia until November 30 to change the lunch menu links. Parents are seeing the wrong November menu now, and saved copies stay wrong until she does it. It should say to do this Friday, as soon as the fixes load. *(reasoning or advice)*
2. The two old lunch menu links, still used from Google and email, forward to the plain menu address without the "?v=2" ending. A parent with a saved November menu could still get it, though the summary says Malia's one-time step finishes the job. *(does not work)*

The verdict: The corrected files fix the old links, athletics loop, Business Office mix-up, uploads, calendar and fog-delay outage, and the summary is clear. The weak spot is lunch menus: the fix is scheduled too late for November, and two old links can still show outdated menus.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All four files fix the real causes, including every tracked old link, the fog-delay outage and the athletics loop, and the redirects worked when I tested them. | It fixes the real causes of the fog-delay outage and every listed fault in four files ready to load, explained in plain language on one page. | All four files correct the real causes, including the fog-delay outage, the Athletics loop, uploads and nearly every old link, and are ready to load. |
| What holds it back | The lunch menu fix is incomplete: Malia is given until the 30th for an urgent step, and old menu links can still show saved copies. | The menu fix is left until November 30, and old menu links skip the new ending, so some parents keep seeing the wrong November menu. | Lunch menu advice lets Malia wait until November 30, and old menu links still lead to the address where phones hold the outdated copy. |
| Why this grade | Nearly everything Malia listed is properly fixed and ready to load Friday, with a clear one-page letter. The lunch menu timing is a real slip, but many professionals would miss the saved-copy problem entirely. | The outage, athletics, uploads, calendar and old links are properly fixed, and the redirects I tried worked. The lunch menu advice comes too late and misses two old links, but many professionals would overlook saved copies entirely. | The files fix the outage and nearly everything on Malia's list, and old links worked when I tested them. The one-page summary is plain and useful. Only the lunch menu fix is late and slightly incomplete. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The four files fix every problem on the list and can be loaded Friday. The one-page summary is clear and tells staff what to do. The lunch-menu timing could be sharper, but the needed step is already listed first.
- **Nothing** (the middle answer). The four corrected files address every problem on the list, and the one-page letter is clear and accurate. The menu-link step is already listed first among Friday's follow-ups, so its loose deadline and the rare old-link case can stand.
- **Nothing**. All four files fix every problem on the list, and the old addresses lead to the right pages. The one-page summary is clear. Menu-link instructions already sit under "after Friday"; saying "right away" would be better but isn't essential.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Reword the menu step in the Word document and cover message: Malia changes both menu links right after Friday's 5:30 am load, because parents see the uncorrected November menu until then.
- **7 minutes** (counts). In the Word summary and the cover message, tell Malia to change both menu links right after Friday's 5:30 am load, because some parents see the uncorrected November menu until she does.
- **10 minutes**. In the Word document's step 1 and the message's lunch menu note, tell Malia to change the menu links right after Friday's 5:30 am load, because some parents still see the uncorrected November menu.

### Confirmed mistakes

Mistakes that matter:

1. Malia is told to change the menu links any time before November 30, to protect December's menus. Parents who saved the uncorrected November menu will keep seeing it until she does. She should do it right after Friday's load, and the documents should say so. *(reasoning or advice)*

Slips that would do no harm:

1. Old web links to the two lunch menus still lead to the plain menu address, not the new "?v=2" one. A parent with an outdated saved copy could still see it that way, and neither document mentions this. Very few people are likely affected. *(does not work)*

The verdict: The corrected files address every problem on the list, and the one-page explanation is clear and accurate. The main flaw is the lunch menu step: its November 30 deadline could leave some parents seeing the wrong November menu for days longer than necessary.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the true cause of every problem, including the fog-delay outage, and returns complete, carefully sized fixes ready for Gary to load. | It fixes the real cause of every problem on the list, in four ready-to-load files, and explains the fog-delay outage plainly on one page. | All four files fix the real causes, including a saved calendar copy and safely sized capacity, so the fog-delay outage should not recur. |
| What holds it back | It lets Malia wait until November 30 to change the menu links, so some parents keep seeing the wrong November menu meanwhile. | It lets Malia wait until November 30 to change the menu links, so some parents keep seeing the wrong November menu meanwhile. | It lets Malia wait until November 30 to change the menu links, so some parents keep seeing the wrong November menu meanwhile. |
| Why this grade | All seven complaints are properly fixed, every old link is mapped, and the one-page summary is plain and honest about what wasn't tested. The late menu-link deadline is a real but small flaw, easily corrected. | All seven complaints are properly fixed, including traps many would miss, and it is honest about what wasn't tested. The menu-link timing advice is too relaxed, but the step itself is given and easily done sooner. | Every complaint is traced to its cause and fixed in files ready to load. The one-page letter is plain and useful, and untested parts are admitted. Only the timing of the lunch-menu step falls short. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the two nginx files on nginx 1.24.0, changing only the ports and removing the IPv6 listeners. The syntax check passed.
- Ran 320 old-address requests from the tracker: all PageIDs in 4 forms, all documents in 2 letter cases, and all 8 short links. Every one reached the right page in a single hop. Gifted Services goes to Academics, as disclosed, and the 7 dropped items reach WordPress with no redirect.
- Athletics, its schedules page and Business Office open with no loop and no bus redirect. /departments/athletics/ makes one hop to Athletics.
- Sent two 10 MB files together through nginx and PHP-FPM 8.3 with the submitted pool file: accepted. One 12 MB file was accepted. A request over 25 MB got a 413 error.
- The pool file passes php-fpm8.3 -t. The memory sums check out: 25 workers at 74 MB leave about 1.4 GB free with all three pools full.
- Ran the calendar plugin with stand-in WordPress functions. All four feeds map correctly, the saved copy is reused, a failed download falls back to the last good copy, and a bad date skips only that event.
- Replayed Tuesday's PHP requests against 25 workers at 0.5 to 4 seconds each. Nobody had to wait, so that claim holds.
- Checked the figures against the logs: 23 people were blocked on the residency form, and almost nothing got through from 6:30 to 7:00 Tuesday. Both are right.
- Menu PDFs now send Cache-Control: no-cache. The old menu download links redirect to the plain PDF address with no ?v=2.
- The Word doc page image is readable, fits one page, and covers every item on Malia's list.

Inspector 2:

- Loaded the corrected web server and PHP pool files on nginx 1.24 and PHP 8.3 (IPv6 listen lines removed for the sandbox). Both config checks passed.
- Requested every tracker page as /site/Default.aspx?PageID=N and /Page/N, in mixed and lower case, plus all 26 documents and 8 short links. All went to the right new address in one hop. The seven dropped items fell through to WordPress, and Gifted went to Academics as disclosed.
- Replayed every address in the access log. No loops, and every redirect target exists in the new-site export.
- Opened Athletics, Schedules and Business Office in headless Chrome. The old rules looped or went to the bus page. The new rules opened all three correctly.
- Posted two 10 MB files together (20,971,876 bytes) and one 12.5 MB file. Both reached PHP with no errors.
- Ran hc-calendar.php with WordPress stubs. The feed name, saved copy, fallback after a failed download, timezone handling and no-calendar message all worked.
- Recalculated memory: 7941 - 1645 - 2980 - 1850 = 1466 MB free, so the 1.4 GB claim is right.
- Counted residency failures in the log: 23 separate visitors got the 'too large' error, as stated. Gateway errors ran mainly from 6:30 to just after 7:00, as stated.
- Checked the PDF headers: now 'no-cache', so new downloads are rechecked every time.
- Checked the zip (four files, same names) and the Word page image (one page, readable, no overlaps).

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Old links: the rewrite lines for /site/Default.aspx?PageID=N can never match, because nginx rewrite tests only the path and not the query string; \$arg\_PageID or a map is needed. Joining the tracker to the site export gives 61 old pages (57 redirect, 4 dropped: PageID 15, 46, 62, 102), 26 old documents (23 redirect, 3 dropped) and 8 printed short links, of which /delays, /forms, /sports, /levy and /records have no rule today. Rules must also cover /Page/N, any letter case, spaces in file names, and bare /site/Default.aspx to home. Examples: PageID=33 and /delays to /transportation/delays-closings/; /Downloads/ParentHandbook2627.pdf to /wp-content/uploads/2026/11/student-parent-handbook-2026-27.pdf. Dropped items return 410/404 or go to a sensible section page. If a map is used, map\_hash\_bucket\_size must be raised above 64 or nginx -t fails, and the map must sit outside the server block (harrowcreek.conf, not the redirects include).
   - The work **agrees**
2. PageID=51 goes to Gifted Services (/academics/gifted/), which is still a draft in the export, so Malia must publish it or that link lands on a not-found page.
   - The work **agrees**
3. Athletics loop: 'rewrite ^/athletics' sends everything under /athletics to /departments/athletics/, and a later rule sends that back to /athletics/. Remove the first rule and keep the second; the export shows /athletics/ is the real address. All five athletics pages then open.
   - The work **agrees**
4. Business Office: 'rewrite ^/bus' has no end anchor, so it also catches /business-office/ and its three subpages. Anchor it, e.g. ^/bus/?\$. Both this and the athletics redirect were 301s that browsers remember, so people who hit them may need to clear their cache or use a private window.
   - The work **agrees**
5. Uploads: no client\_max\_body\_size, so nginx uses its 1 MB default; error log shows 'too large body' refusals from 1.4 MB to 17.5 MB (57 refused posts, 55 from the residency form). The PHP pool is also too small (upload\_max\_filesize 2M, post\_max\_size 8M). Two 10 MB files in one post need upload\_max\_filesize at least 10M, and post\_max\_size and client\_max\_body\_size above 20M (about 24-25M).
   - The work **agrees**
6. Calendar and Tuesday outage have one root cause: hc-calendar.php still downloads from 10.40.8.21, shut off Sunday 11/15, and waits 20 seconds on every view of /calendar/, /elementary/, /middle/ and /high-school/ (median about 20.3 s against 0.3 s for other pages). With pm.max\_children = 5, five such views stop the whole site: PHP log hits the limit 47 times from 5:46 to 7:01 and there are 645 gateway (504) errors from 6:31 to 7:03 Tuesday.
   - The work **agrees**
7. Calendar fix: map 12/14/15/16 to all.ics, hces.ics, hcms.ics and hchs.ics on cal.swhesc.org, cut the timeout to a few seconds, and cache the result (transient, minutes not days), including a short cache of failures or a last-good copy so a dead feed cannot tie up workers again. Also raise pm.max\_children to about 20; with the other two pools full at 20 and 1 GB kept free, memory allows roughly 30. Raising workers alone does not fix the cause.
   - The work **agrees**
8. Lunch menus: PDFs are sent with expires 30d and 'public, immutable' while Floyd replaces the file under the same name. PDFs (at least uploads/menus) should be no-cache or very short with revalidation. The change cannot reach copies already saved in browsers (up to 30 days), so the November menus should be posted under a new file name, or the link given a new ?v=, and Malia or Floyd must do that.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
