# Build the IT 1120 online course website

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 21109

> **O\*NET task:** Develop and maintain Web sites for online courses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a complete static website for a new six-week online SQL course from the approved outline, lesson notes, labs, schedule, video list and publishing guide. |
|:---|:---|
| Employer (invented) | Red Fork Technology Center, Tulsa, OK |
| To hand over | Zipped static website (HTML, CSS and JavaScript) |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 19) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **IT Programs chat: IT 1120 online**  
> Monday, January 12, 2026
>
> **Tiffany Stephens** 8:41 AM  
> Good morning Samir, and happy new year! IT 1120 is officially a go as our first fully online section, and 22 people have signed up already 🎉 Could you build the course website this week? Kai publishes it Tuesday the 20th and class opens Monday the 26th.
>
> **Tiffany Stephens** 8:44 AM  
> What I'm picturing is a home page, the syllabus, the schedule, a page for each of the six weeks and a page for the final project. The week pages are where people will live, so each one needs the videos, notes, practice questions, lab and what's due when. Lots of these folks work shifts and will be looking on a phone at break, so please make it easy to see what to do this week. And a short hello from you on the home page! Your bio in the outline is plenty to work from.
>
> **Lucas Reid** 8:52 AM  
> Everything I have is in the folder, Samir, and it's all yours now. My notes come from the fall classroom section, so you'll see a few whiteboard and Room 214 bits. Reword or cut those for people at home. I'd love it if the practice answers stayed hidden until someone opens them. hangar.sql should be a download. The labs are approved, so keep that wording as it is.
>
> **Kai Lewis** 9:03 AM  
> Hi Samir! The publishing guide and logo are in there too. Quizzes, uploads and grades stay in Canvas, and the links in the schedule file are the right ones. Please send me one zip, `it1120-sp26.zip`, with the whole site in it. It should open from index.html on my laptop, so I can look it over first.
>
> **Tiffany Stephens** 9:06 AM  
> End of day Friday would be perfect. Then I can click through it over the weekend. Thank you both!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [course-website-guide.pdf](inputs/course-website-guide.pdf) · PDF, 100 KB
- [hangar.sql](inputs/hangar.sql) · SQL code, 7 KB
- [it1120-course-outline.docx](inputs/it1120-course-outline.docx) · Word document, 81 KB
- [it1120-labs-and-project.docx](inputs/it1120-labs-and-project.docx) · Word document, 40 KB
- [it1120-lesson-notes.docx](inputs/it1120-lesson-notes.docx) · Word document, 49 KB
- [it1120-schedule-sp26.xlsx](inputs/it1120-schedule-sp26.xlsx) · Excel workbook, 8 KB
- [it1120-videos.csv](inputs/it1120-videos.csv) · CSV table, 2 KB
- [rftc-logo.png](inputs/rftc-logo.png) · picture, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [it1120-sp26.zip](output/it1120-sp26.zip) · ZIP archive, 91 KB

Covering note. The graders had it too.

> Tiffany, Kai, Lucas: the IT 1120 site is ready in `it1120-sp26.zip`. Unzip it first, then open `index.html` in the `it1120-sp26` folder.
>
> **Tiffany**
> - **Pages:** there are ten: home with my hello, syllabus, schedule, weeks 1 to 6, and the final project. Each week page starts with what's due and the steps in order, then videos, notes, practice questions and the lab. Week 6 has no lab and points to the project.
> - **Current week:** from January 26, the home page shows the current week at the top, based on the date. Until then it says "Start here: week 1." To preview a later day, add a date to the end of the address, such as `index.html?date=2026-02-18`.
> - **Introductions:** the schedule file has one due date, Thursday, January 29. The approved lab document also lets replies count through Sunday, February 1. The site shows both: the post for 3 points and the replies for 2.
>
> **Lucas**
> - **Labs and project:** your wording is unchanged.
> - **Notes:** I reworded the six classroom asides or replaced them with directions for people at home. Your whiteboard circles are now two small diagrams in week 4.
> - **Practice answers:** they stay hidden until opened, including the ones that are queries.
> - **Results:** I ran the queries in your notes against `hangar.sql`, and every result matches.
> - **One addition:** week 6 now tells students to use a clean copy of the database, because the week 5 changes can alter their results.
>
> **Kai**
> - **Your guide:** I built the site to it and checked every page in Chrome at phone and desktop widths, down to 320 pixels. Nothing loads from outside the folder, and the unzipped site is about 0.2 MB.
> - **Please check:** I had no internet access, so I couldn't open the Canvas, video, transcript, office hour or other outside links. They match the files you sent, but please click a few before Tuesday.
> - **Page date:** the footers say "Page updated January 16, 2026," which is this Friday.
>
> Samir

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All requested pages are there, with correct dates, links, points and lab wording, and they read well on a phone. The loose sentence about keys came from the supplied notes, and the after-course home page harms nobody.
- **Nothing** (the middle answer). All requested pages are there, with correct dates, links and lab wording, and they work on a phone. The loose sentence about keys comes from the supplied class notes, and the out-of-date home page appears only after the course ends.
- **Nothing**. All ten pages are there and work on phone and laptop, with dates, links and lab wording matching the source files. The loose sentence about keys comes from the supplied notes, and the post-course home page harms nobody.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the key paragraph in the week 1 notes to say a key can be two columns together, using wo\_parts (work order plus part number) as the example.
- **10 minutes** (counts). Reword the key explanation in the week 1 notes to say a key can be two columns whose combination never repeats, add a short example, and re-zip the site.
- **10 minutes**. Reword the week 1 notes to say a primary key can be two columns together, using wo\_parts (work order number plus part number) as the example, then rebuild the zip.

