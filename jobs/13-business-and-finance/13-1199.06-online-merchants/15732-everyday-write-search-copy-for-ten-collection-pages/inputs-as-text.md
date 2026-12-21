# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Storefront\_Copy\_Guide\_v4.docx

[Open the file](inputs/Storefront_Copy_Guide_v4.docx) · Word document, 40 KB

Wickenden Sash & Hardware Co., Providence, Rhode Island. Version 4, January 12, 2026. Kept by Abigail Castro, Marketing. This version replaces all earlier ones.

#### 1. Who we are writing for

Most of our customers own a house built before 1940 and are fixing the windows themselves. About a third are window restorers, carpenters and property managers who know the part they want and need to confirm a size. The page has to serve both. A homeowner should learn what the part is called and how to measure for it. A restorer should find the size and material in the first few lines.

#### 2. How we sound

- Plain, specific and calm, like a good person behind a hardware counter. Speak to the customer as "you" and of the company as "we".

- Give the size, the material or the method. "Solid brass, 2-1/2 in. base" is worth more than "high quality".

- No superlatives (best, finest, perfect), no exclamation points, no "welcome to our".

- Collection copy stays up all year, so no seasons, dates, sales or "new".

- We restore windows. We do not "renovate", "replace" or "upgrade" them, except where a search term uses the word.

#### 3. What a collection page carries

Lengths are in characters with spaces, or in words of visible text (HTML tags are not counted).

| **Part of the page**           | **Import column**                                      | **Length**                                       | **What it must do**                                                                                                                                                   |
|--------------------------------|--------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Page heading (H1)              | Title                                                  | 50 characters or fewer                           | Title case. Contains the primary term, singular or plural.                                                                                                            |
| Search title                   | Metafield: title_tag \[string\]                        | 60 characters or fewer, including the ending     | Primary term within the first 40 characters. Ends with " \| Wickenden Sash". One thought, not a list of keywords.                                                     |
| Search description             | Metafield: description_tag \[string\]                  | 120 to 155 characters                            | Primary term once. At least one hard fact (a size, material or finish). A reason to click. Different on every page.                                                   |
| Intro copy, above the products | Body HTML                                              | 50 to 80 words, one paragraph                    | Primary term in the first sentence. Says what is on the page and who or what it is for.                                                                               |
| Lower copy, below the products | Metafield: custom.lower_copy \[multi_line_text_field\] | 130 to 200 words, under two or three H2 headings | Tells the customer how to pick the right one: what to measure, how to match it, and what people usually get wrong. Ends by pointing to the next thing they will need. |

#### 4. Choosing the search terms

Every collection has one primary term and no two pages share one. Choose it from the keyword export as follows.

1.  It names what the page sells. Words that mean something else to most searchers, or that name a product we do not carry, are out whatever their volume.

2.  Its intent is commercial or transactional. How-to questions belong to the Bench Notes articles.

3.  Its keyword difficulty is 35 or lower. Above that the big-box stores hold the first page and we do not.

4.  It is not already held by another page in the keyword register.

5.  Of the terms left, take the one with the highest monthly volume.

Then choose three to five secondary terms. These may come from the keyword export or from Search Console. Favor terms where the page already sits between positions 5 and 20, since those move first, and terms customers use that differ from our own name for the part. The difficulty limit does not apply to secondary terms, but they must still name something on the page and must not be the primary term of another page. Use each one at least once, where it reads naturally, in any of the five parts.

Singular and plural count as the same term. Across the intro and lower copy together, use the primary term no more than five times, headings included. If a sentence sounds wrong with the term in it, change the sentence.

Record the choice in the keyword register, with volume and difficulty from the export. Separate secondary terms with semicolons.

#### 5. What we can and cannot say

- Write only about items marked Active in the product list. Leave out anything being sold through or not yet arrived.

- No prices and no stock levels. Both change without the copy being told.

- Shipping: "Free standard shipping on orders of \$75 or more in the contiguous United States." The threshold rose from \$50 on January 1, 2026, and older copy still shows the old figure. Wood sold in 7 ft lengths ships oversize and is not included, so do not mention free shipping on a page that sells it. Shipping is optional elsewhere.

- Country of origin: say "made in the USA" only where every item the sentence covers is listed as USA.

- No figures for energy or heating savings, and no promise of how long a part will last.

- Load and size figures come from the product list or from Gary Thibodeaux. Do not round or work out new ones.

- Where copy describes scraping, sanding or taking out old putty or paint, include this sentence as written: "Houses built before 1978 may have lead paint; follow EPA lead-safe work practices."

#### 6. Names and measurements

| **Write**                                                                 | **Not**                                    |
|---------------------------------------------------------------------------|--------------------------------------------|
| sash cord, window cord or sash rope for the braided cord                  | string, clothesline                        |
| weatherstripping for the material; weatherstrip for one length or product | weather stripping, except in a search term |
| unlacquered brass, oil-rubbed bronze, polished nickel                     | raw brass, ORB, PN                         |
| 1/4 in., 2-1/2 in., 7 ft, 40 lb                                           | 1/4", 2.5", 7', 40#                        |
| 1/2 x 3/4 in.                                                             | 1/2 by 3/4 inches, 1/2" X 3/4"             |
| No. 8 cord, No. 25 chain                                                  | \#8, size 8                                |

Give an imperial measurement as a fraction, with a hyphen between whole number and fraction. In headings and search titles, "inch" may be dropped if the meaning is clear.

#### 7. Links

Lower copy carries two to four links to other pages of ours that the customer is likely to need next. At least two go to collections. Use relative addresses (/collections/handle) and link words that name the page, never "click here". Link to each page once, and not to the page itself. Handles are in the collections export and are never changed. These articles may also be linked:

| **Bench Notes article**                   | **Address**                                               |
|-------------------------------------------|-----------------------------------------------------------|
| How to Replace Sash Cord                  | /blogs/bench-notes/how-to-replace-sash-cord               |
| How to Reglaze a Wood Window              | /blogs/bench-notes/how-to-reglaze-a-wood-window           |
| Installing Spring Bronze Weatherstripping | /blogs/bench-notes/install-spring-bronze-weatherstripping |
| Parts of a Double-Hung Window             | /blogs/bench-notes/parts-of-a-double-hung-window          |
| Measuring for Sash Locks and Lifts        | /blogs/bench-notes/measure-for-sash-locks-and-lifts       |

#### 8. HTML

Intro: one \<p\>. Lower copy: \<h2\>, \<p\>, \<ul\>, \<li\>, \<strong\> and \<a href\> only. The theme supplies the H1, so never put one in the copy. No inline styles, no &nbsp;, no \<br\>. Use straight quotation marks and apostrophes in the import file.

#### Changes

| **Version** | **Date**           | **Change**                                                                                 |
|-------------|--------------------|--------------------------------------------------------------------------------------------|
| 4           | January 12, 2026   | Free shipping threshold now \$75. Lower copy section added to the theme and to this guide. |
| 3           | September 30, 2025 | Keyword register started. Difficulty limit set at 35.                                      |
| 2           | March 4, 2024      | Search title ending shortened to "\| Wickenden Sash".                                      |

## Technical\_Notes\_Window\_Collections.docx

[Open the file](inputs/Technical_Notes_Window_Collections.docx) · Word document, 41 KB

#### Window collections: notes for the copy

Gary Thibodeaux, Product and Technical Manager. February 6, 2026

Ten collections, in the order they come up on a window job. Sizes of individual items are in the product list. What is here is the part the list does not tell you, plus what Frances Garza's desk hears on the phone.

##### Sash cord

The number is the diameter in 32nds of an inch. No. 8 is 8/32, which is 1/4 in. It is by far the most common size in houses.

| **Cord** | **Diameter** | **Sash weight, glass included** |
|----------|--------------|---------------------------------|
| No. 6    | 3/16 in.     | up to 15 lb                     |
| No. 7    | 7/32 in.     | up to 25 lb                     |
| No. 8    | 1/4 in.      | up to 40 lb                     |
| No. 10   | 5/16 in.     | up to 60 lb                     |
| No. 12   | 3/8 in.      | up to 80 lb                     |

Two things decide the size: the weight of the sash and the groove in the pulley. Weigh the sash on a bathroom scale. Do not measure the old cord, because it has stretched and flattened, and it may have been the wrong size to begin with. Measure the pulley.

A window with both sashes hung takes four cords. Figure about 20 ft per window, so a 100 ft hank does five ordinary windows. Very tall windows take more.

People paint the cord. Painted cord goes stiff and breaks at the pulley. The other mistake is hardware-store clothesline, which stretches until the weight sits on the bottom of the pocket. The polyester-core spot cord stretches less than all-cotton.

##### Sash chain

For heavy sash. We steer people to chain when a sash goes over 60 lb, when it has plate or insulated glass, or when cord keeps wearing through. The working loads in the product list are for one chain. We tell people to pick a chain that could carry the whole sash alone, even though two share it.

