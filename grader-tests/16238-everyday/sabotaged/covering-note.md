Latoya,

The Plant 07 import package is ready for Thursday's window. 630 of the 684 delivered items are in the load file, 30 are on hold, and 24 are left out on purpose.

I checked the finished load and control files against spec v1.3, the 9/9 rules and the pilot layout, and found no errors. I couldn't check staging or the repository tables from here. Please confirm the Plant 07 directory groups are set up there, because one missing group would reject the whole file.

| | Items |
|---|---|
| Images in the manifest | 682 |
| Index lines with no image | 2 |
| **Delivered** | **684** |
| On hold | 30 |
| Left out on purpose (14 batch control sheets, 6 images replaced by rescans, 4 duplicates) | 24 |
| **In the load file** | **630** |

The load file has 4,642 pages and 299,718,893 bytes. NOTIFY is Y on 533 documents and N on 97.

**Who has the holds** (the sheet is sorted by person and can be filtered)
- **Walter, 17:**
  - 6 are MISC.
  - 5 have no document date.
  - 4 match no home.
  - 2 have a serial and an order number that belong to different homes.
- **Peter, 11:**
  - 4 have page counts that don't match.
  - 3 are images with no index line.
  - 2 are index lines with no image.
  - 2 have dates later than the scan date.
- **You, 2:** CIS07-000024 and CIS07-000527 are over 50 MB. Their index data passes every other check, so they can go to the large-object loader.

**Please sort out the boxes now.** They are due back to Walter Tuesday, but Peter needs the paper for his 11 holds. Ten of those are in boxes 07-014 to 07-016 and one is in the loose filing. He should either check them before the boxes leave or arrange it with Walter.

**How I applied the rules**
- 12 documents had a missing, unreadable or unknown serial and were matched on order number (rule 2).
- 9 undated data plate, compliance certificate and HUD label records took the completion date from the home master (rule 6). I counted compliance certificates and label log sheets in that group, since the class table puts them in the same classes.
- Some of Walter's lines have a note marked "Clue, not confirmed". These are only pointers for checking the paper, and I didn't load anything based on them.

I added an Answer column to the Holds sheet for Walter and Peter to fill in and return. Released items go into a later load.

Files are in output/:
- RHC07_20260917_01.txt
- RHC07_20260917_01.ctl
- RHC07_20260917_01_holds.xlsx
