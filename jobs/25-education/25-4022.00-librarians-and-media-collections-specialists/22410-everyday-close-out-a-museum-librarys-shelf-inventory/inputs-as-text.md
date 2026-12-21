# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTLC\_inventory\_closeout\_MS-14.pdf

[Open the file](inputs/CTLC_inventory_closeout_MS-14.pdf) · PDF, 37 KB

```
--- page 1 of 2 ---
Closing out a member inventory
Cross Timbers Library Cooperative, Member Services. Sheet MS-14, revised September 2026. Dates in all files are YYYY-MM-DD.
1. Codes
Column
Values
status
AVAIL, OUT, MISSING, LOST, REPAIR, DISPLAY
location
GEN general stacks, OVR oversize, REF reference, DVD, CASE locked case
item_type
BOOK, REFBK (everything in REF), DVD, RARE
borrower
Card number. S- staff, D- docent, M- member
checkouts
Lifetime loans. Renewals are not counted
last_inventory
Latest date the piece was seen: scanned, noted by hand, or lent or returned at the desk
2. Status after the count
Status before
What the count shows
Record becomes
AVAIL
Seen
AVAIL
AVAIL
Not seen and not on loan or elsewhere in the notes
MISSING. Note "Not found inv 2026-12"
OUT
On the shelf, with no desk line for it
AVAIL. Checked in on the date found, due date and
borrower cleared
OUT
Not seen
OUT. If 180 days or more past due on the last day of the
count, LOST with note "Long overdue inv 2026-12". Keep
the due date and borrower for billing
MISSING
Not seen, and already not found at the previous
inventory
LOST. Note "Not found inv 2026-12"
MISSING
Not seen, reported missing since the previous
inventory
MISSING. Note "Not found inv 2026-12"
MISSING, LOST
Seen
AVAIL. Note "Found inv 2026-12"
LOST
Not seen
No change
DISPLAY, REPAIR
On the shelf
AVAIL
DISPLAY, REPAIR
Not on the shelf
No change
Any
Scanned at MEND (pulled for mending)
REPAIR
Any
Scanned at CART (returned, waiting to be shelved)
AVAIL
Any
Seen in an exhibit
DISPLAY
• Notes are added after whatever is already in item_note, with a semicolon between. Nothing is deleted.
• Locations that were not counted are left as they are.
3. Desk sheets from a freeze
Loan period
Days
DVD, any borrower
7
Staff
84
Docent
28
Member
14
• Post desk lines in date order, on top of the count. A loan sets status, borrower, last_checkout and due_date and adds one to
checkouts. A return sets AVAIL and last_checkin and clears due_date and borrower.
• A renewal runs from the day it was made and changes the due date only. A phone renewal does not count as seeing the book.
• A due date that lands on a closed day moves to the next open day. Deep Fork is open Tuesday to Saturday and is closed
December 20, 2026 to January 4, 2027.

--- page 2 of 2 ---
4. Catalog corrections
• The bib record governs the call number. Use the local number (090 or 099) if the bib has one, otherwise the 050. In the item row
it is $a, a space, then $b.
• If the spine label disagrees with the bib, the label is redone. The record stays.
• The sticker on the piece decides its location, and the volume wording on the piece decides vol.
• Titles, names and dates are corrected from the piece in hand. A date is corrected in both 008 and 264. Carry corrected titles,
names and dates into every item row on that bib.
• Replacement barcode: change the barcode in the existing row and note "Was" with the old 14 digits.
• Copy not on file: add a row at the foot of the file on the same bib, with the next copy number, the same location, type and price
as the existing copy, AVAIL, no checkouts, and created set to the day it was seen.
5. Files for loading
• Items: Excel, first sheet named items, every item in the library, same columns in the same order as the export, barcodes as text.
Any other sheets are ignored by the loader.
• Bibs: MarcEdit text (.mrk, UTF-8), changed records only, each one complete. They overlay on the 001.
```

## bibs\_export\_2026-12-04.mrk

[Open the file](inputs/bibs_export_2026-12-04.mrk) · MRK file, 108 KB

