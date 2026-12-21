Mr. Spencer,

The FSA deadline page is finished and working: `output/fsa-deadline-page.zip`, with index.html and an images folder inside. Unzip it first, then double-click index.html. It needs no internet connection.

**What is on it**
- **Items:** 25 items are listed, following the rule in Ms. Boudreaux's field notes. Four are marked "Letter needed." I left out the wrist monitor (archived), the forehead thermometer (draft), and the toothbrush and hand cream (not eligible).
- **Out of stock:** The shower chair and the cold packs stay at the end in every sort order, with no working button.
- **Layout:** On a phone, products begin within two screens and the "Filter and sort" button stays in reach. The card steps, letter instructions and questions come after the products.
- **Theme:** The header, footer, CSS and script are unchanged.

**What I tested**
- I checked more than 1,500 filter and sort combinations against the export, and all matched.
- I tested cart buttons, keyboard use and widths from 320 to 1,440 pixels in Chrome only. Please have someone try it on an iPhone and with a screen reader before Wednesday.

**Before it goes live**
1. **Prices and stock are from Friday, 7:30 a.m.** They are written into the page, as the style guide requires, so they will not update on their own. "Only 9 left" (TENS unit), "Only 6 left" (glucose kit) and the two out-of-stock items are the likeliest to change. Please have the page checked against a fresh export on Tuesday, and again during the run. If you send me the new export, I can rebuild the page in minutes.
2. **Wording for Ms. Hunt to see.** I used the approved copy as written and added very little:
   - "Close" on the phone filter panel
   - "Questions" as a visible heading, taken from the copy document's section title
   - "Cart" beside the phone filter button once something is added
   - "Showing 0 items" when nothing matches
   - "Clear" before a filter's name, for screen readers only

**For Mr. Gilbert**
- Image paths are relative (`images/…`) and may need to point to the store's own files.
- Product, cart and letter-form links work only on the live store. Please confirm that `/pages/letter-form` exists.
- Two choices are out of stock: the +2.50 reading glasses and the 2XL knee brace. Their product pages need to show that.
- The approved copy runs through December 31, so the page should come down after that.

Nathan Tran
