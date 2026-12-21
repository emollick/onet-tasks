# Build the FSA deadline shopping page

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Online Merchants](../README.md) › everyday assignment for O\*NET task 15727

> **O\*NET task:** Design customer interface of online storefront, using web programming or e-commerce software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and build a working, phone-friendly store page where shoppers can filter FSA-qualifying health products, spot items needing a letter, and add them to the cart. |
|:---|:---|
| Employer (invented) | Bosque Vista Health System, online Home Health Store, Albuquerque, NM |
| To hand over | Working web page (index.html with images folder, zipped) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **55 minutes**, so 94.3% of a person's time is saved (three judges: nothing, nothing, 45 minutes; three more on the confirmed mistakes: 52 minutes, 55 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Stephen Spencer, Director of Digital Retail  
> **To:** Nathan Tran, Online Merchandising  
> **Cc:** Logan Gilbert, Theme Development  
> **Date:** Friday, December 11, 2026, 10:42 a.m.  
> **Subject:** FW: FSA deadline page: copy and product list
>
> Nathan,
>
> Please design and build the page Ms. Boudreaux requests below. I would like the finished page, working, and not a mockup.
>
> Start from the attached theme shell and follow the style guide. The layout between the header and footer is yours to decide. The filters, sorting and cart buttons should all work, on a phone as well as on a desktop.
>
> Please send me one .zip file holding index.html and an images folder. It should open in a browser with a double-click and no internet connection. I need it by noon on Tuesday, December 15. Mr. Gilbert will put it on the live store that afternoon, and it opens to shoppers on Wednesday morning.
>
> Thank you,  
> Stephen Spencer
>
> ---
>
> **From:** Tammy Boudreaux, Member Benefits Marketing  
> **To:** Stephen Spencer  
> **Date:** Friday, December 11, 2026, 9:15 a.m.  
> **Subject:** FSA deadline page: copy and product list
>
> Mr. Spencer,
>
> Every December, shoppers come to the store to spend what is left in their flexible spending accounts. Last year we sent them to All Products, where they had to open each item to learn whether it qualified. Many called us instead, and many left.
>
> This year we would like one page where a shopper can see everything that qualifies, narrow it by need and by price, tell at a glance which items need a provider's letter, and add items to the cart.
>
> Legal and Compliance approved the copy on December 9. This morning's product export is attached, with a rule in its field notes for which items belong on the page. The product images are attached as well.
>
> Respectfully,  
> Tammy Boudreaux
>
> **Attachments:**
>
> - fsa_page_copy_approved.docx
> - fsa_product_export_2026-12-11.xlsx
> - product_images.zip
> - storefront_style_guide_v4.2.pdf
> - theme_shell.html

Files that came with it ([all of them as text](inputs-as-text.md)):

- [fsa\_page\_copy\_approved.docx](inputs/fsa_page_copy_approved.docx) · Word document, 38 KB
- [fsa\_product\_export\_2026-12-11.xlsx](inputs/fsa_product_export_2026-12-11.xlsx) · Excel workbook, 14 KB
- [product\_images.zip](inputs/product_images.zip) · ZIP archive, 250 KB
- [storefront\_style\_guide\_v4.2.pdf](inputs/storefront_style_guide_v4.2.pdf) · PDF, 74 KB
- [theme\_shell.html](inputs/theme_shell.html) · web page, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fsa-deadline-page.zip](output/fsa-deadline-page.zip) · ZIP archive, 210 KB

Covering note. The graders had it too.

