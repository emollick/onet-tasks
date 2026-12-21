Tammy, the new search index, the A–Z page and the two-page note are ready.

**Please put `search-index.js` up today instead of waiting for the 20th.** The index on the site now has the full text of all six password-protected price sheets in it. If a customer types "c7" in the search box, the first result is "Tower Grove Mechanical 0.47 pricing." The new file has no net prices in it and doesn't mention Tower Grove.

I ran the past year's searches through both indexes:

| | Old index | New index |
|---|---|---|
| Right page first, names and problems | 48% | 100% |
| Right page first, part numbers | 2% | 100% |
| Right page first, 60 new searches I wrote afterward | 23 of 60 | 50 of 60 |

The 100% is flattering, because I decided which page was right for each search and adjusted the index until they all came up. The last row is the fairer test. It shows the first try, and I've since fixed most of the misses.

**What you and Margaret need to act on** (details are in the note):
- **Recall:** the site still redirects the old page for the recalled M750-24 low water cut-off to the new one for sale. The maker won't refund anyone who buys one. Search and the A–Z page now go to the recall notice, but the redirect has to be changed on the site.
- **Two wrong replacements in Kathleen's file:** the 120 volt M61 points to a 24 volt cut-off, and the propane N200-LP points to a natural gas valve. I used the right parts in the index. She should confirm, since she reorders from that file.
- **Other private material on the site:** the 2024 dealer net price book has no password on it. Nine product pages also show our cost and floor price in the page source.
- **Tower Grove's price sheet:** Chidi asked for it in search. I left it out because the title alone gives away the deal, so that's Margaret's call.

`search-index.js` is 106,540 bytes, under Jean's 150,000 limit, and works with `site-search.js` and `search.html` unchanged. The A–Z page has a find box and prints cleanly. I checked both in Chrome at desktop and phone width, but not on the kiosk tablet, so try a few searches there the morning after it updates.

Files are in output/:
- search-index.js
- a-z.html
- search-note.docx
