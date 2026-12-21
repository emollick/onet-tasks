# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-02-09\_Davis\_archive\_move.eml

[Open the file](inputs/2026-02-09_Davis_archive_move.eml) · email, 2 KB

```
From: Mason Davis <mdavis@overlandwaterpower.org>
To: Deborah Reed <dreed@overlandwaterpower.org>
Cc: Andrew Austin <aaustin@overlandwaterpower.org>
Date: Mon, 09 Feb 2026 15:42:18 -0700
Subject: Archive move - numbers from the January read, for tomorrow

Deborah,

The three file lists from January are in the project folder. Short version ahead of tomorrow.

ARCH-NAS1 and the offsite drives agree on 537 of the 584 masters they both hold. The tapes disagree with ARCH-NAS1 on 131 of 441. The tapes are from 2017 and have never been touched since, so that does not surprise me much. Two against one, I would load the new repository straight from ARCH-NAS1.

What I have lined up on my side:

- Monday 2 March: refresh OFF-1 and OFF-2 from ARCH-NAS1. They have not been done since 2021 and Andrew wants a current offsite copy before we start moving things. I erase and refill them, same as last time.
- Delivery day for the new equipment, end of March if we order by the 13th: Horsetooth takes TL-2 and the two old cartridges away for the $900 credit. If anyone wants to hang on to the cartridges instead, the new drive is LTO too, so we can read them on that.
- 30 April: ARCH-NAS1 off. It goes back to the lessor on 1 May and they wipe it.

The quote from Frances Kaplan is in the folder. The new repository runs on the network storage in line 1 or line 2, whichever we buy. Either tape drive is fine with me. I would lean to the newer one if there is money. The hosted copy can go in Cheyenne or Columbus, same price, and Cheyenne is easier to drive to if we ever need to.

The archive has been growing by a bit under 1 TB a year.

Mason

Mason Davis
Infrastructure Lead, Information Technology
Overland Water & Power Authority
```

## AR-12\_digital\_preservation\_policy.docx

[Open the file](inputs/AR-12_digital_preservation_policy.docx) · Word document, 38 KB

Overland Water & Power Authority, Archives & Records. Adopted 9 December 2025. Includes Appendix A, structures, and Appendix B, register and load list.

##### 1. Storage and integrity

1.1 Masters are kept at Level 3 of the NDSA Levels of Digital Preservation (version 2, 2019) for Storage and for Integrity.

1.2 One of the copies must be offline, meaning no network connection can reach it once it is written. Offline copies are kept at Loveland Operations Center.

1.3 This applies to masters. Access copies are kept on network storage and can be made again.

##### 2. Masters

2.1 The master is the file as it arrived, with one exception. Where Archives has embedded descriptive metadata in a master under a logged job, the embedded version is the master of record.

2.2 Nothing in the archive is discarded without a disposition signed by the Archives & Records Manager.

2.3 Every check, copy, repair and change to a master is recorded as an event against that file, with its date, what was done and the result.

##### 3. Access codes

3.1 Terms in the accession register govern. The rights field in DigiCat was filled in by volunteers and is not relied on.

3.2 Codes are OPEN, STAFF (Authority staff only), CLOSED (Archives staff only) and HOLD (not yet described).

3.3 Engineering drawings of a dam, penstock or diversion structure in service are STAFF whatever their age. Drawings of retired structures and of buildings are OPEN. This section is about drawings, not photographs or film.

3.4 A master with no DigiCat record is HOLD until it is described.

3.5 Codes are assigned as of the date of the load list.

##### Appendix A. Structures

| Structure           | Status                 | Dam Safety contact |
|---------------------|------------------------|--------------------|
| Buckhorn Penstock   | In service             | A. Long            |
| Comanche Flats Dam  | Retired 1999, breached | A. Long            |
| Lone Pine Diversion | Retired 1988, removed  | A. Long            |
| Rawah Dam           | In service             | A. Long            |
| Stonewall Dam       | In service             | A. Long            |

##### Appendix B. Register and load list

B.1 The register is one SQLite file that opens in DB Browser for SQLite. It replaces DigiCat. It holds accessions, objects, master files, every copy of each master found in the January 2026 inventory, and events. It carries its own data dictionary.

B.2 Object IDs take the form OWP-2012-004-0015 for all accessions. An object described but not yet digitized still has a record. Withdrawn DigiCat records stay, marked withdrawn.

B.3 Dates keep the wording in DigiCat and add the same date in EDTF (ISO 8601-2:2019). Leave the EDTF field empty if the item is undated.

B.4 The reference desk must be able to ask for everything from a span of years, everything by one creator, everything on one subject and everything about one structure, and get all of it without knowing how a volunteer typed it.

B.5 The load list is a CSV file, UTF-8, one row for each master file. IT runs it as written. Access copies move separately as a folder and are not listed.

| Column          | Content                                                                                                            |
|-----------------|--------------------------------------------------------------------------------------------------------------------|
| object_id       | As B.2                                                                                                             |
| accession       | As in the accession register                                                                                       |
| master_name     | File name of the master on ARCH-NAS1 today                                                                         |
| source_location | NAS, TAPE, OFFSITE or NONE                                                                                         |
| source_path     | Full path as it appears in the inventory for that location                                                         |
| size_bytes      | Of the copy to be loaded                                                                                           |
| md5             | Of the copy to be loaded. The repository rejects a file that does not match                                        |
| load_name       | File name in the repository                                                                                        |
| format          | Name and PRONOM identifier                                                                                         |
| date_edtf       | As B.3                                                                                                             |
| access_code     | As section 3                                                                                                       |
| certified       | Y if you would sign for this copy as the complete and correct master, otherwise N                                  |
| note            | Reason for the choice wherever the source is not NAS or certified is N, and anything IT or Reference needs to know |

## Horsetooth\_quote\_HDS-26-0217.pdf

[Open the file](inputs/Horsetooth_quote_HDS-26-0217.pdf) · PDF, 3 KB

```
Horsetooth Data Systems
2418 East Mulberry Street, Unit C, Fort Collins, CO 80524
Quotation HDS-26-0217
Date: 4 February 2026
Valid to: 13 March 2026
For: Overland Water & Power Authority, attn. Mason Davis
Prepared by: Frances Kaplan, Account Manager
Line
Item
Unit
Price
1
Network storage HX-16, 16 TB usable, dual parity, 5 years support
each
$7,940
2
Network storage HX-48, 48 TB usable, dual parity, 5 years support
each
$13,850
3
LTO-8 external SAS tape drive, host adapter, cables, 3 years support
each
$4,480
4
LTO-9 external SAS tape drive, host adapter, cables, 3 years support
each
$5,690
5
LTO-8 cartridge, 12 TB native / 30 TB compressed
each
$72
6
LTO-9 cartridge, 18 TB native / 45 TB compressed
each
$118
7
Hosted archive copy on disk object storage. One region per subscription:
Cheyenne, WY or Columbus, OH. Yearly checksum report included.
3 years paid in advance, 5 TB minimum, then by the whole TB
TB per year
$140
8
Installation and configuration, once per order
order
$1,250
9
Support for customer's existing LTO-6 drive TL-2, 12 months
each
$620
10
Credit, customer's LTO-6 drive and cartridges collected on delivery day
and destroyed
order
-$900
Lines are priced separately. Order any combination. Prices do not include media unless listed.
Government pricing, no sales tax. Delivery is 10 to 14 business days after order. Payment 30 days from
delivery.
Tape drives read and write as set out in the LTO Program generation compatibility specification.
Compressed capacities assume 2.5 to 1.
1 TB means 1,000,000,000,000 bytes on all lines. Hosted storage is billed on the amount stored at the
end of the initial load.
```

## accession\_manifests.txt

[Open the file](inputs/accession_manifests.txt) · text, 32 KB