The pulley has to suit. A pulley with a narrow round groove made for cord will kink the chain. Our two combination pulleys take both: the 2 in. takes No. 25, the 2-1/4 in. ball-bearing takes No. 25 and No. 35. No. 45 is for big sash in schools and mills with their original chain pulleys still in place. None of the pulleys we sell take it.

Chain does not tie. You need a spiral fixture at the sash and a hook at the weight, one of each per chain, so one pack of four of each does a full window. The spiral fixture does not fit No. 45. Figure the same 20 ft per window as cord.

Bronze near salt water, zinc-plated steel inland.

##### Sash pulleys

Measure the old faceplate, length and width, and look at whether the ends are square or rounded. Then measure the wheel across. Faceplate first, because a plate smaller than the old mortise leaves a hole and a bigger one means chisel work.

| **Wheel**              | **Largest cord** | **Chain**                       |
|------------------------|------------------|---------------------------------|
| 1-3/4 in.              | No. 8, 1/4 in.   | No                              |
| 2 in.                  | No. 10, 5/16 in. | Combination pulley only: No. 25 |
| 2-1/4 in. ball-bearing | No. 12, 3/8 in.  | No. 25 or No. 35                |

Four to a double-hung window, two for each sash. People order two. Most old pulleys are not worn out, just painted solid, and can be cleaned and oiled. I do not mind the page saying so. Do not paint the wheel.

Only the faceplate shows, and only when the lower sash is open, so many customers buy the brass face for the front rooms and plain cast iron for the rest.

##### Sash locks

It sits on the meeting rail, where the two sashes come together, and it does more than lock. The cam pulls the two rails tight together, and that is what stops the rattle. If the rails do not line up, no lock will work. Fix the sash first, or use a keeper shim if the keeper side is low.

Measure the flat on top of the meeting rail, front to back. The standard 2-1/2 in. lock needs a full 1 in. Under that, use the narrow 2 in. lock with its 3/4 in. base. The acorn lever lock needs 1-1/8 in. One lock does for a sash up to 36 in. wide. Over that, use two, each set in about a quarter of the width from the side.

These are for wood double-hung windows. We get calls every week from people with vinyl or sliding windows, and we have nothing for them. We have no keyed locks either. Please do not write anything that suggests childproofing or burglar-proofing.

Unlacquered brass darkens with handling. Some people want that and some are upset by it, so say it.

##### Sash lifts

Goes on the bottom rail of the lower sash, inside. Three kinds: hook, bar and flush. Hook is what most plain houses had. A bar gives you room for four fingers, which suits a heavy sash. Flush sits in a mortise 3/8 in. deep, so it clears a shade or an inside storm, and it needs a rail at least 1-3/8 in. thick.

Match the screw centers to the old holes if you do not want to fill them. One lift in the middle up to 36 in. wide, two beyond that. A lift is for raising a sash that already moves. If people have to haul on it, the cords are broken or the sash is painted shut, and the lift will tear out of the rail.

##### Glazing putty and compound

People use putty and compound to mean the same thing. On our shelf, the linseed oil putty is whiting and oil and nothing else, and it can be bedded, tooled and softened again in the hands. The oil-based compound is the same idea with modern oils. It stays softer in the tub and costs less. Both are for wood sash. Steel windows need the steel sash compound, because metal does not draw any oil out of the putty and the ordinary kind stays soft.

The two mistakes. First, putty on bare dry wood: the wood drinks the oil and the putty cracks, so prime with an oil primer first. Second, painting too soon or never. It has to skin over (days are in the product list), and then it must be painted, with the paint lapped about 1/16 in. onto the glass to seal it.

One quart beds and faces about 12 to 14 panes of 8 x 10 in. Use the lead sentence on this page.

##### Glazing points

The points hold the glass. The putty only seals it. Same thing as glazier's points, and some people just say push points, which are the kind with two little shoulders you can press in with a putty knife. Triangles lie flatter and hide under a thin putty line. Stacked diamonds and triangles are for a point driver and do not work loose by hand; the driver is in Glazing Tools.

At least two to a side for an 8 x 10 in. pane, and never more than 8 in. apart on bigger glass. Two to a side is eight a pane, so a box of 100 does twelve panes. Press, do not hammer, and keep the point flat to the glass. Stainless for bathrooms and near salt water. Points are for wood sash only. Steel sash uses spring clips, and we do not carry them.

##### Bronze weatherstripping

Spring bronze is a flat strip nailed along one edge. The free edge springs out and closes the gap. It goes in the jamb where the sash slides, so it is out of sight when the window is shut. We also have it ready folded as a V. Neither is the sticky plastic V-strip from the home center.

Pick the width from the thickness of the sash or door: 1-1/8 in. strip for a 1-3/8 in. sash, 1-3/8 in. strip for a 1-3/4 in. sash or door. The 1-5/8 in. is for 2 in. and over. A 17 ft roll does the sides and head of one ordinary 3 x 7 ft door. A 3 x 5 ft double-hung window, done all round and at the meeting rail, takes about 20 ft.

Bronze nails only. Steel ones rust and stain, and they do not belong with bronze. The 17 ft rolls come with nails, the 100 ft rolls do not. It should not be painted. It darkens to brown.

Fit it after the cords and before the parting bead goes back. Interlocking is a separate page, with different tools and a different job.

##### Storm and screen hardware

This is for wood storms and wood screens, the kind you lift off and carry to the cellar. We do not carry clips, latches or any parts for aluminum triple-track storms, and people with those should know it from the first lines.

The hanger is in two pieces, a hook on the casing and a plate on the storm. A pair carries one storm. Storms and screens can share the same hooks on the house, so the swap takes no tools. You just need a pair of the plates on each. Weigh the storm: standard hangers to 30 lb a pair, the heavy ones to 50 lb.

Adjusters hold the bottom open for air, and one is enough for most storms. A hook and eye on each side pulls it shut. The numbered tacks come two of each number, one for the storm and one for the window, because no two openings in an old house are quite the same size.

##### Parting bead and stop

Parting bead is the thin strip in the groove between the two sashes. Stop is the moulding on the room side that holds the lower sash in. You have to take both out to get at the cords, and the bead usually breaks, which is why people come looking.

Measure the groove, not the old bead, which is fat with paint. 1/2 x 3/4 in. is the usual size. Bead is a friction fit. Do not glue or nail it tight, because the next person has to get it out. Seal the wood and wax the edges, and do not let paint build up where the sash rubs.

Everything is 7 ft long. Two lengths do the sides of most windows, and a third does the head. Stop adjusters are a screw in a slotted cup. They let you move the stop in or out a little when the sash swells or shrinks. Use the lead sentence here as well, since breaking out old bead breaks paint.

## collection\_import\_window\_2026-03.xlsx

[Open the file](inputs/collection_import_window_2026-03.xlsx) · Excel workbook, 8 KB

**Sheet: Import**

| ID | Handle | Command | Title | Body HTML | Metafield: title\_tag \[string\] | Metafield: description\_tag \[string\] | Metafield: custom.lower\_copy \[multi\_line\_text\_field\] |
|---|---|---|---|---|---|---|---|
| 271004461011 | sash-cord | UPDATE |   |   |   |   |   |
| 271004499059 | sash-chain | UPDATE |   |   |   |   |   |
| 271004556691 | sash-pulleys | UPDATE |   |   |   |   |   |
| 271004591859 | sash-locks | UPDATE |   |   |   |   |   |
| 271004634387 | sash-lifts | UPDATE |   |   |   |   |   |
| 271004707475 | glazing-putty | UPDATE |   |   |   |   |   |
| 271004722739 | glazing-points | UPDATE |   |   |   |   |   |
| 271004789235 | parting-bead-stop | UPDATE |   |   |   |   |   |
| 271004815987 | wood-storm-hardware | UPDATE |   |   |   |   |   |
| 271004857235 | bronze-weatherstripping | UPDATE |   |   |   |   |   |

**Sheet: Keyword register**

