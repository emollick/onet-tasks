# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## csc205-fa26-site.zip

[Open the file](output/csc205-fa26-site.zip) · ZIP archive, 99 KB

```
practice-cache.html  (6,072 bytes)
m09.html  (10,187 bytes)
project.html  (5,015 bytes)
m12.html  (8,160 bytes)
m03.html  (8,027 bytes)
contact.html  (4,091 bytes)
m04.html  (7,974 bytes)
img/pipeline.svg  (7,077 bytes)
img/kmap.svg  (6,398 bytes)
img/datapath-tall.svg  (4,709 bytes)
img/datapath-wide.svg  (5,519 bytes)
img/dff-timing.svg  (2,708 bytes)
img/cache-split.svg  (4,392 bytes)
img/ieee754.svg  (2,425 bytes)
img/hex-nibbles.svg  (2,811 bytes)
img/icon.svg  (333 bytes)
img/memory-hierarchy.svg  (2,445 bytes)
img/submitted.svg  (1,425 bytes)
qanda.html  (5,871 bytes)
index.html  (4,576 bytes)
dates-check.html  (3,623 bytes)
m11.html  (11,280 bytes)
m02.html  (10,283 bytes)
m01.html  (8,588 bytes)
start.html  (5,732 bytes)
m08.html  (9,521 bytes)
m05.html  (8,878 bytes)
captions/m09-caches.vtt  (2,000 bytes)
captions/m11-pipelining.vtt  (2,085 bytes)
captions/m02-twos-complement.vtt  (2,127 bytes)
css/style.css  (13,033 bytes)
m10.html  (9,851 bytes)
labs/lab4.html  (4,675 bytes)
labs/lab5.html  (4,948 bytes)
labs/lab1.html  (4,653 bytes)
labs/lab3.html  (4,585 bytes)
labs/lab2.html  (4,483 bytes)
labs/lab6.html  (4,610 bytes)
m07.html  (10,711 bytes)
dates.js  (8,417 bytes)
calendar/csc205-fa26-w41.ics  (9,148 bytes)
calendar/csc205-fa26-w01.ics  (9,363 bytes)
m06.html  (8,759 bytes)
js/first.js  (112 bytes)
js/cache.js  (11,396 bytes)
js/dates-check.js  (3,196 bytes)
js/engine.js  (10,474 bytes)
js/site.js  (15,029 bytes)
schedule.html  (4,459 bytes)
```

## csc205-fa26-staff-only.zip

[Open the file](output/csc205-fa26-staff-only.zip) · ZIP archive, 566 KB

```
canvas-setup.docx  (37,657 bytes)
tickets-with-outcomes.xlsx  (11,425 bytes)
chapter-5/chapter-5-text.docx  (37,811 bytes)
chapter-5/chapter-5-scan.pdf  (188,814 bytes)
lab-solutions/lab2-solution.pdf  (23,900 bytes)
lab-solutions/editable/lab4-solution.docx  (37,054 bytes)
lab-solutions/editable/lab1-solution.docx  (36,979 bytes)
lab-solutions/editable/lab6-solution.docx  (36,821 bytes)
lab-solutions/editable/lab2-solution.docx  (36,861 bytes)
lab-solutions/editable/lab5-solution.docx  (37,855 bytes)
lab-solutions/editable/lab3-solution.docx  (36,801 bytes)
lab-solutions/lab4-solution.pdf  (33,440 bytes)
lab-solutions/lab1-solution.pdf  (25,547 bytes)
lab-solutions/lab3-solution.pdf  (22,310 bytes)
lab-solutions/lab5-solution.pdf  (94,850 bytes)
lab-solutions/lab6-solution.pdf  (21,367 bytes)
```

## note-to-thuy.docx

[Open the file](output/note-to-thuy.docx) · Word document, 38 KB

#### CSC 205 fall site: what changed and what I need

To: Thuy Jenkins

The site is done. Unzip **csc205-fa26-site.zip** and open index.html; it works with no wifi, except the videos. That zip can go to Paul as it is. The second zip, **csc205-fa26-staff-only.zip**, holds the lab solutions and must not go to him.

##### What I need from you

1.  **Lab solutions: one setup job in Canvas before August 31.** The courses server is public and cannot hold a file back. Anything hidden in a page can be read in its source, which is how students had the Lab 4 answers early in April. So the solutions go in Canvas, each locked until its date, and then open by themselves. The lab pages on the site show the same dates. canvas-setup in the staff zip has the steps.

2.  **W01 will not have the Lab 2 and 3 solutions before its midterm.** The midterm opens Friday, October 16, but W41 can hand in Lab 2 until October 17 and Lab 3 until October 28. I kept your rule that nothing goes up while either section can still hand in, so those two open October 18 and 29. Is that all right? If you like, I can write W01 a practice set with different numbers.

3.  **Spring Lab 5 grades may be wrong.** The key for part B said 5 hits. The right answer is 8. The old applet had a replacement bug, and the key was checked against it. Do you want those regraded?

4.  **The midterm question pool, with answers, was in the export.** I left it out. If students could reach that folder on the old site, the questions should be replaced.

5.  **Someone should play the three videos with the new captions.** I could not play them, so I corrected the captions from the sense. Listen most closely at 0:44 and 1:56 in Module 2, and 0:21 and 1:24 in Module 11, where the old captions said the opposite of what is true.

6.  **Ask Paul to serve .ics files as text/calendar,** so the calendar files open properly on phones.

##### What changed

- **Dates.** Every page has W01 and W41 buttons with their start dates, and remembers the choice. Work due in a break moves to October 14 or November 30, per your notes. There is a calendar file for each section.

- **January.** Change dates, sections and instructors in one file, dates.js. Then open dates-check.html: it lists every date, warns about problems and saves new calendar files.

- **Practice cache.** It replaces the applet and does what Homer described, except that it uses LRU, as the course teaches. Homer's third list was exactly the Lab 5 list, so I put in a new one. The old one comes back when the Lab 5 solution opens. Students can still type the lab list in.

- **Answers corrected.** Module 2 question 1 is -128 to 127. Module 5 question 1 has two right answers. The Module 10 table has 5 hits, not 3. In Module 11, John asked for question 1 to become 0 stalls; 1 is correct, so I kept it and explained why. Module 3 question 2 was also right.

- **Taken off, because the site is public.** A screenshot with a student's name, ID and grade; student names and one student's disability and VA details in the Q&A; Q&A answers that gave away parts of Labs 2 and 3; Homer's cell number; and the Zoom passcodes. Chapter 5 is licensed to enrolled students only, so it moves to Canvas with the passcodes.

- **Tickets.** Every open ticket is dealt with, and seven that had been closed by mistake are fixed. The list is in the staff zip.

I tested in Chrome at phone and laptop sizes, with the server's security rules switched on. I have not tried it on a real iPhone or with a screen reader, so a quick pass by DSS before August 31 would be worth asking for.