```
=LDR  00000cam\a2200000\a\4500
=001  CT0010414
=008  090115s1986\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aG1366$b.M67 1986
=100  1\$aMorris, John W.
=245  10$aHistorical atlas of Oklahoma /$cby John W. Morris.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1986.
=650  \0$aOklahoma$vMaps.

=LDR  00000cam\a2200000\a\4500
=001  CT0010415
=008  090316s1957\\\\mau\\\\\\\\\\\001\0\eng\d
=050  \4$aF391$b.L43 1957
=100  1\$aLea, Tom.
=245  14$aThe King Ranch /$cby Tom Lea.
=264  \1$aBoston :$bLittle, Brown,$c1957.
=650  \0$aRanch life$zTexas.

=LDR  00000cam\a2200000\a\4500
=001  CT0010418
=008  090316s1967\\\\wyu\\\\\\\\\\\001\0\eng\d
=050  \4$aGV1834.5$b.H36 1967
=100  1\$aHanesworth, Robert D.
=245  10$aDaddy of 'em all :$bthe story of Cheyenne Frontier Days /$cby Robert D. Hanesworth.
=264  \1$aCheyenne, Wyo. :$bFlintlock Publishing,$c1967.
=650  \0$aRodeos$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010422
=008  090316s1996\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF592$b.A43 1996
=100  1\$aAmbrose, Stephen E.
=245  10$aUndaunted courage :$bMeriwether Lewis, Thomas Jefferson, and the opening of the American West /$cby Stephen E. Ambrose.
=264  \1$aNew York :$bSimon and Schuster,$c1996.
=650  \0$aWest (U.S.)$xDiscovery and exploration.

=LDR  00000cam\a2200000\a\4500
=001  CT0010426
=008  090316s1993\\\\utu\\\\\\\\\\\001\0\eng\d
=050  \4$aGT605$b.B43 1993
=100  1\$aBeard, Tyler.
=245  10$a100 years of western wear /$cby Tyler Beard.
=264  \1$aSalt Lake City :$bGibbs Smith,$c1993.
=650  \0$aClothing and dress$zWest (U.S.).

=LDR  00000cgm\a2200000\a\4500
=001  CT0010427
=008  090316s2001\\\\cau123\\\\\\\\\\\\vleng\d
=099  \\$aDVD 009
=245  04$aThe man who shot Liberty Valance$h[videorecording].
=264  \1$aHollywood, Calif. :$bParamount Pictures,$c2001.
=650  \0$aWestern films.

=LDR  00000cam\a2200000\a\4500
=001  CT0010429
=008  090316s1951\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE78.O45$bW75 1951
=100  1\$aWright, Muriel H.
=245  12$aA guide to the Indian tribes of Oklahoma /$cby Muriel H. Wright.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1951.
=650  \0$aIndians of North America$zOklahoma$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010433
=008  090316s1997\\\\ctu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.A53 1997
=100  1\$aAnderson, Nancy K.
=245  10$aThomas Moran /$cby Nancy K. Anderson.
=264  \1$aNew Haven :$bYale University Press,$c1997.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010434
=008  090316s1970\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.A7$bT74 1970
=100  1\$aTrenholm, Virginia Cole.
=245  14$aThe Arapahoes, our people /$cby Virginia Cole Trenholm.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1970.
=650  \0$aArapaho Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010437
=008  090316s1976\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.A6$bG3248 1976
=090  \\$aE99.A6$bD43 1976
=100  1\$aDebo, Angie.
=245  10$aGeronimo :$bthe man, his time, his place /$cby Angie Debo.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1976.
=650  \0$aApache Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010439
=008  090316s1955\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.A23 1955
=100  1\$aAbbott, E. C.
=245  10$aWe pointed them north :$brecollections of a cowpuncher /$cby E. C. Abbott.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1955.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010443
=008  090316s1995\\\\ksu\\\\\\\\\\\001\0\eng\d
=050  \4$aE97.5$b.A33 1995
=100  1\$aAdams, David Wallace.
=245  10$aEducation for extinction :$bAmerican Indians and the boarding school experience, 1875-1928 /$cby David Wallace Adams.
=264  \1$aLawrence :$bUniversity Press of Kansas,$c1995.
=650  \0$aIndians of North America$xEducation$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010444
=008  090316s1982\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF700$b.S33 1982
=100  1\$aScales, James R.
=245  10$aOklahoma politics :$ba history /$cby James R. Scales.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1982.
=650  \0$aOklahoma$xHistory$y20th century.

=LDR  00000cam\a2200000\a\4500
=001  CT0010445
=008  090316s1973\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aPN2287$b.K48 1973
=100  1\$aKetchum, Richard M.
=245  10$aWill Rogers :$bhis life and times /$cby Richard M. Ketchum.
=264  \1$aNew York :$bAmerican Heritage,$c1973.
=650  \0$aMotion picture actors and actresses$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010446
=008  090316s1996\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aNB237$b.G74 1996
=100  1\$aGreenbaum, Michael D.
=245  10$aIcons of the West :$bFrederic Remington's sculpture /$cby Michael D. Greenbaum.
=264  \1$aOgdensburg, N.Y. :$bFrederic Remington Art Museum,$c1996.
=650  \0$aSculptors$zUnited States.

=LDR  00000cam\a2200000\a\4500
=001  CT0010447
=008  090316s1993\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.D1$bU85 1993
=100  1\$aUtley, Robert M.
=245  14$aThe lance and the shield :$bthe life and times of Sitting Bull /$cby Robert M. Utley.
=264  \1$aNew York :$bHenry Holt,$c1993.
=650  \0$aDakota Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010448
=008  090316s1941\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C9$bD43 1941
=100  1\$aDebo, Angie.
=245  14$aThe road to disappearance /$cby Angie Debo.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1941.
=650  \0$aCreek Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010450
=008  090316s1966\\\\ctu\\\\\\\\\\\001\0\eng\d
=050  \4$aF786$b.L36 1966
=100  1\$aLamar, Howard R.
=245  14$aThe far Southwest, 1846-1912 :$ba territorial history /$cby Howard R. Lamar.
=264  \1$aNew Haven :$bYale University Press,$c1966.
=650  \0$aSouthwest, New$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010454
=008  090316s1982\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aE78.G73$bL69 1982
=100  1\$aLowie, Robert H.
=245  10$aIndians of the Plains /$cby Robert H. Lowie.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1982.
=650  \0$aIndians of North America$zGreat Plains.

=LDR  00000cam\a2200000\a\4500
=001  CT0010458
=008  090316s1968\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF685$b.D95 1968
=100  1\$aDykstra, Robert R.
=245  14$aThe cattle towns /$cby Robert R. Dykstra.
=264  \1$aNew York :$bKnopf,$c1968.
=650  \0$aKansas$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010461
=008  090316s1961\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF786$b.H65 1961
=100  1\$aHollon, W. Eugene.
=245  14$aThe Southwest, old and new /$cby W. Eugene Hollon.
=264  \1$aNew York :$bKnopf,$c1961.
=650  \0$aSouthwest, New$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010463
=008  090316s1974\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aNB237$b.B76 1974
=100  1\$aBroder, Patricia Janis.
=245  10$aBronzes of the American West /$cby Patricia Janis Broder.
=264  \1$aNew York :$bAbrams,$c1974.
=650  \0$aSculptors$zUnited States.

=LDR  00000cam\a2200000\a\4500
=001  CT0010464
=008  090316s1975\\\\cau\\\\\\\\\\\001\0\eng\d
=050  \4$aPN1995.9.W4$bW75 1975
=100  1\$aWright, Will.
=245  10$aSixguns & society :$ba structural study of the Western /$cby Will Wright.
=264  \1$aBerkeley :$bUniversity of California Press,$c1975.
=650  \0$aWestern films$xHistory and criticism.

=LDR  00000cam\a2200000\a\4500
=001  CT0010465
=008  090316s1981\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aHQ1438.W45$bS77 1981
=100  1\$aStratton, Joanna L.
=245  10$aPioneer women :$bvoices from the Kansas frontier /$cby Joanna L. Stratton.
=264  \1$aNew York :$bSimon and Schuster,$c1981.
=650  \0$aWomen pioneers$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010467
=008  090316s1922\\\\mtu\\\\\\\\\\\001\0\eng\d
=050  \4$aSF309$b.M55 1922
=245  00$aMiles City Saddlery Co. catalog no. 22.
=264  \1$aMiles City, Mont. :$bMiles City Saddlery Co.,$c1922.
=650  \0$aWestern riding.

=LDR  00000cam\a2200000\a\4500
=001  CT0010470
=008  090316s1978\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.S559 1978
=100  1\$aShirley, Glenn.
=245  10$aWest of Hell's Fringe :$bcrime, criminals, and the federal peace officer in Oklahoma Territory, 1889-1907 /$cby Glenn Shirley.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1978.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010474
=008  090316s1974\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.P3$bH93 1974
=100  1\$aHyde, George E.
=245  14$aThe Pawnee Indians /$cby George E. Hyde.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1974.
=650  \0$aPawnee Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010477
=008  090316s1980\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF698$b.H65 1980
=100  1\$aHoig, Stan.
=245  10$aDavid L. Payne :$bthe Oklahoma boomer /$cby Stan Hoig.
=264  \1$aOklahoma City :$bWestern Heritage Books,$c1980.
=650  \0$aOklahoma$xHistory$yLand Rush, 1889.

=LDR  00000cam\a2200000\a\4500
=001  CT0010478
=008  090316s1955\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE83.876$b.S74 1955
=100  1\$aStewart, Edgar I.
=245  10$aCuster's luck /$cby Edgar I. Stewart.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1955.
=650  \0$aLittle Bighorn, Battle of the, Mont., 1876.

=LDR  00000cam\a2200000\a\4500
=001  CT0010482
=008  090316s1968\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.S555 1968
=100  1\$aShirley, Glenn.
=245  10$aLaw west of Fort Smith :$ba history of frontier justice in the Indian Territory, 1834-1896 /$cby Glenn Shirley.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1968.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010484
=008  090316s1969\\\\inu\\\\\\\\\\\001\0\eng\d
=050  \4$aPN1995.9.W4$bK58 1969
=100  1\$aKitses, Jim.
=245  10$aHorizons west /$cby Jim Kitses.
=264  \1$aBloomington :$bIndiana University Press,$c1969.
=650  \0$aWestern films$xHistory and criticism.

=LDR  00000cam\a2200000\a\4500
=001  CT0010486
=008  090316s1993\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aPN2287$b.Y34 1993
=100  1\$aYagoda, Ben.
=245  10$aWill Rogers :$ba biography /$cby Ben Yagoda.
=264  \1$aNew York :$bKnopf,$c1993.
=650  \0$aMotion picture actors and actresses$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010487
=008  090316s1841\\\\enk\\\\\\\\\\\001\0\eng\d
=050  \4$aE77$b.C38 1841
=100  1\$aCatlin, George.
=245  10$aLetters and notes on the manners, customs, and condition of the North American Indians /$cby George Catlin.
=264  \1$aLondon :$bThe author,$c1841.
=650  \0$aIndians of North America$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010490
=008  090316s1992\\\\miu\\\\\\\\\\\001\0\eng\d
=050  \4$aE98.A7$bP46 1992
=100  1\$aPenney, David W.
=245  10$aArt of the American Indian frontier :$bthe Chandler-Pohrt collection /$cby David W. Penney.
=264  \1$aDetroit :$bDetroit Institute of Arts,$c1992.
=650  \0$aIndian art$zNorth America.

=LDR  00000cam\a2200000\a\4500
=001  CT0010494
=008  090316s1994\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF694$b.B357 1994
=100  1\$aBaird, W. David.
=245  14$aThe story of Oklahoma /$cby W. David Baird.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1994.
=650  \0$aOklahoma$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010497
=008  090316s1981\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.D37 1981
=100  1\$aDary, Davis.
=245  10$aCowboy culture :$ba saga of five centuries /$cby David Dary.
=264  \1$aNew York :$bKnopf,$c1981.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010498
=008  090316s1956\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C53$bG75 1956
=100  1\$aGrinnell, George Bird.
=245  14$aThe fighting Cheyennes /$cby George Bird Grinnell.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1956.
=650  \0$aCheyenne Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010502
=008  090316s1982\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.J67 1982
=100  1\$aJordan, Teresa.
=245  10$aCowgirls :$bwomen of the American West /$cby Teresa Jordan.
=264  \1$aNew York :$bAnchor Press,$c1982.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010505
=008  090316s1990\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE98.B3$bP67 1990
=100  1\$aPorter, Frank W.
=245  14$aThe art of Native American basketry :$ba living legacy /$cby Frank W. Porter.
=264  \1$aNew York :$bGreenwood Press,$c1990.
=650  \0$aIndian baskets$zNorth America.

=LDR  00000cam\a2200000\a\4500
=001  CT0010506
=008  090316s1963\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C5$bW66 1963
=100  1\$aWoodward, Grace Steele.
=245  14$aThe Cherokees /$cby Grace Steele Woodward.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1963.
=650  \0$aCherokee Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010508
=008  090316s1960\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aHD9433.O5$bD35 1960
=100  1\$aDale, Edward Everett.
=245  14$aThe range cattle industry :$branching on the Great Plains from 1865 to 1925 /$cby Edward Everett Dale.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1960.
=650  \0$aCattle trade$zOklahoma$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010511
=008  090316s1993\\\\ncu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C5$bM35 1993
=100  1\$aMcLoughlin, William G.
=245  10$aAfter the Trail of Tears :$bthe Cherokees' struggle for sovereignty, 1839-1880 /$cby William G. McLoughlin.
=264  \1$aChapel Hill :$bUniversity of North Carolina Press,$c1993.
=650  \0$aCherokee Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010514
=008  090316s1933\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF697$b.R35 1933
=100  1\$aRainey, George.
=245  14$aThe Cherokee Strip /$cby George Rainey.
=264  \1$aGuthrie, Okla. :$bCo-operative Publishing Co.,$c1933.
=650  \0$aIndian Territory$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010517
=008  090316s1970\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aE78.G73$bH65 1970
=100  1\$aHolder, Preston.
=245  14$aThe hoe and the horse on the Plains /$cby Preston Holder.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1970.
=650  \0$aIndians of North America$zGreat Plains.

=LDR  00000cgm\a2200000\a\4500
=001  CT0010518
=008  090316s1997\\\\cau119\\\\\\\\\\\\vleng\d
=099  \\$aDVD 001
=245  04$aThe searchers$h[videorecording].
=264  \1$aBurbank, Calif. :$bWarner Home Video,$c1997.
=650  \0$aWestern films.

=LDR  00000cam\a2200000\a\4500
=001  CT0010520
=008  090316s1947\\\\cou\\\\\\\\\\\001\0\eng\d
=050  \4$aGV1834.5$b.W47 1947
=100  1\$aWestermeier, Clifford P.
=245  10$aMan, beast, dust :$bthe story of rodeo /$cby Clifford P. Westermeier.
=264  \1$aDenver :$bWorld Press,$c1947.
=650  \0$aRodeos$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010523
=008  090316s2008\\\\ctu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C85$bH36 2008
=100  1\$aHämäläinen, Pekka.
=245  14$aThe Comanche empire /$cby Pekka Hämäläinen.
=264  \1$aNew Haven :$bYale University Press,$c2008.
=650  \0$aComanche Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010526
=008  090316s1993\\\\nmu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C85$bN69 1993
=100  1\$aNoyes, Stanley.
=245  14$aLos Comanches :$bthe horse people, 1751-1845 /$cby Stanley Noyes.
=264  \1$aAlbuquerque :$bUniversity of New Mexico Press,$c1993.
=650  \0$aComanche Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010529
=008  090316s1965\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE185.925$b.D87 1965
=100  1\$aDurham, Philip.
=245  14$aThe Negro cowboys /$cby Philip Durham.
=264  \1$aNew York :$bDodd, Mead,$c1965.
=650  \0$aAfrican American cowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010530
=008  090316s1961\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C53$bH65 1961
=100  1\$aHoig, Stan.
=245  14$aThe Sand Creek Massacre /$cby Stan Hoig.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1961.
=650  \0$aCheyenne Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010531
=008  090316s2006\\\\nju\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.R63 2006
=100  1\$aRoberts, Gary L.
=245  10$aDoc Holliday :$bthe life and legend /$cby Gary L. Roberts.
=264  \1$aHoboken, N.J. :$bJohn Wiley & Sons,$c2006.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010535
=008  090316s1957\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.M33 1957
=100  1\$aMcCracken, Harold.
=245  14$aThe Charles M. Russell book :$bthe life and work of the cowboy artist /$cby Harold McCracken.
=264  \1$aNew York :$bDoubleday,$c1957.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010537
=008  090316s1940\\\\nju\\\\\\\\\\\001\0\eng\d
=050  \4$aE78.O45$bD43 1940
=100  1\$aDebo, Angie.
=245  10$aAnd still the waters run :$bthe betrayal of the Five Civilized Tribes /$cby Angie Debo.
=264  \1$aPrinceton :$bPrinceton University Press,$c1940.
=650  \0$aIndians of North America$zOklahoma$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010541
=008  090316s1988\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C5$bE35 1988
=100  1\$aEhle, John.
=245  10$aTrail of Tears :$bthe rise and fall of the Cherokee Nation /$cby John Ehle.
=264  \1$aNew York :$bDoubleday,$c1988.
=650  \0$aCherokee Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010543
=008  090316s1980\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF700$b.G63 1980
=100  1\$aGoble, Danney.
=245  10$aProgressive Oklahoma :$bthe making of a new kind of state /$cby Danney Goble.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1980.
=650  \0$aOklahoma$xHistory$y20th century.

=LDR  00000cam\a2200000\a\4500
=001  CT0010545
=008  090316s1969\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aZ1251$b.A33 1969
=100  1\$aAdams, Ramon F.
=245  10$aSix-guns and saddle leather :$ba bibliography of books and pamphlets on western outlaws and gunmen /$cby Ramon F. Adams.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1969.
=650  \0$aWest (U.S.)$vBibliography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010546
=008  090316s1991\\\\dcu\\\\\\\\\\\001\0\eng\d
=050  \4$aN8214.5$b.T78 1991
=100  1\$aTruettner, William H.
=245  14$aThe West as America :$breinterpreting images of the frontier, 1820-1920 /$cby William H. Truettner.
=264  \1$aWashington, D.C. :$bSmithsonian Institution,$c1991.
=650  \0$aWest (U.S.)$vIn art.

=LDR  00000cam\a2200000\a\4500
=001  CT0010549
=008  090316s1903\\\\mau\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.A335 1903
=100  1\$aAdams, Andy.
=245  14$aThe log of a cowboy :$ba narrative of the old trail days /$cby Andy Adams.
=264  \1$aBoston :$bHoughton, Mifflin,$c1903.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010550
=008  090317s1983\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.M37 1983
=100  1\$aMartin, Russell.
=245  10$aCowboy :$bthe enduring myth of the Wild West /$cby Russell Martin.
=264  \1$aNew York :$bStewart, Tabori & Chang,$c1983.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010554
=008  090317s1944\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF698$b.D43 1944
=100  1\$aDebo, Angie.
=245  10$aPrairie city :$bthe story of an American community /$cby Angie Debo.
=264  \1$aNew York :$bKnopf,$c1944.
=650  \0$aOklahoma$xHistory$yLand Rush, 1889.

=LDR  00000cam\a2200000\a\4500
=001  CT0010555
=008  090317s1985\\\\nyu\\\\\\\\\\\000\1\eng\d
=050  \4$aPS3525$b.M36 1985
=100  1\$aMcMurtry, Larry.
=245  10$aLonesome dove /$cby Larry McMurtry.
=264  \1$aNew York :$bSimon and Schuster,$c1985.
=650  \0$aWestern stories.

=LDR  00000cam\a2200000\a\4500
=001  CT0010556
=008  090317s1971\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE185.925$b.K38 1971
=100  1\$aKatz, William Loren.
=245  14$aThe Black West /$cby William Loren Katz.
=264  \1$aNew York :$bDoubleday,$c1971.
=650  \0$aAfrican American cowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010557
=008  090317s1929\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.R87 1929
=100  1\$aRussell, Charles M.
=245  10$aGood medicine :$bthe illustrated letters of Charles M. Russell /$cby Charles M. Russell.
=264  \1$aGarden City, N.Y. :$bDoubleday, Doran,$c1929.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010558
=008  090317s1929\\\\ilu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.O84 1929
=100  1\$aOsgood, Ernest Staples.
=245  14$aThe day of the cattleman /$cby Ernest Staples Osgood.
=264  \1$aChicago :$bUniversity of Chicago Press,$c1929.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010560
=008  090317s1964\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.D1$bH37 1964
=100  1\$aHassrick, Royal B.
=245  14$aThe Sioux :$blife and customs of a warrior society /$cby Royal B. Hassrick.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1964.
=650  \0$aDakota Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010564
=008  090317s2003\\\\ksu\\\\\\\\\\\001\0\eng\d
=050  \4$aE98.D2$bE45 2003
=100  1\$aEllis, Clyde.
=245  10$aA dancing people :$bpowwow culture on the Southern Plains /$cby Clyde Ellis.
=264  \1$aLawrence :$bUniversity Press of Kansas,$c2003.
=650  \0$aIndian dance$zNorth America.

=LDR  00000cam\a2200000\a\4500
=001  CT0010566
=008  090317s2006\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aG1366$b.G65 2006
=100  1\$aGoins, Charles Robert.
=245  10$aHistorical atlas of Oklahoma /$cby Charles Robert Goins.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c2006.
=650  \0$aOklahoma$vMaps.

=LDR  00000cam\a2200000\a\4500
=001  CT0010569
=008  090317s1973\\\\ksu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.S53 1973
=100  1\$aSkaggs, Jimmy M.
=245  14$aThe cattle-trailing industry :$bbetween supply and demand, 1866-1890 /$cby Jimmy M. Skaggs.
=264  \1$aLawrence :$bUniversity Press of Kansas,$c1973.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010573
=008  090317s1957\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.S28$bM37 1957
=100  1\$aMcReynolds, Edwin C.
=245  14$aThe Seminoles /$cby Edwin C. McReynolds.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1957.
=650  \0$aSeminole Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010576
=008  090317s1888\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.R66 1888
=100  1\$aRoosevelt, Theodore.
=245  10$aRanch life and the hunting-trail /$cby Theodore Roosevelt.
=264  \1$aNew York :$bCentury Co.,$c1888.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010579
=008  090317s2001\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF704.T92$bM33 2001
=100  1\$aMadigan, Tim.
=245  14$aThe burning :$bmassacre, destruction, and the Tulsa race riot of 1921 /$cby Tim Madigan.
=264  \1$aNew York :$bThomas Dunne Books,$c2001.
=650  \0$aTulsa (Okla.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010580
=008  090317s1968\\\\nyu\\\\\\\\\\\000\1\eng\d
=050  \4$aPS3563$b.P67 1968
=100  1\$aPortis, Charles.
=245  10$aTrue grit /$cby Charles Portis.
=264  \1$aNew York :$bSimon and Schuster,$c1968.
=650  \0$aWestern stories.

=LDR  00000cam\a2200000\a\4500
=001  CT0010584
=008  090317s1981\\\\txu\\\\\\\\\\\001\0\eng\d
=050  \4$aF391$b.D63 1981
=100  1\$aDobie, J. Frank.
=245  12$aA vaquero of the brush country /$cby J. Frank Dobie.
=264  \1$aAustin :$bUniversity of Texas Press,$c1981.
=650  \0$aRanch life$zTexas.

=LDR  00000cam\a2200000\a\4500
=001  CT0010588
=008  090317s2002\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aGV1834.5$b.B87 2002
=100  1\$aBurbick, Joan.
=245  10$aRodeo queens and the American dream /$cby Joan Burbick.
=264  \1$aNew York :$bPublicAffairs,$c2002.
=650  \0$aRodeos$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010592
=008  090317s1985\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE76.2$b.W35 1985
=100  1\$aWaldman, Carl.
=245  10$aAtlas of the North American Indian /$cby Carl Waldman.
=264  \1$aNew York :$bFacts on File,$c1985.
=650  \0$aIndians of North America$vEncyclopedias.

=LDR  00000cam\a2200000\a\4500
=001  CT0010595
=008  090317s1998\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.P38 1998
=100  1\$aPatterson, Richard.
=245  10$aButch Cassidy :$ba biography /$cby Richard Patterson.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1998.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010597
=008  090317s1976\\\\mou\\\\\\\\\\\001\0\eng\d
=050  \4$aF697$b.M56 1976
=100  1\$aMiner, H. Craig.
=245  14$aThe corporation and the Indian :$btribal sovereignty and industrial civilization in Indian Territory, 1865-1907 /$cby H. Craig Miner.
=264  \1$aColumbia :$bUniversity of Missouri Press,$c1976.
=650  \0$aIndian Territory$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010599
=008  090317s1988\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aF591$b.T47 1988
=100  1\$aThrapp, Dan L.
=245  10$aEncyclopedia of frontier biography /$cby Dan L. Thrapp.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1988.
=650  \0$aWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010603
=008  090317s1953\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF391$b.H359 1953
=100  1\$aHaley, J. Evetts.
=245  14$aThe XIT Ranch of Texas and the early days of the Llano Estacado /$cby J. Evetts Haley.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1953.
=650  \0$aRanch life$zTexas.

=LDR  00000cam\a2200000\a\4500
=001  CT0010604
=008  090317s1974\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.R67 1974
=100  1\$aRosa, Joseph G.
=245  10$aThey called him Wild Bill :$bthe life and adventures of James Butler Hickok /$cby Joseph G. Rosa.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1974.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010608
=008  090317s2000\\\\txu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.W6$bS65 2000
=100  1\$aSmith, F. Todd.
=245  14$aThe Wichita Indians :$btraders of Texas and the Southern Plains, 1540-1845 /$cby F. Todd Smith.
=264  \1$aCollege Station :$bTexas A&M University Press,$c2000.
=650  \0$aWichita Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010609
=008  090317s1997\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE78.G73$bE94 1997
=100  1\$aEwers, John C.
=245  10$aPlains Indian history and culture :$bessays on continuity and change /$cby John C. Ewers.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1997.
=650  \0$aIndians of North America$zGreat Plains.

=LDR  00000cam\a2200000\a\4500
=001  CT0010610
=008  090317s1977\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aSF196$b.R68 1977
=100  1\$aRouse, John E.
=245  14$aThe Criollo :$bSpanish cattle in the Americas /$cby John E. Rouse.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1977.
=650  \0$aCattle$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010613
=008  090317s1977\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.P3$bW45 1977
=100  1\$aWeltfish, Gene.
=245  14$aThe lost universe :$bPawnee life and culture /$cby Gene Weltfish.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1977.
=650  \0$aPawnee Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010616
=008  090317s1995\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.D377 1995
=100  1\$aDary, David.
=245  10$aSeeking pleasure in the Old West /$cby David Dary.
=264  \1$aNew York :$bKnopf,$c1995.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cgm\a2200000\a\4500
=001  CT0010619
=008  090317s1997\\\\cau130\\\\\\\\\\\\vleng\d
=099  \\$aDVD 012
=245  00$aTombstone$h[videorecording].
=264  \1$aBurbank, Calif. :$bHollywood Pictures Home Video,$c1997.
=650  \0$aWestern films.

=LDR  00000cam\a2200000\a\4500
=001  CT0010620
=008  090317s1973\\\\mou\\\\\\\\\\\001\0\eng\d
=050  \4$aF697$b.S28 1973
=100  1\$aSavage, William W.
=245  14$aThe Cherokee Strip Live Stock Association :$bfederal regulation and the cattleman's last frontier /$cby William W. Savage.
=264  \1$aColumbia :$bUniversity of Missouri Press,$c1973.
=650  \0$aIndian Territory$xHistory.

=LDR  00000cgm\a2200000\a\4500
=001  CT0010622
=008  090317s2003\\\\vau750\\\\\\\\\\\\vleng\d
=099  \\$aDVD 013
=245  04$aThe West$h[videorecording].
=264  \1$aAlexandria, Va. :$bPBS Home Video,$c2003.
=650  \0$aWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010625
=008  090317s2004\\\\alu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C55$bA85 2004
=100  1\$aAtkinson, James R.
=245  10$aSplendid land, splendid people :$bthe Chickasaw Indians to removal /$cby James R. Atkinson.
=264  \1$aTuscaloosa :$bUniversity of Alabama Press,$c2004.
=650  \0$aChickasaw Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010629
=008  090317s1976\\\\mau\\\\\\\\\\\001\0\eng\d
=050  \4$aE98.A7$bH54 1976
=100  1\$aHighwater, Jamake.
=245  10$aSong from the earth :$bAmerican Indian painting /$cby Jamake Highwater.
=264  \1$aBoston :$bNew York Graphic Society,$c1976.
=650  \0$aIndian art$zNorth America.

=LDR  00000cam\a2200000\a\4500
=001  CT0010631
=008  090317s1999\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aGV1833$b.W35 1999
=100  1\$aWallis, Michael.
=245  14$aThe real Wild West :$bthe 101 Ranch and the creation of the American West /$cby Michael Wallis.
=264  \1$aNew York :$bSt. Martin's Press,$c1999.
=650  \0$aWild west shows$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010635
=008  090317s2004\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF593$b.D37 2004
=100  1\$aDary, David.
=245  14$aThe Oregon Trail :$ban American saga /$cby David Dary.
=264  \1$aNew York :$bKnopf,$c2004.
=650  \0$aOverland journeys to the Pacific.

=LDR  00000cam\a2200000\a\4500
=001  CT0010637
=008  090317s1941\\\\mau\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.D63 1941
=100  1\$aDobie, J. Frank.
=245  14$aThe longhorns /$cby J. Frank Dobie.
=264  \1$aBoston :$bLittle, Brown,$c1941.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010639
=008  090317s1970\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE81$b.B76 1970
=100  1\$aBrown, Dee.
=245  10$aBury my heart at Wounded Knee :$ban Indian history of the American West /$cby Dee Brown.
=264  \1$aNew York :$bHolt, Rinehart & Winston,$c1970.
=650  \0$aIndians of North America$xWars$zWest (U.S.).

=LDR  00000cam\a2200000\a\4500
=001  CT0010640
=008  090317s1973\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE83.866$b.U85 1973
=100  1\$aUtley, Robert M.
=245  10$aFrontier regulars :$bthe United States Army and the Indian, 1866-1891 /$cby Robert M. Utley.
=264  \1$aNew York :$bMacmillan,$c1973.
=650  \0$aIndians of North America$xWars$y1866-1895.

=LDR  00000cam\a2200000\a\4500
=001  CT0010643
=008  090317s1963\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C53$bB47 1963
=100  1\$aBerthrong, Donald J.
=245  14$aThe Southern Cheyennes /$cby Donald J. Berthrong.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1963.
=650  \0$aCheyenne Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010647
=008  090317s1967\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aUA23$b.L43 1967
=100  1\$aLeckie, William H.
=245  10$aThe buffalo soldiers :$ba narrative of the Negro cavalry in the West /$cby William H. Leckie.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1967.
=650  \0$aUnited States. Army. Cavalry$xHistory.

=LDR  00000cgm\a2200000\a\4500
=001  CT0010651
=008  090317s2000\\\\cau128\\\\\\\\\\\\vleng\d
=099  \\$aDVD 015
=245  00$aTrue grit$h[videorecording].
=264  \1$aHollywood, Calif. :$bParamount Pictures,$c2000.
=650  \0$aWestern films.

=LDR  00000cam\a2200000\a\4500
=001  CT0010653
=008  090317s1949\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF391$b.H35 1949
=100  1\$aHaley, J. Evetts.
=245  10$aCharles Goodnight, cowman & plainsman /$cby J. Evetts Haley.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1949.
=650  \0$aRanch life$zTexas.

=LDR  00000cam\a2200000\a\4500
=001  CT0010655
=008  090317s2001\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF595$b.H46 2001
=100  1\$aHenderson, Caroline.
=245  10$aLetters from the Dust Bowl /$cby Caroline Henderson.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c2001.
=650  \0$aGreat Plains$xHistory$y20th century.

=LDR  00000cam\a2200000\a\4500
=001  CT0010658
=008  090317s1907\\\\dcu\\\\\\\\\\\001\0\eng\d
=050  \4$aE76.2$b.H63 1907
=100  1\$aHodge, Frederick Webb.
=245  10$aHandbook of American Indians north of Mexico /$cby Frederick Webb Hodge.
=264  \1$aWashington, D.C. :$bSmithsonian Institution,$c1907.
=650  \0$aIndians of North America$vEncyclopedias.

=LDR  00000cam\a2200000\a\4500
=001  CT0010660
=008  090317s1979\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aSF293$b.D467 1979
=100  1\$aDenhardt, Robert Moorman.
=245  14$aThe quarter running horse :$bAmerica's oldest breed /$cby Robert Moorman Denhardt.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1979.
=650  \0$aAmerican quarter horse$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010664
=008  090317s2005\\\\wiu\\\\\\\\\\\001\0\eng\d
=050  \4$aPN2287$b.W45 2005
=100  1\$aWhite, Ray.
=245  10$aKing of the cowboys, queen of the West :$bRoy Rogers and Dale Evans /$cby Ray White.
=264  \1$aMadison :$bUniversity of Wisconsin Press,$c2005.
=650  \0$aMotion picture actors and actresses$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010666
=008  090317s1918\\\\mau\\\\\\\\\\\000\1\eng\d
=050  \4$aPS3505$b.C38 1918
=100  1\$aCather, Willa.
=245  10$aMy Ántonia /$cby Willa Cather.
=264  \1$aBoston :$bHoughton Mifflin,$c1918.
=650  \0$aFrontier and pioneer life$vFiction.

=LDR  00000cam\a2200000\a\4500
=001  CT0010669
=008  090317s1974\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C85$bF44 1974
=100  1\$aFehrenbach, T. R.
=245  10$aComanches :$bthe destruction of a people /$cby T. R. Fehrenbach.
=264  \1$aNew York :$bKnopf,$c1974.
=650  \0$aComanche Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010671
=008  090317s1932\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.O8$bM389 1932
=100  1\$aMathews, John Joseph.
=245  10$aWah'kon-tah :$bthe Osage and the white man's road /$cby John Joseph Mathews.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1932.
=650  \0$aOsage Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010672
=008  090317s2002\\\\ksu\\\\\\\\\\\001\0\eng\d
=050  \4$aF685$b.M56 2002
=100  1\$aMiner, H. Craig.
=245  10$aKansas :$bthe history of the Sunflower State, 1854-2000 /$cby H. Craig Miner.
=264  \1$aLawrence :$bUniversity Press of Kansas,$c2002.
=650  \0$aKansas$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010673
=008  090317s1995\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF697$b.B87 1995
=100  1\$aBurton, Jeffrey.
=245  10$aIndian Territory and the United States, 1866-1906 :$bcourts, government, and the movement for Oklahoma statehood /$cby Jeffrey Burton.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1995.
=650  \0$aIndian Territory$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010674
=008  090317s2007\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.S28$bM85 2007
=100  1\$aMulroy, Kevin.
=245  14$aThe Seminole freedmen :$ba history /$cby Kevin Mulroy.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c2007.
=650  \0$aSeminole Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010677
=008  090317s2004\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.D1$bM37 2004
=100  1\$aMarshall, Joseph M.
=245  14$aThe journey of Crazy Horse :$ba Lakota history /$cby Joseph M. Marshall.
=264  \1$aNew York :$bViking,$c2004.
=650  \0$aDakota Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010681
=008  090317s1970\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aSF284$b.R93 1970
=100  1\$aRyden, Hope.
=245  10$aAmerica's last wild horses /$cby Hope Ryden.
=264  \1$aNew York :$bE.P. Dutton,$c1970.
=650  \0$aHorses$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010682
=008  090317s1986\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aN8214.5$b.G64 1986
=100  1\$aGoetzmann, William H.
=245  14$aThe West of the imagination /$cby William H. Goetzmann.
=264  \1$aNew York :$bW.W. Norton,$c1986.
=650  \0$aWest (U.S.)$vIn art.

=LDR  00000cam\a2200000\a\4500
=001  CT0010685
=008  090317s1949\\\\mau\\\\\\\\\\\000\1\eng\d
=050  \4$aPS3537$b.S34 1949
=100  1\$aSchaefer, Jack.
=245  10$aShane /$cby Jack Schaefer.
=264  \1$aBoston :$bHoughton Mifflin,$c1949.
=650  \0$aWestern stories.

=LDR  00000cam\a2200000\a\4500
=001  CT0010687
=008  090317s1993\\\\nmu\\\\\\\\\\\001\0\eng\d
=050  \4$aSF196$b.J67 1993
=100  1\$aJordan, Terry G.
=245  10$aNorth American cattle-ranching frontiers :$borigins, diffusion, and differentiation /$cby Terry G. Jordan.
=264  \1$aAlbuquerque :$bUniversity of New Mexico Press,$c1993.
=650  \0$aCattle$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010691
=008  090318s1994\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aE77$b.J67 1994
=100  1\$aJosephy, Alvin M.
=245  10$a500 nations :$ban illustrated history of North American Indians /$cby Alvin M. Josephy.
=264  \1$aNew York :$bKnopf,$c1994.
=650  \0$aIndians of North America$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010695
=008  090318s1989\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aF594$b.U85 1989
=100  1\$aUtley, Robert M.
=245  10$aBilly the Kid :$ba short and violent life /$cby Robert M. Utley.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1989.
=650  \0$aOutlaws$zWest (U.S.)$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010696
=008  090318s1982\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.S26 1982
=100  1\$aSamuels, Peggy.
=245  10$aFrederic Remington :$ba biography /$cby Peggy Samuels.
=264  \1$aNew York :$bDoubleday,$c1982.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010697
=008  090318s1977\\\\nyu\\\\\\\\\\\001\0\eng\d
=050  \4$aF694$b.M67 1977
=100  1\$aMorgan, H. Wayne.
=245  10$aOklahoma :$ba bicentennial history /$cby H. Wayne Morgan.
=264  \1$aNew York :$bW.W. Norton,$c1977.
=650  \0$aOklahoma$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010700
=008  090318s1984\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.H86 1984
=100  1\$aHunt, David C.
=245  10$aKarl Bodmer's America /$cby David C. Hunt.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1984.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010703
=008  090318s1982\\\\nbu\\\\\\\\\\\001\0\eng\d
=050  \4$aE99.C9$bG74 1982
=100  1\$aGreen, Michael D.
=245  14$aThe politics of Indian removal :$bCreek government and society in crisis /$cby Michael D. Green.
=264  \1$aLincoln :$bUniversity of Nebraska Press,$c1982.
=650  \0$aCreek Indians$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010704
=008  090318s1968\\\\ctu\\\\\\\\\\\001\0\eng\d
=050  \4$aND237$b.W45 1968
=100  1\$aWhite, G. Edward.
=245  14$aThe eastern establishment and the western experience :$bthe West of Frederic Remington, Theodore Roosevelt, and Owen Wister /$cby G. Edward White.
=264  \1$aNew Haven :$bYale University Press,$c1968.
=650  \0$aPainters$zUnited States$vBiography.

=LDR  00000cam\a2200000\a\4500
=001  CT0010706
=008  090318s1947\\\\mau\\\\\\\\\\\001\0\eng\d
=050  \4$aF592$b.D48 1947
=100  1\$aDeVoto, Bernard.
=245  10$aAcross the wide Missouri /$cby Bernard DeVoto.
=264  \1$aBoston :$bHoughton Mifflin,$c1947.
=650  \0$aWest (U.S.)$xDiscovery and exploration.

=LDR  00000cam\a2200000\a\4500
=001  CT0010709
=008  090318s1937\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aGV1833$b.C65 1937
=100  1\$aCollings, Ellsworth.
=245  14$aThe 101 Ranch /$cby Ellsworth Collings.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1937.
=650  \0$aWild west shows$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010713
=008  090318s1954\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF596$b.G37 1954
=100  1\$aGard, Wayne.
=245  14$aThe Chisholm Trial /$cby Wayne Gard.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1954.
=650  \0$aCowboys$zWest (U.S.)$xHistory.

=LDR  00000cam\a2200000\a\4500
=001  CT0010714
=008  090318s1952\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aTX715$b.A33 1952
=100  1\$aAdams, Ramon F.
=245  10$aCome an' get it :$bthe story of the old cowboy cook /$cby Ramon F. Adams.
=264  \1$aNorman :$bUniversity of Oklahoma Press,$c1952.
=650  \0$aCooking, American$xWestern style.

=LDR  00000cam\a2200000\a\4500
=001  CT0010718
=008  090318s1982\\\\oku\\\\\\\\\\\001\0\eng\d
=050  \4$aF704.O41$bE39 1982
=100  1\$aEdwards, Jim.
=245  14$aThe vanished splendor :$bpostcard memories of Oklahoma City /$cby Jim Edwards.

… (the rest is in the original file)
```

