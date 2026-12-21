# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Berkeley award list 2025-12-13.pdf

[Open the file](inputs/Berkeley%20award%20list%202025-12-13.pdf) · PDF, 35 KB

```
Berkeley Lake Holiday 4 Mile: Award List
Saturday, December 13, 2025, Berkeley Lake Park, Denver. As announced at the finish and sent to race director
Patricia Guzman. Scored by Nancy Rose, Split Rail Race Timing.
Women Overall
Bib
Name
Age
Gun time
1
35
Erin Larsen
28
26:13
2
160
Daniela Trujillo
46
26:19
3
142
Veronica Wilson
32
27:13
Women 19 & under
Bib
Name
Age
Chip time
1
73
Leah Hamilton
17
27:27
2
111
Hailey Rossi
18
30:24
Women 20-39
Bib
Name
Age
Chip time
1
75
Claire Hansen
27
27:24
2
85
Gabriela Hayes
34
28:13
Women 40-59
Bib
Name
Age
Chip time
1
154
Mei Park
51
27:14
2
145
Rachel Tesfaye
53
29:58
Women 60 & over
Bib
Name
Age
Chip time
1
134
Stephanie Park
69
35:45
2
8
Barbara Bennett
60
35:58
Men Overall
Bib
Name
Age
Gun time
1
86
Marcus Lindqvist
22
23:06
2
38
Trevor Larsen
20
23:17
3
50
William Barrett
48
23:19
Men 19 & under
Bib
Name
Age
Chip time
1
80
Noah Clark
19
29:41
2
87
Ben Ostrowski
18
29:58
Men 20-39
Bib
Name
Age
Chip time
1
94
Patrick Barrett
20
23:33
2
149
Steven Sullivan
39
24:04
Men 40-59
Bib
Name
Age
Chip time
1
99
Luis Petrov
49
24:01
2
161
Greg Roberts
40
24:02
Men 60 & over
Bib
Name
Age
Chip time
1
54
Carlos Lang
60
25:52
2
53
Graham Hayes
67
31:12
Nonbinary Overall
Bib
Name
Age
Gun time
1
155
Sage Mitchell
15
38:35
2
126
Ellis Thompson
42
48:13
```

## Scoring and Posting Sheet.docx

[Open the file](inputs/Scoring%20and%20Posting%20Sheet.docx) · Word document, 38 KB

Split Rail Race Timing, Denver. Revised November 18, 2025, R. Gardner. Applies to every road race we score unless the race contract says otherwise.

#### Times

- Gun time is the finish read minus the gun for that distance.

- Chip time is the finish read minus the runner’s own start read.

- If there is no start read, or the start read is earlier than the gun, start that runner from the gun. Chip time and gun time are then the same.

- Reads are to the hundredth. Posted times round up to the next whole second: 41:16.01 posts as 41:17, and 41:16.00 posts as 41:16.

- Under an hour posts as 41:17. An hour or more posts as 1:02:08.

- Pace is per mile: unrounded chip time divided by the course miles in the export, then rounded up the same way.

#### Places

- Place, division place and age group place all go by chip time, using the hundredths, before any rounding. Two runners can post the same time and still have different places.

- Runners who match to the hundredth share the place and the next place is skipped: 14, 14, 16.

- Divisions are Women (F), Men (M) and Nonbinary (X). Age groups are scored within each division. Each race sets its own age groups.

- Age group place counts everybody in the group, including runners who won an overall award.

- A runner with no age in the export gets a place and a division place but no age group.

#### Awards

- Overall awards go by gun time within each division. Post the gun time with them.

- Age group awards go by chip time within each division. Post the chip time with them.

- Nobody wins twice. A runner with an overall award is out of the age group awards and the next runner moves up.

- How many deep is set for each race (the awards line in the export). If a group has fewer runners than awards, list the ones there are. If it has none, leave the group out.

#### What gets posted

- Finishers (OK), in place order.

- DNF and DQ after the finishers, in bib order, with the code where the place would be and no times, pace or places.

- DNS is not posted.

- Runners who asked for privacy are posted as “Name withheld” with no town. They keep their bib, age, times, places and awards. The export already has their names taken out.

- Names go up as they are in the export. Spelling and capitals get fixed on the timing laptop, not on the site.

- Where a town or an age is missing, post a dash.

#### What is in the export

[TABLE]

## site/css/results.css

[Open the file](inputs/site/css/results.css) · style sheet, 5 KB

```
/* Split Rail Race Timing - results pages
   A. Ryan 01/08/26 */

:root {
  --ink: #1f2a2c;
  --muted: #5d6a6c;
  --line: #d9dfde;
  --paper: #ffffff;
  --wash: #f3f6f5;
  --pine: #17463f;
  --rail: #a8431f;
}

* { box-sizing: border-box; }
[hidden] { display: none !important; }

body {
  margin: 0;
  color: var(--ink);
  background: var(--paper);
  font: 16px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}

.wrap { max-width: 1080px; margin: 0 auto; padding: 0 20px; }

/* masthead */
.masthead { background: var(--pine); color: #fff; padding: 18px 0 22px; }
.brand { margin: 0 0 14px; font-weight: 700; letter-spacing: .01em; }
.brand span { font-weight: 400; opacity: .85; }
.masthead h1 { margin: 0 0 6px; font-size: 30px; line-height: 1.2; }
.race-meta { margin: 0; display: flex; flex-wrap: wrap; gap: 6px 12px; align-items: center; }
.badge { background: #fff; color: var(--pine); font-size: 13px; font-weight: 700; padding: 2px 9px; border-radius: 3px; }

/* distance buttons */
.distances { display: flex; gap: 8px; margin: 22px 0 0; }
.distance {
  font: inherit; font-weight: 600; min-width: 84px; min-height: 44px; padding: 8px 18px;
  color: var(--pine); background: var(--paper); border: 2px solid var(--pine); border-radius: 4px; cursor: pointer;
}
.distance[aria-pressed="true"] { background: var(--pine); color: #fff; }

/* awards */
.awards { margin: 22px 0 0; border: 1px solid var(--line); border-radius: 4px; }
.awards summary { padding: 12px 16px; font-weight: 600; cursor: pointer; }
.awards[open] summary { border-bottom: 1px solid var(--line); }
.award-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(270px, 1fr)); gap: 18px 28px; padding: 16px; }
.award h3 { margin: 0 0 4px; padding-bottom: 4px; font-size: 15px; border-bottom: 1px solid var(--line); }
.award h3 small { font-weight: 400; color: var(--muted); margin-left: 4px; }
.award-overall h3 { color: var(--rail); border-bottom-color: var(--rail); }
.award ol { list-style: none; margin: 0; padding: 0; }
.award li { display: flex; gap: 10px; padding: 3px 0; }
.award-place { width: 1.2em; color: var(--muted); }
.award-name { flex: 1; overflow-wrap: anywhere; }
.award-time { font-variant-numeric: tabular-nums; }

/* filters */
.filters { display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; margin: 24px 0 0; }
.field { display: flex; flex-direction: column; gap: 4px; }
.field-search { flex: 1 1 240px; }
.field label { font-size: 14px; font-weight: 600; }
.field input, .field select, .clear {
  font: inherit; min-height: 44px; padding: 8px 10px; color: var(--ink);
  background: var(--paper); border: 1px solid #8b9896; border-radius: 4px;
}
.field select { min-width: 140px; }
.clear { cursor: pointer; padding: 8px 16px; background: var(--wash); }
.count { margin: 14px 0 8px; color: var(--muted); font-size: 15px; }

/* table */
.table-scroll { overflow-x: auto; }
.results { width: 100%; border-collapse: collapse; }
.results th, .results td { padding: 9px 10px; text-align: left; border-bottom: 1px solid var(--line); white-space: nowrap; }
.results .c-name { white-space: normal; font-weight: 600; min-width: 140px; }
.results th { background: var(--wash); padding: 0; border-bottom: 2px solid var(--pine); }
.results th button {
  font: inherit; font-size: 14px; font-weight: 700; color: var(--ink);
  width: 100%; min-height: 42px; padding: 8px 10px; text-align: inherit; background: none; border: 0; cursor: pointer;
}
.results th[aria-sort="ascending"] button::after { content: " \25B2"; font-size: 10px; color: var(--rail); }
.results th[aria-sort="descending"] button::after { content: " \25BC"; font-size: 10px; color: var(--rail); }
.results td { font-variant-numeric: tabular-nums; }
.results .c-bib, .results .c-age, .results .c-chip, .results .c-gun, .results .c-pace { text-align: right; }
.results td small { color: var(--muted); font-size: 13px; margin-left: 2px; }
.results tbody tr:hover { background: var(--wash); }
.results .no-time td { color: var(--muted); }
.results .no-time .c-name { font-weight: 400; }

.empty { margin: 20px 0; padding: 28px 20px; background: var(--wash); border-radius: 4px; }

.foot { margin-top: 32px; padding-top: 16px; padding-bottom: 32px; color: var(--muted); font-size: 14px; }
.foot p { margin: 0 0 4px; }

:focus-visible { outline: 3px solid var(--rail); outline-offset: 2px; }

/* phones: place, name, chip, division, age group */
@media (max-width: 700px) {
  .masthead h1 { font-size: 24px; }
  .wrap { padding: 0 14px; }
  .field:not(.field-search) { flex: 1 1 110px; }
  .field select { min-width: 0; width: 100%; }
  .results .c-bib, .results .c-age, .results .c-town, .results .c-gun, .results .c-pace { display: none; }
  .results th button, .results td { padding-left: 6px; padding-right: 6px; }
  .results th { white-space: normal; vertical-align: bottom; }
  .results th button { font-size: 13px; }
  .results .c-name { min-width: 96px; }
  .results td small { display: block; margin: 0; }
}
```