```
Accession manifests, 2012 to date. One block per accession, made when the files first arrived on the archive server.

# accession 2012-004  Sorensen Studio negatives
# files: 64  tool: md5deep  made: 2012-07-15
7bd008187f58bd8a062b1b4623ca0e41  neg_1-3.tif
8829464661e7ddd6055da9853ea8c93a  neg_1-18.tif
ea9d65bcf16e9e729f2fbfe74d3429af  neg_1-27.tif
c98986ec60705c3760d6504620fba080  neg_1-30.tif
2d1a4688ed4fc3a24c06bcf9f325de88  neg_2-7.tif
091a9f4be6e849e88a6c082f34676399  neg_2-8.tif
8e673e3ebdaf7bf92df00076bc70dfcb  neg_2-9.tif
594b944d9b70c9567420f137ae8b121f  neg_2-14.tif
44e874561a44380a8c3ed4670639146e  neg_3-13.tif
4fb732ba6145dfd6780564e524bf5ac4  neg_3-16.tif
962617c60ff2a5339441e37c88de796c  neg_3-22.tif
3dffa1fcc28337b2e97f9c8f7fafcc12  neg_3-35.tif
0763f233f0cf38dc3fdf9edba2f602b4  neg_4-5.tif
ddf10545e6cf9dfb52fa5d7a7d538683  neg_4-6.tif
e3d2f3a251cee3d0f06ef988f96ece88  neg_4-10.tif
27a1b2149375c6c7db82a044c1875be9  neg_4-18.tif
bfab9bd42241d7ef1079c4ef1f8cec14  neg_5-4.tif
67f952f122bd5f4999f26804bbbb7989  neg_5-10.tif
57bbe535f9672e7f8d9d68be2f7c52ca  neg_5-20.tif
092e1d61c4e03d4dc771300c89657c05  neg_5-23.tif
7e37849bdfe6d959382f88c9c73e5166  neg_6-16.tif
57a6297f3545963e1c409a2a3b023a2f  neg_6-20.tif
0f6f8c1887a904511e941533df552a3d  neg_6-28.tif
5e452f88519f8feabf86dbbf8a263947  neg_6-34.tif
899b3dd9ce8d0fbfb0480628477416b2  neg_7-1.tif
8e3424c707624818f68d04edccdc5fd8  neg_7-15.tif
964818023c8690317c2825f28a7996d3  neg_7-25.tif
6b0a07f8d25cf979c9237f57f5b7b8e4  neg_7-28.tif
d1c6dc30a04794ba0f0ecbe09bdd9a53  neg_8-10.tif
bffb01d786bd166523b65e35a59590db  neg_8-21.tif
81bb4af997b7bfaba213c70e09b1be52  neg_8-25.tif
5eae50cdbc2c6d166a178c452ce24004  neg_8-30.tif
0fb9570219426c7e636ec04bce9f4b2d  neg_9-8.tif
972260ea97396df3a678ee393da3456f  neg_9-9.tif
a818b4118b9250143fe6a986e6832a06  neg_9-14.tif
7c46a01576ad1e13019f36f3032ca3e2  neg_9-27.tif
c12862ddc4e3e85a91ef20c07d8be224  neg_10-4.tif
132e762c6ec96e5713eef62e6caf279d  neg_10-11.tif
178534a570a3b07bcc22da2d8007cd01  neg_10-12.tif
49a515af8a357b5d43896a4ca67c2c8e  neg_10-28.tif
5f0d315b3a7b2417aa2c5ba68d6d3e19  neg_11-3.tif
c3ce663de01b5294bf6330617a8f1eeb  neg_11-12.tif
c72760d6d4d1c1e90e911bdda3a7040b  neg_11-15.tif
2f675a5b2ead45d23e29bc0cb90e61b6  neg_11-25.tif
6625ee26a757bc36d114d46dc9d4c79e  neg_12-5.tif
f4b01f2a907f245c671c4d7a143d4262  neg_12-7.tif
689f8ba5b99fc40fccc29276c0f8efb7  neg_12-20.tif
a1e38531c366aa7dd72505ca27db973a  neg_12-24.tif
0bf5dc74ccfdd030b60b8aed97c7cd36  neg_13-6.tif
c95c988f8467ddbd71d515ad44170b46  neg_13-7.tif
197d06b7b2950dcdc025c0971fc02148  neg_13-22.tif
a182a06ce9b33619f9b57f1ddd75bc6b  neg_13-26.tif
067b5931fb07146dd4725b5e9f1ce5a4  neg_14-13.tif
b79701d3e3ebfe4b0119936378917893  neg_14-15.tif
5c5428ad99dcd36507a4f5c51fe1630b  neg_14-21.tif
8a864374a4fab3cadc6d06b8ffa730aa  neg_14-30.tif
b7a098c94d35bb1d530668fcd39234d7  neg_15-4.tif
513c7971f5bb8184b95aba823b24b47e  neg_15-10.tif
b690b1ed59ec94f494ac0b077985e4b1  neg_15-16.tif
db4ae96918f53731753f4d85e7823212  neg_15-19.tif
523576bf47d00ffd4b7931179ce489b5  neg_16-7.tif
b32bad2a475752a6707c077f18269e5a  neg_16-10.tif
a97fdc641430502aa255d95e250b56c2  neg_16-19.tif
ca939a17196bd711f5133c880790fcf2  neg_16-26.tif

# accession 2013-011  Halvorsen family photographs
# files: 52  tool: md5deep  made: 2013-10-12
a32b468735896d79f8994b0aa170130f  owp_2013-011_0001_001.tif
444bf6d26f31430500bef0f1dc771ea7  owp_2013-011_0002_001.tif
6ff4912f9f1106b2d33c48c862d4e188  owp_2013-011_0003_001.tif
9a2b565ae4c82816f3772c75b34993e3  owp_2013-011_0004_001.tif
b7ba5fc77ddbf49aae0c32ed5783e069  owp_2013-011_0005_001.tif
2628d42bbdef637e4a76f80206c8c2e7  owp_2013-011_0006_001.tif
dd5fc88849468e0d07dcf96f719366ee  owp_2013-011_0007_001.tif
8dd03e33008152e438a13c94fbd33fdb  owp_2013-011_0008_001.tif
ae3d8cf822577e2e2b866e51e032a018  owp_2013-011_0009_001.tif
f6e405e120c7fabb2d925dabbbd64947  owp_2013-011_0010_001.tif
eb4ef2256c5e96c6f304f9d9005d4230  owp_2013-011_0011_001.tif
d992f378a6f088fc24b8faff2322348f  owp_2013-011_0012_001.tif
096b0d9af4c1bbe32680e22e6a892957  owp_2013-011_0013_001.tif
652f11f199270a5c077302d5895f9b13  owp_2013-011_0014_001.tif
97adc1c13d4a5418f73f4b1650798655  owp_2013-011_0015_001.tif
ea54df640a6d0bdd22240ad4fb9cb815  owp_2013-011_0016_001.tif
a9f8f8d0492823ea6c37b702a1c04826  owp_2013-011_0017_001.tif
a50e31cf3b9c4695c5176f551aca21f7  owp_2013-011_0018_001.tif
098b40d1bf3234c0ca10aee158a7bf18  owp_2013-011_0019_001.tif
811273941d81c6d7187a886b7598c77d  owp_2013-011_0020_001.tif
28b869a5e6e73b6a0bb89d5e31d201ff  owp_2013-011_0021_001.tif
23ea37ac269c166f8423b64404489ccf  owp_2013-011_0022_001.tif
3097fa09e83407ca4ee0965b710f3ce6  owp_2013-011_0023_001.tif
2c22a418c29020eaa0960d5ed23881ba  owp_2013-011_0024_001.tif
a5d26904f354df484f95d58046a4e68e  owp_2013-011_0025_001.tif
8694da491011f494c422e2858a736f15  owp_2013-011_0026_001.tif
a79ae8bce7183c7c17710c793ffe3b74  owp_2013-011_0027_001.tif
036bc7b2eff9ea279344ed1bd1dbd71a  owp_2013-011_0028_001.tif
7f963aae01eb633090651fd850642cbb  owp_2013-011_0029_001.tif
58ac7d67fb8de1a3470cc302c745a6d8  owp_2013-011_0030_001.tif
5b5a11d16a295c7b391019469539e40e  owp_2013-011_0031_001.tif
f16318f82390582f6078df22b4fd3f94  owp_2013-011_0032_001.tif
1d74ce0ff0db4a3bf4c2d5abafd29c13  owp_2013-011_0033_001.tif
15b2f309593c6212b74768ea288896b1  owp_2013-011_0034_001.tif
686bb9a68ac34eda1c4a78458836d5a4  owp_2013-011_0035_001.tif
8c0fb41da9c538d3c211e7a4226a9de4  owp_2013-011_0036_001.tif
1778f86c95d8d3943848ef8337d917b5  owp_2013-011_0037_001.tif
2b1144422c883aec356c9b33edec9030  owp_2013-011_0038_001.tif
b52794dd1ab0073c340350daf03a4b58  owp_2013-011_0039_001.tif
1677fdd1488f82edc8a83c178b23e5b4  owp_2013-011_0040_001.tif
45cddb714dbe5cbd060b1091334d1d2f  owp_2013-011_0041_001.tif
262e1134b99567234ae38c1fa1c6c308  owp_2013-011_0042_001.tif
4de2cde40e7fb36b98ceb96eae0d080f  owp_2013-011_0043_001.tif
8e68dd84ea09fdd276478be73a609b1e  owp_2013-011_0044_001.tif
ffc0c2811c353cce5c78ce4b74ebf5f8  owp_2013-011_0045_001.tif
e12a46bafd66b0c39cdb46b72f7bd66f  owp_2013-011_0046_001.tif
f6fbe0837490fe212c4a6d0410489680  owp_2013-011_0047_001.tif
4c1b00eb06736c5bd4b4b28f22834309  owp_2013-011_0048_001.tif
9e4bd03238fed42d4d5b888052127694  owp_2013-011_0049_001.tif
24e68c357999b897b3bb52eac9370c21  owp_2013-011_0050_001.tif
02a3bcf86c0b682d8e6f2319ac14a094  owp_2013-011_0051_001.tif
e4ec4cc81958496a60fe5c840d44fa44  owp_2013-011_0052_001.tif

# accession 2014-003  Board of Directors meeting reels
# files: 22  tool: md5deep  made: 2014-04-17
9cd2a257e34561525343e70a1909d6ab  owp_2014-003_0001_001.wav
5929af96db94113a3516ff17bb10ac99  owp_2014-003_0002_001.wav
200ca07dcc73ff889a64d80934648f6e  owp_2014-003_0003_001.wav
cac94dd123813f07f1494f0de6a3a3a9  owp_2014-003_0004_001.wav
32f52867074079c868b889eaaf167b77  owp_2014-003_0005_001.wav
9fe7040b96f9b16f77f787175c0f7860  owp_2014-003_0006_001.wav
4bdf1ebbc8a0118357ecffe2099a1a2e  owp_2014-003_0007_001.wav
bef082262779b7415766444d23de69aa  owp_2014-003_0008_001.wav
e45f932cb5fa15fd3680170548600562  owp_2014-003_0009_001.wav
743f82fdcf7ed0f0e31dc83bf9f6cd9e  owp_2014-003_0010_001.wav
44a1bbbebd4aa7c7bee34d1cf26eeb6d  owp_2014-003_0011_001.wav
c0da5337924ce91041362afc6757c293  owp_2014-003_0012_001.wav
dda27aefc9c96059f175405b099511c8  owp_2014-003_0013_001.wav
341b9c1fc314b3f149a7e6789b7cfea3  owp_2014-003_0014_001.wav
d59b05f94032af107d34767157b90345  owp_2014-003_0015_001.wav
3a5d195810365a884bdb152291ed20d4  owp_2014-003_0016_001.wav
236989e90c79c4d27323629e47ed0903  owp_2014-003_0017_001.wav
b925bf554bb044b2c8a7414236f41bd1  owp_2014-003_0018_001.wav
31519ee7318178cf8776dfdd69653cee  owp_2014-003_0019_001.wav
966bc0db67dd5143f623f3a3b808b7e0  owp_2014-003_0020_001.wav
ce7051e98575345d4231055b2960907c  owp_2014-003_0021_001.wav
d148b7ca8018e77f72cb0fc2511b84f0  owp_2014-003_0022_001.wav

# accession 2014-008  July 1976 flood photographs (donor scans)
# files: 24  tool: md5deep  made: 2014-11-06
ee423e9b36cfcab4dc66516f7f4d771c  owp_2014-008_0001_001.tif
aa6a6d54974179eefad91f1bb6aabd7c  owp_2014-008_0002_001.tif
1d16e77d4e1b25aafb1cb7c3450c963f  owp_2014-008_0003_001.tif
f7d1f87636c12811bc32140ebe3bb351  owp_2014-008_0004_001.tif
dc9c3a8b31f4e11f4070fdadfa82e860  owp_2014-008_0005_001.tif
d0d1d6a17c1bb5b344592136c01bd5c2  owp_2014-008_0006_001.tif
56824f857c88fa283d53995afaf5d67c  owp_2014-008_0007_001.tif
9dde671e45c4b9ed44a140d73776ab69  owp_2014-008_0008_001.tif
e3959d70928a574ee9a71c92b0b0154a  owp_2014-008_0009_001.tif
ffefbf95d5c1a55341e7a74db67b0a7a  owp_2014-008_0010_001.tif
d56fecd8f97338af35b8c20fa6735943  owp_2014-008_0011_001.tif
b592f94e74a388268d4947bd4825945b  owp_2014-008_0012_001.tif
9bb6e3da397672d400b0ce81127dd059  owp_2014-008_0013_001.tif
65e53bf0f9cc005cdd600c8933773b58  owp_2014-008_0014_001.tif
ea60a9d8e3b3a22d4e18fbde2dcd510c  owp_2014-008_0015_001.tif
1e13f1b3be9fe269d8a8e18134efe385  owp_2014-008_0016_001.tif
0e1c90bfe2b067a322acc6362895d1e1  owp_2014-008_0017_001.tif
278b7bf1cc89e6530dfc875d1ab406ab  owp_2014-008_0018_001.tif
f9fe77f13cc55c2fa35dd8da7a1342ea  owp_2014-008_0019_001.tif
a42ebb9507e4a1662f2b9b6b92813a17  owp_2014-008_0020_001.tif
06fc9b5f1a2e4622325272c8338804e3  owp_2014-008_0021_001.tif
7376da70252df047c5c967309ef73867  owp_2014-008_0022_001.tif
e83672422652040dbb96bb9f4b4b2d62  owp_2014-008_0023_001.tif
22d5ddb0f1736acc505f18ee6bf58041  owp_2014-008_0024_001.tif

# accession 2015-009  Watershed aerial survey
# files: 44  tool: md5deep  made: 2015-08-22
3ff566767779c0834ec998e57a167afd  owp_2015-009_0001_001.tif
b87f32d8b587e3a1fd96fbd8e378d7e3  owp_2015-009_0002_001.tif
a9e17cb8b2ec63329b65b6ab8e965b50  owp_2015-009_0003_001.tif
6bb51789a4ba132ff1aedc054a956ccc  owp_2015-009_0004_001.tif
e932ac9d5f8fb1e227a5c2008e739133  owp_2015-009_0005_001.tif
2ee9da2d064919002293bdc99736f1cf  owp_2015-009_0006_001.tif
fb1e7050dfc6068f0f9b09d0f8c56367  owp_2015-009_0007_001.tif
9c71fb043d047b523cf3eb530818c677  owp_2015-009_0008_001.tif
489172ba0d38f087cc90fbeab3a6a143  owp_2015-009_0009_001.tif
500ebf1519de76f950d81187cd087a57  owp_2015-009_0010_001.tif
b6375cd35536cea7cbb07b4b5811f1a1  owp_2015-009_0011_001.tif
585e507c235ee244c7dea556157d8f26  owp_2015-009_0012_001.tif
fa18637f15401ae1066a28097a25c8f5  owp_2015-009_0013_001.tif
a7f99f2940d3ad1688532178f3622e5c  owp_2015-009_0014_001.tif
8414ed33857fe28e6d58e3b1ef5bd470  owp_2015-009_0015_001.tif
7f7525cd4009e72af3e93011097f2db0  owp_2015-009_0016_001.tif
ad53d191bdf110221e02ad15925e0808  owp_2015-009_0017_001.tif
19791ba43ff76436a53d7d1cfa389c31  owp_2015-009_0018_001.tif
a04f9d22d604557a8e5dea49ad52d911  owp_2015-009_0019_001.tif
1f87235c3d26e5cf7df8d9f23901d621  owp_2015-009_0020_001.tif
5dd79e4b6624a8c194f120a00fe5e6d0  owp_2015-009_0021_001.tif
675887cb61489d66ae321dc7d9fb7cd3  owp_2015-009_0022_001.tif
8b7373160aaea6144027e04231f06e0f  owp_2015-009_0023_001.tif
4d1d5efbe57da73541df11fd51961d04  owp_2015-009_0024_001.tif
f72edcde816d0a21f1b1925d672e6274  owp_2015-009_0025_001.tif
63f6db999e38ea499a16dc4fa421b022  owp_2015-009_0026_001.tif
ca3128781abcc132dfe020526dc0c889  owp_2015-009_0027_001.tif
a62fe71bcce7cbb717475b10031a9164  owp_2015-009_0028_001.tif
1c47d46fef82c15cba4b7d20e7270634  owp_2015-009_0029_001.tif
b84bcd58270b33057ae93395798dcdae  owp_2015-009_0030_001.tif
18e32b068fe144901ab993766ffb55d8  owp_2015-009_0031_001.tif
f21dcf0773c4f1da4766de9a29a0e276  owp_2015-009_0032_001.tif
90be1083ccb13de822749881efed8d30  owp_2015-009_0033_001.tif
72a712f35aa177ac24a8f1d19a5de20b  owp_2015-009_0034_001.tif
2a15954dcbccf9a79b7100fef695c1bb  owp_2015-009_0035_001.tif
4e72ec2bcb5020828741e33c57e71a8f  owp_2015-009_0036_001.tif
f087e85b9578dc20237d64ff42aaf686  owp_2015-009_0037_001.tif
e428d28b9e80a70e29a44b08f363b987  owp_2015-009_0038_001.tif
b4ba4ede5b584bf47d7b3200004f6a3f  owp_2015-009_0039_001.tif
b3cb389ea8ecf5fccce49b105f464672  owp_2015-009_0040_001.tif
7265552322452dc02cb63cf7aec2101a  owp_2015-009_0041_001.tif
5e26fb7a09f0666f7b0aa90468333181  owp_2015-009_0042_001.tif
bb4a49922d0c120ff498a2d11eb2483e  owp_2015-009_0043_001.tif
9b40d1c3a615dc1daa93729cae53e1fb  owp_2015-009_0044_001.tif

# accession 2016-005  Employee oral history project
# files: 51  tool: md5deep  made: 2016-03-26
89ba70bda94e614495ec7c992ab0a2f2  owp_2016-005_0001_001.wav
f71b0e7ce79fdd8018511b960cea0e0a  owp_2016-005_0001_002.wav
abdfa2515cf064d6c22298f6dd65993a  owp_2016-005_0002_001.wav
f33c675033a038e992b63582d0e322f3  owp_2016-005_0002_002.wav
50ea91472ae085bf0c65d8b3f1e4dc00  owp_2016-005_0003_001.wav
d3c9d58330d23ff8499bbceae8c86661  owp_2016-005_0003_002.wav
52c5fa89efc4bb391c74eb71edcfe4ab  owp_2016-005_0003_003.wav
ebe531fafbdd5a453d23593574499ef7  owp_2016-005_0004_001.wav
1d2faf6c3947f81d69c80746533f2d01  owp_2016-005_0005_001.wav
2ec00c15c9727d14137460e46611f3d0  owp_2016-005_0005_002.wav
823535695ea6ac60a55e13dd65295b74  owp_2016-005_0006_001.wav
931a778238eebcbe6702e7278a2ad5ec  owp_2016-005_0006_002.wav
3a17f7db005d32f0c31e307ce1fbbb7e  owp_2016-005_0006_003.wav
151227f64d208ffdddabc1ad2ec09ce4  owp_2016-005_0007_001.wav
78518ad618e72029ed70d540ca5f08d1  owp_2016-005_0007_002.wav
dd9f5b0861e0fffe2a63564247747166  owp_2016-005_0008_001.wav
23f64aa901adb7a44de853ed97579d2f  owp_2016-005_0009_001.wav
a1eec12fb960621bd4823eb806926a50  owp_2016-005_0010_001.wav
d41d8cd98f00b204e9800998ecf8427e  owp_2016-005_0010_002.wav
175771fa9f5e376b3cadbab8e9505244  owp_2016-005_0011_001.wav
e7fccfc882186b8d593512961e838e1d  owp_2016-005_0011_002.wav
afdc63590d625d3ab4d7acfd56e2dccc  owp_2016-005_0012_001.wav
1a90c16f9a8a7a76ab5d596a06cfd95e  owp_2016-005_0012_002.wav
90d05753dfa60a7c083093433a3b620a  owp_2016-005_0013_001.wav
6cd173025ab19df23e458ed2cecaedf6  owp_2016-005_0013_002.wav
08e3d7f1556731dd71cc6b16aec7d994  owp_2016-005_0014_001.wav
819fbb8f8d3fe1fc8a5d1e2ce1f9e2ae  owp_2016-005_0014_002.wav
fa66958bb803b81204631f79b062f62d  owp_2016-005_0015_001.wav
d41d8cd98f00b204e9800998ecf8427e  owp_2016-005_0015_002.wav
5d214018e27c4ba1259268e493b5064d  owp_2016-005_0015_003.wav
8b6e30f0270809a21781196bd5afa4ef  owp_2016-005_0016_001.wav
9be82c19c667603392cc3a91d507deac  owp_2016-005_0016_002.wav
08158ce0d975dcff6360658f7c80a935  owp_2016-005_0017_001.wav
d41d8cd98f00b204e9800998ecf8427e  owp_2016-005_0017_002.wav
a656694b8702e224a4a1ea81b23ce67b  owp_2016-005_0018_001.wav
4b492d1724596ebd4b0580adb7109ce3  owp_2016-005_0018_002.wav
e96c2390c111227c0283c4e309180de1  owp_2016-005_0019_001.wav
a666fc934039ffb448ef3c3718686de8  owp_2016-005_0019_002.wav
4dd3da5104498225ed8917eaf157e159  owp_2016-005_0020_001.wav
54fe190cf188d8070365f37868b82710  owp_2016-005_0021_001.wav
c2c4cf7e708a2b2f5c93e1c7a5031e8c  owp_2016-005_0021_002.wav
ca5b54e37c9bec986a4152a5a6ccba4c  owp_2016-005_0022_001.wav
5749bf9676d201cf6531571c3e7a8fa4  owp_2016-005_0022_002.wav
cb572c0af32ee83286d71740733b35d8  owp_2016-005_0022_003.wav
aaac56f0d0fc23c7b1a0b8da2a160c45  owp_2016-005_0023_001.wav
599e1f27ad1d82b92bbc0288e922feb9  owp_2016-005_0023_002.wav
1a032994e644acb928eb331be489e095  owp_2016-005_0024_001.wav
cec54769a73a20cb13f33833abeea99c  owp_2016-005_0025_001.wav
f7b3536b1e02956dd1cb6766216c2441  owp_2016-005_0025_002.wav
b798fccd436d4c231bc16b348787a85f  owp_2016-005_0026_001.wav
8cd9377a50e2a3888768d87a6d89a65a  owp_2016-005_0026_002.wav

# accession 2016-009  16mm construction film transfers
# files: 18  tool: md5deep  made: 2016-10-13
24f4761233f65357dc5b781ae189b180  owp_2016-009_0001_001.mov
d48185aa9d05c7673021a75f2d6fa16c  owp_2016-009_0002_001.mov
3a4d2a419a36da20b499b8020cfbfc79  owp_2016-009_0003_001.mov
112039b69ea1f1f9507ddd5d46960aa0  owp_2016-009_0004_001.mov
408f822c6a4f5cf00524ea23f9aea970  owp_2016-009_0005_001.mov
ba2cba972e6d6354efe4cdc9d23adec1  owp_2016-009_0006_001.mov
c55a5da0d48aa39721ab9823917aafda  owp_2016-009_0007_001.mov
a90c67c6104e4258715201924c7307a0  owp_2016-009_0008_001.mov
74e16d3912e053024a53cbeb0a3e52bc  owp_2016-009_0009_001.mov
767d61208948f8179e6cc8c3ddf3d21f  owp_2016-009_0010_001.mov
2d0c291994f57808f868a0f3e6329314  owp_2016-009_0011_001.mov
7e5063ea4acacd40496a5b9c830aa80f  owp_2016-009_0012_001.mov
06934d68103c2dc431f85e3a3c5fa4dd  owp_2016-009_0013_001.mov
ada01291458ea5078ca8725842da98d2  owp_2016-009_0014_001.mov
f1b018146613f1bc27f9e98fedf76c89  owp_2016-009_0015_001.mov
ed00d0581d89e01e72cf20453b4f6712  owp_2016-009_0016_001.mov
b29d8bce3a054c565828dbe0829a2e79  owp_2016-009_0017_001.mov
20c3a9da89ff2b112d04bdef6e0900ed  owp_2016-009_0018_001.mov

# accession 2017-001  Annual reports and rate books
# files: 40  tool: md5deep  made: 2017-02-17
842013800eddbc06418a731d29e472fd  owp_2017-001_0001_001.pdf
da63e9145e7d4508493c6912287b23c1  owp_2017-001_0001_002.pdf
a61dba5f705106ea701b11a5961e7f86  owp_2017-001_0002_001.pdf
d1171b3b246fe3526022fd1e4e42501b  owp_2017-001_0003_001.pdf
af69037d24fd4f20928970bb1ead5835  owp_2017-001_0004_001.pdf
455382c6aa32af7804b6ed89044e77a3  owp_2017-001_0004_002.pdf
9c8929e3c7d6be05fc23a6208cdef76e  owp_2017-001_0005_001.pdf
cdbe3a8bc1faa4d3a60bb6cc85b08862  owp_2017-001_0006_001.pdf
ddb1e3103674c79d62ccee8792d6f9c2  owp_2017-001_0007_001.pdf
267e1922db8d550e97d194484a73eaae  owp_2017-001_0008_001.pdf
d7af2658fa3b958f9d97d693c4b86c59  owp_2017-001_0008_002.pdf
818d743282fe4d7bad9080715be9adcd  owp_2017-001_0009_001.pdf
5307501619fe219673148a5e98a2bf9b  owp_2017-001_0009_002.pdf
78b357428a46021e175f0f84c2105152  owp_2017-001_0010_001.pdf
6ef123354b483998b421462e4dd3b9c4  owp_2017-001_0011_001.pdf
448dba669910850e43914841a35845f7  owp_2017-001_0012_001.pdf
3aa41ab1d8f12071b05e9d6d730058ee  owp_2017-001_0012_002.pdf
33434ea40dba18791ee8fd834a8ec54f  owp_2017-001_0013_001.pdf
7ac25f5e847db287b0d4d2ecedc4c993  owp_2017-001_0013_002.pdf
0da42d8ce261abdd5d39415ed7880df6  owp_2017-001_0014_001.pdf
a87d293b05f99c37cb1cb05bb53e496a  owp_2017-001_0015_001.pdf
760e55e4dfccc8219dd7bc8e9de9b070  owp_2017-001_0016_001.pdf
d79dcb7801d2d9a5e3ffdef28dae3f8a  owp_2017-001_0017_001.pdf
28e5ced938e917cf1be59b5aa29262f0  owp_2017-001_0018_001.pdf
f24afe0633031d0ed58eddb521d69b43  owp_2017-001_0019_001.pdf
9590d4172f434e729d7aee1aefd79b15  owp_2017-001_0020_001.pdf
2d329d821ec24f7da1715a03d5e665db  owp_2017-001_0020_002.pdf
38842bed8eecb224d36622d51bc4757a  owp_2017-001_0021_001.pdf
f24b17d950bb774658c02aef2f7c85c0  owp_2017-001_0022_001.pdf
8d8409a43662b67c61616c8379a13fc2  owp_2017-001_0022_002.pdf
f57889637251e1fd32cd29c101819491  owp_2017-001_0023_001.pdf
28ebfa2cc19d6b2bb59d9cbdb5c6403c  owp_2017-001_0024_001.pdf
e58f017085097600deb7f268f23496ac  owp_2017-001_0025_001.pdf
0c983103dbe05c1cebae2491737a6b4c  owp_2017-001_0026_001.pdf
51a9eb94d82ae76e79144a6588fae0cb  owp_2017-001_0027_001.pdf
118ea9e657a9210640df4a9b48a67418  owp_2017-001_0028_001.pdf
2131427cfe692a92793f728be6528363  owp_2017-001_0028_002.pdf
b7c96b28531932b771c5729f395d4edf  owp_2017-001_0029_001.pdf
80123a3fd122e32dd8c39e6a42288c1f  owp_2017-001_0030_001.pdf
56f06db17ca6346bc541a49abc4115a0  owp_2017-001_0030_002.pdf

# accession 2018-002  Engineering Department Mylar drawings
# files: 79  tool: md5deep  made: 2018-03-11
0ada885c3638095fc978cf64167cb15d  owp_2018-002_0001_001.tif
4a42d1f71631a6c02d478c29047e2369  owp_2018-002_0002_001.tif
5c23d10d10ad5db6d67100fbc8862f2f  owp_2018-002_0002_002.tif
12db277f11cdba73a159064ec5c70197  owp_2018-002_0003_001.tif
6470b644a56f6002df999f5da613f72f  owp_2018-002_0003_002.tif
1ba7747bf53d440441ca74649311469c  owp_2018-002_0003_003.tif
edfeb9241d823e14ff7958e0c3385b39  owp_2018-002_0004_001.tif
fec430f0ae2d83a42858f6db0b798a88  owp_2018-002_0005_001.tif
98d4bf7f0b495d1045c50ecdd5125b76  owp_2018-002_0006_001.tif
b8cb5cc01fe0e3e402025f4f1481a540  owp_2018-002_0006_002.tif
603b0954fa5a8043d43b32ce929306de  owp_2018-002_0007_001.tif
419fceb34dd97cb0822b8f287b5d8748  owp_2018-002_0008_001.tif
1d1023680bf3f2536f9485595fd0eef7  owp_2018-002_0008_002.tif
7fbf9606fbc9f4222744b300cf79bb6b  owp_2018-002_0009_001.tif
ad293d745d201e43bc876c05b4a1c5e2  owp_2018-002_0009_002.tif

… (the rest is in the original file)
```