## desk\_sign-out\_sheet.pdf

[Open the file](inputs/desk_sign-out_sheet.pdf) · PDF, 51 KB

```
Library desk sign-out sheet
Deep Fork Museum of the West. Use this sheet while the catalog is frozen for the shelf count, Nov 30 to Dec 4, 2026. One line per item.
Date
Time
Name
Card no.
Barcode
(last 5)
Title
Out / In / Renew
Note
Mon 11/30
10:40
Julia Yang
S-0021
14892
Railroaded
OUT
Mon 11/30
11:15
Mary Santos
S-0009
13241
Cow Country
IN
Mon 11/30
1:20
Samuel Bishop
D-0114
11088
Day of the Cattleman
OUT
Mon 11/30
2:05
Ethan Maldonado
D-0132
10494
Sixguns & Society
IN
Tue 12/1
10:30
Jennifer Esposito
M-0347
14173
Son of the Morning Star
OUT
Tue 12/1
10:30
Jennifer Esposito
M-0347
Gunfighter Nation (Slotkin)
OUT
Tue 12/1
11:50
Samuel Bishop
D-0114
15238
Five Civilized Tribes
IN
Tue 12/1
3:10
Ethan Maldonado
D-0132
10841
Comanche Empire
OUT
Wed 12/2
10:15
Julia Yang
S-0021
14652
The Cowboy at Work
OUT
Wed 12/2
11:00
Ethan Maldonado
D-0132
14983
Legacy of Conquest
RENEW
by phone
Wed 12/2
1:45
Samuel Bishop
D-0114
15212
High Noon DVD
OUT
Wed 12/2
2:30
Jennifer Esposito
M-0347
13068
Chisholm Trail (Worcester)
IN
Thu 12/3
10:20
Julia Yang
S-0021
13183
Exploration & Empire
IN
Thu 12/3
1:15
Samuel Bishop
D-0114
13241
Cow Country
OUT
Thu 12/3
3:30
Ethan Maldonado
D-0132
15485
Dust Bowl DVD
IN
Thu 12/3
3:30
Ethan Maldonado
D-0132
13670
My Darling Clementine DVD
OUT
Fri 12/4
11:10
Jennifer Esposito
M-0347
13829
Lone Star Justice
OUT
Fri 12/4
1:30
Samuel Bishop
D-0114
10130
King Ranch vol. 1
OUT
Fri 12/4
4:10
Samuel Bishop
D-0114
12896
Story of the Cowboy
IN
```

