# Convert a printed handbook to EPUB

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 2827 of [Desktop Publishers](../../../jobs/43-office-support/43-9031.00-desktop-publishers/README.md)

> **O\*NET task:** Convert various types of files for printing or for the Internet, using computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/43-office-support/43-9031.00-desktop-publishers/2827-everyday-convert-a-printed-handbook-to-epub/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Turn a 48-page printed window-repair handbook into a reflowable, linked EPUB 3 for library and retail sale, with the front cover as a separate JPEG. |
|:---|:---|
| Employer (invented) | Pell Street Composition, a small typesetting and ebook conversion house, New York, NY (client: Areaway Press, Brooklyn) |
| To hand over | EPUB 3 ebook file and front cover JPEG |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marisol Rivera, Areaway Press  
> **To:** Jonathan Boudreaux, Pell Street Composition (jboudreaux@pellstreetcomp.com)  
> **Date:** Friday, December 11, 2026  
> **Subject:** Sash Window Book, time for the ebook!
>
> Hi Jonathan,
>
> Happy December! The paperback of Gerald's window book is doing nicely and now the libraries are asking for an ebook, so here we are. Could you turn it into an EPUB for us? It goes on sale January 19 and our distributor wants files by next Friday, the 18th.
>
> What I need back is two files: the EPUB itself, and the front cover on its own as a JPEG. I only have the cover as the printer's full wrap, sorry, so you'll have to take the front off it.
>
> Everything is attached. The interior PDF is exactly what was printed. The Word file is the copyedited manuscript. It's handy for the text, but Gerald kept fiddling on page proofs, so wherever the two differ, go with the PDF. Mei's four drawings are the original TIFFs. The spreadsheet has the title info, the new copyright page wording and the distributor's file rules.
>
> Two things we caught after printing, please fix them in the ebook:
>
> - Page 25: the lower sash needs two *eight*-pound weights. It says nine. (Gerald is mortified.)
> - Page 45: it's Leticia, not Letitia. (So am I.)
>
> Please keep the index! The librarians love it. But the page numbers should take you somewhere when you tap them, and the same goes for all the "see page whatever" bits and the footnotes.
>
> It doesn't have to be a twin of the printed book, just recognizably the same one, and comfortable to read on a phone. Mei's labels are small, so please make sure people can read them. Nobody has written descriptions of the drawings for screen readers, so could you do those? You'll say it better than I would.
>
> Oh, and the gray boxes should still look like boxes.
>
> Thank you!! Donald says hello.
>
> Marisol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Nguyen\_SashWindow\_MS\_copyedited.docx](inputs/Nguyen_SashWindow_MS_copyedited.docx) · Word document, 55 KB
- [SashWindowBook\_COVER\_fullwrap\_CMYK.pdf](inputs/SashWindowBook_COVER_fullwrap_CMYK.pdf) · PDF, 93 KB
- [SashWindowBook\_ebook\_info.xlsx](inputs/SashWindowBook_ebook_info.xlsx) · Excel workbook, 9 KB
- [SashWindowBook\_interior\_FINAL\_print.pdf](inputs/SashWindowBook_interior_FINAL_print.pdf) · PDF, 348 KB
- [Sash\_Fig1.tif](inputs/Sash_Fig1.tif) · picture, 26 KB
- [Sash\_Fig2.tif](inputs/Sash_Fig2.tif) · picture, 41 KB
- [Sash\_Fig3.tif](inputs/Sash_Fig3.tif) · picture, 44 KB
- [Sash\_Fig4.tif](inputs/Sash_Fig4.tif) · picture, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [9781959041139.epub](output/9781959041139.epub) · EPUB file, 2.1 MB
- [9781959041139.jpg](output/9781959041139.jpg) · picture, 454 KB

9781959041139.jpg:

<a href="preview/1.webp"><img src="preview/1.webp" alt="9781959041139.jpg, page 1" width="300"></a>

Covering note. The graders did not see it.