## site/data/berkeley-4mile-2025.js

[Open the file](inputs/site/data/berkeley-4mile-2025.js) · JavaScript code, 27 KB

```
// Split Rail export - do not hand edit, re-export from the timing laptop
// berkeley-4mile-2025   exported 2025-12-13 14:22
window.RACE = {
  "race": {"slug": "berkeley-4mile-2025", "name": "Berkeley Lake Holiday 4 Mile", "date": "2025-12-13", "venue": "Berkeley Lake Park", "city": "Denver, CO", "status": "Official", "updated": "2025-12-13T14:22:00-07:00"},
  "events": [
    {"id": "4mi", "name": "4 Mile", "miles": 4.0, "gun": "09:30:00.00"}
  ],
  "ageGroups": [
    {"label": "19 & under", "min": 0, "max": 19},
    {"label": "20-39", "min": 20, "max": 39},
    {"label": "40-59", "min": 40, "max": 59},
    {"label": "60 & over", "min": 60, "max": null}
  ],
  "awards": {"overall": 3, "ageGroup": 2},
  "entrants": [
    {"bib": 1, "first": "Barbara", "last": "Hart-Lewis", "gender": "F", "age": 41, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:23.31", "finish": "10:16:59.59"},
    {"bib": 3, "first": "Grace", "last": "White", "gender": "F", "age": 22, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.14", "finish": "10:05:28.89"},
    {"bib": 4, "first": "Luis", "last": "Tran", "gender": "M", "age": 45, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.63", "finish": "09:59:42.54"},
    {"bib": 6, "first": "David", "last": "Holloway", "gender": "M", "age": 21, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.66", "finish": "09:57:54.41"},
    {"bib": 7, "first": "Claire", "last": "Sutton", "gender": "F", "age": 18, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:19.98", "finish": "10:13:47.65"},
    {"bib": 8, "first": "Barbara", "last": "Bennett", "gender": "F", "age": 60, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.99", "finish": "10:06:12.31"},
    {"bib": 9, "first": "Diego", "last": "Peterson", "gender": "M", "age": 40, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.57", "finish": "09:57:03.82"},
    {"bib": 10, "first": "Owen", "last": "Bennett", "gender": "M", "age": 40, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.40", "finish": "09:57:53.55"},
    {"bib": 11, "first": "Veronica", "last": "Sandoval", "gender": "F", "age": 39, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.59", "finish": "09:58:46.96"},
    {"bib": 12, "first": "Larry", "last": "Turner", "gender": "M", "age": 47, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:17.21", "finish": "10:12:05.87"},
    {"bib": 13, "first": "Hannah", "last": "Baker", "gender": "F", "age": 47, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:29.60", "finish": "10:22:43.85"},
    {"bib": 14, "first": "Amber", "last": "Taylor", "gender": "F", "age": 33, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:12.19", "finish": "10:01:26.23"},
    {"bib": 15, "first": "Wei", "last": "Walker", "gender": "M", "age": 41, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.94", "finish": "10:03:42.52"},
    {"bib": 16, "first": "Arjun", "last": "Thompson", "gender": "M", "age": 57, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:06.48", "finish": "09:59:26.34"},
    {"bib": 17, "first": "Ava", "last": "Green", "gender": "F", "age": 38, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.74", "finish": "10:09:11.80"},
    {"bib": 20, "first": "patrick", "last": "lindqvist", "gender": "M", "age": 16, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.12", "finish": "10:05:31.54"},
    {"bib": 21, "first": "Daniela", "last": "McAllister", "gender": "F", "age": 29, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.23", "finish": "10:00:47.57"},
    {"bib": 22, "first": "Ella", "last": "Clark", "gender": "F", "age": 38, "city": "Littleton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.13", "finish": "10:03:26.40"},
    {"bib": 23, "first": "Laura", "last": "Tesfaye", "gender": "F", "age": 32, "city": "Thornton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.31", "finish": "10:07:02.87"},
    {"bib": 24, "first": "Jake", "last": "Lewis", "gender": "M", "age": 43, "city": "Denver", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 26, "first": "Peter", "last": "Harris", "gender": "M", "age": 30, "city": "Littleton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:03.02", "finish": "09:56:14.07"},
    {"bib": 27, "first": "Trevor", "last": "Ostrowski", "gender": "M", "age": 30, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:06.43", "finish": "09:58:59.80"},
    {"bib": 28, "first": "Paula", "last": "Ortega", "gender": "F", "age": 35, "city": "Commerce City", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:22.26", "finish": "10:14:22.75"},
    {"bib": 29, "first": "Leah", "last": "Haddad", "gender": "F", "age": 20, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:13.60", "finish": "10:01:53.45"},
    {"bib": 31, "first": "Katie", "last": "Parker", "gender": "F", "age": 34, "city": "Westminster", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 32, "first": "Emily", "last": "Rogers", "gender": "F", "age": 27, "city": "Englewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:24.72", "finish": "10:12:43.45"},
    {"bib": 33, "first": null, "last": null, "gender": "F", "age": 53, "city": null, "state": null, "event": "4mi", "status": "OK", "start": "09:30:10.93", "finish": "10:05:07.03", "withheld": true},
    {"bib": 34, "first": "Tessa", "last": "King", "gender": "F", "age": 18, "city": "Thornton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.77", "finish": "10:03:29.05"},
    {"bib": 35, "first": "Erin", "last": "Larsen", "gender": "F", "age": 28, "city": "Castle Rock", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.30", "finish": "09:56:12.24"},
    {"bib": 36, "first": "Trevor", "last": "Foster", "gender": "M", "age": 20, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.78", "finish": "10:03:36.10"},
    {"bib": 37, "first": "Ella", "last": "Campbell", "gender": "F", "age": 36, "city": "Thornton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.84", "finish": "10:06:11.01"},
    {"bib": 38, "first": "Trevor", "last": "Larsen", "gender": "M", "age": 20, "city": "Broomfield", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:00.63", "finish": "09:53:16.40"},
    {"bib": 39, "first": "Arjun", "last": "Mitchell", "gender": "M", "age": 53, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.67", "finish": "10:12:26.02"},
    {"bib": 40, "first": "Maria", "last": "Holloway", "gender": "F", "age": 35, "city": "Westminster", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:22.26", "finish": "10:17:12.08"},
    {"bib": 41, "first": "Susan", "last": "Hale", "gender": "F", "age": 46, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:22.92", "finish": "10:19:33.59"},
    {"bib": 42, "first": "Carlos", "last": "Murphy", "gender": "M", "age": 47, "city": "Cheyenne", "state": "WY", "event": "4mi", "status": "OK", "start": "09:30:16.51", "finish": "10:14:50.80"},
    {"bib": 43, "first": "Claire", "last": "White", "gender": "F", "age": 29, "city": "Highlands Ranch", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:23.32", "finish": "10:15:14.37"},
    {"bib": 44, "first": "Daniela", "last": "Green", "gender": "F", "age": 19, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:12.77", "finish": "10:11:22.03"},
    {"bib": 45, "first": "Robert", "last": "Hayes", "gender": "M", "age": 36, "city": "Northglenn", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.41", "finish": "09:58:46.64"},
    {"bib": 46, "first": "Michael", "last": "Wilson", "gender": "M", "age": 39, "city": "Aurora", "state": "CO", "event": "4mi", "status": "DNF", "start": "09:30:15.56", "finish": null},
    {"bib": 47, "first": "Olivia", "last": "Dunn", "gender": "F", "age": 19, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.25", "finish": "10:08:08.72"},
    {"bib": 48, "first": "Sonia", "last": "Harris", "gender": "F", "age": 55, "city": "Englewood", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 49, "first": "Luis", "last": "Nguyen", "gender": "M", "age": 49, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:19.91", "finish": "10:12:32.47"},
    {"bib": 50, "first": "William", "last": "Barrett", "gender": "M", "age": 48, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:01.34", "finish": "09:53:18.82"},
    {"bib": 51, "first": "Wendy", "last": "Chen", "gender": "F", "age": 50, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.98", "finish": "10:01:29.47"},
    {"bib": 53, "first": "Graham", "last": "Hayes", "gender": "M", "age": 67, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:06.76", "finish": "10:01:18.21"},
    {"bib": 54, "first": "Carlos", "last": "Lang", "gender": "M", "age": 60, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:07.32", "finish": "09:55:59.12"},
    {"bib": 55, "first": "Evan", "last": "Krueger", "gender": "M", "age": 45, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:03.68", "finish": "10:00:54.59"},
    {"bib": 56, "first": "Leah", "last": "Le", "gender": "F", "age": 43, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:17.74", "finish": "10:14:56.77"},
    {"bib": 57, "first": "Javier", "last": "Dunn", "gender": "M", "age": 31, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.35", "finish": "10:03:16.86"},
    {"bib": 58, "first": "Ethan", "last": "Murphy", "gender": "M", "age": 40, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.86", "finish": "09:55:07.38"},
    {"bib": 60, "first": "Craig", "last": "Castellanos", "gender": "M", "age": 40, "city": "Santa Fe", "state": "NM", "event": "4mi", "status": "OK", "start": "09:30:17.33", "finish": "10:12:07.34"},
    {"bib": 61, "first": "Priya", "last": "Sutton", "gender": "F", "age": 37, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:12.44", "finish": "10:05:56.25"},
    {"bib": 62, "first": "Abby", "last": "Le", "gender": "F", "age": 43, "city": "Fort Collins", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:26.78", "finish": "10:19:28.48"},
    {"bib": 63, "first": "Sofia", "last": "Krueger", "gender": "F", "age": 21, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.73", "finish": "10:09:50.27"},
    {"bib": 64, "first": "Maria", "last": "Griffin", "gender": "F", "age": 17, "city": "Wheat Ridge", "state": "CO", "event": "4mi", "status": "OK", "start": null, "finish": "10:02:31.44"},
    {"bib": 66, "first": "Anna", "last": "Lindqvist", "gender": "F", "age": 48, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.59", "finish": "10:04:13.00"},
    {"bib": 67, "first": "Lucía", "last": "Novak", "gender": "F", "age": 19, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.83", "finish": "10:04:42.40"},
    {"bib": 68, "first": "Henry", "last": "Cook", "gender": "M", "age": 41, "city": "Castle Rock", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.31", "finish": "10:04:47.20"},
    {"bib": 71, "first": "Renée", "last": "Turner", "gender": "F", "age": 20, "city": "Littleton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:20.38", "finish": "10:10:15.80"},
    {"bib": 72, "first": "Travis", "last": "Krueger", "gender": "M", "age": 20, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.72", "finish": "09:57:23.89"},
    {"bib": 73, "first": "Leah", "last": "Hamilton", "gender": "F", "age": 17, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.73", "finish": "09:57:32.33"},
    {"bib": 75, "first": "Claire", "last": "Hansen", "gender": "F", "age": 27, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:06.85", "finish": "09:57:30.80"},
    {"bib": 76, "first": "Maya", "last": "Maddox", "gender": "F", "age": 19, "city": null, "state": null, "event": "4mi", "status": "OK", "start": "09:30:09.06", "finish": "10:02:34.32"},
    {"bib": 78, "first": "Grace", "last": "Myers", "gender": "F", "age": 55, "city": "Commerce City", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.88", "finish": "10:07:23.49"},
    {"bib": 80, "first": "Noah", "last": "Clark", "gender": "M", "age": 19, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:03.05", "finish": "09:59:43.50"},
    {"bib": 81, "first": "José", "last": "White", "gender": "M", "age": 36, "city": "Wheat Ridge", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:21.04", "finish": "10:10:52.50"},
    {"bib": 82, "first": "Andrew", "last": "Montoya", "gender": "M", "age": 55, "city": "Westminster", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.80", "finish": "10:09:25.20"},
    {"bib": 83, "first": "Holly", "last": "Tesfaye", "gender": "F", "age": 34, "city": "Englewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:23.99", "finish": "10:15:27.37"},
    {"bib": 84, "first": "Noah", "last": "Moreau", "gender": "M", "age": 24, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:11.04", "finish": "09:58:34.52"},
    {"bib": 85, "first": "Gabriela", "last": "Hayes", "gender": "F", "age": 34, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:04.96", "finish": "09:58:17.81"},
    {"bib": 86, "first": "Marcus", "last": "Lindqvist", "gender": "M", "age": 22, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.18", "finish": "09:53:05.22"},
    {"bib": 87, "first": "Ben", "last": "Ostrowski", "gender": "M", "age": 18, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.83", "finish": "10:00:07.61"},
    {"bib": 88, "first": "Audrey", "last": "Quintana", "gender": "F", "age": 15, "city": "Thornton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.10", "finish": "10:09:09.65"},
    {"bib": 89, "first": "Laura", "last": "Foster", "gender": "F", "age": 43, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.17", "finish": "10:08:31.95"},
    {"bib": 91, "first": "Denise", "last": "Davis", "gender": "F", "age": 58, "city": "Westminster", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.40", "finish": "10:08:25.70"},
    {"bib": 92, "first": "Andre", "last": "McBride", "gender": "M", "age": 35, "city": "Westminster", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:17.06", "finish": "10:05:58.32"},
    {"bib": 93, "first": "Thuy", "last": "McBride", "gender": "F", "age": 60, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": null, "finish": "10:10:28.04"},
    {"bib": 94, "first": "Patrick", "last": "Barrett", "gender": "M", "age": 20, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:01.50", "finish": "09:53:33.54"},
    {"bib": 96, "first": "Andrew", "last": "Johnson", "gender": "M", "age": 53, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:13.74", "finish": "10:06:28.48"},
    {"bib": 99, "first": "Luis", "last": "Petrov", "gender": "M", "age": 49, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:01.67", "finish": "09:54:01.83"},
    {"bib": 100, "first": "Daniel", "last": "Castellanos", "gender": "M", "age": 20, "city": "Denver", "state": "CO", "event": "4mi", "status": "DNF", "start": "09:30:20.12", "finish": null},
    {"bib": 101, "first": "Kristin", "last": "Russell", "gender": "F", "age": 51, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:19.52", "finish": "10:09:39.52"},
    {"bib": 102, "first": "Ava", "last": "Mitchell", "gender": "F", "age": 24, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 103, "first": "Ingrid", "last": "Murphy", "gender": "F", "age": 29, "city": "Westminster", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:29.05", "finish": "10:26:15.66"},
    {"bib": 105, "first": "Ella", "last": "Ford", "gender": "F", "age": 29, "city": "Commerce City", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:17.78", "finish": "10:12:06.64"},
    {"bib": 106, "first": "Craig", "last": "Abebe", "gender": "M", "age": 38, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.62", "finish": "10:00:30.81"},
    {"bib": 107, "first": "Diego", "last": "O'Brien", "gender": "M", "age": 42, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:00.71", "finish": "09:59:32.24"},
    {"bib": 108, "first": "Carlos", "last": "Kim", "gender": "M", "age": 65, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:21.17", "finish": "10:14:04.73"},
    {"bib": 109, "first": "Diego", "last": "Graves", "gender": "M", "age": 56, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:13.32", "finish": "10:04:13.13"},
    {"bib": 111, "first": "Hailey", "last": "Rossi", "gender": "F", "age": 18, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.88", "finish": "10:00:28.92"},
    {"bib": 112, "first": "Scott", "last": "Quintana", "gender": "M", "age": 33, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.89", "finish": "10:06:48.55"},
    {"bib": 113, "first": "Daniel", "last": "White", "gender": "M", "age": 35, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:21.75", "finish": "10:17:39.11"},
    {"bib": 114, "first": "Ingrid", "last": "Parker", "gender": "F", "age": 29, "city": "Parker", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.01", "finish": "10:04:01.95"},
    {"bib": 115, "first": "Elena", "last": "Phillips", "gender": "F", "age": 25, "city": "Castle Rock", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.31", "finish": "10:01:05.10"},
    {"bib": 116, "first": "Tracy", "last": "Wang", "gender": "F", "age": 55, "city": "Centennial", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 117, "first": "Ella", "last": "Smith", "gender": "F", "age": 36, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:22.97", "finish": "10:13:49.54"},
    {"bib": 118, "first": "Julia", "last": "Tesfaye", "gender": "F", "age": 20, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.13", "finish": "10:01:05.57"},
    {"bib": 119, "first": "Wei", "last": "Kelley", "gender": "M", "age": 20, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.80", "finish": "10:08:30.98"},
    {"bib": 121, "first": "Holly", "last": "Ortega", "gender": "F", "age": 47, "city": "Northglenn", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:16.58", "finish": "10:06:58.98"},
    {"bib": 122, "first": "LEAH", "last": "SULLIVAN", "gender": "F", "age": 56, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.14", "finish": "10:09:04.15"},
    {"bib": 123, "first": "Lindsay", "last": "Edwards", "gender": "F", "age": 39, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:10.90", "finish": "10:07:24.67"},
    {"bib": 124, "first": "David", "last": "Rogers", "gender": "M", "age": 25, "city": "Boulder", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:03.94", "finish": "10:02:16.34"},
    {"bib": 125, "first": "Luis", "last": "Nuñez", "gender": "M", "age": 54, "city": "Arvada", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 126, "first": "Ellis", "last": "Thompson", "gender": "X", "age": 42, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:19.88", "finish": "10:18:12.11"},
    {"bib": 127, "first": "Robin", "last": "Evans", "gender": "F", "age": 61, "city": "Fort Collins", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 128, "first": "Jeff", "last": "Sullivan", "gender": "M", "age": 36, "city": "Santa Fe", "state": "NM", "event": "4mi", "status": "OK", "start": "09:30:10.39", "finish": "09:59:54.68"},
    {"bib": 130, "first": "Daniela", "last": "Miller", "gender": "F", "age": 16, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:07.58", "finish": "10:00:51.89"},
    {"bib": 131, "first": "Minh", "last": "Stewart", "gender": "M", "age": 17, "city": "Centennial", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.66", "finish": "10:05:17.09"},
    {"bib": 133, "first": "Dustin", "last": "Rogers", "gender": "M", "age": 26, "city": "Aurora", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:12.24", "finish": "10:00:34.31"},
    {"bib": 134, "first": "Stephanie", "last": "Park", "gender": "F", "age": 69, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.36", "finish": "10:05:59.18"},
    {"bib": 135, "first": "Andre", "last": "O'Brien", "gender": "M", "age": 39, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.47", "finish": "10:06:16.50"},
    {"bib": 136, "first": "Renée", "last": "Collins", "gender": "F", "age": 26, "city": "Edgewater", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:12.46", "finish": "10:07:03.46"},
    {"bib": 138, "first": "Paula", "last": "Holloway", "gender": "F", "age": 32, "city": "Brighton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.66", "finish": "10:08:38.59"},
    {"bib": 139, "first": "Audrey", "last": "Whitlock", "gender": "F", "age": 16, "city": "Wheat Ridge", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:16.43", "finish": "10:10:20.38"},
    {"bib": 140, "first": "Christine", "last": "Yazzie", "gender": "F", "age": 54, "city": null, "state": null, "event": "4mi", "status": "OK", "start": "09:30:15.62", "finish": "10:04:34.43"},
    {"bib": 141, "first": "Henry", "last": "Hansen", "gender": "M", "age": 22, "city": "Parker", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:13.51", "finish": "10:05:25.75"},
    {"bib": 142, "first": "Veronica", "last": "Wilson", "gender": "F", "age": 32, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:00.96", "finish": "09:57:12.81"},
    {"bib": 143, "first": "Veronica", "last": "Brown", "gender": "F", "age": 33, "city": "Denver", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 144, "first": "Amber", "last": "White", "gender": "F", "age": 18, "city": "Fort Collins", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:06.04", "finish": "10:04:19.64"},
    {"bib": 145, "first": "Rachel", "last": "Tesfaye", "gender": "F", "age": 53, "city": "Cheyenne", "state": "WY", "event": "4mi", "status": "OK", "start": "09:30:05.73", "finish": "10:00:03.03"},
    {"bib": 146, "first": "Diego", "last": "Pruitt", "gender": "M", "age": 16, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:04.51", "finish": "10:00:40.17"},
    {"bib": 147, "first": "Jeff", "last": "Martinez", "gender": "M", "age": 54, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:18.59", "finish": "10:08:59.93"},
    {"bib": 148, "first": "Evan", "last": "Rogers", "gender": "M", "age": 25, "city": "Englewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:34.61", "finish": "10:28:38.36"},
    {"bib": 149, "first": "Steven", "last": "Sullivan", "gender": "M", "age": 39, "city": "Wheat Ridge", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.01", "finish": "09:54:05.37"},
    {"bib": 150, "first": "Chloe", "last": "Mitchell", "gender": "F", "age": 34, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:08.01", "finish": "10:02:02.48"},
    {"bib": 151, "first": "Ryan", "last": "Hamilton", "gender": "M", "age": 28, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:13.66", "finish": "10:06:24.98"},
    {"bib": 152, "first": "Peter", "last": "Campbell", "gender": "M", "age": 36, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.93", "finish": "10:03:47.40"},
    {"bib": 153, "first": "Rachel", "last": "Nelson", "gender": "F", "age": 36, "city": "Highlands Ranch", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.02", "finish": "10:06:50.16"},
    {"bib": 154, "first": "Mei", "last": "Park", "gender": "F", "age": 51, "city": "Fort Collins", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:04.67", "finish": "09:57:18.15"},
    {"bib": 155, "first": "Sage", "last": "Mitchell", "gender": "X", "age": 15, "city": "Arvada", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:15.16", "finish": "10:08:34.29"},
    {"bib": 156, "first": "Renee", "last": "Pruitt", "gender": "F", "age": 50, "city": "Denver", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:17.61", "finish": "10:10:05.20"},
    {"bib": 157, "first": "Kevin", "last": "Maddox", "gender": "M", "age": 49, "city": "Wheat Ridge", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:14.84", "finish": "10:05:18.91"},
    {"bib": 158, "first": "Owen", "last": "Maddox", "gender": "M", "age": 45, "city": "Castle Rock", "state": "CO", "event": "4mi", "status": "DNS", "start": null, "finish": null},
    {"bib": 159, "first": "Matt", "last": "Campbell", "gender": "M", "age": 53, "city": "Lakewood", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:05.45", "finish": "09:57:59.71"},
    {"bib": 160, "first": "Daniela", "last": "Trujillo", "gender": "F", "age": 46, "city": "Parker", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:04.89", "finish": "09:56:18.59"},
    {"bib": 161, "first": "Greg", "last": "Roberts", "gender": "M", "age": 40, "city": "Thornton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:01.74", "finish": "09:54:03.73"},
    {"bib": 162, "first": "Andrew", "last": "Taylor", "gender": "M", "age": 25, "city": "Golden", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:02.16", "finish": "09:54:14.22"},
    {"bib": 164, "first": "Jeff", "last": "Russell", "gender": "M", "age": 34, "city": "Littleton", "state": "CO", "event": "4mi", "status": "OK", "start": "09:30:09.18", "finish": "10:00:28.45"}
  ]
};
```

