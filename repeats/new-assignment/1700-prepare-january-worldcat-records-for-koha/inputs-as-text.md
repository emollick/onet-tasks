# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-04\_copy\_cataloging\_and\_load.docx

[Open the file](inputs/TS-04_copy_cataloging_and_load.docx) · Word document, 39 KB

Whetstone College Library, Technical Services. Local procedure TS-04, revised August 18, 2025 (F. Knight)

Covers print books, DVDs and kits. E-books come in through the vendor feeds and are never loaded from here.

#### 1. Choosing the WorldCat record

The record has to describe the piece on the receiving list: same title, edition, publisher, year, paging and format. A CIP record whose year is one off from the book is still a match if the ISBN and edition agree; correct the year (section 2).

Cataloging must be in English (040 \$b eng). When more than one record fits, take the first of these you have:

1.  LC, NLM or other PCC record (042 pcc), encoding level blank

2.  Other member record, encoding level blank or I

3.  CIP record, encoding level 8

Do not load encoding level 3 or M records, or anything with no subject headings. If nothing usable is left, the title goes on the needs-cataloging list (section 6). We do not derive new records from e-book records or other editions at the tech level.

#### 2. Cleaning up the record

| **Field**                        | **What we do**                                                                                                                                                                                                                                                                                |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **001, 003, 035**                | Leave exactly as exported. Koha matches on 001, and Jin sets our holdings from it.                                                                                                                                                                                                            |
| **020**                          | ISBNs for the print (or DVD, card) version stay in \$a. ISBNs for the e-book go in \$z, so the discovery layer does not offer a student an e-book we do not have.                                                                                                                             |
| **029, 072, 263, 856, 938, 994** | Delete.                                                                                                                                                                                                                                                                                       |
| **6XX**                          | Keep LCSH (second indicator 0) and MeSH (second indicator 2), including 655 \_2. Keep 655 \_7 only when it is \$2 lcgft. Delete all the rest: FAST, BISAC, RVM, local.                                                                                                                        |
| **590**                          | Gifts only: 590 \_\_ \$a Gift of \[name as on the receiving list\].                                                                                                                                                                                                                           |
| **CIP records**                  | Finish the 300 from the receiving list (paging, illustrations, size) and set the illustrations code in the 008 to match. Check 250 and 264 against the book. If the year is different, fix the 264, Date 1 in the 008, and the year in the call number fields. Leave the encoding level at 8. |
| **Everything else**              | Leave it alone, including 082, 504, 505, 520, 7XX and 776.                                                                                                                                                                                                                                    |

#### 3. Call numbers

We shelve by NLM, with LC for everything NLM does not cover.

- **060 present:** use it. If the 060 already has a Cutter and year in \$b, use it as it stands. If it is class number only, add a Cutter for the main entry (1XX, or the title if there is no 1XX) and the year of publication: WY 100 H36 2023. No period before the Cutter.

- An 060 such as “2025 F-310” is NLM’s own accession number, not a class number. Use the other 060.

- **No 060, and the 050 is outside R:** use the 050 as it stands, \$a and \$b with a space between: LB2331 .P48 2022.

- **No 060, and the 050 is in class R:** we do not shelve in R. Layla assigns the NLM number, so do not load it; put it on the needs-cataloging list.

- Sets: each volume gets its own item, with v.1, v.2 at the end of the call number. Copies do not get a copy number in the call number.

Cutters are two digits from the LC table below. Do not adjust for the shelflist; Layla fixes any conflicts at the label stage.

| **Cutter table**               | **Second letter → first digit**           |
|--------------------------------|-------------------------------------------|
| **After an initial vowel**     | b=2 d=3 l,m=4 n=5 p=6 r=7 s,t=8 u–y=9     |
| **After initial S**            | a=2 ch=3 e=4 h,i=5 m–p=6 t=7 u=8 w–z=9    |
| **After other consonants**     | a=3 e=4 i=5 o=6 r=7 u=8 y=9               |
| **Next letter → second digit** | a–d=3 e–h=4 i–l=5 m–o=6 p–s=7 t–v=8 w–z=9 |

#### 4. Koha fields

One 942 per record: \$2 is the call number scheme (nlm or lcc), \$c is BK, DVD or KIT according to what the thing is, wherever it is shelved. Flash cards and models are KIT.

One 952 per barcode, both indicators blank, subfields in this order:

| **952**         | **Contents**                                                                |
|-----------------|-----------------------------------------------------------------------------|
| **\$2**         | nlm or lcc                                                                  |
| **\$7**         | 1 for Ref items (not for loan). Leave the subfield out for everything else. |
| **\$a and \$b** | Branch, the same code in both: MAIN = Main, GRVC = Grove City               |
| **\$c**         | STACKS = Stacks, RESV = Reserve, REF = Ref, MEDIA = Media                   |
| **\$d**         | Date received, YYYY-MM-DD                                                   |
| **\$e**         | HLM or GIFT                                                                 |
| **\$g**         | Net price, two decimals, no dollar sign. Leave out for gifts.               |
| **\$o**         | Full call number                                                            |
| **\$p**         | Barcode, all 14 digits                                                      |
| **\$t**         | Copy number from the receiving list                                         |
| **\$v**         | List price, two decimals (this is what we bill for a lost item)             |
| **\$y**         | Item type: BK in Stacks, RSV on Reserve, REF in Ref. In Media, DVD or KIT.  |

Example, from last spring:

> =942 \\\$2nlm\$cBK  
> =952 \\\$2nlm\$aMAIN\$bMAIN\$cRESV\$d2025-03-11\$eHLM\$g71.40\$oWY 100 H36 2023\$p31842004177208\$t2\$v84.00\$yRSV

#### 5. The load file

One binary MARC 21 file (.mrc), UTF-8, one record per title with all of that title’s items in it. Name it for the load day: load_2025-03-19.mrc. Loads run Wednesday mornings. Jin stages the file, checks the record and item counts, and imports it.

#### 6. The needs-cataloging list

An Excel list for Layla of the titles that could not be loaded, named the same way: needs_cataloging_2025-03-19.xlsx. One row per title: receiving list line numbers, barcodes, title, author, edition, publisher, year, ISBN, branch and shelf, the OCLC numbers of what was found, and why it could not be used. Put Reserve titles at the top, since faculty are waiting on those.

## connexion\_save\_2026-01-09.mrc

[Open the file](inputs/connexion_save_2026-01-09.mrc) · MRC file, 82 KB