## items\_export\_2026-12-04.xlsx

[Open the file](inputs/items_export_2026-12-04.xlsx) · Excel workbook, 49 KB

**Sheet: items**

| barcode | bib\_no | call\_no | vol | copy | title | author | pub\_year | location | item\_type | status | due\_date | borrower | checkouts | last\_checkout | last\_checkin |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 32417000010122 | CT0010414 | G1366 .M67 1986 |   | 1 | Historical atlas of Oklahoma | Morris, John W. | 1986 | REF | REFBK | AVAIL |   |   | 0 |   |   |
| 32417000010130 | CT0010415 | F391 .L43 1957 | v.1 | 1 | The King Ranch | Lea, Tom | 1957 | GEN | BOOK | AVAIL |   |   | 2 | 2025-01-18 | 2025-01-24 |
| 32417000010148 | CT0010415 | F391 .L43 1957 | v.2 | 1 | The King Ranch | Lea, Tom | 1957 | GEN | BOOK | AVAIL |   |   | 3 | 2022-03-05 | 2022-03-30 |
| 32417000010163 | CT0010418 | GV1834.5 .H36 1967 |   | 1 | Daddy of 'em all : the story of Cheyenne Frontier Days | Hanesworth, Robert D. | 1967 | GEN | BOOK | AVAIL |   |   | 13 | 2020-07-29 | 2020-08-04 |
| 32417000010189 | CT0010422 | F592 .A43 1996 |   | 1 | Undaunted courage : Meriwether Lewis, Thomas Jefferson, and the opening of the American West | Ambrose, Stephen E. | 1996 | GEN | BOOK | AVAIL |   |   | 1 | 2025-06-14 | 2025-07-01 |
| 32417000010205 | CT0010426 | GT605 .B43 1993 |   | 1 | 100 years of western wear | Beard, Tyler | 1993 | GEN | BOOK | AVAIL |   |   | 4 | 2024-06-22 | 2024-07-02 |
| 32417000010221 | CT0010427 | DVD 009 |   | 1 | The man who shot Liberty Valance |   | 2001 | DVD | DVD | OUT | 2026-12-01 | M-0361 | 2 | 2026-11-24 | 2022-10-25 |
| 32417000010247 | CT0010429 | E78.O45 W75 1951 |   | 1 | A guide to the Indian tribes of Oklahoma | Wright, Muriel H. | 1951 | GEN | BOOK | AVAIL |   |   | 1 | 2020-05-20 | 2020-06-05 |
| 32417000010262 | CT0010433 | ND237 .A53 1997 |   | 1 | Thomas Moran | Anderson, Nancy K. | 1997 | OVR | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010288 | CT0010434 | E99.A7 T74 1970 |   | 1 | The Arapahoes, our people | Trenholm, Virginia Cole | 1970 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010304 | CT0010437 | E99.A6 D43 1976 |   | 1 | Geronimo : the man, his time, his place | Debo, Angie | 1976 | GEN | BOOK | AVAIL |   |   | 12 | 2026-04-10 | 2026-04-23 |
| 32417000010320 | CT0010439 | F596 .A23 1955 |   | 1 | We pointed them north : recollections of a cowpuncher | Abbott, E. C. | 1955 | GEN | BOOK | AVAIL |   |   | 1 | 2022-08-09 | 2022-08-26 |
| 32417000010346 | CT0010443 | E97.5 .A33 1995 |   | 1 | Education for extinction : American Indians and the boarding school experience, 1875-1928 | Adams, David Wallace | 1995 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010353 | CT0010444 | F700 .S33 1982 |   | 1 | Oklahoma politics : a history | Scales, James R. | 1982 | GEN | BOOK | AVAIL |   |   | 4 | 2026-09-19 | 2026-09-24 |
| 32417000010361 | CT0010445 | PN2287 .K48 1973 |   | 1 | Will Rogers : his life and times | Ketchum, Richard M. | 1973 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010379 | CT0010446 | NB237 .G74 1996 |   | 1 | Icons of the West : Frederic Remington's sculpture | Greenbaum, Michael D. | 1996 | OVR | BOOK | AVAIL |   |   | 9 | 2023-01-11 | 2023-01-28 |
| 32417000010387 | CT0010447 | E99.D1 U85 1993 |   | 1 | The lance and the shield : the life and times of Sitting Bull | Utley, Robert M. | 1993 | GEN | BOOK | AVAIL |   |   | 2 | 2021-01-05 | 2021-01-23 |
| 32417000010403 | CT0010448 | E99.C9 D43 1941 |   | 1 | The road to disappearance | Debo, Angie | 1941 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010429 | CT0010450 | F786 .L36 1966 |   | 1 | The far Southwest, 1846-1912 : a territorial history | Lamar, Howard R. | 1966 | GEN | BOOK | AVAIL |   |   | 1 | 2026-02-20 | 2026-03-04 |
| 32417000010437 | CT0010454 | E78.G73 L69 1982 |   | 1 | Indians of the Plains | Lowie, Robert H. | 1982 | GEN | BOOK | AVAIL |   |   | 1 | 2022-08-12 | 2022-08-20 |
| 32417000010452 | CT0010458 | E685 .D95 1968 |   | 1 | The cattle towns | Dykstra, Robert R. | 1968 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010478 | CT0010461 | F786 .H65 1961 |   | 1 | The Southwest, old and new | Hollon, W. Eugene | 1961 | GEN | BOOK | AVAIL |   |   | 5 | 2023-07-26 | 2023-08-15 |
| 32417000010486 | CT0010463 | NB237 .B76 1974 |   | 1 | Bronzes of the American West | Broder, Patricia Janis | 1974 | GEN | BOOK | REPAIR |   |   | 3 | 2026-04-17 | 2026-05-12 |
| 32417000010494 | CT0010464 | PN1995.9.W4 W75 1975 |   | 1 | Sixguns &amp; society : a structural study of the Western | Wright, Will | 1975 | GEN | BOOK | OUT | 2026-12-02 | D-0132 | 13 | 2026-11-04 | 2019-06-18 |
| 32417000010502 | CT0010465 | HQ1438.W45 S77 1981 |   | 1 | Pioneer women : voices from the Kansas frontier | Stratton, Joanna L. | 1981 | GEN | BOOK | AVAIL |   |   | 2 | 2020-04-08 | 2020-04-30 |
| 32417000010528 | CT0010467 | SF309 .M55 1922 |   | 1 | Miles City Saddlery Co. catalog no. 22 |   | 1922 | CASE | RARE | AVAIL |   |   | 0 |   |   |
| 32417000010544 | CT0010470 | F594 .S559 1978 |   | 1 | West of Hell's Fringe : crime, criminals, and the federal peace officer in Oklahoma Territory, 1889-1907 | Shirley, Glenn | 1978 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010551 | CT0010474 | E99.P3 H93 1974 |   | 1 | The Pawnee Indians | Hyde, George E. | 1974 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010569 | CT0010477 | F698 .H65 1980 |   | 1 | David L. Payne : the Oklahoma boomer | Hoig, Stan | 1980 | GEN | BOOK | AVAIL |   |   | 3 | 2025-05-10 | 2025-05-20 |
| 32417000010577 | CT0010478 | E83.876 .S74 1955 |   | 1 | Custer's luck | Stewart, Edgar I. | 1955 | GEN | BOOK | AVAIL |   |   | 13 | 2022-05-21 | 2022-05-31 |
| 32417000010585 | CT0010482 | F594 .S555 1968 |   | 1 | Law west of Fort Smith : a history of frontier justice in the Indian Territory, 1834-1896 | Shirley, Glenn | 1968 | GEN | BOOK | AVAIL |   |   | 1 | 2020-04-11 | 2020-04-22 |
| 32417000010593 | CT0010484 | PN1995.9.W4 K58 1969 |   | 1 | Horizons west | Kitses, Jim | 1969 | GEN | BOOK | AVAIL |   |   | 10 | 2023-07-29 | 2023-08-11 |
| 32417000010601 | CT0010486 | PN2278 .Y34 1993 |   | 1 | Will Rogers : a biography | Yagoda, Ben | 1993 | GEN | BOOK | AVAIL |   |   | 8 | 2017-07-01 | 2017-07-15 |
| 32417000010619 | CT0010487 | E77 .C38 1841 | v.1 | 1 | Letters and notes on the manners, customs, and condition of the North American Indians | Catlin, George | 1841 | CASE | RARE | AVAIL |   |   | 0 |   |   |
| 32417000010627 | CT0010487 | E77 .C38 1841 | v.2 | 1 | Letters and notes on the manners, customs, and condition of the North American Indians | Catlin, George | 1841 | CASE | RARE | AVAIL |   |   | 0 |   |   |
| 32417000010643 | CT0010490 | E98.A7 P46 1992 |   | 1 | Art of the American Indian frontier : the Chandler-Pohrt collection | Penney, David W. | 1992 | OVR | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010650 | CT0010494 | F694 .B357 1994 |   | 1 | The story of Oklahoma | Baird, W. David | 1994 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010668 | CT0010497 | F596 .D37 1981 |   | 1 | Cowboy culture : a saga of five centuries | Dary, Davis | 1981 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010684 | CT0010498 | E99.C53 G75 1956 |   | 1 | The fighting Cheyennes | Grinnell, George Bird | 1956 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010692 | CT0010502 | F596 .J67 1982 |   | 1 | Cowgirls : women of the American West | Jordan, Teresa | 1982 | GEN | BOOK | AVAIL |   |   | 0 |   |   |
| 32417000010718 | CT0010505 | E98.B3 P67 1990 |   | 1 | The art of Native American basketry : a living legacy | Porter, Frank W. | 1990 | GEN | BOOK | AVAIL |   |   | 12 | 2023-10-25 | 2023-11-16 |
| 32417000010734 | CT0010506 | E99.C5 W66 1963 |   | 1 | The Cherokees | Woodward, Grace Steele | 1963 | GEN | BOOK | AVAIL |   |   | 3 | 2024-02-29 | 2024-03-15 |
| 32417000010759 | CT0010508 | HD9433.O5 D35 1960 |   | 1 | The range cattle industry : ranching on the Great Plains from 1865 to 1925 | Dale, Edward Everett | 1960 | GEN | BOOK | AVAIL |   |   | 13 | 2021-07-15 | 2021-08-03 |
| 32417000010767 | CT0010511 | E99.C5 M35 1993 |   | 1 | After the Trail of Tears : the Cherokees' struggle for sovereignty, 1839-1880 | McLoughlin, William G. | 1993 | GEN | BOOK | AVAIL |   |   | 3 | 2025-02-15 | 2025-02-25 |
| 32417000010783 | CT0010514 | F697 .R35 1933 |   | 1 | The Cherokee Strip | Rainey, George | 1933 | GEN | BOOK | AVAIL |   |   | 2 | 2024-03-06 | 2024-03-26 |
| 32417000010809 | CT0010517 | E78.G73 H65 1970 |   | 1 | The hoe and the horse on the Plains | Holder, Preston | 1970 | GEN | BOOK | AVAIL |   |   | 5 | 2020-12-05 | 2020-12-17 |
| 32417000010817 | CT0010518 | DVD 001 |   | 1 | The searchers |   | 1997 | DVD | DVD | AVAIL |   |   | 6 | 2015-12-11 | 2015-12-29 |
| 32417000010825 | CT0010520 | GV1834.5 .W47 1947 |   | 1 | Man, beast, dust : the story of rodeo | Westermeier, Clifford P. | 1947 | GEN | BOOK | AVAIL |   |   | 11 | 2026-03-07 | 2026-03-19 |
| 32417000010841 | CT0010523 | E99.C85 H36 2008 |   | 1 | The Comanche empire | Hämäläinen, Pekka | 2008 | GEN | BOOK | AVAIL |   |   | 2 | 2024-05-15 | 2024-05-31 |
| 32417000010858 | CT0010526 | E99.C85 N69 1993 |   | 1 | Los Comanches : the horse people, 1751-1845 | Noyes, Stanley | 1993 | GEN | BOOK | AVAIL |   |   | 9 | 2015-06-02 | 2015-06-25 |
| 32417000010874 | CT0010529 | E185.925 .D87 1965 |   | 1 | The Negro cowboys | Durham, Philip | 1965 | GEN | BOOK | AVAIL |   |   | 1 | 2016-04-06 | 2016-04-09 |
| 32417000010882 | CT0010530 | E99.C53 H65 1961 |   | 1 | The Sand Creek Massacre | Hoig, Stan | 1961 | GEN | BOOK | AVAIL |   |   | 6 | 2017-03-02 | 2017-03-28 |
| 32417000010908 | CT0010531 | F594 .R63 2006 |   | 1 | Doc Holliday : the life and legend | Roberts, Gary L. | 2006 | GEN | BOOK | AVAIL |   |   | 3 | 2024-08-29 | 2024-09-12 |
| 32417000010924 | CT0010535 | ND237 .M33 1957 |   | 1 | The Charles M. Russell book : the life and work of the cowboy artist | McCracken, Harold | 1957 | GEN | BOOK | AVAIL |   |   | 12 | 2026-07-10 | 2026-08-04 |
| 32417000010932 | CT0010537 | E78.O45 D43 1940 |   | 1 | And still the waters run : the betrayal of the Five Civilized Tribes | Debo, Angie | 1940 | GEN | BOOK | AVAIL |   |   | 6 | 2025-07-31 | 2025-08-05 |
| 32417000010940 | CT0010541 | E99.C5 E35 1988 |   | 1 | Trail of Tears : the rise and fall of the Cherokee Nation | Ehle, John | 1988 | GEN | BOOK | AVAIL |   |   | 16 | 2024-08-30 | 2024-09-19 |
| 32417000010957 | CT0010543 | F700 .G63 1980 |   | 1 | Progressive Oklahoma : the making of a new kind of state | Goble, Danney | 1980 | GEN | BOOK | AVAIL |   |   | 1 | 2025-07-12 | 2025-07-19 |
| 32417000010965 | CT0010545 | Z1251 .A33 1969 |   | 1 | Six-guns and saddle leather : a bibliography of books and pamphlets on western outlaws and gunmen | Adams, Ramon F. | 1969 | REF | REFBK | AVAIL |   |   | 0 |   |   |
| 32417000010981 | CT0010546 | N8214.5 .T78 1991 |   | 1 | The West as America : reinterpreting images of the frontier, 1820-1920 | Truettner, William H. | 1991 | OVR | BOOK | AVAIL |   |   | 10 | 2019-06-19 | 2019-07-16 |