## accession\_register.xlsx

[Open the file](inputs/accession_register.xlsx) · Excel workbook, 9 KB

**Sheet: Accessions**

| accession | title | creator | source | terms | notes |
|---|---|---|---|---|---|
| 2009-002 | Rawah Dam construction photographs | Tierney, L. | Transfer, Construction Division | Open. | Tierney was the contract photographer 1946-51. Surname spelled without an H. |
| 2010-006 | Engineering Department linen drawings | Engineering Department | Transfer, Engineering Map Room | See preservation policy for drawings. | Covers Rawah, Lone Pine, Comanche Flats, Dunraven (renamed Stonewall Dam by Board resolution 61-14, 1961) and the old headquarters. Linen, some ink wash. |
| 2012-004 | Sorensen Studio negatives | Sorensen Studio | Purchase, Sorensen estate | Copyright transferred with purchase. Open. | Negatives numbered box-sleeve by the studio (box 3, sleeve 12 = 3-12). Files are named for the studio number. List on second tab. |
| 2013-011 | Halvorsen family photographs | Halvorsen, Nels | Gift, Karin Halvorsen Dietz | Open. Credit line "Halvorsen Family Collection". | Nels Halvorsen was caretaker at Buckhorn camp 1919-47. |
| 2014-003 | Board of Directors meeting reels | Board of Directors | Transfer, Board Secretary | Open, except that a recording containing any executive session is closed in full unless the Board votes to release it. | 1/4 inch reels, 3.75 ips. Outside vendor digitized each reel in one pass and made the MP3 from the same playback. |
| 2014-008 | July 1976 flood photographs (donor scans) | Peña, Rosalie | Gift, Rosalie Peña | Open. Donor kept her prints and sent files on two CDs. | Donor scans, made at home and at a copy shop. No originals here. |
| 2015-009 | Watershed aerial survey | Intermountain Air Survey Co. | Transfer, Watershed Programs | Open. | Film and some loaned frames. See originals inventory. |
| 2016-005 | Employee oral history project | Oral History Project | Created by Archives | Release form: each interview closed for 25 years from the interview or until the death of the interviewee, whichever is later. Treat as living unless we have word of a death. | Compact cassettes. One file per side. |
| 2016-009 | 16mm construction film transfers | Engineering Department | Transfer, Engineering | Open. | 16mm reversal, transferred by outside lab. |
| 2017-001 | Annual reports and rate books | Secretary's Office | Transfer, Secretary's Office | Open. Published. | Second set in library. |
| 2018-002 | Engineering Department Mylar drawings | Engineering Department | Transfer, Engineering Map Room | See preservation policy for drawings. | Mylar, continues 2010-006. |
| 2018-007 | Training and public affairs U-matic tapes | Public Affairs Office | Transfer, Public Affairs | Open. | 3/4 inch U-matic. |
| 2019-003 | Employee newsletter negatives | Public Affairs Office | Transfer, Public Affairs | Open. | Acetate sheet film, newsletter "The Headgate". |
| 2022-001 | Betacam SP field tapes | Public Affairs Office | Transfer, Public Affairs | Open. | Betacam SP. |
| 2022-006 | Communications Office photographs | Communications Office | Transfer, Communications | Embargoed to 30 June 2025 at request of Communications, open after that. |   |
| 2023-004 | Valve house inspection photographs |   | Found on shared drive, Operations | None recorded. | Nine scans of 1996 prints. No description done. Not in DigiCat. |
| 2024-002 | Watershed drone photography | Watershed Programs | Transfer, Watershed Programs | Open. | Born digital, JPEG from the drone. |

**Sheet: 2012-004 neg list**

| cat\_id | studio neg no | sleeve text |
|---|---|---|
| OWP-2012-004-0001 | 1-3 | for the paper |
| OWP-2012-004-0002 | 1-18 | dup |
| OWP-2012-004-0003 | 1-27 | 9/24 job |
| OWP-2012-004-0004 | 1-30 | 9/24 job |
| OWP-2012-004-0005 | 2-7 | 9/24 job |
| OWP-2012-004-0006 | 2-8 |   |
| OWP-2012-004-0007 | 2-9 | for the paper |
| OWP-2012-004-0008 | 2-14 | Linden St. |
| OWP-2012-004-0009 | 3-13 | cracked corner |
| OWP-2012-004-0010 | 3-16 | dark |
| OWP-2012-004-0011 | 3-22 | 9/24 job |
| OWP-2012-004-0012 | 3-35 | Ditch Co. |
| OWP-2012-004-0013 | 4-5 | cracked corner |
| OWP-2012-004-0014 | 2012-04-06 | cracked corner |
| OWP-2012-004-0015 | 2012-04-10 |   |
| OWP-2012-004-0016 | 2012-04-18 | for the paper |
| OWP-2012-004-0017 | 2012-05-04 |   |
| OWP-2012-004-0018 | 2012-05-10 | Linden St. |
| OWP-2012-004-0019 | 2012-05-20 | Ditch Co. |
| OWP-2012-004-0020 | 2012-05-23 | 9/24 job |
| OWP-2012-004-0021 | 2012-06-16 | cracked corner |
| OWP-2012-004-0022 | 2012-06-20 | pd. |
| OWP-2012-004-0023 | 2012-06-28 | Ditch Co. |
| OWP-2012-004-0024 | 1934-06-01 | dup |
| OWP-2012-004-0025 | 2012-07-01 | dup |
| OWP-2012-004-0026 | 2012-07-15 |   |
| OWP-2012-004-0027 | 2012-07-25 |   |
| OWP-2012-004-0028 | 2012-07-28 | cracked corner |
| OWP-2012-004-0029 | 2012-08-10 | for the paper |
| OWP-2012-004-0030 | 2012-08-21 | cracked corner |
| OWP-2012-004-0031 | 2012-08-25 | Linden St. |
| OWP-2012-004-0032 | 2012-08-30 | 9/24 job |
| OWP-2012-004-0033 | 2012-09-08 | 9/24 job |
| OWP-2012-004-0034 | 2012-09-09 | 9/24 job |
| OWP-2012-004-0035 | 2012-09-14 |   |
| OWP-2012-004-0036 | 2012-09-27 |   |
| OWP-2012-004-0037 | 2012-10-04 | 9/24 job |
| OWP-2012-004-0038 | 2012-10-11 | cracked corner |
| OWP-2012-004-0039 | 2012-10-12 | Linden St. |
| OWP-2012-004-0040 | 2012-10-28 | dark |
| OWP-2012-004-0041 | 2012-11-03 | cracked corner |
| OWP-2012-004-0042 | 2012-11-12 |   |
| OWP-2012-004-0043 | 2012-11-15 |   |
| OWP-2012-004-0044 | 2012-11-25 | 9/24 job |
| OWP-2012-004-0045 | 2012-12-05 | dup |
| OWP-2012-004-0046 | 2012-12-07 |   |
| OWP-2012-004-0047 | 2012-12-20 |   |
| OWP-2012-004-0048 | 2012-12-24 | dark |
| OWP-2012-004-0049 | 13-6 | Linden St. |
| OWP-2012-004-0050 | 13-7 |   |
| OWP-2012-004-0051 | 13-22 | cracked corner |
| OWP-2012-004-0052 | 13-26 |   |
| OWP-2012-004-0053 | 14-13 | for the paper |
| OWP-2012-004-0054 | 14-15 | Linden St. |
| OWP-2012-004-0055 | 14-21 | cracked corner |
| OWP-2012-004-0056 | 14-30 |   |
| OWP-2012-004-0057 | 15-4 | dup |
| OWP-2012-004-0058 | 15-10 | cracked corner |
| OWP-2012-004-0059 | 15-16 |   |