| Page type | Handle | Primary term | Monthly volume | Difficulty | Secondary terms | Last reviewed | Reviewed by |
|---|---|---|---|---|---|---|---|
| Collection | window-hardware | window sash hardware | 1600 | 22 | antique window hardware; old window parts; double hung window hardware | 2025-10-14 | Abigail Castro |
| Collection | sash-cord |   |   |   |   |   |   |
| Collection | sash-chain |   |   |   |   |   |   |
| Collection | sash-weights | sash weights | 2400 | 17 | window sash weights; cast iron window weights | 2025-10-14 | Abigail Castro |
| Collection | sash-pulleys |   |   |   |   |   |   |
| Collection | sash-locks |   |   |   |   |   |   |
| Collection | sash-lifts |   |   |   |   |   |   |
| Collection | window-restoration-kits | window restoration kit | 390 | 11 | sash cord repair kit; window repair kit | 2025-10-21 | Abigail Castro |
| Collection | glazing-putty |   |   |   |   |   |   |
| Collection | glazing-points |   |   |   |   |   |   |
| Collection | glazing-tools | glazing tools | 590 | 16 | glazing point driver; glazing knife | 2025-10-21 | Abigail Castro |
| Collection | parting-bead-stop |   |   |   |   |   |   |
| Collection | wood-storm-hardware |   |   |   |   |   |   |
| Collection | bronze-weatherstripping |   |   |   |   |   |   |
| Collection | interlocking-weatherstrip | interlocking weatherstripping | 480 | 11 | zinc weatherstripping; door interlock | 2025-11-04 | Abigail Castro |
| Collection | casement-hardware | casement window hardware | 2900 | 33 | casement stay; casement window latch | 2025-11-04 | Abigail Castro |
| Collection | transom-hardware | transom window hardware | 720 | 14 | transom operator; transom catch | 2025-11-18 | Abigail Castro |
| Collection | linseed-paint-primer | linseed oil paint | 2900 | 30 | oil primer for windows; raw linseed oil | 2025-11-04 | Abigail Castro |
| Collection | shutter-hardware | shutter hardware | 2900 | 26 | shutter dogs; pintle hinges | 2025-12-02 | Abigail Castro |
| Collection | door-knobs-rosettes | antique door knobs | 8100 | 34 | glass door knobs; porcelain door knobs | 2025-12-02 | Abigail Castro |
| Collection | mortise-locks | antique mortise lock | 1900 | 22 | mortise lock parts; skeleton key lock | 2025-12-02 | Abigail Castro |
| Collection | door-hinges | ball tip hinges | 590 | 12 | steeple hinges; antique door hinges | 2026-01-13 | Abigail Castro |
| Collection | cabinet-latches | vintage cabinet latches | 1600 | 19 | cupboard turns; ice box latches | 2026-01-13 | Abigail Castro |
| Collection | picture-rail-hooks | picture rail hooks | 4400 | 25 | picture molding hooks; picture rail hangers | 2026-01-13 | Abigail Castro |
| Collection | floor-registers | cast iron floor registers | 1000 | 18 | antique floor registers; floor grille | 2026-01-13 | Abigail Castro |
| Collection | restoration-glass | restoration glass | 880 | 21 | wavy glass; antique window glass | 2025-11-18 | Abigail Castro |
| Collection | last-of-the-lot | none (not for search) |   |   |   | 2025-12-02 | Abigail Castro |
| Article | how-to-replace-sash-cord | how to replace sash cord | 1300 | 21 | how to replace window sash cord | 2025-12-16 | Abigail Castro |
| Article | how-to-reglaze-a-wood-window | how to glaze a window | 3600 | 32 | how to reglaze old windows; how long does glazing putty take to dry | 2025-12-16 | Abigail Castro |
| Article | install-spring-bronze-weatherstripping | how to install spring bronze weatherstripping | 210 | 9 |   | 2025-12-16 | Abigail Castro |
| Article | parts-of-a-double-hung-window | parts of a window | 8100 | 37 | double hung window parts | 2025-12-16 | Abigail Castro |
| Article | measure-for-sash-locks-and-lifts | how to measure for a sash lock | 20 | 6 |   | 2025-12-16 | Abigail Castro |

## collections\_export\_2026-02-10.csv

[Open the file](inputs/collections_export_2026-02-10.csv) · CSV table, 9 KB