## site/data/cold-feet-2026.js

[Open the file](inputs/site/data/cold-feet-2026.js) · JavaScript code, 52 KB

```
// Split Rail export - do not hand edit, re-export from the timing laptop
// cold-feet-2026   exported 2026-01-11 16:05
window.RACE = {
  "race": {"slug": "cold-feet-2026", "name": "South Platte Cold Feet 10K & 5K", "date": "2026-01-10", "venue": "Johnson-Habitat Park", "city": "Denver, CO", "status": "Official", "updated": "2026-01-11T16:05:00-07:00"},
  "events": [
    {"id": "10k", "name": "10K", "miles": 6.2137, "gun": "09:00:00.00"},
    {"id": "5k", "name": "5K", "miles": 3.1069, "gun": "09:20:00.00"}
  ],
  "ageGroups": [
    {"label": "14 & under", "min": 0, "max": 14},
    {"label": "15-19", "min": 15, "max": 19},
    {"label": "20-29", "min": 20, "max": 29},
    {"label": "30-39", "min": 30, "max": 39},
    {"label": "40-49", "min": 40, "max": 49},
    {"label": "50-59", "min": 50, "max": 59},
    {"label": "60-69", "min": 60, "max": 69},
    {"label": "70 & over", "min": 70, "max": null}
  ],
  "awards": {"overall": 3, "ageGroup": 3},
  "entrants": [
    {"bib": 101, "first": "Laura", "last": "Mitchell", "gender": "F", "age": 15, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:07.36", "finish": "09:47:47.76"},
    {"bib": 102, "first": "Kara", "last": "Baker", "gender": "F", "age": 20, "city": "Thornton", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:05.45", "finish": "09:48:00.28"},
    {"bib": 103, "first": "Wendy", "last": "Chen", "gender": "F", "age": 50, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.50", "finish": "09:48:49.94"},
    {"bib": 105, "first": "Jeff", "last": "Ostrowski", "gender": "M", "age": 32, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:08.28", "finish": "09:45:15.06"},
    {"bib": 106, "first": "Peter", "last": "Vogel", "gender": "M", "age": 38, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.69", "finish": "09:36:16.42"},
    {"bib": 107, "first": "José", "last": "Schmidt", "gender": "M", "age": 46, "city": "Aurora", "state": "CO", "event": "10k", "status": "DQ", "start": "09:00:22.32", "finish": "10:10:31.60"},
    {"bib": 108, "first": "Camille", "last": "Beckett", "gender": "F", "age": 47, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:18.88", "finish": "10:06:18.50"},
    {"bib": 110, "first": "Curtis", "last": "Moreau", "gender": "M", "age": 48, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:22.92", "finish": "10:10:12.76"},
    {"bib": 112, "first": "Veronica", "last": "Pham", "gender": "F", "age": 56, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:03.13", "finish": "09:46:08.76"},
    {"bib": 113, "first": "John", "last": "Keller", "gender": "M", "age": 34, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:02.83", "finish": "09:38:53.97"},
    {"bib": 114, "first": "Aaron", "last": "Graves", "gender": "M", "age": 38, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.17", "finish": "09:55:47.46"},
    {"bib": 115, "first": "Curtis", "last": "Okafor", "gender": "M", "age": 64, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.37", "finish": "10:19:02.43"},
    {"bib": 116, "first": "Mateo", "last": "Becker", "gender": "M", "age": 34, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:04.90", "finish": "09:38:38.76"},
    {"bib": 117, "first": "Walt", "last": "Evans", "gender": "M", "age": 46, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:09.56", "finish": "09:50:56.49"},
    {"bib": 118, "first": "Ryan", "last": "Schmidt", "gender": "M", "age": 19, "city": "Commerce City", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:00.75", "finish": "09:36:20.77"},
    {"bib": 119, "first": "Amber", "last": "Nelson", "gender": "F", "age": 23, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.47", "finish": "09:45:25.49"},
    {"bib": 120, "first": "rachel", "last": "bennett", "gender": "F", "age": 64, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:36.94", "finish": "10:37:51.38"},
    {"bib": 121, "first": "Diego", "last": "Archuleta", "gender": "M", "age": 28, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:14.42", "finish": "09:56:28.30"},
    {"bib": 122, "first": "Nate", "last": "Miller", "gender": "M", "age": 23, "city": "Lakewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:19.05", "finish": "10:03:13.75"},
    {"bib": 123, "first": "Robert", "last": "Ortega", "gender": "M", "age": 16, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:14.92", "finish": "09:50:17.33"},
    {"bib": 124, "first": "Colin", "last": "Tesfaye", "gender": "M", "age": 28, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:19.68", "finish": "09:59:35.76"},
    {"bib": 125, "first": "Nicole", "last": "Graves", "gender": "F", "age": 35, "city": "Denver", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 126, "first": "Abby", "last": "Campbell", "gender": "F", "age": 47, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.58", "finish": "10:00:55.58"},
    {"bib": 127, "first": "Thomas", "last": "Garcia", "gender": "M", "age": 15, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.73", "finish": "09:57:35.08"},
    {"bib": 128, "first": "Abby", "last": "Smith", "gender": "F", "age": 42, "city": "Centennial", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 131, "first": "Megan", "last": "Castellanos", "gender": "F", "age": 25, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:27.15", "finish": "10:20:52.35"},
    {"bib": 132, "first": "Ingrid", "last": "Quintana", "gender": "F", "age": 53, "city": "Cheyenne", "state": "WY", "event": "10k", "status": "OK", "start": "09:00:10.08", "finish": "09:55:53.73"},
    {"bib": 133, "first": "Maria", "last": "Griffin", "gender": "F", "age": 17, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.18", "finish": "09:50:09.67"},
    {"bib": 134, "first": "Thomas", "last": "McBride", "gender": "M", "age": 21, "city": "Centennial", "state": "CO", "event": "10k", "status": "DNF", "start": "09:00:09.47", "finish": null},
    {"bib": 135, "first": "Maria", "last": "Archuleta", "gender": "F", "age": 55, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 136, "first": "Larry", "last": "Hill", "gender": "M", "age": 58, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:13.67", "finish": "09:57:48.93"},
    {"bib": 138, "first": "Claire", "last": "Collins", "gender": "F", "age": 32, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:19.77", "finish": "10:11:29.84"},
    {"bib": 139, "first": "Gabriela", "last": "Miller", "gender": "F", "age": 55, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:19.72", "finish": "10:07:41.34"},
    {"bib": 140, "first": "Daniela", "last": "Sandoval", "gender": "F", "age": 16, "city": "Littleton", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:03.23", "finish": "09:42:10.05"},
    {"bib": 141, "first": "Andrés", "last": "McAllister", "gender": "M", "age": 19, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.20", "finish": "09:44:46.52"},
    {"bib": 142, "first": "Marisol", "last": "Castellanos", "gender": "F", "age": 39, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:15.88", "finish": "10:02:38.61"},
    {"bib": 143, "first": "Evan", "last": "Rogers", "gender": "M", "age": 25, "city": "Englewood", "state": "CO", "event": "10k", "status": "DNF", "start": "09:00:33.68", "finish": null},
    {"bib": 144, "first": "Nate", "last": "Sandoval", "gender": "M", "age": 24, "city": "Lakewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.05", "finish": "09:43:59.73"},
    {"bib": 146, "first": "Graham", "last": "Nguyen", "gender": "M", "age": 31, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:11.87", "finish": "09:51:31.66"},
    {"bib": 147, "first": "David", "last": "Romero", "gender": "M", "age": 53, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.25", "finish": "10:13:58.78"},
    {"bib": 148, "first": "Luis", "last": "Nuñez", "gender": "M", "age": 54, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:16.20", "finish": "10:05:42.00"},
    {"bib": 149, "first": "Mark", "last": "Conway", "gender": "M", "age": 31, "city": "Commerce City", "state": "CO", "event": "10k", "status": "OK", "start": null, "finish": "09:54:39.89"},
    {"bib": 150, "first": "Grace", "last": "Krueger", "gender": "F", "age": 32, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:30.82", "finish": "10:17:17.48"},
    {"bib": 151, "first": "Luis", "last": "Nguyen", "gender": "M", "age": 49, "city": "Edgewater", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:22.08", "finish": "10:06:03.35"},
    {"bib": 152, "first": "Hailey", "last": "Bennett", "gender": "F", "age": 44, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.17", "finish": "10:01:41.57"},
    {"bib": 153, "first": null, "last": null, "gender": "M", "age": 48, "city": null, "state": null, "event": "10k", "status": "OK", "start": "09:00:24.57", "finish": "10:09:33.00", "withheld": true},
    {"bib": 154, "first": "Naomi", "last": "Phillips", "gender": "F", "age": 18, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:17.11", "finish": "09:57:36.08"},
    {"bib": 156, "first": "Dustin", "last": "Rogers", "gender": "M", "age": 26, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:11.05", "finish": "09:46:19.99"},
    {"bib": 157, "first": "Marcus", "last": "Van Dyke", "gender": "M", "age": 48, "city": null, "state": null, "event": "10k", "status": "OK", "start": "09:00:19.62", "finish": "10:06:04.75"},
    {"bib": 158, "first": "Andre", "last": "Wilson", "gender": "M", "age": 49, "city": "Englewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:21.94", "finish": "10:07:19.08"},
    {"bib": 159, "first": "Holly", "last": "Hale", "gender": "F", "age": 45, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:16.57", "finish": "09:59:19.91"},
    {"bib": 160, "first": "Andrew", "last": "Foster", "gender": "M", "age": 44, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.99", "finish": "09:44:39.67"},
    {"bib": 161, "first": "Andrew", "last": "Johnson", "gender": "M", "age": 53, "city": "Lakewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:17.70", "finish": "09:57:56.82"},
    {"bib": 163, "first": "Andre", "last": "McBride", "gender": "M", "age": 35, "city": "Westminster", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:13.41", "finish": "09:56:34.91"},
    {"bib": 164, "first": "Kristin", "last": "Evans", "gender": "F", "age": 36, "city": "Centennial", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:30.16", "finish": "10:26:15.26"},
    {"bib": 165, "first": "Holly", "last": "Smith", "gender": "F", "age": 49, "city": "Commerce City", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.84", "finish": "09:49:08.73"},
    {"bib": 168, "first": "John", "last": "Hansen", "gender": "M", "age": 48, "city": "Littleton", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 169, "first": "Rowan", "last": "Lindqvist", "gender": "X", "age": 17, "city": "Centennial", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.24", "finish": "09:48:08.66"},
    {"bib": 171, "first": "Nicole", "last": "Kelley", "gender": "F", "age": 45, "city": "Commerce City", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 172, "first": "Lucía", "last": "Begay", "gender": "F", "age": 18, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:16.10", "finish": "10:02:23.36"},
    {"bib": 175, "first": "Javier", "last": "Baker", "gender": "M", "age": 27, "city": "Centennial", "state": "CO", "event": "10k", "status": "OK", "start": null, "finish": "09:49:51.70"},
    {"bib": 176, "first": "Veronica", "last": "Sandoval", "gender": "F", "age": 39, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:01.88", "finish": "09:43:36.35"},
    {"bib": 177, "first": "Wei", "last": "Kelley", "gender": "M", "age": 20, "city": "Centennial", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:15.95", "finish": "09:59:34.21"},
    {"bib": 178, "first": "Carlos", "last": "Murphy", "gender": "M", "age": 47, "city": "Cheyenne", "state": "WY", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 179, "first": "Wendy", "last": "Fitzgerald", "gender": "F", "age": 46, "city": "Commerce City", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:14.51", "finish": "10:00:01.45"},
    {"bib": 180, "first": "David", "last": "Collins", "gender": "M", "age": 43, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:13.13", "finish": "09:53:55.66"},
    {"bib": 181, "first": "Miguel", "last": "Stewart", "gender": "M", "age": 32, "city": "Cheyenne", "state": "WY", "event": "10k", "status": "OK", "start": "09:00:00.69", "finish": "09:36:08.44"},
    {"bib": 182, "first": "Sonia", "last": "Trujillo", "gender": "F", "age": 31, "city": "Boulder", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:08.16", "finish": "09:44:16.65"},
    {"bib": 183, "first": "Steven", "last": "Sullivan", "gender": "M", "age": 39, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:03.36", "finish": "09:36:32.73"},
    {"bib": 184, "first": "Andrés", "last": "Quintana", "gender": "M", "age": 48, "city": "Omaha", "state": "NE", "event": "10k", "status": "OK", "start": "09:00:11.44", "finish": "09:58:40.93"},
    {"bib": 185, "first": "Diego", "last": "Pruitt", "gender": "M", "age": 16, "city": "Lakewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:08.38", "finish": "09:47:37.05"},
    {"bib": 186, "first": "James", "last": "Turner", "gender": "M", "age": 41, "city": "Edgewater", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:03.58", "finish": "09:37:15.41"},
    {"bib": 187, "first": "Grace", "last": "Johnson", "gender": "F", "age": 57, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:13.38", "finish": "10:02:02.98"},
    {"bib": 189, "first": "Priya", "last": "Castellanos", "gender": "F", "age": 24, "city": "Lakewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:14.71", "finish": "09:43:45.99"},
    {"bib": 190, "first": "Javier", "last": "Ostrowski", "gender": "M", "age": 44, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:01.05", "finish": "09:37:07.18"},
    {"bib": 191, "first": "Naomi", "last": "Quintana", "gender": "F", "age": 45, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.85", "finish": "10:13:02.22"},
    {"bib": 193, "first": "Marcus", "last": "Shah", "gender": "M", "age": 33, "city": "Fort Collins", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 194, "first": "Josh", "last": "Romero", "gender": "M", "age": 43, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:13.55", "finish": "09:52:41.14"},
    {"bib": 195, "first": "Nicole", "last": "Lindqvist", "gender": "F", "age": 57, "city": "Edgewater", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:18.94", "finish": "10:05:17.39"},
    {"bib": 196, "first": "Renee", "last": "Kowalski", "gender": "F", "age": 50, "city": "Golden", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:26.62", "finish": "10:17:27.85"},
    {"bib": 198, "first": "Lucía", "last": "Wilson", "gender": "F", "age": 16, "city": "Wheat Ridge", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:23.37", "finish": "10:10:53.04"},
    {"bib": 199, "first": "Barbara", "last": "Clark", "gender": "F", "age": 57, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:15.27", "finish": "10:03:30.99"},
    {"bib": 200, "first": "MARISOL", "last": "NELSON", "gender": "F", "age": 45, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:31.44", "finish": "10:29:08.20"},
    {"bib": 201, "first": "Doug", "last": "Schmidt", "gender": "M", "age": 56, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.13", "finish": "09:55:51.87"},
    {"bib": 202, "first": "Minh", "last": "Mitchell", "gender": "M", "age": 17, "city": "Westminster", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:03.89", "finish": "09:42:15.14"},
    {"bib": 203, "first": "Quinn", "last": "Stroud", "gender": "X", "age": 46, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:05.55", "finish": "09:42:17.81"},
    {"bib": 204, "first": "Joanna", "last": "Dunn", "gender": "F", "age": 52, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:11.98", "finish": "09:49:47.40"},
    {"bib": 205, "first": "Nate", "last": "Stewart", "gender": "M", "age": 17, "city": "Santa Fe", "state": "NM", "event": "10k", "status": "OK", "start": "09:00:06.68", "finish": "09:49:23.23"},
    {"bib": 207, "first": "Rachel", "last": "Davis", "gender": "F", "age": 55, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:07.47", "finish": "09:48:01.45"},
    {"bib": 209, "first": "Jeff", "last": "Castellanos", "gender": "M", "age": 35, "city": "Westminster", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.54", "finish": "09:55:34.20"},
    {"bib": 210, "first": "Evan", "last": "Krueger", "gender": "M", "age": 45, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.75", "finish": "09:48:46.86"},
    {"bib": 211, "first": "Julia", "last": "Peterson", "gender": "F", "age": 41, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:06.92", "finish": "09:48:16.65"},
    {"bib": 212, "first": "Yolanda", "last": "Petrov", "gender": "F", "age": 45, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.99", "finish": "10:16:35.65"},
    {"bib": 213, "first": "Nicole", "last": "Whitlock", "gender": "F", "age": 17, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:19.95", "finish": "10:09:11.50"},
    {"bib": 214, "first": "Craig", "last": "Abebe", "gender": "M", "age": 38, "city": "Golden", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:08.58", "finish": "09:46:11.10"},
    {"bib": 216, "first": "Steven", "last": "Holloway", "gender": "M", "age": 38, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:02.92", "finish": "09:44:25.55"},
    {"bib": 217, "first": "Dustin", "last": "Martinez", "gender": "M", "age": 26, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.34", "finish": "09:49:52.22"},
    {"bib": 218, "first": "Ella", "last": "Smith", "gender": "F", "age": 36, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.06", "finish": "10:05:48.15"},
    {"bib": 219, "first": "Adam", "last": "Scott", "gender": "M", "age": 20, "city": "Littleton", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:05.06", "finish": "09:41:48.58"},
    {"bib": 220, "first": "Arjun", "last": "Dunn", "gender": "M", "age": 65, "city": "Centennial", "state": "CO", "event": "10k", "status": "DNS", "start": null, "finish": null},
    {"bib": 221, "first": "Arjun", "last": "Mitchell", "gender": "M", "age": 53, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:21.00", "finish": "10:04:14.88"},
    {"bib": 222, "first": "Liam", "last": "Green", "gender": "M", "age": 48, "city": "Englewood", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:05.12", "finish": "09:37:21.57"},
    {"bib": 223, "first": "Claire", "last": "Garcia", "gender": "F", "age": 47, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.38", "finish": "09:58:51.73"},
    {"bib": 224, "first": "Jake", "last": "Kelley", "gender": "M", "age": 28, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:12.45", "finish": "10:02:23.46"},
    {"bib": 225, "first": "Thuy", "last": "Castellanos", "gender": "F", "age": 25, "city": "Arvada", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.42", "finish": "10:21:07.64"},
    {"bib": 226, "first": "Sarah", "last": "King", "gender": "F", "age": 19, "city": "Aurora", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:24.94", "finish": "10:12:41.50"},
    {"bib": 227, "first": "Erin", "last": "Larsen", "gender": "F", "age": 28, "city": "Castle Rock", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:04.01", "finish": "09:39:34.97"},
    {"bib": 228, "first": "Claire", "last": "Reyes", "gender": "F", "age": 18, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:15.85", "finish": "09:53:50.29"},
    {"bib": 229, "first": "Kara", "last": "Scott", "gender": "F", "age": 47, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:22.12", "finish": "10:16:54.26"},
    {"bib": 230, "first": "Monica", "last": "Shah", "gender": "F", "age": 29, "city": "Denver", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:10.52", "finish": "09:59:12.30"},
    {"bib": 231, "first": "Erin", "last": "Patel", "gender": "F", "age": 27, "city": "Littleton", "state": "CO", "event": "10k", "status": "OK", "start": "09:00:30.91", "finish": "10:20:22.15"},
    {"bib": 232, "first": "Jake", "last": "Scott", "gender": "M", "age": 16, "city": "Denver", "state": "CO", "event": "10k", "status": "DNF", "start": "09:00:22.12", "finish": null},
    {"bib": 301, "first": "Renée", "last": "Collins", "gender": "F", "age": 26, "city": "Edgewater", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:11.44", "finish": "09:48:36.11"},
    {"bib": 302, "first": "Quinn", "last": "Evans", "gender": "X", "age": 30, "city": "Broomfield", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:11.04", "finish": "09:46:04.87"},
    {"bib": 303, "first": "Audrey", "last": "Ford", "gender": "F", "age": 32, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:23.46", "finish": "09:59:09.23"},
    {"bib": 304, "first": "Colin", "last": "Brown", "gender": "M", "age": 12, "city": "Highlands Ranch", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:29.92", "finish": "09:57:58.62"},
    {"bib": 305, "first": "Colin", "last": "Conway", "gender": "M", "age": 9, "city": "Arvada", "state": "CO", "event": "5k", "status": "DNS", "start": null, "finish": null},
    {"bib": 306, "first": "Ingrid", "last": "Montoya", "gender": "F", "age": 33, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:17.33", "finish": "09:53:25.85"},
    {"bib": 307, "first": "Adam", "last": "Ferris", "gender": "M", "age": 48, "city": "Boulder", "state": "CO", "event": "5k", "status": "OK", "start": null, "finish": "09:47:59.50"},
    {"bib": 308, "first": null, "last": null, "gender": "M", "age": 16, "city": null, "state": null, "event": "5k", "status": "OK", "start": "09:20:12.48", "finish": "09:48:09.20", "withheld": true},
    {"bib": 309, "first": "Thomas", "last": "Rossi", "gender": "M", "age": 10, "city": null, "state": null, "event": "5k", "status": "OK", "start": "09:20:13.35", "finish": "09:47:11.83"},
    {"bib": 310, "first": "Elena", "last": "Anderson", "gender": "F", "age": 56, "city": "Englewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:10.13", "finish": "09:42:36.79"},
    {"bib": 311, "first": "Stephanie", "last": "Reyes", "gender": "F", "age": 36, "city": "Highlands Ranch", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:16.12", "finish": "09:49:24.23"},
    {"bib": 314, "first": "Andrés", "last": "Hayes", "gender": "M", "age": 13, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.31", "finish": "09:42:21.06"},
    {"bib": 315, "first": "Sofia", "last": "Hale", "gender": "F", "age": 20, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:12.87", "finish": "09:45:37.74"},
    {"bib": 316, "first": "Katie", "last": "Kowalski", "gender": "F", "age": 63, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:14.58", "finish": "09:45:37.82"},
    {"bib": 317, "first": "Amber", "last": "Van Dyke", "gender": "F", "age": 20, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:18.61", "finish": "09:51:37.52"},
    {"bib": 318, "first": "Molly", "last": "Olson", "gender": "F", "age": 63, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:19.02", "finish": "09:51:35.88"},
    {"bib": 319, "first": "Maria", "last": "Clark", "gender": "F", "age": 20, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.62", "finish": "09:42:54.72"},
    {"bib": 320, "first": "Ethan", "last": "White", "gender": "M", "age": 14, "city": "Castle Rock", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:18.32", "finish": "09:53:04.28"},
    {"bib": 321, "first": "Stephanie", "last": "Park", "gender": "F", "age": 69, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.92", "finish": "09:47:59.58"},
    {"bib": 322, "first": "Amber", "last": "Murphy", "gender": "F", "age": 34, "city": "Arvada", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.76", "finish": "09:48:27.37"},
    {"bib": 324, "first": "Bridget", "last": "Griffin", "gender": "F", "age": 52, "city": "Littleton", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:20.30", "finish": "09:53:26.90"},
    {"bib": 325, "first": "Veronica", "last": "Brown", "gender": "F", "age": 33, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:14.56", "finish": "09:51:14.95"},
    {"bib": 326, "first": "Nate", "last": "Ortega", "gender": "M", "age": 20, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.95", "finish": "09:42:11.94"},
    {"bib": 327, "first": "Grace", "last": "Davis", "gender": "F", "age": 41, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.12", "finish": "09:44:19.19"},
    {"bib": 328, "first": "Emily", "last": "Hamilton", "gender": "F", "age": 38, "city": "Englewood", "state": "CO", "event": "5k", "status": "DNS", "start": null, "finish": null},
    {"bib": 329, "first": "CRAIG", "last": "HARRIS", "gender": "M", "age": 53, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.88", "finish": "09:45:43.63"},
    {"bib": 330, "first": "Anna", "last": "Conway", "gender": "F", "age": 8, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:41.20", "finish": "10:16:03.68"},
    {"bib": 331, "first": "Robin", "last": "Evans", "gender": "F", "age": 61, "city": "Fort Collins", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:18.23", "finish": "09:52:43.91"},
    {"bib": 332, "first": "Carlos", "last": "Salazar", "gender": "M", "age": 20, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:17.48", "finish": "09:50:40.09"},
    {"bib": 333, "first": "Robert", "last": "Nelson", "gender": "M", "age": 23, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:09.11", "finish": "09:42:54.52"},
    {"bib": 334, "first": "Cody", "last": "Bennett", "gender": "M", "age": 46, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:09.73", "finish": "09:46:06.30"},
    {"bib": 335, "first": "Peter", "last": "Lindqvist", "gender": "M", "age": 70, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:36.18", "finish": "10:05:11.72"},
    {"bib": 337, "first": "Mateo", "last": "Castellanos", "gender": "M", "age": 45, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.45", "finish": "09:47:12.56"},
    {"bib": 338, "first": "Julia", "last": "Rossi", "gender": "F", "age": 35, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:29.75", "finish": "09:59:23.27"},
    {"bib": 339, "first": "Anna", "last": "Hughes", "gender": "F", "age": 55, "city": "Highlands Ranch", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:14.56", "finish": "09:48:04.23"},
    {"bib": 340, "first": "Leah", "last": "Haddad", "gender": "F", "age": 20, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:07.94", "finish": "09:44:07.76"},
    {"bib": 341, "first": "Luis", "last": "Archuleta", "gender": "M", "age": 36, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:00.56", "finish": "09:38:37.73"},
    {"bib": 342, "first": "Patrick", "last": "Lindqvist", "gender": "M", "age": 16, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.63", "finish": "09:48:11.36"},
    {"bib": 343, "first": "Sarah", "last": "Lang", "gender": "F", "age": 31, "city": "Golden", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:09.71", "finish": "09:45:16.98"},
    {"bib": 344, "first": "Mei", "last": "Lopez", "gender": "F", "age": 58, "city": "Arvada", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:16.32", "finish": "09:53:45.24"},
    {"bib": 345, "first": "Liam", "last": "Yazzie", "gender": "M", "age": 40, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:10.11", "finish": "09:44:19.10"},
    {"bib": 346, "first": "Wendy", "last": "Olson", "gender": "F", "age": 51, "city": "Salida", "state": "CO", "event": "5k", "status": "DNS", "start": null, "finish": null},
    {"bib": 347, "first": "Camille", "last": "Stewart", "gender": "F", "age": 30, "city": "Centennial", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:05.00", "finish": "09:40:35.49"},
    {"bib": 349, "first": "Jeff", "last": "Petrov", "gender": "M", "age": 41, "city": "Thornton", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.05", "finish": "09:41:55.80"},
    {"bib": 350, "first": "José", "last": "Petrov", "gender": "M", "age": 21, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.08", "finish": "09:41:41.19"},
    {"bib": 351, "first": "Ryan", "last": "Yazzie", "gender": "M", "age": 45, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:05.28", "finish": "09:46:05.04"},
    {"bib": 352, "first": "James", "last": "Graves", "gender": "M", "age": 45, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:11.78", "finish": "09:47:40.83"},
    {"bib": 353, "first": "Daniel", "last": "Miller", "gender": "M", "age": 43, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:07.06", "finish": "09:45:10.55"},
    {"bib": 354, "first": "Julia", "last": "Davis", "gender": "F", "age": 12, "city": "Highlands Ranch", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:20.53", "finish": "09:56:26.30"},
    {"bib": 355, "first": "Omar", "last": "Patel", "gender": "M", "age": 63, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.59", "finish": "09:41:49.71"},
    {"bib": 356, "first": "Daniela", "last": "Patel", "gender": "F", "age": 25, "city": "Fort Collins", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:12.16", "finish": "09:48:51.06"},
    {"bib": 358, "first": null, "last": null, "gender": "F", "age": 35, "city": null, "state": null, "event": "5k", "status": "OK", "start": "09:20:20.50", "finish": "09:57:44.82", "withheld": true},
    {"bib": 359, "first": "Ava", "last": "Walker", "gender": "F", "age": null, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.77", "finish": "09:48:32.71"},
    {"bib": 360, "first": "Tyler", "last": "Ostrowski", "gender": "M", "age": 26, "city": "Thornton", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:11.24", "finish": "09:47:48.00"},
    {"bib": 362, "first": "Carlos", "last": "Campbell", "gender": "M", "age": 12, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:12.79", "finish": "09:49:15.76"},
    {"bib": 363, "first": "Olivia", "last": "McBride", "gender": "F", "age": 29, "city": "Commerce City", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.82", "finish": "09:42:06.90"},
    {"bib": 364, "first": "Andre", "last": "Beckett", "gender": "M", "age": 11, "city": "Littleton", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:15.94", "finish": "09:50:30.04"},
    {"bib": 365, "first": "Steven", "last": "Graves", "gender": "M", "age": 33, "city": "Arvada", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:10.34", "finish": "09:46:24.09"},
    {"bib": 366, "first": "Javier", "last": "Schneider", "gender": "M", "age": 42, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:15.98", "finish": "09:53:38.73"},
    {"bib": 367, "first": "Ben", "last": "Cook", "gender": "M", "age": 34, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.46", "finish": "09:45:14.60"},
    {"bib": 368, "first": "Matt", "last": "Ford", "gender": "M", "age": 20, "city": "Denver", "state": "CO", "event": "5k", "status": "DNS", "start": null, "finish": null},
    {"bib": 369, "first": "Mei", "last": "Pham", "gender": "F", "age": 42, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": null, "finish": "09:51:35.51"},
    {"bib": 371, "first": "Michael", "last": "Wilson", "gender": "M", "age": 39, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:17.50", "finish": "09:52:14.52"},
    {"bib": 372, "first": "Grace", "last": "Petrov", "gender": "F", "age": 25, "city": "Northglenn", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:17.25", "finish": "09:51:47.96"},
    {"bib": 373, "first": "Maria", "last": "Scott", "gender": "F", "age": 46, "city": "Boulder", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:16.53", "finish": "09:50:14.86"},
    {"bib": 374, "first": "Minh", "last": "Cook", "gender": "M", "age": 14, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:07.46", "finish": "09:42:01.94"},
    {"bib": 375, "first": "Nicole", "last": "Keller", "gender": "F", "age": 55, "city": "Fort Collins", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:03.43", "finish": "09:41:58.38"},
    {"bib": 376, "first": "Emily", "last": "Rogers", "gender": "F", "age": 27, "city": "Englewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:20.89", "finish": "09:52:43.48"},
    {"bib": 377, "first": "Trevor", "last": "Graves", "gender": "M", "age": 18, "city": "Thornton", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:00.54", "finish": "09:37:58.58"},
    {"bib": 378, "first": "Ben", "last": "Stroud", "gender": "M", "age": 38, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:22.01", "finish": "09:53:48.42"},
    {"bib": 379, "first": "Lucas", "last": "Montoya", "gender": "M", "age": 42, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:11.11", "finish": "09:46:01.83"},
    {"bib": 380, "first": "Larry", "last": "Carter", "gender": "M", "age": 37, "city": "Highlands Ranch", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:14.35", "finish": "09:49:31.83"},
    {"bib": 381, "first": "James", "last": "Martinez", "gender": "M", "age": 37, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:28.08", "finish": "10:00:50.26"},
    {"bib": 382, "first": "Chris", "last": "Montoya", "gender": "M", "age": 23, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.57", "finish": "09:49:36.00"},
    {"bib": 383, "first": "Kai", "last": "Quintana", "gender": "X", "age": 33, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:16.21", "finish": "09:45:00.39"},
    {"bib": 384, "first": "Lucía", "last": "Novak", "gender": "F", "age": 19, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.72", "finish": "09:46:29.59"},
    {"bib": 385, "first": "Mei", "last": "Park", "gender": "F", "age": 51, "city": "Fort Collins", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:06.69", "finish": "09:41:30.43"},
    {"bib": 386, "first": "James", "last": "Ford", "gender": "M", "age": 51, "city": "Westminster", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:08.88", "finish": "09:44:35.92"},
    {"bib": 387, "first": "Daniela", "last": "Miller", "gender": "F", "age": 16, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:10.37", "finish": "09:43:52.28"},
    {"bib": 388, "first": "Mateo", "last": "Keller", "gender": "M", "age": 45, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:16.19", "finish": "09:50:10.61"},
    {"bib": 389, "first": "Tessa", "last": "Johnson", "gender": "F", "age": 40, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:09.24", "finish": "09:43:58.36"},
    {"bib": 392, "first": "Mei", "last": "Maddox", "gender": "F", "age": 47, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:07.39", "finish": "09:45:05.00"},
    {"bib": 393, "first": "Maria", "last": "Bennett", "gender": "F", "age": 37, "city": "Aurora", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:13.74", "finish": "09:49:30.99"},
    {"bib": 395, "first": "Curtis", "last": "Stewart", "gender": "M", "age": 70, "city": "Commerce City", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:14.43", "finish": "09:49:11.64"},
    {"bib": 396, "first": "Tessa", "last": "Edwards", "gender": "F", "age": 25, "city": "Denver", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:05.94", "finish": "09:42:30.03"},
    {"bib": 397, "first": "Gabriela", "last": "Bennett", "gender": "F", "age": 27, "city": "Parker", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:07.50", "finish": "09:44:59.87"},
    {"bib": 399, "first": "Arjun", "last": "Thompson", "gender": "M", "age": 57, "city": "Lakewood", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:05.18", "finish": "09:42:17.86"},
    {"bib": 400, "first": "Craig", "last": "Olson", "gender": "M", "age": 37, "city": "Golden", "state": "CO", "event": "5k", "status": "OK", "start": "09:20:22.40", "finish": "09:57:18.30"},

… (the rest is in the original file)
```

