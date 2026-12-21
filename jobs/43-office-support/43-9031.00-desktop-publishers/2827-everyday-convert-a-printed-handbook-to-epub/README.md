# Convert a printed handbook to EPUB

[All jobs](../../../README.md) › [Office support](../../README.md) › [Desktop Publishers](../README.md) › everyday assignment for O\*NET task 2827

> **O\*NET task:** Convert various types of files for printing or for the Internet, using computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a 48-page printed window-repair handbook into a reflowable, linked EPUB 3 for library and retail sale, with the front cover as a separate JPEG. |
|:---|:---|
| Employer (invented) | Pell Street Composition, a small typesetting and ebook conversion house, New York, NY (client: Areaway Press, Brooklyn) |
| To hand over | EPUB 3 ebook file and front cover JPEG |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: 10 minutes, 10 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [9781959041139.epub](output/9781959041139.epub) · EPUB file, 1.8 MB
- [9781959041139.jpg](output/9781959041139.jpg) · picture, 416 KB

9781959041139.jpg:

<a href="preview/1.webp"><img src="preview/1.webp" alt="9781959041139.jpg, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Marisol,
>
> The ebook and the front cover are ready. **One job is left before the 18th:** your distributor requires a clean EPUBCheck report, and I don't have that program here. I ran my own checks on the file structure, links, notes and page list, and found no errors. The official check still has to be run before you upload.
>
> **Your fixes**
> - The lower sash now takes two eight-pound weights.
> - It's Leticia in the acknowledgments.
> - Everywhere else the wording follows the printed book. I compared the two word for word, and about 20 of Gerald's proof changes weren't in the Word file.
>
> **How it works**
> - Each index number opens the passage it refers to, not just the top of that page.
> - The "see page" mentions, chapter, figure and table mentions, and notes are all linked. Each note has a link back to the text.
> - I checked the layout at phone and tablet sizes, in night mode and with enlarged type, using a web browser. Please also try it on a real phone.
> - The gray boxes are still gray boxes, including in night mode.
> - On a phone, each row of the five-column putty table becomes a short labeled entry.
>
> **For Mei and Gerald to look at**
> - **Labels:** I reset them about one and a half times larger in the same typeface. Mei's line work is unchanged.
> - **Figure 4:** it now appears as three separate pictures, A, B and C, so each fills the screen.
> - **Screen-reader descriptions:** these are new text, so Gerald should check them. They don't show on the page. You can hear them with VoiceOver or TalkBack.
>
> **Choices I made**
> - I dropped the half-title page and the blanks, so the page list runs from 3 to 46.
> - "Start of text" opens at "Before You Start," since that explains how to use the book.
> - The glossary terms sit on their own lines, without the periods.
> - The cover colors are converted from the printer's CMYK, so have a quick look on your screen.
> - The two web addresses, for the Landmarks Commission and the EPA, are now live links. I was offline and couldn't test them, so please tap each one.
>
> Hello back to Donald!
>
> Files are in output/:
> - 9781959041139.epub
> - 9781959041139.jpg

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 10 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The text, corrections, links, drawings, descriptions and cover are sound. But the distributor only accepts files that pass its standard check without errors, and this one fails on small hidden coding slips that are quickly fixed.
  - Give the title page its own internal name in the ebook's package file, in both places it appears, then rerun the distributor's file check. (5 minutes)
  - Remove the screen-reader label attributes from the contents, page list and landmarks menus, so the newest version of the file check also passes. (5 minutes)
- **10 minutes** (counts). The text, both corrections, links, drawings, descriptions and cover are all sound. But the ebook fails the file test the distributor insists on, so it could be refused until a few small hidden code errors are fixed.
  - Give the book title and the title page different internal names in the ebook's package file, then repack it and rerun the distributor's required file test. (6 minutes)
  - Remove the screen-reader label attributes from the contents, page list and landmarks menus, which the newest version of the file test rejects. (4 minutes)
- **12 minutes**. The text matches the printed book, both corrections are in, links work, and the drawings and cover are good. But the distributor requires an error-free file check, and this file fails it until small hidden code faults are fixed.
  - Give the two items that share the internal name "title" in the ebook's package file different names, then repackage it and confirm it passes the distributor's required file check. (8 minutes)
  - Remove the screen-reader label attributes from the contents, page list and landmarks menus, so the newest version of the file check also passes. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The ebook fails EPUBCheck, the standard file test the distributor requires it to pass with no errors. Its package file gives the same internal name, "title", to two different items. Each needs its own name, or the file can be refused. *(does not work)*
2. The contents, page list and landmarks menus carry screen-reader label attributes that the current EPUBCheck, 5.4.0, rejects as three more errors. Version 5.3.0 accepts them. They should be removed so the file passes whichever version the distributor runs. *(does not work)*

The verdict: The text, corrections, drawings, tables, links, index and cover are carefully done and match the printed book. But the ebook file fails the validation test the distributor requires, so it needs a small technical repair before it is sent.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | worse | worse | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The text matches the printed book with both corrections made, and the drawings were rebuilt with large labels that read easily on a phone. | The text follows the printed book, both corrections are made, index links land on the exact passage, and drawing labels are enlarged for phones. | The text matches the printed book with both corrections made, and the drawings are relabeled in large type that reads easily on a phone. |
| What holds it back | The ebook fails EPUBCheck, the one test the distributor says it must pass, because two items share the same internal name. | The ebook fails EPUBCheck, the one test the distributor says it must pass, because of a duplicate internal name and rejected menu labels. | The ebook fails EPUBCheck because two items share one internal name, so the distributor can refuse it as delivered. |
| Why this grade | The reading experience, links, drawings and cover are excellent. But the distributor requires a clean EPUBCheck and this file fails it, so it could be refused. The repair takes minutes, but the publisher would have to send it back. | The book is beautifully made and reads well on a phone, but the file fails the distributor's required check. It could be refused at upload, so it must go back for a small fix. | The book is beautifully made, with working links, readable drawings and a clean cover. But the distributor requires a file test with no errors, and this fails it. The fix is small, yet the file must go back first. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The text, corrections, links, drawings, tables and cover are all sound. But the distributor only accepts ebooks that pass a set technical check, and this one fails it over one small, quickly fixed label.
  - Rename the internal label "title" that is used twice in the ebook's package file, repack the ebook, and run the distributor's required EPUBCheck test to confirm it passes. (10 minutes)