| ID | Handle | Title | Body HTML | Sort Order | Products Count | Published | Metafield: title\_tag \[string\] | Metafield: description\_tag \[string\] | Metafield: custom.lower\_copy \[multi\_line\_text\_field\] | Updated At |
|---|---|---|---|---|---|---|---|---|---|---|
| 271004420883 | window-hardware | Window Hardware for Old Houses | &lt;p&gt;Window sash hardware for double-hung, casement and transom windows, from pulleys and cord to locks and lifts. Start here if you are not sure what the part is called.&lt;/p&gt; | Best Selling | 94 | TRUE | Window Sash Hardware for Old Houses \| Wickenden Sash | Window sash hardware for old houses: cord, pulleys, locks, lifts and glazing supplies. Find the part by name or by where it sits on the window. |   | 2025-10-14 15:29:34 -0400 |
| 271004461011 | sash-cord | Sash Cord | &lt;p&gt;Welcome to our sash cord and chain section! We have a great selection of the best sash cord, sash chain, and window rope for all of your window needs. Orders over \$50 ship free.&lt;/p&gt; | Best Selling | 9 | TRUE | Sash Cord and Chain \| Wickenden Sash | Shop sash cord and sash chain for old windows. Best quality. Free shipping over \$50. |   | 2024-03-12 9:50:25 -0400 |
| 271004499059 | sash-chain | Sash Chain | &lt;p&gt;Chain for heavy windows. Sold by the foot.&lt;/p&gt; | Best Selling | 9 | TRUE | Sash Chain | Shop sash cord and sash chain for old windows. Best quality. Free shipping over \$50. |   | 2023-10-30 10:27:20 -0400 |
| 271004534547 | sash-weights | Sash Weights | &lt;p&gt;Cast iron sash weights from 4 to 14 lb, plus add-on weights for sash that gained a few pounds with new glass.&lt;/p&gt; | Best Selling | 11 | TRUE | Cast Iron Sash Weights, 4 to 14 lb \| Wickenden Sash | Cast iron sash weights from 4 to 14 lb, and add-on weights for sash with heavier glass. Weigh the sash first, then match the pair. |   | 2025-10-14 9:55:21 -0400 |
| 271004556691 | sash-pulleys | Pulleys | &lt;p&gt;Pulleys for windows. Please measure before ordering, as returns on installed pulleys are not accepted.&lt;/p&gt; | Best Selling | 7 | TRUE | Pulleys \| Wickenden Sash |   |   | 2022-09-19 11:10:14 -0400 |
| 271004591859 | sash-locks | Window Locks &amp; Latches | &lt;p&gt;&lt;span style="font-size: 14px;"&gt;Our window locks are the finest you will find anywhere. Available in many finishes. Installs in minutes and cuts your heating bills.&lt;/span&gt;&lt;/p&gt; | Best Selling | 11 | TRUE | Window Locks, Window Latches, Sash Locks, Antique Window Locks, Brass Locks \| Wickenden Sash | Window locks, window latches, sash locks, antique window locks, brass window locks and more for your old house windows at Wickenden Sash of Providence, Rhode Island, shipping nationwide. |   | 2023-10-30 10:21:25 -0400 |
| 271004634387 | sash-lifts | Lifts and Pulls |   | Best Selling | 9 | TRUE | Lifts and Pulls \| Wickenden Sash | Lifts and pulls for your windows. |   | 2023-11-06 13:10:18 -0500 |
| 271004672019 | window-restoration-kits | Window Restoration Kits | &lt;p&gt;Window restoration kits with the cord, points, putty and bead for one or four double-hung windows.&lt;/p&gt; | Best Selling | 6 | TRUE | Window Restoration Kits for Wood Sash \| Wickenden Sash | Window restoration kits with the cord, points, putty and parting bead to bring back one or four double-hung windows. Pick your cord size. |   | 2025-10-21 11:40:57 -0400 |
| 271004707475 | glazing-putty | Putty | &lt;p&gt;Everything you need to putty a window. Linseed putty, glazing compound, steel sash compound. NEW: latex tubes!&lt;/p&gt; | Best Selling | 9 | TRUE | Putty \| Wickenden Sash | Putty and glazing points for window glass. Orders over \$50 ship free. |   | 2023-10-30 15:26:32 -0400 |
| 271004722739 | glazing-points | Points | &lt;p&gt;Everything you need to putty a window.&lt;/p&gt; | Best Selling | 7 | TRUE | Points \| Wickenden Sash | Putty and glazing points for window glass. Orders over \$50 ship free. |   | 2023-11-06 12:35:41 -0500 |
| 271004766739 | glazing-tools | Glazing Tools | &lt;p&gt;Glazing tools for taking out old putty and setting new glass: hacking knives, stiff and bent putty knives, point drivers and steam boxes.&lt;/p&gt; | Best Selling | 19 | TRUE | Glazing Tools: Putty Knives, Drivers \| Wickenden Sash | Glazing tools for old wood windows: putty knives, hacking knives, point drivers and glass pliers, chosen by people who use them. |   | 2025-10-21 14:17:26 -0400 |
| 271004789235 | parting-bead-stop | Parting Bead &amp; Stop | &lt;p&gt;Wood parting bead and stop in 7 ft lengths. Ships oversize.&lt;/p&gt; | Best Selling | 8 | TRUE | Parting Bead &amp; Stop |   |   | 2024-03-12 10:20:27 -0400 |
| 271004815987 | wood-storm-hardware | Storm &amp; Screen Hardware | &lt;p&gt;Get ready for winter 2023! Hangers, hooks, and tags for your storms.&lt;/p&gt; | Best Selling | 9 | TRUE | Storm &amp; Screen Hardware for Winter \| Wickenden Sash | Get ready for winter with storm window hardware from Wickenden Sash. |   | 2023-10-30 12:26:19 -0400 |
| 271004857235 | bronze-weatherstripping | Weatherstripping | &lt;p&gt;Stop drafts! Our bronze weatherstripping will last forever and can save you up to 30% on heating. Also see our interlocking weatherstrip.&lt;/p&gt; | Best Selling | 7 | TRUE | Weather Stripping for Windows and Doors \| Wickenden Sash |   |   | 2023-11-06 15:55:33 -0500 |
| 271004880595 | interlocking-weatherstrip | Interlocking Weatherstrip | &lt;p&gt;Interlocking weatherstripping in zinc and bronze for doors and casements, sold in 7 ft sets.&lt;/p&gt; | Best Selling | 8 | TRUE | Interlocking Weatherstripping, 7 ft Sets \| Wickenden Sash | Interlocking weatherstripping in zinc and bronze for old doors and casement windows. Sold in 7 ft sets with nails and corner pieces. |   | 2025-11-04 13:47:13 -0500 |
| 271004924467 | casement-hardware | Casement Window Hardware | &lt;p&gt;Casement window hardware for wood sash: stays, adjusters, fasteners and butt hinges, with left and right hand parts marked.&lt;/p&gt; | Best Selling | 31 | TRUE | Casement Window Hardware for Wood Sash \| Wickenden Sash | Casement window hardware for wood sash: stays, sliding adjusters, fasteners and hinges. See how to tell left hand from right before you order. |   | 2025-11-04 13:16:35 -0500 |
| 271004962931 | transom-hardware | Transom Window Hardware | &lt;p&gt;Transom window hardware: operators, catches, chains and pivots for doors and high sash.&lt;/p&gt; | Best Selling | 22 | TRUE | Transom Window Hardware and Operators \| Wickenden Sash | Transom window hardware for old houses: surface operators, catches, pivots and chains, in solid brass and oil-rubbed bronze. |   | 2025-11-18 13:54:41 -0500 |
| 271004989395 | linseed-paint-primer | Linseed Oil Paint &amp; Primer | &lt;p&gt;Linseed oil paint and oil primers for wood sash and trim, in quarts and gallons.&lt;/p&gt; | Best Selling | 24 | TRUE | Linseed Oil Paint and Primer \| Wickenden Sash | Linseed oil paint and oil primers for old wood windows, sash and trim. Eighteen colors in quarts and gallons, with drying times listed. |   | 2025-11-04 9:43:44 -0500 |
| 271005009939 | shutter-hardware | Shutter Hardware | &lt;p&gt;Shutter hardware for working shutters: strap hinges, pintles, shutter dogs and slide bolts.&lt;/p&gt; | Best Selling | 36 | TRUE | Shutter Hardware for Working Shutters \| Wickenden Sash | Shutter hardware for shutters that really close: pintles, strap hinges, shutter dogs and slide bolts in hot-dip galvanized and black iron. |   | 2025-12-02 14:20:17 -0500 |
| 271005061651 | door-knobs-rosettes | Antique-Style Door Knobs &amp; Rosettes | &lt;p&gt;Antique door knobs in glass, porcelain and brass, with rosettes and spindles to fit old mortise locks.&lt;/p&gt; | Best Selling | 58 | TRUE | Antique Door Knobs, Glass and Porcelain \| Wickenden Sash | Antique door knobs in glass, porcelain and brass that fit old mortise locks. Rosettes, spindles and set screws sold separately. |   | 2025-12-02 10:32:26 -0500 |
| 271005081587 | mortise-locks | Mortise Locks | &lt;p&gt;Antique mortise locks and new replacements for interior doors, with a guide to measuring backset.&lt;/p&gt; | Best Selling | 17 | TRUE | Antique Mortise Locks and Parts \| Wickenden Sash | Antique mortise lock replacements for old interior doors. Measure case height and backset, then match the keyhole spacing. |   | 2025-12-02 10:40:35 -0500 |
| 271005128147 | door-hinges | Ball-Tip &amp; Steeple Hinges | &lt;p&gt;Ball tip hinges and steeple hinges in five finishes for old interior doors.&lt;/p&gt; | Best Selling | 42 | TRUE | Ball Tip Hinges and Steeple Hinges \| Wickenden Sash | Ball tip hinges and steeple hinges for old interior doors, in 3, 3-1/2 and 4 inch sizes. Match the screw holes with our printable template. |   | 2026-01-13 10:19:24 -0500 |
| 271005151507 | cabinet-latches | Cabinet Latches | &lt;p&gt;Cabinet latches for old kitchens and pantries: cupboard turns, ice box latches and catches.&lt;/p&gt; | Best Selling | 27 | TRUE | Cabinet Latches and Cupboard Turns \| Wickenden Sash | Vintage cabinet latches, cupboard turns and ice box latches for old kitchens and pantries, for inset and half-overlay doors. |   | 2026-01-13 16:20:15 -0500 |
| 271005178675 | picture-rail-hooks | Picture Rail Hooks | &lt;p&gt;Picture rail hooks in brass and steel for standard moulding, sold singly and by the dozen.&lt;/p&gt; | Best Selling | 9 | TRUE | Picture Rail Hooks for Old Moulding \| Wickenden Sash | Picture rail hooks in solid brass and steel, rated to 50 lb. Check the top of your moulding against our profile drawing. |   | 2026-01-13 16:25:32 -0500 |
| 271005232915 | floor-registers | Floor Registers | &lt;p&gt;Cast iron floor registers and wall grilles in scroll and honeycomb patterns.&lt;/p&gt; | Best Selling | 33 | TRUE | Cast Iron Floor Registers \| Wickenden Sash | Cast iron floor registers and wall grilles in scroll and honeycomb patterns. Measure the duct opening, not the old register. |   | 2026-01-13 14:18:13 -0500 |
| 271005257203 | restoration-glass | Restoration Glass | &lt;p&gt;Restoration glass with light or full distortion, cut to size in our Providence shop.&lt;/p&gt; | Best Selling | 4 | TRUE | Restoration Glass Cut to Size \| Wickenden Sash | Restoration glass with light or full distortion, cut to size to match old wavy panes. Measure the opening and take off 1/8 inch. |   | 2025-11-18 10:38:49 -0500 |
| 271005285235 | last-of-the-lot | Last of the Lot | &lt;p&gt;Odd lots and discontinued pieces. Final sale.&lt;/p&gt; | Created Descending | 21 | TRUE | Last of the Lot \| Wickenden Sash | Odd lots, single pieces and discontinued finishes from the Wickenden Sash shelves. All final sale. |   | 2025-12-02 12:45:10 -0500 |

## keywords\_us\_2026-02-10.csv

[Open the file](inputs/keywords_us_2026-02-10.csv) · CSV table, 30 KB