## site/results.html

[Open the file](inputs/site/results.html) · web page, 6 KB

```
Race Results | Split Rail Race Timing 

     Split Rail  Race Timing 

     Sample Race 10K & 5K

       Saturday, March 1, 2025 · Sample Park, Denver, CO 
       Official 

     10K 
     5K 

     Award winners 

         Women Overall  gun time 

            1  Sample Runner  41:17 

            2  Another Runner  42:06 

            3  Third Runner  44:50 

         Women 30-39  chip time 

            1  Fourth Runner  1:02:08 

       Name or bib 

       Division 
        All  

       Age group 
        All  

     Clear 

   Showing 4 of 4 runners

            Place  
            Bib  
            Name  
            Age  
            Town  
            Chip  
            Gun  
            Pace  
            Division  
            Age group  

           1  214  Sample Runner  34 
           Denver, CO  41:15  41:17  6:39 
           1  Women   1  30-39  

           2  178  Fourth Runner  36 
           Arvada, CO  1:02:08  1:02:21  10:00 
           2  Women   2  30-39  

           3  231  Name withheld  51 
           –  1:04:40  1:05:02  10:25 
           1  Men   1  50-59  

           DNF  190  Last Runner  28 
           Golden, CO  –  –  – 
           –  Men   –  20-29  

   No runners match. Check the spelling, clear the filters or try the other distance.

   Timed by Split Rail Race Timing, Denver. Places are by chip time. Overall awards are by gun time.

   Updated March 1, 2025, 1:15 PM
```
