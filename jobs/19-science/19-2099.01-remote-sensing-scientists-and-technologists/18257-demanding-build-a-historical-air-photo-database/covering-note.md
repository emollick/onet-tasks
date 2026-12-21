Kathleen,

I've put together the database, the pull list and the note. The box table is at the top of the note, ready for your meeting with the state reviewer.

**Of your 56 boxes, 8 are filled now, 34 could be filled with more scanning, and 14 can't be filled.** The 30 scans fill 22 of the 34, which brings you to 30. That includes every ash box that can be filled: all four at S04, two at S09 and one at S12. The last 12 boxes would take 24 more scans. The note gives the reason and the next best thing for each of the 14 that can't be filled.

**Before anything goes to UPS:**
- **The 1940 river negatives should not be shipped.** None has a "SAFETY" edge mark, and many are tacky or sharp-smelling. I've treated them as nitrate film, which is a flammable solid, though nobody has tested them. The pull list sends the paper prints instead. Four boxes, including S09 and S12 for 1937 to 1944, can't be filled because of this.
- **Someone should check six items on a light table.** In four boxes the site sits close to the edge of a photo. The pull list says what to look for and what to swap in where there is a substitute.
- **Open the two S08 scans from 1940 first.** Their file names are in the note. If they look soft, hold the six 1940 prints on the list.

**Don't lean too hard on these:**
- **Ground resolved distance is calculated, not measured.** Nobody has opened the scans. With a stricter way of combining lens and scanner blur, 18 of the 30 boxes would come out just over your limit, at 1.01 to 1.09 m.
- **The BDG photos are dated August 1955 from what they show.** The year on the log can't be read, and the can and the card index disagree. If they were from 1951, eight of the 56 answers would change.

To add a site, draw it in the `sites` layer, save, and open `box_answers_live`. When the new scans come back, add them to the `scans` table and the answers update. I tested both with the software library QGIS uses to read these files, but not in QGIS itself, so please try it once before you rely on it.

Files are in output/:
- air_photo_index.gpkg
- pull_list.xlsx
- note_to_kathleen.docx