| Keyword | Intent | Volume | Trend | Keyword Difficulty | CPC (USD) | Competitive Density | SERP Features | Number of Results |
|---|---|---|---|---|---|---|---|---|
| weather stripping | Commercial, Transactional | 60500 | 0.64,0.78,0.92,1.00,0.96,0.93,0.90,0.96,0.99,0.76,0.63,0.64 | 71 | 1.08 | 0.66 | Shopping ads, People also ask, Reviews | 408839297 |
| door weather stripping | Commercial, Transactional | 49500 | 0.61,0.86,1.00,0.89,1.00,0.80,0.96,1.00,0.88,0.78,0.62,0.56 | 66 | 1.12 | 0.88 | Shopping ads, People also ask | 437482976 |
| door sweep | Transactional | 40500 | 0.59,0.80,1.00,1.00,0.87,0.97,0.96,0.95,0.87,0.77,0.58,0.64 | 55 | 0.94 | 0.65 | Shopping ads, Image pack, People also ask, Reviews | 186833774 |
| storm windows | Commercial | 40500 | 0.69,0.82,1.00,1.00,1.00,0.92,0.86,0.91,0.85,0.67,0.64,0.66 | 48 | 3.42 | 0.65 | People also ask | 328108601 |
| plumbers putty | Commercial, Transactional | 33100 | 0.68,0.88,1.00,0.97,1.00,0.98,0.84,0.98,0.99,0.77,0.58,0.61 | 51 | 0.68 | 0.87 | Shopping ads, People also ask, Reviews | 104046143 |
| quarter round molding | Transactional | 33100 | 0.71,0.80,1.00,0.96,1.00,0.94,0.94,0.93,0.87,0.67,0.55,0.64 | 46 | 0.97 | 0.66 | Shopping ads, Image pack, People also ask | 118016996 |
| window locks | Commercial, Transactional | 27100 | 0.61,0.86,0.91,1.00,0.96,0.93,0.90,0.99,1.00,0.81,0.64,0.55 | 52 | 1.46 | 0.81 | Shopping ads, Image pack | 167005825 |
| window trim | Commercial | 27100 | 0.61,0.87,1.00,0.90,0.94,0.91,0.86,1.00,1.00,0.81,0.57,0.57 | 49 | 1.31 | 0.95 |   | 85730892 |
| window weather stripping | Commercial, Transactional | 22200 | 0.67,0.80,1.00,1.00,0.89,0.89,0.91,0.93,0.87,0.74,0.54,0.61 | 58 | 1.16 | 0.93 | Shopping ads, Reviews | 148812756 |
| rope pulley | Commercial | 18100 | 0.68,0.74,1.00,0.92,1.00,0.86,0.86,0.92,1.00,0.70,0.64,0.62 | 42 | 0.66 | 0.61 | Image pack | 137036487 |
| cotton rope | Commercial, Transactional | 14800 | 0.62,0.74,1.00,1.00,0.92,0.83,0.90,1.00,0.98,0.74,0.60,0.64 | 47 | 0.74 | 0.90 | Shopping ads, Image pack, People also ask | 109559780 |
| window sash | Informational, Commercial | 14800 | 0.70,0.82,1.00,0.90,0.92,0.81,0.96,1.00,0.98,0.78,0.58,0.65 | 45 | 1.62 | 0.95 | Image pack, People also ask, Reviews | 34057399 |
| sash windows | Informational | 12100 | 0.60,0.76,1.00,0.95,1.00,0.85,0.96,0.92,1.00,0.82,0.64,0.64 | 42 | 1.74 | 0.08 | People also ask | 94187453 |
| window glazing | Informational, Commercial | 12100 | 0.69,0.80,0.92,1.00,0.93,0.90,0.97,0.99,0.89,0.77,0.60,0.58 | 44 | 2.14 | 0.93 | People also ask, Reviews | 84756761 |
| parts of a window | Informational | 8100 | 0.66,0.77,1.00,0.94,0.89,0.96,0.85,0.90,1.00,0.82,0.57,0.60 | 37 | 0.94 | 0.19 | Image pack, People also ask, Reviews | 22620584 |
| clothesline rope | Transactional | 6600 | 0.72,0.82,1.00,0.98,0.97,0.80,0.83,0.95,0.91,0.69,0.58,0.56 | 39 | 0.69 | 0.85 | Shopping ads, Image pack | 58424138 |
| window hardware | Commercial, Transactional | 6600 | 0.69,0.86,0.98,0.90,1.00,0.97,0.95,1.00,1.00,0.82,0.66,0.65 | 43 | 1.35 | 0.78 | Shopping ads, Image pack | 28980655 |
| window sash replacement | Commercial | 6600 | 0.62,0.75,1.00,1.00,0.85,0.97,0.97,1.00,0.95,0.72,0.59,0.60 | 46 | 3.88 | 0.81 |   | 33258610 |
| custom sash | Transactional | 5400 | 0.68,0.79,0.92,1.00,0.89,0.85,0.89,0.90,0.95,0.69,0.64,0.56 | 29 | 1.58 | 0.92 | Shopping ads, People also ask | 46648419 |
| sliding window lock | Transactional | 5400 | 0.61,0.92,0.91,0.96,0.84,0.89,0.81,1.00,1.00,0.79,0.61,0.56 | 40 | 1.09 | 0.66 | Shopping ads, People also ask | 17938856 |
| window lift motor | Transactional | 5400 | 0.73,0.90,0.94,1.00,0.97,0.86,0.86,0.92,0.96,0.74,0.58,0.62 | 34 | 0.88 | 0.66 | Shopping ads, Image pack, People also ask | 9035116 |
| sash cord | Commercial, Transactional | 4400 | 0.65,0.79,0.98,1.00,1.00,0.95,0.97,0.93,0.91,0.68,0.57,0.58 | 26 | 0.92 | 0.81 | Shopping ads, Image pack, People also ask | 36025010 |
| window latch | Commercial, Transactional | 4400 | 0.66,0.88,1.00,1.00,1.00,0.91,0.89,0.93,0.86,0.73,0.58,0.56 | 41 | 1.12 | 0.70 | Shopping ads, People also ask | 18512550 |
| window putty | Commercial, Transactional | 4400 | 0.70,0.92,0.97,1.00,1.00,0.85,0.87,0.98,1.00,0.71,0.65,0.57 | 41 | 0.83 | 0.73 | Shopping ads, Reviews | 33738482 |
| glazing compound | Commercial, Transactional | 3600 | 0.64,0.75,0.98,1.00,0.93,0.88,0.98,1.00,0.93,0.73,0.63,0.58 | 39 | 0.86 | 0.66 | Shopping ads, Image pack, Reviews | 4721111 |
| how to glaze a window | Informational | 3600 | 0.68,0.89,1.00,1.00,0.84,0.86,0.88,0.95,0.89,0.72,0.56,0.56 | 32 | 0.77 | 0.12 | Image pack, People also ask, Video | 26869274 |
| window lift | Commercial | 3600 | 0.68,0.82,0.88,1.00,0.99,0.92,0.99,0.99,0.92,0.75,0.54,0.63 | 38 | 1.09 | 0.87 | Image pack | 8620456 |
| casement window hardware | Commercial, Transactional | 2900 | 0.68,0.91,1.00,1.00,0.87,0.95,0.83,1.00,0.84,0.66,0.58,0.56 | 33 | 1.39 | 0.95 | Shopping ads, Reviews | 10830144 |
| glazing putty | Commercial, Transactional | 2900 | 0.70,0.76,1.00,0.98,0.89,0.88,0.79,0.89,0.94,0.76,0.66,0.62 | 28 | 0.91 | 0.97 | Shopping ads, Image pack, People also ask, Reviews | 19040476 |
| linseed oil paint | Commercial, Transactional | 2900 | 0.62,0.88,1.00,1.00,0.93,0.96,0.98,1.00,0.87,0.73,0.61,0.68 | 30 | 1.27 | 0.63 | Shopping ads, Image pack, People also ask, Reviews | 8918330 |
| pageant sash | Transactional | 2900 | 0.68,0.78,1.00,1.00,0.90,0.90,0.96,0.89,0.97,0.78,0.66,0.59 | 21 | 1.22 | 0.91 | Shopping ads, Reviews | 20222778 |
| sash lock | Commercial, Transactional | 2900 | 0.72,0.82,0.90,0.99,0.98,0.97,0.94,1.00,1.00,0.80,0.61,0.58 | 23 | 1.18 | 0.74 | Shopping ads, Image pack, Reviews | 25853475 |
| window handles | Commercial, Transactional | 2900 | 0.62,0.87,1.00,0.95,0.96,0.97,0.94,0.95,1.00,0.77,0.56,0.66 | 44 | 1.23 | 0.92 | Shopping ads | 11793986 |
| child proof window lock | Transactional | 2400 | 0.69,0.88,1.00,0.93,1.00,0.91,0.97,0.99,1.00,0.76,0.57,0.61 | 33 | 1.06 | 0.89 | Shopping ads, People also ask | 17478792 |
| glazing points | Commercial, Transactional | 2400 | 0.66,0.87,1.00,0.97,0.84,0.90,0.93,1.00,0.92,0.75,0.54,0.63 | 17 | 0.72 | 0.98 | Shopping ads, Image pack, People also ask, Reviews | 19821389 |
| sash weights | Commercial, Transactional | 2400 | 0.67,0.91,0.93,1.00,0.94,0.81,0.91,0.90,0.89,0.68,0.56,0.67 | 17 | 0.76 | 0.66 | Shopping ads, Image pack, People also ask, Reviews | 4208992 |
| storm window clips | Transactional | 2400 | 0.68,0.85,1.00,1.00,0.89,0.87,0.86,1.00,0.98,0.80,0.61,0.68 | 26 | 0.87 | 0.62 | Shopping ads, People also ask, Reviews | 19529839 |
| window glazing putty | Commercial, Transactional | 2400 | 0.61,0.82,1.00,0.93,0.89,0.97,0.83,1.00,0.93,0.77,0.58,0.64 | 27 | 0.94 | 0.77 | Shopping ads, People also ask, Reviews | 16652952 |
| window sash lock | Commercial, Transactional | 2400 | 0.58,0.78,0.96,1.00,0.94,0.84,0.97,1.00,1.00,0.72,0.65,0.62 | 22 | 1.21 | 0.67 | Shopping ads, Image pack, People also ask | 18133868 |
| bondo glazing putty | Transactional | 1900 | 0.70,0.76,1.00,1.00,0.86,0.94,0.98,0.95,0.95,0.73,0.56,0.57 | 22 | 0.61 | 0.61 | Shopping ads, Reviews | 10031436 |
| curtain pulley | Transactional | 1900 | 0.64,0.93,0.97,0.92,0.93,0.90,0.91,1.00,0.93,0.85,0.55,0.60 | 24 | 0.72 | 0.76 | Shopping ads, People also ask, Reviews | 11439332 |
| double hung window hardware | Commercial, Transactional | 1900 | 0.70,0.88,0.92,1.00,0.87,0.95,0.96,0.91,0.92,0.70,0.59,0.65 | 38 | 1.48 | 0.72 | Shopping ads, Reviews | 15916145 |
| sash window lock | Commercial | 1900 | 0.69,0.88,0.92,0.91,0.94,0.91,0.82,1.00,0.96,0.81,0.65,0.60 | 27 | 1.40 | 0.84 | Image pack | 12800295 |
| storm window hardware | Commercial, Transactional | 1900 | 0.72,0.83,0.98,1.00,0.85,0.88,0.84,1.00,1.00,0.73,0.56,0.56 | 29 | 1.05 | 0.71 | Shopping ads | 6105535 |
| v strip weather stripping | Commercial, Transactional | 1900 | 0.61,0.86,1.00,1.00,0.96,0.86,0.81,1.00,1.00,0.71,0.57,0.62 | 36 | 0.99 | 0.79 | Shopping ads, Image pack | 7521385 |
| window balance springs | Transactional | 1900 | 0.62,0.91,1.00,0.93,0.91,0.93,0.86,0.98,0.95,0.70,0.58,0.64 | 32 | 1.07 | 0.63 | Shopping ads, People also ask | 11838339 |
| window glazing compound | Commercial, Transactional | 1900 | 0.59,0.84,0.93,1.00,0.84,0.89,0.98,1.00,0.93,0.77,0.63,0.64 | 32 | 0.95 | 0.80 | Shopping ads, Image pack, People also ask | 16431178 |
| window pulley | Commercial | 1900 | 0.63,0.80,0.98,1.00,1.00,0.85,0.93,1.00,0.85,0.78,0.59,0.67 | 36 | 0.90 | 0.76 | People also ask, Reviews | 7562183 |
| window sash cord | Commercial, Transactional | 1900 | 0.61,0.87,1.00,0.98,0.86,0.90,0.86,0.89,0.86,0.72,0.53,0.56 | 24 | 0.95 | 0.62 | Shopping ads, People also ask, Reviews | 6118347 |
| window sash weights | Commercial, Transactional | 1900 | 0.63,0.91,0.92,1.00,0.94,0.95,0.90,1.00,1.00,0.76,0.57,0.59 | 15 | 0.79 | 0.77 | Shopping ads, Image pack, People also ask | 10021834 |
| bridesmaid sash | Transactional | 1600 | 0.72,0.87,1.00,1.00,0.89,0.80,0.93,0.91,0.97,0.67,0.60,0.62 | 18 | 0.83 | 0.69 | Shopping ads, Image pack | 7820979 |
| bronze weatherstripping | Commercial, Transactional | 1600 | 0.65,0.82,0.94,0.94,0.97,0.81,0.89,1.00,0.94,0.78,0.64,0.63 | 19 | 1.19 | 0.79 | Shopping ads, Image pack, People also ask | 7774534 |
| double hung window lock | Commercial, Transactional | 1600 | 0.61,0.86,0.96,1.00,0.95,0.97,0.95,1.00,1.00,0.68,0.61,0.58 | 37 | 1.55 | 0.83 | Shopping ads, Image pack, People also ask | 7121346 |
| double hung window parts | Transactional | 1600 | 0.60,0.92,0.89,1.00,1.00,0.92,0.83,1.00,0.91,0.72,0.64,0.64 | 40 | 1.41 | 0.72 | Shopping ads, Image pack, Reviews | 6467918 |
| glazier points | Commercial, Transactional | 1600 | 0.61,0.82,1.00,1.00,1.00,0.92,0.88,0.99,0.87,0.70,0.53,0.65 | 16 | 0.70 | 0.92 | Shopping ads, Image pack, People also ask | 2401427 |
| how to fix a sash window | Informational | 1600 | 0.69,0.79,0.97,0.98,1.00,0.99,0.84,1.00,0.90,0.71,0.64,0.63 | 31 | 1.44 | 0.14 | Image pack, People also ask, Video, Reviews | 12078597 |
| larson storm window parts | Transactional, Navigational | 1600 | 0.62,0.84,1.00,0.89,0.88,0.94,0.81,1.00,0.93,0.76,0.54,0.61 | 20 | 0.86 | 0.66 | Shopping ads, Image pack | 2468107 |
| power window lift | Commercial | 1600 | 0.67,0.91,0.98,0.98,0.98,0.90,0.98,1.00,0.95,0.84,0.66,0.70 | 30 | 0.93 | 0.79 | Image pack, Reviews | 4216295 |
| window sash hardware | Commercial, Transactional | 1600 | 0.71,0.91,1.00,0.98,0.91,0.91,0.87,1.00,0.98,0.82,0.65,0.56 | 22 | 1.22 | 0.78 | Shopping ads, People also ask, Reviews | 12753056 |