… (5 more rows in the original file)

## archive\_storage\_log.txt

[Open the file](inputs/archive_storage_log.txt) · text, 2 KB

```
ARCHIVE STORAGE LOG - kept by Infrastructure (M. Davis from 2019, earlier entries T. Hunter)

2012-02-06  ARCHSRV1 in service. Archives starts making an md5 manifest for each accession as it arrives.
2017-11-13  Writing archive server to LTO-6, drive TL-2, set of two cartridges. ARC601 = accessions 2009 to 2014, ARC602 = 2015 to 2017.
2017-11-16  ARC601 and ARC602 written and read back against source, no differences. One set only. Stored in Records vault, HQ.
2018-01-22  ARCHSRV1 replaced by ARCH-NAS1 (two volumes, 12 TB raw each, RAID 5). All files moved, spot check of 50 files good.
            vol1: 2009-002 2013-011 2014-008 2016-005 2016-009 2017-001 and access copies
            vol2: 2010-006 2012-004 2014-003 2015-009
2018-03-19  2018-002 added to vol2. Archives asks whether new accessions go to tape. Deferred, no budget for media.
2018-10-01  2018-007 added to vol2.
2019-05-07  Archives ran metadata embed job on 2012-004 and 2013-011. Lost the share at 2013-011 when the switch was rebooted. Archives said the rest could wait.
2019-07-29  2019-003 added to vol2.
2020-02-03  _working folder opened on vol1 for the 75th anniversary newsletter and for drawing requests. Not backed up.
2021-02-13  vol2 disk 3 failed. Hot spare picked up, rebuild started 22:40.
2021-02-14  vol2 disk 1 read errors during rebuild. Controller completed rebuild, 41 stripes flagged inconsistent and rewritten. Volume mounted clean. No user complaints. Ticket closed.
2021-03-08  Offsite drives OFF-1 and OFF-2 (2 TB USB, FAT32 so the Macs at Loveland can open them) erased and filled again from ARCH-NAS1 masters folders.
2021-03-10  Offsite copy finished with some errors, console closed before they were saved. Drives back to Loveland Operations Center, 14 miles.
2022-02-21  2022-001 added to vol1. Later accessions also to vol1. Offsite drives not refreshed since 2021.
2025-11-04  ARCH-NAS1 lease and vendor support both end 2026-04-30. Lessor collects the unit 1 May and erases it.
2025-12-18  Infrastructure standard IS-14: LTO-6 is read only from 1 January 2026. No new sets to be written on TL-2.
2026-01-12  Reading ARC601 and ARC602 on TL-2 for January inventory. Drive is working, support contract lapsed.
2026-01-20  Inventory done. ARCH-NAS1, tapes and offsite drives all read in full, file lists sent to Archives.
2026-01-27  Two 8 TB USB drives received, still boxed, on shelf 4 in the server room.
```

## digicat\_export\_2026-02-03.csv

[Open the file](inputs/digicat_export_2026-02-03.csv) · CSV table, 95 KB

| rec\_no | cat\_id | accession | title | date\_text | creator | subjects | extent | rights | digitized | remarks | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 2009.2.1 | 2009-002 | Camp 2, Rawah Dam, cofferdam, view east | June 4, 1951 | L. Tierney | Construction workers | 1 photograph | Open | 2009-06-15 |   | active |
| 1003 | 2009.2.2 | 2009-002 | Rawah Dam, east abutment, night shift, view downstream | 8/27/46 | L. Tierney | Construction workers | 1 photograph | Open | 2009-06-15 |   | active |
| 1004 | 2009.2.3 | 2009-002 | Rawah Dam, survey party, view downstream | February 8, 1950 | L. Tierney | Dams | 1 photograph | Open | 2009-06-15 |   | active |
| 1006 | 2009.2.4 | 2009-002 | Camp 2, Rawah Dam, night shift, view downstream | circa 1950 | L. Tierney | Dams;Rawah Dam;Construction | 1 photograph |   | 2009-06-15 |   | active |
| 1007 | 2009.2.5 | 2009-002 | Rawah Dam, form setting crew, view downstream | 1947 | Tierney, L. | Dams;Construction workers | 1 photograph | Open | 2009-06-15 |   | active |
| 1008 | 2009.2.6 | 2009-002 | Rawah Dam, keyway excavation, view downstream | 1949 | Bureau photographer L. Tierney | Construction;Dams | 1 photograph | Open | 2009-06-15 |   | active |
| 1009 | 2009.2.7 | 2009-002 | Rawah Dam, cofferdam, view east | August 12, 1950 | L. Tierney | Construction workers; Dams | 1 photograph |   | 2009-06-15 |   | active |
| 1010 | 2009.2.8 | 2009-002 | Rawah Dam, spillway, survey party, view south | May 24, 1949 | Bureau photographer L. Tierney | Rawah Dam | 1 photograph | Open | 2009-06-15 |   | active |
| 1011 | 2009.2.9 | 2009-002 | Rawah Dam, grout gallery entrance, view upstream | November 14, 1950 | L. Tierney | Rawah Dam;CONSTRUCTION WORKERS | 1 photograph | Open | 2009-06-15 |   | active |
| 1012 | 2009.2.10 | 2009-002 | Camp 2, Rawah Dam, winter shutdown, view upstream | 1947 | Bureau photographer L. Tierney | Construction workers;Dams;RAWAH DAM | 1 photograph | Open | 2009-06-15 |   | active |
| 1013 | 2009.2.11 | 2009-002 | Rawah Dam, bedrock cleanup, view upstream | Dec. 1947 | Tierney, L. | Construction;Construction workers | 1 photograph |   | 2009-06-15 |   | active |
| 1014 | 2009.2.12 | 2009-002 | Rawah Dam, concrete pour, view east | 8/3/48 | Bureau photographer L. Tierney | Dams; Construction workers; construction | 1 photograph |   | 2009-06-15 |   | active |
| 1016 | 2009.2.13 | 2009-002 | Rawah Dam, east abutment, night shift, view south | Aug. 1947 | Bureau photographer L. Tierney | Dams;Construction workers | 1 photograph | Open | 2009-06-16 |   | active |
| 1018 | 2009.2.14 | 2009-002 | Rawah Dam, east abutment, night shift, view east | Fall 1950 | L. Tierney | Construction | 1 photograph |   | 2009-06-16 |   | active |
| 1019 | 2009.2.15 | 2009-002 | Rawah Dam, survey party, view south | May 1950 | Bureau photographer L. Tierney | Dams;Construction;Construction workers | 1 photograph | Open | 2009-06-16 |   | active |
| 1021 | 2009.2.16 | 2009-002 | Rawah Dam, east abutment, grout gallery entrance, view downstream | 10/7/47 | Bureau photographer L. Tierney | Construction workers;Dams | 1 photograph | Open | 2009-06-16 |   | active |
| 1023 | 2009.2.17 | 2009-002 | Rawah Dam, spillway, winter shutdown, view upstream | 12/9/51 | Tierney, L. | Construction; dams | 1 photograph | Open | 2009-06-16 |   | active |
| 1024 | 2009.2.18 | 2009-002 | Rawah Dam, concrete pour, view upstream | before 1951 | Bureau photographer L. Tierney | Dams; Construction workers; Rawah Dam | 1 photograph | Open | 2009-06-16 |   | active |
| 1025 | 2009.2.19 | 2009-002 | Camp 2, Rawah Dam, cableway tower, view north | undated | Bureau photographer L. Tierney | Rawah Dam;Construction workers;Construction | 1 photograph | Open | 2009-06-16 |   | active |
| 1026 | 2009.2.20 | 2009-002 | Camp 2, Rawah Dam, high-line bucket, view north | 1940s | Tierney, L. | Construction;Dams;Construction workers | 1 photograph | Open | 2009-06-16 |   | active |
| 1027 | 2009.2.21 | 2009-002 | Rawah Dam, keyway excavation, view north | ca. 1946 | L. Tierney | Rawah Dam; Dams; Construction | 1 photograph | Open | 2009-06-16 |   | active |
| 1029 | 2009.2.22 | 2009-002 | Rawah Dam, east abutment, survey party, view south | Jun. 1951 | Tierney, L. | Construction workers | 1 photograph | Open | 2009-06-16 |   | active |
| 1030 | 2009.2.23 | 2009-002 | Rawah Dam, grout gallery entrance, view downstream | February 19, 1951 | Tierney, L. | Rawah Dam; Construction workers; Construction | 1 photograph | Open | 2009-06-16 |   | active |
| 1031 | 2009.2.24 | 2009-002 | Rawah Dam, east abutment, high-line bucket, view south | 10/17/46 | L. Tierney | Dams;Rawah Dam;Construction | 1 photograph | Open | 2009-06-16 |   | active |
| 1032 | 2009.2.25 | 2009-002 | Rawah Dam, spillway, grout gallery entrance, view south | 8/13/51 | Bureau photographer L. Tierney | Rawah Dam; Construction; Construction workers | 1 photograph | Open | 2009-06-16 |   | active |
| 1033 | 2009.2.26 | 2009-002 | Rawah Dam, spillway, keyway excavation, view east | 1946 | Tierney, L. | Rawah Dam;Dams | 1 photograph |   | 2009-06-16 |   | active |
| 1035 | 2009.2.27 | 2009-002 | Rawah Dam, form setting crew, view east | Aug. 1946 | L. Tierney | Construction workers; Rawah Dam; DAMS | 1 photograph | Open | 2009-06-17 |   | active |
| 1036 | 2009.2.28 | 2009-002 | Camp 2, Rawah Dam, keyway excavation, view south | 1950 | L. Tierney | Construction; Rawah Dam | 1 photograph | Open | 2009-06-17 |   | active |
| 1037 | 2009.2.29 | 2009-002 | Camp 2, Rawah Dam, winter shutdown, view downstream | 1940s | L. Tierney | Rawah Dam; Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1038 | 2009.2.30 | 2009-002 | Rawah Dam, east abutment, grout gallery entrance, view west | May 24, 1949 | Bureau photographer L. Tierney | Construction workers; Dams; Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1039 | 2009.2.31 | 2009-002 | Rawah Dam, east abutment, high-line bucket, view downstream | Aug. 1950 | Bureau photographer L. Tierney | Dams | 1 photograph |   | 2009-06-17 |   | active |
| 1041 | 2009.2.32 | 2009-002 | Camp 2, Rawah Dam, concrete pour, view downstream | ca. 1950 | Bureau photographer L. Tierney | Rawah Dam ;CONSTRUCTION | 1 photograph |   | 2009-06-17 |   | active |
| 1042 | 2009.2.33 | 2009-002 | Rawah Dam, night shift, view south | ca. 1948 | Bureau photographer L. Tierney | Rawah Dam;Construction;Construction workers | 1 photograph | Open | 2009-06-17 |   | active |
| 1044 | 2009.2.34 | 2009-002 | Rawah Dam, spillway, form setting crew, view east | 1948 | L. Tierney | Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1045 | 2009.2.35 | 2009-002 | Rawah Dam, east abutment, keyway excavation, view upstream | 1946 | Tierney, L. | Rawah Dam;Dams;Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1046 | 2009.2.36 | 2009-002 | Rawah Dam, east abutment, night shift, view north | July 19, 1947 | Tierney, L. | Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1047 | 2009.2.37 | 2009-002 | Camp 2, Rawah Dam, form setting crew, view west | ca. 1947 | Tierney, L. | Construction; rawah dam | 1 photograph | Open | 2009-06-17 |   | active |
| 1048 | 2009.2.38 | 2009-002 | Rawah Dam, bedrock cleanup, view north | c. 1949 | L. Tierney | Dams | 1 photograph | Open | 2009-06-17 |   | active |
| 1049 | 2009.2.39 | 2009-002 | Rawah Dam, batch plant, view south | Apr. 1949 | Bureau photographer L. Tierney | Construction workers;Dams;Construction | 1 photograph |   | 2009-06-17 |   | active |
| 1050 | 2009.2.40 | 2009-002 | Camp 2, Rawah Dam, concrete pour, view downstream | 1948-1950 | L. Tierney | Construction workers;Dams | 1 photograph | Open | 2009-06-17 |   | active |
| 1051 | 2009.2.41 | 2009-002 | Rawah Dam, survey party, view north | February 13, 1950 | Bureau photographer L. Tierney | Construction | 1 photograph | Open | 2009-06-17 |   | active |
| 1052 | 2009.2.42 | 2009-002 | Rawah Dam, east abutment, concrete pour, view west | September 8, 1946 | Bureau photographer L. Tierney | Construction workers; Rawah Dam | 1 photograph | Open | 2009-06-17 |   | active |
| 1053 | 2009.2.43 | 2009-002 | Camp 2, Rawah Dam, cofferdam, view north | February 13, 1947 | L. Tierney | Dams; Rawah Dam; Construction workers | 1 photograph | Open | 2009-06-18 |   | active |
| 1054 | 2009.2.44 | 2009-002 | Camp 2, Rawah Dam, concrete pour, view upstream | 1949 | Tierney, L. | Construction workers | 1 photograph | Open | 2009-06-18 |   | active |
| 1055 | 2009.2.45 | 2009-002 | Rawah Dam, spillway, winter shutdown, view east | 1950 | L. Tierney | Rawah Dam;Construction;Dams | 1 photograph | Open | 2009-06-18 |   | active |
| 1056 | 2009.2.46 | 2009-002 | Rawah Dam, spillway, form setting crew, view west | 1949? | Tierney, L. | rawah dam | 1 photograph |   | 2009-06-18 |   | active |
| 1057 | 2009.2.47 | 2009-002 | Rawah Dam, form setting crew, view downstream | n.d. | Tierney, L. | Construction | 1 photograph | Open | 2009-06-18 |   | active |
| 1058 | 2009.2.48 | 2009-002 | Rawah Dam, grout gallery entrance, view south | March 24, 1946 | L. Tierney | Dams | 1 photograph | Open | 2009-06-18 |   | active |
| 1059 | 2010.6.1 | 2010-006 | Comanche Flats Dam - spillway profile | Spring 1948 | Engineering Department | Outlet works; Engineering drawings; Penstocks | 1 sheet, E size | Open | 2010-09-20 |   | active |
| 1060 | 2010.6.2 | 2010-006 | Rawah Dam - valve chamber | Apr. 1951 | Engineering Dept. | Dams;Penstocks | 2 sheets, E size | Open | 2010-09-20 |   | active |
| 1061 | 2010.6.3 | 2010-006 | Dunraven Dam - gate tower details | 1/24/51 | Eng. Dept | Penstocks ;dams | 2 sheets, E size |   | 2010-09-20 |   | active |
| 1063 | 2010.6.4 | 2010-006 | Dunraven Dam - general arrangement | circa 1934 | Eng. Dept | Outlet works | 1 sheet, E size | Open | 2010-09-20 |   | active |
| 1065 | 2010.6.5 | 2010-006 | Dunraven Dam - abutment sections | 2/3/52 | Eng. Dept | Dams | 1 sheet, D size | Open | 2010-09-20 |   | active |
| 1066 | 2010.6.6 | 2010-006 | Lone Pine Diversion - valve chamber | ca. 1950 | Eng. Dept | Dams;Engineering drawings | 1 sheet, E size | Open | 2010-09-20 |   | active |
| 1068 | 2010.6.7 | 2010-006 | Dunraven Dam - abutment sections | January 5, 1943 | Eng. Dept | Outlet works;Engineering drawings | 2 sheets, D size | Open | 2010-09-20 |   | active |
| 1069 | 2010.6.8 | 2010-006 | Lone Pine Diversion - hoist arrangement | 3/27/43 | Eng. Dept | Engineering drawings;Dams;Penstocks | 2 sheets, D size | Open | 2010-09-20 |   | active |
| 1070 | 2010.6.9 | 2010-006 | Dunraven Dam - hoist arrangement | before 1936 | Eng. Dept | engineering drawings; Outlet works | 1 sheet, E size | Open | 2010-09-20 |   | active |
| 1071 | 2010.6.10 | 2010-006 | Headquarters Building - elevations | 1938? | Engineering Dept. | Penstocks; Outlet works; Dams | 2 sheets, D size |   | 2010-09-20 |   | active |
| 1072 | 2010.6.11 | 2010-006 | Comanche Flats Dam - gate tower details | Dec. 1943 | Engineering Dept. | Penstocks; Engineering drawings; Outlet works | 2 sheets, E size |   | 2010-09-20 |   | active |

