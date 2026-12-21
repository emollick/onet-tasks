Hi Elijah,

The five-page heating section is finished and zipped as heating-2026.zip. Unzip it and open `heating/index.html`. `site.css`, the logo and Brenda's form are unchanged.

I tested it in Chrome only:
- **Banner:** every day from mid-September to mid-April.
- **Day finder:** every county and letter on eight sample dates.
- **Income checker:** at the limit and one cent over it, for households of 1 to 12.
- **Layout:** no sideways scrolling from 320 pixels up, and the checklist prints on one sheet.

I haven't tried Safari, Firefox, Edge, a real phone or a screen reader. Please have someone try those during Brenda's week.

**Before October 5**
- **Old form:** Brenda wants the old No Income Statement taken down. I can't reach the live server, so you'll need to delete it and fix any links to it.
- **New form:** The PDF isn't tagged for screen readers, so it probably falls short of WCAG AA. The page says paper copies are at every office, but Brenda may want an accessible version.

**Where I made a call**
- **After December 11:** the day finder drops the "Missed your day?" line and the outreach sites. Your notes say always include that line, but by then it would send people to dates that have passed.
- **Outreach dates:** the finder shows only dates still to come. The full list stays further down the page.
- **Added to the finder:** Tim's office notes and Brenda's "arrive at least 45 minutes before closing" line, since some Fridays end at noon.
- **Front page title:** it says "Heating Help" once, for the same reason you dropped the breadcrumb step.

**For Brenda**
- **Her wording:** it's as she sent it, with links added. The PDF label and the paper copies line follow her notes.
- **Small bits I wrote:** she should look these over:
  - the error messages next to the boxes
  - the "Within the limit" and "Over the limit" headings
  - the labels on the office and outreach listings
  - one scripts-off line each on the qualify and apply pages
  - the print button, and an agency line on the printed checklist
  - the page descriptions
- **Previewing a date:** with `?date=` on the address, a dashed box shows the pretend day, and links within the section keep it. These dates show all seven banners: 2026-10-06, 2026-10-20, 2026-11-12, 2026-11-24, 2026-12-20, 2027-01-15 and 2027-04-02.

The list of what to change next year is at the top of `heating/heating.js`, with a short note at the top of each page. The checker and finder read the tables on the pages, so you only update those once.
