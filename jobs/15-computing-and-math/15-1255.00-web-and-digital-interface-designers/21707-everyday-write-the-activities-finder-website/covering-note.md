Marisol,

The Activities Finder specification is ready as one Word document of 34 pages. Page 1 is written for Larry. The other pages answer Vernon's list, in close to his order.

There are 151 numbered requirements. Those for the screens use Joshua's part numbers, and each has a test next to it. Section 6.4 has the wording for every on-screen message. Appendix B gives Olga's team filter counts, list order and expected results for all 19 of Samir's sample departures.

**Questions still open**

None of these stops Monday's planning. The spec says what to build until each is answered.

1. **Larry and you:** Who writes the 40 long descriptions and the photo descriptions for screen readers? They aren't in Larry's list, and pages can't be published without them. I suggested May 8.
2. **Larry:** What is the cancellation policy text? Every activity page shows it.
3. **Larry:** Cairn's prices are before tax. Should the page say so?
4. **Samir:** What is Cairn's test checkout address? Without it, QA can't run a full trip to checkout and back on staging.
5. **Vernon:** Can the Sunday staging refresh be paused from May 10 to 22? Otherwise the May 17 refresh wipes QA's pages mid-test.
6. **You and Larry:** Does the old Things to Do page hold anything for the other 32 properties? It will redirect to a page that covers only six.

**Choices to check**

Where the notes and drawings were silent or disagreed, I picked an answer. All 12 are in section 2.2. These are the ones people are most likely to question:

- **Private boats** say "Available" until they sell out, never "Only 2 left", because Cairn counts boats, not seats.
- **Walk-up activities** keep their times when Cairn is down, because those times come from Drupal. The notes say "no times".
- **After an activity's season ends**, its card says "Season ended" and the date. Neither meeting covered this.

The suggested due dates, the one-second target for filter updates and the 50-calls-a-minute cap on our Cairn requests are also mine, so change them if they don't suit.

I checked the layout in LibreOffice, not Word. If page numbers look off, right-click the contents list and choose Update Field.

The file is `output/Activities-Finder-Specification.docx`.