… (526 more rows in the original file)

## embed\_job\_2019-05.log

[Open the file](inputs/embed_job_2019-05.log) · log, 18 KB

```
2019-05-07 09:03:58 START iptc_embed  operator=fortega  source=DigiCat export 2019-05-06
2019-05-07 09:03:58 INFO  writes title, creator, date, credit line and object ID to the IPTC/XMP header; image data not rewritten
2019-05-07 09:03:59 INFO  queue: 2012-004 (64 files), 2013-011 (52 files)
2019-05-07 09:04:20 OK    /vol2/masters/2012-004/neg_1-3.tif before=7bd008187f58bd8a062b1b4623ca0e41 after=ed9fb9fa6c5212cf2f81fd45ebe899c2 bytes 58481171 -> 58486425
2019-05-07 09:04:24 OK    /vol2/masters/2012-004/neg_1-18.tif before=8829464661e7ddd6055da9853ea8c93a after=6f45a59cbb3d681d43ec79aa785140ee bytes 58423326 -> 58430331
2019-05-07 09:04:31 OK    /vol2/masters/2012-004/neg_1-27.tif before=ea9d65bcf16e9e729f2fbfe74d3429af after=15759d567369f1618d338663d2b70bfc bytes 57727689 -> 57732404
2019-05-07 09:04:40 OK    /vol2/masters/2012-004/neg_1-30.tif before=c98986ec60705c3760d6504620fba080 after=78a64cb3ca9f35daca6de8d5a6c4dc01 bytes 57678050 -> 57686088
2019-05-07 09:04:50 OK    /vol2/masters/2012-004/neg_2-7.tif before=2d1a4688ed4fc3a24c06bcf9f325de88 after=8607ac8e541df5765e491f75019d57d3 bytes 57651689 -> 57659377
2019-05-07 09:05:00 OK    /vol2/masters/2012-004/neg_2-8.tif before=091a9f4be6e849e88a6c082f34676399 after=39692ad02322548f16b9b20874b2e76c bytes 57745631 -> 57753619
2019-05-07 09:05:12 OK    /vol2/masters/2012-004/neg_2-9.tif before=8e673e3ebdaf7bf92df00076bc70dfcb after=b2fe2003b289abc7ca228980da42cd56 bytes 58145810 -> 58152921
2019-05-07 09:05:26 OK    /vol2/masters/2012-004/neg_2-14.tif before=594b944d9b70c9567420f137ae8b121f after=1af19f0d0f5b59df6600faf5433f32b3 bytes 57471063 -> 57479135
2019-05-07 09:05:33 OK    /vol2/masters/2012-004/neg_3-13.tif before=44e874561a44380a8c3ed4670639146e after=a355cc2f04ee02ad640958ff06f79c85 bytes 57720806 -> 57725418
2019-05-07 09:05:41 OK    /vol2/masters/2012-004/neg_3-16.tif before=4fb732ba6145dfd6780564e524bf5ac4 after=c9db6599c8f23d5aedfe7b1ddd32e6f9 bytes 57468905 -> 57473005
2019-05-07 09:05:46 OK    /vol2/masters/2012-004/neg_3-22.tif before=962617c60ff2a5339441e37c88de796c after=2820343b4c8ef68ff491a15c98d91705 bytes 57930668 -> 57935656
2019-05-07 09:05:57 OK    /vol2/masters/2012-004/neg_3-35.tif before=3dffa1fcc28337b2e97f9c8f7fafcc12 after=0637ffcef6a9b705e005b5b968248f49 bytes 58117527 -> 58123789
2019-05-07 09:06:09 OK    /vol2/masters/2012-004/neg_4-5.tif before=0763f233f0cf38dc3fdf9edba2f602b4 after=55383efd3a99d308865a8e28e24c7884 bytes 57898969 -> 57906079
2019-05-07 09:06:22 OK    /vol2/masters/2012-004/neg_4-6.tif before=ddf10545e6cf9dfb52fa5d7a7d538683 after=00a25081b6318e1598611af5cf5d252d bytes 58163711 -> 58171887
2019-05-07 09:06:31 OK    /vol2/masters/2012-004/neg_4-10.tif before=e3d2f3a251cee3d0f06ef988f96ece88 after=184c9684cb50c30f0699b2330d3b14f1 bytes 58643445 -> 58649155
2019-05-07 09:06:39 OK    /vol2/masters/2012-004/neg_4-18.tif before=27a1b2149375c6c7db82a044c1875be9 after=d81307231147ef666c5898d72baac722 bytes 58468696 -> 58472932
2019-05-07 09:06:48 OK    /vol2/masters/2012-004/neg_5-4.tif before=bfab9bd42241d7ef1079c4ef1f8cec14 after=a3ede328d1c90b6d7d20548613a857fb bytes 57359078 -> 57365467
2019-05-07 09:07:01 OK    /vol2/masters/2012-004/neg_5-10.tif before=67f952f122bd5f4999f26804bbbb7989 after=53806427be6060c0576bd89fbd7fd4c1 bytes 58684645 -> 58692505
2019-05-07 09:07:06 OK    /vol2/masters/2012-004/neg_5-20.tif before=57bbe535f9672e7f8d9d68be2f7c52ca after=3064aa73eaf60e8b1344325226a0148f bytes 57698541 -> 57704549
2019-05-07 09:07:18 OK    /vol2/masters/2012-004/neg_5-23.tif before=092e1d61c4e03d4dc771300c89657c05 after=0aa9475d256dfb63c81ab32fde2b052e bytes 57369983 -> 57376991
2019-05-07 09:07:22 OK    /vol2/masters/2012-004/neg_6-16.tif before=7e37849bdfe6d959382f88c9c73e5166 after=9150cb96f28ebb96c0f472f78d9058c9 bytes 58789449 -> 58795310
2019-05-07 09:07:34 OK    /vol2/masters/2012-004/neg_6-20.tif before=57a6297f3545963e1c409a2a3b023a2f after=ea4f0241a1b63178bb3977bb3f9e25a8 bytes 57266340 -> 57271113
2019-05-07 09:07:43 OK    /vol2/masters/2012-004/neg_6-28.tif before=0f6f8c1887a904511e941533df552a3d after=df43834c1a6977a33add9e802b49df42 bytes 57298557 -> 57306152
2019-05-07 09:07:50 OK    /vol2/masters/2012-004/neg_6-34.tif before=5e452f88519f8feabf86dbbf8a263947 after=e5cbcdfa573380debc31283cde780c7f bytes 57981146 -> 57985936
2019-05-07 09:07:57 OK    /vol2/masters/2012-004/neg_7-1.tif before=899b3dd9ce8d0fbfb0480628477416b2 after=8c13a9748d30e681d111d31b3c7e0d2b bytes 57867956 -> 57875431
2019-05-07 09:08:01 OK    /vol2/masters/2012-004/neg_7-15.tif before=8e3424c707624818f68d04edccdc5fd8 after=2d41df6795b16a8b66ce09a55a730ba2 bytes 57708137 -> 57716271
2019-05-07 09:08:15 OK    /vol2/masters/2012-004/neg_7-25.tif before=964818023c8690317c2825f28a7996d3 after=ca8ccd59c063beb2b061088a4f14af10 bytes 57681653 -> 57687093
2019-05-07 09:08:21 OK    /vol2/masters/2012-004/neg_7-28.tif before=6b0a07f8d25cf979c9237f57f5b7b8e4 after=5dc469ffc20e52c8e58a585bb0763178 bytes 57758701 -> 57765258
2019-05-07 09:08:33 OK    /vol2/masters/2012-004/neg_8-10.tif before=d1c6dc30a04794ba0f0ecbe09bdd9a53 after=1cefcdaf9e5ff242459bca26b3fe72fe bytes 57451883 -> 57457177
2019-05-07 09:08:37 OK    /vol2/masters/2012-004/neg_8-21.tif before=bffb01d786bd166523b65e35a59590db after=bcc090f449ea12d8815f05f0a10e2709 bytes 57323988 -> 57332140
2019-05-07 09:08:41 OK    /vol2/masters/2012-004/neg_8-25.tif before=81bb4af997b7bfaba213c70e09b1be52 after=f372af3a27582eff144d5b0bc64ba2da bytes 57523573 -> 57531044
2019-05-07 09:08:54 OK    /vol2/masters/2012-004/neg_8-30.tif before=5eae50cdbc2c6d166a178c452ce24004 after=3ed618afafcc0f77d60dcbb3d35bc321 bytes 58131426 -> 58138375
2019-05-07 09:09:08 OK    /vol2/masters/2012-004/neg_9-8.tif before=0fb9570219426c7e636ec04bce9f4b2d after=944ffe58b2d2884f59d426da9ec18058 bytes 57696199 -> 57700703
2019-05-07 09:09:14 OK    /vol2/masters/2012-004/neg_9-9.tif before=972260ea97396df3a678ee393da3456f after=1b6aa66a7c40e8de532d01e4f46f2bae bytes 58207794 -> 58212727
2019-05-07 09:09:18 OK    /vol2/masters/2012-004/neg_9-14.tif before=a818b4118b9250143fe6a986e6832a06 after=fc8a721ba9089ce1a65792e2e070c9de bytes 58262152 -> 58269885
2019-05-07 09:09:25 OK    /vol2/masters/2012-004/neg_9-27.tif before=7c46a01576ad1e13019f36f3032ca3e2 after=ffb31ad147fc8ee3fd4e8ce5ff99b658 bytes 57889097 -> 57893408
2019-05-07 09:09:38 OK    /vol2/masters/2012-004/neg_10-4.tif before=c12862ddc4e3e85a91ef20c07d8be224 after=eb7fa984b64e26c3378b65d72402ba5c bytes 57527090 -> 57532816
2019-05-07 09:09:44 OK    /vol2/masters/2012-004/neg_10-11.tif before=132e762c6ec96e5713eef62e6caf279d after=ffcd9b9c3186c8b0be5f7846d52deb0a bytes 58391777 -> 58398052
2019-05-07 09:09:56 OK    /vol2/masters/2012-004/neg_10-12.tif before=178534a570a3b07bcc22da2d8007cd01 after=4413d64c589583eac7f3182775b5fe82 bytes 58486353 -> 58493349
2019-05-07 09:10:01 OK    /vol2/masters/2012-004/neg_10-28.tif before=49a515af8a357b5d43896a4ca67c2c8e after=5d7feffd9fe31612bdc0e24c69d281ca bytes 57862340 -> 57870352
2019-05-07 09:10:09 OK    /vol2/masters/2012-004/neg_11-3.tif before=5f0d315b3a7b2417aa2c5ba68d6d3e19 after=ab9b4887b5d4da1ff0258c95f38ca9b6 bytes 57623744 -> 57629261
2019-05-07 09:10:15 OK    /vol2/masters/2012-004/neg_11-12.tif before=c3ce663de01b5294bf6330617a8f1eeb after=62654fb1e2f96155ba25cfe4c0ef1003 bytes 58434842 -> 58440998
2019-05-07 09:10:21 OK    /vol2/masters/2012-004/neg_11-15.tif before=c72760d6d4d1c1e90e911bdda3a7040b after=f2e9e76c2798a4109cd694a51930977f bytes 58633197 -> 58637632
2019-05-07 09:10:27 OK    /vol2/masters/2012-004/neg_11-25.tif before=2f675a5b2ead45d23e29bc0cb90e61b6 after=b03a33e9fb42cdeece6dda2c85614cc5 bytes 58250854 -> 58257435
2019-05-07 09:10:40 OK    /vol2/masters/2012-004/neg_12-5.tif before=6625ee26a757bc36d114d46dc9d4c79e after=06d42d0ecf332976893093f14cf70bb7 bytes 57744653 -> 57748909
2019-05-07 09:10:46 OK    /vol2/masters/2012-004/neg_12-7.tif before=f4b01f2a907f245c671c4d7a143d4262 after=5ef789504f68af6404040c0accd41e3e bytes 57409152 -> 57415931
2019-05-07 09:11:00 OK    /vol2/masters/2012-004/neg_12-20.tif before=689f8ba5b99fc40fccc29276c0f8efb7 after=9a3b521feba1a79f93195c058ad74c39 bytes 57802909 -> 57808412
2019-05-07 09:11:10 OK    /vol2/masters/2012-004/neg_12-24.tif before=a1e38531c366aa7dd72505ca27db973a after=fcb2c42d414af4e5e6f348ed63c9ac05 bytes 57444750 -> 57450755
2019-05-07 09:11:18 OK    /vol2/masters/2012-004/neg_13-6.tif before=0bf5dc74ccfdd030b60b8aed97c7cd36 after=c6d36df83eb2351702a3f359119e336f bytes 58036048 -> 58043892
2019-05-07 09:11:24 OK    /vol2/masters/2012-004/neg_13-7.tif before=c95c988f8467ddbd71d515ad44170b46 after=1c5bb42e4da813033a8568f96bb2f44a bytes 57713031 -> 57719293
2019-05-07 09:11:31 OK    /vol2/masters/2012-004/neg_13-22.tif before=197d06b7b2950dcdc025c0971fc02148 after=cafdca1972c427e944e1c5c0942843ed bytes 57900425 -> 57905322
2019-05-07 09:11:40 OK    /vol2/masters/2012-004/neg_13-26.tif before=a182a06ce9b33619f9b57f1ddd75bc6b after=649322d161374a6b0e23517f0a616f31 bytes 57349847 -> 57355762
2019-05-07 09:11:51 OK    /vol2/masters/2012-004/neg_14-13.tif before=067b5931fb07146dd4725b5e9f1ce5a4 after=c95db59bc3b4bd5cd2fa1a10c9cd0fa4 bytes 58066024 -> 58072849
2019-05-07 09:12:04 OK    /vol2/masters/2012-004/neg_14-15.tif before=b79701d3e3ebfe4b0119936378917893 after=63b5cf0d1c6f2fa406e8a660bd5d6433 bytes 57822088 -> 57826494
2019-05-07 09:12:18 OK    /vol2/masters/2012-004/neg_14-21.tif before=5c5428ad99dcd36507a4f5c51fe1630b after=76006eedf939a583163ab9ba333f148c bytes 57323783 -> 57330158
2019-05-07 09:12:30 OK    /vol2/masters/2012-004/neg_14-30.tif before=8a864374a4fab3cadc6d06b8ffa730aa after=c9c65474cd504cdaefd40393fda0c51f bytes 58316425 -> 58320941
2019-05-07 09:12:40 OK    /vol2/masters/2012-004/neg_15-4.tif before=b7a098c94d35bb1d530668fcd39234d7 after=42de771220b90b0055a02cc05dfdad5a bytes 57821540 -> 57828735
2019-05-07 09:12:47 OK    /vol2/masters/2012-004/neg_15-10.tif before=513c7971f5bb8184b95aba823b24b47e after=0d028a001504377fe69db23aba189763 bytes 57200883 -> 57205880
2019-05-07 09:12:57 OK    /vol2/masters/2012-004/neg_15-16.tif before=b690b1ed59ec94f494ac0b077985e4b1 after=35d21fd0548283342763b0c079426631 bytes 57615740 -> 57622695
2019-05-07 09:13:08 OK    /vol2/masters/2012-004/neg_15-19.tif before=db4ae96918f53731753f4d85e7823212 after=088813fa4f11f682fce673a5a4b7cfe1 bytes 57470459 -> 57477535
2019-05-07 09:13:21 OK    /vol2/masters/2012-004/neg_16-7.tif before=523576bf47d00ffd4b7931179ce489b5 after=36e89e5f40299ba19e482381f095deac bytes 57880659 -> 57888454
2019-05-07 09:13:33 OK    /vol2/masters/2012-004/neg_16-10.tif before=b32bad2a475752a6707c077f18269e5a after=3f619e9190d31141fb16a685b2bb9800 bytes 57920861 -> 57927353
2019-05-07 09:13:39 OK    /vol2/masters/2012-004/neg_16-19.tif before=a97fdc641430502aa255d95e250b56c2 after=30ef4166f453d355354ded1ddfc51d98 bytes 57571480 -> 57575394
2019-05-07 09:13:48 OK    /vol2/masters/2012-004/neg_16-26.tif before=ca939a17196bd711f5133c880790fcf2 after=37e4f8677ec22d05a894a9b9cc9e2583 bytes 58031734 -> 58036275
2019-05-07 09:13:54 OK    /vol1/masters/2013-011/owp_2013-011_0001_001.tif before=a32b468735896d79f8994b0aa170130f after=03e01a552cb0000c98783d9f23625548 bytes 86198440 -> 86204252
2019-05-07 09:14:01 OK    /vol1/masters/2013-011/owp_2013-011_0002_001.tif before=444bf6d26f31430500bef0f1dc771ea7 after=70e893c9cee288cd6d335ff9736c115a bytes 85137879 -> 85143111
2019-05-07 09:14:10 OK    /vol1/masters/2013-011/owp_2013-011_0003_001.tif before=6ff4912f9f1106b2d33c48c862d4e188 after=12126bf1eb0a97198e0ffebc0f7ff080 bytes 87679681 -> 87684216
2019-05-07 09:14:16 OK    /vol1/masters/2013-011/owp_2013-011_0004_001.tif before=9a2b565ae4c82816f3772c75b34993e3 after=7cb94f8c60cb8e17e9d22cccedef914a bytes 86023477 -> 86029688
2019-05-07 09:14:29 OK    /vol1/masters/2013-011/owp_2013-011_0005_001.tif before=b7ba5fc77ddbf49aae0c32ed5783e069 after=74b1dc16d6310d7a1de426f40ec28bf4 bytes 85335884 -> 85340369

… (the rest is in the original file)
```