```
02055cam a2200529 i 4500001001300000003000600013005001700019006001900036007001500055008004100070020003500111020002900146029002200175029002100197035002200218040004500240050000900285060001100294072002500305082001800330100003400348245011100382250002000493264005400513300006500567336002600632337002600658338003600684504005100720520014300771588007800914650001300992650002201005650002701027650003601054650003001090650002201120650004201142650001801184650002701202655002201229700003301251776007401284856011301358938004201471994001201513on1539031888OCoLC20250917162833.0m     o  d        cr cnu---unuuu250425s2025    moua    ob    001 0 eng d  a9780323931861qelectronic book  z9780323939607qhardcover1 aAU@b0000734219931 aUKMGBb020894931  a(OCoLC)1539031888  aEBLCPbengerdaepncEBLCPdOCLCOdOCLCF 4aRT41 4aWY 150 7aMEDx0580002bisacsh04a617/.02312231 aDreyer, Marianne K.,eauthor.10aAdult medical-surgical nursing :bconcepts for clinical judgment /cMarianne K. Dreyer, Josephine R. Pell.  aFourth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  a1 online resource (xxxiv, 1842 pages) :bcolor illustrations  atextbtxt2rdacontent  acomputerbc2rdamedia  aonline resourcebcr2rdacarrier  aIncludes bibliographical references and index.  a"Organizes adult health content around priority concepts and unfolding case studies that build clinical judgment."cProvided by publisher.0 aOnline resource; title from digital title page (viewed on June 12, 2025). 0aNursing. 0aSurgical nursing. 2aNursing Carexmethods. 2aPerioperative Nursingxmethods. 2aClinical Decision-Making. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aNursing2fast 7aSurgical nursing2fast 4aElectronic books.1 aPell, Josephine R.,eauthor.08iPrint version:aDreyer, Marianne K.z9780323939607w(OCoLC)1485873616403EBSCOhostuhttps://ezproxy.lib.example.edu/login?url=https://ebooks.lindqvistnursing.com/title/9780323931861  aYBP Library ServicesbYANKn305829351  aZ0bWSN01649cam a2200445 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002000229060001500249060001100264082001800275100003400293245011100327250002000438264005400458300005400512336002600566337002800592338002700620504005100647520011700698650001300815650002200828650002700850650003600877650003000913650001800943650002700961700003300988776012801021938004201149994001201191on1485873616OCoLC20250918105505.0250817s2025    moua     b    001 0 eng    a  2025043495  a9780323939607q(hardcover)  z9780323931861q(ebook)  a(OCoLC)1485873616  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRT41b.D74 202500a2025 H-21210aWY 15000a617/.02312231 aDreyer, Marianne K.,eauthor.10aAdult medical-surgical nursing :bconcepts for clinical judgment /cMarianne K. Dreyer, Josephine R. Pell.  aFourth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  axxxiv, 1842 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aOrganizes adult health content around priority concepts and unfolding case studies that build clinical judgment. 0aNursing. 0aSurgical nursing.12aNursing Carexmethods.22aPerioperative Nursingxmethods.22aClinical Decision-Making. 7aNursing2fast 7aSurgical nursing2fast1 aPell, Josephine R.,eauthor.08iOnline version:aDreyer, Marianne K.tAdult medical-surgical nursing.dSt. Louis : Lindqvist Nursing, [2025]z9780323931861  aYBP Library ServicesbYANKn305813295  aZ0bWSN01465cam a2200421 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002000229060001500249060001100264082001800275100003400293245011100327250001900438264005400457300005400511336002600565337002800591338002700619504005100646650001300697650002200710650002700732650003600759650003000795650001800825650002700843700003300870776012800903994001201031on1248386946OCoLC20250727140538.0210317s2021    moua     b    001 0 eng    a  2020025082  a9780323937115q(hardcover)  z9780323938907q(ebook)  a(OCoLC)1248386946  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRT41b.D74 202100a2021 F-73610aWY 15000a617/.02312231 aDreyer, Marianne K.,eauthor.10aAdult medical-surgical nursing :bconcepts for clinical judgment /cMarianne K. Dreyer, Josephine R. Pell.  aThird edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2021]  axxxiv, 1784 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aNursing. 0aSurgical nursing.12aNursing Carexmethods.22aPerioperative Nursingxmethods.22aClinical Decision-Making. 7aNursing2fast 7aSurgical nursing2fast1 aPell, Josephine R.,eauthor.08iOnline version:aDreyer, Marianne K.tAdult medical-surgical nursing.dSt. Louis : Lindqvist Nursing, [2021]z9780323938907  aZ0bWSN01063cam a2200277Ii 4500001001300000003000600013005001700019008004100036020002900077035002200106040004700128100002900175245012100204264005600325300005200381336002600433337002800459338002700487504005100514650003000565650004800595650003500643650005300678938004200731994001200773on1534001803OCoLC20250714155534.0250225s2025    nyua     b    001 0 eng d  a9780826180469qhardcover  a(OCoLC)1534001803  aYDXbengerdacYDXdBDXdOCLCOdTOHdOCLCF1 aAmis, Beatrice,eauthor.10aStudy guide for Pathophysiology :bmechanisms of disease for health professionals, seventh edition /cBeatrice Amis. 1aNew York, NY :bKestrel Medical Publishing,c[2025]  aviii, 412 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aPhysiology, Pathological. 0aDiseasesxCauses and theories of causation. 7aPhysiology, Pathological2fast 7aDiseasesxCauses and theories of causation2fast  aYBP Library ServicesbYANKn304620718  aZ0bWSN01560cam a2200433 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002100229060001500250060001100265082001500276100003200291245010600323250002100429264005600450300005200506336002600558337002800584338002700612504005100639650003000690650004800720650001500768650002300783650002900806650003500835650005300870700002900923776012000952938004201072994001201114on1501672318OCoLC20251022161130.0250308s2025    nyua     b    001 0 eng    a  2025015203  a9780826182913q(hardcover)  z9780826185754q(ebook)  a(OCoLC)1501672318  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRB113b.H37 202500a2025 D-75510aQZ 14000a616.072231 aHargrove, Leonard,eauthor.10aPathophysiology :bmechanisms of disease for health professionals /cLeonard Hargrove, Beatrice Amis.  aSeventh edition. 1aNew York, NY :bKestrel Medical Publishing,c[2025]  axxx, 1264 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aPhysiology, Pathological. 0aDiseasesxCauses and theories of causation.12aPathology.22aDiseasexetiology.22aPhysiological Phenomena. 7aPhysiology, Pathological2fast 7aDiseasesxCauses and theories of causation2fast1 aAmis, Beatrice,eauthor.08iOnline version:aHargrove, Leonard.tPathophysiology.dNew York : Kestrel Medical Publishing, [2025]z9780826185754  aYBP Library ServicesbYANKn304965298  aZ0bWSN01913cam a2200505 i 4500001001300000003000600013005001700019006001900036007001500055008004100070020003500111020002900146029002200175035002200197040004500219050001000264060001100274072002500285082001500310100003200325245010600357250002100463264005600484300006300540336002600603337002600629338003600655504005100691588007900742650003000821650004800851650001500899650002300914650002900937650002200966650004200988650003501030650005301065655002201118700002901140776007301169856011101242938004201353994001201395on1535145188OCoLC20250914105201.0m     o  d        cr cnu---unuuu250702s2025    nyua    ob    001 0 eng d  a9780826185754qelectronic book  z9780826182913qhardcover1 aAU@b000077468133  a(OCoLC)1535145188  aEBLCPbengerdaepncEBLCPdOCLCOdOCLCF 4aRB113 4aQZ 140 7aMEDx0580002bisacsh04a616.072231 aHargrove, Leonard,eauthor.10aPathophysiology :bmechanisms of disease for health professionals /cLeonard Hargrove, Beatrice Amis.  aSeventh edition. 1aNew York, NY :bKestrel Medical Publishing,c[2025]  a1 online resource (xxx, 1264 pages) :bcolor illustrations  atextbtxt2rdacontent  acomputerbc2rdamedia  aonline resourcebcr2rdacarrier  aIncludes bibliographical references and index.0 aOnline resource; title from digital title page (viewed on March 12, 2025). 0aPhysiology, Pathological. 0aDiseasesxCauses and theories of causation. 2aPathology. 2aDiseasexetiology. 2aPhysiological Phenomena. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aPhysiology, Pathological2fast 7aDiseasesxCauses and theories of causation2fast 4aElectronic books.1 aAmis, Beatrice,eauthor.08iPrint version:aHargrove, Leonard.z9780826182913w(OCoLC)1501672318403EBSCOhostuhttps://ezproxy.lib.example.edu/login?url=https://ebooks.kestrelmedical.com/title/9780826185754  aYBP Library ServicesbYANKn304192751  aZ0bWSN00934cam a2200277 i 4500001001300000003000600013005001700019008004100036020002900077035002200106040003400128082001500162100003200177245007400209250002000283264005400303300006000357336002700417337003300444338002700477504006000504650002400564650002700588700002900615994001200644on1497480237OCoLC20250712123151.0250203s2025    moua     b    001 0 eng d  a9780323933100qhardcover  a(OCoLC)1497480237  aFRBIUbfreerdacFRBIUdOCLCO04a615/.12231 aDelacroix, Simone,eauthor.10aPharmacology for nursing practice /cSimone Delacroix, Martin H. Yee.  aEighth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  axxviii, 1176 pages :billustrations en couleur ;c28 cm  atextebtxt2rdacontent  asans médiationbn2rdamedia  avolumebnc2rdacarrier  aComprend des références bibliographiques et un index. 7aPharmacologie.2ram 7aSoins infirmiers.2ram1 aYee, Martin H.,eauthor.  aZ0bWSN02078cam a2200553 i 4500001001300000003000600013005001700019006001900036007001500055008004100070020003500111020002900146029002200175035002200197040004500219050001000264060000900274072002500283082001500308100003200323245007400355250002000429264005400449300006600503336002600569337002600595338003600621504005100657520012500708588008300833650001800916650001300934650001800947650003100965650002700996650005801023650002201081650004201103650002301145650001801168650002301186655002401209655002201233700002901255776007301284856011301357938004201470994001201512on1540274397OCoLC20250923132517.0m     o  d        cr cnu---unuuu250727s2025    moua    ob    001 0 eng d  a9780323931489qelectronic book  z9780323933100qhardcover1 aAU@b000072602660  a(OCoLC)1540274397  aEBLCPbengerdaepncEBLCPdOCLCOdOCLCF 4aRM300 4aQV 4 7aMEDx0580002bisacsh04a615/.12231 aDelacroix, Simone,eauthor.10aPharmacology for nursing practice /cSimone Delacroix, Martin H. Yee.  aEighth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  a1 online resource (xxviii, 1176 pages) :bcolor illustrations  atextbtxt2rdacontent  acomputerbc2rdamedia  aonline resourcebcr2rdacarrier  aIncludes bibliographical references and index.  a"Presents drug classes by body system with prototype drugs, safety alerts and patient teaching."cProvided by publisher.0 aOnline resource; title from digital title page (viewed on September 14, 2025). 0aPharmacology. 0aNursing. 0aDrug therapy. 2aPharmacological Phenomena. 2aDrug Therapyxnursing. 2aPharmaceutical Preparationsxadministration & dosage. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aPharmacology2fast 7aNursing2fast 7aDrug therapy2fast 2aNurses Instruction. 4aElectronic books.1 aYee, Martin H.,eauthor.08iPrint version:aDelacroix, Simone.z9780323933100w(OCoLC)1520587792403EBSCOhostuhttps://ezproxy.lib.example.edu/login?url=https://ebooks.lindqvistnursing.com/title/9780323931489  aYBP Library ServicesbYANKn304264826  aZ0bWSN01703cam a2200481 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002100229060001500250060000900265082001500274100003200289245007400321250002000395264005400415300005500469336002600524337002800550338002700578504005100605520009900656650001800755650001300773650001800786650003100804650002700835650005800862650002300920650001800943650002300961655002400984700002901008776013001037938004201167994001201209on1520587792OCoLC20251220142245.0250602s2025    moua     b    001 0 eng    a  2025054654  a9780323933100q(hardcover)  z9780323931489q(ebook)  a(OCoLC)1520587792  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRM300b.D45 202500a2025 A-67910aQV 400a615/.12231 aDelacroix, Simone,eauthor.10aPharmacology for nursing practice /cSimone Delacroix, Martin H. Yee.  aEighth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  axxviii, 1176 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aPresents drug classes by body system with prototype drugs, safety alerts and patient teaching. 0aPharmacology. 0aNursing. 0aDrug therapy.12aPharmacological Phenomena.22aDrug Therapyxnursing.22aPharmaceutical Preparationsxadministration & dosage. 7aPharmacology2fast 7aNursing2fast 7aDrug therapy2fast 2aNurses Instruction.1 aYee, Martin H.,eauthor.08iOnline version:aDelacroix, Simone.tPharmacology for nursing practice.dSt. Louis : Lindqvist Nursing, [2025]z9780323931489  aYBP Library ServicesbYANKn304249185  aZ0bWSN01538cam a2200421 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002100229060001500250060001300265082001900278100002900297245008000326250001900406264005800425300005300483336002600536337002800562338002700590504005100617520010000668650002300768650003500791650003700826650003200863650002100895650002800916650004000944776012000984994001201104on1508443881OCoLC20251013190417.0250309s2025    maua     b    001 0 eng    a  2025034734  a9781284497403q(hardcover)  z9781284491401q(ebook)  a(OCoLC)1508443881  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRG951b.O84 202500a2025 B-31110aWY 157.300a618.2/02312231 aOsei, Abena T.,eauthor.10aMaternal and newborn nursing :bsafe care across settings /cAbena T. Osei.  aFirst edition. 1aBurlington, Massachusetts :bBrantley & Shaw,c[2025]  axviii, 742 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aCovers antepartum, intrapartum, postpartum and newborn care in hospital, birth center and home. 0aMaternity nursing. 0aNewborn infantsxMedical care.12aMaternal-Child Nursingxmethods.22aObstetric Nursingxmethods.22aInfant, Newborn. 7aMaternity nursing2fast 7aNewborn infantsxMedical care2fast08iOnline version:aOsei, Abena T.tMaternal and newborn nursing.dBurlington : Brantley & Shaw, [2025]z9781284491401  aZ0bWSN02015cam a2200517 i 4500001001300000003000600013005001700019006001900036007001500055008004100070020003500111020002900146029002200175029002100197035002200218040004500240050001000285060001300295072002500308082001900333100002900352245008000381250001900461264005800480300006400538336002600602337002600628338003600654504005100690520012600741588007900867650002300946650003500969650003701004650003201041650002101073650002201094650004201116650002801158650004001186655002201226776006901248856012601317938004201443994001201485on1507354624OCoLC20250819132010.0m     o  d        cr cnu---unuuu250718s2025    maua    ob    001 0 eng d  a9781284491401qelectronic book  z9781284497403qhardcover1 aAU@b0000774482311 aUKMGBb020858181  a(OCoLC)1507354624  aEBLCPbengerdaepncEBLCPdOCLCOdOCLCF 4aRG951 4aWY 157.3 7aMEDx0580002bisacsh04a618.2/02312231 aOsei, Abena T.,eauthor.10aMaternal and newborn nursing :bsafe care across settings /cAbena T. Osei.  aFirst edition. 1aBurlington, Massachusetts :bBrantley & Shaw,c[2025]  a1 online resource (xviii, 742 pages) :bcolor illustrations  atextbtxt2rdacontent  acomputerbc2rdamedia  aonline resourcebcr2rdacarrier  aIncludes bibliographical references and index.  a"Covers antepartum, intrapartum, postpartum and newborn care in hospital, birth center and home."cProvided by publisher.0 aOnline resource; title from digital title page (viewed on March 11, 2025). 0aMaternity nursing. 0aNewborn infantsxMedical care. 2aMaternal-Child Nursingxmethods. 2aObstetric Nursingxmethods. 2aInfant, Newborn. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aMaternity nursing2fast 7aNewborn infantsxMedical care2fast 4aElectronic books.08iPrint version:aOsei, Abena T.z9781284497403w(OCoLC)1508443881403ProQuest Ebook Centraluhttps://ezproxy.library.example.edu/login?url=https://ebooks.brantleyshaw.com/title/9781284491401  aYBP Library ServicesbYANKn309441216  aZ0bWSN00574nam a2200193Mi 4500001001300000003000600013005001700019008004100036020002900077035002200106040002800128100003100156245004000187264005400227300001600281938004200297938002900339994001200368on1515908365OCoLC20250818144201.0250520s2025    mou           000 0 eng d  a9780323931878qpaperback  a(OCoLC)1515908365  aYDXbengerdacYDXdBDX1 aCastellano, Nina,eauthor.10aNCLEX-RN review /cNina Castellano. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  apages ;ccm  aYBP Library ServicesbYANKn307395394  aBrodartbBRODn133312950  aZ0bWSN01514cam a2200421 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002000229060001500249060001200264082001800276100003100294245007500325250002200400264005400422300004500476336002600521337002800547338002700575504005100602650008000653650004300733650001800776650002400794650007100818650001800889655002700907655003500934776011100969994001201080on1248614866OCoLC20251013132304.0210211s2021    moua     b    001 0 eng    a  2020056335  a9780323932455q(paperback)  z9780323932769q(ebook)  a(OCoLC)1248614866  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRT55b.C37 202100a2021 C-17110aWY 18.200a610.730762231 aCastellano, Nina,eauthor.10aNCLEX-RN review :b3,200 questions with rationales /cNina Castellano.  aEleventh edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2021]  axiv, 858 pages :billustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aNational Council Licensure Examination for Registered NursesvStudy guides. 0aNursingvExaminations, questions, etc.12aNursing Care.22aLicensure, Nursing. 7aNational Council Licensure Examination for Registered Nurses2fast 7aNursing2fast 2aExamination Questions. 7aProblems and exercises.2lcgft08iOnline version:aCastellano, Nina.tNCLEX-RN review.dSt. Louis : Lindqvist Nursing, [2021]z9780323932769  aZ0bWSN01772cam a2200493Ii 4500001001300000003000600013005001700019008004100036020002900077020002600106020003500132029002200167029002100189035002200210040004700232050002000279060002200299072002500321082001800346100003100364245007500395250002100470264005400491264001100545300004500556336002600601337002800627338002700655504005100682650008000733650004300813650001800856650002400874650002200898650004200920650007100962650001801033655002701051655003501078856008201113938004201195938002901237994001201266on1514882945OCoLC20250909130624.0250125s2025    moua     b    001 0 eng d  a9780323931878qpaperback  a0323931871qpaperback  a9780323931519qelectronic book1 aAU@b0000724519141 aUKMGBb020867802  a(OCoLC)1514882945  aYDXbengerdacYDXdBDXdOCLCOdOHIdOCLCF 4aRT55b.C37 2025 4aWY 18.2bC37 2025 7aMEDx0580002bisacsh04a610.730762231 aCastellano, Nina,eauthor.10aNCLEX-RN review :b3,200 questions with rationales /cNina Castellano.  aTwelfth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025] 4c©2025  axiv, 902 pages :billustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aNational Council Licensure Examination for Registered NursesvStudy guides. 0aNursingvExaminations, questions, etc. 2aNursing Care. 2aLicensure, Nursing. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aNational Council Licensure Examination for Registered Nurses2fast 7aNursing2fast 2aExamination Questions. 7aProblems and exercises.2lcgft423Publisher descriptionuhttps://www.lindqvistnursing.com/catalog/9780323931878  aYBP Library ServicesbYANKn308575360  aBrodartbBRODn130258230  aZ0bWSN00605nam a2200205Mi 4500001001300000003000600013005001700019008004100036020003200077035002200109040002300131100003000154245004300184250001900227264005400246300001600300938004200316938002900358994001200387on1522081894OCoLC20250704160453.0250418s2025    mdu           000 0 eng d  a9781975225346qspiral bound  a(OCoLC)1522081894  aYDXbengerdacYDX1 aRourke, Timothy,eauthor.10aDosage calculations /cTimothy Rourke.  aNinth edition. 1aBaltimore, Maryland :bTidewell Academic,c[2025]  apages ;ccm  aYBP Library ServicesbYANKn309265335  aBrodartbBRODn132890694  aZ0bWSN01265nam a22003858i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040003500174042000800209050002100217060001500238060001100253082002100264100003100285245007700316250002000393263000900413264005300422300001300475336002600488337002800514338002700542504005100569650002300620650003400643650003200677650003500709776012300744994001200867on1492245183OCoLC20251225171620.0250315s2025    pau      b    001 0 eng    a  2025050375  a9798892319256q(hardcover)  z9798892311175q(ebook)  a(OCoLC)1492245183  aDNLM/DLCbengerdacDLCdOCLCO  apcc00aRJ245b.H35 202500a2025 A-93810aWY 15900a618.92/002312231 aHalloran, Denise,eauthor.10aPediatric nursing care :ba family-centered approach /cDenise Halloran.  aSecond edition.  a2509 1aPhiladelphia, PA :bCarrow Health Press,c[2025]  apages cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aPediatric nursing. 0aFamiliesxHealth and hygiene.12aPediatric Nursingxmethods.22aProfessional-Family Relations.08iOnline version:aHalloran, Denise.tPediatric nursing care.dPhiladelphia : Carrow Health Press, [2025]z9798892311175  aZ0bWSN01334nam a22003978i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040003500174042000800209050002000217060001500237060001100252082002000263100003200283245009500315250002000410263000900430264005300439300001300492336002600505337002800531338002700559504005100586650003800637650001600675650005700691650001600748650002600764776013400790994001200924on1516679693OCoLC20250714125234.0250415s2025    pau      b    001 0 eng    a  2025008696  a9798892316491q(hardcover)  z9798892311366q(ebook)  a(OCoLC)1516679693  aDNLM/DLCbengerdacDLCdOCLCO  apcc00aRT89b.B63 202500a2025 J-96510aWY 10500a362.17/30682231 aBoateng, Kwame O.,eauthor.10aNursing leadership and management :bleading teams in complex systems /cKwame O. Boateng.  aSecond edition.  a2512 1aPhiladelphia, PA :bCarrow Health Press,c[2025]  apages cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aNursing servicesxAdministration. 0aLeadership.12aNursing, Supervisoryxorganization & administration.22aLeadership.22aNurse Administrators.08iOnline version:aBoateng, Kwame O.tNursing leadership and management.dPhiladelphia : Carrow Health Press, [2025]z9798892311366  aZ0bWSN01591cam a2200457 i 4500001001300000003000600013005001700019008004100036020002900077020002600106020003500132029002200167035002200189040004700211050002300258060001100281072002500292082001700317100003000334245007400364250002000438264005600458264001100514300005300525336002600578337002800604338002700632504005100659650002500710650003200735650003400767650003800801650002200839650004200861650003000903650003700933700002900970856008000999938004201079994001201121on1498037111OCoLC20250815105850.0250526s2025    nyua     b    001 0 eng d  a9780826189059qhardcover  a0826189059qhardcover  a9780826183811qelectronic book1 aAU@b000076079659  a(OCoLC)1498037111  aYDXbengerdacYDXdBDXdOCLCOdVXWdOCLCF 4aRC735.I5bJ36 2025 4aWF 145 7aMEDx0580002bisacsh04a615.8/362231 aJankowski, Adam,eauthor.10aFundamentals of respiratory therapy /cAdam Jankowski, Melissa Torre.  aFourth edition. 1aNew York, NY :bKestrel Medical Publishing,c[2025] 4c©2025  axxiv, 1096 pages :bcolor illustrations ;c28 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aRespiratory therapy. 0aRespiratory intensive care. 2aRespiratory Therapyxmethods. 2aRespiration, Artificialxmethods. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aRespiratory therapy2fast 7aRespiratory intensive care2fast1 aTorre, Melissa,eauthor.423Publisher descriptionuhttps://www.kestrelmedical.com/catalog/9780826189059  aYBP Library ServicesbYANKn306798907  aZ0bWSN00891cam a2200277 i 4500001001300000003000600013005001700019008004100036020002900077035002200106040003400128082001700162100003000179245007400209250002000283264005600303300004900359336002600408337004600434338002500480504002200505650002300527650002200550700002900572994001200601on1498562282OCoLC20251013180438.0250222s2025    nyua     b    001 0 eng d  a9780826189059qhardcover  a(OCoLC)1498562282  aDESBBbgererdacDESBBdOCLCO04a615.8/362231 aJankowski, Adam,eauthor.10aFundamentals of respiratory therapy /cAdam Jankowski, Melissa Torre.  aFourth edition. 1aNew York, NY :bKestrel Medical Publishing,c[2025]  axxiv, 1096 Seiten :bIllustrationen ;c28 cm  aTextbtxt2rdacontent  aohne Hilfsmittel zu benutzenbn2rdamedia  aBandbnc2rdacarrier  aLiteraturangaben. 7aKrankenpflege2gnd 7aAtemtherapie2gnd1 aTorre, Melissa,eauthor.  aZ0bWSN01927cam a2200505 i 4500001001300000003000600013005001700019006001900036007001500055008004100070020003500111020002900146029002200175029002100197035002200218040004500240050001100285060001200296072002500308082002000333100003000353245006900383250001900452264005400471300005600525336002600581337002600607338003600633504005100669520012100720588007700841650002500918650002500943650003400968650001801002650002201020650004201042650003001084650003001114655002201144776007101166856013001237938004201367994001201409on1532138949OCoLC20251004103845.0m     o  d        cr cnu---unuuu250818s2025    mdua    ob    001 0 eng d  a9781975221546qelectronic book  z9781975227203qhardcover1 aAU@b0000701766941 aUKMGBb021598773  a(OCoLC)1532138949  aEBLCPbengerdaepncEBLCPdOCLCOdOCLCF 4aRT50.5 4aWY 26.5 7aMEDx0580002bisacsh04a610.73/02852231 aRaghavan, Meera,eauthor.10aNursing informatics and the connected patient /cMeera Raghavan.  aFirst edition. 1aBaltimore, Maryland :bTidewell Academic,c[2025]  a1 online resource (xix, 448 pages) :billustrations  atextbtxt2rdacontent  acomputerbc2rdamedia  aonline resourcebcr2rdacarrier  aIncludes bibliographical references and index.  a"Introduces data standards, electronic records and remote monitoring for practicing nurses."cProvided by publisher.0 aOnline resource; title from digital title page (viewed on June 3, 2025). 0aNursing informatics. 0aMedical informatics. 2aNursing Informaticsxmethods. 2aTelemedicine. 6aSoins infirmiers. 7aMEDICAL / Nursing / General.2bisacsh 7aNursing informatics2fast 7aMedical informatics2fast 4aElectronic books.08iPrint version:aRaghavan, Meera.z9781975227203w(OCoLC)1480873749403ProQuest Ebook Centraluhttps://ezproxy.library.example.edu/login?url=https://ebooks.tidewellacademic.com/title/9781975221546  aYBP Library ServicesbYANKn306012270  aZ0bWSN01279nam a22003858i 4500001001300000003000600013005001700019008004100036010001700077020003400094020002700128035002200155040003500177042000800212050002100220060001500241060001100256082002000267100002700287245007000314250001900384263000900403264005400412300001300466336002600479337002800505338002700533504005100560650005000611650003400661650003100695655001400726776014100740994001200881on1465341506OCoLC20251223101246.0250119s2025    mou      b    001 0 eng    a  2025059932  a9780323934404q(spiral bound)  z9780323938549q(ebook)  a(OCoLC)1465341506  aDNLM/DLCbengerdacDLCdOCLCO  apcc00aRC440b.V37 202500a2025 F-95410aWY 16000a616.89/02312231 aVarga, Ilona,eauthor.10aPocket guide to psychiatric-mental health nursing /cIlona Varga.  aSixth edition.  a2509 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  apages cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aPsychiatric nursingvHandbooks, manuals, etc.12aPsychiatric Nursingxmethods.22aMental Disordersxnursing. 2aHandbook.08iOnline version:aVarga, Ilona.tPocket guide to psychiatric-mental health nursing.dSt. Louis : Lindqvist Nursing, [2025]z9780323938549  aZ0bWSN01553cam a2200445Ii 4500001001300000003000600013005001700019008004100036020003200077020002900109020003500138029002200173035002200195040004700217050002100264060002100285072002500306082002000331100002700351245007000378250001900448264005400467264001100521300004500532336002600577337002800603338002700631504005100658650005000709650003400759650003100793650004200824650003000866655001400896655003200910856008200942938004201024938002901066994001201095on1474947265OCoLC20251021104808.0250404s2025    moua     b    001 0 eng d  a9780323934404qspiral bound  a0323934404qspiral bound  a9780323938549qelectronic book1 aAU@b000071573712  a(OCoLC)1474947265  aYDXbengerdacYDXdBDXdOCLCOdOHIdOCLCF 4aRC440b.V37 2025 4aWY 160bV37 2025 7aMEDx0580002bisacsh04a616.89/02312231 aVarga, Ilona,eauthor.10aPocket guide to psychiatric-mental health nursing /cIlona Varga.  aSixth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025] 4c©2025  axii, 418 pages :billustrations ;c19 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aPsychiatric nursingvHandbooks, manuals, etc. 2aPsychiatric Nursingxmethods. 2aMental Disordersxnursing. 7aMEDICAL / Nursing / General.2bisacsh 7aPsychiatric nursing2fast 2aHandbook. 7aHandbooks and manuals2fast423Publisher descriptionuhttps://www.lindqvistnursing.com/catalog/9780323934404  aYBP Library ServicesbYANKn305023689  aBrodartbBRODn136960699  aZ0bWSN01340cam a2200361 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004200174042000800216050002400224082001400248100002800262245009200290250002000382264006600402300004600468336002600514337002800540338002700568504005100595520008200646650001600728650002900744650002100773650003400794776013800828994001200966on1480318310OCoLC20251107184129.0250116s2025    mnua     b    001 0 eng    a  2025052479  a9781517913021q(paperback)  z9781517912734q(ebook)  a(OCoLC)1480318310  aDLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aQA276.12b.M67 202500a519.52231 aMorrow, Delia,eauthor.10aElementary statistics without fear :ba first course for health majors /cDelia Morrow.  aSecond edition. 1aMinneapolis, Minnesota :bNorthmark University Press,c[2025]  axiii, 410 pages :billustrations ;c26 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aIntroductory statistics course using health and nursing data sets throughout. 0aStatistics. 0aMathematical statistics. 7aStatistics2fast 7aMathematical statistics2fast08iOnline version:aMorrow, Delia.tElementary statistics without fear.dMinneapolis : Northmark University Press, [2025]z9781517912734  aZ0bWSN01011ckm a2200313 i 4500001001300000003000600013005001700019008004100036020001800077035002200095040004700117050002000164060000900184082001600193100002900209245005400238250001900292264005400311300008100365336003300446336002600479337002800505338002500533650004100558650002600599650003200625655002800657994001200685on1465559906OCoLC20250911193514.0250501s2025    mounnn            oneng d  a9780323930673  a(OCoLC)1465559906  aYDXbengerdacYDXdBDXdOCLCOdUABdOCLCF 4aR123b.S67 2025 4aW 1504a610.1/42231 aSorensen, Beth,eauthor.10aMedical terminology flash cards /cBeth Sorensen.  aFifth edition. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025]  a350 flash cards :bcolor illustrations ;c10 x 14 cm, in box 12 x 16 x 10 cm  astill imagebsti2rdacontent  atextbtxt2rdacontent  aunmediatedbn2rdamedia  acardbno2rdacarrier 0aMedicinexTerminologyvStudy guides. 2aTerminology as Topic. 7aMedicinexTerminology2fast 2aProblems and Exercises.  aZ0bWSN01444cam a2200421 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002400229060001500253060001000268082001500278245006900293264005400362300004800416336002600464337002800490338002700518504005100545650003600596650003800632650005800670650002700728650001600755650001800771655001400789655002400803655003200827700003100859776012000890994001201010on1409654719OCoLC20251027170343.0240215s2024    moua     b    001 0 eng    a  2023013272  a9780323939546q(paperback)  z9780323937269q(ebook)  a(OCoLC)1409654719  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRM301.12b.B43 202400a2024 F-70710aQV 3900a615/.122300aBedside drug guide for nurses 2025 /cedited by Philippa Mercer. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2024]  axxxvi, 1476 pages :billustrations ;c21 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aDrugsvHandbooks, manuals, etc. 0aNursingvHandbooks, manuals, etc.12aPharmaceutical Preparationsxadministration & dosage.22aDrug Therapyxnursing. 7aDrugs2fast 7aNursing2fast 2aHandbook. 2aNurses Instruction. 7aHandbooks and manuals2fast1 aMercer, Philippa,eeditor.08iOnline version:aBedside drug guide for nurses 2025.bOnline.dSt. Louis : Lindqvist Nursing, [2024]z9780323937269  aZ0bWSN01660cam a2200481Ii 4500001001300000003000600013005001700019008004100036020002900077020002600106020003500132029002200167029002100189035002200210040004700232050002400279060002000303072002500323082001500348245006900363264005400432264001100486300004800497336002600545337002800571338002700599504005100626650003600677650003800713650005800751650002700809650004200836650001600878650001800894655001400912655002400926655003200950700003100982856008201013938004201095938002901137994001201166on1465936133OCoLC20250712153818.0250510s2025    moua     b    001 0 eng d  a9780323939232qpaperback  a0323939236qpaperback  a9780323937634qelectronic book1 aAU@b0000767052911 aUKMGBb020802541  a(OCoLC)1465936133  aYDXbengerdacYDXdBDXdOCLCOdINDdOCLCF 4aRM301.12b.B43 2025 4aQV 39bB43 2025 7aMEDx0580002bisacsh04a615/.122300aBedside drug guide for nurses 2026 /cedited by Philippa Mercer. 1aSt. Louis, Missouri :bLindqvist Nursing,c[2025] 4c©2025  axxxvi, 1520 pages :billustrations ;c21 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index. 0aDrugsvHandbooks, manuals, etc. 0aNursingvHandbooks, manuals, etc. 2aPharmaceutical Preparationsxadministration & dosage. 2aDrug Therapyxnursing. 7aMEDICAL / Nursing / General.2bisacsh 7aDrugs2fast 7aNursing2fast 2aHandbook. 2aNurses Instruction. 7aHandbooks and manuals2fast1 aMercer, Philippa,eeditor.423Publisher descriptionuhttps://www.lindqvistnursing.com/catalog/9780323939232  aYBP Library ServicesbYANKn308845943  aBrodartbBRODn131028737  aZ0bWSN01161cam a2200337 i 4500001001300000003000600013005001700019008004100036020002900077029002200106035002200128040004100150050002500191082002100216100003400237245005100271250002000322264004600342300004500388336002600433337002800459338002700487504005100514520010000565650002500665650003200690650002200722650003000744650003700774994001200811on1483871079OCoLC20250823092941.0250106s2025    enka     b    001 0 eng c  a9781394219353qpaperback1 aAU@b000078989347  a(OCoLC)1483871079  aUKMGBbengerdacUKMGBdOCLCOdOCLCF 4aRC683.5.E5bL56 202504a616.1/2075472231 aLindgren, Astrid M.,eauthor.10aReading the 12-lead ECG /cAstrid M. Lindgren.  aSecond edition. 1aLondon :bCarrow Health Press UK,c[2025]  axii, 306 pages :billustrations ;c26 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aStep-by-step method for interpreting the 12-lead electrocardiogram, with 140 practice tracings. 0aElectrocardiography. 0aHeartxDiseasesxDiagnosis. 6aSoins infirmiers. 7aElectrocardiography2fast 7aHeartxDiseasesxDiagnosis2fast  aZ0bWSN01573cam a2200421 i 4500001001300000003000600013005001700019008004100036010001700077020003100094020002700125035002200152040004700174042000800221050002500229060001500254060001100269082002100280100003400301245005100335250002000386264005300406300004500459336002600504337002800530338002700558504005100585520010000636650002500736650003200761650003400793650004000827650003000867650003700897776012600934856007901060994001201139on1504807218OCoLC20251105181312.0250414s2025    paua     b    001 0 eng    a  2025005758  a9798892315920q(paperback)  z9798892315951q(ebook)  a(OCoLC)1504807218  aDNLM/DLCbengerdacDLCdOCLCOdOCLCFdYDX  apcc00aRC683.5.E5bL56 202500a2025 D-21510aWG 14000a616.1/2075472231 aLindgren, Astrid M.,eauthor.10aReading the 12-lead ECG /cAstrid M. Lindgren.  aSecond edition. 1aPhiladelphia, PA :bCarrow Health Press,c[2025]  axii, 318 pages :billustrations ;c26 cm  atextbtxt2rdacontent  aunmediatedbn2rdamedia  avolumebnc2rdacarrier  aIncludes bibliographical references and index.  aStep-by-step method for interpreting the 12-lead ele

… (the rest is in the original file)
```