> Mr. Spencer,
>
> The FSA deadline page is finished and working: `output/fsa-deadline-page.zip`, with index.html and an images folder inside. Unzip it first, then double-click index.html. It needs no internet connection.
>
> **What is on it**
> - **Items:** 25 items are listed, following the rule in Ms. Boudreaux's field notes. Four are marked "Letter needed." I left out the wrist monitor (archived), the forehead thermometer (draft), and the toothbrush and hand cream (not eligible).
> - **Out of stock:** The shower chair and the cold packs stay at the end in every sort order, with no working button.
> - **Layout:** On a phone, products begin within two screens and the "Filter and sort" button stays in reach. The card steps, letter instructions and questions come after the products.
> - **Theme:** The header, footer, CSS and script are unchanged.
>
> **What I tested**
> - I checked more than 1,500 filter and sort combinations against the export, and all matched.
> - I tested cart buttons, keyboard use and widths from 320 to 1,440 pixels in Chrome only. Please have someone try it on an iPhone and with a screen reader before Wednesday.
>
> **Before it goes live**
> 1. **Prices and stock are from Friday, 7:30 a.m.** They are written into the page, as the style guide requires, so they will not update on their own. "Only 9 left" (TENS unit), "Only 6 left" (glucose kit) and the two out-of-stock items are the likeliest to change. Please have the page checked against a fresh export on Tuesday, and again during the run. If you send me the new export, I can rebuild the page in minutes.
> 2. **Wording for Ms. Hunt to see.** I used the approved copy as written and added very little:
>    - "Close" on the phone filter panel
>    - "Questions" as a visible heading, taken from the copy document's section title
>    - "Cart" beside the phone filter button once something is added
>    - "Showing 0 items" when nothing matches
>    - "Clear" before a filter's name, for screen readers only
>
> **For Mr. Gilbert**
> - Image paths are relative (`images/…`) and may need to point to the store's own files.
> - Product, cart and letter-form links work only on the live store. Please confirm that `/pages/letter-form` exists.
> - Two choices are out of stock: the +2.50 reading glasses and the 2XL knee brace. Their product pages need to show that.
> - The approved copy runs through December 31, so the page should come down after that.
>
> Nathan Tran

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 3 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The page opens offline and shows the right 25 products with correct prices and the approved wording. Filters, sorting and cart buttons worked when tried at phone and desktop sizes, so it can go to the theme developer.
- **Nothing** (counts). The page opens offline and shows the right 25 products with correct prices and the approved wording. Filters, sorting and cart buttons worked when tried, on phone and desktop sizes. It can go to the theme developer as is.
- **Nothing**. All 25 qualifying products appear with the right prices, labels and links. The approved wording is intact, and filters, sorting and cart buttons worked when tried. It fits phone and desktop screens and opens offline.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The page is ready to use: it lists the right 25 products with correct prices, labels and stock notes, and keeps the approved wording. Filters, sorting and cart buttons worked at phone, tablet and desktop sizes, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete working page with the right 25 products, approved wording intact, and filters, sorting and cart buttons that work on phone and desktop. | All 25 qualifying items appear with correct prices, labels and stock, and filters, sorting and cart buttons work on phone and desktop. | All 25 qualifying products appear with correct prices, labels and stock, and the filters, sorting and cart buttons work on phone and desktop. |
| What holds it back | Small design roughness only: long single scroll, "Out of stock" shown twice per card, and a lone product left on the last row. | Small layout roughness only: on phones, active filter chips push the filter button and products further down the page. | The phone page is long, and the opening banner fills most of the first screen before any product appears. |
| Why this grade | It could go live as delivered. Products, prices and legal wording match the files, every control I tried worked, and it handles style guide details on accessibility and sold-out items that most professionals would partly miss. | The page can go live as delivered. It shows the right products, uses the approved wording, leaves the store's template untouched, and handles phones, keyboard use and sold-out items more carefully than most professionals would. | The page could go live as delivered. Products, prices and approved wording match the sources, the controls work at every size tested, and it follows the detailed style guide more closely than most professionals would manage. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The right 25 products, prices, labels and approved wording are there, and filters, sorting and cart buttons work on phone and desktop. The confirmed faults are brief scrolling nuisances or rare screen setups that stop nobody shopping.
- **Nothing** (the middle answer). All 25 products, prices, labels and approved wording match the sources, and filters, sorting and cart buttons work on phone and desktop. The scrolling quirks and sideways-phone layout are small; shoppers can still find and buy everything.
- **45 minutes**. Products, prices, approved wording, sorting and cart buttons are right. But filtering, the page's main purpose, can throw shoppers back to the top banner or hide the results, so it needs a short fix before launch.
  - On desktop, stop the page jumping towards the top when a shopper ticks a filter after scrolling, so the ticked box and the results stay in view. (25 minutes)
  - On phones, scroll to the matching products when the filter panel closes, so new filter tags do not push them off the screen. (10 minutes)
  - Let the whole filter panel scroll on very short or highly magnified screens, so shoppers who zoom in can read each choice. (10 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **52 minutes**
  - Change the desktop scroll step so ticking a filter no longer jumps to the section top, keeping the ticked box in view, then test by mouse and keyboard at several window heights. (25 minutes)
  - When the phone filter panel closes after a change, scroll the page to the filter button and first results, below the new filter tags, then test with many filters on. (15 minutes)
  - Add a style rule for very short screens so the filter panel's heading, choices and footer scroll together as one, then check it at 400% zoom. (12 minutes)
- **55 minutes** (counts)
  - Change the desktop script so ticking a filter no longer jumps the page, keep the filter column and ticked box on screen, then test by mouse and keyboard. (25 minutes)
  - Change what happens when the phone filter panel closes, so the page always scrolls to the filter button and first products below the new tags; test on phone sizes. (15 minutes)
  - Add a style rule for very short screens so the filter panel's heading, choices and footer scroll together, then check it at 400% zoom and on a normal phone. (15 minutes)
- **65 minutes**
  - Change the page script so ticking a desktop filter no longer jumps to the top of the section, and the ticked box stays visible and selected; retest with mouse and keyboard. (30 minutes)
  - Make closing the phone filter panel after a change always scroll to the filter button and first products, below any new filter tags; retest at phone sizes. (15 minutes)
  - Add a layout rule for very short screens so the filter panel's heading, choices and footer all scroll together, then check it at 400% zoom and on a normal phone. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On a desktop, ticking a lower filter after scrolling into the products makes the page jump up, and the box just ticked drops below the screen. Keyboard users lose their place. The active filter should stay in view. *(does not work)*
2. On a phone, closing the filter panel can leave the filter button and every product below the screen, because new filter tags push them down. The shopper sees no results. The page should scroll to them. *(does not work)*
3. At 400% browser zoom, the filter panel's fixed heading and footer leave a strip too thin to show one full choice on a small laptop screen. The style guide requires accessibility at this zoom, so the whole panel should scroll. *(does not work)*

Slips that would do no harm:

1. On phones held sideways (520 to 759 pixels wide), products show in three or four columns. The style guide allows only one or two on phones. Cards stay readable. *(layout or craft)*

The verdict: The page is finished and accurate: the right 25 items, prices, labels, stock notes and approved wording, with working filters, sorting and cart buttons. Its filters need fixing, because using them can push the results or the ticked box off screen, and they fail at high zoom.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | A complete working page with the right 25 items, approved wording, reliable filters and cart, and a clean layout on phone and desktop. | A complete working store page with the right 25 items, approved wording, clear letter labels, and filters, sorting and cart buttons that all work. | A complete working store page with the right 25 items, correct prices and labels, approved wording, and filters, sorting and cart that work. |
| What holds it back | After filtering, the page can jump or leave results below the screen, and the filter panel is cramped at 400% zoom. | Filtering can shift the page so the box just ticked, or on a phone the results, end up off screen. | After filtering, the page can scroll to the wrong place, hiding the ticked box on desktop or the results on a phone. |
| Why this grade | The page works, shows the right products and prices, keeps the approved wording and looks finished. The cover note flags stale stock and wording to clear. The scrolling and extreme-zoom faults are real but quick to fix. | The page works, looks professional, lists the right products and follows nearly all the store's rules. The covering note flags stale stock and untested devices. The scrolling faults annoy but don't stop anyone shopping, and are quickly fixed. | The page works, follows the rules closely and looks ready for shoppers, and the note flags stale stock and untested devices. The scrolling and high-zoom faults are real but small fixes, and most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 25 product cards compared by script with the export (title, size line, image, alt text, link, price, sale price, stock line, FSA label, need, rank, SKU): no differences. The right 25 items are listed.
- Theme CSS, header, footer and script compared with theme\_shell.html: identical. No external URLs, and no hex colours in the page CSS.
- Images compared with product\_images.zip: all 25 are byte-identical.
- Page copy read against the approved document: the wording matches, and the additions are disclosed in the message.
- 11,705 filter and sort combinations run in Chrome: items, order, count text and out-of-stock-last were correct in every one.
- All 18 Add to cart buttons clicked: header count reached 18, the buttons showed 'Added to cart', and the screen-reader message updated.
- Filter chips, Clear all, the nothing-found message and reload with filters on: all worked.
- Phone panel at 375 px: focus moves in when it opens and returns to the button when it closes. Tabbing both ways found no page control hidden under the sticky bar.
- 14 widths from 320 to 1,440 px: no sideways scrolling and no wrapped buttons. The first product is within about two screens on portrait phones.
- Grid columns by width: two at 360 to 519 px, three from 520 px, and four at 740 and 759 px, all inside the phone range.

Inspector 2:

- Product list: 25 Active and Eligible/Letter items expected, 25 present. The 4 exclusions are right. Titles, sizes, prices, sale prices, stock lines, labels, links, images and alt text all match the export; cart SKUs looked right on reading.
- Approved copy compared with the page: all wording is present and unchanged, including page title and description.
- Theme shell diff: header, footer, theme CSS and script unchanged; only the placeholders were replaced. Images are identical to those supplied.
- All 8,192 filter combinations run in Chromium: 0 mismatches. All four sort orders are right, with out-of-stock items last each time.
- Cart buttons: header count, 'Added to cart' state and screen-reader message work. Out-of-stock buttons are disabled.
- Widths 320 to 1440 px: no sideways scrolling, no page text under 16 px, no script errors, product grid columns within the guide.
- Phone filter panel: focus moves in on opening, Escape closes it and focus goes back to the button. The no-results message and clear buttons work.
- High zoom (320x256 and 320x200 CSS px): the filter panel's scrolling area collapses to about 32 px.
- Scroll position after filtering: on desktop and phone the focused control can end up below the visible screen.
- JavaScript off: all products still show in the HTML, with out-of-stock items last.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The page shows 25 of the 29 exported products (Active, and Eligible or Letter). Left out: Wrist Blood Pressure Monitor (Archived), Touch-Free Forehead Thermometer (Draft), Rechargeable Electric Toothbrush (Not eligible), Lavender Hand Cream (Not eligible).
   - The work **agrees**
2. Need filter counts: First aid and sun 4, Checking at home 4, Pain relief 4, Compression and braces 3, Mobility and bath 3, Eye care 3, Breathing and sleep 4.
   - The work **agrees**
3. Price filter counts, by lowest price: Under \$25: 10, \$25 to \$49.99: 8, \$50 to \$99.99: 5, \$100 and over: 2.
   - The work **agrees**
4. FSA status: 21 FSA eligible and 4 Letter needed (Handheld Percussion Massager, Cool Mist Humidifier, HEPA Air Purifier, Light Therapy Lamp).
   - The work **agrees**
5. Out of stock, with no working button and last in every sort order: Instant Cold Packs, Shower Chair with Back and Arms. Low stock notes: Blood Glucose Starter Kit, Only 6 left, TENS Pain Relief Unit, Only 9 left.
   - The work **agrees**
6. Buttons: 5 items have Choose options linking to /products/{handle} (Upper-Arm Blood Pressure Monitor, Knee-High Compression Stockings, Hinged Knee Brace, Wrist Splint, Reading Glasses, 3-Pack); 18 have Add to cart; 2 have neither.
   - The work **agrees**
7. Sale prices (now, was): Family First Aid Kit \$34.95, \$42.95, Fingertip Pulse Oximeter \$29.95, \$36.95, Heating Pad \$32.95, \$39.95, Light Therapy Lamp \$119.00, \$139.00. The only From price is Upper-Arm Blood Pressure Monitor, From \$64.95.
   - The work **agrees**
8. The Featured order starts Upper-Arm Blood Pressure Monitor, Reading Glasses, 3-Pack, Family First Aid Kit, Knee-High Compression Stockings, and ends with Shower Chair with Back and Arms, Instant Cold Packs because sold-out items go last.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
