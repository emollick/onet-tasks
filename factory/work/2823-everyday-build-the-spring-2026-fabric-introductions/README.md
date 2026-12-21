# Build the Spring 2026 fabric introductions booklet: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/43-office-support/43-9031.00-desktop-publishers/2823-everyday-build-the-spring-2026-fabric-introductions/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/43-office-support/43-9031.00-desktop-publishers/2823-everyday-build-the-spring-2026-fabric-introductions/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [BST\_SP26\_Intros\_press.pdf](output/BST_SP26_Intros_press.pdf) · PDF, 1.9 MB
- [BST\_SP26\_Intros\_working.zip](output/BST_SP26_Intros_working.zip) · ZIP archive, 2.3 MB

## The covering note the AI wrote with it

Mei, the Spring 2026 booklet is done: the press PDF and the zipped working file. All 8 pages follow Joseph's spec, with six patterns and 27 colors. Night Market is out, Adaeze's rescan is in, and no dollar prices print.

I set Nicole's copy as written and checked the PDF's text against it. Only the typing was cleaned up, per Joseph's spec (curly quotes, dashes, fractions, single spaces).

**Copy queries (nothing changed)**

The numbers in the copy that Alan's sheet covers all match it. I have two wording questions for Nicole. **The first needs a yes or no from her before the file goes to the printer Friday morning.**
1. **Page 6, Bodega Check (answer needed before Friday's send):** the copy says "It can be cleaned with bleach." The spec table and the back page say a 1:10 bleach solution, and Ferry Slip's copy says "a bleach solution." Someone could read page 6 as straight bleach. Is the wording OK as it stands? If I don't hear, page 6 prints as written. If she wants it changed, send me her wording and I'll make a new press PDF.
2. **Cover and page 3 (optional):** the cover calls the Herring Street inspiration "a tweed jacket." Page 3 calls it "menswear herringbone" and "the suit fabric." Are those meant to be the same jacket?

**For the printer**
- The pages are single, with crop marks and 0.125 in bleed, and all fonts are embedded.
- Type and art are CMYK, and black text is black only. Scans are at actual size and full resolution, in RGB as Joseph specified.

**The working file**
- **Program:** it's a LibreOffice Writer file. LibreOffice is free, so anyone there can open it. Please don't open it in Word, which can move the frames.
- **Setup:** frames sit at Joseph's measurements and the styles have his names. Unzip everything and install the four fonts before opening it. I tested the unzipped copy, including saving it again, and the pages came out identical.
- **Making a press PDF for fall:** LibreOffice exports RGB only, so a small script in the zip converts the type to CMYK. The README has the steps. Don't send a plain export to the printer.
- **Logo and symbols:** I re-saved the supplied PDFs because they came out blank on export. The drawings and colors are unchanged. Use the copies in the Links folder for fall.
- **New cover art for fall:** the cover in Links is the Spring 2026 one. A new cover PDF can come out blank the same way, so run it through `prepare_art.py` in the zip before placing it. The same goes for any new logo or symbol. The README has the steps. I tested it with stand-in covers, through to the press PDF.

Files are in output/:
- BST_SP26_Intros_press.pdf
- BST_SP26_Intros_working.zip
