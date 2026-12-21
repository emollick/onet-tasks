**From:** Regina Gardner <regina@splitrailtiming.com>
**To:** Sean Hudson <sean@splitrailtiming.com>
**Cc:** Alejandra Ryan <alejandra@splitrailtiming.com>
**Date:** Monday, January 12, 2026, 8:52 AM
**Subject:** Script for the new results page

Sean,

Alejandra has finished the layout for the new results page. It needs the JavaScript behind it. I want Cold Feet up on it by Thursday in place of the PDF.

Write js/results.js. It should read the race's data file, score the race by our scoring sheet, and fill in the page, including the award winners.

What people need to be able to do:

- Switch distance.
- Find a runner by name or bib. Part of a name should work, and so should Nunez for Nuñez.
- Narrow the list by division and age group, together with the search. Places stay the runner's real places.
- Sort by any column heading, both directions. DNF and DQ stay at the bottom.
- Copy the address and send it to someone who then sees the same distance, filters, search and sort.

The same script has to run every race we do, so nothing about Cold Feet goes in it. Make a copy of results.html for each race, pointed at its data file: cold-feet-2026.html and berkeley-4mile-2025.html. Berkeley has one distance and different age groups. Nancy's award list from that day is attached, and the page should match it.

Kelly opens these pages straight from the folder on the finish line laptop, with no internet, so they have to work by double-clicking the file. Plain JavaScript, no libraries and nothing to build. Most runners will be on their phones.

Leave the data files alone. If you need to change the HTML or CSS, keep it small and tell Alejandra what you changed.

Send me the whole site folder as a zip, ready to upload.

Attached: site folder (results.html, css, data), Scoring and Posting Sheet, Berkeley award list

Regina