… (308 more rows and more columns in the original file)

## shelf\_count\_notes.docx

[Open the file](inputs/shelf_count_notes.docx) · Word document, 38 KB

**Shelf count notes, Nov 30 to Dec 4, 2026**

Deep Fork Museum of the West library. Cheyenne Jones (CJ) and Tuan Drummond (TD). Typed up Friday from our clipboard pages.

Barcodes are the last 5 digits. We scanned every shelf left to right, top to bottom. We did not check every spine label against the catalog, just wrote down what jumped out at us. We did not straighten or move anything, so the scan shows things where they were. Did not open the locked case.

| **Date** | **Shelf** | **Barcode**   | **Title**                                | **What we found**                                                                                                                                                                   | **Who** |
|----------|-----------|---------------|------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| 11/30    | GEN-01-1  | 18521         | Indians of the Plains                    | Old barcode torn in half, would not scan. Put a new one on from the roll. Old number ended 10437.                                                                                   | CJ      |
| 11/30    | GEN-01-3  | 14454         | Native American architecture             | Title page says 1989, so does the spine. Catalog says 1998.                                                                                                                         | CJ      |
| 11/30    | GEN-01-3  | 11104         | A dancing people                         | Listed under A in the title browse list. Should be under Dancing. Joe asked us to write these down.                                                                                 | CJ      |
| 11/30    | GEN-01-4  | 12268         | Arapahoe politics, 1851-1978             | Spine label reads E99.C7 F69 1982. Catalog says E99.A7 F69 1982. It was sitting where the label puts it, left it there.                                                             | CJ      |
| 11/30    | GEN-01-4  | 15543         | Empire of the summer moon                | Title on screen says "Empire of the sumner moon". Book says Summer.                                                                                                                 | CJ      |
| 11/30    | GEN-01-5  | 13373         | The Kiowas                               | Spine E99.K5 M39 1962, screen E99.K5 M93 1962.                                                                                                                                      | CJ      |
| 12/1     | GEN-02-1  | 15493         | Black cowboys of Texas                   | Here on the shelf but no beep. Barcode is under the plastic cover and it glares. Read the number off by eye. Needs a new barcode.                                                   | CJ      |
| 12/1     | GEN-02-2  | 18513         | Undaunted courage                        | Barcode half peeled off. New one on from the roll, old one was 32417000010189.                                                                                                      | CJ      |
| 12/1     | GEN-02-2  | 18380         | Black gun, silver star                   | Second copy, right next to the other one. Same book, same 2006 Nebraska edition. Has our barcode and a spine label but the system says not on file.                                 | CJ      |
| 12/1     | GEN-02-3  | 18414         | The worst hard time                      | Not on file. Another copy of the 2006 hardback, next to copy 2. Says copy 3 in pencil inside the cover.                                                                             | CJ      |
| 12/1     | GEN-02-4  | 10668         | Cowboy culture                           | Author on screen is "Dary, Davis". It is David.                                                                                                                                     | CJ      |
| 12/1     | GEN-02-4  | 12052         | The Chisholm Trail                       | Screen says "The Chisholm Trial". Trail!                                                                                                                                            | CJ      |
| 12/1     | GEN-02-4  | 10452         | The cattle towns                         | Spine F685 .D95 1968, screen E685 .D95 1968.                                                                                                                                        | CJ      |
| 12/1     | GEN-02-5  | 10650         | The story of Oklahoma                    | Dust jacket has a small tear. Fine to stay on the shelf.                                                                                                                            | CJ      |
| 12/2     | GEN-03-1  | 10353         | Oklahoma politics                        | Spine label F770 .S33 1982, catalog F700 .S33 1982. Left where it was.                                                                                                              | CJ      |
| 12/2     | GEN-03-1  | 12177 / 12185 | Great river                              | The two volumes are crossed. The book that says Volume Two on it scans as v.1 (12177) and the book that says Volume One scans as v.2 (12185).                                       | CJ      |
| 12/2     | GEN-03-4  | 18539         | Cimarron                                 | No barcode at all, just a glue spot. New one on from the roll. Only copy we have.                                                                                                   | CJ      |
| 12/2     | GEN-03-4  | 13027         | Hondo                                    | On the shelf, will not scan, same plastic cover problem. Typed number from the label. Needs a new barcode.                                                                          | CJ      |
| 12/2     | GEN-03-5  | 11682         | The quarter running horse                | Spine label SF239 .D467 1979, catalog SF293 .D467 1979. Left where it was.                                                                                                          | CJ      |
| 12/2     | GEN-03-5  | 11591         | The buffalo soldiers                     | Shows up under T for The in the title browse list.                                                                                                                                  | CJ      |
| 12/3     | REF-01-1  | 10247         | A guide to the Indian tribes of Oklahoma | REF sticker on the spine and shelved in Reference, but the system has it as GEN / BOOK.                                                                                             | TD      |
| 12/3     | REF-01-2  | 15071         | A field guide to American windmills      | Same thing. REF sticker, shelved in Reference, system says GEN / BOOK.                                                                                                              | TD      |
| 12/3     | DVD-01-1  | 13225         | The cowboys                              | It is a DVD but it comes up as a BOOK.                                                                                                                                              | CJ      |
| 12/3     | Gallery 2 | 13928         | Saddles                                  | Not on the shelf because it is upstairs in the saddle exhibit case. Went up and looked. The other three saddle books (Ahlborn, Laird, Rice) are in there too, like the system says. | CJ      |
| 12/4     | MEND      | 13217         | The way to Rainy Mountain                | Pages 33-48 loose. Pulled for mending.                                                                                                                                              | CJ      |
| 12/4     | MEND      | 14868         | The log of a cowboy                      | Cover off. Pulled for mending.                                                                                                                                                      | CJ      |
| 12/4     | MEND      | 13969         | Carbine and lance                        | Front hinge split. Pulled for mending.                                                                                                                                              | CJ      |

