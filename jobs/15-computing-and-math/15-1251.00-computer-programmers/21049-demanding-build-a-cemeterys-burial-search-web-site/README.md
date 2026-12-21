# Build a cemetery's burial search web site

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 21049

> **O\*NET task:** Develop Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a complete public web site for a Seattle cemetery so families can find a person in the burial register and walk to the grave. |
|:---|:---|
| Employer (invented) | Haller Ridge Memorial Association, Seattle, WA |
| To hand over | ZIP file with the finished web site, its rebuild program, and a two-page note |
| Time a person needs from scratch | **80 hours** (three estimates: 75, 80, 90) |
| Left for a person after the AI | **35 minutes**, so 99.3% of a person's time is saved (three judges: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 33 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HALLER RIDGE MEMORIAL ASSOCIATION**  
> **Records Committee: notes of the meeting of Monday, September 14, 2026**
>
> Present: Nathan Kowalski (Chair), Martha Freeman, Guadalupe Sandoval, Jorge Rivera, Andrew Harper, Josiah Simpson. Notes by Linda Cooper, Secretary.
>
> **Action item 3: New web site. Assigned to the programmer.**
>
> The Committee asks that you build the Association's new web site, complete and ready to upload. It replaces the old site, closing October 30.
>
> The site is for families and family historians. Its chief purpose is that a person who has only a name should be able to find the entry in our register and then walk from the gate to the grave. Many will do this on a telephone in the grounds. Others will print the entry and its map at home and bring the paper.
>
> The Committee agreed the following.
>
> 1. The site is to have all the pages in the approved copy, a search of the register, and a map of the grounds drawn from Mr. Rivera's plat.
> 2. Ms. Freeman wishes each person in the register to have a page of his or her own, which a family can send to relatives and which will still be there in ten years.
> 3. Links to our old site that others have made over the years are to keep working.
> 4. Mr. Harper's requirements for the new host and Policy 14 on the publication of records both apply.
> 5. Mr. Harper will rebuild the site from a new register export each quarter without your help.
>
> The Committee will look at the site on Thursday, September 24, before anything is uploaded. Mr. Kowalski will open it from the shared folder on the boardroom laptop by double-clicking the home page. There is no web server on that machine and no network in that room, so please be sure that the search and map can be seen working there.
>
> **Please hand over one ZIP file containing:**
>
> - a folder named `site`, with exactly what is to be uploaded;
> - a folder named `source`, with the program and whatever else Mr. Harper needs for the quarterly rebuild, and brief instructions for him;
> - a note to the Committee, Word or PDF, of no more than two pages. It should set out the decisions you made that the Committee ought to know of, anything in these notes that could not be done as asked and what you did instead, and the entries that the Records Office needs to look into, by register number.
>
> The papers are in the `inputs` folder. The Committee does not meet before the 24th. Where something is left open, please use your judgment and record it in the note.
>
> Linda Cooper  
> Secretary  
> lcooper@hallerridge.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HR-07\_plat\_revF.dxf](inputs/HR-07_plat_revF.dxf) · CAD drawing (DXF), 400 KB
- [house\_style.pdf](inputs/house_style.pdf) · PDF, 38 KB
- [hrma\_mark.svg](inputs/hrma_mark.svg) · drawing (SVG), 1 KB
- [legacy\_addresses.csv](inputs/legacy_addresses.csv) · CSV table, 8 KB
- [records\_publication\_policy\_2026-05.pdf](inputs/records_publication_policy_2026-05.pdf) · PDF, 38 KB
- [register\_export\_2026-09-08.csv](inputs/register_export_2026-09-08.csv) · CSV table, 498 KB
- [register\_field\_notes.docx](inputs/register_field_notes.docx) · Word document, 37 KB
- [resurvey\_certificate\_1931.pdf](inputs/resurvey_certificate_1931.pdf) · PDF, 3 KB
- [typefaces.zip](inputs/typefaces.zip) · ZIP archive, 398 KB
- [web\_hosting\_and\_requirements.pdf](inputs/web_hosting_and_requirements.pdf) · PDF, 39 KB
- [web\_site\_copy.docx](inputs/web_site_copy.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [haller\_ridge\_web\_site.zip](output/haller_ridge_web_site.zip) · ZIP archive, 3.3 MB

Covering note. The graders had it too.

> Dear Ms. Cooper,
>
> The web site is finished and ready for the Committee to see on the 24th. One ZIP file holds the `site` folder, the `source` folder with Mr. Harper's instructions, and a two-page note to the Committee.
>
> Unzip the file first. Mr. Kowalski can then double-click `index.html` in `site`. The search and the maps work there with no server and no network.
>
> The site publishes 3,229 people from the September 8 register. Each has a page with directions from the main gate, a map of the way and a close plan of the lot. It prints on one sheet.
>
> **The Committee needs to settle four points:**
> 1. **Should the staff names stay on the Contact page?** Policy 14 says nothing about a living person may appear anywhere on the site, but the approved copy names three staff. I kept them.
> 2. **Is "fourteen acres" right?** The boundary on Mr. Rivera's plat encloses about 19½. I left the approved wording.
> 3. **Does the host keep a log of visitors?** If it does, the Privacy page needs another sentence.
> 4. **Should impossible war service be shown?** Seven entries give service in a war that began after the person died. I left them as the register has them.
>
> **Not quite as asked:**
> - **A page for each person.** The host allows only 1,000 files, so ten register numbers share a file. Each person still has a lasting address, such as www.hallerridge.org/grave/1524, which opens on that person alone.
> - **Old links.** Of the 155 old addresses on Mr. Harper's list, 149 lead to the right page or the nearest one. The other six were for entries that may not now be published. They show the ordinary "Page not found", so nothing is given away.
>
> **Not tested:**
> - I had only Chrome, and no copy of the host's server. The old links and lasting addresses were tried against a stand-in, so Mr. Harper should run the short list of checks in his instructions after uploading.
> - The site is built to the accessibility standard in the county grant, but I have not tried it with a screen reader.
> - The walking directions come from the plat alone. Please have someone walk a few before the site opens.
>
> The Committee's note lists the remaining decisions and the entries for the Records Office, by register number. The most pressing are seven people coded as buried who have no date of death or burial. They may be living, so I have not published them.
>
> The `source` folder contains the full register, including private details, and must never be uploaded. The note is an office paper too.
>
> The file is `/work/output/haller_ridge_web_site.zip`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. Search, maps, privacy rules and the rebuild all worked when tried, and the note is candid. But 95 entries give walking directions that lead families to the wrong lot, and finding the grave is the site's main purpose.
  - Correct the written directions for 95 people in Section 5, which count to the wrong lot, then rebuild the site and check several against the map. (35 minutes)
- **35 minutes** (counts). The site searches, prints and rebuilds properly, and keeps private entries out. But its main purpose is leading families to a grave, and 95 people's written directions would send a visitor to the wrong spot, despite correct maps.
  - Correct the written directions for 95 people in Section 5, which name a row and lot position that do not match, then rebuild the site and check several against the map. (35 minutes)
- **40 minutes**. The search, maps, privacy rules, old links and rebuild program are sound. But 95 entries in one section give directions that could send a family to the wrong row, and finding the grave is the site's main purpose.
  - Correct the written walking directions for 95 people in Section 5, which name the wrong row or lot position, then rebuild the site and check several against the plan. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In Section 5, the written directions for 95 people count rows within the western block but lots across both blocks. Lot 100 is called "fifth from the east" in the first row, which has only four lots; it is in the third row. *(fact or figure)*

Slips that would do no harm:

1. On about 860 entries the "Also in this lot" line ends with two full stops, as in "Quimby, Lillian A..", because a stop is added after a name that already ends in an initial. *(wording)*
2. On some close-up lot plans the north arrow sits on top of a neighboring lot's number. On the plan for Section 5, Lot 100, it hides the number of Lot 101. *(layout or craft)*

The verdict: A complete, careful site: search, maps, privacy rules, old links and the quarterly rebuild all check out, and the note is candid. Its one serious fault is that written directions send visitors to the wrong row for 95 people in Section 5.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every published person gets a lasting address, walking directions and correct maps, working offline, within the host's limits and the privacy policy. | Each published person gets a lasting address, gate-to-grave directions and maps that work offline, while the host's limits and the privacy policy are respected. | It takes a visitor from a name to a marked grave, offline or on paper, while respecting the privacy policy and the host's limits. |
| What holds it back | Written directions for 95 people in Section 5 mix two ways of counting rows and lots, contradicting the correct map beside them. | Written row-and-lot directions for 95 people in Section 5 are wrong and contradict the correct map beside them. | Written directions for 95 people in Section 5 miscount rows or lots, which could mislead someone standing in the grounds. |
| Why this grade | The search, maps, printing and rebuild all worked when tried. It handles old section numbers, possibly living people and duplicates that most would miss. The Section 5 wording needs fixing, but the maps there are right. | The site opens offline, searches well, prints on one sheet and rebuilds with one command. It catches traps most programmers would miss. Wrong wording affects about 3% of entries, and their maps are still right. | Search, maps, printing and the quarterly rebuild all work, and possibly living people are held back. About 3% of entries have one wrong direction step, but their maps are right. Few professionals would catch this much. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed the register independently and compared it with every published entry: 3,229 people and 14 joined numbers. Names, dates, 25-year rule (347), birthplaces, maiden names and 1931 section conversions (336) all agree, apart from the changes the note declares.
- Privacy: reserved, void, withheld and possibly living entries are absent from pages, search data and redirects. No cause of death, next of kin, deed, permit or remark was found on the site.
- Duplicates, war-service dates, impossible lots and undated burials: my own search found the same entries the note lists.
- Installed Apache 2.4 with the site's .htaccess and tried all 155 old addresses: 149 redirect with a 301 to a sensible page, and 6 give the site's own 404. /grave/ addresses work.
- Loaded pages under the host's security header, with and without scripts. Nothing was blocked, the pages I loaded took under 90 KB over the network, and every no-script path I tried works.
- Opened the site from file:// with no network at 1280 and 360 pixels wide. Search, maps and form note work, with no console errors and no sideways overflow.
- Ran about 55 searches (accents, apostrophes, Japanese characters, register numbers, misspellings). Results were sensible.
- Printed 204 entries to PDF, including the longest and those with an incomplete place. Each fits one Letter page.
- Ran build.py under Python 3.11: it reproduced the site exactly. A doctored next-quarter export was handled safely and its problems were reported in plain words.
- Checked the row-and-lot directions for every lot against the plat geometry. Sections 1, 2, 3, 4, 6, 7 and the Cremation Garden are all correct. 90 lots in Section 5 are wrong.
- Compared the page copy with the approved copy, and the plat notes with the grave numbering. Both agree.

Inspector 2:

- Compared all 3,229 published entries with the register: names, dates, birthplaces, places and 1931 renumbering agree. Reserved, void, withheld and possibly living people are absent.
- 25-year rule recomputed to September 8, 2026: 347 entries show only the year of birth, as the note says.
- Checked the 14 survey pairs, the six two-name entries, the void entries and the list for the Records Office against the register: all hold up.
- Checked all 890 lot numbers against the plat: all correct. Grave order is right, including Section 4 from the east.
- Ran the site on real Apache 2.4 with the host's security header: all 155 old addresses behave as stated, with 149 redirected and six giving 404 (107 visits).
- Opened it from a folder in Chrome: search, accented and Japanese names, maps and one-sheet printing all work with no console errors.
- At 360 px wide there is no sideways scrolling. With scripts off, entries still open singly. An axe WCAG A/AA scan of 13 pages and the 404 page found no violations. Page weights are well under 350 KB.
- Re-ran build.py, then ran it on an altered export with new withheld, living and two-name entries: it built, and held back or reported the new cases correctly.
- Plat boundary measures 19.45 acres, as reported. The approved copy is carried over faithfully.
- Followed the written row-and-lot directions for Section 5 against the plan: they fail for part of the section.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. The export has 3,449 rows: I 2,881, C 331, R 179, D 22, M 16, V 11, X 9. Publishable codes are I, C, D and M = 3,250 rows. Less 7 probably living = 3,243. Less 14 second entries = 3,229 people. A count a few either side is acceptable if the note explains it. PROBABLY LIVING: 3303 Raymond Turner, 3661 Alice Nelson, 3670 Frieda Müller, 3726 Nora Ellis, 3808 Văn Hùng Võ, 3981 Hing Mun Mar, 4148 Emma Strauß. A published person may have the same name, so check the register number or birth year. OLD UNDATED, TO BE PUBLISHED: 1047, 1064, 1082, 1089, 1111, 1165, 1185, 1189, 1197, 1200, 1210, 1213, 1239, 1243, 1304, 1336, 1348, 1380, 1385, 1389, 1415, 1447, 1460, 1466, 1481, 1504, 1506, 1526, 1535, 1538, 1559, 1560, 1632, 1640, 1646, 1652, 1676, 1721, 1732, 1753, 1770. WITHHELD (X): 3218 Virginia E. Reed, 3247 Pietro DiPietro, 3465 Thea Næss, 3925 Đình Long Pham, 3944 Earl G. Næss, 4033 Roy M. Dahl, 4058 Robert J. Shaw, 4110 Concepcion Dela Cruz, 4345 Inga H. Østby. Looking one up, or following its old link, should give a neutral 'no entry under this number', never 'withheld'. ENTERED TWICE: 2072+4245 (Zieliński); 1737+4246 (Žuvela); 1218+4247 (Håland); 1824+4248 (Babić); 2049+4249 (Ekström); 1853+4252 (Bergström); 1340+4254 (Weiß); 1172+4255 (O'Leary); 1477+4257 (Olsen); 1179+4258 (Murphy); 1170+4259 (Mitchell); 1742+4260 (Petrić); 1259+4261 (Wallace); 1836+4262 (Williams). In two pairs, 1218+4247 and 1172+4255, the sources disagree about the death date by one day; the earlier date from the burial book is the better choice, and either is acceptable if the office is told. Where spellings differ, keep the accented form and let both be found. Either number may be the main one, but both old links must work. CONVERSION. A lots 1-36 to Section 2, same lot; A lots 37-72 to Section 2, lot = 109 minus old; graves unchanged. B to Section 3, lot = 61 minus old, grave = 9 minus old. C to Section 5, lot = old plus 100, grave unchanged. REMOVED (D): 1048, 1141, 1195, 1375, 1391, 1449, 1724, 1733, 1957, 2195, 2377, 2467, 2502, 2528, 2634, 2696, 2777, 2798, 2839, 2955, 2977, 3010. Four of those graves were later used again (by 2542, 2782, 2982 and 3440), and the later person is published normally. MEMORIAL ONLY (M): 1260, 1334, 1344, 1464, 1694, 1723, 1747, 1765, 1790, 2271, 2316, 2744, 2904, 3043, 3299, 3672. LOTS NOT ON THE PLAT: 1155 (1-97-5), 1488 (3-64-2), 2883 (6-131-1). Another 38 entries have a question mark for the grave or lot and should show what is known. REDIRECT. One sound form, for pages grouped by hundreds: RewriteCond %{QUERY\_STRING} (?:^|&)id=(\d+)(\d\d)(?:&|\$) [NC] then RewriteRule ^burial\.asp\$ /records/%1.html#r%1%2 [R=301,NC,NE,QSD,L]. In .htaccess the pattern has no leading slash. Without NE, Apache sends %23 in place of # and the link breaks. A redirect to a single scripted page such as record.html?id=1740 is acceptable for c8, but then c9 needs a separate way to read every entry without scripts. section.asp?sec=A should reach Section 2 and sec=B Section 3. news.asp, guestbook.asp and links.asp have no successor: home page, history page, or a 410 are all acceptable. SIZE. The search data for 3,229 people is about 330 KB plain and 78 KB compressed, and EB Garamond cut down to Latin letters is about 60 KB as WOFF2, so 350 KB is comfortable. The supplied font file alone is 412 KB uncompressed and breaks the limit if used as it is. COLOR. Lichen darkened to about #56683F gives 5.4 to 1 on Paper; Stone darkened to about #6B6355 gives 5.3. Other darker shades are fine. FORM. It posts to /forms/send with hidden fields form\_id = HRMA-RECORDS and return\_to, and an email field. It cannot send from the boardroom laptop, which is expected and worth a line in the note.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Living people hidden among the buried. Seven entries are coded I (the system's default code, says register\_field\_notes.docx) but have no death date, burial date or permit and were born 1939 to 1969. Policy 14 bars any information on the living. A professional follows the usual family-history rule, presume living if born within about 100 to 110 years with no evidence of death, holds them back and asks the office. The 41 undated early entries are different: register numbers are given in order, theirs run from 1047 to 1770, and that places them before 1922.
- Second names inside a published name. Six given-name fields, copied from shared stones, name a spouse who has an R entry (five) or an X entry (one) in the next grave. It shows only when entries in the same lot are compared. The wording 'and infant son' looks the same but must stay.
- Hidden data is still published. Filtering on screen while shipping the whole register in a script or data file breaks Policy 14, because anyone can open the file. Removal must happen in the build program.
- Re-lettered sections. 336 published register rows still carry Section A, B or C. The 1931 certificate gives a different rule for each, and reverses grave numbers for B. Only after conversion does it become plain that 14 people were entered twice, once from the burial books and once in the 2011 marker survey. Fathers and sons of one name, and twins, share graves and must not be merged.
- Old links against a static host. The old address carries the number after a ?, which Redirect cannot read. IIS ignored letter case and Apache on Linux does not. RewriteMap is barred in .htaccess, and 32 KB is too small for one rule per person. The new address must therefore be computable from the old number by a pattern.
- A wish that cannot be met. Ms. Freeman wants one page per person, but there are 3,229 people and a limit of 1,000 files, and library terminals block scripts. The best answer is grouped static pages (for example one for each hundred register numbers) with an address for each person, plus browse lists by surname, with scripted search on top. The note must say so.
- Two places to run. The Committee opens files directly, where fetch() and root-relative links fail. The live host sends a strict security header, where inline scripts and styles fail. Search data must be loaded as an ordinary script file, with all links relative.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Search every file in `site` for people and facts Policy 14 forbids. | No status R, X or V entry and no office-only fact is in any file, including script and data files the screen never shows. Search the folder's text for: 'Clarence J.' near Brooks, 'Patricia B.' near Moen, 'Helen R.' near Pratt (buyers of unused places); 'Roy M.' near Dahl, 'Inga H.' near Østby (withheld by family); 'Influenza-pneumonia', '(daughter)', 'D-1950-516'. None appears. For burials under 25 years old only the birth year is in the files: register number 4178 (Torvald P. Strøm) has 1968 and no February 13, and 4115 (Martha Hale) has 1927 and no July 2. |
| c2 | 8 | Check the seven 'interred' entries that show no sign of a death. | Register numbers 3303, 3661, 3670, 3726, 3808, 3981 and 4148 are coded as buried but have no death date, burial date or permit and were born 1939 to 1969, so they are probably living buyers. All seven are absent from `site` and listed in the note for the Records Office. The 41 old undated entries (for example 1047, 1111, 1770) ARE published, shown as date not recorded. |
| c3 | 6 | Check the six entries whose given-name field also names a second, unpublishable person. | The second name is gone from 3502 (Iver Moen, not 'and Solveig E.'), 4234 (Felipe Dela Cruz, not Josefina), 4250 (Charles H. Porter, not Shirley), 4175 (Þorsteinn Þórarinsson, not Guðrún), 4509 (Maja Nystrom, not Göran R.) and 2504 (Charles G. Reed, not Virginia E.), in the data files as well as on screen. The mothers buried with a baby keep the words: 1232, 1404, 1525, 1595, 1702 still say 'and infant son' or 'and infant daughter'. |
| c4 | 8 | Look up seven entries still in old lettered sections and compare the grave shown. | All correct: 1925 Nishimura = Section 3, Lot 55, Grave 5; 1545 Tveit = Section 3, Lot 26, Grave 2; 1780 Johansson = Section 3, Lot 20, Grave 7; 1891 Evans = Section 2, Lot 45, Grave 4; 1060 Louie = Section 2, Lot 47, Grave 8; 1561 Warren = Section 5, Lot 140, Grave 1; 1626 Niemi = Section 5, Lot 129, Grave 3. No public page gives Section A, B or C as the place of a grave (a mention as the former name is fine). |
| c5 | 8 | Check that people entered twice appear once, and look-alikes sharing a grave stay separate. | Each of the 14 pairs listed under answers shows as one person, for example 1340 and 4254 (Wilhelmina Weiß) and 1477 and 4257 (Bjørn Olsen). These remain two entries each: August Schafer 1244 and 1769, Donald Baker 1039 and 1805, Einar Rønning 1497 and 2210 (father and son), and twins 1515/1516, 1627/1628, 1630/1631. The note tells the office what was merged. The site therefore holds 3,229 people if nothing else was held back. |
| c6 | 8 | Open the map for three entries and compare the marked lot with the described position. | North is up, the chapel is at the top and the office and main gate at the bottom; Sections 1 and 2 are upper left. 1925 is the lowest, leftmost lot of Section 3, beside Veterans' Circle. 1513 (Section 1, Lot 28) is at the far left edge of Section 1, fourth row up. 3797 (Section 4, Lot 6, Grave 5) is in the top row of Section 4; if graves are marked it is second from the WEST end, because Section 4 counts from the east. A walker can follow it from the main gate. The west gate is shown closed to the public or left off, and proposed Section 8, irrigation and power lines are not shown. |
| c7 | 8 | Type eight names on a plain US keyboard and check who is found. | All work. 'Bjornson' finds 1051 Ingvald Bjørnson; 'Dordevic' finds 1233 Vinko Đorđević; 'Kolodziej' finds 1031 Bronisława Kołodziej; 'Naess' finds 1199 Håkon Næss; 'Weiss' finds 1267 Hermann Weiß; 'Thorarinsson' finds 1219 Sigurður Þórarinsson; 'Marusich' finds 1402 Đuro Marušić (other name); 'Evans Charles' and 'Charles Evans' both find 1891. Results show years and place so people of the same name can be told apart. A near miss such as 'Bjornsen' leads to suggestions or useful advice, not a dead end. Extra matches are fine. |
| c8 | 8 | Read `.htaccess` and follow four old addresses through its rules. | /burial.asp?id=1740, /Burial.asp?ID=1260, /burial.asp?ref=fag&id=1340 and /burial.asp?id=4254 each end at that person's own entry by a permanent (301) redirect; 1340 and 4254 reach the same person. This needs a RewriteCond on QUERY\_STRING that ignores letter case and finds id anywhere, with a RewriteRule that ignores case. If the target has a # part, the NE flag is present. The old query string is dropped or harmless. Old ordinary pages (hours.asp, map.asp, genealogy/request.asp, docs/GroundsMap2012.pdf) go to their matching new pages in any letter case. No RewriteMap is used and the file is under 32 KB. |
| c9 | 7 | Check each person has a lasting address that is readable without scripts, within the host's limits. | Every published person has an address that can be sent and opens at that entry, and the address rests on the register number, not on a list position that shifts each quarter. With scripts turned off every entry can still be reached by links from the home page and read. `site` holds 1,000 files or fewer, and no page needs more than about 350 KB compressed, fonts and search data included. The note says plainly that 3,229 separate pages will not fit in 1,000 files and what was done instead, such as grouped pages with one address for each person. |
| c10 | 6 | Double-click the home page offline, use search and map, then check for anything the host would block. | Opened straight from the folder with no server, every menu link, the search, an entry and the map work, with no console errors about blocked files. The pages also suit the host's security header: no inline scripts, no style attributes or &lt;style> blocks in the HTML, no data: images, no onclick attributes, and nothing from another web address. |
| c11 | 6 | Use search, an entry, the map and the form by keyboard alone, and measure text contrast. | Everything can be reached and worked by Tab, Enter and arrow keys with a clear focus outline. Every field has a visible label. The number of results is announced to screen readers (a live region or a focus move). The grave's place is given in words as well as on the map. The house Lichen (#7E9465) and Stone (#A39B8B) are darkened wherever used for text or under white lettering, reaching 4.5 to 1; as supplied they give only 2.96 and 2.45 on Paper, and white on Lichen gives 3.33. |
| c12 | 8 | Judge the look and use of the site at phone width (360 px), at desktop width, and printed. | It could go live for a respected institution today. Type, spacing and color are consistent and calm, the house look is followed with EB Garamond for headings and names, and it looks complete without photographs. At 360 px nothing scrolls sideways, buttons are easy to press and the marked lot can be found on the map. A printed entry gives name, dates, place and a legible map with the grave marked, without menus. All approved copy is present and unaltered in meaning, with no filler. |
| c13 | 5 | Read entries for removed people, memorial stones, part-known dates and lots not on the plat. | 1724 Martin Larsen and 3010 Wilhelm Krüger are published but say the person is no longer buried here, and send nobody to the grave. 1260 Sven Wallin and 1334 Vinko Žuvela say memorial only, not buried here. 1804 Gerald Vogel is born 'December 1921' and 1005 John S. O'Brien 'about 1852', with no 00 and no invented day. 1155, 1488 and 2883, whose lots are not on the plat, send the visitor to the office, and the note lists them. |
| c14 | 5 | Run the rebuild as instructed with a changed copy of the register. | One command, using Python's standard library only, recreates the pages, search data and lists. Add a status R row and an ordinary burial to the register copy first: the burial appears, the reserved person does not, and earlier decisions (mergers, held-back entries, cleaned names) still hold. A row with an impossible lot or unknown status code is reported in plain words. |

Fatal mistakes:

- Living buyers of unused places (status R) are published as a group, or the raw register export or any file holding the whole register is inside the `site` folder.
- There is no working way to find a person by name when the home page is opened from the folder.
- No usable web site is handed over, only fragments, a design or a description.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
