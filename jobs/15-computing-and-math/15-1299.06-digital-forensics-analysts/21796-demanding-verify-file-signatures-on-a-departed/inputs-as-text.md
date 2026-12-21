# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Agreed\_Protocol\_E003.pdf

[Open the file](inputs/Agreed_Protocol_E003.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
No. 26-0417-II  -  Agreed Protocol, Device E003  -  Page 1
IN THE CHANCERY COURT FOR DAVIDSON COUNTY, TENNESSEE
TWENTIETH JUDICIAL DISTRICT, PART II
TIN LANTERN MUSIC PUBLISHING, LLC,
    Plaintiff,
v.
PETER DOMINGUEZ,
    Defendant.
No. 26-0417-II
AGREED PROTOCOL FOR FILE TYPE REVIEW OF USB DEVICE E003
1. Device and examiner. The parties agree that Bellshire Advisory Group, PLLC (the "Examiner"),
retained by Plaintiff, will review the USB device labelled PD_WORK (the "Device") under this
protocol.
2. Scope. This phase covers the active files on the Device. Deleted entries, file slack and unallocated
space are reserved for a later phase and will not be examined now.
3. Working copy. The Examiner will work only from a copy exported from a verified image, and
will confirm before starting that the copy agrees with the hash values recorded at export.
4. Type review. For every active file the Examiner will determine the type of file it actually is, from
its contents and internal structure, and compare that with the type its name presents. The results will
be set out in a schedule with one line for each active file, giving the item number, path, the type
presented, the type found, the basis for the finding, and the result.
5. Concealed Files. "Concealed File" means an active file that is presented by its name or outward
form as one type of file but in fact holds, in whole or in part, content of another type, where that
condition is not the ordinary result of the way software or a device creates, saves, copies or exports
files. A file whose type cannot be determined will be reported as undetermined and will not be
counted as a Concealed File.
6. Encrypted material. The Examiner will not guess, recover, bypass or request a password or key in
this phase. Information that can be read without a password may be reported.
7. Comparison with the Register. The Examiner may compare the Device with the asset register
exported by Plaintiff on May 29, 2026 (the "Register"). Any statement that an item is the same as a
Register item will identify the asset number and version and give the basis for the statement. Where
no such basis exists the report will say so.
8. Communications with counsel. If it is apparent that a file is or contains a communication between
Defendant and his counsel, the Examiner will stop reading, will not describe the contents to either
side, and will list the file by item number, path, size and hash value only, with the note "withheld
under paragraph 8". Both counsel will receive the same entry. The type found and whether it is a

--- page 2 of 2 ---
No. 26-0417-II  -  Agreed Protocol, Device E003  -  Page 2
Concealed File may be stated.
9. Personal material. Personal files unrelated to Plaintiff will be listed under paragraph 4 and not
otherwise described.
10. Items found within files. Anything separated from a Concealed File will be kept by the Examiner
with its hash value recorded, and will be produced to both counsel together when they agree in
writing.
11. No waiver. Nothing done under this protocol waives any privilege or concedes ownership of any
file, or the identity of any person who created, named or altered it.
Agreed this 4th day of June, 2026.
/s/ Rebecca Green
Rebecca Green
Woodland & Fifth Law, PLLC
Counsel for Plaintiff
/s/ Winona Herrera
Winona Herrera
Herrera Law Office
Counsel for Defendant
```

## E003\_acquisition\_log.txt

[Open the file](inputs/E003_acquisition_log.txt) · text, 2 KB

```
Bellshire Advisory Group, PLLC - Forensics & Dispute Services
Evidence acquisition log
--------------------------------------------------------------
Matter no.:            BAG-26-0611
Matter:                Tin Lantern Music Publishing, LLC v. Dominguez
                       Davidson County Chancery Court, No. 26-0417-II
Evidence no.:          E003
Acquired by:           Ruth Simpson
Device:                SanDisk Cruzer Blade, 16 GB, USB 2.0
Serial (label):        BM2005 2618 7B
Write blocker:         Tableau T8u

Source type:           Physical
Bytes per sector:      512
Sector count:          30,031,872
File system:           exFAT, volume label PD_WORK
Acquisition started:   Tue Jun 09 10:06:21 2026
Acquisition finished:  Tue Jun 09 10:19:48 2026
Image MD5:             a18d5387e268f0315935c1fe77777745    verified : match
Image SHA1:            594698449e3c15a3752036b4ffbde053955fa74c    verified : match
Bad sectors:           none

LOGICAL EXPORT (working copy for type review)
Active files:          218
Active bytes:          4,277,993
Times shown:           as recorded by exFAT, US Central
File:                  E003_logical_export.zip
MD5:                   fb868fdc7c6df667fd245f9c08e1408d
SHA-256:               8bad52703bdf6186ef0cdfdd2f08885a8e4b133f676ef46f8c6c1e83bfd6c404
Listing:               E003_file_listing.csv
Not exported:          deleted entries, file slack, unallocated space (image only)
Note:                  System Volume Information was empty on this device.

CUSTODY
04/06/2026  Found by Nicole Hanson in desk drawer, office formerly
            used by P. Dominguez (last day 04/03/2026). Envelope, not sealed.
04/06/2026  N. Hanson to Igor Olson, Tin Lantern IT. Kept in IT cabinet.
05/20/2026  I. Olson connected device to TLM-IT-02 to run a file checker.
            States no write blocker was used and that he "just ran the tool".
06/08/2026  I. Olson to Ruth Simpson, hand delivery, sealed bag 0038812.
06/09/2026  Imaged, resealed bag 0038813, evidence locker 4.
06/15/2026  Logical export released to Joseph Porter.
```

## E003\_file\_listing.csv

[Open the file](inputs/E003_file_listing.csv) · CSV table, 44 KB

| Item | Filename | Full Path | Size (bytes) | Created | Modified | MD5 | SHA1 | Is Deleted |
|---|---|---|---|---|---|---|---|---|
| E003-0001 | .DS\_Store | PD\_WORK \[exFAT\]\\.DS\_Store | 6148 | 2025-06-03 09:42:34 | 2025-04-22 10:59:00 | 88c8ddc3a1a3046fde2f52a599851b28 | 02640ed0ea4ba8a0bf591e24e30ac2c74e5e668f | no |
| E003-0002 | catalog login.url | PD\_WORK \[exFAT\]\\catalog login.url | 71 | 2024-11-12 16:10:06 | 2024-10-23 09:16:06 | deddde65a5f07847b036c1f9ad24cffb | 46af0f06b5692c8061f7412acb8d0df3c81bd3ba | no |
| E003-0003 | New Text Document.txt | PD\_WORK \[exFAT\]\\New Text Document.txt | 0 | 2025-06-03 09:42:28 | 2025-04-29 10:00:52 | d41d8cd98f00b204e9800998ecf8427e | da39a3ee5e6b4b0d3255bfef95601890afd80709 | no |
| E003-0004 | contacts.vcf | PD\_WORK \[exFAT\]\\Backup\\contacts.vcf | 331 | 2026-03-27 21:56:18 | 2025-10-28 20:20:54 | d10d8ffd8f2af1c39911bea9e6cac1bb | f0e01c047d04ae9774ec778d9026010f5c1e1163 | no |
| E003-0005 | gigs.ics | PD\_WORK \[exFAT\]\\Backup\\gigs.ics | 184 | 2025-10-20 17:24:14 | 2025-05-28 13:27:28 | dc87c9baa580ae0165e43423b0945f68 | 51e02d1634d9298967168a4813f9bd5a080263db | no |
| E003-0006 | lyrics index.bak | PD\_WORK \[exFAT\]\\Backup\\lyrics index.bak | 937 | 2025-10-20 17:24:10 | 2025-09-26 14:11:10 | 126b6b5d53d542d273f6dcd37ca6eb33 | 3a5c7cff4425d51a56dbb42f2e9a278f87b6000d | no |
| E003-0007 | old\_phone.bak | PD\_WORK \[exFAT\]\\Backup\\old\_phone.bak | 393216 | 2026-03-27 22:58:44 | 2026-03-27 23:02:10 | 657e28b59440d6a95e2c328748fd1713 | 0fc54646c74a291e5e8e73632627c515cd7d2e93 | no |
| E003-0008 | .DS\_Store | PD\_WORK \[exFAT\]\\Lead sheets\\.DS\_Store | 6148 | 2025-06-03 09:41:34 | 2025-05-29 08:18:18 | 26c71a2024d0b99f74e851141bd44048 | c709229d42d39f3189654836e11c324e9dba26c5 | no |
| E003-0009 | Buttermilk\_Sky.mxl | PD\_WORK \[exFAT\]\\Lead sheets\\Buttermilk\_Sky.mxl | 1810 | 2025-06-03 09:41:28 | 2025-03-15 11:01:46 | 2ab3ab7dbd5d76aa66059acfe6c95db5 | b37f5d99cb6250e5723b730d234617a5b39b1a26 | no |
| E003-0010 | Coffee\_Can\_Money.mxl | PD\_WORK \[exFAT\]\\Lead sheets\\Coffee\_Can\_Money.mxl | 1769 | 2025-06-03 09:41:28 | 2025-05-26 12:28:36 | a48505791db2641873c9f830cc849223 | f012c22ca92ca9573f7a4ce3e3890191572c36fb | no |
| E003-0011 | Dickerson Pike Moon - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Dickerson Pike Moon - chart.pdf | 1949 | 2024-11-12 16:08:08 | 2024-07-29 13:41:30 | a7ae3d1696c99e0728c541288d405681 | 78722dd37e0ddf52abf35b91aedae400a17bc8e1 | no |
| E003-0012 | Friday's Other Girl - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Friday's Other Girl - chart.pdf | 1952 | 2025-10-20 17:22:54 | 2025-06-20 14:25:16 | 6182f716ca427473b5a57ab703631b25 | f6ae3e2130645299479b02fa42b55e5d44254dba | no |
| E003-0013 | Gravel and Grace - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Gravel and Grace - chart.pdf | 1937 | 2024-11-12 16:08:14 | 2024-10-04 13:32:00 | 0313c63c75e9fd02180979996120b72d | b7011ad1ff9a5681eda3b9a3dee2e4556ebcc944 | no |
| E003-0014 | Kerosene Kind - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Kerosene Kind - chart.pdf | 1940 | 2024-11-12 16:08:18 | 2024-10-15 15:24:34 | 0ba5fb9b33aeca82245fbbacf9c87e6e | f199937f94bda52b1c1ce62fc65f980234ed3bd6 | no |
| E003-0015 | Leave the Radio On - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Leave the Radio On - chart.pdf | 1953 | 2025-10-20 17:22:56 | 2025-07-25 11:37:10 | 2f363b6863f9936ca7db32088d0c1da8 | 01ebfb9e24fb379c5a91f560b2053a681eedb651 | no |
| E003-0016 | Leave\_the\_Radio\_On.mxl | PD\_WORK \[exFAT\]\\Lead sheets\\Leave\_the\_Radio\_On.mxl | 1805 | 2025-06-03 09:41:28 | 2025-06-02 11:00:32 | 609bd13145241e5c7bda79a11f7c13de | a54f6a34a2a7e60672f493883c1f99225589b324 | no |
| E003-0017 | Old Flame New Match - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Old Flame New Match - chart.pdf | 1947 | 2025-06-03 09:41:22 | 2025-05-10 08:32:16 | 9149eb8ee1553a3c07702aceb77ded8d | dfd5a26b835378ba8e8b0ae9358eec60fad738e1 | no |
| E003-0018 | Porch Light Politics - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Porch Light Politics - chart.pdf | 1935 | 2025-06-03 09:41:22 | 2025-03-06 10:22:48 | d62e99d251865ecd6508da7305954f8a | 4f7d4c806d568fc36b10e593bf67e4eba63fe692 | no |
| E003-0019 | Rust on the Ring - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Rust on the Ring - chart.pdf | 1949 | 2024-11-12 16:08:22 | 2024-06-06 08:46:56 | e5cb7a74a6319993bc0b62543647fd9c | 9386c768e24d5fbfb32d2b991ca9ca7bb2a3701e | no |
| E003-0020 | Slow Train to Paducah - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Slow Train to Paducah - chart.pdf | 1956 | 2025-10-20 17:22:58 | 2025-10-08 09:36:52 | 837fde3a167aa7c16df765b827523ef0 | bc07cee3ad0f5e2d34d1eecc1c87a2a99ee8b530 | no |
| E003-0021 | The Quiet Kind of Gone - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\The Quiet Kind of Gone - chart.pdf | 1949 | 2024-11-12 16:08:10 | 2024-10-12 08:19:36 | 523fa7e1919a0803ba56e1af8dc5d448 | 42f1205acbed9c93b288123be1c832c14a6fae33 | no |
| E003-0022 | Tin Roof Hallelujah - chart.pdf | PD\_WORK \[exFAT\]\\Lead sheets\\Tin Roof Hallelujah - chart.pdf | 1950 | 2024-11-12 16:08:16 | 2024-06-14 15:29:44 | 7613164f714280666d5731194d001d01 | e2e59cbf6b1572c2cbb758dae73dceddaba1c613 | no |
| E003-0023 | \~WRL2043.tmp | PD\_WORK \[exFAT\]\\Lead sheets\\\~WRL2043.tmp | 65536 | 2026-03-27 22:14:06 | 2026-03-27 22:14:06 | d64a92feb5b67e7c34af5ea67c372352 | 22a3c545956ad4d865ad9c208fb0aa9e5ea37b6c | no |
| E003-0024 | Cut\_Grass\_and\_Gasoline.mid | PD\_WORK \[exFAT\]\\Lead sheets\\midi\\Cut\_Grass\_and\_Gasoline.mid | 1256 | 2024-11-12 16:08:36 | 2024-07-01 08:49:32 | c8fbb2e496f2c099c0a5e4ac39ce42c3 | cfad312291df60d736d53c0262f879a2efada3f7 | no |
| E003-0025 | Dickerson\_Pike\_Moon.mid | PD\_WORK \[exFAT\]\\Lead sheets\\midi\\Dickerson\_Pike\_Moon.mid | 1541 | 2024-11-12 16:08:30 | 2024-08-05 11:03:54 | 2c81920b7f9ed37987f0997e2aa0a3f0 | e7178806b713dfd83661eeb97be7ad45ab938f7c | no |
| E003-0026 | Fridays\_Other\_Girl.mid | PD\_WORK \[exFAT\]\\Lead sheets\\midi\\Fridays\_Other\_Girl.mid | 2243 | 2025-06-03 09:41:26 | 2025-04-05 10:51:40 | 84e38b339621b62fbd646d5c51e7a409 | c586776cf496d9d1a3697e1a631894f5cfe4b5ca | no |
| E003-0027 | Mamas\_Number.mid | PD\_WORK \[exFAT\]\\Lead sheets\\midi\\Mamas\_Number.mid | 1166 | 2025-06-03 09:41:26 | 2025-01-29 11:08:18 | 0e961fccc4993899fefba1d28efef66a | 3c86ba5f7d6bb20d789147f097e38cea66a0a2ab | no |
| E003-0028 | Wrong\_Side\_of\_Waylon.mid | PD\_WORK \[exFAT\]\\Lead sheets\\midi\\Wrong\_Side\_of\_Waylon.mid | 1938 | 2024-11-12 16:08:24 | 2024-10-14 12:12:16 | aef5393acf1fbe755fdd4979d739866a | f45a88cc6aafc9cc337303299516b41d28afb6ca | no |
| E003-0029 | Ain't Built for Leaving.txt | PD\_WORK \[exFAT\]\\Lyrics\\Ain't Built for Leaving.txt | 855 | 2025-10-20 17:23:32 | 2025-09-11 09:48:20 | 2b31f0e8734a052de42b1600ec3be628 | 54d2424da39fc29de791ad852b170731fc2e5dcb | no |
| E003-0030 | Friday's Other Girl.txt | PD\_WORK \[exFAT\]\\Lyrics\\Friday's Other Girl.txt | 887 | 2024-11-12 16:09:06 | 2024-09-17 08:00:32 | fbeaf46b0abcc01df3519fac43eaf264 | eaa28663bec588e193978f72aa60dd72818b98a8 | no |
| E003-0031 | Good Dirt.txt | PD\_WORK \[exFAT\]\\Lyrics\\Good Dirt.txt | 778 | 2025-10-20 17:23:30 | 2025-07-20 15:50:08 | e8f6a94f23130c8e029d5ff904f32e46 | 7bbafba72387110da2f5f9b8a40ec34b8258d391 | no |
| E003-0032 | Gravel and Grace.txt | PD\_WORK \[exFAT\]\\Lyrics\\Gravel and Grace.txt | 856 | 2024-11-12 16:09:00 | 2024-08-04 10:06:44 | 87a6c08e90c130394b0d4568073e5470 | 9f715d5f546d360042a2decb72e58cf8f62bb067 | no |
| E003-0033 | Leave the Radio On.txt | PD\_WORK \[exFAT\]\\Lyrics\\Leave the Radio On.txt | 883 | 2025-10-20 17:23:40 | 2025-06-11 13:40:28 | 94aeaa4180eb323b16c40001803575ab | 45f473c24d8049a53b8b21c8886ab1f7e25dafc8 | no |
| E003-0034 | Porch\_Light\_Politics\_lyric\_sheet.pdf | PD\_WORK \[exFAT\]\\Lyrics\\Porch\_Light\_Politics\_lyric\_sheet.pdf | 1934 | 2025-06-03 09:41:02 | 2025-04-02 09:47:00 | 714ce4d3da6a03746bac97228bd04fca | 035ffb775500f751b43fb884e9581dd4b3a0dbac | no |
| E003-0035 | Red Clay Rosary.txt | PD\_WORK \[exFAT\]\\Lyrics\\Red Clay Rosary.txt | 871 | 2025-06-03 09:42:14 | 2025-04-12 11:56:36 | 22800b781c79bcf00a4e5e099a7a9cb5 | 2163331050e978b696398fbf0eadab5a3d9716ee | no |
| E003-0036 | Rust on the Ring.txt | PD\_WORK \[exFAT\]\\Lyrics\\Rust on the Ring.txt | 863 | 2025-06-03 09:42:12 | 2025-01-22 09:23:58 | fd25a65d489879b9a4b51a730986633b | f0ef054ccad5caeb71563388f3031c4ea9d132b0 | no |
| E003-0037 | Slow Train to Paducah.txt | PD\_WORK \[exFAT\]\\Lyrics\\Slow Train to Paducah.txt | 855 | 2025-06-03 09:42:16 | 2025-04-13 08:45:22 | e167b9aa81613d1d20a67c4240e591c9 | 3a2fd9016703028e367a7a6fe3b7e5a7fcde62af | no |
| E003-0038 | Tin Roof Hallelujah.txt | PD\_WORK \[exFAT\]\\Lyrics\\Tin Roof Hallelujah.txt | 892 | 2025-10-20 17:23:34 | 2025-07-06 11:34:30 | 93d2a6066c3c8d312d648ccb146e3d73 | 966fecb9a04b49139993ed6e11af2d961c9ee74b | no |
| E003-0039 | bridge leftovers.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\bridge leftovers.txt | 395 | 2025-10-20 17:23:46 | 2025-06-13 12:16:26 | b36383151f0bc029732d55b754c69e0b | 0f85489966c44589f55d4b2d0559decb8a9cfcc7 | no |
| E003-0040 | co-write w Margaret.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\co-write w Margaret.txt | 1788 | 2025-10-20 17:23:24 | 2025-05-24 10:38:04 | 2c9430bcd50f4f00a1b61cafb1248a9a | 99bb69f16543319ae758a3b13a177b681924d883 | no |
| E003-0041 | dog song.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\dog song.txt | 399 | 2025-10-20 17:23:48 | 2025-08-11 13:17:16 | e01e32f0a025f8bf4ec0a7780577371b | fb9cda135e9867fad6c92b7d8d0cb12f3946a119 | no |
| E003-0042 | lines from the bus.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\lines from the bus.txt | 407 | 2025-10-20 17:23:54 | 2025-09-18 11:41:12 | e96f9d3bb039f08f2c255cf3ee222d78 | a33fa3b34b48d9533c4e97559cd88c798ad8690b | no |
| E003-0043 | porch light verse ideas.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\porch light verse ideas.txt | 47158 | 2026-03-27 22:47:20 | 2026-03-27 22:47:22 | aaf3d0b4e06151e33df457a719e00f70 | 3dfefaa6d7682cda62d3d2012cda0b57289de64d | no |
| E003-0044 | title list.txt | PD\_WORK \[exFAT\]\\Lyrics\\scraps\\title list.txt | 616 | 2025-10-20 17:23:26 | 2025-07-13 16:35:50 | 14ec490cb786beb5cbd301dcbc351dc7 | e588ffd0dc9d3612f6509378ee0071d812c34798 | no |
| E003-0045 | chili.txt | PD\_WORK \[exFAT\]\\Personal\\chili.txt | 59 | 2025-10-20 17:24:06 | 2025-09-23 17:17:08 | bd7444cb75409939ae3af73d6e7f623c | d036b22297d25b14c16944a9e7405e2c0e8de1bb | no |
| E003-0046 | IMG\_0516.jpg | PD\_WORK \[exFAT\]\\Personal\\IMG\_0516.jpg | 36695 | 2026-03-27 21:56:04 | 2026-02-01 14:06:00 | 40f8f9dbdba1649e63786786577fec60 | 8bc317771a22102ca629456c09e3223cbc73d123 | no |
| E003-0047 | IMG\_0517.jpg | PD\_WORK \[exFAT\]\\Personal\\IMG\_0517.jpg | 22993 | 2026-03-27 21:56:06 | 2026-02-01 14:07:00 | 79ce016d806502213bce13ce3ff52b8b | 02d032f6c9d16cffaba9edca9ef50647e8095f35 | no |
| E003-0048 | IMG\_0518.jpg | PD\_WORK \[exFAT\]\\Personal\\IMG\_0518.jpg | 1938 | 2026-03-27 21:52:22 | 2026-03-25 22:12:04 | 094ee93c1a57856fae153ee23fba3686 | e0c50dc98e714c20fea513b72461ea1f87409f3d | no |
| E003-0049 | IMG\_0519.jpg | PD\_WORK \[exFAT\]\\Personal\\IMG\_0519.jpg | 35830 | 2026-03-27 21:56:10 | 2026-02-01 14:09:00 | 01bae3b69a7ef269df11191254a38214 | 61b4911567a992271987caada645f0f5b5cca950 | no |
| E003-0050 | IMG\_0520.jpg | PD\_WORK \[exFAT\]\\Personal\\IMG\_0520.jpg | 31196 | 2026-03-27 21:56:14 | 2026-02-01 14:10:00 | 19160da2292b524a20dd24a171d84583 | 0da3240598517e016837ed674c8e5ba21a23629b | no |
| E003-0051 | lease 2025.pdf | PD\_WORK \[exFAT\]\\Personal\\lease 2025.pdf | 22150 | 2025-10-20 17:24:08 | 2025-05-24 09:19:10 | 45bfd541f2a44fab9f6a0b1ff5c68922 | 39aae0781abe80f7fa4c5582f8314e316d746b3b | no |
| E003-0052 | soccer schedule spring.pdf | PD\_WORK \[exFAT\]\\Personal\\soccer schedule spring.pdf | 1730 | 2026-03-27 21:56:02 | 2025-12-20 13:21:40 | c17f7c2e53d959b6cab0bc3cd11d8363 | a73d880f69ac0c91af83407932707ab9f2bd0c50 | no |
| E003-0053 | work history.docx | PD\_WORK \[exFAT\]\\Personal\\work history.docx | 34759 | 2026-03-27 21:56:16 | 2025-11-22 14:53:22 | 3f3087daa92843a4df4abad6f1f21346 | 16851423c27a9b491e08fe0ec4a212e97c4d16ff | no |
| E003-0054 | PXL\_20250913\_015102338.MP.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20250913\_015102338.MP.jpg | 25904 | 2026-03-27 21:55:20 | 2025-09-12 20:51:02 | 8af9a103061d07b6fa1ceab7c9f7675e | a82bf8b969ff66fcb244cc55918d31948e24e4b7 | no |
| E003-0055 | PXL\_20250913\_021844117.MP.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20250913\_021844117.MP.jpg | 28609 | 2026-03-27 21:55:22 | 2026-03-27 22:35:02 | 1e22740e200c42f7c1227ff2488423b0 | a70b514e4d94fdc3238de3bb0c5ad1b1700fa0f8 | no |
| E003-0056 | PXL\_20250913\_022931520.MP.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20250913\_022931520.MP.jpg | 47406 | 2026-03-27 21:55:24 | 2025-09-12 21:29:30 | fd5b8cd5736b922eb2a1489d94013489 | ee894445ba38cfb36b3ffe972e31d4adffeb22d0 | no |
| E003-0057 | PXL\_20250914\_190217904.MP.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20250914\_190217904.MP.jpg | 46794 | 2026-03-27 21:55:28 | 2025-09-14 14:02:16 | 55cb65fd5137cf99ec1baa80fb021e16 | 86d692dc77fd5d0e64bffdeb115576fc68c873f0 | no |
| E003-0058 | PXL\_20250920\_171455820.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20250920\_171455820.jpg | 40790 | 2026-03-27 21:55:42 | 2025-09-20 12:14:54 | 9cde58012219b44ae4778ca33334e98d | 0344483a6cff510a10bce802cb766fc9478e453d | no |
| E003-0059 | PXL\_20251004\_233015761.MP.jpg | PD\_WORK \[exFAT\]\\Photos\\Pixel\\PXL\_20251004\_233015761.MP.jpg | 54885 | 2026-03-27 21:55:30 | 2025-10-04 18:30:14 | d3745ed97f4a191bbc986f4f96b23bae | bbeace6f8d06dc47f412362d1090f57f15afbc99 | no |

… (159 more rows in the original file)

## E003\_logical\_export.zip

[Open the file](inputs/E003_logical_export.zip) · ZIP archive, 3.4 MB

```
E003/.DS_Store  (6,148 bytes)
E003/catalog login.url  (71 bytes)
E003/New Text Document.txt  (0 bytes)
E003/Backup/contacts.vcf  (331 bytes)
E003/Backup/gigs.ics  (184 bytes)
E003/Backup/lyrics index.bak  (937 bytes)
E003/Backup/old_phone.bak  (393,216 bytes)
E003/Lead sheets/.DS_Store  (6,148 bytes)
E003/Lead sheets/Buttermilk_Sky.mxl  (1,810 bytes)
E003/Lead sheets/Coffee_Can_Money.mxl  (1,769 bytes)
E003/Lead sheets/Dickerson Pike Moon - chart.pdf  (1,949 bytes)
E003/Lead sheets/Friday's Other Girl - chart.pdf  (1,952 bytes)
E003/Lead sheets/Gravel and Grace - chart.pdf  (1,937 bytes)
E003/Lead sheets/Kerosene Kind - chart.pdf  (1,940 bytes)
E003/Lead sheets/Leave the Radio On - chart.pdf  (1,953 bytes)
E003/Lead sheets/Leave_the_Radio_On.mxl  (1,805 bytes)
E003/Lead sheets/Old Flame New Match - chart.pdf  (1,947 bytes)
E003/Lead sheets/Porch Light Politics - chart.pdf  (1,935 bytes)
E003/Lead sheets/Rust on the Ring - chart.pdf  (1,949 bytes)
E003/Lead sheets/Slow Train to Paducah - chart.pdf  (1,956 bytes)
E003/Lead sheets/The Quiet Kind of Gone - chart.pdf  (1,949 bytes)
E003/Lead sheets/Tin Roof Hallelujah - chart.pdf  (1,950 bytes)
E003/Lead sheets/~WRL2043.tmp  (65,536 bytes)
E003/Lead sheets/midi/Cut_Grass_and_Gasoline.mid  (1,256 bytes)
E003/Lead sheets/midi/Dickerson_Pike_Moon.mid  (1,541 bytes)
E003/Lead sheets/midi/Fridays_Other_Girl.mid  (2,243 bytes)
E003/Lead sheets/midi/Mamas_Number.mid  (1,166 bytes)
E003/Lead sheets/midi/Wrong_Side_of_Waylon.mid  (1,938 bytes)
E003/Lyrics/Ain't Built for Leaving.txt  (855 bytes)
E003/Lyrics/Friday's Other Girl.txt  (887 bytes)
E003/Lyrics/Good Dirt.txt  (778 bytes)
E003/Lyrics/Gravel and Grace.txt  (856 bytes)
E003/Lyrics/Leave the Radio On.txt  (883 bytes)
E003/Lyrics/Porch_Light_Politics_lyric_sheet.pdf  (1,934 bytes)
E003/Lyrics/Red Clay Rosary.txt  (871 bytes)
E003/Lyrics/Rust on the Ring.txt  (863 bytes)
E003/Lyrics/Slow Train to Paducah.txt  (855 bytes)
E003/Lyrics/Tin Roof Hallelujah.txt  (892 bytes)
E003/Lyrics/scraps/bridge leftovers.txt  (395 bytes)
E003/Lyrics/scraps/co-write w Margaret.txt  (1,788 bytes)
E003/Lyrics/scraps/dog song.txt  (399 bytes)
E003/Lyrics/scraps/lines from the bus.txt  (407 bytes)
E003/Lyrics/scraps/porch light verse ideas.txt  (47,158 bytes)
E003/Lyrics/scraps/title list.txt  (616 bytes)
E003/Personal/chili.txt  (59 bytes)
E003/Personal/IMG_0516.jpg  (36,695 bytes)
E003/Personal/IMG_0517.jpg  (22,993 bytes)
E003/Personal/IMG_0518.jpg  (1,938 bytes)
E003/Personal/IMG_0519.jpg  (35,830 bytes)
E003/Personal/IMG_0520.jpg  (31,196 bytes)
E003/Personal/lease 2025.pdf  (22,150 bytes)
E003/Personal/soccer schedule spring.pdf  (1,730 bytes)
E003/Personal/work history.docx  (34,759 bytes)
E003/Photos/Pixel/PXL_20250913_015102338.MP.jpg  (25,904 bytes)
E003/Photos/Pixel/PXL_20250913_021844117.MP.jpg  (28,609 bytes)
E003/Photos/Pixel/PXL_20250913_022931520.MP.jpg  (47,406 bytes)
E003/Photos/Pixel/PXL_20250914_190217904.MP.jpg  (46,794 bytes)
E003/Photos/Pixel/PXL_20250920_171455820.jpg  (40,790 bytes)
E003/Photos/Pixel/PXL_20251004_233015761.MP.jpg  (54,885 bytes)
E003/Photos/Pixel/PXL_20251004_233140282.MP.jpg  (24,430 bytes)
E003/Photos/Pixel/PXL_20251018_012209645.MP.jpg  (40,487 bytes)
E003/Photos/Pixel/PXL_20251101_143322015.jpg  (38,317 bytes)
E003/Photos/Pixel/PXL_20251122_200911437.jpg  (40,913 bytes)
E003/Photos/Writers round Aug 2025/IMG_4460.jpg  (19,302 bytes)
E003/Photos/Writers round Aug 2025/IMG_4461.jpg  (20,681 bytes)
E003/Photos/Writers round Aug 2025/IMG_4462.jpg  (20,827 bytes)
E003/Photos/Writers round Aug 2025/IMG_4463.jpg  (20,690 bytes)
E003/Photos/Writers round Aug 2025/IMG_4464.jpg  (16,563 bytes)
E003/Photos/Writers round Aug 2025/IMG_4465.jpg  (39,914 bytes)
E003/Photos/Writers round Aug 2025/IMG_4466.jpg  (11,963 bytes)
E003/Photos/Writers round Aug 2025/IMG_4467.jpg  (17,830 bytes)
E003/Photos/Writers round Aug 2025/IMG_4468.jpg  (34,282 bytes)
E003/Photos/Writers round Aug 2025/IMG_4469.jpg  (18,047 bytes)
E003/Photos/Writers round Aug 2025/IMG_4470.jpg  (19,864 bytes)
E003/Photos/Writers round Aug 2025/IMG_4471.jpg  (22,288 bytes)
E003/Photos/Writers round Aug 2025/IMG_4472.jpg  (36,395 bytes)
E003/Photos/Writers round Aug 2025/IMG_4473.jpg  (32,053 bytes)
E003/Photos/Writers round Aug 2025/IMG_4474.jpg  (19,603 bytes)
E003/Photos/Writers round Aug 2025/IMG_4475.jpg  (21,189 bytes)
E003/Photos/Writers round Aug 2025/IMG_4476.jpg  (19,652 bytes)
E003/Photos/Writers round Aug 2025/IMG_4477.jpg  (18,642 bytes)
E003/Photos/Writers round Aug 2025/IMG_4478.jpg  (17,781 bytes)
E003/Photos/Writers round Aug 2025/IMG_4479.jpg  (32,090 bytes)
E003/Photos/Writers round Aug 2025/IMG_4480.jpg  (17,707 bytes)
E003/Photos/Writers round Aug 2025/MVI_4481.mov  (8,911 bytes)
E003/Photos/Writers round Aug 2025/MVI_4482.mov  (65,536 bytes)
E003/Photos/Writers round Aug 2025/MVI_4483.mov  (9,511 bytes)
E003/Photos/Writers round Aug 2025/Thumbs.db  (16,896 bytes)
E003/Photos/iPhone dump/._IMG_2214.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2215.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2216.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2218.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2219.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2221.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2222.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2225.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2226.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2228.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2229.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2230.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2232.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2233.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2235.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2236.jpg  (4,096 bytes)
E003/Photos/iPhone dump/._IMG_2240.jpg  (1,796 bytes)
E003/Photos/iPhone dump/.DS_Store  (6,148 bytes)
E003/Photos/iPhone dump/IMG_2214.jpg  (10,848 bytes)
E003/Photos/iPhone dump/IMG_2215.jpg  (9,649 bytes)
E003/Photos/iPhone dump/IMG_2216.jpg  (11,675 bytes)
E003/Photos/iPhone dump/IMG_2217.jpg  (13,716 bytes)
E003/Photos/iPhone dump/IMG_2218.jpg  (10,167 bytes)
E003/Photos/iPhone dump/IMG_2219.jpg  (9,263 bytes)
E003/Photos/iPhone dump/IMG_2220.jpg  (13,581 bytes)
E003/Photos/iPhone dump/IMG_2221.jpg  (8,751 bytes)
E003/Photos/iPhone dump/IMG_2222.jpg  (3,047 bytes)
E003/Photos/iPhone dump/IMG_2223.jpg  (3,378 bytes)
E003/Photos/iPhone dump/IMG_2224.jpg  (2,935 bytes)
E003/Photos/iPhone dump/IMG_2225.jpg  (11,014 bytes)
E003/Photos/iPhone dump/IMG_2226.jpg  (14,174 bytes)
E003/Photos/iPhone dump/IMG_2227.jpg  (10,439 bytes)
E003/Photos/iPhone dump/IMG_2228.jpg  (11,588 bytes)
E003/Photos/iPhone dump/IMG_2229.jpg  (2,978 bytes)
E003/Photos/iPhone dump/IMG_2230.jpg  (2,967 bytes)
E003/Photos/iPhone dump/IMG_2231.jpg  (34,933 bytes)
E003/Photos/iPhone dump/IMG_2232.jpg  (17,894 bytes)
E003/Photos/iPhone dump/IMG_2233.jpg  (18,307 bytes)
E003/Photos/iPhone dump/IMG_2234.jpg  (14,675 bytes)
E003/Photos/iPhone dump/IMG_2235.jpg  (19,034 bytes)
E003/Photos/iPhone dump/IMG_2236.jpg  (30,096 bytes)
E003/Photos/iPhone dump/IMG_2237.jpg  (28,496 bytes)
E003/Photos/iPhone dump/IMG_2240.jpg  (3,859 bytes)
E003/Pictures/Screenshots/Screenshot 2022-09-14 101522.png  (37,713 bytes)
E003/Pictures/Screenshots/Screenshot 2022-11-08 141907.png  (183,773 bytes)
E003/Pictures/Screenshots/Screenshot 2023-10-02 090741.png  (38,986 bytes)
E003/Pictures/Screenshots/Screenshot 2024-04-18 163310.png  (40,042 bytes)
E003/Pitches/Pitch_Contact_List_2026.xlsx  (7,473 bytes)
E003/Pitches/2024/Borrowed_Denim_rough.mp3  (27,216 bytes)
E003/Pitches/2024/Pitch log March.docx  (35,248 bytes)
E003/Pitches/2024/Pitch log October.docx  (35,270 bytes)
E003/Pitches/2024/winmail.dat  (163 bytes)
E003/Pitches/2024/Year in holds.pptx  (32,669 bytes)
E003/Pitches/2024/~WRL0005.tmp  (19,456 bytes)
E003/Pitches/2025/Fall pitch notes - sync.docx  (146,634 bytes)

… (the rest is in the original file)
```

## Igor\_typecheck\_results.csv

[Open the file](inputs/Igor_typecheck_results.csv) · CSV table, 5 KB

| TypeCheck Portable 3.4 (free edition) |   |   |   |   |   |
|---|---|---|---|---|---|
| Scan of E:\\ (PD\_WORK) | started 05/20/2026 11:42:07 AM | host TLM-IT-02 | user iolson |   |   |
| Files seen: 218 | Hidden/system names skipped: 30 | No rule for extension: 3 | MISMATCH: 53 |   |   |
| # | File | Extension | Expected | Header says | Result |
| 1 | E:\\Lead sheets\\Buttermilk\_Sky.mxl | .mxl | MusicXML | ZIP archive | MISMATCH |
| 2 | E:\\Lead sheets\\Coffee\_Can\_Money.mxl | .mxl | MusicXML | ZIP archive | MISMATCH |
| 3 | E:\\Lead sheets\\Leave\_the\_Radio\_On.mxl | .mxl | MusicXML | ZIP archive | MISMATCH |
| 4 | E:\\Lyrics\\scraps\\co-write w Margaret.txt | .txt | text | MP3 audio | MISMATCH |
| 5 | E:\\Lyrics\\scraps\\title list.txt | .txt | text | MP3 audio | MISMATCH |
| 6 | E:\\Personal\\IMG\_0518.jpg | .jpg | JPEG image | PDF document | MISMATCH |
| 7 | E:\\Photos\\Writers round Aug 2025\\MVI\_4481.mov | .mov | ISO base media (MP4/MOV/M4A) | unknown / data | MISMATCH |
| 8 | E:\\Photos\\Writers round Aug 2025\\MVI\_4482.mov | .mov | ISO base media (MP4/MOV/M4A) | ZIP archive | MISMATCH |
| 9 | E:\\Photos\\Writers round Aug 2025\\MVI\_4483.mov | .mov | ISO base media (MP4/MOV/M4A) | unknown / data | MISMATCH |
| 10 | E:\\Photos\\iPhone dump\\IMG\_2214.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 11 | E:\\Photos\\iPhone dump\\IMG\_2215.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 12 | E:\\Photos\\iPhone dump\\IMG\_2216.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 13 | E:\\Photos\\iPhone dump\\IMG\_2217.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 14 | E:\\Photos\\iPhone dump\\IMG\_2218.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 15 | E:\\Photos\\iPhone dump\\IMG\_2219.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 16 | E:\\Photos\\iPhone dump\\IMG\_2220.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 17 | E:\\Photos\\iPhone dump\\IMG\_2221.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 18 | E:\\Photos\\iPhone dump\\IMG\_2222.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 19 | E:\\Photos\\iPhone dump\\IMG\_2223.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 20 | E:\\Photos\\iPhone dump\\IMG\_2224.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 21 | E:\\Photos\\iPhone dump\\IMG\_2225.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 22 | E:\\Photos\\iPhone dump\\IMG\_2226.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 23 | E:\\Photos\\iPhone dump\\IMG\_2227.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 24 | E:\\Photos\\iPhone dump\\IMG\_2228.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 25 | E:\\Photos\\iPhone dump\\IMG\_2229.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 26 | E:\\Photos\\iPhone dump\\IMG\_2230.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 27 | E:\\Photos\\iPhone dump\\IMG\_2231.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 28 | E:\\Photos\\iPhone dump\\IMG\_2240.jpg | .jpg | JPEG image | ISO base media (MP4/MOV/M4A) | MISMATCH |
| 29 | E:\\Pitches\\mood board\\guitar ref.jpg | .jpg | JPEG image | PNG image | MISMATCH |
| 30 | E:\\Pitches\\mood board\\hook board.jpg | .jpg | JPEG image | PNG image | MISMATCH |
| 31 | E:\\Pitches\\mood board\\mood - diner neon.jpg | .jpg | JPEG image | RIFF audio/video (WAV/AVI) | MISMATCH |
| 32 | E:\\Pitches\\mood board\\mood - dirt road.jpg | .jpg | JPEG image | RIFF audio/video (WAV/AVI) | MISMATCH |
| 33 | E:\\Pitches\\mood board\\mood - kitchen table.jpg | .jpg | JPEG image | RIFF audio/video (WAV/AVI) | MISMATCH |
| 34 | E:\\Pitches\\mood board\\roundup flyer draft.jpg | .jpg | JPEG image | PNG image | MISMATCH |
| 35 | E:\\Pitches\\mood board\\stage plot idea.jpg | .jpg | JPEG image | PNG image | MISMATCH |
| 36 | E:\\Royalty stuff\\BMI notes.txt | .txt | text | Windows bitmap image | MISMATCH |
| 37 | E:\\Royalty stuff\\portal exports\\Statement\_2023Q1.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 38 | E:\\Royalty stuff\\portal exports\\Statement\_2023Q2.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 39 | E:\\Royalty stuff\\portal exports\\Statement\_2023Q3.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 40 | E:\\Royalty stuff\\portal exports\\Statement\_2023Q4.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 41 | E:\\Royalty stuff\\portal exports\\Statement\_2024Q1.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 42 | E:\\Royalty stuff\\portal exports\\Statement\_2024Q2.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 43 | E:\\Royalty stuff\\portal exports\\Statement\_2024Q3.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 44 | E:\\Royalty stuff\\portal exports\\Statement\_2024Q4.xls | .xls | Microsoft Office 97-2003 | HTML document | MISMATCH |
| 45 | E:\\Scans\\mix notes print capture.pdf | .pdf | PDF document | unknown / data | MISMATCH |
| 46 | E:\\Scans\\scan\_0017.pdf | .pdf | PDF document | unknown / data | MISMATCH |
| 47 | E:\\Split sheets\\conflicts to fix.txt | .txt | text | Windows bitmap image | MISMATCH |
| 48 | E:\\Split sheets\\Good Dirt split - from copier.pdf | .pdf | PDF document | unknown / data | MISMATCH |
| 49 | E:\\Writers\\Cole\\Borrowed Denim lyric.doc | .doc | Microsoft Office 97-2003 | Rich Text Format | MISMATCH |
| 50 | E:\\Writers\\Cole\\Buttermilk Sky lyric.doc | .doc | Microsoft Office 97-2003 | Rich Text Format | MISMATCH |
| 51 | E:\\Writers\\Cole\\Kerosene Kind lyric.doc | .doc | Microsoft Office 97-2003 | Rich Text Format | MISMATCH |
| 52 | E:\\Writers\\Cole\\Porch Light Politics lyric.doc | .doc | Microsoft Office 97-2003 | Rich Text Format | MISMATCH |
| 53 | E:\\Writers\\Cole\\Shelby Street lyric.doc | .doc | Microsoft Office 97-2003 | Rich Text Format | MISMATCH |

## TLM\_asset\_register\_2026-05-29.xlsx

[Open the file](inputs/TLM_asset_register_2026-05-29.xlsx) · Excel workbook, 45 KB

**Sheet: Asset register**

| Tin Lantern Music Publishing, LLC - asset register export |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exported 05/29/2026 09:12 by N. Hanson. All folders, all versions on file. |   |   |   |   |   |   |   |   |   |
| Asset ID | File name | Folder | Ver | Size (bytes) | CRC32 | MD5 | Access class | Checked in | Checked in by |
| TLA-03061 | Unreleased\_Cuts\_Pipeline.xlsx | A&amp;R/Pipeline | 5 | 41200 | AF713E62 | 43269f29c14abc962deb584f47bf91ea | Restricted | 02/04/2026 09:00 | Peter Dominguez |
| TLA-03061 | Unreleased\_Cuts\_Pipeline.xlsx | A&amp;R/Pipeline | 6 | 44871 | 402E562B | ef0f095bd8fd0144048f6e5becc2d1cd | Restricted | 03/02/2026 09:00 | Peter Dominguez |
| TLA-03061 | Unreleased\_Cuts\_Pipeline.xlsx | A&amp;R/Pipeline | 7 | 46505 | EA1FCDCE | 85f37219872767839d7ec3b9e1224969 | Restricted | 03/18/2026 16:50 | Peter Dominguez |
| TLA-03061 | Unreleased\_Cuts\_Pipeline.xlsx | A&amp;R/Pipeline | 8 | 47004 | 1C8B9FDF | 9cbcebd9e99d0d24602d96ebc1bace25 | Restricted | 04/14/2026 11:00 | Nicole Hanson |
| TLA-02985 | Pitch\_Contact\_List\_2026.xlsx | A&amp;R/Pitching | 4 | 7110 | 0B0749D8 | 9be3dbc383d23455c38d7044b36be12b | Internal | 01/09/2026 10:00 | Peter Dominguez |
| TLA-02985 | Pitch\_Contact\_List\_2026.xlsx | A&amp;R/Pitching | 5 | 7473 | 9B81E82E | 7ae6a6a777a1ad209c090f35a4896c70 | Internal | 02/03/2026 14:09 | Peter Dominguez |
| TLA-02126 | WT-0002 Front Pew Back Road worktape 4.m4a | A&amp;R/Worktapes | 1 | 1750186 | 07CB6800 | eafb3dcc3ae8858a3b9d95765deb9e30 | Restricted | 03/27/2025 12:55 | Nicole Hanson |
| TLA-01560 | WT-0003 Last Call Lullaby worktape 4.m4a | A&amp;R/Worktapes | 1 | 2029842 | F3A51BA3 | 17fe2a9323fd6c876149b849deba9b23 | Restricted | 07/19/2021 10:51 | Peter Dominguez |
| TLA-02633 | WT-0006 County Line Prayer worktape 1.m4a | A&amp;R/Worktapes | 1 | 703183 | B7F9228A | 2b3a57631156716283690ddfea713cf4 | Restricted | 06/12/2024 11:42 | Margaret Cole |
| TLA-03809 | WT-0006 Good Dirt worktape 1.m4a | A&amp;R/Worktapes | 1 | 702849 | 4B761DCA | b655e526d38068a73cea2ee01e420d49 | Restricted | 01/30/2026 10:39 | Arthur Kowalski |
| TLA-03809 | WT-0006 Good Dirt worktape 1.m4a | A&amp;R/Worktapes | 2 | 702597 | 737E7CDF | a1166af46f1a4b38dec3139a922a2a97 | Restricted | 04/26/2026 10:39 | Arthur Kowalski |
| TLA-03048 | WT-0015 Buttermilk Sky worktape 3.m4a | A&amp;R/Worktapes | 1 | 2850235 | C2D09ADB | 2ce4885828861502b47010607e6d1af5 | Restricted | 01/27/2022 14:00 | Peter Dominguez |
| TLA-03592 | WT-0023 Gravel and Grace worktape 1.m4a | A&amp;R/Worktapes | 1 | 2644783 | 85AF0A48 | f24e0c6983777638929d425b0e80672e | Restricted | 07/20/2021 15:55 | Arthur Kowalski |
| TLA-01702 | WT-0031 Wrong Side of Waylon worktape 1.m4a | A&amp;R/Worktapes | 1 | 2131339 | 0CBE3471 | f2630e2a904dadfb70787226037e8c76 | Restricted | 04/14/2023 09:54 | Peter Dominguez |
| TLA-02806 | WT-0038 Screen Door Summer worktape 1.m4a | A&amp;R/Worktapes | 1 | 492254 | C4BA67D9 | f555de86d01307e5979a39facfa0b34c | Restricted | 06/09/2019 15:15 | Peter Dominguez |
| TLA-01151 | WT-0038 Wrong Side of Waylon worktape 3.m4a | A&amp;R/Worktapes | 1 | 468482 | C9ACB6A8 | d87d43ef0c525e436b2e4d54f39b38e3 | Restricted | 03/20/2023 12:17 | Peter Dominguez |
| TLA-03556 | WT-0044 Front Pew Back Road worktape 3.m4a | A&amp;R/Worktapes | 1 | 2791731 | 0F93C9D9 | 5eaf9926dcfbd642736021300aabb682 | Restricted | 08/18/2022 10:40 | Arthur Kowalski |
| TLA-02996 | WT-0045 Front Pew Back Road worktape 3.m4a | A&amp;R/Worktapes | 1 | 1182456 | 5D85EB77 | 572ad41c9a48722da3a54ab187c6b041 | Restricted | 05/18/2020 09:27 | Margaret Cole |
| TLA-04674 | WT-0046 Front Pew Back Road worktape 4.m4a | A&amp;R/Worktapes | 1 | 3159277 | 3B409432 | df73c7dc3e06431c6f1f390c476f4e86 | Restricted | 02/15/2026 14:02 | Arthur Kowalski |
| TLA-01946 | WT-0060 Polaroid Tennessee worktape 2.m4a | A&amp;R/Worktapes | 1 | 2842372 | C3435C8C | 7624339e2c089e0c04807415bb781489 | Restricted | 04/19/2022 16:35 | Arthur Kowalski |
| TLA-02968 | WT-0067 Tobacco Barn Waltz worktape 2.m4a | A&amp;R/Worktapes | 1 | 819268 | 1642656B | ee81eccae7cba3989f4d2928ec54cc3a | Restricted | 03/29/2021 14:31 | Margaret Cole |
| TLA-03094 | WT-0070 Cut Grass and Gasoline worktape 2.m4a | A&amp;R/Worktapes | 1 | 988383 | 68A6FE55 | fd3ce5550ab6f146b4a7f6b3c0d901de | Restricted | 10/19/2025 11:25 | Arthur Kowalski |
| TLA-02171 | WT-0071 Front Pew Back Road worktape 3.m4a | A&amp;R/Worktapes | 1 | 2375679 | 3A8361CA | 0044541da8f0190871d566f9224e6f25 | Restricted | 02/22/2021 10:10 | Peter Dominguez |
| TLA-01503 | WT-0081 Front Pew Back Road worktape 4.m4a | A&amp;R/Worktapes | 1 | 948902 | 44687794 | 5e399456e27e9d5e098384632b89748e | Restricted | 10/10/2024 11:21 | Arthur Kowalski |
| TLA-01270 | WT-0086 Moonshine Math worktape 2.m4a | A&amp;R/Worktapes | 1 | 2302291 | BAE09AD3 | c01b057a3356cbdb3db8e68ddac226cb | Restricted | 09/15/2020 16:02 | Nicole Hanson |
| TLA-04166 | WT-0090 Red Clay Rosary worktape 3.m4a | A&amp;R/Worktapes | 1 | 1137489 | C0E5FE44 | 259b21813b6698d2bd94bfe3c94882d0 | Restricted | 04/30/2022 11:02 | Margaret Cole |
| TLA-02217 | WT-0097 Moonshine Math worktape 2.m4a | A&amp;R/Worktapes | 1 | 1231872 | 14F287D8 | d84acb5aec1eb7dd06dbbb32681944dd | Restricted | 07/30/2022 10:16 | Nicole Hanson |
| TLA-03676 | WT-0106 The Quiet Kind of Gone worktape 3.m4a | A&amp;R/Worktapes | 1 | 477240 | C8AC2A4E | b81c463cc0fd4dbddcb91092c9a946e3 | Restricted | 02/20/2022 16:23 | Peter Dominguez |
| TLA-03426 | WT-0109 Rust on the Ring worktape 3.m4a | A&amp;R/Worktapes | 1 | 2726053 | CD4AEA24 | 5fed9183880ddaafaf6c40a8569a66e6 | Restricted | 02/28/2021 11:20 | Arthur Kowalski |
| TLA-03836 | WT-0118 Neon Doesnt Know worktape 4.m4a | A&amp;R/Worktapes | 1 | 1974219 | 77809AD6 | ca58f84becd14aa0150af7d6b84ba088 | Restricted | 03/06/2021 12:24 | Nicole Hanson |
| TLA-03974 | WT-0139 Highway 41 Angel worktape 1.m4a | A&amp;R/Worktapes | 1 | 605054 | 203B4C04 | 7eb6da43c6c4523d15c00bba9e34b82e | Restricted | 04/14/2022 09:19 | Nicole Hanson |
| TLA-03366 | WT-0139 Three Chords Short worktape 3.m4a | A&amp;R/Worktapes | 1 | 1070584 | 7A590263 | 3c3220e23cfaa12abdef589a82550b83 | Restricted | 08/02/2022 16:07 | Peter Dominguez |
| TLA-04228 | WT-0152 Sawdust and Satin worktape 3.m4a | A&amp;R/Worktapes | 1 | 2623055 | F6654BD8 | 64f524302b863c845d03e04502fbb10a | Restricted | 11/03/2021 10:38 | Nicole Hanson |
| TLA-02621 | WT-0156 Boots by the Door worktape 4.m4a | A&amp;R/Worktapes | 1 | 1895761 | 482C0EFA | 0bd46d16b02bc63797a3e0c8e652eefd | Restricted | 09/12/2021 12:12 | Peter Dominguez |
| TLA-04320 | WT-0169 Kerosene Kind worktape 1.m4a | A&amp;R/Worktapes | 1 | 2974489 | 2FE57820 | 0427cca08bb433dbc78b0a05864ef2fc | Restricted | 04/19/2023 10:07 | Nicole Hanson |
| TLA-04320 | WT-0169 Kerosene Kind worktape 1.m4a | A&amp;R/Worktapes | 2 | 2975050 | 7E2AFC5E | 48795baf1d3a73813847320515e96612 | Restricted | 07/06/2023 10:07 | Nicole Hanson |
| TLA-02748 | WT-0172 Neon Doesnt Know worktape 4.m4a | A&amp;R/Worktapes | 1 | 1475450 | 4681B7BA | ee3b9ad687fc3afefff31b683017942b | Restricted | 10/06/2019 17:31 | Peter Dominguez |
| TLA-04644 | WT-0180 Aint Built for Leaving worktape 1.m4a | A&amp;R/Worktapes | 1 | 1123980 | 0B3ED7AD | a9a6df564b7c78c0439a823dfc443736 | Restricted | 11/04/2024 09:12 | Margaret Cole |
| TLA-04127 | WT-0193 Old Flame New Match worktape 3.m4a | A&amp;R/Worktapes | 1 | 2720962 | 016B1FB6 | c22e200157699503f52303c8b004104f | Restricted | 11/10/2024 15:52 | Margaret Cole |
| TLA-01608 | WT-0202 Whiskey Wont Write Back worktape 2.m4a | A&amp;R/Worktapes | 1 | 822034 | 65482568 | e9d6190a8d8b767b81b47ea087a2e8ff | Restricted | 11/09/2023 12:55 | Peter Dominguez |
| TLA-01608 | WT-0202 Whiskey Wont Write Back worktape 2.m4a | A&amp;R/Worktapes | 2 | 821958 | EC7DDEA2 | 08f991156eb4502dd7a4f4fb89d1ece2 | Restricted | 11/29/2023 12:55 | Peter Dominguez |
| TLA-03865 | WT-0211 Good Dirt worktape 3.m4a | A&amp;R/Worktapes | 1 | 1584374 | 3AC70350 | 8b5032570174a9cb80dcebde3699a0bd | Restricted | 07/16/2021 14:04 | Nicole Hanson |
| TLA-03865 | WT-0211 Good Dirt worktape 3.m4a | A&amp;R/Worktapes | 2 | 1585204 | 92203A94 | 91992a27e3d970d5b4d58eb80d6585d7 | Restricted | 10/01/2021 14:04 | Nicole Hanson |
| TLA-02651 | WT-0215 Fridays Other Girl worktape 4.m4a | A&amp;R/Worktapes | 1 | 1250873 | 4EA528CB | e73e05d1c3a98faecbf598ac9d632277 | Restricted | 08/06/2024 17:00 | Peter Dominguez |
| TLA-04078 | WT-0216 Borrowed Denim worktape 2.m4a | A&amp;R/Worktapes | 1 | 3135117 | 4FAF902B | 040b07e505a4c7a865b4f7a801735d46 | Restricted | 03/14/2021 16:21 | Margaret Cole |
| TLA-03477 | WT-0235 Aint Built for Leaving worktape 2.m4a | A&amp;R/Worktapes | 1 | 548517 | 49FE207E | 6305408111ca9e5fc783c3c18a52ce67 | Restricted | 05/06/2021 14:27 | Nicole Hanson |
| TLA-03298 | WT-0259 Neon Doesnt Know worktape 1.m4a | A&amp;R/Worktapes | 1 | 1509223 | 4077FCCB | 29dffa20b56df9529c63c5d5b9f14cb1 | Restricted | 11/13/2025 11:29 | Peter Dominguez |
| TLA-03298 | WT-0259 Neon Doesnt Know worktape 1.m4a | A&amp;R/Worktapes | 2 | 1508800 | FC9A9BB3 | acc358ee27e751a50dfc530a0c27ec0c | Restricted | 01/08/2026 11:29 | Peter Dominguez |
| TLA-02208 | WT-0260 Neon Doesnt Know worktape 3.m4a | A&amp;R/Worktapes | 1 | 3081945 | D86FF0C1 | a9a9d9ecced77ceb2bca0949a90a6d9c | Restricted | 12/08/2025 17:52 | Nicole Hanson |
| TLA-01446 | WT-0273 Neon Doesnt Know worktape 2.m4a | A&amp;R/Worktapes | 1 | 1949738 | C8913FB9 | 6c47f7fee690e08765895d99d3b10c1f | Restricted | 01/27/2025 11:21 | Nicole Hanson |
| TLA-02949 | WT-0275 Dry County Heart worktape 4.m4a | A&amp;R/Worktapes | 1 | 2160558 | 8780FB99 | b25a71fb35b07db1f160f576dcd69487 | Restricted | 01/13/2023 15:52 | Nicole Hanson |
| TLA-04245 | WT-0276 Kerosene Kind worktape 1.m4a | A&amp;R/Worktapes | 1 | 2574077 | 4563176C | a9912c1536181b7dc2f58574625d9f17 | Restricted | 10/31/2021 17:54 | Peter Dominguez |
| TLA-04245 | WT-0276 Kerosene Kind worktape 1.m4a | A&amp;R/Worktapes | 2 | 2575460 | F0FFDF8B | ffef08876a105010f3452dc265a90947 | Restricted | 12/23/2021 17:54 | Peter Dominguez |
| TLA-03508 | WT-0276 Moonshine Math worktape 1.m4a | A&amp;R/Worktapes | 1 | 2773981 | 1776878C | 9609f089045d7375f4cd508ad089a829 | Restricted | 01/29/2022 11:43 | Arthur Kowalski |
| TLA-03508 | WT-0276 Moonshine Math worktape 1.m4a | A&amp;R/Worktapes | 2 | 2774753 | 3AD2CBC7 | e9e5a54af0021c2f7487f43cf8ac60ae | Restricted | 04/20/2022 11:43 | Arthur Kowalski |
| TLA-01920 | WT-0277 Cut Grass and Gasoline worktape 4.m4a | A&amp;R/Worktapes | 1 | 2815722 | 312F4608 | 957dc2212e704e81e2e19f7c815d3684 | Restricted | 04/15/2022 10:08 | Nicole Hanson |
| TLA-04977 | WT-0286 Front Pew Back Road worktape 4.m4a | A&amp;R/Worktapes | 1 | 2899169 | F284B405 | 1e428f47cf8f492f614aff0c1ec4960b | Restricted | 08/04/2019 11:46 | Arthur Kowalski |

… (370 more rows in the original file)

**Sheet: Access classes**

| Class | Meaning |
|---|---|
| Restricted | Business Affairs, Finance and A&amp;R leads only. Not to leave Tin Lantern systems. |
| Internal | Any employee. Not for release outside the company. |
| Released | Cleared for anyone, including press, labels and supervisors. |