… (135 more rows in the original file)

## product\_list\_window\_collections\_2026-02-10.xlsx

[Open the file](inputs/product_list_window_collections_2026-02-10.xlsx) · Excel workbook, 12 KB

**Sheet: Products**

| SKU | Product | Collection handle | Material | Finish or color | Size or use | Sold by | Price (USD) | Country of origin | On hand | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| SC-06-100 | Braided Cotton Sash Cord No. 6 | sash-cord | Cotton, braided, waxed finish | Natural | 3/16 in. dia. | 100 ft hank | 24.5 | USA | 62 | Active |
| SC-07-100 | Braided Cotton Sash Cord No. 7 | sash-cord | Cotton, braided, waxed finish | Natural | 7/32 in. dia. | 100 ft hank | 27 | USA | 88 | Active |
| SC-08-100 | Braided Cotton Sash Cord No. 8 | sash-cord | Cotton, braided, waxed finish | Natural | 1/4 in. dia. | 100 ft hank | 29.5 | USA | 241 | Active |
| SC-08-050 | Braided Cotton Sash Cord No. 8, half hank | sash-cord | Cotton, braided, waxed finish | Natural | 1/4 in. dia. | 50 ft hank | 17 | USA | 115 | Active |
| SC-08-1200 | Braided Cotton Sash Cord No. 8, reel | sash-cord | Cotton, braided, waxed finish | Natural | 1/4 in. dia. | 1,200 ft reel | 298 | USA | 6 | Active |
| SC-10-100 | Braided Cotton Sash Cord No. 10 | sash-cord | Cotton, braided, waxed finish | Natural | 5/16 in. dia. | 100 ft hank | 38.5 | USA | 47 | Active |
| SC-12-100 | Braided Cotton Sash Cord No. 12 | sash-cord | Cotton, braided, waxed finish | Natural | 3/8 in. dia. | 100 ft hank | 49 | USA | 19 | Active |
| SC-08P-100 | Spot Cord No. 8, polyester core | sash-cord | Cotton cover, polyester core | White with blue tracer | 1/4 in. dia. | 100 ft hank | 34 | USA | 53 | Active |
| SC-08N-100 | Solid Braid Nylon Cord No. 8 | sash-cord | Nylon | White | 1/4 in. dia. | 100 ft hank | 21 | China | 9 | Discontinued, sell through |
| CH-25-ST | Sash Chain No. 25, steel | sash-chain | Steel | Zinc plated | Working load 75 lb | By the foot | 1.35 | USA | 1860 | Active |
| CH-25-BZ | Sash Chain No. 25, bronze | sash-chain | Solid bronze | Unlacquered | Working load 75 lb | By the foot | 4.6 | USA | 740 | Active |
| CH-35-ST | Sash Chain No. 35, steel | sash-chain | Steel | Zinc plated | Working load 100 lb | By the foot | 1.8 | USA | 1120 | Active |
| CH-35-BZ | Sash Chain No. 35, bronze | sash-chain | Solid bronze | Unlacquered | Working load 100 lb | By the foot | 5.75 | USA | 410 | Active |
| CH-45-ST | Sash Chain No. 45, steel | sash-chain | Steel | Zinc plated | Working load 150 lb | By the foot | 2.65 | USA | 380 | Active |
| CH-25-100 | Sash Chain No. 25, steel, reel | sash-chain | Steel | Zinc plated | Working load 75 lb | 100 ft reel | 118 | USA | 14 | Active |
| CH-FX-SP | Chain-to-Sash Spiral Fixture | sash-chain | Steel | Zinc plated | Fits No. 25 and No. 35 | Pack of 4 | 5.2 | USA | 210 | Active |
| CH-HK-WT | Chain-to-Weight Hook | sash-chain | Steel | Zinc plated | Fits No. 25, 35 and 45 | Pack of 4 | 4.8 | USA | 195 | Active |
| CH-25-CP | Sash Chain No. 25, copper-plated steel | sash-chain | Steel | Copper plated | Working load 75 lb | By the foot | 1.95 | USA | 88 | Discontinued, sell through |
| PL-175-CI | Sash Pulley, 1-3/4 in. wheel, cast iron | sash-pulleys | Cast iron frame and wheel | Plain | Faceplate 4-3/4 x 1 in., square ends | Each | 9.8 | India | 164 | Active |
| PL-175-BR | Sash Pulley, 1-3/4 in. wheel, brass face | sash-pulleys | Cast iron frame, solid brass faceplate | Unlacquered brass | Faceplate 4-3/4 x 1 in., square ends | Each | 18.5 | India | 122 | Active |
| PL-200-CI | Sash Pulley, 2 in. wheel, cast iron | sash-pulleys | Cast iron frame and wheel | Plain | Faceplate 5 x 1-1/16 in., rounded ends | Each | 11.5 | India | 138 | Active |
| PL-200-BR | Sash Pulley, 2 in. wheel, brass face | sash-pulleys | Cast iron frame, solid brass faceplate | Unlacquered brass | Faceplate 5 x 1-1/16 in., rounded ends | Each | 21 | India | 97 | Active |
| PL-200-ORB | Sash Pulley, 2 in. wheel, bronze face | sash-pulleys | Cast iron frame, solid brass faceplate | Oil-rubbed bronze | Faceplate 5 x 1-1/16 in., rounded ends | Each | 23 | India | 45 | Active |
| PL-200-CC | Combination Pulley, 2 in. wheel, cord or chain | sash-pulleys | Cast iron frame, brass wheel | Plain | Faceplate 5 x 1-1/16 in., rounded ends | Each | 26.5 | USA | 58 | Active |
| PL-225-BB | Ball-Bearing Pulley, 2-1/4 in. wheel, cord or chain | sash-pulleys | Cast iron frame, brass wheel, steel ball bearing | Plain | Faceplate 5-1/2 x 1-1/8 in., rounded ends | Each | 34 | USA | 33 | Active |
| PL-200-PN | Sash Pulley, 2 in. wheel, nickel face | sash-pulleys | Cast iron frame, solid brass faceplate | Polished nickel | Faceplate 5 x 1-1/16 in., rounded ends | Each | 24 | India | 0 | Arriving March 2026 |
| LK-CAM25-UB | Cam Sash Lock, 2-1/2 in. | sash-locks | Solid brass | Unlacquered brass | Base 2-1/2 x 1 in. | Each, with keeper and screws | 16.5 | Taiwan | 204 | Active |
| LK-CAM25-ORB | Cam Sash Lock, 2-1/2 in. | sash-locks | Solid brass | Oil-rubbed bronze | Base 2-1/2 x 1 in. | Each, with keeper and screws | 17.5 | Taiwan | 176 | Active |
| LK-CAM25-PN | Cam Sash Lock, 2-1/2 in. | sash-locks | Solid brass | Polished nickel | Base 2-1/2 x 1 in. | Each, with keeper and screws | 18.5 | Taiwan | 131 | Active |
| LK-CAM25-AB | Cam Sash Lock, 2-1/2 in. | sash-locks | Solid brass | Antique brass | Base 2-1/2 x 1 in. | Each, with keeper and screws | 17.5 | Taiwan | 92 | Active |
| LK-CAM20-UB | Narrow Cam Sash Lock, 2 in. | sash-locks | Solid brass | Unlacquered brass | Base 2 x 3/4 in. | Each, with keeper and screws | 15 | Taiwan | 87 | Active |
| LK-CAM20-ORB | Narrow Cam Sash Lock, 2 in. | sash-locks | Solid brass | Oil-rubbed bronze | Base 2 x 3/4 in. | Each, with keeper and screws | 16 | Taiwan | 64 | Active |
| LK-CAM25-CI | Cam Sash Lock, 2-1/2 in., cast iron | sash-locks | Cast iron | Black, waxed | Base 2-1/2 x 1 in. | Each, with keeper and screws | 12.5 | India | 71 | Active |
| LK-ACN-UB | Acorn Lever Sash Lock, 2-3/4 in. | sash-locks | Solid brass | Unlacquered brass | Base 2-3/4 x 1-1/8 in. | Each, with keeper and screws | 24 | Taiwan | 39 | Active |
| LK-ACN-PN | Acorn Lever Sash Lock, 2-3/4 in. | sash-locks | Solid brass | Polished nickel | Base 2-3/4 x 1-1/8 in. | Each, with keeper and screws | 26 | Taiwan | 28 | Active |
| LK-SHM-14 | Keeper Shim, 1/16 in. | sash-locks | Solid brass | Unlacquered brass | Fits 2 and 2-1/2 in. keepers | Pack of 4 | 6.4 | USA | 118 | Active |
| LK-CAM25-SC | Cam Sash Lock, 2-1/2 in. | sash-locks | Zinc alloy | Satin chrome | Base 2-1/2 x 1 in. | Each, with keeper and screws | 8 | China | 16 | Discontinued, sell through |
| LF-HK-UB | Hook Sash Lift | sash-lifts | Solid brass | Unlacquered brass | 1-5/8 in. wide, screw centers 1-1/8 in. | Each, with screws | 7.2 | Taiwan | 310 | Active |
| LF-HK-ORB | Hook Sash Lift | sash-lifts | Solid brass | Oil-rubbed bronze | 1-5/8 in. wide, screw centers 1-1/8 in. | Each, with screws | 7.8 | Taiwan | 265 | Active |
| LF-HK-PN | Hook Sash Lift | sash-lifts | Solid brass | Polished nickel | 1-5/8 in. wide, screw centers 1-1/8 in. | Each, with screws | 8.4 | Taiwan | 144 | Active |
| LF-HK-CI | Hook Sash Lift, cast iron | sash-lifts | Cast iron | Black, waxed | 1-3/4 in. wide, screw centers 1-1/4 in. | Each, with screws | 5.9 | India | 188 | Active |
| LF-BR-UB | Bar Sash Lift, 4 in. | sash-lifts | Solid brass | Unlacquered brass | 4 in. long, screw centers 3-1/2 in. | Each, with screws | 13.5 | Taiwan | 96 | Active |
| LF-BR-ORB | Bar Sash Lift, 4 in. | sash-lifts | Solid brass | Oil-rubbed bronze | 4 in. long, screw centers 3-1/2 in. | Each, with screws | 14.5 | Taiwan | 81 | Active |
| LF-BR-PN | Bar Sash Lift, 4 in. | sash-lifts | Solid brass | Polished nickel | 4 in. long, screw centers 3-1/2 in. | Each, with screws | 15.5 | Taiwan | 57 | Active |
| LF-FL-UB | Flush Sash Lift | sash-lifts | Solid brass | Unlacquered brass | 3-1/2 x 1-1/2 in., mortise 3/8 in. deep | Each, with screws | 19 | USA | 49 | Active |
| LF-FL-ORB | Flush Sash Lift | sash-lifts | Solid brass | Oil-rubbed bronze | 3-1/2 x 1-1/2 in., mortise 3/8 in. deep | Each, with screws | 20.5 | USA | 37 | Active |
| LF-FL-PN | Flush Sash Lift | sash-lifts | Solid brass | Polished nickel | 3-1/2 x 1-1/2 in., mortise 3/8 in. deep | Each, with screws | 21.5 | USA | 0 | Arriving March 2026 |
| PT-LIN-QT | Traditional Linseed Oil Putty, white | glazing-putty | Whiting and linseed oil | White | For wood sash. Paint after 7 to 14 days | 1 qt tub | 32 | USA | 140 | Active |
| PT-LIN-GL | Traditional Linseed Oil Putty, white | glazing-putty | Whiting and linseed oil | White | For wood sash. Paint after 7 to 14 days | 1 gal pail | 98 | USA | 31 | Active |
| PT-LNG-QT | Traditional Linseed Oil Putty, stone gray | glazing-putty | Whiting and linseed oil | Stone gray | For wood sash. Paint after 7 to 14 days | 1 qt tub | 34 | USA | 44 | Active |
| PT-OIL-QT | Oil-Based Glazing Compound | glazing-putty | Oil-based compound | Off-white | For wood sash. Paint after 10 to 14 days | 1 qt tub | 21 | USA | 168 | Active |
| PT-OIL-GL | Oil-Based Glazing Compound | glazing-putty | Oil-based compound | Off-white | For wood sash. Paint after 10 to 14 days | 1 gal pail | 64 | USA | 42 | Active |
| PT-STL-QT | Steel Sash Glazing Compound | glazing-putty | Oil-based compound, metal sash formula | Gray | For steel and other metal sash. Paint after 14 to 21 days | 1 qt tub | 26.5 | USA | 57 | Active |
| PT-STL-GL | Steel Sash Glazing Compound | glazing-putty | Oil-based compound, metal sash formula | Gray | For steel and other metal sash. Paint after 14 to 21 days | 1 gal pail | 79 | USA | 12 | Active |
| PT-WHT-LB | Whiting Powder | glazing-putty | Calcium carbonate | White | For cleaning glass and stiffening putty | 2 lb bag | 8.5 | USA | 73 | Active |
| PT-LTX-TB | Latex Glazing Compound, tube | glazing-putty | Acrylic latex | White | Paint same day | 10 oz tube | 7.5 | USA | 22 | Discontinued, sell through |
| GP-PSH-100 | Push Points | glazing-points | Zinc-plated steel | Plain | 7/16 in. wide, set with a putty knife | Box of 100 | 6.8 | USA | 420 | Active |
| GP-PSH-1000 | Push Points, shop box | glazing-points | Zinc-plated steel | Plain | 7/16 in. wide, set with a putty knife | Box of 1,000 | 42 | USA | 36 | Active |
| GP-PSS-100 | Push Points, stainless | glazing-points | Stainless steel | Plain | 7/16 in. wide, set with a putty knife | Box of 100 | 11.4 | USA | 133 | Active |