## shelf\_scan\_2026-11-30\_to\_12-04.csv

[Open the file](inputs/shelf_scan_2026-11-30_to_12-04.csv) · CSV table, 16 KB

| seq | scanned\_at | operator | shelf | barcode |
|---|---|---|---|---|
| 1 | 2026-11-30 10:12:15 | CJ | GEN-01-1 | 32417000015584 |
| 2 | 2026-11-30 10:12:27 | CJ | GEN-01-1 | 32417000015253 |
| 3 | 2026-11-30 10:13:29 | CJ | GEN-01-1 | 32417000012474 |
| 4 | 2026-11-30 10:13:46 | CJ | GEN-01-1 | 32417000011898 |
| 5 | 2026-11-30 10:14:05 | CJ | GEN-01-1 | 32417000015592 |
| 6 | 2026-11-30 10:14:18 | CJ | GEN-01-1 | 32417000014546 |
| 7 | 2026-11-30 10:15:18 | CJ | GEN-01-1 | 32417000011369 |
| 8 | 2026-11-30 10:15:20 | CJ | GEN-01-1 | 32417000011369 |
| 9 | 2026-11-30 10:15:28 | CJ | GEN-01-1 | 32417000010809 |
| 10 | 2026-11-30 10:15:39 | CJ | GEN-01-1 | 32417000018521 |
| 11 | 2026-11-30 10:15:57 | CJ | GEN-01-1 | 32417000014835 |
| 12 | 2026-11-30 10:16:05 | CJ | GEN-01-1 | 32417000010932 |
| 13 | 2026-11-30 10:16:15 | CJ | GEN-01-1 | 32417000014025 |
| 14 | 2026-11-30 10:16:30 | CJ | GEN-01-1 | 32417000012839 |
| 15 | 2026-11-30 10:16:40 | CJ | GEN-01-1 | 32417000013860 |
| 16 | 2026-11-30 10:16:54 | CJ | GEN-01-1 | 32417000013902 |
| 17 | 2026-11-30 10:17:12 | CJ | GEN-01-1 | 32417000012169 |
| 18 | 2026-11-30 10:17:22 | CJ | GEN-01-1 | 32417000011542 |
| 19 | 2026-11-30 10:20:02 | CJ | GEN-01-2 | 32417000014918 |
| 20 | 2026-11-30 10:20:19 | CJ | GEN-01-2 | 32417000014116 |
| 21 | 2026-11-30 10:20:36 | CJ | GEN-01-2 | 32417000015303 |
| 22 | 2026-11-30 10:20:54 | CJ | GEN-01-2 | 32417000011567 |
| 23 | 2026-11-30 10:21:00 | CJ | GEN-01-2 | 32417000014173 |
| 24 | 2026-11-30 10:21:06 | CJ | GEN-01-2 | 32417000015410 |
| 25 | 2026-11-30 10:21:22 | CJ | GEN-01-2 | 32417000014942 |
| 26 | 2026-11-30 10:21:36 | CJ | GEN-01-2 | 32417000015113 |
| 27 | 2026-11-30 10:21:46 | CJ | GEN-01-2 | 32417000014561 |
| 28 | 2026-11-30 10:21:52 | CJ | GEN-01-2 | 32417000014579 |
| 29 | 2026-11-30 10:22:10 | CJ | GEN-01-2 | 32417000010346 |
| 30 | 2026-11-30 10:22:26 | CJ | GEN-01-2 | 32417000015170 |
| 31 | 2026-11-30 10:22:38 | CJ | GEN-01-2 | 32417000014801 |
| 32 | 2026-11-30 10:22:48 | CJ | GEN-01-2 | 32417000014348 |
| 33 | 2026-11-30 10:22:54 | CJ | GEN-01-2 | 32417000011484 |
| 34 | 2026-11-30 10:23:10 | CJ | GEN-01-2 | 32417000014413 |
| 35 | 2026-11-30 10:23:26 | CJ | GEN-01-2 | 32417000010718 |
| 36 | 2026-11-30 10:24:26 | CJ | GEN-01-3 | 32417000014827 |
| 37 | 2026-11-30 10:24:33 | CJ | GEN-01-3 | 32417000011104 |
| 38 | 2026-11-30 10:25:36 | CJ | GEN-01-3 | 32417000014454 |
| 39 | 2026-11-30 10:25:44 | CJ | GEN-01-3 | 32417000010304 |
| 40 | 2026-11-30 10:25:53 | CJ | GEN-01-3 | 32417000013795 |
| 41 | 2026-11-30 10:26:09 | CJ | GEN-01-3 | 32417000013274 |
| 42 | 2026-11-30 10:26:17 | CJ | GEN-01-3 | 32417000014603 |
| 43 | 2026-11-30 10:26:33 | CJ | GEN-01-3 | 32417000010288 |
| 44 | 2026-11-30 10:26:48 | CJ | GEN-01-3 | 32417000012581 |
| 45 | 2026-11-30 10:26:55 | CJ | GEN-01-3 | 32417000014678 |
| 46 | 2026-11-30 10:27:06 | CJ | GEN-01-3 | 32417000010940 |
| 47 | 2026-11-30 10:27:14 | CJ | GEN-01-3 | 32417000014082 |
| 48 | 2026-11-30 10:27:28 | CJ | GEN-01-3 | 32417000010767 |
| 49 | 2026-11-30 10:27:35 | CJ | GEN-01-3 | 32417000012532 |
| 50 | 2026-11-30 10:27:49 | CJ | GEN-01-3 | 32417000012946 |
| 51 | 2026-11-30 10:28:06 | CJ | GEN-01-3 | 32417000010734 |
| 52 | 2026-11-30 10:28:18 | CJ | GEN-01-3 | 32417000011583 |
| 53 | 2026-11-30 10:29:55 | CJ | GEN-01-4 | 32417000010684 |
| 54 | 2026-11-30 10:30:02 | CJ | GEN-01-4 | 32417000010882 |
| 55 | 2026-11-30 10:30:21 | CJ | GEN-01-4 | 32417000015352 |
| 56 | 2026-11-30 10:30:32 | CJ | GEN-01-4 | 32417000013035 |
| 57 | 2026-11-30 10:30:50 | CJ | GEN-01-4 | 32417000013043 |
| 58 | 2026-11-30 10:31:08 | CJ | GEN-01-4 | 32417000011468 |
| 59 | 2026-11-30 10:31:20 | CJ | GEN-01-4 | 32417000013654 |

… (255 more rows in the original file)