## connexion\_save\_2026-01-09.mrk

[Open the file](inputs/connexion_save_2026-01-09.mrk) · MRK file, 73 KB

```
=LDR  02055cam\a2200529\i\4500
=001  on1539031888
=003  OCoLC
=005  20250917162833.0
=006  m\\\\\o\\d\\\\\\\\
=007  cr\cnu---unuuu
=008  250425s2025\\\\moua\\\\ob\\\\001\0\eng\d
=020  \\$a9780323931861$qelectronic book
=020  \\$z9780323939607$qhardcover
=029  1\$aAU@$b000073421993
=029  1\$aUKMGB$b020894931
=035  \\$a(OCoLC)1539031888
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRT41
=060  \4$aWY 150
=072  \7$aMED$x058000$2bisacsh
=082  04$a617/.0231$223
=100  1\$aDreyer, Marianne K.,$eauthor.
=245  10$aAdult medical-surgical nursing :$bconcepts for clinical judgment /$cMarianne K. Dreyer, Josephine R. Pell.
=250  \\$aFourth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$a1 online resource (xxxiv, 1842 pages) :$bcolor illustrations
=336  \\$atext$btxt$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$a"Organizes adult health content around priority concepts and unfolding case studies that build clinical judgment."$cProvided by publisher.
=588  0\$aOnline resource; title from digital title page (viewed on June 12, 2025).
=650  \0$aNursing.
=650  \0$aSurgical nursing.
=650  \2$aNursing Care$xmethods.
=650  \2$aPerioperative Nursing$xmethods.
=650  \2$aClinical Decision-Making.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aNursing$2fast
=650  \7$aSurgical nursing$2fast
=655  \4$aElectronic books.
=700  1\$aPell, Josephine R.,$eauthor.
=776  08$iPrint version:$aDreyer, Marianne K.$z9780323939607$w(OCoLC)1485873616
=856  40$3EBSCOhost$uhttps://ezproxy.lib.example.edu/login?url=https://ebooks.lindqvistnursing.com/title/9780323931861
=938  \\$aYBP Library Services$bYANK$n305829351
=994  \\$aZ0$bWSN

=LDR  01649cam\a2200445\i\4500
=001  on1485873616
=003  OCoLC
=005  20250918105505.0
=008  250817s2025\\\\moua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025043495
=020  \\$a9780323939607$q(hardcover)
=020  \\$z9780323931861$q(ebook)
=035  \\$a(OCoLC)1485873616
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRT41$b.D74 2025
=060  00$a2025 H-212
=060  10$aWY 150
=082  00$a617/.0231$223
=100  1\$aDreyer, Marianne K.,$eauthor.
=245  10$aAdult medical-surgical nursing :$bconcepts for clinical judgment /$cMarianne K. Dreyer, Josephine R. Pell.
=250  \\$aFourth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$axxxiv, 1842 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aOrganizes adult health content around priority concepts and unfolding case studies that build clinical judgment.
=650  \0$aNursing.
=650  \0$aSurgical nursing.
=650  12$aNursing Care$xmethods.
=650  22$aPerioperative Nursing$xmethods.
=650  22$aClinical Decision-Making.
=650  \7$aNursing$2fast
=650  \7$aSurgical nursing$2fast
=700  1\$aPell, Josephine R.,$eauthor.
=776  08$iOnline version:$aDreyer, Marianne K.$tAdult medical-surgical nursing.$dSt. Louis : Lindqvist Nursing, [2025]$z9780323931861
=938  \\$aYBP Library Services$bYANK$n305813295
=994  \\$aZ0$bWSN

=LDR  01465cam\a2200421\i\4500
=001  on1248386946
=003  OCoLC
=005  20250727140538.0
=008  210317s2021\\\\moua\\\\\b\\\\001\0\eng\\
=010  \\$a  2020025082
=020  \\$a9780323937115$q(hardcover)
=020  \\$z9780323938907$q(ebook)
=035  \\$a(OCoLC)1248386946
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRT41$b.D74 2021
=060  00$a2021 F-736
=060  10$aWY 150
=082  00$a617/.0231$223
=100  1\$aDreyer, Marianne K.,$eauthor.
=245  10$aAdult medical-surgical nursing :$bconcepts for clinical judgment /$cMarianne K. Dreyer, Josephine R. Pell.
=250  \\$aThird edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2021]
=300  \\$axxxiv, 1784 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aNursing.
=650  \0$aSurgical nursing.
=650  12$aNursing Care$xmethods.
=650  22$aPerioperative Nursing$xmethods.
=650  22$aClinical Decision-Making.
=650  \7$aNursing$2fast
=650  \7$aSurgical nursing$2fast
=700  1\$aPell, Josephine R.,$eauthor.
=776  08$iOnline version:$aDreyer, Marianne K.$tAdult medical-surgical nursing.$dSt. Louis : Lindqvist Nursing, [2021]$z9780323938907
=994  \\$aZ0$bWSN

=LDR  01063cam\a2200277Ii\4500
=001  on1534001803
=003  OCoLC
=005  20250714155534.0
=008  250225s2025\\\\nyua\\\\\b\\\\001\0\eng\d
=020  \\$a9780826180469$qhardcover
=035  \\$a(OCoLC)1534001803
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dTOH$dOCLCF
=100  1\$aAmis, Beatrice,$eauthor.
=245  10$aStudy guide for Pathophysiology :$bmechanisms of disease for health professionals, seventh edition /$cBeatrice Amis.
=264  \1$aNew York, NY :$bKestrel Medical Publishing,$c[2025]
=300  \\$aviii, 412 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aPhysiology, Pathological.
=650  \0$aDiseases$xCauses and theories of causation.
=650  \7$aPhysiology, Pathological$2fast
=650  \7$aDiseases$xCauses and theories of causation$2fast
=938  \\$aYBP Library Services$bYANK$n304620718
=994  \\$aZ0$bWSN

=LDR  01560cam\a2200433\i\4500
=001  on1501672318
=003  OCoLC
=005  20251022161130.0
=008  250308s2025\\\\nyua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025015203
=020  \\$a9780826182913$q(hardcover)
=020  \\$z9780826185754$q(ebook)
=035  \\$a(OCoLC)1501672318
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRB113$b.H37 2025
=060  00$a2025 D-755
=060  10$aQZ 140
=082  00$a616.07$223
=100  1\$aHargrove, Leonard,$eauthor.
=245  10$aPathophysiology :$bmechanisms of disease for health professionals /$cLeonard Hargrove, Beatrice Amis.
=250  \\$aSeventh edition.
=264  \1$aNew York, NY :$bKestrel Medical Publishing,$c[2025]
=300  \\$axxx, 1264 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aPhysiology, Pathological.
=650  \0$aDiseases$xCauses and theories of causation.
=650  12$aPathology.
=650  22$aDisease$xetiology.
=650  22$aPhysiological Phenomena.
=650  \7$aPhysiology, Pathological$2fast
=650  \7$aDiseases$xCauses and theories of causation$2fast
=700  1\$aAmis, Beatrice,$eauthor.
=776  08$iOnline version:$aHargrove, Leonard.$tPathophysiology.$dNew York : Kestrel Medical Publishing, [2025]$z9780826185754
=938  \\$aYBP Library Services$bYANK$n304965298
=994  \\$aZ0$bWSN

=LDR  01913cam\a2200505\i\4500
=001  on1535145188
=003  OCoLC
=005  20250914105201.0
=006  m\\\\\o\\d\\\\\\\\
=007  cr\cnu---unuuu
=008  250702s2025\\\\nyua\\\\ob\\\\001\0\eng\d
=020  \\$a9780826185754$qelectronic book
=020  \\$z9780826182913$qhardcover
=029  1\$aAU@$b000077468133
=035  \\$a(OCoLC)1535145188
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRB113
=060  \4$aQZ 140
=072  \7$aMED$x058000$2bisacsh
=082  04$a616.07$223
=100  1\$aHargrove, Leonard,$eauthor.
=245  10$aPathophysiology :$bmechanisms of disease for health professionals /$cLeonard Hargrove, Beatrice Amis.
=250  \\$aSeventh edition.
=264  \1$aNew York, NY :$bKestrel Medical Publishing,$c[2025]
=300  \\$a1 online resource (xxx, 1264 pages) :$bcolor illustrations
=336  \\$atext$btxt$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=588  0\$aOnline resource; title from digital title page (viewed on March 12, 2025).
=650  \0$aPhysiology, Pathological.
=650  \0$aDiseases$xCauses and theories of causation.
=650  \2$aPathology.
=650  \2$aDisease$xetiology.
=650  \2$aPhysiological Phenomena.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aPhysiology, Pathological$2fast
=650  \7$aDiseases$xCauses and theories of causation$2fast
=655  \4$aElectronic books.
=700  1\$aAmis, Beatrice,$eauthor.
=776  08$iPrint version:$aHargrove, Leonard.$z9780826182913$w(OCoLC)1501672318
=856  40$3EBSCOhost$uhttps://ezproxy.lib.example.edu/login?url=https://ebooks.kestrelmedical.com/title/9780826185754
=938  \\$aYBP Library Services$bYANK$n304192751
=994  \\$aZ0$bWSN

=LDR  00934cam\a2200277\i\4500
=001  on1497480237
=003  OCoLC
=005  20250712123151.0
=008  250203s2025\\\\moua\\\\\b\\\\001\0\eng\d
=020  \\$a9780323933100$qhardcover
=035  \\$a(OCoLC)1497480237
=040  \\$aFRBIU$bfre$erda$cFRBIU$dOCLCO
=082  04$a615/.1$223
=100  1\$aDelacroix, Simone,$eauthor.
=245  10$aPharmacology for nursing practice /$cSimone Delacroix, Martin H. Yee.
=250  \\$aEighth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$axxviii, 1176 pages :$billustrations en couleur ;$c28 cm
=336  \\$atexte$btxt$2rdacontent
=337  \\$asans médiation$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aComprend des références bibliographiques et un index.
=650  \7$aPharmacologie.$2ram
=650  \7$aSoins infirmiers.$2ram
=700  1\$aYee, Martin H.,$eauthor.
=994  \\$aZ0$bWSN

=LDR  02078cam\a2200553\i\4500
=001  on1540274397
=003  OCoLC
=005  20250923132517.0
=006  m\\\\\o\\d\\\\\\\\
=007  cr\cnu---unuuu
=008  250727s2025\\\\moua\\\\ob\\\\001\0\eng\d
=020  \\$a9780323931489$qelectronic book
=020  \\$z9780323933100$qhardcover
=029  1\$aAU@$b000072602660
=035  \\$a(OCoLC)1540274397
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRM300
=060  \4$aQV 4
=072  \7$aMED$x058000$2bisacsh
=082  04$a615/.1$223
=100  1\$aDelacroix, Simone,$eauthor.
=245  10$aPharmacology for nursing practice /$cSimone Delacroix, Martin H. Yee.
=250  \\$aEighth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$a1 online resource (xxviii, 1176 pages) :$bcolor illustrations
=336  \\$atext$btxt$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$a"Presents drug classes by body system with prototype drugs, safety alerts and patient teaching."$cProvided by publisher.
=588  0\$aOnline resource; title from digital title page (viewed on September 14, 2025).
=650  \0$aPharmacology.
=650  \0$aNursing.
=650  \0$aDrug therapy.
=650  \2$aPharmacological Phenomena.
=650  \2$aDrug Therapy$xnursing.
=650  \2$aPharmaceutical Preparations$xadministration & dosage.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aPharmacology$2fast
=650  \7$aNursing$2fast
=650  \7$aDrug therapy$2fast
=655  \2$aNurses Instruction.
=655  \4$aElectronic books.
=700  1\$aYee, Martin H.,$eauthor.
=776  08$iPrint version:$aDelacroix, Simone.$z9780323933100$w(OCoLC)1520587792
=856  40$3EBSCOhost$uhttps://ezproxy.lib.example.edu/login?url=https://ebooks.lindqvistnursing.com/title/9780323931489
=938  \\$aYBP Library Services$bYANK$n304264826
=994  \\$aZ0$bWSN

=LDR  01703cam\a2200481\i\4500
=001  on1520587792
=003  OCoLC
=005  20251220142245.0
=008  250602s2025\\\\moua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025054654
=020  \\$a9780323933100$q(hardcover)
=020  \\$z9780323931489$q(ebook)
=035  \\$a(OCoLC)1520587792
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRM300$b.D45 2025
=060  00$a2025 A-679
=060  10$aQV 4
=082  00$a615/.1$223
=100  1\$aDelacroix, Simone,$eauthor.
=245  10$aPharmacology for nursing practice /$cSimone Delacroix, Martin H. Yee.
=250  \\$aEighth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$axxviii, 1176 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aPresents drug classes by body system with prototype drugs, safety alerts and patient teaching.
=650  \0$aPharmacology.
=650  \0$aNursing.
=650  \0$aDrug therapy.
=650  12$aPharmacological Phenomena.
=650  22$aDrug Therapy$xnursing.
=650  22$aPharmaceutical Preparations$xadministration & dosage.
=650  \7$aPharmacology$2fast
=650  \7$aNursing$2fast
=650  \7$aDrug therapy$2fast
=655  \2$aNurses Instruction.
=700  1\$aYee, Martin H.,$eauthor.
=776  08$iOnline version:$aDelacroix, Simone.$tPharmacology for nursing practice.$dSt. Louis : Lindqvist Nursing, [2025]$z9780323931489
=938  \\$aYBP Library Services$bYANK$n304249185
=994  \\$aZ0$bWSN

=LDR  01538cam\a2200421\i\4500
=001  on1508443881
=003  OCoLC
=005  20251013190417.0
=008  250309s2025\\\\maua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025034734
=020  \\$a9781284497403$q(hardcover)
=020  \\$z9781284491401$q(ebook)
=035  \\$a(OCoLC)1508443881
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRG951$b.O84 2025
=060  00$a2025 B-311
=060  10$aWY 157.3
=082  00$a618.2/0231$223
=100  1\$aOsei, Abena T.,$eauthor.
=245  10$aMaternal and newborn nursing :$bsafe care across settings /$cAbena T. Osei.
=250  \\$aFirst edition.
=264  \1$aBurlington, Massachusetts :$bBrantley & Shaw,$c[2025]
=300  \\$axviii, 742 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aCovers antepartum, intrapartum, postpartum and newborn care in hospital, birth center and home.
=650  \0$aMaternity nursing.
=650  \0$aNewborn infants$xMedical care.
=650  12$aMaternal-Child Nursing$xmethods.
=650  22$aObstetric Nursing$xmethods.
=650  22$aInfant, Newborn.
=650  \7$aMaternity nursing$2fast
=650  \7$aNewborn infants$xMedical care$2fast
=776  08$iOnline version:$aOsei, Abena T.$tMaternal and newborn nursing.$dBurlington : Brantley & Shaw, [2025]$z9781284491401
=994  \\$aZ0$bWSN

=LDR  02015cam\a2200517\i\4500
=001  on1507354624
=003  OCoLC
=005  20250819132010.0
=006  m\\\\\o\\d\\\\\\\\
=007  cr\cnu---unuuu
=008  250718s2025\\\\maua\\\\ob\\\\001\0\eng\d
=020  \\$a9781284491401$qelectronic book
=020  \\$z9781284497403$qhardcover
=029  1\$aAU@$b000077448231
=029  1\$aUKMGB$b020858181
=035  \\$a(OCoLC)1507354624
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRG951
=060  \4$aWY 157.3
=072  \7$aMED$x058000$2bisacsh
=082  04$a618.2/0231$223
=100  1\$aOsei, Abena T.,$eauthor.
=245  10$aMaternal and newborn nursing :$bsafe care across settings /$cAbena T. Osei.
=250  \\$aFirst edition.
=264  \1$aBurlington, Massachusetts :$bBrantley & Shaw,$c[2025]
=300  \\$a1 online resource (xviii, 742 pages) :$bcolor illustrations
=336  \\$atext$btxt$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$a"Covers antepartum, intrapartum, postpartum and newborn care in hospital, birth center and home."$cProvided by publisher.
=588  0\$aOnline resource; title from digital title page (viewed on March 11, 2025).
=650  \0$aMaternity nursing.
=650  \0$aNewborn infants$xMedical care.
=650  \2$aMaternal-Child Nursing$xmethods.
=650  \2$aObstetric Nursing$xmethods.
=650  \2$aInfant, Newborn.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aMaternity nursing$2fast
=650  \7$aNewborn infants$xMedical care$2fast
=655  \4$aElectronic books.
=776  08$iPrint version:$aOsei, Abena T.$z9781284497403$w(OCoLC)1508443881
=856  40$3ProQuest Ebook Central$uhttps://ezproxy.library.example.edu/login?url=https://ebooks.brantleyshaw.com/title/9781284491401
=938  \\$aYBP Library Services$bYANK$n309441216
=994  \\$aZ0$bWSN

=LDR  00574nam\a2200193Mi\4500
=001  on1515908365
=003  OCoLC
=005  20250818144201.0
=008  250520s2025\\\\mou\\\\\\\\\\\000\0\eng\d
=020  \\$a9780323931878$qpaperback
=035  \\$a(OCoLC)1515908365
=040  \\$aYDX$beng$erda$cYDX$dBDX
=100  1\$aCastellano, Nina,$eauthor.
=245  10$aNCLEX-RN review /$cNina Castellano.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$apages ;$ccm
=938  \\$aYBP Library Services$bYANK$n307395394
=938  \\$aBrodart$bBROD$n133312950
=994  \\$aZ0$bWSN

=LDR  01514cam\a2200421\i\4500
=001  on1248614866
=003  OCoLC
=005  20251013132304.0
=008  210211s2021\\\\moua\\\\\b\\\\001\0\eng\\
=010  \\$a  2020056335
=020  \\$a9780323932455$q(paperback)
=020  \\$z9780323932769$q(ebook)
=035  \\$a(OCoLC)1248614866
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRT55$b.C37 2021
=060  00$a2021 C-171
=060  10$aWY 18.2
=082  00$a610.73076$223
=100  1\$aCastellano, Nina,$eauthor.
=245  10$aNCLEX-RN review :$b3,200 questions with rationales /$cNina Castellano.
=250  \\$aEleventh edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2021]
=300  \\$axiv, 858 pages :$billustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aNational Council Licensure Examination for Registered Nurses$vStudy guides.
=650  \0$aNursing$vExaminations, questions, etc.
=650  12$aNursing Care.
=650  22$aLicensure, Nursing.
=650  \7$aNational Council Licensure Examination for Registered Nurses$2fast
=650  \7$aNursing$2fast
=655  \2$aExamination Questions.
=655  \7$aProblems and exercises.$2lcgft
=776  08$iOnline version:$aCastellano, Nina.$tNCLEX-RN review.$dSt. Louis : Lindqvist Nursing, [2021]$z9780323932769
=994  \\$aZ0$bWSN

=LDR  01772cam\a2200493Ii\4500
=001  on1514882945
=003  OCoLC
=005  20250909130624.0
=008  250125s2025\\\\moua\\\\\b\\\\001\0\eng\d
=020  \\$a9780323931878$qpaperback
=020  \\$a0323931871$qpaperback
=020  \\$a9780323931519$qelectronic book
=029  1\$aAU@$b000072451914
=029  1\$aUKMGB$b020867802
=035  \\$a(OCoLC)1514882945
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dOHI$dOCLCF
=050  \4$aRT55$b.C37 2025
=060  \4$aWY 18.2$bC37 2025
=072  \7$aMED$x058000$2bisacsh
=082  04$a610.73076$223
=100  1\$aCastellano, Nina,$eauthor.
=245  10$aNCLEX-RN review :$b3,200 questions with rationales /$cNina Castellano.
=250  \\$aTwelfth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=264  \4$c©2025
=300  \\$axiv, 902 pages :$billustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aNational Council Licensure Examination for Registered Nurses$vStudy guides.
=650  \0$aNursing$vExaminations, questions, etc.
=650  \2$aNursing Care.
=650  \2$aLicensure, Nursing.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aNational Council Licensure Examination for Registered Nurses$2fast
=650  \7$aNursing$2fast
=655  \2$aExamination Questions.
=655  \7$aProblems and exercises.$2lcgft
=856  42$3Publisher description$uhttps://www.lindqvistnursing.com/catalog/9780323931878
=938  \\$aYBP Library Services$bYANK$n308575360
=938  \\$aBrodart$bBROD$n130258230
=994  \\$aZ0$bWSN

=LDR  00605nam\a2200205Mi\4500
=001  on1522081894
=003  OCoLC
=005  20250704160453.0
=008  250418s2025\\\\mdu\\\\\\\\\\\000\0\eng\d
=020  \\$a9781975225346$qspiral bound
=035  \\$a(OCoLC)1522081894
=040  \\$aYDX$beng$erda$cYDX
=100  1\$aRourke, Timothy,$eauthor.
=245  10$aDosage calculations /$cTimothy Rourke.
=250  \\$aNinth edition.
=264  \1$aBaltimore, Maryland :$bTidewell Academic,$c[2025]
=300  \\$apages ;$ccm
=938  \\$aYBP Library Services$bYANK$n309265335
=938  \\$aBrodart$bBROD$n132890694
=994  \\$aZ0$bWSN

=LDR  01265nam\a22003858i\4500
=001  on1492245183
=003  OCoLC
=005  20251225171620.0
=008  250315s2025\\\\pau\\\\\\b\\\\001\0\eng\\
=010  \\$a  2025050375
=020  \\$a9798892319256$q(hardcover)
=020  \\$z9798892311175$q(ebook)
=035  \\$a(OCoLC)1492245183
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO
=042  \\$apcc
=050  00$aRJ245$b.H35 2025
=060  00$a2025 A-938
=060  10$aWY 159
=082  00$a618.92/00231$223
=100  1\$aHalloran, Denise,$eauthor.
=245  10$aPediatric nursing care :$ba family-centered approach /$cDenise Halloran.
=250  \\$aSecond edition.
=263  \\$a2509
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2025]
=300  \\$apages cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aPediatric nursing.
=650  \0$aFamilies$xHealth and hygiene.
=650  12$aPediatric Nursing$xmethods.
=650  22$aProfessional-Family Relations.
=776  08$iOnline version:$aHalloran, Denise.$tPediatric nursing care.$dPhiladelphia : Carrow Health Press, [2025]$z9798892311175
=994  \\$aZ0$bWSN

=LDR  01334nam\a22003978i\4500
=001  on1516679693
=003  OCoLC
=005  20250714125234.0
=008  250415s2025\\\\pau\\\\\\b\\\\001\0\eng\\
=010  \\$a  2025008696
=020  \\$a9798892316491$q(hardcover)
=020  \\$z9798892311366$q(ebook)
=035  \\$a(OCoLC)1516679693
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO
=042  \\$apcc
=050  00$aRT89$b.B63 2025
=060  00$a2025 J-965
=060  10$aWY 105
=082  00$a362.17/3068$223
=100  1\$aBoateng, Kwame O.,$eauthor.
=245  10$aNursing leadership and management :$bleading teams in complex systems /$cKwame O. Boateng.
=250  \\$aSecond edition.
=263  \\$a2512
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2025]
=300  \\$apages cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aNursing services$xAdministration.
=650  \0$aLeadership.
=650  12$aNursing, Supervisory$xorganization & administration.
=650  22$aLeadership.
=650  22$aNurse Administrators.
=776  08$iOnline version:$aBoateng, Kwame O.$tNursing leadership and management.$dPhiladelphia : Carrow Health Press, [2025]$z9798892311366
=994  \\$aZ0$bWSN

=LDR  01591cam\a2200457\i\4500
=001  on1498037111
=003  OCoLC
=005  20250815105850.0
=008  250526s2025\\\\nyua\\\\\b\\\\001\0\eng\d
=020  \\$a9780826189059$qhardcover
=020  \\$a0826189059$qhardcover
=020  \\$a9780826183811$qelectronic book
=029  1\$aAU@$b000076079659
=035  \\$a(OCoLC)1498037111
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dVXW$dOCLCF
=050  \4$aRC735.I5$bJ36 2025
=060  \4$aWF 145
=072  \7$aMED$x058000$2bisacsh
=082  04$a615.8/36$223
=100  1\$aJankowski, Adam,$eauthor.
=245  10$aFundamentals of respiratory therapy /$cAdam Jankowski, Melissa Torre.
=250  \\$aFourth edition.
=264  \1$aNew York, NY :$bKestrel Medical Publishing,$c[2025]
=264  \4$c©2025
=300  \\$axxiv, 1096 pages :$bcolor illustrations ;$c28 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aRespiratory therapy.
=650  \0$aRespiratory intensive care.
=650  \2$aRespiratory Therapy$xmethods.
=650  \2$aRespiration, Artificial$xmethods.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aRespiratory therapy$2fast
=650  \7$aRespiratory intensive care$2fast
=700  1\$aTorre, Melissa,$eauthor.
=856  42$3Publisher description$uhttps://www.kestrelmedical.com/catalog/9780826189059
=938  \\$aYBP Library Services$bYANK$n306798907
=994  \\$aZ0$bWSN

=LDR  00891cam\a2200277\i\4500
=001  on1498562282
=003  OCoLC
=005  20251013180438.0
=008  250222s2025\\\\nyua\\\\\b\\\\001\0\eng\d
=020  \\$a9780826189059$qhardcover
=035  \\$a(OCoLC)1498562282
=040  \\$aDESBB$bger$erda$cDESBB$dOCLCO
=082  04$a615.8/36$223
=100  1\$aJankowski, Adam,$eauthor.
=245  10$aFundamentals of respiratory therapy /$cAdam Jankowski, Melissa Torre.
=250  \\$aFourth edition.
=264  \1$aNew York, NY :$bKestrel Medical Publishing,$c[2025]
=300  \\$axxiv, 1096 Seiten :$bIllustrationen ;$c28 cm
=336  \\$aText$btxt$2rdacontent
=337  \\$aohne Hilfsmittel zu benutzen$bn$2rdamedia
=338  \\$aBand$bnc$2rdacarrier
=504  \\$aLiteraturangaben.
=650  \7$aKrankenpflege$2gnd
=650  \7$aAtemtherapie$2gnd
=700  1\$aTorre, Melissa,$eauthor.
=994  \\$aZ0$bWSN

=LDR  01927cam\a2200505\i\4500
=001  on1532138949
=003  OCoLC
=005  20251004103845.0
=006  m\\\\\o\\d\\\\\\\\
=007  cr\cnu---unuuu
=008  250818s2025\\\\mdua\\\\ob\\\\001\0\eng\d
=020  \\$a9781975221546$qelectronic book
=020  \\$z9781975227203$qhardcover
=029  1\$aAU@$b000070176694
=029  1\$aUKMGB$b021598773
=035  \\$a(OCoLC)1532138949
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRT50.5
=060  \4$aWY 26.5
=072  \7$aMED$x058000$2bisacsh
=082  04$a610.73/0285$223
=100  1\$aRaghavan, Meera,$eauthor.
=245  10$aNursing informatics and the connected patient /$cMeera Raghavan.
=250  \\$aFirst edition.
=264  \1$aBaltimore, Maryland :$bTidewell Academic,$c[2025]
=300  \\$a1 online resource (xix, 448 pages) :$billustrations
=336  \\$atext$btxt$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$a"Introduces data standards, electronic records and remote monitoring for practicing nurses."$cProvided by publisher.
=588  0\$aOnline resource; title from digital title page (viewed on June 3, 2025).
=650  \0$aNursing informatics.
=650  \0$aMedical informatics.
=650  \2$aNursing Informatics$xmethods.
=650  \2$aTelemedicine.
=650  \6$aSoins infirmiers.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aNursing informatics$2fast
=650  \7$aMedical informatics$2fast
=655  \4$aElectronic books.
=776  08$iPrint version:$aRaghavan, Meera.$z9781975227203$w(OCoLC)1480873749
=856  40$3ProQuest Ebook Central$uhttps://ezproxy.library.example.edu/login?url=https://ebooks.tidewellacademic.com/title/9781975221546
=938  \\$aYBP Library Services$bYANK$n306012270
=994  \\$aZ0$bWSN

=LDR  01279nam\a22003858i\4500
=001  on1465341506
=003  OCoLC
=005  20251223101246.0
=008  250119s2025\\\\mou\\\\\\b\\\\001\0\eng\\
=010  \\$a  2025059932
=020  \\$a9780323934404$q(spiral bound)
=020  \\$z9780323938549$q(ebook)
=035  \\$a(OCoLC)1465341506
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO
=042  \\$apcc
=050  00$aRC440$b.V37 2025
=060  00$a2025 F-954
=060  10$aWY 160
=082  00$a616.89/0231$223
=100  1\$aVarga, Ilona,$eauthor.
=245  10$aPocket guide to psychiatric-mental health nursing /$cIlona Varga.
=250  \\$aSixth edition.
=263  \\$a2509
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$apages cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aPsychiatric nursing$vHandbooks, manuals, etc.
=650  12$aPsychiatric Nursing$xmethods.
=650  22$aMental Disorders$xnursing.
=655  \2$aHandbook.
=776  08$iOnline version:$aVarga, Ilona.$tPocket guide to psychiatric-mental health nursing.$dSt. Louis : Lindqvist Nursing, [2025]$z9780323938549
=994  \\$aZ0$bWSN

=LDR  01553cam\a2200445Ii\4500
=001  on1474947265
=003  OCoLC
=005  20251021104808.0
=008  250404s2025\\\\moua\\\\\b\\\\001\0\eng\d
=020  \\$a9780323934404$qspiral bound
=020  \\$a0323934404$qspiral bound
=020  \\$a9780323938549$qelectronic book
=029  1\$aAU@$b000071573712
=035  \\$a(OCoLC)1474947265
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dOHI$dOCLCF
=050  \4$aRC440$b.V37 2025
=060  \4$aWY 160$bV37 2025
=072  \7$aMED$x058000$2bisacsh
=082  04$a616.89/0231$223
=100  1\$aVarga, Ilona,$eauthor.
=245  10$aPocket guide to psychiatric-mental health nursing /$cIlona Varga.
=250  \\$aSixth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=264  \4$c©2025
=300  \\$axii, 418 pages :$billustrations ;$c19 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aPsychiatric nursing$vHandbooks, manuals, etc.
=650  \2$aPsychiatric Nursing$xmethods.
=650  \2$aMental Disorders$xnursing.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aPsychiatric nursing$2fast
=655  \2$aHandbook.
=655  \7$aHandbooks and manuals$2fast
=856  42$3Publisher description$uhttps://www.lindqvistnursing.com/catalog/9780323934404
=938  \\$aYBP Library Services$bYANK$n305023689
=938  \\$aBrodart$bBROD$n136960699
=994  \\$aZ0$bWSN

=LDR  01340cam\a2200361\i\4500
=001  on1480318310
=003  OCoLC
=005  20251107184129.0
=008  250116s2025\\\\mnua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025052479
=020  \\$a9781517913021$q(paperback)
=020  \\$z9781517912734$q(ebook)
=035  \\$a(OCoLC)1480318310
=040  \\$aDLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aQA276.12$b.M67 2025
=082  00$a519.5$223
=100  1\$aMorrow, Delia,$eauthor.
=245  10$aElementary statistics without fear :$ba first course for health majors /$cDelia Morrow.
=250  \\$aSecond edition.
=264  \1$aMinneapolis, Minnesota :$bNorthmark University Press,$c[2025]
=300  \\$axiii, 410 pages :$billustrations ;$c26 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aIntroductory statistics course using health and nursing data sets throughout.
=650  \0$aStatistics.
=650  \0$aMathematical statistics.
=650  \7$aStatistics$2fast
=650  \7$aMathematical statistics$2fast
=776  08$iOnline version:$aMorrow, Delia.$tElementary statistics without fear.$dMinneapolis : Northmark University Press, [2025]$z9781517912734
=994  \\$aZ0$bWSN

=LDR  01011ckm\a2200313\i\4500
=001  on1465559906
=003  OCoLC
=005  20250911193514.0
=008  250501s2025\\\\mounnn\\\\\\\\\\\\oneng\d
=020  \\$a9780323930673
=035  \\$a(OCoLC)1465559906
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dUAB$dOCLCF
=050  \4$aR123$b.S67 2025
=060  \4$aW 15
=082  04$a610.1/4$223
=100  1\$aSorensen, Beth,$eauthor.
=245  10$aMedical terminology flash cards /$cBeth Sorensen.
=250  \\$aFifth edition.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=300  \\$a350 flash cards :$bcolor illustrations ;$c10 x 14 cm, in box 12 x 16 x 10 cm
=336  \\$astill image$bsti$2rdacontent
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$acard$bno$2rdacarrier
=650  \0$aMedicine$xTerminology$vStudy guides.
=650  \2$aTerminology as Topic.
=650  \7$aMedicine$xTerminology$2fast
=655  \2$aProblems and Exercises.
=994  \\$aZ0$bWSN

=LDR  01444cam\a2200421\i\4500
=001  on1409654719
=003  OCoLC
=005  20251027170343.0
=008  240215s2024\\\\moua\\\\\b\\\\001\0\eng\\
=010  \\$a  2023013272
=020  \\$a9780323939546$q(paperback)
=020  \\$z9780323937269$q(ebook)
=035  \\$a(OCoLC)1409654719
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRM301.12$b.B43 2024
=060  00$a2024 F-707
=060  10$aQV 39
=082  00$a615/.1$223
=245  00$aBedside drug guide for nurses 2025 /$cedited by Philippa Mercer.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2024]
=300  \\$axxxvi, 1476 pages :$billustrations ;$c21 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aDrugs$vHandbooks, manuals, etc.
=650  \0$aNursing$vHandbooks, manuals, etc.
=650  12$aPharmaceutical Preparations$xadministration & dosage.
=650  22$aDrug Therapy$xnursing.
=650  \7$aDrugs$2fast
=650  \7$aNursing$2fast
=655  \2$aHandbook.
=655  \2$aNurses Instruction.
=655  \7$aHandbooks and manuals$2fast
=700  1\$aMercer, Philippa,$eeditor.
=776  08$iOnline version:$aBedside drug guide for nurses 2025.$bOnline.$dSt. Louis : Lindqvist Nursing, [2024]$z9780323937269
=994  \\$aZ0$bWSN

=LDR  01660cam\a2200481Ii\4500
=001  on1465936133
=003  OCoLC
=005  20250712153818.0
=008  250510s2025\\\\moua\\\\\b\\\\001\0\eng\d
=020  \\$a9780323939232$qpaperback
=020  \\$a0323939236$qpaperback
=020  \\$a9780323937634$qelectronic book
=029  1\$aAU@$b000076705291
=029  1\$aUKMGB$b020802541
=035  \\$a(OCoLC)1465936133
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dIND$dOCLCF
=050  \4$aRM301.12$b.B43 2025
=060  \4$aQV 39$bB43 2025
=072  \7$aMED$x058000$2bisacsh
=082  04$a615/.1$223
=245  00$aBedside drug guide for nurses 2026 /$cedited by Philippa Mercer.
=264  \1$aSt. Louis, Missouri :$bLindqvist Nursing,$c[2025]
=264  \4$c©2025
=300  \\$axxxvi, 1520 pages :$billustrations ;$c21 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aDrugs$vHandbooks, manuals, etc.
=650  \0$aNursing$vHandbooks, manuals, etc.
=650  \2$aPharmaceutical Preparations$xadministration & dosage.
=650  \2$aDrug Therapy$xnursing.
=650  \7$aMEDICAL / Nursing / General.$2bisacsh
=650  \7$aDrugs$2fast
=650  \7$aNursing$2fast
=655  \2$aHandbook.
=655  \2$aNurses Instruction.
=655  \7$aHandbooks and manuals$2fast
=700  1\$aMercer, Philippa,$eeditor.
=856  42$3Publisher description$uhttps://www.lindqvistnursing.com/catalog/9780323939232
=938  \\$aYBP Library Services$bYANK$n308845943
=938  \\$aBrodart$bBROD$n131028737
=994  \\$aZ0$bWSN

=LDR  01161cam\a2200337\i\4500
=001  on1483871079
=003  OCoLC
=005  20250823092941.0
=008  250106s2025\\\\enka\\\\\b\\\\001\0\eng\c
=020  \\$a9781394219353$qpaperback
=029  1\$aAU@$b000078989347
=035  \\$a(OCoLC)1483871079
=040  \\$aUKMGB$beng$erda$cUKMGB$dOCLCO$dOCLCF
=050  \4$aRC683.5.E5$bL56 2025
=082  04$a616.1/207547$223
=100  1\$aLindgren, Astrid M.,$eauthor.
=245  10$aReading the 12-lead ECG /$cAstrid M. Lindgren.
=250  \\$aSecond edition.
=264  \1$aLondon :$bCarrow Health Press UK,$c[2025]
=300  \\$axii, 306 pages :$billustrations ;$c26 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aStep-by-step method for interpreting the 12-lead electrocardiogram, with 140 practice tracings.
=650  \0$aElectrocardiography.
=650  \0$aHeart$xDiseases$xDiagnosis.
=650  \6$aSoins infirmiers.
=650  \7$aElectrocardiography$2fast
=650  \7$aHeart$xDiseases$xDiagnosis$2fast
=994  \\$aZ0$bWSN

=LDR  01573cam\a2200421\i\4500
=001  on1504807218
=003  OCoLC
=005  20251105181312.0
=008  250414s2025\\\\paua\\\\\b\\\\001\0\eng\\
=010  \\$a  2025005758
=020  \\$a9798892315920$q(paperback)
=020  \\$z9798892315951$q(ebook)
=035  \\$a(OCoLC)1504807218
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO$dOCLCF$dYDX
=042  \\$apcc
=050  00$aRC683.5.E5$bL56 2025
=060  00$a2025 D-215
=060  10$aWG 140
=082  00$a616.1/207547$223
=100  1\$aLindgren, Astrid M.,$eauthor.
=245  10$aReading the 12-lead ECG /$cAstrid M. Lindgren.
=250  \\$aSecond edition.
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2025]
=300  \\$axii, 318 pages :$billustrations ;$c26 cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=520  \\$aStep-by-step method for interpreting the 12-lead electrocardiogram, with 140 practice tracings.
=650  \0$aElectrocardiography.
=650  \0$aHeart$xDiseases$xDiagnosis.
=650  12$aElectrocardiography$xmethods.
=650  22$aCardiovascular Diseases$xdiagnosis.
=650  \7$aElectrocardiography$2fast
=650  \7$aHeart$xDiseases$xDiagnosis$2fast
=776  08$iOnline version:$aLindgren, Astrid M.$tReading the 12-lead ECG.$dPhiladelphia : Carrow Health Press, [2025]$z9798892315951
=856  41$3Table of contents$uhttps://www.carrowhealthpress.com/toc/9798892315920.pdf
=994  \\$aZ0$bWSN

=LDR  01714cgm\a2200421Ii\4500
=001  on1433442824
=003  OCoLC
=005  20250902112635.0
=006  m\\\\\o\\c\\\\\\\\
=007  cr\cna---unuuu
=007  vz\czazuu
=008  240223s2024\\\\pau052\\\\\\\\o\\\vleng\d
=020  \\$a9798892313254$qelectronic book
=020  \\$z9798892316576$qDVD
=035  \\$a(OCoLC)1433442824
=040  \\$aEBLCP$beng$erda$epn$cEBLCP$dOCLCO$dOCLCF
=050  \4$aRT48
=060  \4$aWY 100.4
=082  04$a616.07/5$223
=245  00$aHead-to-toe assessment of the adult /$cproduced by Bellweather Clinical Media.
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2024]
=300  \\$a1 online resource (1 video file (52 min)) :$bsound, color
=336  \\$atwo-dimensional moving image$btdi$2rdacontent
=337  \\$acomputer$bc$2rdamedia
=338  \\$aonline resource$bcr$2rdacarrier
=520  \\$aDemonstrates a complete head-to-toe nursing assessment of an adult patient in real time, then repeats it with narration and close-ups.
=588  0\$aOnline resource; title from digital title page (viewed on June 5, 2024).
=650  \0$aNursing assessment.
=650  \0$aPhysical diagnosis.
=650  \2$aNursing Assessment$xmethods.
=650  \2$aPhysical Examination$xmethods.
=650  \7$aNursing assessment$2fast
=650  \7$aPhysical diagnosis$2fast
=655  \4$aStreaming videos.
=710  2\$aBellweather Clinical Media,$eproduction company.
=776  08$iDVD version:$aHead-to-toe assessment of the adult.$z9798892316576$w(OCoLC)1422547777
=856  40$3ProQuest Ebook Central$uhttps://ezproxy.library.example.edu/login?url=https://ebooks.carrowhealthpress.com/title/9798892313254
=994  \\$aZ0$bWSN

=LDR  01305cgm\a2200361Ii\4500
=001  on1422547777
=003  OCoLC
=005  20251021170702.0
=007  vd\cvaizs
=008  240710s2024\\\\pau052\\\\\\\\\\\\vleng\d
=020  \\$a9798892316576
=035  \\$a(OCoLC)1422547777
=040  \\$aYDX$beng$erda$cYDX$dBDX$dOCLCO$dIND$dOCLCF
=050  \4$aRT48$b.H43 2024
=060  \4$aWY 100.4$bH43 2024
=082  04$a616.07/5$223
=245  00$aHead-to-toe assessment of the adult /$cproduced by Bellweather Clinical Media.
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2024]
=300  \\$a1 videodisc (52 min) :$bsound, color ;$c12 cm
=336  \\$atwo-dimensional moving image$btdi$2rdacontent
=337  \\$avideo$bv$2rdamedia
=338  \\$avideodisc$bvd$2rdacarrier
=520  \\$aDemonstrates a complete head-to-toe nursing assessment of an adult patient in real time, then repeats it with narration and close-ups.
=538  \\$aDVD.
=546  \\$aClosed-captioned in English.
=650  \0$aNursing assessment.
=650  \0$aPhysical diagnosis.
=650  \2$aNursing Assessment$xmethods.
=650  \2$aPhysical Examination$xmethods.
=650  \7$aNursing assessment$2fast
=650  \7$aPhysical diagnosis$2fast
=710  2\$aBellweather Clinical Media,$eproduction company.
=994  \\$aZ0$bWSN

=LDR  01358nam\a22004098i\4500
=001  on1534759331
=003  OCoLC
=005  20250923091824.0
=008  250317s2025\\\\pau\\\\\\b\\\\001\0\eng\\
=010  \\$a  2025030555
=020  \\$a9798892313261$q(paperback)
=020  \\$z9798892313728$q(ebook)
=035  \\$a(OCoLC)1534759331
=040  \\$aDNLM/DLC$beng$erda$cDLC$dOCLCO
=042  \\$apcc
=050  00$aRD93.95$b.B37 2025
=060  00$a2025 C-182
=060  10$aWY 161
=082  00$a617.1/0231$223
=100  1\$aBaptiste, Renée,$eauthor.
=245  10$aWound, ostomy, and continence care :$ba clinical companion /$cRenée Baptiste.
=250  \\$aFirst edition.
=263  \\$a2509
=264  \1$aPhiladelphia, PA :$bCarrow Health Press,$c[2025]
=300  \\$apages cm
=336  \\$atext$btxt$2rdacontent
=337  \\$aunmediated$bn$2rdamedia
=338  \\$avolume$bnc$2rdacarrier
=504  \\$aIncludes bibliographical references and index.
=650  \0$aWounds and injuries$xNursing.
=650  \0$aOstomy$xNursing.
=650  \0$aPressure ulcers$xPrevention.
=650  12$aWounds and Injuries$xnursing.
=650  22$aOstomy$xnursing.

… (the rest is in the original file)
```

