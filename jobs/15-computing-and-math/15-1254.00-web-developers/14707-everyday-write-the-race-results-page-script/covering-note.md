Regina,

The site folder is zipped and ready to upload. Cold Feet and Berkeley both run on the same `js/results.js`, and nothing about either race is in the script.

**Checks**
- **Berkeley:** the award winners match Nancy's list on all 24 names, places and times.
- **Cold Feet:** I had no award list to compare against. I scored both distances a second time with separate code, and every row and award agreed. Please have Nancy look over the winners before Thursday.
- **Browsers:** I opened the pages straight from the folder in Chrome, at desktop and phone screen sizes. I had no iPhone or Safari here, so please try one real iPhone before you post it.

**Before Thursday**
- **Names to fix:** six Cold Feet names came through in all lower case or all capitals. The page shows them as exported, so fix them on the timing laptop and re-export:
  - 10K: 120 rachel bennett (first in Women 60-69, so she's on the awards list) and 200 MARISOL NELSON
  - 5K: 329 CRAIG HARRIS, 430 priya graves, 450 KEVIN MADDOX and 476 zoe becker
  - Berkeley has two as well: 20 patrick lindqvist and 122 LEAH SULLIVAN
- **Kelly:** unzip the folder first. The pages won't work from inside the zip.

**How it behaves where the request left room**
- **Bib search:** it shows the exact bib if someone has it. Otherwise it shows bibs starting with those digits.
- **Name sort:** it goes by last name, with "Name withheld" after the named finishers.
- **Clear:** it resets the search and filters but keeps the distance and sort.
- **Award ties:** the sheet doesn't say what to do with a tie for the last award. The page lists both runners. It hasn't come up in either race.

**For Alejandra**
- **One HTML change, no CSS change:** `<body>` is now `<body hidden>`, with a short comment, in `results.html` and both race pages. The script shows the page once the real results are in. Without it, a slow phone shows "Sample Race" and the sample runners first.
- **Seeing your sample layout:** `results.html` now says the results could not be loaded, because it has no data file. To see the sample layout again, take out `hidden` and the `results.js` line.
- **Phone columns:** your layout hides Bib, Age, Town, Gun and Pace on phones, so people can't sort by those there. A shared link sorted by one of them opens in the right order but shows no arrow. I left that as you designed it.

**Next race:** put its export in `data/`, copy `results.html`, and change `RACE-FILE` near the bottom to the new file's name.

Files are in output/:
- split-rail-site.zip