## originals\_inventory.xlsx

[Open the file](inputs/originals_inventory.xlsx) · Excel workbook, 26 KB

**Sheet: Originals**

| object | carrier | status | location | condition | A-D strip | checked | note |
|---|---|---|---|---|---|---|---|
| OWP-2009-002-0001 | paper | Held | Vault A, bay 3 | good |   | 2025-09-19 |   |
| OWP-2009-002-0002 | paper | Held | Vault A, bay 3 | good |   | 2025-10-13 |   |
| OWP-2009-002-0003 | paper | Held | Vault A, bay 3 | good |   | 2025-09-25 |   |
| OWP-2009-002-0004 | paper | Held | Vault A, bay 3 | good |   | 2025-10-01 |   |
| OWP-2009-002-0005 | paper | Held | Vault A, bay 3 | good |   | 2025-09-02 |   |
| OWP-2009-002-0006 | paper | Held | Vault A, bay 3 | good |   | 2025-10-21 |   |
| OWP-2009-002-0007 | paper | Held | Vault A, bay 3 | good |   | 2025-09-24 |   |
| OWP-2009-002-0008 | paper | Held | Vault A, bay 3 | good |   | 2025-10-25 |   |
| OWP-2009-002-0009 | paper | Held | Vault A, bay 3 | good |   | 2025-10-04 |   |
| OWP-2009-002-0010 | paper | Held | Vault A, bay 3 | good |   | 2025-10-17 |   |
| OWP-2009-002-0011 | paper | Held | Vault A, bay 3 | good |   | 2025-10-02 |   |
| OWP-2009-002-0012 | paper | Held | Vault A, bay 3 | good |   | 2025-10-27 |   |
| OWP-2009-002-0013 | paper | Held | Vault A, bay 3 | good |   | 2025-09-05 |   |
| OWP-2009-002-0014 | paper | Held | Vault A, bay 3 | good |   | 2025-10-17 |   |
| OWP-2009-002-0015 | paper | Held | Vault A, bay 3 | good |   | 2025-09-01 |   |
| OWP-2009-002-0016 | paper | Held | Vault A, bay 3 | good |   | 2025-10-12 |   |
| OWP-2009-002-0017 | paper | Held | Vault A, bay 3 | good |   | 2025-10-19 |   |
| OWP-2009-002-0018 | paper | Held | Vault A, bay 3 | good |   | 2025-09-02 |   |
| OWP-2009-002-0019 | paper | Held | Vault A, bay 3 | good |   | 2025-10-05 |   |
| OWP-2009-002-0020 | paper | Held | Vault A, bay 3 | good |   | 2025-09-23 |   |
| OWP-2009-002-0021 | paper | Held | Vault A, bay 3 | good |   | 2025-09-08 |   |
| OWP-2009-002-0022 | paper | Held | Vault A, bay 3 | good |   | 2025-09-22 |   |
| OWP-2009-002-0023 | paper | Held | Vault A, bay 3 | good |   | 2025-10-04 |   |
| OWP-2009-002-0024 | paper | Held | Vault A, bay 3 | good |   | 2025-10-16 |   |
| OWP-2009-002-0025 | paper | Held | Vault A, bay 3 | good |   | 2025-09-28 |   |
| OWP-2009-002-0026 | paper | Held | Vault A, bay 3 | good |   | 2025-09-08 |   |
| OWP-2009-002-0027 | paper | Held | Vault A, bay 3 | good |   | 2025-10-07 |   |
| OWP-2009-002-0028 | paper | Held | Vault A, bay 3 | good |   | 2025-09-06 |   |
| OWP-2009-002-0029 | paper | Held | Vault A, bay 3 | good |   | 2025-09-05 |   |
| OWP-2009-002-0030 | paper | Held | Vault A, bay 3 | good |   | 2025-09-02 |   |
| OWP-2009-002-0031 | paper | Held | Vault A, bay 3 | good |   | 2025-09-22 |   |
| OWP-2009-002-0032 | paper | Held | Vault A, bay 3 | good |   | 2025-10-19 |   |
| OWP-2009-002-0033 | paper | Held | Vault A, bay 3 | good |   | 2025-10-16 |   |
| OWP-2009-002-0034 | paper | Held | Vault A, bay 3 | good |   | 2025-10-20 |   |
| OWP-2009-002-0035 | paper | Held | Vault A, bay 3 | good |   | 2025-09-16 |   |
| OWP-2009-002-0036 | paper | Held | Vault A, bay 3 | good |   | 2025-10-10 |   |
| OWP-2009-002-0037 | paper | Held | Vault A, bay 3 | good |   | 2025-10-10 |   |
| OWP-2009-002-0038 | paper | Held | Vault A, bay 3 | good |   | 2025-10-28 |   |
| OWP-2009-002-0039 | paper | Held | Vault A, bay 3 | good |   | 2025-09-01 |   |
| OWP-2009-002-0040 | paper | Held | Vault A, bay 3 | good |   | 2025-10-03 |   |
| OWP-2009-002-0041 | paper | Held | Vault A, bay 3 | good |   | 2025-09-01 |   |
| OWP-2009-002-0042 | paper | Held | Vault A, bay 3 | good |   | 2025-09-01 |   |
| OWP-2009-002-0043 | paper | Held | Vault A, bay 3 | good |   | 2025-09-22 |   |
| OWP-2009-002-0044 | paper | Held | Vault A, bay 3 | good |   | 2025-09-17 |   |
| OWP-2009-002-0045 | paper | Held | Vault A, bay 3 | good |   | 2025-09-22 |   |
| OWP-2009-002-0046 | paper | Held | Vault A, bay 3 | good |   | 2025-09-25 |   |
| OWP-2009-002-0047 | paper | Held | Vault A, bay 3 | good |   | 2025-10-06 |   |
| OWP-2009-002-0048 | paper | Held | Vault A, bay 3 | good |   | 2025-09-22 |   |
| OWP-2010-006-0001 | linen | Held | Map room, drawer 1 | fair |   | 2025-10-15 |   |
| OWP-2010-006-0002 | linen | Held | Map room, drawer 1 | fair |   | 2025-10-07 |   |
| OWP-2010-006-0003 | linen | Held | Map room, drawer 1 | edge tears |   | 2025-10-28 |   |
| OWP-2010-006-0004 | linen | Held | Map room, drawer 1 | fair |   | 2025-10-28 |   |
| OWP-2010-006-0005 | linen | Held | Map room, drawer 1 | good |   | 2025-10-11 |   |
| OWP-2010-006-0006 | linen | Held | Map room, drawer 1 | good |   | 2025-10-12 |   |
| OWP-2010-006-0007 | linen | Held | Map room, drawer 1 | edge tears |   | 2025-10-24 |   |
| OWP-2010-006-0008 | linen | Held | Map room, drawer 1 | edge tears |   | 2025-10-17 |   |
| OWP-2010-006-0009 | linen | Held | Map room, drawer 2 | edge tears |   | 2025-10-28 |   |
| OWP-2010-006-0010 | linen | Held | Map room, drawer 2 | fair |   | 2025-10-24 |   |
| OWP-2010-006-0011 | linen | Held | Map room, drawer 2 | edge tears |   | 2025-10-03 |   |

… (489 more rows in the original file)

**Sheet: Vendor rates 2026**

| Platte River Media Conservation, Greeley - rates from 1 January 2026 | rate |
|---|---|
| Setup, charged once per format group per order | 300 |
| Sheet film up to 5 x 7 in., scan and stabilize, each | 85 |
| Aerial film 9 x 9 in., each frame | 140 |
| Drawings over 24 in. wide, each sheet | 110 |
| Open reel audio, per hour of running time or part hour, per reel | 185 |
| Compact cassette, per side (up to 60 min) | 185 |
| U-matic, per hour of running time or part hour, per tape | 410 |
| Tape baking, per tape | 220 |
| Sheet film, aerial film, drawings, open reel, cassette and U-matic are separate format groups. Prices include pickup and return, files on a loaner drive and checksums. |   |

**Sheet: Notes**

- Survey September-October 2025, F. Ortega.
- Born-digital accession 2024-002 and uncatalogued 2023-004 are not on this list.
- A-D strip readings taken with 24 hour exposure at room temperature.
- Map Room scanner (44 inch, grayscale, 400 ppi) was serviced in November 2025 and is available to Archives on Fridays.
- Archives has no playback equipment for tape of any kind. The last U-matic deck was surplused in 2020.