## receiving\_list\_2026-01.xlsx

[Open the file](inputs/receiving_list_2026-01.xlsx) · Excel workbook, 13 KB

**Sheet: Jan 2026 receipts**

| Whetstone College Library: receiving list, January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per barcoded piece. Keyed from title page, t.p. verso and cover with the piece in hand. S. Snyder, 1/8/26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HLM = Harrow &amp; Lyle Medical Booksellers, invoices HL-70482 (rec'd 1/6) and HL-70519 (rec'd 1/8). GIFT = donation, no invoice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Rec'd | Source | PO no. | Barcode | Title | Author / editor | Ed. | Publisher | Year | Paging | Ill. | Cm | ISBN on piece | Format | Copy |
| 1 | 2026-01-06 | HLM | WC-26-0117 | 31842004182612 | Adult medical-surgical nursing: concepts for clinical judgment | Dreyer, Marianne K.; Pell, Josephine R. | 4th | Lindqvist Nursing | 2025 | xxxiv, 1842 p. | col. ill. | 28 | 9780323939607 | Book | 1 |
| 2 | 2026-01-06 | HLM | WC-26-0117 | 31842004182620 | Adult medical-surgical nursing: concepts for clinical judgment | Dreyer, Marianne K.; Pell, Josephine R. | 4th | Lindqvist Nursing | 2025 | xxxiv, 1842 p. | col. ill. | 28 | 9780323939607 | Book | 2 |
| 3 | 2026-01-06 | HLM | WC-26-0117 | 31842004182638 | Adult medical-surgical nursing: concepts for clinical judgment | Dreyer, Marianne K.; Pell, Josephine R. | 4th | Lindqvist Nursing | 2025 | xxxiv, 1842 p. | col. ill. | 28 | 9780323939607 | Book | 3 |
| 4 | 2026-01-06 | HLM | WC-26-0117 | 31842004182646 | Pathophysiology: mechanisms of disease for health professionals | Hargrove, Leonard; Amis, Beatrice | 7th | Kestrel Medical Publishing | 2025 | xxx, 1264 p. | col. ill. | 28 | 9780826182913 | Book | 1 |
| 5 | 2026-01-06 | HLM | WC-26-0117 | 31842004182661 | Pharmacology for nursing practice | Delacroix, Simone; Yee, Martin H. | 8th | Lindqvist Nursing | 2025 | xxviii, 1176 p. | col. ill. | 28 | 9780323933100 | Book | 1 |
| 6 | 2026-01-06 | HLM | WC-26-0117 | 31842004182679 | Pharmacology for nursing practice | Delacroix, Simone; Yee, Martin H. | 8th | Lindqvist Nursing | 2025 | xxviii, 1176 p. | col. ill. | 28 | 9780323933100 | Book | 2 |
| 7 | 2026-01-06 | HLM | WC-26-0117 | 31842004182687 | Maternal and newborn nursing: safe care across settings | Osei, Abena T. | 1st | Brantley &amp; Shaw | 2025 | xviii, 742 p. | col. ill. | 28 | 9781284497403 | Book | 1 |
| 8 | 2026-01-06 | HLM | WC-26-0117 | 31842004182695 | NCLEX-RN review: 3,200 questions with rationales | Castellano, Nina | 12th | Lindqvist Nursing | 2025 | xiv, 902 p. | ill. | 28 | 9780323931878 | Book | 1 |
| 9 | 2026-01-06 | HLM | WC-26-0117 | 31842004182703 | NCLEX-RN review: 3,200 questions with rationales | Castellano, Nina | 12th | Lindqvist Nursing | 2025 | xiv, 902 p. | ill. | 28 | 9780323931878 | Book | 2 |
| 10 | 2026-01-06 | HLM | WC-26-0117 | 31842004182711 | NCLEX-RN review: 3,200 questions with rationales | Castellano, Nina | 12th | Lindqvist Nursing | 2025 | xiv, 902 p. | ill. | 28 | 9780323931878 | Book | 3 |
| 11 | 2026-01-06 | HLM | WC-26-0117 | 31842004182729 | Dosage calculations: a practice workbook | Rourke, Timothy | 9th | Tidewell Academic | 2025 | viii, 344 p. | ill. | 28 | 9781975225346 | Book | 1 |
| 12 | 2026-01-06 | HLM | WC-26-0117 | 31842004182737 | Dosage calculations: a practice workbook | Rourke, Timothy | 9th | Tidewell Academic | 2025 | viii, 344 p. | ill. | 28 | 9781975225346 | Book | 2 |
| 13 | 2026-01-06 | HLM | WC-26-0117 | 31842004182745 | Pediatric nursing care: a family-centered approach | Halloran, Denise | 2nd | Carrow Health Press | 2025 | xxvi, 986 p. | col. ill. | 28 | 9798892319256 | Book | 1 |
| 14 | 2026-01-06 | HLM | WC-26-0117 | 31842004182752 | Pediatric nursing care: a family-centered approach | Halloran, Denise | 2nd | Carrow Health Press | 2025 | xxvi, 986 p. | col. ill. | 28 | 9798892319256 | Book | 2 |
| 15 | 2026-01-06 | HLM | WC-26-0117 | 31842004182760 | Nursing leadership and management: leading teams in complex systems | Boateng, Kwame O. | 2nd | Carrow Health Press | 2026 | xxiv, 556 p. | ill. | 26 | 9798892316491 | Book | 1 |
| 16 | 2026-01-06 | HLM | WC-26-0117 | 31842004182778 | Fundamentals of respiratory therapy | Jankowski, Adam; Torre, Melissa | 4th | Kestrel Medical Publishing | 2025 | xxiv, 1096 p. | col. ill. | 28 | 9780826189059 | Book | 1 |
| 17 | 2026-01-06 | HLM | WC-26-0117 | 31842004182786 | Nursing informatics and the connected patient | Raghavan, Meera | 1st | Tidewell Academic | 2025 | xix, 448 p. | ill. | 26 | 9781975227203 | Book | 1 |
| 18 | 2026-01-06 | HLM | WC-26-0117 | 31842004182794 | Pocket guide to psychiatric-mental health nursing | Varga, Ilona | 6th | Lindqvist Nursing | 2025 | xii, 418 p. | ill. | 19 | 9780323934404 | Book | 1 |
| 19 | 2026-01-06 | HLM | WC-26-0117 | 31842004182802 | Pocket guide to psychiatric-mental health nursing | Varga, Ilona | 6th | Lindqvist Nursing | 2025 | xii, 418 p. | ill. | 19 | 9780323934404 | Book | 2 |
| 20 | 2026-01-06 | HLM | WC-26-0117 | 31842004182810 | Elementary statistics without fear: a first course for health majors | Morrow, Delia | 2nd | Northmark University Press | 2025 | xiii, 410 p. | ill. | 26 | 9781517913021 | Book | 1 |
| 21 | 2026-01-06 | HLM | WC-26-0117 | 31842004182828 | Medical terminology flash cards | Sorensen, Beth | 5th | Lindqvist Nursing | 2025 |   |   |   | 9780323930673 | Flash cards | 1 |
| 22 | 2026-01-06 | HLM | WC-26-0117 | 31842004182836 | Medical terminology flash cards | Sorensen, Beth | 5th | Lindqvist Nursing | 2025 |   |   |   | 9780323930673 | Flash cards | 2 |
| 23 | 2026-01-06 | HLM | WC-26-0117 | 31842004182844 | Bedside drug guide for nurses 2026 | Mercer, Philippa (ed.) |   | Lindqvist Nursing | 2025 | xxxvi, 1520 p. | ill. | 21 | 9780323939232 | Book | 1 |
| 24 | 2026-01-06 | HLM | WC-26-0117 | 31842004182851 | Bedside drug guide for nurses 2026 | Mercer, Philippa (ed.) |   | Lindqvist Nursing | 2025 | xxxvi, 1520 p. | ill. | 21 | 9780323939232 | Book | 2 |
| 25 | 2026-01-06 | HLM | WC-26-0117 | 31842004182869 | Reading the 12-lead ECG | Lindgren, Astrid M. | 2nd | Carrow Health Press | 2025 | xii, 318 p. | ill. | 26 | 9798892315920 | Book | 1 |
| 26 | 2026-01-06 | HLM | WC-26-0117 | 31842004182877 | Reading the 12-lead ECG | Lindgren, Astrid M. | 2nd | Carrow Health Press | 2025 | xii, 318 p. | ill. | 26 | 9798892315920 | Book | 2 |
| 27 | 2026-01-06 | HLM | WC-26-0117 | 31842004182885 | Head-to-toe assessment of the adult | Bellweather Clinical Media (producer) |   | Carrow Health Press | 2024 |   |   |   | 9798892316576 | DVD | 1 |
| 28 | 2026-01-08 | HLM | WC-26-0121 | 31842004182893 | Wound, ostomy, and continence care: a clinical companion | Baptiste, Renée | 1st | Carrow Health Press | 2025 | xiv, 472 p. | col. ill. | 23 | 9798892313261 | Book | 1 |
| 29 | 2026-01-08 | HLM | WC-26-0121 | 31842004182919 | Ethics at the bedside: moral reasoning for nurses | Marchetti, Paul |   | Northmark University Press | 2024 | xiv, 296 p. |   | 23 | 9781517917319 | Book | 1 |
| 30 | 2026-01-08 | HLM | WC-26-0121 | 31842004182927 | Transcultural nursing: listening, learning, adapting | Yamada, Keiko | 3rd | Brantley &amp; Shaw | 2025 | xvi, 534 p. | ill. | 26 | 9781284490879 | Book | 1 |
| 31 | 2026-01-08 | HLM | WC-26-0121 | 31842004182935 | Comprehensive critical care nursing | Ruiz, Adela M.; Stanhope, Garrett (eds.) | 3rd | Kestrel Medical Publishing | 2025 | xlii, 2216 p. in 2 v. | col. ill. | 29 | 9780826181374 | Book | 1 |
| 32 | 2026-01-08 | HLM | WC-26-0121 | 31842004182943 | Comprehensive critical care nursing | Ruiz, Adela M.; Stanhope, Garrett (eds.) | 3rd | Kestrel Medical Publishing | 2025 | xlii, 2216 p. in 2 v. | col. ill. | 29 | 9780826181374 | Book | 1 |
| 33 | 2026-01-08 | HLM | WC-26-0121 | 31842004182950 | Gerontological nursing: function, frailty, and dignity | Winslow, Patrice A. | 3rd | Brantley &amp; Shaw | 2025 | xx, 604 p. | ill. | 26 | 9781284496819 | Book | 1 |
| 34 | 2026-01-08 | HLM | WC-26-0121 | 31842004182968 | Laboratory and diagnostic tests: a nursing reference | Fenwick, Carol J. | 11th | Tidewell Academic | 2025 | xxxii, 1408 p. | ill. | 24 | 9781975227531 | Book | 1 |
| 35 | 2026-01-08 | HLM | WC-26-0121 | 31842004182976 | Telehealth nursing: triage, coaching, and care at a distance | Ibarra, Sofia | 1st | Brantley &amp; Shaw | 2025 | xii, 304 p. | ill. | 23 | 9781284497441 | Book | 1 |
| 36 | 2026-01-08 | HLM | WC-26-0121 | 31842004182984 | Research methods in nursing and health | Gustafson, Erik | 6th | Northmark University Press | 2025 | xxiii, 578 p. | ill. | 26 | 9781517913304 | Book | 1 |
| 37 | 2026-01-08 | HLM | WC-26-0121 | 31842004182992 | Simulation in nursing education: designing, running, and debriefing scenarios | Tremaine, Judith |   | Kestrel Medical Publishing | 2024 | xv, 322 p. | ill. | 26 | 9780826188403 | Book | 1 |
| 38 | 2026-01-08 | HLM | WC-26-0121 | 31842004183008 | Public health nursing: populations, policy, and practice | Núñez, Graciela; Holm, Peter J. | 5th | Kestrel Medical Publishing | 2025 | xxii, 688 p. | ill. | 26 | 9780826186386 | Book | 1 |
| 39 | 2026-01-08 | HLM | WC-26-0121 | 31842004183016 | Fluids and electrolytes made clear | Petrakis, Elena | 3rd | Tidewell Academic | 2024 | x, 262 p. | col. ill. | 24 | 9781975228576 | Book | 1 |
| 40 | 2026-01-08 | HLM | WC-26-0121 | 31842004183024 | Evidence-based practice for nurses: from question to bedside | Tolliver, Ruth Ann | 5th | Brantley &amp; Shaw | 2025 | xvi, 512 p. | ill. | 25 | 9781284495348 | Book | 1 |
| 41 | 2026-01-08 | HLM | WC-26-0121 | 31842004183040 | When teams go quiet: speaking up and being heard at work | Ellery, Joan |   | Kestrel Medical Publishing | 2025 | x, 248 p. |   | 24 | 9780826185730 | Book | 1 |
| 42 | 2026-01-08 | HLM | WC-26-0121 | 31842004183057 | Nutrition and diet therapy in nursing care | Ferreira, Lucia | 10th | Brantley &amp; Shaw | 2025 | xxi, 630 p. | col. ill. | 28 | 9781284492637 | Book | 1 |
| 43 | 2026-01-08 | HLM | WC-26-0121 | 31842004183065 | The palliative care nurse's companion | Sutter, Helene; Dabney, Marcus (eds.) | 2nd | Northmark University Press | 2025 | xvii, 436 p. | ill. | 24 | 9781517913977 | Book | 1 |
| 44 | 2026-01-08 | HLM | WC-26-0121 | 31842004183073 | Infusion therapy for nurses: lines, pumps, and patient safety | Keller, Dorothea | 2nd | Carrow Health Press | 2025 | xvi, 288 p. | ill. | 24 | 9798892312554 | Book | 1 |
| 45 | 2026-01-08 | HLM | WC-26-0121 | 31842004183081 | Atlas of human anatomy for coloring and review | Kowalczyk, Tomasz | 2nd | Northmark University Press | 2024 | vii, 388 p. | ill. | 28 | 9781517911362 | Book | 1 |
| 46 | 2026-01-08 | HLM | WC-26-0121 | 31842004183099 | Operating room nursing: a first-year handbook | Duquette, Claire | 2nd | Tidewell Academic | 2025 | xii, 366 p. | ill. | 23 | 9781975223922 | Book | 1 |
| 47 | 2026-01-07 | GIFT |   | 31842004183107 | The college writer's sourcebook | Albright, Susan; Dunn, Corey | 4th | Tidewell Academic | 2024 | xxvi, 664 p. | ill. | 22 | 9781975229290 | Book | 1 |
| 48 | 2026-01-07 | GIFT |   | 31842004183115 | Caps and lamps: Whetstone nurses, 1926-2001 | Tilden, Margaret |   | Whetstone Alumni Association | 2025 | iv, 188 p. | ill. | 28 |   | Book | 1 |

… (more columns in the original file)