- **10 minutes** (counts). The text, corrections, links, drawings, tables and cover are sound and ready for readers. But the distributor only accepts files that pass its validation test, and this one fails over a small hidden labeling error.
  - Rename the internal label used twice in the ebook's package file, then run the distributor's required validation test and clear anything else it reports until it passes. (10 minutes)
- **15 minutes**. The text, corrections, links, drawings, tables and cover are all in good order. But the distributor only accepts ebooks that pass its validation test, and this file fails on small technical errors that are quick to fix.
  - Rename the internal label used twice in the ebook's package file, run the distributor's EPUBCheck test, and clear anything else it flags until the report is clean. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The ebook fails EPUBCheck, the validation test the distributor requires, because one internal label ("title") is used twice in its package file. The message says the official check was not run, but also that its own checks found no errors. Renaming one label fixes it. *(does not work)*

The verdict: A careful, readable ebook: the text matches the printed book with both corrections made, and the index, notes, drawings and cover are well handled. But one duplicated internal label makes it fail the distributor's required check, so it needs a small fix before upload.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | about the same |
| Judgment | about the same | worse | about the same |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Index entries open the exact passage, and the drawings were relabeled in larger type, so the book reads comfortably on a phone. | The text follows the printed book exactly, with both fixes made, redrawn readable labels, and index entries that open the exact passage. | Index numbers open the exact passage, the text follows the printed book, and the drawings have larger labels and careful screen-reader descriptions. |
| What holds it back | The ebook fails the distributor's required validation check because of a duplicated internal label, and that check was left for the client to run. | The ebook fails the validation check the distributor requires, and the publisher was left to run that check herself. | The ebook fails the validation test the distributor requires, and that test was left for the client to run. |
| Why this grade | The text, links, drawings, descriptions and cover are done with more care than usual. The file would bounce at the distributor as delivered, but the message warns the check is outstanding, and the fix takes minutes. | The book reads beautifully on a phone and everything requested is there. But the distributor would reject the file as delivered. The fix is tiny and the missing check was disclosed, yet professionals routinely validate before delivery. | The book is carefully made and the cover is right, but the distributor would reject the file as delivered. The fix takes a minute and the message warns the check wasn't run, yet most professionals would have run it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran EPUBCheck 5.1.0 on the submitted EPUB: 0 fatals, 2 errors, both 'Duplicate "title"' in package.opf. After renaming that one manifest id in a copy, EPUBCheck reported no errors or warnings.
- Compared every word of the EPUB with printed pages 3-46 by script. The only wording changes are the two requested fixes, the new copyright page, the glossary term periods, and the panel headings moved out of Figure 4 into text.
- Checked the two fixes: the lower sash now takes two eight-pound weights, and the acknowledgments say Leticia. Both are right.
- Compared italics page by page with the print PDF: they match.
- Checked all internal links by script and by reading: none are broken, and every index number and 'page N' link lands on content from the right printed page.
- Checked the notes: all eight link from call to note and back.
- Checked the page list: 3 to 46 is complete, and the page markers fall where the printed pages turn.
- Compared the metadata and copyright page with the spreadsheet: ISBNs, date, names, subjects, keywords, description and wording match.
- Compared the redrawn figures with Mei's TIFFs: every label is present, each pointer goes to the right part, and labels are about 1.5 times larger at phone width. The alt text matches the drawings.
- Checked the images: PNG or JPEG, RGB or grayscale, all under 4 million pixels, and the EPUB is under 20 MB.
- Checked the cover JPEG: 2200 x 3400, sRGB profile, 426 KB, 5.5:8.5 proportions, front only, with no spine, barcode, price or printer's marks.
- Rendered every page at phone and tablet widths: no sideways overflow, and in the chapters and tables I viewed the gray boxes still look like boxes and the tables are readable.

Inspector 2:

- EPUBCheck 5.1.0 on the submitted EPUB: FAILS with 2 errors, both RSC-005 'Duplicate "title"' in package.opf
- Same EPUB with one manifest id and its spine idref renamed: EPUBCheck passes with 0 errors and 0 warnings
- Word-by-word comparison of the ebook text with the printed PDF: matches, apart from the two requested fixes, moved notes and the Figure 4 panel headings
- Requested fixes: 'two eight-pound weights' and 'Leticia Washington' are both in place
- Ebook copyright page against the spreadsheet wording: matches
- Package metadata against the spreadsheet (ISBN, date, subjects, contributors, description): matches
- All internal links resolve, and every index and 'page N' link lands on the right printed page or passage
- Notes 1 to 8 are linked both ways
- Page list runs 3 to 46, and landmarks for cover, contents and start of text are present
- All four drawings compared with the TIFFs: labels are complete and larger, the line work matches, and the alt text describes them correctly
- Rendered at 375 px phone width: no overflow, gray boxes intact, tables and figures readable
- Cover JPEG: 2200 x 3400 px, RGB, 5.5:8.5 proportions, front only, with no spine, barcode, price or printer's marks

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/2827-convert-a-printed-handbook-to-epub/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/2827-convert-october-bill-insert-for-press-and/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