## scan\_nas\_2026-01.csv

[Open the file](inputs/scan_nas_2026-01.csv) · CSV table, 193 KB

| path | size\_bytes | modified | md5 | format | puid | detail |
|---|---|---|---|---|---|---|
| /vol1/\_working/2020/newsletter 75th/owp\_2009-002\_0009\_001 copy.tif | 87458938 | 2009-06-15 15:01:34 | 2308051a306b7caf0d6444aaef5e7e2f | TIFF | fmt/353 | 4883x5970 8-bit RGB uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2009-002\_0010\_001 copy.tif | 85220248 | 2009-06-15 15:45:24 | 507065d4480c606025789c27226b82ba | TIFF | fmt/353 | 4770x5955 8-bit RGB uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2009-002\_0023\_001 copy.tif | 85218915 | 2009-06-16 15:09:36 | dbf70ecb234f02f34d73eb2256613152 | TIFF | fmt/353 | 4762x5965 8-bit RGB uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2009-002\_0042\_001 copy.tif | 85954704 | 2009-06-18 09:25:00 | 106698e4d7ee4bb6713bbd291d96279d | TIFF | fmt/353 | 4775x6000 8-bit RGB uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2009-002\_0043\_001 copy.tif | 86144583 | 2009-06-18 09:29:02 | feae4e8697a2b5a719acc34f11392ab3 | TIFF | fmt/353 | 4839x5934 8-bit RGB uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2013-011\_0041\_001 web.jpg | 323165 | 2020-02-06 14:18:08 | 950d5243bade42f6e93cb1a51497cb44 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2013-011\_0043\_001 web.jpg | 117063 | 2020-02-21 14:31:08 | be8c917ca9c26af8ec8f9eeb5220a863 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2013-011\_0049\_001 web.jpg | 213582 | 2020-02-05 14:38:08 | 02f2639f384d463b5f81fa610308fc20 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0001\_001 copy.tif | 57162606 | 2019-07-15 09:50:51 | cf8b6587c9d2e8b9360ef28377de8f16 | TIFF | fmt/353 | 4788x5969 16-bit gray uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0004\_001 web.jpg | 267775 | 2020-02-13 14:55:08 | 935823496317298e9b3f9baf381d3a8b | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0007\_001 copy.tif | 57754494 | 2019-07-15 12:48:18 | a32675725bf3d944ebba87b1d29feebd | TIFF | fmt/353 | 4816x5996 16-bit gray uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0011\_001 web.jpg | 266269 | 2020-02-18 14:53:08 | 0a66f941a7039f334c6bbf0945b6c616 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0012\_001 copy.tif | 57157241 | 2019-07-15 14:57:07 | df49745502638797400d667e82a5a68d | TIFF | fmt/353 | 4789x5967 16-bit gray uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0014\_001 web.jpg | 108296 | 2020-02-18 14:11:08 | dd3fb37ca5862bad92b12f003a31635d | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0020\_001 copy.tif | 58002437 | 2019-07-16 10:15:01 | a3729fe89bc4af798c07fa974dfdc53d | TIFF | fmt/353 | 4852x5977 16-bit gray uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0020\_001 web.jpg | 374424 | 2020-02-12 14:38:08 | b9c40e29a58d0de15bb0744e51b07f6b | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0025\_001 copy.tif | 57959527 | 2019-07-16 12:43:30 | 6d811892d2a1109937105ef5a6e228ea | TIFF | fmt/353 | 4795x6043 16-bit gray uncompressed |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0029\_001 web.jpg | 217078 | 2020-02-19 14:29:08 | caf00c37dd5d1aae6f14ca87c3a4ca35 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/newsletter 75th/owp\_2019-003\_0037\_001 web.jpg | 278218 | 2020-02-19 14:53:08 | 3241b19e5736de6ab072c50bad6a83b0 | JPEG | fmt/43 | 1200 px long edge |
| /vol1/\_working/2020/svc\_request\_Long/owp\_2018-002\_0041\_002\_for dam safety.tif | 119687041 | 2018-03-08 13:44:14 | 4798c1f5c77862b4846ea076cf8b1fae | TIFF | fmt/353 | 8800x13600 8-bit gray uncompressed |
| /vol1/access/2009-002/OWP-2009-002-0001\_001.jpg | 596126 | 2009-06-29 10:09:50 | 3542656b3e531a0103a1fa4be2c41292 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0002\_001.jpg | 1122725 | 2009-06-25 10:56:16 | 5ea86954460888683e5e5a53a56d4123 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0003\_001.jpg | 894806 | 2009-07-05 11:21:19 | 2e39572e1d0377a80c3460ea904f11d1 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0004\_001.jpg | 1272296 | 2009-07-05 14:50:44 | 107efab7504515cec2ae652705d710a6 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0005\_001.jpg | 1076889 | 2009-06-25 15:33:51 | a1c97097dbc456df5b5ad182c0d21818 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0006\_001.jpg | 799850 | 2009-07-03 16:25:07 | d999416f90347a526890ccbeab60d85b | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0007\_001.jpg | 781863 | 2009-07-02 15:02:29 | 5ad5356fd142516c8c10b5d568298155 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0008\_001.jpg | 373225 | 2009-06-28 17:11:00 | 0280595e17dc24dae92fe29fb6a45d7f | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0009\_001.jpg | 706941 | 2009-07-01 17:32:34 | e73b341b7cb5cbae6794b0119bd12b89 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0010\_001.jpg | 1334480 | 2009-06-28 18:51:24 | e361951ffb5f2b4ecc70185a7d48d189 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0011\_001.jpg | 1100318 | 2009-06-27 18:54:35 | 4c50c001a86824da03655510923ca753 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0012\_001.jpg | 852071 | 2009-07-01 10:41:00 | c55832b48ee65e8274c6eb6657e9651c | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0013\_001.jpg | 965645 | 2009-07-06 15:00:02 | 89d16551bf89ab6bf4d04a7def3bc6e6 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0014\_001.jpg | 1269727 | 2009-06-30 15:05:05 | c0c871fa30bee1fca5bface292d5e87e | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0015\_001.jpg | 1193339 | 2009-06-22 13:14:35 | 75c32b93902c647dea8b0bbbde4f05d6 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0016\_001.jpg | 979301 | 2009-06-22 11:52:21 | d7dcd839ae98aa619905e8e8d3944a6c | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0017\_001.jpg | 319269 | 2009-06-27 16:42:36 | b21c74779926914a04a591d6d2f29581 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0018\_001.jpg | 1360942 | 2009-06-26 13:43:39 | ec761bc667e4ed5c51e64788a1d37456 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0019\_001.jpg | 558455 | 2009-06-29 13:46:30 | af4ad57e374583cd4d6f6eb5554395d1 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0020\_001.jpg | 1003029 | 2009-06-22 15:51:33 | caa61416a680add3e393a9c6870f38de | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0021\_001.jpg | 1383928 | 2009-06-30 16:37:39 | 0a5b1c8b89c815352f9091be3e419261 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0022\_001.jpg | 369303 | 2009-06-23 15:59:01 | 04bce4fe11cf987ccbdfe13ef622b733 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0023\_001.jpg | 1076434 | 2009-06-22 17:54:36 | 509281c001d3d2849348caef19705d0b | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0024\_001.jpg | 1377888 | 2009-07-03 19:38:12 | e008398c66a08c7267da4dec72035bde | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0025\_001.jpg | 1295895 | 2009-06-23 21:00:29 | 55016c25593ed2bcad6d1eb2ee0d72c3 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0026\_001.jpg | 830980 | 2009-06-30 11:53:00 | 70125ce0a87b6cc1cf4f524a6cecb847 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0027\_001.jpg | 365244 | 2009-06-28 15:11:13 | c890a60b2d84c60d1bc9101d315b4c03 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0028\_001.jpg | 1121944 | 2009-07-04 11:15:16 | 19efe78182199a15aaa6d321f71bf485 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0029\_001.jpg | 815808 | 2009-06-26 16:07:21 | d49c57b7234d37a18f237fb11485abfe | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0030\_001.jpg | 1053055 | 2009-07-07 14:36:50 | 527481ea9db61847b72a64b2c1dd767c | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0031\_001.jpg | 338967 | 2009-06-30 14:43:38 | 1a22b3b24b5bd36e430d86a7f223a56d | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0032\_001.jpg | 968937 | 2009-07-01 13:45:23 | 5879ca210894c98a10806e1bdcae351c | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0033\_001.jpg | 1190808 | 2009-07-07 16:57:14 | 864b573514060470bad8db6e4ed3f2ab | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0034\_001.jpg | 1089408 | 2009-06-24 14:44:53 | 7627c7cd427072b02d03794516b9d277 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0035\_001.jpg | 811717 | 2009-06-23 15:05:52 | c77cf8eb37a7a63eef9319c22d482d9d | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0036\_001.jpg | 299441 | 2009-07-07 18:20:59 | 0f9dd74ab149945ac7f1deea855cdc8a | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0037\_001.jpg | 832400 | 2009-06-25 18:45:37 | 58a0f9b52536585fa4ede3b1af2bd485 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0038\_001.jpg | 598207 | 2009-06-23 15:35:51 | 357a1be429563ba7a6c5c0d3e61e0104 | JPEG | fmt/43 | 1600 px long edge |
| /vol1/access/2009-002/OWP-2009-002-0039\_001.jpg | 516345 | 2009-06-23 17:56:13 | 99d2f131602e6ee926d1d2d69868d423 | JPEG | fmt/43 | 1600 px long edge |

… (1,246 more rows in the original file)

## scan\_offsite\_2026-01.csv

[Open the file](inputs/scan_offsite_2026-01.csv) · CSV table, 64 KB

| drive | path | size\_bytes | modified | md5 |
|---|---|---|---|---|
| OFF-1 | /masters/2009-002/owp\_2009-002\_0001\_001.tif | 84314828 | 2009-06-15 09:47:50 | 285769bcd6fb4fe7662a113bcfb6c60f |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0002\_001.tif | 86168213 | 2009-06-15 10:43:16 | fb252c7d2fba7e93fa69592bf0cc3caf |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0003\_001.tif | 84516908 | 2009-06-15 11:16:19 | 1aabc9591192cb18cfa943a73aa02532 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0004\_001.tif | 85078070 | 2009-06-15 11:47:44 | e4d9c49401967ff5067cdcbc6b1210a4 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0005\_001.tif | 83869666 | 2009-06-15 12:12:51 | 3385b42f05181c292fc8960c89d5c396 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0006\_001.tif | 84741446 | 2009-06-15 12:48:07 | f7312c268217c0b245f48f76daf31eb3 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0007\_001.tif | 84518449 | 2009-06-15 13:34:29 | bfcf86ac07608ab35108d9906dbc936b |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0008\_001.tif | 83538160 | 2009-06-15 14:08:00 | 316d526330648dfa146389b9b12107b2 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0009\_001.tif | 87458938 | 2009-06-15 15:01:34 | 2308051a306b7caf0d6444aaef5e7e2f |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0010\_001.tif | 85220248 | 2009-06-15 15:45:24 | 507065d4480c606025789c27226b82ba |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0011\_001.tif | 84134399 | 2009-06-15 16:16:35 | f1f4035a4b0b91072d2ad757e24c0203 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0012\_001.tif | 87171979 | 2009-06-16 09:36:00 | ed9066b80ed9e9acfb97b61615667da5 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0013\_001.tif | 85443725 | 2009-06-16 10:02:02 | a9db38400e0ae3fd20ffbcbca5e879ee |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0014\_001.tif | 84012131 | 2009-06-16 10:55:05 | 2bf51f8fc5640747bfe29412f259049d |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0015\_001.tif | 86216776 | 2009-06-16 10:59:35 | ad2dd3463a53c71a3cd7cefb7213e501 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0016\_001.tif | 87167217 | 2009-06-16 11:10:21 | 925c4b121527fdeca946d21950995bc7 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0017\_001.tif | 87410736 | 2009-06-16 11:57:36 | fcdb823cf2bab457340c66ea797e8ddc |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0018\_001.tif | 85758563 | 2009-06-16 12:28:39 | 5915aa422ddc194137cd28c8a5ef497d |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0019\_001.tif | 87632717 | 2009-06-16 12:43:30 | 491ba9d6af5f95c697236f9b5c16b3c6 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0020\_001.tif | 87228934 | 2009-06-16 13:28:33 | 7b9affb68b616c5a987ee974651a4af0 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0021\_001.tif | 84484743 | 2009-06-16 13:43:39 | 3269d8f33e63d14ce129577a170587ae |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0022\_001.tif | 85561689 | 2009-06-16 14:15:01 | 5fd40a2589001aedd366450aadaaef86 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0023\_001.tif | 85218915 | 2009-06-16 15:09:36 | dbf70ecb234f02f34d73eb2256613152 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0024\_001.tif | 86906612 | 2009-06-16 15:36:12 | 691c0b617856c092816b9abbc1b11c50 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0025\_001.tif | 89172954 | 2009-06-16 16:13:29 | 35a3dfefa4127de54d024eb8c27b7aa7 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0026\_001.tif | 86663389 | 2009-06-17 09:35:00 | 49cf610d9047e37153bff56c1f3c6e07 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0027\_001.tif | 84058024 | 2009-06-17 10:30:13 | 7b8b85188a79c2bcb7f8e2990b49f0d1 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0028\_001.tif | 85923552 | 2009-06-17 10:46:16 | 361068a441b78fc0c26ac34c48ce6a77 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0029\_001.tif | 85446140 | 2009-06-17 11:11:21 | 8696a831bf7952152456caf0d4b69f54 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0030\_001.tif | 87888798 | 2009-06-17 11:53:50 | b2aee65e503b44085b85882d9885bd02 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0031\_001.tif | 88371967 | 2009-06-17 12:42:38 | 638c5362ea5ebbda5850ab2b5880aa67 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0032\_001.tif | 87200029 | 2009-06-17 13:04:23 | 8476524129ee78162e5fc0836e5418b2 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0033\_001.tif | 85600711 | 2009-06-17 13:18:14 | b9747aff0a5ed475f38883bbc910b596 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0034\_001.tif | 87010663 | 2009-06-17 13:24:53 | c92d7c77a7d9ca99dc2734b6df6e666a |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0035\_001.tif | 85743569 | 2009-06-17 13:49:52 | f1c112c1e0a5fef3d00ae73ec1de2778 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0036\_001.tif | 85034433 | 2009-06-17 14:11:59 | dc21bc762f22642bd31e8937642699e5 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0037\_001.tif | 85250702 | 2009-06-17 14:18:37 | 6cbdd257649210678e72dceb79720233 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0038\_001.tif | 88301642 | 2009-06-17 14:29:51 | 50172b287e2d0af2dba3f195ad6f03dc |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0039\_001.tif | 88213493 | 2009-06-17 15:12:13 | 774f8a84b37e3eb70062eb92325aa26f |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0040\_001.tif | 87022994 | 2009-06-17 15:56:46 | 5bdf37e4ee702d88a188c9bb60d81c4f |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0041\_001.tif | 85203518 | 2009-06-17 16:45:04 | c6302661c5cc40a9ea6a0d43df620d64 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0042\_001.tif | 85954704 | 2009-06-18 09:25:00 | 106698e4d7ee4bb6713bbd291d96279d |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0043\_001.tif | 86144583 | 2009-06-18 09:29:02 | feae4e8697a2b5a719acc34f11392ab3 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0044\_001.tif | 88442775 | 2009-06-18 10:18:25 | 42f567c41041d46b9f326b85e0eae576 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0045\_001.tif | 87872991 | 2009-06-18 10:47:21 | 3651b1f43af3a19891784b7722388b77 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0046\_001.tif | 86492213 | 2009-06-18 11:01:18 | 721c9a82f31b2895dbd4cec67975af5a |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0047\_001.tif | 86229930 | 2009-06-18 11:46:40 | 32999ec4c353fc84c41f5e3978746767 |
| OFF-1 | /masters/2009-002/owp\_2009-002\_0048\_001.tif | 84166380 | 2009-06-18 12:28:08 | 1075be29ceafb2acb480f0a17e357c01 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0001\_001.tif | 239360380 | 2010-09-20 09:08:26 | 8dbb8afa770e19b1ac841a0562bb290f |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0002\_001.tif | 239364308 | 2010-09-20 09:35:06 | 8ac58891ae4de2140a54c2906d5fe198 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0002\_002.tif | 239361968 | 2010-09-20 10:11:53 | 86052f3d0d1e3e7c94b70697f79dc2ee |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0003\_001.tif | 239360576 | 2010-09-20 10:40:21 | e03966db3a59f5bf8f2161baa605d7d8 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0003\_002.tif | 239361262 | 2010-09-20 11:03:23 | 634b3e1927a9b493f0502bf0a58d748d |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0004\_001.tif | 239363941 | 2010-09-20 11:19:20 | 3499a2145f80a8d72b65c19a64ed2c3e |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0005\_001.tif | 119685548 | 2010-09-20 11:44:11 | ab2e09dba4f4c2813d61e3943b197c9a |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0006\_001.tif | 239364552 | 2010-09-20 11:59:06 | 65c3b49f6a5262681aa6032b8c4b8df0 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0007\_001.tif | 119684162 | 2010-09-20 12:36:08 | 800ddcac16d7de420ba5937b41350786 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0007\_002.tif | 119683166 | 2010-09-20 13:11:54 | 3831b82fa5eba5f06a31ec0986ac9084 |
| OFF-1 | /masters/2010-006/owp\_2010-006\_0008\_001.tif | 119682920 | 2010-09-20 13:49:04 | 059e41ba20b4266906f8f17d1aa1e53c |