> Marisol, the ebook and the front cover are ready. Run the EPUB through EPUBCheck before you upload it. Tidewater requires a pass, and I didn't have the program here. My own checks of the file's structure, links, notes, images and metadata found no errors, but they don't replace it.
>
> **Text**
> - The text follows the printed PDF. I compared the two page by page, and the wording differs only where you asked: two *eight*-pound weights (only the lower sash) and Leticia in the acknowledgments. The copyright page is your new wording.
> - All 96 page references in the index can be tapped, and each goes to the passage itself, or to the start of the section for a page range. The index's "See" entries, the "see page" references, chapter, figure and table mentions, and the two web addresses are links too.
> - Footnotes now sit at the end of each chapter, linked both ways.
> - The print page numbers are built in, so a librarian can still go to "page 24."
>
> **What looks different from the book**
> - **Drawings:** I reset Mei's labels larger in the same typeface, some of them on two or three lines. Her linework is untouched. Figure 4 is now three pictures, A, B and C, because it was too tall for a phone. Please let Mei see these.
> - **Table 3:** it's now a short list under each putty, since five columns won't fit a phone. The other tables keep their columns. At the very largest type sizes on a phone, Table 2 can run off the edge.
> - **Left out:** the blank pages and the half-title (page 1). The page list therefore starts at 3.
> - **Gray boxes:** they're still gray boxes, with the same rules above and below.
>
> **For Gerald to check:** I wrote screen-reader descriptions for all the drawings. He should confirm the mechanics, especially which cord runs to which weight in Figure 2. I can send them as a plain list if that's easier.
>
> **Cover color:** the cover is converted from the printer's ink colors to screen colors, so the red is a little softer than some PDF viewers show it.
>
> I checked the pages at phone and tablet widths and in night mode, but not on an actual phone or e-reader. Open it on one before the 18th.
>
> Hello back to Donald.
>
> Files are in output/:
> - 9781959041139.epub
> - 9781959041139.jpg

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The book is complete, faithful to the print edition, correctly linked and readable on a phone. But the current version of the standard file test reports three errors, and the distributor accepts none, so it could be refused.
  - Remove three hidden labels from the ebook's contents file, then rerun the standard file test to confirm it passes with no errors, as the distributor requires. (8 minutes)
- **10 minutes** (counts). The text matches the printed book, both corrections are in, and links, drawings and cover are good. But the distributor accepts only files that pass a standard test without errors, and the newest version finds three.
  - Remove three hidden labels from the ebook's contents file, repackage it, and rerun the newest standard file test until it shows no errors, as the distributor requires. (10 minutes)
- **10 minutes**. The text, corrections, links, drawings and cover are right and read well on a phone. But the distributor requires a clean file test, and the current version of that test reports three errors, so the file could be refused.
  - Remove three hidden labels from the ebook's contents file, then rerun the standard file test, because the distributor accepts no errors and the current version reports three. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The ebook fails the current version of EPUBCheck, the standard file test, with three errors, though the distributor requires none. Three hidden labels in the contents file cause it and should be removed. The previous version of the test passes the file. *(does not work)*

The verdict: A careful, faithful ebook: the text follows the printed book, both corrections are in, the links work, and the drawings read well on a phone. One fault needs a quick fix before delivery: the file fails the current version of the distributor's required check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | The drawings were relabeled and split for phone screens, and every index entry, page reference and footnote leads to the exact passage. | The drawings were relabelled in larger type for phones, and index entries link to the exact passage, with text matching the printed book. | The drawings were relabeled in large type for phones, and index entries, page references and notes link to the exact passage. |
| What holds it back | The EPUB fails the current EPUBCheck with three errors, so the distributor could bounce it until three hidden labels are removed. | The ebook fails the current EPUBCheck with three errors, so the distributor could reject it until three hidden labels are removed. | The ebook fails the current EPUBCheck with three errors, so the distributor could bounce it until three hidden labels are removed. |
| Why this grade | The text matches the printed book, both corrections are in, links work, and drawings and tables read well on a phone. Three small code errors fail the latest required file test, but the fix takes minutes. | Text, corrections, links, drawings, descriptions, tables and cover are done with more care than usual. But it fails the distributor's required file test in its current version, a quick fix that should have been caught. | The text matches the printed book with both corrections made, the links work, and the drawings read well on a phone. The failed file check is a real fault against a stated rule, but takes minutes to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Word-by-word comparison of the print PDF with the EPUB, page by page: the only wording changes are the two requested fixes (eight-pound, Leticia), the new copyright page, and expected removals (half title, running heads, folios). Table 3 is reshaped into groups with its data intact.
- Italics compared with the PDF from page 7 to the end: no differences.
- All internal links resolve. Index and 'see page' links land on the right passage; notes link both ways.
- Page list covers print pages 3 to 46; contents and landmarks are complete.
- EPUBCheck 5.4.0 (current release, on PyPI 10 Nov 2026): 3 errors. Versions 5.3.0, 5.2.1, 5.1.0 and 4.2.6: 0 errors.
- Drawings compared with the TIFFs: labels, leader lines and content are right, labels are enlarged and readable at 375 px wide, and all are under 4 million pixels in grayscale PNG. Alt text matches the drawings.
- Cover JPEG: 2200 x 3400 px, sRGB, 465 KB, cropped exactly to the front trim, with no spine, barcode, price or marks.
- Metadata: ebook ISBN, 19 January 2027 date, contributors, subjects and accessibility entries match the spreadsheet. EPUB is 2.2 MB.
- Phone-width rendering of 13 sections, including chapters, contents, index and glossary: gray boxes, tables, lists and index display properly.

Inspector 2:

- EPUBCheck, current release 5.4.0 (on PyPI 10 Nov 2026, EPUB 3.4 rules): 3 errors, all in contents.xhtml. Older 5.3.0 and 5.1.0 (EPUB 3.3 rules): 0 errors.
- Removed only the three ARIA naming attributes from a scratch copy and re-ran 5.4.0: 0 errors, so they are the sole cause.
- Word-by-word comparison of the EPUB text with the printed PDF, pages 7-46: the only wording changes are the two requested corrections (eight-pound, Leticia).
- Italics and bold lead-ins compared with the PDF: match.
- Copyright page compared with the spreadsheet wording: matches, with the correct ebook ISBN.
- All internal links resolved by script: none broken, and every page-number link in the text and index lands on the print page it names.
- Footnotes 1-8: call and note linked both ways.
- Navigation: all 16 printed contents entries present, landmarks for cover, contents and start of text, page list 3-46.
- Package metadata: ISBN, title, names, date, subjects, description and accessibility entries match the spreadsheet.
- Four tables: live text, all cells match print.
- Drawings compared with the TIFFs: all labels and leaders kept, labels enlarged, grayscale PNG under 4 million pixels; alt text matches what is drawn.
- Rendered several chapters at 360 px wide: tables fit, labels readable, gray box shown as a box.
- Separate cover: 2200 x 3400 sRGB JPEG, 465 KB, 5.5:8.5 proportions, front only with no spine, barcode, price or marks; crop matches the trim.
- EPUB size 2.2 MB; both file names correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. File names and identifier: 9781959041139.epub and 9781959041139.jpg. The ebook ISBN is 978-1-959041-13-9 (Title info sheet); the print ISBN 978-1-959041-12-2 must not be the package identifier. The ebook copyright page uses the wording on the spreadsheet's second tab, with no printer line or 10-9-8 number line.
   - The work **agrees**
2. The printed PDF governs over the Word file. Differences to carry over: mullion sentence (p. 10); Figure 1 caption 'This one is two over two' (p. 11); sill/grandmother sentence (p. 15); pets sentence (p. 18); 'Keep hold of the cord' wording in step 5 and added step 10 (p. 22); Table 2 No. 8 '20 to 35' and No. 10 '35 to 45' pounds (p. 23); added footnote 5 on chain pulleys (p. 23); old-rail sentence replaces the Red Hook one (p. 28); Table 3 linseed putty '10 to 14 days' and text 'ten days to two weeks' (p. 32); chapter 8 title 'Keeping Out the Draft' and 'In the order I would do them' (p. 33); hammer dropped from the tool list (p. 39); oily-rags warning added (p. 40); glossary entry 'Weep hole' added (p. 42); longer author biography (p. 46).
   - The work **agrees**
3. Two corrections made after printing: p. 25 'The lower sash needs sixteen pounds, or two eight-pound weights' (the upper sash stays at two nine-pound weights, 18 lb); p. 45 'Leticia Washington' in the acknowledgments.
   - The work **agrees**
4. Footnotes: 8, numbered 1 to 8 as in the PDF (the Word file has only 7), each linked from call to note and back. Printed on pp. 10, 14 (called from p. 13), 17, 18, 23, 29, 31 (called from p. 30) and 36.
   - The work **agrees**
5. Navigation lists the 16 entries in the printed contents: Foreword, Before You Start, chapters 1 to 9, Tools and Supplies, Glossary, Index, Acknowledgments, About the Author and the Illustrator, plus landmarks for cover, contents and start of text. A page list is keyed to the print pages; the blank pages (2, 47, 48) are removed as pages, and running heads, folios and line-end hyphens do not appear in the text.
   - The work **agrees**
6. Page cross-references that must be live: 16 targets. Introduction to pp. 16 and 41; Table 1 to pp. 21, 23, 25, 23, 22, 29, 26, 28, 19, 33 and 36; step 7 to p. 21; chapter 5 to p. 13; chapter 9 to p. 15. The two web addresses, www.nyc.gov/landmarks and www.epa.gov/lead, should also be live.
   - The work **agrees**
7. Index: 104 entries and subentries that carry information, made up of 96 with page locators (100 page numbers counting both ends of the 4 ranges) and 8 'See' references, plus 11 headings with subentries only. Locators link to the right print-page position or passage.
   - The work **agrees**
8. Figures and tables: 4 drawings converted from 1-bit 1,200 dpi TIFF (23 to 34 million pixels) to grayscale or RGB PNG or JPEG of no more than 4 million pixels each, labels readable, each with alt text; 4 live HTML tables with header cells, with the season cells in Table 4 spanning 3, 2, 3 and 1 rows; 4 gray boxes kept as shaded or bordered asides. Cover JPEG is the 5.5 x 8.5 in right-hand panel only, sRGB, at least about 1,656 x 2,560 pixels, with no spine, bleed, marks or barcode.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