**Confirmed mistakes**

Mistakes that matter:

1. The week 1 notes say every table's primary key is one column that never repeats. The wo\_parts table's key is two columns together, which the site never explains, so beginners could get a 3-point question in Lab 1 wrong. *(fact or figure)*

Slips that would do no harm:

1. After the course ends on March 8, the top of the home page goes back to "Start here: week 1" with January due dates. It should say the course has finished; nothing is due by then, so little harm follows. *(does not work)*

The verdict: A complete, easy-to-use course website: dates, points, links and sample query results all match the source files, and it reads well on a phone. Its one significant flaw is a week 1 definition of a primary key that misleads students on a Lab 1 question.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every week page opens with a phone-friendly panel showing what is due, when, and in what order to do it. | Every week page opens with what is due, when, and a step-by-step list with Canvas links, and it reads well on a phone. | Each week page opens with a clear panel of what is due, steps in order and direct Canvas links, and it reads well on a phone. |
| What holds it back | Week 1 notes repeat the source's claim that a primary key is one column, which misleads beginners on a 3-point Lab 1 task. | Week 1 notes say a primary key is always one column, which misleads beginners on a 3-point Lab 1 question. | Week 1 notes describe a primary key as one column, carried over from the source, so beginners may miss the two-column key asked about in Lab 1. |
| Why this grade | The site is complete, follows the college's publishing rules, adapts classroom notes for home learners and works well on phones. The one real error came from the supplied notes, and most teachers would have copied it too. | The whole site is there, dates and links match the files, and classroom-only bits are reworked for home. One misleading definition, carried over from the supplied notes, needs a sentence added. Most instructors would deliver something plainer with more slips. | Every requested page is there, dates and links match the files, classroom-only bits are reworded for home, and the college's publishing rules are followed. The one teaching gap was inherited and takes a sentence to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All ten pages are complete, match the supplied dates, links and lab wording, and work on phones. The home page slips back to week 1 only after the course ends, when no work is open.
- **Nothing** (counts). All ten pages are complete, match the approved dates and wording, and work on phones. The only confirmed fault appears after the course ends, when all work is closed, so it misleads nobody who still has something due.
- **Nothing**. All ten pages are there, with dates, points, links and lab wording matching the files supplied. The one fault appears only after the course ends, when no work is open, so it misleads nobody during the class.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. From March 9, the day after the course ends, the home page goes back to "Start here: week 1" and lists January work as due. It should say the course has ended or stay on the final week. All graded work is closed by then. *(does not work)*