… (28 more rows in the original file)

## search\_console\_page\_query\_2025-11-10\_to\_2026-02-08.csv

[Open the file](inputs/search_console_page_query_2025-11-10_to_2026-02-08.csv) · CSV table, 17 KB

| Page | Query | Clicks | Impressions | CTR | Position |
|---|---|---|---|---|---|
| https://www.wickendensash.com/ | wickenden sash | 1184 | 1893 | 62.55% | 1.0 |
| https://www.wickendensash.com/ | wickenden sash &amp; hardware | 406 | 588 | 69.05% | 1.0 |
| https://www.wickendensash.com/collections/sash-cord | sash cord | 151 | 5643 | 2.68% | 8.7 |
| https://www.wickendensash.com/collections/sash-weights | window sash weights | 85 | 2449 | 3.47% | 6.8 |
| https://www.wickendensash.com/collections/sash-weights | sash weights | 65 | 3396 | 1.91% | 7.5 |
| https://www.wickendensash.com/collections/sash-cord | window sash cord | 51 | 2219 | 2.30% | 9.4 |
| https://www.wickendensash.com/blogs/bench-notes/how-to-replace-sash-cord | how to replace sash cord | 45 | 1662 | 2.71% | 6.6 |
| https://www.wickendensash.com/collections/parting-bead-stop | parting bead | 44 | 1582 | 2.78% | 8.2 |
| https://www.wickendensash.com/collections/window-hardware | window sash hardware | 37 | 1760 | 2.10% | 9.3 |
| https://www.wickendensash.com/collections/bronze-weatherstripping | spring bronze weatherstripping | 33 | 1506 | 2.19% | 9.7 |
| https://www.wickendensash.com/collections/glazing-putty | linseed oil putty | 32 | 1116 | 2.87% | 7.6 |
| https://www.wickendensash.com/blogs/bench-notes/how-to-reglaze-a-wood-window | how to reglaze old windows | 23 | 1049 | 2.19% | 8.8 |
| https://www.wickendensash.com/blogs/bench-notes/how-to-replace-sash-cord | how to replace window sash cord | 23 | 894 | 2.57% | 5.9 |
| https://www.wickendensash.com/collections/sash-cord | cotton sash cord | 23 | 714 | 3.22% | 6.1 |
| https://www.wickendensash.com/collections/interlocking-weatherstrip | interlocking weatherstripping | 22 | 661 | 3.33% | 6.5 |
| https://www.wickendensash.com/ | old house window hardware providence | 19 | 112 | 16.96% | 2.6 |
| https://www.wickendensash.com/collections/window-restoration-kits | window restoration kit | 18 | 537 | 3.35% | 4.4 |
| https://www.wickendensash.com/collections/transom-hardware | transom window hardware | 15 | 854 | 1.76% | 9.9 |
| https://www.wickendensash.com/collections/sash-cord | sash rope | 15 | 803 | 1.87% | 7.9 |
| https://www.wickendensash.com/blogs/bench-notes/install-spring-bronze-weatherstripping | how to install spring bronze weatherstripping | 15 | 296 | 5.07% | 3.9 |
| https://www.wickendensash.com/collections/glazing-putty | glazing putty | 14 | 1510 | 0.93% | 12.1 |
| https://www.wickendensash.com/collections/bronze-weatherstripping | bronze weatherstripping | 14 | 880 | 1.59% | 11.3 |
| https://www.wickendensash.com/collections/glazing-putty | window glazing putty | 13 | 1340 | 0.97% | 11.4 |
| https://www.wickendensash.com/collections/sash-cord | sash chain | 13 | 797 | 1.63% | 11.2 |
| https://www.wickendensash.com/collections/parting-bead-stop | window parting bead | 13 | 535 | 2.43% | 7.1 |
| https://www.wickendensash.com/collections/sash-cord | 1/4 sash cord | 13 | 293 | 4.44% | 5.2 |
| https://www.wickendensash.com/blogs/bench-notes/how-to-reglaze-a-wood-window | how to glaze a window | 12 | 1789 | 0.67% | 14.3 |
| https://www.wickendensash.com/collections/sash-locks | sash lock | 12 | 1271 | 0.94% | 14.6 |
| https://www.wickendensash.com/collections/glazing-tools | glazing tools | 12 | 720 | 1.67% | 9.0 |
| https://www.wickendensash.com/collections/sash-cord | window sash rope | 12 | 555 | 2.16% | 8.8 |
| https://www.wickendensash.com/ | wickenden sash coupon | 12 | 71 | 16.90% | 1.2 |
| https://www.wickendensash.com/collections/linseed-paint-primer | linseed oil paint | 11 | 1208 | 0.91% | 15.2 |
| https://www.wickendensash.com/collections/glazing-putty | linseed glazing putty | 10 | 241 | 4.15% | 5.1 |
| https://www.wickendensash.com/collections/window-hardware | antique window hardware | 9 | 680 | 1.32% | 11.8 |
| https://www.wickendensash.com/collections/wood-storm-hardware | wood storm window hardware | 9 | 424 | 2.12% | 8.1 |
| https://www.wickendensash.com/collections/parting-bead-stop | parting stop | 9 | 420 | 2.14% | 9.6 |
| https://www.wickendensash.com/collections/window-restoration-kits | sash cord repair kit | 9 | 290 | 3.10% | 5.5 |
| https://www.wickendensash.com/collections/sash-locks | window sash lock | 8 | 1031 | 0.78% | 13.9 |
| https://www.wickendensash.com/collections/restoration-glass | restoration glass | 8 | 510 | 1.57% | 10.4 |
| https://www.wickendensash.com/collections/sash-chain | bronze sash chain | 8 | 198 | 4.04% | 5.7 |
| https://www.wickendensash.com/collections/casement-hardware | casement window hardware | 7 | 1278 | 0.55% | 17.1 |
| https://www.wickendensash.com/collections/sash-cord | sash window cord | 7 | 452 | 1.55% | 10.6 |
| https://www.wickendensash.com/blogs/bench-notes/how-to-reglaze-a-wood-window | how long does glazing putty take to dry | 7 | 301 | 2.33% | 9.2 |
| https://www.wickendensash.com/collections/parting-bead-stop | parting bead window replacement | 7 | 274 | 2.55% | 9.0 |
| https://www.wickendensash.com/collections/bronze-weatherstripping | spring bronze for double hung windows | 7 | 61 | 11.48% | 7.8 |
| https://www.wickendensash.com/collections/wood-storm-hardware | storm window hangers | 6 | 566 | 1.06% | 10.8 |
| https://www.wickendensash.com/collections/glazing-tools | glazing point driver | 6 | 413 | 1.45% | 10.2 |
| https://www.wickendensash.com/collections/sash-locks | brass sash lock | 6 | 362 | 1.66% | 9.2 |
| https://www.wickendensash.com/collections/sash-locks | oil rubbed bronze sash lock | 6 | 193 | 3.11% | 7.1 |
| https://www.wickendensash.com/collections/sash-locks | unlacquered brass sash lock | 6 | 113 | 5.31% | 4.3 |
| https://www.wickendensash.com/collections/sash-cord | no 8 sash cord cotton | 6 | 44 | 13.64% | 3.7 |
| https://www.wickendensash.com/blogs/bench-notes/parts-of-a-double-hung-window | parts of a window | 5 | 1364 | 0.37% | 22.9 |
| https://www.wickendensash.com/collections/glazing-putty | glazing points | 5 | 985 | 0.51% | 16.5 |
| https://www.wickendensash.com/collections/glazing-putty | window glazing compound | 5 | 765 | 0.65% | 18.2 |
| https://www.wickendensash.com/collections/sash-pulleys | window sash pulley | 5 | 748 | 0.67% | 12.8 |
| https://www.wickendensash.com/blogs/bench-notes/install-spring-bronze-weatherstripping | spring bronze weatherstripping | 5 | 568 | 0.88% | 15.3 |
| https://www.wickendensash.com/collections/sash-pulleys | sash pulley | 5 | 524 | 0.95% | 10.9 |
| https://www.wickendensash.com/collections/sash-chain | brass sash chain | 5 | 303 | 1.65% | 8.4 |
| https://www.wickendensash.com/collections/sash-cord | sash cord size | 5 | 225 | 2.22% | 9.9 |

… (124 more rows in the original file)