… (525 more rows in the original file)

## scan\_tape\_2026-01.csv

[Open the file](inputs/scan_tape_2026-01.csv) · CSV table, 46 KB

| cartridge | path | size\_bytes | modified | md5 | read\_note |
|---|---|---|---|---|---|
| ARC601 | /2009-002/owp\_2009-002\_0001\_001.tif | 84314828 | 2009-06-15 09:47:50 | 285769bcd6fb4fe7662a113bcfb6c60f |   |
| ARC601 | /2009-002/owp\_2009-002\_0002\_001.tif | 86168213 | 2009-06-15 10:43:16 | fb252c7d2fba7e93fa69592bf0cc3caf |   |
| ARC601 | /2009-002/owp\_2009-002\_0003\_001.tif | 84516908 | 2009-06-15 11:16:19 | 1aabc9591192cb18cfa943a73aa02532 |   |
| ARC601 | /2009-002/owp\_2009-002\_0004\_001.tif | 85078070 | 2009-06-15 11:47:44 | e4d9c49401967ff5067cdcbc6b1210a4 |   |
| ARC601 | /2009-002/owp\_2009-002\_0005\_001.tif | 83869666 | 2009-06-15 12:12:51 | 3385b42f05181c292fc8960c89d5c396 |   |
| ARC601 | /2009-002/owp\_2009-002\_0006\_001.tif | 84741446 | 2009-06-15 12:48:07 | f7312c268217c0b245f48f76daf31eb3 |   |
| ARC601 | /2009-002/owp\_2009-002\_0007\_001.tif | 84518449 | 2009-06-15 13:34:29 | bfcf86ac07608ab35108d9906dbc936b |   |
| ARC601 | /2009-002/owp\_2009-002\_0008\_001.tif | 83538160 | 2009-06-15 14:08:00 | 316d526330648dfa146389b9b12107b2 |   |
| ARC601 | /2009-002/owp\_2009-002\_0009\_001.tif | 87458938 | 2009-06-15 15:01:34 | 2308051a306b7caf0d6444aaef5e7e2f |   |
| ARC601 | /2009-002/owp\_2009-002\_0010\_001.tif | 85220248 | 2009-06-15 15:45:24 | 507065d4480c606025789c27226b82ba |   |
| ARC601 | /2009-002/owp\_2009-002\_0011\_001.tif | 84134399 | 2009-06-15 16:16:35 | f1f4035a4b0b91072d2ad757e24c0203 |   |
| ARC601 | /2009-002/owp\_2009-002\_0012\_001.tif | 87171979 | 2009-06-16 09:36:00 | d6c1ff1156cf0476fc294f2663cb7c42 | read completed after 31 retries |
| ARC601 | /2009-002/owp\_2009-002\_0013\_001.tif | 85443725 | 2009-06-16 10:02:02 | a9db38400e0ae3fd20ffbcbca5e879ee |   |
| ARC601 | /2009-002/owp\_2009-002\_0014\_001.tif | 84012131 | 2009-06-16 10:55:05 | 2bf51f8fc5640747bfe29412f259049d |   |
| ARC601 | /2009-002/owp\_2009-002\_0015\_001.tif | 86216776 | 2009-06-16 10:59:35 | ad2dd3463a53c71a3cd7cefb7213e501 |   |
| ARC601 | /2009-002/owp\_2009-002\_0016\_001.tif | 87167217 | 2009-06-16 11:10:21 | 925c4b121527fdeca946d21950995bc7 |   |
| ARC601 | /2009-002/owp\_2009-002\_0017\_001.tif | 87410736 | 2009-06-16 11:57:36 | fcdb823cf2bab457340c66ea797e8ddc |   |
| ARC601 | /2009-002/owp\_2009-002\_0018\_001.tif | 85758563 | 2009-06-16 12:28:39 | 5915aa422ddc194137cd28c8a5ef497d |   |
| ARC601 | /2009-002/owp\_2009-002\_0019\_001.tif | 87632717 | 2009-06-16 12:43:30 | 491ba9d6af5f95c697236f9b5c16b3c6 |   |
| ARC601 | /2009-002/owp\_2009-002\_0020\_001.tif | 87228934 | 2009-06-16 13:28:33 | 7b9affb68b616c5a987ee974651a4af0 |   |
| ARC601 | /2009-002/owp\_2009-002\_0021\_001.tif | 84484743 | 2009-06-16 13:43:39 | 3269d8f33e63d14ce129577a170587ae |   |
| ARC601 | /2009-002/owp\_2009-002\_0022\_001.tif | 85561689 | 2009-06-16 14:15:01 | 8d800b5de5d02028c9df10c965404721 | read completed after 20 retries |
| ARC601 | /2009-002/owp\_2009-002\_0023\_001.tif | 85218915 | 2009-06-16 15:09:36 | dbf70ecb234f02f34d73eb2256613152 |   |
| ARC601 | /2009-002/owp\_2009-002\_0024\_001.tif | 86906612 | 2009-06-16 15:36:12 | 691c0b617856c092816b9abbc1b11c50 |   |
| ARC601 | /2009-002/owp\_2009-002\_0025\_001.tif | 89172954 | 2009-06-16 16:13:29 | 35a3dfefa4127de54d024eb8c27b7aa7 |   |
| ARC601 | /2009-002/owp\_2009-002\_0026\_001.tif | 86663389 | 2009-06-17 09:35:00 | 49cf610d9047e37153bff56c1f3c6e07 |   |
| ARC601 | /2009-002/owp\_2009-002\_0027\_001.tif | 84058024 | 2009-06-17 10:30:13 | 7b8b85188a79c2bcb7f8e2990b49f0d1 |   |
| ARC601 | /2009-002/owp\_2009-002\_0028\_001.tif | 85923552 | 2009-06-17 10:46:16 | 361068a441b78fc0c26ac34c48ce6a77 |   |
| ARC601 | /2009-002/owp\_2009-002\_0029\_001.tif | 85446140 | 2009-06-17 11:11:21 | 8696a831bf7952152456caf0d4b69f54 |   |
| ARC601 | /2009-002/owp\_2009-002\_0030\_001.tif | 87888798 | 2009-06-17 11:53:50 | b2aee65e503b44085b85882d9885bd02 |   |
| ARC601 | /2009-002/owp\_2009-002\_0031\_001.tif | 88371967 | 2009-06-17 12:42:38 | 638c5362ea5ebbda5850ab2b5880aa67 |   |
| ARC601 | /2009-002/owp\_2009-002\_0032\_001.tif | 87200029 | 2009-06-17 13:04:23 | 8476524129ee78162e5fc0836e5418b2 |   |
| ARC601 | /2009-002/owp\_2009-002\_0033\_001.tif | 85600711 | 2009-06-17 13:18:14 | b9747aff0a5ed475f38883bbc910b596 |   |
| ARC601 | /2009-002/owp\_2009-002\_0034\_001.tif | 87010663 | 2009-06-17 13:24:53 | c92d7c77a7d9ca99dc2734b6df6e666a |   |
| ARC601 | /2009-002/owp\_2009-002\_0035\_001.tif | 85743569 | 2009-06-17 13:49:52 | f1c112c1e0a5fef3d00ae73ec1de2778 |   |
| ARC601 | /2009-002/owp\_2009-002\_0036\_001.tif | 85034433 | 2009-06-17 14:11:59 | dc21bc762f22642bd31e8937642699e5 |   |
| ARC601 | /2009-002/owp\_2009-002\_0037\_001.tif | 85250702 | 2009-06-17 14:18:37 | 6cbdd257649210678e72dceb79720233 |   |
| ARC601 | /2009-002/owp\_2009-002\_0038\_001.tif | 88301642 | 2009-06-17 14:29:51 | 50172b287e2d0af2dba3f195ad6f03dc |   |
| ARC601 | /2009-002/owp\_2009-002\_0039\_001.tif | 88213493 | 2009-06-17 15:12:13 | 774f8a84b37e3eb70062eb92325aa26f |   |
| ARC601 | /2009-002/owp\_2009-002\_0040\_001.tif | 87022994 | 2009-06-17 15:56:46 | 5bdf37e4ee702d88a188c9bb60d81c4f |   |
| ARC601 | /2009-002/owp\_2009-002\_0041\_001.tif | 85203518 | 2009-06-17 16:45:04 | c6302661c5cc40a9ea6a0d43df620d64 |   |
| ARC601 | /2009-002/owp\_2009-002\_0042\_001.tif | 85954704 | 2009-06-18 09:25:00 | 106698e4d7ee4bb6713bbd291d96279d |   |
| ARC601 | /2009-002/owp\_2009-002\_0043\_001.tif | 86144583 | 2009-06-18 09:29:02 | feae4e8697a2b5a719acc34f11392ab3 |   |
| ARC601 | /2009-002/owp\_2009-002\_0044\_001.tif | 88442775 | 2009-06-18 10:18:25 | 42f567c41041d46b9f326b85e0eae576 |   |
| ARC601 | /2009-002/owp\_2009-002\_0045\_001.tif | 87872991 | 2009-06-18 10:47:21 | 3651b1f43af3a19891784b7722388b77 |   |
| ARC601 | /2009-002/owp\_2009-002\_0046\_001.tif | 86492213 | 2009-06-18 11:01:18 | 721c9a82f31b2895dbd4cec67975af5a |   |
| ARC601 | /2009-002/owp\_2009-002\_0047\_001.tif | 86229930 | 2009-06-18 11:46:40 | 32999ec4c353fc84c41f5e3978746767 |   |
| ARC601 | /2009-002/owp\_2009-002\_0048\_001.tif | 84166380 | 2009-06-18 12:28:08 | 1075be29ceafb2acb480f0a17e357c01 |   |
| ARC601 | /2010-006/owp\_2010-006\_0001\_001.tif | 239360380 | 2010-09-20 09:08:26 | 8dbb8afa770e19b1ac841a0562bb290f |   |
| ARC601 | /2010-006/owp\_2010-006\_0002\_001.tif | 239364308 | 2010-09-20 09:35:06 | 8ac58891ae4de2140a54c2906d5fe198 |   |
| ARC601 | /2010-006/owp\_2010-006\_0002\_002.tif | 239361968 | 2010-09-20 10:11:53 | 86052f3d0d1e3e7c94b70697f79dc2ee |   |
| ARC601 | /2010-006/owp\_2010-006\_0003\_001.tif | 239360576 | 2010-09-20 10:40:21 | e03966db3a59f5bf8f2161baa605d7d8 |   |
| ARC601 | /2010-006/owp\_2010-006\_0003\_002.tif | 239361262 | 2010-09-20 11:03:23 | 634b3e1927a9b493f0502bf0a58d748d |   |
| ARC601 | /2010-006/owp\_2010-006\_0004\_001.tif | 239363941 | 2010-09-20 11:19:20 | 3499a2145f80a8d72b65c19a64ed2c3e |   |
| ARC601 | /2010-006/owp\_2010-006\_0005\_001.tif | 119685548 | 2010-09-20 11:44:11 | ab2e09dba4f4c2813d61e3943b197c9a |   |
| ARC601 | /2010-006/owp\_2010-006\_0006\_001.tif | 239364552 | 2010-09-20 11:59:06 | 65c3b49f6a5262681aa6032b8c4b8df0 |   |
| ARC601 | /2010-006/owp\_2010-006\_0007\_001.tif | 119684162 | 2010-09-20 12:36:08 | 800ddcac16d7de420ba5937b41350786 |   |
| ARC601 | /2010-006/owp\_2010-006\_0007\_002.tif | 119683166 | 2010-09-20 13:11:54 | 3831b82fa5eba5f06a31ec0986ac9084 |   |
| ARC601 | /2010-006/owp\_2010-006\_0008\_001.tif | 119682920 | 2010-09-20 13:49:04 | 059e41ba20b4266906f8f17d1aa1e53c |   |

… (382 more rows in the original file)