The verdict: A complete, accurate course site that works well on a phone, with the right dates, points, links and query results, and it follows the publishing guide. Its one slip is that the home page points back to week 1 once the course is over.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every week page opens with what is due, direct Canvas links and ordered steps, so a student on a phone knows at once what to do. | Every week page opens with what is due, direct Canvas links and numbered steps, and it reads cleanly on a phone. | Every week page opens with what is due, when, and steps in order, easy to follow on a phone. |
| What holds it back | Once the course ends, the home page goes back to "Start here: week 1" and lists January work as due. | After the course ends on March 8, the home page goes back to showing week 1 work as due. | After the course ends on March 8, the home page slips back to week 1 and shows January work as due. |
| Why this grade | All ten pages are complete, match the source files and follow the college's publishing rules. They work well on a phone, and classroom-only notes were adapted sensibly. The only confirmed slip appears after the course is over. | The site is complete, matches the source files and follows the publishing guide. It makes each week's work obvious on a phone and adapts classroom notes sensibly. The only confirmed slip appears after the course is over. | All ten pages are complete, match the source files and follow the publishing guide. Classroom asides are sensibly reworked, practice answers stay hidden, and the conflicting introduction deadline is explained. The only slip appears after the course ends. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran every query on the six week pages against the supplied hangar.sql: all printed result tables and all stated row counts and values match (12,119.45 shelf value, 8 reorder rows, about \$630 average, Walt 164.5 and 56.5).
- Word-by-word comparison of the lesson notes, labs and project text with the site: lab and project wording unchanged, and only the six classroom asides in the notes were reworded or replaced.
- Checked dates, times, points, office hours (including the week 4 move to Tuesday), refund dates, phone numbers and emails against the outline and schedule workbook: all match, total 100 points.
- Compared every Canvas, watch and transcript link with the schedule workbook and videos CSV: none missing, none wrong. All internal links and anchors resolve.
- Rendered all ten pages in Chrome at 320, 390, 700, 900 and 1280 px: no sideways page scroll, one h1 per page, heading order correct, no console errors.
- Tested the phone menu, the skip link as first Tab stop, and keyboard opening of practice answers: all work, and answers start hidden.
- Checked the publishing guide: folder and zip name, page titles, footer text, no inline styles or scripts, no outside assets, main text and link colour contrast 5.17:1 or better. hangar.sql and the logo are byte-identical to the originals.
- Previewed the home page with ?date= for days before, during and after the term: correct from January 26 to March 8, but falls back to week 1 from March 9.

Inspector 2:

- Ran every SELECT in the week 1 to 4 and 6 notes and practice answers against the shipped hangar.sql: all printed result tables, row counts and quoted totals match (including \$12,119.45, the average of about \$630, and Walt's 164.5 vs 56.5 hours).
- Compared the labs, project, outline and lesson notes with the site text: lab and project wording is unchanged, and only the six classroom asides and bare web addresses were reworded.
- Checked due dates, points, office hours and the Canvas links against the schedule workbook: all match, and the points total 100.
- Checked the 13 videos: titles, lengths, watch links and transcript links all match the CSV.
- Checked internal links, anchors and duplicate ids: none broken. No inline styles or scripts and no outside resources.
- Confirmed that hangar.sql and the logo are byte-identical to the originals, and that the zip and folder names follow the guide.
- Rendered all ten pages in Chrome at 320, 375 and 1280 px with answers open: no sideways page scroll and no script errors. Wide code scrolls inside its own box.
- Checked the menu, skip link, page titles, footer, heading order and colour contrast (lowest measured 5.17 to 1): they meet the publishing guide.
- Tested the home page date preview for Jan 25, Jan 26, Feb 1, Feb 18, Mar 8 and Mar 9: correct through Mar 8, then it falls back to week 1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. One zip, it1120-sp26.zip, holds a folder it1120-sp26 with index.html at its top and at least 10 pages: home, syllabus, schedule, weeks 1 to 6 and final project. This follows from the brief and the publishing guide.
   - The work **agrees**
2. Weeks open on Mondays Jan 26, Feb 2, Feb 9, Feb 16, Feb 23 and Mar 2, 2026, and end on the following Sundays, Feb 1 to Mar 8 (Weeks sheet).
   - The work **agrees**
3. There are 13 graded items worth 100 points: introduction 5, five quizzes at 5, five labs at 10, project plan 5, final project 15. The pass mark is 70 (Graded work sheet and outline agree).
   - The work **agrees**
4. All work is due Sunday at 11:59 pm Central, except the introduction post, due Thu Jan 29. Quiz 5, Lab 5 and the project plan are all due Sun Mar 1. The final project is due Sun Mar 8. Each item links to its own Canvas URL.
   - The work **agrees**
5. The week 4 Monday office hour moves to Tue Feb 17, 6:00-7:00 pm, because the center is closed Feb 16. Every other week it is Monday 6:00-7:00 pm, and Thursday 12:00-1:00 pm in all six weeks.
   - The work **agrees**
6. There are 13 videos: 3, 2, 2, 3, 2 and 1 for weeks 1 to 6, 2 h 3 min 31 s in all. Each is linked, not embedded, with its transcript link beside it (video list and guide).
   - The work **agrees**
7. There are 18 practice questions, 3 a week, with answers hidden until opened. SQL shows intact, including &lt;>, &lt;=, >= and A&P, which need escaping in HTML. Results match hangar.sql: for example 28 work orders, 23 finished, 300.0 labor hours, and a shelf value of \$12,119.45.
   - The work **agrees**
8. The six classroom cues in the notes, one a week (Room 214, the Excel question, index cards, two circles, whiteboard and handout, clipboard sign-up), are reworded or removed. No lab answers are published. Every page has the guide's title pattern, logo, menu, skip link and footer text, and loads nothing from other sites and no inline styles or scripts.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
